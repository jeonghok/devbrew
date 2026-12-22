# 새 형식 켜기 전 수리 — 계획 3 결과 파일 · 시작 묶음 · 걸음 보기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** team 형식의 결과 파일 · 결과 대조 · 스위트 대조 · 시작 묶음 · 걸음 보기 · 사람 줄 알림에 남은 구멍(설계 §3 · §3.5 — b5 빼고)을 닫는다. 담당자가 적은 것을 기계가 읽어 그대로 보이되 판정에는 쓰지 않고, 잴 수 없는 것을 다른 것으로 부르지 않고, 리더가 걸음 이름에서 인자를 짐작하지 않게 한다.

**Architecture:** 새 모듈은 없다. 조각마다 그 동작을 가진 스크립트 하나와 그 테스트를 고친다 — 결과 파일 읽기(`team_files.py`) → 결과 대조(`job_results.py`) → 스위트 대조(`merge_check.py`)와 과제 글 틀 채우기(`merge_prep.py`) → 끝 고르기(`branch_tip.py` · `team_status.py`) → 맞추기(`team_write.py` · `roadmap_write.py`) → 시작 묶음(`start_bundle.py`) → 사람 줄 확인(`conductor_ledger.py` · `human_lines.py`) → 걸음표와 걸음 보기(`walk_table.py`). 글(형식 정본 · 지휘 지시서 · 일꾼 틀과 사본)은 코드가 다 바뀐 뒤 한 과제에서 맞춘다. 새 종료 코드는 없고, 더하는 출력은 모두 `알림:` 줄이거나 있는 거절 · 검사 불가의 사유 글이다.

**Tech Stack:** Python 3(unittest) · bash 3.2 셸 테스트(`shared/tests/assert.sh` · `plugins/spec-distill/tests/fixtures/team_repo.sh`) · git.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — §3(§3.1 의 b5 는 계획 1 몫) · §3.5 · AC19 – AC29 · AC43 · 끝 묶음의 AC36 · AC37 · `## 행 대조` 의 계획 3 조각 · `## 테스트할 자리` 의 계획 3 행 · `## Files to Modify` 의 3 행 · `## 미룸` 의 `test_start_bundle.sh` AC15 행.

## Global Constraints

- 경로는 따로 적지 않으면 레포 뿌리(이 worktree `.claude/worktrees/result-and-walk-repairs`) 기준이다. `SD` = `plugins/spec-distill`.
- 범위는 설계 §3(b5 빼고) · §3.5 다. 계획 6(§8 — `job_guard.py` 의 결정 기록 판정) · 계획 4(§4 글)의 몫은 하지 않는다. `job_results.py` 는 §3 이 말한 자리(본 실패 · 미리 받은 답 · 읽은 줄 첫머리 알림 · 이름과 흐름 견줌)와 a12.6 의 테스트만 고친다.
- 종료 코드는 있는 뜻만 쓴다 — 0 통과 · 1 어긋남/거절 · 2 사용법 · 3 검사 불가(스위트 대조는 그 스크립트의 0 · 1 · 3 · 4 · 5 · 6 · 7 그대로). 새 코드를 만들지 않는다.
- 레포 원칙(`CLAUDE.md`): 스크립트가 모델에게 넘기는 출력 · 오류에는 확인한 사실만 담는다. 확인하지 못한 것은 확인하지 못했다고 이유와 함께 넘긴다. 과제마다 더한 알림 줄 · 거절 문구가 이 원칙에 맞는지 리뷰어가 본다.
- 사용자 2026-12-12 「알림이 잘못된 판단을 하게 만들지 말도록 하다 아니면 장치를 걷던지 」: 본 실패 · 미리 받은 답의 알림 줄은 담당자가 적은 글이고 기계가 확인한 것이 아님을 그 줄에서 밝힌다. 대조에 나오지 않은 본 실패의 알림 줄에 「경합」 을 쓰지 않는다. 커밋 안 된 막힘 파일을 알리는 장치는 만들지 않는다.
- 걷어내기 방향(사용자 2026-12-09 — 지금은 `CLAUDE.md` `## 글` 의 둘째 글머리다): 모델이 사용자에게 말하는 방식을 정하는 지침과 그 문장을 글자로 무는 테스트를 새로 더하지 않는다. 스크립트 출력(거절 문구 · 알림 줄)을 무는 테스트는 쓴다. 문서를 무는 단언은 모델의 행동을 정하는 문장에만, 가장 짧은 낱말로 쓴다(`docs/testing.md`).
- 테스트를 쓰거나 고치기 전에 `docs/testing.md` 를 읽는다. 확인은 바깥 경계(명령줄 · 종료 코드 · 표준 출력의 줄 · 만든 파일)에서 하고, 「없어야 한다」 확인에는 「있을 때 잡힌다」 짝을 둔다. 새 셸 테스트 행은 있는 묶음의 레포를 이어 쓰고 케이스마다 레포를 새로 세우지 않는다.
- 뒤집히는 테스트: 기존 단언이 붉어지면 `.claude/e4-plan3/flipped-tests.md`(git 이 추적하지 않는다)의 표에 한 줄을 적고 고친다. 칸: `테스트 파일:줄과 단언 | 까닭(조각 번호) | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나`. 과제마다 「뒤집힐 것」 에 미리 적은 행과 그 조각으로 설명되는 행만 고친다. 조각으로 설명되지 않는 붉음은 고치지 않고 멈춰 리더에게 돌려보낸다.
- 지우기 · 합치기 · 줄이기는 하지 않는다 — 이 계획에 지우는 테스트는 없다. 구현 중 필요해지면 멈추고 `docs/testing.md` 의 다섯 칸 표를 리더에게 돌려보낸다.
- 「지금 동작을 못 박는」 행(a12 의 테스트 · 못 박음 조각)은 코드를 고치기 전에 통과해야 한다. 통과하지 않으면 기대값을 코드에 맞춰 고치지 말고 멈춰 보고한다 — 조사 보고와 코드가 다르다는 뜻이다. 통과하는 행은 그 과제가 적은 변이 하나로 붉어지는 것을 본 뒤 되돌린다(변이 전에 커밋하고 `git checkout HEAD -- <파일>` 로 되돌린 뒤 `git diff HEAD --stat` 이 비었는지 본다).
- 역할 문서 틀(`SD/templates/team/role-*.md`)을 고치면 이 레포의 사본(`docs/superpowers/roadmaps/<역할>/CLAUDE.md`)을 같은 커밋에서 바이트가 같게 고친다(`test_team_files.py` `test_repo_copies_are_the_templates`).
- 과제 구현 agent 는 전체 스위트를 돌리지 않는다 — 과제 안에서는 그 과제의 좁은 테스트만 돈다. 전체 스위트는 머지 전 리더의 대조가 한 번 돈다. 손으로 돌려야 하면 리더 지시서가 준 공유 잠금 줄(`<spec-distill 설치본>/scripts/suite_lock.py run --lock <지휘 자원 폴더>/suite-lock --owner e4-plan3 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`)만 쓴다 — 하위 agent 에게 보내는 글에도 지시서의 그 줄을 절대 경로째 그대로 싣는다.
- 테스트 명령에 `LC_ALL` 을 붙이지 않는다. 파이썬 테스트는 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <파일>`, 셸 테스트는 `bash <파일>` 로 돌린다(zsh 가 아니다). 셸 테스트의 통과는 끝 줄 `Total: N | Pass: N | Fail: 0` 이다. `TMPDIR` 이 레포 안이면 붉어지는 테스트(`test_repo_defaults.py` · `test_ledger_root.sh` · `test_ledger_wiring.sh` · `test_control_plane.sh`)는 그 명령에만 레포 밖 임시 폴더를 준다.
- bash 3.2: `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 쓴다. 새 셸 테스트 파일을 만들면 `chmod +x` 하고 `git ls-files -s` 가 100755 인지 본다(이 계획은 새 테스트 파일을 만들지 않는다).
- 판: spec-distill 만 minor 로 올린다. 번호는 머지할 때 기본 브랜치 판의 바로 다음 minor 다 — 이 계획에 못 박지 않는다(Task 14). `shared/` 는 고치지 않는다 — `SD/scripts/repo_defaults.py` · `team_layout.py` 는 `shared/` 로 가는 링크라 이 계획이 고치지 않는다.
- 하위 agent 를 띄울 때마다 `python3 <spec-distill 설치본>/scripts/model_tier.py tier <등급 키>` 로 읽은 모델 · 추론 강도를 Agent 호출의 model · effort 칸에 싣는다. 옮기면 고른 등급과 이유를 한 줄 알린다.
- 커밋: Conventional Commits, 설명은 한국어. 커밋은 pathspec 으로(`git add <파일들>`). `git stash` · `git add -A` 는 쓰지 않는다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

1. 담당자가 `본 실패:` 줄을 들여 쓰거나 목록 표시(`- 본 실패: …`)로 적는다 — 기계 줄이 아니라 글로 읽히고(줄 머리만 읽는다) 거절도 알림도 없다. 조용히 빠지는 것이 지금 규칙이므로 시작 묶음의 `쓸 때:` 줄과 일꾼 틀이 꼴을 말해야 한다. 테스트: Task 2(`test_team_results.py` 의 줄 머리 행) · Task 8(묶음의 `쓸 때:` 줄).
2. 스위트 대조에 준 결과 파일을 읽지 못한다(경로가 틀렸다 · 머리가 깨졌다) — 판정과 종료 코드는 그대로이고, 견주지 못했다는 알림 한 줄이 사유와 함께 나온다. 조용히 「나오지 않은 이름 없음」 으로 보이면 안 된다. 테스트: Task 4.
3. 끝난 결과 파일에 같은 값의 머리 인자를 다시 준다(같은 명령을 두 번 돌림) — 「쓰지 않았다」 알림이 아니라 지금처럼 「바뀐 것 없음」 이다. 다른 값일 때만 알린다. 테스트: Task 7.
4. 걸음 보기의 다음 걸음이 막혀 있다(`막는 것:` 이 `없음` 이 아니다) — `보낼 인자:` 줄은 그래도 마지막 줄에 나오고 값은 다음 걸음의 것이다. 보낼지 말지는 `막는 것:` 줄이 정한다. 테스트: Task 11(w3 의 행).
5. 판이 같은 계획 승인 줄 둘 가운데 하나만 기록이 없다 — 알림은 그 하나만 계획 번호와 함께 가리키고 닿는 승인 줄 수는 하나다. 테스트: Task 12.

## 다시 확인 결과 (계획을 쓰며 2026-12-19 에 본 것)

- 계획을 쓸 때 이 브랜치가 갈라져 나온 기본 브랜치 커밋은 `664be7fc3`(계획 5 의 머지)였다. 계획을 고친 뒤(2026-12-19) 그때의 기본 브랜치를 이 브랜치에 두 번 합쳤다 — `48379e2db`(spec-distill 12.20.0 · quality-gates 19.9.0)와, 그 뒤 PR #467 이 머지된 `13005d8a5`(spec-distill 12.21.0). 둘 다 충돌 없음. 그 사이 기본 브랜치가 바꾼 것 가운데 이 계획의 Files 는 셋이다: `SD/tests/test_merge_check.sh`(공유본 링크 이름을 도는 `for` 줄에 이름 하나가 더해졌다 — Task 4 가 끼울 자리인 1a 주석 줄은 그대로다) · `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`(12.21.0 — Task 14 는 그때의 기본 브랜치 판에서 센다). 구현을 시작할 때의 기본 브랜치와의 차이는 Task 1 Step 1 이 `git merge-base` 로 잰다 — 커밋 이름을 박지 않는다.
- 설계 §3 · §3.5 와 조사 보고가 근거로 든 자리는 지금도 그렇다(구절로 찾았다 — 달라진 것 없음. 기본 브랜치를 합친 뒤에도 그대로다 — 아래 글머리가 든 파일은 그 합치기가 바꾸지 않았다):
  - `SD/scripts/team_files.py` — `_MACHINE_PREFIXES` 는 판정 표지 · `규칙 반증:` · `산출물:` 셋이고 `Result` 에 본 실패 · 미리 받은 답 칸이 없다. `_is_machine` 은 줄 머리만 본다. 「끝」 뒤의 기계 줄은 `「끝」 줄 뒤에 기계 줄이 있다: <줄>` 사유다.
  - `SD/scripts/job_results.py` — `_check` 의 출력 차례는 첫 줄 → 꺼짐 알림 → 지킬 파일 알림 → 읽는 쪽 알림 → 끝 알림 → `브랜치:` 줄 → `거절 사유:` → `검사 불가 사유:` → 받음 줄이다. 이름의 계획 번호와 흐름을 견주는 자리는 `_gate_reasons` 의 한 갈래(관문 켜짐 · 설계 흐름 · 번호 없는 이름)뿐이다.
  - `SD/scripts/branch_tip.py` — `TipError` 하나뿐이고 `_is_ancestor` 의 「조상 관계를 잴 수 없다」 와 `tip()` 의 「갈라졌다」 가 같은 예외다. `SD/scripts/team_status.py` `read_tip` 은 둘 다 `갈라짐 — <글>` 로 낸다.
  - `SD/scripts/team_status.py` `Reader.shape_notes` 는 implement 결과 파일만 본다. `Reader.job_tips` 는 커밋만 돌려주고 `human_lines.collect` 는 브랜치 이름을 모른다.
  - `SD/scripts/team_write.py` `cmd_job_sync` — 있는 파일의 `role` 을 `--role` 과 견주지 않는다. 원장의 Task 번호가 task 절 수를 넘으면 통째로 거절한다. 끝난 파일에 머리 인자를 주면 「바뀐 것 없음」 이다.
  - `SD/scripts/roadmap_write.py` `main` — 모든 거절의 머리가 `[spec-distill] 로드맵을 쓰지 않았다 — ` 다(`job sync` 포함).
  - `SD/scripts/start_bundle.py` — 검수 묶음에는 `쓸 것` · `맞추는 명령` 이 없다(`if stage != REVIEW:`). `attempt_of` 는 역할을 보지 않는다. `locate` 의 멈춤 문구는 「블록 … 의 브랜치 칸에 n 번째 브랜치가 없다(브랜치 m개)」 다.
  - `SD/scripts/conductor_ledger.py` `_check_job` — 기본 브랜치 블록의 `branches` 만 쓰고 머지 여부를 자리 번호로 맞춘다. `_with_copy_branches` 는 있지만 `human-check` 가 부르지 않는다.
  - `SD/scripts/human_lines.py` `_other_sessions` — 알림에 싣는 줄의 꼴이 `<종류> <과제>@<판>` 이라 판이 같은 계획 줄 둘이 한 항목으로 접힌다. `collect` 의 읽지 못한 끝 알림은 커밋 앞 여덟 자만 낸다.
  - `SD/scripts/walk_table.py` — `_section` 은 `## ` 줄에서만 절을 끝낸다. `load` 는 `repo_defaults.resolve` 뒤에 기본 브랜치 커밋을 다시 읽는다. `_block_trace` 는 머지된 블록에서 `n = active + 1`, 끝이 없을 때 `n = merged[-1] + 1` 이고 머지가 이어졌는지 보지 않는다. `next_lines` 는 받은 폴더로 git 을 열고 팀은 지금 폴더에서 연다. 출력의 마지막 줄은 `막는 것:` 이다.
  - `SD/scripts/merge_check.py run` 에 결과 파일 입력이 없다. `SD/scripts/merge_prep.py fill` 의 값 목록에 구현 결과 파일 자리가 없다. `SD/skills/epic-conductor/references/merge-prep.md` 의 스위트 대조 명령은 `## 맡는 일 — 처음` 1번과 `## 맡는 일 — 다시 대조` 2번 두 곳이다.
  - 글: `SD/references/conducting-team.md` 의 「걸음 보기 먼저」 글머리가 「둘은 다음 걸음의 이름에서 정한다」 를, 뒤쪽 글머리와 `SD/templates/team/role-worker.md` 15행(사본도)이 「기계가 읽지 않는」 글을 말한다.
