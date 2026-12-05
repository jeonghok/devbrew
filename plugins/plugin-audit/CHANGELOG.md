# Changelog

## [2.1.0] — 2026-12-05

### Changed
- 선택지 설명을 skill 글에 박아 두지 않는다. 질문을 띄울 때 모델이 그때 상황에 맞춰 쓴다. 선택지의 이름 · 수 · 순서 · 질문 문장은 그대로다.
- 추천 표시(「(권장)」)를 라벨에 박지 않는다. 추천은 질문 도구의 기본 안내에 맡긴다.

### Removed
- 사용자가 정한 재건이라 이 절은 기다리는 기간 없이 지운다.
- 공통 지침(`references/plain-language.md`, 공통 원본의 링크)의 「얻음: … · 내줌: …」 꼴 규칙과 추천한 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」 을 달라는 규칙을 지운다.

## [2.0.3] — 2026-12-05

### Changed
- 감사 검사(`check-shape-completeness.py`)가 요건의 출처로 `docs/plugin-authoring.md` 를 싣는다 — 전에는 `CLAUDE.md` 의 절 이름을 실었고, 그 절들은 CLAUDE.md 에서 지워졌다. 재는 요건과 판정은 전과 같다.

## [2.0.2] — 2026-12-01

### Changed
- 「사람에게 쓰는 글」 공통 지침을 SKILL.md 마다 복사해 두지 않는다. 진입 skill 의 사전 검사 줄이 `references/plain-language.md`(공통 원본의 링크)를 읽어 감시줄 앞에 싣는다 — 실리는 글은 전과 같다. 지침 파일을 읽지 못하면 그 자리에 알림 한 줄을 내고 skill 은 계속 돈다.

## [2.0.1] — 2026-11-29

### Changed
- 의존 측정(`check_deps.py measure`)이 PyYAML 판을 잰다 — 공유 파일 변경.

## [2.0.0] — 2026-11-26

### Added
- 감사 검사의 새 요건 `switches_have_readers` — 이름을 댄 끄기 변수마다 읽는 코드가 있는지 잰다. gap 이면 감사 리포트에 요건 이름과 빠진 이름 목록(`missing`)이 실린다.

### Changed
- 통째 끄기 변수가 켜져 있으면 진입 skill 이 계속할지 한 번 묻는다. 「계속한다」 를 고를 때만 간다. 물을 수 없거나 답이 없으면 멈춘다.

### Removed
- 끄기 변수 은퇴 — 더 듣지 않는다.
- `DEVBREW_PLUGIN_AUDIT_DISABLE` — 대신: Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`) — 새 세션부터 먹는다
- `DEVBREW_PLUGIN_AUDIT_DISABLE_WEB` — 대신: `DEVBREW_PLUGIN_AUDIT_DISABLE_CODEX` — codex 는 쓰되 웹만 막는 길은 없어진다. 감사의 웹 끄기 변수를 켜 둔 사용자는 감사의 codex 웹 검색이 다시 켜진다
- 진입 사전 검사(`scripts/entry_preflight.py`)의 통째 끄기 판정 — `disabled` 감시줄과 `switch_name` 갈래. 끄기 변수가 켜져 있어도 사전 검사는 `ok` 감시줄을 낸다.
- 진입 skill 의 통째 끄기 판독 표 행.
- 옛 작업 사본 자리(`.claude/plugin-audit/worktrees`)의 치우기 · 옛 경로 받기 · 알림과 감사 복사 제외. 옛 자리에 남은 사본은 이 판부터 만들기도 지우기 명령도 다루지 않는다 — 손으로 지운다.

## [1.10.3] — 2026-11-25

### Fixed
- `audit-sandbox.sh` 가 앞 사본을 지우기 전에 등록된 worktree 목록(`git worktree list`)을 읽지 못하면 「등록 안 됨」 으로 보고 지우던 것을, 지우지 않고 `등록된 worktree 목록을 읽지 못했다` 사유와 함께 rc 2 로 멈춘다.

## [1.10.2] — 2026-11-23

### Fixed
- codex 감사 결과 추출기(`scripts/codex_audit_to_json.py`)가 깨진 바이트가 섞인 입력에서 UTF-8 로캘이면 `UnicodeDecodeError` 로 죽던 것 — 입력을 바이트로 읽어 깨진 바이트를 대체 글자로 바꾸고 `reason: malformed_json` 으로 강등을 알린다.

## [1.10.1] — 2026-11-22

### Removed
- `scripts/check_deps.py` 의 `superpowers` 하위 명령(정본 `shared/deps/check_deps.py` — spec-distill 의 superpowers 판 알림이 쓰던 것). 이 플러그인은 그 하위 명령을 부르지 않았다.

## [1.10.0] — 2026-11-18

### Added
- 끄기 변수 표(`switches.md`)와 진입 skill 첫머리의 `[devbrew-switch]` 줄 · README 「끄는 길」.

### Changed
- 자체 테스트 사본을 `.claude/worktrees/audit-rt-…` 에 만든다. 레포 밖이면 만들지 않는다.
- 훅 kill switch 를 감사 요건에서 뺐다.
- 0열 주석을 읽는 파서를 고쳤다.

### Deprecated
- 아래 끄기 변수는 곧 은퇴한다 — 지금은 그대로 끈다.
- `DEVBREW_PLUGIN_AUDIT_DISABLE` — 대신: Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`) — 새 세션부터 먹는다
- `DEVBREW_PLUGIN_AUDIT_DISABLE_WEB` — 대신: `DEVBREW_PLUGIN_AUDIT_DISABLE_CODEX` — codex 는 쓰되 웹만 막는 길은 없어진다

