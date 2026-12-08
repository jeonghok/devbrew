# 새 형식 켜기 전 수리 — 계획 1 조용히 통과하는 검사 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** team 형식의 검사 가운데 조용히 통과하거나 조용히 틀린 결과를 내는 자리(설계 §1 · §3.1 의 b5)를 멈춤 · 거절 · 알림으로 드러낸다.

**Architecture:** 원자료 출처 검사(`team_check.check_tree`)와 생성기(`team_write` · `roadmap_write`)를 고치고, 담당자가 고치면 안 되는 파일 셋은 새 모듈 `job_guard.py` 가 결과 대조(`job_results.py check`) 안에서 거절한다. 받음 뒤 변경은 `roadmap_status.Git.touched` 가 merge 안 손 고침까지 센다. 이름 · 자리 · 지휘 기록 스크립트의 작은 구멍은 그 함수 자리에서 고친다. 형식 정본(`references/team-files.md`)의 문장은 그 동작을 고치는 과제가 함께 고친다.

**Tech Stack:** Python 3(표준 라이브러리) · git 읽기 명령 · bash 테스트(`shared/tests/assert.sh`) · unittest.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — 이 계획의 몫은 §6 「계획 나누기」 표의 계획 1 줄(§1 · §3.1 의 b5)이다. 조각: b2 · b3 · b4 · b5 · b9 · b12 · b13 · b14 · b15 · b16 · b18 · b20 · b21 · b1 1e · 1f · 1g · c1. 수용 기준: AC1 – AC11 과 끝의 AC36 · AC37.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 아래다. 레포 뿌리 = 이 worktree(`.claude/worktrees/team-layout-repairs`).
- 종료 코드는 있는 뜻만 쓴다 — 0 통과 · 1 어긋남/거절 · 2 사용법 · 3 검사 불가. 새 코드를 만들지 않는다.
- git: 이 계획이 더하는 읽기는 모두 이미 허용된 하위 명령 안이다 — `team_check.GIT_ALLOWED`(`cat-file` · `log` · `merge-base` · `rev-parse`)와 `roadmap_status.GIT_ALLOWED`(`show` · `rev-parse` · `log` · `diff` · `merge-base` · `cat-file` · `grep` · `ls-tree`). 허용 목록에 하위 명령을 더하지 않는다. `team_write.py` 는 `team_check.git_bytes` 를 거친다. `roadmap_write.py` · `conductor_ledger.py` 에 새 git 쓰기 하위 명령을 더하지 않는다. `merge-tree` 는 쓰지 않는다(객체를 쓴다).
- 새 알림 줄은 글 첫머리가 `알림: ` 이다. 나무 검사(`team_layout.py check`)는 알림을 지금처럼 표준 오류에, 생성기는 표준 출력에 낸다(`team_write.check_screen`).
- 형식 정본(`references/team-files.md`)에 새로 쓰는 글에 이 낱말을 넣지 않는다(`test_team_docs.py` `test_no_build_schedule_words`): `이 판은` · `이 판의` · `이 판에는` · `다음 판` · `(R3)` · `계획 2`.
- E1 의 락을 고치지 않는다 — `references/conductor-dispatch.md` 와 지휘 지시서에 `disallowedTools` · `disallowed-tools` 글자를 더하지 않는다(AC8).
- persona 파일(`agents/*.md` · `references/docreview-profiles/*.md`)은 이 계획에서 고치지 않는다.
- 옛 형식 로드맵의 바른 길 출력은 바이트로 그대로다(AC11). 멈춤 · 알림 쪽으로만 달라지는 지휘 기록 스크립트 고침 셋(b13 의 둘 · b1 1g)은 형식을 가르지 않는다.
- 뒤집히는 테스트: 기존 단언이 붉어지면 `.claude/e4-plan1/flipped-tests.md`(git 이 추적하지 않는다 — `.claude/*` 는 무시된다)의 표에 한 줄을 적고 고친다. 칸: `테스트 파일:줄과 단언 | 바꾼 조각 번호 | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나`. 이 계획의 조각이 정한 동작 변화로 설명되지 않는 붉음은 고치지 않고 멈춰 리더에게 돌려보낸다. 픽스처만 고친 것(예: `job new` 앞에 브랜치를 체크아웃)도 적는다.
- 단언을 지우거나 줄여야 하면(같음 → 포함 · 수를 세는 단언 빼기 · 케이스 지우기 · 합치기) 위 표에 적고 넘어가지 않는다 — 멈추고 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸(테스트(파일과 케이스) · 판정(「값 대비 비용」 의 어느 줄) · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가(섞였으면 줄 범위)) 표를 리더에게 돌려보낸다. 사용자 승인 뒤에 지운다. 기대값만 바뀌는 뒤집기는 위 표에 적는다.
- 과제 구현 agent 는 전체 스위트를 돌리지 않는다 — 과제 경계에서는 그 과제의 「돌릴 락」 만 돈다. 전체 스위트는 머지 전 대조에서 한 번이고, 손으로 돌려야 하면 이 줄만 쓴다(지휘자 대조와 같은 공유 잠금):
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.5"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-14-conductor-context-economy-brief/files/suite-lock --owner e4-plan1 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`
  못 잡으면 주인 · 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에 이 줄과 경로를 그대로 싣는다.
- 새 파이썬 파일은 파일 입출력에 `encoding="utf-8"` 을 적고, 과제 경계에서 `shared/tests/test_no_new_duplication.sh` · `test_python_floor.sh` · `test_inline_python_isolated.sh` · `test_plugin_root_no_cwd_fallback.sh` 를 돌린다. 새 셸 테스트 파일은 `chmod +x` 하고 `git ls-files -s` 로 100755 를 확인한다.
- bash 3.2: `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 쓴다. 셸 테스트는 `bash <파일>` 로 돌린다(zsh 가 아니다).
- 판: spec-distill 의 `plugin.json` 판은 그때의 기본 브랜치 판에서 minor 로 올린다 — 번호를 이 계획에 못 박지 않는다(Task 12). CHANGELOG 새 절에 다섯 낱말(`--layout team` · `rules_budget` · `handbook_budget` · `job new` · `종료 코드 4`)을 모두 넣지 않는다(`test_team_docs.py` `version_problems`).
- 커밋: Conventional Commits, 설명은 한국어. 커밋은 pathspec 으로(`git add <파일들>`). `git stash` · `git add -A` 는 쓰지 않는다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

1. 얕은 복제인데 framing 꼴 출처 파일이 지금 HEAD 에 있다 — 지금 HEAD 에 있으면 이력을 볼 필요가 없으니 통과(0)여야 한다(검사 불가로 멈추면 바른 흐름을 막는다). 테스트: Task 3.
2. 사람이 준 기준이 기본 브랜치와 같은 커밋이다 — 「사람이 준 것이다」 알림이 나오지 않아야 한다(알림이 늘 뜨면 본 사람이 할 일이 없다). 테스트: Task 2.
3. 과제 브랜치가 기본 브랜치를 합친 적이 없는데 그 뒤 기본 브랜치에서 리더가 `RULES.md` 를 고쳤다 — 과제 브랜치의 지킬 파일 검사는 통과(0)하고 알림도 없어야 한다(기준을 기본 브랜치 끝으로 잡으면 거짓 거절이 된다). 테스트: Task 8.
4. 역할 이름 폴더에 `type: roadmap` 파일이 있는 레포에서 지휘자의 로드맵 목록(`conductor_ledger.py roadmaps`) — 표준 출력의 탭 줄은 바이트 그대로이고 알림은 표준 오류에만 나와야 한다(목록 줄을 읽는 쪽이 깨지지 않게). 현황 화면도 같다 — 알림은 `show` 지도에만 나오고 상태줄 · `show --tasks` 의 줄은 그대로여야 한다. 테스트: Task 10.
5. `job new` 를 바른 브랜치의 worktree 에서 끝 `/` 붙은 폴더 경로로 부른다 — 새 거절 둘에 걸리지 않고 0 이어야 한다(양성 대조). 테스트: Task 9.

## 다시 확인 결과 (계획을 쓰며 2026-11-29 에 본 것)

- 이 브랜치는 `fbbc558d`(origin/main `f9fe5ecc` 를 합친 커밋)에서 계획 커밋(`8c4e7a354`) 뒤에 리더가 커밋 둘을 더했다 — 설계문서에 계획 검토의 사용자 답과 지휘 기록(`bc28ed2f9`) · 기본 브랜치를 합친 커밋(`44096d0cc`). 그 사이 기본 브랜치는 문서 PR #354 와 PR #346(R7 — 리뷰어 칸을 경로로 · 차등 테스트가 공유 스위트 잠금을 쥔다)을 머지했다. #346 이 spec-distill 의 판을 **10.2.0** 으로 올리고 `merge_check.py` · `suite_lock.py` · `README.md`(125행 근처) · `CHANGELOG.md` · `dependencies.md` · `references/roadmap-ontology.md` · `skills/epic-conductor/references/qg-review.md` 와 테스트 몇을 고쳤다. 이 계획이 고치는 스크립트 · 형식 정본과는 겹치지 않는다 — `README.md` 는 자리가 다르고(이 계획은 189행), `CHANGELOG.md` 는 Task 12 가 그 절 위에 새 절을 둔다. `merge_check.py` 는 계획 3 의 몫이다. 계획 1 의 기준 커밋은 Task 1 이 그때의 HEAD 로 적는다.
- 조사 보고(커밋 `8380f389` 기준)의 자리: 계획 1 이 고치는 파일 가운데 그 뒤 바뀐 것은 `conductor_ledger.py` · `roadmap_model.py` · `roadmap_write.py` · `README.md` · `tests/test_conductor_ledger.py` · `tests/test_roadmap_status.sh` 다. 줄만 밀렸고 근거는 그대로다 — `conductor_ledger.py` 는 +10 ~ +19줄(`_status` 465 · `team_intent` 667 · `c_pr_refresh` 1702 · `uncounted` 1723), `roadmap_write.py` 의 거절 머리는 720, README 의 「막는 것은 도구 권한이다」 문장은 189행이다. `team_check.py` · `team_write.py` · `team_files.py` · `team_layout.py` · `team_rules.py` · `job_results.py` · `roadmap_status.py` · `references/team-files.md` · `tests/test_team_write.sh` 는 바뀌지 않았다.
- `Git.touched` 를 부르는 곳은 `job_results.py:291` 하나다(설계 점검과 같다).
- b4 의 범위: 임시 레포에서 `core.autocrlf=true` 로 다시 받은 원자료 사본이 CRLF 가 되고 `team_files.parse_original` 이 「1행이 구간의 출처 줄이 아니다」 로 거절했다 — 조사의 넓은 범위가 맞다. 그래서 넓은 안(필터 견주기 + 팀 폴더 `.gitattributes`)을 하고, b1 1c 는 설계 §5 대로 하지 않는다.
- 열린 PR: 계획을 처음 쓸 때 #352(quality-gates 만) · #346(위 — 그 뒤 머지됐다)이었다. 판은 그때의 기본 브랜치 판(지금 10.2.0)에서 minor 로 올린다 — 같은 플러그인을 고치는 다른 열린 PR 이 같은 번호를 잡는지는 Task 12 가 그때 다시 본다.
- 경로 예약: 로드맵 E4 블록(PR #356 — `feature/roadmap-e5-takes-e2-rows` 의 roadmap.md)이 이 계획이 고치는 파일을 모두 담는다 — `job_guard.py` · `control_plane.py` 가 더해졌다. 테스트 파일은 예약 목록에 없다.

## 「Deferred to plan」 표에서 이 계획이 정한 줄

| # | 답 |
|---|---|
| fa1126b0#r1.1 (b3 이력 거슬러 찾기를 빼자) | 본문(작성자 제안 — 이력까지 견준다)을 따른다. 계획은 작성자 제안을 바꾸지 않는다. 지적의 문구 쪽만 받는다 — 이력에서도 못 찾아 검사 불가로 멈출 때 「그 줄이 사본 그대로인 커밋을 `--base` 로 준다」 를 사유 끝에 덧붙인다(Task 4) |
| 38990769#r1.2 · 388c90d7#r4.1 (되돌림) | 본문(사용자 「되돌렸으면 받고 알린다」)을 따른다 — 남는 변경은 기본 브랜치와의 merge-base 판과 끝 판을 견줘 센다(Task 8) |
| fccf272b#r1.1 (b4 를 좁힐 때 남는 조각의 자리) | 다시 확인에서 넓은 범위가 재어져 넓은 안을 한다 — 좁히지 않으므로 b1 1c 는 §5 그대로다 |
| 6fb8ee3a#r2.1 (사람이 준 기준) | 본문대로 — `알림: 기준 <ref> 는 사람이 준 것이다 …` 를 늘 낸다(Task 2) |
| 45aa453b#r2.1 (git 읽기 목록) | 계획 1 은 허용 목록에 하위 명령을 더하지 않는다(Global Constraints). worktree 목록 읽기는 계획 3 의 몫이다 |
| 012f4dbb#r2.1 (계획 1 의 브랜치) | 이 브랜치에 기본 브랜치를 이미 합쳤다(`fbbc558d`) — Task 1 이 다시 맞춘다 |
| 13eade19#r4.1 (새 꼴 결과물) | 본문대로 못 박는다(Task 3) |
| 7c2453be#r5.1 (옛 형식에 닿는 고침 셋) | 본문대로 — 옛 형식에도 닿고, 세지 못한 블록이 없는 옛 형식의 `pr-*` 출력이 같음을 잰다(Task 11 · 12). 다른 사유로 3 인 옛 형식 로드맵의 사유 줄은 AC10 쪽으로 골랐다 — 리더에게 돌려보낸 물음 |
| 그 밖의 줄 | 계획 2 · 3 · 4 의 절이거나 문서 정리라 이 계획이 정하지 않는다 |

---

### Task 1: 다시 확인과 기준 커밋

**Files:** 없음(읽기만). 기록: `.claude/e4-plan1/base-commit`(추적 안 됨).

- [ ] **Step 1: 브랜치를 맞춘다**

Run: `git -C <worktree> fetch origin && git -C <worktree> status -sb`
Expected: `## feature/team-layout-repairs...origin/feature/team-layout-repairs` 이고 뒤처짐이 없다. 뒤처졌으면 `git -C <worktree> merge --ff-only origin/feature/team-layout-repairs`(ff 가 안 되면 멈추고 보고한다). `git -C <worktree> log --oneline origin/main -1` 이 `4edf39c1` 이 아니면 `git -C <worktree> diff --stat 4edf39c1 origin/main -- plugins/spec-distill` 을 보고, 출력이 있으면 멈추고 리더에게 보고한다.

