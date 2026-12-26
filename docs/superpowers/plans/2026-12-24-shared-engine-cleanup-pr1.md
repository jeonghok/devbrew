# 공용 엔진과 전체 테스트 실행기 정비 PR 1(동작) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 공용 문서 리뷰 엔진 · codex 감지와 분류 · 전체 테스트 실행기 · 작은 도구 셋이 틀린 결과를 내던 자리 17건을 고친다.

**Architecture:** 있는 파일 안에서 고친다. 새 장치는 없고, 새로 두는 것은 코드 블록 판별 함수 하나(`fence_scan`), 실행기의 셸 함수 하나(`has_py_tests`), 테스트 파일 하나다. #527 을 기다리는 codex 분류 · 사유는 맨 뒤 두 과제로 떼어, 늦으면 PR 2 로 옮긴다.

**Tech Stack:** Python 3.9 표준 라이브러리, bash 3.2(macOS), unittest, 레포의 셸 테스트(`shared/tests/assert.sh`).

**Spec:** `docs/superpowers/specs/2026-12-24-shared-engine-cleanup-design.md` — 「PR 1 — 동작」 절. 고칠 행은 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/shared-engine-result.md` 에서 「어디서」 가 `PR 1` 인 17건이다. 실행하는 쪽은 이 계획과 설계문서를 함께 읽는다.

**실제로 한 것(2026-12-25):** 고친 발견은 14건이다. 과제 6 은 하지 않았고(화면 글 로드맵 E7 이 그 폴더를 지운다), 과제 9 · 10 은 #527 을 기다려 둘째 PR 로 옮겼다. 과제 3 의 `export LC_ALL=C` 는 사용자 결정(2026-12-25)으로 정렬만 `C` 로 두고 글자는 UTF-8 로 읽게 바꿨다. 아래의 17건은 계획할 때의 수다.

## Global Constraints

- **#525 가 `origin/main` 에 들어온 뒤에 시작한다.** Task 1 이 확인한다.
- 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md`, 테스트를 쓰거나 고치기 전에 `docs/testing.md` 를 읽는다.
- `plugin.json` 의 판은 올리지 않는다. 두 플러그인 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 테스트를 지우거나 합치거나 줄이지 않는다. 그럴 일이 생기면 멈추고 리더에게 묻는다. 이 계획이 정한 기대값 고침은 여기에 들지 않는다.
- 설계문서와 처분표의 결정을 바꾸지 않는다. 코드가 설계와 다르면 멈추고 알린다.
- 이 PR 에서 하지 않는 것: 남은 시험용 폴더 지우기(AC11) · 이슈 처분 · 머지(리더와 사용자), 주석과 옛 글 · 안 쓰는 코드 · 잠금 보기(PR 2).
- 화면 글 지시나 고정 문구를 확인하는 테스트를 새로 더하지 않는다. 아래 테스트가 보는 글은 모두 스크립트의 실패 · 경고 줄이다.
- `TMPDIR` 은 레포 밖의 폴더로 준다. 레포 안이면 테스트 몇 칸이 거짓으로 실패한다. 공유 임시 폴더를 글롭으로 지우지 않는다.
- 이 worktree 밖의 git 은 건드리지 않는다. `git stash` 를 쓰지 않고 HEAD 를 뒤로 옮기지 않는다. 복합 셸 명령은 스크립트 파일로 돌린다.
- 커밋은 pathspec 으로, Conventional Commits 의 설명은 한국어로, 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄. push 하지 않는다.
- bash 에서 변수 바로 뒤에 한글이나 `」` 가 오면 `${v}` 로 쓴다(bash 3.2 가 글자를 깨뜨린다). `plugins/**/*.py` · `shared/**/*.py` 의 파일 읽기 · 쓰기에는 `encoding=` 을 적는다.
- **과제 안에서는 그 과제가 든 테스트만 돌린다.** 서로 무관한 테스트는 네 개까지 함께 돌린다. 전체 스위트는 머지 전에 리더가 한 번 돌린다. 꼭 돌려야 하면 이 줄로만 돌리고, 못 잡으면 주인과 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <이름> --wait 1800 -- bash -c '<스위트 명령>'`

## Review Focus

설계가 따로 말하지 않았지만 쓰는 사람이 만날 입력이다. 줄마다 그 코드를 가진 과제에 테스트를 더했다.

1. **한 줄에서 여닫는 백틱**(보기: `` ```코드``` ``) — 코드 블록을 열지 않는다. 닫는 규칙을 엄격하게 바꾸면 이 줄이 문서 끝까지 삼킬 수 있다(Task 2 의 `inline`).
2. **파이썬 테스트가 하위 패키지에만 있는 `tests` 폴더** — 지금처럼 돈다. 말없이 빠지면 안 된다(Task 3 의 `test_python_tests_only_in_subpackage_still_run`).
3. **`CODEX_HOME` 이 빈 문자열** — 없는 것과 같게 본다(Task 4).
4. **빈 줄이 섞인 실패 목록** — 알리는 줄 번호가 파일을 열었을 때의 줄 번호와 같다(Task 3 의 `test_bad_line_reported_by_number_not_text`).
5. **서버에 적힌 작업 폴더 뿌리가 절대경로가 아니다** — `--on` 도 같은 사유로 실패하고, `list` 는 목록을 내면서 뿌리만 모른다고 한다(Task 5).

---

## 과제와 파일

| 과제 | 고치는 파일 | AC |
|---|---|---|
| 1 다시 확인 | 없음(합치기만) | — |
| 2 코드 블록 | `docreview_state.py` · `cases.sh` · `test_docreview_{state,anchor}.sh` | AC1 |
| 3 실행기 | `run-all.sh` · `tools/suite/test_suite_{leftovers,only_failed,timing}.py` | AC5 · AC6 |
| 4 codex 로그인 | `detect_codex.sh` · 두 `test_detect_codex.sh` | AC4 |
| 5 작업 폴더 뿌리 | `workspace.py` · `test_workspace.py` | AC8 |
| 6 토큰 경계 도구 | `token_boundary.py` · 새 테스트 · 그 README | AC9 |
| 7 시험용 폴더와 가짜 codex | `ledger_sweep.py` · `test_ledger_sweep.py` · 테스트 넷 · `test_docreview_codex.sh` | AC10 |
| 8 CHANGELOG | 두 `CHANGELOG.md` | — |
| 9 codex 분류(#527 뒤) | `codex_findings_to_yaml.py` · `test_codex_exit_meta.sh` | AC3 |
| 10 codex 사유(#527 뒤) | `docreview_route.py` · `cases.sh` · `test_docreview_route.sh` · 두 `SKILL.md` · 두 `CHANGELOG.md` | AC2 |
| 11 끝난 행 확인 | 처분표의 「어디서」 칸 | AC12 · AC13 의 이 PR 몫 |

- Task 2–7 은 고치는 파일이 서로 겹치지 않고 앞 과제의 결과를 쓰지도 않는다. 차례를 바꿔도 된다.
- 겹치는 것: `cases.sh` 는 2 와 10, 두 `CHANGELOG.md` 는 8 과 10. 그래서 10 은 둘 뒤에 한다.

### 이 PR 이 맡지 않는 AC

| AC | 어디서 | 까닭 |
|---|---|---|
| AC7 · AC14 | PR 2 | 설계가 잠금 보기의 글과 원칙 번호 걷기를 PR 2 에 두었다 |
| AC11 | PR 1 머지 뒤, 리더와 사용자 | 사용자가 목록을 보고 승인한 뒤 한 번 지우는 일이다 |
| AC12 | 이 PR 은 `PR 1` 행 17건만 | 나머지 행은 PR 2 가 채운다 |
| AC13 | 이 PR 은 「지운 것이 없다」 만 확인 | 함수 · 파일 · 옵션 · 테스트를 지우는 일은 모두 PR 2 다 |

---

### Task 1: 다시 확인하고 main 을 합친다

**Files:** 고치지 않는다.

- [ ] **Step 1: #525 를 확인한다**

Run: `git fetch origin && gh pr view 525 --json state,mergeCommit -q '.state + " " + (.mergeCommit.oid // "")'`
Expected: `MERGED <커밋>` 이고 `git merge-base --is-ancestor <커밋> origin/main` 이 0. 아니면 **멈추고** 리더에게 알린다.

- [ ] **Step 2: `git merge origin/main` 으로 합친다**

충돌이 나면 어느 파일인지 적고, PR 1 이 고칠 파일이면 멈추고 알린다.

- [ ] **Step 3: 근거 자리가 그대로인지 본다**

| 파일 | 그대로여야 하는 것 |
|---|---|
| `shared/docreview/scripts/docreview_state.py` | `parse_sections` 가 `tok = fm.group(1)[0]` 로 글자만 견준다 · `_section_span` 에 코드 블록 판별이 없다 |
| `shared/docreview/scripts/docreview_route.py` | `degrade["codex_reason"] = stale or str(meta.get("reason") or "yaml_missing_or_broken")` |
| `shared/codex/codex_findings_to_yaml.py` | `STDERR_KINDS` 의 `auth` 줄 끝이 `credentials?\|expired)\b` |
| `shared/codex/detect_codex.sh` | `"${HOME:-/nonexistent}/.codex/auth.json"` |
| `tools/suite/run-all.sh` | `LC_ALL` 없음 · `chmod -R u+rwx --` 두 곳 · `only_drop … "$o_bad"` |
| `shared/workspace/workspace.py` | `get_root` 가 `if value: return OK, value, ""` |
| `tools/plain-language/token_boundary.py` | `git("show", …)` 를 파일마다 그냥 부른다 |
| `plugins/spec-distill/scripts/ledger_sweep.py` | `" · ".join(unread)` |
| `shared/tests/test_docreview_codex.sh` | `mkdir -p "$TMPD/binstub"` 와 `ln -sf` 뒤에 `\|\| exit 1` 이 없다 |

줄 번호만 옮겨졌으면 이어 간다. 코드가 달라졌으면 멈추고 무엇이 다른지 알린다.

---

### Task 2: 코드 블록 안의 `#` 줄을 제목으로 읽지 않는다 (AC1)

