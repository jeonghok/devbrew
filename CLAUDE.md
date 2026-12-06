# CLAUDE.md

devbrew는 Claude Code를 위한 플러그인 마켓플레이스입니다.

## Git Workflow

GitHub Flow. `main`에서 분기, PR로 merge back. 상세는 `docs/git-workflow/`.

- Branch: `main`에서 `feature/*` · `fix/*`(문서만이면 `docs/*`, 설정 · 잡일이면 `chore/*`). kebab-case, 2–4 단어.
- Commit: Conventional Commits (`<type>(<scope>): <description>`)
- 언어: 커밋 메시지의 설명과 PR 본문은 한국어로 쓴다. `type`·`scope` 는 영어다(예: `fix(qg): 범위 경고를 쉬운 말로`). 다른 레포는 그 레포의 규칙을 따른다.
- PR: merge commit, `docs/git-workflow/pr-process.md` 참고
- project-init 훅이 브랜치 이름 · 커밋 꼴을 확인해 알린다(막지 않는다)

## 플러그인

- 만들거나 고칠 때: [`docs/plugin-authoring.md`](docs/plugin-authoring.md)
- 테스트를 쓰거나 고치거나 지우기 전에: [`docs/testing.md`](docs/testing.md)
- 판 올림: `version` 을 적은 플러그인 X 는 설치본이 바뀌는 PR 마다 한 번 판을 올린다 — `plugins/<X>/` 아래 파일(`plugins/<X>/tests/` · `CHANGELOG.md` · `README.md` 제외)이나 X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꾸는 PR 이다. 설치본은 판 문자열로 갱신을 알아챈다. v1.0.0 이상이면 `CHANGELOG.md` 에 적는다.

## 글

- 레포 문서는 한국어로 쓴다. 영어는 식별자 · 고유명사 · 원문 인용 · 한국어 대응이 없는 기술 용어에만.
- 플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다.