- [ ] **Step 2: 근거 자리 넷을 다시 본다**

Run (worktree 의 `plugins/spec-distill/scripts` 에서):
`grep -n '"--no-merges"' roadmap_status.py; grep -n 'if not roadmap.is_file():' conductor_ledger.py; grep -n '몰라 덧붙이기 검사를 건너뛰었다' team_check.py; grep -n 'if team_check.show(top, commit, rel) != work' team_write.py`
Expected: 넷 다 한 줄씩 나온다. 하나라도 없으면 그 조각만 멈추고 보고한다.

- [ ] **Step 3: 기준 커밋을 적는다**

Run: `mkdir -p <worktree>/.claude/e4-plan1 && git -C <worktree> rev-parse HEAD > <worktree>/.claude/e4-plan1/base-commit`
Expected: 파일에 40자 커밋 하나. Task 12 의 AC11 바이트 대조가 이 커밋의 스크립트를 쓴다. 커밋할 것 없음.

---

### Task 2: 기준을 모를 때 · 기준 판 읽기 실패 · 생성기의 `--base` (b21 A · b2)

**Files:**
- Modify: `scripts/team_check.py` — `check_tree` 의 「9.」 절, 새 상수 셋
- Modify: `scripts/team_write.py` — `base_arg` 새 함수, `cmd_original` · `cmd_job_new` 가 `a.base` 를 넘김, `cmd_original` 이 검사 불가에서 멈춤
- Modify: `scripts/roadmap_write.py` — `_check_team_tree(top, team, base=None)`, `cmd_create` · `cmd_update` 가 `a.base` 를 넘김, `build_parser` 의 `create` · `update` · `original` · `job new` 에 `--base`
- Modify: `references/team-files.md` §3 「세 검사와 구조 검사」 의 덧붙이기 항목 · 남는 것 셋째 항목 · 생성기 문단
- Test: `tests/test_team_write.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Produces: `team_check.DEFAULT_UNKNOWN`, `team_check.BASE_UNREAD`, `team_check.GIVEN_BASE`(아래 글자 그대로); `team_check.check_tree(top, team, base=None) -> (errors, unknown, notes)` — 서명 그대로; `team_write.base_arg(value: Optional[str], W) -> Optional[str]`; `roadmap_write._check_team_tree(top, team, base=None) -> list`.

```python
DEFAULT_UNKNOWN = ("%s: 기본 브랜치(%s)를 몰라 덧붙이기 검사를 하지 못했다 — `--base <ref>` 로 기준을 주거나 "
                   "`git remote set-head origin -a` 로 기본 브랜치를 정한다")
BASE_UNREAD = "%s: 기준 %s 의 사본을 읽지 못했다"
GIVEN_BASE = "알림: 기준 %s 는 사람이 준 것이다 — 원자료 출처 검사는 그 기준만큼만 믿을 수 있다"
```

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_team_write.sh` 의 1697 – 1701행(「남는 것(기본 기준을 모름)」) 단언을 새 기대로 바꾸고 그 아래에 행을 더한다(픽스처 `UB` · `ubcheck` · `uboriginal` 을 그대로 쓴다). `uboriginal` · `ubcheck` 는 뒤 인자를 받게 `"$@"` 를 붙인다.

```bash
assert_eq "$(uboriginal)" "1" "기본 기준을 모름 · original: 검사 불가면 쓰지 않고 멈춘다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "기본 브랜치(refs/remotes/origin/HEAD)를 몰라 덧붙이기 검사를 하지 못했다" "기본 기준을 모름 · original: 사유"
assert_contains "$(cat "$T/out.txt")" "git remote set-head origin -a" "기본 기준을 모름 · original: 풀 길 둘을 말한다"
[ ! -e "$UB/${RD}ub/intent/original.md" ] && ok "기본 기준을 모름 · original: 사본을 쓰지 않았다" || no "기본 기준을 모름 · original: 사본이 생겼다"
assert_eq "$(uboriginal --base refs/remotes/origin/main)" "1" "준 기준 · 바꾼 source_brief: 덧붙이기 검사가 거절한다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "기준 refs/remotes/origin/main 의 사본에서 앞 줄을 바꾸거나 지웠다" "준 기준: 그 기준으로 덧붙이기 검사가 돈다"
gx "$UB" checkout -q -- "${RD}ub"   # 바꾼 로드맵 · 지운 사본을 되돌린다
assert_eq "$(ubcheck)" "3" "기본 기준을 모름: 나무 검사는 rc 3"
assert_not_contains "$(cat "$T/chk.txt")" "건너뛰었다" "기본 기준을 모름: 「건너뛰었다」 알림이 없다"
assert_eq "$(ubcheck --base refs/remotes/origin/main)" "0" "준 기준: rc 0"
assert_contains "$(cat "$T/chk.txt")" "알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다" "준 기준 · 기본 브랜치를 모름: 사람이 준 기준 알림"
assert_eq "$(srccheck --base refs/remotes/origin/HEAD)" "0" "준 기준이 기본 브랜치와 같다: rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "사람이 준 것이다" "준 기준이 기본 브랜치와 같다: 알림이 없다(Review Focus 2)"
```

`create` · `update` · `job new` 가 `--base` 를 받는 행을 같은 자리에 더한다 — `UB` 에서 `ttc "$UB" "$T/ub.md" "${RD}ub2" --base refs/remotes/origin/main` 이 0 이고 출력에 `알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다` 가 있으며, `--base` 없이는 1 이고 사유에 `검사 불가 — ` 와 `를 몰라 덧붙이기 검사를 하지 못했다` 가 있다. `job new … --base refs/remotes/origin/main` 은 argparse 에서 2 가 아니다(인자를 받는다). `--base ""` · `--base -x` 는 네 명령 모두 2 이고 표준 오류에 `--base 는 ref 이름이다` 가 있다(종료 코드만 보면 모르는 인자의 2 와 가르지 못한다). `update` 도 같은 자리에서 `--base refs/remotes/origin/main` 을 받아 argparse 의 「unrecognized arguments」 가 나오지 않는다.

b2 행: `fresh bb` 로 새 레포를 만들고 `ttc` 로 팀 폴더를 만든 뒤 커밋한다. `main` 에서 `${RD}bb/intent/original.md` 를 지우고 같은 경로에 폴더(`original.md/inner.md`)를 커밋해 push 한 뒤, 작업 브랜치를 그 앞 커밋에서 갈라 체크아웃한다(작업 트리의 사본은 파일이다).

```bash
assert_eq "$(bbcheck)" "3" "b2 기준 판을 읽지 못함: rc 3"
assert_contains "$(cat "$T/chk.txt")" "기준 refs/remotes/origin/HEAD 의 사본을 읽지 못했다" "b2: 사유"
```

`tests/test_team_docs.py` `test_result_check_edges` 의 남는 것 셋째 단언(270 – 273행)을 Step 3 의 새 문장으로 바꾸고, 같은 테스트에 `self.assertIn("기본 기준을 모르면(`origin/HEAD` 가 없다) 검사 불가다", s3)` 와 `self.assertIn("기준 <ref> 는 사람이 준 것이다", s3)` 를 더한다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_team_write.sh 2>&1 | grep -F '✗' | head -30` 과 `python3 plugins/spec-distill/tests/test_team_docs.py`
Expected: 위에서 더하거나 바꾼 행이 붉다(옛 코드는 0 과 「건너뛰었다」 를 낸다 — 구멍이 열려 있음).

- [ ] **Step 3: 고친다**

- `team_check.check_tree` 「9.」: `commit is None and not base` → `unknown.append(DEFAULT_UNKNOWN % (team.original, ref))`. `commit` 이 있으면 `old is None and _has_path(top, commit, team.original)` → `unknown.append(BASE_UNREAD % (team.original, ref))`. `base` 가 있고 `commit` 이 있으며 `_commit_of(top, M.DEFAULT_REF)` 가 None 이거나 `commit` 과 다르면 `notes.append(GIVEN_BASE % base)`.
- `team_write.base_arg`: None 이면 None, 빈 글이거나 `-` 로 시작하면 `W.Usage("--base 는 ref 이름이다: %r" % value)`, 아니면 그 값.
- `cmd_original`: 두 `check_tree(top, team)` 를 `check_tree(top, team, base_arg(a.base, W))` 로. 쓰기 없는 갈래(`new == existing`)와 거래 안 갈래 모두 `unknown` 이 있으면 `W.Refused("검사 불가 — " + " / ".join(unknown))`(쓰지 않는다 · rc 1).
- `cmd_job_new`: `check_tree(top, team, base_arg(a.base, W))` — 검사 불가 줄은 지금처럼 찍고 끝난다.
- `roadmap_write`: `_check_team_tree(top, team, base=None)` 이 `check_tree(top, team, base)` 를 부른다. `cmd_create` · `cmd_update` 가 그것을 부르는 자리에서 `team_write.base_arg(a.base, sys.modules[__name__])` 를 넘긴다. `build_parser` 의 넷에 `add_argument("--base")`.
- 형식 정본 §3 — 덧붙이기 항목을 이 글로 바꾼다: 「덧붙이기만 — 기준 ref(기본 `origin/HEAD`, `--base <ref>` 로 바꾼다)의 `original.md` 가 지금 파일의 앞머리다. 기준에 그 파일이 없으면 견줄 것이 없다. 기준에 그 경로가 있는데 읽지 못하면 검사 불가다. 기본 기준을 모르면(`origin/HEAD` 가 없다) 검사 불가다 — `--base <ref>` 로 기준을 주거나 `git remote set-head origin -a` 로 기본 브랜치를 정한다. `--base` 로 준 기준을 못 읽어도 검사 불가다. 기준을 직접 주면 두 검사는 그 기준만큼만 믿을 수 있다 — 준 기준이 기본 브랜치가 아니거나 기본 브랜치를 모르는 레포이면 통과 · 쓰기 출력에 `알림: 기준 <ref> 는 사람이 준 것이다 …` 줄이 늘 나온다.」 남는 것 셋째 항목: 「덧붙이기 검사가 견줄 기준의 사본이 없으면 — 기준에 그 팀 폴더가 아직 없는 브랜치(로드맵을 처음 만드는 PR)다 — 로드맵의 `source_brief` 를 다른 brief 로 바꾸고 사본을 그 brief 로 다시 만들어도 이 검사를 지나간다. 로드맵 전체가 새 파일이고 그 PR 을 사용자가 통째로 승인하므로 코드로 보지 않는다. PR 에는 로드맵 파일의 `source_brief` 값으로 보인다. 기준의 사본에 옛 brief 의 구간이 있으면 `source_brief` 를 바꿔도 그 구간이 어긋남으로 남고, 사본을 다시 만들면 덧붙이기 검사가 거절한다.」 생성기 문단에 「생성기 명령도 `--base <ref>` 를 받는다. 검사 불가면 `create --layout team` · `update` · `original` 은 쓰지 않고 멈추고(종료 코드 1), `job new` 는 검사 불가 줄을 찍고 끝난다.」 를 더한다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 와 같은 둘. Expected: 새 행 모두 초록. 다른 붉음은 Global Constraints 의 뒤집히는 테스트 규칙대로(알려진 길잡이: sq5 무리 「기준을 모른다(origin/HEAD 를 지운 새 clone)」 의 0 → 3 — b21 A).

- [ ] **Step 5: 돌릴 락 · 커밋**

Run: `bash plugins/spec-distill/tests/test_team_write.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py` · `bash plugins/spec-distill/tests/test_team_tasks.sh` — 모두 초록.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_check.py plugins/spec-distill/scripts/team_write.py plugins/spec-distill/scripts/roadmap_write.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "fix(spec-distill): 기본 기준을 모르면 원자료 검사를 멈추고 생성기에 --base 를 연다"
```

