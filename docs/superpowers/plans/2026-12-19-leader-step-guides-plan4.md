# 리더 덜기와 다시 띄우기 — 계획 4 낱말과 수리 열넷 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사람과 모델이 지금 읽는 글의 「지휘자」 · 「지휘 세션」 을 「리더」 · 「리더 세션」 으로 바꾸고(설계 §5), 계획 4 가 받은 수리 열넷(동작 넷 · 글 열)을 한다.

**Architecture:** 낱말은 치환 하나로 한 커밋에 바꾼다 — 낱말이 든 파일 101개 가운데 94개가 테스트로 서로 엮여 있어 나눠 커밋하면 사이 커밋이 붉다. 옛 기록을 읽는 코드는 한 곳(상태 브랜치 STATUS 의 계산 줄)이고, 치환 앞 커밋에서 두 낱말을 다 읽게 한다. 수리는 낱말 커밋 뒤에 따로 간다 — 동작 넷은 실패하는 테스트를 먼저 쓰고, 글 고침은 커밋이 근거다.

**Tech Stack:** Python 3(표준 라이브러리) · unittest · bash 3.2 에서 도는 셸 테스트(`shared/tests/assert.sh`) · git · perl(치환 한 줄).

**Spec:** `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` — §5 낱말, §6 표의 계획 4 줄, AC30 ~ AC34 · AC38 · AC39, `## 결정 기록` 의 2026-12-19 줄(계획 4 의 범위), `## 미룸` 표에서 계획 4 가 받은 여덟 행(Task 10 Step 3 의 표). AC19 는 글자를 구현에 맞춘 것이라 확인만 한다.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 기준이다. `shared/` · `docs/` · 다른 플러그인은 레포 루트 기준으로 적는다.
- 낱말 규칙(설계 §5 그대로):
  - 「「지휘자」 는 「리더」 로, 「지휘 세션」 은 「리더 세션」 으로.」 대상은 `plugins/*` 와 `shared/` 의 skill 본문 · reference · agent 정의 · 틀 · README · 스크립트가 사람에게 내는 문자열과 주석 · bash 펜스의 echo 글 · PR 본문 틀, 그리고 `docs/` 의 규칙 문서다.
  - 「하는 일의 이름은 그대로 둔다 — 「지휘」 · 「지휘 순환」 · 「지휘 절차」 · 설계문서의 `## 지휘 기록` 절 이름.」
  - 「식별자는 그대로 둔다 — `epic-conductor` · `conductor_*.py` · `conductor-*.md` · 상태 폴더와 브랜치의 `conductor/`.」 파일 이름 · 호출 이름 · 스크립트 인자 이름을 바꾸지 않는다(AC31).
  - 「기록은 고치지 않는다 — CHANGELOG 의 지난 판 항목 · 커밋된 로드맵과 설계문서 · 보관 폴더 · 사용자 원문 인용.」
  - 「스크립트 문자열과 그 글자를 박은 테스트는 한 커밋에서 함께 바꾼다.」(AC32)
- 하지 않는 것: 설계가 닫은 행(테스트 짜임 정리 · 변이에서 살아남은 갈래 · 겹친 코드 모으기 · 드러내는 쪽으로 실패하는 갈래), 넘겨받기 질문 앞에 자리 글 보이기, 같은 이름 터미널 가르기. 지나가다 보여도 정리하지 않는다. `skills/epic-conductor/references/merge-prep.md` 의 「경합으로 보고」 문장은 다른 에픽(E4 계획 3)이 고친다 — 이 계획은 그 문장을 건드리지 않는다.
- 사람에게 보이는 글의 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다(레포 `CLAUDE.md`). 있는 문구 락의 글자를 치환에 맞춰 고치는 것은 새로 더하는 것이 아니다. AC39 의 글 고침은 새 테스트로 물지 않는다 — 이미 테스트가 무는 줄만 그 테스트를 함께 고친다. AC38 의 안내 줄은 스크립트가 확인한 사실만 말하게 쓴다(어느 경우인지 스크립트가 가를 수 없으면 두 경우를 다 말하고 판단을 읽는 쪽에 남긴다).
- 테스트는 `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 「없어야 한다」 확인에는 「있을 때 잡힌다」 짝을 둔다. 새 셸 테스트 파일은 만들지 않는다(있는 파일에 행을 더한다). 테스트를 돌릴 때 `PYTHONDONTWRITEBYTECODE=1` 을 주고 `LC_ALL` 은 붙이지 않는다. 임시 폴더(`TMPDIR`)가 레포 안이면 붉어지는 테스트(`test_ledger_root.sh` · `test_ledger_wiring.sh` · `test_repo_defaults.py` · `test_control_plane.sh`)는 그 명령에만 레포 밖 임시 폴더를 준다.
- **과제에서 전체 스위트를 돌리지 않는다.** 과제 경계에서는 그 과제가 이름 붙인 테스트만 돈다. 전체 스위트는 구현이 끝난 뒤 리더의 머지 전 대조에서 한 번 돈다. 그래도 돌려야 하면 보내는 글이 준 스위트 잠금 줄로만 돈다(그 줄은 보내는 글에 있고 이 계획에 싣지 않는다). 실행 방식이 띄우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 문단을 그대로 싣는다.
- **붉어지는 기존 테스트는 과제 결과에 표로 적는다** — 테스트 파일과 단언 · 옛 기대값 → 새 기대값. 아래 `## 뒤집히는 테스트` 가 이름 붙인 것 밖의 붉음은 고치지 않고 멈춰 「무엇이 · 어디서 · 어느 설계 줄과 다른가」 를 돌려보낸다. 이 계획에는 테스트를 지우거나 줄이는 과제가 없다 — 그래야 하는 자리가 생기면 멈추고 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표를 만들어 돌려보낸다.
- 설계문서의 글자 · 수용 기준 · 사용자에게 보이는 동작을 이 계획이 적은 것과 다르게 바꿔야 하면 고치지 않고 물음으로 돌려보낸다. 설계문서는 Task 10 이 적은 자리 말고는 고치지 않는다.
- 커밋: pathspec 커밋(`git commit -m … -- <경로…>`) · Conventional Commits · 설명은 한국어 · type/scope 는 영어 · 트레일러는 보내는 글이 정한 대로. `git stash` · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 `## 확인한 끝` 절과 상태 브랜치 쓰기는 하지 않는다. 프로세스를 이름 패턴으로 죽이지 않는다.
- 판: 번호를 이 계획에 못 박지 않는다 — 「머지할 때 기본 브랜치 판 위의 다음 번호」 다(`## 판 올림`).

## Review Focus

1. **옛 낱말로 쓰인 STATUS 를 새 판이 읽는 경우** — 도는 로드맵의 상태 브랜치에는 「지휘 세션」 으로 쓰인 계산 줄이 남아 있다. 새 판은 두 낱말을 같은 줄로 읽어야 한다. Task 2 의 `test_stamp_reads_both_words` 가 문다. 거꾸로(옛 판 세션이 새 낱말의 STATUS 를 읽는 경우)는 이 계획이 바꿀 수 없다 — 옛 판은 「앞의 STATUS 를 읽지 못해 새로 쓴다」 로 가고 다른 로드맵의 현황에는 읽지 못한 로드맵으로 나온다. CHANGELOG 에 적는다(Task 11).
2. **치환 뒤 다른 브랜치가 옛 낱말을 다시 들여오는 경우** — 치환 커밋 뒤 기본 브랜치를 합치면 그 사이 머지된 글의 옛 낱말이 들어온다. Task 11 의 마지막 세기는 기본 브랜치를 합친 **뒤에** 돈다. 머지 뒤에도 무는 락은 두지 않는다(설계 「테스트할 자리」 에 없다).
3. **번호가 없는 옮김 기록 이름 · 같은 번호 · 0 으로 시작하는 번호** — `relay-x.md` · `relay-02.md` 와 `relay-2.md`. 번호 차례로 고쳐도 내용은 빠지지 않아야 한다. Task 5 의 `test_relay_files_come_in_number_order` 가 다섯 이름으로 문다.
4. **스위트 대조 폴더 안의 다른 worktree** — 합친 사본(`base` · `merged`)만 빼야 하고 같은 폴더의 다른 이름은 주인 모를 것으로 남아야 한다. Task 7 의 `test_orphans_skips_merge_check_copies` 가 `extra` 로 문다.
5. **플러그인이 싣지 않는 `shared/` 파일 · `tests/` 아래 링크** — 링크가 없는 `shared/` 파일이나 `tests/` 아래 링크로만 닿는 파일을 바꾼 PR 은 판 겹침으로 세지 않아야 한다. Task 8 의 케이스 「아」 가 문다.

## 계획이 정한 것

설계가 계획에 넘긴 것과, 설계 글자만으로는 정해지지 않아 계획이 고른 것이다. 사용자가 정한 것(`## 결정 기록` 의 2026-12-19 줄)은 고치지 않았다.

