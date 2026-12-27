# 품질 게이트 정비 PR 1(동작) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** quality-gates 가 재지 않은 것을 잰 것처럼 알리거나, 남의 작업 폴더를 지우거나, 쪼갠 비밀값을 게시하거나, 실패를 말없이 넘기는 자리를 고친다.

**Architecture:** 있는 스크립트와 SKILL 펜스를 그 자리에서 고친다. 새 스크립트 · 검사 · 훅 · 설정은 없다. 과제는 두 묶음이다. 앞 묶음(과제 1–6)은 codex 브랜치 둘이 고치지 않는 파일이라 지금 구현한다. 뒤 묶음(과제 7–15)은 그 둘이 머지된 `main` 을 합친 뒤에 한다.

**Tech Stack:** bash(3.2 에서도 돈다) · Python 3 표준 라이브러리 · git worktree · 셸 테스트(`shared/tests/assert.sh`)와 `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md` — 처분표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/quality-gates-result.md`

리더 모델: Opus 5.6

## Global Constraints

경로는 따로 적지 않으면 `plugins/quality-gates/` 아래다. `SKILL` 은 `skills/quality-pipeline/SKILL.md` 다.

- 자리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-quality-gates`, 브랜치는 `feature/stale-quality-gates` 다. 이 worktree 밖의 git 은 조작하지 않는다.
- 금지: 공유 임시 폴더 glob 삭제 · git stash · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 커밋은 pathspec.
- 설계문서와 처분표는 고치지 않는다. 틀린 것을 찾으면 결과 파일에 적는다. 리더가 설계문서를 고칠 수 있으니 되돌리지도 않는다.
- `shared/` 에서는 `shared/worktree/qg-worktree.sh` 와 `shared/tests/test_switch_tables.sh` 만 고친다. `shared/test-selection/diff-test-results.py` 와 결과 파일의 꼴은 고치지 않는다.
- 새 검사 · 훅 · 설정 · 의존을 더하지 않는다. 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트도 더하지 않는다. README 의 글자를 재는 테스트도 더하지 않는다.
- 이 PR 에는 지우거나 합치거나 줄이기로 승인된 테스트가 없다. 그럴 일이 생기면 멈춰 물음 파일로 알린다. 아래에 적은 기대값 바꾸기는 동작이 바뀌어 따라가는 것이라 여기에 들지 않는다.
- `plugin.json` 의 판은 올리지 않는다. 두 플러그인(quality-gates · spec-distill)의 `CHANGELOG.md` `## [Unreleased]` 에만 적는다(과제 14).
- 테스트 앞에서 `docs/testing.md`, 플러그인 파일 앞에서 `docs/plugin-authoring.md` 를 읽는다. 고치기 전에 지금 코드에서 그 결함을 다시 본다.
- 테스트는 고친 파일을 덮는 것만, 하나씩 돌린다. 앞에 `PYTHONDONTWRITEBYTECODE=1` 을 붙이고 `TMPDIR` 은 레포 밖에 둔다(레포 안이면 테스트 몇 칸이 거짓으로 실패한다).
- 전체 스위트는 이 계획에서 돌리지 않는다. 머지 전에 리더가 한 번 돌린다. 돌려야 할 일이 생기면 오직 이 꼴이고, 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <담당자 이름> --wait 1800 -- bash -c '<스위트 명령>'`
  `run-all.sh` 에 목록을 주면 「목록을 읽지 못했다」 알림이 없는지 먼저 본다. 나오면 전체가 돈다.
- 하위 agent 를 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader <리더 모델>` 로 모델과 추론 강도를 읽어 Agent 호출의 `model` · `effort` 에 싣는다. superpowers 의 cheapest/fast 는 표준, standard/mid-tier 는 센(strong), most capable 은 최상이고, 한 칸 위는 표준 → 센 → 최상이다. 못 읽으면 두 칸을 빼고 사유 줄을 보인다. 등급을 옮기면 한 줄로 알린다. 가벼운(light)은 사람이 명시한 일에만, 리더 모델보다 높은 모델은 사용자가 말한 일에만 쓴다.
- 커밋 설명은 한국어, Conventional Commits 다. 본문 끝에 두 줄을 둔다: `Spec: docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md` · `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.
- push · PR 열기 · 로드맵 · 이슈 · 머지는 리더와 사용자 몫이다.

## Review Focus

1. 키 안에 `__` 가 든 비밀값을 `**` 로 쪼갠 경우 — `**` 와 `__` 를 한꺼번에 빼면 키 길이가 줄어 규칙에 안 걸린다. 그래도 막혀야 한다(과제 3).
2. 이 저장소의 `<공통 git 폴더>/worktrees/` 폴더까지 없어진 자기 사본 — git 은 마지막 worktree 를 지우면 그 폴더도 없앤다. 그래도 자기 것으로 보고 치워야 한다(과제 8).
3. 열 수 없는(권한 000) 남의 폴더 — `.git` 이 없는 찌꺼기처럼 보인다. 지우지도, 권한을 바꾸지도 않아야 한다(과제 8).
4. 실행 임시 폴더 기록이 없을 때의 메모 만들기 — `TMPDIR` 이 빈 값이면 스크립트가 공유 임시 폴더로 돌아간다. 거기에 만들지 말고 멈춰야 한다(과제 6).
5. 겹침 기록 파일은 이미 있는데 쓸 수 없게 된 경우 — 첫 겹침이 아니라고 말없이 넘어가지 말고 그 까닭을 알려야 한다(과제 4).

## 과제의 차례

| 묶음 | 과제 | 고치는 파일 | 겹침 |
|---|---|---|---|
| 앞 | 2 | `verdict.py` · `differential-test.md`(D7) · 테스트 셋 | 6 과 `differential-test.md` 가 겹친다 → 2 다음 6 |
| 앞 | 3 | `secret-scan.py` · 그 테스트 | 겹치지 않는다 |
| 앞 | 4 | `with-suite-lock.sh` · 그 테스트 | 겹치지 않는다 |
| 앞 | 5 | `synthesize_findings.py` · `test_synthesize_pre_merge.py` | 겹치지 않는다(2 는 다른 테스트 파일이다) |
| 앞 | 6 | `differential-test.md`(D0 · D8) · `test_run_tmp_cleanup.sh` | 2 다음. 뒤의 10 이 같은 테스트를 고친다 |
| 뒤 | 8 · 9 · 10 · 12 · 13 | `SKILL` 의 서로 다른 자리 | 같은 파일이라 차례로 |
| 뒤 | 11 | `setup-qg.sh` · `e2e-state.sh` 와 두 테스트 | 겹치지 않는다 |

**설계와 다른 점 하나.** 설계는 판정 줄의 꼴을 바꾸는 것을 SKILL 펜스와 「같은 커밋」 에서 고치라고 하면서, `verdict.py` 를 먼저 구현하는 파일로도 적었다. 이 계획은 과제 2(스크립트)와 과제 9(SKILL · README)로 나눈다. `verdict.py` 는 정수를 계속 받으므로 사이의 커밋에서도 SKILL 의 펜스가 돈다. 둘은 같은 PR 이라 머지된 `main` 에서는 늘 함께다.

---

## 앞 묶음 — 지금 구현한다

### Task 1: 다시 확인

**Files:** 없음(읽기만)

- [ ] **Step 1: 맞추기.** `git fetch origin feature/stale-quality-gates` 뒤 origin 이 앞서면 `git merge --ff-only`. 안 되면 멈추고 보고한다.
- [ ] **Step 2: 앞 묶음의 결함이 그대로인지 본다.** 하나라도 다르면 고치지 말고 멈춰 보고한다.

| 자리 | 있어야 하는 것 |
|---|---|
| `scripts/verdict.py` `main` 의 `--emit-args` 갈래 | `reasons, defect, new_failures = list(args.reason), False, 0` |
| `scripts/secret-scan.py` `scan` | `normalize(payload).splitlines()` 한 번만 본다 |
| `scripts/with-suite-lock.sh` `overlap` | `>> "$ov" 2>/dev/null` |
| `scripts/synthesize_findings.py` `_write_pre_merge` | `os.unlink(path)` 뒤 `except OSError: pass` |
| `differential-test.md` D0 · D8 | `memo-init` · `memo-drop` 앞에 `TMPDIR=` 이 없다 |

- [ ] **Step 3: 고칠 테스트의 지금 상태를 적는다.** 과제 2–6 의 테스트를 하나씩 돌려 모두 통과하는지 본다. 이미 실패하는 것이 있으면 이름과 까닭을 적고 보고한다.

### Task 2: 재지 않은 새 실패 수 — `verdict.py` (AC2)

**Files:**
- Modify: `scripts/verdict.py`(머리 설명 · `render_line` · `render_args` · `main`)
- Modify: `skills/quality-pipeline/references/differential-test.md`(D7 의 「판정 줄의 「차등 새 실패」 칸은 …」 문단)
- Test: `tests/test_v1_verdict_line.sh` · `tests/test_verdict_no_reread.sh` · `tests/test_synthesize_findings.sh`

**Interfaces:**
- Produces: `new_failures_value(differential_text: str) -> str` — `"<수>"` · `"<수>-partial"` · `"unmeasured"` 가운데 하나. 스스로 어긋난 파일이면 `fail4`.
- Produces: `--new-failures` 가 받는 값은 정수 · `<정수>-partial` · `unmeasured`. 과제 9 가 SKILL 펜스에서 `unmeasured` 를 쓴다.
- Produces: `UNMEASURED_REASONS = ("trivia", "kill-switch", "scope-empty", "error-axis", "baseline-unrunnable", "silent-drop", "granularity-smear")`

- [ ] **Step 1: 가짜 결과 파일을 진짜 꼴로 채운다.** 지금은 `per_adapter: []` 라 새 규칙에서 모두 「재지 않음」 이 된다. `test_v1_verdict_line.sh` 의 `diff_yaml`, `test_verdict_no_reread.sh` 의 `differential.yaml` 픽스처와 D5 대역의 출력, `test_synthesize_findings.sh` 의 `REGRESS_DIFF` 에 진짜 스크립트가 내는 꼴(네 칸 들여쓰기)을 넣는다. `new_regression` 은 그 픽스처의 `new_failures` 와 같게, degrade 원인이 `silent-drop` 이면 `silent_drop: 1`, `baseline-unrunnable` 이면 `baseline_unrunnable: 1` 로 둔다:

```yaml
per_adapter:
  - adapter: bash
    counts: {still_green: 3, new_regression: 1, pre_existing: 0, fixed: 0, new_test_green: 0, new_test_red: 0, silent_drop: 0, baseline_unrunnable: 0}
