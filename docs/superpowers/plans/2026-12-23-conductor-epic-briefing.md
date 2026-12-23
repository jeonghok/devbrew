# 설계 전에 지휘자가 에픽을 설명하기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지휘자가 설계 대화(brainstorming)를 시작하기 전에 에픽을 먼저 설명하고 기다린다. 사용자가 결정하는 다른 다섯 자리에서는 필요한 배경을 질문이나 안내에 붙인다.

**Architecture:** 때 · 담을 것 · 기다리기는 새 공용 문서 `references/epic-briefing.md` 하나에 둔다. 지휘 문서의 자리마다 행동 한 줄과 그 문서의 경로를 더한다. 테스트 하나가 자리마다 경로가 있는지만 잰다.

**Tech Stack:** Markdown 지시 문서 · bash 테스트(`shared/tests/assert.sh`)

**Spec:** `docs/superpowers/specs/2026-12-23-conductor-epic-briefing-design.md`

## Global Constraints

- PR #506 과 #507 이 머지된 뒤에 시작한다. 하나라도 열려 있으면 과제 1 의 첫 걸음에서 멈춘다. → 2026-12-24 에 사용자가 순서를 바꿨다: 과제 1 · 2 는 #507 을 기다리지 않고 구현하고, #507 이 머지된 뒤 그 main 을 합치고 과제 3 과 PR 로 간다.
- 지시 문서에 설명의 제목 · 틀 · 길이 · 말투 · 고정 문구를 적지 않는다. 설명의 글자를 재는 테스트를 만들지 않는다.
- 다른 다섯 자리에 새 질문이나 멈춤을 만들지 않는다.
- brainstorming 처럼 다른 곳에서 만든 skill, `references/brief-handoff.md`, 설계 없는 흐름의 승인은 고치지 않는다.
- 있는 파일에는 가리키는 한 줄만 더한다. 문서는 한국어로 쓴다.
- 경로는 그 파일이 이미 쓰는 꼴을 따른다 — 걸음 지시서와 차례는 `<SD>/references/…`, 손 절차는 「같은 폴더 `…`」, 시작 줄 · 재분해 · skill 본문은 `${CLAUDE_PLUGIN_ROOT}/references/…`.
- 커밋은 Conventional Commits 꼴에 한국어 설명이다.

## Review Focus

설명이 실제로 나오는지는 사람의 답이 필요해 자동으로 재지 못하고, 설계(AC5)가 테스트를 「가리키는 자리와 경로」 하나로 정했다. 아래에서 테스트가 없는 것은 마지막 리뷰가 글을 읽어 확인한다.

1. 설계 없는 흐름(조사 · 측정)의 에픽을 직접 연 세션 — 설명하고 기다리지 않는다. 시작 줄 첫 문장의 괄호가 말하고 `test_epic_handoff.sh` 가 그 첫 문장을 잰다(과제 1).
2. 자기 걸음표에 옛 값을 둔 레포 — 걸음표보다 설명이 먼저다. 예외가 「걸음표를 따른다」 바로 뒤에 있는지 리뷰가 본다(과제 1).
3. 설계 리뷰에서 「이 에픽 다시 설계」 를 고름 — 설명하고 기다리지 않는다. 공용 문서의 그 줄을 리뷰가 본다(과제 1).
4. 설명을 보낸 뒤 세션이 끊김 — 설계 대화가 시작되지 않았으면 다시 설명한다. 공용 문서의 그 줄을 리뷰가 본다(과제 1).
5. 의도 맞추기 기록으로 시작한 컨텍스트 쌓기 — 첫 질문에 배경을 붙이지 않는다. 공용 문서 표의 마지막 행을 리뷰가 본다(과제 1 · 2).

## 테스트할 자리

