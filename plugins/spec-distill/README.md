# spec-distill

> 흐릿한 요청을 컨텍스트 쌓기로 다듬어 brainstorming 에 넘길 brief 로 만들고, 설계문서는 문서를 고칠 수 없는 독립 리뷰어가 검토하게 하는 플러그인.

## 이 플러그인이 하는 일

흐릿한 요청을 한국어 질문 라운드와 조사로 다듬어(컨텍스트 쌓기) brainstorming 에 넘길 문서(context brief)로 만들고, 그 뒤에 나온 설계문서는 고칠 수 없는 독립 리뷰어가 검토합니다. 컨텍스트 쌓기는 라운드마다 확인한 사실과 바뀐 것을 알리고 다음에 정할 것을 물으며, 필요하면 웹에서 비슷한 사례를 찾고(횟수 제한) 약한 방향은 반대 입장을 가장 강하게 세워 시험합니다(steelman). brief 는 **2파일 쌍**으로 나옵니다 — 본문 `docs/superpowers/intent/YYYY-MM-DD-<topic>-context.md`(결론부터 쓰는 **8섹션**, `templates/interview-brief-template.md`)와 기록 `…-context.audit.md`(섹션 구성은 `templates/interview-audit-template.md`)이고, `.audit.md` 이름은 본문 파일명에서 따라 정해집니다. 컨텍스트 쌓기의 진행 기록은 같은 줄기의 `…-context.state.md` 에 남아 새 세션에서 `/spec-distill:context-build @<그 파일>` 로 이어 갈 수 있고, 컨텍스트 쌓기가 끝날 때 brief · audit 와 함께 한 커밋으로 남습니다(기본 브랜치에서는 커밋하지 않고 세 경로를 보입니다 — 원자료를 찾았으면 커밋되지 않은 framing 기록 · seed 도 함께 보입니다 · 의도 맞추기 기록으로 시작했으면 커밋되지 않은 그 기록도 같은 커밋에 들고 함께 보입니다).

## 쓰는 법

사용자가 부르는 진입 skill 은 일곱입니다.

- `/intent-sync` — 요청이 아직 흐릿해서 방향부터 맞추고 싶을 때. 질문 라운드로 방향을 맞추고, 원문과 문답을 글자 그대로 담은 기록 파일(`<날짜>-<주제>-intent.md`)을 남겨 다음 단계로 넘깁니다. 새 워크트리는 묻지 않고 만들고, 로컬에만 있는 커밋이 거기서 빠질 때만 묻습니다. 작은 일이면 컨텍스트 쌓기를 거치지 않자고 제안할 수 있습니다. 질문 라운드는 mattpocock-skills 플러그인의 `grilling` skill 이 돕니다 — 설치는 아래 「Prerequisites」 에 있습니다.
- `/context-build` — 요청을 질문과 조사로 다듬고 싶을 때(컨텍스트 쌓기). 그 결과를 정리한 문서(context brief)가 나옵니다.
- `/roadmap-draft` — 나누기로 정한 brief 를 에픽 표와 로드맵으로 만들고 싶을 때. 로드맵 폴더가 나옵니다. 완전명은 `/spec-distill:roadmap-draft @<결과물 경로>` 입니다.
- `/spec-review` — brainstorming 이 설계문서를 쓴 뒤 검토하고 싶을 때. 문서 리뷰 결과와 다음 단계를 고르는 질문이 나옵니다.
- `/roadmap-status` — 로드맵의 에픽 지도(단계 · 기다리는 에픽 · 경고 · 진행 중 컨텍스트 쌓기의 조사 수)를 보고 싶을 때. 읽기만 합니다.
- `/lookout-open` — 레포 · 에픽 · 세션의 지금 상태를 herdr 앱 안의 화면(Lookout)으로 보고 싶을 때. Lookout 을 herdr 에 넣고 엽니다. 아래 「Lookout」 절에 있습니다.
- `/spec-distill:epic-conductor [<로드맵 경로>]` — 승인된 로드맵의 에픽을 이 세션에서 끝까지 지휘합니다(cost_class high — 시작할 때 규모를 한 줄로 알리고 진행합니다 · 지출 승인을 묻지 않습니다).

```
/context-build todo 앱 만들어줘
```

`context-build` skill 이 첫 라운드를 시작합니다 — 라운드마다 확인한 사실과 바뀐 것을 알리고 다음에 정할 것을 묻습니다.

9.0.0 에서 호출 이름이 바뀌었다 — 옛 이름과 옛 명령 줄은 CHANGELOG.md 의 9.0.0 절에 있다.

설치 환경에 같은 이름이 있으면 `/spec-distill:context-build` 처럼 완전명으로 부릅니다. 기계가 내는 안내(핸드오프 · trivia 문면)는 처음부터 완전명을 씁니다.

`/context-build` 는 `@` 로 시작하는 인자에 공백이 섞이면 풀지 않고 멈춥니다(경로 한 토큰으로 다시 부르세요). `/intent-sync` 은 그런 인자를 받은 그대로 회의 재료로 씁니다.

## 흐름

아래 그림이 전체 순서입니다. 사용자가 고르는 자리는 «게이트» 로 표시했고, 경고가 있으면 그 질문 바로 앞 글에 적힙니다.

```
/intent-sync ─→ [Phase 0] intent-sync — 의도 맞추기
                                       · grilling 확인 — 없으면 설치 명령을 알리고 멈춘다
                                       · 원문을 기록 파일에 남긴다 → 레포를 먼저 읽는다
                                       · 질문 라운드 — mattpocock-skills:grilling + 규칙(왜 · 끝나는 조건 · 하면 안 되는 것 · 부딪히는 말은 끝까지 묻고 만드는 방법은 맡긴다 · 조사가 드는 결정은 넘긴다 · 추천의 대가와 근거 · 지금 필요한 것만 · 읽어서 아는 사실은 묻지 않는다)
                                                · 라운드마다 문답을 기록에 덧붙인다(사용자의 글자는 고치거나 줄이지 않는다)
                                       ▼ [끝 질문 — proceed 게이트] 이어서 <고른 다음 단계> · 수정 필요 · 멈춤  (할 일 · 하면 안 되는 것 · 끝나는 조건을 짧게 보이고 일에 맞는 다음 단계를 함께 제안한다)
                                   기록 파일(type: intent-record) → docs/superpowers/intent/   ← 문서가 아니라 다음 단계 첫 입력이 가리키는 파일
                                       ▼ 다음 단계 첫 입력 = `/context-build @<기록 경로>` (진입 단계가 머리 포함 전문으로 풀어 컨텍스트 쌓기에 넘김)
/context-build ─→ [0] Trivia escape ─→ [1] Context build (문제공간 stage)
                                       · 라운드마다 확인한 사실과 바뀐 것을 알리고 질문 + 3-path (web=path(a))
                                       · 사용자 말 그대로 / Landscape / Steelman / Tried&Discarded / OQ
                                       ▼ 5 의례 통과 (check_brief.py gate — 구조 게이트)
                                   context brief (payload + audit) → docs/superpowers/intent/   ← terminal 산출물
                                       ▼ [Step A.5]  ※ 구조 게이트를 통과했을 뿐 아직 분리 리뷰 전
                                   [2] reviewing-brief → 문서 리뷰 엔진 (분리 리뷰, brief 프로필, cost_class: medium)
                                       │  라운드마다 먼저: 진입 게이트 둘(check_brief.py · check_verbatim_coverage.py) → payload+audit 번들
                                       └─ 층 1 방향성 · 층 2 충실도  doc-critic-web(DISABLE_WEB 이면 doc-critic) + codex → doc-recritic
                                                        라운드 게이트 → 저자 수정 → 다음 라운드 (재리뷰 상한(기본 2))
                                       ▼ 산출물 둘 (엔진 게이트 결과 / degrade 채널)
                                       ▼ [Step B proceed 게이트] 확정하고 이어서 리더 — 로드맵 PR 머지까지 · 확정 목록 수정 · brief만 종료  (같은 턴에 에픽 하나짜리 로드맵을 만들고 그 PR 이 머지되면 리더를 부른다. 리더를 쓸 수 없는 레포면 「확정하고 이어서 리더 — 로드맵 PR 머지까지」 의 이름은 「확정하고 이어서 brainstorming」 이고 같은 턴에 brainstorming. 둘째 질문이 붙으면 그 이름은 「확정하고 이어서 다음 단계로」. superpowers 가 없으면 선택지 셋의 끝 질문 — 확정하고 끝낸다 · 확정 목록 수정 · brief만 종료. 나눈 일은 「확정하고 이어서 로드맵 잡기」 · 「확정 목록 수정」 · 「brief만 종료」 — 같은 턴에 로드맵 잡기)
                                   superpowers:brainstorming → -design.md  (리더로 넘긴 일은 리더가 부른다)
                                       ▼ brainstorming 이 설계문서를 쓰고 커밋 · 설계문서 점검(builder check)과 그 질문 — 그 뒤 문서 승인 자리
                                       ▼ 오케스트레이터가 그 경로로 spec-review 호출 (핸드오프 지시 · description — 훅 강제 없음)
                                   [3] spec-review → 문서 리뷰 엔진 doc-critic → doc-recritic (분리 리뷰, design-mode only)
                                       ├─ approval_gate_open → [5] proceed 게이트 → 승인이면 설계문서 커밋 뒤 같은 턴에 에픽 하나짜리 로드맵을 만들고 그 PR 이 머지되면 리더를 부름 (리더를 쓸 수 없는 레포와 설계문서가 이 세션과 다른 작업 트리에 있거나 그 작업 트리가 기본 브랜치 위이거나 그런지 확인하지 못한 일은 writing-plans · 로드맵 에픽은 같은 턴에 리더를 부르고 · 리더 세션이 돌린 로드맵 에픽은 승인 질문 하나 → 같은 턴에 계획 담당자)
                                       └─ round_gate_needed(decide 묶음 + 차단 ask) → brainstorming author 수정 → fresh 재리뷰
```

컨텍스트 쌓기가 끝나면 brief 를 쓰기 전에 일을 spec 하나로 할지 나눌지 사용자가 정합니다(분해 판단). 나누면 로드맵 잡기가 로드맵과 에픽 묶음을 만들고, 로드맵 PR 이 머지되면 같은 세션이 바로 지휘를 시작합니다(빈 맥락에서 시작하려면 머지 질문의 기타 칸에 「/new 후」). 나누지 않으면 에픽 하나짜리 로드맵을 만들고, 그 PR 이 머지되면 역시 같은 세션이 지휘를 시작합니다. 리더를 쓸 수 없는 레포(GitHub origin 이 없거나, `gh` 가 없거나, github.com 이 아닌 호스트가 `gh` 의 로그인 목록에 없을 때)에서는 그 이유를 보이고 brainstorming 으로 넘깁니다. 설계문서를 바로 쓴 일은 그런 레포이거나, 설계문서가 이 세션과 다른 작업 트리에 있거나, 기본 브랜치에 있으면(`origin/HEAD` 가 없으면 원격에 한 번 묻고, 그래도 확인하지 못하면 같다), 그 이유를 보이고 계획 작성(writing-plans)으로 넘깁니다.

## Principles Instantiated

이 플러그인이 instantiate하는 devbrew 철학.

### 분리 리뷰와 게이트

