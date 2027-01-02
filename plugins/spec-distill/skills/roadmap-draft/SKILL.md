---
name: roadmap-draft
description: >
  사용자가 `/spec-distill:roadmap-draft @<결과물 경로>` 로 부른다. 「나눈다」 로 끝나 커밋된 결과물(brief)에서
  에픽 분해안 표를 짜 승인받고, 로드맵과 에픽 묶음을 만들어 로드맵 폴더와 상태 파일을 커밋한다.
metadata:
  cost_class: medium
argument-hint: "@<결과물 경로>"
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill roadmap-draft)
---

# roadmap-draft — 로드맵 잡기


!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill roadmap-draft`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽고 아래 순서대로 간다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — spec-distill 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 「더 듣지 않는다」 줄이면 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 「끄기 변수 표를 읽지 못했다」 줄이면 질문 `켜 둔 끄기 변수가 있는지 확인하지 못했다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 두 질문 모두 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

### 1. 감시줄 판독

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 1.5 로 간다. 그 줄의 `root=` 값을 2 에서 쓴다 |
| `[devbrew-entry] error …` | 사전 검사가 실패했다는 것과 `reason=` 값을 알리고 멈춘다. 로드맵을 잡지 않는다 |
| `[shell command execution disabled by policy]` | `disableSkillShellExecution` 정책이 사전 검사를 막았다는 것을 알리고 멈춘다. 로드맵을 잡지 않는다 |
| 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어(치환 실패 · 출력 소실) 사전 검사 결과가 없다는 것과 정책 설정과는 무관하다는 것을 알리고 멈춘다. 로드맵을 잡지 않는다 |

### 1.5 의존 확인

아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/check_deps.py" entry --plugin-root "$SD" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 2 로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다. 로드맵을 잡지 않는다 |
| 그 밖 | 필요한 프로그램을 확인하지 못했다는 것과 종료 코드를 알리고 펜스 출력을 보인 뒤 멈춘다. 로드맵을 잡지 않는다 |

### 2. `@경로` 풀기와 진입 검사

받은 인자의 앞뒤 공백을 걷은 값이 `@` 로 시작하는 공백 없는 한 토큰이어야 한다. 아니면 인자는 결과물 경로 한 토큰(`@<경로>`)이라는 것과 받은 인자를 알리고 멈춘다. 로드맵을 잡지 않는다. `@` 를 뗀 경로를 감시줄 `root=` 기준 절대경로로 푼다. 그 경로에 큰따옴표 · `$` · 역따옴표 · `\` · 줄바꿈 · 제어 글자가 있으면 셸에 붙이지 않고 그 사실을 보이고 멈춘다 — 아래 펜스들은 이 경로를 큰따옴표 안에 넣는다. 이 절대경로가 아래 모든 펜스의 `<결과물 절대경로>` 다. audit · 상태 파일은 그 경로 끝의 `.md` 를 `.audit.md` · `.state.md` 로 바꾼 자리다.

아래 펜스의 자리표를 바꿔 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
BRIEF="<결과물 절대경로>"
case "$BRIEF" in ""|*"<"*) echo "[spec-distill] 진입 검사 입력 부재 — BRIEF 가 비었거나 자리표 그대로다(결과물 절대경로로 바꿔 다시 돌려라)." >&2; exit 2 ;; esac
python3 "$SD/scripts/roadmap_draft_entry.py" --brief "$BRIEF"
```

마지막 줄이 판결이다. 첫 줄(`raw-source:`)과 그 다음에 나올 수 있는 `intent-record: <절대경로>` 줄은 `## 1. 읽기` 에서 쓴다.

| 마지막 줄 | 동작 |
|---|---|
| `roadmap-entry: OK` | `## 1. 읽기` 로 간다 |
| `roadmap-entry: RESUME` | 아래 「다시 불렀을 때」 로 간다 |
| `roadmap-entry: STOP` | `roadmap-entry: STOP <사유>` 줄들을 고치지 않고 보이고 멈춘다. 사유가 분해됨 줄이 없다는 것이면 나눌지를 이 단계에서 묻지 않는다 — 나눌지는 컨텍스트 쌓기에서 정한다. 사유가 위험 줄 번호거나 분해됨 줄의 로드맵 경로나 자리면 결과물 쪽 결함이다 — 결과물을 고치지 않고, 경로나 자리도 위험 줄 번호와 같이 `## 되돌아가는 길` 의 둘째 갈래대로 길 둘을 보인다. 사유 가운데 결과물이나 audit 을 읽지 못했다는 것이 있거나, 앞머리 뒤의 사유가 레포 설정 오류나 내부 오류를 말하면(설정 파일을 읽지 못했다 · 모르는 키가 있다 · 내부 오류로 판정하지 못했다 따위), 로드맵 폴더가 링크를 거치거나, 의도 맞추기 기록에 문제가 있으면(기록 파일이 없다 · `type` 이 다르다 · 기록 경로가 작업 트리 밖이거나 링크를 거친다 따위) 다른 사유가 함께 있어도 위 갈래보다 먼저다 — 사유를 모두 보이고 멈추며 길 둘은 보이지 않는다. 로드맵 폴더가 링크를 거친 것은 결과물의 글이 아니라 폴더 배치 문제라고 알린다. 링크인지는 로드맵 자리 사유의 끝에 붙은 까닭이 `링크를 거친다 (<성분>)` 인지로 가른다 — 그 앞의 「경로가 작업 트리 밖이거나 링크를 거친다」 는 까닭이 무엇이든 붙는 머리말이다. |
| 판결 줄 없음 · 그 밖 | 출력을 그대로 보이고 멈춘다 |

**다시 불렀을 때.** 판결이 `RESUME` 이면 앞선 로드맵 잡기가 도중에 끊긴 것이다. `roadmap-entry: RESUME <무엇이 있는가>` 줄을 그대로 보이고 `AskUserQuestion` 하나로 하나를 고르게 한다. 갈래는 둘이다 — 「그 표에서 이어 간다」 · 「표를 버리고 처음부터」. 어느 갈래든 먼저 그 표로 형식을 가린다(비우기 전에) — 끝에 「지시 원문 범위」 칸이 있으면 새 형식이고, 이어 갈 때도 `## 3.` 앞에서 `## 2.` 의 원자료 사본 명령을 돌린다. 이어 갈 표에 그 칸이 없으면 옛 형식이다.

