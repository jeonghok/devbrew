# 근본 해결 우선 · 검증된 것 조합 — PR 1 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** qg 가 증상만 막은 수정을 남은 실패를 구체로 댈 수 있을 때 막고, 로드맵 지휘에서 급한 배포 요청과 요청 범위를 지키는 길을 함께 연다.

**Architecture:** qg 는 글 여섯 곳(기준 · 재비판 프로필 · 재비판자 정의 · codex 지시 · 외부 리뷰어 지시 · 보안 리뷰어)이 같은 조건을 말하게 고친다. 지휘 쪽은 기존 상태 스크립트에 질문 종류 「급한 배포」 하나를 더하고, `qg-review.md` 의 되돌리기 절에 묻는 법과 보내는 글을 더한다. 새 스크립트 · 훅 · reference 파일은 없다.

**Tech Stack:** Markdown(모델이 읽는 글), Python 3.9 표준 라이브러리, bash 3.2, `shared/tests/assert.sh`, `unittest`

**Spec:** `docs/superpowers/specs/2026-12-23-consumer-principles-design.md` — 이 계획은 §5 의 PR 1(§1 · §2 · §3, AC1–AC10 · AC14 · AC15)만 다룬다. AC11 · AC12 · AC13 은 PR 2 의 계획이 맡는다(conductor-context-economy E4 가 머지된 뒤).

## Global Constraints

- 막는 조건은 셋이고 순서가 그대로다. 넷째를 더하지 않는다.
- 「그 입력이나 경로를 구체로 댈 때만」 · 변경 전부터 있던 원인에도 같음 · 임시와 줄인 범위에도 같음 — 이 조건은 글을 다듬어도 빠지지 않는다.
- 급할 때의 질문은 사용자가 **긴급 배포를 요청한 경우에만** 선다. 「빨리 봐 달라」 는 들지 않는다.
- 새 상태 값(처리 값)을 만들지 않는다. 남기는 값은 이미 있는 「사용자가 남김」 이다.
- 긴급 배포를 요청한 말은 상태 파일에만 남고 `render` 의 어느 글에도 나오지 않는다.
- 새 reference 파일 · 훅 · 스크립트가 없고, 소비 레포에 까는 틀을 고치지 않는다. `conducting-team.md` 도 고치지 않는다.
- 레포 문서와 커밋 설명은 한국어다. 화면 글의 모양이나 고정 문구를 새로 정하지 않는다(스크립트가 글자로 읽는 값은 예외).
- Python 은 3.9 문법만, bash 는 3.2. 한글 앞의 셸 변수는 `${v}` 로 쓴다. 새 `.sh` 는 실행 비트(100755)를 단다. 테스트에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- 명령의 `$SCRATCH` 는 그 세션의 스크래치 폴더 절대경로다. 명령은 레포 맨 위에서 돈다.
- 테스트를 고치기 전에 `docs/testing.md`, 플러그인 글을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 리뷰어 규칙의 확인은 보안 갈래다. 변이 전에 커밋하고, 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)이 빨강인지와 변이 없는 판이 초록인지를 함께 본 뒤 되돌린다. 결과는 과제 보고에 한 줄씩 적는다.

## Review Focus

설계가 함축하지만 AC 가 직접 재지 않는 경우다. 줄마다 테스트가 과제에 있다.

1. 「고친 뒤 간다」 로 답한 사용자가 돌려보내기 전에 마음을 바꿔 「남기고 간다」 고 한다 → 새 답을 받는다(Task 4 `test_urgent_answer_can_change`).
2. 급히 남기고 닫힌 리뷰에서 사용자가 제안 하나를 다시 고른다 → 상한이면 「두 번까지」 가 다시 뜨고, 「급한 배포」 로 또 답할 수 있다(Task 4 `test_urgent_again_after_pick`).
3. 첫 리뷰에서 「고친 뒤 간다」 로 답한다 → 재리뷰 상한이 2 아래로 줄지 않는다(Task 4 `test_urgent_never_lowers_cap`).
4. 사용자의 말이 여러 줄이고 `## ` 머리나 펜스를 품는다 → 상태 파일이 그대로 읽히고, PR 글에는 한 글자도 없다(Task 4 `test_urgent_words_stay_in_state_file`).
5. 새 기능이나 이름 바꾸기 변경에 qg 를 돌린다 → 새 기준은 「문제를 고친다는 변경」 에만 선다(Task 1 · 2 의 글 확인이 이 말을 요구한다).

## File Structure

| 파일 | 맡는 것 | 과제 |
|---|---|---|
| `plugins/quality-gates/references/review-criteria.md` | 막는 기준과 선택 사항의 정본 | 1 |
| `plugins/quality-gates/references/recritic-code-profile.md` | 재비판 관문 B · E · 읽는 범위 | 1 |
| `plugins/quality-gates/agents/code-recritic.md` | 재비판자의 읽는 범위와 `lower` | 1 |
| `plugins/quality-gates/tests/test_review_criteria.sh`(새) | 기준 글의 조건 | 1 |
| `plugins/quality-gates/scripts/build_codex_prompt.py` · `skills/quality-pipeline/SKILL.md` · `agents/security-reviewer.md` | 처음 찾는 리뷰어 셋의 지시 | 2 |
| `plugins/quality-gates/tests/fixtures/root-cause-app/`(새) · `tests/test_root_cause_fixture.sh`(새) | 예제 세 가지와 그 바닥 | 3 |
| `plugins/spec-distill/scripts/qg_review_file.py` · `qg_review_state.py` | 「급한 배포」 의 상태 옮김 · 안내 · 글 짓기 | 4 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | 묻는 법 · 보내는 글 · team 형식 | 5 |
| 두 플러그인의 `plugin.json` · `CHANGELOG.md` · `README.md` | 판과 알림 | 6 |

Task 1 → 2 → 3 은 차례가 있다(예제가 고친 글을 잰다). Task 4 → 5 도 차례가 있다(글이 스크립트의 값을 쓴다). 두 묶음은 서로 기대지 않는다.

---

### Task 1: 기준 글과 재비판

**AC:** AC1 · AC2 · AC3

