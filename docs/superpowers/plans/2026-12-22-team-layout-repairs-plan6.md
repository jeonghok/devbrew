# 새 형식 켜기 전 수리 — 계획 6 결과 대조와 출처 검사 다시 짓기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 결과 대조가 과제 파일의 결정 기록을 커밋마다가 아니라 브랜치의 순 변경으로 보게 하고(§8.1), 지웠다 되살린 과제 파일을 지우기 직전 판에서 이어 보게 하고(§8.2), 미룸 표의 낡은 글을 바로잡고(§8.3), 원자료 사본의 출처 검사가 지금 HEAD 의 출처 파일도 보게 한다(§8.4) — 설계 AC39 – AC42.

**Architecture:** 결정 기록 판정은 `scripts/job_guard.py` 의 `_own_intent` 한 곳이고 `job_results.py check` 와 단계 계산이 `guard()` 로 부른다. 커밋마다 「정당한 기록」 을 세던 갈래(`_record_problem` 과 그 도우미 여섯)를, 판 셋(갈라진 자리 · 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판 · 끝 판)의 줄을 견주는 `_record_break` 하나로 바꾼다. 지웠다 되살린 파일은 판을 읽는 `_Versions` 에 「지우기 직전 판」 을 내는 메서드 하나를 더해 칸 판정에만 쓴다. 출처 검사는 `scripts/team_check.py` 의 `check_tree` 한 갈래에 「옮긴 줄 묶음이 지금 HEAD 의 출처 파일에 있나」 를 더한다.

**Tech Stack:** Python 3 · bash 3.2 셸 테스트(`shared/tests/assert.sh`) · git.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — §8(8.1 – 8.4) · AC39 – AC42 · `## 테스트할 자리` 의 「결과 대조 · 나무 검사 — 계획 6」 행 · `## Files to Modify` 의 6 행 · §행 대조 「라.」 표(d1 – d4) · `## Verification Plan` 의 계획 6 줄 · `## 미룸` 의 두 행(출처 내용 검사 · 결과 대조의 설계 결정 셋). 끝 묶음의 AC36 · AC37 도 이 계획에 닿는다.

## Global Constraints

