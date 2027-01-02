# 새 형식의 남은 결함 고치기 — 계획 2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 설계 §9 의 항목마다 결함을 고치거나, 고치지 않는 이유를 설계문서에 남긴다. 기본값은 바꾸지 않는다.

**Architecture:** 링크 판정은 `roadmap_status.Git` 한곳에서 바로잡고, 읽는 스크립트는 그 답(`why`)을 쓴다. 되돌리기는 새 형식이 이미 쓰는 생성 기록을 옛 형식도 쓰게 한다. 지시서가 틀린 곳은 글만 고친다. 새 검사 장치는 만들지 않는다.

**Tech Stack:** Python 3.9(표준 라이브러리) · bash 3.2 · `unittest` · `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-25-team-layout-default-design.md`

**범위:** §9 전부와 AC17. §8(해 보기)과 §10(기본으로 켜기)은 여기 없다.

아래에서 `SD` 는 `plugins/spec-distill`, `T` 는 `plugins/spec-distill/tests` 다.

## Global Constraints

- **시작 조건.** E6 둘째 PR(`feature/principles-flow-setup`)이 머지된 뒤 Task 1 부터 시작한다. 「지금 글」 은 `84406734e` 의 것이다. 줄 번호 대신 구절로 찾는다.
- **사용자가 정할 것 셋.** 11-RC1 · 11-RC2 · AC17 의 글이다. Task 7 은 권하는 쪽(둘 다 「가」)으로 썼다. 답이 다르면 아래 표의 과제가 바뀐다.

| 물음 | 가(이 계획) | 나 | 「나」 면 바뀌는 과제 |
|---|---|---|---|
| 11-RC1 검수 묶음을 보낼 때 | 지시서 글만 「받음 줄 뒤, 지금 걸음이 검수」 로 고친다 | 걸음 보기가 받음 줄 뒤에 `다음 걸음: 검수` 와 보낼 인자를 내게 한다 | Task 7 의 첫 문단이 빠지고 `walk_table.py` · 걸음표 글 · `test_walk_next.sh` 를 고치는 과제가 는다 |
| 11-RC2 통합 리뷰어를 띄우는 쪽 | 머지 준비 담당자 | 리더 | Task 7 의 두 문단과 `merge-prep.md` · `merge_prep.py` 의 team 몫 |

- `--layout` 이 없는 명령은 계속 옛 형식을 만든다. 옛 형식의 산출물과 출력은 바뀌지 않는다. 예외는 Task 5 다 — 생성기가 강제로 끊겼을 때 남는 것만 달라진다.
- 커밋된 과제 파일이 링크면 가리키는 파일을 읽지 않고 까닭을 말한다(사용자 2026-12-29). 끊어진 링크는 상태 계산의 종료 코드를 바꾸지 않는다(사용자 2026-12-26).
- 스크립트의 출력에는 확인한 사실만 담는다. 모델이 사용자에게 말하는 방식을 정하는 글과, 지침 글의 글자를 확인하는 테스트를 더하지 않는다.
- 테스트는 과제마다 적힌 것만 돌린다. 서로 기대지 않으면 둘까지 동시에 돌린다. 전체 테스트는 머지 전에 리더 쪽에서 한 번 돌린다. 명령에 `LC_ALL` 을 붙이지 않는다. 한글 옆의 셸 변수는 중괄호로 감싼다.
- 브랜치에서 `plugin.json` 을 고치지 않는다. `CHANGELOG.md` 는 `## [Unreleased]` 에만 적는다. `shared/` 는 고치지 않으므로 판이 오르는 것은 spec-distill 하나다.
- 커밋은 경로를 대서 한다. 설명은 한국어이고 `Spec:` 트레일러를 단다.

## Review Focus

1. 산출물로 `AGENTS.md`(→ `CLAUDE.md` 링크)를 적음 — 결과 대조가 까닭을 말하며 거절하고, 가리키는 파일의 경로로 고쳐 적으면 받는다 → Task 3
2. 생성 기록 파일에 쓰지 못하는 채로 되돌림 — 기록에 실패해도 파일은 원래 글로 돌아온다 → Task 5
3. 기본 브랜치의 `RULES.md` 가 링크이고 상태 브랜치에 사본이 아직 없음 — `rules-add` 가 규칙 한 줄짜리 사본을 만들지 않고 멈춘다 → Task 4
4. 넘김이 하나도 없는 새 형식 로드맵의 통합 리뷰 묶음 — 실패하지 않고, 넘김이 없다는 것을 적는다 → Task 4
5. 링크가 하나도 없는 로드맵 — 상태 계산의 출력이 고치기 전과 같다 → Task 2

## 과제의 차례