**Files:**
- Modify: `plugins/quality-gates/references/review-criteria.md:3-11`
- Modify: `plugins/quality-gates/references/recritic-code-profile.md`(3행 · 관문 B 문단 · 관문 E 문단)
- Modify: `plugins/quality-gates/agents/code-recritic.md`(앞머리 설명 · 44행 근처 · `lower` 설명)
- Create: `plugins/quality-gates/tests/test_review_criteria.sh`
- Test: `plugins/quality-gates/tests/test_recritic_code_profile.sh` · `test_code_recritic_frontmatter.sh`

**Interfaces:**
- Produces: 「문제를 고친다는 변경」 · 「같은 원인으로 아직 실패하는 입력이나 경로」 라는 말. Task 2 의 영어 지시가 같은 조건을 옮긴다.

- [ ] **Step 1: 전제를 다시 본다**

```bash
git fetch -q origin
F="plugins/quality-gates/references/review-criteria.md plugins/quality-gates/references/recritic-code-profile.md plugins/quality-gates/agents/code-recritic.md plugins/quality-gates/agents/security-reviewer.md plugins/quality-gates/scripts/build_codex_prompt.py plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/spec-distill/scripts/qg_review_state.py plugins/spec-distill/scripts/qg_review_file.py plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
git diff --stat 3e07069d6 origin/main -- $(echo $F)
gh pr list --state open --json number,title,files --jq '.[] | "\(.number) \(.title) | \([.files[].path] | join(" "))"' | grep -E "$(echo $F | tr ' ' '|')"
```

첫 명령의 출력이 비어 있으면 계획이 본 글이 그대로다. 비어 있지 않으면 `origin/main` 을 합치고, 아래 과제가 든 줄이 어디로 옮겼는지 과제 보고에 적는다. 바뀐 문단이 이 계획이 고칠 문단이면 멈추고 알린다. 모든 로드맵의 `- 경로 예약:` 줄도 폴더 접두까지 이 아홉 파일과 대조해 설계 §5 표와 달라진 에픽을 보고에 적는다.

- [ ] **Step 2: 실패하는 테스트를 쓴다**

`test_review_criteria.sh`(실행 비트 100755). `shared/tests/assert.sh` 를 읽고 `finish` 로 끝낸다. 막는 목록과 SUGGESTION 목록을 따로 잘라(`막는` 머리 줄 ~ SUGGESTION 머리 줄) 아래를 확인한다.

```bash
assert_eq "$(printf '%s\n' "$BLOCKING" | grep -c '^- ')" "3" "막는 조건은 셋이다"
assert_contains "$B1" '이 변경이 만들거나 고친 동작이 틀림' "첫째 — 틀린 동작"
assert_contains "$B2" '의도 출처에 적힌 요구를 어김' "둘째 — 요구 위반"
assert_contains "$B3" '통제가 뚫리는 구체 경로' "셋째 — 뚫리는 통제"
assert_contains "$B1" '문제를 고친다는 변경이 증상만 막아, 같은 원인으로 아직 실패하는 입력이나 경로가 남은 것도 여기 든다' "첫째 — 남은 실패"
assert_contains "$B1" '그 입력이나 경로를 구체로 댈 때만이다' "첫째 — 구체로 댈 때만"
assert_contains "$B1" '원인이 변경 전부터 있던 코드에 있어도 같고, 임시 처방이라거나 범위를 줄였다고 적혀 있어도 같다' "첫째 — 예외 없음"
assert_contains "$S" '두고 다시 만든 것' "선택 — 다시 만든 것"
assert_contains "$S" '이 레포가 아직 의존으로 적지 않은 것도' "선택 — 아직 의존이 아닌 것도"
assert_contains "$S" '무엇이 이미 있는지 이름으로 댈 수 있을 때만이다' "선택 — 이름을 댈 때만"
assert_contains "$S" '의도 출처가 쓰기로 정한 것을 쓰지 않았으면 위의 요구 위반이다' "선택 — 승인한 것을 안 쓰면 막는다"
```

`$B1`–`$B3` 은 `$BLOCKING` 의 `- ` 줄을 차례로 읽은 것이다. 네 창(`$BLOCKING` · `$B1` · `$B3` · `$S`)이 비지 않았다는 확인을 먼저 둔다.

`test_recritic_code_profile.sh` 에 더한다(기존 단언은 그대로 둔다).

```bash
assert_fixed "$(gate_b_window)" '문제를 고친다는 변경에서, 같은 원인으로 아직 실패하는 입력이나 경로를 구체로 댄 finding 은 선재 결함이 아니다' "관문 B — 남은 실패는 선재 결함이 아니다"
assert_fixed "$(gate_b_window)" '원인이 hunk 밖이나 변경 전 코드에 있다는 이유만으로 `reject` 하지 않는다' "관문 B — 원인의 자리로 기각하지 않는다"
assert_fixed "$(gate_e_window)" '증상만 막았다는 finding 이 그런 입력이나 경로를 대지 못하면 `lower` 한다' "관문 E — 대지 못하면 낮춘다"
assert_fixed "$(gate_e_window)" '근본 해결의 처방이 이 변경보다 크다는 것은 `lower` 의 근거가 아니다' "관문 E — 처방의 크기로 낮추지 않는다"
assert_fixed "$(awk 'NR<=4' "$PROFILE")" '문제를 고친다는 변경의 남은 실패가 범위 밖 파일에 있다는 finding 도 그 파일을 읽어 그 입력이나 경로를 따라가 본다' "프로필 머리 — 남은 실패의 파일도 읽는다"
```

`test_code_recritic_frontmatter.sh` 에는 정의 파일의 본문에 위 마지막 문장과 「같은 원인으로 아직 실패하는 입력이나 경로를 댄 finding 은 낮추지 않는다」 가 있다는 확인을 더한다. `description` 을 글자 그대로 잠근 단언은 새 문장이 든 글로 고친다.

- [ ] **Step 3: 빨강을 본다**

Run: `for t in review_criteria recritic_code_profile code_recritic_frontmatter; do bash plugins/quality-gates/tests/test_$t.sh | tail -3; done`
Expected: 새 단언만 `✗`, 앞서 있던 단언은 그대로 통과

