---
name: remove-project-init
type: design
created_at: 2026-12-24
source_intent: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E3.md
roadmap: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# project-init 제거 · Design

> project-init 플러그인을 통째로 지우고, 그 이름을 적은 첫 문서 · 공용 검사 · 테스트를 남는 두 플러그인에 맞춘다. 이미 설치한 사람에게는 마켓플레이스의 제거 기록으로 꺼진다.

## 의도

- 정비 로드맵의 셋째 에픽이다. 쓰지 않기로 한 플러그인이 설치본과 다른 플러그인의 글 · 테스트에 남지 않게 한다(S24).
- 조사 발견 46건을 `main` 의 `ca0f1c943`(2026-12-26)과 다시 견줬다. 43건은 그대로 있고, 3건은 이미 고쳐졌다(#515 가 둘 · #527 이 하나). 이 문서의 줄 번호는 모두 그 커밋의 것이다.
- 24건은 플러그인 안의 결함이라 지우면 함께 없어진다. 훅이 규칙에 어긋나는 브랜치 이름을 권하던 것(RC13)이 그 가운데 가장 크다.
- 플러그인만 지우면 공용 테스트 11개가 깨진다(2026-12-24 의 레포 사본에서 확인). 그래서 그 테스트를 함께 고친다. 아래 설계의 테스트 고침은 `ca0f1c943` 의 사본에 넣어 통과를 확인했다.

## 목표

- `plugins/` 에 quality-gates 와 spec-distill 만 남고, 첫 문서와 공용 검사가 그 둘만 말한다.
- project-init 을 설치했던 사람에게 「찾을 수 없다」 오류가 나지 않는다.
- 처분표의 모든 행이 고침 · 지움 · 닫음 · 넘김 가운데 하나로 끝난다. 표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/remove-project-init-result.md` 에 둔다.

## 하지 않는 것

- `docs/git-workflow/` 를 지우지 않는다. spec-distill 이 `branch-strategy.md` 를 브랜치 이름 규칙으로 읽는다.
- 훅이 하던 알림(브랜치 이름 · 커밋 꼴)을 대신할 것을 만들지 않는다.
- 새 검사 · 훅 · 설정을 만들지 않는다. 공용 테스트의 표 넷을 하나로 합치지도 않는다(24-RC30).
- spec-distill README 와 지휘 스크립트의 언급은 고치지 않는다. E6 · E7 의 몫이다.
- 지난 기록(`docs/superpowers` · `docs/archive` · CHANGELOG 와 `docs/removed-tests.md` 의 지난 줄)은 고치지 않는다.
- `tools/plain-language/` 는 고치지 않는다. 사용자가 2026-12-24 에 화면 글 로드맵 E7 에서 그 폴더를 통째로 지우기로 했다. 플러그인을 지운 사본에서 그 폴더를 그대로 두어도 `test_measure_output.py` 가 통과한다.
- `shared/python/devbrew-python.sh` 는 고치지 않는다. `DEVBREW_PYTHON_IGNORED` 의 확인은 승인된 설계(2026-12-09, Ruling 9)가 남기기로 했다.

## 피할 것

- 이름만 찾고 개수를 놓치는 것(K20). 「세 플러그인」 · `== 3` · 「아홉」 처럼 이름 없이 수로 적은 자리가 더 많다.
- 대상이 사라져 늘 통과하게 된 확인을 남기는 것. 대상을 지울 때 확인이 볼 것이 남는지 함께 본다.
- 설치한 사람의 설정에 없어진 이름이 남아 오류가 나는 것(K21).
- E2 · #495 · #527 이 고친 줄을 옛 글로 되돌리는 것. 셋 다 머지됐으므로 지금 `main` 의 글에서 고친다.

## 방법

| 방법 | 얻는 것 | 내주는 것 |
|---|---|---|
| **PR 하나 (고름)** | 플러그인 · 목록 · 테스트가 한 번에 맞는다. 전체 테스트와 품질 게이트가 한 번이다 | 지운 파일 32개와 고친 파일 스물 몇 개를 한 PR 에서 본다. 지운 파일은 훑고 넘어갈 수 있어 읽을 양은 적다 |
| PR 둘 — 제거 먼저, 공용 파일의 나머지 발견 나중 | 제거 PR 이 조금 작다 | 같은 파일(`check_invocation_surface.py` · `test_invocation_surface.sh` · `test_python_floor.sh`)을 두 번 고친다. 전체 테스트도 두 번이다. 나중 PR 에 남는 것은 한두 줄짜리 고침뿐이다 |
| PR 둘 — 이름과 수를 먼저 느슨하게, 제거 나중 | 두 PR 이 저마다 통과한다 | 개수 확인을 잠시 약하게 만든다. 그사이 다른 PR 이 어긋나도 잡지 못한다 |

사용자가 2026-12-25 에 첫째를 골랐다. 플러그인을 지우는 순간 공용 테스트가 함께 깨지므로, 제거와 테스트 고치기는 어느 방법에서도 떼어 놓을 수 없다. 2026-12-05 의 plugin-audit 제거도 PR 하나였다(PR #403).

## 설계

### 플러그인과 마켓플레이스

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| `plugins/project-init/` | 32파일 | 지운다. 밖에서 이 폴더를 가리키는 심볼릭 링크는 없다 |
| `.claude-plugin/marketplace.json` | 플러그인 항목 셋 | project-init 항목을 빼고 맨 위에 `"renames": {"project-init": null}` 을 더한다 |

설치한 사람에게는 이렇게 된다. 격리한 설정에 이 레포의 사본을 마켓플레이스로 넣고, project-init 을 설치한 뒤 제거한 판으로 갱신해 쟀다(Claude Code 2.1.358). 셋째 줄만 2026-12-24 에 시험 플러그인으로 쟀다.

- 마켓플레이스 사본이 갱신되면 켜진 목록에서 빠지고 훅과 skill 이 돌지 않는다. 오류는 나지 않는다.
- 플러그인 목록에는 꺼진 채 보이고, 받은 파일은 남는다. 사용자가 직접 제거할 수 있다.
- 항목만 빼고 `null` 을 적지 않으면 「not found in marketplace」 오류가 난다.
- 남은 파일까지 강제로 지우는 `forceRemoveDeletedPlugins` 는 적지 않는다(사용자 2026-12-25). 마켓플레이스 전체에 걸려, 앞으로 목록에서 빼는 플러그인도 모두 묻지 않고 제거하기 때문이다.

### 첫 문서

E2 는 머지됐고(#539 · #565) project-init 을 말하는 줄은 E3 몫으로 남겼다.

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| `CLAUDE.md:18` | 「project-init 훅이 브랜치 이름 · 커밋 꼴을 확인해 알린다」 | 줄을 지운다. 규칙은 바로 위 Branch · Commit 줄에 있다 |
| `README.md:35`(플러그인 표) · `:44`(Python 절) | project-init 행 · 「project-init 만 깔았으면 …」 문장 | 둘 다 지운다. 남는 두 플러그인에는 안내가 나가는 자리가 있다 |
| `docs/plugin-authoring.md:34` · `:164` | 본보기 줄 · skill 압축 확인의 project-init 줄 | 둘 다 지운다. 둘째 줄은 이 플러그인 하나만의 예외였다 |
| `docs/git-workflow/pr-process.md:81`(Server-Side Enforcement 첫 문단) | 「이 플러그인의 hook은 client-side 검증만 …」 | 이 레포에는 브랜치 이름이나 커밋 꼴을 막는 훅이 없고, 강제하려면 GitHub 의 브랜치 보호나 규칙 묶음에서 따로 설정한다고 적는다 |
| `shared/README.md:31` · `:32` · `:36`(`entry/` · `deps/` · `python/` 행) | 「세 플러그인」 | 「두 플러그인」 |

### 공용 검사

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| `shared/entry/check_invocation_surface.py:28` 의 진입 skill 표 | project-init 행이 있다 | 뺀다 |
| 같은 파일 `:32` 의 `USER_ONLY` 와 그것을 쓰는 축 F(`:194–201`) | `disable-model-invocation: true` 를 project-init 에만 허락하고, 거기 없으면 실패한다 | 허락할 대상이 없으므로 상수와 「없으면 실패」 갈래를 지운다. 이 값을 둔 진입 skill 은 모두 실패한다. 실패 글은 project-init 을 말하지 않는다 |
| 같은 파일 `:79` 의 검사 대상 접두 | 없는 폴더 `docs/philosophy/` 가 있다 | 뺀다. E5 의 둘째 PR 이 먼저 머지되면 이미 빠져 있다 |
| 같은 파일의 머리(`:2`)와 실패 글(`:339`) | 2026-10-09 설계의 §4 를 기준으로 든다 | 기준은 이 파일의 상수이고, 그 설계는 유래라고 적는다 |
| 같은 파일 `:71` 의 옛 이름 정규식 | `commands/project-init.md` 를 찾는다 | 그 조각을 뺀다 |

### 공용 테스트

수를 확인하는 자리는 이렇다.

| 확인 | 지금 | 고친 뒤 |
|---|---|---|
| `test_entry_dep_needs.sh:44` 의 `SKILL.md` 수 | 11 | 10. 라벨의 「열한 개」 도 「열 개」 로 고친다 |
| `test_switch_tables.sh:225` · `:257` 의 사전 검사 줄이 있는 진입 skill | 10 | 9. 라벨의 「열」 도 「아홉」 으로 고친다. `:297` 의 `nine == 9` 는 project-init 을 세지 않으므로 그대로 둔다 |
| 같은 파일 `:71` 의 플러그인 수 | 3 | 2. 라벨의 「셋이다」 도 「둘이다」 로 고친다 |
| 같은 파일 `:356` 의 은퇴 이름 하한 | 19 이상 | 15 이상. 제거한 뒤 실제 수는 16 이고, #567 이 먼저 머지되면 17 이다 |
| `test_python_floor.sh:559` · `:594` 의 훅 자리 | 3 | 2 |
| `test_governance_no_capability_caps.sh:203–207` 의 진입 검사 링크 · python 사본 | 3 · 3 | 2 · 2. 「두」 를 읽는 갈래를 더하고, 206행 라벨의 「셋이다」 도 「둘이다」 로 고친다 |

`test_skill_cost_class_place.sh:85` 의 하한(10 이상)은 고치지 않는다. 지금 11개이고 제거하면 10개다.

테스트마다 고치는 것은 이렇다.

| 테스트 | 고치는 것 |
|---|---|
| `test_check_deps.sh` · `test_entry_dep_needs.sh` · `test_skill_cost_class_place.sh` | 목록에서 project-init 행을 뺀다. `test_check_deps.sh:17` 의 「배포 지점 셋」 은 「둘」 로 고친다 |
| `test_entry_preflight.sh` | 목록에서 빼고, git 이 아닌 폴더의 견본을 spec-distill 로 바꾼다. 「세 표」 · 「세 배포 지점」 을 말하는 설명(36 · 51 · 54행)도 「두」 로 고친다 |
| `test_inline_python_isolated.sh` | 나란한 배열 셋(`EXEMPT_PATHS` · `EXEMPT_NEEDLES` · `EXEMPT_REASONS`)에서 project-init 의 두 칸씩을 뺀다. 확인은 그대로다 |
| `test_invocation_surface.sh` | 표에서 빼고, 모두 거짓이 되는 `user_only` 칸도 뺀다. 견본이 필요한 세 케이스(133 · 224 · 299행)를 남는 플러그인으로 바꾸고, `f1`(128행)이 기대하는 글을 새 실패 글에 맞춘다. `claude plugin validate --strict` 를 돌릴 목록을 spec-distill · quality-gates 로 한다(24-RC6). 둘 다 지금 경고 없이 통과한다. 따옴표 없는 훅 경로를 봐주던 예외(414–419행)도, 그것을 말하는 설명과 라벨(313–314 · 399–400 · 505행)도 걷는다. 441행의 단언은 그대로 두고, 라벨 「면제 밖 hooks 경고는 RED」 만 「hooks 경고는 RED」 로 고친다. 이때 「설명 없는 실패」 의 조건을 「면제 경고가 0개」 에서 「다른 문제가 하나도 나오지 않음」 으로 바꾸고, 그 글자를 기대하는 단언(436행)은 글만 새 실패 글에 맞춘다 |
| `test_python_floor.sh` | 목록에서 네 줄을 빼고 `plugins/quality-gates/hooks/session-progress-notice.py` 한 줄을 넣는다. 빠지는 훅이 `# guards:` 의 `plugins/**/*.py` 에 맞는 유일한 파일이라, 빼기만 하면 `test_guards_coverage_bidirectional.sh` 가 깨진다. 견본 이름(150 · 152 · 599 · 614행)을 quality-gates 의 훅으로 바꾸고, `C2` 의 빈 출력 확인은 뺀다(그 훅은 `SessionStart` 라 안내를 낸다). 따옴표 확인에서 project-init 을 건너뛰던 갈래(533행)를 지운다. 121행의 틀린 줄 번호(`review-diff.sh:388`)는 번호만 뺀다. 420행 주석의 「네 번째 플러그인」 은 「새 플러그인」 으로, 467행의 「호출 자리 셋」 은 「호출 자리 둘」 로 고친다 |
| `test_switch_tables.sh` | 3행 주석의 「끄기 변수 표(switches.md) 셋」 을 「둘」 로 고친다. 기대값 두 행(103–104)과 project-init 갈래(275행)를 뺀다. 98행 주석의 「은퇴 17 행」 은 15 로 고친다. #567 이 은퇴 행을 하나 더하므로, 그 뒤에는 18 을 16 으로 고친다 |
| `test_changelog_integrity.sh` | 건너뛴 판 표(148행)와 설명 두 곳(28–36 · 141–143행)에서 project-init 을 빼고 「둘」 을 「하나」 로 고친다. 39행의 「이 둘을」 은 「이 판을」 로 고친다. 두어도 통과하지만 볼 대상이 없는 줄이다 |
| `test_no_write_matcher_hooks_repo.sh` | 허용 도구에서 `EnterWorktree` 를 뺀다. 없는 `CLAUDE.md` 문구의 인용(42행)을 빼고 이유만 남긴다. 양성 대조 둘을 지우므로 머리의 「양의 짝을 다섯」 을 「셋」 으로 고치고 양성 대조 1 · 2 를 말하는 구절을 뺀다. 107–108행의 플러그인 셋도 둘로, 5행의 「네 번째 플러그인」 은 「새 플러그인」 으로 고친다 |
| `test_utf8_explicit.py` | 실제로 돌리는 `verdict.py` 에 맞춰 설명 두 곳(105 · 115행)을 고친다. 쓰지 않는 `import json` 과 project-init 테스트 경로를 뺀다 |
| `hookprobe` · `seamprobe` 의 `MEASUREMENT.md` | 훅을 말하는 문장에 「측정 당시」 를 붙인다 |

이 레포의 브랜치 규칙 문서를 지키던 확인 하나를 옮긴다.

- project-init 의 `test_branch_strategy_rebase_clause.sh` 는 끝에서 `docs/git-workflow/branch-strategy.md` 에 「`git rebase`는 절대 안 됨」 이 남아 있는지 본다. 사용자가 밝힌 선호다.
- 이 단언을 `test_governance_no_capability_caps.sh` 로 옮긴다. 이미 레포의 규칙 문서를 읽는 테스트다.
- 그 테스트는 읽는 파일을 선언(`# guards:`, 2행)과 목록(`--emit-scanned`, 28행)에 적는다(E2 가 더했다). 두 곳에 이 문서를 함께 적는다.
- `ca0f1c943` 의 사본에서 옮겨 봤다. 이 테스트와 `test_guards_coverage_bidirectional.sh` 가 통과했고, 문장을 지우거나 뒤집은 사본과 문서가 없는 사본에서는 옮긴 단언만 실패했다.

### 지우거나 줄이는 테스트

사용자가 2026-12-25 에 이 표의 13행을 승인했다. 그 뒤 줄 번호와 하한의 지금 값을 `ca0f1c943` 에 맞추고, 필요 없어진 하한 낮추기 하나(`test_skill_cost_class_place.sh:85`)를 뺐다. 지울 것은 더하지 않았다. 새로 지울 것이 나오면 표에 더하지 않고 사용자에게 묻는다. 판정의 번호는 `docs/testing.md` 「값 대비 비용」 의 줄이다. 「대상이 사라져 지움」 은 지키던 코드가 이 PR 에서 함께 없어지는 것이고, 첫째 줄(①)에 든다. 보안 확인은 첫째 줄로 지울 수 없지만, 보안 칸에 「있다」 로 적은 세 행은 지킬 코드가 남지 않는다. `P` 는 `plugins/project-init/tests` 다.

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `P/` 전체 — 파이썬 네 파일(`def test_` 122개. 아래 `ThisRepoBranchStrategyTest` 6개를 포함한 수다)과 셸 셋. 아래 두 행은 따로 | 대상이 사라져 지움 | 훅 · skill · 템플릿의 동작 | `test_no_write_matcher_hooks.sh` 는 `test_no_write_matcher_hooks_repo.sh` 가 더 넓게 본다(열어 봄). 나머지는 상대가 없다 | 있다 — `test_post_tool_use.py:252–338`(은퇴한 끄기 변수) · `462–505`(경로의 제어 문자) · `388–391`(브랜치 이름의 셸 특수 문자를 따옴표로 감쌈), `test_post_tool_use_branch.sh:291–313`(은퇴한 끄기 변수). 넷 다 함께 지울 훅만 지킨다 |
| `P/test_branch_strategy_rebase_clause.sh` 의 끝 단언 | ② 합침 | 이 레포 규칙 문서의 rebase 금지 원문 | 옮김 — `test_governance_no_capability_caps.sh` | 없다 |
| `P/test_post_tool_use.py` 의 `ThisRepoBranchStrategyTest` 6개 | 훅으로 재던 다섯은 대상이 사라져 지움. 문서의 구절 일곱과 표 한 줄을 보던 하나는 ④ | 이 레포의 정규식이 네 접두와 `conductor/…` 를 받는다. 상태 브랜치 절의 구절이 남아 있다 | `test_conductor_branch.py` · `test_leader_seat.py` 를 열어 봤다. 읽는 법은 지키지만 이 레포의 문서는 보지 않는다. **없음 — 받아들임.** 정규식이 어긋나면 spec-distill 이 브랜치를 만들 때 알린다 | 없다 |
| `test_invocation_surface.sh` 의 `docs/philosophy` 케이스(`i_pl4`) | ② 합침 | 문서 폴더에 남은 옛 이름을 잡는다 | 같은 파일의 `i_gw`(`docs/git-workflow/`)가 같은 갈래를 본다(열어 봄). E5 의 둘째 PR 도 이 케이스를 지운다 — 먼저 머지되면 여기서는 할 일이 없다 | 없다 |
| 같은 파일의 `f2` 와 「실제 F 반전」 | 대상이 사라져 지움 | 사용자 전용 진입 skill 에 `disable-model-invocation` 이 있다 | 상대 없음. 사용자 전용 진입 skill 이 하나도 남지 않는다. 반대쪽(`f1`)은 남긴다 | 없다 |
| 같은 파일의 따옴표 예외 단언 셋(442–444 · 447행) | ② 합침 — 「예외 경고만 있으면 통과」 를 「경고가 있으면 실패」 로 뒤집고, 예외의 범위를 좁히던 둘을 그 하나로 합침 | 봐주는 경고가 하나뿐이다 | 같은 파일의 경고 단언(열어 봄). 예외를 걷은 사본에서 훅 경로의 따옴표를 빼니 이 테스트와 `test_python_floor.sh` 가 1건씩 실패했다 | 없다 |
| `test_python_floor.sh` 의 「마지막 토큰이 훅 .py 다」 | ① | project-init 의 테스트가 마지막 토큰을 훅 파일로 읽던 것 | 상대 없음. 읽던 테스트가 함께 없어진다 | 없다 |
| 같은 파일 `C2` 의 「PostToolUse 는 출력이 비어 있다」 | ② 합침 | Python 이 없을 때 `SessionStart` 밖에서는 말하지 않는다 | 같은 파일의 `A8` 이 `SessionEnd` · `PostToolUse` 로 본다(열어 봄). `C2` 의 종료 코드 0 은 quality-gates 훅으로 바꿔 남긴다 | 없다 |
| `test_entry_preflight.sh` 의 `10b` | ① | 모듈로 불러와도 출력이 없다 | 상대 없음. 배포되는 코드로는 project-init 훅만 모듈로 불러 썼다. `test_switch_tables.sh` 와 이 테스트의 다른 자리도 모듈로 부르지만, 불러올 때 글자를 찍게 바꾼 사본에서 `test_switch_tables.sh` 는 그대로 통과했다 | 없다 |
| `test_switch_tables.sh` 의 project-init 기대값 두 행과 갈래 하나 | 대상이 사라져 지움 | project-init 의 은퇴한 끄기 변수 표 | 상대 없음. 표가 함께 없어진다 | 있다 — 103–104행. 지울 표만 지킨다 |
| 공용 테스트의 목록에 든 project-init 행 — `test_check_deps.sh:9 · 32` · `test_entry_dep_needs.sh:30 · 150` · `test_entry_preflight.sh:7 · 101` · `test_skill_cost_class_place.sh:89` · `test_inline_python_isolated.sh:198–199 · 208–209 · 218–219`(예외 목록) · `test_invocation_surface.sh:37 · 502` · `test_python_floor.sh:25 · 28 · 31 · 35` · `test_changelog_integrity.sh:148`. 이 제거로 낮추는 하한 — `test_switch_tables.sh:356`(19 → 15) | 대상이 사라져 지움 | 같은 확인을 project-init 의 파일에도 돌린다. 하한은 도출이 무너지지 않았는지 본다 | 상대 없음. 볼 파일이 함께 없어진다. 남는 두 플러그인의 행과 확인은 그대로다 | 있다 — `test_entry_preflight.sh:101–123`(은퇴한 통째 끄기 변수를 확인하는 반복)의 project-init 몫. 지울 플러그인의 변수만 지키고, 남는 두 플러그인의 반복은 그대로다 |
| `test_no_write_matcher_hooks_repo.sh` 의 양성 대조 1 | ② 합침 | `Bash` 에 걸린 훅은 위반이 아니다 | 같은 파일의 본 확인이 `seamprobe` 의 `Bash` 훅으로 본다. 사본에서 허용 목록의 `Bash` 를 바꾸니 실패했다 | 없다 |
| 같은 파일의 양성 대조 2 | ④ | CHANGELOG 에 은퇴한 훅의 이름이 남아 있다 | 상대 없음. 기록의 낱말일 뿐이고 본 확인은 CHANGELOG 를 읽지 않는다 | 없다 |

`docs/removed-tests.md` 끝에 더할 줄은 아홉이다.

| 줄 | 「지금 지키는 것」 |
|---|---|
| `P/` 전체(묶음 한 줄) | 없음 — 받아들임. 쓰기 도구에 걸린 훅은 `test_no_write_matcher_hooks_repo.sh` 가 본다 |
| `ThisRepoBranchStrategyTest` | 없음 — 받아들임 |
| `i_pl4` | 같은 파일의 `i_gw`. E5 의 둘째 PR 이 먼저 적었으면 뺀다 |
| `f2` 와 「실제 F 반전」 | 없음 — 받아들임 |
| `test_python_floor.sh` 의 마지막 토큰 | 없음 — 받아들임 |
| 같은 파일 `C2` 의 빈 출력 | 같은 파일의 `A8` |
| `test_entry_preflight.sh` 의 `10b` | 없음 — 받아들임 |
| 공용 테스트의 목록과 `test_switch_tables.sh` 에서 뺀 project-init 행(묶음 한 줄) | 없음 — 받아들임. 자리와 「은퇴한 통째 끄기 변수의 반복을 포함한다」 를 함께 적는다 |
| `test_no_write_matcher_hooks_repo.sh` 의 양성 대조 1 · 2 | 1 은 같은 파일의 본 확인, 2 는 없음 — 받아들임 |

옮겨 남는 rebase 단언, 더 센 확인 하나로 합친 따옴표 예외 단언 셋, 확인이 남는 하한 낮추기는 적지 않는다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `check_invocation_surface.py` 의 종료 코드와 위반 줄 | AC3 | 진입 skill 에 `disable-model-invocation: true` 를 넣음 · 표에 없는 skill · 옛 이름 · 못 잡음: 이름 없이 뜻으로만 가리킨 글 | `shared/tests/test_invocation_surface.sh` |
| 남는 두 플러그인의 `claude plugin validate --strict` | AC3 | 새 경고와 오류 · 못 잡음: CLI 가 없는 기계(건너뛰고 그렇게 알린다) | 같은 파일 |
| 훅 명령 자리의 수와 따옴표 | AC3 | 따옴표 없는 경로 · 늘거나 준 훅 자리 · 못 잡음: 훅의 동작 | `shared/tests/test_python_floor.sh` |
| 플러그인 · 진입 skill · 의존 · 끄기 변수의 표 | AC3 | 표와 파일의 수가 다름 · 못 잡음: 두 쪽이 함께 틀린 것 | `test_check_deps.sh` · `test_entry_dep_needs.sh` · `test_entry_preflight.sh` · `test_switch_tables.sh` · `test_skill_cost_class_place.sh` · `test_inline_python_isolated.sh` |
| `CLAUDE.md` 의 이름 | AC4 | 레포에서 사라진 이름을 적음 · 못 잡음: 다른 문서 | `shared/tests/test_charter_citations.sh` |
| `branch-strategy.md` 의 rebase 금지 문장 | AC5 | 문장을 지우거나 바꿈 · 못 잡음: 다른 자리에 어긋나는 문장을 더함 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` |
| 테스트가 읽는다고 선언한 파일과 실제 목록 | AC3 | 아무 파일도 덮지 않는 선언 · 선언 밖의 파일을 읽음 · 못 잡음: 선언이 없는 테스트 | `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`(고치지 않고 돌린다) |
| 훅이 쓰기 도구에 걸리지 않는다 | AC3 | 허용 목록 밖의 도구 이름 · 못 잡음: 훅 안의 동작 | `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh` |

설치한 사람에게 보이는 것(AC2)은 격리한 설정(`CLAUDE_CONFIG_DIR`)에서 손으로 한 번 확인한다. 이것을 늘 보는 테스트는 만들지 않는다.

`test_invocation_surface.sh` 의 일부는 작업 트리가 아니라 커밋된 상태를 읽는다. 고친 것을 커밋한 뒤 돌린다.

## 있는 것 검토

찾은 곳: 레포의 `docs/superpowers/specs/` 와 Claude Code 공식 문서(2026-12-24).

| 후보 | 쓰는 꼴 | 까닭 |
|---|---|---|
| 마켓플레이스의 `renames` | 그대로 쓴다 | 제거를 알리는 공식 방법이다([문서](https://code.claude.com/docs/en/plugins/host-marketplace#rename-or-remove-a-plugin)). 문서와 실측이 맞는다 |
| 마켓플레이스의 `forceRemoveDeletedPlugins` | 쓰지 않는다(사용자 2026-12-25) | 마켓플레이스 전체에 걸린다 |
| plugin-audit 제거 설계(2026-12-05, PR #403) | 참조를 가르는 법과 기록 꼴을 따른다 | 같은 일을 한 번 해 봤다 |

새로 들이는 의존도, 새로 만드는 장치도 없다.

## 상류 · 하류 연계

- **받는 것**
  - E1 — 판을 머지할 때 적는 순서(#525, 머지됨).
  - E2 — 번호에 기대지 않는 첫 문서와 그 테스트(#539 · #565, 머지됨). project-init 을 말하는 줄은 E3 에 남겼다.
  - E8 — 앞선 결정 하나(49-RC2: 03-RC4 의 질문을 남긴다). 플러그인이 없어져 대상이 사라진다.
- **걷기로 한 네 곳** — 2026-12-24 에 다시 봤다. 화면 글 E11(#517) · skill 크기 E2(#516) · 자원 정리 설계(그 문서의 결정 기록 B1)에서는 빠졌다. 압축 알림 훅(#515)은 이미 머지돼 project-init 설명서 세 줄과 `test_python_floor.sh` 의 예외 한 줄이 `main` 에 있고, 여기서 함께 지운다.
- **차례와 기다림** — E1 · E2 와 #495 · #524 · #527 은 모두 머지됐다. 열린 PR 의 파일과 겹치는 과제만 기다린다(2026-12-26 에 열린 #548 · #561 · #562 · #563 · #564 · #566 · #567 을 견줌). PR 이 하나이므로 머지는 마지막 과제가 끝난 뒤다.

| 차례 | 과제 | 기다리는 것 |
|---|---|---|
| 1 | 플러그인 · 마켓플레이스 · 공용 검사 · 공용 테스트(`test_switch_tables.sh` 는 빼고) · `CLAUDE.md:18`(남기면 `test_charter_citations.sh` 가 깨진다) | 없다 |
| 2 | 나머지 첫 문서 | 없다 |
| 3 | `test_switch_tables.sh` | #567 — 같은 기대값 표와 주석을 고친다. 그때까지 이 브랜치에서 이 테스트는 실패한다 |
| 4 | `docs/removed-tests.md` 에 줄 더하기 | #548 — 같은 파일 끝에 줄을 더한다 |

앞의 둘이 끝났는데 #548 이나 #567 이 열려 있으면 리더에게 알린다.

- **같은 파일을 고치지만 기다리지 않는 브랜치** — 둘 다 2026-12-26 에 PR 이 없다. 어느 쪽이 먼저 머지되어도 되고, 뒤에 머지하는 쪽이 `main` 을 합치며 맞춘다.

| 브랜치 | 겹치는 곳 | 그쪽이 먼저면 | 여기가 먼저면 그쪽에서 |
|---|---|---|---|
| E5 의 둘째 PR(`feature/stale-shared-engine-text`) | `check_invocation_surface.py` · `test_invocation_surface.sh` · `test_check_deps.sh` · `test_entry_dep_needs.sh` · `test_inline_python_isolated.sh` · `docs/removed-tests.md` | `docs/philosophy/` 접두와 `i_pl4` 는 이미 없으므로 건너뛰고, 그 기록 줄도 더하지 않는다. 그쪽이 더한 `# guards:` 와 `--emit-scanned` 는 남긴다. 목록이 `$PLUGINS` 와 `git ls-files` 에서 나와 project-init 이 저절로 빠진다 | 이미 없는 두 곳과 그 기록 줄을 뺀다. `test_check_deps.sh` 는 두 고침을 모두 남긴다 |
| 화면 로드맵의 `feature/herdr-required-entry` | `plugins/project-init/` 의 `CHANGELOG.md` · `README.md` · `dependencies.md`, `shared/README.md` 의 `deps/` 행, `test_check_deps.sh` · `test_invocation_surface.sh` | 플러그인 폴더는 그대로 지우고, 두 테스트에서 project-init 행을 뺀다 | 지운 파일의 충돌은 지운 쪽을 고르고, `deps/` 행은 「두 플러그인」 으로 적는다 |

- **판 올림** — 올리지 않는다.
  - 남는 두 플러그인은 `tests/` 만 바뀐다. `check_invocation_surface.py` 는 어느 플러그인에도 실리지 않는다.
  - `tools/release/merge_pr.py` 는 양쪽에 다 있는 플러그인만 세므로 지운 플러그인도 올릴 것으로 세지 않는다. `docs/git-workflow/pr-process.md` 대로 이 PR 에는 그 명령이 필요 없다. 부른다면 `--bump` 없이 부른다. 전체 테스트 앞의 `--sync` 는 그대로 돌린다.
  - 그사이 `main` 이 project-init 의 파일을 고치면 합칠 때 충돌한다. 지운 쪽을 고른다.
- **넘기는 것**
  - E6 — spec-distill `README.md` 의 세 줄(227 · 377 · 500). 08-RC7 · 54-RC14 는 의존 표에 project-init 행을 더하지 않고 닫는다. 29-RC6 을 고칠 때는 `test_switch_tables.sh` 의 기대값도 함께 고친다(50-RC11).
  - E7 — `conductor-state-branch.md:50` · `conductor_branch.py:318` · `leader_seat.py:308` · `test_leader_seat.py:488` 의 언급. `test_conductor_branch.py:202` 의 `test_same_verdict_as_the_project_init_hook` 은 훅이 없으면 늘 건너뛰므로 지운다.
  - E9 — 처분표.
  - 다른 로드맵의 리더 — 제거가 머지됐다는 한 줄.
- **이슈** — #266 의 10번과 #267 의 둘째 댓글 가운데 project-init 몫은 대상이 사라진다. E8 이 승인받은 이슈 처분 목록을 따라 이 PR 을 근거로 적는다.
- **같은 상태를 읽는 곳** — `docs/git-workflow/branch-strategy.md` 의 정규식을 읽는 것은 spec-distill 만 남는다. 기본 브랜치의 판을 읽는다. 문서가 없으면 확인 없이 만들고, 정규식을 읽지 못하면 만들지 않고 알린다. 이 에픽은 그 파일을 바꾸지 않는다.
- **되돌아오는 길** — 고치기 직전에 이름과 개수 말을 다시 찾는다. 로드맵의 E3 경로 예약에 없는 파일이 나오면 리더에게 알린다.
- **경로 예약** — 고칠 파일은 모두 로드맵 E3 의 경로 예약에 있다. 예약의 `shared/python/` 은 고치지 않는다.

## Acceptance Criteria

- **AC1** — `plugins/` 에 quality-gates 와 spec-distill 만 있다. `marketplace.json` 에 project-init 항목이 없고 `renames` 에 `null` 로 있다. `claude plugin validate .` 이 통과한다.
- **AC2** — 격리한 설정에 project-init 을 설치한 뒤 마켓플레이스를 갱신하면 켜진 목록에서 빠지고 오류가 나지 않는다.
- **AC3** — 고친 공용 테스트와 `test_guards_coverage_bidirectional.sh` 가 모두 통과한다. `claude plugin validate --strict` 가 남는 두 플러그인에서 예외 없이 통과한다. 진입 skill 에 `disable-model-invocation: true` 를 넣은 사본과 훅 경로의 따옴표를 뺀 사본에서는 실패한다.
- **AC4** — `project-init` 을 적은 산 파일은 `marketplace.json` 의 제거 기록 · 「측정 당시」 를 붙인 기록 · 옛 조사 기록의 경로를 인용한 세 자리(spec-distill 의 `research-claims.md:38` · `test_research_claims_contract.sh:112` · `test_stage_words.sh:115`) · E6 과 E7 에 넘긴 자리 · `tools/plain-language/` 의 `measure_output.py` 와 `test_measure_output.py` 뿐이다. 지난 기록(`docs/superpowers` · `docs/archive` · CHANGELOG · `docs/removed-tests.md`)은 세지 않는다. 「세 플러그인」 처럼 수로 적은 자리도 남는 수와 맞는다.
- **AC5** — `branch-strategy.md` 는 바뀌지 않는다. 그 문서에서 rebase 금지 문장을 지운 사본에서는 옮긴 확인이 실패한다. spec-distill 이 규칙을 읽는 테스트(`test_conductor_branch.py` · `test_leader_seat.py`)가 통과한다.
- **AC6** — quality-gates 와 spec-distill 의 `plugin.json` 판이 바뀌지 않고, 두 플러그인에서 바뀐 파일은 `tests/` 아래뿐이다.
- **AC7** — 지우거나 줄인 테스트는 승인받은 표에 있다. 옮기지 못하고 사라진 확인은 `docs/removed-tests.md` 에 한 줄이 있다.
- **AC8** — 처분표의 모든 행에 끝난 자리(PR 번호 · 닫은 이유 · 받은 에픽)가 있다.
- **AC9** — 플러그인을 지우기 직전에 `main` · 열린 PR · 도는 로드맵 · PR 없이 도는 브랜치에서 project-init 의 파일을 고치거나 부르는 곳을 다시 찾았다. `feature/herdr-required-entry` 말고 새로 나온 것이 있으면 멈추고 알린다.

## 만드는 사람에게 맡기는 것

- 커밋 나누기. 플러그인 지우기와 테스트 고치기를 다른 커밋으로 나누면 사이 커밋에서 테스트가 깨진다.
- 실패 글과 설명의 낱말.
- `docs/removed-tests.md` 에 더할 줄의 글.

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C3 | 반영 | `## 의도` — 로드맵 자체에서 끝났다. 이 에픽은 머리의 `roadmap` 이 가리키는 그 로드맵의 일이다 |
| D13 | 반영 | `## 의도` 의 재확인 · `## 상류 · 하류 연계` 의 앞선 결정 · AC9 |
| D27 | 반영 | `## 상류 · 하류 연계` 의 차례와 기다림 — 겹치는 일만 기다린다 |
| D28 | 반영 | `## 설계` 의 플러그인과 마켓플레이스 · AC1 |
| D31 | 반영 | `## 설계` 의 플러그인과 마켓플레이스 · AC1 · AC2 |
| D32 | 반영 | `## 상류 · 하류 연계` 의 걷기로 한 네 곳 — 두 로드맵에서 이미 빠졌다 |
| D33 | 반영 | `## 목표` · AC8 |
| D34 | 반영 | `## 상류 · 하류 연계` 의 걷기로 한 네 곳 · `## 설계` — `main` 에 이미 들어온 줄은 함께 지운다 |
| D35 | 반영 | `## 설계` 의 첫 문서 — 레포 `README.md` 는 E2 가 머지된 뒤에 고친다 |
| OQ2 | 반영 | `## 방법` — 해결됨. 영역별 에픽이고, 이 영역은 PR 하나다 |
| RC13 | 반영 | `## 의도` — 플러그인을 지워 닫는다 |
| K11 | 반영 | AC9 |
| K20 | 반영 | `## 피할 것` · AC4. `docs/git-workflow/` 는 남긴다 |
| K21 | 반영 | `## 피할 것` · AC2. 남은 파일을 강제로 지우지는 않는다 |
| K22 | 반영 | `## 상류 · 하류 연계` 의 걷기로 한 네 곳 — D32 · D34 와 같다 |
| S1 | 반영 | `## 하지 않는 것` — 새 검사를 만들지 않고 지난 기록을 고치지 않는다 |
| S7 | 반영 | `## 의도` 의 재확인 · AC9 — D13 과 같다 |
| S22 | 반영 | `## 상류 · 하류 연계` 의 차례와 기다림 — D27 과 같다 |
| S23 | 반영 | `## 의도` — S24 로 정해졌다 |
| S24 | 반영 | `## 의도` · AC1 — D28 과 같다 |
| S28 | 반영 | AC1 · AC2 — D31 과 같다 |
| S29 | 반영 | `## 상류 · 하류 연계` 의 걷기로 한 네 곳 — D32 와 같다 |
| S30 | 반영 | `## 목표` · AC8 — D33 과 같다 |
| S31 | 반영 | `## 상류 · 하류 연계` 의 걷기로 한 네 곳 — D34 와 같다 |
| S32 | 반영 | `## 설계` 의 첫 문서 — D35 와 같다 |
| «survey» | 반영 | `## 의도` — 브랜치 이름 알림은 RC13 과 같다. 끄기 변수 질문 줄은 여기서 다루지 않는다 — 정비 E9 의 몫이다 |

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| spec-distill README 의 project-init 언급 셋 | 앞단 에픽이 같은 문단을 고친다 | E6 |
| 지휘 문서와 스크립트의 언급 넷 · 늘 건너뛰게 되는 테스트 하나 | 지휘 에픽의 파일이다 | E7 |
| AC8 — 처분표의 끝난 자리에 적을 PR 번호 | PR 을 열어야 번호가 나온다. 연 뒤 리더가 채운다 | E3 |

## 지휘 기록

- spec 승인 · 2026-12-26 · 「그래」

## 결정 기록

- 2026-12-25 · 사용자 · 이미 설치한 사람에게 남는 파일은 강제로 지우지 않는다(「강제로 지우지 않는다 (Recommended)」).
- 2026-12-25 · 사용자 · PR 을 하나로 하고, 지우거나 줄이는 테스트 표 13행을 승인한다(「PR 하나, 표대로 승인 (Recommended)」).
- docreview 계수 — spec-distill-59ec298a/2026-12-24-remove-project-init-design-7ec4fd6defc3e691 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-remove-project-init-design-7ec4fd6defc3e691 r2: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0

### Deferred to plan

| # | 항목 |
|---|---|
| 73743bb0#r2.1 | 참고(ambiguity) #공용-테스트 — 훅 호출 자리의 수를 3에서 2로 바꾸는 행이 기대값만 말하고, 같은 줄의 「3건」 라벨 둘은 고치라고 적지 않았다. 옆 행들은 라벨까지 적어 두어, 이 행만 라벨을 그대로 두라는 뜻으로 읽힐 수 있다. — 고치면: 그 행의 고친 뒤 칸을 「2. 두 라벨의 「3건」 도 「2건」 으로 고친다」 로 적는다. |