**Files:**
- Modify: `shared/docreview/scripts/docreview_state.py`(`parse_sections` · `_section_span`)
- Test: `shared/tests/fixtures/docreview/cases.sh`, `shared/tests/test_docreview_state.sh`, `shared/tests/test_docreview_anchor.sh`

**Interfaces:**
- Produces: `fence_scan(lines: list[str]) -> tuple[set[int], int | None]` — 닫힌 블록의 줄 번호(여닫는 줄 포함)와, 끝까지 닫히지 않은 블록을 연 줄 번호. `cases.sh` 의 `fence_doc <이름>`.
- `FENCE_RE` 는 `docreview_anchor.py` 가 가져다 쓰므로 그대로 둔다. `_section_span` 의 서명도 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`cases.sh` 의 `case_AC38_human_decision_by_hand_still_frozen` 앞에:

```bash
fence_doc() {   # fence_doc <이름> — 코드 블록이 든 시험용 문서를 stdout 에
  case "$1" in
    comment) printf '# D\n\n## 결정 기록\n\n- 앞 줄\n\n```bash\n# 주석\necho x\n```\n\n## 뒤 절\n\n뒤\n' ;;
    nested) printf '# D\n\n## 결정 기록\n\n````md\n```bash\n# 예시 제목\n```\n## 예시 절\n````\n\n## 뒤 절\n\n뒤\n' ;;
    closed-only) printf '# D\n\n```md\n## 결정 기록\n\n- 예시\n```\n\n## 뒤 절\n\n뒤\n' ;;
    unclosed) printf '# D\n\n```bash\necho x\n\n## 결정 기록\n\n- 앞 줄\n\n## 뒤 절\n\n뒤\n' ;;
    unclosed-in) printf '# D\n\n## 결정 기록\n\n```bash\necho x\n\n## 뒤 절\n\n뒤\n' ;;
    inline) printf '# D\n\n```한 줄 코드```\n\n## 결정 기록\n\n- 앞 줄\n\n## 뒤 절\n\n뒤\n' ;;
  esac
}
```

- `case_fence_log_decision` — `mktemp` 폴더에 `fence_doc` 을 쓰고 `docreview_state.py init --profile "$PROF_SD/design-doc.md"` 뒤 `log_dec` 로 결정 줄을 넣는다.
  - `comment` · `nested`(한 번): 넣은 줄이 마지막 백틱 줄보다 뒤이고 `## 뒤 절` 보다 앞이다.
  - `closed-only`(한 번): `grep -cxF '## 결정 기록'` 이 2(예시 하나 · 진짜 하나)이고, 문서의 마지막 세 줄이 `## 결정 기록` · 빈 줄 · 넣은 줄이다.
  - `unclosed` · `unclosed-in` · `inline`(두 번): `## 결정 기록` 이 1개이고, 두 줄이 넣은 차례대로 `## 뒤 절` 보다 앞이다.