- 「그 표에서 이어 간다」 — `## 1. 읽기` 를 마친 뒤 그 표를 `## 3. 분해안 표` 의 화면으로 다시 보이고(그 절의 펜스로 수를 다시 센다) `## 4. 고치기 · 승인` 에서 승인을 다시 받는다.
- 「표를 버리고 처음부터」 — 상태 파일의 `## 분해안` 절을 비우고 `## 1. 읽기` 부터 간다. 버린 표나 새로 만들 로드맵이 새 형식이면 그 전에 `## 되돌아가는 길` 2 대로 지우고 `## 생성 기록` 도 비운다 — 생성기는 새 형식에서 사라진 과제의 파일을 지우지 않고 멈춘다. 둘 다 옛 형식이면 `## 생성 기록` 은 그대로 둔다 — 새 표로 생성할 때 그 기록의 파일만 덮어쓴다.

## 1. 읽기

진입 검사의 첫 줄에 따라 알린다 — `raw-source: FOUND <경로>` 면 원자료를 읽었다는 것과 그 경로를, `raw-source: LOST <사유>` 면 원자료를 찾지 못했다는 것과 그 사유를, `raw-source: NO-FRAMING` 이면 원자료가 없다는 것을 알린다. 다만 `NO-FRAMING` 다음에 `intent-record: <절대경로>` 줄이 있으면 그 의도 맞추기 기록이 원자료다 — 원자료가 없다고 하지 않고, 원자료를 읽었다는 것과 그 경로를 알린다. 이 알림은 막지 않는다.

결과물 전문 · audit · 상태 파일과, 찾았으면 원자료를 읽은 뒤에 표를 제안한다 — 원자료는 찾은 기록 파일의 세 절(`## 1. 원문` · `## 2. 질문 전체` · `## 6. 리뷰 결정` 의 사용자 문구)이다. 리뷰 결정 문구는 그렇게 정했다는 사실과 뜻까지만 읽고 낱말을 사용자의 글자로 인용하지 않는다. 닫힌 코드 블록 안에 있는 `## 6. 리뷰 결정` 절은 사용자의 결정으로 읽지 않는다. 원자료가 의도 맞추기 기록이면 읽을 절은 `## 원문` · `## 문답`(라운드마다의 `받은 답:` 블록) · `## 뒤 단계로 넘김` · `## 모델의 메모` 다 — 사용자의 말은 `## 원문` 절과 `받은 답:` 블록이고 그 밖의 줄은 모델의 글이다. 같은 세션에서 컨텍스트 쌓기에 이어 불렸어도 이 읽기부터 한다 — 기준은 결과물이다. 그 대화(조사 · 사용자 말)는 에픽 표를 짜는 보탬으로 쓴다. 대화에만 있고 결과물에 없는 것을 분해안에 쓰면 `## 2.` 의 근거 줄과 같은 자리(표 아래)에 `대화에서 온 근거: <에픽 번호> — <한 줄>` 줄로 밝힌다 — 표에 칸을 더하지 않는다.

## 2. 나누기 전 확인

**로드맵의 형식.** 사용자가 새 형식(`layout: team`)으로 해 달라고 말했을 때만 새 형식이다. 말하지 않았으면 옛 형식이고 묻지 않는다.

- 새 형식이면 에픽으로 묶기 전에 원자료 사본(`intent/original.md`)을 만든다 — 아래 펜스의 `cd` 줄을 `python3 "$SD/scripts/roadmap_write.py" original --brief "<결과물 절대경로>" --out "<로드맵 폴더 절대경로>"` 로 바꿔 먼저 돌린다. `<로드맵 폴더 절대경로>` 는 결과물 §7 의 `분해됨` 줄이 가리키는 `roadmap.md` 의 폴더다. 이미 있는 사본이 출처와 같으면 쓰지 않고 0 을 낸다. 0 이면 나온 줄을 보이고 사본을 줄 번호와 함께 읽는다. 0 이 아니면 사유 줄을 그대로 보이고, 풀기 전에는 표로 가지 않는다.

