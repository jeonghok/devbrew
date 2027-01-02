# 지휘 정비 PR 2 — 남은 버그 · 글 · 안 쓰는 코드 · 테스트 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지휘 스크립트가 틀린 말을 하거나 파일을 말없이 지우는 남은 버그를 고치고, 낡은 글 · 부르는 곳 없는 코드 · 지킬 것 없는 테스트를 걷는다.

**Architecture:** 고침은 지금 있는 함수 안에서 한다. 새 모듈은 없다. 과제는 두 묶음이다. **앞 묶음**(Task 1 – 13 과, 2026-12-26 에 리더가 더한 Task 25)은 `feature/team-layout-default`(아래 「t4c」)가 고치는 파일을 건드리지 않아 그것만으로 PR 하나가 선다. **뒤 묶음**(Task 14 – 24)은 t4c 와 같은 파일을 고친다. 뒤 묶음을 바로 할지 t4c 의 머지를 기다릴지는 사용자가 정한다.

**Tech Stack:** Python 3.9 표준 라이브러리 · bash 3.2 · git · `unittest` 와 셸 테스트(`shared/tests/assert.sh`)

**Spec:** `docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md`. 범위는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md`(처분표)의 「PR 2」 행과, 리더가 더한 열여섯 항목이다. 둘 다 구현이 고치지 않는다. 틀린 것을 찾으면 결과 파일에 적는다. 예외는 설계의 `## 미룸` 표에 행을 더하는 일(Task 13 · 24)이다.

## Global Constraints

- `SD` 는 `plugins/spec-distill`, `T` 는 `plugins/spec-distill/tests` 다. 명령은 이 worktree 의 뿌리에서 돌린다. 브랜치는 `feature/stale-conducting-cleanup` 이다.
- 이 계획의 줄 번호는 2026-12-26 의 `e1d6b9a6e` 것이다. 고치기 전에 함수 이름이나 글로 다시 찾는다.
- 테스트를 만지기 전에 `docs/testing.md`, `plugins/` 아래를 만지기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 버그는 고치기 전에 재현한다. 과제의 첫 테스트가 그 재현이다. 재현은 임시 폴더의 시험 레포에서만 한다. 재현되지 않으면 고치지 않고 까닭을 결과 파일에 적는다.
- **테스트를 지우거나 합치거나 줄이는 일은 아래 「지우기 표」 의 승인을 받은 뒤에만 한다.** 표에 없는 테스트를 지워야 하면 멈춰 물음 파일로 알린다. 고친 동작 때문에 기대값이 바뀌는 것은 지우기가 아니다. 바꾼 줄을 결과 파일에 적는다.
- 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 테스트를 새로 더하지 않는다. 이 계획에 적은 알림 글은 예다. 사실과 할 일이 들어 있으면 된다. 테스트는 종료 코드 · 파일 · 경로 · 해시를 본다.
- 출력에는 확인한 사실만 쓴다. 보안 확인은 남긴다.
- `plugin.json` 의 판은 올리지 않는다. 바뀌는 플러그인의 `CHANGELOG.md` `## [Unreleased]` 에만 적는다. `shared/settings/` · `shared/workspace/` 는 quality-gates 도 링크로 싣는지 `git ls-files -s plugins/quality-gates | grep ^120000` 로 보고, 실으면 두 플러그인에 다 적는다.
- 다른 테스트로 옮기지 못하고 사라지는 확인은 `docs/removed-tests.md` 의 파일 끝에 적는다.
- `"python3"` 리터럴 금지 · 파일을 열 때 `encoding` 명시 · Python 3.9 문법만 · 새 실행 파일은 100755.
- 로드맵 · 이슈 · push · PR · 머지는 리더와 사용자의 몫이다.
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩, 1분 부하가 25 아래일 때 시작한다. 앞에 `TMPDIR=<레포 밖의 임시 폴더>` 를 둔다. 레포 안의 `TMPDIR` 에서는 몇 칸이 거짓으로 실패한다.
- 전체 스위트는 구현 중에 돌리지 않는다. 머지 전에 리더가 한 번 돌린다. 꼭 돌려야 하면 이 꼴로만 돌린다: `python3 "<spec-distill 플러그인 폴더>"/scripts/suite_lock.py run --lock <본 checkout>/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <담당자> --wait 1800 -- bash -c '<스위트 명령>'`
- 금지: 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 커밋은 pathspec 으로 한다.
- 커밋 글: 한국어 Conventional Commits, `Spec: docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md` 줄, 그 아래 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`. 과제의 커밋 걸음은 제목만 적는다.
- 하위 agent 에게 보내는 글에는 위 스위트 줄 · 금지 줄과 `리더 모델: Opus 5.6` 을 그대로 싣는다. 띄울 때마다 `python3 "<spec-distill 플러그인 폴더>"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 로 읽은 model · effort 를 함께 싣는다. skill 의 cheapest · fast · cheap 은 standard, standard · mid-tier 는 strong, most capable 은 top 으로 읽는다. light 는 사람이 말한 일에만 쓴다. 읽지 못하면 두 칸을 빼고 사유 줄을 보인다.

## Review Focus

- 무시된 파일의 이름이 한글이거나 빈칸이 있다, 또는 중첩 worktree 안에 있다 → 읽을 수 있는 이름으로, 어느 worktree 의 것인지와 함께 보여야 한다. Task 2
- 사용자가 지적을 남기기로 했는데 그 사이 코드도 바뀌었다 → 재리뷰 없이 관문이 열리면 안 된다. Task 3
- 리베이스해서 「고친 커밋」 의 해시가 옛것이 됐다 → `record` 가 거절해도 새 해시를 적으면 이어 갈 수 있어야 한다. Task 3
- 한 기계 상태에 옛 절과 네 칸 PR 줄이 함께 있다 → 안내대로 하나씩 고치면 끝나야 한다. 안내가 되돌이를 만들면 안 된다. Task 19
- 여러 에픽에 걸쳐 `drop` 이 멈췄는데, 걸친 줄 가운데 하나가 다른 세션의 것이다 → 어느 에픽의 줄인지 보이고 아무것도 지우지 않아야 한다. Task 15

## 파일과 겹침

Task 2 – 7 은 고치는 스크립트가 서로 겹치지 않아 차례를 바꿔도 된다. 함께 여는 파일은 `CHANGELOG.md` 와 `test_conductor_ledger.py`(Task 2 · 4)뿐이다. `merge_prep.py` 는 Task 8 · 9 · 10 이 차례로 고친다. Task 11 · 12 는 앞 과제가 고친 파일을 다시 열므로 맨 뒤에 한다.

| 묶음 | 파일 | 과제 |
|---|---|---|
| 앞 | `shared/workspace/reclaim.py` · `SD/scripts/conductor_ledger.py`(정리 확인 두 함수와 import 만) | 2 |
| 앞 | `SD/scripts/qg_review_state.py` | 3 · 12 |
| 앞 | `SD/scripts/leader_seat.py` · `conductor_branch.py` | 4 · 12 |
| 앞 | `SD/scripts/conductor_status.py` · `conductor_sync.py` | 5 · 10 · 12 |
| 앞 | `SD/scripts/review_intents.py` · `control_plane.py` | 6 · 12 |
| 앞 | `SD/scripts/merge_check.py` · `owner_record.py` | 7 · 12 |
| 앞 | `SD/scripts/team_rules.py` · `gh_repo.py` · `merge_prep.py` · `shared/settings/repo_defaults.py` · `plugins/quality-gates/scripts/gh-repo.sh` | 8 · 9 · 12 |
| 앞 | `SD/scripts/merge_prep.py` · `workflow_superpowers.py` · `lookout_epics.py` | 9 |
| 앞 | `conducting-step-3.md` · `conductor-remote.md` · `merge-prep.md` · epic-conductor `SKILL.md` · `integration-reviewer.md` | 10 |
| 뒤 | `conductor_ledger.py` · `roadmap_status.py` · `check_bundle_coverage.py` · `job_results.py` · `user_words.py` · `team_check.py` · `roadmap_model.py` · `team_layout.py` | 15 – 19 · 22 |
| 뒤 | 걸음 지시서 · `conductor-dispatch.md` · `redecompose.md` · `team-files.md` · `roadmap-ontology.md` · `qg-review.md` | 20 · 21 |

뒤 묶음의 행마다 t4c 와 어떻게 겹치는지다. 「같은 줄」 만 손으로 풀어야 하고, 「다른 줄」 은 git 이 합친다. t4c 는 `a4bb80121` 까지 봤고, 아직 올라오지 않은 과제는 그쪽 계획으로 봤다.

| 뒤 묶음의 행 | t4c 가 고치는 자리 | 겹침 |
|---|---|---|
| `conductor_ledger.py` 자원 정리(1244 – 1345) · `drop`(1171) · `_heads`(255) | 35 · 60 · 286 – 289 · 742 – 753 · 1048 · 2312 · 2364 · 3049 | 다른 줄. 그쪽이 새로 내는 `drop … --where 글=<글>` 명령은 우리가 여러 에픽에서 멈추게 하면 `--where 에픽=` 이 더 필요하다 |
| `roadmap_status.py` `is_ancestor`(157) · 머리말(17 – 28) · 설명 | 29 · 49 · 92 · 95 · 350 – 359 · 1246 뒤 | 다른 줄. 머리말은 바로 옆이다 |
| `check_bundle_coverage.py` `_outside_fences`(224) · `deferred_rows` · `origin_rows` | 10 · 48 · 726 – 815 · 985 · 989 | 다른 줄 |
| `roadmap_model.py` 206 · 239 · 283 · 298 · 714 – 766 | 668 · 674 · 689 · 888 | 다른 줄 |
| `team_layout.py` `inbox`(240) | 197 뒤 | 다른 줄 |
| `job_results.py` `_ac_check`(132) · `failed_streak`(346) | 그쪽 과제 9 의 `main` | 다른 줄 |
| `user_words.py` `_unpend` 를 부르는 두 자리 · `collect` | 그쪽 과제 5 의 `said` · `table` | 다른 줄 |
| `team_check.py` `_toplevel`(443) | 270, 그쪽 과제 9 | 다른 줄 |
| `redecompose.md` 46 · 85(칸 수) | 그쪽 과제 4 의 표와 「5. 적용」 | **같은 줄** |
| `redecompose.md` 3 · 24 · 116 | 같은 과제 | 다른 줄 |
| `conducting-step-6.md` 12 · 13(넘김 확인) | 그쪽 과제 8 이 두 줄을 합친다 | **같은 줄**. Task 23 |
| `conducting-step-6.md` 4 · 14, step-1 · 4 · 5, `conducting-manual.md`, `conducting.md` | 그쪽 과제 8 의 다른 문단 | 같은 파일의 다른 줄. `conducting-manual.md` 는 우리가 크게 줄여 가깝다 |
| `conductor-dispatch.md` 214 · 216(team 틀) | 그쪽 과제 6 이 같은 펜스에 문장을 더한다 | 이웃한 줄. 충돌이 날 수 있다 |
| `conducting-team.md` 3 · 5 · 29 · 33 | 그쪽 과제 6 의 다른 절 | 다른 줄 |
| `team-files.md` 566 · 사유 목록 · 824 | 93 · 445 · 448, 그쪽 과제 5 · 8 · 9 | 다른 줄 |
| `roadmap-ontology.md` 39 · `qg-review.md` 7 · 88 · 95 · 132 · 316 | 그쪽 과제 8 의 다른 줄 | 다른 줄 |

t4c 밖의 겹침이다. 모두 읽기만 하고 봤다. 뒤에 머지하는 쪽이 합친다.

| 브랜치 | 겹치는 파일 |
|---|---|
| `fix/plan-relative-paths`(PR 없음) | `conducting-step-3.md` · `conducting-manual.md` · `conductor-dispatch.md` · `redecompose.md` · `epic-handoff.md` · `brief-handoff.md` · `test_walk_docs.py` |
| `feature/herdr-required-entry`(PR 없음) | `gh_repo.py` · `conducting-step-3.md` 8행 · `conducting-manual.md` 6 · 11 – 15행 · `conductor-dispatch.md` 19행 · `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_gh_repo.py` |
| `feature/lookout-roadmap-views`(PR 없음) | `control_plane.py` · `gh_repo.py` · `lookout_epics.py` · `roadmap_status.py` 103 – 168행(우리 157행과 이웃) · `test_roadmap_status.sh` · `test_gh_repo.py` |
| `feature/stale-shared-engine-text`(E5) | 두 `CHANGELOG.md` · `docs/removed-tests.md` · `qg-review.md` 의 「스위트 잠금」 · `suite_lock.py` |
| `feature/stale-front-stage`(E6) | `integration-reviewer.md` 의 소개 |
| #573 `fix/codex-root-checks` · #574 `feature/false-failing-tests-e1` | 두 `CHANGELOG.md` · `test_control_plane.sh` · `test_reclaim.py` |

- `integration-reviewer.md` 의 소개 7 – 8행은 E6 이 고치고, 우리는 예시의 부르는 쪽(11행)만 고친다. E6 이 먼저 머지되지 않으면 「(Law 2 frontmatter scoping)」 을 우리가 뺀다.
- `test_agent_color.sh`(36-RC16 의 셋째)는 E4 둘째 PR 이 고친다. 여기서는 하지 않는다.
- `suite_lock.py` 가 읽지 못한 주인 기록을 「없다」 고 내는 것은 E5 의 PR #576 에도 남아 있다. #576 이 받지 않아 앞 묶음이 받는다(리더, 2026-12-26). #576 이 머지된 뒤 Task 25 에서 고친다. `qg-review.md` 는 t4c 도 다른 줄을 고친다.

## AC 의 몫

| AC | 앞 묶음 | 뒤 묶음 |
|---|---|---|
| AC1 – AC7 · AC17 | 없음. PR #566 이 했다 | 없음 |
| AC8 | 무시된 파일(Task 2) | 풀린 잠금 · 하지 못한 생존 확인(Task 15) |
| AC9 | — | Task 15 |
| AC10 | — | Task 16 |
| AC11 | Task 7 | — |
| AC12 | 일곱 자리(Task 9) | 다섯 자리(Task 18) |
| AC13 · AC19 | — | Task 17 |
| AC14 | 앞 묶음의 글(Task 10) | Task 20 · 21 |
| AC15 | 표의 앞(F) 행(Task 12) | 표의 뒤(B) 행(Task 22) |
| AC16 | 앞 묶음에 든 행(Task 13) | 나머지(Task 24). PR 번호는 PR 이 열린 뒤 리더가 적는다 |
| AC18 | 편지 절(Task 12) | 나머지(Task 19) |
| AC20 | Task 6 | — |

`check_bundle_coverage.py --plan` 이 AC1 – AC7 · AC17 을 빠졌다고 하면 이 표대로다.

## 리더가 더한 열여섯 항목

