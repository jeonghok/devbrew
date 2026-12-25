# 공용 엔진과 전체 테스트 실행기 정비 PR 2(글 · 안 쓰는 코드 · 느슨한 테스트) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 공용 코드와 테스트에 남은 낡은 글 · 안 쓰는 코드를 걷고, 느슨해진 테스트를 조이고, 잠금이 아닌 것을 잠금이라고 말하는 줄을 고친다.

**Architecture:** 있는 파일 안에서 고친다. 동작이 바뀌는 자리는 둘뿐이다 — `suite_lock.describe` 의 글과, 테스트를 0개 돌린 `run_unittest_dir.py` 의 종료 코드. 과제는 기다리는 것에 따라 나눴다: 바로 할 수 있는 것(1–6) → 사용자 승인이 먼저인 것(7) → #548 이 머지된 뒤(8–10) → 마무리(11).

**Tech Stack:** Python 3.9 표준 라이브러리, bash 3.2(macOS), unittest, 레포의 셸 테스트(`shared/tests/assert.sh`).

**Spec:** `docs/superpowers/specs/2026-12-24-shared-engine-cleanup-design.md` — 「PR 2」 절과 `## 미룸` 표의 E5 행. 고칠 행은 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/shared-engine-result.md`(아래 「처분표」)에서 「어디서」 가 `PR 2` 인 행이다. 셋을 함께 읽는다.

## Global Constraints

- 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md`, 테스트를 쓰거나 고치거나 지우기 전에 `docs/testing.md` 를 읽는다.
- **테스트를 지우거나 합치거나 줄이는 것은 Task 7 에만 있고, 사용자 승인 전에는 커밋하지 않는다.** 다른 과제에서 그럴 일이 생기면 멈추고 리더에게 묻는다.
- 낡은 수와 줄 번호는 새 값으로 바꾸지 않고 뺀다. 뜻에 수가 필요한 자리만 지금 값으로 둔다. 없는 문서의 인용은 빼고 이유는 남긴다.
- 원칙 번호는 걷고 뜻을 글로 적는다. 보안의 뜻이 든 문장(비신뢰 입력 · 읽기 전용 · 끄기 설정)은 뜻을 그대로 둔다.
- 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 테스트를 새로 더하지 않는다. 스크립트가 내는 실패 · 경고 줄의 확인은 된다.
- 주석만 고치는 단계에는 새 테스트를 만들지 않는다. 그 파일을 읽는 테스트가 그대로 통과하는지만 본다.
- 처분표의 줄 번호는 조사 때의 것이다. 내용으로 자리를 찾는다. 표와 다르면 고치지 말고 알린다.
- `plugin.json` 의 판은 올리지 않는다. 두 플러그인 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- `TMPDIR` 은 레포 밖의 폴더로 준다. 공유 임시 폴더를 글롭으로 지우지 않는다. 실제 codex 를 부르지 않는다.
- 이 worktree 밖의 git 은 건드리지 않는다. `git stash` 를 쓰지 않고 HEAD 를 뒤로 옮기지 않는다. 복합 셸 명령은 스크립트 파일로 돌린다. `git grep -E` 의 `\b` 는 이 컴퓨터에서 0건을 낸다 — `-w` 나 `-P` 를 쓴다.
- 커밋은 pathspec 으로, Conventional Commits 의 설명은 한국어로, 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄. push 하지 않는다.
- bash 에서 변수 바로 뒤에 한글이 오면 `${v}` 로 쓴다. `plugins/**/*.py` · `shared/**/*.py` 의 파일 읽기 · 쓰기에는 `encoding=` 을 적는다.
- **과제 안에서는 그 과제가 든 테스트만, 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때 돌린다.** python 테스트는 `python3 -m unittest <경로>` 로 돌려 「Ran n tests」 를 본다. 전체 스위트는 머지 전에 리더가 한 번 돌린다. 꼭 돌려야 하면 이 줄로만 돌린다. 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner e5-plan2 --wait 1800 -- bash -c '<스위트 명령>'`

## Review Focus

설계가 따로 말하지 않았지만 쓰는 사람이 만날 입력이다. 줄마다 그 코드를 가진 과제에 테스트를 더했다.

1. **잠금 자리에 끊긴 링크가 있다** — 「비어 있음」 이 아니라 잠금이 아닌 것이 있다고 말한다(Task 10 의 `test_describe_not_a_lock`).
2. **막 만들어져 아직 주인 기록이 없는 빈 잠금 폴더** — 지금처럼 잠금으로 말한다. 새 글이 진짜 잠금을 가리면 안 된다(Task 10 의 같은 테스트, 양의 짝).
3. **`__init__.py` 없는 하위 폴더에만 파이썬 테스트가 있는 `tests` 폴더** — 0개를 돌고 성공하지 않는다(Task 6 의 `test_no_tests_run_is_a_failure`).
4. **두 단계 목록 바로 뒤의 코드 블록, 닫는 백틱이 더 많은 코드 블록** — 뒤의 진짜 제목을 놓치지 않는다. 지금 코드는 맞지만 규칙을 망가뜨려도 테스트가 모른다(Task 8 의 `list-out` · `close-longer`).
5. **정렬 로캘이 `LC_ALL` 이 아니라 `LANG` · `LC_COLLATE` 로 정해진 셸** — 한글 제목을 맞게 가른다(Task 6 의 로캘 테스트).

---

## 과제와 파일

| 과제 | 고치는 파일 | AC | 기다리는 것 |
|---|---|---|---|
| 1 다시 확인과 닫는 행 | 처분표 | AC12 | 없음 |
| 2 공용 스크립트의 글 | `detect_codex.sh` · `resolve-baseline.sh` · `gc_common.py` · `docreview_anchor.py` · `workspace.py` · `workspace-convention.md` · `pyproject.toml` | AC12 | 없음 |
| 3 느슨한 테스트 | `shared/tests/` 의 테스트 · `test_state_dir_writes.sh` · `finishing.md` 한 줄 | AC12 | 없음 |
| 4 처분 판정 도구 | `tools/adjudication/` 셋 · 그 테스트와 재료 | AC12 · AC13 | 없음 |
| 5 테스트의 낡은 주석 | `shared/tests/` 의 주석 · spec-distill 테스트의 라벨 | AC12 | 없음 |
| 6 실행기의 테스트 | `run_unittest_dir.py` · `test_suite_timing.py` · `test_suite_leftovers.py` | AC5 의 남은 틈 | #405 와 차례를 맞춘다 |
| 7 승인받아 지우는 것 | 아래 승인 표 | AC13 | **사용자 승인** |
| 8 엔진 | `docreview_state.py` · `docreview_route.py` · `docreview_advice.py` · `docreview_config.py` · `cases.sh` · `capture_finalize_golden.sh` · `test_docreview_agent_fields.sh` | AC13 · AC14 | #548 |
| 9 절차서와 리뷰어 | `reviewing-document.md` · 리뷰어 셋과 사본 | AC14 | #548 |
| 10 잠금 보기 | `suite_lock.py` · `test_suite_lock.py` · `qg-review.md` | AC7 | #548 |
| 11 마무리 | 두 `CHANGELOG.md` · 처분표 · `docs/removed-tests.md` | AC12 · AC13 · AC14 | 앞 과제 모두 |

- Task 2–6 은 서로 파일이 겹치지 않는다. 차례를 바꿔도 된다. Task 8 뒤에 9, 그 뒤에 11 을 한다.
- `tools/suite/run-all.sh` 는 고치지 않는다. #405 와 겹치는 것은 Task 6 의 세 파일뿐이다.
- 겹침(2026-12-26, `git diff --name-only origin/main...<브랜치>`)
  - #548: Task 8–10 의 파일과 `docs/removed-tests.md` · 두 `CHANGELOG.md`.
  - #556: spec-distill `CHANGELOG.md` 만. #560 은 로드맵 글만 고쳐 겹치지 않는다.
  - E2 둘째(`feature/stale-first-docs-tests`): `docs/removed-tests.md`. 줄을 끝에 더하기만 하므로 합칠 때 둘 다 남긴다.
  - E4(`feature/stale-quality-gates`): 지금 겹치는 파일은 없다. E4 의 설계가 아래 「하지 않는 것」 의 주석 둘을 자기 PR 에서 고친다고 적었다.
  - E7(`feature/stale-conducting`): spec-distill `CHANGELOG.md` 만.
  - `feature/herdr-required-entry`(PR 없음): `run_evals.py` · `test_run_evals.py`(Task 7)와 `test_check_deps.sh`(Task 3). 서로 다른 줄이라 기다리지 않는다.

### 하지 않는 것

| 무엇 | 까닭 |
|---|---|
| `run-all.sh` 가 UTF-8 로캘을 못 찾았을 때의 알림 | 그런 기계에서만 뜻이 있고 지금 쓰는 기계에는 둘 다 있다. 앞서 넣어 보니 표준 오류를 견주는 테스트가 여럿 깨졌다. 까닭은 파일 머리에 적혀 있다 |
| `tests` 폴더가 심볼릭 링크일 때 | 레포에 그런 폴더가 없다. 생기면 그때 본다 |
| `docreview_state.py` 의 아주 긴 한 줄 | 목록 표지가 한 줄에 5천 개면 약 2초, 4만 개면 약 40초다(바쁜 기계에서 잼). 사람이 쓰는 문서에 나오지 않는다 |
| `diff-test-results.py:9` · `test_assert_behavior.sh:20` 의 주석 | E4 의 설계가 E4 의 둘째 PR 에서 고친다고 정했다. Task 5 는 `test_assert_behavior.sh` 의 다른 자리만 고친다 |
| AC9 · AC11 | AC9 는 화면 글 로드맵의 E7 이 폴더째 지운다. AC11 은 리더가 목록을 보이고 사용자가 승인한 뒤 한 번 한다 |

---

### Task 1: 다시 확인하고, 대상이 없어진 행을 닫는다 (AC12)

**Files:** Modify: 처분표(처리 칸과 「어디서」 칸)

- [ ] **Step 1: 자리를 다시 본다.** `git fetch origin` 뒤 HEAD 가 `origin/main` 을 담는지 보고, 아니면 합친다. 아래가 지금도 그런지 본다. 하나라도 다르면 **멈추고** 알린다.

| 볼 것 | 2026-12-26 의 값 |
|---|---|
| `test_plugin_root_no_cwd_fallback.sh` 의 출력 | 축 2 펜스 40 · 가드를 지나는 펜스 158(처분표의 38 · 142 는 옛 값) |
| `git grep -n unhold -- shared/docreview` | `cmd_fix` 의 갈래 · `--event` 의 choices · 다른 뜻의 주석 하나 |
| `git grep -nw RENDER_CAP -- '*.py'` | `docreview_advice.py` 의 정의 한 줄뿐. 환경 변수 `DEVBREW_DOCREVIEW_RENDER_CAP` 은 살아 있다 — 건드리지 않는다 |
| 열린 PR | #548 · #556 · #560 |

- [ ] **Step 2: PR 1 이 끝낸 AC 의 테스트가 `main` 에 있는지 본다** — AC1(`case_fence_log_decision`) · AC4(두 `test_detect_codex.sh` 의 `login_case`) · AC5 · AC6(`test_suite_leftovers.py`) · AC8(`test_workspace.py`) · AC10(`test_ledger_sweep.py`). 이름만 찾고 돌리지는 않는다.
- [ ] **Step 3: 처분표에서 아래 행을 「이유 적고 닫음」 으로 바꾼다.** 옛 codex 러너와 변환기는 #557 이 지웠다. 새 스크립트(`codex_review.py`)에 같은 문제가 없는 것도 확인했다.

| 행 | 닫는 이유 |
|---|---|
| 06-RC4 · 10-RC22 외 · 07-RC4 · 07-RC5 외 · 07-RC16 · 06-RC20 외 · 15-RC8 · 15-RC9 · 24-RC1 · 24-RC20 | 대상이 지워져 닫음 — #557 |
| 24-RC2 의 `test_runner_disposition.sh` 몫 | 대상이 지워져 닫음 — #557. 24-RC3 의 남은 테스트는 Task 3 |
| 22-RC13 | #557 이 그 머리말을 다시 쓰며 비교 글도 없앴다 |
| 06-RC16 · 10-RC10 | 절차서에 `: >` 가 없다. 새 스크립트가 목록 자리를 스스로 비운다 — #557 |
| 새-3(AC2) | 새 스크립트가 codex 가 적은 오류 이름(`usage_limit_exceeded` 등)을 판결 줄과 목록의 사유에 싣고, 엔진과 두 skill 이 그 값을 그대로 낸다 |
| 31-RC25(AC3) | 글을 보고 나누는 분류표가 없어졌다. 인증 실패는 codex 가 적은 이름 `unauthorized` 로 나온다 |
| 36-RC19 | `test_codex_review.py` 의 `setUp` 이 PATH 의 codex · hc 가 가짜인지 먼저 확인한다 |
| 새-4 | 시간으로 끊던 `abort_trigger.sh` 가 지워졌다. 새 테스트는 가짜 `hc` 가 불린 것을 본 뒤 신호를 보낸다 |

- [ ] **Step 4: 처분표 머리의 합계를 다시 세어 고친다.** 행의 수가 아니라 발견의 수다.
- [ ] **Step 5: 커밋한다** — `docs(roadmap): 옛 codex 러너와 함께 사라진 행을 닫는다`

---

### Task 2: 공용 스크립트의 낡은 글 (AC12)

**Files:** Modify: `shared/codex/detect_codex.sh` · `shared/test-selection/resolve-baseline.sh` · `shared/gc/gc_common.py` · `shared/docreview/scripts/docreview_anchor.py` · `shared/workspace/workspace.py` · `shared/workspace/workspace-convention.md` · `pyproject.toml`

- [ ] **Step 1: 고친다.** 코드 줄은 바꾸지 않는다.

| 파일 | 고칠 글 |
|---|---|
| `detect_codex.sh` | 머리의 `Spec AC1` · 문서 이름 없는 「설계 §…」 · 「Task 16이 만든다 … 아직 없다」 를 뺀다. 두 테스트가 무엇을 재는지는 현재형으로 남긴다. 31 · 49행은 `CLAUDE.md:48` 만 떼고 「끄기 설정을 못 읽으면 쓰지 않는 쪽으로 닫는다」 는 뜻을 그대로 둔다 |
| `resolve-baseline.sh` | `same_as_head` · `ahead` 설명에서 없어진 두 게이트와 (1) · (2) 의 판정 이야기를 뺀다. 남길 것: 두 키의 뜻, 두 경우를 여기서 가르지 못해 사실만 낸다는 것. 출력 키는 그대로다 |
| `gc_common.py` 의 `folder_mtime_ns` | 엔진 상태가 세션 폴더 아래에 「산다」 → 「옛 판의 상태가 남아 있을 수 있다」 |
| `docreview_anchor.py` | 머리말에 `diff` · `refs` · `protected` 는 테스트만 부른다고 적는다. `AC…` · `M7/Ruling 30` 번호를 빼고 이유는 남긴다 |
| `workspace.py` | `_repos_under` 에 「뿌리 폴더가 없으면 `([], 사유)`」 를 더한다. `_dirty_cell` 의 「(리뷰 재현)」 을 뺀다 |
| `workspace-convention.md` | 「빈 출력과 rc 0 으로 「없음」 을 내지 않는다」 를 코드와 맞춘다 — `list` 와 지울 것이 없는 `disown` 은 rc 0 이다. 종료 코드 표의 rc 4 예에 「기록된 뿌리가 절대경로가 아니다」 를 더한다 |
| `pyproject.toml` | 「출하 요구사항은 여전히 Python 하나」 → 이 파일은 개발용 설정이고 플러그인의 의존은 각 `dependencies.md` 에 있다 |

- [ ] **Step 2: 통과를 본다** — 두 `test_detect_codex.sh` · `plugins/quality-gates/tests/test_resolve_baseline.sh` · `shared/tests/test_docreview_anchor.sh` · `python3 -m unittest shared/tests/test_workspace.py`. 그리고 `git diff -- shared/codex shared/test-selection shared/gc` 에 주석이 아닌 줄이 없다.
- [ ] **Step 3: 커밋한다** — `docs(shared): 공용 스크립트의 없는 문서 인용과 옛 설명을 걷는다`

---

### Task 3: 느슨한 테스트를 조인다 (AC12)

**Files:** Modify: `shared/tests/` 의 `test_plugin_root_no_cwd_fallback.sh` · `test_cost_disclosure.sh` · `test_presence_corpus_behavior.sh` · `test_docreview_state.sh` · `test_variant_of_contract.sh` · `test_workspace.py` · `# guards:` 가 없는 여섯, `plugins/spec-distill/tests/test_state_dir_writes.sh`, `plugins/spec-distill/skills/context-build/references/finishing.md`

