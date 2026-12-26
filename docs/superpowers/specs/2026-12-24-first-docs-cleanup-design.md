---
name: first-docs-cleanup
type: design
created_at: 2026-12-24
source_intent: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E2.md
roadmap: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 첫 문서와 레포 규칙 정비 · Design

> README 와 규칙 문서에서 틀린 말을 고치고, 뜻이 사라진 원칙 번호를 말로 푼다. 있는 문장을 제자리에서 고친다.

## 의도

- 정비 로드맵의 둘째 에픽이다. 레포를 처음 읽는 사람과 모델이 맞는 사실만 읽게 한다.
- 2026-12-24 에 발견 65건을 지금 글과 다시 대조했다. 하나만 이미 고쳐졌고 나머지는 그대로였다. 세 건을 더 찾았다.
- 지금 읽는 사람을 틀리게 하는 것은 이렇다.
  - README 의 플러그인 표에 spec-distill 이 없고, 없는 폴더를 소개하고, 설치 주소가 옛 이름이다.
  - 커밋 규칙의 상세 문서가 영어 명령형을 요구한다. `CLAUDE.md` 는 한국어를 요구하고, 실제 커밋은 300개 가운데 299개가 한국어다.
  - PR 절차가 merge commit 을 기본이라 하면서 그것을 금지하는 설정을 함께 권한다.
  - `.gitignore` 의 `lib/` 와 `reference/` 가 플러그인 안의 폴더까지 무시한다. 거기에 새로 만든 파일은 커밋에서 조용히 빠진다.

## 목표

