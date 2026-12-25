# 리더의 머지 조율 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 여러 리더가 순서 목록 하나를 보며 머지 차례를 맞추고, 겹치지 않는 PR 은 전체 테스트를 다시 돌리지 않고 머지한다.

**Architecture:** 절차는 새 지시서 `references/merge-order.md` 한 곳에 둔다. 다른 문서는 그 파일을 가리킨다. 코드는 `merge_prep.py check` 에 인자 `--judged-base` 하나만 더한다. 순서 목록은 `merge-order` 브랜치의 파일이고, 지시서에 적은 `gh` 명령으로 읽고 쓴다.

**Tech Stack:** Python 3 표준 라이브러리 · bash 3.2 · git · gh

**Spec:** `docs/superpowers/specs/2026-12-24-leader-merge-coordination-design.md`

## Global Constraints

- 구현은 #525 · #526 · #534 가 머지된 뒤에 시작한다. 사용자가 먼저 하라고 하면 그 셋과의 겹침을 알리고 시작한다.
- 건너뛰기 기준과 절차는 `merge-order.md` 에만 적는다. 다른 문서에 옮겨 적지 않는다.
- `merge-order.md` 는 20,000자 안이다.
- 순서 목록을 읽고 쓰는 스크립트를 만들지 않는다. `gh_repo.py` 에 명령을 더하지 않고 `test_gh_single_door.sh` 를 고치지 않는다. 문서의 bash 펜스에 `gh` 를 직접 쓰지 않는다. 글 속의 명령은 된다.
- 새 화면 글과 그 글자를 확인하는 테스트를 더하지 않는다. 문장을 무는 테스트는 행동을 정하는 문장에만 두고 있는 것을 옮긴다.
- 걸음표의 「머지 — 사람」 칸과 이미 있는 로드맵 파일은 고치지 않는다.
- 레포 문서는 한국어로 쓴다. 커밋은 한국어 Conventional Commits 다.
- Task 마다 그 Task 가 적은 테스트만 돌린다. 전체 테스트는 머지 전에 리더가 한 번 돌린다.
- 이 레포의 `merge-order` 브랜치는 이 PR 이 머지된 뒤에 사용자에게 보이고 만든다. 이 계획에서는 만들지 않는다.

## Review Focus

- 결과 파일의 커밋을 git 이 읽지 못한다(옛 브랜치를 지운 뒤 등) — 「없음」 이나 「조상이 아니다」 로 내지 않고 확인하지 못했다고 하며 받지 않는다. Task 1 `test_unreadable_commit_is_not_called_none`
- `--judged-base` 에 줄인 해시 · 브랜치 이름 · 빈 값을 준다 — 2 로 끝나고 결과를 판정하지 않는다. Task 1 `test_judged_base_must_be_a_full_commit`
- 기본 브랜치가 움직이지 않았는데 `--judged-base` 를 준다 — 받는다. Task 1 `test_nothing_moved_is_accepted`
- 바뀐 파일 이름에 한글과 빈칸이 있다 — 이름이 그대로 보인다. Task 1 `test_facts_name_the_files_and_do_not_block`
- 순서 목록 브랜치가 없는 레포에서 지시서를 따른다 — 종료 코드 2 를 「없다」 로 읽고 지금처럼 한다. Task 6 의 1

---

## 미리 돌려 본 것

2026-12-24 에 #525 · #526 · #534 의 그때 끝과 main 을 합친 임시 복제본에서 Task 1 · 3 · 4 · 5 의 고침과 테스트를 돌렸다. 아래 「찾을 글」 은 모두 그 복제본에서 한 번씩만 나왔다. 그 PR 들이 머지되기 전에 더 바뀌면 달라질 수 있어 Task 0 에서 다시 센다. `merge-order.md` 는 설계의 해당 절을 그대로 옮긴 약 7,800자 글로 대신했다. GitHub 에 쓰는 명령(Task 6)은 돌리지 않았다.

### Task 0: 바탕 맞추기

**Files:** 없음(합치기 커밋만)

- [ ] **Step 1: 앞 PR 셋이 머지됐는지 본다**

Run: `for n in 525 526 534; do gh pr view $n --json number,state -q '"\(.number) \(.state)"'; done`
Expected: 셋 다 `MERGED`. 아니면 멈추고 사용자에게 알린다.

- [ ] **Step 2: main 을 합친다**

Run: `git fetch origin && git merge --no-edit origin/main`
Expected: 충돌 없음. 이 브랜치에는 `docs/superpowers/` 의 문서만 있다.

- [ ] **Step 3: Task 3 · 4 · 5 표의 「찾을 글」 이 파일마다 정확히 한 번 나오는지 센다**

한 번이 아닌 글이 있으면 그 자리의 지금 글을 읽는다. 뜻이 같으면 찾을 글만 고친다. 뜻이 바뀌었으면 멈추고 사용자에게 알린다.

### Task 1: `check --judged-base`