---

### Task 3: 넣었다 지운 기록 · 결과물을 옮긴 로드맵 (b21 B · b20)

**Files:**
- Modify: `scripts/team_check.py` — `check_tree` 「8.」 의 `reached` 갈래, 새 도우미 둘, `SOURCE_NOT_ALLOWED` 꼬리
- Modify: `references/team-files.md` §3 출처 경로 항목 · 공시
- Test: `tests/test_team_write.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Consumes: Task 2 의 `check_tree` 기준(`commit` · `ref`).
- Produces: `team_check._is_shallow(top) -> bool`, `team_check._in_history(top, commit: str, rel: str) -> Optional[bool]`(있었으면 True · 없었으면 False · git 실패 None), 상수:

```python
GONE_FRAMING = ("출처 %s 가 기준 %s 의 이력에도 지금 HEAD 에도 없다 — 같은 브랜치에서 넣었다 지운 기록은 출처로 받지 않는다. "
                "기록을 되살리거나 기본 브랜치에 먼저 머지한다")
HISTORY_SHALLOW = "얕은 복제라 기준 %s 의 이력을 읽을 수 없어 출처 %s 가 기준 이력에 있었는지 보지 못했다"
SOURCE_NOT_ALLOWED = ("출처가 로드맵 source_brief(%s) · 그 audit · framing audit 가운데 하나가 아니다"
                      " — team 로드맵의 결과물(brief)은 옮기지 않는다(옮겼으면 그 경로로 되돌린다)")
```

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_team_write.sh` 1646행을 뒤집고, 그 아래에 행을 더한다.

```bash
assert_eq "$(srccheck)" "1" "AC1 넣었다 지운 기록: 커밋했다 지운 framing 꼴 파일의 줄은 rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처 docs/x/gone-seed.audit.md 가 기준 refs/remotes/origin/HEAD 의 이력에도 지금 HEAD 에도 없다" "AC1 넣었다 지운 기록: 사유"
assert_contains "$(cat "$T/chk.txt")" "기록을 되살리거나 기본 브랜치에 먼저 머지한다" "AC1 넣었다 지운 기록: 할 일"
```

양성 짝(기준 이력에 있던 기록): `SRC` 의 `main` 에 framing 꼴 파일 `docs/x/kept-seed.audit.md` 를 커밋해 `push` 하고 그 줄을 `plant` 한 뒤, 작업 브랜치에서 그 파일을 지워 커밋한다(push 하지 않는다) → `srccheck` 가 0. 지금 HEAD 에 있으면 0 인 행(1637)은 그대로 둔다.

얕은 복제(AC1 · Review Focus 1): `git clone -q --no-local --depth 2 "file://$T/src.git" "$T/shal"` 처럼 지운 커밋과 그 앞 커밋이 함께 든 얕은 복제를 만들고 `git -C "$T/shal" rev-parse --is-shallow-repository` 가 `true`, `cat-file -e "${gone_commit}^{commit}"` 가 성공하는지 픽스처로 확인한다(브랜치 이름 · 깊이는 그 픽스처에 맞춘다). 그 레포의 사본에 지운 기록 구간이 있으면:

```bash
assert_eq "$(shalcheck)" "3" "AC1 얕은 복제 · 지운 기록: rc 3"
assert_contains "$(cat "$T/chk.txt")" "얕은 복제라 기준" "AC1 얕은 복제: 사유"
```

같은 얕은 복제에서 지금 HEAD 에 있는 framing 꼴 파일의 구간만 든 사본은 0 이다(Review Focus 1).

b20 새 꼴 결과물(못 박음): `fresh nf` 로 새 레포를 만들고 `docs/iv/t-brief-interview.md` · `.audit.md` 를 `docs/superpowers/intent/n-context.md` · `n-context.audit.md` 로 복사해 커밋 · push 한 뒤 `ttc "$NF" "$T/nf.md" "${RD}nf" --brief docs/superpowers/intent/n-context.md --audit docs/superpowers/intent/n-context.audit.md` 로 만들고 커밋한다.

```bash
assert_eq "$(nfcheck)" "0" "AC5 새 폴더 · 새 이름 꼴 결과물: 나무 검사 rc 0"
```

b20 문구: 1606 · 1611 · 1624 · 1667행의 `assert_contains` 는 그대로 두고, 1606행 아래에 `assert_contains "$(cat "$T/chk.txt")" "team 로드맵의 결과물(brief)은 옮기지 않는다" "AC5 결과물을 옮긴 로드맵: 문구"` 를 더한다. `tests/test_team_docs.py` `test_result_check_edges` 에 `self.assertIn("team 로드맵의 결과물(brief)과 그 audit 는 옮기지 않는다", s3)` 를 더하고, 남는 것 첫째 단언(263 – 268행)을 Step 3 의 새 문장으로 바꾼다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_team_write.sh 2>&1 | grep -F '✗' | head -30` · `python3 plugins/spec-distill/tests/test_team_docs.py`
Expected: 지운 기록 · 얕은 복제 · 문구 행이 붉다. 새 꼴 결과물 행은 이미 초록이어야 한다(못 박음 — 붉으면 멈추고 보고한다).

- [ ] **Step 3: 고친다**

- `_is_shallow`: `git_bytes(top, "rev-parse", "--is-shallow-repository")` 의 출력이 `true` 면 True.
- `_in_history`: `git_bytes(top, "log", "-1", "--format=%H", commit, "--", ":(literal)" + rel)` — rc 0 이 아니면 None, 출력이 비지 않으면 True, 비면 False.
- 「8.」 `reached` 갈래에서 `source_problem` 이 None 이고 `s.source` 가 `brief_rel` · `audit_of(brief_rel)` 가 아닐 때(=framing 꼴로 받은 구간)만, 바이트 대조 앞에: `_has_path(top, head, s.source)` 면 지나간다. 아니면 `commit` 이 None 이면 `unknown` 에 `"%s: %s" % (where, "기준(%s)을 몰라 출처 %s 가 기준 이력에 있었는지 보지 못했다" % (ref, s.source))`, `_is_shallow(top)` 이면 `unknown` 에 `HISTORY_SHALLOW`, `_in_history(...)` 가 None 이면 `unknown` 에 「기준 이력을 읽지 못했다」 줄, False 면 `errors` 에 `"%s: %s" % (where, GONE_FRAMING % (s.source, ref))` 를 넣고 그 구간은 다음으로 넘어간다.
- 형식 정본 §3 출처 경로 항목의 공시 두 문장(「같은 브랜치에 framing audit 꼴을 … 커밋별 보기에서만 보인다.」)을 이 글로 바꾼다: 「같은 브랜치에 framing audit 꼴을 갖춘 파일을 새로 커밋하면 이 검사를 지나간다 — 그 파일은 PR 에 새 파일로 보인다. 그 꼴의 출처는 그 경로가 지금 HEAD 에 있거나 기준 이력에 한 번이라도 있었을 때만 받는다 — 같은 브랜치에서 넣었다 지운 기록은 어긋남이고, 기준 이력을 읽을 수 없으면(얕은 복제) 검사 불가다. 같은 브랜치에서 기록을 커밋하고 사본을 만든 뒤 그 기록을 지운 바른 흐름도 거절된다 — 기록을 되살리거나 기본 브랜치에 먼저 머지한다. 머지 커밋으로 머지된 뒤에는 그 기록의 커밋이 기준 이력에 들어가 다시 지나간다 — 이 검사는 머지 전에 막는다.」 그 항목 끝에 「team 로드맵의 결과물(brief)과 그 audit 는 옮기지 않는다 — 출처 검사는 로드맵 `source_brief` 의 경로 글자와 견주므로 옮기면 옛 경로를 적은 구간이 모두 어긋남이 된다. 새 폴더 · 새 이름 꼴의 결과물도 같은 글자 대조로 받는다.」 를 더한다.

- [ ] **Step 4: 통과를 본다** — Step 2 와 같은 명령, 새 행 모두 초록.

- [ ] **Step 5: 돌릴 락 · 커밋** — Task 2 Step 5 의 세 테스트.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_check.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "fix(spec-distill): 같은 브랜치에서 넣었다 지운 기록을 원자료 출처로 받지 않는다"
```

---

### Task 4: 출처가 그 뒤 고쳐졌을 때 기준 이력에서 찾기 (b3)

**Files:**
- Modify: `scripts/team_check.py` — 「8.」 대체 대조의 「같은 줄과도 다르다」 갈래, 새 도우미 하나
- Modify: `references/team-files.md` §3 대체 대조 문장
- Test: `tests/test_team_write.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Produces: `team_check._history_match(top, commit: str, s, brief_rel) -> Optional[str]` — 기준 이력에서 `s.source` 의 판을 새것부터 읽어 `_span(blob, s) == s.body` 이고 `source_problem(s.source, brief_rel, blob)` 가 None 인 첫 커밋, 없거나 git 이 실패하면 None. 이력은 `git_bytes(top, "log", "--format=%H", commit, "--", ":(literal)" + s.source)` 로 읽는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

파일 끝(`finish` 앞)에 둔다 — 앞 무리가 `TB` 의 줄에 기댄다. `SRC` 에서 `plant_nosha "$TB" "$TL"` 로 출처 커밋이 없는 구간을 만들고(대체 대조로 간다), `main` 에서 `$TB` 의 `$TL` 행을 다른 글로 바꿔 커밋 · push 한다.

```bash
assert_eq "$(srccheck)" "0" "AC4 출처가 그 뒤 고쳐짐: 기준 이력의 같은 줄과 같으면 rc 0"
assert_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "AC4: 어느 커밋의 줄과 같았는지 알림"
```

음성 짝: 1717행(다른 ref 의 위조 — 그 줄은 기준 이력 어디에도 없다)은 3 그대로이고, 그 아래에 `assert_contains "$(cat "$T/chk.txt")" "--base <그 커밋>" "AC4 이력에도 없음: 푸는 길"` 을 더한다. 1040 – 1042 · 1073 – 1076행(기준에 파일이 없음 · 읽지 못함)은 그대로다.

`tests/test_team_docs.py` `test_no_build_schedule_words` 의 107 – 108행 단언은 그대로 두고, `test_result_check_edges` 에 `self.assertIn("기준 이력에서 그 파일의 판을 거슬러", s3)` 를 더한다.

- [ ] **Step 2: 실패를 본다** — AC4 행이 3 으로 붉다.

- [ ] **Step 3: 고친다**

「같은 줄과도 다르다」 갈래에서 `hit = _history_match(top, commit, s, brief_rel)`. hit 이 있으면 `notes.append("%s %s 기준 %s 의 같은 줄과는 다르나 기준 이력의 커밋 %s 의 같은 줄과 같다" % (lead, say[0], ref, hit[:12]))`. 없으면 지금 `unknown` 줄 끝에 `" — 그 줄이 사본 그대로인 커밋이 있으면 `--base <그 커밋>` 으로 다시 검사한다"` 를 붙인다. 형식 정본 §3 「그 밖은 검사 불가이고 …」 항목 앞에 「기준의 같은 줄과 다르면 기준 이력에서 그 파일의 판을 거슬러 같은 줄이 사본과 바이트로 같은 판을 찾는다 — 찾으면 통과이고 그 커밋을 알림 줄로 낸다. 얕은 복제는 이력이 잘려 못 찾을 수 있다.」 를 더한다.

- [ ] **Step 4: 통과를 본다** · **Step 5: 돌릴 락 · 커밋** — Task 2 Step 5 의 세 테스트.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_check.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "fix(spec-distill): 출처가 뒤에 고쳐지면 기준 이력에서 같은 줄을 찾는다"
```