| # | 무엇 | 정한 것 | 다른 길 |
|---|---|---|---|
| 1 | 낱말을 몇 커밋으로 | 한 과제 · 한 커밋(Task 3). 낱말이 든 파일 101개 가운데 94개가 「테스트가 그 파일을 이름으로 읽는다」 로 이어진 한 덩어리다 | 폴더별로 나누면 사이 커밋이 붉다 |
| 2 | `docs/` 의 대상 | 규칙 문서 둘 — `docs/git-workflow/branch-strategy.md`(2줄) · `docs/testing.md`(1줄). `docs/removed-tests.md`(지운 테스트마다 한 줄 남기는 기록 · 18줄) · `docs/qg-intent-answers/`(2줄) · `docs/superpowers/` 의 intent · interview · plans · roadmaps · specs 는 기록이라 고치지 않는다 | 기록 문서까지 바꾼다 |
| 3 | 테스트 준비물 둘(`tests/fixtures/conductor-e2e/roadmap.md` 1줄 · `tests/fixtures/team_repo.sh` 주석 1줄) | 함께 바꾼다 — 옛 기록을 흉내 낸 것이 아니라 지금 꼴의 준비물이다 | 그대로 둔다(AC30 이 세지 않는 곳) |
| 4 | 옛 기록을 읽는 코드 | 한 곳 — `scripts/conductor_status.py` 의 `STAMP_LINE_RE`. 읽기는 두 낱말, 쓰기는 새 낱말. 치환 뒤 대상에 남는 옛 낱말은 그 읽기를 무는 테스트의 한 줄뿐이다 | — |
| 5 | 사람이 고르는 선택지 이름과 옮김 표시 | 치환 그대로 — 「승인 — 이어서 지휘자」 → 「승인 — 이어서 리더」, 「지휘자가 만든 질문」 → 「리더가 만든 질문」, 「지휘자 의견:」 → 「리더 의견:」. 선택지 이름의 글자를 읽는 코드는 없다(spec 승인 줄은 `- spec 승인 · ` 머리와 날짜로 읽는다) | — |
| 6 | 도는 에픽의 옛 옮김 기록에 남은 옛 표시 | `agents/relay-checker.md` 에 옛 표시를 읽으라는 문장을 더하지 않는다 — 더하면 agent 정의에 옛 낱말이 남아 AC30 의 세지 않는 곳을 넓혀야 한다. 대조가 옛 표시를 어긋남으로 내면 리더가 그 기록이 치환 앞의 것인지 보고 가린다 | 한 문장을 더하고 AC30 의 세지 않는 곳에 넣는다 |
| 7 | 「리더」 한 줄의 자리(AC33) | 리더 역할 문서(사본과 틀) `## 할 일` 의 「- 과제를 받으면 바로 시작하지 않고 방향을 사용자에게 먼저 보인다.」 바로 앞 불릿. 글자는 차례의 줄과 같다. 틀을 무는 테스트가 머리를 둘로 · 머리 아닌 줄을 모두 불릿으로 · 앞 세 불릿과 끝 불릿을 고정해서다. 새 문구 테스트는 더하지 않는다 | — |
| 8 | 머지 준비 담당자의 기본 등급(미룸 행 — 설계에 값이 없다) | 센(`strong`) — 구현 담당자와 같다. 기본 브랜치를 합쳐 올리고, 통합 리뷰어를 띄우고, 리뷰 뒤 고침을 받아 코드를 고치는 자리다 | 최상(계획 담당자와 같게) · 표준 |
| 9 | 결과 대조 거절 줄의 안내(AC38) | 자리 표시를 「<소절 머리> 소절 안에 있다」 에서 「<소절 머리> 머리 뒤에 있다」 로(절 끝의 줄도 같은 소절로 찍히므로 「소절 안」 이라고 단정하지 않는다), 안내를 「옮겨 적은 지적이면 그 줄을 「- 키: 값」 꼴이 아니게 고쳐 쓰고, 리뷰어가 정말 돌지 못했으면 리뷰어를 다시 돌리거나 그 줄을 첫 소절 앞에 둔다」 로. 미룸 행의 「같은 함수의 여러 원문을 다루는 일」 은 닫힌 행이라 하지 않는다 | — |
| 10 | 주인 모를 worktree 목록(AC38) | 어느 로드맵의 것이든 스위트 대조 사본(지휘 상태 폴더 아래 `merge-check/run-*/` 의 `base` · `merged`)을 뺀다 — AC38 의 글자가 로드맵을 가르지 않는다(2026-12-23 리더가 고침). `disposable_kind` 는 넓히지 않는다. 지시서(걸음 1)는 고치지 않는다 | 지시서에 「고르지 말라」 한 문장 |
| 11 | 판 겹침 확인(AC38) | 플러그인 폴더 안의 링크(`tests/` 아래 것은 빼고)가 가리키는 `shared/` 경로가 기준과 HEAD 사이에 바뀌었으면 바뀐 파일로 센다. `shared/` 밖을 가리키는 링크는 세지 않는다 | — |
| 12 | 옮김 기록의 차례(AC38) | `relay-<번호>` 는 번호 차례(같은 번호는 이름 차례), 번호가 없는 이름은 그 뒤에 이름 차례 | — |
| 13 | 글 고침의 새 문장(AC39) | Task 9 · Task 10 의 표 — 지시서와 틀 일곱 곳 · 보내는 글 한 문장 · 설계문서의 편지 글자 다섯 곳 · `## 받은 넘김` 여섯 칸 | — |
| 14 | 받은 미룸 여덟 행 | 수리가 끝난 행을 표에서 지운다(Task 10) — 설계 고침 1 이 「구현이 끝나면 그 계획이 지운다」 로 정했다. 다른 절로 옮겨 적지 않는다(결정 기록 2026-12-19 줄과 git 이력에 남는다) | — |
| 15 | CHANGELOG 새 항목 | 옛 낱말을 쓰지 않는다(AC30 이 세지 않는 것은 지난 판 항목뿐이다) | — |
| 16 | 머지 뒤에도 AC30 을 무는 락 | 두지 않는다 — 설계 「테스트할 자리」 에 없다. 확인은 Task 11 의 세기다 | 부재 락을 더한다(설계 고침이 먼저다) |
| 17 | 로드맵 틀의 나무 해시를 박은 테스트(`tests/test_roadmap_write.sh` — 낱말이 없는 파일) | 치환 커밋에서 기대값을 새 값으로 바꾸고 「기준 값 갱신」 주석 한 줄을 더한다 — 그 파일의 앞선 갱신 셋과 같은 꼴이다 | — |

## 다시 확인(계획을 쓰며 본 것 — 2026-12-19, HEAD 512ac007c · origin/main 13005d8a5)

| 본 것 | 지금 |
|---|---|
| 낱말 수(대상 — 위 표 2 · 3 대로) | 101 파일 · 535줄. 테스트 폴더의 53 파일(준비물 · 도우미 셋 포함) · 그 밖 48 파일. `plugins/spec-distill` 84 파일 · `plugins/quality-gates` 4 · `plugins/project-init` 2 · `shared/` 9 · `docs/` 2 · `CLAUDE.md` 0. 2026-12-17 조사(551줄 · 103 파일)와 세는 범위가 다르다(그 조사는 기록 문서 셋을 세고 준비물 둘을 뺐다 — 같은 범위로 지금 553줄 · 102 파일) |
| 옛 낱말을 읽는 코드 | `scripts/conductor_status.py` 의 `STAMP_LINE_RE` 한 곳. 그 밖의 스크립트 줄은 출력 문자열 · 인자 설명 · 독스트링 · 주석이다 |
| 설계 §5 마지막 불릿(`tests/test_entry_guidance.sh` 의 커밋된 로드맵 쪽 단언) | 그 단언은 지금 없다 — 커밋 333a50ffb 가 걷었다(틀만 본다). 틀 쪽 단언만 새 낱말로 바뀌고 나머지 절반은 닿지 않는다 |
| 설계 Files to Modify 의 `plugins/plugin-audit/` · 철학 문서 | 지금 레포에 없다. `CLAUDE.md` 는 0건이라 고치지 않는다 |
| 설계 §6 「계획 4 는 PR #332 가 머지된 뒤에 쓴다」 | 머지됐다(2026-11-24) |
| 차례의 「리더」 한 줄(AC33) | `references/conducting.md` 에 있다(계획 1). 리더 역할 문서의 사본과 틀에는 없다 — 두 파일의 `## 할 일` 아래 글은 같다 |
| 치환 모의 실행(레포 밖 사본) | 치환 한 줄 명령(Task 3)이 101 파일 · 534줄을 바꾸고 파일 모드는 그대로다. 치환 뒤 테스트를 돌린 결과는 `## 뒤집히는 테스트` 에 |
| 수리 모의 실행(레포 밖 사본) | Task 2 · 5 · 6 · 7 · 8 의 테스트 코드와 구현을 사본에 넣어 실패 → 통과를 봤다(macOS 의 bash 3.2 에서). 이어 계획 차례대로(수리 → 치환 → Task 4 · 9 · 10 의 글 고침) 넣은 사본에서 고친 글을 이름으로 읽는 테스트 24개가 통과했다 |
| 수리의 근거 자리 | 아래 표의 구절이 그 파일에 한 번씩 있다(Task 1 이 다시 본다). 표 안의 `\|` 는 `|` 한 글자다 |