```

- [ ] **Step 2: 픽스처만 바꾼 채 테스트 셋을 돌린다.** Expected: 모두 PASS(지금 코드는 `counts:` 를 읽지 않는다).
- [ ] **Step 3: 실패하는 단언을 쓴다.** `test_v1_verdict_line.sh` 에서 바꿀 기대값과 더할 케이스다. `both` 픽스처의 `new_failures` 는 2 다.

```bash
# --emit-args — 바뀌는 기대
#   degrade.yaml                     → "qg-verdict-args: --new-failures 0-partial --reason silent-drop --reason granularity-smear"
#   both.yaml + kill-switch 두 번    → "qg-verdict-args: --new-failures 2-partial --defect --reason kill-switch --reason baseline-unrunnable"
#   --reason kill-switch             → "qg-verdict-args: --new-failures unmeasured --reason kill-switch"
#   merge-conflict + kill-switch     → "qg-verdict-args: --new-failures unmeasured --reason kill-switch --reason merge-conflict"
#   인자 없음                        → exit 2, stdout 빈 값
# --emit-args — 더하는 케이스 (counts 의 합 · degrade_causes · new_failures → 결과)
#   silent_drop 1 만 있음 · [silent-drop] · 0        → "--new-failures unmeasured --reason silent-drop"
#   per_adapter: [] · [no-adapters] · 0              → "--new-failures unmeasured --reason scope-empty"
#   still_green 3 · [error-axis] · 0                 → "--new-failures 0-partial --reason error-axis"
#   합 0 · [] · 0                                    → exit 4, stdout 빈 값
#   합 0 · [silent-drop] · 1                         → exit 4, stdout 빈 값
line() { python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 "$@" 2>/dev/null | tail -n 1; }
assert_eq "$(line --new-failures unmeasured --reason trivia)" "qg: not-certified (trivia) · 막는 지적 1 · 선택 0 · 차등 새 실패 안 잼 · abc1234" "재지 않았으면 안 잼"
assert_eq "$(line --new-failures 0-partial --reason silent-drop --defect)" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0(확인 못 한 것 있음) · abc1234" "다른 까닭으로 defect 여도 표시가 남는다"
assert_eq "$(line --new-failures 3 --defect)" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 3 · abc1234" "모두 쟀으면 지금과 같다"
for bad in "unmeasured --reason angle-absent" "0-partial --defect" "0-part --reason trivia" "partial --reason trivia" "-1-partial --reason trivia"; do
  # shellcheck disable=SC2086
  python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 --new-failures=$bad >/dev/null 2>&1
  assert_eq "$?" "4" "--line 은 $bad 를 거절한다"
