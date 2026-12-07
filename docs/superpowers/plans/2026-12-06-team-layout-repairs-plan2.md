# 새 형식 켜기 전 수리 — 계획 2 사람 줄 판정과 세션 기록 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사람 줄 대조 판정이 「같은 물음」 을 바르게 가르고(a6 · a7), 리더 세션이 바뀐 뒤에 물린 승인도 잡고(c5), 관문 읽기를 한 곳으로 모으고(a4a · a4b), 버리던 사실을 알림으로 드러내게(c4b · a5) 한다.

**Architecture:** 판정은 `human_lines.py` 한 곳에 남는다. 표지 세션 이력은 기계 상태(`conductor_state.py`)에 새 절로 쌓고, 표지를 잡는 명령(`conductor_ledger.py` 의 `claim` · `--takeover`)이 쓴다. `human_lines.py` 는 설정 · 기계 상태를 읽지 않으므로(AC15) 새 모듈 `holder_history.py` 가 이력을 읽어 판정에 넘길 `human_lines.Sessions` 를 만들고, 판정이 낸 알림은 그 객체에 모였다가 부르는 자리가 `알림:` 줄로 낸다. 세션 기록 읽기(`session_record.py`)는 질문 창 호출의 선택지 라벨을 함께 읽는다.

**Tech Stack:** Python 3.9(표준 라이브러리) · git 읽기 명령 · bash 테스트(`shared/tests/assert.sh`) · unittest.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — 이 계획의 몫은 §6 「계획 나누기」 표의 계획 2 줄(§2)이다. 조각: a4a · a4b · a5 · a6 · a7 · c4b · c4c · c5 · a12.4 · a12.5 · a12.7. 수용 기준: AC12 – AC18 과 끝의 AC36 · AC37.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 아래다. 레포 뿌리 = 이 worktree(`.claude/worktrees/human-line-sessions`).
- 종료 코드는 있는 뜻만 쓴다 — 0 통과 · 1 어긋남/거절 · 2 사용법 · 3 검사 불가. 새 코드를 만들지 않는다. 판정 함수는 `human_lines` 의 판정 상수(`지남` · `어긋남` · `확인 못 함` …)만 내고, 그 판정을 종료 코드로 옮기는 것은 부르는 자리마다 지금 길 그대로다 — `record --human` 은 「확인 못 함」 을 3 으로, 시작 묶음 · 결과 대조 · `human-check` 는 「지나지 못했다」 사유 줄로 낸다.
- 막는 쪽으로만 틀린다(설계 §2). 판정이 가르지 못하는 자리는 빼지 않고 센다.
- 사용자가 고른 알림 글과 멈춤 조건을 바꾸지 않는다 — 「이 세션의 기록이 없어 보지 못했다」(출력마다 한 줄 · 세션 수 · 닿는 줄 · 「그 줄을 다시 승인받으면 그친다」) · 「이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다」(멈추지 않는다). 설계에 없는 새 알림을 더하지 않는다.
- 건너뛰기 · 다시 시도 질문은 선택지에 통과 라벨 상수(`human_lines.SKIP_LABEL` · `RETRY_LABEL`)가 있는지로만 가른다 — 라벨 글자 목록(「멈춤」 등)을 코드에 두지 않는다(사용자 「하드코딩으로 고치려 하지 마」).
- `human_lines.py` 는 설정 · 환경 · 기계 상태를 읽지 않는다 — `conductor_state` · `repo_defaults` · `walk_table` · `os.environ` 를 가져오지 않는다(`test_human_judge.py` `test_gate_table_reads_no_settings_or_environment`). 이력은 부르는 쪽이 넘긴다.
- git: 이 계획은 git 하위 명령을 더하지 않는다. `conductor_ledger.py` 에 git 쓰기를 더하지 않는다.
- 새 알림 줄은 글 첫머리가 `알림: ` 이다(`record --human` 만 지금처럼 `[spec-distill] 알림: `).
- 형식 정본(`references/team-files.md`)에 새로 쓰는 글에 이 낱말을 넣지 않는다(`test_team_docs.py` `test_no_build_schedule_words`): `이 판은` · `이 판의` · `이 판에는` · `다음 판` · `(R3)` · `계획 2`.
- 동작이 같아야 하는 고침(a4a · a4b — AC15)은 같은 입력에 같은 답을 내는 행을 먼저 쓰고, 고치기 전 코드에서 통과하는 것을 본 뒤 고친다.
- 조용한 통과를 닫는 고침(AC13 · AC14)은 닫기 전 코드에서 그 테스트가 통과(= 구멍이 열려 있음)하거나 붉음이 구멍 때문임을 먼저 보이고, 고친 뒤 양성 대조(바른 흐름은 지남)를 함께 둔다.
- 뒤집히는 테스트: 기존 단언이 붉어지면 `.claude/e4-plan2/flipped-tests.md`(git 이 추적하지 않는다)의 표에 한 줄을 적고 고친다. 칸: `테스트 파일:줄과 단언 | 바꾼 조각 번호 | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나`. 이 계획의 조각이 정한 동작 변화로 설명되지 않는 붉음은 고치지 않고 멈춰 리더에게 돌려보낸다. 픽스처만 고친 것도 적는다. 알려진 뒤집기: `tests/test_human_judge.py` `test_flow_lines_skip_gate_named_questions` 의 첫 단언(a7 — 지남 → 어긋남) · `tests/test_session_fixture.py` `test_answer_fixture_has_the_measured_columns` 의 `sorted(res["toolUseResult"])`(c4c — 칸 하나가 는다) · 표지를 잡은 뒤 기계 상태 파일 전문을 견주는 단언(c5 — `## 표지 세션` 절이 붙는다).
- 단언을 지우거나 줄여야 하면(같음 → 포함 · 수를 세는 단언 빼기 · 케이스 지우기 · 합치기) 위 표에 적고 넘어가지 않는다 — 멈추고 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸 표를 리더에게 돌려보낸다. 사용자 승인 뒤에 지운다.
- 사람만 읽는 글(README · CHANGELOG · 계획 · 설계 기록)을 무는 단언을 새로 쓰지 않는다. 모델이 읽고 따르는 문장(spec-review SKILL)만 짧은 낱말로 문다(`docs/testing.md`).
- 과제 구현 agent 는 전체 스위트를 돌리지 않는다 — 과제 경계에서는 그 과제의 「돌릴 락」 만 돈다. 전체 스위트는 머지 전 대조에서 한 번이고, 손으로 돌려야 하면 리더 지시서의 공유 잠금 줄(`suite_lock.py run --lock <자원 폴더>/suite-lock --owner e4-plan2 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`)만 쓴다. 하위 agent 에게 보내는 글에 그 줄을 절대 경로째 그대로 싣는다(지휘 지시서가 준 줄). 못 잡으면 주인 · 잡은 시각을 보고한다.
- 테스트 명령에 `LC_ALL` 을 붙이지 않는다. 파이썬 테스트는 `PYTHONDONTWRITEBYTECODE=1` 로 돌린다. 셸 테스트는 `bash <파일>` 로 돌린다(zsh 가 아니다).
- 새 파이썬 파일은 파일 입출력에 `encoding="utf-8"` 을 적고 `"python3"` 리터럴을 두지 않으며, `re.compile` 리터럴이 `## 6. 사용자 원문` 앞머리와 맞지 않게 한다. 과제 경계에서 `shared/tests/test_no_new_duplication.sh` · `test_python_floor.sh` · `test_inline_python_isolated.sh` · `test_plugin_root_no_cwd_fallback.sh` 를 돌린다. 새 셸 테스트 파일은 `chmod +x` 하고 `git ls-files -s` 로 100755 를 확인한다.
- bash 3.2: `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 쓴다.
- 하위 agent 를 띄울 때마다 모델을 이름으로 정하고 이유를 한 줄 적는다(superpowers subagent-driven-development 「Model Selection」 — 역할에 맞는 가장 낮은 등급).
- 판: spec-distill 의 `plugin.json` 판은 그때의 기본 브랜치 판의 바로 다음 minor 로 올린다 — 번호를 이 계획에 못 박지 않는다(Task 10). CHANGELOG 새 절에 다섯 낱말(`--layout team` · `rules_budget` · `handbook_budget` · `job new` · `종료 코드 4`)을 모두 넣지 않는다.
- 커밋: Conventional Commits, 설명은 한국어. 커밋은 pathspec 으로(`git add <파일들>`). `git stash` · `git add -A` 는 쓰지 않는다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

1. 선택지 라벨에 꼬리가 붙은 건너뛰기 질문(「건너뛴다 (권장)」 · 「다시 시도한다 (Recommended)」) — 건너뛰기 질문으로 읽혀야 한다(꼬리 때문에 놓치면 다른 관문의 「멈춤」 이 다시 승인 줄을 막는다). 테스트: Task 4.
2. 다른 세션의 답이 줄의 답과 같은 초에 찍혔다 — 뒤의 답으로 센다(같은 초를 앞으로 보면 물린 답을 놓친다). 테스트: Task 6.
3. 이 고침 전에 쓰인 기계 상태(`## 표지 세션` 절 없음) — 이력이 빈 것으로 읽고 줄의 세션만 보며 「이력에 없다」 알림을 내되 멈추지 않는다. 표지를 이미 쥔 세션이 다시 `claim` 하면(「held」) 그 세션이 이력에 들어 알림이 그친다. 테스트: Task 5 · Task 6.
4. 이력에 있는 세션의 기록 파일이 두 프로젝트 폴더에 하나씩 있다 — 「기록이 없다」 알림이 아니라 「확인 못 함」 이다. 테스트: Task 6.
5. 관문이 꺼진 레포(`human_gate: 끔`) — 판정이 세션 기록 · 이력을 읽지 않고 이력 알림도 내지 않는다(꺼진 대조의 출력은 그대로). 테스트: Task 7.

## 다시 확인 결과 (계획을 쓰며 2026-12-06 에 본 것)