- 수용 기준 줄을 들여 쓴 목록으로 적어도 기계가 읽는다는 §3.3 의 근거는 사실이다 — `check_bundle_coverage.py` 의 보고 줄 읽기가 줄의 앞 공백과 `- ` · `* ` 를 벗긴 뒤 `AC<n>:` 머리를 본다.
- `SD/scripts/repo_defaults.py` 는 `shared/` 로 가는 링크(mode 120000)다 — a12.2b(기본 브랜치 커밋을 두 번 읽음)는 그 파일을 고치지 않고 `walk_table.py` 안에서 닫는다.
- 이 계획 몫 AC 는 AC19 – AC29 · AC43 · AC36 · AC37 이다(리더가 읽은 것과 같다).
- a11 의 근거 자리(`_block_trace` 의 `n = active + 1`)는 그대로인데, `SD/scripts/roadmap_status.py` 를 읽으면 지금은 브랜치가 둘 이상인 블록이 끝이 남은 채 「머지됨」 이 되는 길이 없다 — 결정 기록의 머지 줄은 끝이 남은 브랜치에 닿지 않는다(「브랜치가 남아 있다」 경고). 브랜치가 하나인 블록은 `1/1` 로 이미 맞다. 고칠 출력이 없어 a11 은 고치지 않고 지금 동작만 못 박는다(설계 §3.4 · 사용자 2026-12-19) — 모두 머지된 블록의 「계획 2/2」 를 무는 셸 행이다(Task 11).
- 이 계획이 실은 테스트 코드는 쓰는 동안 실제 테스트 파일의 사본(추적하지 않는 파일 · 돌린 뒤 지웠다)에 끼워 고치지 않은 코드에서 돌려 봤다 — 「지금 통과」 라고 적은 행은 통과했고 새 동작을 무는 행만 실패했다. 과제의 Expected 는 그 결과다. 기본 브랜치를 처음 합친 뒤 같은 방법으로 다시 돌렸고 같은 꼴이다 — 못 박는 행은 통과하고 새 동작을 무는 행만 실패한다(둘째 합치기는 이 조각들이 닿는 스크립트 · 테스트 파일을 바꾸지 않았다). c3 의 흐름 줄 행은 Task 11 Step 2 가 적은 변이에서 「계획 1/2」 로 붉어졌다.
- 테스트가 실제로 있는 자리가 설계 `## 테스트할 자리` 표와 다른 것 하나 — 「기록이 없다」 알림의 단위 테스트는 `tests/test_human_judge.py` 의 `OtherSessions` 에 있다(표는 `test_human_lines.py` 를 적었다). 그 파일에 쓴다(Task 12) — 표 아래 문장 「표에 없는 자리에 테스트가 필요해지면 더하고 이유를 PR 본문에 적는다」 를 따른다.
- 열린 PR 과 겹치는 파일(2026-12-19 기본 브랜치를 합친 뒤 `gh pr view --json files` — 이 명령은 PR 마다 파일 100개까지만 주고 #475 · #478 은 100개가 찼다): #475(의도 맞추기 다시 짓기) — `SD/references/team-files.md` · `SD/scripts/team_write.py` · `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`(Task 7 이 돌리기만 하는 `SD/tests/test_team_write.sh` 도 그 PR 이 고친다). #477(현황판 수집기) — `plugin.json` · `CHANGELOG.md`. #476(로드맵 E4 경로 예약) · #478 — 겹침 없음. 계획을 쓸 때 열려 있던 #474 · #459 · #467 은 머지돼 이 브랜치에 들어 있다. 판 파일과 같은 파일의 충돌은 머지 차례에 따라 리더가 합칠 때 맞춘다.
- E4 경로 예약(이 worktree 의 로드맵 E4 블록)에 없는데 이 계획이 고치는 파일: `SD/scripts/merge_prep.py` · `SD/skills/epic-conductor/references/merge-prep.md`(PR #476 이 예약에 더하는 중) · `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`(판 올림 — 앞 계획들과 같다) · 설계문서(미룸 표 — 앞 계획들과 같다). `docs/superpowers/roadmaps/worker/` 는 예약 안이다.

## 뒤집힐 것 (계획을 쓰며 찾은 것 — 과제가 고치고 뒤집기 표에 적는다)

| 테스트 파일과 단언 | 조각 | 옛 기대값 → 새 기대값 |
|---|---|---|
| `test_team_status.sh` 「조상 판정 실패의 근거도 「갈라짐 — 」 으로 시작한다」 | b6 | 「갈라짐 — 」 → 「조상 판정 불가 — 」 |
| `test_team_sync.sh` 「머리 인자: 있는 파일에 다른 머리 값을 줘도 rc 0」 과 그 아래 세 단언 | b11 | rc 0 · 「묶은 커밋 고침」 → `--role` 이 다르면 rc 1 거절(같은 역할이면 지금 그대로) |
| `test_team_sync.sh` 「머리 인자: 끝 줄이 있는 파일은 바뀐 것 없음」 | b11 | 「바뀐 것 없음」 → 「머리 인자를 쓰지 않았다」 |
| `test_team_sync.sh` 「어긋남: 원장이 계획보다 많이 끝났다고 한다」 와 그 아래 바이트 단언 | b8 | rc 1 · 바이트 그대로 → rc 0 · 넘는 줄만 빼고 씀 · 알림 |
| `test_start_bundle.sh` `line 7` · `sed -n '8,$p'`(implement 묶음의 역할 문서 자리) | c7a · c7b | 7행 · 8행부터 → 9행 · 10행부터 |
| `test_start_bundle.sh` review 묶음의 `쓸 것` 0 · `맞추는 명령` 0 | c2d | 0 → 1 |
| `test_start_bundle.sh` 「AC16 · 시작 묶음: 읽지 못한 끝의 알림」 | §3.5 | `알림: <여덟 자> 의 결정 기록…` → `알림: feature/tm-e1b(<여덟 자>) 의 결정 기록…` |
| `test_human_judge.py` `OtherSessions.shown` 과 `test_missing_records_are_one_note_per_output` 의 `"계획 검토 E1@…"` | §3.5 | `계획 검토 E1@<판>` → `계획 검토 E1 계획 1@<판>` |
| `test_walk_docs.py` `test_stage_and_plan_come_from_the_next_step_name` | a8 | 「계획 → plan」 · 「(계획 n)」 이 있다 → `보낼 인자:` 가 있고 「계획 → plan」 이 없다 |
| `test_walk_docs.py` `test_five_seats_and_the_walk_first` 의 「…(기계가 읽지 않는 줄)에 있어」 | c6 | 그 구절 → `` `본 실패:` `` |
| `test_team_files.py` `WORKER_PROSE` | c6 | 「기계가 읽지 않는 글로 적는다」 줄 → 새 줄(Task 13) |

---

### Task 1: 다시 확인과 기준 커밋

**Files:** 없음(읽기만). 기록: `.claude/e4-plan3/base-commit` · `.claude/e4-plan3/flipped-tests.md`(추적 안 됨).

- [ ] **Step 1: 브랜치를 맞춘다**

Run: `git fetch origin` 뒤 `git status -sb`
Expected: 깨끗하고 뒤처짐이 없다. 뒤처졌으면 `git merge --ff-only origin/feature/result-and-walk-repairs`(ff 가 안 되면 멈추고 보고한다). 이어 `git merge-base HEAD origin/main` 과 `git rev-parse origin/main` 을 견준다 — 같으면 기본 브랜치가 이 브랜치에 다 들어 있다. 다르면 `git diff --stat "$(git merge-base HEAD origin/main)" origin/main -- plugins/spec-distill/scripts plugins/spec-distill/references plugins/spec-distill/templates plugins/spec-distill/skills/epic-conductor plugins/spec-distill/tests` 를 보고, 아래 과제들의 Files 가 나오면 멈추고 리더에게 보고한다.

- [ ] **Step 2: 근거 자리를 다시 본다**

Run: `grep -n '_MACHINE_PREFIXES = \|^class TipError\|^SPLIT = \|로드맵을 쓰지 않았다\|if stage != REVIEW:\|shown = "%s %s@%s"\|def _section\|"막는 것: %s"' plugins/spec-distill/scripts/team_files.py plugins/spec-distill/scripts/branch_tip.py plugins/spec-distill/scripts/team_status.py plugins/spec-distill/scripts/roadmap_write.py plugins/spec-distill/scripts/start_bundle.py plugins/spec-distill/scripts/human_lines.py plugins/spec-distill/scripts/walk_table.py`
Expected: 「다시 확인 결과」 가 말한 자리가 모두 나온다(파일마다 한 줄 이상 · `로드맵을 쓰지 않았다` 는 `roadmap_write.py` 에 둘). 나오지 않는 것이 있으면 멈추고 리더에게 보고한다.

- [ ] **Step 3: 기준 커밋과 뒤집기 표를 둔다**

Run: `mkdir -p .claude/e4-plan3` 뒤 `git rev-parse HEAD > .claude/e4-plan3/base-commit` 뒤 `printf '| 테스트 파일:줄과 단언 | 까닭(조각 번호) | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나 |\n|---|---|---|---|\n' > .claude/e4-plan3/flipped-tests.md`
Expected: 파일 둘. 커밋할 것 없음.

---

### Task 2: 결과 파일의 새 기계 줄 둘 (c6a · c6b — AC19 첫 문장)

**Files:**
- Modify: `SD/scripts/team_files.py`(`_MACHINE_PREFIXES` · `Result` · `parse_result`)
- Test: `SD/tests/test_team_results.py`

**Interfaces:**
- Produces: `team_files.SEEN_PREFIX == "본 실패:"` · `team_files.ANSWER_PREFIX == "미리 받은 답:"` · `Result.seen: list`(줄마다 머리 뒤의 글, 앞뒤 공백 벗김) · `Result.answers: list`(줄마다 머리 뒤의 글 `<자리> — <답>` 전체). 두 머리는 `_MACHINE_PREFIXES` 에 든다 — 「끝」 줄 뒤에 오면 있는 사유 `「끝」 줄 뒤에 기계 줄이 있다: <줄>` 이 난다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_team_results.py` `Parse` 에 더한다:

```python
    def test_seen_failures_and_prepared_answers(self):   # c6a · c6b — AC19
        r = F.parse_result(result("본 실패: tests/test_x.py::test_a\n미리 받은 답: 계획 Task 3 의 이름 — 옛 이름을 쓴다\n메모\n끝 — " + H + "\n"))
        self.assertEqual((r.problems, r.seen, r.answers),
                         ([], ["tests/test_x.py::test_a"], ["계획 Task 3 의 이름 — 옛 이름을 쓴다"]))
        self.assertEqual((F.SEEN_PREFIX, F.ANSWER_PREFIX), ("본 실패:", "미리 받은 답:"))
        for tail in ("본 실패: x", "미리 받은 답: 자리 — 답"):   # 「끝」 뒤에 오면 거절 사유다
            problems = F.parse_result(result("끝 — " + H + "\n" + tail + "\n")).problems
            self.assertTrue(any("줄 뒤에 기계 줄이 있다" in p for p in problems), (tail, problems))
        fenced = F.parse_result(result("```\n본 실패: x\n미리 받은 답: 자리 — 답\n```\n"))   # 펜스 안은 글이다
        self.assertEqual((fenced.problems, fenced.seen, fenced.answers), ([], [], []))
        lead = F.parse_result(result("  본 실패: x\n- 본 실패: y\n- 미리 받은 답: 자리 — 답\n"))   # 줄 머리가 아니면 글이다(Review Focus 1)
        self.assertEqual((lead.problems, lead.seen, lead.answers), ([], [], []))
        for body, word in (("본 실패: \n", "본 실패"), ("미리 받은 답: 자리만\n", "미리 받은 답"), ("미리 받은 답:  — 답\n", "미리 받은 답")):
            self.assertTrue(any(word in p for p in F.parse_result(result(body)).problems), body)
        self.assertEqual((F.parse_result(result()).seen, F.parse_result(result()).answers), ([], []))   # 없으면 빈 목록
```

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_results.py`
Expected: 새 테스트 하나가 `AttributeError`(`seen`)로 실패하고 나머지는 통과한다.

- [ ] **Step 3: `team_files.py` 를 고친다**

- 상수 `SEEN_PREFIX = "본 실패:"` · `ANSWER_PREFIX = "미리 받은 답:"` 를 두고 `_MACHINE_PREFIXES` 에 더한다. `Result` 에 `seen: list` · `answers: list`(기본 빈 목록)를 더한다.
- `parse_result` 가 펜스 밖 · 줄 머리의 그 두 줄을 읽어 값을 모은다. 꼴 사유(못 박는 글자): 이름이 빈 `본 실패:` 줄은 `「본 실패」 줄에 이름이 없다`, `<자리> — <답>` 꼴이 아닌(` — ` 이 없거나 어느 쪽이 빈) 줄은 ``「미리 받은 답」 줄 꼴이 아니다(`미리 받은 답: <자리> — <답>`): <줄>`` 이다 — `산출물:` 줄의 빈 값 사유와 같은 자리(`r.problems`)에 넣는다.
- 그 밖의 읽기(있는 기계 줄 여섯 · 진행 숫자 · `machine_text`)는 그대로다.

- [ ] **Step 4: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_results.py plugins/spec-distill/tests/test_team_files.py`
Expected: 모두 통과.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/team_files.py plugins/spec-distill/tests/test_team_results.py
git commit -m "feat(spec-distill): 결과 파일이 본 실패 · 미리 받은 답 줄을 기계 줄로 읽는다"
```

---

### Task 3: 결과 대조 — 담당자가 적은 줄 알림 · 읽은 줄 첫머리 알림 · 이름과 흐름 견줌 · 받음 견줌 행 (c6 · c7a · b7 · a12.6 — AC19 · AC20 · AC23 · AC29)

**Files:**
- Modify: `SD/scripts/job_results.py`(`_check` 의 출력과 `extra` 사유)
- Test: `SD/tests/test_job_results.sh` · `SD/tests/test_team_docs.py`(a12.6d)

**Interfaces:**
- Consumes: Task 2 의 `Result.seen` · `Result.answers`. 있는 `Result.rulings`(줄 전체) · `Result.refutes`(줄 전체) · `Result.outputs`(값).
- Produces(결과 대조의 표준 출력 — `브랜치:` 줄 바로 뒤, `거절 사유:` 앞. 결과 파일을 읽었을 때만, 통과 · 거절 모두):
  - 읽은 판정 · 규칙 반증 · 산출물 줄마다 한 줄, 그 차례로: `알림: <종류> 줄로 읽었다: <첫머리>` — `<종류>` 는 `판정` · `규칙 반증` · `산출물`, `<첫머리>` 는 그 줄(산출물은 `산출물: <값>`)의 앞 40자이고 줄이 더 길면 뒤에 `…` 를 붙인다. 접지 않는다 — 읽은 줄 수와 알림 수가 같다.
  - `알림: 담당자가 적은 본 실패(기계가 확인한 것이 아니다): <이름>` — `seen` 마다.
  - `알림: 담당자가 적은 미리 받은 답(기계가 확인한 것이 아니다): <자리> — <답>` — `answers` 마다.
  - 거절 사유 둘(implement 결과 파일만): 설계 흐름의 과제에 계획 번호 없는 이름이면 ``결과 파일 이름에 계획 번호가 없다: <이름> — 설계 흐름의 implement 결과 파일은 `implement-plan-<n>-<시도>.md` 꼴이다``, 설계 없는 흐름의 과제에 계획 번호 붙은 이름이면 ``결과 파일 이름에 계획 번호가 있다: <이름> — 설계 없는 흐름의 implement 결과 파일은 `implement-<시도>.md` 꼴이다``. 흐름은 지금처럼 로드맵에서만 정한다.
  - 첫 줄 · 받음 줄 · 종료 코드는 알림 줄이 있든 없든 같다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(알림 줄 · 이름과 흐름)**

`test_job_results.sh` 의 `mutate` 에 변이 넷을 더한다(`else:` 앞):

```python
elif kind == "seen":
    t = t.replace("끝 — ", "본 실패: tests/test_x.py::test_a\n미리 받은 답: Task 1 의 이름 — 옛 이름을 쓴다\n끝 — ")
elif kind == "rulings":
    long = "Ruling: R-9 — " + "가" * 60
    t = t.replace("끝 — ", "Ruling: 이 줄은 메모로 쓴 글이다\n" + "".join("Ruling: R-%d — 판정 %d\n" % (i, i) for i in range(1, 8)) + long + "\n끝 — ")
elif kind == "drop-plan":
    t = re.sub(r"(?m)^plan: .*\n", "", t)
elif kind == "add-plan":
    t = re.sub(r"(?m)^(stage: .*)$", r"\1\nplan: 1", t)
```

「거절 갈래」 절 끝(「설계 없는 흐름」 절 앞)에 더한다:

```bash
# ── 담당자가 적은 줄 · 읽은 줄 첫머리 알림 (c6 · c7a — AC19 · AC23) ─────────────
variant "$GOOD" seen mutate "$W/$R1" seen || no "변이 브랜치 seen 을 만들지 못했다"
assert_eq "$(jr v/seen implement-plan-1-1.md)" "0" "알림: 본 실패 · 미리 받은 답 줄이 있어도 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "알림: 첫 줄은 그 줄이 없을 때와 같다"
assert_contains "$(cat "$T/out.txt")" "- 결과 받음 · 2026-11-20 · 「implement-plan-1-1.md · $CODE · ${FIRST}」" "알림: 받음 줄도 같다"
assert_eq "$(grep -c '^알림: 담당자가 적은 본 실패(기계가 확인한 것이 아니다): tests/test_x.py::test_a$' "$T/out.txt")" "1" "알림: 본 실패 줄을 그대로 보이고 담당자가 적은 글임을 밝힌다"
assert_eq "$(grep -c '^알림: 담당자가 적은 미리 받은 답(기계가 확인한 것이 아니다): Task 1 의 이름 — 옛 이름을 쓴다$' "$T/out.txt")" "1" "알림: 미리 받은 답 줄"
assert_eq "$(jr feature/tm-e1 implement-plan-1-1.md)" "0" "알림: 양성 대조 — 그 줄이 없는 결과 파일"
assert_not_contains "$(cat "$T/out.txt")" "담당자가 적은" "알림: 그 줄이 없으면 알림도 없다"
variant "$GOOD" rulings mutate "$W/$R1" rulings || no "변이 브랜치 rulings 를 만들지 못했다"
assert_eq "$(jr v/rulings implement-plan-1-1.md)" "0" "첫머리: 판정 줄이 많아도 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "첫머리: 첫 줄은 판정 줄이 없을 때와 같다"
assert_eq "$(grep -c '^알림: 판정 줄로 읽었다: ' "$T/out.txt")" "9" "첫머리: 읽은 판정 줄 아홉 · 알림 아홉(접지 않는다)"
assert_contains "$(cat "$T/out.txt")" "알림: 판정 줄로 읽었다: Ruling: 이 줄은 메모로 쓴 글이다" "첫머리: 판정 줄 머리로 시작한 글 한 줄의 첫머리가 나온다"
assert_contains "$(cat "$T/out.txt")" "알림: 판정 줄로 읽었다: Ruling: R-9 — $(printf '가%.0s' 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26)…" "첫머리: 40자에서 자르고 … 를 붙인다"
# ── 이름의 계획 번호와 흐름 (b7 — AC20) ─────────────────────────────────────
unnumbered() { g mv -- "$R1" "$TM/jobs/E1/results/implement-1.md" && mutate "$W/$TM/jobs/E1/results/implement-1.md" drop-plan; }
variant "$GOOD" unnumbered unnumbered || no "변이 브랜치 unnumbered 를 만들지 못했다"
reject unnumbered "결과 파일 이름에 계획 번호가 없다: implement-1.md — 설계 흐름의 implement 결과 파일은" "설계 흐름에 번호 없는 이름(unnumbered)" implement-1.md
```

「설계 없는 흐름」 절의 `g branch -q -D feature/tm-e2` 앞에 더한다:

```bash
numbered() { g mv -- "$R2" "$TM/jobs/E2/results/implement-plan-1-1.md" && mutate "$W/$TM/jobs/E2/results/implement-plan-1-1.md" add-plan; }
variant "$GOOD2" numbered numbered || no "변이 브랜치 numbered 를 만들지 못했다"
reject numbered "결과 파일 이름에 계획 번호가 있다: implement-plan-1-1.md — 설계 없는 흐름의 implement 결과 파일은" "설계 없는 흐름에 번호 붙은 이름(numbered)" implement-plan-1-1.md
assert_eq "$(jr feature/tm-e2 implement-1.md)" "0" "산출물 첫머리: 설계 없는 흐름 통과 rc 0"
assert_eq "$(grep -c '^알림: 산출물 줄로 읽었다: 산출물: ' "$T/out.txt")" "1" "산출물 첫머리: 읽은 산출물 줄 하나 · 알림 하나"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: 새 행 가운데 알림 줄 · 거절 사유를 무는 행이 실패한다(rc 0 을 무는 행과 「첫 줄은 같다」 행은 통과). 있는 행은 모두 통과한다.

- [ ] **Step 3: `job_results.py` 를 고친다**

Interfaces 의 줄을 `_check` 에 더한다. 이름과 흐름 사유는 `check_result` 에 넘기는 `extra` 에 싣는다(있는 `_gate_reasons` 의 갈래는 그대로 둔다 — 관문 켜짐 · 설계 흐름 · 번호 없는 이름이면 사유가 둘 나온다). 알림은 `c.result` 가 있을 때만 낸다. 첫머리 길이는 상수 하나(`HEAD_CHARS = 40`)다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh` 뒤 `bash plugins/spec-distill/tests/test_human_gate.sh`
Expected: 둘 다 `Fail: 0`. 붉어진 기존 행이 새 알림 줄의 자리 때문이면 뒤집기 표에 적고 고친다.

- [ ] **Step 5: 받음 견줌의 행을 더한다(a12.6a – c — 지금 동작을 못 박는다)**

`test_job_results.sh` 의 「받음: 계획 파일 변경 — 낡음」 행 뒤에 더한다:

```bash
# 받음 견줌의 빈 행 (a12.6a – c — AC29)
code_gone() { g rm -q -- src/e1/a.txt; }
variant "$GOOD" code-gone code_gone || no "변이 브랜치 code-gone 을 만들지 못했다"
assert_eq "$(rcpt v/code-gone "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/a.txt|implement-plan-1-1.md" "받음: 받은 head 에 있던 고칠 자리 파일이 지금 끝에 없다 — 낡음(한쪽만 없음)"
g checkout -q -b v/bin-a "$GOOD" && printf '\000\001\002' > "$W/src/e1/bin.dat" && g add -- src/e1/bin.dat && g commit -qm "바이너리" \
  && g checkout -q -b v/bin-b && printf '\000\001\003' > "$W/src/e1/bin.dat" && g add -- src/e1/bin.dat && g commit -qm "바이너리 바뀜" && g checkout -q main \
  || no "변이 브랜치 bin-a · bin-b 를 만들지 못했다"
g checkout -q -b v/link-a "$GOOD" && g update-index --add --cacheinfo "160000,$CODE,src/e1/sub" && g commit -qm "깃링크" \
  && g checkout -q -b v/link-b && g update-index --cacheinfo "160000,$OTHER,src/e1/sub" && g commit -qm "깃링크 바뀜" && g checkout -q main \
  || no "변이 브랜치 link-a · link-b 를 만들지 못했다"
same() { pyq "JR._same_since(git, '$1', '$2', '$3', '$TM/jobs/E1/', '$TM/jobs/E1/design.md')"; }   # same <받은 쪽> <지금 쪽> <경로>
assert_eq "$(same v/bin-a v/bin-b src/e1/bin.dat) $(same v/bin-a v/bin-a src/e1/bin.dat)" "False True" "_same_since: 바이너리는 객체 번호로 견준다(바뀜 · 같음)"
assert_eq "$(same v/link-a v/link-b src/e1/sub) $(same v/link-a v/link-a src/e1/sub)" "False True" "_same_since: 깃링크는 객체 번호로 견준다(바뀜 · 같음)"
assert_eq "$(same "$GOOD" v/bin-a src/e1/bin.dat) $(same v/bin-a "$GOOD" src/e1/bin.dat)" "False False" "_same_since: 한쪽에만 있으면 다르다(양쪽 방향)"
plan_tail() { printf '\n\n' >> "$W/$TM/jobs/E1/plan-1.md"; }
design_tail() { printf '\n' >> "$W/$TM/jobs/E1/design.md"; }
variant "$GOOD" plan-tail plan_tail || no "변이 브랜치 plan-tail 을 만들지 못했다"
variant "$GOOD" design-tail design_tail || no "변이 브랜치 design-tail 을 만들지 못했다"
assert_eq "$(rcpt v/plan-tail "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 계획 파일의 끝 빈 줄만 다르면 받음 그대로"
assert_eq "$(rcpt v/design-tail "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 설계 파일의 끝 빈 줄만 다르면 받음 그대로"
design_defer() { printf '| 새로 미룬 것 | 이유 하나 | #1 |\n' >> "$W/$TM/jobs/E1/design.md"; }
variant "$GOOD" design-defer design_defer || no "변이 브랜치 design-defer 를 만들지 못했다"
assert_eq "$(rcpt v/design-defer "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 설계 파일의 본문 밖(미룸 절)만 바뀌면 받음 그대로"
```

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: 새 행이 고치지 않은 코드에서 모두 통과한다(`Fail: 0`). 통과하지 않는 행이 있으면 기대값을 고치지 말고 멈춰 보고한다. 변이 하나로 이빨을 본다 — `_same_since` 의 객체 번호 갈래를 `return True` 로 바꾸면 바이너리 · 깃링크 행이, 본문 갈래의 `==` 를 글 전체 비교로 바꾸면 끝 빈 줄 · 미룸 절 행이 붉어진다. 본 뒤 되돌린다.

- [ ] **Step 6: 형식 정본의 받음 견줌 문장을 무는 행(a12.6d)**

`test_team_docs.py` `TeamFilesDoc` 에 더한다 — 형식 정본의 받음 견줌 글머리 한 줄에 세 구절이 함께 있음을 문다. 문서는 고치지 않는다:

```python
    def test_receipt_compare_rule_is_one_bullet(self):   # a12.6d — 받음 견줌의 규칙 문장
        bullets = [l for l in DOC.read_text(encoding="utf-8").splitlines() if l.startswith("- 바뀐 파일로 센 경로마다 ")]
        self.assertEqual(len(bullets), 1)
        for phrase in ("본문(「본문과 판」)으로 견주므로", "git 객체 번호로 견준다", "git 읽기가 실패하면 바뀐 것(낡음)으로 센다"):
            self.assertIn(phrase, bullets[0])
```

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`
Expected: 통과(지금 글이 이미 그렇다). 그 글머리 줄에서 `git 객체 번호로 견준다` 를 지우면 붉어지는 것을 보고 되돌린다.

- [ ] **Step 7: 커밋**

```bash
git add plugins/spec-distill/scripts/job_results.py plugins/spec-distill/tests/test_job_results.sh plugins/spec-distill/tests/test_team_docs.py
git commit -m "feat(spec-distill): 결과 대조가 담당자가 적은 줄과 읽은 줄 첫머리를 알리고 흐름과 다른 이름을 거절한다"
```

---

### Task 4: 스위트 대조에 구현 결과 파일을 준다 (c6c — AC19 넷째 문장)

**Files:**
- Modify: `SD/scripts/merge_check.py`(`run` 의 인자 · `report`)
- Test: `SD/tests/test_merge_check.sh`

**Interfaces:**
- Consumes: Task 2 의 `team_files.parse_result(...).seen`.
- Produces: `merge_check.py run … --result <레포 상대 경로>`(없어도 된다). 주면 `--branch` 의 끝 커밋에서 그 경로의 글을 읽어(작업 폴더의 파일이 아니다) 담당자가 적은 본 실패 이름 가운데 이 대조의 실패 줄(이 브랜치에만 · 기본 브랜치에만 · 양쪽 다 · 이름 대조 불가) 어디에도 글자로 나오지 않는 이름을 `판정:` 줄 바로 앞에 한 줄로 낸다:
  - `- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조에 나오지 않은 이름 <n>개: <이름 · 이름> — 담당자가 적은 글이고 기계가 확인한 것이 아니다`
  - 그런 이름이 없으면(적은 실패가 없거나 모두 나왔다) 줄을 내지 않는다.
  - 그 경로를 끝 커밋에서 읽지 못하거나 결과 파일로 읽히지 않으면: `- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: <경로> — <사유>`
  - 「나온다」 의 뜻: 그 이름이 어느 실패 줄 항목과 같거나 그 항목 글자 안에 들어 있다(탐지 러너의 항목은 `<단위>: <이름>` 꼴이다).
  - `판정:` 줄 · 종료 코드 · 그 앞의 줄들은 `--result` 를 주지 않았을 때와 같다. 대조가 판정 줄을 내기 전에 멈추는 길(5 · 6 · 7 · 3)은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_merge_check.sh` 의 장면 1a 주석 줄(`# 1a — pytest: …`) 바로 앞에 더한다:

```bash
# 1b — 구현 결과 파일을 주면 담당자가 본 실패 가운데 대조에 나오지 않은 이름을 알린다(c6c — AC19)
resfile() {  # resfile <레포 상대 경로> <본문 줄…> — 머리가 읽히는 결과 파일을 쓴다
  local p="$1"; shift
  mkdir -p "$(dirname "$W/$p")"
  { printf -- '---\ntype: job-result\nstage: implement\nattempt: 1\nrole: worker\nhead: %040d\nbundle_at: %040d\njob_at: %040d\n---\n\n' 0 0 0; printf '%s\n' "$@"; } > "$W/$p"
}
core() { printf '%s\n' "$1" | grep -e '^판정: ' -e '^- 이 브랜치에만 있는 실패' -e '^- 기본 브랜치에만 있는 실패' -e '^- 양쪽 다 있는 실패' -e '^- 이름 대조 불가'; }   # 대조의 실패 줄과 판정 줄
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo sn; put pytest.ini '[pytest]'
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True'
  push_base
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True\n\ndef test_c():\n    assert 0'
  resfile jobs/J1/results/implement-1.md "본 실패: tests/test_x.py::test_c" "본 실패: tests/test_x.py::test_gone" "글 한 줄"
  resfile jobs/J1/results/implement-2.md "글뿐"
  put jobs/J1/results/broken.md "머리가 없는 글"
  branch_with feature/sn
  plain="$(mc --branch feature/sn)"; plain_rc=$?
  assert_eq "$plain_rc $(core "$plain" | wc -l | tr -d ' ')" "1 4" "본 실패: 바탕 — 결과 파일 없이 rc 1 · 실패 줄 셋과 판정 줄"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-1.md)"; rc=$?
  SEEN_LINE="- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조에 나오지 않은 이름 1개: tests/test_x.py::test_gone — 담당자가 적은 글이고 기계가 확인한 것이 아니다"
  assert_eq "$rc" "$plain_rc" "본 실패: 종료 코드는 결과 파일을 주지 않았을 때와 같다"
  assert_eq "$(printf '%s\n' "$out" | grep -c -F -x -- "$SEEN_LINE")" "1" "본 실패: 대조에 나오지 않은 이름만 한 줄로 알린다(test_c 는 대조에 나왔다)"
  assert_eq "$(core "$out")" "$(core "$plain")" "본 실패: 실패 줄과 판정 줄은 결과 파일을 주지 않았을 때와 같다"
  assert_eq "$(printf '%s\n' "$out" | grep -n -F -x -- "$SEEN_LINE" | cut -d: -f1)" "$(( $(printf '%s\n' "$out" | grep -n '^판정: ' | cut -d: -f1) - 1 ))" "본 실패: 알림 줄은 판정 줄 바로 앞이다"
  assert_not_contains "$out" "경합" "본 실패: 알림에 「경합」 이 없다"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-2.md)"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -c '^- 알림: 담당자가 결과 파일에 적은 실패')" "$plain_rc 0" "본 실패: 적은 실패가 없으면 알림 줄이 없다"
  for bad in jobs/J1/results/none.md jobs/J1/results/broken.md; do
    out="$(mc --branch feature/sn --result "$bad")"; rc=$?
    assert_eq "$rc" "$plain_rc" "본 실패: 읽지 못해도 종료 코드는 같다(${bad})"
    assert_contains "$out" "- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: ${bad} — " "본 실패: 견주지 못했다고 사유와 함께 알린다(${bad})"
    assert_eq "$(core "$out")" "$(core "$plain")" "본 실패: 읽지 못해도 실패 줄과 판정 줄은 같다(${bad})"
  done
else
  no "pytest 가 없어 1b 번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_merge_check.sh`
Expected: 1b 의 행 가운데 `--result` 를 준 호출을 무는 행이 실패한다(모르는 인자라 종료 코드 2). 바탕 행(결과 파일 없이 돈 대조 — rc 1 · 실패 줄 셋과 판정 줄)과 「경합」 이 없다는 행, 다른 장면은 통과한다.

- [ ] **Step 3: `merge_check.py` 를 고친다**

`run` 에 `--result` 를 더하고 Interfaces 의 줄을 `report` 가 `판정:` 줄을 내기 직전에 낸다. 결과 파일의 글은 `--branch` 의 끝 커밋(이 스크립트가 이미 고른 그 커밋)에서 `git show <커밋>:<경로>` 로 읽는다. 절대 경로 · `..` 가 든 경로는 읽지 못한 것으로 알린다(멈추지 않는다 — 이 입력은 알림에만 쓴다). 머리 주석의 「검사받는 쪽이 쓴 파일」 문장에 한 줄을 더한다: 결과 파일은 알림에만 쓰고 판정에 쓰지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_merge_check.sh`
Expected: `Fail: 0`.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/merge_check.py plugins/spec-distill/tests/test_merge_check.sh
git commit -m "feat(spec-distill): 스위트 대조가 받은 결과 파일의 본 실패 가운데 대조에 없는 이름을 알린다"
```

---

### Task 5: 과제 글 틀이 스위트 대조에 구현 결과 파일을 싣는다 (AC19 셋째 문장)

**Files:**
- Modify: `SD/scripts/merge_prep.py`(`fill` 과 그 명령) · `SD/skills/epic-conductor/references/merge-prep.md`(스위트 대조 명령 두 줄 · 더하는 문장 하나 · 바꾸는 문장 하나)
- Test: `SD/tests/test_merge_prep.py`

**Interfaces:**
- Consumes: Task 4 의 `--result <레포 상대 경로>`. 있는 `job_results.result_names` · `job_results.newest` · `team_status.read_tip` · `team_layout.team_from_roadmap` · `repo_defaults.resolve`.
- Produces:
  - 틀의 자리 `{{구현 결과 인자}}` — team 형식 로드맵이고 `--branch` 의 끝 커밋에 그 과제 · 그 계획의 implement 결과 파일이 있으면 ` --result <가장 새 시도의 레포 상대 경로>`(앞 공백 하나 포함), 아니면 빈 글이다. 그 계획 번호의 이름이 없으면 계획 번호 없는 implement 이름(설계 없는 흐름)에서 찾는다.
  - `merge_prep.implement_result(root, roadmap: str, branch: str, target) -> tuple` — `(레포 상대 경로 | None, 못 찾은 사유 | None)`. 옛 형식 로드맵이면 `(None, None)` 이다.
  - `fill` 명령의 표준 출력: team 형식인데 찾지 못하면 있는 줄들 뒤에 `알림: 구현 결과 파일을 찾지 못해 스위트 대조 명령에 --result 를 싣지 않았다 — <사유>` 한 줄. 종료 코드는 그대로 0 이다.
  - 틀의 두 명령 줄은 `… --keep-merged{{구현 결과 인자}} > {{스위트 출력 파일}}` 꼴이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_merge_prep.py` 의 `TeamLayout` 뒤(`FillTargetArgs` 앞)에 더한다:

```python
class ResultArg(FillRepo):   # AC19 — 채운 과제 글의 스위트 대조 명령에 구현 결과 파일 경로가 들어 있다
    LAYOUT = "layout: team\n"
    TARGET = ("--job", "J1", "--plan", "2")
    RES = "docs/r/rm/jobs/J1/results/"

    def setUp(self):
        super().setUp()
        self.with_origin("---\nroadmaps_dir: docs/r/\n---\n")   # 로드맵 폴더 설정 — 팀 폴더가 docs/r/rm 이다

    def branch(self, *names):
        git(self.w, "checkout", "-q", "-b", "feature/a1")
        for name in names:
            path = self.w / self.RES / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x\n", encoding="utf-8")
        git(self.w, "add", "-A")
        git(self.w, "commit", "-q", "--allow-empty", "-m", "결과 파일")
        git(self.w, "checkout", "-q", "main")

    def test_team_fill_carries_the_newest_implement_result(self):
        self.branch("implement-plan-2-1.md", "implement-plan-2-2.md", "implement-plan-1-5.md", "review-plan-2-9.md")
        for mode in ("first", "recheck"):
            rc, out, err = self.fill("--via", "session", "--mode", mode)
            self.assertEqual(rc, 0, out + err)
            text = self.sent(out).read_text(encoding="utf-8")
            self.assertIn("--keep-merged --result %simplement-plan-2-2.md > " % self.RES, text, mode)
            self.assertNotIn("{{", text, mode)
            self.assertNotIn("알림: 구현 결과 파일", out, mode)

    def test_team_fill_without_a_result_file_says_so(self):
        self.branch()
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("--keep-merged > ", text)
        self.assertNotIn("--result", text.split("merge_check.py run", 1)[1].split("\n", 1)[0])
        self.assertIn("알림: 구현 결과 파일을 찾지 못해 스위트 대조 명령에 --result 를 싣지 않았다 — ", out)

    def test_old_layout_has_no_result_argument_and_no_notice(self):
        self.roadmap.write_text("---\ntype: roadmap\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=("--pr", "7"))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("--keep-merged > ", self.sent(out).read_text(encoding="utf-8"))
        self.assertNotIn("알림: 구현 결과 파일", out)

    def test_first_fill_does_not_call_an_unseen_failure_a_race(self):   # 설계 §3.1 — 까닭은 가리지 않는다
        self.branch("implement-plan-2-1.md")
        rc, out, err = self.fill("--via", "session", "--mode", "first")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("가리지 않는다", text)
        self.assertNotIn("경합으로 보고", text)
```

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py`
Expected: 새 테스트 넷 가운데 첫 둘과 넷째가 실패한다(셋째는 지금도 통과). 나머지는 통과한다.

- [ ] **Step 3: `merge_prep.py` 와 틀을 고친다**

- `implement_result` 를 더하고 `fill` 이 그 값을 `구현 결과 인자` 자리에 넣는다. 끝 커밋은 `team_status.read_tip` 으로 고른다(갈라졌거나 없으면 사유). 못 찾은 사유의 글자: `브랜치 <이름> 의 끝을 읽지 못했다` · `팀 폴더를 정하지 못했다: <사유>` · `과제 <이름> 의 결과 폴더에 계획 <n> 의 implement 결과 파일이 없다`.
- `merge-prep.md`: `## 맡는 일 — 처음` 1번과 `## 맡는 일 — 다시 대조` 2번의 명령 줄에 `{{구현 결과 인자}}` 를 `--keep-merged` 바로 뒤에 붙인다. `## 맡는 일 — 처음` 1번의 명령 문장 바로 뒤에 한 문장을 더한다: 「명령에 `--result` 가 있으면 구현 결과 파일이다 — 스위트 대조에 그대로 준다.」 같은 1번의 끝 문장 「구현 담당자가 본 실패가 이 대조에서 사라지면 경합으로 보고 `## 리더가 할 것` 에 적는다.」 를 「구현 담당자가 본 실패 가운데 이 대조에 나오지 않은 것이 있으면 그 이름을 `## 리더가 할 것` 에 적는다 — 까닭(경합 · 다른 범위 · 이름 바뀜)은 가리지 않는다.」 로 바꾼다(설계 §3.1 · 사용자 2026-12-19 — 줄의 들여쓰기는 그대로). 그 밖의 문장은 고치지 않는다(E2 계획 4 가 같은 파일의 낱말을 고친다 — 더하는 글과 바꾸는 문장은 이 두 자리뿐이다).

- [ ] **Step 4: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py`
Expected: 모두 통과. 틀의 자리 이름을 상수와 맞추는 있는 테스트(`TemplateMatchesConstants`)가 붉어지면 새 자리를 그 상수 쪽에 올린다(뒤집기 표에 적는다).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/skills/epic-conductor/references/merge-prep.md plugins/spec-distill/tests/test_merge_prep.py
git commit -m "feat(spec-distill): 머지 준비 과제 글의 스위트 대조 명령에 구현 결과 파일을 싣는다"
```

---

### Task 6: 조상 관계를 잴 수 없음을 갈라짐과 가른다 · 검수 결과 파일의 이름 꼴 알림 (b6 · c2d 뒷문장 — AC21 · AC24)

**Files:**
- Modify: `SD/scripts/branch_tip.py` · `SD/scripts/team_status.py`(`read_tip` · `rules_tip` · `shape_notes`)
- Test: `SD/tests/test_team_status.sh`

**Interfaces:**
- Produces:
  - `branch_tip.Unmeasured(TipError)` — `_is_ancestor` 가 조상 관계를 재지 못했을 때 낸다(글자는 그대로 「조상 관계를 잴 수 없다(…): …」). 진짜 갈라짐은 지금처럼 `TipError` 다. `TipError` 를 잡는 자리는 둘 다 잡는다.
  - `team_status.UNMEASURED == "조상 판정 불가"`. `read_tip` 의 셋째 값은 갈라짐이면 `갈라짐 — <글>`, 재지 못했으면 `조상 판정 불가 — <글>` 이다. 셋째 값이 있으면 멈추는 호출자들의 종료 코드(3)는 그대로다.
  - `rules_tip` 의 알림은 재지 못했을 때 「상태 브랜치의 조상 관계를 잴 수 없어 규칙은 기본 브랜치의 글을 읽는다 — <글>」 이다(갈라졌을 때는 지금 글 그대로).
  - `Reader.shape_notes` 는 implement 와 review 결과 파일을 본다 — 알림 글자는 지금 꼴 그대로 `세지 않은 결과 파일: <이름> — <흐름> 의 <단계> 결과 파일은 <맞는 이름> 이다`.

- [ ] **Step 1: 실패하는 테스트로 고친다**

`test_team_status.sh` 의 「조상 판정 실패의 근거도 「갈라짐 — 」 으로 시작한다 — 갈라짐과 가르지 않는다(지금 동작)」 행을 바꾸고 한 행을 더한다(바로 위 · 아래의 행 — 진짜 갈라짐의 「갈라짐 — 」 · 꼬리 「조상 관계를 잴 수 없다」 · 「알 수 없음 · 3」 — 은 그대로 둔다):

```bash
assert_contains "$FAKE_REASON" "조상 판정 불가 — " "끝: 조상 판정 실패의 근거는 「조상 판정 불가 — 」 로 시작한다(b6)"
assert_not_contains "$FAKE_REASON" "갈라짐" "끝: 조상 판정 실패의 근거에 「갈라짐」 이 없다(b6)"
```

「이름 꼴」 묶음의 `back "$E2_AT" && restat` 앞뒤 흐름을 따라 그 묶음 끝(`g checkout -q main` 앞)에 더한다:

```bash
g checkout -q feature/tm-e1 && sync E1 review-1.md --role leader --bundle-at "$(g rev-parse origin/main)" --job-at "$(g rev-parse HEAD)" >/dev/null \
  && step "이름 꼴: 설계 흐름에 번호 없는 검수 이름" || fail_step "이름 꼴: 설계 흐름의 검수"
assert_eq "$(st E1) · $(why E1) · $(rc) · $(st E2) · $(why E2)" "$SHAPE_BEFORE" "이름 꼴: 검수 결과 파일 — 단계 · 근거 · 종료 코드는 그대로다"
assert_contains "$(notes E1)" "세지 않은 결과 파일: review-1.md — 설계 흐름 의 review 결과 파일은 review-plan-1-1.md 이다" \
  "이름 꼴: 설계 흐름에 번호 없는 검수 이름이면 맞는 이름을 알린다(c2d)"
back "$RECEIVED_AT" && restat
g checkout -q feature/tm-e2 && sync E2 review-plan-1-1.md --role leader --bundle-at "$(g rev-parse origin/main)" --job-at "$(g rev-parse HEAD)" >/dev/null \
  && step "이름 꼴: 설계 없는 흐름에 번호 붙은 검수 이름" || fail_step "이름 꼴: 설계 없는 흐름의 검수"
assert_eq "$(st E1) · $(why E1) · $(rc) · $(st E2) · $(why E2)" "$SHAPE_BEFORE" "이름 꼴: 설계 없는 흐름의 검수 결과 파일 — 단계 · 근거 · 종료 코드는 그대로다"
assert_contains "$(notes E2)" "세지 않은 결과 파일: review-plan-1-1.md — 설계 없는 흐름 의 review 결과 파일은 review-1.md 이다" \
  "이름 꼴: 설계 없는 흐름에 번호 붙은 검수 이름이면 맞는 이름을 알린다(c2d)"
back "$E2_AT" && restat
assert_not_contains "$(notes E1) | $(notes E2)" "세지 않은 결과 파일" "이름 꼴: 치우면 검수 알림도 사라진다"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_team_status.sh`
Expected: 바꾼 행 둘과 검수 알림 행 둘이 실패한다. 나머지는 통과한다.

- [ ] **Step 3: 두 스크립트를 고친다**

Interfaces 대로다. 고친 뒤 `git grep -n '갈라짐' -- plugins/spec-distill/scripts` 로 근거 글의 머리 글자를 읽어 갈래를 고르는 자리가 있는지 본다 — 있으면 그 자리가 `UNMEASURED` 머리도 같은 갈래(읽지 않음 · 검사 불가)로 받게 고치고, E4 경로 예약 밖 파일이면 고치지 않고 보고한다. `TipError` 를 잡는 다른 자리(`conductor_ledger.py` · `conductor_branch.py` · `merge_check.py`)는 예외 글을 그대로 싣는지만 확인한다(「갈라」 로 시작하는 머리를 따로 붙이는 자리가 있으면 보고한다).

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_team_status.sh` 뒤 `bash plugins/spec-distill/tests/test_walk_next.sh` 뒤 `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: 셋 다 `Fail: 0`.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/branch_tip.py plugins/spec-distill/scripts/team_status.py plugins/spec-distill/tests/test_team_status.sh
git commit -m "fix(spec-distill): 조상 관계를 잴 수 없음을 갈라짐과 다른 머리로 내고 검수 결과 파일의 이름 꼴을 알린다"
```

---

### Task 7: `job sync` — 넘는 Task 줄만 뺀다 · 역할이 다르면 거절 · 끝난 파일의 머리 인자 알림 · 거절 머리 (b8 · b11 · b1 1a — AC22)

**Files:**
- Modify: `SD/scripts/team_write.py`(`cmd_job_sync`) · `SD/scripts/roadmap_write.py`(`main` 의 거절 머리)
- Test: `SD/tests/test_team_sync.sh`

**Interfaces:**
- Produces(`roadmap_write.py job sync` 의 출력):
  - 원장의 Task 번호가 계획 파일의 task 절 수 `m` 을 넘는 줄만 쓰지 않고 나머지(번호가 `m` 이하인 Task 줄 · 판정 줄 · 끝 줄)는 쓴다. 종료 코드 0. 맞춘 줄 앞에 `[spec-distill] 알림: 원장의 Task 줄 <k>개를 쓰지 않았다 — 계획 파일 <경로> 의 task 절은 <m>개인데 원장은 Task <가장 큰 번호> 까지 말한다`. task 절이 하나도 없는 계획 파일은 지금처럼 거절이다.
  - 「끝」 줄이 없는 있는 파일에 `--role` 을 줬고 머리 `role` 과 다르면 거절(1) · 파일은 바이트 그대로: `이어 쓰는 결과 파일의 역할이 다르다: 머리 role 은 <있는 값> 인데 --role 은 <준 값> 이다 — 다른 역할로 다시 하는 일은 새 시도 번호다`. 같은 역할이거나 `--role` 을 주지 않으면 지금 그대로다.
  - 「끝」 줄이 있는 파일에 머리 인자(`--role` · `--bundle-at` · `--job-at` · `--rules-at`) 가운데 머리의 값과 다른 것을 주면 종료 코드 0 · 바이트 그대로이고, 「바뀐 것 없음」 대신 `[spec-distill] 머리 인자를 쓰지 않았다: <경로> — 끝난 결과 파일은 고치지 않는다(<다른 값을 준 인자 이름들 · 로 이음>)`. 준 값이 모두 머리와 같으면 지금처럼 「바뀐 것 없음」 이다(Review Focus 3).
  - `job sync` 의 거절 · 내부 오류 머리는 `[spec-distill] 결과 파일을 맞추지 않았다 — ` 다. 다른 명령의 머리는 그대로 `[spec-distill] 로드맵을 쓰지 않았다 — ` 다.

- [ ] **Step 1: 실패하는 테스트로 고친다**

`test_team_sync.sh` 에서 「뒤집힐 것」 의 세 자리를 바꾼다.

「머리 인자: 있는 파일에 다른 머리 값을 줘도 rc 0」 부터 「그 두 줄 밖은 바이트 그대로다」 까지 네 행을:

```bash
rc="$(sync E1 implement-plan-1-8.md --role leader --bundle-at "$J0" --job-at "$J0")"; expect "$rc" 1 "이어 쓰는 결과 파일의 역할이 다르다: 머리 role 은 worker 인데 --role 은 leader 이다" "머리 인자: 이어 쓰는 파일의 역할이 다르면 거절(b11)"
cmp -s "$F8" "$T/h8.before" && ok "머리 인자: 역할이 달라 거절하면 바이트 그대로" || no "머리 인자: 역할이 다른데 파일을 바꿨다"
assert_eq "$(sync E1 implement-plan-1-8.md --role worker --bundle-at "$J0" --job-at "$J0")" "0" "머리 인자: 같은 역할이면 있는 파일에 다른 묶은 커밋을 줘도 rc 0(양성 대조)"
assert_contains "$(cat "$T/out.txt")" "묶은 커밋 고침" "머리 인자: 끝 줄 없는 파일은 묶은 커밋 둘을 고친다"
assert_eq "$(grep -c "^bundle_at: ${J0}\$" "$F8") $(grep -c "^job_at: ${J0}\$" "$F8") $(grep -c '^role: worker$' "$F8")" "1 1 1" "머리 인자: 두 커밋만 새 값이고 role 은 그대로다"
assert_eq "$(diff <(grep -v -e '^bundle_at:' -e '^job_at:' "$T/h8.before") <(grep -v -e '^bundle_at:' -e '^job_at:' "$F8") | wc -l | tr -d ' ')" "0" "머리 인자: 그 두 줄 밖은 바이트 그대로다"
```

「머리 인자: 끝 줄이 있는 파일은 바뀐 것 없음」 한 행을:

```bash
assert_contains "$(cat "$T/out.txt")" "머리 인자를 쓰지 않았다: " "머리 인자: 끝 줄이 있는 파일에 다른 값을 주면 쓰지 않았다고 알린다(b11)"
assert_contains "$(cat "$T/out.txt")" "끝난 결과 파일은 고치지 않는다(--bundle-at)" "머리 인자: 다른 값을 준 인자만 이름으로 든다(--job-at 은 머리와 같다)"
assert_not_contains "$(cat "$T/out.txt")" "바뀐 것 없음" "머리 인자: 그때는 「바뀐 것 없음」 이라 하지 않는다"
assert_eq "$(sync E1 implement-plan-1-7.md --role worker --bundle-at "$B" --job-at "$J0")" "0" "머리 인자: 끝난 파일에 머리와 같은 값을 다시 주면 rc 0"
assert_contains "$(cat "$T/out.txt")" "바뀐 것 없음" "머리 인자: 같은 값이면 지금처럼 바뀐 것 없음(Review Focus 3)"
```

「어긋남: 원장이 계획보다 많이 끝났다고 한다」 와 그 아래 바이트 행을:

```bash
assert_eq "$(sync E1 implement-plan-1-12.md --ledger "$T/ledger0.md" --plan-file "$T/plan1.md")" "0" "어긋남: 원장의 Task 번호가 task 절 수를 넘어도 rc 0(b8)"
assert_contains "$(cat "$T/out.txt")" "알림: 원장의 Task 줄 1개를 쓰지 않았다 — 계획 파일 $T/plan1.md 의 task 절은 1개인데 원장은 Task 2 까지 말한다" "어긋남: 뺀 수를 한 줄로 알린다"
assert_eq "$(grep '^Task ' "$F12" | tr '\n' '|') $(grep -c '^Ruling: ' "$F12")" "Task 1/1: 끝 — 1b1b1b1| 1" "어긋남: 넘는 Task 줄만 빼고 나머지 Task 줄 · 판정 줄은 쓴다"
assert_eq "$(tail -n 1 "$T/out.txt" | grep -c '결과 파일을 맞췄다: ')" "1" "어긋남: 알림은 맞춘 줄 앞이다"
```

같은 절 끝에 거절 머리 행을 더한다:

```bash
rc="$(sync E1 implement-plan-1-12.md --ledger "$T/ledger0.md" --plan-file "$T/plan0.md")"
assert_eq "$rc $(grep -c '^\[spec-distill\] 결과 파일을 맞추지 않았다 — ' "$T/out.txt") $(grep -c '로드맵을 쓰지 않았다' "$T/out.txt")" "1 1 0" "거절 머리: job sync 의 거절은 「결과 파일을 맞추지 않았다」 다(b1 1a)"
(cd "$W" && python3 "$RW" job new --roadmap "$RM" --name fix-typo --branch nope/x --paths docs/a.md --goal "오타" < /dev/null) > "$T/new.txt" 2>&1; rc=$?   # 지금 브랜치가 --branch 와 달라 거절된다
assert_eq "$rc $(grep -c '^\[spec-distill\] 로드맵을 쓰지 않았다 — ' "$T/new.txt")" "1 1" "거절 머리: 다른 명령의 거절 머리는 그대로다(양성 대조)"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_team_sync.sh`
Expected: 바꾼 · 더한 행 가운데 새 동작을 무는 행이 실패한다(양성 대조 행은 통과). 마지막 `job new` 행(다른 명령의 거절 머리)도 지금 통과한다.

- [ ] **Step 3: 두 스크립트를 고친다**

Interfaces 대로다. 거절 머리는 `roadmap_write.py` `main` 의 두 `except` 가 명령(`job sync` 인가)으로 고른다 — 거절한 쪽이 머리를 모르게 둔다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_team_sync.sh` 뒤 `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 둘 다 `Fail: 0`.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/team_write.py plugins/spec-distill/scripts/roadmap_write.py plugins/spec-distill/tests/test_team_sync.sh
git commit -m "fix(spec-distill): job sync 가 넘는 Task 줄만 빼고 역할이 다른 이어 쓰기를 거절하며 제 머리로 거절한다"
```

---

### Task 8: 시작 묶음 — `쓸 것` 아래 두 줄 · 검수 묶음의 `쓸 것` · 멈춤 문구 · 역할이 다르면 다음 시도 (c7a · c7b · c2d · b10 문구 · b11 — AC23 · AC24 · AC25 · AC22)

**Files:**
- Modify: `SD/scripts/start_bundle.py`(`attempt_of` · `locate` · `_job_bundle`)
- Test: `SD/tests/test_start_bundle.sh`

**Interfaces:**
- Produces(시작 묶음의 표준 출력):
  - implement 단계(설계 흐름 · 설계 없는 흐름 모두)의 `맞추는 명령:` 줄 바로 뒤, `역할 문서` 줄 앞에 두 줄:
    - `쓸 때: 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않는다(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) · 글은 「끝」 줄 앞에 쓴다`
    - `막히면: 막힘 파일 <그 과제의 막힘 파일 경로> 을 형식 정본의 꼴로 쓰고 과제 브랜치에 커밋 · push 한다` — 경로는 `team_layout` 의 있는 이름으로 짓는다(글자로 박지 않는다).
    - design · plan 단계의 묶음에는 두 줄이 없다.
  - review 단계: `읽을 것:` 줄 뒤에 `쓸 것: <검수 결과 파일>` 과 `맞추는 명령: …` 두 줄. 검수 결과 파일의 시도 번호는 implement 와 같은 규칙(`attempt_of`), 맞추는 명령의 `--role` 은 `team_layout.LEADER_ROLE` 이다. 역할 문서는 지금처럼 싣지 않고 `--role` 인자는 지금처럼 사용법 오류다.
  - `attempt_of(names: list, read, stage: str, number: Optional[int], role: Optional[str] = None) -> tuple` — 가장 새 시도가 도는 중이어도 `role` 을 줬고 그 파일 머리의 `role` 이 다르면 다음 번호다. 묶음에서 역할을 고를 수 있는 단계는 design 뿐이라(plan · implement 는 worker, review 는 leader 만) 보이는 동작은 design 묶음에서 드러난다.
  - `locate` 의 멈춤(1) 문구: ``블록 <과제> 의 브랜치 칸에 <n> 번째 브랜치가 없다(브랜치 <m>개) — 계획 <n> 의 브랜치를 기본 브랜치의 로드맵 블록 `브랜치:` 칸에 먼저 올린 뒤 다시 부른다``. 로드맵 사본을 읽지 않는다.

- [ ] **Step 1: 실패하는 테스트로 고친다**

`test_start_bundle.sh` — 먼저 implement 묶음을 무는 묶음(「`line 5`」 · 「`line 6`」 · 「`line 7`」 을 쓰는 자리)을 읽고 그 묶음의 변수 이름을 따른다. 고칠 것:

- `line 7` 이 `역할 문서 (…):` 인 단언과 `sed -n '8,$p'` 를 쓰는 단언을 9 · 10 으로 옮기고(뒤집기 표), 그 사이 두 줄을 문다:

```bash
assert_eq "$(line 7)" "쓸 때: 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않는다(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) · 글은 「끝」 줄 앞에 쓴다" "c7a: 쓸 것 아래 기계 줄 머리 줄"
assert_eq "$(line 8)" "막히면: 막힘 파일 ${E1}/results/BLOCKED.md 을 형식 정본의 꼴로 쓰고 과제 브랜치에 커밋 · push 한다" "c7b: 쓸 것 아래 막힘 파일 줄"
```

- design 묶음과 plan 묶음을 내는 있는 행 하나씩의 바로 뒤에: `assert_eq "$(grep -c -e '^쓸 때: ' -e '^막히면: ' "$T/job.txt")" "0" "c7: design(plan) 묶음에는 두 줄이 없다"`.
- 「AC15: design 묶음의 역할 문서는 leader 것이다」 한 행(`show "${RD}leader/CLAUDE.md" | sed -n 1p` 로 견주는 행)을 leader 틀에만 있는 줄로 견주는 아래 넉 줄로 바꾼다(미룸 표의 행 — 바로 아래 `WONLY` 행이 worker 쪽을 견주는 꼴과 같다):

```bash
LONLY="$(show "${RD}leader/CLAUDE.md" | grep -m1 '설계 걸음')"   # leader 틀에만 있는 줄 — 첫 줄은 worker 틀과 같아 가르지 못한다
if [ -n "$LONLY" ]; then assert_contains "$(cat "$T/job.txt")" "$LONLY" "AC15: design 묶음의 역할 문서는 leader 것이다"
else no "AC15: design 묶음의 역할 문서는 leader 것이다 — 기준 커밋의 leader 문서에 「설계 걸음」 줄이 없어 견줄 글이 비었다"; fi
assert_eq "$(show "${RD}worker/CLAUDE.md" | grep -c -F -x -- "$LONLY")" "0" "AC15: 그 줄은 worker 틀에 없다(양성 대조)"
```

- review 묶음의 `쓸 것` 0 · `맞추는 명령` 0 두 단언을(역할 문서 0 단언은 그대로):

```bash
assert_eq "$(grep -c "^쓸 것: ${E1}/results/review-plan-1-1.md\$" "$T/job.txt")" "1" "c2d: 검수 묶음이 검수 결과 파일의 쓸 것을 낸다"
assert_eq "$(grep -c "^맞추는 명령: .* job sync --result ${E1}/results/review-plan-1-1.md --role leader " "$T/job.txt")" "1" "c2d: 검수 묶음의 맞추는 명령은 그 파일과 leader 역할이다"
```

  「준비: 검수 결과 파일(job sync 0)」 행(도는 중인 검수 결과 파일을 만든다) 다음에 두 행: `assert_eq "$(job --job E1 --stage review --plan 1)" "0" "c2d: 도는 중인 검수 시도가 있는 review 묶음"` 과 `assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E1}/results/review-plan-1-1.md" "c2d: 도는 중인 검수 시도를 잇는다"`.

- 「과제: 블록 브랜치 칸에 그 계획 번째가 없으면 1」 행 뒤에:

```bash
assert_contains "$(cat "$T/job.err")" "블록 E1 의 브랜치 칸에 3 번째 브랜치가 없다(브랜치 2개) — 계획 3 의 브랜치를 기본 브랜치의 로드맵 블록 \`브랜치:\` 칸에 먼저 올린 뒤 다시 부른다" "b10: 멈춤 문구가 할 일을 말한다"
```

- 「AC15: 기본 역할(leader)의 줄은 없다」 행 뒤에 역할이 다른 다시 보내기(E3 의 design 묶음 — 끝에 만든 브랜치를 걷어 뒤 행들의 전제를 그대로 둔다):

```bash
# b11 — 도는 중인 시도의 역할이 다르면 다음 시도 번호다(역할을 고를 수 있는 단계는 design 뿐이다)
g checkout -q -b feature/tm-e3 main && [ "$(sync E3 design-1.md --role leader --bundle-at "$B" --job-at "$B")" = "0" ] \
  && g add -- "$E3/results" && g commit -qm "E3 설계 결과 파일(도는 중)" && push_br feature/tm-e3 && g checkout -q main && ok "b11: 준비 — 도는 중인 leader 시도" || no "b11: 준비 — $(cat "$T/out.txt")"
assert_eq "$(job --job E3 --stage design)" "0" "b11: 같은 역할(기본 leader)로 다시 청한다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E3}/results/design-1.md" "b11: 같은 역할이면 그 시도를 잇는다(양성 대조)"
assert_eq "$(job --job E3 --stage design --role worker)" "0" "b11: 다른 역할로 청한다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E3}/results/design-2.md" "b11: 도는 중인 시도의 역할이 다르면 다음 시도 번호다"
g push -q origin --delete feature/tm-e3 && g branch -q -D feature/tm-e3 && g fetch -q -p origin || no "b11: 정리 — E3 브랜치를 걷지 못했다"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_start_bundle.sh`
Expected: 새 동작을 무는 행(두 줄 · 검수 `쓸 것` · 멈춤 문구 · 다음 시도 번호)이 실패한다. AC15 의 바꾼 행 · b11 의 준비 행과 양성 대조 행 · design(plan) 묶음에 두 줄이 없다는 행은 통과한다.

- [ ] **Step 3: `start_bundle.py` 를 고친다**

Interfaces 대로다. `_job_bundle` 의 `if stage != REVIEW:` 갈래에서 번호 · 시도 · `쓸 것` · 맞추는 명령을 검수에도 내되, 구현 시도 멈춤 · `쓸 자리` · 역할 문서는 지금 갈래 그대로 둔다. `attempt_of` 를 부를 때 그 묶음의 역할(검수는 `LEADER_ROLE`)을 넘긴다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_start_bundle.sh` 뒤 `bash plugins/spec-distill/tests/test_human_gate.sh` 뒤 `bash plugins/spec-distill/tests/test_walk_next.sh`
Expected: 셋 다 `Fail: 0`. implement 묶음의 줄 자리를 세는 다른 단언이 붉어지면 두 줄만큼 옮기고 뒤집기 표에 적는다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/start_bundle.py plugins/spec-distill/tests/test_start_bundle.sh
git commit -m "feat(spec-distill): 시작 묶음이 쓸 것 아래 두 줄과 검수 결과 파일의 쓸 것을 내고 멈춤 문구가 할 일을 말한다"
```

---

### Task 9: `human-check` 가 로드맵 사본에만 있는 브랜치의 줄과 흔적을 모은다 (b10 — AC25 둘째 문장)

**Files:**
- Modify: `SD/scripts/conductor_ledger.py`(`_check_job` · `c_human_check`)
- Test: `SD/tests/test_human_record.sh`

**Interfaces:**
- Consumes: 있는 `_with_copy_branches(root, roadmap, blocks, warns)`.
- Produces: `human-check` 가 그 과제 블록의 브랜치를 상태 계산과 같은 사본 규칙으로 모은다 — 기본 브랜치 블록의 브랜치 뒤에 사본이 더한 브랜치를 잇는다. 머지 여부는 자리 번호가 아니라 상태 보고의 브랜치 이름으로 찾는다(보고에 없는 이름은 머지 안 됨). 사본을 읽으며 난 경고는 `알림: <경고>` 줄로 낸다. 판정 줄 · 종료 코드의 뜻은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_human_record.sh` 의 끝 묶음(`finish` 앞)에 새 묶음을 더한다. 있는 묶음들의 준비 줄(`repo_copy "$T0/<글자>" new …`) 꼴을 따른다:

```bash
# ── 묶음 c — 계획 2 의 브랜치가 로드맵 사본에만 있다(b10 — AC25) ──
repo_copy "$T0/c" new && ok "c: 새 팀 레포를 세웠다" || { no "c: 새 팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; use_repo "$T0"; finish; exit 1; }
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); old="- 브랜치: feature/tm-e1, feature/tm-e1b\n"; assert s.count(old) == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "- 브랜치: feature/tm-e1\n"))' "$W/$RM" \
  && g add -- "$RM" && g commit -qm "기본 브랜치 블록에는 계획 1 의 브랜치만" && push_main && ok "c: 준비 — 기본 브랜치 블록의 브랜치는 하나" || no "c: 준비 — 블록 고치기"
g checkout -q -b feature/tm-e1 main && g commit -q --allow-empty -m "E1 계획 1" && push_br feature/tm-e1
g checkout -q -b feature/tm-e1b feature/tm-e1
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); old="- 브랜치: feature/tm-e1\n"; assert s.count(old) == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "- 브랜치: feature/tm-e1, feature/tm-e1b\n"))' "$W/$RM"
put "$E1/plan-2.md" "$(printf '# 계획 2\n\n### Task 1: 자리표시\n')"
g add -- "$RM" && g commit -qm "사본에만 있는 계획 2 브랜치 · 계획 2 파일" && push_br feature/tm-e1b && g checkout -q main && ok "c: 준비 — 사본에만 있는 둘째 브랜치" || no "c: 준비 — 둘째 브랜치"
assert_eq "$(led human-check --roadmap "$RM" --job E1)" "1" "b10: 사본에만 있는 브랜치의 흔적(계획 2 파일)을 보고 없는 줄을 드러낸다 — rc 1"
assert_contains "$(out)" '줄 없음 — `계획 검토` 줄(계획 2)' "b10: 계획 2 의 계획 검토 줄이 없다고 말한다"
g checkout -q feature/tm-e1b && decide E1 "- 계획 검토 · 2026-11-20 · 「손으로 적은 줄」 · plan-2.md@00000000 · 근거 없음" && g add -- "$E1/INTENT.md" \
  && g commit -qm "계획 검토 줄(계획 2)" && push_br feature/tm-e1b && g checkout -q main || no "c: 준비 — 계획 검토 줄"