- 처분표의 모든 행이 고침 · 지움 · 닫음 · 넘김 가운데 하나로 끝난다. 표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md` 다.
- 이 문서들을 지키는 테스트가 원칙 번호에 기대지 않는다. 뒤 에픽이 플러그인 README 의 번호를 걷을 수 있다.

## 하지 않는 것

- project-init 을 말하는 줄은 고치지 않는다. E3 가 플러그인과 함께 지운다.
- 플러그인마다의 README 와 끝난 설계문서는 고치지 않는다.
- 다시 낡지 않게 막는 새 검사는 만들지 않는다(D8).
- quality-gates 가 `REVIEW.md` 를 읽게 하는 일은 새 기능이라 이슈 #277 에 둔다.

## 피할 것

- 규칙의 뜻을 바꾸는 것. 틀린 말과 번호만 걷고, 지금 지키는 규칙은 그대로 둔다. 바꾸는 규칙은 아래 「설계」 에 적은 것뿐이다.
- 번호를 떼다가 보안 문장이 약해지는 것(K10). `tools:` 로 쓰기 권한을 막는다는 설명은 남긴다.
- E3 와 같은 문단을 서로 다르게 고치는 것(K23). E2 가 먼저 머지되고 project-init 줄은 남긴다.

## 방법

| 방법 | 얻는 것 | 내주는 것 |
|---|---|---|
| **있는 문장을 제자리에서 고친다 (고름)** | 바뀐 것이 한눈에 보인다. 글자를 확인하는 테스트 열둘을 거의 건드리지 않는다 | 문서의 짜임은 그대로다 |
| README 와 규칙 문서를 새로 쓴다 | 글이 더 짧고 고르다 | 지금 맞는 규칙까지 흔들리고, 테스트가 무더기로 실패한다 |
| 문서를 코드에서 뽑거나 자동 검사를 더한다 | 다시 낡지 않는다 | 유지할 장치가 는다. 새 검사를 만들지 않기로 했다(D8) |

사용자가 2026-12-24 에 첫째로 진행하라고 했다(「그래」).

## 설계

행마다의 고칠 글은 처분표에 있다. 여기에는 문서마다 바뀌는 것과 갈림길만 적는다.

### 문서마다 바뀌는 것

| 문서 | 바뀌는 것 |
|---|---|
| `README.md` | 설치 주소 둘을 `jeonghok/devbrew` 로. 등록 명령을 `/plugin marketplace add jeonghok/devbrew` 로. 플러그인 표에 spec-distill 을 더하고 quality-gates 의 설명과 함께 `.claude-plugin/marketplace.json` 의 문구에 맞춘다. 구조 절에서 없는 폴더를 빼고 `shared` · `tools` · `docs` 를 적는다. 개발 절에 전체 테스트 명령을 먼저 적는다 |
| `docs/git-workflow/commit-conventions.md` | 설명은 한국어로 쓰고 마침표를 찍지 않는다. 제목 50자 상한과 그 이유를 뺀다. 예시를 한국어로 바꾼다. scope 는 실제 쓰는 이름(플러그인 · 문서 종류)으로 설명한다. 명세의 틀린 절 번호를 뺀다 |
| `docs/git-workflow/pr-process.md` | 제목 꼴을 `<type>(<scope>): <설명>` 으로 하고 제목과 본문을 한국어로 쓴다고 적는다. 합치는 방법은 merge commit 하나만 남긴다. CI 통과와 linear history 를 권하는 줄을 뺀다. 테스트를 바꾼 PR 은 `docs/testing.md` 가 요구하는 표를 싣는다고 한 줄 더한다 |
| `docs/git-workflow/branch-strategy.md` | `main` 에서 멈췄을 때 worktree 를 만드는 길을 적는다. 이 문서에 없는 force-push 금지 문장을 가리키던 줄을 그 자리에서 말하게 고친다 |
| `docs/plugin-authoring.md` | 원칙 번호를 말로 푼다(아래 표). 문서 재비판 agent 를 띄우는 자리에서 intent-sync 를 뺀다. CHANGELOG 가 1.0.0 부터 필수라는 기준은 두고, 그보다 낮은 판도 판을 올려 머지할 때는 머지 명령이 CHANGELOG 의 새 절을 요구한다고 덧붙인다. 「모든 실패에 대비하지 않는다」 항목 끝에 규칙 하나를 더한다(아래) |
| `docs/testing.md` | 원칙 번호 하나를 뗀다. 전체 테스트를 처음 말하는 곳에 명령을 적는다 |
| `shared/README.md` | 틀린 개수를 빼고, `test-selection/` 을 쓰는 플러그인 둘을 적는다. 두 락이 전체 테스트에서도 돈다고 고친다. 링크가 내용으로 바뀌는 것은 git 으로 받은 마켓플레이스의 이야기라고 밝힌다 |
| `.gitignore` | `lib/` · `reference/` 를 레포 뿌리에만 건다. 그래서 필요 없어진 예외 줄을 지운다. `/.claude/agents/` 를 되살리던 묶음은 그 폴더가 없으니 지운다 |
| `docs/removed-tests.md` | 머리에 읽는 법을 세 문장 적는다: 「지금 지키는 것」 은 적은 때의 사실이다 · 그 테스트가 뒤에 지워졌으면 그 이름으로 이 파일을 다시 찾는다 · 줄은 날짜 차례가 아니다 — 새 줄은 파일 끝에 더한다. 빠진 기록 한 줄을 더하고 인용 둘을 지금 글자로 고친다 |

더하는 규칙은 이것이다. 사용자가 메모리에서 레포로 옮기기로 한 것이다(2026-12-24).

> 이 원칙은 확인하지 않은 조건에 새 장치를 더하지 말라는 것이다. 있는 검사에서 재현된 구멍과 잘못된 거절은 고친다.

`.gitignore` 의 `.omx` · `.understand-anything/` · `.worktrees/` 줄은 둔다. 그 도구를 다시 쓰면 만들어진 파일이 커밋될 수 있다.

### 원칙 번호

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| `docs/plugin-authoring.md` 의 모델 키 항목 | 「P8(Determinism Economy) 위반이다」 | 하니스가 사용자 대신 등급을 정하는 것이라고 끝낸다 |
| 같은 문서의 quality-gates 본보기 | 「Laws 1–2를 embody」 | 결과를 쓴 쪽이 자기 결과를 판정하지 못하게 나눈다고 쓴다. `tools:` 설명은 남긴다 |
| 같은 문서의 README 필수 절 | 「Principles Instantiated」 섹션 포함 | 절 이름은 남기고 「지키는 규칙과 지키는 장치를 말로 적는다」 를 붙인다 |
| `docs/testing.md` · `shared/README.md` | 「(Law 2)」 · 「P21」 | 번호만 뗀다 |
| `.gitignore` 의 주석 | 「makes Law 2 physical」 | 그 묶음과 함께 지운다 |
| `docs/plugin-authoring.md` 의 project-init 본보기 | 「Law 3를 embody」 | 그대로 둔다. E3 가 줄째 지운다 |

「Principles Instantiated」 절을 남기는 것은 앞선 결정이다(E8 이 넘긴 49-RC1 · 51-RC6 · 50-RC9).

### 테스트

- `test_governance_no_capability_caps.sh` 는 spec-distill README 의 「Law 1」 줄에서만 사실 문장을 찾는다. README 전체에서 찾게 바꾼다. 확인하는 문장은 같고 자리만 넓어진다.
- 같은 테스트에 `# guards:` 선언이 없다. 지키는 문서만 바뀌면 차등 테스트가 이 테스트를 고르지 못한다. 선언은 `# guards: CLAUDE.md docs/plugin-authoring.md docs/git-workflow/commit-conventions.md shared/README.md plugins/**` 다. 이 테스트가 플러그인의 마크다운을 거의 모두 읽고 진입 검사 링크와 python 사본의 수도 세므로 플러그인은 폴더째 적는다. 선언과 함께 `--emit-scanned` 갈래도 더한다. 이 테스트가 읽는 경로를 한 줄에 하나씩 내고 0 으로 끝나는 갈래다. 이것이 없으면 선언 검사(`test_guards_coverage_bidirectional.sh`)가 테스트의 통과 줄을 경로로 읽어 실패한다. #536 은 이 테스트가 `docs/superpowers/roadmaps/HANDBOOK.md` 도 읽게 한다. 그 뒤에 고치므로 이 경로도 선언과 `--emit-scanned` 에 함께 넣는다.
- 지우는 단언은 세 묶음이다. 커밋하기 전에 표로 보이고 사용자 승인을 받는다.

