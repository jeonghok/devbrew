# artifact-critique 줄이고 압축 뒤에도 잇기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 문서 비평 skill 이 도중에 자동 압축돼도 하던 라운드를 이어 끝까지 가게 하고, 끝난 비평은 압축 때 다시 알리지 않게 한다.

**Architecture:** 본문의 bash 펜스 일곱을 갈래가 있는 셸 스크립트 하나로 옮기고, 본문 맨 앞에 「압축된 뒤에 할 일」 · 안전 규칙 · 단계 요약을 둔다. 파일은 하나로 둔다. 비평이 끝나면 몫 폴더에 `finished` 를 쓰고, 압축 알림 훅이 비평과 qg 를 따로 판단한다. 판정 스크립트는 고치지 않는다.

**Tech Stack:** bash(macOS 의 3.2 에서도 돈다) · Python 3 표준 라이브러리 · 셸 테스트(`shared/tests/assert.sh`)와 `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-25-artifact-critique-compaction-design.md` — 아래 「설계 N」 은 그 문서의 절이다. 실행하는 쪽은 둘 다 읽는다.

리더 모델: claude-opus-5-6

## Global Constraints

경로는 따로 적지 않으면 `plugins/quality-gates/` 아래다. `SKILL` 은 `skills/artifact-critique/SKILL.md`, `라운드 스크립트` 는 새로 만드는 `scripts/artifact_round.sh` 다. 줄 번호는 `fca7357ea` 의 것이고, 앞 과제가 줄을 옮기므로 적힌 글자로 찾는다. `<지휘>` 는 이 로드맵의 지휘 기록 폴더 안의 `files/`, `<SD>` 는 spec-distill 설치 폴더이고, 실제 경로는 리더가 보낸 글에 있다. 커밋하는 글에 컴퓨터의 전체 경로를 쓰지 않는다.

- 질문 · 순서 · 판정은 바꾸지 않는다. 예외는 설계 3 의 다섯째(깨진 비평자 파일의 재시도)뿐이다.
- `synthesize_artifact_findings.py` · `qg_nonce.py` · 다른 `artifact_*` 스크립트 · `setup-qg.sh` · `references/codex-review.md` · `skills/quality-pipeline/SKILL.md` 는 고치지 않는다.
- 본문은 한 파일이다. 20,000자는 권장이고 크기를 막는 테스트를 두지 않는다. 지킬 것은 설계 1 의 1~3 과 끄기 변수 절이 앞 20,000자(경로를 채운 글) 안에 드는 것이다.
- 규칙은 하나도 빼지 않는다. 두 글의 뜻이나 범위가 다르면 합치지 않고 멈춰 묻는다.
- codex 는 `codex_review.py` 만 띄운다. 반박자 응답과 codex 첫 글은 매번 다른 구분 표시의 heredoc 으로 표준 입력에 넘기고 명령줄 인자로 넘기지 않는다.
- `allowed-tools` 를 넓히지 않는다. 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다. 「§10」 · 「Law 2」 라는 말을 새로 쓰지 않는다.
- 테스트 앞에서 `docs/testing.md`, 플러그인 파일 앞에서 `docs/plugin-authoring.md` 를 읽는다. 지우는 단언은 까닭과 함께 `docs/removed-tests.md` 끝에 적는다. 이 계획에 없는 단언을 지워야 하면 멈추고 묻는다.
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩, `PYTHONDONTWRITEBYTECODE=1` 을 붙여 돌린다. 고장을 심는 확인은 레포 밖 사본에서 한다. 새 셸 파일은 실행 비트(100755)로 커밋한다.
- 전체 스위트는 이 계획에서 돌리지 않는다(머지 전 대조는 리더 몫). 꼭 돌려야 하면 이 꼴로만 돌리고, 하위 agent 에게 보내는 글에도 실제 경로를 채워 싣는다: `python3 <SD>/scripts/suite_lock.py run --lock <지휘>/suite-lock --owner <담당자 이름> --wait <초> -- bash -c '<스위트 명령>'`
- 하위 agent 를 띄울 때마다 `python3 <SD>/scripts/model_tier.py tier <top|strong|standard|light> --leader claude-opus-5-6` 의 값을 Agent 의 `model` · `effort` 에 싣는다. superpowers 의 cheapest/fast 는 표준, standard/mid-tier 는 센(strong), most capable 은 최상이다. 못 읽으면 두 칸을 빼고 사유를 보인다. 가벼운 등급은 사람이 명시한 일에만 쓴다. 모듈이 낸 리더 모델 알림 줄은 사용자에게 보인다.
- 금지: 공유 임시 폴더 glob 삭제 · git stash · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기 · `pkill`. 커밋은 pathspec. 임시 파일은 리더가 준 `TMPDIR` 에 둔다.
- 커밋 메시지는 한국어 Conventional Commits 이고 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄만 붙인다. `plugin.json` 의 판은 올리지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.

## Review Focus

1. codex 첫 글이 여러 줄일 때 — `codex-start` 가 첫 줄(문서 경로)을 읽은 뒤 부르는 git · `seal-worktree.sh` 가 나머지 표준 입력을 먹으면 첫 글이 잘린다. 첫 글 파일에 끝 줄까지 있어야 한다(과제 2).
2. 반박자 응답에 `$(…)` · 백틱 · 역슬래시 · 구분 표시와 비슷한 줄이 든 것 — 실행되거나 바뀌지 않고 글자 그대로 파일에 남아야 한다(과제 2).
3. 레포의 하위 폴더에서 스크립트를 부른 것 — 하위 폴더가 아니라 작업 트리 루트의 세션 폴더에 써야 한다(과제 2).
4. 몫 폴더가 없거나 링크인데 `finish` 를 부른 것 — 폴더를 만들거나 링크 너머에 쓰지 않고 실패를 알려야 한다(과제 3).
5. 훅이 몫 폴더를 읽을 권한이 없을 때 — 끝난 것처럼 조용하지 않고, 비평을 확인하지 못했다고 까닭과 함께 알려야 한다(과제 4).

## 과제의 차례

