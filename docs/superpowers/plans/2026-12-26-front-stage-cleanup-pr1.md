# 앞단 정비 첫 PR(버그와 옛 seed) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

리더 모델: Opus 5.6

**Goal:** 앞단 skill 이 확인하지 못한 것을 단정하는 버그를 고치고, 옛 seed 로 새 일을 시작하는 길을 거절로 바꾼 뒤 부르는 곳이 없어진 코드 · 글 · 테스트를 걷는다.

**Architecture:** git 의 실패를 가르는 함수 하나(`state_path.git_tree`)를 먼저 두고 스크립트 다섯 자리가 함께 쓴다. 남길 확인을 새 자리로 옮긴 커밋을 먼저 두고, 그 뒤에 seed 를 거절로 바꾸고 코드를 지운다. 열린 PR 과 겹치는 파일은 그 PR 이 머지된 main 을 합친 뒤에 고친다.

**Tech Stack:** Python 3 표준 라이브러리(`unittest`) · bash 3.2 · git · 마크다운 skill 글.

**Spec:** `docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md`. 처분표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/front-stage-result.md` 의 「PR 1」 행이다. 둘이 다르면 설계를 따른다. 아래에서 「설계」 는 앞의 문서, 줄 번호는 `origin/main` = `ca0f1c943` 기준이다.

## Global Constraints

**자리와 git**
- 일하는 곳은 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-front-stage`, 브랜치는 `feature/stale-front-stage` 다. 브랜치를 옮기지 않는다. 이 worktree 밖의 git 은 조작하지 않는다.
- 금지: 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 「확인한 끝」 절과 상태 브랜치 쓰기.
- 커밋은 경로를 지정한다(`git commit -m … -- <경로…>`). 제목은 Conventional Commits, 설명은 한국어. 본문에 `Spec: docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md` 줄, 그 아래에 세션 지침이 정한 끝줄.
- push · PR · 머지 · 이슈 · 로드맵은 리더와 사용자의 몫이다. 설계문서와 처분표는 고치지 않는다. 틀린 것은 결과 파일에 적는다. 예외는 과제 15 의 `## 미룸` 표이고, 그것도 리더에게 알린 뒤에 고친다.
- 복합 셸 명령은 스크립트 파일로 돌린다. `TMPDIR=/private/tmp/claude-501/s/129754361031/scratchpad/e6-plan`(레포 밖이어야 한다).

