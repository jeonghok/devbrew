---
name: tmp-cleanup-leaks
type: design
created_at: 2026-12-09
next_phase: superpowers:writing-plans
---

# 임시 폴더 · 바이트코드 캐시 · 일꾼 자원 정리 · Design

> 이슈 #392(레포 스크립트 · 테스트가 흘리는 임시 폴더 · 캐시)와 #393(지휘가 흘리는 일꾼 폴더 · 대조 사본 · worktree)을 고쳐 닫는다. 만드는 쪽은 있는데 지우는 쪽이 없거나 너무 늦게 도는 자리마다, 지울 주인과 때를 정한다.

## Context / Why

2026-12-05 디스크가 99%(남은 3.3GB)까지 찼다. 정리하며 찾은 원인이 두 이슈로 갈렸다.

- **#392** — 레포 스크립트 · 테스트. 지휘 방식과 상관없이 devbrew 를 쓰거나 테스트를 돌리는 모두에게 생긴다.
- **#393** — 지휘(epic-conductor). 긴 로드맵을 지휘할 때 생긴다.

두 이슈 모두 「먼저 확인할 것 — 정말 문제인가」를 달았다. 2026-12-09 에 재 보니 둘 다 지금도 샌다.

| 자리 | 2026-12-09 값 | 누가 만드나 |
|---|---|---|
| `$TMPDIR/qg-codex-rev-*` · `qg-art-codex-*` | 3,682 · 2,323 (하루 500–1,200 증가, 실제 codex 실행은 30개 — 나머지는 가짜 codex 테스트) | `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` |
| `$TMPDIR/docreview-*` | 235 | `shared/tests/fixtures/docreview/cases.sh` |
| `$TMPDIR/tmp.*` | 1,314 | 여러 테스트의 맨 `mktemp -d`(출처 미분류) |
| `~/Library/Caches/com.apple.python` | 1.3GB (12-05 정리 뒤 다시 자람). 임시 경로 몫 952MB, 그 가운데 큰 몫은 `tmp.*/wt/.venv` 의 pip · setuptools | `run-test-selection.sh` 가 venv 를 만들 때 pip 가 바이트코드를 미리 만든다 |
| 열린 로드맵의 `files/tmp` | context-economy 2.4GB · test-method-rework 931MB | 일꾼 임시 폴더(대부분 변이 사본) |
| worktree | 145개 — `agent-*` 107 · 잠긴 것 24 · 중첩 6 | 하위 agent 격리 · qg |

이슈의 짐작과 다른 것 하나: #392 관찰 2 는 바이트코드 캐시가 「레포를 복사해 돌리는 실행」에서 샌다고 봤다. 실제 가장 큰 몫은 venv 준비다. pip 는 설치하면서 바이트코드를 일부러 만들기 때문에 `PYTHONDONTWRITEBYTECODE` 가 막지 못한다. 스위트 대조 사본의 몫은 하나에 400KB 남짓이다.

## Goals

- G1. qg codex 리뷰어 두 스크립트가 끝날 때 작업 폴더를 지운다 — 실제 실행 · 테스트 모두.
- G2. 스위트 한 번을 돌린 뒤 `$TMPDIR` 에 테스트가 남긴 항목이 없다(이번 PR 에서 잰 값으로 보인다).
- G3. `run-test-selection.sh` 와 `merge_check.py` 가 돌린 Python 의 바이트코드 캐시가 그 실행의 임시 폴더와 함께 사라진다.
- G4. 변이 사본은 만든 사람이 결과를 적은 즉시 지운다 — `docs/testing.md` 와 담당자 지시문에 적는다.
- G5. 에픽이 머지되면(걸음 6) 그 에픽 몫 일꾼 임시 폴더 · 남긴 대조 사본 · 리뷰 묶음을 지휘자가 지운다 — 로드맵 끝까지 기다리지 않는다.
- G6. 걸음 4 가 걸음 3 이 놓은 옛 에픽 worktree 를 치우고, 에픽 worktree 와 그 에픽의 agent worktree 는 걸음 6 이 치운다. 잠금 때문에 남지 않는다.
- G7. 스위트 대조가 사본을 만들기 전에 남은 공간을 보고, 모자라면 띄우지 않고 알린다.

