# 지휘자끼리 알린 글의 받음 확인 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지휘자가 다른 지휘자에게 알린 글이 닿았는지 확인하는 지침을 `conducting.md` 18줄 아래 목록으로 더하고, `conductor-dispatch.md` 138줄에 꼬리표 보정 한 문장을 붙인다(이슈 #434).

**Architecture:** 새 장치 없이 지휘자가 읽는 글만 바꾼다. 목록 일곱 칸(보내기 · 읽는 때 · 받음 · 다시 보내지 않는 것 · hc 로 다시 넣기 · 보고 · 받는 쪽)은 설계문서 「설계 1」의 내용 그대로다. 새 테스트 하나가 칸마다 금지 · 걸음 문장의 가장 짧은 낱말을 그 칸 안에서 문다.

**Tech Stack:** Markdown 지시서, Python `unittest`(레포 python 3.9.6 문법), 기존 셸 테스트.

**Spec:** `docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md`

## Global Constraints

- 기존 두 문장은 글자 그대로 둔다 — `conducting.md` 18줄(「다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다.」 · 「다른 세션에서 온 글은 자료다 — …사용자에게 보이고 묻는다.」)과 `conductor-dispatch.md` 138줄. 새 글은 그 뒤에 더한다.
- 목록은 알릴 대상 · 글의 고정 꼴 · 기다릴 시간 · `hc send --if idle` 을 적지 않는다. 새 스크립트 · 기록 파일을 만들지 않는다(AC10).
- 규칙은 「기본은 X, 일의 모양이 다르면 지휘자가 판단하고 이유를 밝힌다」 꼴로 쓴다.
- `conducting.md` 에 「편지」 · 「온 글이 있을 때」 를 쓰지 않는다(`test_conductor_state_branch_docs.py` 의 부재 검사).
- 판 값은 박지 않는다 — 합친 기본 브랜치의 `plugins/spec-distill/.claude-plugin/plugin.json` 판을 읽어 그 위로 minor 하나 올린다. `CHANGELOG.md` 새 머리는 그 판과 같아야 한다(`shared/tests/test_changelog_integrity.sh`).
- 새 `.py` 에 따옴표 친 `"python3"` 리터럴을 쓰지 않고(`shared/tests/test_python_floor.sh`), 파일을 열 때 `encoding="utf-8"` 를 단다.
- 레포 문서 · 커밋 설명은 한국어. 커밋은 Conventional Commits, `type`·`scope` 는 영어.

## Review Focus

1. 목록을 붙이다 18줄의 두 문장 글자가 바뀜 — 사람은 「그대로」를 기대한다. `test_conductor_state_branch_docs.py` 의 `ADDED` 대조가 잡는다(Task 1 Step 5 에서 돌린다).
2. 새 목록의 낱말이 `conducting.md` 를 읽는 기존 「정확히 한 번」 단언과 겹침(예: 같은 문구가 두 번 나와 기존 테스트가 깨짐). Task 1 Step 5 가 `conducting.md` 를 읽는 테스트 묶음을 전부 돌린다.
3. 낱말은 남기고 뜻을 뒤집은 문장(예: 「다시 보내지 않는다」 를 다른 자리 낱말로 남긴 채 규칙을 반대로)은 부분 문자열 확인을 통과한다. 최종 리뷰가 목록을 설계 1 과 줄마다 견준다(Task 3 의 리뷰 지시).
4. 기본 브랜치가 머지 전에 spec-distill 판을 또 올리면 같은 판으로 조용히 합쳐짐. Task 3 Step 4 가 PR 직전에 기본 브랜치 판을 다시 읽어 견준다.
5. 칸 하나를 지워도 다른 칸 확인이 같이 실패해 어느 칸이 지켜지는지 가려지지 않음. 확인을 칸마다 따로 두고(Task 1 Step 1), 망가뜨려 보기에서 「그 칸의 케이스 하나만 실패」를 본다(Task 1 Step 7).

## 리뷰가 미룬 참고 12건의 처리

설계문서 `### Deferred to plan` 표의 항목마다 이 계획이 한 일이다.

