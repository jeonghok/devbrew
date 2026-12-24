# PR Process

## PR Body Template

```markdown
## Summary
- [1–3 bullet으로 변경사항 설명]

## Test Plan
- [ ] [검증 단계]
- [ ] [엣지 케이스 테스트]
```

## Creating a PR

1. 브랜치가 base 브랜치와 동기화되어 있는지 확인
2. upstream tracking으로 push: `git push -u origin <branch-name>`
3. PR 생성:

```bash
gh pr create --title "<type>: <description>" --body "$(cat <<'EOF'
## Summary
- <무엇이 왜 바뀌었는지>

## Test Plan
- [ ] <검증 단계>

Generated with [Claude Code](https://claude.com/claude-code)
EOF
)"
```

## PR Title

- 70자 미만
- Conventional Commits prefix 사용: `feat:`, `fix:`, `refactor:` 등
- 명령형 동사: "add" — "added" 아님

## Merge Strategy

전체 테스트를 시작하기 전과 머지하기 전에 `merge-order` 브랜치의 순서 목록을 본다. 보는 법 · 앞지르기 · 머지 뒤 확인은 [`merge-order.md`](../../plugins/spec-distill/references/merge-order.md) 에 있다.

Default: **merge commit**

| Strategy | When to use |
|----------|------------|
| **Squash merge** | 브랜치에 WIP/지저분한 commit 다수, base에 깨끗한 단일 commit 원할 때 |
| **Merge commit** | 모든 commit이 깔끔하고 의미 있을 때, 전체 history 보존 원할 때 |
| **Rebase** | linear history 원할 때, 모든 commit이 잘 형성되어 있을 때 |

### 설치본이 바뀌는 PR

플러그인의 설치본이 바뀌는 PR 은 로드맵 PR 도 아래 순서로 머지한다. 설치본이 바뀌지 않는 PR(문서 · 로드맵)은 이 명령이 필요 없다.

1. 브랜치에서는 `plugins/<X>/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
2. PR 브랜치에서 `python3 tools/release/merge_pr.py --sync` 를 돌린다. main 을 합치고 CHANGELOG 와 판 줄을 맞춘다. 커밋이 생겼으면 올린다(push). 거절되면 덮어쓰지 않고 멈춘다.
3. 올린 그 커밋으로 전체 테스트를 돌린다. 앞서 새 실패 없이 끝난 전체 테스트가 있으면 [`merge-order.md`](../../plugins/spec-distill/references/merge-order.md) 의 「건너뛰기 기준」 으로 다시 돌릴지 정한다.
4. `python3 tools/release/merge_pr.py <PR> --bump <X>=<major|minor|patch>` 로 머지한다. 바뀐 플러그인마다 `--bump` 를 하나씩 준다.

| 멈춘 이유 | 할 일 |
|---|---|
| main 이 앞서 있다 | 2 부터 다시 한다. 전체 테스트를 다시 돌릴지는 3 의 기준으로 정한다 |
| `--sync` 가 충돌한 파일을 댄다 | `git merge origin/main` 으로 손으로 풀어 커밋한 뒤 2 부터 |
| `--bump` 가 모자라거나 남는다 | 알린 플러그인과 파일을 보고 `--bump` 를 고친다 |
| CHANGELOG 맨 위에 이 PR 의 절이 없거나, 비었거나, main 에 남은 그대로다 | 바뀐 것을 `## [Unreleased]` 에 적어 커밋한 뒤 2 부터 |
| 머지가 거절됐다 | 판을 적은 커밋은 PR 에 남아 있다. 이유를 풀고 4 를 다시 부른다. main 이 바뀌었거나, 내용(판 줄 · CHANGELOG 제목 말고)이 바뀌었으면 2 부터 |
| 원격 끝을 읽지 못했거나 다른 커밋이다 | 알린 두 커밋을 견줘 어느 쪽이 맞는지 정한 뒤 다시 부른다. 내용(판 줄 · CHANGELOG 제목 말고)이 바뀌었으면 2 부터 |
| 앞 부름이 강제로 끝나(SIGTERM) 다시 부르니 PR 의 끝 커밋이 다르다고 한다 | `git log origin/<브랜치>..HEAD` 에 `chore(release): <X> <판>` 커밋 하나만 있으면 `git reset --keep HEAD^` 로 되돌리고 4 를 다시 부른다 |
| 머지됐지만 다른 PR 이 끼어들었다 | main 에서 전체 테스트를 돌린다 |

GitHub 버튼으로 머지하면 `Unreleased` 가 main 에 남고, 새 판이 나갈 때까지 설치한 사람에게 닿지 않는다. 다음에 이 명령으로 머지하는 PR 이 그 플러그인을 알리지만, 머지를 멈추지는 않는다. main 의 CHANGELOG 맨 위에 `Unreleased` 가 남은 것을 알면 4 를 부를 때 그 플러그인도 `--bump` 로 준다. 알림을 보고 알았으면 그다음 PR 에서 준다.

## Review Checklist

리뷰 요청 전:

- [ ] 모든 테스트 로컬 통과
- [ ] 의도하지 않은 파일 변경 없음 (`git diff --stat`)
- [ ] 브랜치가 base 브랜치와 동기화됨
- [ ] commit 메시지가 컨벤션 따름 (`docs/git-workflow/commit-conventions.md`)
- [ ] PR 설명이 변경사항을 정확히 반영

## Server-Side Enforcement

> **이 플러그인의 hook은 client-side 검증만** — server-side enforcement는 GitHub Settings → Branches → Branch protection rules (또는 organization 단위 Repository rulesets)에서 별도 설정 필요. Hook이 우회되거나 다른 도구에서 push될 때 server-side만이 진정한 enforcement.

`main` (또는 보호 대상 브랜치) protection 권장 설정:

- **Require pull request reviews before merging** — 최소 1명 approval 필수
- **Require status checks to pass before merging** — CI 통과 강제 (예: `lint`, `test`, `build`)
- **Require linear history** (선택) — merge commit 금지 → squash 또는 rebase merge만 허용
- **Do not allow force pushes** — protected 브랜치 history 무결성 보장
- **Require signed commits** (선택) — GPG/SSH 서명 강제 (보안 critical 프로젝트)
- **Dismiss stale pull request approvals when new commits are pushed** — 새 commit이 들어오면 이전 approval 자동 무효화

설정 위치: GitHub repo → Settings → Branches → Add branch protection rule.
참조: [GitHub docs — About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

## Plugin Integration

- **commit-commands**: 간소화된 PR 생성을 위해 `/commit-push-pr` 사용
- **quality-gates** (설치 시): PR 을 연 뒤 `/quality-gates:quality-pipeline` 을 직접 실행하면 리뷰 · 차등 테스트 · 판정 뒤 그 PR 에 새 코멘트 하나(이해글 + 판정 줄)를 남긴다