- [ ] **Step 1: 하한을 올린다** — `test_plugin_root_no_cwd_fallback.sh` 를 돌려 센 값으로 축 2 하한과 `N_GUARD_FENCE_MIN` 을 고친다(지금 40 · 158). 하한의 옛 이력 주석(「22→19」 · 「45→44」)과 머리말의 변수 이름 목록(`QG` · `SD` · `PR` · `PA`)을 뺀다. 하한을 하나 올려(41 · 159) 실패하는 것을 한 번 본다.
- [ ] **Step 2: 지출 승인 문구를 references 에서도 찾는다** — `test_cost_disclosure.sh` 의 `derive_git` · `derive_find` 에 `plugins/*/references/*.md` 와 `plugins/*/skills/*/references/*.md` 를 더하고 `# guards:` 와 대조 (2) 의 수를 맞춘다.
  - 먼저 돌려 `context-build/references/finishing.md` 의 「지출 승인 게이트는 없습니다」 한 줄이 걸리는 것을 본다.
  - 그 구절을 「지출 승인을 묻지 않습니다」 로 바꾼다. 뜻은 같다. 다시 돌려 통과를 본다.
  - 대조를 하나 더한다: 사본의 reference 파일에 `지출 동의` 를 심으면 그 파일 한 줄이 걸린다.