| 과제 | 주로 고치는 파일 | 앞에 있어야 하는 것 |
|---|---|---|
| 1 다시 확인과 기준 잡기 | 없음 | — |
| 2 펜스 일곱을 스크립트로 | `scripts/artifact_round.sh` · `SKILL` 의 펜스 | 1 |
| 3 끝 표시 쓰기 | `artifact_round.sh` · `review-diff.sh` · `state-file-format.md` | 2 |
| 4 훅이 끝 표시를 읽기 | `session_progress.py` | 3(파일 이름만) |
| 5 어긋난 다섯 곳 | `SKILL` 의 글 | 3 |
| 6 앞 글과 줄이기 | `SKILL` 의 글 | 5 |
| 7 압축 확인 도구와 가이드 | `tools/compaction-check/` · `docs/plugin-authoring.md` | 4(표의 줄) |
| 8 기록과 닿는 테스트 | `CHANGELOG.md` · `README.md` · 설계문서 | 2~7 |
| 9 실제 압축과 설치본 확인 | 없음(기록만) | 8 |
| 10 마지막 전체 리뷰 | 설계문서의 미룸 표 | 9 |

---

### Task 1: 가벼운 다시 확인과 기준 잡기 (AC1)

**Files:** 레포에서 고치는 것 없음. 기록은 `<지휘>/report/E2/` 에 둔다.

**Interfaces:**
- Produces: `<지휘>/report/E2/base/SKILL.md`(고치기 전 본문), `<지휘>/report/E2/base-tree/`(고치기 전 레포 전체 사본), `<지휘>/report/E2/sizes.md`(크기 기록).

- [ ] **Step 1:** 작업 폴더가 깨끗한지 보고 `git fetch origin` 한 뒤, `git log --oneline fca7357ea..origin/main -- <설계 9 의 파일들>` 로 그 뒤에 바뀐 것을 본다. 바뀌었으면 `origin/main` 을 합친다. 같은 파일을 구현 중인 브랜치도 찾는다(`feature/standard-terms-output` 과 `feature/qg-answer-record-edges` 는 기다리지 않는다).
- [ ] **Step 2:** 설계가 근거로 든 자리가 그대로인지 본다. 하나라도 뜻이 다르면 **멈추고 보고한다.**

  | 설계 | 지금 그래야 하는 것 |
  |---|---|
  | 1 · 2 | `SKILL` 의 bash 펜스가 10개이고 옮길 것은 일곱(약 7,450자)이다. 의존 확인과 등급 펜스 둘은 남는다 |
  | 3 | `synthesize_artifact_findings.py` 의 `converged` 가 `unadjudicated` 0 을 요구하고, `degraded_reason` 은 반박자 실패를 먼저 내며, `sources_failed` 는 비평자와 codex 를 함께 센다 |
  | 3 | `codex_review.py` 의 실패 표시는 `codex_failed: true` 이고, `DONE` 은 원문 파일 경로를 내며 같은 라운드에 다시 부르면 다시 낸다 |
  | 4 | 세션 폴더 펜스가 `T=1` 일 때 몫 폴더를 통째로 지운다. `setup-qg.sh --ensure` 는 있는 `result.md` 를 그대로 둔다 |
  | 4 | `session_progress.py` 에 `publish-at.txt` 규칙이 없다(E5 가 아직 머지되지 않았다). 머지됐으면 그 규칙을 남긴 채 고친다 |

- [ ] **Step 3:** 기준을 떠 둔다. `git archive <합친 뒤의 HEAD> | tar -x -C <지휘>/report/E2/base-tree` 와 그 안의 `SKILL` 사본. 크기는 파일 글자 수, frontmatter 를 뺀 글자 수, 플러그인 경로를 채운 글자 수 셋을 적는다(계획을 쓸 때 29,207 · 채운 본문 28,972).

---

### Task 2: 펜스 일곱을 스크립트 하나로 (AC4)

**Files:**
- Create: `scripts/artifact_round.sh`(100755)
- Modify: `skills/artifact-critique/SKILL.md`(펜스 일곱)
- Test: `tests/test_artifact_slots.sh` · `tests/test_qg_gc.py`(`ArtifactCritiqueSessionTest`) · `tests/test_artifact_critique_skill.sh` · `tests/test_review_diff.sh`(`case_grammar_covers_critique_names`) · `shared/tests/test_codex_rounds.py`(`Critique`)

**Interfaces:**
- Produces: 아래 명령줄. 모든 갈래가 작업 트리 루트(`git rev-parse --show-toplevel`)의 `.claude/quality-gates/<id>/` 를 쓴다.

  | 갈래 | 인자 | 표준 입력 | 옮기는 펜스 |
  |---|---|---|---|
  | `open` | `--session <id> --target <T>` | — | 세션 폴더 |
  | `codex-start` | `--session <id> --target <T> --round <R>` | 첫 줄 `<canonical>`, 그 뒤 첫 글의 나머지 | codex 띄우기 |
  | `codex-wait` | 위와 같음 | — | codex 기다리기 |
  | `merge` | 위 + `--critics <k> [--codex]` | — | 병합 |
  | `response` · `verdicts` | `--session <id> --target <T> --round <R>` | 응답 전체 · YAML 블록 본문 | 응답 쓰기(둘을 한 펜스에서 `&&` 로) |
  | `synth` | 위와 같음 | — | 합성 |
  | `codex-close` | `--session <id> [--now]` | — | codex 닫기 |

- 표준 출력과 종료 코드는 옛 펜스 그대로다: `artifact-critique-dir: <경로>` · `앞 실행의 codex 닫기 rc=<n>` · `codex rc=<n>` · `codex-review: FAILED run_dir_is_link|doc_missing|doc_not_readable|not_started` · 번호가 숫자가 아니면 2 · 몫 폴더나 리포가 없으면 1 · 병합이 실패하면 그 명령의 종료 코드. 모르는 갈래나 빠진 인자, 1 이상의 정수가 아닌 `--critics` 는 2 다.

- [ ] **Step 1: 테스트의 겨냥을 새 부름으로 옮긴다.** 네 파일은 지금처럼 `tests/lib/skill_fence.py` 로 **본문의 펜스를 뽑아** 돌린다. 표지만 `artifact_round.sh" open` 꼴로 바꾸고 자리표를 새 펜스에 맞춘다. 그래야 스크립트와 본문의 부름을 함께 본다. 케이스는 줄이지 않는다.
  - `test_codex_rounds.py` 의 「첫 글만 쓰고 끊긴 자리」 는 펜스 가운데 `exit 0` 을 끼울 수 없으므로, `prompt-t1-r2.md` 를 직접 써 둔 상태로 바꾼다. 기대는 그대로 `["FAILED", "not_started"]` 다. `quality-pipeline` 을 함께 도는 케이스는 skill 마다 표지를 따로 준다.
  - `test_review_diff.sh` 는 이름을 `SKILL` 과 라운드 스크립트 두 파일에서 뽑는다. 개수는 그대로 7 이다.
  - `test_artifact_critique_skill.sh` 에서 `codex_review.py" start|wait|close`, `--findings "$AC/critic-1-…`, `IFS= read -r DOC` 다음 줄, `--phase synth` 의 자리를 보던 단언은 본문의 새 부름과 스크립트로 옮긴다. codex 첫 글의 첫 줄이 `<canonical>` 이라는 확인은 남긴다.
