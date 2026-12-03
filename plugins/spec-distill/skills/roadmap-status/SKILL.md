---
name: roadmap-status
description: >
  사용자가 `/spec-distill:roadmap-status [<로드맵 경로> [<에픽>]]` 로 부른다. 기본 브랜치(`origin/HEAD`)의 로드맵마다 에픽 단계 ·
  기다리는 에픽 · 경고 · 진행 중 컨텍스트 쌓기의 조사 수 · 판정 줄을 한 화면에 보인다. 에픽을 하나 더 주면 그 에픽의
  묶음 · 설계문서 · 계획 · 브랜치 · PR · 넘김 · 판정 줄 · 자원을 경로와 함께 보인다. 읽기만 한다.
metadata:
  cost_class: low
argument-hint: "[<로드맵 경로> [<에픽>]]"
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill roadmap-status)
---

# roadmap-status — 에픽 지도

지도는 `scripts/control_plane.py show` 가 만든다. 이 skill 은 그것을 한 번 돌려 그대로 보인다.

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill roadmap-status`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽고 아래 순서대로 간다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — spec-distill 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 선택지 `계속한다`(얻음: 이 skill 을 지금 쓴다 · 내줌: 꺼 두었다고 믿던 일이 돈다) · `멈춘다`(얻음: 아무것도 돌지 않는다 · 내줌: 변수를 풀거나 플러그인 끄기를 쓴 뒤 다시 불러야 한다). (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

### 1. 감시줄 판독

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 1.5 로 간다. 그 줄의 `root=` 값을 2 에서 쓴다 |
| `[devbrew-entry] error …` | `[spec-distill] roadmap-status 사전 검사 실패 — <reason= 값>. 지도를 내지 않는다.` 를 내고 멈춘다 |
| `[shell command execution disabled by policy]` | `[spec-distill] roadmap-status 사전 검사 불가(정책) — disableSkillShellExecution 이 사전 검사를 막았다. 지도를 내지 않는다.` 를 내고 멈춘다 |
| 감시줄 없음 · 그 밖 | `[spec-distill] roadmap-status 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패 · 출력 소실). 정책 설정과는 무관하다. 지도를 내지 않는다.` 를 내고 멈춘다 |

### 1.5 의존 확인

아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/check_deps.py" entry --plugin-root "$SD" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 2 로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다. 지도를 내지 않는다 |
| 그 밖 | `[spec-distill] roadmap-status 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>). 지도를 내지 않는다.` 와 펜스 출력을 내고 멈춘다 |

### 2. 지도 내기

받은 인자(`$ARGUMENTS`)를 본다. 비었으면 경로 없이 부른다. 공백으로 나눈 토큰이 하나 또는 둘이다. 첫 토큰은 로드맵 경로로, 영문자 · 숫자 · `.` `_` `/` `@` `+` `-` 로만 되어 있고 `-` 로 시작하지 않아야 한다. 둘째 토큰은 `^[A-Z][0-9]+[a-z]?$` 에 맞는 에픽 이름이다. 그 밖이면(토큰이 셋 이상이거나, 다른 글자 · 따옴표 · `$` · 역따옴표 · `;` · `&` · `|` 가 있거나, `-` 로 시작하거나) 셸에 넘기지 않고 `[spec-distill] roadmap-status 인자는 로드맵 경로 하나 또는 로드맵 경로와 에픽 이름이다 — 받은 것: <인자>.` 를 내고 멈춘다.

아래 펜스의 `<root>` 를 감시줄의 `root=` 값으로 바꾸고, 경로가 있으면 `<경로>` 를 그 토큰으로, 없으면 `"<경로>"` 를 지우고, 에픽이 있으면 `<에픽>` 을 둘째 토큰으로, 없으면 `"<에픽>"` 을 지워 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
cd "<root>" && python3 "$SD/scripts/control_plane.py" show "<경로>" "<에픽>"
```

## 보이기

출력을 고치지 않고 그대로 보인다 — 첫 줄이 지금 상태다. 맨 끝에 할 일 한 줄만 더한다. `검사 불가` 로 시작하는 줄이 있으면 「검사 불가 사유를 먼저 풀어 주세요: <그 줄의 사유>」, 그런 줄이 없고 `경고:` 가 든 줄이나 「고아 발화」 · 「미배정 번호」 · 「brief 에 없는 번호」 줄이 있으면 「경고를 먼저 살펴 주세요: <첫 경고>」, 둘 다 없으면 「할 일 없음.」 이라고 쓴다. 출력이 「에픽 … 가 로드맵 … 에 없다」 한 줄뿐이면 그 줄만 보이고 할 일 줄은 더하지 않는다.