AC1 · AC2 · AC3 · AC4 · AC5

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_prep.py`(머리 설명 · `check()` · `main()`)
- Test: `plugins/spec-distill/tests/test_merge_prep.py`

**Interfaces:**
- Consumes: `roadmap_status.Git(cwd)` 의 `run_err(*args) -> (rc, out, err)` · `merge_base(a, b) -> str | None` · `diff_names(old, new, paths) -> (rc, list)` · `touched(tip, excludes, paths) -> list | None` · `failures: list[str]`. 레포 전체를 볼 때 `paths` 는 `[""]` 이다. `["."]` 은 오류 없이 0건을 낸다.
- Produces: 명령줄 `merge_prep.py check … --judged-base <40자>`. `check(root, roadmap, epic, branch, pr, fetch=True, notes=None, judged=None, facts=None) -> List[str]`. 사실 줄은 `facts` 에 담긴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`PLUGIN = SCRIPTS.parent` 줄 앞에 더한다.

```python
class CheckJudgedBaseTests(CheckRepo):
    """리더가 건너뛰기로 판단했을 때 — `--judged-base <판단에 쓴 기본 브랜치 커밋>`."""
    GITHUB = False

    def setUp(self):
        super().setUp()
        self.go_team()
        self.other = self.t / "other"
        subprocess.run(["git", "clone", "-q", str(self.bare), str(self.other)], env=env(), check=True)

    def move_main(self, name="more.txt", text="main\n"):
        """다른 복제본에서 기본 브랜치를 한 커밋 옮기고 그 커밋을 낸다."""
        (self.other / name).write_text(text, encoding="utf-8")
        git(self.other, "add", name)
        git(self.other, "commit", "-qm", "more")
        git(self.other, "push", "-q", "origin", "main")
        git(self.w, "fetch", "-q", "origin")
        return self.rev("origin/main")

    def merge_main(self):
        git(self.w, "merge", "-q", "--no-edit", "origin/main")
        git(self.w, "push", "-q", "origin", "feature/a1")

    def judged(self, base):
        rc, out, err = self.check("--judged-base", base)
        self.assertEqual(err, "")
        return rc, out.splitlines()

    def refused_once(self, base, why):
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 1개")
        self.assertIn(why, lines[1])

    def test_merged_and_judged_is_accepted(self):
        base = self.move_main()
        self.merge_main()
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("겹친 파일: 없음", lines)
        self.assertIn("테스트 뒤 PR 에서 바뀐 파일: 없음", lines)

    def test_nothing_moved_is_accepted(self):
        rc, lines = self.judged(self.base)
        self.assertEqual(rc, 0, lines)

    def test_main_moved_but_not_merged_is_refused(self):
        self.refused_once(self.move_main(), "아직 합치지 않았다")

    def test_main_moved_again_after_the_judgement_is_refused(self):
        base = self.move_main()
        self.merge_main()
        self.move_main("again.txt")
        self.refused_once(base, "또 움직였다")

    def test_rewound_branch_is_refused(self):
        base = self.move_main()
        git(self.w, "checkout", "-q", "-B", "feature/a1", "origin/main")   # 로드맵의 안 커밋한 머리말은 남긴다
        (self.w / "a2.txt").write_text("a2\n", encoding="utf-8")
        git(self.w, "add", "a2.txt")
        git(self.w, "commit", "-qm", "a2")
        git(self.w, "push", "-qf", "origin", "feature/a1")
        self.refused_once(base, "테스트한 커밋이 브랜치에 없다")

    def test_facts_name_the_files_and_do_not_block(self):
        base = self.move_main()
        self.merge_main()
        (self.w / "나중 고침.txt").write_text("later\n", encoding="utf-8")
        git(self.w, "add", "나중 고침.txt")
        git(self.w, "commit", "-qm", "later")
        git(self.w, "push", "-q", "origin", "feature/a1")
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("테스트 뒤 PR 에서 바뀐 파일 1개: 나중 고침.txt", lines)

    def test_overlap_is_shown_when_refused_and_when_accepted(self):
        nine = "1\n2\n3\n4\n5\n6\n7\n8\n9\n"
        (self.w / "both.txt").write_text(nine, encoding="utf-8")
        git(self.w, "add", "both.txt")
        git(self.w, "commit", "-qm", "both")
        git(self.w, "push", "-q", "origin", "feature/a1", "feature/a1:main")
        (self.w / "both.txt").write_text(nine.replace("9", "PR"), encoding="utf-8")
        git(self.w, "commit", "-qm", "pr", "both.txt")
        git(self.w, "push", "-q", "origin", "feature/a1")
        git(self.w, "fetch", "-q", "origin")
        self.tip, self.base = self.rev("origin/feature/a1"), self.rev("origin/main")
        self.write_all(body=M.NO_PR_BODY)
        git(self.other, "pull", "-q")
        base = self.move_main("both.txt", nine.replace("1", "MAIN"))
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertIn("겹친 파일 1개: both.txt", lines)
        self.merge_main()
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("겹친 파일 1개: both.txt", lines)

    def test_other_mismatches_are_still_refused(self):
        base = self.move_main()
        self.merge_main()
        self.write_all(body=M.NO_PR_BODY, review="- %s: 사용 한도\n" % M.REVIEWER_DOWN)
        self.refused_once(base, "- 통합 리뷰: ")
        self.write_all(body=M.NO_PR_BODY)
        text = self.result.read_text(encoding="utf-8")
        self.result.write_text(text.replace("## 막힘\n- 없음", "## 막힘\n- 충돌"), encoding="utf-8")
        self.refused_once(base, "- 막힘: ")
        self.write_all(body=M.NO_PR_BODY, verdict="판정: 새 실패 1개", code="1", newfail="a")
        self.suite.write_text("%s\n판정: 새 실패 1개\n" % self.suite_head(), encoding="utf-8")
        self.refused_once(base, "새 실패가 남았다")

    def test_unreadable_commit_is_not_called_none(self):
        base = self.move_main()
        self.merge_main()
        self.tip = self.base = "1234567890" * 4
        self.write_all(body=M.NO_PR_BODY)
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertTrue(any(ln.startswith("- 결과 파일의 브랜치 끝: ") and "확인하지 못했다" in ln for ln in lines), lines)
        for name in ("겹친 파일", "테스트 뒤 PR 에서 바뀐 파일"):
            self.assertTrue(any(ln.startswith(name + ": 확인하지 못했다") for ln in lines), lines)

    def test_judged_base_must_be_a_full_commit(self):
        for value in ("", self.base[:8], "origin/main", "--all"):
            rc, out, err = self.check("--judged-base=" + value)
            self.assertEqual((rc, out), (2, ""), (value, err))
```

있는 `test_moved_default_branch_is_refused` 의 `self.assertIn("「다시 대조」 담당자를 보낸다", lines[1])` 아래에 한 줄을 더한다.

```python
        self.assertLess(lines[1].index("먼저 판단"), lines[1].index("「다시 대조」"))   # 기준을 보고 나서 보낸다
