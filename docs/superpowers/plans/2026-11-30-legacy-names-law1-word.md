# 옛 이름 지우기와 Law 1 낱말 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec-distill 이 한 판 동안 다시 받던 옛 이름 둘(`state_path.py interview-state` · `repo_defaults.py get|check-path interview_dir`)을 받는 갈래를 지우고, CLAUDE.md Law 1 문장의 「인터뷰 brief」 를 「context brief」 로 맞춘다.

**Architecture:** 받는 갈래만 지운다 — 지운 뒤 옛 이름은 이미 있는 거절 길(`state_path.py` 의 「모르는 하위 명령」, argparse `choices`)로 떨어져 종료 코드 2 다. 옛 기록을 읽는 상수(`OLD_KIND` · `OLD_SETTING_KEY` · `OLD_DEFAULT_DIR` · `OLD_TAIL`)와 설정 파일의 옛 키를 읽는 길은 그대로 둔다. 사라지는 시험 확인은 표 하나로 사용자 승인을 받은 뒤 지운다.

**Tech Stack:** Python 3(표준 라이브러리 · argparse) · bash 셸 시험(`shared/tests/assert.sh`) · unittest.

**Spec:** `docs/superpowers/specs/2026-11-30-legacy-names-law1-word-design.md`

## Global Constraints

- 받는 갈래만 지운다. `legacy_names.py` 의 `OLD_KIND` · `OLD_SETTING_KEY` · `OLD_DEFAULT_DIR` · `OLD_TAIL` 은 지우지 않는다(설계 Anti-goals · K6).
- 옛 이름을 알아보고 「새 이름을 쓰라」 고 안내하는 갈래를 새로 두지 않는다(설계 Anti-goals).
- 설정 파일(`.devbrew.md`)의 옛 키 `interview_dir` 읽기(`merge_layers` · `intent_dirs` · `_old_folder_verdict`), 옛 종류 글자 · 옛 꼴 파일 이름 · 옛 머리 키를 읽는 길은 손대지 않는다(설계 Non-goals).
- 시험을 쓰거나 고치거나 지우기 전에 `docs/testing.md` 를 따른다 — 새 확인은 실패를 먼저 본다.
- 시험의 확인을 지우거나 줄이는 커밋은 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸 표를 사용자가 승인한 **뒤에** 만든다. 구현 담당은 표를 만들어 지휘자에게 돌려보내고 멈춘다 — 스스로 승인하지 않는다.
- 판 올림은 PR 하나에 한 번이다(CLAUDE.md 「메타데이터 & 버전 관리」). spec-distill 만 minor 로 올린다. quality-gates 는 테스트 폴더만 닿아 올리지 않는다.
- 판 번호 · 기본 브랜치 이름은 박지 않는다 — 구현 때 `python3 plugins/spec-distill/scripts/repo_defaults.py default-branch` 와 그 브랜치의 `plugins/spec-distill/.claude-plugin/plugin.json` 에서 읽는다.
- 판 올림 파일 셋(spec-distill 의 `plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md`)은 다른 열린 PR 을 기다리지 않는다. 겹치면 뒤에 머지되는 쪽이 판 번호와 줄을 다시 맞춘다(설계 Constraints 의 예외 — 사용자 승인 2026-11-30).
- Law 1 시험 파일(`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`)은 그 예외가 아니다 — 과제 6 의 갈래대로 열린 PR #362 를 기다린다.
- 과제는 바꾼 파일을 타는 좁은 시험만 돌린다. 전체 스위트(`bash tools/suite/run-all.sh`)를 과제마다 돌리지 않는다 — 머지 전에 지휘자가 레포 설정의 테스트 명령으로 한 번 대조한다(AC8). 그 밖에 전체 스위트가 꼭 필요하면 이 줄로만 돌린다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner e1-impl --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'`
  (잠금을 못 잡으면 주인 · 잡은 시각을 보고한다.)
