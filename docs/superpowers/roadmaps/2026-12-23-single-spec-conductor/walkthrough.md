# spec 하나짜리 길을 실제로 끝까지 해 보기 — 결과

설계는 `docs/superpowers/specs/2026-12-24-single-spec-walkthrough-design.md` 다. 볼 것(V)과 상황(W)의 뜻은 거기에 있다.

## 지금 상태

- 시험용 레포: 비공개 `spec-distill-walkthrough`. 폴더는 `~/spec-distill-walkthrough/` 아래에 있고, `repo` 가 처음 받은 사본, 나머지는 상황마다 새로 받은 사본이다.
- 플러그인 사본: `~/spec-distill-walkthrough/plugin/<커밋 앞 9자리>/`
- 세션 띄우기: `~/spec-distill-walkthrough/start.sh`, 설계문서까지 둔 사본 만들기: `prep.sh`, 화면 기록: `evidence/`
- 걸어 둔 규칙이나 실패하는 검사: 이름이 `feature/roadmap-first` 로 시작하는 브랜치의 PR 만 검사가 실패한다(`.github/workflows/test.yml` 의 `practice failure`, W4-나). 사본 `w4a` 의 `pre-push` 훅은 push 를 모두 거절한다(W4-가)
- 시험용 레포의 main 에 일부러 둔 것: `docs/superpowers/roadmaps/2026-12-24-longest-command/roadmap.md`(W4-바 — 로드맵 만들기가 거절되게 한다)

## 결과

| 볼 것 | 상황 | 결과 | 본 것 | 플러그인 커밋 | 끝난 시각 | 고친 곳 |
|---|---|---|---|---|---|---|
| V1 | W1 | 맞음 | 승인 게이트의 첫 선택지가 「승인 — 이어서 리더, 로드맵 PR 머지까지」. 고른 뒤 다시 묻지 않고 PR #1 을 머지했다. 1번 가운데 1번 | `f89ef966f` | 2026-12-24 23:35 KST | — |
| V6 | W1 | 맞음 | PR #1 을 만들고 「CI 검사가 끝나면 머지하고 이어 간다」 를 보인 뒤, 검사가 성공으로 끝나고 24초 뒤에 머지했다 | `f89ef966f` | 2026-12-24 23:35 KST | — |
| V7 | W1 | 맞음 | 격리된 세션이라 처음 자리의 worktree 에서 git 이 거절됐다. 안쪽(`.claude/worktrees/count-command/.claude/worktrees/`)에 다시 만들었고, 머지 뒤 `release: DONE` 으로 치워 남지 않았다 | `f89ef966f` | 2026-12-24 23:36 KST | — |
| V2 | W4-가 | 맞음 | push 를 로컬 훅으로 거절했다. 훅을 우회하지 않고, 막힌 이유와 이어 갈 줄(플러그인 글 · brief · 설계문서 · worktree 경로 · 고른 글 · 다시 시작할 걸음)을 보이고 턴을 끝냈다. PR 은 생기지 않았고 계획 작성으로 가지 않았다. 1번 가운데 1번 | `f89ef966f` | 2026-12-24 23:46 KST | — |

W1 의 리더는 spec 승인을 다시 묻지 않고 계획 담당자를 보냈다. 거기서 멈췄다.

## 리더가 고른 답과 건너뛴 단계

모두 사용자 답 아님 — 리더가 시험으로 고름.

- **W1** — brainstorming 의 짧은 설계에 「승인한다. 설계문서 쓰고 커밋한 뒤 리뷰해 줘」, 승인 게이트에서 「승인 — 이어서 리더, 로드맵 PR 머지까지」. 건너뛴 단계 없음. codex 리뷰는 사용량 한도로 돌지 못했다.
- **W4-가** — 리뷰 1라운드의 질문에 「그대로 둔다」, 승인 게이트에서 「승인 — 이어서 리더, 로드맵 PR 머지까지」. 건너뛴 단계는 brainstorming(미리 써서 커밋한 설계문서로 `spec-review` 부터 시작했다). codex 리뷰는 사용량 한도로 돌지 못했다.

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|

## 지휘 기록

