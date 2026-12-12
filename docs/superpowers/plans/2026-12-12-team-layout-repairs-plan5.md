# 새 형식 켜기 전 수리 — 계획 5 역할을 둘로 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task (실행 방식: Subagent-driven — 사용자 2026-12-12 리더 세션의 질문 창). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** team 형식의 역할을 leader · worker 둘로 줄인다 — designer · writer 의 역할 목록 자리 · 역할 문서 틀 · 이 레포의 사본 · 문서의 「넷」 · 그 둘을 쓰는 테스트를 걷고, 리더와 담당자의 구분 · 단계의 기본 역할 · 결과 파일 머리의 `role` 칸은 남긴다(설계 §7 · AC38).

**Architecture:** 역할 목록은 `shared/settings/team_layout.py` 의 `ROLES` 하나이고 spec-distill · quality-gates 가 링크로 싣는다 — 그것을 읽는 자리(`--role` 선택지 · 결과 파일 머리 검사 · 이름 예약 · 역할 폴더 판정 · 역할 문서 깔기 · 규칙 줄 조건 값)는 모두 `ROLES` 에서 값을 얻으므로 코드 고침은 그 파일 하나다. 기본 역할은 목록의 자리 번호(`ROLES[3]`)가 아니라 이름 상수로 고른다. 나머지는 지우는 파일 넷, 그 둘을 쓰던 테스트와 픽스처, 형식 정본 · README 의 글, 두 플러그인의 판이다.

**Tech Stack:** Python 3(unittest) · bash 3.2 셸 테스트(`shared/tests/assert.sh`) · git.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — §7 · AC38 · `## 테스트할 자리` 의 「역할 목록 … — 계획 5」 행 · `## Files to Modify` 의 5 행. 끝 묶음의 AC36 · AC37 도 이 계획에 닿는다.

## Global Constraints