led human-check --roadmap "$RM" --job E1 > /dev/null
assert_contains "$(out)" " — - 계획 검토 · 2026-11-20 · 「손으로 적은 줄」" "b10: 사본에만 있는 브랜치에 적힌 줄을 모아 판정과 함께 보인다"
assert_not_contains "$(out)" '줄 없음 — `계획 검토` 줄(계획 2)' "b10: 그 계획의 줄이 있으면 「줄 없음」 은 사라진다"
use_repo "$T0"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_human_record.sh`
Expected: 묶음 c 의 `b10:` 행 가운데 앞 셋(rc 1 · 「줄 없음」 · 모은 줄)이 실패한다 — 지금은 계획 2 브랜치를 모으지 않아 출력이 「사람 줄 없음」 이다. 마지막 행(「줄 없음」 은 사라진다)은 지금도 통과하고 그 짝이 둘째 행이다. 준비 행(`c:`)은 통과한다. 계획 2 의 계획 검토 줄은 꼴만 맞게 손으로 적는다 — 이 묶음은 그 줄이 모였는지만 보고 판정은 무엇이든 좋다.

- [ ] **Step 3: `conductor_ledger.py` 를 고친다**

`_check_job` 이 블록을 `_with_copy_branches` 로 넓힌 뒤 쓴다. 경고 목록은 `c_human_check` 까지 올려 `알림:` 줄로 낸다(있는 알림들과 같은 자리). `_check_job` 의 다른 호출자는 `git grep -n '_check_job(' -- plugins/spec-distill/scripts` 로 찾아 같은 꼴로 맞춘다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_human_record.sh` 뒤 `bash plugins/spec-distill/tests/test_human_gate.sh`
Expected: 둘 다 `Fail: 0`.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/tests/test_human_record.sh
git commit -m "fix(spec-distill): human-check 가 로드맵 사본에만 있는 브랜치의 줄과 흔적을 모은다"
```

---

### Task 10: 걸음표 읽기 — 어느 제목 줄에서도 절이 끝난다 · 기본 브랜치 커밋을 한 번 읽는다 · 못 박는 행 (a9 · a12.1 · a12.2 — AC27 첫 문장 · AC29)

**Files:**
- Modify: `SD/scripts/walk_table.py`(`_section` · `load`)
- Test: `SD/tests/test_walk_table.py` · `SD/tests/test_repo_defaults.py`

**Interfaces:**
- Produces: 걸음표의 절은 다음 제목 줄(`#` 하나에서 여섯 뒤 공백 — 어느 깊이든)에서 끝난다. `load(cwd)` 는 기본 브랜치 커밋을 git 에 한 번만 묻는다(설정과 걸음표 파일을 같은 커밋에서 읽는다) — 돌려주는 값은 그대로다.