- 브랜치는 `origin/feature/human-line-sessions` 와 같은 `4751edae2`(기본 브랜치 `eaf96cb5e` 위 지휘 기록 커밋)다. 기본 브랜치의 spec-distill 판은 12.5.0 이다.
- 조사 보고(`e4-research/`)의 줄 번호는 밀렸고 근거는 그대로다 — `conductor_ledger.py` 의 `_gate_on` 714 · `_GATE_PLAN` 1091 · `_record_human` 1287 · `_match_unplanned` 1367 · `_check_job` 1381 · `_counts_off` 1442 · `_retry_of` 1459 · `c_human_check` 1478, `human_lines.py` 의 정규식 넷 53 – 56 · `_same_question` 359 · `match` 383, `team_status.py` 의 `read_tip` 46 · `Reader.gate_on` 224 · `job_tips` 234 · `scope` 245.
- 계획 1 이 바꾼 파일(`job_results.py` · `job_guard.py` · `team_status.py` · `conductor_ledger.py` · `team_layout.py` · `references/team-files.md`) 가운데 이 계획의 자리와 겹치는 곳: `job_results.py` 의 `_check` 가 `job_guard` 알림(`g.notes`)을 내는 자리 바로 아래가 이 계획의 알림 자리다. 겹친 함수는 없다.
- 지휘 표지를 잡는 길 — 기계 상태 표지를 쓰는 함수는 `conductor_state.acquire` · `takeover` · `release` 셋이고 부르는 곳은 `conductor_ledger.py` 의 `c_claim` · `c_takeover` · `c_release` 뿐이다. 그 명령을 부르는 자리: `conductor_sync.py` 의 `seg_marker`(claim, 사용자가 정했으면 `--takeover`) · `seg_default`(실패 때 release), 지시서 `references/conducting-resume.md`(release → claim → release) · `references/conducting-step-1.md`(sync · `--takeover` · `--reset` 뒤 `ledger release` → `ledger claim`) · `skills/epic-conductor/SKILL.md`(reset 뒤 release). 그래서 이력을 쓰는 자리는 `c_claim` · `c_takeover` 둘이면 모두 닿는다. `conductor_status.py` 는 표지 파일의 바뀐 때를 「잡은 때」 로 읽고, `conductor_branch.py` 는 쥔 세션만 읽는다. `ledger_marker.py` 의 표지(`reviewing-by`)는 다른 표지다.
- 알려진 기준선 실패였던 `tests/test_human_gate.sh` 47(「건너뜀 줄이 계획 검토 관문을 푼다(AC12)」)은 지금 기본 브랜치에서 통과한다 — 준비가 결정 기록 줄을 지워 계획 1 의 지킬 파일 검사에 걸리던 것을 `ff39683ea` 가 고쳤다(PR 370). 단독으로 돌려 277 개 모두 통과.
- 뒤집히는 테스트의 이름 · 첫 단언은 그대로다(`test_flow_lines_skip_gate_named_questions` — 「계획 검토 plan 1 건너뛸까요」 + 「멈춤」 → 지남). 다른 로드맵의 테스트 이름 바꾸기(#384 · #395)는 이 계획이 고칠 테스트 파일에 닿지 않았다.
- 세션 기록의 지금 판(Claude Code 2.1.337)에 있고 시험 자료에 없는 칸: `dataFlowOn`(모든 항목 · 참거짓) · `toolUseResult.annotations`. 그 밖에 결과 항목의 `toolResultScreened` 도 새로 보였다 — 설계는 칸 둘을 말하므로 이 계획은 둘만 더한다(결과 파일에 적는다).
- 열린 PR 과 겹치는 파일: #396(E2 계획 3) — `conductor_ledger.py` 의 `c_audit` 근처(이 계획의 함수와 다른 자리) · `tests/test_conductor_ledger.py` · 판 파일. 그 PR 의 `pr_confirm.py` 는 `human-check` 를 하위 프로세스로 불러 종료 코드 0 · 1 이면 표준 출력 전체를 싣고 2 는 사용법, 그 밖(3)은 실패로 멈춘다 — 이 계획이 `human-check` 에 더하는 `알림:` 줄은 PR 전 확인에 그대로 실린다. 이 계획은 `human-check` 에 새 3 을 만들지 않는다 — 이력이나 다른 세션 기록을 읽지 못한 줄은 그 줄의 「확인 못 함」(1 쪽)이고, 3 은 지금처럼 git 실패뿐이다. #391 · #385 — `skills/spec-review/SKILL.md` 의 다른 문단(24 · 273 · 525 · 579 · 592 · 631 · 684 – 706 · 761 · 766 · 786행)과 `test_human_lines.py` · `test_spec_review_bundle.sh` · 판 파일. #374 — `test_conductor_ledger.py` 885행 근처 · 판 파일. #398 · #397 — 판 파일과 CHANGELOG 뿐. #387 – #389 — 겹침 없음.
- E2 계획 2(PR #367 — 비우고 잇기)는 2026-12-05 에 머지돼(merge 커밋 `f5da0c6ff`) 이 브랜치의 바탕에 들어 있다. 그 PR 이 지은 끊고 잇기 길(`references/conducting-resume.md` 의 `ledger release` → `ledger claim` → `ledger release`, `conductor_sync.py` 의 `seg_marker` · 실패 때 release)은 위 목록에 들어 있고 이력 쓰기 자리 둘(`c_claim` · `c_takeover`)로 모두 닿는다 — 그 PR 범위(`f5da0c6ff^1..f5da0c6ff^2`, 커밋 46)의 diff 에서 `conductor_state.py` 는 바뀌지 않았고 `conductor_ledger.py` 는 `session_or_fail` 만 바뀌었으며, 표지 쓰기(`cs.acquire` · `takeover` · `release`)를 부르는 곳은 그 뒤에도 ledger 의 세 명령뿐이다.

## 「Deferred to plan」 표에서 이 계획이 정한 줄

| # | 답 |
|---|---|
| 72cca063#r1.1 (돌아온 세션의 물린 답) | 본문(이력의 모든 세션 · 차례로 가르지 않음 · AC14 의 돌아오기 행)을 따른다(Task 6) |
| a2d490cf#r2.1 · 03254396#r3.1 (같은 물음을 좁힌 대가 · 어느 라벨을 빼나) | 본문(사용자 2026-11-27 — 승인 질문의 「수정 필요」 · 「멈춤」 은 센다 · 건너뛰기 질문은 선택지의 통과 라벨 상수로 가른다)을 따른다(Task 4) |
| db318c68#r2.1 · b3bc715e#r4.1 (기록이 지워진 세션) | 본문(없으면 알림 · 깨지면 「확인 못 함」 · 출력마다 한 줄로 모으고 그칠 길)을 따른다(Task 6) |
| 0d02e2a7#r3.2 (줄의 세션 기록이 없을 때) | 본문(지금처럼 확인 못 함 — 알림 길은 다른 세션에만)을 따른다(Task 6) |
| 7b7d0951#r4.1 (걸음 보기 · 상태 보기) | 본문(두 보기는 세션 기록을 읽지 않는다 — 출력은 고치기 전과 같다)을 따른다(Task 7) |
| 그 밖의 줄 | 계획 1 · 3 · 4 의 절이라 이 계획이 정하지 않는다 |

---

### Task 1: 다시 확인과 기준 커밋

**Files:** 없음(읽기만). 기록: `.claude/e4-plan2/base-commit`(추적 안 됨).

- [ ] **Step 1: 브랜치를 맞춘다**

Run: `git -C <worktree> fetch origin && git -C <worktree> status -sb`
Expected: 뒤처짐이 없다. 뒤처졌으면 `git -C <worktree> merge --ff-only origin/feature/human-line-sessions`(ff 가 안 되면 멈추고 보고한다). `git -C <worktree> log --oneline origin/main -1` 이 `eaf96cb5e` 가 아니면 `git -C <worktree> diff --stat eaf96cb5e origin/main -- plugins/spec-distill` 을 보고, 이 계획이 고치는 파일(아래 과제들의 Files)이 나오면 멈추고 리더에게 보고한다.

- [ ] **Step 2: 근거 자리와 표지 잡기 길을 다시 본다**

Run (worktree 의 `plugins/spec-distill/scripts` 에서):
`grep -n 'return clean_label(ans.label) not in PASS_LABELS\[KIND_SKIP\]' human_lines.py; grep -n 'cs.acquire(\|cs.takeover(\|cs.release(' *.py; grep -n 'def _gate_on' conductor_ledger.py; grep -n 'lines, _notes = human_lines.collect' team_status.py`
Expected: 첫째 한 줄 · 둘째는 `conductor_ledger.py` 의 세 줄뿐 · 셋째 · 넷째 한 줄씩. 구현을 시작할 때 기본 브랜치가 그 뒤 표지 잡는 길을 또 바꿨는지 이것으로 다시 본다 — 둘째에 다른 파일이 나오면 그 자리를 이력 쓰기 자리 목록에 더할지 리더에게 묻고 멈춘다.

- [ ] **Step 3: 기준 커밋을 적는다**

Run: `mkdir -p <worktree>/.claude/e4-plan2 && git -C <worktree> rev-parse HEAD > <worktree>/.claude/e4-plan2/base-commit`
Expected: 파일에 40자 커밋 하나. 커밋할 것 없음.

---

### Task 2: 관문 켬 읽기와 관문 이름 읽기를 한 곳으로 (a4a · a4b — AC15)

**Files:**
- Modify: `scripts/repo_defaults.py` — 새 함수 `human_gate_on`
- Modify: `scripts/team_status.py` — `Reader.gate_on` 이 그것을 부른다
- Modify: `scripts/conductor_ledger.py` — `_gate_on` 이 그것을 부른다 · `_GATE_PLAN` 을 지우고 `_human_args` · `_counts_off` · `_retry_of` 가 `HL.parse_gate` 를 부른다
- Modify: `scripts/human_lines.py` — `_SKIP_GATES` · `_RETRY_GATES` · `_GATE_PLAN_RE` 를 지우고 `Gate` · `parse_gate` 하나로, `_GATE_NAME_RE` 는 같은 표에서 짓는다
- Test: `tests/test_human_lines.py`

**Interfaces:**
- Produces: `repo_defaults.human_gate_on(cwd: str) -> bool` — `resolve(cwd)` 가 `SettingsError` 를 내거나 `errors` 가 있으면 참, 아니면 `gate_on(values)`.
- Produces: `human_lines.GATE_RETRY = "다시 시도"`; `class Gate(NamedTuple): kind: str; plan: Optional[int]; attempt: Optional[int]` — `kind` 는 `KIND_SPEC` · `KIND_PLAN` · `GATE_RETRY` 가운데 하나; `human_lines.parse_gate(name: str) -> Optional[Gate]` — 이름 전체가 관문 이름 넷 가운데 하나일 때만 `Gate`, 아니면 `None`(글자가 아니면 `None`).

- [ ] **Step 1: 같은 답을 재는 행을 먼저 쓴다**

`tests/test_human_lines.py` 에 클래스 `GateReadersAgree` 를 더한다. 고치기 전 코드의 함수로 기대값을 못 박는다.

```python
GATE_INPUTS = ["spec 승인", "계획 검토 plan 1", "계획 검토 plan 12", "다시 시도 plan 2 시도 3", "다시 시도 구현 시도 1",
               "계획 검토 plan 0", "계획 검토 plan 1x", " spec 승인", "spec 승인 ", "다시 시도 plan 1", "다시 시도 구현 시도 0", ""]

def test_gate_ok_table(self):          # _gate_ok(종류, 라벨, 관문)의 답 — 고치기 전과 같다
    for gate in GATE_INPUTS:
        for label in (H.SKIP_LABEL, H.RETRY_LABEL):
            self.assertEqual(H._gate_ok(H.KIND_SKIP, label, gate), EXPECTED_GATE_OK[(label, gate)], (label, gate))

def test_skip_line_plan_table(self):   # 건너뜀 줄의 Line.plan — 관문 이름의 계획 번호
    ...  # GATE_INPUTS 가운데 _gate_ok 가 참인 이름마다 H.parse(render(...)).plan 이 기대값

def test_ledger_readers_table(self):   # conductor_ledger._retry_of · _human_args(record) 의 계획 번호
    ...  # 다시 시도 이름 둘의 _retry_of 값 · 건너뜀 이름 넷의 _human_args(...)[1]
```

`EXPECTED_GATE_OK` 와 나머지 기대값은 고치기 전 코드를 한 번 돌려 얻은 값을 손으로 적는다(테스트 안에서 옛 함수를 불러 견주지 않는다 — 고친 뒤에는 옛 함수가 없다). `_human_args` 는 `argparse.Namespace(human=H.KIND_SKIP, roadmap="r", job="E1", plan=None, gate=<이름>, spec=None, line=None, approval=None, choice=None, date=None)` 로 부른다.

관문 켬 읽기 행 — 임시 레포 셋(설정 파일 없음 · `human_gate: 끔` · 읽지 못하는 설정 파일)과 `repo_defaults.resolve` 를 `SettingsError` 로 바꾼 경우 하나에서 `team_status.Reader(...).gate_on()` 과 `conductor_ledger._gate_on(root)` 이 각각 참 · 거짓 · 참 · 참이다.

- [ ] **Step 2: 고치기 전 코드에서 통과하는 것을 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_lines.py -k GateReadersAgree -v`
Expected: PASS(동작이 같아야 하는 행의 기준).

- [ ] **Step 3: 왕복 · 한 곳 행을 쓴다**

같은 클래스에 더한다.

```python
def test_parse_gate_round_trip(self):
    for p in (1, 2, 12):
        self.assertEqual(H.parse_gate(H.gate_name(H.KIND_PLAN, p)), H.Gate(H.KIND_PLAN, p, None))
        for k in (1, 3):
            self.assertEqual(H.parse_gate(H.retry_name(p, k)), H.Gate(H.GATE_RETRY, p, k))
    self.assertEqual(H.parse_gate(H.gate_name(H.KIND_SPEC)), H.Gate(H.KIND_SPEC, None, None))
    self.assertEqual(H.parse_gate(H.retry_name(None, 2)), H.Gate(H.GATE_RETRY, None, 2))
    for bad in ("계획 검토 plan 0", "계획 검토 plan 1x", " spec 승인", "spec 승인 ", "다시 시도 plan 1", "", None):
        self.assertIsNone(H.parse_gate(bad), bad)

def test_gate_name_regex_lives_in_one_place(self):   # 구문 나무로 — conductor_ledger 의 문자열 상수에 「plan 」 과 숫자 묶음이 함께 든 것이 없다
    ...
```

둘째 테스트는 `ast.parse` 로 `conductor_ledger.py` 의 모든 `ast.Constant` 문자열 가운데 `"plan "` 과 `"[0-9"` 또는 `"[1-9"` 를 함께 담은 것이 0 개임을 보고, 양성 대조로 `'X = re.compile(r" plan ([1-9][0-9]*)")'` 을 심은 글에서는 1 개임을 본다. 같은 검사를 `human_lines.py` 에 돌리면 관문 표 상수 밖에서는 0 개다.

- [ ] **Step 4: 고친다**

`repo_defaults.human_gate_on` 을 만들고 `Reader.gate_on` · `conductor_ledger._gate_on` 의 세 갈래를 그 한 줄 호출로 바꾼다(`Reader` 는 지금처럼 처음 한 번만 읽어 둔다). `human_lines` 에 관문 이름 표 하나(종류 · 정규식 조각)를 두고 `parse_gate` · `gate_names_in` 의 찾기 정규식을 그 표에서 짓는다. `_gate_ok` 는 `parse_gate(gate)` 의 `kind` 가 라벨에 맞는지(「건너뛴다」 → `KIND_SPEC` · `KIND_PLAN`, 「다시 시도한다」 → `GATE_RETRY`)로, `Line.plan` 은 `parse_gate(self.gate).plan` 으로, ledger 의 셋은 `parse_gate` 의 값으로 바꾼다.

- [ ] **Step 5: 돌린다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_lines.py plugins/spec-distill/tests/test_human_judge.py plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_repo_defaults.py` 그리고 `bash plugins/spec-distill/tests/test_human_record.sh` · `bash plugins/spec-distill/tests/test_human_gate.sh`
Expected: 모두 통과(뒤집힌 단언 없음 — 동작이 같다).

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/scripts/repo_defaults.py plugins/spec-distill/scripts/team_status.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/scripts/human_lines.py plugins/spec-distill/tests/test_human_lines.py
git commit -m "refactor(spec-distill): 관문 켬 읽기와 관문 이름 읽기를 한 곳으로"
```

---

### Task 3: 세션 기록 시험 자료의 칸과 선택지 읽기 (c4c)

**Files:**
- Modify: `tests/fixtures/session-record/answer.jsonl` — 두 항목에 `"dataFlowOn": true`, 결과의 `toolUseResult` 에 `annotations`
- Modify: `tests/fixtures/session_fixture.py` — `add_answer(..., options=None)` · `drop` 에 `"options"` · 명령 줄 `--option`(여러 번)
- Modify: `scripts/session_record.py` — `Answer.options` · 선택지 읽기
- Test: `tests/test_session_record.py` · `tests/test_session_fixture.py`

**Interfaces:**
- Produces: `session_record.Answer` 끝에 `options: Optional[tuple] = None` — 그 질문의 선택지 라벨들(호출 입력의 차례), 읽지 못하면 `None`(선택지 칸이 없거나 목록이 아니거나 라벨이 글자가 아닌 선택지가 하나라도 있으면).
- Produces: `session_record.Missing(Unreadable)` — `locate` 가 「세션 기록 파일을 찾지 못했다」 일 때만 내는 하위 예외(글은 그대로). 폴더를 읽지 못함 · 둘 이상은 지금처럼 `Unreadable`.
- Produces: `session_record.epoch(when: str) -> Optional[int]` — `day` 와 같은 앞 19자를 UTC 로 읽은 초, 읽지 못하면 `None`.
- Produces: `session_fixture.add_answer(..., options: Optional[list] = None)` — 주면 모든 질문의 선택지를 그 라벨들로(설명은 자리표시), 주지 않으면 지금처럼 `[고른 글, "자리표시 다른 선택지"]`.

- [ ] **Step 1: 시험 자료의 칸을 지금 기록에서 다시 잰다**

Run: 지금 판 세션 기록 하나에서 질문 창 결과 항목의 `toolUseResult` 열쇠 목록과 `annotations` 의 값 꼴(열쇠 · 형 · 글자는 옮기지 않는다)을 읽는 짧은 파이썬(`json` 만, 표준 출력에 열쇠 이름과 형만)을 돌린다.
Expected: `annotations` 의 꼴. 시험 자료에는 그 꼴의 빈 값(사전이면 `{}`)을 넣는다 — 자리표시 검사(`test_every_string_is_a_placeholder_or_a_fixed_word`)를 지나는 값이다.

- [ ] **Step 2: 실패하는 테스트를 쓴다**

`tests/test_session_record.py` 의 `Answers` 에 더한다.

```python
def test_unknown_columns_do_not_hide_the_answer(self):   # c4c — 모르는 칸이 있어도 답을 읽는다
    uid = SF.add_answer(self.conf, S, [("Q1 — 질문", "골랐다")])
    path = SF.record_path(self.conf, S)
    rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines()]
    for r in rows:
        r["fixtureUnknownColumn"] = {"자리표시": 1}
        r["toolUseResult" if r["type"] == "user" else "message"]["fixtureUnknownToo"] = True
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    got = SR.answers(path)
    self.assertEqual([(a.key, a.label, a.who) for a in got], [(uid + "#1", "골랐다", SR.HUMAN)])

def test_options_are_read(self):
    SF.add_answer(self.conf, S, [("Q1 — 질문", "건너뛴다 (권장)")], options=["건너뛴다 (권장)", "멈춤"])
    SF.add_answer(self.conf, S, [("Q2 — 질문", "골랐다")], drop=("options",))
    a, b = SR.answers(SF.record_path(self.conf, S))
    self.assertEqual((a.options, b.options), (("건너뛴다 (권장)", "멈춤"), None))
    self.assertEqual(SR.find(SF.record_path(self.conf, S), b.key).label, "골랐다")   # 선택지를 못 읽어도 답은 읽는다

def test_missing_file_is_its_own_reason(self):
    with self.assertRaises(SR.Missing):
        SR.locate("00000000-0000-4000-8000-0000000000ff", {"CLAUDE_CONFIG_DIR": self.conf})
    os.makedirs(os.path.join(self.conf, "projects"), exist_ok=True)
    ...  # 폴더를 읽지 못하는 경우(폴더 자리에 파일)와 둘 이상인 경우는 Unreadable 이지만 Missing 이 아니다

def test_epoch(self):
    self.assertEqual(SR.epoch("2026-01-01T00:00:01.999Z") - SR.epoch("2026-01-01T00:00:00.000Z"), 1)
    self.assertIsNone(SR.epoch("어제"))
```

`tests/test_session_fixture.py` 의 `test_answer_fixture_has_the_measured_columns` 에서 `sorted(res["toolUseResult"])` 의 기대값을 `["annotations", "answers", "questions"]` 로 바꾸고(뒤집기 표에 한 줄), `use` · `res` 의 `dataFlowOn` 이 `True` 임을 더한다. `test_add_answer_matches_the_fixture_shape` 가 새 칸을 견주는지 보고, 견주지 않으면 `add_answer` 가 지은 결과의 `toolUseResult` 열쇠가 시험 자료와 같다는 단언을 더한다.

- [ ] **Step 3: 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_session_record.py plugins/spec-distill/tests/test_session_fixture.py`
Expected: 새 행이 `options` · `Missing` · `epoch` 없음과 시험 자료 칸 차이로 실패.

- [ ] **Step 4: 고친다**

시험 자료 두 항목에 칸 둘을 더하고 `add_answer` 가 짓는 `toolUseResult` 에도 `annotations` 를 싣는다. `session_record` 는 호출을 모을 때 질문마다 선택지 라벨 튜플(또는 `None`)을 함께 두고 `_result` 가 `Answer(..., options=...)` 로 싣는다. 이어받은 세션의 uuid 겹침 처리 · 사람 판정 · 「읽지 못한 호출」 갈래는 바꾸지 않는다.

- [ ] **Step 5: 돌린다**

Run: Step 3 의 명령 + `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py`
Expected: 모두 통과.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/tests/fixtures/session-record/answer.jsonl plugins/spec-distill/tests/fixtures/session_fixture.py plugins/spec-distill/scripts/session_record.py plugins/spec-distill/tests/test_session_record.py plugins/spec-distill/tests/test_session_fixture.py
git commit -m "feat(spec-distill): 세션 기록 읽기가 질문 창 선택지를 함께 읽는다"
```

---

### Task 4: 같은 물음을 가르는 규칙 (a6 · a7 · a12.4)

**Files:**
- Modify: `scripts/human_lines.py` — `_same_question` · 새 `is_skip_question`
- Modify: `references/team-files.md` — `### 사람 줄의 판정` 의 「대조 판정이 더 보는 것 둘」 ① 의 같은 물음 문장
- Test: `tests/test_human_judge.py`

**Interfaces:**
- Consumes: `session_record.Answer.options`(Task 3) · `human_lines.gate_names_in` · `gate_name` · `parse_gate`(Task 2).
- Produces: `human_lines.is_skip_question(ans) -> bool` — `ans.options` 가 `None` 이 아니고 꼬리를 뗀 선택지(`clean_label`) 가운데 `SKIP_LABEL` 또는 `RETRY_LABEL` 이 있으면 참.

`_same_question` 의 새 규칙(설계 §2.1 표):
- `spec 승인` · `계획 검토`: 지금 규칙(머리 · 건너뜀 · 다시 시도 라벨을 고른 답은 뺀다)에 더해, `names = gate_names_in(질문)` 이 비지 않고 그 줄의 관문 이름(`gate_name(종류, 계획)`)이 `names` 에 없고 `is_skip_question(ans)` 이면 뺀다.
- `흐름 승인`: `names` 가 비지 않고 모두 `parse_gate(n).kind == GATE_RETRY and parse_gate(n).plan is None` 일 때만 뺀다.
- `걸음 건너뜀`: 그대로.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_human_judge.py` 의 `Match` 에 더한다. 두 머리가 같은 글자가 되도록 설계와 INTENT.md 를 한 커밋에서 고친 끝을 쓴다(`self.commit_many({TEAM.design(JOB): ..., TEAM.intent(JOB): ...}, "함께")`).

```python
SKIP_OPTS = ["건너뛴다 (권장)", "멈춤"]

def test_other_gate_skip_question_does_not_stop_an_approval(self):   # AC12 — 설계 §2.1 첫 행
    tip = self.commit_many({TEAM.design(JOB): DESIGN.replace("본문 하나", "본문 함께"),
                            TEAM.intent(JOB): INTENT.replace("목표 글", "목표 함께")}, "함께")
    real = self.approve(tip)
    rev = H.parse(real).rev
    self.assertEqual(rev, H.version(self.git, tip, TEAM.intent(JOB)))            # 두 머리가 같다(준비 확인)
    v = lambda: H.match(self.scope(tip, (real,)), real).verdict
    SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "멈춤")], options=SKIP_OPTS)
    self.assertEqual(v(), H.PASS)                                                 # 다른 관문의 건너뛰기 질문 + 「멈춤」
    SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "직접 쓴 답")], options=SKIP_OPTS)
    self.assertEqual(v(), H.PASS)                                                 # 직접 쓴 답도
    SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 다시 시도 plan 1 시도 2 할까요", "멈춤")],
                  options=["다시 시도한다 (Recommended)", "멈춤"])
    self.assertEqual(v(), H.PASS)                                                 # 다시 시도 질문 · 꼬리 붙은 선택지(Review Focus 1)