- 커밋은 pathspec 으로 한다. Conventional Commits · 설명은 한국어 · 메시지 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` 한 줄.
- 새로 쓰는 스크립트 주석 · 문자열에 홀로 쓴 「인터뷰」(앞에 「옛 」 없이)를 넣지 않는다 — `plugins/spec-distill/tests/test_stage_words.sh` 가 `plugins/spec-distill/scripts/*` 를 읽는다.

## Review Focus

시험이 따로 닿지 않던 입력 가운데 사람이 부딪힐 만한 것. 각 줄의 확인은 맡은 과제에 넣었다.

1. git 레포 밖에서 `repo_defaults.py get interview_dir` — 전에는 레포 밖 `get` 만의 옛 키 갈래가 따로 있었다. 지운 뒤에도 rc 2 · 값 없음이어야 한다(과제 4 Step 1).
2. 키 앞에 옵션이 오는 `repo_defaults.py check-path --root <dir> interview_dir <경로>` — 지운 `_old_key_argument` 는 `--root` 를 건너뛰며 옛 키를 찾았다. 순서가 달라도 rc 2 여야 한다(과제 4 Step 1).
3. 설정 파일에 옛 키가 있는 레포에서 옛 키 인자를 부르는 경우 — 되살아나기 가장 쉬운 조건이다. 옛 키만 있는 레포(`$OK`)에서 rc 2 를 본다(과제 4 Step 1).
4. `state_path.py interview-state` 에 새 이름과 같은 올바른 인자를 다 준 경우 — 경로를 계산해 내지 않고 rc 2 이며, stderr 에 「모르는 하위 명령」 사유가 보여야 한다(과제 3 Step 1).
5. 설정 파일의 옛 키 읽기와 옛 꼴 · 옛 종류 글자 읽기 — 이 변경이 건드리지 않아야 한다. 새 확인을 더하지 않고 있는 확인(`test_repo_defaults_git.sh` 의 옛 키 · 두 키 행 · `test_legacy_names.py` · `test_legacy_forms.py` · `test_interview_state.py`)이 그대로 통과하는지 과제 3 · 4 의 좁은 시험에서 본다(AC3).

---

## 파일 지도

| 파일 | 바뀌는 것 | 과제 |
|---|---|---|
| `plugins/spec-distill/scripts/state_path.py` | 옛 하위 명령 갈래 · `interview_state_path` 의 `old` 매개변수 · import 셋 지움 | 3 |
| `plugins/spec-distill/tests/test_state_path.sh` | 옛 하위 명령 확인 묶음(127–138)을 「rc 2 · 경로 없음」 으로 | 3 |
| `plugins/spec-distill/scripts/repo_defaults.py` | `_old_key_argument` 와 `main` 의 `old_key` 갈래 셋 지움 | 4 |
| `plugins/spec-distill/scripts/legacy_names.py` | `OLD_STATE_COMMAND` · `rename_notice` 지움 | 4 |
| `plugins/spec-distill/tests/test_repo_defaults_git.sh` | 옛 키 인자 확인(226–242 · 258–266)을 「rc 2」 로 | 4 |
| `plugins/spec-distill/tests/test_repo_defaults.py` | 옛 키 인자 시험 하나 지움 · `test_get_choices` 주석 | 4 |
| `docs/removed-tests.md` | 사라진 확인마다 한 줄 | 3 · 4 |
| `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` | minor 올림 · `### Removed` | 5 |
| `CLAUDE.md` · (갈래에 따라) `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | Law 1 낱말 | 6 |

---

### Task 1: 가벼운 다시 확인

설계문서가 근거로 든 자리가 지금도 그런지 본다. 커밋하지 않는다. **다르면 고치지 말고 멈춰 지휘자에게 보고한다.**

**Files:** 읽기만 한다.

**Interfaces:**
- Consumes: 없음
- Produces: 과제 2 가 쓰는 「지금 줄 번호」(아래 기대값과 같으면 그대로), 과제 5 가 쓰는 기본 브랜치 이름 · 그 브랜치의 spec-distill 판.

- [ ] **Step 1: 지울 이름의 자리를 센다**

Run: `git grep -n -E "rename_notice|OLD_STATE_COMMAND|_old_key_argument|old_key|old_name|old=old_name|다음 minor 판" -- plugins/spec-distill/scripts`
Expected(계획을 쓸 때 본 값): `legacy_names.py:31`(`OLD_STATE_COMMAND`) · `:91–93`(`rename_notice`) · `repo_defaults.py:644–662`(`_old_key_argument`) · `:682 · :695 · :718 · :726 · :727`(`old_key`) · `state_path.py:45–46`(import) · `:436–440`(옛 이름 갈래) · `:493`(`old=old_name`). `repo_defaults.py:319–329` 의 `old_key` 는 설정 파일 옛 키 읽기라 남는 자리다.

- [ ] **Step 2: `interview_state_path` 를 `old` 로 부르는 곳을 센다(설계 Handoff 「다시 셀 것」 첫째)**

Run: `git grep -n "interview_state_path" -- plugins shared tools`
Expected: 정의(`state_path.py:341`) · `state_path.py:492`(`old=old_name`) · `interview_state.py:24`(import) · `interview_state.py:180`(`old` 없이 부름). `old` 로 부르는 곳은 `state_path.py:492–493` 하나뿐 → 매개변수째 지운다.

- [ ] **Step 3: 갈래를 지운 뒤 쓰이지 않게 되는 import 를 센다(Handoff 「다시 셀 것」 둘째)**

Run: `grep -n -E "OLD_STATE_COMMAND|OLD_TAIL|rename_notice|OLD_DEFAULT_DIR" plugins/spec-distill/scripts/state_path.py`
Expected: `OLD_STATE_COMMAND`(45 · 436 · 438) · `rename_notice`(46 · 438) · `OLD_TAIL`(46 · 362) · `OLD_DEFAULT_DIR`(45 · 243). 지우는 import 는 `OLD_STATE_COMMAND` · `OLD_TAIL` · `rename_notice` 셋이고 `OLD_DEFAULT_DIR` 은 남는다. `repo_defaults.py` 는 `legacy_names` 모듈째 import 하므로 import 줄은 그대로다.

- [ ] **Step 4: 열린 PR 의 상태와 기본 브랜치의 판을 읽는다**

Run: `gh pr view 362 --json state,mergedAt` · `gh pr view 360 --json state` · `gh pr view 363 --json state` · `python3 plugins/spec-distill/scripts/repo_defaults.py default-branch` · `git fetch origin` 뒤 `git show origin/<기본 브랜치>:plugins/spec-distill/.claude-plugin/plugin.json`
Expected(계획을 쓸 때, 2026-11-30): #362 · #360 · #363 OPEN, #357 은 MERGED(설계 때는 열려 있었다 — 그래서 기본 브랜치의 spec-distill 판이 10.4.0 이고 이 브랜치의 `plugin.json` 은 10.3.0 이다). 판 번호는 과제 5 가 그때 다시 읽는다 — 여기서는 적어 두기만 한다.

- [ ] **Step 5: 셋 다 기대와 같으면 과제 2 로 간다. 줄 번호만 밀렸으면 새 번호를 적고 간다. 자리 · 부르는 곳 · import 가 다르면 멈추고 무엇이 다른지 보고한다.**

---

### Task 2: 사라지는 확인의 승인 표 만들기 (AC5)

표를 만들어 지휘자에게 돌려보내고 **멈춘다**. 커밋하지 않는다. 과제 3 · 4 의 지우는 커밋은 이 표의 사용자 승인 뒤에만 만든다.

**Files:**
- Create(추적하지 않음): 작업 트리의 `.claude/e1-removal-table.md` — `.gitignore` 의 `/.claude/*` 가 덮는다.

**Interfaces:**
- Consumes: 과제 1 의 줄 번호.
- Produces: 승인된 표 — 과제 3 · 4 가 지울 확인의 목록, 과제 3 · 4 가 `docs/removed-tests.md` 에 옮길 「지키던 것」 · 「지금 지키는 것」, PR 본문에 그대로 실을 표.

- [ ] **Step 1: 「짝을 잃는 확인」 둘을 지울지 둘지 정한다(설계 Deferred to plan 둘째 참고)**

대상:
- 「새 이름 호출에는 그 알림이 없다」 — `test_state_path.sh:135` · `test_repo_defaults_git.sh:236–237`.
- 옛 · 새 이름의 종료 코드를 견주는 확인 — `test_state_path.sh:136–138`(인자 오류 rc 같음) · `test_repo_defaults_git.sh:233–235`(거절 rc 같음).

기본은 **지운다**. 이유: 알림 글이 코드에서 사라지면 「없다」 확인은 「있을 때 잡힌다」 짝을 잃어 공허하다(`docs/testing.md` 「망가뜨려 보기」 넷째 줄) — 알림 글이 되살아나는지는 AC4 의 `git grep` 이 본다. rc 를 견주는 확인은 옛 이름에 자기 갈래가 없어져 견줄 대상이 없다 — 옛 이름의 rc 는 과제 3 · 4 의 새 「rc 2」 확인이 직접 문다(`test_repo_defaults_git.sh:233–235` 는 지우지 않으면 rc 2 대 3 으로 실패한다). 둘 가운데 하나라도 두는 쪽이 맞다고 보면 그 이유를 표 아래 한 줄로 적는다.

- [ ] **Step 2: 다섯 칸 표를 쓴다**

칸: 테스트(파일과 케이스 · HEAD 줄 범위) · 판정(「값 대비 비용」 의 어느 줄, 또는 「지우기(동작이 사라져 지킬 문장이 없음)」 · 「…— 같은 자리를 반대 뜻으로 고쳐 씀」) · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가(섞였으면 줄 범위).

표에 드는 행(Step 1 에서 둔다고 정한 것은 뺀다):

| 테스트 | 지키던 것 | 지금 지키는 것(초안) |
|---|---|---|
| `test_state_path.sh:129–130` | 옛 하위 명령이 옛 의도 폴더의 옛 꼴 경로를 새 이름과 같은 rc 로 낸다 | 같은 자리를 「rc 2 · 경로 없음」 으로 고쳐 씀 |
| `test_state_path.sh:133` · `:134` | 옛 하위 명령이 이름이 바뀌었다는 알림 한 줄 · 「다음 minor 판에서 지운다」 를 낸다 | 없음 — 받아들임(알림이 없다) |
| `test_state_path.sh:135` | 새 이름 호출에는 그 알림이 없다 | 없음 — 받아들임(Step 1) |
| `test_state_path.sh:136–138` | 옛 하위 명령의 인자 오류 rc 가 새 이름과 같다 | 같은 파일의 새 「rc 2」 확인 |
| `test_repo_defaults_git.sh:226–229` | `get interview_dir` 가 옛 의도 폴더를 내고 알린다 · 언제 지우는지 말한다 | 같은 자리를 「rc 2 · 값 없음」 으로 고쳐 씀 |
| `test_repo_defaults_git.sh:230–232` | `check-path interview_dir` 가 옛 의도 폴더 아래를 받고 알린다 | 같은 자리를 「rc 2」 로 고쳐 씀 |
| `test_repo_defaults_git.sh:233–235` | 옛 키 인자의 거절 rc 가 새 키 인자와 같다 | 같은 파일의 새 「rc 2」 확인 |
| `test_repo_defaults_git.sh:236–237` | 새 키 인자 호출에는 그 알림이 없다 | 없음 — 받아들임(Step 1) |
| `test_repo_defaults_git.sh:238–240` | 옛 키가 없으면 `get interview_dir` 가 옛 기본 폴더를 낸다 | 없음 — 받아들임 |
| `test_repo_defaults_git.sh:241–242` | 레포 밖에서도 `get interview_dir` 가 옛 기본 폴더를 낸다 | 같은 자리를 「rc 2 · 값 없음」 으로 고쳐 씀 |
| `test_repo_defaults_git.sh:258–266` | 두 키가 있으면 옛 키 인자가 옛 키의 폴더를 내고 그 폴더로 잰다 · 새 폴더는 거절하되 옛 꼴 사유를 붙이지 않는다 | 없음 — 받아들임 |
| `test_repo_defaults.py` `test_check_path_old_key_argument_is_taken_for_one_minor`(404–413) | `check-path` 옛 키 인자가 옛 의도 폴더 아래를 받고 새 폴더는 거절하며 알림을 한 번 낸다 | `test_repo_defaults_git.sh` 의 새 「check-path interview_dir → rc 2」 |

보안 칸: 판정은 `docs/testing.md` 「보안 갈래」 목록으로 그때 한다. 계획의 읽음 — `check-path` 의 옛 키 인자 행(`test_repo_defaults_git.sh:230–235` · `:261–266`, `test_repo_defaults.py:404–413`)은 경로를 재는 확인이라 「경로와 링크의 울타리」 에 들 수 있다 → 섞였다고 적고 줄 범위를 단다. 남는 길(새 키 인자 `check-path`)의 울타리는 같은 파일 `:248–257`(두 키 · 옛 폴더 행)과 `test_repo_defaults.py` `CheckPathIntentFolders` 의 나머지 케이스(링크 · 대소문자 · 다른 부모)가 계속 문다는 것을 그 칸에 함께 적는다. 겹침 칸은 상대 테스트를 실제로 열어 본 것만 「예」.

- [ ] **Step 3: 표를 `.claude/e1-removal-table.md` 에 쓰고, 지휘자에게 표 전문과 「승인 전이라 지우는 커밋을 만들지 않았다」 를 돌려보낸 뒤 멈춘다.**

---

### Task 3: `state_path.py` 의 옛 하위 명령 갈래 지우기 (AC1 · AC3 · AC5)

**과제 2 의 표가 승인된 뒤에만 시작한다.**

**Files:**
- Modify: `plugins/spec-distill/scripts/state_path.py:44-47, 341-362, 436-440, 492-493`
- Test: `plugins/spec-distill/tests/test_state_path.sh:127-139`
- Modify: `docs/removed-tests.md`(`## 항목` 끝)

**Interfaces:**
- Consumes: 승인된 표.
- Produces: `interview_state_path(topic: str, date: str | None = None, cwd: str | None = None, hhmm: str | None = None) -> tuple[Path | None, list[str]]` — `old` 매개변수가 없다. `interview_state.py:180` 은 이미 이 꼴로 부른다. `legacy_names.rename_notice` · `OLD_STATE_COMMAND` 를 이 파일이 더는 쓰지 않는다(과제 4 가 정의를 지운다).

- [ ] **Step 1: `test_state_path.sh:127–138` 을 고쳐 실패하는 확인을 쓴다**

줄 127 주석은 「하위 명령 이름 — 옛 이름 interview-state 는 받지 않는다(모르는 하위 명령, rc 2)」 로. 줄 128–138 을 아래로 바꾸고 줄 139(usage 줄)는 둔다. 표에서 둔다고 정한 확인이 있으면 그 줄도 둔다.

```bash
new_out=$(python3 "$HELPER" context-state --topic alias --date 2026-10-15 --cwd "$IV" 2>/dev/null); new_rc=$?
old_out=$(python3 "$HELPER" interview-state --topic alias --date 2026-10-15 --cwd "$IV" 2>"$WORK/old.err"); old_rc=$?
assert_eq "$old_rc|$old_out" "2|" "AC1: 옛 하위 명령 interview-state 는 rc 2 로 끝나고 경로를 내지 않는다"
assert_contains "$(cat "$WORK/old.err")" "unknown subcommand: interview-state" "옛 하위 명령은 모르는 하위 명령으로 거절된다(사유가 보인다)"
assert_eq "$new_out" "$IV/docs/superpowers/intent/2026-10-15-alias-context.state.md" "양의 짝: 새 이름은 새 폴더 · 새 꼴 경로다"
assert_eq "$new_rc" "0" "전제: 새 이름 호출이 rc 0 으로 경로를 낸다"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_state_path.sh`
Expected: `AC1: 옛 하위 명령 interview-state 는 rc 2 …` 와 「모르는 하위 명령으로 거절된다」 가 FAIL(지금은 rc 0 과 옛 꼴 경로를 낸다). 나머지는 PASS.

- [ ] **Step 3: `state_path.py` 에서 갈래를 지운다**

- import(44–47): `OLD_STATE_COMMAND` · `OLD_TAIL` · `rename_notice` 를 뺀다. 남는 것: `CONTEXT_AUDIT, CONTEXT_BRIEF, CONTEXT_STATE, CONTEXT_TAIL, DEFAULT_DIR, OLD_DEFAULT_DIR, kind_matches`.
- `interview_state_path`: 위 Interfaces 의 시그니처로. 독스트링의 「old 면 …」 줄(348)을 지운다. 줄 361–362 는 `new_d, _old_d, why = intent_dirs(root, is_git)` 와 `d, tail = new_d, CONTEXT_TAIL` 꼴(또는 같은 뜻의 직접 대입).
- `main`: 줄 436–440(`old_name` 과 그 아래 알림 · 바꿔치기)을 지운다. 줄 492–493 의 `old=old_name` 을 뺀다.
- 「모르는 하위 명령」 길(맨 끝 `unknown subcommand` · rc 2)은 그대로 쓴다 — 새 거절 갈래를 만들지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_state_path.sh` · `python3 plugins/spec-distill/tests/test_interview_state.py` · `bash plugins/spec-distill/tests/test_interview_state_flow.sh` · `python3 plugins/spec-distill/tests/test_legacy_forms.py` · `bash plugins/spec-distill/tests/test_stage_words.sh`
Expected: 모두 실패 0.

- [ ] **Step 5: `docs/removed-tests.md` 에 이 파일의 사라진 확인마다 한 줄을 붙인다**

꼴은 그 파일 머리 그대로: `- <지운 날> · plugins/spec-distill/tests/test_state_path.sh <케이스 · 줄> · 지키던 것: <표의 칸> · 판정: <표의 칸> · 지금 지키는 것: <표의 칸> · PR #<번호>`. `PR #<번호>` 는 PR 을 연 뒤 채운다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/state_path.py plugins/spec-distill/tests/test_state_path.sh docs/removed-tests.md
git commit -m "fix(spec-distill): state_path.py 의 옛 하위 명령 interview-state 를 받는 갈래를 지운다

승인된 지우기 표의 test_state_path.sh 행대로 확인을 고치고 지운다.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 4: `repo_defaults.py` 의 옛 키 인자 갈래와 `legacy_names.py` 의 알림 지우기 (AC2 · AC3 · AC4 · AC5)

**과제 2 의 표가 승인된 뒤에만 시작한다.**

**Files:**
- Modify: `plugins/spec-distill/scripts/repo_defaults.py:644-742`
- Modify: `plugins/spec-distill/scripts/legacy_names.py:31, 91-93`
- Test: `plugins/spec-distill/tests/test_repo_defaults_git.sh:214-266`
- Test: `plugins/spec-distill/tests/test_repo_defaults.py:404-421`
- Modify: `docs/removed-tests.md`

**Interfaces:**
- Consumes: 승인된 표 · 과제 3 이 `state_path.py` 에서 `rename_notice` · `OLD_STATE_COMMAND` 쓰임을 없앤 상태.
- Produces: `repo_defaults.main(argv=None) -> int` — 인자를 바꿔치지 않고 그대로 `ap.parse_args` 에 넘긴다. `legacy_names` 에 `rename_notice` · `OLD_STATE_COMMAND` 가 없다.

- [ ] **Step 1: `test_repo_defaults_git.sh` 를 고쳐 실패하는 확인을 쓴다**

- 줄 214 머리 주석: 「옛 키 interview_dir — 설정 파일에서는 레포 층에서 읽고 알리며 그 폴더는 옛 의도 폴더로도 받는다. 명령줄의 옛 키 인자는 받지 않는다(rc 2)」.
- 줄 217–225(설정 파일 옛 키 읽기)는 둔다(AC3).
- 줄 226–242 를 아래로 바꾼다(표에서 둔다고 정한 확인은 둔다). 줄 243–244(레포 밖 새 키 인자 → 새 기본 폴더)는 둔다.

```bash
run "$OK" get interview_dir
assert_eq "$RC:$OUT" "2:" "AC2: get 의 옛 키 인자 interview_dir 는 받지 않는다(rc 2 · 값 없음) — 설정 파일에 옛 키가 있어도"
run "$OK" check-path interview_dir notes/iv/x-context.md
assert_eq "$RC" "2" "AC2: check-path 의 옛 키 인자 interview_dir 도 받지 않는다(rc 2)"
run "$OK" check-path --root "$OK" interview_dir notes/iv/x-context.md
assert_eq "$RC" "2" "키 앞에 --root 가 와도 check-path 의 옛 키 인자는 rc 2 다"
mkdir -p "$T/nogit-alias"
run "$T/nogit-alias" get interview_dir
assert_eq "$RC:$OUT" "2:" "git 레포 밖에서도 get 의 옛 키 인자는 rc 2 · 값 없음이다"
```

- 줄 258–266(두 키가 있을 때 옛 키 인자) 은 표대로 지운다. 줄 248–257(두 키 · 새 키 인자)은 둔다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_repo_defaults_git.sh`
Expected: 새 「rc 2」 확인 넷이 FAIL(지금은 rc 0). 아직 지우지 않은 옛 확인이 남았다면 그것은 PASS — Step 1 에서 지웠으면 해당 없음.

- [ ] **Step 3: `repo_defaults.py` 에서 갈래를 지운다**

- `_old_key_argument`(644–662)를 지운다.
- `main`: 줄 682 를 `args = ap.parse_args(sys.argv[1:] if argv is None else list(argv))` 로(683 과 합친다).
- 레포 밖 `get`(690–704): `if old_key:` 갈래를 지우고 새 키 쪽(`값의 출처: …(args.key)` · `result["values"][args.key]`)만 남긴다.
- 값 내기(718–724): `if old_key:` 갈래를 지우고 `else` 의 두 줄을 그대로 남긴다.
- `check-path` 판정(726–727): `why = judge_path(args.key, value, args.path, base)` · `if why and args.key == legacy_names.SETTING_KEY:`.
- `merge_layers`(319–329) · `intent_dirs` · `_old_folder_verdict` 는 손대지 않는다.

- [ ] **Step 4: `legacy_names.py` 에서 `OLD_STATE_COMMAND`(31)와 `rename_notice`(91–93)를 지운다. 나머지 상수 · 함수는 그대로다.**

- [ ] **Step 5: `test_repo_defaults.py` 를 고친다**

- `test_check_path_old_key_argument_is_taken_for_one_minor`(404–413)를 지운다 — 같은 자리의 거절은 Step 1 의 셸 확인이 문다(설계 「테스트할 자리」).
- `test_get_choices` 주석(416)을 「모르는 키는 argparse 오류(rc 2)다 — 옛 키 이름 interview_dir 도 같다」 꼴로 고친다.
- 설정 파일의 옛 키를 읽는 시험(285–327 · 384–393 · 436–438)은 둔다.

- [ ] **Step 6: 통과와 AC4 를 본다**

Run: `bash plugins/spec-distill/tests/test_repo_defaults_git.sh` · `python3 plugins/spec-distill/tests/test_repo_defaults.py` · `python3 plugins/spec-distill/tests/test_legacy_names.py` · `bash plugins/spec-distill/tests/test_state_path.sh` · `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh` · `python3 plugins/spec-distill/tests/test_roadmap_draft_entry.py` · `bash plugins/spec-distill/tests/test_stage_words.sh`
Expected: 모두 실패 0.

Run: `git grep -n -E "rename_notice|OLD_STATE_COMMAND|_old_key_argument|다음 minor 판에서 지운다" -- plugins/spec-distill/scripts`
Expected: 출력 없음(AC4). 양성 대조로 같은 패턴을 커밋 전 트리(`git grep -n -E "<같은 패턴>" HEAD -- plugins/spec-distill/scripts` — 과제 3 커밋에는 아직 이름들이 있다)에 돌려 잡히는 것을 한 번 본다.

- [ ] **Step 7: `docs/removed-tests.md` 에 이 두 시험 파일의 사라진 확인마다 한 줄을 붙인다(과제 3 Step 5 와 같은 꼴).**

- [ ] **Step 8: 커밋**

```bash
git add plugins/spec-distill/scripts/repo_defaults.py plugins/spec-distill/scripts/legacy_names.py plugins/spec-distill/tests/test_repo_defaults_git.sh plugins/spec-distill/tests/test_repo_defaults.py docs/removed-tests.md
git commit -m "fix(spec-distill): repo_defaults.py 의 옛 키 인자 interview_dir 를 받는 갈래와 옛 이름 알림을 지운다

승인된 지우기 표의 test_repo_defaults_git.sh · test_repo_defaults.py 행대로 확인을 고치고 지운다.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 5: spec-distill 판 올림과 변경 기록 (AC6)

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(`version`)
- Modify: `plugins/spec-distill/CHANGELOG.md`(맨 위 새 판)

**Interfaces:**
- Consumes: 과제 3 · 4 의 지운 이름.
- Produces: 새 판 번호 — PR 본문과 지휘자 보고에 싣는다.

- [ ] **Step 1: 기본 브랜치를 합친다**

`git fetch origin` 뒤 `git merge --no-edit origin/<기본 브랜치>`(기본 브랜치 이름은 `python3 plugins/spec-distill/scripts/repo_defaults.py default-branch`). 합침 커밋 메시지는 `merge: origin/<기본 브랜치>(<짧은 해시>) 합침 — spec-distill 판을 다시 잡기 전에` 꼴. 판 올림 파일 셋(`plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md`)이 충돌하면 기본 브랜치 쪽을 받고 이 브랜치의 줄을 그 위에 다시 얹는다. 그 밖의 파일이 충돌하면 `git merge --abort` 하고 멈춰 보고한다.

- [ ] **Step 2: 판 번호를 정한다**

Run: `git show origin/<기본 브랜치>:plugins/spec-distill/.claude-plugin/plugin.json`
새 판 = 그 `version` 의 minor 를 하나 올리고 patch 를 0 으로(계획을 쓸 때는 10.4.0 → 10.5.0). `plugin.json` 의 `version` 을 그 값으로.

- [ ] **Step 3: `CHANGELOG.md` 맨 위에 새 판을 쓴다**

```markdown
## [<새 판>] — <오늘 날짜 YYYY-MM-DD>

호출 이름(slash 명령 · skill 이름)은 그대로다.

### Removed
- `state_path.py interview-state` 하위 명령 — 9.3.4 가 한 판 동안 다시 받던 옛 이름이다. 이제 모르는 하위 명령으로 rc 2 다. 대신 `context-state` 를 쓴다.
- `repo_defaults.py get interview_dir` · `check-path interview_dir` 의 인자 — 같은 까닭으로 지웠다. 이제 잘못된 인자로 rc 2 다. 대신 `intent_dir` 를 쓴다.
- 두 옛 이름이 내던 알림 한 줄(「… 옛 이름이다 — 새 이름은 … 다」)과 옛 키 인자의 출처 줄.
- 설정 파일(`.devbrew.md`)의 옛 키 `interview_dir` 는 그대로 읽는다. 옛 종류 글자 · 옛 꼴 파일 이름을 읽는 길도 그대로다.
```

- [ ] **Step 4: 확인**

Run: `python3 -c "import json;print(json.load(open('plugins/spec-distill/.claude-plugin/plugin.json',encoding='utf-8'))['version'])"` · `bash shared/tests/test_changelog_integrity.sh`
Expected: 새 판이 찍히고 변경 기록 락이 실패 0.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): <새 판> — 옛 이름 둘을 지운 것을 변경 기록에 적는다

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 6: Law 1 낱말 (AC7)

설계 4 의 갈래대로 간다. 과제에 **닿았을 때** PR #362 의 상태를 다시 읽는다.

**Files:**
- Modify(갈래 ①③): `CLAUDE.md:24`
- Modify(갈래 ③만): `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:223`

**Interfaces:**
- Consumes: 없음.
- Produces: 지휘자 보고의 한 줄 — 「Law 1 낱말: 이 PR(갈래 ① 또는 ③)」 또는 「Law 1 낱말: #362 가 열려 있어 뒤따르는 한 낱말 PR 로 간다(갈래 ②)」. PR 본문에 같은 줄(AC7).

- [ ] **Step 1: 상태를 읽는다**

Run: `gh pr view 362 --json state,mergeCommit`
Expected: `MERGED` · `OPEN` · `CLOSED` 가운데 하나.

- [ ] **Step 2a: 갈래 ① — `MERGED`**

`git fetch origin` 뒤 `git merge-base --is-ancestor <mergeCommit> HEAD` 가 아니면 과제 5 Step 1 과 같은 꼴로 기본 브랜치를 한 번 더 합친다. `CLAUDE.md:24` 의 「인터뷰 brief 는」 을 「context brief 는」 으로 바꾼다(한 낱말). 시험 파일은 고치지 않는다.
Run: `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh` → 실패 0.

- [ ] **Step 2b: 갈래 ② — `OPEN`**

이 PR 에는 싣지 않는다. 파일을 고치지 않고, 지휘자 보고에 「#362 가 열려 있다 — Law 1 낱말은 #362 머지 뒤 한 낱말 PR 로 간다(설계 4). 로드맵 밖 작업으로 적어 달라 · #362 가 머지 없이 닫히면 그 PR 이 CLAUDE.md 와 시험 한 줄을 함께 고친다」 를 싣는다. 이 과제는 여기서 끝난다.

- [ ] **Step 2c: 갈래 ③ — `CLOSED`(머지 안 됨)**

먼저 시험을 고쳐 실패를 본다: `test_governance_no_capability_caps.sh:223` 의 기대 글자 앞머리 「인터뷰 brief 는」 을 「context brief 는」 으로 바꾸고(뒤 구절은 그대로) 돌려 그 확인이 FAIL 인 것을 본다. 그 뒤 `CLAUDE.md:24` 를 갈래 ① 처럼 고치고 다시 돌려 실패 0 을 본다. 두 파일은 같은 커밋이다.

- [ ] **Step 3: 커밋(갈래 ① · ③)**

```bash
git add CLAUDE.md   # 갈래 ③ 이면 plugins/quality-gates/tests/test_governance_no_capability_caps.sh 도
git commit -m "docs(claude-md): Law 1 문장의 낱말을 철학 문서와 맞춰 context brief 로 쓴다

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

`CLAUDE.md` 는 다른 로드맵이 예약한 파일이다(설계 Constraints) — 알리는 일은 PR 을 열 때 지휘자가 예약 겹침 출력에서 읽어 한다. 구현 담당은 「CLAUDE.md 를 고쳤다」 를 보고에 싣기만 한다.

---

### Task 7: PR 앞 점검 (AC1–AC8 대조)

마지막 전체 리뷰(아래 절)가 끝난 **뒤에** 한다. 코드를 고치지 않는다.

**Files:**
- Create(추적하지 않음): `.claude/e1-final-review-ac.md`
- Modify: `docs/superpowers/specs/2026-11-30-legacy-names-law1-word-design.md`(`## 미룸` 표 — 미룸 · 빠짐이 있을 때만)

**Interfaces:**
- Consumes: 마지막 전체 리뷰의 AC 보고.
- Produces: 지휘자에게 넘기는 것 — `--impl` 의 출력 전문, 새 판 번호, Law 1 갈래, 승인된 표(PR 본문용).

- [ ] **Step 1: 리뷰의 AC 보고(AC 마다 한 줄 `ACn: <구현됨|미룸|빠짐> — <근거>`)를 `.claude/e1-final-review-ac.md` 에 그대로 쓴다.**

- [ ] **Step 2: 미룸 · 빠짐과 리뷰 후속으로 미룬 것이 있으면 설계문서 `## 미룸` 의 「미룬 것 없음」 을 표(항목 · 이유 · 받는 곳)로 바꿔 올리고 커밋한다.** Law 1 낱말이 갈래 ② 면 AC7 은 「미룸 — #362 가 열려 있다 · 받는 곳: #362 머지 뒤 한 낱말 PR(지휘자가 로드맵 밖 작업으로 적음)」 한 행이다.

- [ ] **Step 3: 커버리지 점검을 돌린다**

Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-30-legacy-names-law1-word-design.md .claude/e1-final-review-ac.md`
Expected: rc 0, 또는 rc 1 이면 경고 줄. 출력 전문을 지휘자에게 넘겨 사용자에게 보이게 한다.

- [ ] **Step 4: 지휘자에게 넘길 할 일 한 줄을 보고에 싣는다(설계 Deferred to plan 첫째 참고) — 「이 PR 이 고친 `plugins/spec-distill/tests/test_repo_defaults.py` · `docs/removed-tests.md` 는 로드맵의 E1 경로 예약에 없어 예약 겹침 출력에 잡히지 않는다. PR 을 열 때 이 둘을 예약한 다른 로드맵 에픽을 따로 찾아 알린다」.**

- [ ] **Step 5: AC8 — 전체 스위트 대조는 지휘자가 머지 전에 레포 설정의 테스트 명령으로 한 번 돈다. 구현 담당은 돌리지 않고, 보고에 「전체 스위트는 돌리지 않았다 — 좁은 시험 목록: …」 을 싣는다.**

---

## 마지막 전체 리뷰에 싣는 것

고른 실행 방식의 마지막 전체 리뷰(subagent-driven 의 최종 리뷰 · executing-plans 의 마지막 리뷰어) 요청 글에 아래를 싣는다. 리뷰어 모델은 superpowers 「Model Selection」 으로 고르고 이유 한 줄을 붙인다.

1. 설계문서 `## Acceptance Criteria` 의 AC1–AC8 원문 그대로. 리뷰는 AC 마다 한 줄 `ACn: <구현됨|미룸|빠짐> — <근거(파일:줄 · 시험 이름 · 커밋)>` 로 보고한다.
2. 「설계문서 `## 있는 것 검토` 가 고른 것 — `state_path.py` 의 「모르는 하위 명령」 길, argparse `choices` 거절, 9.3.0 의 `### Removed` 방식 — 을 실제로 썼는가, 같은 것을 다시 만들지 않았는가(옛 이름을 알아보는 새 갈래 · 새 거절 메시지가 없는가)」.
3. 끝에서 끝 흐름: `interview_state.py` 가 `interview_state_path` 를 부르는 꼴이 바뀐 시그니처와 맞는가 · `legacy_names` 를 import 하는 모든 스크립트에 지운 이름을 쓰는 곳이 남지 않았는가(`git grep` 근거).
4. 시험 지우기가 승인된 표(`.claude/e1-removal-table.md`)와 줄 단위로 같은가 · `docs/removed-tests.md` 의 줄이 표의 행과 짝인가 — 이 둘은 계획이 정한 시험 코드라 따로 본다.