에픽으로 묶기 전에 결과물의 조사 근거(§4 · §5 의 `RC<n>` 줄)가 가리키는 고칠 자리를 연다 — 에픽마다 고칠 자리를 코드에서 열어 확인하고, 경로 예약에 그 근거를 함께 적는다. 막힌 에픽(`## 3.` 의 「아직 모르는 일」)은 고칠 자리를 열지 않고 경로 예약을 「없음」으로 둔다. 표의 경로 예약 칸에는 경로만 쓴다 — 스크립트가 그 칸을 경로 목록으로 읽는다. 근거는 표 아래에 에픽마다 한 줄로(에픽 번호 · 경로 · 열어 본 자리나 `RC<n>`) 적는다. 레포의 다른 로드맵은 아래 펜스가 낸다(`<root>` 는 감시줄의 `root=` 값). 로드맵마다 그 파일의 `경로 예약:` 칸을 읽어 다른 로드맵의 경로 예약과 겹치는지 본다 — 겹침은 막지 않고 알린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
cd "<root>" && python3 "$SD/scripts/control_plane.py" show
```

## 3. 분해안 표

3. **분해안 표.** 에픽 표를 제안한다. 칸은 기본 열하나다:

   | 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
   |---|---|---|---|---|---|---|---|---|---|---|

   - 번호는 `E<숫자>` 다(보기: `E1` · `E2`, 먼저 확인할 일도 E 로). 이미 도는 로드맵의 R · F · P 번호는 그대로 둔다. 가능하면 첫 에픽은 걷는 뼈대 — 가장 얇게 끝에서 끝까지 도는 에픽이다.
   - 종류는 셋이다 — 「묶음」(에픽 묶음 파일을 만든다) · 「브랜치 <설계문서 경로>」(묶음 없이 이미 있는 설계문서를 가리킨다) · 「결정」(브랜치 없이 로드맵 결정 기록으로 끝난다). 「결정」이면 브랜치 칸은 「없음」이다. 그 밖의 브랜치 칸은 `<branch_prefix><kebab>` — 접두는 `get branch_prefix`(`repo_defaults.py`)의 값이다.
   - 범위는 `한다 … / 안 한다 …`. 의존 · 경로 예약은 쉼표로 나열하고 없으면 「없음」. 빈 칸은 두지 않는다. 칸 안의 `|` 는 `\|` 로 쓴다.
   - 아직 모르는 일 — 결과물의 미정마다 「그 질문을 지금 적을 수 있는가」를 본다. 기본은 지금처럼 다 자르는 것이고, 실제로 막힌 일에만 아래를 쓴다.
     - 적을 수 있지만 막힌 일은 에픽으로 둔다. 범위의 「안 한다」 갈래 첫머리에 `막힘 — <무엇> 이 나올 때까지 시작하지 않는다` 를 적고 경로 예약은 「없음」이다. 막는 것이 이 로드맵의 다른 에픽이면 그 에픽을 의존 칸에도 적는다 — 상태 계산이 「대기」로 둔다. 다른 로드맵의 아직 없는 산출물이면 의존 칸에 적을 수 없으니 막힘 줄만으로 둔다.
     - 질문으로 적을 수 없는 미정은 에픽으로 쪼개지 않는다. 막는 앞 에픽이나 그 결과에 기대는 가장 가까운 에픽의 「안 한다」 갈래에 `미정 — <무엇>` 을 두고(갈래에 다른 항목이 있으면 ` · ` 로 잇는다 — 칸 안에 줄바꿈을 넣지 않는다), 그 미정의 열린 질문 번호도 그 에픽에 배정한다. 로드맵 결정 기록에는 적지 않는다.
     - 조사 에픽의 결과로 새 에픽이 생길 때만 범위 「한다」 갈래 끝에 `끝나면 <무엇> 을 다음 에픽으로 올린다` 를 적는다. 그 결과에 기대는 에픽이 이미 막힘 줄을 달았으면 겹쳐 쓰지 않는다 — 같은 일로 재분해가 두 번 열리지 않게.
     - 막힌 에픽과 「없음」 경로 예약은 `## 4.` 의 승인에서 표로 보인다 — 따로 묻지 않는다.
   - 배정 번호 — brief 에 쓸 모든 번호(확정 C · D, 열린 질문 OQ, 레포 근거 RC, steelman ST, 웹 «key», 위험 K, 발화 S)를 하나 이상의 에픽에 배정한다. 모든 에픽이 받드는 공통 제약은 여러 에픽에 넣는다. 묶음 없는 두 종류에는 발화(S)와 그 밖의 번호가 하나 이상씩 있어야 한다. 위험 K 는 결과물 §5 위험 줄에 박힌 번호다.
   - 받는 것 · 넘기는 것 — 에픽 사이 인터페이스다. 묶음 §7 에 이 두 칸이 글자 그대로 실린다.
   - 설계 흐름이 아닌 에픽(조사 · 측정 · 결정처럼 설계문서 대신 다른 산출물을 내는 일)이 하나라도 있으면 뒤에 선택 칸 여섯(크기 · 병렬 · 순서 이유 · 근거 · 흐름 · 산출물)을 더한 열일곱 칸으로 쓰고, 쓰지 않는 칸은 「없음」이다. 생성기는 「없음」이 아닌 선택 칸을 에픽 블록에 `- <칸>: <값>` 줄로 쓴다.
   - 흐름 · 산출물 칸의 뜻은 `${CLAUDE_PLUGIN_ROOT}/references/roadmap-ontology.md` 의 에픽 · 산출물 행이다. 조사 에픽은 종류 「묶음」에 `흐름` 「조사 — <단계 한 줄>」, `산출물` 에 결과 파일의 레포 상대경로를 쓴다 — 리더가 그 칸을 읽어 설계문서 대신 산출물을 내는 흐름으로 간다. 「결정」은 산출물 없이 로드맵 결정 기록으로 끝나는 일이다.

   - 새 형식이면 표의 맨 끝에 「지시 원문 범위」 칸을 더한다. 에픽마다 맡는 `intent/original.md` 의 줄 범위를 `<첫 줄>–<끝 줄>` 로 적고, 여럿이면 ` · ` 로 잇는다. 「결정」 행은 「없음」이다. 종류 「브랜치」 는 쓰지 않는다 — 설계문서가 이미 있어도 「묶음」이다.

   표를 상태 파일 본문의 `## 분해안` 절에 위 머리 그대로 적는다 — 처음 적을 때 표 아래에 `고친 횟수: 0` 한 줄을 둔다. 적은 뒤, 승인 질문 전에 아래 펜스를 돌려 `roadmap-table:` 줄과 그 아래 목록을 고치지 않고 보인다 — 미배정 번호와 고아 발화는 모델이 세지 않는다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
BRIEF="<결과물 절대경로>"
case "$BRIEF" in ""|*"<"*) echo "[spec-distill] 표 세기 입력 부재 — BRIEF 가 비었거나 자리표 그대로다(결과물 절대경로로 바꿔 다시 돌려라)." >&2; exit 2 ;; esac
python3 "$SD/scripts/roadmap_write.py" check --brief "$BRIEF" --audit "${BRIEF%.md}.audit.md" --plan-table "${BRIEF%.md}.state.md"
```

   - 새 형식이면 `check` 줄 끝에 `--layout team --out "<로드맵 폴더 절대경로>"` 를 더한다. 셈 줄 뒤에 나오는 에픽마다의 원문과 맡지 않은 줄을 승인 질문 앞에서 표와 함께 보인다.
   - `roadmap-table: OK …` 면 승인 질문으로 간다.
   - `roadmap-table: FAIL …` 이면 그 줄과 목록을 보인 채 승인 질문으로 간다.
   - 첫 줄이 `brief-risk: FAIL 못 읽었다: <사유>` 면 사유를 보이고 멈추고, 그 밖의 `brief-risk: FAIL` 은 결과물 쪽 결함이라 `## 되돌아가는 길` 의 둘째 갈래로 간다. `roadmap-table: UNKNOWN <사유>` 는 표의 결함이다 — 표의 꼴을 고친 뒤 다시 돌린다. 사유가 원자료 사본을 읽지 못한 것이면 표는 두고 `## 2.` 의 `original` 을 다시 돌린다.
   - rc 2 는 사용법 오류다 — 펜스가 글자 그대로인지 맞춘 뒤 한 번만 다시 돌리고, 또 rc 2 면 출력을 보이고 멈춘다.