**테스트**
- 테스트를 고치거나 지우기 전에 `docs/testing.md`, 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다. **새 테스트 파일은 만들지 않는다.**
- 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때만 시작한다. python 테스트는 `python3 -m unittest <경로>` 로 돌려 「Ran n tests」 의 n 이 0 이 아닌 것을 본다. 셸 테스트는 `bash <경로>` 이고 마지막 요약과 종료 코드 0 을 본다.
- 전체 스위트는 돌리지 않는다. 꼭 필요하면 이 잠금으로만 돌린다. 못 잡으면 주인과 잡은 시각을 보고한다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner e6-plan --wait 1800 -- bash -c '<스위트 명령>'`
- 설계의 삭제 표 「버그」 · 「옛 seed」 밖의 테스트를 지우거나 줄여야 하면 **멈추고** 물음 파일로 리더에게 알린다.
- 확인을 옮기는 커밋이 지우는 커밋보다 앞이다. 옮긴 자리는 대상 코드를 깨뜨린 사본에서 실패를 본다. 사본은 바뀐 폴더만 복사하고 `PYTHONDONTWRITEBYTECODE=1` 로 돌린 뒤 지운다.
- 변이 전에 커밋한다. `git checkout --` 로 되돌리면 커밋하지 않은 고침이 사라진다.

**글과 코드**
- 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 스크립트가 내는 판정 · 실패 · 경고 줄은 여기에 들지 않는다.
- `LC_ALL=C` 로 부른 git 의 오류에 `not a git repository (or any ` 가 있을 때만 「git 저장소가 아니다」 · 「작업 트리 밖이다」 라고 한다. 그 밖의 실패는 「작업 트리를 확인하지 못했다 — <git 의 말>」 이다.
- 셸 블록은 bash 3.2 에서 돈다. 비ASCII 글자 앞의 변수는 `${v}` 로 쓴다.
- 낱말 경계는 `git grep -w` 나 `-P` 로 찾는다. 이 컴퓨터의 `git grep -E` 는 `\b` 에서 조용히 0건을 낸다. 심볼릭 링크는 `git ls-files -s` 의 mode 120000 으로 센다.
- `plugin.json` 의 판은 올리지 않는다. 설치본이 바뀌는 과제는 `plugins/spec-distill/CHANGELOG.md` 맨 위의 `## [Unreleased]`(없으면 만든다)에 한 줄씩 적는다. `shared/` 파일을 바꾸는 과제 10 은 `plugins/quality-gates/CHANGELOG.md` 에도 적는다.

**하위 agent**(구현 · 리뷰를 맡길 때 그 글에 이 문단과 위 제약을 그대로 싣는다)
- superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(등급 키 `strong`), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.
- 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 로 모델과 추론 강도를 읽어 Agent 호출의 `model` · `effort` 에 함께 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다.
- 기본 등급에서 옮겼을 때만 고른 등급과 이유를 한 줄 알린다. 가벼운 등급은 사람이 명시한 일에만 쓴다. 리더보다 높은 모델은 사용자가 말한 일에만 쓰고, 막혀서 올릴 등급이 리더보다 높으면 올리지 않고 사용자에게 묻는다.

## Review Focus

1. **연결이 깨진 워크트리** — git 이 `not a git repository: (null)` 이라고 한다. 「git 저장소가 아니다」 가 아니라 「확인하지 못했다」 가 나와야 한다. → 과제 1 · 7
2. **git 이 아닌 폴더에서 의도 맞추기 기록으로 시작** — git 확인을 앞에 더해도 지금처럼 `NEW-RECORD` 가 나와야 한다. → 과제 2
3. **붙여 넣은 로그의 코드 블록이 닫히지 않은 옛 기록** — 진짜 `## 6. 리뷰 결정` 의 결정이 계속 읽혀야 한다. 끝 줄바꿈이 없는 파일도 같다. → 과제 3 · 8
4. **옛 seed 로 시작해 끝내지 못한 일** — seed 경로로 부르면 거절되지만 상태 파일 경로가 함께 나오고, 그 경로로 부르면 `RESUME` 이 나와야 한다. → 과제 9
5. **옛 로드맵의 위험 줄에 `K` 번호가 없는 brief** — 번호로 겹침을 거르다가 서로 다른 위험을 하나로 지우면 안 된다. → 과제 4

---

## 과제와 기다림

| 과제 | 설계의 묶음 | 앞에서 기다리는 것 | 나란히 할 수 있는가 |
|---|---|---|---|
| 0 | — | 없음 | 맨 먼저 |
| 1 → 2 · 5 | 1 | 1 이 `git_tree` 를 만든다 | 3 · 4 는 1 과 상관없다 |
| 3 · 4 | 1 | 0 | 서로 상관없다 |
| 6 · 7 | 2 | 0 | 서로 상관없다 |
| 8 | 3 | 2 · 3 | — |
| 9 → 10 | 4 | 6 · 7 · 8 | — |
| 11 · 12 | 5 | **#548 머지** · 9 · 10. `docs/removed-tests.md` 는 #568 과도 겹친다 | 서로 상관없다 |
| 13 · 14 | 6 | **#548 · #561 · #562 · #566 · #567 머지** · 11 | 13 이 먼저(README · `spec-review/SKILL.md` 를 함께 고친다) |
| 15 | — | 모두 | 맨 끝 |

- 9 가 끝나고 14 가 끝나기 전에는 `finishing.md` · `seed-input.md` · `compression.md` · README 가 옛 seed 를 말한다. PR 안의 중간 상태다. PR 은 과제가 모두 끝난 뒤에 연다.
- 과제 11 과 13 은 시작할 때 `gh pr view <번호> --json state` 로 위 PR 이 모두 `MERGED` 인지 본다. 아니면 멈추고 리더에게 알린다. 머지됐으면 `git fetch origin` 뒤 `origin/main` 을 합치고, 그 과제가 고칠 줄을 다시 찾아 줄 번호를 확인한다.

**2026-12-26 에 견준 겹침** — 열린 PR 의 파일은 설계의 표와 같다. 설계 뒤에 생긴 것은 이렇다.

| 어디 | 겹치는 파일 | 할 일 |
|---|---|---|
| PR #568 | `docs/removed-tests.md` | 파일 끝에 줄을 더하는 것이라 합칠 때 두 쪽을 모두 남긴다 |
| `origin/feature/team-layout-default`(PR 없음) | `roadmap_write.py`(새 `git_top` 호출) · `test_team_write.sh` | 과제 14 앞에서 리더에게 상태를 묻는다 |
| `origin/feature/stale-shared-engine-text`(PR 없음) | `finishing.md` · `docs/removed-tests.md` · `test_presence_corpus_behavior.sh` | 과제 11 앞에서 리더에게 상태를 묻는다 |
| 로컬 `feature/herdr-required-entry` · `feature/lookout-roadmap-views` | README · `CHANGELOG.md` · `docs/removed-tests.md` | 뒤에 머지하는 쪽이 합친다 |

## 바뀌는 파일

| 파일 | 과제 | 맡는 것 |
|---|---|---|
| `scripts/state_path.py` | 1 | `git_tree` 와 두 사유 글 |
| `scripts/interview_state.py` | 2 · 9 | git 확인 · 후보 순서 · seed 거절 · `seed-audit-for-session` 걷기 |
| `scripts/raw_source.py` | 3 · 9 | 닫힌 코드 블록의 `## 6` · `OSError` · `--seed` 와 명령 둘 걷기 |
| `scripts/roadmap_render.py` | 4 | 위험 겹침 · §4 들여쓰기 |
| `scripts/roadmap_draft_entry.py` | 5 | git 사유 · 기록 경로와 상태 |
| `scripts/seed_review_log.py` | 8 · 10 | `parse_reading_line` 받기 · 명령 다섯 걷기 |
| `scripts/seed_body.py` · `seed_provenance.py` | 10 | 지움 |
| `scripts/brief_review_state.py` · `shared/settings/legacy_names.py` · `shared/settings/brief_body.py` | 10 | 테스트만 쓰던 값 걷기 · 주석 |
| `scripts/spec_review_bundle.py` | 12 | 거절 글 · 이웃 에픽 |
| `scripts/review_entry.py` · `switches.md` | 13 | 이름 일곱을 표로 · 스크립트 지움 |
| `scripts/roadmap_write.py` | 14 | `git_top` 사유 · 거절 머리 |
| `skills/context-build/**` | 6 · 7 · 9 · 11 | 버그 글 · 옛 seed 글 |
| `skills/intent-sync/SKILL.md` | 7 | 워크트리 절 · 커밋 블록 |
| `skills/roadmap-draft/**` · `references/compression.md` | 11 | 버그 글 · seed 만드는 절 |
| `skills/spec-review/SKILL.md` · `skills/reviewing-brief/SKILL.md` · `README.md` | 13 · 14 | 진입 검사 · 커밋 블록 · 복구 표 |
| `templates/*.md` | 6 · 10 | 예시 이름 · 옛 틀의 작성 지시 |

앞에 폴더가 없는 경로는 `plugins/spec-distill/` 아래다. 테스트는 `plugins/spec-distill/tests/`(아래에서 `T/`)에 있다.

---

### Task 0: 다시 확인과 앞 상태 떠 두기

**받는 AC:** AC10 · AC12 의 앞 절반

**Files:** 레포 파일은 고치지 않는다. `$TMPDIR/baseline/` 에 쓴다.

**Interfaces:**
- Produces: `$TMPDIR/baseline.sh <출력 폴더>` — 과제 9 · 10 · 15 가 같은 스크립트를 다시 돌려 `diff -r` 한다.

- [ ] **Step 1: 설계가 3라운드에서 고쳐 다시 리뷰되지 않은 자리를 먼저 본다.** 계획을 쓴 때는 모두 맞았다.

| 볼 것 | 맞는 상태 |
|---|---|
| git 의 기준 글자 | `LC_ALL=C git -C <d> rev-parse --show-toplevel` 이 저장소 아님에서 `not a git repository (or any of the parent directories)`, 형식 판 99 에서 `Expected git repo version`, 연결이 깨진 워크트리에서 `not a git repository: (null)`. 모두 rc 128 |
| 스크립트 다섯 자리 | `state_path.py` 224 · 358 · 391행, `interview_state.py` 의 기록 갈래(`record_source.is_record` 아래), `roadmap_draft_entry.py` 185–189행, `roadmap_write.py` 85–92행. `git_top` 을 부르는 곳은 `single_roadmap.py` 와 `team_write.py` 다 |
| 다른 작업 트리의 seed | `foreign_tree_reason` 이 `interview_state.py` 에 있고 기록 갈래만 부른다 |
| 상태 파일이 없을 때의 대기 줄 | `finishing.md` 128–137행이 `coverage-mapper` 줄을 스스로 만든다 |
| 「대신할 길」 확인 | `T/test_review_entry.py` 112–154행. `test_switch_tables.sh` 의 기대 표는 「대신할 길」 칸을 재지 않는다 |

- [ ] **Step 2: 나머지 근거를 본다.** 설계 「PR 1 의 버그」 · 「걷는 것과 남기는 것」 표의 줄마다 그 글이 있는지 본다. 하나라도 다르거나 설계대로 하면 안 되는 것을 찾으면 멈추고 물음 파일로 알린다.

- [ ] **Step 3: 지울 이름을 쓰는 곳을 센다.** `git fetch origin` 뒤 HEAD · `origin/main` · 열린 PR 의 브랜치 · 위 겹침 표의 브랜치에서 `git grep -nw <이름> <ref>` 로 찾는다(읽기만).
  - 이름: `seed_body` · `seed_provenance` · `locate_from_seed` · `first-cell` · `review-block` · `seed-audit-for-session` · `seed_audit_topic` · `head_keys` · `ledger-key` · `framing_degradations` · `suppression` · `direction_reviewer` · `review_entry` · `require_unambiguous` · `decision_line_problems` · `_template_guidance` · `AuditAmbiguous` · `AuditUnknownLine` · `separator_message` · `fold_for_match` · `HOST_KINDS` · `TEMPLATE_PATH` · `EMPTY_SECTION`
  - 통과: 설계가 함께 걷거나 바꾸는 곳, 끝난 설계 · 계획 · 의도 기록, `CHANGELOG.md`, `docs/removed-tests.md` 말고는 없다. 있으면 멈춘다.

- [ ] **Step 4: `baseline.sh` 를 써서 앞 상태를 뜬다.** 출력마다 파일 하나, 끝에 `rc=<n>` 줄. 스크립트의 절대경로와 시각은 지운다.
  - `type: interview-brief` 인 brief 마다: `check_brief.py gate <brief>` · `check_verbatim_coverage.py <brief> <상태 파일> <audit>` · `raw_source.py locate --interview <brief> --absolute`
  - 로드맵마다: `roadmap_status.py --json --roadmap-file <roadmap.md>`
  - 머리의 type 이 `intent-seed-audit` · `interview-seed-audit` 인 기록마다(2026-12-26 에 24개. 설계는 23개라고 적었다): `raw_source.decision_lines(srl.read_audit_text(<경로>))` · `user_words_model.original_rows(<바이트>, <이름>)`
  - `$TMPDIR` 의 임시 git 레포에 seed · 기록 · 상태 파일을 두고 brief 는 두지 않은 일 하나: `interview_state.py entry --arg <상태 파일>`(기대 `context-state: RESUME …`) · `raw_source.py locate --interview <상태 파일>`(기대 `raw-source: FOUND …`)

- [ ] **Step 5: 계기를 본다.** 같은 코드로 두 번 떠서 `diff -r` 가 비어 있다. 사본에서 `decision_lines` 가 늘 빈 목록을 내게 바꾸면 차이가 난다. 확인한 `origin/main` 커밋을 결과 파일에 적는다. 커밋은 없다.

---

### Task 1: `state_path.py` — git 의 실패를 가르는 함수

**받는 AC:** AC5(`context-state` · `payload_root`)

**Files:**
- Modify: `scripts/state_path.py:224-237, 358-360, 391-412, 415-430`
- Test: `T/test_state_path.sh`

**Interfaces:**
- Produces: `git_tree(cwd: str | os.PathLike | None = None, timeout: float | None = 5) -> tuple[str | None, str, str]` — `(작업 트리 루트, 종류, git 의 말)`. 종류는 `"ok"` · `"not_repo"` · `"unknown"`. `ok` 가 아니면 루트는 `None`, `unknown` 이 아니면 말은 `""`. 말은 한 줄이다.
- `worktree_root(cwd) -> tuple[Path, bool]` 의 반환값은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 지금의 「§1-2」 와 payload-root 단언 곁에 둔다. 픽스처 둘: 거부된 레포(`git init` 뒤 `git config core.repositoryformatversion 99`), 연결이 깨진 워크트리(`git worktree add` 뒤 그 `.git` 파일이 가리키는 폴더를 지움).

```bash
# context-state — <d> 는 거부된 레포 · 깨진 워크트리 각각. out 은 stderr, got 은 stdout(§1-2 와 같은 `--date 2026-10-15`)
assert_contains     "$out" "작업 트리를 확인하지 못했다" "git 거부(${d}): 확인하지 못했다고 한다"
assert_contains     "$out" "fatal:" "git 거부(${d}): git 의 말을 싣는다"
assert_not_contains "$out" "git 저장소가 아니다" "git 거부(${d}): 저장소가 아니라고 하지 않는다"
assert_eq "$rc" "0" "git 거부(${d}): 종료 코드는 그대로다"
assert_eq "$got" "$d/docs/superpowers/intent/2026-10-15-t-context.state.md" "git 거부(${d}): 경로는 그대로다"
# payload-root — 거부된 레포 안의 payload
assert_contains     "$pout" "작업 트리를 확인하지 못했다" "payload-root(거부): 확인하지 못했다고 한다"
assert_not_contains "$pout" "링크를 거친다" "payload-root(거부): 링크를 까닭으로 대지 않는다"
```

  있는 단언(저장소 아님 = 지금 글자, 링크를 거친 폴더 = 「링크를 거친다」, 저장소 아님의 payload-root = 그 폴더)은 고치지 않는다.

- [ ] **Step 2: 실패를 본다.** Run: `bash plugins/spec-distill/tests/test_state_path.sh` · Expected: 새 단언만 FAIL.

- [ ] **Step 3: `git_tree` 를 쓰고 세 곳이 부르게 한다.**
  - `git -C <cwd> rev-parse --show-toplevel` 을 `env=dict(os.environ, LC_ALL="C")` 로 부른다. 시간 초과와 `OSError` 는 `unknown` 이고 말은 예외의 한 줄이다. rc 0 인데 출력이 비면 `unknown` 이다.
  - `worktree_root` 는 `ok` 면 `(Path(top), True)`, 아니면 지금처럼 `(Path(cwd).resolve(), False)`.
  - 358–360행: `not_repo` 면 지금 글자, `unknown` 이면 `[spec-distill] 작업 트리를 확인하지 못했다 — <git 의 말> — <폴더> 기준으로 경로를 냈다`.
  - `payload_root`: 위에 `.git` 이 있을 때 `not_repo` 면 지금 글자, `unknown` 이면 `[spec-distill] 작업 트리를 확인하지 못했다 — <git 의 말>: <폴더>`. 위에 `.git` 이 없으면 지금처럼 `(그 폴더, False, None)`.
  - `_root_for_doc` 의 동작은 바꾸지 않는다.

- [ ] **Step 4: 통과를 본다.** 같은 명령에 더해 `bash T/test_ledger_root.sh` · `python3 -m unittest plugins/spec-distill/tests/test_record_source.py`.

- [ ] **Step 5: 커밋** — `fix(spec-distill): git 이 거부한 것을 저장소가 아니라고 하지 않는다`

---

### Task 2: `interview_state.py` — 기록 진입의 git 확인과 후보 순서

**받는 AC:** AC1(그대로인 판결) · AC5

**Files:**
- Modify: `scripts/interview_state.py:140-166`(`resume_candidates`), `cmd_entry` 의 기록 갈래
- Test: `T/test_interview_state.py` · `T/test_resume_candidate_names.sh`

**Interfaces:**
- Consumes: `state_path.git_tree`(과제 1)

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `Base.put` · `run` · `last` 를 쓴다.

```python
def test_record_when_git_refuses(self):
    # 레포에 기록을 두고 core.repositoryformatversion 을 99 로 바꾼 뒤 부른다
    self.assertEqual(rc, 2)
    self.assertTrue(last(out).startswith("context-state: REJECT "))
    self.assertIn("작업 트리를 확인하지 못했다 — ", last(out))
    self.assertIn("Expected git repo version", last(out))
    self.assertNotIn("다른 작업 트리에 있다", out)

def test_record_outside_git_still_starts(self):      # 짝 — 저장소가 아닌 폴더의 의도 폴더 바로 아래 기록
    self.assertEqual(rc, 0)
    self.assertTrue(last(out).startswith("context-state: NEW-RECORD "))

def test_other_work_with_odd_name_is_silent(self):   # 다른 기록을 가리키는 `…-c++-context.state.md`
    self.assertNotIn("이어 갈 후보에서 뺐다", err)
    self.assertTrue(last(out).startswith("context-state: NEW-RECORD "))

def test_same_work_with_odd_name_is_told(self):      # 짝 — 같은 기록을 가리키는 같은 이름 꼴
    self.assertIn("이어 갈 후보에서 뺐다", err)
```

- [ ] **Step 2: 실패를 본다.** Run: `python3 -m unittest plugins/spec-distill/tests/test_interview_state.py` · Expected: 첫째와 셋째만 FAIL.

- [ ] **Step 3: 고친다.**
  - 기록 갈래 맨 앞에서 지금 폴더(`a.cwd` 또는 `os.getcwd()`)와 기록이 있는 폴더를 `git_tree` 로 잰다. 하나라도 `unknown` 이면 `context-state: REJECT <경로> (작업 트리를 확인하지 못했다 — <git 의 말>)` 를 내고 2 로 끝낸다.
  - `resume_candidates`: `inside_root` 는 맨 앞에 그대로 둔다. `unsafe_name` 과 `sibling_reason` 의 확인과 알림을 `kind_matches(…)` · `fm.get(key) == want` 뒤로 옮긴다.

- [ ] **Step 4: 통과를 본다.** 위 명령과 `bash T/test_resume_candidate_names.sh`. 이 셸 테스트가 붉으면 픽스처의 상태 파일이 다른 일을 가리키는지 본다. 그러면 픽스처의 칸 값을 맞춘다. 단언은 줄이지 않는다.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 기록으로 시작할 때 git 의 거부를 다른 작업 트리로 읽지 않는다`

---

### Task 3: `raw_source.py` — 닫힌 코드 블록의 `## 6` 과 읽을 수 없는 경로

**받는 AC:** AC6(`raw_source.py`) · AC14

**Files:**
- Modify: `scripts/raw_source.py:332-350`(`decision_lines`), `main` 의 예외 처리
- Test: `T/test_raw_source_text.py` · `T/test_raw_source.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `PLANTED` 는 `ENGINE_LINE_RE` 가 받는 결정 줄이다.

```python
# test_raw_source_text.py — 진짜 `## 6. 리뷰 결정` 절이 없는 기록
def test_decision_heading_in_closed_fence_is_refused(self):
    for tail in ("\n", ""):                       # 끝 줄바꿈이 없어도 같다
        with self.subTest(tail=tail), self.assertRaises(RS.SectionsUnreadable) as cm:
            RS.decision_lines(planted_in_closed_fence(PLANTED) + tail)
        self.assertNotIn("planted", str(cm.exception))        # 심은 글을 사유에 싣지 않는다

def test_honest_heading_under_unclosed_fence_is_read(self):   # 짝
    self.assertEqual(RS.decision_lines(honest_with_unclosed_log(REAL)), [REAL])

# test_raw_source.py
def test_unreadable_path_is_one_line(self):       # 300자 이름 · 권한 0 인 폴더 안(root 로 돌면 뒤의 것은 건너뜀)
    self.assertEqual(rc, 2)
    self.assertEqual(len(err.strip().splitlines()), 1)
    self.assertTrue(err.startswith("[raw_source] "))
```

- [ ] **Step 2: 실패를 본다.** Run: `python3 -m unittest plugins/spec-distill/tests/test_raw_source_text.py`, 이어 `…/test_raw_source.py` · Expected: 첫째와 셋째 FAIL, 둘째 PASS.

- [ ] **Step 3: 고친다.**
  - `decision_lines`: `text = _lf(audit_text)` 뒤 `t = text + "\n"` 로 `section6.fence_spans_in(t)` 를 잰다. `srl.heading_lines` 가 인정한 첫 `srl.DECISION_HEADING` 줄의 시작 자리가 `a <= 자리 < b` 이고 `b != len(t)` 인 구간 안이면 `SectionsUnreadable("framing 기록의 「## 6. 리뷰 결정」 줄이 닫힌 코드 블록 안에 있다 — 줄 <n>")`. 계획을 쓸 때 옛 기록 24개를 재니 걸리는 것이 없었다.
  - `main`: `except (ValueError, OSError)` 로 받아 `_err` 에 한 줄로 편 글을 준다.

- [ ] **Step 4: 통과를 본다.** 위 둘에 더해 `bash T/test_brief_bundle.sh` · `bash T/test_check_verbatim_coverage.sh`(같은 함수를 부르는 쪽).

- [ ] **Step 5: 커밋** — `fix(spec-distill): 닫힌 코드 블록에 심은 리뷰 결정 절을 읽지 않는다`

---

### Task 4: `roadmap_render.py` — 묶음의 위험과 들여쓰기

**받는 AC:** AC7

**Files:**
- Modify: `scripts/roadmap_render.py:306-319`(`_section4_index`), `400-424`(`bundle_parts`)
- Test: `T/test_roadmap_render.py`(`TeamParts`)

- [ ] **Step 1: 실패하는 테스트를 쓴다.** brief 의 §5 에 `- 위험 K1 — 숨은 가정: 가정 하나 [RC1]`, §4 의 `«alpha»` 항목 본문에 네 칸 들여 쓴 줄을 둔 견본으로 잰다.

```python
def test_risk_named_by_two_ids_appears_once(self):              # ids = RC1 · K1
    rest = parts["기각 · 위험"]
    self.assertEqual(sum("가정 하나" in line for line in rest), 1)
    self.assertIn("- K1 — 위험 — 숨은 가정: 가정 하나 [RC1]", rest)

def test_risk_named_only_by_rc_stays(self):                     # ids = RC1 만
    self.assertEqual(sum("가정 하나" in line for line in parts["기각 · 위험"]), 1)

def test_unnumbered_risks_with_same_rc_both_stay(self):         # K 번호가 없는 옛 brief, 다른 위험 둘이 같은 RC 를 든다
    self.assertEqual(sum("위험 — " in line for line in parts["기각 · 위험"]), 2)

def test_section4_body_keeps_indent(self):
    self.assertIn("\n    네 칸 본문", "\n".join(parts["웹 근거"]))
```

- [ ] **Step 2: 실패를 본다.** Run: `python3 -m unittest plugins/spec-distill/tests/test_roadmap_render.py` · Expected: 첫째와 넷째 FAIL.

- [ ] **Step 3: 고친다.**
  - `bundle_parts`: RC · ST 로 온 §5 줄이 `roadmap_model.RISK_LINE_RE` 에 맞고 그 `K` 번호가 `ids` 에 있으면 뺀다. `K` 줄이 남는다. 번호가 없는 줄은 거르지 않는다.
  - `_section4_index`: 본문 줄을 `"  " + b` 로 다시 짓지 않고 그 절의 원래 줄을 쓴다. `section4_items` 는 다른 스크립트도 쓰므로 반환값을 바꾸지 않는다. 항목마다 본문의 다음 원래 줄을 차례로 찾아(`strip()` 이 같은 줄) 붙인다.

- [ ] **Step 4: 통과를 본다.** 있는 `test_bundle_parts_match_bundle_sections` · `test_bundles_byte_equal` 도 고치지 않고 통과해야 한다. 견본이 달라지면 멈추고 알린다.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 에픽 묶음에 같은 위험을 한 번만 싣고 들여쓰기를 지킨다`

---

### Task 5: `roadmap_draft_entry.py` — 새 기록과 git 의 사유

**받는 AC:** AC4 · AC5

**Files:**
- Modify: `scripts/roadmap_draft_entry.py:1-38`(출력 목록 설명), `179-215`(`run`)
- Test: `T/test_roadmap_draft_entry.py`

**Interfaces:**
- Consumes: `state_path.git_tree`(과제 1) · `record_source.recorded(state_path) -> Path | None`, 거절은 `record_source.RecordRefused`
- Produces: 출력 줄 `intent-record: <절대경로>` — `raw-source: NO-FRAMING` 줄 바로 뒤. 과제 11 의 글이 이 줄을 가리킨다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 상태 파일 머리에 `intent_record:` 를 넣어 케이스마다 잰다. 「멈춤」 은 이 스크립트가 지금 멈출 때의 줄과 종료 코드로 잰다.

| 케이스 | 단언 |
|---|---|
| `test_record_is_shown` — 커밋된 기록 | `intent-record: <절대경로>` 가 `raw-source: NO-FRAMING` 다음 줄이고 멈추지 않는다 |
| `test_record_never_committed` · `test_record_dirty` | 멈춘다. 사유에 기록의 경로와 「커밋된 적이 없다」 / 「커밋하지 않은 변경이 있다」 |
| `test_record_refused` — 없음 · 링크 · 작업 트리 밖 · type 이 다름(`subTest` 넷) | 멈춘다. 사유에 `RecordRefused` 의 글이 있고 `intent-record:` 줄은 없다 |
| `test_no_record_field_goes_on` — 칸 없음 · `없음` | 지금 출력과 같고 `intent-record:` 줄이 없다 |
| `test_old_seed_brief_unchanged` | `raw-source: FOUND …` 이고 `intent-record:` 줄이 없다 |
| `test_git_refusal_is_told` | rc 2, 「작업 트리를 확인하지 못했다」 와 `Expected git repo version` 이 있고 「git 저장소가 아니다」 는 없다 |
| `test_not_a_repo_keeps_words` | rc 2, `[roadmap_draft_entry] git 저장소가 아니다: <폴더>` |

- [ ] **Step 2: 실패를 본다.** Run: `python3 -m unittest plugins/spec-distill/tests/test_roadmap_draft_entry.py`

- [ ] **Step 3: 고친다.** 185–189행은 `git_tree(folder)` 로 가른다. `NO-FRAMING` 이고 상태 파일이 있으면 `recorded(state)` 를 부른다. 경로를 받으면 줄을 내고 `check(<경로>, "원자료가", "원자료에")` 를 부른다. `RecordRefused` 는 `stops` 에 더한다. 상태 파일이 없을 때는 지금 있는 확인에 맡긴다.

- [ ] **Step 4: 통과를 본다.** 같은 명령.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 로드맵 잡기가 의도 맞추기 기록을 원자료로 알린다`

---

### Task 6: `context-build/SKILL.md` 의 버그 글과 틀 둘

**받는 AC:** AC3

**Files:**
- Modify: `skills/context-build/SKILL.md:173, 460-462, 503-504, 638`
- Modify: `templates/interview-audit-template.md:3, 17` · `templates/interview-brief-template.md:10`
- Test: `T/test_check_brief.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 글자는 테스트에 다시 적지 않고 `SKILL.md` 와 틀에서 뽑는다.
  - `SKILL.md` 의 `사용자-승인 박제(…)` 글자를 뽑아 `<n>` 을 픽스처에 있는 S 번호로 바꿔 근거 칸에 넣는다 → gate rc 0. 짝: `사용자-승인 박제(@사용자 종료 요청)` → rc 0 이 아님.
  - `SKILL.md` 의 `coverage-mapper 0 (unavailable: <이유>)` 를 뽑아 이유를 채워 audit §2 에 넣는다 → rc 0. 짝: 이유 없는 `coverage-mapper 0` → rc 0 이 아님.
  - brief 틀의 `audit_file:` 값에서 `<줄기>` 를 `2026-01-01-x-interview`(옛 꼴)와 `2026-01-01-x-context`(새 꼴)로 바꿔 만든 이름의 audit 을 둔다 → 두 꼴 모두 rc 0.

- [ ] **Step 2: 실패를 본다.** Run: `bash plugins/spec-distill/tests/test_check_brief.sh` · Expected: 첫째와 셋째 묶음이 FAIL.

- [ ] **Step 3: 글을 고친다.**
  - 638행: `사용자-승인 박제(@S<n>)`. `S<n>` 은 끝내자고 한 사용자 발화의 번호라고 적는다.
  - 460행 근처와 503행: 조사 agent 를 띄우지 못하면 상태 파일이 있을 때는 그 순간 `## audit §2 대기 줄` 에 `coverage-mapper 0 (unavailable: <이유>)` 를 적고 마무리가 옮긴다. 상태 파일이 아직 없으면(`NEW`) 첫 라운드 기록과 함께 대화에 두었다가 파일을 만들 때 그 절에 옮긴다. 마무리 쪽 글(`finishing.md` 128–137행)은 과제 11 이 고친다.
  - 173행: 다른 꼴로 가리면 brief 리뷰에 들어갈 때 막힌다고 적는다.
  - 틀 셋 자리의 `<YYYY-MM-DD>-<kebab-topic>-context` 를 `<줄기>` 로 바꾸고, 줄기가 결과물 파일 이름에서 확장자를 뺀 것이라는 말을 한 번 적는다.

- [ ] **Step 4: 통과를 본다.** 같은 명령과 `bash T/test_conducting_interview_stage.sh`. `SKILL.md` 가 길어지면 그 테스트의 `SKILL_LINE_CAP` 을 「실제 줄 수 + 8」 로 맞춘다.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 컨텍스트 쌓기가 적으라는 글이 구조 검사를 통과하게 한다`

---

### Task 7: 의도 맞추기의 워크트리 절과 두 파일의 명령 블록

**받는 AC:** AC5(블록 둘)

**Files:**
- Modify: `skills/intent-sync/SKILL.md:84-190, 263, 323-324`
- Modify: `skills/context-build/references/worktree-entry.md:21, 27-28` 과 로컬 커밋 수 블록
- Test: `T/test_context_worktree_entry.sh` · `T/test_intent_sync_blocks.sh` · `T/test_request_framing_entry.sh` · `T/test_request_framing_open.sh`

**Interfaces:**
- Produces: 명령 블록의 git 확인 꼴. 과제 11 과 14 가 남은 여섯 자리에 같은 꼴을 쓴다.

```bash
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
if [ -z "$top" ]; then
  why="$(LC_ALL=C git rev-parse --show-toplevel 2>&1 >/dev/null | tr '\n' ' ')" || why=""
  case "$why" in
    *"not a git repository (or any "*) <지금 있는 줄 — 「git 저장소가 아니다」> ;;
    *) <같은 머리말로 「작업 트리를 확인하지 못했다 — ${why:-git 이 말을 내지 않았다}」> ;;
  esac
  <지금 있는 종료 — exit 0 · exit 1 · none 그대로>