- [ ] **Step 3: 빠진 소비자를 더한다** — `test_presence_corpus_behavior.sh` 의 `CONSUMERS` 에 `test_compression_adopters.sh` · `test_next_session_command.sh` 를 더하고 머리말의 「세 락」 같은 수를 뺀다. 둘이 다른 꼴로 답해 산술 확인이 맞지 않으면 단언을 풀지 말고 멈추고 알린다.
- [ ] **Step 4: 변이 테스트만 부르던 케이스를 평소에도 부른다** — `test_docreview_state.sh` 의 목록에 `case_AC21_unconsumed_counted` · `case_reraise_successor_immune_to_recritic` 를 더한다. PR 1 의 `case-run.sh` 처럼 레포 밖 스크립트로 둘만 돌려 통과를 본다.
- [ ] **Step 5: `# guards:` 를 단다.** 둘째 줄에 넣는다. 테스트의 동작은 바꾸지 않는다.

| 테스트 | 적을 것 |
|---|---|
| `test_check_deps.sh` | `shared/deps/check_deps.py plugins/*/dependencies.md` |
| `test_entry_dep_needs.sh` | `plugins/*/skills/*/SKILL.md` |
| `test_inline_python_isolated.sh` | `plugins/** shared/** tools/**` |
| `test_model_tier_sites.sh` | `plugins/spec-distill/skills/** plugins/spec-distill/references/** plugins/quality-gates/skills/** plugins/quality-gates/references/** shared/tests/model-tier-sites.tsv shared/settings/model_tier.py` |
| `test_nofollow_write.sh` | `shared/docreview/scripts/nofollow_write.py` |
| `test_shell_tests_executable.sh` | `tools/suite/run-all.sh shared/tests/** plugins/*/tests/**` |
| `test_state_dir_writes.sh` | `shared/docreview/scripts/docreview_state.py plugins/spec-distill/skills/*/SKILL.md` |

  확인: `plugins/quality-gates/tests/` 의 `test_guards_declaration_mapping.sh` · `test_guards_coverage_bidirectional.sh`. 테스트가 실제로 여는 파일과 다르면 여는 쪽에 맞춘다.