- 경로는 따로 적지 않으면 레포 뿌리(이 worktree `.claude/worktrees/team-roles-two`) 기준이다. `SD` = `plugins/spec-distill`.
- 범위는 설계 §7 과 AC38 이다. 계획 3 · 6 · 4 의 몫(§3 · §8 · §4)은 하지 않는다 — 특히 `job sync` 가 이어 쓰는 파일의 역할이 다르면 거절하는 고침(b11)은 계획 3 몫이다. 이 계획에서 「역할이 다른 이어 쓰기」 테스트는 다른 역할 값만 바꾸고 기대(그대로 rc 0 · role 그대로)는 두지 않고 그대로 둔다.
- 남는 것(설계 §7): 단계의 기본 역할은 design → `leader` · plan → `worker` · implement → `worker` · review → 없음(None)이고 이 계획 앞뒤로 같다. 리더 역할 이름은 `leader`, 결과 파일 머리의 `role` 칸은 그대로다.
- 따라오는 것(설계 §7): `--role designer` · `--role writer` 는 모르는 역할로 거절된다(시작 묶음은 argparse 선택지라 종료 코드 2, `job sync` 는 사용법 2 와 문구 「--role 은 leader · worker 가운데 하나다: '<값>'」). `designer` · `writer` 는 팀 이름 · 과제 이름으로 다시 받는다. 머리 `role` 이 그 둘인 결과 파일은 「머리 role 이 역할 이름이 아니다」 로 읽힌다. 옛 값을 읽어 주는 길을 두지 않는다.
- 종료 코드는 있는 뜻만 쓴다 — 0 통과 · 1 어긋남/거절 · 2 사용법 · 3 검사 불가. 새 코드 · 새 알림 · 새 문구를 만들지 않는다.
- 걷어내기 방향(사용자 2026-12-09): 모델이 사용자에게 말하는 방식을 정하는 글(고정 문구 · 형식 지시 · 결과 글 틀)과 그 문장을 글자로 무는 테스트를 새로 더하지 않는다. 문서(형식 정본 · README · CHANGELOG)를 고친 글자를 무는 단언을 새로 쓰지 않는다. 스크립트 출력(사용법 문구 · 거절 사유)을 무는 테스트는 쓴다.
- 뒤집히는 테스트: 기존 단언이 붉어지면 `.claude/e4-plan5/flipped-tests.md`(git 이 추적하지 않는다)의 표에 한 줄을 적고 고친다. 칸: `테스트 파일:줄과 단언 | 까닭(§7 의 어느 문장) | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나`. §7 이 정한 변화(역할 둘 · 이름 다시 받기 · 거절)로 설명되지 않는 붉음은 고치지 않고 멈춰 리더에게 돌려보낸다. 픽스처만 고친 것도 적는다.
- 지우기 · 합치기 · 줄이기는 아래 「지우는 테스트」 표에 적힌 것만 한다 — 그 표는 사용자가 승인했다(2026-12-12 「셋 다 승인한다」 · `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」). 구현 중 표에 없는 지우기 · 줄이기가 필요해지면 멈추고 같은 다섯 칸 표를 리더에게 돌려보낸다.
- 과제 구현 agent 는 전체 스위트를 돌리지 않는다 — 과제 경계에서는 그 과제의 좁은 테스트만 돈다. 전체 스위트는 머지 전 리더의 대조가 한 번 돈다. 손으로 돌려야 하면 리더 지시서가 준 공유 잠금 줄(`<spec-distill 설치본>/scripts/suite_lock.py run --lock <지휘 자원 폴더>/suite-lock --owner e4-plan5 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`)만 쓴다 — 하위 agent 에게 보내는 글에도 지시서의 그 줄을 절대 경로째 그대로 싣는다. 못 잡으면 주인 · 잡은 시각을 보고한다.
- 테스트 명령에 `LC_ALL` 을 붙이지 않는다. 파이썬 테스트는 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <파일>` 로, 셸 테스트는 `bash <파일>` 로 돌린다(zsh 가 아니다). 셸 테스트의 통과는 끝 줄 `Total: N | Pass: N | Fail: 0` 이다.
- bash 3.2: `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 쓴다.
- 판: spec-distill 과 quality-gates 를 함께 minor 로 올린다(설계 §6). 번호는 그때 기본 브랜치 판의 바로 다음 minor 다 — 이 계획에 못 박지 않는다(Task 4). 두 플러그인 모두 v1.0.0 이상이라 `CHANGELOG.md` 에 적는다.
- 하위 agent 를 띄울 때마다 `python3 <spec-distill 설치본>/scripts/model_tier.py tier <등급 키>` 로 읽은 모델 · 추론 강도를 Agent 호출의 model · effort 칸에 싣는다. 기본은 그 자리의 기본 등급이고, 옮기면 고른 등급과 이유를 한 줄 알린다.
- 커밋: Conventional Commits, 설명은 한국어. 커밋은 pathspec 으로(`git add <파일들>` · 지우기는 `git rm <파일들>`). `git stash` · `git add -A` 는 쓰지 않는다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

1. 이미 team 형식을 깐 레포에 `designer/CLAUDE.md` · `writer/CLAUDE.md` 가 남아 있다 — 그 폴더는 더는 역할 폴더가 아니므로 로드맵 찾기가 그 안의 `.md` 를 읽는다. 머리말이 `type: roadmap` 이 아닌 그 문서는 「로드맵이 아님」 이어야 하고 「읽지 못함」 이나 목록 항목이 되면 안 된다. 테스트: Task 2(`test_roadmap_model.py`).
2. 팀 규칙 파일에 `조건: 역할=designer` 줄이 남아 있다 — 이제 모르는 값이므로 규칙 검사가 그 줄을 「값이 아니다」 문제로 낸다(조용히 받지 않는다). 테스트: Task 2(`test_team_rules.py`).
3. 옛 결과 파일(머리 `role: writer`)을 읽는다 — 「머리 role 이 역할 이름이 아니다」 문제로 읽히고 다른 칸의 읽기는 그대로다. 테스트: Task 2(`test_team_results.py`).
4. `job sync` 로 새 결과 파일을 `--role designer` 와 함께 만든다 — 사용법 2 로 거절되고 파일을 만들지 않는다. 테스트: Task 3(`test_team_sync.sh`).
5. 단계의 기본 역할이 자리 번호가 아니라 이름으로 골라졌는지 — 목록 차례가 바뀌어도 design 은 leader, plan · implement 는 worker 다. 테스트: Task 2(`test_team_layout.py` 의 있는 `test_default_roles` 가 앞뒤로 통과한다).

## 다시 확인 결과 (계획을 쓰며 2026-12-12 에 본 것)

- 브랜치는 기본 브랜치 `959cee9ae` 위에 지휘 기록 커밋 `c7aef6d2a` 와 설계 고침 커밋 `c2ee01149` 가 얹힌 것이다. 기본 브랜치 판은 spec-distill 12.17.1 · quality-gates 19.6.1 이다.
- §7 의 근거 자리는 지금도 그렇다 — `shared/settings/team_layout.py` 26행 `ROLES = ("leader", "designer", "writer", "worker")` · 27행 `LEADER_ROLE = ROLES[0]` · 52행 `_DEFAULT_ROLES = dict(zip(STAGES, (ROLES[0], ROLES[3], ROLES[3], None)))`. `plugins/spec-distill/scripts/team_layout.py` 와 `plugins/quality-gates/scripts/team_layout.py` 는 그 파일의 심볼릭 링크(mode 120000)다.
- `ROLES` 를 읽는 곳: `team_files.py` 35(`role_template`) · 357(결과 파일 머리 `role`) · `team_rules.py` 96(조건 `역할=` 의 값) · `start_bundle.py` 425(`--role` 선택지) · `team_write.py` 285(역할 문서 깔기) · 767(`job sync --role` 검사) · `team_check.py` 250(역할 문서 대조) · `conductor_branch.py` 206(예약 이름) · `shared/settings/roadmap_model.py` 96 · 171(역할 폴더 — spec-distill · quality-gates 가 링크로 싣는다) · `team_layout.py` 86 · 95(이름 예약) · 192(`role_doc`). 모두 `ROLES` 에서 값을 얻으므로 고칠 코드는 `team_layout.py` 하나다.
- 이 레포에 머리 `role` 이 `designer` · `writer` 인 결과 파일은 없다(`git grep -nE '^role: (designer|writer)\s*$'` 0건 — 결과 파일 자체가 없다).
- 그 둘을 쓰는 테스트 · 픽스처(`git ls-files` 로 찾음): `test_team_layout.py` · `test_team_files.py` · `test_team_rules.py` · `test_roadmap_model.py` · `test_start_bundle.sh` · `test_team_sync.sh` · `test_team_write.sh` · `test_team_stale.sh` · `test_team_status.sh` · `test_leader_seat_e2e.sh` · `test_job_results.sh` · `tests/fixtures/team_repo.sh`. `test_team_docs.py` 의 `assertNotIn("`design` · `plan` 은 designer", …)` 은 없음을 무는 단언이라 그대로 둔다. `test_human_lines.py` 의 `"writer"` 는 기계 상태 머리말 키라 무관하다.
- 개념 훑기(「넷」 · 「네 틀」 · 「틀 일곱」 · 「역할 문서 넷」 · 한글 이름 디자이너 · 라이터)에서 나온 글: `references/team-files.md`(12 · 13 · 42 · 45 · 245 · 322 · 468 – 481 · 601행) · `README.md` 195행 · `scripts/team_write.py` 284행 docstring · `tests/test_team_files.py` 3행 docstring. 역사 기록(`docs/superpowers/{specs,plans,reviews,interview,intent}/` · `docs/archive/` · CHANGELOG 의 옛 절 · 로드맵 폴더의 조사 보고와 로드맵 글)은 고치지 않는다 — 로드맵 글은 열린 PR #455 의 몫이다.
- 지울 파일이 어떤 `# guards:` 글롭의 유일한 대상인 락은 없다 — 템플릿을 덮는 글롭은 `test_stage_words.sh` 의 `plugins/spec-distill/templates/*` 처럼 넓은 것뿐이다. 바이트 같음 락 `test_team_files.py` `test_repo_copies_are_the_templates` 는 `ROLES` 를 돌므로 둘로 줄어도 남은 둘을 문다. 지운 사본 폴더가 되살아나는 것은 지금 무는 테스트가 없다 — Task 2 가 사본 폴더 목록을 무는 단언을 더한다.
- `plugins/spec-distill/tests/evals/` 의 케이스 둘(`roadmap-status-arg-*`)은 이 계획이 고치는 파일을 가리키지 않는다.
- 열린 PR 과 겹치는 파일: #453(판 하한 걷기) — 두 플러그인의 `plugin.json` · `CHANGELOG.md`, spec-distill `README.md`(125 · 437 – 455행 근처 — 이 계획의 195행과 다른 자리), `tests/test_team_docs.py`(485행 근처 — 이 계획은 그 파일을 고치지 않는다). #459(공통 글쓰기 규칙 걷기) — 두 플러그인의 `plugin.json` · `CHANGELOG.md`, spec-distill `README.md`(439행 근처). #455 · #458 — 겹침 없음. 판 파일 충돌은 머지 차례에 따라 리더가 합칠 때 맞춘다.

## 지우는 테스트 (사용자 승인을 받았다 — 2026-12-12 「셋 다 승인한다」 · 리더 세션의 질문 창 · `docs/testing.md` 의 다섯 칸)

| 테스트(파일과 케이스) | 판정(「값 대비 비용」) | 지키던 것 | 겹침 상대를 열어 봤나 | 보안 확인이 섞였나 |
|---|---|---|---|---|
| `tests/test_team_files.py` `test_design_step_is_leaders_and_plan_step_is_workers` 의 `assertNotIn("원자료", F.role_template("designer")…)` 한 단언 | 지우기 — 지킬 대상(designer 틀)이 사라진다 | designer 틀이 원자료를 말하지 않는다 | 해당 없음(대상이 없다) | 아니다 |
| `tests/test_team_files.py` `test_results_point_instead_of_copying` 의 `for role in ("worker", "writer")` 에서 `"writer"` 를 뺌 · `test_design_step_is_leaders_and_plan_step_is_workers` 와 `test_leader_template_has_the_rules_check_line_only` 의 이름 묶음에서 `"designer"` · `"writer"` 를 뺌(모두 `tests/test_team_files.py`) | 줄이기 — 대상 틀이 사라진다. leader · worker 에 대한 단언은 그대로다 | writer 틀이 「테스트 출력을 옮겨 싣지 말라」 줄을 둔다 · designer · writer 틀에 설계 걸음 · 계획 걸음 · 규칙 검사 줄이 없다 | 해당 없음 | 아니다 |
| `tests/test_start_bundle.sh` 「과제: --role writer」 네 단언(163 – 166행 — rc 0 · writer 역할 문서의 줄 · worker 줄 없음 · 맞추는 명령의 역할) | 합치기 — 같은 것을 같은 파일의 「AC15: design 에 다른 역할을 주면 그 역할이다」(198 – 199행)가 지킨다. implement 에 기본(worker)이 아닌 받는 역할이 이제 없다(leader 는 design 에서만 받는다) | 준 역할이 기본 역할을 덮어 맞추는 명령과 역할 문서에 실린다 | 열어 봤다 — 198 – 199행은 rc 와 맞추는 명령만 문다. 역할 문서의 글 · 기본 역할 줄 없음 단언을 그 케이스(`--role worker` 로 바뀜)로 옮긴다 | 아니다 |

- 첫 둘째 행은 확인이 다른 테스트로 옮겨지지 않고 사라지므로 `docs/removed-tests.md` 에 한 줄씩 남긴다(Task 4). 셋째 행은 옮기는 합치기라 남기지 않는다.
- 그 밖의 고침은 지우기가 아니다 — 역할 값 `designer` · `writer` 를 `leader` · `worker` 로 바꾸고, 역할을 도는 목록(`for r in leader designer writer worker` · `g add -- …designer …writer`)에서 그 둘을 뺀다. 같은 확인이 남은 역할로 그대로 돈다. 뒤집기 표에 적는다.

---

### Task 1: 다시 확인과 기준 커밋

**Files:** 없음(읽기만). 기록: `.claude/e4-plan5/base-commit` · `.claude/e4-plan5/flipped-tests.md`(추적 안 됨).

- [ ] **Step 1: 브랜치를 맞춘다**

Run: `git fetch origin && git status -sb`
Expected: 깨끗하고 뒤처짐이 없다. 뒤처졌으면 `git merge --ff-only origin/feature/team-roles-two`(ff 가 안 되면 멈추고 보고한다). `git log --oneline -1 origin/main` 이 `959cee9ae` 가 아니면 `git diff --stat 959cee9ae origin/main -- shared/settings plugins/spec-distill plugins/quality-gates docs/superpowers/roadmaps/designer docs/superpowers/roadmaps/writer` 를 보고, 아래 과제들의 Files 가 나오면 멈추고 리더에게 보고한다.

- [ ] **Step 2: 근거 자리를 다시 본다**

Run: `grep -n '^ROLES = \|^LEADER_ROLE = \|^_DEFAULT_ROLES = ' shared/settings/team_layout.py; git ls-files -s plugins/spec-distill/scripts/team_layout.py plugins/quality-gates/scripts/team_layout.py; git ls-files | xargs grep -ln 'team_layout.ROLES\|L.ROLES' -- 2>/dev/null`
Expected: 위 「다시 확인 결과」 의 세 줄 · 두 링크가 120000 · `ROLES` 를 읽는 파일 목록이 「다시 확인 결과」 의 목록 안에 있다. 다르면 멈추고 리더에게 보고한다.

- [ ] **Step 3: 기준 커밋과 뒤집기 표를 둔다**

Run: `mkdir -p .claude/e4-plan5 && git rev-parse HEAD > .claude/e4-plan5/base-commit && printf '| 테스트 파일:줄과 단언 | 까닭 | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나 |\n|---|---|---|---|\n' > .claude/e4-plan5/flipped-tests.md`
Expected: 파일 둘. 커밋할 것 없음.

---

### Task 2: 역할 목록을 둘로 · 기본 역할을 이름으로 · 틀과 사본을 지운다 (§7 · AC38)

**Files:**
- Modify: `shared/settings/team_layout.py:26-27` · `:51-52`
- Delete: `plugins/spec-distill/templates/team/role-designer.md` · `plugins/spec-distill/templates/team/role-writer.md` · `docs/superpowers/roadmaps/designer/CLAUDE.md` · `docs/superpowers/roadmaps/writer/CLAUDE.md`
- Test: `plugins/spec-distill/tests/test_team_layout.py` · `test_team_files.py` · `test_team_results.py` · `test_team_rules.py` · `test_roadmap_model.py`

**Interfaces:**
- Produces: `team_layout.LEADER_ROLE == "leader"` · `team_layout.WORKER_ROLE == "worker"` · `team_layout.ROLES == ("leader", "worker")` · `team_layout.default_role(stage)` 의 값은 그대로(design → `"leader"` · plan · implement → `"worker"` · review → `None`). 다른 이름은 그대로다.

- [ ] **Step 1: 실패하는 단위 테스트를 쓴다**

`test_team_layout.py` `Names.test_roles_and_names` 를 고친다:

```python
    def test_roles_and_names(self):
        self.assertEqual(L.ROLES, ("leader", "worker"))
        for r in L.ROLES:
            self.assertTrue(L.team_name_problem(r)); self.assertTrue(L.job_name_problem(r))
        for gone in ("designer", "writer"):   # 걷은 역할의 이름은 팀 · 과제 이름으로 다시 받는다(설계 §7)
            self.assertIsNone(L.team_name_problem(gone), gone); self.assertIsNone(L.job_name_problem(gone), gone)
            self.assertRaises(ValueError, L.role_doc, D, gone)
        ...  # 아래 두 줄(2026-11-14-x · 나쁜 이름 목록)은 그대로
```

같은 파일 `test_common_and_team_relative` 의 `L.role_doc(D, "writer")` 단언을 `L.role_doc(D, "worker") == D + "worker/CLAUDE.md"` 로 바꾼다. `test_default_roles`(138행)는 고치지 않는다 — 앞뒤로 통과해야 한다.

`test_team_results.py` `test_problems_name_what_is_wrong` 의 목록에 두 항목을 더한다:

```python
(result(role="designer"), "role"), (result(role="writer"), "role"),
```

`test_team_rules.py`: `test_conditions` 와 `test_repeated_key_and_empty_condition_are_not_errors` 의 `writer` 를 `leader` 로 바꾸고(기대값의 `("worker", "writer")` 도 `("worker", "leader")` — 적힌 차례 그대로), `test_problems` 표에 한 행을 더한다:

```python
("- [태그] 글 · 조건: 역할=designer · 출처: a · 확인: b", False, TR.BAD_VALUE % ("역할", "designer")),
```

`test_roadmap_model.py` `test_role_folders_are_not_roadmaps`: 도는 목록을 `("leader", "worker")` 로 바꾸고, 같은 케이스 끝에 걷은 이름의 폴더를 무는 두 단언을 더한다:

```python
        for gone in ("designer", "writer"):   # 걷은 역할의 폴더는 로드맵 폴더다(설계 §7)
            verdict, _ = M.judge_roadmap(self.DIR + gone + "/roadmap.md", lambda p: text, self.DIR)
            self.assertEqual(verdict, "roadmap", gone)
            verdict, _ = M.judge_roadmap(self.DIR + gone + "/CLAUDE.md", lambda p: "# 옛 역할 문서\n", self.DIR)
            self.assertEqual(verdict, "not_roadmap", gone)   # Review Focus 1 — 남은 옛 역할 문서는 읽지 못함이 아니다
```

`test_team_files.py`:
- `test_role_templates_have_two_sections_only`(27행)의 첫 단언 기대는 `ROLES` 에서 만들지 않고 글자로 둔다: `self.assertEqual(sorted(p.name for p in F.TEMPLATES.glob("role-*.md")), ["role-leader.md", "role-worker.md"])`.
- `test_repo_copies_are_the_templates` 끝에 사본 폴더 목록 단언을 더한다: `self.assertEqual(sorted(p.parent.name for p in (REPO / "docs/superpowers/roadmaps").glob("*/CLAUDE.md")), ["leader", "worker"])`.
- 「지우는 테스트」 표의 첫 둘째 행대로 `"designer"` · `"writer"` 를 이름 묶음에서 빼고 designer 원자료 단언을 지운다.
- 머리 docstring 의 「틀 일곱」 을 「틀 다섯」 으로.

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_layout.py plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_team_results.py plugins/spec-distill/tests/test_team_rules.py plugins/spec-distill/tests/test_roadmap_model.py`
Expected: FAIL — `ROLES` 가 넷이고 designer · writer 가 예약 이름 · 받는 역할 · 역할 폴더이며 틀 · 사본 파일이 넷씩이다. 그 밖의 붉음이 있으면 멈춘다.

- [ ] **Step 3: `team_layout.py` 를 고친다**

`LEADER_ROLE = "leader"` · `WORKER_ROLE = "worker"` · `ROLES = (LEADER_ROLE, WORKER_ROLE)` 로 두고, `_DEFAULT_ROLES` 는 단계 이름으로 고른다 — `{"design": LEADER_ROLE, "plan": WORKER_ROLE, "implement": WORKER_ROLE, "review": None}`(키는 `STAGES` 의 글자와 같고, 위 주석의 「STAGES 의 차례와 같다」 는 「단계 이름으로 고른다」 로 고친다).

- [ ] **Step 4: 틀과 사본을 지운다**

Run: `git rm -q plugins/spec-distill/templates/team/role-designer.md plugins/spec-distill/templates/team/role-writer.md docs/superpowers/roadmaps/designer/CLAUDE.md docs/superpowers/roadmaps/writer/CLAUDE.md`
Expected: 네 파일이 지워지고 `docs/superpowers/roadmaps/designer` · `writer` 폴더가 작업 트리에서 사라진다.

- [ ] **Step 5: 통과를 본다**

Run: Step 2 의 명령과 `bash shared/tests/test_copy_of_contract.sh`
Expected: 모두 통과. 기존 단언이 붉어졌다가 고친 것은 뒤집기 표에 적는다.

- [ ] **Step 6: 커밋한다**

```bash
git add shared/settings/team_layout.py plugins/spec-distill/tests/test_team_layout.py plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_team_results.py plugins/spec-distill/tests/test_team_rules.py plugins/spec-distill/tests/test_roadmap_model.py
git commit -m "feat(spec-distill): team 역할을 leader · worker 둘로 줄인다"
```

(Step 4 의 `git rm` 이 지운 네 파일은 이미 index 에 있다 — 같은 커밋에 든다. `git status -sb` 로 그 밖의 변경이 없는지 본다.)

---

### Task 3: 셸 테스트와 픽스처를 역할 둘에 맞춘다 (AC38 의 거절 · 이름 다시 받기)

**Files:**
- Modify (테스트): `plugins/spec-distill/tests/fixtures/team_repo.sh` · `test_start_bundle.sh` · `test_team_sync.sh` · `test_team_write.sh` · `test_team_stale.sh` · `test_team_status.sh` · `test_leader_seat_e2e.sh` · `test_job_results.sh`

**Interfaces:**
- Consumes: Task 2 의 `ROLES == ("leader", "worker")`. 생성기는 이제 `${RD}leader` · `${RD}worker` 두 역할 폴더만 깐다.

- [ ] **Step 1: 새 거절 · 다시 받기 단언을 쓴다**

- `test_start_bundle.sh` — 「AC15: design 에 다른 역할을 주면 그 역할이다」(198 – 199행)를 `--role worker` 로 바꾸고 옮겨 온 두 단언을 붙인다(「지우는 테스트」 표 셋째 행). 그 뒤에 거절 둘을 더한다:

```bash
assert_eq "$(job --job E3 --stage design --role worker)" "0" "AC15: design 에 다른 역할을 주면 그 역할이다"
assert_contains "$(grep '^맞추는 명령: ' "$T/job.txt")" "--role worker " "AC15: 준 역할이 맞추는 명령에 실린다"
assert_contains "$(cat "$T/job.txt")" "$(show "${RD}worker/CLAUDE.md" | sed -n 1p)" "AC15: 준 역할의 역할 문서가 실린다"
assert_not_contains "$(cat "$T/job.txt")" "$(show "${RD}leader/CLAUDE.md" | grep -m1 '설계 걸음')" "AC15: 기본 역할(leader)의 줄은 없다"
for gone in designer writer; do
  assert_eq "$(job --job E1 --stage implement --plan 1 --role "$gone")" "2" "AC38: 걷은 역할 --role ${gone} 은 사용법 2"
done
```

(`show` · `job` 은 그 파일의 도우미다. leader 틀의 「설계 걸음」 줄은 leader 틀에만 있다 — `test_team_files.py` `test_design_step_is_leaders_and_plan_step_is_workers` 가 문다.)
- `test_team_sync.sh` 258행 근처의 사용법 행 바로 뒤에 더한다:

```bash
rc="$(sync E1 implement-9.md --role designer --bundle-at "$B" --job-at "$J")"; expect "$rc" 2 "--role 은 leader · worker 가운데 하나다: 'designer'" "AC38: 걷은 역할 designer 는 사용법 2"
[ ! -e "$RES/implement-9.md" ] && ok "AC38: 거절된 sync 는 결과 파일을 만들지 않는다" || no "AC38: 거절된 sync 가 결과 파일을 만들었다"
```

(`$RES` 는 그 파일 36행의 E1 결과 폴더다. `$B` · `$J` 는 그 자리 앞의 sync 행이 쓰는 값을 쓴다. 결과 파일 이름은 앞 단계에서 만들지 않은 `implement-9.md` 다.)
- `test_team_write.sh` — 367행 다음에 `for gone in designer writer; do [ ! -e "$W/${RD}${gone}" ] && ok "AC38: 생성기가 ${gone} 폴더를 깔지 않는다" || no "AC38: ${gone} 폴더를 깔았다"; done`. 413행 「옛 형식도 역할 이름을 거절한다」 는 `"${RD}designer"` 를 `"${RD}leader"` 로 바꾸고, 그 행 묶음 뒤(`same_tree "역할 이름"` 다음)에 팀 이름 다시 받기 한 행을 더한다: `assert_eq "$(tcreate "$T/state.md" "${RD}designer")" "0" "AC38: 걷은 역할 이름 designer 를 팀 이름으로 받는다"`(그 뒤 행들이 `${RD}designer` 의 부재를 가정하는지 보고, 가정하면 그 레포를 새로 세운 뒤에 둔다 — 자리는 구현이 정하되 같은 파일의 다른 단언 기대를 바꾸지 않는다).

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_start_bundle.sh; bash plugins/spec-distill/tests/test_team_sync.sh; bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 기존 준비가 `designer` · `writer` 폴더를 `git add` 하거나 그 역할을 주는 자리가 Fail 로 나온다(준비가 깨지면 뒤 단언도 함께 붉다). 새 단언이 고치기 전 코드에서 실패하는 것은 따로 재지 않는다 — 같은 동작(역할 목록 · 이름 예약)의 실패를 Task 2 Step 2 가 이미 보였다.

- [ ] **Step 3: 역할 값과 목록을 고친다**

- 공통 문서를 올리는 `g add -- "${RD}leader" "${RD}designer" "${RD}writer" "${RD}worker" "${RD}HANDBOOK.md" …` 꼴은 `"${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" …` 로 — `fixtures/team_repo.sh` 137 · 271행 · `test_job_results.sh` 14행 · `test_start_bundle.sh` 25 · 425행 · `test_team_stale.sh` 21행 · `test_team_write.sh` 494행.
- `--role designer` → `--role leader`(설계 단계와 그 밖 단계 모두 — 단계별 받는 역할의 제한은 시작 묶음에만 있고 `job sync` 에는 없다): `test_team_stale.sh` 77 · 92 · 101 · 114행(`plan-plan-5-1.md:designer` · `review-plan-5-1.md:designer` · `plan-plan-6-1.md:designer` 는 `:worker` · `:leader` · `:worker` 로 — review 는 리더가 쓴다) · `test_team_status.sh` 696행 · `test_leader_seat_e2e.sh` 125행. `test_team_stale.sh` 의 `DESIGNER="${RD}designer/CLAUDE.md"` 는 `LEADER="${RD}leader/CLAUDE.md"` 로, 그것을 쓰는 `bump "$DESIGNER" '- 설계자 한 줄 둘'` 과 두 기대 글(「뒤에 바뀜: ${DESIGNER}」)도 `${LEADER}` 로(⑦ 의 설계 결과 파일 role 이 leader 가 되어 리더 문서가 바뀐 것을 알린다).
- `--role writer` → `--role leader`: `test_team_sync.sh` 102행(「있는 파일에 다른 머리 값」 — 다른 역할이면 된다. 기대 「role 은 그대로다」 는 그대로).
- `test_team_sync.sh` 258행의 기대 문구를 `"--role 은 leader · worker 가운데 하나다: 'reviewer'"` 로.
- `test_start_bundle.sh` 21행 규칙 줄 `조건: 역할=writer` 를 `조건: 역할=leader` 로(역할 한정 규칙의 뜻 그대로 — writer 는 이제 값 문제다).
- `test_start_bundle.sh` 163 – 166행(「과제: --role writer」 네 단언)과 168행 주석의 「· designer」 를 지운다(「지우는 테스트」 표 셋째 행 — 확인은 Step 1 에서 옮겼다).
- `test_team_write.sh` 367행 `for r in leader designer writer worker` → `for r in leader worker` · 441행 `for r in designer writer worker` → `for r in worker`(있던 leader 는 그대로 두고 없던 worker 만 깐다는 확인은 그대로다) · 444행의 심볼릭 링크 역할 폴더 `${RD}designer` → `${RD}worker`(`fresh w3` 직후 그 폴더가 없어야 링크를 둘 수 있다 — 있으면 멈추고 보고한다) · 495행 라벨의 「역할 문서 넷」 → 「역할 문서 둘」.
- `test_team_write.sh` 94 · 113행의 「역할 문서 넷」 은 시험용 brief 의 글(사용자 말 꼴 자료)이라 고치지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: `for f in test_start_bundle.sh test_team_sync.sh test_team_write.sh test_team_stale.sh test_team_status.sh test_leader_seat_e2e.sh test_job_results.sh; do echo "== $f"; bash plugins/spec-distill/tests/$f 2>&1 | tail -1; done`
Expected: 일곱 파일 모두 `Total: N | Pass: N | Fail: 0`. `team_repo.sh` 를 싣는 다른 테스트도 돌린다: `git grep -l 'fixtures/team_repo.sh' plugins/spec-distill/tests | grep -v '^plugins/spec-distill/tests/fixtures/'` 의 파일 가운데 위 일곱이 아닌 것을 `bash` 로 돌려 Fail 0 을 본다.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/tests/fixtures/team_repo.sh plugins/spec-distill/tests/test_start_bundle.sh plugins/spec-distill/tests/test_team_sync.sh plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_stale.sh plugins/spec-distill/tests/test_team_status.sh plugins/spec-distill/tests/test_leader_seat_e2e.sh plugins/spec-distill/tests/test_job_results.sh
git commit -m "test(spec-distill): 셸 테스트와 픽스처를 역할 둘에 맞추고 걷은 역할의 거절을 문다"
```

---

### Task 4: 형식 정본 · README · 판 · 남은 참조 훑기

**Files:**
- Modify: `plugins/spec-distill/references/team-files.md` · `plugins/spec-distill/README.md:195` · `plugins/spec-distill/scripts/team_write.py:284`(docstring) · `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md` · `docs/removed-tests.md`

- [ ] **Step 1: 형식 정본을 고친다**

`references/team-files.md`:
- 나무 그림(12 · 13행)의 `designer/CLAUDE.md` · `writer/CLAUDE.md` 두 줄을 지운다.
- 42 · 322행의 역할 이름 목록 `` `leader` · `designer` · `writer` · `worker` `` → `` `leader` · `worker` ``.
- 45 · 245행의 「역할 문서 넷」 → 「역할 문서 둘」.
- §6(468행~): 「`<roadmaps_dir><역할>/CLAUDE.md` 넷이다 — `leader` · `designer` · `writer` · `worker`.」 → 「… 둘이다 — `leader` · `worker`.」, 표의 `designer` · `writer` 두 행을 지운다, 「네 틀이 함께 두는 할 일 넷」 → 「두 틀이 함께 두는 할 일 넷」, 「틀 일곱 … 역할 문서 넷(`role-<역할>.md`)」 → 「틀 다섯 … 역할 문서 둘(`role-<역할>.md`)」, 「넷 가운데 일부만 있으면 없는 것만 깐다」 → 「일부만 있으면 없는 것만 깐다」.
- 601행 「designer · writer 는 `--role` 로 줄 때만 쓴다.」 문장을 지운다.

새 문장을 더하지 않는다 — 있는 문장에서 둘을 말하는 글자만 걷는다.

- [ ] **Step 2: README 와 docstring**

`README.md` 195행 「역할 문서 넷(`leader` · `designer` · `writer` · `worker` 의 `CLAUDE.md`)」 → 「역할 문서 둘(`leader` · `worker` 의 `CLAUDE.md`)」. `scripts/team_write.py` 284행 docstring 「역할 문서 넷」 → 「역할 문서 둘」.

- [ ] **Step 3: 남은 참조를 훑는다**

Run: `git ls-files -z | xargs -0 grep -nE 'designer|role-writer|writer/CLAUDE|역할 문서 넷|네 틀|틀 일곱|네 역할|역할 넷|디자이너|라이터' 2>/dev/null | grep -vE '^docs/superpowers/(specs|plans|reviews|interview|intent)/|^docs/archive/|^docs/superpowers/roadmaps/[0-9]|CHANGELOG\.md:|designer-lens' ; git ls-files -z | xargs -0 grep -nwE 'writer' 2>/dev/null | grep -E 'role|역할|ROLES' | grep -vE '^docs/superpowers/(specs|plans|reviews|interview|intent)/|^docs/archive/|^docs/superpowers/roadmaps/[0-9]|CHANGELOG\.md:'`
Expected: 남은 줄은 걷은 둘의 거절 · 다시 받기를 무는 이 계획의 새 단언과 `test_team_docs.py` 의 없음 단언(`` `design` · `plan` 은 designer ``)과 `test_team_write.sh` 94 · 113행의 시험 brief 글뿐이다. 그 밖이 나오면 그 자리를 고치거나(역할을 말하는 글) 리더에게 보고한다(판단이 서지 않는 자리). `git ls-files` 는 숨김 폴더와 링크(mode 120000)를 함께 보인다 — 링크는 정본 한 곳만 고친다.

- [ ] **Step 4: 판과 CHANGELOG**

Run: `git fetch origin && git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"' && git show origin/main:plugins/quality-gates/.claude-plugin/plugin.json | grep '"version"'`
두 판의 바로 다음 minor(x.(y+1).0)로 두 `plugin.json` 을 고치고 두 `CHANGELOG.md` 맨 위에 그 판의 절을 더한다:
- spec-distill(`### Changed` · `### Removed`): team 형식의 역할이 leader · worker 둘이 됐다 · `--role designer` · `--role writer` 는 모르는 역할로 거절된다 · `designer` · `writer` 를 팀 이름 · 과제 이름으로 쓸 수 있다 · 머리 `role` 이 그 둘인 결과 파일은 「역할 이름이 아니다」 로 읽힌다 · 역할 문서 틀 `role-designer.md` · `role-writer.md` 를 걷었다 · 이미 깐 레포의 `designer/` · `writer/` 폴더는 생성기 · 검사가 더는 읽지 않으니 지워도 된다(그 안의 `CLAUDE.md` 는 로드맵으로 세지 않는다) · 팀 규칙 줄의 `조건: 역할=designer|writer` 는 규칙 검사에서 값 문제로 나온다.
- quality-gates(`### Changed`): 같이 싣는 `team_layout.py` 의 역할 목록이 둘이 됐다 — 로드맵 목록이 `designer` · `writer` 폴더를 역할 폴더로 빼지 않는다.
같은 플러그인을 고치는 열린 PR(#453 · #459)이 같은 번호를 잡았으면 결과 파일에 적는다 — 머지 차례에 따라 리더가 맞춘다.

- [ ] **Step 5: 지운 테스트 기록**

`docs/removed-tests.md` 의 `## 항목` 끝에 「지우는 테스트」 표 첫 둘째 행을 그 파일의 줄 꼴로 한 줄씩 더한다(PR 번호 칸은 `PR #<번호>` — PR 이 아직 없으면 `PR #(머지 때 적음)` 으로 두고 결과 파일에 적는다). 지금 지키는 것: 첫 행 「없음 — 받아들임(designer 틀이 없다)」, 둘째 행 「없음 — 받아들임(writer · designer 틀이 없다. leader · worker 에 대한 같은 단언은 그대로다)」.

- [ ] **Step 6: 돌린다**

Run: `bash shared/tests/test_changelog_integrity.sh; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py plugins/spec-distill/tests/test_team_files.py; bash shared/tests/test_charter_citations.sh; bash shared/tests/test_invocation_surface.sh`
Expected: 모두 통과(셸은 `Fail: 0`).

- [ ] **Step 7: 커밋한다**

```bash
git add plugins/spec-distill/references/team-files.md plugins/spec-distill/README.md plugins/spec-distill/scripts/team_write.py plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md docs/removed-tests.md
git commit -m "docs(spec-distill): 형식 정본 · README 의 역할을 둘로 맞추고 두 플러그인의 판을 올린다"
```

---

### Task 5: 마지막 전체 리뷰 · 수용 기준 보고 · 미룸

**Files:**
- 기록: `.claude/e4-plan5/ac-report.md` · `.claude/e4-plan5/flipped-tests.md`(추적 안 됨)
- Modify: `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` 의 `## 미룸` 표(행 더하기만 — 다른 절은 고치지 않는다)

- [ ] **Step 1: 마지막 전체 리뷰를 띄운다**

고른 실행 방식의 마지막 전체 리뷰에 이것을 싣는다:
- 설계문서 `## Acceptance Criteria` 의 AC 목록 전체 — 이 계획 몫은 AC38 · AC36 · AC37 이고 나머지는 「이 계획 몫 아님」.
- 설계 §7 전문과 `## 테스트할 자리` 의 계획 5 행.
- 뒤집기 표(`.claude/e4-plan5/flipped-tests.md`)와 이 계획의 「지우는 테스트」 표 — §7 이 말하지 않은 기대값 변경이나 표에 없는 지우기 · 줄이기가 있으면 반려다.
- 묻는 것: AC 마다 한 줄씩 `AC38: 구현됨 — <근거(커밋이나 테스트 이름)>` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나), 과제 사이 이음매(Task 2 의 `ROLES` 를 읽는 모든 자리 — 「다시 확인 결과」 의 목록 — 가 둘로 움직이는지 · Task 3 의 픽스처를 싣는 테스트가 모두 돌았는지 · quality-gates 가 링크로 싣는 `team_layout.py` · `roadmap_model.py` 를 쓰는 qg 의 자리가 역할 폴더를 어떻게 다루는지), 남은 참조(Task 4 Step 3 의 훑기 결과).
- 리뷰어에게 이 계획의 테스트 코드는 계획이 정한 것(plan-mandated)이라는 표시를 함께 싣는다.

리뷰의 AC 보고를 `.claude/e4-plan5/ac-report.md` 에 그대로 적는다.

- [ ] **Step 2: 미룸을 올린다**

AC 보고의 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표에 `| 항목 | 이유 | 받는 곳 |` 꼴로 한 줄씩 더한다. 없으면 더하지 않는다.

- [ ] **Step 3: 수용 기준 덮임을 잰다**

Run: `python3 <spec-distill 설치본>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md .claude/e4-plan5/ac-report.md`
Expected: 출력(경고 포함)을 그대로 결과 파일에 싣는다.

- [ ] **Step 4: 전체 스위트는 돌리지 않는다**

머지 전 리더의 대조가 한 번 돈다(AC37). 손으로 돌려야 하는 사정이 생기면 Global Constraints 의 공유 잠금 줄만 쓴다.
