## 컨텍스트 쌓기 상태 파일

이 파일은 진입 판결대로 상태 파일을 만들거나, 하던 일을 이을 자리를 정한다.

- **시작에 필요한 것** — SKILL 3.6 펜스의 출력(마지막 줄의 판결과 그 앞의 줄)과 「풀린 입력」.
- **끝나는 조건** — 새 일은 상태 파일을 만들었다(`NEW` 면 첫 라운드에서 주제를 정한 뒤다). 하던 일은 이을 자리를 정했거나, 그만두기로 해 턴을 끝냈다.
- **다음으로 갈 곳** — SKILL 의 `## 라운드 규약`. 마무리 도중에 끊긴 일은 라운드로 돌아갈 일이면 거기로, 결과 문서를 다시 쓸 일이면 `finishing.md` 로, 그 밖에는 `finishing-review.md` 의 `### 이어서 들어왔을 때` 로 간다.

이 컨텍스트 쌓기의 진행 기록(frontmatter 스키마 · `## R<n>` 라운드 기록 · 조사 원문 · `## audit §2 대기 줄`)은 작업 트리의
의도 폴더(`intent_dir`)의 `<날짜>-<주제>-context.state.md` 한 파일에 산다(옛 꼴 상태 파일로 이어 온 일은 그 파일의 폴더 · 줄기 그대로). brief · audit 는 같은 줄기로 옆에 놓인다
(`<줄기>.md` · `<줄기>.audit.md`). 작업 트리 안이라 `Write` · `Edit` 로 고친다.

### 진입 판결

SKILL 진입 단계 3.6 펜스의 마지막 줄이 판결이다(`REJECT` 는 SKILL 이 멈춘다). 각 행의 절차는 아래 절들에 있다. 판결 앞 표준 오류에 「진입 인자의 머리를 읽지 못했다」 줄이 나오면 그 줄을 보이고, 인자가 기록 · seed 인지 확인하지 못했다는 것을 알린 뒤 판결대로 간다. 「옛 진행 기록이 있는지 확인하지 못했다」 줄이 나오면 그 줄을 보이고 판결대로 간다 — `NEW` 여도 옛 진행 기록이 없다고 확인한 것이 아니다.

| 판결 | 동작 |
|---|---|
| `context-state: RESUME <경로>` | 그 상태 파일로 이어 간다. 판결 앞에 `brief:` 줄이 있으면 무엇이든 쓰기 전에 `### 마무리 도중에 끊긴 일` 의 1 부터 한다 |
| `context-state: ASK` | 이어 감/새로 시작을 묻는다 |
| `context-state: LEGACY <경로>` | 옛 진행 기록을 docs 로 옮긴 뒤 이어 간다 |
| `context-state: NEW` | 첫째로 「풀린 입력」의 머리를 본다 — `type: intent-seed`(옛 기록은 `interview-seed`)면 붙여 넣은 옛 seed 다. 첫 라운드도 워크트리 질문도 상태 파일도 없이 「옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. 이미 시작한 일이면 그 상태 파일의 경로로 부른다」 를 보이고 멈춘다. 아니면 첫 라운드에서 주제를 정한 직후 상태 파일을 만든다 |
| `context-state: NEW-RECORD <주제> record=<경로>` | 의도 맞추기 기록으로 시작한다 — 상태 파일을 첫 라운드 전에 만든다. 주제는 판결의 것이다 |

### 더 읽을 파일

셋 다 `Read` 줄은 SKILL 의 `## 흐름과 읽을 파일` 에 있다.