| 번호 | 처분 | 어디 |
|---|---|---|
| 1 `.env` | 받음 | Task 2, 지시서의 글은 Task 20 |
| 2 `suite_lock` | 받음(E5 에 넘겼다가 2026-12-26 에 다시 받음) | Task 25 |
| 3 · 4 · 5 `qg_review_state` | 받음 | Task 3 |
| 6 `drop` · `add` | 받음. `add` 는 같은 줄을 한 번 더 적지 않게 막을 뿐 남의 줄을 지우지 않아 두고, 재현에서 다르면 알린다 | Task 15 |
| 7 앞 8자 | 받음 | Task 4 |
| 8 `user_words` | 받음 | Task 16 |
| 9 `team_check` | 받음 | Task 16 |
| 10 미룸 행 | 자기 행 셋은 받음(Task 4 · 5 · 16). `conductor_status` 의 판 말과 `gh_repo` 의 주의는 받음(Task 5 · 8). `--sync` 안내는 `docs/git-workflow/pr-process.md` 52 · 59행에 이미 있다. 지시서는 「레포의 절차」 를 가리키게 한다(Task 20) | |
| 11 `merge_prep` 의 기본 브랜치 | 받음 | Task 8 |
| 12 45-RC3 · 45-RC4 | 넘김 — t4c 가 이미 올렸다. 48-RC7 은 Task 23 | |
| 13 `pending_team` | 받음 | Task 4 |
| 14 `rules_copy.py` 의 두 목록 | 받음 | Task 11 |
| 15 #566 의 제안 | `leader_seat` 671 · 676 · 677 · 680 과 테스트 6504 는 받음(Task 4). `leader_seat` 268(두 글의 차례) · 678(까닭을 가리지 않고 `None`) · `conductor_branch` 860 · `conductor_ledger` 170 은 받지 않음 — 리뷰도 「지금 그런 경로는 없다」 고 했거나 읽기 좋게만 하는 고침이라 동작이 나아지지 않는다 | |
| 16 두 에픽이 고치는 파일 | 정함 | 위 「파일과 겹침」 |

## 설계에 없어 이 계획이 정한 것

사용자가 계획을 볼 때 함께 본다.

1. **남긴 지적과 그 뒤의 커밋(Task 3).** 남기기로 답한 뒤 닫는 사유는 그 사이 커밋이 무엇을 바꿨는지로 가른다. 바뀐 파일이 모두 설계문서 · 계획 폴더, 그 로드맵 폴더, `CHANGELOG.md`, `README.md` 이면 「사용자가 남김」 으로 닫는다. 하나라도 그 밖이면 지금처럼 재리뷰로 이어지고, 어느 커밋 때문인지 보인다. #567 의 커밋 둘은 `secret-scan.py` 도 고쳤으므로 그때와 같은 일이 다시 나면 재리뷰는 그대로 열린다. 달라지는 것은 까닭이 보인다는 것이다.
2. **`record` 의 자리(Task 3).** 「고친 커밋」 이 레포에는 있는데 지금 자리의 HEAD 에 닿지 않으면, 적을 것을 주고 부르면 멈추고, 아무것도 주지 않고 부를 때만 되돌린다(사용자 답 2026-12-27, 「라」). 다른 폴더에서 답을 적다가 기록이 지워지는 일이 없어진다. 리베이스 뒤에는 빈 명령을 한 번 불러 되돌리고 새 커밋을 적는다. 다른 폴더에서 빈 명령을 부르면 여전히 되돌려진다. 새로 적는 해시가 지금 자리에 없으면 멈추는 것은 그대로다. 멈출 때의 오류는 무엇이 어긋났는지와 이어 가는 법(자리 확인 · 리베이스했으면 입력 없이 한 번)을 사실대로 말한다.
3. **내 커밋 가리기(Task 4).** 커밋 글의 꼴은 바꾸지 않는다. 이 프로세스가 만든 커밋의 해시를 기억해 견준다.

---

# 앞 묶음

### Task 1: 다시 확인

**Files:** 고치지 않는다.

- [ ] **Step 1: 기준이 바뀌었는지 본다**

Run: `git fetch origin main && git log --oneline e1d6b9a6e..origin/main -- plugins shared docs/testing.md docs/plugin-authoring.md && git status --short`
Expected: 2026-12-26 에는 비어 있었다. 줄이 있으면 이 계획이 고치는 파일을 건드렸는지 본다.

- [ ] **Step 2: 근거 자리가 그대로인지 연다**

`reclaim.dirty_lines` 가 `--ignored` 없이 `git status` 를 부르는가 · `qg_review_state.close_if_ready` 가 `base_commits` 만 보고 「재리뷰로 이어짐」 을 고르는가 · `leader_seat.pending_left` 가 `session[:8]` 로 `--grep` 하는가 · `review_intents._base` 가 `log --diff-filter=A` 를 쓰는가 · `merge_check.drop_copy` 가 `rmtree` 뒤 폴더를 다시 보지 않는가. 하나라도 다르면 멈춰 보고한다.

- [ ] **Step 3: 겹치는 브랜치를 다시 본다**

Run: `gh pr list --state open --json number,headRefName` 와, 위 겹침 표의 브랜치마다 `git diff --name-only origin/main...<브랜치>`(읽기만)
Expected: 표와 같다. 앞 묶음의 파일을 새로 고치는 열린 PR 이 있으면 리더에게 알린다.

### Task 2: 지우기 전에 무시된 파일을 보인다 (#457 · AC8)

파일을 잃을 수 있는 버그라 첫 고침이다. `conductor_ledger.py` 를 고치는 앞 묶음의 유일한 과제다.

**Files:**
- Modify: `shared/workspace/reclaim.py`(`dirty_lines` 옆) · `SD/scripts/conductor_ledger.py`(import 80 – 82, `c_cleanup_check` 1257, `_remove_user_worktree` 1298)
- Test: `shared/tests/test_reclaim.py` · `T/test_conductor_ledger.py`

**Interfaces:**
- Produces: `reclaim.ignored_lines(path: Path) -> list` — `git -c core.quotePath=false status --porcelain --untracked-files=normal --ignored` 의 `!! ` 줄마다 `무시된 파일: <폴더나 파일>`. git 이 실패하면 예외 없이 `무시된 파일을 확인하지 못했다(<경로>): <사유>` 한 줄. Task 15 가 같은 자리를 이어 고친다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_reclaim.py` — `test_ignored_files_are_listed_by_folder`: `.gitignore` 에 `*.env` · `node_modules/`, 파일 `.env` · `비밀 값.env` · `node_modules/a` · `node_modules/b`.

```python
self.assertEqual(sorted(reclaim.ignored_lines(w)),
                 sorted(["무시된 파일: .env", "무시된 파일: 비밀 값.env", "무시된 파일: node_modules/"]))
self.assertEqual(reclaim.dirty_lines(w), [])          # 섞으면 지우기가 막힌다
```

git 은 빈칸이 든 이름을 따옴표로 감싸 낼 수 있다. 따옴표를 벗겨 보인다. `test_ignored_files_unread_is_said`: git 레포가 아닌 폴더 → 예외 없이 `확인하지 못했다` 가 든 한 줄.

`test_conductor_ledger.py`:
- `test_cleanup_check_shows_ignored_files_and_does_not_call_it_clean`: 종료 코드 0, 출력에 `.env`, 「깨끗하다」 없음. 양의 짝: 무시된 파일이 없으면 0 이고 「깨끗하다」 가 있다.
- `test_cleanup_shows_ignored_files_before_removing`: `cleanup --path` 가 0, 폴더가 없어짐, 출력에 `.env`.
- `test_ignored_files_of_a_nested_worktree_name_that_worktree`: 중첩 worktree 의 `.env` 줄에 그 worktree 경로가 있다.

- [ ] **Step 2: 실패를 본다**

Run: `python3 shared/tests/test_reclaim.py` 와 `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py -k ignored`
Expected: FAIL — `ignored_lines` 가 없다 · 「깨끗하다」 가 나온다.

- [ ] **Step 3: 고친다**

`ignored_lines` 를 더하고, 두 함수가 `_plan_and_held` 가 낸 plan 의 worktree 마다 부른다. 바깥 worktree 가 아니면 줄 앞에 그 경로를 붙인다. `c_cleanup_check` 는 막는 줄이 없고 무시된 줄이 있으면 「깨끗하다」 대신 바뀐 파일은 없고 위 파일은 지우면 함께 없어진다는 사실을 낸다. 종료 코드와 지우기는 그대로다. `cleanup-epic` 도 `_remove_user_worktree` 를 지나는지 확인한다.

- [ ] **Step 4: 통과를 본다**

Run: `python3 shared/tests/test_reclaim.py` · `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py` · `bash plugins/quality-gates/tests/test_qg_worktree_helper.sh`
Expected: PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 작업 폴더를 지우기 전에 git 이 무시한 파일을 보인다`

### Task 3: qg 리뷰 상태의 틀린 말 셋

**Files:**
- Modify: `SD/scripts/qg_review_state.py`(`GitState` 169 · `revert_unreachable` 654 · `close_if_ready` 677 · `_e_r1e` 1194 · `_e_r7b` · `_e_r7c` 1241 · `c_record` 1415)
- Test: `T/test_qg_review_state.py`

**Interfaces:**
- Produces: `GitState.records_only -> bool`(cached) — `base_commits` 가 비지 않고, 그 커밋들이 바꾼 경로가 모두 기록 파일이면 참. 기록 파일은 레포 설정의 `specs_dir` · `plans_dir` 아래, 그 로드맵의 폴더 아래, 이름이 `CHANGELOG.md` 나 `README.md` 인 것이다. `GitState(..., record_dirs: Sequence[str] = ())` 로 폴더를 받는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `test_next_without_alive_does_not_claim_the_worker_ended`: 단계 「보냄」 에서 `--alive` 없이 `next` → 할 일은 지금처럼 「돌아옴」, 줄에 담당자 이름과 `--alive` 가 있다. 이름을 `--alive` 로 주면 「기다린다」(양의 짝, 이미 있는 테스트면 그것을 가리킨다). 「돌려보냄」 뒤의 R7b · R7c 도 같은 케이스로.
- `test_record_refuses_when_the_fix_commit_is_not_in_this_checkout`: 고친 커밋이 다른 브랜치에만 있는 자리에서 `record` → `RC_REFUSED`, 상태 파일 바이트가 그대로, 출력에 그 해시와 지금 HEAD.
- `test_record_accepts_the_new_hash_after_a_rebase`: 위에서 거절된 뒤 같은 지적에 새 해시를 적으면 0.
- `test_unknown_hash_is_still_reverted`: 레포에 없는 해시는 지금처럼 「처리 없음」 으로 되돌리고 알린다.
- `test_left_findings_close_when_only_records_changed`: 막는 지적이 모두 `USER_LEFT`, 그 사이 커밋이 설계문서 폴더와 `CHANGELOG.md` 만 바꿈 → 「사용자가 남김」, `gate_reasons() == []`.
- `test_left_findings_still_recheck_when_code_changed`: 같은 상태에서 커밋이 `.py` 도 바꿈 → 「재리뷰로 이어짐」, 관문 까닭 7, 출력에 그 커밋의 앞 여덟 자.
- `test_a_fixed_finding_always_rechecks`: 하나라도 `고친 커밋` 이면 기록만 바뀌었어도 「재리뷰로 이어짐」.

- [ ] **Step 2: 실패를 본다**

Run: `python3 plugins/spec-distill/tests/test_qg_review_state.py`
Expected: 새 케이스만 FAIL. 이미 있는 「7 — 「사용자가 남김」 뿐인데 기준 커밋으로 재리뷰로 이어짐」 은 통과한 채다.

- [ ] **Step 3: 고친다**

`close_if_ready` 는 「모든 막는 지적이 `USER_LEFT` 이고 `records_only`」 일 때만 `base_commits` 갈래를 건너뛴다. 입력을 주고 부른 `record` 는 해시가 레포에 있고(`cat-file -e`) HEAD 의 조상이 아니면 되돌리지 않고 `Stop(RC_REFUSED, …)` 를 낸다. 입력 없이 부르면 「처리 없음」 으로 되돌린다(정한 것 2번). 이 확인은 받은 입력을 적용한 뒤, 파일을 쓰기 전에 한다. 거절 글은 `--repo` 자리를 확인하거나 리베이스했으면 새 해시를 적으라고 한다. 이미 있는 「범위 밖 커밋」 케이스가 다른 브랜치의 커밋을 써서 깨지면 기대값을 바꾸지 말고 멈춰 알린다.

- [ ] **Step 4: 통과를 본다**

Run: `python3 plugins/spec-distill/tests/test_qg_review_state.py` · `test_qg_review_state_sweep.py` · `test_qg_review_state_walk.py` · `bash plugins/spec-distill/tests/test_qg_review_state_locks.sh`
Expected: PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): qg 리뷰 상태가 끝나지 않은 담당자와 다른 자리의 커밋을 틀리게 적지 않는다`

### Task 4: 리더 자리의 남은 버그

**Files:**
- Modify: `SD/scripts/conductor_branch.py`(`_build_commit`, 588행 근처) · `SD/scripts/leader_seat.py`(`pending_left` 669 · `pending_team` 496 · `confirm --confirmed` 의 `씀` 줄 지우기)
- Test: `T/test_leader_seat.py` · `T/test_conductor_ledger.py`

**Interfaces:**
- Produces: `conductor_branch.made_here() -> frozenset` — 이 프로세스의 `_build_commit` 이 만든 커밋 해시. `_build_commit` 이 `commit-tree` 를 부르는 유일한 자리다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `test_pending_left_does_not_take_a_session_with_the_same_first_eight_as_mine`: 앞 8자가 같은 다른 세션이 같은 글의 대기 줄을 더한 커밋이 `since` 뒤에 있다 → `None`.
- `test_pending_left_does_not_take_a_quoted_message_as_mine`: 본문에 이 세션의 커밋 문구를 한 줄 인용한 커밋 → `None`.
- `test_pending_left_is_unknown_when_the_tip_moved_back`: `since` 가 지금 끝의 조상이 아니다 → `None`.
- `test_pending_left_is_unknown_when_the_file_is_unreadable`: 대기 줄 파일을 읽지 못한다 → `None`(680행의 조건을 지워도 지금은 아무 테스트도 모른다).
- 양의 짝: 내 커밋만 있으면 남은 수를 낸다(이미 있는 테스트를 가리킨다).
- `test_confirm_keeps_a_wrote_row_added_after_reading`: `confirm --confirmed` 가 상태를 읽은 뒤 잠그기 전에 더해진 `씀` 줄이 남는다. 읽기와 잠그기 사이는 테스트가 함수를 감싸 줄을 더해 만든다.
- `test_conductor_ledger.py` 6504행 둘레: 아무것도 바뀌지 않은 채 실패했을 때 다시 돌리라는 안내가 남는지 보는 경우 하나.

- [ ] **Step 2: 실패를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k pending_left -k confirm_keeps`
Expected: 새 케이스 FAIL

- [ ] **Step 3: 고친다**

`pending_left` 는 `rev-list <since>..<now>` 에서 `made_here()` 를 뺀 것이 남거나 `since` 가 `now` 의 조상이 아니면 `None` 이다. `--grep` 은 쓰지 않는다. `confirm` 은 읽을 때 본 `씀` 줄만 지운다. 부르는 곳 없는 `pending_team` 을 지운다(지우기 전에 `git grep -w pending_team` 이 정의 하나뿐인지 본다. `_pending_team` 은 남긴다).

- [ ] **Step 4: 통과를 본다**