## [1.9.0] — 2026-11-17

### Changed
- 축 고르기 · 축 없음 질문의 선택지 설명이 「얻음: … · 내줌: …」 한 줄이다. 선택지 설명에 규모를 싣는 규칙과 규모 공시 줄은 그대로다.
- 공통 규칙 블록(`shared/style/plain-language.md` 의 같은 바이트 사본) — 추천에는 내주는 것을 함께 적고, 질문 없이 한쪽을 권하는 글에는 대가 한 구절을 붙인다.
- 이 검사가 못 보는 것 셋: 설명의 내용이 형식만 채운 것인지 · 모델이 그 자리에서 짜는 질문이 규칙을 따랐는지 · 줄인 글이 원문과 뜻이 같은지. 레포 테스트는 글자의 있고 없음만 본다 — 세션 기록 재측정(`tools/plain-language/measure_questions.py`)과 화면 확인이 본다.

## [1.8.0] — 2026-11-16

### Changed
- 감사 검사가 skill 의 `cost_class` 를 frontmatter `metadata` 아래에서 읽는다 — 맨 위에만 있으면 「선언 없음」 이다. plugin.json 은 `name` 하나만 필수로 보고, `version` 이 있는데 문자열이 아니면 지금처럼 gap 이다. plugin-audit skill 의 `cost_class` 를 `metadata` 아래로 옮겼다. (옛 판의 plugin-audit 으로 새 레포를 감사하면 skill 들을 「선언 없음」 으로 센다 — 갱신하면 사라진다.)

## [1.7.0] — 2026-10-29

### Changed
- 질문 자리의 추천 표시가 한 규칙을 따른다 — 추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다(여럿이면 모두, 이유는 질문 위 글에). 추천이 없으면 아무 표시도 쓰지 않는다.
- 축 고르기 질문 자리가 이 규칙을 이어받는다 — 축 고르기는 「여섯 축 전부 (권장)」을 첫 자리에 두고, 「축 1~3 / 4~6 중 쓸 것」은 추천 없이 사용자가 고른다.

## [1.6.0] — 2026-10-24

minor 인 이유 — 옛 consent.json(`approved: true`)을 검증기가 그대로 받고, 지운 지출 동의 질문은 같은 판 SKILL 안의 단계였다(커밋의 `!` 는 동작 제거를 알리는 표시다).

### Removed
- 지출 동의 질문(「승인」 · 「중단」). 사용자가 정한 재건이라 deprecation 창 없이 제거한다.

### Changed
- 첫 축 질문에 「중단」 선택지가 있고, 선택지 설명에 규모를 싣는다. 규모는 공시 한 줄로도 알린다.
- `consent.json` 은 `{at, fanout, axes}` 를 적는다. 검증기는 `approved` 키가 없는 것을 받고, 있으면 true 만 받는다.
- Workflow 를 쓰는 근거는 사용자의 호출이다.

## [1.5.1] — 2026-10-24

### Changed
- 사람에게 쓰는 글 — 끝에 할 일은 기본 하나, 여럿이거나 병렬이면 밝힌다(커밋 · PR 본문은 순서 밖).
- README 와 `/plugin-audit:plugin-audit` 에 쌓기(compounding) 문장을 더했고, 종료 보고가 다음 할 일을 기본 하나로 끝낸다.
- 사람에게 내는 글을 쉬운 말로 다듬었다.

## [1.5.0] — 2026-10-22

### Added
- 의존 목록 `dependencies.md`(python · claude-code)와 `scripts/check_deps.py`. `/plugin-audit:plugin-audit` 진입이 처음에 `check_deps.py entry --need python` 으로 Python 판을 확인하고, 없거나 낮으면 멈춘다. README Prerequisites 가 그 파일을 가리킨다.

## [1.4.0] — 2026-10-20

### Security

- codex 감사 러너(`run_audit_codex_reviewer.sh`)가 `project_doc_max_bytes=0` 을 실어, 감사하는 플러그인 트리의 `AGENTS.md` 를 지시로 읽지 않는다.

## [1.3.0] — 2026-10-20

### Fixed
- 훅 kill switch 판정이 그 플러그인 이름의 스위치(`DEVBREW_<OWN>_DISABLE` · `DEVBREW_SKIP_HOOKS` · `kill_switch_active("<own>"`)만 인정한다. 다른 플러그인의 스위치나 하위 스위치(`..._DISABLE_WEB` 따위)만 있으면 gap 으로 나온다.

## [1.2.0] — 2026-10-19

### Removed

- 6축 고정과 심층검증 8건 상한. 상한은 비용만 지키던 장치였다.

### Added

- Workflow 인자 `axes`. 동의 게이트에서 축을 고르고 규모를 본다.
- 반박 판정 `uncertain`, 리포트 절 「목록에서 뺀 지적」(기각 · 불확실 · 흡수)과 「수집에서 뺀 것」, `check-staleness.py` 출력 `excluded`.
- `assigned.json` 의 선택 필드 `axis_of`(보조), Workflow 반환 `axes_run` · `assigned_axis`, 메타 `axes_run` · `assigned_axis_source`.

