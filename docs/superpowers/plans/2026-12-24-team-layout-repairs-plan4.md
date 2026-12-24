# 새 형식 켜기 전 수리 — 계획 4 글 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 리더 · 담당자 · 리뷰어가 읽는 글을 지금 코드에 맞추고, 그 글이 기대는 작은 동작 셋(꼴이 틀린 결과 파일 줄은 알리기만 · 읽지 못한 중간 커밋을 되돌림으로 세지 않기 · 과제 파일을 정답 출처로 삼는 리뷰)을 고친다 — 설계 §4.

**Architecture:** 결과 파일의 두 줄은 `team_files.parse_result` 가 읽고 `job_results.read_notes` 가 알린다 — `problems` 를 거치지 않는 새 목록 하나면 결과 대조 · `job sync` · 시작 묶음이 함께 풀린다. 되돌림 알림은 `job_guard._own_record` 의 알림 순회만 바꾼다(판정은 그 앞에서 끝난다). 리뷰어의 정답 출처는 지금처럼 프로필이 정한다 — 모드 하나를 더하고 진입 스크립트의 「못 읽는다」 알림을 걷는다. 나머지는 글과 그 글을 무는 테스트다.

**Tech Stack:** Python 3 · bash 3.2 셸 테스트(`shared/tests/assert.sh`) · Markdown.

**Spec:** `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` — §4 · §행 대조에서 계획 4 가 받은 조각 · `## 미룸` 에서 「계획 4 가 닫는다」 인 행 · AC30 – AC35 · AC44 – AC48 · AC36 · AC37.

## Global Constraints

- `SD` = `plugins/spec-distill`. 경로는 레포 뿌리 기준이다.
- 범위는 a1 · a2 · b19 · c2b · c2e · c7c · a12.8 – a12.14 와 미룸 표의 계획 4 행이다. c3a 는 하지 않는다(§5). 「고치지 않고 적어 둔다」 인 미룸 행은 건드리지 않는다.
- 설계 §4 가 「」 나 역따옴표로 실은 문장은 글자 그대로 쓴다. 이 계획이 새로 쓴 문장은 「새로 쓴 문장」 표에 글자까지 있다 — 다르게 쓸 까닭이 생기면 멈춰 리더에게 돌려보낸다.
- 모델이 사용자에게 말하는 방식을 정하는 글과 그 글자를 무는 테스트를 새로 더하지 않는다. PR #506 이 걷은 문장을 되살리지 않는다.
- 스크립트 출력에는 확인한 사실만 담는다. 판정과 종료 코드는 AC44 가 정한 것(꼴이 틀린 두 줄은 거절이 아니다) 말고는 바뀌지 않는다.
- 옛 세 틀(`conductor-dispatch.md` 의 `### 계획 agent` · `### 구현 agent` · `### 이어 부르기` 펜스)과 옛 넘김 줄(`epic-handoff.md` 의 team 아닌 줄)은 한 글자도 바꾸지 않는다.
- 기존 단언이 붉어지면 「뒤집힐 것」 표와 견준다. 표에 없으면 고치지 않고 멈춰 리더에게 돌려보낸다. 테스트를 지우거나 합치지 않는다.
- 전체 스위트는 과제마다 돌리지 않는다 — 과제의 좁은 테스트만 돈다. 전체는 머지 전 리더의 대조가 한 번 돈다. 하위 agent 에게 보내는 글에도 이 줄을 싣는다.
- 파이썬 테스트는 `python3 <파일>`, 셸 테스트는 `bash <파일>`. `LC_ALL` 을 붙이지 않는다. 테스트 파일이 도는 동안 그 파일을 고치지 않는다. `SD/tests/test_job_results.sh` 는 8분쯤 걸린다 — 배경으로 돌린다.
- 한글 옆 셸 변수는 `${v}`. 새 테스트 파일은 만들지 않는다.
- 커밋: Conventional Commits · 설명은 한국어 · pathspec 으로. `git stash` · `git add -A` 없음. 문서 · 커밋에 이 기계의 절대경로를 싣지 않는다.
- 판: spec-distill minor. 번호는 머지할 때 기본 브랜치 판 위의 다음 번호다(Task 8).

## Review Focus

1. 「없음」 으로 시작하는 진짜 테스트 이름(`본 실패: 없음 처리 시험`) — 이름으로 읽혀야 한다. Task 2.
2. 머리를 깨뜨린 그 커밋이 결정 기록도 고쳤다가 뒤에 되돌린 브랜치 — 알림이 엉뚱한 커밋을 대지 않아야 한다. Task 3(`u-blur`).
3. 「끝」 줄 뒤에 온 이름 없는 `본 실패:` — 알림으로 풀리지 않고 지금처럼 거절이어야 한다. Task 2(`unread-late`).
4. 번호 파일이 없는 단순 작업의 설계 리뷰 — 진입이 그대로 지나가고 프로필이 없는 파일을 정답이라 하지 않아야 한다. Task 4.
5. 레포 규칙이 쌓인 `HANDBOOK.md` — 규칙 줄이 늘어도 머리말 락이 지나가야 한다. Task 6.

## 계획이 정한 것

- **정답 출처를 리뷰어에게 싣는 길(물음 1).** 지금 리뷰어에게 정답 출처를 싣는 칸은 어느 모드에도 없다 — 프로필이 말하는 대로 리뷰어가 파일을 연다. 과제 파일 모드도 같은 길로 간다: 프로필의 네 자리(`ground_truth` · 층 1 첫 문장 · 판정 관계 줄 · 사용자 원문 대조)가 셋을 말하고, 진입 스크립트에서는 알림만 걷는다.
- **섞인 이력의 알림(물음 2).** 읽지 못한 커밋 바로 뒤에서 판정이 달라졌으면 어느 커밋이 바꿨는지 모른다 — 커밋을 대지 않는 있는 알림(`RECORD_UNPLACED`)을 쓰고 괄호의 까닭만 가른다. 합친 자리가 여럿인 이력의 알림 글자는 그대로다.
- **읽지 못한 판과 없는 판.** 과제 파일이 없다고 확인된 커밋(지움)은 지금처럼 기록이 빈 판으로 센다 — `f-gone` 행이 문다.
- **a12.8a 가 말하는 두 줄.** 조사 보고의 해석을 따라 worker 의 「설계의 글자 · 수용 기준 …」 과 leader 의 「혼자 정해 둔 것은 …」 로 본다.
- **형식 정본 §8 의 「닿는 길은 … 하나다」.** c2b 로 거짓이 되므로 함께 고친다. 설계에는 글자가 없다.
- **README 두 문장 · R2 설계문서 두 줄**은 사람만 읽는 글이라 테스트를 두지 않는다 — 근거는 커밋이다.

## 다시 확인 결과 (2026-12-24, 기본 브랜치 1f26c55e0 위)

- 조각 모두 그대로 유효하다. 「할 것 없음」 은 없다. 줄 번호가 아니라 구절로 찾았고, 구절마다 그 파일에 정확히 한 번 있다.
- 자리가 바뀐 것: 지휘 지시서의 team 절은 `references/conducting-team.md` 로 옮겨져 있다(설계가 이미 적었다).
- 앞단 로드맵 브랜치는 `epic-handoff.md` 를 더는 고치지 않는다. 열린 PR #507 이 같은 파일의 옛 줄과 `test_epic_handoff.sh` 치환 표 끝을 고친다 — 그래서 새 행은 표 가운데에 넣는다.
- 설계의 「뒤집히는 테스트」 목록에 없는 것 하나: `tests/test_conducting_reference.sh` 가 종료 코드 6 예시의 글자를 문다(AC46).
- 고칠 문서에 줄 수 · 바이트 상한 테스트가 없다.
- 레포 밖 사본에 아래 고침을 모두 넣고, 고친 파일을 읽는 테스트 파일 105개를 돌렸다 — 붉어진 것은 「뒤집힐 것」 의 일곱 파일뿐이었다(그때의 사본에는 Task 3 의 `PAST_UNREAD` 갈래와 프로필의 사용자 원문 자리가 아직 없었다 — 그 둘은 뒤에 넣고 닿는 테스트만 다시 돌렸다).
- 아래 테스트 diff 는 사본에서 실제로 돌렸다 — 고친 사본에서 통과하고, 스크립트와 글을 고치지 않은 사본에서 「RED」 에 적은 행이 붉었다.