fi
```

  자리마다 `git -C …` 인자는 지금 것을 쓴다. 성공한 git 의 경고가 `top` 에 섞이지 않게 오류는 실패한 뒤에 따로 받는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - `test_context_worktree_entry.sh` C1 곁: 형식 판 99 인 폴더에서 `worktree-ask: SKIP 작업 트리를 확인하지 못했다 — ` 로 시작하고 `fatal:` 이 있고 「git 저장소가 아니다」 가 없다. 연결이 깨진 워크트리도 같다. rc 0.
  - `test_intent_sync_blocks.sh` 의 「git 아님」 곁: 형식 판 99 인 폴더에서 커밋 블록이 rc 1, 「미커밋 — 작업 트리를 확인하지 못했다」 와 git 의 말, 「git 저장소가 아니다」 없음.
  - 두 파일의 로컬 커밋 수 블록을 `test_context_worktree_entry.sh` 가 돌린다(`for f in "$WE" "$RF"`): origin 없음 → 「확인 못함」. push 직후 → 「0개」. 빈 커밋 둘 → 「2개」. 로컬 `main` 이 원격보다 하나 앞선 채 그 위에 있음 → `origin/main` 기준 「1개」. 지금 그 블록의 준비물을 다른 테스트가 만드는 방식(`test_request_framing_entry.sh` 의 `$bsr`)을 따른다.

- [ ] **Step 2: 실패를 본다.** Run: 두 테스트를 하나씩. Expected: git 거부 단언만 FAIL. 로컬 커밋 수 단언은 지금도 통과해야 한다 — 고치기 전후의 동작이 같다는 짝이다.

- [ ] **Step 3: 명령 블록을 고친다.**
  - 두 파일의 `rev-parse` 를 위 꼴로 바꾼다. `worktree-entry.md` 21행의 보일 사유에 「작업 트리를 확인하지 못했다」 를 더한다.
  - 두 파일의 로컬 커밋 수 블록에서 `git symbolic-ref` 를 `python3 "$SD/scripts/repo_defaults.py" default-branch --root "$top"` 으로 바꾸고 `refs/remotes/origin/<이름>` 과 견준다. 이름을 얻지 못하면 「확인 못함」 이다. 짧은 이름을 그대로 쓰지 않는다 — 로컬 브랜치와 견주게 된다. 블록 머리에 다른 블록과 같은 플러그인 루트 확인 줄을 둔다.
  - `intent-sync/SKILL.md` 305행의 「git 저장소가 아니다」 를 읽는 글은 고치지 않는다.

- [ ] **Step 4: 워크트리 절을 고쳐 쓴다.** 앞의 대응 목록이 가리키는 지금 이름을 본문에 바로 쓰고 목록을 지운다. 물음 · 선택지 · 순서 · 절차 번호는 그대로다. 263행의 이름 조회 출력은 기록 파일의 `## 모델의 메모` 를 가리킨다. 사전 검사 표지(`<!-- … -->`) 앞 구간의 글자 수가 늘지 않는다(`wc -m` 으로 앞뒤를 잰다). 두 파일의 브랜치 접두 블록은 글자가 같아야 한다.