def test_requestions_that_still_stop_an_approval(self):   # AC12 — 남는 것들
    cases = {
        "같은 관문 이름의 건너뛰기 질문": ("spec 승인 건너뛸까요", "멈춤", SKIP_OPTS),
        "다른 관문 이름이 든 승인 질문 · 수정 필요": ("계획 검토 plan 1 앞서 설계를 다시 볼까요", "수정 필요", ["승인", "수정 필요"]),
        "다른 관문 이름이 든 승인 질문 · 멈춤": ("계획 검토 plan 1 앞서 설계를 다시 볼까요", "멈춤", ["승인", "멈춤"]),
        "그 줄의 관문과 다른 관문이 함께 든 건너뛰기 질문": ("spec 승인 · 계획 검토 plan 1 건너뛸까요", "멈춤", SKIP_OPTS),
        "선택지를 읽지 못한 질문": ("계획 검토 plan 1 건너뛸까요", "멈춤", None),
    }
    for name, (tail, picked, opts) in cases.items():
        with self.subTest(name):
            ...  # 새 설정 폴더에서 approve 한 줄 뒤에 그 답 하나를 더하면 H.MISMATCH. opts 가 None 이면 drop=("options",)

def test_flow_lines_count_gate_named_requestions(self):   # AC13 — 설계 §2.1 둘째 행
    real = self.approve(self.tip, H.KIND_FLOW)
    rev = H.parse(real).rev
    SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 다시 시도 구현 시도 2 할까요", "멈춤")], options=["다시 시도한다", "멈춤"])
    self.assertEqual(self.v(real), H.PASS)                                        # 다시 시도 구현 시도 이름만 — 세지 않는다
    for tail in ("spec 승인 없이 진행할까요", "계획 검토 plan 1 건너뛸까요"):
        ...  # 각각 새 줄 뒤에 「설계하고 간다」 · 「멈춤」 을 고르면 H.MISMATCH
