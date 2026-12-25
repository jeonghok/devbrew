# 새 세션 안내 (PR 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 끊기 좋은 자리에서 리더가 어차피 부르는 명령이 「끊고 잇기」 지시서의 경로를 한 줄로 낸다.

**Architecture:** 안내 줄을 짓는 일은 새 모듈 `resume_notice.py` 하나가 맡는다. 장부 명령 둘(`add` · `cleanup --epic`)은 끝에서 그것을 불러 표준 오류로 내고, 지난 시간 줄은 `conductor_note.py` 의 있는 함수가 끝에 경로를 붙인다. 맞추기는 그 함수를 이미 쓴다.

**Tech Stack:** Python 3.9 문법(표준 라이브러리만) · unittest

**Spec:** `docs/superpowers/specs/2026-12-23-conductor-resource-use-design.md` 의 §7 · AC19–AC22

## Global Constraints

- PR 1 이 머지된 뒤 최신 `origin/main` 에서 시작한다.
- 장부 명령의 표준 출력은 글자 하나 바꾸지 않는다. 안내는 표준 오류로 낸다.
- 줄에는 확인한 사실만 싣는다: 어느 자리인지, 장부의 살아 있는 하위 agent 수, 읽을 지시서 경로. 권하는 말은 싣지 않는다.
- 한 번의 호출에서 안내는 한 줄이다. 하위 agent 를 보낸 등록에는 내지 않는다.
- 한 시간 기준은 지난 시간 줄에만 쓰고 상수 하나로 둔다. 권하는 조건 넷은 바꾸지 않는다.
- 안내를 내지 못해도 그 명령의 종료 코드와 하는 일은 같다. 새 훅과 새 명령은 없다.
- 레포 함수는 가짜로 바꾸지 않는다. 가짜는 PATH 앞의 `hc` 하나다.

## Review Focus

- `hc` 가 멈춰 답하지 않는다 → 등록이 5초 안에 끝나고 안내만 빠진다 (Task 1 · 2)
- 기계 시계가 뒤로 가 지난 시간이 0 이하다 → 경로를 붙이지 않는다 (Task 3)
- 세션 담당자와 하위 agent 가 함께 돈다 → 수에는 하위 agent 만 든다 (Task 1)
- 같은 이름의 끝난 터미널만 있다 → 세션 담당자로 보지 않는다 (Task 1)
- 에픽 정리가 일부만 되어 종료 코드가 1 이나 3 이다 → 안내가 없다 (Task 2)

## 설계가 계획에 맡긴 것과 여기서 정한 것

| 정한 것 | 까닭 |
|---|---|
| 세션 담당자는 등록한 이름이 `hc ls` 의 살아 있는 터미널 이름에 있는 것이다 | 등록은 띄운 뒤에 하므로 그때 터미널이 있다. 맞추기의 「세션 담당자」 구간도 같은 이름으로 견준다. 장부에 새 칸을 더하지 않는다 |
| `hc` 가 없거나 읽지 못하면 등록 때 안내를 내지 않는다 | 어느 쪽인지 확인하지 못한 것이다 |
| 하위 agent 의 수는 장부 줄 가운데 그 이름이 없는 것이다. 읽지 못했으면 「모름」 이다 | 같은 근거 하나로 센다 |
| 안내를 짓는 코드는 새 모듈에 둔다 | 설계의 바꿀 파일에는 없지만, 새 책임은 새 모듈에 두라는 레포 규칙(`docs/plugin-authoring.md`)을 따른다 |

---

### Task 1: 안내 줄을 짓는 모듈 (AC19)

**Files:** Create `plugins/spec-distill/scripts/resume_notice.py` · `plugins/spec-distill/tests/test_resume_notice.py`

**Interfaces:**
- Produces:
  - `RESUME_AFTER_S = 3600` · `HC_TIMEOUT_S = 5.0` · `WORKS = ("계획", "구현", "머지 준비")`
  - `resume_doc() -> str` — `<플러그인>/references/conducting-resume.md` 의 절대경로
  - `live_names() -> Optional[Set[str]]` — `hc ls --json --all` 의 `state == "live"` 인 이름들. `hc` 가 없으면 빈 집합, 읽지 못했거나 `HC_TIMEOUT_S` 를 넘기면 `None`
  - `sent_line(row: dict, rows: List[dict]) -> Optional[str]` — 세션 담당자를 보낸 자리의 줄. 낼 것이 아니면 `None`
  - `merged_line(epic: str, rows: List[dict]) -> str`
  - `elapsed_tail(elapsed: Optional[float]) -> str` — ` · 지시서: <경로>` 또는 빈 글

줄의 꼴:

```text
[spec-distill] 자리 — 구현 담당자를 보낸 직후(A1) · 장부의 살아 있는 하위 agent 0 · 지시서: <경로>
[spec-distill] 자리 — A1 의 임시 폴더 정리를 마쳤다 · 장부의 살아 있는 하위 agent 모름 · 걸음 6 의 남은 일을 끝낸 뒤 읽을 지시서: <경로>
```

- [ ] **Step 1: 테스트를 하나씩**
  - `test_session_worker_gets_a_line` — 이름이 live 터미널에 있고 일이 `계획` · `구현` · `머지 준비` 면 줄이 있고 경로의 파일이 실제로 있다
  - `test_subagent_gets_none` · `test_finished_terminal_gets_none` · `test_other_work_gets_none`(`qg 리뷰` · `조사`)
  - `test_unreadable_hc_gets_none` — rc 1 · 깨진 JSON · 없는 `hc`
  - `test_hanging_hc_is_cut` — 30초 자는 `hc` 로 `sent_line` 이 10초 안에 `None`
  - `test_count_excludes_session_workers` — live 이름 하나와 하위 agent 둘 → `하위 agent 2`
  - `test_merged_line_says_unknown` — `hc` rc 1 → `하위 agent 모름`
  - `test_elapsed_tail_boundary` — `None` · `-5` · `3600` 은 빈 글, `3601` 은 경로가 있다
