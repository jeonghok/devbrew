# 머지 뒤 지휘로 이어 가기 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 로드맵 잡기의 머지 절차 글이 머지를 묻기 전에 「이어 가는 꼴」 · 「압축 꼴」 가운데 하나를 정하고, 머지가 확인된 턴에 그 꼴대로 같은 턴에 지휘자를 부르거나 두 줄을 보이고 끝나게 한다.

**Architecture:** 모델이 읽는 글 세 곳(`pr-merge.md` · `roadmap-draft/SKILL.md` · 정본 `proceed-gate.md`)을 고치고, 머지 절차 글의 판단 문장을 `test_finish_pr_merge.sh` 가 문단 안에서 낱말로 문다. 머지 펜스 셋 · 지휘자 skill 은 건드리지 않는다.

**Tech Stack:** 마크다운 글 · bash 락(`shared/tests/assert.sh`) · 질문 자리 목록(`shared/tests/fixtures/ask-sites.tsv` → `ask_recommendation.py`).

**Spec:** `docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md`

## 구현을 시작하는 조건

- **PR #369**(넘김 맥락 정리 · `feature/handoff-compact-placement`)와 **PR #363**(`test_finish_pr_merge.sh` 픽스처)이 기본 브랜치에 머지된 뒤에 Task 1 을 시작한다. 계획은 지금 쓰고, 구현은 그때까지 기다린다.
- 예외: `plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md` 는 열린 PR 을 기다리지 않는다(설계 Constraints 「판 올림 파일의 예외」). 다만 이 계획은 그 셋을 Task 6 에서 한꺼번에 고친다 — 따로 먼저 할 이유가 없다.
- #369 가 머지되지 않고 닫히면 구현하지 않고 설계로 돌아간다(설계 Constraints 「순서」).

## Global Constraints

- 판: spec-distill `plugin.json` 은 **머지 시점 기본 브랜치의 spec-distill 판에서 minor 를 올린다**. 숫자를 미리 박지 않는다.
- 정본 `proceed-gate.md` 에 글자 `roadmap-draft` 를 쓰지 않는다 — 「로드맵 잡기」 · 「지휘자」 로 쓴다(`test_stage_prose_trim.sh`).
- 로드맵 잡기의 글(`pr-merge.md` · `roadmap-draft/SKILL.md`)에 정본 경로 글자 `proceed-gate` 를 쓰지 않는다 — 쓰면 채택자 도출(`shared/tests/adopter_derivation.sh`, 패턴 `references/proceed-gate\.md`)이 로드맵 잡기를 채택자로 끌어들인다. 이름이 필요하면 「진행 게이트 정본」.
- `pr-merge.md` · `roadmap-draft/SKILL.md` 의 새 글에 옛 설계 번호(`C4` · `C5` · `OQ6` · `AC<n>` 등) · 날짜(`20YY-MM-DD`) · 판 번호(`x.y.z`)를 쓰지 않는다(`test_stage_prose_trim.sh` 의 옛 번호 스캐너).
- 「2. 머지 묻기」 문단의 `얻음:` · `내줌:` 은 각각 정확히 3 개다(「머지」 설명 둘 · 「직접 머지」 하나) — `ask_recommendation.py` 가 그 문단의 수를 `ask-sites.tsv` 설명 수 칸과 등호로 견준다. 꼴 규칙 글에 `얻음:` · `내줌:` 낱말을 쓰지 않는다. 그 문단의 `AskUserQuestion` 글자는 하나 그대로다.
- 머지 질문의 라벨(「머지 (권장)」 · 「직접 머지」) · 선택지 수(둘) · 「(권장)」 꼬리 조건(`roadmap-pr-files: ONLY` 일 때만)은 그대로다.
- `pr-merge.md` 의 펜스 셋(`roadmap-pr` · `roadmap-merge` · `roadmap-merge-recheck` 마커 사이)과 지휘자 skill · `references/conducting*.md` 는 고치지 않는다.
- 3 걸음의 이 문장은 글자 그대로 남긴다(`test_finish_pr_merge.sh` 가 문다): 「판결 줄이 없고 `roadmap-merge-requested:` 표시 줄이 있으면 머지 요청이 이미 나갔을 수 있다 — `NONE` 으로 읽지 않고 머지 펜스 아래의 다시 확인 펜스를 돌려 그 판결대로 잇는다. 표시 줄도 없으면 `roadmap-merge: NONE` 으로 읽어 잇는다.」
- `roadmap-merge: MERGED` 글자는 로드맵 잡기 파일에 남는다(`test_stage_words.sh`).
- 「머지 뒤」 블록은 `**머지 뒤.**` 로 시작하는 줄부터 첫 빈 줄 앞까지다 — 이끄는 문장 한 줄 아래에 빈 줄 없이 `- ` 목록을 잇는다(락이 그 범위만 읽는다).
- 새 셸 코드에서 변수 바로 뒤에 한글이 오면 `${v}` 로 쓴다(bash 3.2 가 `$v` 뒤 비ASCII 글자의 바이트를 먹는다).
- 테스트는 과제마다 닿는 것만 돈다. **전체 스위트는 구현 과제에서 돌리지 않는다** — 지휘자의 머지 전 대조 한 번에 맡긴다(전체 스위트는 한 시간이 넘고 공유 잠금을 쥔다). 그래도 전체 스위트가 필요해지면 이 줄로만 돈다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner e2-impl --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'` — 못 잡으면 주인 · 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다.
- 사라지거나 뒤집히는 확인은 Task 2 의 다섯 칸 표를 **사람이** 승인한 뒤에만 지운다 — 구현 담당자가 스스로 승인하지 않는다.
- 금지: `git stash` · 다른 worktree 의 git · HEAD 뒤로 옮기기. 커밋은 pathspec 으로.

## Review Focus

모두 모델이 글을 실제로 따르는가에 달려 글 락이 재지 못한다(`docs/testing.md` 「못 지키는 글」). 각 줄은 Task 7 의 마지막 리뷰가 문단을 읽고 판정한다 — 락이 무는 낱말은 그 문장이 있다는 것까지만 지킨다.