- **Clarity Before Code** — 이 플러그인이 있는 이유다: 명세가 모호하면 구현으로 가지 않는다. 컨텍스트 쌓기 → brief → design doc → reviewer → human gate. **설계문서 리뷰어가 필수 섹션 누락을 승인을 막는 지적으로 낸다 — 기계 게이트는 아니다** — `doc-critic` 층 2 의 `required_sections` 를 프로필이 `must_catch` 로 지목해 승인 게이트의 질문이 된다. 그 밖의 명확성은 같은 층 2(`placeholder`·`ambiguity`)와 승인 게이트가 판정하고, 섹션 유무를 기계로 막는 게이트는 없다.
- **문제공간 게이트** — 컨텍스트 쌓기가 끝나려면 다섯 가지 확인(사용자 말 그대로 · 사례 조사 · 반대 입장 시험 · 해보고 버린 것 · 열린 질문)을 거쳐야 하고, 그것을 `check_brief.py`로 기계가 검사하는 구조 게이트다. 약한 방향(무인용 landscape·un-challenged 의심·빈 시행착오)은 brief 종료를 차단. 종료는 고정 라운드 수가 아니라 커버리지 원장(고정 floor 5 + 주제에서 도출한 차원, status ∈ {open, in-progress, closed})이 정한다.
- **승인된 설계 없이는 계획 · 구현이 시작되지 않는다** — team 형식 로드맵에서 시작 묶음(`start_bundle.py`)과 결과 대조(`job_results.py check`)가 사람 줄을 세션 기록과 대조하는 관문을 스크립트로 지킨다(막지 못하는 길은 `references/team-files.md` 에 공시한다).
- **진입 skill 의 사전 검사(`!`)가 켜진 끄기 변수를 모델 판단 밖에서 보인다.**
- **허용 문법 판독기(`brief_body`)** — brief · audit 는 `scripts/brief_body.py` 가 허용 문법 하나로 읽고 문법 밖은 해석하지 않고 거부한다. 기계가 쓰는 글이라 꼴을 막는 정규식을 늘어놓지 않고 읽는 쪽을 하나로 둔다.
- **Writer/Reviewer 분리** — `tools:` allowlist frontmatter로 이 플러그인 agent의 *물리적* 분리. agent 마다의 도구는 `agents/*.md` 의 `tools:` 에 있다 — 모두 읽기 도구(`Read, Grep, Glob`)를 갖고 일부는 웹 도구(`WebSearch, WebFetch`)를 더 가지며, 쓰기·실행·위임 도구를 가진 agent 는 없다. 프롬프트가 아닌 frontmatter scoping이며, **허용할 도구만 적는 방식이라 적지 않은 쓰기·실행·위임 도구는 자동으로 막힌다**(막을 도구만 적는 방식(denylist)은 내일 생길 도구를 오늘 적을 수 없어 기본값이 열림이 되므로 쓰지 않는다).
- **리뷰 진입은 집행이 아니다** — 설계문서 리뷰 진입에 훅 강제가 없다. brainstorming 뒤·writing-plans 앞에 `spec-review` 를 부르는 것은 오케스트레이터이고, 근거는 컨텍스트 쌓기의 핸드오프 문구(`finishing.md` 의 다음 단계 줄이 가리키는 지시 파일 `references/brief-handoff.md`, brief 템플릿 §7)와 이 skill 의 description 이다 — hook 은 집행이고 skill 은 capability 표면이라는 기준으로 이 자리에는 집행이 없다. `/brainstorming` 직접 경로는 description 하나에 기대므로 건너뛰는 일이 흔할 것이다 — 그때는 `/spec-distill:spec-review <경로>` 로 부른다. 리뷰어의 물리 분리(`tools:` allowlist)는 그대로다.
- **쓰는 세션을 믿는 한계를 공시한다(장치로 막지 않는다)** — 원장과 사용자 문구를 쓰는 세션이 그 원장의 제약을 받는 한계는 리뷰 결과 셋째 줄과 `## 한계` 절의 같은 문장으로 알린다.
- **남이 올린 고침은 사람이 확인한 끝까지만 믿는다** — 리더 상태 브랜치에 다른 손이 올린 규칙 사본 · 대기 줄 고침은 `conductor_branch.py confirm` 이 차이를 보이고 사용자가 `--confirmed <확인할 끝 40자>` 로 받아들이기 전까지 시작 묶음에 싣지 않고 결정 기록으로 옮기지 않는다. 이 기계가 쓴 커밋과 사용자가 확인한 끝은 기계 상태의 「확인한 끝」 절에 적고, 재지 못하면 「남의 고침을 재지 못했다」 로 닫는다.
- **처분 회계(adjudication `Ledger`)** — 리뷰가 찾은 결함을 버릴 때마다 장부에 남겨 조용히 사라지지 않게 한다. 버려지는 자리가 `shared/adjudication/adjudication.py` 의 처분을 부른다. 소비자는 문서 리뷰 엔진의 `scripts/docreview_route.py`(`shared/docreview/` 심볼릭 링크 — design doc · brief 두 자리의 finding 이 여기서 라우팅된다) 등이고, 전수 목록은 `tools/adjudication/check_wiring.py` 가 import 로 도출한다 — 여기서 열거하지 않는다. 집행은 `shared/tests/test_adjudication_{wiring,consumed}.sh`. **범위**: `consumer=orchestrator`/`human` 인 dispatch 자리는 `disclosure=` 리터럴 실재까지만 검사된다 — 이 플러그인의 앵커 다수가 그쪽이다.
- **입력 오염 차단 — `input_slots`** — 리뷰어가 받는 입력에 앞선 판정이나 점수가 섞이지 않게, 이 플러그인의 agent 가 frontmatter 에 받는 입력의 `tag`/`var`/`kind` 를 선언한다. 금지 종류(`prior_verdict`·`score`·`orchestrator_framing`)는 `tools/adjudication/check_slots.py` 의 `EXEMPT_SLOTS`(면제 목록)에 근거와 함께 등재해야 한다 — 면제된 입력과 사유는 그 목록에 있다(보기: `blind-spot-prober.framing` — 맡은 일이 오케스트레이터가 모은 framing, 곧 사용자 원문과 확인한 사실을 따지는 것이라서). 집행은 `shared/tests/test_agent_input_slots.sh`.
- **Compounding — 설계문서** — 설계문서가 이름이 있고 git 이력이 남고 달라진 곳을 볼 수 있는 파일이라서, 다음 세션이 그것을 찾아 이어받을 수 있다. 설계문서 `docs/superpowers/specs/…-design.md` 자체가 named, git-versioned, diff-able artifact.
- **model diversity** — 서로 다른 모델이 같은 문서를 따로 읽게 하려고 codex 가 문서 리뷰에 나란히 도는 공동 리뷰어로 참여한다. codex가 Claude persona가 반복해 놓치는 결함류(fail-open)를 잡으면 → 그 자리의 persona 파일(`shared/docreview/agents/doc-critic.md`) 편집이 compounding 이벤트.
- **핸드오프 게이트** — 컨텍스트 쌓기는 매 라운드 사용자가 실제로 답한 것을 `user_statements` 에 판정 없이 기록하고, brief 구조 검사는 두 파일을 모두 읽어 하나라도 못 읽으면 통과시키지 않는다(**2파일 fail-closed**). payload frontmatter `audit_file`(basename만, traversal 거부)로 audit을 해석하고, 못 열면 payload-only로 degrade하지 않고 red를 낸다. `user_sourced_items` 스키마 + 세 bijection(A: payload §5 ↔ audit §3 / B: body §2 ↔ frontmatter — statement 내용까지 / C: `evidence: S<N>` → payload §6 ∪ audit §6)이 라벨과 내용이 어긋나는 drift를 기계로 잡는다.
- **확정 권한 반환** — 무엇이 확정인지는 사용자가 컨텍스트 쌓기 끝에 한 번에 정한다. 라운드마다 결정을 잠그지 않고 `status: confirmed`를 **종료 시 사용자 일괄 확인**으로만 발생시킨다. 확인은 새 의례가 아니라 기존 proceed 게이트에 흡수돼 상호작용이 1회로 유지된다(trivia ceremony 회피). 재제시에는 상한 2회가 있고 닿은 뒤 다시 고치려 하면 강등하지 않고 계속 고칠지 · 지금 목록으로 확정할지 · brief 만 종료할지를 사용자에게 묻는다(Unbounded-autonomy 가드).
- **컨텍스트 쌓기 조사 열기** — 컨텍스트 쌓기의 조사는 모델이 판단해 서로 기대지 않는 것을 여럿 동시에 띄우고, 필요한 조사를 만들어 보낸다(`open-researcher`). 비상 끝은 띄운 agent 수의 상한이다(기본 60 · 닿으면 사용자가 늘릴 수 있다). 신선한 근거 원칙 여덟(`references/fresh-evidence.md`)은 게이트가 아니라 기본 행동이고, 멈춤의 주인은 여전히 포화 판정자와 사용자다.
- **덜어 낸 것은 보인다** — 확정 후보 · 리뷰 참고 · 라운드 요약이 덜어 낸 것을 사용자가 보는 자리에서 알리고 되살릴 길을 준다. brief 로 줄이면서 뺀 것은 audit 에 남긴다(압축 규약 `references/compression.md`). 의도 맞추기는 줄여 쓰지 않는다 — 원문과 받은 답을 기록에 글자 그대로 남긴다.
- **분리 리뷰(brief 자리)** — brief 를 쓴 쪽이 자기 brief 를 승인하지 못하도록 읽기만 하는 리뷰어가 따로 검토한다. `reviewing-brief` 가 `shared/docreview/` 엔진의 두 번째 껍데기다. 탐지 `doc-critic-web` → 재비판 `doc-recritic` 이 층 1(방향성) · 층 2(충실도)를 한 라운드에서 보고, 둘 다 `tools:` 에 쓰기 · 실행 · 위임이 없다. 3중 분리: (a) **리뷰어 도구 분리** — `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 이면 선택 펜스가 웹 도구 없는 `doc-critic` 을 지명한다(dispatch 는 지명된 블록을 따르고 그 선택을 강제하는 훅은 없다 — 물리적인 것은 그 사본의 `tools:` 에 웹 도구가 없다는 것뿐이다), (b) **입력 격리** — 탐지 · 재비판은 번들의 내용을 받고, 세 페르소나 모두 원문 블록을 데이터로 읽는다(주입 경계), (c) **수정 후 재리뷰** — 저자 수정은 다음 라운드의 fresh 탐지를 거친다(재리뷰 상한(기본 2) 뒤의 라운드는 사용자 문구로 승인) — writer 가 자기 수정을 승인하는 경로가 없다.
- **Compounding(brief 자리)** — 리뷰가 놓친 결함은 다음 리뷰가 잡도록 검사 기준 자체를 고쳐 쌓는다. brief 프로필(`references/docreview-profiles/brief.md`)의 충실도 범주 여섯(`layer_rubric.layer2`)이
  compounding substrate다. 리뷰가 놓친 결함류가 나오면 그 프로필과 페르소나를 편집하는 것이
  compounding 이벤트다(persona = 보안-민감 코드). codex 는 프로필을 받지 않으므로 이 편집으로 바뀌지 않는다.
- **의도 맞추기 — 사용자의 글자를 고치지 않는다** — 의도 맞추기(`intent-sync`)는 줄여 쓴 글을 만들거나 리뷰하지 않고, 원문과 라운드마다 받은 답을 기록 파일(`type: intent-record`)에 글자 그대로 남긴다. 질문 라운드는 `mattpocock-skills:grilling` 이 돌고, 이 skill 은 규칙(왜 · 끝나는 조건 · 하면 안 되는 것 · 부딪히는 말은 끝까지 묻고 만드는 방법은 맡긴다 · 조사가 드는 결정은 뒤 단계로 넘긴다 · 추천마다 내주는 것과 근거를 밝힌다 · 지금 답이 필요한 것만 묻는다 · 읽어서 아는 사실은 묻지 않는다)을 얹는다. 기록에서 사용자의 말과 모델의 글(요약 · 질문 · 추천 · 넘김 · 메모)은 절 제목 · 펜스 · 답 표시로 갈리고, 컨텍스트 쌓기가 그 꼴대로 읽는다(`skills/context-build/references/record-input.md`). 기록에 brief 첫 칸에 싣지 못할 줄(목록 머리가 S 와 숫자로 시작하는 줄 등)이 있으면 컨텍스트 쌓기가 들어설 때 걸러 고친다 — 모델의 글이면 모델이 고치고, 사용자의 글이면 바꿔 적을 말을 사용자에게 받아 그 줄만 바꾼다(사용자의 글자가 바뀌는 예외는 이것과 비밀값 가리기뿐이다). 옛 seed(`type: intent-seed`)로는 새 일을 시작하지 않고, 이미 시작한 일은 상태 파일로 이어 간다.
- **「공시와 차단은 다른 술어」 — 리뷰되지 않은 라운드** — 리뷰가 제대로 돌지 못한 라운드는 «통과» 처럼 보이지 않게 그 사실을 맨 앞에 알리되, 알린다고 해서 모두 진행을 막지는 않는다. 엔진이 critic 사망 두 번 · `finalize` 실패 · 라우팅 보고서가 없는 라운드를 결정론으로 알고 게이트 요약에 싣는다(`unverified` · `approval_label` · `round_reviewed` · `unreviewed_reason`). 「미검증」(critic 사망 · `finalize` 실패)은 승인 게이트를 그 라벨로 연다. 「미검증」이 아닌 `unrouted` 는 공시만 한다: 게이트 첫 줄이 「이상 없음」·「경고 없음」일 수 없고 「다음:」 줄에 꼬리가 붙는다. brief 자리는 같은 값을 Step B 로 싣고, 엔진 밖의 강등(진입 게이트 강등 · 번들 위생 미달 등)은 state 의 `brief_review_degradations` 원장으로 함께 싣는다 — 돌지 못한 검사가 통과한 검사로 집계되지 않는다.
- **문서 리뷰 엔진** — 문서 리뷰 자리(design doc · brief)가 같은 공용 엔진 `shared/docreview/` 를 쓴다. 처분(decide·ask·fix·defer·drop)이 finding 의 수신자를 정하고, 회귀는 편집 범위·얼림·보호 부류로 막는다. 한 번 보호된 절은 다른 절 밑으로 밀려나도 보호가 이어지고 이후 변경마다 다시 묻는다. 보호된 절의 제목을 바꾸거나 절을 지우면 그 바꿈을 보호 절의 변경으로 묻는다. 엔진 값이 허용 범위를 넘으면 라운드를 시작하지 않고, 불변 절의 「추가만」 면제는 새 목록 항목(`- `)을 더할 때만 받으며, 닫힌 리뷰의 결정 기록 끝에 손으로 쓴 줄은 기록으로 읽고, 원장 쓰기 순서 락은 절차 산문까지 본다. 집행은 `shared/tests/test_docreview_*.sh` + 변이 매트릭스.
- **「판정기가 항목을 버리면 센다」 + fail-closed** — 엔진은 항목을 조용히 버리지 않고 검사를 열린 채 통과시키지 않는다. 승인 차단은 역방향 스캔이 아니라 **전방 포인터**(`superseded_by`)로 판정하고, 소비되지 못한 재상승 예약·어휘 밖 재비판 verdict·`same_as` 허상 타겟은 버리지 않고 `reraise_unconsumed`/`coerced` 로 **센다**. 영구 차단에는 사용자 탈출구를 주되 「보류」는 거부한다 — 재상승 후속에도 같은 가드가 걸리고(제안하는 선택지와 받아주는 선택지가 한 함수에서 나온다), 후속은 원본의 `kind`·`prev_hash` 를 물려받아 원복 의무가 강등되지 않는다. `escalated` 예약도 재상승 예약과 같은 누적·dedup·계수 규칙을 따르고, 상태 축의 정본 표(`is_open`·`gate_summary`·`render_gate` 를 한 표에서 도출)가 «막는 집합 ⊆ 그리는 집합»을 구조로 보장한다. 집행: 실제 `fin.json`+state 골든 동치(`shared/tests/test_docreview_golden.sh`) · 단언 수까지 대조하는 전수 스위트 · 셀마다 diff 규모를 선언해 앵커 소실을 계측기 고장으로 잡는 변이 매트릭스.
- **분리 리뷰(design doc 자리)** — 설계문서 리뷰는 공용 문서 리뷰 엔진 위에서 돌고, 리뷰어는 문서를 고칠 수 없다. `spec-review` 가 `shared/docreview/` 엔진의 껍데기다. 리뷰어는 `doc-critic`→`doc-recritic`(둘 다 `agents/*.md` 에 `# copy-of:` 마커로 바이트 동일 배포, `tools: Read, Grep, Glob` 뿐 — 심볼릭 링크 agent 는 dispatch 되지 않는다는 실측 때문에 사본이다) 이고, 승인은 verdict 없이 게이트 판정(`approval_gate_open`)의 집계로 도출된다. **능력의 빈자리를 공시한다** — design-doc 리뷰의 Claude 리뷰어는 웹을 보지 않는다(`design-doc.md` 프로필 `web: false`). codex 는 웹을 검색할 수 있지만 외부 prior-art 대조를 맡기지는 않는다. **집행 없는 kill switch 는 이름조차 남기지 않는다** — 집행 지점이 없는 옛 handoff 우회 스위치(이름은 `CHANGELOG.md` `[1.0.0]` Removed)는 이 README 에 적지 않고, `test_handoff_kill_switch.sh` 의 부재 판정 코퍼스가 이 README 를 포함해 그 이름이 design 자리 표면에 다시 나타나면 RED 가 난다 — 그래서 이 README 는 그 이름을 리터럴로 쓰지 않는다.
- **조사가 방향에 닿는가** — 웹 조사에서 나온 주장이 실제로 방향 결정에 쓰였는지 확인한다. 조사 주장의 계약(`references/research-claims.md`)이
  본체가 직접 하는 조사와 그 계약을 받는 조사 agent(`agents/*.md` 의 `CLAIMS_CONTRACT`)에 걸리고 검문소 셋(라운드 안 V1 · 종료 누락 대조 V2 · 게이트 V3)이 그것을 집행한다. 게이트의
  술어 다섯은 **전부 ∀ 형태**이고 차단 판정에 개수가 없다 — 재서 **막으면** 사후 장치이고 재서
  **보이면** 공시다. 「조사를
  했어야 했는가」는 기계가 알 수 없고(`check_brief.py` 는 brief 파일만 읽는다) 0건 advisory 가 Step B
  게이트로 사람에게 간다.
- **멈춤의 주인은 독립 판정자** — 컨텍스트 쌓기가 한 번에 닫지 않고 결정에 닿는 새 사실이 없을 때까지 조사한다. 그 «없음» 을 조사하는 모델이 아니라 쓰기 권한 없는 `saturation-judge` 가 조사 원문에서 직접 판정하고, 「충분해 보인다」는 근거가 아니다. 구조 게이트(`check_brief.py` `saturation_failures`)가 판정 없는 종료를 거절한다 — 나누지 않은 작은 일에서 모델이 이유를 적고 건너뛴 경우만 받고(건너뜀 줄), 그 건너뜀은 끝 질문 앞에서 사용자에게 보인다. 사용자가 고른 답으로 닫는 두 길에는 한계가 있다: 「조사 불필요」로 포화를 닫으면 게이트는 그 답 번호가 brief 의 사용자 원문 절(payload · audit 어느 쪽이든)에 있는지만 보고 사람에게 확인하라는 참고 줄로 넘기며, 「외부 선례 무관」으로 landscape 를 닫으면 그 답이 고른 선택지(☑)로 적혔는지까지 본다. 둘 다 그 답을 모델이 아니라 사용자가 골랐는지는 증명하지 못한다. 리뷰 진입의 `check_verbatim_coverage.py` 는 두 답이 컨텍스트 쌓기 상태 파일에 고른 선택지(`source: chosen`)로 기록됐는지도 대조하고, 아니면 리뷰를 멈춘 뒤 같은 세션의 마무리 단계가 그 질문을 선택지로 다시 묻는다 — 상태 파일도 모델이 쓰므로 이 대조는 brief 와 상태 파일이 서로 맞는지를 잴 뿐이다. 이 대조는 brief 를 쓴 뒤 리뷰 진입(`check_verbatim_coverage.py`)에서 돈다 — 리뷰를 거치지 않는 길에서는 돌지 않는다. 다시 묻는 길은 컨텍스트 쌓기를 끝낸 그 세션에만 있어, 다른 세션에서 리뷰를 따로 불러 이 사유로 멈추면 끝난 컨텍스트 쌓기라 이어 갈 수 없다.
- **컨트롤 플레인** — 에픽 단계 · 경고 · 받은 시각을 상태줄과 `roadmap-status` 가 늘 보여, 모르는 사이의 드리프트를 다음 세션이 아니라 지금 본다. 「없음」과 「확인 못 함」(`검사 불가` · `셀 수 없음`)을 섞지 않는다.
- **나누는 결정이 spec 앞에 있다** — 일을 spec 하나로 할지 나눌지를 brief 를 쓰기 전에 신호를 보이고 사용자가 승인 게이트로 정하며(숫자 컷오프 없음), 로드맵 쓰기는 «쓰고 검증하거나 원래대로 되돌린다» 로 fail-closed 다. 재분해는 승인 뒤에만 같은 로드맵 위에서 일어나 다음 사이클이 같은 지도를 이어 받는다.
- **로드맵 온톨로지 · 사실마다 주인 하나** — 로드맵이 가장 상류의 정본이고, 객체 · 링크 · 주인을 `references/roadmap-ontology.md` 표 하나에 둔다. 다시 불러도 같은 자리에서 이어 가도록 이어 갈 기록은 git 이 추적하는 설계문서 절에, 이 기계에서만 뜻이 있는 것만 기계 상태에 둔다(`scripts/conductor_state.py`). 링크 칸 이름의 실재는 `tests/test_roadmap_ontology.py` 가 잰다.
- **흐름을 고정하지 않는다(사람이 정하는 자리는 건너뛰지 못한다)** — 정석 흐름은 기본값이고 일의 모양이 다르면 모델이 고르되 사용자가 정한다: 에픽 넘김 줄은 블록의 `흐름:` 을 따르고, 재분해 신호는 열린 목록이며, 「수정 필요」 갈래는 로드맵 에픽에서 「이 에픽 다시 설계」 를 고를 수 있고, 진행 게이트는 기타 칸의 「여기서 계속」 을 받는다. 승인 게이트는 설계가 받지 않기로 한 번호를 보여 사용자가 「반영」 으로 되돌릴 수 있다. 문면은 `tests/test_epic_handoff.sh` · `test_decompose_surface.sh` · `test_review_handoff_order.sh` · `test_seed_at_path_handoff.sh` · `test_conducting_reference.sh` 가 잠근다. 컨텍스트 쌓기 끝 게이트는 하나짜리 brief 에서 둘째 질문으로 다른 다음 단계를 고를 수 있고 이름이 고른 단계를 따르며, trivia 는 한 문장 기준이고 패턴은 예시다 — 이 문면은 `tests/test_end_gates.sh` 가 잠근다.
- **내용마다 집 하나** — 팀 형식은 사용자 원자료를 한 벌(`intent/original.md`)만 두고 과제 파일은 줄 범위로 가리킨다. 옮긴 구간은 출처 커밋과 바이트가 같아야 하고 덧붙이기만 받는다(`scripts/team_layout.py check`). 경로와 이름은 `scripts/team_layout.py` 한 곳에서 나오고 형식은 `references/team-files.md` 가 정본이다.
- **결과는 대조한 뒤에만 받는다** — team 형식의 일꾼 보고는 과제 폴더의 결과 파일이다. 일꾼이 쓸 수 있는 파일이라 그대로 믿지 않는다 — 리더가 `scripts/job_results.py check` 로 대조한 뒤에만 받음 줄을 쓰고, 단계 계산은 그 줄이 가리키는 결과 파일로 대조를 다시 계산해 통과할 때만 센다. 받은 뒤 산출물이 바뀌면 그 줄은 낡는다(마크다운 산출물은 `## 미룸` 같은 기록 절을 뺀 본문으로 견준다).
- **머지 준비 담당자는 통합 리뷰어를 부르기만 하고 리뷰어는 쓰지 못한다** — 머지 준비 담당자(`skills/epic-conductor/references/merge-prep.md`)가 스위트 대조 · 통합 리뷰 · PR 본문을 맡고, 통합 리뷰어(`integration-reviewer`)는 `tools:` allowlist 에 쓰기 도구가 없다.
- **Anti-goal — 리더가 직접 보지 않은 결과를 본 것처럼 보이지 않는다(결과 대조)** — 담당자의 머지 준비 결과 파일은 `scripts/merge_prep.py check` 가 원천과 견준 뒤에만 사용자에게 보인다.
- **규칙은 쌓이기만 하지 않는다** — team 형식의 규칙 파일은 바이트 예산(기본 8KB · 16KB, 레포 설정으로 바꿈)이 있고, 넘으면 먼저 지우거나 승격하라고 알린다. 승격은 반례를 확인한 뒤에만 하고(공통 규칙 파일의 줄은 `반례 확인:` 칸이 필수), 반증된 줄은 지운다. 형식 · 조건 값 · 예산 · 같은 규칙 글의 중복은 `scripts/team_rules.py check` 가 본다.
- **일꾼에게 닿는 길은 시작 묶음과 리더의 메시지 둘** — 규칙 · 역할 문서 · 과제의 결정은 일꾼을 보낼 때 `scripts/start_bundle.py` 가 낸 묶음으로 닿고, 묶음은 커밋을 못 박은 글이다. 일하는 동안 규칙 · 역할 문서가 바뀌면 현황이 「묶음 낡음」 을 알린다. 그때 리더가 도는 일꾼에게 바뀐 줄과 시작 묶음을 다시 받으라는 지시를 메시지로 보낸다. INTENT.md 결정 기록의 줄은 다음 시작 묶음으로만 닿는다.

- **현황과 로드맵 사이 보기가 같은 상태를 읽는다** — 상태 브랜치의 현황은 `roadmap_status.py` 의 상태 계산을 그대로 거쳐 만들고, 예약 겹침도 같은 함수로 낸다. 같은 사실을 읽는 표면이 둘이어도 계산은 하나다.
- **다른 팀에 맞을 배운 것은 규칙을 고치는 절차로만 규칙이 된다**
- **STATUS 에 secret · 기계 이름 · 절대경로를 싣지 않는다** — 원격에 올라가므로 읽는 쪽이 닫힌 꼴만 화면에 낸다.
- **걸음 안은 모델, 사람이 정하는 자리는 스크립트** — 걸음표(`walk_table.py`)는 걸음의 누가 · 작업 방식을 모델이 읽을 표로 두고, 설계 승인 · 계획 확인 같은 사람 자리를 지나지 못하게 막는 것은 사람 줄의 꼴 판정(정확성 게이트)이 한다. 표를 고쳐도 관문은 열리지 않는다.
- **검수 걸음의 통합 리뷰어는 쓰기 도구가 없다** — 기본 걸음표의 검수 걸음 도구 칸이 가리키는 `integration-reviewer` 는 `tools: Read, Grep, Glob` 이다.
- **머지 앞 리뷰의 상태는 스크립트가 정한다** — 머지 앞 qg 리뷰의 보내기 · 범위 · 횟수 · 다시 들어왔을 때 할 일 · 머지 관문은 `scripts/qg_review_state.py` 가 상태 파일 · 보관 폴더 · git 만 보고 정한다. 꼴이 어긋난 상태 파일은 짐작해 고치지 않고 관문을 닫는다(사람이 정하는 자리를 지키는 게이트).

### 지키는 규칙

- 한계는 `## 한계` 절에 있다.
- **있는 것 먼저** — 설계를 타는 일에서 맞는 있는 것이 있으면 그 위에서 만드는 것을 기본으로 둔다. 적는 법은 `references/existing-first.md` 한 곳에 있고, 컨텍스트 쌓기의 「있는 것 먼저」 문단과 넘김 줄 둘이 그 글을 가리킨다. 설계문서 리뷰의 층 2 `approaches_comparison` 이 「있는 것 검토」 절을 읽고, 마지막 전체 리뷰가 고른 것을 실제로 썼는지 묻는다.
- **근본 해결 먼저** — 고치는 일의 설계는 근본 원인과 그것을 없애는 안을 먼저 적고, 구현은 버그나 테스트 실패의 원인을 `superpowers:systematic-debugging` 으로 먼저 찾는다. 근본 해결이 요청 범위를 넘을 때만 멈추고 묻는다. 설계문서 리뷰의 `problem_definition` 이 근본 원인을 없애는 안인지 보고, `overdesign` 은 그 안을 증상만 막는 안으로 줄이라고 권하지 않는다.
- **공유 스위트 잠금 하나** — 리더의 스위트 대조 · 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트가 로드맵마다 하나인 잠금(`<기계 상태 폴더>/files/suite-lock`)을 함께 쓴다. 정본은 `shared/suite-lock/suite_lock.py` 하나이고 두 플러그인이 `scripts/suite_lock.py` 링크로 싣는다. 리더는 qg 호출 줄에 `--suite-lock` 으로 그 자리를 싣고, qg 가 겹쳐 돌았다고 낸 줄을 그대로 보인다.
- **Ambiguity Gate** — numerical 거부. 설계문서의 모호성은 `doc-critic` 층 2 가 판정한다 — 필수 섹션 구조 게이트는 없다(위 「Clarity Before Code」).
- **Trivia escape** — `/context-build` first-step rule (판정 기준은 한 문장으로 설명 가능한가 — typo / 주석-only / formatting / rename / 짧은 안전 동사는 예시). 파일 수는 자격 기준이 아니다.
- **State preservation** — 컨텍스트 쌓기의 진행 기록은 작업 트리의 의도 폴더(`intent_dir`, 기본 `docs/superpowers/intent/`)의 `<날짜>-<주제>-context.state.md` 에 살아 압축 · 세션 종료 · 다른 세션의 정리로 사라지지 않고, 컨텍스트 쌓기가 끝날 때 brief · audit 와 함께 커밋된다(기본 브랜치에서는 커밋하지 않는다). 이 세션의 옛 `.claude/spec-distill/<session-id>/state.local.md` 가 있으면 컨텍스트 쌓기 진입이 docs 로 옮기고 그 사실을 보인다. 다른 세션의 옛 기록은 그 세션을 이어 열고(`claude --resume`) 컨텍스트 쌓기에 들어오거나, 작업 트리에서 `python3 <플러그인 루트>/scripts/interview_state.py migrate-legacy --session <옛 세션 id> --topic <kebab 주제> [--seed <seed 경로>]` 로 옮긴다. 리뷰 원장은 `.claude/spec-distill/.docreview/<stem>-<hash>/` 에 문서마다 하나라(`docreview_state.py state-dir-for --root --doc`) 세션이 끝나도 남아 라운드를 이어 세고, 위치가 `state_path.state_root()` 하나로 정해져 worktree 에서 불러도 main repo 의 `.claude/spec-distill/` 에만 기록된다(`ExitWorktree action: remove` 로 원장이 조용히 사라지지 않는다). 그 밖의 세션 폴더는 만들지 않는다. 원장 정리는 문서가 사라질 때 한다: 리뷰를 시작하는 진입 둘(spec-review · reviewing-brief)이 원장을 열 때 `scripts/ledger_sweep.py` 가 한 번 돈다 — 기록된 문서가 없고 원장 폴더에 TTL 동안 쓰기가 없는 원장을 지우고, 옛 버전의 세션 폴더 `<session-id>/` 중 `state.local.md` 가 없고 TTL 을 넘은 것을 지우되 그 안의 옛 원장 중 문서가 남은 것은 먼저 `.docreview/` 로 옮긴다. `state.local.md` 가 있는 옛 폴더는 시간과 무관하게 지우지 않고 알린다(아직 docs 로 옮기지 않은 옛 인터뷰 기록이다 — 옮기거나 지우는 일은 사용자 몫이다). 정리는 루트 디렉토리 잠금(`O_NOFOLLOW` 로 연 디렉토리 fd 의 `flock`, 락 파일 없음) 안에서 돈다.
- **User sovereignty** — 문서 리뷰 엔진의 **승인 게이트**(정본 `references/proceed-gate.md` — 진행·수정·멈춤을 사용자가 고른다), all kill switches.
- **사용자가 시계** — 차원은 사용자 발화 `S<N>` 을 인용해야 닫히고(`check_brief.py` 앵커 게이트), 재개방에 상한이 없다 — 재개방은 사용자 답 · 근거와의 충돌로만 일어나고, 조사 총량은 조사 호출 상한(사용자 연장)이 묶는다.
- **Stagnation detection** — 라운드 n 의 **열린 계보**(`open_lineages`) 집합이 n−1 과 같고 그 사이 진행이 0 건이면 stagnation 이고, 승인 게이트가 즉시 열린다(`shared/docreview/scripts/docreview_state.py` 의 `gate_summary`). 「진행」은 `check-intent` 를 통과한 fix 적용과 채택 결정의 permit 적용 둘을 센다 — 채택대로 고친 라운드는 계보가 같아도 stagnation 이 아니다.
- **must-catch 멈춤 기준** — 프로필이 `must_catch` 로 막는 축을 지목하면 그 밖의 rubric 축 finding 은 참고(advisory)로 라우팅돼 승인을 막지 않고 끝에서 한 번 보인다(`shared/docreview/scripts/docreview_advice.py`). 라운드별 계수 줄이 결정 기록 절에 남아 다음 사이클이 must-catch 축의 수렴 가정을 잰다.
- **Secret 기록 금지 / untrusted input** — 컨텍스트 쌓기 상태 파일(커밋되는 파일이다 — `## 풀린 입력` 블록 포함)과 의도 맞추기 기록 파일(`## 원문` 절 · 라운드마다의 `받은 답:` 블록 — 사용자의 말을 적는 두 길)의 token/key/credential placeholder 치환. 옛 framing 기록 파일(seed 의 audit)도 같은 가림 표시를 쓴다. `audit_file`은 frontmatter에서 오는 신뢰 경계 밖 입력이므로 basename으로 제한한다(`../`·절대경로·서브경로 전부 거부). 끝맺음은 첫 칸에 실을 원자료(framing 기록 파일, 또는 기록으로 시작한 일의 의도 맞추기 기록)에서 비밀값으로 보이는 값을 보면 싣지 않고 멈춰 묻고, 가릴 때는 그 원자료 파일부터 가린다.
- **Cost class** — 모든 skill cost_class 선언 (context-build: variable / roadmap-draft: medium / intent-sync: variable / spec-review: medium / reviewing-brief: medium / epic-conductor: high / roadmap-status: low / lookout-open: low — 어느 skill 도 지출 승인을 묻지 않고(epic-conductor 의 high 는 시작할 때 규모 줄을 공시한다), 재리뷰 상한은 안전 정지이고 승인 게이트에서 사용자가 연다).
- **Decisions Stay Refutable** — `intent-sync`의 「재결정 규약」 절(정본은 `references/proceed-gate.md`)이 질문 라운드에서 정해진 답을 뒤 라운드나 읽은 사실이 뒤집을 때 임의 변경이 아니라 근거 제시 + 사용자에게 다시 묻기를 요구하고, 다시 정한 답은 그 라운드의 문답으로 덧붙인다(앞 라운드를 고쳐 쓰지 않는다). `context-build`도 하류에서 같은 원칙을 잇는다 — 의도 맞추기 기록(`type: intent-record`) 입력을 받고(기록도 상태 파일도 아닌 요청에는 한 줄 안내만 내고 막지 않는다. 옛 seed 는 경로로 주든 붙여 넣든 시작하지 않고 멈춘다), 컨텍스트 쌓기 중 새 발화가 앞 단계의 답을 뒤집으면 조용히 덮어쓰지 않고 새 발화가 이기며, §5 기각에 같은 *원래/재결정/근거* 형태로 남는다.

### 로드맵에서 가져온 것

- **3-path routing** — Socratic routing (factual auto-confirm / judgment→user / ontological, 라벨 강제 없음).
- **사용자-발화 floor 탈출구** — Unbounded-autonomy 가드(사용자가 언제든 종료를 요청하면 미충족 floor를 사용자-승인 박제로 닫고 payload §3 Open Questions로 이월).
- **coverage-mapper** agent (`tools: Read, Grep, Glob, WebSearch, WebFetch` — advisory 주제-도출 차원 제안자) + **blind-spot-prober** agent (`tools: Read, Grep, Glob, WebSearch, WebFetch` — 적대적 premortem). 둘 다 첫 호출은 필수(하한)이고 그 뒤는 조사 호출 상한 하나가 총량을 묶는다.

### 피하는 것

- **Self-approval** — writer/reviewer 물리적 분리 (frontmatter scoping).
- **Polite stop** — **정본은 `references/proceed-gate.md`**. proceed 게이트(spec-review 의 `## 게이트` 절 · context-build 종료 Step B · intent-sync 의 끝 질문)가 그 파일의 골격·두 가드·예외 경로를 공유하며, 각 skill 은 자기 어휘(옵션 라벨 · 다음 단계 줄 · 고유 스텝)만 인라인으로 갖는다. 아래는 그 계약의 **요약**이지 별개 저술이 아니다 — 계약이 바뀌면 정본을 고치고 여기를 따라 고친다. 다음 단계 추천은 hook(텍스트 주입만 가능)이 아니라 `AskUserQuestion` proceed 게이트로 전한다 — 사용자가 redirect 가능한 approval gate다. approve tail = proceed 게이트(AskUserQuestion) → 미커밋 확인(`spec-review` `## 게이트` 의 리터럴 펜스 — 미커밋이거나 git 이 확인에 실패하면 advisory 만 내고 아무것도 기록하지 않는다). 게이트를 skip한 narrate-only 종료 금지. 넘김 게이트는 모두 이어 가는 게이트 하나다 — 「이어서 <다음 단계>」 · 「수정 필요」 · 「멈춤」 이고, 승인하면 고유 단계를 마친 뒤 같은 턴에 다음 skill 을 부른다. 부르지 못하면 사유 · 다음 단계 줄 · 위치를 보이고 끝낸다. 「이어서」 를 승인하고 다음 skill 을 부르지 않은 채 요약만 하고 끝내는 것이 polite stop 이다. context-build Step B 도 같은 셋이다(하나짜리 brief 에서 이어 가는 갈래의 이름은 「확정하고 이어서 리더 — 로드맵 PR 머지까지」, 리더를 쓸 수 없는 레포면 「확정하고 이어서 brainstorming」 — 둘째 질문이 붙으면 「확정하고 이어서 다음 단계로」). 기타 칸에 「/new 후」 를 적으면 고유 단계를 마친 뒤 `/new` 와 다음 단계 줄을 두 줄로 보이고 턴을 끝낸다 — 명령 노출 뒤 같은 턴에 다음 단계로 직진하는 것(가드 2 「명령 노출 뒤 조기 진행 금지」)도 게이트 우회의 대칭 실패로 금지. 다음 단계 줄은 `@<brief 절대경로>` 로 시작해 새 세션이 brief 를 붙여 읽는다(정본 `## 다음 단계 명령`) — 전용 handoff 스크립트를 호출하지 않음(brief는 막 검증됨). 리더로 넘기는 일이면 다음 단계 줄은 `/spec-distill:epic-conductor <로드맵 절대경로>` 다. 「여기서 계속」 은 「이어서」 로 읽는다 — 그 갈래의 이름이 로드맵 PR 의 머지까지 밝히는 게이트에서는 이어 가되 그 머지는 묻는다.
- **Trivia ceremony** — `/context-build` first-step trivia escape (한 문장 기준 · 예시 다섯, 정본 `references/trivia-escape.md`).
- **Subagent spray** — `plugins/spec-distill/agents/` 10종(doc-critic·doc-critic-web·doc-recritic·steelman-builder·coverage-mapper·blind-spot-prober·repo-researcher·open-researcher·saturation-judge·integration-reviewer). 리더(`epic-conductor`)는 fan-out 앞에 규모(남은 에픽 · agent 약 · 순서 · 리뷰 라운드 상한 · 상한 없는 부분)를 보이고 진행한다 — 지출 승인을 묻지 않는다. 상한이 선언된 것: 조사 subagent 는 조사 호출 상한 하나(기본 60, 사용자 연장) · 문서 리뷰 엔진의 탐지 dispatch 는 라운드당 한 번(critic 사망이면 재dispatch 1회)이고 라운드 수는 재리뷰 상한(기본 2)이 막는다(spec-review · reviewing-brief).
- **`steelman-builder` 의심 게이트** — 의심 방향에 대해 builder 가 원안·대안 **양쪽**의 최강 케이스를 사용자 goal 기준으로 쓰고 근거가 핵심 전제에 닿는지 판정한다. 재검토를 여는 열쇠는 전제 충돌 하나 — 그 외 근거는 원안 강화·경계 다듬기에 쓴다. 판정 어휘 유지/보완/전환/보류(kept/refined/switched/deferred), 선택은 사용자.
- **Unbounded autonomy** — 재리뷰 상한(기본 2) (정본은 `shared/docreview/references/reviewing-document.md` 한 줄이고, 상한 뒤의 라운드는 승인 게이트에서 사용자가 연다), 조사 호출 상한(기본 60) · 포화 판정 상한(기본 5) · 본체의 반복 감지(같은 빈 곳이면 사용자에게).
- **Graceful degradation with loud logging**: `resolve_session_id()` 는 세션 id 환경 변수 둘이 다 없거나 비었거나, 값의 글자 · 길이가 맞지 않으면 stderr 한 줄을 내고 None 을 돌려준다. 리뷰 진입의 원장 정리(`scripts/ledger_sweep.py`)는 지우거나 옮긴 수를 한 줄로 내고, 읽지 못한 원장 · 옮기지 않은 옛 인터뷰 기록 · 옛 원장 충돌 · 셀 수 없음(pyyaml 없음 포함) · 다른 세션이 정리 중이라 건너뜀을 각각 따로 낸다. 조용한 것은 할 일이 없을 때와, TTL 안이거나 재는 사이 바뀐 폴더를 건너뛸 때(다음 진입에서 다시 본다)다. 정리 자체가 실패해도 리뷰는 계속하고 그 사실을 한 줄로 낸다. 미커밋 확인 실패는 advisory — 사용자 attention 가용성에 따라 loud 정도 조정.
- **동시 리뷰 표지** — 같은 문서를 두 세션이 함께 리뷰해 원장을 덮어쓰지 않게, 원장 열기가 원장 폴더의 `reviewing-by`(세션 id 한 줄)를 배타 생성으로 잡고 원장에 쓰는 명령마다 그 앞에서 표지를 확인한다(`scripts/ledger_marker.py`). 남의 표지면 멈추고 「그만둠」/「이어 씀」을 묻는다 — 이어 씀이면 표지를 이 세션 것으로 바꾼다(임시 파일 + `os.replace`). 표지는 승인 게이트의 답을 원장에 적은 뒤 끝맺음 펜스가 푼다. 다른 세션의 원장을 이어 받을 때는 「이전 리뷰 라운드 <n> 에서 이어 간다」 한 줄이 나온다.
- **저장소가 심은 링크를 따라 쓰지 않는다**: 저장소는 어떤 이름으로든 링크를 커밋할 수 있다. 원장 · 표지 · 컨텍스트 쌓기 상태 파일을 쓰거나 옮기거나 지우는 자리는 경로 성분의 링크 · `..` · 작업 트리 밖을 거부한다(`state_path.py path-inside`). 그래서 `.claude` · `.claude/spec-distill` · `.docreview` 가 링크인 저장소에서는 리뷰 라운드 대신 거부 사유 한 줄이 나오고(원장 열기가 `NO_DIR` 로 끝나 리뷰 없이 끝난 사실이 각 자리의 안내 · degrade 로 보인다), 원장 정리는 링크인 state root · `.docreview` 를 「셀 수 없음」 으로 내고 그 너머를 옮기거나 지우지 않는다 — 링크가 저장소 **안**을 가리켜도 거부다. 컨텍스트 쌓기 상태 파일 경로가 링크이거나 작업 트리 밖이면 진입이 그 파일을 이어 가지 않고(`REJECT`), 끝의 brief · audit · 상태 파일 커밋도 하지 않고 세 경로와 사유를 보인다.
- **번호 인계** — brief · 에픽 묶음의 번호가 설계문서 · 계획 · 구현으로 넘어가는 이음매마다 기계 대조가 있다: 번호 대조(빠진 번호는 spec-review 진입 때 보이고 게이트 경고 수에 들며 지휘 절차는 그 때문에 spec-review 앞에서 멈춘다, 얕음 · 받드는 에픽 없음은 승인 때의 경고) · `--plan` · `--impl` · `roadmap_status.py` 의 받는 곳 없는 미룸 경고. 외부 skill(brainstorming · writing-plans · SDD)은 고치지 않는다 — 넘길 때 보내는 글과 돌아온 결과 검사만 devbrew 쪽에 있다. 내용이 실제로 답하는지는 리뷰어(design-doc 프로필의 scope 축)가 판정한다.
- **통합 리뷰어는 쓰지 못한다** — 에픽 사이 이음매 리뷰는 `tools: Read, Grep, Glob` 인 `integration-reviewer` 가 한다. superpowers 리뷰 요청 skill 의 틀만 빌리고 그 skill 이 부르는 쓰기 가능한 agent 는 쓰지 않는다.
- **다시 불러도 같은 자리** — 리더는 무엇이 끝났는지 기억에 기대지 않고 git(설계문서의 승인 줄 · 판정 · 구현 대조 절)과 기계 상태에서 다시 계산한다. 기계 상태를 지워도 잃는 것은 다시 만들 수 있는 것뿐이다(`tests/test_conductor_e2e.sh`) — 예외는 `## 에픽 PR` 에 적은 PR 번호다. 다시 만들 수 없어서, 지우면 그 에픽들은 번호를 다시 적을 때까지(`ledger pr-record`) 브랜치 이름 · 이력 추정으로 돌아간다.
- **걸음마다 그 걸음의 지시서만** — 차례의 걸음 표가 걸음 → 지시서의 한 곳이고 맞추기 명령(`conductor_sync.py`)이 같은 표를 읽는다. 진입은 차례와 서 있는 걸음의 지시서만 읽는다.
- **레포 전용 값 금지** — 레포 값은 `scripts/repo_defaults.py` 하나가 출처와 함께 낸다. 로드맵 frontmatter > 레포 설정 파일 `.devbrew.md`(기본 브랜치 판) > 기본값 순이고, 외부 도구 기본 경로는 그 모듈의 상수에만 있다. 리더 · 컨텍스트 쌓기 · 로드맵 잡기 · 끝내기 펜스 표면에는 기본 브랜치 이름 · 브랜치 접두 · 레포 구조 경로 · 모델 이름이 없다(`tests/test_repo_literals.sh` · `tests/test_workspace_invariance.sh`).
- **규모 공시** — epic-conductor 는 시작할 때 규모 줄(남은 에픽 · agent 약 · 순서 · 리뷰 라운드 상한 · 상한 없는 부분)을 보이고 진행한다. 멈추는 길은 끼어들기다.

## 로드맵 · 에픽 묶음

큰 일을 에픽으로 나눠 진행할 때 쓰는 로드맵 · 묶음 스크립트는 `roadmap_status.py` · `check_bundle_coverage.py` · `spec_review_bundle.py` · `roadmap_write.py` 입니다. 이 가운데 `roadmap_write.py` 만 로드맵과 묶음을 쓰고 나머지는 읽기 전용이며, 모두 네트워크에 나가지 않습니다. 리더가 쓰는 `conductor_ledger.py` 와 `merge_check.py` 는 로드맵 · 묶음은 쓰지 않지만 쓰기를 합니다 — `conductor_ledger.py` 는 기계 상태 · 자원 폴더와 설계문서의 기록 절(team 형식이면 과제 INTENT.md 의 결정 기록)을, `merge_check.py` 는 일회용 사본과 공유 스위트 잠금(`scripts/suite_lock.py` — 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트와 같은 잠금 하나)을 씁니다. 이 둘은 네트워크에 나갑니다 — `merge_check.py` 는 `--no-fetch` 가 없으면 `git fetch origin` 과 `git ls-remote` 를 부르고, `conductor_ledger.py` 의 `pr-handoffs` · `audit` · `review-pack` · `pr-refresh` · `pr-record` 는 `gh` 를 부르며, team 형식의 대기 줄을 상태 브랜치에 쓸 때는 `git push` 로 올리고, 원격이 앞섰거나 로컬에 그 브랜치가 없으면 원격에서 받습니다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 이고, 에픽 하나는 `브랜치:` 에 브랜치를 여럿 적어 PR 여럿을 냅니다. 객체 · 링크 · 주인은 `references/roadmap-ontology.md` 에 있습니다.

- `scripts/roadmap_status.py <로드맵 경로>` — 기본 브랜치(`origin/HEAD`)의 로드맵과 git 을 읽어 에픽마다 단계와 경고를 냅니다. 아직 기본 브랜치에 없는 로드맵은(이때 종료 코드 4) `--roadmap-file <파일>` 로 줍니다. 머지됨은 PR 상태로 판정합니다(리더가 채운 PR 캐시 — 기계 상태의 `## PR` 표). 리더가 PR 을 열 때 번호를 적은 에픽은 그 PR 로만 머지를 판정합니다. 번호가 없는 에픽(이 판 전에 연 PR · 리더 밖에서 연 PR · 번호 기록이 없는 다른 기계)은 브랜치 이름과 이력으로 알아보며, 같은 이름의 옛 브랜치가 머지됨으로 보이거나 머지된 에픽이 빠지는 틈이 남습니다. 번호 기록은 기계 상태라 이 기계에만 있습니다. 다만 브랜치 끝이 기본 브랜치 머지 커밋의 둘째 부모면 PR 캐시와 상관없이 머지됨입니다(끝은 로컬 끝, 로컬 끝이 원격 끝보다 뒤처져 있으면 원격 끝). 로컬 끝이 없거나 기본 브랜치 안에서 원격 끝보다 앞이면, 원격 끝의 머지 커밋(로컬 끝이 없으면 PR 캐시로 고른 PR 의 `mergeCommit` 도)은 그 에픽의 설계문서(산출물 블록은 산출물)를 기본 브랜치 첫째 부모 줄에 처음 더한 커밋보다 엄격히 먼저면 세지 않습니다 — 같은 이름의 옛 브랜치가 남긴 원격 ref 를 거릅니다. 이름을 바꾼 문서는 기본 브랜치에서의 이름 바꿈을 옛 이름의 추가까지 따라가 견주고(복사는 따라가지 않습니다), 견줄 커밋이 없으면(문서가 기본 브랜치에 없음) 8.6.0 처럼 셉니다. 거꾸로, 문서가 첫 머지보다 뒤에 기본 브랜치에 들어온 에픽은 로컬 브랜치가 없으면 머지됨으로 보이지 않습니다(같은 이름 재사용과 모양이 같아 가르지 못함 — 번호를 적지 않은 에픽에 남는 틈입니다). PR 캐시는 그런 머지 커밋이 없는 squash · rebase 머지를 판정합니다. 이 레포의 PR 이 기본 브랜치로 머지됐고, 그 PR 의 `headRefOid` 가 브랜치 끝(로컬, 없으면 원격 — 로컬이 원격보다 뒤처져 있으면 원격, 다르면 둘 다 보입니다)과 같고, `mergeCommit` 이 기본 브랜치에 들어 있을 때만 머지됨입니다 — fork 에서 온 같은 이름의 PR · 다른 base 로 머지된 PR · 머지 뒤 커밋이 더 붙은 브랜치는 머지됨이 아닙니다. 브랜치가 지워졌으면(로컬 · 원격 ref 모두 없음) 시작 흔적이 있는 에픽(승인된 설계문서, 또는 `**Spec:**` 로 그 설계문서를 가리키는 계획이 기본 브랜치에 있음)이거나 그 설계문서 · 산출물이 기본 브랜치 첫째 부모 줄에 더해져 있을 때만 캐시의 `headRefOid` 로 판정하고(위 나이 검사를 건다) 「브랜치 끝 없이 판정」을 알립니다 — 흔적이 없으면 아직 만들지 않은 브랜치로 보고 같은 이름의 옛 PR 을 세지 않으며 「브랜치가 없다 — …」 를 알립니다. 끝 없이 판정할 때 같은 이름의 머지된 PR 이 여럿이면 「셀 수 없음」입니다. gh 는 머지됐다는데 `mergeCommit` 을 아직 받지 않았으면 「머지됨(받기 전)」 경고만 내고 끝난 단계로 세지 않습니다. 캐시가 없으면 머지 커밋과 이 레포 소유자의 머지 메시지(`Merge pull request #<n> from <owner>/<브랜치>`)로 알아보고 「PR 상태 미확인」을 보입니다. 결정 기록의 머지 줄은 PR 없이 로컬에서 머지한 경우에만 씁니다. 기계 상태 파일이 있는데 읽을 수 없으면 머지 판정을 보류합니다(블록 「알 수 없음」, 종료 코드 3) — 이유에 무엇을 돌려야 하는지 적습니다. 리더가 PR 이 하나도 없다고 확인한 브랜치는 PR 캐시에 「PR 0개」 줄(확인한 때)로 남아 「PR 상태 미확인」을 보이지 않습니다. 설계문서 · 계획 폴더는 해결자(`scripts/repo_defaults.py` — 로드맵 frontmatter · 레포 설정 파일 · 기본값 순)의 `specs_dir` · `plans_dir` 에서 찾고, 단계는 브랜치마다 · 계획마다 구현 중 · 구현 끝까지 셉니다. 블록에 적힌 브랜치가 모두 머지된 에픽은 기본 브랜치에 아직 들어가지 않은 브랜치의 로드맵 사본이 그 블록에 더한 브랜치(사본의 블록이 기본 브랜치 블록의 브랜치를 모두 품고, 그 브랜치가 있고 아직 머지되지 않았을 때만)도 세어 「일부 머지」 로 내고 그 사실을 정보 줄로 밝힙니다 — 다음 계획의 브랜치가 자기 브랜치에서만 블록에 자신을 더한 경우입니다. 사본을 만든 뒤 기본 브랜치 블록의 `브랜치:` 가 바뀌면 그 사본은 세지 않습니다 — 열린 브랜치에 기본 브랜치를 merge 하면 풀립니다.
- `scripts/check_bundle_coverage.py <묶음|brief> <설계문서>` — 정답 출처의 번호가 설계문서 `## 번호 대조` 표에 다 있는지(빠지면 종료 코드 1), 반영 칸이 설계문서의 실제 자리를 가리키는지 · 기각한 번호를 받드는 에픽이 있는지(경고 줄 — 종료 코드는 그대로) 봅니다. 로드맵을 못 찾으면 그 항목은 「셀 수 없음」으로 셉니다.
- `scripts/raw_source.py` — 원자료(framing 기록 파일)를 찾는 길 한 곳. `locate --interview <brief|상태 파일> [--absolute]` 의 마지막 줄 판결은 `raw-source: FOUND <경로>` · `raw-source: NO-FRAMING`(종료 0) · `raw-source: LOST <사유>`(종료 3)다. 인자 오류 · 읽지 못함 · git 이 작업 트리 확인을 거부함이면 판결 줄 없이 까닭을 표준 오류로 내고 종료 2 다. 찾음의 경로는 상태 파일의 작업 트리 루트 기준 상대 경로로 나온다 — `--absolute` 를 붙이면 절대경로다. `place` 는 결과물의 `S1` 항목을 원자료로 써 넣는다(`raw-source: PLACED` · `raw-source: UNLOADABLE` 종료 4).
- `scripts/record_source.py` — 의도 맞추기 기록을 결과물 첫 칸에 싣는다. `place --interview <brief|상태 파일>` 은 `record-source: PLACED <경로>` · `record-source: NONE`(종료 0) · `record-source: UNLOADABLE …`(종료 4), `check --record <기록 경로>` 는 쓰지 않고 검사만 해 `record-source: LOADABLE`(종료 0) · `record-source: UNLOADABLE …`(종료 4)를 낸다. UNLOADABLE 앞에는 걸린 줄마다 줄 번호 · 사유 풀이 · 그 줄의 글자가 한 줄씩 나온다. 거절 · 읽지 못함은 표준 오류 한 줄 · 종료 2.
- `scripts/check_bundle_coverage.py --plan <설계문서> <계획>` · `--impl <설계문서> <보고 파일>` — 설계문서 AC 가 계획 Task 에 다 있는지, 구현 보고의 미룸 · 빠짐이 설계문서 `## 미룸` 표에 받는 곳과 함께 올랐는지 봅니다. `--acs <AC 목록>` 이면 그 AC 만 대조합니다. `--impl` 의 받는 곳은 설계문서 `roadmap:` 의 로드맵에 있는 에픽 · `#<n>` · `새 에픽` · 답 줄 있는 `버림` 입니다. 답 줄은 설계문서의 `## 지휘 기록` 에서, team 형식 로드맵이면 그 과제 INTENT.md 의 결정 기록에서 읽습니다. `roadmap:` 이 없으면 `#<n>` 만 받는 곳입니다.
- `scripts/spec_review_bundle.py` — `spec-review <설계문서> --bundle <묶음|brief>` 의 정답 출처 확인 · 진입 대조 · 승인 때 로드맵 위치와 이웃 결정. `rejected` 는 승인 게이트 2단계 앞 글에 설계가 받지 않기로 한 번호(번호 대조의 기각)의 수와 목록을 냅니다 — 되돌리려면 「수정 필요」 후속 질문 기타 칸에 번호를 적습니다.
- `references/epic-handoff.md` — 로드맵 에픽의 설계를 여는 넘김 줄. 리더 세션이 자리표를 채워 씁니다. brainstorming 이 기본이고 블록에 `흐름:` 이 있으면 그 흐름을 따르며, 나눌 근거가 보이면 재분해로 보고하고, 설계문서에 「있는 것 검토」 · 「상류 · 하류 연계」 절을 두고, 여러 산출물 · 상태가 얽히면 계층 · 온톨로지(객체 · 링크 · 속성 · 주인)를 밝혀 진입점에서 따라 내려가게 합니다.
- `references/epic-briefing.md` — 지휘하는 동안 사용자가 이해하고 정할 수 있게 배경을 보이는 때와 담을 것입니다. 에픽 설계는 대화 전에 먼저 설명하고 사용자가 시작하자고 할 때까지 기다리며, 다른 다섯 자리(로드맵 승인 · 다시 나누기 승인 · 쉬었다 이어 가는 설계 대화 · 머지 · 이슈나 문서로 시작한 컨텍스트 쌓기)는 배경만 붙입니다. 리더 세션과, 에픽 설계 · 로드맵 잡기 · 컨텍스트 쌓기를 하는 세션이 읽습니다.
- `references/existing-first.md` — 설계문서의 「있는 것 검토」 절을 적는 법(기본 · 대상 · 탐색 증거 · 정보 여섯 칸 · 맞는지 · 렌즈 · 쓰는 꼴 · 견줄 축 · 직접 만들기의 이유 · 승인 · 수용 기준 · 고침). 컨텍스트 쌓기와 설계 세션이 읽습니다. 뒤쪽 영어 절은 MIT 로 가져온 글이고 고지는 `references/existing-first.NOTICE.txt` 에 있습니다.
- `references/brief-handoff.md` — 컨텍스트 쌓기 끝의 다음 단계 줄이 가리키는 지시 파일. 절이 둘이다 — brainstorming 으로 가는 세션이 읽는 「brainstorming 지시」 와 다른 다음 단계로 가는 세션이 읽는 「공통 지시」.
- `references/conducting.md` 차례와 그 아래 파일 — 차례(`conducting.md`), 걸음 지시서 일곱(`conducting-step-1.md` ~ `conducting-step-7.md`), 끊고 잇기(`conducting-resume.md`), team 형식(`conducting-team.md`), 손 절차(`conducting-manual.md` — 리더를 부르지 않고 진행할 때)입니다. 리더는 차례를 읽고 걸음마다 그 걸음의 지시서를 읽습니다. 레포마다 다른 값은 해결자(`scripts/repo_defaults.py` — 로드맵 frontmatter · 레포 설정 파일 · 기본값 순)와 `origin/HEAD` 에서 읽습니다.
- `references/merge-order.md` — 여러 세션이 순서 목록 하나로 머지 차례를 맞추고, 겹치지 않는 PR 의 전체 테스트를 건너뛰거나, 여러 PR 을 합친 사본에서 한 번에 시험하는 절차입니다.
- `references/merge-cloud.md` — `cloud-build` 플러그인이 깔려 있을 때 머지 단계의 전체 테스트를 클라우드 세션에 맡기는 절차입니다. 맥의 대조는 거기서 실패했거나 건너뛴 파일만 돌고, 판정은 그 대조가 냅니다. 겹치지 않는 PR 을 먼저 머지하고, 합쳐진 기본 브랜치를 클라우드에서 확인하는 절차도 여기에 있습니다.
- `references/deferrals.md` — 리더가 미룬 것을 모으고 받는 곳을 정하는 규칙입니다. 옛 형식과 team 형식 로드맵이 같은 절차를 쓰고 적는 자리가 다릅니다. 설계문서(설계문서 없는 team 과제는 산출물)의 `## 미룸` 표에 모으고, 머지 준비 전에 받는 곳을 사용자에게 묻고, 넘겨받은 일을 대조하고, 머지 뒤 새 에픽을 더하고, 로드맵을 끝낼 때 `finish-check` 를 지납니다.
- `references/single-roadmap.md` · `scripts/single_roadmap.py` — 나누지 않은 일을 에픽 하나(E1)짜리 로드맵으로 만들어 리더로 넘기는 절차와 그 명령(`usable` · `make` · `path` · `short-brief` · `link-spec` · `release`)입니다. 컨텍스트 쌓기 끝 게이트 · spec-review 승인 게이트 · 로드맵 잡기의 「spec 하나로」 가 씁니다. 옛 형식으로 만들고, 사용자가 새 형식(team 형식)으로 해 달라고 말했을 때만 `make --layout team` 으로 만듭니다.
- `references/handbook-lines.md` — 새 형식(team 형식) 로드맵을 커밋하기 전에, 레포의 지시 파일에 넣을 `@<HANDBOOK 경로>` 줄과 HANDBOOK 에 빠진 머리말 줄을 보이고 넣을지 묻는 절차입니다. 로드맵 잡기를 하는 세션과 하나짜리 로드맵을 만드는 세션이 읽습니다.
- `references/user-words.md` · `scripts/user_words.py` — 사용자가 한 말을 에픽마다 쌓고 설계와 대조하는 절차와 그 명령(`add` · `list` · `check` · `post` · `collect` · `drop` · `move`)입니다. 하신 말 파일(`<에픽>.said.md`)과 쓴 자리 표(`<에픽>.said-table.md`)를 로드맵 폴더에 씁니다. team 형식은 과제 폴더의 `said.md` · `said-table.md` 입니다. 리더 세션과 에픽 설계를 하는 세션이 읽고, team 형식이면 과제 브랜치에 있는 `said.md` 를 계획 · 구현 · 검수 시작 묶음도 읽을 것으로 싣습니다. `scripts/user_words_model.py` 는 두 파일의 형식을 정하는 모듈입니다.
- `references/conductor-dispatch.md` — 리더가 하위 agent 에게 보내는 글(자리 · 미리 받은 답 · 두 부분 반환 · 처분 줄 · 사람 자리에서 질문을 옮기는 규칙).
- `references/conductor-remote.md` — 세션 담당자를 다른 서버(`hc machine ls` 의 이름)에서 띄울 때만 읽는 지시서(자리 · 띄우기 전 확인과 멈춤 · 파일이 닿는 길 · 적기와 거두기). 서버가 붙은 환경에서 돌려 보지 않았다 — 처음 쓰는 리더는 명령마다 결과를 보고 다르게 돌면 멈춰 알린다.
- 세션 담당자 — herdr-core 가 있으면 계획 · 구현 · 머지 준비 담당자를 따로 띄운 세션으로 돌릴 수 있다. 띄우기 · 세션 꼬리 · 거두기는 `references/conductor-dispatch.md` 의 `## 세션 담당자` 와 지휘 절차서 걸음 1 · 4 · 5 · 7 에 있고, team 형식은 펜스 뒤에 마지막 보고 절을 붙이지 않는다. 계획 · 구현 담당자를 다른 서버에서 띄울 때는 `references/conductor-remote.md` 를 따른다.
- `references/walk-table.md` · `scripts/walk_table.py` — team 형식 로드맵의 걸음표. 걸음표는 리더가 담당자를 어느 걸음으로 보낼지 정하는 표로, 걸음마다 누가 · 단계 · 관문 · 작업 방식 · 상한 · 도구 칸이 있습니다. `walk_table.py next --roadmap <로드맵> --job <과제>` 가 git 에서 다시 계산한 단계로 지금 걸음 · 다음 걸음과 그 칸 · 막는 것을 한 화면에 냅니다(읽기만 합니다 — 리더는 늘 다음 걸음의 칸으로 담당자를 보냅니다). 레포는 설정 `walk_table`(기본 브랜치의 파일)로 걸음 · 누가 · 작업 방식 · 상한 · 도구를 바꿀 수 있지만 관문은 이 표로 바뀌지 않습니다 — 시작 묶음 · 결과 대조 · 걸음 보기의 막는 것은 표의 관문 칸을 읽지 않고, 설정한 표가 깨졌으면 기본 표로 넘어가지 않고 멈춥니다. `walk_table.py check` 가 표를 검사합니다. 형식은 `references/team-files.md` 의 「걸음표」 절입니다.
- `scripts/merge_check.py` — 머지 전 스위트 대조(실패를 단위와 이름으로 가름). 종료 코드 0 · 1 새 실패 · 3 검사 불가 · 4 이름 대조 불가 단위 · 5 공유 잠금이 잡혀 있음(주인 · 잡은 시각을 보인다 — `--wait <초>` 면 줄을 선다. 주인이 살았는지 모르면 도는 중이라고 하지 않고 사람이 확인할 일을 알린다) · 6 테스트 명령 모름 · 7 테스트 없음. 로컬 브랜치와 `origin/<브랜치>` 가 다르면 앞선 쪽을 쓰고 알리며, 갈라졌으면 3 이다(`--branch origin/<브랜치>` 도 받는다). `--tested <커밋 40자>` 를 주면 새로 합치지 않고 여러 브랜치를 이미 합쳐 둔 그 커밋을 시험한다 — 기본 브랜치 끝과 브랜치 끝이 들어 있지 않으면 3 이다. 끝 고르기는 `scripts/branch_tip.py` 하나이고 `conductor_ledger.py review-pack` 도 같이 쓴다.
- `scripts/suite_lock.py` — 공유 스위트 잠금. 리더의 스위트 대조 · 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트(리더가 qg 호출 줄의 `--suite-lock` 으로 넘긴다)가 기계 상태 자원 폴더의 잠금 하나(`<기계 상태 폴더>/files/suite-lock`)를 쓴다. 하위는 `run --lock <경로> --owner <이름> [--wait <초>] -- bash -c '<명령>'` 한 번으로 잡고 · 돌리고 · 푼다(못 잡으면 75 · 잠금 폴더에 쓰지 못하면 3 — 잠금 없이 돌리지 않는다). 주인이 프로세스 번호가 아닌 잠금은 살았는지 알 수 없어 훔치지 않고 주인 · 잡은 시각을 보인다. 주인 기록을 읽지 못한 잠금도 훔치지 않고 그 까닭을 보인다. 잠금 자리에 잠금 꼴이 아닌 것(폴더가 아닌 것 · `owner` 파일 말고 다른 것이 든 폴더)이 있으면 치우지도 옮기지도 않고 기다리지 않은 채 3 으로 끝난다. 정본은 `shared/suite-lock/suite_lock.py` 이고 이 파일은 그 링크다 — quality-gates 도 같은 정본을 싣는다.
- `scripts/qg_review_state.py` · `scripts/qg_review_file.py` · `scripts/qg_review_archive.py` — 머지 앞 qg 리뷰(첫 리뷰 · 좁은 재리뷰 · 구현이 끝난 뒤 이름으로 청한 리뷰)의 상태 파일을 만들고 옮기고 읽는다. `qg_review_state.py` 의 명령 일곱(`open` · `send` · `back` · `record` · `next` · `gate` · `render`)이 보내도 되는지 · 범위 · 횟수 · 다시 들어왔을 때 할 일 · 머지 준비로 가도 되는지를 정하고(사용자가 긴급 배포를 요청했을 때의 답 「급한 배포」 도 받는다 — 새로 깨진 테스트를 뺀 막는 지적을 남기고 머지 준비로 갈 수 있다. 담당자의 마지막 보고를 받았으면 `back --reported` 로 불러, 결과와 끝남 표시가 있을 때 그 담당자의 자리까지 거둔다), `qg_review_file.py` 가 상태 파일의 꼴을, `qg_review_archive.py` 가 보관 폴더의 결과 파일을 읽는다. 꼴이 하나라도 어긋난 상태 파일은 지우거나 고치지 않고 「읽지 못함」 으로 다뤄 관문을 닫는다. 종료 코드 0 됨 · 1 관문 닫힘 · 2 사용법 · 3 파일이나 git 을 읽거나 쓰지 못함 · 4 받지 않음.
- `scripts/merge_prep.py fill --roadmap R --epic E --branch B (--pr N | --job J --plan n) --worktree W [--leader-model M] [--mode first|recheck] [--via session|agent] [--tested <커밋> [--tested-output <파일>]]` · `check --roadmap R --epic E --branch B (--pr N | --job J --plan n) [--no-fetch] [--judged-base <커밋>] [--tested <커밋>]` — team 형식 로드맵은 `--job` · `--plan` 만, 옛 형식은 `--pr` 만 받고(맞지 않는 인자는 종료 코드 2) 파일 이름은 `merge-prep-<과제>-plan<n>…` 이다. 머지 준비 담당자에게 보내는 글을 틀(`skills/epic-conductor/references/merge-prep.md`)로 채워 옮김 폴더에 쓰고(`fill` — 종료 코드 0 씀 · 1 채우지 못한 자리 · 2 사용법 · 3 읽지 못함), 담당자의 결과 파일을 원천과 견준다(`check` — 0 받음 · 1 받지 않음 · 2 사용법 · 3 읽지 못함). `check` 는 받을 때 스위트 출력 · 리뷰어 원문 파일이 담당자가 쓴 것이라는 줄을 함께 낸다. `check` 는 `--no-fetch` 가 없으면 `git fetch origin` 을 한다. `--tested` 는 여러 PR 을 합쳐 한 번 돌린 전체 테스트를 이 PR 의 결과로 쓸 때 이 PR 까지 합친 커밋이다(쓰는 법은 `references/merge-order.md` 의 「묶음 시험」).
- `scripts/conductor_ledger.py` — 기계 상태 · 자원 폴더(`resource-dir`) · 자원 정리(확인 없이 치우는 것은 버릴 것(합친 사본 · 리뷰 묶음 · 자원 폴더 항목)뿐 — 사용자 worktree 는 깨끗하고 등록된 것만 `--force` 없이 지우고, 리더 세션의 자리는 지우지 않으며, 브랜치는 그대로) · 마지막 보고를 받은 담당자의 자리 거두기(`cleanup --agent <이름> [--abandon]` — `agent-<번호>` worktree · 임시 폴더 · 자원 줄 · agent 줄을 한 번에. 이름을 붙인 worktree 에서 일했거나 다른 일의 브랜치(에픽 브랜치 등)에 서 있으면 아무것도 지우지 않고 1 로 끝난다. 계획 · 구현 · 머지 준비 담당자의 임시 폴더는 남긴다. `--abandon` 은 멈춘 담당자를 이어 부르지 않을 때) · 설계문서 기록 절 · 미룸 답 줄 · 넘김 확인 줄 · 끝내기 관문(`defer-answer` · `handoff-confirm` · `finish-check` — 옛 형식과 team 형식에 모두 쓴다. `finish-check` 의 종료 코드는 0 남은 넘김 없음 · 1 있음 · 3 읽지 못함) · 통합 리뷰 묶음(열린 에픽 브랜치는 상태 계산과 같은 규칙으로 — 기본 브랜치 블록에 더해 블록을 잇는 로드맵 사본이 더한 브랜치도 · 함께 진행된 에픽의 설계 의도 `intents.md`) · 공유 스위트 잠금 경로(`suite-lock`) · 실행 원장마다 마지막 고친 시각과 마지막 줄(`progress`). `--session` 을 주지 않으면 이 세션의 번호를 스스로 읽습니다. 기계 상태의 `## 작업` 표는 로드맵 밖 일(수리 PR · 정리 일)까지 한 곳에 담고, 상태 보기가 그 표와 돌고 있는 큰 작업 수 · 권장 수(`parallel_default` — 로드맵 frontmatter · 레포 설정 파일 순, 없거나 깨졌으면 3 — 기본값이지 상한이 아니다) · 스위트 잠금을 함께 보인다. team 형식(로드맵 머리말 `layout: team`)의 과제 폴더 안 파일을 `--spec` 으로 받으면 `record` · `flush` · `defer-answer` · `handoff-confirm` 은 그 과제 INTENT.md 의 결정 기록에 쓰고(과제 폴더 밖 산출물의 `defer-answer` 는 `--roadmap` 이나 문서의 `roadmap:` 으로 형식을 가른다), `write-sections` 는 쓰지 않고 알린다(판정은 결과 파일의 `Ruling:` 줄, 구현 대조는 결과 파일의 AC 줄과 받음 줄이 대신한다).
- `scripts/ledger_lock.py` — 기계 상태를 읽어 고쳐 쓰는 사이를 한 번에 한 프로세스만 지나게 하는 잠금입니다(`conductor_ledger.py` 가 부릅니다). 잠금 파일을 만들지 않고, 쥔 프로세스가 죽으면 풀립니다. 잠금을 걸 수 없는 파일 시스템이면 한 줄을 내고 잠금 없이 갑니다.
- `scripts/reclaim.py sweep [--repo <레포>] [--dry-run]` — 만든 세션이 끝난 qg 담당자의 worktree · 짝 임시 폴더와 qg 코드 사본을 가려 지우고, 조건이 하나라도 어긋나거나 확인하지 못한 것은 까닭과 함께 `남김` 으로 냅니다. 세션의 첫 맞추기(`conductor_sync.py`)와 qg 의 시작이 부릅니다. `--dry-run` 은 지우지 않고 지울 것만 냅니다. 브랜치는 지우지 않습니다. 종료 코드 0 · 4 레포를 읽지 못함.
- `scripts/conductor_toc.py files · step` — 지휘 차례(`references/conducting.md`)의 걸음 표를 읽어 지시서 경로를 냅니다(`files --kind all|step|extra|manual` 은 절대경로 한 줄씩, `step --stage "<단계>"` 는 `<번호>\t<이름>\t<절대경로>`). 읽기 전용입니다. 종료 코드 0 · 1 맞는 걸음 없음 · 3 차례를 읽지 못함.
- `scripts/conductor_sync.py --roadmap <로드맵> [--session <세션>] [--takeover]` — 지휘 걸음 1(맞추기)의 정해진 차례를 명령 하나로 돕니다. 직접 쓰지는 않고 지금 스크립트를 불러 쓰게 합니다 — 표지 · PR 캐시 · 상태 브랜치를 쓰고, `git fetch` · `gh` · `hc` 를 부릅니다. 구간마다 한 줄을 내고 이상이 있는 구간만 원문을 냅니다. 멈추면 그 구간의 종료 코드로 끝납니다(세션 번호 없음 3 · 다른 세션이 쥠 5 · 기계 상태 읽기 불가 3 · 사용법 2 · 그 밖에는 멈춘 구간이 낸 종료 코드). 구간으로 앞 세션의 질문 창 내리기 · 세션 담당자 가르기(내 자식 · 다른 터미널의 담당자 · 끝난 담당자) · 지난 시간과 자리 글이 있습니다. 표지를 새로 잡거나 넘겨받은 실행은 끝난 qg 담당자의 worktree · 임시 폴더와 qg 코드 사본을 지웁니다(`reclaim.py`).
- `scripts/conductor_note.py write · show` — 리더의 자리 글(`position.md`)을 쓰고 보고, 기계 상태를 마지막으로 쓴 때부터 지난 시간을 냅니다. 쓰기는 표지를 쥔 세션만 합니다. 종료 코드 0 · 2 받은 글의 절이 어긋남 · 3 세션 번호 없음 · 5 표지를 쥔 세션이 아님.
- `scripts/resume_notice.py` — 새 세션으로 끊고 잇기 좋은 자리에서 지시서(`references/conducting-resume.md`)의 경로를 알리는 줄을 짓습니다. `conductor_ledger.py`(담당자 등록 · 에픽 정리)와 `conductor_note.py`(지난 시간 줄)가 부릅니다.
- `agents/integration-reviewer.md` — 쓰기 권한 없는 통합 리뷰어(`Read, Grep, Glob`).
- spec-review 게이트의 「수정 필요」 갈래 — 로드맵 에픽의 설계문서면 「이 에픽 다시 설계」(같은 묶음으로 brainstorming 을 다시) 와 재분해(「로드맵 다시 잡기」) 를 고를 수 있습니다. 재분해 신호는 열린 목록입니다(`references/redecompose.md` 1).
- `scripts/roadmap_write.py create · update · extract` — 로드맵 잡기가 승인받은 분해안 표(`## 분해안`, 칸 열하나)로 로드맵과 에픽 묶음을 쓰고(create), 재분해 때 바뀐 블록과 그 묶음만 다시 쓰고(update), 로드맵에서 표를 거꾸로 뽑습니다(extract). update 는 새 에픽 번호가 문자마다 최댓값 다음부터 빈틈없이 이어져야 하고, 「…」 인용은 재분해 이력의 번호 판정에서 뺍니다. create 는 상태 파일 `## 생성 기록` 에 적힌 파일만 덮어쓰고, 자기 것이 아닌 `<id>.md` 를 덮어쓰게 되면 쓰기 전에 거부합니다. 검증이 실패하면 새로 만든 파일은 지웁니다. `--audit` 은 `--brief` 경로의 `.md` 를 `.audit.md` 로 바꾼 파일이어야 하고(아니면 사용법 오류 2), update 는 묶음 번호 순서만 다른 표를 바뀜으로 세지 않습니다. 쓴 직후 `roadmap_status.py --json` 의 `format_errors` · `unassigned` · `orphans` · `unknown_ids` 중 하나라도 비지 않으면 쓴 것을 원래 바이트(파일 모드 포함)로 되돌리고 1 로 끝납니다. 머지된 에픽은 바꾸지 않고 사라진 번호는 다시 쓰지 않습니다. 재분해 절차는 `references/redecompose.md` 에 있습니다.
- `scripts/roadmap_write.py create --layout team · check --layout team · original --brief · common-docs · job new` — team 형식(로드맵 머리말 `layout: team`)의 팀 폴더를 만듭니다. `create --layout team` 은 로드맵 · `RULES.md` · 원자료 사본 `intent/original.md` · 에픽마다 `jobs/<번호>/INTENT.md` · `sources.md` · `results/` 를 한 거래로 쓰고, 로드맵 폴더에 없으면 역할 문서 둘(`leader` · `worker` 의 `CLAUDE.md`)과 `HANDBOOK.md` 를 틀에서 깝니다(있는 파일은 바이트를 바꾸지 않고 `.claude/` 아래에는 쓰지 않습니다). `original --brief <brief> --out <로드맵 폴더>` 는 framing audit · brief · brief audit 의 사용자 말을 출처 커밋과 함께 `original.md` 끝에 덧붙이고, `job new` 는 단순 작업의 과제 폴더를 만듭니다(지시 원문은 표준 입력 그대로). team 형식의 `update` 는 있던 INTENT.md 를 다시 쓰지 않습니다 — 과제의 목표 · 범위 · 지시 원문 범위가 바뀌어 손으로 고칠 것이 있으면 그 글을 내고 4 로, 없으면 0 으로 끝납니다(지시 원문 범위만 다르면 아무것도 쓰지 않고 4 입니다). team 형식의 `update` 도 머지되거나 끝난 에픽은 바꾸거나 지우지 않습니다 — 지시 원문 범위만 바꾼 표도 같습니다. `create` 에 `--layout team` 을 주지 않으면 옛 형식(에픽마다 묶음 파일)으로 만들고, 지휘 절차는 두 형식을 다 다룹니다. `check --layout team` 은 승인 전에 그 형식의 분해안 표를 세고, `--out <로드맵 폴더>` 를 함께 주면 에픽마다의 지시 원문과 어느 에픽도 맡지 않은 줄을 냅니다. `common-docs` 는 역할 문서 둘과 `HANDBOOK.md` 가운데 기준 ref 에 없는 것을 내어 로드맵과 같은 커밋 · PR 에 싣게 합니다. 로드맵 잡기와 에픽 하나짜리 길은 사용자가 새 형식(team 형식)으로 해 달라고 말했을 때만 이 형식으로 만들고, 말하지 않으면 묻지 않고 옛 형식(묶음 파일)으로 만듭니다. 역할 문서는 알림이고 지킬 파일 셋은 결과를 받을 때 스크립트가 거절한다 — 역할 문서의 하지 않을 일은 도구를 막지 않습니다. 형식은 `references/team-files.md` 에 있습니다.
- `scripts/team_layout.py check --roadmap <로드맵>` — team 팀 폴더의 구조와 원자료 사본의 세 검사(줄 범위 · 덧붙이기만 · 출처와 바이트 같음)를 한 번에 봅니다. 읽기만 합니다. 종료 코드 0 통과 · 1 어긋남 · 2 사용법 · 3 검사 불가(어긋남보다 앞섭니다). 파일이 없거나 가리키는 파일이 없는 링크면 어긋남(1)이고, 권한 같은 오류로 읽지 못하면 검사 불가(3)입니다. 출처와 바이트 같음은 원자료 사본의 출처 줄이 적은 커밋을 읽어 견줍니다. squash · rebase 머지나 고쳐 쓴 브랜치로 그 커밋을 읽지 못하면 덧붙이기 검사와 같은 기준(`--base <ref>`, 없으면 기본 브랜치)의 같은 파일 · 같은 줄과 견줘, 같으면 통과하고 알림 줄을 냅니다. 다르거나 기준에 그 파일이 없거나 기준을 모르면 검사 불가(3)이고 무엇과 견줬는지를 적습니다. 덧붙이기 검사도 기본 기준을 모르면(`origin/HEAD` 가 없다) 검사 불가입니다 — `--base <ref>` 로 기준을 주거나 `git remote set-head origin -a` 로 기본 브랜치를 정합니다. 생성기 명령도 `--base <ref>` 를 받고(`update` 는 검사 앞의 머지 상태 계산이 기본 브랜치를 써서 기본 브랜치를 모르면 `--base` 를 줘도 멈춥니다), 검사 불가면 `create --layout team` · `update` · `original` 은 쓰지 않고 멈추며(종료 코드 1) `job new` 는 검사 불가 줄을 화면에 내고 끝납니다. 원자료 사본을 만들기 전에 출처 파일을 기본 브랜치에 커밋해 두거나 머지 커밋으로 머지하면 출처 커밋이 남습니다. 출처 커밋이 지금 HEAD 의 이력에는 있고 기준의 이력에는 없으면 지금 HEAD 의 그 파일에도 같은 줄이 있어야 받습니다.
- `scripts/roadmap_write.py job sync --result <결과 파일>` — team 형식의 결과 파일을 맞춥니다. 없으면 머리를 만들고(`--role` · `--bundle-at` · `--job-at`), 끝 줄이 없는 파일에 `--bundle-at` · `--job-at` 을 함께 주면 머리의 두 커밋을 새 값으로 고치고(`--rules-at` — 팀 규칙을 읽은 상태 브랜치 커밋 — 은 그 둘과 함께만 받아 머리 `rules_at` 에 적고, 둘만 주면 옛 `rules_at` 줄을 지웁니다), `--ledger` · `--plan-file` 을 주면 superpowers 구현 원장의 끝난 Task · `Ruling:` 줄 가운데 없는 것만 덧붙이며, `--end <커밋>` 이면 끝 줄을 답니다. 끝 줄이 있는 파일은 고치지 않습니다. 종료 코드 0 · 1 쓰지 않음 · 2 사용법.
- `scripts/job_results.py check --roadmap <로드맵> --job <과제> --result <결과 파일 이름>` — 결과 대조. 과제 브랜치 끝의 결과 파일을 아홉 가지(끝 줄 · head · 더 새 시도 · 수용 기준 줄 또는 산출물 줄 등)로 봅니다. 종료 코드 0 통과 · 1 거절 · 2 사용법 · 3 검사 불가이고, 통과하면 리더가 그 과제 INTENT.md 의 결정 기록에 적을 받음 줄(`- 결과 받음 · …`)을 냅니다. 읽기만 합니다.
- `scripts/team_rules.py check --roadmap <로드맵> [--ref <ref>]` · `candidates` — 팀 규칙 파일과 공통 규칙 파일의 줄 꼴 · 조건 값 · 바이트 예산 · 같은 규칙 글의 중복을 검사하고(`check`), 출처가 둘 이상인 승격 후보를 냅니다(`candidates`). 읽기만 합니다. 기본은 작업 폴더의 파일을 읽고 `--ref` 를 주면 그 커밋의 파일을 읽습니다. 종료 코드 0 통과 · 1 어긋남 · 2 사용법 · 3 검사 불가입니다. 리더가 규칙을 고친 뒤 돌립니다(리더 역할 문서 틀의 한 줄 — 이미 깐 레포는 손으로 더합니다).
- `scripts/start_bundle.py --roadmap <로드맵> --job <과제> --stage <단계> [--plan <n>] [--role <역할>]` · `--role leader` — 일꾼이 시작할 때 받는 묶음입니다. `--role` 을 주지 않으면 `design` 은 leader, `plan` · `implement` 는 worker 가 맡습니다. 기준 커밋의 역할 문서 · 규칙(두 파일 통째로) · 검수 기준(REVIEW.md, 검수 단계만)을 싣고 원자료는 `<커밋>:<경로>` 와 줄 범위로 가리키며, 묶음이 낸 맞추는 명령으로 첫 줄의 두 커밋과 규칙을 읽은 커밋을 일꾼이 결과 파일 머리에 옮깁니다. 셸이 있는 일꾼은 받은 명령으로 직접 돌리고, 셸이 없는 일꾼에게는 리더가 출력을 임시 파일로 받아 경로를 넘깁니다. 읽기만 하고 레포에 남기지 않습니다. 종료 코드 0 · 1 멈춤 · 2 사용법 · 3 검사 불가입니다.
- `scripts/conductor_ledger.py ask-head · record --human · human-check` — team 형식 로드맵의 사람 줄(`spec 승인` · `계획 검토` · `흐름 승인` · `걸음 건너뜀`)과 관문입니다. 사람 줄은 사람이 질문 창에서 고른 답으로만 적히고, 시작 묶음과 결과 대조가 그 줄을 세션 기록과 대조해 승인 없는 계획 · 구현을 내주지도 받지도 않습니다. 리더가 `ask-head` 로 질문 머리를 받아 질문에 붙이고 답이 오면 `record --human` 으로 적으며(고른 글을 인자로 받지 않습니다), `human-check` 가 PR 전에 그 과제의 사람 줄마다 판정을 보입니다. 끄는 길은 레포 설정의 `human_gate: 끔` 하나이고, 꺼지면 줄의 유무만 보며 시작 묶음 · 결과 대조 · 상태 보기가 「사람 줄 대조가 꺼져 있다」 를 알립니다. 읽는 칸과 판은 `dependencies.md` 의 세션 기록 절이고, 줄의 꼴 · 판정 · 막지 못하는 것은 `references/team-files.md` 입니다.
- `scripts/workflow_superpowers.py` — 다른 작업 방식(superpowers)의 꼴을 읽는 한 곳입니다. 계획의 task 절과 구현 원장의 완료 줄 · 판정 줄을 읽고, `place` 는 설계 · 계획을 둘 자리(`jobs/<과제>/design.md` · `plan-<n>.md`)를 일러 주는 문장 한 줄을 냅니다. 읽기만 합니다.
- `scripts/lookout_collect.py` · `lookout_doc.py` · `lookout_epics.py` · `lookout_github.py` · `lookout_sessions.py` · `lookout_install.py` — Lookout 화면의 스크립트입니다. `lookout_install.py` 는 Lookout mod 를 herdr 의 mod 폴더에 넣고 열고, 나머지는 화면에 보일 로드맵 · 에픽 · 세션 · GitHub 정보와 문서 본문을 모읍니다. 아래 「Lookout」 절에 있습니다.

team 형식 로드맵의 단계는 과제 폴더 · 결과 파일 · INTENT.md 의 결정 기록과 git 으로 셉니다 — 설계 흐름은 설계 중 · 계획 · 구현 중 · 구현 끝, 설계 없는 흐름은 진행 중 · 결과 받음이고, 「구현 끝」 · 「결과 받음」 은 대조를 다시 통과하고 낡지 않은 받음 줄이 있을 때만입니다. 머지 판정과 PR · 머지됨 · 일부 머지는 옛 형식과 같습니다. 단계 표 · 진행 숫자 · 알림(결과 있음 · 받음 없음 · 받은 뒤 바뀜 · 막힘 · 예약 밖 변경 등)은 `references/team-files.md` §10 에 있고, 알림은 종료 코드를 바꾸지 않습니다. 로드맵 블록이 아닌 단순 작업 과제(`kind: task`)는 에픽 지도와 따로 「로드맵 밖 과제」 로 셉니다 — 현황(`control_plane.py show`)에 그 절이 보입니다. 일하는 동안 규칙 파일 · 역할 문서가 바뀌어 일꾼이 받은 시작 묶음이 낡으면 「묶음 낡음」 알림이 그 결과 파일 이름과 바뀐 파일을 보이고, 낡았는지 재지 못하면 「묶음 낡음을 재지 못했다」 로 알립니다. 옛 형식 로드맵의 계산과 출력은 그대로입니다.

경로 예약 겹침과 다른 에픽이 예약한 파일의 편집은 경고가 아니라 정보입니다 — 종료 코드를 바꾸지 않고, 에픽은 병렬로 갑니다. 충돌은 머지 때 풉니다(나중에 머지하는 PR 이 main 을 merge 하고, 건너뛸 수 없으면 스위트를 다시 돌립니다 — `references/merge-order.md`).

머지 메시지로 머지됨을 판정할 때는 브랜치 이름만 봅니다 — 머지된 PR 과 같은 이름으로 다시 만든 브랜치나 다른 owner 의 같은 이름 브랜치도 머지됨으로 보일 수 있습니다.

종료 코드는 `roadmap_status.py` 가 0 이상 없음 · 1 경고 · 2 사용법 오류 · 3 검사 불가 · 4 로드맵이 아직 기본 브랜치에 없음이고, `check_bundle_coverage.py` 가 0 빠진 번호 없음 · 1 빠진 번호 있음(`--plan` 은 계획에 없는 AC, `--impl` 은 미룸 · 빠짐 경고) · 2 사용법 오류 · 3 검사 불가입니다. `control_plane.py show --tasks` 도 4 를 낼 수 있습니다. `roadmap_write.py` 는 0 성공 · 1 쓰지 않음 · 2 사용법 오류 · 3 읽지 못함(`common-docs`) · 4 사람이 손으로 고칠 것이 남음(team 형식의 재분해 — 다른 바뀜은 쓴 뒤이고, 지시 원문 범위만 다르면 아무것도 쓰지 않은 채)입니다. 로드맵 블록 · 묶음의 칸과 주인은 `references/roadmap-ontology.md`, team 형식의 파일은 `references/team-files.md` 에 있고, 블록을 읽는 코드는 `scripts/roadmap_model.py` 입니다.

### 리더 상태 브랜치

로드맵마다 브랜치 `conductor/<로드맵 폴더 이름>` 이 하나 있습니다. 코드는 없고 기본 브랜치에 머지하지 않으며, 스크립트만 씁니다(체크아웃하지 않고 손으로 커밋하지 않습니다). 거기에 현황 `STATUS.md` 가 삽니다.

- `scripts/conductor_status.py show` — 이 한 명령으로 다른 로드맵과 닿는 것 · 기다리는 질문을 봅니다. `sync` 는 STATUS 를 다시 계산해 올리고, `waiting add` · `waiting clear` 는 기다리는 질문 줄을 더하고 지웁니다. `waiting lower-others` 는 다른 세션이 건 질문 창 줄을 내리고 지운 줄을 냅니다.
- 로드맵 사이의 소통은 리더 세션끼리 직접 합니다.
- `scripts/conductor_branch.py ensure · delete` — 브랜치를 만들고 지웁니다. 지우기는 확인 없이 돌리면 둘의 수(남은 대기 줄 · 안 올린 규칙 고침)와 「수를 센 끝」 만 내고, `--confirmed` 로 그 끝을 다시 주면 로컬 끝 · 원격 끝이 모두 그 끝일 때만 지웁니다(원격은 그 끝에 건 조건 지우기 `--force-with-lease` 입니다 — 이력을 덮는 올리기가 아닙니다).
- 끄는 길 — `.devbrew.md` 의 `state_branch: 끔`. 끄면 `ensure` · `sync` · `waiting` · `rules-add` · `rules-drop` · `rules-reset` · `rules-branch` · `confirm` 은 쓰지 않고 「상태 브랜치가 꺼져 있다」 를 내며 0 으로 끝나고(대기 줄은 기계 상태에 쌓습니다), `show` 는 계산되는 줄만 냅니다. `delete` 는 끈 상태에서도 돕니다(남은 브랜치를 치우는 길 — 표지와 `--confirmed <수를 센 끝>` 이 있어야 지웁니다). 절차와 종료 코드별 할 일은 `references/conductor-state-branch.md`.
- 다른 레포에서 — 브랜치를 만들기 전에 그 레포의 브랜치 규칙 문서(`docs/git-workflow/branch-strategy.md`)의 이름 정규식을 읽습니다. 문서가 없으면 그대로 만듭니다. 그 규칙이 `conductor/…` 를 받지 않으면 만들지 않고 알립니다 — 규칙 문서에 갈래를 더하거나 `state_branch: 끔` 으로 끕니다.

**리더가 쓰는 자리(team 형식).** team 형식 로드맵(머리말 `layout: team`)이면 리더가 쓰는 것도 이 브랜치에 삽니다 — 안 올린 규칙 고침(`RULES.md` 사본과 그 사본이 출발한 기본 브랜치 커밋 `rules-base.md`)과 대기 줄(`pending.md`). 함수는 `scripts/leader_seat.py` 에 있고 명령줄은 `conductor_branch.py` 의 하위 명령입니다.

- `rules-add` · `rules-drop` · `rules-reset` — 규칙 줄을 사본에 더하고 빼고, 사본을 지워 기본 브랜치의 규칙으로 돌아갑니다. 사본이 없으면 기본 브랜치의 글에서 만듭니다. 다음 시작 묶음부터 사본의 글이 실리고, 맞추는 명령이 `--rules-at` 을 실어 결과 파일 머리 `rules_at` 에 그 커밋이 적힙니다 — 「묶음 낡음」 은 팀 규칙을 그 커밋의 글과 견줍니다.
- `rules-branch --branch <브랜치>` — 기본 브랜치 끝 위에 규칙 파일만 사본의 글로 바꾼 커밋 하나를 로컬 브랜치로 만듭니다(올리지 않습니다). PR 과 머지 전 확인은 지금 절차 그대로이고 머지는 사용자가 승인합니다. 사본이 기본 브랜치와 갈라졌으면 만들지 않고 차이를 보입니다. 머지되어 같아지면 `sync` 가 사본을 지웁니다.
- `confirm` — 상태 브랜치에 남이 올린 규칙 · 대기 줄 고침을 커밋마다 차이와 함께 보이고 `확인할 끝: <40자>` 를 냅니다. 이 기계가 쓴 것으로 적힌 고침 목록이 있으면 그 목록과 확인할 끝도 함께 냅니다. 사용자가 받아들이면 `--confirmed <40자>` 로 기계 상태의 「확인한 끝」 절에 기록합니다. 그 전까지 규칙은 기본 브랜치의 글을 읽고 그 줄은 옮기지 않습니다.
- 대기 줄 — `conductor_ledger.py` 의 `add --section "쌓인 기록"` · `pending` · `drop` · `flush` 가 상태 브랜치의 `pending.md` 를 다룹니다. 로컬에 브랜치가 없으면 `add` · `drop` · `flush` 는 쓰기 전에 원격에서 한 번 받아 봅니다. 받지 못하면 `add` 는 기계 상태에 쌓고 알립니다. `drop` · `flush` 는 원격에 있는 것을 알면 아무것도 바꾸지 않고 3 으로 멈추고, 없거나 확인하지 못했으면 기계 상태의 줄만 다룹니다. `pending` 은 네트워크를 쓰지 않고 마지막으로 받아 둔 끝에서 읽습니다. 사람 줄 관문이 켜져 있으면 사람 줄은 넣지 않고 `flush` 가 건너뛰어 셉니다.

### 상태줄

에픽 단계 요약 · 경고 수 · 마지막 fetch 경과 · 진행 중 컨텍스트 쌓기의 조사 수를 Claude Code 상태줄 한 줄로 늘 볼 수 있습니다. 예: `2026-10-11-persistent-explore-pm-decompose · 설계 2 · 구현 1 · 준비 3 · 경고 없음 · 받은 지 12분`. 자세히는 `/spec-distill:roadmap-status`(에픽 하나는 `<로드맵> <에픽>`), 리더 세션의 작업 목록은 `python3 <플러그인>/scripts/control_plane.py show --tasks <로드맵>` 의 줄(`<제목>` 탭 `<pending|in_progress|completed|keep>`)로 맞춥니다. 끝에 탭 없는 한 줄(`동시에 갈 수 있는 준비 에픽: …`)이 붙을 수 있다 — 작업이 아니라 병렬 판단 신호다.

플러그인이 대신 켜 줄 수 없습니다 — 메인 `statusLine` 은 사용자 · 프로젝트 설정만 정합니다. 직접 켭니다.

1. 아래 스크립트를 `~/.claude/devbrew-statusline` 로 저장합니다. 버전 붙은 플러그인 폴더를 박아 두지 않고, 실행할 때마다 설치된 spec-distill 을 찾습니다(Claude Code 가 설치 기록 `plugins/installed_plugins.json` 의 `installPath` 에 적은 폴더 — 2026-10-15 · 2.1.299 실측). 못 찾으면 빈 줄이 아니라 `상태줄 꺼짐 — 플러그인을 못 찾음` 을 냅니다. 로드맵도 진행 중 컨텍스트 쌓기도 없으면 빈 줄입니다.

<!-- control-plane-statusline:begin -->
```sh
#!/bin/sh
d="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
p=$(grep -o '"installPath": *"[^"]*/spec-distill/[^"]*"' "$d/plugins/installed_plugins.json" 2>/dev/null | head -n 1 | sed 's/.*"\([^"]*\)"$/\1/')
if [ -n "$p" ] && [ -f "$p"/scripts/control_plane.py ]; then
  exec python3 "$p"/scripts/control_plane.py statusline