## 4. 고치기 · 승인

4. **고치기 · 승인.** 이 결정에 필요한 배경을 질문과 함께 보인다(`${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md` 「다른 다섯 자리」). `AskUserQuestion` 하나로 하나를 고르게 한다. 갈래는 셋이다 — 「승인」 · 「고치기」 · 「spec 하나로」. 고친 횟수는 `## 분해안` 절 안의 `고친 횟수: <n>` 한 줄에 센다 — 「고치기」 로 새 표를 적을 때마다 1 을 더한다. 세 번 고칠 때마다 계속 고칠지 묻고(갈래: 「계속 고친다」 · 「지금 표로 승인」 · 「spec 하나로」) 자동으로 끝내지 않는다. 「고치기」 면 고친 표를 `## 분해안` 절에 다시 적고 `## 3.` 의 펜스로 다시 센 뒤 이 질문으로 돌아온다. 「spec 하나로」 면 `## 되돌아가는 길` 의 첫 갈래로 간다.
5. **기록.** 승인되면 상태 파일 `## 분해안` 절의 표 아래에 `승인: 「<사용자가 고른 옵션 또는 말>」` 한 줄을 둔다. 이 글은 상태 파일과 로드맵에 실려 커밋되므로, 적기 전에 token · key · credential 로 보이는 값은 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다. 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾼다. 그 밖의 글자는 바꾸지 않는다. 로드맵 폴더는 `<roadmaps_dir><YYYY-MM-DD>-<주제 또는 주제-HHMM>/` 다(`roadmaps_dir` 은 레포 설정의 로드맵 폴더) — 폴더 이름은 brief 파일 이름(`<줄기>.md`)에서 끝의 `-context.md`(옛 꼴 줄기면 옛 `-interview.md`)를 뗀 것, 곧 brief 파일 이름의 날짜 · 주제 부분 그대로다. 결과물 §7 첫 줄의 `분해됨 — <로드맵 경로>` 는 앞 단계가 이 폴더의 `roadmap.md` 로 이미 썼다.

## 5. 생성

