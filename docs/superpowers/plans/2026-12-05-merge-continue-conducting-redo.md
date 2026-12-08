# 머지 뒤 지휘로 이어 가기 (다시 하는 구현) — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 로드맵 잡기의 머지 절차 글이 꼴을 가르지 않고, 머지가 확인되고 원격을 받은 턴에 같은 세션이 같은 턴에 지휘자를 부르게 한다 — 기타 칸 「`/new` 후」 면 두 줄을 보이고 멈춘다. 이 브랜치에 있는 첫 구현(2026-11-30 설계 — 압축 꼴)을 그 위에서 고친다.

**Architecture:** 모델이 읽는 글 세 곳(`pr-merge.md` · `roadmap-draft/SKILL.md` · 정본 `proceed-gate.md`)에서 첫 구현의 「꼴」 글을 걷고 같은 턴 호출 하나로 쓴다. `test_finish_pr_merge.sh` 가 그 문단들 안에서 낱말을 문다. `ask-sites.tsv` 는 기본 브랜치 값으로 되돌린다. 머지 펜스 셋 · 지휘자 skill 은 건드리지 않는다.

**Tech Stack:** 마크다운 글 · bash 락(`shared/tests/assert.sh`) · 질문 자리 목록(`shared/tests/fixtures/ask-sites.tsv` → `ask_recommendation.py`).

**Spec:** `docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md` (2026-12-05 승인본 — 끝 커밋 `290a418f2`)

## 이 계획의 자리

- 옛 계획 `docs/superpowers/plans/2026-12-01-merge-continue-conducting.md` 와 설계문서 끝의 옛 `## 판정` · `## 구현 대조` 절은 고치지 않는다(설계 Handoff Context).
- 이 브랜치에는 첫 구현 커밋 `8108fcc31`–`17dcfc288` 과 기본 브랜치 합침(`6a4b2bf1d` — `24e1b9b4b` 를 합침)이 있다. 이 계획은 그 위에서 고친다 — 되돌리기 커밋(revert)은 쓰지 않고 글을 고쳐 쓴다.

## 첫 구현에서 걷는 것 · 남기는 것

| 첫 구현의 것 | 처분 | 받는 과제 |
|---|---|---|
| 「머지 묻기」 의 꼴 정하기(앞 단계 · 숫자 문턱 · 다르게 정하는 판단) · 질문 앞 「정한 꼴 · 까닭 · 뒤집는 길」 | 걷음 → 질문 앞 한 줄(머지 뒤 일 · 「`/new` 후」 길) | 2 |
| 「머지」 설명 둘(꼴마다) | 걷음 → 하나 | 2 |
| 기타 칸이 꼴을 뒤집는 규칙(「`/compact` 후」 포함) | 걷음 → 「`/new` 후」 · 「여기서 계속」 → 「머지」 · 다른 말 | 2 |
| `ask-sites.tsv` 머지 질문 행 설명 수 3 | 걷음 → 기본 브랜치 값 2 (파일이 diff 에서 빠진다) | 2 |
| 「머지 뒤」 의 압축 꼴 갈래 · 「꼴을 알 수 없으면 압축 꼴」 · 갈래마다 `/compact` 줄 · 「꼴과 무관하게」 | 걷음 → 「`/new` 후」 갈래 · 「알 수 없으면 부르지 않는다」 · 「`/new` 후」 대화만 `/new` 줄 | 3 |
| 기다림 줄의 `머지 뒤 꼴:` | 걷음 → `머지 뒤 할 일:` 세 값 | 3 |
| 「3. 머지」 의 압축 꼴 끝 문장 · 완료 동작 괄호 | 걷음 → 같은 턴 호출 · 「`/new` 후」 | 3 |
| 같은 턴 호출 · 진입 단계를 건너뛰지 않음 · polite stop 문장 | 남김 | 3 |
| 원격을 받지 못함 · `NONE` · 직접 머지 · 절을 건너뜀 갈래 | 남김(꼴 낱말만 뺌) | 3 |
| 그만두기 · 다른 일 · 판결만 물은 턴 | 남김 + 「함께 말한 순서」(D3.4) · 「`/new` 후」 다른 일 턴의 순서(D2.2) 더함 | 3 |
| 늦게 온 알림(「3. 머지」 의 문장) | 남김 | 3 |
| 부르지 못할 때 · 위치의 뜻(git 작업 트리 루트의 절대경로) | 남김 | 3 |
| 「3. 머지」 의 옛 문장 부재 셋 · 「언제나 지휘자를 부르는 명령 줄」 부재 | 남김 | 3 |
| 지휘자 줄 블록 아래 문단의 「이어 가는 꼴에서는 …」 | 걷음 → 「머지가 확인되고 원격을 받은 턴에는 …」 | 4 |
| 정본 넘김 표 행(`/compact` 칸 「꼴을 따른다」 · 꼴 칸) | 걷음 → `/compact` 칸은 기본 브랜치 「—」, 꼴 칸은 설계 4절 문장 | 4 |
| 정본 「정상 끝」 · 가드 2 자리 문장의 꼴 글 | 걷음 → 설계 4절 문장 | 4 |
| 로드맵 잡기 글에 정본 경로가 없음(락 둘) | 남김 | 4 |
| `plugin.json` 판 올림 | 남김(머지 시점 기본 브랜치 판에서 minor) | 5 |
| CHANGELOG 항목 | 걷음 → 다시 씀 | 5 |
| README 줄 65 의 `/compact` 문장 | 걷음 → 다시 씀 | 5 |
| `docs/removed-tests.md` 의 이 브랜치 두 줄(2026-12-03) | 남김 — 다시 쓴 설계에서도 맞다(아래) | 5 |

## 시험 확인의 지우기 판단

- **기본 브랜치에 있던 확인.** 다시 쓴 설계에서도 사라지거나 뒤집히는 것은 2026-12-03 에 승인된 둘뿐이다 — `lacks '여기서 계속'`(지우기) · `has '머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다'`(뒤집기). 승인 표와 답은 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/relay/E2/relay-2.md` 에 있고 PR 본문에 그대로 싣는다(Task 6). 첫 구현이 이미 반영했다 — 다시 묻지 않는다.
- **첫 구현이 이 브랜치에만 더한 확인**(꼴 낱말을 무는 것들)은 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 에 **걸리지 않는다**. 그 절은 「PR 하나가 묶음 하나」 다 — PR 의 diff(기본 브랜치 기준)에서 지워지는 확인을 승인한다. 이 확인들은 기본 브랜치에 들어간 적이 없어 PR diff 에 나타나지 않고, 같은 PR 안에서 새로 쓰는 확인을 고쳐 쓰는 일이다(「망가뜨려 보기」 의 「새로 쓰거나 고친 확인」 — 실패를 한 번 본다). `docs/removed-tests.md` 에도 남기지 않는다.
- **멈출 조건.** 구현 중 위 두 줄 밖의 **기본 브랜치 확인**(`git show origin/main:<시험 파일>` 에 있는 것)을 지우거나 뒤집거나 줄여야 하면 고치지 않고 멈춘다. 다섯 칸 표(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)를 만들어 사람에게 묻는 자리로 돌려보낸다(하위 agent 면 `NEEDS_CONTEXT`, 담당자 세션이면 물음 파일). 구현 담당자가 스스로 승인하지 않는다.
- **`docs/removed-tests.md` 의 두 줄.** 다시 쓴 설계 5절이 같은 둘(지우기 · 뒤집기)을 적고, 「지키던 것」 · 「지금 지키는 것」 이 꼴 낱말에 기대지 않는다 — 그대로 둔다. `PR #<번호>` 는 PR 을 연 뒤 채운다.

