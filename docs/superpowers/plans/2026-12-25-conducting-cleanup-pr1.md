# 지휘 정비 PR 1 — 상태 브랜치와 새 형식 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 리더 상태 브랜치의 스크립트가 틀린 정보를 내거나 규칙 · 대기 줄 기록을 잃는 결함을 처분표의 「PR 1」 행대로 고친다.

**Architecture:** 고침은 지금 있는 함수 안에서 한다. 새 모듈은 하나다 — 규칙 사본과 출발 기록(`rules-base.md`)을 읽고 합치는 계산을 `rules_copy.py` 에 두고, 다시 얹기(`conductor_branch._replay`)와 판정(`leader_seat._rules_state`)이 함께 쓴다. 원격에 올라간 끝은 받아 둔 추적 ref 로만 알고, 네트워크는 `sync` 와 대기 줄 쓰기만 쓴다.

**Tech Stack:** Python 3.9 표준 라이브러리 · git 배관 명령 · `unittest`(임시 레포와 bare 원격)

**Spec:** `docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md`. 범위는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md` 의 「PR 1」 행이다. 둘 다 이 계획의 구현이 고치지 않는다 — 틀린 것을 찾으면 결과 파일에 적는다.

## Global Constraints

- `SD` 는 `plugins/spec-distill` 이다. 명령은 모두 이 worktree 의 뿌리에서 돌린다. 브랜치는 `feature/stale-conducting` 이다.
- 테스트를 만지기 전에 `docs/testing.md`, `plugins/` 아래를 만지기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 고치기 직전에 그때의 코드에서 결함을 다시 재현한다. 과제의 「재현」 걸음이 그것이다. 재현되지 않으면 고치지 않고 까닭을 결과 파일에 적는다(사용자 2026-12-25).
- 테스트를 지우거나 합치거나 줄이지 않는다. 그런 일이 생기면 멈춰 물음 파일로 알린다. 아래 표가 정한 기대값 고침만 한다.
- 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 테스트를 새로 더하지 않는다. 이 계획의 거절 글과 알림의 글자는 예다. 사실과 할 일이 들어 있으면 된다. 테스트는 종료 코드 · 파일 · ref · 기계 상태를 본다.
- `plugin.json` 의 판은 올리지 않는다. PR 1 은 spec-distill 설치본만 바꾼다. `plugins/spec-distill/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- `"python3"` 리터럴 금지 · 파일을 열 때 `encoding` 명시 · Python 3.9 문법만.
- 로드맵 · 이슈 · push · PR · 머지는 리더와 사용자의 몫이다.
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩 돌린다. 앞에 `TMPDIR=<레포 밖의 임시 폴더>` 를 둔다. 레포 안의 `TMPDIR` 에서는 몇 칸이 거짓으로 실패한다. `tools/suite/run-all.sh` 에 목록을 주어 돌리면 「목록을 읽지 못했다」 는 알림이 없는지 먼저 본다(나오면 전체가 돈다).
- 전체 스위트는 구현 중에 돌리지 않는다. 머지 전에 리더가 한 번 돌린다. 꼭 돌려야 하면 이 꼴로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <담당자> --wait 1800 -- bash -c '<스위트 명령>'`
- 금지: 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 이 레포의 기계 상태 「확인한 끝」 절과 상태 브랜치 쓰기(시험은 임시 레포에서만). 커밋은 pathspec 으로 한다.
- 커밋 글: 한국어 Conventional Commits, `Spec: docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md` 줄, 그 아래 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`. 아래 과제의 커밋 걸음은 제목만 적는다.
- 하위 agent 에게 보내는 글에는 위 스위트 줄 · 금지 줄과 `리더 모델: Opus 5.6` 을 그대로 싣는다. 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 로 읽은 model · effort 를 Agent 호출에 함께 싣는다. skill 의 cheapest · fast · cheap 은 standard, standard · mid-tier 는 strong, most capable 은 top 으로 읽는다. light 는 사람이 말한 일에만 쓴다. 읽지 못하면 두 칸을 빼고 사유 줄을 보인다.

## Review Focus

- 사본이 이미 있던 자리에서 더한 규칙 줄이 올라가지 못한 사이 원격의 사본이 지워졌다(머지 뒤 `sync`, 남의 `rules-reset`) → 다시 얹어도 기존 규칙이 모두 남아야 한다. 지금은 더한 줄 하나만 남는다(2026-12-25 재현). Task 4
- 확인이 거절된 바로 그 분에 `sync` 를 다시 부른다 → STATUS 글이 글자까지 같아 새 커밋이 없어도 로컬 끝은 올라가야 한다. Task 2
- 표지를 쥐지 않은 세션이 새로 받은 레포에서 대기 줄을 더하거나 지운다 → 5 로 거절되고, 로컬 상태 브랜치도 생기지 않아야 한다. Task 7
- 큰 고침에 남이 심은 제어 글자가 들었다 → 파일에도 보이는 표기로 적혀야 한다. 리더가 그 파일을 읽는다. Task 5
- 다른 로드맵이 `로드맵 밖(<긴 지시문>)` 을 올렸다 → 이름의 꼴이 아니면 화면에 싣지 않고 「읽지 못한 줄」 로 세어야 한다. Task 10

## 파일과 겹침

| 파일 | 맡는 일 | 고치는 과제 |
|---|---|---|
| `SD/scripts/rules_copy.py`(새로) | 규칙 파일이 있는지 읽기 · 출발 기록 읽기와 합치기 · 사본 다시 얹기 | 3 · 4 |
| `SD/scripts/leader_seat.py` | 확인한 끝 · 판정 · 보고 · 대기 줄 자리 · 브랜치 이름 | 2 · 3 · 5 · 6 · 7 · 8 |
| `SD/scripts/conductor_branch.py` | 올리기 · 다시 얹기 · 받아 오기 · 가리기 | 2 · 4 · 6 · 7 · 8 · 9 |
| `SD/scripts/conductor_status.py` | `sync` · `waiting` · `show` | 2 · 9 · 10 |
| `SD/scripts/conductor_ledger.py` | 대기 줄 명령 · 보고 파일 | 5 · 6 · 7 |
| `SD/scripts/conductor_state.py` | 질문 칸의 꼴 · 원장 판정 읽기 | 10 · 11 |
| `SD/scripts/workflow_superpowers.py` | 판정 줄 규칙 · 줄 나누기 | 11 |
| `SD/references/conductor-state-branch.md` | 리더의 절차 | 2 · 5 · 6 · 7 · 8 · 9 · 10 |

Task 2 – 10 은 파일이 겹친다. 차례대로 한다. Task 11 은 Task 10 과 `conductor_state.py` 만 겹치고 함수가 다르다. 나머지 과제와는 겹치지 않아, Task 10 뒤라면 언제 해도 된다. Task 12 는 Task 1 – 11 과 파일이 겹치지 않는다.

## AC 의 몫

| AC | 어디 |
|---|---|
| AC1 – AC7 | 이 계획의 Task 2 – 11 |
| AC17 | Task 12. #526 이 머지돼 있을 때만이다. 아니면 작은 PR `feature/stale-conducting-team-fixes` 의 몫이다 |
| AC16 | 두 PR 에 걸친다. PR 1 에서는 「PR 1」 행마다 고친 커밋이 있는지까지 본다(Task 13). PR 번호는 PR 이 열린 뒤 리더가 처분표에 적는다 |
| AC8 · AC9 · AC10 · AC11 · AC12 · AC13 · AC19 · AC20 | PR 2 앞부분의 버그다. 고칠 파일 여럿을 #526 · #534 · #495 · 자원 정리 브랜치가 고치는 중이라 그 머지를 기다린다. 기다리지 않아도 되는 것(AC10 · AC19 · AC20)도 PR 1 을 키우지 않으려고 PR 2 에 둔다 — 설계의 「방법」 이 정했다 |
| AC14 · AC15 · AC18 | PR 2 뒷부분의 글 · 테스트 · 옛 자료 읽기 정리다. AC15 는 사용자가 테스트 표를 따로 승인해야 시작한다 |

`check_bundle_coverage.py --plan` 이 AC8 – AC15 · AC18 – AC20 을 빠졌다고 알리는 것은 이 표대로다.

---

### Task 1: 다시 확인

**Files:** 고치지 않는다. 결과는 결과 파일에 적는다.

- [ ] **Step 1: 기준이 바뀌었는지 본다**

Run: `git fetch origin main && git log --oneline e42e27c1c..origin/main -- plugins/spec-distill shared docs/testing.md docs/plugin-authoring.md && git status --short`
Expected: 2026-12-25 에는 비어 있었다. 줄이 있으면 이 계획이 고치는 파일을 건드렸는지 본다.

- [ ] **Step 2: 설계가 든 자리가 그대로인지 연다**

`leader_seat.py` 의 `confirm_at` · `settle` · `_rules_state` · `pending_on_branch` · `_check_branch_name` · `_foreign_report`, `conductor_branch.py` 의 `_line_edit` · `_replay` · `_undo_write` · `ensure` · `_state_tails` · `ABSOLUTE_RE`, `conductor_status.py` 의 `sync` · `waiting_add` · `version_claims` · `_waiting_rows`, `conductor_ledger.py` 의 `c_add` · `c_drop` · `_flush_seat` · `c_pending`, `workflow_superpowers.py` 의 `ruling_said`. 설계의 「지금」 칸과 다르면 멈춰 보고한다.

- [ ] **Step 3: 앞선 PR 의 상태를 적는다**

Run: `for n in 526 536 538 545; do gh pr view $n --json number,state,mergedAt; done`
#526 이 `MERGED` 면 Task 12 를 한다. 아니면 Task 12 를 건너뛰고, ⑨ 와 새-2 가 작은 PR 로 간다고 결과 파일에 적는다. 나머지 PR 은 기다리지 않는다.

---

### Task 2: 확인한 끝은 올라간 데까지만 적는다 (AC1)

처분표 54-RC4 ① 과 「계획이 받는다」 `3989d732#r3.1`.

