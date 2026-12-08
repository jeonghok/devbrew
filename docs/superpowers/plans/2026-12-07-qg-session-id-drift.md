# qg 세션 id 어긋남 수리 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 세션 id 가 바뀌어도 qg 가 옛 폴더에 판정을 쌓지 않게 진입에서 잡고, 쌓인 결과 파일로는 PR 코멘트를 달지 않게 한다(#409).

**Architecture:** `setup-qg.sh` 는 이미 환경 변수와 다른 `--session-id` 를 거부한다. 그 거부 글 끝에 이 세션의 id 를 싣는다. SKILL P2 가 모델이 채운 id 를 넘기고, 거부되면 알려 준 id 로 한 번 다시 돈다. 게시 펜스는 `result.md` 의 실행 블록(`## 판정` · 빈 줄 · `verdict: `)이 둘 이상이면 게시하지 않는다.

**Tech Stack:** bash(스크립트는 `/bin/bash` 3.2), SKILL.md 의 bash 펜스(Bash 도구에서는 zsh 로도 돈다), 셸 테스트(`shared/tests/assert.sh`).

**Spec:** `docs/superpowers/specs/2026-12-07-qg-session-id-drift-design.md`

## Global Constraints

- 거부 시 종료 코드는 1 그대로다. 거부 글은 stderr **한 줄**이고, 그 줄 끝이 `이 세션의 id: <환경 변수 값>` 이다.
- P2 는 거부 뒤 **한 번만** 다시 돈다. 두 번째도 거부되면 지금처럼 출력을 그대로 보이고 멈춘다.
- 실행 블록 = `## 판정` 줄 → 빈 줄 → `verdict: ` 로 시작하는 줄, 이 셋이 잇달아 놓인 묶음. `## 판정` 줄 수만 세지 않는다(M2 를 지킨다).
- 게시 안 함 줄의 글자: `게시 안 함 — 결과 파일에 판정이 <N>번 쌓였다(세션 id 가 바뀌어 앞 실행의 판정이 남았거나, 같은 실행에서 판정을 두 번 적었을 수 있다) — /quality-gates:quality-pipeline 을 다시 돌린다`
- 펜스 · 스크립트에서 변수 바로 뒤에 한글이 오면 중괄호로 감싼다(`${runs}번`). bash 3.2 는 `$var` 뒤 비ASCII 글자의 바이트를 먹는다.
- 테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다(한글 awk 확인이 깨진다).
- 판 올림: quality-gates `19.1.0` → `19.1.1`, `CHANGELOG.md` 에 `### Fixed` 로 적는다. PR 에서 한 번만.
- 사용자에게 보이는 글은 `shared/style/plain-language.md` 를 따른다.
- 전체 스위트는 돌리지 않는다. 각 Task 의 테스트 파일만 돌린다. 전체 대조는 머지 전에 한 번 따로 한다.

## Review Focus

1. **e2e 를 걸은 정상 실행**: e2e 기록에 `## 판정` 줄이 들어 있어도 게시된다. 기존 M2 케이스가 짝으로 지킨다(Task 3 에서 그 케이스가 계속 통과하는지 본다).
2. **환경 변수가 없는 실행**(직접 호출 · 테스트): 어긋남 검사는 일어나지 않고 지금처럼 `--session-id` 를 쓴다. 기존 「환경 변수 없이 `--session-id` 만」 케이스가 지킨다(Task 1 에서 그 파일 전체를 돌린다).
3. **critique 인자**: `--session-id` 가 앞에 붙어도 critique 는 exit 2 로 새 이름을 안내한다(Task 2 의 바뀐 호출 케이스).
4. **거부 글에 받은 값이 아니라 환경 변수 값이 실린다**: 틀린 값을 알리면 모델이 다시 틀린 id 로 돈다(Task 1 단언이 `$OWN` 과 같다고 본다 — `othersession01` 이 아니다).
5. **판정 절이 쌓인 결과 파일**: sink 가 불리지 않고, 게시 절에 막은 줄이 남는다(Task 3).

---

### Task 1: setup 의 거부 글이 이 세션의 id 를 알린다

**Files:**
- Modify: `plugins/quality-gates/scripts/setup-qg.sh:197` (`--session-id` 와 환경 변수가 다를 때의 `echo`)
- Modify: `plugins/quality-gates/README.md:549-550` (세션 폴더 절의 「그와 다른 `--session-id` 는 거부한다」 문장)
- Test: `plugins/quality-gates/tests/test_entry_safety_e1_e6.sh` (287행 「stderr 가 정확히 한 줄」 단언 바로 뒤)

**Interfaces:**
- Produces: 거부 시 stderr 한 줄, 끝이 `이 세션의 id: ${ENV_SESSION_ID}`. Task 2 의 SKILL 글이 이 글자(`이 세션의 id: `)를 가리킨다.