- [ ] **Step 1: 테스트를 쓴다**

`test_walk_table.py` `Broken` 에 더한다:

```python
    def test_any_heading_ends_the_section(self):   # a9 — 하위 제목 아래의 표는 걸음이 되지 않는다
        row = "\n\n| 덤 | worker | — | — | — | — | — |\n"
        for heading in ("### 메모", "# 다른 글", "#### 더 깊은 제목"):
            t = W.parse(GOOD + "\n" + heading + row, "t.md")
            self.assertEqual([s.name for s in t[W.team_status.PLAIN_FLOW]], ["방향 확인", "진행", "결과 확인"], heading)
        t = W.parse(GOOD + row, "t.md")   # 양성 대조 — 제목 없이 이어진 행은 지금 절의 걸음이다
        self.assertEqual([s.name for s in t[W.team_status.PLAIN_FLOW]][-1], "덤")
        t = W.parse(GOOD + "\n#메모" + row, "t.md")   # 공백 없는 `#메모` 는 제목이 아니다
        self.assertEqual([s.name for s in t[W.team_status.PLAIN_FLOW]][-1], "덤")

    def test_pinned_reading_rules(self):   # a12.2a · a12.2c — 지금 동작을 못 박는다
        self.bad(GOOD.replace("## 설계 흐름\n", "## 설계 흐름 \n"), "설계 흐름", "없다")   # 끝 공백이 붙은 제목은 그 절이 없는 것이다
        self.bad(swap(GOOD, "| 회고 | leader | — |", "| 회고 \\| 끝 | leader | — |"), "칸")   # `\|` 는 칸을 가른다