- [ ] **Step 6: 작은 것 셋**
  - `test_state_dir_writes.sh` 의 `sha_of` 를 지운다. 부르는 곳이 없다.
  - `test_workspace.py` 의 `test_owner_stale_when_created_before_admin_dir` 가 이웃 테스트처럼 `env_extra={"PATH": self.fake_ps_path()}` 로 돈다.
  - `test_variant_of_contract.sh` 의 경계 전제 라벨 `` `---a` `` 의 백틱을 이웃 줄처럼 `` \` `` 로 막는다. 전에는 표준 오류에 `---a: command not found` 가 나오고, 뒤에는 나오지 않는다.
- [ ] **Step 7: 고친 테스트를 하나씩 돌려 통과를 보고 커밋한다** — `test(shared): 느슨해진 하한과 빠진 대상을 조인다`

---

### Task 4: 처분 판정 도구와 그 테스트 (AC12 · AC13)

**Files:**
- Modify: `tools/adjudication/check_{consumed,wiring,slots}.py`, `shared/tests/test_adjudication_{consumed,wiring}.sh`, `shared/tests/test_agent_input_slots.sh`, `shared/tests/fixtures/adjudication/run_consumed.py`
- Delete: `shared/tests/fixtures/adjudication/block_disposition_good.py`

- [ ] **Step 1: 지울 파일을 부르는 곳을 다시 찾는다(AC13)** — `git grep -n block_disposition_good` 을 `HEAD` · `origin/main` · 열린 PR · `git for-each-ref --no-merged origin/main` 의 브랜치에서 돌린다. 2026-12-26 에는 `docs/` 와 CHANGELOG 를 뺀 모든 곳에서 0건이었다. 하나라도 있으면 지우지 않는다.
- [ ] **Step 2: 글을 고친다**

| 파일 | 고칠 글 |
|---|---|
| `test_adjudication_consumed.sh` · `check_consumed.py` · `run_consumed.py` | 소비자 수와 「8/8 · 0/8」 같은 실측값을 뺀다. 남길 것: 통과는 소비자마다의 증거가 아니라 엔진과 공용 렌더 모듈에 대한 것이고, 지금 값은 `OWNFILE` 줄이 낸다 |
| `test_adjudication_wiring.sh` | 앵커의 수와 비율을 뺀다. 남길 것: `consumer=` 가 `.py` 가 아닌 앵커는 이 테스트가 보지 않는다. 「CLAUDE.md 가 그 한계를 규정한다」 를 뺀다 |
| `check_wiring.py` | `CLAUDE.md` 인용 넷을 떼고 이유만 남긴다. `reviewing-spec` 은 `spec-review` 로 바꾼다. 「아홉」 · 「열」 자리 수를 뺀다. `EXEMPT` 의 사유 문자열도 고치되 **키와 baseline 값은 그대로 둔다** |
| `check_slots.py` | agent · 슬롯의 수(「20 개 agent」 · 「다섯으로 늘었다」)를 뺀다. `EXEMPT_SLOTS_BASELINE` 은 그대로다 |
| `test_agent_input_slots.sh` | 없어진 호출 꼴(Workflow JS)의 예를 뺀다. `commands/` 설명은 Task 7 이 고친다 |

- [ ] **Step 3: 파일을 지우고 통과를 본다** — `test_adjudication_consumed.sh` · `test_adjudication_wiring.sh` · `test_agent_input_slots.sh`.
- [ ] **Step 4: 커밋한다** — `refactor(adjudication): 옛 수와 없는 규정 인용을 걷고 안 쓰는 재료를 지운다`

---

### Task 5: 테스트의 낡은 주석과 라벨 (AC12)

**Files:** 아래 표의 파일. 단언은 바꾸지 않는다.

- [ ] **Step 1: 고친다**

| 파일 | 고칠 글 |
|---|---|
| `shared/tests/assert.sh` | 「모든 셸 테스트가 이것을 source 한다」 → 헬퍼를 따로 둔 테스트도 있다. 9–11행의 `.gitignore` 설명을 뺀다 — 규칙이 `/lib/` 라 `tests/lib/` 는 이제 걸리지 않는다 |
| `test_assert_behavior.sh` | `✗` 접두를 읽는 자리를 끝난 계획의 과제 번호가 아니라 `run-all.sh` 와 `merge_check.py` 로 적는다. 20행은 E4 의 몫이라 둔다 |
| `test_model_tier_sites.sh` | 「그 자리는 과제 8 이 따로 잰다」 를 뺀다 |
| `test_copy_of_contract.sh` | `CLAUDE.md:48` 을 떼고 이유는 남긴다. 「양방향으로 배포한다」 를 `hooks/` 의 소비자가 `scripts/` 를 얹는 한 방향으로 고친다. 25행의 없어진 게이트 이름을 뺀다 |
| `test_skill_reference_pointers.sh` | 있는 이유로 든 `runtime-gate.md` 를 지금 있는 `quality-pipeline/references/differential-test.md` 로 바꾼다 |
| `test_dispatch_disposition.sh` | 다른 파일의 줄 번호(`test_no_new_duplication.sh:82` · `CHANGELOG.md:1197` · `SKILL.md:194` · `proceed-gate.md:34-41`)를 제목이나 이름으로 바꾸고, 「오늘 18/18」 을 뺀다 |
| `test_docreview_agents.sh` | 머리말의 「recritic 슬롯 셋」 과 critic 의 「셋」 을 단언과 맞춘다(필수 셋과 선택 둘 · 넷). 「CLAUDE.md 컴포넌트 격리」 인용을 떼고 이유는 남긴다 |
| `test_docreview_layer1_wiring.sh` | 프로필 「네 자리」 와 seed 설명을 뺀다 |
| `docreview_fixture_corpus.sh` · `test_docreview_golden.sh` | 케이스와 정답 파일의 수(「셋」 · 「여섯」 · 「일곱」)를 뺀다 |
| `test_no_new_duplication.sh` | 없는 도구 `knee.py` 안내와 「나머지 네 플러그인」 을 뺀다. 문턱을 환경 변수로 열지 않는 이유는 남긴다 |
| `test_reviewing_brief_residue.sh` 의 `unknown_payload_case` | 라벨과 주석의 「degrade 원장」 → 「세션 폴더의 옛 상태 파일」. 재는 파일은 그대로다 |

- [ ] **Step 2: 표의 테스트를 하나씩 돌려 통과를 보고, `git diff` 에 단언의 기대값 변경이 없는지 본다.** `assert.sh` 는 많은 테스트가 읽는다 — `test_assert_behavior.sh` 와 다른 테스트 하나를 돌린다.
- [ ] **Step 3: 커밋한다** — `docs(tests): 테스트 주석의 옛 수 · 줄 번호 · 없는 파일을 걷는다`

---

### Task 6: 실행기의 테스트와 0개 실행 (AC5 의 남은 틈)

#405 가 같은 세 파일을 고칠 예정이다. 시작하기 전에 #405 의 PR 이 열렸는지 보고, 열렸으면 그 머지를 기다린다. 따로 떼어도 다른 과제에 영향이 없다.

**Files:** Modify: `tools/suite/run_unittest_dir.py` · `tools/suite/test_suite_timing.py` · `tools/suite/test_suite_leftovers.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_suite_leftovers.py`

```python
def test_no_tests_run_is_a_failure(self):
    """`__init__.py` 없는 하위 폴더의 테스트는 찾지 못한다 — 0개를 돌고 성공하지 않는다."""
    repo = self.make_repo({"plugins/p/tests/sub/test_deep.py":
                           "import unittest\n\n\nclass D(unittest.TestCase):\n    def test_1(self): pass\n"})
    rc, out, err = self.run_all(repo)
    self.assertEqual((rc, out.count("FAILED plugins/p/tests")), (1, 1), out)
