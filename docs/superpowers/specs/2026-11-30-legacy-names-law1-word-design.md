---
name: legacy-names-law1-word
type: design
created_at: 2026-11-30
next_phase: superpowers:writing-plans
source_intent: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/E1.md
roadmap: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md
---

# 정해진 수리 둘 — 옛 이름 지우기와 Law 1 낱말 · Design

> 유예가 지난 옛 스크립트 이름 둘을 받는 갈래를 지우고, CLAUDE.md Law 1 문장의 낱말 하나를 철학 문서와 맞춘다. 이슈 #337 후속 수리 로드맵의 첫 에픽(E1)이다.

## Context / Why

- 사용자는 이슈 #337(앞단 로드맵 끝의 후속 수리)을 닫으려 한다(C1 · S1). 그 가운데 둘은 컨텍스트 쌓기에서 이미 「지운다」 · 「맞춘다」 로 정했다(C10 · S4, C11 · S5).
- 옛 이름 둘 — `state_path.py` 의 하위 명령 `interview-state` 와 `repo_defaults.py get` · `check-path` 의 키 인자 `interview_dir` — 은 9.3.0 판에서 한 번 지웠다가(그때는 종료 코드 2), 9.3.4 판이 「한 판 동안」 다시 받게 하고 「다음 minor 판에서 지운다」 고 알렸다(RC1). 그 뒤로 패치 판 하나(9.3.5)와 minor 이상 판 넷(10.0.0 · 10.1.0 · 10.2.0 · 10.3.0)이 나왔고 지우지 않았다(RC2 — 묶음은 셋으로 적었고 설계 전 재확인에서 하나 늘었다). 알림 글은 지금도 「다음 minor 판에서 지운다」 고 말해 사실과 다르다(RC129).
- CLAUDE.md Law 1 문장은 「인터뷰 brief 는」 이라 쓰고 철학 문서의 같은 문장은 「context brief 는」 이라 쓴다(RC22). 이름이 바뀐 뒤 CLAUDE.md 만 옛 낱말로 남았다.

## Goals

- 옛 이름 둘을 받는 갈래를 지운다 — 옛 이름으로 부르면 다른 모르는 이름과 똑같이 거절된다.
- 그 갈래에만 쓰이던 알림 글과 옛 키 인자의 출처 줄(RC116)이 함께 사라진다.
- CLAUDE.md Law 1 문장의 「인터뷰 brief」 가 「context brief」 가 된다.

## Non-goals

- 설정 파일(`.devbrew.md`)의 옛 키 `interview_dir` 읽기 — 그대로 둔다(RC5).
- 옛 종류 글자(`type: interview-state` 등) · 옛 꼴 파일 이름 · 옛 머리 키를 읽는 길 — 그대로 둔다(RC236 · K6).
- 그 밖의 스크립트 수리 — 같은 로드맵의 E6 이 한다.
- CLAUDE.md 의 다른 「인터뷰」 한 곳(런타임 상태 문단의 「④ 인터뷰처럼 세션을 넘어 …」) — Law 1 문장 밖이라 손대지 않는다. 표준 용어를 맡은 다른 로드맵(`2026-11-29-obvious-tradeoff-text-brief` 의 E6)이 CLAUDE.md 를 예약했다.

## Anti-goals

- 옛 이름을 알아보고 「새 이름을 쓰라」 고 안내하는 갈래를 새로 두는 것 — 옛 이름을 알아보는 코드가 남으면 지운 것이 아니다.
- `legacy_names.py` 의 상수(`OLD_KIND` · `OLD_SETTING_KEY` · `OLD_DEFAULT_DIR` · `OLD_TAIL`)를 지우는 것 — 옛 기록을 읽는 길이 함께 끊긴다(K6).

## Constraints

- **받는 갈래만 지운다**(C10 · K6). 옛 하위 명령 이름은 옛 종류 글자와 같은 상수에서 나오므로(`OLD_STATE_COMMAND = OLD_KIND[CONTEXT_STATE]`) 지우는 것은 그 별칭 한 줄이고 `OLD_KIND` 는 둔다.
- **다른 로드맵이 예약한 파일은 알리고 고친다. 열린 PR 이 바꾸는 파일만 그 PR 머지 뒤로 미룬다**(C13 · S8).
  - 예약: `repo_defaults.py`(지휘 맥락 경제 로드맵 E4 — RC207) · `CLAUDE.md`(같은 로드맵 R5 — RC204, 화면 글 로드맵 E6).
  - 열린 PR 넷(2026-11-30 21:43 기준): #362 가 Law 1 시험 파일을, #357 · #360 이 spec-distill 의 `CHANGELOG.md` 와 `plugin.json` 을, #360 · #362 · #363 이 `docs/removed-tests.md` 를 바꾼다. 스크립트 셋과 그 시험 셋을 바꾸는 열린 PR 은 없다.
  - 예외 — PR 마다 한 줄씩 더하는 파일 셋(spec-distill 의 `plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md`)은 기다리지 않고 고친다. 겹치면 뒤에 머지되는 쪽이 판 번호와 줄을 다시 맞춘다. 사용자가 2026-11-30 에 「셋은 빼고 진행」 으로 승인했고, 이 로드맵의 남은 에픽에도 같은 답을 쓴다. Law 1 시험 파일은 예외가 아니다 — 「설계」 4 의 갈래대로 #362 를 기다린다.