1. 압축 꼴로 정한 대화가 판결 턴에 Skill 도구로 지휘자를 부른다 — 「머지 뒤」 목록에서 부르는 동사는 이어 가는 꼴 줄에만 있어야 한다.
2. 그만두라고 한 턴 · 다른 일을 시킨 턴의 「줄을 보인다」 가 꼴에 따라 무엇인지 두 가지로 읽힌다 — 압축 꼴로 정한 대화는 `/compact`(또는 `/new`) 줄과 지휘자 줄, 이어 가는 꼴로 정한 대화는 지휘자 줄만이어야 한다.
3. 판결 턴에 정한 꼴을 찾지 못한다 — 기다림 줄(`머지 뒤 꼴:`)에 남긴 꼴을 읽고, 없으면 압축 꼴로 간다는 두 문장이 함께 있어야 한다.
4. 「머지」 설명이 정한 꼴과 다른 결과를 말한다(예: 압축 꼴인데 이어 가는 꼴의 설명) — 질문 앞 줄의 꼴과 설명이 같은 꼴이어야 한다.
5. 「3. 머지」 문단과 「머지 뒤」 블록이 서로 다른 끝 동작을 말한다 — 3 걸음의 끝 문장 · 「판결대로 잇는다」 자리 · polite stop 문장이 모두 「머지 뒤」 를 가리켜야 한다.

## 설계 「Deferred to plan」 표의 반영

| # | 반영 |
|---|---|
| a5b25438#r1.1 — 기타 칸으로 꼴을 뒤집는 길을 화면에서 알리는가 | 알린다. 질문 앞 한 줄에 정한 꼴 · 까닭 · 뒤집는 길을 함께 보인다 — Task 3(낱말 `정한 꼴 · 까닭 · 뒤집는 길`) |
| f7e40deb#r1.1 — 알릴 곳 수 | 이미 반영됨 — 설계 Goals 6 이 「세 곳」 이다. 할 일 없음 |
| 50f293bd#r2.1 — README 줄 | README 줄 65 「다음 세션은 그 로드맵의 지휘 절차로 시작합니다」 를 고치고 설계 6절의 「없음」 을 그 줄로 바로잡는다 — Task 6 |
| f3fa7257#r2.1 — 그만두기 · 다른 일 행의 보이는 줄 | 「머지 뒤」 의 그 줄을 보이는 줄로 풀어 쓴다(압축 꼴로 정한 대화는 `/compact` 줄과 지휘자 줄, 이어 가는 꼴로 정한 대화는 지휘자 줄만) — Task 4 |
| 5ad61d3d#r2.1 — 「머지」 설명의 결과를 무는 확인 | 락 행 더함: `이 세션이 바로 지휘를 시작한다` · `` `/compact` 와 지휘자 줄을 보인다 `` 를 「머지 묻기」 문단 안에서 문다 — Task 3 |
| 2e6610eb#r2.1 — 닿는 시험 목록 | 고치는 파일을 읽는 시험을 이름과 `--emit-scanned` 로 도출해 돈다 — Task 7 의 도출 스크립트 |

리더가 더한 지적(표에서 빠진 것): 「3. 머지」 문단 끝 문장 「마지막 줄이 `roadmap-merge: MERGED` 면 지휘자 줄을 보이고 턴을 끝내며(머지 안내 없이) …」 를 꼴 둘로 갈라 쓰고, 같은 문단의 「판결대로 잇는다」 자리도 「머지 뒤」 를 따르게 하며, 옛 문장의 부재를 문다 — Task 4. 그 문단에서 고칠 「판결대로 잇」 자리는 셋이다(알림이 온 턴 · 알림보다 먼저 말을 건 턴 · 그만둔 턴). 위에서 글자 그대로 남기는 다시 확인 문장의 「그 판결대로 잇는다」 는 고치지 않는다 — 다시 확인 펜스의 `MERGED` 도 「머지 뒤」 를 따른다고 그 블록이 적는다.

## AC 대응

| AC | 과제 · 확인 |
|---|---|
| AC1 | Task 3 — `질문을 띄우기 전에 머지 뒤 꼴을 정한다` · `들어 있으면 압축 꼴, 없으면 이어 가는 꼴` · `다르게 정하고 이유를 밝힌다` · `숫자 문턱은 두지 않는다` |
| AC2 | Task 3 — 「머지」 설명 꼴마다(`이 세션이 바로 지휘를 시작한다` · `` `/compact` 와 지휘자 줄을 보인다 ``) · `ask-sites.tsv` 설명 수 3 · 라벨 · 꼬리 조건 기존 단언 |
| AC3 | Task 4 — `이어 가는 꼴이면 같은 턴에 Skill 도구로 지휘자를` |
| AC4 | Task 4 — `압축 꼴이면 같은 턴에 지휘자를 부르지 않는다` · 두 줄 · 위치 · 턴 끝 |
| AC5 | Task 4 — `받지 못했다」 줄이 있으면 꼴과 무관하게 부르지 않는다` · `지휘자 줄을 보이는 갈래마다 그 앞에 `/compact`` · NONE · 직접 머지 · 절을 건너뜀 · `roadmap-pr: NONE` 줄 |
| AC6 | Task 3 — `「여기서 계속」 은 이어 가는 꼴로` · `「`/compact` 후」 · 「`/new` 후」 는 압축 꼴로` |
| AC7 | Task 4 — `꼴을 알 수 없으면 압축 꼴` · 기다림 줄 `머지 뒤 꼴:` |
| AC8 | Task 4 — `부르지 못하면 사유 한 줄` · Task 5 — 지휘자 줄 블록의 공백 경로 문장 |
| AC14 | Task 4 — `그만두라고 한 턴과 다른 일을 시킨 턴에는 꼴과 무관하게 부르지 않는다` · `판결만 물은 턴은 다른 일이 아니다` |
| AC15 | Task 5 — `pr-merge.md` · `SKILL.md` 에 `proceed-gate` 부재 |
| AC16 | Task 4 — `진입 단계를 건너뛰지 않고` |
| AC9 | Task 5 Step 4 · 5 — 넘김 표 행 · 「정상 끝」 문장 · `roadmap-draft` 0 건(정본 행이 같은 말인지는 Task 7 리뷰) |
| AC10 | Task 2 승인 표 · Task 3 · 4 의 락 · Task 6 Step 4 `removed-tests.md` · Task 7 Step 6 PR 본문 |
| AC11 | Task 6 Step 1 · 2 |
| AC12 | Task 7 Step 2 |
| AC13 | Task 7 Step 6 — PR 본문 「알림」 절(보낸 사실은 지휘자가 PR 을 열 때) |