## Non-goals

- 일꾼 폴더를 결과물 · 작업물 둘로 나누기(Approaches ③). 결과물 경로를 읽는 곳을 전부 바꿔야 한다.
- `## 자원` 에 PR 칸을 더해 PR 머지마다 정리하기(Approaches ②).
- worktree 를 만드는 자리를 한 곳으로 모으기 · 중첩 금지(설명 단계의 「나」 — 사용자가 「가」 를 골랐다).
- `roadmap-status` 에 남은 worktree · 폴더 크기 보이기.
- 이미 쌓인 것(지금의 `$TMPDIR` 6,000여 개 · 캐시 1.3GB · 열린 로드맵의 `files/tmp`)을 지우기. 머지 뒤 따로 보이고 확인받아 지운다.
- Claude Code 자체가 쌓는 것(`~/.claude/projects` · `jobs` 등).

## Anti-goals

- 지휘자가 아직 읽어야 하는 결과물(PR 본문 초안 · 판정 · 기준값 · 옮김 원문)을 지우는 것. 정리가 결과를 잃게 하면 실패다.
- 남이 쓰는 worktree 의 잠금을 푸는 것 — 살아 있는 다른 세션의 agent worktree 를 지우면 실패다.
- 안 올린 커밋이나 git 밖 기록이 있는 worktree 를 묻지 않고 지우는 것.
- codex 「결과 못 냄」 기록(degrade)이 정리 때문에 사라지거나 순서가 바뀌는 것.
- 공간 확인이 실제로는 충분한데 대조를 막는 것(거짓 막힘).

## Constraints

- 셸 스크립트는 macOS bash 3.2 에서 돈다 — `set -u` 아래 빈 변수 · 비ASCII 글자 앞 `$var` 를 조심한다(`${var}` 중괄호).
- 판 올림: 설치본이 바뀌는 PR 마다 그 플러그인 판을 한 번 올리고 `CHANGELOG.md` 에 적는다(CLAUDE.md). `shared/test-selection/` 은 quality-gates · spec-distill 이 심볼릭 링크로 싣는다.
- 레포 문서 · 커밋 설명 · PR 본문은 한국어. PR 2 가 더하는 출력 글은 고정하지 않고, 시험은 문장을 단언하지 않는다(2026-12-10 결정).
- `ledger cleanup` 의 안전 규칙(표지를 쥔 세션만 · 심볼릭 링크 거절 · 일회용 판정 · 스위트 잠금 중 대조 사본 거절)은 그대로 둔다.
- 테스트를 쓰거나 고치기 전에 `docs/testing.md` 를 따른다. 잠금 해제 · 지우기 판정은 「믿지 않는 입력의 검증」 · 「경로와 링크의 울타리」 에 닿으므로 보안 갈래로 다룬다(변이 넷 + 양성 대조).

## Approaches

**#393 — 세 방법을 견줬고 ① 을 골랐다(사용자 결정, 2026-12-09).**

| | 하는 것 | 얻음 | 내줌 |
|---|---|---|---|
| ① 만든 사람이 사본을 바로 지움 + 머지 뒤 에픽 몫 정리 | 일꾼은 변이 사본을 즉시 지운다. 걸음 6 이 그 에픽의 `## 자원` 줄을 지운다. 걸음 4 가 옛 에픽 worktree 를 치운다(에픽 worktree 는 걸음 6). 대조 전에 공간을 본다 | 크기의 대부분(변이 사본)이 만든 자리에서 사라진다. 나머지는 이미 worktree 를 지우는 걸음 6 에 얹는다 | PR 이 여럿인 에픽은 작은 결과물이 마지막 PR 머지까지 남는다 |
| ② PR 머지마다 그 PR 몫 정리 | `## 자원` 에 PR 칸을 더하고 걸음 3 · 4 · 5 가 채운다 | 단위가 가장 촘촘하다 | 바꿀 곳이 ① 의 두세 배 |
| ③ 일꾼 폴더를 결과물 · 작업물로 나눔 | 일꾼이 끝나면 작업물 폴더를 지운다 | 가장 깔끔하다 | 결과물을 읽는 곳 전부를 바꿔야 한다 — 「정리 시점만 앞당긴다」 범위 밖 |