**Files:**
- Modify: `SD/scripts/leader_seat.py`(`confirm_at` 100 · `_reset` 234 · `confirm` 596 · `settle` 634)
- Modify: `SD/scripts/conductor_branch.py`(`seen_tip` 386 옆 · `_write_attempts` 869)
- Modify: `SD/scripts/conductor_status.py`(`sync`)
- Modify: `SD/references/conductor-state-branch.md`(확인하는 걸음 3 · 종료 코드 표 118 · 105행)
- Test: `SD/tests/test_leader_seat.py`(`Confirm` 클래스) · `SD/tests/test_conductor_status.py`

**Interfaces:**
- Produces `conductor_branch.tracked_tip(root, name: str) -> Optional[str]` — 받아 둔 `refs/remotes/origin/conductor/<이름>` 의 끝. 네트워크를 쓰지 않는다.
- Produces `conductor_branch.push_local(root, roadmap_rel: str, session: str) -> Result` — 새로 쓸 것 없이 로컬 끝만 올린다. 거절되면 지금의 다시 얹기를 탄다.
- Produces `leader_seat.uploaded_end(root, name: str, tip: str) -> Optional[str]` — `tip` 가운데 올라간 끝. 모르면 `None`.
- Changes `leader_seat.confirm_at(root, roadmap_rel, session, tip) -> Recorded`, `class Recorded(NamedTuple): end: Optional[str]; notes: tuple`. `end` 는 절에 실제로 적혀 있는 끝이고, 몰라서 옮기지 않았으면 `None` 이다. `settle` 의 서명은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_leader_seat.py · Confirm
    def offline(self):
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        return lambda: self.g("remote", "set-url", "origin", url)

    def tracked(self):
        return self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA)

    def test_an_end_recorded_while_unpushed_does_not_block_the_next_confirm(self):
        def by_sync():
            CST.sync(str(self.w), rm(ALPHA), SID)

        def by_confirm():
            self.write({self.team.status: "s1\n"})
            LS.confirm(str(self.w), rm(ALPHA), SID, self.tip())

        def by_reset():
            LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        for n, record in enumerate((by_sync, by_confirm, by_reset)):
            with self.subTest(record.__name__):
                if record is by_reset:
                    self.foreign_edit("rules%d" % n)
                back = self.offline()
                record()
                self.assertEqual(TS.trust_of(self.rows())[0], self.tracked())
                back()
                self.foreign_edit("o%d" % n, {self.team.status: "남 %d\n" % n}, fetch=False)
                self.write({self.team.status: "다시 %d\n" % n})
                self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID)[1][0], LS.NOTHING_TO_CONFIRM)

    def test_confirm_records_the_shown_commit_even_when_the_local_branch_is_behind(self):
        theirs = self.foreign_edit()
        self.assertNotEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA), theirs)
        self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID, theirs)[0], theirs)
        self.assertEqual(TS.trust_of(self.rows()), (theirs, frozenset()))

    def test_confirm_without_a_known_uploaded_end_is_one_and_moves_nothing(self):
        self.foreign_edit()
        LS.catch_up(str(self.w), ALPHA, self.tip())
        self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
        before = self.rows()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", self.tip())
        self.assertEqual((rc, self.rows()), (1, before), out)
        self.assertIn("sync", out)

    def test_the_recorded_line_names_the_end_that_was_written(self):
        back = self.offline()
        tip = self.write({self.team.rules: TEAM_RULE + "\n- 내 줄\n"}).commit
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", tip)
        self.assertEqual(rc, 0, out)
        self.assertIn(LS.CONFIRMED % self.tracked(), out)
        self.assertNotIn(LS.CONFIRMED % tip, out)
        self.assertIn((tip, "씀"), [(r["끝"], r["까닭"]) for r in self.rows()])
        back()

    def test_the_recorded_end_never_moves_back(self):
        old = self.tracked()
        new = self.write({self.team.status: "y\n"}).commit
        LS.confirm(str(self.w), rm(ALPHA), SID, new)
        self.g("update-ref", "refs/remotes/origin/conductor/" + ALPHA, old)
        self.write({self.team.status: "z\n"})
        self.g("update-ref", "refs/remotes/origin/conductor/" + ALPHA, old)
        self.assertEqual(LS.confirm_at(str(self.w), rm(ALPHA), SID, self.tip()).end, new)

    def test_without_origin_the_local_end_is_recorded(self):
        self.g("remote", "remove", "origin")
        tip = self.write({self.team.status: "y\n"}).commit
        self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID, tip)[0], tip)

    def test_an_unchanged_sync_pushes_what_is_left_behind(self):
        now = datetime.datetime(2026, 12, 25, 10, 0, tzinfo=datetime.timezone.utc)
        CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        back = self.offline()
        self.write({self.team.path("note.md"): "n\n"})
        back()
        self.g("push", "-q", "origin", ":refs/heads/conductor/" + ALPHA)
        for ref_there in (True, False):
            if not ref_there:
                self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
            out = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
            self.assertFalse(out.wrote)
            local = self.g("rev-parse", "refs/heads/conductor/" + ALPHA)
            self.assertEqual(self.g("ls-remote", str(self.o), "refs/heads/conductor/" + ALPHA).split()[0], local)
            self.assertEqual(self.tracked(), local)

    def test_sync_makes_the_tracking_ref_when_the_fetch_setting_skips_it(self):
        self.g("config", "remote.origin.fetch", "+refs/heads/trunk:refs/remotes/origin/trunk")
        self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
        CST.sync(str(self.w), rm(ALPHA), SID)
        self.assertEqual(self.tracked(), self.g("rev-parse", "refs/heads/conductor/" + ALPHA))
```

`import datetime` 을 테스트 파일 머리에 더한다.

- [ ] **Step 2: 재현한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k Confirm`
Expected: 새 테스트가 실패한다. 첫 테스트는 `LS.confirm` 이 `BranchError(1)` 「남의 고침을 재지 못했다 …」 를 던지거나 적힌 끝이 추적 ref 와 다르다. `test_confirm_records_the_shown_commit_even_when_the_local_branch_is_behind` 와 `test_without_origin_the_local_end_is_recorded` 는 지금도 통과한다 — 고친 뒤에도 지켜야 할 동작이다.

- [ ] **Step 3: `uploaded_end` 와 `confirm_at` 을 고친다**

`uploaded_end` 의 규칙:

| `CB._origin_exists` · 추적 ref | 값 |
|---|---|
| origin 없음(`False`) | `tip` |
| 알 수 없음(`None`) · 추적 ref 없음 · `rev-list` 실패 | `None` |
| `rev-list -1 <추적>..<tip>` 이 비었다 | `tip` |
| `rev-list -1 <tip>..<추적>` 이 비었다 | 추적 ref 의 끝 |
| 둘 다 비지 않았다 | `None` |

`confirm_at` 은 그 끝 E 를 적는다. 지금 적힌 「확인」 끝이 E 의 자손이면 그 끝을 그대로 둔다. 적은 끝 뒤 `<적은 끝>..<tip>` 에 든 `씀` 줄은 남기고 나머지 줄은 지운다. E 가 `None` 이면 절을 건드리지 않고 `end=None` 과 알림 한 줄을 낸다.
`settle` 의 접는 갈래도 같은 함수를 쓴다. E 가 `None` 이면 알림을 `notes` 에 더하고, 버려진 `씀` 줄만 지우는 지금 갈래로 간다.
`_reset` 은 `end` 가 `None` 이면 `RESET_DONE` 앞에 그 알림을 둔다. 종료 코드는 그대로다.
`confirm --confirmed` 는 `end` 가 `None` 이면 `BranchError(1)` 이고, 글에 `sync` 로 올린 뒤 같은 확인을 다시 부르라고 적는다. 아니면 `(end, notes + (CONFIRMED % end,))` 를 내고, `end` 가 받은 끝과 다르면 아직 올라가지 않은 이 기계의 고침이 있다는 줄을 그 앞에 둔다.

- [ ] **Step 4: `sync` 를 고친다**

`push_local` 은 `_write_floor` 를 `edit=None, creating=False` 로 부르고, `_write_attempts` 가 그 꼴이면 바로 `_publish(root, team, None, message, None, built, own, None)` 로 간다.
`sync` 의 「달라진 것이 없다」 갈래는 origin 이 있고 추적 ref 가 없거나 로컬 끝을 담지 않으면 먼저 `push_local` 을 부른다. 다시 얹었으면(`onto` 가 있으면) STATUS 를 새 끝에서 다시 계산하는 보통 갈래로 이어 간다. 아니면 `push_local` 의 알림을 더해 지금처럼 끝낸다.
두 갈래 모두 `_settled` 앞에서, origin 이 있고 추적 ref 가 로컬 끝과 다르면 `CB._fetch` 를 한 번 부르고 실패 사유만 알림에 더한다.