- [ ] **Step 5: 옛 글자를 요구하는 단언을 걷는다.** 설계의 삭제 표에 있는 것만이다: `test_request_framing_entry.sh` 73 · 91 · 132–133행, `test_request_framing_open.sh` 47–49 · 54행, `test_context_worktree_entry.sh` 176–177행. 워크트리 물음의 순서를 재는 이웃 단언은 둔다. #480 의 11 · 13 · 14번(기대 케이스 · 앞 반복의 설정에 기대는 단언 · 머리 설명)을 같은 파일에서 함께 고친다. 걷은 단언마다 과제 11 이 쓸 줄을 `$TMPDIR/removed-tests-draft.md` 에 적는다.

- [ ] **Step 6: 통과를 본다.** 위 네 테스트와 `bash T/test_intent_sync_wrap.sh`(본문 500줄 상한) · `bash T/test_end_gates.sh`.

- [ ] **Step 7: 커밋 둘** — `fix(spec-distill): 워크트리 확인과 기록 커밋이 git 의 거부를 바르게 알린다`, `docs(spec-distill): 의도 맞추기의 워크트리 절을 지금 이름으로 고쳐 쓴다`(테스트 단언은 뒤의 커밋에)

---

### Task 8: 남길 확인과 `parse_reading_line` 옮기기

**받는 AC:** AC2 · AC10(`user_words.py`) · AC14