### Changed

- 감사자는 근거 약한 지적을 버리지 않고 열린 질문으로 낸다. 반박자는 불확실을 기각과 나눠 낸다(persona). 두 persona 편집은 따로 보안 리뷰를 거쳤다.
- 리포트 머리에 「⚠ **고른 축 n/6** — 고르지 않은 축은 감사하지 않았다: …」 배너가 선다. 축 완료 배너와 빈 감사 판정은 고른 축 기준으로 센다. 동의 게이트는 보안 축을 뺄 때 첫 줄에 경고한다.
- 심층검증에서 「모르겠다」(불확실)를 낸 렌즈는 통과가 아니라 반박 한 표로 센다. 반박한 렌즈가 하나라도 있으면(불확실 포함) 지적은 살아남아도 「심층검증 통과」 표시를 달지 않는다. 같은 단서 id 가 두 축에 있는 seed 는 아무것도 보내기 전에 쉬운 오류로 멈춘다.
- 심층검증 수를 시작 직전 실행 기록에 찍는다.
- 플러그인 설명이 축을 고를 수 있다고 말한다(기본 6축).
- 감사 기록에 적힌 축(`meta.axes`)이 사용자가 동의한 축(`meta.consent.axes`)과 다르면 검증(validate)이 멈춘다.
- codex 확인(validate B7)은 고르지 않은 축의 id 만 면제하고, 축이 판정한 id 에는 언제나 codex 판정을 요구한다.
- 각 축은 자기 seed id 만 판정한다. 다른 축 id 에 낸 판정은 빼고 공시한다.
- 자리표시자 건수는 「자리표시자·URL 때문에 건너뛴 후보 M건」으로 센다(건너뛴 후보 수). check-staleness 가 돌지 않았으면 SKILL 이 `staleness_excluded` 키를 비워 두고(0 으로 채우지 않는다), 리포트가 「셀 수 없음」이라 쓴다. 고르지 않은 축의 채움 사유는 그 축을 고르지 않았다고 쓴다.

## [1.1.5] — 2026-10-19

### Changed

- README 의 개명 · severity 이력 서사를 지금 동작 서술로 줄였다. 개명 표와 별칭 동작은 그대로다.

## [1.1.4] — 2026-10-19

### Changed

- 쉬운 말 블록(공유 정본 `shared/style/plain-language.md` 의 사본)에 예외 문장 한 줄을 맞췄다 — 부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다.

## [1.1.3] — 2026-10-18

### Changed

- 스크립트 · SKILL · 테스트의 출처 메모 속 `/qg` 를 `qg` 로 바꿨다(호출 이름이 아니라 기록이다). 동작은 같다.

## [1.1.2] — 2026-10-15

### Fixed

- 감사자 계약(`scripts/audit-workflow.js`)의 「읽기는 무제한」 예시가 spec-distill 6.0.0 에서 지워진 `plugins/spec-distill/hooks/*.py` 를 가리키던 것을 지금 있는 `plugins/project-init/hooks/*.py` 로 바꿨다.

## [1.1.1] — 2026-10-11

### Security

- 같은 호출에 `-X utf8` 도 붙인다 — `-I` 가 PYTHONIOENCODING 을 무시해 UTF-8 이 아닌 로케일에서 결과 JSON 없이 rc 0 으로 끝나던 회귀를 막는다.
- `check-plugin-structure.sh` · `run-own-tests.sh` 가 결과 JSON 을 만드는 인라인 python(`python3 -c`)을 `-I` 로 격리한다. 전에는 감사를 부른 디렉토리에 `json.py` 가 있으면 표준 모듈 대신 실행됐다. 감사 대상의 자체 테스트를 돌리는 `python3 -m unittest` 는 일부러 대상 코드를 돌리는 자리라 그대로다(README 의 알려진 한계).

## [1.1.0] — 2026-10-10

### Added

- 감사자 지적의 `plain:` 칸(선택) — 처음 보는 사람이 읽을 쉬운 한 문장. Workflow 출력 스키마(`AXIS_SCHEMA`)와 codex 프롬프트(`scripts/codex-prompt-preamble.md`)에 형식이 있고, 보고서가 그 문장을 발견 머리에 먼저 쓴다. 칸이 없거나 비면 지금처럼 제목이 나온다.

### Changed

- 보고서 둘째 줄이 스크립트가 센 상태 문장이다(「감사를 마쳤다 — 발견 5개(심각 1 · 중요 3 · 제안 1).」, 0 인 등급은 뺀다). 경고 배너가 뜻을 먼저 쓰고 번호(LD4)는 괄호에 둔다. 앞 20줄의 `⚠` · `degraded` 표지는 그대로다.
- 열린 질문의 빈 쪽 근거는 「이 쪽을 받치는 근거는 보고되지 않았다(0건)」로 낸다. 비어 있는 칸(위치 · 주장 · 인용 · 답 · 피해 · 권고 · 반대근거 · 근거)을 `None` 으로 찍지 않는다 — 「(위치 없음)」·「(없음)」으로 쓰거나 뺀다.
- 종료 보고가 상태 문장으로 시작해 리포트 경로만 보이고(데이터 · 원장 경로는 물으면), 할 일 하나로 끝난다.
- 종료 보고가 상태 문장 다음에 리포트 앞의 `⚠` 줄을 글자 그대로 옮긴다(없으면 쓰지 않는다) — codex 미실행 · 축 결손 · 발견 0건 경고가 대화에서 빠지지 않는다.
- codex 건너뜀 줄 · `scripts/check-integrity.sh` 의 오류와 요약 줄 · 빈칸 채움 사유가 쉬운 한국어다(사유 토큰과 영어 원문은 괄호에 남긴다).
- 소개 문구를 쉬운 말로 바꿨다. 마켓플레이스와 글자까지 같은지는 `shared/tests/test_plugin_description_parity.sh` 가 잰다.

