---
type: context-audit
payload: 2026-12-06-artifact-dashboard-brief-context.md
created_at: 2026-12-07
session_id: fbcaa0df-4438-48f9-bf44-f991f61fb42a
source: spec-distill context-build
---

# 병렬로 흩어진 작업을 한 자리에서 따라가기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — S1 — 처음 요청의 원문 「작업이 너무 병렬로 돌고 여러 곳에 흩어져 있어 현황을 따라가기 어렵다.」 와 목표 문장 「대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.」 (@S1)
- floor:landscape — closed — S21 · S8 · S7 — 찾은 레퍼런스와 가져올 부분 서른둘을 전부 싣고 무엇 위에 지을지는 설계에서 고른다 (@S21) (재개방 1회 — R5 의 S18 「더 가져올 부분들 보도록 해 리스팅하고」: 레퍼런스에서 칸반 밖으로 가져올 것의 목록)
- floor:skepticism — closed — S6 — ST1 판정 보완(refined) · 전제 충돌 0건 · 사용자가 버림 하나를 뒤집어 열어 둠 (@S6)
- floor:blind_spot — closed — S9 — 위험 줄 열넷을 결과물에 싣는다 (@S9)
- floor:open_questions — closed — S24 · S23 — 설계로 넘길 열린 질문 여섯과 그 근거 (@S24) (재개방 1회 — R7: 포화 판정 1 의 빈 곳 조사가 열린 결정 여섯의 근거를 바꿨다)
- derived:internal_research — closed — 내부(레포) 조사 축 — 조사가 레포 주장을 냈다; S24 · S25 · S4 — 레포 주장을 근거로 싣고 seed 의 전제 하나를 바로잡는다 (@S24) (재개방 1회 — R7: 새 레포 주장)
- derived:herdr_required_migration — closed — herdr 필수 전환 — 걷어 낼 범위 · 넘어가는 길 · hc 판 계약; S10 · S11 · S12 — 리뷰어도 세션으로 · 코어 필수 · 진입에서 멈추고 설치 안내 (@S10)
- derived:unit_model_and_state_source — closed — 칸반이 읽을 단위와 상태가 사는 자리; S13 — 설계에서 사용자와 깊게 잡는다. 단위는 열린 질문으로 싣는다 (@S13)
- derived:diagram_requirement_placement — closed — 도표 요구를 둘 자리; S14 — 리뷰 프로필과 로드맵 템플릿 (@S14)
- derived:review_background_delivery — closed — 리뷰 넷의 배경을 보이는 길; S19 — 전문이 아니라 핵심. 자리는 열린 질문으로 싣는다 (@S19)
- derived:mod_ownership_distribution_safety — closed — devbrew 플러그인이 mod 를 싣고 갱신하는 길; S6 · S8 — mod 정본을 플러그인 안에 두고 남의 것은 레퍼런스로 싣는다 (@S6)
- derived:standards_alignment — closed — 따를 표준이 무엇인지; S17 · S22 — 있는 표준은 다 따르고 두 층으로 싣는다 (@S17)

## 2. Budget

- 질문 라운드: 8 · agent dispatch: 18 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 16/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 4 · 만든 조사 9 · 본체 직접 5)
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 7개
- 포화 판정 2: 사용자 판단 포화(@S26) — 반복 빈 곳

(agent dispatch 18 은 조사 16 과 포화 판정 2 다. 웹 페이지를 읽어 오는 보조 호출은 세지 않았다. 질문 라운드 8 뒤에 분해 판단 질문이 하나 더 있었다.)

## 3. Steelman 원문

#### ST1 — 화면을 herdr 패널 한 자리에 · devbrew 전체 herdr 필수

##### dispatch 입력

- goal: S1 — 원문 4 「목표: 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.」(goal 을 고친 더 늦은 발화 없음)
- 의심 방향: 화면(진행 현황 칸반 · 산출물 보기 · 리뷰 배경)을 herdr 앱의 패널(herdr mod) 한 자리에 모으고, 그에 맞춰 devbrew 전체가 herdr 를 필수로 하며 herdr 없이 도는 대체 경로는 걷어 낸다.
- trigger: landscape 모순 — 같은 일을 할 수 있는 플랫폼 기본 기능(Claude Code 자체 mod)이 devbrew 의 배포 경로 안에 있다는 것이 조사 8 에서 나왔다.
- 전제 목록:
  - P1 — 이 기능은 한 레포의 현황판이 아니라 devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능이다 (S1 — 라운드 1 의 답)
  - P2 — 기반은 herdr 다 (S1 — 라운드 2 의 답)
  - P3 — 화면은 전부 herdr 패널 안에서 보이고 HTML 은 만들지 않는다 (S1 — 라운드 3 의 답)
  - P4 — 현황 · 산출물 · 리뷰 배경을 한 자리로 모으고 길이 갈라지거나 빠지는 곳이 없게 통합한다 (S1 — 라운드 4 의 답)
  - P5 — devbrew 전체가 herdr 를 필수로 하고 herdr 를 안 쓰는 소비자는 이 기능을 못 쓴다 (S1 — 라운드 3 · 4 에서 고른 라벨)
  - P6 — 일단 이미 있는 네이티브 기능을 쓴다. 답은 일단 Claude Code 의 질문 창으로 받는다 (S1 — 라운드 4 의 답. 「네이티브 기능」 이 herdr 의 것인지 Claude Code 의 것인지는 원문만으로 갈리지 않는다)
  - P7 — 리뷰 넷은 질문 창의 짧은 설명으로 끝나지 않고 배경까지, 도표로 보여야 한다 (S1 — 원문 3 · 라운드 2 의 답)
  - P8 — 진행 상황은 칸반으로 보이고 단위별로 구분된다. 이을 단위 후보는 서버 · 레포 · 로드맵 · 에픽 · 태스크다 (S1 — 원문 2 · 4)
  - P9 — 도표는 설계문서와 로드맵에 필수이고 diagram-design 플러그인을 기본으로 쓴다 (S1 — 원문 · 라운드 1 의 답)
  - P10 — herdr 는 현황 패널을 띄우는 자리이자 상태 데이터의 재료, 둘 다다 (S1 — 라운드 2 의 답)
  - P11 — 대시보드에 자리별 모델 · 추론 강도를 보이고 가장 센 모델을 설정으로 바꾸게 하는 요구를 범위에 넣는다 (S5)
- 제약 S-id 범위: S1–S5

##### builder 출력