---

### Task 5: 출처 줄의 짝 표지 (b18)

**Files:**
- Modify: `scripts/team_files.py` — 표지 도우미 둘
- Modify: `scripts/team_write.py` — `wanted_sections` 의 brief 구간 표지, `framing_pair` 가 표지를 먼저 읽음
- Modify: `references/team-files.md` §3 표지 목록 · 다시 부를 때 문장
- Test: `tests/test_team_write.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Produces: `team_files.FRAMING_NOTE = "framing"`; `team_files.framing_note(path: str) -> str`(`"framing " + path`); `team_files.framing_of(note: str) -> Optional[str]` — `note.split(" · ")` 가운데 `"framing "` 로 시작하는 첫 토큰의 경로, 없으면 None. `team_write.framing_pair(existing, brief_rel)` 서명 그대로.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_team_write.sh` 에 표지 행과 파서 행을 더한다(`$T/fp.py` 처럼 `python3 -I` 로 `team_write.framing_pair` 를 부르는 작은 파일을 쓴다 — 바이트는 테스트가 짓는다).

```bash
assert_grep "$(marker_heads "$O" | grep 't-brief-interview\.md · 사용자 원문')" ' · framing docs/iv/t-seed-interview\.audit\.md -->$' "AC5 짝 표지: framing 을 찾은 사본의 brief 구간 출처 줄에 표지가 있다"
assert_eq "$(python3 -I "$T/fp.py" marked-apart)" "docs/iv/f.audit.md" "AC5 짝 표지: 차례가 떨어져 있어도 표지로 짝을 찾는다"
assert_eq "$(python3 -I "$T/fp.py" unmarked-apart)" "None" "AC5 옛 사본: 표지가 없으면 지금 차례 규칙(떨어지면 짝이 아니다)"
assert_eq "$(python3 -I "$T/fp.py" unmarked-adjacent)" "docs/iv/f.audit.md" "AC5 옛 사본: 표지 없는 바로 앞 짝은 그대로 짝이다"
assert_eq "$(python3 -I "$T/fp.py" marked-missing)" "None" "AC5 짝 표지: 표지가 가리키는 구간이 사본에 없으면 짝이 아니다"
```

`fp.py` 의 장면: `marked-apart` = [f.audit 원문 · f.audit 질문 전체 · 다른 brief 사용자 원문 · 이 brief 사용자 원문(표지 `framing docs/iv/f.audit.md`)], `unmarked-apart` = 같은 차례에 표지 없음, `unmarked-adjacent` = 다른 구간 없이 짝 바로 뒤에 표지 없는 brief 구간, `marked-missing` = 표지는 있고 f.audit 구간이 없음. 출처 줄은 `team_files.marker_line` 으로 짓는다.

`--framing-audit` 없이 다시 부르기: 표지가 있는 사본에서 상태 파일의 seed 자리 audit 를 지운 뒤(`lost` 가 생긴다) `original --brief …` 를 `--framing-audit` 없이 부르면 0 이다.

- [ ] **Step 2: 실패를 본다** — 위 행 가운데 표지 · `marked-apart` 가 붉다.

- [ ] **Step 3: 고친다**

- `wanted_sections`: `framing`(찾은 것 또는 준 것)이 있으면 brief 의 사용자 원문 구간 표지를 `team_files.framing_note(framing)` 로 한다. audit 의 사용자 원문 구간과 framing 구간의 표지는 지금 그대로다.
- `framing_pair`: 이 brief 의 첫 사용자 원문 구간 표지에서 `framing_of` 가 경로 P 를 내면, 사본 안에 출처 P 의 `원문` · `질문 전체` 구간이 모두 있을 때 P, 아니면 None. 표지가 없으면 지금 차례 규칙 그대로.
- 형식 정본 §3: 표지 항목을 「`<표지>` 는 셋이다 — `framing audit 없음` · `앞머리가 달라 통째로 다시 옮김` · `framing <경로>`(brief 의 사용자 원문 구간 — 그 brief 와 짝인 framing audit 의 경로). 둘 이상이면 ` · ` 로 잇는다.」 로. 「다시 부를 때(재분해)」 문장 앞에 「brief 구간에 `framing <경로>` 표지가 있고 사본에 그 경로의 원문 · 질문 전체 구간이 있으면 차례와 상관없이 짝으로 읽는다 — ② 를 주지 않아도 된다. 표지가 없는 옛 사본은 아래 차례 규칙으로 읽는다.」 를 더한다(257 – 261행이 문 문장은 고치지 않는다).

- [ ] **Step 4: 통과를 본다** — 알려진 길잡이: 186 – 187 · 1305 · 1324 · 1330 · 1372행의 `marker_heads` 단언이 brief 구간 표지로 바뀐다(b18). 203행(audit 구간)은 그대로여야 한다.

- [ ] **Step 5: 돌릴 락 · 커밋** — Task 2 Step 5 의 세 테스트 + `python3 plugins/spec-distill/tests/test_team_files.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_files.py plugins/spec-distill/scripts/team_write.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "feat(spec-distill): 원자료 사본 출처 줄에 framing 짝 표지를 둔다"
```

---

### Task 6: 줄바꿈 변환 (b4)

**Files:**
- Modify: `scripts/team_check.py` — `show_filtered` 새 함수
- Modify: `scripts/team_write.py` — `_committed` 의 견줌, `seed_gitattributes` 새 함수, `create_files` · `cmd_original` 이 부름
- Modify: `references/team-files.md` §1 팀 폴더 표 · §3 「출처 파일이 커밋돼 있고 …」 항목
- Test: `tests/test_team_write.sh`

**Interfaces:**
- Produces: `team_check.show_filtered(top, commit: str, rel: str) -> Optional[bytes]`(`cat-file --filters <commit>:<rel>`, 실패면 None); `team_write.GITATTRIBUTES = "intent/original.md -text\njobs/**/INTENT.md -text\n"`; `team_write.seed_gitattributes(txn, top: Path, team) -> list`(팀 폴더에 `.gitattributes` 가 없으면 거래로 쓰고 [], 있으면 쓰지 않고 그 파일에 두 줄이 다 없을 때만 알림 한 줄). `_committed(top, rel, W) -> (commit, blob)` — 돌려주는 바이트는 필터 없는 블롭(`team_check.show`)이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (파일 끝)

`fresh cr` 로 새 레포를 만들고 `git -C "$CR" config core.autocrlf true` 를 둔다. 픽스처 글을 커밋한 뒤 `git -C "$CR" rm -rq --cached . && git -C "$CR" reset -q --hard` 로 작업 트리를 다시 받아 brief 에 `\r` 이 생겼는지 픽스처로 확인한다(`grep -c $'\r' "$CR/docs/iv/t-brief-interview.md"` 가 0 이 아님).

```bash
assert_eq "$(ttc "$CR" "$T/cr.md" "${RD}cr")" "0" "AC6 core.autocrlf: create --layout team rc 0"
assert_eq "$(cat "$CR/${RD}cr/.gitattributes")" "$(printf 'intent/original.md -text\njobs/**/INTENT.md -text')" "AC6: 팀 폴더에 줄바꿈 변환을 끄는 .gitattributes"
```

팀 폴더를 커밋하고 다시 받은 뒤(`rm` + `checkout --`) `original.md` 에 `\r` 이 없음을 확인하고 `crcheck`(그 레포의 `team_layout.py check`)가 0 이다.

- [ ] **Step 2: 실패를 본다** — `create` 가 1(「커밋되지 않은 변경」)로 붉다.

- [ ] **Step 3: 고친다**

- `_committed`: 견줌을 `team_check.show_filtered(top, commit, rel) != work` 로, 돌려줄 바이트는 `team_check.show(top, commit, rel)`(None 이면 `NO_COMMIT` 꼴로 거절).
- `seed_gitattributes`: `create_files` 와 `cmd_original` 의 거래 안에서 팀 폴더를 쓸 때 부른다. 알림 글: `"팀 폴더의 .gitattributes 가 이미 있어 그대로 뒀다 — 줄바꿈 변환을 끄는 두 줄(%s)이 없으면 손으로 더한다" % " · ".join(GITATTRIBUTES.split("\n")[:2])`.
- 형식 정본 §1 팀 폴더 표에 `.gitattributes` 행(「원자료 사본과 과제 파일의 줄바꿈 변환을 끈다 — 원자료 사본은 CR 이 든 줄도 그대로가 계약이다」), §3 커밋 확인 항목에 「작업 트리 바이트는 필터를 거친 커밋 판(`git cat-file --filters`)과 견준다 — `core.autocrlf` 레포에서도 멈추지 않는다. 사본에 옮기는 바이트는 필터 없는 블롭이다.」 를 더한다.

- [ ] **Step 4: 통과를 본다** — 알려진 길잡이: 338행 `tree_of` 의 팀 폴더 파일 목록에 `./.gitattributes` 가 는다(b4).

- [ ] **Step 5: 돌릴 락 · 커밋** — Task 2 Step 5 의 세 테스트 + `python3 plugins/spec-distill/tests/test_team_files.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_check.py plugins/spec-distill/scripts/team_write.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_write.sh
git -C <worktree> commit -m "fix(spec-distill): core.autocrlf 레포에서 team 형식이 멈추지 않게 한다"
```

---

### Task 7: 받음 뒤 변경이 merge 안 손 고침을 센다 (b5)

**Files:**
- Modify: `scripts/roadmap_status.py:256-269` — `Git.touched`
- Modify: `references/team-files.md` §10 한계 문장
- Test: `tests/test_job_results.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Produces: `Git.touched(tip, excludes, paths)` 서명 · 돌려주는 꼴 그대로 — merge 커밋은 자동 merge 결과와 실제 커밋의 차이(`--diff-merges=remerge`)만 센다. Task 8 이 같은 「remerge 차이」 뜻을 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`tests/test_job_results.sh` 끝, `finish` 앞)

```bash
g checkout -q -b v/merge-hand "$GOOD" && g merge -q --no-ff --no-commit main && put src/e1/h.txt "merge 안에서 손으로 고친 고칠 자리" && g commit -qm "merge 안 손 고침" && g checkout -q main
assert_eq "$(rcpt v/merge-hand "$LINE_GOOD" | cut -d'|' -f1,2)" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/h.txt" "AC7 받음: merge 안에서 고칠 자리를 손으로 고치면 받은 뒤 바뀜(b5)"
```

`put` 이 `git add` 를 하지 않으면 그 줄에 `&& g add -- src/e1/h.txt` 를 붙인다. 기본 브랜치만 합친 merge 행(「받음: 기본 브랜치를 합친 merge 뿐이면 받음 그대로」)은 그대로 초록이어야 한다.

`tests/test_team_docs.py:227` 을 `self.assertIn("merge 커밋 안에서 손으로 고친 것(자동 merge 결과와 다른 것 — 충돌 풀이도 든다)은 센다", s10)` 로 바꾼다.

- [ ] **Step 2: 실패를 본다** — 새 행이 「받음||…」 로 붉다(구멍이 열려 있음).

- [ ] **Step 3: 고친다** — `touched` 의 `"--no-merges"` 를 `"--diff-merges=remerge"` 로, docstring 의 「merge 아닌 커밋이」 를 「커밋(merge 커밋은 자동 merge 결과와의 차이)이」 로. 형식 정본 §10 의 「merge 커밋 안에서 손으로 고친 것은 보지 못한다.」 를 「merge 커밋 안에서 손으로 고친 것(자동 merge 결과와 다른 것 — 충돌 풀이도 든다)은 센다.」 로.

- [ ] **Step 4: 통과를 본다** · **Step 5: 돌릴 락 · 커밋** — `bash plugins/spec-distill/tests/test_job_results.sh` · `bash plugins/spec-distill/tests/test_team_status.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/roadmap_status.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_job_results.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "fix(spec-distill): 받은 뒤 변경이 merge 커밋 안의 손 고침을 센다"
```

---

### Task 8: 담당자가 고치면 안 되는 파일 셋 (c1)

**Files:**
- Create: `scripts/job_guard.py`(새 책임은 별도 모듈 — 리더가 정함. E4 경로 예약 안)
- Modify: `scripts/team_check.py` — 「9.」 의 덧붙이기 판정(`original.startswith(old)`)을 `appended_only` 함수로 꺼내 「9.」 와 `job_guard` 가 함께 부른다(동작 같음)
- Modify: `scripts/job_results.py` — `_check` 가 `job_guard.guard` 를 부른다
- Modify: `references/team-files.md` — 461행 문장 · 결과 대조 절에 지킬 파일 문단
- Modify: `README.md:189` — 같은 문장
- Test: `tests/test_job_results.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Consumes(있는 함수를 쓴다 — 설계 §1.2 「받음 뒤 변경(b5)과 같은 함수」 · 있는 것 검토): `roadmap_status.Git` 의 `merge_base` · `touched`(Task 7 이 remerge 로 고친 그 함수 — 자기 커밋이 건드린 파일, merge 안 손 고침 포함) · `diff_names`(merge-base 판과 끝 판 사이의 남은 변경) · `changed_by`(어느 커밋이 건드렸는지 — 알림 · 사유의 커밋 번호) · `blob` · `absent` · `commit`, `job_results._oid`, `team_check.appended_only`, `team_layout.handbook(roadmaps_dir)` · `team_layout.HANDBOOK_FILE`, `team_files.TEMPLATES` · `intent_sections` · `decision_lines` · `decision_problem` · `SECTIONS`.
- 있는 함수로 안 되는 조각 하나: 공통 규칙 파일 **틀**의 레포 안 경로를 찾는 것 — 경로를 박지 않으려면 끝 판의 추적 파일 목록에서 찾아야 하는데 그 목록을 내는 도우미가 없다. 그 한 번만 `git.run("ls-tree", "-r", "--name-only", "-z", <tip>)`(이미 허용된 읽기 · 같은 Git 객체)을 쓴다.
- Produces: `team_check.appended_only(old: bytes, new: bytes) -> bool`(`new.startswith(old)` — 「9.」 가 이것을 부르게 바꾼다). 그리고:

```python
class Guard(NamedTuple):
    problems: list   # 거절 사유(결과 대조의 extra 로 들어간다)
    unknown: list    # 검사 불가 사유
    notes: list      # 알림 글(「알림: 」 없이 — 부르는 쪽이 붙인다)

def guard(git, main: str, tip: str, team, job: str) -> Guard
```

상수(글자 그대로):

```python
RULES_CHANGED = ("지킬 파일 %s 를 과제 브랜치에서 고쳤다(커밋 %s) — 규칙 파일은 리더가 상태 브랜치 · 기본 브랜치에서 쓰고, "
                 "공통 규칙 파일 틀 고침은 과제 브랜치 밖에서 한다. 그 변경을 되돌리는 커밋을 더한 뒤 다시 대조한다")
OTHER_JOB_CHANGED = ("다른 과제 폴더의 %s 를 과제 브랜치에서 바꿨다(커밋 %s) — 재분해(update)는 과제 브랜치 밖(로드맵 수정 브랜치)에서 한다. "
                     "그 변경을 되돌리는 커밋을 더한 뒤 다시 대조한다")
FIELD_CHANGED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 `결정` 줄 없이 고쳤다 — 재분해 뒤 손 고침이면 같은 커밋에 결정 기록 끝 "
                 "`- 결정 · <날짜> · 「…」` 줄을 함께 커밋하고, 아니면 그 변경을 되돌리는 커밋을 더한다")
RECORD_CHANGED = "과제 파일 %s 의 결정 기록 앞 줄을 바꾸거나 지웠다 — 결정 기록은 끝에 덧붙이기만 받는다. 그 변경을 되돌리는 커밋을 더한다"
MERGE_INTENT = ("과제 파일 %s 의 %s 칸을 merge 커밋 %s 안에서 손으로 고쳤다 — `결정` 줄이 있어도 받지 않는다. "
                "merge 가 아닌 커밋으로 고치거나 그 변경을 되돌리는 커밋을 더한다")
MERGE_RULES = "(merge 커밋 안의 손 고침 포함)"   # RULES_CHANGED · OTHER_JOB_CHANGED 의 커밋 칸 끝에 — touched 에만 나오고 changed_by 에 없을 때
REVERTED = ("지킬 파일 %s 를 커밋 %s 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 %s) — 받았다")
FIELD_REVERTED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 %s) — 받았다")
FIELD_DECIDED = "과제 파일 %s 의 %s 칸을 커밋 %s 가 같은 커밋의 `결정` 줄과 함께 고쳤다(재분해 뒤 손 고침) — 받았다"
```

판정(계획이 정함 — 「남는 변경」 은 merge-base 판과 끝 판을 견준다):
- `base = git.merge_base(tip, main)` — 과제 브랜치가 마지막으로 합친 기본 브랜치 자리(합친 적이 없으면 갈라진 자리). 못 읽으면 `unknown`.
- 지킬 경로: 규칙 파일 `team.rules` · 공통 규칙 파일 사본 `team_layout.handbook(team.roadmaps_dir)` · 공통 규칙 파일 **틀**(아래) · 다른 과제 폴더(`team.jobs + "/"` 아래, `team.job(job) + "/"` 밖). 다른 팀 폴더는 보지 않는다.
- 공통 규칙 파일 틀(AC7 의 「틀」 — 설계 §1.2 「공통 규칙 파일 틀 고침(틀과 이 레포 사본을 함께 고치는 일)」 · Constraints 의 역할 문서 틀과 같은 `templates/team/` 의 파일): 레포 전용 경로를 박지 않고 도출한다. 플러그인 뿌리 = `team_files.TEMPLATES.parent.parent`, 이름 = 그 뿌리의 `.claude-plugin/plugin.json` 의 `name`, 꼬리 = `"%s/%s" % (TEMPLATES.relative_to(뿌리).as_posix(), team_layout.HANDBOOK_FILE)`. 끝 판의 추적 파일(`ls-tree` 한 번) 가운데 `"<이름>/<꼬리>"` 와 같거나 `"/<이름>/<꼬리>"` 로 끝나는 경로가 틀이다 — 없으면(플러그인을 개발하지 않는 레포) 지킬 경로에 넣지 않는다. 틀은 거절 문구가 사본과 같다(`RULES_CHANGED`).
- 남은 변경: `git.diff_names(base, tip, 지킬 경로)` 에 나온 경로(자기 과제 폴더 아래는 뺀다) → `problems`. 커밋 칸은 `git.changed_by("%s..%s" % (main, tip), [그 경로])` 의 커밋 8자들을 ` · ` 로 잇고, `git.touched(tip, [main], [그 경로])` 에는 나오는데 `changed_by` 에 없으면(merge 안 손 고침뿐) 끝에 `MERGE_RULES` 를 붙인다.
- 되돌림(사용자 2026-11-27 「되돌렸으면 받고 알린다」): `git.touched(tip, [main], 지킬 경로)` 에 나오는데 남은 변경이 아닌 경로 → `notes` 에 `REVERTED` — 건드린 커밋(가장 앞)과 마지막으로 건드린 커밋 둘을 싣는다(AC7 「두 커밋이 `알림:` 줄로 나온다」).
  - 이 세기의 한 동작(설계 글자와 견줌 — 리더에게 돌려보냄): 과제 브랜치가 지킬 파일을 고친 뒤 기본 브랜치가 **같은 변경**을 들여왔고 과제 브랜치가 그것을 합쳤으면, merge-base 판과 끝 판이 같아 받고 `REVERTED` 알림을 낸다(그래서 알림 글이 「되돌렸다」 가 아니라 「끝에 남은 변경이 없다」 다). 설계 글자 「과제 브랜치 자신의 커밋들이 그 파일에 낸 변경만 차례로 이어 놓았을 때 남는 것이 없으면」 으로 읽으면 이 경우는 거절이다. 계획은 이 동작으로 짓고 리더의 답에 따라 바꾼다 — 거절로 가면 「기본 브랜치에 같은 변경이 있다」 를 가를 길(자기 커밋 diff 를 이어 붙이는 세기)이 새로 든다.
- 자기 과제 파일(`team.intent(job)`): 기준 글 = `base` 의 판. `base` 에 없고(`git.absent`) 자기 커밋 가운데 그 파일을 처음 더한 커밋(`changed_by` 에서 가장 앞이고 그 부모 판이 없는 것)이 있으면 그 커밋의 판이 기준이고, 칸 판정은 그 뒤 커밋만 본다(처음 더한 커밋의 규칙 파일 · 다른 과제 폴더 변경은 위 판정이 그대로 본다). 글을 머리(머리말 줄들) · 칸 셋(`SECTIONS[:3]`) · 결정 기록 줄(`decision_lines`)로 가른다 — 끝 판을 가르지 못하면 `problems`, 기준 판을 가르지 못하면 `unknown`.
  - 결정 기록: 기준 줄들을 `"\n".join(...)` 한 바이트가 끝 줄들의 앞머리가 아니면(`team_check.appended_only` 가 거짓) `RECORD_CHANGED`. merge 커밋이 결정 기록에 줄을 덧붙이기만 했으면(충돌 풀이) 이 판정을 지난다 — 결정 기록은 이 순 판정만 본다.
  - 칸(머리 포함): 끝 값이 기준 값과 다른 칸마다, 그 칸을 바꾼 마지막 자기 커밋 c 를 `changed_by` 의 차례(새것부터)로 찾는다. 커밋마다 `git.commit(c + "^2")` 이 있으면 merge 커밋이다.
    - merge 커밋의 손 고침 판정: 그 칸의 값이 두 부모(`c^1` · `c^2`) 어느 쪽의 값과도 다르면 그 merge 가 그 칸을 손으로 고친 것이다 → `problems` 에 `MERGE_INTENT`(같은 커밋에 `결정` 줄이 있어도 거절 — 사용자 2026-11-29 「결정 줄이 있어도 거절」) 를 넣고 그 칸은 끝낸다. 한쪽 부모와 같으면 그 merge 는 그 칸을 고치지 않은 것이고(결정 기록에만 줄을 덧붙인 merge 가 여기 든다) 더 앞 커밋으로 간다.
    - merge 아닌 c: 그 칸의 값이 `c^1` 판과 다르면 c 가 고친 커밋이다. c 가 같은 커밋에서 결정 기록 끝에 `- 결정 · ` 로 시작하고 `decision_problem` 이 None 인 줄을 더했으면 `notes` 에 `FIELD_DECIDED`, 아니면 `problems` 에 `FIELD_CHANGED`.
    - 끝 값이 기준 값과 같은데 그 칸을 바꾼 자기 커밋이 있으면 `notes` 에 `FIELD_REVERTED`(처음 고친 커밋 · 마지막으로 고친 커밋).
  - 칸 이름: 머리는 `머리`, 나머지는 `SECTIONS` 의 이름.

`job_results._check`: `scope` 를 구한 뒤 `g = job_guard.guard(git, main, tip, team, a.job)`; `g.unknown` 이 있으면 `Unchecked(g.unknown[0])`; `check_result(..., extra=_gate_reasons(...) + g.problems)`; 첫 줄 뒤 `GATE_OFF` 알림 다음에 `for n in g.notes: print("알림: %s" % n)`. 단계 계산의 받음 다시 계산(`receipt`)은 부르지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`tests/test_job_results.sh` 끝 「지킬 파일 셋 (c1 · AC7)」 무리)

변이는 있는 `variant` · `jr` · `decide` · `put` 으로 만든다. 행마다 rc 와 말을 함께 단언한다(`$TM` = 팀 폴더, `$JOB` 의 결과 파일 `$R1` 이름은 그 파일의 것을 쓴다).