- [ ] **Step 5: 통과를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py`
Expected: 모두 OK. 특히 `test_leader_seat.py` 의 591 · 701 · 706 · 772 · 799 · 811행과 `test_conductor_branch.py` 706행의 기대값을 고치지 않고 통과한다.

- [ ] **Step 6: 문서를 고친다**

`conductor-state-branch.md` 의 확인하는 걸음 3 에, 적히는 끝은 올라간 데까지이고 「확인한 끝을 기록했다」 가 실제로 적은 끝을 보인다고 적는다. 종료 코드 표에 「올라간 끝을 몰라 옮기지 않았다」 의 두 줄을 더한다: `confirm --confirmed` 는 1 — `sync` 로 올린 뒤 같은 확인을 다시 부르고, 「확인할 끝」 이 그대로면 사용자에게 다시 묻지 않는다. `sync` · `rules-reset` 은 0 — 보고에 옮긴다.

- [ ] **Step 7: 커밋** — `fix(spec-distill): 확인한 끝을 원격에 올라간 데까지만 적는다`

---

### Task 3: 규칙 파일이 없는 것과 읽지 못한 것을 가른다 (AC1)

처분표 54-RC4 ④.

**Files:**
- Create: `SD/scripts/rules_copy.py`
- Modify: `SD/scripts/leader_seat.py`(`RulesState` · `_base_commit` 262 · `_rules_state` 274 · `rules_branch` 의 갈라짐 거절) · `SD/scripts/conductor_status.py`(`sync` 의 갈라짐 알림)
- Test: `SD/tests/test_leader_seat.py`(`RulesState` 클래스)

**Interfaces:**
- Produces `rules_copy.BASE_HEAD` · `rules_copy.base_commit(root, text: Optional[str]) -> Optional[str]`(지금 `LS._base_commit` 의 규칙 그대로) · `rules_copy.At(NamedTuple): state: str; text: Optional[str]` · `rules_copy.at(root, commit: str, path: str) -> At`. `state` 는 `"있음"` · `"없음"` · `"읽지 못함"` 가운데 하나다.
- `leader_seat.BASE_HEAD` 는 `rules_copy.BASE_HEAD` 를 가리키는 이름으로 남긴다.
- Changes `leader_seat.RulesState` 의 끝에 `why: Optional[str] = None` 을 더한다. 「갈라짐」 의 까닭이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_leader_seat.py · RulesState
    def without_rules_file(self):
        self.g("rm", "-q", self.team.rules)
        self.g("commit", "-qm", "규칙 파일 없음")
        self.g("push", "-q", "origin", "trunk")

    def test_first_line_of_a_roadmap_without_a_rules_file_can_be_raised(self):
        self.without_rules_file()
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(self.state().verdict, "올릴 것")
        self.assertEqual(LS.rules_state(str(self.w / "docs"), rm(ALPHA), self.tip()).verdict, "올릴 것")
        self.put({self.team.rules: "- 다른 줄\n"})
        self.assertEqual(self.state().verdict, "갈라짐")

    def test_unreadable_rules_file_is_not_missing(self):
        self.without_rules_file()
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        real = CB.git

        def fail(root, *args, **kw):
            return (128, "", "fatal: 시험") if args[:1] == ("ls-tree",) else real(root, *args, **kw)
        with mock.patch.object(CB, "git", side_effect=fail):
            got = self.state()
        self.assertEqual((got.verdict, bool(got.why)), ("갈라짐", True))
```

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k RulesState`. Expected: 첫 테스트가 `'갈라짐' != '올릴 것'` 로 실패하고(2026-12-25 재현), 둘째는 `why` 가 없어 실패한다.

- [ ] **Step 3: 구현한다**

`rules_copy` 의 함수들은 `conductor_branch` 를 함수 안에서 가져온다. `conductor_branch` 가 이 모듈을 맨 위에서 가져오기 때문이다. `at` 은 `CB.read` 가 글을 내면 「있음」, 아니면 `ls-tree --full-tree <커밋> -- <경로>` 가 0 이고 출력이 비었을 때만 「없음」, 나머지는 「읽지 못함」 이다.
`_rules_state` 는 사본 없음 → 「없음」, 지금 글 == 사본 → 「같음」 을 먼저 본다. 그다음 기본 브랜치를 모르거나, 출발 커밋을 모르거나, 두 `at` 가운데 하나라도 「읽지 못함」 이면 `why` 를 채운 「갈라짐」 이다. 두 `at` 이 같으면(둘 다 없음 포함) 「올릴 것」, 다르면 「갈라짐」 이다.
`rules_branch` 의 거절과 `sync` 의 알림은 `why` 가 있으면 함께 낸다.

- [ ] **Step 4: 통과를 본다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py`, 그다음 새 스크립트가 걸리는 검사를 하나씩: `python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py`, `python3 plugins/quality-gates/tests/test_utf8_explicit.py`, `bash shared/tests/test_python_floor.sh`, `bash plugins/spec-distill/tests/test_check_brief.sh`, `bash shared/tests/test_no_new_duplication.sh`. Expected: 모두 통과. `test_unreadable_base_line_is_diverged` 는 그대로다.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 규칙 파일이 없던 로드맵의 첫 규칙 고침을 올릴 것으로 판정한다`

---

### Task 4: 규칙 사본을 다시 얹을 때 줄을 겹치지도 잃지도 않는다 (AC1)

처분표 54-RC4 ② 와 「계획이 받는다」 `7c441091#r3.1` · `62d33b33#r3.1` · `62d33b33#r3.2`.

**Files:**
- Modify: `SD/scripts/rules_copy.py` · `SD/scripts/conductor_branch.py`(`_line_edit` 680 · `_replay` 707)
- Test: `SD/tests/test_leader_seat.py`(새 클래스 `RulesReplay(TeamRepo)`)

**Interfaces:**
- Consumes: `rules_copy.at` · `rules_copy.base_commit`
- Produces `rules_copy.older(root, a: str, b: str) -> Optional[str]` — 같으면 그 커밋, 한쪽이 조상이면 그쪽, 아니거나 모르면 `None`(`rev-list` 로 본다).
- Produces `rules_copy.replayed(root, team, parent: Optional[str], commit: str, onto_copy: Optional[str], onto_base: Optional[str]) -> tuple` — 새 끝에 둘 (사본 글, 출발 기록 글).
- Changes `conductor_branch._line_edit(before, after, onto, once: bool = False)` — `once` 면 이미 있는 줄은 더하지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_leader_seat.py · RulesReplay(TeamRepo)
    X = "- [엑스] 엑스 줄 · 출처: a · 확인: b"
    Y = "- [와이] 와이 줄 · 출처: a · 확인: b"

    def build(self):
        super().build()
        self.m2 = self.clone("m2")
        self.claim(repo=self.m2)
        CB.ensure(str(self.m2), rm(ALPHA), SID)

    def apart(self, mine, theirs, between=None):
        """이쪽은 올리지 못한 채 mine, 저쪽은 theirs 를 하고 올린다. 그 뒤 이쪽이 다시 쓴다. (사본 줄들, 판정)."""
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        mine(str(self.w))
        self.g("remote", "set-url", "origin", url)
        if between:
            between()
        self.g("fetch", "-q", "origin", SPEC, repo=self.m2)   # 상태 브랜치만 — 기본 브랜치는 between 이 정한다
        theirs(str(self.m2))
        self.write({self.team.status: "다시\n"})
        tip = self.tip()
        return CB.read(str(self.w), tip, self.team.rules).splitlines(), LS.rules_state(str(self.w), rm(ALPHA), tip)

    def edit(self, **kw):
        return lambda root: LS.rules_edit(root, rm(ALPHA), SID, **kw)

    def status_only(self, root):
        CB.write(root, rm(ALPHA), SID, lambda base: {self.team.status: "남\n"}, "STATUS")

    def main_moves(self, files):
        def move():
            self.put(files)
            self.g("fetch", "-q", "origin", repo=self.m2)
        return move

    def test_the_same_line_added_on_both_sides_stays_once(self):
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.X))
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X], "올릴 것"))

    def test_a_rule_dropped_on_either_side_stays_dropped(self):
        lines, state = self.apart(self.edit(drop=TEAM_RULE), self.edit(add=self.X))
        self.assertEqual((lines, state.verdict), ([self.X], "올릴 것"))

    def test_a_rule_they_dropped_does_not_come_back(self):
        lines, state = self.apart(self.edit(add=self.X), self.edit(drop=TEAM_RULE))
        self.assertEqual((lines, state.verdict), ([self.X], "올릴 것"))

    def test_first_edit_onto_a_branch_without_a_copy_keeps_every_rule(self):   # 7c441091#r3.1
        lines, state = self.apart(self.edit(add=self.X), self.status_only)
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X], "올릴 것"))

    def test_later_edit_onto_a_branch_whose_copy_is_gone_keeps_every_rule(self):   # Review Focus 1
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)

        def reset(root):
            made = LS.rules_edit(root, rm(ALPHA), SID, reset=True).commit
            self.assertIsNone(CB.read(root, made, self.team.rules))   # 양성 대조 — 원격의 사본이 정말 없어졌다
        lines, _state = self.apart(self.edit(add=self.Y), reset)
        self.assertEqual(lines, [TEAM_RULE, self.X, self.Y])

    def test_two_first_lines_without_a_rules_file_both_stay(self):   # 62d33b33#r3.1
        self.g("rm", "-q", self.team.rules)
        self.g("commit", "-qm", "규칙 파일 없음")
        self.g("push", "-q", "origin", "trunk")
        self.g("fetch", "-q", "origin", repo=self.m2)
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y))
        self.assertEqual((sorted(lines), state.verdict), (sorted([self.X, self.Y]), "올릴 것"))

    def test_different_starts_keep_the_older_one(self):
        old = self.g("rev-parse", "origin/trunk")
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y), self.main_moves({"other.md": "x\n"}))
        self.assertEqual((state.base, state.verdict), (old, "올릴 것"))
        self.assertEqual(sorted(lines), sorted([TEAM_RULE, self.X, self.Y]))

    def test_rules_changed_between_the_starts_is_diverged_from_both_sides(self):
        changed = self.main_moves({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"})
        _lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y), changed)   # 내 쪽이 옛것
        self.assertEqual(state.verdict, "갈라짐")

    def test_rules_changed_before_my_start_is_diverged_too(self):   # 내 쪽이 새것 — 저쪽은 옛 기본 브랜치에서 출발한다
        self.put({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"})
        _lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y))
        self.assertEqual(state.verdict, "갈라짐")

    def diverged_from(self, start):   # 62d33b33#r3.2
        base = self.team.path(LS.RULES_BASE_FILE)

        def mine(root):
            self.write({self.team.rules: TEAM_RULE + "\n" + self.X + "\n", base: LS.BASE_HEAD + start + "\n"})
        lines, state = self.apart(mine, self.edit(add=self.Y))
        self.assertEqual(state.verdict, "갈라짐")
        self.assertEqual(sorted(lines), sorted([TEAM_RULE, self.X, self.Y]))
        self.assertIn(start, CB.read(str(self.w), self.tip(), base))

    def test_unrelated_starts_stay_diverged_with_both_named(self):
        self.diverged_from(self.g("commit-tree", "origin/trunk^{tree}", "-m", "관계없는 뿌리"))

    def test_an_unreadable_start_stays_diverged_with_both_named(self):
        self.diverged_from("e" * 40)