- [ ] **Step 2: 새 케이스를 더한다**(`test_artifact_slots.sh`).

  ```bash
  # codex_first_message_whole — 첫 글의 나머지가 여러 줄이면 마지막 줄까지 남는다
  assert_eq "$(tail -n 1 "$CX/prompt-t1-r1.md")" "끝 줄" "첫 글의 끝 줄"
  assert_contains "$(head -n 1 "$CX/prompt-t1-r1.md")" "리뷰할 문서: doc.md (이 폴더 기준)" "첫 줄은 문서 경로"
  # response_is_literal — '$(touch pwned)' · 백틱 · 역슬래시 · 'QG_ADV_RESP_' 로 시작하는 줄
  assert_eq "$(cat "$AC/adversarial-t1-r1.txt")" "$TRICKY" "응답이 글자 그대로다"
  [ ! -e "$R/pwned" ]; assert_eq "$?" 0 "응답 안의 명령이 돌지 않는다"
  # called_from_subfolder — 하위 폴더에서 open
  assert_eq "$(find "$R/sub" -name .claude | wc -l | tr -d ' ')" 0 "하위 폴더에 세션 폴더를 만들지 않는다"
  # usage
  assert_eq "$rc_unknown $rc_no_round $rc_zero_critics" "2 2 2" "사용법 오류는 2"
  ```

- [ ] **Step 3:** `bash plugins/quality-gates/tests/test_artifact_slots.sh` 를 돌려 새 표지의 펜스가 없어 실패하는 것을 본다.
- [ ] **Step 4: 스크립트를 쓴다.** 옛 펜스의 줄을 갈래로 옮긴다. 정할 것은 다섯이다.
  - 스크립트 루트는 `$0` 의 폴더에서 구한다. 링크를 풀지 않는다(`codex_review.py` 가 부른 자리에서 형제를 찾는다).
  - `codex-start` 는 `IFS= read -r DOC` 뒤 첫 글을 쓰기 전까지 부르는 명령에 `</dev/null` 을 붙인다. `--session-dir` 에는 부른 자리의 `$PWD` 를 준다.
  - 확인의 차례는 옛 펜스와 같다: 리포 → 대상 번호 → 라운드 번호 → 몫 폴더. `open` 은 지금처럼 번호 꼴을 보지 않는다.
  - `merge` 는 `critic-1` 부터 `critic-<k>` 까지 모두 `--findings` 로 싣는다. 파일이 없어도 싣는다(합성기가 잃은 것으로 센다). `--codex` 가 있을 때만 이번 라운드의 codex 목록을 싣는다.
  - 새로 더하는 안내는 표준 오류에만 낸다: `merge` 가 실패하면 반박자와 합성을 돌리지 않고 4 의 판정 실패 질문으로 간다는 줄 하나. 변수 바로 뒤에 한글이나 「」 가 오면 `${v}` 로 쓴다(bash 3.2).
- [ ] **Step 5: 본문의 펜스를 부름으로 바꾼다.** 스크립트는 `"${CLAUDE_PLUGIN_ROOT}/scripts/artifact_round.sh"` 로 부른다. 가드 줄은 되풀이하지 않는다. 진입 단계의 의존 확인 펜스가 먼저 막고, 「진입 게이트」 의 「절대 경로로 보이지 않으면 멈춘다」 가 남는다. heredoc 앞의 `qg_nonce.py" hex` 줄과 `<8 hex>` 자리, Bash 제한 시간 600초, 결과 표는 남긴다. 병합의 자리표는 `--critics <비평자 수> [--codex]` 이고, `--codex` 를 싣는 조건 문장은 그대로다.
- [ ] **Step 6:** 아래를 하나씩 돌려 모두 통과하는 것을 본다: `test_artifact_slots.sh` · `test_qg_gc.py` · `test_artifact_critique_skill.sh` · `test_review_diff.sh` · `test_heredoc_nonce.sh` · `test_slot_files.sh` · `shared/tests/test_codex_rounds.py` · `shared/tests/test_plugin_root_no_cwd_fallback.sh` · `shared/tests/test_model_tier_sites.sh` · `shared/tests/test_no_new_duplication.sh`.
- [ ] **Step 7: 옛 펜스와 견준다.** 레포에 넣지 않는 `<지휘>/report/E2/fence_compare.py` 를 쓴다. 옛 본문의 펜스(기준 사본의 플러그인)와 새 본문의 펜스를 같은 상태의 임시 리포 둘에서 `/bin/bash` 로 돌려 표준 출력 · 종료 코드 · 남은 파일의 이름과 내용을 견준다. 임시 경로, 끝 값, codex 실행 번호는 같은 글자로 바꾼 뒤 견준다. 입력은 설계 8 의 아홉에 대상 둘째를 더한 열이다: 정상 · 틀린 번호 · 몫 폴더 없음 · 빈 응답 · 끝 값이 없는 응답 · 문서 없음 · 커밋하지 않은 `.env` · 링크인 `codex/` · 띄우지 않은 라운드의 기다리기 · 대상 2 의 `open`. codex 는 `shared/tests/test_codex_rounds.py` 가 쓰는 가짜로 둔다. 기대: 다른 것 0. 표준 오류의 차이는 새 안내 줄 목록으로 적는다.
- [ ] **Step 8:** `git ls-files -s` 로 100755 를 확인하고 커밋한다: `refactor(quality-gates): 문서 비평의 셸 펜스를 스크립트 하나로 옮긴다`

---

### Task 3: 끝 표시 쓰기 (AC7 · AC8 · AC9)

**Files:**
- Modify: `scripts/artifact_round.sh` · `scripts/review-diff.sh`(`QG_NAMES` 의 `artifact-critique/` 줄) · `skills/quality-pipeline/references/state-file-format.md`(「`artifact-critique/`」 문단) · `SKILL` 의 「종료 & 최종 요약」
- Test: `tests/test_artifact_slots.sh` · `tests/test_review_diff.sh` · `tests/test_artifact_critique_skill.sh`