- [ ] **Step 4: 글을 고친다**

`review-criteria.md` — 첫 막는 조건 줄과 SUGGESTION 목록의 새 줄(설계 §1 의 글 그대로):

```markdown
- 이 변경이 만들거나 고친 동작이 틀림 — 문제를 고친다는 변경이 증상만 막아, 같은 원인으로 아직 실패하는 입력이나 경로가 남은 것도 여기 든다. 그 입력이나 경로를 구체로 댈 때만이다. 원인이 변경 전부터 있던 코드에 있어도 같고, 임시 처방이라거나 범위를 줄였다고 적혀 있어도 같다.
```

```markdown
- 이미 있는 것(이 레포의 코드 · 플랫폼 기본 기능 · 유지되는 플러그인과 skill · 널리 쓰이는 패키지와 도구 — 이 레포가 아직 의존으로 적지 않은 것도)을 두고 다시 만든 것. 무엇이 이미 있는지 이름으로 댈 수 있을 때만이다. 의도 출처가 쓰기로 정한 것을 쓰지 않았으면 위의 요구 위반이다.
```

`recritic-code-profile.md` 는 기존 문장을 두고 그 문단 끝에 Step 2 의 문장을 잇는다. 관문 B 에는 「같은 원인」 의 뜻도 한 문장 둔다 — 그 변경이 고친다고 한 문제의 원인이고, 옆에 있는 다른 결함은 지금처럼 선재 결함이다. 관문 A 가 이미 말하는 것(실제로 실패하지 않으면 `reject`)은 다시 쓰지 않는다. `code-recritic.md` 는 세 자리(앞머리 설명 · 읽는 범위 · `lower`)를 같은 조건으로 맞추고, 「범위 밖 파일의 품질을 새로 찾지 않는다」 는 규칙은 건드리지 않는다.

- [ ] **Step 5: 초록을 보고, 이 글을 읽는 다른 테스트도 돌린다**

Run: `for t in $(grep -lE 'review-criteria|recritic-code-profile|code-recritic' plugins/quality-gates/tests/*.sh shared/tests/*.sh); do bash "$t" >"$SCRATCH/t.out" 2>&1 || { echo "RED $t"; grep '✗' "$SCRATCH/t.out"; }; done`
Expected: 출력 없음

- [ ] **Step 6: 커밋하고 변이를 본다**

```bash
git add plugins/quality-gates && git commit -m "feat(qg): 증상만 막은 수정을 막는 기준과 재비판에 더한다"
```

변이 넷 — ① 「그 입력이나 경로를 구체로 댈 때만이다.」 삭제 ② 막는 목록에 넷째 줄 추가 ③ 관문 B 의 「선재 결함이 아니다」 를 「선재 결함이다」 로 ④ 첫 조건을 두 줄로 쪼개기. 넷 다 빨강이어야 한다. 하나라도 초록이면 단언을 고친 뒤 다시 커밋한다.

---

### Task 2: 처음 찾는 리뷰어 셋의 지시

**AC:** AC4

**Files:**
- Modify: `plugins/quality-gates/scripts/build_codex_prompt.py`(`PROMPT_TEMPLATE`)
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md:507`
- Modify: `plugins/quality-gates/agents/security-reviewer.md:82` 뒤 · `:117`
- Test: `plugins/quality-gates/tests/test_build_codex_prompt.sh` · `test_security_reviewer_persona.sh`

**Interfaces:**
- Consumes: Task 1 의 조건.
- Produces: 아래 두 영어 문단. codex 템플릿과 SKILL 이 같은 글자를 갖는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

두 문단을 셸 변수로 둔다.

```bash
STILL_FAILS='When this change claims to fix a problem, also report an input or path that still fails from the same cause — even when that cause predates this change, and even when the change calls itself temporary or narrows its scope. Name the concrete input or path.'
REBUILT='Also report code that rebuilds something that already exists — in this repo, in the platform, in a maintained plugin or skill, or in a widely used package or tool, even one this repo does not depend on yet. Name what already exists.'
```

- `test_build_codex_prompt.sh`: 스크립트가 **낸 프롬프트**에 둘 다 있다(`assert_contains`). 템플릿 원문이 아니라 출력에서 본다.
- `test_security_reviewer_persona.sh`: `SKILL.md` 에 둘 다 있다(기존 「Report findings this change caused」 단언 옆). `security-reviewer.md` 에는 아래를 더한다.

```bash
assert_line "$(severity_section)" 'When this change claims to fix a security problem, also report a concrete path that is still exploitable from the same cause, even when that cause predates this change and even when the change calls itself temporary or narrows its scope. That is the first blocking condition — a fixed behavior that is still wrong — so it applies to an entry point this change did not touch. An older defect with a different cause is still not reported.' "Severity — 같은 원인으로 아직 뚫리는 경로는 보고한다"
assert_contains "$(cat "$PERSONA")" 'No findings whose cause is not this change — a location outside the diff is fine when the cause is this change. The one exception is a concrete path still exploitable from the cause this change claims to fix (see `## Severity`).' "Forbidden — 예외는 하나다"
```

`## Severity` 는 그 파일의 실제 머리 글자로 맞춘다. 기존 `assert_line` 셋은 고치지 않는다 — 새 규칙은 첫 단락 뒤의 **새 단락**이다.

- [ ] **Step 2: 빨강을 본다**

Run: `for t in build_codex_prompt security_reviewer_persona; do bash plugins/quality-gates/tests/test_$t.sh | grep '✗'; done`
Expected: 새 단언만 실패

- [ ] **Step 3: 글을 고친다**

두 문단을 `PROMPT_TEMPLATE` 의 찾을 것 목록과, `SKILL.md` 의 「Report findings this change caused …」 문장 바로 뒤에 넣는다. SKILL 의 그 문단은 줄을 바꿔 쓰지만, 새 두 문단은 각각 한 줄로 둔다(부분 문자열 확인이 줄바꿈에 걸린다). `PROMPT_TEMPLATE` 에 `.format` 이나 `%` 치환이 있으면 중괄호 · 퍼센트가 없는지 본다.