```

`Load` 에 더한다:

```python
    def test_l8_default_commit_is_asked_once(self):   # a12.2b — 고침(동작 같음)
        sha = self.land({".devbrew.md": self.setting(), "docs/walk.md": GOOD})
        real, asked = W.repo_defaults._git, []

        def spy(top, *args, **kw):
            if args[:3] == ("rev-parse", "--verify", "--quiet"):
                asked.append(args)
            return real(top, *args, **kw)
        with mock.patch.object(W.repo_defaults, "_git", spy):
            table, source = W.load(self.dir)
        self.assertEqual((len(asked), source), (1, "레포 설정 walk_table: docs/walk.md@" + sha[:8]))
        self.assertEqual(table, W.parse(GOOD, "docs/walk.md"))
```

`Load.test_cli_check` 끝에 더한다(a12.2d):

```python
        for args in ((), ("nope",)):   # a12.2d — 명령이 없거나 모르는 명령
            rc, out, err = self.run_check(*args)
            self.assertEqual((rc, out), (2, ""), args)
            self.assertTrue(err.startswith("[spec-distill] 사용법 오류 — "), err)
        self.land({".devbrew.md": self.setting(), "docs/walk.md": swap(GOOD, "| worker | plan |", "| worker | build |")})
        rc, out, err = self.run_check("check")   # 레포 설정이 가리키는 깨진 표
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("docs/walk.md:", err)
```

`test_repo_defaults.py` `WalkTable.test_bad_paths_are_errors` 를 사유 글까지 물게 바꾼다(a12.1a · 1b):

```python
    def test_bad_paths_are_errors(self):   # a12.1a · 1b — 사유 글과 가운데 `.git`
        for raw, why in (("/abs/walk.md", "레포 상대경로여야 한다"), ("~/walk.md", "레포 상대경로여야 한다"),
                         ("a/../walk.md", "빈 조각 · . · .. 를 쓰지 않는다"), ("./walk.md", "빈 조각 · . · .. 를 쓰지 않는다"),
                         (".git/walk.md", ".git 아래를 가리킬 수 없다"), ("a/.git/b.md", ".git 아래를 가리킬 수 없다"),
                         ("A/.GIT/walk.md", ".git 아래를 가리킬 수 없다"), ("docs/", None), ("docs/*.md", None), (":walk.md", None), ("", None)):
            out = self.merged(repo={"walk_table": raw})
            self.assertIsNone(out["values"]["walk_table"], raw)
            self.assertTrue(out["errors"] and "walk_table" in out["errors"][0], raw)
            if why is not None:
                self.assertIn(why, out["errors"][0], raw)