| 수리 | 파일 | 지금 있는 구절 |
|---|---|---|
| 맨 번호(D3) | `references/conducting-step-4.md` | 「사용자에게 묻고(걸음 2), 답 전에는」 · 「걸음 5 가 바탕을 바꾼 직후에 적는다」 |
| 맨 번호(D3) | `skills/epic-conductor/SKILL.md` | 「`conducting.md` 걸음 1 의 맞추기 순서대로」 · 「절차는 지휘 절차의 `## team 형식 로드맵` 절이다.」 |
| 돌려보낼 줄(D33) | `references/conducting-step-5.md` | 「1(받지 않음)이면 첫 어긋남 줄 하나를 그 담당자에게 돌려보낸다」 |
| 받는 에픽 칸(P1) | 같은 파일 | 「리더가 리뷰어 원문에서 읽고 받는 에픽을 정한다.」 |
| 하위 agent 의 자리(P2) | 같은 파일 | 「없으면 `--via agent` 로 채운 같은 글로 하위 agent 로 보낸다.」 |
| 채운 뒤 어색한 문장(D36) | `skills/epic-conductor/references/merge-prep.md` | 「`<SD>` 는 spec-distill 플러그인 폴더의 절대경로이고,」 |
| 처음 모드 틀(D35) | 같은 파일 | 「통합 리뷰를 다시 돌릴지의 판단:」 이 한 번(`## 맡는 일 — 다시 대조` 에만) |
| 기본 등급(D38) | `references/conductor-dispatch.md` | 「- 기본 등급: 계획 담당자는 최상(`top`), 구현 담당자는 센(`strong`)이다.」 |
| 「경합으로 보고」 | 같은 파일 `## 마지막 보고` | 「그 대조에서 사라지는 실패는 경합으로 보고 알린다.」 |
| 거절 줄의 안내(D37) | `scripts/merge_prep.py` 의 `check_review` | `place + " 소절 안", " — 옮겨 적은 지적이면 그 줄을 「- 키: 값」 꼴이 아니게 고쳐 쓴다")` |
| 합친 사본(P3) | `scripts/conductor_ledger.py` 의 `c_orphans` | `stray = [w for w in items[1:] if w["path"] not in known]` |
| 옮김 기록의 차례(D29) | `scripts/pr_confirm.py` 의 `_relay_lines` | `files = sorted(p for p in folder.glob("relay-*.md")) if folder.is_dir() else []` |
| 판 겹침(P5) | `shared/tests/test_version_bump_merge.sh` 의 `check_repo` | `files="$(git -C "$repo" diff --name-only "$base" HEAD -- "plugins/$p/"` — 플러그인 폴더만 본다 |
| 편지 글자(D25) | 설계문서 | Task 10 표의 다섯 구절 |
| 받은 넘김(P6) | 설계문서 `## 받은 넘김` | 「\| 미룸(E4) \|」 여섯 칸(같은 일의 `## 미룸` 표 행은 받는 곳이 E5 다) |

## 겹치는 열린 일

같은 파일을 고치는 다른 일이다(2026-12-19). 구현은 E4 계획 3 이 머지된 뒤에 시작하고, Task 1 이 그때의 기본 브랜치를 합친 뒤 다시 잰다.

| 일 | 겹치는 파일 | 이 계획의 대응 |
|---|---|---|
| E4 계획 3(`feature/result-and-walk-repairs` — 브랜치에는 계획과 설계문서만 있다. 그 계획의 Files 줄에서 읽었다) | `references/conducting-team.md` · `references/team-files.md` · `scripts/conductor_ledger.py` · `scripts/merge_check.py` · `scripts/merge_prep.py` · `skills/epic-conductor/references/merge-prep.md` · `tests/test_human_record.sh` · `tests/test_merge_check.sh` · `tests/test_merge_prep.py` · 판 파일 · CHANGELOG | 먼저 머지된다. `merge-prep.md` `## 맡는 일 — 처음` 1번의 끝 문장(경합)은 그 계획이 바꾼다 — 이 계획은 그 문장을 건드리지 않는다. 그 계획이 새로 쓴 글의 낱말은 Task 3 의 명령이 그때의 파일에서 잡는다. Task 6 · 7 · 9 는 구절로 자리를 찾는다 |
| `feature/screen-text-reduce`(브랜치에는 계획과 설계문서만 있다) | 그 계획이 `scripts/pr_confirm.py` 와 `tests/test_pr_confirm.py` 를 지우고 걸음 5 의 그 스크립트를 부르는 문장 · `tests/test_merge_prep.py` 의 케이스 하나를 걷는다 | Task 5 는 구현을 시작할 때 `scripts/pr_confirm.py` 가 기본 브랜치에 있을 때만 한다. 그 일이 뒤에 머지되면 Task 5 의 고침은 스크립트와 함께 사라진다 |
| PR #475 `feature/intent-sync-rethink` | `README.md` · `dependencies.md` · `references/proceed-gate.md` · `references/team-files.md` · `skills/context-build/references/finishing.md` · `skills/spec-review/SKILL.md` · `tests/` 여섯 · `shared/tests/` 둘 · 판 파일 · CHANGELOG | 낱말 줄에서 충돌이 날 수 있다 — 뒤에 머지되는 쪽이 합치며 옛 낱말을 다시 센다 |
| PR #477 `feature/status-board-skeleton` | `dependencies.md` · `scripts/control_plane.py` · `tests/conductor_branch_fixture.py` · `tests/test_control_plane.py` · 판 파일 · CHANGELOG | 같음 |
| PR #476 · #478 · #481 | 겹치는 파일 없음 | — |

## 판 올림

| 플러그인 | 올리나 | 등급 | 까닭 |
|---|---|---|---|
| spec-distill | 올린다 | minor | 사람이 고르는 선택지 이름과 스크립트 출력의 낱말이 바뀌고 STATUS 계산 줄의 낱말이 바뀐다. 동작 넷이 달라진다(AC38) |
| quality-gates | 올린다 | patch | skill 본문 1줄 · reference 1줄 · 스크립트 주석 1줄과, 링크로 싣는 `shared/` 파일 넷(`repo_defaults.py` · `roadmap_model.py` · `team_layout.py` · `suite_lock.py`)의 낱말 |
| project-init | 올리지 않는다 | — | 바뀌는 것이 `README.md` 와 `tests/` 뿐이다(판 올림 규칙이 빼는 것). 링크로 싣는 `shared/` 파일 둘은 바뀌지 않는다 |

번호는 머지할 때 기본 브랜치 판 위의 다음 번호다. 세 플러그인 모두 v1.0.0 이상이라 올리는 플러그인은 `CHANGELOG.md` 에 적는다.

## 뒤집히는 테스트

| 테스트 | 무엇이 | 옛 기대값 → 새 기대값 | 과제 |
|---|---|---|---|
| 테스트 폴더의 낱말이 든 53 파일(준비물 · 도우미 셋 포함) | 문서 · 스크립트 출력의 낱말을 박은 단언과 바늘 | 「지휘자」 → 「리더」 · 「지휘 세션」 → 「리더 세션」. 다른 글자는 바뀌지 않는다 | 3 |
| `tests/test_conductor_status.py` | 계산 줄을 박은 단언 둘 | 「· 지휘 세션 aaaa1111」 → 「· 리더 세션 aaaa1111」 | 3 |
| `tests/test_roadmap_write.sh`(낱말이 없는 파일이다) | 「R1 AC3: 옛 형식 create 의 나무가 변경 전과 바이트가 같다」 의 나무 해시 — 로드맵 틀(`templates/roadmap-template.md`)의 세 줄이 낱말로 바뀌어 만든 나무가 달라진다 | `4ad43b1a…` → 치환 뒤 그 단언이 내는 값(2026-12-19 의 사본에서 `666916b9…`) | 3 |
| `tests/test_walk_docs.py` | `test_old_templates_do_not_change` 의 기준 글 — 고정한 커밋 `3b4e582a` 의 옛 틀은 옛 낱말로 쓰였다 | 기준 글에 같은 낱말 치환을 얹어 견준다(견주는 틀의 수와 바이트 견줌은 그대로) | 3 |
| `tests/test_conductor_dispatch_reference.sh` | `## 마지막 보고` 의 `once` 행 하나 | `'경합으로 보고'` → `'까닭(경합 · 다른 범위 · 이름 바뀜)은 가리지 않는다'` | 9 |
| `tests/test_model_routing_docs.py` | 있어야 하는 구절 목록 · 값 축 변이 | 「머지 준비 담당자는 센」 을 더한다(있던 것은 그대로) | 9 |
| `tests/test_merge_prep.py` | `test_reviewer_down_key_form_is_refused_anywhere_in_section` | 단언을 더한다(있던 것은 그대로) | 6 |
| `shared/tests/test_version_bump_merge.sh` | 준비물 레포의 기준 커밋 | `shared/` 파일 셋과 링크 둘을 더한다(있던 케이스의 기대값은 그대로) | 8 |

