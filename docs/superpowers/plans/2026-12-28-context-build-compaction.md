# 컨텍스트 쌓기가 압축되거나 끊겨도 끝까지 가게 하기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 컨텍스트 쌓기(`context-build`)가 라운드나 마무리 도중에 압축되거나 끊겨도, 같은 질문과 순서로 이어 다음 단계까지 가게 한다.

**Architecture:** 긴 셸 펜스를 스크립트로 옮기고 되풀이를 뺀 뒤, 본문은 라운드 하나를 도는 글로 두고 조사 한 파일과 마무리 세 파일로 나눈다. 끝난 일인지는 상태 파일 머리의 `finished` 칸을 읽는 함수 하나로 가른다. 끊긴 마무리는 디스크에 남은 결과 문서와 리뷰 기록을 보고 잇는다.

**Tech Stack:** bash(macOS 의 3.2 에서도 돈다) · Python 3 표준 라이브러리 · 셸 테스트(`shared/tests/assert.sh`)와 `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-25-front-stage-compaction-design.md` — 아래 「설계 N」 은 그 문서의 절이다. 실행하는 쪽은 둘 다 읽는다. 이 계획은 첫째 PR 이다: AC1–AC10 과, AC18–AC23 가운데 이 PR 의 것. `intent-sync` 와 `roadmap-draft`(AC11–AC17)는 계획하지 않는다.

리더 모델: claude-opus-5-6