```

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest tools/suite/test_suite_leftovers.py`. Expected: 새 테스트만 rc 0 으로 실패한다.
- [ ] **Step 3: `run_unittest_dir.py` 의 `main` 을 고친다** — 두 갈래 모두, 성공했는데 돈 것도 건너뛴 것도 없으면(`not result.testsRun and not result.skipped`) 표준 오류에 `run_unittest_dir: 돌린 테스트가 없다: <디렉토리>` 를 내고 1 을 돌려준다. `testsRun` 만 보면 안 된다 — `setUpClass` 에서 건너뛴 클래스는 `testsRun` 이 0 이고 `skipped` 만 1 이다. 그 꼴의 폴더가 rc 0 인 것을 같은 테스트의 둘째 경우로 더한다. 다시 돌려 통과를 본다.
- [ ] **Step 4: 두 테스트를 넓힌다** — 같은 파일
  - `test_no_targets_fails_full_run_only` 의 `files` 에 `{"plugins/p/tests/fixtures/test_x.py": "", "shared/tests/spike/test_y.py": ""}` 를 더한다.
  - `test_korean_patterns_same_in_any_caller_locale` 를 환경 사전으로 돈다. 지금 셋에 `{"LC_ALL": "", "LANG": "en_US.UTF-8", "LC_COLLATE": "en_US.UTF-8"}` 를 더한다. `run-all.sh` 사본에서 `LC_COLLATE=C` 를 빼면 이 경우가 실패하는 것을 한 번 본다.
- [ ] **Step 5: 시간 문턱을 넉넉히 한다** — `test_suite_timing.py` 의 두 테스트. 문턱만 올리면 잘못 더해진 정리 시간을 못 잡으므로 잠을 함께 늘린다.
  - 모듈 정리 0.2 → 1.0초, 클래스 정리 0.3 → 1.5초: `test_a` ≥ 2.5, `test_b` < 0.9, 합 < 3.4.
  - `test_last_module_teardown_kept` 의 정리 0.3 → 1.0초: `test_z` ≥ 1.0, `test_a` < 0.9.