```

`test_flow_lines_skip_gate_named_questions` 의 첫 단언(`계획 검토 plan 1 건너뛸까요` + 「멈춤」 → `H.PASS`)을 `H.MISMATCH` 로 바꾸고 뒤집기 표에 적는다(a7). 이름은 그대로 둔다.

a12.4 의 세 행을 같은 클래스에 더한다.

```python
def test_answers_before_the_evidence_do_not_count(self):   # a12.4a — 「근거 뒤」 경계
    l = H.parse(self.approve(self.tip))
    SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — 앞선 질문", "수정 필요")], when="2026-11-18T11:00:00.000Z")
    real = self.approve(self.tip, when="2026-11-18T12:00:00.000Z")   # 근거는 그 뒤의 답이다
    self.assertEqual(self.v(real), H.PASS)

def test_a_touched_check_git_failure_is_unchecked_with_the_reapprove_tail(self):   # a12.4b — 지금 동작을 못 박는다
    real = self.approve(self.tip)
    with mock.patch.object(self.git, "run_err", return_value=(128, "", "fatal")):
        got = H.match(self.scope(self.tip, (real,)), real)
    self.assertEqual(got.verdict, H.UNCHECKED)
    self.assertIn("git 이 읽지 못했다", got.why)
    self.assertTrue(got.why.endswith("질문 창으로 다시 승인받는다"), got.why)

def test_tailed_skip_labels_are_other_questions(self):   # a12.4c — 관문 이름 없는 질문이라 라벨 규칙만 돈다
    for label in ("건너뛴다 (Recommended)", "다시 시도한다 (권장)"):
        ...  # 새 줄 뒤에 「<머리> — 자리표시 다시」 질문 + 그 라벨(options=[label, "멈춤"]) → H.PASS
```

a12.4b 의 `mock.patch.object` 가 `_touched` 의 `log` 만이 아니라 다른 git 읽기까지 바꾸면 사유가 달라진다 — 그때는 `run_err` 의 첫 인자가 `"log"` 일 때만 실패를 돌려주는 부작용 함수로 바꾼다.

- [ ] **Step 2: 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py -v`
Expected: `test_other_gate_skip_question_does_not_stop_an_approval` 의 첫 `PASS` 단언과 `test_flow_lines_count_gate_named_requestions` 의 「spec 승인 없이 진행할까요」 단언 · 바꾼 `test_flow_lines_skip_gate_named_questions` 가 실패한다(구멍이 열려 있음을 보인다). a12.4 의 세 행은 고치기 전에도 통과한다(그 행은 지금 동작을 무는 테스트다) — `found[at + 1:]` 을 `found[at:]` 로 · `_same_question` 의 `clean_label(ans.label)` 을 `ans.label` 로 바꾸는 변이에서 각각 붉어지는 것을 보고 되돌린다(`git diff HEAD -- plugins/spec-distill/scripts` 가 빈 것을 확인).

- [ ] **Step 3: 고친다**

`is_skip_question` 과 위 규칙으로 `_same_question` 을 고친다. docstring 의 「관문 이름으로 거르지 않고」 문장을 새 규칙으로 바꾼다.

형식 정본 ① 의 같은 물음 문장을 아래로 바꾼다(뒤 문장들은 그대로).

이전: 「같은 물음은 같은 머리로 시작하는 질문이다 — `spec 승인` · `계획 검토` 줄은 고른 라벨이 건너뜀 · 다시 시도 라벨(「건너뛴다」 · 「다시 시도한다」)인 답만 빼고, `흐름 승인` 줄은 관문 이름을 쓴 질문을 빼고, `걸음 건너뜀` 줄은 같은 관문 이름을 쓴 질문만 센다.」

이후: 「같은 물음은 같은 머리로 시작하는 질문이다 — `spec 승인` · `계획 검토` 줄은 고른 라벨이 건너뜀 · 다시 시도 라벨(「건너뛴다」 · 「다시 시도한다」)인 답과, 그 줄의 관문이 아닌 관문 이름만 든 건너뛰기 · 다시 시도 질문의 답(고른 라벨과 상관없이)을 빼고, `흐름 승인` 줄은 든 관문 이름이 `다시 시도 구현 시도 <k>` 뿐인 질문만 빼고, `걸음 건너뜀` 줄은 같은 관문 이름을 쓴 질문만 센다. 건너뛰기 · 다시 시도 질문은 선택지에 「건너뛴다」 · 「다시 시도한다」(꼬리를 뗀 것)가 있는 질문이다 — 선택지를 읽지 못한 질문은 그 질문으로 보지 않는다.」