| 차례 | 과제 | 고치는 파일 |
|---|---|---|
| 먼저 | 1 | 없음(합치기와 다시 보기) |
| 갈래 가 | 2 → 3 | `roadmap_status.py` / `job_results.py` · `start_bundle.py` · `walk_table.py` |
| 갈래 나 | 4 | `rules_copy.py` · `conductor_ledger.py` · `deferral.py` · `agents/integration-reviewer.md` |
| 갈래 다 | 5 → 6 | `roadmap_write.py` · `single_roadmap.py` / `roadmap_write.py` · `team_check.py` |
| 갈래 라 | 7 | `conducting-team.md` · `team-files.md` · `team_write.py` · `test_walk_docs.py` |
| 끝 | 8 | 설계문서 · `CHANGELOG.md` |

네 갈래는 서로 기다리지 않아 함께 할 수 있다. 가와 나가 `test_team_links_flow.sh` 를 함께 고치므로, 나눠서 하면 나중 쪽이 그 파일을 합친다.

## 항목과 과제

재현은 2027-01-03 에 `84406734e` 의 코드로 시험용 레포에서 했다. 「코드」 는 돌리지 않고 읽어서 확인한 것이다.

| §9 의 항목 | 지금 | 처분 |
|---|---|---|
| `handoff-confirm` 에 다른 로드맵의 문서 | 재현 | Task 4 |
| 읽을 권한 · 끊어진 `roadmap.md` · 틀린 알림 | `original` 과 팀 폴더를 준 `check` 는 이미 까닭을 말한다. 나머지는 재현 | Task 6 |
| 기록 절 뒤의 `# ` 제목 | 재현 | 동작은 두고 한계를 적는다 · Task 7 |
| 에픽을 안 한 로드맵의 `DONE` | 재현 | 고치지 않는다 · Task 8 |
| 11-RC1 · 11-RC2 | 재현 · 글로 확인 | Task 7 |
| 산출물이 링크 | 재현 | Task 3 |
| `--result` 앞의 `./` | 재현 | Task 2 |
| 4,096자 이상인 링크 | 재현 | Task 2 |
| `./` 가 붙은 끊어진 링크 | 재현 | Task 2 |
| `finish-check` 사유에 파일 이름 · 까닭 없음 | 재현(첫 줄에만 없다) | Task 2 |
| 되돌리는 도중의 임시 파일 | 기록하지 않는 것을 재현 | Task 5 |
| 옛 형식 `make` 의 임시 파일 | 코드 | Task 5 |
| 시작 묶음이 링크를 그대로 실음 | 하신 말은 재현. 계획과 앞 구현 결과는 이미 멈춘다 | Task 3 |
| 걸음 보기의 「막는 것: 없음」 | 재현 | Task 3 |
| 링크인 `RULES.md` 와 `rules-add` | 읽는 함수에서 재현 | Task 4 |
| 링크인 원자료 사본 | 재현 | Task 3 |
| `record --human` 과 링크인 INTENT.md | 재현 | Task 4 |
| macOS 에서만 열리는 링크 | 재현 | 고치지 않는다 · Task 8 |
| 첫 승인 커밋에 섞인 말 | 코드 | 고치지 않는다 · Task 8 |
| 옛 형식 되돌리기가 남의 파일을 지움 | 코드 | Task 5 |
| 옛 형식으로 다시 할 때 남는 파일 | 코드 | 고치지 않는다 · Task 8 |
| 테스트가 없는 링크 갈래 | 글로 확인 | Task 3 · 4 |
| 틀린 주석 | 글로 확인 | Task 2 · 3 |
| `Git.link` 의 두 빈 값 · `extra_branches` | 글로 확인 | `extra_branches` 는 Task 2. 두 빈 값은 고치지 않는다 · Task 8 |
| 같은 사유 네 번 | 재현 | Task 2 |
| 링크인 `REVIEW.md` | 재현 | 고치지 않는다 · Task 8 |
| 안 쓰는 `swap()` | 글로 확인 | Task 2 |
| `## 지휘 절차` 절 · 넘김 줄의 글 | 글로 확인 | Task 7 |
| 빈 수용 기준 절 | 정비 E7 브랜치가 고쳤고 머지 전이다 | Task 1 에서 확인 |
| 통합 리뷰 묶음의 `handoffs.md` | 코드 | Task 4 |
| 옛 역할 폴더에 만들기 | 앞 담당자가 재현 | Task 6 |
| `job new` 를 부르는 글 | 글로 확인 | Task 7 |
| 검수 묶음 줄의 셸 없는 길 · `--plan` | 글로 확인 | Task 7 |
| AC5 락 | 글로 확인 | Task 7 |
| E6 둘째 PR 이 낸 작은 지적 | 아직 없다 | Task 1 에서 모은다 |

---

### Task 1: 기본 브랜치를 합치고 근거를 다시 본다

**AC:** AC17

**Files:** 없음. 달라진 것이 있으면 이 계획만 고친다.

