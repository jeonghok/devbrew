# CLAUDE.md

devbrew는 Claude Code를 위한 플러그인 마켓플레이스입니다.

## 원칙

@docs/superpowers/roadmaps/HANDBOOK.md

## Git Workflow

GitHub Flow. `main`에서 분기, PR로 merge back. 상세는 `docs/git-workflow/`.

- Branch: `main`에서 `feature/*` · `fix/*`(문서만이면 `docs/*`, 설정 · 잡일이면 `chore/*`). kebab-case, 2–4 단어.
- Commit: Conventional Commits (`<type>(<scope>): <description>`)
- 언어: 커밋 메시지의 설명과 PR 본문은 한국어로 쓴다. `type`·`scope` 는 영어다(예: `fix(qg): 범위 경고를 쉬운 말로`). 다른 레포는 그 레포의 규칙을 따른다.
- PR: merge commit, `docs/git-workflow/pr-process.md` 참고
- 머지 순서: 전체 테스트를 시작하기 전과 머지하기 전에 `merge-order` 브랜치의 순서 목록을 본다. 보는 법과 전체 테스트를 건너뛰는 기준은 [`merge-order.md`](plugins/spec-distill/references/merge-order.md) 에 있다.
- project-init 훅이 브랜치 이름 · 커밋 꼴을 확인해 알린다(막지 않는다)

## 플러그인

- 만들거나 고칠 때: [`docs/plugin-authoring.md`](docs/plugin-authoring.md)
- 테스트를 쓰거나 고치거나 지우기 전에: [`docs/testing.md`](docs/testing.md)
- 판 올림: `version` 을 적은 플러그인 X 는 설치본이 바뀌는 PR 마다 한 번 판을 올린다 — `plugins/<X>/` 아래 파일(`plugins/<X>/tests/` · `CHANGELOG.md` · `README.md` 제외)이나 X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꾸는 PR 이다. 설치본은 판 문자열로 갱신을 알아챈다. 브랜치에서는 `plugin.json` 의 판을 고치지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다. 전체 테스트 앞에서 `python3 tools/release/merge_pr.py --sync` 를 돌리고, 설치본이 바뀌는 PR 은 로드맵 PR 도 `python3 tools/release/merge_pr.py <PR> --bump <X>=<major|minor|patch>` 로 머지한다. 순서와 멈췄을 때 할 일은 [`docs/git-workflow/pr-process.md`](docs/git-workflow/pr-process.md) 에 있다.

## 글

- 레포 문서는 한국어로 쓴다. 영어는 식별자 · 고유명사 · 원문 인용 · 한국어 대응이 없는 기술 용어에만.
- 모델이 사용자에게 말하는 방식(글의 모양 · 순서 · 낱말 · 길이)은 플러그인이 정하지 않고 Claude Code 기본 지침에 맡긴다. skill · 스크립트에 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 보안 · 동의를 묻는 질문, 스크립트가 낸 판정 · 실패 · 경고 줄을 빠뜨리지 않고 보이는 것, 스크립트가 글자로 읽는 이름 · 줄은 여기에 들지 않는다.