```

- [ ] **Step 2: 실패하는 것을 본다**

Run: `cd plugins/spec-distill/tests && python3 test_merge_prep.py CheckJudgedBaseTests CheckFetchTests`
Expected: FAIL. 모르는 인자 `--judged-base` 와 `먼저 판단` 이 없는 줄 때문이다.

- [ ] **Step 3: `merge_prep.py` 를 고친다**

- `main()` 의 `check` 하위 명령에 `--judged-base` 를 더한다. 값이 `[0-9a-f]{40}` 에 `fullmatch` 하지 않으면 `L.Fail(2, …)` 이다. 빈 값도 2 다.
- `_ancestor(git, a: str, b: str) -> Optional[bool]` — `git.run_err("merge-base", "--is-ancestor", a, b)` 의 종료 코드 0 은 True, 1 은 False, 그 밖은 None 이다. `Git.is_ancestor` 는 읽지 못한 것을 False 로 합치므로 쓰지 않는다.
- `check_judged(git, tip: str, tip_now: str, base_now: str, judged: str, bad: List[str]) -> None` — 어긋날 때마다 한 줄이다.

| 조건 | 줄 |
|---|---|
| `judged != base_now` | `- 판단한 기본 브랜치: <judged> · 지금 <base_now> — 판단한 뒤에 또 움직였다` |
| `judged` 가 `tip_now` 의 조상이 아니다 | `- 판단한 기본 브랜치: <judged> · 지금 브랜치 끝 <tip_now> — 아직 합치지 않았다` |
| 결과 파일의 `tip` 이 `tip_now` 의 조상이 아니다 | `- 결과 파일의 브랜치 끝: <tip> · 지금 브랜치 끝 <tip_now> — 테스트한 커밋이 브랜치에 없다` |
| 조상인지 None 이다 | 둘째 · 셋째 줄의 끝을 `조상인지 확인하지 못했다(git 이 읽지 못했다)` 로 바꾼다 |

- `judged_facts(git, tip: str, base: str, tip_now: str, judged: str) -> List[str]` — 두 줄을 낸다. 꼴은 `<이름> <n>개: a · b`, `<이름>: 없음`, `<이름>: 확인하지 못했다 — <이유>` 다. 파일이 많아도 줄이지 않는다.
  - `겹친 파일` — `diff_names(base, judged, [""])` 와 `diff_names(merge_base(judged, tip_now), tip_now, [""])` 에 모두 든 것.
  - `테스트 뒤 PR 에서 바뀐 파일` — `touched(tip_now, [tip, judged], [""])`.
- `check()` — `judged` 가 있으면 브랜치 끝과 기본 브랜치의 두 비교 대신 `check_judged` 를 부르고 `facts` 에 `judged_facts` 를 담는다. 없으면 두 비교는 그대로다. 기본 브랜치 줄의 끝만 바꾼다: `건너뛸 수 있는지 먼저 판단한다(references/merge-order.md 「건너뛰기 기준」). 아니면 「다시 대조」 담당자를 보낸다`.
- `main()` — 사실 줄은 받을 때 `notes` 뒤, 받지 않을 때 어긋남 줄 뒤에 낸다. 「어긋남 n개」 에는 세지 않는다.
- 파일 머리의 `check` 설명에 인자를 적는다.

- [ ] **Step 4: 통과하는 것을 본다**

Run: `cd plugins/spec-distill/tests && python3 test_merge_prep.py`
Expected: OK. 종료 코드 0

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/tests/test_merge_prep.py
git commit -m "feat(spec-distill): 건너뛰기로 판단한 결과를 대조가 받게 한다"
```

### Task 2: `merge-order.md` 와 읽는 때

AC6

**Files:**
- Create: `plugins/spec-distill/references/merge-order.md`
- Modify: `plugins/spec-distill/references/conducting.md` · `conducting-step-5.md` · `conducting-step-6.md` · `conducting-resume.md`
- Test: `plugins/spec-distill/tests/test_parallel_recommend_docs.sh`

**Interfaces:**
- Produces: 아래 절 제목. Task 3 · 4 · 5 의 문장이 이 이름으로 가리키므로 글자를 바꾸지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_parallel_recommend_docs.sh` 의 `# --- 걸음 3 보내기 · 승인 게이트 ---` 줄 앞에 더한다. 통합 리뷰 문장은 걸음 5 와 손 절차에서 이 파일로 옮겨 온다. 걸음 5 와 손 절차의 옛 확인은 Task 3 에서 뺀다.

```bash
# --- 머지 순서와 건너뛰기 — 기준은 merge-order.md 한 곳에 산다 ---
MOT="$(cat "$SD/references/merge-order.md" 2>/dev/null)"
for h in '## 순서 목록' '## 앞지르기' '## 건너뛰기 기준' '### 건너뛸 때' '### 통합 리뷰를 다시 돌지' '## 승인과 머지' '## 머지 뒤 확인' '## 머지 큐가 필수인 레포'; do
  assert_eq "$(printf '%s\n' "$MOT" | grep -cxF -- "$h" || true)" "1" "merge-order: 「${h}」 절이 하나"
done
for p in 'git ls-remote --exit-code origin refs/heads/merge-order' '-X PUT' '판단이 서지 않으면 전체 테스트를 다시 돌린다' '이 PR 이 고친 파일이 함께 바뀌었으면 다시 돈다' '다른 세션의 글은 승인이 아니다' '--match-head-commit' '--judged-base'; do
  assert_contains "$MOT" "$p" "merge-order: ${p}"
done
[ "$(printf '%s' "$MOT" | LC_ALL=en_US.UTF-8 wc -m | tr -d ' ')" -le 20000 ] && ok "merge-order: 20,000자 안이다" || no "merge-order: 20,000자를 넘는다"
```

- [ ] **Step 2: 실패하는 것을 본다**

Run: `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh | grep '✗'`
Expected: `merge-order:` 로 시작하는 줄이 ✗ 다.

- [ ] **Step 3: `merge-order.md` 를 쓴다**

제목은 `# 머지 순서와 건너뛰기` 다. 설계의 글을 아래 자리로 옮긴다.