- [ ] **Step 1:** `git fetch origin` 뒤 `git merge origin/main` 을 한다. 충돌이 나면 풀지 않고 멈춰 알린다.
- [ ] **Step 2:** 이 구절들이 아직 있는지 찾는다. 없거나 다르면 그 과제의 글을 지금 코드에 맞춘다.

| 파일(`SD/` 아래) | 구절 | 과제 |
|---|---|---|
| `scripts/roadmap_status.py` | `len(out) < LINK_MAX` · `posixpath.normpath(to) != to` · `spec 을 읽지 못했다" % bid` | 2 |
| `scripts/job_results.py` | `산출물은 과제 파일이 아니라 링크여도 된다` | 3 |
| `scripts/roadmap_write.py` | `_atomic(path, data)` · `stray = sorted(` | 5 · 6 |
| `references/conducting-team.md` | `**검수 묶음 보내기.**` · `**검수 걸음의 머지 준비 담당자.**` | 7 |
| `references/team-files.md` | `- 본문과 판 — ` · `**건네는 두 길.**` · `**단순 작업(`job new`).**` | 7 |

- [ ] **Step 3:** 정비 E7 의 `feature/stale-conducting-team-fixes` 가 머지됐는지 본다. 머지됐으면 `_ac_check` 에 「수용 기준 절에 AC 항목이 없다」 가 있는지 확인한다. 머지되지 않았으면 Task 8 에서 그 행의 확인 줄을 적지 않는다.
- [ ] **Step 4:** E6 둘째 PR 의 리뷰와 그 설계문서의 `## 미룸` 에서 새 형식의 작은 지적을 모은다. 이 계획의 파일에서 끝나는 것은 맡을 과제에 한 줄로 더하고, 아닌 것은 리더에게 알린다.
- [ ] **Step 5:** 고친 것이 있으면 커밋한다 — `docs(spec-distill): 계획 2 의 근거를 머지된 글에 맞춘다`

---

### Task 2: 링크 판정을 `Git` 한곳에서 바로잡는다

**AC:** AC17

**Files:**
- Modify: `SD/scripts/roadmap_status.py`(`Git._way` · `Git.blob` · `Git.why` · `Git.absent` 의 docstring · `extra_branches` · `compute` · `build`)
- Modify: `T/fixtures/team_links.sh`(`swap()` 과 머리 주석의 그 이름을 지운다)
- Test: `T/test_team_links_flow.sh` · `T/test_merge_check.sh`