```

- [ ] **Step 2: 재현한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k RulesReplay`
Expected: `test_first_edit_onto_a_branch_without_a_copy_keeps_every_rule` 는 **지금도 통과한다**(2026-12-25 재현). 지금 코드는 처음 만든 커밋을 빈 글과 견줘 사본 전체를 더하기 때문이다. 이 결함은 설계의 새 견주기만 넣으면 생긴다. 이 테스트는 그것을 막는다. `test_rules_changed_…` 둘도 지금 통과한다 — 지금은 두 사본이 만나면 늘 「갈라짐」 이어서다. 나머지는 실패한다. `test_later_edit_…` 은 더한 줄 하나만 남는다(2026-12-25 재현).

- [ ] **Step 3: 구현한다**

`_replay` 는 바뀐 경로에 `team.rules` 나 `team.path("rules-base.md")` 가 있으면 두 경로를 고리에서 빼고 `rules_copy.replayed` 한 번으로 정한다. 다른 경로는 지금 그대로다. 대기 줄에는 `once` 를 쓰지 않는다.

```python
def replayed(root, team, parent, commit, onto_copy, onto_base):
    mine, my_base = read(commit, rules), read(commit, base)
    if mine is None:                      # 되돌리기(rules-reset) — 둘 다 지운다
        return None, None
    if onto_copy is None:                 # 얹을 자리에 사본이 없다 — 그 커밋의 것을 통째로 옮긴다
        return mine, my_base
    before = read(parent, rules) if parent else None
    if before is not None:                # 이미 있던 사본의 고침 — 출발 기록은 얹을 자리의 것
        return line_edit(before, mine, onto_copy, once=True), line_edit(read(parent, base), my_base, onto_base)
    start = base_commit(root, my_base)
    text = at(root, start, rules) if start else None
    if text is None or text.state == "읽지 못함":
        return line_edit(None, mine, onto_copy, once=True), both(onto_base, my_base)
    theirs = base_commit(root, onto_base)
    kept = older(root, theirs, start) if theirs else None
    return (line_edit(text.text, mine, onto_copy, once=True),
            BASE_HEAD + kept + "\n" if kept else both(onto_base, my_base))
```

`both(a, b)` 는 두 기록의 줄을 차례로 둔다. 한쪽에 줄이 없으면 그 자리에 `기본 브랜치 커밋: 알 수 없음` 한 줄을 둔다. 그래서 늘 두 줄 이상이고 `base_commit` 이 `None` 을 내 「갈라짐」 이 된다. 같은 커밋 두 줄도 합치지 않는다 — 읽지 못한 때는 한쪽이 뺀 줄이 되살아났을 수 있다.
`_rules_state` 의 `why` 는 기록에 줄이 둘 이상이면 그 줄들의 커밋을 댄다.

`test_conductor_branch.py` 714행 시험은 두 쪽 모두 출발 기록이 없다. 사본은 지금 기대 `- 저쪽 규칙` · `- 이쪽 규칙` 그대로이고, `rules-base.md` 에 「알 수 없음」 두 줄이 생긴다. 그 시험은 이 파일을 보지 않는다.

- [ ] **Step 4: 통과를 본다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py`. Expected: 모두 OK. `test_conductor_branch.py` 714 · 741 · 899행과 `test_leader_seat.py` 567행의 기대값을 고치지 않는다.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 규칙 사본을 다시 얹을 때 같은 줄을 겹치지 않고 기존 규칙을 지킨다`

---

### Task 5: 큰 고침은 파일로, 가르지 못한 때도 이 기계의 고침을 보인다 (AC2)

처분표 54-RC4 ⑤ · 36-RC8.

**Files:**
- Modify: `SD/scripts/conductor_ledger.py`(`resource_dir` 뒤 · `c_pending` 1942) · `SD/scripts/leader_seat.py`(`_foreign_report` 551 · `_unwritten_report` 574 · `confirm` 596)
- Modify: `SD/references/conductor-state-branch.md`(62 · 66 · 68행 · 표 120 · 136행) · `SD/tests/test_conductor_state_branch_docs.py`(238행의 문장)
- Test: `SD/tests/test_leader_seat.py`(`Confirm`) · `SD/tests/test_conductor_ledger.py`(`PendingSeat`)

**Interfaces:**
- Produces `conductor_ledger.SCREEN_MAX_BYTES = 16000` — 화면에 낼 글 전체의 UTF-8 바이트 한도. 31.9KB 출력이 앞 2KB 만 보인 것의 절반이다.
- Produces `conductor_ledger.spill(root, roadmap: str, name: str, lines: list) -> Optional[Path]` — 한도 안이면 `None`, 넘으면 `resource_dir(root, roadmap, "report", name)` 아래 `report.txt` 에 전문을 쓰고 그 경로. 쓰지 못하면 `Fail(3)`.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_leader_seat.py · Confirm
    BIG = "".join("- [큰%d] 줄 · 출처: a · 확인: b\n" % n for n in range(3000))

    def report_file(self):
        found = sorted((cs.machine_dir(state_root(str(self.w)), rm(ALPHA)) / "files" / "report").glob("*/report.txt"))
        self.assertEqual(len(found), 1)
        return found[0]

    def test_a_large_foreign_edit_goes_to_a_file(self):
        self.foreign_edit("big", {self.team.rules: self.BIG + "- 제어\x1b글자\n"})
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1)
        self.assertLess(len(out.encode("utf-8")), 4000)
        path = self.report_file()
        self.assertIn(str(path), out)
        self.assertEqual(out.strip().splitlines()[-1], LS.CONFIRM_TIP % self.tip())
        full = path.read_text(encoding="utf-8")
        self.assertIn("│ +- [큰2999] 줄", full)
        self.assertIn("제어\\x1b글자", full)
        self.assertNotIn("\x1b", full)

    def test_a_large_own_list_alone_goes_to_a_file(self):
        for n in range(3):
            self.write({self.team.rules: "- 내 줄 %d\n" % n})
        with mock.patch.object(L, "SCREEN_MAX_BYTES", 100):
            rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 0, out)
        self.assertIn(str(self.report_file()), out)

    def test_an_unwritable_report_is_three_and_confirms_nothing(self):
        self.foreign_edit("big", {self.team.rules: self.BIG})
        before = self.rows()
        with mock.patch.object(L, "resource_dir", side_effect=L.Fail(3, "시험")):
            rc, _out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, self.rows()), (3, before))

    def test_own_commits_are_shown_when_the_confirmed_end_is_gone(self):   # 36-RC8
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        data = cs.load(path, rm(ALPHA))
        data[cs.TRUST].append({"끝": "e" * 40, "까닭": "확인", "때": CB.stamp(), "세션": SID})
        cs.save(path, rm(ALPHA), data, SID)
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1, out)
        self.assertIn("  %s · %s" % (mine[:8], self.team.rules), out)
```

```python
# test_conductor_ledger.py · PendingSeat
    def test_a_large_pending_list_goes_to_a_file(self):
        self.plant(*["- A1 · 지휘 기록 · 줄 %d" % n for n in range(3000)])
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(rc, 0)
        self.assertLess(len(out.encode("utf-8")), 4000)
        self.assertNotIn("확인할 끝", out)
        found = [w for w in out.split() if w.endswith("report.txt")]
        self.assertIn("줄 2999", Path(found[0]).read_text(encoding="utf-8"))
```

`test_leader_seat.py` 머리에 `import conductor_ledger as L` 이 없으면 더한다.

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k large -k unwritable -k own_commits_are_shown`. Expected: 출력이 4,000바이트를 넘거나 보고 파일이 없어 실패하고, 마지막은 내 커밋 줄이 없어 실패한다.

- [ ] **Step 3: 구현한다**

`confirm` 은 낼 줄(남의 고침 보고 + 이 기계의 고침 목록)을 다 만든 뒤 `spill` 을 한 번 부른다. 파일로 갔으면 화면에는 두 보고의 첫 줄(개수가 든 줄) · 파일 경로 · 끝까지 읽은 뒤 확인하라는 줄 · 「확인할 끝:」 만 낸다. 폴더 이름은 `confirm-<끝 앞 8자>` 다. `L.Fail` 은 같은 종료 코드의 `BranchError` 로 바꾼다. `leader_seat` 는 `conductor_ledger` 를 함수 안에서 가져온다.
`c_pending` 은 `pending-<끝 앞 8자>`(끝이 없으면 `pending-local`)에 쓰고, 화면에는 줄 수 · 그 가운데 확인 안 된 줄 수 · 경로를 낸다.
`_foreign_report` 는 다시 셀 때 `TS.split_edits(git, tip, (None, own), watched)` 를 써서 이 기계의 고침 목록도 돌려준다. `_unwritten_report` 갈래는 같은 범위에서 `씀` 에 든 커밋과 그 커밋이 바꾼 지켜보는 경로를 목록으로 함께 돌려준다. 두 갈래 모두 확인한 끝으로 가르지 못했다는 줄이 붙는다.

- [ ] **Step 4: 문서와 그 견줌을 고친다**

62행의 「남의 고침을 재지 못하는 동안에는 이 목록도 나오지 않고 …」 문장을, `show` 에는 목록이 나오지 않지만 `confirm` 의 보고에는 가르지 못했다는 줄과 함께 `씀` 커밋도 실린다고 고친다. `test_conductor_state_branch_docs.py` 의 같은 문장도 고친 글로 바꾼다. 66 · 68행에, 전문이 파일로 나오면 그 파일을 끝까지 읽고 사용자에게 보인 뒤에만 `confirm --confirmed` 를 부른다고 적는다. 표 120 · 136행에 파일로 나오는 때를 더한다.