## 파일 지도

| 파일 | 맡는 것 | 과제 |
|---|---|---|
| `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | 「머지 뒤」 블록(판결 × 꼴의 갈래) · 「2. 머지 묻기」(꼴 정하기 · 설명) · 「3. 머지」(기다림 줄 · 잇기 · 끝 문장) | 3 · 4 |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 지휘자 줄 블록 아래 문단 한 문장 | 5 |
| `plugins/spec-distill/references/proceed-gate.md` | 넘김 표 「로드맵 잡기 → 지휘자」 행 · 「정상 끝」 문장 · 가드 2 자리 문장 | 5 |
| `plugins/spec-distill/tests/test_finish_pr_merge.sh` | 위 글의 낱말 락(줄 63–70 의 AC10 묶음 근처) | 3 · 4 · 5 |
| `shared/tests/fixtures/ask-sites.tsv` | 「2. 머지 묻기」 행의 설명 수 2 → 3 | 3 |
| `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md` · `docs/removed-tests.md` | 판 · 기록 | 6 |

---

### Task 1: 다시 확인 — 설계가 기댄 자리가 지금도 그런가

설계 · 리더 지시대로 첫 과제다. 고치지 않는다. 하나라도 다르면 **멈추고** 다른 자리와 원문을 보고한다.

**Files:** 읽기만.

- [ ] **Step 1: 브랜치를 기본 브랜치 위로 맞춘다**

Run: `git fetch origin && gh pr view 369 --json state,mergedAt && gh pr view 363 --json state,mergedAt`
Expected: 둘 다 `"state":"MERGED"`. 아니면 멈춘다(「구현을 시작하는 조건」).
그 뒤 `git merge --no-edit origin/main` (충돌이면 멈추고 보고).

- [ ] **Step 2: 정본 글이 설계 4절의 낱말 그대로인가**

`plugins/spec-distill/references/proceed-gate.md` 에서 확인한다(2026-12-01 에 #369 브랜치에서 본 글):
- `## 넘김 표` 의 행 `| 로드맵 잡기 → 지휘자 | — | — | 게이트 아님 — 로드맵 잡기의 머지 뒤 끝 줄이 정한다 |` (머리 `| 넘김 | 게이트 주인 | `/compact` | 게이트 꼴 |`)
- `**이어 가는 게이트 — 선택지 셋.**` 문단에 「기타 칸에 「`/compact` 후」 · 「`/new` 후」(같은 뜻의 말 포함)를 적으면」 과 「「여기서 계속」(같은 뜻의 말 포함)은 ① 로 읽는다」
- `**기타 칸 — 「여기서 계속」.**` 문단
- 「로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다」
- 「이 가드는 압축 게이트의 ①/② 와 이어 가는 게이트의 기타 칸 「`/compact` 후」 · 「`/new` 후」 에 선다.」

- [ ] **Step 3: 머지 절차 글과 시험이 이 계획이 인용한 그대로인가**

- `pr-merge.md` 에 「머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다」 · 「지휘자 줄을 보이고 턴을 끝내며(머지 안내 없이)」 · 「지휘자 줄을 보이고 턴을 끝내는 완료 동작은 판결을 받은 턴에 한다」 · 「끝낸 출력에 판결 줄이 이미 있으면 그 판결대로 잇는다」 가 있고, Global Constraints 의 글자 그대로 남길 문장이 있다.
- `test_finish_pr_merge.sh` 에 `lacks '여기서 계속'` 과 `has '머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다'` 가 있고 `ASK=` · `STEP3=` 변수가 있다.
- `ask-sites.tsv` 에 경로가 `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`, 종류가 `꼬리`, 앵커가 `2. **머지 묻기.**` 로 시작하고 덮는 수 1 · 설명 수 2 인 행이 있다.
- `roadmap-draft/SKILL.md` 의 `**지휘자 줄 — 로드맵 PR 이 머지된 뒤**` 블록 아래 문단에 「경로에 공백이 있으면」 이 있다.
- `plugins/spec-distill/skills/epic-conductor/SKILL.md` frontmatter 에 `disable-model-invocation` 이 없다.
- `plugins/spec-distill/README.md` 에 「다음 세션은 그 로드맵의 지휘 절차로 시작합니다」 가 있다.

- [ ] **Step 4: 갈라진 방향 — 얻음 · 내줌 장치가 남아 있는가**

Run: `test -f shared/tests/fixtures/ask-sites.tsv && test -f shared/tests/ask_recommendation.py && echo kept`
Expected: `kept`. 걷혔으면(화면 글 로드맵 E2 가 먼저 머지됨) Task 3 의 Step 1(tsv) · Step 4 의 `test_ask_recommendation.sh` 를 하지 않고 「머지」 설명은 그때 기본 브랜치의 규칙대로 쓴다 — 그 사실을 보고에 적는다(멈추지는 않는다 — 설계가 정한 갈래다).

- [ ] **Step 5: 본 것을 보고 파일에 적는다** — 같으면 「다시 확인: 설계와 같다」 한 줄, 다르면 자리마다 원문. 커밋하지 않는다.

---

### Task 2: 지우고 뒤집는 확인 둘의 승인 (사람 몫)

구현 담당자는 이 표를 만들어 사람에게 묻는 자리로 돌려보내고(subagent 면 `NEEDS_CONTEXT`, 담당자 세션이면 물음 파일) 답을 기다린다. 스스로 승인하지 않는다. 승인 전에는 Task 3 의 Step 3 · Task 4 의 Step 3 의 지우기를 커밋하지 않는다.