## [1.0.1] — 2026-10-09

### Fixed

- `tests/test_severity_mapping.py` docstring 이 quality-gates 의 미지 severity 처리를 「SUGGESTION 으로 강등」이라 적었다 — 지금은 IMPORTANT 로 올리고 강제로 센다. 동작 변화 없음.

## [1.0.0] — 2026-10-09

major 인 이유 — 명령 층이 사라졌고, skill 이 개명돼 사용자 전용이 됐다.

### Removed

| 옛 호출 · 이름 | 새 완전명 |
|---|---|
| `/plugin-audit` 명령 (`commands/plugin-audit.md`) | `/plugin-audit:plugin-audit` (skill) |
| skill `auditing-plugins` | `plugin-audit` |

### Changed

- skill 이 `disable-model-invocation: true` 다 — 모델이 부르지 않는다.
- 본문 전 사전 검사(`scripts/entry_preflight.py`)와 `## 진입 단계` 가 kill switch 와 인자 해석을 맡는다.
- `check-staleness.py` 규칙 (a): `skills/<name>/SKILL.md` 가 뒷받침하는 `/name` 은 dangling 이 아니다.

## [0.11.2] — 2026-10-09

### Changed
- SKILL.md·명령 파일 맨 앞(H1 바로 다음)에 「사람에게 쓰는 글」 규칙 블록을 둔다. 정본은 리포의 `shared/style/plain-language.md` 이고 `shared/tests/test_plain_language_block.sh` 가 같음을 잰다.

## [0.11.1] — 2026-10-09

### Security

- **옛 kill switch 이름이 조용히 무시되던 fail-open 을 닫았다.** `[0.11.0]` 이 `DEVBREW_QUALITY_GATES_DISABLE_RUNTIME_SANDBOX` 를 `DEVBREW_PLUGIN_AUDIT_DISABLE_RUNTIME_SANDBOX` 로 바꾸며 옛 이름을 더 읽지 않았다. 옛 이름으로 자체 테스트 실행을 꺼 둔 사용자에게서 감사 대상의 테스트 코드가 다시 돌았다 — 아무 알림 없이, 그리고 `run-own-tests.sh` 머리의 연기된 CRITICAL(프로세스 · 네트워크 · uid 격리 없음) 아래에서. 이제 `scripts/audit-sandbox.sh create-sandbox` 가 두 이름을 모두 따른다: 어느 쪽이든 값이 정확히 `1` 이면 아무것도 만들기 전에 exit 3 으로 멈춘다. 옛 이름이 멈춘 경우 stderr 한 줄이 옛 이름과 새 이름으로의 개명을 함께 밝힌다. `run-own-tests.sh` 의 skip 사유도 두 이름을 함께 적는다. 정본은 새 이름이다 — README 의 kill switch 절과 rename 표에 적었다.

## [0.11.0] — 2026-10-09

minor 인 이유 — `scripts/run-own-tests.sh` 의 옵션 이름과 kill switch 이름이 바뀌었다.

### Added

- `scripts/audit-sandbox.sh` — 자체 테스트 격리용 일회용 샌드박스(`create-sandbox` · `mutation-guard` · `remove`). quality-gates 10.0.0 이 `qg-worktree.sh` 에서 지운 `create-sandbox` · `mutation-guard` 를 옮겨 왔고, `remove` 는 plugin-audit 의 경로 · 이름에 맞춰 다시 썼다(qg 의 `remove` 는 차등 테스트용으로 남는다 — 두 사본 머리에 서로를 가리키는 줄이 있다). 상태는 `.claude/plugin-audit/worktrees/` 에 산다. 테스트 둘(`tests/test_audit_sandbox_create.sh` · `tests/test_audit_sandbox_mutation_guard.sh`)도 quality-gates 에서 옮겼다.

### Changed

- `scripts/run-own-tests.sh` — 샌드박스 도우미를 스크립트 옆에서 찾는다(cwd 기준 `plugins/quality-gates/...` 경로를 버렸다). 스텁 옵션 `--qg-worktree` → `--sandbox-helper`. 도우미가 없을 때의 skip 사유가 「quality-gates 미설치」에서 「audit-sandbox.sh 부재」로 바뀌었다.
- kill switch `DEVBREW_QUALITY_GATES_DISABLE_RUNTIME_SANDBOX` → `DEVBREW_PLUGIN_AUDIT_DISABLE_RUNTIME_SANDBOX`. 옛 이름은 더 읽지 않는다(fallback 없음) — README 「환경변수 어순 rename」 표에 적었다.
- `scripts/audit-workflow.js` 계약 문구의 형제 구현 예시를 지워진 qg 훅에서 `plugins/spec-distill/hooks/*.py` 로.
- `scripts/prepare-run-dir.py` docstring · SKILL 이 `qg-worktree.sh` 대신 `audit-sandbox.sh` 를 가리킨다.

