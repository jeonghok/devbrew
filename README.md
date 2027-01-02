# DevBrew

Brewing better dev tools for Claude Code.

## 마켓플레이스 등록

`~/.claude/settings.json`의 `extraKnownMarketplaces`에 추가:

```json
{
  "extraKnownMarketplaces": {
    "devbrew": {
      "source": {
        "source": "github",
        "repo": "jeonghok/devbrew"
      }
    }
  }
}
```

또는 Claude Code에서:
```
/plugin marketplace add jeonghok/devbrew
```

`settings.json` 을 고쳤으면 Claude Code를 재시작합니다. 등록하면 `/plugin` 의 Discover 탭에서 DevBrew 플러그인을 골라 설치할 수 있습니다.

## 플러그인 목록

| Plugin | Description | Category |
|--------|-------------|----------|
| [quality-gates](plugins/quality-gates/) | Checks a change before you ship it: one /quality-gates:quality-pipeline run reviews the diff from several independent angles, runs the tests your change affects, can walk the running app with your approval, and gives one verdict. When the branch has an open PR, it posts that verdict with a summary of the change as one new comment. | development |
| [spec-distill](plugins/spec-distill/) | Turns a rough request into a ready-to-plan design: a short context-building round (with web research and a devil's-advocate check) writes a brief for brainstorming, and each design doc gets an independent reviewer that cannot edit it. | development |
| [cloud-build](plugins/cloud-build/) | Runs a repository's tests, all of them or a chosen part, in a Claude cloud session instead of on your machine, then brings back which tests failed or were skipped so that only those need to run locally. Each run starts one new cloud session, uploads all local branches, and uses your subscription. | development |
| [north-star](plugins/north-star/) | Keeps a map of your project: one /north-star:map run draws the modules, how they connect and their tech stack from the code (or helps you decide them for a new project), records the decisions agents should ask about before changing, and checks that the drawing still matches the written list. | development |

## Python

devbrew의 **훅**은 PATH 의 Python 3 로 돕니다.

Python 을 찾지 못한 머신에서 훅은 **막지 않고 건너뜁니다**. 그 사실을 알리는 안내는 `SessionStart`
훅 자리에서만 나가고, 지금 그 자리는 spec-distill 과 quality-gates 의 압축 직후 훅입니다. 그래서 안내는
세션을 열 때가 아니라 대화가 압축된 뒤에 나오고, 둘 다 깔았으면 두 플러그인에서 저마다 나옵니다.
`$DEVBREW_PYTHON`으로 인터프리터를 직접 지정할 수 있습니다. 스킬이 Bash로 부르는
자리는 이 해석의 범위 밖이라 여전히 사용자의 `python3`를 집습니다.

전체 테스트는 레포 맨 위에서 `bash tools/suite/run-all.sh` 로 돌립니다.

파이썬 테스트 모듈 하나만 돌릴 때는 uv로 재현합니다. 개발 환경의 Python 은 `pyproject.toml`의 `requires-python`입니다.

```
uv run -m unittest <module>                    # 개발 환경 (.python-version)
uv run --python 3.14 -m unittest <module>      # 천장
```

uv가 없으면 `python3 -m unittest`로 돌립니다. 전체 테스트에서 uv가 필요한 확인은 돌지 못하고 실패(`FAILED`)로 나옵니다 — uv는 출하 요구사항이 아닙니다.

## 구조

- **`/plugins`** — 직접 개발/관리하는 플러그인
- **`/shared`** — 플러그인이 함께 쓰는 파일의 정본과 여러 플러그인에 걸친 테스트
- **`/tools`** — 전체 테스트 · 머지 · 평가에 쓰는 개발 도구
- **`/docs`** — 개발 규칙과 설계 · 계획 기록

## License

Apache License 2.0