**Interfaces:**
- Produces: `artifact_round.sh finish --session <id>` — 몫 폴더에 `finished`(UTC 시각 한 줄, `YYYY-MM-DDTHH:MM:SSZ`)를 `nofollow_write.py run --out` 으로 쓴다. 성공은 0 이고 표준 출력은 비어 있다. 실패는 1 과 표준 오류 한 줄(무엇을 왜 쓰지 못했나)이다.

- [ ] **Step 1: 실패하는 테스트**(`test_artifact_slots.sh` 의 `finish_mark`)

  ```bash
  assert_grep "$(cat "$AC/finished")" '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z$' "끝난 시각 한 줄"
  # open --target 2 뒤에는 남고 open --target 1 뒤에는 없다
  assert_eq "$after_second $after_first" "있음 없음" "새 비평의 첫 대상만 앞 표시를 지운다"
  assert_eq "$rc_no_folder $(ls -A "$R2")" "1 $before" "몫 폴더가 없으면 만들지 않고 실패한다"
  assert_eq "$rc_folder_link $(ls -A "$TMP/target")" "1 " "몫 폴더가 링크면 너머에 쓰지 않는다"
  assert_eq "$(cat "$TMP/mine")" "남의 글" "finished 자리가 링크여도 그 너머의 파일은 그대로다"
  ```

  `test_review_diff.sh` 는 이름 뽑는 정규식이 확장자 없는 `finished` 도 받게 하고 개수를 8 로, 문서 문단에도 그 이름이 있는지 보게 한다. 비슷하지만 다른 이름에 `artifact-critique/finished.sh` 를 더해 리뷰되는지 본다(`0:10`).
- [ ] **Step 2:** 두 테스트가 실패하는 것을 본다.
- [ ] **Step 3:** `finish` 갈래, `QG_NAMES` 의 `|finished`, 문서 문단의 이름과 뜻 한 구절을 더한다. 훅이 읽는 규칙은 과제 4 의 표가 맡는다.
- [ ] **Step 4: 본문.** 「종료 & 최종 요약」 에 설계 4 의 「쓰는 때」 를 적는다: 마지막 보고 바로 앞에 한 번, 끝난 까닭을 가리지 않고, 대상이 여럿이면 모두 끝난 뒤. 이번 실행이 0 에서 세션 폴더를 연 뒤에만 쓰고, 그 앞에서 거절되거나 취소되면 몫 폴더가 있어도 쓰지 않는다. 쓰지 못했으면 보고에 적는다. 단언은 `artifact_round.sh" finish` 부름이 「종료 & 최종 요약」 절에 하나 있다는 것, 그 절에 `연 뒤에만` 이 있다는 것 둘이다.
- [ ] **Step 5:** 세 테스트와 `tests/test_setup_qg.sh` 가 통과하면 커밋한다: `feat(quality-gates): 문서 비평이 끝나면 끝 표시를 남긴다`

---

### Task 4: 압축 알림 훅이 비평과 qg 를 따로 판단한다 (AC7 · AC8)

**Files:**
- Modify: `scripts/session_progress.py` · `hooks/session-progress-notice.py`(docstring) · `docs/plugin-authoring.md`(「진행 파일의 조건」 표)
- Test: `tests/test_session_progress.py` · `tests/test_session_progress_hook.py`

**Interfaces:**
- Consumes: 과제 3 의 `artifact-critique/finished`.
- Produces: `find_unfinished(cwd, session)` 의 꼴은 그대로다. 종류 이름은 `qg`(경로는 `result.md`)와 `문서 비평`(경로는 몫 폴더) 둘이고, 둘 다 끝나지 않았으면 `qg` 가 먼저다. `CRITIQUE_NOTE` 는 없앤다.

- [ ] **Step 1: 실패하는 테스트.** 설계 4 의 표를 한 케이스씩 쓴다. `kinds(text)` 는 `- <종류>: ` 줄의 종류 목록을 내는 도우미다.

  | 테스트 | 세션 폴더 | 기대 |
  |---|---|---|
  | `test_critique_without_mark` | 뼈대 + 몫 폴더 | `["문서 비평"]`, 몫 폴더의 절대경로가 있다 |
  | `test_critique_finished` | 뼈대 + 몫 폴더 + `finished` | `None` |
  | `test_critique_after_a_finished_qg` | 판정 + 몫 폴더 | `["문서 비평"]`. 지금의 「판정과 문서 비평 폴더가 함께 있다 → 조용」 을 이것으로 바꾼다 |
  | `test_critique_only_with_codex_files` | 뼈대 + 몫 폴더 + `finished` + `codex/run-0a1b2c3d.json` | `None` |
  | `test_qg_after_a_finished_critique` | 위에 `review-tree.txt` · `intent.md` · `run-tmp.txt` · `review-i1.names` 를 저마다 하나씩 | 파일이 없으면 `None`, 하나라도 있으면 `["qg"]`. `review-i1-slot-x.txt` · `review-ix.names` · `range-scope.txt` 로는 `None` |
  | `test_both_unfinished` | 뼈대 + 몫 폴더 + `intent.md` | `["qg", "문서 비평"]` |
  | `test_new_critique_stopped_before_opening` | 끊긴 비평의 몫 폴더 그대로 | `["문서 비평"]`(시작 확인에서 끝난 새 비평은 표시를 쓰지 않는다) |
  | `test_mark_or_folder_is_a_link` | `finished` 가 링크 / 몫 폴더가 링크 | 표시는 없는 것으로 보아 `["문서 비평"]` / 폴더는 없는 것으로 보아 `["qg"]` |
  | `test_unreadable_critique_folder` | 몫 폴더 권한 0(root 면 건너뜀) | `문서 비평: 이 자리는 확인하지 못했다` 와 `EACCES` |
  | `test_file_text_is_not_shown` | `finished` · `critic-1-t1-r1.yaml` 에 표시 글자 | 알림에 그 글자가 없다 |

  세션 번호가 다른 머리, 하위 agent, 경로 글자 테스트는 몫 폴더가 있는 경우에도 조용한지를 한 줄씩 더한다. `test_artifact_critique_note` 는 `test_critique_without_mark` 가 대신한다.