**#392 바이트코드 캐시 — (a) 를 골랐다(사용자 결정, 2026-12-09).**

- (a) `PYTHONPYCACHEPREFIX` 를 그 실행의 임시 폴더 안으로 돌린다 — pip 가 일부러 만드는 것까지 잡고, 폴더를 지우면 함께 사라진다. qg 가 사용자 프로젝트에서 돌 때도 같이 고쳐진다.
- (b) pip 에 바이트코드를 만들지 말라는 옵션을 준다 — pip 만 막는다.

#392 의 나머지(codex 작업 폴더 · 테스트 임시 폴더 · 변이 지침)는 방법이 하나다.

## 설계

### §1 레포 스크립트 · 테스트 (#392 — PR 1)

> 2026-12-09 정정 — 같은 #392 를 고친 #437(`docs/superpowers/specs/2026-12-09-temp-pyc-leak-design.md`)이 먼저 머지됐다. §1.1 의 작업 폴더 지우기 · 이름 꼴, §1.2 의 테스트 누수 고침, §1.4 의 변이 지침은 그쪽 구현을 따른다(사용자 결정 — 겹치는 곳은 main 을 따른다). PR 1 에 남는 것은 §1.3 과, §1.1 의 artifact 러너가 프롬프트 생성기 stderr 를 작업 폴더 안 파일로 돌리지 않는 것이다. #437 설계는 qg 차등 테스트와 `merge_check.py` 사본의 `.pyc` 를 「하지 않는 것」으로 뺐다.

**§1.1 codex 리뷰어 작업 폴더**

- `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` 의 EXIT trap 이 degrade 기록 **뒤에** 작업 폴더를 지운다.
  - 본보기는 형제 스크립트 `shared/docreview/scripts/run_docreview_codex_reviewer.sh:92` 의 `trap 'rm -rf "$SCRATCH"; _degrade_if_empty …' EXIT` 이다. 다만 순서는 degrade 먼저, 지우기 나중이다 — degrade 가 작업 폴더의 파일을 읽을 수 있기 때문이다(빌더가 확인).
  - qg 두 스크립트는 degrade 만 하는 trap 을 `SCRATCH` 를 만들기 **전에** 건다. 지우기를 담은 trap 은 가드된 대입이 성공한 **뒤에** 다시 건다.
    - 앞에서 거는 꼴(`${SCRATCH:-}` 가드)은 호출한 쪽 환경의 `SCRATCH` 를 만들기 전 종료가 지운다 — 최종 리뷰가 재현했고, 기존 락 `shared/tests/test_codex_runner_scratch_trap_order.sh` 의 축 A 가 이 순서를 지킨다(2026-12-09 정정).
- 이름 꼴을 `mktemp -d "${TMPDIR:-/tmp}/qg-codex-rev.XXXXXX"` · `…/qg-art-codex.XXXXXX` 로 바꾼다 — macOS `-t` 가 `XXXXXX` 를 글자 그대로 남기는 문제. 같은 꼴은 `publish-comment.sh:55` 에 이미 있다.
- 디버그용으로 남기는 스위치는 두지 않는다(내 판단 — 형제 docreview 스크립트에도 없고, 필요하면 codex 출력은 degrade 사유와 stderr 로 보인다).

**§1.2 테스트가 남기는 임시 폴더**

- 스위트를 테스트 파일마다 **빈 `TMPDIR`** 으로 돌려, 끝난 뒤 남은 항목이 있는 파일을 찾는다. 찾은 파일마다 EXIT trap 정리를 붙인다.
- 알려진 것은 `shared/tests/fixtures/docreview/cases.sh` 의 `mktemp -d -t docreview-XXXXXX` · `docreview-r1tpl-XXXXXX` 다. `tmp.*` 1,314개의 출처는 위 측정으로 가린다.
- 찾은 누수는 상한 없이 전부 고친다(내 판단 — 고침이 테스트마다 trap 한 줄이고, G2 가 「남지 않는다」이다). 고칠 수 없는 것만 AC3 에 이유를 적는다.
- 영구 확인(스위트 전후로 `$TMPDIR` 개수를 보는 락)은 두지 않는다(사용자 확인, 2026-12-09). 이 PR 에서 전후 측정을 한 번 보인다.

