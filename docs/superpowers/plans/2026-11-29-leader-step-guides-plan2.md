# 리더 덜기와 다시 띄우기 — 계획 2 비우고 잇기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 걸음 경계에서 리더가 자리를 적고 표지를 푼 뒤 비우기를 권하고, 같은 터미널에서 비운 뒤 지휘자를 한 줄로 부르면 넘겨받기 질문 없이 · 살아 있는 세션 담당자를 잃지 않고 · 앞 세션의 질문과 다음 할 일을 원천과 견줘 같은 자리에서 잇게 한다(설계 G0 의 수단 G3).

**Architecture:** 새 명령 `conductor_note.py`(자리 글 쓰기 · 보기 · 지난 시간)를 두고, 맞추기 명령(`conductor_sync.py`)에 구간 셋을 더한다 — 앞 세션의 질문 창 줄 내리기(`conductor_status.py waiting lower-others` 를 부른다) · 다른 터미널의 리더가 띄운 담당자 가르기(세션 담당자 구간 고침) · 끝의 지난 시간과 자리 글. 지난 시간은 명령이 첫 쓰기를 하기 전에 읽어 두었다가 끝에 낸다. 끊고 잇기 지시서(`conducting-resume.md`)를 §3 대로 고쳐 쓰고, 차례 · 걸음 1 · 3 · 4 · 6 지시서와 리더 역할 문서 두 벌이 그 자리를 가리킨다. 표지 파일의 꼴과 `conductor_state` 의 표지 함수는 바꾸지 않는다.

**Tech Stack:** Python 3.9 문법(표준 라이브러리) · unittest · bash 테스트(`shared/tests/assert.sh`) · git · `hc`(있으면 — 테스트는 가짜 `hc`).

**Spec:** `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` — 이 계획은 설계 §6 표의 계획 2 줄(§3 · 맞추기 명령에 더하는 셋 · 끊고 잇기 지시서 고쳐 쓰기, AC14 ~ AC21)과 §6 아래 문단이 계획 2 에 준 것(리더 역할 문서 세 줄 가운데 앞의 둘 · AC34 · 계획 2 머지 뒤 AC36)을 구현한다.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 기준이다. 「레포마다 다른 값(경로 · 테스트 명령 · 기본 브랜치 · 모델 · 판 번호 파일)은 스크립트에 박지 않고 지금의 해결자와 레포 설정에서 읽는다」(설계 Constraints).
- 「비우기 · 압축은 사용자만 한다(D16 · S13). 리더는 자리를 알리고 권할 뿐이다」(설계 Constraints). 시간이나 맥락 크기를 재서 저절로 비우거나 권하는 문턱을 코드에 두지 않는다 — 「얼마가 오래인지는 리더가 정해 밝힌다」(§3.1).
- 사용자 말 「하드코딩으로 고치려 하지 마」(결정 기록 2026-11-26) — §3.3 끝의 두 문장(「이 다섯 자리 밖에서는 두 줄을 주지 않는다. 담당자나 돌고 있는 일을 기다리는 중이면 무엇을 기다리는지를 말한다.」)은 지시서의 글로 짓는다. 특정 문구나 자리를 코드에 박아 막지 않는다.
- 「표지 파일의 꼴은 바꾸지 않는다」(§3.4 · AC16). `conductor_state.acquire` · `release` · `takeover` 의 동작을 바꾸지 않는다 — E4 계획 2 가 그 자리를 고칠 수 있다.
- 「기계 상태를 쓰는 명령은 표지를 쥔 세션만 돌린다. 상태 폴더 쓰기는 지금의 writer 를 거친다」(설계 Constraints) — 자리 글 쓰기는 `nofollow_write.replace_bytes` 를 거친다. 맞추기 명령은 기계 상태를 직접 쓰지 않고 지금의 스크립트를 부른다.
- 맞추기 명령은 「표의 줄을 지우거나 담당자를 닫는 일은 하지 않고 어긋난 줄을 낸다」(§2) — 「지울 줄」 도 내기만 한다(§3.7).
- 호출 이름(`epic-conductor`) · 스크립트 접두(`conductor_`) · 상태 폴더 · 브랜치의 `conductor` 글자는 그대로다. 새로 쓰는 글은 「리더」 를 쓰고 옮기거나 남는 글의 「지휘자」 는 고치지 않는다(계획 4 의 몫).
- 계획 3(머지 준비 담당자) · 계획 4(낱말)의 몫은 쓰지 않는다 — 리더 역할 문서의 셋째 줄(「머지 준비는 담당자에게 맡기고 …」) · `### 6. 통합 리뷰어` · 걸음 5 지시서의 머지 준비 글은 건드리지 않는다.
- 테스트는 `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 가짜는 시스템 경계(gh · hc · git 원격 · 시간)에만 둔다. 새 셸 테스트는 `chmod +x` 뒤 `git add` 하고 그 **뒤에** `git ls-files -s` 로 100755 를 확인한다. 「없어야 한다」 를 보는 확인에는 「있을 때 잡힌다」 짝을 둔다. 테스트를 돌릴 때 `PYTHONDONTWRITEBYTECODE=1` 을 준다.
- 새 파이썬은 `#!/usr/bin/env python3` · `# -*- coding: utf-8 -*-` · 파일 읽기 · 쓰기에 `encoding="utf-8"` · 3.9 문법 · 플러그인 `.py` 에 `"python3"` 글자 금지 · `re.compile` 리터럴이 `## 6. 사용자 원문` 머리와 맞지 않게(헤딩은 문자열 메서드로) · 긴 한글 문자열은 인접 문자열로 줄을 나눈다 · 팀 폴더 글자(`results/` 등)를 스크립트에 쓰지 않는다(레포 락).
- **과제 구현 agent 에게 전체 스위트를 맡기지 않는다.** 과제 경계에서는 그 과제의 테스트와, 바꾼 파일을 읽는 락만 돈다 — 고르는 법: `git grep -l -e '<바꾼 파일 이름>' -- 'plugins/*/tests/*' 'shared/tests/*' tools ':!*fixtures*'`. 전체 스위트는 구현이 끝난 뒤 리더의 머지 전 대조에서 한 번 돈다. 그래도 누가 전체 스위트를 돌려야 하면 이 줄로만 돈다(지휘자 대조와 같은 공유 잠금 — 기다림은 줄이고, 못 잡으면 주인 · 잡은 시각을 보고): `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-14-conductor-context-economy-brief/files/suite-lock --owner e2-plan2 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`. 실행 방식이 띄우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 문단을 그대로 싣는다.
- **깨지는 기존 테스트는 「뒤집히는 것」(기대 글을 이 계획의 새 동작으로 고침)과 「없어지는 것」 으로 갈라 과제 결과에 적는다.** 이 계획이 이름 붙인 뒤집힘 밖의 붉음 — 설계가 말하지 않은 붉음 — 은 고치지 않고 멈춰 「무엇이 · 어디서 · 어느 설계 줄과 다른가」 를 돌려보낸다. 이 계획에는 테스트를 지우는 과제가 없다. 테스트 단언을 지우거나 줄여야(기대 글이 짧아져 덜 무는 것 포함) 하는 자리가 생기면 구현은 멈추고 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸 표(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)를 만들어 돌려보낸다. 기대값만 새 동작으로 바뀌는 뒤집기는 이 계획이 이름 붙인 것만 한다.
- 작성자 제안(설계 `## 결정 기록` 의 「작성자 제안」 목록)과 설계문서의 글자 · 수용 기준 · 사용자에게 보이는 동작을 바꿔야 하면 고치지 않고 물음으로 돌려보낸다. 설계문서는 Task 8 의 `## 미룸` 표 줄 말고는 고치지 않고, 리더가 고친 것을 되돌리지 않는다.
- 커밋: pathspec 커밋(`git commit -- <경로…>`) · Conventional Commits · 설명은 한국어 · type/scope 는 영어 · 트레일러 `Spec: docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`. `git stash` · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 `## 확인한 끝` 절과 상태 브랜치 쓰기는 하지 않는다. 임시 파일은 보내는 글이 준 `TMPDIR` 아래에만 둔다. 프로세스를 이름 패턴으로 죽이지 않는다.
- 판: spec-distill 은 **그때의 기본 브랜치 판에서 minor** 를 올린다(AC34 — 새 명령 · 새 surface). 번호를 이 계획에 못 박지 않는다(같은 플러그인의 판을 올리는 열린 일이 여럿이다).

## Review Focus

1. **기계 상태 폴더가 아직 없는 로드맵에서 자리 글 보기** — 처음 부르는 레포 · 지운 상태 폴더에서 `conductor_note.py show` 는 죽거나 폴더를 만들지 않고 `지난 시간 — 모름(기계 상태 파일이 없다)` · `자리 글 — 없음` 을 내고 0 으로 끝난다. Task 3 의 `test_show_without_machine_dir` 가 문다.
2. **자리 글 파일이 손으로 고쳐져 깨졌거나 그 자리에 링크가 있는 경우** — 보기는 `자리 글 — 이상: 읽지 못했다 — <사유>` 로 드러내고(빈 자리 글로 읽지 않는다), 쓰기는 링크를 따라가지 않고 그 자리의 링크를 일반 파일로 바꾼다(링크가 가리키던 파일은 그대로). Task 3 의 `test_broken_note_is_shown` · `test_write_does_not_follow_a_link` 가 문다.
3. **`hc ls` 가 같은 이름의 터미널 둘(끝난 옛것과 산 새것)을 내는 경우** — 산 것을 따른다(산 담당자를 「지울 줄」 로 내지 않는다). Task 5 의 `test_same_name_live_wins` 가 문다.
4. **`hc` 가 모르는 상태 값(`live` · `finished` 밖)을 내는 경우** — 산 것으로도 끝난 것으로도 조용히 읽지 않고 `모르는 터미널 상태: <이름> · <상태>` 로 낸다(미룸 표의 「끝난 것을 finished 가 아닌 것으로 거르는 방향」). Task 5 의 `test_unknown_state_is_shown` 이 문다.
5. **파일 시각이 지금보다 뒤인 경우(시계가 거꾸로 · 다른 기계에서 옮긴 폴더)** — 지난 시간이 음수가 되지 않고 `0분` 이다. Task 3 의 `test_future_mtime_is_zero` 가 문다.

## 계획이 정한 것

설계가 「계획이 정한다」 로 넘긴 것과 `### Deferred to plan` 가운데 §3 · AC14 ~ AC21 에 닿는 것이다. 사용자가 정한 것과 작성자 제안은 고치지 않았다.