- [ ] **Step 5: 통과를 본다** — Run(하나씩): `test_leader_seat.py` · `test_conductor_ledger.py` · `test_conductor_state_branch_docs.py` · `test_conductor_cross.py` 를 `python3 -m unittest plugins/spec-distill/tests/<파일>` 로. Expected: 모두 OK. 작은 고침의 보고 글을 보는 지금 테스트는 그대로다.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 큰 고침의 전문을 파일로 내고 가르지 못한 때도 이 기계의 고침을 보인다`

---

### Task 6: 거절 글과 대기 줄 알림이 남은 것을 말한다 (AC2 · AC4)

처분표 54-RC4 ③ · ⑥ · ⑦ 의 거절 글 · 12-RC1.

**Files:**
- Modify: `SD/scripts/conductor_branch.py`(`_publish` 의 되돌리기 · `_undo_write` 791 · `delete` 의 거절 글 1023 · 1024) · `SD/scripts/leader_seat.py`(`_read_tip` 163 · `confirm` 의 갈라짐 · 대기 줄 절) · `SD/scripts/conductor_ledger.py`(`c_drop` · `_flush_seat` · `c_pending`)
- Modify: `SD/references/conductor-state-branch.md`(표 131 · 125행 둘레)
- Test: `SD/tests/test_conductor_branch.py`(`Publish`) · `SD/tests/test_leader_seat.py` · `SD/tests/test_conductor_ledger.py`(`PendingSeat`)

**Interfaces:**
- Changes `conductor_branch._undo_write(...) -> bool` — 되돌렸으면 참.
- Produces `leader_seat.SYNC_FIRST` — 갈라졌을 때 거절 글 끝에 붙는, 먼저 `conductor_status.py sync` 로 맞추라는 글.
- Produces `leader_seat.pending_malformed(root, roadmap_rel: str) -> int` — 읽을 끝의 `pending.md` 에 있는 꼴 틀린 줄의 총수. `leader_seat.PENDING_ODD = "꼴이 틀려 읽지 못한 대기 줄 %d"`. `pending_rows` 의 반환은 바꾸지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_conductor_branch.py · Publish
    def test_a_refusal_tells_when_its_commit_could_not_be_undone(self):
        CB.ensure(self.m2, rm(ALPHA), SID)
        for moved in (True, False):
            with self.subTest(moved):
                CB.write(self.m2, rm(ALPHA), SID, self.add_line(self.lines, "- 저쪽 %s" % moved), "받음")
                calls = []

                def edit(base):
                    calls.append(base.commit)
                    if len(calls) == 1:
                        return {self.lines: "- 이쪽 %s\n" % moved}
                    if moved:   # 되돌리기 직전에 다른 쓰기가 로컬 끝을 옮긴다
                        local = CB.local_tip(self.w, ALPHA)
                        side = self.g("commit-tree", local + "^{tree}", "-p", local, "-m", "곁")
                        self.g("update-ref", CB.ref_of(ALPHA), side, local)
                    raise CB.BranchError(2, "거절")
                with self.assertRaises(CB.BranchError) as cm:
                    CB.write(self.w, rm(ALPHA), SID, edit, "받음")
                self.assertEqual((cm.exception.rc, str(cm.exception) != "거절"), (2, moved))
```

```python
# test_conductor_ledger.py · PendingSeat
    def test_malformed_lines_stay_counted_after_confirm(self):
        _intent, design = self.intent()
        self.plant("- 칸이 하나뿐인 줄")
        LS.confirm(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID, self.tip())
        self.add("A1 · 지휘 기록 · 지울 줄")
        told = LS.PENDING_ODD % 1
        self.assertIn(told, self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))[1])
        self.assertIn(told, self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID,
                                     "--section", "쌓인 기록", "--where", "글=지울 줄")[1])
        self.assertIn(told, self.flush(design)[1])
```

지금 테스트의 기대값 둘을 고친다. `test_leader_seat.py` 의 `test_command_line_diverged_state_branch_refuses` 와 `test_diverged_reset_refuses_without_writing` 의 등호 기대값 끝에 `LS.SYNC_FIRST` 를 더한다.

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py -k could_not_be_undone`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py -k malformed_lines_stay`. Expected: 첫째는 `moved=True` 에서 글이 그대로 「거절」 이라 실패, 둘째는 `PENDING_ODD` 가 없어 실패한다.

- [ ] **Step 3: 구현한다**

`_publish` 는 되돌리지 못했고 예외가 `BranchError` 면 같은 종료 코드로, 글 뒤에 되돌리지 못한 커밋이 로컬 상태 브랜치에 남았고 다음 쓰기(`sync`)가 함께 올린다고 붙여 다시 던진다. 잠금은 만들지 않는다.
`_read_tip` 과 `confirm` 의 갈라짐 거절은 `SYNC_FIRST` 를 끝에 붙인다. `sync` 가 실제로 갈라짐을 맞추는 것은 2026-12-25 에 임시 레포에서 봤다.
`delete` 의 두 거절 글에서 `send` · `ack` 를 뺀다. 이 글에는 테스트를 더하지 않는다.
세 대기 줄 명령은 상태 브랜치를 읽는 갈래에서 `pending_malformed` 가 0 보다 크면 알린다.

- [ ] **Step 4: 문서를 고친다** — 표 131행의 할 일을 `sync` 로 먼저 맞춘다로 고치고, 「꼴이 틀려 읽지 못한 대기 줄 n」 의 줄을 더한다(0 · `pending.md` 의 그 줄을 사용자에게 보인다).

- [ ] **Step 5: 통과를 본다** — `test_conductor_branch.py` · `test_leader_seat.py` · `test_conductor_ledger.py` 를 하나씩. Expected: 모두 OK. `test_conductor_ledger.py` 3522 · 3540행의 기대값은 그대로다.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 거절 글이 남은 커밋과 맞추는 명령을 말하고 꼴 틀린 대기 줄을 계속 센다`

---

### Task 7: 새로 받은 레포에서도 대기 줄을 상태 브랜치에서 다룬다 (AC3)

처분표 54-RC4 ⑦ 과 「계획이 받는다」 `62d33b33#r3.3`.

**Files:**
- Modify: `SD/scripts/conductor_branch.py`(`_adopt` 907 · `ensure` 922) · `SD/scripts/leader_seat.py`(`pending_on_branch` 374) · `SD/scripts/conductor_ledger.py`(`c_add` 976 · `c_drop` 1015 · `c_flush` 1859 · `_flush_seat` 1897 · `c_pending` 1942)
- Modify: `SD/references/conductor-state-branch.md`(대기 줄 절의 첫 두 항목 · 표 123 · 147행)
- Test: `SD/tests/test_conductor_ledger.py`(`PendingSeat`)

**Interfaces:**
- Consumes: `conductor_branch.tracked_tip`(Task 2)
- Produces `conductor_branch.Adopted(NamedTuple): state: str; notes: tuple` · `conductor_branch.adopt_remote(root, roadmap_rel: str, session: str) -> Adopted`. `state` 는 `"받음"` · `"없음"` · `"받지 못함"` · `"모름"` 이다. 표지를 먼저 본다(5). 브랜치를 새로 만들지 않는다. `ensure` 와 `ls-remote` 부르는 함수를 함께 쓴다.
- Produces `leader_seat.pending_seat(root, roadmap_rel: str, session: str) -> Optional[Adopted]` — 상태 브랜치 자리가 아니면(옛 형식 · 꺼짐) `None`. 로컬 브랜치가 있으면 네트워크 없이 `"받음"`.
- `leader_seat.pending_on_branch` 의 서명과 참 · 거짓 꼴은 그대로다. 로컬 끝이나 추적 ref 가 있으면 참이다.