## 새로 쓴 문장

| 자리 | 글자 |
|---|---|
| `epic-handoff.md` team 줄 | 그 줄들을 그 과제의 결과 파일(results/)에 적는다 |
| `spec-review/SKILL.md` 세 자리 | `<epic bundle, context brief, or job file (INTENT.md)>` · `<에픽 묶음\|context brief\|과제 파일>` (둘) |
| `design-doc.md` `ground_truth` | `job` 이면 과제 파일 모드(그 파일의 네 칸 · 같은 폴더의 `sources.md` 번호 항목 · 지시 원문의 범위 줄이 가리키는 원자료 줄 — 원자료는 머리 `roadmap` 이 가리키는 파일이 있는 폴더의 `intent/original.md`. 단순 작업(`kind: task`)이면 `sources.md` 와 범위 줄이 없고 지시 원문 칸이 받은 말 그대로다) |
| 〃 층 1 첫 문장 | `job` 이면 과제 파일(네 칸 — 목표 · 지시 원문 · 하지 않을 것 · 결정 기록)과 같은 폴더의 `sources.md` 번호 항목, 지시 원문의 범위 줄이 가리키는 원자료(머리 `roadmap` 이 가리키는 파일이 있는 폴더의 `intent/original.md`) 줄이고, 단순 작업(`kind: task`)이면 `sources.md` 와 범위 줄이 없고 지시 원문 칸이 받은 말 그대로다 |
| 〃 판정 관계 줄 | 과제 파일 모드면 `## 목표` 칸 |
| 〃 사용자 원문 대조 | (과제 파일 모드의 사용자 원문은 에픽이면 `## 지시 원문` 칸의 범위 줄이 가리키는 원자료 줄이고, 단순 작업이면 `## 지시 원문` 칸이다) · `S<N>` 뒤에 (과제 파일 모드면 그 줄) |
| 〃 첫 칸 읽는 법 문단 바로 뒤 한 줄 | 과제 파일 모드의 원자료(`intent/original.md`)도 같다 — `질문 전체` 구간에서는 「당신이 답한 것」 줄과 「사용자가 적은 말」 칸만 사용자의 말이고, `사용자 원문` 구간의 첫 칸은 위 읽는 법을 따른다. |
| `conductor-dispatch.md` 구현 걸음 줄 | 과제 리뷰 agent 와 마지막 전체 리뷰 agent 에게 보내는 글에 레포 맨 위 REVIEW.md(검수 기준)의 내용을 싣는다 — 그 파일이 없으면 싣지 않는다. |
| 〃 `### 리더 쪽` | team 형식이면 그렇게 고친 설계의 본문(기록 절 밖)이나 계획의 승인 줄은 낡은 것이 된다 — 리더 세션에서 다시 승인받는다. |
| 〃 team 절 머리글 끝 | 멈춘 담당자를 이어 부를 때는 위 `### 이어 부르기` 를 쓰고, 그때도 `## 마지막 보고` 절을 붙이지 않는다. |
| `conducting-team.md` 작업 방식 | 걸음 보기는 다음 걸음의 칸만 내므로 구현 걸음의 작업 방식 칸은 걸음표 파일(`walk_table.py check` 가 그 출처를 낸다)에서 읽고, 실행 방식은 그 칸으로 답한다. |
| 〃 사람 줄이 될 질문 | 1 이어도 사유가 이미 머지됨이거나 브랜치 칸에 브랜치가 없음이면 다시 돌려도 풀리지 않으니, 묻지 않고 그 사유를 보인다. |
| 〃 | 다시 시도 질문의 관문 이름은 `다시 시도 plan <n> 시도 <k>` 이고, 설계 없는 흐름이면 `다시 시도 구현 시도 <k>` 다. |
| 〃 | 사람 줄은 이 `record --human` 으로만 생긴다(`human_gate: 끔` 인 동안은 형식 정본 §10 의 「꺼진 대조」 글머리대로 옛 인자도 열린다). |
| 〃 관문이 정당한 길을 막으면 | 형식 정본(`team-files.md`) §10 의 「꺼진 대조」 글머리를 따른다 |
| `team-files.md` §5 두 줄 설명 | 이름이 비면 읽지 않고 결과 대조가 `알림:` 줄로 알리기만 한다. · 둘 가운데 하나가 비면 읽지 않고 결과 대조가 `알림:` 줄로 알리기만 한다. 두 줄 모두 값이 `없음` 뿐이면 그 줄이 없는 것과 같다. 「끝」 줄 뒤에 온 두 줄은 꼴이나 값과 상관없이 거절된다. |
| 〃 §8 | **닿는 길은 둘이다.** 리더가 시작 묶음으로 띄우는 검수는 묶음이 이 파일의 내용을 싣는다. 구현 중 리뷰(구현 담당자가 스스로 띄운다)에는 보내는 글(`conductor-dispatch.md` 의 team 형식 틀)대로 구현 담당자가 싣는다. quality-gates 에는 이 두 길로 닿지 않는다. |
| `README.md` 원칙 제목 | 흐름을 고정하지 않는다(사람이 정하는 자리는 건너뛰지 못한다) |
| `README.md` `team_layout.py check` | 출처 커밋이 지금 HEAD 의 이력에는 있고 기준의 이력에는 없으면 지금 HEAD 의 그 파일에도 같은 줄이 있어야 받습니다. |
| `job_guard.py` 알림의 까닭 | 과제 파일을 읽지 못한 커밋을 지났다 |

## 뒤집힐 것

| 테스트 파일과 단언 | 조각 | 옛 → 새 | Task |
|---|---|---|---|
| `test_team_results.py` `test_seen_failures_and_prepared_answers` — 빈 `본 실패:` · 꼴 틀린 `미리 받은 답:` | AC44 | `problems` 에 있음 → `unread` 에 있고 `problems` 는 빔 | 2 |
| `test_start_bundle.sh` 「c7a: 쓸 것 아래 기계 줄 머리 줄」 | AC45 | 옛 줄 → 설계의 글자가 더해진 줄 | 2 |
| `test_team_review_entry.sh` 「AC16: 알림 한 줄」 | c2e | 1건 → 「정답으로 읽지 못한다」 부재 | 4 |
| 〃 「빠진 번호: 질문 줄이 있어도 …」 | c2e | 알림 → 질문 줄 | 4 |
| 〃 「AC16: 경고 수 바로 앞 줄이 알림 전체」 · 「단순 작업: 알림 한 줄」 | c2e | 알림 있음 → 알림 없음 | 4 |
| `test_epic_handoff.sh` 「AC17: team 넘김 줄 전체가 …」 | a1 | 치환 표에 한 행 | 5 |
| `test_team_write.sh` 「AC1 넣었다 지운 기록: 할 일」 · 「AC41 … 사유가 확인한 것만 말한다」 | AC48 | 「먼저 머지한다」 → 「먼저 머지 커밋으로 머지한다」 | 6 |
| `test_team_docs.py` `test_receipt_compare_rule_is_one_bullet` | a12.13c | 「본문과 판」 → §2 의 「본문과 판」 글머리 | 6 |
| `test_conducting_reference.sh` 「머지 준비 틀(rc 6): 사용자 답은 …」 | AC46 | 예시에 `{{구현 결과 인자}}` | 7 |

느슨해지지 않고 좁아지는 것: `test_team_files.py` 의 「계획 걸음」 부재 → 그 줄 전체의 부재(a12.8b) · `test_walk_docs.py` 의 걸음표 낱말 → 그 절 안(a12.13a. `H.LATER_ANSWER` · `H.NOT_TOUCHED` 는 §2 에 살아 §2 에서 본다).

## 과제 사이

파일 무리로 갈랐다. **서로 파일이 닿지 않는 것:** 4 · 5 · 6 · 7, 그리고 2 – 3 묶음. **차례가 있는 것:** 2 → 3(`test_job_results.sh`), 2 → 6(`team-files.md` 본보기가 Task 2 의 `WRITE_RULE_LINE` 과 같은지 본다), 1 은 맨 앞, 8 은 맨 뒤.

---

### Task 1: 가벼운 다시 확인

**Files:** 고치는 것 없음

