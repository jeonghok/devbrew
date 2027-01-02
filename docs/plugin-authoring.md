# 플러그인 저술 가이드

devbrew의 새 플러그인 스캐폴딩 워크스루.

**Starter 디렉토리 트리** — `.claude-plugin/`과 `README.md`는 필수. 나머지 서브디렉토리는 모두 optional이며, 플러그인이 해당 surface를 shipping할 때만 추가:

```
plugins/<your-plugin>/
├── .claude-plugin/
│   └── plugin.json           # 필수 키는 name 하나 — version · description · author 를 빼면 claude plugin validate 가 경고. version 을 적으면 0.1.0 에서 시작
├── README.md                 # 필수 — "Principles Instantiated" 섹션 포함. 지키는 규칙과 지키는 장치를 말로 적는다
├── dependencies.md           # 기대는 도구 · 다른 플러그인의 표(이름 · 없을 때)
├── switches.md             # 진입 skill 이 있으면 필수 — 끄기 변수 표(이름 · 끄는 것 · 상태 · 대신할 길). 진입 사전 검사가 읽고 README 「끄는 길」 이 같다. 끄기 변수가 없으면 머리줄 둘만. 끄기 변수는 보안 컨트롤이다 — 이름마다 읽는 코드가 있어야 한다. 끄기 변수도 스크립트도 없는 플러그인은 이 파일과 진입 사전 검사를 두지 않고, 그 진입 skill 을 shared/entry/check_invocation_surface.py 의 NO_PREFLIGHT 에 이름으로 적는다
├── CHANGELOG.md              # version ≥ v1.0.0이면 필수. 그보다 낮은 판도 판을 올려 머지할 때는 새 절이 있어야 한다(새 절이 없으면 머지 명령이 멈춘다)
├── skills/<name>/            # 진입 skill 은 두 단어 이상의 짧은 kebab(spec-review. 한 단어 이름은 shared/entry/check_invocation_surface.py 의 ONE_WORD 에 이름으로 적은 것만), 내부 skill(user-invocable: false)은 동명사(reviewing-brief)
│   └── SKILL.md              # frontmatter metadata 아래 cost_class 선언 · trigger. 진입 skill 의 꼴(allowed-tools 한 줄 · ! 사전 검사 줄 · ## 진입 단계)은 있는 진입 skill(plugins/spec-distill/skills/spec-review/SKILL.md)을 본보기로
├── agents/                   # optional — 각각 tools: allowlist 선언 (fail-closed)
├── references/               # optional — skill · agent 가 필요할 때 읽는 긴 절차 · 계약
├── hooks/                    # optional — 끄는 길은 Claude Code 의 플러그인 끄기다(통째 끄기용 환경변수를 두지 않는다)
├── scripts/                  # optional — 진입 skill 이 있으면 진입 사전 검사 스크립트(entry_preflight.py, shared/entry/ 정본의 심볼릭 링크)가 여기 있다. 그 밖에 hook · skill 이 부르는 shell/python 헬퍼
├── templates/                # optional — 플러그인이 설치하는 정적 파일
└── tests/                    # optional — 테스트는 여기 하나로. hooks/tests·scripts/tests 신설 금지
```

