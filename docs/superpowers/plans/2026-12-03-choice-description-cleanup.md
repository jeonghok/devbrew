# 선택지 설명과 추천 표시 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 선택지 설명을 박아 두던 문장 · 틀, 추천을 표시하게 하던 규칙, 그것을 재던 검사를 걷고, 걷은 자리에서 모델이 그때의 상황으로 설명을 쓰게 한다.

**Architecture:** 글(공통 지침 1 · skill/reference 34개)은 부록의 자리별 표를 행마다 그대로 옮겨 고친다. 스크립트 셋(`docreview_ask.py` · `seed_edit_screen.py` · `measure_questions.py`)은 테스트를 먼저 고쳐 실패를 본 뒤 고친다. 검사 장치 한 벌은 맨 앞에서 지워 뒤 과제가 그 장치에 막히지 않게 하고, 보안 갈래 둘(끄는 스위치 질문 · 옮김 대조 역할 파일)은 따로 된 과제에서 변이와 양성 대조까지 본다.

**Tech Stack:** 마크다운 skill 글 · Python 3(스크립트 · unittest) · bash 테스트(`shared/tests/assert.sh`) · git grep.

**Spec:** `docs/superpowers/specs/2026-12-03-choice-description-cleanup-design.md`
**부록(자리별 표 셋 · 케이스 단위 지울 테스트 표):** `docs/superpowers/plans/2026-12-03-choice-description-cleanup-tables.md` — 이 계획의 일부다. 과제마다 「부록 §X」 로 가리킨다.

## 목차

