# 플러그인 저술 가이드

devbrew의 새 플러그인 스캐폴딩 워크스루.

**Starter 디렉토리 트리** — `.claude-plugin/`과 `README.md`는 필수. 나머지 서브디렉토리는 모두 optional이며, 플러그인이 해당 surface를 shipping할 때만 추가:

```
plugins/<your-plugin>/
├── .claude-plugin/
│   └── plugin.json           # 필수 키는 name 하나 — version · description · author 를 빼면 claude plugin validate 가 경고. version 을 적으면 0.1.0 에서 시작
├── README.md                 # 필수 — "Principles Instantiated" 섹션 포함
├── dependencies.md           # 기대는 도구 · 다른 플러그인의 표(이름 · 없을 때)
├── switches.md             # 진입 skill 이 있으면 필수 — 끄기 변수 표(이름 · 끄는 것 · 상태 · 대신할 길). 진입 사전 검사가 읽고 README 「끄는 길」 이 같다. 끄기 변수가 없으면 머리줄 둘만. 끄기 변수는 보안 컨트롤이다 — 이름마다 읽는 코드가 있어야 한다
├── CHANGELOG.md              # version ≥ v1.0.0이면 필수
├── skills/<name>/            # 진입 skill 은 짧은 kebab(spec-review), 내부 skill(user-invocable: false)은 동명사(reviewing-brief)
│   └── SKILL.md              # frontmatter metadata 아래 cost_class 선언 · trigger. 진입 skill 의 꼴(allowed-tools 한 줄 · ! 사전 검사 줄 · ## 진입 단계)은 있는 진입 skill(plugins/spec-distill/skills/spec-review/SKILL.md)을 본보기로
├── agents/                   # optional — 각각 tools: allowlist 선언 (fail-closed)
├── references/               # optional — skill · agent 가 필요할 때 읽는 긴 절차 · 계약
├── hooks/                    # optional — 끄는 길은 Claude Code 의 플러그인 끄기다(통째 끄기용 환경변수를 두지 않는다)
├── scripts/                  # optional — 진입 skill 이 있으면 진입 사전 검사 스크립트(entry_preflight.py, shared/entry/ 정본의 심볼릭 링크)가 여기 있다. 그 밖에 hook · skill 이 부르는 shell/python 헬퍼
├── templates/                # optional — 플러그인이 설치하는 정적 파일
└── tests/                    # optional — 테스트는 여기 하나로. hooks/tests·scripts/tests 신설 금지
```