Run: `python3 -m unittest` 로 `test_leader_seat.py` · `test_conductor_branch.py` · `test_conductor_cross.py` · `test_conductor_ledger.py` 를 하나씩
Expected: PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 앞 여덟 자가 같은 다른 세션의 커밋을 내 것으로 세지 않는다`

### Task 5: 현황판의 틀린 말 둘

**Files:**
- Modify: `SD/scripts/conductor_status.py`(`rules_gap` 과 그것을 쓰는 `delete` · `rules-branch` · 판 번호 줄 817)
- Test: `T/test_conductor_status.py`(있는 판 번호 케이스의 기대값이 바뀐다)

**Interfaces:**
- Produces: `conductor_status.rules_gap(...) -> Optional[int]` — 인자는 지금 그대로. 읽지 못했으면 `None`.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `test_unreadable_rules_copy_is_not_zero_unpushed_edits`: 상태 브랜치의 규칙 사본 blob 을 읽지 못하게 한다 → `rules_gap` 은 `None`, `delete` 앞의 글은 0 을 말하지 않고 읽지 못했다고 하며, `rules-branch` 는 3 이고 「올릴 규칙 고침이 없다」 를 내지 않는다. 양의 짝: 사본이 정본과 같으면 0 과 지금의 글.
- 판 번호 줄: 두 브랜치가 같은 판을 잡았을 때 줄에 브랜치 이름 둘과 판이 있다.

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py`, 새 케이스 FAIL

- [ ] **Step 3: 고친다**

판 번호 줄은 누가 잡았는지까지만 말한다. 「먼저 머지되는 쪽이 그 번호, 뒤쪽은 다시 잡는다」 는 머지할 때 판을 고르는 레포에서 틀리므로 뺀다.

- [ ] **Step 4: 통과를 본다** — `test_conductor_status.py` · `test_conductor_sync.py`, PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 규칙 사본을 읽지 못하면 올릴 고침이 없다고 하지 않는다`

### Task 6: 끝난 에픽 · 이름 바꾼 설계문서 · 지도의 설정 경고 (AC20)

**Files:**
- Modify: `SD/scripts/review_intents.py`(`_base` 25 · `MERGED` 를 쓰는 130 · 156 · 200) · `SD/scripts/control_plane.py`(`tasks_output` 483 · `interview_files` 803)
- Test: `T/test_parallel_recommend.py` · `T/test_control_plane.py`

**Interfaces:**
- Consumes: `roadmap_status.first_added(events, path)` — 이름 바꿈(R)만 따라가고 복사(C)는 따라가지 않는다. `roadmap_model.RECEIVED == ("머지됨", "끝남")`.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `test_base_commit_follows_a_renamed_design_doc`: 브랜치에서 설계문서를 더하고(c1) 이름을 바꿨다(c2) → 기준 커밋은 c1. 같은 틀로 다른 문서를 복사해 더한 커밋은 고르지 않는다(양의 짝).
- `test_finished_epic_is_not_shown_as_open`: 단계 「끝남」 인 블록의 제목 줄이 「열림」 이 아니라 「끝남」, 읽는 나무는 기본 브랜치.
- `test_tasks_prints_setting_warnings_to_stderr`: 보고에 `warnings` 가 있으면 `tasks_output` 의 둘째 값에 그 글이 있고, 작업 줄과 종료 코드는 경고가 없을 때와 같다.
- `test_same_interview_folder_by_link_is_read_once`: 옛 폴더가 새 폴더를 가리키는 심볼릭 링크 → 파일이 한 번만 나온다. 폴더가 없으면 지금 결과 그대로.

- [ ] **Step 2: 실패를 본다** — 두 파일, 새 케이스 FAIL

- [ ] **Step 3: 고친다**

`_base` 는 `git log --name-status -M --format=…` 로 브랜치 끝의 이력을 읽어 `first_added` 에 넘긴다. 이력의 꼴은 `roadmap_status.py` 에서 `first_added` 를 부르는 자리가 만드는 것과 같게 한다. 읽는 이력은 지금처럼 리뷰하는 브랜치의 끝이다. `review_intents` 가 `roadmap_status` 를 import 할 때 도는 고리가 없는지 본다. `tasks_output` 이 경고를 어디서 받는지는 사람용 지도가 읽는 자리와 같게 한다. `interview_files` 는 두 폴더가 다 있을 때만 `os.path.samefile` 로 견준다.

- [ ] **Step 4: 통과를 본다** — `test_parallel_recommend.py` · `test_control_plane.py` · `test_control_plane_parallel.py` · `test_control_plane.sh`, PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 이름을 바꾼 설계문서와 끝난 에픽을 제대로 읽는다`

### Task 7: 스위트 대조의 틀린 말 셋 (AC11)

**Files:**
- Modify: `SD/scripts/merge_check.py`(`KNOWN_SHAPES` 68 · `drop_copy` 262 · `_compare_command` 511) · `shared/workspace/` 의 `owner_record.py` 실제 파일(`_warn` 49 · `admin_name` 58)
- Test: `T/test_merge_check.sh` · 주인 기록은 `shared/tests/test_reclaim.py` 나 `plugins/quality-gates/tests/test_qg_worktree_helper.sh` 가운데 지금 `admin_name` 을 보는 쪽

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- 지울 수 없는 사본(안에 권한 000 인 폴더): `drop_copy` 뒤 폴더가 남는다 → 출력에 그 경로가 있고 `prune` 이 없다. 끝에서 권한을 되돌린다. root 면 `id -u` 로 건너뛴다. 양의 짝: git 이 실패했지만 폴더는 지워진 경우 `prune` 안내가 있다.
- 합친 사본이 실패했으나 이름을 뽑지 못했고 기준 사본은 전부 돌았다 → 결과의 `fixed_unmeasured` 가 비지 않고, 화면에 고쳐진 수 0 이 없다. 양의 짝: 두 쪽 다 이름이 있으면 수가 나온다.
- unittest 모양: `ERROR: 설정을 읽지 못했다` 는 이름이 아니고, `ERROR: test_a (mod.Case)` 와 `FAIL: test_b (mod.Case.test_b)` 는 이름이다.
- `admin_name` 이 실패할 때의 표준 오류에 git 의 사유가 있고, 주인 기록을 지우지 못했다고 하지 않는다.

- [ ] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_merge_check.sh`, 새 단언 FAIL

- [ ] **Step 3: 고친다**

unittest 식은 `^(?:FAIL|ERROR): (\S+ \([\w.]+\).*)$` 이다. 이미 있는 기대값 가운데 이 식에 맞지 않는 이름을 쓰는 것 하나(설계가 507행이라 한 자리)를 진짜 unittest 의 꼴로 고친다. `drop_copy` 의 설명 글에서 하지 않는 `prune` 을 뺀다. `merge_check.py` 의 다른 자리는 고치지 않는다.

- [ ] **Step 4: 통과를 본다** — `test_merge_check.sh` 와 주인 기록 테스트, PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 지우지 못한 사본과 재지 못한 결과를 있는 그대로 말한다`

### Task 8: 읽기 넷

**Files:**
- Modify: `SD/scripts/team_rules.py`(`read_loaded` 243) · `shared/settings/repo_defaults.py`(`_read_blob` 523) · `SD/scripts/gh_repo.py`(origin 읽기 · 머리말 3행 · `resolve_ssh_host` 의 설명) · `plugins/quality-gates/scripts/gh-repo.sh`(설명만) · `SD/scripts/merge_prep.py`(`current_ends` 440)
- Test: `T/test_team_rules.py` · `T/test_repo_defaults.py` · `T/test_gh_repo.py` · `T/test_merge_prep.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `test_committed_rules_with_a_real_replacement_character_are_read`: 유효한 UTF-8 로 U+FFFD 를 담은 규칙 파일을 커밋에서 읽는다 → 깨진 글자로 치지 않는다. 진짜로 깨진 바이트는 커밋에서도 작업 폴더에서도 거절한다(양의 짝). CRLF 파일은 두 길의 결과가 같다.
- `test_executable_settings_file_is_read`: 기본 브랜치의 `.devbrew.md` 가 100755 → 값이 읽힌다. 120000 은 지금처럼 거절(양의 짝).
- `test_https_github_subdomain_is_github_com`: `https://www.github.com/o/r.git` → 슬러그의 호스트가 `github.com`. `https://github.com.example.org/o/r` 은 아니다(양의 짝).
- `test_current_ends_says_how_to_set_the_default_branch`: `origin/HEAD` 가 없는 레포 → `Fail(3)`, 글에 `git remote set-head origin --auto`. 이름이 `main` 이 아닌 기본 브랜치도 읽는다.

- [ ] **Step 2: 실패를 본다** — 네 파일, 새 케이스 FAIL

- [ ] **Step 3: 고친다**

`read_loaded` 는 커밋에서도 바이트로 받아 `_from_bytes` 하나로 판정한다. `repo_defaults._read_blob` 은 `mode in ("100644", "100755")`. `merge_prep.current_ends` 는 기본 브랜치를 못 찾을 때 `roadmap_model.NO_DEFAULT` 의 글을 쓴다. `gh_repo.py` 머리말에 `tools/release/merge_pr.py` 도 이 모듈을 부른다고 적고, 두 구현이 「같다」 는 설명을 사실에 맞춘다. 두 구현을 합치지는 않는다.

- [ ] **Step 4: 통과를 본다** — 위 네 파일과 `bash plugins/spec-distill/tests/test_gh_repo.sh` · `test_team_rules.sh`, `gh-repo.sh` 를 보는 qg 테스트, PASS

- [ ] **Step 5: 커밋** — `fix(spec-distill): 커밋의 규칙 파일 · 실행 비트 설정 파일 · github 하위 도메인을 제대로 읽는다`

### Task 9: 코드 블록 읽기 — 앞 묶음의 일곱 자리 (#468 · AC12)

**Files:**
- Modify: `SD/scripts/merge_prep.py`(103 · 383 · 406 · 546) · `SD/scripts/workflow_superpowers.py`(37 · 48) · `SD/scripts/lookout_epics.py`(`interface_items` 170)
- Test: `T/test_merge_prep.py` · `workflow_superpowers` 를 보는 지금 테스트(`git grep -l workflow_superpowers -- 'plugins/spec-distill/tests/*.py'`) · `T/test_lookout_epics.py`

**Interfaces:**
- Consumes: `section6.fence_spans_in(text: str) -> list`(펜스 구간의 `(시작, 끝)` 글자 자리). 부르는 꼴은 `team_files._outside_fences`(322행) 그대로다. 새 도우미 모듈을 만들지 않는다. 한 파일 안에서 두 번 넘게 쓰면 그 파일 안의 함수 하나로 둔다.

- [ ] **Step 1: 지금 동작을 잰다**

일곱 자리마다 넷을 돌려 결과를 적는다: 네 백틱 안의 세 백틱 · 닫히지 않은 블록 · 들여쓴 블록 · 물결표 블록. 닫히지 않은 블록에서 지금 결과와 새 결과가 다르면 지금 결과를 지킨다.

- [ ] **Step 2: 실패하는 테스트를 쓴다**

자리마다 하나씩, 읽을 글은 이 꼴이다.

`````text
````md
```bash
echo hi
```
## 지휘 기록
- 이 줄은 블록 안의 예다
````
## 진짜 절
- 진짜 줄
`````

블록 안의 `## ` 머리 · 줄 · task 가 세어지지 않고, 블록 뒤의 것은 세어진다.

- [ ] **Step 3: 실패를 본 뒤 고친다** — 세 파일, 새 케이스가 FAIL 에서 PASS 로. 이미 있던 케이스는 그대로 통과한다.

- [ ] **Step 4: 커밋** — `fix(spec-distill): 네 백틱 블록 안의 예시를 진짜 절로 읽지 않는다`

### Task 10: 앞 묶음의 글

글을 고치는 과제다. 글자를 확인하는 테스트를 새로 만들지 않는다.

**Files:** `SD/references/conducting-step-3.md` · `conductor-remote.md` · `SD/skills/epic-conductor/SKILL.md` · `SD/skills/epic-conductor/references/merge-prep.md` · `SD/agents/integration-reviewer.md` · `SD/scripts/conductor_sync.py`(75) · `SD/scripts/merge_prep.py`(머리말 9) · `T/test_epic_conductor_skill.sh`(110 주석 · 219) · `T/test_conductor_state_branch_docs.py`(114 주석)

| 자리 | 고칠 뜻 | 행 |
|---|---|---|
| step-3 의 「막힌 에픽」 | 의존이 모두 머지됐는데 막힘 줄이 남아 있으면 사용자에게 알린다 | 37-RC10 |
| step-3 의 「준비된 다음 에픽」 | 막힌 에픽은 뺀다 | 37-RC10 |
| step-3 의 「옮겨 가는 길」 · 「하위 agent 의 자리」 | 두 실측 날짜의 말이 어긋난다. 지금 Claude Code 판에서 한 번 재고 날짜와 함께 하나로 적는다. 재지 못하면 고치지 않고 결과 파일에 적는다 | 30-RC4 |
| step-3 의 작업 폴더를 치우는 문장 | 걸음 4 의 치우는 줄을 가리킨다 | 31-RC63 |
| conductor-remote 2번 걸음 | 접속이 실패한 것과 레포가 아닌 것을 가른다. 접속 실패면 사유를 알리고 멈춘다. 그때 나오는 글은 재지 않았다고 적는다 | 37-RC8 |
| conductor-remote 6번 걸음 | 작업 폴더를 만든 뒤 HEAD 가 4번에서 확인한 커밋인지 보고, 다르면 멈춰 알린다 | 37-RC3 |
| conductor-remote 의 거두기 | 물음 파일은 폴더에서 모두 찾는다 · 거둔 뒤 그 서버에 남는 것의 목록 | 37-RC1 |
| merge-prep 3번 | 모델이 읽는 파일의 문구 수정은 동작을 바꾸는 수정이다(`conducting-manual.md` 22행에 있는 말) | 11-RC17 |
| SKILL 소개 | 계획 · 구현 · 머지 준비는 담당자 세션 | 11-RC14 |
| SKILL 4절 · `AGENTS_PER_EPIC` 와 그 주석 · 테스트 219행 | 8 을 9 로. 머지 준비 1 을 더해 센다 | 11-RC13 |
| integration-reviewer 예시 | 부르는 쪽은 머지 준비 담당자다. 읽기 전용이라는 뜻과 `tools:` 줄은 그대로 | 08-RC16 · E7-P23 |
| merge_prep 머리말의 사용법 두 줄 | `--job J --plan n` 을 더한다 | 12-RC4 |
| 테스트 주석 둘 | 「(Law 2)」 · 「(P21)」 을 뺀다 | E7-P23 |

- [ ] **Step 1: 규모 테스트의 기대값을 9 로 바꾸고 실패를 본다** — `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`
- [ ] **Step 2: 표대로 고친다.** `SKILL.md` 가 20,000자 아래인지 본다. `T/evals` 에서 고친 경로를 쓰는 케이스를 찾는다(2026-12-26 에는 없었다).
- [ ] **Step 3: 고친 파일을 읽는 테스트를 돌린다** — `git grep -l -e conducting-step-3 -e conductor-remote -e merge-prep -e integration-reviewer -- 'plugins/*/tests/*' 'shared/tests/*'` 가 낸 것과 `test_epic_conductor_skill.sh` · `test_conductor_sync.py`, PASS
- [ ] **Step 4: 글에 적은 명령을 실제로 돌려 본다.** 고친 줄의 명령마다 `--help` 나 시험 레포에서 인자가 맞는지 본다(AC14).
- [ ] **Step 5: 커밋** — `docs(spec-distill): 걸음 3 · 다른 서버 · 머지 준비의 글을 지금 동작에 맞춘다`

### Task 11: 앞 묶음의 테스트 고침 — 지우지 않는 것

**Files:** 아래 표. 확인이 약했던 것을 고치는 일이라 「지우기 표」 의 승인과 상관없다.