fi
echo "상태줄 꺼짐 — 플러그인을 못 찾음"
```
<!-- control-plane-statusline:end -->

2. 사용자 설정 `~/.claude/settings.json` 에 넣습니다(devbrew 레포의 프로젝트 설정에는 커밋하지 않습니다):

```json
{ "statusLine": { "type": "command", "command": "sh ~/.claude/devbrew-statusline" } }
```

이미 상태줄을 쓰고 있으면 기존 명령 뒤에 이어 붙입니다 — 상태줄 입력(JSON)을 두 명령에 똑같이 넘깁니다:

```sh
in=$(cat); a=$(printf '%s' "$in" | <기존 명령>); b=$(printf '%s' "$in" | sh ~/.claude/devbrew-statusline); printf '%s  %s\n' "$a" "$b"
```

캐시는 `<git 공용 디렉토리>/devbrew/control-plane.json` 하나이고 레포 파일과 git 상태는 바꾸지 않습니다. 상태 계산이 실패하면 `검사 불가` 조각이 붙습니다 — 「없음」과 섞지 않습니다.

상태줄 한 번은 3초 안에 끝납니다. 넘으면 그 레포에서 마지막으로 낸 줄 뒤에 ` · 시간 초과` 를 붙여 내고, 낸 적이 없으면 `상태줄 — 시간 초과` 를 냅니다. 로드맵이 많거나 커서 첫 계산이 3초를 넘으면 `/spec-distill:roadmap-status` 를 한 번 부르면(30초 안) 같은 캐시가 채워집니다 — 다만 캐시는 브랜치나 origin/main 이 움직일 때마다 다시 계산되므로, 계산이 늘 3초를 넘는 레포에서는 상태줄에 ` · 시간 초과` 가 자주 붙습니다. 스크립트는 자기 하위 프로세스에 시간 제한을 두어 스스로 묶습니다. Claude Code 가 상태줄 실행을 도중에 버릴 때 그 자식을 끝내는지는 재지 않았습니다. 컨텍스트 쌓기 상태 파일은 일반 파일만 64 KiB 까지 읽고, 넘거나 링크 · 파이프면 `셀 수 없음` 으로 보입니다.

## Lookout

Lookout 은 herdr 앱 안에서 뜨는 현황 화면입니다. 레포 · 로드맵 · 에픽 · 세션의 지금 상태를 보입니다.

- 보이는 것 — 화면 넷
  - 홈 — 가장 오래 기다린 세션, 에픽 진행(단계 막대 · 로드맵별 점), 작업 중인 세션, 레포마다 GitHub 의 열린 PR(고칠 것 · 리뷰할 것 · 머지 준비 · 기다리는 중 · 초안).
  - 입력 대기 — 사람을 기다리는 세션을 오래 기다린 차례로. 고른 세션의 대기 사유 · 기다린 시간 · 질문의 선택지가 보입니다. 선택지는 보이기만 하고 세션에 입력을 보내지 않습니다.
  - 전체 보드 — 로드맵마다 단계 칸(대기 · 설계 · 계획 · 구현 · 완료)에 에픽 카드(번호 · 제목 · 단계 · 머지 수 · 맡은 세션).
  - 세션 — 레포 › 로드맵마다 세션의 상태 · 역할 · 모델과 effort · 컨텍스트 · 마지막 답의 첫 줄.
  - 레포가 여럿이거나 다른 머신에 있어도 같은 화면에 보입니다.
- 여는 법
  - `/spec-distill:lookout-open` — Lookout mod 가 없으면 herdr 의 mod 폴더(`<herdr 홈>/mods/lookout`)에 넣고, 깔린 판이 플러그인 판과 다르면 새 판으로 바꾼 뒤 엽니다. 이미 떠 있으면 그대로 둡니다. Lookout 이 넣지 않은 같은 이름의 폴더가 있으면 건드리지 않고 멈춥니다.
  - 한 번 넣은 뒤에는 herdr 명령 창에서도 엽니다 — 「Lookout 열기」(덮개로) · 「Lookout — 탭으로 열기」(탭으로).
- 떠 있는 블록으로 두기 — 플러그인이 레이아웃을 고치지 않습니다. 쓰는 레이아웃 파일의 `floating` 목록에 직접 넣습니다.

  ```json
  "floating": [ { "id": "lookout", "content": { "mod": "lookout" }, "edge": "right", "align": "start" } ]
  ```

  - `edge` 는 `top` · `right` · `bottom` · `left`, `align` 은 그 가장자리를 따라 `start` · `center` · `end` 입니다. 옆 가장자리(`left` · `right`)에서는 `"peek": <px>` 로 서랍처럼 둘 수 있습니다.
  - 꼴은 herdr 설치본의 `AGENTS.md` 「Floating blocks」 절이 정본입니다.
- 다른 머신의 레포 — Lookout 은 그 머신에서 수집기를 돌려 읽습니다. 그 머신에도 spec-distill 과 `python3` 가 있어야 합니다.
- herdr 앱(`herdr-app`)이 필요합니다 — 아래 「Prerequisites」 의 herdr 앱 줄을 봅니다. 없으면 `/spec-distill:lookout-open` 이 진입에서 멈춥니다.

## Hooks Installed

설치되는 훅은 압축 직후 알림 하나다(`SessionStart` · `compact`, `hooks/session-progress-notice.py`). 대화가 압축되면 이 세션의 끝나지 않은 컨텍스트 쌓기 · 문서 리뷰 · 로드맵 지휘의 진행 파일 경로를 모델에게 알리고, 없으면 아무것도 내지 않는다. 찾는 자리를 확인하지 못하면 이유와 함께 확인하지 못했다고 알린다.

원장 정리는 리뷰 진입(`scripts/ledger_sweep.py`)이 한다.

## 설정

문서 리뷰 엔진은 값 셋을 쓴다. 정하는 순서는 기본 < 프로필 < 진입 < 환경 변수이고, 바꾼 값은 다음 라운드부터 적용된다. 라운드마다 게이트 둘째 줄에 쓴 값과 그 출처를 밝힌다. 프로필 필드 이름은 환경 변수 이름과 짝이다(`detectors` · `rereview_cap` · `render_cap`).

| 환경 변수 | 프로필 필드 | 뜻 | 기본 |
|---|---|---|---|
| `DEVBREW_DOCREVIEW_DETECTORS` | `detectors` | 탐지 리뷰어 수(1~6) | 1 |
| `DEVBREW_DOCREVIEW_REREVIEW_CAP` | `rereview_cap` | 한 문서의 재리뷰 상한(0~10, 0 이면 재리뷰 없음) | 2 |
| `DEVBREW_DOCREVIEW_RENDER_CAP` | `render_cap` | 조언 목록에 펼치는 지적 수(1~100) | 8 |

진입 skill 이 `advice --cap` 으로 펼치는 수를 넘기면 그 값이 `render_cap` 의 환경 변수보다 앞선다. 정수가 아니거나 범위 밖이면 그 값은 쓰지 않고 이름과 값을 밝히며 멈춘다.

범위 밖 값은 라운드를 시작하지 않고 이름 · 값 · 허용 범위 · 출처를 보인다.

### 레포 설정 파일(`.devbrew.md`)

레포마다 다른 값(문서 폴더 · 테스트 명령 · 동시 작업 권장 수 · 브랜치 접두)은 레포 루트의 `.devbrew.md` 머리말에 적는다. 모델 등급(`model_*` · `effort_*`)과 `codex_profile` 은 모든 레포에 걸리는 사용자 설정 파일(Claude Code 설정 폴더의 `devbrew.md`)에도 적을 수 있다. 파일이 없어도 된다 — 없으면 기본값을 쓴다. 값과 그 출처는 `scripts/repo_defaults.py` 하나가 낸다(`python3 <플러그인 루트>/scripts/repo_defaults.py get <키>` — 출처는 표준 오류에 한 줄).

```markdown
---
specs_dir: docs/superpowers/specs/
plans_dir: docs/superpowers/plans/
roadmaps_dir: docs/superpowers/roadmaps/
intent_dir: docs/superpowers/intent/
parallel_default: 3
branch_prefix: feature/
shared_files: plugin.json, CHANGELOG.md, README.md
rules_budget: 8192
handbook_budget: 16384
state_branch: 켬
# test_command: "<스위트를 한 번 도는 명령>"
# test_failure_pattern: "<실패 줄에서 테스트 이름을 뽑는 정규식 — 묶음이 있으면 첫 묶음>"
# walk_table: <레포 걸음표 파일 경로>
---
```

| 키 | 뜻 | 기본 | 로드맵 머리말 |
|---|---|---|---|
| `specs_dir` | 설계문서 폴더 | `docs/superpowers/specs/` | 받는다 |
| `plans_dir` | 계획 폴더 | `docs/superpowers/plans/` | 받는다 |
| `roadmaps_dir` | 로드맵 폴더 | `docs/superpowers/roadmaps/` | 오류 |
| `intent_dir` | 의도 폴더 | `docs/superpowers/intent/` | 오류 |
| `test_command` | 스위트 대조가 도는 명령. 출력에서 `알림: ` 으로 시작하는 줄은 판정에 쓰지 않고 결과에 따로 보인다 | 없음(러너를 찾는다) | 받는다 |
| `test_failure_pattern` | 실패 이름을 뽑는 정규식 | 없음(알려진 모양) | 받는다 |
| `parallel_default` | 동시에 돌리는 큰 작업의 권장 수(상한이 아니다) | 3 | 받는다 |
| `branch_prefix` | intent-sync 이 만드는 브랜치와 로드맵 에픽 브랜치의 접두 | `feature/` | 오류 |
| `shared_files` | 겹침 판정 · 경로 예약 위반 알림에서 빼는 파일 이름(경로 없이, 한 줄 쉼표 목록) | `plugin.json, CHANGELOG.md, README.md` | 무시하고 경고 |
| `rules_budget` | 팀 규칙 파일(RULES.md)의 바이트 예산(UTF-8) | 8192 | 무시하고 경고 |
| `handbook_budget` | 팀 간 공유 규칙 파일(HANDBOOK.md)의 바이트 예산(UTF-8) | 16384 | 무시하고 경고 |
| `walk_table` | 걸음 보기(`walk_table.py next`)가 읽는 레포의 걸음표 파일(레포 상대경로 — 관문은 이 표로 바뀌지 않는다) | 없음(플러그인 기본 표 `references/walk-table.md`) | 오류 |
| `human_gate` | 사람 줄 관문(`켬` · `끔` 둘뿐, 환경 변수로는 끄지 않는다) | `켬` | 오류 |
| `state_branch` | 리더 상태 브랜치(현황 · 리더가 쓰는 자리)를 쓸지 — `켬` · `끔` | 켬 | 오류 |
| `model_top` | 최상 등급의 모델 — 계열 이름 `fable` · `opus` · `sonnet` · `haiku` 가운데 하나 | `fable` | 오류 |
| `effort_top` | 최상 등급의 추론 강도 — `low` · `medium` · `high` · `xhigh` · `max` 가운데 하나 | `high` | 오류 |
| `model_strong` | 센 등급의 모델 | `opus` | 오류 |
| `effort_strong` | 센 등급의 추론 강도 | `high` | 오류 |
| `model_standard` | 표준 등급의 모델 | `sonnet` | 오류 |
| `effort_standard` | 표준 등급의 추론 강도 | `high` | 오류 |
| `model_light` | 가벼운 등급의 모델 | `haiku` | 오류 |
| `effort_light` | 가벼운 등급의 추론 강도 | `high` | 오류 |
| `codex_profile` | codex 에 `-p` 로 넘길 codex 프로필 이름 — 영문 글자 · 숫자 · `-` · `_` 로 64자까지이고 첫 글자는 영문 글자 · 숫자 | 없음(codex 자기 설정) | 오류 |

등급의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춘다. 리더는 사용자가 직접 연 맨 위 세션이다 — 리더가 Opus 면 표의 Fable 이 Opus 로 바뀌고, 낮췄다는 줄이 보인다. 예외는 사용자가 대화에서 쓰라고 말한 일뿐이고, 설정 파일에 적은 값은 예외가 아니다. 추론 강도는 원래 등급의 값 그대로다. 리더가 Sonnet · Haiku 면 표 그대로 띄운다. 리더 모델을 모르면 표대로 띄우고 비교하지 못했다고 알린다. 설정을 읽지 못했을 때 리더가 Opus 면 모델 칸을 비우지 않고 Opus 와 기본 추론 강도로 띄우고 그렇다고 알린다.

옛 키 `interview_dir` 가 있으면 그 값을 읽고 한 줄로 알린다 — 그 폴더는 옛 기록을 읽는 옛 의도 폴더로도 쓴다.

- **기본 브랜치에 머지된 판만 읽는다**(`origin/HEAD` 가 가리키는 커밋의 `.devbrew.md`). 작업 브랜치에서 고친 값은 그 PR 이 머지된 뒤에 적용된다 — 작업 브랜치가 자기 검사 범위를 바꾸지 못하고, 어느 worktree 에서 불러도 같은 값이 나온다. 작업 트리에만 있으면 「아직 기본 브랜치에 없다 — 기본값을 쓴다」를 알린다. 기본 브랜치를 모르면 기본값을 쓰고 출처를 「기본값(기본 브랜치 없음 — 설정 파일 못 읽음)」으로 낸다.
- **값이 정해지는 순서**: 로드맵 머리말(그 로드맵에만) > `.devbrew.md` > 사용자 설정 파일 > 기본값. 출처는 `로드맵` · `레포 설정@<커밋 8자>` · `사용자 설정(<경로>)` · `기본값` 으로 보인다. 사용자 설정 파일은 `CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 홈의 `.claude` 폴더의 `devbrew.md` 다 — 작업 트리의 그 파일을 바로 읽고, git 레포 밖에서도 읽는다. 등급 키 여덟과 `codex_profile` 만 받는다. 그 파일의 오류(받지 않는 키 · 틀린 값 · 깨진 머리말)는 등급 키 · `codex_profile` 을 물을 때만 멈추고, 다른 키를 물을 때는 그 파일 없이 값을 내며 「사용자 설정 경고:」 줄로 알린다. 기계 상태 파일은 설정 층이 아니다 — 검사받는 하위 agent 도 쓸 수 있다. 스위트 대조(`merge_check.py run`)가 테스트 명령을 몰라 멈추면(종료 코드 6) 리더가 사용자에게 물은 답을 그 호출의 인자(`--test-command` · `--test-failure-pattern`)로만 넘긴다 — 출처 「이 호출의 인자(사용자 답)」, 레포 설정 파일에 올리자고 알린다.
- **키는 위 스물셋뿐이다.** 모르는 키 · 같은 키 둘 · 층이 받지 않는 키(위 표의 「오류」) · 못 읽는 머리말(BOM · 닫히지 않음 · `---` 뒤 공백)은 각각 다른 오류로 멈춘다. 폴더 키는 레포 상대경로만 받고 레포 루트 · `.git` 아래는 받지 않는다. `parallel_default` 가 1 이상의 정수가 아니면 기본 3 으로 세고 알린다. `shared_files` 가 비었거나 빈 원소 · `/` 가 든 원소가 있으면 기본 셋으로 세고 알리고, 로드맵 머리말에 적혔으면 그 값은 무시하고 알린다. `rules_budget` · `handbook_budget` 이 1 이상의 정수가 아니면 기본값으로 세고 알리고, 로드맵 머리말에 적혔으면 그 값은 무시하고 알린다. `state_branch` 가 `켬` · `끔` 이 아니면 오류로 알리고 상태 브랜치를 쓰지 않는다. `.devbrew.md` 에 다른 오류(모르는 키 · 깨진 값)가 있을 때도 쓰지 않는다 — 읽지 못한 설정으로 원격에 쓰지 않는다. 로드맵 머리말의 `layout` 은 설정이 아니라 형식 표시다(`references/team-files.md`).
- **따옴표 규칙**: 값에 `#` 이 들어가면 값 전체를 따옴표(`"…"` 또는 `'…'`)로 감싼다. 따옴표 없는 값의 ` #` 은 주석과 헷갈리므로 오류다. `#` 으로 시작하는 줄은 건너뛴다. `shared_files` 는 이름 하나에 ` #` 가 들어도 쉼표 목록 값 전체를 감싼다(예: `shared_files: "note #1.md, README.md"`).
- `.devbrew.md` 는 일반 파일이어야 한다 — 기본 브랜치 트리에서 심볼릭 링크이거나 Git LFS 포인터면 읽지 않고 멈춘다.
- `branch_prefix` 는 그 레포의 브랜치 규칙 문서(`docs/git-workflow/branch-strategy.md`)와 맞춘다 — 스크립트가 둘을 견주지 않는다.