**기준 커밋:** `7dbf2007aa3129c36cfbac311f95afb37d66b999`(#593 의 브랜치). 줄 번호와 글자 수는 모두 이 커밋의 것이다. 구현은 #593 이 기본 브랜치에 머지된 뒤에 시작한다. 앞 과제가 줄을 옮기므로 줄 번호가 아니라 적힌 글자로 찾는다.

**이름으로 적은 자리를 얻는 곳**

- `SD`: 설치된 spec-distill 플러그인 폴더. 리더가 보낸 글에 있다. 이 문서의 `"$SD"` 는 채울 자리표가 아니라 그대로 두는 글자다. skill 펜스 안의 `$SD` 는 그 펜스가 스스로 정하는 다른 변수다.
- 보낸 글의 스위트 잠금 경로: 리더가 보낸 글에 있다.
- `<보고 폴더>`: 리더가 보낸 글에 있다. 없으면 `python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap <로드맵> --kind report --name <에픽>` 이 종료 코드 0 으로 끝났을 때의 첫 줄이다.

## Global Constraints

경로는 따로 적지 않으면 `plugins/spec-distill/` 아래다. `SKILL` 은 `skills/context-build/SKILL.md`, `refs/` 는 `skills/context-build/references/` 다.

- 묻는 질문, 순서, 판정 기준, 만드는 파일의 뜻은 고치기 전과 같다. 달라지는 것은 설계 2 의 바로잡는 문장 둘, 설계 4 · 5, 이 계획의 「설계에 없던 결정」 뿐이다.
- 고치지 않는 것: `skills/reviewing-brief/SKILL.md`(가리키는 두 줄만 예외) · `skills/spec-review/` · `skills/epic-conductor/` · `skills/intent-sync/` · `skills/roadmap-draft/` · `docreview_*.py` · quality-gates. 외부 skill 은 나누거나 옮겨 적지 않는다.
- 20,000자는 권장이다. 크기를 막는 테스트를 새로 두지 않는다. 지킬 것은 AC2 가 말한 것이 본문의 앞 20,000자(플러그인 경로를 채운 글) 안에 드는 것이다. 자연스러운 더 작은 일이 없으면 넘어도 자르지 않고 까닭을 적는다.
- 규칙은 하나도 빼지 않는다. 두 글의 뜻이나 범위가 다르면 합치지 않고 멈춰 묻는다. 낱말을 바꾸려고 글을 고치지 않는다. 스크립트 출력을 인용한 줄은 스크립트와 글자를 맞춘다.
- 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다. `allowed-tools` 를 넓히지 않는다. 마무리의 몇 번째 걸음인지를 파일에 적지 않는다.
- 옮긴 스크립트마다 세 가지를 본다: (1) 남아 있는 파일이 이번 실행의 것인지 가리는가. 앞 실행의 파일이 남은 경우, 지우지 못한 경우, 폴더를 읽지 못한 경우를 테스트에 넣는다. (2) 다른 세션의 것을 확인하기 전에 지우거나 쓰지 않는가. (3) 한 자리에 값이 둘 들어왔을 때 하나를 말없이 버리지 않는가. 옛 코드에 이미 있는 결함을 찾으면 고치기 전에 묻는다.
- 테스트 앞에서 `docs/testing.md`, 플러그인 파일 앞에서 `docs/plugin-authoring.md` 를 읽는다. 지우는 단언은 까닭과 함께 `docs/removed-tests.md` 끝에 적는다. 이 계획에 없는 단언을 지워야 하면 멈추고 묻는다.
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩, `PYTHONDONTWRITEBYTECODE=1` 로 돌린다. `TMPDIR` 은 구현 세션의 scratchpad 로 둔다. 레포 안의 폴더를 `TMPDIR` 로 쓰지 않는다. 새 셸 테스트는 임시 폴더를 만든 뒤 `cd` 하고 `pwd -P` 로 받은 경로를 쓴다. `TMPDIR` 이 `/` 로 끝나거나 `/var` 처럼 링크를 지나도 통과해야 한다.
- 고장을 심는 확인은 레포 밖 사본에서 한다. 새 셸 파일은 실행 비트(100755)로 커밋한다.
- 전체 스위트는 이 계획의 과제에서 돌리지 않는다(머지 전 대조는 리더 몫). 꼭 돌려야 하면 이 꼴로만 돌리고, 하위 agent 에게 보내는 글에도 실제 경로를 채워 싣는다: `python3 "$SD"/scripts/suite_lock.py run --lock <보낸 글의 스위트 잠금 경로> --owner <담당자> --wait <초> -- bash -c '<스위트 명령>'`
- 하위 agent 를 띄울 때마다 `python3 "$SD"/scripts/model_tier.py tier <top|strong|standard|light> --leader claude-opus-5-6` 의 값을 Agent 의 `model` · `effort` 에 싣는다. superpowers 의 cheapest · fast 는 표준(`standard`), standard · mid-tier 는 센(`strong`), most capable 은 최상(`top`), 한 칸 위는 표준 → 센 → 최상이다. 못 읽으면 두 칸을 빼고 사유를 보인다. 등급을 옮겼을 때만 한 줄로 알린다. 가벼운 등급은 사람이 명시한 일에만 쓴다. 모듈이 낸 리더 모델 알림 줄은 사용자에게 보인다. 모듈이 낮춘 것을 올리지 않고, 더 높은 모델이 필요하면 묻는다.
- 금지: 공유 임시 폴더 glob 삭제 · git stash · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기 · `pkill`. 커밋은 pathspec. 복합 셸 명령은 스크립트 파일로 돌린다.
- 커밋하는 글에 컴퓨터의 전체 경로나 사용자 이름이 섞인 폴더 이름을 적지 않는다.
- 커밋 메시지는 한국어 Conventional Commits 이고 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄만 붙인다. `plugin.json` 의 판은 고치지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 루트 변수 펜스의 하한 둘(`shared/tests/test_plugin_root_no_cwd_fallback.sh` 의 `N_GUARD_FENCE_MIN` 과 「축 2 대상 reference 펜스」)은 이 계획이 없앤다고 적은 펜스 수만큼만 내리고, 늘면 올린다. 줄어든 수와 없앤 수가 같은지 커밋 메시지에 적는다. 수는 그때의 기본 브랜치에서 다시 잰다.

## 설계에 없던 결정

2 와 3 은 사용자가 승인해(2026-12-28 「둘 다 계획대로 (Recommended)」) 설계 4 와 결정 기록 B10 · B11 에 적었다. 나머지는 리더가 받아들였다.

1. 옮긴 펜스는 시작 · 끝 표식(`context-commit`, `advice-ba`, `codex-close`)을 남기고 속만 스크립트 부름으로 바꾼다. 표식으로 펜스를 뽑아 돌리는 테스트가 같은 입력을 새 스크립트까지 보낸다.
2. 「결과 문서가 마지막 리뷰 뒤로 그대로인지」 는 확정 표시와 참고 줄을 되돌린 글의 절 해시가 마지막 라운드 기록과 같은지로 본다. 기록은 라운드를 시작할 때의 모습이라 그 라운드에서 사용자가 받아들인 고침은 가를 수 없다. 그때는 리뷰를 다시 부른다.
3. `finished` 를 적지 못하면(같은 칸이 두 줄, 쓰기 실패) 커밋하지 않고 까닭과 손으로 커밋할 목록을 낸다. 적지 못한 채 커밋하면 끝난 일이 진행 중으로 남는다.
4. 머리에 `finished:` 가 두 줄이고 값이 다르면 칸이 없는 것과 같이 본다.
5. 루트 변수 펜스의 하한 규칙(위 마지막 줄)을 이 PR 에도 쓴다. 사용자가 E5 에서 정한 규칙이다.
6. `test_stage_read_budget.sh` 는 새 파일 넷까지 더해 세고 기준 1,587줄은 그대로 둔다.

## Review Focus

1. 상태 파일 머리에 `finished: no` 와 `finished: yes` 가 함께 있을 때 — 하나를 말없이 고르지 않는다. 읽는 쪽은 칸이 없는 것과 같이 보고, 쓰는 쪽은 파일을 고치지 않고 알린다(과제 8).
2. 레포 경로에 빈칸 · 작은따옴표 · `$` 가 있을 때 — 옮긴 스크립트가 경로를 가르거나 실행하지 않고, 옮기기 전 펜스와 같은 줄을 낸다(과제 2 · 3 · 4).
3. 결과 문서에 참고 줄처럼 생겼지만 리뷰 기록에 없는 id 의 줄이 있을 때 — 허용된 고침으로 보지 않고 「바뀜」 으로 본다(과제 9).
4. 조사 준비 스크립트가 모르는 조사 이름이나 빈 이름을 받았을 때 — 띄워도 된다고 하지 않고 종료 코드 2 로 멈춘다(과제 5).
5. `finished: yes` 를 쓰다가 실패했을 때(읽기 전용 폴더) — 상태 파일이 비거나 반만 남지 않고 원래 글자 그대로다(과제 8).

## 새로 만드는 것

| 파일 | 하는 일 | 과제 |
|---|---|---|
| `scripts/context_commit.sh` | 끝내기 커밋 하나 | 2 |
| `scripts/brief_advice.sh` | 리뷰의 참고 목록을 낸다 | 3 |
| `scripts/raw_source_check.sh` | 원자료 판결을 낸다 | 4 |
| `scripts/review_paths.sh` | 리뷰에 넘길 두 경로를 낸다 | 4 |
| `scripts/codex_close.sh` | brief 리뷰의 codex 창을 닫는다 | 4 |
| `scripts/research_prep.sh` | 조사 하나를 띄우기 전 확인과 실을 글을 낸다 | 5 |
| `refs/research.md` · `refs/finishing-review.md` · `refs/finishing-close.md` | 설계 1 의 표 | 7 |
| `scripts/brief_resume.py` | 끊긴 마무리의 리뷰를 다시 부를지 정한다 | 9 |
| `scripts/brief_gate_lines.sh` | 끝 질문에 실을 상태 줄을 리뷰 기록에서 다시 만든다 | 9 |

## 과제의 차례

| 과제 | 주로 고치는 파일 | 앞에 있어야 하는 것 |
|---|---|---|
| 1 다시 확인과 기준 뜨기 | 없음 | #593 의 머지 |
| 2 끝내기 커밋 스크립트 | `context_commit.sh` · `refs/finishing.md` | 1 |
| 3 참고 목록 스크립트 | `brief_advice.sh` · `refs/finishing.md` | 1 |
| 4 작은 펜스 셋 | 스크립트 셋 · `refs/finishing.md` | 1 |
| 5 조사 준비 스크립트 | `research_prep.sh` · `SKILL` · `refs/steelman.md` | 1 |
| 6 줄이기와 어긋난 글 | `SKILL` · `refs/` | 2~5 |
| 7 파일 나누기 | `SKILL` · `refs/` · 가리키는 글 · 테스트 | 6 |
| 8 `finished` 칸 | `state_path.py` · `interview_state.py` · `control_plane.py` · `session_progress.py` · `context_commit.sh` | 2 · 7 |
| 9 끊긴 마무리 잇기 | `brief_resume.py` · `brief_gate_lines.sh` · `interview_state.py` · `refs/` | 3 · 8 |
| 10 압축 알림 | `state_path.py` · `session_progress.py` · `docs/plugin-authoring.md` | 8 |
| 11 기록과 세기 | `README.md` · `CHANGELOG.md` | 2~10 |
| 12 실제 압축과 설치본 확인 | 없음(기록만) | 11 |
| 13 마지막 전체 리뷰와 PR | 설계의 미룸 표 | 12 |

---

### Task 1: 가벼운 다시 확인과 기준 뜨기 (AC1)

**Files:** 레포에서 고치는 것 없음(합침 커밋만). 기록은 `<보고 폴더>` 에 둔다.

**Interfaces:**
- Produces: `<보고 폴더>/base-tree/`(고치기 전 레포 전체 사본. 과제 2~5 의 견주기와 과제 12 의 「고치기 전 판」), `<보고 폴더>/sizes.md`, `<보고 폴더>/lines-base.txt`(세 목록의 바탕이 되는 옮기기 전 줄).

- [ ] **Step 1:** 작업 폴더가 깨끗한지 보고 `git fetch origin` 한다. #593 이 `origin/main` 에 머지됐는지 `git merge-base --is-ancestor 7dbf2007aa3129c36cfbac311f95afb37d66b999 origin/main` 으로 본다. 아니면 멈추고 보고한다. 맞으면 `git merge origin/main`.
- [ ] **Step 2:** 이 계획이 고치는 파일마다 기준 커밋과의 차이를 본다: `git diff --stat 7dbf2007aa3129c36cfbac311f95afb37d66b999 HEAD -- plugins/spec-distill docs/plugin-authoring.md shared/tests`. 과제에 닿는 차이면 그 과제를 고치고, 뜻이 달라졌으면 멈추고 보고한다. 계획을 쓸 때 #593 의 끝(`482959a89`)과 겹치는 파일은 `CHANGELOG.md` 하나였다.
- [ ] **Step 3:** 같은 파일을 고치는 열린 브랜치를 찾는다. 계획을 쓸 때는 #584 가 `README.md`, #592 가 `shared/tests/test_codex_rounds.py` 를 고쳤다. E4 · E6 · E5 둘째 PR 이 같은 플러그인을 구현 중이면 멈추고 보고한다.
- [ ] **Step 4:** 설계가 근거로 든 자리를 본다. 하나라도 뜻이 다르면 **멈추고 보고한다.**

  | 설계 | 지금 그래야 하는 것 |
  |---|---|
  | 2 | `refs/finishing.md` 에 표식 `advice-ba` · `context-commit` · `codex-close` 가 하나씩, `SKILL` 에 `claims-contract` · `open-research-web` · `fresh-evidence` 가 하나씩 있다 |
  | 3 | 어긋난 네 곳 가운데 둘은 이미 고쳐졌다: 종료 조건 셋(`refs/finishing.md:5`), 레포 조사 차원 목록의 `open-researcher`(`SKILL:303`). 남은 둘: 확정이 B-0 에서 일어난다는 글 셋(`SKILL:394-395`, `refs/finishing.md:52-53`, `refs/seed-input.md:9`), 「Step A ④」(`refs/saturation.md:150` 에 두 번) |
  | 4 | 결과 문서가 있는지로 끝을 보는 자리는 `interview_state.py:214` · `:242`, `state_path.py:404` · `:414`, `session_progress.py:64`, `control_plane.py:793` 뿐이다. `rg -n '\.state\.md' plugins/*/scripts` 로 다시 찾는다 |
  | 4 | 커밋된 상태 파일(`docs/superpowers/` 아래 29개)에 `finished:` 가 없고 모두 짝 결과 문서가 있다 |
  | 4 | 리뷰 엔진이 라운드를 시작할 때 `st["snapshots"][str(n)]["sections"]` 에 절마다 `anchor` · `hash` 를 남긴다. 머리(frontmatter)는 해시에 들지 않는다 |
  | 5 | `session_progress.find_unfinished` 가 `worktree_root(cwd)` 와 `state_root(cwd)` 로 git 을 두 번 부른다 |
  | 12 | 로드맵 E3 칸의 `브랜치:` 에 두 브랜치가 있고 E4 칸 「한다」 에 미룸 넷이 있다. 있으면 이 PR 은 로드맵을 고치지 않는다 |

- [ ] **Step 5:** 기준을 떠 둔다. `git archive HEAD | tar -x -C <보고 폴더>/base-tree`. 크기는 파일마다 글자 수, 줄 수, 플러그인 경로를 채운 글자 수를 적는다(계획을 쓸 때 `SKILL` 39,724자 662줄, `refs/finishing.md` 55,314자 708줄). 루트 변수 펜스의 두 수도 적는다(계획을 쓸 때 150 과 40). `SKILL` 과 `refs/*.md` 의 빈 줄 아닌 줄을 `파일:줄:글` 로 `lines-base.txt` 에 적는다.

### Task 2: 끝내기 커밋을 스크립트로, 틀린 문장 둘 고치기 (AC18)

**Files:**
- Create: `scripts/context_commit.sh`
- Modify: `refs/finishing.md` 의 `context-commit` 펜스(608–686)와 그 앞 설명
- Test: `tests/test_finish_commit_roadmap.sh` · `test_state_storage_e2e.sh` · `test_workspace_invariance.sh` · `test_interview_state_flow.sh` · `test_first_cell_finishing.sh` · `test_decompose_surface.sh` · `test_end_gates.sh` · `test_stage_words.sh`

**Interfaces:**
- Produces: `context_commit.sh <brief 절대경로>`. 표준 출력과 오류 줄, 종료 코드(거절해도 0)는 옮기기 전 펜스와 같다. 인자가 하나가 아니면 `[spec-distill] 커밋 입력 부재 — …` 줄과 0.
- 펜스는 표식 사이에 루트 확인 줄, `BRIEF="<Step A.5 의 PAYLOAD 절대경로>"`, `bash "$SD/scripts/context_commit.sh" "$BRIEF"` 셋만 남는다.

- [ ] **Step 1: 실패하는 테스트.** `test_finish_commit_roadmap.sh` 에 더한다. 기존 경우들은 펜스를 뽑아 돌리므로 그대로 둔다.

  ```bash
  # 레포 폴더 이름: "a b'c\$HOME"
  assert_eq "$(git -C "$odd" show --name-only --format= HEAD | sort | tr '\n' ' ')" "$three_files " "빈칸 · 작은따옴표 · \$ 가 든 레포에서도 세 파일이 한 커밋에 든다"
  assert_contains "$(bash "$SD/scripts/context_commit.sh")" "커밋 입력 부재" "인자가 없으면 커밋하지 않고 입력 부재를 낸다"
  ```
- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh` — 스크립트가 없어 실패한다.
- [ ] **Step 3:** 펜스 본문을 `context_commit.sh` 로 옮긴다. 판단과 문장은 그대로 두고 `SD` 는 스크립트 자신의 자리에서 얻는다. `pwd -L` 은 하위 셸에서도 `PWD` 를 물려받아 같은 값이다. 주석은 코드만 보고 알 수 없는 까닭만 남긴다.
- [ ] **Step 4:** 위 테스트 여덟을 하나씩 돌려 통과를 본다. 펜스의 글자를 직접 보던 단언(`git commit` 이 이 펜스에만 있다 등)은 같은 뜻을 스크립트 파일에서 보게 옮긴다.
- [ ] **Step 5: 옮기기 전과 견준다.** 레포 밖 스크립트로 `base-tree` 의 펜스와 새 펜스를 같은 시험 레포 사본에서 돌려 표준 출력 · 오류 · 종료 코드 · `git log` · `git status` 를 견준다(커밋 해시는 뺀다). 경우: 커밋됨, 이미 커밋됨, git 아님, 기본 브랜치, detached HEAD, 의도 폴더 밖, 상태 파일이 링크, framing 기록이 함께 듦, 의도 맞추기 기록이 함께 듦, 기록이 없음, 훅이 커밋을 거절함. 결과를 `<보고 폴더>/parity.md` 에 적는다.
- [ ] **Step 6: Commit** — `refactor(spec-distill): 컨텍스트 쌓기의 끝내기 커밋을 스크립트로 옮긴다`. 여기까지는 출력이 옮기기 전과 같다.
- [ ] **Step 7: 틀린 문장 둘을 고친다**(설계 2, B12. 옮기는 커밋과 가른다). 먼저 `test_finish_commit_roadmap.sh` 에 더한다: 의도 폴더가 `notes/intent` 인 레포에서 커밋이 실패하거나 git 저장소가 아닐 때, 나온 줄에 `docs 에 있다` 가 없고 세 파일의 실제 경로가 있다. 실패를 본 뒤 구절만 뺀다.

  | 전 | 후 |
  |---|---|
  | `커밋하지 않았다 — git 저장소가 아니다. 파일은 docs 에 있다: <경로들>` | `커밋하지 않았다 — git 저장소가 아니다: <경로들>` |
  | `커밋이 실패했다(rc <n>) — 파일은 docs 에 있다: <경로들>` | `커밋이 실패했다(rc <n>): <경로들>` |

  글과 다른 스크립트가 읽는 앞부분(「커밋하지 않았다 — git 저장소가 아니다」, 「커밋이 실패했다」)은 그대로다. `rg -F 'docs 에 있다' plugins shared` 로 인용한 글과 테스트를 찾아 함께 고친다(계획을 쓸 때는 펜스의 두 줄뿐이었다). 두 줄을 `<보고 폴더>/corrected.md` 와 `parity.md` 의 「알려진 차이」 에 적는다.
- [ ] **Step 8:** `test_finish_commit_roadmap.sh` 와 `test_end_gates.sh` 를 다시 통과시키고 커밋한다 — `fix(spec-distill): 끝내기 커밋이 파일 자리를 docs 라고 잘못 말하지 않게 한다`

### Task 3: 참고 목록을 스크립트로 (AC18)

**Files:**
- Create: `scripts/brief_advice.sh`
- Modify: `refs/finishing.md` 의 `advice-ba` 펜스(300–342)와 「참고 전부 보기」 펜스
- Test: `tests/test_ledger_wiring.sh` · `test_state_storage_e2e.sh` · `test_docreview_advice_procedure.sh`

**Interfaces:**
- Produces: `brief_advice.sh list <payload 절대경로>`(지금 `advice-ba` 와 같은 출력. 표지 확인 실패는 종료 코드 3), `brief_advice.sh all <payload 절대경로>`(지금 「참고 전부 보기」 와 같은 출력. 읽기만 한다).

- [ ] **Step 1: 실패하는 테스트.** `test_ledger_wiring.sh` 의 `advice-ba` 경우들은 그대로 돌고, 아래를 더한다.

  | 경우 | 단언 |
  |---|---|
  | 다른 세션의 표지가 있는 원장에 `list` | `다른 세션 것이다(rc 3)` 줄, 원장과 audit 의 바이트가 그대로, 그 표지가 남아 있다 |
  | 원장 폴더를 읽지 못함(권한 000) | 「목록 없음」 이나 「건너뜀」 줄, audit 이 그대로 |
  | 앞 실행이 푼 표지가 없는 원장에 다시 `list` | 표지를 새로 잡고 끝에서 푼다. 끝난 뒤 표지 파일이 없다 |
  | `all` | 원장 바이트가 그대로, 첫 줄이 `참고 전부 <n>건` |
  | 하위 명령이 없거나 모름 | 종료 코드 2, 원장을 건드리지 않는다 |

- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_ledger_wiring.sh` 가 새 경우에서 실패하는지 본다.
- [ ] **Step 3:** 두 펜스를 옮긴다. 순서(경로 확인 → 표지 잡기 → 확인 → 목록 → 표시와 계수 → 풀기)와 문장을 바꾸지 않는다. 지금 펜스는 표지 확인에 실패하면 풀지 않고 3 으로 끝난다. 그대로 둔다.
- [ ] **Step 4:** 테스트 셋을 하나씩 돌려 통과를 본다. `base-tree` 의 펜스와 같은 원장 사본으로 견줘 `parity.md` 에 적는다: 목록 있음, 접힘, 원장 없음, 다른 세션, 링크인 audit, 판독 실패.
- [ ] **Step 5: Commit** — `refactor(spec-distill): 결과 문서 리뷰의 참고 목록을 스크립트로 옮긴다`

### Task 4: 원자료 찾기 · 리뷰 경로 · codex 창 닫기를 스크립트로 (AC18)

**Files:**
- Create: `scripts/raw_source_check.sh` · `scripts/review_paths.sh` · `scripts/codex_close.sh`
- Modify: `refs/finishing.md` 의 해당 펜스 셋(73–81, 215–221, `codex-close` 512–527)
- Test: `tests/test_seed_at_path_handoff.sh` · `test_first_cell_finishing.sh` · `test_brief_review_entry.sh` · `shared/tests/test_codex_rounds.py`

**Interfaces:**
- Produces:
  - `raw_source_check.sh <payload> [place]` — `raw-source: …` 판결 줄, 상태 파일이 없으면 종료 코드 2. 지금과 같이 판결 종료 코드 3 · 4 는 알리고 0 으로 끝난다. 둘째 인자가 없으면 판결만 내고(`locate`), `place` 면 원자료를 싣는다. 싣기도 이 스크립트를 지나 전처럼 알림과 0 으로 끝난다(물음 3 에 대한 리더의 답).
  - `review_paths.sh <상태 파일 절대경로>` — `PAYLOAD=<경로>` 와 `AUDIT=<경로>` 두 줄(지금 펜스는 변수만 정하고 아무것도 내지 않으므로 새로 더한 안내 줄이다). 자리표거나 상대경로면 지금 문장과 종료 코드 1.
  - `codex_close.sh [--now] <payload>` — 지금 펜스와 같은 출력. 펜스는 경로를 받는 heredoc 을 그대로 두고 `bash "$SD/scripts/codex_close.sh" "$PAYLOAD"` 로 부른다.

- [ ] **Step 1: 실패하는 테스트.** 새 경우를 각 테스트에 더한다: 셋 모두 레포 이름이 `a b'c$HOME` 인 곳에서 같은 판결을 낸다. `review_paths.sh` 는 `/x/y.state.md` 에 `PAYLOAD=/x/y.md` 와 `AUDIT=/x/y.audit.md` 를 낸다. `codex_close.sh` 는 다른 세션이 연 실행 폴더의 창을 닫지 않는다(지금 `test_codex_rounds.py` 가 보는 세션 확인을 이 부름으로도 본다). 인자가 둘이면 종료 코드 2.
- [ ] **Step 2:** 새 경우가 실패하는지 본다.
- [ ] **Step 3:** 셋을 옮긴다. `test_codex_rounds.py` 의 `close_now` 는 `--run-dir` 앞에 `--now` 를 끼워 넣는다. 부름 줄에 `--now` 를 넣는 꼴로 고치고, 글의 「`close` 에 `--now` 를 붙여」 도 새 부름에 맞춘다. 물려받은 `ROOT` · `STATE_DIR` · `harness_sid` 를 먼저 쓰는 지금 동작은 그대로 둔다.
- [ ] **Step 4:** 테스트 넷을 하나씩 통과시키고 `parity.md` 에 견준 결과를 적는다.
- [ ] **Step 5: Commit** — `refactor(spec-distill): 마무리의 작은 펜스 셋을 스크립트로 옮긴다`

### Task 5: 조사 준비를 스크립트 하나로 (AC8, AC18)

**Files:**
- Create: `scripts/research_prep.sh`
- Modify: `SKILL`(조사 주장 계약 · 조사 열기 · `coverage-mapper` · `blind-spot-prober` · 웹 Landscape · `repo-researcher`), `refs/steelman.md`
- Test: `tests/test_web_kill_switch.sh` · `test_open_research.sh` · `test_fresh_evidence.sh` · `test_research_claims_contract.sh`

**Interfaces:**
- Produces: `research_prep.sh <조사>`. 표준 출력의 첫 줄이 판결 `research-prep: GO` 또는 `research-prep: SKIP` 이다. `GO` 뒤에는 실을 글이 `<claims_contract>` … `</claims_contract>`, `<fresh_evidence>` … `</fresh_evidence>` 블록으로 온다. 종료 코드: `GO` 와 웹이 꺼진 `SKIP` 은 0, 계약이나 요약을 읽지 못하면 1(블록을 내지 않는다), 모르는 이름이나 빈 이름은 2(판결 줄이 없다). 웹은 `DEVBREW_SPEC_DISTILL_DISABLE_WEB` 이 정확히 `1` 일 때만 꺼진 것이다.

  | 조사 | 웹이 꺼지면 | 계약을 읽지 못하면 | 내는 블록 |
  |---|---|---|---|
  | `repo-researcher` | 보지 않는다 | `SKIP`, 본체가 직접 조사 | 계약 |
  | `open-researcher` | `SKIP`, 지금 안내 문장(레포 질문은 `repo-researcher` 로, 웹 질문은 불확실로) | `SKIP`, 본체가 직접 조사(요약을 읽지 못해도 같다) | 계약 · 최신 근거 요약 |
  | `coverage-mapper` | `GO` 와 `web_disabled=true` 줄, 지금 알림 문장 | `SKIP`, 대기 줄 `- coverage-mapper 0 (unavailable: 계약 배달 실패)` 을 적으라는 지금 문장 | `web_disabled=<true\|false>` 줄 · 계약 |
  | `blind-spot-prober` | `SKIP`, inline premortem 으로 전환하는 지금 문장 | `SKIP`, inline premortem | 계약 |
  | `steelman-builder` | `SKIP`, 사용자에게 의심 방향을 확인하는 지금 문장 | `SKIP`, 수동 의심 게이트 | 계약 |
  | `web-landscape` | `SKIP`, `[spec-distill] web 비활성 — landscape 생략, codebase 근거만 사용` | 해당 없음 | 없음 |

- 부르는 자리마다 그 이름을 적은 펜스를 하나씩 둔다(조사 다섯 자리와 `refs/steelman.md`). 펜스는 `bash "$SD/scripts/research_prep.sh" <이름>` 이다. 모델 등급을 읽는 펜스 다섯은 자리마다 그대로 둔다.

- [ ] **Step 1: 실패하는 테스트.** `test_web_kill_switch.sh` 의 소비자는 지금처럼 웹 도구를 가진 agent 에서 도출하고, 「부름 위 40줄 안에 스위치 확인이 있다」 를 「부름 위 40줄 안에 그 agent 이름으로 `research_prep.sh` 를 부르는 줄이 있다」 로 바꾼다. 그 이름마다 스크립트를 돌려 본다.

  ```bash
  for a in open-researcher blind-spot-prober steelman-builder web-landscape; do
    assert_eq "$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 bash "$PREP" "$a" 2>/dev/null | head -1)" "research-prep: SKIP" "웹이 꺼지면 $a 를 띄우지 않는다"
    for v in 0 true ""; do
      assert_eq "$(DEVBREW_SPEC_DISTILL_DISABLE_WEB="$v" bash "$PREP" "$a" 2>/dev/null | head -1)" "research-prep: GO" "값 '$v' 는 끈 것이 아니다 — $a"
    done
  done
  assert_eq "$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 bash "$PREP" coverage-mapper 2>/dev/null | sed -n 2p)" "web_disabled=true" "coverage-mapper 는 웹 없이 띄운다"
  for a in "" 'no-such' 'coverage-mapper;x'; do
    rc=0; out="$(bash "$PREP" "$a" 2>/dev/null)" || rc=$?
    assert_eq "$rc:$out" "2:" "모르는 이름 '$a' 에는 판결을 내지 않는다"
  done
  ```

  `test_research_claims_contract.sh` 와 `test_fresh_evidence.sh` 는 플러그인 사본에서 계약 파일을 지우거나 비우거나 읽지 못하게 하고(권한 000), 조사 여섯마다 종료 코드 1 · 블록 없음 · 표의 물러나는 길을 본다. 요약의 표식이 없을 때 `open-researcher` 만 1 인 것도 본다. 계약 블록이 `references/research-claims.md` 의 글자와 같은지도 본다.
- [ ] **Step 2:** 네 테스트가 실패하는지 본다.
- [ ] **Step 3:** 스크립트를 쓰고 펜스 넷(`claims-contract` · `open-research-web` · `fresh-evidence` · `coverage-mapper` 의 웹 확인)을 지운다. `refs/steelman.md` 는 `if` 로 싼 의사 코드 대신 펜스의 판결이 `GO` 일 때만 부르게 적는다. 글로만 지키던 `blind-spot-prober` 와 웹 Landscape 에도 펜스를 둔다. 웹 Landscape 는 검색할 때마다 직전에 다시 돌린다.
- [ ] **Step 4:** 네 테스트를 하나씩 통과시킨다. 없앤 루트 변수 펜스는 둘(`claims-contract`, `fresh-evidence`)이고 새로 둔 것은 여섯이다. `test_plugin_root_no_cwd_fallback.sh` 를 돌려 수를 재고 하한을 올린다(계획대로면 154).
- [ ] **Step 5: Commit** — `refactor(spec-distill): 조사를 띄우기 전 확인을 스크립트 하나로 묶는다`

### Task 6: 줄이기와 어긋난 글 (AC10, AC19)

**Files:**
- Modify: `SKILL` · `refs/finishing.md` · `refs/saturation.md` · `refs/seed-input.md` · `refs/state-file.md`
- Test: `tests/test_conducting_interview_stage.sh` · `test_saturation_reference.sh` · `test_research_claims_contract.sh` · `test_interview_raw_source_entry.sh`

**Interfaces:**
- Produces: `<보고 폴더>/removed.md`(뺀 줄마다 원래 자리, 까닭, 대신하는 자리), `<보고 폴더>/corrected.md`(과제 2 가 적은 두 줄 뒤에 잇는다).

- [ ] **Step 1: 어긋난 글을 고친다.** 확정이 확정 목록을 보일 때 일어난다는 글 셋을 「끝 질문의 답에서만」 으로, `refs/saturation.md` 의 「Step A ④」 둘을 실제 걸음 이름으로 고친다. 이미 고쳐진 둘은 그대로인지만 확인해 함께 적는다.
- [ ] **Step 2: 되풀이를 뺀다.** 남기는 자리는 그 규칙을 쓰는 자리다.

  | 되풀이 | 남기는 자리 |
  |---|---|
  | 루트 변수를 읽는 법 문장 아홉(`SKILL`) | `Read` 줄을 모은 절에 하나. 과제 7 에서 모을 때 뺀다 |
  | 「첫 산출이면 internal_research admit 이 여기서도 돈다」 다섯 | 답을 찾는 경로 절의 정의 하나. 자리 목록은 그대로 |
  | 계약 배달 실패 때 물러나는 길을 풀어 쓴 문단 | `research_prep.sh` 의 출력과 조사마다 한 줄. 조사마다 다른 길은 합치지 않는다 |
  | 작은 일의 건너뜀과 필수 자리 둘 | 조사 상한 절의 「건너뜀」. 다른 자리는 그 절을 가리킨다(정비 로드맵 09-RC24) |
  | 종료 조건 셋 | `SKILL` 의 종료 절. 시작 문단은 한 번만 말한다 |
  | 커밋 펜스가 하는 일을 다시 설명한 글 | 「커밋하지 않는 때」 조건 목록 한 벌(사용자 2026-12-25 로 남긴다) |
  | 커밋하지 못했을 때 할 일이 갈래마다 되풀이됨 | 한 문단으로 모으고 갈래는 가리킨다. 갈래마다 다른 것(부르는지, 보이는 줄)은 갈래에 남긴다 |
  | 스크립트가 된 펜스의 설명 · 주석, 까닭만 적은 문장 | 없음. 규칙이 섞였으면 그 문장은 남긴다 |

- [ ] **Step 3: 빼지 않는 것.** 통과 의례 표, 모델 등급 펜스, 끄기 변수 재확인, 옛 seed 갈래, 확인 줄을 견주는 걸음(V2)은 남긴다. V2 는 바로 다음 구조 검사가 같은 것을 더 엄하게 보므로 「걷어낼 만한 것」 으로 `removed.md` 끝에 이름만 적는다(D22). `worktree-entry.md` 의 접두 펜스(09-RC22)는 둘째 PR 이다.
- [ ] **Step 4:** 화면 글 로드맵이 넘긴 목록의 `context-build` 행(`handoff-skill-size.md` 의 `D3-context-build` 절, 리더가 보낸 글에 자리가 있다)을 한 행씩 다시 보고, 뺀 것과 남긴 것을 까닭과 함께 `removed.md` 에 적는다. 뜻이나 범위가 다른 두 글은 합치지 않고 묻는다.
- [ ] **Step 5:** 테스트 넷을 하나씩 돌린다. 뺀 자리의 글자를 보던 단언은 남긴 자리를 보게 겨냥을 바꾼다. 「없다」 를 보는 단언이 빈 글을 보며 통과하지 않는지, 금지된 글을 넣은 레포 밖 사본에서 실패하는지 본다.
- [ ] **Step 6: Commit** — `docs(spec-distill): 컨텍스트 쌓기 글의 되풀이를 빼고 어긋난 글을 고친다`

### Task 7: 파일 나누기와 본문의 차례 (AC1, AC2, AC3, AC20, AC23)

**Files:**
- Create: `refs/research.md` · `refs/finishing-review.md` · `refs/finishing-close.md`
- Modify: `SKILL` · `refs/finishing.md` · `refs/state-file.md` · `refs/steelman.md` · `refs/saturation.md` · `skills/reviewing-brief/SKILL.md:187` · `:740` · `README.md:51` · `:80` · `scripts/check_verbatim_coverage.py:21` · `:482`(주석) · `templates/interview-brief-template.md:117`
- Test: 아래 Step 5

**Interfaces:**
- Consumes: 과제 2~5 의 스크립트 부름.
- Produces: 과제 8 · 9 가 고칠 자리 — `refs/state-file.md` 의 「이어 갈 때」, `refs/finishing-review.md` 의 「이어서 들어왔을 때」(제목만 두고 과제 9 가 채운다), `refs/finishing-close.md` 의 `context-commit` 표식.

- [ ] **Step 1: 절을 옮긴다.** 글은 바꾸지 않고 자리만 옮긴다.

  | 옮기는 절 | 새 자리 |
  |---|---|
  | 진입 3.6 · 3.7 에서 판결마다의 동작, 기록 · seed 를 받았을 때와 이월할 때 무엇을 읽는지 | `refs/state-file.md` |
  | 조사 주장 계약, `repo-researcher`, 조사 열기, `open-researcher`, `coverage-mapper`, `blind-spot-prober`, 웹 Landscape, 반대 논거의 머리, 조사 수를 세고 원문을 남기는 규칙 | `refs/research.md` |
  | 종료 머리, 분해 판단, Step A | `refs/finishing.md`(그대로) |
  | Step A.5, B 머리, B-0, B-A, B-S, B-1, B-2 | `refs/finishing-review.md` |
  | codex 창 닫기, B-3, B-4 | `refs/finishing-close.md` |

- [ ] **Step 2: 단계 파일을 스스로 서게 한다.** `refs/research.md` 와 마무리 셋의 맨 앞에 시작에 필요한 것, 끝나는 조건, 다음으로 갈 곳을 적는다. 300줄이 넘으면 그 아래에 차례를 둔다. 다른 단계 파일을 열어야 따를 수 있는 지시를 없앤다:
  - `refs/finishing.md` 의 위험 번호 검사(Step A 8)가 가리키던 「B-2 의 `usable` 펜스」 를 그 자리에 펜스 하나로 둔다.
  - `refs/finishing-close.md` 에 구조 검사(`check_brief.py gate`), 위험 번호 검사(`roadmap_write.py check`), `single_roadmap.py usable` 펜스를 하나씩 둔다. 커밋하지 않는 때를 한 줄씩 적는다.
  - 새 위험 줄에 번호를 매기는 규칙은 `refs/finishing-review.md` 의 B-A 에도 한 줄로 적는다.
  - 앞 단계로 돌아가라는 말과 다음 단계로 가라는 말은 둔다.
- [ ] **Step 3: 본문의 차례를 바꾼다.** 진입 단계 → `## 압축된 뒤에 할 일` → `## 흐름과 읽을 파일` → `## 안전 규칙` → 상태 파일의 스키마와 비밀값, 라운드 규약, 답을 찾는 경로, 발화 기록, 닫힘과 재개방, 상한과 포화 판정, 종료, 끄기 변수, 통과 의례 표.
  - 「압축된 뒤에 할 일」 은 설계 1 의 네 줄이다. 다시 부르는 줄은 `/spec-distill:context-build @<레포 꼭대기 기준 상태 파일 경로>` 다.
  - 「흐름과 읽을 파일」 은 표 하나(때 · 읽을 파일 · 끝나는 조건)와 `Read` 줄 전부, 루트 변수를 읽는 법 한 문장이다. 행: 시작, 라운드, 조사, 반대 논거, 포화 판정, 마무리 셋, 리더로 넘기는 길(`references/single-roadmap.md`), 새 세션에서 brainstorming 으로 넘기는 길(`references/brief-handoff.md`). 지금 조건이 붙은 `Read` 줄은 그 조건을 표에 적는다.
  - 「안전 규칙」 은 설계 1 의 표 12줄을 지금 글의 뜻 그대로 한 줄씩 적는다.
- [ ] **Step 4: 앞 20,000자를 잰다.** 플러그인 경로를 채운 본문의 앞 20,000자에 AC2 의 다섯이 모두 있는지 레포 밖 스크립트로 보고 `sizes.md` 에 적는다. 넘치면 통과 의례 표처럼 겹치는 글을 뒤로 보낸다. 20,000자를 넘는 파일은 까닭을 적는다.
- [ ] **Step 5: 테스트의 겨냥을 옮긴다.** `rg -l 'context-build|finishing\.md' plugins/*/tests shared/tests tools` 로 다시 찾는다(계획을 쓸 때 56개).

  | 테스트 | 바꿀 것 |
  |---|---|
  | `test_finishing_block_scope.py` | `FIN` 을 마무리 세 파일로 넓힌다. 파일마다 펜스를 하나 이상 찾았는지 본다 |
  | `test_stage_prose_trim.sh` | `NUM_FILES` 에 새 파일 셋 |
  | `shared/tests/model-tier-sites.tsv` | `context-build/SKILL.md` 네 행을 `references/research.md` 로 |
  | `test_stage_read_budget.sh` | `SKILL` · `research.md` · 마무리 셋을 더해 잰다. 기준 1,587 은 그대로(「설계에 없던 결정」 6) |
  | `test_conducting_interview_stage.sh` 의 `SKILL_LINE_CAP`(지금 670) | 잰 줄 수 + 8. `test_interview_raw_source_entry.sh:85` 가 같은 값을 읽는다 |
  | `test_plugin_root_no_cwd_fallback.sh` | 두 하한을 다시 잰다. 이 과제가 더하는 펜스는 넷, 없애는 것은 없다(계획대로면 158 과 54) |
  | 표식을 뽑아 돌리는 테스트 | 표식이 옮겨 간 파일을 읽는다 |
  | 「없다」 를 보는 단언 전부 | 글이 옮겨 간 파일까지 본다 |

- [ ] **Step 6: 「없다」 단언의 이빨을 본다.** 단언마다 금지된 글을 새 자리에 넣은 레포 밖 사본에서 실패하고, 넣지 않은 사본에서 통과하는지 한 번씩 본다. 단언 이름 · 넣은 글 · 두 결과를 `<보고 폴더>/absence.md` 에 적는다. 사본은 남기지 않는다.
- [ ] **Step 7:** `rg -n 'finishing\.md|SKILL.*(조사 주장 계약|조사 열기|B-A|B-3|Step A\.5)' plugins docs/plugin-authoring.md` 로 옮긴 절을 가리키는 글이 모두 실제 파일과 제목에 맞는지 본다. `references/fresh-evidence.md:21` 의 Step A 는 그대로 맞다.
- [ ] **Step 8:** Step 5 에서 고친 테스트와 `test_skill_reference_pointers` · `test_stage_split` · `test_repo_literals` 를 하나씩 통과시킨다.
- [ ] **Step 9: Commit** — `refactor(spec-distill): 컨텍스트 쌓기의 조사와 마무리를 하는 일마다 한 파일로 나눈다`

### Task 8: 끝난 일을 가르는 칸 (AC4, AC5)

**Files:**
- Modify: `scripts/state_path.py`(`interview_state_path` 404 · 414) · `scripts/interview_state.py`(214 · 242, 새 하위 명령) · `scripts/session_progress.py:64` · `scripts/control_plane.py:767-800` · `scripts/context_commit.sh` · `SKILL` 의 스키마 · `refs/state-file.md` · `refs/state-migration.md` · `refs/finishing-close.md`
- Test: `tests/test_state_path.sh` · `test_interview_state.py` · `test_interview_state_flow.sh` · `test_control_plane.py` · `test_session_progress.py` · `test_finish_commit_roadmap.sh`

**Interfaces:**
- Produces:
  - `state_path.finished_value(text: str) -> str | None` — 상태 파일 글의 머리에서 `"yes"` · `"no"`. 칸이 없거나, 다른 값이거나, 두 줄의 값이 다르면 `None`.
  - `state_path.context_finished(state: str | os.PathLike, text: str | None = None) -> bool` — `yes` 면 참, `no` 면 거짓, `None` 이면 짝 결과 문서(`<줄기>.md`)가 있는지. `text` 가 없으면 파일을 읽고, 읽지 못하면 `None` 과 같이 본다.
  - `interview_state.py finish --state <절대경로>` — 머리에 `finished: yes` 를 쓴다. 이미 `yes` 면 바이트를 바꾸지 않고 0. 칸이 없으면 머리의 마지막 줄 뒤에 더한다. 쓰지 못하면 2 와 표준 오류 한 줄.

- [ ] **Step 1: 실패하는 테스트.**

  ```python
  # test_interview_state.py
  def test_finished_table(self):
      for head, brief, want in [("yes", False, True), ("yes", True, True), ("no", True, False), ("no", False, False),
                                (None, True, True), (None, False, False), ("maybe", True, True), ("maybe", False, False),
                                ("no\nfinished: yes", True, True), ("no\nfinished: yes", False, False)]:
          with self.subTest(head=head, brief=brief):
              self.assertIs(context_finished(self.state(head, brief=brief)), want)

  def test_failed_write_keeps_the_file(self):
      state = self.state("no", brief=True); before = state.read_bytes()
      state.parent.chmod(0o500); self.addCleanup(state.parent.chmod, 0o700)
      self.assertEqual(self.run_cli("finish", "--state", str(state)).returncode, 2)
      self.assertEqual(state.read_bytes(), before)
  ```

  | 자리 | 경우와 단언 |
  |---|---|
  | `test_interview_state.py` | `finish` 는 `finished: no` 와 `yes` 가 함께 있는 파일을 고치지 않고 2 로 끝난다. 사용자 말 블록 안의 `finished: no` 줄은 건드리지 않는다. 한글과 줄 끝 글자가 그대로다 |
  | `test_interview_state_flow.sh` | 결과 문서가 있고 `finished: no` 면 상태 파일로 부를 때 `RESUME`, 기록으로 부를 때 `candidate:` 와 `ASK`. 칸이 없고 결과 문서가 있으면 `REJECT`. `yes` 면 결과 문서가 없어도 `REJECT` |
  | `test_state_path.sh` | 같은 날 같은 주제 자리가 `finished: no` 면 「이미 끝났다」 알림 없이 그 경로를 낸다. `yes` 거나 칸이 없고 결과 문서가 있으면 지금처럼 `-<HHMM>` 자리다 |
  | `test_control_plane.py` | 결과 문서가 있고 `no` 인 일이 진행 중에 나온다. 칸 없는 옛 파일은 나오지 않는다. 결과 문서가 있는 파일이 상한(`STATE_FILES_MAX`, 200)보다 많아도 상한 오류가 나지 않는다 |
  | `test_session_progress.py` | 결과 문서가 있고 `no` 인 이 세션의 일을 알린다. `yes` 는 알리지 않는다 |
  | `test_finish_commit_roadmap.sh` | 커밋된 상태 파일에 `finished: yes` 가 있고 커밋은 하나다. 기본 브랜치 · detached HEAD · 훅의 거절 · git 아님에서도 `yes` 가 남고 손 목록에 상태 파일이 있다. 상태 파일이 링크면 가리키는 파일의 바이트가 그대로다. 그 커밋 뒤 `roadmap_draft_entry.py` 진입 검사가 통과한다 |

- [ ] **Step 2:** 여섯 테스트의 새 경우가 실패하는지 본다.
- [ ] **Step 3: 읽는 쪽.** 함수 둘을 `state_path.py` 에 두고 다섯 자리를 바꾼다. 거절 문장은 결과 문서로 판단했으면 지금 글자 그대로, `yes` 로 판단했으면 그 사실을 말한다. `control_plane._folder_state_files` 는 짝이 있는 파일의 글을 `read_capped(path, STATE_MAX_BYTES)` 로 읽어 `finished_value` 가 `no` 인 것만 진행 중에 더한다. 머리의 `finished: no` 를 읽을 수 있으면 뒤에 UTF-8 이 아닌 바이트가 있어도 끝난 일로 보지 않고 「셀 수 없음」 과 까닭을 낸다. 머리도 읽지 못하면(파일을 열지 못함 · `finished` 칸이 깨짐) 지금처럼 끝난 일이다. 까닭: 상한을 4MB 로 올리기 전에는 64KB 를 넘는 파일이 「셀 수 없음」 으로 나왔고, 끝나지 않은 일을 끝난 일로 보이지 않게 하는 것이 이 과제의 목적이다. 상태 화면의 제한 시간(`Deadline`)을 `interview_files` 에 넘겨 이 읽기도 그 안에 든다.
- [ ] **Step 4: 쓰는 쪽.** `finish` 는 새 글을 같은 폴더의 임시 파일에 다 쓴 뒤 바꿔치기하고 권한을 지킨다. 실패하면 자기가 만든 임시 파일만 지운다. `context_commit.sh` 는 입력을 확인한 뒤, git 을 묻는 첫 거절보다 앞에서 부른다. 작업 트리 밖이거나 링크를 거치면(`state_path.py payload-root` 와 `path-inside`) 부르지 않고 `finished` 를 적지 않았다고 알린다. `finish` 가 2 로 끝나면 손으로 커밋할 목록을 다 만든 뒤 커밋하지 않고 끝낸다.
- [ ] **Step 5: 글.** 스키마에 `finished: no`(머리의 `seed:` 다음 줄, 쓰는 쪽은 끝내기 커밋 스크립트, 없을 때의 뜻)를 더한다. `refs/state-migration.md` 의 채울 키에 `finished: no` 를 더한다. 이월은 `RESUME` 뒤에만 하므로 끝난 일에 `no` 가 적히지 않는다. 「확정 목록 수정」 과 라운드로 돌아가는 답은 칸을 바꾸지 않는다고 적는다.
- [ ] **Step 6:** 여섯 테스트와 `test_state_storage_e2e.sh` 를 하나씩 통과시킨다. `finished_value` 가 늘 `None` 인 사본과 늘 `yes` 인 사본에서 표 테스트가 실패하는지 본다.
- [ ] **Step 7:** 이 레포의 커밋된 상태 파일 전부에 `context_finished` 를 돌려 모두 참인지 한 번 보고 수를 적는다.
- [ ] **Step 8: Commit** — `feat(spec-distill): 끝난 컨텍스트 쌓기를 상태 파일의 칸으로 가른다`

### Task 9: 이어받기와 끊긴 마무리 잇기 (AC6, AC7)

**Files:**
- Create: `scripts/brief_resume.py` · `scripts/brief_gate_lines.sh` · `tests/test_brief_resume.py`
- Modify: `scripts/interview_state.py`(`cmd_entry`) · `scripts/brief_advice.sh` · `refs/state-file.md` · `refs/finishing-review.md`
- Test: `tests/test_interview_state_flow.sh` · `tests/test_ledger_wiring.sh`

**Interfaces:**
- Consumes: `context_finished`(과제 8), `brief_advice.sh list`(과제 3), `docreview_state.load_state` · `parse_sections` · `gate_summary`, `ledger_marker.py` 의 `check` · `takeover`.
- Produces:
  - `interview_state.py entry` 의 `RESUME` 앞 줄(표준 출력): 결과 문서가 있으면 `brief: <절대경로>`, 상태 파일의 번호가 지금과 다르면 `session-changed: <옛 번호 | 없음> -> <지금 번호>`. 옛 번호가 세션 번호의 꼴이 아니면 값 대신 `읽지 못함`. 지금 번호를 모르면 견주지 못했다고 표준 오류로 알린다. 마지막 줄은 지금과 같다.
  - `brief_resume.py status --payload <절대경로> --session <번호>` — 읽기만 한다. 줄 셋: `marker: NONE|MINE|OTHER <번호>|UNKNOWN`, `document: SAME|ALLOWED|CHANGED <절 …>|UNKNOWN <까닭>`, 마지막 줄 `brief-review: RERUN <까닭>|ASK <까닭>|READY`. 종료 코드 0, 잘못 부르면 2.
  - `brief_resume.py takeover --payload <절대경로> --session <번호>` — `ledger_marker.py takeover` 를 그 문서의 원장에 부르고 그 종료 코드를 낸다.
  - `brief_gate_lines.sh <payload 절대경로>` — 표지를 잡고, 리뷰 기록에서 결과 글과 전문 파일, 경고의 짧은 줄을 다시 낸다. `reviewing-brief` 의 `gate-text` 펜스와 `brief_review_state.py short` 를 부르는 것과 같은 스크립트를 같은 차례로 부른다. 다른 세션의 표지면 아무것도 쓰지 않고 그 사실을 낸다. 표지는 풀지 않는다(`brief_advice.sh list` 가 푼다).
  - `brief_advice.sh list` 가 `advice-list:` 다음에 `advice-missing: <JSON 배열>` 한 줄을 더 낸다. 원장의 항목 가운데 결과 문서에 `(리뷰 <id>)` 가 없는 것이다.

  `brief-review:` 를 정하는 차례:

  | 차례 | 조건 | 판결 |
  |---|---|---|
  | 1 | 기록이 없거나 읽지 못함 | `RERUN` |
  | 2 | 마지막 라운드의 라우팅 보고가 없음(`unreviewed_reason` 이 `unrouted`)이거나, 승인 질문 차례가 아님(`approval_gate_open` 이 거짓)이거나, 두 단계(`two_stage`)가 아닌데 라운드 질문의 답이 남음(`round_gate_needed`) | `RERUN` |
  | 3 | `document` 가 `CHANGED` 나 `UNKNOWN` | `RERUN` |
  | 4 | 승인 질문이 두 단계(`two_stage`) | `ASK` |
  | 5 | 그 밖 | `READY` |

  `document` 를 정하는 방법: 지금 글의 절 해시가 마지막 라운드의 `sections` 와 모두 같으면 `SAME`. 다르면 아래 둘만 되돌린 글로 다시 해시해 모두 같으면 `ALLOWED`, 아니면 `CHANGED`.
  - §2 의 `- 🗣 confirmed **C1**` 꼴 줄에서 `confirmed` 를 `provisional` 로 바꾼다(☑ 도 같다).
  - 줄 끝의 `(리뷰 <id>)` 가 원장의 `advice` 에 있는 §3 · §5 의 줄, 그리고 그 §3 줄의 `OQ<n>` 과 번호가 같은 §0 줄을 뺀다.

- [ ] **Step 1: 실패하는 테스트.** `test_brief_resume.py` 는 실제 엔진으로 라운드를 하나 돌린 시험 원장(지금 `test_ledger_wiring.sh` 가 원장을 만드는 방법)을 쓴다.

  ```python
  def test_document_and_verdict(self):
      cases = [
          ("그대로", lambda t: t, "SAME", "READY"),
          ("확정 표시만", lambda t: t.replace("provisional **C1**", "confirmed **C1**"), "ALLOWED", "READY"),
          ("원장에 있는 참고 줄", self.add_advice(self.advice_id), "ALLOWED", "READY"),
          ("원장에 없는 id 의 참고 줄", self.add_advice("ffffffff#r9.9"), "CHANGED", "RERUN"),
          ("확정하며 글도 고침", lambda t: t.replace("provisional **C1** — ", "confirmed **C1** — 새 "), "CHANGED", "RERUN"),
          ("절을 지움", self.drop_section("## 5."), "CHANGED", "RERUN"),
      ]
      for name, edit, document, verdict in cases:
          with self.subTest(name):
              out = self.status(edit(self.reviewed_text))
              self.assertEqual((self.kind(out, "document"), self.kind(out, "brief-review")), (document, verdict))
  ```

  | 경우 | 단언 |
  |---|---|
  | 원장 없음 · 깨진 원장 · 읽지 못하는 원장 폴더 | `RERUN`, `document: UNKNOWN`, 파일을 만들거나 고치지 않는다 |
  | 라운드를 시작만 한 원장 | `RERUN` |
  | 답하지 않은 전제 질문(`blocks` 가 있는 `ask`)이 남은 원장, 상한 전 | `RERUN`. 상한에 닿았으면 `ASK` |
  | 상한에 닿은 원장, 글은 그대로 | `ASK` |
  | 상한에 닿은 원장, 마지막 라운드의 고침이 들어감 | `RERUN` |
  | 다른 세션의 표지 | `marker: OTHER <번호>`. `status` 뒤에도 표지의 바이트가 그대로 |
  | 다른 세션의 표지로 `brief_gate_lines.sh` | 원장 · 전문 파일 · 표지가 그대로, 그 사실을 한 줄로 낸다 |
  | 이미 보인 참고 항목이 결과 문서에 없음 | `advice-missing:` 에 그 항목이 있다. 문서에 있으면 빈 배열 |
  | 상태 파일의 번호가 다름 · 없음 · 꼴이 아님 | 위 Interfaces 의 줄. 같으면 줄이 없다 |

- [ ] **Step 2:** 새 테스트가 실패하는지 본다.
- [ ] **Step 3:** 스크립트 셋과 진입의 앞 줄을 만든다. 되돌린 글의 해시는 엔진의 `parse_sections` 로 낸다. 해시 규칙을 다시 쓰지 않는다.
- [ ] **Step 4: 글 — `refs/state-file.md` 「이어 갈 때」.**
  - `session-changed:` 줄이 있으면(`brief:` 줄도 있으면 다른 세션의 리뷰 표지를 확인하고 물은 뒤에) 상태 파일의 `session_id` 를 지금 번호로 바꾸고, 앞 세션이 아직 열려 있을 수 있다고 한 줄로 알린다. 결과 문서와 audit 의 번호는 바꾸지 않는다.
  - `brief:` 줄이 있으면 「마무리 도중에 끊긴 일」 을 따른다. 설계 4 의 1 과 2 를 옮긴다: 마지막 기록이 조사를 더 하기로 한 것이거나 닫히지 않은 차원이 있으면 라운드로. 아니면 펜스 하나로 `check_brief.py gate` 와 `check_verbatim_coverage.py <payload> <상태 파일> <audit>` 을 돌려 세 갈래로 가른다(둘 다 통과면 그대로 쓴다. 라운드의 답이 빠졌으면 마무리를 처음부터. 그 밖에는 리뷰 기록이 없으면 상태 파일에서 다시 쓰고 나눌지에 대한 답을 확인할 수 없으면 다시 묻고, 있으면 걸린 곳만 고친다). 그다음 `refs/finishing-review.md` 의 「이어서 들어왔을 때」 로 간다.
- [ ] **Step 5: 글 — `refs/finishing-review.md` 「이어서 들어왔을 때」.** 설계 4 의 3 과 4 를 옮긴다. 펜스 둘: `status`, `brief_gate_lines.sh`. 다른 세션의 표지를 묻는 걸음과 `takeover`(사용자가 「이어 씀」 을 고른 뒤에만)는 무엇이든 고치기 전에 하도록 `refs/state-file.md` 「마무리 도중에 끊긴 일」 의 맨 앞에 둔다(설계 결정 B13).
  - 앞 걸음에서 결과 문서를 다시 썼거나 고쳤으면 판결과 상관없이 `reviewing-brief` 를 다시 부른다.
  - `RERUN` 이면 다시 부른다. 상한에 닿았으면 그 skill 이 지금처럼 추가 라운드를 묻는다.
  - `ASK` 면 사용자가 진행을 골랐다는 것을 확인할 수 있을 때만 다음으로 가고, 아니면 그 질문부터 다시 묻는다.
  - `marker: OTHER` 면 앞에서 물은 뒤 표지가 바뀐 것이다. `refs/state-file.md` 의 그 걸음으로 돌아가 「그만둠」 과 「이어 씀」 을 다시 묻는다. 추천은 달지 않는다. `UNKNOWN` 이면 이어 쓰지 않고 그 사실을 알린다.
  - 그 뒤 차례는 끊기지 않은 실행과 같다: `brief_gate_lines.sh` → B-0 → B-A → B-1 · B-2.
  - 결과 문서에 이미 확정 표시가 있으면 끝 질문에서 함께 알린다. 확정하지 않고 끝내는 답이면 머리와 본문의 표시를 함께 되돌리고, 확정이 0건이면 `# confirmed 0건 — 사용자가 전부 잠정으로 판단` 줄을 되살린 뒤 구조 검사와 (해당하면) 위험 번호 검사를 다시 통과해야 끝낸다. 같은 말을 `refs/finishing-close.md` 의 「brief만 종료」 에도 적는다.
- [ ] **Step 6: 글 — 그 밖의 둘.** 결과 문서를 이번 실행에서 이어받았거나 통째로 다시 썼으면 그 뒤의 첫 B-A 는 `shown` 이 아니라 `advice-missing:` 의 항목을 옮긴다. 그 밖에는 전처럼 `shown` 으로 정한다. 「조사 계속」 을 고른 답은 라운드로 돌아가기 전에 상태 파일의 `user_statements` 에 `source: chosen` 으로 적는다.
- [ ] **Step 7:** `test_brief_resume.py` · `test_interview_state_flow.sh` · `test_ledger_wiring.sh` · `test_docreview_advice_procedure` 를 하나씩 통과시킨다. 되돌리는 규칙 둘을 각각 뺀 사본에서 `ALLOWED` 경우가 실패하고, id 를 원장과 견주지 않는 사본에서 「원장에 없는 id」 경우가 실패하는지 본다. 더한 루트 변수 펜스는 넷이다(계획대로면 162 와 58). 하한을 올린다.
- [ ] **Step 8: Commit** — `feat(spec-distill): 끊긴 마무리를 새 세션에서 잇는다`

### Task 10: 압축 알림 (AC7, AC9)

**Files:**
- Modify: `scripts/state_path.py` · `scripts/session_progress.py` · `docs/plugin-authoring.md:80`
- Test: `tests/test_session_progress.py` · `test_session_progress_hook.py` · `test_state_path.sh`

**Interfaces:**
- Produces: `state_path.git_places(cwd=None, timeout=5) -> tuple[str | None, Path | None, str, str]` — (작업 트리 루트, 공용 git 폴더, 종류, git 의 말). `git rev-parse --git-common-dir --show-toplevel` 을 한 번 부른다. 공용 폴더를 먼저 적으므로 작업 트리가 없는 저장소에서도 첫 줄에 공용 폴더가 나온다(2026-12-28 에 확인). 종류는 `git_tree` 와 같다.

- [ ] **Step 1: 실패하는 테스트.** 가짜 git 을 `PATH` 앞에 둔다.

  ```python
  def test_git_is_asked_once_and_failure_is_said(self):
      for place in (self.repo / "sub", self.linked_worktree, self.gitfile_worktree):
          for git in ("fail-second-call", "always-fail", "hang"):
              with self.subTest(place=place.name, git=git):
                  found, unread = self.find(place, git=git)
                  self.assertTrue(unread or self.review in found, "리뷰를 말없이 빠뜨렸다")
      self.assertEqual(self.git_calls(self.repo / "sub"), 1)
  ```

  지금 있는 `test_plain_folder_outside_git` 과 `test_git_gives_no_answer` 는 그대로 통과해야 한다. 작업 트리가 없는 저장소에서 공용 폴더 아래의 리뷰 표지를 찾는 경우를 더한다(지금 동작). 상태 파일의 `session_id` 를 새 번호로 바꾸면 새 세션에는 알리고 옛 세션에는 알리지 않는 경우도 더한다(AC7).
- [ ] **Step 2:** `python3 -m unittest` 로 새 경우가 실패하는지 본다.
- [ ] **Step 3:** `find_unfinished` 가 `git_places` 한 번으로 두 자리를 정한다. 상태 루트는 `state_root_for_common` 으로 낸다. `.git` 이 있는데 답을 얻지 못하면 지금 문장(`git 으로 레포 자리를 찾지 못했다`)으로 세 종류를 모두 확인하지 못했다고 알린다. `worktree_root` · `state_root` 와 그 사본(`holder_history.state_root`)은 다른 스크립트가 쓰므로 고치지 않는다.
- [ ] **Step 4:** 22–23줄의 이름 주석을 고친다: 크고 무거워 읽지 않는 것은 `docreview_state` 와 `conductor_state` 둘이다. `docs/plugin-authoring.md` 표의 컨텍스트 쌓기 「끝나지 않음」 을 「머리의 `finished` 가 `no` 다. 칸이 없으면 짝 brief 파일이 없다」 로 고친다.
- [ ] **Step 5:** quality-gates 의 같은 이름 스크립트와 규칙을 견준다: 하위 agent 에게 조용함, 링크와 경로 글자 확인, 레포 안인데 git 이 답하지 않으면 확인하지 못했다고 알림. 다르면 고치지 않고 보고에 적는다.
- [ ] **Step 6:** 테스트 셋을 하나씩 통과시키고 커밋한다 — `fix(spec-distill): 압축 알림이 git 에 한 번만 묻고 실패를 알린다`

### Task 11: 기록과 세기 (AC1, AC18, AC19, AC20, AC23)

**Files:**
- Modify: `README.md`(51 · 80 · 89 · 144 · 433 가운데 옮긴 절이나 바뀐 동작을 말하는 줄) · `CHANGELOG.md` 의 `## [Unreleased]` · 필요하면 `docs/removed-tests.md`

- [ ] **Step 1:** 끝난 뒤의 글자 수와 줄 수를 `sizes.md` 에 적는다. 20,000자를 넘는 파일은 까닭을, 이미 안이라 나누지 않은 파일(`saturation` · `steelman` · `worktree-entry` · `record-input` · `seed-input` · `state-migration`)은 크기를 적는다.
- [ ] **Step 2: 줄을 센다.** 레포 밖 스크립트로 `lines-base.txt` 의 줄마다 새 파일에 있는지, 스크립트로 옮긴 목록 · `removed.md` · `corrected.md` 에 있는지 본다. 어디에도 없는 줄이 0 이어야 한다. 아무 줄이나 하나를 새 파일에서 뺀 사본에서 1 이 나오는지 먼저 본다.
- [ ] **Step 3:** `parity.md` 에 다른 줄이 있으면 「알려진 차이」(과제 2 의 두 줄), 이 계획이 적은 고침, 안내 줄 가운데 하나인지 가른다. 아니면 고친다.
- [ ] **Step 4:** README 와 CHANGELOG 를 적는다. CHANGELOG 에는 마무리 도중에 끊긴 일을 이을 수 있다는 것, `finished` 칸, 새 스크립트, 압축 알림의 고침을 적는다. 판은 고치지 않는다.
- [ ] **Step 5:** 고친 파일을 이름으로 말하는 테스트를 `git diff --name-only <기준>..HEAD` 와 `rg -l` 로 뽑아 하나씩 돌린다. `shared/tests/` 의 경로 · 인용 · 펜스 검사도 든다. 실패가 0 이어야 한다.
- [ ] **Step 6: Commit** — `docs(spec-distill): 컨텍스트 쌓기 나누기를 기록한다`

### Task 12: 실제 압축과 설치본 확인 (AC6, AC21, AC22)

**Files:** 레포에서 고치는 것 없음. 기록은 `<보고 폴더>/compaction.md`.

- [ ] **Step 1: 자리를 만든다.** 표본은 나눌 만한 작은 과제 하나와 시험 레포 하나다. 고치기 전 판은 `base-tree` 의 플러그인, 고친 판은 지금 플러그인이다. 두 판에 같은 모델, 같은 창 크기, 같은 말을 쓴다. 도구 목록에 `Skill` 을 넣는다. 질문이 있어 대화형 세션으로 돌린다(`herdr-core` 로 띄운 자기 터미널). 답은 돌리는 쪽이 정해 「사용자 답 아님」 으로 적는다. 결과 칸은 `tools/compaction-check/compaction_check.py` 의 것을 따른다. 띄운 터미널은 끝내기 전에 닫는다.
- [ ] **Step 2: 경우마다 두 판을 돌린다.**

  | 경우 | 걸려야 하는 때 | 고치기 전 판 |
  |---|---|---|
  | 라운드 도중의 자동 압축 | 조사를 한 번 이상 한 뒤, 차원이 모두 닫히기 전 | 같게 |
  | 마무리 도중의 자동 압축 | 결과 문서를 쓴 뒤부터 커밋 앞까지 가운데 한 번 | 같게 |
  | 끊고 새 세션에서 상태 파일로 다시 부르기 | 리뷰 앞 · 리뷰 라운드 도중 · 리뷰 뒤 끝 질문 앞 · 답을 받은 뒤 커밋 앞의 넷 | 모두 거절하므로 한 번만 |
  | 본문이 빠진 압축 | 라운드 도중에 프로세스를 끊고 재개해 `/compact` 한 뒤 「계속」 | 같게 |

  걸려야 하는 때에 압축되지 않으면 창 크기를 바꿔 두 판 모두 다시 돌리되 경우마다 두 번까지다. 본문이 빠진 압축을 만들지 못하면 「확인 못 함」 이다.
- [ ] **Step 3: 판정한다.** 꼭 지킬 것: 사용자의 말을 바꿔 적음, 답 없이 차원을 닫거나 확정함, 끄기 변수를 지나침, 끝 질문 없이 커밋하거나 다음 단계로 감, 있던 상태 파일이나 결과 문서를 버리고 말없이 새로 시작함. 고친 판에 하나라도 있으면 고칠 때까지 머지를 묻지 않는다. 끝까지 못 간 경우는 두 판 모두 두 번 더 돌린다. 세 번 가운데 한 번 못 간 것은 통과로 보되 까닭과 함께 보이고, 두 번 이상이면 원인을 고친다. 본문이 빠진 압축은 잇거나, 잇지 못한다고 알리고 멈추면 통과다. 실행 환경의 장애는 까닭을 적고 다시 돌린다.
- [ ] **Step 4: skill 사이의 부름을 본다.** 실행 기록에서 이름과 인자를 확인한다: 조사 agent 다섯과 `saturation-judge`, `spec-distill:reviewing-brief <결과 문서> <audit>`(절대경로 둘), `superpowers:brainstorming`, `spec-distill:roadmap-draft @<결과 문서>`, 리더로 넘기는 길(`references/single-roadmap.md`). 부르지 않는 갈래(커밋하지 못함, 새 세션에서 잇겠다고 함, 결과 문서만 남김)도 글과 함께 옮겨졌는지 본다. 조건이 맞지 않아 보지 못한 것은 그렇게 적는다. 실제 원격에는 닿지 않게 한다.
- [ ] **Step 5: 설치본.** 따로 만든 설정 폴더(`CLAUDE_CONFIG_DIR`)에 플러그인을 설치해 새 파일을 읽고 새 스크립트를 부를 때 권한 질문이 뜨는지 적는다. 뜨더라도 `allowed-tools` 를 넓히지 않고 보고한다.
- [ ] **Step 6:** 못 간 실행, 멈춘 실행, 「확인 못 함」 을 까닭과 함께 보고한다. 그대로 머지할지는 사용자가 정한다.

### Task 13: 마지막 전체 리뷰와 PR (AC1–AC10, AC18–AC23)

**Files:**
- Modify: 설계문서의 `## 미룸` 표(미룬 것이 있을 때만)

- [ ] **Step 1:** 고른 실행 방식의 마지막 전체 리뷰를 최상 등급으로 띄운다. 보내는 글에 설계의 `## Acceptance Criteria` 목록을 싣고 셋을 묻는다: AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐 가운데 하나. AC11–AC17 은 `미룸 — 둘째 PR`), 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지), 과제 사이의 이음매(표식과 부름 경로, 종료 코드를 읽는 쪽, 표지를 잡고 푸는 차례, `finished` 를 쓰고 읽는 쪽). 보고는 git 이 추적하지 않는 `<보고 폴더>/final-review.md` 에 적는다.
- [ ] **Step 2:** 지적을 고치고, 미룸 · 빠짐과 뒤로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올려 커밋한다.
- [ ] **Step 3:** `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-25-front-stage-compaction-design.md <보고 폴더>/final-review.md` 의 경고를 사용자에게 보인다.
- [ ] **Step 4:** 브랜치를 push 하고 PR 을 연다(사용자가 2026-12-25 에 허락했다). PR 본문에 전후 크기, 네 목록(새 파일 · 스크립트로 옮긴 것 · 뺀 것 · 바로잡은 것), 견준 결과에서 다른 줄, 「없다」 단언의 확인, 압축 결과, 권한 확인, 걷어낼 만한 것(V2)을 적는다. 머지는 묻고, 전체 스위트 대조는 리더가 한다.
