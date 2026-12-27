# 전체 테스트를 클라우드 세션에 맡기기 — 첫 PR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 맥에서 통과하는 전체 테스트가 클라우드의 리눅스에서도 실패 없이 끝나고, 건너뛴 테스트가 이름으로 보이게 한 뒤, 걸린 시간과 사용량을 다시 잰다.

**Architecture:** 실행기(`tools/suite`)가 건너뜀을 모아 `SKIPPED` 줄과 끝의 `SUITE` 줄을 내고, 그 줄을 `SUITE_ONLY_FAILED_FILE` 목록으로도 받는다. 클라우드 환경은 설치 스크립트 하나와 안내 글 하나로 갖춘다. 그 환경에서 한 번 돌려 실패 목록을 받고, 고친 뒤 새 작업 폴더에서 다시 돌려 AC1 과 §3 의 값을 함께 얻는다.

**Tech Stack:** bash 3.2 · Python 3.9 이상 표준 라이브러리 · node --test · Claude Code `--cloud` · Ubuntu 24.04

**Spec:** `docs/superpowers/specs/2026-12-27-cloud-session-handoff-design.md` (§1 · §2 · §3, AC1~AC5)

둘째 PR(§4 · §5 · AC6 · AC7)은 다시 잰 값이 기준을 넘은 뒤 따로 계획한다. 설계문서 `### Deferred to plan` 표에서 §4 · §5 에 닿는 지적(b3f47deb · f65fb561 · 3c8de47c · c6fea743)도 그 계획의 몫이다.

## Global Constraints

- `FAILED <대상>: <이름>` 줄의 꼴과 전체 테스트의 종료 코드는 그대로다. 스위트 대조(`merge_check.py`)는 고치지 않는다.
- 건너뜀 줄은 `SKIPPED <파일>: <테스트 이름> — <까닭>` 이다. 테스트 이름이 있으면 반드시 싣고, 파일을 통째로 건너뛰어 이름이 없을 때만 `SKIPPED <파일>: <까닭>` 이다.
- 고칠 수 있는 실패를 건너뜀으로 바꾸지 않는다. 맥에만 있는 셸이나 도구를 직접 부르는 테스트만 리눅스에서 건너뜀으로 적는다.
- 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. 근본 해결이 이 설계의 범위를 넘으면 고치지 않고 멈춰 원인과 해결안을 보이고 묻는다. 하위 agent 에게 보내는 글에도 이 줄을 싣는다.
- 제품 코드가 리눅스에서 틀린 것이 나오면 고치고 PR 본문에 따로 적는다. 플러그인의 설치본이 바뀌면 그 플러그인의 `CHANGELOG.md` `## [Unreleased]` 에 적고, `plugin.json` 의 판은 고치지 않는다.
- 따로 과금되는 기능을 쓰지 않는다. 클라우드 세션은 구독 사용량을 쓴다.
- 맡기고 읽는 일을 하는 스크립트를 만들지 않는다. 안내 글로 한다.
- 구현 중에는 고친 파일에 닿는 테스트만 돌린다. 맥의 전체 테스트는 리더의 머지 전 스위트 대조 한 번이다.
- 레포 문서와 커밋 설명은 한국어다. 커밋은 경로를 적어서 한다.

**클라우드를 띄울 때마다 지킬 것** (Task 4 에서 한 번, Task 6 에서 한 번. 실패가 남으면 그만큼 더 띄운다)

1. 띄우기 전에 리더에게 알린다: 몇 번째인지, 구독 사용량을 쓴다는 것, 모든 로컬 브랜치가 함께 올라간다는 것.
2. 세션의 사건을 읽을 도구가 있는지 먼저 본다. `mcp__claude-code-remote__list_events` 를 찾고, 없으면 `RemoteTrigger` 의 `get_run_log` 에 세션 번호를 넣는 길을 본다. 이 계획을 쓴 세션에는 앞의 것이 보이지 않았고 뒤의 것은 시험하지 않았다. 둘 다 쓸 수 없으면 띄우지 않고 막힘으로 보고한다.
3. 추적하지 않는 파일과 커밋하지 않은 수정이 없는 폴더에서 `CCR_FORCE_BUNDLE=1 claude --cloud "<시킬 말>"` 로 띄운다. 폴더 신뢰나 업로드 확인 창이 뜨면 대신 답하지 않는다. 폴더 경로와 창의 글을 물음 파일에 적어 리더에게 돌려보낸다.
4. 읽은 `SUITE` 줄의 커밋이 맡긴 커밋과 같고 `FAILED` · `SKIPPED` 줄 수가 요약의 수와 같을 때만 결과로 쓴다. 업로드 한도는 100MB 이고 지금 git 객체 폴더가 91MB 다. 한도를 넘으면 이력 없는 사본이 올라가 커밋이 달라지므로 여기서 드러난다.

## Review Focus