### 지원하는 흐름

- 지원하는 레포는 `origin` 이 GitHub(gh 가 다루는 호스트)인 레포다. gh 를 쓰는 진입은 `origin` URL 에서 호스트 · owner · repo 를 뽑지 못하거나 gh 가 그 레포를 다루지 못하면 이유를 보이고 멈춘다.
- devbrew 는 `origin` 의 기본 브랜치(`origin/HEAD`)와 `origin` 의 PR 만 본다. fork 의 부모 레포로 PR 을 내는 흐름과 원격 없는 로컬 레포는 지원하지 않는다. `upstream` 원격이 있어도 보지 않는다.
- 기본 브랜치를 `main` · `master` 로 짐작하지 않는다. `origin/HEAD` 가 없으면 기본 브랜치가 필요한 자리(브랜치 만들기 · 컨텍스트 쌓기 끝 커밋 · 로드맵 잡기 진입 · 리더 · 스위트 대조 · 상태 계산)에서 멈추고(컨텍스트 쌓기 끝은 커밋만 하지 않는다) 고치는 법을 보인다 — `git remote set-head origin --auto`(`origin` 원격이 없으면 먼저 `git remote add origin <URL>`). `git fetch` 로는 이미 있는 옛 값이 고쳐지지 않는다.
- 리더 진입 · `merge_check.py run` · 컨텍스트 쌓기 끝 커밋 직전에는 원격의 기본 브랜치(`git ls-remote --symref origin HEAD`)와 로컬 값을 대조해 다르면 멈춘다(컨텍스트 쌓기 끝은 커밋만 하지 않는다). 대조하지 못하면(오프라인 · 10초 넘김) 멈추지 않고 로컬 값으로 가며 그 사실을 알린다.