```yaml
case_for_alternative:
  statement: "herdr 패널을 유일한 화면으로 두고 herdr 필수도 그대로 둔다. 다만 대시보드에 싣는 자료와 herdr mod 의 배달은 Claude Code 플러그인 배포 경로(플러그인 훅 · Claude Code mod 의 화면 아닌 기능)가 맡고, herdr 쪽에는 얇은 그리기 mod 만 둔다."
  strongest: "goal 의 「현황을 따라갈 수 있어야」 는 빠짐 없는 상태를 요구한다. 그런데 hc 는 터미널만 보고 상태 값은 넷이다. herdr 를 필수로 해도 하위 agent 로 남는 일이 있다 — 쓰기 금지 리뷰어(통합 리뷰어 · 옮김 대조)와 품질 게이트 담당자(RC1)다. 이들은 hc 목록에 영영 나오지 않는다. Claude Code 쪽은 이들을 본다. 플러그인 hooks.json 에 SubagentStart · SubagentStop 훅을 실을 수 있고 agent_id · agent_type 을 받는다. mod 의 agent.spawn 은 모델까지 보고 바꾼다(P11). 배포도 갈린다. devbrew 는 Claude Code 마켓플레이스라 설치본이 판 문자열로 갱신된다(RC7). herdr mod 는 herdr 설정 폴더에 놓이는 파일이라 그 갱신 사슬 밖에 있다. 정본을 플러그인 안에 두고 동기화하면 이 이음매가 닫힌다. 그리고 1.0 이전이고 호환 약속이 없는 herdr 가 바뀌어도 깨지는 범위가 얇은 그리기 층으로 줄어든다."
case_for_current:
  strongest: "goal 은 「대시보드 하나」 이고 원문 문제는 「병렬로 돌고 여러 곳에 흩어져」 다. 여러 터미널 · 여러 공간 · SSH 로 붙인 다른 머신을 한 창에서 보는 자리는 herdr 하나뿐이다. Claude Code mod 의 Pane 은 세션마다 따로 그려진다. 세션 사이에 나누는 `$.store` 도 한 기계의 로컬 세션끼리만 나눈다. 지휘자가 hc 로 띄우는 담당자 세션은 이미 hc 의 JSON 과 바뀜 스트림에 잡힌다. herdr mod 는 exec · watchFolder 로 roadmap_status.py --json(RC6)을 직접 읽을 수 있다. 도표는 diagram-design 의 SVG 내보내기가 브라우저 없이 되고, herdr 의 image(path) 가 SVG 를 싣는다. 반면 Claude Code 터미널은 Svg 를 그리지 않고 Image(PNG)만 그려서 Playwright 가 하나 더 필요하다. Claude Code mod 층을 더하면 따로 막히는 조건이 붙은 런타임이 둘째로 생긴다. 그 조건은 v2.1.287 이상 · disableAllHooks · 조직 정책 · `-p` 에서 그리지 않음이다. 이는 P4 의 「길이 갈라지는 곳이 없게」 와 반대 방향이다."
premise_refutation:
  hits: []
premise_list_challenge: "(1) 라운드 3 질문의 사실 전제 「herdr 패널은 HTML 을 못 그립니다」 는 반쯤 틀렸다. 설치본 형 정의에 TextView.html 이 있다 — CSS 없이 HTML 을 그리고, 마크다운 속 raw HTML 도 기본으로 그린다. P3 의 결정 자체는 흔들리지 않는다. diagram-design 의 산출물은 CSS 를 쓰는 HTML 안에 SVG 를 넣은 꼴이라 어차피 그대로는 못 그리기 때문이다. 대신 「도표는 SVG 파일로 내보내 싣는다」 는 전제가 목록에 빠져 있다(P9 와 P3 사이). (2) P4 「한 자리」 와 P6 「답은 Claude Code 질문 창」 이 맞물리려면 「한 자리」 가 같은 창인지 같은 패널인지 정해야 한다. Claude Code TUI 는 herdr 터미널 안에서 돌므로 같은 창으로 읽으면 충돌이 없다. 전제 목록은 이 낱말을 정하지 않는다. (3) 의심 방향의 「herdr 없이 도는 대체 경로를 걷어 낸다」 에는 「무엇이 대체 경로인가」 가 빠져 있다. 레포에서 herdr 유무로 갈리는 길은 계획 · 구현 담당자 하나다(RC1 · RC2). 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 herdr 의 대체가 아니라 본 길이다. 쓰기 금지는 agent 정의의 tools: 가 보장한다(RC5). hc 로 띄운 세션에는 이 장치가 없다. `claude --agent` 로 정의를 실을 수는 있지만 tools: 제한이 걸리는지는 확인하지 못했다. 이 경계는 OQ2 의 몫이다. (4) 전제 목록에 없는 두 가지다. ① herdr mod 의 설치 · 갱신 경로 — 플러그인 캐시 밖이라 판 문자열 갱신을 따라가지 않는다(RC7). ② herdr 의 판 호환 — 1.0 이전이고 약속 문구가 없다. P1(소비자 대상)과 P5(필수)를 함께 놓으면 덮지 못하는 소비자가 생긴다 — Intel Mac 은 소스로 빌드해야 하고, Linux 는 데스크톱 세션과 Vulkan 이 필요하다. P5 는 배제를 받아들였지만 그 범위가 어디까지인지는 전제에 없다. (5) P10 의 「상태 데이터의 재료」 에서 herdr 가 낼 수 있는 축은 터미널 · 세션 · 머신이다. P8 의 칸반 단위(로드맵 · 에픽)는 git 에서 계산된다(RC6). 반증은 아니고 재료의 경계를 알리는 것이다. (6) 닫힌 경로 공시(규칙 9): 「Claude Code mod 를 화면으로」 는 P3 · P5 가 닫았다. 그 길이 이기는 자리는 셋이다 — 질문 창 위 요소(터미널 12줄 · Desktop/VS Code 48줄)로 배경을 답하는 바로 그 자리에 보일 수 있다, Desktop · VS Code 까지 닿는다, 마켓플레이스로 함께 배포된다. 그래도 goal 의 「하나」 를 여러 세션 · 머신에 걸쳐 채우지 못해 최선으로 판단하지 않는다. 입력 반복 감지: 같은 입력을 받은 기억 없음."
recommendation: refined
refined_takes: "원안에서 취하는 것: herdr 패널 하나를 유일한 화면으로 둔다(P3). hc ls · events 를 터미널 · 세션 · 머신 축의 재료로 쓴다. 칸반의 로드맵 · 에픽 단위는 herdr mod 가 exec 로 roadmap_status.py --json 을 읽어 그린다. 도표는 diagram-design `/diagram-design:export-diagram --svg-only --system-fonts` 로 SVG 파일을 내 herdr image(path) 로 싣는다 — Playwright 가 필요 없다. 답은 지금 질문 창으로 받는다(P6). 대안에서 가져올 것: herdr mod 소스는 플러그인 폴더 안에 정본으로 두고, 판 문자열을 기준으로 herdr 설정 폴더에 깔고 갱신하는 걸음을 둔다. hc 가 못 보는 하위 agent 는 플러그인 settings 훅(SubagentStart/Stop)이 상태 파일에 적고, herdr mod 가 watchFolder 로 읽는다. hc 판을 진입에서 확인한다(1.0 이전이라). OQ5: 근거는 「갤러리 mod 를 그대로 쓰지 않고 herdr 기본 부품 위에 얇은 새 mod 를 짓는다」 쪽으로 기운다 — 갤러리 칸반의 카드는 에이전트 상태라 devbrew 단위를 담지 않는다. 다만 사용자가 「그대로 가져다 쓸지는 좀더 생각해보자」 고 했으니 결정은 열어 둔다."
refined_drops: "버리는 것: Claude Code mod 는 화면으로도, 관측 층으로도 쓰지 않는다. 관측은 settings 훅으로 충분하고, 런타임을 둘 만들지 않는다. 「대체 경로를 걷어 낸다」 를 devbrew 전체의 하위 agent 로 넓히는 해석도 버린다. 걷어 낼 것은 conductor-dispatch 의 「hc 가 없으면 하위 agent 로」 대체(RC2) 하나다. 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 본 길이므로 남기기를 권한다 — 확정은 OQ2 에서 사용자가 한다. hc 의 상태 값 넷만으로 칸반을 짓는 안도 버린다."
evidence:
  - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
    supports: alternative
    claim: "Claude Code mod 는 마켓플레이스에서 플러그인으로 깔린다. 터미널은 v2.1.287, Desktop 은 v2.1.286 부터다. `claude -p` 에서는 훅만 돌고 그리지 않는다. 샌드박스가 없고 다른 세션에 메시지를 보낼 수 있다. disableAllHooks · allowManagedModsOnly 로 꺼진다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "claude-code 2.1.332(dependencies.md 잰 판)", latest: "이 기계 2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/interface.md"
    supports: current
    claim: "요소마다 그리는 앱이 다르다 — Svg 는 Desktop · VS Code 만, Image(PNG)는 터미널만, Markdown 은 어디서나 그린다. `$.store` 는 한 기계의 로컬 세션끼리만 나누고, 클라우드 세션에서는 다른 기계에 둔 값을 못 읽는다."
    touches: [P4, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: alternative
    claim: "그리는 자리에 AskUserQuestion(질문 창 위 요소: 터미널 12줄 · Desktop/VS Code 48줄)과 AgentRow(v2.1.326 이상)가 있다. agent.spawn 은 하위 agent 가 시작될 때 일어나고 모델을 바꿀 수 있다. `$.store` 는 합계 4 MiB 다."
    touches: [P6, P7, P11]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/faq"
    supports: both
    claim: "herdr 앱은 macOS(Apple silicon) · Linux(x86_64 · arm64) · Windows(x86_64)를 들고 Intel Mac 은 목록에 없다. 다른 기계는 SSH 로 붙는다. 원조 Herdr TUI 와 앱은 에이전트를 공유하지 않는다. 호환 · 판 약속 문구는 없다."
    touches: [P1, P5, P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app"
    supports: alternative
    claim: "Linux 는 데스크톱 세션과 동작하는 Vulkan 드라이버가 필요하다. Intel Mac 은 소스로 빌드해야 한다. mod 는 샌드박스가 없는 믿는 코드다. 판 · 안정성 약속은 없다."
    touches: [P1, P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks.md"
    supports: both
    claim: "SubagentStart · SubagentStop 훅이 있고 agent_id · agent_type 을 받는다. 플러그인 hooks/hooks.json 에 실어 함께 배포할 수 있다. 이 훅으로 hc 가 못 보는 하위 agent 를 mod 없이 기록할 수 있다."
    touches: [P4, P10]
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md"
    supports: current
    claim: "diagram-design 은 CSS 와 폰트를 담은 HTML 파일 하나에 SVG 를 넣어 낸다. SVG 내보내기(--svg-only, --system-fonts)는 브라우저가 필요 없다. PNG 내보내기는 Playwright 와 chromium 을 요구한다."
    touches: [P3, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "file:///Users/jeonghokim/.config/herdr-app/gpui-kit.d.ts"
    supports: current
    claim: "herdr 의 TextView 는 html(id, html) · markdown(id, markdown) 을 가진다. 「Rich HTML or Markdown text. CSS in HTML is not supported.」 svg(path) · image(path) 는 앱 폴더 기준 경로로 SVG · PNG 를 싣는다. 같은 폴더의 herdr.d.ts 에 exec · watchFolder 가 있다."
    touches: [P3, P9, P10]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference.md"
    supports: both
    claim: "`claude --agent <이름>` 으로 세션을 agent 정의로 띄울 수 있다. 그 정의의 tools: 제한이 세션에 걸리는지는 이 표에서 확인하지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 무엇으로 돌리나"
    line: 11
    claim: "hc 유무로 갈리는 것은 「계획 · 구현 담당자」 줄 하나다. 「쓰기 권한 없는 리뷰어 — 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」 와 「품질 게이트 담당자 — 하위 agent」 는 herdr 와 무관하게 하위 agent 다."
    touches: [P5]
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.**"
    line: 17
    claim: "지금의 대체 경로가 이것이다 — 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」. herdr 필수로 걷어 낼 대상은 이 한 자리다."
    touches: [P5]
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구"
    line: 34
    claim: "herdr-core(hc)는 표 밖의 「권장」 이고 check_deps.py 가 판을 재지 않는다(본 판 hc 0.1.21). 필수로 바꾸려면 표에 들어가 강도 「멈춤」 이 되어야 한다."
    touches: [P5]
    decides: []
  - id: RC4
    path: "plugins/"
    anchor: "Grep 「herdr」 — spec-distill 아래 8파일에만 13건"
    claim: "quality-gates · project-init 플러그인 파일에는 herdr 가 나오지 않는다. Grep 은 심볼릭 링크를 건너뛰므로 이 수는 하한이다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/spec-distill/agents/doc-critic.md"
    anchor: "tools: Read, Grep, Glob"
    line: 14
    claim: "리뷰어의 쓰기 금지는 agent 정의 frontmatter 의 tools: 로 보장된다(integration-reviewer · relay-checker · doc-recritic 도 같다). hc 로 띄운 세션으로 옮기면 이 보장을 다른 수단으로 다시 세워야 한다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "\"\"\"roadmap_status.py — 로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다."
    line: 3
    claim: "칸반의 로드맵 · 에픽 단위 자료는 git 에서 계산되고 `--json`(1481행)으로 나온다. herdr 의 상태 값이 이 자료를 대신하지 못한다. 갤러리 mod 가 읽는 자료도 아니다."
    touches: [P8, P10]
    decides: [OQ5]
  - id: RC7
    path: "CLAUDE.md"
    anchor: "설치본은 판 문자열로 갱신을 알아챈다."
    claim: "플러그인 설치본의 갱신은 판 문자열로 일어난다. herdr 설정 폴더에 놓이는 mod 파일은 이 사슬 밖이라 깔고 갱신하는 걸음을 따로 지어야 한다."
    touches: []
    decides: []
```