## Global Constraints

- 판: spec-distill `plugin.json` 은 **머지 시점 기본 브랜치의 spec-distill 판에서 minor 를 올린다**(patch 는 0). 숫자를 계획에 박지 않는다. 다른 열린 PR 이 같은 판을 잡고 있으면 먼저 머지되는 쪽이 그 번호다 — 같은 판 문자열은 git 이 조용히 합치므로 합치기 전에 기본 브랜치 판을 `git show` 로 직접 본다.
- 정본 `proceed-gate.md` 에 글자 `roadmap-draft` 를 쓰지 않는다 — 「로드맵 잡기」 · 「지휘자」 로 쓴다(`test_stage_prose_trim.sh`).
- 로드맵 잡기의 글(`pr-merge.md` · `roadmap-draft/SKILL.md`)에 글자 `proceed-gate` 를 쓰지 않는다 — 쓰면 채택자 도출(`shared/tests/adopter_derivation.sh`)이 로드맵 잡기를 채택자로 끌어들인다. 이름이 필요하면 「진행 게이트 정본」.
- `pr-merge.md` · `roadmap-draft/SKILL.md` 의 새 글에 설계 번호(`C5` · `AC<n>` · `B7` 등) · 날짜(`20YY-MM-DD`) · 판 번호(`x.y.z`)를 쓰지 않는다(`test_stage_prose_trim.sh` 의 옛 번호 스캐너).
- `pr-merge.md` 에 글자 `/compact` 를 쓰지 않는다(AC18). 이 PR 은 `roadmap-draft/SKILL.md` 에 `/compact` 를 더하지 않는다 — 그 파일의 기존 `/compact`(나누지 않은 일의 끝 안내)는 다른 일의 몫이라 그대로 둔다.
- 새 글에 「압축 꼴」 · 「이어 가는 꼴」 · 「꼴을 정한다」 를 쓰지 않는다(AC1 — 꼴을 가르지 않는다). 대화의 길이나 앞 단계로 갈래를 정하는 문장 · 숫자 문턱을 쓰지 않는다.
- 사용자에게 `/compact` 를 권하는 글 · 선택지를 새로 만들지 않는다(설계 결정 B7).
- 「2. 머지 묻기」 문단(빈 줄 사이)의 `얻음:` · `내줌:` 은 각각 **정확히 2 개**(「머지」 하나 · 「직접 머지」 하나), `AskUserQuestion` 글자는 **1 개**다 — `ask_recommendation.py` 가 그 문단을 `ask-sites.tsv` 의 기본 브랜치 행(덮는 수 1 · 설명 수 2)과 등호로 견준다. 앵커 글자 `2. **머지 묻기.** \`AskUserQuestion\` 하나` 는 그대로 둔다.
- 머지 질문의 라벨(「머지 (권장)」 · 「직접 머지」) · 선택지 수(둘) · 「(권장)」 꼬리 조건(`roadmap-pr-files: ONLY` 일 때만)은 그대로다.
- `pr-merge.md` 의 펜스 셋(`roadmap-pr` · `roadmap-merge` · `roadmap-merge-recheck` 마커 사이) · 지휘자 skill · `references/conducting*.md` 는 고치지 않는다(AC12).
- 「3. 머지」 의 이 문장은 글자 그대로 남긴다(기본 브랜치의 확인이 문다): 「판결 줄이 없고 `roadmap-merge-requested:` 표시 줄이 있으면 머지 요청이 이미 나갔을 수 있다 — `NONE` 으로 읽지 않고 머지 펜스 아래의 다시 확인 펜스를 돌려 그 판결대로 잇는다. 표시 줄도 없으면 `roadmap-merge: NONE` 으로 읽어 잇는다.」 「PR 과 머지」 머리 문단도 고치지 않는다.
- `roadmap-merge: MERGED` 글자는 로드맵 잡기 파일에 남는다(`test_stage_words.sh`). 지휘자 줄 블록 제목 `**지휘자 줄 — 로드맵 PR 이 머지된 뒤**` 와 줄 `` `/spec-distill:epic-conductor <roadmap-path>` `` 는 그대로다.
- 「머지 뒤」 블록은 `**머지 뒤.**` 로 시작하는 줄부터 첫 빈 줄 앞까지다 — 이끄는 문장 아래에 빈 줄 없이 `- ` 목록을 잇는다(락이 그 범위만 읽는다).
- 인라인 코드(백틱 한 쌍) 안에서는 `/new` 를 백틱 없이 쓴다 — 코드 안 백틱이 마크다운을 깨뜨린다.
- 새 셸 코드에서 변수 바로 뒤에 한글이 오면 `${v}` 로 쓴다(bash 3.2 가 `$v` 뒤 비ASCII 글자의 바이트를 먹는다).
- 테스트는 과제마다 닿는 것만 돈다(셸은 `bash <t>`, python 은 `python3 tools/suite/run_unittest_dir.py <폴더> <파일 이름>`). **전체 스위트는 구현 과제에서 돌리지 않는다** — 지휘자의 머지 전 대조 한 번에 맡긴다. 그래도 전체 스위트가 필요해지면 이 줄로만 돈다(하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다):
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner i337-e2-plan2 --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'` — 못 잡으면 주인 · 잡은 시각을 보고한다.
- 금지: `git stash` · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 커밋은 pathspec 으로. 압축 권유 걷어내기 일의 브랜치(`feature/drop-compact-suggestions`)는 git 으로 읽기만 한다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.

## Review Focus

모두 모델이 글을 실제로 따르는가에 달려 글 락이 재지 못한다(`docs/testing.md` 「글을 무는 확인」 — 락은 문장이 있다는 것까지만 지킨다). 각 줄은 그 문장을 무는 낱말을 owning 과제에 두고, Task 6 의 마지막 리뷰가 문단을 읽고 판정한다.

1. 기타 칸에 「`/new` 후」 를 적은 대화가 판결 턴에 지휘자를 부른다 — 「머지 뒤」 목록에서 부르는 갈래가 「`/new` 후」 · 다른 말 갈래보다 앞서 읽혀도 그 갈래가 이겨야 한다. 무는 낱말: `「`/new` 후」 면 같은 턴에 지휘자를 부르지 않는다`(Task 3).
2. 자동 압축으로 기다림 줄이 사라진 대화에서 모델이 「머지」 를 골랐으리라 짐작하고 부른다 — 알 수 없으면 부르지 않아야 한다. 무는 낱말: `골랐는지 알 수 없으면 부르지 않는다`(Task 3).
3. 「`/new` 후」 를 적은 대화에서 판결보다 먼저 다른 일을 시켰는데, `/new` 줄을 보이자마자 턴을 끝내 시킨 일을 하지 않는다 — 시킨 일 먼저, 줄은 답의 맨 끝. 무는 낱말: `답의 맨 끝에 보이고 턴을 끝낸다`(Task 3).
4. 앞선 턴에서 판결을 처리한 뒤 늦게 온 배경 작업 알림 턴에 지휘가 다시 시작된다. 무는 낱말: `이미 처리한 판결은 늦게 온 알림에 다시 잇지 않는다`(Task 3 — 남기는 확인).
5. 정본 넘김 표 행 · 「정상 끝」 문장이 머지 절차 글과 다른 규칙을 말한다 — 표 ↔ 게이트 락은 게이트 행만 재므로 이 행은 리뷰만 본다(설계 「테스트할 자리」). Task 4 의 Step 4 에서 손으로 대조하고 마지막 리뷰가 다시 본다.