### Removed

- quality-gates 선택 의존(≥ 2.12.0) — 더는 필요 없다. README Prerequisites 에서 그 항목을 지웠다.

### Security

- **cwd 상대 실행 구멍을 닫았다.** `[0.9.3]` 이 「범위 밖으로 남긴 것」으로 미룬 항목 — `scripts/run-own-tests.sh` 가 `--qg-worktree` 없이 cwd 상대 `plugins/quality-gates/scripts/qg-worktree.sh` 를 **실행**해, 감사하는 저장소의 그 경로에 있는 파일이 돌던 것 — 이 이제 없다. 샌드박스 도우미는 스크립트 옆의 `audit-sandbox.sh` 다.
- **노출이 넓어졌다 — 감사 대상의 자체 테스트가 이제 모든 저장소에서 돈다.** 전에는 devbrew 루트 밖에서 cwd 상대 도우미가 없어 자체 테스트를 건너뛰었다. 이제 도우미를 언제나 찾으므로 감사 대상의 테스트 코드를 언제나 실행한다. 그 격리는 그대로다 — `run-own-tests.sh` 머리의 연기된 CRITICAL: 「"샌드박스"는 audit-sandbox.sh의 `git worktree add --detach HEAD` 일 뿐 프로세스/네트워크/uid 격리가 없다」 · 「그 전까지 미신뢰 대상 감사 금지.」 **신뢰하지 않는 플러그인은 감사하지 않는다** — 자체 테스트 실행을 끄려면 `DEVBREW_PLUGIN_AUDIT_DISABLE_RUNTIME_SANDBOX=1`(위 Changed).

## [0.10.0] — 2026-09-28

minor 인 이유 — 산출 경로와 `render-audit-report.py` 의 CLI 가 바뀌었다.

### Added

- `scripts/prepare-run-dir.py` — 지출 동의 승인 직후 실행 디렉토리 `.claude/plugin-audit/<date>-<target>[-N]/` 을 원자적으로 만들고(`-N` 으로 기존 것을 덮지 않는다) 안에 `*` 한 줄짜리 `.gitignore` 를 쓴다. 둘째 줄로 sandbox id(실행 키의 SHA-256 앞 8 hex)를 낸다 — `qg-worktree.sh create-sandbox` 가 id 앞 8글자만 쓰므로 날짜 키를 그대로 넘기면 같은 달 감사가 한 sandbox 로 접힌다.

### Changed

- 모든 산출(`audit.md` · `audit-data.json` · `audit-journal.jsonl`)과 중간 파일이 실행 디렉토리에 쌓인다. 감사 끝에 절대경로를 보고한다. 리포트는 한 번 읽는 작업 산출물이다(README Law 3).
- phase 0 의 clean-tree 선결조건과 post-1 의 커밋 단계를 없앴다.
- 무결성 불일치(post-1 step 5)는 감사를 무효로 한다 — 실행 디렉토리에 `VOID` 를 남기고 종료 보고를 하지 않는다(커밋 단계가 사라져 「롤백」이 가리킬 것이 없어졌다).
- AC6 회귀 테스트의 정답지를 `tests/fixtures/ac6_baseline.json` 으로 옮겼다 — 옛 자리 `docs/audits/` 가 리포에서 사라졌다.

### Removed

- `render-audit-report.py --readme`(README 인덱스 쓰기). `validate-audit-data.py --artifacts` 의 README 링크 · CLAUDE.md 포인터 검사와 `--repo-root` 옵션. 배너 검사(AC-3)는 남는다.

## [0.9.4] — 2026-09-22

### Changed

- 감사 대상 세 플러그인의 `hooks.json` 과 `scripts/` 가 바뀌어 cache key 를 무효화한다.
  이 플러그인 자신의 표면·동작은 바뀌지 않았다. 훅이 없고 셸 자리는 Python 바닥 집행의
  범위 밖이라 `Python 3.12+` prerequisite 를 주장하지 않는다 — 집행하는 주체가 없는
  선언은 두지 않는다.

## [0.9.3] — 2026-09-15

### Security

- **codex 감지 펜스가 cwd 의 `./plugins/plugin-audit` 로 떨어지던 fallback 을 없앴다.** `skills/auditing-plugins/SKILL.md` 의 `PA="${CLAUDE_PLUGIN_ROOT:-./plugins/plugin-audit}"` 는 Bash 도구 환경에 그 변수가 없어 언제나 cwd 상대로 풀렸다. 이제 로드 시 치환되는 bare `${CLAUDE_PLUGIN_ROOT}` 에서 받고, 빈 값이면 `[plugin-audit] 플러그인 루트 미해석 — …` 로 멈춘다.
- **Law 2 정적 게이트가 실행 대상과 같은 플러그인 루트를 본다.** pre-0 의 `check-law2.py` 호출이 자기 워크플로 · agents 를 cwd 상대 `plugins/plugin-audit/…` 로 받아, Workflow 가 실행하는 설치본과 게이트가 검사하는 사본이 갈라질 수 있었다. 호출과 인자를 `${CLAUDE_PLUGIN_ROOT}/…` 로 바꾸고, 「모든 스크립트 호출은 리포 root에서」 진술을 「스크립트는 `${CLAUDE_PLUGIN_ROOT}/scripts/`, 감사 대상 인자는 리포 root 기준」으로 다시 썼다. 치환된 경로는 전부 따옴표로 감쌌다 — 설치 경로에 공백이 있으면 따옴표 없이는 인자가 쪼개져 감사가 dispatch 전에 멈춘다.