- [Global Constraints](#global-constraints) · [Review Focus](#review-focus) · [파일 지도](#파일-지도) · [과제 차례와 커밋](#과제-차례와-커밋)
- Task 0 출발 확인 · Task 1 검사 장치 · Task 2 공통 지침 · Task 3 `docreview_ask.py` · Task 4 `seed_edit_screen.py` · Task 5 측정 도구 · Task 6 역할 파일 · Task 7 지휘자 옮김 규칙 · Task 8 끄는 스위치 질문 · Task 9–12 글 묶음 A–D · Task 13 문서 · 판 · Task 14 끝 확인
- [열린 PR 과 견주는 차례](#열린-pr-과-견주는-차례) · [설계에 없던 결정](#설계에-없던-결정) · [AC 대응](#ac-대응)

## Global Constraints

- 범위 — 「글 범위」 = `'plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'shared/docreview/references/*'`. 검색은 `git grep` 으로 한다 — 링크와 숨김 폴더를 건너뛰는 도구로 「0건」 을 말하지 않는다(설계 Verification Plan 2).
- 선택지의 이름 · 수 · 순서 · 질문 문장은 바꾸지 않는다. 스크립트가 글자로 읽는 선택지 이름과 기록 줄(`human_lines.py` 의 통과 라벨 · 꼬리 떼기, `qg_review_state.py` 의 답 값 검사, 승인 기록 줄)은 지금과 같게 읽힌다(설계 Non-goals · G5).
- 「추천을 달지 않는다 — <이유>」 구절 22개는 글자 그대로 둔다(같은 줄의 다른 글은 바뀔 수 있다 — AC4).
- 진입 단계의 끄는 스위치 질문 9곳은 질문 문장 · 선택지 이름(`계속한다` · `멈춘다`) · 「추천을 달지 않는다」 구절을 글자 그대로 두고 박힌 설명 괄호만 지운다(설계 Constraints).
- 걷어낸 자리에 다른 틀 · 고정 문구 · 표 · 검사를 넣지 않는다 · 「얻음: · 내줌:」 표지만 떼고 문장을 남기지 않는다 · 새 예시 줄을 넣지 않는다(설계 Anti-goals · §1).
- 새 문장을 무는 확인은 만들지 않는다 — 예외는 보안 갈래 셋(`shared/tests/test_switch_tables.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` 의 역할 파일 확인 · `plugins/quality-gates/tests/test_e2e_docs.sh` 의 e2e 실행 승인 문장 확인)이다(설계 §7 · 테스트할 자리).
- 역할 파일(`plugins/spec-distill/agents/relay-checker.md`)은 그 파일만 고치는 커밋 하나다(AC8).
- 테스트를 지우는 커밋은 부록 T1 · T2 표의 사용자 승인 뒤에만 만든다(Task 0 이 확인한다 — AC10).
- 플러그인 넷(spec-distill · quality-gates · plugin-audit · project-init)의 판은 minor 하나씩 오른다. 다음 판 번호는 이 계획에 적지 않는다 — PR 을 열 때 그때의 기본 브랜치 판 위에서 리더가 정한다(Task 13).
- 커밋은 pathspec 으로 한다(`git add -A` · `git stash` 를 쓰지 않는다). 커밋 메시지는 `<type>(<scope>): <한국어 설명>`.
- 테스트는 그 과제가 고친 파일과 설계 Verification Plan 4 가 든 파일만 돌린다. 전체 스위트는 돌리지 않는다 — 머지 전에 리더의 대조가 한 번 돈다(AC14). 전체 스위트가 꼭 필요하면 이 줄로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/suite-lock --owner e2-plan --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'` — 하위 agent(구현 · 리뷰)에게 보내는 글에도 이 줄을 그대로 싣는다.
- 셸 테스트는 shebang 셸로 돌린다(`bash <파일>`). `LC_ALL` 을 붙이지 않는다. Python 은 `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.
- 지휘 세션이 같은 worktree 에서 설계문서를 고칠 수 있다 — 설계문서를 되돌리지 않는다.

## Review Focus

설계가 함의하지만 과제의 테스트가 다 잡지 못하는, 사람이 쓰다 부딪칠 가능성이 큰 자리다. 「새 문장을 무는 확인은 만들지 않는다」(설계) 때문에 글 쪽 줄은 테스트 대신 손 확인 · 최종 리뷰가 본다고 적었다.

1. **지운 설명에만 있던 사실** — 표가 「이미 절차에 있다」 고 판정했는데 실제로는 없는 자리에서, 모델이 그 사실을 모른 채 설명을 비우거나 틀리게 쓴다. 기대: 고른 뒤 일어나는 일이 설명에 그때의 내용으로 나온다. 잡는 곳: Task 14 손 확인(AC12) · 최종 리뷰가 표 1 의 `지운다` 행마다 근거 칸의 파일:줄에 그 사실이 있는지 표본으로 본다.
2. **영어 꼬리가 붙은 답 값** — 레포가 추천 표시를 시키지 않아도 질문 도구가 「(Recommended)」 를 붙일 수 있다. `qg_review_state.py` 는 「(권장)」 만 거절해서, 허용 목록이 없는 「담당자가 옮긴 질문」 에는 영어 꼬리가 그대로 기록된다. 기대: 기록 값에 꼬리가 없다. 잡는 곳: Task 12 가 `qg-review.md` 의 두 문장을 두 꼬리를 다 떼라고 고친다(설계 §4) · 스크립트는 고치지 않는다(Non-goals) — 최종 리뷰가 두 문장을 본다.
3. **차례를 정해 둔 질문의 순서** — 질문 도구의 기본 안내는 추천을 첫 자리로 옮기게 한다. 기대: 압축 게이트(선택지 넷)와 qg 리뷰의 질문 셋, steelman 질문은 추천이 붙어도 차례가 그대로다. 잡는 곳: Task 14 의 AC3 grep(「추천을 첫 자리로 옮기지 않는다」 가 그 자리마다 있다).
4. **저자가 댄 이유에 표지 글자가 든 seed 편집** — `_unmark` 를 지우면 이유의 「얻음:」 · 「내줌:」 글자가 그대로 실린다. 기대: 이유 글자가 고쳐지지 않고 실리고, 설명 길이는 기준 안이다. 잡는 곳: Task 4 의 `test_seed_edit_screen.sh` 514–519 뒤집은 기대(스크립트 동작이라 확인을 둔다).
5. **열린 지적을 둔 채 승인하는 줄의 수** — 고정 설명을 「고르면」 한 문장으로 줄일 때 `%d` 를 빠뜨리면 사용자가 몇 개를 두고 가는지 모른다. 기대: 「열린 지적 N개를 둔 채 다음 단계 질문으로 간다」 의 N 이 실제 수다. 잡는 곳: Task 3 의 `cases_ask.sh` 191행 기대.

## 파일 지도

| 파일 | 과제 | 하는 일 |
|---|---|---|
| `shared/tests/ask_recommendation.py` · `shared/tests/test_ask_recommendation.sh` · `shared/tests/fixtures/ask-sites.tsv` · `shared/tests/fixtures/ask_recommendation/` | 1 | 지운다 |
| `shared/tests/test_conducting_lock_targets.sh` · `plugins/spec-distill/tests/test_framing_review_contract.sh` · `test_qg_review_reference.sh` · `test_request_framing_open.sh` 의 장치 행 · `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` | 1 | 부록 T1 · T2 의 장치 행 |
| `shared/style/plain-language.md` · `shared/tests/test_plain_language_block.sh` · `shared/tests/test_window_phrases.sh` | 2 | §1 |
| `shared/docreview/scripts/docreview_ask.py` · `shared/docreview/scripts/docreview_state.py` · `shared/tests/fixtures/docreview/cases_ask.sh` · `shared/docreview/references/reviewing-document.md` · `shared/tests/test_docreview_round_gate_split.sh` | 3 | §5 |
| `plugins/spec-distill/scripts/seed_edit_screen.py` · `plugins/spec-distill/tests/test_seed_edit_screen.sh` | 4 | §5 |
| `tools/plain-language/measure_questions.py` · `test_measure_questions.py` · `README.md` | 5 | §8 |
| `plugins/spec-distill/agents/relay-checker.md` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` | 6 | 역할 파일 문장 |
| `R/conductor-dispatch.md` · `R/conducting-manual.md` · `R/conducting-step-*.md` · `EC/SKILL.md` 의 §6 자리 · `test_conducting_reference.sh` · `test_conductor_dispatch_reference.sh` | 7 | §6 |
| 진입 skill 아홉의 끄는 스위치 줄 · `shared/tests/test_switch_tables.sh` | 8 | 보안 갈래 |
| 부록 A · B · C · D 의 글 파일과 그 행을 무는 테스트 | 9–12 | §2 · §3 · §4 |
| `plugins/spec-distill/README.md` · 넷의 `plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md` | 13 | §9 |

`R/` = `plugins/spec-distill/references/` · `EC/` = `plugins/spec-distill/skills/epic-conductor/`.

## 과제 차례와 커밋

- 차례: 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14. 1 이 먼저인 것은 검사 장치(`test_ask_recommendation.sh`)가 모든 질문 자리를 재서, 남겨 두면 뒤 과제마다 깨지기 때문이다.
- 테스트를 지우는 커밋은 Task 1 부터 생긴다 — Task 0 의 승인 확인이 통과해야 시작한다.
- 과제마다 테스트 변경과 글 변경을 한 커밋에 둔다. 예외 — Task 6 은 역할 파일 커밋과 테스트 커밋을 가른다.
- 과제마다 지운 확인은 그 과제의 커밋에서 `docs/removed-tests.md` 에 한 줄씩 더한다(꼴: 그 파일의 기존 줄 — `- <날짜> · <파일> · <케이스> · 지키던 것: … · 판정: … · 지금 지키는 것: … · PR <번호>`. PR 번호는 PR 을 연 뒤 Task 13 이 채운다 — 그때까지 `PR (열기 전)`).
- 부록 T 표의 행마다 「바뀐 뒤 · 지금 지키는 것」 칸이 그 줄의 재료다.

---

### Task 0: 출발 확인

**AC:** AC4 · AC10

**Files:** 고치지 않는다. 기록은 git 이 추적하지 않는 `$TMPDIR` 에 둔다(`TMPDIR=/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/tmp/e2-impl`).

**Interfaces:**
- Produces: `$TMPDIR/ac4-before.txt` — Task 14 가 견준다.

- [ ] **Step 1: 물음이 닫혔는지 본다**

Run: `grep -c '| 물음 |' docs/superpowers/plans/2026-12-03-choice-description-cleanup-tables.md` 와 그 파일 `## 사용자에게 묻는 자리` 표의 각 행에 「답:」 줄이 있는지.
Expected: 판정 칸의 `물음` 이 0 이고 Q1–Q4 마다 「답」 칸에 「답:」 이 적혀 있다(2026-12-05 에 닫았다). 아니면 멈추고 리더에게 「막힘 — 부록에 물음이 남았다」 를 보낸다.

- [ ] **Step 2: 지울 테스트 표의 승인 줄을 본다**

Run: `grep -n '케이스 단위 표 승인' docs/superpowers/plans/2026-12-03-choice-description-cleanup.md`
Expected: 「설계에 없던 결정」 절 아래 `- 케이스 단위 표 승인: <날짜> — <사용자 답 원문>` 줄이 있다(계획 검토 자리에서 리더가 받아 적는다). 없으면 Task 1 이후의 테스트 지우는 커밋을 만들지 않고 멈춘다.

- [ ] **Step 3: AC4 의 전 상태를 적는다**

Run: `git grep -o '추천을 달지 않는다 — [^」).]*' -- 'plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'shared/docreview/references/*' | sort > "$TMPDIR/ac4-before.txt"; wc -l < "$TMPDIR/ac4-before.txt"`
Expected: 22 줄 이상(한 줄에 구절이 둘이면 그만큼 는다 — 수를 Task 14 가 그대로 견준다).

- [ ] **Step 4: 기본 브랜치와의 차이를 본다**

Run: `git fetch origin && git diff --stat $(git merge-base HEAD origin/main) origin/main -- plugins shared tools`
Expected: 계획을 쓴 때(2026-12-03)는 PR #375 의 spec-distill 테스트 28개만 달라져 있었다. 부록 T2 가 그 가운데 넷(`test_end_gates.sh` · `test_entry_guidance.sh` · `test_parallel_recommend_docs.sh` · `test_qg_review_readable.sh`)의 줄 범위를 HEAD 기준으로 적었고 「기본 브랜치에서 바뀌었나」 칸을 두었다. 그 밖에 부록이 가리키는 파일이 더 바뀌었으면 리더에게 알린다(브랜치에 기본 브랜치를 합치는 것은 리더가 정한다).

---

### Task 1: 검사 장치를 지운다

**AC:** AC9 · AC10

**Files:**
- Delete: `shared/tests/ask_recommendation.py` · `shared/tests/test_ask_recommendation.sh` · `shared/tests/fixtures/ask-sites.tsv` · `shared/tests/fixtures/ask_recommendation/`(파일 셋)
- Modify: `plugins/quality-gates/tests/test_e2e_docs.sh`(케이스 하나 — 장치의 ask-sites.tsv 142 행에서 옮기는 보안 확인 · 부록 T1 그 행)
- Modify: `shared/tests/test_conducting_lock_targets.sh`(2행 · 14행 토큰 — 부록 T1 「shared/tests/ — 장치를 부르는 줄」) · `plugins/spec-distill/tests/test_framing_review_contract.sh`(2행 끝 토큰 · 17행 목록 항목 · 634–651 AC11 변이 — 부록 T2) · `plugins/spec-distill/tests/test_qg_review_reference.sh`(555 · 665 의 장치 행 — 부록 T2) · `plugins/spec-distill/tests/test_request_framing_open.sh`(168 의 장치 행 — 부록 T2) · `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`(지어낸 경로 → `shared/tests/fixtures/adjudication/names_ok.md`, mkdir 줄에 `shared/tests/fixtures/adjudication` — 부록 T1 「ask-sites 후보」) · `docs/removed-tests.md`

**Interfaces:**
- Produces: 장치가 없는 트리. 뒤 과제는 `test_ask_recommendation.sh` 를 돌리지 않는다.

- [ ] **Step 0a: e2e 실행 승인 문장의 확인을 qg 테스트로 옮긴다(보안 갈래 — 사용자 답 질문 5)** — 장치를 지우기 전에 한다. `plugins/quality-gates/tests/test_e2e_docs.sh` 에 이 케이스를 더한다(파일의 `section` · `assert_*` 를 쓴다):

```bash
case_walk_approval_question_has_no_recommendation() {
  local s line='추천을 달지 않는다 — 고르는 것이 곧 이 컴퓨터에서 명령을 실행해도 된다는 승인이다.'
  s=$(section "$REF" "## 2. 질문")
  assert_eq "$(grep -cF -- "$line" "$REF")" "1" "e2e 실행 승인 질문: 추천을 달지 않는다는 문장이 e2e.md 에 글자 그대로 한 번 있다"
  assert_eq "$(printf '%s\n' "$s" | grep -cF -- "$line")" "1" "e2e 실행 승인 질문: 그 문장이 ## 2. 질문 절 안에 있다"
  assert_not_contains "$s" '(권장)' "e2e 실행 승인 질문: ## 2. 질문 절에 「(권장)」 꼬리가 없다"
}
```

- [ ] **Step 0b: 돌린다** — Run: `bash plugins/quality-gates/tests/test_e2e_docs.sh`. Expected: 통과(지금 글에 그 문장이 있고 그 절에 꼬리가 없다). 실패를 먼저 보는 것은 Step 0d 의 「삭제」 변이다.

- [ ] **Step 0c: 테스트만 커밋한다(변이 전에 커밋)**

```bash
git add plugins/quality-gates/tests/test_e2e_docs.sh
git commit -m "test(qg): e2e 실행 승인 질문의 추천 없음 문장을 qg 테스트가 문다 — 지울 질문 자리 목록에서 옮긴다"
```

- [ ] **Step 0d: 변이 넷과 양성 대조(`docs/testing.md` 「망가뜨려 보기」 보안 갈래 줄)** — 변이마다 `plugins/quality-gates/references/e2e.md` 를 고쳐 `bash plugins/quality-gates/tests/test_e2e_docs.sh` 를 돌린 뒤 `git checkout HEAD -- plugins/quality-gates/references/e2e.md` 로 되돌린다. 끝나면 `git diff HEAD --stat` 이 비었는지 본다.
  - 삭제: 「추천을 달지 않는다 — … 승인이다.」 문장을 지운다 → RED(첫 단언 — 실패를 먼저 본다).
  - 추가: `## 2. 질문` 절의 선택지 줄 하나 끝에 ` (권장)` 을 붙인다 → RED(셋째 단언).
  - 반전: 「추천을 달지 않는다」 를 「추천을 단다」 로 → RED.
  - 형태(자리): 그 문장을 `## 3. 걷기 규칙` 절로 옮긴다 → RED(둘째 단언).
  - 양성 대조: 같은 절의 다른 문장(「고른 시나리오 하나하나가 …」)을 한 낱말 바꾼다 → 이 케이스는 GREEN.

- [ ] **Step 1: 장치 넷과 부르는 줄을 지운다** — 부록 T1 「지울 장치 넷」 · 「장치를 부르는 줄」 행과 T2 의 `test_framing_review_contract.sh` · `test_qg_review_reference.sh` · `test_request_framing_open.sh` 장치 행(판정 `지우기`)만. 같은 파일의 다른 확인은 줄 범위 밖이면 건드리지 않는다.

- [ ] **Step 2: 지어낸 경로를 바꾼다** — `test_compute_test_scope_candidates.sh` 의 `shared/tests/fixtures/ask-sites.tsv` 를 `shared/tests/fixtures/adjudication/names_ok.md` 로.

- [ ] **Step 3: 고친 테스트를 돌린다**

Run(각각): `bash plugins/quality-gates/tests/test_e2e_docs.sh` · `bash shared/tests/test_conducting_lock_targets.sh` · `bash plugins/spec-distill/tests/test_framing_review_contract.sh` · `bash plugins/spec-distill/tests/test_qg_review_reference.sh` · `bash plugins/spec-distill/tests/test_request_framing_open.sh` · `bash plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`
Expected: 모두 통과(실패 0). `test_compute_test_scope_candidates.sh` 의 기대 단언 넷은 그대로 통과한다.

- [ ] **Step 4: 부르는 곳이 남지 않았는지 본다**

Run: `git grep -nE 'ask_recommendation|ask-sites' -- . ':!docs/superpowers' ':!docs/qg-intent-answers' ':!docs/removed-tests.md' ':!*CHANGELOG.md'`
Expected: `plugins/spec-distill/README.md` 의 한계 공시 한 곳만 남는다(Task 13 이 고친다). 그 밖은 0. 뺀 경로는 기록이다 — `docs/qg-intent-answers/` 는 지난 qg 실행의 답 기록이라 AC9 의 「기록」 에 든다.

- [ ] **Step 5: `docs/removed-tests.md` 에 줄을 더한다** — 장치 넷(선례: 그 파일의 PR #372 줄) · 부르는 줄 · ask-sites.tsv 179–187(「지금 지키는 것: shared/tests/test_switch_tables.sh 259 · 294–297」) · 142(「옮김 — 지금 지키는 것: plugins/quality-gates/tests/test_e2e_docs.sh `case_walk_approval_question_has_no_recommendation`」 — 사용자 답 질문 5).

- [ ] **Step 6: 커밋**

```bash
git rm -r shared/tests/ask_recommendation.py shared/tests/test_ask_recommendation.sh shared/tests/fixtures/ask-sites.tsv shared/tests/fixtures/ask_recommendation
git add shared/tests/test_conducting_lock_targets.sh plugins/spec-distill/tests/test_framing_review_contract.sh plugins/spec-distill/tests/test_qg_review_reference.sh plugins/spec-distill/tests/test_request_framing_open.sh plugins/quality-gates/tests/test_compute_test_scope_candidates.sh docs/removed-tests.md
git commit -m "test(shared): 추천 표시 검사 장치와 그 질문 자리 목록을 지운다"
```

---

### Task 2: 공통 지침 문장(§1)

**AC:** AC1 · AC10

**Files:**
- Modify: `shared/style/plain-language.md`(2 · 5 · 12행 — 설계 §1 표 그대로)
- Modify: `shared/tests/test_plain_language_block.sh` · `shared/tests/test_window_phrases.sh` — 부록 T1 「규칙 문장을 무는 확인」 의 이 두 파일 행
- Modify: 부록 T1 · T2 에서 「무는 것」 이 `plain-language.md` 인 그 밖의 행(`test_critiquing_artifacts_skill.sh` · `plugins/spec-distill/tests/test_roadmap_write.sh` 의 해당 행)

**Interfaces:**
- Produces: 5행의 새 문장 둘 — 「설명에는 그 선택지의 뜻과 고르면 일어날 일을 지금 상황의 내용으로 쓴다.」 · 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다 — 질문에서도, 질문 없이 권하는 글에서도.」 Task 7 이 지휘자 규칙에서 이 문장을 가리킨다.

- [ ] **Step 1: 테스트 행을 부록대로 고친다** — 지우기 행은 지우고, 「여럿이면 모두, 이유는」 부재 락(23행)은 둔다(부록 「계획이 정한 판정」).
- [ ] **Step 2: 고친 테스트가 지금 글에서 실패하는지 본다** — Run: `bash shared/tests/test_plain_language_block.sh`. Expected: 지운 문장을 더는 무는 단언이 없으므로 통과한다(이 과제는 줄이기 · 지우기라 실패를 볼 새 단언이 없다 — `docs/testing.md` 「망가뜨려 보기」 의 「그 밖에 새로 쓰거나 고친 확인」 줄에 해당하지 않는다).
- [ ] **Step 3: `plain-language.md` 를 설계 §1 표대로 고친다** — 뺀 문장 다섯 · 더한 문장 둘 · 12행 예시 줄 삭제. 5행에 그대로 남는 문장 넷(설계 §1 표 아래 목록)을 글자 그대로 둔다.
- [ ] **Step 4: 돌린다** — Run: `bash shared/tests/test_plain_language_block.sh` · `bash shared/tests/test_window_phrases.sh` · `bash shared/tests/test_copy_of_contract.sh` · `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `bash plugins/spec-distill/tests/test_roadmap_write.sh`. Expected: 모두 통과.
- [ ] **Step 5: 변경이 §1 표뿐인지 본다(AC1)** — Run: `git diff -U0 shared/style/plain-language.md`. Expected: 2 · 5 · 12행만 바뀌고, 뺀 · 더한 글자가 §1 표와 같다.
- [ ] **Step 6: removed-tests 줄 · 커밋**

```bash
git add shared/style/plain-language.md shared/tests/test_plain_language_block.sh shared/tests/test_window_phrases.sh plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh plugins/spec-distill/tests/test_roadmap_write.sh docs/removed-tests.md
git commit -m "docs(shared): 공통 지침에서 얻음 · 내줌 꼴과 추천 표시 규칙을 걷는다"
```

---

### Task 3: `docreview_ask.py` 의 질문 재료(§5)

**AC:** AC7 · AC10

**Files:**
- Modify: `shared/docreview/scripts/docreview_ask.py:38-67,174-207`
- Modify: `shared/docreview/scripts/docreview_state.py` — `_ask_bundles` 의 `keep_label` 키(2669 · 2682 · 2685 근처) · 2630 근처 주석
- Modify: `shared/docreview/references/reviewing-document.md` — 부록 C 「reviewing-document(설계 §5)」 의 RD:43 바뀐 뒤 문단과 C 표 2 · 3 의 RD 행
- Test: `shared/tests/fixtures/docreview/cases_ask.sh` — 부록 T1 「cases_ask.sh」 행(고친다 9 · 지우기 2)과 135행(줄 이름)
- Test: `shared/tests/test_docreview_round_gate_split.sh` — 부록 T1 의 그 파일 행

**Interfaces:**
- Produces:
  - `FIXED_DESC: dict[str, str]` — 키 일곱(`hold` · `post_adopt` · `post_reject` · `extra_open` · `extra_skip` · `to_options` · `approve_with_open`)은 그대로, 값은 지금 짝의 앞쪽 평문 그대로(`approve_with_open` 은 `%d` 하나).
  - `fixed_desc_line(label: str, key: str, n: int | None = None) -> str` — 「<라벨> = <평문>」.
  - `render_material(...)` 의 줄 이름: 「고정 설명: 」 → 「고르면: 」. `APPROVE_TAIL_HEAD = "승인 선택지 고르면: "`.
  - 지운다: `KEEP_GAIN` · 「고정 얻음: 」 줄 · 묶음 dict 의 `keep_label` 키(`render_material` docstring 의 키 목록에서도).

- [ ] **Step 1: 기대를 고친다** — `cases_ask.sh` 에서
  - 「고정 설명: X = 평문 | 얻음: … · 내줌: …」 단언을 「고르면: X = 평문」 으로(86 · 134 · 135 · 179 · 180 · 190).
  - 191 → `assert_contains "$m" "승인 선택지 고르면: 열린 지적 ${n}개를 두고 진행 = 열린 지적 ${n}개를 둔 채 다음 단계 질문으로 간다"`.
  - 「고정 얻음」 단언(85 · 153)은 지우고 `assert_not_contains "$m" "고정 얻음: "` · `assert_not_contains "$m" "얻음:"` · `assert_not_contains "$m" "내줌:"` 을 둔다(136 의 사후 결정 단언은 묶음 전체로 넓힌다).
  - 양의 짝: 「고르면: 」 줄이 묶음마다 한 줄 이상 있다는 단언을 같은 케이스에 둔다(부재 단언 셋의 짝).
- [ ] **Step 2: 실패를 본다** — Run: `bash shared/tests/test_docreview_ask.sh`(`cases_ask.sh` 를 싣는 러너). Expected: 바꾼 단언들이 「고정 설명」 글자 때문에 실패한다.
- [ ] **Step 3: `docreview_ask.py` · `docreview_state.py` 를 고친다** — 위 Interfaces 대로. `FIXED_DESC` 머리 주석의 「(평문, 얻음 · 내줌)」 을 「엔진이 그 선택으로 하는 일 한 문장」 으로.
- [ ] **Step 4: 통과를 본다** — 같은 러너 · `bash shared/tests/test_docreview_round_gate_split.sh`. Expected: 통과.
- [ ] **Step 5: `reviewing-document.md` 를 부록 C 대로 고친다** — RD:43 문단 전체를 바뀐 뒤 글로, 표 2 · 3 의 RD 행(지시 문장 · 떼기 문장)대로. 「줄일 때의 규칙 넷」 과 길이 기준(기본 110자)은 그대로다.
- [ ] **Step 6: 스크립트 출력에 표지가 없는지 본다(AC7 앞 절반)** — Run: `git grep -n '얻음:\|내줌:' -- shared/docreview/scripts/docreview_ask.py shared/docreview/scripts/docreview_state.py`. Expected: 0.
- [ ] **Step 7: 커밋**

```bash
git add shared/docreview/scripts/docreview_ask.py shared/docreview/scripts/docreview_state.py shared/docreview/references/reviewing-document.md shared/tests/fixtures/docreview/cases_ask.sh shared/tests/test_docreview_round_gate_split.sh docs/removed-tests.md
git commit -m "refactor(docreview): 질문 재료의 고정 설명을 엔진이 하는 일 한 문장으로 줄인다"
```

---

### Task 4: `seed_edit_screen.py` 의 설명(§5)

**AC:** AC7 · AC10

**Files:**
- Modify: `plugins/spec-distill/scripts/seed_edit_screen.py:299-317`
- Test: `plugins/spec-distill/tests/test_seed_edit_screen.sh` — 부록 T2 「test_seed_edit_screen.sh」 행(고친다 7 · 두다 4)

**Interfaces:**
- Produces:
  - `KEEP_HEAD = "%s · 고친 이유(저자가 댐): "` · `KEEP_TAIL` 은 지운다.
  - `REVERT_DESC = "기준 사본의 글로 돌아가고, 지적을 고친 편집이면 그 지적은 안 고친 채 남는다"`(설계 §5 의 글자).
  - `keep_desc(v: dict, width: int) -> str` — `head + docreview_advice.clip(v["reason"], room)`, `room = max(width - len(head), REASON_MIN)`.
  - `_unmark` 를 지운다. 고치지 않는다: 라벨의 「 (권장)」 · 권장을 앞에 놓는 순서 · `RECOMMEND_NOTE` · 권장을 붙이지 못할 때의 알림(385 · 387).

- [ ] **Step 1: 기대를 고친다**
  - 488–489: `REVERT='기준 사본의 글로 돌아가고, 지적을 고친 편집이면 그 지적은 안 고친 채 남는다'` · `KEEP_GIVE` 를 지운다.
  - 491 · 496 · 544: 기대 설명 = `"${SUM1} · 고친 이유(저자가 댐): <그 케이스의 이유>"`(끝의 ` · ${KEEP_GIVE}` 없음).
  - 511: 끝 판정을 `.endswith("…")` 로.
  - 515–519: 기대 = `"${SUM1} · 고친 이유(저자가 댐): 저자가 댄 지적 x) · 내줌: 없음 · (y 은 원장에서 …"` — 이유의 「내줌:」 이 공백 없이 그대로 실린다. 518 의 꼴 단언은 `(d[...]["description"].count("얻음:"), d[...]["description"].count("내줌:"))` == `(0, 1)` 로(스크립트가 스스로 쓴 표지 0 · 이유에서 온 것 1).
  - 548–551 `form_bad` 는 「스스로 쓴 표지가 없다」 로 뒤집는다: 설명이 `"얻음: "` 으로 시작하는 선택지 수 == 0(q5 · q9 · q1).
  - 권장 조건 · 순서 · 알림을 무는 「두다」 행은 그대로 둔다.
- [ ] **Step 2: 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_seed_edit_screen.sh`. Expected: 위 단언들이 「얻음: 편집이 남는다」 글자 때문에 실패하고, 권장 조건 단언은 통과한다.
- [ ] **Step 3: `seed_edit_screen.py` 를 고친다** — Interfaces 대로.
- [ ] **Step 4: 통과를 본다** — 같은 명령 · `bash plugins/spec-distill/tests/test_framing_review_contract.sh`. Expected: 통과. 설명 길이 단언(500 · 504 · 546)이 그대로 통과한다.
- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/seed_edit_screen.py plugins/spec-distill/tests/test_seed_edit_screen.sh
git commit -m "refactor(spec-distill): seed 편집 화면 설명에서 얻음 · 내줌 표지를 걷는다"
```

---

### Task 5: 측정 도구(§8)

**AC:** AC11 · AC10

**Files:**
- Modify: `tools/plain-language/measure_questions.py:11,159-171,222-224` · `tools/plain-language/README.md` · `tools/plain-language/test_measure_questions.py` — 부록 T1 「tools/plain-language/」 행

**Interfaces:**
- Produces: 요약 dict 키에서 `recommended_all_tradeoff` 가 빠진다. 출력 줄은 `"질문 %d개 가운데 창 밖을 가리키는 문구가 든 것 %d · 추천이 있는 것 %d"` 뒤에 지금 줄의 나머지(리뷰 결정 · 「전문」 줄)를 그대로 잇는다.

- [ ] **Step 1: 테스트를 고친다** — 비율 케이스를 지우고(부록 T1 `지우기`), 남은 값(창 밖 문구 · 추천이 있는 것 · 리뷰 결정 · 「전문」 줄)의 기대에서 괄호 「(모든 설명에 얻음 · 내줌이 있는 것 N)」 만 뺀다. 남은 값의 수는 그대로다(설계 테스트할 자리 셋째 행).
- [ ] **Step 2: 실패를 본다** — Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/plain-language -p test_measure_questions.py`. Expected: 출력 줄 기대가 괄호 때문에 실패한다.
- [ ] **Step 3: `measure_questions.py` 를 고친다** — 11행 docstring 줄 · 159 의 키 · 170–171 의 계산 · 222–224 출력 구절.
- [ ] **Step 4: 통과를 본다** — 같은 명령 · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s plugins/spec-distill/tests -p test_session_record.py`. Expected: 통과.
- [ ] **Step 5: README 두 줄을 부록 T1 행대로 고친다** — 도구가 내는 값을 설명하는 줄에서 비율을 빼고, 다시 잴 때의 기준에서 그 항목을 지운다(AC11).
- [ ] **Step 6: 커밋**

```bash
git add tools/plain-language/measure_questions.py tools/plain-language/test_measure_questions.py tools/plain-language/README.md docs/removed-tests.md
git commit -m "refactor(tools): 질문 측정에서 얻음 · 내줌 비율 값을 지운다"
```

---

### Task 6: 옮김 대조 역할 파일(보안 갈래 · AC8)

**AC:** AC8 · AC10

**Files:**
- Modify: `plugins/spec-distill/agents/relay-checker.md` — 설계 「역할 파일 문장」 표 다섯 자리, 칸의 글자 그대로(부록 D 「plugins/spec-distill/agents/relay-checker.md」)
- Test: `plugins/spec-distill/tests/test_epic_conductor_skill.sh` 104–117 — 부록 T2 「test_epic_conductor_skill.sh」 행

**Interfaces:**
- Consumes: 설계 「역할 파일 문장」 표의 승인 줄(2026-12-03 — 「표대로 바꾼다」). 그 줄이 설계에 없으면 멈춘다.

- [ ] **Step 1: 기대를 새 문장으로 고친다** — 104–108 · 109–117 이 옛 문장(꼬리를 뗀 라벨 · 출처 없는 꼬리 · 두 경우)을 무는 단언을, 표의 「바꿈」 칸 글자를 글자 그대로 무는 단언으로 바꾼다. 옛 문장 셋(「꼬리를 뗀 라벨」 · 「출처 없는 꼬리」 · 「꼬리를 더해도 되는 두 경우」)의 부재 단언을 함께 둔다.
- [ ] **Step 2: 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`. Expected: 새 문장 단언이 실패한다.
- [ ] **Step 3: 역할 파일을 표대로 고친다** — description · 볼 것 3 · 4 · 5 · 「지휘자가 만든 질문」 문단. 그 밖의 문장(맡는 일 · 입력 · 볼 것 1 · 2 · 내는 것 · 확인 못 함)과 `tools:` 는 글자 그대로다. 37행의 「1–4 를 대조 대상 아님」 은 표 밖이라 그대로 둔다(부록 「계획이 정한 판정」).
- [ ] **Step 4: 통과를 보고, 역할 파일만 커밋한다**

```bash
bash plugins/spec-distill/tests/test_epic_conductor_skill.sh
git diff --name-only   # relay-checker.md 와 test_epic_conductor_skill.sh 둘만
git add plugins/spec-distill/agents/relay-checker.md
git commit -m "fix(spec-distill): 옮김 대조가 라벨을 표시까지 글자 그대로 견주게 한다"
git show --stat HEAD   # 파일 하나
```

- [ ] **Step 5: 변이 넷과 양성 대조(`docs/testing.md` 「망가뜨려 보기」 보안 갈래 줄)** — 커밋한 뒤, `cp` 로 만든 역할 파일 사본을 테스트가 읽게 하지 않고 실제 파일을 고쳐 돌린 뒤 `git checkout HEAD -- plugins/spec-distill/agents/relay-checker.md` 로 되돌린다(되돌린 뒤 `git diff HEAD --stat` 이 비었는지 본다).
  - 삭제: 볼 것 3 의 새 문장을 지운다 → RED.
  - 추가: 볼 것 4 에 옛 문장 「꼬리를 더해도 되는 두 경우」 를 되살린다 → RED.
  - 반전: 볼 것 3 의 「빠졌거나 원문에 없던 표시가 붙었으면 어긋남이다」 를 「… 붙어도 일치다」 로 → RED.
  - 형태: 볼 것 5 의 「원문 라벨 글자 그대로」 를 「원문 라벨」 로 → RED.
  - 양성 대조: 볼 것 1 의 문장(이 과제가 무는 글자 밖)을 한 낱말 바꾼다 → 이 단언들은 GREEN(계측기가 다른 글자에 반응하지 않는다). 변이 넷이 모두 RED 이고 양성 대조가 GREEN 이어야 한다. 하나라도 어긋나면 단언을 고친다.
- [ ] **Step 6: 테스트 커밋**

```bash
git add plugins/spec-distill/tests/test_epic_conductor_skill.sh
git commit -m "test(spec-distill): 옮김 대조 역할 파일의 새 볼 것을 글자로 문다"
```

---

### Task 7: 지휘자가 옮기는 질문(§6)

**AC:** AC2 · AC3 · AC10

**Files:**
- Modify: `R/conductor-dispatch.md` `## 사람 자리`(57 근처) · `R/conducting-manual.md` 4번(14) · `R/conducting-step-*.md` · `EC/SKILL.md` `## 보이기`(157) — 부록 D 「§6」 의 바뀐 뒤 글 그대로
- Test: `plugins/spec-distill/tests/test_conducting_reference.sh` · `test_conductor_dispatch_reference.sh` — 부록 T2 의 그 파일 행(고친다 3 · 줄이기 1)

**Interfaces:**
- Consumes: Task 2 의 공통 지침 문장 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다」(지휘자 의견 줄의 대가 구절을 지운 근거).

- [ ] **Step 1: 기대를 고친다** — 「사용자 답은 원문 라벨 글자 그대로」 · 「지휘자는 라벨에 표시를 더하지 않는다」 를 무는 단언으로. `test_conducting_reference.sh:126–128` 의 부재 락이 「승인 — 계획 담당자에게」 를 막고 있다 — 부록 T2 행대로 그 락이 꼬리 달린 옛 글자(「승인 — 계획 담당자에게 (권장)」)만 막게 고친다.
- [ ] **Step 2: 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_conducting_reference.sh; bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`. Expected: 새 문장 단언이 실패한다.
- [ ] **Step 3: 글을 부록 D 「§6」 대로 고친다** — 「지휘자 의견:」 은 선택지 밖 한 줄 · 원문은 늘 붙인다 · 「지휘자가 만든 질문」 표시 · 옮김 기록은 그대로다.
- [ ] **Step 4: 통과를 본다** — 같은 명령 둘 · `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`. Expected: 통과.
- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/references/conducting-manual.md plugins/spec-distill/references/conducting-step-*.md plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/tests/test_conducting_reference.sh plugins/spec-distill/tests/test_conductor_dispatch_reference.sh
git commit -m "docs(spec-distill): 지휘자가 옮긴 질문의 라벨에 표시를 더하지 않는다"
```

이 과제는 그 파일들의 §6 자리만 고친다. 같은 파일의 표 1 · 2 · 3 행은 Task 12 가 고친다.

---

### Task 8: 끄는 스위치 질문 9곳(보안 갈래 · AC4)

**AC:** AC4 · AC10

**Files:**
- Modify: 진입 skill 아홉의 끄는 스위치 줄 — PA:35 · AC:22 · QP:23 · `context-build/SKILL.md:24` · `EC/SKILL.md:22` · IS:24 · SR:27 · DR:20 · ST:22(부록 A · B · C · D 표 1 의 「끄는 스위치」 행 — 바뀐 뒤 글)
- Test: `shared/tests/test_switch_tables.sh` — 부록 T1 「test_switch_tables.sh — 보안 갈래」 행과 「switch 케이스표」

**Interfaces:**
- Produces: 아홉 줄의 꼴 — 「… 계속할까?` · 선택지 `계속한다` · `멈춘다`. 추천을 달지 않는다 — …」(설명 괄호 없음, 질문 문장 · 선택지 이름 · 구절은 글자 그대로).

- [ ] **Step 1: 기대를 고친다** — 케이스표의 바뀐 뒤 기대(9곳, 케이스마다 G1 안의 플러그인 이름만 다르다)로.
- [ ] **Step 2: 실패를 본다** — Run: `bash shared/tests/test_switch_tables.sh`. Expected: 9곳 단언이 설명 괄호 때문에 실패한다.
- [ ] **Step 3: 아홉 줄에서 설명 괄호만 지운다.**
- [ ] **Step 4: 통과를 본다** — 같은 명령. Expected: 통과.
- [ ] **Step 5: 변이 넷과 양성 대조** — 변이마다 PA(`plugins/plugin-audit/skills/plugin-audit/SKILL.md`)를 `$TMPDIR/pa-keep.md` 로 복사해 두고 35행을 고쳐 `bash shared/tests/test_switch_tables.sh` 를 돌린 뒤 `cp "$TMPDIR/pa-keep.md"` 로 되돌린다. 끝나면 `cmp` 로 되돌린 파일이 복사본과 같은지 본다.
  - 삭제: 「추천을 달지 않는다」 구절을 지운다 → RED.
  - 추가: 「계속한다」 에 「 (권장)」 을 붙인다 → RED.
  - 반전: 선택지 차례를 `멈춘다` · `계속한다` 로 → RED.
  - 형태: 질문 문장의 「계속할까?」 를 「진행할까?」 로 → RED.
  - 양성 대조: 같은 줄의 질문 문장 앞 글(「이 절이 다른 모든 절보다 먼저 돈다」)을 한 낱말 바꾼다 → 이 9곳 단언은 GREEN.
- [ ] **Step 6: 커밋**

```bash
git add plugins/plugin-audit/skills/plugin-audit/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-status/SKILL.md shared/tests/test_switch_tables.sh
git commit -m "docs: 끄는 스위치 질문에서 박힌 설명만 걷는다"
```

---

### Task 9–12 공통 걸음(글 묶음 A–D)

묶음마다 같은 걸음이다. 묶음의 파일과 테스트 행은 과제마다 적었다.

1. **테스트 행을 고친다** — 부록 T1 · T2 에서 「무는 것」 이 이 묶음의 파일인 행만. `줄이기` 는 이름 · 순서 확인을 두고 「(권장)」 · 설명 글자만 뺀다. `지우기` 는 지우고 removed-tests 재료를 적어 둔다. `두다` 는 손대지 않는다.
2. **글을 부록의 묶음 표대로 고친다** — 표 1(설명) · 표 2(「(권장)」 · 지시 문장 · 차례를 정해 둔 질문) · 표 3(떼기 문장)의 「바뀐 뒤」 글자 그대로. `절차로 옮긴다` 행은 옮길 문장을 적힌 자리에 넣는다(AC5). `알림으로 남긴다` 행은 「<이름>의 설명에는 <그 사실>을 싣는다」 문장을 넣는다. 끄는 스위치 행은 Task 8 이 이미 했다 — 건너뛴다.
3. **묶음 안의 남은 표지를 본다** — Run: `git grep -nE '얻음:|내줌:|첫 자리로 옮기고 라벨 끝에|\(권장\)' -- <묶음 파일들>`. Expected: 「(권장)」 은 AC3 이 허락한 셋(seed 편집 화면을 설명하는 문장 · §4 가 남긴 떼기 문장과 그 예시 · steelman 의 「접미사는 붙이지 않는다」)만 남고, 나머지는 0.
4. **그 묶음 파일을 부르는 테스트를 돌린다** — 과제의 Run 목록. Expected: 모두 통과.
5. **removed-tests 줄 · 커밋** — 묶음 파일 · 고친 테스트 · `docs/removed-tests.md` 를 pathspec 으로.

### Task 9: 글 묶음 A — quality-gates · plugin-audit · project-init

**AC:** AC2 · AC3 · AC5 · AC10

**Files:** PI · PA · E2E · AC · QP(부록 A). 테스트: `plugins/project-init/tests/test_command_contract.py` · `plugins/plugin-audit/tests/test_skill_orchestration.py` · `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`(43 · 187 부재 락은 둔다 · 44 는 「실행」 알림 문장으로 고친다 · 45 는 지운다).

- 알림으로 남기는 자리: AC 「실행」(설계 §2 — 「「실행」의 설명에는 codex 를 쓸 수 있으면 대상 파일 내용이 바깥 프로그램에 넘어간다는 사실을 싣는다」) · E2E 실행 승인 문장 둘(그대로) · 사용자 답(질문 2)으로 고른 PI 238 「옮기기」 · PA 67–68 「여섯 축 전부」 · 「축 골라서」(부록 A 그 행의 문장).
- 제품 기본값 행(PI 115 「Squash merge 를 권한다」 · PI 128 「`release/v*` 를 권한다」)은 라벨 밖 문장까지 걷는다(설계 §3 · 결정 B1).
- Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s plugins/project-init/tests -p test_command_contract.py` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s plugins/plugin-audit/tests -p test_skill_orchestration.py` · `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `bash plugins/quality-gates/tests/test_lowered_gate_wiring.sh` · `bash shared/tests/test_invocation_surface.sh`.
- 커밋: `docs(qg,audit,init): 선택지 설명과 추천 꼬리를 걷는다`.

### Task 10: 글 묶음 B — context-build · 게이트 reference

**AC:** AC2 · AC3 · AC5 · AC6 · AC10

**Files:** `context-build/SKILL.md` · `references/finishing.md` · `saturation.md` · `state-file.md` · `steelman.md` · `R/trivia-escape.md` · `R/redecompose.md` · `R/existing-first.md` · `R/proceed-gate.md`(부록 B). 테스트: 부록 T2 에서 이 파일들을 무는 행(`test_end_gates.sh` · `test_first_cell_finishing.sh` · `test_interview_state_flow.sh` · `test_proceed_gate_adopters.sh` · `test_saturation_reference.sh` · `test_seed_at_path_handoff.sh` · `test_superpowers_presence.sh` · `test_review_handoff_order.sh` · `test_decompose_surface.sh` · `test_distortion_devices.sh` · `test_plain_gate_templates.sh` · `test_conducting_interview_stage.sh` · `test_entry_guidance.sh` · `test_finish_pr_merge.sh` 의 해당 행).

- steelman 「질문」 문단은 부록 B 「steelman 「질문」 문단」 의 바뀐 뒤 문단 그대로다(AC6 — 이름 · 고정 순서 · 출처 표시 · 「추천을 첫 자리로 옮기지 않는다」 · 「접미사는 붙이지 않는다」 는 그대로, 설명 넷의 고정 문장과 「보완을 고른 뒤 … 내줌에 담지 않는다」 는 지우고, 그때의 대안과 버려질 전제를 담아 쓴다는 문장을 더한다).
- `existing-first.md` — 「맞는 후보가 있으면 그 위에서 짓는 안을 권한다」(설계 §3 · D3.3). 되묻기 — 「모델의 추측을 선택지 하나로 둔다」.
- `proceed-gate.md` 압축 게이트(「순서가 고정이다」)에는 지시 문장을 지운 자리에 「추천을 첫 자리로 옮기지 않는다」 를 남긴다(설계 §3 · B2).
- 상태 파일 «추천: …» 칸 값의 「첫 선택지」 → 「권한 선택지 이름」(설계 §3 「그대로 둔다」).
- 사용자 답(2026-12-05)대로 — `/compact` · `/new` 뒤 넘어가는 맥락의 설명은 지우고 절차로 옮기지 않는다(질문 4) · 「기록부터 가린다」 에는 알림 문장을 두지 않는다(질문 2) · 둘째 질문의 「<모델의 제안>」 에는 권하는 문장을 두지 않는다(질문 3).
- `test_first_cell_finishing.sh` 85–89 · 142–143 은 보안 갈래 — 「「기록부터 가린다」를 권한다」 를 문다. 고친 뒤 변이 넷과 양성 대조를 Task 8 Step 5 꼴로 본다.
- Run: 위 테스트 파일마다 `bash plugins/spec-distill/tests/<파일>` · `bash plugins/spec-distill/tests/test_reviewing_brief_skill.sh`.
- 커밋: `docs(spec-distill): 컨텍스트 쌓기와 게이트 글에서 선택지 설명과 추천 꼬리를 걷는다`.

### Task 11: 글 묶음 C — intent-sync · 리뷰 skill · 로드맵 skill

**AC:** AC2 · AC3 · AC5 · AC10

**Files:** IS · SR · RB · DR · PM · ST · `R/docreview-profiles/brief.md` · `design-doc.md`(부록 C — RD 는 Task 3 이 했다). 테스트: 부록 T2 에서 이 파일들을 무는 행(`test_framing_raw_source.sh` — 겹침 핀 · 설명 단언 지우기, 절차 단언 둔다 · `test_ledger_wiring.sh` · `test_request_framing_open.sh` · `test_reviewing_brief_skill.sh` · `test_spec_review_bundle.sh` · `test_finish_pr_merge.sh` · `test_parallel_recommend_docs.sh` · `test_qg_review_readable.sh` 의 해당 행).

- §4 가 남기는 떼기 문장: `intent-sync/SKILL.md` 의 seed 편집 화면 답 읽기 · `begin-round --extra-approval` 로 넘기는 `reviewing-brief/SKILL.md` · `spec-review/SKILL.md` 자리(부록 C 표 3 의 `남긴다` 행).
- RB 「멈춘다」 는 권하는 문장을 남긴다(사용자 답 질문 3) — 「「멈춘다」를 권한다.」 를 RB:255 선택지 나열 바로 뒤에 넣고, `test_reviewing_brief_skill.sh:150–152` 를 이름 둘과 그 문장으로 고친 뒤 보안 갈래로 변이 넷과 양성 대조를 Task 8 Step 5 꼴로 본다(부록 「계획이 정한 판정」 T2 물음 4).
- IS 1137 「<모델의 제안>」 은 꼬리만 떼고 권하는 문장을 남기지 않는다(사용자 답 질문 3). `test_request_framing_open.sh:102–103` 은 줄이기 — 차례 문장의 「`(권장)`」 만 뺀다.
- Run: 위 테스트 파일마다 `bash plugins/spec-distill/tests/<파일>` · `bash shared/tests/test_docreview_round_gate_split.sh`.
- 커밋: `docs(spec-distill): 인터뷰와 리뷰 · 로드맵 글에서 선택지 설명과 추천 꼬리를 걷는다`.

### Task 12: 글 묶음 D — 지휘자

**AC:** AC2 · AC3 · AC5 · AC10

**Files:** `R/conducting-manual.md` · `R/conducting-step-*.md` · `R/conducting-team.md` · `R/conductor-dispatch.md` · `R/conductor-state-branch.md` · `R/team-files.md` · `EC/SKILL.md` · `EC/references/qg-review.md`(부록 D 표 1 · 2 · 3 — §6 자리는 Task 7 이 했다). 테스트: 부록 T2 에서 이 파일들을 무는 행(`test_conducting_loop.sh` · `test_qg_review_reference.sh` · `test_ledger_wiring.sh` · `test_parallel_recommend_docs.sh` · `test_conducting_interview_stage.sh` 의 해당 행). `fixtures/team_repo.sh` · `fixtures/conductor-e2e/roadmap.md` 와 기록 줄 픽스처는 둔다.

- `qg-review.md` 의 답 값 떼기 문장 두 곳은 「(권장)」 · 「(Recommended)」 꼬리를 둘 다 떼라는 부록 D 표 3 의 글자로(설계 §4). 질문 셋(「아래 셋을 이 차례로」)에는 「추천을 첫 자리로 옮기지 않는다」 를 남긴다(설계 §3 · B2).
- `team-files.md` 의 승인 기록 줄 대조 두 곳의 떼기 문장은 남긴다(설계 §4).
- `conductor-state-branch.md` — 「수가 모두 0 이면 「지운다」 를, 아니면 「남겨 둔다」 를 권한다」 조건 문장을 남긴다(설계 §3). 154 「지운다」 에는 알림 문장 「「지운다」 의 설명에는 원격 상태 브랜치가 지워진다는 것을 싣는다.」 를 더한다(사용자 답 질문 2).
- 「읽기만」 을 권하던 두 자리(step-1:5 · EC/SKILL:82)는 「「읽기만」 을 권한다.」 를 남긴다(안전).
- Run: 위 테스트 파일마다 `bash plugins/spec-distill/tests/<파일>` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s plugins/spec-distill/tests -p 'test_qg_review_state*.py'` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s plugins/spec-distill/tests -p test_human_lines.py`.
- 커밋: `docs(spec-distill): 지휘자 글에서 선택지 설명과 추천 꼬리를 걷는다`.

---

### Task 13: 문서 · 판(§9)

**AC:** AC13 · AC10

**Files:**
- Modify: `plugins/spec-distill/README.md` — 세 곳: 박힌 꼬리를 라벨에 적은 두 줄(게이트 요약의 「이어서 <다음 단계> (권장)」 · 동시 리뷰 표지의 「그만둠 (권장)」) · 옮김 대조가 「(권장)」 을 대조한다는 설명 · 지운 검사(`test_ask_recommendation.sh`)의 한계 공시(423 근처)
- Modify: 넷의 `.claude-plugin/plugin.json`(`version` minor) · `CHANGELOG.md`(`Changed` · `Removed`)
- Modify: `docs/removed-tests.md` — 「PR (열기 전)」 을 PR 번호로(PR 을 연 뒤)

- [ ] **Step 1: README 세 곳을 새 꼴로 고친다** — 라벨의 꼬리를 떼고, 옮김 대조는 「라벨을 표시까지 글자 그대로 견준다」 로, 한계 공시 줄은 지운다.
- [ ] **Step 2: 판을 올린다** — 그때의 기본 브랜치(`git show origin/main:plugins/<X>/.claude-plugin/plugin.json`)의 판 위에서 minor 하나. 같은 판으로 올린 열린 PR 이 있으면(「열린 PR 과 견주는 차례」) 리더에게 알린다 — 판 번호는 PR 을 열 때 리더가 정한다.
- [ ] **Step 3: CHANGELOG** — 넷 모두 `## [<판>] — <날짜>` 아래 `Changed`(선택지 설명을 모델이 그때 쓴다 · 추천 표시를 질문 도구 기본 안내에 맡긴다 · 지휘자가 옮긴 질문 라벨에 표시를 더하지 않는다 — 해당 플러그인 몫만) · `Removed`(추천 표시 검사 장치와 질문 자리 목록 · 측정 도구의 얻음 · 내줌 비율 — 기다리는 기간 없이 지운다, 사용자가 정한 재건 — 설계 §9). spec-distill 은 역할 파일 변경을 `Changed` 에 밝힌다.
- [ ] **Step 4: 돌린다** — Run: `bash shared/tests/test_invocation_surface.sh` · `bash shared/tests/test_copy_of_contract.sh` · `bash plugins/spec-distill/tests/test_readme_sync.sh`. Expected: 통과.
- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/README.md plugins/*/.claude-plugin/plugin.json plugins/*/CHANGELOG.md
git commit -m "docs: 플러그인 넷의 판을 올리고 선택지 설명 정리를 적는다"
```

---

### Task 14: 끝 확인

**AC:** AC2 · AC3 · AC4 · AC8 · AC9 · AC10 · AC12 · AC14

- [ ] **Step 1: AC2 · AC3 · AC9 grep**

```bash
S=('plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'shared/docreview/references/*')
git grep -nE '얻음:|내줌:' -- "${S[@]}"                       # 0
git grep -nE '얻음|내줌' -- "${S[@]}"                          # 「다른 뜻 — 둔다」 행(부록)만
git grep -n '첫 자리로 옮기고 라벨 끝에' -- "${S[@]}"           # 0
git grep -n '(권장)' -- "${S[@]}"                              # AC3 의 셋만
git grep -n '첫 자리에 둔다' -- plugins/spec-distill/references/existing-first.md   # 0
git grep -n '추천을 첫 자리로 옮기지 않는다' -- "${S[@]}"       # steelman · proceed-gate 압축 게이트 · qg-review 질문 셋
git grep -nE 'ask_recommendation|ask-sites' -- . ':!docs/superpowers' ':!docs/qg-intent-answers' ':!docs/removed-tests.md' ':!*CHANGELOG.md'   # 0
```

- [ ] **Step 2: AC4 를 견준다** — Task 0 Step 3 의 명령을 `ac4-after.txt` 로 다시 돌리고 `diff "$TMPDIR/ac4-before.txt" "$TMPDIR/ac4-after.txt"`. Expected: 같다(그 명령은 `-o` 라 줄 번호가 없다 — 「경로:구절」 만 견준다).
- [ ] **Step 3: 설계 Verification Plan 4 의 파일을 돌린다** — 이 브랜치가 고친 테스트 파일 전부(`git diff --name-only $(git merge-base HEAD origin/main) -- '*tests*'`) · `shared/tests/test_switch_tables.sh` · `shared/tests/test_copy_of_contract.sh` · `shared/tests/test_invocation_surface.sh` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`. Expected: 모두 통과. 실패하면 이름과 줄을 적는다.
- [ ] **Step 4: 평가 케이스 둘(`docs/testing.md` 「평가」 — roadmap-status skill 을 고쳤다)** — Run: `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case 'roadmap-status-arg-*'`. Expected: 끝 줄 `plugin-evals: 통과 · 케이스 2/2 · …`. 그 요약 줄을 PR 본문에 싣는다. 돌지 못하면(격리 세션 등) 「평가를 돌리지 못했다 — <이유>」 를 싣고, 지휘 흐름에서는 리더가 돌린다.
- [ ] **Step 5: 결정론 검사와 validate(설계 Verification Plan 6)** — 플러그인 넷마다 `claude plugin validate plugins/<X>` · `plugins/plugin-audit/skills/plugin-audit/SKILL.md` 의 결정론 단계가 부르는 스크립트(`plugins/plugin-audit/scripts/check-plugin-structure.sh` · `check-law2.py` 등 — 그 SKILL 이 적은 호출 그대로). Expected: 경고 · 실패 0, 있으면 적는다.
- [ ] **Step 6: 손 확인(AC12)** — 이 브랜치의 플러그인을 실어(격리 설치 — `CLAUDE_CONFIG_DIR=<빈 tmp>` 에 이 worktree 를 마켓플레이스로 등록) 끄는 스위치가 아닌 질문 둘 이상을 실제로 띄운다. 하나는 박힌 설명이 있던 자리다(권하는 자리: plugin-audit 의 축 고르기 · spec-review 의 승인 게이트). 화면의 선택지 이름과 설명을 글자 그대로 적어 PR 본문에 싣는다. 설명이 비거나 절차와 다른 사실이 나오면 머지하지 않고 그 자리의 절차 문장을 고친다(설계 되돌아오는 길). 보는 것 하나를 더 적는다 — 설명에 그때의 상황(예: 미룬 지적의 이름 · 고른 축의 수)이 드러나는지. 이것은 통과 조건이 아니라 기록이다(수용 기준을 바꾸지 않는다). 구현 담당자가 못 띄우면 리더가 한다.
- [ ] **Step 7: 마지막 전체 리뷰** — 실행 방식의 마지막 전체 리뷰에 설계 `## Acceptance Criteria` 의 AC1–AC14 를 그대로 싣고, 리뷰가 AC 마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거>` 로 보고하게 한다. 같은 리뷰가 설계 `## 있는 것 검토` 가 고른 것(질문 도구의 추천 안내 · 설명 칸 정의 · `human_lines.py` 꼬리 떼기 · `docreview_ask.py` 평문 · skill 절차 문장 · `docs/testing.md` 지우기 절차)을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻는다. Review Focus 1 의 표본 확인도 싣는다. 역할 파일과 끄는 스위치 질문의 변경은 보안 리뷰가 보게 한다(AC8 — 품질 게이트를 PR 에 돌린다, 설계 Verification Plan 7). 리뷰의 AC 보고는 git 이 추적하지 않는 `$TMPDIR/ac-report.md` 에 적는다.
- [ ] **Step 8: 미룸 · 대조** — 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. PR 을 만들기 전에 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-03-choice-description-cleanup-design.md "$TMPDIR/ac-report.md"` 를 돌려 경고를 사용자에게 보인다.
- [ ] **Step 9: PR 본문 재료** — 케이스 단위 지울 테스트 표(부록 T1 · T2 의 지우기 · 줄이기 행) · 역할 파일 변경을 밝히는 줄 · 손 확인 화면 · 평가 요약 줄 · 보안 리뷰 결과. 사람에게 쓰는 글 규칙(첫 줄에 상태 · 번호와 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 · 끝에 할 일)을 지킨다.

---

## 열린 PR 과 견주는 차례

계획을 쓴 때(2026-12-03) 열린 PR 여섯과 이 계획이 고칠 파일이 겹치는 자리다(`gh pr diff <번호> --name-only -R jeonghok/devbrew`).

| PR | 겹치는 파일 |
|---|---|
| #367 feature/leader-clear-resume | spec-distill `plugin.json` · `CHANGELOG.md` · `README.md` · `R/conducting-step-1.md` · `-3` · `-4` · `-6` · `R/conductor-dispatch.md` · `EC/SKILL.md` · `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_conductor_dispatch_reference.sh` · `test_conductor_ledger.py` · `shared/tests/fixtures/ask-sites.tsv` |
| #370 feature/team-layout-repairs | spec-distill `plugin.json` · `CHANGELOG.md` · `README.md` · `R/team-files.md` · `test_conductor_ledger.py` · `test_roadmap_model.py` · `test_team_status.sh` · `test_team_write.sh` |
| #374 feature/remote-session-spawn | 넷의 `plugin.json` · `CHANGELOG.md` · spec-distill `README.md` · `R/conducting-step-4.md` · `-6` · `R/conductor-dispatch.md` · `test_conductor_dispatch_reference.sh` · `test_conductor_ledger.py` · `shared/tests/fixtures/ask-sites.tsv` |
| #376 feature/roadmap-version-bump-paths | 없음 |
| #379 docs/law1-context-brief-word | 없음 |
| #380 feature/issue-337-security-repairs | spec-distill `plugin.json` · `CHANGELOG.md` |

차례:

1. Task 7 · 12 를 시작하기 전에 #367 · #374 가 머지됐는지 본다. 머지됐으면 리더가 기본 브랜치를 이 브랜치에 합친 뒤(합칠지는 리더가 정한다) 그 PR 이 더한 문장(예: #374 의 `conductor-remote.md` 추천 지시 문장 · #367 의 reference 다섯 곳 「(권장)」 줄)을 같은 기준으로 부록에 행으로 더하고 걷는다.
2. 아직 열려 있으면 이 PR 이 먼저 머지될 때 그 PR 들이 지운 `ask-sites.tsv` 와 걷은 문장에 맞춰야 한다 — 리더가 그 지휘 세션에 알린다.
3. PR 을 열기 직전(Task 13 Step 2)에 표를 다시 뽑아 판 번호와 겹침을 리더에게 넘긴다.

## 설계에 없던 결정

계획이 스스로 정한 것이다. 설계의 글자 · 수용 기준 · 보이는 동작을 바꾸는 것은 없다 — 그런 자리는 부록 「사용자에게 묻는 자리」 로 돌려보냈다.

1. 자리별 표 셋과 케이스 단위 지울 테스트 표를 계획 본문이 아니라 부록 파일 하나(`…-tables.md`)에 둔다 — 1300줄이라 과제가 가리켜 읽게 했다. 부록은 계획의 일부로 함께 커밋한다(AC5).
2. 과제 차례 — 검사 장치를 맨 앞(Task 1)에서 지운다 · 보안 갈래 둘을 따로 된 과제(6 · 8)로 둔다 · 글은 네 묶음으로 나눠 묶음마다 그 파일을 무는 테스트 행만 고친다.
3. 부록 「계획이 정한 판정」 표의 15행(선택지 이름 안 괄호는 둔다 · finishing.md 538 칸을 지운다 · 설명 글자가 없는 지휘자 자리 넷은 고치지 않는다 · relay-checker 37 은 표 글자 그대로 · ask-sites 끄는 스위치 행은 겹침으로 지운다 · 부재 락 둘은 둔다 · 테스트 행 판정 아홉).
4. `docreview_ask.py` — 승인 선택지 꼬리 줄 머리도 「승인 선택지 고정 설명: 」 → 「승인 선택지 고르면: 」 로 같이 바꾼다 · 쓸 데가 없어지는 묶음 키 `keep_label` 을 `docreview_state.py` 에서 지운다(설계 Files to Modify 에 없던 파일 하나).
5. `seed_edit_screen.py` 의 「되돌린다」 설명 글자는 설계 §5 의 문장을 그대로 쓴다.
6. 리더가 넘긴 참고 셋 — ① 평가 케이스 둘은 Task 14 Step 4 · ② 보안 갈래 변이와 양성 대조는 Task 6 Step 5 · Task 8 Step 5(그리고 Task 10 · 11 의 보안 행) · ③ 화면 확인 때 설명에 그때의 상황이 드러나는지는 Task 14 Step 6 의 「보는 것 — 기록, 통과 조건 아님」 으로 적었다(수용 기준은 바꾸지 않았다).
7. 박힌 꼬리 수가 표에서 59 로 설계의 52 와 다르다 — 줄마다 셌다(부록 「읽는 법과 수」).
8. 손 확인에서 띄울 질문으로 plugin-audit 축 고르기 · spec-review 승인 게이트를 권한다(박힌 설명이 있던 자리 · 손으로 띄우기 쉬운 자리).

- 케이스 단위 표 승인: 2026-12-05 — 「표대로 승인」 (질문 창)

## AC 대응

| AC | 과제 |
|---|---|
| AC1 | Task 2 Step 5 |
| AC2 | Task 9–12 걸음 3 · Task 14 Step 1 |
| AC3 | Task 9–12 걸음 3 · Task 10(existing-first · 압축 게이트) · Task 12(qg-review 질문 셋) · Task 14 Step 1 |
| AC4 | Task 0 Step 3 · Task 8 · Task 14 Step 2 |
| AC5 | 부록 표 1 · 2 · 3 · Task 9–12 걸음 2 |
| AC6 | Task 10(steelman) |
| AC7 | Task 3 · Task 4 |
| AC8 | Task 6 · Task 14 Step 7 |
| AC9 | Task 1 · Task 14 Step 1 |
| AC10 | Task 0 Step 2 · Task 1–12 의 removed-tests 줄 · Task 14 Step 3 · Step 9 |
| AC11 | Task 5 |
| AC12 | Task 14 Step 6 |
| AC13 | Task 13 |
| AC14 | 리더의 머지 전 스위트 대조(이 계획은 전체 스위트를 돌리지 않는다) |