## 설계 「Deferred to plan」 표에서 받는 줄

| # | 반영 |
|---|---|
| `2e6610eb#r2.1` — 닿는 시험 목록 | 고치는 파일을 읽는 시험을 이름 · `--emit-scanned` · 이름 grep 으로 도출해 돈다 — Task 6 Step 1 의 도출 스크립트. 2026-12-05 에 돌린 결과 109 개(과제별로는 각 과제의 「닿는 시험」 만) |

나머지 줄은 받지 않는다 — 설계 Handoff Context 가 줄마다 이유를 적는다.

## 파일 지도

| 파일 | 맡는 것 | 과제 |
|---|---|---|
| `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | 「2. 머지 묻기」 · 「머지 뒤」 블록 · 「3. 머지」 | 2 · 3 |
| `shared/tests/fixtures/ask-sites.tsv` | 기본 브랜치 값으로 되돌림 | 2 |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 지휘자 줄 블록 아래 문단 | 4 |
| `plugins/spec-distill/references/proceed-gate.md` | 넘김 표 행 · 「정상 끝」 문장 · 가드 2 자리 문장 | 4 |
| `plugins/spec-distill/tests/test_finish_pr_merge.sh` | 위 글의 낱말 락(줄 37–110 근처의 ASK · AFTER · STEP3 · SKP 묶음) | 2 · 3 · 4 |
| `plugins/spec-distill/.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md` · `docs/removed-tests.md` | 판 · 기록 | 5 |

---

### Task 1: 다시 확인 — 설계가 기댄 자리와 다른 일의 상태

**AC:** 없음(구현 전 확인 — 설계 Handoff Context 첫 항목 · Constraints 「압축 권유 걷어내기 일과의 사이」 · 「갈라진 방향」)

고치지 않는다. Step 2 · 3 · 4 가운데 설계와 다른 자리가 있으면 **멈추고** 그 자리와 원문을 보고한다. Step 1 은 갈래를 정할 뿐 멈추지 않는다.

**Files:** 읽기만.

- [ ] **Step 1: 압축 권유 걷어내기 일의 상태와 갈래**

Run: `git fetch origin && git ls-remote --heads origin feature/drop-compact-suggestions && gh pr list --state all --head feature/drop-compact-suggestions --json number,state,mergedAt,url`
2026-12-05 01:00 기준: 원격 브랜치 없음 · PR 없음 · 로컬 끝 `fde0ca7d4`. 결과에 따라 갈래를 정해 보고에 적는다(설계 Constraints — 묶음 규칙 C13 · S8, 사용자 결정 2026-12-03):

| 상태 | 이 계획이 하는 것 |
|---|---|
| PR 없음(브랜치뿐) | 함께 간다 — 모든 과제를 그대로 한다 |
| PR 열림 | 그 PR 이 바꾸는 파일 가운데 이 계획이 고치는 것(지금 겹침: `references/proceed-gate.md` · `skills/roadmap-draft/SKILL.md` · `README.md` — `gh pr diff <번호> --name-only` 로 다시 센다)을 고치는 걸음을 그 PR 의 머지 뒤로 미룬다. 미루는 걸음: Task 4 전부 · Task 5 Step 3(README). 나머지 과제는 기다리지 않고 한다. `plugin.json` · `CHANGELOG.md` · `docs/removed-tests.md` 는 기다리지 않는다(설계 Constraints 「판 올림 파일의 예외」). 미룬 걸음은 결과 파일에 「그 PR 머지 뒤」 로 적고, 그 PR 이 머지되면 아래 행대로 한다 |
| 먼저 머지됨 | `git merge --no-edit origin/main` 으로 기본 브랜치를 합친다(충돌이면 멈추고 보고). 그 뒤 Task 4 는 그때의 정본 글에 맞춰 세 자리를 쓴다 — Task 4 의 「먼저 머지됐을 때」 를 따른다 |

- [ ] **Step 2: 정본 글이 설계 4절이 기댄 그대로인가** — 기본 브랜치(`git show origin/main:plugins/spec-distill/references/proceed-gate.md`)에서:
  - 넘김 표 행 `| 로드맵 잡기 → 지휘자 | — | — | 게이트 아님 — 로드맵 잡기의 머지 뒤 끝 줄이 정한다 |` (머리 `| 넘김 | 게이트 주인 | `/compact` | 게이트 꼴 |`)
  - `**기타 칸 — 「여기서 계속」.**` 문단과 `**이어 가는 게이트 — 선택지 셋.**` 문단의 「기타 칸에 「`/compact` 후」 · 「`/new` 후」(같은 뜻의 말 포함)를 적으면」
  - 「로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다」
  - 「이 가드는 압축 게이트의 ①/② 와 이어 가는 게이트의 기타 칸 「`/compact` 후」 · 「`/new` 후」 에 선다.」
  (Step 1 이 「먼저 머지됨」 이면 이 네 줄 대신 그때의 글을 보고에 옮긴다 — 멈추지 않는다.)

- [ ] **Step 3: 이 브랜치의 글 · 시험이 이 계획이 인용한 그대로인가**
  - `pr-merge.md` 에 첫 구현의 「2. 머지 묻기」(「질문을 띄우기 전에 머지 뒤 꼴을 정한다」) · `**머지 뒤.**` 블록 · 「3. 머지」 의 `머지 뒤 꼴:` 이 있고, Global Constraints 의 글자 그대로 남길 문장이 있다.
  - `test_finish_pr_merge.sh` 에 `ask_has` · `after_has` 함수, `ASK=` · `STEP3=` · `AFTER=` · `SKP=` 변수가 있고 `lacks '언제나 지휘자를 부르는 명령 줄'` 이 있다.
  - `git show origin/main:shared/tests/fixtures/ask-sites.tsv` 에 `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md	꼬리	2. **머지 묻기.** \`AskUserQuestion\` 하나		1	2` 행이 있다.
  - `plugins/spec-distill/skills/epic-conductor/SKILL.md` frontmatter 에 `disable-model-invocation` 이 없다.
  - `docs/removed-tests.md` 끝 두 줄이 2026-12-03 의 지우기 · 뒤집기 두 줄이다.

- [ ] **Step 4: 갈라진 방향 — 얻음 · 내줌 장치가 기본 브랜치에 남아 있는가**

Run: `git cat-file -e origin/main:shared/tests/fixtures/ask-sites.tsv && git cat-file -e origin/main:shared/tests/ask_recommendation.py && echo kept`
Expected: `kept`. 걷혔으면(화면 글 로드맵 E2 가 먼저 머지됨) Task 2 의 `test_ask_recommendation.sh` 실행과 ask-sites 되돌림을 하지 않고, 「머지」 설명은 그때 기본 브랜치의 규칙대로 쓴다 — 보고에 적고 멈추지 않는다(설계가 정한 갈래다).

- [ ] **Step 5: 본 것을 보고에 적는다** — 같으면 「다시 확인: 설계와 같다 · 다른 일: <Step 1 의 상태와 갈래>」 한 줄, 다르면 자리마다 원문. 커밋하지 않는다.

---

### Task 2: 「2. 머지 묻기」 — 꼴 없이, 「머지」 설명 하나와 기타 칸

**AC:** AC1 · AC2 · AC6 · AC12(`ask-sites.tsv`) · AC18(일부)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` (「2. **머지 묻기.**」 한 줄 문단)
- Modify: `shared/tests/fixtures/ask-sites.tsv` (기본 브랜치 값으로)
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` (`ask_has` 묶음 — 지금 줄 45–55)