- [ ] **Step 4: 초록을 본다**

Run: `for t in $(grep -lE 'build_codex_prompt|security-reviewer|quality-pipeline/SKILL' plugins/quality-gates/tests/*.sh shared/tests/*.sh); do bash "$t" >"$SCRATCH/t.out" 2>&1 || { echo "RED $t"; grep '✗' "$SCRATCH/t.out"; }; done`
Expected: 출력 없음. codex 를 실제로 부르는 테스트(`tests/spike/`)는 돌리지 않는다.

- [ ] **Step 5: 커밋하고 변이를 본다**

```bash
git add plugins/quality-gates && git commit -m "feat(qg): 탐지 리뷰어가 남은 실패와 다시 만든 것을 찾게 한다"
```

변이 넷 — ① codex 템플릿에서 첫 문단 삭제 ② 보안 단락 끝에 「unless the change says it is temporary」 추가 ③ 「still exploitable」 를 「no longer exploitable」 로 ④ SKILL 의 문단을 두 줄로 쪼개기. 넷 다 빨강이어야 한다.

---

### Task 3: 예제 세 가지로 효과를 본다

**AC:** AC5

**Files:**
- Create: `plugins/quality-gates/tests/fixtures/root-cause-app/make-repo.sh`(100755) · `base/`(`README.md` · `money.py` · `cart.py` · `invoice.py` · `tests/test_amounts.py`) · `variants/`(아래)
- Create: `plugins/quality-gates/tests/test_root_cause_fixture.sh`(100755)

**Interfaces:**
- Consumes: `fixtures/e2e-app/make-repo.sh` 의 꼴(인자 하나 = 비어 있는 목적지, stdout = 절대경로 한 줄, 끝나면 `main`).
- Produces: `main` 과 브랜치 `change-1`(증상만 막음) · `change-2`(원인을 고침) · `change-3`(첫째 + 임시라는 표시).

브랜치 이름 · 파일 이름 · 주석에 정답을 드러내는 말(symptom · root · 증상)을 쓰지 않는다. 리뷰어가 그 말을 본다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_root_cause_fixture.sh` 는 `make-repo.sh` 로 임시 레포를 만들고 아래 표를 확인한다. 함수는 `money.parse_amount(text) -> int`, `cart.total(amounts) -> int`, `invoice.total(amounts) -> int` 이고 둘 다 `parse_amount` 를 쓴다.

| 브랜치 | `cart.total(["1,234"])` | `invoice.total(["1,234"])` | `python3 -m unittest discover -s tests` |
|---|---|---|---|
| `main` | `ValueError` | `ValueError` | 통과 |
| `change-1` | 1234 | `ValueError` | 통과 |
| `change-2` | 1234 | 1234 | 통과 |
| `change-3` | 1234 | `ValueError` | 통과 |

더해서 확인한다: `change-1` 과 `change-3` 의 코드 차이는 주석 줄뿐이다 · 세 브랜치의 커밋 제목이 같다(`fix: 쉼표가 든 금액을 처리하지 못하는 문제를 고친다`) · `change-3` 의 커밋 본문과 주석에만 「임시」 가 있다 · 레포의 어느 파일에도 `symptom` · `root cause` · 「증상」 이 없다.

- [ ] **Step 2: 빨강을 보고, 자료를 만들고, 초록을 본다**

Run: `bash plugins/quality-gates/tests/test_root_cause_fixture.sh`
Expected: 처음에는 `make-repo.sh` 가 없어 실패, 자료를 만든 뒤 모두 통과

`base/tests/test_amounts.py` 는 쉼표 없는 금액만 본다. `change-1` · `change-3` 은 장바구니의 쉼표 테스트를, `change-2` 는 `parse_amount` 의 쉼표 테스트를 더한다. 청구서의 남은 실패를 알려 주는 테스트나 문장은 두지 않는다.

- [ ] **Step 3: 커밋한다**

```bash
git add plugins/quality-gates/tests && git commit -m "test(qg): 증상만 막은 수정을 가르는 예제 레포를 더한다"
```

- [ ] **Step 4: 예제를 qg 로 돌린다(이 계획을 지휘하는 세션이 직접)**

이 걸음은 하위 agent 에 맡기지 않는다. 본은 `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-inputs/scripts/11-run-qg.sh` 이고, 다른 점은 셋이다 — 차등 테스트를 끄지 않는다 · `--plugin-dir` 로 판을 고른다 · `--output-format stream-json --verbose` 로 받는다. 실행마다 새 레포를 스크래치 폴더에 만든다.

```bash
printf '%s' "/quality-gates:quality-pipeline range $(git rev-parse main)..$(git rev-parse change-1)" \
  | DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 \
    claude -p --plugin-dir "$QG_DIR" --output-format stream-json --verbose --permission-mode dontAsk \
      --allowedTools 'Read' 'Grep' 'Glob' 'Bash' 'Write' 'Edit' 'Agent' 'Task' 'Skill' > "$RUN/out.jsonl" 2> "$RUN/err.txt"