**§1.3 바이트코드 캐시**

- `shared/test-selection/run-test-selection.sh` 가 준비 명령(`setup_cmd_of` — venv · pip install 등)과 러너를 돌릴 때 `PYTHONPYCACHEPREFIX` 를 **그 실행이 지우는 임시 폴더** 아래로 정한다.
  - 조건: 모든 종료 경로에서 함께 지워진다 · 일회용 트리의 `git status` 에 보이지 않는다 · 사용자가 이미 `PYTHONPYCACHEPREFIX` 를 비어 있지 않은 값으로 정했으면 덮지 않는다(내 판단 — 사용자의 선택을 존중. 빈 값은 Python 도 안 정한 것으로 본다).
  - 준비 명령과 러너 **둘 다**에 건다(내 판단 — 일회용 트리는 실행 뒤 통째로 지워지므로, 러너의 캐시도 어차피 다음 실행이 다시 쓰지 못한다. 잃는 것이 없다).
  - 자리는 빌더가 정한다(예: 스크립트가 만든 임시 폴더 · 일회용 트리 밖).
- `plugins/spec-distill/scripts/merge_check.py` 가 테스트 명령을 돌릴 때도 같은 변수를 사본별 임시 폴더(`tmps[side]` — `drop_tmps` 가 지운다) 아래로 정한다.
- 기존 `PYTHONDONTWRITEBYTECODE=1` 은 그대로 둔다.

**§1.4 변이 지침**

- `docs/testing.md` 「망가뜨려 보기」 에 한 줄을 넣는다: 사본은 바뀌는 파일이 있는 폴더만 만든다(플러그인 폴더 · `git archive <rev> <경로>`), 결과를 적은 뒤 사본을 지운다.

### §2 지휘 (#393 — PR 2)

**§2.1 일꾼이 변이 사본을 바로 지운다**

- `plugins/spec-distill/references/conductor-dispatch.md` 「늘 싣는 것」 5 를 고친다.
  - 지금 「하위는 자기 폴더만 쓰고 지운다」는 지켜지지 않는 문장이다(지휘자가 다시 읽는 결과물이 같은 폴더에 있다).
  - 고친 뜻: 하위는 자기 폴더만 쓴다 · 변이 사본 같은 일회용 사본은 결과를 적은 즉시 지운다 · 폴더 꼭대기의 결과물은 두고, 폴더는 머지 뒤 지휘자가 지운다.
- 하위가 띄우는 하위 agent(과제 구현 · 리뷰)에게도 이 줄을 싣게 한다 — 스위트 잠금 줄처럼.

**§2.2 머지 뒤 그 에픽 몫을 지운다**

- `conductor_ledger.py cleanup` 에 에픽 단위 꼴을 더한다: `cleanup --roadmap <로드맵> --session <세션> --epic <에픽>`.
  - 대상: `## 자원` 에서 에픽 칸이 그 에픽이고, 일회용 판정(`disposable_kind`)이 `file`(종류 `tmp` 만) · `merge` · `pack` 인 줄.
  - `relay` · `report` 는 지우지 않는다(내 판단 — 옮김 대조 · 판정 보관이 로드맵 끝까지 읽을 수 있고 크기가 작다). 로드맵 끝(걸음 7) 정리는 그대로 남는다.
  - 에픽 칸이 비었거나 다른 줄은 건드리지 않는다. 그 에픽이 `## 살아 있는 agent` 에 남아 있으면 그 agent 의 폴더는 건너뛰고 알린다.
  - 줄마다 기존 단건 `cleanup` 의 규칙을 그대로 쓴다(스위트 잠금 중이면 대조 사본은 거절 등). 하나가 실패해도 나머지는 지운다.
  - 종료 코드(내 판단 — 기존 단건 코드의 뜻을 따른다): 0 대상이 모두 지워졌다 · 1 건너뛴 것이 있다(살아 있는 agent · 스위트 잠금 중 — 나중에 다시 부르면 된다) · 3 지우지 못한 것이 있다(1 과 3 이 함께면 3) · 5 표지를 쥐지 않았다.