| 변이 | 기대 rc | 출력에 있을 말 |
|---|---|---|
| `$TM/RULES.md` 한 줄 고침 | 1 | `지킬 파일 $TM/RULES.md 를 과제 브랜치에서 고쳤다` |
| `$TM/jobs/E2/INTENT.md` 고침 | 1 | `다른 과제 폴더의` · `과제 브랜치 밖` |
| `$TM/jobs/E9/INTENT.md` 새로 만듦(재분해를 과제 브랜치에서) | 1 | `다른 과제 폴더의` |
| 공통 규칙 파일 사본(`HANDBOOK.md`) 고침 | 1 | `과제 브랜치 밖에서 한다` |
| 공통 규칙 파일 틀만 고침 — 픽스처 레포에 `<이름>/templates/team/HANDBOOK.md` 꼴의 추적 파일을 두고(이름은 테스트가 플러그인 `plugin.json` 의 `name` 에서 읽는다) 그것만 고친 브랜치 | 1 | `지킬 파일` · `templates/team/HANDBOOK.md` |
| 틀 꼴의 파일이 없는 레포에서 같은 이름의 다른 자리(`docs/templates/team/HANDBOOK.md`) 고침 | 0 | 「지킬 파일」 글 없음(틀이 아니다) |
| 자기 INTENT 목표 칸을 `결정` 줄 없이 고침 | 1 | `목표 칸을 커밋` · `` `결정` 줄 없이 `` |
| 목표 칸 고침 + 같은 커밋에 `- 결정 · 2026-11-29 · 「재분해 뒤 목표 고침」` | 0 | `알림: 과제 파일` · `같은 커밋의 `결정` 줄과 함께` |
| 결정 기록의 앞 줄 하나 바꿈 | 1 | `결정 기록 앞 줄을 바꾸거나 지웠다` |
| 결정 기록 끝에 덧붙이기만(`decide`) | 0 | (지킬 파일 알림 없음) |
| 기본 브랜치에서 `RULES.md` · `jobs/E2/INTENT.md` 를 고쳐 push 한 뒤 과제 브랜치가 main 을 merge | 0 | 「지킬 파일」 · 「다른 과제 폴더」 글 없음 |
| main 을 merge 하는 커밋 안에서 `RULES.md` 를 손으로 고침 | 1 | `지킬 파일` · `merge 커밋 안의 손 고침 포함` |
| `RULES.md` 고침(커밋 X) → 되돌리는 커밋(Y) | 0 | `알림: 지킬 파일` · `끝에 남은 변경이 없다` · X 의 8자 · Y 의 8자(두 커밋을 다 싣는다) |
| `RULES.md` 고침 → main(그 파일의 다른 줄을 고침) merge → 되돌리는 커밋 | 0 | `끝에 남은 변경이 없다` |
| `RULES.md` 고침 → 기본 브랜치가 같은 변경을 들여옴 → merge | 0 | `끝에 남은 변경이 없다` (위 「이 세기의 한 동작」 — 리더 답에 따라 바뀔 행) |
| `RULES.md` 두 줄 고침 → 한 줄만 되돌림 | 1 | `되돌리는 커밋을 더한` |
| 목표 칸을 `결정` 줄 없이 고침 → 되돌림 | 0 | `알림: 과제 파일` · `끝에 남은 변경이 없다` |
| 목표 칸 고침 + 같은 커밋 `결정` 줄(커밋 A) → main merge 가 결정 기록에서 충돌해 줄을 덧붙이기만 하고 풂(merge B) | 0 | `같은 커밋의 `결정` 줄과 함께` · A 의 8자 (merge B 는 거절 사유가 아니다) |
| main merge 커밋 안에서 목표 칸을 손으로 고치고 같은 커밋에 `결정` 줄도 덧붙임 | 1 | `merge 커밋` · `` `결정` 줄이 있어도 받지 않는다 `` (사용자 2026-11-29) |
| 다른 팀 폴더의 `RULES.md` 고침 | 0 | 「지킬 파일」 글 없음 |
| 갈라진 뒤 기본 브랜치에서만 `RULES.md` 가 바뀜(과제 브랜치는 합치지 않음) | 0 | 「지킬 파일」 글 없음 (Review Focus 3) |

단순 작업: 과제 브랜치를 먼저 만들어 체크아웃하고 `job new` 로 과제 폴더를 만든 뒤 커밋 → 결정 기록에 덧붙임 → 결과 파일 → `jr` 가 0. 그 브랜치에서 처음 더한 커밋 뒤에 목표 칸을 고치면 1. 처음 더한 커밋에 `RULES.md` 변경을 함께 넣으면 1.

`tests/test_team_docs.py:54` 의 문장을 `"역할 문서는 알림이고 지킬 파일 셋은 결과를 받을 때 스크립트가 거절한다"` 로 바꾸고, `test_result_check_edges` 옆에 `self.assertIn("재분해(`update`)와 공통 규칙 파일 틀 고침은 과제 브랜치에서 하지 않는다", DOC.read_text(encoding="utf-8"))` 를 더한다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh 2>&1 | grep -F '✗' | head -40` · `python3 plugins/spec-distill/tests/test_team_docs.py`
Expected: 거절이어야 할 행이 0 으로 붉다(구멍이 열려 있음). 받는 행(덧붙이기 · main merge · 다른 팀)은 이미 초록이어야 한다 — 양성 대조.

- [ ] **Step 3: `scripts/job_guard.py` 를 쓰고 `_check` 에 잇는다** — 위 Interfaces 의 판정대로. 모듈 머리 docstring 에 무엇을 지키는지 한 문단, 파일 맨 위 `sys.path.insert(0, str(Path(__file__).resolve().parent))`. `roadmap_status` 는 맨 위에서 import 하지 않는다(받은 `git` 객체만 쓴다).

형식 정본: 461행을 「역할 문서는 알림이고 지킬 파일 셋은 결과를 받을 때 스크립트가 거절한다 — 이 문장은 역할 문서에 쓰지 않는다 — 일꾼이 읽는 문서가 스스로 그렇게 말하면 하지 않을 일의 무게가 깎인다.」 로. 결과 대조 절(`job_results.py check` 를 적은 절)에 설계 §1.2 의 표(지킬 것 · 거절하는 변경 · 받는 변경)와 다섯 문장 — 그 과제가 속한 팀의 것만 본다 · 남은 변경이 없으면 받고 알린다(기본 브랜치를 합쳐 들어온 변경은 세지 않는다) · 과제 파일을 처음 만드는 커밋은 기준이다 · 재분해(`update`)와 공통 규칙 파일 틀 고침은 과제 브랜치에서 하지 않는다 · 재분해 뒤 손 고침은 같은 커밋의 `결정` 줄로 받고 알린다(그 줄을 지어 붙이면 막지 못한다 · merge 커밋 안에서 칸을 고친 것은 `결정` 줄이 있어도 거절한다 — merge 커밋의 손 고침은 두 부모 어느 쪽과도 다른 것이다) — 을 적는다. README 189행의 「역할 문서는 알림이고 막는 것은 도구 권한이다 — 역할 문서의 하지 않을 일은 도구를 막지 않습니다.」 를 「역할 문서는 알림이고 지킬 파일 셋은 결과를 받을 때 스크립트가 거절한다 — 역할 문서의 하지 않을 일은 도구를 막지 않습니다.」 로.

- [ ] **Step 4: 통과를 본다** — Step 2 의 명령. 알려진 길잡이: 단순 작업 브랜치에서 받음 줄을 내는 `test_team_tasks.sh:143 · 381` · `test_start_bundle.sh:449` 는 처음 더한 커밋 규칙으로 그대로여야 한다 — 붉으면 그 원인을 표에 적기 전에 멈추고 보고한다.

- [ ] **Step 5: 돌릴 락 · 커밋**

Run: `bash plugins/spec-distill/tests/test_job_results.sh` · `bash plugins/spec-distill/tests/test_team_write.sh`(「9.」 가 `appended_only` 를 부르게 바뀌었다 — 동작 같음) · `bash plugins/spec-distill/tests/test_team_tasks.sh` · `bash plugins/spec-distill/tests/test_start_bundle.sh` · `python3 plugins/spec-distill/tests/test_team_results.py` · `python3 plugins/spec-distill/tests/test_team_docs.py` · `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`(AC8 — 막는 옵션 글자 0 그대로) · Global Constraints 의 새 파이썬 파일 락 넷.

```bash
git -C <worktree> add plugins/spec-distill/scripts/job_guard.py plugins/spec-distill/scripts/team_check.py plugins/spec-distill/scripts/job_results.py plugins/spec-distill/references/team-files.md plugins/spec-distill/README.md plugins/spec-distill/tests/test_job_results.sh plugins/spec-distill/tests/test_team_docs.py
git -C <worktree> commit -m "feat(spec-distill): 결과 대조가 담당자의 규칙 · 남의 과제 · 자기 과제 파일 고침을 거절한다"
```

---

### Task 9: 이름과 자리 (b9 · b1 1f · b15 · b1 1e · b12)

**Files:**
- Modify: `scripts/team_layout.py:78-82` — `team_name_problem`
- Modify: `scripts/team_write.py` — `job_name_refusal` 의 에픽 꼴 검사, `cmd_job_new` 의 폴더 경로 · 지금 브랜치 검사
- Modify: `scripts/team_rules.py` — `_candidates`
- Modify: `references/team-files.md` §2(단순 작업 · `job new`) · `candidates` 종료 코드 줄(517 – 518행)
- Test: `tests/test_team_layout.py` · `tests/test_team_write.sh` · `tests/test_team_rules.sh`

**Interfaces:**
- Produces: `team_write.JOB_BRANCH = "지금 브랜치(%s)가 --branch(%s)와 다르다 — %s 를 체크아웃한 worktree 에서 돌린다"`; `team_write.FOLDER_PATH = "--paths 의 %s 는 폴더다 — 폴더는 `/` 로 끝낸다(%s/)"`. `cmd_job_new` 의 검사 차례: 이름(`job_name_refusal`) → 폴더 경로 → 지금 브랜치 → 표준 입력 읽기.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_team_layout.py` `test_team_from_roadmap` 에(그 테스트의 `roadmaps_dir` 값을 쓴다):

```python
for bad in ("..", "."):
    with self.assertRaises(ValueError):
        L.team_from_roadmap(DIR, DIR + bad + "/roadmap.md")
self.assertIsNotNone(L.team_name_problem(".."))
self.assertIsNone(L.team_name_problem("x"))
```

`tests/test_team_write.sh`:

```bash
assert_eq "$(rzjob e7)" "1" "AC9 job new --name e7: 소문자 에픽 번호 꼴도 거절"
assert_contains "$(cat "$T/out.txt")" "은 에픽 번호 꼴이다" "AC9 e7: 사유"
assert_eq "$(jobnew_on main --name off-branch --branch fix/elsewhere --paths src/a.txt --goal x < "$T/said.bin")" "1" "AC9 다른 브랜치에서 부른 job new: rc 1"
assert_contains "$(cat "$T/out.txt")" "지금 브랜치(main)가 --branch(fix/elsewhere)와 다르다" "AC9 다른 브랜치: 사유"
assert_eq "$(jobnew_on fix/dir --name dir-noslash --branch fix/dir --paths src --goal x < "$T/said.bin")" "1" "AC9 끝 / 없는 폴더 paths: rc 1"
assert_contains "$(cat "$T/out.txt")" "--paths 의 src 는 폴더다" "AC9 끝 / 없는 폴더: 사유"
assert_eq "$(jobnew_on fix/dir --name dir-slash --branch fix/dir --paths src/ --goal x < "$T/said.bin")" "0" "AC9 양성: 바른 브랜치 · 끝 / 붙은 폴더는 rc 0(Review Focus 5)"
```

`jobnew_on <브랜치> <인자…>` 는 그 브랜치를 체크아웃(없으면 만든다)하고 `jobnew` 를 부르는 도우미로 더한다. 쓴 과제 폴더는 행 뒤에 지운다.

`tests/test_team_rules.sh`: 팀 규칙 파일이 없는 팀에서 `candidates` 가 1 이고 출력에 `RULES.md: 파일이 없다` 가 있다. 있을 때의 0 행(76 – 81)은 그대로.

- [ ] **Step 2: 실패를 본다** — 다섯 무리가 붉다.

- [ ] **Step 3: 고친다**

- `team_name_problem`: `name in (".", "..")` 이면 `"팀 이름으로 . · .. 을 쓰지 않는다(%r)" % name`.
- `job_name_refusal`: `BLOCK_ID_RE.fullmatch(name)` 을 `re.fullmatch(BLOCK_ID_RE.pattern, name, re.IGNORECASE)` 로. 이러면 `e7` 뿐 아니라 `v2` · `s3` · `k8s` · `i18n` 같은 이름도 거절된다 — 사용자에게 알렸고 설계 §1.3 글자 그대로 간다(리더 2026-11-29). 형식 정본의 문장에 이 예를 함께 적는다.
- `cmd_job_new`: 이름 검사 뒤 `paths` 가운데 `/` 로 끝나지 않고 `(top / p).is_dir()` 인 것이 있으면 `W.Refused(FOLDER_PATH % (p, p))`. 그다음 `team_check.git_bytes(top, "rev-parse", "--abbrev-ref", "HEAD")` 가 rc 0 이 아니거나 출력이 `branch` 와 다르면 `W.Refused(JOB_BRANCH % (출력 또는 "알 수 없음", branch, branch))`. 커밋은 지금처럼 하지 않는다.
- `_candidates`: `rules` 가 None 이면 `_check` 가 어긋남을 낼 때와 같은 꼴로 `FIRST_HEAD + "어긋남 1개"` 와 `"%s: %s" % (op.team.rules, NO_FILE)` 를 내고 1.
- 형식 정본: §2 의 `job new` 문장에 「지금 브랜치가 `--branch` 와 다르면 거절한다 — 그 브랜치를 체크아웃한 worktree 에서 돌린다. `paths` 의 폴더가 작업 트리에 있는데 `/` 로 끝나지 않으면 거절한다. 에픽 번호 꼴 검사는 대소문자를 가리지 않는다.」, `candidates` 줄을 「`candidates` 는 팀 규칙 파일이 없으면 `check` 와 같이 `<경로>: 파일이 없다` 줄과 1 로 끝난다.」 로.

