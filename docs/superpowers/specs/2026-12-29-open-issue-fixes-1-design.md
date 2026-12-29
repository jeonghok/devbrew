---
name: open-issue-fixes-1
type: design
created_at: 2026-12-29
source_intent: docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md
next_phase: superpowers:writing-plans
---

# 열린 이슈 고치기 1 · Design

> 다른 브랜치와 겹치지 않아 지금 고칠 수 있는 항목 74개를 PR 하나로 고친다. 머지되면 #519 · #555 · #578 을 닫는다.

## 의도

- 사용자는 열린 이슈를 해결해서 닫으려 한다. 「하지 않음으로 하는게 아니라 해야지, 너는 이슈를 해결하라고 시작한건데,」
- 2026-12-29 에 이슈의 항목을 하나씩 `origin/main` `02294756c` 의 코드와 대조했다. 작은 결함과 테스트 빈틈이 약 140개 남아 있었다. 이 설계는 그 가운데 지금 고칠 수 있는 것이다.

## 목표

- 아래 표의 항목이 D5 를 빼고 모두 고쳐진다. D5 는 PR 3 으로 옮겼다.
- #519 · #555 · #578 은 남은 항목이 없어 닫는다. 나머지 이슈에는 이 PR 이 고친 항목을 댓글로 남긴다.

## 하지 않는 것

- 이슈에 없는 결함을 고치는 것. 찾은 것은 「범위 밖에서 찾은 것」 에 적는다.
- 새 지침 · 새 검사 · 새 설정을 만드는 것.
- 다른 열린 브랜치나 정비 로드맵이 고치는 파일을 건드리는 것. `CHANGELOG.md` 와 줄만 더하는 `docs/removed-tests.md` 는 예외다.
- 화면 글의 글자를 확인하는 테스트를 더하는 것.

## 방법

| 방법 | 장점 | 단점 |
|---|---|---|
| **파일이 풀리는 차례로 PR 4개 (고름)** | 지금 되는 것부터 고치고 충돌이 적다 | 한 이슈가 여러 PR 에 걸쳐 늦게 닫힌다 |
| 이슈마다 PR 하나 | PR 과 이슈가 하나씩 맞는다 | PR 이 10개를 넘고 그때마다 전체 테스트와 리뷰가 돈다 |
| 모두 머지된 뒤 한 번에 | 테스트와 리뷰가 한 번이다 | 가장 늦는 브랜치까지 아무것도 고치지 못한다 |

이 문서는 첫 PR 의 설계다. 커밋은 아래 절마다 나눈다. 뒤의 세 PR 은 저마다 설계를 따로 쓴다.

| PR | 시작하는 때 | 닫는 이슈 |
|---|---|---|
| 1 (이 문서) | 지금 | #519 #555 #578 |
| 2 | #601 머지 뒤 | #590 |
| 3 | #584 와 정비 로드맵의 남은 묶음(E7) 머지 뒤 | #541 #558 #594 |
| 4 | `feature/front-stage-compaction` 과 `feature/quality-pipeline-compaction` 머지 뒤 | #480 #487 #488 #513 #559 |

#267 · #377 에는 동작을 새로 정할 항목이 있어 그 설계가 끝난 뒤에 닫는다.

## 설계

`SD` 는 `plugins/spec-distill`, `QG` 는 `plugins/quality-gates` 다. 「달라지는 것」 이 「없음」 이면 테스트나 글만 바뀐다.

### A. Lookout 의 틀린 표시 (#541)