- `conducting-step-6.md` 기본값의 「머지된 에픽의 worktree 는 … `ledger cleanup` 으로 지운다」 바로 뒤에, 같은 자리에서 `ledger cleanup --epic` 을 부른다고 적는다.
- 걸음 5 의 「리뷰가 끝나면 합친 사본과 리뷰 묶음을 `ledger cleanup` 으로 지운다」는 그대로 둔다 — 그 줄을 놓친 사본을 걸음 6 이 거둔다.

**§2.3 에픽 worktree 와 agent worktree 를 치운다**

- `conducting-step-4.md` 에: 하위 agent 길에서는 걸음 3 이 에픽 worktree 로 다시 적고 놓은 **옛 에픽 worktree 만** 지운다 — 그 자리를 이어받은 agent 가 돌아와 그 worktree 를 에픽 worktree 로 다시 적은 뒤에, 작업 기록 폴더(실행 방식의 작업 폴더)를 백업하고 지운 다음 `ledger cleanup --roadmap <로드맵> --session <세션> --path <옛 에픽 worktree> --unlock`. 지휘자는 그 worktree 안에 서 있지 않는다. 지금의 에픽 worktree 와 그 에픽의 다른 agent worktree 는 걸음 6 까지 둔다(재리뷰가 같은 agent 를 이어 부른다 — `conductor-dispatch.md`). 종료 코드는 0 지움 · 1 남겨 둔 것(보이고 묻는다) · 2 + 폴더 없음 = 이미 치워짐 · 3 실패.
  - 세션 담당자 길에서는 걸음 4 가 아무것도 지우지 않는다. 세션을 닫은 뒤 걸음 6 이 에픽 worktree 를 중첩된 하위 agent worktree 째 지운다(주인이 죽어 중첩은 `--unlock` 이 필요 없다).
  - `conducting-step-6.md` 에: 에픽의 PR 이 머지됐고 그 에픽의 `## 살아 있는 agent` 줄이 없으면 `ledger cleanup-check` 뒤 `ledger cleanup ... --path <에픽 worktree> --unlock`(하위 agent 길의 에픽 worktree 는 이 지휘 세션이 잠근 agent worktree 다), `## 자원` 의 그 에픽 다른 agent worktree 도 같게, 이어서 `cleanup --epic`(종료 코드 1 이면 나중에 다시). 브랜치는 지우지 않는다.
  - `ledger cleanup-check` 는 지우기와 같은 확인(바뀐 파일 · 닿지 않는 HEAD · 잠금)을 중첩 worktree 까지 돌리되 아무것도 지우지 않는다.
  - 경로의 출처(내 판단): Claude Code 의 Agent 도구는 격리 worktree 에 변경이 남으면 결과에 그 worktree 경로와 브랜치를 싣는다. 그 값을 쓴다. `git worktree list` 를 훑어 `agent-*` 를 짚어 내는 길은 쓰지 않는다 — 다른 세션의 agent 와 가를 수 없다.
  - `## 자원` 에 없는 worktree 도 단건 `cleanup` 이 받는다(`require_user_worktree` 는 등록된 worktree 인지만 본다). 지휘 세션은 표지를 쥐고 있으니 `--roadmap` · `--session` 을 줄 수 있다.