- `case_anchor_fence_kinds` — `docreview_anchor.py snapshot` 의 `sections[].anchor`.
  - `nested` · `inline` 은 `#d,#결정-기록,#뒤-절`.
  - `~~~\n# a\n```\n# b\n~~~\n# 진짜\n` 은 `#__preamble__,#진짜`.

앞의 것은 `test_docreview_state.sh` 의 `case_AC38_human_decision_by_hand_still_frozen` 앞에, 뒤의 것은 `test_docreview_anchor.sh` 의 `case_T44_headingless` 앞에 이름을 더한다.

- [ ] **Step 2: 실패를 본다**

`test_docreview_state.sh` 는 케이스가 145개라 몇 분 걸린다. 새 케이스만 볼 때는 레포 밖의 스크립트로 돌린다:

```bash
# case-run.sh <케이스…> — 레포 뿌리에서 돌린다
REPO_ROOT="$PWD"; SCRIPTS="$PWD/plugins/spec-distill/scripts"
. shared/tests/assert.sh; . shared/tests/fixtures/docreview/cases.sh
r1_templates_on; for c in "$@"; do "$c"; done; finish
```

Run: `bash <자리>/case-run.sh case_fence_log_decision case_anchor_fence_kinds`
Expected: `✗` 다섯 — `comment` · `nested` 의 줄 자리, `closed-only`, 절 목록의 `nested` · `inline`. 닫히지 않은 블록과 물결 블록의 줄은 지금도 통과한다(바뀌지 않아야 하는 동작이다).

- [ ] **Step 3: `fence_scan` 을 만들고 두 함수가 쓰게 한다**

```python
def fence_scan(lines) -> "tuple[set[int], int | None]":
    closed, tok, at = set(), "", None
    for i in range(_after_frontmatter(lines), len(lines)):
        m = FENCE_RE.match(lines[i])
        if not m:
            continue
        run, rest = m.group(1), lines[i][m.end():]
        if at is None:
            if run[0] == "~" or "`" not in rest:
                tok, at = run, i
        elif run[0] == tok[0] and len(run) >= len(tok) and not rest.strip():
            closed.update(range(at, i + 1))
            at = None
    return closed, at
```

- `parse_sections`: 닫힌 블록의 줄을 건너뛰고, 닫히지 않은 블록을 연 줄에서 멈춘다.
- `_section_span`: 찾는 제목은 닫힌 블록 밖의 첫 줄이다(지금처럼 문서의 모든 줄에서 찾는다). 끝을 찾을 때 닫힌 블록의 줄은 제목으로 세지 않고, 닫히지 않은 블록 안의 제목 줄은 지금처럼 센다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 의 명령, 이어서 `shared/tests/` 의 `test_docreview_{state,anchor,golden,mutations,advice,route}.sh`
Expected: 모두 0. `golden` 이 그대로인 것이 「코드 블록 없는 문서의 절과 해시는 같다」 의 확인이다. golden 을 다시 뽑지 않는다. `state` · `mutations` 는 다른 일이 함께 도는 기계에서 10분을 넘을 수 있으니 배경으로 돌리고 끝까지 기다린다.

- [ ] **Step 5: 커밋한다** — `fix(docreview): 코드 블록 안의 # 줄을 제목으로 읽지 않는다`