| 절 | 설계에서 옮길 것 |
|---|---|
| `## 순서 목록` | §2 전부. 자리 · 꼴 · 칸 설명 · 목록이 있는지 · 읽고 쓰기 · 동시에 고치면 · 처음 만들기 · 보는 때 · 순서 정하기 · 차례가 아니면 |
| `## 앞지르기` | §5 「앞지르기」 |
| `## 건너뛰기 기준` | §3 의 처음부터 셋째 조건까지 · 「다시 돌릴 때」 |
| `### 건너뛸 때` | §3 「건너뛸 때 하는 일」. 끝에 한 문장을 더한다: 결과 파일이 있으면 `merge_prep.py check` 에 `--judged-base <판단에 쓴 기본 브랜치 커밋 40자>` 를 붙여 다시 대조한다 |
| `### 통합 리뷰를 다시 돌지` | §3 「통합 리뷰」 |
| `## 승인과 머지` | §5 「승인」 · 「머지」. §6 의 「이미 있는 로드맵의 `머지는 사용자가 한다` 줄은 사용자의 승인으로 읽는다」 도 여기 적는다 |
| `## 머지 뒤 확인` | §5 「머지 뒤」 · 「다음 전체 테스트」. 레포의 머지 명령이 끼어든 변경을 이미 알리면 1 을 그 출력으로 대신한다는 문장(§6)을 더한다 |
| `## 머지 큐가 필수인 레포` | §5 의 같은 문단 |

옮기며 바꾸는 것:

- 「작성자 제안」 · 사용자 답의 날짜와 원문 · 측정한 수 · 임시 저장소에서 확인했다는 말은 뺀다.
- 「§3 의 1」 같은 번호는 절 이름으로 바꾼다. 설계문서를 가리키지 않는다.
- `gh_repo.py` · `compute-test-scope-candidates.sh` · `merge_check.py` 는 `"<SD>"/scripts/<이름>` 으로 적는다. 첫머리에 `<SD>` 는 spec-distill 플러그인 폴더의 절대경로라고 적는다. 로드맵 없는 세션도 읽는다.
- 이 레포만의 예(`shared/` · `CLAUDE.md`)는 「예:」 로 남기되 레포 이름을 쓰지 않는다.
- 처음 만들기의 bash 펜스는 설계의 것을 글자 그대로 옮긴다. `gh` 명령은 펜스 밖의 글에 둔다.
- 통합 리뷰의 두 조건은 「앞 PR 이 이 PR 의 통합 리뷰 뒤에 바뀌었거나, 기본 브랜치를 합칠 때 이 PR 이 고친 파일이 함께 바뀌었으면 다시 돈다」 로 쓴다.

- [ ] **Step 4: 읽는 때를 적는다**

걸음 지시서의 「읽을 것」 줄과 `conducting.md` 걸음 표의 「함께 읽는 것」 칸은 글자가 같아야 한다. 두 자리의 끝에 같은 글을 더한다.

걸음 5:

```text
 · `<SD>/references/merge-order.md`(전체 테스트를 시작하기 전 · 머지를 묻기 전 · 기본 브랜치가 움직였을 때)
```

걸음 6:

```text
 · `<SD>/references/merge-order.md`(머지를 확인했을 때)
```

`conducting-resume.md` 의 「원천에서 다시 계산되는 것(에픽 단계 · PR · 살아 있는 담당자 · 자원)은 적지 않는다.」 뒤에 잇는다:

> 머지 승인을 받고 머지 뒤 확인을 아직 끝내지 않은 PR 이 있으면 `## 들고 있는 것` 에 승인(사용자의 말 · 조건 · 그때의 브랜치 끝)과 판단에 쓴 기본 브랜치 커밋을 적는다 — 자리 글은 쓸 때마다 통째로 바뀌므로 다시 쓸 때마다 그 줄을 옮겨 적는다.

- [ ] **Step 5: 통과하는 것을 본다**