**Interfaces:**
- Produces: `Git.with_links() -> Git` — 링크를 그대로 읽는 사본. `without_links()` 의 짝이다.
- Produces: `Git.why(rev, path)` · `Git.blob(rev, path)` 가 `./` 와 겹친 `/` 가 든 경로에도 같은 답을 낸다. 뒤 과제는 이 두 함수만 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_team_links_flow.sh` 의 「까닭을 가르는 자리」 에 더한다.
  - 모양 표에 `dotgone:./nowhere.md` 를 더하고 기대는 `dotgone 없음 None False` 다. 있던 `dot:./real.md` 는 「링크」 그대로다.
  - 같은 파이썬 블록에서 `view.why("HEAD", "./" + job + "plain.md") == RS.DANGLING` 이고 `view.blob("HEAD", "./" + job + "plain.md") is None`.
  - 5,000자 글을 `git update-index --add --cacheinfo 120000,<blob>,<경로>` 로 링크로 넣은 커밋에서 `view.blob` 이 `None`.
  - 결과 파일이 `./nowhere.md` 로 가는 링크면 `status` 가 `0`.
  - 결과 폴더가 멀쩡한 링크면 `len(r['unknown_reasons']) == len(set(r['unknown_reasons']))`.
  - `design.md` 가 링크면 `finish-check` 의 첫 줄에 `$E1/design.md` 와 `$(why_of ok)` 가 있다.
- [ ] **Step 2:** `test_merge_check.sh` 에 `read_result` 가 `./<링크인 결과 파일>` 을 거절하는 경우를 더한다. 사유에 「심볼릭 링크라서 읽지 않았다」 가 있다.
- [ ] **Step 3:** 두 파일을 돌려 새 단언만 실패하는 것을 본다.
  Run: `bash plugins/spec-distill/tests/test_team_links_flow.sh` · `bash plugins/spec-distill/tests/test_merge_check.sh`
- [ ] **Step 4: 고친다.**
  - `_way` 는 받은 경로를 `posixpath.normpath` 로 정리한 뒤 본다.
  - `blob` 의 길이 조건과 `LINK_MAX` 를 지운다. 새 형식에서만 파일마다 git 을 한 번 더 부른다.
  - `why` 는 링크 글의 맨 앞 `./` 만 떼고 견준다. `way/../real.md` 처럼 가운데가 꺾인 글은 지금처럼 「링크라서 읽지 않았다」 다.
  - `compute` 의 사유는 새 형식일 때 `"%s %s: %s" % (bid, why, spec)` 이다. 옛 형식의 글은 그대로 둔다.
  - `build` 는 마지막에 `unknown_reasons` 의 같은 줄을 하나로 줄인다(차례는 그대로).
  - `extra_branches` 는 `git = git.with_links()` 를 쓴다.
  - `absent` 의 docstring 에 「링크를 지나는 경로는 거짓이고 failures 에도 남기지 않는다」 를 사실대로 적는다.
- [ ] **Step 5:** 통과를 본다.
  Run: Step 3 의 둘, 그다음 `bash plugins/spec-distill/tests/test_team_links.sh` · `bash plugins/spec-distill/tests/test_team_status.sh`
- [ ] **Step 6:** 이 레포의 모든 로드맵에 `roadmap_status.py <로드맵> --json` 을 고치기 전 커밋과 지금 코드로 돌려 출력이 같은지 견준다. 다르면 멈추고 까닭을 본다.
- [ ] **Step 7: 커밋** — `fix(spec-distill): 링크인 과제 파일을 경로의 꼴 · 길이와 상관없이 알아본다`

---

### Task 3: 결과 대조 · 시작 묶음 · 걸음 보기가 링크를 말한다

**AC:** AC17

**Files:**
- Modify: `SD/scripts/job_results.py`(`_output_check` · `_read` 의 docstring · 새 함수) · `SD/scripts/start_bundle.py`(`_original_line` · 과제 묶음을 짓는 함수) · `SD/scripts/walk_table.py`(`next_lines`)
- Modify: `SD/references/team-files.md` — 결과 대조 글이 산출물 링크를 받는다고 적었으면 그 문장만
- Test: `T/test_team_links_flow.sh` · `T/test_team_links.sh`

**Interfaces:**
- Consumes: Task 2 의 `Git.why` · `Git.dangling` · `Git.unread`
- Produces: `job_results.gone_result(git, tip: str, team, job: str) -> str` — 결과 폴더나 결과 파일이 끊어진 링크면 `git.unread(...)` 의 글, 없으면 빈 글

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - 산출물: 설계 없는 과제의 결과 파일에 `산출물: src/e2/AGENTS.md`(→ `CLAUDE.md` 링크)를 적으면 결과 대조가 `1` 이고 까닭에 `src/e2/AGENTS.md` 와 `$(why_of ok)` 가 있다. `산출물: src/e2/CLAUDE.md` 로 고쳐 적으면 `0` 이다.
  - 하신 말: `said.md` 가 `ok` · `dang` 링크일 때 `bundle --job E1 --stage implement --plan 1` 이 `3` 이고 `$T/b.err` 에 경로와 까닭이 있다.
  - 검수 결과: `results/review-plan-1-1.md` 가 링크일 때 `--stage implement` 와 `--stage review` 가 `3`.
  - 원자료: `intent/original.md` 가 링크일 때 `--stage design` 이 `3`.
  - 걸음 보기: 결과 폴더가 `dang`, 결과 파일이 `dang` 일 때 종료 코드는 `0` 이고 `막는 것:` 줄에 그 경로와 `$(why_of dang)` 이 있다.
  - 테스트만 없던 자리 넷. 지금도 통과해야 한다 — 통과하지 않으면 결함이니 여기서 고친다.
    - `merge_prep.implement_result`: 결과 폴더가 링크면 사유에 까닭이 있다.
    - `spec_review_bundle.py`: 이웃 에픽의 `INTENT.md` 가 링크면 출력에 까닭이 있다.
    - `team_rules.read_loaded`: 레포 맨 위 `REVIEW.md` 가 링크면 `--stage review` 가 `3` 이고 까닭에 `REVIEW.md` 가 있다.
    - `team_status`: 과제의 `INTENT.md` 가 링크면 상태 계산이 그 과제를 「없음」 으로 세지 않고 사유에 까닭이 있다.
- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_team_links_flow.sh` 로 실패를 본다.
- [ ] **Step 3: 고친다.**
  - `_output_check` 는 경로마다 `git.why(r.head, path)` 를 먼저 보고, 까닭이 있으면 `산출물을 읽지 못했다: <경로> — <까닭>` 을 `problems` 에 넣는다. 「링크여도 된다」 는 주석을 지운다.
  - 시작 묶음은 「읽을 것」 이 다 모인 뒤 과제 브랜치 커밋에서 읽는 경로마다 `git.why` 를 보고, 까닭이 있으면 `Unchecked` 다. `<커밋>:<경로>` 꼴은 이미 따로 본다.
  - `_original_line` 은 `git` 을 받아 원자료 사본의 `why` 를 본다.
  - `next_lines` 는 기다림 사유 다음, 관문 사유 앞에서 `gone_result` 를 `막는 것` 에 넣는다. 다음 걸음이 없으면 보지 않는다.
  - `_read` 의 docstring 은 끊어진 링크의 줄이 `dangling` 에 간다는 것까지 사실대로 적는다.