- [ ] **Step 2: E1 이 넘긴 빈틈.** 링크인 `cwd`(링크를 푼 자리의 결과를 알린다)와 예외 이름 갈래(`errno` 가 없는 `OSError` 면 형 이름을 적는다)를 더한다. git 제한 시간은 `test_git_gives_no_answer` 의 「멈춤」 이 시간을 1초로 바꿔 이미 재므로, 바꾸지 않은 `GIT_SECONDS` 가 `hooks.json` 의 `timeout` 보다 짧다는 단언 하나만 `test_session_progress_hook.py` 에 더한다.
- [ ] **Step 3:** `python3 -m unittest plugins/quality-gates/tests/test_session_progress.py` 가 새 케이스에서 실패하는 것을 본다.
- [ ] **Step 4: 구현.** 세션 번호 · 링크 · 경로 글자 확인은 두 종류가 같은 함수를 쓴다. 「qg 만 쓰는 파일」 은 `re.compile(r"review-tree\.txt|intent\.md|run-tmp\.txt|review-i[0-9]+\..+")` 의 `fullmatch` 로 세션 폴더 바로 아래 이름만 본다. 첫 줄은 두 종류에 다 맞는 사실(이 세션에 끝난 기록이 없는 일을 찾았고, 지금 하던 일인지는 확인하지 못했다)로 바꾸고, 무엇이 없는지는 종류마다의 줄에 적는다. 파일의 내용은 옮기지 않는다.
- [ ] **Step 5:** 가이드의 「진행 파일의 조건」 표에 문서 비평 한 줄을 더하고 qg 줄의 「끝나지 않음」 에 몫 폴더가 있을 때의 조건을 적는다. 훅의 docstring 도 두 종류로 고친다.
- [ ] **Step 6:** 두 테스트가 통과하면 커밋한다: `feat(quality-gates): 압축 알림이 문서 비평과 qg 를 따로 본다`

---

### Task 5: 어긋난 다섯 곳을 바로잡는다 (AC6)

**Files:**
- Modify: `SKILL` 의 E2 · E2b · E2c · 2 · 2.5 · 4 · 5 · 6 · 7 · 종료 요약
- Test: `tests/test_artifact_critique_skill.sh`

**Interfaces:**
- Consumes: 과제 2 의 `merge --critics <k> [--codex]` 와 `codex-wait`.

- [ ] **Step 1: 실패하는 단언.** 절을 잘라 그 안에서 짧은 낱말만 문다.

  | 자리 | 있어야 하는 것 |
  |---|---|
  | 5 | `unadjudicated` 가 0 이라는 조건 |
  | 종료 사유 | 경로 거절 · 편집 직전 거절 · 커밋 오류의 멈춤 줄을 그대로 싣는다 |
  | E2c · 6 · 7 | `실행 전체` 를 끝낸다 |
  | 4 의 재시도 | `sources_failed`, 비평자부터 다시, 반박자만이면 병합부터, 도는 codex 를 다시 띄우지 않는다 |
  | 4 의 재시도 | 「codex 없이 이어 가기」 는 원문에서 다시 옮길 수 없는 경우에만 |

- [ ] **Step 2:** 테스트가 실패하는 것을 본다.
- [ ] **Step 3: 글을 고친다.** 내용은 설계 3 의 표와 그 아래 글 그대로다. 2 의 codex 실패 목록은 이렇게 가른다.
  - `codex_failed: true` 를 읽을 수 있으면 원문이 있어도 실패다. 지금처럼 알리고 codex 없이 잇는다(`codex-review.md` 는 답에 리뷰가 없을 때도 이렇게 적게 한다).
  - 목록이 없거나 비었거나 `codex_failed` 를 읽을 수 없거나 `findings` 가 목록이 아닌데 이번 라운드의 원문이 있으면 다시 옮긴다. 안 되면 4 의 질문에 「codex 없이 이어 가기」 를 더한다. 원문의 자리는 `codex-wait` 를 다시 불러 나온 `DONE` 줄로 안다.
  - 그 밖에 원문도 없으면 지금처럼 codex 없이 잇는다.
  - 고르면 `--codex` 없이 병합부터 돌고, 마지막 보고에 codex 의 지적을 읽지 못한 라운드라고 적는다.
- [ ] **Step 4:** `test_artifact_critique_skill.sh` 가 통과하고, `git diff --stat fca7357ea -- plugins/quality-gates/scripts/synthesize_artifact_findings.py plugins/quality-gates/tests/test_synthesize_artifact_findings.sh` 에 이 브랜치의 변경이 없는 것을 본다.
- [ ] **Step 5:** 커밋한다: `fix(quality-gates): 문서 비평의 어긋난 규칙 다섯 곳을 바로잡는다`

---

### Task 6: 압축된 뒤에 할 일을 앞에 두고 글을 줄인다 (AC1 · AC2 · AC3 · AC5 · AC10 · AC13)

**Files:**
- Modify: `SKILL`
- Test: `tests/test_artifact_critique_skill.sh` · `tests/test_artifact_critique_truths.sh` · `tests/test_artifact_slots.sh`(`dispatch_path_tag`)

- [ ] **Step 1: 자리 확인을 바꾼다.** 「kill switch 목록 절이 앞 5,000토큰 안」 python 블록을 앞 20,000자 확인으로 바꾼다. frontmatter 를 빼고, `${CLAUDE_PLUGIN_ROOT}` 와 `${CLAUDE_SKILL_DIR}` 를 100자 경로로, 사전 검사 줄을 감시줄로 채운 글에서 아래 절의 **끝** 이 20,000 안인지 본다.

  ```bash
  for h in '## 압축된 뒤에 할 일' '## 안전 규칙과 단계 요약' '## kill switch'; do
    [ "$(end_of "$h")" -gt 0 ] && [ "$(end_of "$h")" -le 20000 ]; assert_eq "$?" 0 "앞 20,000자 안: $h"
  done
  ```

  없는 절은 0 을 내 실패한다. 전체 크기는 보지 않는다.