```

- [ ] **Step 2: 붉은 행과 못 박는 행을 가른다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_walk_table.py` 뒤 레포 밖 임시 폴더로 `TMPDIR=<레포 밖 폴더> PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py`
Expected: `test_any_heading_ends_the_section`(제목 셋 모두 「덤」 이 걸음이 된다)과 `test_l8_default_commit_is_asked_once`(2 번 묻는다)만 실패한다. `test_pinned_reading_rules` · `test_cli_check` · `test_bad_paths_are_errors` 는 고치지 않은 코드에서 통과한다 — 통과하지 않으면 기대값을 고치지 말고 멈춰 보고한다.

- [ ] **Step 3: `walk_table.py` 를 고친다**

`_section` 이 지금 절 안에서 만난 어느 제목 줄에서도 절을 끝낸다(절 제목 견줌은 지금처럼 글자 그대로다). `load` 는 `repo_defaults` 를 고치지 않고 한 번 읽는다 — git 호출을 기억해 두는 `run` 을 `repo_defaults.resolve(<레포 최상위>, run=…)` 와 그 뒤의 커밋 읽기 · 파일 읽기에 함께 넘기는 길이 있다(`resolve` 는 `run` 을 받으면 첫 인자를 레포 최상위로 읽는다).

- [ ] **Step 4: 통과를 본다**

Run: Step 2 의 두 명령 뒤 `bash plugins/spec-distill/tests/test_walk_next.sh`
Expected: 모두 통과 · `Fail: 0`. 못 박는 행의 이빨: `_section` 의 제목 견줌에 `.rstrip()` 을 넣으면 `test_pinned_reading_rules` 가 붉어지는 것을 보고 되돌린다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/walk_table.py plugins/spec-distill/tests/test_walk_table.py plugins/spec-distill/tests/test_repo_defaults.py
git commit -m "fix(spec-distill): 걸음표의 절이 어느 제목 줄에서도 끝나고 기본 브랜치 커밋을 한 번만 읽는다"
```

---

### Task 11: 걸음 보기 — `보낼 인자:` 줄 · 건너 머지 · 머지된 블록의 흐름 줄 못 박기 · 다른 폴더 거절 · 재지 않은 행 (a8 · a10 · a11 · a12.3 — AC26 · AC27 · AC29)

**Files:**
- Modify: `SD/scripts/walk_table.py`(`_block_trace` · `_task_trace` · `next_lines`)
- Test: `SD/tests/test_walk_next.sh` · `SD/tests/test_walk_table.py`

**Interfaces:**
- Produces(`walk_table.py next` 의 표준 출력):
  - 마지막 줄이 늘 `보낼 인자:` 다. 다음 걸음의 닻에 단계가 있으면(`ANCHOR_STAGES`) `보낼 인자: --stage <단계>` 이고 그 단계가 계획 번호를 받는 설계 흐름의 걸음이면 ` --plan <n>` 이 붙는다 — 값은 `막는 것:` 을 셀 때 쓰는 단계 · 계획 번호와 같다. 단계가 없는 걸음이면 `보낼 인자: 없음 — <다음 걸음의 닻 이름>`, 다음 걸음이 없으면 `보낼 인자: 없음 — 다음 걸음 없음` 이다. `막는 것:` 이 `없음` 이 아니어도 같은 규칙으로 낸다.
  - 그 앞의 줄들은 글자 그대로다.
  - 블록의 브랜치에 끝이 있는 것이 없고 머지된 브랜치가 차례를 건너뛰었으면(머지된 자리 번호가 첫째부터 이어지지 않는다) 검사 불가(3): `계획 차례를 건너 머지됐다 — 계획 <머지된 번호들 · 로 이음> 은 머지됐는데 계획 <건너뛴 번호들 · 로 이음> 의 브랜치는 머지되지 않았고 끝도 없다 — 걸음을 가를 수 없다`.
  - 블록이 머지됨이면 흐름 줄의 계획 자리는 `계획 m/m` 이다 — 지금도 그렇고, 이 과제는 `_block_trace` 의 머지됨 갈래를 고치지 않는다(a11 — 못 박음). 지금 상태 계산으로는 브랜치가 둘 이상인 블록이 끝이 남은 채 머지됨이 되지 않아(결정 기록의 머지 줄은 끝이 남은 브랜치에 닿지 않고, 브랜치가 하나면 `1/1` 이다) 고칠 출력이 없다. 셸 행 c3 가 모두 머지된 블록의 `2/2` 를 못 박는다.
  - `next_lines(cwd, roadmap, job)` — `cwd` 가 지금 폴더(`os.getcwd()`)와 다른 폴더면(실제 경로로 견준다) `Usage("걸음 보기는 지금 폴더에서만 읽는다 — 받은 폴더 <cwd> 가 지금 폴더 <지금 폴더> 와 다르다")`. 명령줄은 늘 지금 폴더를 넘기므로 보이는 동작은 그대로다.
  - `walk_table.py` 가 제 손으로 부르는 범위 읽기(`Reader.scope`)는 걸음 보기 한 번에 한 번이다(지금 둘 — 상태 계산 안쪽의 읽기는 그대로 둔다). 출력은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(a8 · a10 · a12.3a · 3b — a11 의 못 박는 행도 여기서 더한다)**

`test_walk_next.sh` 줄 묶음 A 에 더한다 — 주석이 가리키는 라벨의 있는 행 바로 뒤다(걸음마다 `wn` 을 다시 부르지 않고 그 걸음의 있는 `wn` 출력을 본다):

```bash
# 「w1: 첫 줄이 알림이 아니다」 행 뒤
assert_eq "$(line '보낼 인자') · $(tail -n 1 "$T/w.txt" | cut -c1-7)" "--stage design · 보낼 인자: " "w1: 보낼 인자 — 설계 대화는 design · 마지막 줄이다(a8)"
# 「w3: 막는 것은 spec 승인 줄」 행 뒤 — 막혀 있어도 다음 걸음의 값이 나온다(Review Focus 4)
assert_eq "$(line '보낼 인자')" "--stage plan --plan 1" "w3: 막는 것이 있어도 보낼 인자는 다음 걸음의 값이다"
# 「w4: 막는 것 없음」 행 뒤 — 그 값으로 시작 묶음을 부르면 다음 걸음(계획)의 묶음이 나온다(AC26)
assert_eq "$(line '보낼 인자')" "--stage plan --plan 1" "w4: 보낼 인자 — 계획"
assert_eq "$(bundle --job E1 $(line '보낼 인자'))" "0" "w4: 그 값으로 시작 묶음이 0"
assert_contains "$(cat "$T/b.txt")" "쓸 자리: 계획은 기본 자리 대신 ${E1}/plan-1.md 에 쓴다." "w4: 나온 묶음이 계획 걸음의 묶음이다"
# 「w6: 막는 것 없음」 행 뒤 — 걸음 보기가 제 손으로 범위를 읽는 횟수도 잰다(a12.3b)
assert_eq "$(line '보낼 인자')" "--stage implement --plan 1" "w6: 보낼 인자 — 구현"
cat > "$T/scope_spy.py" <<'PY'
import os, sys
sys.path.insert(0, sys.argv[1])
import team_status, walk_table
calls, real = [], team_status.Reader.scope
def spy(self, *a):
    calls.append(os.path.basename(sys._getframe(1).f_code.co_filename))   # 부른 쪽 파일 — 상태 계산 안쪽의 읽기는 세지 않는다
    return real(self, *a)
team_status.Reader.scope = spy
walk_table.next_lines(os.getcwd(), sys.argv[2], "E1")
print(calls.count("walk_table.py"))
PY
assert_eq "$( (cd "$W" && python3 "$T/scope_spy.py" "$S" "$RM") 2>&1)" "1" "a12.3b: 걸음 보기가 제 손으로는 범위를 한 번만 읽는다"
# 「w6b: 다음 걸음은 검수」 행 뒤
assert_eq "$(line '보낼 인자')" "--stage review --plan 1" "w6b: 보낼 인자 — 검수"
# 「w7: 다음 걸음은 머지」 행 뒤 — 담당자를 보내는 걸음이 아니다
assert_eq "$(line '보낼 인자')" "없음 — 머지" "w7: 다음 걸음이 머지면 없음과 그 걸음 이름"
# 「w8: 다음 걸음은 다음 계획」 행 뒤
assert_eq "$(line '보낼 인자')" "--stage plan --plan 2" "w8: 다음 계획의 번호가 실린다"
# 「w11: 막는 것은 흐름 승인 줄」 행 뒤
assert_eq "$(line '보낼 인자')" "--stage implement" "w11: 설계 없는 흐름의 진행은 implement · --plan 이 없다"
```

줄 묶음 C 의 끝(「c2: 설계 없는 흐름의 모두 머지 — 결과 확인 → 없음」 행 뒤)에 더한다 — E1 의 두 브랜치를 실제로 머지한다:

```bash
for br in feature/tm-e1 feature/tm-e1b; do
  g checkout -q -b "$br" main && g commit -q --allow-empty -m "$br 의 일" && push_br "$br" && g checkout -q main && g merge -q --no-ff -m "$br 합침" "$br" && push_main || no "c3: 준비 — $br 머지"
done
assert_eq "$(wn --job E1)" "0" "c3: 0"
assert_eq "$(line 흐름)" "설계 흐름 · 계획 2/2" "c3: 모두 머지된 블록의 흐름 줄은 계획 m/m 이다(AC27)"
assert_eq "$(line '지금 걸음') · $(line '보낼 인자')" "회고 · 없음 — 다음 걸음 없음" "c3: 다음 걸음이 없으면 보낼 인자는 없음"
```

새 줄 묶음을 더한다(줄 묶음 C 뒤):

```bash
# ── 줄 묶음 D — 계획 차례를 건너 머지된 블록(a10) ──
repo_copy "$T0/d" new && ok "D: 팀 레포를 세웠다" || { no "D: 팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; finish; exit 1; }
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); old="- 브랜치: feature/tm-e1, feature/tm-e1b\n"; assert s.count(old) == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "- 브랜치: feature/tm-e1, feature/tm-e1b, feature/tm-e1c\n"))' "$W/$RM" \
  && g add -- "$RM" && g commit -qm "E1 에 셋째 브랜치" && push_main && ok "d1: 준비 — 셋째 브랜치" || no "d1: 준비 — 셋째 브랜치"
for br in feature/tm-e1 feature/tm-e1c; do
  g checkout -q -b "$br" main && g commit -q --allow-empty -m "$br 의 일" && push_br "$br" && g checkout -q main && g merge -q --no-ff -m "$br 합침" "$br" && push_main || no "d1: 준비 — $br 머지"