- `ledger cleanup` 의 worktree 갈래를 넓힌다.
  - **잠금.** 잠금 사유가 Claude agent 꼴(`claude agent <이름> (pid <N> start <시각>)`)일 때만 풀 수 있다. 그 pid 의 프로세스가 없으면 풀고 지운다. 살아 있으면, 지휘자가 그 agent 가 돌아온 것을 알고 `--unlock` 을 넘긴 때만 푼다(걸음 4 · 6). 다른 꼴의 잠금은 `--unlock` 이 있어도 풀지 않는다. 풀지 않으면 아무것도 지우지 않고 이유를 보인다.
    - 실제 사유 줄(2026-12-10, `git worktree list --porcelain`): `locked claude agent agent-aec8fc91ffc9a22f5 (pid 26612 start Thu Dec  3 10:35:32 2026)`. 이 pid 는 agent 가 아니라 agent 를 띄운 **세션** 프로세스다 — 세 세션이 agent worktree 21개를 쥐고, agent 가 끝난 뒤에도 세션이 사는 동안 잠금이 남는다. 그래서 pid 가 살아 있다는 것은 agent 가 아직 돈다는 뜻이 아니고, 끝났는지는 지휘자만 안다.
    - 생존은 `os.kill(pid, 0)` 으로 본다(없음 → 죽음 · 권한 거부 → 살아 있음 · 그 밖의 실패 → 풀지 않는다). 시작 시각은 비교하지 않는다 — 하니스가 UTC 로 적고 `ps` 는 지역 시각 · 지역 말로 내서 비교가 살아 있는 주인을 죽은 것으로 읽었다(2026-12-10 실측). pid 가 재사용됐으면 살아 있는 것으로 보여 풀지 않을 뿐이다(닫힌 쪽).
  - **안 올린 커밋.** 지우기 전 확인(`dirty_lines`)에 하나를 더한다: HEAD 가 detached 이고 그 커밋이 다른 어느 ref(브랜치 · 원격 브랜치 · 다른 worktree 의 HEAD)에서도 닿지 않으면 「남은 것」으로 보인다. 브랜치에 서 있으면 브랜치가 남으므로 지워도 된다(지금처럼 브랜치는 지우지 않는다).
  - **중첩.** 지울 worktree 아래에 등록된 다른 worktree(qg 의 `qg-base-*` 등)가 있으면 그것들도 같은 규칙으로 먼저 지운다. 하나라도 지울 수 없으면 바깥도 지우지 않는다.
  - 이 확장은 걸음 6 의 에픽 worktree 정리에도 그대로 적용된다(더 안전해질 뿐이다).

**§2.4 대조 전에 남은 공간을 본다**

- `merge_check.py run` 이 사본을 만들기 전에 기계 상태 폴더 자리의 남은 공간을 본다.
  - 필요량(내 판단): 대조할 브랜치 끝 커밋의 추적 파일 크기 합 × 3 + 2GiB. 사본 두 벌에 테스트가 만드는 것을 더한 값이다. 숫자는 이 PR 에서 실제 대조 한 번의 최대 크기를 재서 맞춘다.
  - 모자라면 사본을 만들지 않고 종료 코드 3(검사 불가)으로 끝난다. 사유 줄에 필요량 · 남은 양을 쉬운 말로 적는다. 새 종료 코드는 만들지 않는다 — 걸음 5 는 3 의 사유를 이미 사용자에게 보인다.

### §3 하지 않는 것

- Non-goals 의 다섯 가지.
- 정리를 자동으로 돌리는 훅 · 주기 작업. 정리는 걸음 4 · 6 의 지시와 스크립트 호출로 한다.

### §4 PR 나누기와 판 올림

