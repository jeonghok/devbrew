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
        "repo": "Jeongho-K/devbrew"
      }
    }
  }
}
```

또는 Claude Code에서:
```
/plugin → Discover → Add marketplace → Jeongho-K/devbrew
```

등록 후 Claude Code를 재시작하면 DevBrew의 모든 플러그인을 `/plugin`에서 확인하고 설치할 수 있습니다.

## 플러그인 목록

| Plugin | Description | Category |
|--------|-------------|----------|
| [quality-gates](plugins/quality-gates/) | Quality verification pipeline — one pipeline, one verdict (review + differential test) | development |
| [project-init](plugins/project-init/) | Git workflow initialization: branching strategy, commit conventions, PR process | development |

## Python

devbrew의 **훅**은 PATH 의 Python 3 로 돕니다.

Python 을 찾지 못한 머신에서 훅은 **막지 않고 건너뜁니다**. 그 사실을 알리는 세션 시작 안내는 `SessionStart`
훅 자리에서만 나가는데, quality-gates 10.0.0 이 그 마지막 자리를 지워 **지금 devbrew 에는 그 자리가
없습니다** — Python 을 찾지 못하면 훅은 안내 없이 건너뜁니다. 해석기의 안내 경로는 남아 있어 `SessionStart`
훅이 다시 생기면 그 자리에서 나갑니다.
`$DEVBREW_PYTHON`으로 인터프리터를 직접 지정할 수 있습니다. 스킬·커맨드가 Bash로 부르는
자리는 이 해석의 범위 밖이라 여전히 사용자의 `python3`를 집습니다.

개발·검증은 uv로 재현합니다. 개발 환경의 Python 은 `pyproject.toml`의 `requires-python`입니다.

```
uv run -m unittest <module>                    # 개발 환경 (.python-version)
uv run --python 3.14 -m unittest <module>      # 천장
```

uv가 없으면 기존 `python3 -m unittest`로 degrade합니다 — uv는 출하 요구사항이 아닙니다.

## 구조

- **`/plugins`** — 직접 개발/관리하는 플러그인
- **`/external_plugins`** — 서드파티 플러그인

## License

Apache License 2.0