- [ ] **Step 1:** `git fetch origin` 뒤 `git log --oneline HEAD..origin/main -- plugins/spec-distill docs/superpowers/roadmaps/worker docs/superpowers/roadmaps/HANDBOOK.md` 를 본다. 비어 있으면 아래 과제로 간다. 커밋이 있으면 Task 2 – 7 의 옛 구절이 `origin/main` 에서도 파일마다 한 번 있는지 `git show origin/main:<파일> | grep -cF '<옛 구절>'` 로 본다 — 없으면 고친 커밋을 적고 「할 것 없음」, 뜻이 갈리면 멈춰 리더에게 묻는다.
- [ ] **Step 2:** `gh pr list --state open --json number,headRefName,files` 로 Task 2 – 7 의 파일을 고치는 열린 PR 을 결과 파일에 적는다(2026-12-24 에는 #495 · #507 · #509 · #515 — 겹침은 판 파일 · `README.md` · `epic-handoff.md` 와 그 테스트 · `test_team_docs.py`).

### Task 2: 꼴이 틀린 두 줄은 알리기만 한다 (AC44 · AC45 의 묶음 줄)

**Files:**
- Modify: `SD/scripts/team_files.py`(`Result` · `parse_result`) · `SD/scripts/job_results.py`(`read_notes`) · `SD/scripts/start_bundle.py`(`WRITE_RULE_LINE`)
- Test: `SD/tests/test_team_results.py` · `test_job_results.sh` · `test_team_sync.sh` · `test_start_bundle.sh` · `test_merge_check.sh`

**Interfaces:**
- Produces: `team_files.Result.unread: list[str]`(알림 글 — `알림: ` 없이) · `team_files.NOTHING = "없음"` · `team_files.SEEN_UNREAD: str` · `team_files.ANSWER_UNREAD: str`(`%s` 하나 — 그 줄) · `start_bundle.WRITE_RULE_LINE`(새 글자, Task 6 이 견준다)

- [ ] **Step 1: 테스트를 고친다** — 이 diff 그대로(`git apply --unidiff-zero`)

```diff
--- a/plugins/spec-distill/tests/test_team_results.py
+++ b/plugins/spec-distill/tests/test_team_results.py
@@ -155,2 +155,10 @@
-        for body, word in (("본 실패: \n", "본 실패"), ("미리 받은 답: 자리만\n", "미리 받은 답"), ("미리 받은 답:  — 답\n", "미리 받은 답")):
-            self.assertTrue(any(word in p for p in F.parse_result(result(body)).problems), body)
+        for line, note in (("본 실패: ", F.SEEN_UNREAD), ("미리 받은 답: 자리만", F.ANSWER_UNREAD % "미리 받은 답: 자리만"),
+                           ("미리 받은 답:  — 답", F.ANSWER_UNREAD % "미리 받은 답:  — 답")):   # AC44 — 거절 사유가 아니라 알림이다
+            r = F.parse_result(result(line + "\n끝 — " + H + "\n"))
+            self.assertEqual((r.problems, r.seen, r.answers, r.unread), ([], [], [], [note]), line)
+            late = F.parse_result(result("끝 — " + H + "\n" + line + "\n"))   # 「끝」 뒤는 지금처럼 거절 사유다
+            self.assertTrue(any("줄 뒤에 기계 줄이 있다" in p for p in late.problems), (line, late.problems))
+        none = F.parse_result(result("본 실패: 없음\n미리 받은 답: 없음\n"))   # 없는 줄과 같다
+        self.assertEqual((none.problems, none.seen, none.answers, none.unread), ([], [], [], []))
+        named = F.parse_result(result("본 실패: 없음 처리 시험\n"))   # 양성 짝 — 「없음」 으로 시작하는 이름은 이름이다
+        self.assertEqual(named.seen, ["없음 처리 시험"])
--- a/plugins/spec-distill/tests/test_job_results.sh
+++ b/plugins/spec-distill/tests/test_job_results.sh
@@ -79,0 +80,6 @@
+elif kind == "unread":
+    t = t.replace("끝 — ", "본 실패:\n미리 받은 답: 자리만 적음\n끝 — ")
+elif kind == "nothing":
+    t = t.replace("끝 — ", "본 실패: 없음\n미리 받은 답: 없음\n끝 — ")
+elif kind == "unread-late":
+    t = t.rstrip("\n") + "\n본 실패:\n"
@@ -200,0 +207,12 @@
+same() { grep -v -e '^브랜치: ' -e '^아직 안 올라옴 — ' "$1"; }   # 어느 브랜치를 읽었나를 뺀 출력
+same "$T/out.txt" > "$T/plain.txt"
+# 꼴이 틀린 두 줄은 알리기만 하고 「없음」 은 없는 줄과 같다(AC44) — 견줌은 그 줄이 없는 결과 파일의 출력이다
+variant "$GOOD" unread mutate "$W/$R1" unread && variant "$GOOD" nothing mutate "$W/$R1" nothing && variant "$GOOD" unread-late mutate "$W/$R1" unread-late \
+  || no "변이 브랜치 unread · nothing · unread-late 를 만들지 못했다"
+assert_eq "$(jr v/unread implement-plan-1-1.md)" "0" "AC44: 이름 없는 본 실패 · 꼴 틀린 미리 받은 답 — rc 0"
+assert_eq "$(same "$T/out.txt" | grep -v -e '^알림: 「본 실패」 줄에' -e '^알림: 「미리 받은 답」 줄의')" "$(cat "$T/plain.txt")" "AC44: 두 알림 줄 말고는 그 줄이 없을 때와 출력이 같다"
+assert_eq "$(grep -cxF '알림: 「본 실패」 줄에 이름이 없어 읽지 않았다' "$T/out.txt")" "1" "AC44: 본 실패 알림"
+assert_eq "$(grep -cxF '알림: 「미리 받은 답」 줄의 꼴이 달라 읽지 않았다(`미리 받은 답: <자리> — <답>`): 미리 받은 답: 자리만 적음' "$T/out.txt")" "1" "AC44: 미리 받은 답 알림이 그 줄을 보인다"
+assert_eq "$(jr v/nothing implement-plan-1-1.md)" "0" "AC44: 「없음」 두 줄 — rc 0"
+assert_eq "$(same "$T/out.txt")" "$(cat "$T/plain.txt")" "AC44: 「없음」 두 줄 — 출력이 그 줄이 없을 때와 같다"
+reject unread-late "줄 뒤에 기계 줄이 있다" "AC44: 「끝」 줄 뒤의 이름 없는 본 실패"
--- a/plugins/spec-distill/tests/test_team_sync.sh
+++ b/plugins/spec-distill/tests/test_team_sync.sh
@@ -87,0 +88,6 @@
+# ── 꼴이 틀린 두 줄이 있어도 맞춘다(AC44) ─────────────────────────────────────────────
+F26="$RES/implement-plan-1-26.md"
+assert_eq "$(sync E1 implement-plan-1-26.md --role worker --bundle-at "$B" --job-at "$J0")" "0" "AC44: 맞출 파일을 만든다"
+printf '본 실패:\n미리 받은 답: 자리만\n' >> "$F26"
+assert_eq "$(sync E1 implement-plan-1-26.md --end "$J")" "0" "AC44: 꼴이 틀린 두 줄이 있는 파일도 끝낸다"
+assert_eq "$(rattr "$F26" end):$(grep -cx -e '본 실패:' -e '미리 받은 답: 자리만' "$F26")" "$J:2" "AC44: 끝 줄이 붙고 두 줄은 그대로다"
--- a/plugins/spec-distill/tests/test_start_bundle.sh
+++ b/plugins/spec-distill/tests/test_start_bundle.sh
@@ -156 +156 @@
-assert_eq "$(line 7)" "쓸 때: 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않는다(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) · 글은 「끝」 줄 앞에 쓴다" "c7a: 쓸 것 아래 기계 줄 머리 줄"
+assert_eq "$(line 7)" "쓸 때: 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않는다(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) · 글은 「끝」 줄 앞에 쓴다 · \`본 실패:\` · \`미리 받은 답:\` 은 줄 맨 앞에서 시작하고, 없으면 쓰지 않는다" "c7a: 쓸 것 아래 기계 줄 머리 줄"
@@ -293,0 +294,3 @@
+attempt put "$E1/results/implement-plan-1-2.md" "$(head_of 2 "$B"; printf '본 실패:\n미리 받은 답: 자리만\n')"
+job --job E1 --stage implement --plan 1 > /dev/null
+assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-2.md" "AC44: 꼴이 틀린 본 실패 · 미리 받은 답 줄이 있는 끝나지 않은 시도는 잇는다"
--- a/plugins/spec-distill/tests/test_merge_check.sh
+++ b/plugins/spec-distill/tests/test_merge_check.sh
@@ -79 +79 @@
-  resfile jobs/J1/results/implement-2.md "글뿐"
+  resfile jobs/J1/results/implement-2.md "본 실패: 없음" "글뿐"
@@ -92 +92 @@
-  assert_eq "$rc $(printf '%s\n' "$out" | grep -c '^- 알림: 담당자가 결과 파일에 적은 실패')" "$plain_rc 0" "본 실패: 적은 실패가 없으면 알림 줄이 없다"
+  assert_eq "$rc $(printf '%s\n' "$out" | grep -c '^- 알림: 담당자가 결과 파일에 적은 실패')" "$plain_rc 0" "본 실패: 적은 실패가 없거나 「없음」 이면 알림 줄이 없다"
```

- [ ] **Step 2: RED** — `python3 SD/tests/test_team_results.py` 는 `test_seen_failures_and_prepared_answers` 하나, `test_team_sync.sh` 는 AC44 두 행, `test_start_bundle.sh` 는 c7a · AC44 두 행, `test_merge_check.sh` 는 「본 실패: 적은 실패가 없거나 …」 한 행이 붉다. `test_job_results.sh` 는 `reject unread-late` 줄까지만 잘라(`head -n <그 줄>` + `finish`, 같은 폴더의 임시 파일로 — 돌린 뒤 지운다) 돌리면 AC44 여섯 행이 붉다.
- [ ] **Step 3: 구현**
  - `SEEN_UNREAD = "「본 실패」 줄에 이름이 없어 읽지 않았다"` · ``ANSWER_UNREAD = "「미리 받은 답」 줄의 꼴이 달라 읽지 않았다(`미리 받은 답: <자리> — <답>`): %s"``
  - `parse_result`: `본 실패:` 값이 비면 `unread` 에 `SEEN_UNREAD`, `NOTHING` 이면 아무것도, 그 밖은 `seen`. `미리 받은 답:` 은 꼴이 맞으면 `answers`, 값이 `NOTHING` 이면 아무것도, 그 밖은 `unread` 에 `ANSWER_UNREAD % line`. 「끝」 뒤를 거절하는 앞쪽 검사는 그대로 둔다.
  - `read_notes`: 돌려주는 목록 끝에 `r.unread` 를 붙인다. docstring 에 그 둘을 적는다.
  - `WRITE_RULE_LINE` 끝에 `` · `본 실패:` · `미리 받은 답:` 은 줄 맨 앞에서 시작하고, 없으면 쓰지 않는다`` 를 붙인다.
- [ ] **Step 4: GREEN** — 위 다섯 파일. `test_job_results.sh` 전체는 Task 3 끝에 한 번 돈다(여기서는 자른 것).
- [ ] **Step 5: 커밋** — `fix(spec-distill): 꼴이 틀린 본 실패 · 미리 받은 답 줄은 거절하지 않고 알린다`

### Task 3: 읽지 못한 중간 커밋을 되돌림으로 세지 않는다 (AC47)

**Files:**
- Modify: `SD/scripts/job_guard.py`(`RECORD_UNPLACED` · `_own_record`)
- Test: `SD/tests/test_job_results.sh`

**Interfaces:**
- Consumes: `_Versions.at(rev)` · `_Versions.lacks(rev)`(없다고 확인된 판만 참)
- Produces: `job_guard.RECORD_UNPLACED`(`%s` 둘 — 경로 · 까닭) · `PAST_MANY` · `PAST_UNREAD`

- [ ] **Step 1: 테스트를 더한다**

```diff
--- a/plugins/spec-distill/tests/test_job_results.sh
+++ b/plugins/spec-distill/tests/test_job_results.sh
@@ -1154,0 +1173,18 @@
+# 다른 칸의 머리가 깨져 과제 파일을 읽지 못한 중간 커밋 — 결정 기록이 빈 판으로 세지 않는다(AC47). 결정 기록을 실제로 고쳤다 되돌린 것은 지금처럼 그 커밋을 댄다
+crack() { swap "$I1" "## 하지 않을 것" "## 하지 않을 것들"; }; mend() { swap "$I1" "## 하지 않을 것들" "## 하지 않을 것"; }
+splits() { (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import job_guard as G, roadmap_status as rs
+v = G._Versions(rs.Git(sys.argv[2]), sys.argv[4]); print("읽음" if v.at(sys.argv[3]) else "못 읽음")' "$S" "$W" "$1" "$I1"); }
+record_note() { grep -F "의 결정 기록 앞 줄을 " "$T/gd.txt"; }
+nb u-head "$P0" && crack && nc "다른 칸 머리를 깨뜨림" && HX="$(g rev-parse HEAD)" && put docs/u.txt "다른 일" && nc "무관한 커밋" && mend && nc "머리를 되돌림" || no "변이 브랜치 n-u-head 를 만들지 못했다"
+assert_eq "$(splits "$HX")$(splits v/n-u-head)" "못 읽음읽음" "픽스처: u-head — 가운데 커밋의 과제 파일은 칸으로 갈리지 않고 끝 판은 갈린다"
+took u-head "다른 칸의 머리를 깨뜨렸다 되돌림"
+assert_eq "$(record_note)" "" "AC47: 다른 칸의 머리를 깨뜨렸다 되돌림 — 결정 기록의 되돌림 알림이 없다"
+nb u-both v/n-u-head && rset "$FA 고침" "$FB" && nc "고침" && FX="$(g rev-parse HEAD)" && rset "$FA" "$FB" && nc "되돌림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-both 를 만들지 못했다"
+took u-both "머리를 깨뜨렸다 되돌린 뒤 갈라진 자리 줄을 고쳤다 되돌림"
+assert_contains "$(record_note)" "결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8})" "AC47: 같은 이력에서 결정 줄을 실제로 고쳤다 되돌림 — 고친 커밋과 되돌린 커밋을 댄다"
+nb u-stay "$P0" && crack && nc "머리를 깨뜨림" && mend && rset "$FA 고침" "$FB" && nc "머리를 되돌리며 고침" || no "변이 브랜치 n-u-stay 를 만들지 못했다"
+refused u-stay "읽지 못한 커밋 뒤에 남은 갈라진 자리 줄의 고침" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
+# 읽지 못한 커밋 안에서 바뀌었는지 그 다음 커밋에서 바뀌었는지는 가르지 못한다 — 커밋을 대지 않는다
+nb u-blur "$P0" && crack && rset "$FA 고침" "$FB" && nc "머리를 깨뜨리며 고침" && mend && nc "머리만 되돌림" && rset "$FA" "$FB" && nc "기록을 되돌림" || no "변이 브랜치 n-u-blur 를 만들지 못했다"
+took u-blur "머리를 깨뜨린 커밋이 갈라진 자리 줄도 고치고 뒤에 저마다 되돌림"
+assert_contains "$(record_note)" "바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — 과제 파일을 읽지 못한 커밋을 지났다)" "AC47: 읽지 못한 커밋을 사이에 두고 바뀜 — 커밋을 대지 않고 까닭을 말한다"
```

- [ ] **Step 2: RED** — 배경으로 `bash SD/tests/test_job_results.sh > <임시 폴더>/before.log`. 붉은 행은 「AC47: …」 셋(되돌림 알림 없음 · 고친 커밋을 댐 · 커밋을 대지 않고 까닭을 말함) 뿐이다. 이 로그를 남긴다.
- [ ] **Step 3: 구현** — 이 diff 그대로

```diff
--- a/plugins/spec-distill/scripts/job_guard.py
+++ b/plugins/spec-distill/scripts/job_guard.py
@@ -56,2 +56,3 @@
-RECORD_UNPLACED = ("과제 파일 %s 의 결정 기록 앞 줄을 바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — "
-                   "합친 자리(merge-base)가 여럿인 커밋을 지났다) — 받았다")
+RECORD_UNPLACED = ("과제 파일 %s 의 결정 기록 앞 줄을 바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — %s) — 받았다")
+PAST_MANY = "합친 자리(merge-base)가 여럿인 커밋을 지났다"   # RECORD_UNPLACED 의 까닭 둘
+PAST_UNREAD = "과제 파일을 읽지 못한 커밋을 지났다"
@@ -390,0 +392 @@
+    unread, across = set(), False   # 읽지 못한 커밋과 그것을 그대로 이은 커밋 · 그 바로 뒤에서 판정이 달라졌나 — 그러면 바꾼 커밋을 모른다
@@ -395 +397 @@
-        was_bad = any(bad.get(p, False) for p in ps)
+        was_bad, after_unread = any(bad.get(p, False) for p in ps), any(p in unread for p in ps)
@@ -397,0 +400,2 @@
+            if after_unread:
+                unread.add(c)
@@ -406 +410,5 @@
-        got = versions.at(c)   # 과제 파일이 없거나 읽지 못한 판은 기록이 빈 것으로 센다
+        got = versions.at(c)   # 과제 파일이 없는 판은 기록이 빈 것으로 센다
+        if got is None and not versions.lacks(c):
+            bad[c] = was_bad   # 칸으로 가르지 못했거나 읽지 못한 판은 세지 않고 부모를 잇는다
+            unread.add(c)
+            continue
@@ -407,0 +416 @@
+        across = across or (after_unread and bad[c] != was_bad)
@@ -413 +422,4 @@
-        out.notes.append(RECORD_UNPLACED % path if skipped else RECORD_REVERTED % (path, _short(first), _short(last)))
+        if skipped or across:
+            out.notes.append(RECORD_UNPLACED % (path, PAST_MANY if skipped else PAST_UNREAD))
+        else:
+            out.notes.append(RECORD_REVERTED % (path, _short(first), _short(last)))
```

- [ ] **Step 4: GREEN 과 앞뒤 견줌** — 같은 파일을 `after.log` 로 다시 돌려 `Fail: 0`. 두 로그의 `^  [✓✗]` 줄을 `sed -E 's/[0-9a-f]{8,40}/H/g'` 로 커밋 번호를 지운 뒤 `diff` 하면 Step 2 의 붉은 행 말고 다른 줄이 없다 — 보통 이력 · 엇갈린 이력의 판정과 종료 코드가 고치기 앞뒤로 같다는 근거다. 고친 자리는 거절 · 검사 불가가 정해진 뒤의 알림 순회뿐이다.
- [ ] **Step 5: 변이** — 커밋한 뒤 레포 밖 사본에서 하나씩: ① `and not versions.lacks(c)` 를 뗀다 → `f-gone` 의 알림 행이 붉다 ② `across` 줄을 뗀다 → `u-blur` 행이 붉다 ③ 고침 전체를 되돌린다 → `u-head` 행이 붉다. ③ 은 Step 2 가 양성 대조다.
- [ ] **Step 6: 커밋** — `fix(spec-distill): 읽지 못한 중간 커밋을 결정 기록의 되돌림으로 세지 않는다`

### Task 4: 과제 파일을 정답 출처로 삼는 리뷰 (c2e · a2 — AC31 · AC30 뒤 문장)

**Files:**
- Modify: `SD/scripts/spec_review_bundle.py` · `SD/references/docreview-profiles/design-doc.md` · `SD/skills/spec-review/SKILL.md`
- Test: `SD/tests/test_team_review_entry.sh` · `test_design_profile_source.sh` · `test_spec_review_bundle.sh`

- [ ] **Step 1: 테스트를 고친다**

```diff
--- a/plugins/spec-distill/tests/test_team_review_entry.sh
+++ b/plugins/spec-distill/tests/test_team_review_entry.sh
@@ -31 +31 @@
-assert_eq "$(grep -c 'team 형식 — 리뷰어가 번호 항목(sources.md)과 원자료(intent/original.md)를 정답으로 읽지 못한다' "$T/out.txt")" "1" "AC16: 알림 한 줄"
+assert_not_contains "$(cat "$T/out.txt")" "정답으로 읽지 못한다" "AC31: 정답으로 읽지 못한다는 알림이 없다"
@@ -33 +33 @@
-assert_eq "$(tail -n 3 "$T/out.txt" | head -n 1)" "[spec-distill] team 형식 — 리뷰어가 번호 항목(sources.md)과 원자료(intent/original.md)를 정답으로 읽지 못한다. 리뷰어에게 가는 정답 출처는 INTENT.md 하나다." "AC16: 경고 수 바로 앞 줄이 알림 전체(번호 대조 글은 그 앞 — 글의 줄 수는 재지 않는다)"
+assert_eq "$(tail -n 3 "$T/out.txt" | grep -c "^\[spec-distill\] ")" "0" "AC31: 경고 수 앞에 알림이 끼지 않는다"
@@ -43 +43 @@
-assert_contains "$(tail -n 3 "$T/out.txt" | head -n 1)" "[spec-distill] team 형식 — 리뷰어가 번호 항목" "빠진 번호: 질문 줄이 있어도 경고 수 바로 앞 줄은 알림이다"
+assert_eq "$(tail -n 3 "$T/out.txt" | head -n 1)" "질문 줄: 번호 대조 경고 1개: 빠진 번호 1" "빠진 번호: 경고 수 바로 앞 줄은 질문 줄이다"
@@ -148 +148 @@
-assert_eq "$(grep -c 'team 형식 — 리뷰어가 번호 항목' "$T/out.txt")" "1" "단순 작업: 알림 한 줄"
+assert_not_contains "$(cat "$T/out.txt")" "정답으로 읽지 못한다" "단순 작업: 정답으로 읽지 못한다는 알림이 없다"
--- a/plugins/spec-distill/tests/test_design_profile_source.sh
+++ b/plugins/spec-distill/tests/test_design_profile_source.sh
@@ -16 +16 @@
-for n in '`source_intent`(옛 문서는 `source_interview`)' '`epic-bundle` 이면 묶음 모드' '`context-brief`(옛 `interview-brief`) 면 brief 모드' '§3 열린 질문 · §4 조사 · §5 위험' '그 밖의 종류면 brief §2 확정 항목' '두 키가 다 없거나'; do
+for n in '`source_intent`(옛 문서는 `source_interview`)' '`epic-bundle` 이면 묶음 모드' '`context-brief`(옛 `interview-brief`) 면 brief 모드' '§3 열린 질문 · §4 조사 · §5 위험' '그 밖의 종류면 brief §2 확정 항목' '`job` 이면' 'sources.md' 'intent/original.md' '두 키가 다 없거나'; do
@@ -20 +20 @@
-for n in 'source_intent`(옛 문서는 `source_interview`)' 'epic-bundle' 'context-brief'; do
+for n in 'source_intent`(옛 문서는 `source_interview`)' 'epic-bundle' 'context-brief' '`job` 이면' 'sources.md' 'intent/original.md'; do
@@ -24,0 +25 @@
+assert_contains "$REL" "과제 파일 모드면 \`## 목표\`" "AC31: 판정 관계 줄의 과설계 기준 — 과제 파일이면 목표 칸"
--- a/plugins/spec-distill/tests/test_spec_review_bundle.sh
+++ b/plugins/spec-distill/tests/test_spec_review_bundle.sh
@@ -219,0 +220,4 @@
+# AC30 — `--bundle` 을 설명하는 세 자리(머리 설명 · 인자 힌트 · 본문)가 모두 과제 파일을 말한다
+BUNDLE_SAYS="$(grep -oE -- '--bundle <[^>]*brief[^>]*>' "$SKILL")"
+assert_eq "$(printf '%s\n' "$BUNDLE_SAYS" | grep -c .) $(printf '%s\n' "$BUNDLE_SAYS" | grep -cE '과제 파일|job file')" "3 3" "AC30: --bundle 설명 세 자리가 과제 파일을 말한다"
+
```

- [ ] **Step 2: RED** — 차례로 4행 · 7행 · 1행이 붉다.
- [ ] **Step 3: 구현**
  - `spec_review_bundle.py`: `TEAM_NOTICE` 상수와 그것을 내는 한 자리(`entry()` 의 과제 파일 갈래), docstring 의 「경고 수 앞에 리뷰어의 정답 출처 알림(TEAM_NOTICE) 한 줄을 낸다」 를 뺀다. 끝 두 줄의 계약(`번호 대조 경고 N개` · `bundle-entry: PROCEED`)은 그대로다.
  - `design-doc.md` 네 자리에 「새로 쓴 문장」 을 끼운다: `ground_truth` 와 층 1 첫 문장은 brief 모드 바로 뒤, 판정 관계 줄은 「이 에픽의 Goal · 공통 목표」 뒤에 `, `, 사용자 원문 대조는 「인용으로 대조한다」 바로 뒤. 「brief · 에픽 묶음)의 §6)에 있는지 인용으로 대조한다」 는 `test_distortion_devices.sh` 가 글자로 물므로 그 앞을 건드리지 않는다.
  - `SKILL.md` 세 자리(머리 `description` · 인자 힌트 · 본문)의 `--bundle` 꺾쇠를 바꾼다.
- [ ] **Step 4: GREEN** — 위 셋과 `test_distortion_devices.sh` · `test_overdesign_rubric.sh` · `test_handover_repairs.sh` · `test_dispatch_profile_inline.sh`.
- [ ] **Step 5: 커밋** — `feat(spec-distill): 설계 리뷰 프로필에 과제 파일 모드를 더한다`. 리뷰어가 읽는 정답을 바꾸므로 PR 본문에 보안 리뷰 대상이라고 적게 결과 파일에 남긴다.

### Task 5: team 넘김 줄의 수용 기준 보고 (a1 — AC30 앞 문장)

**Files:**
- Modify: `SD/references/epic-handoff.md`(`@<intent-abs>` 로 시작하는 줄만)
- Test: `SD/tests/test_epic_handoff.sh`

- [ ] **Step 1: 테스트를 고친다**

```diff
--- a/plugins/spec-distill/tests/test_epic_handoff.sh
+++ b/plugins/spec-distill/tests/test_epic_handoff.sh
@@ -119,0 +120 @@
+    ("그 보고를 git 이 추적하지 않는 파일에 적는다", "그 줄들을 그 과제의 결과 파일(results/)에 적는다"),
@@ -134,0 +136 @@
+assert_not_contains "$TEAM_LINE" "git 이 추적하지 않는 파일" "AC30: team 넘김 줄은 보고를 추적하지 않는 파일에 적으라고 하지 않는다"
```

- [ ] **Step 2: RED** — AC30 · AC17 두 행.
- [ ] **Step 3: 구현** — 그 줄의 「그 보고를 git 이 추적하지 않는 파일에 적는다」 를 「그 줄들을 그 과제의 결과 파일(results/)에 적는다」 로. 앞의 「AC1: 구현됨 — 근거 꼴」 이 줄의 꼴을 말한다. 꺾쇠 자리표를 더하지 않는다(그 줄의 자리표 집합을 테스트가 문다).
- [ ] **Step 4: GREEN · 커밋** — `docs(spec-distill): team 넘김 줄이 수용 기준 보고를 결과 파일에 적게 한다`

### Task 6: 형식 정본 · 역할 문서 · 출처 문구 · README · R2 기록 (AC45 · AC48 · AC34 · AC35)

**Files:**
- Modify: `SD/scripts/team_check.py`(`GONE_FRAMING`) · `SD/references/team-files.md` · `SD/templates/team/role-worker.md` · `docs/superpowers/roadmaps/worker/CLAUDE.md` · `SD/README.md` · `docs/superpowers/specs/2026-11-18-conductor-walk-gates-design.md`
- Test: `SD/tests/test_team_write.sh` · `test_team_docs.py` · `test_team_files.py`

**Interfaces:** Consumes: `start_bundle.WRITE_RULE_LINE`(Task 2).

- [ ] **Step 1: 테스트를 고친다**

```diff
--- a/plugins/spec-distill/tests/test_team_write.sh
+++ b/plugins/spec-distill/tests/test_team_write.sh
@@ -1760 +1760 @@
-assert_contains "$(cat "$T/chk.txt")" "그 파일을 되살리거나 기본 브랜치에 먼저 머지한다" "AC1 넣었다 지운 기록: 할 일"
+assert_contains "$(cat "$T/chk.txt")" "그 파일을 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다" "AC1 넣었다 지운 기록: 할 일"
@@ -2053 +2053 @@
-assert_contains "$(cat "$T/chk.txt")" "출처 docs/iv/t-brief-interview.md 가 지금 HEAD 에 없고 출처 커밋 ${EPR:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다 — 기준 이력 밖의 출처는 지금 HEAD 에도 있어야 받는다. 그 파일을 되살리거나 기본 브랜치에 먼저 머지한다" "AC41 기준에 있던 brief 를 고쳐 옮긴 뒤 지움: 사유가 확인한 것만 말한다"
+assert_contains "$(cat "$T/chk.txt")" "출처 docs/iv/t-brief-interview.md 가 지금 HEAD 에 없고 출처 커밋 ${EPR:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다 — 기준 이력 밖의 출처는 지금 HEAD 에도 있어야 받는다. 그 파일을 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다" "AC41 기준에 있던 brief 를 고쳐 옮긴 뒤 지움: 사유가 확인한 것만 말한다"
--- a/plugins/spec-distill/tests/test_team_docs.py
+++ b/plugins/spec-distill/tests/test_team_docs.py
@@ -64 +64 @@
-        for phrase in ("본문(「본문과 판」)으로 견주므로", "git 객체 번호로 견준다", "git 읽기가 실패하면 바뀐 것(낡음)으로 센다"):
+        for phrase in ("본문(§2 의 「본문과 판」 글머리)으로 견주므로", "git 객체 번호로 견준다", "git 읽기가 실패하면 바뀐 것(낡음)으로 센다"):
@@ -67,0 +68,11 @@
+    def test_default_role_sentence_is_the_same_in_both_sections(self):   # a12.13b
+        lines = ["스크립트의 기본 역할" + l.split("스크립트의 기본 역할", 1)[1] for l in DOC.read_text(encoding="utf-8").splitlines() if "스크립트의 기본 역할" in l]
+        self.assertEqual((len(lines), len(set(lines))), (2, 1), lines)
+
+    def test_bundle_example_quotes_the_write_rule_line(self):   # AC45 — 본보기가 스크립트가 내는 줄과 같다
+        self.assertIn("\n" + SB.WRITE_RULE_LINE + "   ← implement 만\n", DOC.read_text(encoding="utf-8"))
+
+    def test_source_fix_sentence_names_its_condition(self):   # AC48
+        self.assertIn("출처 줄을 기준의 같은 줄과 견줘 다르거나 견주지 못한 때에 할 수 있는 일은 둘이다", DOC.read_text(encoding="utf-8"))
+
+
@@ -523,0 +535,12 @@
+    @staticmethod
+    def preamble(text):   # 머리말 — 제목 줄과 `>` 로 시작하는 줄
+        return [l for l in text.splitlines() if l.startswith(("# ", ">"))]
+
+    def test_handbook_preamble_equals_the_template(self):   # b19 — 규칙 줄은 견주지 않는다
+        want = self.preamble((F.TEMPLATES / L.HANDBOOK_FILE).read_text(encoding="utf-8"))
+        text = (REPO / L.handbook(self.rd())).read_text(encoding="utf-8")
+        self.assertEqual((want[:1], len(want) > 1), (["# HANDBOOK"], True))
+        self.assertEqual(self.preamble(text), want)
+        self.assertEqual(self.preamble(text + "\n- 이 레포의 규칙 한 줄\n"), want)   # 양성 대조 둘 — 규칙 줄은 지나가고 머리말 한 글자는 걸린다
+        self.assertNotEqual(self.preamble(text.replace("> ", "> 더", 1)), want)
+
--- a/plugins/spec-distill/tests/test_team_files.py
+++ b/plugins/spec-distill/tests/test_team_files.py
@@ -54 +54 @@
-            self.assertNotIn("계획 걸음", todo[other], other)
+            self.assertNotIn(self.PLAN_STEP, todo[other], other)
@@ -57,0 +58 @@
+    WORKER_SEAT = "- 두 줄은 들여 쓰거나 `- ` 를 붙이지 않고 줄 맨 앞에서 시작한다. 실패 이름은 테스트가 낸 글자 그대로 적는다. 적을 것이 없으면 그 줄을 쓰지 않는다."   # AC45
@@ -60,0 +62,7 @@
+    def test_each_role_keeps_its_own_question_line(self):   # a12.8a
+        own = {"worker": "- 설계의 글자 · 수용 기준 · 사용자에게 보이는 동작에 닿는 물음은 스스로 정하지 않고 멈춰 돌려보낸다.\n",
+               "leader": "- 혼자 정해 둔 것은 설계문서를 쓰기 전에 보이고 하나씩 답을 받는다.\n"}
+        for role in L.ROLES:
+            text = F.role_template(role).read_text(encoding="utf-8")
+            self.assertEqual([r for r in sorted(own) if own[r] in text], [role])
+
@@ -64 +72 @@
-            for line in (self.WORKER_AC, self.WORKER_PROSE, self.WORKER_HEADS, self.WORKER_BLOCKED):
+            for line in (self.WORKER_AC, self.WORKER_PROSE + "\n" + self.WORKER_SEAT, self.WORKER_HEADS, self.WORKER_BLOCKED):
```

- [ ] **Step 2: RED** — `test_team_write.sh` 두 행 · `test_team_docs.py` 의 `test_receipt_compare_rule_is_one_bullet` · `test_source_fix_sentence_names_its_condition` · (Task 2 뒤라) `test_bundle_example_quotes_the_write_rule_line` · `test_team_files.py` 의 `test_worker_writes_ac_lines_and_prose`. 나머지 새 단언(b19 · a12.8a · a12.8b · a12.13b)은 지금 글에서도 초록이다 — Step 5 의 변이가 이빨을 본다.
- [ ] **Step 3: 구현** — 옛 구절은 파일마다 한 번이다

| 파일 | 옛 | 새 |
|---|---|---|
| `team_check.py` | 되살리거나 기본 브랜치에 먼저 머지한다 | 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다 |
| `team-files.md` §3 | 할 수 있는 일은 둘이다 | 출처 줄을 기준의 같은 줄과 견줘 다르거나 견주지 못한 때에 할 수 있는 일은 둘이다 |
| 〃 §5 | 이름이 비면 읽지 못한 것으로 센다. | 「새로 쓴 문장」 |
| 〃 §5 | 둘 가운데 하나가 비면 읽지 못한 것으로 센다. | 「새로 쓴 문장」 |
| 〃 §5 알림 꼴 목록 | 「담당자가 적은 미리 받은 답(…): <자리> — <답>」 줄 | 그 뒤에 두 줄(같은 들여쓰기): `알림: 「본 실패」 줄에 이름이 없어 읽지 않았다` · ``알림: 「미리 받은 답」 줄의 꼴이 달라 읽지 않았다(`미리 받은 답: <자리> — <답>`): <그 줄>`` |
| 〃 §9 본보기 | 글은 「끝」 줄 앞에 쓴다   ← implement 만 | `WRITE_RULE_LINE` 의 새 꼬리를 `   ← implement 만` 앞에 |
| 〃 받음 견줌 글머리 | 본문(「본문과 판」)으로 견주므로 | 본문(§2 의 「본문과 판」 글머리)으로 견주므로 |
| 〃 §8 | 「닿는 길은 검수 단계의 시작 묶음 하나다.」 글머리 전체 | 「새로 쓴 문장」 |
| `role-worker.md` 와 사본 | `- 본 테스트 실패 이름은 …` 줄 | 그 줄 뒤에 새 글머리: `- ` + 설계 §4 의 세 문장(「두 줄은 들여 쓰거나 … 그 줄을 쓰지 않는다.」) |
| `README.md` | 흐름을 고정하지 않는다 (원칙 제목) | 「새로 쓴 문장」 |
| 〃 | 「…머지 커밋으로 머지하면 출처 커밋이 남습니다.」 | 그 뒤에 「새로 쓴 문장」 |
| R2 설계문서 | `- Ruling: (지휘자) 전체 스위트는 cd7b8fb1 …` 줄 끝 · `- 전체 스위트는 cd7b8fb1 에서 한 번 …` 줄 끝 | 두 줄 끝에 ` 그 PR 의 머지 전 확인은 테스트 파일 59개만 돌렸다.` |

- [ ] **Step 4: GREEN** — 위 셋과 `test_team_layout.py` · `test_team_rules.py`. `cmp SD/templates/team/role-worker.md docs/superpowers/roadmaps/worker/CLAUDE.md`.
- [ ] **Step 5: 변이(커밋 뒤 레포 밖 사본)** — ① 사본 `HANDBOOK.md` 의 `>` 줄 한 글자를 바꾼다 → `test_handbook_preamble_equals_the_template` 이 붉다 ② 그 파일 끝에 `- 규칙` 을 더한다 → 초록이다 ③ 형식 정본의 두 「스크립트의 기본 역할」 문장 하나를 바꾼다 → 붉다 ④ `role-worker.md` 의 「설계의 글자 …」 줄을 지운다 → 붉다.
- [ ] **Step 6: 커밋** — `docs(spec-distill): 형식 정본 · 역할 문서 · 출처 문구를 지금 동작에 맞춘다`

### Task 7: 보내는 글 · 지휘 지시서 · 머지 준비 틀 (AC32 · AC33 · AC46 · AC34 의 a12.9a · a12.11 · a12.13a)

**Files:**
- Modify: `SD/references/conductor-dispatch.md` · `SD/references/conducting-team.md` · `SD/skills/epic-conductor/references/merge-prep.md`
- Test: `SD/tests/test_walk_docs.py` · `test_conducting_reference.sh`

- [ ] **Step 1: 테스트를 고친다**

```diff
--- a/plugins/spec-distill/tests/test_walk_docs.py
+++ b/plugins/spec-distill/tests/test_walk_docs.py
@@ -75,0 +76,14 @@
+    def test_team_template_lines_keep_their_places(self):   # a12.9a
+        heads = ('python3 "<SD>"/scripts/start_bundle.py ', "위 명령을 첫 걸음으로", "작업 방식: ", "자리: ", "리더 모델: ", "미리 받은 답: ", "설계의 글자 · 수용 기준",
+                 "계획 걸음이면: ", "구현 걸음이면: ", "등급 모듈이 낸 ", "과제 경계마다 ", "네 맥락은 ", "superpowers 의 ", "금지: ")
+        lines = fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자").splitlines()
+        self.assertEqual([next((h for h in heads if l.startswith(h)), l) for l in lines], list(heads))
+
+    def test_team_seats_review_criteria_reapproval_and_resume(self):   # AC32
+        section = self.TEXT.split("\n### team 형식 — 계획 · 구현 담당자\n", 1)[1].split("\n## ", 1)[0]
+        build = next(l for l in fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자").splitlines() if l.startswith("구현 걸음이면: "))
+        self.assertIn("REVIEW.md", build)
+        self.assertIn("### 이어 부르기", section)
+        leader = self.TEXT.split("\n### 리더 쪽\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
+        self.assertIn("다시 승인받는다", leader)
+
@@ -187,0 +202,6 @@
+    def test_team_guide_says_the_five_fixes(self):   # AC33
+        for word in ("§10 의 「꺼진 대조」", "`다시 시도 plan <n> 시도 <k>`", "`다시 시도 구현 시도 <k>`", "`walk_table.py check`",
+                     "`record --human` 으로만", "이미 머지됨"):
+            self.assertIn(word, self.TEAM, word)
+        self.assertIn("\n- 꺼진 대조 — ", (REF / "team-files.md").read_text(encoding="utf-8").split("\n## §10 ", 1)[1].split("\n## ", 1)[0])   # 가리키는 자리가 실재한다
+
@@ -202 +222 @@
-        for word in ("「작성자 제안」", "근거가 없", "표시도 없는 결정"):
+        for word in ("「작성자 제안」", "근거가 없", "표시도 없는 결정", "`scope` 로 낸다", "`decide`"):
@@ -208,2 +228,3 @@
-        text = (REF / "team-files.md").read_text(encoding="utf-8")
-        for word in ("### 걸음표", "references/walk-table.md", "walk_table", "walk_table.py next --roadmap <로드맵> --job <과제>",
+        whole = (REF / "team-files.md").read_text(encoding="utf-8")
+        text = whole.split("\n### 걸음표\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]   # a12.13a — 그 절만
+        for word in ("references/walk-table.md", "walk_table", "walk_table.py next --roadmap <로드맵> --job <과제>",
@@ -211 +232 @@
-                     H.LATER_ANSWER, H.NOT_TOUCHED, "(끝남)", "다음 걸음의 칸으로") + W.COLUMNS:
+                     "(끝남)", "다음 걸음의 칸으로") + W.COLUMNS:
@@ -212,0 +234,2 @@
+        for word in (H.LATER_ANSWER, H.NOT_TOUCHED):   # 사람 줄의 알림 — §2 에 산다
+            self.assertIn(word, whole.split("\n## §2 ", 1)[1].split("\n## ", 1)[0], word)
--- a/plugins/spec-distill/tests/test_conducting_reference.sh
+++ b/plugins/spec-distill/tests/test_conducting_reference.sh
@@ -266 +266,3 @@
-assert_contains "$MP_FIRST" '그 답을 인자로 붙여 이 대조를 다시 돌리고(`… --keep-merged --test-command "<명령>"`' "머지 준비 틀(rc 6): 사용자 답은 merge_check 의 --test-command 인자로 그 호출에만 넘긴다"
+assert_contains "$MP_FIRST" '그 답을 인자로 붙여 이 대조를 다시 돌리고(`… --keep-merged{{구현 결과 인자}} --test-command "<명령>"`' "머지 준비 틀(rc 6): 사용자 답은 merge_check 의 --test-command 인자로 그 호출에만 넘긴다"
+MP_AGAIN="$([ -f "$MP" ] && awk '$0=="## 맡는 일 — 다시 대조"{f=1;next} f&&/^## /{exit} f' "$MP")"
+for m in "$MP_FIRST" "$MP_AGAIN"; do assert_contains "$m" "실패 항목과 글자가 같지 않은 것" "머지 준비 틀(AC46): 두 모드 모두 대조와 글자가 같지 않은 본 실패를 적게 한다"; done
```

- [ ] **Step 2: RED** — `test_walk_docs.py` 는 `test_team_guide_says_the_five_fixes` · `test_team_seats_review_criteria_reapproval_and_resume`, `test_conducting_reference.sh` 는 세 행.
- [ ] **Step 3: 구현** — 끼우는 자리

| 파일 | 자리 | 할 일 |
|---|---|---|
| `conductor-dispatch.md` | team 펜스 「구현 걸음이면:」 줄, 「…실제로 썼는지도 묻게 한다.」 뒤 | REVIEW.md 문장 |
| 〃 | `### 리더 쪽`, 「담당자가 그 글을 설계 · 계획 파일에 반영해 커밋한다.」 뒤 | 다시 승인 문장 |
| 〃 | team 절 머리글 「…(세션 길 · 하위 agent 길 모두).」 뒤 | 이어 부르기 문장 |
| `conducting-team.md` | 「걸음표의 구현 걸음 작업 방식 칸을 보고, 실행 방식은 그 칸으로 답한다.」 | 새 문장으로 바꾼다 |
| 〃 | 「…을 하고 다시 돌린다.」 와 「3 이면」 사이 | 종료 코드 1 문장 |
| 〃 | 「건너뛰기 질문은 건너뛸 관문의 이름 하나만 쓴다.」 뒤 | 다시 시도 이름 문장 |
| 〃 | 「INTENT.md 를 바로 커밋 · push 한다.」 뒤 | 사람 줄 문장 |
| 〃 | 「형식 정본(`team-files.md`) §5 의 꺼졌을 때 글을 따른다」 | 새 문장으로 바꾼다 |
| `merge-prep.md` 처음 1 | 「구현 담당자가 본 실패 가운데 이 대조에 나오지 않은 것이 있으면 …」 문장 | 설계 §4 의 문장으로 바꾼다 |
| 〃 처음, 종료 코드 6 예시 | `… --keep-merged --test-command "<명령>"` | `… --keep-merged{{구현 결과 인자}} --test-command "<명령>"` (틀을 채우는 스크립트가 이 자리표를 모두 바꾼다 — 스크립트는 고치지 않는다) |
| 〃 다시 대조 2 | 끝(「사유를 `## 막힘` 에 적고 멈춘다.」 뒤) | 설계 §4 의 같은 문장 |

- [ ] **Step 4: GREEN** — 위 둘과 `test_conductor_dispatch_reference.sh` · `test_model_routing_docs.py` · 이름에 `merge_prep` 이 든 테스트.
- [ ] **Step 5: 커밋** — `docs(spec-distill): 보내는 글 · 지휘 지시서 · 머지 준비 틀의 빠진 문장을 채운다`

### Task 8: 판 · CHANGELOG · 마지막 리뷰와 보고 (AC36 · AC37)

**Files:** Modify: `SD/.claude-plugin/plugin.json` · `SD/CHANGELOG.md`

- [ ] **Step 1:** `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판을 읽어 다음 minor 를 적는다. 머지할 때 기본 브랜치가 더 올라가 있으면 리더가 다시 맞춘다.
- [ ] **Step 2:** `CHANGELOG.md` 맨 위 절에 다섯 항목 — 결과 파일의 두 줄은 거절 대신 알림(「없음」 은 없는 줄) · 결정 기록의 되돌림 알림이 읽지 못한 커밋을 세지 않음 · 설계 리뷰의 과제 파일 모드와 걷은 알림 · 담당자와 리더가 받는 글의 새 문장들 · 출처 거절 문구.
- [ ] **Step 3:** `python3 SD/tests/test_team_docs.py`(판 락이 여기 있다) 뒤 커밋 — `chore(spec-distill): 판을 올리고 바뀐 것을 적는다`
- [ ] **Step 4:** 마지막 전체 리뷰 하나. 리뷰에 싣는 것: 이 계획 · 설계 §4 · 레포 맨 위 `REVIEW.md` · 「AC30 – AC35 · AC44 – AC48 · AC36 · AC37 마다 `AC<번호>: 구현됨 | 미룸 | 빠짐 — 근거` 한 줄」 · 과제 사이 이음매(Task 2 ↔ 6 의 `쓸 때:` 줄, Task 6 §8 ↔ 7 의 REVIEW.md 문장)와 이 계획이 쓴 테스트 코드도 볼 것. AC36 의 근거는 조각마다 커밋이나 테스트 이름이다. AC37 은 미룸(리더의 머지 전 전체 대조)이다.

## AC 가르기

| AC | Task | 근거가 될 것 |
|---|---|---|
| AC30 | 4 · 5 | `test_spec_review_bundle.sh` 「AC30 …」 · `test_epic_handoff.sh` 「AC30 …」 · 「AC17 …」 |
| AC31 | 4 | `test_design_profile_source.sh` · `test_team_review_entry.sh` 「AC31 …」 |
| AC32 | 7 | `test_team_seats_review_criteria_reapproval_and_resume` |
| AC33 | 7 | `test_team_guide_says_the_five_fixes` |
| AC34 | 6 · 7 | a12.8a `test_each_role_keeps_its_own_question_line` · 8b `test_design_step_is_leaders_and_plan_step_is_workers` · 9a `test_team_template_lines_keep_their_places` · 11 `test_scope_axis_flags_unmarked_decisions` · 13a `test_team_files_documents_the_walk_table` · 13b `test_default_role_sentence_is_the_same_in_both_sections` · 13c `test_receipt_compare_rule_is_one_bullet` · b19 `test_handbook_preamble_equals_the_template` · 12 는 커밋 |
| AC35 | 6 | 커밋(R2 설계문서 두 줄) |
| AC44 | 2 · 6 | 다섯 테스트 파일의 「AC44 …」 행 · 형식 정본 커밋 |
| AC45 | 2 · 6 | 「c7a …」 · `test_bundle_example_quotes_the_write_rule_line` · `test_worker_writes_ac_lines_and_prose` · 틀과 사본의 바이트 락 |
| AC46 | 7 | `test_conducting_reference.sh` 「머지 준비 틀 …」 |
| AC47 | 3 | 「AC47 …」 행 · Step 4 의 앞뒤 견줌 |
| AC48 | 6 | `test_team_write.sh` 두 행 · `test_source_fix_sentence_names_its_condition` · README 커밋 |
| AC36 | 8 | 마지막 리뷰의 보고 |
| AC37 | 8 | 미룸 — 리더의 머지 전 전체 대조 |