| 번호 | 지금 | 고침 | 달라지는 것 |
|---|---|---|---|
| A1 (2번) | 에픽의 브랜치 이름이 바뀌거나 더해져도 앞에서 읽은 PR 답이 유효하다고 본다 | `SD/herdr/lookout/store.js` 의 `carryPrs` 가 이번 브랜치에 마지막으로 PR 답을 받은 때 없던 이름이 있으면 `prs_unread` 를 켠다. PR 을 다시 읽으면 풀린다 | 다시 읽기 전까지 머지 수가 「모름」 이나 「이상」 으로 보인다 |
| A2 (3번) | 레포 밖 폴더에서 도는 리더 세션을 「없다」 고 한다 | `SD/scripts/lookout_collect.py` 의 `attach_sessions` 가 폴더로 레포를 찾지 못한 세션을, 그 세션을 `conductor_session` 으로 적은 로드맵이 있는 레포에 싣는다 | 그 리더가 보인다. 다른 레포의 폴더에서 도는 리더는 여전히 「없다」 로 나온다 |
| A3 (4번) | 권한이 없어 보지 못한 폴더를 레포가 아니라고 확인한 폴더로 친다 | 같은 파일의 `common_dir` 이 `os.path.isdir` 대신 `os.stat` 을 쓴다. 없음과 폴더 아님만 `(None, None)` 이고, 다른 오류는 까닭을 돌려준다 | 확인하지 못한 까닭이 문제 목록에 나온다 |
| A4 (5번) | 리뷰 요청이 11명 이상이면 11명째부터 말없이 빠진다 | `SD/scripts/lookout_github.py` 의 `reviewRequests(first:10)` 을 `first:100` 으로 | 빠지던 리뷰어가 보인다 |

### B. codex 리뷰와 문서 비평의 실행 (#559 · #590)