done
status "$T/s.json" > /dev/null
assert_eq "$(js "$T/s.json" "[bool(s.get('merged')) for b in r['blocks'] if b['id'] == 'E1' for s in b['branch_states']]")" "[True, False, True]" "d1: 전제 — 계획 1 · 3 이 머지되고 계획 2 는 아니다"
assert_eq "$(wn --job E1)" "3" "d1: 차례를 건너 머지된 블록은 3(a10)"
empty_out "d1"
assert_contains "$(cat "$T/w.err")" "계획 차례를 건너 머지됐다 — 계획 1 · 3 은 머지됐는데 계획 2 의 브랜치는 머지되지 않았고 끝도 없다" "d1: 사유가 건너뛴 차례를 말한다"
```

`test_walk_table.py` 끝(`if __name__ == "__main__":` 앞)에 클래스 하나를 더한다(a12.3a):

```python
class NextFolder(unittest.TestCase):   # a12.3a — 받은 폴더가 지금 폴더와 다르면 거절한다
    def test_other_folder_is_refused_before_reading(self):
        with tempfile.TemporaryDirectory() as other:
            with self.assertRaises(W.Usage) as cm:
                W.next_lines(os.path.realpath(other), "docs/x/roadmap.md", "E1")
        self.assertIn("걸음 보기는 지금 폴더에서만 읽는다", str(cm.exception))

```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_walk_next.sh` 뒤 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_walk_table.py`
Expected: `보낼 인자` 행들(빈 값 — w4 의 시작 묶음 왕복 두 행 포함) · a12.3b(2) · d1(rc 0 과 회고) · `NextFolder` 가 실패한다. c3 의 흐름 줄 행(「계획 2/2」 — a11 의 못 박는 행)과 준비 · 전제 행(d1 의 `[True, False, True]`)은 지금도 통과한다 — 실패하면 기대값을 고치지 말고 멈춰 보고한다. c3 의 흐름 줄 행은 변이 하나로 이빨을 본다 — `_block_trace` 의 머지됨 갈래(`if stage == team_status.MERGED:` 바로 아래 줄)의 `merged[-1] + 1 if merged else 1` 을 `1` 로 바꾸면 그 행이 「계획 1/2」 로 붉어진다. 본 뒤 되돌린다(`git checkout HEAD -- plugins/spec-distill/scripts/walk_table.py` 뒤 `git diff HEAD --stat -- plugins/spec-distill/scripts/walk_table.py` 가 비었는지 본다).

- [ ] **Step 3: `walk_table.py` 를 고친다**

Interfaces 대로다. `_block_trace` · `_task_trace` 가 읽은 범위를 돌려주는 값의 끝에 덧붙이고(앞 여섯 — 흐름 · 자리 · n · m · 읽은 끝 · 브랜치들 — 의 차례는 그대로) `next_lines` 가 그것을 다시 쓴다(끝이 없어 읽지 않은 길에서만 `next_lines` 가 읽는다). `보낼 인자:` 의 단계 · 계획 번호는 `막는 것:` 갈래가 이미 세는 값을 한 번 세어 두 줄이 함께 쓴다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 의 두 명령
Expected: `Fail: 0` · 모두 통과. 줄 묶음 S 의 「알림 줄은 표: 줄 앞이다」 와 s1 의 바이트 견줌 행이 그대로 통과한다.

- [ ] **Step 5: 재지 않은 행을 더한다(a12.3c · 3d · 3e — 지금 동작을 못 박는다)**

`test_walk_next.sh` 에 더한다:

```bash
# `empty_out "w13"` 행 뒤 — 사유를 문다(a12.3d)
assert_contains "$(cat "$T/w.err")" "다음 브랜치가 없다 — 걸음을 가를 수 없다" "w13: 사유는 다음 브랜치 없음"
# 「w12b: 흐름 승인 줄의 지남은 꼴 판정 …」 행과 그 다음 줄 뒤(줄 묶음 A — w13 앞)
# w12c · w12d — 설계 없는 흐름의 결과 있음 · 결과 받음(a12.3e)
g checkout -q feature/tm-e2 && put "$TM/jobs/E2/survey.md" "조사 표" && g commit -qm "E2 조사" && E2_CODE="$(g rev-parse HEAD)" \
  && [ "$(sync E2 implement-1.md --role worker --bundle-at "$(g rev-parse origin/main)" --job-at "$E2_CODE")" = "0" ] \
  && g add -- "$TM/jobs/E2/results/implement-1.md" && g commit -qm "E2 결과 파일(도는 중)" && push_br feature/tm-e2 && ok "w12c: 준비 — 도는 중인 결과 파일" || no "w12c: 준비 — $(cat "$T/out.txt")"
assert_eq "$(wn --job E2) · $(line '지금 걸음')" "0 · 진행" "w12c: 결과 파일이 있는 진행 중 — 지금 걸음은 진행"
starts "$(line '다음 걸음')" "결과 확인 — 누가" "w12c: 다음 걸음은 결과 확인"
assert_eq "$(line '보낼 인자')" "없음 — 결과 확인" "w12c: 결과 확인은 담당자를 보내는 걸음이 아니다"
printf '산출물: %s/jobs/E2/survey.md\n' "$TM" >> "$W/$TM/jobs/E2/results/implement-1.md"
[ "$(sync E2 implement-1.md --end "$E2_CODE")" = "0" ] && g add -- "$TM/jobs/E2/results/implement-1.md" && g commit -qm "E2 결과 끝" && push_br feature/tm-e2 || no "w12d: 준비 — 끝 줄 $(cat "$T/out.txt")"
assert_eq "$(rcheck --job E2 --result implement-1.md)" "0" "w12d: 준비 — 결과 대조가 통과한다 $(cat "$T/c.txt")"
assert_eq "$(led record --spec "$TM/jobs/E2/INTENT.md" --line "$(grep '^- 결과 받음 · ' "$T/c.txt")")" "0" "w12d: 준비 — 받음 줄을 적었다"
g add -- "$TM/jobs/E2/INTENT.md" && g commit -qm "받음 줄 — E2" && push_br feature/tm-e2
assert_eq "$(wn --job E2) · $(line '지금 걸음') · $(line '다음 걸음')" "0 · 결과 확인 · 없음" "w12d: 결과 받음 — 결과 확인 → 없음"
```

줄 묶음 B 의 「b10: 흐름 승인 줄이 없으면 방향 확인」 행 뒤에(a12.3e — 머지된 과제. 그 자리의 브랜치는 main 이다):

```bash
g merge -q --no-ff -m "fix-typo 합침" fix/typo && push_main
assert_eq "$(wn --job fix-typo) · $(line '지금 걸음') · $(line '다음 걸음')" "0 · 결과 확인 · 없음" "b11: 머지된 로드맵 밖 과제 — 결과 확인 → 없음 $(cat "$T/w.err")"
```

w12c · w12d 는 w13 앞이다(w13 이 E2 의 브랜치 칸을 고쳐 머지한다) — 그 자리에 두어도 w13 의 행들은 그대로 통과한다.

Run: `bash plugins/spec-distill/tests/test_walk_next.sh`
Expected: `Fail: 0`. 이 행들은 `보낼 인자` 를 무는 w12c 의 한 행만 빼고 Step 3 앞의 코드에서도 통과한다 — 통과하지 않으면 기대값을 고치지 말고 멈춰 보고한다.

a12.3c(변이로 확정): `_pr_open` 의 `if reason: raise Unchecked(…)` 두 줄을 지운 채 `bash plugins/spec-distill/tests/test_walk_next.sh` 를 돌린다. w8b 가 붉어지면 그 갈래는 이미 닿는다 — w8b 에 그 사실을 적은 주석 한 줄만 더하고 되돌린다. 붉어지지 않으면 w8b 에서 PR 캐시 읽기만 실패하는 자리를 만들어(`_pr_open` 이 부르는 `roadmap_status.read_pr_cache` 가 사유를 내는 입력 — 그 함수의 사유 갈래를 읽고 고른다) `assert_contains "$(cat "$T/w.err")" "PR 캐시를 읽지 못했다 — "` 행을 더하고, 같은 변이로 그 행이 붉어지는 것을 본 뒤 되돌린다. 어느 쪽이었는지 커밋 메시지 본문에 한 줄 적는다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/walk_table.py plugins/spec-distill/tests/test_walk_next.sh plugins/spec-distill/tests/test_walk_table.py
git commit -m "feat(spec-distill): 걸음 보기가 보낼 인자를 마지막 줄에 내고 건너 머지된 블록을 검사 불가로 낸다"
```

---

### Task 12: 사람 줄 알림 — 계획 번호 · 읽지 못한 끝의 브랜치 이름 (§3.5 — AC43 첫 · 둘째 문장)

**Files:**
- Modify: `SD/scripts/human_lines.py`(`_other_sessions` · `collect`) · `SD/scripts/team_status.py`(`Reader.job_tips` · `Reader.scope`) · `SD/scripts/conductor_ledger.py`(`collect` 를 부르는 두 자리)
- Test: `SD/tests/test_human_judge.py` · `SD/tests/test_start_bundle.sh`

**Interfaces:**
- Produces:
  - 「기록이 없다」 · 「이력에 없다」 알림에 싣는 줄의 꼴: 계획 승인 줄은 `<종류> <과제> 계획 <n>@<판>`(`Line.plan` — 번호를 읽지 못한 줄은 지금 꼴), 그 밖은 지금처럼 `<종류> <과제>@<판>`.
  - `human_lines.collect(git, team, job: str, tips, names: Optional[dict] = None) -> tuple` — `names` 는 `{커밋: 브랜치 이름}`. 읽지 못한 끝의 알림은 이름을 아는 끝이면 `<브랜치 이름>(<커밋 앞 여덟 자>) 의 결정 기록을 읽지 못했다 — <사유>`, 모르는 끝이면 지금처럼 `<커밋 앞 여덟 자> 의 결정 기록을 읽지 못했다 — <사유>` 다.
  - `team_status.Reader.tip_names: dict` — `job_tips` 가 고른 끝마다 그 브랜치 이름(같은 커밋이면 먼저 나온 이름). `Reader.scope` 와 `conductor_ledger.py` 의 두 호출이 그것(그 자리가 아는 이름)을 `collect` 에 넘긴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_human_judge.py` — `OtherSessions.shown` 을 바꾸고 테스트 하나를 더하고, 있는 단언 하나를 뒤집는다(뒤집기 표):

```python
    def shown(self, raw):   # 알림에 싣는 줄의 꼴 — 계획 승인 줄은 계획 번호와 함께
        line = H.parse(raw)
        plan = " 계획 %d" % line.plan if line.kind == H.KIND_PLAN else ""
        return "%s %s%s@%s" % (line.kind, JOB, plan, line.rev)

    def test_same_version_plan_lines_are_told_apart(self):   # §3.5 — AC43
        both = self.commit_many({TEAM.plan(JOB, 1): "# 계획 1 고침\n", TEAM.plan(JOB, 2): "# 계획 2 고침\n"}, "두 계획을 한 커밋에서")
        one, two = self.approve(both, H.KIND_PLAN, 1), self.approve(both, H.KIND_PLAN, 2)
        rev = H.parse(one).rev
        self.assertEqual(rev, H.parse(two).rev)   # 전제 — 판이 같다
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S, self.at(1800))])
        for raw in (one, two):
            self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, both, (one, two), True, box), raw).verdict, H.PASS, raw)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 2개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb / 계획 검토 E1 계획 1@%s, 계획 검토 E1 계획 2@%s)" % (rev, rev)])
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S, self.at(1800))])   # 하나만 닿으면 하나만 가리킨다(Review Focus 5)
        self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, both, (one, two), True, box), two).verdict, H.PASS)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 1개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb / 계획 검토 E1 계획 2@%s)" % rev])
```

`test_missing_records_are_one_note_per_output` 의 마지막 단언을 `self.assertEqual(self.shown(plan), "계획 검토 E1 계획 1@%s" % self.c2[:8])` 로 바꾼다.

`test_collect_notes_a_tip_git_cannot_read` 끝에 더한다:

```python
        lines, notes = H.collect(self.git, TEAM, JOB, ["deadbeef", b], names={"deadbeef": "feature/x", b: "feature/y"})
        self.assertEqual(len(notes), 1)
        self.assertTrue(notes[0].startswith("feature/x(deadbeef) 의 결정 기록을 읽지 못했다 — "), notes[0])
```

`test_start_bundle.sh` 의 「AC16 · 시작 묶음: 읽지 못한 끝의 알림」 행을 바꾼다(뒤집기 표):

```bash
assert_contains "$(cat "$T/b.txt")" "알림: feature/tm-e1b($(g rev-parse feature/tm-e1b | cut -c1-8)) 의 결정 기록을 읽지 못했다" "AC16 · AC43 · 시작 묶음: 읽지 못한 끝의 알림에 브랜치 이름이 나온다"
```

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_human_judge.py` 뒤 `bash plugins/spec-distill/tests/test_start_bundle.sh`
Expected: 새 테스트(지금은 두 줄이 한 항목으로 접혀 「닿는 승인 줄 1개」) · 바꾼 `shown` 을 쓰는 기록 없음 단언들 · `names` 단언(모르는 인자) · 셸의 바꾼 행이 실패한다.

- [ ] **Step 3: 세 스크립트를 고친다**

Interfaces 대로다. `collect` 의 `names` 는 없어도 되는 인자다 — 있는 호출(`names` 없이)은 지금 글자 그대로다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 의 두 명령 뒤 `bash plugins/spec-distill/tests/test_human_record.sh` 뒤 `bash plugins/spec-distill/tests/test_job_results.sh` 뒤 `bash plugins/spec-distill/tests/test_walk_next.sh`
Expected: 모두 통과 · `Fail: 0`. 「기록이 없어 보지 못했다」 를 무는 셸 행은 머리 구절만 물어 그대로 통과한다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/human_lines.py plugins/spec-distill/scripts/team_status.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/tests/test_human_judge.py plugins/spec-distill/tests/test_start_bundle.sh
git commit -m "fix(spec-distill): 기록 없음 알림이 계획 번호로 줄을 가리키고 읽지 못한 끝의 알림에 브랜치 이름을 싣는다"
```

---

### Task 13: 글을 코드에 맞춘다 — 형식 정본 · 지휘 지시서 · 일꾼 틀과 사본 (c6 · c7 글 · a8 글 · §3.5 셋째 고침 — AC19 · AC23 · AC26 · AC43 셋째 문장)

**Files:**
- Modify: `SD/references/team-files.md` · `SD/references/conducting-team.md` · `SD/templates/team/role-worker.md` · `docs/superpowers/roadmaps/worker/CLAUDE.md`
- Test: `SD/tests/test_team_files.py` · `SD/tests/test_walk_docs.py`

**Interfaces:**
- Consumes: Task 2 – 12 가 정한 줄 · 문구 · 인자 이름 그대로.

- [ ] **Step 1: 뒤집히는 문서 단언을 먼저 고친다**

`test_team_files.py` `Templates`:

```python
    WORKER_PROSE = "- 본 테스트 실패 이름은 결과 파일에 `본 실패: <이름>` 줄로, 쓴 미리 받은 답은 `미리 받은 답: <자리> — <답>` 줄로 「끝」 줄 앞에 적는다."
    WORKER_HEADS = "- 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않게 쓰고(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) 글은 「끝」 줄 앞에 쓴다."
    WORKER_BLOCKED = "- 막히면 막힘 파일을 형식 정본의 꼴로 쓰고 과제 브랜치에 커밋 · push 한다."
```

`test_worker_writes_ac_lines_and_prose` 의 `for line in (self.WORKER_AC, self.WORKER_PROSE):` 를 `for line in (self.WORKER_AC, self.WORKER_PROSE, self.WORKER_HEADS, self.WORKER_BLOCKED):` 로 바꾼다.

`test_walk_docs.py` `ConductingTeam`:

```python
    def test_stage_and_plan_come_from_the_send_line(self):   # a8 — 걸음 보기의 마지막 줄을 쓴다
        self.assertIn("`보낼 인자:`", self.TEAM)
        self.assertNotIn("계획 → plan", self.TEAM)   # 이름에서 짐작하라는 옛 글이 없다(있을 때 잡힌다 — 아래)
        self.assertIn("계획 → plan", self.TEAM + "계획 → plan")
```

(옛 `test_stage_and_plan_come_from_the_next_step_name` 을 이 테스트로 바꾼다 — 지우기가 아니라 그 단언이 지키던 글이 설계로 바뀐 것이다. 뒤집기 표에 적는다.) `test_five_seats_and_the_walk_first` 의 `"본 테스트 실패 이름과 쓴 미리 받은 답이 결과 파일의 글(기계가 읽지 않는 줄)에 있어"` 단언을 ``self.assertIn("`본 실패:`", self.TEAM)`` 으로 바꾼다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_walk_docs.py`
Expected: 바꾼 테스트 셋이 실패한다.

- [ ] **Step 2: 일꾼 틀과 사본을 고친다(같은 커밋 · 바이트 같음)**