### devbrew 밖 레포

- 상태 폴더 `.claude/spec-distill/` 는 처음 쓸 때 안에 `*` 한 줄짜리 `.gitignore` 를 두어 스스로를 무시한다 — 레포의 `.gitignore` 를 고치지 않아도 된다. 그 아래 파일이 이미 git 에 추적되고 있으면 멈춘다: `git rm --cached -r .claude/spec-distill` 로 추적을 푼 뒤 다시 돈다.
- bare 레포에 worktree 를 두고 쓰는 배치면 상태 폴더는 bare 레포 안(`<bare 레포>/.claude/spec-distill`)에 생겨 레포마다 갈린다. `GIT_DIR` · `GIT_WORK_TREE` 가 설정돼 있으면 한 줄로 알린다.
- Claude Code 가 worktree 를 두는 `.claude/worktrees/` 는 레포 `.gitignore` 에 더한다. 더하지 않으면 quality-gates 가 그 아래 worktree 를 「추적 안 되는 중첩 레포」로 보고 리뷰하지 않아 판정이 degraded 가 된다 — 그 한 줄을 더하면 풀린다(2026-10-21 실측).

## 끄는 길

1. **통째 끄기.** Claude Code 의 플러그인 끄기를 쓴다 — `/plugin` 화면, `claude plugin disable spec-distill`, 또는 설정의 `enabledPlugins`. 끄면 skill 과 훅이 함께 꺼지고 새 세션부터 먹는다. `claude plugin disable` 로 끈 뒤의 효과는 이 레포에서 재지 않았다 — 잰 것은 설정의 `enabledPlugins` 다. 도는 세션은 `/reload-plugins` 뒤에 먹는다. 한 번 실행에만 끄려면 `claude --settings <파일>` 로 연 파일의 `enabledPlugins` 에 `"spec-distill@<마켓플레이스>": false` 를 적는다. worktree 안에서 연 세션은 본 체크아웃의 `.claude/settings.local.json` 을 쓴다(공식 설정 문서 기준이다 — 이 레포에서 재지 않았다).