- [ ] **Step 2:** `python3 -m unittest plugins/spec-distill/tests/test_resume_notice.py` → `No module named 'resume_notice'` 로 실패
- [ ] **Step 3:** 구현하고 통과를 본다.
- [ ] **Step 4: Commit** — `feat(spec-distill): 끊기 좋은 자리의 안내 줄을 짓는다`

---

### Task 2: 장부 명령 둘이 안내를 낸다 (AC19 · AC20)

**Files:** Modify `plugins/spec-distill/scripts/conductor_ledger.py`(`c_add` · `c_cleanup_epic`) · Test `plugins/spec-distill/tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: Task 1 의 `sent_line` · `merged_line`
- Produces: 없음. 부르는 자리는 장부 쓰기와 표준 출력이 끝난 뒤 한 줄씩이다

- [ ] **Step 1: 테스트를 하나씩**
  - `test_add_session_worker_notes_on_stderr` — 표준 오류에 지시서 경로가 한 번, 표준 출력에는 없다
  - `test_add_subagent_has_no_note`
  - `test_add_stdout_is_unchanged_by_note` — 같은 등록을 `hc` 가 있을 때와 없을 때 해서 표준 출력이 같다
  - `test_cleanup_epic_notes_only_on_success` — rc 0 이면 한 줄, rc 1(살아 있는 agent) · 3(지우기 실패)이면 없다
  - `test_note_ignores_last_write_time` — 방금 쓴 장부에서도 두 자리가 낸다
  - `test_note_failure_changes_nothing` — `conducting-resume.md` 를 치운 플러그인 사본과 rc 1 인 `hc` 에서 종료 코드 · 표준 출력 · 장부가 같다
- [ ] **Step 2:** 실패 → 구현 → `test_conductor_ledger.py` 전체 통과. 모든 예외를 접는다. `ledger add` 를 기계 상태만 확인하려고 부르는 다른 절에는 닿지 않는다.
- [ ] **Step 3: Commit** — `feat(spec-distill): 담당자를 보내거나 에픽을 정리하면 이을 지시서를 알린다`

---

### Task 3: 지난 시간 줄에 경로를 붙인다 (AC19 · AC20)

**Files:** Modify `plugins/spec-distill/scripts/conductor_note.py`(`view_lines`) · Test `test_conductor_note.py` · `test_conductor_sync.py`

**Interfaces:** Consumes: Task 1 의 `elapsed_tail`

- [ ] **Step 1: 테스트를 하나씩**
  - `test_show_adds_resume_doc_after_an_hour` — 기계 상태 파일의 mtime 을 두 시간 앞으로 → 첫 줄이 `2시간 0분 · 지시서: ` 를 담는다. 59분이면 담지 않는다
  - `test_show_unknown_elapsed_has_no_doc`
  - 맞추기 `test_long_rest_shows_doc_without_anomaly` — 지난 시간 줄에 경로가 있고, 같은 상태에서 mtime 이 최근일 때와 `이상:` 줄의 수가 같다
- [ ] **Step 2:** 실패 → `view_lines` 의 지난 시간 줄 끝에 `elapsed_tail(elapsed)` 을 붙임 → 두 파일 전체 통과
- [ ] **Step 3: Commit** — `feat(spec-distill): 오래 쉬었으면 지난 시간 줄에 지시서 경로를 붙인다`

---

### Task 4: 지시서 · 판 · PR (AC22)

**Files:** Modify `plugins/spec-distill/references/conducting-resume.md` · `.claude-plugin/plugin.json` · `CHANGELOG.md`

- [ ] **Step 1:** `conducting-resume.md` 의 「끊기 좋은 자리」 에 명령이 이 파일의 경로를 내는 세 자리와, 그 줄은 사실일 뿐이고 권할지는 아래 조건 넷으로 정한다는 한 문장을 더한다. 조건과 차례는 고치지 않는다.
- [ ] **Step 2:** `git grep -ln "conducting-resume" -- 'plugins/*/tests' 'shared/tests'` 가 낸 테스트를 돌려 통과를 본다.
- [ ] **Step 3:** spec-distill 의 판을 minor 로 한 번 올리고 `CHANGELOG.md` 에 적는다. `bash shared/tests/test_changelog_integrity.sh` 통과.
- [ ] **Step 4:** 스위트 대조 → 전체 리뷰(AC19–AC22 를 AC 마다 한 줄로 보고) → `check_bundle_coverage.py --impl` 의 경고를 보인 뒤 PR 을 만든다.
- [ ] **Step 5: Commit** — `docs(spec-distill): 이어 가기 지시서에 안내가 나오는 자리를 적고 판을 올린다`

---

### Task 5: 머지 뒤에 할 일 (AC21)

**Files:** 없음 — 코드가 아닌 일이다. PR 2 가 머지된 뒤에 한다.

- [ ] **Step 1 (AC21):** 새 판으로 연 지휘 대화에서 끊기 좋은 자리의 수와 안내의 수, 본 세션과 담당자 세션을 합친 비용을 한 번 세어 PR 2 의 댓글에 남긴다. 견줄 값은 고치기 전의 「자리 100번 · 안내 3번」 이다.