- 건너뛴 까닭에 줄바꿈이 있다. 한 줄로 합쳐지고 줄 수와 요약의 수가 맞는다. Task 2 `test_reason_with_newline_stays_one_line`
- 동시에 돌다 실패해 다시 돈 파일이 건너뜀을 두 번 낸다. 한 번만 세어진다. Task 2 `test_retried_file_lists_its_skips_once`
- 테스트가 `SKIPPED` · `SUITE` 로 시작하는 글을 스스로 찍는다. 실행기의 줄로 새지 않는다. Task 2 `test_output_that_looks_like_our_lines_is_not_passed_on`
- 전체 테스트가 도중에 끊긴다. `SUITE` 줄이 없어 끝난 것으로 읽히지 않는다. Task 2 `test_stop_leaves_no_process` 에 확인을 더한다
- 목록에 폴더와 그 안의 파일이 함께 있다. 파일마다 한 번만 돈다. Task 3 `test_folder_and_file_in_the_list_run_once`

## 고칠 파일

| 파일 | 맡는 일 | Task |
|---|---|---|
| `tools/suite/run_unittest_dir.py` · `run_one.sh` · `run-all.sh` | 건너뜀 뽑기 · 모으기 · 요약 · 목록 | 2 · 3 |
| `tools/suite/test_suite_skipped.py`(새 파일) · `test_suite_timing.py` · `test_suite_parallel.py` · `test_suite_only_failed.py` | 위의 테스트 | 2 · 3 |
| 건너뜀을 저마다의 말로 찍는 셸 테스트(Task 2 표) | 표시를 한 꼴로 | 2 |
| `tools/cloud-env/setup.sh` · `tools/cloud-env/README.md`(새 파일) | 환경 준비와 안내 | 4 |
| 리눅스에서 실패하는 테스트 | 첫 실행의 목록에서 정한다 | 5 |

## 합치는 차례

2026-12-27 16시에 #574 · #583 · #584 · #587 은 모두 열려 있다. `merge-order` 목록의 순서는 #574 → #583 → #584 → #585 → #586 → #587 이다.