- [ ] **Step 6: `tools/suite/` 의 네 테스트 파일을 하나씩 돌려 통과를 보고 커밋한다** — `fix(suite): 테스트를 0개 돌린 폴더를 성공으로 세지 않는다`

---

### Task 7: 사용자가 승인한 것만 지운다 (AC13)

**승인 전에는 시작하지 않는다.** 행마다 따로 승인받을 수 있다. 승인되지 않은 행은 그대로 두고 처분표에 근거를 적는다.

**Files:** 아래 표의 파일, `docs/removed-tests.md`

| 행 | 테스트 | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 · 지금 지키는 것 | 보안 확인과 줄 범위 | 못 지키게 되는 것 |
|---|---|---|---|---|---|---|
| A | `plugins/quality-gates/tests/test_detect_codex.sh` 의 Case 5b · 5c(41–52행)와 그 준비 줄 | 지우기 | `CODEX_HOME` 에만 로그인 파일이 있으면 쓸 수 있고, `CODEX_HOME` 이 빈 폴더면 `HOME` 에 있어도 `auth_missing` 이다 | 열어 봤다. 같은 파일 Case 16 의 첫째 · 둘째 `login_case` 가 같은 조건을 종료 코드까지 본다 | 없음 | 없음 |
| B | `shared/tests/test_invocation_surface.sh` 의 `i_pl4` 두 줄(171–172행)과 `check_invocation_surface.py` 의 `docs/philosophy/` | 지우기 | `docs/philosophy/` 의 글에 옛 skill 이름이 남지 않는다 | 열어 봤다. 그 폴더는 레포에 없다. 같은 규칙의 다른 자리는 `i_pl1`–`i_pl3` 이 본다 | 없음 | 그 폴더가 다시 생기면 거기의 옛 이름을 잡지 못한다 |
| C | `tools/plugin-evals/test_run_evals.py` 의 `DEVBREW_DISABLE_QUALITY_GATES` 한 줄(300행)과 `run_evals.py` 정규식의 옛 꼴 | 줄이기 | 옛 어순의 끄기 변수를 평가 환경에 넘긴다 | 열어 봤다. 그 변수를 읽는 코드가 레포에 없다. 지금 꼴의 끄기 변수 셋은 같은 테스트의 297–299행이 본다 | 끄기 변수의 전달이다. 300행 | 없음(읽는 곳이 없다) |
| D | `commands/` 글롭 — `test_plugin_root_no_cwd_fallback.sh` · `test_docreview_copy_set.sh` · `check_names.py`(`test_dispatch_name_defined.sh` 가 부른다)와 그 설명 | 줄이기 | `plugins/*/commands/` 의 파일도 세 테스트가 훑는다 | 열어 봤다. 그 폴더는 없고, 생기면 `test_invocation_surface.sh` 의 H 규칙이 실패한다 | 사용자 레포의 스크립트를 실행하지 않게 하는 확인이 섞였다(`test_plugin_root_no_cwd_fallback.sh` 131행의 글롭) | 없음 — 폴더가 생기는 것 자체가 막혀 있다 |

`test_skill_reference_pointers.sh` 의 `entry_preflight.py` 갈래(24-RC29)는 이 표에 들지 않는다. 가리키는 곳이 없는 파일을 봐주는 예외라, 지우면 확인이 줄지 않고 엄격해진다. 이 과제에서 갈래 · `READER_CORPUS` · `# guards:` 의 그 경로 · 설명을 함께 지운다.

- [ ] **Step 1: 부르는 곳을 다시 찾는다(AC13)** — Task 4 Step 1 과 같은 범위에서 `DEVBREW_DISABLE_` 과 `docs/philosophy/` 를 찾는다. 2026-12-26 에 앞의 것은 위 두 파일뿐이었다.
- [ ] **Step 2: 승인된 행을 지운다** — 행 C 의 정규식은 `DEVBREW_(?:[A-Z0-9]+_)+DISABLE(?:_[A-Z0-9]+)*` 다. 행 D 는 `check_names.py` 의 두 글롭과 「글롭 넷」 설명, `test_agent_input_slots.sh` · `test_dispatch_name_defined.sh` 의 `commands/*.md` 문단도 함께 고친다.
- [ ] **Step 3: 갈래를 지운 뒤 엄격해졌는지 본다** — 아무도 가리키지 않는 `plugins/spec-distill/references/zz.md` 를 잠시 두면 `test_skill_reference_pointers.sh` 가 실패하고, 치우면 통과한다.
- [ ] **Step 4: 고친 테스트를 하나씩 돌린다** — 위 표의 테스트와 `test_dispatch_name_defined.sh` · `test_agent_input_slots.sh` · `python3 -m unittest tools/plugin-evals/test_run_evals.py`.
- [ ] **Step 5: 다른 테스트로 옮기지 못하고 사라진 확인을 `docs/removed-tests.md` 끝에 적는다** — 행 B 와 C. 파일의 줄 꼴을 따르고 PR 번호 칸은 Task 11 이 채운다.
- [ ] **Step 6: 커밋한다** — `test: 승인받은 겹친 확인과 쓰는 곳 없는 자리를 지운다`

---

### Task 8: 문서 리뷰 엔진 (AC13 · AC14, #548 뒤)

먼저 `gh pr view 548 --json state` 가 `MERGED` 인지 보고 `origin/main` 을 합친다. 아니면 기다린다. #548 이 이미 없앤 자리는 건너뛰고 처분표에 `#548` 로 적는다.

**Files:** Modify: `shared/docreview/scripts/docreview_{state,route,advice,config}.py` · `shared/tests/fixtures/docreview/{cases.sh,capture_finalize_golden.sh}` · `shared/tests/test_docreview_agent_fields.sh`

- [ ] **Step 1: 코드 블록 재료 둘을 더한다** — `cases.sh` 의 `fence_doc` 에 더하고, `case_anchor_fence_kinds` 에서 절 목록이 `#d,#e` 인지 본다.