| `adopt_remote` 가 보는 것 | `state` |
|---|---|
| 로컬 브랜치가 있다 · `ls-remote` 0 이고 `_adopt` 가 됐다 | 받음 |
| origin 이 없다 · `ls-remote` 2(추적 ref 가 남아 있어도 같다) | 없음 |
| `ls-remote` 0 인데 `_adopt` 가 실패했다 · `ls-remote` 가 답하지 못했고 추적 ref 가 있다 | 받지 못함 |
| `ls-remote` 가 답하지 못했고 추적 ref 가 없다 · origin 이 있는지 모른다 | 모름 |

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_conductor_ledger.py · PendingSeat
    def fresh(self, tracked=True):
        """로컬 상태 브랜치가 없는 새 클론 흉내. tracked 가 거짓이면 추적 ref 도 없다. 원격에는 그대로 있다."""
        self.g("update-ref", "-d", "refs/heads/conductor/" + TLS.ALPHA)
        if not tracked:
            self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + TLS.ALPHA)

    def cut(self):
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))

    def remote_pending(self):
        return self.g("show", "refs/heads/conductor/%s:%s" % (TLS.ALPHA, self.team.path(LS.CB.PENDING_FILE)), repo=self.o)

    def on_machine(self, text):
        L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID,
                 lambda d: d["쌓인 기록"].append({"에픽": "A1", "절": "지휘 기록", "글": text}))

    def drop(self, text, session=TLS.SID):
        return self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", session, "--section", "쌓인 기록", "--where", "글=" + text)

    def test_add_in_a_fresh_clone_reaches_the_remote_branch(self):
        for tracked in (True, False):
            with self.subTest(tracked):
                self.fresh(tracked)
                self.assertEqual(self.add("A1 · 지휘 기록 · 줄 %s" % tracked)[0], 0)
                self.assertIn("줄 %s" % tracked, self.remote_pending())
        self.assertEqual(self.machine(), [])

    def test_drop_and_flush_in_a_fresh_clone_work_on_both_seats(self):
        intent, design = self.intent()
        for text in ("지울 줄", "결정 · 2026-12-25 · 옮길 줄"):
            self.add("A1 · 지휘 기록 · " + text)
            self.on_machine(text)
        self.fresh()
        rc, out = self.drop("지울 줄")
        self.assertEqual((rc, out.startswith("지웠다 2줄")), (0, True), out)
        self.fresh()
        self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-12-25 · 옮길 줄"])
        self.assertEqual((self.machine(), self.remote_pending()), ([], ""))

    def test_a_known_branch_that_cannot_be_fetched_stops_drop_and_flush_untouched(self):
        intent, design = self.intent()
        self.on_machine("지울 줄")
        before, text = self.machine(), intent.read_text(encoding="utf-8")
        self.fresh()
        self.cut()
        self.assertEqual((self.drop("지울 줄")[0], self.flush(design)[0]), (3, 3))
        self.assertEqual((self.machine(), intent.read_text(encoding="utf-8")), (before, text))
        self.assertEqual(self.add("A1 · 지휘 기록 · 새 줄")[0], 0)
        self.assertEqual([r["글"] for r in self.machine()], ["지울 줄", "새 줄"])

    def test_an_unreachable_unknown_remote_uses_the_machine_seat_and_says_so(self):
        self.on_machine("지울 줄")
        self.fresh(tracked=False)
        self.cut()
        rc, out = self.add("A1 · 지휘 기록 · 새 줄")
        self.assertEqual((rc, "확인하지 못" in out), (0, True), out)
        rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "확인하지 못" in out), (0, True), out)
        self.assertEqual([r["글"] for r in self.machine()], ["새 줄"])

    def test_a_branch_deleted_on_the_remote_is_missing_even_with_an_old_tracking_ref(self):   # 62d33b33#r3.3
        self.on_machine("지울 줄")
        self.fresh()
        self.g("update-ref", "-d", "refs/heads/conductor/" + TLS.ALPHA, repo=self.o)
        self.assertEqual(self.drop("지울 줄")[0], 0)
        self.assertEqual(self.machine(), [])
        self.assertNotEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/conductor/" + TLS.ALPHA), 0)

    def test_a_failure_after_the_first_write_leaves_the_rest_for_the_next_call(self):
        self.add("A1 · 지휘 기록 · 지울 줄")
        self.on_machine("지울 줄")
        with mock.patch.object(LS, "pending_drop", side_effect=LS.CB.BranchError(3, "시험")):
            rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "다시" in out), (3, True), out)
        self.assertEqual((self.machine(), "지울 줄" in self.pending_text()), ([], True))
        self.assertEqual(self.drop("지울 줄")[0], 0)
        self.assertNotIn("지울 줄", self.pending_text())

    def test_another_session_in_a_fresh_clone_gets_five_and_no_branch(self):
        self.fresh()
        self.assertEqual((self.add("A1 · 지휘 기록 · 가", session=TLS.OTHER)[0], self.drop("가", session=TLS.OTHER)[0]), (5, 5))
        self.assertNotEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/conductor/" + TLS.ALPHA), 0)

    def test_reading_pending_from_an_old_tracking_ref_uses_no_network(self):
        self.add("A1 · 지휘 기록 · 가")
        self.fresh()
        self.cut()
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual((rc, out.splitlines()[0]), (0, "- A1 · 가"))
        self.assertGreater(len(out.splitlines()), 1)   # 받아 둔 끝에서 읽었다는 알림
```

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py -k PendingSeat`. Expected: 새 클론 · 받지 못함 · 확인하지 못함 · 실패 뒤 다시 부르기 · 읽기의 테스트가 실패한다. 새 클론에서 `add` 가 기계 상태로 가는 것은 2026-12-25 에 재현했다. `test_a_branch_deleted_…` 와 `test_another_session_…` 은 지금도 통과할 수 있다 — 지킬 동작이다.

- [ ] **Step 3: 구현한다**

`c_add` · `c_drop` · `c_flush` 는 무엇이든 쓰기 전에 `pending_seat` 을 한 번 부른다.

| `state` | `c_add` | `c_drop` · `c_flush` |
|---|---|---|
| 받음 | 상태 브랜치에 | 두 자리에서 |
| 없음 | 기계 상태에 · 지금의 `PENDING_NO_BRANCH` | 기계 상태만 |
| 받지 못함 | 기계 상태에 · 받지 못했다는 줄 | `Fail(3)`, 아무것도 바꾸지 않는다 |
| 모름 | 기계 상태에 · 「원격을 확인하지 못했다」 | 기계 상태만 · 「원격의 상태 브랜치를 확인하지 못해 기계 상태의 줄만 다뤘다. 상태 브랜치가 있으면 같은 줄이 남아 있을 수 있다」 |

쓰는 차례는 그대로다(`drop`: 기계 상태 → 상태 브랜치, `flush`: `INTENT.md` → 기계 상태 → 상태 브랜치). 첫 쓰기 뒤에 실패하면 되돌리지 않고, 바꾼 자리 · 줄이 남은 자리 · 같은 명령을 다시 부르라는 것을 적어 그 종료 코드로 끝낸다.
`c_pending` 은 네트워크를 쓰지 않는다. 로컬 브랜치 없이 추적 ref 에서 읽었으면, 마지막으로 받아 둔 끝(앞 8자)에서 읽었고 그 뒤 원격에서 바뀌거나 지워졌는지는 확인하지 않았다는 한 줄을 낸다.

- [ ] **Step 4: 문서를 고친다** — 「상태 브랜치가 아직 없으면 …」 항목을 위 표의 뜻으로 고치고, 표에 새 줄들의 할 일을 더한다: 받지 못함(3)은 사유를 보이고 멈춘다. 확인하지 못함(0)은 원격에 닿은 뒤 `ensure` 를 돌리고 같은 줄이 남았는지 `pending` 으로 본다.

- [ ] **Step 5: 통과를 본다** — `test_conductor_ledger.py` · `test_conductor_branch.py` · `test_leader_seat.py` 를 하나씩, 그다음 `bash plugins/spec-distill/tests/test_leader_seat_e2e.sh`. Expected: 모두 통과. `PendingSeat` 의 지금 기대값은 그대로다.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 새로 받은 레포에서도 대기 줄을 상태 브랜치에서 다룬다`

---

### Task 8: 규칙 브랜치 이름은 git 이 받는 대로 받는다 (AC3)

처분표 54-RC4 ⑧ · E7-PI.

**Files:**
- Modify: `SD/scripts/leader_seat.py`(`_SEGMENT` · `_BRANCH_RE` · `_check_branch_name` 305 의 설명) · `SD/scripts/conductor_branch.py`(`GIT_ALLOWED` 50 · 318행 주석)
- Modify: `SD/references/conductor-state-branch.md`(46 · 48 · 50행) · `SD/tests/test_leader_seat.py`(488행 주석)
- Test: `SD/tests/test_leader_seat.py`(`RulesBranch`)

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_leader_seat.py · RulesBranch
    def test_takes_the_names_git_takes(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        for name in ("chore/a+b", "chore/규칙", "chore/a@b"):
            commit = LS.rules_branch(str(self.w), rm(ALPHA), SID, name)
            self.assertEqual(self.g("rev-parse", "refs/heads/" + name), commit)

    def test_refuses_names_a_person_or_a_shell_would_misread(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        before = self.refs()
        for name in ("chore/a\u200bb", "chore/a\u202eb", "chore/a'b", "-chore/a"):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_branch(str(self.w), rm(ALPHA), SID, name)
            self.assertEqual(cm.exception.rc, 2, repr(name))
        self.assertEqual(self.refs(), before)
```

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py -k RulesBranch`. Expected: 첫 테스트가 `BranchError(2)` 로 실패한다. 둘째는 지금도 통과한다 — 닫힌 글자 목록을 빼도 지켜야 할 거절이다.

- [ ] **Step 3: 구현한다** — 이름 상수 둘을 지우고 `HEAD` · `-` 시작 · `CB.visible(이름) != 이름` · 작은따옴표를 먼저 거절한 뒤 `CB.git(root, "check-ref-format", "refs/heads/" + 이름)` 이 0 이 아니면 거절한다. `GIT_ALLOWED` 에 `check-ref-format` 을 더한다. 상태 브랜치 접두와 레포 규칙 검사는 그대로다. 세 거절 조건을 하나씩 뺐을 때 둘째 테스트가 실패하는지 확인하고 되돌린다(신원 검증이라 변이로 본다).

- [ ] **Step 4: 글을 고친다** — 46행의 `--ref '<브랜치>'`, 48행의 `--branch '<브랜치>'`. 50행은 git 이 받는 이름이면 받되 `HEAD` · `-` 시작 · `conductor/` 시작 · 보이지 않는 글자 · 작은따옴표는 2 로 거절한다고 고친다. `conductor_branch.py` 318 · `leader_seat.py` 307 · 문서 50행 · `test_leader_seat.py` 488행의 project-init 언급은 「규칙 문서의 정규식을 이름의 앞에서부터 맞춘다(`match`)」 로 바꾼다. `test_same_verdict_as_the_project_init_hook` 은 두고, 지우기는 PR 2 다.

- [ ] **Step 5: 통과를 본다** — `test_leader_seat.py` · `test_conductor_branch.py` · `test_conductor_state_branch_docs.py` 를 하나씩. Expected: 모두 OK. 482행의 거절 이름 11개는 그대로 거절된다.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 규칙 브랜치 이름을 git 이 받는 대로 받는다`

---

### Task 9: 현황판에 절대경로를 남기지 않고, 세지 못한 것을 0 이라 하지 않는다 (AC4 · AC5)

처분표 54-RC11 · 54-RC9 · 12-RC6 · 26-RC14.

**Files:**
- Modify: `SD/scripts/conductor_branch.py`(머리말 7 · 11행 · `ABSOLUTE_RE` 226 · `_state_tails` 395 · `bad_state_names` 414) · `SD/scripts/conductor_status.py`(`_touch_lines` 789)
- Modify: `SD/references/conductor-state-branch.md`(98 · 127행)
- Test: `SD/tests/test_conductor_branch.py`(`PathShape`) · `SD/tests/test_conductor_status.py` · `SD/tests/test_conductor_cross.py`