`docs/testing.md` 가 설계문서에 두라는 표다. 승인된 설계문서에 이 절이 없어 여기에 두고 PR 본문에도 싣는다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 지휘 문서의 자리 열둘 | 그 줄이 공용 문서를 가리키고 그 문서가 있다 | 경로가 빠지거나 문서가 사라진 것을 잡는다. 지휘자가 실제로 설명하고 기다리는지는 못 잡는다 | `plugins/spec-distill/tests/test_epic_briefing_wiring.sh`(새로) |
| 붙여 넣는 시작 줄 둘 | 첫 문장이 설명 → 시작하자는 답 → brainstorming 차례다 | 옛 차례로 돌아간 것을 잡는다. 세션이 그대로 따르는지는 못 잡는다 | `plugins/spec-distill/tests/test_epic_handoff.sh`(세 자리를 고침) |
| 걸음 표와 지시서의 읽을 것 줄 | 두 글자가 같다 | 한쪽만 고친 것을 잡는다 | `plugins/spec-distill/tests/test_conducting_loop.sh`(그대로) |

---

### Task 1: 공용 문서와 에픽 설계로 가는 네 길

**받는 AC:** AC1 · AC2 · AC3 · AC5 · AC6(걸음 3)

**Files:**
- Create: `plugins/spec-distill/references/epic-briefing.md`
- Create: `plugins/spec-distill/tests/test_epic_briefing_wiring.sh`(실행 비트를 켠다 — `git update-index --chmod=+x`)
- Modify: `plugins/spec-distill/references/` 의 `conducting-step-3.md` · `conducting-manual.md` · `conducting-team.md` · `walk-table.md` · `epic-handoff.md` · `conducting.md`
- Test: `plugins/spec-distill/tests/test_epic_handoff.sh`

**Interfaces:**
- Produces: 공용 문서의 절 이름 둘 `## 에픽 설계를 시작할 때` · `## 다른 다섯 자리`. 과제 2 의 자리들이 「다른 다섯 자리」 를 이름으로 가리킨다.
- Produces: 테스트의 변수 `SITES` — 한 줄이 `<자리>|<spec-distill 아래 파일>|<그 줄에만 있는 글>`. 과제 2 가 일곱 줄을 더한다.

- [ ] **Step 1: 시작할 수 있는지 본다**

```bash
for p in 506 507; do gh pr view $p --json state -q .state; done
git fetch origin main && git merge origin/main
```

기대: `MERGED` 가 두 번. 아니면 멈추고 사용자에게 알린다. 충돌은 이 브랜치의 문서 파일과만 날 수 있다.

- [ ] **Step 2: 고칠 문장이 아직 하나씩 있는지 본다**

이 계획의 문장은 #506 의 `07c680658` 사본에서 확인했다. #507 도 `conducting-manual.md` · `conducting-step-5.md` · `conducting.md` · `epic-handoff.md` · `redecompose.md` 를 고친다.

```bash
cd plugins/spec-distill
n() { printf '%s %s %s\n' "$(grep -cF -- "$2" "$1")" "$1" "$2"; }
for f in step-3 manual; do n references/conducting-$f.md '설계를 시작하는 에픽마다 `superpowers:brainstorming` 을 다시 부른다'; done
for f in step-5 manual; do n references/conducting-$f.md '머지 명령 줄만 준비하고 머지는 사용자가 한다.'; done
for f in conducting conducting-resume; do n references/$f.md '이어 갈지 새로 시작할지를 말한다'; done
n references/conducting-resume.md '- 읽을 것: 없음'
n references/conducting-team.md '걸음표와 이 절의 문장이 다르면 걸음표를 따른다.'
n references/conducting-team.md '| 방향 확인 |'
n references/walk-table.md '| 방향 확인 | 사람 · leader | — | — | superpowers:brainstorming | — | — |'
n references/epic-handoff.md '이 에픽 묶음으로 Skill superpowers:brainstorming 을 시작하라.'
n references/epic-handoff.md '이 과제 파일로 Skill superpowers:brainstorming 을 시작하라.'
n references/redecompose.md '이어서 `AskUserQuestion` 하나로'
n skills/roadmap-draft/SKILL.md '4. **고치기 · 승인.** `AskUserQuestion` 하나'
n skills/context-build/SKILL.md '- question 본문은 무엇을 정하는지·용어·기술 사실을 푼다.'
```

