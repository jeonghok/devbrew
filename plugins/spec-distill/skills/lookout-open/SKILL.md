---
name: lookout-open
description: >
  사용자가 `/spec-distill:lookout-open` 으로 부른다. 레포 · 에픽 · 세션의 지금 상태를 한 화면에 보이는 Lookout 을
  herdr 앱에 넣고 연다 — mod 가 없으면 넣고, 깔린 판이 플러그인 판과 다르면 새 판으로 바꾸고, 이미 떠 있으면 그대로 둔다.
  Lookout 이 넣지 않은 같은 이름의 폴더는 덮어쓰지 않는다. herdr 앱이 없으면 알리고 멈춘다. 인자를 받지 않는다.
metadata:
  cost_class: low
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill lookout-open)
---

# lookout-open — Lookout 넣고 열기

넣기와 열기는 `scripts/lookout_install.py` 가 한다. 이 skill 은 그것을 한 번 돌려 그 출력을 그대로 보인다.

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill lookout-open`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽고 아래 순서대로 간다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — spec-distill 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 「더 듣지 않는다」 줄이면 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 「끄기 변수 표를 읽지 못했다」 줄이면 질문 `켜 둔 끄기 변수가 있는지 확인하지 못했다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 두 질문 모두 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

### 1. 감시줄 판독

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 1.5 로 간다 |
| `[devbrew-entry] error …` | 사전 검사가 실패했다는 것과 그 줄의 `reason=` 값을 보이고 멈춘다. Lookout 을 넣지도 열지도 않는다 |
| `[shell command execution disabled by policy]` | 정책(`disableSkillShellExecution`)이 사전 검사를 막았다는 것을 보이고 멈춘다. Lookout 을 넣지도 열지도 않는다 |
| 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어 사전 검사 결과를 알 수 없다는 것을 보이고 멈춘다(치환 실패 · 출력 소실 — 정책 설정과는 무관하다). Lookout 을 넣지도 열지도 않는다 |

### 1.5 의존 확인

아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/check_deps.py" entry --plugin-root "$SD" --need python,herdr-app
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 2 로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다. Lookout 을 넣지도 열지도 않는다 |
| 그 밖 | 의존 확인이 실패했다는 것과 그 rc, 펜스 출력을 보이고 멈춘다 |

### 2. 넣고 열기

인자를 받지 않는다 — 받은 인자가 있어도 셸에 넘기지 않는다. 아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/lookout_install.py"
```

| 결과 | 동작 |
|---|---|
| rc 0 | 출력을 고치지 않고 그대로 보인다 |
| rc 4 | 출력을 고치지 않고 그대로 보이고 멈춘다 — 같은 이름의 폴더를 지우거나 덮어쓰지 않는다 |
| 그 밖 | 종료 코드와 출력(오류 글 포함)을 고치지 않고 그대로 보이고 멈춘다 |