계획을 쓰며 레포 밖에서 모의로 돌렸다(2026-12-19 · 기준 `13005d8a5`):

- 치환만 한 사본 — 낱말이 든 테스트와 `shared/tests/` 의 테스트 105개 가운데 치환 때문에 붉어진 것은 없다.
- 계획의 끝 상태(수리 → 치환 → 글 고침)를 넣은 사본 — 테스트 파일 418개(`plugins/*/tests` · `shared/tests` · `tools` 의 `test_*.sh` · `test_*.py`) 가운데, 치환 앞에는 통과하고 끝 상태에서만 붉은 것은 위 표의 `tests/test_roadmap_write.sh` 하나다. 이 파일에는 옛 낱말이 없어 「바뀐 테스트」 목록에 들지 않는다 — Task 3 Step 4 가 따로 고친다.
- git 이력을 읽는 테스트 여섯(`test_review_hook_removed.py` · `test_roadmap_migrate.py` · `test_roadmap_model.py` · `test_ledger_sweep.py` · `test_ledger_root.sh` · `shared/tests/test_charter_citations.sh`)은 이력 없는 사본에서는 치환과 상관없이 붉어, 이력이 있는 클론에서 끝 상태 앞뒤로 다시 돌렸다 — 앞뒤 모두 통과한다.
- `plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh` 의 한 단언은 사본과 클론에서 치환 앞에도 붉다(레포 밖 사본이라는 조건 탓으로 보이고 까닭은 가리지 않았다) — 이 계획이 바꾸는 것이 아니다.
- 이 확인은 그날의 기본 브랜치까지다. 그 뒤 기본 브랜치에 들어온 테스트는 Task 3 Step 5 가 따로 돈다.

---

### Task 1: 가벼운 다시 확인 (AC19 · AC30)

**Files:** 고치지 않는다(기본 브랜치를 합친 커밋만 생긴다) — 결과는 과제 보고에 적는다.

- [ ] **Step 1: 바탕을 맞춘다.** `git fetch origin` 뒤 `git symbolic-ref -q --short refs/remotes/origin/HEAD` 로 기본 브랜치를 읽고, `git merge-base --is-ancestor origin/HEAD HEAD` 가 0 이 아니면 `git merge origin/<기본 브랜치>`(rebase 아님) 한다. 충돌이 나면 풀지 않고 멈춰 충돌 파일을 보고한다. 합친 뒤의 `git log --oneline -1 origin/HEAD` 를 보고에 적는다.
- [ ] **Step 2: 낱말 수를 다시 잰다.**

```bash
git grep -c -I -F -e 지휘자 -e '지휘 세션' -- 'plugins/' 'shared/' 'docs/' 'CLAUDE.md' \
  ':!docs/superpowers/' ':!*CHANGELOG.md' ':!docs/removed-tests.md' ':!docs/qg-intent-answers/'
```

파일 수와 줄 수 합을 `## 다시 확인` 의 값(101 · 535)과 견줘 보고에 적는다. 수가 달라진 것은 멈출 사유가 아니다(Task 3 의 명령이 그때의 파일을 잡는다) — 새로 낱말이 든 파일의 이름을 적는다.
- [ ] **Step 3: 옛 낱말을 읽는 코드를 다시 본다.** `git grep -n -F -e 지휘자 -e '지휘 세션' -- 'plugins/*/scripts/*' 'shared/' ':!shared/tests/'`(2026-12-19 에 56줄 — 끝의 `/*` 가 없으면 플러그인 쪽이 0건이 된다) 의 줄 가운데 그 낱말로 **남의 글을 읽는** 줄(정규식 · `startswith` · `in` 견주기 · 사전 키)이 `scripts/conductor_status.py` 의 `STAMP_LINE_RE` 말고 더 있는지 본다. 더 있으면 멈춰 그 줄을 보고한다.
- [ ] **Step 4: 수리의 근거 자리를 다시 본다.** `## 다시 확인` 의 둘째 표와 Task 10 표의 구절마다 그 파일에 몇 번 있는지 센다(`grep -c -F -- '<구절>' <파일>`). 기대는 한 번이다(「| 미룸(E4) |」 는 여섯 번). `git cat-file -e origin/HEAD:plugins/spec-distill/scripts/pr_confirm.py` 의 종료 코드로 Task 5 를 할지 정한다 — 0 이 아니면 Task 5 를 건너뛰고 보고에 적는다.
- [ ] **Step 5: AC19 를 확인한다.** AC19 는 글자를 구현에 맞춘 것이다 — 고칠 코드가 없다. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py` 가 통과하는지(세션 담당자 대조가 「지울 줄」 · 「견줄 줄」 을 AC19 대로 내는지 무는 파일이다) 보고에 적는다.
- [ ] **Step 6: 달라졌으면 멈춘다.** Step 3 · Step 4 에서 어긋난 것이 있으면 구현하지 않고 「설계 원문 · 이 계획의 글 · 지금 글」 을 돌려보낸다. 없으면 「다시 확인 — 달라진 것 없음(<기본 브랜치 커밋>) · 낱말 <파일 수> · <줄 수>」 를 보고에 적는다.

### Task 2: 옛 낱말로 쓰인 STATUS 계산 줄도 읽는다 (AC30 · AC31)

**Files:**
- Modify: `scripts/conductor_status.py`(`STAMP_LINE_RE`)
- Test: `tests/test_conductor_status.py`

**Interfaces:**
- Produces: `STAMP_LINE_RE` 가 계산 줄의 「지휘 세션」 과 「리더 세션」 을 같은 줄로 읽는다. `parse_status(text) -> Status` 의 값은 낱말과 상관없이 같다. 쓰는 쪽(`render_status`)은 이 과제에서 바꾸지 않는다(Task 3 의 치환이 바꾼다).

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `tests/test_conductor_status.py` 의 `class Sync` 에:

```python
    def test_stamp_reads_both_words(self):   # 설계 §5 — 옛 기록의 낱말로 쓰인 계산 줄도 읽는다
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        text = self.status_text()
        old, new = "· 지휘 세션 aaaa1111\n", "· 리더 세션 aaaa1111\n"
        self.assertEqual(text.count(old) + text.count(new), 1)
        as_old = text.replace(new, old)
        self.assertEqual(CS.parse_status(as_old), CS.parse_status(as_old.replace(old, new)))
```

- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -k test_stamp_reads_both_words plugins/spec-distill/tests/test_conductor_status.py` → `StatusError: 계산 줄의 꼴이 다르다` 로 ERROR.
- [ ] **Step 3: `STAMP_LINE_RE` 의 `· 지휘 세션 ` 자리를 `· (?:지휘|리더) 세션 ` 으로 바꾼다.** 다른 글자는 그대로다. 이 꼴이면 그 줄에 옛 낱말이 이어진 글자로 남지 않는다.
- [ ] **Step 4: 통과를 본다** — 같은 명령이 OK, 이어 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py` 전체가 OK.
- [ ] **Step 5: 커밋** — `git commit -m "fix(spec-distill): STATUS 계산 줄을 두 낱말로 읽는다" -- plugins/spec-distill/scripts/conductor_status.py plugins/spec-distill/tests/test_conductor_status.py`

### Task 3: 낱말 치환 — 한 커밋 (AC30 · AC31 · AC32)

**Files:**
- Modify: 아래 Step 1 의 명령이 내는 파일 전부(2026-12-19 에 101개 — `## 다시 확인`). 링크 파일은 들지 않는다(가리키는 `shared/` 파일이 제 자리에서 든다).
- Test: `tests/test_roadmap_write.sh`(낱말은 없고 로드맵 틀의 나무 해시를 박은 단언 하나 — Step 4)

**Interfaces:**
- Consumes: Task 2 의 `STAMP_LINE_RE`(두 낱말 읽기)와 `test_stamp_reads_both_words` 의 `old, new = …` 줄 — 그 한 줄은 치환하지 않는다.
- Produces: 대상 안의 옛 낱말이 그 한 줄만 남는다.

- [ ] **Step 1: 치환한다.**

```bash
git grep -l -I -F -e 지휘자 -e '지휘 세션' -- 'plugins/' 'shared/' 'docs/' 'CLAUDE.md' \
  ':!docs/superpowers/' ':!*CHANGELOG.md' ':!docs/removed-tests.md' ':!docs/qg-intent-answers/' \
  | xargs perl -pi -e 'next if /old, new = "· 지휘 세션/; s/지휘 세션/리더 세션/g; s/지휘자/리더/g'
```