- 이 PR 은 그것들을 기다리지 않는다. Task 5 를 시작할 때와 클라우드에 다시 맡기기 직전에 `origin/main` 을 합쳐, 그때까지 머지된 것을 담고 고친다.
- 지금 정해진 고칠 파일 가운데 겹치는 것은 넷이다. `test_team_write.sh`(#574 · #583 · #584) · `test_compute_test_scope_candidates.sh`(#574) · `test_request_framing_open.sh`(#583) · `test_seed_provenance.sh`(#583 이 지운다. 먼저 머지되면 지운 채로 둔다). `test_team_write.sh` 에서 이 PR 이 고칠 873행은 세 PR 이 고친 자리와 떨어져 있다.
- #587 은 `merge_check.py` 를 고친다. 이 PR 은 그 파일을 고치지 않는다.
- PR 을 열면 리더가 `merge-order` 목록에 줄을 더한다.

---

### Task 1: 설계의 근거를 다시 확인

**Files:** 없음(읽기만 한다)

계획을 쓰면서 `06ea9ed46`(기본 브랜치 `38f9c843b` 를 담고 있다)에서 아래를 확인했다. 모두 설계와 같았다.

| 설계의 근거 | 확인한 자리 |
|---|---|
| 값 없이 선언한 변수를 읽는다 | `plugins/spec-distill/tests/test_team_write.sh:873` 의 `local b="" prev`, 874행이 읽는다. 4행이 `set -u` 다 |
| `stat -f` 를 먼저 부른다 | `plugins/quality-gates/tests/test_setup_qg.sh:46 · 49 · 296 · 325 · 331`, `test_worktree.sh:45`. 제품 코드에는 없다 |
| `gh` 가 `/usr/bin` 에 있으면 없는 PATH 가 안 된다 | `plugins/quality-gates/tests/test_publish_comment_sink.sh:89` 의 `NOGH_PATH` |
| 통과한 파일의 출력은 버려진다 | `tools/suite/run_one.sh` 의 `emit` |
| 파이썬은 목록을 폴더로만 받는다 | `tools/suite/run-all.sh` 의 `only_kind` |
| 대조는 목록 변수를 스스로 빼고, 환경 변수는 물려준다 | `plugins/spec-distill/scripts/merge_check.py:476` 의 `run_command` |

- [ ] **Step 1:** `git fetch origin && git diff --stat 38f9c843b origin/main -- tools/suite plugins/spec-distill/scripts/merge_check.py plugins/spec-distill/tests/test_team_write.sh plugins/quality-gates/tests/test_setup_qg.sh plugins/quality-gates/tests/test_worktree.sh plugins/quality-gates/tests/test_publish_comment_sink.sh` 를 돌린다. 비었으면 이 Task 는 끝이다. 비지 않았으면 표의 자리를 다시 읽고, 근거가 달라졌으면 멈춰 보고한다.

---

### Task 2: 건너뛴 테스트를 이름으로 낸다

**Files:**
- Modify: `tools/suite/run_unittest_dir.py` · `tools/suite/run_one.sh` · `tools/suite/run-all.sh`
- Modify: `tools/suite/test_suite_timing.py`(`RepoMixin.run_all`) · `tools/suite/test_suite_parallel.py`(`test_stop_leaves_no_process`)
- Modify: 아래 표의 셸 테스트
- Test: `tools/suite/test_suite_skipped.py`(새 파일)

**Interfaces:**
- Produces: 테스트가 찍는 건너뜀 표시는 셸과 파이썬 모두 `  SKIP: <이름> — <까닭>` 이다(파일을 통째로 건너뛰면 `  SKIP: <까닭>`).
- Produces: 실행기의 표준 출력은 `FAILED` 줄과 그 출력 → `SKIPPED` 줄(파일 차례) → `SUITE` 줄 하나다. `SUITE` 줄은 `SUITE 커밋 <전체 해시> · <uname -s> · 파일 <돌린 파일 수> · 실패 <FAILED 줄 수> · 건너뜀 <SKIPPED 줄 수>` 이고, 커밋이 없는 레포에서는 해시 자리에 `없음` 을 적는다.
- Produces: `RepoMixin.run_all` 은 지금처럼 `(rc, out, err)` 를 돌려준다. `out` 에서 `SKIPPED ` · `SUITE ` 로 시작하는 줄을 빼 `self.tail`(줄 목록)에 둔다. 기존 테스트의 기대값은 그대로 둔다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `RepoMixin.run_all` 을 위처럼 고치고 새 파일에 아래를 하나씩 쓴다. `setUp` 은 `OnlyFailedTests` 와 같다(`self.tmp` · `self.count`).

```python
def summary(n_files, failed, skipped, sha="없음"):
    return "SUITE 커밋 %s · %s · 파일 %d · 실패 %d · 건너뜀 %d" % (sha, os.uname().sysname, n_files, failed, skipped)

SKIP_SH = 'echo "  ✓ fine"\necho "  SKIP: case_a — no tool"\n'
SKIP_PY = ("import unittest\n\nclass T(unittest.TestCase):\n    @unittest.skip('no x')\n    def test_1(self): pass\n"
           "    def test_2(self): pass\n")
SKIP_NODE = ('import test from "node:test";\ntest("n1", {skip: "no n"}, () => {});\n'
             'test("n2", {skip: true}, () => {});\n')

def test_every_kind_is_listed_and_counted(self):
    repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH, "plugins/p/tests/test_u.py": SKIP_PY,
                           **({"plugins/p/tests/n.test.mjs": SKIP_NODE} if NODE else {})})
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "x"], cwd=repo, check=True)
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, universal_newlines=True).strip()
    self.assertEqual(self.run_all(repo), (0, "", ""))
    node = ["SKIPPED plugins/p/tests/n.test.mjs: n1 — no n", "SKIPPED plugins/p/tests/n.test.mjs: n2 — 까닭 없음"] * NODE
    self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool",
                                 "SKIPPED plugins/p/tests/test_u.py: test_u.T.test_1 — no x"] + node
                     + [summary(2 + NODE, 0, 2 + 2 * NODE, sha)])

def test_failed_file_keeps_its_skips(self):
    repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH + 'echo "  ✗ broke"\nexit 1\n'})
    rc, out, err = self.run_all(repo)
    self.assertEqual(rc, 1)
    self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool", summary(1, 1, 1)])

def test_whole_file_skip_has_only_the_reason(self):
    repo = self.make_repo({"plugins/p/tests/test_m.py": "import unittest\nraise unittest.SkipTest('no y')\n"})
    self.assertEqual(self.run_all(repo)[0], 0)
    self.assertEqual(self.tail, ["SKIPPED plugins/p/tests/test_m.py: no y", summary(1, 0, 1)])

def test_reason_with_newline_stays_one_line(self):
    repo = self.make_repo({"plugins/p/tests/test_u.py": SKIP_PY.replace("'no x'", "'a\\nb'")})
    self.run_all(repo)
    self.assertEqual(self.tail, ["SKIPPED plugins/p/tests/test_u.py: test_u.T.test_1 — a b", summary(1, 0, 1)])

def test_retried_file_lists_its_skips_once(self):
    mark = os.path.join(self.tmp, "ran")
    once = '[ -e "%s" ] || { touch "%s"; echo "  ✗ once"; exit 1; }\n' % (mark, mark)
    repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH + once, "shared/tests/test_z.sh": "exit 0\n"})
    self.assertEqual(self.run_all(repo)[:2], (0, ""))
    self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool", summary(2, 0, 1)])

def test_output_that_looks_like_our_lines_is_not_passed_on(self):
    repo = self.make_repo({"shared/tests/test_s.sh": 'echo "SKIPPED a: b"\necho "SUITE 커밋 x"\n'})
    self.assertEqual(self.run_all(repo), (0, "", ""))
    self.assertEqual(self.tail, [summary(1, 0, 0)])
```

`test_stop_leaves_no_process` 에는 멈춘 실행의 표준 출력에 `SUITE ` 로 시작하는 줄이 없다는 확인을 더한다.

- [ ] **Step 2:** `python3 -m unittest discover -s tools/suite -p 'test_suite_skipped.py'` 를 돌린다. 기대: `self.tail` 이 비어 모두 실패한다.

- [ ] **Step 3: 구현한다.**
  - `run_unittest_dir.py`: `print_skips(result) -> None` 을 더해 `result.skipped` 마다 표시 줄을 표준 출력에 낸다. 이름은 `test.id()` 다. 클래스 이름이 `ModuleSkipped` 면 까닭만 낸다. 까닭의 줄바꿈과 공백 묶음은 공백 하나로 합친다.
  - `run_one.sh`: `emit` 뒤의 `OUT` 에서 건너뜀을 뽑아 `<번호>.skip` 에 `SKIPPED $FULL: …` 줄로 쓴다. 셸과 파이썬은 `s/^ *SKIP: //p`, node 는 TAP 의 `ok <n> - <이름> # SKIP <까닭>` 줄(들여쓴 것도)이고, 까닭이 없으면 `까닭 없음` 이다. `sed` 는 `LC_ALL=C` 로 부른다. 이 파일을 다 쓰지 못하면 `.done` 을 만들지 않는다(`.out` 과 같은 규칙). 파일 머리 주석의 「남기는 것」 에 더한다.
  - `run-all.sh`: 결과를 모으는 반복문에서 `.r.done` 이 있으면 `.r.skip` 을, 없으면 `.skip` 을 `$LIST` 와 다른 파일에 모은다. 종료 코드는 지금처럼 `$LIST` 가 비었는지로 정한다. `$LIST` → 건너뜀 → `SUITE` 줄 순서로 내고, 새 임시 파일도 `trap` 이 지운다. 파일 머리 주석에 두 줄의 꼴을 적는다.

- [ ] **Step 4: 셸 테스트의 표시를 맞춘다.** 아래 자리를 `echo "  SKIP: <이름> — <까닭>"` 으로 바꾼다. 이름은 건너뛰는 케이스 함수의 이름이나 그 확인의 짧은 이름이다. 건너뜀을 `ok` 로 세던 자리는 `ok` 를 걷는다. 건너뛰는 조건은 바꾸지 않는다.

| 파일 | 자리 |
|---|---|
| `plugins/quality-gates/tests/test_qg_worktree_helper.sh` | 260 · 277 · 610 · 616 · 673 (괄호 안의 이름을 앞으로 옮긴다) |
| `plugins/quality-gates/tests/test_agent_tools_lock_differential.sh` | 292 |
| `plugins/quality-gates/tests/test_agent_tools_lock_mutation.sh` | 342 |
| `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` | 810 |
| `plugins/quality-gates/tests/test_differential_procedure.sh` | 297 |
| `plugins/quality-gates/tests/test_publish_comment_sink.sh` | 496 |
| `plugins/quality-gates/tests/test_run_tmp_cleanup.sh` | 122(이름 둘이라 두 줄) · 183 |
| `plugins/quality-gates/tests/test_with_suite_lock.sh` | 168 |
| `plugins/spec-distill/tests/test_bundle_coverage.sh` | 214(칸 넷이라 네 줄) |
| `plugins/spec-distill/tests/test_dispatch_profile_inline.sh` | 210 · 329 |
| `plugins/spec-distill/tests/test_human_record.sh` | 118 |
| `plugins/spec-distill/tests/test_seed_provenance.sh` | 485 |
| `plugins/spec-distill/tests/test_open_research.sh` · `test_request_framing_open.sh` | 82 · 72 (zsh 가 없을 때 말없이 건너뛴다. 그때 표시를 낸다) |
| `shared/tests/test_version_bump_merge.sh` | 156 |
| `shared/tests/test_invocation_surface.sh` | 477~494 (489행의 `note` 는 두고 494행만 표시로 바꾼다) |

- [ ] **Step 5: 확인한다.** 셋은 서로 겹치지 않으므로 한꺼번에 돌린다.

```bash
python3 -m unittest discover -s tools/suite -p 'test_suite_*.py'
bash plugins/spec-distill/tests/test_merge_check.sh
printf '%s: x\n' <Step 4 표의 파일들> > "$TMPDIR/markers.txt" && SUITE_ONLY_FAILED_FILE="$TMPDIR/markers.txt" bash tools/suite/run-all.sh
```

기대: 앞의 둘은 rc 0. 셋째는 rc 0 이고, 이 맥에서 실제로 건너뛴 것만 `SKIPPED` 줄로 나오며 끝에 `SUITE` 줄이 하나 있다.

- [ ] **Step 6:** `git commit -m "feat(suite): 건너뛴 테스트를 이름과 까닭으로 낸다" -- tools/suite plugins shared`

---

### Task 3: `SKIPPED` 줄로 만든 목록을 받는다

**Files:**
- Modify: `tools/suite/run-all.sh`(`only_kind` · `only_present` · `add_py_dir` 와 그것을 부르는 반복문)
- Test: `tools/suite/test_suite_only_failed.py`

**Interfaces:**
- Consumes: Task 2 의 `SKIPPED <파일>: …` 줄. 머리 낱말 `SKIPPED ` 를 떼면 목록의 한 줄이다.
- Produces: `only_kind` 가 `plugins/<p>/tests/…test_*.py` · `shared/tests/…test_*.py` · `tools/<d>/…test_*.py` 를 받는다. 폴더 줄(`plugins/<p>/tests: …`)의 뜻은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `self.run_listed` 와 `PARTIAL` 을 쓰고, `PASS_PY` 는 `test_suite_timing` 에서 들여온다.

```python
TWO_PY = {"plugins/p/tests/test_u.py": PASS_PY, "plugins/p/tests/test_v.py": PASS_PY,
          "plugins/p/tests/sub/__init__.py": "", "plugins/p/tests/sub/test_w.py": PASS_PY,
          "shared/tests/test_a.py": PASS_PY, "tools/x/test_t.py": PASS_PY}

def test_python_file_line_runs_only_that_file(self):
    repo = self.make_repo(TWO_PY)
    for path in ("plugins/p/tests/test_v.py", "plugins/p/tests/sub/test_w.py", "shared/tests/test_a.py", "tools/x/test_t.py"):
        rc, out, err, ran = self.run_listed(repo, self.list_file(path + ": test_v.T.test_1 — no x\n"))
        self.assertEqual((rc, out, err, ran), (0, "", PARTIAL % 1, [path]))

def test_folder_and_file_in_the_list_run_once(self):
    repo = self.make_repo(TWO_PY)
    only = self.list_file("plugins/p/tests: FAIL: a (m.C)\nplugins/p/tests/test_v.py: b — c\n")
    rc, out, err, ran = self.run_listed(repo, only)
    self.assertEqual(sorted(ran), ["plugins/p/tests/sub/test_w.py", "plugins/p/tests/test_u.py", "plugins/p/tests/test_v.py"])

def test_python_file_that_the_loops_do_not_run_is_not_counted(self):
    repo = self.make_repo(dict(TWO_PY, **{"plugins/p/tests/fixtures/test_fx.py": PASS_PY}))
    only = self.list_file("plugins/p/tests/fixtures/test_fx.py: x\nplugins/p/tests/test_gone.py: x\n")
    self.assertEqual(self.run_listed(repo, only), (0, "", PARTIAL % 0, []))

def test_skipped_lines_round_trip(self):
    repo = self.make_repo({"plugins/p/tests/test_u.py": PASS_PY, "plugins/p/tests/test_v.py":
                           PASS_PY.replace("class T", "@unittest.skip('no x')\nclass T"),
                           "shared/tests/test_s.sh": 'echo "  SKIP: case_a — no tool"\n'})
    self.run_all(repo)
    lines = [l[len("SKIPPED "):] for l in self.tail if l.startswith("SKIPPED ")]
    rc, out, err, ran = self.run_listed(repo, self.list_file("\n".join(lines) + "\n"))
    self.assertEqual((rc, sorted(ran)), (0, ["plugins/p/tests/test_v.py", "shared/tests/test_s.sh"]))
```

- [ ] **Step 2:** `python3 -m unittest discover -s tools/suite -p 'test_suite_only_failed.py'`. 기대: 새 테스트는 「대상 경로 꼴이 아닌 줄이 있다」 로 전부 돌아 실패하고, 기존 테스트는 통과한다.

- [ ] **Step 3: 구현한다.** 파일 줄의 종류는 `pyfile` 이다. `only_present pyfile` 은 `add_py_dir` 이 고를 파일(폴더가 아니고 `fixtures` · `spike` 아래가 아닌 것)만 참이다. `add_py_dir` 은 목록을 받았고 그 폴더가 목록에 없으면 목록에 든 파일만 더한다. 목록에 폴더도 그 안의 파일도 없는 폴더는 지금처럼 읽지 않는다. 폴더 이름은 정규식이 아니라 글자로 견준다. 머리 주석의 `SUITE_ONLY_FAILED_FILE` 설명에 파일 경로도 받는다고 적는다.

- [ ] **Step 4:** Step 2 의 명령과 `bash plugins/spec-distill/tests/test_merge_check.sh` 를 함께 돌린다. 기대: rc 0. 기존 `FAILED` 목록의 테스트도 모두 통과한다.

- [ ] **Step 5:** `git commit -m "feat(suite): 목록에서 파이썬 테스트를 파일로도 고른다" -- tools/suite`

---

### Task 4: 클라우드 환경을 갖추고 첫 실패 목록을 받는다 (클라우드 1번)

**Files:**
- Create: `tools/cloud-env/setup.sh` · `tools/cloud-env/README.md`

**Interfaces:**
- Produces: 클라우드의 일반 계정 `suite`, 맥과 같은 판의 bash 가 있는 `/opt/suite-bash/bin`, README 의 「시킬 말」. Task 5 가 그대로 쓴다.
- Produces: 첫 실행의 `FAILED` · `SKIPPED` · `SUITE` 줄. 추적하지 않는 작업 기록 폴더의 `cloud-run-1.txt` 에 둔다.

- [ ] **Step 1: `setup.sh` 를 쓴다.** 공식 문서로 확인한 조건은 이렇다(https://code.claude.com/docs/en/cloud-environments · 2026-12-27): Ubuntu 24.04 에서 root 로 돌고, 0 으로 끝나야 하고, 약 5분 안에 끝나야 저장해 두고 다시 쓴다.

  - 맨 위의 값은 `MAC_BASH=3.2.57` 하나다. 맥의 `bash --version` 과 같은 판이고, 맥의 판이 바뀌면 이 값만 바꾼다고 주석에 적는다.
  - `apt-get install -y` 로 `build-essential bison locales openssh-client zsh` 를 깔고 `en_US.UTF-8` 로캘을 만든다.
  - `https://ftp.gnu.org/gnu/bash/bash-$MAC_BASH.tar.gz` 를 받아 `CFLAGS="-O1 -std=gnu89 -fcommon -w"` 로 짓고 `/opt/suite-bash` 에 넣는다. `/bin/bash` 는 바꾸지 않는다.
  - `useradd -m -s /bin/bash suite`. 이미 있으면 넘어간다.
  - `python3 -m pip install --break-system-packages pytest pyyaml uv` 와, `suite` 계정으로 `uv python install 3.9 3.12`. `test_run_test_selection.sh` 가 3.12 보다 낮은 판과 3.12 이상을 모두 찾는다.
  - 도구마다 실패해도 다음으로 가고 스크립트는 0 으로 끝난다. 끝에 `준비됨: <이름>` · `못 갖춤: <이름>` 을 하나씩 찍는다(계정 · 로캘 · bash 판 · `ssh-keygen` · `zsh` · `pytest` · `uv` · 파이썬 두 판). 두 번 돌려도 같은 결과다.

- [ ] **Step 2: `README.md` 를 쓴다.** 세 절이다.

  1. **한 번 할 것(사람).** claude.ai/code 의 환경 설정에서 설치 스크립트 칸에 `setup.sh` 를 붙여 넣는다. 네트워크는 Limited 그대로 두고 「Allow package managers」 를 켠 채 Allowed domains 에 `ftp.gnu.org` 를 더한다. 기본 허용 목록에 없는 주소다. 환경이 여럿이면 터미널의 `/remote-env` 로 고른다. `setup.sh` 를 고치면 다시 붙여 넣는다.
  2. **시킬 말.** 클라우드 세션에 그대로 보낼 글이다. 아래 내용을 이 순서로 담는다.
     - 파일을 고치거나 커밋하지 않는다.
     - `bash tools/cloud-env/setup.sh` 를 돌려 못 갖춘 것이 있는지 본다. bash 를 못 갖췄으면 리눅스의 bash 로 돌리고 그 사실을 알린다.
     - 레포를 `git clone --no-local` 로 `/home/suite/repo` 에 복사해 맡긴 커밋에 두고, `main` 브랜치가 있으면 `git remote set-head origin main` 을 한 뒤 주인을 `suite` 로 바꾼다.
     - 아래 명령을 백그라운드로, 시간 한도를 두 시간으로 늘려 돌린다(기본은 30분이다). 끝날 때까지 턴을 끝내지 않는다.

       ```bash
       runuser -u suite -- env HOME=/home/suite LANG=en_US.UTF-8 PATH="/opt/suite-bash/bin:$PATH" \
         bash -c 'cd /home/suite/repo && bash tools/suite/run-all.sh > ../suite.out 2> ../suite.err; echo "rc $?" >> ../suite.err'
       ```
     - 끝나면 `tail -n 1 /home/suite/suite.err` 와 `grep -hE '^(FAILED|SKIPPED|SUITE|알림:) ' /home/suite/suite.out /home/suite/suite.err` 의 출력만 보인다. 15,000자를 넘으면 나눠 출력한다.
  3. **결과 읽기.** Claude 의 설명이 아니라 명령의 출력을 읽는다. 커밋과 줄 수를 `SUITE` 줄과 맞춰 본다. 실패의 자세한 출력은 같은 세션에 `claude -p "<글>" --cloud <세션>` 으로 청한다.

- [ ] **Step 3: 확인하고 커밋한다.** `bash -n tools/cloud-env/setup.sh`(기대: 출력 없음)와, 새 셸 파일을 훑는 레포 테스트를 함께 돌린다: `shared/tests/test_copy_of_contract.sh` · `shared/tests/test_inline_python_isolated.sh` · `shared/tests/test_no_new_duplication.sh` · `tools/suite/test_mktemp_template.py`. 이 맥에서 `setup.sh` 를 실행하지 않는다. 리눅스에서 도는지는 Step 5 가 처음 확인한다.
  `git add tools/cloud-env && git commit -m "feat(suite): 클라우드에서 전체 테스트를 돌릴 환경을 갖춘다" -- tools/cloud-env`

- [ ] **Step 4: 사용자에게 환경 설정을 청한다.** README 1절의 일과 붙여 넣을 파일의 전체 경로를 물음 파일에 적어 리더에게 보내고 기다린다.

- [ ] **Step 5: 한 번 띄운다.** Global Constraints 의 「클라우드를 띄울 때마다」 를 따라 이 worktree 에서 README 의 시킬 말로 띄우고 결과를 `cloud-run-1.txt` 에 적는다. `못 갖춤` 줄도 함께 적는다. `setup.sh` 가 환경 설정에서 막혔거나 5분을 넘겼으면 그 사실과, 세션 안에서 다시 돌린 결과를 적는다.
  기대: 커밋과 줄 수가 맞는 `SUITE` 줄. 실패가 있는 것이 정상이다.

---

### Task 5: 리눅스의 실패를 고친다

**Files:**
- Modify: 아래 표의 파일과 `cloud-run-1.txt` 에 나온 파일

- [ ] **Step 1:** `git fetch origin && git merge origin/main`. 충돌하면 먼저 머지된 쪽의 내용을 살려 푼다.

- [ ] **Step 2: 알려진 원인을 고친다.**

| 자리 | 고치는 법 |
|---|---|
| `test_team_write.sh:873` | `local b="" prev=""` |
| `test_setup_qg.sh:46 · 49 · 325 · 331`, `test_worktree.sh:45` | GNU 꼴을 먼저 부른다: `stat -c %Y "$f" 2>/dev/null \|\| stat -f %m "$f"`(inode 는 둘 다 `%i`). 맥의 `stat -c` 는 표준 출력에 아무것도 내지 않고 실패한다 |
| `test_setup_qg.sh:296` 의 `folder_sig` | 같은 순서로 바꾸고 두 `stat` 을 `{ …; }` 로 묶어 앞 명령의 실패와 섞이지 않게 한다 |
| `test_publish_comment_sink.sh:86~89` 의 `NOGH_PATH` | `/usr/bin:/bin` 을 빼고, `test_discover_spec.sh:41` 처럼 그 스크립트가 쓰는 도구만 링크한 폴더를 PATH 로 쓴다 |
| `go` 를 숨기지 못하는 테스트(첫 실행의 목록에서 찾는다) | 위와 같다 |

- [ ] **Step 3: 나머지 실패를 고친다.** `cloud-run-1.txt` 의 파일마다 원인을 확인하고 고친다. 컨텍스트 쌓기의 직접 시험이 적어 둔 후보는 GNU `cut` · mawk 의 동작 차이, 종료된 프로세스 처리, git 2.43 과 Python 3.13 의 차이다. 일부는 짐작이라 원인으로 쓰기 전에 그 실패의 출력으로 확인한다. 출력과 작은 확인은 첫 세션에 `claude -p "<글>" --cloud <세션>` 으로 청하고 새 세션을 띄우지 않는다. 고침은 두 운영체제에서 같은 값을 내게 한다. 도구가 없어서 난 실패는 테스트가 아니라 `setup.sh` 를 고치고, 그때는 사용자에게 다시 붙여 넣어 달라고 청한다.

- [ ] **Step 4: 맥에서 확인한다.** 고친 파일의 목록을 만들어 돌린다.

```bash
{ git diff --name-only origin/main -- 'plugins/*' 'shared/*' 'tools/*'; } | grep -E '(test_[^/]*\.(sh|py)|\.test\.mjs)$' | sed 's/$/: x/' > "$TMPDIR/changed.txt"
SUITE_ONLY_FAILED_FILE="$TMPDIR/changed.txt" bash tools/suite/run-all.sh
```

기대: rc 0. 리눅스에서 건너뛰게 바꾼 테스트의 이름이 맥의 `SKIPPED` 줄에 없다(AC2 의 둘째 문장). 스위트 대조는 통과한 출력을 남기지 않으므로 여기서 본다. 테스트가 아닌 파일을 고쳤으면 그것을 부르는 테스트도 목록에 더한다.

- [ ] **Step 5:** 원인마다 커밋을 나눈다. 예: `git commit -m "fix(tests): 리눅스에서도 파일 시각을 같은 값으로 읽는다" -- plugins/quality-gates/tests/test_setup_qg.sh plugins/quality-gates/tests/test_worktree.sh`

---

### Task 6: 다시 재고 기준에 견준다 (클라우드 1번, 실패가 남으면 그만큼 더)

**Files:** 없음. 값은 PR 본문에 적는다.

- [ ] **Step 1:** 품질 게이트와 리뷰에서 나온 고침까지 끝낸 뒤 `git fetch origin && git merge origin/main` 으로 기본 브랜치를 합친다. 이 끝 커밋이 AC1 과 AC2 의 커밋이다. 뒤에 커밋이 더해지면 다시 돌려야 하므로 순서를 지킨다.

- [ ] **Step 2: 띄운 적이 없는 작업 폴더를 만든다.** `git worktree add -b cloud-remeasure-e1 <이 worktree>/.claude/worktrees/cloud-remeasure HEAD`. 끝나면 이 폴더와 임시 브랜치를 지운다.

- [ ] **Step 3: 사용량을 적고 띄운다.** `/usage` 화면의 5시간 사용률과 주간 사용률, 함께 도는 세션이 있는지를 적는다. 직접 볼 수 없으면 리더에게 청한다. 「클라우드를 띄울 때마다」 를 따라 새 폴더에서 README 의 시킬 말로 띄운다. 확인 창이 떴는지와 어떤 창이었는지 적는다.

- [ ] **Step 4: 시간을 잰다.** 확인 창을 넘기고 세션 링크를 받은 때부터 결과를 다 읽은 때까지다. 승인을 기다린 시간은 따로 적는다. 결과를 읽은 직후 사용률을 다시 적어 차이를 낸다. 차이가 없으면 「1% 미만」 이고, 2027-01-03 까지 쟀으면 두 배로 읽어야 한다고 함께 적는다.

- [ ] **Step 5: 결과를 가른다.**
  - `FAILED` 줄이 있으면 Task 5 의 Step 3~5 로 고치고 Step 1 부터 다시 한다. 다시 띄우기 전에 몇 번째인지 리더에게 알린다.
  - 없으면 종료 코드 0 과 `SUITE` 줄의 커밋 · 수를 AC1 의 근거로 적는다.

- [ ] **Step 6: 맥의 시간을 남기게 한다.** 리더의 머지 전 스위트 대조가 맥의 전체 테스트다. 리더에게 그 명령 앞에 `SUITE_TIMING_FILE=<절대 경로>` 를 붙여 달라고 보고 파일에 적는다. `merge_check.py` 는 환경 변수를 물려주고, 실행기는 첫 `start` 줄과 첫 `end` 줄에 시각을 적는다. 그 차이가 맥의 시간이다. 대조는 Step 5 와 같은 커밋에서 돈다(AC2).

- [ ] **Step 7: 값을 PR 본문과 사용자에게 보인다.** PR 본문의 「다시 잰 값」 절에 적는다: 커밋 · 클라우드 시간(승인 대기 따로) · 맥 시간 · 실패 수 · 건너뜀 수 · 사용량 차이와 함께 돌던 세션 · bash 판 · 확인 창이 다시 떴는지. 그 아래에 §3 의 기준 둘을 넘었는지 한 줄씩 적고, 같은 글을 리더를 통해 사용자에게 보인다.
  - 둘 다 넘으면 둘째 PR 을 따로 계획한다.
  - 하나라도 넘지 못하면 무엇이 모자랐는지 보이고 멈춘다. 첫 PR 은 그대로 머지할 수 있다.
  - 설계문서의 「다시 잰 값」 절은 이 PR 에서 채우지 않는다. 커밋이 더해지면 방금 끝난 두 확인이 그 끝의 것이 아니게 된다. 머지 뒤 첫 문서 변경(둘째 PR, 만들지 않으면 문서 PR)에서 PR 본문의 값을 옮기고, 리더에게 남은 일로 넘긴다.

## AC 와 Task

| AC | Task | 근거가 되는 것 |
|---|---|---|
| AC1 | 4 · 5 · 6 | Task 6 Step 5 의 `SUITE` 줄과 종료 코드 |
| AC2 | 5 · 6 | 리더의 스위트 대조 판정 · Task 5 Step 4 의 맥 `SKIPPED` 줄 |
| AC3 | 2 | `tools/suite/test_suite_skipped.py` |
| AC4 | 3 | `tools/suite/test_suite_only_failed.py` |
| AC5 | 6 | PR 본문의 「다시 잰 값」. 설계문서 절은 머지 뒤 첫 문서 변경에서 채운다 |