Run: `for t in plugins/spec-distill/tests/test_parallel_recommend_docs.sh plugins/spec-distill/tests/test_conducting_loop.sh plugins/spec-distill/tests/test_gh_single_door.sh plugins/spec-distill/tests/test_repo_literals.sh shared/tests/test_skill_reference_pointers.sh shared/tests/test_conducting_lock_targets.sh; do bash "$t" > /dev/null 2>&1; echo "$t $?"; done`
Expected: 모두 0

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/references plugins/spec-distill/tests/test_parallel_recommend_docs.sh
git commit -m "feat(spec-distill): 머지 순서와 건너뛰기 기준을 한 파일에 둔다"
```

### Task 3: 지휘 문서의 문장

AC7 · AC8

**Files:**
- Modify: `plugins/spec-distill/references/` 의 `conducting-step-5.md` · `conducting-step-6.md` · `conducting-manual.md` · `conducting.md` · `conductor-dispatch.md` · `conductor-remote.md`
- Test: `plugins/spec-distill/tests/` 의 `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_conductor_dispatch_reference.sh` · `test_parallel_recommend_docs.sh`

**Interfaces:**
- Consumes: Task 1 의 `--judged-base`, Task 2 의 절 이름

- [ ] **Step 1: 문장을 무는 테스트를 새 문장으로 옮긴다**

| 파일 | 지금 | 바꿀 것 |
|---|---|---|
| `test_conducting_loop.sh` | `for lit in '머지는 사용자가 한다'; do once 5` | `for lit in '사용자가 PR 마다 승인하고 리더가 머지한다'; do once 5` |
| 같은 파일 두 곳(`NEG` · 양성 짝) | `머지 명령 줄은 이 로드맵의 PR 가운데 한 번에 하나만 낸다` | `머지는 이 로드맵의 PR 가운데 한 번에 하나만 한다` |
| 같은 양성 짝의 뒤 | `낸 PR 이 머지됨이 되면 다음 PR 을 낸다.` | `한 PR 이 머지됨이 되면 다음 PR 로 간다.` |
| 같은 파일 | `고침이 있으면 머지 명령 줄을 내지 않고 사용자에게 알린다` | `고침이 있으면 머지하지 않고 사용자에게 알린다` |
| `test_conducting_reference.sh` 네 곳 | `머지 명령 줄만 준비하고` | `사용자가 PR 마다 승인하고 리더가 머지한다` |
| `test_conductor_dispatch_reference.sh` | `세션을 닫기 전 · 머지 명령 줄을 내기 전에` | `세션을 닫기 전 · 머지를 묻기 전 · 머지하기 직전에` |

`test_parallel_recommend_docs.sh` 의 `AC12 · AC13` 묶음에서 앞의 다섯 글(`한 번에 하나만 낸다` 부터 `이 PR 이 고친 파일이 함께 바뀌었으면 다시 돌고` 까지)을 아래 넷으로 바꾼다. 뒤의 넷은 그대로다. 묶음 뒤에 두 줄을 더한다.

```bash
'한 번에 하나만 한다' '머지를 묻기 전과 머지하기 직전에 스위트 대조 첫 줄의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝을 견준다' '통합 리뷰를 다시 돌지도 같은 파일로 정하고' '머지 큐가 필수면'
```

```bash
for w in "cyc 5" "cyc 6" "man 6" "man 8"; do assert_contains "$($w)" '건너뛸 수 없' "${w}: 다시 대조하기 전에 건너뛸 수 있는지 본다"; done
assert_contains "$(cyc 5)" '--judged-base <판단에 쓴 기본 브랜치 커밋 40자>' "cyc 5: 건너뛴 결과를 대조하는 인자"
```

- [ ] **Step 2: 실패하는 것을 본다**

Run: `for t in test_conducting_reference.sh test_conductor_dispatch_reference.sh test_parallel_recommend_docs.sh; do bash plugins/spec-distill/tests/$t | grep '✗'; done`
Expected: 옮긴 문장이 ✗ 다.

- [ ] **Step 3: 걸음 5 와 손 절차 8 의 두 문단을 바꾼다**

`<기준>` 은 걸음 5 에서 `` `<SD>/references/merge-order.md` ``, 손 절차에서 ``같은 폴더 `merge-order.md` `` 다. 문단 머리(`머지 하나씩` · `머지 큐`)는 그대로 둔다.

「머지 하나씩」 — 「머지 명령 줄은 이 로드맵의」 부터 「공유 파일 · 코퍼스 락이」 앞까지를 바꾼다:

> 머지는 이 로드맵의 PR 가운데 한 번에 하나만 한다 — 한 PR 이 상태 계산에서 「머지됨」 이 되면 다음 PR 로 간다. 순서 목록이 있는 레포에서는 목록의 차례를 따르고, 앞지를 수 있는지는 <기준> 의 「앞지르기」 로 정한다. 그 PR 이 머지되지 않고 닫히거나 사용자가 다른 순서를 말하면 그 PR 을 두고 다음 PR 을 본다. 머지를 묻기 전과 머지하기 직전에 스위트 대조 첫 줄의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝을 견준다. 다르면 <기준> 의 「건너뛰기 기준」 을 보고, 건너뛸 수 없으면 <다시>. 통합 리뷰를 다시 돌지도 같은 파일로 정하고 그 판단과 이유를 PR 본문에 적는다.

`<다시>` 는 걸음 5 에서 `다시 대조한다(에픽 PR 은 위 「결과 대조」 의 「다시 대조」 담당자가)`, 손 절차에서 `스위트 대조를 다시 돈다` 다.

「머지 큐」 — 「명령 줄을 내기 전에 그 레포 기본」 부터 「기계 재검사는」 앞까지를 바꾼다:

> 머지를 묻기 전에 그 레포 기본 브랜치의 보호 규칙 · 규칙 집합을 `gh` 로 원격에서 읽는다 — 읽지 못하면 없는 것으로 보고 그 사실을 알린다. 머지 큐가 필수면 머지 순서는 그것에 맡기고, 테스트와 큐에 넣는 차례는 순서 목록으로 맞춘다(<기준> 의 「머지 큐가 필수인 레포」). 「최신 기본 브랜치 반영 필수」 규칙만 있으면 다른 레포처럼 목록과 기준을 따른다.

- [ ] **Step 4: 나머지 문장을 바꾼다**

| 파일 | 찾을 글 | 새 글 |
|---|---|---|
| `conducting-step-5.md` | 완료 전 확인 → 머지 명령 줄 차례로 간다 | 완료 전 확인 → 승인과 머지 차례로 간다 |
| 〃 | 기본 브랜치가 움직였다는 어긋남도 아직 도는 담당자에게는 돌려보내 그 담당자가 지금 기본 브랜치로 다시 대조한다. | 기본 브랜치가 움직였다는 어긋남이면 돌려보내기 전에 <기준> 의 「건너뛰기 기준」 을 본다. 건너뛰면 그 파일의 「건너뛸 때」 대로 한 뒤 같은 `check` 에 `--judged-base <판단에 쓴 기본 브랜치 커밋 40자>` 를 붙여 다시 돌린다. 건너뛸 수 없으면 아직 도는 담당자에게 돌려보내 그 담당자가 지금 기본 브랜치로 다시 대조한다. |
| 〃 | 결과를 받아 그 담당자를 닫은 뒤 기본 브랜치가 움직이면(대조가 「다시 대조」 를 내면) 리더가 직접 다시 대조하지 않고 새 담당자를 `--mode recheck` 로 보낸다. | 결과를 받아 그 담당자를 닫은 뒤 기본 브랜치가 움직였을 때도 기준을 먼저 본다. 건너뛸 수 없으면 리더가 직접 다시 대조하지 않고 새 담당자를 `--mode recheck` 로 보낸다. |
| 〃 · `conducting-manual.md` | 바탕을 기본 브랜치로 바꾼 직후, 머지 명령을 준비하기 전에 | 바탕을 기본 브랜치로 바꾼 직후, 머지를 묻기 전에 |
| `conducting-step-5.md` | `  - 남의 고침 확인: team 형식이면` | `  - 남의 고침 확인(머지를 묻기 전과 머지하기 직전 — 미리 승인받은 PR 도): team 형식이면` |
| 〃 | 그 가운데 리더가 쓰지 않은 고침이 있으면 머지 명령 줄을 내지 않고 사용자에게 알린다. | 그 가운데 리더가 쓰지 않은 고침이 있으면 머지하지 않고 사용자에게 알린다. |
| 〃 · `conducting-manual.md` | 확인하지 못하면 스위트 대조를 다시 돈다 | 확인하지 못하면 「건너뛰기 기준」 을 보고 건너뛸 수 없을 때 스위트 대조를 다시 돈다 |
| 〃 · `conducting-manual.md` | 머지 명령 줄만 준비하고 머지는 사용자가 한다. | 사용자가 PR 마다 승인하고 리더가 머지한다 — <기준> 의 「승인과 머지」 대로 한다. |
| `conducting-step-6.md` | 머지를 확인하면(상태 계산의 「머지됨」) 열린 에픽 브랜치마다 다시 대조한다 — | 머지를 확인하면(상태 계산의 「머지됨」) 먼저 <기준> 의 「머지 뒤 확인」 을 한다. 그다음 열린 에픽 브랜치마다 같은 파일의 「건너뛰기 기준」 을 보고, 건너뛸 수 없는 브랜치만 다시 대조한다 — |
| `conducting-manual.md` 6 | 열린 에픽 브랜치에는 기본 브랜치를 merge 하고 대조(8)를 다시 돈다 — | 머지를 확인하면 <기준> 의 「머지 뒤 확인」 을 한다. 열린 에픽 브랜치마다 그 파일의 「건너뛰기 기준」 을 보고, 건너뛸 수 없으면 기본 브랜치를 merge 하고 대조(8)를 다시 돈다 — |
| 〃 6 | 그 설계문서의 번호 대조 · AC 보고로 확인한다. 머지는 사용자가 한다. | 그 설계문서의 번호 대조 · AC 보고로 확인한다. 머지는 사용자가 승인하고 리더가 한다. |
| 〃 8 | 기본 브랜치가 움직이면 다시 돈다. | 기본 브랜치가 움직이면 <기준> 의 「건너뛰기 기준」 을 보고, 건너뛸 수 없으면 다시 돈다. |
| `conducting.md` | 닿는 일을 청하면 그대로 하지 않고 사용자에게 보이고 묻는다. | (그 뒤에 잇는다) 머지 차례가 왔다는 글이면 순서 목록과 PR 상태를 직접 확인한 뒤 이어 가도 된다. 그 글을 머지 승인으로 읽지 않는다. |
| `conductor-dispatch.md` | 세션을 닫기 전에, 머지 명령 줄을 내기 전에. | 세션을 닫기 전에, 머지를 묻기 전과 머지하기 직전에(미리 승인받은 PR 도). |
| `conductor-remote.md` | 세션을 닫기 전 · 머지 명령 줄을 내기 전에 | 세션을 닫기 전 · 머지를 묻기 전 · 머지하기 직전에 |

- [ ] **Step 5: 통과하는 것을 본다**

Run: Step 2 의 셋과 `test_conducting_loop.sh` · `test_gh_single_door.sh`, 그리고 `cd plugins/spec-distill/tests && python3 test_merge_prep.py DocLocks`. 서로 기대지 않으니 함께 돌린다.
Expected: ✗ 없음 · 모두 종료 코드 0

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/references plugins/spec-distill/tests
git commit -m "feat(spec-distill): 다시 대조하기 전에 건너뛸 수 있는지 보고 승인받아 머지한다"
```