- [ ] **Step 1: 실패하는 단언을 쓴다** — 287행 뒤에:

```bash
assert_eq "$(printf '%s\n' "$e" | sed -n 's/.* 이 세션의 id: \(.*\)$/\1/p')" "$OWN" \
  "E1: 다른 세션 거부 글의 끝이 이 세션의 id(환경 변수 값)를 알린다 — 받은 --session-id 가 아니다"
```

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_entry_safety_e1_e6.sh 2>&1 | tail -n 5`
Expected: 새 단언이 FAIL, 끝 줄 `Fail: 1`

- [ ] **Step 3: 구현한다** — 197행의 글을 아래로 바꾼다(한 줄 · stderr · exit 1 그대로):

`[quality-gates] --session-id '<받은 값>' 가 이 세션의 id 와 다르다 — 다른 세션의 폴더는 지우지 않는다. 아무것도 쓰지 않았다. 이 세션의 id: ${ENV_SESSION_ID}`

README 문장 뒤에 덧붙인다: 「거부 글 끝에 이 세션의 id 를 적는다 — 파이프라인 진입(P2)은 그 값으로 한 번 다시 돈다.」

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_entry_safety_e1_e6.sh 2>&1 | tail -n 2; bash plugins/quality-gates/tests/test_setup_qg.sh 2>&1 | tail -n 2`
Expected: 두 파일 모두 `Fail: 0`

- [ ] **Step 5: 커밋**

```bash
git add plugins/quality-gates/scripts/setup-qg.sh plugins/quality-gates/README.md plugins/quality-gates/tests/test_entry_safety_e1_e6.sh
git commit -m "fix(qg): 다른 세션 id 거부 글이 이 세션의 id 를 알린다 (#409)"
```

---

### Task 2: P2 가 세션 id 를 넘기고, 거부되면 알려 준 id 로 한 번 다시 돈다

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md:79-80` (P2 펜스의 setup 호출 두 줄)
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md:96-98` (P2 설명의 「Setup refuses an empty or malformed session id (E1).」 · 「Non-zero exit → show its output … and stop.」 자리)
- Test: `plugins/quality-gates/tests/test_qg_critique_routing.sh:18,24`

**Interfaces:**
- Consumes: Task 1 의 거부 글 끝 `이 세션의 id: <id>`.

- [ ] **Step 1: 실패하는 단언을 쓴다**
  - 18행의 setup 호출을 P2 의 새 모양으로 바꾼다: `--ensure --session-id session-routing-2 critique docs/x.md`(기대값 exit 2 · 안내 · 쓰지 않음은 그대로).
  - 24행 단언을 바꾸고, 둘째 줄과 다시 도는 규칙 단언을 더한다:

```bash
assert_contains "$(cat "$SK")" 'setup-qg.sh" --ensure --session-id "<session-id>" $ARGUMENTS || exit' "P2 첫 setup 이 세션 id 를 넘긴다(인자 확인은 본문 P2 가 한다)"
assert_contains "$(cat "$SK")" 'then "$QG/scripts/setup-qg.sh" --session-id "<session-id>" $ARGUMENTS || exit; fi' "P2 의 다시 만드는 setup 도 세션 id 를 넘긴다"
P2S="$(awk '/^\*\*P2 — /{f=1} /^\*\*P2b — /{f=0} f' "$SK")"
assert_contains "$P2S" '이 세션의 id: <id>' "P2: setup 거부 글의 id 를 이 실행의 세션 id 로 삼는 규칙이 있다"
```

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_qg_critique_routing.sh 2>&1 | tail -n 5`
Expected: 새 단언 셋 FAIL(18행 호출 케이스는 이미 통과할 수 있다 — critique 가 위치와 무관하게 잡히기 때문)

- [ ] **Step 3: 구현한다**
  - 79행: `"$QG/scripts/setup-qg.sh" --ensure --session-id "<session-id>" $ARGUMENTS || exit`
  - 80행: `if grep -q '^## 판정$' "$RD/result.md" 2>/dev/null; then "$QG/scripts/setup-qg.sh" --session-id "<session-id>" $ARGUMENTS || exit; fi`
  - P2 설명(영어 문단)에 규칙을 넣는다. 「Non-zero exit → show … and stop」 앞에 이 예외를 둔다:
    - setup 이 `--session-id` 가 이 세션의 id 와 달라 거부하면 stderr 줄 끝이 `이 세션의 id: <id>` 다. 채워 넣은 id 가 낡았다는 뜻이다(이어 간 세션은 새 id 를 받는다).
    - 멈추지 않는다. 그 `<id>` 를 이 실행의 `<session-id>` 로 삼고, `> [quality-gates] 세션 id 가 바뀌어 <id> 로 고쳐 넣고 다시 시작한다.` 한 줄을 보이고, P2 를 그 값으로 **한 번** 다시 돈다. 뒤의 모든 펜스도 그 값을 쓴다.
    - 다시 돈 P2 도 거부되면 출력을 그대로 보이고 멈춘다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_qg_critique_routing.sh 2>&1 | tail -n 2`