**Interfaces:**
- Produces: 기타 칸 낱말 「`/new` 후」 · 「여기서 계속」 · 「바로 지휘를 시작하지 말라는 뜻의 다른 말」 — Task 3 의 「머지 뒤」 · 기다림 줄이 같은 낱말을 쓴다.

- [ ] **Step 1: 확인을 고쳐 쓴다** — `ask_has` 아홉 줄을 아래로 바꾼다(지우는 일곱: `질문을 띄우기 전에 머지 뒤 꼴을 정한다` · `들어 있으면 압축 꼴, 없으면 이어 가는 꼴` · `다르게 정하고 이유를 밝힌다` · `숫자 문턱은 두지 않는다` · `정한 꼴 · 까닭 · 뒤집는 길` · `` `/compact` 와 지휘자 줄을 보인다 `` · 두 기타 칸 줄. 남기는 하나: `이 세션이 바로 지휘를 시작한다`). 주석도 바꾼다.

```bash
# 머지 묻기 — 꼴을 가르지 않는다. 질문 앞 한 줄과 「머지」 설명이 머지 뒤 결과를 밝히고, 기타 칸이 다른 길을 고른다
ask_has() { assert_contains "$ASK" "$1" "머지 묻기: ${1}"; }
ask_has '빈 맥락에서 시작하려면 기타 칸에 「`/new` 후」'      # 질문 앞 한 줄(AC1)
ask_has '이 세션이 바로 지휘를 시작한다'                       # 「머지」 설명이 머지 뒤 결과를 밝힌다(5절 표 1행)
ask_has '고른 것을 알 수 없게 되면'                            # 내줌이 자동 압축이 낀 대화의 멈춤을 밝힌다(AC2)
ask_has '「머지」 로 읽는다'                                   # 「여기서 계속」(AC6)
ask_has '바로 지휘를 시작하지 말라는 뜻의 다른 말'             # 기타 칸의 다른 말(AC6)
assert_not_contains "$ASK" '꼴' "머지 묻기(부재): 꼴을 가르는 글이 없다(양성 짝: 위 ask_has)"   # AC1
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | grep -E '^ *(FAIL|no|✗)|머지 묻기' | head -20`
Expected: 새 `ask_has` 넷(`빈 맥락에서 …` · `고른 것을 …` · `「머지」 로 읽는다` · `바로 지휘를 …`)과 부재 하나(`꼴`)가 실패한다. `이 세션이 바로 지휘를 시작한다` 는 통과한다.

- [ ] **Step 3: 「2. 머지 묻기」 문단을 아래로 바꾼다** — 한 줄 문단 그대로(줄바꿈 없이). 문장은 다듬어도 되지만 Step 1 의 낱말은 그대로 남기고, Global Constraints 의 `얻음:` · `내줌:` 2 개씩 · `AskUserQuestion` 1 개를 지킨다. 「(권장)」 꼬리 조건 문장 둘은 지금 글자 그대로다.

> 2. **머지 묻기.** `AskUserQuestion` 하나로 묻는다. 질문 앞 글에 한 줄을 보인다 — 머지가 확인되면 이 세션이 바로 지휘를 시작한다 · 빈 맥락에서 시작하려면 기타 칸에 「`/new` 후」. 질문 「<주제> — 지휘자는 로드맵을 기본 브랜치에서 읽어, 이 PR(<PR 주소>)이 머지돼야 에픽을 시작할 수 있다. 지금 머지할까?」, 선택지 「머지 (권장)」(얻음: CI 검사 뒤 PR 을 기본 브랜치에 합치고, 머지가 확인되면 이 세션이 바로 지휘를 시작한다 · 내줌: 합친 뒤에는 되돌리기 번거롭고, 지휘가 자리에 없는 턴에 시작될 수 있다. 기다리는 사이 자동 압축이 끼어 고른 것을 알 수 없게 되면 지휘자 줄을 보이고 멈춘다) · 「직접 머지」(얻음: 머지 시점과 방식을 내가 정한다 · 내줌: 머지한 뒤 지휘자 줄을 직접 입력해야 해서 한 단계가 사람 몫으로 남는다). 「(권장)」 꼬리는 1 의 펜스가 `roadmap-pr-files: ONLY` 를 냈을 때만 단다 — 그 두 폴더(의도 폴더 바로 아래 · 로드맵 폴더)의 파일만 바꾸는 PR 이라 머지를 권한다. `MIXED` 나 `UNKNOWN` 이면 꼬리를 떼어 「머지」 로 내고, 질문 앞 글에 1 의 펜스가 보인 파일 목록(세지 못했으면 그 줄)을 다시 보인다 — 무엇이 함께 머지되는지 보고 고르게 한다. 기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면 머지는 하고, 머지가 확인된 뒤 지휘자를 부르지 않고 `/new` 줄과 지휘자 줄을 보인다(「머지 뒤」). 「여기서 계속」(같은 뜻의 말 포함)은 「머지」 로 읽는다. 머지는 하되 바로 지휘를 시작하지 말라는 뜻의 다른 말이면 머지는 하고, 머지가 확인된 뒤 지휘자를 부르지 않고 지휘자 줄과 위치를 보인다. 머지를 하겠다는 뜻인지 불분명하면 다시 묻는다. 답은 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다.

- [ ] **Step 4: `ask-sites.tsv` 를 기본 브랜치 값으로 되돌린다**

Run: `git checkout origin/main -- shared/tests/fixtures/ask-sites.tsv && git diff --quiet origin/main -- shared/tests/fixtures/ask-sites.tsv && echo same`
Expected: `same`. (Task 1 Step 4 가 「걷혔다」 면 이 걸음을 하지 않는다.)

- [ ] **Step 5: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | tail -3 ; bash shared/tests/test_ask_recommendation.sh 2>&1 | tail -3 ; bash plugins/spec-distill/tests/test_stage_prose_trim.sh 2>&1 | tail -3`
Expected: 「머지 묻기」 확인은 모두 통과. `test_ask_recommendation.sh` 실패 0(머지 질문 행 ⑤ 없음). `test_stage_prose_trim.sh` 실패 0. `test_finish_pr_merge.sh` 에는 Task 3 의 「머지 뒤」 · STEP3 확인이 아직 옛 글을 물어 통과한다 — 실패 0 이어야 한다(실패가 있으면 그 이름을 보고).

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_finish_pr_merge.sh shared/tests/fixtures/ask-sites.tsv
git commit -m "fix(spec-distill): 머지 묻기가 꼴을 가르지 않는다 — 「머지」 설명 하나와 기타 칸 「/new 후」"
```

---

### Task 3: 「머지 뒤」 · 「3. 머지」 — 머지가 확인된 턴의 갈래

**AC:** AC3 · AC4 · AC5 · AC7 · AC8 · AC10(락) · AC14 · AC16 · AC17 · AC18

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` (`**머지 뒤.**` 블록 · 「3. **머지.**」 한 줄 문단)
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` (`after_has` 묶음 · STEP3 묶음 — 지금 줄 79–101)

**Interfaces:**
- Consumes: Task 2 의 기타 칸 낱말.
- Produces: 기다림 줄 표지 `머지 뒤 할 일:` 과 그 세 값 — 「머지 뒤」 의 「알 수 없음」 갈래가 이 표지를 읽는다.