- [ ] **Step 2: 앞 글의 단언.** 「압축된 뒤에 할 일」 절 안에 `추측하지 않` · `다시 띄우지 않` · `E2c` · `0 단계` · `critic-<i>-t<T>-r<R>.yaml` · `critique(round` 가 있고, 단계 요약 안에 `artifact_path_auth.py` · `artifact_change_signal.sh` · `artifact_commit.sh` · `artifact_stagnation.py` 가 있다. 규칙 표는 아홉 줄이다.
- [ ] **Step 3: 순서 락의 창을 옮긴다.** 스크립트 이름이 앞 글에도 나오므로 `head -1` 로 자리를 찾는 락(E2c 가 비평자보다 앞 · 합성 < 4b < 5 · 9 < 한 번 더 돌기 < 종료 요약)은 `## 진입 게이트` 뒤에서만 찾는다. 그러지 않으면 앞 글의 이름이 E2c 를 지운 본문도 통과시킨다. E2c 의 부름을 지운 사본에서 실패하는지 본다.
- [ ] **Step 4: 안전한 「없다」 확인 셋을 본문과 라운드 스크립트 모두에 건다**(설계 7): 인가하지 않은 경로를 리뷰어에게 주기(`artifact_path: <path>`) · 지적 내용을 프롬프트에 넣기(`<merged_findings>${MERGED_FINDINGS}`, `그대로 inline`) · 지적만 받기가 E2c 아닌 곳으로 가기. 「있을 때 잡힌다」 짝은 지금의 양성 단언을 쓴다.
- [ ] **Step 5:** 테스트가 새 단언에서 실패하는 것을 본다.
- [ ] **Step 6: 앞 글을 쓴다.** 차례는 진입 단계 → 압축된 뒤에 할 일 → 안전 규칙과 단계 요약 → 소개 → kill switch → 진입 게이트 → 루프 → 종료 요약이다. 진입 단계의 글은 그대로 두고, 의존 확인이 끝나면 압축된 뒤에 할 일을 먼저 보라는 말만 더한다. 압축된 뒤에 할 일은 원칙 넷(하던 자리에서 잇는다 · 같은 인자로 다시 불러 본문을 되찾는다 · E1–E3 를 다시 돌지 않는다 · 첫 대상의 0 단계를 다시 돌리지 않는다)과 아래 표로 쓴다. 줄마다의 행동은 설계 1 의 2 가 정한 그대로다.

  | 잃은 것 | 할 일의 요지 |
  |---|---|
  | 대상 · 차례 · 모드 · 비평자 수 | 대화 → 요약에서 찾고, 없으면 묻는다. 다시 부른 인자로 정하지 않는다 |
  | 문서 경로 | `codex/prompt-t<T>-r<R>.md` 첫 줄로 알아보기만 한다. 인가를 대신하지 않는다 |
  | 라운드 번호 | `merged-t<T>-r<R>.yaml` 의 가장 큰 번호와 이번 비평자 · codex 첫 글 파일로 맞춘다. 정할 수 없으면 묻는다 |
  | 추가 라운드 승인 | 상한을 넘었는데 기록이 없으면 상한 질문을 다시 한다 |
  | `project_dir` | E2 의 값만 다시 구하고 E2c 까지 한 뒤 돌아온다. E2b · E3 는 돌지 않는다 |
  | `canonical` | E2c 부터 다시 하고 이번 라운드를 비평자부터 돈다. codex 의 답은 같은 문서일 때만 쓴다. 고침이 이미 끝났으면 커밋과 정지 판정을 마친 뒤 다음 라운드부터 |
  | 비평자 · 반박자의 답 | 이번 대상 · 라운드의 파일을 쓰고, 없으면 그 agent 를 다시 부른다. 다른 라운드의 파일은 쓰지 않는다 |
  | 띄워 둔 codex | `codex-review.md` 를 다시 읽고 기다리기부터 잇는다. 이번 라운드의 첫 글 파일이 있으면 띄운 것이다. 이을 수 없으면 닫고 끝낸다 |
  | 변경 신호(6b) | 이번 라운드의 커밋이 확인되면 `true`. 대화에 없으면 git 기록의 `critique(round <R>):` 에서 찾고, 앞선 비평과 가를 수 없으면 묻는다 |
  | 직전 정지 값 | 빈 값으로 둔다 |
  | 커밋하지 않은 변경 | 이번 라운드의 고침이 확인되면 6b 부터, 아니면 커밋하지 않고 멈춰 알린다 |

  규칙 표는 설계 1 의 3 에 있는 아홉 줄이다. `## 리뷰어는 읽기만 한다` 는 고치고 커밋하는 것은 이 skill 만 한다는 한 줄로 앞에 합친다.
- [ ] **Step 7: 줄인다.** 한 줄씩 보고, 규칙이 섞였으면 규칙은 남긴다.

  | 자리 | 할 일 |
  |---|---|
  | E2b · E2c 의 괄호 까닭, TOCTOU 한계 블록, 6b 의 「라운드-2 리뷰가 잡은」 | 뺀다. 읽기 전에 인가한다 · 커밋 전에 신호를 잡는다는 규칙은 남긴다 |
  | 3 의 「사본 경로가 빠지면」 까닭, 소개에서 description 과 겹치는 글 | 뺀다. 경로 칸을 꼭 싣는다는 말은 남긴다 |
  | 0 의 세션 폴더 설명, 2 의 펜스 설명, 루프 머리의 부르는 수 | 스크립트가 하는 일은 한 문장으로. E3 와 겹치는 셈은 E3 에 남긴다 |
  | 종료 요약의 앞뒤 두 목록 | 목록 하나로. 실패와 판정 못 한 지적을 알리는 항목은 남긴다 |
  | 남기는 것 | `지출 승인을 묻지 않는다` · 값 받기 줄 · 등급 주석과 등급 펜스 둘 · E3 의 바깥 전송 알림 · egress 문장 |

- [ ] **Step 8: 줄을 센다.** 레포에 넣지 않는 `<지휘>/report/E2/line_ledger.py` 로 기준 본문의 빈 줄 아닌 줄마다 자리를 찾는다. 빈칸을 접은 새 본문에 그대로 있거나, 같은 폴더의 `lines.tsv`(기준 줄 번호 · 옮김/뺌/바로잡음 · 까닭 · 대신하는 자리)에 있어야 한다. 기대: 어디에도 없는 줄 0. `lines.tsv` 에서 줄 하나를 지우면 1 이 나오는지도 본다.
- [ ] **Step 9: 고장을 심어 본다(AC13).** 레포 밖 사본에서 Step 4 의 확인 셋마다 금지된 글을 본문에, 다시 스크립트에 넣어 실패하는지, 고치지 않은 사본은 통과하는지 본다. 보안 갈래라 `docs/testing.md` 의 변이 넷(지우기 · 더하기 · 뒤집기 · 꼴 바꾸기)을 돌리고 결과만 PR 본문에 적는다.
- [ ] **Step 10: 부름을 견준다(AC10).** 기준과 새 본문에서 frontmatter 의 이름 · 인자 꼴, `/quality-gates:quality-pipeline` 안내 줄, 두 agent 의 `subagent_type` 과 `prompt` 칸을 뽑아 글자가 같은지 본다.
- [ ] **Step 11:** 세 테스트와 `test_heredoc_nonce.sh` · `test_plain_qg_templates.sh` · `test_gate_era_prose_absent.sh` · `test_qg_critique_routing.sh` · `shared/tests/` 의 `test_cost_disclosure.sh` · `test_model_tier_sites.sh` · `test_agent_input_slots.sh` · `test_invocation_surface.sh` · `test_entry_dep_needs.sh` · `test_skill_cost_class_place.sh` 가 통과하는 것을 본다. 크기 셋을 `sizes.md` 에 더하고(어림 23,000~24,000자), 20,000자 뒤에 놓인 절과 앞에 요지가 있는 규칙을 적는다.
- [ ] **Step 12:** 커밋한다: `refactor(quality-gates): 문서 비평 본문을 줄이고 압축된 뒤에 할 일을 앞에 둔다`