2. **끄기 변수를 주는 두 길.** 셸 환경변수로 주거나, Claude Code 설정(`settings.json`)의 `env` 칸에 적는다. 설정 파일의 `env` 값은 세션 환경 변수로 실린다 — Claude Code 2.1.303 에서 `.claude/settings.json` 과 `.claude/settings.local.json` 에 하나씩 따로 두고 헤드리스로 한 번씩 돌려 쟀고, 대화형 세션은 재지 않았다. 확인하는 법: 적은 뒤 이 플러그인의 진입 skill 을 부르면 첫머리에 `[devbrew-switch] 꺼져 있다 — …` 줄이 보인다. 보이지 않으면 셸 환경변수로 준다. 이 줄은 사전 검사가 값을 본 것이다 — 같은 세션의 Bash 로 도는 스크립트가 같은 환경을 물려받는다는 전제에 선다. 실제로 건너뛰었는지는 그 단계의 건너뜀 알림으로 본다.
   사전 검사 스크립트(`scripts/entry_preflight.py`)나 `python3` 가 없으면 플랫폼이 호출을 끊는다(헤드리스에서는 출력 없이 끝난다).

3. **표.**

<!-- switches:begin -->
| 이름 | 끄는 것 | 상태 | 대신할 길 |
|---|---|---|---|
| `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` | codex 리뷰 | 남음 | — |
| `DEVBREW_SPEC_DISTILL_DISABLE_WEB` | 컨텍스트 쌓기와 brief 리뷰의 웹 조사, 설계문서 리뷰의 codex 웹 검색 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` | 리더의 스위트 대조가 저장소 테스트를 돌리기. 문서 리뷰의 codex 에게는 돌리지 말라고 알리고 쓸 자리를 주지 않을 뿐, 실행 자체는 막지 못한다 | 남음 | — |
| `DEVBREW_SPEC_DISTILL_DISABLE` | spec-distill 전체 | 은퇴 | Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`) — 새 세션부터 먹는다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_RECRITIC` | 문서 리뷰의 재비판 | 은퇴 | 없음 — 작은 일에서 건너뛰는 것은 모델 판단이 이유를 적고 한다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_BRIEF_REVIEW` | brief 리뷰 | 은퇴 | 없음 — 첫 검토는 늘 돈다. 작은 일에서 재비판 · codex 를 건너뛰는 것은 모델 판단이 이유를 적고 한다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_WORKTREE` | intent-sync 의 워크트리 만들기 | 은퇴 | 부를 때 워크트리를 만들지 말라고 적는다 |
| `DEVBREW_SPEC_DISTILL_DESIGN_MODE_DISABLE` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:review-entry` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:statusline` | 상태줄과 로드맵 지도 | 은퇴 | 상태줄 설정을 지운다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:SessionEnd` · `DEVBREW_SKIP_HOOKS=spec-distill:session-end-cleanup` | 리뷰 원장 정리 | 은퇴 | 유예 시간 `DEVBREW_SPEC_DISTILL_TTL_HOURS` 를 크게 준다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:spec-distill-gc` | 리뷰 원장 정리 | 은퇴 | 유예 시간 `DEVBREW_SPEC_DISTILL_TTL_HOURS` 를 크게 준다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:Stop` · `DEVBREW_SKIP_HOOKS=spec-distill:review-dispatch` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SPEC_DISTILL_SKIP_AUTOREVIEW` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:validator` · `DEVBREW_SKIP_HOOKS=spec-distill:PostToolUse` | 지워진 훅 | 은퇴 | 없음 — 끌 대상이 지워졌다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:reminder` · `DEVBREW_SKIP_HOOKS=spec-distill:UserPromptSubmit` | 지워진 훅 | 은퇴 | 없음 — 끌 대상이 지워졌다 |
<!-- switches:end -->

은퇴 이름은 더 듣지 않는다 — 켜 두면 진입 skill 첫머리에 「더 듣지 않는다」 줄이 보인다. 「대신할 길」 칸을 쓴다. 통째 끄기 변수가 켜져 있으면 진입 skill 이 계속할지 한 번 묻는다.

4. **자세한 동작.** `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` 같은 변수마다 자세한 동작은 아래 「끄는 법」 절에 있다.

## 끄는 법

### 먼저 — 설계문서 리뷰를 끄는 법

설계문서 리뷰를 끄려면 `/spec-distill:spec-review` 를 부르지 않는다. 플러그인 전체는 Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`)다.