### Task 4: 틀 · team 형식 · 그 밖의 문서

AC7 · AC8 · AC14

**Files:**
- Modify: 아래 표의 파일(`plugins/spec-distill/` 아래)
- Test: 있는 것만 돌린다

**Interfaces:**
- Consumes: Task 2 의 절 이름

- [ ] **Step 1: 문장을 바꾼다**

| 파일 | 찾을 글 | 새 글 |
|---|---|---|
| `references/conducting-team.md` | 머지는 사용자가 직접 하는 걸음이다. | 머지는 사용자가 승인하고 리더가 한다. |
| 〃 | 없음 — 사용자가 머지로 답한다 | 없음 — 사용자가 머지 승인으로 답한다 |
| 〃 | 마지막 문인 머지를 사용자가 한다. | 마지막 문인 머지를 사용자가 승인한다. 미리 받은 승인으로 머지해도 되는 때는 `<SD>/references/merge-order.md` 의 「승인과 머지」 에 있다. |
| 〃 | 기본 걸음표에서 사람이 하는 마지막 걸음은 머지다 | 기본 걸음표에서 사람의 마지막 몫은 머지 승인이다 |
| `skills/epic-conductor/references/merge-prep.md` | 머지는 사용자가 한다 — 너도 리더도 머지 명령 줄을 돌리지 않는다. | 머지는 사용자가 승인하고 리더가 한다 — 너는 머지 명령을 돌리지 않는다. |
| 〃 | 리더가 기본 브랜치가 움직였다는 어긋남 줄을 돌려보내면(아직 도는 동안) | 리더가 건너뛸 수 없다고 보고 기본 브랜치가 움직였다는 어긋남 줄을 돌려보내면(아직 도는 동안) |
| 〃 | 통합 리뷰(2)는 앞 PR 이 이 PR 의 통합 리뷰 뒤에 바뀌었거나 그 합치기에서 이 PR 이 고친 파일이 함께 바뀌었을 때만 다시 돈다 — 다시 돌면 | 통합 리뷰(2)를 다시 돌지는 `<SD>/references/merge-order.md` 의 「통합 리뷰를 다시 돌지」 로 정한다 — 다시 돌면 |
| 〃 | 다시 도는 것은 앞 PR 이 이 PR 의 통합 리뷰 뒤에 바뀌었거나 1 에서 합칠 때 이 PR 이 고친 파일이 함께 바뀌었을 때다 — 그 밖이면 다시 돌지 않는다. | `<SD>/references/merge-order.md` 의 「통합 리뷰를 다시 돌지」 로 정한다(합치기는 1 의 것이다). |
| `references/conductor-state-branch.md` | 머지 전 확인은 지금 절차 그대로이고 머지는 사용자가 한다. | 머지 전 확인은 지금 절차 그대로이고 머지는 사용자가 승인한다. |
| `references/redecompose.md` | 머지는 사용자가 한다. | 머지는 사용자가 승인한다. |
| `references/deferrals.md` | 로드맵 수정 PR 의 머지는 사용자가 한다. | 로드맵 수정 PR 의 머지는 사용자가 승인한다. |
| `references/team-files.md` | 머지는 사용자가 하므로 | 머지는 사용자가 승인하므로 |
| `templates/roadmap-template.md` | - 머지는 사용자가 한다. | - 머지는 사용자가 승인한다. |
| `README.md` | 지금 절차 그대로이고 머지는 사용자가 합니다. | 지금 절차 그대로이고 머지는 사용자가 승인합니다. |

