# quality-pipeline 줄이고 나누기 (첫째 PR) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `quality-pipeline` 이 도중에 압축돼도 지금 단계의 파일 하나를 다시 읽어, 고치기 전과 같은 질문 · 순서 · 판정 규칙으로 끝까지 가게 한다.

**Architecture:** 논리가 든 셸 펜스를 하는 일마다 스크립트로 옮기고, 쓰이지 않는 글을 뺀 뒤, 본문에는 흐름과 안전 규칙만 남기고 단계의 글을 여섯 파일로 나눈다. 테스트는 본문과 단계 파일을 되붙인 글을 본다. 압축 알림 훅은 판정을 적고 게시하기 전의 실행도 알린다.

**Tech Stack:** bash(macOS 의 3.2 에서도 돈다) · Python 3 표준 라이브러리 · 셸 테스트(`shared/tests/assert.sh`)와 `unittest` · `tools/compaction-check/`.

**Spec:** `docs/superpowers/specs/2026-12-25-quality-pipeline-split-design.md` — 아래 「설계 N」 은 그 문서의 절이다. 실행하는 쪽은 둘 다 읽는다. 이 계획은 AC1–AC12 · AC20–AC22 와, PR 마다 보는 AC17–AC19 가운데 이 PR 의 것을 맡는다. 둘째 PR(`qg-review.md`)은 다루지 않는다.

리더 모델: claude-opus-5-6

## Global Constraints

**이름.** 경로는 따로 적지 않으면 `plugins/quality-gates/` 아래다. `SKILL` 은 `skills/quality-pipeline/SKILL.md`, `단계/` 는 `skills/quality-pipeline/references/` 다. 자리는 줄 번호가 아니라 적힌 절 · 펜스 이름으로 찾는다. 수는 합침 커밋 `6bddec8e7` 에서 쟀다.

**실행할 때 얻는 자리.** 이 글에는 컴퓨터의 전체 경로를 적지 않는다. 커밋하는 다른 글도 같다.

- `$SD` — 설치된 spec-distill 플러그인 폴더. 리더가 보낸 글에 있다.
- 「보낸 글의 스위트 잠금 경로」 — 리더가 보낸 글에 있다.
- `<보고>` — 이 에픽의 보고 폴더. 보낸 글에 있고, 없으면 `python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap <로드맵> --kind report --name E5` 가 종료 코드 0 으로 낸 첫 줄이다. git 이 추적하지 않는다.

**바꾸지 않는 것**