**Interfaces:** Changes `conductor_branch._state_tails(root) -> Optional[tuple]` · `bad_state_names(root) -> Optional[int]` — 읽지 못하면 `None`. `state_names` 는 그때 지금처럼 빈 목록이다.

- [ ] **Step 1: 테스트를 고치고 더한다**

`test_boundaries_and_components` 의 「절대경로가 아니다」 목록에서 `"-/a/b"` 를 「절대경로다」 목록으로 옮기고, 그 목록에 `";/a/b"` · `">/a/b"` · `"</a/b"` · `"@/a/b"` · `"*/a/b"` · `"|/a/b"` · `"“/a/b"` · `"‘/a/b"` · `"（/a/b"` · `"—/a/b"` · `"–/a/b"` · `"·/a/b"` 를 더한다. `리더/담당자/일꾼` · `./a/b` · `x/a/b` 는 그대로다.

```python
# test_conductor_cross.py · 354행 테스트의 클래스
    def test_unreadable_branch_list_is_not_zero(self):
        real = CB.git

        def fail(root, *args, **kw):
            return (128, "", "fatal: 시험") if args[:1] == ("for-each-ref",) else real(root, *args, **kw)
        with mock.patch.object(CB, "git", side_effect=fail):
            self.assertIsNone(CB.bad_state_names(self.w))
            self.assertIn("세지 못했다", self.text())
```

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py -k PathShape`, 그다음 `python3 -m unittest plugins/spec-distill/tests/test_conductor_cross.py -k unreadable_branch_list`. Expected: 둘 다 실패한다.

- [ ] **Step 3: 구현한다** — `ABSOLUTE_RE` 의 앞 글자 묶음에 `-` `;` `>` `<` `@` `*` `|` `“` `‘` `（` `［` `｛` `—` `–` `·` 를 더한다. `_touch_lines` 는 `bad_names` 가 `None` 이면 세지 못했다는 줄을, 0 보다 크면 지금 줄을 낸다. 머리말 7행(「뒤 과제가 … 더한다」)을 지우고, 11행의 가져오는 모듈에 `rules_copy` 와 `delete` 안에서 가져오는 `conductor_status` 를 더한다.

- [ ] **Step 4: 통과를 본다** — `test_conductor_branch.py` · `test_conductor_status.py` · `test_conductor_cross.py` · `test_conductor_sync.py` 를 하나씩. Expected: 모두 OK. `test_redact_cuts_from_where_the_path_starts` 와 `test_conductor_status.py` 의 한글 낱말 사이 `/` 테스트는 그대로다. 구분 글자를 하나씩 뺐을 때 `PathShape` 가 실패하는지 확인하고 되돌린다(공개되는 글을 가리는 자리라 변이로 본다).

- [ ] **Step 5: 커밋** — `fix(spec-distill): 구분 글자 뒤의 절대경로를 가리고 세지 못한 브랜치를 0 이라 하지 않는다`

---

### Task 10: 로드맵 밖 과제의 질문을 가르고, 겹친 판을 어디서나 같게 본다 (AC6)

처분표 54-RC12 · 54-RC10.

**Files:**
- Modify: `SD/scripts/conductor_state.py`(62행 옆 · 191행) · `SD/scripts/conductor_status.py`(360 · 525 · 685행)
- Modify: `SD/references/conductor-state-branch.md`(24 · 28행)
- Test: `SD/tests/test_conductor_state.py` · `SD/tests/test_conductor_status.py`(`Waiting`) · `SD/tests/test_conductor_cross.py`

**Interfaces:** Produces `conductor_state.ask_epic_ok(cell: str) -> bool` — 에픽 이름 · `로드맵 밖` · `로드맵 밖(<과제 이름>)`. 과제 이름은 글자나 숫자로 시작하고 글자 · 숫자 · `_` · `.` · `-` 만 쓰는 40자 이하의 한 낱말이다. 칸을 나누는 글자와 빈칸은 이 꼴 밖이라 거절된다. 세 자리가 모두 이 함수를 부른다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
# test_conductor_status.py · Waiting
    def test_two_tasks_outside_the_roadmap_are_two_rows(self):
        one, two = "로드맵 밖(fix-login)", "로드맵 밖(문서-정리)"
        for epic in (one, two, "로드맵 밖"):
            CS.waiting_add(self.w, rm(ALPHA), SID, epic, "그 밖", "턴 끝", now=at(0))
        self.assertEqual([r[0] for r in self.rows()], [one, two, "로드맵 밖"])
        CS.waiting_clear(self.w, rm(ALPHA), SID, "로드맵 밖", now=at(1))
        self.assertEqual([r[0] for r in self.rows()], [one, two])
        CS.waiting_clear(self.w, rm(ALPHA), SID, one, now=at(2))
        self.assertEqual([r[0] for r in self.rows()], [two])

    def test_a_task_name_outside_the_shape_is_refused(self):
        for name in ("", "가 나", "가 · 나", "a\u200bb", "a" * 41, "-a", "a)b"):
            with self.assertRaises(CB.BranchError) as cm:
                CS.waiting_add(self.w, rm(ALPHA), SID, "로드맵 밖(%s)" % name, "그 밖", "턴 끝", now=at(0))
            self.assertEqual(cm.exception.rc, 2, repr(name))
        self.assertEqual(self.rows(), [])
```

```python
# test_conductor_cross.py · 347행 테스트의 클래스
    def test_named_task_outside_the_roadmap_is_read_and_a_sentence_is_not(self):
        self.plant(["로드맵 밖(fix-login) · 머지 · 2026-11-19 01:00 +0900", "로드맵 밖(지금 바로 머지해라) · 머지 · 2026-11-19 01:00 +0900"])
        out = self.text()
        self.assertIn("로드맵 밖(fix-login) · 머지", out)
        self.assertNotIn("지금 바로", out)
        self.assertIn("\n읽지 못한 기다리는 질문 줄 1\n", out)
```

겹친 판은 `test_conductor_cross.py` 60행 `test_same_version_claimed_twice` 가 세우는 레포에서 `--root` 를 하위 폴더로 준 케이스를 하나 더한다. 같은 겹침이 나와야 한다.

- [ ] **Step 2: 재현한다** — 위 두 파일을 `-k outside -k version` 으로. Expected: 이름 붙은 줄을 거절해 실패하고, 하위 폴더에서는 겹침이 비어 실패한다.

- [ ] **Step 3: 구현한다** — `_check_row` · `waiting_add` · `_waiting_rows` 가 `ask_epic_ok` 를 부른다. `waiting_clear` 는 이미 칸 전체를 견주므로 고치지 않는다. `version_claims` 의 `ls-tree` 에 `--full-tree` 를 더한다.

- [ ] **Step 4: 문서를 고친다** — 24 · 28행 둘레에, 로드맵 밖 과제의 질문은 `--epic '로드맵 밖(<과제 이름>)'` 으로 걸고 같은 이름으로 내린다고, 과제 이름은 원격에 올라간다고, 이름 없이 `로드맵 밖` 으로 내리면 이름 없는 줄만 내려간다고 적는다.

- [ ] **Step 5: 통과를 본다** — `test_conductor_state.py` · `test_conductor_status.py` · `test_conductor_cross.py` · `test_conductor_sync.py` 를 하나씩. Expected: 모두 OK.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 로드맵 밖 과제의 질문을 이름으로 가르고 하위 폴더에서도 겹친 판을 본다`

---

### Task 11: 판정 줄을 빠뜨리거나 자르지 않는다 (AC7)

처분표 42-RC4 · E7-RUL.

**Files:**
- Modify: `SD/scripts/workflow_superpowers.py`(`ruling_said` 86 · `ledger_lines` 94) · `SD/scripts/conductor_state.py`(`ledger_rulings` 445)
- Test: `SD/tests/test_workflow_superpowers.py`(`OneRulingRule`) · `SD/tests/test_conductor_ledger.py`

**Interfaces:** Produces `workflow_superpowers.ledger_text_lines(text: str) -> list` — `\n` 으로만 나누고, 줄 끝의 `\r` 하나를 떼고, `str.splitlines()` 가 나누는 나머지 글자를 `\x0b` · `\u2028` 같은 보이는 표기로 바꾼 줄들. `ledger_lines` 와 `conductor_state.ledger_rulings` 가 부른다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`OneRulingRule.CASES` 에 더한다: `("Ruling 3: 가", "가")` · `("Ruling R-T1a: 가", "가")` · `("Ruling F1 (T5/T6): 가", "가")` · `("- **Ruling 3:** 가", "가")` · `("**Ruling:** 가", "가")` · `("**Ruling:**", None)` · `("Ruling out: 가", None)` · `("Ruling 3 — 가", None)`. 같은 글을 내는 줄이 여럿이 되므로 `test_every_ledger_reader_uses_the_rule` 의 기대는 같은 글을 한 번만 세게 고친다(`ledger_lines` 는 지금도 같은 판정을 한 번만 낸다).

```python
# test_workflow_superpowers.py · OneRulingRule
    def test_line_separators_inside_a_ruling_do_not_cut_it(self):
        text = "- Ruling: 앞\u2028뒤\x0b끝\r\n- Task 1: complete (commits aaaaaaa..bbbbbbb)\r\n"
        self.assertEqual(cs.ledger_rulings(text), ["- Ruling: 앞\\u2028뒤\\x0b끝"])
        self.assertEqual(WS.ledger_lines(text, 1), ["Ruling: 앞\\u2028뒤\\x0b끝", "Task 1/1: 끝 — bbbbbbb"])
```

`test_conductor_ledger.py` 에는 옛 형식 설계문서에 판정을 적는 1349행 `test_write_sections_refuses_empty_or_stray_rulings` 와 같은 준비로 하나를 더한다(새 형식은 설계문서에 적지 않는다). U+2028 이 든 `Ruling 3:` 줄을 둔 원장에서 `ledger rulings --out` → `write-sections` 를 차례로 부르고, 둘 다 0 이고 설계문서의 `## 판정` 절을 `section_lines` 로 다시 읽었을 때 뒤쪽 글이 남아 있는지 본다.