- [ ] **Step 2: `skills/roadmap-draft/references/pr-merge.md` 에 문단을 더한다**

`1. **PR 열기.**` 줄 앞에 빈 줄로 나눈 한 문단이다. 에픽 하나짜리 길(`references/single-roadmap.md`)은 2 의 질문을 건너뛰고 3 으로 가므로 2 안에 두지 않는다. 펜스와 판결 줄은 고치지 않는다. 기본 브랜치 테스트를 백그라운드로 띄우는 것은 이 계획이 정한 것이다. 리더를 부르는 일이 그 테스트를 기다리지 않게 한다.

> **순서와 머지 뒤 확인.** 3 의 머지 펜스를 돌리기 전에(2 에서 물으면 그 질문 앞에) `${CLAUDE_PLUGIN_ROOT}/references/merge-order.md` 를 읽고 순서 목록을 본 뒤, 그때의 기본 브랜치 끝을 적어 둔다. 머지가 확인되면 「머지 뒤」 의 갈래로 가기 전에 그 파일의 「머지 뒤 확인」 을 한다. 기본 브랜치의 전체 테스트가 필요하면 백그라운드로 띄우고 갈래를 잇는다.

- [ ] **Step 3: 남은 문장이 없는지 본다**

Run: `git grep -nE '머지는 사용자가 (한다|합니다|하므로|직접)|머지 명령 줄|리더도 머지|기본 브랜치가 움직이면 다시 돈다' -- plugins/spec-distill ':!*/tests/*' ':!*CHANGELOG.md'`
Expected: 출력 없음. 이어서 `git grep -n '직접 머지' -- plugins/spec-distill ':!*/tests/*' ':!*CHANGELOG.md'` 를 읽어, 남은 것이 사용자가 고르는 「직접 머지」 선택지와 머지하지 못했을 때의 안내뿐인지 본다.

- [ ] **Step 4: 관련 테스트를 돌린다**

Run: `plugins/spec-distill/tests/` 의 `test_finish_pr_merge.sh` · `test_roadmap_draft_skill.sh` · `test_conducting_loop.sh` · `test_repo_literals.sh` · `test_team_docs.py` · `test_team_files.py` · `test_deferrals_reference.py` · `test_conductor_state_branch_docs.py` · `test_single_roadmap_reference.py` · `test_merge_prep.py`
Expected: 모두 종료 코드 0. `test_finish_pr_merge.sh` 는 고치지 않은 채 통과한다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill
git commit -m "feat(spec-distill): 머지를 사용자의 승인과 리더의 실행으로 적는다"
```

### Task 5: 이 레포의 문서와 머지 명령 · 상태 계산

AC9 · AC10

**Files:**
- Modify: `CLAUDE.md` · `docs/git-workflow/pr-process.md` · `tools/release/merge_pr.py`
- Test: `plugins/spec-distill/tests/test_team_tasks.sh`

- [ ] **Step 1: 따로 선 브랜치 테스트를 쓴다**

`test_team_tasks.sh` 의 `n_blocks="$(…)"` 줄 뒤에 더한다. 코드는 고치지 않으므로 처음부터 통과하는 것이 맞다. 과제 폴더가 있는 브랜치를 알아채는 짝은 바로 아래 있는 `fix-typo` 단언이다.

```bash

# ── 따로 선 원격 브랜치(머지 순서 목록)는 과제도 알림도 더하지 않는다 ──────
cp "$T/s.json" "$T/before.json"
printf '| PR | 세션 | 테스트 | 이유 |\n|---|---|---|---|\n' > "$T/order.md"
ob="$(g hash-object -w "$T/order.md")" && ot="$(printf '100644 blob %s\tmerge-order.md\n' "$ob" | g mktree)" \
  && oc="$(g commit-tree "$ot" -m "머지 순서 목록")" && g push -q origin "${oc}:refs/heads/merge-order" && g fetch -q origin && again || failed "merge-order"