### Fixed

- **`scripts/check-law2.py` 의 `--agents-dir` 기본값이 cwd 상대(`plugins/plugin-audit/agents`)였다.** 스크립트 위치 기준(`<플러그인 루트>/agents`)으로 바꿨다 — cwd 에 `plugins/plugin-audit/` 이 없거나 다른 사본이 있어도 설치본 agents 를 검사한다. `tests/test_check_law2.py` 에 두 케이스를 더했다.

**알려진 결과 둘**

- **devbrew 안 dogfooding 이 바뀐다.** 설치본 skill 이 이제 워킹트리가 아니라 설치본 스크립트를 돈다. 워킹트리 코드를 돌리려면 `claude --plugin-dir ./plugins/plugin-audit` 로 로드한다.
- **skill 본문 치환이 없는 하니스에서는 멈춘다.** 경로를 추측하지 않고 가드에서 복구 지시와 함께 멈춘다. 어느 하니스가 그런지는 모른다 — 2.1.270 에서는 치환된다.

**범위 밖으로 남긴 것** — `scripts/check-integrity.sh` 의 harness 변조 감시는 체크아웃 사본을 해시하고, `scripts/run-own-tests.sh` 는 `--qg-worktree` 를 주지 않으면 cwd 상대 `plugins/quality-gates/scripts/qg-worktree.sh` 를 **실행**한다 — 사용자 저장소의 그 경로에 파일이 있으면 그것이 돈다. 이 릴리스 이전부터의 불일치이며 후속으로 넘긴다.

## [0.9.2] — 2026-09-11

### Fixed

- **`scripts/run_audit_codex_reviewer.sh` 의 주석 두 곳이 지워진 spec-distill 러너를 현재형으로 가리켰다.** spec-distill 이 interview brief 리뷰를 공유 문서 리뷰 엔진으로 옮기며 `run_brief_codex_reviewer.sh` 를 지웠다(`plugins/spec-distill/CHANGELOG.md` `[3.1.0]`). 「형제 러너」 주석은 살아 있는 `run_docreview_codex_reviewer.sh` 하나로 줄였고, 선례를 대던 문장은 「지금은 지워진 옛 brief 러너」로 고쳤다. 동작 무변경, 새 surface 없음 — patch.

## [0.9.1] — 2026-09-09

### Fixed

- **`scripts/run_audit_codex_reviewer.sh` 의 형제 러너 주석이 삭제된 spec-distill 파일을 가리키고 있었다.** design doc 자리가 문서 리뷰 엔진으로 전환되며 spec-distill 의 `run_spec_codex_reviewer.sh` 가 삭제됐다(`plugins/spec-distill/CHANGELOG.md` `[1.0.0]`) — "형제 러너" 주석을 `run_brief_codex_reviewer.sh`·`run_docreview_codex_reviewer.sh` 로 정정.
- **`tests/test_run_audit_codex_reviewer.py` 의 blind-보존 금지어 목록이 존재하지 않는 빌더 이름을 검사하고 있었다.** `build_spec_codex_prompt` 는 이미 삭제된 파일이라 이 assertion 이 항상 vacuously 통과했다 — 현재 존재하는 `build_seed_codex_prompt` 로 교체해 다시 이빨을 갖게 했다. 동작 변경 없음, 새 surface 없음 — patch.

## [0.9.0] — 2026-09-06

### Changed

- **agent frontmatter 의 `model: inherit` 를 제거했다 — `inherit` 는 사용자의 subagent
  기본 티어 설정을 덮어쓴다 (CLI 2.1.261 실측, 2026-09-06).** frontmatter 에 `model` 키가
  없으면 하니스가 「`CLAUDE_CODE_SUBAGENT_MODEL` → 세션 모델」 순으로 위임하고, `inherit` 는
  그 첫 단계를 건너뛴다(헤드리스 probe 6회, 설계 §A). 설정이 없는 환경은 동작이 같다.
  규약·락은 「키 부재」 단언으로 반전 — 정본은
  `docs/superpowers/specs/2026-09-06-agent-model-unpin-design.md`.

### Fixed

- **구조 검사가 `model` 키 부재를 degrade 로 세던 것.** plugin-dev `validate-agent.sh` 는
  `model` 을 필수로 요구하는데 그것은 devbrew 규약이 아니다 — 핀을 빼면 agent 마다 degrade
  한 줄이 생겼을 것이다. `check-plugin-structure.sh` 가 `model` 누락 단독은 기록하지 않고
  `color` 누락 단독만 기존대로 degrade 로 남긴다. 구현 중 확인: plugin-dev 검증기는 model 키 없는 agent 에서 ❌ 없이 조용히 죽는다(rc=1) — 그 경우는 agent 별이 아니라 플러그인당 집계 1줄로, model 키가 있는데 죽으면 agent 별 스퓨리어스 exit 줄로 기록한다(테스트 4건, 양성 짝 포함).

## [0.8.2] — 2026-09-05

### Fixed