- [ ] **Step 4:** 통과를 본다.
  Run: `bash plugins/spec-distill/tests/test_team_links_flow.sh` · `bash plugins/spec-distill/tests/test_team_links.sh`, 그다음 `bash plugins/spec-distill/tests/test_start_bundle.sh` · `bash plugins/spec-distill/tests/test_walk_next.sh`, 그다음 `bash plugins/spec-distill/tests/test_job_results.sh`
- [ ] **Step 5: 커밋** — `fix(spec-distill): 결과 대조 · 시작 묶음 · 걸음 보기가 링크인 파일의 까닭을 말한다`

---

### Task 4: 규칙 사본 · 사람 줄 · 넘김

**AC:** AC17

**Files:**
- Modify: `SD/scripts/rules_copy.py`(`at`) · `SD/scripts/conductor_ledger.py`(`_human_target` · `review-pack`) · `SD/scripts/deferral.py`(`_confirm_intent`) · `SD/agents/integration-reviewer.md`(`<handoffs>` 자리표의 설명)
- Test: `T/test_leader_seat.py` · `T/test_deferral.py` · `T/test_team_links_flow.sh`

**Interfaces:**
- Consumes: `roadmap_status.Git(root).without_links()` 의 `why` · `gone` · `unread`, 상태 계산 보고의 `layout` · `handoffs`
- Produces: `rules_copy.at` 이 링크를 「읽지 못함」 으로 낸다. 꼴(`At`)은 그대로다

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - `test_leader_seat.py`: 기본 브랜치의 `RULES.md` 가 링크이고 사본이 없을 때, 그리고 사본이 링크일 때 `rules_edit(add=…)` 가 종료 코드 `3` 의 `BranchError` 이고 상태 브랜치의 끝이 그대로다.
  - `test_deferral.py` 의 `HandoffConfirm`: 받는 문서는 로드맵 가의 과제 폴더, 준 문서는 로드맵 나의 과제 폴더이고 둘 다 `E1` · `E3` 를 가질 때 종료 코드 `2` 이고 INTENT.md 의 글자가 그대로다.
  - `test_team_links_flow.sh`: INTENT.md 가 `ok` 링크면 `ask-head` 와 `record --human` 이 `3`, `dang` 이면 `1` 이다. 까닭이 나오고, 작업 폴더의 INTENT.md 는 그대로 링크다.
  - `test_team_links_flow.sh` 의 `pack`: E3 의 묶음에서 `handoffs.md` 에 `넘길 일` 이 있다. 미룸 표가 빈 로드맵에서는 종료 코드 `0` 이고 `handoffs.md` 가 비어 있지 않다.
- [ ] **Step 2:** 세 파일을 돌려 새 단언만 실패하는 것을 본다.
  Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py` · `python3 -m unittest plugins/spec-distill/tests/test_deferral.py`, 그다음 `bash plugins/spec-distill/tests/test_team_links_flow.sh`
- [ ] **Step 3: 고친다.**
  - `rules_copy.at` 은 글을 읽기 전에 그 커밋의 그 경로에 `why` 가 있으면 `At("읽지 못함", None)` 을 낸다. `roadmap_status` 는 함수 안에서 가져온다.
  - `_human_target` 은 쓸 과제의 커밋된 INTENT.md 도 묶일 파일과 같은 규칙으로 본다 — `Fail(1 if rs.gone(...) else 3, "커밋된 …")`.
  - `_confirm_intent` 는 두 문서가 모두 과제 폴더 안이면 팀 폴더(`parents[2]`)를 견주고, 다르면 `Fail(2)` 다. 사유에 두 경로를 싣는다.
  - `review-pack` 은 새 형식이면 PR 본문을 모으지 않고 상태 계산의 `handoffs` 를 줄마다 상태 · 준 에픽 · 받는 에픽 · 항목 · 이유로 적는다. 없으면 `넘긴 항목 없음` 한 줄이다. 상태 계산이 실패하면 지금처럼 사유를 적고 경고를 낸다. `README.txt` 의 그 줄도 형식에 맞게 적는다.
  - `integration-reviewer.md` 의 `<handoffs>` 설명에 「새 형식은 로드맵의 넘김 목록」 을 더한다.
- [ ] **Step 4:** Step 2 의 셋과 `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py` 가 통과한다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 링크인 규칙 · 과제 파일에 쓰지 않는다` · `fix(spec-distill): 새 형식의 통합 리뷰 묶음에 넘김 목록을 싣는다` · `fix(spec-distill): 다른 로드맵의 문서로 넘김을 확인하지 않는다`

