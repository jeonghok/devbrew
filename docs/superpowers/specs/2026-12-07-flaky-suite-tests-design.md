---
name: flaky-suite-tests
type: design
created_at: 2026-12-07
next_phase: superpowers:writing-plans
issues: [399, 413]
---

# 저절로 실패하는 테스트 셋 · 대조가 실패 출력을 남긴다 · Design

> 전체 스위트 대조에서 가끔 저절로 실패하는 테스트 셋(#399 둘 · #413 하나)을 원인대로 고치고, 다음에 흔들리는 테스트가 나와도 한 번에 원인을 보도록 대조가 실패한 테스트의 출력을 남긴다.

## Context / Why

- 전체 대조는 두 시간 넘게 걸린다. 끝에 흔들리는 실패가 하나 나오면 다시 돌리거나 사람이 진짜 고장인지 가려야 한다. 대조를 돌리는 모든 로드맵이 같은 테스트를 만난다.
- 세 이슈 모두 실패 때의 출력이 없었다 — `tools/suite/run-all.sh` 가 대상의 출력을 `FAILED <대상>: <이름>` 줄로 줄이고, `merge_check.py` 가 이름만 뽑은 뒤 작업 폴더(`merge-check/run-*`)를 지운다. 출력을 버리는 자리가 둘이다.

## 측정 (2026-12-07, 이 설계의 근거)

부하 일꾼 10–20개를 함께 돌려 잼.

| 테스트 | 실패 | 원인 |
|---|---|---|
| `test_conductor_branch.Delete.test_the_counted_tip_may_be_given_whole_or_as_its_first_eight_and_nothing_else` (#399-1) | 10/600 | 확인 — 실패 10번 모두 해시 앞 여덟 글자가 숫자뿐이라 `tip[:8].upper() == tip[:8]`, 거절(rc 2) 자리에서 지우기 성공(rc 0). 커밋 날짜를 고정하지 않아 해시가 매번 다르다 |
| `test_conductor_ledger.PendingSeat.test_flush_moves_no_pending_line_when_a_foreign_blob_is_unreadable` (#413) | 2/600 · 진단 10/2000 | 확인 — 실패는 모두 첫 양성 대조 `loose.is_file()`. `fetch` · `push` 뒤 git 이 띄우는 배경 정리(`git maintenance run --auto --quiet --detach`)가 가끔 `git repack -d -l --cruft … --write-midx` 까지 가서 낱개 객체를 팩으로 묶는다(GIT_TRACE2 로 실패 순간 확인). 남의 커밋을 받은 직후엔 낱개, 다음 `add` 뒤엔 팩 안 |
| `test_suite_lock.Lock.test_wait_queues_until_released` (#399-2) | 0/600 · 모듈 통째 0/640 | 재현 못 함. 코드에서 찾은 틈은 하나 — 본 스레드가 0.6초 안에 `take` 의 기다림에 들어가지 못하면(기계가 바쁨) 지우기가 먼저 끝나 「기다린다(줄)」 알림 없이 잡는다. 이슈의 `ERROR` 는 설명하지 못했다 |

## Goals

- 세 테스트가 시간 · 무작위 값 · git 배경 작업에 기대지 않는다.
- 대조가 실패한 테스트의 출력(traceback)을 남기고, 판정 옆에 그 자리를 알린다.

## Non-goals

- 로드맵마다 따로인 스위트 잠금(#321).
- 이번에 만나지 않은 다른 흔들리는 테스트 찾기.
- `suite_lock.py` 자체 수정 — 잠금 코드가 「지워지는 중」 을 못 견딘다는 증거가 없다.

## Anti-goals

- 단언을 느슨하게 해서 통과시키기(원인을 가린다).
- 실패 출력이 대조의 실패 이름 뽑기를 오염시키기 — 출력 안의 `FAILED (failures=1)` 같은 줄이 가짜 이름이 되면 판정이 거짓이 된다.
- 대조 출력 전체를 지휘자 화면에 쏟기.

## Approaches

### 대조 출력 남기기

1. **층마다 자기 몫 (고름)** — `run-all.sh` 는 실패한 대상의 원래 출력을 그 `FAILED` 줄들 뒤에 줄마다 `    | ` 를 붙여 낸다. `merge_check.py` 는 실패가 있던 쪽의 명령 출력 전체를 작업 폴더 밖 파일로 남기고 판정 옆에 경로를 알린다. `merge_check` 쪽은 어느 레포의 테스트 명령에도 통하고, 손으로 `run-all.sh` 를 돌려도 traceback 이 보인다.
2. 환경 변수로 폴더를 넘김 — 두 스크립트 사이 약속이 늘고, 다른 레포 명령 · 손 실행은 아무것도 남지 않는다.
3. `merge_check` 가 출력을 화면에 쏟음 — 두 시간짜리 로그가 화면을 덮는다(버림).

### #413 배경 정리 끄기

1. **테스트 픽스처에서 (고름)** — `conductor_branch_fixture.GIT_ENV`(이미 `GIT_CONFIG_GLOBAL=/dev/null` 을 싣고, `mock.patch.dict(os.environ, GIT_ENV)` 로 프로세스 안 스크립트의 git 까지 덮는다)에 `GIT_CONFIG_COUNT` 로 `maintenance.auto=false` · `gc.auto=0` 을 더한다. 단독 · 전체 실행 모두 고쳐지고, 끝난 테스트의 배경 작업이 임시 폴더 정리와 부딪히는 일도 사라진다.
2. `run-all.sh` 에서 스위트 전체 — 단독 실행은 그대로 흔들리고, 환경을 새로 짓는 테스트엔 닿지 않는다.
3. 단언 완화 — anti-goal.

### #399-1 · #399-2

- 각각 길이 하나라 고르지 않았다(아래).

## 결정된 것

### #399-1 커밋 해시 테스트

- `tip[:8].upper()` 는 `tip[:8]` 과 다를 때만 「받으면 안 되는 값」 에 넣는다.
- 대소문자 거절은 `tip.upper()`(40자, 숫자뿐일 확률 ≈ 0)로 늘 잰다.

### #413 원장 테스트

- 위 Approaches 1. `qg_review_state_fixture.GIT_ENV` 처럼 같은 꼴의 다른 픽스처에 넓힐지는 만드는 이의 몫(아래).

### #399-2 잠금 테스트

- 지우는 스레드는 0.6초 잠 대신, `say` 가 「기다린다(줄)」 을 받은 순간 세우는 신호(`threading.Event`)를 기다린 뒤 지운다. 신호 기다림엔 상한을 두어 오지 않으면 테스트가 멈추지 않고 실패한다.

### 대조 출력 남기기

- `run-all.sh`: 대상이 실패했을 때만(이름 줄을 냈거나 rc≠0) 그 대상의 출력 전체를 `    | ` 접두로 붙인다. 접두는 공백이 아닌 글자를 담아 `^\s*✗` · `^\s*not ok` 같은 공백 허용 모양에도 걸리지 않는다. 성공한 대상의 출력은 지금처럼 내지 않는다.
- `merge_check.py`(테스트 명령 경로 · 탐지 경로 모두): 실패가 있던 쪽(합친 사본 · 기준 사본)의 명령 출력 전체를 `<기계 상태 폴더>/merge-check/` 아래 작업 폴더(`run-*`) 밖의 파일로 남긴다. 작업 폴더 정리 · orphans 정리가 지우지 않는 자리다. `판정:` 줄 앞에 `- 실패 출력: <경로>` 를 쪽마다 한 줄 낸다. 실패가 없으면 파일도 줄도 없다.
- 남긴 파일은 최근 대조 5번 몫만 두고 오래된 것은 대조가 끝날 때 지운다(쌓이지 않게).
- 지휘 순환 걸음 5 지시서(`plugins/spec-distill/references/conducting-step-5.md`)의 「종료 코드 1(새 실패)이면」 문장에 「`실패 출력` 줄의 파일을 먼저 읽는다」 를 더한다 — 남겨도 지휘자가 읽지 않으면 쓸모가 없다.
- 판 올림: `merge_check.py` 가 바뀌므로 spec-distill 판을 한 번 올리고 CHANGELOG 에 적는다. `tools/suite/` · `tests/` 는 판 대상이 아니다.

## 만드는 이의 몫

- 남길 파일의 이름 꼴(둘 개수는 최근 대조 5번 — 설계의 내 판단).
- `GIT_CONFIG_COUNT` 를 덮어쓸지, 이미 있으면 뒤에 덧붙일지(`quality-gates/scripts/topic-head.sh` 의 덧붙이는 꼴 참고).
- `maintenance.auto=false` 를 같은 꼴의 다른 픽스처(`qg_review_state_fixture` 등)에도 넣을지 — 그 픽스처가 `fetch` · `push` 를 하고 낱개 객체 · 팩 상태를 보는 단언이 있을 때만.
- 탐지 경로에서 「쪽의 출력」 을 무엇으로 볼지(`run_side` 가 모은 단위별 표준 오류를 이어 붙이는 것이 자연스럽다).

## 테스트할 자리

반복 측정의 「실패 0번」 은 증거로 쓰지 않는다 — 결정적인 확인만 둔다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `conductor_branch.py delete --confirmed <값>` 명령줄 | 앞 여덟 글자가 숫자뿐인 끝에서도 거절 목록 단언이 거짓 실패하지 않고, 대소문자만 다른 40자 값은 늘 거절(rc 2) | 잡음: 무작위 해시에 기댄 단언 · 못 잡음: 거절 규칙 자체의 다른 구멍 | `plugins/spec-distill/tests/test_conductor_branch.py` |
| 픽스처 환경(`conductor_branch_fixture.GIT_ENV`) 아래의 git 호출 | `fetch` · `push` 를 해도 `git maintenance run` 이 뜨지 않는다(GIT_TRACE2 로 봄) · 양성 짝: 픽스처 값 없이는 뜬다 | 잡음: 배경 정리가 테스트 레포를 바꾸는 것 · 못 잡음: 픽스처 밖에서 환경을 새로 짓는 테스트 | `plugins/spec-distill/tests/test_conductor_branch.py`(픽스처를 쓰는 곳) |
| `suite_lock.take(wait=…)` | 본 스레드가 늦게 기다림에 들어와도(대역) 「기다린다(줄)」 을 알리고 잡는다 | 잡음: 시간 순서에 기댄 테스트 · 못 잡음: 이슈의 설명 안 된 `ERROR` | `plugins/spec-distill/tests/test_suite_lock.py` |
| `tools/suite/run-all.sh` 표준 출력 | 실패한 대상의 출력이 `    | ` 접두로 실리고, 성공한 대상의 출력은 실리지 않는다 | 잡음: 출력이 다시 버려지는 것 · 못 잡음: 아주 큰 출력의 크기 | `tools/suite/test_suite_timing.py` |
| `merge_check.py run` 표준 출력 · 남긴 파일 | 실패가 있던 쪽마다 `실패 출력` 줄과 파일, 파일에 traceback 이 있다 · 실패가 없으면 줄 · 파일이 없다 · 실패 출력 안의 `FAILED (failures=1)` 이 이름 집합을 늘리지 않는다(양의 짝: 접두 없는 같은 줄은 이름이 된다) · 오래된 파일은 최근 대조 5번만 남는다 | 잡음: 대조 판정 오염 · 파일 소실 · 쌓임 · 못 잡음: 지휘자가 파일을 실제로 읽는지 | `plugins/spec-distill/tests/test_merge_check.sh` |