- **README 의 「Principles Instantiated」에 이 사이클의 instantiation 이 없었다
  (최종 리뷰 K6b).** `처분`·`adjudication`·`Ledger`·`input_slots` 를 전수 grep 하면
  히트 0 이었다. `input_slots`(agent 셋 + `audit-refuter.findings` 의 C6 면제)와
  codex 러너의 `**처분**` 앵커 두 줄을 더했다. **범위 한계를 함께 적었다**: 이
  플러그인의 dispatch 는 `audit-workflow.js` 의 `agent(prompt, {agentType})` 라
  `shared/tests/test_agent_input_slots.sh` 의 `.md` dispatch 코퍼스에 «안 보이고»,
  셋 다 그 락의 새 `unmeasured` 축으로 세어져 이름이 나온다.
- **원장 정정 — `optional: true` 는 이 플러그인의 agent 셋에서 «무동작이 아니다».**
  SDD 원장이 「`optional: true` 는 판정기가 정적 텍스트만 보므로 무동작」이라고
  일반화해 적었는데, dispatch 가 `.md` 코퍼스 밖인 이 셋에서는 **유일한 침묵
  장치**다 — `smoke-probe.md` 에서 그 한 줄만 지우면 `PROBLEM undelivered` 로 즉시
  RED 가 된다(실측). 원장을 정정했다.

## [0.8.1] — 2026-09-04

### Fixed
- **Task 14 수정 라운드 1** — `tools/adjudication/check_slots.py`(L3 판정기,
  `plugins/*/agents/*.md` 전부를 검사)의 dispatch 펜스 스캐너가 들여쓴 펜스를
  구조적으로 못 보고, 한 펜스에 subagent_type 둘이면 조용히 첫 번째로만
  귀속하던 결함을 고쳤다 — 상세는 quality-gates CHANGELOG v6.6.1 참조. 이
  플러그인은 이 판정기의 검사 대상(plugin-auditor·audit-refuter·smoke-probe)이라
  선례대로 함께 bump. 이 라운드에서 이 플러그인의 파일 자체는 변경 없음.

## [0.8.0] — 2026-09-04

### Added
- **agent 3개(plugin-auditor·audit-refuter·smoke-probe)에 frontmatter
  `input_slots:` 선언 — L3(adjudication-topology Task 14).** 셋 다 dispatch 가
  `audit-workflow.js`/`smoke-workflow.js` 의 `agent(prompt, {agentType})` JS
  호출이라 `shared/tests/test_agent_input_slots.sh` 의 `.md`-only dispatch
  코퍼스(`subagent_type: "..."` 펜스 스캔)가 이 dispatch 자리 자체를 구조적으로
  못 본다 — 그래서 슬롯 전부 `optional: true` (미전달이 아니라 관찰 불가라는
  뜻, 각 파일에 주석으로 남김). `audit-refuter` 의 `findings` 는 `plugin-auditor`
  의 raw 감사 findings 를 반박하는 것 자체가 과업이라 `kind: prior_verdict` +
  `tools/adjudication/check_slots.py` 의 기존 `EXEMPT_SLOTS` placeholder(C6(1))를
  실제 태그명으로 채워 사용.

## [0.7.3] — 2026-09-04

### Fixed
- **`shared/tests/test_runner_disposition.sh`(codex 러너 처분 락)가 `consumer=`
  값의 참·거짓을 재지 못했다 — Task 13 수정 라운드 1이 이 플러그인 몫 러너에서
  실제로 그 구멍에 빠졌던 자리(adjudication-topology Task 13 수정 라운드 2).**
  `shared/tests/`에 있어 플러그인 자체는 아니지만 이 락의 코퍼스(`guards:
  plugins/*/scripts/*codex*.sh`)에 이 플러그인의 `run_audit_codex_reviewer.sh`가
  있어 함께 bump — 상세는 `shared/tests/test_runner_disposition.sh` 수정 내용
  참조(quality-gates·spec-distill CHANGELOG에도 같은 설명이 반복 기록됨, 셋 다
  이 락의 코퍼스에 러너가 있다).

## [0.7.2] — 2026-09-04