| 파일 | 고침 | 행 |
|---|---|---|
| `T/test_no_wall_clock.sh` 42 | 금지 낱말을 심은 글을 같은 식이 잡는지 보는 줄 하나 | 21-RC6 |
| `T/test_handover_repairs.sh` 2 · 15 | `build_brief_bundle.py` 를 뺀다 | 36-RC18 |
| `T/test_repo_literals.sh` 21 | 목록에 23개와 `rules_copy.py` 를 더한다. `conductor_state.py` · `job_guard.py` 는 빼고 까닭을 옆에 적는다 | 21-RC26 · 항목 14 |
| `T/test_conductor_state_branch_docs.py` 123 | `NEW_MODULES` 에 `rules_copy.py` | 항목 14 |
| `T/test_control_plane.sh` 481 | 시간 상한 | 36-RC16 |
| `T/test_qg_review_state.py` 1823 · `T/test_walk_table.py` 271 | 거절 문장을 확인한다 · 폴더는 `addClassCleanup` 으로 지운다 | 41-RC13 |
| `plugins/quality-gates/tests/test_detector_failure_e2e.sh` 190 | root 면 건너뛴다(`id -u`) | 43-RC15 |
| `T/test_team_rules.py` 129 | 검출기가 놓치는 꼴을 주석에 적는다 | 44-RC2 |
| `T/test_conductor_branch.py` `Availability` | **새 케이스** `test_rule_is_matched_from_the_front`: 규칙 `^(chore\|conductor)/[a-z0-9]+` 에 `conductor/x-뒤에-더` 가 맞는다고 판정한다. 지금 `conductor_branch.py` 382행을 `fullmatch` 로 바꾸면 F9 의 훅 견줌 테스트만 실패한다(2026-12-26 에 사본에서 확인). F9 를 지우기 전에 있어야 한다 | E7-PI |
| `T/test_qg_review_reference.sh` 633 | `sed -n 7p` 대신 「걸음 4 는 손 절차 5」 가 든 줄을 글로 찾는다 | 21-RC25 |
| `T/test_review_handoff_order.sh` 77 | 절 전체의 빈 줄 아닌 줄을 센다 | 46-RC16 |
| `T/test_parallel_recommend_docs.sh` 74 | 라벨의 줄 번호만 뺀다 | 21-RC14 |

- [ ] **Step 1: 표대로 고친다**
- [ ] **Step 2: 새 케이스와 양성 대조에 이빨이 있는지 사본에서 본다** — 사본의 `conductor_branch.py` 382행을 `fullmatch` 로 바꾸면 새 케이스가 실패하고, `test_no_wall_clock.sh` 의 식을 비우면 새 줄이 실패한다.
- [ ] **Step 3: 고친 테스트를 하나씩 돌린다** — PASS
- [ ] **Step 4: 커밋** — `test(spec-distill): 약하던 확인을 고치고 빠진 모듈을 목록에 더한다`

### Task 12: 앞 묶음의 지우기 — 표의 승인을 받은 뒤 (AC15 · AC18 의 편지 절)

**Files:** 「지우기 표」 의 F 행과, 함께 지울 코드.

코드: `slug_from_url`(gh_repo 170) · `listing`(control_plane 713) · `check_files` · `head_of`(team_rules 210 · 63) · `find`(session_record 309) · `RECOMMENDED`(human_lines 29) · `HANDLINGS`(qg_review_file 57) · `stamp`(merge_check 118) · `c_unbuilt`(qg_review_state 1438 과 기본값 1721) · `read_repo_file`(repo_defaults 547) · `head_keys`(legacy_names 55) · `DIR_KEYS` · `TEXT_KEYS` · `COUNT_KEYS`(repo_defaults 33 – 35) · `control_plane` 의 `supported` 갈래(196 · 209 · 806 – 811) · `conductor_status` 의 편지 절(39 – 40 · 125 – 126).

- [ ] **Step 1: 승인을 확인한다.** 리더가 보낸 승인이 없으면 이 과제를 시작하지 않는다.
- [ ] **Step 2: 부르는 곳을 다시 찾는다** — 이름마다 `git grep -nw <이름>` 을 이 브랜치 · `origin/main` · 위 겹침 표의 브랜치에서. 운영에서 부르는 곳이 하나라도 있으면 지우지 않고 결과 파일에 적는다. `stamp` 는 이름이 흔하니 호출을 눈으로 본다.
- [ ] **Step 3: 테스트를 먼저 옮긴다** — F16 의 「옮긴다」 를 하고 그 테스트가 통과하는지 본 뒤에 코드를 지운다. `test_roadmap_ontology.py` 22 · 64 – 65행과 `test_model_routing_docs.py` 182행은 `repo_defaults.KEYS` · `ROADMAP_LAYER_KEYS` · `_DEFAULTS` 와 `legacy_names` 의 상수로 재료를 바꾼다.
- [ ] **Step 4: 코드와 F 행을 지운다.** 편지 절을 걷은 뒤에는 옛 STATUS 를 만난 `sync` 가 「앞의 STATUS 를 읽지 못해 새로 쓴다」 를 내고 다시 쓰는지, 다시 쓴 뒤 한 번 더 부르면 그 알림이 없는지 확인하는 케이스로 F17 을 바꾼다(AC18).
- [ ] **Step 5: 사라진 확인을 `docs/removed-tests.md` 끝에 적는다** — 표에서 「지금 지키는 것」 이 「없음」 인 행만.
- [ ] **Step 6: 고친 테스트와, 지운 이름을 `# guards:` 로 가리키던 테스트를 돌린다** — PASS
- [ ] **Step 7: 커밋** — 코드와 테스트를 한 커밋에. `refactor(spec-distill): 부르는 곳 없는 코드와 지킬 것 없는 테스트를 걷는다`

### Task 25: 읽지 못한 주인 기록을 「없다」 고 하지 않는다 (리더가 더함, 2026-12-26)

번호만 뒤다. 앞 묶음의 과제이고 Task 13 앞에 한다. **#576 이 머지됐다고 리더가 알린 뒤에만 시작한다.** 앞 묶음이 다 끝날 때까지 머지되지 않았으면 하지 않고 결과 파일에 적는다.

**Files:**
- Modify: `shared/suite-lock/suite_lock.py`(`state` · `take`) · `SD/skills/epic-conductor/references/qg-review.md`(「스위트 잠금」 문단)
- Test: `T/test_suite_lock.py`

지금은 `state()` 가 `owner` 를 읽다 난 `OSError` · `UnicodeDecodeError` 를 빈 기록과 같게 본다. 60초가 지나면 「주인 기록 없는 잠금」 이 되고, `take()` 가 주인 없는 잠금으로 보고 푼다.