---

### Task 3: 전체 테스트 실행기 (AC5 · AC6)

**Files:**
- Modify: `tools/suite/run-all.sh`
- Test: `tools/suite/test_suite_leftovers.py`, `tools/suite/test_suite_only_failed.py`, `tools/suite/test_suite_timing.py`

**Interfaces:**
- Produces: 셸 함수 `has_py_tests <폴더>`. `only_present` 의 `py` 갈래와 파이썬 반복문 둘이 함께 쓴다.
- 새 줄은 `FAILED <대상>: <글>` 꼴을 지킨다. `merge_check.py` 가 이 꼴을 읽는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_suite_leftovers.py` 의 `LeftoverTests` 에:

```python
    def test_unreadable_target_tmpdir_fails(self):
        repo = self.make_repo({
            "shared/tests/test_gone.sh": 'rm -rf "${TMPDIR%/}"\n',
            "shared/tests/test_lock.sh": 'touch "$TMPDIR/x"; chmod 000 "${TMPDIR%/}"\n',
        })
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "".join(
            "FAILED shared/tests/%s: 대상 임시 폴더를 읽지 못했다(지웠거나 잠갔다)\n" % n
            for n in ("test_gone.sh", "test_lock.sh"))))
        self.assertEqual(self.outer_target_dirs(), [])

    def test_no_targets_fails_full_run_only(self):
        only = os.path.join(self.tmp, "only.txt")
        with open(only, "w", encoding="utf-8") as fh:
            fh.write("shared/tests/test_gone.sh: x\n")
        for files in ({}, {"plugins/p/tests/readme.txt": "x\n", "shared/tests/readme.txt": "x\n"}):
            repo = self.make_repo(files)
            rc, out, err = self.run_all(repo)
            self.assertEqual((rc, out), (1, "FAILED tools/suite/run-all.sh: 돌릴 테스트를 하나도 찾지 못했다\n"))
            rc, out, err = self.run_all(repo, {"SUITE_ONLY_FAILED_FILE": only})
            self.assertEqual((rc, out), (0, ""))

    def test_python_tests_only_in_subpackage_still_run(self):
        repo = self.make_repo({
            "plugins/p/tests/sub/__init__.py": "",
            "plugins/p/tests/sub/test_deep.py":
                "import unittest\n\n\nclass D(unittest.TestCase):\n    def test_1(self): self.fail('deep')\n",
        })
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out.count("FAILED plugins/p/tests")), (1, 1), out)

    def test_korean_awk_same_in_utf8_locale(self):
        repo = self.make_repo({"shared/tests/test_awk.sh":
                               'n="$(printf "## 가나\\n## 다라\\n" | awk \'$0 == "## 가나"\' | wc -l | tr -d " ")"\n'
                               '[ "$n" = 1 ] || { echo "  ✗ awk $n"; exit 1; }\n'})
        rc, out, err = self.run_all(repo, {"LC_ALL": "en_US.UTF-8"})
        self.assertEqual((rc, out), (0, ""))
```

`test_suite_only_failed.py` 의 `OnlyFailedTests` 에:

```python
    def test_bad_line_reported_by_number_not_text(self):
        only = self.list_file("shared/tests/test_pass.sh: x\n\nsecret-looking text\n")
        rc, out, err, ran = self.run_listed(self.make_repo(BASE), only)
        self.assertEqual(err, DROPPED % ("대상 경로 꼴이 아닌 줄이 있다", "3번째 줄"))
        self.assertNotIn("secret-looking", err + out)