- [ ] **Step 1: 확인을 고쳐 쓴다** — `after_has` 묶음과 STEP3 의 `머지 뒤 꼴:` 줄을 아래로 바꾼다. 남기는 것은 그대로 둔다: `after_has '다시 확인 펜스의 \`MERGED\` 도 같다'` · `'진입 단계를 건너뛰지 않고'` · `'판결만 물은 턴은 다른 일이 아니다'` · `'부르지 못하면 사유 한 줄'` · `'위치(git 작업 트리 루트의 절대경로)'` · `lacks '언제나 지휘자를 부르는 명령 줄'` · STEP3 의 `'「머지 뒤」 대로'` · `'이미 처리한 판결은 늦게 온 알림에 다시 잇지 않는다'` · 옛 문장 부재 셋. 지우는 것: `'이어 가는 꼴이면 같은 턴에 Skill 도구로 지휘자를'` · `'압축 꼴이면 같은 턴에 지휘자를 부르지 않는다'` · ``'지휘자 줄을 보이는 갈래마다 그 앞에 `/compact`'`` · `'받지 못했다」 줄이 있으면 꼴과 무관하게 부르지 않는다'` · `'꼴을 알 수 없으면 압축 꼴'` · `'그만두라고 한 턴과 다른 일을 시킨 턴에는 꼴과 무관하게 부르지 않는다'` · STEP3 `'머지 뒤 꼴:'`. 「머지 뒤」 주석은 「판결 × 사용자 선택의 갈래(설계 2절의 표)」 로.

```bash
after_has '같은 턴에 Skill 도구로 지휘자를'                          # 5절 표 2행(AC3)
after_has '「`/new` 후」 면 같은 턴에 지휘자를 부르지 않는다'          # 5절 표 4행(AC4) — 아래 /compact 부재의 양성 짝
after_has '받지 못했다」 줄이 있으면 부르지 않는다'                   # 5절 표 5행(AC5)
after_has '골랐는지 알 수 없으면 부르지 않는다'                       # 5절 표 6행(AC7)
after_has '그만두라고 한 턴과 다른 일을 시킨 턴에는 부르지 않는다'      # 5절 표 8행(AC14)
after_has '시킨 일을 먼저 마친 뒤에 부른다'                           # 함께 말한 턴의 순서(AC14)
after_has '마다 그 앞에 `/new` 한 줄'                                 # 「/new 후」 대화의 다른 갈래(AC5 · AC14)
after_has '답의 맨 끝에 보이고 턴을 끝낸다'                           # 「/new 후」 대화의 다른 일 턴(AC14)
lacks '/compact'                     # AC18 — 양성 짝: 위 「/new 후」 갈래
lacks '압축 꼴'                      # AC1 — 걷힌 꼴 낱말(양성 짝: Task 2 의 ask_has)
lacks '이어 가는 꼴'                 # AC1 — 같음
```

STEP3 묶음의 `머지 뒤 꼴:` 줄 자리:

```bash
assert_contains "$STEP3" '머지 뒤 할 일:' "3 걸음: 기다림 줄에 머지 뒤 할 일을 남긴다(5절 표 7행)"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | grep -E '머지 뒤|3 걸음|AC10\(부재\)' | head -30`
Expected: 새 `after_has` 여덟 · `lacks` 셋(`/compact` · `압축 꼴` · `이어 가는 꼴`) · `머지 뒤 할 일:` 이 실패하고, 남긴 확인은 통과한다.

- [ ] **Step 3: `**머지 뒤.**` 블록을 아래로 바꾼다** — 이끄는 문장 + 빈 줄 없는 목록. 문장은 다듬어도 되지만 Step 1 의 낱말과 남긴 낱말은 그대로 남긴다.

```markdown
**머지 뒤.** 머지가 확인된 턴(마지막 줄이 `roadmap-merge: MERGED` — 다시 확인 펜스의 `MERGED` 도 같다)과 이 절의 다른 끝은 아래를 따른다. 대화가 긴지 · 앞 단계가 들어 있는지는 보지 않는다.
- `MERGED` · 원격을 받음 — 같은 턴에 Skill 도구로 지휘자를 로드맵 절대경로 인자로 부른다. 펜스가 낸 `[spec-distill]` 줄은 보이고 지휘자 줄은 보이지 않는다. 부른 뒤에는 지휘자의 진입 단계를 건너뛰지 않고 그대로 따른다(규모 알림은 그 진입 단계가 한다). 부르지 않고 설명만 하고 끝내면 polite stop 이다. 아래 부르지 않는 갈래에 들면 그 갈래가 먼저다.
- `MERGED` · 원격을 받음 · 기타 칸이 「`/new` 후」 면 같은 턴에 지휘자를 부르지 않는다. 펜스가 낸 줄 · `/new` 한 줄 · 지휘자 줄 한 줄 · 두 줄을 따로 입력하라는 안내 · 위치(git 작업 트리 루트의 절대경로)를 보이고 턴을 끝낸다. 다음 턴은 사용자가 그 명령을 친 뒤에만 잇는다.
- `MERGED` · 원격을 받음 · 기타 칸에 바로 지휘를 시작하지 말라는 다른 말 — 부르지 않는다. 펜스가 낸 줄 · 지휘자 줄 한 줄 · 위치를 보이고 턴을 끝낸다.
- `MERGED` 여도 출력에 「머지 뒤 origin 을 받지 못했다」 줄이 있으면 부르지 않는다 — 받기 전에는 지휘자가 이 로드맵을 기본 브랜치에서 찾지 못한다. 그 줄과 지휘자 줄을 보이고 턴을 끝낸다.
- `roadmap-merge: NONE` · 「직접 머지」 — 부르지 않는다. PR 주소와 지휘자 줄을 보이고, 그 PR 이 기본 브랜치에 머지된 뒤 그 줄을 입력하라고 알린 뒤 턴을 끝낸다.
- 이 절을 건너뜀 · `roadmap-pr: NONE` — 부르지 않는다. 지휘자 줄을 보이고, 그 커밋이 기본 브랜치에 머지된 뒤 그 줄을 입력하라고 알린 뒤 턴을 끝낸다.
- 기타 칸에 「`/new` 후」 를 적은 대화면 지휘자 줄을 보이는 갈래(원격을 받지 못함 · `NONE` · 그만두라고 한 턴 · 다른 일을 시킨 턴)마다 그 앞에 `/new` 한 줄과 두 줄을 따로 입력하라는 안내를 함께 보인다.
- 판결이 온 턴에는 3 의 기다림 줄에 남긴 `머지 뒤 할 일:` 을 읽는다. 그 줄이 남아 있지 않아 사용자가 「`/new` 후」 를 골랐는지 알 수 없으면 부르지 않는다 — 지휘자 줄과 위치를 보이고 턴을 끝낸다.
- 그만두라고 한 턴과 다른 일을 시킨 턴에는 부르지 않는다 — 그 턴의 사용자 말이 먼저다. 그만두라고 한 턴은 지휘자 줄을 보이고 턴을 끝낸다. 다른 일을 시킨 턴은 지휘자 줄을 보인 뒤 그 일을 한다 — 줄에서 턴을 끝내지 않는다. 「`/new` 후」 를 적은 대화의 다른 일 턴은 순서가 반대다 — 시킨 일을 먼저 하고 `/new` 줄 · 지휘자 줄 · 따로 입력하라는 안내를 답의 맨 끝에 보이고 턴을 끝낸다.
- 그 턴에 지휘를 시작하라고 함께 말했으면 첫 갈래대로 부른다(`MERGED` · 원격을 받음일 때만). 다른 일과 함께 말했으면 말한 순서를 따르고, 순서를 말하지 않았으면 시킨 일을 먼저 마친 뒤에 부른다.
- 판결만 물은 턴은 다른 일이 아니다(「머지 됐어?」 같은 말) — 판결에 맞는 갈래대로 간다.
- 지휘자를 부르지 못하면 사유 한 줄 · 지휘자 줄(만들 수 있으면) · 위치를 보이고 턴을 끝낸다(skill 을 찾지 못함 · 거부 · 로드맵 경로를 치환하지 못함 · 경로에 공백이 있음). 조용히 멈추지 않는다.
```