전제 반증은 없다(hits: []). 그래서 「바꾸기(switched)」 는 내지 않았고, 원안을 다듬는 「다듬기(refined)」 를 권한다.

**핵심**
- herdr 패널 하나를 화면으로 두는 원안이 goal 의 「대시보드 하나」 에 맞는다. 여러 세션과 SSH 로 붙인 머신을 한 창에서 보는 자리는 herdr 뿐이다.
- 걷어 낼 대체 경로는 지휘자의 「hc 가 없으면 하위 agent 로」(RC2) 하나다.
- herdr 가 못 보는 하위 agent 는 플러그인의 settings 훅(SubagentStart · SubagentStop)으로 메운다. Claude Code mod 는 쓰지 않는다.
- herdr mod 를 플러그인에서 herdr 설정 폴더로 깔고 갱신하는 걸음이 새로 필요하다.

**본체가 직접 확인하지 않았던 (3)은 이번에 1차 자료로 확인했다**
- Linux 는 데스크톱 세션과 Vulkan 이 필요하다.
- Intel Mac 은 미리 만든 앱이 없어 소스로 빌드해야 한다.
- 원조 TUI 와 새 앱은 에이전트를 공유하지 않는다.

**본체 전제의 틀린 점 하나**
- 「herdr 패널은 HTML · CSS · 웹뷰를 못 쓴다」 는 반쯤 틀렸다. 설치본 형 정의(`/Users/jeonghokim/.config/herdr-app/gpui-kit.d.ts`)에 TextView.html 이 있어 HTML 을 그린다. CSS 만 못 쓴다.

**확인하지 못한 것**
- `claude --agent` 로 띄운 세션에 agent 정의의 tools: 제한이 걸리는지.

##### 게이트-전 확인

- 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건(builder 의 `premise_refutation.hits` 가 비어 있다).
- 근거 1(mods overview) [부착 P5] — 확인 — 받은 원문 overview.md 25 · 194행과 받은 글. P5 와 충돌하지 않는다(herdr 없이 그리는 자리가 «있다»는 사실이고 필수 결정을 반증하지 않는다).
- 근거 2(mods interface) [부착 P4 · P9] — 확인 — interface.md 928–933행 요소 표 · 1374 · 1263행.
- 근거 3(mods reference) [부착 P6 · P7 · P11] — 확인 — 받은 글의 그리는 자리 표 · 줄 수 한도 · `agent.spawn` · 저장소 한도.
- 근거 4(herdr FAQ) [부착 P1 · P5 · P8] — 확인 — FAQ 의 「They don't share agents」. 플랫폼 줄은 앱 README 13행으로 확인. 「약속 문구가 없다」 는 받은 글 안에 없다는 것까지만.
- 근거 5(herdr 앱 README) [부착 P1 · P5] — 확인 — README 13 · 99행.
- 근거 6(hooks) [부착 P4 · P10] — 확인 — hooks.md 46–47 · 248 · 2752 · 2792행.
- 근거 7(diagram-design README) [부착 P3 · P9] — 확인 — 이 기계 설치본 2.6.192 README 560–602행.
- 근거 8(gpui-kit.d.ts) [부착 P3 · P9 · P10] — 확인 — 20770행 · herdr.d.ts 14 · 554행.
- 근거 9(cli-reference) [비부착] — 대조 대상 아님. 덧붙임: builder 가 확인 못 했다고 한 것을 본체는 직접 실행으로 봤다 — agent 정의로 시작한 비대화형 세션은 정의의 도구 셋만 받았다.
- 전제 목록 지적 (1)의 사실 — 확인 — 설치본 형 정의에 `TextView.html` 이 있고 주석이 「CSS in HTML is not supported」 다. 라운드 3 질문의 「HTML 을 못 그립니다」 는 「HTML 로 화면을 짜지 못한다 · CSS 없는 HTML 글은 그린다」 로 고쳐 읽어야 한다.
- 리포 주장 RC29–RC35 — 일곱 모두 확인(줄은 `## R2` 의 확인 줄).
- 셈: 근거 9 중 부착 8 · 리포 주장 7 중 확인 7.

##### 사용자 선택

- S6 — 보완(적은 말의 「2」 = 둘째 선택지 「보완」). 적은 말 글자 그대로: 「2, Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해. 파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까 그리고 레퍼런스들도 반드시 찾도록 하고 그 방향으로 열려있어」
- 버림(builder 의 `refined_drops` 에서): hc 의 상태 값 넷만으로 칸반을 짓는 안.
- 사용자가 뒤집은 버림: 「Claude Code mod 는 화면으로도, 관측 층으로도 쓰지 않는다」 — S6 이 「Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해」 라 했으므로 버리지 않고 OQ7 로 연다.
- 미룬 버림: 「대체 경로를 걷어 낸다」 를 하위 agent 전체로 넓히는 해석 — OQ2 에서 사용자가 정한다.
- 전제 수정: P6 의 「네이티브 기능」 은 herdr 의 것과 Claude Code 의 것(mod 포함) 둘 다다(S6). P3 「화면은 전부 herdr 패널 안에서」 는 S6 으로 느슨해졌다 — 화면 자리는 OQ7 이다. 고친 전제로 다시 검토를 부르면 새 ST 다.
- 아직 읽지 못한 구절: 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 의 「이쪽」 이 가리키는 것 — R3 에서 조사 결과와 함께 되묻는다.

## 4. 게이트 실행 기록

- check_brief.py gate — exit 0 (2026-12-07) — web: enabled
- check_verbatim_coverage.py — brief 리뷰의 진입 게이트가 돌린다

## 5. 프로세스 로그

- round 1: path (a) · (b) — 첫 질문 앞에 범위 조사 · 레포 조사 · 만든 조사(herdr 설치본과 웹)를 돌리고 본체가 주장마다 그 자리를 읽었다. 넷을 물었다(갤러리 후보 · 세션으로 옮길 범위 · 레포 사실 싣기 · 모델과 추론 강도 표시)
- round 2: path (a) · (b) — 갤러리 후보 · 문서와 도표 보기 · 세션의 쓰기 제한을 조사하고 맹점 조사와 반대 논거 절차(ST1)를 돌렸다. 방향은 「보완」 으로 판정받았고 사용자가 Claude Code mod 를 열어 두게 했다
- round 3: path (a) · (b) — Claude Code mod 와 Paseo · Orca 레퍼런스를 찾았다. 레퍼런스 읽기 · 싣는 길 · 위험 열넷 · 리뷰어의 자리를 물었다
- round 4: path (b) — 밀린 질문 넷을 물었다(필수의 범위 · 넘어가는 길 · 칸반 단위 · 도표 요구 자리)
- round 5: path (b) — 되묻기. 「표준에 맞게」 가 가리키는 것 · 깊게 잡는 단계 · 리뷰 배경 자리 · 같은 이해를 물었고 표준과 관례 조사를 띄웠다
- round 6: path (a) · (b) — 표준 조사의 주장을 1차 자료로 확인했다. 가져올 부분 목록 · 표준 두 층 · 열린 질문 목록을 물었다. 포화 판정 1 은 「아직」 이었다
- round 7: path (a) · (b) — 빈 곳 여섯을 조사했다(조사 다섯과 본체 직접 하나). 사실을 싣는 길과 seed 의 전제 하나를 물었다. 포화 판정 2 도 「아직」 이었다
- round 8: path (b) — 빈 곳 일곱 가운데 넷이 앞 판정과 같은 자리라 사용자에게 돌아갔고, 사용자가 충분하다고 보고 끝내기를 골랐다. 이어서 분해 판단에서 「나눈다」 를 골랐다
- D6 — seed 의 「다시 검증할 것」 과 그 밖의 seed 문장은 라운드 1 의 조사와 본체 확인이 다시 봤다. 틀린 것 둘(갤러리에 칸반 기성품이 없다 · 질문 밖 배경은 전문 경로 한 줄)은 결과물 §5 에 바로잡아 실었다
- 판정자의 표시와 본체의 기록이 다른 곳 — 포화 판정 2 가 조사 15 · 19 · 21 을 본체보다 넓게 「결정을 바꿨다 · 열었다」 로 읽었다. 멈춤은 판정자의 것을 따랐다(상태 파일 R8)