- **의도 맞추기 기록을 받았을 때** — 「풀린 입력」(이어 가면 상태 파일의 `## 풀린 입력` 블록)의 머리에 `type: intent-record` 가 있거나 상태 파일 머리에 `intent_record:` 칸이 있으면, 본 절차에 들어가기 전에 `record-input.md` 를 읽고, 첫 라운드 질문 전에 그 파일의 「싣지 못할 줄 거르기」 절대로 기록을 검사한다 — 기록의 어느 줄이 사용자의 말이고 어느 줄이 모델의 글인지, 첫 라운드와 첫 조사에 무엇을 싣는지가 거기 있다.
- **seed 를 입력으로 받았을 때** — 「풀린 입력」이 `type: intent-seed`(옛 기록은 `interview-seed`) frontmatter 를 가진 문서일 때만 `seed-input.md` 를 읽는다.
- **옛 상태 파일을 이월할 때** — 상태 파일을 읽을 때 SKILL `## State location` 스키마의 **어떤 키든 부재**면 `state-migration.md` 를 읽는다.

### 처음 만들 때

판결이 `NEW` 면 상태 파일을 만들기 직전에 `worktree-entry.md` 를 읽고 따른다 — 기본 브랜치나 detached HEAD 위면 워크트리를 한 번 묻는다.
의도 맞추기 기록으로 시작한 진입(`NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 기록을 경로로 받은 `NEW`)은 `worktree-entry.md` 를 따르지 않는다 — 워크트리를 만들지는 의도 맞추기가 이미 정했다. 기록으로 시작했는지는 판결 줄(또는 그 stderr 줄)의 `record=` 나 풀린 입력 머리의 `type: intent-record` 로 안다.
워크트리로 들어갔으면 아래 경로 펜스(`state_path.py context-state`)는 워크트리 안에서 돌고, 만든 직후 그 파일의 「만들고 시작」 4 대로 이어 가는 줄을 보인다.

frontmatter 첫 두 키:

```yaml
type: context-state
seed: <작업 트리 루트 기준 seed 상대경로 | 없음>
```

`session_id` 에는 `python3 "$SD/scripts/state_path.py" session-id` 의 출력을 줄이지 않고 적는다. 압축 알림이 이 번호로 상태 파일을 찾는다. 번호를 얻지 못했으면 칸을 비우고, 압축되면 알림이 이 파일을 찾지 못한다는 것을 알린다.

`seed:` 는 새로 만들 때 늘 `없음` 이다 — 경로는 옛 seed 로 시작해 이어 온 일의 상태 파일에만 있다. 그 뒤에(머리 셋째 줄에 `intent_record:` 를 쓰는 일이면 그 다음에) SKILL `## State location` 의 스키마 키가 온다.

본문 맨 앞에는 `## 풀린 입력` 블록을 두고 「풀린 입력」(진입 단계 2 의 결과 — 기록으로 시작했으면 Read 한 기록 전문, NEW 면 받은 요청
그대로)에 비밀값을 가림표로 바꾸는 치환을 적용한 뒤 그대로 적는다 — token · key · credential 꼴은 SKILL 의 치환 토큰(`<REDACTED>` ·
`<REDACTED:라벨>` 등)으로, 전체 경로는 SKILL 의 「경로 적기」 대로 바꾼다. framing 없이 시작한 컨텍스트 쌓기와 원자료를 찾지 못했거나 그대로 싣지 못한 컨텍스트 쌓기에서는 brief §6 의 `S1` 이 담을 글과 같은 치환본이다(원자료를 찾아 실은 컨텍스트 쌓기의 `S1` 에는 이 블록이 아니라 원자료가 실린다). 물결표 펜스(`~~~~`)로 감싸고, 원문에 그만큼 긴
물결표 줄이 있으면 펜스를 더 길게 한다. 치환 뒤에는 이 블록을 고치지 않는다 — 이어 갈 때 「풀린 입력」 이 여기서 나온다(예외는 둘이다 — 끝맺음의 비밀값 확인이 사용자가 고른 값을 가리는 것(`finishing.md` Step A 3), 기록으로 시작한 일에서 「싣지 못할 줄 거르기」 로 고친 기록에 이 블록을 맞추는 것(`record-input.md`)).

- 판결이 `context-state: NEW` 면 첫 라운드에서 주제를 정한 직후 만들고 그 라운드의 기록을 첫 내용으로 쓴다(그 전까지
  라운드 1 기록은 대화 안에만 있다). `seed:` 는 `없음`.
- 판결이 `context-state: NEW-RECORD <주제> record=<상대경로>` 면 첫 라운드 **전에** 만든다 — `<주제>` 를 그대로 topic 으로 쓰고, `seed:` 는 `없음` 으로 두고, 머리 셋째 줄에 `intent_record: <작업 트리 루트 기준 기록 상대경로>`(판결의 `record=` 값)를 쓴다. `## 풀린 입력` 블록에는 Read 한 기록 전문을 적는다.
  기록 경로를 `seed:` 에 적지 않고, seed 경로와 `intent_record:` 칸을 함께 적지도 않는다 — `seed:` 가 `없음` 이 아니면 원자료 판결이 framing 을 거친 일로 읽어 원자료를 잃었다고 내고, 끝맺음의 원문 완전성 검사가 첫 칸을 기록과 대조하지 않는다.
- 판결이 `context-state: NEW` 인데 진입 인자가 기록이었으면(기록 이름에서 주제를 떼지 못했다는 stderr 줄에 `record=` 값이 함께 나온다) 첫 라운드에서 주제를 정한 직후 만들고, 같은 칸을 적는다 — `seed:` 는 `없음`, 머리 셋째 줄은 `intent_record: <그 줄의 record= 값>`.
- 경로는 늘 스크립트가 낸다. 상태 파일은 그 출력 경로에만 만든다. rc 가 0 이 아니면 그 stderr 를 보이고 멈춘다(남의 파일
  위에 시작하지 않는다). rc 0 이어도 stderr 에 `[spec-distill]` 줄이 있으면 그대로 보인다:

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/state_path.py" context-state --topic "<kebab 주제>"
```

  같은 자리에 끝난 컨텍스트 쌓기(머리의 `finished` 가 `yes`, 그 칸이 없으면 brief 가 있는 자리)가 있으면 스크립트가 `<주제>-<HHMM>` 자리를 내고 한 줄 알린다 — 나온 경로를 그대로 쓴다. 끝나지 않은 `type: context-state`(옛 `interview-state`) 파일이 있으면 새로 쓰지 않는다 — topic 을 `<주제>-<HHMM>` 으로 바꿔 다시 낸다.

### 이어 갈 때

- `context-state: RESUME <경로>` — 아래 차례로 한다. 1 과 2 는 판결 앞에 그 줄이 있을 때만 한다.
  1. `brief: <경로>` — 결과 문서가 이미 있다. `### 마무리 도중에 끊긴 일` 의 1 을 먼저 한다. 거기서 이어 가기로 정해지기 전에는 아래 2 · 3 도, `record-input.md` 의 기록 고치기도 하지 않는다.
  2. `session-changed: <옛 번호> -> <지금 번호>` — 다른 세션이 하던 일이다. 상태 파일 머리의 `session_id` 를 지금 번호로 바꾸고(칸이 없으면 더한다), 앞 세션이 아직 열려 있을 수 있다고 한 줄로 알린다. 결과 문서와 audit 의 `session_id` 는 바꾸지 않는다.
     번호를 견주지 못했다는 `[spec-distill]` 줄이면 그 줄을 보이고 `session_id` 를 바꾸지 않는다.
  3. 그 파일을 읽고 `state-migration.md` 의 스키마 이월을 적용한다. 그 뒤 마지막 라운드 다음부터 간다. `brief:` 줄이 있었으면 라운드로 가지 않고 `### 마무리 도중에 끊긴 일` 의 2 로 간다.
- `context-state: ASK` — 기록으로 부른 진입에서만 나온다. 앞 줄의 `candidate: <경로>` 가 같은 기록(`intent_record:` 칸)의 끝나지 않은 상태 파일이다. `AskUserQuestion` 하나로
  「이어 감」/「새로 시작」을 묻는다(후보가 둘 이상이면 이어 감 선택지를 후보마다 하나씩, 그 설명 앞에 후보 이름을 붙인다). 이어 감이면 고른 후보로 3.6 펜스를
  `ARG_PATH='<후보 경로>'` 로 다시 돌리고, 판결이 RESUME 일 때만 RESUME 과 같이 간다(아니면 그 줄을 보이고 멈춘다).
  후보 경로는 `candidate:` 줄의 글자 그대로만 붙인다 — 스크립트는 허용 글자(글자 · 숫자 · 공백 · `. _ - /`) 밖의 이름을 후보로
  내지 않는다. 직접 넘긴 경로의 REJECT 는 셸이 리터럴을 읽은 뒤의 판정이라 셸을 지키지 못한다 — 셸에 붙이기 전의 글자 확인은
  SKILL 3.6 이 한다.
  새로 시작이면 topic 을 `<기록 주제>-brief-<HHMM>` 으로 바꿔 위 펜스로 새 경로를 내고, 머리는 `NEW-RECORD` 와 같이 적는다 — `seed:` 는 `없음`, 셋째 줄 `intent_record:` 는 후보 상태 파일의 그 칸 값 그대로. 기존 파일은 지우지 않는다.
- 이어 갈 때 「풀린 입력」은 그 파일의 `## 풀린 입력` 블록 펜스 안의 글이다 — 상태 파일 전문이 아니다. 그 블록이 없으면(옛 자리에서
  옮긴 파일) 옛 기록에 남은 최초 요청을 쓰고, 그것도 없으면 「풀린 입력」은 없음(`S1` 없음)이다 — 그 사실을 사용자에게 한 번 알린다.
- 이어 갈 때는 고른 파일의 절대경로가 그 컨텍스트 쌓기의 정체다. brief · audit 경로는 그 이름에서 `.state.md` 를 떼어 도출하고,
  날짜 · 주제로 다시 계산하지 않는다.

### 마무리 도중에 끊긴 일

결과 문서를 쓴 뒤 끝내기 전에 끊긴 일이다. 몇 번째 걸음이었는지는 적혀 있지 않으므로 디스크에 남은 것으로 정한다. 차례로 보되, 1 을 마치면 위 `### 이어 갈 때` 의 2 · 3 과 아래 「원자료 — 판결 뒤」 를 하고 2 로 간다.

1. **다른 세션이 리뷰를 잡고 있나.** 읽기만 하는 펜스를 돌리고 `marker:` 줄을 본다. `NONE` · `MINE` 이면 이어 간다. 그 줄이 없으면 출력을 보이고 멈춘다.
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
IFS= read -r STATE_F <<'DEVBREW_PATH_EOF'
<상태 파일 절대경로>
DEVBREW_PATH_EOF
python3 "$SD/scripts/brief_resume.py" status --payload "${STATE_F%.state.md}.md" --session "$(python3 "$SD/scripts/state_path.py" session-id || true)"
```
   - `OTHER <번호>` — 그 번호를 알리고 `AskUserQuestion` 으로 묻는다: 「그만둠」 · 「이어 씀」. 앞 세션이 닫혔는지는 사용자만 안다 — 추천은 달지 않는다. 「그만둠」 이면 아무것도 쓰지 않고 턴을 끝낸다. 결과 문서 · audit · 상태 파일이 모두 그대로 남는다. 「이어 씀」 을 고른 뒤에만 아래 펜스를 돌리고, 종료 코드가 0 이면 이 걸음을 처음부터 다시 한다. 0 이 아니면 표지를 넘겨받지 못한 것이다 — 출력을 보이고 턴을 끝낸다.
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
IFS= read -r STATE_F <<'DEVBREW_PATH_EOF'
<상태 파일 절대경로>
DEVBREW_PATH_EOF
python3 "$SD/scripts/brief_resume.py" takeover --payload "${STATE_F%.state.md}.md" --session "$(python3 "$SD/scripts/state_path.py" session-id || true)"
```
   - `UNKNOWN` — 표지를 읽지 못했거나 이 세션의 번호를 모른다. 이어 쓰지 않고 펜스 출력과 함께 그 사실을 알리고 턴을 끝낸다.
2. **라운드로 돌아갈 일인가.** 상태 파일의 마지막 기록이 조사를 더 하기로 한 것이거나 닫히지 않은 차원이 있으면 마무리를 잇지 않는다 — 마지막 라운드 다음부터 가고, 다시 닫을 때 마무리를 처음(`finishing.md`)부터 돈다.
3. **결과 문서를 그대로 쓸 수 있나.** 아래 펜스를 돌린다. 구조 검사와 원문 대조의 종료 코드를 `gate-rc:` · `verbatim-rc:` 줄로, 리뷰 기록이 있는지를 마지막 `brief-review:` 줄로 낸다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
IFS= read -r STATE_F <<'DEVBREW_PATH_EOF'
<상태 파일 절대경로>
DEVBREW_PATH_EOF
STEM="${STATE_F%.state.md}"
top="$(python3 "$SD/scripts/state_path.py" payload-root "$STEM.md")" && python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$STEM.md" "$STEM.audit.md" "$STATE_F" || { echo "[spec-distill] brief · audit · 상태 파일의 자리를 확인하지 못했거나, 링크를 거치거나 작업 트리 밖인 경로가 있다(위 사유) — 읽지 않고 멈춘다." >&2; exit 1; }
sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
rc=0; python3 "$SD/scripts/check_brief.py" gate "$STEM.md" || rc=$?; echo "gate-rc: $rc"
rc=0; python3 "$SD/scripts/check_verbatim_coverage.py" "$STEM.md" "$STATE_F" "$STEM.audit.md" || rc=$?; echo "verbatim-rc: $rc"
python3 "$SD/scripts/brief_resume.py" status --payload "$STEM.md" --session "$sid"
```

   | 결과 | 할 일 |
   |---|---|
   | 둘 다 0 | 결과 문서를 그대로 쓴다 |
   | 원문 대조가 결과 문서에 빠졌다고 낸 발화에 라운드의 답이 있다 | 리뷰 뒤에 라운드를 더 돈 것이다. 리뷰 기록이 있어도 마무리를 처음(`finishing.md`)부터 돌아 다시 쓴다. 이 절은 여기서 끝난다 |
   | 그 밖에 리뷰 기록이 없다(`RERUN 리뷰 기록이 없다`) | `finishing.md` 의 Step A 로 상태 파일에서 다시 쓴다. 나눌지에 대한 답은 결과 문서의 §7 에만 남는다 — 거기서 확인할 수 없으면 같은 파일의 「분해 판단」 부터 다시 묻는다. 이 절은 여기서 끝난다 |
   | 그 밖에 리뷰 기록이 있다(읽지 못한 것도 든다) | 다시 쓰지 않고 두 검사가 낸 자리만 고친 뒤 펜스를 다시 돈다. 리뷰에서 사용자가 받아들인 고침은 상태 파일에 다 남지 않아, 다시 쓰면 사라진다 |

   리뷰 기록이 있을 때, 원문 대조가 검사하지 못했거나(3 이상) 답의 출처 · 첫 칸 · 표시(`not_chosen` · `first_cell` · `source_mismatch`)에서 걸렸으면 여기서 고치지 않고 통과로 보지도 않는다 — 그 까닭을 알리고 4 로 간다. 리뷰의 진입 게이트가 같은 검사를 다시 하고 할 일을 정한다. 펜스가 `gate-rc:` · `verbatim-rc:` · `brief-review:` 세 줄을 다 내지 못하고 끝났으면 출력을 보이고 멈춘다.
4. `finishing-review.md` 를 읽고 그 파일의 `### 이어서 들어왔을 때` 로 간다. 이 걸음에서 결과 문서를 고쳤는지, 걸린 검사가 남았는지를 갖고 간다.

### 원자료 — 판결 뒤

framing 을 거친 컨텍스트 쌓기에서 사용자의 말은 seed 가 아니라 framing 기록 파일의 원자료다 — `## 1. 원문` 절에서 `### ` 로 시작하는 구분 줄을 뺀 전부 · `## 2. 질문 전체` 절의 «당신이 답한 것» 줄과 «사용자가 적은 말» 칸 · `## 6. 리뷰 결정` 절의 사용자 문구. 리뷰 결정 문구는 그렇게 정했다는 사실과 뜻까지만 읽는다 — 낱말을 사용자의 글자로 인용하지 않는다. 닫힌 코드 블록 안에 있는 `## 6. 리뷰 결정` 절은 사용자의 결정으로 읽지 않는다. seed 는 모델이 줄인 글이다. 위 판결을 처리한 뒤 컨텍스트 쌓기에 들어가기 전에 원자료를 찾아 읽는다 — 경로 글자를 직접 짓지 않는다.

| 자리 | 동작 |
|---|---|
| `RESUME`(`LEGACY` 를 옮긴 뒤 포함) | 펜스를 `STATE` 를 채워 돌린다 — 이어 가는 세션은 앞 세션이 읽은 글을 갖고 있지 않다 |
| `NEW` 이고 seed 가 아니다 | 아무것도 하지 않는다 — 첫 입력이 곧 원자료다 |
| 기록으로 시작했다 — `NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 머리에 `intent_record:` 칸이 있는 상태 파일로 이어 감(`RESUME`) · 「처음 만들 때」 의 `NEW` 인데 기록을 경로로 받은 갈래. 위 행들보다 앞선다 | 아무것도 하지 않는다 — 첫 입력이 곧 원자료다(brief 첫 칸에는 끝맺음이 기록 전문을 싣는다 — `finishing.md` Step A 3) |

펜스 앞에 `STATE='<상태 파일 절대경로>'` 한 줄을 붙여 같은 Bash 호출로 돌린다(SKILL 3.6 의 `ARG_PATH` 와 같은 글자 확인을 거친 경로만 붙인다):

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
if [ -n "${STATE:-}" ]; then
  [ -f "$STATE" ] || { echo "[spec-distill] 상태 파일이 없다(${STATE}) — 원자료 판결은 상태 파일이 생긴 뒤에 받는다. 상태 파일을 만든 뒤 다시 돌린다" >&2; exit 1; }
  echo "[spec-distill] 이 컨텍스트 쌓기의 원자료:"
  rc=0; python3 "$SD/scripts/raw_source.py" locate --interview "$STATE" --absolute || rc=$?
  if [ "${rc}" -eq 3 ]; then printf '%s\n' "[spec-distill] 판결 종료 코드 3 — 위 판결 줄대로 간다(멈추지 않는다)" >&2
  elif [ "${rc}" -ne 0 ]; then printf '%s\n' "[spec-distill] 판결 종료 코드 ${rc} — 판결 줄이 없다. 아래 「판결 줄이 없다」 갈래대로 간다" >&2; fi
fi
```

- 「이 컨텍스트 쌓기의 원자료」 아래의 판결 줄마다:
  - `raw-source: FOUND <절대경로>` — 그 파일의 세 절(`## 1. 원문` · `## 2. 질문 전체` · `## 6. 리뷰 결정`)을 Read 로 읽고(닫힌 코드 블록 안에 있는 `## 6. 리뷰 결정` 절은 사용자의 결정으로 읽지 않는다), 원자료를 읽었다는 것과 그 절대경로를 알린다.
  - `raw-source: LOST <사유>` — 원자료를 찾지 못했다는 것과 그 사유를 알린다.
  - `raw-source: NO-FRAMING` — framing 없는 컨텍스트 쌓기라 원자료가 없다는 것을 알린다.
  - 판결 줄이 없다 — 펜스 출력을 그대로 보이고, 판결 줄이 없어 원자료를 찾지 못했다는 것과 종료 코드, `[raw_source]` 줄(없으면 오류 출력의 마지막 줄)을 알린다. 컨텍스트 쌓기는 seed 로 간다 — 끝맺음은 같은 판결 없이는 멈추므로(`finishing.md` Step A 3) 그 사유를 첫 라운드에 함께 밝힌다.
- 원자료를 찾지 못한 컨텍스트 쌓기는 막지 않고 지금처럼 간다. 첫 라운드의 «지금 이해» 에서 원자료를 찾지 못했다는 것과 그 사유, seed 만 읽는다는 것을 알린다. 끝맺음의 첫 칸과 결과물 리뷰는 같은 판결을 상태 파일에서 다시 받는다(`finishing.md` Step A 3).

### 옛 자리의 진행 기록

`context-state: LEGACY <옛 경로>` 면 그 파일(이전 버전이 쓰던 `.claude/spec-distill/<session-id>/state.local.md`)을 읽어
주제를 정하고(기록에서 정하지 못하면 사용자에게 한 번 묻는다) 옮긴다. 출력 줄을 그대로 보인다:

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
python3 "$SD/scripts/interview_state.py" migrate-legacy --session "$sid" --topic "<kebab 주제>" --seed "<seed 절대경로 — 없으면 이 인자를 뺀다>"
```

rc 0 이면 옮긴 경로로 RESUME 과 같다. 0 이 아니면 그 사유를 보이고 멈춘다.

### 상태 파일 본문의 절

본문의 절은 아래가 전부다 — 절마다 누가 쓰고 어디로 옮겨 가는지를 적는다.

- `## 풀린 입력` — 진입 단계 2 의 결과(위 「처음 만들 때」). framing 없이 시작한 컨텍스트 쌓기면 Step A 가 결과물 §6 의 `S1` 로 쓴다. seed 로 시작한 컨텍스트 쌓기의 `S1` 은 이 블록이 아니라 원자료다(`finishing.md` Step A 3).
  기록으로 시작한 컨텍스트 쌓기의 `S1` 도 이 블록이 아니다 — 끝맺음이 `intent_record:` 칸의 기록 파일에서 스크립트로 싣는다(`finishing.md` Step A 3).
- `## R<n>` — 라운드 기록(SKILL 의 라운드 규약 절). 대체됨 · 확인 줄은 Step A 4 가 audit §5 로 옮긴다.
- `### 조사 <n> — <장치> · R<round> · 묶음 <b>` — 조사마다의 산출 원문(`research.md` 의 `## 조사를 세고 남기기` 절). 포화 판정자가 입력으로 읽는다. 블록은 끝난 뒤에도 상태 파일에 남는다.
- `## audit §2 대기 줄` — 상한 도달 · 판정 상한 도달 · 포화 판정 · 사용자 종료 · 건너뜀 줄과, 범위 조사 agent 를 띄우지 못한 `coverage-mapper 0 (unavailable: <이유>)` 줄. Step A 4 가 audit §2 로 옮긴다 — mapper 줄은 부른 수가 0 일 때만 옮긴다(`finishing.md` Step A 4).
- `## 반대 논거 기록 대기` — 반대 논거를 세운 기록의 재료(넘긴 입력 · 확인한 것 · 사용자 선택)를 `#### ST<N> — <요지>` 블록으로(`steelman.md` Step 4). Step A 4 가 audit §3 으로 옮긴다.
- `## 위험 줄 대기` — 맹점 조사가 낸 위험 줄(번호 없이 — `research.md` 의 blind-spot-prober dispatch 절). Step A 4 가 결과물 §5 로 옮기며 번호를 박는다.
- `## 워크트리 대기 줄` — 진입의 워크트리 질문을 거절했거나 도구가 없을 때의 한 줄(`worktree-entry.md`). Step A 4 가 audit §5 로 옮긴다.
- `## 분해안` — 로드맵 잡기만 쓴다(승인된 표 · 고친 횟수 · 승인 줄).
- `## 생성 기록` — 생성기(`roadmap_write.py`)가 쓴다.

### 끝낼 때

brief · audit · 상태 파일 셋은 `finishing-close.md` B-3 의 커밋 펜스가 한 번에 커밋한다 — 언제 커밋하고 무엇이 함께 드는지는 그 절의 「끝내기 커밋」 이 정한다. 그 펜스의 스크립트가 커밋하기 전에 머리의 `finished` 를 `yes` 로 바꾼다 — 그 전에 손으로 바꾸지 않는다. 상태 파일은 지우지 않는다.