- [ ] **Step 4: 「3. 머지」 문단의 세 자리를 고친다** — 나머지 글자는 그대로다(Global Constraints 의 남길 문장 · 늦게 온 알림 문장 · 「「머지 뒤」 대로」 자리 포함).
  1. 기다림 줄과 그 괄호: `` `[spec-distill] PR 머지를 기다린다 — CI 검사가 끝나면 머지하고 이어 간다(검사는 30분까지 기다린다): <PR 주소> · 머지 뒤 할 일: <바로 지휘를 시작한다 | /new 와 지휘자 줄을 보인다 | 지휘자 줄과 위치를 보인다>` `` 한 줄을 보이고 턴을 끝낸다(머지 뒤 할 일은 2 의 답이 정한다 — 「머지」 면 첫째, 기타 칸 「`/new` 후」 면 둘째, 바로 지휘를 시작하지 말라는 다른 말이면 셋째. 판결이 오는 턴까지 화면에 남긴다)
  2. polite stop 문장의 괄호: 「완료 동작(같은 턴에 지휘자를 부른다 · 「`/new` 후」 면 두 줄을 보이고 턴을 끝낸다)은 판결을 받은 턴에 한다」
  3. 끝 문장: 「마지막 줄이 무엇이든 「머지 뒤」 대로 끝낸다 — `roadmap-merge: MERGED` 면 그 갈래대로(머지 안내 없이), `roadmap-merge: NONE` 이거나 「직접 머지」면 지휘자 줄 앞에 PR 주소와 함께 지휘 세션을 이 PR 이 기본 브랜치에 머지된 뒤 열라고 한 줄로 알린다(「`/new` 후」 를 적은 대화면 그 앞에 `/new` 줄도).」

- [ ] **Step 5: 통과를 본다**

Run: `for t in plugins/spec-distill/tests/test_finish_pr_merge.sh plugins/spec-distill/tests/test_stage_prose_trim.sh plugins/spec-distill/tests/test_stage_words.sh plugins/spec-distill/tests/test_handover_repairs.sh plugins/spec-distill/tests/test_gh_single_door.sh plugins/spec-distill/tests/test_repo_literals.sh shared/tests/test_ask_recommendation.sh; do echo "== $t"; bash "$t" 2>&1 | tail -2; done; python3 tools/suite/run_unittest_dir.py plugins/spec-distill/tests test_finishing_block_scope.py 2>&1 | tail -3`
Expected: 모두 실패 0. `grep -c '/compact' plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` 가 `0`. `{ awk 'index($0,"**머지 뒤.**")==1{f=1} f&&/^$/{exit} f' plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md; grep -F '3. **머지.**' plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md; } | grep -c '꼴'` 가 `0`(「정한 꼴」 같은 남은 꼴 글이 없다 — 펜스 안의 「옛 꼴 이름」 은 다른 뜻이라 세지 않는다).

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit -m "fix(spec-distill): 머지가 확인된 턴은 언제나 같은 턴에 지휘자를 부른다 — 압축 꼴을 걷고 「/new 후」 만 남긴다"
```

---

### Task 4: 지휘자 줄 블록 · 정본

**AC:** AC9 · AC15

Task 1 Step 1 이 「PR 열림」 이면 이 과제는 그 PR 의 머지 뒤에 한다.

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` (`` `/spec-distill:epic-conductor <roadmap-path>` `` 줄 바로 아래 문단)
- Modify: `plugins/spec-distill/references/proceed-gate.md` (넘김 표 행 · 「정상 끝」 문장 · 가드 2 자리 문장)
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` (SKP 묶음 — 지금 줄 103–109)

- [ ] **Step 1: 확인을 고쳐 쓴다** — SKP 묶음에서 `assert_contains "$SKP" '이어 가는 꼴에서는 이 줄을 보이지 않고' …` 줄과 `'머지가 확인되고 원격을 받은 턴에만이다'` 줄을 아래 둘로 바꾼다. `'경로에 공백이 있으면'` 과 정본 경로 부재 둘(`proceed-gate`)은 그대로 둔다.

```bash
assert_contains "$SKP" '원격을 받은 턴에는 이 줄을 보이지 않고' "지휘자 줄 블록: 머지가 확인되고 원격을 받은 턴에는 줄 대신 지휘자를 부른다"
assert_contains "$SKP" '그 턴에도 부르지 않는다' "지휘자 줄 블록: 경로를 치환하지 못하거나 공백이 있으면 그 턴에도 부르지 않는다"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh 2>&1 | grep '지휘자 줄 블록'`
Expected: 새 둘이 실패, `경로에 공백이 있으면` 은 통과.

- [ ] **Step 3: 지휘자 줄 블록 아래 문단의 끝 두 문장을 바꾼다** — 첫 구현이 더한 「이어 가는 꼴에서는 이 줄을 보이지 않고 같은 인자로 지휘자를 부른다 — 머지가 확인되고 원격을 받은 턴에만이다(머지 절차 글의 「머지 뒤」). 치환하지 못하거나 경로에 공백이 있으면 이어 가는 꼴에서도 부르지 않는다.」 를 아래로. 그 앞 문장(치환 실패 줄)은 기본 브랜치 글자 그대로다.

> 머지가 확인되고 원격을 받은 턴에는 이 줄을 보이지 않고 같은 인자로 지휘자를 부른다 — 그 턴에만이고, 부르지 않는 갈래(기타 칸 「`/new` 후」 등)는 머지 절차 글의 「머지 뒤」 가 적는다. 치환하지 못하거나 경로에 공백이 있으면 그 턴에도 부르지 않는다.

- [ ] **Step 4: 정본 세 자리를 고친다** — 「로드맵 잡기」 · 「지휘자」 로 쓰고 `roadmap-draft` 글자를 쓰지 않는다. 새로 쓰는 구절은 압축 권유 걷어내기 일이 지울 낱말(`/compact` · 「압축 게이트」 · ①/②)에 기대지 않는다. 그 문장에 이미 있는 다른 낱말은 건드리지 않는다.
  1. 넘김 표 행 → `| 로드맵 잡기 → 지휘자 | — | — | 게이트 아님 — 로드맵 잡기가 머지를 확인한 턴에 같은 턴에 지휘자를 부른다 — 기타 칸 「`/new` 후」 면 두 줄을 보인다 |` (`/compact` 칸은 기본 브랜치의 「—」).
  2. 「로드맵 잡기의 정상 끝은 …」 문장 → 「로드맵 잡기의 정상 끝은 머지가 확인된 턴에 같은 턴에 지휘자를 부른다 — 기타 칸 「`/new` 후」 면 두 줄을 보인다.」 그 뒤 「그 갈래는 각 skill 이 적는다(…)」 는 그대로 잇는다(한 문장에 줄표가 둘 겹치면 앞 문장을 마침표로 끊는다).
  3. 가드 2 자리 문장 → 「이 가드는 압축 게이트의 ①/② 와 이어 가는 게이트의 기타 칸 「`/compact` 후」 · 「`/new` 후」, 그리고 로드맵 잡기가 머지 뒤 기타 칸 「`/new` 후」 로 보이는 두 줄에 선다.」

  **먼저 머지됐을 때**(Task 1 Step 1): 그때의 정본 글에 맞춘다 — 넘김 표가 세 칸이면 꼴 칸만 위 1 의 문장으로 쓴다. 「정상 끝」 문장은 위 2 와 같다. 가드 2 자리 문장이 「…「`/new` 후」 하나에만 선다」 꼴이면 「하나에만」 이 거짓이 되므로 **고치지 않고 멈춘다** — 그 문장의 원문과 고칠 안(「하나에만」 을 빼고 「와 로드맵 잡기가 머지 뒤 기타 칸 「`/new` 후」 로 보이는 두 줄에 선다」 를 더하기)을 물음으로 돌려보낸다(설계 4절 「다른 낱말은 건드리지 않는다」 와 부딪는 자리다).

  손 대조(Review Focus 5): 고친 넘김 표 행 · 「정상 끝」 문장이 「머지 뒤」 의 첫 두 갈래(같은 턴 호출 · 「`/new` 후」 두 줄)와 같은 규칙을 말하는지 읽고 보고에 한 줄로 적는다.

- [ ] **Step 5: 통과를 본다**

Run: `for t in plugins/spec-distill/tests/test_finish_pr_merge.sh plugins/spec-distill/tests/test_stage_prose_trim.sh plugins/spec-distill/tests/test_proceed_gate_adopters.sh plugins/spec-distill/tests/test_compression_adopters.sh plugins/spec-distill/tests/test_next_session_command.sh plugins/spec-distill/tests/test_end_gates.sh plugins/spec-distill/tests/test_seed_at_path_handoff.sh plugins/spec-distill/tests/test_roadmap_draft_skill.sh plugins/spec-distill/tests/test_decompose_surface.sh plugins/spec-distill/tests/test_entry_guidance.sh shared/tests/test_window_phrases.sh; do echo "== $t"; bash "$t" 2>&1 | tail -2; done`
Expected: 모두 실패 0. 그리고 `git diff origin/main...HEAD -- plugins/spec-distill/skills/roadmap-draft/SKILL.md | grep -c '^+.*/compact'` 가 `0`(AC18).

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit -m "fix(spec-distill): 지휘자 줄 블록과 정본이 같은 턴 호출 · 「/new 후」 두 줄을 말한다"
```