표가 승인된 뒤에만 생성기를 돌린다. 펜스의 `--out` 폴더는 `## 4.` 5 의 로드맵 폴더다. 펜스의 `<결과물 절대경로>` 자리에는 진입 단계 2 에서 푼 절대경로를 넣는다 — 생성기에 넘기는 레포 상대경로는 펜스가 git 에서 얻는다. 제목과 승인 원문은 각자의 heredoc 자리에 따옴표로 감싸지 않고 글자 그대로 넣는다(승인 원문은 `## 4.` 5 에서 비밀값을 가린 글이다). 제목에 줄바꿈이 있으면 넣지 말고 멈춰 그 사실을 사용자에게 보인다. 넣는 글에 그 자리의 구분 줄(`DEVBREW_ROADMAP_TITLE_EOF` · `DEVBREW_ROADMAP_APPROVAL_EOF`)과 똑같은 줄이 있으면 그 자리의 여는 줄과 닫는 줄의 구분자를 글에 없는 다른 낱말로 함께 바꾼다. 생성기는 말 하나를 한 줄로만 받는다 — 승인 원문이 여러 줄이거나 말이 여럿이면 `AF1=` 줄부터 그 닫는 구분 줄까지를 줄마다 `AF2` · `AF3` … 으로 하나씩 더하고, `--approval="$(cat "$AF<k>")"` 를 하나씩 붙인다. 펜스 줄과 더하는 `AF<k>` 줄은 맨 앞 칸에서 시작한다. 새 형식이면 펜스의 `create` 에 `--layout team` 을 더한다:

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
RMDIR="$(python3 "$SD/scripts/repo_defaults.py" get roadmaps_dir)" || RMDIR=""
[ -n "$RMDIR" ] || { echo "[spec-distill] 로드맵 폴더를 정하지 못했다 — 위 줄의 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
BRIEF_REL="$(git -C "$(dirname -- "<결과물 절대경로>")" -c core.quotePath=false ls-files --full-name -- "<결과물 절대경로>")"
[ -n "$BRIEF_REL" ] || { echo "[spec-distill] 결과물의 레포 상대경로를 git 에서 얻지 못했다(커밋되지 않았거나 레포 밖이다) — 진입 검사부터 다시 돈다" >&2; exit 1; }
IFS= read -r title <<'DEVBREW_ROADMAP_TITLE_EOF'
<주제 한 줄>
DEVBREW_ROADMAP_TITLE_EOF
AD="$(mktemp -d "${TMPDIR:-/tmp}/roadmap-approval.XXXXXX")" || { echo "[spec-distill] 승인 원문 임시 폴더를 만들지 못했다" >&2; exit 1; }
trap 'rm -rf -- "$AD"' EXIT
AF1="$AD/1"
cat > "$AF1" <<'DEVBREW_ROADMAP_APPROVAL_EOF'
<승인 원문>
DEVBREW_ROADMAP_APPROVAL_EOF
c_rc=0
python3 "$SD/scripts/roadmap_write.py" create --brief "$BRIEF_REL" \
  --audit "${BRIEF_REL%.md}.audit.md" --plan-table "${BRIEF_REL%.md}.state.md" \
  --out "${RMDIR}<YYYY-MM-DD>-<주제 또는 주제-HHMM>/" --title="$title" \
  --date "<YYYY-MM-DD>" --approval="$(cat "$AF1")" || c_rc=$?
exit "$c_rc"
```

rc 0 이면 나온 `[spec-distill]` 줄을 그대로 보이고 `## 6. 커밋` 으로 간다. 생성기는 상태 파일에 `## 생성 기록` 절을 남긴다 — 실패해 표를 고친 뒤 다시 도는 것과 끊긴 뒤 이어 가며 도는 것은 같은 생성 기록 위에서 그 기록의 파일만 덮어쓴다(새 형식에서 과제가 줄었으면 아래 rc 1 갈래). rc 1 이면 사유 줄을 그대로 보이고 사유로 가른다 — 생성기가 이번에 만든 파일은 이미 지워졌고 미리 있던 파일은 그대로다.

- 사유가 `unassigned` · `orphans` · `unknown_ids` 이거나 `brief 에서 줄을 찾지 못한 번호` 면 표를 고친다. `unknown_ids` 는 표가 brief 에 없는 번호(지운 위험의 K 등)를 배정한 것이다 — 표에서 그 번호를 뺀다. `brief 에서 줄을 찾지 못한 번호` 면 그 번호를 brief 에서 찾아 가른다 — brief 에 없으면 `unknown_ids` 와 같이 표에서 뺀다. brief 에 있으면 생성기가 그 줄을 읽지 못한 것이다(생성기의 빈틈) — 표를 고치지 않고 그 번호와 사유를 그대로 보이고 아래 「표로 고칠 수 없는 사유」 처럼 멈춘다. 고칠 번호를 보이고 `## 3.` · `## 4.`(표 고치기 · 승인)로 그 번호를 배정한 뒤 이 절의 명령을 돌린다.
- 사유가 `brief §5 위험 줄 가운데 K 번호가 없는 줄이 있다` 나 `brief §5 위험 줄의 K 번호가 겹친다` 면 표가 아니라 결과물 쪽 결함이다 — 결과물을 고치지 않고 `## 되돌아가는 길` 의 둘째 갈래로 간다.
- 사유가 `생성 기록에 있는데 이번 표에 없는 과제의 파일이 남아 있다` 면(새 형식) 승인된 표에서 뺀 과제다. 사유에 나온 파일을 지우고, 그 과제의 `jobs/<번호>/` 에 `results/.gitkeep` 만 남았으면 그 폴더도 지운 뒤 이 절의 명령을 다시 돌린다. 다른 파일이 있으면 지우지 않고 그 경로를 보이고 멈춘다.
- 표로 고칠 수 없는 사유(생성기가 만들지 않은 파일의 덮어쓰기 거부 · 못 읽는 파일 — 상태 파일 포함)면 사유를 그대로 보이고 멈춘다. 승인된 표는 상태 파일 `## 분해안` 절에 남아, 사유를 고친 뒤 다시 부르면 그 표에서 이어 갈 수 있다(커밋 펜스는 돌리지 않는다).
- rc 2 는 사용법 오류다(작업 트리 밖 경로 · `--audit` 짝 불일치 · 날짜 꼴). 사유를 보이고, 인자가 이 절의 명령과 글자 그대로인지 맞춘 뒤 한 번만 다시 돌린다. 또 rc 2 면 위의 고칠 수 없는 사유와 같이 멈춘다.

생성이 끝난 뒤 에픽 하나의 설계를 리더 없이 여는 줄(리더를 껐거나 사용자가 그 에픽을 자기 세션에서 따로 진행하겠다고 할 때)을 써야 하면 아래 파일을 Read 로 읽고 그 줄의 자리표를 채워 쓴다 — 그 밖에는 읽지 않는다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/epic-handoff.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

## 6. 커밋

새 형식이면 펜스를 돌리기 전에 아래 파일을 Read 로 읽고 따른다. 그 파일이 펜스의 `GUIDE` · `HB` 에 넣을 값을 정한다. 끊겼다 이어 가며 커밋할 때도 같다. 옛 형식이면 읽지 않고 두 값을 비워 둔다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/handbook-lines.md
```

위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

생성이 rc 0 으로 끝난 뒤 펜스의 자리표를 바꿔 한 번 돌리고, 나온 `[spec-distill]` 줄을 그대로 보인다. 커밋 펜스가 결과물 §7 의 `분해됨 — <로드맵 경로>` 줄에서 로드맵 폴더를 도출해 상태 파일과 한 커밋에 넣는다. 커밋하지 않으면 사유와 손으로 커밋할 목록을 낸다. 결과물의 원자료를 알면(`## 7.` 의 PR 본문 펜스처럼 `raw_source.py locate` 가 `FOUND` 를 내고 seed 경로는 상태 파일의 `seed:` 값이다) 아직 커밋되지 않은 framing 기록 · seed 도 그 목록에 댄다. 상태 파일의 `intent_record:` 값이 가리키는 의도 맞추기 기록도 같다.

<!-- roadmap-commit:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
BRIEF="<결과물 절대경로>"
GUIDE=""
HB=""
case "$BRIEF" in ""|*"<"*) echo "[spec-distill] 커밋 입력 부재 — BRIEF 가 비었거나 자리표 그대로다(결과물 절대경로로 바꿔 다시 돌려라)."; exit 0 ;; esac
cwd_l="$(pwd -L)"
case "$BRIEF" in "$cwd_l"/*) BRIEF="$(pwd -P)/${BRIEF#"$cwd_l"/}" ;; esac
case "$GUIDE" in "$cwd_l"/*) GUIDE="$(pwd -P)/${GUIDE#"$cwd_l"/}" ;; esac
case "$HB" in "$cwd_l"/*) HB="$(pwd -P)/${HB#"$cwd_l"/}" ;; esac
stem="${BRIEF%.md}"
STATE_F="${stem}.state.md"
FILES="${STATE_F}"
NO="[spec-distill] 커밋하지 않았다 —"
H="확인한 뒤 직접 커밋하라:"
top="$(git -C "$(dirname -- "$BRIEF")" rev-parse --show-toplevel 2>/dev/null)" || top=""
if [ -z "$top" ]; then
  why="$(LC_ALL=C git -C "$(dirname -- "$BRIEF")" rev-parse --show-toplevel 2>&1 >/dev/null | LC_ALL=C tr '\n' ' ')" || :
  case "$why" in
    *"not a git repository (or any "*) echo "${NO} git 저장소가 아니다. ${H} ${FILES}" ;;
    *) echo "${NO} 작업 트리를 확인하지 못했다 — ${why:-git 이 말을 내지 않았다}. ${H} ${FILES}" ;;
  esac
  exit 0
fi
python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$BRIEF" --root "$top" || { echo "${NO} 결과물이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다(위 사유). ${H} ${FILES}"; exit 0; }
r7="$(sed -n '/^## 7\./,${/^## 7\./d;/^## /q;s/^[[:space:]]*\(- \)\{0,1\}`\{0,1\}//;/^분해됨 — /{s/^분해됨 — //;s/`.*$//;s/[[:space:]]*$//;p;q;};}' "$BRIEF" 2>/dev/null)" || r7=""
r7_of="결과물 §7 의"
no_r7="결과물 §7 의 분해됨 줄에 로드맵 경로가 없다"
NEW_B=""
NEW_A=""
if [ -z "$r7" ]; then
  pv="$(python3 "$SD/scripts/single_roadmap.py" --root "$top" path --brief "$BRIEF")" || :
  case "$pv" in
    "roadmap-path: NAMED "*)
      r7="${pv#roadmap-path: NAMED }"
      r7_of="결과물 이름에서 얻은"
      b_st="$(git -C "$top" status --porcelain --untracked-files=all -- "$BRIEF" 2>/dev/null)" || b_st=""
      a_st="$(git -C "$top" status --porcelain --untracked-files=all -- "${stem}.audit.md" 2>/dev/null)" || a_st=""
      case "$b_st" in "??"*|A*)
        NEW_B="$BRIEF" ;;
      esac
      case "$a_st" in "??"*|A*)
        NEW_A="${stem}.audit.md" ;;
      esac ;;
    "roadmap-path: SPLIT") ;;
    *) [ -z "$pv" ] || printf '%s\n' "$pv"; no_r7="로드맵 폴더를 얻지 못했다(위 사유)" ;;
  esac
fi
[ -n "$r7" ] || { echo "${NO} ${no_r7}. ${H} ${FILES}"; exit 0; }
case "$r7" in "$cwd_l"/*) r7="$(pwd -P)/${r7#"$cwd_l"/}" ;; esac
case "$r7" in /*) ;; *) r7="${top}/${r7}" ;; esac
RDIR="$(dirname -- "$r7")"
FILES="${RDIR} · ${STATE_F}${NEW_B:+ · ${NEW_B}}${NEW_A:+ · ${NEW_A}}"
python3 "$SD/scripts/repo_defaults.py" check-path roadmaps_dir "$RDIR" --root "$top" || { echo "${NO} ${r7_of} 로드맵 폴더가 정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다(위 사유). ${H} ${FILES}"; exit 0; }
[ -d "$RDIR" ] || { echo "${NO} ${r7_of} 로드맵 폴더가 없거나 폴더가 아니다(${RDIR}). ${H} ${FILES}"; exit 0; }
python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$BRIEF" "$STATE_F" "$RDIR" || { echo "${NO} 결과물 · 상태 파일 · 로드맵 폴더 중 작업 트리 밖이거나 링크를 거치는 경로가 있다(위 사유). ${H} ${FILES}"; exit 0; }
[ -z "$NEW_A" ] || python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$NEW_A" || { echo "${NO} audit 이 작업 트리 밖이거나 링크를 거치는 경로다(위 사유). ${H} ${FILES}"; exit 0; }
[ -n "$(git -C "$top" ls-files --cached --others --exclude-standard -- "$RDIR")" ] || { echo "${NO} 로드맵 폴더에 커밋할 파일이 없다(${RDIR}). ${H} ${FILES}"; exit 0; }
python3 "$SD/scripts/repo_defaults.py" roadmap-check "$r7" --root "$top" || { echo "${NO} ${r7_of} 로드맵이 로드맵 꼴인지 확인하지 못했거나 아니다(위 사유). ${H} ${FILES}"; exit 0; }
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "${NO} 기본 브랜치를 판정하지 못했다(위 사유). ${H} ${FILES}"; exit 0; }
# 새 형식이면 로드맵 폴더 밖의 공통 문서 가운데 기본 브랜치에 없는 것도 넣는다. 옛 형식이면 빈 목록이다.
common="$(python3 "$SD/scripts/roadmap_write.py" common-docs --for-commit --roadmap "$r7" --base "refs/remotes/origin/${def}")" || { echo "${NO} 함께 커밋할 파일을 정하지 못했다(위 사유). ${H} ${FILES}"; exit 0; }
RMS="${RDIR%/*}"
DL=""
DW=""
DH=""
other=""
p=""
while IFS= read -r p; do
  case "${p:+${top}/${p}}" in
    "") ;;
    "${RMS}/leader/CLAUDE.md")
      DL="${RMS}/leader/CLAUDE.md" ;;
    "${RMS}/worker/CLAUDE.md")
      DW="${RMS}/worker/CLAUDE.md" ;;
    "${RMS}/HANDBOOK.md")
      DH="${RMS}/HANDBOOK.md" ;;
    *) other="$p" ;;
  esac
done <<DEVBREW_COMMON_EOF
${common}
DEVBREW_COMMON_EOF
[ -z "$other" ] || { echo "${NO} 공통 문서 목록에 이 펜스가 모르는 경로가 있다(${other}). ${H} ${FILES}"; exit 0; }
if [ -n "$HB" ]; then
  [ "$HB" = "${RMS}/HANDBOOK.md" ] || { echo "${NO} HB 가 이 로드맵 폴더들의 HANDBOOK.md 가 아니다(${HB}). ${H} ${FILES}"; exit 0; }
  DH="${RMS}/HANDBOOK.md"
fi
FILES="${FILES}${DL:+ · ${DL}}${DW:+ · ${DW}}${DH:+ · ${DH}}${GUIDE:+ · ${GUIDE}}"
case "$GUIDE" in ""|/*) ;; *) echo "${NO} 지시 파일 경로가 절대경로가 아니다(${GUIDE}). ${H} ${FILES}"; exit 0 ;; esac
[ -z "$GUIDE" ] || [ -f "$GUIDE" ] || { echo "${NO} 지시 파일이 없거나 파일이 아니다(${GUIDE}). ${H} ${FILES}"; exit 0; }
python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$RDIR" ${DL:+"$DL"} ${DW:+"$DW"} ${DH:+"$DH"} ${GUIDE:+"$GUIDE"} || { echo "${NO} 공통 문서 · 지시 파일 가운데 작업 트리 밖이거나 링크를 거치는 경로가 있다(위 사유). ${H} ${FILES}"; exit 0; }
b_rc=0
cur="$(git -C "$top" branch --show-current)" || b_rc=$?
[ "$b_rc" -eq 0 ] || { echo "${NO} 현재 브랜치를 읽지 못했다(git rc ${b_rc} · 위 사유). ${H} ${FILES}"; exit 0; }
[ -n "$cur" ] || { echo "${NO} 지금 브랜치 위가 아니다(detached HEAD). ${H} ${FILES}"; exit 0; }
[ "$cur" != "$def" ] || { echo "${NO} 지금 기본 브랜치(${def})에 있다. ${H} ${FILES}"; exit 0; }
st="$(git -C "$top" status --porcelain --untracked-files=all -- "$RDIR" "$STATE_F" ${NEW_B:+"$NEW_B"} ${NEW_A:+"$NEW_A"} ${DL:+"$DL"} ${DW:+"$DW"} ${DH:+"$DH"} ${GUIDE:+"$GUIDE"} 2>/dev/null)" || st="?"
if [ -z "$st" ] && git -C "$top" ls-files --error-unmatch -- "$STATE_F" "$RDIR" ${DL:+"$DL"} ${DW:+"$DW"} ${DH:+"$DH"} ${GUIDE:+"$GUIDE"} >/dev/null 2>&1; then
  echo "[spec-distill] 로드맵 폴더 · 상태 파일은 이미 커밋돼 있다 — $(git -C "$top" rev-parse --short HEAD) (${cur})${common:+ · 공통 문서도}"
  exit 0
fi
[ -z "${NEW_B}${NEW_A}" ] || echo "[spec-distill] 아직 커밋된 적 없는 결과물 · audit 을 같은 커밋에 넣는다: ${NEW_B}${NEW_B:+${NEW_A:+ · }}${NEW_A}"
c_rc=0
git -C "$top" add -- "$RDIR" "$STATE_F" ${NEW_B:+"$NEW_B"} ${NEW_A:+"$NEW_A"} ${DL:+"$DL"} ${DW:+"$DW"} ${DH:+"$DH"} ${GUIDE:+"$GUIDE"} || c_rc=$?
[ "$c_rc" -ne 0 ] || git -C "$top" commit -q --only -m "docs(roadmap): $(basename -- "$RDIR") 로드맵 · 분해안" -- "$RDIR" "$STATE_F" ${NEW_B:+"$NEW_B"} ${NEW_A:+"$NEW_A"} ${DL:+"$DL"} ${DW:+"$DW"} ${DH:+"$DH"} ${GUIDE:+"$GUIDE"} || c_rc=$?
if [ "$c_rc" -ne 0 ]; then
  echo "${NO} 커밋이 실패했다(rc ${c_rc}). ${H} ${FILES}"
else
  echo "[spec-distill] 로드맵 폴더 · 상태 파일을 커밋했다 — $(git -C "$top" rev-parse --short HEAD) (${cur}). 이 커밋에 든 파일:"
  git -C "$top" -c core.quotePath=false show --format= --name-only HEAD | sed 's/^/  - /'
fi
```
<!-- roadmap-commit:end -->

## 7. PR 과 머지 · 리더 줄

커밋 뒤 PR 을 열고 머지를 묻는 걸음은, 들어갈 때 아래 파일을 Read 로 읽어 그대로 따른다. 그 파일이 말하는 「아래 리더 줄」 은 이 절의 「리더 줄」 블록이다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/roadmap-draft/references/pr-merge.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

**리더 줄 — 로드맵 PR 이 머지된 뒤**

`/spec-distill:epic-conductor <roadmap-path>`

이 줄이 리더를 부르는 명령이다 — 리더가 이 세션에서 로드맵의 에픽들을 끝까지 이끈다. `<roadmap-path>` 는 로드맵의 절대경로로 치환한다 — 치환하지 못하면 줄을 노출하지 않는다 — 줄을 만들지 못한 사유와, `/spec-distill:epic-conductor` 를 인자 없이 부르면 로드맵을 찾는다는 것을 알린 뒤 멈춘다. 머지가 확인되고 원격을 받은 턴에는 이 줄을 보이지 않고 같은 인자로 리더를 부른다 — 그 턴에만이고, 부르지 않는 갈래(기타 칸 「`/new` 후」 등)는 머지 절차 글의 「머지 뒤」 가 적는다. 치환하지 못하면 그 턴에도 부르지 않는다.

## 되돌아가는 길

결과물은 앞 단계만 고친다 — 이 단계가 결과물에서 손대는 것은 「spec 하나로」 를 골랐을 때 §7 의 `분해됨` 줄을 지우는 것 하나뿐이다.

- **「spec 하나로」 를 고르면**(`## 4.` 의 두 질문, 또는 아래 둘째 갈래에서 사용자가 그 길을 말하면) 차례로 간다.
  1. 리더로 넘길 수 있는 레포인지 본다. 첫 줄이 `leader-usable: YES` 가 아니면 2 로 간다.

     ```bash
     SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
     python3 "$SD/scripts/single_roadmap.py" usable
     ```

     `YES` 면 위험 줄 번호를 잰다 — 이 일도 로드맵 생성기를 지나고, 생성기가 번호를 거절해도 이 단계는 결과물을 고치지 않는다.

     ```bash
     SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
     BRIEF="<결과물 절대경로>"
     python3 "$SD/scripts/roadmap_write.py" check --brief "$BRIEF" --audit "${BRIEF%.md}.audit.md"
     ```

     - `brief-risk: OK` — 2 로 간다.
     - `brief-risk: FAIL 못 읽었다: <사유>` 거나 판결 줄이 없으면 — 아무것도 지우거나 커밋하지 않고, 받은 출력을 보이고 멈춘다.
     - 그 밖의 `brief-risk: FAIL <사유>` — 아무것도 지우거나 커밋하지 않고, 사유와 다음에 칠 줄 `/spec-distill:context-build @<결과물 절대경로>` 를 보이고 멈춘다. 그 자리표를 바꾸지 못하면 사유만 보인다.
  2. 생성이 이미 성공했으면(상태 파일에 `## 생성 기록` 이 있다) `## 생성 기록` 에 적힌 파일을 지운다 — 기록 밖의 파일은 건드리지 않는다. 새 형식의 예외 하나 — 기록에 있던 과제마다 로드맵 폴더의 `jobs/<번호>/` 에 `results/.gitkeep` 만 남았으면 그 폴더도 지운다. 다른 파일이 있으면 지우지 않고 그 경로를 알린다. 새 형식에서 기록에 없는 파일(로드맵 폴더의 `RULES.md` · `.gitattributes` · `intent/original.md` 와, 로드맵 폴더들 바로 아래의 역할 문서 둘 · `HANDBOOK.md`)은 남는다. 6 에서 하나짜리 로드맵을 만들면 그대로 쓰인다.
  3. 결과물 §7 의 `분해됨 — <로드맵 경로>` 줄을 지운다. 로드맵을 이미 커밋한 뒤(기본 브랜치에 머지되기 전)에 다시 불러 취소하는 것이면 상태 파일의 두 절(`## 분해안` · `## 생성 기록`)도 비운다.
  4. 구조 게이트를 다시 돌린다. 통과하지 않으면 사유를 보이고 멈춘다 — 결과물을 더 고치지 않는다.

     ```bash
     SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
     python3 "$SD/scripts/check_brief.py" gate "<결과물 절대경로>"
     ```

  5. 한 커밋에 넣는다 — 결과물과, 바뀌었으면 상태 파일과 2 에서 지운 파일(커밋돼 있던 것 — 새 형식의 `.gitkeep` 도). 로드맵을 커밋한 뒤의 취소면 생성 기록의 파일 지우기 · 상태 파일의 두 절 비우기 · `분해됨` 줄 지우기를 한 커밋에 넣는다. 제목은 `docs(roadmap): <로드맵 폴더 이름> 나누지 않기로` 다. 경로를 정해 `git add -- <경로들>` 과 `git commit -q --only -m "<제목>" -- <같은 경로들>` 로 커밋한다 — 이미 stage 된 다른 파일을 끌어들이지 않는다. 지금 기본 브랜치 위거나 detached HEAD 면 커밋하지 않고, 커밋하지 않았다는 것과 사유, 확인한 뒤 직접 커밋할 경로들을 알린다.
  6. 1 의 판결대로 간다.
     - `leader-usable: YES` — 같은 턴에 아래 파일을 Read 로 읽고, 같은 결과물로 「컨텍스트 쌓기를 거친 일」 의 「만들기」 부터 따른다. 새 형식이면 거기서 부르는 `single_roadmap.py make` 에 `--layout team` 을 더한다. 로드맵 PR 의 머지는 늘 묻는다. 결과물에 나누는 것을 전제한 확정 항목이 남아 있어도 고치지 않는다 — 리더가 첫 설계 질문에서 묻는다. 5 에서 커밋하지 못했으면 만들지 않고 그 파일의 「되지 않을 때」 로 간다. 7 은 하지 않는다.
       ```
       Read ${CLAUDE_PLUGIN_ROOT}/references/single-roadmap.md
       ```
     - `leader-usable: NO <이유>` 거나 그 줄이 없으면 — 로드맵을 만들지 않는다. 그 이유(줄이 없으면 받은 출력)를 보인다. 새 형식이면 2 에서 남는다고 한 파일 가운데 기본 브랜치에 없는 것의 경로도 보여 지울지 사용자가 정하게 한다. `HANDBOOK.md` 를 지우면 지시 파일에 넣은 가져오는 줄(`@<HANDBOOK 경로>`)도 지운다. 그 뒤 7 로 간다.

  7. 나누지 않은 일의 다음 단계 줄을 낸다 — 컨텍스트 쌓기가 리더로 넘기지 않는 일에 내는 줄과 같은 글이다:

     > `@<brief-path> 이 context brief 로 Skill superpowers:brainstorming 을 시작하라. 시작하기 전에 ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md 의 ## brainstorming 지시 절을 읽고 그 지시를 따른다 — 그 파일의 플러그인 루트 변수는 ${CLAUDE_PLUGIN_ROOT} 로 읽는다. 읽지 못하면 추측하지 말고 멈춰 보고한다.`

     `@<brief-path>` 는 결과물 절대경로로, 줄 안의 `${CLAUDE_PLUGIN_ROOT}` 는 이 플러그인의 절대경로로 바꿔 보인다. 바꾸지 못한 자리표가 남으면 그 줄을 보이지 않고 사유만 보인 뒤 멈춘다. 그 줄을 입력하라고 알리고 턴을 끝낸다 — 같은 턴에서 brainstorming 을 부르지 않는다.
- **결과물에서 모자란 것을 보거나**(조사가 더 필요하다 등) **생성기가 결과물 쪽 결함으로 실패하면**(진입 검사의 위험 줄 번호 멈춤 · 진입 검사의 로드맵 경로 · 자리 멈춤 · `## 3.` 의 `brief-risk: FAIL` · `## 5.` 의 위험 줄 사유 — 커밋 전 검사를 거치지 않은 옛 결과물 등): 결과물을 고치지 않고 그 사실을 보이고 멈춘다. 진입 검사의 사유에 결과물이나 audit 을 읽지 못했다는 것이나 레포 설정 오류 · 내부 오류를 말하는 것, 로드맵 폴더가 링크를 거친다는 것(진입 검사 표의 기준), 의도 맞추기 기록의 문제가 섞여 있으면 이 갈래가 아니다 — 사유를 모두 보이고 멈추며 아래 길 둘은 보이지 않는다. 끝난 컨텍스트 쌓기는 다시 이을 수 없다. 사용자가 고를 길은 둘이다 — 「spec 하나로」 · 그 결과물을 입력으로 새 `/spec-distill:context-build` 를 시작한다(`/spec-distill:context-build @<결과물 절대경로>`) — `<결과물 절대경로>` 를 바꾸지 못하면 새 `/spec-distill:context-build` 줄을 보이지 않고 사유만 보인다. 사용자가 「spec 하나로」 를 말하면 위 첫 갈래로 간다.