```

- [ ] **Step 2: 실패를 본다**

Run: `cd tools/suite && python3 -m unittest test_suite_leftovers.LeftoverTests test_suite_only_failed.OnlyFailedTests.test_bad_line_reported_by_number_not_text`
Expected: 새 테스트 가운데 넷이 FAIL(`awk 2`, 종료 코드 0, 원문이 실림). 하위 패키지 테스트는 지금도 통과한다 — 바뀌지 않아야 하는 동작이다.

- [ ] **Step 3: `run-all.sh` 를 고친다**

- `set -u` 다음 줄에 `export LC_ALL=C`.
- `chmod -R u+rwx --` 두 곳에서 `--` 를 뺀다(`rm … --` 는 둔다).
- `has_py_tests()`: 폴더가 있고 `find "$1" -name 'test_*.py' -not -path '*/fixtures/*' -not -path '*/spike/*'` 가 한 줄이라도 내면 참. `tools/*` 를 따로 가르던 갈래는 이것으로 합친다.
- `tmp_close`: `ls -Aq -- "$TD"` 의 결과를 변수에 받아, 실패하면 Step 1 의 `FAILED` 줄을 낸다. 성공하면 지금처럼 개수와 앞의 셋을 낸다.
- 실패 목록 읽기: 빈 줄까지 세는 줄 번호를 두고, 잘못된 줄은 `${o_no}번째 줄` 로 알린다.
- 대상을 돌 때마다(`tmp_open` 네 곳) 표시를 남기고, 블록 끝에서 `ONLY_ON` 이 비었고 돈 대상이 없으면 Step 1 의 `FAILED` 줄을 낸다. 목록을 버리고 전부 도는 때는 `ONLY_ON` 이 비므로 전체 실행으로 친다.

- [ ] **Step 4: 바뀐 동작에 맞춰 있는 기대값을 고친다**

두 테스트의 시험용 레포에서 `shared/tests` 는 셸 테스트뿐이라 더는 파이썬 대상이 아니다.

| 파일 | 고칠 기대값 |
|---|---|
| `test_suite_only_failed.py` | `ALL_TARGETS` 는 `2 + 2` · 잘못된 줄의 원문을 기대하던 단언 셋은 `1번째 줄` · `shared/tests: …` 줄만 든 목록은 `PARTIAL % 0` 과 `[]` |
| `test_suite_timing.py` | 대상 수 `3 + 3 + NODE` 는 `3 + 2 + NODE` · `["py"] * 3` 은 `* 2` · `check_stamp_unavailable` 의 `2 + 2` 는 `1 + 2` · `[line] * 3` 은 `* 2` · `test_only_end_line_write_fails_still_notes_once` 의 `if n == 6` 은 `5`(대상이 하나 줄어 마지막 시각 기록이 다섯째다) |

- [ ] **Step 5: 통과를 본다**

Run: `python3 tools/suite/test_suite_leftovers.py`, `… test_suite_only_failed.py`, `… test_suite_timing.py`, `bash shared/tests/test_shell_tests_executable.sh`(실행기의 `find` 명령을 뽑아 쓴다)
Expected: 모두 0. 뒤의 둘은 몇 분 걸리니 함께 돌린다.

- [ ] **Step 6: 커밋한다** — `fix(suite): 돌지 않은 전체 실행과 읽지 못한 임시 폴더를 실패로 낸다`

---

### Task 4: codex 로그인 확인이 `CODEX_HOME` 을 본다 (AC4)

**Files:**
- Modify: `shared/codex/detect_codex.sh:79`
- Test: `plugins/quality-gates/tests/test_detect_codex.sh`, `plugins/spec-distill/tests/test_detect_codex.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 두 파일의 `finish` 앞에 같은 케이스를 더한다. 로그인 파일은 빈 `auth.json` 이면 된다. `env -i PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin"` 로 돌린다.

| `CODEX_HOME` | `HOME` | 기대(모두 종료 코드 0) |
|---|---|---|
| 로그인 파일 있음 | 로그인 파일 없음 | `codex_available: true` |
| 빈 폴더 | 로그인 파일 있음 | `skip_reason: auth_missing` |
| 빈 문자열 | 로그인 파일 있음 | `codex_available: true` |
| 없음 | 로그인 파일 있음 | `codex_available: true` |
| 없음 | 없음 | `skip_reason: auth_missing` |

지금 있는 「auth missing」 케이스(`CODEX_API_KEY= OPENAI_API_KEY= HOME=…`)에는 `CODEX_HOME=` 를 더한다. 없으면 개발자 셸의 값이 새어 든다.

- [ ] **Step 2: 실패를 본다** — 두 파일을 돌린다. Expected: 첫 두 줄이 `✗`. 나머지는 지금도 통과한다.
- [ ] **Step 3: 고친다** — 79행의 경로를 `"${CODEX_HOME:-${HOME:-/nonexistent}/.codex}/auth.json"` 으로. 15–17행의 주석은 PR 2 가 고치니 두되, 이 줄 때문에 틀린 말이 되는 문장이 있으면 그것만 고친다.
- [ ] **Step 4: 통과를 본다** — 두 파일과 `plugins/quality-gates/tests/test_codex_copies_agree.sh` · `test_codex_gate_observation.sh`. Expected: 모두 0.
- [ ] **Step 5: 커밋한다** — `fix(codex): 로그인 확인이 CODEX_HOME 을 본다`

---

### Task 5: 절대경로가 아닌 작업 폴더 뿌리를 거절한다 (AC8)

**Files:**
- Modify: `shared/workspace/workspace.py`(`get_root`)
- Test: `shared/tests/test_workspace.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `RootTests` 에:

```python
    def test_root_not_absolute_is_rc4_with_value(self):
        for value in ("~/ws", "ws"):
            self.git_global("devbrew.workspaceRoot", value)
            self.server_set("devbrew.workspaceRoot", value)
            for args in (("root",), ("root", "--on", "box"), ("repo-path", "devbrew")):
                rc, out, err = self.cli(*args)
                self.assertEqual((rc, out), (4, ""), (value, args))
                self.assertIn("절대경로가 아니다: " + value, err)
            rc, out, _ = self.cli("list", "--json")
            root = json.loads(out)["root"]
            self.assertEqual((rc, root["state"]), (0, "unknown"))
            self.assertIn("절대경로가 아니다: " + value, root["reason"])
```

- [ ] **Step 2: 실패를 본다** — `python3 shared/tests/test_workspace.py RootTests`. Expected: `(0, '~/ws\n') != (4, '')`.
- [ ] **Step 3: 고친다** — `get_root` 에서 값이 `/` 로 시작하지 않으면 `FAILED, None, "절대경로가 아니다: <값> — set-root 로 다시 적는다"` 를 돌려준다. 부르는 곳은 고치지 않는다 — 지금의 실패 갈래가 그대로 받는다. `~` 를 풀어 주지 않는다.
- [ ] **Step 4: 통과를 본다** — `python3 shared/tests/test_workspace.py`, `bash plugins/spec-distill/tests/test_workspace_invariance.sh`. Expected: 모두 0.
- [ ] **Step 5: 커밋한다** — `fix(workspace): 절대경로가 아닌 작업 폴더 뿌리를 사유와 함께 거절한다`

---

### Task 6: 기준 커밋에 없는 SKILL.md 가 있어도 끝까지 잰다 (AC9)

**Files:**
- Modify: `tools/plain-language/token_boundary.py`, `tools/plain-language/README.md`(끝의 테스트 명령에 모듈 이름)
- Create: `tools/plain-language/test_token_boundary.py`(지금 이 도구의 테스트가 없다 — PR 본문에 이유를 적는다)

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `NewSkillTests.test_skill_missing_in_base_is_reported_and_rest_measured`. 임시 레포에 `plugins/p/skills/b-old/SKILL.md`(내용 `## 절`)를 커밋하고, `a-new/SKILL.md` 는 `git add` 만 한 뒤 `--base HEAD` 로 돌린다.

```python
        self.assertEqual((p.returncode, p.stderr), (0, ""))
        self.assertEqual(p.stdout.splitlines(), [
            "plugins/p/skills/a-new/SKILL.md 기준에 없음 — 견주지 않는다",
            "plugins/p/skills/b-old/SKILL.md [cons] 파일 전체가 5000토큰 미만 — 밀린 절 없음",
            "plugins/p/skills/b-old/SKILL.md [cent] 파일 전체가 5000토큰 미만 — 밀린 절 없음"])
        self.assertNotEqual(run(sys.executable, TOOL, "--base", "no-such-rev").returncode, 0)
```

- [ ] **Step 2: 실패를 본다** — `python3 tools/plain-language/test_token_boundary.py`. Expected: 종료 코드 1 과 Traceback 때문에 FAIL.
- [ ] **Step 3: 고친다** — 반복 전에 `git ls-tree -r --name-only <base>` 로 기준의 파일 목록을 한 번 읽고, 없는 파일은 위 줄을 내고 넘어간다. `git show` 의 실패를 삼키지 않는다 — 틀린 기준 커밋은 지금처럼 크게 실패해야 한다.
- [ ] **Step 4: 통과를 본다** — README 의 테스트 명령을 그대로 돌린다. Expected: `OK`.
- [ ] **Step 5: 커밋한다** — `fix(plain-language): 기준에 없는 SKILL.md 를 적고 나머지를 잰다`

---

### Task 7: 시험용 폴더를 남기지 않고, 가짜 codex 를 못 만들면 멈춘다 (AC10)

**Files:**
- Modify: `plugins/spec-distill/scripts/ledger_sweep.py`(`emit`)
- Test: `plugins/spec-distill/tests/test_ledger_sweep.py`
- Modify(테스트의 준비 부분만): `plugins/spec-distill/tests/` 의 `test_reviewing_brief_residue.sh` · `test_reviewing_spec_residue.sh` · `test_dispatch_profile_inline.sh` · `test_ledger_root.sh`, 그리고 `shared/tests/test_docreview_codex.sh:50-54`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `LedgerRootTest` 에:

```python
    def test_unreadable_ledgers_named_up_to_three(self):
        ds = [self.root / ".docreview" / ("x%d-0000000000000000" % i) for i in range(5)]
        for n, tail in ((3, ""), (5, " 외 2개")):
            for d in ds[:n]:
                d.mkdir(parents=True, exist_ok=True)
            _, out, _ = self.sweep()
            self.assertIn("읽지 못한 원장 %d개 남김 — %s%s\n" % (n, " · ".join(map(str, ds[:3])), tail), out)
```

- [ ] **Step 2: 실패를 본다** — `python3 plugins/spec-distill/tests/test_ledger_sweep.py -k named_up_to_three`. Expected: FAIL.
- [ ] **Step 3: `emit` 을 고친다** — 넷 이상이면 앞의 셋 뒤에 ` 외 <나머지 수>개`. 셋 이하의 글은 그대로다.
- [ ] **Step 4: 폴더가 새는 것을 먼저 본다** — **실제 리뷰 기록 폴더를 더럽히지 않게 버릴 바깥 레포에서 돌린다.** 레포 밖 임시 폴더에 테스트마다 `git init <바깥>` 을 하나씩 만들고 `TMPDIR=<바깥>/tmp bash plugins/spec-distill/tests/<테스트>` 를 돌린 뒤 `ls <바깥>/.claude/spec-distill/.docreview | wc -l` 을 센다. 네 테스트는 서로 무관하니 함께 돌린다. Expected: 고치기 전에는 1개 이상(2026-12-24 사본에서 `test_ledger_root.sh` 1 · `test_reviewing_spec_residue.sh` 3 · `test_dispatch_profile_inline.sh` 11 · `test_reviewing_brief_residue.sh` 4 — `test_dispatch_profile_inline.sh` 말고 셋은 이 자리에서 단언도 실패한다). 고치면 함께 없어진다.
- [ ] **Step 5: 네 테스트의 첫 `mktemp` 앞에 넣는다**

```bash
# 임시 폴더가 git 레포 안이면 그 바깥 레포의 리뷰 기록 폴더에 시험용 폴더가 남는다 — 그때는 /tmp 를 쓴다.
if git -C "${TMPDIR:-/tmp}" rev-parse --git-dir >/dev/null 2>&1; then TMPDIR=/tmp; fi
```

`shared/tests/assert.sh` 는 고치지 않는다(#528 과 겹친다).

- [ ] **Step 6: `test_docreview_codex.sh` 의 준비를 고친다** — `trap` 을 `mktemp` 바로 뒤로 옮기고, `mkdir -p` 와 `ln -sf` 뒤에 `|| exit 1`, 그다음 `[ -x "$TMPD/binstub/codex" ]` 가 아니면 사유를 stderr 에 내고 `exit 1`(끊긴 링크도 `ln` 은 0 이다).
- [ ] **Step 7: 통과를 본다**
  - Step 4 를 다시 돌린다. Expected: 네 테스트 모두 0, 바깥 레포에 남은 폴더 0개. 수를 PR 본문에 적는다.
  - `test_ledger_sweep.py`, `test_docreview_codex.sh`, `python3 tools/suite/test_mktemp_template.py`. Expected: 모두 0.
  - `test_docreview_codex.sh` 의 사본에서 스텁 이름을 틀리게 바꿔 한 번 돌린다. Expected: 종료 코드 1 이고 단언이 하나도 돌지 않는다(실제 codex 를 부르지 않는다). 사본은 지운다.
- [ ] **Step 8: 커밋한다** — `fix(spec-distill): 읽지 못한 원장은 셋까지만 적는다` 와 `test: 바깥 레포에 시험용 폴더를 남기지 않는다` 둘로.

---

### Task 8: CHANGELOG

**Files:** `plugins/quality-gates/CHANGELOG.md`, `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: `## [Unreleased]` 의 `### Fixed` 에 적는다** — 절이 없으면 #525 가 정한 꼴로 만든다. 다른 PR 이 적은 줄은 건드리지 않는다.

| 줄 | quality-gates | spec-distill |
|---|---|---|
| 문서 리뷰가 코드 블록 안의 `#` 줄을 제목으로 읽지 않는다. 도는 리뷰의 문서에 네 백틱 블록이 있으면 「허가 없이 바뀜」 이 한 번 뜰 수 있고 「고친 대로 둠」 으로 닫는다 | ○ | ○ |
| codex 로그인 확인이 `CODEX_HOME` 을 본다 | ○ | ○ |
| 작업 폴더 뿌리가 절대경로가 아니면 사유와 함께 실패한다 | ○ | ○ |
| 읽지 못한 원장은 개수와 앞의 셋만 나온다 | | ○ |

`tools/` 와 테스트는 설치본에 없으니 적지 않는다.

- [ ] **Step 2: 확인하고 커밋한다** — `git diff origin/main --stat -- 'plugins/*/.claude-plugin/plugin.json'` 이 비어 있고, `bash shared/tests/test_changelog_integrity.sh` 가 0 이다. 커밋: `docs(changelog): 공용 엔진 고침을 적는다`