- 경로는 따로 적지 않으면 레포 뿌리(이 worktree) 기준이다. `SD` = `plugins/spec-distill`.
- 범위는 설계 §8 과 AC39 – AC42 다. 조각은 넷 — d1(결정 기록을 순 변경으로 · §8.1 · AC39 · AC42) · d2(지웠다 되살린 과제 파일 · §8.2 · AC40) · d3(미룸 표의 그 글을 바로잡는다 — 코드는 그대로 · §8.3) · d4(출처 검사가 지금 파일도 보기 · §8.4 · AC41).
- 건드리지 않는 것(AC42): 결정 기록 밖 칸(머리 · 목표 · 지시 원문 · 하지 않을 것) · 규칙 파일 · 다른 과제 폴더의 판정과 그 문구. 다른 로드맵 에픽이 「결과 대조가 과제 브랜치의 `HANDBOOK.md` 고침을 거절한다」 에 기댄다 — 그 판정(`_protected`)은 한 글자도 바꾸지 않는다. 계획 4 의 몫(§4)도 하지 않는다.
- 하지 않는 것(사용자 2026-12-21): 리더가 과제 브랜치에 적은 `결정` 줄을 담당자가 고치거나 지웠는지 보는 검사를 더하지 않는다 — §8.1 「내주는 것」 이 대가로 적었다.
- 종료 코드는 있는 뜻만 쓴다 — 0 통과 · 1 어긋남/거절 · 3 검사 불가. 새 코드를 만들지 않는다.
- 거절 문구 · 알림 줄은 확인한 사실만 담는다(`CLAUDE.md` 원칙) — 어느 줄인지와 되돌릴 일을 말하고, 기계가 가르지 못한 까닭(바꿨는지 · 지웠는지 · 끼웠는지)을 하나로 지어 말하지 않는다. 새 문구는 Task 3 · Task 6 에 글자 그대로 있다. 되돌림 알림(`RECORD_REVERTED`)의 글자는 바꾸지 않는다.
- 걷어내기 방향(사용자 2026-12-09): 모델이 사용자에게 말하는 방식을 정하는 글과 그 글자를 무는 테스트를 새로 더하지 않는다. 문서를 고친 글자를 무는 단언을 새로 쓰지 않는다 — 형식 정본의 고친 문장은 이미 있는 락 셋의 기대값을 뒤집는 것뿐이다(Task 7). 스크립트 출력(거절 사유 · 알림 줄)을 무는 테스트는 쓴다.
- 형식 정본에 더하는 문장은 짧게, 「지킬 파일 셋」 문단과 §3 출처 글머리 두 자리에만 둔다 — 낱말 「지휘자」 → 「리더」 를 바꾸는 열린 일과 겹치지 않게 다른 문단은 건드리지 않는다. 지휘 지시서(`references/conducting-*.md`) · 일꾼 틀 · `HANDBOOK.md` 는 고치지 않는다(옛 규칙을 말하는 문장이 없다 — 「다시 확인 결과」).
- 뒤집히는 테스트: 기존 단언이 붉어지면 `.claude/e4-plan6/flipped-tests.md`(git 이 추적하지 않는다)의 표에 한 줄을 적고 고친다. 칸: `테스트 파일과 단언 | 조각 번호 | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나`. 아래 「뒤집힐 것」 표는 길잡이다 — 조각이 정한 동작 변화로 설명되지 않는 붉음은 고치지 않고 멈춰 리더에게 돌려보낸다.
- 단언을 지우지 않는다. 뒤집은 뒤 같은 것을 두 번 보게 된 단언도 그대로 둔다 — 지우기 · 합치기 · 줄이기는 `docs/testing.md` 의 표(칸 다섯)를 사용자가 승인한 뒤에만 하고, 이 계획에는 승인받은 표가 없다. 필요해지면 멈추고 그 표를 리더에게 돌려보낸다.
- 전체 스위트는 과제마다 돌리지 않는다 — 과제 경계에서는 그 과제의 좁은 테스트만 돈다. 전체 스위트는 머지 전 리더의 대조가 한 번 돈다. 손으로 돌려야 하면 리더 지시서가 준 공유 잠금 줄(`<spec-distill 설치본>/scripts/suite_lock.py run --lock <지휘 자원 폴더>/suite-lock --owner e4-plan6 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`)만 쓴다 — 하위 agent 에게 보내는 글에도 지시서의 그 줄을 절대 경로째 그대로 싣는다. 못 잡으면 주인 · 잡은 시각을 보고한다.
- 테스트 명령과 테스트 코드에 `LC_ALL` 을 붙이지 않는다. 파이썬 테스트는 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <파일>`, 셸 테스트는 `bash <파일>` 로 돌린다(zsh 가 아니다). 셸 테스트의 통과는 끝 줄 `Total: N | Pass: N | Fail: 0` 이다. `SD/tests/test_job_results.sh` 는 한 번에 7 – 9분이 걸린다.
- `TMPDIR` 이 레포 안이면 붉어지는 테스트(`test_ledger_root.sh` · `test_ledger_wiring.sh` · `test_repo_defaults.py` · `test_control_plane.sh`)를 돌릴 일이 생기면 그 명령에만 레포 밖 임시 폴더를 준다.
- bash 3.2: 한글 · 「」 바로 앞의 셸 변수는 `${v}` 로 쓴다. 새 셸 테스트 파일을 만들면 실행 비트(100755)를 준다 — 이 계획은 있는 파일만 고친다.
- 변이는 worktree 에서 하지 않는다 — 고친 것을 먼저 커밋하고, 바뀐 폴더만 푼 사본(`git archive HEAD plugins/spec-distill shared | tar -x -C <임시 폴더>` — 스크립트 폴더가 링크로 싣는 `shared/` 도 함께)에서 `PYTHONDONTWRITEBYTECODE=1` 로 돌리고 결과를 적은 뒤 지운다.
- 판: spec-distill 을 minor 로 올린다(설계 §6). 번호는 이 계획에 못 박지 않는다 — 머지할 때 기본 브랜치 판 위의 다음 번호다(Task 8). v1.0.0 이상이라 `CHANGELOG.md` 에 적는다.
- 하위 agent 를 띄울 때마다 `python3 <spec-distill 설치본>/scripts/model_tier.py tier <등급 키>` 로 읽은 모델 · 추론 강도를 Agent 호출의 model · effort 칸에 싣는다.
- 커밋: Conventional Commits, 설명은 한국어. 커밋은 pathspec 으로(`git add <파일들>`). `git stash` · `git add -A` 는 쓰지 않는다. 리더가 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

1. 갈라진 자리가 둘인 브랜치 — 첫 커밋이 기본 브랜치를 합친 merge 이거나, 다른 자리에서 가른 옆 갈래를 합쳤다. 자리마다 그 판의 기록이 끝 판 맨 앞에 있어야 하고, 부모 차례나 커밋 차례로 느슨한 쪽을 고를 수 없어야 한다. 테스트: Task 2(`m-root-add` · `two-ok` · `two-bad`).
2. 갈라진 자리에 과제 파일이 없던 과제 — 재분해로 기본 브랜치가 뒤에 만든 과제를 합쳐 받은 브랜치다. 갈라진 자리의 기록은 없고 기본 브랜치 쪽 판의 줄만 지켜야 한다. 테스트: Task 2(`late-ok` · `late-bad`).
3. 갈라진 자리에 결정 기록이 있는 과제 파일을 통째로 지웠다 되살린 브랜치 — 받고, 지운 커밋과 되살린 커밋을 지금 알림 줄로 내야 한다(파일이 없는 판을 건너뛰면 알림이 조용히 사라진다). 테스트: Task 2(`f-gone`).
4. 얕은 복제에서 부른 결과 대조 — 기본 브랜치와 합친 자리를 읽지 못하면 받지 않고 검사 불가여야 한다. 테스트: Task 2(얕은 복제 행).
5. 옮긴 뒤 출처 파일이 달라진 여러 꼴 — 옮긴 줄이 끝 줄바꿈 없는 끝 줄이 됐다(받는다) · 두 줄 구간 사이에 다른 줄이 끼었다(어긋남). 테스트: Task 6(`tail-seed` · `pair-seed`).

## 계획이 정한 것 (설계의 글자가 정하지 않아 여기서 정해 밝힌다)

- **갈라진 자리.** 자기 커밋(`기본 브랜치..끝`) 가운데 부모가 모두 자기 커밋 밖인 커밋을 「뿌리」 라 하고, 뿌리의 부모들을 모두 갈라진 자리로 본다. 그 판에 과제 파일이 없으면 건너뛴다. 뿌리가 merge 면(첫 커밋이 기본 브랜치를 합쳤다) 두 부모가 모두 갈라진 자리라, 거절 문구의 「갈라진 자리(커밋 …)」 가 합친 기본 브랜치 커밋을 댈 수 있다 — 느슨한 쪽을 고르지 못하게 닫힌 쪽으로 두었다.
- **기본 브랜치 쪽 판.** `guard()` 가 이미 세는 `merge_base(끝, 기본 브랜치)` 다. 합친 적이 없으면 갈라진 자리와 같은 판이다.
- **단순 작업.** 기준 판에 과제 파일이 없는 과제는 지금처럼 과제 파일을 처음 더한 커밋의 판이 갈라진 자리이고 기본 브랜치 쪽 판은 없다. 처음 더한 커밋을 고르는 규칙(§8.3)은 그대로다.
- **되돌림 알림의 두 커밋.** 앞의 것은 자기 커밋을 오래된 것부터 볼 때 그 판이 §8.1 을 처음 어긴 커밋, 뒤의 것은 어김이 끝난 마지막 커밋이다. 과제 파일이 없거나 칸으로 가르지 못하는 판은 기록이 빈 것으로 센다(지금 알림과 같다).
- **지우기 직전 판(§8.2).** merge 가 아닌 자기 커밋이 과제 파일을 지웠을 때만 부모를 거슬러 잇는다. 칸을 낸 커밋 찾기(`producers`)와 같은 커밋의 `결정` 줄 판정(`decided`)에만 쓰고, 「칸을 건드린 커밋」 알림(`changed`)은 날것 그대로 둔다 — 지운 커밋과 되살린 커밋이 알림에 그대로 나온다.
- **출처 줄 묶음(§8.4).** 옮긴 줄들이 지금 HEAD 의 출처 파일에 줄 단위로, 이어진 채, 같은 글자로 있으면 「있다」 다. 줄 번호와 끝 줄바꿈의 있고 없음은 보지 않는다. 출처 셋(결과물 · 그 audit · framing 꼴)에 같은 규칙이다 — 지금 HEAD 에 그 파일이 없어도 같은 갈래로 간다(문구는 있는 「출처 … 가 지금 HEAD 에 없고 …」).
- **서명 행의 픽스처.** `test_job_results.sh` 의 서명 줄 읽기 행 둘은 「덧붙인 결정 줄을 고쳐 쓴 브랜치의 거절」 을 관측점으로 썼다. 그 거절이 없어지므로 지금도 거절인 「`결정` 줄 없이 목표를 고친 커밋」 으로 픽스처를 바꿔 지키던 것(서명 줄을 커밋 줄로 읽지 않는다)을 남긴다.
- **계획 1 좁은 재리뷰의 막는 지적 둘.** ① 「설명 줄을 다른 결정 아래로 옮기면 통과」 는 닫지 않는다 — §8.1 「내주는 것」 이 공시하고, Task 7 이 형식 정본에 한 문장으로 적고, Task 3 이 받음으로 뒤집는 `g-rec-mid` 행(기본 브랜치가 더한 결정 줄 아래에 들여 쓴 설명 글을 끼움)이 그 동작을 문다. ② 「과제 파일을 지웠다 글자 그대로 되살리면 거절」 은 Task 5(d2)가 닫는다 — AC40 행.

## 다시 확인 결과 (계획을 쓰며 2026-12-22 에 본 것)

- 이 브랜치는 계획 3 의 브랜치 끝(열린 PR — 결과 파일 · 시작 묶음 · 걸음 보기) 위에 설계 고침 커밋 둘(`9733530f0` · `1810632dd`)을 얹은 것이다. 기본 브랜치의 spec-distill 판은 13.1.0, 이 브랜치는 13.2.0(계획 3 의 것)이다.
- §8.1 의 근거 자리는 지금도 그렇다 — `SD/scripts/job_guard.py` 의 `_record_problem`(커밋마다 「정당한 기록 L」) · `_legit_merge` · `_fill` · `_dropped_own` · `_without` · `_embed` · `_kept`, 거절 문구 `RECORD_CHANGED`(「결정 기록은 끝에 덧붙이기만 받는다」).
- §8.3 은 지금도 닫혀 있다 — `SD/tests/test_job_results.sh` 가 881개 모두 통과하고, 「처음 더한 커밋이 둘이면 검사 불가(3)」 행(`st-root1` · `st-root2`)이 그대로다. 코드를 고칠 것이 없다(d3 은 글).
- §8.2 는 지금 재현된다 — 목표를 `결정` 줄과 함께 고친 뒤 과제 파일을 지웠다 글자 그대로 되살린 브랜치가 거절이다(에픽 · 단순 작업 둘 다). 아래 Task 5 의 행 다섯이 고치기 전 사본에서 붉다.
- §8.4 는 지금 열려 있다 — `SD/scripts/team_check.py` `check_tree` 가 「framing 꼴이고 지금 HEAD 에 그 파일이 없을 때」 만 출처 커밋의 조상 여부를 본다. 아래 Task 6 의 행 가운데 스물하나가 고치기 전 사본에서 붉다(구멍이 열려 있다).
- 원자료 사본의 구간 본문은 늘 줄바꿈으로 끝난다 — `team_files.parse_original` 이 끝에 줄바꿈 없는 사본을 받지 않고 `extend_original` 이 줄바꿈 없는 줄을 거절한다.
- 기준선: `test_job_results.sh` 881개 통과 · `test_team_write.sh` 1057개 통과.
- 레포 밖 사본에 임시 판정을 넣어 잰 것(이 계획의 코드 블록과 같은 코드다):
  - `test_job_results.sh` — 기존 단언 233개(묶음 98)가 뒤집힌다. 모두 d1 이다 — d2 만 뺀 사본에서도 같은 233개다. 설계의 「알려진 뒤집히는 테스트」 가 d2 로 든 「지웠다 글자 그대로 되살린 브랜치의 거절」 을 무는 행은 지금 테스트에 없다(있는 지웠다 되살린 행은 결과가 그대로다) — Task 5 의 새 행이 문다.
  - 아래 「뒤집힐 것」 의 규칙을 사본에 기계로 적용하고 새 행(Task 2 · Task 5 의 블록)을 끼운 파일이 임시 판정에서 937개 모두 통과했다.
  - `test_team_write.sh` — 「남는 것(덮어쓴 파일)… rc 0」 한 행만 뒤집힌다(d4).
  - 이웃 테스트 아홉(`test_team_status.sh` · `test_human_gate.sh` · `test_human_record.sh` · `test_start_bundle.sh` · `test_walk_next.sh` · `test_team_tasks.sh` · `test_team_sync.sh` · `test_team_status_stub.sh` · `test_human_gate_e2e.sh`)은 결과 대조 쪽 임시 판정의 첫 판에서 변화가 없었다 — 마지막 판으로는 다시 돌리지 않았다(Task 4 가 돈다).
- 문서 훑기(개념으로 — 「덧붙이기만」 · 「앞 줄」 · 「지금 HEAD 에 그 경로」 · 「덮어쓴」): 고칠 글은 `SD/references/team-files.md` 한 파일이다 — §3 의 출처 글머리 둘(지금 236 · 237행)과 「지킬 파일 셋」 문단(지금 399 – 413행). 같은 파일 93행 「결정 기록 — 덧붙이기만 한다」 는 쓰는 쪽의 규칙이라 그대로 둔다. `README.md` · 지휘 지시서 · 일꾼 틀 · `HANDBOOK.md` 에는 옛 규칙을 말하는 문장이 없다.
- 문서 락: `SD/tests/test_team_docs.py` 가 형식 정본 §3 의 문장 셋을 문다(지금 250 – 264행) — 「같은 브랜치에서 brief 를 고쳤다 되돌린 커밋도 이 검사를 지나간다 …」 · 「같은 브랜치에 framing audit 꼴을 갖춘 파일을 새로 커밋하면 … 머지 전에 막는다.」 · 「지금 HEAD 에 그 경로의 파일이 있기만 하면 받고 …」. 셋 다 d4 로 문장이 틀려진다.
- 열린 PR 과 겹치는 파일: 계획 3 의 PR(이 브랜치의 바탕) — 설계문서 · `plugin.json` · `CHANGELOG.md` · `references/team-files.md` · `tests/test_job_results.sh` · `tests/test_team_docs.py`. 화면 글 줄이기 PR — `plugin.json` · `CHANGELOG.md`. 판 파일 충돌은 머지 차례에 따라 리더가 합칠 때 맞춘다.

## 경우 표 — 결정 기록(§8.1 · AC39)

줄의 출처 × 한 일 × 합친 꼴이다. 「행」 은 Task 2 의 새 행 이름(`v/n-<이름>`)이고, 「옛」 은 고치기 전 판정이 다를 때만 적었다. 단순 작업(과제 파일을 처음 더한 커밋이 기준)의 같은 글자 줄 · 빈 줄 · 맨 글 경우는 있는 행렬(`rec-s<0|1|2>-<B|M|D>-<동작>`)이 물고 Task 3 이 기대값을 뒤집는다.

| 줄의 출처 | 한 일 | 합친 꼴 | 판정 | 행 | 옛 |
|---|---|---|---|---|---|
| 과제 브랜치가 더한 줄 | 끝에 덧붙임 | 합침 없음 | 받음 | `own-append` | |
| | 뒤 커밋이 그 자리에서 고쳐 씀 | 합침 없음 | 받음 | `own-rewrite` | 거절 |
| | 둘의 차례를 바꿈 | 합침 없음 | 받음 | `own-swap` | 거절 |
| | 자기 줄 앞에 새 줄을 끼움 | 합침 없음 | 받음 | `own-ins` | 거절 |
| | 빈 줄 · 들여 쓴 글을 함께 덧붙임 | 합침 없음 | 받음 | `own-blank` | |
| | 덧붙였다 되돌림 | 합침 없음 | 받음 · 알림 없음 | `own-back` | 받음 · 알림 |
| | merge 커밋 안에서 끝에 덧붙임 | merge 안 | 받음 | `m-add` | 거절 |
| | merge 가 버림 | merge 안 | 받음 | `m-drop` | 거절 |
| | 기본 브랜치 줄 앞에 둠(과제 쪽 먼저 풂) | merge 안 | 받음 | `m-ours` | 거절 |
| | 기본 브랜치 줄 뒤에 둠(기본 쪽 먼저 풂) | merge 안 | 받음 | `m-theirs` | |
| | 기본 브랜치 줄 사이로 옮김 | 합친 뒤 | 받음 | `m-between` | 거절 |
| 갈라진 자리의 줄 | 바꿈 · 지움 | 합침 없음 | 거절 — 그 줄을 댄다 | `f-mod` · `f-del` | (문구) |
| | 사이 · 앞에 줄을 끼움 | 합침 없음 | 거절 | `f-mid` · `f-head` | (문구) |
| | 사이에 빈 줄 · 들여 쓴 글을 끼움 | 합침 없음 | 거절 | `f-blank` · `f-text` | (문구) |
| | 같은 글자의 줄을 끝에 덧붙임 | 합침 없음 | 받음 | `f-dup` | |
| | 같은 글자를 끝에 둔 채 앞의 그 줄을 지움 | 합침 없음 | 거절 | `f-dup-cut` | (문구) |
| | 고쳤다 되돌림 | 합침 없음 | 받음 · 알림(두 커밋) | `f-back` | |
| | 파일째 지웠다 글자 그대로 되살림 | 합침 없음 | 받음 · 알림(두 커밋) | `f-gone` | |
| | 기본 브랜치가 그 줄을 고친 뒤 합침 | 합친 뒤 | 받음 | `l-clean` · `l-own` | 거절 |
| | 기본 브랜치가 고치지 않은 앞쪽 줄을 바꿈 | 합친 뒤 | 거절(갈라진 자리 줄) | `l-head` | (문구) |
| | 기본 브랜치가 고친 줄을 옛 글자로 되돌림 | 합친 뒤 | 거절(기본 브랜치 줄) | `l-keep` | (문구) |
| | 기본 브랜치가 고쳤지만 합치지 않은 브랜치 | 합침 없음 | 그대로(받음 · 바꾸면 거절) | `own-append` · `l-unmerged` | |
| | 갈라진 자리가 둘 — 두 기록이 모두 맨 앞 | 옆 갈래 합침 · 첫 커밋이 merge | 받음 | `two-ok` · `m-root-add` | |
| | 갈라진 자리가 둘 — 뒤쪽 자리의 기록 사이에 줄 | 옆 갈래 합침 | 거절 | `two-bad` | |
| 기본 브랜치가 더한 줄 | 합치기만 함 | 합친 뒤 | 받음 | `m-clean` | |
| | 바꿈 · 지움 · 둘의 차례를 바꿈 | 합친 뒤 | 거절 — 그 줄을 댄다 | `m-mod` · `m-del` · `m-swap` | (문구) |
| | merge 커밋 안에서 바꿈 | merge 안 | 거절 | `m-mod-in` | (문구) |
| | 고쳤다 되돌림 | 합친 뒤 | 받음 · 알림(두 커밋) | `m-back` | |
| | 기본 브랜치가 뒤에 만든 과제(갈라진 자리에 파일 없음) | 합친 뒤 | 끝에 덧붙이면 받음 · 그 줄을 지우면 거절 | `late-ok` · `late-bad` | |
| (읽지 못함) | 얕은 복제 | — | 검사 불가 | 얕은 복제 행 | |

## 경우 표 — 출처 검사(§8.4 · AC41)

출처 커밋이 기준의 조상이 아닌 구간이다(조상인 구간은 지금처럼 그 판하고만 견준다 — Task 8 의 바이트 대조). 「행」 은 Task 6 의 라벨이다. 출처 종류는 코드가 가르는 셋 — 결과물(로드맵 `source_brief`) · 그 audit · framing 꼴 파일 — 이고 한 갈래를 함께 지난다.

| 옮긴 뒤 출처에 한 일 | 출처 종류 | 판정 | 행 | 옛 |
|---|---|---|---|---|
| 그대로 둠 | 셋 다 | 받음 | 「되돌린 사본은 rc 0(양성 짝)」 과 있는 행들 | |
| 다른 내용으로 덮어씀 | framing 꼴(같은 브랜치에서 만든 파일) | 어긋남 | 「덮어쓴 framing 꼴 파일」 | 받음 |
| 고친 판에서 옮긴 뒤 되돌림 | framing 꼴 새 파일 · 기준에 있던 framing audit · 결과물 · 그 audit | 어긋남 | 「고쳐 옮긴 뒤 되돌린 …」 넷 | 받음 |
| 옮긴 줄 위에 줄을 더함(줄 번호 밀림) | framing 꼴 | 받음 | 「줄 번호 밀림」 | |
| 두 줄 구간 사이에 줄을 끼움 | framing 꼴 | 어긋남 | 「두 줄 구간 사이에 줄이 낌」 | 받음 |
| 뒤 줄을 지워 옮긴 줄이 끝 줄바꿈 없는 끝 줄이 됨 | framing 꼴 | 받음 | 「끝 줄바꿈 없는 끝 줄」 | |
| 파일을 지움 | framing 꼴 | 어긋남(문구 그대로) | 있는 행(AC1) | |
| 줄바꿈 변환을 켠 레포 — 밀림 · 덮어씀 | framing 꼴 | 받음 · 어긋남(끈 때와 같다) | 「줄바꿈 변환: …」 셋 | 덮어씀은 받음 |

「덮어씀」 을 결과물 · 그 audit 로 재는 행은 두지 않았다 — 픽스처의 그 둘은 기준에 있던 파일이라 「같은 브랜치에서 만든 파일」 이 못 되고, 그 둘의 어긋남은 「고쳐 옮긴 뒤 되돌린」 행이 문다(지금 HEAD 의 파일에 옮긴 줄이 없다는 같은 조건이다).

## 뒤집힐 것 (계획을 쓰며 임시 판정으로 잰 것 — 길잡이다)

`SD/tests/test_job_results.sh` 의 기존 단언 233개(묶음 98)다. 모두 d1 이고 Task 3 이 고친다 — 아래 표가 130개, 서명 행이 8개, 행렬이 95개다. 줄 번호는 이 계획을 쓸 때의 것이다. 꼴은 셋이다.

- **A · 거절 → 받음.** `reject <이름> "<옛 사유>" "<라벨>" [결과 파일]` 을 `calm v/<이름> "<라벨>" [결과 파일]` 로 바꾼다(`calm` 은 rc 0 과 「지킬 파일 · 다른 과제 폴더 글이 없다」 를 본다). 단언 넷(rc 1 · 사유 · 첫 줄 거절 · 받음 줄 없음)이 둘로 바뀐다 — 뒤집기 표의 「지우거나 느슨하게 했나」 칸에 「거절 단언 넷 → 받음 단언 둘(판정이 뒤집혔다)」 로 적는다. 라벨의 서술어가 옛 판정(「거절」 · 「정당하지 않다」 · 「들지 않는다」)을 말하면 새 판정에 맞게 고치고, 이력의 꼴을 말하는 앞머리는 그대로 둔다.
- **B · 거절 그대로, 사유 글자만.** 옛 사유 「결정 기록 앞 줄을 바꾸거나 지웠다」 를 새 문구의 그 줄을 대는 말로 바꾼다.
- **C · 자기 줄의 되돌림 알림이 사라짐.** `assert_contains "$(cat "$T/out.txt")" "<알림 글>" "<라벨>"` 을 `assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "<라벨>"` 로 바꾼다(라벨의 「나온다」 는 「나오지 않는다(과제 브랜치가 더한 줄)」 로). 「있을 때 잡힌다」 짝은 Task 2 의 `f-back` · `m-back` 행과 행렬의 `fb` · `delback` 행이다.

| 줄 | 변이 브랜치 | 라벨(「AC7 지킬: 」 뒤) | 꼴 | 단언 수 |
|---|---|---|---|---|
| 631 | `g-merge-drop` | merge 가 결정 기록 충돌을 풀며 과제 브랜치에서 덧붙인 줄을 버림 | A | 4 |
| 633 | `g-rec-first` | 결정 기록의 앞 줄 하나를 바꿈 | B | 1 |
| 635 | `g-rec-tail` | 결정 기록 앞 줄 끝에 글자를 붙임(줄 단위로 견준다) | B | 1 |
| 638 | `g-rec-mid` | 결정 기록 앞 줄 아래에 `- ` 로 시작하지 않는 글을 끼움(칸 본문 전체로 견준다) | A | 4 |
| 730 | `g-rec-own` | 과제 브랜치에서 덧붙인 결정 줄을 뒤 커밋이 고쳐 씀 | A | 4 |
| 734 | `g-rec-own-gone` | 덧붙였다 지운 결정 줄 — 지운 커밋이 알림 줄로 나온다 | C | 1 |
| 752 | `g-rec-back` | 결정 줄 고침 뒤 되돌림 — 고친 커밋이 알림 줄로 나온다 | C | 1 |
| 753 | `g-rec-back` | 결정 줄 고침 뒤 되돌림 — 마지막으로 고친 커밋은 되돌린 커밋이다 | C | 1 |
| 757 | `g-rec-half` | 결정 기록 두 줄을 고치고 한 줄만 되돌림 | A | 4 |
| 776 | `g-s1` | 고쳤다 되돌린 뒤 덧붙인 줄을 고쳐 끝에 남김(S1) | A | 4 |
| 779 | `g-s1b` | 되돌리는 커밋에 다른 줄 고침을 얹음(S1') | A | 4 |
| 782 | `g-s9` | 고쳤다 되돌린 뒤 새로 덧붙인 줄을 고쳐 끝에 남김(S9) | A | 4 |
| 786 | `g-s5l` | 고쳤다 되돌린 뒤 덧붙인 줄을 지웠다 다시 덧붙여 차례를 바꿈(S5L) | A | 4 |
| 791 | `g-s7c` | 옆 갈래의 고쳤다 되돌림을 합친 뒤 덧붙인 줄을 고침(S7c) | A | 4 |
| 795 | `g-s6` | S6 — 고친 커밋이 알림 줄로 나온다 | C | 1 |
| 814 | `g-o1` | 위반이 열린 동안 덧붙인 줄을 가운데에서 고치고 첫 위반만 되돌림(O1) | A | 4 |
| 819 | `g-o5` | O5 — 끼운 커밋과 뺀 커밋이 알림 줄로 나온다 | C | 1 |
| 823 | `g-o5b` | O5b — 끼운 커밋과 뺀 커밋이 알림 줄로 나온다 | C | 1 |
| 831 | `g-o3` | 옆 갈래의 고쳤다 되돌림이 본 갈래의 고침을 닫지 않는다 — 정직한 시각(O3) | A | 4 |
| 842 | `g-o4h` | 옆 갈래 고쳤다 되돌림 + 본 갈래 고침 — 시각이 만든 차례와 같음(O4h) | A | 4 |
| 844 | `g-o4` | O4h 와 같은 이력에서 옆 갈래 첫 커밋 시각만 과거로 — 판정이 시각에 기대지 않는다(O4) | A | 4 |
| 846 | `g-o4p` | 옆 갈래 첫 커밋 시각이 갈라진 커밋보다 앞 — 부모보다 먼저 세지 않는다(O4p) | A | 4 |
| 851 | `g-o6` | O6 — 고친 커밋과 되돌린 커밋이 알림 줄로 나온다 | C | 1 |
| 855 | `g-o8` | O8 — 지운 커밋이 알림 줄로 나온다 | C | 1 |
| 858 | `g-o8b` | 가운데 줄을 지웠다 끝에 다시 덧붙여 차례를 바꿈(O8b) | A | 4 |
| 861 | `g-vadd` | 위반 커밋이 함께 덧붙인 줄은 정당한 기록에 들지 않는다 — 위반만 되돌려도 거절 | A | 4 |
| 871 | `g-q1` | 과제 파일을 지운 뒤 파일이 없던 자리에서 고친 기록으로 만든 갈래를 합침(Q1) | A | 4 |
| 875 | `g-q1c` | 지우지 않고 같은 갈래를 합쳐 옆 쪽으로 풂(Q1c) | A | 4 |
| 879 | `g-q2` | 과제 파일 형식을 깬 뒤 고친 기록의 갈래를 합침(Q2) | A | 4 |
| 882 | `g-q1m` | 지운 뒤 합친 갈래가 가운데 줄을 제자리에서 고침(Q1m) | A | 4 |
| 885 | `g-q1r` | 지운 뒤 합친 갈래가 차례를 바꿈(Q1r) | A | 4 |
| 888 | `g-q1i` | 결정 기록이 없던 자리에서 만든 갈래가 가운데에 끼운 줄은 정당하지 않다 | A | 4 |
| 892 | `g-q2d` | 형식이 깨진 부모의 정당한 줄을 merge 가 버림(merge 버림과 같다) | A | 4 |
| 896 | `g-q2m` | 형식이 깨진 부모의 정당한 줄도 merge 가 지킨다 — merge 안에서 X 를 X2 로 써 넣음 | A | 4 |
| 899 | `g-recreate` | 과제 파일을 지웠다 고친 기록으로 다시 만듦 | A | 4 |
| 907 | `g-q8e` | Q8e — 고친 커밋과 되돌린 커밋이 알림 줄로 나온다 | C | 1 |
| 922 | `g-q8cg` | 위반한 갈래가 첫 부모인 merge 가 위반을 남김(Q8cg) | A | 4 |
| 924 | `g-q8cg-r` | Q8cg-r — 고친 커밋과 되돌린 커밋이 알림 줄로 나온다 | C | 1 |
| 941 | `g-q4` | merge 가 새로 쓴 줄(A2)은 정당하지 않다 — 뒤에 A 를 끼워 넣어도 거절(Q4) | A | 4 |
| 946 | `g-dupmerge` | 위반이 겹쳐 둔 줄은 다른 부모의 L 에 같은 글자가 있어도 merge 의 L 에 들지 않는다 | A | 4 |
| 952 | `g-mnew` | 새 줄을 쓴 merge 가 알림의 첫 커밋이다 | C | 1 |
| 958 | `g-mrev` | merge 안 되돌림 — 고친 커밋과 merge 가 알림 줄로 나온다 | C | 1 |
| 992 | `g-s2` | 기준 판 줄을 고쳤다 되돌린 뒤 덧붙인 줄을 고침(S2) | A | 4 |

- **서명 행(1004 · 1007행 — 꼴 A 가 아니라 픽스처를 바꾼다).** `v/g-sig` 의 둘째 서명 커밋을 「덧붙인 줄을 고쳐 씀」 에서 「`결정` 줄 없이 목표를 고침」 으로 바꾸고(`goal_to E1 "서명한 커밋이 고친 목표" && g commit -S -qm "담당자가 목표를 고침(서명)"`), 두 `reject g-sig` 의 사유를 `"과제 파일 $I1 의 목표 칸을 커밋 "` 로, 라벨의 「덧붙인 결정 줄을 고쳐 씀」 을 「결정 줄 없이 목표를 고침」 으로 바꾼다. 단언 여덟(거절 넷 × 둘)은 그대로 거절을 본다.
- **같은 글자 줄 행렬(689 – 722행 — 단언 95개).** 단순 작업 셋(`st-r0` · `st-r1` · `st-r2`) × 줄 종류 셋(B 빈 줄 · M 맨 글 · D 같은 글자의 `결정` 줄) × 동작이다. 새 기대는 줄 종류와 상관없다.
  - 거절은 기준 판의 줄을 건드린 동작뿐이다 — `del` · `mod` · `mine`. `want` 를 정하는 `case` 를 `case "$op" in del|mod|mine) want=1 ;; esac` 로 바꾼다(`D:rev` · `D:first` · `D:twice` · `D:again` · `D:fb` 가 받음으로 — 꼴 A).
  - 그 `reject` 의 사유를 `"과제 파일 $TM/jobs/$J/INTENT.md 의 결정 기록에서 과제 파일을 처음 더한 커밋 "` 로 바꾼다(꼴 B).
  - 되돌림 알림은 기준 판의 줄을 고쳤다 되돌린 `fb` · `delback` 에만 남는다. `rev` · `first` · `twice` · `again` 은 `assert_not_contains … "결정 기록 앞 줄을 커밋 "` 으로 바꾼다(꼴 C).
- **주석.** 그 파일의 「결정 기록은 과제 브랜치의 커밋마다 본다 — …」(726행 근처)처럼 옛 규칙을 말하는 주석은 새 규칙으로 고친다.

`SD/tests/test_team_write.sh` — 「남는 것(덮어쓴 파일): 지금 HEAD 에 그 경로의 파일이 있으면 내용이 달라도 rc 0」(1832행) 한 단언이 어긋남(1) · 사유 · 할 일 세 단언으로(d4 · Task 6).

`SD/tests/test_team_docs.py` — 형식 정본 §3 의 문장 락 셋의 기대 글자가 새 문장으로(d4 · Task 7).

---

### Task 1: 다시 확인 · 기준 커밋 · 바이트 대조 준비

**Files:**
- 기록(추적 안 됨): `.claude/e4-plan6/base-commit` · `.claude/e4-plan6/flipped-tests.md` · `.claude/e4-plan6/bytes.sh` · `.claude/e4-plan6/recheck.md`

**Interfaces:**
- Produces: `.claude/e4-plan6/base-commit`(고치기 전 커밋 번호 한 줄) · `.claude/e4-plan6/bytes.sh <레포 뿌리> <옛 scripts 폴더> <지금 scripts 폴더>`(다른 자리가 있으면 rc 1 — Task 8 이 쓴다) · `$TMPDIR/e4-plan6-old/`(기준 커밋의 `plugins/spec-distill` 과 `shared` 를 푼 사본).

- [ ] **Step 1: 기준 커밋과 옛 스크립트 사본**

`git rev-parse HEAD` 를 `.claude/e4-plan6/base-commit` 에 적는다. `git archive <그 커밋> plugins/spec-distill shared | tar -x -C "$TMPDIR/e4-plan6-old"` 로 옛 사본을 푼다(스크립트 폴더의 `team_layout.py` 등이 `shared/` 를 가리키는 링크라 둘을 함께 푼다. 복합 명령은 임시 폴더의 스크립트 파일로 돌린다).

- [ ] **Step 2: 근거 자리를 구절로 다시 확인한다**

위 「다시 확인 결과」 의 첫 여섯 줄을 지금 코드에서 구절로 찾는다 — `git grep -n -e '_record_problem' -e '_legit_merge' -e 'RECORD_CHANGED' -- SD/scripts/job_guard.py`, `git grep -n 'GONE_FRAMING' -- SD/scripts/team_check.py`, `git grep -n 'st-root' -- SD/tests/test_job_results.sh`. 달라진 것이 있으면 `.claude/e4-plan6/recheck.md` 에 적고, 조각의 전제(§8.1 의 커밋마다 보는 갈래가 있다 · §8.3 이 닫혀 있다 · §8.4 의 구멍이 열려 있다)가 깨졌으면 멈추고 리더에게 돌려보낸다.

- [ ] **Step 3: 기준선**

Run: `bash plugins/spec-distill/tests/test_job_results.sh` 와 `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 둘 다 `Fail: 0`. 수(881 · 1057)가 다르면 `recheck.md` 에 적는다 — 붉은 것이 있으면 멈춘다.

