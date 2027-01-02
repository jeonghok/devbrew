# devbrew — 지도

Claude Code 플러그인 마켓플레이스다. 플러그인 넷을 따로 설치할 수 있고, 여럿이 쓰는 코드는 정본 한 벌을 함께 싣는다.

![devbrew 의 구조](diagrams/map.svg)

## 구조

```mermaid
flowchart TB
  classDef planned stroke-dasharray: 8 4
  classDef open stroke-dasharray: 2 3
  spec_distill["spec-distill"]
  quality_gates["quality-gates"]
  cloud_build["cloud-build"]
  north_star["north-star"]
  shared["공유 정본"]
  tools["개발 도구"]
  north_star -->|"첫 기능을 넘긴다"| spec_distill
  spec_distill -->|"코드 리뷰를 맡긴다"| quality_gates
  spec_distill -->|"전체 테스트를 맡긴다"| cloud_build
  cloud_build -->|"클라우드에 시킬 말을 읽는다"| tools
  tools -->|"gh 모듈을 가져다 쓴다"| spec_distill
  tools -->|"처분 모듈을 가져다 쓴다"| shared
  north_star -->|"링크로 싣는다"| shared
  spec_distill -->|"링크로 싣는다"| shared
  quality_gates -->|"링크로 싣는다"| shared
```

## 모듈

- **spec-distill** · spec_distill · 있음 · Python, Bash, JavaScript · plugins/spec-distill/ — 흐릿한 요청을 brief 와 설계로 다듬고, 로드맵의 에픽을 머지까지 지휘한다. 현황 화면 Lookout(herdr/lookout/)도 여기에 있다
- **quality-gates** · quality_gates · 있음 · Python, Bash · plugins/quality-gates/ — 바뀐 코드를 리뷰하고 영향받는 테스트를 돌려 판정 하나를 낸다. 문서 비평도 한다
- **cloud-build** · cloud_build · 있음 · — · plugins/cloud-build/ — 테스트를 전체든 일부든 클라우드 Claude 세션에 맡기고 실패와 건너뜀을 받아 온다. 스크립트 없이 skill 글 하나로 돈다
- **north-star** · north_star · 있음 · Python · plugins/north-star/ — 프로젝트의 지도를 그리고, 바꾸기 전에 물을 결정을 규칙 파일로 남긴다
- **공유 정본** · shared · 있음 · Python, Bash · shared/ — 여러 플러그인이 싣는 파일의 정본(문서 리뷰 엔진, codex 리뷰, 레포 설정, 차등 테스트 등)과 플러그인에 걸친 테스트
- **개발 도구** · tools · 있음 · Python, Bash · tools/ — 이 레포를 개발할 때만 쓴다. 전체 테스트, 판 올림과 머지, 플러그인 평가, 압축 확인, 처분 검사기, 클라우드 환경

## 기술 스택

- 배포: git 으로 받는 Claude Code 플러그인 마켓플레이스. 설치 목록은 `.claude-plugin/marketplace.json`, 판은 플러그인마다 `plugin.json` 에 있다. 빌드 단계와 CI 는 없다.
- 실행: 모델이 읽는 글(`skills/` · `agents/` · `references/`)이 흐름을 정하고, Python 3 와 Bash 스크립트가 재고 막는다. 리뷰어 · 조사자는 Claude Code 의 하위 agent 다.
- 테스트: 셸 테스트, Python unittest, `node --test`. `bash tools/suite/run-all.sh` 가 `plugins/*/tests` · `shared/tests` · `tools` 의 테스트를 모두 돌린다. `shared/tests` 는 `tools/adjudication` 의 검사기를 쓴다.
- 개발 환경: uv 와 Python 3.12(`pyproject.toml`). 설치한 사람에게는 uv 를 요구하지 않는다.
- 밖에서 부르는 명령: git, gh, codex, herdr-core(`hc`). 플러그인마다 무엇이 필요하고 없을 때 어떻게 되는지는 `plugins/<이름>/dependencies.md` 에 있다(cloud-build 는 README).
- 밖에서 부르는 플러그인: spec-distill 은 superpowers 와 mattpocock-skills, quality-gates 는 pr-review-toolkit, north-star 는 diagram-design.