---

### #527 을 확인한다 — Task 9 · 10 을 하기 전에

`gh pr view 527 --json state` 가 `MERGED` 면 `git fetch origin && git merge origin/main` 뒤 Task 1 Step 3 의 표에서 해당 줄을 다시 보고 이어 간다. 아직 `OPEN` 이면 **Task 9 · 10 을 하지 않고** 리더에게 알린다. 그때는 처분표의 새-3 · 31-RC25 두 행과 AC2 · AC3 이 PR 2 로 간다.

### Task 9: 인증 실패 세 가지를 `auth` 로 나눈다 (AC3)

**Files:**
- Modify: `shared/codex/codex_findings_to_yaml.py`(`STDERR_KINDS` 의 `auth` 줄)
- Test: `plugins/quality-gates/tests/test_codex_exit_meta.sh`(`KINDS=` 단언 옆)

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `stderr_kind()` 를 불러 견준다.

| 입력 | 기대 |
|---|---|
| `openai.AuthenticationError: bad` · `error: unauthorized_client` · `code: token_expired` · `refresh_token_expired` | `auth` |
| `quota exceeded` · `You’ve hit your usage limit` | `quota` |

- [ ] **Step 2: 실패를 본다** — Expected: 앞의 넷이 `other` 라 `✗`.
- [ ] **Step 3: 낱말만 넓힌다** — `unauthori[sz]ed(?:_client)?`, `authentication(?:[_\s]?error)?`, `(?:\w*token_)?expired`. 표의 차례와 다른 줄은 두고, `\b` 도 그대로 둔다.
- [ ] **Step 4: 통과를 본다** — 이 파일과 `plugins/quality-gates/tests/test_findings_parser.sh`. Expected: 모두 0.
- [ ] **Step 5: 커밋한다** — `fix(codex): 밑줄이나 붙은 이름의 인증 오류를 auth 로 나눈다`