`role-worker.md` 의 「- 본 테스트 실패 이름과 쓴 미리 받은 답은 결과 파일에 기계가 읽지 않는 글로 적는다.」 줄을 `WORKER_PROSE` 로 바꾸고 그 뒤에 `WORKER_HEADS` · `WORKER_BLOCKED` 두 줄을 잇는다(`## 할 일` 의 끝). 사본 `docs/superpowers/roadmaps/worker/CLAUDE.md` 를 같은 바이트로 맞춘다(`cp`). 틀 테스트가 금지한 낱말(「알림」 · 「도구 권한」 · 「집행」 · 「이 문서」)을 쓰지 않는다.

- [ ] **Step 3: 지휘 지시서를 고친다**

`conducting-team.md`:
- 「걸음 보기 먼저」 글머리의 「다음 걸음 줄에는 단계 · 계획 번호 칸이 없어 둘은 다음 걸음의 이름에서 정한다 — … 설계 단계 · 설계 없는 흐름이면 `--plan` 을 뺀다(보내는 글 틀의 머리와 같다).」 세 문장을 한 문장으로 바꾼다: 「`--stage` · `--plan` 은 출력의 마지막 줄 `보낼 인자:` 를 그대로 쓴다 — 그 줄이 `없음` 이면 담당자를 보내는 걸음이 아니다.」
- 「team 형식에서는 담당자가 본 테스트 실패 이름과 쓴 미리 받은 답이 결과 파일의 글(기계가 읽지 않는 줄)에 있어 리더가 머지 전 확인에서 그 글을 읽는다.」 를 바꾼다: 「team 형식에서는 담당자가 본 테스트 실패 이름과 쓴 미리 받은 답이 결과 파일의 `본 실패:` · `미리 받은 답:` 줄에 있고 결과 대조가 그 줄을 `알림:` 으로 보인다 — 담당자가 적은 글이고 기계가 확인한 것이 아니다.」

- [ ] **Step 4: 형식 정본을 고친다**

`team-files.md` — 고칠 자리는 구절로 찾는다. 코드가 낸 글자를 그대로 옮긴다:
- 「**기계가 읽는 줄 여섯.**」 → 「**기계가 읽는 줄 여덟.**」 이고 목록의 `산출물:` 줄 뒤에 두 줄: `` `본 실패: <이름>` `` — 담당자가 본 테스트 실패 이름 하나(줄마다 하나) · `` `미리 받은 답: <자리> — <답>` `` — 담당자가 쓴 미리 받은 답. 둘 다 결과 대조가 `알림:` 줄로 그대로 보이고 판정에는 쓰지 않는다. 같은 문서에서 「여섯」 으로 그 목록을 가리키는 다른 자리가 있으면 함께 맞춘다(`grep -n '줄 여섯\|여섯 줄' `).
- 결과 대조의 출력 꼴을 말하는 문단: `브랜치:` 줄 뒤의 세 알림(읽은 줄 첫머리 · 본 실패 · 미리 받은 답)과 이름 · 흐름 거절 사유 둘(Task 3 의 글자).
- 「계획 번호」 문단의 「단계 계산은 흐름과 다른 꼴의 `implement` 결과 파일을 세지 않고 …」 문장과 알림 표의 「세지 않은 결과 파일」 행: `implement` 와 `review` 결과 파일.
- 이어 쓰기 문단: 「「끝」 줄이 있는 파일에 둘을 주면 머리를 고치지 않고 「바뀐 것 없음」 · 종료 코드 0 이다. 있는 파일의 머리 `role` 은 `--role` 을 줘도 고치지 않는다 — 처음 값 그대로다.」 를 Task 7 의 동작(역할이 다르면 거절 · 끝난 파일에 다른 머리 값이면 「머리 인자를 쓰지 않았다」 · 같은 값이면 「바뀐 것 없음」)으로 바꾼다. `job sync` 종료 코드 목록의 「원장의 Task 번호가 task 절 수를 넘는다」 를 거절 목록에서 빼고 「넘는 줄만 빼고 알린다」 를 적는다. 거절 머리가 「결과 파일을 맞추지 않았다」 임을 적는다.
- 시작 묶음의 `review` 문장 「역할 문서 · `쓸 것` · `맞추는 명령` 이 없고 …」 을 「역할 문서가 없고 검수 결과 파일의 `쓸 것` · `맞추는 명령` 과 규칙 · 검수 기준을 싣는다」 로, 「**쓸 것.**」 문단에 implement 묶음의 `쓸 때:` · `막히면:` 두 줄과 「역할이 다른 다시 보내기는 다음 시도 번호」 를 적는다. 브랜치 칸에 그 계획 번째가 없을 때의 멈춤 문구(Task 8)를 적는다.
- 갈라짐 표: 「조상 판정 불가 — 」 머리를 한 행으로 더한다(종료 코드 · 읽지 않음은 갈라짐과 같다).
- 걸음표 꼴의 「절 밖의 줄 · 표 앞뒤의 빈 줄 · 설명 글은 건너뛴다」 뒤에 「절은 다음 제목 줄(어느 깊이든)에서 끝난다」 를, 걸음 보기 출력 꼴에 마지막 줄 `보낼 인자:` 의 세 꼴(Task 11)과 건너 머지의 검사 불가 · 머지된 블록의 「계획 m/m」 을 적는다.
- 표지 세션 이력 문단: 알림에 싣는 줄의 꼴(계획 승인 줄은 계획 번호와 함께). 읽지 못한 끝의 알림 꼴(브랜치 이름과 커밋 앞자리).
- `human-check` 를 말하는 문단: 로드맵 사본이 더한 브랜치도 모은다.
- 「- 막지 못하는 것 — 모델은 사용자의 셸을 쓰므로 아래는 막지 못한다. …」 목록에 한 줄을 더한다(AC43 셋째 문장): 표지를 쥔 세션이 기계 상태 파일의 `## 표지 세션` 절의 줄을 손으로 더하거나 지우는 것 — 표지 세션 이력은 그 절을 그대로 믿는다. 이 줄의 글자를 무는 테스트는 쓰지 않는다(근거는 이 커밋이다).

- [ ] **Step 5: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/tests/test_team_docs.py` 뒤 `bash plugins/spec-distill/tests/test_start_bundle.sh`
Expected: 모두 통과 · `Fail: 0`(시작 묶음은 사본의 역할 문서를 싣는다 — 줄 수를 세는 단언이 일꾼 틀의 두 줄만큼 붉어지면 옮기고 뒤집기 표에 적는다). `SD/tests/evals/` 에서 이 과제가 고친 문서 경로를 찾아(`grep -rn 'conducting-team\|team-files\|role-worker' plugins/spec-distill/tests/evals`) 가리키는 케이스가 있으면 그 기대가 여전히 맞는지 본다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/references/team-files.md plugins/spec-distill/references/conducting-team.md plugins/spec-distill/templates/team/role-worker.md docs/superpowers/roadmaps/worker/CLAUDE.md plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_walk_docs.py
git commit -m "docs(spec-distill): 형식 정본 · 지휘 지시서 · 일꾼 틀을 새 기계 줄 · 보낼 인자 · 고친 알림에 맞춘다"
```

---

### Task 14: 바이트 대조 · 판 · CHANGELOG (AC26 넷째 문장 · AC28)

**Files:**
- Modify: `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`
- 기록(추적 안 됨): `.claude/e4-plan3/bytes/`

- [ ] **Step 1: AC28 — 옛 형식 로드맵의 상태 보고 출력이 앞뒤로 같다**

`.claude/e4-plan3/base-commit` 의 커밋 스크립트를 임시 폴더에 푼다(`git archive <base> plugins/spec-distill/scripts shared | tar -x -C "$TMPDIR/base"` — 링크가 가리키는 `shared/` 도 함께. 복합 명령은 임시 폴더의 스크립트 파일로 돌린다). 이 레포의 옛 형식 로드맵(`git ls-files 'docs/superpowers/roadmaps/*/*.md'` 가운데 머리말에 `type: roadmap` 이 있고 `layout: team` 이 없는 것)마다 옛 스크립트와 지금 스크립트의 `roadmap_status.py <로드맵>` · `roadmap_status.py --json <로드맵>` 출력을 같은 순간에 떠 견준다. 돌린 때에 따라 바뀌는 칸(첫 줄의 `받은 시각: …` · JSON 의 `fetched_at`)만 지우고 무엇을 지웠는지 적는다.
Expected: 모든 `diff` 가 비었다. 차이가 있으면 멈추고 그 차이를 보고한다.

- [ ] **Step 2: AC26 — 걸음 보기의 `보낼 인자:` 앞 줄들이 앞뒤로 같다**

같은 `$TMPDIR/base` 의 옛 `walk_table.py next` 와 지금 것을 같은 팀 레포에서 돌려 견준다. 팀 레포는 `SD/tests/fixtures/team_repo.sh` 를 읽어 들인 임시 스크립트(추적 안 됨)가 `repo_copy` 로 세우고, `test_walk_next.sh` 의 w1(브랜치 없음) · w3(설계가 있고 승인 전) · w6(계획 확인 끝) · w11(설계 없는 흐름) 네 자리까지 그 파일의 준비 줄을 그대로 따라 걷는다. 자리마다 옛 출력 전체와 지금 출력에서 마지막 줄을 뺀 것(`sed '$d'`)을 `cmp` 한다.
Expected: 네 자리 모두 바이트가 같고, 지금 출력의 마지막 줄은 `보낼 인자: ` 로 시작한다.

- [ ] **Step 3: 판과 CHANGELOG**

`git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판에서 minor 를 올린다(patch 0). 이 브랜치의 판이 기본 브랜치와 같은 번호에서 따로 올라가 있지 않은지 `git diff origin/main -- plugins/spec-distill/.claude-plugin/plugin.json` 으로 직접 본다. `gh pr list --state open` 에서 spec-distill 판을 바꾸는 PR 이 같은 번호를 잡았는지 보고 겹치면 마지막 보고에 적는다 — 번호는 바꾸지 않는다(머지 차례는 리더가 정한다). `CHANGELOG.md` 맨 위에 `## [<판>] — <오늘 날짜>` 와 `### Added`(결과 파일의 새 기계 줄 둘과 결과 대조의 알림 · 스위트 대조의 `--result` · 과제 글 틀의 구현 결과 인자 · 시작 묶음의 `쓸 때:` · `막히면:` 줄과 검수 묶음의 `쓸 것` · 걸음 보기의 `보낼 인자:`) · `### Changed`(흐름과 다른 implement 결과 파일 이름 거절 · 넘는 Task 줄만 빼기 · 역할이 다른 이어 쓰기 거절과 다음 시도 번호 · 끝난 파일의 머리 인자 알림 · 건너 머지 검사 불가 · 걸음 보기 다른 폴더 거절 · `human-check` 의 사본 브랜치) · `### Fixed`(조상 판정 불가 머리 · `job sync` 거절 머리 · 하위 제목 아래 표 · 기록 없음 알림의 계획 번호 · 읽지 못한 끝의 브랜치 이름 · 검수 결과 파일 이름 꼴 알림)를 적는다. `test_team_docs.py` 의 `version_problems` 는 다섯 낱말(`--layout team` · `rules_budget` · `handbook_budget` · `job new` · `종료 코드 4`)을 모두 담은 절이 정확히 하나이길 요구한다 — 새 절에 그 다섯을 다 적지 않는다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py` 뒤 `bash shared/tests/test_changelog_integrity.sh`
Expected: 통과.

- [ ] **Step 4: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 판을 올리고 계획 3 의 바뀜을 CHANGELOG 에 적는다"
```

---

### Task 15: 마지막 전체 리뷰 · 수용 기준 보고 · 미룸 · 커버리지 (AC36 · AC37)

**Files:**
- Modify: 설계문서 `## 미룸`(미룸 · 빠짐이 있을 때와 아래 행 정리)
- 기록(추적 안 됨): `.claude/e4-plan3/ac-report.md`

- [ ] **Step 1: 마지막 전체 리뷰**

리뷰 agent(쓰기 도구 없는 역할 · 가장 능력 있는 모델)에게 브랜치 전체(`git diff <base-commit>..HEAD`)와 이 계획 · 설계문서를 주고 다섯을 묻는다. 보내는 글에 Global Constraints 의 공유 잠금 줄을 그대로 싣고, 이 계획이 실은 테스트 코드는 「계획이 준 코드」 라고 밝혀 따로 읽게 한다.
1. 설계문서 `## Acceptance Criteria` 의 이 계획 몫 — AC19 · AC20 · AC21 · AC22 · AC23 · AC24 · AC25 · AC26 · AC27 · AC28 · AC29 · AC43 · AC36 · AC37 — 마다 한 줄씩 `AC19: 구현됨 — <근거(커밋 · 테스트 이름)>` 꼴로 판정(구현됨 · 미룸 · 빠짐 가운데 하나). AC37 은 머지 전 대조가 돌기 전이면 「미룸 — 머지 전 대조에서 잰다」 다.
2. §행 대조의 계획 3 조각(a8 · a9 · a10 · a11 · a12.1a · 1b · a12.2a · 2b · 2c · 2d · a12.3a · 3b · 3c · 3d · 3e · a12.6a – 6d · b1 1a · b6 · b7 · b8 · b10 · b11 · c2d · c6a · c6b · c6c · c7a · c7b)과 §3.5 의 세 고침마다 처분대로 된 근거(AC36). 「테스트」 · 「못 박음」 조각은 그 행의 이름을 댄다 — a11 은 「못 박음」 이고 그 행은 `test_walk_next.sh` 의 「c3: 모두 머지된 블록의 흐름 줄은 계획 m/m 이다(AC27)」 다(코드 고침 없음).
3. 끝에서 끝 흐름: 담당자가 `본 실패:` 줄을 적는다 → 결과 대조가 알림으로 보인다 → `merge_prep.py fill` 이 그 결과 파일을 스위트 대조 명령에 싣는다 → 스위트 대조가 대조에 없는 이름을 알린다. 이 사슬의 이음매(경로가 레포 상대인가 · 어느 커밋에서 읽는가 · 읽지 못했을 때 무엇이 나오는가)에 끊긴 곳이 없는가. 걸음 보기의 `보낼 인자:` 값이 시작 묶음의 인자 규칙(`_plan_rule`)과 모든 걸음에서 맞는가.
4. 더한 알림 줄 · 거절 문구마다 확인한 사실만 담는가(`CLAUDE.md` 원칙) — 특히 「담당자가 적은 글」 임을 밝히는 줄, 「견주지 못했다」 줄, 「경합」 이 어디에도 없는가.
5. `.claude/e4-plan3/flipped-tests.md` 의 줄마다 조각 번호가 그 기대값 변경을 설명하는가 — 조각이 말하지 않은 기대값 변경 · 지우거나 느슨하게 한 단언이 있으면 반려.
리뷰의 AC 판정 줄을 `.claude/e4-plan3/ac-report.md` 에 적는다(git 이 추적하지 않는다).

- [ ] **Step 2: 미룸 표를 맞추고 커버리지를 본다**

설계문서 `## 미룸` 표에서 `test_start_bundle.sh` 「AC15: design 묶음의 역할 문서는 leader 것이다」 행을 지운다(Task 8 이 받았다 — 근거 커밋을 커밋 메시지에 적는다). 미룸 · 빠짐과 리뷰 후속으로 미룬 것이 있으면 같은 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다. `## 결정 기록` 에는 줄을 더하지 않는다. PR 을 만들기 전에:
Run: `python3 <spec-distill 설치본>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md .claude/e4-plan3/ac-report.md --acs "AC19~AC29 · AC43 · AC36 · AC37"`
Expected: 경고가 있으면 사용자에게 그대로 보인다. 전체 스위트는 이 과제가 돌리지 않는다 — 머지 전 대조(리더)가 공유 잠금 아래 한 번 돈다(AC37).

- [ ] **Step 3: 마지막 보고에 적을 것**

- 뒤집기 표(`.claude/e4-plan3/flipped-tests.md`) 전체와 「지우거나 느슨하게 한 단언 없음」(또는 있는 것).
- E4 경로 예약 밖 파일 — 그때의 기본 브랜치 로드맵 E4 블록의 `경로 예약` 줄과 `git diff --name-only <base-commit>..HEAD` 를 견줘 나온 것만(`merge_prep.py` · `merge-prep.md` 는 PR #476 이 머지됐으면 예약 안이다).
- 설계 `## 테스트할 자리` 표에 없는 테스트 파일을 고친 이유 한 줄씩: `test_human_judge.py`(「기록이 없다」 알림의 단위 자리) · `test_team_docs.py`(a12.6d) · `test_repo_defaults.py`(a12.1) · `test_team_files.py`(일꾼 틀의 줄) 처럼 그때 고친 파일마다.
- Task 6 Step 3 에서 확인한 것(근거 글의 머리로 갈래를 고르는 자리 · `TipError` 를 잡는 자리)과 a12.3c 의 변이 결과.
- 열린 PR 과의 겹침(「다시 확인 결과」 의 목록을 그때의 `gh pr list` 로 다시 본 것)과 판 번호 겹침.