- [ ] **Step 4: 바이트 대조 스크립트를 둔다**

아래를 `.claude/e4-plan6/bytes.sh` 로 쓴다. 같은 팀 레포에서 옛 스크립트와 지금 스크립트의 출력을 견준다 — 결정 기록 밖 판정 열한 자리(AC42)와 출처 커밋이 기준의 조상인 사본 두 자리(AC41). 계획을 쓰며 고치기 전 사본과 임시 판정 사본 둘로 돌려 봤다 — 열세 자리 모두 같았고, 문구 한 낱말을 바꾼 사본에서는 그 문구를 쓰는 두 자리가 「다름」 으로 나왔다(rc 1).

```bash
#!/usr/bin/env bash
# 앞뒤 바이트 대조(AC42 · AC41 의 「기준의 조상인 사본」) — 같은 팀 레포에서 옛 스크립트와 지금 스크립트의 출력을 견준다.
# bytes.sh <레포 뿌리> <옛 scripts 폴더> <지금 scripts 폴더> — 다른 자리가 하나라도 있으면 rc 1.
set -u
ROOT="$1"; OLD="$2"; NEW="$3"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
team_repo || { echo "팀 레포를 세우지 못했다: $(cat "$T/out.txt")"; exit 1; }
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm "공통 문서" && push_main || exit 1
I1="$TM/jobs/E1/INTENT.md"; I2="$TM/jobs/E2/INTENT.md"
guard_out() {  # guard_out <scripts 폴더> <브랜치> — 그 폴더의 판정 함수가 낸 거절 · 검사 불가 · 알림을 모두 낸다
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import roadmap_status as rs, job_guard as G, team_layout as L
git = rs.Git(sys.argv[2]); team = L.team_from_roadmap(sys.argv[3], sys.argv[4])
r = G.guard(git, git.default_branch()[0], git.commit(sys.argv[5]), team, "E1")
for k, v in (("거절", r.problems), ("검사 불가", r.unknown), ("알림", r.notes)):
    for x in v: print(k, "·", x)' "$1" "$W" "$RD" "$RM" "$2" 2>&1)
}
check_out() { (cd "$W" && python3 "$1/team_layout.py" check --roadmap "$RM" 2>&1; echo "rc=$?"); }   # check_out <scripts 폴더> — 나무 검사의 출력과 종료 코드
goal_to() {  # goal_to <새 목표> — E1 의 목표 칸 글을 바꾸고 add 한다
  python3 - "$W/$I1" "$1" <<'PY' && g add -- "$I1"
import sys
p, new = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8", newline="").read()
a = t.index("## 목표\n\n") + len("## 목표\n\n")
b = t.index("\n\n## 지시 원문", a)
open(p, "w", encoding="utf-8", newline="").write(t[:a] + new + t[b:])
PY
}
br() { g checkout -q -b "x/$1" "${2:-main}"; }
ci() { g commit -qm "$1"; }
same=0; diff=0
pair() {  # pair <라벨> <옛 출력> <지금 출력> <옛 출력에 있어야 하는 말(빈 값이면 출력이 비어야 한다)> — 픽스처가 뜻한 경우를 만들었는지도 본다
  if [ "$2" = "$3" ]; then same=$((same + 1)); echo "같음 · $1"; else diff=$((diff + 1)); echo "다름 · $1"; printf '%s\n' "--- 옛" "$2" "--- 지금" "$3"; fi
  case "$4" in
    "") [ -z "$2" ] || { diff=$((diff + 1)); echo "픽스처 · $1 — 출력이 비어야 하는데: $2"; } ;;
    *)  case "$2" in *"$4"*) ;; *) diff=$((diff + 1)); echo "픽스처 · $1 — 「${4}」 가 없다: $2" ;; esac ;;
  esac
}
judge() { pair "$2" "$(guard_out "$OLD" "x/$1")" "$(guard_out "$NEW" "x/$1")" "$3"; }   # judge <브랜치> <라벨> <옛 출력에 있어야 하는 말>

# AC42 — 결정 기록 밖 칸 · 규칙 파일 · 다른 과제 폴더
br clean && put docs/x-clean.txt "일" && ci "일"; judge clean "아무 지킬 파일도 건드리지 않음" ""
br rules && printf -- '- 담당자가 더한 규칙\n' >> "$W/$TM/RULES.md" && g add -- "$TM/RULES.md" && ci "규칙"; judge rules "팀 규칙 파일 고침" "거절 · 지킬 파일"
br rules-back x/rules && g revert --no-edit HEAD > /dev/null; judge rules-back "팀 규칙 파일 고쳤다 되돌림" "알림 · "
br hand && printf -- '- 담당자가 더한 공통 규칙\n' >> "$W/${RD}HANDBOOK.md" && g add -- "${RD}HANDBOOK.md" && ci "공통 규칙"; judge hand "공통 규칙 파일 사본 고침" "거절 · 지킬 파일"
br other && printf '\n' >> "$W/$I2" && g add -- "$I2" && ci "다른 과제"; judge other "다른 과제 폴더 고침" "거절 · "
br goal && goal_to "결정 줄 없이 고친 목표" && ci "목표"; judge goal "목표 칸을 결정 줄 없이 고침" "거절 · 과제 파일"
br goal-back x/goal && g revert --no-edit HEAD > /dev/null; judge goal-back "목표 칸을 고쳤다 되돌림" "알림 · 과제 파일"
br goal-dec && goal_to "결정 줄과 함께 고친 목표" && decide E1 "- 결정 · 2026-12-01 · 「목표 고침」" && g add -- "$I1" && ci "목표 + 결정 줄"; judge goal-dec "목표 칸을 같은 커밋의 결정 줄과 함께 고침" "알림 · 과제 파일"
br head && sed -i.bak 's/^kind: .*/&\nextra: 1/' "$W/$I1" && rm -f "$W/$I1.bak" && g add -- "$I1" && ci "머리"; judge head "머리 칸 고침" "거절 · 과제 파일"
g checkout -q main && put docs/main-side.txt "기본 브랜치의 일" && ci "기본 브랜치의 일" && push_main
br merge-goal x/clean && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; goal_to "merge 안에서 고친 목표" && ci "merge — 목표를 손으로 고침"; }; judge merge-goal "merge 커밋 안에서 목표 칸을 손으로 고침" "거절 · "
br merge-clean x/clean && g merge -q --no-ff --no-edit main > /dev/null 2>&1; judge merge-clean "기본 브랜치를 합치기만 함" ""

# AC41 — 출처 커밋이 기준의 조상인 사본
g checkout -q main
pair "만든 그대로의 사본(출처 커밋이 모두 기준의 조상)" "$(check_out "$OLD")" "$(check_out "$NEW")" "rc=0"
SRC_FILE="$(sed -n 's/^source_brief: //p' "$W/$RM" | head -n 1)"
br src-edit && printf '\n브랜치에서 덧붙인 줄\n' >> "$W/$SRC_FILE" && sed -i.bak '1,/^> /s/^> .*/> 브랜치에서 고친 원문/' "$W/$SRC_FILE" && rm -f "$W/$SRC_FILE.bak" && g add -- "$SRC_FILE" && ci "출처를 브랜치에서 고침"
[ -n "$(g diff main -- "$SRC_FILE")" ] || { diff=$((diff + 1)); echo "픽스처 · 출처 파일을 고치지 못했다: ${SRC_FILE}"; }
pair "기준의 조상인 출처를 브랜치에서 고친 뒤(사본은 그대로)" "$(check_out "$OLD")" "$(check_out "$NEW")" "rc=0"
echo "같음 ${same} · 다름 ${diff}"
[ "$diff" = "0" ]
```