| 묶음 | 지우는 까닭 |
|---|---|
| `test_governance_no_capability_caps.sh` 의 「`CLAUDE.md` 에 옛 문구가 없다」 단언 다섯(지출 승인 게이트의 옛 구절 셋 · 「skill을 먼저 로드」 · 「모든 훅에 kill switch」)과 머리의 없는 폴더 경로 `docs/handoff/**` | 규칙을 바꾸던 때의 확인이고, 그 문구를 다시 넣을 일이 없다 |
| `test_charter_citations.sh` 의 빈 면제 목록과 딸린 단언 | 목록이 비어 늘 통과한다 |
| 같은 파일에서 `marketplace.json` 의 소개 문구를 `mk_desc` 로 읽는 줄과 항목 수 단언 | 읽은 값을 비교에 쓰지 않는다. 두 파일의 소개 문구가 같은지는 `test_plugin_description_parity.sh` 가 본다 |

같은 파일의 옛 낱말 검사는 남긴다. `runtime-verifier` 는 사라진 이름 검사와 겹치지만, 「2-gate · 두 게이트」 꼴을 `CLAUDE.md` 에서 찾는 테스트는 이것뿐이다.

사라지는 확인은 `docs/removed-tests.md` 에 한 줄씩 적는다.

### 차례

| 무엇 | 기다리는 것 |
|---|---|
| 전체 | #525(판을 머지할 때 정하기) — 로드맵의 의존이고, `CLAUDE.md` 와 커밋 · PR 규칙을 그 PR 이 먼저 고친다 |
| `docs/removed-tests.md` 와 단언 지우기 | #524 · #527. 둘 다 `docs/removed-tests.md` 를 고친다 |
| `docs/plugin-authoring.md` 와 `test_governance_no_capability_caps.sh`(거기서 지우는 단언도) | #536. 두 파일을 모두 고친다 |

PR 은 둘이다. 첫 PR 은 #539 이고, 표의 아래 두 줄을 뺀 나머지를 고친다. 아래 두 줄은 둘째 PR `feature/stale-first-docs-tests` 의 몫이다. #527 과 #536 이 머지된 뒤 그때의 `origin/main` 으로 계획을 따로 새로 써서 한다(#524 는 머지됐다).

설치본이 바뀌지 않으므로 판을 올리지 않는다. 고치는 `plugins/` 파일은 테스트 하나뿐이다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 |
|---|---|---|---|
| `test_governance_no_capability_caps.sh` | AC8 | README 의 번호를 말로 바꿔도 통과 · 사실 문장을 지우면 실패 | 사본에서 두 가지로 바꿔 돌린다 |
| 고친 문서를 읽는 테스트 열둘 | AC1–AC7 이 다른 규칙을 깨지 않았는지 | 글자로 지키는 규칙 · 못 잡음: 글의 뜻 | 아래 목록을 그대로 돌린다 |
| `git check-ignore` | AC7 | 플러그인 안의 두 폴더 · 뿌리의 두 폴더 · `.claude/` | 손으로 한 번 |