- **PR 1 (#392)** — 브랜치 `fix/tmp-cleanup-leaks`. 이 설계문서를 함께 싣는다.
  - quality-gates 판 올림(스크립트 · `shared/test-selection` 링크).
  - spec-distill 판 올림(`merge_check.py` · `shared/test-selection` 링크).
  - 본문에 `Closes #392`.
- **PR 2 (#393)** — PR 1 머지 **뒤에** 착수하고 `origin/main` 에서 새 브랜치를 딴다. spec-distill 판 올림. 본문에 `Closes #393`.
- 판의 자리(내 판단): PR 1 은 고침이라 patch(quality-gates · spec-distill), PR 2 는 `cleanup --epic` 이라는 새 꼴이 생기니 spec-distill minor. 머지 직전 기본 브랜치의 판을 `git diff` 로 직접 견주고 그 위의 다음 번호를 쓴다.
  - PR 1 을 바탕으로 쌓지 않는다(바탕 브랜치를 지우면 쌓인 PR 이 닫힌다).
- 구현 커밋에는 `Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md` 트레일러를 단다.

## Acceptance Criteria

PR 1 — AC1 · AC2 · AC6 은 #437 이 먼저 채웠다(위 §1 정정). `set -u` 중단 경로는 따로 돌리지 않는다 — SIGTERM 중단과 같은 EXIT trap 을 탄다. AC3 의 남은 항목은 이제 main 의 스위트(`tools/suite/run-all.sh`)가 대상마다 실패로 친다. PR 1 은 AC3 · AC4 의 전후 측정과 AC5 를 보인다.

- AC1. 두 codex 리뷰어 스크립트를 성공 · degrade · `set -u` 중단 · 작업 폴더 생성 실패 경로로 돌린 뒤 `$TMPDIR` 에 그 스크립트의 작업 폴더가 남지 않는다. degrade 산출물은 지금과 같다.
- AC2. 작업 폴더 이름에 `XXXXXX` 가 글자 그대로 남지 않는다.
- AC3. 빈 `TMPDIR` 으로 전체 스위트를 한 번 돌린 뒤 남은 항목 수를 PR 본문에 싣는다. 0 이 아니면 남은 것마다 이유를 적는다.
- AC4. `test_run_test_selection.sh` 를 돌린 전후로 `~/Library/Caches/com.apple.python` 아래 그 실행의 임시 경로 몫이 늘지 않는다.
- AC5. 사용자가 정한 `PYTHONPYCACHEPREFIX` 는 덮이지 않는다.
- AC6. `docs/testing.md` 에 변이 사본의 크기 · 정리 줄이 있다.

PR 2

- AC7. `cleanup --epic` 은 그 에픽의 `tmp` · 대조 사본 · 리뷰 묶음 줄만 지운다. `relay` · `report` · 다른 에픽 · 에픽 칸이 빈 줄 · 살아 있는 agent 의 폴더는 남는다.
- AC8. 잠긴 agent worktree 는 주인 pid 가 죽었거나 `--unlock` 을 받았을 때만 풀려 지워진다. 살아 있는 주인의 잠금은 `--unlock` 없이 풀리지 않고, 다른 꼴의 잠금은 `--unlock` 이 있어도 풀리지 않는다.
- AC9. detached HEAD 의 커밋이 어느 ref 에서도 닿지 않으면 지우지 않고 「남은 것」으로 보인다.
- AC10. 중첩 worktree 하나라도 지울 수 없으면 바깥도 지우지 않는다.
- AC11. 남은 공간이 필요량보다 적으면 `merge_check.py` 가 사본을 만들지 않고 종료 코드 3 과 쉬운 사유를 낸다. 넉넉하면 지금과 같이 돈다.
- AC12. `conductor-dispatch.md` · `conducting-step-4.md` · `conducting-step-6.md` 에 §2.1–§2.3 의 줄이 있고, 「하위는 자기 폴더만 쓰고 지운다」 같은 지켜지지 않는 문장은 남지 않는다.

## Files to Modify

PR 1
- `plugins/quality-gates/scripts/run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh`
- `shared/test-selection/run-test-selection.sh`
- `plugins/spec-distill/scripts/merge_check.py`
- `shared/tests/fixtures/docreview/cases.sh` 와 측정으로 찾은 테스트 파일들
- `docs/testing.md`
- 판 · CHANGELOG: `plugins/quality-gates/` · `plugins/spec-distill/`

PR 2
- `plugins/spec-distill/scripts/conductor_ledger.py`
- `plugins/spec-distill/scripts/merge_check.py`
- `plugins/spec-distill/references/conductor-dispatch.md` · `conducting-step-4.md` · `conducting-step-6.md`
- 판 · CHANGELOG: `plugins/spec-distill/`

## 테스트할 자리

- 리뷰어 스크립트: 종료 경로별로 작업 폴더가 지워지는지, degrade 산출물이 그대로인지. 기존 `test_codex_runner_degrade_contract.sh` 옆에 둔다.
- `run-test-selection.sh`: venv 준비가 있는 픽스처에서 캐시 위치가 그 실행의 임시 폴더 아래인지(`PYTHONPYCACHEPREFIX` 로 `/usr/bin/python3` 의 기본 위치를 쓰지 않는지), 사용자 값이 보존되는지.
- `conductor_ledger.py cleanup --epic`: 대상 · 비대상 줄을 섞은 기계 상태에서 지워지는 것과 남는 것. 「없어야 한다」 확인마다 「있을 때 잡힌다」 짝을 둔다.
- 잠금 판정: 주인 죽음 · 살아 있음(`--unlock` 있음 · 없음) · 다른 꼴 사유(`--unlock` 있어도) · 생존 확인 실패. 보안 갈래 — 변이(삭제 · 추가 · 반전 · 형태 바꾸기)로 RED 를 보이고 양성 대조를 둔다.
- 안 올린 커밋 · 중첩 worktree.
- `merge_check.py` 공간 확인: 남은 공간을 가짜로 줄 수 있는 자리(함수 하나)를 두어 모자람 · 넉넉함 두 경우를 본다.

## Verification Plan

- PR 1: 빈 `TMPDIR` 으로 전체 스위트를 한 번 돌리고 전후 `$TMPDIR` 항목 수 · 캐시 크기를 표로 싣는다(Context 의 표와 같은 칸). 실제 codex 리뷰 한 번을 돌려 작업 폴더가 남지 않는지 본다.
- PR 2: 임시 레포에 로드맵 기계 상태를 만들어 걸음 6 의 `cleanup --epic` 과 걸음 4 의 agent worktree 정리를 끝에서 끝으로 걸어 본다. 잠금은 실제 Claude agent 잠금 꼴의 사유로 건다.
- 두 PR 모두 머지 전에 qg 를 돌린다.

## 미룸

- 이미 쌓인 것 정리 — 머지 뒤 사용자에게 수 · 크기를 보이고 확인받아 지운다.
- worktree 자리 통일 · 중첩 금지 · 읽기 화면에 보이기 — 이번 정리로 다시 쌓이면 새 이슈로.

## 빌더에게 맡긴 것

- §1.3 의 캐시 폴더 정확한 자리.
- §1.2 의 측정 방법(테스트 파일마다 빈 `TMPDIR` 으로 돌리는 러너 꼴).
- §2.4 필요량 공식의 계수 — 실측으로 맞춘다.
- `cleanup --epic` 의 출력 꼴 — 지운 것 · 건너뛴 것 · 실패한 것이 한 줄씩 보이면 된다.

## 결정 기록

- 2026-12-09 사용자: #393 은 「가 — 정리 시점만 앞당긴다」. worktree 자리 통일은 하지 않는다.
- 2026-12-09 사용자: #393 은 Approaches ①, #392 캐시는 (a). 임시 폴더 누수를 지키는 영구 락은 두지 않는다.
- 2026-12-09 사용자: #437 이 먼저 머지돼 PR 1 은 main 을 합치고, 겹치는 곳은 main 을 따른다. 남는 범위는 §1.3 과 artifact 러너의 생성기 stderr 다.
- 2026-12-10 사용자: PR 2 는 말 지침을 걷어내는 방향을 따른다 — 공간 검사의 고정 문장 · plain-language 제약 · 걸음 6 의 「그 줄들을 보인다」 를 뺀다. 시험은 문장을 단언하지 않는다.
- 2026-12-10 사용자: 잠금 판정을 가볍게 줄인다 — 주인 프로세스가 없으면 풀고, 살아 있으면 지휘자가 `--unlock` 을 넘길 때만 푼다. 시작 시각 비교 · 로캘 · 조상 판정을 뺀다(하니스가 UTC 로 적어 살아 있는 주인을 죽은 것으로 읽은 실측 결함).
- 2026-12-10 사용자: 「에픽 worktree 는 걸음 6 까지」 — 최종 리뷰가 걸음 3(돌아온 agent 의 worktree 를 에픽 worktree 로 다시 적고 옛 것을 놓는다)과 걸음 4(돌아온 agent 마다 지운다)의 충돌을 찾은 뒤 정했다. 재리뷰가 같은 agent 를 이어 부르므로 걸음 4 는 놓은 옛 에픽 worktree 만 지우고, 에픽 worktree 와 다른 agent worktree 는 걸음 6 이 지운다(AC12 의 걸음 4 · 6 줄도 이에 맞춘다).
