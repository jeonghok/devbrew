# 앞단 정비 둘째 PR(원칙 번호 · 낡은 글 · 테스트) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

리더 모델: Opus 5.6

**Goal:** 앞단 글에서 뜻을 풀지 않은 원칙 번호와 낡은 말을 걷고, 값이 없는 테스트를 승인된 표대로 정리하고, 첫 PR 이 넘긴 작은 버그를 고친다.

**Architecture:** 동작을 바꾸는 과제(1–5)를 먼저, 글만 바꾸는 과제(6–10)를 뒤에 둔다. git 의 거부를 「저장소가 아니다」 로 읽는 자리 셋은 한 과제에서 고친다. 글의 글자를 재는 테스트는 그 글을 고치는 커밋에서 함께 고친다.

**Tech Stack:** Python 3 표준 라이브러리(`unittest`) · bash 3.2 · git · 마크다운 skill 글.

**Spec:** `docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md` 의 「PR 2」 절. 처분표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/front-stage-result.md` 의 「PR 2」 행이다. 둘이 다르면 설계를 따른다. 아래의 `28-RC1` 같은 번호는 처분표의 행이고(한 줄에 번호가 여럿이면 하나만 적었고 그 줄 전체를 뜻한다), 고치는 법은 그 행의 「고치는 법」 칸이다. 이 계획은 그 칸에 없는 결정만 적는다.

## Global Constraints

`$SD` 는 설치된 spec-distill 플러그인 폴더다. 이 폴더 · worktree · 스위트 잠금 · `TMPDIR` 의 경로는 리더가 보낸 글에서 얻는다. `$SD` 가 거기에 없으면 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `plugins/installed_plugins.json` 에서 spec-distill 의 `installPath` 다.

**자리와 git**
- 일하는 곳은 리더가 보낸 글의 worktree, 브랜치는 `feature/stale-front-stage-text` 다. 브랜치를 옮기지 않고, 이 worktree 밖의 git 은 조작하지 않는다. #583 의 브랜치와 worktree 는 건드리지 않는다.
- **#583 이 `main` 에 머지되기 전에는 구현도 push 도 시작하지 않는다.** 머지는 리더가 알린다.
- 금지: 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 「확인한 끝」 절과 상태 브랜치 쓰기.
- 커밋은 경로를 지정한다(`git commit -m … -- <경로…>`). 제목은 Conventional Commits, 설명은 한국어. 본문에 `Spec: docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md` 줄, 그 아래에 세션 지침이 정한 끝줄.
- PR · 머지 · 이슈 · 로드맵은 리더와 사용자의 몫이다. 설계문서와 처분표는 고치지 않는다. 틀린 것은 결과 파일에 적는다. 예외는 둘이다 — 과제 11 의 `## 미룸` · `## 지휘 기록`(리더에게 알린 뒤에), 과제 5 의 `conducting-result.md` 한 행(리더가 맡겼다).
- 커밋하는 글에 이 컴퓨터의 전체 경로를 넣지 않는다. 복합 셸 명령은 스크립트 파일로 돌린다. `TMPDIR` 은 레포 밖이어야 한다.