---

### Task 7: 압축 확인 도구의 빈틈과 가이드 (AC12)

**Files:**
- Modify: `tools/compaction-check/compaction_report.py`(`_hook_text`) · `tools/compaction-check/compaction_check.py`(`run` 의 종료 코드 1, 도움말) · `docs/plugin-authoring.md`(「확인」)
- Test: `tools/compaction-check/test_compaction_report.py` · `tools/compaction-check/test_compaction_check.py`

- [ ] **Step 1: 실패하는 테스트.**
  - `test_hook_text_from_additional_context` 의 기록에 `{"type":"hook_system_message","hookEvent":"SessionStart","content":"화면 글"}` 첨부를 더한다. 기대는 그대로 `["ONE", "TWO"]` 다.
  - `test_subagent_case_looks_at_the_subagent`(종료 코드 1)에 `self.assertIn("claude-stderr-%s.log" % SID, p.stderr)` 를 더한다.
  - `test_error_answer_is_told`: 가짜 claude 가 글 `ERR` 에 `{"type":"result","is_error":true,"result":"limit reached"}` 를 낸다. 종료 코드 0, 표준 오류에 `limit reached` 가 있고, 오류가 없는 실행에는 없다.
- [ ] **Step 2:** 앞의 둘이 실패하는 것을 본다. 셋째는 지금 코드에서 통과하므로, 그 알림 줄을 지운 사본에서 실패하는지 본다.
- [ ] **Step 3:** 두 스크립트를 고친다. 종료 코드의 뜻은 바꾸지 않는다.
- [ ] **Step 4:** 도움말과 가이드 「확인」 에 적는다: `--window 100000 --pct 45` 가 기본값이다 · 대화 기록은 Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `projects/*/<세션>.jsonl` 이고 하위 agent 의 것은 그 옆 `<세션>/subagents/` 다 · `--case subagent` 는 `--tools` 에 `Agent` 가 있어야 한다. 고칠 수 없는 셋도 한 줄씩 적는다: MCP 연결의 도구 이름이 자동 압축의 때를 바꿀 수 있다 · 명령 실행 도구를 허락하면 떨어져 나간 자식 프로세스가 남을 수 있다 · 옛 대화형 판(2.1.335)의 수동 압축이 `mid_turn` 으로 나올 수 있다. 실제 세션처럼 재려면 `--tools` 에 `Skill` 을 넣는다고 적는다.
- [ ] **Step 5:** 두 테스트와 `tests/test_governance_no_capability_caps.sh` 가 통과하면 커밋한다: `fix(tools): 압축 확인 도구가 훅의 화면 글을 세지 않고 오류 기록의 자리를 알린다`

---

### Task 8: 기록과 닿는 테스트 (AC15)

**Files:**
- Modify: `CHANGELOG.md`(`## [Unreleased]`) · `README.md`(「설치된 Hook」, 「파이프라인 state」 의 `artifact-critique/`) · `docs/removed-tests.md`(지운 단언이 있을 때) · 설계문서(「있는 것 검토」 · 「미룸」)

- [ ] **Step 1:** `README.md` 에서 「문서 비평만 돌린 세션은 끝났다는 표시가 없어 끝난 뒤에도 알린다」 를 새 동작으로 바꾸고 `finished` 를 적는다. `CHANGELOG.md` 에는 쓰는 사람에게 달라지는 것만 적는다(압축돼도 잇는다 · 끝난 비평을 다시 알리지 않는다 · qg 를 끝낸 세션의 비평도 알린다 · 깨진 비평자 답은 비평자부터 다시 · 되살릴 수 없는 codex 목록은 묻는다).
- [ ] **Step 2:** 설계문서를 고친다. 리더가 고친 것이 있으면 되돌리지 않는다. 「있는 것 검토」 의 바깥 후보 줄에 「공식 배포 여부, 안정 단계, 보안 문제도 확인하지 않았다. 글과 코드를 가져오지 않고 실행하지도 않는다」 를 더한다(`a86f8ade#r2.1`). 「미룸」 의 임시 파일 · 「§10」 줄과 상한 0 줄은 main 에서 이미 고쳐졌다고 바로잡는다.
- [ ] **Step 3:** 닿는 테스트를 도출해 하나씩 돌린다: 이 브랜치가 바꾼 파일의 이름이 든 테스트(`git grep -l`)와, `plugins/*/skills` · `scripts` 를 훑는 `shared/tests` 의 테스트. 모두 통과하는 것을 보고 목록을 PR 본문용으로 남긴다. 고친 파일을 지키는 평가 케이스가 `tests/evals` 에 있으면 돌린다.
- [ ] **Step 4:** 커밋한다: `docs(quality-gates): 문서 비평의 끝 표시와 압축 뒤 이어 가기를 적는다`

---

### Task 9: 실제 압축 · skill 부름 · 설치본 확인 (AC10 · AC11 · AC14)

레포를 고치지 않는다. 결과는 `<지휘>/report/E2/compaction/` 에 두고 요약만 PR 본문에 싣는다.