| 무엇 | 정한 것 |
|---|---|
| 자리 글의 자리(§3.2 「기계 상태 폴더 아래 정해진 이름의 파일」 · Handoff Context) | `<기계 상태 폴더>/position.md` — 기계 상태 폴더는 `conductor_ledger.mpath(root, 로드맵).parent`(`<상태 루트>/conductor/<로드맵 폴더 이름>`) |
| 자리 글의 꼴(§3.2 의 절 다섯) | `## 머리` · `## 지금 자리` · `## 아직 문서에 없는 것` · `## 열어 둔 질문` · `## 들고 있는 것` 이 이 차례로 한 번씩. 머리는 명령이 쓴다 — `- 적은 때: <YYYY-MM-DD HH:MM ±HHMM>` · `- 적은 세션: <세션>` · `- 적은 터미널: <HC_TERMINAL_ID 값>` — `hc` 가 없거나 그 값이 없으면 빈 값(줄은 `- 적은 터미널:` 로 끝난다 — 설계 §3.2 「`hc` 가 없으면 빈 값」). 읽는 쪽은 빈 값을 빈 값으로 읽고, 「다른 터미널이다」 견주기도 빈 값끼리는 같다로 본다. 나머지 넷은 리더가 준 글이고 절마다 `- ` 줄이 하나 이상(없으면 `- 없음`), 그 밖의 줄은 빈 줄만 받는다. 리더가 준 글에 `## 머리` 가 있으면 받지 않는다 |
| 자리 글 명령(새 모듈 — Files to Modify 「몇으로 나눌지는 계획이」) | `scripts/conductor_note.py` 하나 — `write` · `show` 와 맞추기 명령이 쓰는 함수(`last_write` · `view_lines`). 테스트 `tests/test_conductor_note.py`(새) |
| 「기계 상태를 마지막으로 쓴 때」(§3.1 · AC15 · Deferred 8183996f) | 기계 상태 폴더 **바로 아래의 일반 파일**(링크 · 폴더 · 점으로 시작하는 임시 파일은 빼고) 가운데 가장 늦은 수정 시각 — 지금 그 자리에는 `machine.md` · `conducting-by` · `position.md` 만 있고 셋 다 표지를 쥔 세션만 쓴다. 담당자가 쓰는 파일은 하위 폴더(`files/` · `merge-check/` · `review/`)에 있어 세지 않는다. 설계 본문의 「기계 상태 폴더의 파일」 을 그 폴더의 파일로 읽은 것이고 Deferred 의 「표지를 쥔 세션만 쓰는 파일로 좁힌다」 와 같은 결과다 |
| 지난 시간의 꼴 | 60분 아래 `<m>분` · 24시간 아래 `<h>시간 <m>분` · 그 위 `<d>일 <h>시간`. 음수는 `0분` |
| 시각 줄(AC11 「시각 줄을 빼면 같은 출력」) | 둘이다 — 끝의 `맞추기 — <YYYY-MM-DD HH:MM> 기준` 과 `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 <값>`. 둘 다 벽시계로 바뀌는 값이다 |
| 앞 세션의 질문 창 줄 내리기(§3.5 「표지를 새로 잡았거나 넘겨받은 세션에서」) | 맞추기 명령이 **돌 때마다** 기본 브랜치 구간 뒤에 부른다. 표지를 쥔 세션만 기계 상태를 쓰므로 다른 세션 이름의 질문 창 줄은 표지가 넘어오기 전에 걸린 것뿐이고, 처음 잡은 실행에서 내리면 그 뒤에는 늘 0개다 — 결과는 「새로 잡았을 때만」 과 같고, 처음 잡은 실행이 뒤 구간에서 3 으로 멈춘 뒤 다시 부른 경우(미룸 표 「「처음」 을 잃는 두 길」)에도 빠지지 않는다. 「턴 끝」 줄은 내리지 않는다 |
| 세션 담당자 가르기(§3.6 · §3.7 · AC18 · AC19) | 표의 줄마다 `hc ls --json --all` 에서 같은 이름의 터미널을 찾는다 — 상태가 `live` 이고 부모가 내 주소면 내 자식(어긋남 아님) · `live` 인데 부모가 다르면 「다른 터미널의 리더가 띄운 담당자」 · 같은 이름이 `finished` 뿐이면 「지울 줄」 · 그 밖의 상태면 「모르는 터미널 상태」 · 목록에 그 이름이 아예 없으면 지금처럼 「견줄 줄」(하니스 하위 agent 줄 — §3.6 의 「이 대화의 목록과 견줄 줄」). **리더가 정함 — 2026-11-29**(설계문서 `## 지휘 기록`): AC19 의 「목록에 없는 담당자」 는 끝난 채 목록에 남은 담당자(`finished`)는 「지울 줄」, 목록에 이름이 아예 없는 줄은 「견줄 줄」 이다. 설계 §3.7 과 §3.6 이 부딪히고 표에 세션 담당자와 하위 agent 를 가르는 칸이 없어서다. 어느 쪽이든 리더의 처리(결과 파일이 있으면 거두고 없으면 다시 보낸 뒤 줄을 지운다)는 같다 |
| 「결과 파일이 있는지 보인다」(§3.7) | 그 줄의 에픽 보고 폴더(`<기계 상태 폴더>/files/report/<에픽 칸>`) 바로 아래 일반 파일 수 — `결과: 에픽 보고 폴더의 파일 <n>개(같은 에픽의 앞 담당자 보고 포함 — 이 담당자 것인지는 이름으로 본다)` · `결과: 에픽 보고 폴더 없음`. 그 수가 「이 담당자의 결과 파일이 있다」 로 읽히지 않게 무엇을 센 수인지 글자에 밝힌다. 결과 파일 이름은 리더가 과제 글에 정하므로 명령은 폴더만 본다 |
| 맞추기 출력의 자리 글 구간 자리(§2 「끝의 자리 글 구간」) | 차례 구간 뒤 · 끝 묶음 앞 — `지난 시간 — …` · `자리 글 — …`(와 들여 쓴 본문) · (다르면) `자리 글을 적은 터미널과 다른 터미널이다 — …`. 자리 글 보기 명령과 같은 함수가 낸다 |
| 설계 대화 기록(§3.2 「그 에픽 옮김 폴더의 정해진 이름 파일」) | `ledger resource-dir --roadmap <로드맵> --kind relay --name <에픽>` 폴더의 `design-dialog.md`(이 로드맵의 E2 가 이미 쓰는 이름). 명령은 두지 않는다 — 리더가 덧붙인다 |
| 「이 다섯 자리 밖에서는 두 줄을 주지 않는다」(§3.3 · AC14) | 끊고 잇기 지시서의 글로만 둔다. 지시서 글자 확인을 한 줄 단다(지우면 2026-11-26 의 「중간 중간 한줄 입력하라는 말」 이 돌아온다) — 코드로 막지 않는다 |
| 끊고 잇기 지시서의 꼴 | 제목 `### 끊고 잇기` 아래 `####` 소절 — 읽을 것 · 남기는 것 머리 두 줄, 끊기 좋은 자리, 권하는 조건, 끊는 차례, 리더가 내는 글, 표지를 푼 뒤 알림이 먼저 닿으면, 비우고 이은 뒤, 이어서 해야 할 때(압축). 파일 이름은 그대로 `references/conducting-resume.md` |
| 다시 센 작업 목록이 실패했을 때(미룸 표 「캐시를 고친 뒤 다시 센 작업 목록이 실패하면」) | 끝 묶음이 `끝나지 않은 일: 셀 수 없음 — 다시 센 작업 목록을 읽지 못했다(종료 코드 <n>)` 와 들여 쓴 표준 오류 줄을 낸다. 구간 줄과 끝 묶음의 수가 다르면 끝 묶음(고친 캐시로 다시 센 값)을 따른다고 걸음 1 지시서에 한 문장 |

## 다시 확인(계획을 쓰며 본 것 — 2026-11-29, HEAD ad6be99d8)

설계가 근거로 든 자리 가운데 달라진 것은 하나다.

- spec-distill 의 판은 10.1.0 이 아니라 **10.2.0** 이다(`origin/main` 의 `plugin.json` — R7 합침 커밋 ec1921188 이 올렸다). 이 계획은 판 번호를 못 박지 않으므로 고칠 것은 없다.