- [ ] **Step 4: 통과를 본다** — 알려진 길잡이(b15 · b1 1f): `test_team_write.sh` 의 `jobnew` · `sqjob` 픽스처(825 · 848 · 850 · 930 · 976 · 1003행 근처)는 `--branch` 브랜치를 먼저 체크아웃하게, `test_team_tasks.sh` 의 `newjob`(58 · 62 · 66 · 116행 — 머리 `branch` 를 일부러 다르게 만든 과제)은 그 브랜치에서 만든 뒤 머리를 고쳐 커밋하는 꼴로, 311행(detached HEAD)은 브랜치에서 만든 뒤 detached 로, `test_team_review_entry.sh:141` 은 `fix/entry` 를 체크아웃해 만든다. 1448행 `rzjob e7x` 의 0 은 1 로 바뀐다(대소문자 없이 보면 `E7x` 꼴). 모두 표에 적는다.

- [ ] **Step 5: 돌릴 락 · 커밋** — `python3 plugins/spec-distill/tests/test_team_layout.py` · `bash plugins/spec-distill/tests/test_team_write.sh` · `bash plugins/spec-distill/tests/test_team_tasks.sh` · `bash plugins/spec-distill/tests/test_team_review_entry.sh` · `bash plugins/spec-distill/tests/test_team_rules.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/team_layout.py plugins/spec-distill/scripts/team_write.py plugins/spec-distill/scripts/team_rules.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_layout.py plugins/spec-distill/tests/test_team_write.sh plugins/spec-distill/tests/test_team_tasks.sh plugins/spec-distill/tests/test_team_review_entry.sh plugins/spec-distill/tests/test_team_rules.sh
git -C <worktree> commit -m "fix(spec-distill): 팀 이름 . · .. · 소문자 에픽 꼴 · 다른 브랜치 job new · 끝 / 없는 폴더를 거절한다"
```

---

### Task 10: 역할 이름 폴더의 로드맵 알림 · 과제 paths 겹침 정보 (b14 · b16)

**Files:**
- Modify: `scripts/roadmap_model.py` — `role_folder_notes` 새 함수
- Modify: `scripts/conductor_ledger.py:757-800` — `_default_roadmaps` 가 알림도 돌려주고 `c_roadmaps` 가 표준 오류에 낸다
- Modify: `scripts/control_plane.py` — 현황 화면(`show` 의 전체 지도)에 같은 알림(사용자 2026-11-29 「현황 화면에도 낸다」). `gather` 가 `view["role_notes"]` 를 채우고 `show_text` 가 싣는다
- Modify: `scripts/roadmap_status.py` — 로드맵 밖 과제의 겹침(`job_overlaps`)과 그 렌더
- Modify: `references/team-files.md`(로드맵 밖 과제 · 겹침 문장)
- Test: `tests/test_roadmap_model.py` · `tests/test_conductor_ledger.py` · `tests/test_team_tasks.sh`

**Interfaces:**
- Produces: `roadmap_model.role_folder_notes(paths, read, roadmaps_dir: str) -> list` — `_roadmap_shape` 사유가 역할 이름 폴더인 `.md` 가운데 `read(path)` 의 머리말 `type` 이 `roadmap` 인 것마다 `"역할 이름 폴더(%s)의 로드맵은 목록에 싣지 않는다 — 폴더 이름을 바꾼다: %s" % (역할, path)`(읽지 못하면 건너뛴다). `conductor_ledger._default_roadmaps(root, main) -> (found, unchecked, notes)`. `roadmap_status.job_overlaps(blocks: list, jobs: dict, names) -> list` — `jobs` 는 {과제 이름: 머리 paths 목록}, 끝나지 않은 블록(`stage` 가 `DONE` 밖)의 `reserved` 와 `overlaps` 와 같은 규칙(`_shared` · `_reserves`)으로 견준 `{"job": 이름, "block": 블록 번호, "paths": [...]}` 목록.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`tests/test_roadmap_model.py`:

```python
def test_role_folder_roadmap_is_noted(self):   # b14 · AC9
    text = "---\ntype: roadmap\n---\n# r\n"
    paths = [self.DIR + "leader/roadmap.md", self.DIR + "x/roadmap.md", self.DIR + "worker/notes.md"]
    read = lambda p: text if p.endswith("roadmap.md") else "---\ntype: note\n---\n"
    self.assertEqual(M.role_folder_notes(paths, read, self.DIR),
                     ["역할 이름 폴더(leader)의 로드맵은 목록에 싣지 않는다 — 폴더 이름을 바꾼다: %sleader/roadmap.md" % self.DIR])
```

375행(역할 폴더의 글은 `tree_entries` 가 읽지 않는다)은 그대로다.

`tests/test_conductor_ledger.py`: `roadmaps` 명령 픽스처에 `<roadmaps_dir>leader/roadmap.md`(`type: roadmap`)를 더한 레포에서 표준 출력이 그 파일이 없을 때와 바이트로 같고 표준 오류에 `알림: 역할 이름 폴더(leader)의 로드맵은 목록에 싣지 않는다` 가 있으며 종료 코드가 같다(Review Focus 4). 그 테스트 파일의 `roadmaps` 테스트 도우미가 표준 오류를 따로 잡지 않으면 잡게 한다.

`tests/test_control_plane.sh`: 기본 브랜치에 `<roadmaps_dir>leader/roadmap.md`(`type: roadmap`)를 둔 픽스처에서
- `control_plane.py show` 출력에 `알림: 역할 이름 폴더(leader)의 로드맵은 목록에 싣지 않는다` 줄이 한 번 있고, 「캐시를 쓰지 못했다」 줄이 있으면 그 앞이다. 같은 명령을 한 번 더 부른 출력(캐시를 맞힌다)에도 그 줄이 있다.
- `control_plane.py statusline` · `show --tasks` 의 출력은 그 파일이 없을 때와 바이트로 같다(시각 글자는 그 테스트 파일이 이미 쓰는 길로 지운다).
- 그 파일이 없는 픽스처의 `show` 출력에는 `알림: 역할 이름 폴더` 가 없다.

`tests/test_team_tasks.sh`: 로드맵 밖 과제의 `paths` 가 끝나지 않은 블록의 예약과 겹치면 `roadmap_status.py <로드맵>` 출력에 `↔ 과제 <과제 이름>: <경로>` 줄이 있고, 그 블록의 병렬 권장 목록(`--json` 의 `parallel`)에 과제 이름이 없다. 겹침이 없는 과제 하나뿐인 507 – 509행은 그대로.

- [ ] **Step 2: 실패를 본다**

- [ ] **Step 3: 고친다**

- `role_folder_notes` 는 `find_roadmaps` 를 바꾸지 않고 따로 둔다.
- `_default_roadmaps` 가 같은 `entries` · 읽기로 `role_folder_notes` 를 불러 셋째로 돌려주고, `c_roadmaps` 가 `print("[spec-distill] 알림: %s" % n, file=sys.stderr)`. 종료 코드와 표준 출력은 그대로.
- `control_plane` (계획이 정함):
  - 자리: `gather` 의 로드맵 경로 인자가 없는 갈래에서 `listing` 이 낸 `tree` 가운데 `_roadmap_shape` 사유가 역할 이름 폴더인 `.md` 만 골라, 있을 때만 `cat_batch(repo, <그 blob 들>)` 로 읽고 `role_folder_notes` 를 불러 `view["role_notes"]` 에 둔다(없으면 `[]` — git 을 더 부르지 않는다). 현황 캐시 밖에서 계산한다 — 캐시를 맞혀도 알림이 빠지지 않는다. `view` 를 만드는 자리(`"notes": []` 옆)에 `"role_notes": []` 를 둔다.
  - 화면: `show_text(items, interview, notes, first_line_fn, select_error=None, role_notes=())` — 면담 줄 뒤 · 「캐시를 쓰지 못했다」 줄 앞에 `clean("알림: %s" % n)` 한 줄씩. `cmd_show` 가 전체 지도를 내는 두 자리(1446 · 1458행 근처)에서 `v.get("role_notes", [])` 를 넘긴다.
  - 싣지 않는 표면: 상태줄(`statusline` — 한 줄을 다른 프로그램이 읽는다) · `show --tasks`(작업 목록 탭 줄) · 에픽 보기 · 경로 인자로 연 한 로드맵 보기. 이 셋의 출력은 그대로다.
- `roadmap_status.build` 의 team 갈래: `task_jobs` 에 넘기는 `scan` 이 받은 과제의 `id` · `reserved` 를 모은다(`reserve_notes` 결과는 그대로 돌려준다). `task_jobs` 뒤 `report["job_overlaps"] = job_overlaps(<그 build 의 blocks>, 모은 것, names)`. `parallel_with` 는 그 앞에서 이미 계산되므로 손대지 않는다. `render`: `"job_overlaps" in report` 일 때만 겹침 수에 그 수를 더하고 `"    %s ↔ 과제 %s: %s" % (o["block"], o["job"], " · ".join(o["paths"]))` 줄을 블록 겹침 줄 뒤에 둔다. 머리 줄의 정보 수에도 더한다(team 로드맵만).
- 형식 정본: 로드맵 밖 과제 문장 가까이에 「로드맵 밖 과제의 `paths` 가 끝나지 않은 블록의 경로 예약과 겹치면 겹침 정보 줄에 싣는다 — 병렬 권장 목록에는 넣지 않고 종료 코드를 바꾸지 않는다.」, 로드맵 찾기 문장 가까이에 「역할 이름 폴더에 둔 `type: roadmap` 파일은 로드맵 목록에서 빠진다 — 그때 지휘자의 로드맵 목록은 표준 오류에, 현황 화면은 지도 끝에 알림 한 줄을 낸다. 상태줄과 작업 목록에는 싣지 않는다.」.

- [ ] **Step 4: 통과를 본다** · **Step 5: 돌릴 락 · 커밋** — `python3 plugins/spec-distill/tests/test_roadmap_model.py` · `python3 plugins/spec-distill/tests/test_conductor_ledger.py` · `bash plugins/spec-distill/tests/test_team_tasks.sh` · `bash plugins/spec-distill/tests/test_roadmap_status.sh` · `bash plugins/spec-distill/tests/test_control_plane.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/roadmap_model.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/scripts/control_plane.py plugins/spec-distill/scripts/roadmap_status.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_roadmap_model.py plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_control_plane.sh plugins/spec-distill/tests/test_team_tasks.sh
git -C <worktree> commit -m "feat(spec-distill): 역할 이름 폴더의 로드맵과 로드맵 밖 과제 겹침을 알린다"
```

---

### Task 11: 지휘 기록 스크립트의 셋 (b13 · b1 1g)

**Files:**
- Modify: `scripts/conductor_ledger.py` — `team_intent`(667), `c_pr_refresh`(1702), `status_notice` 새 함수와 `c_pr_refresh` · `c_pr_record` · `c_pr_handoffs`
- Modify: `references/team-files.md`(지휘 기록이 INTENT.md 에 쓰는 문장 가까이)
- Test: `tests/test_conductor_ledger.py`

**Interfaces:**
- Produces:

```python
NO_TEAM_ROADMAP = "%s 는 team 과제 폴더 꼴의 경로인데 그 팀의 로드맵 %s 가 없다 — 설계문서 본문에 쓰지 않았다"
RESET_UNCOUNTED = "세지 못한 블록이 있어 PR 캐시를 비우지 않았다 — %s"
STATUS_3 = "상태 보고가 검사 불가(3)로 끝났다 — %s"

def status_notice(rep: dict) -> list   # rep["exit"] == 3 이면 [STATUS_3 % (사유들을 " · " 로, 없으면 "이유 없음")], 아니면 []
```

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`tests/test_conductor_ledger.py`)