- 확인 RC1 — 확인 — plugins/spec-distill/dependencies.md#«## 권장 도구» — herdr-core 는 표 밖 산문 절의 권장 의존이고 없으면 하위 agent 길, 판은 재지 않는다(적힌 판 hc 0.1.21)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#«hc 가 있다는 것» — 세션 길의 조건은 둘(`$HC_TERMINAL_ID` 와 `hc` 명령)이고 하나라도 없으면 한 줄 알리고 하위 agent 로 간다. 같은 절의 표에서 리뷰어 · 품질 게이트 담당자는 hc 가 있어도 하위 agent 다(「agent 정의의 `tools:` 가 쓰기를 막는다」)
- 확인 RC3 — 확인 — plugins/spec-distill/tests/test_team_docs.py#SessionWorkerDocs — 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 · 「하위 agent 길」 · 「hc 0.1.21」 을 시험이 고정한다. tests/test_epic_conductor_skill.sh 256행도 skill 설명의 같은 문구를 고정한다
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#seg_workers — hc 가 PATH 에 없으면 한 줄 내고 지나가고, 있으면 `hc ls --json --all` 의 state(live · finished)와 parent 로 담당자를 가른다
- 확인 RC5 — 확인 — plugins/spec-distill/README.md#«**herdr-core** (외부, 권장)» — 없으면 하위 agent, 설치를 요구하지 않음, 문법은 매번 `hc --skill` 에서. skills/epic-conductor/SKILL.md 6행의 설명도 같은 갈림을 적는다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS — 에픽 단계는 로드맵과 git 에서 계산하고(읽기만 · 네트워크 없음) 텍스트나 `--json` 으로 낸다. 단계 낱말은 열하나다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/control_plane.py#cache_file — 한 화면 지도(`show`)와 상태줄이 있고 캐시는 git 공용 폴더의 `devbrew/control-plane.json` 이다. JSON 을 내보내는 부명령은 없다
- 확인 RC8 — 확인 — plugins/spec-distill/scripts/conductor_state.py#docstring — 기계 상태 `machine.md` 는 이 기계에서만 뜻이 있는 것을 담고 키는 로드맵의 레포 상대경로다. `show` 는 JSON 을 낸다
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#docstring — 상태 브랜치 `conductor/<로드맵 폴더 이름>` 에 커밋으로 쓰고 올린다
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/conductor_status.py#STATUS_SECTIONS — 현황(STATUS)은 계산해 상태 브랜치에 쓰는 마크다운이고 절은 다섯(에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침)이다
- 확인 RC11 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#parse_roadmap — 로드맵 문법(frontmatter `type: roadmap` · `source_brief`)을 정하는 파서다
- 확인 RC12 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#«층 1 — 큰 그림 정합» — 프로필 셋과 템플릿에 도표를 요구하는 줄이 없다(도표 · diagram · SVG · 다이어그램 0건, 「그림」 4건은 「큰 그림」 이라는 낱말). `diagram-design` 문자열은 이번 의도 폴더 파일 셋에만 있다
- 확인 RC13 — 확인 — shared/tests/fixtures/ask-sites.tsv#«# 질문 자리 목록» — 질문 자리를 모은 표이고 `test_ask_recommendation.sh` 가 읽는다
- 확인 RC14 — 확인 — shared/docreview/scripts/docreview_state.py#cmd_gate_file — 전문 파일 `gate-r<라운드>.md` 를 쓴다. 질문 글의 「전문: 」 줄은 docreview_ask.py 의 `FULL_TEXT_HEAD` 다
- 확인 RC15 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#«어디서 일할지는 띄울 때 정한다» — 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다」(본체 직접)
- 확인 RC16 — 반증 — shared/docreview/agents/doc-critic.md#본문 — 그 자리에는 도표 · diagram · 다이어그램 낱말이 없고(doc-critic-web.md 도 0건) 주장은 「도표류 낱말로 잡혔다」 였다
- 확인 RC17 — 미확인 — plugins/quality-gates/skills/quality-pipeline/references/differential-test.md#«hc=» — herdr 와 무관한 셸 변수라는 주장인데 그 줄을 읽지 않았다(지금 열린 결정에 닿지 않는다)
- 확인 RC18 — 미확인 — plugins/spec-distill/references/team-files.md#«§1 팀 폴더» — 절 구성 주장 가운데 752행(`hc keys` 가 질문 창의 우회 길)만 읽었다
- 확인 RC19 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나 — 표 12행 「쓰기 권한 없는 리뷰어(통합 리뷰어 · 옮김 대조) | 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」. hc 로 갈리는 줄은 11행 하나다
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — 17행 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」
- 확인 RC21 — 확인 — plugins/spec-distill/tests/test_team_docs.py#test_readme_prerequisites_recommend_herdr_core — 492행이 「권장」 · 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 를 고정한다. test_conductor_dispatch_reference.sh 111행 · test_epic_conductor_skill.sh 256행도 같은 계열 문구를 고정한다
- 확인 RC22 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 36행 「이 절은 표가 아니고 `check_deps.py` 가 판을 재지 않는다」. 그 절이 이름 붙인 것은 herdr-core 뿐이고 herdr 앱은 없다
- 확인 RC23 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 30행 재지 못한 것 ③ 「다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다)」
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#세션 꼬리 — 116행 「꼬리표 없이 들어온 말은 사용자가 이 세션에 직접 한 말이다 — 그 말을 따르고」
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#세션 담당자 — 90–91행 띄우는 명령에 `claude --model <모델>` 만 있고 도구 제한 인자가 없다
- 확인 RC26 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 고르기 — 24–26행 「모델 이름은 문서에 박지 않는다」 · 「리더가 모델을 고르지 않는다」 · 「생각 깊이는 다루지 않고」
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 33행 `TEXT_KEYS = ("test_command", "review_model")` · 49행 로드맵 층 키에도 `review_model`
- 확인 RC28 — 확인 — CLAUDE.md#플러그인 — 「설치본은 판 문자열로 갱신을 알아챈다」. 판 올림이 닿는 것은 `plugins/<X>/` 와 그 플러그인이 싣는 `shared/` 파일이다
- 확인 RC29 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나 — RC19 와 같은 표(builder 가 낸 주장)
- 확인 RC30 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — RC20 과 같은 문장(builder 가 낸 주장)
- 확인 RC31 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 「herdr-core(`hc`) — 권장 … 본 판은 hc 0.1.21(2026-11-22)이다」. 강도 낱말 셋(멈춤 · 알림 · 기록)은 shared/deps/check_deps.py 35행
- 확인 RC32 — 확인 — plugins/ — herdr 낱말이 나오는 추적 파일은 plugins/spec-distill 아래 9개뿐이다(git grep 으로 셈 — builder 는 Grep 으로 8개라 했다). quality-gates · project-init · plugin-audit · shared 는 0
- 확인 RC33 — 확인 — plugins/spec-distill/agents/doc-critic.md#tools — 14행 `tools: Read, Grep, Glob`. integration-reviewer 13행 · relay-checker 14행 · doc-recritic 15행도 같다
- 확인 RC34 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#머리 주석 — 3행 「로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다」 · 1481행 `--json`
- 확인 RC35 — 확인 — CLAUDE.md#플러그인 — RC28 과 같은 문장(builder 가 낸 주장)
- 확인 RC36 — 확인 — plugins/spec-distill/dependencies.md#의존 표 — 20행 「| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |」. 다른 플러그인 셋도 2.1.332(2026-11-26). mod 를 쓰려면 필요한 최소 판 요구는 레포에 없다
- 확인 RC37 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 29행 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다」. 레포는 문서에 없는 세션 기록 칸에 이미 기대고 있다
- 확인 RC38 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 36행 「herdr-core(`hc`) — 권장」. 사용자가 정한 「herdr 필수」 는 아직 이 파일에 없다(이 일의 결과로 바뀔 자리다)
- 확인 RC39 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 「대시보드는 설정값과 실제로 돈 모델 · 추론 강도를 함께 보이고, 다르면 표시한다」 · 「어디서 읽을지는 대시보드 세션이 정한다」 · 「레포 `.devbrew.md` 는 머지 뒤 반영된다는 것을 함께 넘긴다」 가 그 절에 있다. 다만 그 절은 「키 열 개의 꼴」 이라 쓰고 수용 기준(AC2)과 옆 세션 글은 아홉이다 — 그 문서 안의 어긋남 [RC39 → OQ22]
- 확인 RC40 — 확인 — origin/main:shared/settings/model_tier.py#main — 명령 `tier <등급> [--root DIR]`(rc 0 · 3 · 등급 이름이 틀리면 argparse 의 2) · `codex-profile [--root DIR]`(rc 0 · 1 · 3) · stderr 「값의 출처: …」. 두 플러그인 scripts/ 에 심볼릭 링크(mode 120000)로 실려 있다 [RC40 → OQ22]
- 확인 RC39 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 주장과 일치(키 수 표기만 그 문서 안에서 열 · 아홉으로 어긋난다)
- 확인 RC40 — 확인 — origin/main:shared/settings/model_tier.py#main — 주장과 일치
- 확인 RC41 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 기대는 칸 목록에 모델 · 추론 강도가 없다. 확인한 판 2.1.296–2.1.327 [RC41 → OQ22]
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/session_record.py#isSidechain — model · effort 를 읽는 줄이 0 이고, 그 칸들을 읽는 비테스트 파일은 이것 하나다 [RC42 → OQ22]
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#roadmap_model — 지휘 원장 · 상태 스크립트 셋에서 맞는 줄은 모듈 이름뿐이다. 넘긴 모델 · 추론 강도를 적는 칸이 없다 [RC43 → OQ22]
- 확인 RC44 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다 — 세션 명령에 `--model` 만 있고 `--effort` 는 없다(이 작업 트리의 판 — main 은 모델 설정 일로 바뀌었을 수 있다) [RC44 → OQ22]
- 확인 RC45 — 확인 — origin/main:shared/settings/model_tier.py#tier — stdout `<모델> <강도>` · stderr 값의 출처 · rc 0 | 3 | 2 [RC45 → OQ22]
- 확인 RC46 — 확인 — origin/main:shared/settings/model_tier.py#codex-profile — rc 0 | 1 | 3. 설정값만 내고 실제로 돈 값을 읽는 코드는 없다 [RC46 → OQ22]
- 확인 RC47 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 실제로 돈 값의 출처 후보로 적힌 것은 Claude Code mod 의 응답 결과 하나다 [RC47 → OQ22]
- 확인 RC48 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Handoff Context — 「실제로 돈 모델 · 추론 강도를 출력으로 확인한다」 고만 적고 어느 출력인지는 적지 않는다 [RC48 → OQ22]
- 확인 RC49 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Non-goals — 하니스가 바꾼 값은 막지 않고 「대시보드의 「실제로 돈 값」 으로 보인다」 [RC49 → OQ22]
- 확인 RC50 — 확인 — shared/docreview/scripts/docreview_ask.py#gate_file_text — 전문 파일은 머리 한 줄 + 고정 제목 구역 둘(`## 지금 게이트 글` · `## 이 라운드의 지적 원문`) [RC50 → OQ17]
- 확인 RC51 — 확인 — shared/docreview/scripts/docreview_ask.py#_ORIGINAL_FIELDS — 지적마다 그대로 두면 · 고치면 · 근거 · 자리 넷으로 칸이 갈린다. 정할 것 · 추천 · 위험이라는 이름의 칸은 없다 [RC51 → OQ17]
- 확인 RC52 — 확인 — shared/docreview/scripts/docreview_state.py#_rg_decide — 게이트 글의 결정 항목도 같은 라벨 줄(+ 대안)이고, render_gate 는 「기계가 읽는 것은 `gate` JSON 이고 이 글이 아니다」 라고 적는다 [RC52 → OQ17]
- 확인 RC53 — 확인 — shared/docreview/scripts/docreview_state.py#cmd_gate_file — 라운드마다 리뷰 원장 폴더의 `gate-r<n>.md` 로 쓴다 [RC53 → OQ17]
- 확인 RC54 — 확인 — shared/docreview/scripts/docreview_ask.py#render_material — 질문 재료는 고정 라벨 줄(본문 · 상태 · 전문 · 선택지 · 고치면 · 그대로 두면 · 덧줄 · 고정 얻음 · 고정 설명)이다 [RC54 → OQ17]
- 확인 RC55 — 확인 — shared/docreview/references/reviewing-document.md#질문은 질문 창만 보고 고를 수 있게 — 본문 · 상태 · 덧줄 · 전문 줄을 엔진이 낸 글자 그대로. 기타 칸에 「전문」 을 쓰면 그 파일 글을 보인다. proceed-gate.md 에 「전문: <경로>」 한 줄 [RC55 → OQ17]
- 확인 RC56 — 확인 — shared/tests/test_ask_recommendation.sh#guards — 고정하는 것은 질문의 추천 표시뿐이다. 배경의 구조는 고정하지 않는다 [RC56 → OQ17]
- 확인 RC57 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#사람 자리 — 하위는 쉬운 요약(무엇을 정하나 · 고르면 무엇이 달라지나 · 배경)과 원문 둘을 돌려보내고, 옮김 기록 `relay-<번호>.md` 가 남는다. 정할 것 · 추천 · 근거 · 위험을 가르는 고정 칸은 없다 [RC57 → OQ17]
- 확인 RC58 — 확인 — plugins/spec-distill/agents/relay-checker.md#relay_files — 옮김 기록은 모델(대조 agent)이 읽는 대상이고 프로그램이 파싱하지 않는다 [RC58 → OQ17]
- 확인 RC59 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#형식 — `result.md` 는 고정 제목 구역(판정 · 범위 · 지적 · 고칠 목록 등)이고, 지휘자의 머지 앞 리뷰가 그 이름으로 읽는다고 그 문서가 적는다 [RC59 → OQ17]
- 확인 RC60 — 미확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#머지 앞 리뷰 상태 — 상태 파일을 `qg_review_state.py` 로만 다루고 원본이 보관 폴더의 `result.md` · `findings-pre-merge.yaml` 이라는 것은 맞다. 「…(전문: <보관 폴더 이름>의 지적 목록)」 문장은 본체가 그 파일에서 찾지 못했다 [RC60 → OQ17]
- 확인 RC61 — 확인 — plugins/spec-distill/references/conducting-step-5.md#승인 기록 다시 보이기 — 머지 전 확인 글은 지휘자가 지휘 기록 · 옮김 기록에서 모아 보이는 글이고, 그 글 자체를 파일로 쓰는 규칙은 없다 [RC61 → OQ17]
- 확인 RC62 — 확인 — docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md#레포 현황은 framing 단계에서 — 「질문 밖 배경은 전문이라 부르는 md 파일의 경로 한 줄로 가며」 는 seed 가 직접 확인하지 않았다고 밝힌 보고이고, RC50–RC61 로 보면 문서 리뷰에만 맞다. 나머지 셋(옮긴 질문 · 코드 리뷰 · 승인과 머지)에는 같은 장치가 없다 [RC62 → OQ17]
- 확인 RC63 — 확인 — docs/superpowers/plans/2026-11-20-conductor-state-branch-plan2.md#Task 1: 다시 확인 — 계획의 태스크는 `### Task N` 제목 아래 `- [ ] **Step M: …**` 체크박스다. 계획 파일은 139개가 git 에 있다 [RC63 → OQ13]
- 확인 RC64 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#impl_done — `## 구현 대조 — <계획 경로>` 제목이 있는지만 본다. 계획 단위의 완료 표지다 [RC64 → OQ13]
- 확인 RC65 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#progress — 구현 단계는 계획 수 대비 구현 대조 절 수로 센다. 태스크 체크박스는 세지 않는다(커밋 꼬리말로 「구현 중」 을 가르는 부분은 본체가 읽은 범위 밖이다) [RC65 → OQ13]
- 확인 RC66 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS — `--json` 의 블록은 에픽 단위이고 `task_status` 는 에픽 단계를 pending · in_progress · completed 로 접은 값이다. 태스크 단위 칸은 없다 [RC66 → OQ13]
- 확인 RC67 — 확인 — plugins/spec-distill/CHANGELOG.md#.superpowers/sdd — 「`.superpowers/sdd/` 는 `.gitignore` 가 `*` 라 프로젝트 종료 시 사라진다.」 는 문장이 있다(폴더는 이 작업 트리에 없어 직접 보지 못했다) [RC67 → OQ13]
- 확인 RC68 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#시험 기록 — sdd-mirror 는 사용자 홈의 레포 밖 폴더다 [RC68 → OQ18]
- 확인 RC69 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#일과 결과는 파일로 — 담당자는 결과 파일을 쓰고 리더에게 `hc send` 로 「끝 · 물음 · 막힘 · 중간 — <경로>」 한 줄만 보낸다. 태스크 단위 진행 알림은 없다 [RC69 → OQ13]
- 확인 RC70 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#team 형식 — 보고는 과제 폴더 `results/` 의 결과 파일 줄이고 수용 기준마다 `AC<번호>: 구현됨 | 미룸 | 빠짐` 줄을 쓴다(그 파일이 git 에 실리는지는 확인하지 못했다) [RC70 → OQ13]
- 확인 RC71 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#NOTICE — 「번호 기록은 기계 상태라 이 기계에만 있다」. 단계는 git 트리만 읽어 푸시된 것은 다른 기계에서도 같게 계산된다 [RC71 → OQ18]