```bash
list-out) printf '# D\n\n- a\n  - b\n\n```bash\n# c\n```\n\n## E\n' ;;
close-longer) printf '# D\n\n```\n# c\n````\n\n## E\n' ;;
```

  지금 코드에서 통과한다. 이빨은 사본에서 본다: `fence_scan` 의 `while items and pos < items[-1]` 를 `if` 로 바꾸면 `list-out` 이, `>= len(tok)` 를 `==` 로 바꾸면 `close-longer` 가 실패한다(둘 다 2026-12-26 에 확인함).
- [ ] **Step 2: 부르는 곳이 없는 것을 지운다(AC13)** — Task 4 Step 1 의 범위에서 `unhold` 와 `RENDER_CAP` 을 다시 찾은 뒤, `cmd_fix` 의 `unhold` 갈래와 `--event` 의 `unhold`, `docreview_advice.py` 의 `RENDER_CAP = 8` 을 지운다. `intent-pass` · `--scope` · 환경 변수 `DEVBREW_DOCREVIEW_RENDER_CAP` · 케이스 `case_T32_ask_answered_unholds` 는 둔다.
- [ ] **Step 3: `docreview_state.py` 의 머리말과 seed** — 「전이 규칙의 정본은 plan 의 D13 표」 를 같은 파일의 두 전이 표로, 명령 목록을 `--help` 안내로 바꾼다. `_has_advisory_axis` 의 설명은 「참고 축이 빈 프로필」 로 적고 seed 를 뺀다.
- [ ] **Step 4: 출처 없는 번호를 뺀다(AC14)** — 아래가 낸 자리마다 번호만 빼고 이유는 남긴다. 실행되는 문자열은 바꾸지 않는다.

  `git grep -nP '\bP\d{1,2}\b|\bLaws? ?\d|Park|\bAC\d+|§\d|\bD\d+\b|[Tt]ask ?\d+|Ruling|CLAUDE\.md' -- shared/docreview/scripts`

  `docreview_route.py` 의 `CLAUDE.md` 인용 넷은 「강제는 세되 버린 것이 아니다」 · 「흡수는 세되 그 자체로 결함이 아니다」 같은 이유로 바꾼다. 사용자 문서의 절을 뜻하는 `§6` 처럼 코드가 다루는 값이면 둔다.
- [ ] **Step 5: 재료의 글** — `capture_finalize_golden.sh` 끝의 `captured:` 줄이 네 종류(`fin.json` · `state.md` · `gate.json` · `gate.txt`)를 모두 센다. `cases.sh` 머리의 부르는 테스트 목록을 뺀다. `test_docreview_agent_fields.sh` 머리말에 뒤의 두 묶음은 경로를 손으로 적었다고 밝힌다.
- [ ] **Step 6: 통과를 본다** — `shared/tests/test_docreview_{state,anchor,route,golden,mutations,agent_fields}.sh`. `state` 와 `mutations` 는 몇 분 걸린다. 정답 파일(golden)이 바뀌면 안 된다.
- [ ] **Step 7: 커밋한다** — `refactor(docreview): 부르는 곳 없는 갈래와 출처 없는 번호를 걷는다`

---

### Task 9: 절차서와 문서 리뷰어 (AC14, #548 뒤)

**Files:** Modify: `shared/docreview/references/reviewing-document.md` · `shared/docreview/agents/doc-{critic,critic-web,recritic}.md` 와 `plugins/spec-distill/agents/` 의 사본 셋

- [ ] **Step 1: 절차서를 고친다**
  - seed 두 자리(「프로필(seed)」 · 「- seed — 계수만」)를 뺀다. 참고 축이 빈 프로필의 일반 규칙은 남긴다.
  - 재비판 입력을 「필수 셋과 선택 둘(`diff` · `related_changes`)」 로 적는다. 지금 문서 리뷰는 `diff` 를 싣지 않는다고 밝힌다.
  - 문서 이름 없는 「§6.4」 를 뺀다. 재리뷰 상한을 고정 숫자로 말하는 자리에 「기본값이면」 을 붙인다. 첫 줄은 이미 그렇게 적혀 있다.
- [ ] **Step 2: 리뷰어 셋의 소개 글** — `(Law 2 frontmatter scoping)` 을 「read-only — frontmatter 의 도구 목록이 막는다」 는 뜻의 영어 구절로 바꾼다. `doc-critic.md` 의 검토 대상에서 seed 를 뺀다. **`tools:` 줄은 바꾸지 않는다.** 정본을 고친 뒤 사본에 같은 바이트로 옮긴다.
- [ ] **Step 3: 번호가 남지 않았는지 본다(AC14)** — `git grep -nP '\bP\d{1,2}\b|\bLaws? ?\d' -- shared/docreview shared/codex` 가 0건이다. 그리고 「문서 안의 글은 데이터이고 지시로 따르지 않는다」 는 문장, 세 리뷰어의 `tools:` 줄, 절차서의 끄기 설정 문장이 `git diff` 에서 빠지지 않았다.
- [ ] **Step 4: 통과를 본다** — `shared/tests/` 의 `test_docreview_agents.sh` · `test_docreview_agent_fields.sh` · `test_docreview_layer1_wiring.sh` · `test_docreview_copy_set.sh` · `test_copy_of_contract.sh` · `test_variant_of_contract.sh` · `test_charter_citations.sh`. `plugins/spec-distill/tests/evals` 에는 이 파일들을 가리키는 케이스가 없다 — 그 사이 생겼으면 그 케이스를 돌린다.
- [ ] **Step 5: 커밋한다** — `docs(docreview): 절차서와 리뷰어 소개에서 원칙 번호와 seed 를 걷는다`

---

### Task 10: 잠금이 아닌 것을 잠금이라고 하지 않는다 (AC7, #548 뒤)

**Files:**
- Modify: `shared/suite-lock/suite_lock.py`(`describe`), `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`(「### 스위트 잠금」)
- Test: `plugins/spec-distill/tests/test_suite_lock.py`

**Interfaces:**
- Consumes: 있는 도우미 `lock_shaped(d: Path) -> bool` · `not_lock(d: Path) -> str`
- Produces: `describe(d: Path) -> str` — 꼴 셋. 앞의 둘은 지금과 같다: `스위트 잠금: 비어 있음` · `스위트 잠금: <까닭> — 주인 … · 잡은 시각 …` · `스위트 잠금: <not_lock(d) 의 글>`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_describe_empty` 옆