두 낱말 모두 받침이 같아 뒤의 조사는 그대로 맞는다 — 줄의 다른 글자는 손대지 않는다.
- [ ] **Step 2: 치환만 됐는지 본다.** 넷 다 맞아야 한다.

```bash
git diff --summary                      # 출력 없음(파일 모드 · 이름이 바뀌지 않았다)
git diff --shortstat                    # 더한 줄 수 = 뺀 줄 수
git diff -U0 | grep '^-' | grep -v -E '^--- (a/|/dev/null)' | grep -c -v -F -e 지휘자 -e '지휘 세션'   # 0
git diff -U0 | grep '^+' | grep -v -E '^\+\+\+ (b/|/dev/null)' | grep -c -v -F 리더                    # 0
```

- [ ] **Step 3: 남은 옛 낱말을 센다.** Task 1 Step 2 의 명령에서 `-c` 를 `-n` 으로 바꿔 돌린다. 나오는 줄은 `plugins/spec-distill/tests/test_conductor_status.py` 의 `old, new = …` 한 줄뿐이어야 한다. 식별자가 그대로인지도 본다 — `git diff --name-status` 에 `R` · `A` · `D` 가 없다(AC31).
- [ ] **Step 4: 로드맵 틀의 나무 해시를 따라 고친다.** `bash plugins/spec-distill/tests/test_roadmap_write.sh` 를 돌리면 「R1 AC3: 옛 형식 create 의 나무가 변경 전과 바이트가 같다」 한 줄만 붉고 `expected` · `actual` 두 값이 나온다. 달라진 것이 낱말뿐인지 본다 — `git diff -U0 -- plugins/spec-distill/templates/` 의 줄이 Step 2 의 두 확인을 지난 낱말 줄뿐이다(2026-12-19 에 `roadmap-template.md` 세 줄). 그 단언의 기대값을 `actual` 값으로 바꾸고, 단언 위의 「기준 값 갱신」 주석들 끝에 한 줄을 더한다 — 옛 낱말은 쓰지 않는다:

```bash
# 기준 값 갱신(leader-step-guides 계획 4): 로드맵 템플릿에서 로드맵을 이끄는 세션을 가리키는 낱말 세 줄만 「리더」 · 「리더 세션」 으로 달라졌고 나무의 나머지는 그대로다.
```

다시 돌려 전부 통과를 본다. 붉은 줄이 그 한 줄이 아니거나 틀의 다른 글자가 달라졌으면 고치지 않고 멈춰 보고한다.
- [ ] **Step 5: 테스트를 돈다.** 바뀐 테스트 파일 전부 · `shared/tests/` 의 테스트 · 이 계획을 쓴 뒤(`13005d8a5`) 기본 브랜치에서 새로 들어오거나 바뀐 테스트를 돈다(`.py` 는 `python3 -m unittest <파일>`, `.sh` 는 `bash <파일>`).

```bash
{ git diff --name-only -- 'plugins/*/tests/test_*' 'shared/tests/test_*'
  git ls-files 'shared/tests/test_*.sh' 'shared/tests/test_*.py'
  git diff --name-only --diff-filter=AM 13005d8a5 HEAD -- 'plugins/*/tests/test_*' 'shared/tests/test_*'; } | sort -u
```

기대: 전부 통과. 붉은 것이 있으면 그 단언이 낱말을 박은 것인지 본다 — 낱말이 아닌 다른 것으로 붉으면(치환으로 같은 문장이 둘이 됐다 · 옛 문구가 없어야 한다는 락이 새 문구를 문다 · 낱말 없는 테스트가 바뀐 글자에 묶여 있다 등) 고치지 않고 멈춰 보고한다. 낱말이 없는 테스트 가운데 여기서 돌지 않는 것은 계획을 쓸 때 모의 실행으로 봤고(`## 뒤집히는 테스트`), 머지 전 대조가 다시 본다.
- [ ] **Step 6: 과제 결과에 표를 적는다** — 테스트 파일마다 바뀐 줄 수(`git diff --numstat -- 'plugins/*/tests/' 'shared/tests/'`)와 「지휘자 → 리더」 · 「지휘 세션 → 리더 세션」, 그리고 Step 4 의 해시 앞뒤 값. 줄 단위 앞뒤는 `git diff -U0 -- 'plugins/*/tests/' 'shared/tests/'` 의 출력을 보고 폴더의 파일로 남긴다.
- [ ] **Step 7: 커밋** — 바뀐 파일 목록을 pathspec 으로 준다. `git diff --name-only | xargs git commit -m "refactor(leader): 사람에게 보이는 낱말을 「리더」 · 「리더 세션」 으로 바꾼다" --`. 커밋 뒤 `git status --short` 가 비었는지 본다.

### Task 4: 리더 역할 문서의 「리더」 한 줄 (AC33)

**Files:**
- Modify: `templates/team/role-leader.md` · `docs/superpowers/roadmaps/leader/CLAUDE.md`(레포 루트 기준)

- [ ] **Step 1: 두 파일에 같은 불릿을 넣는다.** `## 할 일` 의 「- 과제를 받으면 바로 시작하지 않고 방향을 사용자에게 먼저 보인다.」 바로 앞 줄에:

```
- 리더는 로드맵을 이끄는 세션이다 — team 형식 설계 걸음의 leader 역할이 그 세션이다.
```

글자는 `references/conducting.md` 의 「리더는 로드맵을 이끄는 세션이다 — team 형식 설계 걸음의 leader 역할이 그 세션이다.」 와 같다.
- [ ] **Step 2: 확인한다.** `grep -c -F '리더는 로드맵을 이끄는 세션이다' plugins/spec-distill/references/conducting.md plugins/spec-distill/templates/team/role-leader.md docs/superpowers/roadmaps/leader/CLAUDE.md` 가 셋 다 1. `diff <(sed -n '/^## 할 일/,$p' docs/superpowers/roadmaps/leader/CLAUDE.md) plugins/spec-distill/templates/team/role-leader.md` 가 비어 있다. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_files.py` 와 `python3 -m unittest -k DocLocks plugins/spec-distill/tests/test_merge_prep.py` 가 OK(틀의 꼴 · 끝 불릿 · 머지 준비 줄을 무는 테스트다 — 고칠 단언이 없다). 그 밖에 두 파일을 읽는 테스트는 `git grep -l -e 'role-leader' -e 'roadmaps/leader' -- 'plugins/*/tests/test_*' 'shared/tests/test_*'` 로 골라 돈다.
- [ ] **Step 3: 커밋** — `git commit -m "docs(spec-distill): 리더 역할 문서에 「리더」 가 가리키는 것 한 줄" -- plugins/spec-distill/templates/team/role-leader.md docs/superpowers/roadmaps/leader/CLAUDE.md`

### Task 5: 옮김 기록을 번호 차례로 (AC38 — `scripts/pr_confirm.py` 가 기본 브랜치에 있을 때만)

Task 1 Step 4 에서 그 스크립트가 기본 브랜치에 없으면 이 과제를 건너뛴다.

**Files:**
- Modify: `scripts/pr_confirm.py`(`_relay_lines` · 새 함수 `_relay_order`)
- Test: `tests/test_pr_confirm.py`

**Interfaces:**
- Produces: `_relay_order(path: Path) -> tuple` — `sorted(…, key=_relay_order)` 의 열쇠.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `class OldRepo` 에:

```python
    def test_relay_files_come_in_number_order(self):   # AC38 — relay-2 가 relay-10 앞
        self.write_design(design(APPROVE))
        for name in ("relay-10.md", "relay-2.md", "relay-1.md", "relay-x.md", "relay-02.md"):
            self.relay(name, relay_text())
        relay = section(self.ok(), "## 옮김 기록")
        names = [x[2:] for x in relay if x.startswith("- relay-")]
        self.assertEqual(names, ["relay-1.md", "relay-02.md", "relay-2.md", "relay-10.md", "relay-x.md"])
```

- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -k test_relay_files_come_in_number_order plugins/spec-distill/tests/test_pr_confirm.py` → 목록이 사전식(`relay-02` · `relay-1` · `relay-10` · `relay-2` · `relay-x`)이라 FAIL.
- [ ] **Step 3: `_relay_order(path: Path) -> tuple` 을 더하고 `_relay_lines` 의 `sorted` 에 열쇠로 준다.** 이름의 `relay-` 뒤 첫 `.` 앞이 ASCII 숫자뿐이면 `(0, <그 수>, <이름>)`, 아니면 `(1, 0, <이름>)`. 파일을 고르는 글롭과 그 밖의 줄은 그대로다.
- [ ] **Step 4: 통과를 본다** — 같은 명령이 OK, 이어 `python3 -m unittest plugins/spec-distill/tests/test_pr_confirm.py` 전체가 OK.
- [ ] **Step 5: 커밋** — `git commit -m "fix(spec-distill): 옮김 기록을 번호 차례로 싣는다" -- plugins/spec-distill/scripts/pr_confirm.py plugins/spec-distill/tests/test_pr_confirm.py`

