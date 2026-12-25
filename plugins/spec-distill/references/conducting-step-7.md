### 7. 끝
- 읽을 것: `<SD>/references/conductor-state-branch.md`(상태 브랜치를 지울 때) · `<SD>/references/deferrals.md`(옛 형식 로드맵을 끝낼 때)
- 남기는 것: 마지막 로드맵 수정 PR 본문 `## 지휘 기록` · 기계 상태(정리하되 `## 에픽 PR` 과 `## PR`(PR 캐시)은 남긴다).
- 기본값: 모든 에픽이 머지되면 끝에서 끝 확인 — 기본 경로(컨텍스트 쌓기 → 로드맵 잡기(분해) → 에픽 설계 → spec-review → 계획 · 구현 대조 → 작업 목록 · 상태줄)와 설계 흐름이 아닌 에픽의 경로를 실제 명령으로 걷는다. 표지를 풀기 전에 내가 띄운 살아 있는 터미널이 0 인지 본다. 표지를 풀기 전에 `python3 "<SD>"/scripts/conductor_branch.py delete --roadmap <로드맵> --session <세션>` 이 낸 수와 수를 센 끝을 사용자에게 보이고 확인받은 뒤 `--confirmed <수를 센 끝>` 을 붙여 상태 브랜치를 지운다(`conductor-state-branch.md`).
- 판단: 옛 형식 로드맵이면 상태 브랜치를 지우고 표지를 풀기 전에 `<SD>/references/deferrals.md` 의 「끝내기 관문」 을 따르고, 관문이 0 을 내지 않으면 로드맵을 끝내지 않는다. `layout: team` 이면 넘김이 모두 처리됐는지 `python3 "<SD>"/scripts/control_plane.py show <로드맵> <에픽>` 의 열린 넘김으로 확인한다. 쌓인 기록이 남았으면 기록만 담은 로드맵 수정 PR 로 싣고 실은 줄은 `<SD>/references/conducting-step-6.md` 처럼 뺀다 — 절이 `qg 리뷰` 인 줄도 이 PR 에 싣고 뺀다(걸음 6 은 그 줄을 두지만 여기서는 남기지 않는다). 절이 `사용자 말` 인 줄은 `<SD>/references/user-words.md` 의 「올리고 빼기」 대로 `post` 한 파일을 이 PR 에 싣고, 머지된 뒤 표지를 풀기 전에 `drop` 으로 뺀다. 절이 `unconfirmed_before` 인 줄은 걸음 6 처럼 싣지 않고 로드맵 머리로 옮긴다. `ledger pending` 은 절 칸을 보이지 않으니 글 칸 첫머리의 자리 글자(`premerge-pr<번호>` · `recheck-pr<번호>` · `asked`, 옛 줄의 `merged-pr<번호>`, `사용자 말` 은 `U-`)로 가린다. 쓴 자원을 `ledger resources` · `ledger orphans` 로 보고, 두 명령에 나오지 않는 스위트 대조 사본(`## 자원` 에 적히지 않은 것)은 `ledger suite-lock` 이 비어 있다고 할 때 `git worktree list` 에서 이 로드맵의 `merge-check/run-*` 로 찾아 정리한 뒤 표지를 푼다(`ledger release`).
- team 형식 로드맵이면 `<SD>/references/conducting-team.md` 를 따른다.
- 부를 skill: 없음.
- 기록: 끝에서 끝으로 걸어 본 결과 → 마지막 로드맵 수정 PR 본문 `## 지휘 기록`.
- 기계 상태: `## 에픽 PR` 과 `## PR`(PR 캐시)은 남기고 나머지를 비운다(남은 자원 · agent · 쌓인 기록이 없을 때) — 에픽 PR 번호 기록은 다시 만들 수 없고, 상태 계산은 그 번호의 PR 캐시 줄로 머지를 판정한다. 캐시를 비우면 읽기만 하는 상태 보기에서 머지된 에픽이 머지되지 않은 것으로 보인다.