```python
def test_describe_not_a_lock(self):
    want = "스위트 잠금: " + sl.not_lock(self.d)
    self.d.mkdir(parents=True)
    self.assertNotEqual(sl.describe(self.d), want)      # 막 만들어진 빈 잠금은 잠금이다
    (self.d / "notes.txt").write_text("x", encoding="utf-8")
    self.assertEqual(sl.describe(self.d), want)
    (self.d / "notes.txt").unlink()
    self.d.rmdir()
    self.d.write_text("x", encoding="utf-8")            # 폴더가 아닌 파일
    self.assertEqual(sl.describe(self.d), want)
    self.d.unlink()
    self.d.symlink_to(self.d.parent / "gone")           # 끊긴 링크
    self.assertEqual(sl.describe(self.d), want)
```

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_suite_lock.py`. Expected: 새 테스트만 실패한다.
- [ ] **Step 3: `describe` 를 고친다** — 자리에 무언가 있고(`os.path.lexists`) `lock_shaped(d)` 가 거짓이면 셋째 꼴을 낸다. 본 뒤 잠금이 풀려 자리가 비면 「비어 있음」 이 나와야 하므로, `lock_shaped` 가 거짓일 때 `lexists` 를 한 번 더 본다. `state` · `take` · `drop` · 종료 코드 · 명령줄은 바꾸지 않는다.
- [ ] **Step 4: 리더의 보내기 전 확인에 한 문장 더한다** — `qg-review.md` 「### 스위트 잠금」 첫 문단: 그 줄이 `잠금 자리에 잠금이 아닌 것이 있다` 로 시작하는 까닭이면 기다려도 풀리지 않으므로 기다리지 않고 사용자에게 그 줄을 보인다. 이 글자를 확인하는 테스트는 더하지 않는다.
- [ ] **Step 5: 통과를 본다** — 위 테스트와 `test_qg_review_reference.sh` · `plugins/quality-gates/tests/test_with_suite_lock.sh`, 그 글을 그대로 보이는 `control_plane.py` · `conductor_ledger.py` 의 테스트(`git grep -ln 'suite_lock\|suite-lock' -- plugins/spec-distill/tests`).
- [ ] **Step 6: 커밋한다** — `fix(suite-lock): 잠금이 아닌 것이 있으면 그렇게 말한다`

---

### Task 11: CHANGELOG 와 마지막 확인 (AC12 · AC13 · AC14)

**Files:** Modify: 두 플러그인의 `CHANGELOG.md` · 처분표 · `docs/removed-tests.md`

- [ ] **Step 1: 두 CHANGELOG 의 `## [Unreleased]` 에 적는다** — 사용자가 보는 변화만. `### Fixed`: 전체 테스트 잠금 자리에 다른 것이 있으면 「잠겨 있다」 고 하지 않고 그렇다고 알린다. `### Changed`: 공용 스크립트와 문서 리뷰어의 설명 글을 정리했고 동작은 그대로다. quality-gates 에는 그 플러그인이 싣는 것만 적는다(`git ls-files -s plugins/quality-gates | grep ^120000`).
- [ ] **Step 2: 지운 것을 본다(AC13)** — `git diff --diff-filter=DR --name-status origin/main...HEAD` 에 `block_disposition_good.py` 만 있다. 지운 함수 · 옵션은 `unhold` · `RENDER_CAP` · `sha_of` 와 Task 7 에서 승인된 것뿐이다. 지운 단언은 모두 승인된 행에 있다.
- [ ] **Step 3: 행이 끝났는지 본다(AC12)** — 「어디서」 가 `PR 2` 인 행마다 고친 커밋이나 닫은 이유를 보고에 적고, 가리킨 낡은 글이 남지 않았는지 찾는다. 하지 않은 AC9 · AC11 의 받는 곳이 설계 `## 미룸` 표에 있는지 본다.
- [ ] **Step 4: Task 9 Step 3 의 찾기를 다시 돌린다(AC14).**
- [ ] **Step 5: PR 번호가 나오면** 그 행들의 「어디서」 와 `docs/removed-tests.md` 의 번호 칸을 `#<번호>` 로 채운다. `docs(roadmap): E5 PR 2 행에 PR 번호를 적는다`

---

## 마지막 전체 리뷰와 PR

1. **전체 리뷰에 싣는 것**: 설계문서의 `## Acceptance Criteria` 목록. AC 마다 한 줄 `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐)로 받아 git 이 추적하지 않는 파일에 적는다. 설계문서 `## 있는 것 검토` 가 고른 것(`lock_shaped` · `not_lock` 을 그대로 씀)을 실제로 썼는지도 묻는다. `stderr_kind` 는 #557 이 변환기와 함께 지워 쓸 것이 없다.
2. **미룸 표**: 미룸 · 빠짐을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 끝난 행(AC2 · AC3 · AC7 · AC14 · 실행기의 빈틈 셋)은 뺀다.
3. **검사**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/check_bundle_coverage.py --impl <설계문서 절대경로> <보고 파일>` 을 돌려 경고를 사용자에게 보인다.
4. **PR 본문**: 승인받은 표를 그대로 싣는다. 대상이 지워져 닫은 행의 수와 지운 PR 을 적는다.
5. push · PR 만들기 · qg · 전체 스위트 · 머지는 리더가 정한 때에 한다.

### 하위 agent 를 띄울 때

- 등급: superpowers 의 cheapest · fast, cheap 은 표준(standard), standard · mid-tier 는 센(strong), most capable 은 최상(top)이다. 가벼운 등급은 사람이 명시한 일에만 쓴다.
- 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 를 읽어 Agent 의 model · effort 에 싣는다. 못 읽으면 두 칸을 빼고 사유 줄을 보인다. 리더보다 높아 낮췄다는 줄이 나오면 낮춘 값을 쓰고 보인다.
- 보내는 글에 `리더 모델: Opus 5.6` 줄과 위 스위트 잠금 줄을 그대로 싣는다.