done
python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 --reason trivia >/dev/null 2>&1
assert_eq "$?" "2" "값이 빠지면 지금처럼 2"
```

「왕복」 의 직접 경로는 `k` 를 결과 파일에서 읽지 않고 표로 준다: regress `1` · degrade `0-partial` · both `2-partial`. `test_verdict_no_reread.sh` 는 D5 정상 `--new-failures 2-partial --defect --reason silent-drop`, D5 실패와 D7 `--new-failures unmeasured --reason error-axis`, kill switch 펜스 `--new-failures unmeasured --reason kill-switch` 로 바꾼다. 같은 파일의 trivia · scope-empty 판정 줄은 아직 그대로다(과제 9). `test_synthesize_findings.sh` 의 마지막 판정 줄은 `차등 새 실패 1(확인 못 한 것 있음)` 이다.

- [ ] **Step 4: 테스트 셋을 돌린다.** Expected: 위에서 바꾸거나 더한 단언만 FAIL.
- [ ] **Step 5: `scripts/verdict.py` 를 고친다.**
  - `new_failures_value`: `^    counts: \{…\}$` 줄마다 `silent_drop` · `baseline_unrunnable` 을 뺀 여섯 칸을 더한다. 합이 0 이면 `new_failures` 가 1 이상이거나 `degrade_causes` 가 비었을 때 `fail4`, 아니면 `unmeasured`. 합이 1 이상이면 `degrade_causes` 가 비지 않았을 때 `<수>-partial`, 비었으면 수. `counts:` 의 칸을 정수로 읽지 못해도 `fail4`.
  - `render_line` · `render_args`: `new_failures` 만 정수 검사에서 빼고 세 꼴을 받는다. `render_line` 은 `unmeasured` · `-partial` 인데 `decision["reasons"]` 에 `UNMEASURED_REASONS` 가 하나도 없으면 `fail4`.
  - `main`: `--emit-args` 에 사유도 결과 파일도 없으면 stderr 한 줄과 2. 사유만 있으면 `unmeasured`.
  - 머리 설명을 새 규칙에 맞춘다. `--prior` 와 그 갈래는 건드리지 않는다(PR 2).
- [ ] **Step 6: `differential-test.md` D7 의 문단을 고친다.** `--new-failures` 값이 셋 가운데 하나라는 것, 「안 잼」 과 「(확인 못 한 것 있음)」 이 언제 나오는지를 적는다.
- [ ] **Step 7: 테스트를 하나씩 돌린다.** Step 3 의 셋과, 판정 줄을 쓰는 `test_differential_procedure.sh` · `test_e2e_verdict.sh` · `test_e2e_docs.sh` · `test_review_scope_composition.sh` · `test_v_requirements.sh` · `test_publish_comment_sink.sh`. Expected: 모두 PASS.
- [ ] **Step 8: 커밋** — `fix(qg): 재지 않은 차등 테스트를 새 실패 0 으로 알리지 않는다`

### Task 3: 쪼갠 비밀값 — `secret-scan.py` (AC4)

**Files:** Modify `scripts/secret-scan.py` · Test `tests/test_secret_scan.py`

**Interfaces:** Produces `rendered_views(text: str) -> list[str]` — 화면에서 이어져 보이는 꼴로 푼 글 둘. 첫째는 `**` 만, 둘째는 `**` 와 `__` 를 뺀 것이다. 둘 다 HTML 주석(줄을 넘는 것 포함)을 먼저 빼고, ASCII 문장부호 앞의 역슬래시를 빼고, 끝에 `html.unescape` 를 부른다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `SecretScanTeeth` 에 더한다. 말뭉치(`corpus`)는 빈 글이다 — 알려진 꼴만으로 막히는지 본다.

```python
    GH = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"
    GOOGLE = "AIza" + "Sy__B1c2D3e4F5g6H7i8J9k0L1m2N3o4P5q"   # 키 자체에 __ 가 든다

    def test_split_known_keys_block(self):
        g, a = self.GH, self.GOOGLE
        cases = {
            "comment": g[:12] + "<!-- x -->" + g[12:],
            "comment over lines": g[:12] + "<!-- x\ny -->" + g[12:],
            "bold **": g[:12] + "**" + g[12:],
            "bold __": g[:12] + "__" + g[12:],
            "entity": g[:12] + "&#%d;" % ord(g[12]) + g[13:],
            "backslash": g.replace("_", "\\_"),
            "mixed": g[:8] + "<!-- -->" + g[8:14] + "**" + g[14:].replace("K", "&#75;"),
            "own __ split by **": a[:12] + "**" + a[12:],
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_unsplit_keys_still_block(self):   # 양성 대조
        for key in (self.GH, self.GOOGLE):
            with self.subTest(key[:4]):
                self.assertTrue(blocked(run(key, "")))

    def test_plain_text_with_same_marks_passes(self):
        text = ("**`authenticateUserWithToken`** 는 `src/__init__.py` 에 있다 <!-- 메모 --> A &amp; B, "
                "별표는 \\* 로 쓴다. **password**: 문자열, commit df4e6d247c0a")
        self.assertTrue(scan_ok(run(text, text)))
```

- [ ] **Step 2: 돌린다.** Run: `python3 -m unittest plugins/quality-gates/tests/test_secret_scan.py` · Expected: `test_split_known_keys_block` 의 subTest 여덟이 FAIL, 나머지는 PASS.
- [ ] **Step 3: 구현한다.** `scan` 의 규칙은 그대로 둔다. `main` 이 원문을 먼저 검사하고, 걸린 것이 없을 때만 `rendered_views` 의 글을 차례로 같은 `scan` 에 넣어 처음 걸린 결과를 쓴다. 예외는 지금의 「못 읽으면 막는다」 갈래 안에 둔다. 머리 설명에 네 꼴과, 그 밖의 표시로 쪼갠 키는 잡지 못한다는 것을 적는다.
- [ ] **Step 4: 돌린다.** `test_secret_scan.py` · `test_secret_scan_fp.py` · `tests/test_publish_comment_sink.sh`. Expected: 모두 PASS.
- [ ] **Step 5: 변이 넷으로 이빨을 본다.** 바뀐 폴더만 레포 밖에 복사해 한다. 결과를 보고에 적는다.

| 변이 | 실패해야 하는 것 |
|---|---|
| 삭제 — `rendered_views` 를 부르지 않는다 | 쪼갠 키 여덟 |
| 추가 — 원문 검사 앞에 `**` 와 `__` 를 뺀 글로 바꿔치기한다 | 쪼개지 않은 `GOOGLE` |
| 반전 — 푼 글에서 걸린 것을 지나보낸다 | 쪼갠 키 여덟 |
| 형태 — 주석 정규식에서 줄 넘김 플래그를 뺀다 | `comment over lines` |

- [ ] **Step 6: 커밋** — `fix(qg): 표시로 쪼갠 비밀값도 게시 앞에서 막는다`

### Task 4: 겹침 기록 실패 — `with-suite-lock.sh` (AC6)

**Files:** Modify `scripts/with-suite-lock.sh`(`overlap`) · Test `tests/test_with_suite_lock.sh`

- [ ] **Step 1: 실패하는 케이스 `case_overlap_record_unwritable` 를 더한다.** `newrd` 로 잠금 자리 파일이 빈 세션 폴더를 만들고 권한을 500 으로 둔다. 끝에서 700 으로 되돌린다.

```bash
  for n in 1 2; do
    "$W" "$rd" -- sh -c 'exit 4' 2>"$T/unw.err"
    assert_eq "$?" "4" "overlap_record_unwritable: 명령 ${n} 의 종료 코드를 그대로 낸다"
    assert_eq "$(wc -l < "$T/unw.err" | tr -d ' ')" "1" "overlap_record_unwritable: 명령 ${n} 마다 한 줄이다"
    assert_contains "$(cat "$T/unw.err")" "$OVL_UNUSABLE" "overlap_record_unwritable: 겹침 줄은 그대로다"
    assert_contains "$(cat "$T/unw.err")" "Permission denied" "overlap_record_unwritable: 기록하지 못한 까닭이 붙는다"
    assert_not_contains "$(cat "$T/unw.err")" "with-suite-lock.sh: line" "overlap_record_unwritable: bash 의 날 오류가 새지 않는다"
  done
```

  같은 케이스에 하나 더: 폴더는 쓸 수 있고 `suite-overlap.txt` 가 이미 한 줄 있는데 그 파일만 권한 400 이면, 첫 겹침이 아니어도 까닭이 붙은 한 줄이 나온다.
- [ ] **Step 2: 돌린다.** Expected: 새 케이스만 FAIL.
- [ ] **Step 3: `overlap` 을 고친다.** 덧붙이기의 오류를 잡아 마지막 `: ` 뒤만 까닭으로 쓴다. 기록에 실패했으면 첫 겹침이 아니어도 줄을 내고, 줄 끝에 ` 겹침을 기록하지 못했다 — <까닭>` 을 붙인다. 성공했을 때의 글자와 「한 실행에 한 번」 은 그대로다. 알렸다는 것을 따로 기억하지 않는다. 머리 설명도 맞춘다.
- [ ] **Step 4: 돌린다.** `test_with_suite_lock.sh` · `test_differential_procedure.sh`. Expected: PASS.
- [ ] **Step 5: 커밋** — `fix(qg): 겹침을 기록하지 못한 까닭을 겹침 줄에 붙인다`

### Task 5: 남은 옛 목록 — `synthesize_findings.py` (AC6)

**Files:** Modify `scripts/synthesize_findings.py`(`_write_pre_merge`) · Test `tests/test_synthesize_pre_merge.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 그 파일의 있는 쓰기 실패 테스트(「합치기 전 목록을 쓰지 못했다」 를 재는 둘)와 같은 도우미를 쓴다. 옛 목록이 든 폴더의 권한을 500 으로 두어 쓰기와 지우기가 모두 실패하게 한다. 단언: 종료 코드와 stdout 이 성공 때와 같다 · 오류는 한 줄이다 · 그 줄이 `[synthesize_findings] 합치기 전 목록을 쓰지 못했다 — ` 로 시작하고 `앞 실행의 목록` 과 `PermissionError` 가 든다 · 옛 파일이 그대로 있다. 반대쪽도 잰다: 옛 목록이 없던 쓰기 실패의 줄에는 `앞 실행의 목록` 이 없다.
- [ ] **Step 2: 돌린다.** Run: `python3 -m unittest plugins/quality-gates/tests/test_synthesize_pre_merge.py` · Expected: 첫 테스트만 FAIL.
- [ ] **Step 3: 구현한다.** `FileNotFoundError` 는 지금처럼 넘기고, 그 밖의 `OSError` 면 이미 내는 줄 끝에 앞 실행의 목록이 남았다는 것과 예외 이름을 붙인다.
- [ ] **Step 4: 돌린다.** Expected: PASS.
- [ ] **Step 5: 커밋** — `fix(qg): 앞 실행의 합치기 전 목록이 남으면 알린다`

### Task 6: 메모를 실행 임시 폴더 안에 — `differential-test.md` (AC5)

**Files:** Modify `skills/quality-pipeline/references/differential-test.md`(D0 의 `memo-init` 펜스 · D8 펜스와 그 설명) · Test `tests/test_run_tmp_cleanup.sh`

**Interfaces:** Consumes 세션 폴더의 `run-tmp.txt` 첫 줄(Step 3 의 RV 펜스가 적는 실행 임시 폴더의 절대 경로).

- [ ] **Step 1: 실패하는 케이스를 쓴다.** 두 펜스를 `lib/skill_fence.py` 로 뽑는다(표지는 `memo-init "<project_dir>"` · `memo-drop "<memo>"`). `TMPDIR="$T/td"` 로 돌린다.

| 케이스 | 단언 |
|---|---|
| `memo_lives_in_run_tmp` | D0 펜스가 낸 경로의 부모가 `run-tmp.txt` 의 폴더다 · `$T/td` 바로 아래에 `qg-memo.*` 가 없다 |
| `memo_dropped_at_end` | D8 펜스가 rc 0 이고 메모가 없다 · 실행 임시 폴더는 남는다 |
| `memo_of_dead_run_swept` | D0 뒤 아무것도 지우지 않고 P2 펜스를 돌리면 메모와 실행 임시 폴더가 없다 · `$T/td` 에 미리 둔 남의 `qg-memo.other1` 은 그대로다 |
| `memo_refused_without_run_tmp` | `run-tmp.txt` 가 없거나 가리키는 폴더가 없으면 D0 펜스가 rc 2 이고 stderr 가 비지 않았다 · stdout 이 비었다(메모를 만들지 않았다) |

- [ ] **Step 2: 돌린다.** Expected: 새 케이스 넷이 FAIL(`memo_dropped_at_end` 는 D0 이 옛 자리에 만들어 실패한다).
- [ ] **Step 3: 펜스를 고친다.** 두 펜스에 `RD` 를 정하는 줄(같은 문서의 다른 펜스와 같은 글자)을 더하고 `RVP` 에 기록의 첫 줄을 읽는다. 그 명령에만 `TMPDIR="$RVP"` 를 붙인다. D0 은 `RVP` 가 비었거나 폴더가 아니면 까닭을 stderr 에 내고 2 로 끝난다 — 그러면 바로 아래의 「exit 2 면 …」 규칙이 이어받는다. `memo-init` · `memo-drop` 의 자리 검사는 풀지 않는다. D8 의 설명에 실행 임시 폴더를 지우기 앞에 돈다고 적는다.
- [ ] **Step 4: 돌린다.** `test_run_tmp_cleanup.sh` · `test_differential_procedure.sh` · `test_qg_worktree_helper.sh`. Expected: PASS.
- [ ] **Step 5: 커밋** — `fix(qg): 차등 테스트의 메모를 실행 임시 폴더 안에 만든다`

---

## 뒤 묶음 — 두 codex 브랜치가 머지된 뒤

### Task 7: `main` 을 합치고 다시 확인한다

**Files:** 합치기에서 충돌하는 파일

- [ ] **Step 1: 머지됐는지 본다.** `feature/codex-dispatch-check` 와 `feature/codex-doc-reviews` 의 PR 이 둘 다 머지됐는지 `gh pr list --state all --head <브랜치>` 로 본다. 앞 묶음이 끝났는데 하나라도 PR 이 열리지 않았으면 멈추고 리더에게 알린다 — 차례는 사용자에게 다시 묻는다(설계 「차례와 기다림」). 열렸지만 머지 전이면 기다린다.
- [ ] **Step 2: 합친다.** `git fetch origin main` 뒤 `git merge origin/main`. 2026-12-25 에 미리 합쳐 봤을 때 충돌은 `docs/removed-tests.md` · 두 `CHANGELOG.md` · qg `README.md` · `artifact-critique/SKILL.md` · `test_artifact_slots.sh` · `test_critiquing_artifacts_skill.sh` · `test_plain_field_path.sh`, 한쪽이 지운 파일 셋(`build_artifact_codex_prompt.py` · `build_codex_prompt.py` · `shared/codex/codex_findings_to_yaml.py`)이었다. 그 충돌은 이미 `main` 에 든 것끼리의 것이라 머지된 `main` 에서는 대부분 없다. 남으면 `main` 쪽을 따르고 이 브랜치의 앞 묶음만 얹는다. #545(`feature/conductor-resource-use`)가 SKILL 의 준비 펜스 끝과 README 의 다른 줄을 고친다 — 기다리지 않고, 먼저 머지됐으면 함께 합친다.
- [ ] **Step 3: 앞 묶음의 테스트를 다시 돌린다.** 과제 2–6 의 테스트. Expected: PASS.
- [ ] **Step 4: 뒤 묶음의 결함이 그대로인지 본다.** 줄 번호는 미리 합친 글의 것이라 글자로 찾는다. 달라졌으면 그 과제를 멈추고 보고한다.

| 자리 | 있어야 하는 것 |
|---|---|
| `shared/worktree/qg-worktree.sh` | `without_repo_env` 가 있다 · `clear_stale_copy` 와 `remove` 가 `.git` 이 누구 것인지 보지 않는다 |
| `SKILL` 의 리뷰 트리 지우기 펜스 · P2b | `git worktree remove --force` 를 권한다 · 「다음 실행이 … 먼저 지운다」 |
| `SKILL` 의 판정 펜스 둘 | `D_ARGS=(--new-failures 0)` 둘 |
| `SKILL` 의 P2 · RV 만들기 · 실행 임시 폴더 지우기 펜스 | 지우지 못한 때의 알림이 없다 |
| `scripts/setup-qg.sh` | `--ensure` 조기 종료가 없어진 인자 알림보다 앞이다 |
| `scripts/e2e-state.sh` | `cmd_stop --dir "$dir" >/dev/null 2>&1` 둘 |
| `switches.md` | `…_DISABLE_SPEC_CONFORMANCE` 행이 없다 |

- [ ] **Step 5: 남의 폴더 삭제를 재현한다.** 임시 폴더의 시험 레포에서만 돌린다. 실제 레포나 worktree 에서 재현하지 않는다.
  Run: `bash /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/relay/E4/repro-worktree-remove.sh <빈 임시 폴더> "$PWD/plugins/quality-gates/scripts/qg-worktree.sh"`
  Expected: `remove rc=0` 과 `No such file or directory`(남의 폴더가 지워졌다). 2026-12-25 에 두 브랜치의 끝에서도 이렇게 나왔다.

### Task 8: 자기 사본만 치운다 — `qg-worktree.sh` (AC3 · AC6 의 주인 기록)

**Files:**
- Modify: `shared/worktree/qg-worktree.sh`(`clear_stale_copy` · `remove` · `ws_record`)
- Modify: `SKILL`(「리뷰 트리 지우기」 펜스 · P2b 의 마지막 불릿)
- Test: `tests/test_qg_worktree_helper.sh` · `tests/test_range_wiring.sh`

**Interfaces:** Produces `foreign_copy_reason <path>` — 지우면 안 되는 폴더면 까닭 한 줄을 내고 rc 0, 지워도 되면 rc 1.

- [ ] **Step 1: 실패하는 케이스 `[foreign_copy_kept]` 를 쓴다.** 임시 레포 A 와 B 를 만든다. 자리는 A 의 `.claude/worktrees/qg-head-abcdefgh` 이고, 남기는 경우마다 커밋 안 한 파일 `precious` 를 넣는다. 모두 A 안에서 부른다.

| 그 자리에 있는 것 | 부르는 것 | 기대 |
|---|---|---|
| B 의 worktree | `remove` | rc 2 · `precious` 그대로 · stderr 에 그 폴더 경로 |
| B 의 worktree | `GIT_DIR=<A>/.git GIT_WORK_TREE=<A>` 로 `remove` | 같다 |
| B 의 worktree(이름을 `qg-base-…` · `qg-head-…` · `qg-codex-…-<8 hex>` 로) | `create-baseline` · `create-head` · `create-codex` | rc 2 · stdout 빈 값 · `precious` 그대로 |
| B 의 worktree, A 의 연결된 worktree 안의 자리 | 그 안에서 `remove` | rc 2 · 그대로 |
| B 를 `git clone` 한 폴더 | `remove` | rc 2 · 그대로 |
| `.git` 이 `gitdir: /old/repo/.git/worktrees/x`, 등록 없음 | `remove` | rc 2 · 그대로 |
| `.git` 의 첫 줄이 `gitdir: ` 로 시작하지 않음 | `remove` | rc 2 · 그대로 |
| B 의 worktree, 폴더 권한 000 | `remove` | rc 2 · 권한이 `d---------` 그대로 |
| 자기 사본, A 의 `.git/worktrees/` 를 통째로 지움 | `remove` | rc 0 · 폴더 없음 |
| 자기 사본 | `GIT_DIR` · `GIT_WORK_TREE` 를 켠 `remove` | rc 0 · 폴더 없음 |
| 자기 사본, A 의 연결된 worktree 안의 자리 | 그 안에서 `remove` | rc 0 · 폴더 없음 |
| `.git` 이 없는 폴더 | `remove` | rc 0 · 폴더 없음 |

  `.git` 이 없는 곳을 가리키지만 등록된 자기 사본은 있는 케이스 `[remove_drops_its_own_registration]` 의 `broken` 이 이미 잰다.
- [ ] **Step 2: `[owner_record]` 에 케이스를 더한다.** 가짜 `workspace.py` 가 아무 글 없이 `sys.exit(4)` 하면 경고가 한 줄이고 `종료 코드 4` 가 든다.
- [ ] **Step 3: `test_range_wiring.sh` 의 안내 단언을 바꾼다.** 지우기 실패 안내가 `git worktree remove --force` 를 담는다는 단언을 그 글자가 없다는 단언으로 바꾸고, 짝으로 B 의 worktree 를 가리키는 `review-tree.txt` 로 펜스를 실제로 돌려 stderr 에 그 폴더의 경로와 스크립트의 까닭이 나오고 폴더가 남는 것을 본다.
- [ ] **Step 4: 두 테스트를 돌린다.** Expected: 남기는 행과 새 안내 · 종료 코드 단언이 FAIL, 치우는 행은 PASS.
- [ ] **Step 5: `foreign_copy_reason` 을 구현한다.** 차례가 결과를 정하므로 그대로 따른다.
  1. 폴더를 읽거나 들어갈 수 없으면 5 로 간다.
  2. `.git` 이 없으면(링크도 아니면) rc 1.
  3. `.git` 이 보통 파일이 아니거나 첫 줄이 `gitdir: <경로>` 가 아니면 까닭을 낸다. 상대 경로는 그 폴더에서 푼다.
  4. `git rev-parse --path-format=absolute --git-common-dir` 를 부른 쪽 환경 그대로 물어 푼 경로와, `<경로>` 의 두 단계 위를 푼 경로가 같고 한 단계 위의 이름이 `worktrees` 면 rc 1. 한 단계 위를 풀어 견주지 않는다 — git 이 `worktrees/` 까지 없앴을 수 있다. 공통 폴더를 못 찾으면 까닭을 낸다. 같지 않고 `<경로>` 가 실제로 있으면 까닭을 낸다.
  5. 이 저장소에 등록됐으면(`wt_registered_branch` rc 0) rc 1, 아니면(목록을 못 읽은 2 포함) 까닭을 낸다.

  사본의 `.git` 은 글로 읽으므로 이 함수는 사본에 git 을 부르지 않는다. 사본에 묻는 있는 git(`ws_admin_name`)은 이미 `without_repo_env` 를 쓴다.
- [ ] **Step 6: 두 자리에서 부른다.** `clear_stale_copy` 는 `holds_branch` 검사 뒤 `ws_admin_name` 앞, `remove` 는 `holds_branch` 검사 뒤 `chmod` 앞이다. 까닭이 나오면 `die "<까닭> — 지우지 않는다: <경로>"`. 머리 설명의 `remove` 줄도 맞춘다.
- [ ] **Step 7: `ws_record` 를 고친다.** 까닭으로 쓸 마지막 줄이 비면 `종료 코드 <수>` 를 적는다.
- [ ] **Step 8: SKILL 의 두 자리를 고친다.** 펜스는 스크립트가 낸 까닭(이미 stderr 로 나온다)에 이어 폴더의 절대 경로와, 남의 폴더라 거절했으면 다음 실행도 같은 자리에서 멈춘다는 것을 낸다. P2b 의 불릿도 같은 사실로 고친다. `review-diff.sh` 가 내는 앞 실행의 worktree 줄(SKILL 의 Step 1c 목록)은 고치지 않는다.
- [ ] **Step 9: 돌린다.** `test_qg_worktree_helper.sh`(1분 남짓) · `test_range_wiring.sh` · `test_runtime_contract_invariance.sh` · `test_seal_no_side_effects.sh`, 그리고 `grep -rl qg-worktree plugins/spec-distill/tests` 가 낸 테스트. 과제 7 Step 5 의 재현도 다시 돌려 `remove rc=2` 와 폴더가 남은 것을 본다.
- [ ] **Step 10: 변이로 본다.** 판별 호출을 하나씩 뺀 사본 둘(`remove` · `clear_stale_copy`)에서 그 자리의 남기는 행이 FAIL 하는지 본다.
- [ ] **Step 11: 커밋** — `fix(qg): 사본 자리에 있는 남의 작업 폴더를 지우지 않는다`

### Task 9: 판정 펜스와 글을 「안 잼」 에 맞춘다 (AC2)

**Files:** Modify `SKILL` · `README.md` · Test `tests/test_verdict_no_reread.sh` · `tests/test_review_scope_composition.sh`

**Interfaces:** Consumes 과제 2 의 `--new-failures unmeasured`.

- [ ] **Step 1: 기대값을 바꾼다.** `test_verdict_no_reread.sh` 의 trivia · scope-empty 판정 줄 셋과 `test_review_scope_composition.sh` 의 판정 줄 정규식에서 `차등 새 실패 0` 을 `차등 새 실패 안 잼` 으로 바꾼다. `test_review_scope_composition.sh` 의 「`--new-failures 0` 은 차등 테스트를 돌지 않았기 때문이다」 는 `--new-failures unmeasured` 로 바꾼다.
- [ ] **Step 2: 돌린다.** Expected: 바꾼 단언만 FAIL.
- [ ] **Step 3: SKILL 을 고친다.** trivia · scope-empty 펜스의 `D_ARGS=(--new-failures 0)` 둘, 「없으면」 표의 `QG_ARGS_D` 행, 걸러진 diff 설명의 기본값 문장. 최종 판정 펜스의 모양 검사 정규식은 두 낱말을 이미 받으므로 고치지 않는다. kill switch 펜스는 `verdict.py` 가 값을 정하므로 그대로다.
- [ ] **Step 4: README 의 판정 줄 설명을 고친다.** `F` 가 수 · 「수(확인 못 한 것 있음)」 · 「안 잼」 가운데 하나라는 것과 각각의 뜻을 적는다.
- [ ] **Step 5: 돌린다.** 위 둘과 `test_e2e_verdict.sh` · `test_pipeline_verdict_wiring.sh` · `test_publish_pipeline_wiring.sh` · `test_skill_run_contract.sh`. Expected: PASS.
- [ ] **Step 6: 커밋** — `fix(qg): 차등 테스트를 돌지 않은 판정 줄에 「안 잼」 을 찍는다`

### Task 10: 실행 임시 폴더를 지우지 못한 때 (AC5)

**Files:** Modify `SKILL`(P2 펜스와 그 설명 · RV 만들기 펜스 · 실행 임시 폴더 지우기 펜스) · Test `tests/test_run_tmp_cleanup.sh`

- [ ] **Step 1: 실패하는 케이스를 쓴다.**

| 케이스 | 단언 |
|---|---|
| `rv_remove_failure_reported` | 안에 권한 500 폴더와 파일이 든 `qg-run.*` 를 기록하고 지우는 펜스를 돌린다 → rc 0 · stdout 에 `run-tmp: removed` 없음 · stderr 한 줄에 그 절대 경로와 `Permission denied` · 기록은 지워짐 |
| `rv_link_reported` | 기록이 `qg-run.*` 이름의 링크다 → rc 0 · stderr 한 줄에 경로와 링크라는 까닭 · 링크의 대상 그대로 · 기록은 지워짐 |
| `rv_created_twice` | RV 만들기 펜스를 두 번 돌린다 → 첫 폴더가 없고 둘째 폴더가 있다 · `run-tmp.txt` 는 둘째 경로다 |
| `rv_created_twice_first_stuck` | 첫 폴더를 지울 수 없게 두고 두 번째로 돌린다 → rc 0 · stderr 에 첫 폴더의 경로 · 둘째 폴더가 만들어진다 |
| `same_line_in_three_fences` | 지우는 줄(`if [ -f "$RD/run-tmp.txt" ]; then …; fi`)이 SKILL 에 세 번 있고 세 줄이 글자까지 같다 |

  권한을 바꾼 케이스는 끝에서 되돌린다 — 되돌리지 않으면 테스트의 정리가 임시 폴더를 남긴다.
- [ ] **Step 2: 돌린다.** Expected: 새 케이스 다섯이 FAIL. 있는 단언(거부 줄 · 거부한 기록도 지움)은 PASS.
- [ ] **Step 3: 지우는 줄을 고친다.** 지웠을 때의 `run-tmp: removed` 와 `qg-run.` 이 아닌 기록을 거부하는 줄은 글자 그대로 둔다. 지우지 못했거나 링크면 stderr 에 절대 경로와 까닭(`rm` 오류의 첫 줄)을 한 줄로 낸다. 가리키는 폴더가 이미 없으면 지금처럼 아무것도 내지 않는다. 같은 줄을 세 펜스에 둔다. RV 만들기 펜스에서는 `mktemp` 앞이다. P2 의 설명에 지우지 못한 때를 한 문장 더한다.
- [ ] **Step 4: 돌린다.** `test_run_tmp_cleanup.sh` · `test_skill_run_contract.sh` · `test_slot_files.sh`. Expected: PASS.
- [ ] **Step 5: 커밋** — `fix(qg): 실행 임시 폴더를 지우지 못하면 경로와 까닭을 알린다`

### Task 11: 시작 알림과 부팅 정리 — `setup-qg.sh` · `e2e-state.sh` (AC6)

두 파일은 서로 겹치지 않는다. 커밋은 둘이다.

**Files:** Modify `scripts/setup-qg.sh` · `scripts/e2e-state.sh` · Test `tests/test_setup_qg.sh` · `tests/test_e2e_state.sh`

- [ ] **Step 1: `test_setup_qg.sh` 에 케이스를 더한다.** 한 세션에서 `review` 인자로 차례로 부르고 「인자는 제거됐다」 줄을 센다: 첫 `--ensure` 1 · 끝나지 않은 폴더에 `--ensure` 1 · `result.md` 에 `## 판정` 을 더한 뒤 `--ensure` 0 · 이어서 `--ensure` 없이 1. 셋째와 넷째의 합이 1 이라 사용자는 한 번만 본다. 둘째 호출 뒤에도 `result.md` 의 내용은 그대로다.
- [ ] **Step 2: 돌린다.** Expected: 둘째 호출의 단언만 FAIL.
- [ ] **Step 3: `setup-qg.sh` 를 고친다.** 알림 줄을 함수 `removed_args_notice` 로 옮겨 글자 그대로 쓰고, 조기 종료 앞에서 `result.md` 에 `^## 판정$` 이 없을 때만 부른다. 끝의 자리에서도 같은 함수를 부른다.
- [ ] **Step 4: 돌린다.** Expected: PASS. 커밋 — `fix(qg): 끝나지 않은 실행 뒤에도 없어진 인자를 알린다`
- [ ] **Step 5: `test_e2e_state.sh` 에 케이스를 더한다.** 아무것도 내지 않는 가짜 `ps` 를 `PATH` 앞에 두면 시작 시각이 기록되지 않아 정리가 실패한다.

| 케이스 | 단언 |
|---|---|
| 부팅 명령 `exit 7` + 가짜 `ps` | rc 5 · 출력에 `^stop-failed: pgid=` · `stopped:` 없음 |
| 부팅 명령이 `e2e-app.pgid` 를 `junk` 로 덮고 `exit 7` | rc 5 · 출력에 `pgid 파일이 판독 불가다` |
| `sleep $MARK` 를 기다리는 중 TERM + 가짜 `ps` | rc 5 · 출력에 `^stop-failed: pgid=` |
| 부팅 명령 `exit 7`(진짜 `ps`) | rc 4 · 마지막 줄 `boot-failed: exit-7` · `stopped:` 없음 |

- [ ] **Step 6: 돌린다.** Expected: 앞의 셋이 출력 단언에서 FAIL(종료 코드는 지금도 5), 넷째는 PASS.
- [ ] **Step 7: `e2e-state.sh` 를 고친다.** `stop_after_failed_boot <dir>` 를 더해 신호 갈래와 부팅 실패 갈래가 함께 쓴다. `cmd_stop` 을 `$( … 2>&1)` 로 받아 실패했을 때만 그 출력을 내고 같은 종료 코드로 끝낸다.
- [ ] **Step 8: 돌린다.** `test_e2e_state.sh` · `test_e2e_docs.sh`. Expected: PASS. 커밋 — `fix(qg): 부팅 뒤 정리까지 실패하면 그 까닭을 보인다`

### Task 12: 읽지 못한 겹침 기록 — 결과 글 (AC6)

**Files:** Modify `SKILL`(Final verdict 의 기록 펜스) · `skills/quality-pipeline/references/state-file-format.md`(`## 차등 테스트` 의 꼴) · Test `tests/test_differential_procedure.sh`

- [ ] **Step 1: 실패하는 단언을 `case_overlap_line_in_result` 에 더한다.** 빈 겹침 기록(`run_record <폴더> ''`)과 권한 000 인 기록 둘 다: `## 차등 테스트` 에 `확인하지 못했다` 가 든 `- 겹침:` 줄이 하나이고 `new_failures: 0` 이 그대로 있다. 권한을 바꾸려면 `run_record` 에 선택 인자 하나(기록 파일의 권한)를 더한다. 겹치지 않은 실행(기록 없음)에 `- 겹침:` 줄이 없다는 있는 단언은 그대로다.
- [ ] **Step 2: 돌린다.** Expected: 새 단언만 FAIL.
- [ ] **Step 3: 펜스를 고친다.** 기록이 있고(링크 포함) 읽을 수 없거나 비었으면 겹쳤는지 확인하지 못했다는 줄을 낸다. 잘 읽힌 때의 글자는 그대로다. 기록이 없는 때와 잠금 자리 파일은 보지 않는다 — 처분표 31-RC40 의 그 갈래는 설계가 걷었다. `scripts/` 의 다른 스크립트가 `suite-overlap` 을 알게 하지 않는다. `state-file-format.md` 의 꼴에도 그 줄을 더한다.
- [ ] **Step 4: 돌린다.** `test_differential_procedure.sh`. Expected: PASS.
- [ ] **Step 5: 커밋** — `fix(qg): 겹침 기록을 읽지 못하면 결과 글에 적는다`

### Task 13: 범위 알림과 절차 모순 셋 (AC1 · 05-RC2 · 05-RC3 · 05-RC4)

**Files:** Modify `SKILL` · `README.md` · Test `tests/test_plain_qg_templates.sh` · `tests/test_verdict_no_reread.sh`

- [ ] **Step 1: 기대값을 바꾼다.** `test_plain_qg_templates.sh` 의 session 범위 줄: `'리뷰 범위가 브랜치에서 바뀐 것과 커밋 안 된 변경이라는 것[^.]*사용자에게 알린다'`. `test_verdict_no_reread.sh` 의 `건너뛰고 e2e 칸을 … E6 만 돈다` 개수는 `"2"` 에서 `"1"`(범위 모드)로 바꾸고 단언의 이름도 맞춘다.
- [ ] **Step 2: 돌린다.** Expected: 두 단언만 FAIL.
- [ ] **Step 3: SKILL 을 고친다.**
  - 범위 알림: 기본 범위는 「브랜치에서 바뀐 것과 커밋 안 된 변경」 이고, `branch` 는 커밋된 것만 볼 때 쓴다. 파일 수의 정의는 Step 1b, 판정 바닥은 Step 4 를 가리킨다(05-RC3).
  - 기준선을 풀지 못한 알림의 조건: `` `degraded: yes` 이고 `files: -` ``(05-RC4). 알림의 글자는 그대로다.
  - `## e2e` 의 첫 문단: trivia 실행과 걸러진 diff 가 빈 실행은 이 절에 오지 않고 Final verdict 의 해당 펜스로 간다(05-RC2).
- [ ] **Step 4: README 를 고친다.** 암묵 session 범위를 설명하는 문단과 「쓰는 법」 표의 두 행(기본 · `branch`)이 같은 사실을 말하게 한다.
- [ ] **Step 5: 돌린다.** 위 둘과 `test_review_scope_composition.sh` · `test_e2e_docs.sh` · `test_range_wiring.sh`. Expected: PASS.
- [ ] **Step 6: 커밋** — `fix(qg): 기본 리뷰 범위를 실제로 본 것대로 알린다`

### Task 14: 은퇴 변수 · CHANGELOG (AC7)

**Files:** Modify `switches.md` · `README.md`(끄기 변수 표와 「차등 테스트 · 스코프 단위 disable」 표) · `CHANGELOG.md` · `plugins/spec-distill/CHANGELOG.md` · Test `shared/tests/test_switch_tables.sh`

#495(`feature/lookout-screen-shell`)가 `test_switch_tables.sh` 의 다른 줄을 고친다. 이 과제를 시작할 때 #495 가 열려 있으면 멈추고 리더에게 알린다. 늦어지면 Step 1–4 를 PR 2 의 첫 커밋으로 미루고, 리더가 설계문서의 미룸 표와 PR 본문에 올릴 글을 결과 파일에 적는다. Step 5 는 그대로 한다.

- [ ] **Step 1: 기대값에 행을 더한다.** `EXPECT` 에 `("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE"): ("은퇴", ()),` 를 더하고 그 위 주석의 은퇴 행 수를 맞춘다.
- [ ] **Step 2: 돌린다.** Run: `bash shared/tests/test_switch_tables.sh` · Expected: 「표에 없다」 로 FAIL.
- [ ] **Step 3: 표를 고친다.** `switches.md` 와 README 의 표지 안 표에 같은 글자로 행을 더한다. 끄는 것은 의도 입력을 codex 에 싣는 것, 대신할 길은 없음(의도는 늘 실린다. codex 를 끄려면 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1`)이다. README 표 밖의 이 변수 행은 지운다 — 남으면 같은 테스트의 F 절이 실패한다.
- [ ] **Step 4: 돌리고 커밋한다.** Expected: PASS. `git grep -n SPEC_CONFORMANCE -- plugins shared tools ':!*CHANGELOG.md'` 에 남는 것이 `switches.md` 와 README 의 표 행뿐인지 본다. 커밋 — `fix(qg): 은퇴한 의도 끄기 변수를 시작할 때 알린다`
- [ ] **Step 5: CHANGELOG 를 적고 커밋한다.** quality-gates 의 `## [Unreleased]` 에 사용자에게 달라지는 것만 적는다: 판정 줄의 「안 잼」 · 남의 폴더를 지우지 않음 · 쪼갠 비밀값 · 범위 알림 · 새로 보이는 실패들 · 은퇴 변수 알림(앞 판이 「알림이 더는 나오지 않는다」 고 적었으면 다시 나온다고 적는다). spec-distill 에는 함께 싣는 `qg-worktree.sh` 가 남의 폴더를 지우지 않는다는 것만 적는다. 커밋 — `docs(changelog): 품질 게이트 동작 고침을 적는다`

### Task 15: 문서 비평 확인 · 대상이 없어진 행 · 마지막 리뷰 (AC8 · AC11 · AC12)

**Files:** Test `tests/test_artifact_slots.sh` · `tests/test_review_diff.sh`(빠진 것이 있을 때만)

- [ ] **Step 1: AC8 을 확인한다.** 머지된 글에서 아래 셋을 재는 단언이 있는지 본다. 없는 것만 그 파일에 더한다. 코드가 어긋나면 고치고 보고한다.

| 볼 것 | 자리 |
|---|---|
| 대상 둘(`t1` · `t2`) · 라운드 둘(`r1` · `r2`)의 산출물 이름이 서로 다르고, 하나를 써도 다른 것의 내용이 그대로다 | `test_artifact_slots.sh` |
| 펜스를 끝까지 돌린 뒤 임시 레포의 `git status --porcelain` 이 비었다(`.claude/quality-gates/` 를 무시하지 않는 레포에서는 그 폴더만 나온다) | `test_artifact_slots.sh` |
| `review-diff.sh` 가 `artifact-critique/` 의 산출물을 리뷰 대상으로 세지 않는다 | `test_review_diff.sh` |

- [ ] **Step 2: 대상이 없어진 행을 결과 파일에 적는다.** 05-RC8 · 07-RC1 · 26-RC3(러너가 지워졌다) · 42-RC11(새 길은 `.codex` 를 뺀 사본에서 돈다) · 04-RC33(세션 폴더에 쓴다)을 머지된 코드에서 확인하고 「이미 고쳐짐(PR 번호)」 과 확인한 자리를 적는다. 처분표는 리더가 고친다. PR 1 의 나머지 행도 커밋 해시와 함께 한 줄씩 적는다.
- [ ] **Step 3: 지운 것이 없는지 본다.** `git diff --diff-filter=D --name-only origin/main...HEAD` 가 비었고, 줄어든 테스트가 없는지 본다. 이 PR 이 이름을 바꾸거나 지운 함수 · 인자가 있으면 `main` · 열린 PR · 도는 로드맵 · PR 없는 브랜치에서 부르는 곳을 찾는다.
- [ ] **Step 4: 마지막 전체 리뷰를 받는다.** 리뷰어에게 설계문서의 AC 목록을 함께 싣고 셋을 물어, git 이 추적하지 않는 파일에 보고를 받는다.
  - AC 마다 한 줄, `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐). 아래 「PR 2 의 몫」 도 함께 싣는다.
  - 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는가. `without_repo_env` 는 과제 8 Step 5 의 까닭도 싣는다.
  - 과제 사이: 과제 2 의 값을 과제 9 의 펜스가 그대로 받는가 · 메모(과제 6)가 실행 임시 폴더 지우기(과제 10)보다 먼저 지워지는가 · 어느 경로로 끝나도 남의 폴더에 닿지 않는가.
- [ ] **Step 5: 미룸을 올린다.** 미룸 · 빠짐 · 리뷰 후속은 설계문서의 `## 미룸` 표에 올릴 글로 리더에게 보낸다. 이 단계의 담당자가 설계문서를 직접 고치지 않는다.
- [ ] **Step 6: 구현 대조를 돌린다.** PR 을 만들기 전에 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md <Step 4 의 보고 파일>` 을 돌리고, 경고를 그대로 리더에게 보내 사용자에게 보이게 한다.
- [ ] **Step 7: 넘긴다.** 전체 테스트 · qg 리뷰 · PR 은 리더가 한다. 보고에 두 가지를 적는다: 판을 올릴 플러그인은 둘(quality-gates · spec-distill)이다 · 실제 실행으로 볼 것은 trivia 실행의 판정 줄과 기본 범위의 알림이다.

## PR 2 의 몫

이 계획은 PR 1 만 다룬다. PR 2 의 계획은 PR 1 이 머지된 뒤 새 담당자가 쓴다.

| AC | 이 PR 에서 | PR 2 에서 |
|---|---|---|
| AC1–AC8 | 전부(AC1 과제 13 · AC2 과제 2 · 9 · AC3 과제 8 · AC4 과제 3 · AC5 과제 6 · 10 · AC6 과제 4 · 5 · 8 · 11 · 12 · AC7 과제 14 · AC8 과제 15) | — |
| AC9 | 없음 — 원칙 번호와 절 번호를 걷는 것은 글 정리다. 이 PR 에서 고치는 문단에 새 번호를 더하지만 않는다 | 전부 |
| AC10 | 없음 — PR 2 에서 고치는 테스트의 기준이다 | 전부 |
| AC11 | 지운 파일과 줄어든 테스트가 없다는 것(과제 15 Step 3) | 지우는 것마다 부르는 곳 · 승인 · `docs/removed-tests.md` |
| AC12 | PR 1 인 행의 끝난 자리(과제 15 Step 2) | 나머지 행 |