---

### Task 5: 강제로 끊긴 뒤에도 만든 것만 지운다

**AC:** AC17

**Files:**
- Modify: `SD/scripts/roadmap_write.py`(`Txn.making` · `Txn.rollback`) · `SD/scripts/single_roadmap.py`(`_generate` · `_generate_team`)
- Test: `T/test_roadmap_write.py` · `T/test_single_roadmap.py`

**Interfaces:**
- Produces: `Txn.making(path, kind="file", must=True)` — `must=False` 면 기록하지 못해도 만든다
- Produces: `single_roadmap._with_journal(txn, body)` — 임시 폴더의 기록 파일을 만들어 `body(journal)` 을 거래로 돌리고, 실패하면 `_journaled(txn, journal)` 을 부른다. 두 `_generate*` 가 함께 쓴다

- [ ] **Step 1: 실패하는 테스트를 쓴다.**

  `test_roadmap_write.py` 의 `Transaction` 에 더한다. `self.file` 은 임시 폴더에 「옛 글」 로 만든 파일, `self.journal` 은 같은 폴더의 아직 없는 `journal.txt` 다.

```python
def test_rollback_journals_its_temp_file(self):
    txn = W.Txn(str(self.journal)); txn.write(self.file, "새 글")
    self.assertEqual(txn.rollback(), [])
    self.assertEqual(self.journal.read_text(encoding="utf-8").count(".roadmap_write."), 2)
    self.assertEqual(self.file.read_text(encoding="utf-8"), "옛 글")

def test_rollback_restores_when_the_journal_cannot_be_written(self):
    txn = W.Txn(str(self.journal)); txn.write(self.file, "새 글")
    txn.journal = str(self.journal.parent)          # 폴더라 쓸 수 없다
    self.assertEqual(txn.rollback(), [])
    self.assertEqual(self.file.read_text(encoding="utf-8"), "옛 글")
```

  `test_single_roadmap.py`: `hurt` · `killed_generator` 가 형식 인자를 받게 하고, 「생성기가 쓰는 도중 죽어도 남는 것이 없다」 와 「기록 줄이 잘려도」 를 `--layout` 없이도 돌린다. 그리고 `_writer` 를 바꿔 `E1.md` 를 남의 것으로 만든 뒤 `Stop` 을 내게 하면 그 파일이 남는다(옛 형식).
- [ ] **Step 2:** 실패를 본다.
  Run: `python3 -m unittest plugins/spec-distill/tests/test_roadmap_write.py` · `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py`
- [ ] **Step 3: 고친다.** `rollback` 은 `must=False` 로 기록하며 되돌린다. `_generate` 는 `roadmap.md` · `E1.md` 를 미리 `created` 에 넣는 줄을 지우고 `create` 에 `--journal` 을 준다.
- [ ] **Step 4:** Step 2 의 둘과 `bash plugins/spec-distill/tests/test_single_roadmap_team.sh` 가 통과한다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 생성이 강제로 끊겨도 만든 임시 파일을 지우고 남의 파일은 둔다`

---

### Task 6: 만들기 · 검사의 거절과 까닭

**AC:** AC17

**Files:**
- Modify: `SD/scripts/roadmap_write.py`(`git_top` · `cmd_create`) · `SD/scripts/team_check.py`(`run` · `check_tree`)
- Test: `T/test_team_write.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_team_write.sh` 의 「읽지 못한 까닭」 묶음 옆에 둔다. 권한 사례는 그 묶음처럼 root 면 건너뛴다.
  - 로드맵 폴더에 `CLAUDE.md` 가 있으면 `create --layout team` 이 `1` 이고, 사유에 그 경로가 있고, 새로 생긴 파일이 없다.
  - 팀 폴더가 `chmod 000` 이면 `job new` 가 `1` 이고 출력에 「내부 오류」 가 없고 「읽지 못했다」 가 있다.
  - `roadmap.md` 가 끊어진 링크면 `team_layout.py check` 가 `1` 이고 사유에 `roadmap.md` 와 「가리키는 파일이 없는 링크」 가 있다.
  - `roadmap.md` 를 읽을 수 없으면 `check` 가 `3` 이고 출력에 「로드맵에 없는 에픽 과제 폴더」 가 없다. 읽을 수 있고 정말 블록이 없는 에픽 폴더에는 지금처럼 나온다.
- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_team_write.sh` 로 실패를 본다.
- [ ] **Step 3: 고친다.**
  - `cmd_create` 는 새 형식일 때 `out_dir / team_layout.ROLE_DOC` 가 있으면 `Refused` 다. 다른 글을 쓰기 전이다.
  - `git_top` 은 폴더인지를 `team_check._folder` 로 보고, 까닭이 오면 `Refused("읽지 못했다: <경로> — <까닭>")` 이다.
  - `team_check.run` 은 `--roadmap` 의 마지막 성분은 링크를 풀지 않고 폴더까지만 푼다.
  - `check_tree` 는 로드맵을 읽어 블록을 얻었을 때만 「로드맵에 없는 에픽 과제 폴더」 를 낸다.