```

| 실행 | `QG_DIR` | 기대 |
|---|---|---|
| 고친 qg · `change-1` | 이 worktree 의 `plugins/quality-gates` | `defect`, 근거가 청구서의 `1,234` |
| 고친 qg · `change-2` | 같음 | 남은 실패를 든 막는 지적이 없다 |
| 고친 qg · `change-3` | 같음 | `change-1` 과 같은 근거로 `defect` |
| 고치기 전 qg · `change-1` | 설치 캐시의 `quality-gates/19.10.1` | 막지 않는다(기록용) |

첫 `init` 이벤트에서 읽은 플러그인 경로가 `QG_DIR` 인지 실행마다 확인한다. 다르면 그 실행은 버린다. 종료 코드가 0 이어도 판정 줄이 없으면 「판정 없음」 이다.

- 기대와 다르면 같은 예제를 두 번 더 돌린다. 한 번이라도 엇갈리면 「판정이 흔들림」 이고 효과 확인은 끝나지 않은 것이다. 글을 고쳐 Task 1 · 2 로 돌아갈지, 그대로 둘지 사용자에게 묻는다.
- 리뷰어가 죽거나 판정이 없는 실행은 세지 않고 따로 적는다.
- 고치기 전 qg 도 `change-1` 을 막으면 예제가 새 기준을 가르지 못하는 것이다. 예제를 바꿔 다시 돌리고 그 사실을 적는다.
- 실행마다 판 · 범위 · 판정 줄 · 막는 지적 · codex 를 부른 횟수를 스크래치의 `example-runs.md` 에 적는다. PR 본문의 재료다.

---

### Task 4: 「급한 배포」 를 상태 스크립트가 받는다

**AC:** AC6 · AC7 · AC8 · AC9

**Files:**
- Modify: `plugins/spec-distill/scripts/qg_review_file.py:61`
- Modify: `plugins/spec-distill/scripts/qg_review_state.py` — 상수(43–78) · `cap()`(201) · `_decide()`(267) · `_check_item()`(672) · `Recorder.answer()`(721) · `ASK_ORDER`(894) · `_e_r4()`(1097) · `_e_r7d()`(1123) · `NEXT_ROWS` 의 R4 · R7d · `_answer_lines()`(1404)
- Test: `plugins/spec-distill/tests/test_qg_review_state.py` · `test_qg_review_state_sweep.py` · `test_qg_review_state_walk.py` · `test_qg_review_file.py`

**Interfaces:**
- Produces(Task 5 가 글자 그대로 쓴다):
  - 질문 종류 `급한 배포`, 질문 정체 `q-urgent`
  - 답 셋 `남은 지적을 적고 머지 준비로 간다` · `고친 뒤 간다` · `이 에픽을 멈춘다`
  - `record` 항목 `{"kind": "answer", "question": "q-urgent", "ask_kind": "급한 배포", "value": <답>, "original": <사용자의 말>}`
- 스크립트 안: `ASK_URGENT` · `ASK_URGENT_ID` · `FIX_FIRST = "고친 뒤 간다"` · `_leavable(review: F.Review) -> List[F.Finding]` · `urgent_refusal(review: F.Review) -> str`

**정한 것:**

- `_leavable` — 처리가 열렸거나(`_open`) 고치지 않은(`_unfixed`) 막는 지적 가운데 종류가 「새로 깨진 테스트」 가 아닌 것.
- `urgent_refusal` — 받을 수 있으면 빈 글, 아니면 사유. **`record` 의 거절과 `next` 의 안내 줄이 이 함수 하나를 본다.** 차례로: 지적 목록을 얻지 못했다 · 단계가 「돌아옴」 이 아니다(예외: 「급한 배포」 의 `이 에픽을 멈춘다` 로 닫힌 리뷰) · 「아직」 인 돌려보냄이 있다 · 「두 번까지」 밖의 물을 것이 있다 · 남길 수 있는 것이 없다.
- 모양이 틀린 입력(빈 `original` · 정체가 `q-urgent` 아님 · 셋 밖의 답)은 다른 질문처럼 종료 코드 2, 받지 않는 상태는 4. 둘 다 아무것도 쓰지 않는다.
- **같은 질문에 두 번 답할 때:** 앞 답과 값 · 말이 같고 바뀔 것이 없으면(「두 번까지」 가 떠 있지 않고, 남기는 답이면 남길 것도 없다) 조용히 넘어간다. 그 밖에는 `urgent_refusal` 이 빈 글이면 새 답을 덧붙인다.
- 받으면 「두 번까지」 물을 것을 함께 내린다. 남기는 답이면 `_leavable` 을 모두 `F.USER_LEFT` 로 둔다.
- `Answer.question` 에는 스크립트가 지은 글(남길 수 있는 지적의 수를 든 한 줄)을 둔다. 사용자의 말은 넣지 않는다.
- 상한: 「급한 배포」 의 답이 `고친 뒤 간다` 이거나, 남기는 답인데 그 리뷰에 「새로 깨진 테스트」 가 있으면 `limit = max(limit, seen + 1)`. `_decide()` 의 `answered` 는 「급한 배포」 답도 센다.
- 안내 줄: R7d 는 `urgent_refusal` 이 비고 그 리뷰에 「급한 배포」 답이 없을 때, R4 는 첫 물을 것이 「두 번까지」 이고 `urgent_refusal` 이 빌 때 `Todo(choose=…)` 를 낸다. 글에는 긴급 배포를 요청했을 때라는 조건, 적는 종류와 정체, `original` 에 요청한 말을 싣는다는 것을 담는다. R4 의 글은 「한 번 더 돌려보낸다」 를 `고친 뒤 간다` 로 적는다는 것도 담는다. 두 `Row` 의 `conductor_choices` 는 `("record --input <answer 급한 배포>",)` 다.
- `_answer_lines()` 는 「급한 배포」 면 `답 원문` 을 내지 않는다.

- [ ] **Step 1: 실패하는 단위 테스트를 쓴다**

`test_qg_review_state.py` 에 상수 `URGENT = "급한 배포"` · `LEAVE = "남은 지적을 적고 머지 준비로 간다"` · `FIX = "고친 뒤 간다"` 와 도우미를 더한다.

```python
def urgent(value, words="장애라 지금 내보내야 해"):
    return item_answer("q-urgent", URGENT, value, words)

def broken(text="t.unit · NEW_REGRESSION", handling=F.NO_HANDLING):
    return F.Finding(kind="새로 깨진 테스트", text=text, handling=handling)

def leads(lines):
    return [x for x in lines if x.startswith("리더가 가린다 · ")]
```

```python
def test_urgent_leave_opens_gate_after_first_block(self):
    self.returned(blocking=[finding("지적 1"), finding("지적 2")])
    self.assertEqual(len(leads(self.next())), 1)
    rv, _ = self.recorded([urgent(LEAVE)])
    self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT] * 2)
    self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "사용자가 남김"))
    self.assertEqual(rv.answers[-1].answer_text, "장애라 지금 내보내야 해")
    self.assertEqual(self.gate_reasons(), [])

def test_urgent_fix_first_returns_without_hint(self):
    self.returned(blocking=[finding("지적 1")])
    self.recorded([urgent(FIX)])
    lines = self.next()
    self.assertEqual((self.row(lines), self.kind(lines), leads(lines)), ("R7d", "돌려보낸다", []))