**Files:**
- Modify: `scripts/seed_review_log.py` · `scripts/seed_provenance.py:56-58, 71-90` · `scripts/user_words_model.py:22, 25, 385`
- Test: `T/test_raw_source.py` · `T/test_raw_source_text.py` · `T/test_interview_state.py` · `T/test_resume_candidate_names.sh` · `T/test_state_storage_e2e.sh`

**Interfaces:**
- Produces: `seed_review_log.parse_reading_line` 과 `READING_HEAD` · `VERDICT_SEPS` · `SAID_HEAD`. 서명과 값은 `seed_provenance.py` 의 것 그대로다. `seed_provenance.py` 는 과제 10 까지 이 이름을 가져다 쓴다.

- [ ] **Step 1: 함수를 옮긴다.** `user_words_model.py` 의 `import seed_provenance` 를 지운다. Run: `python3 -m unittest plugins/spec-distill/tests/test_user_words.py` 와 `bash T/test_seed_trust_boundary.sh` · Expected: 둘 다 고치지 않고 PASS. 커밋: `refactor(spec-distill): 풀이 줄을 읽는 함수를 남는 모듈로 옮긴다`

- [ ] **Step 2: 확인을 옮긴다.** 설계 「옮겨 남길 확인」 표의 행마다 케이스 하나 이상이다. 옛 케이스는 아직 지우지 않는다.

| 새 케이스 | 단언 |
|---|---|
| `test_raw_source.py` InterviewMode — `test_audit_unreadable` | `raw-source: LOST` 이고 사유에 「읽지 못함」 |
| 〃 `test_audit_type_empty_value` · `test_audit_without_frontmatter` | LOST 이고 사유에 `(type: 없음)` |
| 〃 `test_odd_name` | 이름이 `notes.md` 인 seed 의 기록 `notes.audit.md` 를 FOUND |
| 〃 `test_not_md` | LOST 이고 `R_SEED_NOT_MD` 의 글 |
| `test_raw_source_text.py` — `test_reading_line_ignores_forged_verdict` · `test_reading_line_rejects_bad_shape` | `test_seed_trust_boundary.sh` 178–194행의 입력과 기대값 그대로 `SRL.parse_reading_line` 에 |
| 〃 `test_lookalike_decision_lines_are_not_decisions` | `test_seed_grammar_crosscheck.py` 335–394행의 틀린 줄마다 `RS.decision_lines` 가 빈 목록. 같은 줄의 바른 꼴은 읽힌다 |
| 〃 `test_lone_cr_is_kept` | `SRL.read_audit_text` 가 홀로 선 `\r` 을 남긴다 |
| 〃 `test_one_line_collapses_every_line_break` | 줄바꿈 여섯 종류 뒤에 결정 줄 모양을 붙인 글 → `SRL.one_line` 결과를 `splitlines()` 하면 한 줄 |
| 〃 `test_section3_stops_at_next_heading` | `SRL.section_body(…, AUDIT_HEADINGS[2])` 에 `## 4` 의 글이 없다 |
| `test_interview_state.py` 157–169 · 209–233 · 270–286 · 830–851행 | 시작 파일을 `type: intent-record`, 상태 파일의 칸을 `intent_record:` 로 바꾼다. 단언은 그대로 |
| `test_resume_candidate_names.sh` | 같은 바꿈. `BAD` 이름 · 루트 글자 넷 · 줄바꿈 이름과 양성 짝을 모두 둔다 |
| `test_state_storage_e2e.sh` 2 · 3 · 7절 | 같은 바꿈. 기대 판결은 `NEW-RECORD` / `ASK` |

  코드 블록 안 `## 6` 과 제목이 코드 블록에 덮인 정직한 기록은 과제 3 의 두 케이스가 받는다. `test_interview_state.py` 의 것은 옮기는 편집이라 옛 seed 케이스가 남지 않는다. seed 로 부른 후보의 새 기대는 과제 9 가 쓴다.

- [ ] **Step 3: 통과를 보고 커밋한다.** 다섯 파일을 하나씩 돌린다. 커밋: `test(spec-distill): 옛 seed 테스트의 남길 확인을 남는 자리로 옮긴다`

- [ ] **Step 4: 보안 확인을 깨뜨려 본다.** 커밋한 뒤 사본에서 한다. 행마다 변이를 넣지 않은 사본이 통과하는 것(양성 대조)을 먼저 본다. 칸마다 그 행의 케이스가 실패해야 한다.

| 대상 | 삭제 | 추가 | 반전 | 꼴 바꾸기 |
|---|---|---|---|---|
| `resume_candidates` 의 `inside_root` | 확인을 뺀다 | `and not p.is_symlink()` 를 붙인다 | `not` 을 붙인다 | 이름에 `..` 이 있을 때만 거른다 |
| 〃 `unsafe_name` | 뺀다 | 허용 글자에 `+` 와 줄바꿈을 더한다 | `not` 을 붙인다 | 첫 글자만 본다 |
| 〃 `sibling_reason` | 뺀다 | audit 쪽만 보게 조건을 더한다 | `not` 을 붙인다 | `exists()` 로 바꾼다 |
| `parse_reading_line` | 꼴 확인을 뺀다 | 판정 글자를 하나 더 받는다 | 고름과 고르지 않음을 바꾼다 | 뒤에서 찾던 구분을 앞에서 찾는다 |
| `decision_lines` 의 코드 블록 확인 | 뺀다 | 물결표 블록만 보게 한다 | `not` 을 붙인다 | `b == len(t)` 일 때 거절한다 |
| 〃 줄 꼴 | `m and` 를 뺀다 | 앞의 빈칸을 받는다 | `not m` | `.match` 를 `.search` 로 |
| `one_line` | 그대로 돌려준다 | U+2028 만 뺀다 | 빈칸을 줄바꿈으로 | `\n` 만 바꾼다 |

  보안이 아닌 행(기록의 type 셋 · 이름 꼴 · 홀로 선 CR · `## 3` 의 끝)은 대상 코드를 한 번 깨뜨려 실패를 본다. 살아남은 변이가 있으면 케이스를 고쳐 다시 커밋한다. 표를 결과 파일에 적고 사본을 지운다.

---

### Task 9: 옛 seed 로 시작하는 길을 거절로 바꾸기

**받는 AC:** AC1 · AC10 · AC14(이어 가는 글)

**Files:**
- Modify: `scripts/interview_state.py`(`cmd_entry` 의 seed 갈래 · `seed-audit-for-session` · 머리 설명 · `INTENT_SEED_AUDIT` import)
- Modify: `scripts/raw_source.py`(`locate_from_seed` · `--seed` · 명령 `first-cell` · `review-block` · 머리 설명 · 244행 설명 · `_chain` 의 `base is None` 갈래)
- Modify: `skills/context-build/references/state-file.md` · `skills/context-build/SKILL.md` · `skills/context-build/references/worktree-entry.md`
- Test: `T/test_interview_state.py` · `T/test_raw_source.py` · `T/test_raw_source_text.py` · `T/test_context_worktree_entry.sh` · `T/test_interview_raw_source_entry.sh` · `T/test_interview_state_flow.sh` · `T/test_conducting_interview_stage.sh`

**Interfaces:**
- Consumes: `resume_candidates(seed, want, key="seed")` · `tree_rel(arg, cwd) -> (rel | None, why)` · `foreign_tree_reason(arg, cwd)` · `git_tree`
- Produces: seed 로 부른 진입의 출력. `candidate: <절대경로>` 줄 0개 이상과 마지막 `context-state: REJECT …` 줄, 종료 코드 2.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_interview_state.py` 의 188 · 194 · 262 · 547행을 바꾸고 172행을 고친다.

```python
REJECT_SEED = ("context-state: REJECT {0} (옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. "
               "이미 시작한 일이면 그 상태 파일의 경로로 부른다)")

def test_seed_is_refused(self):                       # intent-seed · interview-seed · 옛 next_phase 값
    self.assertEqual((rc, out.strip()), (2, REJECT_SEED.format(seed)))
    self.assertEqual(state_files_after, state_files_before)

def test_seed_with_unfinished_work_names_it(self):
    self.assertEqual(rc, 2)
    self.assertEqual(out.splitlines(), ["candidate: %s" % state, REJECT_SEED.format(seed)])
    # 그 경로로 다시 부르면 이어진다
    self.assertEqual(last(run_entry(state)), "context-state: RESUME %s" % state)

def test_linked_seed_shows_no_outside_path(self):
    self.assertEqual(rc, 2)
    self.assertNotIn(str(outside), out + err)
    self.assertNotIn("candidate:", out)
    self.assertNotIn("없음", err)                     # 「seed 를 없음으로 적는다」 줄이 없다

def test_seed_in_other_worktree(self):
    self.assertNotIn("candidate:", out)
    self.assertIn("그 seed 가 있는 작업 트리에서 상태 파일의 경로로 부른다", last(out))

def test_seed_when_git_refuses(self):
    self.assertNotIn("candidate:", out)
    self.assertTrue(last(out).startswith("context-state: REJECT "))
    self.assertIn("작업 트리를 확인하지 못해 후보를 찾지 않았다 — ", err)

def test_legacy_state_comes_before_seed(self):
    self.assertTrue(last(out).startswith("context-state: LEGACY "))