나머지는 설계와 같다 — 계획 1(PR #341)의 걸음 지시서 · 끊고 잇기 지시서(`### /compact 시점` 한 문단 344 바이트) · 맞추기 명령 · 차례 파서가 기본 브랜치에 있다. PR #347 이 맞추기의 통째 끄기 갈래를 걷었다(`conductor_sync.py` 에 `DISABLE` 0건 · `tests/test_conductor_sync.py` 의 환경 걸러내기 튜플에 `DEVBREW_SPEC_DISTILL_DISABLE` 한 줄이 남았다). `conductor_status._lower_window` 는 **이 세션이 건** 질문 창 줄만 내린다 — 넘겨받은 세션에서 앞 세션의 질문 창 줄이 남는다는 설계의 코드 해석이 맞다(`test_a_window_question_of_another_session_stays` 가 지금 동작을 박는다). `conductor_state.acquire` 는 `O_EXCL` 로 만들고(푼 표지는 다른 세션이 `acquired` 로 잡는다) · `release` 는 주인이면 지우고 · `takeover` 는 `<세션>\n` 으로 덮는다. `conductor_ledger.session_or_fail` 은 `given is not None` 이면 그대로 돌려준다(빈 글도). 맞추기의 세션 담당자 구간은 `state != "finished"` 로 거르고 표의 줄을 내 자식 이름과만 견준다. 차례 파서는 「걸음에 달리지 않은 지시서」 줄을 마지막 ` — ` 에서 가른다. 리더 역할 문서 두 벌(`docs/superpowers/roadmaps/leader/CLAUDE.md` · `templates/team/role-leader.md`)은 글이 같고, `tests/test_team_files.py` 가 틀의 할 일 끝에서 둘째 줄(`- 규칙을 고친 뒤 규칙 검사(team_rules.py check)를 돌린다.`)을 박는다. 이 기계의 기계 상태 폴더 바로 아래에는 `machine.md` · `conducting-by` 와 하위 폴더 `files/` · `merge-check/` · `review/` 뿐이다.

### 같은 파일을 고치는 다른 일(머지 차례는 리더가 정하고 뒤에 가는 쪽이 기본 브랜치를 합친다)

| 일 | 겹치는 파일 · 자리 |
|---|---|
| E3 계획 1(편지 걷기 · `feature/roadmap-mail-retire` · 계획 `docs/superpowers/plans/2026-11-29-mail-retire-plan1.md` — 아직 계획만 커밋) | `scripts/conductor_sync.py`(`_status_block` · `MAIL_RE` · `MAIL` · 상태 브랜치 구간 머리 「기다리는 질문 %d · 온 글 %d」) · `scripts/conductor_status.py`(`STATUS_SECTIONS` · `parse_status` · 가리기 · `build_status`) · `tests/test_conductor_sync.py`(상태 브랜치 머리 단언 · `Letters`) · `tests/test_conductor_status.py` · 걸음 1 지시서 · README · CHANGELOG · `plugin.json`. 이 계획은 `seg_workers` · `sync()` · `closing` · 새 구간과 `waiting` 하위 명령을 고친다 — 같은 함수는 겹치지 않고 같은 파일 · 같은 테스트 파일에서 만난다 |
| E4 계획 1(`feature/team-layout-repairs` — 계획만 커밋) | `scripts/conductor_ledger.py`(`c_roadmaps` · `team_intent` · `c_pr_refresh` · 새 `status_notice`) · `tests/test_conductor_ledger.py`. 이 계획은 `session_or_fail` 만 고친다 |
| E4 계획 2(사람 줄 — 아직 안 씀) | `conductor_state` 의 `acquire` · `takeover`(표지 잡기). 이 계획은 그 함수를 고치지 않고 테스트로 지금 동작(푼 표지는 질문 없이 잡힘 · 안 푼 표지는 5)을 박는다 — 뒤에 가는 쪽의 첫 과제가 그 자리를 다시 확인한다 |
| PR #355(`feature/test-prune-conductor-state` — 열림) | `tests/test_conductor_ledger.py` · `tests/test_conductor_status.py`(준비물을 클래스마다 한 번 지어 복사). 이 계획이 두 파일에 클래스 · 케이스를 더한다 — 뒤에 가는 쪽이 새 준비물 꼴에 맞춘다 |
| `origin/feature/conductor-qg-review-edges` | `references/conducting.md` · `scripts/conductor_ledger.py` · `tests/test_conducting_loop.sh` · README · CHANGELOG · `plugin.json` · `shared/tests/fixtures/ask-sites.tsv` |
| PR #356 · PR #352 | 겹침 없음 |

---

## File Structure

| 파일 | 맡는 것 | 과제 |
|---|---|---|
| `scripts/conductor_ledger.py` | `session_or_fail` 의 빈 글 · 해결자 영어 줄 · 타입 | 1 |
| `scripts/conductor_status.py` | `lower_others` · `waiting lower-others` | 2 |
| `scripts/conductor_note.py`(새) | 자리 글 쓰기 · 보기 · 지난 시간 | 3 |
| `scripts/conductor_sync.py` | 구간 셋 · 다시 센 실패 줄 · 머리 docstring | 4 · 5 |
| `references/conducting-resume.md` | 끊고 잇기 지시서 고쳐 쓰기 | 6 |
| `references/conducting.md` · `conducting-step-1.md` · `-3.md` · `-4.md` · `-6.md` · `skills/epic-conductor/SKILL.md`(`### 3.` 의 구간 목록 한 문장) | 가리킴 · 맞추기 출력 읽기 | 6 |
| `docs/superpowers/roadmaps/leader/CLAUDE.md`(레포 루트 기준) · `templates/team/role-leader.md` | 할 일 두 줄 | 7 |
| `.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md` · 설계문서 `## 미룸` 표 | AC34 · 미룸 | 8 |
| `tests/test_conductor_ledger.py` · `test_conductor_status.py` · `test_conductor_note.py`(새) · `test_conductor_sync.py` · `test_conducting_loop.sh` | 새 단언 · 뒤집힘 | 1 ~ 6 |

---

### Task 0: 다시 확인(커밋 없음)

**Files:** 없음 — 보고만 `$TMPDIR/plan2-recheck.md`(git 밖).

- [ ] **Step 1: 브랜치를 맞춘다** — `git fetch origin` 뒤 `origin/feature/leader-clear-resume` 가 앞서 있으면 `git merge --ff-only origin/feature/leader-clear-resume`(ff 가 안 되면 멈추고 보고). `git log --oneline HEAD..origin/HEAD -- plugins/spec-distill/` 가 비어 있지 않으면 기본 브랜치를 합치고(`git merge origin/HEAD` — 충돌이면 멈추고 보고) 들어온 커밋을 보고에 적는다.
- [ ] **Step 2: 근거 자리를 본다** — 위 「다시 확인」 의 문장을 하나씩 지금 코드에서 본다(`grep -n` · `sed -n` 으로 그 함수 · 줄). 특히: `conductor_status._lower_window` 의 `mine()` · `conductor_state.acquire/release/takeover` · `conductor_ledger.session_or_fail` · `conductor_sync.seg_workers` 의 거르기 · `conducting-resume.md` 전문 · `conducting.md` 의 「걸음에 달리지 않은 지시서」 줄 · `conducting-step-3.md` 의 `보낸 뒤는 끊기 좋은 자리다` 문장 · 역할 문서 두 벌의 할 일 끝 두 줄 · `git show origin/HEAD:plugins/spec-distill/.claude-plugin/plugin.json` 의 판. E3 계획 1 이 먼저 머지됐으면 상태 브랜치 구간 머리 글자가 「기다리는 질문 N」 으로 바뀌었다 — 이 계획의 단언에서 그 머리를 그 글자로 읽는다.
- [ ] **Step 3: 맞추기 테스트 시간을 잰다** — `time PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py` 의 실제 시간과 `Ran N tests` 를 보고에 적는다(Task 5 끝에서 견준다).
- [ ] **Step 4: 다르면 멈춘다** — 하나라도 위와 다르면(판 번호 · 이미 기록한 E3 합침 밖) 과제 1 로 가지 말고 「무엇이 · 어디서 · 설계의 어느 줄과 다른가」 를 리더에게 돌려보낸다.

---

### Task 1: 원장 세션 번호 다듬기와 표지 풀고 다시 잡기

설계 §2 「세션 번호」 · §3.4 · AC12(원장 쪽 남은 것) · AC16(표지 쪽). 미룸 표 「원장 `--session` 생략 — …」 행 전부.

**Files:**
- Modify: `scripts/conductor_ledger.py`(`session_or_fail`)
- Test: `tests/test_conductor_ledger.py`(`SessionDefault` 에 케이스 · 새 클래스 `ReleaseThenClaim`)

**Interfaces:**
- Produces: `session_or_fail(given: Optional[str]) -> str` — `given` 이 비지 않은 글이면 그대로. `None` 이거나 빈 글이면 `state_path.resolve_session_id(None)` 를 표준 오류를 잡은 채 부르고, 값이 없으면 `Fail(3, "세션 번호를 얻지 못했다 — --session 을 주거나 Claude Code 세션 안에서 부른다. 기계 상태를 쓰지 않았다")`(지금 글 그대로). 해결자의 영어 줄(`session_id unresolved …`)은 원장 출력에 나오지 않는다. Task 3 · 4 가 같은 함수를 쓴다.

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다**
  - `test_empty_session_is_like_missing` — 두 세션 변수를 지운 채 `claim --roadmap RM --session ""` → rc 3 · 출력에 `세션 번호를 얻지 못했다` · 표지 · 기계 상태 파일이 생기지 않았다.
  - `test_missing_session_covers_every_writer` — 표지를 SID 로 잡아 둔 뒤 두 변수를 지우고 `--session` 없이 `add` · `drop` · `cleanup` · `flush` · `pr-refresh` · `pr-record` 를 저마다 필요한 다른 인자와 함께 부른다 → 모두 rc 3 · `세션 번호를 얻지 못했다` · 표지와 기계 상태 바이트가 그대로(지금 `claim` · `takeover` · `release` 만 보는 테스트를 넓힌다).
  - `test_resolver_english_line_is_not_shown` — 같은 길에서 표준 출력 · 표준 오류를 함께 잡아 `session_id unresolved` 가 없다(이 클래스의 `cli` 가 표준 오류를 버리므로 이 케이스는 하위 프로세스로 부른다).
  - `ReleaseThenClaim.test_released_marker_is_taken_without_question`(AC16) — SID 로 `claim` → `release` → OTHER 로 `claim` 이 rc 0 · 마지막 줄 `acquired` · 표지 파일 바이트가 `OTHER + "\n"`.
  - `ReleaseThenClaim.test_unreleased_marker_is_five`(AC16) — SID 로 `claim` 만 하고 OTHER 로 `claim` → rc 5 · `다른 세션(session-aaaa1111)이 이 로드맵을 지휘하고 있다` · 표지 바이트가 `SID + "\n"` 그대로.
- [ ] **Step 2: 돌려 실패를 본다** — 첫 셋은 지금 붉다(빈 글이 `conductor_state` 의 세션 꼴 검사에 걸려 다른 사유로 3 · 영어 줄이 보인다). 뒤 둘은 지금 동작을 박는 단언이라 처음부터 푸르다 — 변이 하나씩으로 이빨을 본다: `cs.acquire` 의 `O_EXCL` 를 빼면 둘째가 붉고, `cs.release` 의 `os.unlink` 를 빼면 첫째가 붉다(변이 전에 커밋하고, 되돌린 뒤 `git diff HEAD` 0줄을 본다).
- [ ] **Step 3: `session_or_fail` 을 고친다.**
- [ ] **Step 4: 돌려 통과를 본다** — `test_conductor_ledger.py` 전체 · `tests/test_ledger_wiring.sh` · `tests/test_conductor_sync.py -k Stops`(같은 함수를 쓴다).
- [ ] **Step 5: 커밋** — `fix(spec-distill): 빈 세션 번호도 없는 번호로 멈추고 해결자의 영어 줄을 내지 않는다`.

---

### Task 2: 앞 세션의 질문 창 줄 내리기

설계 §3.5 · AC17(명령 쪽). 받은 넘김 「R3 — 리더를 새 세션으로 다시 띄우면 앞 세션이 건 「질문 창」 줄이 남는다」.

**Files:**
- Modify: `scripts/conductor_status.py`(새 함수 · `waiting` 하위 명령 `lower-others` · 머리 docstring)
- Test: `tests/test_conductor_status.py`(`Waiting` 에 케이스)

**Interfaces:**
- Produces: `lower_others(root, roadmap_rel: str, session: str) -> list` — 표지를 쥔 세션이 아니면 `L.Fail(5, …)`(`L.need_holder`). 기계 상태 `## 지금 묻는 질문` 에서 건 길이 `cs.ASK_WINDOW` 이고 세션이 `session` 이 아닌 줄을 지우고(`L.update`) 지운 줄을 기계 상태의 차례로 돌려준다. 없으면 쓰지 않고 `[]`.
- Produces: 명령줄 `conductor_status.py waiting lower-others --roadmap <로드맵> --session <세션>` — 지운 줄마다 표준 출력 `- <에픽> · <종류> · <언제부터> · 세션 <세션 앞 8자>`, 끝에 `[spec-distill] 내린 줄 <n>`. 종료 코드 0 · 3 읽기 불가 · 5 다른 세션의 표지(지금 `waiting` 의 갈래 그대로).

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다**
  - `test_lower_others_takes_only_window_rows_of_other_sessions` — 기계 상태에 OTHER 의 질문 창 줄 하나 · OTHER 의 턴 끝 줄 하나 · SID 의 질문 창 줄 하나를 두고 `CS.lower_others(self.w, rm(ALPHA), SID)` → 돌려준 것이 OTHER 의 질문 창 줄 하나 · 남은 줄이 턴 끝 줄과 SID 의 질문 창 줄.
  - `test_lower_others_cli_lists_and_counts` — 같은 준비에서 하위 프로세스로 `waiting lower-others` → rc 0 · 표준 출력 `- A1 · spec 승인 · 2026-11-19 01:00 +0900 · 세션 <OTHER 앞 8자>` 한 줄과 `[spec-distill] 내린 줄 1`. 다시 부르면 `[spec-distill] 내린 줄 0` 만.
  - `test_lower_others_needs_the_marker` — 표지를 OTHER 로 넘긴 뒤 SID 로 부르면 rc 5 · 줄이 그대로.
- [ ] **Step 2: 돌려 실패를 본다** — 함수 · 하위 명령이 없다.
- [ ] **Step 3: 구현한다** — `waiting_clear` 와 같은 쓰기 길(`L.update`)을 쓴다. STATUS 는 여기서 쓰지 않는다 — 맞추기의 상태 브랜치 구간(`sync`)이 뒤에서 다시 계산한다. `test_a_window_question_of_another_session_stays`(`CS.sync` 는 남의 줄을 내리지 않는다)는 그대로 통과해야 한다.
- [ ] **Step 4: 돌려 통과를 본다** — `test_conductor_status.py` 전체 · `tests/test_conductor_state_branch_e2e.sh`.
- [ ] **Step 5: 커밋** — `feat(spec-distill): 앞 세션이 건 질문 창 줄을 내리고 그 목록을 내는 명령`.

---

### Task 3: 자리 글 명령

설계 §3.1(지난 시간) · §3.2 · §3.7(터미널 다름 한 줄) · AC15.

**Files:**
- Create: `scripts/conductor_note.py` · `tests/test_conductor_note.py`

**Interfaces:**
- Consumes: Task 1 `conductor_ledger.session_or_fail` · `conductor_ledger.mpath` · `conductor_ledger.need_holder` · `conductor_ledger.top` · `conductor_ledger.Fail` · `nofollow_write.replace_bytes(path, data: bytes)`.
- Produces(Task 4 가 쓴다):
  - 상수 `NOTE_FILE = "position.md"` · `SECTIONS = ("머리", "지금 자리", "아직 문서에 없는 것", "열어 둔 질문", "들고 있는 것")` · `NO_TERMINAL = ""`(빈 값 — 설계 §3.2).
  - `last_write(mdir: Path) -> Optional[float]` — 「계획이 정한 것」 의 정의대로 가장 늦은 수정 시각(에포크 초). 폴더가 없거나 셀 파일이 없으면 `None`. 읽기만 한다.
  - `fmt_elapsed(seconds: float) -> str` — 「계획이 정한 것」 의 꼴.
  - `view_lines(mdir: Path, elapsed: Optional[float], here: str) -> list` — 보기 출력의 줄들(아래 꼴). `elapsed` 는 부른 쪽이 첫 쓰기 전에 잰 값(`time.time() - last_write(mdir)`, `last_write` 가 `None` 이면 `None`). `here` 는 지금의 `HC_TERMINAL_ID`(없으면 빈 글).
  - `class NoteError(ValueError)`.
- Produces(명령줄): `conductor_note.py [--root <레포>] write --roadmap <로드맵> [--session <세션>] --from <파일|->` · `conductor_note.py [--root <레포>] show --roadmap <로드맵>`.
  - `write` — 세션(없으면 3 · 쓰지 않음) → 표지(쥔 세션이 아니면 5 · `읽기 전용 — 표지를 쥔 세션: …`) → 받은 글의 절 검사(어긋나면 2 · `자리 글을 쓰지 않았다 — <무엇이 어긋났나>`) → 머리를 붙여 `replace_bytes` → `[spec-distill] 자리 글을 썼다 — <경로>` · 0. 폴더를 만들지 않는다 — 표지가 없으면(폴더가 없어도) 5 다.
  - `show` — 읽기만 한다 · `view_lines` 를 줄마다 낸다 · 0. 로드맵 경로에서 기계 상태 폴더를 얻지 못하면 3.
- 보기의 줄(정확한 글자):
  - `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 <fmt_elapsed>` 또는 `지난 시간 — 모름(기계 상태 파일이 없다)`
  - `자리 글 — 없음`
  - `자리 글 — <적은 때> · 세션 <적은 세션 앞 8자> — 원천과 견줄 주장이다` 다음에 넷 절의 머리와 줄을 네 칸 들여 그대로
  - `자리 글 — 이상: 읽지 못했다 — <사유>`
  - 적은 터미널(빈 값일 수 있다)이 `here`(빈 값일 수 있다)와 글자로 다르면 마지막에 `자리 글을 적은 터미널과 다른 터미널이다 — 적은 터미널 <값> · 지금 <값>` — 빈 값은 이 줄에서만 `빈 값` 으로 보인다(파일에는 빈 값 그대로)

- [ ] **Step 1: 준비물** — 케이스마다 `tempfile` 아래 `git init` 한 레포(로드맵 파일은 필요 없다 — 경로만 쓴다) · 로드맵 경로 `docs/r/rm/roadmap.md` · 세션 `DEVBREW_SPEC_DISTILL_SESSION_ID`. 표지는 `conductor_ledger.py claim` 하위 프로세스로 잡는다. 명령은 하위 프로세스로 부른다(이 레포의 함수를 가짜로 바꾸지 않는다). 시각은 `os.utime` 으로 놓는다(시간 경계의 가짜).
- [ ] **Step 2: 실패하는 테스트를 하나씩 쓰고 → 실패를 보고 → 구현하고 → 통과를 본다**
  - `test_write_then_show_round_trip` — 표지를 쥔 세션이 넷 절 글을 `--from -` 로 주면 rc 0 · `position.md` 머리의 세 줄 · `show` 출력에 `자리 글 — ` 줄과 들여 쓴 `    ## 지금 자리` · `    - E1 · 걸음 4 · 계획 거두기`(넣은 줄).
  - `test_non_holder_cannot_write` — OTHER 가 표지를 쥔 채 SID 로 `write` → rc 5 · 파일이 없거나 바이트가 그대로(AC15).
  - `test_missing_or_extra_section_is_refused` — 절 하나가 빠진 글 · 차례가 바뀐 글 · `## 머리` 를 넣은 글 · `- ` 줄이 없는 절 → 저마다 rc 2 · 파일 그대로.
  - `test_no_session_writes_nothing` — 두 세션 변수를 지우고 → rc 3 · 파일 없음.
  - `test_show_without_note_still_gives_elapsed` — 표지만 잡은 레포에서 `show` → `자리 글 — 없음` · `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 ` 줄(AC15 「자리 글이 없어도」).
  - `test_elapsed_counts_only_top_level_files` — `machine.md` 를 90분 전으로 · `conducting-by` 를 3시간 전으로 · `files/report/E1/x.md` 를 지금으로 두고 `show` → `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 1시간 30분`(하위 폴더의 담당자 파일은 세지 않는다 — Deferred 8183996f).
  - `test_show_without_machine_dir`(Review Focus 1) — 표지를 잡지 않은 레포에서 `show` → rc 0 · `지난 시간 — 모름(기계 상태 파일이 없다)` · `자리 글 — 없음` · 상태 폴더가 생기지 않았다.
  - `test_broken_note_is_shown`(Review Focus 2) — `position.md` 에서 절 하나를 손으로 지우고 `show` → `자리 글 — 이상: 읽지 못했다 — ` 로 시작하는 줄 · rc 0.
  - `test_write_does_not_follow_a_link`(Review Focus 2) — `position.md` 자리에 레포 밖 파일을 가리키는 링크를 두고 `write` → rc 0 · 링크 대상 바이트 그대로 · `position.md` 가 일반 파일.
  - `test_future_mtime_is_zero`(Review Focus 5) — `machine.md` 시각을 한 시간 뒤로 두고 `show` → `… 쓴 때부터 0분`.
  - `test_other_terminal_line` — `HC_TERMINAL_ID=t1a` 로 쓰고 `HC_TERMINAL_ID=t2b` 로 `show` → 마지막 줄 `자리 글을 적은 터미널과 다른 터미널이다 — 적은 터미널 t1a · 지금 t2b`. 같은 값이면 그 줄이 없다(짝). `HC_TERMINAL_ID` 없이 쓰면 파일의 머리 줄이 `- 적은 터미널:` 로 끝나고, 없이 보면 그 줄이 없고, `t2b` 로 보면 `… 적은 터미널 빈 값 · 지금 t2b`.
  - `test_fmt_elapsed` — `fmt_elapsed(59)` `0분` · `fmt_elapsed(3600 * 2 + 60 * 5)` `2시간 5분` · `fmt_elapsed(86400 * 3 + 3600 * 4)` `3일 4시간` · `fmt_elapsed(-5)` `0분`.
- [ ] **Step 3: 돌릴 락** — `test_conductor_note.py` · `plugins/quality-gates/tests/test_utf8_explicit.py` · `shared/tests/test_python_floor.sh` · `plugins/spec-distill/tests/test_check_brief.sh`(§6 단일화) · `plugins/spec-distill/tests/test_team_layout.py` · `tests/test_repo_literals.sh`(새 스크립트를 그 락의 대상에 넣는 목록이 있으면 같은 커밋에서 넣는다 — 계획 1 의 커밋 358dd3850 이 같은 일을 했다).
- [ ] **Step 4: 커밋** — `feat(spec-distill): 리더 자리 글을 쓰고 보는 명령과 지난 시간`.

---

### Task 4: 맞추기에 구간 더하기 — 앞 세션의 질문 창 · 지난 시간 · 자리 글

설계 §2(계획 2 가 더하는 셋 가운데 둘) · §3.1 · §3.2 · §3.5 · AC11(유지) · AC15 · AC17(맞추기 쪽). 미룸 표 「캐시를 고친 뒤 다시 센 작업 목록이 실패하면 …」 · 「진입 — … rc 3 갈래의 글자」 · 「환경 걸러내기 줄」 · 지휘 기록 2026-11-27 의 과잉 제외(`PR_RUN_COLUMNS`).

**Files:**
- Modify: `scripts/conductor_sync.py`(`sync` · 새 `seg_windows` · 새 `seg_note` · `closing` · 머리 docstring의 차례)
- Test: `tests/test_conductor_sync.py`

**Interfaces:**
- Consumes: Task 2 `conductor_status.py waiting lower-others`(하위 프로세스) · Task 3 `conductor_note.last_write` · `view_lines` · `NOTE_FILE`.
- Produces: 구간 차례 — 자리 → 원격 받기 → 작업 목록 → 표지 → 기본 브랜치 → **앞 세션의 질문 창** → PR 캐시 → 상태 브랜치 → 세션 담당자 → 스위트 잠금 → 실행 원장 → (처음일 때만) 주인 모를 worktree · 판 차이 → 차례 → **지난 시간 · 자리 글** → 끝 묶음.
  - `sync()` 의 첫 줄에서 `elapsed` 를 잰다 — `last = conductor_note.last_write(L.mpath(L.top(), roadmap).parent)` 를 어떤 구간보다 먼저(표지 잡기 · 캐시 쓰기 전) 읽고, `elapsed = None if last is None else time.time() - last`. 예외면 `None`.
  - 앞 세션의 질문 창: 내린 줄이 없으면 `앞 세션의 질문 창 — 없음`. 있으면 `앞 세션의 질문 창 — 이상: 내렸다 <n> — 자리 글의 「열어 둔 질문」 을 보고 다시 묻는다` 와 명령이 낸 줄들(들여 씀). 명령이 0 이 아니면 `앞 세션의 질문 창 — 이상: 내리지 못했다(종료 코드 <n>)` 와 원문 — 멈추지 않는다.
  - 지난 시간 · 자리 글: `conductor_note.view_lines(mdir, elapsed, os.environ.get("HC_TERMINAL_ID", ""))` 의 줄을 그대로 낸다.
  - `closing(roadmap, report, lines, items, machine, toc, recount=None)` — `recount` 는 다시 센 작업 목록이 실패했을 때 `(rc, err)`. 그때 `끝나지 않은 일: 셀 수 없음 — 다시 센 작업 목록을 읽지 못했다(종료 코드 <rc>)` 와 `err` 의 줄들(들여 씀).

- [ ] **Step 1: 테스트 준비 고치기** — `SyncRepo.setUpClass` 의 환경 걸러내기 튜플에서 `"DEVBREW_SPEC_DISTILL_DISABLE"` 를 뺀다(은퇴한 변수 — 하는 일이 없다). `SEGMENTS` 에 `앞 세션의 질문 창` 을 `기본 브랜치` 뒤에, `지난 시간` · `자리 글` 을 끝에 더한다. 시각 줄 판별(`TIME_LINE` · `without_time`)이 `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 …` 줄도 뺀다. **새 `SyncRepo` 하위 클래스를 만들지 않는다** — 새 케이스는 있는 클래스에 넣는다(클래스마다 레포를 세워 시간이 는다).
- [ ] **Step 2: 실패하는 테스트를 하나씩 쓰고 → 실패를 보고 → 구현하고 → 통과를 본다**
  - `Segments.test_segments_in_order`(뒤집힘) — 새 차례 · 깨끗한 상태에서 `앞 세션의 질문 창 — 없음` · `자리 글 — 없음` 이 줄로 있고 거짓 이상이 없다.
  - `Repeat.test_same_state_same_output`(뒤집힘 — 시각 줄 둘을 뺀다) — 그대로 같다.
  - `Stops.test_window_rows_lowered_after_new_claim`(AC17 새로 잡기) — (상태 브랜치가 없으면 먼저 맞추기를 한 번 돌려 만든다) SID 로 `conductor_status.py waiting add --via 질문 창` 한 뒤 `release` · OTHER 세션으로 맞추기 → 출력에 `앞 세션의 질문 창 — 이상: 내렸다 1` 과 그 줄 · 기계 상태 `## 지금 묻는 질문` 에 SID 의 질문 창 줄이 없다 · 상태 브랜치 구간의 기다리는 질문이 0.
  - `Stops.test_window_rows_lowered_after_takeover`(AC17 넘겨받기) — SID 가 쥔 채 질문 창 줄을 걸고 OTHER 로 `--takeover` → 같은 단언.
  - `Stops.test_turn_end_rows_stay` — 턴 끝 줄은 넘겨받아도 남는다(짝).
  - `Repeat.test_note_segment_and_elapsed` — 표지를 쥔 세션이 `conductor_note.py write` 로 자리 글을 쓴 뒤 맞추기 → `자리 글 — <적은 때> · 세션 …` 과 들여 쓴 본문 · `지난 시간 — ` 줄이 `자리 글 — ` 줄 앞 · 끝 묶음 `규모 —` 보다 앞.
  - `Repeat.test_elapsed_is_read_before_the_first_write` — SID 로 표지를 잡아 둔 뒤 `machine.md` · `conducting-by` 의 시각을 두 시간 전으로 놓고 맞추기(이 실행이 표지를 잡고 캐시를 쓴다) → `지난 시간 — 기계 상태를 마지막으로 쓴 때부터 2시간 0분`(AC15 「자기 첫 쓰기를 하기 전에 읽은 값」 — 끝에서 재면 `0분` 이다).
  - `Stops.test_stop_no_session`(더함) — 멈춤 줄이 SKILL `### 3.` 의 종료 코드 표가 든 글자 `멈춤 — 표지: 세션 번호를 얻지 못했다` 로 시작한다 — 기대 글자는 테스트가 `skills/epic-conductor/SKILL.md` 에서 읽어 견준다(미룸 「rc 3 갈래의 글자가 SKILL 쪽에서 박히지 않는다」).
  - `test_recount_failure_says_why` — `SY.closing` 을 `items=None` · `recount=(3, "검사 불가 — 시간 초과(x, 60초)")` 로 불러 표준 출력에 `끝나지 않은 일: 셀 수 없음 — 다시 센 작업 목록을 읽지 못했다(종료 코드 3)` 와 `    검사 불가 — 시간 초과(x, 60초)`.
  - `PrCacheFacts.test_run_columns_do_not_reach_the_tail`(지휘 기록 2026-11-27 의 과잉 제외 Minor) — 같은 클래스의 캐시 덧씌우기 꼴로, PR 캐시 줄(열린 PR 줄 하나와 「PR 0개」 줄 하나)에서 `SY.PR_RUN_COLUMNS` 의 칸(확인한 때 · 쓴 세션)만 다른 두 상태를 만들어 저마다 맞추기를 돌리고, 두 출력의 끝 묶음(`규모 —` 부터 시각 줄 앞까지)이 같다. 기대가 맞으면 처음부터 푸르다 — 이빨은 변이 하나로 본다: `PR_RUN_COLUMNS` 에서 「확인한 때」 를 빼 견주게 해도 이 단언은 그대로여야 하고, 반대로 단계 계산이 읽는 칸(`baseRefName`)을 `PR_RUN_COLUMNS` 에 넣으면 같은 클래스의 `test_base_only_change_recounts_the_tail` 이 붉다(양성 대조 — 변이 전에 커밋하고 되돌린 뒤 `git diff HEAD` 0줄). 두 끝 묶음이 다르면(빼는 칸이 끝 묶음에 닿는다) 고치지 않고 멈춰 돌려보낸다 — 견줄 칸을 바꾸면 같은 상태의 출력(AC11)이 흔들린다.
- [ ] **Step 3: 돌려 통과를 본다** — `test_conductor_sync.py` 전체 · `test_conductor_note.py` · `test_conductor_status.py -k lower_others`.
- [ ] **Step 4: 커밋** — `feat(spec-distill): 맞추기가 앞 세션의 질문 창 줄을 내리고 지난 시간과 자리 글을 낸다`.

---

### Task 5: 세션 담당자 가르기

설계 §3.6 · §3.7 · AC18(명령 쪽) · AC19. 미룸 표 「세션 담당자 대조 — 표에 없는 끝난 터미널 · finished 가 아닌 것으로 거르는 방향」.

**Files:**
- Modify: `scripts/conductor_sync.py`(`seg_workers` 와 그 상수 · 호출에 `root` · `roadmap` 을 넘긴다)
- Test: `tests/test_conductor_sync.py`(`Workers`)

**Interfaces:**
- Produces: `HC_LIVE = "live"` · `HC_FINISHED = "finished"`(있음). `seg_workers(machine, why, root, roadmap)`. 이상 줄의 꼴(정확한 글자 — 들여 쓴 원문 줄):
  - `다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: <이름> · <에픽> · <일> · 부모 <부모 주소>`
  - `지울 줄(터미널 끝남): <이름> · <에픽> · <일> · 결과: 에픽 보고 폴더의 파일 <n>개(같은 에픽의 앞 담당자 보고 포함 — 이 담당자 것인지는 이름으로 본다)` 또는 `… · 결과: 에픽 보고 폴더 없음`
  - `모르는 터미널 상태: <이름> · <상태>`
  - `견줄 줄: <이름> · <에픽> · <일>`(그대로 — 목록에 이름이 없는 줄)
  - `표에 없는 내 자식: <주소> <이름> <상태>`(그대로 — 산 것만)
  - `표에 없는 끝난 내 자식: <주소> <이름>`(새 — 걸음 1 지시서 「내 자식인데 표에 없는 터미널은 무엇인지 보고 닫거나 표에 올린다」)
  - 머리 `표 <n> · 내 자식 <k> · 어긋남 <m>` — `k` 는 산 내 자식 수, `m` 은 위 이상 줄 수. `hc` 없음 줄은 그대로.
- 가르는 차례는 「계획이 정한 것」 의 세션 담당자 가르기 행이다. 같은 이름이 여럿이면 `live` 를 먼저 본다. 명령은 표의 줄을 지우지 않는다.

- [ ] **Step 1: 실패하는 테스트로 바꾸고 더한다(하나씩)**
  - `test_session_workers`(뒤집힘) — 지금 준비(표: `plan-e1` · `sub-x` · `done-w`, 터미널: `plan-e1` 산 내 자식 · `stray` 산 내 자식 · `sub-x` 산 · 부모 `t1a` · `done-w` 끝난 내 자식 · `gone-x` 끝난 내 자식 · 리더 자신)에서 → `견줄 줄: sub-x` 대신 `다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: sub-x · E1 · 구현 · 부모 t1a` · `견줄 줄: done-w` 대신 `지울 줄(터미널 끝남): done-w · E1 · 구현 · 결과: 에픽 보고 폴더 없음` · `표에 없는 끝난 내 자식: t9e gone-x`(지금 단언 `assertNotIn("t9e", out)` 는 이 줄로 뒤집힌다) · `표에 없는 내 자식: t9c stray idle` 그대로 · 머리 `표 3 · 내 자식 2 · 어긋남 4` · 표의 줄 셋은 그대로(AC19 — 명령은 지우지 않는다).
  - `test_finished_worker_shows_report_files` — `ledger resource-dir --kind report --name E1` 폴더에 파일 둘을 두면 `done-w` 줄 끝이 `결과: 에픽 보고 폴더의 파일 2개(같은 에픽의 앞 담당자 보고 포함 — 이 담당자 것인지는 이름으로 본다)`.
  - `test_absent_name_is_compare_row` — 표에 있고 터미널 목록에 이름이 없는 줄 → `견줄 줄: <이름> · …`(하니스 하위 agent — §3.6).
  - `test_same_name_live_wins`(Review Focus 3) — 같은 이름의 `finished`(부모 나) 와 `live`(부모 나) 둘 → 그 줄은 어긋남이 아니다.
  - `test_unknown_state_is_shown`(Review Focus 4) — 상태 `paused` → `모르는 터미널 상태: <이름> · paused`.
  - `test_same_terminal_after_clear_keeps_my_children`(AC18 명령 쪽) — SID 로 표지를 잡고 `plan-e1` 줄을 둔 뒤 `release` · 같은 `HC_TERMINAL_ID` 와 OTHER 세션으로 맞추기 → `세션 담당자 — 표 1 · 내 자식 1 · 어긋남 0`(세션 번호가 바뀌어도 터미널 주소가 같으면 내 자식이다).
- [ ] **Step 2: 돌려 실패를 본다.**
- [ ] **Step 3: `seg_workers` 를 고친다.**
- [ ] **Step 4: 돌려 통과를 본다** — `test_conductor_sync.py` 전체. 끝나면 Task 0 Step 3 과 같은 명령으로 시간을 다시 재 `$TMPDIR/plan2-recheck.md` 에 앞뒤를 적는다(늘어난 초 · 케이스 수). 줄이지는 않는다(미룸 — 아래 표).
- [ ] **Step 5: 커밋** — `feat(spec-distill): 맞추기가 다른 터미널의 담당자와 끝난 담당자를 가른다`.

---

### Task 6: 끊고 잇기 지시서 고쳐 쓰기와 가리킴

설계 §3.1 ~ §3.8 · §1.2(차례의 끊고 잇기 줄) · §3.9 끝 문장(옛 형식 리더는 차례와 지시서가 싣는다) · AC14 · AC16(지시서 쪽) · AC20(지시서 쪽 — 「어느 쪽이든 §3.1 의 조건은 둔다」) · 계획 검토의 사용자 답 「바로 다음 설계로 간다」(2026-11-29) · AC36(바탕 쪽 — 비우고 이은 리더가 에픽마다의 단계 · 사용자를 기다리는 것 · 다음에 할 일을 맞추기 출력 · 자리 글 · 지시서에서 스스로 말할 수 있게 쓴다. 걸어 보기 자체는 「리더가 재는 것」).

**Files:**
- Modify: `references/conducting-resume.md`(통째로) · `references/conducting.md`(「걸음에 달리지 않은 지시서」 의 끊고 잇기 줄 · 머리의 돌아온 첫 턴 한 줄) · `references/conducting-step-1.md`(기본값 · 판단 · 세션 담당자의 원천 불릿) · `references/conducting-step-3.md`(보낸 뒤 문장 · 남기는 것에 설계 대화 기록) · `references/conducting-step-4.md` · `references/conducting-step-6.md`(끊기 좋은 자리 한 문장씩) · `skills/epic-conductor/SKILL.md`(`### 3.` 첫 문단의 구간 목록)
- Test: `tests/test_conducting_loop.sh`

끊고 잇기 지시서의 내용(설계 문단을 따라 쓴다 — 아래는 들어갈 것과 글자를 박는 자리다):

- 머리: `### 끊고 잇기` · `- 읽을 것: 없음` · `- 남기는 것: 기계 상태 폴더의 자리 글(`position.md`) · 그 에픽 옮김 폴더의 `design-dialog.md`(설계 대화 기록) · 설계문서 `## 지휘 기록`.`
- `#### 끊기 좋은 자리` — §3.1 의 다섯을 번호 목록으로(글자는 설계 그대로). 다섯째의 방아쇠와 재는 법 — 돌고 있는 일을 기다리거나 할 일 없이 멈춰 있다가 사용자 글을 받은 첫 턴에는 답하기 전에 `python3 "<SD>"/scripts/conductor_note.py show --roadmap <로드맵>` 을 돌려 지난 시간을 본다 · **지난 시간 보기가 표지 다시 잡기보다 먼저다** · 얼마가 오래인지는 리더가 정해 밝힌다(본 세션의 캐시 수명이 기준이고 바뀔 수 있다) · 그 첫 턴에 이어 갈지 새로 시작할지를 먼저 말한다.
- `#### 권하는 조건` — §3.1 의 넷(모두 맞아야 권한다 · 하나라도 안 맞으면 「이어 간다」 와 그 이유) · 설계 대화 도중 · 질문 창이 열려 있을 때는 이어서 해야 하는 때 · 첫째 자리(설계가 승인되어 계획 담당자를 보낸 직후)에서 준비된 다음 에픽이 있으면 이어서 해야 하는 때다 — 두 줄을 내지 않고 같은 턴에 그 설계로 간다. 두 줄은 준비된 다음 에픽이 없을 때 권한다(사용자 2026-11-29 「바로 다음 설계로 간다」 — 걸음 3 지시서의 「아니면 같은 턴에 다음 에픽의 설계로 간다」 와 같은 뜻으로 쓴다) · `hc` 가 없어 담당자가 하위 agent 로 도는 동안은 끊기 좋은 자리가 아니다(설계 Constraints) · 하니스 하위 agent 와 백그라운드 셸의 알림이 비운 뒤 닿는지 재지 못했다는 것과 그래서 첫 조건이 있다는 것(§3.6 · AC20 — 리더가 잰 기록이 생겨도 조건은 둔다).
- `#### 끊는 차례` — ① 조건 넷을 본다 ② 커밋할 기록을 커밋한다 ③ 자리 글을 쓴다 — `python3 "<SD>"/scripts/conductor_note.py write --roadmap <로드맵> --from - <<'EOF'` … `EOF`(넷 절 · 짧게 · 원천에서 다시 계산되는 것(에픽 단계 · PR · 살아 있는 담당자 · 자원)은 적지 않는다 — §3.2) ④ `ledger release --roadmap <로드맵>` 로 표지를 푼다 ⑤ 아래 「리더가 내는 글」. 이 차례(자리 글 쓰기 → 표지 풀기 → 두 줄)를 바꾸지 않는다.
- `#### 리더가 내는 글` — §3.3: 지금 상태 한 문장 · 무엇을 어디에 적어 두었는지 · 권함과 그 대가 한 구절 · 「이 터미널에서」 를 밝히고 두 줄 `/clear` 와 `/spec-distill:epic-conductor <로드맵>`. 사용자가 그대로 이어 가면 다시 권하지 않고 다음 끊기 좋은 자리까지 간다 — 다음 턴의 첫 일로 표지를 다시 잡는다(맞추기 명령이 잡는다). **이 다섯 자리 밖에서는 두 줄을 주지 않는다.** 담당자나 돌고 있는 일을 기다리는 중이면 무엇을 기다리는지를 말한다. 「비우기 · 압축은 사용자만 한다」.
- `#### 표지를 푼 뒤 알림이 먼저 닿으면` — §3.4 셋째 불릿의 차례: `ledger claim --roadmap <로드맵>` 로 다시 잡기 → 알림 처리 → 자리 글 고쳐 쓰기 → `ledger release` → 두 줄 다시 내기. 처리하지 못한 알림을 둔 채 풀린 표지로 남기지 않는다.
- `#### 비우고 이은 뒤` — 비운 세션은 빈 표지를 질문 없이 잡는다 · 리더가 풀지 않은 채 비워졌으면 맞추기가 5 로 멈추고 넘겨받기를 묻는다(지금 그대로) · 맞추기 출력의 지난 시간 · 자리 글 · 앞 세션의 질문 창 · 세션 담당자 줄을 읽는 법은 `<SD>/references/conducting-step-1.md` 의 판단을 따른다(이 지시서에 다시 쓰지 않는다) · 이어받은 리더는 자리 글을 사실이 아니라 확인할 주장으로 읽고 원천과 다르면 원천을 따르고 다르다는 것을 말한다(§3.2) · 사용자가 조건과 상관없이 비웠다면 하니스 agent 목록을 조회해 표의 「견줄 줄」 을 가른 뒤 결과 파일이 있으면 거두고 없으면 다시 보낸다(§3.6) · 담당자를 리더보다 오래 살리는 선택(`hc run --outlive-parent`)은 쓰지 않는다 · 압축 · 비우기 뒤에는 이 대화에서 읽은 지시서를 읽은 것으로 치지 않는다(차례의 읽는 규칙).
- `#### 설계 대화 기록` — 설계 대화의 중간 상태는 그 에픽 옮김 폴더의 `design-dialog.md` 에 한 덩이가 정해질 때마다 덧붙인다(사용자 말 원문 · 리더 제안 · 잰 값 — 설계문서 `## 결정 기록` 의 입력) · team 형식에서는 과제 파일의 결정 기록이 그 자리다.
- `#### 이어서 해야 할 때 — 압축` — 지금 글을 살린다: 기록(설계문서 절)을 **커밋하고 기계 상태를 저장한 뒤** 두 줄 — `/compact` 와 `/spec-distill:epic-conductor <로드맵>`. 압축 뒤에는 걸음 1 부터 한다(§3.8).

차례(`conducting.md`):
- 「걸음에 달리지 않은 지시서」 의 끊고 잇기 줄을 `- 끊기 좋은 자리(설계가 승인되어 계획 담당자를 보낸 직후 · 계획 확인이 끝나 구현 담당자를 보낸 직후 · 머지 준비 담당자를 보낸 직후 · 에픽 PR 이 머지되어 걸음 6 을 마친 직후 · 오래 쉬었다 돌아온 첫 턴)에서 — `<SD>/references/conducting-resume.md`` 로(차례 파서는 마지막 ` — ` 에서 가른다 — 앞의 ` — ` 를 쓰지 않는다).
- 읽는 규칙 문단 뒤에 한 문단: 「돌아온 첫 턴 — 돌고 있는 일을 기다리거나 할 일 없이 멈춰 있다가 사용자 글을 받은 첫 턴에는 답하기 전에 자리 글 보기(`python3 "<SD>"/scripts/conductor_note.py show --roadmap <로드맵>`)로 지난 시간을 보고 이어 갈지 새로 시작할지를 먼저 말한다 — 지난 시간 보기가 표지 다시 잡기보다 먼저다. 얼마가 오래인지는 리더가 정해 밝힌다.」(§3.1 「이 줄은 부를 때마다 한 번 읽는 차례가 싣는다」 · §3.9 끝 문장).

걸음 지시서:
- 걸음 1 `- 기본값:` — 명령이 도는 차례 문장에 새 구간 셋을 넣고, 읽는 법 세 문장: 앞 세션의 질문 창이 이상이면 내린 질문마다 자리 글의 「열어 둔 질문」 을 보고 다시 묻는다(§3.5) · 자리 글은 원천과 견줄 주장이다 — 원천과 다르면 원천을 따르고 다르다는 것을 말한다 · 자리 글을 적은 터미널과 다르다는 줄이 나오면 그 사실을 사용자에게 알린다(§3.7). PR 캐시가 고쳐진 실행에서 구간 줄과 끝 묶음의 수가 다르면 끝 묶음을 따른다(「계획이 정한 것」).
- 걸음 1 `세션 담당자의 원천` 불릿 — 「다른 터미널의 리더가 띄운 담당자」 줄은 지우지 않고 사용자에게 두 길(그 터미널로 돌아가 거기서 비우고 잇기 · 담당자가 끝나기를 기다렸다가 결과 파일을 거두기)을 알린다 · 「지울 줄(터미널 끝남)」 은 결과 파일이 있으면 거두고 없으면 다시 보낸 뒤 리더가 지운다(§3.7).
- 걸음 1 판단의 「압축 · 새 세션 뒤에도 여기서 시작한다」 → 「압축 · 비우기 · 새 세션 뒤에도 여기서 시작한다」.
- 걸음 3 `보낸 뒤는 끊기 좋은 자리다 — 맥락이 무거우면 `<SD>/references/conducting-resume.md` 대로 압축을 권하고, 아니면 같은 턴에 다음 에픽의 설계로 간다.` → `보낸 뒤는 끊기 좋은 자리다 — 준비된 다음 에픽이 없으면 `<SD>/references/conducting-resume.md` 대로 비우기를 권하고(이어서 해야 할 때는 그 지시서의 압축 길), 아니면 같은 턴에 다음 에픽의 설계로 간다.` — 「아니면 같은 턴에 다음 에픽의 설계로 간다」 는 글자 그대로 남긴다(사용자 2026-11-29 「바로 다음 설계로 간다」). 지금 문장의 「맥락이 무거우면 … 압축을 권하고」 는 설계 §3.3(끊기 좋은 자리에서는 `/clear` 를 권한다)과 어긋나 바꾼다. · 걸음 3 4행 근처의 `사용자에게 다른 세션을 열라는 줄을 주지 않는다 — 같은 세션의 `/compact` 뒤 이어 갈 줄만 준다.` → `사용자에게 다른 세션을 열라는 줄을 주지 않는다 — 끊기 좋은 자리에서는 이 터미널의 `/clear` 와 지휘자를 부르는 한 줄을, 이어서 해야 할 때는 `/compact` 와 그 한 줄을 준다(`<SD>/references/conducting-resume.md`).`(앞 구절은 `test_conducting_loop.sh` 30행 · 201행 `forbid` 가 무는 글자 그대로 — §3.3 · §3.8). · 걸음 3 `- 남기는 것:` 에 「그 에픽 옮김 폴더의 `design-dialog.md`(설계 대화 기록)」.
- 옛 문장 훑기 — `grep -n -e '/compact' -e '다른 세션' -e '이어 갈 줄' -- references/conducting.md references/conducting-step-*.md references/conducting-team.md references/conductor-dispatch.md skills/epic-conductor/SKILL.md` 로 같은 꼴의 옛 문장(끊기 좋은 자리에서 `/compact` 만 주는 글)을 찾는다. 2026-11-29 에 훑은 결과는 위 걸음 3 4행 하나다(걸음 1 · SKILL 의 「다른 세션」 은 표지 넘겨받기 글 · SKILL 84행은 worktree 글이라 해당 없음). `references/conducting-manual.md` 의 `**/compact.**` 줄은 손 절차라 고치지 않는다(설계 Non-goals 「손 절차를 다시 쓰거나 없애기」). 구현 때 더 나오면 이 과제의 목록에 더하고 결과에 적는다.
- 걸음 4(계획 확인 뒤 구현 담당자를 보낸 자리) · 걸음 6(마친 뒤)에 같은 꼴 한 문장 — `… 끊기 좋은 자리다 — `<SD>/references/conducting-resume.md` 를 따른다.` 걸음 5 에는 더하지 않는다(머지 준비 담당자는 계획 3 뒤에 생긴다).
- SKILL `### 3.` 첫 문단의 「자리 · 원격 받기 · … · 실행 원장을 차례로 돌고」 에 새 구간 셋을 넣는다. 펜스 · 종료 코드 표는 그대로다.

- [ ] **Step 1: 실패하는 단언으로 바꾸고 더한다** — `tests/test_conducting_loop.sh`:
  - (뒤집힘) `COMPACT` 를 뽑는 awk 의 머리 글자 `### /compact 시점` → `### 끊고 잇기`. 그 아래 두 단언(``/compact` 와 `/spec-distill:epic-conductor <로드맵>`` · `커밋하고 기계 상태를 저장한 뒤`)은 글자 그대로 둔다 — 압축 소절이 그 글을 싣는다.
  - (기대값 뒤집기 — 줄이지 않는다) 걸음 3 의 `보낸 뒤는 끊기 좋은 자리다 — 맥락이 무거우면 …` 단언의 기대 글을 새 문장 전체(`보낸 뒤는 끊기 좋은 자리다 — 준비된 다음 에픽이 없으면 `<SD>/references/conducting-resume.md` 대로 비우기를 권하고(이어서 해야 할 때는 그 지시서의 압축 길), 아니면 같은 턴에 다음 에픽의 설계로 간다`)로 바꾼다 — 「아니면 같은 턴에 다음 에픽의 설계로 간다」 를 계속 물고 기대 글은 길어진다. 지금 기대 글의 「압축을 권하고」 는 §3.3 과 어긋나 그대로 둘 수 없다.
  - (새) 걸음 3 에 `/clear` 와 지휘자를 부르는 한 줄이 있고, 옛 구절 「`/compact` 뒤 이어 갈 줄만 준다」 가 없다(없음 확인의 짝: 고치기 전 판에서는 있다).
  - (새) 끊고 잇기 지시서에 `비우기 · 압축은 사용자만 한다` 가 있다 · `두 줄을 주지 않는다` 가 있다 · `무엇을 기다리는지` 가 있다.
  - (새) 차례와 끊고 잇기 지시서에 저마다 `표지 다시 잡기보다 먼저` 가 있다.
  - (새) 끊는 차례 순서 — 끊고 잇기 지시서에서 `conductor_note.py write` < `ledger release` < `/clear` 의 첫 자리 차례(파이썬 `find` 로 — 이 파일의 `approve_order` 꼴).
  - (새) 차례의 끊고 잇기 줄에 다섯 자리의 이름 다섯(`계획 담당자를 보낸 직후` · `구현 담당자를 보낸 직후` · `머지 준비 담당자를 보낸 직후` · `걸음 6 을 마친 직후` · `돌아온 첫 턴`)이 있다 — 이 줄은 `conductor_toc.py files --kind extra` 가 그 지시서 경로를 그대로 내는지도 본다.
  - 새 단언마다 뜻을 싣는 문장을 지운 사본에 대해 붉어지는 것을 한 번 본다(「망가뜨려 보기」).
- [ ] **Step 2: 돌려 실패를 본다.**
- [ ] **Step 3: 글을 쓴다.** 새 글은 쉬운 말 규칙(`shared/style/plain-language.md`)을 따른다. `AskUserQuestion` 을 새로 두지 않는다(질문 자리 전수 목록을 늘리지 않는다).
- [ ] **Step 4: 돌릴 락** — `git grep -l -e 'conducting' -e 'epic-conductor/SKILL' -- 'plugins/*/tests/*' 'shared/tests/*' ':!*fixtures*'` 로 고른 것(적어도 `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_conductor_toc.py` · `test_walk_docs.py` · `test_conductor_state_branch_docs.py` · `test_epic_conductor_skill.sh` · `test_plain_gate_templates.sh` · `test_repo_literals.sh` · `test_parallel_recommend_docs.sh` · `test_review_hook_removed.py` · `shared/tests/test_conducting_lock_targets.sh` · `shared/tests/test_skill_reference_pointers.sh` · `shared/tests/test_ask_recommendation.sh` · `shared/tests/test_invocation_surface.sh`). 이 과제의 뒤집힘 밖의 붉음은 고치지 않고 멈춘다.
- [ ] **Step 5: 커밋** — `docs(spec-distill): 끊고 잇기 지시서를 비우고 잇기로 고쳐 쓰고 걸음 지시서가 그 자리를 가리킨다`.

---

### Task 7: 리더 역할 문서 두 줄

설계 §3.9(앞의 두 줄 — §6 아래 문단) · AC21(계획 2 몫).

**Files:**
- Modify: `docs/superpowers/roadmaps/leader/CLAUDE.md`(레포 루트 기준) · `templates/team/role-leader.md`

두 파일의 `## 할 일` 에서 `- 결과 파일을 산출물과 대조한 뒤에만 받음 줄을 쓴다.` 다음 줄에 이 두 줄을 같은 글로 넣는다(틀의 할 일 끝에서 둘째 줄 — 규칙 검사 줄 — 의 자리를 지켜 `tests/test_team_files.py` 의 그 단언을 그대로 둔다):

```text
- 끊기 좋은 자리에서 자리 글을 적고 표지를 푼 뒤 비우기를 권한다(비우는 것은 사용자가 정한다).
- 기다리다 사용자 글을 받은 첫 턴에는 지난 시간을 보고 이어 갈지 새로 시작할지를 먼저 말한다.
```

- [ ] **Step 1: 두 파일에 넣는다.**
- [ ] **Step 2: 돌릴 락** — `tests/test_team_files.py` · `tests/test_start_bundle.sh` · `tests/test_human_gate_e2e.sh` · `tests/test_roadmap_model.py` · `tests/test_team_docs.py`. 붉으면 멈춘다(이 과제는 단언을 바꾸지 않는다).
- [ ] **Step 3: 커밋** — `docs(spec-distill): 리더 역할 문서에 끊고 잇기 두 줄을 더한다`.

---

### Task 8: 판 · CHANGELOG · README · 미룸 표

설계 AC34 · AC21(이미 깐 레포 공지). 미룸 표 「README 의 맞추기 종료 코드 목록 · CHANGELOG 가 가리킴 문서 고침을 빼먹었다 · README 원장 줄」.

**Files:**
- Modify: `.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md` · 설계문서 `## 미룸` 표(아래 「미룸 표와 Deferred to plan」 의 처분대로)

- [ ] **Step 1: 기본 브랜치를 합친다** — `git fetch origin && git merge origin/HEAD`(충돌이면 멈추고 보고). E3 계획 1 · 다른 열린 일이 먼저 머지됐으면 겹친 파일의 단언을 다시 돈다(Task 4 · 5 · 6 의 락).
- [ ] **Step 2: 판** — `git show origin/HEAD:plugins/spec-distill/.claude-plugin/plugin.json` 의 판에서 minor 하나 위.
- [ ] **Step 3: CHANGELOG** — `## [<판>] — <YYYY-MM-DD>`: Added(`conductor_note.py` 자리 글 쓰기 · 보기 · 지난 시간 · `conductor_status.py waiting lower-others` · 맞추기의 구간 셋) · Changed(끊고 잇기 지시서가 비우고 잇기로 · 세션 담당자 구간이 다른 터미널 · 끝난 담당자를 가른다 · 원장의 빈 `--session` · 차례와 걸음 지시서의 가리킴 · 리더 역할 문서와 틀의 두 줄 — 「이미 깐 레포는 `docs/superpowers/roadmaps/leader/CLAUDE.md` 에 두 줄을 손으로 더한다」). 앞 판 항목에 빠졌던 것 한 줄: 계획 1 의 판(9.4.0)이 손 절차를 가리키는 문서(`redecompose.md` · `epic-handoff.md` · `proceed-gate.md` · `qg-review.md`)를 고쳤다는 것 — 지난 판 항목은 고치지 않고 이 판의 Changed 에 적는다. 호출 이름은 그대로라고 적는다.
- [ ] **Step 4: README** — 스크립트 목록에 `conductor_note.py` 한 줄(무엇을 · 쓰기는 표지를 쥔 세션만 · 종료 코드 0 · 2 · 3 · 5). `conductor_sync.py` 줄에 새 구간 셋, 종료 코드 목록을 닫힌 목록으로 읽히지 않게(「그 밖에는 멈춘 구간이 낸 종료 코드」). `conductor_status.py` 줄에 `waiting lower-others`. 원장 줄에 「`--session` 을 주지 않으면 이 세션의 번호를 스스로 읽는다」.
- [ ] **Step 5: 미룸 표** — 아래 표의 「받음」 행은 `## 미룸` 표에서 그 행(받은 부분)을 지우고, 「다시 미룸」 행은 이유 칸 끝에 `· 2026-11-29 계획 2 — <이유>` 를 덧붙이고 받는 곳을 바꾼다. 리뷰 후속으로 미룬 것도 같은 표에 올린다. 다른 행 · 다른 절은 건드리지 않는다.
- [ ] **Step 6: 판 테스트** — `shared/tests/test_changelog_integrity.sh` · `git grep -l 'plugin.json' -- 'plugins/spec-distill/tests/*' 'shared/tests/*'` 가운데 판을 보는 것.
- [ ] **Step 7: 커밋** — `chore(spec-distill): 판을 올리고 CHANGELOG · README · 미룸 표를 맞춘다`.

---

## 미룸 표와 Deferred to plan — 이 계획의 처분

| 행(설계 `## 미룸` 또는 `### Deferred to plan`) | 처분 | 자리 · 이유 |
|---|---|---|
| 원장 `--session` 생략 — 세션 없음 테스트 범위 · `--session ""` · 해결자의 영어 줄 · 타입 표기 | 받음 | Task 1 |
| 맞추기 — 「처음」 을 잃는 두 길 | 질문 창 쪽 받음 · 주인 모를 worktree · 판 차이 쪽 다시 미룸(E2 계획 4) | 질문 창 내리기는 돌 때마다 돈다(Task 4). 나머지 두 구간은 문서화된 길(`--reset` 뒤 `release` → 다시 맞추기 · `--takeover`)이 「처음」 을 되찾고, 잃는 것은 손으로 넘겨받은 길뿐이다 |
| 맞추기 — 작업 목록 줄을 자리 차례로 짝짓기 · `task_view` 와 `cmd_show --tasks` 겹침 · 현황 화면을 거꾸로 읽는 글자 · 이상 줄을 `conductor_` 머리로 고르기 · 변이 증거 없는 테스트 둘 | 다시 미룸(E2 계획 4) | §3 이 기대지 않는 정리다. 현황 화면 읽기(`_status_block` · `read_view`)는 E3 계획 1 이 같은 자리를 고친다 — 그 뒤에 보는 것이 겹침이 적다 |
| 맞추기 테스트 시간 | 재기만 받음 · 줄이기 다시 미룸(E2 계획 4) | 새 클래스를 두지 않고 앞뒤 시간을 결과에 적는다(Task 0 · 5). 줄이기는 준비물 꼴을 바꾸는 일이라 §3 과 따로다 |
| 맞추기 — 다시 센 작업 목록 실패의 사유 · 어느 수를 따르나 | 받음 | Task 4(끝 묶음 줄) · Task 6(걸음 1 한 문장) |
| 세션 담당자 대조 — 표에 없는 끝난 터미널 · finished 거르는 방향 | 받음 | Task 5 |
| 진입 — AC13 락이 펜스 전체 수를 박는다 · 「0 이면 4 로」 글 | 다시 미룸(E2 계획 4) | 이 계획은 진입 펜스를 바꾸지 않는다 — 지금 글에 맞다 |
| 진입 — rc 3 갈래의 「세션 번호를 얻지 못했다」 글자 | 받음 | Task 4(`test_stop_no_session` 이 SKILL 글자와 견준다) |
| README 종료 코드 목록 · CHANGELOG 가리킴 문서 · README 원장 줄 | 받음 | Task 8 |
| `test_conductor_sync.py` 환경 걸러내기 줄 | 받음 | Task 4 Step 1 |
| a85b6d38(프로세스 번호 대신 표지 풀기) · 5a74804e(다른 터미널 가르기를 돌 때마다 · 「이 터미널에서」 · 자리 글 머리의 터미널) · 8b5f8646(첫 쓰기 전에 읽은 지난 시간 · 지난 시간 보기가 먼저) · 32896450(차례가 자리를 이름으로) · 012f4dbb(역할 문서 셋째 줄은 계획 3) · d1e88bad(테스트할 자리 두 행) | 본문이 답함 — 본문을 따름 | §3.4 · §3.3 · §3.7 · §3.1 · §1.2 · §6 · 테스트할 자리 → Task 3 ~ 7 |
| 8183996f(지난 시간을 재는 파일) | 계획이 정함 | 「계획이 정한 것」 — 기계 상태 폴더 바로 아래의 일반 파일 |
| 지휘 기록 2026-11-25 — 판정 거두기 명령의 표지(`Ruling:`) 넓히기 | 다시 미룸(E2 계획 4) | §3 밖이고 `workflow_superpowers.ruling_said` 는 다른 표면도 읽는다 |
| 지휘 기록 2026-11-27 — 고르지 않은 제안 열(보관 사본 `qg-E2-recheck-pr341-2026-11-27`) | 겹치는 것 받음 · 나머지 다시 미룸(E2 계획 4) | 끝난 터미널 거르기 · 다시 센 실패는 위 행으로 받는다. 테스트 짜임 제안은 정리다 |
| 지휘 기록 2026-11-27 — 읽는 칸을 잘못 빼는 과잉 제외(`PR_RUN_COLUMNS`) | 받음 | Task 4 `PrCacheFacts.test_run_columns_do_not_reach_the_tail` — 이 계획이 같은 끝 묶음(다시 센 실패 줄)을 고치므로 그 끝 묶음이 빼는 칸에 기대지 않는다는 것을 실행으로 박는다. `control_plane.py` 가 PR 0개 줄의 「확인한 때」 를 출처 글에 싣는 자리(1107행 근처)가 끝 묶음에 닿으면 실패한다 — 그때는 고치지 않고 돌려보낸다 |

## 리더가 재는 것 — 구현 과제가 아니다

구현 agent 는 아래를 재거나 지휘 기록에 쓰지 않는다. AC 보고에는 `미룸 — 리더가 머지 뒤 잰다` 로 적는다. 지어낸 기록은 Anti-goal(「리더가 직접 보지 않은 결과를 본 것처럼 사용자에게 보이는 것」)이다.

- **AC18(계획 2 머지 뒤 · 새 판을 읽는 새 세션에서)** — 리더가 `hc` 로 세션 담당자 하나를 띄운 채 끊는 차례(자리 글 → 표지 풀기 → 두 줄)를 밟고 같은 터미널에서 `/clear` 뒤 지휘자를 한 줄로 불러, 맞추기의 세션 담당자 구간이 그 담당자 줄을 어긋난 줄로 내지 않는지 · 넘겨받기 질문이 뜨지 않는지 · 담당자 알림이 새 대화에 닿는지를 재 설계문서 `## 지휘 기록` 에 적는다. 이 기계에서는 새로 띄운 대화형 세션이 Claude Code 첫 실행 화면에서 멈춘다(리더는 그 화면에 키를 넣지 않는다) — 담당자를 띄우지 못하면 「못 쟀다 — 그 이유」 를 적는다. 명령 쪽 동작은 Task 5 의 `test_same_terminal_after_clear_keeps_my_children` 이 문다.
- **AC20(같은 때)** — 하니스 하위 agent 하나와 백그라운드 셸 일 하나를 걸어 둔 채 비웠을 때 그 알림이 새 대화에 닿는지를 재 지휘 기록에 적는다. 재지 못했으면 못 쟀다고 적는다. 어느 쪽이든 §3.1 의 첫 조건은 지시서에 남는다(Task 6).
- **AC36(계획 2 머지 뒤)** — 비우고 이은 리더가 맞추기를 마친 자리에서 에픽마다의 단계 · 사용자를 기다리는 것 · 다음에 할 일을 스스로 말하고 원천(상태 계산 · 기계 상태 · 자리 글)과 맞는지 · 되묻거나 지난 대화를 찾아 읽지 않았는지를 지휘 기록에 적는다. 틀린 것이 있으면 무엇이 빠져서 틀렸는지를 적고 차례나 자리 글의 절을 고친다.

## 실행 권장(실행하는 쪽이 띄울 때마다 SDD 「Model Selection」 으로 다시 고른다)

Task 0 · 1 · 2 · 7 · 8 은 표준 등급(좁고 자리가 정해진 고침) · Task 3 · 4 · 5 는 높은 등급(새 모듈 · 여러 스크립트 엮기 · 출력 꼴과 AC11) · Task 6 은 높은 등급(지시서 글의 판단과 락 여럿) · 과제 리뷰어는 그 과제와 같은 등급 · 마지막 전체 리뷰는 가장 높은 등급. 이 계획의 과제는 맞추기 명령 하나를 여러 과제가 차례로 고치므로(Task 4 → 5) 차례대로 보낸다.

## 마지막 전체 리뷰에 실을 것

고른 실행 방식의 마지막 전체 리뷰(브랜치 전체)에 아래를 싣는다.

- 설계문서 `## Acceptance Criteria` 의 AC 목록 전부. 리뷰는 AC 마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거>` 로 보고하고, 그 보고를 git 이 추적하지 않는 파일(`$TMPDIR/plan2-ac-report.md`)에 적는다. 이 계획 몫은 AC14 ~ AC21 · AC34 · AC36 이다 — AC18 · AC20 은 명령 · 지시서 쪽이 들어갔으면 `미룸 — 리더가 머지 뒤 잰다(명령 쪽: <테스트 이름>)`, AC21 은 두 줄이 들어갔으면 `미룸 — 셋째 줄은 계획 3(설계 §6)`, AC36 은 `미룸 — 리더가 머지 뒤 걸어 본다`. 계획 1 의 AC 는 `구현됨 — 계획 1(PR #341)`, 계획 3 · 4 의 AC 는 `미룸 — 계획 <n>(설계 §6)`, AC35 는 계획 1 뒤 리더 몫이다. 설계 §6 이 받는 곳을 정한 것은 `## 미룸` 표에 다시 올리지 않는다.
- 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지) — `/clear` · `/compact`(그대로) · hc 의 터미널 주소와 자식 · 표지와 `ledger release`(표지 꼴 그대로 · 새 표지 장치를 만들지 않았는지) · 기계 상태와 옮김 폴더(자리 글 · 설계 대화 기록의 자리) · `nofollow_write`(writer) · 지금 스크립트(맞추기가 같은 일을 다시 짜지 않고 부르는지) · 시작 훅 · 바깥 인계 도구를 쓰지 않았는지.
- 끝에서 끝 흐름: 끊기 좋은 자리 → 조건 넷 → 자리 글 쓰기 → 표지 풀기 → 두 줄 → (같은 터미널에서) `/clear` → 지휘자 한 줄 → 맞추기(표지를 질문 없이 잡음 · 앞 세션의 질문 창 내림 · 담당자 줄 그대로 · 지난 시간 · 자리 글) → 걸음 1 판단 → 서 있는 걸음의 지시서. 그리고 표지를 푼 뒤 알림이 먼저 닿은 길 · 리더가 풀지 않고 비운 길(5 → 넘겨받기) · 다른 터미널에서 이은 길(터미널 다름 줄 · 「지시하거나 닫지 못한다」). 각 길에서 지시서가 가리키는 명령의 종료 코드를 받는 글이 있는지.
- 이 계획의 AC 가운데 `미룸` · `빠짐` 과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다.
- PR 을 만들기 전에 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md $TMPDIR/plan2-ac-report.md` 를 돌려 경고를 사용자에게 보인다.
- 구현 결과에 「뒤집힌 테스트」(이 계획이 이름 붙인 것: `test_conducting_loop.sh` 의 `COMPACT` 머리 · 걸음 3 보낸 뒤 문장(기대값만 바뀌고 길어진다 — 「아니면 같은 턴에 다음 에픽의 설계로 간다」 를 계속 문다) · `test_conductor_sync.py` 의 `SEGMENTS` · `test_segments_in_order` · `test_same_state_same_output` · `test_session_workers`)와 「없어진 테스트」(없어야 한다)를 갈라 적는다. 전체 스위트는 리더의 머지 전 대조가 돈다.
- 사람에게 쓰는 글 규칙 — 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 · 첫 줄에 상태 · 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다).