- [ ] **Step 4: 돌린다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py plugins/spec-distill/tests/test_human_lines.py plugins/spec-distill/tests/test_team_docs.py` 그리고 `bash plugins/spec-distill/tests/test_human_record.sh` · `bash plugins/spec-distill/tests/test_human_gate.sh` · `bash plugins/spec-distill/tests/test_human_gate_e2e.sh`
Expected: 모두 통과. 붉은 단언이 위 두 규칙으로 설명되면 뒤집기 표에 적고 고친다 — 아니면 멈춘다.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/scripts/human_lines.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_human_judge.py
git commit -m "fix(spec-distill): 다른 관문의 건너뛰기 질문은 승인 줄의 같은 물음이 아니다"
```

---

### Task 5: 표지 세션 이력을 쌓는다 (c5 — 쓰기)

**Files:**
- Modify: `scripts/conductor_state.py` — 새 절 `표지 세션`(칸 `세션` · `잡은 때`) · `note_holder` · 줄 검사
- Modify: `scripts/conductor_ledger.py` — `c_claim` · `c_takeover` 가 이력을 쓴다
- Modify: `references/roadmap-ontology.md` — 「기계 상태」 행의 절 목록 칸
- Test: `tests/test_conductor_state.py` · `tests/test_conductor_ledger.py` · `tests/test_roadmap_ontology.py`

**Interfaces:**
- Produces: `conductor_state.HOLDERS = "표지 세션"` — `SECTIONS` 끝에 `(HOLDERS, ("세션", "잡은 때"))`, `OPTIONAL_SECTIONS` 에 더한다(비면 머리를 쓰지 않는다). 줄 검사: `세션` 은 세션 꼴, `잡은 때` 는 `STAMP_RE` 꼴이거나 `-`.
- Produces: `conductor_state.note_holder(data: dict, session: str, when: str) -> None` — `data[HOLDERS]` 에서 그 세션의 줄을 빼고 `{"세션": session, "잡은 때": when}` 을 끝에 붙인다(이력은 마지막으로 잡은 차례 · 세션마다 한 줄).
- Produces: `conductor_state.marker_stamp(d: Path) -> str` — 표지 파일의 바뀐 때를 `YYYY-MM-DD HH:MM ±HHMM` 으로, 읽지 못하면 `-`.

쓰는 자리(`conductor_ledger.py`):
- `c_claim` 이 「acquired」 면 지금의 `_check_state` 쓰기 대신 `update(root, roadmap, session, lambda d: cs.note_holder(d, session, <지금 시각 · 시간대 붙은 꼴>))`.
- 「held」 면 이력에 그 세션 줄이 없을 때만 `update(..., lambda d: cs.note_holder(d, session, cs.marker_stamp(<표지 폴더>)))` 로 쓰고(이 고침 전에 표지를 잡은 세션 — Review Focus 3), 있으면 아무것도 쓰지 않는다(지금처럼).
- `c_takeover` 도 「acquired」 와 같은 쓰기.
- 지금 시각은 `datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")` 꼴이다(`conductor_branch.stamp` 와 같은 꼴 — 그 모듈을 가져오지 않는다).

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_conductor_state.py` 에:

```python
def test_holders_section_round_trip(self):
    d = cs.empty()
    cs.note_holder(d, SID_A, "2026-12-01 10:00 +0900")
    cs.note_holder(d, SID_B, "2026-12-02 10:00 +0900")
    cs.note_holder(d, SID_A, "2026-12-03 10:00 +0900")                       # 다시 잡으면 끝으로 · 잡은 때를 새로
    self.assertEqual([(r["세션"], r["잡은 때"]) for r in d[cs.HOLDERS]],
                     [(SID_B, "2026-12-02 10:00 +0900"), (SID_A, "2026-12-03 10:00 +0900")])
    text = cs.render_machine(RM, d)
    self.assertEqual(cs.parse_machine(text, RM)[cs.HOLDERS], d[cs.HOLDERS])
    self.assertNotIn("## " + cs.HOLDERS, cs.render_machine(RM, cs.empty()))  # 비면 머리를 쓰지 않는다

def test_holders_rows_are_checked(self):
    for bad in (("짧음", "2026-12-01 10:00 +0900"), (SID_A, "2026-12-01 10:00"), (SID_A, "어제")):
        ...  # 그 줄을 담은 기계 상태 글을 parse_machine 하면 MachineError
    ...  # (SID_A, "-") 는 읽힌다
```

`tests/test_conductor_ledger.py` 에(이 파일의 표지 테스트 준비를 쓴다):

```python
def test_claim_and_takeover_note_holders(self):
    # claim A → release A → claim B → takeover A → 이력은 [B, A], 잡은 때는 시간대 붙은 꼴
    # 같은 A 가 쥔 채로 claim 하면(held) 이력은 그대로(줄 수 · 값)
def test_held_claim_adds_a_missing_holder(self):   # 이 고침 전에 표지를 잡은 세션 — Review Focus 3
    # 표지 파일만 만들고(cs.acquire) 기계 상태에 이력이 없는 채로 claim → held · 이력에 그 세션 한 줄 · 잡은 때는 표지 파일의 바뀐 때
```

- [ ] **Step 2: 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state.py plugins/spec-distill/tests/test_conductor_ledger.py`
Expected: 새 행이 `HOLDERS` · `note_holder` 없음으로 실패.

- [ ] **Step 3: 고친다**

위 인터페이스대로. `update` 가 기계 상태를 읽지 못하면 지금의 `_check_state` 와 같은 길(같은 종료 코드)로 끝난다.

`references/roadmap-ontology.md` 의 「기계 상태」 행 넷째 칸(담는 것)을 고친다 — 그 행의 다른 칸은 그대로다.

이전: 「PR 캐시 · 실행 원장 위치 · 자원 · agent · 작업 · 기다리는 질문 · 지금 묻는 질문 · 쌓인 기록 · 확인한 끝」

이후: 「PR 캐시 · 실행 원장 위치 · 자원 · agent · 작업 · 기다리는 질문 · 지금 묻는 질문 · 쌓인 기록 · 확인한 끝 · 표지 세션(지휘 표지를 잡은 세션과 잡은 때 — 사람 줄 대조 판정이 읽는다)」

`tests/test_roadmap_ontology.py` 는 이 칸을 코드의 `SECTIONS` 와 견주지 않는다(백틱 링크 토큰만 `COLUMNS` 와 견준다) — 그래도 문서를 고쳤으니 Step 4 에서 돌린다.

- [ ] **Step 4: 돌린다**

Run: Step 2 의 명령 + `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_control_plane.py plugins/spec-distill/tests/test_leader_seat.py plugins/spec-distill/tests/test_roadmap_ontology.py` 그리고 `bash plugins/spec-distill/tests/test_control_plane.sh`
Expected: 모두 통과. 표지를 잡은 뒤 기계 상태 전문을 견주는 단언이 붉으면 `## 표지 세션` 절만 다른지 보고 기대값을 고친 뒤 뒤집기 표에 적는다.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/scripts/conductor_state.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/references/roadmap-ontology.md plugins/spec-distill/tests/test_conductor_state.py plugins/spec-distill/tests/test_conductor_ledger.py
git commit -m "feat(spec-distill): 지휘 표지를 잡을 때마다 표지 세션 이력을 쌓는다"
```

---

### Task 6: 이력의 세션을 함께 읽는 판정과 알림 (c5 — 판정)

**Files:**
- Create: `scripts/holder_history.py` — 기계 상태의 이력을 판정에 넘길 `Sessions` 로
- Modify: `scripts/human_lines.py` — `Holder` · `Sessions` · `HistoryUnreadable` · `Scope.sessions` · `match` 의 다른 세션 읽기
- Modify: `references/team-files.md` — ① 의 「같은 기록 파일에」 를 이력까지로 · 알림 두 줄 · 막지 못하는 것
- Test: `tests/test_human_judge.py`(판정 함수 행) · `tests/test_human_lines.py`(`holder_history`)

**Interfaces:**
- Produces (`human_lines`):
  - `class Holder(NamedTuple): session: str; taken: Optional[float]` — 표지를 마지막으로 잡은 때(epoch 초), 모르면 `None`. 목록의 차례가 이력의 차례다.
  - `class HistoryUnreadable(Exception)` — 글이 한 줄 사유.
  - `class Sessions` — `__init__(self, load: Callable[[], list])`(`load` 는 `Holder` 목록을 내거나 `HistoryUnreadable` 을 낸다 — 처음 판정이 부를 때 한 번만 부른다) · `holders(self) -> list` · `missing(self, session: str, line: str) -> None` · `unlisted(self, line: str) -> None` · `notes(self) -> list`(그 출력의 알림 글들 — `알림:` 머리 없이, 「기록 없음」 한 줄 · 「이력에 없다」 한 줄, 해당이 없으면 없음).
  - `Scope` 끝에 `sessions: Optional[Sessions] = None` — `None` 이면 지금처럼 줄의 세션 기록만 본다.
- Produces (`holder_history`): `sessions(root, roadmap_rel: str) -> human_lines.Sessions` — `roadmap_rel` 은 `team.roadmap` 이다(기계 상태 머리의 `roadmap` 은 `claim` 이 받은 `--roadmap` 글자 그대로라 둘이 같아야 읽힌다 — 다르면 `HistoryUnreadable` 로 막는 쪽이고, Task 7 의 자리 행이 실제 `claim` 뒤에 읽히는 것을 잰다). `load` 는 `conductor_state.load(machine_path(state_root(root), roadmap_rel), roadmap_rel, skip=<표지 세션 밖의 모든 절>)` 의 `HOLDERS` 줄을 `Holder(세션, 잡은 때의 epoch | None)` 로 바꾼다. `MachineError` · `WriterStop` · `OSError` 는 `HistoryUnreadable` 로. 기계 상태 파일이 없으면 빈 목록.
- 알림 글(사용자가 고른 글 — 바꾸지 않는다. 괄호 안은 닿는 것):
  - `이 세션의 기록이 없어 보지 못했다 — 세션 <n>개 · 닿는 승인 줄 <m>개 — 그 줄을 다시 승인받으면 그친다(<세션 앞 8자> · … / <줄>, …)`
  - `이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다(<줄>, …)`
  - `<줄>` 은 `<종류> <과제>@<판>`(예: `spec 승인 E1@1a2b3c4d`). 같은 줄 · 같은 세션은 한 번만.

`match` 가 더 하는 일(줄의 세션 기록 판정 · `_later(found[at + 1:])` 다음, 쌍둥이 줄 검사 앞 — `scope.sessions` 가 있을 때만):
1. `holders()` 가 `HistoryUnreadable` 이면 「확인 못 함 — 표지 세션 이력을 읽지 못했다 — <사유>」.
2. 줄의 세션이 이력에 없으면 `unlisted(<줄>)`.
3. 이력의 세션마다(줄의 세션은 빼고 · 세션마다 한 번): `locate` 가 `Missing` 이면 — 그 세션이 「그 줄에 대해 끝난 세션」 이 아닐 때만 `missing(세션, <줄>)` 하고 넘어간다. 그 밖의 `Unreadable`(폴더 · 둘 이상 · 파일을 읽다 깨짐)은 「확인 못 함 — 표지 세션 <앞 8자> 의 기록을 읽지 못했다 — <사유>」.
4. 「끝난 세션」: 그 세션의 `taken` 이 있고, 이력에서 바로 다음 줄이 있고 그 줄의 `taken` 이 있고, 그 값 + 60 ≤ 줄의 답 시각(`session_record.epoch`)일 때 — 이력의 시각은 분 단위라 60초를 더해 막는 쪽으로 둔다.
5. 읽은 답 가운데 열쇠가 줄의 기록 파일의 답 열쇠들에 이미 있는 것은 뺀다(이어받은 세션의 복사 — 한 번만 센다). 시각이 줄의 답 시각 이상이거나 읽지 못한 답을 남긴다(같은 초는 뒤로 센다).
6. 줄의 기록의 뒤 답과 3 – 5 의 답을 (시각 — 읽지 못한 시각은 맨 뒤) 차례로 이어 `_later` 에 넘긴다. 지금 `_later` 가 사람 아님을 빼고 · 모름을 확인 못 함으로 · 다른 라벨을 어긋남으로 내는 길은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_human_judge.py` 에 클래스 `OtherSessions(SeededRepo)` 를 더한다(이름이 `H.Sessions` 와 겹치지 않게). 세션 번호 셋(`S` · `S2 = "…bbbb"` · `S3 = "…cccc"`)과 도우미 — `v` 는 `Match.v` 와 같은 것을 이 클래스에도 둔다:

```python
def scoped(self, raw, holders, tip=None):   # 이력을 손으로 넘긴 Scope — holder_history 를 거치지 않는다
    box = H.Sessions(lambda: list(holders))
    return H.match(H.Scope(self.git, TEAM, JOB, tip or self.tip, (raw,), True, box), raw), box

def at(self, s):   # 「2026-11-18T12:00:00Z + s 초」 의 epoch
```

행(설계 §2.2 · AC14 의 문장 하나씩):

```python
def test_a_later_session_takes_the_approval_back(self):
    real = self.approve(self.tip)                                      # S · 12:00
    rev = H.parse(real).rev
    SF.add_answer(self.conf, S2, [(H.head(JOB, rev) + " — 다시", "수정 필요")], when="2026-11-18T13:00:00.000Z")
    hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))]
    self.assertEqual(self.v(real), H.PASS)                             # 이력 없이는 못 본다(닫기 전 구멍)
    got, box = self.scoped(real, hs)
    self.assertEqual((got.verdict, H.LATER_ANSWER in got.why), (H.MISMATCH, True))
    self.assertEqual(box.notes(), [])

def test_three_sessions_and_coming_back(self):
    # S → S2 → S3 이력에서 S3 의 「수정 필요」 → 어긋남
    # S 가 줄을 적고 S2 로 넘겼다가 S 로 돌아와(이력 [S2, S]) S 의 기록 뒤쪽에 「수정 필요」 → 어긋남(지금 길)
    # S2 에서 승인 줄을 적고(근거 S2) S 로 돌아와 「수정 필요」 → 어긋남(72cca063#r1.1)

def test_same_second_counts_as_later(self):   # Review Focus 2
    # 다른 세션의 답이 줄의 답과 같은 초 → 어긋남

def test_unreadable_other_record_is_unchecked(self):
    # 이력 세션의 기록 파일에 JSON 줄이 하나도 없다 → 확인 못 함 · 사유에 그 세션 앞 8자
    # 같은 세션 기록이 두 프로젝트 폴더에 있다 → 확인 못 함(알림 아님 — Review Focus 4)

def test_missing_records_are_one_note_per_output(self):
    # 줄 둘(spec 승인 · 계획 검토 plan 1)을 같은 Sessions 로 판정, 이력 [S2(기록 없음), S3(기록 없음), S] → 둘 다 지남
    # box.notes() 가 정확히 한 줄: 「이 세션의 기록이 없어 보지 못했다 — 세션 2개 · 닿는 승인 줄 2개 — 그 줄을 다시 승인받으면 그친다(」 로 시작

def test_ended_sessions_leave_the_note(self):
    # 이력 [S2(taken t1, 기록 없음), S(taken t2)], t2 + 60 <= 줄의 답 시각 → 알림 없음
    # 같은 이력에서 줄의 답이 t2 + 30 → 알림 있음(분 단위 경계)
    # S2 의 taken 이 None(「-」) → 알림 있음
    # S2 가 마지막 줄(넘기지 않음) → 알림 있음

def test_line_session_missing_is_unchecked_as_before(self):
    # 줄의 세션 기록이 없고 이력이 있다 → 확인 못 함(알림 길이 아니다 — 0d02e2a7#r3.2)

def test_unknown_time_in_another_session_is_unchecked(self):
    # 이력 세션의 같은 물음 답에서 timestamp 를 뺐다(drop=("timestamp",)) → 확인 못 함

def test_copied_entries_count_once(self):
    # S2 기록에 S 의 근거 답 항목을 같은 uuid 로 복사해 두고(entry=…), 근거를 가리키는 다른 줄이 없으면 → 지남(쌍둥이로 세지 않는다)
    # S2 에 복사된 근거 뒤의 「수정 필요」 와 같은 항목 → 어긋남 한 번(사유 하나)

def test_line_session_not_in_history(self):
    # 이력 [S2] · 줄의 세션 S · S2 에 뒤 「수정 필요」 → 어긋남 + notes 에 「이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다(」
    # 이력 [] → 줄의 세션만 · 지남 · 같은 알림 한 줄
    # 이력을 읽지 못함(load 가 HistoryUnreadable) → 확인 못 함

def test_without_sessions_nothing_changes(self):
    # Scope 에 sessions 를 주지 않으면 다른 세션의 「수정 필요」 가 있어도 지남(지금 동작 — 부르는 자리의 락은 Task 7)
```

`tests/test_human_lines.py` 에 클래스 `HolderHistory`:

```python
def test_reads_holders_from_machine_state(self):
    # 임시 상태 루트(작업 폴더의 .git 옆)에 표지 세션 두 줄을 담은 machine.md → Holder 둘(epoch 가 시간대를 반영 · 「-」 는 None)
def test_absent_file_is_empty_and_broken_file_is_unreadable(self):
    # 파일 없음 → [] · 다른 로드맵의 기계 상태 · 더 새 판이 쓴 기계 상태 → HistoryUnreadable
    # 다른 절이 깨진 기계 상태(PR 줄의 칸 수가 틀림)는 표지 세션 줄을 읽는다(skip)
def test_old_machine_state_without_the_section_is_empty(self):   # Review Focus 3
```

- [ ] **Step 2: 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py plugins/spec-distill/tests/test_human_lines.py`
Expected: 새 행이 `Holder` · `Sessions` · `holder_history` 없음으로 실패하고, `test_a_later_session_takes_the_approval_back` 의 첫 단언(이력 없이 지남)은 지금 통과한다.

- [ ] **Step 3: 고친다**

위 인터페이스와 차례대로. `human_lines` 는 `conductor_state` 를 가져오지 않는다(이력은 `load` 로만 받는다).

형식 정본 ① 의 첫 문장 「근거가 가리키는 답보다 뒤에 같은 기록 파일에 같은 물음의 답이 있고」 를 「근거가 가리키는 답보다 뒤에 — 그 기록 파일에서, 그리고 표지 세션 이력의 다른 세션 기록에서 답의 시각이 뒤인 것 가운데 — 같은 물음의 답이 있고」 로 바꾸고, ① 뒤에 항목 하나를 더한다:

「- 표지 세션 이력 — 지휘 표지를 잡을 때마다(`claim` · `--takeover`) 기계 상태의 `## 표지 세션` 절에 세션과 잡은 때를 쌓는다(세션마다 한 줄 · 마지막으로 잡은 차례). 이력의 다른 세션 기록 파일이 있는데 읽지 못하면 그 줄은 「확인 못 함」 이다. 파일이 없으면(정리 기간이 지나 지워짐 · 다른 기계) 멈추지 않고 출력마다 한 줄 「이 세션의 기록이 없어 보지 못했다 — … — 그 줄을 다시 승인받으면 그친다」 를 낸다 — 그 세션이 표지를 넘긴 때(이력의 다음 줄이 잡은 때)가 줄의 답보다 앞이면 그 줄에는 세지 않고, 잡은 때가 없는 줄의 세션은 센다. 줄을 적은 세션이 이력에 없으면 이력의 세션을 함께 보고 「이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다」 를 낸다(멈추지 않는다). 기계 상태는 그 기계의 것이라 다른 기계에서 고른 답은 보지 못한다.」

`막지 못하는 것` 목록에 「표지를 쥐지 않은 세션에서 고른 답의 기록이 지워진 것」 을 더한다(설계 §2.2 의 남는 것).

- [ ] **Step 4: 돌린다**