고친 문서를 읽는 테스트 열둘이다.

- `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
- `plugins/quality-gates/tests/test_law2_prose.sh`
- `plugins/quality-gates/tests/test_publish_surface_removed.sh`
- `plugins/project-init/tests/test_branch_strategy_rebase_clause.sh`
- `plugins/project-init/tests/test_post_tool_use.py`
- `plugins/spec-distill/tests/test_review_hook_removed.py`
- `shared/tests/test_charter_citations.sh`
- `shared/tests/test_copy_of_contract.sh`
- `shared/tests/test_cost_disclosure.sh`
- `shared/tests/test_invocation_surface.sh`
- `shared/tests/test_model_tier_sites.sh`
- `shared/tests/test_switch_tables.sh`

`# guards:` 선언을 더하므로 `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 도 돌린다.

새 테스트 파일은 만들지 않는다. 문서의 사실은 리뷰에서 실제 파일과 견준다.

## 있는 것 검토

찾은 곳: 레포의 테스트와 스크립트(2026-12-24). 바깥 도구는 찾지 않았다 — 있는 글을 고치는 일이고, 링크 검사기와 안 쓰는 코드 검사기는 사용자가 쓰지 않기로 했다(S8).

| 후보 | 쓰는 꼴 | 까닭 |
|---|---|---|
| `.claude-plugin/marketplace.json` 의 소개 문구 | 그대로 가져다 쓴다 | README 표의 설명을 새로 짓지 않는다 |
| `test_charter_citations.sh` 의 경로 확인 | 그대로 둔다 | `CLAUDE.md` 의 경로는 이미 지킨다. 다른 문서로 넓히는 것은 새 검사다 |

새로 만드는 장치는 없다.

## 상류 · 하류 연계