- **시험의 확인을 지우거나 줄이는 변경은 PR 마다 표 하나로 사용자 승인을 받은 뒤 커밋한다**(`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」).
- 판 번호 · 테스트 명령 · 기본 브랜치는 박지 않는다 — 구현 때 `plugin.json` 과 레포 설정(`repo_defaults.py get`)에서 읽는다.

## Approaches

| 길 | 얻는 것 | 내주는 것 |
|---|---|---|
| A. 갈래를 통째로 지우고 옛 이름은 모르는 이름과 똑같이 거절(고름) | 9.3.0 때의 동작으로 돌아간다. 옛 이름을 알아보는 코드가 남지 않는다 | 옛 이름으로 부른 사람은 「새 이름」 안내 없이 종료 코드 2 만 본다 — 지금 부르는 곳은 시험뿐이다(RC238 · RC128) |
| B. 갈래는 지우되 옛 이름이면 안내 한 줄을 내고 거절 | 옛 이름을 쓴 사람이 새 이름을 바로 안다 | 옛 이름을 알아보는 갈래가 남아 「지운다」 가 아니다. 다음에 또 지울 것이 생긴다 |
| C. Law 1 낱말까지 한 PR 로 묶고 열린 PR #362 를 기다린다 | PR 이 하나다 | 낱말 하나 때문에 옛 이름 지우기가 서고, 이 에픽에 기대는 E3 · E6 이 함께 선다 |

사용자가 A 를 골랐다(2026-11-30 「그래」 — Law 1 낱말은 #362 가 머지돼 있으면 같은 PR 에, 아니면 뒤따르는 한 낱말 PR 로).

## 설계

### 1. 옛 이름 갈래 지우기

- `plugins/spec-distill/scripts/state_path.py`
  - `main` 의 옛 이름 갈래(`old_name = sub == OLD_STATE_COMMAND` 와 그 아래 알림 · 바꿔치기)를 지운다. 지운 뒤 `interview-state` 는 맨 끝의 「모르는 하위 명령」 길로 떨어져 종료 코드 2 다.
  - `context-state` 갈래가 넘기던 `old=old_name` 을 지운다. `interview_state_path` 의 `old` 매개변수는 다른 부르는 곳이 없으면 그 매개변수와 그것만 타던 갈래도 지운다 — 부르는 곳은 계획의 첫 과제가 다시 센다.
  - `rename_notice` · `OLD_STATE_COMMAND` 의 import 를 지운다. `old` 매개변수가 사라지면 그 갈래만 쓰던 `OLD_TAIL` 의 import 도 지운다(`OLD_DEFAULT_DIR` 은 다른 자리가 써서 남는다) — 쓰이지 않게 된 import 는 계획의 첫 과제가 다시 센다.
- `plugins/spec-distill/scripts/repo_defaults.py`
  - `_old_key_argument` 와 `main` 의 `old_key` 갈래 셋(레포 밖 `get` · 값 내기 · `check-path` 판정)을 지운다. 옛 키 인자의 출처 줄(RC116)은 그 갈래와 함께 사라진다.
  - 지운 뒤 `get interview_dir` · `check-path interview_dir …` 은 argparse 의 `choices` 가 거절해 종료 코드 2 다.
  - 설정 파일의 옛 키를 읽는 길(`merge_layers` · `intent_dirs` · `_old_folder_verdict`)은 손대지 않는다.
- `plugins/spec-distill/scripts/legacy_names.py`
  - `rename_notice` 와 `OLD_STATE_COMMAND` 를 지운다. 나머지 상수와 함수는 그대로다.

### 2. 시험

- `plugins/spec-distill/tests/test_state_path.sh` — 옛 하위 명령이 「옛 꼴 경로를 낸다 · 알림을 낸다」 는 확인 묶음을 「종료 코드 2 · 경로를 내지 않는다」 는 확인으로 바꾼다. 새 이름의 양의 짝과 「usage 줄에 옛 하위 명령이 없다」 는 둔다.
- `plugins/spec-distill/tests/test_repo_defaults_git.sh` — 옛 키 인자가 「옛 의도 폴더를 낸다 · 알린다 · 그 폴더로 잰다」 는 확인들을 「`get` · `check-path` 둘 다 종료 코드 2」 로 바꾼다. 설정 파일의 옛 키를 읽는 확인(옛 키만 있을 때 · 두 키가 함께 있을 때의 새 키 인자 호출)은 둔다.
- `plugins/spec-distill/tests/test_repo_defaults.py` — 옛 키 인자를 `check-path` 에 넘겨 「받는다 · 한 번 알린다」 를 확인하는 시험 하나(`test_check_path_old_key_argument_is_taken_for_one_minor`)를 지운다. 같은 자리의 「거절한다」 는 위 셸 시험이 확인하므로 여기에 다시 쓰지 않는다. 바로 아래 `test_get_choices` 의 주석(「옛 키 하나만 한 판 동안 새 키로 받는다」)을 지금 동작에 맞게 고친다. 설정 파일의 옛 키를 읽는 확인들은 둔다.
- 바뀌는 확인은 「받는다」 가 사라지고 「거절한다」 가 들어오는 것이다. 사라지는 확인을 `docs/testing.md` 의 다섯 칸 표로 만들어 사용자 승인을 받은 뒤 커밋하고, PR 본문에 그 표를 싣고, `docs/removed-tests.md` 에 줄을 남긴다.

### 3. 판 · 변경 기록

- spec-distill 의 판을 minor 로 올린다 — 9.3.4 가 「다음 minor 판」 이라 알렸고, 9.3.0 이 같은 것을 지울 때도 minor 였다. 번호는 구현 때 기본 브랜치의 `plugin.json` 에서 읽어 잡는다(다른 열린 PR 이 먼저 머지되면 다시 잡는다).
- `CHANGELOG.md` 의 그 판 `### Removed` 에 두 이름과 대신 쓸 이름(`context-state` · `intent_dir`), 그리고 설정 파일의 옛 키는 그대로 읽는다는 것을 적는다.

### 4. Law 1 낱말

- `CLAUDE.md` Law 1 문장의 「인터뷰 brief 는」 을 「context brief 는」 으로 바꾼다. 한 낱말이다.
- 그 문장을 무는 시험(`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`)은 지금 두 낱말을 따로 박고 있고(RC45), 열린 PR #362 가 그 두 줄을 낱말 없이 뒤 구절(「`check_brief.py` 가 구조로 막는다」)만 보게 고친다.
- 구현이 이 과제에 닿았을 때의 갈래:
  - #362 가 머지돼 있으면 — 같은 PR 에서 CLAUDE.md 만 고친다. 시험은 고치지 않는다.
  - #362 가 아직 열려 있으면 — 이 PR 에는 싣지 않는다. #362 머지 뒤 한 낱말 PR 로 따로 낸다(한 문장으로 설명되는 변경이라 설계 · 계획 없이 간다). 지휘자가 그 일을 로드맵 밖 작업으로 적어 두고, 이슈 닫기 회계(E8)는 그 PR 까지 끝난 뒤에 연다. 기다리던 #362 가 머지되지 않고 닫히면 그 뒤따르는 PR 이 아래 셋째 갈래대로 CLAUDE.md 와 시험 한 줄을 함께 고친다.
  - #362 가 머지되지 않고 닫혔으면 — CLAUDE.md 와 그 시험의 CLAUDE.md 쪽 한 줄을 같은 커밋에서 고친다(묶음의 원래 풀이).

## 있는 것 검토

- 찾은 곳: 레포 안 — 지울 이름을 쓰는 줄 전부(`git grep` 으로 스크립트 · 시험 · skill 글 · README), 9.3.0 · 9.3.4 의 변경 기록, 열린 PR 넷의 바뀐 파일 목록.
- 찾은 후보와 고른 것:
  - `state_path.py` 에 이미 있는 「모르는 하위 명령」 길(종료 코드 2) — 그대로 쓴다.
  - Python argparse 의 `choices` 거절(종료 코드 2) — 그대로 쓴다. 이미 쓰는 플랫폼 기본 기능이다.
  - 9.3.0 판이 같은 이름을 지웠을 때의 동작(변경 기록의 `### Removed`) — 방식을 그대로 따른다.
- 바깥은 찾지 않았다 — 있는 갈래를 지우는 일이라 들이거나 감쌀 것이 없다.
- 직접 만드는 것: 없음.
- 승인: 위 둘(있는 거절 길을 그대로 쓴다 · 안내 갈래를 새로 두지 않는다)은 2026-11-30 설계 대화에서 사용자가 「그래」 로 승인했다.

## 상류 · 하류 연계

- **받는 곳**: 에픽 묶음 `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/E1.md`.
- **넘기는 곳**:
  - E3(보안이 민감한 몫) · E6(스크립트 수리) — 옛 이름 갈래가 빠진 `state_path.py` · `repo_defaults.py` · `legacy_names.py` 위에서 고친다. 둘 다 이 에픽의 머지를 기다린다.
  - E8(이슈 닫기 회계) — 끝난 항목 넷을 넘긴다: 옛 하위 명령 · 옛 키 인자 · 옛 키 인자의 출처 줄 · Law 1 낱말. Law 1 낱말이 따로 PR 로 가면 그 PR 번호도 넘긴다.
- **되돌아오는 길**: 옛 이름으로 부르는 사용자가 나타나면 변경 기록의 `### Removed` 가 대신 쓸 이름을 알린다. 옛 이름을 되살리는 것은 새 결정이다.
- **같은 상태를 읽는 다른 표면**: 설정 파일의 옛 키 · 옛 꼴 파일 · 옛 종류 글자를 읽는 길은 이 에픽이 건드리지 않는다 — 그 확인들(`test_repo_defaults.py` 의 설정 파일 옛 키 확인 · `test_legacy_names.py` · `test_interview_state.py` 등)이 그대로 통과해야 한다.
- **다른 로드맵과 닿는 곳**: 「Constraints」 의 예약 둘과 열린 PR 넷은 설계 때 확인한 것이고 전부가 아니다 — 같은 스크립트 · 시험 폴더 · 판 올림 파일을 예약한 에픽이 더 있다(화면 글 로드맵 E2 · E4 · E5 · E6, 지휘 맥락 경제 로드맵 R1 · R2 · R3, 테스트 방법 로드맵 E4 — 끝났는지는 설계 때 확인하지 않았다). 알릴 상대는 이 목록에서 읽지 않는다 — PR 을 열 때 지휘자의 예약 겹침 출력(상태 계산의 「다른 로드맵과 닿는 것」)에서 읽어, 그때 끝나지 않은 에픽의 로드맵에 알린다. spec-distill 의 판 번호는 #357 · #360 과 겹칠 수 있다 — 먼저 머지되는 쪽이 번호를 갖는다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `state_path.py` 명령줄 — 옛 하위 명령 `interview-state` | 종료 코드 2 이고 경로를 내지 않는다 | 잡는 것: 옛 이름을 다시 받는 회귀 · 못 잡는 것: 옛 종류 글자를 읽는 길(다른 시험이 지킨다) | `plugins/spec-distill/tests/test_state_path.sh` |
| `repo_defaults.py get` · `check-path` — 옛 키 인자 `interview_dir` | 둘 다 종료 코드 2 | 잡는 것: 옛 키 인자를 다시 받는 회귀 · 못 잡는 것: 설정 파일의 옛 키 읽기(같은 파일의 다른 확인이 지킨다) | `plugins/spec-distill/tests/test_repo_defaults_git.sh` |

`test_repo_defaults.py` 의 옛 키 인자 시험은 지우기만 한다 — 그 자리(`check-path` 의 옛 키 인자)는 위 둘째 행의 셸 시험 하나가 확인한다.

Law 1 낱말은 새 시험을 더하지 않는다 — 그 문장을 무는 시험이 이미 있고, #362 뒤에는 낱말과 무관하게 통과한다.

## Acceptance Criteria

- **AC1** — `state_path.py interview-state --topic <t> --date <d> --cwd <dir>` 가 종료 코드 2 로 끝나고 표준 출력에 경로를 내지 않는다.
- **AC2** — `repo_defaults.py get interview_dir` 와 `repo_defaults.py check-path interview_dir <경로>` 가 종료 코드 2 로 끝난다.
- **AC3** — 설정 파일에 옛 키 `interview_dir` 만 있는 레포에서 `repo_defaults.py get intent_dir` 가 그 값을 내고, 옛 종류 글자 · 옛 꼴 이름을 읽는 기존 확인이 모두 통과한다.
- **AC4** — spec-distill 의 scripts 폴더에 `rename_notice` · `OLD_STATE_COMMAND` · `_old_key_argument` 가 없고 「다음 minor 판에서 지운다」 는 글자가 없다.
- **AC5** — 사라지는 시험 확인의 표를 사용자가 승인한 뒤에 그 커밋이 만들어졌고, PR 본문에 그 표가 있고, `docs/removed-tests.md` 에 그 줄이 있다.
- **AC6** — spec-distill 의 판이 minor 로 올랐고, 변경 기록의 그 판 `### Removed` 에 두 이름 · 대신 쓸 이름 · 「설정 파일의 옛 키는 그대로 읽는다」 가 있다.
- **AC7** — CLAUDE.md Law 1 문장이 「context brief 는 `check_brief.py` 가 구조로 막는다」 를 담는다 — 이 PR 에서, 또는 「설계」 4 의 갈래대로 뒤따르는 PR 에서. 어느 쪽인지 PR 본문에 적는다.
- **AC8** — 레포 설정의 테스트 명령으로 돌린 스위트에 이 변경이 만든 새 실패가 없다.

## Files to Modify

- `plugins/spec-distill/scripts/state_path.py` · `repo_defaults.py` · `legacy_names.py`
- `plugins/spec-distill/tests/test_state_path.sh` · `test_repo_defaults_git.sh` · `test_repo_defaults.py`
- `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json`
- `docs/removed-tests.md`
- `CLAUDE.md`(갈래에 따라 이 PR 또는 뒤따르는 PR) · `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(#362 가 닫혔을 때만)

## Verification Plan

- 셸 시험 둘을 먼저 고쳐 실패를 본다(옛 이름이 아직 받아지므로 「거절한다」 확인이 빨갛다) → 갈래를 지워 통과를 본다. `test_repo_defaults.py` 의 옛 키 인자 시험은 승인된 표대로 같은 커밋에서 지운다.
- spec-distill 의 Python 시험과 셸 시험 가운데 `legacy_names` · `repo_defaults` · `state_path` · `interview_state` 를 타는 것을 돌린다.
- 머지 전 스위트 대조는 지휘자가 레포 설정의 테스트 명령으로 한 번 돌린다.
- AC4 는 `git grep` 으로 확인한다.

## Rejected Alternatives

- 「Approaches」 의 B · C.
- 상수째 지우기 — 옛 종류 글자와 설정 파일의 옛 키 읽기가 같은 상수를 쓴다(K6 · RC236).
- 판을 major 로 올리기 — 미리 알린 지우기이고 알림이 minor 라 했다. 호출 이름(slash 명령 · skill 이름)의 변경이 아니다.

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C1 | 반영 | Context / Why |
| C10 | 반영 | 설계 1 · AC1 · AC2 · AC4 |
| C11 | 반영 | 설계 4 · AC7 |
| C13 | 반영 | Constraints · 설계 4 · 상류 · 하류 연계 |
| OQ4 | 반영 | 해결된 질문 — 설계 1 |
| OQ5 | 반영 | 해결된 질문 — 설계 4 |
| OQ10 | 반영 | 해결된 질문 — Constraints |
| RC1 | 반영 | Context / Why |
| RC2 | 반영 | Context / Why — 재확인: 지금은 10.3.0 까지 나왔다 |
| RC5 | 반영 | Non-goals · AC3 |
| RC22 | 반영 | 설계 4 |
| RC45 | 반영 | 설계 4 — 재확인: 열린 PR #362 가 그 두 줄을 고친다 |
| RC116 | 반영 | 설계 1 — 갈래와 함께 사라진다 |
| RC125 | 반영 | 설계 1 — 지금 자리는 `state_path.py` 줄 436 |
| RC127 | 반영 | 설계 1 — 지금 자리는 `repo_defaults.py` 의 `_old_key_argument`(줄 644–661) |
| RC128 | 반영 | 설계 2 |
| RC129 | 반영 | 설계 1 — `rename_notice` 를 지운다 |
| RC204 | 반영 | Constraints · 상류 · 하류 연계 |
| RC207 | 반영 | Constraints · 상류 · 하류 연계 |
| RC228 | 반영 | 설계 3 — 재확인: 지금 판은 10.3.0 이고 번호는 구현 때 읽는다 |
| RC236 | 반영 | Constraints · Anti-goals |
| RC238 | 반영 | Approaches · 설계 2 |
| K6 | 반영 | Constraints · Anti-goals · AC3 |
| K10 | 반영 | 설계 전 재확인에서 달라진 것 둘(판 10.3.0 · #362)을 Context 와 설계 4 에 실었다 |
| S1 | 반영 | Context / Why |
| S4 | 반영 | 설계 1 |
| S5 | 반영 | 설계 4 |
| S8 | 반영 | Constraints |

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| AC5 — PR 본문의 승인 표 · `docs/removed-tests.md` 12줄 끝의 `PR #<번호>` | 구현이 끝난 때는 PR 을 열기 전이었다 — 지휘자가 PR 을 열 때 표를 본문에 싣고 번호를 채워 커밋한다 | #366 |
| AC7 — CLAUDE.md Law 1 낱말 | #362 가 열려 있다(「설계」 4 의 갈래 ②) — #362 머지 뒤 지휘자가 한 낱말 PR 로 고친다(로드맵 밖 작업) → 대상이 사라짐 — PR #390 이 `CLAUDE.md` 의 그 절과 철학 문서를 지웠다(한 낱말 PR #379 는 머지 없이 닫혔다) | #337 |
| AC8 — 레포 설정의 테스트 명령으로 돈 스위트 대조 | 구현 담당은 좁은 시험만 돈다 — 머지 전에 지휘자가 스위트 대조를 한 번 돈다 | #366 |

## Metadata

- 에픽: E1 · 로드맵 `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md`
- 브랜치: 로드맵 블록의 `브랜치:` 값
- 크기: 작은 변경 — 스크립트 셋에서 갈래를 지우고 시험 파일 셋을 고친다
- 닿는 플러그인: spec-distill(판 올림) · quality-gates(테스트 폴더만 — 판 올림 없음)

## Handoff Context

이 문서만 읽고 계획 · 구현을 이어 갈 때 놓치면 안 되는 것을 모은다.

- 읽을 파일: 에픽 묶음 `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/E1.md` · 로드맵의 E1 블록(브랜치 이름) · `docs/testing.md`(시험 지우기의 승인과 기록).
- 계획의 첫 과제가 다시 셀 것 둘: `interview_state_path` 를 `old` 로 부르는 곳(「설계」 1) · 갈래를 지운 뒤 쓰이지 않게 되는 import(「설계」 1).
- 시험 확인을 지우는 표는 사용자 승인이 커밋보다 먼저다(「설계」 2 · AC5) — 표에는 `test_repo_defaults.py` 의 옛 키 인자 시험과 셸 시험 둘에서 사라지는 「받는다」 확인이 든다.
- Law 1 낱말 과제에 닿으면 먼저 열린 PR #362 의 상태를 확인하고 「설계」 4 의 갈래를 고른다. 낱말이 이 PR 에 실리지 않으면 지휘자에게 알려 로드맵 밖 작업으로 적게 한다.
- 판 번호는 박지 않고 구현 때 기본 브랜치의 `plugin.json` 에서 읽는다. 판 올림 파일 셋(`plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md`)은 다른 열린 PR 을 기다리지 않는다(「Constraints」 의 예외).
- 알릴 다른 로드맵은 PR 을 열 때 지휘자가 예약 겹침 출력에서 읽는다(「상류 · 하류 연계」).

## 지휘 기록

- 흐름 · 2026-11-30 · 설계 흐름(기본) — 사용자가 설계 대화에서 접근 A 를 골랐다(「그래」)
- 기본값과 다르게 · 2026-11-30 · 에픽 worktree 를 따로 만들지 않고 지휘 세션의 worktree 에서 에픽 브랜치를 만들었다 — 격리된 세션의 셸이 자기 worktree 밖에 쓰는 worktree 만들기를 거절했다. 담당자를 보낼 때는 이 worktree 에서 브랜치를 놓는다
- 기본값과 다르게 · 2026-11-30 · 설계문서 점검(builder check)을 돌리지 않았다 — 작은 변경이라 brainstorming 의 짧은 설계 길을 탔다. spec 리뷰는 그대로 거친다
- qg 리뷰 · 2026-11-30 · 설계 승인 앞(spec) · 범위 7e735717..61f45fab · qg: defect · 막는 지적 2 · 선택 1 · 차등 새 실패 0 · e2e 안 함 · 61f45fabc · codex 는 돌지 못했다(사용 한도) · 의도 점검 질문 2개 — 둘 다 「의도다」 (기록: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/reviews/2026-11-30-E1-spec.md)
- qg 지적 1 · 2026-11-30 · IMPORTANT · 줄 43 · C13 를 일부만 반영했다(E1.md C13) — C13 · S8 은 「열린 PR 이 바꾸는 파일만 그 PR 머지 뒤로 미룬다」 인데, 설계는 #357 · #360 이 spec-distill 의 CHANGELOG.md · plugin.json 을 바꾼다고 스스로 적고도 그 둘을 이 PR 에서 미루지 않고 고치며 예외 이유 · 사용자 승인이 없다. Files to Modify 의 docs/removed-tests.md 도 열린 PR #360 · #362 · #363 이 바꾸는데 Constraints 목록(줄 43)에 없고, #363 이 빠졌다 (「있는 것 검토」 는 「열린 PR 넷」 이라 하나 Constraints 는 셋만 든다). · 고치는 법: Constraints 에 #363 과 docs/removed-tests.md 겹침을 더한다. CHANGELOG.md · plugin.json · removed-tests.md 에 대해 예외(머지 때 다시 맞추는 덧붙임 · 판 올림 파일)와 그 이유를 사용자 승인과 함께 적거나, C13 대로 그 파일들을 미루는 길을 고른다.
- qg 지적 2 · 2026-11-30 · IMPORTANT · 줄 75 · 설계 2 · 테스트할 자리 · Files to Modify 가 옛 키 인자를 부르는 셋째 시험을 빠뜨렸다 — plugins/spec-distill/tests/test_repo_defaults.py:404 test_check_path_old_key_argument_is_taken_for_one_minor 가 rd.main(["check-path", "interview_dir", ...]) 로 rc 0 과 알림 한 번을 단언하므로 `_old_key_argument` 를 지우면 argparse SystemExit(2) 로 실패한다. 그런데 설계는 줄 110 에서 test_repo_defaults.py 를 「그대로 통과해야 한다」 목록에 넣었다. 사라지는 확인 표(AC5)에서 빠지고 스위트에 새 실패(AC8)가 생긴다. 줄 417 test_get_choices 주석도 낡는다. · 고치는 법: test_repo_defaults.py 를 설계 2 · 테스트할 자리 · Files to Modify 에 더하고, 그 시험을 「check-path interview_dir → rc 2」 로 바꾸거나 지우고 지우기 표에 싣는다. test_get_choices 주석을 고치고, 줄 110 의 「그대로 통과」 목록에서 test_repo_defaults.py 를 빼거나 설정 파일 읽기 확인으로 좁힌다.
- qg 지적 3 · 2026-11-30 · SUGGESTION · 줄 64 · 설계 1 은 state_path.py 의 rename_notice · OLD_STATE_COMMAND import 만 지운다고 하지만, old 매개변수가 사라지면 OLD_TAIL (state_path.py 줄 362 에서만 쓰임)도 쓰이지 않게 된다. OLD_DEFAULT_DIR 은 줄 243 에서 쓰여 남는다. · 고치는 법: OLD_TAIL import 도 지운다고 적거나, 계획의 첫 과제가 import 사용처를 다시 세게 한다.
- 사용자 결정 · 2026-11-30 · 「셋은 빼고 진행 (권장)」 — 열린 PR 이 바꾸는 파일을 기다리는 규칙(C13)에서 PR 마다 한 줄씩 더하는 파일 셋(spec-distill 의 plugin.json · CHANGELOG.md · docs/removed-tests.md)을 뺀다. 이 로드맵의 남은 에픽에도 쓴다
- qg 지적 반영 · 2026-11-30 · 지적 1(Constraints 에 열린 PR 넷 · removed-tests.md 겹침 · 예외와 승인) · 지적 2(test_repo_defaults.py 의 옛 키 인자 시험을 지우는 것으로 설계 2 · 테스트할 자리 · Files to Modify 에 더함) · 지적 3(OLD_TAIL import) 을 spec 리뷰 앞에 설계문서에 반영했다 — 같은 설계 안의 수정이라 qg 를 다시 보내지 않는다

### Deferred to plan

| # | 항목 |
|---|---|
| 88c5c9a0#r2.1 | 참고(feasibility) #상류--하류-연계 — 알릴 상대를 지휘자의 예약 겹침 출력에서 읽는다고 했는데, 이 설계가 고치는 파일 가운데 둘은 로드맵의 이 에픽 경로 예약에 없어 그 출력에 잡히지 않는다. — 고치면: 「다른 로드맵과 닿는 곳」 에 한 줄을 더한다 — 설계가 더한 파일 둘(`test_repo_defaults.py` · `docs/removed-tests.md`)은 로드맵의 E1 경로 예약에 없으니, 그 예약 줄에 둘을 더하게 지휘자에게 알리거나, 이 둘을 예약한 에픽은 예약 겹침 출력과 따로 찾아 알린다고 적는다. |
| 7fc1fcb4#r2.1 | 참고(ambiguity) #2-시험 — 바꿀 확인과 둘 확인을 갈랐지만, 옛 이름 알림이 사라지면 짝을 잃는 「새 이름 호출에는 그 알림이 없다」 류의 확인은 어느 쪽에도 들지 않고 승인 표에 싣는 대상에서도 빠져 있다. — 고치면: 「2. 시험」 에 한 줄을 더한다 — 알림 글이 사라져 짝을 잃는 「알림이 없다」 확인(test_state_path.sh · test_repo_defaults_git.sh 에 하나씩)과 옛 · 새 이름의 인자 오류 종료 코드를 견주는 확인은 함께 지우고 승인 표에 싣는다(또는 두는 쪽을 고르고 이유를 적는다). 「Handoff Context」 의 표 대상 문장도 「받는다」 확인에 더해 이 확인들을 든다고 맞춘다. |
- spec 승인 · 2026-11-30 · 「승인 — 계획 담당자에게 (권장)」
- 병렬 답 · 2026-11-30 · 22:11 · 「병렬 (권장)」 · 준비 에픽 E2 · E4
- spec 리뷰 · 2026-11-30 · 2라운드로 끝 — 1라운드 지적 넷 반영 · 2라운드 지적 둘은 참고로 「Deferred to plan」 에 적힘 · codex 는 두 라운드 모두 돌지 못했다(사용 한도)
- 기본값과 다르게 · 2026-11-30 · spec 리뷰의 탐지 · 재비판 리뷰어에게 문서와 프로필을 글로 싣지 않고 작업 사본 안 파일 경로로 넘겼다 — 옮겨 적다 글자가 달라지는 것을 피했다(프로필은 must_catch 줄을 뺀 사본을 .claude/docreview-inputs/e1-spec/ 에 둠)
- 지휘자 할 일 · 2026-11-30 · PR 을 열 때 test_repo_defaults.py 와 docs/removed-tests.md 를 예약한 다른 로드맵 에픽을 예약 겹침 출력과 따로 찾아 알린다(spec 리뷰 2라운드 참고 1)
- 기본값과 다르게 · 2026-11-30 · herdr 가 있지만 계획 담당자를 따로 띄운 세션이 아니라 격리 하위 agent 로 보냈다 — 지휘 세션이 격리돼 있어 에픽 worktree 를 따로 만들 수 없고 세션에 줄 자리가 없다. 지휘 세션의 worktree 는 E1 브랜치를 놓았다(detached)
- 계획 검수 · 2026-11-30 · 계획(docs/superpowers/plans/2026-11-30-legacy-names-law1-word.md)을 통째로 읽었다 — 설계에 없던 결정(범위 · 인터페이스 · 파일 배치) 없음. 짝을 잃는 확인을 지우는 기본값은 설계의 Deferred to plan 둘째 참고에서 왔고 지우기 표의 사용자 승인을 거친다. 실행 방식은 writing-plans 가 권한 Subagent-driven. 설계 뒤 달라진 것: #357 머지로 기본 브랜치의 spec-distill 판이 10.4.0 — 계획 과제 5 가 다시 읽는다
- 사용자 결정 · 2026-11-30 · 사라지는 시험 확인의 승인 표(12행 — 고쳐 쓰기 5 · 지우기 7)를 「승인 (권장)」 — 지휘자가 만든 질문이고 옮김 기록은 relay-1
- 구현 돌아옴 · 2026-12-01 · 구현 담당자가 과제 1–7 을 마치고 돌아왔다(브랜치 끝 44d3b346) — 판정 9개 · AC 8개 중 구현됨 5 · 미룸 3 · 빠짐 0. 기본 브랜치는 담당자가 과제 5 에서 합친 뒤 움직이지 않아 다시 합치지 않았다. 에픽 worktree 를 지휘 세션 worktree 안쪽에 만들어 기록과 PR 을 거기서 한다
- PR · 2026-12-01 · PR #366 을 열었다 — 승인된 표 · Law 1 둘째 갈래 · 변이 결과를 본문에 실었다. `docs/removed-tests.md` 12줄의 PR 번호와 미룸 표의 받는 곳 셋(AC5 · AC8 은 #366, AC7 은 #337)을 채운 뒤 구현 대조: 구현 대조: 경고 없음 (AC 8개 · 구현됨 5개 · 미룸 3개) (받는 곳 규칙: 로드맵의 에픽 또는 PR 번호(#숫자) — 작업 트리의 로드맵으로 쟀다)
- 알림 · 2026-12-01 · PR #366 을 연 뒤 상태 브랜치의 로드맵 사이 글로 예고 한 통을 보냈다. 그 장치는 같은 날 기본 브랜치에서 걷혔다(PR #360). 지휘 맥락 경제 로드맵의 리더에게는 닿았다(그 리더가 이 PR 의 번호와 판을 들어 답했다). 판 번호가 겹치는 넘김 맥락 정리 일의 세션에는 세션 사이 글로 직접 알렸고 받았다는 답이 왔다. 나머지 로드맵은 리더 세션을 찾아 세션 사이 글로 다시 알린다 — 닿은 길은 PR 본문에 적는다
- qg 리뷰 · 2026-12-01 · 머지 앞(premerge-pr366) · 범위 36bd2494..6c2742c5 · qg: clean · 막는 지적 0 · 선택 3 · 차등 새 실패 0 · e2e 안 함 · 6c2742c57 · codex 는 돌지 못했다(사용 한도) · 의도 점검 질문 2개 — 둘 다 「의도다」 (기록: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/reviews/2026-12-01-E1-premerge-pr366.md)
- 리뷰 뒤 반영 · 2026-12-01 · 기본 브랜치를 합치고 판을 11.1.0 으로 다시 잡았다(먼저 머지된 PR #360 이 11.0.0 을 가져갔다) — 리뷰 라운드를 거치지 않았다. 합친 사본의 스위트 대조는 새 실패 없음이다. 이 지휘 기록 네 줄은 그 대조 뒤에 올렸다(문서 한 파일)
- 통합 리뷰 · 2026-12-01 · 지적 1(이 PR 이 고침 — 다른 로드맵 알림이 걷힌 장치로 나갔다 → 세션 사이 글로 다시 알리고 PR 본문의 알림 줄을 닿은 길로 고쳐 적는다) · 참고 2(리뷰 기록 둘이 에픽 PR 에 실린다 · Law 1 낱말 미룸은 지휘 기계 상태의 로드맵 밖 작업 줄이 쥔다) · 리뷰 모델 값이 없어 세션 모델로 돌렸다

## 결정 기록

- docreview 계수 — spec-distill-59ec298a/2026-11-30-legacy-names-law1-word-design-edeb2ce28a566a12 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-30-legacy-names-law1-word-design-edeb2ce28a566a12 r2: advice_new=2 · advice_repeat=0 · mc_preexisting_new=0

## 판정

### docs/superpowers/plans/2026-11-30-legacy-names-law1-word.md

- Ruling: Task 1 run inline by controller — read-only commands with fixed expected values, no judgment; a subagent adds nothing — cost if wrong: none (no commit).
- Ruling: Task 2 output gets no task-reviewer seat before the stop — no diff exists (untracked table) and the user's approval is the binding review; controller reads the table against brief before returning — cost if wrong: a table flaw reaches the user, who can ask for fixes.
- Ruling: removed-tests.md lines end with literal 「PR #<번호>」 per plan Step 5 — no lock parses that file (git grep found none); conductor fills at PR open — cost if wrong: one-line follow-up edit.
- Ruling: Task 4 replaces 깃 226–243 (not 226–242) and keeps 244–245 — plan brief was off by one; approved table row is 깃:241–243 — cost if wrong: a kept positive pair lost, caught by task review.
- Ruling: Task 5 review range starts at the merge commit, not 4dde3e4eb — 4dde..HEAD would pull all of main's merged changes into a task review; merge was conflict-free and the version check is a named risk for the reviewer — cost if wrong: a silent merge mis-resolution, caught by conductor suite comparison.
- Ruling: Task 6 executed inline by controller — branch ② is a state read with no file change; no implementer/reviewer seat — cost if wrong: none.
- Ruling: no fix wave — the only Important is a conductor step the plan already assigns at PR open (Task 3 Step 5 「PR 을 연 뒤 채운다」), not a code defect; Minors are optional and adding an anti-goal-B test would add a check the design did not promise — cost if wrong: PR merges with placeholder PR numbers if the conductor misses it (flagged in report).
- Ruling: declined-to-judge lines in final-review.md all accepted as outside this branch (Law 1 word 갈래 ②, docs already reviewed, suite by conductor, PR body, reservation notices, #360 version overlap rule, 미룸 table by Task 7, unknown subcommand prefix pre-existing, README never mentioned old names, leader_seat flake) — cost if wrong: one of them resurfaces at conductor's merge check.
- Ruling: left 미룸 receivers as prose (plan Task 7 Step 2 prescribes AC7's receiver text verbatim; AC5/AC8 land on this epic's own not-yet-opened PR) rather than inventing an epic id — the rc 1 warning is passed to the conductor verbatim — cost if wrong: conductor rewrites three receiver cells to #<PR> after opening the PR.

## 구현 대조 — docs/superpowers/plans/2026-11-30-legacy-names-law1-word.md

- 구현 대조: 구현 대조: 경고 2개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 0개 · 받는 곳 없는 미룸 2개 · 받는 곳 검사 불가 0개 · 빠짐 0개
- 보고: AC 8개 중 구현됨 5 · 미룸 3 · 빠짐 0