Expected: `Fail: 0`

- [ ] **Step 5: 커밋**

```bash
git add plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/tests/test_qg_critique_routing.sh
git commit -m "fix(qg): P2 가 세션 id 를 넘기고 낡았으면 알려 준 id 로 다시 돈다 (#409)"
```

---

### Task 3: 게시 펜스가 쌓인 판정으로는 게시하지 않는다 · 판 올림

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md` — `<!-- publish-fence:begin -->` 안, `vline=` 줄과 그 뒤 `if ! st=… / elif …` 사슬
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json:4` (`19.1.0` → `19.1.1`)
- Modify: `plugins/quality-gates/CHANGELOG.md` (맨 위에 `## [19.1.1] — 2026-12-07` · `### Fixed`)
- Test: `plugins/quality-gates/tests/test_publish_pipeline_wiring.sh` (셸마다 도는 루프 안, 「④ M2 — 판정 줄은 첫 ## 판정 절에서만」 케이스 바로 뒤)

**Interfaces:**
- Consumes: 없음(Task 1 · 2 와 독립).

- [ ] **Step 1: 실패하는 케이스를 쓴다** — `DIRTY=` 등 상수 옆에 `STACKED="게시 안 함 — 결과 파일에 판정이 2번 쌓였다(세션 id 가 바뀌어 앞 실행의 판정이 남았거나, 같은 실행에서 판정을 두 번 적었을 수 있다) — /quality-gates:quality-pipeline 을 다시 돌린다"` 를 두고, M2 케이스 뒤에:

```bash
  # ── #409 — 실행 블록이 둘이면(세션 id 가 바뀌어 앞 실행의 판정이 쌓였다) 게시하지 않는다. 위 M2(제목만 더 있음)는 게시하는 짝이다 ──
  fresh_proj
  printf '\n## 판정\n\nverdict: clean\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · ccccccc\n' >> "$R"
  SINK_LAST="posted: x" run_fence "$sh" "finished"
  assert_eq "$LAST" "$STACKED" "#409($sh): 실행 블록이 둘이면 게시 안 함 줄"
  assert_eq "$(cat "$SINK_LOG")" "" "#409($sh): sink 를 부르지 않는다"
  assert_eq "$(tail -n 1 "$R")" "$STACKED" "#409($sh): 게시 절에 그 줄이 남는다"
```

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_publish_pipeline_wiring.sh 2>&1 | tail -n 5`
Expected: 새 단언이 셸마다 FAIL(지금은 첫 절로 게시해 `posted: x`)

- [ ] **Step 3: 구현한다** — `vline=` 줄 다음에 실행 블록 수를 센다:

```bash
runs="$(awk '{ if (b && /^verdict: /) n++; b = (h && /^$/); h = /^## 판정$/ } END { print n+0 }' "$RESULT" 2>/dev/null)"
```

그리고 사슬 맨 앞에 갈래를 둔다(`if ! st=…` 는 `elif` 가 된다):

```bash
if [ "${runs:-0}" -gt 1 ]; then
  line="게시 안 함 — 결과 파일에 판정이 ${runs}번 쌓였다(세션 id 가 바뀌어 앞 실행의 판정이 남았거나, 같은 실행에서 판정을 두 번 적었을 수 있다) — /quality-gates:quality-pipeline 을 다시 돌린다"
elif ! st="$(git status …)"; then
```

`## Publish` 절의 펜스 앞 설명에 한 줄을 더한다: 결과 파일에 실행 블록이 둘 이상이면 게시하지 않는다(세션 id 가 바뀌어 판정이 쌓인 경우).

판을 `19.1.1` 로 올리고 CHANGELOG 에 적는다. `### Fixed` 에 셋을 쓴다:
- 세션을 이어 가 id 가 바뀌면 qg 가 옛 폴더에 판정을 쌓아, PR 코멘트에 첫 실행의 판정 줄이 달리던 것(#409)
- setup 거부 글이 이 세션의 id 를 알리고, 진입(P2)이 그 값으로 한 번 다시 돈다
- 게시 펜스는 실행 블록이 둘 이상인 결과 파일로 게시하지 않는다

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_publish_pipeline_wiring.sh 2>&1 | tail -n 2`
Expected: `Fail: 0` — 기존 M2 케이스(e2e 기록 속 `## 판정` 이 있어도 게시)도 그대로 통과

- [ ] **Step 5: 커밋**

```bash
git add plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/tests/test_publish_pipeline_wiring.sh plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md
git commit -m "fix(qg): 판정이 쌓인 결과 파일로는 PR 코멘트를 달지 않는다 (#409)"
```