assert_eq "$(g rev-parse refs/remotes/origin/merge-order)" "$oc" "따로 선 브랜치: 원격 브랜치가 섰다(아래 단언이 공허하지 않다)"
assert_eq "$RC · $(python3 -I -c 'import json, sys
a, b = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:])
print(sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)))' "$T/before.json" "$T/s.json")" "0 · []" "따로 선 브랜치: 상태 보고가 그대로다"
```

- [ ] **Step 2: 돌린다**

Run: `bash plugins/spec-distill/tests/test_team_tasks.sh`
Expected: 종료 코드 0. 「따로 선 브랜치」 두 줄이 ✓

- [ ] **Step 3: 이 단언이 실패할 수 있는지 한 번 본다**

`cp "$T/s.json" "$T/before.json"` 줄 뒤에 `newjob probe fix/probe && g push -q origin fix/probe || failed probe` 를 잠깐 넣고 돌린다.
Expected: 「상태 보고가 그대로다」 가 ✗ 이고 달라진 칸에 `jobs` 가 든다. 본 뒤 그 줄을 지운다.

- [ ] **Step 4: 문서와 멈춤 글을 바꾼다**

| 파일 | 찾을 글 | 새 글 |
|---|---|---|
| `CLAUDE.md` | - PR: merge commit, `docs/git-workflow/pr-process.md` 참고 | (그 아래 한 줄) - 머지 순서: 전체 테스트를 시작하기 전과 머지하기 전에 `merge-order` 브랜치의 순서 목록을 본다. 보는 법과 전체 테스트를 건너뛰는 기준은 [`merge-order.md`](plugins/spec-distill/references/merge-order.md) 에 있다. |
| `pr-process.md` | ## Merge Strategy | (그 아래 한 문단) 전체 테스트를 시작하기 전과 머지하기 전에 `merge-order` 브랜치의 순서 목록을 본다. 보는 법 · 앞지르기 · 머지 뒤 확인은 [`merge-order.md`](../../plugins/spec-distill/references/merge-order.md) 에 있다. |
| 〃 | 3. 올린 그 커밋으로 전체 테스트를 돌린다. | 3. 올린 그 커밋으로 전체 테스트를 돌린다. 앞서 새 실패 없이 끝난 전체 테스트가 있으면 [`merge-order.md`](../../plugins/spec-distill/references/merge-order.md) 의 「건너뛰기 기준」 으로 다시 돌릴지 정한다. |
| 〃 | \| main 이 앞서 있다 \| 2 부터 다시 한다. 전체 테스트도 다시 돌린다 \| | \| main 이 앞서 있다 \| 2 부터 다시 한다. 전체 테스트를 다시 돌릴지는 3 의 기준으로 정한다 \| |
| `merge_pr.py` | `--sync` 로 맞추고 전체 테스트를 다시 돌린 뒤 부른다 | `--sync` 로 맞추고, 전체 테스트를 다시 돌릴지 pr-process.md 의 3 으로 정한 뒤 부른다 |

- [ ] **Step 5: 머지 명령의 테스트를 돌린다**

Run: `for t in test_merge.py test_merge_failures.py test_sync.py; do ( python3 tools/release/$t > /dev/null 2>&1; echo "$t $?" ) & done; wait`
Expected: 모두 0. 2분 넘게 걸릴 수 있으니 백그라운드로 띄운다.

- [ ] **Step 6: 커밋**

```bash
git add CLAUDE.md docs/git-workflow/pr-process.md tools/release/merge_pr.py plugins/spec-distill/tests/test_team_tasks.sh
git commit -m "docs(git): 전체 테스트와 머지 전에 순서 목록을 보게 한다"
```

### Task 6: GitHub 에서 확인하고 마무리

AC11 · AC12 · AC13

**Files:**
- Modify: `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: 지시서의 명령을 임시 브랜치에서 돌린다**

`merge-order.md` 의 명령에서 브랜치 이름만 `merge-order-try` 로 바꾼다. 목록의 줄은 PR 번호와 「시험」 만 적는다.

1. 있는지 보기 — 종료 코드 2 여야 한다. 0 이면 그 이름이 이미 쓰이고 있으니 다른 이름을 쓴다.
2. 처음 만들기 — 다시 1 을 돌려 0 인지 본다.
3. 읽기 — sha 와 표가 나온다.
4. 쓰기 — 한 줄을 더하고 다시 읽어 그 줄이 있는지 본다.
5. 3 에서 읽은 옛 sha 로 다시 쓰기 — 거절된다. 다시 읽어 목록이 4 의 것 그대로인지 본다.
6. 지우기 — `git push origin --delete merge-order-try`. 1 을 돌려 2 인지 본다.

여섯의 종료 코드와 5 의 거절 글을 PR 본문에 적는다. 명령이 적힌 대로 되지 않으면 `merge-order.md` 를 고치고 처음부터 다시 한다.

- [ ] **Step 2: CHANGELOG 를 적는다**

`## [Unreleased]` 에 적는다. `plugin.json` 의 판은 고치지 않는다. 머지할 때 `--bump spec-distill=minor` 다.

- Added — 머지 순서 목록과 건너뛰기 기준(`references/merge-order.md`) · `merge_prep.py check --judged-base`
- Changed — 사용자가 승인하고 리더가 머지한다. 기본 브랜치가 움직이면 다시 대조하기 전에 건너뛸 수 있는지 본다

- [ ] **Step 3: 확인하고 커밋한다**

Run: `git diff --quiet origin/main -- plugins/spec-distill/tests/test_gh_single_door.sh plugins/spec-distill/tests/test_finish_pr_merge.sh && bash plugins/spec-distill/tests/test_gh_single_door.sh > /dev/null; echo $?` 와 `bash shared/tests/test_changelog_integrity.sh > /dev/null; echo $?`
Expected: 둘 다 0

```bash
git add plugins/spec-distill/CHANGELOG.md
git commit -m "docs(spec-distill): 머지 조율을 CHANGELOG 에 적는다"
```

## 마지막 리뷰와 PR

- 고른 실행 방식의 마지막 전체 리뷰에 설계문서의 AC1–AC14 를 싣는다. AC 마다 `AC1: 구현됨 — 근거` 꼴로 한 줄씩 보고하게 하고(판정은 구현됨 · 미룸 · 빠짐), 그 보고를 git 이 추적하지 않는 파일에 적는다.
- 그 리뷰에 셋을 더 묻는다. 설계문서 「있는 것 검토」 가 고른 것을 썼는지. `merge-order.md` 만 읽은 로드맵 없는 세션이 목록 보기부터 머지 뒤 확인까지 갈 수 있는지. 기준을 다른 문서에 옮겨 적은 곳이 있는지.
- 미룸 · 빠짐은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. PR 을 만들기 전에 `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 사용자에게 보인다.
- 하위 agent 마다 `model_tier.py tier <등급> --leader <리더 모델>` 이 낸 모델과 추론 강도를 싣는다.
- 전체 테스트는 PR 을 연 뒤 `pr-process.md` 의 차례대로 한 번 돌린다. 머지는 사용자가 승인한다.