### 본체가 1차 자료로 다시 읽은 웹 주장

- 확인 — 패널은 HTML · CSS · 웹뷰를 못 쓴다(설치본 39행)
- 확인 — 마크다운을 그리고 SVG · 이미지는 mod 폴더의 파일로 싣는다(설치본 1366행 · 1153행). 문자열로 만든 SVG 를 바로 그리는지 · 마크다운 표 · Mermaid 류 도표는 확인 못 함
- 확인 — mod 를 터미널 옆 칸으로 둘 수 있고 문서가 그 예로 「a markdown viewer, a board, a git panel」 을 든다(설치본 135–136행)
- 확인 — 상태를 기계가 읽는 꼴로 낸다: `hc ls --json`(터미널마다 address · agent · cwd · name · parent · state · status · turn · where) · `hc events`(바뀔 때마다 JSON 한 줄, 라벨로 거름) · `hc schema`. 에이전트 상태 값은 넷(working · blocked · idle · done)이다
- 확인 — mod 는 권한 제한 없이 도는 코드다(설치본 1488행)
- 확인 — 깔린 hc 는 0.1.23 이고 레포에 적힌 판은 0.1.21 이다. 앱 변경 기록의 맨 위는 0.1.20(2026-12-03)이다. 이 세션은 hc 터미널 안에서 돈다
- 확인 못 함 — 갤러리 전체 수(조사 3 은 mod 576개라 함) · 목록 뒷부분 · 원격 머신의 실제 동작(이 기계에 등록된 머신 0) · herdr 밖 칸반 선례의 한계(2차 자료 하나)
- 확인 못 한 것: 다른 머신에 붙인 상태에서 mod 가 그 머신의 파일을 읽는 실제 동작(`exec` · `readTextFile` 에 `on` 칸이 있다는 것까지만 봤다 — 이 기계에 붙인 머신이 없다) · herdr 의 호환 약속이 «없다»는 것(받은 글 안에 없다는 것까지만).
- 확인 못 한 것: 조사 11 이 검색 요약으로만 낸 후보들(open-effort · claude-mermaid-preview · better-ask-picker · cctop 노트 · 이슈 104818) — 본체도 원문을 읽지 않았다. mod API 의 안정 단계 선언(문서에서 못 찾음 — 조사 보고와 같다). 다른 머신의 자료를 보인 mod 패널의 실제 예.
- 웹 확인 — 확인 — https://www.superlogical.com/rex/docs/build/program-status — OSC 7501 개정 0.4(2026-10-10 「Feature detection reply may list supported states and kinds.」) · state 다섯 idle · working · done · blocked · error 와 상태가 아닌 clear · kind 는 blocked 에만 permission · question · auth · 키 일곱 state · id · kind · progress · app · title · msg. 이 페이지는 스스로를 표준이라 부르지 않고 저자를 적지 않는다(개정 0.1 「Initial draft.」). 구현으로 이름을 댄 것은 Rex 뿐이다
- 웹 확인 — 확인 — herdr.dev FAQ(받아 둔 fetched-herdr/faq.html) — 「Agents that support OSC 7501, an open status protocol, also show whether they're working, done or need you.」 · 「The list shows agents that report their status through OSC 7501」 · 「An agent running inside tmux within Herdr can't report through tmux.」 · 한 줄 예 `printf '\e]7501;state=blocked:app=my-agent\e\\'`. 곧 herdr 앱(herdr-core 위)은 OSC 7501 로 상태를 받는다 — 조사 12 가 맞다. 조사 14 가 읽은 herdr.dev/tui/docs 는 옛 TUI 문서이고 앱과 다른 제품이다(「They don't share agents」)
- 웹 확인 — 확인 — https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/ — 「must belong to one of three status categories – To do, In progress, or Done」 · 색 회색 · 파랑 · 초록은 「this can't be customized」
- 웹 확인 — 부분 확인 — https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/ — 깃발은 상태가 아니라 따로 붙는 표시(Flagged 칸 · 값 Impediment · 카드가 노랑)라는 것은 원문이 아니라 페이지 요약으로만 받았다
- 웹 확인 — 확인 — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories — 분류 표는 다섯(Proposed · In Progress · Resolved · Completed · Removed)이고 본문 문장은 넷만 든다(Removed 빠짐) — 페이지 안의 어긋남
- 웹 확인 — 확인 — https://kanbanguides.org/english/ — 2025-05 판(v2025.5). 워크플로 정의의 요소 여섯(일의 단위 · 시작과 끝 · 상태 하나 이상 · WIP 를 다스리는 법 · 상태 사이를 흐르는 정책 · 걸릴 시간의 예상 SLE) · 꼭 재는 지표 넷(WIP · Throughput · Work Item Age · Cycle Time) · 막힘은 「Unblocking blocked work.」 한 번뿐 · 「There are no specific guidelines for how a visualization should look.」
- 웹 확인 — 확인 — https://agentclientprotocol.com/protocol/v1/agent-plan.md · tool-calls.md — 계획 항목 status 는 pending · in_progress · completed, priority 는 high · medium · low(값마다의 뜻은 적지 않는다). 도구 호출 status 는 pending · in_progress · completed · failed
- 확인 못 함 — Linear 의 상태 분류 낱말(문서 주소가 404) · GitHub Projects 의 기본 상태 셋 · NN/g 의 색 지침 · Jira Initiative 가 공식 계층인지 · OSC 7501 을 낸 사람과 시제품 구현 목록(mitchellh.com 글) · ACP 지원 에이전트 수. 본체가 다시 읽지 않았다 — 결과물에 「확인 못 함」 으로 둔다
- 웹 확인 — 확인 — https://code.claude.com/docs/en/plugins/mods/events.md — 「`result.usage` holds the token counts the Claude API reports for a request, plus the `model` that answered」 · 「The hook runs for subagents' requests too, so check `e.agentId`」 [→ OQ22]
- 웹 확인 — 확인 — https://raw.githubusercontent.com/anthropics/claude-code/main/mods/types/claude-code.d.ts — 「The model that answered, as the step's `usage.model` has it.」 · 「The effort it carried; absent where none was sent.」 · 「What a request carries may be less: a model caps it, or takes none (`lastRequest`).」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/sessions.md — 「The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release.」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/hooks.md — 공통 입력 `effort` 는 「including a skill's, subagent's, or `ultrathink` level」 · 「If the model doesn't support your level, `level` is the level that ran.」 · 「Only `SessionStart` hooks can receive a `model` field, and Claude Code doesn't always include it.」 · 「use a PostModelSwitch hook to follow the model as it changes during a session」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/statusline.md — `effort.level` 은 세션에 정한 수준이고 「not one that a skill, a subagent, or `ultrathink` set」 [→ OQ22]
- 확인 못 함 — 헤드리스 결과의 모델별 사용량(modelUsage) · Agent SDK 메시지의 model · effort 칸 · 대체 모델과 빠른 모드의 동작(model-config · fast-mode) · mod 의 훅이 Team · Enterprise 로그인 세션에서 관리자가 설치한 mod 가 아니면 돌지 않는다는 것(v2.1.328+). 본체가 다시 읽지 않았다 [→ OQ22]
- 웹 확인 — 확인 — herdr 설치본 herdr.d.ts(이 기계) — 「Reads UTF-8 text (up to 1 MiB), or null if absent.」 · 「`on`: from that machine (a space's `machine`).」 · `readTextFile(path, options?: { on?: string | null })` [→ OQ7]
- 웹 확인 — 확인 — herdr 설치본 AGENTS.md(이 기계) — 「`exec(cmd, args, { cwd, on, timeout })` … `on: space.machine` runs there, omitted means local」 · 「defaults to 30,000 and is capped at 600,000 (10 minutes)」 · 「`writeTextFile(path, text, expected)` (here only)」 · 「`watchFolder(dir)` (here only; poll a remote space's folder)」 [→ OQ7]
- 확인 못 함 — herdr-core 의 machines 문서 원문(끊겼을 때 다시 잇는 간격) · security 문서 · 갤러리에서 여러 머신을 다룬다는 mod 들이 실제로 이 길을 쓰는지(설명만 읽었다) · mod 코드가 어느 머신에서 도는지의 직접 서술 [→ OQ7]
- 웹 확인 — 확인 — https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md — 2.1.295 「Added Program Status Protocol (OSC 7501) support: terminals that implement it can show whether Claude Code is working, waiting on you, or done」 · 2.1.326 에 같은 규격의 수정 셋(「background commands, monitors and MCP tasks are listed, and a session waiting on them shows as working instead of done」 등). 이 기계의 Claude Code 는 2.1.337. 조사 8 의 「2.1.295 부터 지원」 이 맞고 조사 14 의 「시제품 구현」 은 낡은 서술이다 [→ OQ13]
- 웹 확인 — 확인 — `hc schema`(hc 0.1.23, 이 기계) — Status: 「One 7501 record. Words are the program's own; nothing is translated.」 · kind: 「permission, question or auth (blocked only, when the program said).」 · 「Other 7501 records by id (programs reporting on several things).」 [→ OQ13]

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 22건 · 열린 채 남은 항목 0건(ask · decide 의 열린 것 없음). 고치기로 했고 엔진의 반영 확인을 기다리는 결정 1건(abf668a4#r3.1) · 엔진이 반영을 확인하지 못한 fix 5건(27f26983#r3.1 · 3a8d7d78#r3.1 · 3a8d7d78#r3.2 · 6b4be04a#r3.1 · 8aeff08b#r3.1) — 여섯 다 글은 고쳤고, 사용자가 추가 라운드를 「열지 않음」 으로 골라 다음 라운드의 관측이 없다. 버린 지적(drop) 7건은 글을 고쳤으나 범위 제목과 고친 절이 달라 엔진이 적용을 보지 못한 것이다(사유는 `## 8` 의 각 줄).
- codex: 없음 — exit_nonzero(사용 한도 · 실제 호출 3회 · 성공 0) · 웹: Claude doc-critic-web · codex 부재(한도)
- degrade: codex:exit_nonzero(사용 한도)
- 그 밖: 번들이 100KB 를 넘어 탐지 · 재비판 agent 에 문서와 프로필을 내용 대신 파일 경로로 넘겼다(세 라운드 모두). 1단계에서의 사용자 선택 — 화면 자리 「고친다 — herdr 패널도 열어 둔다」(S35) · 덩어리 이름 「바꾼다 — herdr 에서 보이게 하기」(S36) · 추가 라운드 「열지 않음」.

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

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

## 7. 확산 원자료

- «herdr-app-readme» — https://github.com/herdrdev/herdr-app — README 13행(플랫폼 조건) · 80행(mod 는 설정 폴더의 파일) · 94행(배경 갱신) · 98행(쓰임 자료 보내기 기본 켜짐) · 99행(mod 는 검토되지 않은 코드)
- «herdr-agents-md» — https://raw.githubusercontent.com/herdrdev/herdr-app/master/defaults/AGENTS.md — 이 기계의 설치본도 같은 글이다. 패널은 HTML · CSS · 웹뷰를 못 쓴다(39행) · 옆 칸의 예(135–136행) · 다른 머신에서 명령 실행과 파일 읽기 · 쓰기와 폴더 감시는 이 기계만 · 권한 제한 없음(1488행)
- «herdr-dts-local» — 이 기계의 herdr 설치본 형 정의(herdr.d.ts · gpui-kit.d.ts) — 글 보기 요소 · 「CSS in HTML is not supported」 · readTextFile 의 1 MiB 와 머신 칸
- «herdr-core» — https://herdr.dev/core/ — 코어의 터미널 · 에이전트 목록. 저장소는 https://github.com/herdrdev/herdr-core
- «hc-local» — 이 기계의 hc 0.1.23 — hc ls --json · hc events · hc schema 의 출력(주소 없음 — 직접 실행)
- «herdr-faq» — https://herdr.dev/faq — OSC 7501 로 상태를 받는다 · tmux 안에서는 알릴 수 없다 · 제품 셋은 에이전트를 공유하지 않는다
- «herdr-mods-gallery» — https://herdr.dev/mods — 공개 갤러리. 앞부분만 글자 그대로 받았다
- «herdr-board-example» — https://github.com/herdrdev/herdr-layout-examples/tree/main/board — 공식 Board 예제
- «herdr-openspec» — https://raw.githubusercontent.com/AshMcConnell/herdr-openspec/main/README.md — OpenSpec 패널
- «herdr-xo-board» — https://raw.githubusercontent.com/jkuepker/herdr-layouts/main/board/RECIPE.md — Board(jkuepker)
- «herdr-kanban-dougcunha» — https://raw.githubusercontent.com/dougcunha/herdr-mods/main/kanban-app/README.md — Kanban
- «herdr-agent-board-jacob» — https://github.com/JacobAtchley/herdr-addons — Agent Board
- «herdr-agent-board-jameson» — https://raw.githubusercontent.com/Jameson13B/herdr-agent-board/main/README.md — Agent Board(머신 거르기)
- «herdr-herdboard» — https://raw.githubusercontent.com/TJbarros/herdboard/main/README.md — Herdboard
- «herdr-dynamic-board» — https://raw.githubusercontent.com/Isitea/herdr-dynamic-board/main/README.md — Dynamic Board
- «herdr-mission-control» — https://github.com/CiprianSpiridon/herdr-mission-control — Mission Control
- «herdr-cockpit» — https://raw.githubusercontent.com/quaresc/cockpit/main/README.md — Cockpit
- «herdr-triage» — https://herdr.dev/layouts/sgomez/herdr-triage/ — Triage(갤러리 페이지)
- «herdr-control-tower» — https://herdr.dev/layouts/lcalmsky/herdr-control-tower/ — Control Tower(갤러리 페이지)
- «herdr-crew-board» — https://raw.githubusercontent.com/vib-z/herdr-layouts/main/README.md — The Crew Board 묶음
- «herdr-tasks» — https://raw.githubusercontent.com/mbaljeetsingh/herdr-tasks/main/README.md — Tasks
- «herdr-sdd-focused» — https://herdr.dev/mods/josedugu/sdd-focused/ — SDD-Focused(갤러리 페이지)
- «herdr-md» — https://github.com/ryanthedev/herdr-md — herdr-md
- «herdr-file-preview» — https://github.com/bborrero14/herdr-file-preview — File Preview
- «herdr-markdown-panel» — https://raw.githubusercontent.com/jlopezlira/herdr-kanso/main/markdown-panel/RECIPE.md — Markdown panel
- «herdr-markdown-reader» — https://raw.githubusercontent.com/kissmikijr/herdr-markdown-reader/main/RECIPE.md — Markdown Reader
- «herdr-markdown-browser» — https://github.com/ohneda/herdr-markdown-browser — Markdown Browser
- «diagram-design-readme» — https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md — 내보내기와 Playwright(이 기계 설치본 2.6.192 의 README 로 확인)
- «cc-mods-overview» — https://code.claude.com/docs/en/plugins/mods/overview.md — mod 개요 · 공식 예제의 자리 · 샌드박스 밖
- «cc-mods-reference» — https://code.claude.com/docs/en/plugins/mods/reference.md — 한도표(질문 창 위 요소 12줄 · 이미지 한도)
- «cc-mods-interface» — https://code.claude.com/docs/en/plugins/mods/interface.md — 패널과 요소(터미널은 SVG 요소를 그리지 않는다)
- «cc-mods-examples» — https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods — 공식 예제 셋
- «cc-flightdeck» — https://github.com/scasella/claude-flightdeck — claude-flightdeck
- «cc-agent-tree» — https://github.com/pedrowillen/claude-agent-tree — claude-agent-tree
- «cc-mission-control» — https://github.com/plagemes/claude-mods/tree/main/mods/mission-control — mission-control
- «cc-open-effort» — https://github.com/JakkapatB/open-effort — open-effort(검색 결과 요약 기준)
- «cc-mermaid-preview» — https://github.com/bizcrew-developer/claude-mermaid-preview — claude-mermaid-preview
- «cc-better-ask-picker» — https://github.com/togishima/better-ask-picker — better-ask-picker(README 미확인)
- «cc-hooks» — https://code.claude.com/docs/en/hooks.md — 공통 입력의 effort · 세션 시작 훅의 model · 모델 전환 훅 · 하위 agent 시작과 끝 훅
- «cc-sub-agents» — https://code.claude.com/docs/en/sub-agents — agent 정의로 시작한 세션의 도구 제한
- «cc-cli-reference» — https://code.claude.com/docs/en/cli-reference — 세션을 agent 정의로 시작하는 인자
- «cc-mods-events» — https://code.claude.com/docs/en/plugins/mods/events.md — 요청 사건의 답한 모델
- «cc-mods-types» — https://raw.githubusercontent.com/anthropics/claude-code/main/mods/types/claude-code.d.ts — 형 정의의 모델과 추론 강도 칸
- «cc-sessions» — https://code.claude.com/docs/en/sessions.md — 세션 기록 파일은 내부 형식
- «cc-statusline» — https://code.claude.com/docs/en/statusline.md — 상태줄의 추론 강도는 세션 수준
- «cc-changelog» — https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md — 2.1.295 의 OSC 7501 지원 · 2.1.326 의 수정
- «paseo» — https://raw.githubusercontent.com/getpaseo/paseo/main/README.md — Paseo README. 사이트는 https://paseo.sh
- «orca» — https://raw.githubusercontent.com/stablyai/orca/main/README.md — Orca README
- «vibe-kanban» — https://github.com/BloopAI/vibe-kanban — 종료 공지는 https://vibekanban.com/shutdown
- «osc7501» — https://www.superlogical.com/rex/docs/build/program-status — OSC 7501 개정 0.4
- «jira-status-category» — https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/ — 상태 분류 셋
- «jira-flag» — https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/ — 깃발(요약으로만 받음)
- «azure-state-categories» — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories — 상태 분류 표
- «kanban-guide» — https://kanbanguides.org/english/ — Kanban Guide 2025-05
- «acp» — https://agentclientprotocol.com/protocol/v1/agent-plan.md — 계획 항목과 도구 호출의 상태
- «gfm-task-list» — https://github.github.com/gfm/#task-list-items-extension- — 할 일 목록 항목
- «model-routing-session» — 옆 세션(모델 설정 일)이 2026-12-07 에 전한 글(주소 없음) — 사용자의 말이 아니다. 내용은 레포에서 확인했다(RC39 · RC40)
- «research-report-unverified» — 조사 보고에만 있고 본체가 1차 자료로 다시 읽지 않은 주장(주소 없음) — 상태 파일의 조사 원문에 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 2c0abd98#r1.1 · "고친다 — 꼭 안 만들어도 된다 (권장)" — 사용자는 HTML 을 「안 만들어도 된다」 고 했고 아티팩트로 올리는 길을 막지 않는다고 골랐는데, 문서는 「만들지 않는다」 는 금지로 적고 아티팩트 길은 어디에도 싣지 않았다 (Non-goal 첫 줄 · C2).
- D1.2 · r1 · adopt · 2c0abd98#r1.2 · "고친다 — 패널 답은 열어 둔다 (권장)" — 리뷰의 답을 패널에서 받지 않는다고 Non-goal 로 못박았는데, 사용자는 패널에서 받을지를 아직 정하지 않았고 조사한 뒤 정한다고 골랐다 (Non-goal 셋째 줄 · C9).
- D1.3 · r1 · adopt · a6484ced#r1.1 · "고친다 — 도표 HTML 은 원본으로 인정 (권장)" — HTML 을 만들지 않는다는 결정과 도표를 diagram-design 으로 그린다는 결정이 부딪친다 — diagram-design 이 기본으로 내는 결과물이 HTML 파일 하나이기 때문이다. 도표용 HTML 을 예외로 둘지, 도표 기본 도구를 바꿀지 정해야 한다 (Non-goal 첫 줄 · C2 · C5).
- D2.4 · r2 · adopt · 2c0abd98#r2.1 · "고친다 — 네 칸은 예시로 (권장)" — 사용자는 「정할 것 · 추천 · 근거 · 위험」 을 예시로 들며 이 꼴이면 잘못 고를 문제가 없겠느냐고 물었는데, Goal 은 그 네 칸을 핵심의 정의로 못박아 적었다 (S19)
- D2.5 · r2 · adopt · 5d052b11#r2.1 · "고친다 — 맞는 목표라고 확인" — 사용자가 이 자리에서 말하지 않았다고 문서 스스로 밝힌 목표(모델 · 추론 강도의 설정값과 실제로 돈 값을 견줘 다르면 표시)가 Goal 에 들어 있다 — 사용자가 고른 것은 표시 요구를 범위에 넣는다까지다 (S5)
- D2.6 · r2 · adopt · abf668a4#r2.1 · "고친다 — 보이는지 확인 뒤 정함 (권장)" — 리뷰어를 herdr 세션으로 옮기기로 한 까닭은 하위 agent 가 herdr 에 보이지 않는다는 것인데, 상태 규격은 한 터미널 아래 일꾼별 기록을 따로 싣게 돼 있고 문서도 그 전제를 아직 확인하지 않았다고 적는다 — 세션으로 옮기는 것을 지금 정해 둘지, 하위 agent 가 herdr 에 보이는지 확인한 뒤 정할지 (D15 · 위험 K3 · K6)
- D2.7 · r2 · adopt · abf668a4#r2.2 · "고친다 — 터미널 밖 세션도 멈춤 (권장)" — 지금 레포에서 herdr 가 있다는 것은 설치만이 아니라 세션이 herdr 터미널 안에서 열렸다는 것까지인데, 문서는 herdr 없는 소비자를 설치 안내로 넘긴다고만 적었다 — herdr 를 깔고도 터미널 밖(IDE 확장 · 데스크톱 앱 · 일반 터미널 · 헤드리스)에서 연 세션을 멈추게 할지 정해야 한다 (C4 · D17 · OQ12)
- D2.8 · r2 · adopt · 9fc21985#r2.1 · "현재 변경 유지 — HTML 줄 고침 (권장)" — finding 없이 바뀜: 무엇 (modified)
- D2.9 · r2 · adopt · 5313848d#r2.1 · "현재 변경 유지 — 에픽 설계 줄 추가 (권장)" — finding 없이 바뀜: 왜 (modified)
- D2.10 · r2 · adopt · 062cd308#r2.1 · "현재 변경 유지 — 새 제목과 고친 줄 (권장)" — finding 없이 바뀜: 사용자가 정한 것 (아직 전부 잠정이다) (added)
- D2.11 · r2 · adopt · c1831335#r2.1 · "현재 변경 유지 — 옛 제목 없앰 (권장)" — finding 없이 바뀜: 확정된 것 (removed)
- D2.12 · r2 · adopt · 510e03a1#r2.1 · "현재 변경 유지 — 빠진 원문 줄 추가 (권장)" — finding 없이 바뀜: 열린 질문 여섯 — 유추하지 말고 설계에서 사용자와 정한다 (modified)
- D2.13 · r2 · adopt · 6a238982#r2.1 · "현재 변경 유지 — 리뷰어 · 방향 검토 줄 (권장)" — finding 없이 바뀜: 해결한 결정 (modified)
- D2.14 · r2 · adopt · 83928183#r2.1 · "현재 변경 유지 — HTML 결정 문구 (권장)" — finding 없이 바뀜: 기각한 것과 바로잡은 것 (modified)
- D2.15 · r2 · drop · 1677e331#r1.1 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 원문의 「들어갈 자리」 두 줄 — 에픽 설계가 멋대로 되는 경우가 있다는 문제와, 로드맵에 도표 말고 무엇을 더 보여 줄지 정해야 한다는 물음 — 이 왜 · 열린 질문 어디에도 없다.
- D2.16 · r2 · drop · 1677e331#r1.2 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 리뷰 배경도 도표로 보여 달라는 원문의 요구가 리뷰 배경을 다루는 어느 줄에도 없다 (OQ17 · D24).
- D2.17 · r2 · drop · 1677e331#r1.3 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 칸반이 단위별로 잘 구분돼야 한다는 요구와 사용자가 든 단위 후보 다섯(서버 · 레포 · 로드맵 · 에픽 · 태스크)이 카드와 칸을 정하는 열린 질문에 사용자의 요구로 실려 있지 않다 — 서버와 레포는 단위 목록에서 빠졌다 (OQ13).
- D2.18 · r2 · drop · 68fbc887#r1.1 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 한눈에 절이 열 줄을 「확정된 것」 이라는 제목 아래 싣는데, 그 줄들의 바탕인 항목은 전부 잠정(provisional)이고 문서 머리에도 확정이 0건이라 적혀 있다.
- D2.19 · r2 · drop · 9b7056b0#r1.1 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 사용자는 네 칸 꼴을 예로 내놓으며 이 구조면 잘못 고를 문제가 없겠느냐고 물었는데, 문서는 그 물음을 「구조적으로 잘못 고르지 않게 하려는 것이다」 라는 목적 진술로 바꿔 적었고 물음에 대한 답은 어디에도 없다 (OQ17).
- D2.20 · r2 · drop · ea3cd3f2#r1.1 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 방향 검토의 해결 줄이 herdr mod 를 짓는 것을 전제한 걸음(mod 정본을 플러그인 안에 두고 깔고 갱신한다)을 조건 없이 「더한다」 로 적는다 — 사용자는 화면 자리를 herdr 패널로 못박지 말고 열어 두라고 했고 어디 위에 지을지도 열려 있다 (OQ6).
- D2.21 · r2 · drop · 997c959a#r2.1 · "글은 고쳤다 — 범위로 받은 큰 제목 바로 아래가 아니라 그 아래 작은 제목 절에 고칠 글이 있어 엔진이 적용을 보지 못한다. 그 작은 절의 변경은 사용자가 2라운드 질문에서 「현재 변경 유지」 로 받아들였거나 2라운드 결정에 함께 바뀐 곳으로 묶었다." — 기각 목록의 한 줄이 품질 게이트 담당자까지 세션으로 옮기기로 정해진 것처럼 적는데, 사용자가 고른 것은 리뷰어뿐이고 같은 문서의 다른 자리는 품질 게이트 담당자를 설계에서 확인할 일로 남겼다 (S10)
- D3.22 · r3 · adopt · abf668a4#r3.1 · "고친다 — herdr 패널도 열어 둔다 (권장)" — 「화면은 herdr 쪽으로 간다」 는 줄과 「화면 자리를 herdr 패널로 못박지 않는다 · herdr 앱은 화면 자리와 함께 정한다」 는 줄이 둘 다 정한 것으로 실려 있다 — herdr 패널은 늘 들어가고 Claude Code mod 가 덧붙는 후보인지, herdr 패널 자체도 열려 있는지 두 읽기가 갈린다 (C2 · D11 · D16 · OQ7).
- docreview 계수 — spec-distill-59ec298a/2026-12-06-artifact-dashboard-brief-cont-c08593b59d95433f r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-artifact-dashboard-brief-cont-c08593b59d95433f r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-artifact-dashboard-brief-cont-c08593b59d95433f r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=2