- 질문 · 순서 · 판정 기준 · 리뷰어 구성은 그대로다. 옮긴 펜스는 같은 입력에 표준 출력, 있던 오류 줄, 종료 코드, 남기는 파일이 글자까지 같다. 다를 수 있는 것은 설계 2 의 예외 열하나뿐이다. 그 밖에 달라질 것 같으면 구현하기 전에 멈추고 묻는다.
- 새로 더하는 안내는 표준 오류의 따로 된 줄로만 내고, 줄마다 `<보고>/new-lines.md` 에 적는다. 절 · 펜스 이름만 고친 오류 줄은 `<보고>/renamed-lines.md` 에 전후를 적는다.
- `--new-failures` 의 값 셋(`<수>` · `<수>-partial` · `unmeasured`)과 `verdict.py --emit-args` 가 정한다는 것, 메모 지우기가 실행 임시 폴더 지우기보다 앞이라는 순서(#567)를 지킨다. #581 이 뺀 번호와 낡은 말을 다시 넣지 않는다.
- 이미 있는 스크립트(`verdict.py` · `synthesize_findings.py` · `render-terminal.py` · `publish-comment.sh` · `setup-qg.sh` · `qg-worktree.sh` · `codex_review.py` 등)의 인자와 출력, `allowed-tools`, `skills/artifact-critique/`, `qg-review.md`, 외부 플러그인의 글은 고치지 않는다.
- 규칙은 하나도 빼지 않는다. 두 글의 뜻이나 범위가 다르면 합치지 않고 묻는다. 낱말만 바꾸려고 글을 고치지 않는다. 스크립트 출력을 인용한 줄은 스크립트와 글자를 맞춘다.
- 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다. 20,000자는 권장이고 파일 크기를 막는 테스트를 두지 않는다.

**테스트**

- 테스트 앞에서 `docs/testing.md`, 플러그인 파일 앞에서 `docs/plugin-authoring.md` 를 읽는다. 지우는 단언은 까닭과 함께 `docs/removed-tests.md` 끝에 적는다. 계획에 없는 단언을 지우거나 약하게 해야 하면 멈추고 묻는다.
- 고친 파일을 덮는 것만, 한 번에 하나씩, `PYTHONDONTWRITEBYTECODE=1` 을 붙여 돌린다. 고장 심기는 레포 밖 사본에서 한다.
- 새 셸 파일은 실행 비트(100755)로 커밋한다. 새 셸 테스트는 임시 폴더를 만든 뒤 `cd` 하고 `pwd -P` 로 받은 경로를 쓴다. `TMPDIR` 이 `/` 로 끝나거나 링크를 지나도 통과해야 한다.
- 셸을 스크립트로 옮기는 과제(2–6)는 저마다 **앞 실행의 파일이 남은 경우 · 지우지 못한 경우 · 폴더를 읽지 못한 경우**를 테스트에 넣고, 새 스크립트마다 **레포의 하위 폴더에서 부른 케이스**를 하나 둔다(루트의 세션 폴더를 쓰고 하위 폴더에 아무것도 만들지 않는다). root 로 돌면 권한 케이스는 건너뛴다고 낸다.
- `shared/tests/test_plugin_root_no_cwd_fallback.sh` 의 `N_GUARD_FENCE_MIN`(지금 150, 실제도 150)은 펜스를 없앤 커밋마다 새 실제 수로 내리고, 줄어든 수가 없앤 펜스 수와 같은지 커밋 메시지에 적는다. 같은 파일의 「축 2 대상 reference 펜스」 하한(지금 40)도 같은 규칙이고, 펜스가 늘면 올린다(사용자 2026-12-28).
- 전체 스위트는 리더의 머지 전 대조 몫이다. 꼭 돌려야 하면 이 꼴로만 돌리고, 하위 agent 에게 보내는 글에도 이 줄과 실제 잠금 경로를 싣는다: `python3 "$SD"/scripts/suite_lock.py run --lock <보낸 글의 스위트 잠금 경로> --owner <이름> --wait <초> -- bash -c 'bash tools/suite/run-all.sh'`

**하위 agent.** 띄울 때마다 `python3 "$SD"/scripts/model_tier.py tier <top|strong|standard|light> --leader claude-opus-5-6` 의 값을 Agent 의 `model` · `effort` 에 싣는다. superpowers 의 cheapest · fast · cheap model 은 표준(standard), standard · mid-tier 는 센(strong), most capable 은 최상(top)이고, 한 칸 위는 표준 → 센 → 최상이다. 못 읽으면 두 칸을 빼고 사유 줄을 보인다. 등급을 옮겼을 때만 앞 등급 · 고른 등급 · 이유를 한 줄 알린다. 가벼운 등급은 사람이 명시한 일에만, 더 높은 모델은 사용자가 말했을 때만 쓴다. 모듈이 낸 리더 모델 알림 줄은 보인다.

**금지.** 공유 임시 폴더 glob 삭제 · git stash · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기 · `pkill`. 커밋은 pathspec 으로 한다. 임시 파일은 보낸 글의 `TMPDIR` 에 둔다.

**커밋.** 한국어 Conventional Commits, 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄. 셸 옮기기(과제 2–6) · 글 줄이기(8) · 나누기(9)를 섞지 않는다. 커밋마다 가리킴과 테스트를 함께 고쳐 중간 커밋도 끊기지 않게 한다. `plugin.json` 의 판은 고치지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.

## Review Focus

1. 모델이 판정 표준 입력에서 자리 이름을 빠뜨리거나, 한 자리에 두 줄을 넣거나, 같은 자리를 두 번 적은 것 — 다른 자리의 값으로 읽지 않고 판정 줄 없이 멈춰야 한다(과제 2).
2. 앞 실행의 `verdict.out` 이 남았는데 이번 판정을 그 파일에 쓰지 못한 것 — 앞 판정 줄을 이번 판정처럼 보이지 않아야 한다(과제 2).
3. codex 복사본이 아직 쓰이는 때의 멈춤 정리 — 이 세션의 기준선 · HEAD 트리만 지우고 codex 복사본과 이름 앞 8자가 다른 세션의 트리는 두어야 한다(과제 3).
4. 고칠 목록이나 codex 기록에 `$(…)` · 백틱 · 역슬래시 · `## 판정` 같은 줄이 든 것 — 실행되지 않고 글자 그대로 `result.md` 에 남아야 한다(과제 4).
5. 레포의 하위 폴더에서 시작한 실행 — 새 스크립트가 모두 작업 트리 루트의 세션 폴더를 써야 한다(과제 2–6).

## 파일과 과제의 차례

| 새 파일 | 하는 일 |
|---|---|
| `scripts/run_verdict.sh` | 결과 줄을 받아 판정을 만든다(세 갈래) |
| `scripts/run_cleanup.sh` | 메모 · 실행 임시 폴더 · 임시 작업 트리를 지운다 |
| `scripts/run_start.sh` | 준비: 앞 실행 정리, 리뷰 트리, 실행 임시 폴더 |
| `scripts/run_record.sh` | `result.md` 에 결과를 적는다 |
| `scripts/run_publish.sh` | 게시하고 `## 게시` 절을 쓴다 |
| `scripts/reviewer_models.sh` | 리뷰어 모델 알림 줄을 낸다 |
| `scripts/review_slots.sh` | 리뷰어와 재비판자의 칸 사본을 만든다 |
| `scripts/differential_axis.sh` | 차등 테스트의 HEAD 트리 · 후보 · 짝짓기 |
| `단계/scope.md` · `reviewers.md` · `judgment.md` · `finish.md` | 설계 1 의 표 |
| `tests/test_run_cleanup.sh` · `tests/test_quality_pipeline_parts.sh` | 정리 스크립트 · 되붙이기와 본문 앞부분 |

| 과제 | 앞에 있어야 하는 것 |
|---|---|
| 1 다시 확인과 기준 | — |
| 2 판정 · 3 정리와 준비 · 4 기록과 게시 · 5 리뷰어와 재비판 · 6 차등 테스트 | 1. 모두 `SKILL` 이나 같은 테스트를 고치므로 차례대로 하나씩 한다 |
| 7 게시 전 압축 알림 | 4 |
| 8 줄이기와 어긋난 규칙 | 2–6 |
| 9 되붙이기와 나누기 | 8 |
| 10 글과 없음 확인의 대조 | 9 |
| 11 실제 압축 · 부름 · 설치본 | 10 |
| 12 기록과 마지막 전체 리뷰 | 11 |

---

### Task 1: 가벼운 다시 확인과 기준 잡기 (AC1)

**Files:** 레포에서 고치는 것 없음.

**Interfaces:**
- Produces: `<보고>/base-tree/`(고치기 전 레포 전체 사본), `<보고>/sizes.md`(크기), `<보고>/covering-tests.md`(이 skill 의 글이나 펜스를 읽는 테스트).

- [ ] **Step 1:** 작업 폴더가 깨끗한지 보고 `git fetch origin` 한다. `git log --oneline 6bddec8e7..origin/main -- plugins/quality-gates shared/tests tools/compaction-check` 에 줄이 있으면 `origin/main` 을 합친다. 로드맵들의 경로 예약과 열린 PR 이 고치는 파일도 다시 본다. 계획을 쓸 때 겹친 것은 #592(quality-gates 테스트 여럿 · `docs/testing.md` · `CHANGELOG.md`)와 #584(`CHANGELOG.md`)다. #592 의 머지는 기다리지 않는다(사용자 2026-12-28).
- [ ] **Step 2:** 아래가 그대로인지 본다. 뜻이 다르면 **멈추고 보고한다.**

  | 설계 | 지금 그래야 하는 것 |
  |---|---|
  | 시작 조건 | `SKILL` 115,199자 · `단계/differential-test.md` 20,388자 · `단계/state-file-format.md` 8,119자 · `references/e2e.md` 6,996자 · `references/codex-review.md` 4,729자. `SKILL` 은 20,000자 안에 들지 않았으므로 나눈다 |
  | 2 | 판정 펜스 셋이 빈 범위 줄을 현재 커밋으로 대신한다. 실행 임시 폴더를 지우는 줄이 세 펜스(P2 · RV 만들기 · 끝)에 똑같이 있다 |
  | 2 | 차등 메모는 실행 임시 폴더 안에 만들어진다(D0). `own-paths` 는 `qg-base-*` · `qg-head-*` 와 함께 `qg-codex-*` 도 낸다 |
  | 3 | 여덟 곳 가운데 1 · 3 · 4 · 6 · 8 은 main 에서 설계가 정한 쪽으로 이미 고쳐졌고 2 · 5 · 7 이 남았다 |
  | 9 | `publish-at.txt` 는 게시 펜스의 `put_section` 만 쓰고 네 길(범위 모드 · 게시 안 함 · 건너뜀 · 실패)이 모두 그것을 지난다. P2 가 지운다. 훅은 `## 판정` 이 있으면 qg 를 알리지 않는다 |

- [ ] **Step 3:** `git archive HEAD | tar -x -C <보고>/base-tree` 로 기준을 뜬다. `SKILL` 과 참고 파일마다 글자 수를 `sizes.md` 에 적는다.
- [ ] **Step 4:** `covering-tests.md` 를 도출한다: `git grep -lE 'quality-pipeline/(SKILL|references)|references/(e2e|codex-review)\.md|reconstruct_skill_md|skill_fence|verdict_fence' -- plugins shared/tests` 와 `plugins/*/skills` · `scripts` 를 훑는 `shared/tests` 의 테스트. 줄마다 「펜스를 돌림 · 있음을 봄 · 없음을 봄 · 순서나 개수를 봄」 을 적는다. 뒤 과제는 이 표로 닿는 테스트를 고른다.

---

### Task 2: 판정을 스크립트로 (AC4 · AC5 · AC20)

**Files:**
- Create: `scripts/run_verdict.sh`
- Modify: `SKILL` 의 `## Final verdict`(판정 펜스 셋과 자리 표), Preflight 의 범위 결과 줄 설명 · `tests/lib/verdict_fence.py`
- Test: `tests/test_verdict_no_reread.sh` · `tests/test_range_wiring.sh` · `tests/test_review_scope_composition.sh` · `tests/test_differential_procedure.sh` · `tests/test_e2e_docs.sh` · `tests/test_skill_run_contract.sh`

**Interfaces:**
- Produces: `run_verdict.sh <final|trivia|scope-empty> --session <id>`. 표준 입력은 자리마다 한 줄이고 `<자리 이름> <값>` 꼴이다. 자리 이름은 지금 표의 것 그대로다: `QG_ARGS_R` · `QG_ARGS_RR` · `QG_ARGS_D` · `QG_ARGS_S` · `QG_ARGS_E`. `trivia` 와 `scope-empty` 는 `QG_ARGS_S` 만 받는다.
- 범위 자리의 값은 범위 결과 줄이거나 글자 `범위 아님` 이다.
- 종료 코드와 출력은 옛 펜스와 같다: 줄이 틀리면 4 와 있던 오류 줄, 판정을 만들었으면 `verdict rc=<n>` 과 판정 글, `<세션 폴더>/verdict.out` 에 같은 글. 사용법 오류는 2.

- [ ] **Step 1: 실패하는 테스트.** `test_verdict_no_reread.sh` 의 지금 케이스는 줄이지 않고 새 부름으로 옮긴다. `verdict_fence.py` 는 채울 값의 이름을 그대로 두고 한 heredoc 안의 자리 줄을 채우게 고친다. 새 케이스:

  ```bash
  # scope_line_lost — 체크아웃한 커밋과 범위의 끝이 다른 레포, 세 갈래 모두
  assert_eq "$rc_final $rc_trivia $rc_empty" "4 4 4" "범위 줄이 비면 셋 다 멈춘다"
  assert_not_grep "$out_final$out_trivia$out_empty" '^(verdict: |qg: )' "판정 줄이 없다"
  # not_a_range — 「범위 아님」 은 기준 사본의 빈 줄과 같은 글을 낸다
  assert_eq "$new_final|$new_trivia|$new_empty" "$old_final|$old_trivia|$old_empty" "판정이 전과 같다"
  # planted_folder — verdict.out · differential.yaml · range-scope.txt · result.md 에 다른 결과를 심는다
  assert_eq "$planted" "$clean" "세션 폴더의 글이 판정을 바꾸지 않는다"
  # stale_verdict_out — verdict.out 이 읽기 전용이고 앞 판정이 들어 있다
  assert_grep "$out" '^verdict rc=[1-9]' "쓰지 못하면 0 이 아니다"
  assert_not_contains "$out" "$OLD_LINE" "앞 판정 줄을 내지 않는다"
  # slots — 자리 이름 없음 · 같은 자리 두 번 · RR 에 두 줄
  assert_eq "$rc_noname $rc_twice $rc_rr2" "4 4 4" "자리가 맞지 않으면 멈춘다"
  ```

- [ ] **Step 2:** `bash plugins/quality-gates/tests/test_verdict_no_reread.sh` 가 새 부름이 없어 실패하는 것을 본다.
- [ ] **Step 3: 스크립트를 쓴다.** 옛 펜스의 검사와 오류 줄을 옮긴다. 정할 것은 다섯이다.
  - 자리 이름이 없는 줄은 앞 자리의 이어진 줄이다. 어느 자리든 이어진 줄이 있으면 되올린 자리처럼 「줄이 둘 이상이다」 로 멈춘다(4). 설계 2 의 여섯째 예외다(B15). 맨 앞의 이름 없는 줄, 모르는 이름, 같은 이름 두 번은 4 와 새 오류 줄이다.
  - 화면에 내는 판정 글은 `verdict.py` 에서 방금 받은 값에서 낸다. `verdict.out` 을 다시 읽지 않는다. 쓰지 못한 때 앞 판정이 함께 나오던 것이 사라진다. 설계 2 의 다섯째 예외다(AC5). `<보고>/changed.md` 에 적는다.
  - 범위 줄이 비면 세 갈래 모두 4 다. 오류 줄은 범위 리뷰면 준비 단계의 리뷰 트리 펜스가 낸 줄을, 아니면 `범위 아님` 을 넣으라고 말한다. 「현재 커밋」 은 `범위 아님` 일 때만 쓴다.
  - 스크립트가 여는 세션 폴더의 파일은 쓰는 `verdict.out` 하나다.
  - 시작할 때 앞의 `verdict.out` 을 지운다. 지우지 못하면 알리고 멈춘다. 갈래 이름 같은 인자가 틀려 2 로 끝날 때도 세션 번호가 맞으면 지운다. 설계 2 의 아홉째 예외다(B18). 과제 4 의 옮기기 뒤에 따로 커밋한다. 게시 스크립트가 `result.md` 의 판정 줄을 `verdict.out` 의 마지막 줄과 견주는 것도 같은 예외다.
- [ ] **Step 4: 본문.** 판정 펜스 셋을 부름으로 바꾼다. 표지(`<!-- final-verdict:begin -->` 등)와 값 받기 줄(`qg_nonce.py" hex`), 줄을 글자 그대로 옮기라는 글은 남긴다. 자리 표의 「없으면」 칸에서 범위 줄을 「판정 없이 멈춘다. 범위 리뷰가 아니면 `범위 아님`」 으로 고친다.
- [ ] **Step 5: 옛 펜스와 견준다.** 레포에 넣지 않는 `<보고>/fence_compare.py` 를 만든다. 기준 사본의 펜스와 새 본문의 펜스를 같은 상태의 임시 레포 둘에서 `/bin/bash` 로 돌려 표준 출력 · 종료 코드 · 남은 파일의 이름과 내용을 견준다. 임시 경로와 끝 값은 같은 글자로 바꾼 뒤 견준다. 표준 오류는 새 줄 · 고친 줄 목록을 뺀 나머지가 같아야 한다. 입력: 정상 · 결과 줄 빠짐(자리마다) · 깨진 줄 · 되올림 · 되올렸는데 느슨해진 줄 · 세션 폴더 없음 · 하위 폴더에서 부름. 뒤 과제가 펜스와 입력을 더해 쓴다. 기대: 다른 것 0(범위 빈 줄은 예외로 따로 센다).
- [ ] **Step 6:** Files 의 테스트와 `test_heredoc_nonce.sh` · `shared/tests/test_plugin_root_no_cwd_fallback.sh` 가 통과하면 커밋한다: `refactor(quality-gates): 판정 펜스 셋을 스크립트로 옮기고 범위 줄이 비면 멈춘다`

---

### Task 3: 정리와 준비를 스크립트로 (AC3 · AC4)

**Files:**
- Create: `scripts/run_cleanup.sh` · `scripts/run_start.sh` · `tests/test_run_cleanup.sh`
- Modify: `SKILL` 의 P2 · P2b 의 리뷰 트리 펜스 · Step 3 의 RV 펜스 · 「실행 임시 폴더 지우기」 · 「리뷰 트리 지우기」, `단계/differential-test.md` 의 D8
- Test: `tests/test_run_tmp_cleanup.sh` · `tests/test_skill_run_contract.sh` · `tests/test_reclaim_at_setup.sh` · `tests/test_range_wiring.sh` · `tests/test_slot_files.sh` · `tests/test_differential_procedure.sh` · `tests/test_e2e_docs.sh` · `tests/test_qg_worktree_helper.sh` · `tests/test_qg_gc.py`

**Interfaces:**
- Produces:

  | 부름 | 하는 일 |
  |---|---|
  | `run_cleanup.sh run-tmp --session <id>` | 지금 세 펜스에 똑같이 있는 한 줄 |
  | `run_cleanup.sh finish --session <id> --memo <경로\|없음\|모름>` | 끝까지 간 실행: 메모(D8) → 실행 임시 폴더 → 리뷰 트리. 지금 순서 그대로 |
  | `run_cleanup.sh stop --session <id> --memo <경로\|없음\|모름>` | 도중에 멈춘 실행: `finish` 의 일에 더해 `own-paths` 로 이 세션의 기준선 · HEAD 트리를 찾아 지운다 |
  | `run_start.sh open --session <id> -- <호출 인자>` | P2 펜스 |
  | `run_start.sh review-tree --session <id>` | 리뷰 트리 펜스 |
  | `run_start.sh tmp --session <id>` | RV 펜스. 표준 입력은 `intent:` 한 줄 |

- 종료 코드와 출력은 옛 펜스와 같다. `finish` · `stop` 은 하나가 실패해도 나머지를 마저 하고, 지우지 못한 것이 있으면 2 로 끝난다. 그 값은 판정을 바꾸지 않고 실행은 이어 간다.

- [ ] **Step 1: 실패하는 테스트.** `test_run_cleanup.sh`:

  | 케이스 | 기대 |
  |---|---|
  | `finish_with_paths` | 메모 · 실행 임시 폴더 · 리뷰 트리가 없어지고, 출력이 옛 펜스 셋을 차례로 돌린 것과 같다 |
  | `stop_lost_trees` | `create-baseline` 과 `create-head` 로 트리 둘을 만들고 경로를 주지 않는다. 둘 다 `git worktree list` 에서 사라진다 |
  | `stop_review_tree_same_place` | 리뷰 트리와 HEAD 트리가 같은 자리여도 오류 없이 한 번 지우고 `review-tree.txt` 도 지운다 |
  | `stop_leaves_others` | 앞 8자가 다른 세션의 트리, 이 세션의 `qg-codex-*`, 브랜치를 쥔 같은 이름의 worktree 는 남는다 |
  | `memo_unknown_with_tmp` | `--memo 모름` 이고 실행 임시 폴더를 지웠으면 메모도 함께 지워졌으므로 메모 알림이 없다 |
  | `memo_unknown_without_tmp` | `--memo 모름` 이고 `run-tmp.txt` 가 없거나 그 폴더를 지우지 못했으면, 메모가 남았을 수 있고 자리를 모른다는 줄이 표준 오류에 하나 있다 |
  | `nothing_made` | 세션 폴더가 비었거나 없고 `--memo 없음` 이면 출력 없이 0 이다 |
  | `cannot_remove` · `cannot_read` | 트리나 폴더의 부모 권한을 막으면 2, 남은 경로와 까닭이 있고 나머지는 지워진다 |
  | `unmeasured_trees` | `own-paths` 가 실패하면 트리를 확인하지 못했다고 알리고 2 다 |

  `test_run_tmp_cleanup.sh` 의 링크 · 남의 폴더 · 지우기 실패 케이스는 스크립트로 겨냥만 옮긴다. `same_line_in_three_fences` 는 「세 부름이 모두 `run_cleanup.sh` 의 한 함수를 지난다」 로 바꾼다. `test_skill_run_contract.sh` 의 「`SKILL` 이 쓰는 `$RD/…` 를 P2 가 지운다」 는 이름을 본문 · 참고 파일 · 새 스크립트에서 모두 뽑고, 뽑힌 이름 수가 옮기기 전보다 줄지 않았는지 본다. 준비 쪽에는 `open_leftover_stays`(앞 실행의 `publish-at.txt` 를 지우지 못함 → 이름을 댄 표준 오류 한 줄, 종료 코드는 전과 같음)를 더한다.
- [ ] **Step 2:** `bash plugins/quality-gates/tests/test_run_cleanup.sh` 가 스크립트가 없어 실패하는 것을 본다.
- [ ] **Step 3: 두 스크립트를 쓴다.** 메모는 지금 D8 의 규칙(기록의 실행 임시 폴더를 `TMPDIR` 로 준다)을 쓴다. `stop` 은 `own-paths` 의 줄 가운데 `qg-base-*` · `qg-head-*` 만 `qg-worktree.sh remove` 로 지운다. codex 복사본은 `codex_review.py close` 의 몫이다. `open` 은 `--` 뒤를 그대로 `setup-qg.sh` 에 넘기고, 옛 펜스의 줄 순서를 지킨다.
- [ ] **Step 4: 본문.** `$ARGUMENTS` 가 든 펜스 둘(P2 · P2b)은 본문에 남고 P2 는 `… open --session "<session-id>" -- $ARGUMENTS` 가 된다. 제한 시간 600초와 「`preflight-stop rc=` 가 찍힌 뒤 잘리면 이어 간다」 는 글은 남긴다. D8 은 부름을 버리고 마무리의 `finish` 가 지운다는 한 문장이 된다.
- [ ] **Step 5:** `fence_compare.py` 에 이 펜스들을 더한다. 입력: 첫 실행 · 앞 실행의 파일이 모두 남음 · 링크인 기록 · 지울 수 없는 폴더 · 거절되는 인자 · 다른 세션 번호 · 범위 모드. 기대: 다른 것 0.
- [ ] **Step 6:** Files 의 테스트가 통과하면 커밋한다: `refactor(quality-gates): 준비와 정리 셸을 스크립트로 옮긴다`

---

### Task 4: 기록과 게시를 스크립트로 (AC4)

**Files:**
- Create: `scripts/run_record.sh` · `scripts/run_publish.sh`
- Modify: `SKILL` 의 기록 펜스와 `## Publish` 의 게시 펜스
- Test: `tests/test_skill_run_contract.sh` · `tests/test_publish_pipeline_wiring.sh` · `tests/test_differential_procedure.sh` · `tests/test_review_scope_composition.sh` · `tests/test_plain_synth_output.sh` · `tests/test_lowered_gate_wiring.sh` · `tests/test_v_requirements.sh` · `tests/test_range_wiring.sh`

**Interfaces:**
- Produces:
  - `run_record.sh --session <id> --synth <synth.out 경로 또는 빈 값>` — 표준 입력은 고칠 목록, 파일 서술자 3 은 codex 기록. 본문의 펜스는 한 명령에 heredoc 둘(`3<<'QG_CODEX_RECORD_<8 hex>' <<'QG_FIX_LIST_<8 hex>'`)을 준다. 3 이 닫혀 있으면 아무것도 쓰기 전에 2 로 끝난다.
  - `run_publish.sh --session <id>` — 옛 게시 펜스와 같은 출력 · 종료 코드 · `## 게시` 절 · `publish-at.txt`. `publish-comment.sh` 는 이 스크립트가 부른다.

- [ ] **Step 1: 테스트의 겨냥을 옮긴다.** 게시 펜스를 bash 와 zsh 둘로 돌리던 케이스는 본문의 새 부름을 그대로 둘로 돌린다. 새 케이스:

  ```bash
  # record_is_literal — 고칠 목록과 codex 기록에 '$(touch pwned)' · 백틱 · '\n' · '## 판정' 줄
  assert_contains "$(cat "$RD/result.md")" "$TRICKY" "글자 그대로 남는다"
  [ ! -e "$R/pwned" ]; assert_eq "$?" 0 "안의 명령이 돌지 않는다"
  assert_eq "$rc_no_fd3 $(cksum < "$RD/result.md")" "2 $before" "codex 자리가 없으면 쓰지 않는다"
  # publish_stale_at — 앞 실행의 publish-at.txt 가 남아 있고 자리가 맞지 않는다
  assert_eq "$(cksum < "$RD/result.md")" "$before" "남의 자리에 바꿔 쓰지 않는다"
  assert_contains "$out" "게시 절 자리 기록이 결과 파일과 맞지 않는다" "있던 알림이 그대로 난다"
  # result_unwritable — result.md 를 쓸 수 없다
  assert_eq "$([ -e "$RD/publish-at.txt" ] && echo 있음 || echo 없음)" "없음" "쓰지 못한 게시를 끝난 것으로 적지 않는다"
  ```

- [ ] **Step 2:** 새 케이스가 부름이 없어 실패하는 것을 본다.
- [ ] **Step 3:** 두 스크립트를 쓴다. `put_section` 과 게시하지 않는 까닭의 순서(범위 모드 → 판정이 여러 번 → 작업 트리 → 판정 줄 · 이해글 → 판정 줄 모양)는 그대로 옮긴다. 옮긴 뒤 따로 커밋해, 게시할 글이나 게시 결과를 새로 쓰지 못하면 게시 명령을 부르지 않고 「게시 안 함 — <까닭>」 으로 끝나게 고친다(설계 2 의 열째 예외, B19).
- [ ] **Step 4:** 본문의 펜스를 부름으로 바꾸고 `fence_compare.py` 에 더한다. 입력: 정상 · trivia(`--synth ""`) · codex 없음 · 겹침 기록 네 꼴 · e2e 기록 있음 · 게시 네 길 · 게시 두 번. 기대: 다른 것 0.
- [ ] **Step 5:** Files 의 테스트와 `test_heredoc_nonce.sh` · `test_publish_comment_sink.sh` · `test_publish_gh_two_files.sh` 가 통과하면 커밋한다: `refactor(quality-gates): 결과 기록과 게시 셸을 스크립트로 옮긴다`

---

### Task 5: 리뷰어 단계와 재비판 준비를 스크립트로 (AC4 · AC12)

**Files:**
- Create: `scripts/reviewer_models.sh` · `scripts/review_slots.sh`
- Modify: `SKILL` 의 Step 3 첫 펜스 · 칸 사본 펜스 셋 · Step 3.5 의 준비 펜스
- Test: `tests/test_slot_files.sh` · `tests/test_detector_failure_e2e.sh` · `tests/test_review_batches.py` · `tests/test_synthesize_recritic_slots.py` · `tests/test_skill_run_contract.sh` · `shared/tests/test_model_tier_sites.sh`

**Interfaces:**
- Produces:
  - `reviewer_models.sh --leader <모델> [--named <모델> [--for <리뷰어 이름들>]]` — 지금 첫 펜스가 내는 알림 줄 한둘. 의도와 기준 파일을 내는 `cat` 둘은 펜스에 남는다.
  - `review_slots.sh reviewer --session <id> --rv <RV> --name <리뷰어> --batch <B> --try <T> [--split [--plan-batch <P> --lines <시작>,<끝>]]` — 칸 사본 두 줄. `--split` 이 없으면 전체 diff 다.
  - `review_slots.sh recritic --session <id> --rv <RV>` — 재비판 준비와 칸 넷. 앞 응답을 먼저 지운다. 기준 글을 내는 `cat` 은 펜스에 남는다.
- 종료 코드는 옛 펜스와 같다(칸 사본: 0 · 1 부르지 않음 · 2 빈 사본도 못 씀. 재비판: 0 · 1).

- [ ] **Step 1: 겨냥을 옮기고 새 케이스를 더한다.** `stale_recritic`(앞 응답을 지우지 못함 → 1, 익명 목록을 새로 만들지 않음), `stale_slot`(같은 묶음 · 시도의 앞 칸 사본이 남아 있는데 새로 쓰지 못함 → 의도 칸이 비고 1), `slot_folder_unreadable`(→ 2)을 본다. 지금 있는 케이스면 겨냥만 옮긴다.
- [ ] **Step 2:** 테스트가 실패하는 것을 본다.
- [ ] **Step 3:** 두 스크립트를 쓴다. 등급은 지금처럼 `model_tier.py tier strong --leader` 로 묻는다. `test_model_tier_sites.sh` 가 첫 펜스에서 찾던 그 호출은 스크립트에서 찾게 하고, 첫 펜스를 실제로 돌리는 확인은 그대로 둔다.
- [ ] **Step 4: 그대로 두는 펜스를 적는다.** 응답 사본 · codex 띄우기 · 되올릴 번호 맞추기 · 합성 둘 · D0 · D6 · e2e 의 펜스는 스크립트 하나를 부르거나 옮겨도 글이 거의 줄지 않아 남긴다. `<보고>/fences-kept.md` 에 이름과 까닭을 적는다.
- [ ] **Step 5:** `fence_compare.py` 에 더해 다른 것 0 을 본다. 외부 리뷰어 프롬프트 펜스(`text`)와 `subagent_type` 줄이 기준 사본과 글자까지 같은지 `diff` 로 본다(AC12).
- [ ] **Step 6:** 테스트가 통과하면 커밋한다: `refactor(quality-gates): 리뷰어 모델 알림과 칸 사본 셸을 스크립트로 옮긴다`

---

### Task 6: 차등 테스트의 셸을 스크립트로 (AC4 · AC6)

**Files:**
- Create: `scripts/differential_axis.sh`
- Modify: `단계/differential-test.md` 의 D1 · D2 · D5
- Test: `tests/test_differential_procedure.sh` · `tests/test_verdict_no_reread.sh` · `tests/test_run_tmp_cleanup.sh` · `tests/test_detector_failure_e2e.sh`

**Interfaces:**
- Produces:
  - `differential_axis.sh head-tree --session <id> --scope <topic|session|range> --base <기준선 커밋>` — D1 의 `axis=` … `head_tree=` 줄
  - `differential_axis.sh candidates --session <id>` — D2 의 후보와 두 rc 줄
  - `differential_axis.sh pair --session <id> --memo <메모> --baseline <커밋> --head <커밋|->` — D5 의 `diff_rc=` 와 차등 결과 줄

- [ ] **Step 1: 겨냥을 옮기고 새 케이스를 더한다:** `pair_stale_copy`(앞 `differential.yaml` 이 남아 있고 이번 짝짓기가 실패 → 사본이 없고 결과 줄은 `--reason error-axis`), `pair_cannot_drop`(그 사본을 지우지 못함 → 앞 사본으로 만든 결과 줄을 내지 않음), `memo_unreadable`(→ `error-axis`).
- [ ] **Step 2:** 테스트가 실패하는 것을 본다.
- [ ] **Step 3:** 스크립트를 쓰고 세 펜스를 부름으로 바꾼다. 결과 줄은 지금처럼 `verdict.py --emit-args` 가 낸다. 펜스 앞의 플러그인 루트 가드는 남긴다(참고 파일에는 경로가 채워지지 않는다).
- [ ] **Step 4:** `fence_compare.py` 에 더한다. 입력: 세 스코프 · 스코프가 달라짐 · 봉인 실패 · 짝짓기 실패 · 양쪽 빨강. 기대: 다른 것 0.
- [ ] **Step 5:** 테스트가 통과하면 커밋한다: `refactor(quality-gates): 차등 테스트의 트리 · 후보 · 짝짓기 셸을 스크립트로 옮긴다`

---

### Task 7: 판정을 적은 뒤 게시하기 전에도 알린다 (AC22)

**Files:**
- Modify: `scripts/session_progress.py`(`find_unfinished`) · `hooks/session-progress-notice.py`(docstring) · `docs/plugin-authoring.md`(「진행 파일의 조건」 표의 qg 줄) · `단계/state-file-format.md`(`publish-at.txt` 의 뜻)
- Test: `tests/test_session_progress.py` · `tests/test_session_progress_hook.py`

**Interfaces:**
- Produces: `find_unfinished(cwd, session)` 의 꼴은 그대로다. `result.md` 에 `## 판정` 줄이 있고 세션 폴더에 일반 파일 `publish-at.txt` 가 없으면 `(QG, <result.md 경로>, <게시 기록이 없다는 글>)` 을 낸다. 판정이 없는 경우와 문서 비평의 규칙(E2)은 그대로다.

- [ ] **Step 1: 실패하는 테스트.** `put_verdict()` 가 `publish-at.txt` 도 쓰게 하고, 게시 기록이 없는 준비물을 따로 둔다. 지금 단언은 약하게 하지 않는다.

  | 테스트 | 세션 폴더 | 기대 |
  |---|---|---|
  | `test_verdict_without_publish_record` | 판정만 | `["qg"]`, `result.md` 의 절대경로와 게시 기록이 없다는 글 |
  | `test_verdict_and_publish_record` | 판정 + `publish-at.txt` | `None` |
  | `test_publish_heading_is_not_a_record` | 판정 + `result.md` 안의 `## 게시` 줄 | `["qg"]` |
  | `test_publish_record_is_a_link` | 판정 + 링크인 `publish-at.txt` | `["qg"]` |
  | `test_unpublished_qg_and_critique` | 판정 + 끝 표시 없는 비평 | `["qg", "문서 비평"]` |
  | `test_unpublished_in_subagent` | 판정만, 하위 agent 입력 | `None` |

- [ ] **Step 2:** `python3 -m unittest plugins/quality-gates/tests/test_session_progress.py` 가 새 케이스에서 실패하는 것을 본다.
- [ ] **Step 3:** 구현한다. 있는지는 `_is_there(…, stat.S_ISREG)` 로 보고, 확인하지 못한 경우는 지금의 이유 줄을 따른다. 무엇을 이을지는 적지 않는다.
- [ ] **Step 4:** 게시의 네 길(범위 모드 · 게시 안 함 · `skipped:` · `failed:`)을 `run_publish.sh` 로 돌린 폴더가 `None` 인지 한 케이스로 본다.
- [ ] **Step 5:** 두 테스트가 통과하면 커밋한다: `feat(quality-gates): 판정을 적고 게시하기 전에 압축돼도 알린다`

---

### Task 8: 글을 줄이고 어긋난 규칙을 바로잡는다 (AC7 · AC8)

**Files:**
- Modify: `SKILL` · `단계/differential-test.md` · `references/e2e.md` · `docs/removed-tests.md`
- Test: `tests/test_v_requirements.sh` · `tests/test_e2e_docs.sh` · `tests/test_review_scope_composition.sh` · `tests/test_skill_run_contract.sh`

**Interfaces:**
- Produces: `<보고>/lines.tsv` — 기준 줄마다 `파일 · 줄 번호 · 스크립트로|뺌|바로잡음 · 까닭 · 대신하는 자리`.

- [ ] **Step 1: 바로잡는다.** 이미 고쳐진 다섯(1 · 3 · 4 · 6 · 8)은 설계의 뜻과 같은지 읽고 `<보고>/fixed-rules.md` 에 자리를 적는다. 남은 셋을 고친다: 2 는 P2 의 글을 코드의 `review-i*` 에 맞춘다. 5 는 「안 한다」 와 「걸을 것 없음」 을 함께 고르면 「안 한다」 로 닫는다고 한 벌만 남긴다. 7 은 `references/e2e.md` 로만 부른다.
- [ ] **Step 2: 넷째를 테스트로 지킨다.** `test_review_scope_composition.sh` 가 알림 조건에 `files: -` 를 담는지 보고, 없으면 더한다. 그 실행의 판정 입력이 기준과 같은지도 본다. 이미 있으면 케이스 이름만 `fixed-rules.md` 에 적는다.
- [ ] **Step 3: 뺀다.** `## Requirement index`, 실행에 쓰이지 않는 까닭과 지난 결함 이야기, 옮긴 셸을 풀어 쓴 글, 되풀이한 규칙(쓰는 단계에 한 벌). 받는 사람이 다른 글과 외부 리뷰어 프롬프트는 합치지 않는다. 줄마다 `lines.tsv` 에 적는다. 색인의 행을 보던 `test_v_requirements.sh` 의 단언 하나를 지우고 `docs/removed-tests.md` 에 적는다.
- [ ] **Step 4:** `covering-tests.md` 에서 고친 절을 보는 테스트를 돌려 통과하면 커밋한다: `refactor(quality-gates): quality-pipeline 의 쓰이지 않는 글을 빼고 어긋난 규칙을 바로잡는다`

---

### Task 9: 되붙이기를 넓히고 단계 파일로 나눈다 (AC1 · AC2 · AC3 · AC6 · AC9 · AC21)

**Files:**
- Create: `단계/{scope,reviewers,judgment,finish}.md` · `tests/test_quality_pipeline_parts.sh`
- Modify: `SKILL` · `단계/differential-test.md` · `references/e2e.md` · `references/codex-review.md`(가리킴만) · `tests/lib/reconstruct-skill.sh` · `covering-tests.md` 의 테스트 · `shared/tests/model-tier-sites.tsv`(qg 세 행) · `shared/tests/test_model_tier_sites.sh` · `shared/tests/test_plugin_root_no_cwd_fallback.sh` · `shared/tests/test_codex_rounds.py` · `plugins/spec-distill/tests/test_stage_words.sh`(게시 문장의 자리) · `plugins/spec-distill/tests/test_qg_review_reference.sh`(라벨을 읽는 자리) · `README.md` · `scripts/check-review-scope.sh` 등 옮긴 절을 이름으로 가리키는 주석과 출력

**Interfaces:**
- Produces: `reconstruct_skill_md <SKILL.md>` 가 본문의 `Read` 줄 자리에 파일을 끼워 한 글로 낸다. 목록은 이 헬퍼의 배열 하나다: `scope` · `reviewers` · `codex-review` · `judgment` · `differential-test` · `e2e` · `finish`(흐름 표에 처음 나오는 차례). 넣지 않는 것은 `state-file-format`(실행 절차가 없는 자료 설명)이다.
- 단계 파일은 지금 절 제목의 글자와 깊이(`### Step 3 — reviewers`, `## Final verdict` 등)를 그대로 쓴다. 테스트의 절 창이 되붙인 글에서 그대로 듣는다.

- [ ] **Step 1: 실패하는 테스트**(`test_quality_pipeline_parts.sh`). 본문과 단계 파일이 든 사본에서 본다.

  | 케이스 | 기대 |
  |---|---|
  | `all_parts_in` | 되붙인 글에 일곱 파일의 첫 절 제목이 저마다 한 번, 목록의 차례대로 있다 |
  | `part_added` · `part_removed` · `read_line_removed` · `read_line_added` | 단계 파일을 하나 더하거나 지우거나 본문의 `Read` 줄을 지우거나 더하면 헬퍼가 0 이 아니고 그 이름을 댄다 |
  | `front_part` | frontmatter 를 빼고 플러그인 경로를 100자로, 사전 검사 줄과 `$ARGUMENTS` 를 실제 길이의 값으로 채운 본문에서 「압축된 뒤에 할 일」 · 안전 규칙 · 끄기 변수 · 흐름의 마지막 `Read` 줄 · 멈출 때의 정리의 **끝**이 앞 20,000자 안이다. 전체 크기는 보지 않는다 |
  | `switch_before_read` | 본문에서 차등 테스트의 끄기 변수 확인이 그 파일의 `Read` 줄보다, 걷지 않는 실행의 조건과 범위 모드의 알림이 `e2e.md` 의 `Read` 줄보다 앞이다 |
  | `part_heads` | 여섯 단계 파일의 첫 절 앞에 시작에 필요한 것 · 끝나는 조건 · 다음 단계가 있다. 300줄이 넘는 파일에는 차례가 있고 차례의 이름이 실제 제목과 같다 |
  | `anchors` | 본문과 단계 파일의 `](#…)` 가 모두 같은 파일의 제목으로 풀린다 |

- [ ] **Step 2:** 새 테스트가 실패하는 것을 본다.
- [ ] **Step 3: 헬퍼를 넓힌다.** 배열, 실제 폴더, 본문의 홀로 선 `Read` 줄이 서로 같은지 보고 다르면 이름을 대고 실패한다. 끼울 때 `# ` 제목 줄만 버린다. `e2e.md` 의 절 깊이를 한 칸 내리는 지금 규칙은 그대로다.
- [ ] **Step 4: 본문을 다시 짠다.** 차례는 설계 1 의 「본문의 차례」 그대로다: 진입 단계 → `## 압축된 뒤에 할 일` → `## 안전 규칙` 과 `## kill switch` → `## Flow` → `## 멈출 때의 정리` → `## Preflight`.
  - 진입 단계는 글을 그대로 두고, 의존 확인 뒤에 「압축된 뒤에 할 일」 을 먼저 보라는 줄만 고친다.
  - 「압축된 뒤에 할 일」 은 설계 1 의 다섯 가지, 안전 규칙은 설계 1 의 표 열세 줄이다.
  - `## Flow` 는 표(단계 · 읽을 파일 · 끝나는 조건 · 들고 갈 값)와, 그 아래 단계 차례대로 선 `Read` 줄이다. 첫 행은 `## Preflight` 를 가리킨다. `judgment.md` 는 차등 테스트 앞(3.5 · 3.9)과 뒤(4 · 4.5)에 한 번씩 나오고 `Read` 줄은 하나다. codex 절차 파일은 리뷰어 · 판단 · 마무리 행에 모두 적고 `Read` 줄은 리뷰어 자리에 하나 둔다. 플러그인 경로가 단계 파일에서는 채워지지 않는다는 안내를 여기 둔다.
  - `## 멈출 때의 정리` 는 차례대로 앱 내리기(`e2e-state.sh stop`), codex 창 닫기(`codex_review.py close --now`), `run_cleanup.sh stop` 의 부름 셋이다. 무엇이 있을 때 부르는지와 메모 자리에 넣을 값(경로 · `없음` · `모름`)을 적는다.
- [ ] **Step 5: 단계 파일로 옮긴다.** 담는 절은 설계 1 의 표 그대로다. `e2e.md` 는 본문의 `## e2e` 에서 걷기를 시작하는 실행이 쓰는 글(E0–E5)을 받고, 결과 줄(E6)은 `finish.md` 가 받는다. 머리에는 시작에 필요한 것 · 끝나는 조건 · 다음 단계를 적고, 리뷰어 · 판단 · 마무리에는 codex 절차 파일을 언제 함께 읽는지 적는다. 뒤의 둘은 codex 를 띄우려고 한 실행만 다시 읽는다. `finish.md` 는 다른 단계 파일을 열지 않고 `run_cleanup.sh finish` 까지 할 수 있어야 한다.
- [ ] **Step 6: 테스트를 옮긴다.** 있음 · 없음과 한 파일 안의 순서를 보던 테스트는 되붙인 글을, 자리가 뜻인 테스트(끄기 변수, frontmatter, 진입 단계, `$ARGUMENTS`)는 본문을 본다. 단계 사이의 실행 순서(리뷰 결과 줄 → 차등 테스트 → 최종 합성)는 흐름 표와 단계 파일 머리로 본다. 가드 없는 폴더 대입처럼 셸을 보던 없음 확인은 참고 파일과 새 스크립트까지 본다. 케이스를 줄이지 않는다.
- [ ] **Step 7: 가리킴을 맞춘다(AC21).** 옮긴 절 · 펜스의 이름을 `git grep` 으로 `plugins/` · `shared/` · `docs/plugin-authoring.md` 에서 찾아 새 파일 이름으로 고친다. 스크립트가 내는 오류 줄은 이름만 고치고 `renamed-lines.md` 에 적는다. 단계 파일이 다른 단계 파일을 대는 줄을 모두 뽑아, 「다음으로 가라」 가 아닌 것이 없는지 읽는다(AC3).
- [ ] **Step 8:** `covering-tests.md` 의 테스트를 하나씩 모두 돌려 통과하는 것을 본다. 크기를 `sizes.md` 에 더한다(어림: 본문 20,000자 안팎 · 범위 14,400 · 리뷰어 19,400 · 판단 14,900 · 차등 17,000 · e2e 16,200 · 마무리 10,800). 20,000자를 넘은 단계 파일은 더 작은 일로 나누지 않은 까닭을 적는다.
- [ ] **Step 9:** 커밋한다: `refactor(quality-gates): quality-pipeline 의 단계를 업무마다 한 파일로 나눈다`

---

### Task 10: 옮긴 글과 없음 확인을 대조한다 (AC8 · AC10 · AC12)

**Files:** 결함이 없으면 레포에서 고치는 것 없음. 스크립트와 결과는 `<보고>` 에 둔다.

- [ ] **Step 1: 줄 대조.** `<보고>/line_ledger.py` 가 기준의 `SKILL` · `differential-test.md` · `e2e.md` 의 빈 줄 아닌 줄마다, 빈칸을 접은 새 본문 · 단계 파일에 있는지 또는 `lines.tsv` 에 있는지 센다. 기대: 어디에도 없는 줄 0. `lines.tsv` 에서 한 줄을 지우면 1 이 나오는지도 본다. 뺀 줄마다 까닭과 대신하는 자리가 있는지 센다.
- [ ] **Step 2: 없음 확인.** `covering-tests.md` 에서 「없음을 봄」 인 단언마다, 겨냥하는 자리 한 곳에 금지된 글을 넣은 사본에서 실패하고 고치지 않은 사본에서 통과하는지 본다. 파일을 직접 읽거나 특정 절만 보는 확인, 안전 규칙을 지키는 확인(세션 폴더의 익명화 전 목록 · 응답 사본, 지금 체크아웃을 리뷰 트리로 쓰기)은 보는 파일마다 한다. 셸을 보던 확인은 새 스크립트에도 넣는다. 결과는 `<보고>/fault-planting.md` 에 단언 · 넣은 자리 · 결과로 적고 사본은 지운다.
- [ ] **Step 3: 보안 갈래의 변이.** 판정 자리 검사 · 범위 빈 줄 · 정리가 남의 것을 두는 규칙 · 끄기 변수의 자리를 `docs/testing.md` 의 네 가지(지우기 · 더하기 · 뒤집기 · 꼴 바꾸기)로 바꿔 테스트가 실패하는지 본다.
- [ ] **Step 4: 외부 글.** 외부 리뷰어를 부르는 이름과 프롬프트가 기준과 글자까지 같고, 외부 플러그인의 글을 옮겨 적은 곳이 없는지 본다.
- [ ] **Step 5:** 이빨이 없는 확인이 나오면 고치고 커밋한다: `test(quality-gates): 나뉜 파일에서도 없음 확인이 잡게 한다`

---

### Task 11: 실제 압축 · skill 부름 · 설치본 (AC6 · AC11 · AC17 · AC18)

**Files:** 레포에서 고치는 것 없음. 결과는 `<보고>/compaction/` 에 둔다.

- [ ] **Step 1: 표본.** 범위 모드는 `tests/fixtures/root-cause-app`, 브랜치 모드는 `tests/fixtures/e2e-app` 의 `e2e-bug` 다. 둘에 컴퓨터 안의 빈 저장소로 만든 원격과 기본 브랜치를, 브랜치 모드에는 `Spec:` 줄과 그 문서를 더한다. 실행마다 새 사본을 쓴다. 고치기 전 판은 `base-tree` 의 플러그인, 고친 판은 이 worktree 의 것이다.
- [ ] **Step 2: 여덟 번 돌린다**(네 경우 × 두 판). 두 판은 모델 · 창 크기(기본 `--window 100000 --pct 45`) · 도구 목록(`Skill` 포함) · 보내는 말 · 답이 같다. 창 크기를 줄일 때는 `docs/plugin-authoring.md` 「확인」 의 주의를 본다.

  | 경우 | 방법 | 압축이 걸려야 하는 때 |
  |---|---|---|
  | 범위 모드, 지휘자가 보낸 담당자 | `compaction_check.py --case subagent`. 잠금 경로와 보관 폴더를 갖춘다 | 리뷰어를 보낸 뒤부터 최종 판정 앞 |
  | 준비 도중 | 창을 작게 잡은 자동 압축. 범위 단계에 들면 멈춘다 | 준비를 마치기 전 |
  | 브랜치 모드, 앱을 걷는다 | herdr 창의 대화형 세션. 답은 돌리는 쪽이 정하고 「사용자 답 아님」 으로 적는다 | 걷기 시작부터 게시 앞 |
  | 본문이 빠진 압축 | 리뷰어를 기다리는 도중에 끊고 재개 → `/compact` → 「계속」 | 리뷰어 결과를 기다리는 도중 |

  게시는 끄기 변수로 꺼 두고 건너뛰었다는 줄로 게시 단계까지 갔는지 본다. 차등 테스트의 끄기 변수를 켠 짧은 실행을 하나 더 돌려, 단계 파일의 `Read` 와 저장소 테스트가 기록에 없는지 본다(AC6).
- [ ] **Step 3: 판정한다.** 설계 7 의 통과 기준을 그대로 쓴다. 때에 걸리지 않으면 창 크기를 바꿔 두 판 모두 두 번까지 다시 돌리고, 그래도 안 걸리면 「확인 못 함」 이다. 본문이 빠진 경우는 재개로도 늘 만들어지지 않으므로 억지로 만들지 않는다. 범위 모드는 담당자의 대화에 걸린 압축만 센다. 고친 판이 「꼭 지킬 것」 을 어기면 원인을 고친 과제의 테스트부터 고치고 다시 돌린다. 끝까지 가지 못했으면 그 경우를 두 판 모두 두 번 더 돌린다. 미통과와 「확인 못 함」 은 까닭과 함께 머지 전에 사용자에게 보일 목록에 넣는다.
- [ ] **Step 4: skill 부름 열 가지.** `<보고>/call-compare.md` 에 적는다.

  | # | 확인 | 볼 자리 |
  |---|---|---|
  | 1 · 2 | 부르는 이름 · 인자가 기준과 같고 받는 쪽과 맞다 | `range <시작>..<끝> --suite-lock`, `/quality-gates:artifact-critique` 안내, 리뷰어 · 재비판자 · `pr-review-toolkit` 의 `subagent_type` 과 칸 |
  | 3 · 4 | 앞 20,000자 안이고 압축 뒤 돌아올 길이 있다 | 과제 9 의 `front_part`, 「압축된 뒤에 할 일」 |
  | 5 | 읽으라는 경로가 풀린다 | `Read` 줄 일곱과 흐름 표의 때 |
  | 6 | 부르지 않는 갈래도 옮겨졌다 | 보안 리뷰어 실패 · codex 끄기 · 범위 모드의 게시 안 함 · 문서 비평 요청 |
  | 7 | 질문 앞뒤에서 압축돼도 잇는다 | 낮춘 지적 질문과 e2e 시나리오 질문 앞의 글을 본문 앞 20,000자만으로 읽는다 |
  | 8 | 바깥 skill 과 반대로 말하는 곳 | `pr-review-toolkit` 리뷰어의 기준과 우리 기준 블록 |
  | 9 | 테스트가 옮긴 파일을 본다 | 과제 10 |
  | 10 | 한 번 걸어 본다 | Step 2 의 기록에 리뷰어 · 재비판자의 부름과 단계 파일의 `Read` 가 있다 |

  조건이 맞을 때만 부르는 리뷰어가 기록에 없으면 테스트로 이름과 칸을 보고 「기록에서 보지 못했다」 고 적는다. 문서 비평 요청은 압축 없이 한 번 불러 안내만 나오고 파이프라인이 돌지 않는지 본다.
- [ ] **Step 5: 설치본.** 따로 만든 설정 폴더(`CLAUDE_CONFIG_DIR`)에 이 worktree 의 플러그인을 설치해, 단계 파일을 읽을 때와 새 스크립트 여덟을 부를 때 권한 질문이 뜨는지, 고치기 전 판의 펜스는 어땠는지 적는다. 결과와 상관없이 `allowed-tools` 는 넓히지 않는다.

---

### Task 12: 기록과 마지막 전체 리뷰 (AC1–AC12 · AC17–AC22)

**Files:**
- Modify: `CHANGELOG.md`(`## [Unreleased]`) · `README.md`(흐름 그림의 단계 이름, 「설치된 Hook」) · 설계문서의 `## 미룸` 과 「있는 것 검토」 · 리뷰가 찾은 자리

- [ ] **Step 1:** `CHANGELOG.md` 에 쓰는 사람에게 달라지는 것만 적는다: 압축돼도 하던 단계를 잇는다 · 범위 리뷰에서 범위 결과 줄을 잃으면 판정 없이 멈춘다 · 도중에 멈추면 이 세션의 임시 작업 트리를 찾아 지운다 · 판정을 적고 게시하기 전에 압축되면 알린다. 설계문서의 「있는 것 검토」 는 바깥 선례에서 확인하지 않은 것(공식 제공 · 안정 단계 · 보안 문제)을 이미 적고 있으므로 고칠 것이 없는지만 본다.
- [ ] **Step 2: 닿는 테스트(AC19).** `covering-tests.md` 의 테스트와, 이 브랜치가 바꾼 파일 이름이 든 테스트를 하나씩 돌려 모두 통과하는 것을 본다. 목록을 PR 본문용으로 남기고 커밋한다: `docs(quality-gates): quality-pipeline 의 나뉜 단계와 바뀐 동작을 적는다`
- [ ] **Step 3: 마지막 전체 리뷰.** 고른 실행 방식의 마지막 리뷰에 설계문서의 `## Acceptance Criteria`(이 PR 의 AC1–AC12 · AC17–AC22)와 `## 있는 것 검토`, `<보고>` 의 견주기 · 줄 대조 · 고장 심기 · 압축 결과를 싣는다. AC 마다 한 줄 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐 가운데 하나) 꼴로 보고하게 하고, 「있는 것 검토」 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지도 묻는다. 보고는 git 이 추적하지 않는 `<보고>/impl-ac.md` 에 적는다. 볼 이음매: 본문 · 단계 파일의 부름 ↔ 스크립트 인자 · 결과 줄을 내는 펜스 ↔ 판정 자리 · `run_publish.sh` ↔ 훅 · 멈춤 정리 ↔ codex 창 닫기 · 흐름 표 ↔ 단계 파일 머리 ↔ 되붙이기 목록.
- [ ] **Step 4:** 찾은 것을 고치고 그 파일을 덮는 테스트를 다시 돌린다. 본문 앞부분이나 판정 · 정리의 글이 바뀌었으면 과제 11 의 그 경우를 다시 돌린다. 미룸 · 빠짐 · 리뷰 후속은 설계문서의 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- [ ] **Step 5:** `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-25-quality-pipeline-split-design.md <보고>/impl-ac.md` 를 돌리고 경고를 사용자에게 보인다.
- [ ] **Step 6: PR 본문 재료.** `<보고>/pr-body.md` 에 쓴다: 전후 글자 수와 20,000자를 넘은 파일의 까닭 · 뺀 줄과 바로잡은 줄 · 새 안내 줄 · 고친 오류 줄 · 펜스 견주기 · 고장 심기 · 압축 기록과 미통과 · 권한 확인 · 돌린 테스트 · 걷어낼 만한 것의 목록(설계 3). 길면 목록은 댓글로 나눈다. 전체 스위트 대조 · qg · 판 올림(`tools/release/merge_pr.py`) · `merge-order` 브랜치 확인은 리더의 걸음이라 「아직」 으로 적는다. 머지는 사용자에게 묻는다.