```

  마지막에서 둘째는 설계에 없는 갈래다. git 을 확인하지 못했으면 후보가 없다고 할 수 없으므로 stderr 한 줄로 알린다.

- [ ] **Step 2: 실패를 본다.** Run: `python3 -m unittest plugins/spec-distill/tests/test_interview_state.py`

- [ ] **Step 3: 스크립트를 고친다.** seed 갈래는 지우지 않고 바꾼다. 차례: git 확인 → `foreign_tree_reason` → `tree_rel` → `resume_candidates` → `REJECT`. `seed_value` 는 `migrate-legacy --seed` 만 쓰게 되고 그 명령은 그대로다. `raw_source.py` 의 함수 `first_cell_item` · `review_block`, 명령 `place`, `--absolute` 는 남긴다.

- [ ] **Step 4: 글을 고친다.** 설계 「걷는 것과 남기는 것」 표의 세 행을 그대로 따른다. 표에 없어 여기서 정하는 것은 이렇다.
  - `state-file.md` 의 `NEW` 행: 풀린 입력의 머리가 `type: intent-seed` 나 `interview-seed` 면 같은 거절 글을 보이고 멈추는 것이 **첫째 할 일**이다. 첫 라운드 · 워크트리 물음 · 상태 파일보다 앞이다.
  - `state-file.md` 72 · 104행: 「닫힌 코드 블록 안에 있는 `## 6. 리뷰 결정` 절은 사용자의 결정으로 읽지 않는다」 를 더한다.
  - `context-build/SKILL.md` 3.6: `REJECT` 를 받으면 앞의 `candidate:` 줄도 함께 보이고 멈춘다. 3 · 3.5 단계의 seed 조건은 남긴다.
  - `worktree-entry.md` 「언제」 표: 기록으로 부른 `ASK` 만 남으므로 `NEW-SEED` · `ASK` 행을 지운다. 이로써 겹치던 두 행이 하나가 된다(31-RC86). 88–89행을 지우고 남은 절차의 번호를 다시 매긴다.
  - `worktree-entry.md` 는 지우는 `locate --seed` 를 오류를 숨긴 채 부르므로 스크립트와 같은 커밋이다.

- [ ] **Step 5: 짝 테스트를 고친다.** 설계의 삭제 표에 있는 것만이다.
  - `test_raw_source.py` SeedMode 63–124행과 291행의 `--seed`. `test_raw_source_text.py` 의 명령줄 케이스 16곳은 `RS.first_cell_item(text)` · `RS.review_block(text, with_sections)` 를 부르게 바꾸고, 384 · 387행은 상태 파일로 바꾼다. 437 · 463행의 거절과 「심은 문구가 나오지 않음」 은 그대로 잰다.
  - `test_interview_state.py` 201 · 235 · 243 · 554행, SeedAuditTest 706–768행, 824행 케이스, 853행 케이스의 뒤 세 줄.
  - `test_context_worktree_entry.sh` 의 C5 · C6 · C8 · C9 · C11–C17 · 139–147행 · 158행의 `NEW-SEED`. `run_fence` 의 `SEED_ABS` 자리를 뺀다. C1–C4 · C7 · C10 · P 는 둔다.
  - `test_interview_raw_source_entry.sh` 의 `SEED_ABS` 갈래, `test_interview_state_flow.sh` 62 · 91행.
  - 지운 케이스마다 `$TMPDIR/removed-tests-draft.md` 에 줄을 적는다.

- [ ] **Step 6: 통과를 본다.** 위 일곱에 더해 `bash T/test_seed_at_path_handoff.sh` · `bash T/test_resume_candidate_names.sh` · `bash T/test_state_storage_e2e.sh`. `context-build/SKILL.md` 가 줄었으면 `SKILL_LINE_CAP` 을 「실제 줄 수 + 8」 로 내린다.

- [ ] **Step 7: 앞 상태와 견준다.** `baseline.sh` 를 다시 돌려 `diff -r` 가 비어 있다. `check_verbatim_coverage.py` 가 옛 brief 의 첫 칸을 읽은 것도 여기서 본다.

- [ ] **Step 8: 커밋** — `feat(spec-distill): 옛 seed 로는 새 일을 시작하지 않는다`. `CHANGELOG.md` 의 `## [Unreleased]` 에 사용자가 할 일(옛 seed 대신 `/spec-distill:intent-sync` · 시작한 일은 상태 파일 경로로)을 적는다.

---

### Task 10: 부르는 곳이 없어진 코드와 테스트 지우기

**받는 AC:** AC10 · AC12

**Files:**
- Delete: `scripts/seed_body.py` · `scripts/seed_provenance.py`
- Delete: `T/test_seed_provenance.sh` · `T/test_seed_grammar_crosscheck.py` · `T/test_seed_trust_boundary.sh` · `T/test_seed_body_placeholder.py` · `T/test_seed_cut_table.sh` · `T/test_seed_input_provenance.sh`
- Modify: `scripts/seed_review_log.py` · `scripts/brief_review_state.py` · `shared/settings/legacy_names.py` · `shared/settings/brief_body.py:6, 473` · `templates/interview-seed-audit-template.md`
- Test: `T/test_seed_review_log.sh` · `T/test_r2_bypass_residue.py` · `T/grammar_vs_markdown_it_check.py` · `T/test_grammar_vs_markdown_it.sh` · `T/test_brief_review_state.py` · `T/test_brief_review_short.sh` · `T/test_legacy_names.py` · `T/test_roadmap_ontology.py` · `T/test_framing_raw_source.sh` · `T/test_seed_at_path_handoff.sh:268-271`

- [ ] **Step 1: 쓰는 곳을 다시 센다.** 과제 0 의 Step 3 을 다시 돌린다. 이 과제가 함께 걷는 곳 말고 새로 나온 것이 있으면 지우지 않고 멈춘다. 심볼릭 링크도 본다(`git ls-files -s | awk '$1==120000'`).

- [ ] **Step 2: 스크립트를 걷는다.** 설계 「걷는 것과 남기는 것」 표의 왼쪽을 지우고 오른쪽을 남긴다. `seed_review_log.py` 의 쓰지 않는 import(`argparse` · `json` · `unicodedata`)와 `brief_body.py` 의 `seed_body` 를 드는 주석 둘도 고친다. `seed_review_log.py` 의 파일 설명은 「끝난 옛 기록을 읽는 함수」 로 다시 쓴다.

- [ ] **Step 3: 옛 틀을 고친다.** 설계의 「틀 셋」 가운데 `interview-seed-audit-template.md` 는 여기서 고친다. 지우는 `_template_guidance` 가 이 틀의 괄호 글을 읽으므로 명령보다 먼저 고치면 그 테스트가 깨진다. 머리에 「옛 기록을 읽을 때만 보는 틀」 을 적고 작성 지시와 안내 괄호를 뺀다. 제목 일곱의 글자와 순서, `### 받은 글 — ` · `### 라운드 ` · `- 물은 것:` · `- 내가 읽은 것:` 꼴은 그대로다.

- [ ] **Step 4: 테스트를 걷는다.** 설계의 삭제 표에 있는 줄 범위만이다.
  - `test_seed_review_log.sh` 는 29–36행(개수를 말하는 「여섯」 은 뺀다)과 274–331행(결정 줄 왕복)만 남기고, 뒤의 것은 `raw_source.decision_lines` 로 읽게 바꾼다.
  - `test_brief_review_state.py` 208–216행의 `readback` 거절은 `--ledger-key` 없이 다시 써서 둔다.
  - `test_roadmap_ontology.py` 65행에는 `head_keys` 가 주던 두 이름을 직접 적는다.
  - `test_framing_raw_source.sh` 는 틀 항목과 77 · 119행만 걷는다. 지금 기록의 가리기 111–118행은 둔다.
  - 「고칠 때 행마다 확인」 인 행에서 보안 확인을 새로 찾으면 지우지 않고 알린다.
  - 남는 테스트의 `# guards:` 와 `--emit-scanned` 에서 없어진 경로를 뺀다: `git grep -nE 'seed_body|seed_provenance|test_seed_(provenance|grammar|trust|body|cut|input)' -- '*.sh' '*.py'`.
  - 지운 파일 · 케이스마다 `$TMPDIR/removed-tests-draft.md` 에 줄을 적는다.

- [ ] **Step 5: 통과를 본다.** 위 Test 목록에 더해 `python3 -m unittest plugins/spec-distill/tests/test_user_words.py` · `…/test_record_source.py` · `…/test_team_files.py`, `bash T/test_brief_bundle.sh` · `T/test_check_verbatim_coverage.sh` · `T/test_begin_round_snapshot.sh` · `T/test_stage_prose_trim.sh` · `shared/tests/test_copy_of_contract.sh`, `shared/tests/fixtures/docreview/ac15_ident.py` · `ac15_forge.py` 를 부르는 테스트. `scripts/*.py` 를 하나씩 import 해 실패가 없다. qg 의 `scripts/` 에서도 `legacy_names` · `brief_body` 를 import 한다.

- [ ] **Step 6: 앞 상태와 견준다.** `baseline.sh` 를 다시 돌려 `diff -r` 가 비어 있다. 과제 0 Step 3 의 이름이 산 파일에 남지 않는다(`review_entry` 와 과제 11 · 14 가 고칠 글은 뺀다).

- [ ] **Step 7: 커밋 둘** — `refactor(spec-distill): 부르는 곳이 없는 옛 seed 스크립트를 지운다`(스크립트와 그 테스트), `refactor(spec-distill): 테스트만 쓰던 brief 리뷰 옵션과 옛 이름 함수를 지운다`(`brief_review_state.py` · `legacy_names.py` 와 짝 테스트). 두 플러그인의 `CHANGELOG.md` 에 적는다.

---

### Task 11: 마무리 · 로드맵 잡기 · PR 과 머지의 글(#548 뒤)

**받는 AC:** AC3(대기 줄) · AC4 · AC5(블록 다섯 · 머지 뒤 읽기) · AC12(기록) · AC14(로드맵 잡기의 글)

**Files:**
- Modify: `skills/context-build/references/finishing.md` · `seed-input.md` · `references/compression.md` · `skills/roadmap-draft/SKILL.md` · `skills/roadmap-draft/references/pr-merge.md` · `docs/removed-tests.md`
- Test: `T/test_finish_commit_roadmap.sh` · `T/test_finish_pr_merge.sh` · `T/test_distortion_devices.sh` · `T/test_conducting_interview_stage.sh` · `T/test_request_framing_entry.sh:63-67` · `T/test_seed_at_path_handoff.sh:272-276`

**Interfaces:**
- Consumes: 과제 7 의 블록 꼴 · 과제 5 의 `intent-record: <절대경로>` 줄

- [ ] **Step 1: 기다림을 확인하고 main 을 합친다.** 「과제와 기다림」 의 규칙대로다. #548 은 이 파일들의 글을 줄이므로 아래의 줄 번호는 모두 다시 찾는다.