### Fixed
- **v0.7.1 이 낸 `consumer=orchestrator` 선언이 거짓이었다 — 리뷰가 Critical 로 잡았다
  (Task 13 수정 라운드 1).** `run_audit_codex_reviewer.sh` 의 산출물(`$CODEX_JSON`)을
  같은 플러그인의 `.py` 가 **직접 여는** 자리가 실재했다:
  `assemble-audit-data.py:233` 의 `load(a.codex_side)`(= `Path(p).read_text()`)가 그
  경로를 직접 read 한다 — `codex_audit_to_json.py` 자기 docstring("소비자가 둘이다 …
  나머지 셋은 `assemble-audit-data.py --codex-side`로 간다")과
  `auditing-plugins/SKILL.md:137` 표가 이미 이 사실을 적어 두고 있었는데, v0.7.1 이
  그 인용 바로 옆에서 반대 결론(`orchestrator`)을 냈다. `consumer=` 를
  `plugins/plugin-audit/scripts/assemble-audit-data.py` 로 교정 — 다른 채널
  (`findings` → `audit-workflow.js`, 오케스트레이터가 파싱해 넘길 뿐 파일을 직접
  열지 않는 쪽)은 앵커 산문에 부기만 한다(형제 `run_brief_codex_reviewer.sh` 가
  두 축을 같은 방식으로 처리한 선례). `fail-open`/`disclosure=meta.codex` 는
  리뷰가 독립 확인해 무변경 — `emit_degrade()` 가 실패 시에도 빈 컬렉션의 유효
  JSON 을 쓰므로 `assemble-audit-data.py` 의 `--codex-side` 가 그것을 읽어도
  하류가 막히지 않는다. `shared/tests/test_runner_disposition.sh` 는 이 경로의
  참·거짓을 구조적으로 재지 못해(존재+동일-플러그인만 검사) v0.7.1 도 GREEN 이었다
  — 락이 못 잡는 부류였고, 사람 리뷰가 코드 인용 셋으로 잡았다.

## [0.7.1] — 2026-09-04

### Fixed
- **`scripts/run_audit_codex_reviewer.sh` 가 자기 처분(누가 산출물을 읽는가·죽었을 때
  막는가 공시하는가·어느 채널로 드러나는가)을 밝히지 않고 있었다 — `shared/tests/test_runner_disposition.sh`
  (adjudication-topology Task 13) 가 26 단언 중 24 를 RED 로 잡았다.** 여섯 codex 러너 중
  이 플러그인 몫 하나에 `**처분**` 앵커를 추가: `consumer=orchestrator`(산출물
  `$CODEX_JSON` 을 `auditing-plugins/SKILL.md` 를 실행하는 오케스트레이터가 직접 읽어
  `findings` 는 `audit-workflow.js` 의 `codexFindings` 인자로, `d_verdicts`/`oq_answers`/
  `new_open_questions` 는 `assemble-audit-data.py` 의 `--codex-side` 로 나눠 넘긴다 — 두
  스크립트 중 어느 쪽도 이 파일을 직접 열지 않는다) · `fail-open`(codex 가 죽어도 나머지
  5축 감사(auditor+refuter)는 계속되고 `meta.codex.ran=false` + stderr 배너로만 공시된다
  — 이 축의 주 판정자가 아니라 모델 다양성 보조다) · `disclosure=meta.codex`.

## [0.7.0] — 2026-09-03

### Added

- **축 3(enforcement 능력)이 「지시가 수신자에게 도달하는가」를 묻는다.** 그 축은
  *"대상의 hook 이 무엇을 막는가"* 는 묻지만 도달은 안 물었다. 두 질문을 더한다 —
  ⑴ 모델에게 하는 지시가 모델이 실제로 읽는 채널로 나가는가(`systemMessage` 는
  사람 채널이다) ⑵ 한 산출물이 다음에 넘기는 값에 도착 확인 자리가 있는가.
  **축을 만들지 않는다** — `AXES` 원소는 6 그대로이고 기존 항목도 지우지 않는다.

### Known gaps

- 이 질문은 사용자가 `/plugin-audit` 을 실행할 때만 발화한다. 감사 없이 새 자리가
  생기면 여전히 안 묻는다. 상시 발화하는 자리(`CLAUDE.md`)는 상시 로드 표면을 늘려
  기각했다.

## [0.6.4] — 2026-08-25

### Added
- `tests/audit-workflow.test.mjs` — 결함 #9 의 **대칭 절반**(축 갈래) 회귀 테스트 2건.
  `[0.6.3]` 이 codex 갈래만 잠갔고, 그 테스트의 주석이 스스로 *"한쪽만 잠그면 정확히
  같은 방식으로 재발한다"* 고 적었는데 축 갈래(`scripts/audit-workflow.js:558`)의
  `degradedEvents.push` 를 지워도 스위트가 전건 GREEN 이었다(실측). 단언은 축 수를
  리터럴로 박지 않고 **「미검증 finding 마다 정확히 하나의 공시」** 라는 도출 관계로
  건다. 양성 짝(축 refuter 가 판정하면 공시 없음) 포함.

## [0.6.3] — 2026-08-25

### Added
- `tests/audit-workflow.test.mjs` — `[0.6.1]` 수리의 회귀 테스트 2건. 그 수리가 들어간 뒤에도
  스위트 어디에도 `degradedEvents` 문자열이 없어서, codex 갈래의 `push` 를 지워도 전부 GREEN
  이었다. 원 결함이 「구조가 같은 두 갈래 중 하나만 침묵」이었으므로 계측기 없이는 같은
  방식으로 재발한다. 판정 누락 시 공시가 쌓이는지 + 판정이 있으면 안 쌓이는지(양성 짝).

## [0.6.2] — 2026-08-23

### Added
- dispatch 자리(3곳)에 처분 앵커 — `**처분** — consumer=… · fail-… [· disclosure=…]`. `shared/tests/test_dispatch_disposition.sh` 축 A①②③④·B·C 가 집행한다.

## [0.6.1] — 2026-08-23

### Fixed
- `scripts/audit-workflow.js`: codex 갈래가 `rec.unverified = true`를 세우면서 `degradedEvent`를
  push하지 않아, refuter가 판정을 누락한 codex finding이 배너 없이 통과하던 것. 구조가 같은
  Claude 갈래(axis 결과 병합 루프의 `else if (!v)` 분기)는 이미 `degradedEvents.push(...)`를
  하고 있었다 — codex 병합 루프의 대칭 분기만 침묵이었다. 같은 push 구조로 맞췄다.