### Task 6: 결과 대조 거절 줄의 안내 (AC38)

**Files:**
- Modify: `scripts/merge_prep.py`(`check_review` 의 `where, hint` 두 줄)
- Test: `tests/test_merge_prep.py`(`test_reviewer_down_key_form_is_refused_anywhere_in_section`)

- [ ] **Step 1: 실패하는 단언을 더한다** — 그 테스트의 `with self.subTest(where=where, form=label):` 안, 있던 두 줄 뒤에:

```python
                    line = next(ln for ln in out.splitlines() if ln.startswith("- 통합 리뷰: ") and "사용 한도" in ln)
                    quoted, real = "옮겨 적은 지적이면", "리뷰어가 정말 돌지 못했으면"
                    if where == "소절 앞":   # 자리가 맞는 보고 — 안내를 붙이지 않는다
                        self.assertIn("첫 소절 앞에 있다", line)
                        self.assertNotIn(quoted, line)
                        self.assertNotIn(real, line)
                    else:                    # 소절 머리 뒤 — 두 경우를 다 말하고, 소절 안이라고 단정하지 않는다
                        self.assertIn(mark + " 머리 뒤에 있다", line)
                        self.assertIn(quoted, line)
                        self.assertIn(real, line)
                        self.assertNotIn("소절 안", line)
```

- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -k test_reviewer_down plugins/spec-distill/tests/test_merge_prep.py` → 소절 머리 뒤의 자리 넷 × 꼴 둘, 여덟 subTest 가 FAIL(「소절 앞」 은 통과).
- [ ] **Step 3: `check_review` 의 안내를 고친다.** 자리가 「첫 소절 앞」 이 아닐 때 — 자리 글은 `place + " 머리 뒤"`, 안내는 ` — 옮겨 적은 지적이면 그 줄을 「- 키: 값」 꼴이 아니게 고쳐 쓰고, 리뷰어가 정말 돌지 못했으면 리뷰어를 다시 돌리거나 그 줄을 첫 소절 앞에 둔다`. 「첫 소절 앞」 일 때와 줄의 나머지(`- 통합 리뷰: … 이 결과는 받지 않는다. 담당자를 다시 보낸다`)는 그대로다. 긴 한글 문자열은 인접 문자열로 줄을 나눈다. 스크립트는 그 줄이 인용인지 진짜 보고인지 가르지 못한다 — 그래서 두 경우를 다 말하고 고르는 것은 담당자에게 남긴다.
- [ ] **Step 4: 통과를 본다** — 같은 명령이 OK, 이어 `python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py` 전체가 OK.
- [ ] **Step 5: 커밋** — `git commit -m "fix(spec-distill): 결과 대조 거절 줄이 두 경우의 할 일을 말한다" -- plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/tests/test_merge_prep.py`

### Task 7: 주인 모를 worktree 목록에서 스위트 대조 사본을 뺀다 (AC38)

**Files:**
- Modify: `scripts/conductor_ledger.py`(`c_orphans`)
- Test: `tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: 같은 파일의 `disposable_kind(root, roadmap: str, path: Path, follow: bool = True)` — 스위트 대조 사본이면 `"merge"` 를 낸다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_orphans` 가 있는 클래스(`class Resources`)에:

```python
    def test_orphans_skips_merge_check_copies(self):   # AC38 — 스위트 대조가 남긴 사본은 주인 모를 것이 아니다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        run = self._mdir() / "merge-check" / "run-z"
        run.mkdir(parents=True)
        for name in ("base", "merged", "extra"):
            sh(self.w, "worktree", "add", "-q", "--detach", str(run / name), "trunk")
        stray = self.add_wt("stray", "feature/stray")
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0)
        listed = [ln.split("\t")[0] for ln in out.splitlines() if "\t" in ln]
        self.assertEqual(sorted(listed), sorted([str(stray.resolve()), str((run / "extra").resolve())]))
```

- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -k test_orphans plugins/spec-distill/tests/test_conductor_ledger.py` → 목록에 `base` · `merged` 가 함께 나와 FAIL.
- [ ] **Step 3: `c_orphans` 의 `stray` 에서 어느 로드맵의 것이든 스위트 대조 사본인 worktree 를 뺀다(`disposable_kind` 는 넓히지 않는다).** 그 밖의 줄(상태 글 · 「주인 모름 worktree 없음」)은 그대로다.
- [ ] **Step 4: 통과를 본다** — 같은 명령이 OK(있던 `test_orphans` 셋 포함), 이어 `python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py` 가 OK(맞추기의 「주인 모를 worktree」 구간이 이 명령의 출력을 읽는다).
- [ ] **Step 5: 커밋** — `git commit -m "fix(spec-distill): 스위트 대조 사본을 주인 모를 worktree 로 내지 않는다" -- plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/tests/test_conductor_ledger.py`

### Task 8: 판 겹침 확인이 링크로 싣는 `shared/` 파일도 센다 (AC38)

**Files:**
- Modify: `shared/tests/test_version_bump_merge.sh`(레포 루트 기준 — 판정 함수 `check_repo` 와 준비물 케이스가 한 파일에 있다)

- [ ] **Step 1: 실패하는 케이스를 더한다.** 준비물 레포의 기준 커밋에 `shared/` 파일 셋과 링크 둘을 넣는다 — `newrepo` 의 `setver 1.0.0; edit plugins/p/a.md a; …` 줄 바로 뒤에:

```bash
  edit shared/s.py s; edit shared/o.py o; edit shared/t.py t
  ln -s ../../shared/s.py "$R/plugins/p/s.py"; ln -s ../../../shared/t.py "$R/plugins/p/tests/t.py"
```

케이스 「바」 뒤(`# 라 · 라': trunk 가` 주석 앞)에:

```bash
newrepo sa; setver 1.1.0; commit up; setver 1.0.0; commit down; edit shared/s.py x; commit "링크로 싣는 shared 만"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" \
  "같은 판으로 합쳐졌다: p (판 1.0.0 · 바뀐 파일 shared/s.py)" "사: 올렸다 되돌리고 링크로 싣는 shared 파일만 고치면 낸다"

note "준비물 레포 — 싣지 않는 shared 파일"
newrepo aa; setver 1.1.0; commit up; setver 1.0.0; commit down; edit shared/o.py x; edit shared/t.py x; commit "싣지 않는 shared"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "아: 링크가 없거나 tests 아래 링크로만 닿는 shared 파일은 세지 않는다"
```

- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_version_bump_merge.sh` → 「✗ 사: …」 한 줄만 붉다(「아」 와 있던 케이스는 통과).
- [ ] **Step 3: `check_repo` 가 링크로 싣는 `shared/` 파일을 더해 센다.** `files=…` 를 계산한 뒤 `[ -n "$files" ] || continue` 앞에(함수 머리의 `local` 에 `l t more` 를 더한다):

```bash
    for l in $(git -C "$repo" ls-tree -r HEAD -- "plugins/$p/" | awk '$1 == "120000" { print $4 }' | grep -v "^plugins/$p/tests/"); do
      t="$(python3 -I -c 'import os, sys; print(os.path.normpath(os.path.join(os.path.dirname(sys.argv[1]), sys.argv[2])))' \
        "$l" "$(git -C "$repo" cat-file -p "HEAD:$l")")"
      case "$t" in shared/*) ;; *) continue ;; esac
      more="$(git -C "$repo" diff --name-only "$base" HEAD -- "$t" | paste -sd, - | sed 's/,/, /g')"
      [ -n "$more" ] && files="${files:+$files, }$more"
    done
```

파일 머리의 주석 (3) 에 「그 플러그인이 링크로 싣는 `shared/` 파일(`tests/` 아래 링크는 뺀다)」 을 더한다.
- [ ] **Step 4: 통과를 본다** — `bash shared/tests/test_version_bump_merge.sh` 가 전부 통과(끝의 「이 레포 HEAD」 줄도 통과다 — 이 브랜치에는 판 파일을 고친 커밋이 아직 없어 판정식 (1) 에서 걸러진다). 이 파일을 읽는 락은 `git grep -l -F 'test_version_bump_merge' -- 'shared/tests/' 'plugins/*/tests/' tools` 로 골라 돈다.
- [ ] **Step 5: 커밋** — `git commit -m "test(shared): 판 겹침 확인이 링크로 싣는 shared 파일도 센다" -- shared/tests/test_version_bump_merge.sh`

### Task 9: 지시서와 틀의 글 고침 (AC39)