기대: 모두 `1`. 다른 값이 나온 자리는 같은 뜻의 문장을 찾아 그 옆에 더하고, 바꾼 자리를 커밋 글에 적는다. 그런 문장이 없으면 멈추고 알린다.

- [ ] **Step 3: 실패하는 테스트를 쓴다** — `test_epic_briefing_wiring.sh`

```bash
#!/usr/bin/env bash
# guards: plugins/spec-distill/references/epic-briefing.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/references/conducting-manual.md plugins/spec-distill/references/conducting-team.md plugins/spec-distill/references/epic-handoff.md
#
# 배경을 설명하는 자리마다 공용 문서 `references/epic-briefing.md` 를 가리키는가. 가리키는 자리와 경로만 잰다 —
# 설명의 글자도, 지휘자가 실제로 설명하고 기다리는지도 재지 않는다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_epic_briefing_wiring.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
P=plugins/spec-distill
# <자리>|<파일>|<그 줄에만 있는 글> — 그 글이 있는 줄이 정확히 하나이고, 그 줄이 공용 문서를 가리켜야 한다
SITES='지휘 skill|references/conducting-step-3.md|설계를 시작하는 에픽마다
손 지휘|references/conducting-manual.md|설계를 시작하는 에픽마다
팀 형식|references/conducting-team.md|| 방향 확인 |
시작 줄(기본)|references/epic-handoff.md|> `@<bundle-abs> 
시작 줄(팀)|references/epic-handoff.md|> `@<intent-abs> '
if [ "${1:-}" = "--emit-scanned" ]; then
  { printf '%s\n' "$P/references/epic-briefing.md"; printf '%s\n' "$SITES" | cut -d'|' -f2 | sed "s#^#$P/#"; } | sort -u
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
[ -s "$ROOT/$P/references/epic-briefing.md" ] && ok "공용 문서가 있다" || no "공용 문서가 없다: references/epic-briefing.md"
POINTER='(<SD>/references/|\$\{CLAUDE_PLUGIN_ROOT\}/references/|같은 폴더 `)epic-briefing\.md'
while IFS= read -r row; do
  name="${row%%|*}"; rest="${row#*|}"; file="${rest%%|*}"; key="${rest#*|}"
  hit="$(grep -F -- "$key" "$ROOT/$P/$file" || true)"
  assert_eq "$(printf '%s' "$hit" | grep -c '')" "1" "${name}: 자리가 ${file} 에 정확히 하나"
  printf '%s\n' "$hit" | grep -qE "$POINTER" && ok "${name}: 공용 문서를 가리킨다" || no "${name}: ${file} 의 그 줄에 공용 문서 경로가 없다"