| 번호 | 지금 | 고침 | 달라지는 것 |
|---|---|---|---|
| B1 (#559) | 남은 사본에 읽기 전용 폴더가 있으면 새 사본을 만들 때 지우지 못한다 | `shared/worktree/qg-worktree.sh` 의 `clear_stale_copy` 가, 지워도 되는지 확인한 뒤 지우기 전에 권한을 푼다. 같은 파일의 지우기 갈래가 이미 쓰는 줄과 같다 | 멈추던 리뷰가 돈다 |
| B2 (#559) | 사본 만들기가 성공하면 그때 나온 경고를 버린다 | `shared/codex/codex_review.py` 가 성공했을 때도 경고를 표준 오류로 옮긴다. 계획에서 성공한 실행의 표준 오류를 먼저 보고, git 의 진행 글이 섞이면 스크립트가 낸 줄만 옮긴다 | 경고가 보인다 |
| B3 (#559) | 새 `start` 가 같은 폴더에 있는 다른 세션의 창을 말없이 닫는다 | 지금처럼 닫되, 닫은 실행의 세션이 다르면 창 이름과 함께 알린다 | 알림 한 줄이 생긴다 |
| B4 (#590 4번) | 앞 비평의 파일을 지우지 못하면 남은 codex 창을 닫지 않고 끝난다 | `QG/scripts/artifact_round.sh` 의 `open_folder` 가 창을 먼저 닫고 파일을 지운다 | 실패해도 창은 닫힌다 |
| B5 (#590 5번) | `wait` 가 볼 수 없는 폴더를 「실행이 없다」 로 읽는다 | `wait` 와 `start` 도 `close` 처럼 폴더를 볼 수 있는지 먼저 확인한다 | 사유가 `run_dir_unreadable` 로 바뀐다 |
| B6 (#590 5번) | 상태 파일 자리에 파이프가 있으면 끝없이 기다린다 | `_open_states` 가 보통 파일만 고른다 | 멈추지 않는다 |

#590 의 2번(없는 날짜가 든 결과로 합치기가 죽는 문제)은 테스트 파일을 #601 이 고치고 있어 PR 2 에서 고친다.

### C. git 이 실패한 까닭을 바르게 말하기 (#594)

`dubious ownership` 처럼 git 이 다른 까닭으로 거부해도 「레포가 아니다」 라고 하는 자리다. 고침은 모두 같다. 스스로 결론을 내지 않고 `git 이 이 폴더의 레포를 열지 못했다: <git 의 첫 줄>` 을 낸다. 종료 코드는 그대로 둔다.

| 번호 | 자리 |
|---|---|
| C1 | `SD/scripts/merged_pr_range.py` |
| C2 | `shared/worktree/seal-worktree.sh` |
| C3 | `shared/worktree/qg-worktree.sh` 의 `own-paths` · `memo-init` 과 트리 만들기, `QG/scripts/artifact_round.sh`, `shared/test-selection/resolve-baseline.sh`. `degraded_reason: not-a-repo` 는 두고 git 의 말을 stderr 에 낸다 |
| C4 | `shared/test-selection/compute-test-scope-candidates.sh`. 머리 설명의 종료 코드 1 도 같은 뜻으로 고친다 |
| C5 | `QG/scripts/e2e-state.sh` 의 `boot` |
| C6 | `QG/scripts/resolve-topic.sh`. `status: base-unresolved` 는 두고 `reason:` 에만 싣는다. 한 줄이어야 한다. `--seal` 이 있어도 커밋보다 레포를 먼저 확인한다 — 거부된 레포의 종료 코드는 `--seal` 이 없을 때와 같은 0 이다 |
| C7 (막는 지적 2) | `tools/release/merge_pr.py` 의 `check()`. git 이 커밋을 읽지 못한 것을 「들어 있지 않다」 로 읽지 않는다. `branch_tip.ancestor_answer` 로 가르고, 답이 없으면 읽지 못했다는 오류로 끝낸다. 그 판정에 맞게 git 을 `LC_ALL=C` 로 부른다 |

### D. 테스트 도구 (#594 · #377 · #513)

| 번호 | 고침 | 달라지는 것 |
|---|---|---|
| D1 (#594 작은 것 1) | `tools/suite/run-all.sh` 의 요약 줄이 일부만 돌았으면 파일 수 뒤에 ` · 일부` 를 붙인다. 줄 끝의 `실패 N · 건너뜀 N` 은 그대로다 | 요약 줄 |
| D2 (2) | `tools/suite/run_one.sh` 가 node 의 `not ok … # SKIP` 을 실패가 아니라 건너뜀으로 센다 | 집계 |
| D3 (3) | 같은 파일에서 건너뜀을 뽑는 명령이 실패하면 빈 결과로 넘기지 않고 실패로 끝낸다 | 숨던 실패가 보인다 |
| D4 (4 · 5) | 목록에 든 파일의 폴더를 읽지 못하는 경우와 건너뜀 파일을 쓰지 못하는 경우의 테스트를 더한다 | 없음 |
| D5 (6) | `test_agent_tools_lock_differential.sh` 가 PyYAML 이 없을 때 빠진 확인마다 `SKIP` 줄을 낸다. **PR 3 에서 한다** — 이 테스트가 확인하는 agent 의 도구 제한을 다른 세션이 풀 예정이라 테스트가 지워질 수 있다. 지워지면 이 항목은 풀리고, 남으면 고친다 | 이 PR 에서는 없음 |
| D6 (7) | `test_dispatch_profile_inline.sh` 가 zsh 가 없을 때 빠진 모양마다 `SKIP` 줄을 낸다 | 건너뜀 수 |
| D7 (8 · 9) | `test_suite_skipped.py` 의 node 확인을 따로 떼어 node 가 없으면 건너뛴다. `describe` 안의 건너뜀도 확인한다 | 건너뜀 수 |
| D8 (10) | `assert.sh` 의 `running` 에서 `ps` 가 막힌 갈래의 테스트를 더한다 | 없음 |
| D9 (#377) | `run-test-selection.sh` 의 unittest 확인이 폴더마다 120초를 넘으면 끊고, 시간 초과로 맡지 않았다고 알린다. 한도는 확인 프로세스 밖에서 재고, 확인이 끝나면 그 프로세스 그룹을 모두 끝낸다 — 불러온 파일이 띄운 자식도 같은 그룹에 있으면 끊긴다. 새 세션(`setsid`)으로 떨어져 나간 자식은 남는다 | 멈추던 실행이 끝난다 |
| D10 (#377) | 같은 스크립트가 같은 경로를 두 번 받으면 하나로 줄인다 | 거절되던 파일이 돈다 |
| D11 (#513) | 셸 테스트를 하나만 돌릴 때도 사용자의 설정 폴더가 섞이지 않게, `assert.sh` 가 `CLAUDE_CONFIG_DIR` 이 비어 있으면 빈 임시 폴더로 정한다. 테스트가 둔 종료 처리(`trap`)를 덮지 않는다 | 없음 |

D4 와 D7 은 항목 둘씩이다.

### E. 클라우드에 맡긴 테스트의 결과 확인 (#594 둘째 댓글)

`SD/references/merge-cloud.md` 의 목록 명령이 잘린 결과나 섞인 결과를 받아들이는 문제다.

| 번호 | 고침 |
|---|---|
| E1 (1 · 6번) | `SUITE` 줄이 하나 있고, 그 줄의 실패 · 건너뜀 수가 `FAILED` · `SKIPPED` 줄 수와 같은지 확인한다. 다르면 받지 못한 결과로 본다 |
| E2 (5번) | `LIST` 줄이 정확히 하나인지 확인한다. `cloud-build` skill 쪽 명령은 #603 머지 뒤에 고친다 |
| E3 (2번) | 대조가 「전부 돌렸다」 고 해도 이 길에서는 두 사본 모두 목록만 돌았다는 것을 적는다 |
| E4 (3 · 4번) | `cloud-build` skill 의 체크섬 명령을 뽑아 돌리는 테스트와, `merge-order.md` 가 `merge-cloud.md` 를 가리키는지 보는 테스트를 더한다 |
| E5 (8 · 9번) | 시험 자료가 정렬 차이와 표준 오류의 섞임을 실제로 가르게 바꾼다. 쓰기 실패는 권한 대신 폴더를 둬서 만든다. root 로 돌아도 같다 |

E1 · E4 · E5 는 항목 둘씩이다.

### F. 의도 기록 싣기 (#488)

| 번호 | 고침 | 달라지는 것 |
|---|---|---|
| F1 (1 · 4번) | `SD/scripts/record_source.py` 의 `with_note` 가 읽는 법 줄과 첫 칸 사이에 빈 줄이 있어도 줄을 또 넣지 않는다. 절이 없을 때의 거절을 함수 앞으로 옮긴다 | 줄이 두 번 들어가지 않는다 |
| F2 (3번) | 인자가 틀렸을 때도 `[record_source] …` 한 줄로 알린다. 종료 코드 2 는 그대로다 | 오류 글 |
| F3 (50번) | 두 자리를 확인했을 때 거절 사유에 실제로 본 경로를 싣는다 | 오류 글 |
| F4 (51 · 52번) | git 이 아닌 폴더에서, 기록이 의도 폴더에 없고 작업 폴더에만 있을 때 `check` 는 실을 수 있다고 하는데 끝맺음은 찾지 못한다. 먼저 끝맺음까지 돌려 재현한다. 끝에서 멈추는 값이면 `check` 도 거절하고, 의도 폴더로 옮기라고 알린다. 재현되지 않으면 고치지 않고 그 결과를 이슈에 적는다 | 늦게 멈추던 것이 처음에 멈춘다 |
| F5 (12 · 13 · 49 · 53번) | `test_record_source.py`: 거절마다 기대하는 사유를 짝짓는다. 바뀌지 않으면 쓰지 않는 것과 고친 기록을 다시 싣는 것을 확인한다. 링크 거절은 첫머리 글로도 통과하지 않게 끝 사유로 확인한다 | 없음 |
| F6 (17번) | `test_intent_sync_wrap.sh` 가 파일 전체가 아니라 해당 절만 본다 | 없음 |
| F7 (20 · 56번) | `test_intent_sync_blocks.sh`: 끊긴 링크를 확인하고, 날짜는 블록이 낸 줄에서 읽는다 | 없음 |
| F8 (47 · 57 · 58번) | `test_request_framing_entry.sh`: 커밋이 막혔을 때 `COMMITTED` 가 없는지 확인하고, 겹친 B8 을 지우고, 레포를 나눠 쓴다 | 없음 |
| F9 (35번) | `test_framing_raw_source.sh`: 비밀값을 가리라는 절을 지운 사본에서 확인이 실패하는지 본다 | 없음 |
| F10 (28 · 29번) | 문서 리뷰 프로필 둘: 첫 칸이 의도 기록이면 읽는 법을 따른다는 것과, `[답 없음]` 은 정해지지 않은 것이라는 말을 더한다 | 리뷰어가 읽는 글 |

### G. 나머지

| 번호 | 이슈 | 고침 |
|---|---|---|
| G1 | #555 1 · 4 · 5번 | `test_epic_briefing_wiring.sh`: 가리키는 절이 있는지, skill 이 쓰는 경로 꼴이 맞는지 보고, 검사 목록을 읽지 못하면 실패로 센다 |
| G2 | #555 3번 | `test_walk_table.py`: 「방향 확인」 의 작업 방식 칸을 확인한다 |
| G3 | #578 | `test_control_plane.sh`: 내용만 보는 `show` 셋의 바깥 한도를 10초에서 60초로 늘린다. 시간은 따로 재는 8초 확인이 그대로 본다 |
| G4 | #519 | `test_spec_review_commit_fence.sh`: 링크를 거친 경로로 설계문서를 넘기는 경우를 더한다 |
| G5 | #377 | `publish-comment.sh` 가 댓글을 한 쪽에 100개씩 읽는다. 가짜 `gh` 가 두 쪽을 내는 테스트를 더한다. 항목 둘이다 |
| G6 | #377 | `2026-11-24-conductor-qg-review-edges-design.md` 의 §3 까닭 7 과 §4 R7c 글을 지금 동작에 맞춘다. 항목 둘이다 |
| G7 | #480 | `2026-12-15-branch-safe-handoff` 의 설계와 계획에서 옛 동작을 적은 문장을 바로잡는다. 항목 둘이다 |
| G8 | #487 | 픽스처 둘의 `interview-state` 를 `context-state` 로 바꾼다. 옛 이름을 읽는지는 `test_control_plane.py` 등이 따로 확인한다 |
| G9 | #513 | 사용자 설정 파일을 열 수 없을 때의 테스트를 `test_repo_defaults.py` 에 더한다 |
| G10 | #513 | `workspace-convention.md`: 지워진 worktree 에는 `--repo` 를 줘야 하는 까닭과, 오류 난 레포의 `path` 가 받은 경로 그대로라는 것을 적는다. 항목 둘이다 |
| G11 | #513 | `workspace.py` 의 `disown` 설명을 문단으로 나눈다 |
| G12 | #513 | `test_model_routing_docs.py` 의 늘 통과하는 대조 셋을 지운다 |

## 지우는 테스트

이 설계를 승인하면 아래 넷을 지우는 것도 승인한 것이다. 보안 확인은 섞여 있지 않다. 넷 모두 `docs/removed-tests.md` 에 한 줄씩 남긴다.

| 테스트 | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_model_routing_docs.py` `test_wrong_tier_is_caught` | 겹침 | 등급 글이 절 안에 있다 | 봤다. `test_present_once_in_block` 이 지킨다. 이 테스트는 스스로 글을 바꾼 뒤 바뀌었는지 보므로 늘 통과한다 | 아니다 |
| 같은 파일 `test_moved_out_of_block_is_caught` | 겹침 | 위와 같다 | 위와 같다 | 아니다 |
| 같은 파일 `test_spawn_line_positive_control` | 겹침 | 세션을 띄우는 명령의 꼴 | 봤다. `test_spawn_line` 이 지킨다 | 아니다 |
| `test_request_framing_entry.sh` B8 | 겹침 | `git add` 가 실패하면 커밋하지 않는다 | 봤다. `test_intent_sync_blocks.sh` 의 「기준: git add 실패」 가 종료 코드 · 사유 · HEAD 를 모두 본다 | 아니다 |

## 고치지 않는 것이 낫다고 보는 항목

이슈에 있지만 빼자고 권하는 것이다. 설계를 승인할 때 하나씩 되돌릴 수 있다.

| 항목 | 까닭 |
|---|---|
| #488 의 2 · 33번: `record_source.py` 의 닿지 않는 갈래에 테스트 더하기 | 무작위 글 2만 개로도 닿지 않았다. 확인하려면 우리 함수를 가짜로 바꿔야 하는데 테스트 규칙이 금한다. 문법이 바뀌었을 때 틀린 줄 번호를 막아 주므로 코드는 둔다 |
| #488 의 41번: grilling 의 판을 실행할 때 견주기 | 판을 견주던 것은 사용자 승인으로 PR #453 에서 걷었다. 넣으면 그 결정을 뒤집는다 |
| #377 의 「고른 16진수」: 바꿔 쓴 말까지 잡기 | 안내 글의 낱말을 더 많이 확인하는 일이라 테스트 규칙과 어긋난다 |
| #377 의 탐침 구조 바꾸기 셋(import 번짐 · 위조한 결과 · setup 실행) | 파일마다 프로세스를 띄워 느려진다. 이슈도 다시 짜지 않는다고 적었다. 실제로 멈추는 문제는 D9 가 고친다 |

#267 의 12번과 #487 의 옛 이름 읽기는 사용자가 2026-12-25 에 그대로 두기로 정한 것이라 여기서 다시 묻지 않는다.

## 범위 밖에서 찾은 것

- `QG/scripts/synthesize_findings.py` 의 읽기에도 #590 의 2번과 같은 빈틈이 있다. 코드 리뷰에서도 없는 날짜 하나로 합치기가 죽을 수 있다. 돌려 보지는 않았다. 이슈에 없어 넣지 않는다.
- git 의 실패를 「아니다」 로 읽는 자리가 `qg_review_state.py` 와 `merged_pr_range.py` 의 다른 함수에도 있다. 이슈에 없어 넣지 않는다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| Lookout 의 저장소와 수집기 | A1 – A4 | 표시할 값은 잡는다. 화면의 모양은 못 잡는다 | `lookout_store.test.mjs` · `test_lookout_collect.py` · `test_lookout_github.py` |
| `codex_review.py` 의 명령줄 | B2 · B3 · B5 · B6 의 판결 줄과 종료 코드 | 가짜 `hc` 로 돈다. 실제 codex 의 동작은 못 잡는다 | `shared/tests/test_codex_review.py` |
| `qg-worktree.sh` · `artifact_round.sh` 의 명령줄 | B1 · B4 | 남은 폴더 · 출력 · 종료 코드를 잡는다. 실제 codex 창은 못 잡는다 | `test_qg_worktree_helper.sh` · `test_artifact_slots.sh` |
| C 의 스크립트 명령줄 | git 이 소유자가 다르다고 거부하면 git 의 말이 나온다 | `GIT_TEST_ASSUME_DIFFERENT_OWNER=1` 로 만든다. 실제로 소유자가 다른 폴더는 못 잡는다 | 스크립트마다 지금 있는 테스트 |
| `merge_pr.py` | 읽지 못한 커밋이 「들어 있지 않다」 로 나오지 않는다 | 옛 git 을 본뜬 가짜 git 으로 돈다 | `tools/release/test_merge_failures.py` |
| 전체 테스트 실행기 | D1 – D4 · D7 의 `SUITE` · `FAILED` · `SKIPPED` 줄 | 실제 node 로 돈다. node 가 없으면 건너뛴다 | `tools/suite/test_suite_*.py` |
| `run-test-selection.sh` | D9 · D10 | 짧은 한도로 돌려 끊기는 것을 본다 | `test_run_test_selection.sh` |
| `assert.sh` | D8 · D11 | 헬퍼를 쓰지 않는 셸 테스트는 못 잡는다 | `test_assert_behavior.sh` |
| `merge-cloud.md` 의 명령 블록 | 수가 다른 결과와 `LIST` 가 둘인 결과를 거절한다 | 블록을 뽑아 돌린다. 모델이 따르는지는 못 잡는다 | `test_merge_prep.py` |
| `record_source.py` 의 명령줄 | F1 – F5 | 종료 코드 · 판결 줄 · 만든 파일 | `test_record_source.py` |
| `publish-comment.sh` | 둘째 쪽에 같은 글이 있으면 다시 올리지 않는다 | 가짜 `gh` 로 돈다 | `test_publish_comment_sink.sh` |

경로와 링크의 울타리를 지키는 확인(B1 · B6 · F5 의 거절 사유 · G4)과 비밀값 확인(F9)은 보안 갈래다. `docs/testing.md` 대로 변이와 양성 대조로 확인한다. 그 밖의 확인은 실패하는 것을 한 번 본다.

## Acceptance Criteria

- **AC1** — D5 를 뺀 A1 – G12 가 저마다 고쳐졌거나, F4 처럼 재현되지 않은 결과가 PR 본문에 적혀 있다. D5 는 PR 3 의 것이다.
- **AC2** — 「달라지는 것」 이 「없음」 인 항목은 테스트와 글만 바꾼다.
- **AC3** — C1 – C6 의 스크립트는 git 이 거부한 까닭을 보이고, 종료 코드와 판결 낱말은 C6 의 `--seal` 말고는 전과 같다.
- **AC4** — 전체 테스트에 새 실패가 없다.
- **AC5** — 머지 뒤 #519 · #555 · #578 을 닫고, 나머지 이슈에는 고친 항목의 번호와 PR 을 댓글로 남긴다.

## 만드는 사람에게 맡기는 것

- 커밋 안의 차례와 테스트 준비물을 나눠 쓰는 방법.
- 오류 글의 낱말. 확인한 사실만 말하면 된다.
- 머지하기 전에 다시 겹침을 본다. 그사이 다른 브랜치가 같은 파일을 고쳤으면 그 항목만 뒤 PR 로 옮긴다.
- 판은 머지 명령이 올린다. spec-distill 과 quality-gates 모두 `patch` 다.