Run: Step 2 의 명령 + `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py plugins/spec-distill/tests/test_session_record.py` + `bash shared/tests/test_python_floor.sh` · `bash shared/tests/test_no_new_duplication.sh` · `bash shared/tests/test_inline_python_isolated.sh` · `bash shared/tests/test_plugin_root_no_cwd_fallback.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py` · `bash plugins/spec-distill/tests/test_check_brief.sh`
Expected: 모두 통과.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/scripts/holder_history.py plugins/spec-distill/scripts/human_lines.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_human_judge.py plugins/spec-distill/tests/test_human_lines.py
git commit -m "fix(spec-distill): 리더 세션이 바뀐 뒤 물린 승인도 대조 판정이 잡는다"
```

---

### Task 7: 판정이 도는 자리와 알림 줄 (c5 자리 · c4b)

**Files:**
- Modify: `scripts/team_status.py` — `Reader` 가 알림을 모은다 · `scope` 가 `sessions` 를 싣는다 · 상태 보기 블록 알림
- Modify: `scripts/start_bundle.py` · `scripts/job_results.py` · `scripts/walk_table.py` — 알림 줄
- Modify: `scripts/conductor_ledger.py` — `_record_human` · `c_human_check` · `_counts_off` 의 `Scope` 에 이력 · 알림 줄
- Modify: `references/team-files.md` — 시작 묶음 · 결과 대조 · 걸음 보기 · 상태 보기 · `human-check` 가 알림을 낸다는 문장
- Modify: `tests/fixtures/team_repo.sh` — 표지 넘기기 도우미
- Test: `tests/test_human_record.sh`(줄을 쓸 때 · `human-check`) · `tests/test_start_bundle.sh` · `tests/test_job_results.sh` · `tests/test_walk_next.sh` · `tests/test_team_status.sh` · `tests/test_human_judge.py`(자리 락)

**Interfaces:**
- Consumes: `holder_history.sessions(root, roadmap_rel)` · `human_lines.Sessions.notes()`(Task 6).
- Produces: `team_status.Reader.sessions(self) -> human_lines.Sessions` — 처음 부를 때 `holder_history.sessions(self.git.cwd, self.team.roadmap)` 를 지어 둔다. `Reader.scope(...)` 는 `Scope(..., self.gate_on(), self.sessions())` 를 낸다. 꼴 판정만 하는 자리는 `load` 가 불리지 않으니 기계 상태를 읽지 않는다.
- Produces: `team_status.Reader.take_notes(self) -> list` — 그때까지 모인 알림 글(겹침 없이, `알림:` 머리 없이)을 내고 비운다: `job_tips` 가 뺀 갈라진 브랜치마다 `<브랜치> 의 줄을 읽지 않았다 — <갈라짐 사유>` · `scope` 가 받은 `collect` 의 알림 · `sessions().notes()`.
- Produces: `team_repo.sh` 의 `hand_over <세션>` — 지금 쥔 세션이 `release` 하고 그 세션이 `claim` 한다(rc 를 확인한다). `SID3="00000000-0000-4000-8000-00000000c0e1"`.

자리마다 알림을 싣는 곳:
- 시작 묶음(`_job_bundle`): 관문 판정 뒤 `notices` 에 `reader.take_notes()` 를 더한다. 관문이 멈출 때(`Refused`)도 그 알림을 멈춤 글 뒤에 `알림: ` 줄로 싣는다.
- 결과 대조(`_check`): `job_guard` 알림 줄 다음에 `reader.take_notes()` 를 `알림: ` 줄로.
- 걸음 보기(`next`): 관문 꺼짐 알림 줄 다음 · `표:` 줄 앞에.
- 상태 보기(`Reader.progress`): `passed(...)` 다음에 `block["notes"].extend(self.take_notes())`.
- `human-check`: 판정 루프가 끝난 뒤 이력 알림(`sessions.notes()`)을 지금의 `알림:` 줄들 바로 뒤에 넣는다 — `_check_tips` 의 알림과 `collect` 알림은 지금처럼.
- `record --human`: 쓰기 전 대조(`HL.match`) 다음에 이력 알림을 `[spec-distill] 알림: ` 줄로 — 그 판정이 멈추게 해도 낸 뒤에 멈춘다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

대조 판정 자리 넷(AC14 아래 문장 — 자리마다 한 행):

```bash
# tests/test_human_record.sh — 줄을 쓸 때 · human-check
# 준비: SID 가 claim · spec 승인 질문에 통과 답 → hand_over "$SID3" → SID3 기록에 같은 머리 질문 「수정 필요」 → hand_over "$SID"
assert_eq "$(rec)" "1" "AC14 · 줄을 쓸 때: 다른 표지 세션의 뒤 「수정 필요」 로 쓰지 않는다"
assert_contains "$(cat "$T/led.txt")" "그 머리로 더 뒤에 고른 답이 있다" "AC14 · 줄을 쓸 때: 사유"
# 같은 준비에서 줄을 먼저 적어 둔 경우
assert_eq "$(led human-check --roadmap "$RM" --job E1)" "1" "AC14 · human-check: 어긋남"
assert_contains "$(cat "$T/led.txt")" "어긋남 — - spec 승인" "AC14 · human-check: 그 줄"
# 기록이 없는 세션: SID3 의 기록 파일을 지운 레포에서
assert_eq "$(led human-check --roadmap "$RM" --job E1)" "0" "AC14 · human-check: 기록 없는 세션은 멈추지 않는다"
assert_contains "$(cat "$T/led.txt")" "알림: 이 세션의 기록이 없어 보지 못했다 — 세션 1개" "AC14 · human-check: 알림 한 줄"
```

`tests/test_start_bundle.sh` · `tests/test_job_results.sh` 에도 같은 준비(다른 표지 세션의 뒤 「수정 필요」)로 한 행씩 — 시작 묶음은 멈추고 사유에 「그 머리로 더 뒤에 고른 답이 있다」, 결과 대조는 거절(1)이고 거절 사유에 같은 글. 각 파일에 기록 없는 세션의 알림 줄 한 행(`알림: 이 세션의 기록이 없어 보지 못했다`)을 더한다.

갈라진 브랜치 알림(AC16 — 자리 넷): 과제 블록의 둘째 브랜치를 로컬과 origin 이 서로 조상이 아니게 만든 레포(`test_human_record.sh` 의 K12 준비와 같은 꼴)에서

```bash
assert_contains "$(cat "$T/out.txt")" "알림: <둘째 브랜치> 의 줄을 읽지 않았다 — 갈라짐" "AC16 · 시작 묶음"
# test_job_results.sh · test_walk_next.sh · test_team_status.sh(상태 보기의 그 블록 notes 와 화면) 에 같은 단언 한 행씩
```

결정 기록을 읽지 못한 끝(`collect` 알림)은 시작 묶음 행 하나만 더한다(같은 함수가 모은다).

걸음 보기 · 상태 보기 — 물러선 답이 있어도 출력이 같다(AC14 아래 문장): 다른 표지 세션의 뒤 「수정 필요」 를 더하기 전과 뒤의 `walk_table.py next` 출력과 상태 보기 JSON 의 그 블록이 같다는 행을 `test_walk_next.sh` · `test_team_status.sh` 에 하나씩.

꺼진 대조(Review Focus 5): `human_gate: 끔` 레포에서 `human-check` 출력에 「표지 세션」 · 「기록이 없어」 가 없고 지금 출력과 같다(`test_human_record.sh`).

자리 락(`tests/test_human_judge.py`):

```python
def test_every_production_scope_carries_sessions(self):   # 한 자리만 옛 판정(줄의 세션만)으로 남지 않게
    # scripts/*.py 의 ast 에서 `Scope(` 호출(속성 이름 Scope)마다 위치 인자 7개이거나 sessions= 키워드가 있다
    # 양성 대조: 'HL.Scope(a, b, c, d, e, f)' 를 심은 글에서는 걸린다
```

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_human_record.sh` · `bash plugins/spec-distill/tests/test_start_bundle.sh` · `bash plugins/spec-distill/tests/test_job_results.sh` · `bash plugins/spec-distill/tests/test_walk_next.sh` · `bash plugins/spec-distill/tests/test_team_status.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py`
Expected: AC14 · AC16 · 자리 락 행이 실패하고, 출력이 같다는 행과 꺼진 대조 행은 통과한다.

- [ ] **Step 3: 고친다**

위 자리대로. `Reader.job_tips` 는 갈라진 브랜치를 지금처럼 빼되 알림을 모은다. `_counts_off` 의 `Scope` 는 `scope.sessions` 를 그대로 넘긴다(꺼진 길이라 읽지 않는다). `_record_human` 은 `holder_history.sessions(root, t.team.roadmap)` 를 지어 `Scope` 에 싣는다. 형식 정본에는 「읽지 못한 끝과 갈라진 브랜치는 시작 묶음의 관문 · 결과 대조 · 걸음 보기가 `알림:` 줄로, 상태 보기가 그 블록의 `정보:` 줄로 낸다」 를 사람 줄 판정 절에 한 문장으로 더한다.

- [ ] **Step 4: 돌린다**

Run: Step 2 의 명령 + `bash plugins/spec-distill/tests/test_human_gate.sh` · `bash plugins/spec-distill/tests/test_human_gate_e2e.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_team_docs.py plugins/spec-distill/tests/test_walk_table.py`
Expected: 모두 통과.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/scripts/team_status.py plugins/spec-distill/scripts/start_bundle.py plugins/spec-distill/scripts/job_results.py plugins/spec-distill/scripts/walk_table.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/fixtures/team_repo.sh plugins/spec-distill/tests/test_human_record.sh plugins/spec-distill/tests/test_start_bundle.sh plugins/spec-distill/tests/test_job_results.sh plugins/spec-distill/tests/test_walk_next.sh plugins/spec-distill/tests/test_team_status.sh plugins/spec-distill/tests/test_human_judge.py
git commit -m "feat(spec-distill): 대조 판정 자리가 표지 세션 이력을 읽고 버리던 끝을 알린다"
```

---

### Task 8: spec-review 승인 질문의 경고 줄 (a5)

**Files:**
- Modify: `skills/spec-review/SKILL.md` — `## 게이트` 의 「로드맵 속 위치와 이웃 결정 — 2단계 질문 바로 앞」 문단 · `## degrade 채널` 끝 문단
- Test: `tests/test_spec_review_bundle.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_spec_review_bundle.sh` 의 SKILL 배선 절(`GATE_SEC` · `DEG_SEC` 를 읽는 자리 아래)에 더한다.