**테스트**
- 테스트를 고치거나 지우기 전에 `docs/testing.md`, 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다. 새 테스트 파일은 만들지 않는다.
- 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때만 시작한다. python 테스트는 `python3 -m unittest <경로>` 로 돌려 「Ran n tests」 의 n 이 0 이 아닌 것을, 셸 테스트는 `bash <경로>` 로 돌려 마지막 요약과 종료 코드 0 을 본다.
- 전체 스위트는 돌리지 않는다. 꼭 필요하면 이 잠금으로만 돌린다: `python3 "$SD"/scripts/suite_lock.py run --lock <보낸 글의 스위트 잠금 경로> --owner e6-plan2 --wait 1800 -- bash -c '<스위트 명령>'`
- 지우거나 합치거나 줄이는 것은 **승인된 표에 있는 것만** 한다 — 설계의 삭제 표 「글과 테스트」 와 과제 4 의 「더한 행」. 그 밖의 것을 줄여야 하면 멈추고 물음 파일로 리더에게 알린다. 지운 확인은 `docs/removed-tests.md` 의 파일 끝에 적는다.
- 버그는 `TMPDIR` 의 시험 레포에서 재현한 뒤 고친다. 변이는 커밋한 뒤 사본에서 하고 `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.

**글과 코드**
- 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 스크립트가 내는 판정 · 실패 · 경고 줄은 여기에 들지 않는다.
- `LC_ALL=C` 로 부른 git 의 오류에 `not a git repository (or any ` 가 있을 때만 「저장소가 아니다」 라고 한다. 그 밖의 실패는 「작업 트리를 확인하지 못했다 — <git 의 말>」 이다.
- 셸 블록은 bash 3.2 에서 돈다. 비ASCII 글자 앞의 변수는 `${v}` 로 쓴다. 낱말 경계는 `git grep -w` 나 `-P` 로 찾는다(`-E` 의 `\b` 는 조용히 0건을 낸다).
- `plugin.json` 의 판은 올리지 않는다. 설치본이 바뀌는 과제는 `plugins/spec-distill/CHANGELOG.md` 의 `## [Unreleased]` 에 적는다. `shared/settings/` · `shared/docreview/` 를 바꾸는 과제 1 · 2 · 8 은 `plugins/quality-gates/CHANGELOG.md` 에도 적는다.
- 줄 번호는 #583 · #585 · #587 을 합친 모습(2026-12-27)에서 잰 것이다. 고치기 전에 지금 코드에서 다시 찾는다. 이미 고쳐졌거나 없어진 행은 PR 번호를 대고 닫는다.

**하위 agent**(구현 · 리뷰를 맡길 때 그 글에 이 문단과 위 제약, 스위트 잠금 줄을 그대로 싣는다)
- superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(등급 키 `strong`), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.
- 띄울 때마다 `python3 "$SD"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 로 모델과 추론 강도를 읽어 Agent 호출의 `model` · `effort` 에 함께 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다.
- 가벼운 등급은 사람이 명시한 일에만, 리더보다 높은 모델은 사용자가 말한 일에만 쓴다.

## 정한 것

사용자 2026-12-27 23:11 「그래」 — 물음 넷 모두 추천대로.

- 실행 방식은 Subagent-driven 이다.
- `migrate-legacy --seed` 를 이 PR 에서 고친다. 설계 「하지 않는 것」 의 「건드리지 않는다」 를 이 버그에만 바꾼다. → 과제 1 · 11
- `roadmap_write.py migrate` 를 지운다. → 과제 5 · 9
- 승인된 삭제 표에 없던 확인 둘을 줄인다. → 과제 4

## Review Focus

1. **git 이 거부한 레포(주인이 다른 폴더)에서 앞단을 부른다** — 「레포가 아니다」 나 「원격을 연결하라」 가 아니라 git 의 말이 나오고, 옛 진행 기록이 지워지지 않는다. → 과제 1
2. **git 이 아닌 폴더에서 앞단을 부른다** — 거부를 가른 뒤에도 지금과 같은 글과 종료 코드가 나온다. → 과제 1
3. **보호 문장에서 번호를 빼다가 지킬 것까지 빠진다** — 문서 리뷰어의 보호 문장에 뜻 셋과 끄기 스위치가 모두 남고, 뒤집는 말을 덧붙이면 테스트가 실패한다. → 과제 7
4. **도는 옛 로드맵의 R · F · P 번호** — 번호를 E 로 하라는 새 문장이 이미 도는 로드맵을 고치게 하지 않는다. → 과제 6
5. **테스트를 지운 뒤 상대 테스트가 실은 그 고장을 못 잡는다** — 합친 행마다 상대가 깨뜨린 사본에서 실패한다. → 과제 4

---

## 과제와 기다림

| 과제 | 바꾸는 것 | 앞에서 기다리는 것 | 파일이 겹치지 않아 나란히 할 수 있는 것 |
|---|---|---|---|
| 0 | 없음(다시 확인) | #583 머지(리더가 알린다) | 맨 먼저 |
| 1 git 의 거부 | 동작 | 0 | 3 |
| 2 로캘 · 홀로 선 CR | 동작 | 1(`raw_source.py`) | 3 |
| 3 이웃 에픽 | 동작 | 0 | 1 · 2 |
| 4 테스트 지우기 | 테스트 | 0 | 1–3 과 겹치는 파일은 `docs/removed-tests.md` 뿐 |
| 5 스크립트의 낡은 것 | 동작 조금 · 설명 | 1 · 2 | 6 |
| 6 낡은 글 | 글 | 3(`spec-review/SKILL.md`) | 5 |
| 7 보호 문장(보안) | 글 | 6(프로필 둘) | 5 |
| 8 원칙 번호 | 글 | 4 · 5 · 6 | — |
| 9 README · 의존 표 | 글 | 5 · 8 | 10 |
| 10 테스트의 낡은 글 | 테스트 | 4 · 8 | 9 |
| 11 끝 확인 | — | 모두 | 맨 끝 |

**함께 도는 PR**

| PR | 겹치는 파일 | 할 일 |
|---|---|---|
| #587 | README · `dependencies.md` · `repo_defaults.py` · `test_end_gates.sh` · `test_review_handoff_order.sh` · `test_review_hook_removed.py` · `test_roadmap_status.sh` · `test_saturation_reference.sh` · `test_brief_no_statement_cap.sh` · `docs/removed-tests.md` 등 | 머지를 기다린다. 줄 번호는 이미 이 PR 을 합친 모습에서 쟀다 |
| #584 | README · `roadmap_write.py` · `roadmap-draft/SKILL.md` · `pr-merge.md` · `test_roadmap_status.sh` · `test_roadmap_write_check.py` · `test_roadmap_draft_skill.sh` · `test_finish_pr_merge.sh` · `test_finish_commit_roadmap.sh` · CHANGELOG 둘 | 과제 4 · 5 · 6 · 9 를 시작할 때 상태를 본다. 머지됐으면 합치고 다시 찾는다. 열려 있으면 리더에게 차례를 묻는다 |
| #592 | `docs/testing.md` · `test_team_write.sh` · `test_spec_review_commit_fence.sh` · `test_finish_pr_merge.sh` · `test_bundle_coverage.sh` · CHANGELOG 둘 | 과제 2 · 10. 건너뛴 확인을 `  SKIP: <이름> — <까닭>` 줄로 찍는 규칙이 들어온다. 고치는 줄은 겹치지 않는다. 머지됐으면 합치고 다시 찾는다 |

과제를 시작할 때마다 `gh pr list --state open` 과 `gh pr diff <번호> --name-only` 로 겹침을 다시 본다.

---

### Task 0: 다시 확인

**받는 AC:** AC12 의 앞 절반

**Files:** 레포 파일은 고치지 않는다.

- [ ] **Step 1: `main` 을 합친다.** #583 이 `MERGED` 인지 `gh pr view 583 --json state` 로 본다. 아니면 멈춘다. `python3 tools/release/merge_pr.py --sync` 로 합친다.

- [ ] **Step 2: 근거를 본다.** 설계 「PR 2」 의 표 셋과 처분표 PR 2 행의 자리를 지금 코드에서 찾는다. 아래가 다르면 멈추고 물음 파일로 알린다.

| 볼 것 | 계획을 쓴 때의 상태 |
|---|---|
| 거부를 가르는 함수 | `state_path.git_tree(cwd)` 가 `(루트, "ok"｜"not_repo"｜"unknown", git 의 말)` 을 낸다. `interview_state.unchecked_tree_reason(path, cwd)` 는 확인 못 했을 때만 git 의 말을 낸다 |
| 고치지 않은 거부 셋 | `repo_defaults._toplevel` · `raw_source.locate_from_state` · `interview_state.cmd_migrate` |
| `state-file.md` | 본문 절 목록에 조사 원문 블록이 없다 |
| `integration-reviewer.md` | `Law 2` 꼬리표가 없다(#587 이 뺐다). 25-RC21 의 이 파일 몫은 #587 로 닫는다 |
| 삭제 표의 상대 | 과제 4 의 「상대가 옮겨 간 행」 표 |

- [ ] **Step 3: 지울 이름을 쓰는 곳을 센다.** HEAD · `origin/main` · 열린 PR 의 끝 · PR 없이 도는 브랜치에서 `git grep -nw <이름> <ref>` 로 찾는다. 이름: `migrated_text` · `cmd_migrate` · `roadmap_write.py migrate` · `interview_dir`(함수) · `resolve_session_id` 의 인자 · fixture 다섯의 파일 이름. 함께 걷는 곳과 끝난 설계 · 계획 · CHANGELOG 말고 있으면 멈춘다.

- [ ] **Step 4: 처분표 행의 원장을 만든다.** `$TMPDIR/rows.md` 에 PR 2 행마다 한 줄(행 번호 · 과제 · 끝난 자리)을 둔다. 과제를 끝낼 때마다 끝난 자리를 채운다.

---

### Task 1: git 의 거부를 「저장소가 아니다」 로 읽는 자리 셋

**받는 AC:** 설계 `## 미룸` 의 PR 2 행 둘(`_toplevel` · `locate_from_state`). 셋째 자리 `migrate-legacy --seed` 는 설계 「하지 않는 것」 이 뺀 길이지만 사용자가 고치기로 했다(「정한 것」). 이 거부 갈래 말고는 그 길을 바꾸지 않는다.

**Files:**
- Modify: `shared/settings/repo_defaults.py`(`_toplevel`) · `plugins/spec-distill/scripts/raw_source.py`(`locate_from_state`) · `plugins/spec-distill/scripts/interview_state.py`(`cmd_migrate`)
- Test: `plugins/spec-distill/tests/test_repo_defaults.py` · `test_raw_source.py` · `test_interview_state.py`

**Interfaces:**
- Consumes: `state_path.git_tree` · `interview_state.unchecked_tree_reason` · `raw_source.StateUnreadable`

- [ ] **Step 1: 재현한다.** `TMPDIR` 의 시험 레포에서 `GIT_TEST_ASSUME_DIFFERENT_OWNER=1` 로 부른다. 계획을 쓸 때 셋 다 재현됐다.

| 명령 | 지금 |
|---|---|
| `repo_defaults.py default-branch --root <레포>` | 「git 레포가 아니다」, rc 3 |
| `raw_source.py locate --interview <brief>`(상태 파일의 `seed:` 가 있는 파일을 가리킴) | `raw-source: LOST seed 파일이 없다`, rc 3 |
| `interview_state.py migrate-legacy --session … --topic t --seed docs/superpowers/interview/<이름>.md` | `seed:` 에 파일 이름만 적고 옛 `state.local.md` 를 지운 뒤 rc 0. git 이 풀려도 원자료를 찾지 못한다 |

- [ ] **Step 2: 실패하는 테스트를 쓴다.** 세 테스트 파일에 거부 케이스 하나와, git 이 아닌 폴더에서 지금과 같다는 짝 하나씩.

| 케이스 | 단언 |
|---|---|
| `test_refused_repo_is_not_called_non_repo` | rc 3 · stderr 에 `작업 트리를 확인하지 못했다` 와 `dubious ownership` · `git 레포가 아니다` 없음. 짝: 저장소가 아닌 폴더는 rc 3 · `git 레포가 아니다` |
| `test_locate_from_state_refused_repo_is_unreadable` | `StateUnreadable` · 글에 `작업 트리를 확인하지 못했다`. 짝: 저장소가 아닌 폴더에서는 지금처럼 `Verdict` |
| `test_migrate_refused_repo_keeps_legacy_file` | `--seed` 를 준 거부에서 rc 2 · 옛 파일의 바이트가 그대로 · 새 상태 파일 없음. 짝: `--seed` 없이 부르면 지금과 같다 |

- [ ] **Step 3: 고친다.**
  - `_toplevel(cwd) -> str`: 실패하면 `LC_ALL=C` 로 git 의 말을 받아 가른다. 거부면 `SettingsError("unreadable", "repo", "작업 트리를 확인하지 못했다: <cwd> — <git 의 말>")`. 종료 코드는 그대로 3 이다. `shared/settings` 는 두 플러그인이 함께 쓰므로 `state_path` 를 들여오지 않는다.
  - `locate_from_state`: `seed:` 갈래에서 `git_tree(str(state.parent))` 가 `unknown` 이면 `StateUnreadable("작업 트리를 확인하지 못했다 — <git 의 말>")`. 부르는 셋(`check_verbatim_coverage.py` · `build_brief_bundle.py` · `raw_source.py` 의 `main`)이 이 예외를 이미 받는다.
  - `cmd_migrate`: 쓰기 전에 `unchecked_tree_reason(a.seed, a.cwd)` 가 말을 내면 「작업 트리를 확인하지 못해 옮기지 않았다 — <git 의 말>」 을 내고 2.

- [ ] **Step 4: 통과를 본다.** 세 테스트와 `test_check_verbatim_coverage.sh` · `test_brief_bundle.sh` · `test_bundle_coverage.sh`(「레포 설정을 읽지 못했다: git 레포가 아니다」 를 잰다) · `test_intent_sync_blocks.sh`.

- [ ] **Step 5: 커밋 둘** — `fix(settings): git 이 거부한 레포를 레포가 아니라고 하지 않는다` · `fix(spec-distill): git 이 거부하면 옛 원자료를 없다고 하거나 옛 기록을 지우지 않는다`

---

### Task 2: 로캘과 홀로 선 CR

**받는 AC:** 없음(첫 PR 이 넘긴 것). 처분표에 행이 없으므로 끝난 자리를 결과 파일에 적는다.

**Files:**
- Modify: `shared/docreview/scripts/docreview_state.py`(`main`) · `plugins/spec-distill/scripts/record_source.py`(`main`) · `raw_source.py`(`_refuse_fenced_decision_heading`)
- Test: `shared/tests/test_docreview_state.sh` · `plugins/spec-distill/tests/test_record_source.py` · `test_raw_source_text.py` · `test_team_write.sh`

- [ ] **Step 1: 재현한다.** 셋 다 재현됐다.
  - 폴더 이름이 한글인 레포에서 `docreview_state.py state-dir-for`: `LC_ALL=en_US.ISO8859-1` 은 `text_encoding_invalid` rc 1, `ko_KR.eucKR` 은 rc 0 이지만 경로가 EUC-KR 바이트다.
  - `## 원문` 에 `- S2 는 빼자` 가 있는 기록으로 `record_source.py check`: UTF-8 이면 rc 4(`UNLOADABLE`), ISO8859-1 이면 `UnicodeEncodeError` rc 1.
  - 여는 줄 · `## 6. 리뷰 결정` · 심은 결정 줄 · 닫는 줄에서 결정 줄과 닫는 줄 사이가 `\r` 하나면 심은 줄이 읽힌다. `\n` 과 `\r\n` 은 거절된다.

- [ ] **Step 2: 실패하는 테스트를 쓴다.** 위 셋을 그대로 케이스로 둔다. 로캘 케이스는 `locale -a` 에 그 이름이 없으면 건너뛰고, 셸 테스트는 `  SKIP: <이름> — <까닭>` 줄을, 파이썬은 `skipTest` 를 쓴다(#592 가 `docs/testing.md` 에 적는 꼴). CR 케이스는 보안 갈래다 — 실패할 때의 글에 심은 문구가 없는 것도 본다.

- [ ] **Step 3: 고친다.** 두 `main` 의 첫 줄에서 stdout 을 UTF-8(`errors="surrogateescape"`)로 정한다. `record_source.py` 는 있는 `state_path.stdout_utf8()` 을 부른다. `_refuse_fenced_decision_heading` 은 닫는 줄을 찾을 때만 `srl.to_newlines` 로 푼 글을 줄로 나눈다. 이 한 자리로 풀리지 않는 꼴을 만나면 코드 블록 규칙을 늘리지 않고 결과 파일에 한계로 적는다.

- [ ] **Step 4: 첫 PR 의 리뷰가 남긴 확인을 채운다.** 모두 `test_raw_source_text.py` 의 지금 코드에서 통과하는 케이스라, 사본의 변이에서 실패하는 것을 본다.

| 더할 케이스 | 이 변이에서 실패해야 한다 |
|---|---|
| 심은 제목 뒤에 「로그 끝」 같은 글 줄만 있으면 결정이 읽힌다 | 닫는 줄이 아닌 것을 닫는 줄로 본다 |
| 심은 블록 뒤에 글이 더 있는 것 · 백틱 다섯 개로 닫은 것 | 닫는 줄을 글의 끝이나 정해진 개수에서만 찾는다 |
| 제목 바로 다음 줄이 닫는 줄이고 결정 줄이 뒤에 온다 → 거절 | `lines[k + 1:]` → `lines[k + 2:]` |

- [ ] **Step 5: `test_team_write.sh` 가 임시 폴더의 링크에 흔들리지 않게 한다.** `T` 를 `mktemp` 다음 줄에서 `T="$(cd "$T" && pwd -P)"` 로 푼다. macOS 기본 `TMPDIR` 은 링크를 거쳐 「저장소가 아닌 폴더: 작업 트리 밖이라고 한다」 가 실패한다. 고친 뒤 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로도 통과하는지 본다.

- [ ] **Step 6: 통과를 보고 커밋 둘** — `fix(spec-distill): UTF-8 이 아닌 로캘과 홀로 선 CR 에서 판결이 틀리지 않는다` · `test(spec-distill): 심은 결정 줄의 남은 꼴과 임시 폴더 링크를 잰다`

---

### Task 3: 이웃 에픽의 「없음」 과 「셀 수 없음」

**받는 AC:** 설계 `## 미룸` 의 PR 2 행 둘(`neighbors` · 로드맵 위치 문단)

**Files:**
- Modify: `plugins/spec-distill/scripts/spec_review_bundle.py`(`neighbors`) · `skills/spec-review/SKILL.md`(「로드맵 속 위치와 이웃 결정」 문단 · 게이트의 「이상 없음」 문단)
- Test: `plugins/spec-distill/tests/test_spec_review_bundle.sh`

- [ ] **Step 1: 재현한다.** `test_spec_review_bundle.sh` 의 픽스처로 두 경우를 돌린다. 계획을 쓸 때는 코드로만 봤다. 재현되지 않으면 고치지 않고 그 사실을 적는다.
  - 의존도 겹침도 없는 에픽 + 위험 번호표만 brief 와 다름 → 지금은 「셀 수 없음」.
  - `origin/HEAD` 를 지움 + 이웃의 설계문서가 기본 브랜치에만 있음 → 지금은 「설계문서가 있는 이웃 에픽 없음」.

- [ ] **Step 2: 실패하는 테스트를 쓴다.** 앞의 경우는 「설계문서가 있는 이웃 에픽 없음」, 뒤의 경우는 「이웃 에픽의 결정 — 셀 수 없음: <사유>」. 지금 있는 케이스(의존 칸이 깨짐 · audit 을 못 읽음 · 찾은 결정은 그대로 냄)는 바꾸지 않는다.

- [ ] **Step 3: 고친다.** 결정을 하나도 못 찾았을 때 「셀 수 없음」 이라 하는 것은 이웃을 세지 못한 때뿐이다. 그런 때는 셋이다.
  1. 상태 계산이 앞에서 멈췄다(`report["handoffs"] is None`) — 사유는 `format_errors`
  2. 기본 브랜치를 모른다(`report["default_branch"] is None`) — 사유는 `unknown_reasons` 의 그 줄
  3. git 읽기가 실패했다(`git.failures`) — 사유는 그 줄

  `SKILL.md` 의 두 문단은 `[spec-distill] 로드맵 속 위치를 보일 수 없다` 줄과 같은 일을 `이웃 에픽의 결정 — 셀 수 없음` 으로 시작하는 줄에도 하게 한다. 문단을 새로 만들지 않고 있는 조건에 더한다.

- [ ] **Step 4: 통과를 본다.** `test_spec_review_bundle.sh` · `test_review_handoff_order.sh` · `test_team_review_entry.sh`.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 이웃 에픽을 세지 못한 때와 없는 때를 가른다`

---

### Task 4: 테스트 지우기와 합치기

**받는 AC:** AC12

**Files:** 설계의 삭제 표 「글과 테스트」 가 든 테스트와 fixture · `docs/removed-tests.md`. `test_roadmap_migrate.py` 는 과제 5 가 지운다.

- [ ] **Step 1: 상대를 먼저 본다.** 합치는 행마다 사본에서 대상 코드를 깨뜨려 상대 테스트가 실패하는지 본다. 잡지 못하는 행은 지우지 않고 결과 파일에 적는다. 계획을 쓴 때와 자리가 달라진 행은 이렇다.

| 지우는 것 | 승인된 표의 상대 | 지금 상대 |
|---|---|---|
| `test_interview_state_flow.sh` 의 단언 넷(`c1` 의 둘 · `c3` 의 「origin/HEAD 없음」 둘) | `test_finish_commit_roadmap.sh` 182–185 · 200–204 | 같은 파일의 `# 5. 기본 브랜치` 와 `nohead` 케이스. `c3` 은 「BRIEF 가 비면」 케이스가 쓰므로 만드는 줄은 둔다. 첫 PR 전후로 생긴 `c2` · `c2m` · `c2i` · `c2l` 짝은 둔다 |
| `test_handoff_design_mode.sh` 109–110 | `test_distortion_devices.sh` 75 | 같은 파일 67행 |
| `test_decompose_surface.sh` 의 `DLINE` 단언 | `test_entry_guidance` | `test_entry_guidance.sh` 18행 |
| `test_plain_gate_templates.sh` 의 꺾쇠 자리표 단언 | `test_review_handoff_order.sh` 349 · 137–139 | 같은 파일 334 · 144–146행 |
| `test_request_framing_entry.sh` 의 B1 · B2 · B3 · B5 · B9 | `test_intent_sync_blocks.sh` 68–72 · 81–88 · 186 | 같은 파일의 「커밋:」 · 「다시 돌기」 · 「기준: 기본 브랜치(이미 커밋돼 있음)」 · 「기준: detached HEAD」 · 「git 아님: 커밋 블록」 |

- [ ] **Step 2: 확인을 옮기는 커밋을 먼저 한다.** `test_check_verbatim_coverage.sh` 의 `check_brief.py` 이름 목록에 `state.local.md` · `state-root` 를, `test_table_defect_stays_unknown_after_ok_risk` 에 사유 「`## 분해안` 절이 없다」 를 더한다.

- [ ] **Step 3: 승인된 표대로 지운다.** 행: 53-RC1 · 19-RC5 · 19-RC9 · 19-RC12 · 19-RC17 · 19-RC18 · 19-RC20 · 19-RC21 · 19-RC22 · 19-RC25 · 19-RC27 · 20-RC3 · 20-RC16 · 20-RC20 · 21-RC19 · 21-RC21 · 21-RC22 · 21-RC23 · 22-RC4 · 22-RC6 · 22-RC10 · 22-RC18 · 22-RC23 · 22-RC24 · 22-RC25 · 22-RC27 · 22-RC30.
  - `test_stage_prose_trim.sh` 는 번호가 남아야 통과하는 두 줄만 지운다. 번호를 찾는 스캐너와 그 양성 대조는 둔다.
  - `general-purpose` · `allowedTools` · 링크와 경로를 막는 케이스 · 훅과 명령의 부재는 둔다.
  - `test_stale_terms.sh` 의 개수 39 는 남은 항목 수로 고친다.

- [ ] **Step 4: 더한 행 둘을 줄인다.** 사용자가 승인했다(「정한 것」).

| 더한 행 | 판정 | 까닭 |
|---|---|---|
| `test_brief_no_statement_cap.sh` 의 C1 주석 등호 단언(19-RC26) | 줄임 — 「모델이 쓴 요약」 이 든다는 것만 | 주석 한 줄 전체를 글자로 문다. 줄이면 그 주석에 다른 말로 적은 길이 상한(`max 200 chars` 같은 것)은 잡지 못한다. 긴 statement 가 실제로 통과하는지는 같은 파일의 층 3 이 잰다. `docs/removed-tests.md` 에 이 잃는 것을 그대로 적는다 |
| `test_rereview_cap_consistency.sh` 의 `CAP_RE` 가운데 `REREVIEW_CAP = [0-9]+`(21-RC7) | 줄임 | 이 꼴로 적힌 자리가 없다. 그 상수는 `docreview_state.py` 에서 숫자가 아니라 `DEFAULTS` 를 읽고, 이 테스트는 그 파일을 읽지 않는다(사본에서 상수를 5 로 바꿔도 통과했다). 엔진 기본값은 같은 파일의 1 이 `docreview_config.py` 에서 잰다 |

- [ ] **Step 5: 기록하고 통과를 본다.** 상대 없이 사라진 확인마다 `docs/removed-tests.md` 끝에 한 줄. 고친 파일을 하나씩 돌리고, 지운 파일을 `# guards:` 의 유일한 대상으로 삼던 테스트가 없는지 본다.

- [ ] **Step 6: 커밋 둘** — `test(spec-distill): 남길 확인 둘을 상대 테스트로 옮긴다` · `test(spec-distill): 겹치거나 지키는 것이 없는 확인을 승인된 표대로 걷는다`

---

### Task 5: 스크립트의 낡은 것

**받는 AC:** AC11 · AC12

**Files:**
- Modify: `plugins/spec-distill/scripts/` 의 `state_path.py` · `roadmap_write.py` · `check_brief.py` · `build_brief_bundle.py` · `hook_common.py` · `raw_source.py` · `roadmap_render.py` · `roadmap_draft_entry.py` · `record_source.py` · `seed_review_log.py` · `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md`(한 행)
- Delete: `plugins/spec-distill/tests/test_roadmap_migrate.py`
- Test: `test_state_path.sh` · `test_roadmap_write.sh` · `test_check_brief.sh`

- [ ] **Step 1: 부르는 곳이 없는 코드를 걷는다.**
  - `roadmap_write.py migrate`(11-RC25) — 명령 · `migrated_text` · 테스트 파일. README 줄은 과제 9. `LiveRoadmap` 확인이 사라지는 것을 `docs/removed-tests.md` 에 적는다. 같은 커밋에서 E7 처분표 `conducting-result.md` 의 12-RC14 · 11-RC24 행을 고친다 — `migrate` 몫을 「지움 — E6 둘째 PR, 사용자 2026-12-27」 로 바꾸고, 그 행의 다른 명령은 그대로 둔다. #587 도 이 파일을 고치므로 그 PR 이 머지된 뒤에 한다.
  - `state_path.interview_dir()`(13-RC18) — 설명은 `intent_dirs()` 를 가리킨다.
  - `resolve_session_id()` 의 늘 비어 있는 인자(13-RC19) — 실패 글은 「세션 id 를 환경 변수에서 찾지 못했다」. 이 글을 재는 테스트가 있으면 함께 고친다.

- [ ] **Step 2: 설명을 지금 동작에 맞춘다.** 처분표의 고치는 법대로: 13-RC12 · 13-RC16 · 13-RC15 · 26-RC17 · 13-RC2 · 13-RC4 · 13-RC21 · 43-RC3 · 12-RC10 · 12-RC9 · 09-RC26. 첫 PR 의 리뷰가 남긴 둘도 여기서 고친다.
  - `record_source.py` 의 `check` 설명 — 절대경로로 부르면 거부일 때도 「없다」 가 나온다는 것을 적는다.
  - `seed_review_log.py` 의 머리 — 마지막 절에 심긴 제목은 순서 검사가 아니라 따로 둔 확인이 잡는다고 적는다.

- [ ] **Step 3: 통과를 본다.** 위 세 테스트와 `test_roadmap_render.py` · `test_roadmap_write_check.py` · `test_roadmap_draft_entry.py` · `test_check_brief_frontmatter.py`. `git grep -nw` 로 걷은 이름이 산 파일에서 0건이다.

- [ ] **Step 4: 커밋 둘** — `refactor(spec-distill): 부르는 곳이 없는 명령과 함수를 걷는다` · `docs(spec-distill): 스크립트 설명을 지금 동작에 맞춘다`

---

### Task 6: 낡은 글

**받는 AC:** AC11 · AC13

**Files:**
- Modify: `plugins/spec-distill/` 의 `skills/{context-build,intent-sync,reviewing-brief,spec-review,roadmap-draft}/SKILL.md` · `skills/context-build/references/{finishing,state-file,state-migration,steelman,record-input,seed-input}.md` · `skills/roadmap-draft/references/pr-merge.md` · `references/{proceed-gate,existing-first,compression}.md` · `references/existing-first.NOTICE.txt` · `references/docreview-profiles/{brief,design-doc}.md` · `templates/{roadmap-template,interview-audit-template}.md`
- Test: `test_stage_prose_trim.sh` · `test_conducting_interview_stage.sh` · `test_roadmap_write.sh` · `test_roadmap_draft_skill.sh`

- [ ] **Step 1: 새 로드맵의 번호(새-1 · AC13).** `roadmap-draft/SKILL.md` 의 `## 3. 분해안 표` 의 번호 문장을 이 글로 바꾼다: 「번호는 `E<숫자>` 다(보기: `E1` · `E2`, 먼저 확인할 일도 E 로). 이미 도는 로드맵의 R · F · P 번호는 그대로 둔다.」 번호를 읽는 스크립트는 바꾸지 않는다. `test_roadmap_draft_skill.sh` 에 이 문장의 두 뜻을 재는 짧은 확인(`E<숫자>` · `그대로 둔다`)을 두고, 문장을 지운 사본에서 실패를 본다.

- [ ] **Step 2: 로드맵 틀(08-RC17 · 08-RC1).** 「`references/conducting.md` 끝 절」 을 `references/conducting-manual.md` 로 바꾼다. 「실행 방식은 …」 · 「머지는 사용자가 승인한다」 두 줄은 「실행 방식과 머지의 승인은 리더의 지휘 절차를 따른다.」 한 줄로 바꾼다. 생성기에 갈래를 더하지 않는다. 해시 단언은 과제 4 가 이미 지웠다.

- [ ] **Step 3: 나머지 행을 고친다.** 처분표의 고치는 법대로: 43-RC10 · 31-RC85 · 31-RC17 · 35-RC7 · 09-RC6 · 09-RC5 · 09-RC10 · 41-RC9 · 25-RC18 · 09-RC17 · 09-RC19 · 09-RC4 · 09-RC21 · 09-RC20 · 09-RC16 · 25-RC3 · 10-RC11 · 10-RC20 · 10-RC19 · 06-RC6 · 06-RC10 · 37-RC13 · 26-RC33 · 10-RC13. 고치는 법만으로 정해지지 않는 것은 이렇다.

| 행 | 결정 |
|---|---|
| 31-RC85 | 뒤 라운드의 답이 이긴다는 규칙은 지금 `record-input.md` 의 표에만 있다. 두 프로필의 「첫 칸 읽는 법」 곁에 한 문장씩 둔다 |
| 25-RC18 | `test_stage_prose_trim.sh` 의 `KS_SENT` 는 끄기 스위치 문장 전체를 무는 보안 확인이다. 글과 같은 커밋에서 이름만 바꾸고(`R2 의 landscape 확인` → `landscape 확인`) 변이 넷과 양성 대조를 다시 본다 |
| 09-RC16 | 「이 릴리스」 를 고치면 `test_conducting_interview_stage.sh` 의 「이 릴리스가 바꾼 키(…」 확인도 같은 커밋에서 새 글로 바꾼다. 키 이름을 재는 부분은 둔다 |
| 25-RC3 | 「오직 design doc」 을 「brief 와 설계문서」 로. 제목의 `Law 2` 는 과제 8 |
| 06-RC10 · 10-RC19 | `spec-review` 의 목록에서는 `record-findings` · `observe-diff` 만 뺀다. `log-decision` 은 그 skill 이 실제로 쓴다. `reviewing-brief` 의 목록에서는 셋을 모두 뺀다 |
| 26-RC33 | 후보 고르기 블록의 두 멈춤 글 뒤에, 다음 블록의 멈춤 글과 같은 「리뷰 없이 끝났다 — …」 를 붙인다 |
| 10-RC13 | 두 skill 의 「라운드 4 이상」 을 「상한 뒤의 라운드」 로. README 는 과제 9 |

- [ ] **Step 4: 첫 PR 의 리뷰가 남긴 글 넷.**
  - `seed-input.md` — 「원자료의 경로」 와 「이 audit 경로」 를 한 이름으로 부른다.
  - `reviewing-brief/SKILL.md` — 「적힌 건너뜀 줄은 구조 검사가 막는다」 를 「나눈 일이면」 으로 좁힌다. 진입 펜스의 마무리 줄은 까닭을 단정하지 않고 위 사유를 가리킨다.
  - `pr-merge.md` — 기록이 늘 같은 폴더에 있다는 주석을 고친다. 세는 법은 바꾸지 않는다.
  - `finishing.md` — 「위의 두 갈래」 를 그 이름(git 저장소가 아님 · 작업 트리를 확인하지 못함)으로 쓴다.

- [ ] **Step 5: 통과를 본다.** 위 네 테스트와 `test_distortion_devices.sh` · `test_reviewing_brief_skill.sh` · `test_proceed_gate_adopters.sh` · `test_end_gates.sh` · `test_rereview_cap_consistency.sh` · `shared/tests/test_docreview_profiles.sh`.

- [ ] **Step 6: 커밋 둘** — `docs(spec-distill): 새 로드맵의 번호를 E 로 통일한다` · `docs(spec-distill): 앞단 글을 지금 동작에 맞춘다`

---

### Task 7: 문서 리뷰어의 보호 문장(보안)

**받는 AC:** AC9 의 보호 문장

**Files:**
- Modify: `plugins/spec-distill/references/docreview-profiles/brief.md` · `design-doc.md`
- Test: `plugins/spec-distill/tests/test_distortion_devices.sh` · `test_overdesign_rubric.sh` · `test_raw_source_profiles.sh`

- [ ] **Step 1: 테스트의 기대 글을 먼저 바꾼다(53-RC4).** 두 프로필의 문장은 이 글이다: 「모호한 채로 구현에 들어가지 못하게 멈추는 게이트 · 쓰는 쪽과 리뷰하는 쪽의 분리(리뷰어의 읽기 전용 도구 제한 포함) · 배운 것을 그 동작을 내는 자리에 남기는 규칙 · 끄기 스위치는 어떤 모드에서도 안 자른다.」 세 테스트는 지금 `Law 1·2·3` 을 재는 자리에서 이 문장을 잰다.

- [ ] **Step 2: 실패를 보고 두 프로필을 고친다.**

- [ ] **Step 3: 깨뜨려 본다.** 사본에서 저마다 세 테스트 가운데 하나 이상이 실패한다: 네 가지 가운데 하나를 지우기 · 「다만 간결 모드에서는 자를 수 있다」 를 문장 뒤에 덧붙이기 · 「안 자른다」 를 「자른다」 로 뒤집기 · 「끄기 스위치」 를 다른 낱말로 바꾸기. 덧붙이기를 아무도 잡지 못하면 `test_raw_source_profiles.sh` 의 확인을 줄 전체의 등호로 바꾼다. 양성 대조로 고치지 않은 사본이 통과한다.

- [ ] **Step 4: 커밋** — `docs(spec-distill): 문서 리뷰어가 지킬 것을 번호가 아니라 뜻으로 적는다`

---

### Task 8: 원칙 번호 풀기

**받는 AC:** AC9

**Files:**
- Modify: 설계 「원칙 번호」 표의 네 skill · reference 여덟 · 틀 둘 · agent 여섯(`integration-reviewer` 는 #587 이 끝냈다) · `check_brief.py` · `check_verbatim_coverage.py` · `shared/settings/brief_body.py`
- Test: 그 표의 짝 테스트 가운데 README 를 재는 것 말고 모두

- [ ] **Step 1: 자리를 다시 센다(28-RC1 · 25-RC21).** `git grep -nP '\bLaw [123]\b|\bAP?\d{1,2}\b|\bP\d{1,2}\b'` 를 위 파일에 돌려 `$TMPDIR/numbers.txt` 에 둔다. 빼는 것: `steelman*.md` 의 전제 번호 `P1..Pn` · 코드 이름 `P21_PLACEHOLDER_RE` · 절 제목 `## Principles Instantiated` · 지휘 문서와 `team_write.py` · `redecompose.md`(E7) · 문서 리뷰어 셋(E5). `owner_record.py` 와 `proceed-gate.md` 의 `P<n>` 은 하나씩 열어 원칙 번호인지 본다.

- [ ] **Step 2: 글과 짝 테스트를 같은 커밋에서 고친다.** 번호를 빼고, 곁에 뜻이 없으면 설계 표의 뜻을 적는다(P17 · P21 · P23 · AP2). 다른 번호는 그 줄이 말하는 규칙을 그 자리에 적는다. 짝 테스트가 표지로 쓰는 줄은 이렇게 정한다.

| 지금 | 고친 뒤 | 짝 테스트 |
|---|---|---|
| `finishing.md` 의 `**AP2 polite-stop 금지**` | `**polite stop 금지**` | `test_end_gates.sh` |
| `intent-sync/SKILL.md` · `spec-review/SKILL.md` 의 `**polite stop 금지 (AP2)**` | `**polite stop 금지**` | `test_request_framing_entry.sh` · `test_review_handoff_order.sh` |
| `proceed-gate.md` 의 `## 재결정 규약 (P23)` | `## 재결정 규약` | `test_decompose_surface.sh` · `test_proceed_gate_adopters.sh` |
| `state-file.md` 의 「P21 secret placeholder 치환」 | 「비밀값을 가림표로 바꾸는 치환」 | `test_interview_state_flow.sh` · `test_check_verbatim_coverage.sh` 의 C2(그 줄을 찾아 가림표 이름을 뽑는다) |
| `check_verbatim_coverage.py` 의 「P21 placeholder 관여」 | 「비밀 가림표가 있어 검사하지 못했다」 | `test_check_verbatim_coverage.sh` 의 넷 |
| `check_brief.py` 의 「Law 2 분리 리뷰」 | 「분리 리뷰」 | `test_brief_review_ng3.sh` |
| `interview-brief-template.md` 의 C1 주석 | 「모델이 쓴 요약. 비밀값은 가림표로 바꾼다」 | `test_brief_no_statement_cap.sh`(과제 4 에서 줄임) |

  확인이 약해지는 고침은 하지 않는다. 표지를 바꾼 테스트마다 그 문단을 지운 사본에서 실패를 한 번 본다. 비밀값과 믿지 않는 입력을 재는 확인은 보안 갈래라 변이 넷을 본다.

- [ ] **Step 3: agent 의 꼬리표를 뺀다.** `Law 2` · `P12` · `P17` · `R6` · `AC4` · `C5` 만. 「read-only by design」 · 「사용자가 결정합니다」 같은 말과 `tools:` 줄은 그대로 둔다. `git diff` 에 `tools:` 줄이 없는 것을 본다.

- [ ] **Step 4: 통과를 본다.** 짝 테스트 · `test_stage_prose_trim.sh` · `test_brief_agents.sh` · `test_web_kill_switch.sh` · `shared/tests/test_writer_trust_notice.sh` · 줄 수 상한 테스트. Step 1 의 명령이 뺀 것 말고 0건이다.

- [ ] **Step 5: 커밋 셋** — skill 과 reference · 틀, 스크립트, agent 로 나눈다. `docs(spec-distill): …` 제목에 번호를 뜻으로 바꿨다고 적는다.

---

### Task 9: README 와 의존 표

**받는 AC:** AC9 · AC11

**Files:**
- Modify: `plugins/spec-distill/README.md` · `plugins/spec-distill/dependencies.md`
- Test: `test_readme_sync.sh` · `test_brief_review_meta.sh` · `test_roadmap_status.sh` · `test_rereview_cap_consistency.sh` · `test_check_deps.sh` · `shared/tests/test_writer_trust_notice.sh`

- [ ] **Step 1: 짝 테스트의 표지를 먼저 바꾼다(25-RC24).**

| 테스트 | 지금 찾는 것 | 바꿀 것 |
|---|---|---|
| `test_readme_sync.sh` 의 agent 목록 | `**AP9 (Subagent spray)**` | `**Subagent spray**`. 이름과 수를 `agents/` 와 견주는 것은 둔다 |
| 같은 파일의 brief 자리 | `^- \*\*Law 2` 줄 | `^- \*\*분리 리뷰(brief 자리)`. 세 이름을 함께 대는 확인은 둔다 |
| `test_brief_review_meta.sh` | 절 안의 `Law 2` | 절 안의 `분리 리뷰` |
| `test_roadmap_status.sh` 의 한계 순서 | `P21` 이 든 줄 | `상태 폴더 쓰기의 링크` 가 든 줄 |
| `test_writer_trust_notice.sh` | 제목 끝의 `(P21)` · `(P14)` | 번호 없는 제목 |

- [ ] **Step 2: `## Principles Instantiated` 절에서 번호를 뺀다.** 절 제목은 둔다(`docs/plugin-authoring.md` 가 요구한다). 소제목은 「분리 리뷰와 게이트」 · 「지키는 규칙」 · 「로드맵에서 가져온 것」 · 「피하는 것」 으로 하고, 줄 머리의 번호만 떼고 규칙 문장은 그대로 둔다. 번호 말고 이름이 없는 줄은 그 줄의 첫 문장을 이름으로 쓴다. 그림 두 곳(「Law 1」 · 「Law 2 분리 리뷰」)도 고친다. 「재리뷰 상한 2」 는 두 자리 모두 남긴다.

- [ ] **Step 3: 낡은 줄을 고친다.** 처분표의 고치는 법대로: 08-RC3 · 29-RC2 · 08-RC11 · 08-RC8 · 08-RC12 · 08-RC13 · 08-RC9 · 08-RC6 · 08-RC15 · 08-RC7 · 29-RC4 · 29-RC5 · 새-2 · 10-RC13(README) · 11-RC25(README 의 `migrate`). 결정이 필요한 것은 이렇다.
  - 08-RC2 — 「지휘 절차는 아직 옛 형식(묶음 파일)을 쓰고, 새 형식을 기본으로 켜는 일은 지휘 절차 개편이 합니다」 를 뺀다. #584 가 같은 줄을 고친다. 머지됐으면 그 PR 의 글을 두고 남은 낡은 말만 뺀다.
  - 29-RC5 — `state_path.py` 의 「시험용」 주석도 함께 고친다.
  - 새-2 — README 세 자리. 처분표 밖의 `dependencies.md` 에는 project-init 이 없다.

- [ ] **Step 4: 통과를 본다.** 위 여섯 테스트와 `plugins/quality-gates/tests/test_plain_readme.sh` · `shared/tests/test_switch_tables.sh`. README 에 `\bLaw [123]\b` · `\bA?P\d+\b` 가 0건이다.

- [ ] **Step 5: 커밋 둘** — `docs(spec-distill): README 의 원칙 번호를 뜻으로 바꾼다` · `docs(spec-distill): README 와 의존 표를 지금에 맞춘다`

---

### Task 10: 테스트의 낡은 글과 작은 고장

**받는 AC:** AC11

**Files:** `plugins/spec-distill/tests/` 의 아래 행이 든 파일 · `shared/tests/test_docreview_profiles.sh`

- [ ] **Step 1: 확인이 바뀌는 행을 고친다.** 고친 확인이 실패하는 것을 한 번씩 본다.

| 행 | 고친 뒤 실패해야 하는 것 |
|---|---|
| 19-RC1 | 새 의도 폴더의 `context-brief` 하나에 문법 밖 줄을 심은 사본 |
| 19-RC13 | `references/` 에 없어진 이름을 심은 사본 |
| 19-RC30 | audit 틀에서 일곱째 절 제목을 뺀 brief 가 거절되지 않게 바꾼 `check_brief.py` |
| 21-RC1 | `commands/intent-sync.md` 를 만든 사본 |
| 21-RC2 | 여섯째 걸음을 지운 사본. 지금은 통과한다(재현됨) |
| 41-RC11 | zsh 로 돌렸을 때 지금은 실패하고 고친 뒤 통과한다 |
| 46-RC11 | `uv-*.lock` 밖의 파일을 임시 폴더에 남기는 사본. 까닭을 적고 닫아도 된다 — 그때는 결과 파일에 까닭을 적는다 |
| 20-RC25 · 22-RC22 | `--emit-scanned` 출력에 더한 파일이 있다 |

- [ ] **Step 2: 주석 · 준비 코드만 바뀌는 행을 고친다.** 19-RC7 · 19-RC8 · 19-RC10 · 19-RC11 · 19-RC15 · 19-RC19 · 19-RC24 · 19-RC26 · 20-RC1 · 20-RC4 · 20-RC22 · 20-RC24 · 21-RC7 · 21-RC10 · 21-RC13 · 22-RC7 · 22-RC9 · 22-RC11 · 22-RC14 · 22-RC28 · 24-RC31. 밀린 줄 번호는 새 번호로 바꾸지 않고 파일 이름과 확인의 이름으로 가리킨다.

- [ ] **Step 3: 첫 PR 의 리뷰가 남긴 것.**
  - 설명만: `test_finish_pr_merge.sh`(「옛 seed 로 새로 시작」) · `test_interview_state.py` 의 도우미(링크가 아니라 폴더만 만든다) · `test_reviewing_spec_entry_fence.sh`(없는 「판결 줄」) · `test_seed_review_log.sh`(제목 목록은 손으로 적었다 · 도우미는 거절 사유를 낸다).
  - `test_team_sync.sh` 의 늘 통과하는 부재 확인 — 찾는 글자를 지금의 거절 머리로 바꾼다. 지우지 않는다.
  - `test_spec_review_commit_fence.sh` 를 `GIT_CONFIG_GLOBAL=/dev/null` 로 돌려 컴퓨터의 git 설정을 타지 않게 한다.

- [ ] **Step 4: 통과를 보고 커밋 둘** — `test(spec-distill): 빠뜨리던 자리를 재게 한다` · `test(spec-distill): 테스트의 설명을 지금 확인에 맞춘다`

---

### Task 11: 끝 확인과 전체 리뷰

**받는 AC:** AC9 · AC11 · AC12 · AC13 의 마지막 확인

- [ ] **Step 1: 남은 것을 찾는다.** 과제 8 · 9 의 번호 명령이 뺀 것 말고 0건(AC9). 과제 0 Step 3 의 이름이 산 파일에서 0건(AC12). `$TMPDIR/rows.md` 의 모든 행에 끝난 자리가 있다(AC11). 처분표에 적는 것은 리더의 몫이므로 결과 파일에 그대로 싣는다.

- [ ] **Step 2: 판과 기록을 본다.** `git diff origin/main --name-only` 에 `plugin.json` 이 없다. 두 `CHANGELOG.md` 에 `## [Unreleased]` 가 있다. 지우거나 줄인 확인이 승인된 표에 있고, 상대 없이 사라진 것은 `docs/removed-tests.md` 에 있다.

- [ ] **Step 3: 브랜치 전체를 리뷰한다.** 리뷰 글에 설계의 `## Acceptance Criteria` 를 그대로 싣는다. AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐)로 답하게 해 git 이 추적하지 않는 `$TMPDIR/ac-report.md` 에 적는다. AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC8 · AC10 · AC14 는 #583 이 받았으므로 그 자리가 이 PR 뒤에도 그대로인지 본다. 함께 묻는다.
  - 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는가. 같은 것을 다시 만들지 않았는가(`git_tree` · `stdout_utf8` · `to_newlines` · `unchecked_tree_reason`).
  - 비밀값 · 믿지 않는 입력 · 리뷰어의 도구 제한에 관한 문장의 범위가 줄지 않았는가. 앞뒤 글을 나란히 놓고 답한다.
  - 과제 사이의 이음매: 과제 3 의 「셀 수 없음」 줄을 읽는 글 · 과제 8 이 바꾼 표지를 찾는 다른 테스트.

- [ ] **Step 4: AC 보고를 검사한다.** 미룸 · 빠짐과 리뷰 뒤로 미룬 것, 아래 「넘기는 것」 을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 이 PR 이 끝낸 PR 2 행 일곱은 끝난 커밋을 적는다. `## 지휘 기록` 에는 아래 두 줄을 더한다. 둘 다 리더에게 알린 뒤에 한다. PR 을 열기 전에 `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md $TMPDIR/ac-report.md` 를 돌리고 경고를 고치지 않고 보인다. 전체 스위트 · push · PR · 머지는 리더가 정한다.

  > - 코드 블록 안의 `## 6` 을 가르는 규칙이 바뀌었다 · #583 · 「설계」 의 새-3 행과 「있는 것 검토」 는 `section6.fence_spans_in` 으로 구간을 잰다고 적었지만, 목록과 HTML 안의 표시가 그 판정을 뒤집어 쓰지 않는다. 지금은 제목 앞에 코드 블록 표시가 있고 뒤에 닫는 꼴의 줄이 있으면 거절한다.
  > - `migrate-legacy --seed` 는 git 이 거부하면 옮기지 않고 까닭을 말한다 · 둘째 PR · 사용자 2026-12-27 23:11 「그래」. 「하지 않는 것」 의 「건드리지 않는다」 를 이 버그에만 바꾼다.

- [ ] **Step 5: 첫 PR 계획의 임시 폴더 경로를 뺀다.** `docs/superpowers/plans/2026-12-26-front-stage-cleanup-pr1.md` 의 `TMPDIR=` 줄을 「`TMPDIR` 은 리더가 보낸 글의 것(레포 밖이어야 한다)」 로 바꾼다. 커밋 — `docs(plan): 첫 PR 계획의 임시 폴더 전체 경로를 뺀다`

---

## AC 대조

| AC | 과제 | 재는 자리 |
|---|---|---|
| AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC8 · AC10 · AC14 | #583 이 받았다. 과제 11 이 그대로인지 본다 | 첫 PR 계획의 표 |
| AC9 | 7 · 8 · 9 · 11 | 번호를 찾는 `git grep -nP` · 짝 테스트 |
| AC11 | 5 · 6 · 9 · 10 · 11 | `$TMPDIR/rows.md` → 결과 파일 |
| AC12 | 0 · 4 · 5 · 11 | `git grep -nw` · 깨뜨린 사본 · `docs/removed-tests.md` |
| AC13 | 6 | `test_roadmap_draft_skill.sh` |

## 넘기는 것

| 항목 | 까닭 | 받는 곳 |
|---|---|---|
| `roadmap_status` · `conductor_ledger` · `team_check` 가 git 의 거부를 「레포 안이 아니다」 라고 한다 | 지휘 스크립트다. `team_check` 는 E7 의 계획이 이미 받았다 | 정비 E7 |

나머지 작은 지적을 받지 않은 까닭은 계획의 결과 파일에 있다.