- **agent frontmatter 에 `model` 키를 두지 않는다.** 리터럴 티어(`opus`/`sonnet`/`haiku`)는 세션의 모델 선택을 덮어쓰고, `inherit` 는 사용자의 subagent 기본 티어 설정(`CLAUDE_CODE_SUBAGENT_MODEL`)을 덮어쓴다 — CLI 2.1.261 실측(2026-09-06, `docs/superpowers/specs/2026-09-06-agent-model-unpin-design.md` §A). 키가 없으면 하니스는 (dispatch 인자가 없을 때) 「사용자 설정 → 세션 모델」 순으로 위임한다. 어느 값이든 하니스가 티어를 정하는 것이라 P8(Determinism Economy) 위반이다. reference: `plugins/spec-distill/agents/*.md`.
  - **dispatch 시점의 모델은 오케스트레이터가 등급으로 고른다.** frontmatter 에 키가 없는 대신, 띄우는 자리가 등급 모듈(Claude Code 설정 폴더 — `CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 홈의 `.claude` — 의 `devbrew.md` 나 레포 `.devbrew.md` 의 `model_strong` 같은 키, 같은 키면 레포 쪽이 덮는다)이 낸 모델 · 추론 강도를 Agent 호출에 싣는다. `CLAUDE_CODE_SUBAGENT_MODEL` 로 리뷰어 모델을 정하지 않는다. 일의 모양이 다르면 모델이 등급(최상 · 센 · 표준 · 가벼운)을 옮길 수 있다. 등급의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춘다 — 리더는 사용자가 직접 연 맨 위 세션이고, 띄우는 자리는 그 모델을 `--leader` 로 등급 모듈에 넘기며, 보내는 글은 `리더 모델:` 줄로 그 값을 내려보낸다. 예외는 사용자가 쓰라고 말한 일뿐이고 설정 파일에 적은 값은 예외가 아니다. 리더 모델을 모르면 표대로 띄우고 비교하지 못했다고 알린다. 설정을 읽지 못했을 때 리더가 Opus 면 모델 칸을 비우지 않고 Opus 와 기본 추론 강도로 띄우고 그렇다고 알린다.
  - **판정에 들어가는 agent 도 모델이 diff 크기 · 위험에 맞춰 등급을 고르되 센 등급 아래로는 고르지 않는다.** 출력이 게이트 판정(verdict·findings)에 들어가는 agent 는 기본이 센이고 바닥도 센이다. 기본(센)에서 옮겼으면 고른 등급과 이유를 판정 줄이나 리뷰어 모델 알림 줄(qg 의 `리뷰어 모델: …` 줄, dispatch 자리의 `[모델 등급] <agent>: <기본> → <고른 등급> — <이유>` 줄)에 보인다. 이유: 결과를 만든 쪽(writer)인 오케스트레이터가 자기 리뷰어를 약하게 고르지 못하게 하는 것이 옛 규칙의 목적이었고, 바닥이 그 목적을 지키면서 등급은 모델이 고르게 한다. 사용자 설정 파일을 agent 가 고쳐 바닥을 낮출 수 있다는 위험은 받아들인다 — 실제 모델은 알림 줄과 대시보드로 보인다. 재량이 센 아래까지 내려가는 쪽은 프로브·생성기처럼 사람이 읽는 출력만 내는 agent 에 한한다. **바닥이 걸리는 쪽의 예**로 `spec-distill:doc-recritic`(문서 리뷰 엔진의 재비판, 공유 정본의 copy-of 사본)이 있다: 출력이 문서 리뷰의 판정에 들어가므로 dispatch 자리(spec-review · reviewing-brief · intent-sync)가 센 등급 값을 싣고 센 바닥 문장을 둔다. frontmatter 에는 `model` 키가 없다. 정본
frontmatter 의 키 부재는 `shared/tests/test_docreview_agents.sh` 가, spec-distill 의
사본이 그 정본과 바이트 동일함은 `shared/tests/test_copy_of_contract.sh` 가 잰다.

**Reference 구현** — 본인 플러그인의 형태와 맞는 것을 읽으세요:

- [`plugins/quality-gates/`](../plugins/quality-gates/) — **writer + reviewer 파이프라인**. 보안·판정 두 각도는 `tools:` allowlist 격리(qg 자체 agent 는 모두 쓰기 권한 없음), 다른 전제 각도(codex)는 OS-level read-only 샌드박스 + 별도 프로세스로 Laws 1–2를 embody. `agents/`, `references/`, `scripts/`, `skills/`를 shipping.
- [`plugins/project-init/`](../plugins/project-init/) — **git-workflow enforcement**. Compounding hook과 branching-strategy 템플릿으로 Law 3를 embody. 사용자 전용 진입 skill 하나(`skills/project-init/`)와 `hooks/`, `templates/`를 shipping. `agents/` 없음 — skill 하나 + hooks-and-templates 도 유효한 형태.

> **새 agent 를 dispatch 하는 자리를 만들면 처분 앵커 한 줄이 함께 온다** —
> `**처분** — consumer=<같은 플러그인의 .py 경로|orchestrator|human> · fail-<open|closed> · disclosure=<리터럴>`.
> 그 subagent 가 낸 발견을 누가 어떻게 처분하는지, 그리고 버린 것이 어디에 드러나는지를
> 밝힌다. `consumer=` 가 경로면 그 경로는 추적되는 파일로 실재해야 하고 앵커가 사는 파일과
> 같은 플러그인이어야 한다. `disclosure=` 는 `consumer=` 가 `.py` 경로일 때만 생략한다 —
> 그 밖의 소비자에서 빠뜨리면 락의 축 A④ 가 RED 다.
> `shared/tests/test_dispatch_disposition.sh` 가 dispatch 와 앵커를 1:1 로 묶고, 그 락은
> `# guards: plugins/**` 를 선언하므로 `plugins/` 를 건드리는 변경의 차등 테스트
> 스코프에 들어온다. 회계 모듈은 `shared/adjudication/`.

**단계별 문법 레퍼런스** — `plugin-dev`(claude-plugins-official)가 Claude Code 컴포넌트 문법을 skill로 shipping한다. 기본은 해당 단계에 들어갈 때 그 단계의 skill 을 로드하는 것이다 — 다른 순서가 맞으면 이유를 적는다:

- **설계 (brainstorming)** — `plugin-dev:plugin-structure`. 컴포넌트 타입, `plugin.json` 스키마, 디렉토리 레이아웃. 이 단계의 기본 skill 이다.
- **구현** — shipping하는 surface별로 `plugin-dev:skill-development` / `agent-development` / `hook-development` / `mcp-integration`.

`plugin-dev`가 주는 것은 **문법**이다. devbrew **정책**(위 트리의 주석)은 이 문서가 유일한 소스이며 충돌 시 우선한다. `plugin-dev:create-plugin` 은 자체 Discovery/Design phase를 갖는 end-to-end 워크플로우 — devbrew에서는 설계를 brainstorming과 spec-distill이 담당하므로 skill을 지식으로만 쓴다.

**devbrew 를 고칠 때의 규칙:**

- 새 책임은 별도 모듈(스크립트 · skill · reference)로 두고, 기존 파일에는 진입 한 줄만 더한다.
- 테스트를 쓰거나 고치면 [`docs/testing.md`](testing.md#망가뜨려-보기) 의 「망가뜨려 보기」 를 따른다.
- skill · agent · reference 를 고치면 그 플러그인의 `tests/evals` 에서 고친 파일의 경로를 찾아본다. 나오면 [`docs/testing.md`](testing.md#글자-대조-말고-쓰는-확인) 의 「글자 대조 말고 쓰는 확인」 대로 그 케이스를 돌린다.
- 새 파일 · 문면을 쓰기 전에 그 경로를 코퍼스로 삼는 락(`# guards:` 글롭 · 부재 스캔)을 찾는다.
- 새 셸 테스트는 실행 비트를 붙여(`100755`) 커밋한다.
- CLAUDE.md 「원칙」 의 첫 줄(장치는 틀린 정보나 불필요한 오류를 넘기지 않는다)을 장치에 적용하는 법: 장치가 아는 것보다 큰 결론(「끝났다」 · 「안전하다」 · 「아직 쓰고 있다」)을 쓰지 않고, 아는 것(「pid 가 살아 있다」)을 쓴다. 실례: 잠금 사유의 시작 시각(하니스는 UTC 로 적는다)을 지역 시각의 `ps` 출력과 견준 판정이, 살아 있는 세션을 「잠근 세션이 끝났다」로 읽었다(`docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md` §2 「잠금」). 검사가 실패해 결론을 낼 수 없을 때도, 막아야 하는 경우(지우기 같은 되돌릴 수 없는 일)가 아니면 실행을 멈추기보다 「확인하지 못함」과 그 이유를 보고해 모델이 다음 걸음을 고르게 한다.
- 플러그인 파일을 subagent 에 넘길 때는 경로가 아니라 내용으로 싣는다 — 설치본 캐시는 작업 폴더 밖이라 subagent 가 못 읽을 수 있다.
- 모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다. 확인하지 않은 조건(필요 판 같은 것)을 검사나 안내로 만들지 않는다. 틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다.

`version` 을 적는 새 플러그인은 `0.1.0` 에서 시작한다.
