# 지도와 정한 것

- 전체 지도는 `docs/north-star/map.md`, 모듈 안쪽은 `docs/north-star/modules/<id>.md` 에 있다.
- 모듈, 모듈 사이의 연결, 모듈의 기술 스택이나 폴더를 바꾸면 같은 PR 에서 `map.md` 도 고친다. 그림을 다시 그릴 수 있으면 목록과 그림을 함께 고친다. 없으면 목록만 고치고 그림 줄을 뺀다.
- 로드맵이나 설계가 모듈을 짚으면 이 폴더의 `<id>.md`(그 모듈의 계약)를 연다. 계약은 그 모듈의 파일을 읽을 때만 실려서, 설계만 이야기하는 동안에는 빠진다. 계약이 없는 모듈도 있다.

## 바꾸기 전에 묻는 것

아래 결정은 되돌리기 어렵다. 바꾸려면 이유와 제안, 먼저 떠올린 것, 방향이 다른 후보 하나 이상을 함께 보이고 답을 받는다. 아직 안 정한 것을 정할 때와 다른 문서를 가리키기만 한 결정도 같다. 답을 기다리는 동안 상관없는 일은 계속한다.

- **플러그인은 하나씩 따로 설치되고, 함께 쓰는 파일은 `shared/` 의 정본을 상대 심볼릭 링크로 싣는다.**
  - 까닭: 설치본에는 `plugins/<이름>/` 만 들어가 실행 중에 `shared/` 를 읽을 수 없다. 링크는 설치할 때 실제 내용으로 풀리고, 정본과 내용이 갈라질 수 없다.
  - 뺀 후보: `shared/` 를 직접 읽기(설치본에서 닿지 않는다), 한 플러그인의 파일을 정본으로 삼기(다른 플러그인이 그 플러그인에 매인다), 모두 사본으로 두고 같은지 검사하기(링크를 못 쓰는 파일에만 남겼다).
  - 전제: 마켓플레이스를 git 으로 받는다. agent 정의는 링크로 두면 불리지 않아 사본으로 둔다.
  - 기록: `shared/README.md`, `docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md` 의 2.2 · 6 · 16.1.
- **결과를 만든 쪽이 자기 결과를 판정하지 않는다. 리뷰 · 조사 agent 는 `tools:` 에 읽는 도구만 적는다.**
  - 까닭: 리뷰어가 고칠 수 있으면 자기가 고친 것을 자기가 통과시킨다.
  - 뺀 후보: 막을 도구만 적기. 나중에 새로 생기는 도구를 막지 못한다.
  - 기록: `plugins/quality-gates/README.md`, `docs/plugin-authoring.md`.
- **agent 정의에 `model` 을 적지 않고, 띄우는 자리가 등급으로 고른다.** 판정에 들어가는 agent 는 센 등급 아래로 내리지 않는다.
  - 까닭: 정의에 적으면 사용자가 고른 모델 설정을 덮는다.
  - 기록: `docs/plugin-authoring.md`, `docs/superpowers/specs/2026-09-06-agent-model-unpin-design.md`.
- **devbrew 전체에 herdr 가 필수다. herdr 가 없을 때 하위 agent 로 잇는 대체 경로는 걷어 낸다.**
  - 지금: 아직 만들지 않았다. 코드는 herdr-core 가 없으면 하위 agent 로 잇거나 그 부분을 건너뛴다. 코드가 다르다는 이유로 이 결정을 고치지 않고, 대체 경로를 새로 만들거나 늘리지 않는다.
  - 기록: 사용자가 2026-12 초에 정했고 2026-12-24 에 다시 확인했다. 지금의 동작은 `plugins/spec-distill/dependencies.md`, `plugins/quality-gates/dependencies.md` 에 있다.

## 정한 것

바꾸면 이유를 알린다.

- 기대는 도구나 플러그인이 없을 때 무엇을 멈추고 무엇을 잇는지는 `plugins/<이름>/dependencies.md` 에 적는다. 건너뛴 것과 확인하지 못한 것은 통과로 적지 않는다.
- 작업 흐름 · 판 올림 · 글 규칙은 `CLAUDE.md`, 플러그인의 꼴은 `docs/plugin-authoring.md`, 테스트는 `docs/testing.md` 를 따른다.

## 뼈대

원본은 `map.md` 이고, 여기와 다르면 `map.md` 를 따른다. 위의 두 절에 있는 결정은 지도나 코드가 다르다는 이유로 고치지 않는다.

- 플러그인 넷: spec-distill, quality-gates, cloud-build, north-star. 함께 쓰는 파일은 `shared/`, 레포를 개발하는 도구는 `tools/`.
- 글(skill · agent · reference)이 흐름을 정하고 Python 3 · Bash 스크립트가 재고 막는다. Lookout 화면만 JavaScript 다.