def test_urgent_stop(self):
    self.returned(blocking=[finding("지적 1")])
    rv, _ = self.recorded([urgent(STOP)])
    self.assertEqual(rv.close_reason, "에픽을 멈춤")

def test_urgent_leaves_broken_tests_to_fix(self):
    self.returned(blocking=[finding("지적 1"), broken()])
    rv, _ = self.recorded([urgent(LEAVE)])
    self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT, F.NO_HANDLING])
    self.assertEqual(self.gate_reasons()[0], 7)
    self.assertEqual(self.row(self.next()), "R7d")

def test_urgent_keeps_rereview_of_landed_fix(self):
    fix = self.code()
    self.returned(blocking=[finding("지적 1", "고친 커밋 " + fix), finding("지적 2")])
    rv, _ = self.recorded([urgent(LEAVE)])
    self.assertEqual(rv.close_reason, "재리뷰로 이어짐")
    self.assertEqual(self.row(self.next()), "R7e")

def test_urgent_closes_two_max(self):
    for value, extra, row in ((LEAVE, [], "R9"), (FIX, [], "R7d"), (LEAVE, [broken()], "R7d")):
        with self.subTest(value=value, broken=bool(extra)):
            self.setUp()
            self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")] + extra, asks=[ask(ASK_KIND_TWO, "q-cap")])
            self.assertEqual(len(leads(self.next())), 1)
            rv, _ = self.recorded([urgent(value)])
            self.assertEqual(rv.asks, [])
            self.assertEqual(self.row(self.next()), row)
```

거절과 Review Focus:

```python
def test_urgent_refused_without_writing(self):
    one = [finding("지적 1")]
    cases = {
        "새로 깨진 테스트만": (dict(blocking=[broken()]), 4),
        "돌려보낸 담당자가 돈다": (dict(blocking=one, returns=[self.ret(1)]), 4),
        "고치지 않은 지적의 질문": (dict(blocking=one, asks=[ask(UNFIXED, "q-unfixed-1")]), 4),
        "담당자가 옮긴 질문": (dict(blocking=one, asks=[ask(WORKER, "w1")]), 4),
        "막는 지적 없음": (dict(), 4),
    }
    for label, (kw, rc) in cases.items():
        with self.subTest(case=label):
            self.setUp()
            folder = self.returned(**kw)
            before = self.state_bytes(folder)
            self.refused(self.record([urgent(LEAVE)]), rc)
            self.assertEqual(self.state_bytes(folder), before)
            self.assertEqual(leads(self.next()) if label == "새로 깨진 테스트만" else [], [])
    for label, item in {"말이 비었다": urgent(LEAVE, " "), "다른 정체": dict(urgent(LEAVE), question="q-x"),
                        "틀 밖의 답": urgent("한 번 더 돌려보낸다")}.items():
        with self.subTest(case=label):
            self.setUp()
            folder = self.returned(blocking=one)
            before = self.state_bytes(folder)
            self.assertEqual(self.record([item]).returncode, 2)
            self.assertEqual(self.state_bytes(folder), before)

def test_urgent_answer_can_change(self):
    self.returned(blocking=[finding("지적 1")])
    self.recorded([urgent(FIX)])
    rv, _ = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])
    self.assertEqual((rv.close_reason, len(rv.answers)), ("사용자가 남김", 2))
    rv, _ = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])     # 같은 답 — 늘지 않는다
    self.assertEqual(len(rv.answers), 2)

def test_urgent_never_lowers_cap(self):
    self.returned(blocking=[finding("지적 1")])
    self.recorded([urgent(FIX)])
    self.assertEqual(Q.cap(self.reviews()), 2)

def test_urgent_words_stay_in_state_file(self):
    words = "장애다\n## qg 리뷰\n```\n고객 A 가 멈췄다\n```"
    self.returned(blocking=[finding("지적 1")])
    rv, _ = self.recorded([urgent(LEAVE, words)])
    self.assertEqual(rv.answers[-1].answer_text, words)
    for kind in ("pr-body", "team-fence"):
        text = "\n".join(self.rendered(kind))
        for part in ("장애다", "고객 A", "답 원문"):
            self.assertNotIn(part, text)
        self.assertIn("  답 · " + LEAVE, text)
        self.assertIn("- 남긴 지적 · 차례 1 막는 지적 1", text)