### Task 10: codex 실패 사유에 분류를 함께 싣는다 (AC2)

**Files:**
- Modify: `shared/docreview/scripts/docreview_route.py:406-409`
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(「codex 결과 판정」 2번), `plugins/quality-gates/skills/artifact-critique/SKILL.md`(런타임 실패 줄)
- Modify: 두 플러그인 `CHANGELOG.md`
- Test: `shared/tests/fixtures/docreview/cases.sh`, `shared/tests/test_docreview_route.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `case_codex_absent_reason_kind`. `codex-failed.yaml` 의 `meta` 에 `stderr_kind` 를 붙여 `prepare-recritic` 을 돌리고 `degrade.codex_reason` 을 본다. `test_docreview_route.sh` 의 `case_codex_predates_round_absent` 뒤에 이름을 더한다.

| `stderr_kind` | `codex_reason` |
|---|---|
| `quota` | `exit_nonzero · quota` |
| `unreadable` | `exit_nonzero · unreadable` |
| `other` · `none` · 칸 없음 | `exit_nonzero` |

- [ ] **Step 2: 실패를 본다** — Task 2 의 `case-run.sh` 로. Expected: 앞의 두 줄만 `✗`.
- [ ] **Step 3: `docreview_route.py` 를 고친다** — `stale` 이 아니고 `meta["stderr_kind"]` 가 있고 `other` · `none` 이 아니면 사유 뒤에 ` · <분류>` 를 붙인다. `source_failed` 사건도 같은 글을 싣는다.
- [ ] **Step 4: 두 SKILL.md 에 같은 규칙을 한 문장씩 더한다** — `stderr_kind` 가 있고 `other` · `none` 이 아니면 그 값도 사유 뒤에 싣는다(`exit_nonzero · quota`). quality-pipeline 은 `meta.stderr_kind`, artifact-critique 는 맨 위 칸 `stderr_kind` 다. 배너의 꼴은 바꾸지 않고, 글자를 확인하는 테스트도 더하지 않는다.
- [ ] **Step 5: 두 CHANGELOG 의 `### Fixed` 에 적는다** — codex 가 사용 한도 · 인증 오류로 실패하면 그 분류가 사유에 함께 보인다(Task 9 를 포함한다).
- [ ] **Step 6: 통과를 본다** — `shared/tests/test_docreview_route.sh` · `test_docreview_golden.sh`, `plugins/quality-gates/tests/` 의 `test_codex_result_banner.sh` · `test_critiquing_artifacts_skill.sh` · `test_skill_orchestration.sh` · `test_skill_codex_skip_prose.sh` · `test_codex_gate_observation.sh`. Expected: 모두 0.
- [ ] **Step 7: 커밋한다** — `fix(codex): 실패 사유에 사용 한도 같은 분류를 함께 싣는다`