done <<<"$SITES"
finish
```

- [ ] **Step 4: 시작 줄을 재는 세 자리를 새 차례로 고친다** — `test_epic_handoff.sh`

`"@<bundle-abs> 이 에픽 묶음으로 …"*)` 갈래의 글과 `AC17: team 형식의 넘김 줄이 하나 있다` 단언의 `grep` 글을 아래로 바꾼다. `team_expected` 의 첫 치환 쌍도 `("@<bundle-abs> 이 에픽 묶음을 읽고", "@<intent-abs> 이 과제 파일을 읽고")` 로 바꾼다 — 두 줄이 이 쌍 하나로만 다르게 첫 문장을 맞춘 것이다. 다른 단언은 그대로다.

```
@<bundle-abs> 이 에픽 묶음을 읽고 ${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 하면 Skill superpowers:brainstorming 을 시작하라(흐름: 칸의 흐름을 따르는 에픽이면 설명하고 기다리지 않는다).
@<intent-abs> 이 과제 파일을 읽고 ${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 하면 Skill superpowers:brainstorming 을 시작하라(흐름: 칸의 흐름을 따르는 에픽이면 설명하고 기다리지 않는다).
```

`${CLAUDE_PLUGIN_ROOT}` 는 셸이 풀지 않게 쓴다 — `case` 갈래는 작은따옴표로 감싼 글 뒤에 `*`, `grep` 은 정규식 대신 `grep -cF`.

- [ ] **Step 5: 두 테스트가 실패하는지 본다**

Run: `bash plugins/spec-distill/tests/test_epic_briefing_wiring.sh; bash plugins/spec-distill/tests/test_epic_handoff.sh`
기대: 앞의 것은 `Total: 11 | Pass: 5 | Fail: 6`, 뒤의 것은 첫 문장을 재는 두 단언과 「team 넘김 줄 전체」 단언만 실패.

- [ ] **Step 6: `references/epic-briefing.md` 를 쓴다**

문장은 다듬을 수 있고 뜻은 바꾸지 않는다.

```markdown
# 배경 설명하기

지휘하는 동안 사용자가 이해하고 정할 수 있게 배경을 보이는 때와 담을 것이다.

## 에픽 설계를 시작할 때

- 때: 설계 흐름의 에픽에서, 설계 전 조사(에픽이 닿는 코드와 문서 읽기)를 마친 뒤 `superpowers:brainstorming` 을 부르기 전.
- 담을 것: 왜 필요한지 · 지금은 어떻게 돌아가는지 · 끝나면 무엇이 달라지는지 · 이미 정한 것 · 사용자가 정할 것.
- 기다리기: 설명만 보내고 턴을 끝낸다. 사용자가 물으면 답한다. 사용자가 시작하자고 하면 그때 `superpowers:brainstorming` 을 부른다.
- 다시 설명할 때: 설명을 보낸 뒤 세션이 끊겼고 설계 대화가 아직 시작되지 않았으면 다시 설명한다.
- 설명하지 않을 때: 설계 리뷰에서 「이 에픽 다시 설계」 를 골랐으면 설명하고 기다리지 않고 바로 `superpowers:brainstorming` 을 부른다.
- 넘기기: 설명과 그 사이 사용자가 한 말을 설계 대화의 입력에 더한다. 배경은 이미 설명했으므로 설계 대화에서 되풀이하지 않는다. 첫 메시지의 나머지는 `superpowers:brainstorming` 을 따른다.
- team 형식: 「방향 확인」 이 이 설명이다. 원문 대응표와 찾은 것을 설명에 담는다.
- 섞지 않기: 설명을 보내고 기다리는 동안 다른 에픽의 소식은 따로 된 메시지로 알린다.

## 다른 다섯 자리

그 자리의 결정에 필요한 배경만 보인다. 질문이 있으면 질문과 같은 차례에, 없으면 이미 내던 안내에 붙인다. 설명하려고 질문이나 멈춤을 새로 만들지 않는다.

| 자리 | 배경을 붙이는 곳 |
|---|---|
| 로드맵 승인 | 승인 질문 |
| 다시 나누기 승인 | 바뀌는 것을 보인 뒤의 질문 |
| 쉬었다 이어 가는 설계 대화 | 다음 설계 질문. 질문이 없으면 이어 갈지 말하는 안내 |
| 머지 | 머지 명령 줄을 내는 안내 — 머지하면 무엇이 달라지는지 |
| 이슈나 문서로 시작한 컨텍스트 쌓기 | 첫 라운드의 질문 본문. 의도 맞추기 기록으로 시작했으면 붙이지 않는다 |
```

- [ ] **Step 7: 네 길의 문서를 고친다**

| 파일 | 고침 |
|---|---|
| `conducting-step-3.md` | 「설계를 시작하는 에픽마다 …」 바로 앞에 `` 설계 대화를 시작하기 전에 `<SD>/references/epic-briefing.md` 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 할 때까지 기다린다. `` |
| `conducting-manual.md` | 같은 자리에 같은 문장. 경로는 `` 같은 폴더 `epic-briefing.md` `` |
| `conducting-team.md` 첫 문단 끝 | `` 예외는 하나다 — 설계 흐름의 「방향 확인」 은 걸음표의 작업 방식 칸이 `superpowers:brainstorming` 이어도 설명하고 기다리는 것이 먼저다. `` |
| `conducting-team.md` 「방향 확인」 행 · 보이는 것 칸 | `` 과제를 받으면 바로 시작하지 않는다. 설계 흐름이면 설계 대화를 시작하기 전에 `<SD>/references/epic-briefing.md` 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 할 때까지 기다린다 — 사용자 원문의 구조에서 뽑은 대응표와 찾은 것을 그 설명에 담는다. 설계 없이 갈 과제면 대응표와 찾은 것을 먼저 보이고 질문 창으로 확인받는다 `` |
| 같은 행 · 남는 것 칸 | `` 설계 없는 흐름이면 `흐름 승인` 줄 `` |
| `walk-table.md` 설계 흐름의 「방향 확인」 행 | 작업 방식 칸을 `—` 로. 다른 칸은 그대로 |
| `epic-handoff.md` 의 줄 둘 | 첫 문장을 Step 4 의 글로 바꾼다. `@<…>` 첨부와 그 뒤 문장은 그대로 |
| `conducting.md` 걸음 표 3 행의 「함께 읽는 것」 칸, `conducting-step-3.md` 의 「- 읽을 것:」 줄 | 둘 다 끝에 `` · `<SD>/references/epic-briefing.md`(설계 대화를 시작하기 전) `` |

- [ ] **Step 8: 통과하는지 본다**

Run: 아래를 함께 돌린다(동시 4개까지).

```bash
cd "$(git rev-parse --show-toplevel)"; export L="$(mktemp -d)"
printf '%s\n' test_epic_briefing_wiring.sh test_epic_handoff.sh test_conducting_loop.sh test_conducting_reference.sh test_walk_next.sh test_repo_literals.sh \
  | xargs -P 4 -I{} sh -c 'bash plugins/spec-distill/tests/{} >"$L/{}.log" 2>&1; echo "$? {}"'
for t in test_walk_table.py test_walk_docs.py test_conductor_toc.py; do python3 plugins/spec-distill/tests/$t >/dev/null 2>&1; echo "$? $t"; done
python3 plugins/spec-distill/scripts/walk_table.py check plugins/spec-distill/references/walk-table.md
```

기대: 모두 `0`, 마지막 줄은 `걸음표 맞음 — …`.

- [ ] **Step 9: 커밋**

```bash
git add plugins/spec-distill/references plugins/spec-distill/tests
git commit -m "feat(spec-distill): 설계 대화 전에 에픽을 먼저 설명하고 기다린다"
```

---

### Task 2: 다른 다섯 자리

**받는 AC:** AC4 · AC5 · AC6(걸음 5)

**Files:**
- Modify: `plugins/spec-distill/references/` 의 `redecompose.md` · `conducting.md` · `conducting-resume.md` · `conducting-step-5.md` · `conducting-manual.md`
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` · `plugins/spec-distill/skills/context-build/SKILL.md`
- Test: `plugins/spec-distill/tests/test_epic_briefing_wiring.sh`

**Interfaces:**
- Consumes: 과제 1 의 `SITES` 와 공용 문서의 절 이름 `다른 다섯 자리`.

- [ ] **Step 1: 테스트에 자리 일곱을 더한다** — `SITES` 끝에 잇고, 첫머리 `# guards:` 줄에 새 파일 여섯을 더한다.

```
로드맵 승인|skills/roadmap-draft/SKILL.md|4. **고치기 · 승인.**
다시 나누기 승인|references/redecompose.md|그대로 다시 나눌지
돌아온 첫 턴|references/conducting.md|돌아온 첫 턴 — 
끊고 잇기|references/conducting-resume.md|그 첫 턴에는
머지|references/conducting-step-5.md|머지 명령 줄만 준비하고
머지(손 지휘)|references/conducting-manual.md|머지 명령 줄만 준비하고
컨텍스트 쌓기의 첫 질문|skills/context-build/SKILL.md|- 이슈나 문서로 시작했으면 첫 라운드의
```

- [ ] **Step 2: 실패하는지 본다**

Run: `bash plugins/spec-distill/tests/test_epic_briefing_wiring.sh`
기대: 새 자리 일곱의 「공용 문서를 가리킨다」 만 실패(`Total: 25 | Pass: 18 | Fail: 7`).

- [ ] **Step 3: 일곱 자리를 고친다**

| 파일 | 고침 |
|---|---|
| `skills/roadmap-draft/SKILL.md` `## 4.` | 「**고치기 · 승인.**」 바로 뒤에 `` 이 결정에 필요한 배경을 질문과 함께 보인다(`${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md` 「다른 다섯 자리」). `` |
| `redecompose.md` `## 3.` | 「이어서 `AskUserQuestion` 하나로」 를 `` 이어서 이 결정에 필요한 배경을 보이고(${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md 「다른 다섯 자리」) `AskUserQuestion` 하나로 `` 로 |
| `conducting.md` 「돌아온 첫 턴」 · `conducting-resume.md` 「끊기 좋은 자리」 | 「이어 갈지 새로 시작할지를 말한다」 를 `` 이어 갈지 새로 시작할지를 말하고, 설계 대화를 이어 가면 그 배경을 붙인다(`<SD>/references/epic-briefing.md` 「다른 다섯 자리」) `` 로 |
| `conducting-resume.md` 둘째 줄 | `` - 읽을 것: `<SD>/references/epic-briefing.md`(쉬었다 설계 대화를 이어 갈 때) `` |
| `conducting-step-5.md` · `conducting-manual.md` | 「머지 명령 줄만 준비하고 머지는 사용자가 한다.」 바로 뒤에 `` 명령 줄을 낼 때 머지하면 무엇이 달라지는지 함께 보인다(`<SD>/references/epic-briefing.md` 「다른 다섯 자리」). `` 손 절차의 경로는 `` 같은 폴더 `epic-briefing.md` `` |
| `conducting.md` 걸음 표 5 행의 「함께 읽는 것」 칸, `conducting-step-5.md` 의 「- 읽을 것:」 줄 | 둘 다 끝에 `` · `<SD>/references/epic-briefing.md`(머지 명령 줄을 낼 때) `` |
| `skills/context-build/SKILL.md` 라운드 규약 | 「- `## R<n>` 은 1부터 순증한다.」 다음에 따로 된 줄로 `` - 이슈나 문서로 시작했으면 첫 라운드의 질문 본문에 배경을 붙인다(`${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md` 「다른 다섯 자리」). `` 「지금 이해」 의 한두 문장 제한과 「사용자 문제 서술은 다시 쓰지 않는다」 는 그대로 둔다 |

`context-build` 만 새 줄이고 나머지는 있는 줄에 잇는다 — E9 가 「- question 본문은 …」 줄의 첫 문장을 지우므로 그 줄에 잇지 않는다. 줄이 하나 늘어 `test_conducting_interview_stage.sh` 의 `SKILL_LINE_CAP` 을 규칙(실측 + 8)대로 669 로 올린다.

- [ ] **Step 4: 통과하는지 본다**

Run: 과제 1 의 Step 8 과 같은 꼴로 `test_epic_briefing_wiring.sh` · `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_conducting_interview_stage.sh` · `test_roadmap_draft_skill.sh` · `test_stage_read_budget.sh` · `test_plain_gate_templates.sh` 와 `shared/tests/test_skill_reference_pointers.sh`.
기대: 모두 `0`.

- [ ] **Step 5: 경로를 하나 지우면 실패하는지 본다**

커밋한 뒤 `conducting-resume.md` 의 「그 첫 턴에는」 줄에서 `epic-briefing.md` 를 지우고 `test_epic_briefing_wiring.sh` 를 돌린다. 기대: 「끊고 잇기: … 공용 문서 경로가 없다」 하나만 실패. `git checkout -- plugins/spec-distill/references/conducting-resume.md` 로 되돌리고 다시 통과를 본다.

커밋:

```bash
git add plugins/spec-distill
git commit -m "feat(spec-distill): 결정하는 다른 다섯 자리에 필요한 배경을 붙인다"
```

---

### Task 3: 판 올림과 전체 확인

**받는 AC:** AC7 · AC8

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`

- [ ] **Step 1: 판과 글을 고친다**

- 판: 이때의 `origin/main` 판에서 가운데 숫자를 하나 올린다.
- CHANGELOG: 새 판 머리 아래 `### Added` 에 둘 — 설계 대화 전에 에픽을 설명하고 시작하자고 할 때까지 기다림(지휘 skill · 손 지휘 · 팀 형식 · 직접 연 세션), 다른 다섯 자리에 배경을 붙임. `### Changed` 에 둘 — 붙여 넣는 시작 줄의 첫 문장, 기본 걸음표 「방향 확인」 의 작업 방식 칸. 자기 걸음표를 쓰는 레포는 고칠 것이 없다고 적는다.
- README: `references/epic-handoff.md` 줄 다음에 `references/epic-briefing.md` 한 줄(무엇을 정하는 문서이고 누가 읽는지).

- [ ] **Step 2: 커밋하고 전체 테스트를 기본 브랜치와 견준다**

```bash
git add plugins/spec-distill && git commit -m "chore(spec-distill): 판을 올리고 변경을 적는다"
```

`plugins/spec-distill/tests` 와 `shared/tests` 의 테스트 전부를 이 브랜치와 `origin/main` 사본에서 돌려, 이 브랜치에서만 실패하는 것을 찾는다. 파일끼리 독립이라 나눠서 함께 돌리되 다른 일이 돌고 있으면 동시 수를 줄인다. 사본은 스크래치 폴더에 두고 끝나면 지운다. 기대: 새로 실패하는 것 없음. 있으면 고치고 다시 견준다.

- [ ] **Step 3: AC 를 하나씩 확인한다**

마지막 전체 리뷰가 AC1–AC8 마다 `AC1: 구현됨 — 근거` 꼴로 답하게 하고, 설계문서 「있는 것 검토」 가 고른 것(팀 형식 「방향 확인」 · brainstorming 의 첫 메시지 · 시작 줄) 위에서 만들었는지도 묻는다. 보고는 git 이 추적하지 않는 파일에 둔다. AC8 은 `미룸` 이고 받는 곳은 #511 이다(설계문서 `## 미룸` 표에 올렸다). 아래를 돌린다. 이 스크립트는 `roadmap:` 이 없는 설계문서의 받는 곳으로 `#<번호>` 만 받는다. 경고가 나면 사용자에게 그대로 보인다.

```bash
python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-23-conductor-epic-briefing-design.md <보고 파일>
```

- [ ] **Step 4: PR 을 준비한다**

사용자가 2026-12-23 에 미리 승인했다 — 새로 실패하는 테스트가 없으면 push 하고 PR 을 열고, 그 PR 에 `/quality-gates:quality-pipeline` 을 한 번 돌린다. 머지는 사용자가 한다. 구현은 이 세션이 직접 하고 마지막에 새 리뷰어 하나가 전체를 본다(executing-plans). PR 본문에 싣는 것:

- 「테스트할 자리」 표
- AC8 을 아직 보지 않았다는 것 — 머지된 판으로 다음 에픽을 시작할 때 본다(#511)
- `plugins/spec-distill/tests/evals` 에 이번에 고친 파일을 지키는 케이스가 있는지 찾아본 결과
- `skills/context-build` · `skills/roadmap-draft` 를 고칠 다른 로드맵(E9 · E10)이 배경을 붙이라는 줄을 남겨 두어야 한다는 것. 두 세션이 열려 있으면 PR 을 열 때 알린다