### 스위치 목록

- `DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1` — codex 병렬 co-review만 skip. Claude 리뷰(탐지 · 재비판)는 정상 동작하고, codex 부재는 엔진이 `fin.json` 의 `advisory[]` 와 게이트 첫 줄로 loud 하게 공시한다. **적용 범위는 문서 리뷰 엔진 자리 둘 전부**: (a) design-doc 리뷰(`spec-review`), (b) brief 리뷰(`reviewing-brief`) — 두 자리 모두 codex 호출은 SKILL 의 리터럴 게이트 펜스(`codex-gate` 표지) 하나이고 매 라운드 4단계에서 돈다. 펜스가 부르는 `codex_review.py start` 가 라운드마다 이 스위치를 읽고, 켜져 있으면 아무것도 띄우지 않고 `UNAVAILABLE kill_switch` 로 끝난다.
- `DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT=<n>` — context-build 조사 agent 호출 상한의 시작값(기본 60, 양의 정수가 아니면 60 과 한 줄 공시). 띄운 agent 수만 센다 — agent 안의 검색 · 출처 수는 세지 않는다. 닿으면 연장 · 판정 · 종료를 묻는다. 끄는 스위치가 아니다. 이 상한이 사슬 전체의 바깥 조사 중 띄운 agent 몫을 묶고(Phase 0 은 레포를 읽고 웹은 이름 확인에만 쓰며 조사 agent 를 띄우지 않는다), 본체 직접 웹 검색은 라운드 규약(라운드마다 질문 호출 하나 · 질문마다 답 하나)이 묶는다.
- `DEVBREW_SPEC_DISTILL_SATURATION_LIMIT=<n>` — 포화 판정자 호출 상한의 시작값(기본 5). floor 가 닫힌 뒤 판정 고리가 사용자 턴 없이 도는 것을 묶는다.
- `DEVBREW_SPEC_DISTILL_TTL_HOURS=<int>` — 리뷰 진입의 원장 정리가 두 자리에 쓰는 시간(기본 24, 0 이하이거나 정수가 아니면 24): ① 기록된 문서가 사라진 원장의 삭제 유예 — 원장 폴더에 이 시간 동안 쓰기가 없어야 지운다(다른 브랜치로 옮겨 문서가 잠시 없는 동안 원장이 남는 창이다), ② 옛 버전 세션 폴더의 정리 판정 — 이 시간을 넘은 폴더만 지운다. `state.local.md` 가 있는 옛 폴더는 이 값과 무관하게 지우지 않는다. 짧게 잡으면 다른 브랜치에 오래 있다 돌아온 문서의 원장이 사라져 리뷰가 라운드 1 부터 다시 센다(사용자 결정은 문서의 결정 절에 남는다).
- `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` — 이 kill switch 가
  **세 자리**의 웹 접근을 끈다: context-build 웹 리서치(landscape · 웹 agent dispatch · 만들어 보낸 조사 `open-researcher`),
  design-doc 리뷰의 codex 웹 검색, 그리고 brief 리뷰 자리의 웹 둘 — codex 웹 검색과 Claude 쪽 탐지(선택 펜스가 웹 사본
  `doc-critic-web` 대신 웹 도구 없는 `doc-critic` 을 **지명**한다 — dispatch 는 지명된 블록을 따르고,
  그 선택을 강제하는 훅은 없다). 구조 게이트 `check_brief.py` 도 §4 sentinel 하나를 완화하며 자기
  advisory 로 공시한다. 어느 쪽이든 loud log(brief 자리는 degrade record 도)와 함께 생략, crash
  없음 (graceful degradation). design-doc 리뷰의 Claude 리뷰어(`doc-critic`·
  `doc-recritic`)는 `tools:` 에 웹 도구가 아예 없고 `design-doc.md` 프로필이 `web: false` 를
  고정해서 켜고 끌 것이 없다. 이 스위치는 `intent-sync` 의 이름 조회(웹을 이름 확인에만 쓰는
  자리)도 끈다 — 조회 직전마다 정확히 `1` 인지 보고, 켜져 있으면 조회를 건너뛴다.
  설계 세션이 `references/existing-first.md` 를 따라 바깥을 찾는 일도 이 스위치를 보게 적혀 있다 — 그 글의 문장이 전부이고, 막는 펜스나 훅은 없다.