---

### Task 11: 이 PR 의 행이 끝났고 지운 것이 없는지 본다 (AC12 · AC13 의 이 PR 몫)

Task 9 · 10 을 PR 2 로 옮겼어도 한다.

**Files:** `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/shared-engine-result.md`(「어디서」 칸만)

- [ ] **Step 1: 지운 것이 없는지 본다(AC13)**
  - `git diff --diff-filter=DR --name-status origin/main...HEAD` 가 비어 있다.
  - `git diff origin/main...HEAD | grep -E '^-[^-].*(def |\(\) *\{|add_argument)'` 에 나온 이름이 모두 `+` 쪽에도 있다.
  - 하나라도 어긋나면 멈추고 알린다.
- [ ] **Step 2: 17행이 끝났는지 본다(AC12)** — 처분표에서 「어디서」 가 `PR 1` 인 행마다 그 고침이 든 커밋을 찾아 보고에 적는다. 그 행이 가리킨 낡은 코드가 산 파일에 남지 않았는지 Task 1 Step 3 의 표로 다시 본다(이제는 모두 달라져 있어야 한다).
- [ ] **Step 3: PR 번호가 나오면 그 행들의 「어디서」 를 `PR #<번호>` 로 바꾸고 커밋한다** — Task 9 · 10 을 옮겼으면 새-3 · 31-RC25 는 `PR 2` 로 바꾼다. `docs(roadmap): E5 PR 1 행에 PR 번호를 적는다`

---

## 마지막 전체 리뷰와 PR

1. **전체 리뷰에 싣는 것**: 설계문서의 `## Acceptance Criteria` 목록. AC 마다 한 줄 `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐)로 받아 git 이 추적하지 않는 파일에 적는다. 설계문서 `## 있는 것 검토` 가 고른 것(고쳐서 함께 쓰는 코드 블록 판별 · 있는 `stderr_kind`)을 실제로 썼는지, AC13 의 「지운 함수 · 파일 · 옵션 · 테스트가 없다」 도 묻는다.
2. **미룸 표**: 미룸 · 빠짐과 리뷰가 뒤로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. AC7 · AC14 의 받는 곳은 PR 2, AC11 은 리더와 사용자다.
3. **검사**: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 사용자에게 보인다.
4. **PR 본문**: 새 테스트 파일을 둔 이유(Task 6), 고친 기대값 표(Task 3), 폴더가 새던 수와 고친 뒤의 수(Task 7).
5. push · PR 만들기 · qg · 전체 스위트 · 머지는 리더가 정한 때에 한다.

### 하위 agent 를 띄울 때

- 등급: superpowers 의 cheapest · fast, cheap 은 표준, standard · mid-tier 는 센, most capable 은 최상이다. 한 칸 위는 표준 → 센 → 최상. 가벼운 등급은 사람이 명시한 일에만 쓴다.
- 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 를 읽어 Agent 의 model · effort 에 싣는다. 못 읽으면 두 칸을 빼고 사유 줄을 보인다. 리더보다 높아 낮췄다는 줄이 나오면 낮춘 값을 쓰고 보인다.
- 등급을 옮겼을 때만 고른 등급과 이유를 한 줄 적는다. 리더 모델보다 높은 모델은 사용자가 말한 일에만 쓴다.