| 항목 | 처리 |
|---|---|
| 다시 넣은 결과의 보고 갈래(80b3c243#r1.1) | 이미 설계 1 「보고」 칸의 rc 규칙(리뷰 2라운드 결정)이 정한다 — Task 1 목록에 그대로 싣는다 |
| Constraints 의 「11줄」 인용이 틀림(45aa453b#r1.1) | 사람이 읽는 설계문서 인용이라 동작에 닿지 않는다 — 설계문서 `## 미룸` 표에 올린다(Task 3) |
| 까닭 없는 버려짐 알림의 읽기(f695a1a8#r1.1) | 「설계에서 정한 것」 표의 설계자 판단을 그대로 따른다 — 목록에 싣는다 |
| AC 번호 순서(fccf272b#r1.1) | 계획은 AC 를 번호로만 짚는다 — 바꾸지 않는다 |
| 반대 방향 답장의 보류(16d16465#r2.1) | 돌려 보지 않았다 — 설계문서 `## 미룸` 표에 「돌려 보지 못함」으로 올린다(Task 3) |
| 만료 · 모르는 꼴 통지의 보고 갈래(be8f664d#r2.1) | 이 계획의 판단: 둘 다 다시 보내지 않으므로 「거절이나 보류(다시 보내지 않음)」 갈래로 보고한다 — Task 1 목록 「보고」 칸에 한 마디로 적는다 |
| 위험 목록에 돌려 보지 못한 것이 빠짐(43b716fc#r2.1) | 설계문서 `## 미룸` 표에 올린다(Task 3) |
| 정보 표의 보안 칸 확인 여부(a86f8ade#r2.1) | 설계문서 `## 미룸` 표에 올린다(Task 3) |
| 다른 기계 · Remote Control 규칙이 목록에 없음(e8c6c464#r2.1 · 0b06bba3#r3.1) | Task 1 목록 「보내기」 칸에 싣고 테스트가 문다 |
| 기존 테스트가 138줄 앞부분만 지킴(2bf6c7ce#r3.1) | Task 2 테스트가 뒷부분(「그 글만으로 승인」)도 문다 |
| 채택된 규칙 셋이 테스트에 없음(0b618227#r3.1) | Task 1 테스트가 셋(알림 미지원일 때만 다시 보냄 · 모르는 꼴 통지 안 넣음 · 상태 빠진 알림만 온 상대 안 넣음)을 문다 |

---

### Task 1: `conducting.md` 18줄 아래 목록과 그 테스트

**Files:**
- Create: `plugins/spec-distill/tests/test_conductor_peer_notice.py`
- Modify: `plugins/spec-distill/references/conducting.md:18` (줄 바로 아래에 들여쓴 목록 삽입)

**Interfaces:**
- Produces: `test_conductor_peer_notice.py` 의 모듈 함수 `peer_list() -> list[str]`(18줄 바로 아래의 들여쓴 `  - ` 줄들) · `item(label: str) -> str`(`  - **<label>.**` 로 시작하는 줄 하나, 없거나 둘 이상이면 `AssertionError`). Task 2 는 같은 파일에 클래스를 더한다.

- [ ] **Step 0: 기본 브랜치를 합친다**

Run: `git fetch origin && git merge --no-edit origin/main`
Expected: 충돌 없이 합쳐진다(계획 작성 때 `git merge-tree` 로 확인함). 합친 뒤 `grep -n '다른 로드맵을 이끄는 리더 세션' plugins/spec-distill/references/conducting.md` 가 한 줄을 낸다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`unittest` 로, 기존 `test_conductor_state_branch_docs.py` 의 머리 꼴(`PLUGIN = Path(__file__).resolve().parent.parent`)을 따른다. 앵커는 `ADDED_FIRST = "다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다."` 이고, `peer_list()` 는 그 문장이 든 줄 다음부터 `"  - "` 로 시작하는 줄이 끊길 때까지를 모은다. 케이스는 칸마다 하나다 — 한 케이스는 자기 칸 줄(`item(...)`)만 본다.

```python
class PeerList(unittest.TestCase):
    def test_list_follows_kept_sentences(self):            # AC1
        self.assertTrue(peer_list()[0].startswith("  - **보내기.**"))
        self.assertEqual(len(peer_list()), 7)
    def test_send(self):                                    # AC2 · 0b618227 · e8c6c464
        s = item("보내기")
        for w in ("세션 메시지", "notify_when_idle", "지원하지 않아", "다시 보내지 않는다", "Remote Control"):
            self.assertIn(w, s, w)
    def test_when_to_read(self):                            # AC4 · AC3 앞부분
        s = item("읽는 때")
        for w in ("받음의 근거가 아니다", "턴을 한 번 끝내고"):
            self.assertIn(w, s, w)
    def test_receipt(self):                                 # AC3
        s = item("받음")
        for w in ("한 줄 답장", "받음이 아니다", "확인할 수 있을 때만"):
            self.assertIn(w, s, w)
    def test_no_resend(self):                               # AC5 · 0b618227
        s = item("다시 보내지 않는 것")
        for w in ("어느 길로도 다시 보내지 않는다", "사용자가 청할 때만", "다시 넣지 않는다", "아는 꼴", "직접 시작"):
            self.assertIn(w, s, w)
    def test_hc_reinsert(self):                             # AC6
        s = item("hc 로 다시 넣기")
        for w in ("키도 넣지 않는다", "hc 로 넣지 않는다", "확신하지 못하면", "세션 이름"):
            self.assertIn(w, s, w)
    def test_receiver(self):                                # AC8
        s = item("받는 쪽")
        for w in ("묻기 전에", "한 줄부터"):
            self.assertIn(w, s, w)
```

낱말은 설계 1 의 제안 문면에서 고른 것이다. Step 3 에서 글자를 다듬어 낱말이 바뀌면 테스트도 같은 커밋에서 함께 바꾸되, 칸마다 금지 · 걸음의 뜻을 싣는 낱말을 남긴다. 「보고」 칸의 갈래 이름과 이유 · 예시 문장은 묻지 않는다(설계 「테스트할 자리」 끝 문장).

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_peer_notice.py -v`
Expected: 일곱 케이스가 모두 FAIL — `item` 이 칸을 찾지 못한다는 `AssertionError`.

- [ ] **Step 3: 목록을 쓴다**

18줄 바로 아래(19줄 「에픽 PR 번호는…」 위)에 두 칸 들여쓴 `  - **<칸 이름>.** …` 일곱 줄을 넣는다. 내용은 설계문서 「설계 1」 의 일곱 칸 그대로이고, 거기에 두 가지를 더한다.
- 「보내기」 칸 끝: 다른 기계의 상대는 세션 메시지와 답 요청까지만 하고, 보내는 쪽이 Remote Control 에 붙어 있지 않으면 답장 주소가 없으니 답이 올 수 없다는 이유를 붙여 「확인 못 함」으로 보고한다(「설계에서 정한 것」 표 · 참고 e8c6c464 · 0b06bba3).
- 「보고」 칸: 승인 없이 만료된 상대와 이 목록이 모르는 꼴의 통지가 온 상대는 「거절이나 보류(다시 보내지 않음)」 갈래로 말한다(이 계획의 판단 · 참고 be8f664d).

「보고」 칸은 AC7 그대로다 — 갈래 다섯(받음 · 확인 못 함 · 거절이나 보류 · 전달되지 않음 · hc 로도 넣지 못함)과 「보낸 곳 기준」, hc 의 rc 9 · rc 3 · 보내기 실패는 「hc 로도 넣지 못함」, rc 0 인데 받음 근거가 없으면 「확인 못 함」. 이 칸은 테스트가 묻지 않고(갈래 이름은 묻지 않는다) Task 3 Step 5 의 최종 리뷰가 본다. AC10 — 목록과 138줄 보정 어디에도 알릴 대상 · 글의 고정 꼴 · 기다릴 시간 · `--if idle` 을 적지 않는다. 이것도 최종 리뷰가 본다.

목록 아래에 문장 하나를 둔다 — 이 목록은 알릴 대상 · 글의 꼴 · 기다릴 시간을 정하지 않고, 받는 쪽 문장은 18줄의 「자료로 읽고 사용자에게 묻는다」를 바꾸지 않는다(설계 1 끝 문단). 칸 이름 괄호의 결정 번호(D…, C…)는 싣지 않는다 — 지휘자가 읽는 글에는 내용만 둔다.

- [ ] **Step 4: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_peer_notice.py -v`
Expected: 7 tests OK.

- [ ] **Step 5: `conducting.md` 를 읽는 기존 테스트를 돌린다(AC13)**

Run: `for t in $(git grep -l conducting.md plugins/spec-distill/tests | grep -E '/test_[^/]*\.(sh|py)$'); do case "$t" in *.py) PYTHONDONTWRITEBYTECODE=1 python3 -m unittest "$t" >/dev/null 2>&1 ;; *) "$t" >/dev/null 2>&1 ;; esac; echo "$? $t"; done`
Expected: 줄마다 `0 <파일>`. 셸 테스트는 실행 비트로 shebang 셸로 돈다. 0 이 아닌 줄이 있으면 그 테스트를 단독으로 돌려 무엇을 지키는지 읽고, 목록 글자를 고쳐 맞춘다(기존 단언을 고치지 않는다). 기본 브랜치에서도 같은 테스트가 실패하면 기존 실패로 적고 넘어간다 — `git stash` 를 쓰지 않고 `git worktree add` 한 기본 브랜치 사본에서 견준다.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/references/conducting.md plugins/spec-distill/tests/test_conductor_peer_notice.py
git commit -m "feat(spec-distill): 지휘자끼리 알린 글의 받음 확인 지침 (#434)"
```

- [ ] **Step 7: 칸마다 망가뜨려 본다(AC14)**

커밋한 뒤에만 한다. 아래를 하나씩 — 바꾸고, 테스트를 돌리고, `git checkout HEAD -- plugins/spec-distill/references/conducting.md` 로 되돌리고, `git diff HEAD --stat` 가 빈 것을 본다.
- 칸 일곱 줄을 하나씩 지운다 → 그 칸의 케이스 하나만 FAIL(「보내기」 줄을 지우면 `test_list_follows_kept_sentences` 도 함께 실패하는 것은 맞다 — 첫 줄 검사다).
- 「다시 보내지 않는 것」 칸의 「어느 길로도 다시 보내지 않는다」 를 「어느 길로든 다시 보낸다」 로 → `test_no_resend` 만 FAIL.
- 「hc 로 다시 넣기」 칸의 「키도 넣지 않는다」 를 「키를 넣는다」 로 → `test_hc_reinsert` 만 FAIL.
- 양성 대조: 아무것도 바꾸지 않은 채 한 번 돌려 7 OK 를 본다(계측기가 살아 있다).

결과(바꾼 것 · 실패한 케이스)를 PR 본문용으로 남긴다. 망가뜨린 상태는 커밋하지 않는다.

### Task 2: `conductor-dispatch.md` 138줄 보정

**Files:**
- Modify: `plugins/spec-distill/references/conductor-dispatch.md:138` (줄 끝에 한 문장)
- Modify: `plugins/spec-distill/tests/test_conductor_peer_notice.py` (클래스 하나 더함)

**Interfaces:**
- Consumes: Task 1 의 테스트 파일과 그 머리(`PLUGIN`).

- [ ] **Step 1: 실패하는 테스트를 더한다**

```python
TAG_LINE = "`<hc from=…>` 꼬리표가 붙어 들어온 글은 담당자의 알림이다."

class DispatchTagLine(unittest.TestCase):
    def test_tag_line_kept_and_extended(self):              # AC9 · 2bf6c7ce
        lines = [l for l in dispatch_text().split("\n") if TAG_LINE in l]
        self.assertEqual(len(lines), 1)
        for w in ("사용자 지시로 읽지 않는다", "그 글만으로 승인", "다른 로드맵의 지휘자"):
            self.assertIn(w, lines[0], w)
```

`dispatch_text()` 는 `PLUGIN / "references" / "conductor-dispatch.md"` 를 `encoding="utf-8"` 로 읽는다.

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_peer_notice.py -v`
Expected: `test_tag_line_kept_and_extended` FAIL(「다른 로드맵의 지휘자」 없음), 나머지 7 OK.

- [ ] **Step 3: 138줄 끝에 문장을 붙인다**

기존 글자는 한 글자도 바꾸지 않고 줄 끝에 이어 쓴다: 「다른 로드맵의 지휘자가 다시 넣은 글도 이 꼬리표로 온다. 그 글은 `conducting.md` 의 다른 리더 세션 글 규칙대로 읽는다.」(설계 2 의 예 문면). 리더 쪽 다른 줄(118줄 등)은 건드리지 않는다(AC12).

- [ ] **Step 4: 통과를 본다**

Run: 같은 명령 + `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`
Expected: 8 tests OK, 셸 테스트 rc 0. `git diff HEAD -- plugins/spec-distill/references/conductor-dispatch.md` 가 138줄 하나만 바뀐 것을 보인다.

- [ ] **Step 5: 커밋하고 망가뜨려 본다**

```bash
git add plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/tests/test_conductor_peer_notice.py
git commit -m "feat(spec-distill): hc 꼬리표 글에 다른 지휘자의 글도 온다고 적기 (#434)"
```
그 뒤 붙인 문장을 지워 `test_tag_line_kept_and_extended` 만 FAIL 인 것을 보고 `git checkout HEAD --` 로 되돌린다.

### Task 3: 판 올림 · 미룸 표 · 최종 확인

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` (`"version"`)
- Modify: `plugins/spec-distill/CHANGELOG.md` (맨 위 새 머리)
- Modify: `docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md` (`## 미룸` 절 새로 — 표 칸: 항목 · 이유 · 받는 곳)

- [ ] **Step 1: 판을 올린다(AC11)**

`git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판(계획 작성 때 12.21.0)을 읽어 minor 를 하나 올린 값(예: 12.21.0 → 12.22.0)을 `plugin.json` 에 쓴다. `CHANGELOG.md` 맨 위에 `## [<그 판>] — <오늘 날짜>` 와 「호출 이름(slash 명령 · skill 이름)은 그대로다.」 · `### Added` 아래 항목 하나(지휘자끼리 알릴 때 받음을 확인하는 지침 · 138줄 꼬리표 보정)를 적는다.

- [ ] **Step 2: 미룸 표를 적는다**

설계문서 끝(`## 결정 기록` 앞)에 `## 미룸` 절을 만들고 위 「리뷰가 미룬 참고 12건의 처리」 표에서 「미룸 표에 올린다」 로 적은 넷(45aa453b · 16d16465 · 43b716fc · a86f8ade)과 최종 리뷰가 미룸 · 빠짐으로 낸 것을 한 줄씩 올린다. 받는 곳은 이슈 #434 의 후속 댓글이나 새 이슈 번호다 — 새 이슈를 만들지는 사용자에게 묻는다.

- [ ] **Step 3: 판 · 변경 확인을 돌린다**

Run: `shared/tests/test_changelog_integrity.sh && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_peer_notice.py`
Expected: 둘 다 통과.

- [ ] **Step 4: 커밋하고 PR 직전에 판을 다시 견준다**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md
git commit -m "chore(spec-distill): 판 올림 · 미룸 표 (#434)"
```
PR 을 열기 직전 `git fetch origin` 뒤 `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 판이 Step 1 에서 읽은 판과 같은지 본다. 다르면 기본 브랜치를 다시 합치고 Step 1 부터 판을 다시 정한다.

- [ ] **Step 5: 최종 전체 리뷰와 AC 보고**

가장 센 등급(`model_tier.py tier top`)의 리뷰어 하나에게 브랜치 전체 diff(`git diff origin/main...HEAD`)와 설계문서를 주고 넷을 묻는다.
- 설계문서 `## Acceptance Criteria` 의 AC1–AC14 마다 한 줄 `AC<n>: <구현됨 | 미룸 | 빠짐> — <근거>`.
- 목록 일곱 칸을 설계 1 의 칸과 줄마다 견줘, 낱말은 남았는데 뜻이 뒤집히거나 빠진 규칙이 있는가(Review Focus 3).
- 설계문서 `## 있는 것 검토` 가 고른 세 가지(세션 메시지 · 턴 끝 알림 · hc)를 그대로 썼는가, 같은 일을 하는 새 장치를 만들지 않았는가.
- 끝에서 끝: 지휘자가 이 목록만 읽고 보내기 → 통지 읽기 → 다시 넣기 → 보고까지 갈 수 있는가, 칸 사이에 어긋난 지시가 있는가.

리뷰의 AC 보고는 git 이 추적하지 않는 `.claude/spec-distill/ac-report-434.md` 에 적는다. 미룸 · 빠짐과 리뷰가 후속으로 미룬 것은 Step 2 의 `## 미룸` 표에 더하고 커밋한다.

- [ ] **Step 6: 전체 스위트를 한 번 돌리고 범위 대조를 돌린다**

전체 스위트는 머지 전 한 번이다(레포 관례). 그 뒤 PR 을 열기 전에
`python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.18.6/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/session-notice-delivery/docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/session-notice-delivery/.claude/spec-distill/ac-report-434.md`
를 돌려 경고를 사용자에게 보인다. PR 본문에는 Task 1 Step 7 · Task 2 Step 5 의 망가뜨려 보기 결과와, 설계 「테스트할 자리」 표 밖에 더한 확인(138줄 뒷부분 · 채택된 규칙 셋)의 이유를 싣는다.
