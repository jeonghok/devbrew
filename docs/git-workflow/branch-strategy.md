# Branch Strategy: GitHub Flow

## Model

- `main`은 production 브랜치 — 항상 deployable
- 모든 작업은 단명 브랜치(접두는 아래 `Branch Naming Pattern`)에서
- `develop`, `release`, `staging` 브랜치 없음

## Branch Naming Pattern

```regex
^(feature|fix|docs|chore)/[a-z0-9][a-z0-9.-]*$|^conductor/[a-z0-9][a-z0-9.-]*$
```

소문자 + 숫자 + 하이픈 + dot만 허용 (예: `feature/v1.2-fix`). URL-friendly + case-insensitive 파일시스템 충돌 방지 (예: macOS는 `feature/Foo`와 `feature/foo`를 같은 브랜치로 본다). 둘째 갈래 `conductor/…` 는 리더 상태 브랜치만 쓴다(아래 `Conductor State Branch`).

## Branch Prefixes

| Prefix | Use | Example |
|--------|-----|---------|
| `feature/<name>` | 새 기능 또는 enhancement | `feature/user-auth` |
| `fix/<name>` | 버그 수정 | `fix/login-redirect` |
| `docs/<name>` | 문서만 바꾸는 일 | `docs/branch-rules` |
| `chore/<name>` | 설정 · 잡일 | `chore/ci-cache` |
| `conductor/<로드맵 이름>` | 리더 상태 브랜치 — 사람이 만들지 않는다 | `conductor/2026-11-14-roadmap-name` |

- 설명에는 **kebab-case** 사용
- 간결하게: 2–4 단어
- 전체 50자 이하

## Conductor State Branch

- 코드가 없다 — 로드맵의 현황과 리더가 쓰는 자리만 담는다
- PR 로 머지하지 않는다
- 스크립트만 쓴다 — 손으로 커밋하지 않는다
- 이 브랜치로 체크아웃하지 않는다
- 위 「2–4 단어 · 50자 이하」 를 받지 않는다 — 이름이 로드맵 폴더에서 나온다
- 로드맵이 끝나면 지운다
- rebase 와 force-push 를 하지 않는다

## Branch Lifecycle

### Creating a branch

항상 최신 `main`에서 시작:

```bash
git checkout main
git pull origin main
git checkout -b feature/<name>
```

### Continuing work on an existing branch

작업 재개 전 main과 동기화:

```bash
git checkout feature/<name>
git fetch origin
git merge origin/main
```

### After PR merge

- 브랜치 삭제: `git branch -d feature/<name>`
- 또는 유지하고 main을 merge해 후속 작업

### Working in a worktree

브랜치를 전환하지 않고 별도 폴더에서 작업하려면 레포 맨 위에서 최신 `main` 의 worktree 를 만든다.

```bash
git fetch origin
git worktree add -b <접두>/<이름> .claude/worktrees/<이름> origin/main
cd .claude/worktrees/<이름>
# ... 작업 ...
cd ../../..   # 레포 맨 위로
git worktree remove .claude/worktrees/<이름>
```

첫 push 는 `git push -u origin <접두>/<이름>` 으로 한다(origin 기준 브랜치를 따라가므로 -u 가 필요하다).

이름은 위 `Branch Naming Pattern` 과 같은 규칙을 따른다.

## Rules for Claude

- **변경 작업(파일 편집 · 커밋)을 시작하기 전** 현재 브랜치 확인: `git branch --show-current` — 읽기만 하는 작업에는 확인하지 않는다
- **NEVER** `main`에 직접 commit
- **ALWAYS** 브랜치 이름은 위 `Branch Naming Pattern` 의 접두 중 하나로 시작(`conductor/` 는 스크립트만 쓴다 — 작업 브랜치에 쓰지 않는다)
- "X 작업 시작해" 요청 시 — 먼저 적절히 명명된 브랜치 생성
- `main`에 있고 변경하려 할 때 — STOP, 브랜치를 먼저 만들거나 worktree 를 만든다(위 `Working in a worktree`)
- 기존 feature 브랜치로 전환 시 — main에서 sync 필요한지 확인
- **ALWAYS** 기존 feature 브랜치는 `git merge origin/main`으로 sync, `git rebase`는 절대 안 됨. rebase는 commit SHA를 rewrite — push된 브랜치에 unsafe.