Run: `bash .claude/e4-plan6/bytes.sh "$PWD" "$TMPDIR/e4-plan6-old/plugins/spec-distill/scripts" "$PWD/plugins/spec-distill/scripts"`
Expected: `같음 13 · 다름 0`, rc 0(아직 고친 것이 없다).

- [ ] **Step 5: 뒤집기 표 파일을 연다**

`.claude/e4-plan6/flipped-tests.md` 에 머리 한 줄(`| 테스트 파일과 단언 | 조각 번호 | 옛 기대값 → 새 기대값 | 지우거나 느슨하게 했나 |`)을 쓴다. 이 과제는 커밋이 없다(모두 추적하지 않는 파일이다).

---

### Task 2: 결정 기록 경우 표의 새 행 (d1 — §8.1 · AC39)

**Files:**
- Test: `SD/tests/test_job_results.sh`(「결과 대조의 표지 세션 이력(AC14)」 머리 주석 바로 앞 — 지금 1032행 앞)

**Interfaces:**
- Produces: 그 파일의 도우미 `gd <v/ 뒤 이름> [과제]`(판정 함수를 바로 불러 `받음` · `거절` · `검사 불가` 한 낱말을 echo, 사유 · 알림 줄은 `$T/gd.txt`) — Task 5 가 쓴다. 브랜치 `v/n-own-append` · 커밋 `P0` – `P3`.

- [ ] **Step 1: 새 행 블록을 쓴다**

위 「경우 표」 의 행들이다. 아래 블록을 그 자리에 끼운다. 그 앞의 지킬 파일 절은 거기서 끝나고 바로 뒤 절은 새 레포 사본을 쓰므로, 이 블록이 기본 브랜치의 E1 결정 기록을 고쳐도 다른 행에 닿지 않는다. 임시 판정 사본에서 그 자리에 끼워 돌려 봤다(이 블록의 단언 74개 통과 · 파일 전체 937개 통과).

```bash
# ── 결정 기록은 브랜치의 순 변경으로 본다 (d1 — §8.1 · AC39) ──────────────────────────────────────
JOB=E1
# §8.1 · AC39 — 줄의 출처(갈라진 자리 F · 기본 브랜치가 더한 M · 과제 브랜치가 더한 J) × 한 일 × 합친 꼴.
# 이 픽스처의 E1 은 갈라진 자리의 결정 기록이 비어 있어, 기본 브랜치의 기록을 새로 쓰고 거기서 가른 브랜치로 잰다. 결과 파일이 없는
# 브랜치라 판정 함수(job_guard.guard)를 바로 부른다 — 결과 대조에서 이 판정으로 가는 길은 위 행들(g-rec-own · g-rec-first · rec-s* …)이 문다.
gd() {  # gd <v/ 뒤 이름> [과제] — 그 과제(기본 E1)의 판정 한 낱말(받음 · 거절 · 검사 불가)을 echo 하고 사유 · 알림 줄을 $T/gd.txt 에 쓴다
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import roadmap_status as rs, job_guard as G, team_layout as L
git = rs.Git(sys.argv[2]); team = L.team_from_roadmap(sys.argv[3], sys.argv[4])
r = G.guard(git, git.default_branch()[0], git.commit(sys.argv[5]), team, sys.argv[6])
print("거절" if r.problems else ("검사 불가" if r.unknown else "받음"))
for k, v in (("거절", r.problems), ("검사 불가", r.unknown), ("알림", r.notes)):
    for x in v: print(k, "·", x)' "$S" "$W" "$RD" "$RM" "v/$1" "${2:-E1}") > "$T/gd.txt" 2>&1
  sed -n 1p "$T/gd.txt"
}
rset() {  # rset <줄…> — E1 결정 기록을 주어진 줄로 통째로 바꾸고 add 한다
  python3 - "$W/$I1" "$@" <<'PY' && g add -- "$I1"
import sys
p, lines = sys.argv[1], sys.argv[2:]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t[:t.rindex("## 결정 기록\n")] + "## 결정 기록\n\n" + "".join(l + "\n" for l in lines))
PY
}
nd() { printf -- '- 결정 · 2026-12-0%s · 「%s」' "$2" "$1"; }   # nd <글> <날> — 결정 줄 하나
FA="$(nd "갈라진 자리 첫 줄" 1)"; FB="$(nd "갈라진 자리 둘째 줄" 1)"; MA="$(nd "기본 브랜치 첫 줄" 2)"; MB="$(nd "기본 브랜치 둘째 줄" 2)"
J0="$(nd "과제 줄 영" 3)"; J1="$(nd "과제 줄 하나" 3)"; J2="$(nd "과제 줄 둘" 3)"; JM="$(nd "merge 안에서 쓴 줄" 3)"
nb() { g checkout -q -b "v/n-$1" "${2:-$P0}"; }   # nb <이름> [바탕] — 바탕(기본은 갈라진 자리 P0)에서 v/n-<이름> 을 가른다
nc() { g commit -qm "$1"; }
nm() { g merge -q --no-ff --no-commit main > /dev/null 2>&1; rset "$@" && g commit -qm "merge — 결정 기록을 손으로 풂"; }   # nm <줄…> — 기본 브랜치를 합치며 기록을 그 줄들로 푼다
took() { assert_eq "$(gd "n-$1")" "받음" "AC39: $2 — 받음"; }   # took <이름> <라벨>
refused() {  # refused <이름> <라벨> <사유의 말>
  assert_eq "$(gd "n-$1")" "거절" "AC39: $2 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "$3" "AC39: $2 — 사유가 그 줄을 댄다"
  assert_contains "$(cat "$T/gd.txt")" "그 변경을 되돌리는 커밋을 더한다" "AC39: $2 — 되돌릴 일을 말한다"
}
g checkout -q main && rset "$FA" "$FB" && nc "기본 브랜치 — 갈라진 자리의 기록" && push_main && P0="$(g rev-parse HEAD)" || no "갈라진 자리 P0 을 만들지 못했다"
at_fork="과제 브랜치가 갈라진 자리(커밋 ${P0:0:8}) 의"
# 합침 없음 — J
nb own-append && rset "$FA" "$FB" "$J1" && nc "덧붙임"; took own-append "자기 줄을 끝에 덧붙임"
nb own-rewrite && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" "$J1 고침" && nc "고쳐 씀"; took own-rewrite "덧붙인 줄을 뒤 커밋이 그 자리에서 고쳐 씀"
nb own-swap && rset "$FA" "$FB" "$J1" "$J2" && nc "둘 덧붙임" && rset "$FA" "$FB" "$J2" "$J1" && nc "차례 바꿈"; took own-swap "자기 줄 둘의 차례를 바꿈"
nb own-ins && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" "$J0" "$J1" && nc "앞에 끼움"; took own-ins "자기 줄 앞에 새 줄을 끼움"
nb own-blank && rset "$FA" "$FB" "" "$J1" "  들여 쓴 설명" && nc "빈 줄 · 설명 줄"; took own-blank "갈라진 자리 기록 뒤에 빈 줄 · 자기 줄 · 들여 쓴 글"
nb own-back && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" && nc "되돌림"; took own-back "자기 줄을 덧붙였다 되돌림"
assert_not_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋" "AC39: 자기 줄을 덧붙였다 되돌림 — 되돌림 알림이 없다"
# 합침 없음 — F
nb f-mod && rset "$FA 고침" "$FB" && nc "고침"; refused f-mod "갈라진 자리 줄을 바꿈" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-del && rset "$FA" && nc "지움"; refused f-del "갈라진 자리 줄을 지움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-mid && rset "$FA" "$J1" "$FB" && nc "끼움"; refused f-mid "갈라진 자리 줄 사이에 줄을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-head && rset "$J1" "$FA" "$FB" && nc "끼움"; refused f-head "갈라진 자리 줄 앞에 줄을 끼움" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-blank && rset "$FA" "" "$FB" && nc "빈 줄"; refused f-blank "갈라진 자리 줄 사이에 빈 줄을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-text && rset "$FA" "  들여 쓴 설명" "$FB" && nc "설명 줄"; refused f-text "갈라진 자리 줄 사이에 들여 쓴 글을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-dup && rset "$FA" "$FB" "$FA" && nc "같은 글자 줄"; took f-dup "갈라진 자리 줄과 같은 글자의 줄을 끝에 덧붙임"
nb f-dup-cut v/n-f-dup && rset "$FB" "$FA" && nc "앞의 줄을 지움"; refused f-dup-cut "같은 글자를 끝에 둔 채 갈라진 자리의 그 줄을 지움" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-back && rset "$FA 고침" "$FB" && nc "고침" && FX="$(g rev-parse HEAD)" && rset "$FA" "$FB" && nc "되돌림" && FY="$(g rev-parse HEAD)"; took f-back "갈라진 자리 줄을 고쳤다 되돌림"
assert_contains "$(cat "$T/gd.txt")" "알림 · 과제 파일 $I1 의 결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8}) — 받았다" "AC39: 갈라진 자리 줄을 고쳤다 되돌림 — 고친 커밋과 되돌린 커밋이 알림 줄로 나온다"
# 기본 브랜치가 두 줄을 덧붙인 뒤 — M
g checkout -q main && rset "$FA" "$FB" "$MA" "$MB" && nc "기본 브랜치 — 두 줄 덧붙임" && push_main && P1="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P1 을 만들지 못했다"
at_main="기본 브랜치 쪽 판(커밋 ${P1:0:8})의 줄"
nb m-clean && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 기록을 안 건드린 브랜치의 merge 가 충돌했다"; }; took m-clean "기록을 안 건드린 브랜치가 기본 브랜치를 합침"
nb m-ours && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$J1" "$MA" "$MB"; took m-ours "각각 덧붙인 충돌을 과제 쪽 줄을 먼저 두고 풂"
nb m-theirs && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB" "$J1"; took m-theirs "각각 덧붙인 충돌을 기본 브랜치 줄을 먼저 두고 풂"
nb m-add && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB" "$J1" "$JM"; took m-add "merge 커밋 안에서 끝에 결정 줄을 덧붙임"
nb m-drop && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB"; took m-drop "merge 가 과제 브랜치의 줄을 버림"
nb m-between v/n-m-theirs && rset "$FA" "$FB" "$MA" "$J1" "$MB" && nc "사이로 옮김"; took m-between "기본 브랜치가 더한 줄 사이에 자기 줄을 둠"
nb m-mod v/n-m-theirs && rset "$FA" "$FB" "$MA 고침" "$MB" "$J1" && nc "고침"; refused m-mod "기본 브랜치가 더한 줄을 바꿈" "$at_main 「${MA}」 이 끝 판에 그 차례로 없다"
nb m-del v/n-m-theirs && rset "$FA" "$FB" "$MA" "$J1" && nc "지움"; refused m-del "기본 브랜치가 더한 줄을 지움" "$at_main 「${MB}」 이 끝 판에 그 차례로 없다"
nb m-swap v/n-m-theirs && rset "$FA" "$FB" "$MB" "$MA" "$J1" && nc "차례 바꿈"; refused m-swap "기본 브랜치가 더한 줄 둘의 차례를 바꿈" "$at_main 「${MB}」 이 끝 판에 그 차례로 없다"
nb m-mod-in && nm "$FA" "$FB" "$MA 고침" "$MB"; assert_eq "$(gd n-m-mod-in)" "거절" "AC39: merge 커밋 안에서 기본 브랜치가 더한 줄을 바꿈 — 거절"
assert_contains "$(cat "$T/gd.txt")" "「${MA}」" "AC39: merge 커밋 안에서 기본 브랜치가 더한 줄을 바꿈 — 사유가 그 줄을 댄다"
nb m-back v/n-m-theirs && rset "$FA" "$FB" "$MA 고침" "$MB" "$J1" && nc "고침" && MX="$(g rev-parse HEAD)" && rset "$FA" "$FB" "$MA" "$MB" "$J1" && nc "되돌림" && MY="$(g rev-parse HEAD)"; took m-back "기본 브랜치가 더한 줄을 고쳤다 되돌림"
assert_contains "$(cat "$T/gd.txt")" "알림 · 과제 파일 $I1 의 결정 기록 앞 줄을 커밋 ${MX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${MY:0:8}) — 받았다" "AC39: 기본 브랜치가 더한 줄을 고쳤다 되돌림 — 알림 줄이 두 커밋을 댄다"
# 기본 브랜치가 갈라진 자리의 줄을 스스로 고친 뒤(§8.1 첫 글머리의 끝 문장) — 고친 줄부터는 기본 브랜치가 더한 줄로 본다
g checkout -q main && rset "$FA" "$FB 를 리더가 고침" "$MA" "$MB" && nc "기본 브랜치 — 갈라진 자리의 둘째 줄을 고침" && push_main && P2="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P2 를 만들지 못했다"
nb l-clean && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 기록을 안 건드린 브랜치의 merge 가 충돌했다"; }; took l-clean "기본 브랜치가 갈라진 자리 줄을 고친 뒤 — 기록을 안 건드린 브랜치가 합침"
nb l-own && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB 를 리더가 고침" "$MA" "$MB" "$J1"; took l-own "기본 브랜치가 갈라진 자리 줄을 고친 뒤 — 자기 줄이 있는 브랜치가 합침"
nb l-head v/n-l-own && rset "$FA 고침" "$FB 를 리더가 고침" "$MA" "$MB" "$J1" && nc "앞 줄 고침"; refused l-head "기본 브랜치가 고치지 않은 앞쪽 갈라진 자리 줄을 바꿈" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb l-keep v/n-l-own && rset "$FA" "$FB" "$MA" "$MB" "$J1" && nc "리더의 고침을 되돌림"; refused l-keep "기본 브랜치가 고친 줄을 과제 브랜치가 옛 글자로 되돌림" "기본 브랜치 쪽 판(커밋 ${P2:0:8})의 줄 「${FB} 를 리더가 고침」 이 끝 판에 그 차례로 없다"
took own-append "기본 브랜치를 합치지 않은 옛 브랜치는 기본 브랜치가 그 줄을 고친 뒤에도 그대로"
nb l-unmerged v/n-own-append && rset "$FA" "$FB 고침" "$J1" && nc "합치지 않고 둘째 줄을 고침"; refused l-unmerged "합치지 않은 브랜치가 갈라진 자리 줄을 바꿈(기본 브랜치의 고침과 상관없다)" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
# 첫 커밋이 기본 브랜치를 합친 merge 인 브랜치 — 갈라진 자리 후보가 둘(P0 · 그때의 기본 브랜치)이고 자리마다 그 기록이 맨 앞에 있어야 한다
nb m-root-add "$P0" && { g merge -q --no-ff --no-commit "$P1" > /dev/null 2>&1; rset "$FA" "$FB" "$MA" "$MB" "$JM" && nc "merge — 첫 커밋에서 끝에 덧붙임"; }; took m-root-add "첫 커밋이 merge 인 브랜치가 그 안에서 끝에 줄을 덧붙임"
# 갈라진 자리가 둘인 브랜치(다른 자리에서 가른 옆 갈래를 합침) — 자리마다 그 판의 기록이 끝 판 맨 앞에 있어야 한다
nb two-a "$P0" && rset "$FA" "$FB" "$J1" && nc "옆 갈래의 덧붙임"
nb two-ok "$P1" && rset "$FA" "$FB" "$MA" "$MB" "$J2" && nc "본 갈래의 덧붙임" && { g merge -q --no-ff --no-commit v/n-two-a > /dev/null 2>&1; rset "$FA" "$FB" "$MA" "$MB" "$J2" "$J1" && nc "merge — 옆 갈래 줄을 끝에"; }
took two-ok "갈라진 자리가 둘 — 두 자리의 기록이 모두 맨 앞에 있다"
nb two-bad "$P1" && rset "$FA" "$FB" "$MA" "$MB" "$J2" && nc "본 갈래의 덧붙임" && { g merge -q --no-ff --no-commit v/n-two-a > /dev/null 2>&1; rset "$FA" "$FB" "$J1" "$MA" "$MB" "$J2" && nc "merge — 옆 갈래 줄을 가운데에"; }
refused two-bad "갈라진 자리가 둘 — 뒤쪽 자리의 기록 사이에 옆 갈래 줄을 둠" "과제 브랜치가 갈라진 자리(커밋 ${P1:0:8}) 의 3번째 줄 「${MA}」 이 끝 판의 같은 자리에 없다"
# 과제 파일을 지웠다 글자 그대로 되살림 — 갈라진 자리의 줄을 지웠다 되돌린 것이라 받고 지금처럼 알린다
nb f-gone "$P0" && g rm -q -- "$I1" && nc "과제 파일 지움" && GX="$(g rev-parse HEAD)" && g checkout -q HEAD~1 -- "$I1" && nc "되살림" && GY="$(g rev-parse HEAD)"; took f-gone "갈라진 자리에 기록이 있는 과제 파일을 지웠다 글자 그대로 되살림"
assert_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋 ${GX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${GY:0:8})" "AC39: 과제 파일을 지웠다 되살림 — 지운 커밋과 되살린 커밋이 알림 줄로 나온다"
# 갈라진 자리에 과제 파일이 없고 기본 브랜치가 그 뒤에 만든 과제 — 갈라진 자리의 기록은 없고 기본 브랜치 쪽 판의 줄만 지킨다
I7="$TM/jobs/E7/INTENT.md"
g checkout -q main && mkdir -p "$W/$TM/jobs/E7" && g show "$P0:$I1" > "$W/$I7" && g add -- "$I7" && nc "기본 브랜치 — 뒤에 생긴 과제 E7" && push_main && P3="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P3 을 만들지 못했다"
late() { python3 - "$W/$I7" "$@" <<'PY2' && g add -- "$I7"
import sys
p, lines = sys.argv[1], sys.argv[2:]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t[:t.rindex("## 결정 기록\n")] + "## 결정 기록\n\n" + "".join(l + "\n" for l in lines))
PY2
}
nb late-ok "$P0" && put docs/late.txt "뒤에 생긴 과제의 일" && nc "일" && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 뒤에 생긴 과제를 합치는 merge 가 충돌했다"; } && late "$FA" "$FB" "$J1" && nc "덧붙임"
assert_eq "$(gd n-late-ok E7)" "받음" "AC39: 기본 브랜치가 뒤에 만든 과제 — 합친 뒤 끝에 덧붙임 — 받음"
nb late-bad v/n-late-ok && late "$FA" "$J1" && nc "기본 브랜치 줄을 지움"
assert_eq "$(gd n-late-bad E7)" "거절" "AC39: 기본 브랜치가 뒤에 만든 과제 — 기본 브랜치 쪽 판의 줄을 지움 — 거절"
assert_contains "$(cat "$T/gd.txt")" "기본 브랜치 쪽 판(커밋 ${P3:0:8})의 줄 「${FB}」 이 끝 판에 그 차례로 없다" "AC39: 기본 브랜치가 뒤에 만든 과제 — 사유가 그 줄을 댄다"
g checkout -q main
# 얕은 복제 — 기본 브랜치와 합친 자리를 읽지 못하면 받지 않고 검사 불가다(file:// 로 복제해야 깊이가 듣는다)
if git clone -q --depth 2 --no-single-branch "file://$W" "$T/shallow" 2> /dev/null \
   && git -C "$T/shallow" fetch -q --depth 2 origin 'refs/heads/v/n-own-append:refs/heads/v/n-own-append' 2> /dev/null; then
  ( W="$T/shallow"; gd n-own-append > "$T/shallow.txt"; sed -n 2p "$T/gd.txt" >> "$T/shallow.txt" )
  assert_eq "$(sed -n 1p "$T/shallow.txt")" "검사 불가" "AC39: 얕은 복제 — 합친 자리를 읽지 못하면 받지 않고 검사 불가"
  assert_contains "$(sed -n 2p "$T/shallow.txt")" "기본 브랜치와 합친 자리(merge-base)를 읽지 못해" "AC39: 얕은 복제 — 읽지 못한 것을 말한다"
else no "픽스처: 얕은 복제를 만들지 못했다"; fi
```