- `test_team_job_path_without_roadmap_stops`: 로드맵 폴더 아래 `t/jobs/x/design.md` 꼴의 설계문서(그 팀의 `roadmap.md` 없음)로 지휘 기록 명령(`team_intent` 를 거치는 `record` 류 — 그 파일의 기존 테스트가 부르는 꼴)을 부르면 rc 3, 출력에 `team 과제 폴더 꼴의 경로인데 그 팀의 로드맵`, 설계문서 바이트가 그대로다. 같은 경로 꼴이 옛 형식 로드맵만 있는 레포에서도 같다(AC11).
- `test_reset_with_uncounted_blocks_keeps_cache`(세지 못한 블록 픽스처 클래스 — 2498행 근처): `claim` 뒤 PR 캐시에 줄 하나를 두고(그 클래스의 다른 테스트가 쓰는 길로) `pr-refresh --reset` → rc 3, 출력에 `세지 못한 블록이 있어 PR 캐시를 비우지 않았다`, 캐시 줄이 그대로, `self.calls == []`.
- `test_pr_commands_carry_exit_3_reason`: 단계가 있는 블록과 검사 불가 사유가 함께인 상태 보고(종료 코드 3)에서 `pr-refresh` 출력에 `[spec-distill] 알림: 상태 보고가 검사 불가(3)로 끝났다 — <사유>` 가 있다. 종료 코드 0 인 보고에서는 그 줄이 없다(AC11 — 세지 못한 블록이 없는 옛 형식 로드맵의 `pr-*` 출력은 그대로). 세지 못한 블록이 없는데 다른 사유로 3 인 옛 형식 로드맵에서도 그 줄은 나온다 — 계획이 AC10 쪽을 골랐다(Task 12 Step 1 의 예외 · 리더에게 돌려보낸 물음).

- [ ] **Step 2: 실패를 본다**

- [ ] **Step 3: 고친다**

- `team_intent`: `hit` 이 있고 `roadmap.is_file()` 이 아니면 `raise Fail(3, NO_TEAM_ROADMAP % (rel, team.roadmap))`.
- `c_pr_refresh`: `uncounted` 를 구한 바로 뒤 `if a.reset and uncounted: raise Fail(3, RESET_UNCOUNTED % " · ".join(uncounted))` — gh 를 부르기 전 · `update` 전.
- `status_notice` 를 세 `pr-*` 명령이 보고를 얻은 뒤 `print("[spec-distill] 알림: %s" % n)` 로 낸다(`_status_with_copies` 를 쓰는 곳은 그 보고로).
- 형식 정본: 「team 과제 폴더 꼴의 경로인데 그 팀의 로드맵이 없으면 지휘 기록 명령은 검사 불가(3)로 멈추고 설계문서 본문에 쓰지 않는다 — 옛 형식 로드맵만 있는 레포에서도 같다.」

- [ ] **Step 4: 통과를 본다** · **Step 5: 돌릴 락 · 커밋** — `python3 plugins/spec-distill/tests/test_conductor_ledger.py` · `bash plugins/spec-distill/tests/test_human_record.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py`.

```bash
git -C <worktree> add plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_conductor_ledger.py
git -C <worktree> commit -m "fix(spec-distill): 지휘 기록이 로드맵 없는 과제 경로 · 세지 못한 블록에서 멈추고 상태 3 의 사유를 싣는다"
```

---

### Task 12: 옛 형식 바이트 대조 · 판 · 마지막 전체 리뷰 · 커버리지 (AC11 · AC36 · AC37)

**Files:**
- Modify: `.claude-plugin/plugin.json`(판) · `CHANGELOG.md`
- Modify: 설계문서 `## 미룸`(미룸 · 빠짐이 있을 때만)
- 기록(추적 안 됨): `.claude/e4-plan1/ac11/` · `.claude/e4-plan1/ac-report.md` · `.claude/e4-plan1/flipped-tests.md`

- [ ] **Step 1: AC11 — 옛 형식 출력의 바이트 대조**

`.claude/e4-plan1/base-commit` 의 커밋 스크립트를 `$TMPDIR/base` 에 풀고(`git -C <worktree> archive <base> plugins/spec-distill/scripts | tar -x -C "$TMPDIR/base"`), 옛 스크립트와 지금 스크립트를 같은 꼴의 대상에서 차례로 돌려 출력을 견준다(복합 명령은 job tmp 스크립트 파일로). 이 레포에는 team 형식 로드맵이 없다 — 레포 전체가 「옛 형식 로드맵만 있는 레포」 다.

- 읽기만 하는 명령(이 worktree 에서 같은 순간에): `git -C <worktree> ls-files 'docs/superpowers/roadmaps/*/*.md' | xargs grep -l '^type: roadmap' | xargs grep -L '^layout: team'` 의 로드맵마다 `roadmap_status.py <로드맵>`(첫 줄의 `받은 시각: …` 은 `sed 's/받은 시각: [^)]*/받은 시각: -/'` 로 지운다) · `roadmap_status.py --json <로드맵>`(`fetched_at` 를 지운 JSON) · `conductor_ledger.py roadmaps` 의 표준 출력.
- 쓰는 명령(바깥과 이 레포의 상태에 쓰지 않게 임시 사본에서): 옛 쪽 · 지금 쪽마다 `git clone -q --no-local <worktree> "$TMPDIR/ac11-<쪽>"` 로 사본을 하나씩 같은 꼴로 만든다(같은 커밋 · `git -C <사본> remote set-head origin <worktree 의 지금 브랜치>` 로 같은 `origin/HEAD`). `PATH` 앞에 `[]` 만 내는 가짜 `gh` 를 둔다(네트워크에 나가지 않는다). 사본 안에서 각 쪽의 스크립트로, 위 로드맵마다 `conductor_ledger.py claim --roadmap <로드맵> --session ac11` → `pr-refresh --roadmap <로드맵> --session ac11` → 블록마다 `pr-handoffs --roadmap <로드맵> --epic <블록>` → 첫 블록에 `pr-record --roadmap <로드맵> --session ac11 --epic <블록> --pr 1 --drop`(그 명령의 실제 인자 꼴로)을 돌려 표준 출력 · 표준 오류 · 종료 코드를 모은다. 출력의 채운 시각(`… 에 채웠다`)은 지운다.
- 현황 화면: 같은 두 사본에서 각 쪽의 `control_plane.py show` 를 한 번씩 돌린다(사본마다 캐시가 따로다). 지운 시각 글자(받은 시각 · n분 전 등 돌린 때에 따라 바뀌는 칸)는 무엇을 지웠는지 보고에 적는다.

Expected: 모든 `diff` 가 비었다. 단 하나의 예외 — 상태 보고가 세지 못한 블록 **아닌** 사유로 종료 코드 3 인 옛 형식 로드맵에서는 `pr-*` 출력에 `[spec-distill] 알림: 상태 보고가 검사 불가(3)로 끝났다 — …` 한 줄이 더해지는 것만 다르다(계획이 고른 쪽 — AC10 「상태 보고의 종료 코드 3 의 사유가 `pr-*` 출력에 실린다」 와 AC11 셋째 문장 「사유 싣기는 옛 형식 로드맵에서도 같다」 를 따랐다. AC11 둘째 문장 「세지 못한 블록이 없는 옛 형식 로드맵의 `pr-*` 명령 출력도 앞뒤로 같다」 와는 이 경우에 글자가 부딪친다 — 리더에게 돌려보낸 물음이다). 그런 로드맵이 있으면 이름과 그 한 줄을 보고에 적는다. 그 밖의 차이가 있으면 멈추고 차이를 보고한다.

- [ ] **Step 2: 판과 CHANGELOG**

`git -C <worktree> show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판에서 minor 를 올린다(patch 0). `gh pr list --state open` 에서 spec-distill 판을 바꾸는 PR 이 같은 번호를 잡았는지 보고(지금 #346 이 10.2.0) 겹치면 마지막 보고에 적는다 — 번호는 바꾸지 않는다(머지 차례는 리더가 정한다). `CHANGELOG.md` 맨 위에 `## [<판>] — <오늘 날짜>` 와 `### Added`(지킬 파일 셋 거절 · 생성기 `--base` · 짝 표지 · 팀 폴더 `.gitattributes` · 겹침 정보 · 역할 폴더 알림) · `### Changed`(기본 기준을 모르면 검사 불가 · 넣었다 지운 기록 거절 · 이력 대체 대조 · 받은 뒤 바뀜이 merge 안 손 고침을 셈 · `original` 이 검사 불가에서 멈춤 · `candidates` 1) · `### Fixed`(팀 이름 `.` · `..` · 소문자 에픽 꼴 · 다른 브랜치 `job new` · 끝 `/` 없는 폴더 · 로드맵 없는 과제 경로 · `pr-refresh --reset` · 상태 3 사유)를 적는다. Global Constraints 의 다섯 낱말 규칙을 지킨다.

Run: `python3 plugins/spec-distill/tests/test_team_docs.py` · `bash shared/tests/test_changelog_integrity.sh` — 초록.

```bash
git -C <worktree> add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git -C <worktree> commit -m "chore(spec-distill): 판을 올리고 계획 1 의 바뀜을 CHANGELOG 에 적는다"
```

- [ ] **Step 3: 마지막 전체 리뷰**

리뷰 agent(쓰기 도구 없는 역할 · 가장 능력 있는 모델)에게 브랜치 전체(`git diff <base-commit>..HEAD`)와 이 계획 · 설계문서를 주고 넷을 묻는다. 보내는 글에 Global Constraints 의 공유 잠금 줄을 그대로 싣는다.
1. 설계문서 `## Acceptance Criteria` 의 이 계획 몫 — AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC8 · AC9 · AC10 · AC11 · AC36 · AC37 — 마다 한 줄씩 `AC1: 구현됨 — <근거(커밋 · 테스트 이름)>` 꼴로 판정(구현됨 · 미룸 · 빠짐 가운데 하나). AC37 은 머지 전 대조가 돌기 전이면 「미룸 — 머지 전 대조에서 잰다」 다.
2. §행 대조의 계획 1 조각(b2 · b3 · b4 · b5 · b9 · b12 · b13 · b14 · b15 · b16 · b18 · b20 · b21 · b1 1e · 1f · 1g · c1)마다 처분대로 된 근거(AC36).
3. 설계문서 `## 있는 것 검토` 절이 고른 것(덧붙이기 판정 — `team_check.appended_only` · `touched` 세기 · `_has_path` · 조상 판정 · `team_layout.py check` 의 `--base`)을 실제로 썼는가 — 같은 것을 다시 만들지 않았는가. 특히 `job_guard.py` 가 자기 `git log` · `git diff` 를 새로 짜지 않고 `Git.touched` · `diff_names` · `changed_by` · `job_results._oid` · `team_check.appended_only` 를 부르는가(틀 경로를 찾는 `ls-tree` 한 번만 예외).
4. `.claude/e4-plan1/flipped-tests.md` 의 줄마다 조각 번호가 그 기대값 변경을 설명하는가 — 조각이 말하지 않은 기대값 변경이 있으면 반려.
리뷰의 AC 판정 줄을 `.claude/e4-plan1/ac-report.md` 에 적는다(git 이 추적하지 않는다).

- [ ] **Step 4: 미룸을 올리고 커버리지를 본다**

미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다(있을 때만). PR 을 만들기 전에:
Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.5/scripts/check_bundle_coverage.py --impl <worktree>/docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md <worktree>/.claude/e4-plan1/ac-report.md --acs "AC1~AC11 · AC36 · AC37"`
Expected: 경고가 있으면 사용자에게 그대로 보인다. 전체 스위트는 이 과제가 돌리지 않는다 — 머지 전 대조(지휘자)가 공유 잠금 아래 한 번 돈다.

사람에게 쓰는 글(PR 본문 · 보고)은 첫 줄에 상태, 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에, 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다)이다. PR 본문에 적을 것:
- 「persona 파일은 고치지 않았다」.
- E4 경로 예약 밖 파일 — 그때의 기본 브랜치 로드맵(지금은 PR #356 의 `roadmap.md` E4 블록)의 `경로 예약` 줄과 `git diff --name-only <base-commit>..HEAD` 를 견줘 나온 것만 적는다. 지금 예약으로는 스크립트 · 문서 · 틀이 모두 예약 안이다(`job_guard.py` · `control_plane.py` 포함) — 없으면 「없음」 이다.
- 설계 `## 테스트할 자리` 의 대표 테스트 목록에 없는 테스트 파일을 고친 이유(그 절 아래 문장 「표에 없는 자리에 테스트가 필요해지면 더하고 이유를 PR 본문에 적는다」): `test_team_layout.py`(b9 — 팀 이름 거절의 단위 자리) · `test_team_tasks.sh`(b15 픽스처 맞추기 · b16 겹침 정보) · `test_team_review_entry.sh`(b15 픽스처 맞추기) · `test_roadmap_model.py`(b14 — 목록 알림 함수) · `test_control_plane.sh`(b14 — 현황 화면) · `test_team_rules.sh`(b12) 처럼 그때 고친 파일마다 한 줄.