더함(리더, 2026-12-26 21시 — #576 의 코드 리뷰가 찾음): `describe()` 의 「잠금 자리에 잠금이 아닌 것이 있다」 는 **살아 있는 잠금**에도 나온다. 잠금 폴더에 `.DS_Store` 같은 파일이 하나 끼면 `lock_shaped()` 가 거짓이 되고, 주인과 잡은 시각을 보이지 않는다. `qg-review.md` 는 그 줄을 「기다려도 풀리지 않는다」 로 읽어 사용자에게 보이게 하니, 사용자가 산 잠금을 지울 수 있다. 바라는 것: `owner` 를 읽을 수 있으면 다른 파일이 섞였더라도 주인과 산 여부를 먼저 말하고, 섞인 것이 있다는 사실을 덧붙인다. 잡고 푸는 쪽이 섞인 파일을 지우지 않는 지금 동작은 그대로 둔다. 테스트: 산 주인 + 섞인 파일 · 죽은 주인 + 섞인 파일 · `owner` 가 없는 남의 폴더(지금 말 그대로).

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 60초가 지난 잠금에서 `owner` 를 읽을 권한이 없는 것(root 면 `id -u` 로 건너뛴다)과 UTF-8 이 깨진 것: `state()` 는 잡힌 것으로 보고 까닭을 내며, `take()` 는 풀지 않고 잠금 폴더가 그대로다. 양의 짝: `owner` 파일이 정말 없는 잠금은 지금 동작 그대로다.
- [ ] **Step 2: 실패를 본다** — `test_suite_lock.py`, 새 케이스 FAIL
- [ ] **Step 3: 고친다** — 파일이 없는 것과 읽지 못한 것을 가른다. 읽지 못했으면 까닭과 함께 말하고 잡힌 것으로 본다. `qg-review.md` 의 그 문단을 같은 동작으로 맞춘다.
- [ ] **Step 4: 통과를 본다** — `test_suite_lock.py` 와 `qg-review.md` 를 읽는 테스트, PASS
- [ ] **Step 5: 커밋** — `fix(spec-distill): 읽지 못한 스위트 잠금의 주인 기록을 없다고 보지 않는다`

### Task 13: 앞 묶음의 마무리

- [ ] **Step 1: `CHANGELOG.md` 두 개의 `## [Unreleased]` 를 다 적었는지 본다.** `git diff --name-only origin/main...HEAD` 로 바뀐 설치 파일을 뽑아 견준다.
- [ ] **Step 2: 마지막 전체 리뷰를 부른다.** 리뷰어에게 보내는 글에 다음을 모두 싣는다.
  - 설계 `## Acceptance Criteria` 의 AC 목록 전문과 위 「AC 의 몫」 표. AC 마다 한 줄로 보고하게 한다 — `AC1: 구현됨 — 근거` 꼴이고, 값은 구현됨 · 미룸 · 빠짐 가운데 하나다.
  - 설계 `## 있는 것 검토` 가 고른 것(`section6.fence_spans_in` · `first_added` · 이미 있는 읽는 함수들)을 실제로 썼는지, 같은 것을 다시 만들지 않았는지.
  - 과제 사이의 이음매(끝에서 끝 흐름 · 종료 코드를 받는 쪽 · 상태 가정)와, 이 계획이 정한 테스트가 정말 그 고장을 잡는지.
  - 지운 테스트가 승인된 표의 행과 하나씩 맞는지.
- [ ] **Step 3: 보고를 git 이 추적하지 않는 파일에 적는다** — 실행 방식의 작업 폴더 안 `ac-report-front.md`.
- [ ] **Step 4: 설계의 `## 미룸` 표에 옮긴다.** 미룸 · 빠짐과, 리뷰가 뒤로 미룬 것마다 항목 · 이유 · 받는 곳. 뒤 묶음의 몫은 받는 곳을 `E7` 로 적는다.
- [ ] **Step 5: 대조를 돌린다**

Run: `python3 "<spec-distill 플러그인 폴더>"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md <보고 파일>`
Expected: 경고가 나오면 PR 을 만들기 전에 사용자에게 그대로 보인다.

- [ ] **Step 6: 결과 파일에 적는다** — 고친 처분표 행과 커밋, 고치지 않은 행과 까닭, 돌린 테스트와 돌리지 않은 것.

---

# 뒤 묶음

t4c 와 같은 파일을 고친다. 사용자가 기다리기로 하면 t4c 가 머지된 뒤 Task 14 부터 한다. 바로 하기로 하면 앞 묶음에 이어 하고, 「같은 줄」 행만 t4c 의 글을 받아 푼다.

## 2027-01-02 갱신 — 두 단계와 더한 항목

`feature/team-layout-default`(#584)의 머지를 기다리는 동안, 열린 PR 이 고치지 않는 파일만 먼저 고친다(사용자 2027-01-02 「진행 최대한 하자」). 브랜치는 `feature/stale-conducting-team-fixes` 다. 아래가 Task 14 – 24 의 글과 다르면 아래를 따른다.

- **첫째 단계**: 열린 PR(#584 · #602 · #611 · #612)이 고치는 파일은 두 `CHANGELOG.md` 와 `docs/removed-tests.md` 까지 건드리지 않는다. CHANGELOG 에 넣을 줄은 결과 파일에 모은다. 지우기는 하지 않는다. 하는 과제는 26 · 27 · 28 이다.
- **둘째 단계**: #584 가 머지된 뒤 나머지를 한다. 자리를 다시 본 것은 #584 의 끝 `94a3cb2d0` 이다. 머지된 끝이 다르면 달라진 파일만 다시 본다.

### 방법을 바꾼 과제

| 과제 | 바꾼 방법과 까닭 |
|---|---|
| 15 | `drop` 명령에 `에픽=` 을 더하는 자리에 #584 의 `_drop_command` 와 `redecompose.md` 를 넣는다 |
| 16 | `team_check._toplevel` 은 #584 가 (경로, 까닭)을 돌려주게 바꿨다. 소유자가 다를 때의 까닭만 더한다. 조상인지 묻는 자리는 main 에 생긴 `branch_tip.ancestor_answer` 를 쓴다 |
| 17 | 고칠 파일에 `control_plane.py` 의 `cat_batch` 를 더한다. 전각 숫자 날짜가 든 정해진 꼴의 줄은 `FormatError` 가 된다 |
| 18 | `section6.fence_spans_in` 을 바로 쓰면 `9749dfcda` 가 고친 결함이 돌아온다. `workflow_superpowers.fenced_lines` 의 규칙을 `section6.py` 로 옮겨 쓴다(옮기는 일은 Task 28). 절 안 코드 블록의 승인 줄도 거른다. 실패하는 본보기는 안쪽 펜스가 하나뿐인 네 백틱 블록 · 안쪽 펜스 짝 사이의 `## 지휘 기록` · 물결표 블록이다. `test_spec_review_commit_fence.sh` 의 자리는 370행이다 |
| 19 | `OldPrRows` 를 없앨 때 `action_in_message` 를 새 예외에 세운다 |
| 20 | `conducting-manual.md` 12행은 경로를 적지 않고 걸음 3 을 가리킨다. 「기다리는 질문」 은 절 이름을 가리키는 자리도 틀렸으니 `conducting-step-2.md` · `qg-review.md` 88행 · `conducting-step-4.md` 10행을 고친다. `conducting-step-1.md` 4행과 `roadmap-ontology.md` 39행은 맞아서 둔다. PR 여는 차례 한 줄은 `conducting-team.md` 의 「PR 전 확인」 에만 적는다 |
| 21 | 세 틀의 끝 문장은 기대 글을 「담당자에게 보내는 글」 과 「사용자가 여는 세션의 글」 로 가른다. `ask-<순번>.md` 로 바꾸는 것은 `conducting-step-2.md` 만이다. `conductor_ledger.py` 머리말은 자리표 줄만 지우고 「여기 없는 명령의 인자는 `--help`」 를 더한다. 사유 목록은 `team_status.py` 에서 뽑는다. `redecompose.md` 3행은 #593 이 고쳤다 |
| 22 | 끝난 단계 낱말은 `deferral.py` · `gone_specs.py` 에도 있다. `test_roadmap_migrate.py` 는 main 에서 없어져 견본을 읽게 할 대상이 아니다 |
| 23 | 고칠 글이 없다. #584 의 `handoff-confirm` 이 두 형식을 받는다. 견준 결과만 처분표에 적는다 |

까닭과 자리는 리더에게 낸 준비 결과(2026-12-28)와 결과 파일에 있다.

### 더한 항목을 받는 과제

| 항목 | 받는 과제 |
|---|---|
| git 이 낸 사유를 붙인다 — `conductor_ledger.py` 의 `top` · `roadmap_status.py` 의 `toplevel` 과 `main` · `team_check` (E9 의 38 · E6 이 넘긴 것) | 16 |
| `default-branch` 에 `--check-remote` — `single-roadmap.md` 92행 · `redecompose.md` 28행 (E9 의 37) | 21 |
| 처분표 네 행과 11-RC1 · 11-RC2, 새로 더하는 행 (E9 의 26 · 40) | 28(지금 알 수 있는 것) · 24 |
| 읽지 못한 `pending.md` 를 0 으로 셈 (M-66) | 27 |
| 주소의 `#` · `?` 뒤를 호스트로 읽음 (M-68) | 26 |
| 설명 글 한 줄 때문에 검사에서 빠진 두 스크립트 (M-69) | 28(`roadmap_render.py`) · 18(`check_bundle_coverage.py` 와 `test_repo_literals.sh`) |
| 읽지 못한 규칙 사본을 「없음」 으로 봄 (M-67) · 실패가 둘 겹친 `drop` 의 말 (M2 · M4) | 고치지 않는다. 까닭은 처분표에 적는다(28) |
| 상태 계산이 읽지 못한 것을 말없이 빼는 것 전부 (E6 이 넘긴 것 · `review_intents.py`) | 29 · 31 |
| `conducting.md` 의 「받음」 · 「hc 로 다시 넣기」 칸 (#492 의 실측) | 30 |
| 리눅스에서만 나는 테스트 실패 | 28(한글 범위 셋). 부분 클론 하나는 29. codex 창 정리는 #610 이 고쳤다 |

### 하지 않는 것

- 11-RC1 · 11-RC2 는 지휘 맥락 경제 E5 의 계획 2 가 받는다. `conducting-team.md` 의 그 두 줄을 고치지 않는다.
- #265 의 10 · 11 · 16 · 20번, #266 의 12번, #492 의 실측, #594 의 작은 것 6 은 다른 세션이 맡았다. 이슈는 닫지 않는다.
- `test_agent_tools_lock_differential.sh` · `test_agent_tools_lock_mutation.sh` · `test_law2_prose.sh` 는 다른 PR 이 지운다. 고치지 않는다.
- `conductor-dispatch.md` 의 리뷰어 도구 제한 한 줄은 다른 PR 이 먼저 고친다. 합칠 때 main 의 글을 남긴다.

### 지우기

「지우기 표」 의 B1 – B14 와 새로 만든 줄 단위 표(D1 – D102)의 「지워도 됨」 81행을 사용자가 2026-12-28 에 승인했다. D54 · D78 과 「남김」 19행은 둔다. B4 · B7 · B9 는 새 확인을 먼저 넣고, 깨뜨렸을 때 실패하는 것을 본 뒤에 지운다. B10 의 보안 확인은 남기거나 옮긴 뒤에 지운다. 줄이나 상대 확인이 달라진 행은 지우지 않고 알린다. `docs/removed-tests.md` 에는 「사용자 승인 2026-12-28」 로 적는다.

### Task 26: 주소의 `#` · `?` 뒤를 호스트로 읽지 않는다 — 첫째 단계

**Files:**
- Modify: `SD/scripts/gh_repo.py`(`_parse_origin`) · `plugins/quality-gates/scripts/gh-repo.sh`
- Test: `T/test_gh_repo.py` · `plugins/quality-gates/tests/test_gh_repo.sh`(두 구현을 함께 보는 `T/test_gh_repo.sh` 도)

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `https://evil.org#@github.com/o/r` · `https://evil.org?@github.com/o/r` · `ssh://evil.org#@github.com/o/r` → 두 구현 모두 「뽑지 못했다」 로 멈춘다(`gh_repo.py` 는 `GhStop`, `gh-repo.sh` 는 종료 코드 3 과 빈 표준 출력). `https://user:p%23@github.com/o/r` · `https://x-access-token:abc@github.com/o/r` · `git@github.com:o/r` 는 지금처럼 읽는다.
- [ ] **Step 2: 실패를 본 뒤 고친다.** `://` 꼴에서 첫 `/` 앞의 글(사용자와 호스트)에 `#` 이나 `?` 가 있으면 거절한다. 사유 글은 지금 것을 쓴다. 주소 안의 비밀값을 출력에 싣지 않는다.
- [ ] **Step 3: 통과를 본다** — 위 셋과 `T/test_gh_single_door.sh` · `plugins/quality-gates/tests/test_publish_gh_two_files.sh`, PASS
- [ ] **Step 4: 커밋** — `fix(gh): 주소의 # 와 ? 뒤를 호스트로 읽지 않는다`

### Task 27: 지우기 전에 보이는 대기 줄 수를 읽지 못하면 그렇게 말한다 — 첫째 단계

**Files:**
- Modify: `SD/scripts/conductor_status.py`(`leftovers` 와 글을 만드는 자리) · `SD/scripts/conductor_branch.py`(`_counts_line`)
- Test: `T/test_conductor_branch.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 끝 커밋의 `pending.md` 개체를 읽을 수 없게 한 시험 레포에서 `conductor_branch.py delete` 를 확인 없이 부른다 → 대기 줄을 0 이라고 하지 않고 세지 못했다고 한다. 종료 코드와 「수를 센 끝」 은 그대로다. 파일이 없으면 지금처럼 0 이다.
- [ ] **Step 2: 실패를 본 뒤 고친다.** 있음 · 없음 · 읽지 못함은 `rules_copy.at` 으로 가른다. `leftovers` 의 `pending` 은 세지 못하면 `None` 이다(`rules` 와 같다).
- [ ] **Step 3: 통과를 본다** — `test_conductor_branch.py` · `test_conductor_status.py` · `test_conductor_state_branch_e2e.sh`, PASS
- [ ] **Step 4: 커밋** — `fix(spec-distill): 읽지 못한 대기 줄을 0 으로 세지 않는다`

### Task 28: 열린 PR 과 겹치지 않는 나머지 — 첫째 단계

**Files:**
- 코드: `shared/settings/section6.py` · `SD/scripts/workflow_superpowers.py` · `SD/scripts/conductor_state.py` · `SD/scripts/conductor_branch.py` · `SD/scripts/gone_specs.py` · `SD/scripts/roadmap_render.py`
- 글: `SD/references/conducting-step-2.md` · `conducting-step-3.md` · 처분표
- 테스트: `T/test_conductor_state.py` · `T/test_walk_docs.py` · `T/test_conductor_dispatch_reference.sh` · `T/test_conducting_loop.sh` · `T/test_conducting_reference.sh` · `shared/tests/test_docreview_state.sh`

- [ ] **Step 1: 펜스 규칙을 옮긴다(Task 18 의 준비).** `_long_blocks` · `_fence_mark` · `fenced_lines` 를 `section6.py` 로 옮기고 `workflow_superpowers.py` 는 그것을 쓴다. 동작은 그대로다. `conductor_ledger.py` 처럼 `workflow_superpowers.fenced_lines` 를 부르는 곳이 있으면 그 이름도 그대로 불린다. `section6` 을 링크로 싣는 quality-gates 의 테스트도 돈다.
- [ ] **Step 2: 다시 내보내기와 낱말(Task 22 의 일부).** `conductor_state.py` 가 `roadmap_model` 에서 받아 다시 내보내기만 하는 이름을 걷고, 그 이름을 `cs.` 로 부르는 테스트와 코드를 `roadmap_model` 로 옮긴다. 잠긴 파일이 부르는 이름은 남기고 적는다. `conductor_branch.DONE_STAGES` 와 `gone_specs.py` 의 글자는 `roadmap_model.RECEIVED` 를 쓴다.
- [ ] **Step 3: `roadmap_render.py` 의 설명 글 한 줄**을 레포 구조 경로 없이 적는다(M-69 의 반). `test_repo_literals.sh` 의 대상에 넣는 것은 둘째 단계다.
- [ ] **Step 4: `conducting-step-2.md`** 3 · 9행의 「기다리는 질문」 을 「지금 묻는 질문」 으로(2행은 `conducting.md` 의 걸음 표와 같은 글이고 절 이름이 아니라 둔다), 9행의 칸은 `conductor_state.SECTIONS` 의 것으로. 3 · 5행의 `relay-<순번>.md` 를 `ask-<순번>.md` 로. **`conducting-step-3.md`** 에 감사는 걸음 2 의 판단 칸대로 한다는 한 구절.
- [ ] **Step 5: 지우기 전에 먼저 넣을 확인(B6 · B7 · B9 의 준비).** 지우지 않고 더하기만 한다. 더한 확인은 `conductor-dispatch.md` 의 지금 글과 `94a3cb2d0` 의 글에서 모두 통과하고, 사본에서 그 문장을 하나씩 빼면 실패해야 한다.
  - B9: 계획 · 구현 틀의 금지 줄 다섯과, 이 견줌만 지키던 일곱 문장(worktree 밖의 git · pathspec · 이어 부르기의 「위 금지와 마지막 보고는 그대로다」 · 사람에게 묻는 자리에서 멈춤 · 끝에 묻는 질문에서 멈춤 · PR 은 리더가 연다 · 설계문서를 되돌리지 않는다).
  - B7: 세션 꼬리의 행동 문장 아홉과 「보내기가 거절되면 … 억지로 보내지도 않는다」.
  - B6: 첫 명령 조각을 `test_conducting_loop.sh` 의 `PREMERGE` 맨 앞에 더하고 75행의 「한 번」 확인에서는 뺀다.
- [ ] **Step 6: 테스트의 고침.** `test_docreview_state.sh` 의 한글 범위 셋을 로캘과 grep 판에 기대지 않고 재게 한다 — 재는 것(UTF-8 로캘의 출력에 한글이 있다)은 그대로다. 한글을 뺀 출력에서 실패하는지 본다. `test_conducting_loop.sh` · `test_conducting_reference.sh` 머리 주석의 파일 이름을 지금 것으로.
- [ ] **Step 7: 처분표.** 82 · 157 · 180 · 183 · 221행을 사실에 맞추고, E6 이 넘긴 것과 M-66 – M-69 · M2 · M4 · 리눅스 실패의 행을 더한다. 머리의 수도 맞춘다.
- [ ] **Step 8: 커밋** — 코드 · 글 · 테스트 · 처분표를 나눈다.

### Task 29: 상태 계산이 읽지 못한 것을 말없이 빼지 않는다 — 둘째 단계

**Files:** `SD/scripts/roadmap_status.py` · `review_intents.py` 와 부르는 곳(`lookout_epics.py` · `gone_specs.py` · `user_words.py` · `spec_review_bundle.py`), 그 테스트

- [ ] **Step 1:** 결과 파일의 재현 표를 머지된 글로 다시 돌린다. 재현되지 않는 것은 까닭을 적고 닫는다.
- [ ] **Step 2:** 뿌리가 같은 것을 묶어 실패하는 테스트를 먼저 쓰고 고친다. 설계를 바꿔야 풀리는 것은 Task 31 이 한다.
- [ ] **Step 3:** 부분 클론의 기대값(`test_spec_review_bundle.sh`)은 종료 코드 0 과 128 을 둘 다 받고 그 밖의 값은 실패하게 한다. 그 위의 주석도 git 판에 따라 다르다고 고친다. 기대값을 넓혔다고 PR 본문에 적는다.

### Task 31: 이웃의 결정과 닫히지 않은 머리말 — 둘째 단계

사용자가 2027-01-02 에 정했다(설계의 「결정 기록」). Task 29 다음에 한다.

**Files:** `SD/scripts/spec_review_bundle.py` · `roadmap_status.py`, `T/test_spec_review_bundle.sh` · `T/test_roadmap_status.sh`

- [ ] **Step 1:** #584 를 합친 글에서 셋을 다시 재현한다 — 브랜치가 둘인 이웃(옛 형식 · 새 형식) · 작업 폴더의 로드맵이 기본 브랜치보다 뒤처짐 · `---` 로 닫히지 않은 머리말. 나지 않는 것은 고치지 않고 까닭을 적어 닫는다.
- [x] **Step 2:** 결정이 어느 브랜치의 것인지 보이는 꼴을 글로 적어 리더에게 먼저 보인다. 2027-01-03 에 정했다.
  - 읽은 곳이 하나인 이웃은 지금과 글자까지 같다.
  - 둘 이상이면 문서 줄의 경로 뒤에 ` · <있는 곳>` 을 붙인다. 있는 곳은 `기본 브랜치` 나 브랜치 이름이고, 여럿이면 ` · ` 로 잇는다(기본 브랜치가 먼저).
  - 결정 줄은 있는 곳의 조합마다 묶는다. 같은 줄은 한 번만 나온다. 한쪽에서 고친 결정은 둘 다 나온다.
  - 읽지 못한 브랜치의 「셀 수 없음」 까닭에도 브랜치 이름을 붙인다. 새 형식은 문서 자리에 `INTENT.md` 가 온다.
- [ ] **Step 3:** 실패하는 테스트를 쓴다. 이웃의 남은 브랜치를 모두 읽고, 하나라도 머지됐으면 기본 브랜치도 읽는다. 같은 줄은 한 번만 나온다. 기본 브랜치의 로드맵에만 적힌 이웃의 설계문서도 읽는다. 닫히지 않은 머리말은 문서 이름과 함께 경고(종료 코드 1)이고, 닫으면 사라진다. 온전한 이웃에서는 나오는 것이 지금과 같다.
- [ ] **Step 4:** 고치고 통과를 본다. 새 형식에서 뒤 계획의 브랜치를 확인하지 않는 것과 일부만 머지된 이웃의 셋째 계획도 이 고침으로 풀리는지 함께 잰다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 이웃 에픽의 결정을 남은 브랜치 모두에서 읽는다` · `fix(spec-distill): 머리말이 닫히지 않은 설계문서를 알린다`

### Task 30: `conducting.md` 의 두 칸을 실측에 맞춘다 — 둘째 단계

- [ ] 「받음」 칸에 권한 방식이 다른 세션끼리는 답장도 승인 창에 붙잡히고, 승인하지 않으면 버려지며 보낸 쪽에 만료 통지가 온다는 것을 적는다. 「hc 로 다시 넣기」 칸에서 「통지가 오지 않는다」 는 글이 대화형 담당자에게는 해당하지 않는다는 것을 맞춘다. 근거는 `docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1-measurements.md` 다. Task 20 의 `conducting.md` 행과 한 번에 고치고 길이를 늘리지 않는다.

### Task 14: 뒤 묶음의 다시 확인

- [ ] **Step 1:** `origin/main` 을 합친다. t4c 가 머지됐으면 위 겹침 표의 행마다 그 자리를 다시 열어 줄을 맞춘다. 머지되지 않았으면 `git diff e1d6b9a6e...origin/feature/team-layout-default` 로 표가 아직 맞는지 본다.
- [ ] **Step 2:** t4c 가 이미 고친 행이 있으면 그 PR 번호로 닫고 결과 파일에 적는다.
- [ ] **Step 3:** 「지우기 표」 의 B 행의 줄을 지금 글로 다시 맞춘다. 행이 늘거나 지키는 것이 달라지면 승인을 다시 받는다.

### Task 15: 자원 정리의 알림과 `drop` (AC8 의 나머지 · AC9)

**Files:**
- Modify: `SD/scripts/conductor_ledger.py`(`_note_outer_live_lock` 1244 · `_report_done` 1315 · `c_cleanup_epic` 1446 · `c_cleanup` 1681 · `c_drop` 1171 과 인자) · `SD/references/conductor-state-branch.md` 86행
- Test: `T/test_conductor_ledger.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- 생존 확인이 예외를 낸다 → `cleanup-check` 출력에 확인하지 못했다는 줄과 pid. 종료 코드는 그대로.
- 잠금을 푼 뒤 `git worktree remove` 가 실패한다 → 그 worktree 가 잠금이 풀린 채 남았다는 줄. 다시 잠그지 않는다.
- 뜻밖의 예외 → 표준 오류에 traceback, 표준 출력에는 짧은 사유.
- 일회용 사본에 `--unlock` → 종료 코드 2, 지우지 않음.
- 실패 원인이 둘이면 둘 다 나온다. 재현되지 않으면 이미 고쳐진 것으로 닫는다.
- `test_drop_stops_when_the_rows_belong_to_several_epics`: 같은 글이 E1 · E2 에 있다. `--where 글=<글>` → 2, 두 줄과 에픽 이름이 보이고, 기계 상태와 상태 브랜치 끝이 그대로다. `--where 글=<글> --where 에픽=E1` → 0, E1 의 줄만 없어진다. 상태 브랜치에만 있는 줄과 이 기계에만 있는 줄이 섞여도 같다.
- 에픽 칸이 없는 절에서는 멈추지 않는다. `--where` 셋은 2 다.
- (앞 묶음에서 넘어옴) `.env` 만 든 작업 폴더에 `single_roadmap.py release --roadmap-worktree` 와 `ledger cleanup --agent` 를 부른다 → 지우기 전에 그 이름이 보인다. 앞 묶음이 더한 `ignored_lines`(`shared/workspace/reclaim.py`)를 쓴다. 막지 않고 종료 코드도 그대로다. `single_roadmap.py` 를 Files 에 더한다.

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py -k drop -k cleanup`
- [ ] **Step 3: 고친다.** `--where` 는 `action="append"` 로 두 번까지 받고 모두 맞는 줄만 고른다. 여러 에픽인지는 기계 상태와 상태 브랜치의 줄을 합쳐, 지우기 전에 본다. `git grep -n "drop .*--where"` 로 이 명령을 내는 글과 코드를 모두 찾아, 여러 에픽에 걸칠 수 있는 것에 `--where "에픽=<에픽>"` 을 더한다. t4c 의 `_drop_command` 가 들어와 있으면 그것도 고친다.
- [ ] **Step 4: 통과를 본다** — `test_conductor_ledger.py` · `test_leader_seat.py` · `conductor-state-branch.md` 를 읽는 테스트, PASS
- [ ] **Step 5: 커밋** — `fix(spec-distill): drop 이 다른 에픽의 같은 줄을 지우지 않는다`

### Task 16: 실패한 까닭을 제대로 말한다 (AC10)

**Files:**
- Modify: `SD/scripts/roadmap_status.py`(`Git.is_ancestor` 157) · `SD/scripts/job_results.py`(`_ac_check` 132) · `SD/scripts/team_check.py`(`_toplevel` 443 과 부르는 자리) · `SD/scripts/user_words.py`(`c_drop` 1394 · `c_move` 1521 · `collect`) · `SD/references/user-words.md` 19행
- Test: `T/test_roadmap_status.sh` · `T/test_job_results.py` · `team_check` 를 보는 지금 테스트 · `T/test_user_words.py`

**Interfaces:**
- Produces: `team_check._toplevel(path: Path) -> tuple` — `(맨 위 폴더 또는 None, 실패 사유)`.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

- `is_ancestor`: 커밋이 로컬에 있는데 `merge-base` 가 0 · 1 밖으로 끝난다 → 화면에 「git 읽기 실패」, 종료 코드 3. 커밋이 로컬에 없다 → 지금처럼 「머지됨(받기 전)」 이고 종료 코드도 지금 그대로(이미 있는 테스트가 지킨다). 돌려주는 참 · 거짓은 두 경우 다 거짓이다.
- 끊긴 링크와 권한 없는 폴더(AC10 의 나머지)는 t4c 가 `absent` 를 고쳤다. 그 테스트가 있는지 확인하고, 없으면 두 경우를 더한다.
- `_ac_check`: 수용 기준 절은 있는데 AC 가 0 개 → 설계문서를 탓하는 사유. 계획 파일을 읽지 않는다.
- `team_check`: 레포 밖 → 종료 코드 2 와 지금 글. 권한이나 소유자 때문에 git 이 거절 → 3 과 git 의 첫 줄.
- `user_words drop` · `move`: 상태 브랜치에 쓰다가 실패했고 남은 것이 확인되지 않는다 → 출력에 다시 돌리라는 말이 없다(`test_conductor_ledger.py` 의 `RERUN` 식을 쓴다). 아무것도 바뀌지 않은 실패는 지금처럼 다시 돌리라고 한다.
- `user_words collect`: 원격에서 지워진 상태 브랜치의 옛 추적 기록만 있다 → 이미 쌓여 있던 말로 세지 않는다. 원격을 보지 못하면 확인하지 못했다고 한다.

- [ ] **Step 2: 실패를 본 뒤 고친다.** `is_ancestor` 는 종료 코드가 0 · 1 밖일 때만 `cat-file -e <커밋>^{commit}` 로 두 커밋이 있는지 보고, 다 있을 때만 `self.fail` 을 부른다. `test_roadmap_status.sh` 의 「읽기 전용」 검사가 부를 수 있는 이름을 정해 두니 먼저 본다. `user-words.md` 19행은 고친 출력에 맞춘다.
- [ ] **Step 3: 통과를 본다** — 위 테스트와 `test_team_results.py`, PASS
- [ ] **Step 4: 커밋** — `fix(spec-distill): git 이 실패한 것을 없는 것이나 레포 밖으로 말하지 않는다`

### Task 17: 승인으로 읽는 글과 미룸 표 (AC13 · AC19)

**Files:**
- Modify: `shared/settings/roadmap_model.py`(`APPROVAL_YES` 738 · `approval_in` · `DATE_RE` 298 · blob 이 없을 때 206) · `SD/scripts/check_bundle_coverage.py`(`deferred_rows`)
- Test: `T/test_roadmap_approval.py` · `T/test_roadmap_model.py` · `T/test_bundle_coverage.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**

승인으로 세는 글: 승인했다 · 승인됐다 · 승인했고 · 승인됐습니다 · 승인받았음 · 승인 받았다 · 승인함 · 승인됨 · 승인 받음 · 「승인됐다」 는 답.
세지 않는 글: 승인됐는지 확인 중 · 승인됐으면 진행 · 승인됐다면 · 승인했다고 가정하면 · 승인됐습니까? · 승인됨? · 승인했는지 · 승인됐다 ? · 「승인됐다」? · 승인했음을 확인하면.
날짜: `２０２６-12-25` 처럼 전각 숫자가 든 줄은 세지 않는다. 정해진 꼴의 줄(`- spec 승인 · <날짜> · …`)은 지금 테스트가 그대로 통과한다.
`cat-file --batch` 가 없는 개체라고 답하면 사유가 「개체가 없다」 이고 「짧게 읽음」 이 아니다.
`deferred_rows`: `## 미룸` 표 뒤 `### 참고` 아래의 표는 미룸 행이 아니다. 표가 없고 `### ` 만 있는 절은 빈 목록이다.

- [ ] **Step 2: 실패를 본 뒤 고친다**

2026-12-26 에 위 글들로 돌려 본 식이다. 부정 구절(`APPROVAL_DENY`)은 그대로 먼저 본다.

```python
_CLOSE = r"」』\"'”’)\]"
APPROVAL_DONE_RE = re.compile(
    r"(?:(?:승인했|승인됐|승인받았|승인 받았)(?:다|고|습니다|음)|승인함|승인됨|승인받음|승인 받음)"
    r"(?![%s]*[가-힣])(?![\s%s]*[?？])" % (_CLOSE, _CLOSE))
```

`DATE_RE` 는 `[0-9]{4}-[0-9]{2}-[0-9]{2}` 다. `APPROVAL_YES` 를 다른 곳에서 쓰는지 보고, 없으면 지운다. 닫는 괄호나 따옴표 뒤에 한글이 이어지는 글(「승인됐다」는)은 규칙대로 세지 않는다.

- [ ] **Step 3: 레포의 기록에서 판정이 바뀌는 줄이 없는지 돌려 본다.** `docs/` 의 모든 `## 지휘 기록` 과 `INTENT.md` 의 결정 기록에서 고치기 전과 뒤의 `approval_in` 을 견준다. 견준 줄 수를 함께 적는다. 0 이면 찾는 식부터 의심한다. 바뀐 줄이 있으면 멈춰 알린다.
- [ ] **Step 4: 통과를 본다** — 위 셋과 `test_roadmap_status.sh` · `test_team_status.sh`, 그리고 `grep -rl roadmap_model plugins/quality-gates/tests` 가 낸 것, PASS
- [ ] **Step 5: 커밋** — `fix(spec-distill): 승인됐는지 묻는 글을 승인으로 읽지 않는다`

### Task 18: 코드 블록 읽기 — 뒤 묶음의 다섯 자리 (#468 · AC12)

**Files:**
- Modify: `shared/settings/roadmap_model.py`(`_heading_indexes` 236 · `_headings` 712 · `section_lines` 762) · `SD/scripts/conductor_ledger.py`(`_heads` 255) · `SD/scripts/check_bundle_coverage.py`(`_outside_fences` 224)
- Test: `T/test_roadmap_model.py` · `T/test_roadmap_approval.py` · `T/test_conductor_ledger.py` · `T/test_bundle_coverage.sh` · `T/test_spec_review_commit_fence.sh`(342행 둘레의 기대값 하나)

- [ ] **Step 1:** Task 9 의 Step 1 – 3 과 같은 차례로 한다. 볼 것은 `## 지휘 기록` · 승인 날짜 · 계획의 task 수다. 네 백틱 블록 안의 승인 줄은 승인이 아니다.
- [ ] **Step 2:** `test_spec_review_commit_fence.sh` 의 닫는 줄 길이가 맞지 않는 견본은 지금의 틀린 읽기에 기대고 있다. 그 기대값만 고치고, 왜 바뀌는지 그 줄 옆에 적는다.
- [ ] **Step 3: 통과를 본다** — 위 다섯과 Task 17 의 Step 4 목록, PASS
- [ ] **Step 4: 커밋** — `fix(spec-distill): 로드맵과 설계문서의 코드 블록을 한 규칙으로 읽는다`

### Task 19: 옛 판의 자료를 읽는 코드를 걷는다 (AC18) — 표의 승인을 받은 뒤

**Files:**
- Modify: `SD/scripts/conductor_state.py`(`RETIRED_SECTIONS` 74 · `OldPrRows` 93 · 271 – 278 · 316 · 336 · 356 – 365) · `conductor_ledger.py`(150 · 191 · 201 · 1121) · `conductor_branch.py`(887 – 901 · 1094 – 1102) · `leader_seat.py`(164 – 178 · 873 – 876) · `merge_check.py`(844) · `roadmap_status.py`(671 – 690) · `qg_review_state.py`(62 – 65 · 325 – 345 · 433 – 454 · 1651) · `roadmap_model.py`(283 · 377) · epic-conductor `SKILL.md` 3절 · `conducting-step-1.md` 5행 · `conducting-resume.md` 63행 · `qg-review.md` 132행 · `conductor-state-branch.md` 의 그 알림 행
- Test: 「지우기 표」 B10

**Interfaces:**
- Produces: `conductor_state.parse_machine` 의 `MachineError` 글 — 절 이름이 `레포 설정` · `시작 승인` 이거나 PR 줄의 칸이 넷일 때만 안내 한 줄이 붙는다. 예외 종류는 하나다.

- [ ] **Step 1: 옛 흔적만 있는 열린 PR 이 있는지 본다.** `gh pr list --state open` 의 PR 마다 상태 파일이 있는지, 본문에 `## qg 리뷰` 가 있는지. 상태 파일 없이 옛 흔적만 있는 PR 이 있으면 `--legacy-trace` 갈래는 이 PR 에서 걷지 않고 알린다.
- [ ] **Step 2: 실패하는 테스트를 쓴다**
  - 「시작 승인」 · 「레포 설정」 절 → `MachineError`, 글에 절 이름과 그 절을 지우라는 안내. 옛 절에 있던 값은 글에 없다.
  - 네 칸 PR 줄 → `MachineError`, 글에 `pr-refresh` 와 `--reset`. 다섯 칸 줄에는 그 안내가 없다.
  - 다른 모르는 절 → 안내가 없다.
  - 두 옛 자료가 함께 있는 파일: 안내대로 절을 지우고 `pr-refresh --reset` 을 돌리면 `claim` 이 0 이다.
  - `roadmap_status.py` 의 사유에 할 일이 한 번만 나온다.
  - `add --section "레포 설정"` 은 종료 코드 2 이고 파일이 바이트까지 그대로다(보안 확인. 기대 글만 바꿔 남긴다).
- [ ] **Step 3: 고친다.** `pr-refresh --reset` 은 남긴다. 지금은 네 칸 줄이 있어도 돌므로(PR 절을 건너뛰고 읽는다) 그 길을 지킨다. 절 이름이 옛것이면 `--reset` 도 멈추는 것이 맞다. `interview_dir` 와 번호 없는 위험 줄은 그대로 둔다. 지운 이름을 `git grep` 으로 찾아 글과 주석에도 남지 않게 한다.
- [ ] **Step 4: 통과를 본다** — `test_conductor_state.py` · `test_conductor_ledger.py` · `test_conductor_branch.py` · `test_conductor_sync.py` · `test_leader_seat.py` · `test_merge_check.sh` · `test_roadmap_status.sh` · `test_roadmap_model.py` · `test_qg_review_state.py` · `test_epic_conductor_skill.sh` · `test_conducting_reference.sh` · `test_qg_review_reference.sh`, PASS
- [ ] **Step 5: 커밋** — `refactor(spec-distill): 옛 판의 기계 상태를 읽는 길을 걷고 고치는 법을 한 줄로 알린다`

### Task 20: 걸음 지시서와 손 절차의 글 (AC14)

**Files:** `SD/references/` 의 `conducting.md` · `conducting-step-1.md` · `-2` · `-4` · `-5` · `-6` · `conducting-manual.md` · `conducting-team.md` · `roadmap-ontology.md`, `qg-review.md`, `conducting-step-3.md`(감사 구절)

| 자리 | 고칠 뜻 | 행 |
|---|---|---|
| step-6 의 4행 | 무시된 파일 가운데 다시 만들 수 없는 것이 있으면 지우기 전에 사용자에게 묻는다 | 31-RC3 |
| step-4 의 7행 | 지우기 전에 `cleanup-check` 를 돌리고 같은 때 묻는다 | 31-RC3 |
| step-6 의 4 · step-4 의 7 | 폴더째 무시된 것은 이름 하나로만 나온다. 다시 만들 수 있는지는 안을 열어 보고 정한다(앞 묶음에서 넘어옴) | 31-RC3 |
| step-1 의 12 · manual 12 | 머지 준비 담당자도 든다 · 「하니스 worktree 폴더 밖」 을 step-4 처럼 `.claude/worktrees/` 밖으로(앞 묶음에서 넘어옴) | 11-RC14 · 30-RC4 |
| manual 20 | 고쳐진 실패를 「재지 않았다」 가 나오는 때를 더한다(앞 묶음에서 넘어옴) | 46-RC1 |
| step-6 의 14행 | `drop` 명령에 `--where "에픽=<에픽>"`. 멈추면 어느 에픽의 줄인지 보고 다시 부른다 | 31-RC8 |
| step-5 의 4행 끝 · 15 · manual 26 | 레포가 판을 머지 때 고르면 그 레포의 절차를 따르고, 아니면 지금처럼 정한다. 이 레포의 도구 이름은 적지 않는다 | E7-E1A |
| step-1 의 4 · 5, step-2 의 2 · 3 · 9, qg-review 88, ontology 39 | 「기다리는 질문」 을 「지금 묻는 질문」 으로. 기계 상태의 절 이름을 가리키는 자리는 그대로 | 11-RC10 |
| ontology 39 | 다시 만들 수 없는 것은 쌓인 기록과 에픽 PR 이다. 속성에 에픽 PR 을 더한다 | 11-RC12 |
| step-1 · step-3 · step-5 | 감사는 걸음 2 의 판단 칸대로 한다는 한 구절씩 | 11-RC16 |
| step-1 의 4 | 종료 코드 3 · 4 의 뜻을 여기 적는다 | 11-RC21 |
| step-1 의 5 | 명령이 낸 것을 보이라고만 적고, 확인 규칙은 걸음 3 을 가리킨다 | 11-RC27 |
| step-1 의 8 | 작업 폴더 칸이 `<서버>:` 로 시작하는 줄은 지우지 않고 그 서버에서 확인한다 | 37-RC2 |
| step-4 의 6 · team 5 | 그 명령은 team 이면 건너뛴다 · 「누가」 칸이 worker 일 때만 보낸다 · 막힌 에픽은 늘 건너뛴다 | 11-RC4 |
| step-5 의 11 · manual 23 | 바탕을 먼저 바꾸라는 지시는 두고, 까닭은 「이 레포에서 닫힌 적이 있다」 로 | 30-RC5 |
| step-5 의 12 | 「그 출력에 확인할 끝이 있으면」 | 36-RC9 |
| step-6 의 4 | 걸음 4 의 치우는 줄을 가리킨다 | 31-RC63 |
| manual 전체 | 남기되 걸음 지시서와 다른 점만 적는다. 같은 규칙은 걸음 지시서를 가리킨다. 다른 자리에 선다는 구절(12행)과 `-R`(21행 — `ledger pr-handoffs` 가 같은 일을 하면 그것을 가리킨다)을 넣는다 | 36-RC13 · 36-RC3 · 11-RC18 · 42-RC6 |
| conducting 5 · 21 · 24 · 25 | 칸 수를 뺀다 · 「끝났다」 뒤의 다음 걸음, 주소를 몰라 보내지 못한 갈래, 묻는 조건을 18행과 같게 | 11-RC22 · 31-RC88 |
| team 3 · 29 · 33 | qg → 관문 → 머지 준비 담당자 → 검수 결과 파일 → PR 열기 차례 한 줄 | 11-RC3 |

- [ ] **Step 1: manual 을 줄이기 전에 줄마다 갈래를 적는다** — 걸음 지시서에 같은 규칙이 있음(어느 줄) · 다른 점 · 여기에만 있음. 「여기에만 있음」 을 지우지 않는다. 손 절차만 읽고도 어느 파일을 열어야 하는지 알 수 있어야 한다.
- [ ] **Step 2: 표대로 고친다.** manual 의 문장을 확인하는 테스트가 깨지면, 규칙이 걸음 지시서에 있는 것은 그 파일을 보게 고친다. 확인을 없애야 하면 멈춰 알린다.
- [ ] **Step 3: 명령을 돌려 본다** — 고친 줄의 명령마다 인자가 `--help` 에 있는지, 종료 코드 설명이 코드와 맞는지.
- [ ] **Step 4: 통과를 본다** — `test_conducting_reference.sh` · `test_conducting_loop.sh` · `test_epic_conductor_skill.sh` · `test_parallel_recommend_docs.sh` · `test_qg_review_reference.sh` · `test_roadmap_ontology.py` · `test_team_docs.py` · `test_walk_docs.py` · `shared/tests/test_conducting_lock_targets.sh`, PASS
- [ ] **Step 5: 커밋** — `docs(spec-distill): 걸음 지시서를 지금 동작에 맞추고 손 절차는 다른 점만 남긴다`

### Task 21: 보내는 글과 형식 정본의 글 (AC14)

**Files:** `SD/references/` 의 `conductor-dispatch.md` · `epic-handoff.md` · `brief-handoff.md` · `redecompose.md` · `team-files.md`, `SD/skills/spec-review/SKILL.md`, `qg-review.md`, `SD/scripts/` 의 `conductor_ledger.py` · `roadmap_status.py` · `team_write.py` · `job_results.py` 머리말, 이 글을 문자 그대로 보는 테스트

| 자리 | 고칠 뜻 | 행 |
|---|---|---|
| dispatch 164 · 183 · 216, epic-handoff 7 · 24, brief-handoff 21, spec-review 761 | `--leader` 의 값에 큰따옴표. `test_walk_docs.py` 의 `MODEL_LINE` 과 `test_model_routing_docs.py` · `test_end_gates.sh` · `test_review_handoff_order.sh` 의 기대 글을 함께 | 41-RC1 |
| dispatch 의 세 틀 끝 문장 | 멈추고 리더에게 돌려보낸다 | 41-RC2 |
| dispatch 23 · 32 | 모델은 agent 정의의 것, 없으면 하위 agent 기본 설정이나 리더의 것. 늘 싣는 것에 리더 모델 줄 | 30-RC12 |
| dispatch 38 · 42 · 163 · 178 · 181 · 214 | 담당자는 고친 파일에 닿는 테스트만 돌리고 전체는 머지 전 대조에서 한 번. 고친 파일을 읽는 락까지 찾아 도는 것은 「닿는 테스트」 에 든다 | 31-RC11 |
| dispatch 61 · 63, step-2 의 3 · 5, step-4 의 3 | 원문 쪽 파일 이름을 `ask-<순번>.md` 로. `test_conductor_dispatch_reference.sh` 166행도 | 31-RC2 |
| dispatch 3 · 143 · 201 | 머지 준비 행을 더한다 · `conducting-step-<n>.md` · 판 번호 말고 다른 예 | 11-RC14 · 11-RC19 · E7-E1B |
| qg-review 7 · 95 · 316 | 이 파일이 부르는 걸음의 대응만 · 파일 이름 · 「같은 길」 을 뺀다 | 11-RC19 · 11-RC20 |
| redecompose 3 · 24 · 46 · 85 · 116 | 「사용자 동의가 있어야 확정 항목을 뒤집는다」 · 그만두면 빈 브랜치와 작업 폴더를 치운다 · 칸 수 대신 `extract` 가 낸 표 그대로 | E7-P23 · 42-RC7 · 11-RC8 |
| team-files 566 · 사유 목록 · 824 | `/code-review` 는 v2.1.333 부터 `REVIEW.md` 도 따른다(2026-12-24 확인) · 빠진 사유와 implement 자리 · 「단계 계산(`team_status.py`)」 | 30-RC1 · 42-RC8 · 11-RC23 |
| dispatch 11 과 담당자 표 · redecompose 28 | 머지 준비 담당자를 더한다 · `default-branch` 에 `--check-remote` 를 붙이고 종료 코드를 가른다(앞 묶음에서 넘어옴) | 11-RC14 · 26-RC27 |
| 스크립트 머리말 | `conductor_ledger.py` 는 `--help` 를 가리킨다 · `roadmap_status.py` 는 형식별로 가르고 `_judge_pr` 로 · 나머지 둘은 이름 | 12-RC5 · 12-RC7 · 12-RC8 · 12-RC11 |

- [ ] **Step 1: 따옴표가 정말 필요한지 재현한다** — `python3 SD/scripts/model_tier.py tier strong --leader Opus 5.6` 은 실패하고 `--leader "Opus 5.6"` 은 된다.
- [ ] **Step 2: 기대 글을 먼저 고쳐 실패를 보고, 표대로 고친다.** `team-files.md` 의 사유 목록은 `team_check` · `job_results` 가 내는 글자에서 뽑아 견준다. t4c 가 `redecompose.md` 의 같은 줄을 고쳤으면 그쪽 글에 우리 뜻만 더한다.
- [ ] **Step 3: 통과를 본다** — `git grep -l` 로 고친 파일 이름을 가진 테스트 모두, PASS
- [ ] **Step 4: 커밋** — `docs(spec-distill): 보내는 글의 모델 이름에 따옴표를 치고 낡은 말을 고친다`

### Task 22: 뒤 묶음의 코드 정리 · 테스트 고침 · 지우기 — 지우기는 표의 승인을 받은 뒤 (AC15)

**Files:**
- 코드: `failed_streak`(job_results 346) · `version_gap`(conductor_ledger 492) · `own_commits`(team_status 172) · `origin_rows`(check_bundle_coverage 477) · `inbox`(team_layout 240) · `conductor_state.py` 28 – 33 의 다시 내보내기를 지운다. 끝난 단계 낱말은 `roadmap_model.RECEIVED` 하나를 쓴다(roadmap_status 79 · conductor_ledger 74 · conductor_branch 49 · control_plane 54 · roadmap_write 374. deferral 133 은 글만). `conductor_ledger.py` 의 세 자리는 `gh_repo.same_repo` 와 `need_holder` 를 부른다.
- 테스트 고침: `T/test_conductor_ledger.py`(`_listed` 의 둘째 정의를 지우고, 횟수를 상태 확인으로 바꾸고, 빠진 세 경우(태그와 원격 브랜치 · `free_bytes` · 에픽 정리가 작업 폴더를 두는지)를 있는 테스트에 더한다 — 31-RC65. 푼 뒤의 표지 상태 한 줄 — 31-RC20) · `T/test_team_status.sh` 888(임시 폴더를 처음 trap 이 지운다) · `T/test_team_coverage.sh` 161(`id -u`) · `test_conducting_loop.sh` · `test_conducting_reference.sh` 머리 주석의 파일 이름
- 지우기: 「지우기 표」 의 B 행(B10 은 Task 19)
- 새로 승인받을 지우기(앞 묶음에서 넘어옴): 원 발견이 댔지만 승인된 표에 없던 확인이다. 처분표의 20-RC21 · 21-RC24 · 20-RC10 · 20-RC11 · 20-RC14 · 22-RC31 · 21-RC25 행에 자리가 있다. 줄 단위 표를 만들어 승인받은 뒤에 지운다.

- [ ] **Step 1: 코드.** 이름마다 Task 12 의 Step 2 처럼 부르는 곳을 다시 찾는다. 테스트를 먼저 옮기고 지운다. 단계 낱말 하나로 모으는 일은 값이 같은 자리만 한다. 뜻이 다르면(「끝남」 만 보는 자리 등) 두고 적는다.
- [ ] **Step 2: 테스트 고침.** 새로 더한 확인은 사본에서 깨뜨려 실패하는지 본다.
- [ ] **Step 3: B5 와 B6 의 차례를 지킨다.** `` `ledger pr-refresh --roadmap <로드맵> --session <세션> --epic <에픽>` `` 조각을 `test_conducting_loop.sh` 73행 `PREMERGE` 의 맨 앞에 더하고 통과를 본 뒤 `test_conducting_reference.sh` 쪽을 지운다. 이 조각은 걸음 5 에 두 번 나오므로 75행의 「한 번」 확인에서는 뺀다.
- [ ] **Step 4: B9 의 남길 단언을 먼저 넣는다.** 계획 · 구현 틀의 `금지: ` 줄이 다섯을 모두 담는지 본다 — 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 사본에서 `git stash` 를 빼면 실패하는지 본 뒤 옛 커밋 견줌을 지운다. 지금 이 견줌 말고는 그 삭제를 아무도 잡지 않는다(2026-12-26 확인).
- [ ] **Step 5: B4 의 견본.** `T/fixtures/roadmap-real/` 에 로드맵 하나 · 묶음 둘 · brief 와 audit 의 필요한 절만 담고, 남길 단언이 그것을 읽게 한다. 라벨의 수를 뺀다. 양성 대조 둘(번호 하나 빼기 · §6 한 글자)은 견본에서 그대로 한다. 같은 기록을 읽는 `test_roadmap_migrate.py` 21행 · `test_roadmap_model.py` 23행 · `test_roadmap_render.py` 20행 · `test_bundle_coverage.sh` 99행도 견본을 읽게 한다. 옛 커밋에서 읽는 것(`test_roadmap_model.py` 의 `PRE`)이 견본으로 바뀌지 않으면 그대로 두고 까닭을 결과 파일에 적는다. 더 있는지는 `git grep -nE 'docs/superpowers/(roadmaps|specs|interview|intent)/20' -- 'plugins/spec-distill/tests/*' 'shared/tests/*'` 로 찾아, 경로 글자만 쓰는 것과 실제로 여는 것을 가른다.
- [ ] **Step 6: 나머지 B 행을 지우고 `docs/removed-tests.md` 에 적는다.** 고친 테스트를 하나씩 돌린다. PASS
- [ ] **Step 7: 커밋** — 코드 · 테스트 고침 · 지우기를 셋으로 나눈다.

### Task 23: 걸음 6 의 넘김 확인 — 견준 뒤 정함 (48-RC7 · 12-RC2)

t4c 의 과제 8 이 `conducting-step-6.md` 의 12 · 13행을 하나로 합친다. 지금은 고칠 글을 정할 수 없다.

- [ ] **Step 1:** t4c 의 과제 8 이 올라왔는지 본다. 올라오지 않았으면 이 과제를 하지 않고 설계의 `## 미룸` 표에 받는 곳과 함께 적는다.
- [ ] **Step 2:** 올라왔으면 셋을 견준다 — 48-RC7 이 말한 것 가운데 남은 것 · 12-RC2 의 「새 형식의 확인 줄은 아직 명령이 없다」 가 아직 사실인지 · 합친 줄이 두 형식에서 다 맞는지. 견준 표를 결과 파일에 적는다.
- [ ] **Step 3:** 남은 것이 글 한두 문장이면 고친다. 명령을 새로 만들어야 하면 #499 로 넘긴다.

### Task 24: 뒤 묶음의 마무리

- [ ] **Step 1:** Task 13 의 Step 1 – 6 을 뒤 묶음의 AC 로 한다. 보고 파일은 `ac-report-back.md` 다. 두 묶음이 한 PR 이면 Task 13 을 건너뛰고 여기서 한 번에 한다.
- [ ] **Step 2:** 처분표의 받는 곳이 「PR 2」 인 115행(부록 「처분표 행의 과제」)과 위 열여섯 항목마다 고친 커밋 · 넘긴 곳 · 하지 않은 까닭 가운데 하나가 있는지 결과 파일에서 센다(AC16). 처분표에 PR 번호를 적는 일은 리더가 한다.

---

## 처분표 행의 과제

처분표에서 받는 곳이 「PR 2」 인 115행이다. 한 줄에 번호가 여럿인 행은 `+` 로 잇는다.

| 과제 | 행 |
|---|---|
| 2 | 31-RC3+34-RC9+38-RC6(지시서의 글은 20) |
| 6 | 34-RC1, 34-RC2, 34-RC3, 43-RC4 |
| 7 | 37-RC7, 36-RC1, 46-RC1, 37-RC6 |
| 8 | 26-RC5, 44-RC1+46-RC3, 15-RC15+26-RC8 |
| 9 · 18 | 31-RC67, 12-RC21 |
| 10 | 11-RC17, 37-RC10, 30-RC4, 31-RC63(걸음 6 은 20), 37-RC1+54-RC16, 37-RC3, 37-RC8, 08-RC16, 12-RC4, 11-RC13, 11-RC14(dispatch 는 21), E7-P23(redecompose 는 21) |
| 11 | 21-RC6, 21-RC14, 36-RC18, 36-RC16, 41-RC13, 43-RC15, 44-RC2, 21-RC26, 46-RC16, 21-RC25 |
| 12 | 12-RC17+20-RC8, 12-RC12, 12-RC13+36-RC11(뒤 파일은 22), 15-RC14, 19-RC6, 20-RC21, 21-RC20+37-RC14, 21-RC24, 20-RC10, 20-RC11+20-RC14, 22-RC8, 22-RC26, 20-RC15, 20-RC18, 20-RC13, 21-RC17, 22-RC31(`test_roadmap_status.sh` 는 22) |
| 15 | 31-RC64, 31-RC8+34-RC11 |
| 16 | 26-RC7, 45-RC2 |
| 17 | 31-RC10, 31-RC5, 새-1 |
| 19 | 14-RC13+14-RC14+14-RC15+12-RC27(편지 절은 12), 14-RC20, 14-RC24 |
| 20 | E7-E1A, 11-RC3+11-RC5, 11-RC4+11-RC6+41-RC10, 11-RC10, 11-RC12, 11-RC16, 11-RC18, 11-RC21, 11-RC22, 11-RC27, 37-RC2+54-RC15, 30-RC5, 36-RC9, 36-RC13+54-RC17+26-RC31, 36-RC3, 42-RC6, 31-RC88 |
| 21 | E7-E1B, 11-RC8, 42-RC7, 41-RC1, 41-RC2, 30-RC12+41-RC3, 31-RC11, 11-RC19, 11-RC20, 30-RC1, 11-RC23+25-RC14+34-RC13, 42-RC8, 31-RC2+34-RC8, 12-RC5, 12-RC7, 12-RC8, 12-RC11 |
| 22 | 13-RC20, 20-RC9, 14-RC3, 12-RC24+26-RC30, 12-RC22, 31-RC65, 31-RC20, 20-RC2, 20-RC19, 28-RC14+20-RC23, 54-RC13+22-RC19, 28-RC15+22-RC15+22-RC20, 22-RC5, 20-RC12, 22-RC32 |
| 23 | 12-RC2+11-RC11+27-RC17+52-RC3 |
| 넘김(t4c) | 45-RC3, 45-RC4 |

## 지우기 표

**승인 전이다.** 사용자가 승인한 행만 Task 12 · 19 · 22 에서 지운다. 줄은 `e1d6b9a6e` 의 것이다. 「깨뜨려 봄」 은 2026-12-26 에 사본에서 그 고장을 심었을 때 남길 테스트가 실패하는 것을 봤다는 뜻이다. 묶음 F 는 앞, B 는 뒤다.

| 번호 | 파일과 케이스 | 지키던 것 | 지우는 까닭 | 지금 지키는 것 | 줄 수 |
|---|---|---|---|---|---|
| F1 | `test_probe_sweep_residue.sh` 전체 · `fixtures/sweep_anchor_fixtures.py` | 걷은 probe 상한의 낱말이 돌아오지 않는 것 | 끝난 정리다. 이름만 적은 자리 셋(`test_brief_no_statement_cap.sh` 51 · `test_saturation_reference.sh` 161 · `test_review_hook_removed.py` 102)도 고친다 | 없음 | 235 |
| F2 | `test_control_plane.sh` 671 의 낱말 `spec-distill:statusline` | README 에 그 낱말이 있는 것 | README 의 은퇴 표만으로 통과한다. 다른 낱말 넷은 남긴다 | 없음 | 낱말 하나 |
| F3 | `test_control_plane.sh` 의 `sp_off`(18 – 20 과 부르는 네 자리) · `test_control_plane.py` 104 – 107 · 206 – 207 | 조사 기록을 모르는 옛 모듈을 만났을 때의 화면 | 그 갈래를 코드에서 함께 걷는다 | 없음 | 12 |
| F4 | `test_epic_conductor_skill.sh` 29 · 31 · 51 – 54 · 109 · 217 · 226 · 229 – 230, 105 의 주석 | 지운 문장이 돌아오지 않는 것 | 되돌아올 길이 없다. 37 – 39(3절이 옛 명령을 직접 부르지 않음)와 111 – 115(읽기 전용 도구, **보안**)는 지금 규칙이라 남긴다 | 없음 | 11 |
| F5 | `test_end_gates.sh` 40 · 41 · 85 · 88 · 89 · 91 · 94 | 지운 문장이 돌아오지 않는 것 | 같다. 커밋이 안 되면 다음 단계를 부르지 않는다는 규칙은 옆의 양의 단언(90 · 92 · 93)이 지킨다 | 없음 | 7 |
| F6 | 같은 파일 99 | 선택지 문단에 「멈춘다」 가 없는 것 | 문단 전체를 견주는 확인과 겹친다 | 같은 파일의 문단 전문 등호 — 깨뜨려 봄 | 1 |
| F7 | `test_parallel_recommend_docs.sh` 38 · 51 | 「1~6」 · 「나머지 셋은」 이 없는 것 | 바로 앞 줄이 지금 글을 확인한다. 설계가 든 141 · 142 는 지금 규칙을 보는 줄이라 뺐다 | 없음 | 2 |
| F8 | `test_qg_review_reference.sh` 594 – 598 · 605 · 612 – 614 · 815 · 820 · 825 | 지운 문장이 돌아오지 않는 것 | 되돌아올 길이 없다. 591 · 599 · 818(지금 규칙)은 남긴다 | 없음 | 12 |
| F9 | `test_conductor_branch.py` 202 – 219 `test_same_verdict_as_the_project_init_hook` | 걷는 project-init 훅과 판정이 같은 것 | E3 이 훅을 지우면 늘 건너뛴다. **E3 이 머지된 뒤에만 지운다** | Task 11 의 새 케이스. 지금 있는 테스트만으로는 부족하다 — 깨뜨려 봄 | 18 |
| F10 | `test_qg_review_reference.sh` 617 – 618 · 620 – 626 · 840 – 843 | README 의 문장 | 사람이 읽는 글이다. 627(`dependencies.md`)은 남긴다 | 없음 | 13 |
| F11 | `test_model_routing_docs.py` 108 – 113 · 116 – 178 · 202 – 210 | 걷은 설정 키의 이름과 옛 문장이 없는 것 | 되돌아와도 해결자가 거절한다 | `test_resolver_rejects_old_key`(180 – 185) — 깨뜨려 봄 | 78 |
| F12 | `test_human_judge.py` 754 – 756 | 관문 표가 설정과 환경을 읽지 않는 것 | 겹친다 | `test_gate_table_reads_no_settings_or_environment` — 깨뜨려 봄 | 3 |
| F13 | `test_conductor_branch.py` 272 – 273 | 위험한 git 명령을 쓰지 않는 것(**보안**) | 같은 낱말 여덟을 두 번 본다. 하나는 남긴다 | 같은 파일 620 – 624 — 깨뜨려 봄 | 2 |
| F14 | `test_session_fixture.py` 85 – 87 · `test_session_record.py` 62 – 66 | 견본에 진짜 이름이 없는 것 · 폴더를 못 읽는 것과 없는 것의 구별 | 같은 훑기와 같은 재료를 두 번 한다. 단언은 하나로 옮겨 다 남긴다 | `test_session_fixture.py` 68 – 71 · `test_session_record.py` 68 – 72 | 8 |
| F15 | `test_review_handoff_order.sh` 245 – 256 · 266 – 282 | 로드맵 에픽 게이트 문단의 문장들. 커밋이 거절되면 리더를 부르지 않는다는 문장이 든다 | 바로 뒤에서 문단 전체를 견준다. 238 – 244 · 257 – 265 · 290 – 293 은 남긴다 | 같은 파일 287 – 288 의 전문 등호 — 깨뜨려 봄(그 문장의 뒤집기 포함) | 29 |
| F16 | 부르는 곳 없는 함수의 테스트: `test_gh_repo.py` 53 – 58 · `test_control_plane.sh` 247 · `test_conductor_ledger.py` 749 · `test_team_rules.py` 88 – 89 를 쓰는 케이스 · `test_session_record.py` 117 · 141 – 143 · 224 · `test_human_lines.py` 55 · `test_legacy_names.py` 62 | 그 함수의 답 | 함수를 지운다. 옮기는 것: 폴더 목록은 `listing_full(...)[:3]`, 규칙 파일은 운영이 부르는 검사, 답 하나는 `answers(...)` 에서 고르기, 「(권장)」 은 글자로, 머리 키는 상수로. 사라지는 것: `slug_from_url` 의 오류 글과 `find` 가 틀린 열쇠에 `None` 을 내는 것 | 옮긴 확인. origin 을 못 읽는 경우는 `parse_origin_url` 의 단언이 남는다 | 사라지는 것 9 |
| F17 | `test_conductor_status.py` 85 – 96 · `test_conductor_sync.py` 621 – 636 | 옛 현황판의 편지 절을 읽고 버리는 것 | 그 갈래를 함께 걷는다. 옛 현황판을 다시 쓰는지 보는 케이스로 바꾼다 | Task 12 의 바꾼 케이스 | 28 |
| F18 | `test_team_status_stub.sh` 115 · 164 | 「이 판은 team 을 계산하지 않는다」 가 없는 것 | 코드에 없는 글이다 | 없음 | 2 |
| F19 | `test_conductor_state_branch_docs.py` 100 – 109 `gone` | 걷은 편지 기능의 낱말이 문서에 없는 것 | 되돌아올 길이 없다. `kept`(secret 두 줄 포함)는 남긴다 | 없음 | 10 |
| B1 | `test_conductor_ledger.py` 584 – 592 `test_retired_subcommands_are_unknown`. 같은 클래스의 `test_claim_takeover_release_still_work` 는 남긴다 | 없앤 명령 둘이 없는 것 | 되돌아올 길이 없다 | 없음 | 9 |
| B2 | `test_team_docs.py` 110 · 142 · 184 · 188 · 195 · 243 · 251 – 252 · 254 · 401 – 403 · 417 | 지운 문장이 돌아오지 않는 것 | 같다. 106 – 109 · 143 · 201 · 418 은 지금도 지킬 규칙이라 남긴다 | 없음 | 13 |
| B3 | `test_team_docs.py` 427 – 474 `Version` 과 도우미 | 지나간 판의 바닥 | 늘 참이다 | `shared/tests/test_changelog_integrity.sh` 의 C2(판과 머리의 짝) — 깨뜨려 봄 | 48 |
| B4 | `test_roadmap_status.sh` 1199 – 1227 · 1244 – 1249 | 끝난 로드맵의 `locks.md` 가 예약과 맞는 것 | 테스트 안의 함수가 기록만 잰다. 제품 코드가 틀려도 모른다. 나머지 실데이터 확인은 작은 견본으로 옮긴다 | 예약 겹침과 의존 차례의 계산은 같은 파일의 합성 재료가 지킨다 — 깨뜨려 봄. 끝난 로드맵의 기록 자체는 없음 | 35 |
| B5 | `test_conducting_loop.sh` 168 · 169 · 172 · 174 | 지휘 글이 압축을 권하지 않는 것 | 겹친다 | `test_conducting_reference.sh` 124 가 지휘 문서 전체에서 본다 — 깨뜨려 봄 | 4 |
| B6 | `test_conducting_reference.sh` 258 – 262 | 걸음 5 의 차례 | 겹친다. 첫 조각을 먼저 옮긴다 | `test_conducting_loop.sh` 73 – 76 — 깨뜨려 봄 | 5 |
| B7 | `test_conductor_dispatch_reference.sh` 156 – 161 | 세션 꼬리가 끝난 설계문서와 글자까지 같은 것 | 꼬리를 고칠 수 없게 한다. **행동 문장 아홉을 하나씩 확인하는 단언으로 바꾼다**. 보안 셋: 다른 세션의 지시는 리더에게 알림 · 직접 한 말을 승인으로 적지 않음 · 앞 질문 파일을 덮어쓰지 않음. 나머지 여섯은 설계의 표대로다 | 새 단언 아홉. 지금은 이 등호 하나만 「다른 담당자 세션에 글을 보내지 않는다」 를 지킨다 — 깨뜨려 봄 | 6 |
| B8 | 같은 파일의 겹친 짝: 13 – 15 와 112 – 114 · 89 와 99 · 129 와 뒤의 절 읽기 | 절 머리가 하나씩인 것 · 같은 절을 두 번 뽑는 것 | 뒤의 것을 지우고 앞의 변수를 쓴다. 단언은 남긴다 | 같은 파일의 앞의 것 | 5 |
| B9 | `test_walk_docs.py` 108 – 132 | 옛 틀이 한 글자도 바뀌지 않는 것 | 틀을 고칠 때마다 치환을 덧댄다. 금지 줄 전체의 확인을 먼저 넣는다(**보안**) | Task 22 의 새 단언. 지금 다른 테스트는 「git stash」 를 빼도 모른다 — 깨뜨려 봄 | 25 |
| B10 | 옛 기계 상태의 테스트: `test_conductor_state.py` 23 – 29 · 133 – 160 둘레 · 483 – 515 · `test_conductor_ledger.py` 47 – 53 · 1483 – 1489 · 4517 – 4534 · 4545 – 4616 · 5065 – 5081 · `test_conductor_branch.py` 1485 – 1505 · `test_conductor_sync.py` 410 – 441 · `test_epic_conductor_skill.sh` 34 의 두 낱말 · 167 – 216 · `test_conducting_reference.sh` 255 · `test_roadmap_status.sh` 1886 – 1893 과 「`--reset` 을 달지 않는다」 넷 · `test_qg_review_state.py` 274 – 301 · `test_qg_review_reference.sh` 773 – 779 · `test_roadmap_model.py` 183 뒤의 한 줄 이력 케이스 | 옛 자료를 읽거나 버리거나 알리는 것 | 그 코드를 함께 걷는다. `pr-refresh --reset` 이 네 칸 줄을 다시 채우는 것과, 옛 절에 쓰기를 거절하는 것(`test_conductor_ledger.py` 5558 – 5589, **보안**)은 기대 글만 바꿔 남긴다. `test_conductor_sync.py` 의 「표지의 알림이 삼켜지지 않는다」 는 `claim` 이 내는 다른 알림이 있으면 그것으로 재료를 바꿔 남기고, 없으면 지운다 | Task 19 의 새 테스트(오류 · 안내 · 되돌이 없음) | 약 290 |
| B11 | `test_conductor_ledger.py` 4146 – 4160 `test_version_gap` | 깔린 판이 옛것임을 아는 것 | 부르는 곳 없는 함수의 테스트다 | 같은 파일의 `VersionReport` — 깨뜨려 봄 | 15 |
| B12 | `test_team_results.py` 399 · 434 · 440 · 446 · `test_leader_seat.py` 163 – 168 · `inbox` 로 경로를 짓는 테스트들 | 실패한 시도의 수 · 내 고침과 남의 고침을 가르는 것 | 함수를 지운다. 시도 수는 `failed_attempts` 의 길이로, 가르기는 `foreign_commits` 의 단언으로, 경로는 `INBOX_DIR` 로 옮긴다. 사라지는 것은 `own_commits` 의 답을 직접 보는 세 줄이다 | 옮긴 확인 | 사라지는 것 3 |
| B13 | `test_roadmap_status.sh` 355 – 356 · 358 – 360 · 362 | README 의 문장 · 옛 안내가 없는 것 | 사람이 읽는 글이거나 되돌아올 길이 없다. 353 · 354 · 361 은 남긴다 | 없음 | 6 |
| B14 | `test_epic_handoff.sh` 79 – 83 · 88 – 90 | team 넘김 줄의 조각들 | 줄 전체를 견주는 확인과 겹친다. 84 – 87 은 남긴다 | 같은 파일 140 의 전문 등호 — 깨뜨려 봄 | 8 |