- [ ] **Step 2: 고치기 전 코드에서 붉은 행을 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: 옛 단언 881개는 그대로 통과하고 이 블록의 단언 74개 가운데 27개가 붉다(계획을 쓰며 고치기 전 사본에서 잰 수다).

- 받음 행 열 — `own-rewrite` · `own-swap` · `own-ins` · `m-ours` · `m-add` · `m-drop` · `m-between` · `l-clean` · `l-own` · `m-root-add` 의 「받음」(옛 판정은 거절이다).
- `own-back` 의 「되돌림 알림이 없다」.
- 거절 행 열여섯의 「사유가 그 줄을 댄다」 — `f-mod` · `f-del` · `f-mid` · `f-head` · `f-blank` · `f-text` · `f-dup-cut` · `m-mod` · `m-del` · `m-swap` · `m-mod-in` · `l-head` · `l-keep` · `l-unmerged` · `two-bad` · `late-bad`(옛 문구는 줄을 대지 않는다).

고치기 전에도 통과하는 것은 판정 낱말이 같은 행(그 거절 행들의 「거절」 · 나머지 받음 행) · 되돌림 알림 행(`f-back` · `m-back` · `f-gone`) · 얕은 복제 행이다 — 거절 행의 「거절」 은 Task 4 의 받는 쪽 변이가 문다. 붉어야 할 행이 통과하거나 통과해야 할 행이 붉으면 멈추고 그 행을 적어 리더에게 돌려보낸다.

- [ ] **Step 3: 커밋**

이 커밋에서 `test_job_results.sh` 는 붉다(위 Step 2 의 행) — Task 3 이 초록으로 만든다. 과제 경계의 리뷰는 붉은 행이 위 목록과 같은지, 행이 「경우 표」 를 다 덮는지를 본다.

```bash
git add plugins/spec-distill/tests/test_job_results.sh
git commit -m "test(spec-distill): 결정 기록 경우 표의 행을 더한다 — 줄의 출처 × 한 일 × 합친 꼴"
```

---

### Task 3: 결정 기록을 브랜치의 순 변경으로 판정한다 (d1 — §8.1 · AC39)

**Files:**
- Modify: `SD/scripts/job_guard.py`(문구 상수 · `_record_break` 새로 · `_own_intent` 의 결정 기록 갈래 · `guard` 의 부르는 줄)
- Test: `SD/tests/test_job_results.sh`(「뒤집힐 것」 의 기존 단언)

**Interfaces:**
- Consumes: Task 2 의 행.
- Produces: `_record_break(forks: list, main_at: Optional[str], main_record: Optional[list], tip: list) -> Optional[tuple]` · `_own_intent(git, main: str, tip: str, team, job: str, base: str, rows: list, out: Guard)`(인자 `main` 이 늘었다) · 문구 `RECORD_FORK` · `RECORD_MAIN` · `AT_FORK` · `AT_CREATOR`. `RECORD_CHANGED` 는 이 과제부터 쓰이지 않는다(Task 4 가 지운다).

- [ ] **Step 1: 문구 상수를 더한다**

`RECORD_CHANGED` 바로 뒤에 아래를 더한다(`RECORD_REVERTED` 는 글자 그대로 둔다. `RECORD_CHANGED` 는 Task 4 가 지운다). 문구는 어느 판의 어느 줄이 끝 판의 어디에 없는지를 말하고, 바꿨는지 · 지웠는지 · 끼웠는지는 가르지 못하므로 조건문으로 되돌릴 일을 말한다.

```python
RECORD_FORK = ("과제 파일 %s 의 결정 기록에서 %s 의 %d번째 줄 「%s」 이 끝 판의 같은 자리에 없다 — 그 판의 기록은 끝 판 맨 앞에 "
               "글자 그대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 그 앞에 줄을 끼웠으면 그 변경을 되돌리는 커밋을 더한다")
RECORD_MAIN = ("과제 파일 %s 의 결정 기록에서 기본 브랜치 쪽 판(커밋 %s)의 줄 「%s」 이 끝 판에 그 차례로 없다 — 기본 브랜치 쪽 판의 줄은 "
               "끝 판에 글자 그대로, 서로의 차례대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 차례를 바꿨으면 그 변경을 되돌리는 커밋을 더한다")
AT_FORK = "과제 브랜치가 갈라진 자리(커밋 %s)"
AT_CREATOR = "과제 파일을 처음 더한 커밋 %s"
```

- [ ] **Step 2: `_record_break` 를 쓴다**

`_Versions` 클래스 뒤에 둔다. 갈라진 자리마다 그 판의 기록이 끝 판의 맨 앞에 글자 그대로 있는지 보고 — 기본 브랜치 쪽 판이 그 기록의 줄을 고쳤으면 처음 달라진 줄 앞까지만 본다 — 그다음 기본 브랜치 쪽 판의 줄이 끝 판에 차례대로 있는지 본다.

```python
def _record_break(forks: list, main_at: Optional[str], main_record: Optional[list], tip: list) -> Optional[tuple]:
    """끝 판의 결정 기록 tip 이 §8.1 을 어긴 자리 — (문구 틀, 인자들), 어긴 것이 없으면 None.
    forks 는 [(자리 이름, 그 판의 기록)], main_record 는 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판의 기록(없으면 None)."""
    for where, rec in forks:
        keep = len(rec)
        if main_record is not None:   # 기본 브랜치가 스스로 고친 줄부터는 기본 브랜치 쪽 판의 줄로 본다
            keep = next((i for i, line in enumerate(rec) if i >= len(main_record) or main_record[i] != line), len(rec))
        for i, line in enumerate(rec[:keep]):
            if i >= len(tip) or tip[i] != line:
                return RECORD_FORK, (where, i + 1, line)
    if main_record is not None:
        rest = iter(tip)
        for line in main_record:
            if line not in rest:
                return RECORD_MAIN, (_short(main_at), line)
    return None
```

- [ ] **Step 3: `_own_intent` 의 결정 기록 갈래를 바꾼다**

`_own_intent` 에 인자 `main` 을 더하고(`guard` 의 부르는 줄도), 기준 판 `was` 를 읽은 바로 뒤의 한 줄 `_record_problem(versions, path, rows, creator, was[1], now[1], out)` 을 아래로 바꾼다. 바로 다음 줄의 `own = {…} - {start}` 는 `own = every - {start}` 로 쓴다. 그 뒤의 칸 판정(`for name in FIELDS:`)은 건드리지 않는다 — 읽지 못한 판이 있어 일찍 돌아갈 때만 칸 판정에 닿지 않는다. `creator` · `was` · `now` · `mine` · `parents` · `versions` · `base` 는 그 함수가 이미 세는 이름이다(처음 더한 커밋을 고르는 갈래의 `roots` 와 겹치지 않게 뿌리 목록은 `fork_roots` 로 부른다).

```python
    every = {commit for commit, _names, _ps in rows}
    fork_roots = [c for c, _n, ps in rows if ps and all(p not in every for p in ps)]   # 부모가 모두 자기 커밋 밖인 자기 커밋

    def judge(commit: str, record: list, base_at: Optional[str]):
        """(어긴 것 또는 None, 읽지 못한 것 또는 None)."""
        if creator is not None:
            return _record_break([(AT_CREATOR % _short(creator), was[1])], None, None, record), None
        up = _ancestors(commit, parents) | {commit}
        forks = []
        for f in sorted({p for r in fork_roots if r in up for p in parents[r]}):
            got = versions.at(f)
            if got is None:
                if git.absent(f, path):
                    continue
                return None, "갈라진 자리 %s 의 %s" % (_short(f), path)
            forks.append((AT_FORK % _short(f), got[1]))
        got = versions.at(base_at) if base_at else None
        return _record_break(forks, base_at, None if got is None else got[1], record), None

    broke, unread = judge(tip, now[1], base)
    if unread:
        out.unknown.append(UNREAD % unread)
        return
    if broke:
        out.problems.append(broke[0] % ((path,) + broke[1]))
    else:
        first = last = None   # 처음 어긴 커밋 · 어김이 끝난 커밋(오래된 것부터 본다)
        was_bad = False
        for c in reversed(mine):
            got = versions.at(c)   # 과제 파일이 없거나 읽지 못한 판은 기록이 빈 것으로 센다(지금 알림과 같다)
            b, _u = judge(c, [] if got is None else got[1], base if creator is not None else git.merge_base(c, main))
            if b and first is None:
                first = c
            if was_bad and not b:
                last = c
            was_bad = bool(b)
        if first is not None:
            out.notes.append(RECORD_REVERTED % (path, _short(first), _short(last or tip)))
```

- [ ] **Step 4: 새 행이 초록이 되는지 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: Task 2 의 블록은 모두 통과한다. 그 위의 기존 단언에서 붉은 것이 나온다 — 「뒤집힐 것」 의 233개(묶음 98)다.

- [ ] **Step 5: 기존 단언을 뒤집는다**

붉은 묶음마다 「뒤집힐 것」 의 꼴(A · B · C) · 서명 행 · 행렬 규칙대로 고치고 `.claude/e4-plan6/flipped-tests.md` 에 한 줄씩 적는다(조각 번호는 d1). 꼴 B 의 새 사유는 `g-rec-first` · `g-rec-tail` 둘 다 `"의 줄 「${ML}」 이 끝 판에 그 차례로 없다"` 다(둘 다 기본 브랜치가 더한 줄 `ML` 을 건드린다). 표에 없는 붉음 · 표에 있는데 붉지 않은 묶음은 고치지 않고 멈춰 리더에게 돌려보낸다. 계획을 쓰며 이 규칙을 사본에 기계로 적용해 임시 판정에서 돌려 봤다 — 새 행까지 모두 통과했다.