---

### Task 5: 판 · 기록

**AC:** AC10(`docs/removed-tests.md`) · AC11

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`(줄 65) · `docs/removed-tests.md`(확인만)

- [ ] **Step 1: 판** — `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 `version` 에서 minor 를 올리고 patch 를 0 으로 한 값이 이 브랜치의 `version` 인지 본다. 다르면 그 값으로 고친다(지금 기본 브랜치가 그대로면 첫 구현의 값이 이미 맞다).

- [ ] **Step 2: CHANGELOG** — 첫 구현이 쓴 맨 위 절(머지된 적 없음)을 통째로 다시 쓴다. 머리 `## [<Step 1 의 판>] — <오늘 날짜>`, 「호출 이름(slash 명령 · skill 이름)은 그대로다.」 한 줄, `### Changed` 에:
  - roadmap-draft 머지 질문 — 꼴을 가르지 않는다. 질문 앞 한 줄과 「머지」 설명이 머지 뒤 결과(이 세션이 바로 지휘를 시작한다)를 밝히고, 내줌이 자동 압축이 낀 대화의 멈춤을 밝힌다. 기타 칸 「/new 후」 · 「여기서 계속」(「머지」 로 읽는다) · 바로 지휘하지 말라는 다른 말. 기다림 줄에 머지 뒤 할 일을 덧붙인다.
  - 머지가 확인된 턴 — 원격을 받았으면 같은 턴에 Skill 도구로 지휘자를 로드맵 절대경로 인자로 부른다(지휘자 줄은 보이지 않는다 · 진입 단계는 그대로 돈다). 「/new 후」 면 `/new` 줄 · 지휘자 줄 · 위치를 보이고 턴을 끝낸다. 부르지 않는 갈래: 원격을 받지 못함 · 머지 안 됨 · 직접 머지 · 절을 건너뜀 · 고른 것을 알 수 없음 · 그만두라고 한 턴 · 다른 일을 시킨 턴(함께 말한 지휘 시작은 말한 순서, 없으면 일 먼저) · 부르지 못함. 앞선 턴에서 처리한 판결은 늦게 온 알림에 다시 잇지 않는다.
  - 진행 게이트 정본 — 넘김 표 「로드맵 잡기 → 지휘자」 행의 꼴 칸 · 「로드맵 잡기의 정상 끝」 문장 · 가드 2 자리 문장.
  - 재결정 기록 세 줄 — 설계 `## 재결정 기록` 의 세 행을 「원래 / 재결정 / 근거」 꼴로 한 줄씩(근거의 사용자 원문은 그대로 옮긴다).
  - `/compact` 를 권하는 문장을 쓰지 않는다(설계 Goals 7). `test_changelog_integrity.sh` 가 보는 꼴(절 머리 · 날짜 · 연속)을 지킨다.

- [ ] **Step 3: README 줄 65** (Task 1 Step 1 이 「PR 열림」 이면 그 PR 머지 뒤) — 첫 구현이 쓴 「…로드맵 PR 이 머지되면 앞 단계를 안은 대화는 `/compact` 뒤 지휘자를 부르고, 가벼운 대화는 같은 세션이 바로 지휘를 시작합니다.」 를 아래로:

> 컨텍스트 쌓기가 끝나면 brief 를 쓰기 전에 일을 spec 하나로 할지 나눌지 사용자가 정합니다(분해 판단). 나누면 로드맵 잡기가 로드맵과 에픽 묶음을 만들고, 로드맵 PR 이 머지되면 같은 세션이 바로 지휘를 시작합니다(빈 맥락에서 시작하려면 머지 질문의 기타 칸에 「/new 후」).

- [ ] **Step 4: `docs/removed-tests.md`** — 「시험 확인의 지우기 판단」 대로 두 줄을 그대로 둔다. `git diff origin/main...HEAD -- docs/removed-tests.md` 가 그 두 줄의 더함뿐인지 본다.

- [ ] **Step 5: 닿는 시험**

Run: `for t in shared/tests/test_changelog_integrity.sh plugins/spec-distill/tests/test_readme_sync.sh shared/tests/test_plugin_description_parity.sh; do echo "== $t"; bash "$t" 2>&1 | tail -2; done; grep -c '/compact' plugins/spec-distill/README.md; git diff origin/main...HEAD -- plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md | grep -c '^+.*/compact'`
Expected: 시험 실패 0. 마지막 수는 `0`(README 의 기존 `/compact` 수는 기본 브랜치와 같다 — 첫 수는 `git show origin/main:plugins/spec-distill/README.md | grep -c '/compact'` 와 같아야 한다).

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md
git commit -m "chore(spec-distill): 같은 턴 호출로 다시 쓴 머지 뒤 동작의 기록"
```

---

### Task 6: 닿는 시험 · 마지막 리뷰 · 미룸 · PR 준비

**AC:** AC12 · AC13 · 마지막 리뷰가 AC1 – AC18 전부를 판정

**Files:**
- Modify: 설계문서 `## 미룸` (미룬 것이 있으면)
- Create(git 추적 안 함): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E2/final-review-ac-2.md` · 같은 폴더의 `pr-body-2.md` (첫 구현의 `final-review-ac.md` · `pr-body.md` 는 덮어쓰지 않는다)

- [ ] **Step 1: 닿는 시험을 도출해 돈다** (`2e6610eb#r2.1`) — 아래 스크립트를 TMPDIR 에 두고 돌려 목록을 얻는다(레포에 넣지 않는다).