```bash
POS_PARA="$(awk 'index($0,"**로드맵 속 위치와 이웃 결정 — 2단계 질문 바로 앞.**"){print; exit}' "$SKILL")"
assert_contains "$POS_PARA" "로드맵 속 위치를 보일 수 없다" "AC17: 위치 문단이 그 줄을 다룬다"
assert_contains "$POS_PARA" "질문의 경고 줄" "AC17: 그 줄을 질문의 경고 줄에 싣는다"
assert_contains "$POS_PARA" "channel_lines" "AC17: 그 줄을 channel_lines 에 넣는다"
assert_contains "$DEG_SEC" "「로드맵 속 위치를 보일 수 없다」 줄이 있어도 같다" "AC17: degrade 채널의 「이상 없음」 조건"
```

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_spec_review_bundle.sh`
Expected: 새 네 행이 실패.

- [ ] **Step 3: 고친다**

위치 문단 끝에 더한다: 「출력에 `[spec-distill] 로드맵 속 위치를 보일 수 없다` 로 시작하는 줄이 있으면 그 줄을 `channel_lines` 에 넣고 그 뒤의 글을 질문의 경고 줄에 그대로 잇는다 — 그때 「이상 없음」·「경고 없음」을 쓰지 않는다.」 degrade 채널 끝 문단의 「번호 대조 경고가 있으면 셋이 비었어도 「이상 없음」·「경고 없음」은 쓰지 않는다.」 바로 뒤에 「「로드맵 속 위치를 보일 수 없다」 줄이 있어도 같다.」 를 붙인다(그 앞 문장은 바꾸지 않는다 — 있는 락이 문다).

- [ ] **Step 4: 변이로 이빨을 본다**

새 두 문장을 하나씩 지운 사본에서 그 행이 붉어지는지 보고 되돌린다(`git diff HEAD -- plugins/spec-distill/skills` 가 빈 것을 확인).

- [ ] **Step 5: 돌린다**

Run: `bash plugins/spec-distill/tests/test_spec_review_bundle.sh` · `bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`
Expected: 모두 통과.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/tests/test_spec_review_bundle.sh
git commit -m "fix(spec-distill): 로드맵 위치를 못 보인 리뷰는 승인 질문에 경고로 싣는다"
```

---

### Task 9: human-check 의 브랜치 차례와 계획 1 잔여 테스트 (a12.5 · a12.7 — AC18)

**Files:**
- Test: `tests/test_human_record.sh` · `tests/test_conductor_ledger.py`

이 과제는 테스트만 더한다(지금 동작을 문다). 행마다 `_match_unplanned` · `session_record.locate` · `_human_target` 의 해당 갈래를 바꾸는 변이에서 붉어지는 것을 보고 되돌린다.

- [ ] **Step 1: 행을 쓴다**

- a12.5a — `test_human_record.sh`: 계획 번호 없는 줄(`spec 승인`)이 머지되지 않은 두 브랜치 끝 모두에서 지나지 못하는 레포(두 끝 모두 설계 본문을 고쳐 낡음) → `human-check` 의 사유가 블록 `브랜치:` 의 첫 브랜치 끝을 앞에 단다(`<첫 브랜치> 끝에서:`). 변이: `_match_unplanned` 의 차례를 뒤집으면 붉다.
- a12.5b — 같은 파일: 과제 브랜치가 모두 머지된 뒤 → 기본 브랜치에서 판정해 지남(사유 앞에 브랜치 이름 없음). 변이: `if not open_tips` 갈래의 `fallback` 을 다른 끝으로 바꾸면 붉다.
- a12.7a — 같은 파일의 「AC6」 세션 기록 폴더 행: 지금 행은 이름을 「세션 기록 폴더가 없다」 로 고치고(단언 그대로 — 뒤집기 표에 이름만 바뀐 것으로 적는다), 폴더는 있고 파일이 없는 행을 더한다(`세션 기록 파일을 찾지 못했다`).
- a12.7b — `test_conductor_ledger.py` 의 `HL.match` 를 바꿔 부르는 모의(지금 인자를 무시한다): 모의가 받은 `Scope` 의 `job` · `tip` · `lines`(쓰려던 줄을 담는다) · `sessions`(None 이 아니다)와 `raw` 를 단언한다.
- a12.7c — `test_conductor_ledger.py`: team 형식 머리말인데 `team_layout.team_from_roadmap` 이 거절하는 자리에 둔 로드맵(구현자는 그 함수가 `ValueError` 를 내는 꼴을 읽고 고른다)으로 `ask-head --human "spec 승인"` → 2 · 사유에 그 `ValueError` 글.
- a12.7d — `test_human_record.sh` 의 날짜 행 둘(J28 · K12 근처의 `export TZ=Asia/Seoul`)에서 둘째 행이 자기 `TZ` 를 스스로 정하게 고친다(지금은 앞 행에 기댄다). 단언은 그대로.

- [ ] **Step 2: 돌린다**

Run: `bash plugins/spec-distill/tests/test_human_record.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py`
Expected: 모두 통과. 변이 다섯(a12.5a · 5b · 7a · 7b · 7c)이 각각 붉은 것을 보고 되돌린 뒤 `git diff HEAD -- plugins/spec-distill/scripts` 가 비었다.

- [ ] **Step 3: 커밋한다**

```bash
git add plugins/spec-distill/tests/test_human_record.sh plugins/spec-distill/tests/test_conductor_ledger.py
git commit -m "test(spec-distill): human-check 브랜치 차례와 계획 1 잔여 갈래를 잰다"
```

---

### Task 10: R2 정의 문장 · 판 · CHANGELOG

**Files:**
- Modify: `docs/superpowers/specs/2026-11-18-conductor-walk-gates-design.md` — §2 의 같은 물음 정의 문장(160행 근처) 하나
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: R2 설계의 정의 문장을 고친다**

이전: 「같은 물음은 같은 머리로 시작하는 질문이다 — `spec 승인` · `계획 검토` 는 관문 이름으로 거르지 않고 건너뜀 · 다시 시도 라벨을 고른 답만 빼며, `흐름 승인` 은 관문 이름을 쓴 질문을 빼고, `걸음 건너뜀` 은 같은 관문 이름을 쓴 질문만 센다.」

이후: 「같은 물음은 같은 머리로 시작하는 질문이다 — `spec 승인` · `계획 검토` 는 건너뜀 · 다시 시도 라벨을 고른 답과, 그 줄의 관문이 아닌 관문 이름만 든 건너뛰기 · 다시 시도 질문(선택지에 「건너뛴다」 · 「다시 시도한다」 가 있는 질문)의 답을 빼며, `흐름 승인` 은 든 관문 이름이 `다시 시도 구현 시도 <k>` 뿐인 질문만 빼고, `걸음 건너뜀` 은 같은 관문 이름을 쓴 질문만 센다. 뒤의 답은 줄을 적은 세션의 기록과 표지 세션 이력의 세션 기록에서 함께 찾는다(E4 설계 §2 · 사용자 2026-11-27).」

그 문장 앞뒤(사용자 규칙 「이 답보다 뒤에 … 같다」 · 「사람이 아니라고 잰 답은 세지 않는다」)는 그대로다.

- [ ] **Step 2: 판을 올린다**

Run: `git -C <worktree> fetch origin && git -C <worktree> show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"'`
그 판의 바로 다음 minor(x.(y+1).0)로 `plugin.json` 을 고치고, `CHANGELOG.md` 맨 위에 그 판의 절을 더한다 — 같은 물음 규칙 · 표지 세션 이력과 다른 세션 기록 읽기 · 기록 없는 세션과 이력 밖 세션의 알림 · 버리던 끝의 알림 · spec-review 경고 줄 · 관문 읽기 모음. 같은 플러그인을 고치는 열린 PR 이 같은 번호를 잡았는지 `gh pr list --state open --search "plugins/spec-distill"` 로 보고 겹치면 리더에게 알린다.

- [ ] **Step 3: 돌린다**

Run: `bash shared/tests/test_changelog_integrity.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`
Expected: 통과.

- [ ] **Step 4: 커밋한다**

```bash
git add docs/superpowers/specs/2026-11-18-conductor-walk-gates-design.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 사람 줄 판정 고침의 판을 올리고 R2 정의 문장을 맞춘다"
```

---

### Task 11: 마지막 전체 리뷰 · 수용 기준 보고 · 미룸 · 스위트 대조

**Files:**
- 기록: `.claude/e4-plan2/ac-report.md`(추적 안 됨) · `.claude/e4-plan2/flipped-tests.md`
- Modify: `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` 의 `## 미룸` 표(행 더하기만 — 다른 절은 고치지 않는다)

- [ ] **Step 1: 마지막 전체 리뷰를 띄운다**

고른 실행 방식의 마지막 전체 리뷰에 이것을 싣는다:
- 설계문서 `## Acceptance Criteria` 의 AC 목록 전체 — 이 계획 몫은 AC12 – AC18 · AC36 · AC37 이고 나머지는 「이 계획 몫 아님」.
- §행 대조의 이 계획 조각(a4a · a4b · a5 · a6 · a7 · c4b · c4c · c5 · a12.4a – c · a12.5a · 5b · a12.7a – d)과 처분.
- 뒤집기 표(`.claude/e4-plan2/flipped-tests.md`) — 조각이 말하지 않은 기대값 변경이 있으면 반려다.
- 묻는 것: AC 마다 한 줄씩 `AC12: 구현됨 — <근거(커밋이나 테스트 이름)>` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나), 설계문서 `## 있는 것 검토` 가 고른 것(지휘 표지 holder · 세션 기록 읽기 · 이어받은 세션의 겹친 항목 처리 · `human_lines.py` 의 이름 만들기 함수와 `gate_names_in`)을 실제로 썼는지 — 같은 것을 다시 만들지 않았는지, 과제 사이 이음매(Task 6 의 `Sessions` 를 Task 7 의 모든 자리가 같은 객체로 쓰고 출력마다 알림이 한 줄인지 · Task 5 가 쓴 이력을 Task 6 이 같은 차례로 읽는지 · 종료 코드가 자리마다 지금 길 그대로인지).
- 리뷰어에게 이 계획의 테스트 코드는 계획이 정한 것(plan-mandated)이라는 표시를 함께 싣는다.

리뷰의 AC 보고를 `.claude/e4-plan2/ac-report.md` 에 그대로 적는다.

- [ ] **Step 2: 미룸을 올린다**

AC 보고의 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표에 `| 항목 | 이유 | 받는 곳 |` 꼴로 한 줄씩 더한다.

- [ ] **Step 3: 수용 기준 덮임을 잰다**

Run: `python3 <spec-distill 설치본>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md .claude/e4-plan2/ac-report.md`
Expected: 출력(경고 포함)을 그대로 사용자에게 보인다.

- [ ] **Step 4: 머지 전 전체 스위트 대조**

리더의 머지 전 대조가 공유 잠금 아래에서 한 번 돈다(AC37 — 판정 줄 「새 실패 없음」). 구현자는 돌리지 않는다.

- [ ] **Step 5: 미룸 표를 커밋한다**

```bash
git add docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md
git commit -m "docs(spec): E4 계획 2 의 미룸을 올린다"
```