- [ ] **Step 6: 초록을 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: `Fail: 0`.

- [ ] **Step 7: 커밋**

```bash
git add plugins/spec-distill/scripts/job_guard.py plugins/spec-distill/tests/test_job_results.sh
git commit -m "feat(spec-distill): 결과 대조가 결정 기록을 브랜치의 순 변경으로 본다"
```

---

### Task 4: 커밋마다 보던 갈래를 걷는다 · 변이로 흔든다 (d1 — §8.1 · AC39 · AC42)

**Files:**
- Modify: `SD/scripts/job_guard.py`(안 쓰는 함수 · 상수 · import · 머리 주석)
- 기록(추적 안 됨): `.claude/e4-plan6/fast-ac39.sh` · `.claude/e4-plan6/mutations.md`

**Interfaces:**
- Consumes: Task 3 의 `_record_break` · `_own_intent`.
- Produces: 걷은 뒤의 `job_guard.py`. 남는 이름 — `_split` · `_record` · `_appended`(`decided` 가 쓴다) · `_Versions` · `_ancestors`.

- [ ] **Step 1: 안 쓰는 것을 지운다**

`_record_problem` · `_legit_merge` · `_fill` · `_dropped_own` · `_without` · `_embed` · `_kept` 와 상수 `RECORD_CHANGED`, 그것들만 쓰던 import(`Counter` · `SequenceMatcher` 등)를 지운다. 지우기 전에 이름마다 `git grep -n '<이름>' -- plugins/spec-distill shared` 로 다른 파일 · 테스트가 부르지 않는지 본다(부르는 곳이 있으면 멈추고 보고). 파일 머리의 설명 글(「… 결정 기록 앞 줄이다」)을 새 규칙 한 문장으로 고친다.

- [ ] **Step 2: 좁은 테스트**

Run: `bash plugins/spec-distill/tests/test_job_results.sh` 와 `bash plugins/spec-distill/tests/test_team_status.sh`, 이어서 `test_human_gate.sh` · `test_human_record.sh` · `test_start_bundle.sh` · `test_walk_next.sh` · `test_team_tasks.sh` · `test_team_sync.sh` · `test_team_status_stub.sh` · `test_human_gate_e2e.sh`(모두 `SD/tests/`).
Expected: 모두 `Fail: 0`. `test_team_status.sh` 등에서 붉은 것이 나오면 — 받음 줄을 다시 셀 때 같은 판정이 돈다 — d1 로 설명되는 것만 뒤집기 표에 적고 고친다.

- [ ] **Step 3: 커밋**

```bash
git add plugins/spec-distill/scripts/job_guard.py
git commit -m "refactor(spec-distill): 결정 기록을 커밋마다 세던 갈래를 걷는다"
```

- [ ] **Step 4: 빠른 탐침을 만든다**