- [ ] **Step 4:** Step 2 의 파일과 `python3 -m unittest plugins/spec-distill/tests/test_roadmap_write.py` · `python3 -m unittest plugins/spec-distill/tests/test_team_layout.py` 가 통과한다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 팀 폴더를 만들거나 검사하지 못한 까닭을 사실대로 말한다`

---

### Task 7: 지시서의 글

**AC:** AC17

사용자 답이 이 계획의 「가」 와 다르면 Global Constraints 의 표대로 바꾼 뒤 시작한다.

**Files:**
- Modify: `SD/references/conducting-team.md` · `SD/references/team-files.md` · `SD/scripts/team_write.py`(`render_team_roadmap`)
- Test: `T/test_walk_docs.py`(AC5 락만) · `T/test_team_write.sh`(있는 것)

- [ ] **Step 1:** `conducting-team.md` 의 「검수 묶음 보내기」 글머리를 이 글로 바꾼다(11-RC1 · 11-RC2 · 셸 없는 길 · `--plan`).

> - **검수 묶음.** 받음 줄을 적은 뒤 걸음 보기의 「지금 걸음」 에 「검수」 가 있고 이 시도의 검수 결과 파일이 아직 없으면 `start_bundle.py --stage review --plan <n>` 을 `--role` 없이 돌린다. 설계 없는 흐름이면 `--plan` 을 뺀다. 받음 줄을 적기 전에는 다음 걸음이 「검수」 로 나와도 돌리지 않는다 — 구현이 끝나지 않았을 때도 그렇게 나온다. 이 묶음은 리더가 검수 결과 파일을 쓸 때 쓴다. 셸이 없는 리뷰어에게 줄 때는 출력을 임시 파일로 받아 그 경로를 넘긴다(`team-files.md` 「시작 묶음」 절의 「건네는 두 길」). 통합 리뷰어는 아래 머지 준비 담당자가 부른다.

- [ ] **Step 2:** 그 앞에 단순 작업의 글머리를 더한다.

> - **로드맵 안의 단순 작업.** 에픽에 들지 않고 설계 없이 할 수 있는 작은 일을 사용자가 이 로드맵에서 하자고 하면 단순 작업으로 받는다. 방향 확인을 받은 뒤 기본 브랜치에서 작업 브랜치와 worktree 를 만들고, 그 worktree 에서 `roadmap_write.py job new` 에 사용자가 한 말을 표준 입력으로 준다(꼴과 거절 조건은 `team-files.md` 의 「단순 작업(`job new`)」). 만든 과제 폴더를 커밋 · push 하고 `흐름 승인` 줄을 적은 뒤 걸음 보기로 이어 간다. 로드맵이 없는 일은 에픽 하나짜리 로드맵이 받는다.

- [ ] **Step 3:** `team-files.md` 의 「본문과 판」 글머리에 이 문장을 더한다: 「기록 절은 다음 `## ` 제목에서 끝난다. 그 사이의 `# ` 제목과 그 아래 글도 기록 절이라, 고쳐도 승인과 받은 결과가 낡지 않는다.」 동작은 바꾸지 않는다.
- [ ] **Step 4:** `render_team_roadmap` 이 로드맵 틀의 두 문장도 바꾼다. 틀은 고치지 않고, 바꿀 글이 틀에 한 번 나오는지 보는 지금 검사에 둘을 더한다.
  - 「사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 …」 → 「사람 몫(방향 확인 · 설계 대화와 승인 · 계획 확인 · 구현 중 물음 · PR 전 확인)은 …」
  - 「리더 없이 진행하려면 리더를 부르지 않은 채 …」 문장 → 「이 형식의 승인 줄은 리더 세션의 기록에서만 생긴다. 손 절차(`references/conducting-manual.md`)는 옛 형식의 절차다.」 바꾸기 전에 손 절차로 새 형식의 승인 줄을 적을 길이 정말 없는지 코드에서 확인한다. 있으면 이 문장은 두고 결과에 적는다.
  - 에픽 넘김 줄(`epic-handoff.md` 의 team 형식 줄)은 명령 · 자리 · 표 이름이 지금 형식과 맞는지 한 구절씩 견준다. 틀린 구절만 고치고, 없으면 없다고 결과에 적는다. 고쳤으면 설계의 `## Files to Modify` 와 로드맵의 경로 예약에 그 파일을 더한다.