- [ ] **Step 2: 실패하는 테스트를 쓴다.**
  - `test_finish_commit_roadmap.sh` 3b 곁과 `test_finish_pr_merge.sh`(PR · 머지 · 다시 확인 블록), 로드맵 잡기의 커밋 블록: 형식 판 99 인 폴더에서 「작업 트리를 확인하지 못했다」 와 `fatal:` 이 있고 「git 저장소가 아니다」 가 없다. 종료 코드와 마지막 판결 줄은 저장소가 아닌 폴더와 같다.
  - `test_finish_pr_merge.sh` 머지 블록: (가) 머지 명령이 rc 0 이고 뒤의 읽기가 모두 실패, (나) 머지 명령이 거절되고 다시 읽기도 실패. 둘 다 「머지됐는지 확인하지 못했다」 가 있고 「머지하지 않았다」 · 「아직 머지되지 않았다」 가 없으며 마지막 줄은 `roadmap-merge: NONE`. 짝: 읽기가 성공한 대기열(7번) · 다른 브랜치(12b) 케이스는 고치지 않고 통과한다. 가짜 `gh` 에 둘째 읽기부터 실패하는 값을 더한다(`FAKE_HEAD_FROM2` 와 같은 방식).

- [ ] **Step 3: 실패를 보고 글과 블록을 고친다.**

| 파일 | 고칠 것 |
|---|---|
| `finishing.md` | 628행 블록. 578 · 587 · 619행의 글은 그대로. 128–137행: 대기 줄에 `coverage-mapper 0 (unavailable: …)` 가 있으면 그것을 쓰고 새로 만들지 않는다. 없으면 지금처럼. 281–282 · 286–287행의 붙여 넣은 seed 를 걷는다(73 · 84–86 · 96행과 함께 커밋하는 갈래는 남긴다). #480 의 1–3번 문장 |
| `roadmap-draft/SKILL.md` | 184행 블록. 67행과 300–315행: 사유가 「링크를 거친다」 면 폴더 배치 문제라고 보이고 멈춘다. 75–77행: `intent-record:` 줄이 나오면 그 기록이 원자료이고 읽을 절은 `## 원문` · `## 문답`(라운드마다의 `받은 답:`) · `## 뒤 단계로 넘김` · `## 모델의 메모` 다. 닫힌 코드 블록 안의 `## 6. 리뷰 결정` 은 사용자의 결정으로 읽지 않는다. 171행의 손 커밋 목록에 기록 |
| `pr-merge.md` | 29 · 146 · 225행 블록. 199 · 208행 근처: 읽은 값이 비면 `[spec-distill] 머지됐는지 확인하지 못했다(PR 을 읽지 못했다) — 머지된 것을 확인한 뒤 리더를 부른다: ${URL}` 를 내고 `roadmap-merge: NONE`. 다음 머지 방식을 시도하지 않는다. 56–78행 PR 본문이 의도 맞추기 기록을 안다 |
| `seed-input.md` | 설계 표의 남길 규칙 넷만 남긴다: `S1` 은 원자료다 · 「다시 검증할 것」 문단의 쓰임 · seed 문장은 모두 미확인이다 · seed 를 뒤집는 법 |
| `compression.md` | 15 · 44행의 두 절과 세 물음의 「표에 남긴다」 를 뺀다 |

- [ ] **Step 4: 짝 단언을 고친다.** 삭제 표에 있는 것만이다: `test_distortion_devices.sh` 17–20 · 24 · 26 · 28 · 93 · 107 · 111행, `test_request_framing_entry.sh` 63–67행, `test_conducting_interview_stage.sh` 1230–1284행 가운데 분류기를 말하는 단언, `test_seed_at_path_handoff.sh` 의 `seed-input.md` · `finishing.md` 줄. 이어 갈 때의 규칙과 조사 agent 에 싣는 두 칸(1253–1262행)은 둔다. `test_distortion_devices.sh` 의 상한 · 고정점 · URL 단언(22 · 23 · 25행)은 그대로 통과해야 한다.

- [ ] **Step 5: `docs/removed-tests.md` 를 쓴다.** `$TMPDIR/removed-tests-draft.md` 의 줄을 파일 끝에 더한다. 꼴은 그 파일 머리의 것이다. `PR #<번호>` 는 PR 이 열린 뒤 리더가 채운다고 결과 파일에 적는다. 앞의 다섯 줄(214 · 238 · 377 · 388 · 389)은 고치지 않는다.

- [ ] **Step 6: 통과를 본다.** 위 Test 여섯과 `bash T/test_handover_repairs.sh` · `bash T/test_end_gates.sh` · `bash shared/tests/test_presence_corpus_behavior.sh`.

- [ ] **Step 7: 커밋 셋** — `fix(spec-distill): 마무리와 머지가 확인하지 못한 것을 단정하지 않는다`, `fix(spec-distill): 로드맵 잡기의 글이 의도 맞추기 기록과 링크 폴더를 안다`, `docs(spec-distill): 마무리 · 압축 글의 옛 seed 를 걷는다`

---

### Task 12: `spec_review_bundle.py`(#548 뒤)

**받는 AC:** AC5(이웃 에픽) · AC6(`--bundle`)

**Files:**
- Modify: `scripts/spec_review_bundle.py:78, 134-175`
- Test: `T/test_spec_review_bundle.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 의존 칸이 깨진 로드맵 둘(한 파일 형식 · `layout: team`)에서 `neighbors --bundle …`:

```bash
assert_contains     "$nbr" "셀 수 없음: " "AC5(${layout}): 형식이 깨지면 셀 수 없다고 한다"
assert_not_contains "$nbr" "이웃 에픽 없음" "AC5(${layout}): 이웃이 없다고 하지 않는다"
assert_contains     "$out" "epic-bundle · context-brief · job" "AC6: 거절 글이 받는 종류를 모두 댄다"
```

  셋째의 가운데 값은 `legacy_names.CONTEXT_BRIEF` 의 값이다. 짝: 온전한 로드맵의 이웃 없음 케이스(지금 114–117행)는 그대로 통과한다.

- [ ] **Step 2: 실패를 본다.** Run: `bash plugins/spec-distill/tests/test_spec_review_bundle.sh`

- [ ] **Step 3: 고친다.** 상태 계산이 형식 문제를 냈으면 두 형식 모두 「이웃 에픽의 결정 — 셀 수 없음: <사유>」 를 낸다. 거절 글은 `KINDS` 와 `JOB_KIND` 에서 짓는다.

- [ ] **Step 4: 통과를 보고 커밋한다.** `fix(spec-distill): 로드맵 형식이 깨지면 이웃 에픽을 셀 수 없다고 한다`

---

### Task 13: 진입 검사를 끄기 변수 표로 옮기기(#548 · #561 · #562 · #566 · #567 뒤)

**받는 AC:** AC8

**Files:**
- Modify: `switches.md` · `README.md:155, 401-416, 426, 446-454` · `skills/spec-review/SKILL.md:21, 45-, 777` · `references/proceed-gate.md:107`
- Delete: `scripts/review_entry.py` · `T/test_review_entry.py`
- Test: `shared/tests/test_switch_tables.sh` · `T/test_review_hook_removed.py` · `T/test_review_handoff_order.sh:224-227` · `T/test_reviewing_spec_entry_fence.sh`

- [ ] **Step 1: 기다림을 확인하고 main 을 합친다.**

- [ ] **Step 2: 실패하는 테스트를 쓴다.** `test_switch_tables.sh` 의 기대 표에 네 행을 더한다. 은퇴한 행의 수와 이름의 하한은 합친 main 의 값에 맞춰 올린다(#567 이 머지되면 18 에서 22 로).

```python
("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:Stop"): ("은퇴", ("DEVBREW_SKIP_HOOKS=spec-distill:review-dispatch",)),
("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:validator"): ("은퇴", ("DEVBREW_SKIP_HOOKS=spec-distill:PostToolUse",)),
("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:reminder"): ("은퇴", ("DEVBREW_SKIP_HOOKS=spec-distill:UserPromptSubmit",)),
("spec-distill", "DEVBREW_SPEC_DISTILL_SKIP_AUTOREVIEW"): ("은퇴", ()),
```

  `entry_preflight.py` 를 돌려 재는 케이스도 더한다.
  - 이름 일곱을 하나씩 켜면 그 이름이 `[devbrew-switch]` 줄에 나온다. 한 행의 둘을 함께 켜면 한 줄에 둘 다 나온다.
  - 값 `0`, `spec-distill:Stop2`, `spec-distill:validator-v2` 는 나오지 않는다.
  - 새 네 행의 「대신할 길」: `Stop` 행과 `AUTOREVIEW` 행에는 `/spec-distill:spec-review` 가 있고, 나머지 두 행은 없다고 말한다. 네 행 모두 표의 은퇴한 이름을 하나도 권하지 않는다. `test_review_entry.py` 의 `suggested_names` 와 그 계기 확인(옛 문장에서 이름 셋을 뽑는다)을 함께 옮긴다.

- [ ] **Step 3: 실패를 본다.** Run: `bash shared/tests/test_switch_tables.sh`

- [ ] **Step 4: 한 커밋에서 옮기고 지운다.**
  - `switches.md` 와 README 의 표에 네 행. 끄는 것은 앞의 둘(`Stop` · `AUTOREVIEW`)이 「설계문서 리뷰」, 나머지는 「지워진 훅」 이다. 대신할 길은 각각 「`/spec-distill:spec-review` 를 부르지 않는다」 와 「없음 — 끌 대상이 지워졌다」.
  - `review_entry.py` · `## 진입 검사` 절과 블록 · `test_review_entry.py` 를 지운다. 블록이 사라진 뒤 `## 입력` 으로 바로 간다.
  - README 의 「은퇴한 스위치」 절은 「은퇴한 이름은 위 표에 있다」 한 줄. 155 · 426행을 맞춘다. `GC_VERBOSE` 줄은 뺀다.
  - `test_review_hook_removed.py`: 이름을 적어도 되는 곳에서 지운 두 파일과 README 의 옛 절을 빼고 `switches.md` 와 README 의 `<!-- switches:begin -->`–`<!-- switches:end -->` 구간을 더한다. 까닭을 머리 설명에 적는다. 332 · 412 · 459 · 485 · 503행을 고친다.
  - `test_reviewing_spec_entry_fence.sh`: 126–219행과 342행의 진입 부분만 걷는다. 상태 폴더 · 미커밋 · 후보 블록 케이스가 진입 블록 없이 도는지 본다.
  - `test_switch_tables.sh` 369 · 372 · 382행: 변수 이름이 나오는 파일이 둘이다.