**Files:**
- Modify: `references/conducting-step-4.md` · `references/conducting-step-5.md` · `skills/epic-conductor/SKILL.md` · `skills/epic-conductor/references/merge-prep.md` · `references/conductor-dispatch.md`
- Test: `tests/test_conductor_dispatch_reference.sh`(한 행) · `tests/test_model_routing_docs.py`(구절 하나 · 변이 짝 하나)

- [ ] **Step 1: 구절을 바꾼다.** 표의 「지금」 은 그 파일에 한 번 있다 — 그 구절만 바꾸고 줄의 나머지는 그대로 둔다.

| # | 파일 | 지금 | 새 글 |
|---|---|---|---|
| 1 | `references/conducting-step-4.md` | 「사용자에게 묻고(걸음 2), 답 전에는」 | 「사용자에게 묻고(`<SD>/references/conducting-step-2.md`), 답 전에는」 |
| 2 | 같은 파일 | 「걸음 5 가 바탕을 바꾼 직후에 적는다」 | 「걸음 5(`<SD>/references/conducting-step-5.md`)가 바탕을 바꾼 직후에 적는다」 |
| 3 | `skills/epic-conductor/SKILL.md` | 「`conducting.md` 걸음 1 의 맞추기 순서대로」 | 「걸음 1 지시서(`conducting-step-1.md`)의 맞추기 순서대로」 |
| 4 | 같은 파일 | 「절차는 지휘 절차의 `## team 형식 로드맵` 절이다.」 | 「절차는 team 지시서(`conducting-team.md`)다.」 |
| 5 | `references/conducting-step-5.md` | 「1(받지 않음)이면 첫 어긋남 줄 하나를 그 담당자에게 돌려보낸다」 | 「1(받지 않음)이면 「새 실패가 남았다」 줄이 아닌 첫 어긋남 줄 하나를 그 담당자에게 돌려보낸다」 |
| 6 | 같은 파일 | 「리더가 리뷰어 원문에서 읽고 받는 에픽을 정한다.」 | 「리더가 리뷰어 원문에서 읽고 받는 에픽을 정한다. 정한 에픽은 PR 본문 `## 통합 리뷰 인계` 절의 받는 에픽 칸에 고쳐 적는다(형식이 team 이 아닐 때) — 담당자는 그 칸을 「리더가 정함」 으로 둔다.」 |
| 7 | 같은 파일 | 「없으면 `--via agent` 로 채운 같은 글로 하위 agent 로 보낸다.」 | 「없으면 `--via agent` 로 채운 같은 글로 하위 agent 로 보낸다 — 그때의 자리는 `<SD>/references/conducting-step-3.md` 의 「하위 agent 의 자리」 가운데 다른 길(리더 세션이 그 에픽 worktree 에 머문 채 격리 없이 보내기)이다.」 |
| 8 | `skills/epic-conductor/references/merge-prep.md` | 「`<SD>` 는 spec-distill 플러그인 폴더의 절대경로이고,」 | 「spec-distill 플러그인 폴더는 `<SD>` 이고,」 |
| 9 | `references/conductor-dispatch.md` | 「- 기본 등급: 계획 담당자는 최상(`top`), 구현 담당자는 센(`strong`)이다.」 | 「- 기본 등급: 계획 담당자는 최상(`top`), 구현 담당자는 센(`strong`), 머지 준비 담당자는 센(`strong`)이다.」 |
| 10 | 같은 파일 `## 마지막 보고` | 「그 대조에서 사라지는 실패는 경합으로 보고 알린다.」 | 「그 대조에 나오지 않은 실패는 이름을 알리고 까닭(경합 · 다른 범위 · 이름 바뀜)은 가리지 않는다.」 |

- [ ] **Step 2: 처음 모드 틀에 다시 판단 규칙을 더한다.** `skills/epic-conductor/references/merge-prep.md` 의 `## 맡는 일 — 처음` 펜스에서 「5. 끝으로 `superpowers:verification-before-completion` 을 거친 뒤 결과 파일을 쓴다.」 로 시작하는 줄 바로 뒤(펜스를 닫는 줄 앞)에 한 줄:

```
리더가 기본 브랜치가 움직였다는 어긋남 줄을 돌려보내면(아직 도는 동안) `git fetch origin` 뒤 `git merge origin/<기본 브랜치>` 로 합쳐 올리고 1 을 다시 돈다 — 충돌이 나면 풀지 않고 `git merge --abort` 로 되돌린 뒤 `## 막힘` 에 적고 멈춘다. 통합 리뷰(2)는 앞 PR 이 이 PR 의 통합 리뷰 뒤에 바뀌었거나 그 합치기에서 이 PR 이 고친 파일이 함께 바뀌었을 때만 다시 돈다 — 다시 돌면 리뷰어 원문은 새 번호 파일에 쓰고 그 지적으로 3 · 4 를 다시 한다. 다시 돌았든 아니든 그 판단과 이유를 결과 파일 `## 리더가 할 것` 과 PR 본문(형식이 team 이 아닐 때)에 한 줄로 적고, 5 대로 결과 파일을 다시 쓴다.
```

같은 틀 `## 맡는 일 — 처음` 1번의 끝 문장(구현 담당자가 본 실패 — 경합)은 건드리지 않는다.
- [ ] **Step 3: 이미 무는 테스트 둘을 따라 고친다.**
  - `tests/test_conductor_dispatch_reference.sh` 의 `for lit in '판정 전체' … '잠긴 스위트 대조' '경합으로 보고'; do` 에서 `'경합으로 보고'` 를 `'까닭(경합 · 다른 범위 · 이름 바뀜)은 가리지 않는다'` 로.
  - `tests/test_model_routing_docs.py` 의 `PRESENT` 에서 `"구현 담당자는 센",` 다음 줄에 `"머지 준비 담당자는 센",` 을 더하고, `test_wrong_tier_is_caught` 의 짝 목록에 `("머지 준비 담당자는 센", "머지 준비 담당자는 표준")` 을 더한다.
- [ ] **Step 4: 테스트를 돈다.** `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` · `python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py` · `python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py` · `bash plugins/spec-distill/tests/test_conducting_loop.sh` · `bash plugins/spec-distill/tests/test_conducting_reference.sh` · `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh` 와, 고친 다섯 파일을 이름으로 읽는 나머지 테스트(`git grep -l -e 'conducting-step-4' -e 'conducting-step-5' -e 'merge-prep.md' -e 'conductor-dispatch.md' -e 'epic-conductor/SKILL.md' -- 'plugins/*/tests/test_*' 'shared/tests/test_*'`). 기대: 전부 통과. Step 3 의 둘 밖에서 붉은 것은 고치지 않고 멈춰 보고한다.
- [ ] **Step 5: 커밋** — `git commit -m "docs(spec-distill): 지시서와 머지 준비 틀의 글 일곱 곳과 보내는 글의 한 문장을 고친다" -- plugins/spec-distill/references/conducting-step-4.md plugins/spec-distill/references/conducting-step-5.md plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/epic-conductor/references/merge-prep.md plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/tests/test_conductor_dispatch_reference.sh plugins/spec-distill/tests/test_model_routing_docs.py`

### Task 10: 설계문서의 편지 글자 · 받은 넘김 · 끝난 미룸 행 (AC39)

**Files:**
- Modify: `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`(레포 루트 기준 — 아래 자리만)

- [ ] **Step 1: 편지 글자 다섯 곳을 고친다.** 구절은 그 문서에 한 번씩 있다. `## 결정 기록` · `## 지휘 기록` 의 「편지」 는 기록이라 고치지 않는다.

| # | 자리 | 지금 | 새 글 |
|---|---|---|---|
| 1 | §1 의 읽는 때 표 — 상태 브랜치 절차 행 | 「온 글이 있을 때 · 글을 보낼 때 · 맞추기 명령이」 | 「맞추기 명령이」 |
| 2 | `## 상류 · 하류 연계` | 「그 로드맵은 상태 브랜치가 없어 편지가 닿지 않는다 — 」 | 「그 로드맵은 상태 브랜치가 없다 — 」 |
| 3 | 같은 절 | 「그 로드맵에 「지휘 절차서의 걸음 글이 걸음별 파일로 옮겨 갔다」 를 편지로 알린다.」 | 「「지휘 절차서의 걸음 글이 걸음별 파일로 옮겨 갔다」 를 그 로드맵의 리더 세션에 알린다.」 |
| 4 | `## 미룸` 표 — 품질 게이트 절차 파일 행 | 「가장 큰 글이 된다. 편지로 알린다 \|」 | 「가장 큰 글이 된다. 그 로드맵의 리더 세션에 알린다 \|」 |
| 5 | `## Handoff Context` | 「옆 로드맵에 보내는 편지와 머지 순서 맞추기도 리더가 한다」 | 「옆 로드맵의 리더 세션에 알리는 것과 머지 순서 맞추기도 리더가 한다」 |

