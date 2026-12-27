# Commit Conventions

이 프로젝트는 [Conventional Commits](https://www.conventionalcommits.org/)를 따른다.

## Format

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

## Rules

- **Subject line**: 설명은 한국어로 짧게 쓰고 마침표를 찍지 않는다. `type` 과 `scope` 는 영어다
- **Body**: 선택, *what*이 아니라 *why*를 설명, **72자에서 wrap**
- **Footer**: breaking change에는 `BREAKING CHANGE:`, AI 보조 commit에는 `Co-Authored-By:`

## Types

| Type | When to use | Example |
|------|------------|---------|
| `feat` | 새 기능 | `feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` |
| `fix` | 버그 수정 | `fix(qg): 빈 diff 에서 나는 오류를 고친다` |
| `docs` | 문서만 변경 | `docs(readme): 설치 방법을 적는다` |
| `style` | 포매팅, 로직 변경 없음 | `style: 줄 끝 공백을 지운다` |
| `refactor` | 코드 재구성, 동작 변경 없음 | `refactor(qg): 범위 계산을 한 함수로 모은다` |
| `perf` | 성능 개선 | `perf(shared): 설정 파일을 한 번만 읽는다` |
| `test` | 테스트 추가/수정 | `test(qg): 빈 diff 를 넣은 경우를 더한다` |
| `build` | 빌드 시스템·의존성 | `build: 개발용 파이썬 판을 올린다` |
| `ci` | CI 설정 | `ci: 테스트 단계를 더한다` |
| `chore` | 유지보수, 프로덕션 코드 변경 없음 | `chore: .gitignore 를 정리한다` |
| `revert` | 이전 commit 되돌림 | `revert: feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` |

## Scope

바꾸는 것의 이름을 쓴다.

- 플러그인: 플러그인 이름. 예: `feat(spec-distill): ...` · `fix(quality-gates): ...`(줄여서 `qg` 도 쓴다)
- 문서: 문서 종류. 예: `docs(spec): ...` · `docs(plan): ...` · `docs(roadmap): ...`
- 함께 쓰는 코드와 도구: 폴더 이름. 예: `refactor(shared): ...` · `feat(tools): ...`

둘에 걸치면 쉼표로 잇는다(`fix(spec-distill,qg): ...`). 하나로 좁혀지지 않으면 생략할 수 있다(`chore: ...`).

## Breaking Changes

타입/scope 뒤에 `!`를 붙여 breaking change 표시:

```
feat(qg)!: 결과 파일의 형식을 바꾼다

BREAKING CHANGE: 결과 파일이 객체 하나가 아니라 목록이다
```

## SemVer Mapping

[Conventional Commits v1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)은 commit type을 [SemVer](https://semver.org/)에 직접 매핑:

| Commit | SemVer bump | 예시 |
|--------|-------------|------|
| `fix:` | PATCH | `1.2.3` → `1.2.4` |
| `feat:` | MINOR | `1.2.3` → `1.3.0` |
| `BREAKING CHANGE:` (any type) | MAJOR | `1.2.3` → `2.0.0` |

이 레포는 자동 릴리스 도구를 쓰지 않는다 — 판은 [CLAUDE.md](../../CLAUDE.md) 의 판 올림 규칙대로 머지 명령(`tools/release/merge_pr.py`)이 main 의 판에서 한 칸 올려 적는다. 브랜치에서는 판을 고치지 않는다. 위 표는 올릴 자리(`--bump`)를 정할 때 본다.

## AI-Assisted Commits

Claude가 commit 작성을 보조하거나 직접 작성하면 footer 추가:

```
Co-Authored-By: Claude <noreply@anthropic.com>
```

## Issue References

Conventional Commits v1.0.0 footer pattern으로 issue를 link:

```
fix(qg): 빈 diff 에서 나는 오류를 고친다

Closes: #123
Refs: #98
```

- `Closes: #N` — GitHub이 PR merge 시 issue #N 자동 close
- `Refs: #N` — 관련 issue 참조, close하지 않음 (CC footer 규약 — GitHub 자동 처리 없음, 단순 hyperlink만)

## Good Examples

| Message | Why it's good |
|---------|--------------|
| `feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` | type 명확, 플러그인 scope, 설명적 |
| `fix(qg): 같은 지적이 두 번 나오면 한 번만 센다` | 시나리오 설명 |
| `refactor(shared): 설정 읽기를 별도 모듈로 옮긴다` | 무엇이 바뀌었는지 구체적 |

## Bad Examples

| Message | Problem | Fix |
|---------|---------|-----|
| `범위 계산 정리` | type · scope 없음, 모호 | `refactor(qg): 범위 계산을 한 함수로 모은다` |
| `fix: 오류 수정` | scope 없음, 무슨 오류인지 없음 | `fix(qg): 빈 diff 에서 나는 오류를 고친다` |
| `FEAT(tools): 압축 시험 도구를 더한다` | type 대문자 | `feat(tools): 압축 시험 도구를 더한다` |
| `docs(readme): 설치 방법을 적는다.` | 마침표 | `docs(readme): 설치 방법을 적는다` |