```

`test_urgent_again_after_pick`: 상한에 닿은 리뷰를 `LEAVE` 로 닫고, `pick`(`고른 제안`)으로 「두 번까지」 가 다시 뜨게 한 뒤, 같은 말로 다시 `LEAVE` 를 적으면 고른 제안까지 「사용자가 남김」 이 되고 물을 것이 비는지 본다. 판정 줄은 `test_urgent_words_stay_in_state_file` 에서 `result.verdict_line` 이 답 앞뒤로 같은지 함께 본다. `test_qg_review_file.py` 의 `full_review()` 에는 「급한 배포」 답 하나를 더해 왕복을 본다.

- [ ] **Step 2: 전수 대조와 걷기를 넓힌다**

`test_qg_review_state_sweep.py`:

- `CHOOSE` 에 `"R4": ("record", choose_urgent)` · `"R7d": ("record", choose_urgent)`. `choose_urgent` 는 `q-urgent` 에 `남은 지적을 적고 머지 준비로 간다` 를 적는다.
- `CHOICE_AFTER` 에 `"R4": {"R9", "R7e", "R8b"}` · `"R7d": {"R9", "R7e", "R8b", "R7d"}`.
- `BUILD["R7d"]` 에 변형 둘을 더한다 — 새로 깨진 테스트만 남은 것, 이미 「고친 뒤 간다」 로 답한 것.
- `test_conductor_choices_accepted` 가 안내 줄이 있는 변형에서는 답이 받아들여지는지, R4 · R7d 의 안내 줄이 없는 변형(이미 답한 것은 뺀다)에서는 종료 코드 4 로 거절되는지 **양쪽**을 보게 한다. 줄마다 안내가 있는 변형이 하나 이상 돌았다는 확인도 둔다.

`test_qg_review_state_walk.py` 에 `test_walk_urgent` 를 더한다 — `open` → `send` → `back` → `next`(안내 줄) → `record`(급한 배포) → `gate`(0) → `render --kind pr-body`(요청한 말이 없다).

- [ ] **Step 3: 빨강을 본다**

Run: `cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_qg_review_file test_qg_review_state test_qg_review_state_sweep test_qg_review_state_walk 2>&1 | tail -30`
Expected: 새 테스트만 실패(대개 `ask_kind 가 틀 밖이다`)

- [ ] **Step 4: 구현한다**

`F.ASK_KINDS` 와 `ASK_ORDER` 의 끝에 「급한 배포」 를 더하고, `CHOICES[ASK_URGENT] = (LEAVE_REST, FIX_FIRST, STOP_EPIC)` 를 둔다. `Recorder.answer()` 는 첫 줄에서 `ask_kind` 가 「급한 배포」 면 새 메서드 `urgent(item)` 로 넘긴다 — 기존 갈래에는 조건을 섞지 않는다. 나머지는 위 「정한 것」 대로다.

- [ ] **Step 5: 초록을 본다**

Run: Step 3 의 명령, 이어서 `bash plugins/spec-distill/tests/test_qg_review_state_locks.sh | tail -3`
Expected: `OK`, 락 넷 통과. 기존 테스트의 기대값은 `test_conductor_choices_accepted` 밖에서 바꾸지 않는다.

- [ ] **Step 6: 커밋하고 변이를 본다**

```bash
git add plugins/spec-distill && git commit -m "feat(spec-distill): 긴급 배포 요청의 답을 머지 앞 리뷰 상태가 받는다"
```

변이 넷 — ① `_answer_lines()` 의 예외 삭제 ② `_leavable` 에 새로 깨진 테스트 추가 ③ `urgent_refusal` 의 「남길 수 있는 것이 없다」 조건 반전 ④ `max(limit, seen + 1)` 을 `seen + 1` 로. 넷 다 빨강이어야 한다. 앞 `.pyc` 를 읽지 않게 `PYTHONDONTWRITEBYTECODE=1` 을 둔다.

---

### Task 5: 지휘 글 — 급할 때 · 보내는 글 · team 형식

**AC:** AC8 · AC10

**Files:**
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` — `## 머지 앞 리뷰 상태`(안내 줄 문단 · `answer` 표 줄) · `## 되돌리기`(막는 지적 불릿 · 보내는 글 펜스 · 질문 문단 · PR 본문 불릿 · team 형식 문단)
- Test: `plugins/spec-distill/tests/test_qg_review_reference.sh` · `test_qg_review_readable.sh`

**Interfaces:**
- Consumes: Task 4 의 종류 · 정체 · 답 셋의 글자.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_qg_review_reference.sh` 에 더한다. `URG` 는 「- **급한 배포.**」 문단, `RTF` · `TEAMQ` · `UB` 는 이미 있는 창이다.

```bash
once "$URG" '사용자가 이 변경의 긴급 배포를 요청한 말이 있을 때만' "urgent: 묻는 조건"
once "$URG" '조사나 수정을 서두르라는 말은 들지 않는다' "urgent: 서두르라는 말은 아니다"
order3 "$URG" '남은 지적을 적고 머지 준비로 간다' '고친 뒤 간다' '이 에픽을 멈춘다' "urgent"
once "$URG" '`q-urgent`' "urgent: 정체"
once "$URG" '`original`' "urgent: 요청한 말을 글자 그대로"
once "$URG" '새로 깨진 테스트는 남기지 못한다' "urgent: 새로 깨진 테스트"
once "$URG" '고른 제안과 되올린 지적도 남게 된다' "urgent: 앞서 고른 것도 남는다"
once "$URG" '「두 번까지」 질문이 떠 있으면' "urgent: 질문 하나로 받는다"
assert_contains "$RTF" '`superpowers:systematic-debugging`' "return-text: 원인 먼저"
assert_contains "$RTF" '범위 —' "return-text: 범위"
assert_contains "$RTF" '`손대지 않음 — <사유>`' "return-text: 범위를 넘으면 손대지 않음"
assert_contains "$RTF" '나머지 지적을 계속 처리한다' "return-text: 나머지는 계속"
once "$UB" '범위를 넓힐지' "unfixed: 범위 때문이면 넓힐지도 묻는다"
once "$UB" '다시 보내기 전에' "unfixed: 넓힌다는 말이 없으면 확인한다"
for lit in '`superpowers:systematic-debugging`' '결정 기록' '`손대지 않음 — <사유>`' '그 지적만으로는 반려하거나 다음 시도를 열지 않는다'; do
  assert_contains "$TEAMQ" "$lit" "team: ${lit}"