- [ ] **Step 5:** AC5 락을 좁힌다. `unconditioned` 는 그 줄에서 `conducting-team.md` 가 나오기 **앞**에 「team 형식」 이나 「layout: team」 이 있을 때만 받는다. 양성 대조를 하나 더한다 — 「`conducting-team.md` 를 읽는다(team 형식이 아니어도)」 줄을 잡는다. 지금 글의 줄은 모두 지나는 것을 확인했다.
- [ ] **Step 6:** 통과를 본다.
  Run: `python3 -m unittest plugins/spec-distill/tests/test_walk_docs.py` · `bash plugins/spec-distill/tests/test_team_write.sh`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_team_docs.py` · `bash plugins/spec-distill/tests/test_conducting_loop.sh`
- [ ] **Step 7: 커밋** — `docs(spec-distill): 새 형식의 검수 걸음과 단순 작업을 실제 걸음에 맞춰 적는다`

---

### Task 8: 고치지 않는 이유 · 넘김 확인 · CHANGELOG

**AC:** AC17

AC17 은 이유가 설계문서에 있어야 한다고 정한다. 사용자가 AC17 의 글을 바꾸면 적는 자리도 그 글을 따른다.

**Files:**
- Modify: `docs/superpowers/specs/2026-12-25-team-layout-default-design.md`(§9 끝의 처분 표 · `## 지휘 기록` 의 넘김 확인 줄) · `SD/CHANGELOG.md`

- [ ] **Step 1:** §9 끝에 「처분」 표를 더한다. 항목마다 한 행이고, 고친 것은 커밋을, 고치지 않은 것은 아래 이유를 적는다. 한 일이 계획과 달라졌으면 한 일대로 적는다.

| 고치지 않는 것 | 이유 |
|---|---|
| 에픽을 안 한 로드맵의 `DONE` | 이 명령은 남은 넘김만 센다. 끝내기 걸음은 에픽이 모두 머지된 뒤에만 이것을 부른다 |
| 기록 절 뒤의 `# ` 제목 | 본문의 범위를 바꾸면 이미 받은 승인의 판이 달라져 다시 승인받아야 한다. 한계를 형식 정본에 적었다 |
| macOS 에서만 열리는 링크 | git 과 다른 OS 에서는 실제로 없는 파일이다. 어느 쪽이든 읽지 않고 멈추므로 할 일이 같다 |
| 첫 승인 커밋에 섞인 말 | 승인과 그 뒤의 말을 한 커밋에 넣었을 때만 생긴다. 막으려면 승인과 표를 함께 커밋하는 보통의 흐름까지 「가리지 못함」 이 된다 |
| 옛 형식으로 다시 할 때 남는 파일 | 옛 형식은 그 파일을 읽지 않아 해가 없다. 거절하면 지금 되는 길이 막힌다 |
| `Git.link` 의 빈 글과 `None` | 밖에서 부르는 두 자리는 서로 다른 답이 필요하고, 읽지 못한 사실은 이미 failures 에 남는다 |
| 링크인 `REVIEW.md` | 전의 0 은 검수 기준 자리에 경로 글을 실은 것이었다. 멈추고 까닭을 말하는 쪽이 맞다 |

- [ ] **Step 2:** 넘김 확인 줄을 `conductor_ledger.py handoff-confirm` 으로 적는다. `--item` 은 준 표의 글자 그대로이고 `--basis` 는 고친 커밋이나 PR 이다.
  - E2 설계의 「재분해 절차가 `update` 의 종료 코드 4 …」 행과 「team 지시서 — 검수 묶음 불릿의 `--plan` …」 행
  - E4 설계의 「계획 2 리뷰 잔여의 틀린 오류 이유 …」 행 — Task 1 에서 정비 E7 의 머지를 확인했을 때만
  - E4 설계의 「새 형식을 `create` 의 기본으로 켜기 …」 행은 적지 않는다. `job new` 의 글만 끝났고 나머지는 계획 3 의 일이다.
- [ ] **Step 3:** `CHANGELOG.md` 의 `## [Unreleased]` 에 사용자가 겪는 것으로 적는다. 산출물이 링크면 결과 대조가 거절한다는 것을 `### Changed` 에 따로 적는다.
- [ ] **Step 4:** 처분 표의 행 수가 위 「항목과 과제」 표와 맞는지 센다. 그다음 `python3 "$SD"/scripts/check_bundle_coverage.py --plan docs/superpowers/specs/2026-12-25-team-layout-default-design.md docs/superpowers/plans/2027-01-03-team-layout-fixes.md --acs "AC17"` 을 돌린다. 여기의 `SD` 는 설치된 spec-distill 플러그인 폴더다.
- [ ] **Step 5:** `git diff origin/main -- plugins/spec-distill/scripts` 에서 `--layout` 의 기본값이 바뀌지 않은 것을 확인한다.
- [ ] **Step 6: 커밋** — `docs(spec-distill): 계획 2 의 처분과 넘김 확인을 적는다`