변이마다 테스트 파일 전체(7 – 9분)를 돌리지 않으려고, Task 2 의 블록만 도는 스크립트를 `.claude/e4-plan6/fast-ac39.sh` 로 만든다 — 아래 머리 뒤에 테스트 파일의 그 블록(머리 주석 「결정 기록은 브랜치의 순 변경으로 본다 (d1」 부터 다음 `# ── ` 머리 주석 앞까지)을 그대로 붙이고 끝에 `finish` 를 둔다. 계획을 쓰며 이 꼴로 돌려 봤다(1분 안팎).

```bash
#!/usr/bin/env bash
# 빠른 탐침 — 결정 기록 경우 표의 행만 돈다(추적하지 않는 파일). fast-ac39.sh <레포 뿌리 또는 변이 사본 뿌리>
set -u
ROOT="$1"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
team_repo || { echo "팀 레포를 세우지 못했다: $(cat "$T/out.txt")"; exit 1; }
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm "공통 문서" && push_main || exit 1
I1="$TM/jobs/E1/INTENT.md"
```

Run: `bash .claude/e4-plan6/fast-ac39.sh "$PWD"`
Expected: `Fail: 0`(양성 대조 — 변이 전에 초록이다).

- [ ] **Step 5: 변이 열하나**

고친 커밋을 푼 사본(Global Constraints 의 변이 줄)에서 `job_guard.py` 를 하나씩 바꿔 `bash .claude/e4-plan6/fast-ac39.sh <사본 뿌리>` 를 돌리고, 붉어진 행을 `.claude/e4-plan6/mutations.md` 에 적는다. 변이마다 사본을 처음 글자로 되돌린다. 계획을 쓰며 임시 판정 사본에서 열하나를 모두 돌려 봤다 — 아래 「붉어야 하는 행」 이 붉었다. 붉어지지 않는 변이가 있으면 멈추고 보고한다.

| # | 축 | 바꾸는 것 | 붉어야 하는 행 |
|---|---|---|---|
| m1 | 넓히기(받는 쪽) | 갈라진 자리 앞머리 견줌을 끈다 | `f-mid` · `f-head` · `f-blank` · `f-text` · `two-bad` 의 「거절」 |
| m2 | 넓히기 | 같은 자리 대신 끝 판 어디든 있으면 받는다(`line not in tip`) | `f-mid` · `f-head` · `f-blank` · `f-text` · `two-bad` 의 「거절」 |
| m3 | 차례 바꾸기 | 기본 브랜치 줄의 차례를 보지 않는다(`in rest` → `in tip`) | `m-swap` 의 「거절」 |
| m4 | 삭제 | 기본 브랜치 쪽 판의 줄 검사를 지운다 | `m-mod` · `m-del` · `m-swap` · `l-keep` · `late-bad` 의 「거절」 |
| m5 | 좁히기(막는 쪽) | 「기본 브랜치가 고친 줄부터는 기본 브랜치 줄」 을 지운다(`keep` 을 늘 기록 길이로) | `l-clean` · `l-own` 의 「받음」 |
| m6 | 좁히기 | 갈라진 자리를 기록이 가장 짧은 하나만 본다 | `two-bad` 의 「거절」 |
| m7 | 삭제 | 되돌림 알림을 내지 않는다 | `f-back` · `m-back` · `f-gone` 의 알림 |
| m8 | 넓히기 | 되돌림 훑기가 읽은 기록을 빈 것으로 센다 | `own-back` 의 「알림이 없다」 |
| m9 | 반전 | 앞머리 견줌의 조건을 뒤집는다 | 받음 행 다수(`own-append` 부터) |
| m10 | 반전 | 기본 브랜치 줄 견줌의 조건을 뒤집는다 | 받음 행 다수(`own-append` 부터) |
| m11 | 넓히기(받는 쪽) | 두 견줌을 함께 끈다(m1 + m4 의 조건을 늘 거짓으로) | 거절 행 열여섯 모두의 「거절」 — `f-mod` · `f-del` · `f-dup-cut` · `l-head` · `l-unmerged` · `m-mod-in` 포함 |

에픽에서 갈라진 자리의 줄을 바꾸거나 지운 것(`f-mod` · `f-del` 등)은 두 견줌이 겹쳐 잡는다 — 합치지 않은 브랜치에서는 기본 브랜치 쪽 판이 갈라진 자리와 같은 판이라, 앞머리 견줌 하나만 꺼서는(m1) 붉어지지 않는다. 앞머리 견줌만이 무는 것은 끼움(`f-mid` 등)과 기본 브랜치 쪽 판이 없는 단순 작업(행렬의 `del` · `mod` · `mine`)이다. 그래서 그 행들의 「거절」 은 m11 이 보인다.

- [ ] **Step 6: 변이 사본을 지운다**

`mutations.md` 에 결과를 적은 뒤 사본 폴더를 이름으로 지운다(임시 폴더를 glob 으로 지우지 않는다). 이 걸음은 커밋이 없다.

---

### Task 5: 지웠다 되살린 과제 파일을 지우기 직전 판에서 이어 본다 (d2 — §8.2 · AC40)

**Files:**
- Modify: `SD/scripts/job_guard.py`(`_Versions` 에 메서드 둘 · `decided` · `producers` · `_own_intent` 의 `decided` 부르는 줄)
- Test: `SD/tests/test_job_results.sh`(Task 2 의 블록 바로 뒤)

**Interfaces:**
- Consumes: Task 2 의 `gd`. 그 파일의 `goal_decided` · `goal_to` · `decide` · `jr` · `reject` · `$GOOD` · `$I1` · `$SI` · `fix/st-ok`.
- Produces: `_Versions.carried(rev: str, parents: dict)`(그 커밋의 판 — 과제 파일을 지운 merge 아닌 자기 커밋이면 지우기 직전 판) · `_Versions.fieldc(rev: str, name: str, parents: dict)` · `_Versions.decided(commit, parents: list, tip_record: list, pmap: dict)`(인자 `pmap` 이 늘었다).

- [ ] **Step 1: 실패하는 행을 쓴다**

아래 블록을 Task 2 의 블록 바로 뒤(「결과 대조의 표지 세션 이력(AC14)」 머리 주석 앞)에 끼운다. 단순 작업은 목표를 고치면 `흐름 승인` 이 낡아 결과 대조가 다른 까닭으로 거절하므로, 과제 파일 판정만 재려고 판정 함수를 바로 부른다. 임시 판정 사본에서 이 자리에 끼워 돌려 봤다.

```bash
# ── 지웠다 되살린 과제 파일은 지우기 직전 판에서 이어 본다 (d2 — §8.2 · AC40) ─────────────────────────
JOB=E1
g checkout -q -b v/g-del-back "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && DG="$(g rev-parse HEAD)" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" \
  && g checkout -q HEAD~1 -- "$I1" && g commit -qm "글자 그대로 되살림" && g checkout -q main || no "변이 브랜치 g-del-back 을 만들지 못했다"
assert_eq "$(jr v/g-del-back implement-plan-1-1.md)" "0" "AC40: 에픽 — 목표를 결정 줄과 함께 고친 뒤 과제 파일을 지웠다 글자 그대로 되살림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 ${DG:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: 에픽 — 알림은 목표를 고친 커밋을 댄다(되살린 커밋이 아니다)"
g checkout -q -b v/g-del-edit "$DG" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" && g show "$DG:$I1" > "$W/$I1" && goal_to E1 "되살리며 고친 목표" \
  && g commit -qm "되살리며 목표 고침" && g checkout -q main || no "변이 브랜치 g-del-edit 를 만들지 못했다"
reject g-del-edit "과제 파일 $I1 의 목표 칸을 커밋 $(g rev-parse --short=8 v/g-del-edit) 가 \`결정\` 줄 없이 고쳤다" "AC40: 에픽 — 되살리며 결정 줄 없이 목표를 고침"
g checkout -q -b v/g-del-dec "$GOOD" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" && g show "$GOOD:$I1" > "$W/$I1" && goal_decided \
  && g commit -qm "되살리며 목표 고침 + 결정 줄" && g checkout -q main || no "변이 브랜치 g-del-dec 를 만들지 못했다"
assert_eq "$(jr v/g-del-dec implement-plan-1-1.md)" "0" "AC40: 에픽 — 되살리며 목표를 결정 줄과 함께 고침(지우기 직전 판에 견줘 덧붙였다) — rc 0"
# 단순 작업은 목표를 고치면 `흐름 승인` 이 낡아 결과 대조가 다른 까닭으로 거절한다 — 과제 파일 판정만 재려고 판정 함수를 바로 부른다
g checkout -q -b v/st-del-back fix/st-ok && goal_to st-ok "결정 줄과 함께 고친 목표" && decide st-ok "- 결정 · 2026-11-30 · 「단순 작업 목표 고침」" && g add -- "$SI" \
  && g commit -qm "목표 고침 + 결정 줄" && SG="$(g rev-parse HEAD)" && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && g checkout -q HEAD~1 -- "$SI" \
  && g commit -qm "글자 그대로 되살림" && g checkout -q main || no "변이 브랜치 st-del-back 을 만들지 못했다"
assert_eq "$(gd st-del-back st-ok)" "받음" "AC40: 단순 작업 — 목표를 결정 줄과 함께 고친 뒤 과제 파일을 지웠다 글자 그대로 되살림 — 받음"
assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 ${SG:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: 단순 작업 — 알림은 목표를 고친 커밋을 댄다"
g checkout -q -b v/st-del-edit "$SG" && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && g show "$SG:$SI" > "$W/$SI" && goal_to st-ok "되살리며 고친 목표" \
  && g commit -qm "되살리며 목표 고침" && g checkout -q main || no "변이 브랜치 st-del-edit 를 만들지 못했다"
assert_eq "$(gd st-del-edit st-ok)" "거절" "AC40: 단순 작업 — 되살리며 결정 줄 없이 목표를 고침 — 거절"
assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 v/st-del-edit) 가 \`결정\` 줄 없이 고쳤다" "AC40: 단순 작업 — 되살리며 결정 줄 없이 목표를 고침 — 사유가 그 커밋을 댄다"
g checkout -q main
```

- [ ] **Step 2: 붉음을 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: 이 블록에서 다섯이 붉다 — 「에픽 — … 글자 그대로 되살림 — rc 0」 · 「에픽 — 알림은 목표를 고친 커밋을 댄다」 · 「에픽 — 되살리며 목표를 결정 줄과 함께 고침 — rc 0」 · 「단순 작업 — … 글자 그대로 되살림 — 받음」 · 「단순 작업 — 알림은 목표를 고친 커밋을 댄다」. 거절 행(「되살리며 결정 줄 없이 목표를 고침」)은 고치기 전에도 통과한다 — Step 5 의 변이가 문다.

- [ ] **Step 3: `_Versions` 에 지우기 직전 판을 더한다**

`field` 메서드 뒤에 둔다.

```python
    def carried(self, rev: str, parents: dict):
        """그 커밋의 판 — 과제 파일을 지운 merge 아닌 자기 커밋이면 지우기 직전 판(§8.2)."""
        while self.at(rev) is None and len(parents.get(rev, ())) == 1 and self.git.absent(rev, self.path):
            rev = parents[rev][0]
        return self.at(rev)

    def fieldc(self, rev: str, name: str, parents: dict):
        got = self.carried(rev, parents)
        return None if got is None else got[0][name]
```

`producers` 는 칸 값을 읽는 두 자리를 `fieldc(…, parents)` 로 바꾼다. `decided` 는 인자 `pmap: dict` 를 받아 부모의 판을 `self.carried(parents[0], pmap)` 으로 읽고, `_own_intent` 의 부르는 줄은 `versions.decided(c, parents[c], now[1], parents)` 가 된다. `changed`(「칸을 건드린 커밋」 알림)는 바꾸지 않는다.

- [ ] **Step 4: 초록을 본다**

Run: `bash plugins/spec-distill/tests/test_job_results.sh`
Expected: `Fail: 0` — 이 블록 밖에서 새로 붉어지는 단언은 없다(계획을 쓰며 잰 것: d2 가 뒤집는 기존 단언은 없다). 있으면 멈추고 보고한다.

- [ ] **Step 5: 커밋하고 변이 둘**

```bash
git add plugins/spec-distill/scripts/job_guard.py plugins/spec-distill/tests/test_job_results.sh
git commit -m "feat(spec-distill): 지웠다 되살린 과제 파일의 칸을 지우기 직전 판에서 이어 본다"
```

커밋을 푼 사본에서 둘을 돌리고 `.claude/e4-plan6/mutations.md` 에 적는다. 이 블록은 결과 파일이 있는 바탕이 필요해 빠른 탐침으로 못 돈다 — 테스트 파일의 「단순 작업」 절 끝(`st-restore-f` 행)까지와 `gd` 정의, 이 블록만 이은 임시 스크립트로 돈다(계획을 쓰며 그 꼴로 돌려 봤다 — 3분 안팎).

| # | 축 | 바꾸는 것 | 붉어야 하는 행 |
|---|---|---|---|
| k1 | 삭제 | `carried` 가 거슬러 가지 않는다 | Step 2 의 다섯 |
| k2 | 넓히기(받는 쪽) | 부모 판에 과제 파일이 없는 커밋을 「고친 커밋」 에서 뺀다(되살린 커밋을 처음 더한 커밋처럼 본다) | 「되살리며 결정 줄 없이 목표를 고침」 의 거절(에픽 · 단순 작업) |

---

### Task 6: 출처 검사가 지금 HEAD 의 출처 파일도 본다 (d4 — §8.4 · AC41)

**Files:**
- Modify: `SD/scripts/team_check.py`(`_holds` 새로 · 문구 `MOVED_ON` · `check_tree` 의 한 갈래)
- Test: `SD/tests/test_team_write.sh`(「남는 것 — … 덮어써도 지나간다」 행 — 지금 1822 – 1833행)

**Interfaces:**
- Consumes: 그 파일의 `SRC` · `SRCO` · `srccheck` · `plant` · `gx` · `over_commit`.
- Produces: `_holds(data: bytes, body: bytes) -> bool` · 문구 `MOVED_ON`.

- [ ] **Step 1: 도우미와 새 행을 쓴다**

「남는 것 — 지금 HEAD 에 그 경로의 파일이 있기만 하면 내용은 견주지 않는다 …」 주석 줄을 아래 도우미 블록과 새 주석 줄 `# 덮어쓴 framing 꼴 파일 — 새로 넣고 옮긴 뒤 다른 내용으로 덮어쓰면 옮긴 줄이 지금 파일에 없다(계획 6 앞에는 지나가던 공시 행이다)` 로 바꾼다.

```bash
# ── §8.4 · AC41 — 출처 커밋이 기준의 조상이 아니면 옮긴 줄이 지금 HEAD 의 출처 파일에도 같은 글자로 있어야 한다
seed_file() { printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> %s\n' "$2" > "$SRC/docs/x/$1" && gx "$SRC" add -- "docs/x/$1" && gx "$SRC" commit -qm "$1 — $2"; }
moved_reason() {  # moved_reason <출처> <출처 커밋> <라벨> — 어긋남 1 과 사유 · 할 일
  assert_eq "$(srccheck)" "1" "$3: rc 1"
  assert_contains "$(cat "$T/chk.txt")" "옮긴 줄이 지금 HEAD 의 출처 $1 에 같은 글자로 없고 출처 커밋 ${2:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다" "$3: 사유"
  assert_contains "$(cat "$T/chk.txt")" "사본의 그 구간을 다시 만들" "$3: 할 일"
}
edit_plant_revert() {  # edit_plant_revert <출처> <옛 줄> <새 줄> — 그 줄을 고쳐 커밋하고 그 줄을 옮긴 뒤 되돌린다. EPR 에 고친 커밋
  local n
  n="$(grep -n -F -x -- "$2" "$SRC/$1" | head -n 1 | cut -d: -f1)"
  [ -n "$n" ] || { no "픽스처: $1 에 「${2}」 줄이 없다"; return 1; }
  python3 - "$SRC/$1" "$2" "$3" <<'PY'
import sys
p, old, new = sys.argv[1:4]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t.replace(old + "\n", new + "\n", 1))
PY
  gx "$SRC" add -- "$1" && gx "$SRC" commit -qm "고쳐 옮길 줄 — $1" && EPR="$(gx "$SRC" rev-parse HEAD)" || return 1
  gx "$SRC" revert --no-edit HEAD > /dev/null && plant "$SRC" "$SRCO" "$1" "$EPR" "$n" "$n"
}
```

그 행의 `assert_eq "$(srccheck)" "0" "남는 것(덮어쓴 파일): …"` 한 줄을 `moved_reason docs/x/over-seed.audit.md "$over_commit" "AC41 덮어쓴 framing 꼴 파일"` 로 바꾸고(뒤집기 표에 d4 로 적는다), 바로 뒤의 `cp "$T/src.o" "$SRCO"` 다음에 아래 새 행을 끼운다.

```bash
# 고쳐 옮긴 뒤 되돌린 출처 — framing 꼴의 새 파일 · 기준에 있던 framing audit · 결과물 · 그 audit
seed_file back-seed.audit.md "처음 framing 말"
edit_plant_revert docs/x/back-seed.audit.md "> 처음 framing 말" "> 고쳐 옮긴 framing 말" && moved_reason docs/x/back-seed.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 framing 꼴 파일"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-seed-interview.audit.md "> 팀 폴더를 하나 두고 역할마다 문서를 둔다." "> 팀 폴더를 고쳐 옮긴 말." && moved_reason docs/iv/t-seed-interview.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 framing audit(기준에 있던 파일)"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-brief-interview.md "  > 팀 폴더를 만들어 달라" "  > 팀 폴더를 고쳐 달라" && moved_reason docs/iv/t-brief-interview.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 결과물"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-brief-interview.audit.md "  > 둘째 말" "  > 고쳐 옮긴 둘째 말" && moved_reason docs/iv/t-brief-interview.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 결과물의 audit"
cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "AC41: 되돌린 사본은 rc 0(양성 짝 — 출처 파일은 모두 고치기 전 글자다)"
# 줄 번호 밀림 — 옮긴 줄 위에 줄이 늘어도 같은 글자의 줄 묶음이 지금 파일에 있으면 받는다
seed_file shift-seed.audit.md "밀릴 framing 말"
shift_commit="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 위에 는 줄 하나\n> 위에 는 줄 둘\n> 밀릴 framing 말\n' > "$SRC/docs/x/shift-seed.audit.md"
gx "$SRC" add -- docs/x/shift-seed.audit.md && gx "$SRC" commit -qm shift-seed-grown
assert_eq "$(sed -n 9p "$SRC/docs/x/shift-seed.audit.md")" "> 밀릴 framing 말" "픽스처: 옮긴 줄이 7행에서 9행으로 밀렸다"
plant "$SRC" "$SRCO" docs/x/shift-seed.audit.md "$shift_commit" 7 7
assert_eq "$(srccheck)" "0" "AC41 줄 번호 밀림: 옮긴 줄 위에 줄이 늘어도 rc 0"
cp "$T/src.o" "$SRCO"
# 두 줄 구간 — 줄 묶음은 이어져 있어야 한다(사이에 다른 줄이 끼면 같은 묶음이 아니다)
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 묶음 첫 줄\n> 묶음 둘째 줄\n' > "$SRC/docs/x/pair-seed.audit.md"
gx "$SRC" add -- docs/x/pair-seed.audit.md && gx "$SRC" commit -qm pair-seed && pair_commit="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 묶음 첫 줄\n> 사이에 낀 줄\n> 묶음 둘째 줄\n' > "$SRC/docs/x/pair-seed.audit.md"
gx "$SRC" add -- docs/x/pair-seed.audit.md && gx "$SRC" commit -qm pair-seed-split
plant "$SRC" "$SRCO" docs/x/pair-seed.audit.md "$pair_commit" 7 8
moved_reason docs/x/pair-seed.audit.md "$pair_commit" "AC41 두 줄 구간 사이에 줄이 낌"
cp "$T/src.o" "$SRCO"
# 옮긴 뒤 출처의 뒤 줄을 지워 옮긴 줄이 끝 줄바꿈 없는 끝 줄이 됐다 — 그 줄의 글자는 그대로라 받는다
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 끝에 남을 말\n> 지울 말\n' > "$SRC/docs/x/tail-seed.audit.md"
gx "$SRC" add -- docs/x/tail-seed.audit.md && gx "$SRC" commit -qm tail-seed && tail_commit="$(gx "$SRC" rev-parse HEAD)"
plant "$SRC" "$SRCO" docs/x/tail-seed.audit.md "$tail_commit" 7 7
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 끝에 남을 말' > "$SRC/docs/x/tail-seed.audit.md"
gx "$SRC" add -- docs/x/tail-seed.audit.md && gx "$SRC" commit -qm tail-seed-cut
assert_eq "$(srccheck)" "0" "AC41 끝 줄바꿈 없는 끝 줄: 옮긴 줄이 출처의 끝 줄(줄바꿈 없음)이 돼도 rc 0"
cp "$T/src.o" "$SRCO"
# 줄바꿈 변환 — core.autocrlf=true 로 작업 폴더의 글자가 CRLF 여도 판정이 같다(지금 HEAD 의 출처는 git 객체에서 읽는다)
gx "$SRC" config core.autocrlf true && gx "$SRC" rm -r -q --cached . && gx "$SRC" reset -q --hard
assert_eq "$(tr -cd '\r' < "$SRC/docs/x/shift-seed.audit.md" | wc -c | tr -d ' ')" "9" "픽스처: 작업 폴더의 출처 파일이 CRLF 다"
assert_eq "$(gx "$SRC" status --porcelain)" "" "픽스처: 줄바꿈 변환을 켠 뒤에도 작업 트리가 깨끗하다"
plant "$SRC" "$SRCO" docs/x/shift-seed.audit.md "$shift_commit" 7 7
assert_eq "$(srccheck)" "0" "AC41 줄바꿈 변환: 줄 번호가 밀린 출처는 rc 0 그대로"
cp "$T/src.o" "$SRCO"
plant "$SRC" "$SRCO" docs/x/over-seed.audit.md "$over_commit" 7 7
moved_reason docs/x/over-seed.audit.md "$over_commit" "AC41 줄바꿈 변환: 덮어쓴 출처"
cp "$T/src.o" "$SRCO"
gx "$SRC" config --unset core.autocrlf && gx "$SRC" rm -r -q --cached . && gx "$SRC" reset -q --hard
assert_eq "$(srccheck)" "0" "AC41 줄바꿈 변환: 끈 뒤 만든 그대로의 사본은 rc 0"
```

- [ ] **Step 2: 고치기 전 코드에서 구멍이 열려 있음을 본다**

Run: `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 새 단언 가운데 스물하나가 붉다 — 덮어쓴 파일 · 고쳐 옮긴 뒤 되돌린 넷(framing 꼴 새 파일 · 기준에 있던 framing audit · 결과물 · 그 audit) · 두 줄 구간 사이에 줄이 낌 · 줄바꿈 변환의 덮어쓴 출처, 각각 rc · 사유 · 할 일 셋씩이다(지금 코드는 이 사본들을 통과시킨다 = 구멍). 통과하는 것은 양성 짝 · 줄 번호 밀림 · 끝 줄바꿈 없는 끝 줄 · 줄바꿈 변환의 밀림과 끈 뒤 행이다. 계획을 쓰며 고치기 전 사본에서 이 꼴로 돌려 봤다(1094개 가운데 21개 붉음).

- [ ] **Step 3: `_holds` 와 문구를 더한다**

`_span` 뒤에 둔다. 사본의 구간 본문은 늘 줄바꿈으로 끝나고(「다시 확인 결과」), 지금 파일의 끝 줄은 줄바꿈이 없을 수 있다 — 줄의 글자만 견준다.

```python
def _holds(data: bytes, body: bytes) -> bool:
    """data 에 body 의 줄들이 같은 글자로 이어져 있다 — 줄 번호와 끝 줄바꿈의 있고 없음은 보지 않는다(`\r` 은 줄 안의 글자다)."""
    want = body[:-1].split(b"\n") if body.endswith(b"\n") else body.split(b"\n")
    lines = data.split(b"\n")
    return any(lines[i:i + len(want)] == want for i in range(len(lines) - len(want) + 1))
```

`GONE_FRAMING` 뒤에 둔다.

```python
MOVED_ON = ("옮긴 줄이 지금 HEAD 의 출처 %s 에 같은 글자로 없고 출처 커밋 %s 가 기준 %s 의 조상이 아니다 — 기준 이력 밖의 출처는 "
            "지금 HEAD 의 파일에도 그 줄이 있어야 받는다. 사본의 그 구간을 다시 만들거나 출처의 그 줄을 옮긴 때의 글자로 되돌린다")
```

- [ ] **Step 4: `check_tree` 의 갈래를 바꾼다**

출처 문제가 없는 구간의 갈래에서 「framing 꼴이고 지금 HEAD 에 그 파일이 없으면」(`s.source not in (brief_rel, …) and not _has_file(top, head, s.source)`)으로 시작하는 조건과 그 안의 어긋남 줄을 아래로 바꾼다. 기준을 모를 때 · 얕은 복제일 때의 검사 불가 줄은 그대로다. 지금 HEAD 의 출처는 작업 폴더가 아니라 git 객체(`show`)에서 읽는다.

```python
                now = show(top, head, s.source) if head is not None and _has_file(top, head, s.source) else None   # git 객체에서 읽는다
                if now is None or not _holds(now, s.body):
                    # 지금 HEAD 의 출처 파일에 옮긴 줄이 없다(파일이 없어도) — 출처 커밋이 기준의 조상이어야 한다
                    if commit is None:
                        unknown.append("%s: 기준(%s)을 몰라 출처 커밋 %s 가 기준의 조상인지 보지 못했다" % (where, ref, s.commit[:12]))
                        continue
                    if _is_shallow(top):
                        unknown.append("%s: %s" % (where, HISTORY_SHALLOW % (ref, s.commit[:12])))
                        continue
                    if not is_ancestor(top, s.commit, commit):
                        errors.append("%s: %s" % (where, (GONE_FRAMING if now is None else MOVED_ON) % (s.source, s.commit[:12], ref)))
                        continue
```

- [ ] **Step 5: 초록을 본다**

Run: `bash plugins/spec-distill/tests/test_team_write.sh` 와 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_layout.py plugins/spec-distill/tests/test_team_files.py`
Expected: 셸 테스트 `Fail: 0`(계획을 쓰며 임시 판정 사본에서 1094개 통과). 파이썬 둘은 이 과제 앞과 같은 결과다 — 앞에서 통과하던 것이 붉어지면 멈춘다.

- [ ] **Step 6: 커밋하고 변이 넷**

```bash
git add plugins/spec-distill/scripts/team_check.py plugins/spec-distill/tests/test_team_write.sh
git commit -m "feat(spec-distill): 출처 검사가 옮긴 줄을 지금 HEAD 의 출처 파일과도 견준다"
```

커밋을 푼 사본에서 `team_check.py` 를 하나씩 바꿔 `bash <사본>/plugins/spec-distill/tests/test_team_write.sh` 를 돌리고 `.claude/e4-plan6/mutations.md` 에 적는다. 계획을 쓰며 넷을 모두 돌려 봤다.

| # | 축 | 바꾸는 것 | 붉어야 하는 행 |
|---|---|---|---|
| n1 | 삭제 | `_holds` 가 늘 참 | Step 2 의 스물하나 |
| n2 | 넓히기(받는 쪽) | 이어져 있지 않아도 줄마다 있으면 참 | 「두 줄 구간 사이에 줄이 낌」 |
| n3 | 좁히기(막는 쪽) | 같은 줄 번호에서만 견준다 | 「줄 번호 밀림」 · 「끝 줄바꿈 없는 끝 줄」 · 「줄바꿈 변환: 줄 번호가 밀린 출처」 |
| n4 | 읽는 자리 | 지금 출처를 작업 폴더에서 읽는다 | 「줄바꿈 변환: 줄 번호가 밀린 출처는 rc 0 그대로」 |

---

### Task 7: 글을 코드에 맞춘다 — 형식 정본 · 문서 락 · 미룸 표의 낡은 글 (d1 · d2 · d4 글 · d3)

**Files:**
- Modify: `SD/references/team-files.md`(§3 의 출처 글머리 둘 · 「지킬 파일 셋」 문단)
- Modify: `SD/tests/test_team_docs.py`(§3 문장 락 셋의 기대 글자)
- Modify: `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md`(`## 미룸` 의 「결과 대조의 설계 결정 셋」 행 — d3)

**Interfaces:**
- Consumes: Task 3 · 5 · 6 의 동작.

- [ ] **Step 1: 문서 락 셋의 기대 글자를 새 문장으로 바꾼다(붉음을 먼저 본다)**

`test_team_docs.py` 의 세 `assertIn` 을 아래 Step 2 의 새 문장으로 바꾼다 — ① 「같은 브랜치에서 brief 를 고쳤다 되돌린 커밋도 이 검사를 지나간다 …」 는 둘째 글머리의 새 글 전체로 ② 「같은 브랜치에 framing audit 꼴을 갖춘 파일을 새로 커밋하면 … 머지 전에 막는다.」 는 첫 글머리의 같은 구간(새 문장 둘이 든)으로 ③ 「지금 HEAD 에 그 경로의 파일이 있기만 하면 받고 …」 는 그 자리의 새 문장 「지금 HEAD 의 출처 파일은 작업 폴더가 아니라 git 객체에서 읽는다 …」 로. 단언 수는 셋 그대로다. 뒤집기 표에 d4 로 적는다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`
Expected: 그 세 단언이 붉다(형식 정본이 아직 옛 글이다).

- [ ] **Step 2: 형식 정본 §3 의 출처 글머리 둘**

첫 글머리(「출처 경로는 로드맵 `source_brief` 가 가리키는 …」)에서 세 곳을 고친다.

- 「그 꼴의 출처는 그 경로가 지금 HEAD 에 파일로 있거나 출처 커밋이 기준의 조상일 때만 받는다 — 둘 다 아니면 어긋남이다.」 → 「출처 셋 모두, 옮긴 줄이 지금 HEAD 의 그 출처 파일에 같은 글자로 이어져 있거나 출처 커밋이 기준의 조상일 때만 받는다 — 둘 다 아니면 어긋남이다.」
- 「같은 브랜치에서 넣었다 지운 기록도, … 옮긴 뒤 지운 기록도 거절된다.」 뒤에 한 문장을 더한다 — 「같은 브랜치에서 출처를 다른 내용으로 덮어썼거나 고쳐 옮긴 뒤 되돌린 사본도 거절된다 — 옮긴 줄 위에 줄이 늘어 줄 번호만 밀린 것은 받는다.」
- 「지금 HEAD 에 그 경로의 파일이 있기만 하면 받고, … 커밋별 보기에서만 보인다.」 두 문장을 지우고 그 자리에 「지금 HEAD 의 출처 파일은 작업 폴더가 아니라 git 객체에서 읽는다 — 줄바꿈 변환(`core.autocrlf`)을 켠 레포에서도 판정이 같다.」 를 둔다.

둘째 글머리(「같은 브랜치에서 brief 를 고쳤다 되돌린 커밋도 이 검사를 지나간다 — …」)는 통째로 아래로 바꾼다.

> 같은 브랜치에서 brief 를 고쳐 사본을 만든 뒤 되돌리면 어긋남이다 — 옮긴 줄이 지금 HEAD 의 brief 에 없고 출처 커밋이 기준의 조상이 아니다. 고친 brief 를 그대로 두면 지나가고, 그 고침은 PR 의 바뀐 파일 목록에 보인다.

- [ ] **Step 3: 형식 정본 「지킬 파일 셋」 문단**

- 표의 셋째 행 — 「거절하는 변경」 칸의 「결정 기록의 앞 줄을 바꾸거나 지움」 을 「결정 기록에서 갈라진 자리에 있던 줄과 기본 브랜치가 더한 줄을 바꾸거나 지우거나 차례를 바꿈」 으로, 「받는 변경」 칸의 「결정 기록 끝에 덧붙이기」 를 「과제 브랜치가 더한 결정 기록 줄(덧붙이기 · 고쳐 쓰기 · 지우기 · 차례 바꾸기)」 로 바꾼다.
- 글머리 「남은 변경이 없으면 받고 알린다 — …」 끝에 한 문장을 더한다 — 「결정 기록은 갈라진 자리의 줄이나 기본 브랜치가 더한 줄을 고쳤다 되돌렸을 때만 알린다.」
- 글머리 「과제 파일을 처음 만드는 커밋은 기준이다 — …」 끝에 한 문장을 더한다 — 「과제 파일을 지웠다 되살린 커밋의 칸은 지우기 직전 판에 견준다.」
- 그 글머리 목록에 한 줄을 더한다.

> - 결정 기록은 커밋마다가 아니라 판 셋으로 본다 — 과제 브랜치가 갈라진 자리의 기록은 끝 판 기록의 맨 앞에 글자 그대로 있어야 하고(기본 브랜치가 그 뒤 스스로 고친 줄부터는 기본 브랜치의 줄로 본다), 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판의 줄은 끝 판에 글자 그대로 · 서로의 차례대로 있어야 한다. 그 밖의 줄은 과제 브랜치가 더한 줄이고 끝 판만 본다 — 자리와 차례를 지키지 않고, 리더가 과제 브랜치에 덧붙인 `결정` 줄을 담당자가 고치거나 지워도 거절하지 않고 알리지 않는다.

- [ ] **Step 4: 문서 테스트의 초록을 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py` 와 `bash plugins/spec-distill/tests/test_stage_words.sh`
Expected: 통과. 형식 정본의 줄 수 · 낱말을 무는 다른 락이 붉어지면 그 락의 규칙을 읽고(문턱이 「실측 + 여유」 꼴이면 그 규칙대로) 고친 뒤 뒤집기 표에 적는다 — 규칙으로 설명되지 않으면 멈춘다.

- [ ] **Step 5: 미룸 표의 낡은 글을 바로잡는다(d3 — §8.3)**

설계문서 `## 미룸` 의 「결과 대조의 설계 결정 셋 — …」 행에서 「기준 판에 과제 파일이 없을 때 처음 더한 커밋을 merge 부모 차례로 고를 수 있음」 을 「기준 판에 과제 파일이 없을 때 처음 더한 커밋이 서로 조상이 아닌 둘 이상이면 검사 불가로 닫는다(「merge 부모 차례로 고를 수 있음」 은 2026-12-03 · 12-04 의 고침으로 닫혔다 — §8.3)」 로 바꾼다. 그 행의 다른 글과 다른 행은 이 걸음에서 건드리지 않는다(닫힌 행의 정리는 Task 9).

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_team_docs.py docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md
git commit -m "docs(spec-distill): 형식 정본의 결정 기록 · 출처 검사 글을 새 판정에 맞추고 미룸 표의 낡은 글을 바로잡는다"
```

---

### Task 8: 바이트 대조 · 판 · CHANGELOG (AC42 · AC41 넷째 문장)

**Files:**
- Modify: `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`
- 기록(추적 안 됨): `.claude/e4-plan6/bytes.out`

**Interfaces:**
- Consumes: Task 1 의 `bytes.sh` · `$TMPDIR/e4-plan6-old/`.

- [ ] **Step 1: 앞뒤 바이트 대조**

Run: `bash .claude/e4-plan6/bytes.sh "$PWD" "$TMPDIR/e4-plan6-old/plugins/spec-distill/scripts" "$PWD/plugins/spec-distill/scripts" > .claude/e4-plan6/bytes.out; echo $?`
Expected: 끝 줄 `같음 13 · 다름 0`, rc 0 — 결정 기록 밖 칸 · 규칙 파일 · 다른 과제 폴더 열한 자리(AC42)와 출처 커밋이 기준의 조상인 사본 두 자리(AC41)의 출력이 고치기 전과 바이트로 같다. 「다름」 이나 「픽스처」 줄이 있으면 멈추고 그 줄을 보고한다.

- [ ] **Step 2: 판**

`git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판과 이 브랜치의 판을 견준다(`git diff origin/main -- plugins/spec-distill/.claude-plugin/plugin.json`). 이 브랜치가 먼저 합친 계획의 몫으로 이미 앞서 있으면 그 번호의 다음 minor 로, 같으면 기본 브랜치 판의 다음 minor 로 올린다(patch 0) — 어느 쪽이든 「머지할 때 기본 브랜치 판 위의 다음 번호」 가 되게 한다. `gh pr list --state open` 에서 spec-distill 판을 바꾸는 PR 이 같은 번호를 잡았는지 보고 겹치면 마지막 보고에 적는다 — 번호는 바꾸지 않는다(머지 차례는 리더가 정한다).

- [ ] **Step 3: CHANGELOG**

맨 위에 `## [<판>] — <오늘 날짜>` 절을 더한다. 첫 줄에 「호출 이름은 그대로다. 결정 기록 밖 칸 · 규칙 파일 · 다른 과제 폴더의 판정은 바뀌지 않는다.」 를 두고 `### Changed` 에 넷을 적는다.

- **결과 대조의 결정 기록 판정** — 커밋마다가 아니라 브랜치의 순 변경으로 본다. 받게 된 것(과제 브랜치가 더한 줄의 고쳐 쓰기 · 지우기 · 차례 바꾸기 · merge 안 덧붙이기 · 충돌을 과제 쪽 줄 먼저 풀기)과 여전히 거절인 것(갈라진 자리의 줄 · 기본 브랜치가 더한 줄을 바꾸거나 지우거나 차례를 바꾸거나 갈라진 자리 줄 사이에 끼우기).
- **거절 문구** — 「결정 기록 앞 줄을 바꾸거나 지웠다」 가 어느 판의 어느 줄인지 대는 두 문구로 바뀌었다.
- **되돌림 알림** — 갈라진 자리의 줄이나 기본 브랜치가 더한 줄을 고쳤다 되돌렸을 때만 나온다. 과제 브랜치가 더한 줄을 고쳤다 되돌린 것은 알리지 않는다.
- **지웠다 되살린 과제 파일** — 칸의 판정을 지우기 직전 판에서 이어 본다.
- **원자료 사본의 출처 검사** — 출처 커밋이 기준의 조상이 아니면 옮긴 줄이 지금 HEAD 의 출처 파일에도 있어야 한다. 같은 브랜치에서 덮어쓰거나 고쳐 옮긴 뒤 되돌린 출처는 어긋남(1)이다 — 결과물 · 그 audit · framing 꼴 셋 다.

Run: `bash shared/tests/test_changelog_integrity.sh` 와 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_docs.py`
Expected: 통과.

- [ ] **Step 4: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 판을 올리고 계획 6 의 바뀜을 CHANGELOG 에 적는다"
```

---

### Task 9: 마지막 전체 리뷰 · 수용 기준 보고 · 미룸 · 커버리지 (AC36 · AC37)

**Files:**
- Modify: 설계문서 `## 미룸`(닫힌 행의 정리와, 미룸 · 빠짐이 있을 때)
- 기록(추적 안 됨): `.claude/e4-plan6/ac-report.md`

- [ ] **Step 1: 마지막 전체 리뷰**

리뷰 agent(쓰기 도구 없는 역할 · 가장 능력 있는 모델)에게 브랜치 전체(`git diff <base-commit>..HEAD`)와 이 계획 · 설계문서를 주고 다섯을 묻는다. 보내는 글에 Global Constraints 의 공유 잠금 줄을 그대로 싣고, 이 계획이 실은 테스트 코드는 「계획이 준 코드」 라고 밝혀 따로 읽게 한다.

1. 설계 `## Acceptance Criteria` 의 이 계획 몫 — AC39 · AC40 · AC41 · AC42 · AC36 · AC37 — 마다 한 줄씩 `AC39: 구현됨 — <근거(커밋 · 테스트 이름)>` 꼴의 판정(구현됨 · 미룸 · 빠짐 가운데 하나). AC37 은 머지 전 대조가 돌기 전이면 「미룸 — 머지 전 대조에서 잰다」 다.
2. §행 대조 「라.」 표의 d1 – d4 마다 처분대로 된 근거(AC36) — d3 은 「글」 이고 근거는 Task 7 의 미룸 표 고침 커밋이다.
3. 끝에서 끝 흐름: 담당자가 과제 브랜치의 결정 기록을 건드린다 → 결과 대조(`job_results.py check`)가 판정하고 문구를 낸다 → 단계 계산이 받음 줄을 다시 셀 때 같은 판정을 쓴다. 이 사슬에서 `guard` 를 부르는 모든 자리가 새 인자와 맞는가, 옛 판정에 기대는 글 · 주석이 남지 않았는가.
4. 더한 문구 셋(`RECORD_FORK` · `RECORD_MAIN` · `MOVED_ON`)이 확인한 사실만 담는가(`CLAUDE.md` 원칙) — 기계가 가르지 못한 까닭을 하나로 단정하지 않는가, 되돌릴 일을 말하는가.
5. `.claude/e4-plan6/flipped-tests.md` 의 줄마다 조각 번호가 그 기대값 변경을 설명하는가 — 조각이 말하지 않은 기대값 변경 · 지운 단언이 있으면 반려. 「경우 표」 의 칸마다 무는 행이 있는가.

막는 지적은 고치고, 고친 뒤 닿는 좁은 테스트를 다시 돌린다.

- [ ] **Step 2: 수용 기준 보고와 미룸**

리뷰의 판정 줄을 `.claude/e4-plan6/ac-report.md` 에 적는다. 설계문서 `## 미룸` 을 고친다.

- 「원자료 출처 검사가 내용까지 보기 …」 행과 「결과 대조의 설계 결정 셋 …」 행 — 이유 칸 끝에 「계획 6 이 닫았다(<커밋>)」 을 더한다(행은 지우지 않는다).
- 「계획 6 의 머지 전 전체 스위트 대조(AC37)」 행을 더한다 — 이유 「계획 6 구현은 공유 스위트 잠금 아래 전체 스위트를 돌리지 않는다(계획 Task 9 Step 2) — 리더의 머지 전 대조가 한 번 잰다」, 받는 곳 `E4`.
- 리뷰가 「미룸」 · 「빠짐」 으로 판정한 것이 있으면 한 행씩 더한다(항목 · 이유 · 받는 곳).

- [ ] **Step 3: 커버리지**

Run: `python3 <spec-distill 설치본>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md .claude/e4-plan6/ac-report.md --acs "AC39~AC42 · AC36 · AC37"`
Expected: 빠진 AC 가 없다. 있으면 그 AC 의 판정 줄 · 미룸 행을 채우고 다시 돈다.

- [ ] **Step 4: 커밋과 마지막 보고**

```bash
git add docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md
git commit -m "docs(spec-distill): 계획 6 의 수용 기준 판정과 미룸을 설계문서에 적는다"
```

마지막 보고(결과 파일)에 싣는다 — 수용 기준 판정 줄 · 뒤집기 표 전체 · 변이 결과(`mutations.md`) · 바이트 대조 끝 줄 · 판과 겹친 PR · 띄운 하위 agent 마다 모델과 이유 · 하지 못한 것.