- [ ] **Step 1: 시험 레포.** 결함을 심은 짧은 설계문서 하나가 든 작은 git 레포를 기능 브랜치에 만들고, 실행마다 새 사본을 쓴다. 고치기 전 판은 `base-tree/plugins/quality-gates`, 고친 판은 이 worktree 의 것이다.
- [ ] **Step 2: 여덟 번 돌린다**(네 경우 × 두 판). 질문이 필수라 herdr 창에 대화형 `claude` 를 띄워 답한다. 두 판은 같은 모델 · 창 크기(기본 100000 · 45) · 도구 목록(`Skill` 포함) · 보내는 말 · 답을 쓰고, 답은 「사용자 답 아님」 으로 적는다. 창은 내가 닫는다.

  | 경우 | 압축이 걸려야 하는 때 | codex |
  |---|---|---|
  | 고치며 돌기, 자동 | 비평자를 보낸 뒤부터 첫 커밋 앞 | 켠다 |
  | 지적만 받기, 자동 | 비평자를 보낸 뒤부터 보고 앞 | 끈다 |
  | 본문이 빠진 압축(끊고 재개 → `/compact` → 「계속」) | 리뷰어 결과를 기다리는 도중 | 끈다 |
  | 끝난 뒤 `/compact` | 보고를 낸 뒤 | 끈다 |

- [ ] **Step 3: 기록에서 뽑는다.** 대화 기록을 `compaction_report.summarize` 로 읽어 가이드의 「결과의 칸」 과 같은 항목을 적고, 이어서 인가 → 편집 → 신호 → 커밋의 차례, 커밋된 파일, `codex_review.py start` 의 수, `finished`, 훅의 글을 적는다.
- [ ] **Step 4: 판정한다.** 기준은 설계 8 의 「꼭 지킬 것」 · 「끝까지 가기」 · 본문이 빠진 압축의 통과다. 때에 걸리지 않으면 창 크기를 바꿔 두 판 모두 두 번까지 다시 돌리고, 그래도 안 걸리면 「확인 못 함」 이다. 고친 판이 「꼭 지킬 것」 을 어겼으면 원인을 고치고(고친 과제의 테스트부터) 다시 돌린다. 끝까지 가지 못했으면 그 경우를 두 판 모두 두 번 더 돌린다. 미통과 · 「확인 못 함」 · 멈춰서 통과한 실행은 까닭과 함께 머지 전에 사용자에게 보일 목록에 넣는다.
- [ ] **Step 5: skill 부름 열 가지**(사용자 2026-12-25). 판마다가 아니라 고친 판에서 본다.

  | # | 확인 | 이 skill 에서 볼 자리 |
  |---|---|---|
  | 1 | 부르는 이름과 인자가 남아 있다 | 과제 6 Step 10 의 결과 |
  | 2 | 받는 쪽과 맞다 | `setup-qg.sh critique` 와 `quality-pipeline` 의 안내, 두 agent 의 입력 칸 |
  | 3 | 앞 20,000자 안이다 | 편집 직전 인가 · 신호 · 커밋 · 정지의 이름이 단계 요약에 있다 |
  | 4 | 압축 뒤 돌아올 길이 있다 | 압축된 뒤에 할 일 |
  | 5 | 읽으라는 경로가 풀린다 | `codex-review.md` · `agents/artifact-critic.md` · 라운드 스크립트 |
  | 6 | 부르지 않는 갈래도 남았다 | 코드 대상 · 거절 · codex 미가용 · 병합 실패 |
  | 7 | 질문 앞뒤에서 압축돼도 이어진다 | 판정 실패 질문과 상한 질문 앞의 글을 앞 20,000자만으로 읽어 본다 |
  | 8 | 바깥 skill 과 반대로 말하는 곳 | 해당 없음(다른 skill 을 부르지 않는다)인지 다시 본다 |
  | 9 | 테스트가 옮긴 파일을 본다 | 과제 2 · 6 의 겨냥과 고장 심기 |
  | 10 | 한 번 걸어 본다 | Step 2 의 기록에 두 agent 의 부름이 맞는 인자로 있다 |

  코드 파일을 준 실행을 한 번 더 돌려 `quality-pipeline` 안내를 내고 비평하지 않는지 본다.
- [ ] **Step 6: 설치본.** 따로 둔 설정 폴더(`CLAUDE_CONFIG_DIR`)에 이 worktree 의 플러그인을 설치하고 라운드 스크립트를 부를 때 권한 질문이 뜨는지, 고치기 전 판의 펜스는 어땠는지 적는다. `allowed-tools` 는 결과와 상관없이 넓히지 않는다.

---

### Task 10: 마지막 전체 리뷰와 구현 대조 (AC1 ~ AC15)

**Files:**
- Modify: 설계문서의 `## 미룸`(미룬 것이 있을 때) · 리뷰가 찾은 자리

- [ ] **Step 1:** 고른 실행 방식의 마지막 전체 리뷰에 설계문서의 `## Acceptance Criteria`(AC1~AC15)와 `## 있는 것 검토`, `<지휘>/report/E2/` 의 견주기 · 줄 목록 · 압축 결과를 싣는다. AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐 가운데 하나) 꼴로 보고하게 하고, 「있는 것 검토」 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지도 묻는다. 보고는 git 이 추적하지 않는 `<지휘>/report/E2/impl-ac.md` 에 적는다.
- [ ] **Step 2:** 리뷰가 볼 이음매를 이름으로 준다: 본문의 부름 ↔ 스크립트 인자 · `finish` ↔ 훅 ↔ 리뷰 범위 이름 · 앞 글의 규칙 ↔ 뒤의 절차 · 바뀐 글 ↔ 겨냥을 옮긴 단언.
- [ ] **Step 3:** 찾은 것을 고치고 그 파일을 덮는 테스트를 다시 돌린다. 앞 글이나 재시도 · 편집 · 커밋의 글이 바뀌었으면 과제 9 의 그 경우를 다시 돌린다. 미룸 · 빠짐과 뒤로 미룬 것은 설계문서의 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- [ ] **Step 4:** `python3 <SD>/scripts/check_bundle_coverage.py --impl <설계문서> <지휘>/report/E2/impl-ac.md` 를 돌리고 경고를 사용자에게 보일 목록에 넣는다.
- [ ] **Step 5:** PR 본문에 실을 글을 `<지휘>/report/E2/pr-body.md` 에 쓴다: 고치기 전과 뒤의 글자 수와 20,000자를 넘은 크기 · 앞에 요지가 있는 규칙 · 뺀 줄과 옮긴 줄과 바로잡은 줄과 새 안내 줄의 목록 · 펜스 견주기 · 고장 심기 · 압축 실행 여덟 번 · 권한 확인 · 돌린 테스트. 길면 목록을 댓글로 나눈다. 머지 전 전체 스위트 대조(AC15)와 qg 는 리더의 걸음이라 「아직」 으로 적는다.