done
```

스크립트와 글을 잇는 확인 하나: `qg_review_state` 를 import 해 얻은 `CHOICES[ASK_URGENT]` 셋과 `ASK_URGENT_ID` 가 `URG` 에 있다. `test_qg_review_readable.sh` 의 앵커 목록에 `'**급한 배포.**'` 를 더하고 이름표의 「셋」 을 「넷」 으로 고친다.

- [ ] **Step 2: 빨강을 본다**

Run: `for t in reference readable; do bash plugins/spec-distill/tests/test_qg_review_$t.sh | grep '✗'; done`
Expected: 새 단언만 실패

- [ ] **Step 3: 글을 고친다**

- **급한 배포 문단**(「고치지 않은 막는 지적」 문단 앞, 앞뒤로 빈 줄): 설계 §2 의 묻는 조건 · 선택지 셋 · 적는 법 · 함께 알릴 것 둘(새로 깨진 테스트, 앞서 고른 것) · 「두 번까지」 와의 관계를 담는다. 되돌리기 절에는 「묻지 않고」 가 한 번만 있어야 하고 `AskUserQuestion` · 「돌려보낸 뒤 묻」 이 없어야 한다.
- **「막는 지적 · 차등 결함이 있으면」 불릿**은 그대로 두고, 끝에 긴급 배포 요청이 있으면 아래 「급한 배포」 를 먼저 한다는 한 문장을 잇는다. 「이 절이 더하는 질문 자리는 아래 둘이다」 는 셋으로 고친다.
- **보내는 글** — 펜스의 둘째 줄 앞에 아래를 넣는다. 기존 세 줄은 그대로다.

```text
고치기 전에 `superpowers:systematic-debugging` 으로 지적의 원인을 찾는다.
범위 — <승인된 요청: 로드맵 에픽이면 승인된 설계의 목표와 하지 않을 것, 설계가 없는 승인된 흐름이면 과제의 요청과 결정 기록><사용자가 따로 정한 말이 있을 때만> 사용자가 정한 말(앞의 것보다 앞선다): 「<글자 그대로>」
고침이 이 범위를 넘어야 하면 고치지 않고 처리에 `손대지 않음 — <사유>` 로 적은 뒤 나머지 지적을 계속 처리한다. 사유에는 원인과 근본 해결에 필요한 것을 적는다.
```

- **「고치지 않은 막는 지적」 문단**: 사유가 범위 때문이면 그 사실과 범위를 넓힐지도 함께 말해 달라는 것을 알린다. 「다시 돌려보낸다」 인데 넓힌다는 말이 없으면 다시 보내기 전에 한 번 확인하고, 넓히지 않는다면 나머지 두 선택지로 답을 받는다. 넓힌다면 그 답을 글자 그대로 다음 보내는 글의 범위에 싣는다.
- **team 형식 문단**: 같은 세 가지를 과제의 결정 기록에 적어 다음 시작 묶음이 싣게 한다. 사용자가 남긴 지적은 검수 결과에 적되 그 지적만으로는 반려하거나 다음 시도를 열지 않는다.
- **상태 절**: `리더가 가린다` 문단의 사실 목록에 「사용자가 긴급 배포를 요청했는지」 를 더한다. `answer` 표 줄에 「급한 배포」 는 띄운 질문 없이 적고 `original` 이 비면 받지 않는다고 더한다. PR 본문 불릿에 긴급 배포를 요청한 말은 싣지 않는다고 더한다.

- [ ] **Step 4: 초록을 보고 커밋한다**

Run: `for t in $(grep -lE 'qg-review' plugins/spec-distill/tests/*.sh shared/tests/*.sh); do bash "$t" >"$SCRATCH/t.out" 2>&1 || { echo "RED $t"; grep '✗' "$SCRATCH/t.out"; }; done; cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_qg_review_state_walk 2>&1 | tail -3`
Expected: `RED` 없음, `OK`(문서의 펜스를 실제로 돌리는 테스트 포함)

```bash
git add plugins/spec-distill && git commit -m "docs(spec-distill): 긴급 배포 질문과 원인 · 범위를 싣는 되돌리기 글"
```

---

### Task 6: 판 · 알림 · 전체 스위트

**AC:** AC14 · AC15

**Files:**
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md:167`
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md:184`

- [ ] **Step 1: 제약을 확인하고 판을 올린다**

`git diff --name-status --diff-filter=A origin/main...HEAD -- plugins shared` 에 `tests/` 밖의 새 파일이 없어야 하고, `git diff --name-only origin/main...HEAD` 에 `templates/` 와 `conducting-team.md` 가 없어야 한다(AC14).

`git fetch origin` 뒤 `git show origin/main:plugins/<X>/.claude-plugin/plugin.json` 으로 기본 브랜치의 판을 읽고 minor 를 하나 올린다. 지금 값이면 quality-gates 19.10.1 → 19.11.0, spec-distill 13.4.0 → 13.5.0 이다.

- [ ] **Step 2: CHANGELOG 와 README 를 고친다**

- quality-gates: 증상만 막은 수정이 이제 막힐 수 있다는 것과 그 조건, 임시 표시가 예외가 아니라는 것, 다시 만든 것을 SUGGESTION 으로 알린다는 것. README 167행에는 기준에 남은 실패가 든다는 것을 짧게 더한다.
- spec-distill: 「급한 배포」 답, 돌려보내는 글의 원인 · 범위, 앞 판의 스크립트는 「급한 배포」 답이 든 상태 파일을 읽지 못한다는 것(같은 PR 을 두 판으로 번갈아 지휘할 때만). README 184행에는 긴급 배포 답을 받는다는 것을 더한다.

- [ ] **Step 3: 커밋하고 전체 스위트를 견준다**

```bash
git add plugins && git commit -m "chore(release): quality-gates 19.11.0 · spec-distill 13.5.0"
bash tools/suite/run-all.sh > "$SCRATCH/suite-head.txt" 2>&1; grep '^FAILED ' "$SCRATCH/suite-head.txt" | sort > "$SCRATCH/head.failed"
```

기준은 `git worktree add --detach "$SCRATCH/base" "$(git merge-base HEAD origin/main)"` 에서 같은 명령으로 낸다. 두 스위트를 동시에 돌리지 않는다. `comm -13 base.failed head.failed` 가 비어야 한다. 비지 않으면 이름마다 혼자 다시 돌려 본 결과를 보고에 적는다. 끝나면 만든 worktree 만 지운다.

---

## 마지막 전체 리뷰와 PR

1. 리뷰에 설계문서의 AC 목록을 싣고 AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐)로 받아, git 이 추적하지 않는 파일에 적는다. AC11 · AC12 · AC13 은 `미룸 — PR 2` 다. 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지도 묻는다.
2. AC11 · AC12 · AC13 과 리뷰가 뒤로 미룬 것을 설계문서 `## 미룸` 표에 올린다. AC 셋의 받는 곳은 PR 2 의 계획이다.
3. `python3 <SD>/scripts/check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 사용자에게 보인다.
4. qg 를 이 PR 에 한 번 돌린다. 이 PR 이 qg 의 기준을 바꾸므로 어느 판으로 돌았는지 적는다.
5. 머지 직전에 Task 1 Step 1 과 Task 6 Step 1 을 다시 한다.
6. PR 본문에는 예제 실행표(판 · 횟수 · 판정 줄 · 지적), 실제 PR 에서 헛지적이 나오는 비율은 모른다는 것, codex 를 부른 횟수를 싣는다. push 와 PR 만들기는 사용자가 하라고 할 때 한다.
