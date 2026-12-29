---
name: map
description: >
  사용자가 `/north-star:map [<하고 싶은 말>]` 로 부른다. 프로젝트의 지도(모듈 · 연결 · 기술 스택)를 그리거나 펴고, 바꾸기 전에 물어야 할
  결정을 규칙 파일로 남긴다. `docs/north-star/map.md` 가 있는 레포에서 모듈이나 연결을 더하거나 빼거나 바꿀 때, 모듈의 기술 스택이나 폴더를
  바꿀 때도 쓴다.
metadata:
  cost_class: variable
argument-hint: "[<하고 싶은 말>]"
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" north-star map)
---

# map — 프로젝트의 지도

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" north-star map`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽는다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다.

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 아래 의존 확인 펜스로 간다. 그 줄의 `root=` 값이 프로젝트의 루트다 |
| `[devbrew-entry] error …` | 사전 검사가 실패했다는 것과 `reason=` 값을 알리고 멈춘다 |
| `[shell command execution disabled by policy]` | `disableSkillShellExecution` 정책이 사전 검사를 막았다는 것을 알리고 멈춘다 |
| 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어(치환 실패 · 출력 소실) 사전 검사 결과가 없다는 것과 정책 설정과는 무관하다는 것을 알리고 멈춘다 |

의존 확인 — 아래 펜스를 Bash 로 한 번 돌린다.

```bash
NS="${CLAUDE_PLUGIN_ROOT}"; [ -n "$NS" ] || { echo "[north-star] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라." >&2; exit 1; }
python3 "$NS/scripts/check_deps.py" entry --plugin-root "$NS" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 다음 절로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다 |
| 그 밖 | 의존 확인이 실패해 필요한 프로그램을 확인하지 못했다는 것과 rc 값을 알리고, 펜스 출력을 내고 멈춘다 |

## 하는 일

지도를 쓰거나 고치기 전에 [`references/map-format.md`](references/map-format.md) 를 읽는다.