- [ ] **Step 5: 통과를 보고 깨뜨려 본다.** 네 테스트가 통과한다. 사본에서 `switches.md` 의 새 행 하나를 지우기 · 은퇴한 이름을 대신할 길에 더하기 · 상태를 「남음」 으로 바꾸기 · 이름의 꼴 바꾸기에 `test_switch_tables.sh` 가 각각 실패한다. `git grep -nw review_entry` 가 산 파일에서 0건이다.

- [ ] **Step 6: 커밋** — `refactor(spec-distill): 은퇴한 이름을 끄기 변수 표로 옮기고 진입 검사를 지운다`. `docs/removed-tests.md` 에 펜스 케이스의 줄을 더한다. 옮긴 `test_review_entry.py` 의 확인은 적지 않는다.

---

### Task 14: 설계문서 리뷰의 커밋 블록 · brief 리뷰의 글 · README · `roadmap_write.py`(과제 13 뒤)

**받는 AC:** AC5(블록 하나 · `git_top`) · AC6(`roadmap_write.py`)

**Files:**
- Modify: `skills/spec-review/SKILL.md:900-901` · `skills/reviewing-brief/SKILL.md:179, 262` · `README.md:45, 78, 171` · `scripts/roadmap_write.py:85-92, 722`
- Test: `T/test_spec_review_commit_fence.sh` · `T/test_team_sync.sh:237` · `T/test_team_write.sh:717, 1654, 1657` · `T/test_seed_at_path_handoff.sh:265`

**Interfaces:**
- Consumes: `state_path.git_tree(d, timeout=None)` — `git_top` 에는 지금 시간 제한이 없다.

- [ ] **Step 1: 리더에게 `origin/feature/team-layout-default` 의 상태를 묻는다.** 그 브랜치가 `git_top` 을 새로 부른다. 머지됐으면 합친 뒤 부르는 곳을 다시 센다.

- [ ] **Step 2: 실패하는 테스트를 쓴다.**
  - `test_spec_review_commit_fence.sh` 의 `test_refuses_outside_git` 곁: 형식 판 99 인 레포에서 마지막 줄이 `spec-commit: REFUSED 작업 트리를 확인하지 못했다` 로 시작하고 「git 저장소가 아니다」 가 없다.
  - `test_team_write.sh`: 형식 판 99 인 폴더에서 rc 는 지금과 같고 「작업 트리를 확인하지 못했다」 와 git 의 말이 있다. 저장소가 아닌 폴더에서는 「git 작업 트리 밖이다」. 두 파일의 네 줄은 거절 머리를 「쓰지 않았다 — 」 로 기대하고, 「로드맵을 쓰지 않았다」 가 없다.

- [ ] **Step 3: 실패를 보고 고친다.**
  - `roadmap_write.git_top` 은 `git_tree` 로 가르고 예외는 `Usage` 그대로다. `main` 의 거절 머리는 `[spec-distill] 쓰지 않았다 — `.
  - `reviewing-brief/SKILL.md` 262행의 `first_cell` 행에 의도 맞추기 기록과 다른 때의 까닭과 복구 명령 `record_source.py place` 를 더한다. 명령은 `record_source.py place --interview <brief 경로>` 이다. 179행은 「적힌 건너뜀 줄은 구조 검사가 막는다」 로 좁힌다.
  - README 45 · 78 · 171행의 옛 seed 글을 걷는다. 같은 커밋에서 `test_seed_at_path_handoff.sh` 265행을 걷는다. 264행(새 모양)은 둔다.

- [ ] **Step 4: 복구 명령을 한 번 돌려 본다.** 임시 레포에서 첫 칸이 기록과 다른 brief 에 `record_source.py place` 를 돌리고 `check_verbatim_coverage.py` 가 통과하는지 본다. 처분표는 이 행을 돌려 보지 않았다고 적었다.

- [ ] **Step 5: 통과를 본다.** 네 테스트와 `bash T/test_readme_sync.sh` · `bash T/test_brief_review_meta.sh`, `python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`.

- [ ] **Step 6: 커밋 셋** — `fix(spec-distill): 설계문서 커밋과 로드맵 쓰기가 git 의 거부를 바르게 알린다`, `docs(spec-distill): brief 리뷰의 첫 칸 복구 길을 적는다`, `docs(spec-distill): README 의 옛 seed 안내를 걷는다`

---

### Task 15: 끝 확인과 전체 리뷰

**받는 AC:** AC1–AC8 · AC10–AC12 · AC14 의 마지막 확인

**Files:**
- Modify: 두 플러그인의 `CHANGELOG.md`(빠진 줄만) · 설계문서의 `## 미룸` 표(리더에게 알린 뒤)

- [ ] **Step 1: 앞 상태와 견준다.** `baseline.sh` → `diff -r` 가 비어 있다(AC10). 합친 main 이 옛 brief 나 로드맵을 더했으면 과제 0 의 커밋과 겹치는 파일만 견준다. `build_brief_bundle.py` 를 옛 brief 하나와 새 brief 하나로 돌려 본다.

- [ ] **Step 2: 걷은 것이 남지 않았는지 본다.** 과제 0 Step 3 의 이름과 `NEW-SEED` · `SEED_ABS` · `locate --seed` 를 산 파일에서 찾는다. 부르는 곳이 0 이다(AC12). 글 속 블록의 `rev-parse` 여덟 자리가 모두 `not a git repository (or any ` 로 가른다(AC5). 명령 블록을 실제로 도는 테스트가 여덟 자리를 모두 덮는지 자리마다 테스트 이름을 댄다.

- [ ] **Step 3: 판과 기록을 본다.** `git diff origin/main --name-only` 에 `plugin.json` 이 없다. 두 `CHANGELOG.md` 에 `## [Unreleased]` 가 있다. 지운 테스트마다 `docs/removed-tests.md` 에 줄이 있거나 옮긴 자리가 있다. 처분표의 PR 1 행마다 끝난 자리를 결과 파일에 적는다. 처분표를 고치는 것은 리더의 몫이다.

- [ ] **Step 4: 브랜치 전체를 리뷰한다.** 리뷰 글에 설계의 `## Acceptance Criteria` 를 그대로 싣는다. AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐)로 답하게 해 `$TMPDIR/ac-report.md` 에 적는다. AC9 · AC13 과 AC11 의 둘째 PR 몫은 `미룸 — 둘째 PR` 이다. 함께 묻는다.
  - 설계 `## 있는 것 검토` 가 고른 것(`entry_preflight.py` 와 `switches.md` · `repo_defaults.py default-branch` · `record_source.recorded` · `section6.fence_spans_in` · `REJECT` 판결)을 실제로 썼는가. 같은 것을 다시 만들지 않았는가.
  - 과제 사이의 이음매: `intent-record:` 줄을 읽는 글, `candidate:` 줄 뒤의 `REJECT` 를 읽는 글, 대기 줄을 만드는 글과 옮기는 글.

- [ ] **Step 5: AC 보고를 검사한다.** 미룸 · 빠짐과 리뷰 뒤로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-front-stage/docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md $TMPDIR/ac-report.md` · 경고를 고치지 않고 사용자에게 보인다. 전체 스위트 · push · PR · 머지는 리더가 정한다.

---

## AC 대조

| AC | 과제 | 재는 자리 |
|---|---|---|
| AC1 | 2 · 9 | `test_interview_state.py`. 붙여 넣은 seed 는 `state-file.md` 의 글이 정하고 테스트로 재지 못한다 |
| AC2 | 3 · 8 | 옮긴 케이스와 변이 표. 커밋 차례 8 → 9 → 10 |
| AC3 | 6 · 11 | `test_check_brief.sh` |
| AC4 | 5 · 11 | `test_roadmap_draft_entry.py` |
| AC5 | 1 · 2 · 5 · 7 · 11 · 12 · 14 | 설계 「테스트할 자리」 의 파일들 |
| AC6 | 3 · 12 · 14 | `test_raw_source.py` · `test_spec_review_bundle.sh` · `test_team_sync.sh` · `test_team_write.sh` |
| AC7 | 4 | `test_roadmap_render.py` |
| AC8 | 13 | `shared/tests/test_switch_tables.sh` |
| AC9 | **둘째 PR** | — |
| AC10 | 0 · 8 · 9 · 10 · 15 | `baseline.sh` 의 앞뒤 `diff` · `test_user_words.py` |
| AC11 | 15(PR 1 행). 나머지는 **둘째 PR** | 결과 파일 |
| AC12 | 0 · 10 · 11 · 15 | `git grep` 과 `docs/removed-tests.md` |
| AC13 | **둘째 PR** | — |
| AC14 | 3 · 8 · 9 · 11 | `test_raw_source_text.py` · `baseline.sh` |

## 설계 `### Deferred to plan` 13행 대조

| 행 | 자리 | 행 | 자리 |
|---|---|---|---|
| 7b7d0951 | 과제 13 Step 2(한 행의 이름은 한 줄에) | 10a70e3d | 과제 1 · 2 · 5 |
| ffdcc216 | 과제 9 Step 4(`NEW` 행의 첫째 할 일) | 59f64459 | 과제 9 · 11(글 두 자리) |
| cb964b96 | 머리의 Spec 줄(설계를 따른다) | 664b3fe2 | 과제 9 Step 1 · 3(`tree_rel`) |
| a86f8ade | 과제 7 Step 1 · 3(원격 참조와 견줌) | d1e88bad | 과제 2 Step 1 |
| f9bb5832 | 둘째 PR(`state-migration.md` 의 글) | 4537b5ab | 과제 6 · 11 |
| f12d88ee | 과제 9 Step 1(다른 작업 트리 · `RESUME`) | 806d3dc8 | 둘째 PR(테스트 합치기) |
| 441f0002 | 과제 1 · 14 | | |