- **agent frontmatter 에 `model` 키를 두지 않는다.** 리터럴 티어(`opus`/`sonnet`/`haiku`)는 세션의 모델 선택을 덮어쓰고, `inherit` 는 사용자의 subagent 기본 티어 설정(`CLAUDE_CODE_SUBAGENT_MODEL`)을 덮어쓴다 — CLI 2.1.261 실측(2026-09-06, `docs/superpowers/specs/2026-09-06-agent-model-unpin-design.md` §A). 키가 없으면 하니스는 (dispatch 인자가 없을 때) 「사용자 설정 → 세션 모델」 순으로 위임한다. 어느 값이든 하니스가 사용자 대신 등급을 정하는 것이다. reference: `plugins/spec-distill/agents/*.md`.
  - **dispatch 시점의 모델은 오케스트레이터가 등급으로 고른다.** frontmatter 에 키가 없는 대신, 띄우는 자리가 등급 모듈(Claude Code 설정 폴더 — `CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 홈의 `.claude` — 의 `devbrew.md` 나 레포 `.devbrew.md` 의 `model_strong` 같은 키, 같은 키면 레포 쪽이 덮는다)이 낸 모델 · 추론 강도를 Agent 호출에 싣는다. `CLAUDE_CODE_SUBAGENT_MODEL` 로 리뷰어 모델을 정하지 않는다. 일의 모양이 다르면 모델이 등급(최상 · 센 · 표준 · 가벼운)을 옮길 수 있다. 등급의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춘다 — 리더는 사용자가 직접 연 맨 위 세션이고, 띄우는 자리는 그 모델을 `--leader` 로 등급 모듈에 넘기며, 보내는 글은 `리더 모델:` 줄로 그 값을 내려보낸다. 지금 모듈이 낮추는 것은 리더가 Opus 이고 등급이 Fable 일 때뿐이다. 예외는 사용자가 쓰라고 말한 일뿐이고 설정 파일에 적은 값은 예외가 아니다. 리더 모델을 모르면 표대로 띄우고 비교하지 못했다고 알린다. 설정을 읽지 못했을 때 리더가 Opus 면 모델 칸을 비우지 않고 Opus 와 기본 추론 강도로 띄우고 그렇다고 알린다.
  - **판정에 들어가는 agent 도 모델이 diff 크기 · 위험에 맞춰 등급을 고르되 센 등급 아래로는 고르지 않는다.** 출력이 게이트 판정(verdict·findings)에 들어가는 agent 는 기본이 센이고 바닥도 센이다. 기본(센)에서 옮겼으면 고른 등급과 이유를 판정 줄이나 리뷰어 모델 알림 줄(qg 의 `리뷰어 모델: …` 줄)에 보이거나, dispatch 자리에서는 옮긴 등급과 이유를 보인다. 이유: 결과를 만든 쪽(writer)인 오케스트레이터가 자기 리뷰어를 약하게 고르지 못하게 하는 것이 옛 규칙의 목적이었고, 바닥이 그 목적을 지키면서 등급은 모델이 고르게 한다. 사용자 설정 파일을 agent 가 고쳐 바닥을 낮출 수 있다는 위험은 받아들인다 — 실제 모델은 알림 줄과 대시보드로 보인다. 재량이 센 아래까지 내려가는 쪽은 프로브·생성기처럼 사람이 읽는 출력만 내는 agent 에 한한다. **바닥이 걸리는 쪽의 예**로 `spec-distill:doc-recritic`(문서 리뷰 엔진의 재비판, 공유 정본의 copy-of 사본)이 있다: 출력이 문서 리뷰의 판정에 들어가므로 dispatch 자리(spec-review · reviewing-brief)가 센 등급 값을 싣고 센 바닥 문장을 둔다. frontmatter 에는 `model` 키가 없다. 정본
frontmatter 의 키 부재는 `shared/tests/test_docreview_agents.sh` 가, spec-distill 의
사본이 그 정본과 바이트 동일함은 `shared/tests/test_copy_of_contract.sh` 가 잰다.

**Reference 구현** — 본인 플러그인의 형태와 맞는 것을 읽으세요:

- [`plugins/quality-gates/`](../plugins/quality-gates/) — **writer + reviewer 파이프라인**. 보안·판정 두 각도는 `tools:` allowlist 격리(qg 자체 agent 는 모두 쓰기 권한 없음), 다른 전제 각도(codex)는 버릴 복사본에만 쓰는 OS-level 샌드박스 + 별도 프로세스로 나눈다. 그래서 결과를 쓴 쪽이 자기 결과를 판정하지 못한다. `agents/`, `hooks/`, `references/`, `scripts/`, `skills/`를 shipping.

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
- [HANDBOOK](superpowers/roadmaps/HANDBOOK.md) 의 `[장치]` 원칙 줄을 장치에 적용하는 법: 스크립트 · 훅 · 검사가 모델에게 넘기는 출력과 오류에는 확인한 사실만 담는다. 확인하지 못한 것은 확인하지 못했다고, 이유와 함께 넘긴다. 근거가 모자라면 장치가 결론을 내지 말고 판단을 모델에게 남긴다 — 모델이 대응할 수 있는 일을 장치가 그르치거나 막지 않는다. 장치가 아는 것보다 큰 결론(「끝났다」 · 「안전하다」 · 「아직 쓰고 있다」)을 쓰지 않고, 아는 것(「pid 가 살아 있다」)을 쓴다. 실례: 잠금 사유의 시작 시각(하니스는 UTC 로 적는다)을 지역 시각의 `ps` 출력과 견준 판정이, 살아 있는 세션을 「잠근 세션이 끝났다」로 읽었다(`docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md` §2 「잠금」). 검사가 실패해 결론을 낼 수 없을 때도, 막아야 하는 경우(지우기 같은 되돌릴 수 없는 일)가 아니면 실행을 멈추기보다 「확인하지 못함」과 그 이유를 보고해 모델이 다음 걸음을 고르게 한다.
- 플러그인 파일을 subagent 에 넘길 때는 경로가 아니라 내용으로 싣는다 — 설치본 캐시는 작업 폴더 밖이라 subagent 가 못 읽을 수 있다.
- 모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다. 확인하지 않은 조건(필요 판 같은 것)을 검사나 안내로 만들지 않는다. 틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다. 이 원칙은 확인하지 않은 조건에 새 장치를 더하지 말라는 것이다. 있는 검사에서 재현된 구멍과 잘못된 거절은 고친다.

## skill 의 크기와 압축

skill 이 도는 도중에 대화가 압축되면 본문이 잘려서 다시 붙거나 아예 붙지 않을 수 있다. skill 의 크기와 구조는 자동 압축이 일어나도 남은 절차를 잃지 않게 정한다.

- **크기.** SKILL.md 본문, 단계 파일, 참고 파일을 저마다 20,000자 안에 둔다. 압축 뒤 다시 붙는 글이 이 길이에서 잘리는 경우가 있다. 본문의 한도는 파일이 아니라 모델에게 실제로 실리는 글, 곧 플러그인 경로가 채워지고 호출 인자가 붙은 글에 걸린다. 늘어나는 양은 설치 경로와 인자에 따라 다르다. skill 셋을 쟀을 때 682~2,260자였는데, 이 값을 고정된 여유로 쓰지 않는다. 20,000자를 넘어도 막는 검사는 없다.
- **먼저 줄이기.** 나누기 전에 줄인다. 셸 코드는 스크립트로 옮기고, 같은 말의 되풀이와 실행에 쓰이지 않는 유지보수용 글은 뺀다. 본문에는 흐름을 둔다. 단계의 순서, 단계마다 끝나는 조건, 부를 것이다. 그러고도 남는 글 가운데 한 단계나 갈래만 쓰는 것을 파일로 옮긴다. 기능과 판정은 바꾸지 않고, 줄이기 전과 뒤를 실제로 돌려 견준다.
- **나누는 경계.** 업무 단위로 나눈다. 한 단위가 20,000자를 넘으면 그 안의 더 작은 일로 다시 나눈다.
- **글의 자리.** 모든 실행이 쓰는 글은 본문에, 한 단계나 갈래만 쓰는 글은 파일에 둔다. 본문에는 언제 그 파일을 읽는지 적는다. 따로 불릴 일만 별도 skill 로 뗀다.
- **차례.** 300줄이 넘는 참고 파일은 맨 앞에 차례를 둔다.
- **압축 뒤 할 일.** 본문 맨 앞에, 압축됐으면 지금 단계의 파일을 다시 읽으라고 적는다. 재개한 세션에서 압축되면 본문이 다시 붙지 않을 수 있어, 이 글도 모델에게 닿지 않을 수 있다. 그때는 압축 알림 훅이 알린 진행 파일을 보고 잇는다.

### 진행 파일의 조건

spec-distill 과 quality-gates 의 압축 알림 훅(`hooks/session-progress-notice.py`)은 압축 직후 이 세션의 끝나지 않은 진행 파일을 종류와 절대경로로 모델에게 알린다. 하위 agent 의 대화가 압축될 때는 아무것도 내지 않는다. 알리려면 진행 파일이 **어느 세션의 것인가**와 **끝났는가**를 스스로 말해야 한다.

| 플러그인 | 종류 | 찾는 자리 | 이 세션의 것 | 끝나지 않음 | 알리는 경로 |
|---|---|---|---|---|---|
| spec-distill | 컨텍스트 쌓기 | 훅 입력 `cwd` 가 속한 작업 트리의 의도 폴더(새 · 옛) | 머리의 `session_id` 가 같다 | 짝 brief 파일이 없다 | 상태 파일 |
| spec-distill | 문서 리뷰 | 상태 루트의 `.docreview/*/` | `reviewing-by` 에 적힌 번호가 같다 | 그 표지가 남아 있다 | 원장 `docreview-state.md` |
| spec-distill | 로드맵 지휘 | 상태 루트의 `conductor/*/` | `conducting-by` 에 적힌 번호가 같다 | 그 표지가 남아 있다 | 기계 상태 파일 `machine.md` |
| quality-gates | qg | `cwd` 가 속한 작업 트리의 `.claude/quality-gates/<세션>/` | 폴더 이름과 `result.md` 머리의 `session_id` 가 같다 | `result.md` 에 `## 판정` 줄이 없다. 문서 비평 폴더 `artifact-critique/` 가 있으면 qg 만 쓰는 파일(`review-tree.txt` · `intent.md` · `run-tmp.txt` · `review-i<번호>.…`)도 하나는 있어야 한다. 비평도 `result.md` 뼈대를 만들기 때문이다 | `result.md` |
| quality-gates | 문서 비평 | 위와 같은 세션 폴더의 `artifact-critique/` | 위와 같다 | `artifact-critique/finished` 파일이 없다. `result.md` 의 판정과 상관없다 | 폴더 `artifact-critique/` |

상태 루트는 본 체크아웃의 `.claude/spec-distill/` 이다. 따로 낸 작업 트리에서 돌아도 같다. git 밖이면 두 훅 모두 `cwd` 를 루트로 보고 찾는다.

- **세션 번호는 출처를 보증하지 않는다.** 후보를 가르는 값일 뿐이다. 컨텍스트 쌓기의 상태 파일은 레포에 커밋되어 그 안의 번호가 공개될 수 있고, 번호를 베낀 파일은 훅이 가려내지 못한다. 이 세션에서 돈 레포의 코드가 만든 파일도 마찬가지다.
- **종류와 경로의 글자도 본다.** 컨텍스트 쌓기는 머리의 `type` 이 맞아야 하고, 나머지는 표의 자리와 파일 이름으로 가른다. 레포 안 경로는 글자 · 숫자 · 공백과 `.` `_` `-` `/` 만 받고, 레포 루트 경로에는 `'` 와 제어 글자가 없어야 한다. 벗어난 파일은 알리지 않으므로 경로가 알림의 다른 줄처럼 읽히지 않는다.
- **링크이거나 작업 트리 · 상태 루트 밖으로 풀리는 파일은 읽지 않는다.** 그 사실을 알리지도 않는다.
- **세션 번호를 읽을 수 없는 진행 파일은 알리지 않는다.** 이 세션의 것이라고 확인되지 않았기 때문이다.

찾는 자리를 통째로 확인하지 못하면(폴더 권한, 레포 설정 오류, 레포 안인데 git 이 답하지 않음) 훅은 그 종류를 이유와 함께 확인하지 못했다고 적는다.

진행 파일의 꼴이나 표지를 두는 때를 바꾸면 그 플러그인의 `scripts/session_progress.py` 도 함께 고친다.

### 확인

고치기 전 판과 고친 판을 같은 방법 · 같은 값으로 실제로 압축해 견준다. 도구는 `tools/compaction-check/compaction_check.py` 다. 판마다 새 시험 폴더에서 따로 한 번씩 돌리고, 실행마다 따로 주는 `--workdir` · `--out` · `--session-id` 말고는 견줄 플러그인의 `--plugin-dir` 만 바꾼다. 한 실행에 두 판을 함께 주지 않는다. 고치기 전 판은 그 커밋의 체크아웃에 있는 `plugins/<이름>` 을 준다. 플러그인 폴더는 `shared/` 로 링크하므로 폴더만 복사하면 링크가 깨진다. 모델을 실제로 부르므로 자동 스위트에 넣지 않고 사람이나 담당자가 부른다.

```
python3 tools/compaction-check/compaction_check.py \
  --plugin-dir <폴더> [--plugin-dir <폴더> …]   # 하나 이상. 견줄 판 하나와, 함께 필요한 다른 플러그인
  --skill "/<이름> [인자]" [--skill …]            # / 로 시작한다. 차례로 보낸다
  --then "<이어서 보낼 글>" [--then …]            # skill 뒤에 차례로 보낸다
  --case same|resume|subagent                   # 같은 프로세스 · 재개한 프로세스 · 하위 agent. subagent 는 auto 와만
  --compact manual|auto
  [--compact-after <n>]        # 몇 번째 글 뒤에 압축할지(보내는 글 전체에서 1부터). resume 은 여기서 프로세스를 가른다.
                               # 기본은 --skill 수. same · subagent 의 auto 에서는 쓰이지 않는다
  [--window 100000 --pct 45]   # auto 일 때의 압축 창과 비율. 적힌 값이 기본값이다
  --model <모델>
  [--tools Read]               # 쉼표로. claude 가 쓸 수 있는 도구를 이것으로 줄이고, 이것은 묻지 않고 실행한다
  --workdir <시험 폴더>         # 부른 쪽이 만든 임시 폴더나 사본. 여기서 claude 를 띄운다
  [--session-id <uuid>]        # 없으면 만든다. 진행 파일을 미리 심을 때 준다
  [--turn-timeout 600]         # 글 하나의 답을 기다리는 초
  [--out <결과 json 경로>]      # 없으면 표준 출력
```

권한 확인을 끄는 옵션은 쓰지 않는다. 사용자 설정의 플러그인과 훅은 싣지 않는다. `--workdir` 의 프로젝트 설정과 그 위 폴더의 `CLAUDE.md` 는 실린다.

대화 기록은 Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `projects/*/<세션>.jsonl` 이고, 하위 agent 의 것은 그 옆 `<세션>/subagents/` 에 있다. `--case subagent` 는 `--tools` 에 `Agent` 가 있어야 한다.

`--tools` 에 `Skill` 이 있는지에 따라 압축 뒤 모델이 받는 글이 다르다. `Skill` 을 쓸 수 있는 세션에서는 본문이 잘려 다시 붙으면 Claude Code 가 `Skill` 도구를 불러 본문을 되찾으라는 글을 하나 더 붙인다. 기본값인 `--tools Read` 로 돌린 실행에는 그 글이 없었다(2.1.357). 실제 세션처럼 재려면 `--tools` 에 `Skill` 을 넣는다.

**압축을 일으키는 두 방법.** 다시 붙는 한도가 방법에 따라 달라, 방법이 다른 실행끼리는 견주지 않는다.

| `--compact` | 하는 일 | 쓰는 때 | 70,000자 시험용 skill 이 같은 프로세스에서 다시 붙은 길이 |
|---|---|---|---|
| `manual` | 글과 글 사이에 `/compact` 를 보낸다 | 단계 사이의 압축 | 60,000자 |
| `auto` | 압축 창을 낮춰(`CLAUDE_CODE_AUTO_COMPACT_WINDOW` · `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`) 저절로 일어나게 한다 | 단계 한가운데의 압축, 하위 agent 의 압축 | 20,000자 |

창 100000 · 45% 에서 skill 이 한 턴에 큰 파일 여럿을 읽으면 Claude Code 가 「Autocompact is thrashing」 이라며 그 턴을 멈출 수 있다. 파일을 차례로 읽으라는 글을 보낸 시험용 실행에서 두 번 봤다. 그래도 종료 코드는 0 이고 그 메시지가 `last_text` 에 나오므로, 고친 판이 잇지 못한 것으로 읽지 말고 `--window` 를 올리거나 파일을 줄여 다시 돌리되, 두 판 모두 같은 값과 같은 파일로 돌린다.

**종료 코드.**

| 코드 | 뜻 |
|---|---|
| 0 | 노린 대화에 압축이 있다. `same` · `resume` 은 본체, `subagent` 는 하위 agent 의 대화다. 답이 모두 성공했다는 뜻은 아니다. 오류로 끝난 답은 도구가 표준 오류에 적는다 |
| 1 | 노린 대화에 압축이 없다 |
| 2 | 사용법이 틀렸다 |
| 3 | claude 를 띄우지 못했다, 답을 다 내기 전에 끝났다, `--turn-timeout` 을 넘겼다, 대화 기록을 찾지 못했다, 또는 도구가 오류로 멈췄다 |

**이 도구가 막지 않는 것.**

- MCP 연결의 도구 이름이 자동 압축의 때를 바꿀 수 있다.
- 명령 실행 도구를 허락하면 떨어져 나간 자식 프로세스가 남을 수 있다.
- 옛 대화형 판(2.1.335)의 수동 압축이 `mid_turn` 으로 나올 수 있다.

**결과의 칸.** 압축마다 한 묶음(`compactions[]`)이고, 묶음은 그 압축부터 다음 압축 전까지다. 잘 이어 갔는지는 도구가 판정하지 않는다.

| 칸 | 담는 것 |
|---|---|
| `transcript` · `order` · `trigger` | 본체(`main`)인지 하위 agent(`agent:…`)인지, 그 대화의 몇 번째 압축인지, `manual` 인지 `auto` 인지 |
| `mid_turn` · `before` | 글 하나를 처리하던 중이었는지, 그 글을 받은 뒤 압축 직전까지 부른 도구와 읽은 파일 |
| `reattached` · `dropped_skills` | 다시 붙은 skill 의 이름과 글자 수, `--skill` 로 압축 전에 불렀는데 다시 붙지 않은 skill |
| `hook_text` | `SessionStart` 훅이 모델에게 낸 글 |
| `reads` · `tools` · `last_text` | 압축 뒤 읽은 파일, 부른 도구, 마지막 답 |

묶음 밖에는 `observed`(아래 세 경우의 요약), `final_text`(본체의 마지막 답), `case` · `compact` · `session_id`, `hook_events`(시험용 플러그인 `probe-plugin/` 을 함께 줬을 때 그 훅이 받은 입력의 `source` · `agent_id`)가 있다.

**노린 경우는 기록이 있을 때만 센다.**

| 경우 | 있어야 하는 기록 |
|---|---|
| 본문이 빠진 압축 | 압축 전에 부른 skill 이 다시 붙은 목록에 없다. `--skill` 로 불렀으면 `dropped_skills` 에 나온다. 모델이 `Skill` 도구로 부른 skill(`user-invocable: false` 인 것이 그렇다)은 `dropped_skills` 와 `observed.body_dropped` 에 잡히지 않으므로, `session_id` 의 대화 기록에서 압축 전의 `Skill` 호출을 찾아 그 이름이 `reattached` 에 없는지 본다. `--case resume` 으로 노린다. 늘 되지는 않는다. claude 2.1.358 에서 도중에 끊고 재개해 압축한 세 번은 모두 본문의 앞 20,000자가 다시 붙었다. 만들지 못했으면 확인하지 못했다고 적는다 |
| 하위 agent 의 압축 | `observed.subagent_compacted` 가 참이다 |
| 단계 한가운데의 압축 | `mid_turn` 이 참이고, 돌린 쪽이 `before` 를 보고 단계 도중이었음을 확인했다. 도구는 skill 의 단계를 모르므로 `mid_turn` 만으로는 세지 않는다 |

**skill 에 따라 다른 것.**

- 질문이 필수인 skill: 도구는 질문 창(`AskUserQuestion`)에 답하지 않는다. 사람이 대화형 세션에서 답하며 돌려도 된다. 이때도 전후를 같은 방법 · 같은 값 · 같은 답으로 돌리고, 위 「결과의 칸」 과 같은 항목을 그 세션의 대화 기록에서 뽑아 적는다.
- skill 저마다의 준비(함께 필요한 플러그인 · 시험 레포 · 보낼 글)는 그 skill 을 고치는 에픽이 정한다.

---

`version` 을 적는 새 플러그인은 `0.1.0` 에서 시작한다.