- [ ] **Step 2: `## 받은 넘김` 표의 여섯 칸을 고친다** — 처분 칸 「| 미룸(E4) |」 여섯을 「| 미룸(E5) |」 로(같은 일의 `## 미룸` 표 행은 받는 곳이 E5 다).
- [ ] **Step 3: `## 미룸` 표에서 수리가 끝난 여덟 행을 지운다**(설계 고침 1 — 「구현이 끝나면 그 계획이 지운다」). 행은 첫 칸이 아래 글로 시작한다 — 그런 행이 하나씩 있다. 다른 절로 옮겨 적지 않는다. 그 수리를 하지 못하고 멈춘 행은 지우지 않고 보고에 적는다.

| 첫 칸의 머리 | 수리한 과제 |
|---|---|
| 「맨 번호 가리킴 — 걸음 4 의」 | 9 |
| 「설계문서에 남은 편지 글자 — 」 | 10 |
| 「`pr_confirm` 의 옮김 기록이 사전식 순서」 | 5(건너뛰었어도 지운다 — 그 스크립트가 기본 브랜치에서 지워져 닿지 않는다) |
| 「새 실패와 다른 어긋남(리뷰어 · PR 본문)이 함께일 때」 | 9 |
| 「도는 담당자가 「기본 브랜치 어긋남」 줄을 받았을 때」 | 9 |
| 「틀 안 `merge_prep.py` 9행 문장이」 | 9 |
| 「머지 준비 결과 대조가 소절 안 · 절 끝의」 | 6 |
| 「머지 준비 담당자의 기본 모델 등급이」 | 9 |

- [ ] **Step 4: 확인한다.** `grep -n -F '편지' <설계문서>` 의 남은 줄이 AC39 한 줄과 `## 결정 기록` · `## 지휘 기록` 의 줄뿐이다. `grep -c -F '| 미룸(E4) |'` 가 0. `## 미룸` 표의 행 수가 여덟 줄었다(`git diff --stat` 의 뺀 줄). 설계문서를 읽는 검사 `python3 plugins/spec-distill/scripts/check_bundle_coverage.py --plan <설계문서> docs/superpowers/plans/2026-12-19-leader-step-guides-plan4.md --acs "AC19 · AC30~AC34 · AC38 · AC39"` 의 종료 코드가 0.
- [ ] **Step 5: 커밋** — `git commit -m "docs(spec): E2 설계의 편지 글자와 받은 넘김 칸을 지금에 맞추고 끝난 미룸 행을 지운다" -- docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`

### Task 11: 판 · CHANGELOG · README · 마지막 세기 (AC34 · AC30)

**Files:**
- Modify: `.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md`(spec-distill) · `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md`(레포 루트 기준)

- [ ] **Step 1: 기본 브랜치를 한 번 더 합친다.** `git fetch origin` 뒤 `git merge origin/<기본 브랜치>`. 그 사이 머지된 글이 옛 낱말을 들여왔으면 Task 3 Step 1 의 명령을 다시 돌리고(Step 2 · Step 3 의 확인 · Step 4 의 해시 · Step 5 의 테스트도) 따로 커밋한다 — 무엇이 들어왔는지 보고에 적는다.
- [ ] **Step 2: 판을 올린다** — `## 판 올림` 표대로. `git show origin/HEAD:plugins/spec-distill/.claude-plugin/plugin.json` 과 `git show origin/HEAD:plugins/quality-gates/.claude-plugin/plugin.json` 의 판에서 spec-distill 은 minor, quality-gates 는 patch 를 올린다. 올린 뒤 `git diff origin/HEAD -- 'plugins/*/.claude-plugin/plugin.json'` 로 기본 브랜치 쪽 판과 직접 견준다 — 두 판이 기본 브랜치의 판보다 올라가 있어야 한다(같은 번호로 올린 다른 PR 이 먼저 머지되면 충돌 없이 합쳐진다). project-init 은 올리지 않는다. `python3 plugins/spec-distill/scripts/check_deps.py measure` 가 판 칸을 바꾸면 그대로 둔다.
- [ ] **Step 3: CHANGELOG · README.** 새 항목에는 옛 낱말을 쓰지 않는다.
  - spec-distill CHANGELOG 새 판 항목 — Changed: 로드맵을 이끄는 세션을 가리키는 낱말을 skill · reference · agent 정의 · 틀 · 스크립트 출력에서 「리더」 · 「리더 세션」 으로 통일했다(호출 이름 · 파일 이름 · `## 지휘 기록` 절 이름은 그대로) · spec 리뷰의 선택지 이름이 「승인 — 이어서 리더」 다 · 옮김 표시가 「리더가 만든 질문」 · 「리더 의견:」 이다(앞서 쓴 옮김 기록의 표시는 고치지 않는다) · STATUS 의 계산 줄을 「리더 세션」 으로 쓰고 앞 낱말로 쓰인 줄도 읽는다 — 이 판보다 앞선 판의 세션은 새 줄을 읽지 못해 STATUS 를 새로 쓰고, 다른 로드맵의 현황에는 읽지 못한 로드맵으로 나온다 · 이미 깐 레포의 리더 역할 문서(`<로드맵 폴더>/leader/CLAUDE.md`)에는 「리더는 로드맵을 이끄는 세션이다 — …」 줄을 손으로 더한다. Fixed: 옮김 기록의 번호 차례(Task 5 를 했을 때만) · 결과 대조 거절 줄의 안내 · 주인 모를 worktree 목록의 스위트 대조 사본 · 지시서와 머지 준비 틀의 글(Task 9 의 열 곳).
  - quality-gates CHANGELOG 새 판 항목 — Changed: 문서 · 주석과 함께 싣는 공유 스크립트의 낱말을 「리더」 로 맞췄다. 동작은 같다.
  - README: 낱말은 Task 3 에서 바뀌었다. `git grep -n -e orphans -e pr_confirm -e 'merge_prep.py check' -- plugins/spec-distill/README.md` 의 줄이 Task 5 ~ 7 의 새 동작과 어긋나면 그 줄만 맞춘다.
- [ ] **Step 4: 마지막으로 센다(AC30).** Task 1 Step 2 의 명령에서 `-c` 를 `-n` 으로 바꿔 돌린다 — 나오는 줄이 `plugins/spec-distill/tests/test_conductor_status.py` 의 `old, new = …` 한 줄뿐이다. 두 CHANGELOG 의 새 항목에 옛 낱말이 없는지 `git diff origin/HEAD -- '*CHANGELOG.md' | grep '^+' | grep -c -F -e 지휘자 -e '지휘 세션'` 가 0.
- [ ] **Step 5: 통과를 본다** — `bash shared/tests/test_version_bump_merge.sh`(이 브랜치가 두 플러그인의 판을 올려 판정식 (2) 에서 갈린다 — 통과) · CHANGELOG 를 읽는 락(`git grep -l CHANGELOG -- 'shared/tests/test_*' 'plugins/*/tests/test_*'` 로 고른 것).
- [ ] **Step 6: 커밋** — `git commit -m "chore(release): 낱말과 수리 열넷의 판 올림과 기록" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md plugins/spec-distill/dependencies.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md`(바뀌지 않은 경로는 뺀다)

## 마지막 전체 리뷰에 싣는 것

- 치환 커밋(Task 3)이 치환만 했는가 — Task 3 Step 2 의 네 명령을 그 커밋에 다시 돌린다(`git diff -U0 <커밋>~1 <커밋>`). 치환이 아닌 줄은 `tests/test_roadmap_write.sh` 의 해시 단언(뺀 줄 하나 · 더한 줄 하나)과 그 위 주석 한 줄, `tests/test_walk_docs.py` 의 기준 글에 치환을 얹는 줄과 그 위 주석 한 줄뿐이어야 한다.
- 식별자 · 파일 이름 · `## 지휘 기록` 절 이름이 그대로인가(AC31) — `git diff --name-status <갈라진 자리>..HEAD` 에 이름이 바뀐 파일이 없고, 치환 커밋 앞뒤로 「지휘 기록」 · 「지휘 순환」 · 「지휘 절차」 가 든 줄의 수가 같다(`git grep -c -F` 를 두 커밋에서 견준다).
- 끝에서 끝: 옛 낱말로 쓰인 STATUS 가 있는 상태 브랜치에서 `conductor_status.py sync` 가 읽고 새 낱말로 다시 쓰는가(Task 2 의 테스트가 무는 것은 읽기다 — 쓰기의 낱말은 같은 파일의 계산 줄을 박은 단언이 문다).
- 이 계획이 손대지 않기로 한 것이 그대로인가 — `merge-prep.md` 의 경합 문장 · `agents/relay-checker.md` 에 더한 문장 없음 · 기록 문서(`docs/removed-tests.md` · `docs/qg-intent-answers/` · `docs/superpowers/` 의 기록).
- 계획이 글자로 실은 테스트 코드(Task 2 · 5 · 6 · 7 · 8)는 계획이 시킨 것이다 — 그 코드도 다른 코드와 같은 눈으로 본다.