- **받는 것** — E1 의 판 적는 순서와 그 PR 이 고친 `CLAUDE.md` · 커밋 규칙 · PR 절차. E8 이 넘긴 앞선 결정 셋(「원칙 번호」)과 규칙 하나.
- **넘기는 것**
  - E3 — project-init 을 말하는 줄 전부: README 의 표와 Python 절, 저술 가이드의 본보기, PR 절차의 「이 플러그인의 hook」 문단, `shared/README.md` 의 「세 플러그인」 과 그 수를 확인하는 단언.
  - E6 — spec-distill README 의 「Law 1」 줄에서 번호를 걷는 일. 둘째 PR(#565)이 `test_governance_no_capability_caps.sh` 를 번호에 기대지 않게 고쳤고 머지됐다. 이제 번호를 걷을 수 있다(`## 미룸`).
  - E6 — 55-RC11. `docs/removed-tests.md` 의 다섯 줄이 옛 seed 테스트를 「지금 지키는 것」 으로 든다. 그 테스트를 지우는 E6 의 첫 PR 은 다섯 줄을 고치지 않고 파일 끝에 새 줄로 잇는다 — 그 파일은 「지금 지키는 것」 을 적은 때의 사실로 읽으라고 한다(E6 설계).
  - E5 — `shared/tests/assert.sh` 의 머리가 `.gitignore` 의 `lib/` 규칙과 예외 줄을 줄 번호로 든다. 이 PR 이 그 규칙을 바꾸면 틀린 말이 된다. E5 의 둘째 PR 이 같은 머리를 고치므로(23-RC15) 거기서 함께 고친다. 그 PR 이 먼저 머지되면 이 PR 이 고친다.
  - E9 — 처분표. 그리고 `test_governance_no_capability_caps.sh` 가 번호에 기대는 곳은 첫 PR 에 남아 있고 둘째 PR 이 푼다는 사실. `shared/tests/test_writer_trust_notice.sh` 가 글자 그대로 요구하는 README 「한계」 의 두 줄(P21 · P14)은 E9 에 남는다.
- **같은 상태를 읽는 곳** — 저술 가이드와 `docs/testing.md` 는 플러그인을 고치는 모든 세션이 읽는다. 커밋 규칙은 project-init 훅의 안내가 가리킨다.
- **되돌아오는 길** — 고치기 직전 확인에서 표와 다르면 표를 고친다. 다른 에픽이 맡은 파일을 고쳐야 하면 리더에게 알린다.

## Acceptance Criteria

- **AC1** — `README.md` 의 설치 주소와 등록 명령이 `jeonghok/devbrew` 다. 플러그인 표에 `marketplace.json` 의 플러그인이 모두 있고, spec-distill 과 quality-gates 의 설명이 그 파일의 문구와 같다. 구조 절이 든 폴더는 모두 레포에 있다. 전체 테스트 명령이 `.devbrew.md` 의 `test_command` 와 같다.
- **AC2** — 커밋 규칙과 PR 절차가 설명 · 제목 · 본문을 한국어로 쓰라고 한다. 영어 명령형 요구와 커밋 제목 50자 상한이 없다. 예시의 설명이 한국어이고, 나쁜 예와 고친 꼴이 같은 내용이다. scope 의 예가 이 레포에서 쓰는 이름이다.
- **AC3** — PR 절차가 합치는 방법으로 merge commit 만 들고, 이 레포에 없는 CI 와 linear history 를 권하지 않는다. #525 가 적은 머지 순서는 그대로다. 테스트를 바꾼 PR 이 싣는 표를 `docs/testing.md` 로 가리킨다.
- **AC4** — 브랜치 문서가 `main` 에서 멈췄을 때 브랜치를 만들거나 worktree 를 만들라고 한다. rebase 금지 문장은 그대로다.
- **AC5** — `docs/plugin-authoring.md`(project-init 본보기 줄 제외) · `docs/testing.md` · `shared/README.md` · `.gitignore` 에 원칙 번호가 없다. 「Principles Instantiated」 절 요구와 `tools:` 로 권한을 막는다는 설명은 남아 있다.
- **AC6** — 저술 가이드에 「재현된 구멍과 잘못된 거절은 고친다」 규칙이 「모든 실패에 대비하지 않는다」 항목 안에 있다. CHANGELOG 가 1.0.0 부터 필수라는 기준은 그대로이고, 낮은 판도 판을 올려 머지할 때는 새 절이 있어야 한다고 한다. `shared/README.md` 가 말하는 소비자와 도는 때가 실제와 같다.
- **AC7** — 플러그인과 문서 안에 만든 `lib/` · `reference/` 의 파일을 git 이 무시하지 않는다. 뿌리의 두 폴더와 `.claude/` 아래 실행 기록은 지금처럼 무시한다.
- **AC8** — spec-distill README 의 원칙 번호를 말로 바꿔도 `test_governance_no_capability_caps.sh` 가 통과하고, 그 사실 문장을 지우면 실패한다. 이 테스트의 `# guards:` 선언이 그 테스트가 읽는 문서를 든다.
- **AC9** — 지운 단언은 커밋 전에 사용자가 표로 승인한 것뿐이다. 사라진 확인은 `docs/removed-tests.md` 에 있다. 그 파일의 머리가 읽는 법을 말하고, `pre_write_stop_action` · `pre_write_stop_resume` 이 사라진 기록이 있다.
- **AC10** — 처분표의 모든 행에 끝난 자리(PR 번호 · 닫은 이유 · 받은 에픽)가 있다.

## 만드는 사람에게 맡기는 것

- 고친 문장의 낱말, 예시로 쓸 커밋 제목, 커밋 나누기.
- 처분표의 줄 번호가 밀렸을 때 자리를 다시 찾는 것.

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C3 | 반영 | `## 의도` — 로드맵 자체에서 끝났다. 이 에픽은 그 로드맵의 일이다 |
| D5 | 반영 | `## 설계` — 커밋 규칙과 PR 절차를 실제 쓰는 꼴에 맞춘다 |
| D6 | 반영 | `## 하지 않는 것` — 끝난 설계문서는 두고, `docs/removed-tests.md` 는 읽다가 틀리는 곳만 고친다 |
| D7 | 반영 | `## 설계` 의 차례 |
| D8 | 반영 | `## 하지 않는 것` · `## 방법` |
| D9 | 반영 | `## 의도` · `## 설계` 의 차례 — 틀린 정보를 먼저 고치고 겹치는 단언은 뒤에 지운다 |
| D10 | 반영 | AC7 — `.gitignore` 의 버그 |
| D11 | 반영 | `## 설계` 의 원칙 번호 · AC5 |
| D13 | 반영 | `## 의도` 의 재확인 · 처분표 머리 · AC10 |
| D14 | 반영 | `## 있는 것 검토` |
| D16 | 반영 | `## 의도` — 이 에픽이 첫 문서와 레포 규칙 영역이다 |
| D24 | 반영 | `## 의도` — 로드맵으로 나눠 진행하는 둘째 에픽이다 |
| D25 | 반영 | `## 설계` — 설계를 바꿔야 풀리는 것이 없어 물은 것이 없다 |
| D27 | 반영 | `## 설계` 의 차례 |
| D33 | 반영 | `## 목표` · AC10 |
| D35 | 반영 | `## 피할 것` — README 는 E2 가 먼저, E3 가 뒤에 고친다 |
| OQ1 | 반영 | `## 있는 것 검토` — 해결됨. D14 와 같다 |
| OQ2 | 반영 | `## 의도` — 해결됨. D16 과 같다 |
| OQ5 | 반영 | `## 설계` 의 원칙 번호 — 해결됨. D11 과 같다 |
| OQ6 | 반영 | `## 설계` — 해결됨. D5 · D25 와 같다 |
| OQ9 | 반영 | `## 설계` 의 차례 — 해결됨. D7 과 같다 |
| RC1 | 반영 | AC1 |
| RC18 | 반영 | AC2 |
| RC19 | 반영 | `## 설계` 의 원칙 번호 — 절 이름은 남기고 무엇을 적을지 말로 쓴다 |
| RC23 | 반영 | `## 설계` 의 테스트 — 이 에픽이 고치는 테스트에 선언을 더한다. 나머지는 테스트마다 맡은 에픽(E4–E7)이 OQ8 로 다룬다 |
| RC43 | 반영 | `## 있는 것 검토` — 끊긴 링크가 없어 검사기가 필요 없다 |
| RC60 | 반영 | `## 설계` 의 원칙 번호 |
| K1 | 반영 | `## 의도` 의 재확인 · 처분표 머리의 「고치기 직전에 다시 본다」 |
| K2 | 반영 | `## 상류 · 하류 연계` 의 앞선 결정 셋 |
| K8 | 반영 | `## 목표` · AC10 — 처분표를 이 에픽에서 다시 만들고, 고칠 때 함께 고친다 |
| K10 | 반영 | `## 피할 것` · AC5 |
| K23 | 반영 | `## 피할 것` · `## 상류 · 하류 연계` 의 E3 |
| S1 | 반영 | `## 의도` · `## 하지 않는 것` |
| S2 | 반영 | `## 설계` — D5 와 같다 |
| S3 | 반영 | AC7 — D10 과 같다 |
| S4 | 반영 | `## 설계` 의 원칙 번호 — D11 과 같다 |
| S6 | 반영 | `## 설계` 의 차례 — D7 과 같다 |
| S7 | 반영 | `## 의도` · AC10 — D13 과 같다 |
| S8 | 반영 | `## 있는 것 검토` |
| S10 | 반영 | `## 의도` — D16 과 같다 |
| S20 | 반영 | `## 의도` — D24 와 같다 |
| S22 | 반영 | `## 설계` 의 차례 — D27 과 같다 |
| S27 | 반영 | `## 설계` — D25 와 같다 |
| S30 | 반영 | `## 목표` · AC10 |
| S32 | 반영 | `## 피할 것` — D35 와 같다 |
| «lychee» | 반영 | `## 있는 것 검토` — 쓰지 않는다 |
| «remark-links» | 반영 | `## 있는 것 검토` — 쓰지 않는다 |
| «survey» | 반영 | AC1 · AC2 · AC5 |

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| project-init 을 말하는 줄 | 플러그인과 함께 지운다 | E3 |
| `docs/plugin-authoring.md` 의 고침 전부(AC5 · AC6 의 그 몫) | 열린 PR #536 이 같은 파일을 고친다. #536 머지 뒤 둘째 PR(#565)에서 끝났다 | E2 |
| `test_governance_no_capability_caps.sh` 가 원칙 번호에 기대지 않게 하고 `# guards:` 를 선언하는 것(AC8). 그때까지 spec-distill README 의 「Law 1」 줄은 번호를 걷지 않는다 | 열린 PR #536 이 같은 파일을 고친다. #536 머지 뒤 둘째 PR(#565)에서 끝났다 | E2 |
| `docs/removed-tests.md` 의 고침과 단언 지우기(AC9) | 설계 때 #527 과 #536 이 열려 있었고 단언 지우기는 사용자 승인도 기다렸다. 두 PR 의 머지와 사용자 승인(2026-12-25) 뒤 둘째 PR(#565 · `feature/stale-first-docs-tests`)에서 끝났다 | E2 |
| README 의 quality-gates 설명을 `marketplace.json` 의 새 문구에 다시 맞추는 것 | #527 이 그 문구를 바꾸고 README 는 고치지 않았다. 둘째 PR(#565)에서 끝났다 | E2 |
| `shared/tests/assert.sh` 머리가 `.gitignore` 의 `lib/` 규칙과 예외 줄을 말하는 것 | 이 PR 이 그 줄들을 없애 틀린 말이 된다(발견 23-RC15 는 「지금도 참」 이라고 적었다) | E5 |
| spec-distill README 의 「Law 1」 줄에서 번호를 걷는 것 | 번호에 기대던 테스트를 둘째 PR(#565)이 고친 뒤에만 걷을 수 있었다 | E6 |
| 55-RC11 — `docs/removed-tests.md` 의 다섯 줄이 「지금 지키는 것」 으로 드는 옛 seed 테스트 | 그 테스트를 지우는 PR 이 새 줄로 잇는다 | E6 |
| 처분표의 「… 뒤」 행과 `docs/removed-tests.md` 의 새 다섯 줄에 둘째 PR 의 번호를 채우는 것(AC10) | 번호는 PR 을 연 뒤에 나온다. 둘째 PR(#565)에서 채워 끝났다 | E2 |

## 지휘 기록

- 설계 준비를 E1 머지 전에 시작 — 2026-12-24 · 사용자 「그래」. 구현은 #525 머지 뒤.
- 짧은 설계를 채팅으로 보였고 사용자가 진행하라고 했다 — 2026-12-24 · 「그래」.
- spec 승인 · 2026-12-24 · 「승인 — 계획 담당자에게」
- 계획을 읽고 가름 — 2026-12-24 · 계획이 「설계에 없던 결정」 으로 적은 다섯은 모두 이 설계 안이다(낱말과 예시는 만드는 사람 몫 · 플러그인 설명은 `marketplace.json` 과 같은 문구 · 지울 단언은 표로 승인받음 · 테스트 안의 함수 정리). 범위와 AC 가 바뀌지 않아 묻지 않고 계획이 권한 Native 로 간다. 구현은 #525 머지 뒤.
- 2026-12-25 · #536 이 고치는 두 파일을 첫 PR 에서 뺐다 — 로드맵 D7(「열린 PR 의 파일만 기다린다」)을 적용한 리더의 답이고 새 사용자 답이 아니다. 예외로 E2 를 먼저 할지는 사용자에게 묻는다.
- 2026-12-25 · 사용자 · 둘째 PR 은 `docs/removed-tests.md` 를 #548 의 머지를 기다리지 않고 고친다
- 2026-12-26 · 리더 · `docs/removed-tests.md` 의 읽는 법에서 「합쳐진 차례로 쌓인다」 를 「줄은 날짜 차례가 아니다 — 새 줄은 파일 끝에 더한다」 로 바꿨다 — 머지 차례와 어긋난 줄이 이미 있어(#347 이 #350 앞, #396 이 #435 앞) 틀린 사실이었다. 차례를 믿지 말라는 뜻은 그대로다.
- 옮김 대조 — 2026-12-26 · 둘째 PR 의 첫 물음에서 어긋남 하나. 원문은 지울 행을 행마다 고를 수 있다고 했으나 리더가 세 묶음으로 좁혔고, 「2행과 3행을 남긴다」 는 리더가 만든 선택지였다. 고른 답 「다섯 행 모두 지운다」 의 뜻은 같게 전달됐다.
- 넘김 확인 · E2 · c4ed6ff1 · 둘째 PR #565(머지됨)
- 넘김 확인 · E2 · 8bd148e8 · 둘째 PR #565(머지됨)
- 넘김 확인 · E2 · d06cd748 · 둘째 PR #565(머지됨)
- 넘김 확인 · E2 · 08236855 · 둘째 PR #565(머지됨)
- 넘김 확인 · E2 · f593e5d5 · 둘째 PR #565(머지됨)

## 결정 기록

- 2026-12-24 · 사용자 · 있는 문장을 제자리에서 고친다. 문서를 새로 쓰거나 자동 검사를 더하지 않는다(「그래」).
- 2026-12-24 · 작성자 제안 · 커밋 제목의 50자 상한을 뺀다. 짧은 설계에서 알렸고 다른 말이 없었다.
- 2026-12-24 · 작성자 제안 · `.gitignore` 의 `.omx` · `.understand-anything/` 줄은 둔다. 재확인 보고는 지우자고 했다.
- D1.1 · r1 · adopt · 762cb484#r1.1 · "고친다 — 1.0.0 기준 유지 (Recommended)" — CHANGELOG 를 `version` 만 적으면 필수로 넓히는 것은 규칙을 바꾸는 일인데, 결정 기록에 없고 이 규칙을 재는 테스트는 1.0.0 미만이면 없어도 된다고 계속 말한다.
- docreview 계수 — spec-distill-59ec298a/2026-12-24-first-docs-cleanup-design-53503ebdb133fdfe r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-first-docs-cleanup-design-53503ebdb133fdfe r2: advice_new=3 · advice_repeat=0 · mc_preexisting_new=0

### Deferred to plan

| # | 항목 |
|---|---|
| 59f64459#r2.1 | 참고(component_relations) #상류--하류-연계 — 이 PR 이 끝나면 뒤의 두 에픽이 플러그인 README 의 원칙 번호를 걷을 수 있다고 넘기지만, 번호를 글자째 요구하는 테스트가 하나 더 남고 그 테스트와 남은 번호는 마무리 에픽(E9)의 몫이다. — 고치면: 넘기는 것을 이렇게 가른다. E6 에는 「Law 1 줄의 사실 문장 확인이 번호에 기대지 않는다」 를 넘긴다. E9 에는 처분표와 함께 「test_governance_no_capability_caps.sh 몫은 이 PR 이 풀었고, test_writer_trust_notice.sh 가 무는 한계 불릿 둘(P21 · P14)은 E9 에 남는다」 를 넘긴다. |
| e4dac513#r2.1 | 참고(ambiguity) #테스트 — 지울 「`CLAUDE.md` 에 옛 문구가 없다」 단언이 어느 것까지인지 설계와 처분표가 다르게 읽힌다. 같은 꼴의 단언 하나(모든 훅에 kill switch)가 처분표의 자리 목록에 없다. — 고치면: 지우는 단언을 문구로 적는다: 지출 승인 게이트 옛 구절 셋 · 「skill을 먼저 로드」 · 「모든 훅에 kill switch」. 마지막 것을 남길 생각이면 남긴다고 이유와 함께 적는다. 처분표 17-RC12 행의 자리도 같게 맞춘다. |
| d75beeb2#r2.1 | 참고(handoff_incomplete) #테스트 — 테스트에 지키는 파일 선언(`# guards:`)만 더하면 함께 돌리기로 한 선언 검사가 실패한다. 읽은 경로를 내는 `--emit-scanned` 갈래도 더해야 하는데 설계에 없다. — 고치면: 선언과 함께 `--emit-scanned` 갈래를 더한다고 적는다. 이 갈래는 이 테스트가 실제로 읽는 경로(규칙 문서 넷과 plugins 아래에서 읽는 파일)를 내고 종료 코드 0 으로 끝난다. 선언의 글롭마다 그 출력에서 하나 이상 맞아야 한다. |

세 건 모두 2026-12-24 에 위 절에 반영했다.

## 판정

### docs/superpowers/plans/2026-12-24-first-docs-cleanup.md

- Ruling: #536 과 겹치는 것을 알리고 순서와 상관없는 과제는 계속했다. 뒤에 리더 답으로 두 파일을 뺐다. 틀리면: 패치를 다시 맞춘다.
- Ruling: #536 이 먼저일 때의 패치는 HANDBOOK 을 선언과 `--emit-scanned` 에만 더한다. 단언은 #536 이 이미 더했다. 틀리면: 한 줄 손본다.
- Ruling: Task 4 의 커밋 제목에서 「저술 가이드」 를 뺐다. 그 파일이 커밋에 없다. 틀리면: 제목뿐이다.
- Ruling: README 의 uv 문장을 계획과 다르게 썼다(위 Important). 틀리면: README 한 문장이다.
- Ruling: 그 고침에 새 테스트를 만들지 않았다. 설계 D8 이 새 검사를 금한다. 틀리면: 같은 말이 다시 낡아도 모른다.

## 구현 대조 — docs/superpowers/plans/2026-12-24-first-docs-cleanup.md

- 구현 대조: 구현 대조: 경고 1개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 1개 · 받는 곳 없는 미룸 0개 · 받는 곳 검사 불가 0개 · 빠짐 0개
- 보고: AC 10개 중 구현됨 5 · 미룸 5 · 빠짐 0