**Files:** 없음(표는 PR 본문 초안 파일에 옮긴다 — Task 7).

- [ ] **Step 1: 다섯 칸 표를 보인다** (`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」)

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `plugins/spec-distill/tests/test_finish_pr_merge.sh` · `lacks '여기서 계속'`(AC10 부재) | 지우기 — 사용자 결정으로 동작을 뒤집어 지킬 문장이 없다. 새 글은 이 낱말을 기타 칸 규칙으로 쓴다 | 머지 절차 글에 같은 턴에 지휘자를 부르는 갈래가 없다 | 열어 봄 — `여기서 계속` 을 무는 다른 시험(`test_seed_at_path_handoff.sh` · `test_end_gates.sh` 등)은 정본 · 다른 skill 을 문다. 머지 절차 글을 무는 것은 없다 | 아니다 |
| `plugins/spec-distill/tests/test_finish_pr_merge.sh` · `has '머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다'` | 뒤집기 — 같은 파일에서 `언제나 지휘자를 부르는 명령 줄` 의 부재 확인으로 바꾼다 | 머지가 확인되면 언제나 줄을 보이고 끝낸다 | 열어 봄 — 같은 문장을 무는 다른 시험 없음 | 아니다 |

- [ ] **Step 2: 답을 기록한다** — 승인이면 표와 답을 Task 7 의 PR 본문 초안에 옮길 수 있게 보고 파일에 적는다. 거절 · 수정이면 그 말대로 Task 3 · 4 를 고치고 다시 묻는다.

---

### Task 3: 「2. 머지 묻기」 — 묻기 전에 꼴을 정하고 「머지」 설명이 결과를 밝힌다

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` — `2. **머지 묻기.**` 로 시작하는 한 줄
- Modify: `shared/tests/fixtures/ask-sites.tsv` — 그 행의 마지막 칸
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` — `ASK=` 의 두 단언 바로 아래, 그리고 줄 68

**Interfaces:**
- Produces: 「머지 묻기」 문단의 꼴 이름 두 낱말 「이어 가는 꼴」 · 「압축 꼴」 — Task 4 · 5 가 같은 낱말을 쓴다.

- [ ] **Step 1: 실패하는 확인을 쓴다**

`ask-sites.tsv` 의 그 행 마지막 칸 `2` → `3`.

`test_finish_pr_merge.sh` 의 `assert_contains "$ASK" '`MIXED` 나 `UNKNOWN` 이면 …` 줄 바로 아래에:

```bash
# 머지 묻기 — 질문 앞에 머지 뒤 꼴을 정하고, 「머지」 설명이 그 꼴의 결과를 밝히고, 기타 칸이 꼴을 뒤집는다
ask_has() { assert_contains "$ASK" "$1" "머지 묻기: ${1}"; }
ask_has '질문을 띄우기 전에 머지 뒤 꼴을 정한다'
ask_has '들어 있으면 압축 꼴, 없으면 이어 가는 꼴'
ask_has '다르게 정하고 이유를 밝힌다'
ask_has '숫자 문턱은 두지 않는다'
ask_has '정한 꼴 · 까닭 · 뒤집는 길'
ask_has '이 세션이 바로 지휘를 시작한다'
ask_has '`/compact` 와 지휘자 줄을 보인다'
ask_has '「여기서 계속」 은 이어 가는 꼴로'
ask_has '「`/compact` 후」 · 「`/new` 후」 는 압축 꼴로'
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | grep -E '✗' ; bash shared/tests/test_ask_recommendation.sh 2>&1 | grep -E '✗'`
Expected: 「머지 묻기: …」 아홉 줄이 ✗, `test_ask_recommendation.sh` 가 `pr-merge.md` 행에서 ⑤(설명 수 3 ≠ 2).

- [ ] **Step 3: 승인된 지우기 — 줄 68 `lacks '여기서 계속'` 줄을 지운다** (Task 2 승인 뒤에만)

- [ ] **Step 4: `pr-merge.md` 의 `2. **머지 묻기.**` 줄을 고친다**

한 줄(한 문단)로 둔다. 문장은 구현자가 다듬되 위 아홉 낱말을 글자 그대로 담고, 뜻은 설계 1절을 지킨다:
- 첫머리: 질문을 띄우기 전에 머지 뒤 꼴을 정한다 — 기본은 이 대화에 앞 단계(의도 맞추기 · 컨텍스트 쌓기)의 질문과 조사가 들어 있으면 압축 꼴, 없으면 이어 가는 꼴. 일의 모양이 다르면 다르게 정하고 이유를 밝힌다. 숫자 문턱은 두지 않는다. 질문 앞 글에 정한 꼴 · 까닭 · 뒤집는 길(압축 꼴이면 기타 칸에 「여기서 계속」, 이어 가는 꼴이면 「`/compact` 후」)을 한 줄로 보인다.
- 질문 문장은 그대로. 글에는 「머지」 설명을 꼴마다 하나씩 둘 다 적고, 질문에는 정한 꼴의 것 하나만 싣는다(라벨은 지금처럼 꼬리 조건에 따라 「머지 (권장)」 또는 「머지」):
  - 이어 가는 꼴 — 얻음: CI 검사 뒤 PR 을 기본 브랜치에 합치고, 머지가 확인되면 이 세션이 바로 지휘를 시작한다 · 내줌: 합친 뒤에는 되돌리기 번거롭고, 지휘가 자리에 없는 턴에 시작될 수 있다.
  - 압축 꼴 — 얻음: CI 검사 뒤 PR 을 기본 브랜치에 합치고, 머지가 확인되면 `/compact` 와 지휘자 줄을 보인다 · 내줌: 합친 뒤에는 되돌리기 번거롭고, 지휘를 시작하려면 두 줄을 직접 입력해야 한다.
- 「직접 머지」 설명은 그대로. 「(권장)」 꼬리 문장 둘과 답 읽기 문장은 그대로.
- 기타 칸: 「여기서 계속」 은 이어 가는 꼴로, 「`/compact` 후」 · 「`/new` 후」 는 압축 꼴로 간다(같은 뜻의 말 포함 · 「`/new` 후」 면 첫 줄이 `/new`). 머지를 하겠다는 뜻인지 불분명하면 다시 묻는다.
- 이 줄 안의 `얻음:` · `내줌:` 은 각각 3 개다(Global Constraints).

- [ ] **Step 5: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | tail -3; bash shared/tests/test_ask_recommendation.sh 2>&1 | tail -3; bash plugins/spec-distill/tests/test_stage_prose_trim.sh 2>&1 | grep '✗'`
Expected: 앞 둘 실패 0. 셋째는 출력 없음.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md shared/tests/fixtures/ask-sites.tsv plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit -m "feat(spec-distill): 머지를 묻기 전에 머지 뒤 꼴을 정하고 「머지」 설명에 밝힌다"
```

---

### Task 4: 「머지 뒤」 · 「3. 머지」 — 머지가 확인된 턴의 갈래

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` — `**머지 뒤.**` 문단(줄 3), `3. **머지.**` 줄
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` — 줄 69 근처

**Interfaces:**
- Consumes: Task 3 의 꼴 이름 「이어 가는 꼴」 · 「압축 꼴」.
- Produces: 기다림 줄의 표지 `머지 뒤 꼴:` — 판결 턴에 꼴을 다시 읽는 자리.

- [ ] **Step 1: 실패하는 확인을 쓴다**

줄 69 의 `has '머지가 확인되면 언제나 …'` 는 Step 3 에서 지운다. 그 자리 아래에:

```bash
# 머지 뒤 — 판결 × 꼴의 갈래(설계 2절의 표)
AFTER="$(awk 'index($0,"**머지 뒤.**")==1{f=1} f&&/^$/{exit} f' "$PR")"
assert_contains "$AFTER" '**머지 뒤.**' "전제: 「머지 뒤」 블록을 뽑았다 — 아래 칸이 공허하지 않다"
after_has() { assert_contains "$AFTER" "$1" "머지 뒤: ${1}"; }
after_has '다시 확인 펜스의 `MERGED` 도 같다'
after_has '이어 가는 꼴이면 같은 턴에 Skill 도구로 지휘자를'
after_has '진입 단계를 건너뛰지 않고'
after_has '압축 꼴이면 같은 턴에 지휘자를 부르지 않는다'
after_has '지휘자 줄을 보이는 갈래마다 그 앞에 `/compact`'
after_has '받지 못했다」 줄이 있으면 꼴과 무관하게 부르지 않는다'
after_has '꼴을 알 수 없으면 압축 꼴'
after_has '그만두라고 한 턴과 다른 일을 시킨 턴에는 꼴과 무관하게 부르지 않는다'
after_has '판결만 물은 턴은 다른 일이 아니다'
after_has '부르지 못하면 사유 한 줄'
lacks '언제나 지휘자를 부르는 명령 줄'      # 옛 「언제나 멈춘다」 로 돌아가지 않는다(양성 짝: 위 after_has)
# 3 걸음 — 기다림 줄에 꼴을 남기고, 판결은 「머지 뒤」 대로 잇는다
assert_contains "$STEP3" '머지 뒤 꼴:' "3 걸음: 기다림 줄에 정한 꼴을 덧붙인다"
assert_contains "$STEP3" '「머지 뒤」 대로' "3 걸음: 판결을 「머지 뒤」 의 갈래대로 잇는다(아래 부재의 양성 짝)"
assert_not_contains "$STEP3" '지휘자 줄을 보이고 턴을 끝내며(머지 안내 없이)' "3 걸음(부재): 옛 끝 문장 — MERGED 면 언제나 줄을 보이고 끝낸다"
assert_not_contains "$STEP3" '지휘자 줄을 보이고 턴을 끝내는 완료 동작은' "3 걸음(부재): 옛 완료 동작 문장"
assert_not_contains "$STEP3" '판결 줄이 이미 있으면 그 판결대로 잇는다' "3 걸음(부재): 그만둔 턴이 「머지 뒤」 를 거치지 않고 잇는 옛 문장"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | grep '✗'`
Expected: `다시 확인 펜스의 \`MERGED\` 도 같다` 를 뺀 머지 뒤 아홉 줄 · `lacks` 한 줄 · 3 걸음 다섯 줄이 ✗(옛 문장이 있어 부재 셋이 ✗).

- [ ] **Step 3: 승인된 뒤집기 — 줄 69 의 `has '머지가 확인되면 언제나 …'` 줄을 지운다** (Task 2 승인 뒤에만). 줄 63 의 주석도 「머지가 확인되면 정한 꼴대로 잇는다」 로 고친다.

- [ ] **Step 4: `**머지 뒤.**` 블록을 고쳐 쓴다**

이끄는 문장 한 줄 + 빈 줄 없는 `- ` 목록. 위 열 낱말을 글자 그대로 담고 설계 2절의 표를 빠짐없이 옮긴다:
- 이끄는 문장: 머지가 확인된 턴(마지막 줄이 `roadmap-merge: MERGED` — 다시 확인 펜스의 `MERGED` 도 같다)과 이 절의 다른 끝은 「2. 머지 묻기」 에서 정한 꼴을 따른다.
- `MERGED` · 원격을 받음 — 이어 가는 꼴이면 같은 턴에 Skill 도구로 지휘자를 로드맵 절대경로 인자로 부르고 지휘자 줄은 보이지 않는다. 부른 뒤에는 지휘자의 진입 단계를 건너뛰지 않고 그대로 따른다(규모 알림은 그 진입 단계가 한다). 부르지 않고 설명만 하고 끝내면 polite stop 이다.
- `MERGED` · 원격을 받음 — 압축 꼴이면 같은 턴에 지휘자를 부르지 않는다. `/compact`(기타 칸이 「`/new` 후」 면 `/new`) 한 줄 · 지휘자 줄 한 줄 · 따로 입력하라는 안내 · 위치를 보이고 턴을 끝낸다. 다음 턴은 사용자가 그 명령을 친 뒤에만 잇는다.
- 「머지 뒤 origin 을 받지 못했다」 줄이 있으면 꼴과 무관하게 부르지 않는다 — 그 줄과 지휘자 줄을 보이고 턴을 끝낸다.
- `roadmap-merge: NONE` · 「직접 머지」 — 부르지 않는다. PR 주소 · 지휘자 줄 · 머지된 뒤 입력하라는 안내를 보이고 턴을 끝낸다.
- 절을 건너뜀 · `roadmap-pr: NONE` — 부르지 않는다. 지휘자 줄과 그 커밋이 기본 브랜치에 머지된 뒤 열라는 안내를 보인다. 꼴을 정한 적이 없으므로 지휘자 줄을 보이기 직전에 「2. 머지 묻기」 의 기본으로 정한다.
- 압축 꼴이면 지휘자 줄을 보이는 갈래마다 그 앞에 `/compact`(또는 `/new`) 한 줄과 따로 입력하라는 안내를 보인다. 이어 가는 꼴이면 지휘자 줄만 보인다.
- 판결이 온 턴에 꼴을 알 수 없으면 압축 꼴로 간다(기다림 줄의 `머지 뒤 꼴:` 이 남아 있지 않을 때).
- 그만두라고 한 턴과 다른 일을 시킨 턴에는 꼴과 무관하게 부르지 않는다 — 그 사용자 말이 먼저다. 보이는 줄은 정한 꼴의 줄이다: 압축 꼴로 정한 대화는 `/compact`(또는 `/new`) 줄과 지휘자 줄, 이어 가는 꼴로 정한 대화는 지휘자 줄만. 그만두라고 한 턴은 줄을 보이고 끝내고, 다른 일을 시킨 턴은 줄을 보인 뒤 그 일을 한다. 그 턴에 지휘를 시작하라고 함께 말했으면 이어 가는 꼴대로 부른다.
- 판결만 물은 턴은 다른 일이 아니다(「머지 됐어?」 같은 말) — 판결과 꼴에 맞는 줄대로 간다.
- 지휘자를 부르지 못하면 사유 한 줄 · 지휘자 줄(만들 수 있으면) · 위치를 보이고 턴을 끝낸다(skill 을 찾지 못함 · 거부 · 로드맵 경로를 치환하지 못함 · 경로에 공백이 있음).

- [ ] **Step 5: `3. **머지.**` 줄을 고친다** (Global Constraints 의 글자 그대로 남길 문장은 손대지 않는다)
- 기다림 줄: `[spec-distill] PR 머지를 기다린다 — CI 검사가 끝나면 머지하고 이어 간다(검사는 30분까지 기다린다): <PR 주소> · 머지 뒤 꼴: <이어 가는 꼴(같은 턴에 지휘를 시작한다) | 압축 꼴(`/compact` 와 지휘자 줄을 보인다)>`. 「지휘자 줄은 아직 보이지 않는다」 는 그대로.
- 「판결대로 잇」 세 자리(알림이 온 턴 · 알림보다 먼저 말을 건 턴 · 그만둔 턴의 「끝낸 출력에 판결 줄이 이미 있으면 …」)를 「「머지 뒤」 대로 잇는다」 꼴로 바꾼다. 그만둔 턴 · 다른 일을 시킨 턴은 「머지 뒤」 의 그 줄을 가리킨다.
- polite stop 문장: 「이 기다림은 polite stop 이 아니다 — 완료 동작(이어 가는 꼴은 같은 턴에 지휘자를 부르고, 압축 꼴은 두 줄을 보이고 턴을 끝낸다)은 판결을 받은 턴에 한다.」 의 뜻으로.
- 끝 문장: 마지막 줄이 무엇이든 「머지 뒤」 대로 끝낸다 — `MERGED` 면 정한 꼴대로(머지 안내 없이), `NONE` 이거나 「직접 머지」 면 지휘자 줄 앞에 PR 주소와 함께 지휘 세션을 이 PR 이 머지된 뒤 열라고 알린다(압축 꼴이면 `/compact` 줄도).

- [ ] **Step 6: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | tail -3; bash plugins/spec-distill/tests/test_stage_prose_trim.sh 2>&1 | grep '✗'; bash plugins/spec-distill/tests/test_stage_words.sh 2>&1 | grep '✗'`
Expected: 첫째 실패 0, 나머지 출력 없음.

- [ ] **Step 7: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit -m "feat(spec-distill): 머지가 확인된 턴에 정한 꼴대로 지휘자를 부르거나 두 줄을 보인다"
```

---

### Task 5: 지휘자 줄 블록 · 정본

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` — `` `/spec-distill:epic-conductor <roadmap-path>` `` 줄 다음 문단
- Modify: `plugins/spec-distill/references/proceed-gate.md` — 넘김 표 행 · 「정상 끝」 문장 · 가드 2 자리 문장
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh`

**Interfaces:**
- Consumes: 「이어 가는 꼴」 · 「압축 꼴」.

- [ ] **Step 1: 실패하는 확인을 쓴다** (Task 4 의 블록 아래)

```bash
# 지휘자 줄 블록 — 이어 가는 꼴은 줄을 보이지 않고 같은 인자로 부른다
SKP="$(awk '$0=="`/spec-distill:epic-conductor <roadmap-path>`"{f=1;next} f&&NF{print;exit}' "$RDS")"
assert_contains "$SKP" '경로에 공백이 있으면' "지휘자 줄 블록: 부르지 못하는 갈래 문장이 그대로다(아래 칸의 양성 짝)"
assert_contains "$SKP" '이어 가는 꼴에서는 이 줄을 보이지 않고' "지휘자 줄 블록: 이어 가는 꼴은 줄 대신 지휘자를 부른다"
# 로드맵 잡기 글에 정본 경로가 없다 — 있으면 채택자 도출이 로드맵 잡기를 채택자로 끌어들인다(양성 짝: 위 AFTER · SKP 단언)
assert_not_contains "$(cat "$PR")" 'proceed-gate' "pr-merge.md: 정본 파일 경로가 없다"
assert_not_contains "$(cat "$RDS")" 'proceed-gate' "roadmap-draft SKILL.md: 정본 파일 경로가 없다"
```

- [ ] **Step 2: 실패를 본다** — `이어 가는 꼴에서는 이 줄을 보이지 않고` 한 줄만 ✗. 부재 둘은 지금도 통과하므로 한 번 망가뜨려 본다: `pr-merge.md` 끝에 `proceed-gate` 한 줄을 임시로 더해 ✗ 를 보고 되돌린다(`git diff -- plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` 가 비었는지 확인).

- [ ] **Step 3: `SKILL.md` 문단에 한 문장을 더한다** — 블록 제목과 줄 꼴은 그대로. 「이어 가는 꼴에서는 이 줄을 보이지 않고 같은 인자로 지휘자를 부른다(「머지 뒤」 — 머지 절차 글). 치환하지 못하거나 경로에 공백이 있으면 이어 가는 꼴에서도 부르지 않는다.」 의 뜻. 「경로에 공백이 있으면」 문장은 그대로.

- [ ] **Step 4: 정본 세 자리를 고친다** (`roadmap-draft` 글자 금지)
- 넘김 표 행: `| 로드맵 잡기 → 지휘자 | — | 꼴을 따른다 | 게이트 아님 — 로드맵 잡기의 머지 질문이 정한다: 앞 단계를 안고 온 대화면 머지 뒤 두 줄, 아니면 같은 턴에 지휘자 |`
- 「로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다」 → 「로드맵 잡기의 정상 끝은 머지 질문에서 정한 꼴을 따른다 — 같은 턴에 지휘자를 부르거나 두 줄을 보인다」
- 가드 2 자리 문장: 「이 가드는 압축 게이트의 ①/② 와 이어 가는 게이트의 기타 칸 「`/compact` 후」 · 「`/new` 후」, 그리고 로드맵 잡기가 머지 뒤 압축 꼴로 보이는 두 줄에 선다.」

- [ ] **Step 5: 통과와 정본 확인을 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | tail -3; for t in test_proceed_gate_adopters test_stage_prose_trim test_decompose_surface test_entry_guidance test_seed_at_path_handoff test_next_session_command test_compression_adopters; do bash plugins/spec-distill/tests/$t.sh 2>&1 | grep -E '✗' | sed "s/^/$t: /"; done; grep -c 'roadmap-draft' plugins/spec-distill/references/proceed-gate.md`
Expected: 첫째 실패 0, 루프 출력 없음, 마지막 `0`.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit -m "feat(spec-distill): 지휘자 줄 블록과 정본이 머지 뒤 꼴을 따른다"
```

---

### Task 6: 판 · 기록

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`(줄 65 근처) · `docs/removed-tests.md` · 설계문서 6절의 README 줄

- [ ] **Step 1: 판** — `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 `version` 에서 minor 를 올리고 patch 를 0 으로. 다른 열린 PR 이 같은 판을 잡았으면 머지 시점에 다시 맞춘다(같은 판은 조용히 합쳐진다 — 합치기 전에 기본 브랜치 판을 다시 본다).

- [ ] **Step 2: CHANGELOG** — 맨 위에 `## [<새 판>] — <머지 날>` · `### Changed` 에: 머지 질문 전에 꼴을 정한다 · 이어 가는 꼴은 머지가 확인된 턴에 같은 턴에 지휘자를 부른다 · 압축 꼴은 `/compact` 와 지휘자 줄을 보이고 끝낸다 · 이어 갈 수 없는 갈래도 압축 꼴이면 `/compact` 줄 · 정본 넘김 표 행과 「정상 끝」 문장. 그리고 재결정 세 칸(설계 `## 재결정 기록` 의 세 행: 원래 → 재결정 · 근거)을 한 줄씩. 호출 이름은 그대로라고 적는다.

- [ ] **Step 3: README** — 「다음 세션은 그 로드맵의 지휘 절차로 시작합니다」 를 「로드맵 PR 이 머지되면 앞 단계를 안은 대화는 `/compact` 뒤 지휘자를 부르고, 가벼운 대화는 같은 세션이 바로 지휘를 시작합니다」 의 뜻으로. 설계문서 6절의 「README 에 머지 뒤 흐름을 적은 줄이 있으면 맞춘다(2026-11-30 기준 없음)」 를 「README 줄 65 「다음 세션은 그 로드맵의 지휘 절차로 시작합니다」 를 맞춘다」 로 바로잡는다(사실 정정 — 결정은 그대로).

- [ ] **Step 4: 지운 테스트 기록** — Task 2 에서 승인된 행마다 `docs/removed-tests.md` `## 항목` 끝에 파일의 줄 꼴대로 한 줄(`- <머지 날> · plugins/spec-distill/tests/test_finish_pr_merge.sh · <케이스> · 지키던 것: … · 판정: … · 지금 지키는 것: … · PR #<번호>`). 뒤집은 행의 「지금 지키는 것」 은 「같은 파일의 `언제나 지휘자를 부르는 명령 줄` 부재 확인 — 옛 동작으로 돌아가는 것을 막는다」, 지운 행은 「없음 — 받아들임(사용자 결정으로 같은 턴 호출이 동작이 됐다)」. PR 번호는 PR 을 연 뒤 채운다.

- [ ] **Step 5: 닿는 시험** — `git grep -l -E 'CHANGELOG|plugin\.json|removed-tests|spec-distill/README' -- 'plugins/spec-distill/tests/test_*' 'shared/tests/test_*'` 로 나온 시험을 돈다(셸은 `bash <t>`, python 은 `python3 tools/suite/run_unittest_dir.py <폴더> <파일 이름>`). Expected: 실패 0.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md docs/removed-tests.md docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md
git commit -m "chore(spec-distill): 머지 뒤 꼴의 판 올림과 기록"
```

---

### Task 7: 닿는 시험 · 마지막 리뷰 · PR 준비

**Files:**
- Modify: 설계문서 `## 미룸` (미룬 것이 있으면)
- Create(추적 안 함): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E2/final-review-ac.md` · 같은 폴더의 `pr-body.md`

- [ ] **Step 1: 닿는 시험을 도출해 돈다** — 아래 스크립트를 TMPDIR 에 두고 돌려 목록을 얻는다(레포에 넣지 않는다).

```bash
#!/usr/bin/env bash
# 이 브랜치가 바꾼 파일을 읽는 시험: 이름으로 읽는 것 + --emit-scanned 가 그 파일을 내는 것 + 질문 자리 검사
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
CHANGED="$(git diff --name-only origin/main...HEAD)"
{
  for f in $CHANGED; do
    k="${f#plugins/*/}"
    git grep -l -F -- "$k" -- 'plugins/*/tests/test_*' 'shared/tests/test_*'
  done
  git grep -l -E 'roadmap-draft/\*|skills/roadmap-draft' -- 'plugins/*/tests/test_*' 'shared/tests/test_*'
  for t in $(git grep -l -F -- '= "--emit-scanned"' -- 'plugins/*/tests/test_*.sh' 'shared/tests/test_*.sh'); do
    out="$(bash "$t" --emit-scanned 2>/dev/null)" || continue
    for f in $CHANGED; do printf '%s\n' "$out" | grep -qxF -- "$f" && { printf '%s\n' "$t"; break; }; done
  done
  printf '%s\n' shared/tests/test_ask_recommendation.sh
} | sort -u
```

목록의 셸 시험은 `bash <t>`, python 시험은 `python3 tools/suite/run_unittest_dir.py <폴더> <파일 이름>` 으로 돈다. Expected: 실패 0. 실패가 있으면 그 이름과 출력을 보고하고, 이 브랜치가 바꾼 글 · 시험과 닿는지 가린다(worktree 에서만 나는 기존 실패가 있다 — 닿지 않으면 그렇다고 적는다). 전체 스위트는 돌리지 않는다 — 지휘자의 머지 전 대조가 한 번 돈다.

- [ ] **Step 2: 손대지 않을 것을 확인한다(AC12)**

Run: `git diff --name-only origin/main...HEAD | grep -E 'skills/epic-conductor/|references/conducting' ; for m in roadmap-pr roadmap-merge roadmap-merge-recheck; do diff <(git show origin/main:plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md | awk -v b="<!-- $m:begin -->" -v e="<!-- $m:end -->" 'index($0,b){f=1;next} index($0,e){f=0} f') <(awk -v b="<!-- $m:begin -->" -v e="<!-- $m:end -->" 'index($0,b){f=1;next} index($0,e){f=0} f' plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md) >/dev/null || echo "펜스 바뀜: $m"; done`
Expected: 출력 없음.

- [ ] **Step 3: 마지막 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰(쓰기 도구 없는 리뷰어)에 이 브랜치의 diff 와 설계문서를 주고, 아래를 함께 싣는다:
  - 설계문서 `## Acceptance Criteria` 의 AC 목록 전부(AC1 – AC16)를 글자 그대로. 리뷰어는 AC 마다 한 줄 `AC<n>: <구현됨 | 미룸 | 빠짐> — <근거(파일:줄 또는 사유)>` 로 보고한다. AC10 의 「승인받은 다섯 칸 표가 PR 본문에」 와 AC13 의 「세 곳에 알린 사실」 은 PR 을 열 때 채워지므로 PR 본문 초안(Step 6)을 근거로 판정한다.
  - 설계문서 `## 있는 것 검토` 가 고른 것(정본 기타 칸 「여기서 계속」 · 이어 가는 게이트의 완료 동작과 실패 갈래 · 다음 세션 명령 규칙 · 지휘자의 진입 단계 · 머지 펜스 셋)을 실제로 빌려 썼는지, 같은 것을 다시 만들지 않았는지 묻는다.
  - 이 계획의 Review Focus 다섯 줄.
  - 전체 스위트는 돌리지 말고, 돌려야 하면 Global Constraints 의 잠금 줄로만 돈다고 싣는다.
  리뷰어의 AC 보고를 `…/report/E2/final-review-ac.md` 에 그대로 적는다(git 추적 안 함).

- [ ] **Step 4: 리뷰 지적을 고친다** — 고친 것은 그 과제의 확인을 다시 돌려 커밋한다. 고치지 않고 미루는 것은 Step 5 로.

- [ ] **Step 5: 미룸 표** — 판정이 미룸 · 빠짐인 AC 와 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 에 `| 항목 | 이유 | 받는 곳 |` 표로 올린다(없으면 「미룬 것 없음」 그대로). 걸어 보기(Verification Plan 5)는 이미 E8 이 받는다고 설계에 있으므로 줄을 더하지 않는다. 바꿨으면 커밋한다:

```bash
git add docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md
git commit -m "docs(spec): E2 구현 뒤 미룸 표"
```

- [ ] **Step 6: PR 본문 초안과 덮음 점검**
  - `…/report/E2/pr-body.md` 에: 바뀐 동작 요약 · Task 2 의 승인된 다섯 칸 표와 승인 답 · 판 올림 · 「알림」 절(받는 곳 셋 — 지휘 맥락 경제 로드맵의 리더 · 넘김 맥락 정리 일 · 화면 글 로드맵의 E2. 알릴 것 — 로드맵 잡기와 지휘 사이에 압축 꼴이 선다 · `conducting-resume.md` 의 끊기 좋은 자리 목록은 고치지 않았다 · 정본에서 고친 세 문장 · 지휘 맥락 경제 로드맵에는 정본 새 문장의 낱말 「지휘자」 와 그 락. 보낸 사실은 지휘자가 PR 을 열 때 채운다) · `ask-sites.tsv` 가 로드맵 경로 예약 밖이라는 한 줄.
  - Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/.claude/worktrees/e2-merge-continue/docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E2/final-review-ac.md`
  - 경고가 있으면 사용자에게 그대로 보인다(PR 을 만들기 전).