- `DEVBREW_SPEC_DISTILL_SKIP_VC_ONCE=1` — brief 리뷰의 진입 게이트에서 원문 완전성 검사(`check_verbatim_coverage.py` — 닫은 답의 출처 · 첫 칸 · 답 표시 대조 포함)를 그 라운드에 한 번 건너뛴다. 검사가 돌지 못했을 때 사용자가 「검사 없이 계속」 을 고르면 `reviewing-brief` 가 붙이는 변수다. 변수만으로는 건너뛰지 않는다 — audit `## 4. 게이트 실행 기록` 에 오늘 날짜 · 같은 종료 코드의 `skipped_by_user: 검사 없이 계속` 줄이 있어야 하고, 위반(종료 코드 1)은 건너뛰지 않으며, 구조 게이트는 그대로 돈다.
- `DEVBREW_SPEC_DISTILL_SESSION_ID=<세션 id>` — 세션 id 를 손으로 댈 때 쓴다. 있으면 `state_path.py` 로 세션 id 를 얻는 자리(컨텍스트 쌓기 · 리뷰 · 로드맵 지휘)에서 `CLAUDE_CODE_SESSION_ID` 보다 앞선다. 작업 폴더의 주인 기록(`workspace.py own`)은 이 변수를 읽지 않는다 — `--session` 이 없으면 `CLAUDE_CODE_SESSION_ID` 만 쓴다. 끄는 스위치가 아니다.

### 은퇴한 스위치

은퇴한 이름은 위 표에 있다.

## 문서 리뷰의 codex

설계문서 리뷰와 brief 리뷰의 codex 는 herdr 창에서 돈다. 창 이름을 알려 주므로 열어서 지켜보고 직접 말을 걸 수 있다. codex 는 문서가 있는 작업 폴더를 담은 버릴 복사본(`.claude/worktrees/qg-codex-…`) 안에서 일하고, 거기서는 파일을 고치고 테스트를 돌려도 된다. 웹 검색도 켜져 있다. 라운드마다 창을 새로 띄우면서 앞 라운드의 창과 복사본을 치우고, 마지막 것은 리뷰가 끝날 때 치운다.

첫 답은 한 시간까지 기다린다. 한도에 걸리면 풀리기를 기다리지 않고 codex 없이 나머지 리뷰를 잇는다. 읽기만 하던 전보다 한도와 시간을 더 쓸 수 있다 — 문서 리뷰에서 얼마나 더 쓰는지는 재지 않았다.

막는 것(복사본 밖에 쓰기 · 명령의 인터넷 접속 · 비밀 파일 등)과 알려진 한계는 코드 리뷰와 같다 — [quality-gates README](../quality-gates/README.md) 의 「codex 리뷰」 절에 있다. 끄는 스위치는 이 플러그인의 것을 쓴다(위 「스위치 목록」). 먼저 알아 둘 것은 이렇다.

- `~/.ssh` · codex 로그인 파일 · 문서가 있는 레포와 세션 폴더의 `.env` · `.env.*` 밖의 디스크는 모두 읽힌다. 읽은 값이 codex 로 전송되고 지적에 실릴 수 있다. `DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1` 은 codex 를 아예 부르지 않는다.
- git 이 무시하지 않는 `.env` 는 리뷰용 커밋에 들어가 codex 가 읽을 수 있다. 비밀이 든 `.env` 는 `.gitignore` 에 넣는다.
- git 레포가 아닌 홈이나 그 위 폴더에서 연 세션이 어떤 레포의 문서를 리뷰하면, 그 레포의 `.env` 말고는 세션 폴더와 홈 바로 안의 `.env` 만 막는다. 더 깊은 곳의 `.env` 는 codex 가 읽을 수 있고, codex 를 띄울 때 그렇다고 한 줄로 알린다.
- API 키를 환경 변수로만 주면 codex 리뷰가 실패한다. `printenv OPENAI_API_KEY | codex login --with-api-key` 로 한 번 저장한다.
- 커밋이 하나도 없는 레포에서는 복사본을 만들지 못해 codex 없이 리뷰한다.
- 세션이 도중에 죽으면 창과 복사본이 남는다. 같은 문서를 다시 리뷰할 때 닫히고, 다른 문서의 것은 하루쯤 지난 뒤 같은 작업 폴더에서 문서 리뷰를 시작할 때 닫힌다.

## 한계

리뷰 기록과 그 안의 사용자 말은 이 대화가 직접 쓴다 — 기록을 리뷰 명령 밖에서 고치면 확인값이 안 맞는 경우만 잡히고, 확인값까지 맞춰 그럴듯하게 고친 것은 잡히지 않는다

- 다른 기계가 지휘하는 로드맵의 머지 여부는 이 기계의 PR 캐시가 없으면 「PR 상태 미확인」 으로 보인다.
- 한 로드맵을 두 기계가 지휘하는 것은 막지 못하고 알리기만 한다.

- 샌드박스를 쓰는 사용자는 리뷰 기록 폴더(상태 폴더의 `.docreview/`) 쓰기를 막을 수 있다 — 막아도 리뷰 명령은 같은 폴더를 쓰므로 리뷰 명령도 함께 막힌다.
- `--quote-file` · `log-decision --quote` · `decide --quote` 로 받은 문구의 출처와 제목 하나 빠진 audit 도 위 공시로 다룬다 — 리뷰 명령은 그 문구가 사용자 말인지 확인하지 않는다.
- `declare-related` · `log-decision` 이 표지 확인 없이 불리거나 리뷰 명령을 거치지 않고 리뷰 기록을 쓰는 길도 위 공시로 다룬다 — 리뷰 명령은 그런 쓰기를 거부하지 않는다.
- 에픽 PR 번호 기록은 이 기계의 지휘 기계 상태에만 있다 — 다른 기계나 새 클론에서는 머지 판정이 브랜치 이름과 이력 추정으로 돌아가고, 같은 이름의 옛 브랜치 틈이 다시 열린다.
- 리더가 연 PR 은 열 때(쌓아 연 PR 은 바탕을 기본 브랜치로 바꾼 직후) 번호가 적힌다. 그 밖의 PR(손으로 연 PR · 이 판 전에 연 PR)은 리더 세션에서 `ledger pr-record --roadmap <로드맵> --session <세션> --epic <에픽> --pr <번호>` 를 한 번 부르면 된다(번호는 숫자만) — 그 명령이 PR 캐시 줄까지 써서 바로 그 번호로 판정된다. 적기 전까지 그 PR 의 에픽은 브랜치 이름과 이력으로 판정된다. 쓰기는 지휘 표지를 쥔 세션만 한다.
- **한계 — 상태 폴더 쓰기의 링크** — 펜스의 상태 폴더 쓰기는 writer(`scripts/nofollow_write.py`)를 거쳐 링크를 따라가지 않는다. 다만 Write 도구로 쓰는 상태 폴더 파일(`note-<id>.txt` · `critic*.txt` · `recritic.txt`)은 writer 로 감싸지 못하고, writer 는 마지막 경로 성분만 지키며, 실행 중 다시 심는 링크는 지키지 않는다.
- **한계 — 원장 정리의 뿌리** — 원장 정리는 리뷰하는 문서가 사는 레포에서만 돈다 — 다른 레포의 문서를 리뷰하는 동안에는 지금 작업 폴더 레포의 원장이 그때 정리되지 않는다. 리더는 지금 작업 폴더 레포의 뿌리를 쓴다.
- **한계 — 리뷰 상태 파일을 같은 사용자 권한의 담당자가 고치는 것** — 머지 앞 리뷰의 상태 파일은 리더 기계 상태와 같은 폴더 나무(지휘 자원)에 있고, 구현 담당자에게 건네는 처리 파일 경로(그 에픽의 보고 폴더)의 옆 폴더다. 같은 컴퓨터 · 같은 사용자 권한으로 도는 담당자가 건네받지 않은 그 파일을 고치는 것은 막지 못한다. 꾸민 답 · 남김 · 지워진 지적을 머지 앞 화면에서 드러내는 확인은 없다 — 사용자 답과 남긴 지적은 PR 본문 `## qg 리뷰` 절에 실린다.

## Prerequisites

의존마다 없을 때의 동작은 [`dependencies.md`](dependencies.md) 에 있다. 진입마다 쓰는 의존이 깔려 있는지 보고(`scripts/check_deps.py entry`) 없으면 멈추고 설치하라고 알린다.

- **skill 의 셸 실행** — skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 진입 skill 이 사전 검사를 하지 못해 멈춘다.
- **Python 3** — 스킬이 부르는 `scripts/*.py` 는 사용자의 `python3` 로 돈다. 압축 직후 알림 훅은
  훅의 Python 해석기(루트 README 「Python」)를 거쳐 돈다. 문서 리뷰 엔진은
  PyYAML 을 쓴다 — 없으면 `init` 이 `pyyaml_missing` 으로 멈춰 리뷰 라운드를 시작하지 않고,
  리뷰 진입의 원장 정리는 「셀 수 없음(pyyaml 없음)」 을 내고 아무것도 지우지 않는다.
  리더의 리뷰 상태 보관 폴더 읽기(`scripts/qg_review_archive.py`)도
  PyYAML 을 쓴다 — 없을 때의 동작은 의존 표의 PyYAML 행에 있다.
- **superpowers** (외부) — 있으면 나누지 않은 brief 는 에픽 하나짜리 로드맵을 거쳐 리더로 넘기고, 리더가 `brainstorming` 과 `writing-plans` 로 잇습니다. 리더를 쓸 수 없는 레포에서는 brief 를 바로 `brainstorming` 해답공간으로 넘기고 `writing-plans`로 이어집니다. 없으면 context-build 는 brief 를 완료하고 선택지 셋의 끝 질문(확정하고 끝낸다 · 확정 목록 수정 · brief만 종료)으로 끝낸다 — 「확정하고 끝낸다」 는 확정한 뒤 커밋하고 하나짜리 일이면 끝에 superpowers 를 설치한 뒤 새 세션에서 이을 줄을 보이며, 「brief만 종료」 는 확정하지 않고 커밋하며, 어느 쪽도 설계(brainstorming)로 넘기지 않는다 — 나눈 일이면 「확정하고 끝낸다」 대신 「확정하고 이어서 로드맵 잡기」 를 두고, 이것을 고르면 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다 (단독 완결). 리더(`/spec-distill:epic-conductor`)와 손으로 따르는 지휘 절차는 superpowers 가 없으면 진입에서 멈춘다 — Claude Code 의 `/plugin` 에서 superpowers 를 설치한 뒤 다시 부른다. Claude Code `plugin.json` 의 `dependencies` 로는 선언하지 않는다 — 없으면 이 플러그인 전체가 꺼져 컨텍스트 쌓기도 돌지 않는다.
- **mattpocock-skills** (외부, 의도 맞추기에 필요) — 의도 맞추기(`/intent-sync`)의 질문 라운드를 그 플러그인의 `mattpocock-skills:grilling` skill 이 돈다. 설치: `/plugin install mattpocock-skills@claude-plugins-official`. 없으면 의도 맞추기는 워크트리를 만들기 전에 이 설치 명령을 알리고 멈춘다 — 다른 진입(컨텍스트 쌓기 · 리뷰 · 로드맵 · 리더)은 이 플러그인 없이 돈다. 이 플러그인을 깔면 grilling 말고도 여러 skill 이 함께 깔리고, 그 skill 들은 설명에 맞는 요청이 오면 스스로 발동할 수 있다 — spec-distill 이 부르는 것은 grilling 하나다. 본 판은 의존 목록의 「부르는 바깥 skill」 절에 있다. Claude Code `plugin.json` 의 `dependencies` 로는 선언하지 않는다 — superpowers 와 같은 까닭이다.
- **quality-gates** (같은 마켓플레이스, optional) — 리더가 자리 둘(머지 앞 · 이름으로 청한 리뷰)에서 담당자를 시켜 `/quality-gates:quality-pipeline range <시작>..<끝> --suite-lock '<잠금 경로>'` 를 부른다. `--suite-lock` 은 그 로드맵의 공유 스위트 잠금 자리(`ledger suite-lock --roadmap <로드맵>` 의 첫 줄)이고, qg 의 차등 테스트가 테스트 명령마다 그 잠금을 쥐어 스위트 대조 · 하위 agent 의 전체 스위트와 겹치지 않는다. qg 가 겹쳐 돌았다고 낸 줄은 그대로 보인다. 옛 qg 가 `--suite-lock` 을 모르면 담당자가 멈춘 줄이 이름으로 든 인자와 그 값을 빼고 다시 부른다(많아야 한 번) — 「잠금 없이 돌았다」 를 알린다. 리더는 리뷰 결과를 보인 뒤 묻는다. 설치돼 있지 않으면 그 자리마다 「품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다」를 알리고 진행한다. 두 플러그인을 함께 올린다 — 새 qg 와 옛 리더면 리더 qg 리뷰가 셀 수 없음으로 끝난다. qg 의 문서 경로 설정이 `docs/` 를 거르는 레포에서는 이름으로 청한 리뷰가 「리뷰할 diff 없음」 건너뜀으로 끝날 수 있다.
- **gh CLI** (외부, 필수) — 리더가 PR 캐시를 채우고(`ledger pr-refresh`) 머지됨을 판정할 때 쓴다. 호출마다 `origin` 에서 도출한 `<호스트>/<owner>/<repo>` 를 명시한다(`-R`, `-R` 을 받지 않는 레포 조회는 인자로). 스크립트와 문서의 bash 펜스가 gh 를 찾고 부르는 자리는 `scripts/gh_repo.py` 하나다(지휘 절차서가 글로 적은 PR 열기는 gh 를 직접 부르고, 레포는 그 모듈의 `slug` 로 준다). 없으면 gh 를 쓰는 진입(리더 · 분해 뒤 로드맵 흐름)에서 멈추고 설치 방법을 보인다. 나누지 않은 일의 게이트는 멈추지 않는다 — 리더 대신 brainstorming · 계획 작성으로 이어 가고 그 이유를 보인다. 인증이 안 됐으면 첫 gh 호출에서 `gh auth login --hostname <호스트>` 를 보이고 멈춘다. 지원하는 레포는 `origin` 이 GitHub(gh 가 다루는 호스트)인 레포다 — `origin` 을 읽지 못하거나 gh 가 그 레포를 다루지 못하면 이유를 보이고 멈춘다. 상태줄과 `/spec-distill:roadmap-status` 는 gh 를 부르지 않고 PR 캐시만 읽는다. 나눈 일은 로드맵 잡기가 끝맺음에서 커밋 뒤 브랜치를 push 하고 gh 로 PR 을 열고, 사용자가 고르면 PR 주소의 레포가 `origin` 인지 대조하고 CI 검사가 끝난 뒤 PR 을 열 때 push 한 끝 커밋에 묶어 머지한 다음, PR 이 실제로 머지됐는지 확인하고 `origin` 을 받는다 — 리더가 로드맵을 기본 브랜치에서 읽기 때문이다. 나누지 않은 일도 에픽 하나짜리 로드맵의 PR 을 같은 펜스로 열고 머지한다 — 머지까지 밝힌 선택지를 골랐고 PR 이 의도 폴더와 로드맵 폴더의 파일만 바꾸면(team 형식이면 새로 까는 역할 문서 · `HANDBOOK.md` 도) 묻지 않고 머지한다. 나눈 일은 gh 가 없거나 실패하면 그 걸음만 건너뛰고 직접 머지하라고 알린다. 나누지 않은 일은 gh 가 실패하면 사유와 다음에 칠 줄을 보이고 멈춘다.
- **herdr-core** (외부, 권장) — 있으면 리더가 계획 · 구현 · 머지 준비 담당자를 `hc` 로 따로 띄운 세션으로 돌린다. 없으면 계획 · 구현 · 머지 준비 담당자는 하위 agent 로 돈다 — 설치를 요구하지 않고 알린다. 문서 리뷰의 codex 도 `hc` 로 창을 띄운다. 없으면 사유 `hc_missing` 을 알리고 codex 없이 나머지 리뷰를 잇는다 — [herdr-core](https://github.com/herdrdev/herdr-core)를 설치해 `hc` 가 PATH 에 있게 한 뒤 리뷰를 다시 부른다. 명령 문법은 판마다 바뀌므로 매번 `hc --skill` 에서 읽는다.
- **herdr 앱** (`herdr-app`, 외부, Lookout 에 필요) — Lookout 화면은 herdr 앱 안에서 뜬다. 없으면 `/spec-distill:lookout-open` 이 진입에서 멈추고 herdr 앱이 필요하다고 보인다 — 다른 진입은 이 앱 없이 돈다.
- **codex CLI** (외부, optional) — 있으면 문서 리뷰 엔진 라운드(design doc · context brief)에 병렬 독립 co-reviewer로 참여(model diversity). herdr-core 도 있어야 돈다. 없거나 auth 미설정이면 Claude-only로 graceful degrade + loud advisory(crash 없음). kill switch `DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1`.

## License

(devbrew root 정책 따름.)

`references/existing-first.md` 의 뒤쪽 영어 절은 MIT 로 가져온 글이다 — 저작권 줄 · 전문 · 출처는 `references/existing-first.NOTICE.txt`.