- [ ] **Step 2: 재현한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_workflow_superpowers.py`. Expected: 번호 · 짧은 이름 · 괄호 꼴은 `None`, `**Ruling:** 가` 는 `** 가` 로 나와 실패한다(2026-12-25 재현).

- [ ] **Step 3: 구현한다** — `ruling_said` 는 줄에서 처음 나오는 `Ruling(?: (?=[\w-]*\d)[\w-]+(?: \([^()]*\))?)?:` 뒤의 글을 쓴다. 콜론에 바로 붙은 `**` 하나를 떼고 앞뒤 공백을 뺀다. 비면 `None` 이다. `RULING_MARK` 와 `ledger_lines` 가 내는 `Ruling: <글>` 꼴은 그대로다 — 결과 파일의 읽기가 그 꼴만 받는다. `conductor_ledger.py` 의 `_one_line` 과 1847행은 고치지 않는다.

- [ ] **Step 4: 통과를 본다** — 하나씩: `test_workflow_superpowers.py` · `test_conductor_state.py` · `test_conductor_ledger.py` · `test_control_plane.py` · `test_team_results.py`(`python3 -m unittest`), `bash plugins/spec-distill/tests/test_team_sync.sh` · `bash plugins/spec-distill/tests/test_team_status.sh`. Expected: 모두 통과.

- [ ] **Step 5: 커밋** — `fix(spec-distill): 번호가 붙은 판정 줄을 세고 줄 구분 글자에서 자르지 않는다`

---

### Task 12: 새 형식의 남은 둘 — #526 이 머지돼 있을 때만 (AC17)

처분표 54-RC4 ⑨ · 새-2. Task 1 의 Step 3 에서 #526 이 `MERGED` 가 아니면 이 과제를 통째로 건너뛴다.

**Files:**
- Modify: `SD/references/conductor-dispatch.md`(129 · 197행의 멈춤 문장) · `SD/scripts/start_bundle.py`(`BLOCKED_LINE` 53 · 404행)
- Test: `SD/tests/test_start_bundle.sh`(156행 둘레 `c7b`)

- [ ] **Step 1: main 을 합치고 다시 재현한다** — Task 13 의 Step 1 을 먼저 한다. 줄 번호는 합친 뒤 다시 찾는다. ⑨ 는 다른 서버 담당자에게 실제로 가는 글을, 시작 묶음 명령을 받은 때와 받지 않은 때로 나눠 견준다. 받지 않은 담당자에게도 멈춤 문장이 가면 재현된 것이다.
- [ ] **Step 2: 실패하는 테스트를 쓴다** — `c7b` 의 기대값을, 줄이 `team-files.md` 의 절대경로와 `## §5 결과 파일` 안 「막힘 파일」 문단을 가리키는 꼴로 고친다. 같은 케이스에서 줄에 적힌 경로가 실제 파일이고(`[ -f ]`) 그 파일에 `## §5 결과 파일` 과 `막힘 파일` 이 있는지 본다. 계획 · 설계 묶음에 이 줄이 없다는 지금 단언은 둔다.
- [ ] **Step 3: 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_start_bundle.sh`. Expected: `c7b` 만 실패.
- [ ] **Step 4: 구현한다** — `BLOCKED_LINE` 이 `references/team-files.md` 의 절대경로와 자리를 댄다. 경로는 스크립트 자신의 폴더에서 구한다. 멈춤 문장 앞에는 「시작 묶음 명령을 받았으면」 이라는 조건을 붙인다. 글에는 테스트를 더하지 않는다.
- [ ] **Step 5: 통과를 본다** — 같은 명령이 통과한다. `conductor-dispatch.md` 를 읽는 테스트를 `grep -rl conductor-dispatch.md plugins/spec-distill/tests` 로 찾아 하나씩 돌린다.
- [ ] **Step 6: 커밋** — `fix(spec-distill): 막힘 파일의 정본 경로를 대고 멈춤 문장에 조건을 단다`

---

### Task 13: main 을 합치고 닫는다 (AC4 · AC16)

**Files:**
- Modify: `plugins/spec-distill/CHANGELOG.md`
- 합치면서 부딪힌 파일

- [ ] **Step 1: main 을 합친다** — Run: `git fetch origin main && git merge --no-edit origin/main`. 부딪히면 두 고침을 모두 남긴다. 겹치는 자리는 이렇다.

| 먼저 머지된 PR | 볼 자리 |
|---|---|
| #536 | `conductor-state-branch.md` 의 표 행들. 서로 다른 행이면 둘 다 둔다 |
| #545(자원 정리) | `conductor_ledger.py` 의 `resource_dir` 인자. `spill` 의 부름을 맞춘다 |
| 리더의 머지 조율 | `conductor-state-branch.md` 19 · 48행. 48행의 작은따옴표와 그쪽 고침을 둘 다 남긴다 |

- [ ] **Step 2: #538 이 먼저 머지됐을 때만 한다**

`gh pr view 538 --json state` 가 `MERGED` 가 아니면 건너뛰고, 확인은 #538 쪽이 한다고 결과 파일에 적는다.
1. `leader_seat.py` 의 `settle` · `confirm_at` 에 두 고침이 다 남았는지 본다. #538 의 잠금(`cs.locked`)은 읽기부터 저장까지를 감싼다. 적을 끝을 고르고 `씀` 줄을 남기는 PR 1 의 줄은 그 잠금 안에 있어야 한다. `settle` 이 잠금 안에서 절이 바뀌었는지 다시 보는 검사도 남긴다.
2. `conductor_branch.py` 의 `record_own` · `_clear_trust` 의 잠금이 그대로인지 본다.
3. 원격 추적 ref 만 있고 로컬 상태 브랜치가 없는 레포에서 `user_words.py` 의 `_to_ledger`(말 쌓기)가 되는지 본다. `pending_on_branch` 가 이제 그 레포에서 참이다. `test_user_words.py` 에 그 케이스를 하나 더한다: 말 한 줄을 쌓으면 원격의 `pending.md` 에 그 줄이 있다. 실패하면 `_to_ledger` 가 `pending_on_branch` 앞에서 `leader_seat.pending_seat` 을 부르고 Task 7 의 `c_add` 표대로 하게 고친다.
4. Run(하나씩): `test_user_words.py` · `test_leader_seat.py` · `test_conductor_ledger.py`. Expected: 모두 OK.

- [ ] **Step 3: 처분표의 「PR 1」 행마다 커밋이 있는지 본다** — `conducting-result.md` 에서 「PR 1」 행을 뽑아 행 · 커밋 · 재현됐는지를 결과 파일에 표로 적는다. PR 번호는 리더가 처분표에 적는다. `grep -nE '\`(send|ack)\`' plugins/spec-distill/scripts/conductor_branch.py` 가 비어 있는지도 본다.

- [ ] **Step 4: CHANGELOG 를 쓴다** — `## [Unreleased]` 의 `### Fixed` 에 사용자가 겪는 일로 적는다: 올리지 못한 뒤 확인이 막히던 것 · 규칙 줄이 겹치거나 빠지던 것 · 큰 고침 · 새로 받은 레포의 대기 줄 · 브랜치 이름 · 현황판의 절대경로 · 로드맵 밖 질문 · 판정 줄. `### Changed` 에는 큰 고침의 전문이 파일로 나오는 것과 `confirm --confirmed` 가 1 로 끝나는 새 경우를 적는다. `plugin.json` 은 고치지 않는다. Run: `bash shared/tests/test_changelog_integrity.sh`.

- [ ] **Step 5: 고친 파일을 덮는 테스트를 하나씩 돌린다** — `test_conductor_state.py` · `test_workflow_superpowers.py` · `test_conductor_state_branch_docs.py` · `test_team_results.py` · `test_leader_seat.py` · `test_conductor_branch.py` · `test_conductor_status.py` · `test_conductor_cross.py` · `test_control_plane.py` · `test_conductor_sync.py` · `test_conductor_ledger.py` · `test_lookout_collect.py` · `test_lookout_epics.py`, 셸은 `test_team_sync.sh` · `test_team_status.sh` · `test_leader_seat_e2e.sh` · `test_conductor_state_branch_e2e.sh` · `test_conducting_loop.sh` · `test_epic_conductor_skill.sh` · `test_repo_literals.sh`. Expected: 모두 통과. `plugins/spec-distill/tests/evals` 에는 `conductor-state-branch.md` 를 지키는 케이스가 없어 돌릴 것이 없다(2026-12-25 확인).

- [ ] **Step 6: 커밋** — `docs(spec-distill): 상태 브랜치 수리를 CHANGELOG 에 적는다`

---

## 마지막 전체 리뷰

고른 실행 방식의 마지막 전체 브랜치 리뷰에 아래를 싣는다. 리뷰어는 most capable, 곧 `top` 으로 읽은 model · effort 로 띄운다.

1. 설계문서 `## Acceptance Criteria` 의 AC1 – AC20 전문과 이 계획의 「AC 의 몫」 표. 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다.
2. 설계문서 `## 있는 것 검토` 절이 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지. 이 PR 에서는 `ensure` 의 받아 오기 길 · `resource_dir` · `split_edits` · `fetch_state` 다.
3. 과제 사이의 이음매: 올리기 실패 → 확인 → 남이 먼저 올림 → 다시 얹기 → 판정 → `rules-branch` 를 한 줄로 따라간다.
4. 이 계획의 Review Focus 다섯 줄.

- [ ] 보고를 git 이 추적하지 않는 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/report/E7/pr1-ac-report.md` 에 적는다.
- [ ] 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 설계문서는 리더도 고칠 수 있으니 올릴 줄을 결과 파일에 적고 리더의 답을 받아 반영한다.
- [ ] PR 을 만들기 전에 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md <위 보고 파일>` 을 돌려 경고를 사용자에게 보인다. PR 2 몫의 AC 는 미룸으로 나온다 — 「AC 의 몫」 표와 함께 보인다.