```bash
#!/usr/bin/env bash
# 이 브랜치가 바꾼 파일을 읽는 시험: 경로로 읽는 것 + --emit-scanned 가 그 파일을 내는 것 + 이름 grep + 질문 자리 검사
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
CHANGED="$(git diff --name-only origin/main...HEAD | grep -v '^docs/superpowers/')"
{
  for f in $CHANGED; do
    k="${f#plugins/*/}"
    git grep -l -F -- "$k" -- 'plugins/*/tests/test_*' 'shared/tests/test_*'
  done
  git grep -l -E 'pr-merge\.md|proceed-gate|roadmap-draft' -- 'plugins/*/tests/test_*' 'shared/tests/test_*'
  for t in $(git grep -l -F -- '= "--emit-scanned"' -- 'plugins/*/tests/test_*.sh' 'shared/tests/test_*.sh'); do
    out="$(bash "$t" --emit-scanned 2>/dev/null)" || continue
    for f in $CHANGED; do printf '%s\n' "$out" | grep -qxF -- "$f" && { printf '%s\n' "$t"; break; }; done
  done
  printf '%s\n' shared/tests/test_ask_recommendation.sh
} | sort -u
```

목록의 셸 시험은 `bash <t>`, python 시험은 `python3 tools/suite/run_unittest_dir.py <폴더> <파일 이름>` 으로 돈다. Expected: 실패 0. 실패가 있으면 이름과 출력을 보고하고, 이 브랜치가 바꾼 글 · 시험과 닿는지 가린다(worktree 에서만 나는 기존 실패가 있다 — 닿지 않으면 그렇다고 적는다). 전체 스위트는 돌리지 않는다.

- [ ] **Step 2: 손대지 않을 것을 확인한다(AC12)**

Run: `git diff --name-only origin/main...HEAD | grep -E 'skills/epic-conductor/|references/conducting|shared/tests/fixtures/ask-sites\.tsv' ; for m in roadmap-pr roadmap-merge roadmap-merge-recheck; do diff <(git show origin/main:plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md | awk -v b="<!-- $m:begin -->" -v e="<!-- $m:end -->" 'index($0,b){f=1;next} index($0,e){f=0} f') <(awk -v b="<!-- $m:begin -->" -v e="<!-- $m:end -->" 'index($0,b){f=1;next} index($0,e){f=0} f' plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md) >/dev/null || echo "펜스 바뀜: $m"; done`
Expected: 출력 없음.

- [ ] **Step 3: 마지막 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰를 쓰기 도구 없는 리뷰어(예: `feature-dev:code-reviewer`, 모델은 가장 능력 있는 등급)로 띄운다. 범위는 `6a4b2bf1d..HEAD`(이 계획의 구현 커밋)와 `origin/main...HEAD` 의 최종 diff 둘. 설계문서 · 이 계획 경로를 주고 아래를 싣는다:
  - 설계문서 `## Acceptance Criteria` 의 AC 목록 전부(AC1 – AC18)를 글자 그대로. 리뷰어는 AC 마다 한 줄 `AC<n>: <구현됨 | 미룸 | 빠짐> — <근거(파일:줄 또는 사유)>` 로 보고한다. AC10 의 「승인받은 다섯 칸 표가 PR 본문에」 와 AC13 의 「세 곳에 알린 사실」 은 PR 을 열 때 채워지므로 PR 본문 초안(Step 6)을 근거로 판정한다.
  - 설계문서 `## 있는 것 검토` 가 고른 것(정본 기타 칸 「여기서 계속」 · 이어 가는 게이트의 완료 동작 · 부르지 못할 때의 갈래 · 기타 칸 「`/new` 후」 · 다음 세션 명령 규칙(두 줄 따로 입력 · 위치 공시) · 지휘자의 진입 단계 · 머지 펜스 셋 · 자동 압축)을 실제로 빌려 썼는지, 같은 것을 다시 만들지 않았는지(예: 길이를 재는 장치 · 끊는 갈래를 새로 만들지 않았는지) 묻는다.
  - 이 계획의 Review Focus 다섯 줄과 「첫 구현에서 걷는 것 · 남기는 것」 표 — 걷을 것이 남지 않았는지(`/compact` · 「꼴」 낱말 · `ask-sites.tsv` diff) 묻는다.
  - 전체 스위트는 돌리지 말고, 돌려야 하면 Global Constraints 의 잠금 줄로만 돈다고 싣는다.
  리뷰어는 파일을 쓰지 못하므로 보고 글을 돌려받아 `…/report/E2/final-review-ac-2.md` 에 AC 줄을 그대로 옮긴다(git 추적 안 함). 검사기가 읽는 꼴(`AC<n>: 구현됨 — …`)이 아니면 뜻을 바꾸지 않고 괄호 자리만 고친다.

- [ ] **Step 4: 리뷰 지적을 고친다** — 고친 것은 그 과제의 닿는 시험을 다시 돌려 커밋한다. 고치지 않고 미루는 것은 Step 5 로.

- [ ] **Step 5: 미룸 표** — 판정이 미룸 · 빠짐인 AC 와 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 에 `| 항목 | 이유 | 받는 곳 |` 표로 올린다(받는 곳은 로드맵의 에픽 번호 `E<n>` 또는 이슈 `#<n>` — 검사기가 읽는 꼴). 없으면 「미룬 것 없음」 그대로. 걸어 보기(Verification Plan 5)는 설계가 이미 E8 에 넘겼으므로 줄을 더하지 않는다. 바꿨으면:

```bash
git add docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md
git commit -m "docs(spec): E2 다시 한 구현 뒤 미룸 표"
```

- [ ] **Step 6: PR 본문 초안과 덮음 점검**
  - `…/report/E2/pr-body-2.md` 에: 바뀐 동작 요약(같은 턴 호출 · 「`/new` 후」 · 부르지 않는 갈래) · 첫 구현(압축 꼴)을 걷은 까닭 한 줄(설계 `## 재결정 기록` 둘째 · 셋째 행) · 승인된 다섯 칸 표와 답(`relay/E2/relay-2.md` 의 표와 「승인 (권장)」 그대로) · 판 올림 · 「알림」 절(받는 곳 셋 — 지휘 맥락 경제 로드맵의 리더 · 압축 권유 걷어내기 일(`feature/drop-compact-suggestions`) · 화면 글 로드맵의 E2. 알릴 것 — 로드맵 잡기가 머지를 확인한 턴에 같은 턴에 지휘자를 부른다(머지 뒤에 `/compact` 를 권하는 갈래는 없다) · `conducting-resume.md` 는 이 PR 이 고치지 않았다 · 정본에서 고친 세 문장 · 지휘 맥락 경제 로드맵에는 정본 새 문장의 낱말 「지휘자」 와 그것을 무는 락. 보낸 사실은 지휘자가 PR 을 열 때 채운다). `ask-sites.tsv` 는 이 PR 이 바꾸지 않는다고 적는다. 끝에 `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
  - Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/.claude/worktrees/e2-merge-continue/docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E2/final-review-ac-2.md`
  - 경고가 있으면 PR 을 만들기 전에 사용자에게 그대로 보인다. PR 은 지휘자가 연다.
