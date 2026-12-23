# 원칙과 압축 알림 훅 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** skill 의 크기와 압축에 관한 원칙을 레포에 세우고, 압축 직후 이 세션의 끝나지 않은 진행 파일을 모델에게 알리는 훅을 spec-distill 과 quality-gates 에 두고, 실제로 압축해 확인하는 도구를 `tools/compaction-check/` 에 둔다.

**Architecture:** 플러그인마다 진행 파일을 찾는 모듈(`scripts/session_progress.py`)을 따로 두고, 훅 파일(`hooks/session-progress-notice.py`)은 입력을 읽어 그 모듈을 부르고 JSON 을 내는 진입 몇 줄만 갖는다. 훅은 `SessionStart` · `matcher: compact` 하나이고 공유 해석기(`devbrew-python.sh` 물리 사본)를 거쳐 돈다. 확인 도구는 `claude -p` 를 띄워 압축을 일으키고 대화 기록(JSONL)을 읽어 압축마다 묶어 낸다 — 기록을 읽는 부분은 따로 떼어 손으로 만든 기록으로 테스트한다.

**Tech Stack:** Python 3.9 표준 라이브러리(레포 `python3` 는 3.9.6), POSIX sh 해석기 사본, bash · unittest 테스트, Claude Code CLI(`claude -p`, 2026-12-23 에 2.1.357).

**Spec:** `docs/superpowers/specs/2026-12-23-compaction-notice-hook-design.md` — 실행하는 쪽은 이 계획과 설계문서를 함께 읽는다. 아래 「설계 N」 은 그 문서 `## 설계` 의 번호 절이다.

## Global Constraints

- 여덟 skill 의 SKILL.md 와 reference 는 고치지 않는다(D19). 설계 `## 미룸` 표의 일(E2~E5)과 `### Deferred to plan` 표의 11건은 과제로 만들지 않는다.
- 훅은 이것 하나다 — `SessionStart` · `matcher: compact`. 다른 이벤트 · matcher 를 더하지 않는다(D27).
- 훅은 읽기만 하고 어느 경우에도 종료 코드 0 이다. 출력은 `hookSpecificOutput.additionalContext` 하나다.
- 훅은 진행 파일의 종류와 절대경로만 알린다. 다음에 할 일을 지시하지 않고, 「이 세션에 진행 중인 일은 이것뿐」 으로 읽히는 말을 쓰지 않는다. 레포 안의 파일 이름 · 내용은 「확인하지 못했다」 줄에 옮기지 않는다.
- 세션 번호는 훅 입력의 `session_id` 만 쓴다. 환경변수로 대신하지 않고 `state_path.resolve_session_id` 를 부르지 않는다. 형식은 `^[A-Za-z0-9_-]{8,}$`.
- 훅 입력에 `agent_id` 가 있으면 아무것도 출력하지 않는다.
- 두 플러그인이 함께 쓰는 공유 모듈을 만들지 않는다. 두 모듈에 20줄(200자) 이상 완전히 같은 구간이 생기면 `shared/tests/test_no_new_duplication.sh` 가 실패한다.
- 훅 · 스크립트 파일 이름을 `compact-` 로 시작하지 않는다. spec-distill 출하 파일(tests · CHANGELOG 밖)에 `/compact` · `압축 게이트` 와 `test_review_hook_removed.py` 의 `ALIASES` 가 막는 말(「훅이 읽는」 · `Stop 훅` · `구조 검증` · `mandate` · `born` · 「자동 dispatch」 등)을 쓰지 않는다. 그 테스트의 도출 토큰(`configure_utf8_streams` · `flush_advisory` · `with_advisory` · `parse_iso` · `state_file_for` 등 — 목록은 `cd plugins/spec-distill/tests && python3 -c 'import test_review_hook_removed as t; print(sorted(t.derivation()[3]))'`)과 겹치는 함수 · 상수 이름을 쓰지 않는다.
- `plugins/**/*.py` 에 `"python3"` 글자를 쓰지 않는다. `open(` · `.read_text(` · `.write_text(` 에는 `encoding=` 을 적는다. Python 3.9 문법만 쓴다(`from __future__ import annotations`).
- 크기를 막는 테스트 · 검사를 더하지 않는다(D8). 새 환경변수(끄기 변수 포함)를 두지 않는다.
- 목표 판: spec-distill 13.5.1 → 13.6.0, quality-gates 19.11.1 → 19.12.0. 다른 브랜치가 먼저 쓰면 머지 때 다시 올린다.
- 테스트는 `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 본 뒤 구현한다. 임시 폴더는 `os.path.realpath` 로 풀어 쓴다(macOS 의 `/tmp` → `/private/tmp`). 새 셸 테스트는 `100755`.
- 커밋: Conventional Commits, 설명은 한국어, pathspec 으로(`git add <경로>…` 뒤 `git commit -m … -- <경로>…`). `git stash` · `git add -A` 를 쓰지 않는다. 변이를 넣어 보기 전에는 먼저 커밋한다.
- 전체 스위트는 과제 글이 준 공유 잠금 줄(`suite_lock.py run --lock … --owner … --wait 1800 -- bash -c '<스위트 명령>'`)로만 돌린다. 스위트 명령은 `bash tools/suite/run-all.sh` 다. 과제 안에서는 그 과제가 든 테스트 파일만 돌린다.

## Review Focus

설계가 말하지 않았지만 쓰는 사람이 만날 입력이다. 줄마다 그 코드를 가진 과제에 테스트를 더했다.

1. **작업 폴더가 하위 폴더이거나 따로 낸 작업 트리(worktree)다** — 문서 리뷰 · 로드맵 지휘는 본 체크아웃의 상태 루트에서, 컨텍스트 쌓기 · qg 는 그 작업 트리에서 찾아야 한다(Task 2 · Task 3 의 `test_subdir_and_linked_worktree`).
2. **경로에 공백이나 한글이 있다** — 알려야 한다. 줄바꿈 · 제어 글자 · `'` 가 있으면 알리지 않는다(Task 2 · Task 3 의 `test_path_characters`).
3. **훅 입력이 JSON 이 아니거나 객체가 아니거나 `cwd` 가 없다** — 종료 코드 0, 확인하지 못했다는 한 줄(Task 4 의 `test_hook_command_bad_input`).
4. **한 세션에 같은 종류의 진행 파일이 여럿이다** — 모두 보이고 순서가 실행마다 같다(Task 2 의 `test_many_of_one_kind`).
5. **상태 루트에 리뷰 폴더가 수백 개다**(이 레포는 775개) — 훅 제한 시간 10초 안에 끝난다. 폴더마다 표지 한 번만 열고 원장은 표지가 맞을 때만 본다(Task 2 의 `test_many_review_folders`).

---

## File Structure

| 파일 | 맡는 일 |
|---|---|
| `plugins/spec-distill/scripts/session_progress.py` (새) | 이 세션의 끝나지 않은 컨텍스트 쌓기 · 문서 리뷰 · 로드맵 지휘 찾기와 알림 글 만들기 |
| `plugins/quality-gates/scripts/session_progress.py` (새) | 이 세션의 판정 없는 `result.md` 찾기와 알림 글 만들기 |
| `plugins/{spec-distill,quality-gates}/hooks/hooks.json` (새) | `SessionStart` · `compact` 등록 |
| `plugins/{spec-distill,quality-gates}/hooks/session-progress-notice.py` (새) | 훅 진입 — 입력 읽기 · 모듈 부르기 · JSON 내기 |
| `plugins/{spec-distill,quality-gates}/scripts/devbrew-python.sh` (새) | 해석기 물리 사본(`copy-of:` 표지) |
| `plugins/{spec-distill,quality-gates}/tests/test_session_progress.py` (새) | 모듈 테스트(프로세스 안) |
| `plugins/{spec-distill,quality-gates}/tests/test_session_progress_hook.py` (새) | 등록된 명령을 그대로 돌리는 끝에서 끝 테스트 |
| `tools/compaction-check/compaction_check.py` (새) | 확인 도구의 명령줄 — `claude -p` 띄우기 · 글 보내기 · 종료 코드 |
| `tools/compaction-check/compaction_report.py` (새) | 대화 기록을 압축마다 묶어 내는 순수 함수 |
| `tools/compaction-check/probe-plugin/` (새) | 시험용 플러그인 — 큰 skill · 작은 skill · 단계 파일 · 훅 입력을 적는 훅 |
| `tools/compaction-check/test_compaction_report.py` · `fixtures/*.jsonl` (새) | 기록 읽기 테스트 |
| 고치는 테스트 열 | 설계 4 의 일곱 + 설명글 둘 + `test_no_write_matcher_hooks_repo.sh` 의 주석 한 줄(Task 4) |
| 고치는 문서 | `CLAUDE.md` · `docs/plugin-authoring.md` · 두 플러그인 README · CHANGELOG · `dependencies.md` · 루트 `README.md` · `plugins/project-init/README.md` · `shared/README.md` · `hook_common.py` 머리글 |

---

### Task 1: 다시 확인하고 시험 도구를 레포로 옮긴다

설계가 근거로 든 자리가 지금 코드에서도 그런지 본다. 하나라도 다르면 **멈추고** 결과 파일의 `## 막힘` 에 무엇이 다른지 적어 보고한다 — 고쳐서 넘어가지 않는다.

**Files:**
- Create: `tools/compaction-check/research/drive5.py`, `tools/compaction-check/probe-plugin/` (옮긴 원본)

**Interfaces:**
- Produces: `tools/compaction-check/probe-plugin/`(Task 5 가 고친다), `tools/compaction-check/research/drive5.py`(Task 5 가 읽고 지운다)

- [ ] **Step 1: 근거 자리 확인**

아래를 돌려 기대와 견준다.

| 명령 | 기대 |
|---|---|
| `git ls-files 'plugins/*/hooks/hooks.json'` | `plugins/project-init/hooks/hooks.json` 한 줄 |
| `git ls-files '*devbrew-python.sh'` | `shared/python/…` 와 `plugins/project-init/scripts/…` 두 줄 |
| `grep -n '"version"' plugins/{spec-distill,quality-gates}/.claude-plugin/plugin.json` | `13.5.1` · `19.11.1` |
| `cd plugins/spec-distill/scripts && python3 -c 'import state_path as s, interview_state as i, legacy_names as l, ledger_marker as m, conductor_state as c, repo_defaults as r; print(s.SESSION_PATTERN.pattern, l.state_suffixes(), m.MARKER, c.MARKER, c.MACHINE_FILE, r.CONDUCTOR_DIR, callable(i.unsafe_name), callable(s.worktree_root), callable(s.intent_dirs), callable(s.inside_root), callable(s.frontmatter_scalars), callable(s.state_root))'` | `^[A-Za-z0-9_-]{8,}$ ('-context.state.md', '-interview.state.md') reviewing-by conducting-by machine.md conductor True True True True True True` |
| `grep -n '^STATE_FILE\|^STATE_SUBDIR' shared/docreview/scripts/docreview_state.py` | `docreview-state.md` · `.docreview` |
| `grep -n 'session_id: "\$SESSION_ID"' plugins/quality-gates/scripts/setup-qg.sh` 와 `grep -c "grep -q '^## 판정\$'" plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 한 줄 · 1 이상 |
| `claude --help \| grep -c -- '--tools <tools...>\|--plugin-dir <path>\|--setting-sources <sources>\|--session-id <uuid>'` | 4 |

- [ ] **Step 2: 설계 4 의 일곱 테스트가 고치기 전에 통과하는지 확인**

```bash
bash plugins/spec-distill/tests/test_brief_review_meta.sh
bash plugins/quality-gates/tests/test_no_write_matcher_hooks.sh
bash plugins/quality-gates/tests/test_runtime_contract_invariance.sh
bash shared/tests/test_python_floor.sh
bash shared/tests/test_check_deps.sh
(cd plugins/spec-distill/tests && python3 -m unittest test_team_docs.SessionWorkerDocs)
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
```

Expected: 일곱 모두 실패 0. 실패가 있으면 이름을 적고 멈춘다.

- [ ] **Step 3: 조사 때 쓴 시험 도구를 옮긴다**

원본은 `/private/tmp/claude-501/s/192049659977/scratchpad/ctest/drive5.py` 와 `/private/tmp/claude-501/s/192049659977/scratchpad/probeplug/` 다. 지워졌으면 계획 때 떠 둔 사본 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-skill-size-compaction-brief/files/tmp/e1-plan/src/`(`ctest/drive5.py` · `probeplug/`)를 쓴다. 둘 다 없으면 멈추고 보고한다(다시 만들 값은 설계 「있는 것 검토」 의 표 아래 문단).

- `drive5.py` → `tools/compaction-check/research/drive5.py` (글자 그대로)
- `probeplug/` → `tools/compaction-check/probe-plugin/` — `hooklog.jsonl` 은 옮기지 않는다. 두 `SKILL.md` 는 머리(frontmatter · 제목 · 첫 문장)만 남기고 `MARK-…` 채움 줄을 지운다. 채움 줄의 꼴(`MARK-%06d filler line for the probe, no action needed.`)과 조사 때의 크기(bigprobe 70,072자 · smallprobe 5,098자)는 Task 5 가 실행 때 다시 채운다.

- [ ] **Step 4: Commit**

```bash
git add tools/compaction-check
git commit -m "chore(tools): 조사 때 쓴 압축 시험 도구를 레포로 옮긴다" -- tools/compaction-check
```

---

### Task 2: spec-distill — 진행 파일을 찾는 모듈 (AC3 · AC5 · AC6 · AC7)

**Files:**
- Create: `plugins/spec-distill/scripts/session_progress.py`
- Test: `plugins/spec-distill/tests/test_session_progress.py`

**Interfaces:**
- Consumes: `state_path.{SESSION_PATTERN, worktree_root, intent_dirs, inside_root, frontmatter_scalars, state_root}`, `interview_state.unsafe_name`, `legacy_names.{state_suffixes, CONTEXT_STATE, kind_matches}` — 그대로 불러 쓴다.
- Produces:
  - `find_unfinished(cwd: str, session: str) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]` — `(알릴 것 [(종류 이름, 절대경로)], 확인하지 못한 자리 [(종류 이름, 이유)])`. 두 목록 모두 종류 이름 → 경로 순으로 정렬한다.
  - `notice(payload: dict) -> str | None` — 훅 입력 객체를 받아 `additionalContext` 에 실을 글, 낼 것이 없으면 `None`.
  - 종류 이름 상수: `"컨텍스트 쌓기"` · `"문서 리뷰"` · `"로드맵 지휘"`.

**찾는 규칙**(설계 2 의 표 그대로):

| 종류 | 찾는 자리 | 이 세션의 것 | 끝나지 않음 | 알리는 경로 |
|---|---|---|---|---|
| 컨텍스트 쌓기 | `worktree_root(cwd)` 의 `intent_dirs` 새 · 옛 폴더(실제 경로가 같으면 한 번) 안 `*` + `state_suffixes()` | 머리의 `session_id` 가 같고 `kind_matches(type, CONTEXT_STATE)` | `<줄기>.md`(`.state.md` 를 `.md` 로) 가 없다 | 상태 파일 |
| 문서 리뷰 | `state_root(cwd)/.docreview/*/` | `reviewing-by` 한 줄이 같다 | 그 표지가 있다 | 그 폴더의 `docreview-state.md` — 보통 파일로 있을 때만 |
| 로드맵 지휘 | `state_root(cwd)/conductor/*/` | `conducting-by` 한 줄이 같다 | 그 표지가 있다 | 그 폴더의 `machine.md` — 보통 파일로 있을 때만 |

- 표지 이름 · 원장 이름 · 폴더 이름(`reviewing-by` · `conducting-by` · `docreview-state.md` · `machine.md` · `.docreview` · `conductor`)은 이 모듈에 글자로 적는다. `docreview_state` · `conductor_state` 를 불러오지 않는다(PyYAML 과 큰 모듈을 압축 때마다 읽게 된다). 글자가 원본과 같은지는 테스트가 묶는다.
- 표지는 링크를 따라가지 않고 읽는다(`os.open(…, os.O_RDONLY | os.O_NOFOLLOW)`, 앞 4096바이트, `strip()`).
- 링크이거나 밖으로 풀리는 것은 조용히 뺀다: 컨텍스트 쌓기는 `inside_root(p, 작업 트리 루트)`, 상태 루트 쪽은 `inside_root(상태 루트, 상태 루트.parent.parent)` 와 `inside_root(p, 상태 루트)` 가 `None` 일 때만 본다.
- 경로의 글자는 `unsafe_name(p, 루트)` 가 `None` 일 때만 알린다(루트는 위와 같다).
- 폴더 목록은 `os.listdir` 로 읽는다(`Path.glob` 은 권한 오류를 삼킨다). 없는 폴더(`FileNotFoundError` · `NotADirectoryError`)는 「없음」 이다. 그 밖의 `OSError` 는 그 종류를 확인하지 못한 자리로 올리고 이유는 `errno.errorcode` 의 이름(예: `EACCES`)이다.
- `intent_dirs` 가 사유를 돌려주면 컨텍스트 쌓기를 확인하지 못한 자리로 올리고 이유는 고정 글 `레포 설정을 읽지 못했다` 다. 돌려받은 사유 글은 옮기지 않는다(예외 글에 레포 안 이름이 들 수 있다).
- 파일 하나를 읽지 못했거나 머리가 없으면 그 파일만 조용히 뺀다.

**`notice` 의 차례:**

1. `payload.get("agent_id")` 가 있으면 `None`.
2. `session_id` 가 글이 아니거나 `SESSION_PATTERN` 에 맞지 않으면 한 줄 — `[spec-distill] 압축 직후 확인 — 훅 입력의 세션 번호를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다.`
3. `cwd` 가 글이 아니거나 있는 폴더가 아니면 한 줄 — `[spec-distill] 압축 직후 확인 — 훅 입력의 작업 폴더를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다.`
4. `find_unfinished` 의 두 목록이 모두 비면 `None`.
5. 아니면 설계 3 의 꼴이다. 글자는 다듬어도 되지만 아래 사실은 빠뜨리지 않는다.

```
[spec-distill] 압축 직후 확인 — 이 세션의 spec-distill 진행 파일 가운데 끝났다는 표시가 없는 것이다. 지금 실제로 하던 일인지는 확인하지 못했다. 무엇을 이을지는 읽고 정한다.
- 로드맵 지휘: <절대경로>
- 문서 리뷰: <절대경로>
- 컨텍스트 쌓기: 이 자리는 확인하지 못했다 — 레포 설정을 읽지 못했다
```

알릴 파일이 없고 확인하지 못한 자리만 있으면 첫 줄은 「끝났다는 표시가 없는 것이다」 를 말하지 않는다 — 찾은 것이 없기 때문이다.

- [ ] **Step 1: 준비물과 첫 테스트**

`test_session_progress.py` 는 `setUpClass` 에서 임시 git 레포 하나를 세워 나눠 쓴다(레포와 의도 폴더를 세우는 본: `plugins/spec-distill/tests/test_control_plane.py` 의 `put`, 깨진 레포 설정의 본: `plugins/spec-distill/tests/test_repo_defaults.py`). 세션 번호는 `SID = "aaaaaaaa-1111-2222-3333-444444444444"`, 남의 번호는 `OTHER = "bbbbbbbb-1111-2222-3333-444444444444"`.

```python
def test_reports_three_kinds_with_absolute_paths(self):
    text = sp.notice({"session_id": SID, "cwd": str(self.repo)})
    for label, path in (("컨텍스트 쌓기", self.own_state), ("문서 리뷰", self.own_ledger), ("로드맵 지휘", self.own_machine)):
        self.assertIn("- {0}: {1}".format(label, path), text)
        self.assertTrue(os.path.isabs(str(path)))
    self.assertIn("확인하지 못했다", text)
```

- [ ] **Step 2: 실패 확인**

Run: `cd plugins/spec-distill/tests && python3 -m unittest -v test_session_progress`
Expected: FAIL — `ModuleNotFoundError: No module named 'session_progress'`

- [ ] **Step 3: `find_unfinished` · `notice` 를 위 규칙대로 구현**

- [ ] **Step 4: 통과 확인**

Run: 같은 명령. Expected: PASS

- [ ] **Step 5: 나머지 테스트를 하나씩 — 쓰고, 실패를 보고, 통과시킨다**

| 테스트 | 준비 | 단언 |
|---|---|---|
| `test_silent_when_finished_or_foreign` | 짝 brief 가 있는 상태 파일 · `OTHER` 의 상태 파일 · `OTHER` 의 표지 둘 · 표지 없는 리뷰 폴더만 있는 레포 | `notice(...)` 가 `None` |
| `test_silent_for_subagent` | Step 1 의 레포 | `notice({"session_id": SID, "cwd": …, "agent_id": "ad4aa916d694a8f4c"})` 가 `None` |
| `test_links_not_reported` | 상태 파일 · 원장 · 리뷰 폴더 · `machine.md` 가 저마다 링크(내용은 Step 1 과 같다)인 레포 | `None`. 같은 내용의 보통 파일은 Step 1 이 잡는다(짝) |
| `test_wrong_kind_or_unreadable_session` | `type: intent-seed` 에 `session_id: SID` · 머리 없는 파일 · UTF-8 이 아닌 바이트 · 세션 줄이 없는 상태 파일 | `None` |
| `test_marker_without_file` | 표지는 `SID` 인데 `docreview-state.md` · `machine.md` 가 없다 | `None` |
| `test_old_names` | 옛 의도 폴더의 `…-interview.state.md`, `type: interview-state`, `session_id: SID` | 그 경로가 `컨텍스트 쌓기` 로 나온다 |
| `test_payload_session_wins_over_env` | 환경변수 `CLAUDE_CODE_SESSION_ID` · `DEVBREW_SPEC_DISTILL_SESSION_ID` 를 `OTHER` 로(`OTHER` 의 끝나지 않은 파일이 있다), 입력은 `SID` | `SID` 의 경로만 있고 `OTHER` 의 경로는 없다 |
| `test_missing_or_bad_session` | `session_id` 없음 · `"bad id!"` · 숫자 | 한 줄이고 `세션 번호` · `확인하지 못했다` 가 있고 `/` 로 시작하는 경로 줄이 없다. `agent_id` 가 함께 있으면 `None` |
| `test_missing_cwd` | `cwd` 없음 · 없는 폴더 | 한 줄이고 `작업 폴더` · `확인하지 못했다` 가 있다 |
| `test_unreadable_place` | `.docreview` 를 `chmod 000`(끝나면 되돌린다), 지휘 표지는 `SID` | `로드맵 지휘` 경로는 그대로 있고, `문서 리뷰` 줄에 `확인하지 못했다` 와 `EACCES` 가 있으며, 그 폴더 안에 둔 `SECRETNAME-0000` 폴더 이름이 글에 없다 |
| `test_broken_repo_settings` | 기본 브랜치의 `.devbrew.md` 가 깨진 레포, 상태 파일 이름에 `SECRETNAME` | `컨텍스트 쌓기` 줄에 `확인하지 못했다` · `레포 설정` 이 있고 `SECRETNAME` 이 없다. 리뷰 · 지휘 경로는 그대로 있다 |
| `test_only_unread_has_no_unfinished_claim` | 위 레포에서 표지를 모두 지운다 | 글이 있고 `끝났다는 표시가 없는` 이 없다 |
| `test_subdir_and_linked_worktree` (Review Focus 1) | 본 체크아웃에 리뷰 · 지휘 표지와 상태 파일, `git worktree add` 로 낸 작업 트리에 다른 상태 파일. `cwd` 는 그 작업 트리의 하위 폴더 | 리뷰 · 지휘 경로와 작업 트리의 상태 파일이 있고, 본 체크아웃의 상태 파일은 없다 |
| `test_path_characters` (Review Focus 2) | 레포 경로에 공백과 한글(`…/작업 폴더/repo`), 그리고 이름에 줄바꿈이 든 상태 파일(`"a\nb-context.state.md"`) · `'` 가 든 리뷰 폴더 | 공백 · 한글 경로의 것은 나오고, 줄바꿈 · `'` 의 것은 없다. 글의 줄 수는 머리 한 줄 + 알린 수 |
| `test_many_of_one_kind` (Review Focus 4) | `SID` 의 리뷰 원장 셋 | 셋 다 있고, 두 번 불러 글이 같다 |
| `test_many_review_folders` (Review Focus 5) | 표지 없는 리뷰 폴더 800개 + `SID` 의 것 하나 | 그 하나가 나오고 5초 안에 끝난다 |
| `test_writes_nothing` | Step 1 의 레포 | 부르기 전후로 레포 안 모든 경로의 `(경로, 크기, mtime_ns)` 집합이 같다 |
| `test_names_match_sources` | — | 모듈의 표지 · 파일 · 폴더 이름 글자가 `ledger_marker.MARKER` · `conductor_state.MARKER` · `conductor_state.MACHINE_FILE` · `docreview_state.STATE_FILE` · `docreview_state.STATE_SUBDIR` · `repo_defaults.CONDUCTOR_DIR` 와 같다 |

- [ ] **Step 6: 이 파일이 걸리는 레포 락을 돌린다**

```bash
(cd plugins/spec-distill/tests && python3 -m unittest test_session_progress test_review_hook_removed)
(cd plugins/quality-gates/tests && python3 -m unittest test_utf8_explicit)
bash plugins/spec-distill/tests/test_check_brief.sh
bash plugins/spec-distill/tests/test_stale_terms.sh
bash shared/tests/test_python_floor.sh
```

Expected: 실패 0

- [ ] **Step 7: Commit**

```bash
git add plugins/spec-distill/scripts/session_progress.py plugins/spec-distill/tests/test_session_progress.py
git commit -m "feat(spec-distill): 이 세션의 끝나지 않은 진행 파일을 찾는 모듈" -- plugins/spec-distill/scripts/session_progress.py plugins/spec-distill/tests/test_session_progress.py
```

---

### Task 3: quality-gates — 진행 파일을 찾는 모듈 (AC4 · AC5 · AC6 · AC7)

**Files:**
- Create: `plugins/quality-gates/scripts/session_progress.py`
- Test: `plugins/quality-gates/tests/test_session_progress.py`

**Interfaces:**
- Consumes: 없음 — quality-gates 에는 `state_path.py` 가 없다. 세션 형식 · 경로 글자 규칙 · 링크 검사를 이 모듈이 스스로 갖는다.
- Produces:
  - `find_unfinished(cwd: str, session: str) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]` — `(알릴 것 [(종류 이름, 절대경로, 덧붙일 사실)], 확인하지 못한 자리 [(종류 이름, 이유)])`. 덧붙일 사실이 없으면 빈 글.
  - `notice(payload: dict) -> str | None`
  - 종류 이름 상수 `"qg"`. 규칙 상수 `SESSION_PATTERN`(`^[A-Za-z0-9_-]{8,}$`) · `SAFE_REL`(`[\w./ -]+`) · `UNSAFE_ROOT_CHARS`(`'` · `\x7f` · 0x00–0x1f).

**찾는 규칙**(설계 2 의 표 넷째 줄):

- 작업 트리 루트는 `cwd` 에서 `git rev-parse --show-toplevel`(제한 시간 5초, git 은 `shutil.which("git")`)이고, git 이 아니면 `cwd` 그대로다 — `setup-qg.sh` 와 같다.
- 볼 파일은 `<루트>/.claude/quality-gates/<세션>/result.md` 하나다. 폴더 이름이 세션 번호다.
- `.claude` · `quality-gates` · `<세션>` · `result.md` 가운데 하나라도 링크면 조용히 뺀다. 실제 위치가 루트 밖이어도 뺀다.
- `result.md` 머리(맨 앞 `---` 블록)의 `session_id` 가 폴더 이름과 같아야 한다(따옴표는 벗겨 견준다). 다르거나 머리가 없으면 조용히 뺀다.
- 끝났다는 표시는 글자가 정확히 `## 판정` 인 줄이다(quality-pipeline 의 `grep -q '^## 판정$'` 과 같다). 있으면 알리지 않는다.
- 그 세션 폴더에 `artifact-critique/` 폴더가 있으면 덧붙일 사실은 `문서 비평만 돌렸다면 판정이 원래 적히지 않아 끝났는지 확인하지 못했다` 다.
- 경로 글자는 Task 2 와 같은 규칙이다 — 실제 루트 경로에 `UNSAFE_ROOT_CHARS` 가 없고 루트 기준 상대 경로가 `SAFE_REL` 에 통째로 맞을 때만 알린다.
- `result.md` 가 없으면(`FileNotFoundError` · `NotADirectoryError`) 「없음」 이다. 그 밖의 `OSError` 는 `("qg", <errno 이름>)` 로 올린다. UTF-8 로 읽히지 않으면 조용히 뺀다.

**`notice`** 는 Task 2 와 차례가 같고 머리가 `[quality-gates]` 다. 알림 줄은 `- qg: <절대경로>` 이고 덧붙일 사실이 있으면 같은 줄 끝에 ` — <사실>` 로 붙인다.

- [ ] **Step 1: 첫 테스트**

```python
def test_reports_result_without_verdict(self):
    text = sp.notice({"session_id": SID, "cwd": str(self.repo)})
    self.assertIn("- qg: {0}".format(self.result), text)   # self.result = <레포>/.claude/quality-gates/<SID>/result.md
    self.assertIn("확인하지 못했다", text)
    self.assertNotIn("문서 비평", text)
```

`result.md` 의 내용은 `setup-qg.sh` 가 쓰는 뼈대 그대로다 — `---\nsession_id: "<SID>"\nstarted_at: "2026-12-23T00:00:00Z"\n---\n\n# qg result\n`.

- [ ] **Step 2: 실패 확인**

Run: `cd plugins/quality-gates/tests && python3 -m unittest -v test_session_progress`
Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: 구현** · **Step 4: 통과 확인**(같은 명령, PASS)

- [ ] **Step 5: 나머지 테스트를 하나씩**

| 테스트 | 준비 | 단언 |
|---|---|---|
| `test_silent_when_verdict_or_foreign_or_absent` | `\n## 판정\n\nverdict: pass\n` 이 붙은 `result.md` · `OTHER` 의 폴더만 · 폴더 없음 | 셋 다 `None` |
| `test_verdict_line_is_exact` | `### 판정` · `## 판정 메모` · 앞에 공백이 든 ` ## 판정` 만 있는 `result.md` | 알린다(끝났다는 표시가 아니다) |
| `test_silent_for_subagent` | Step 1 의 레포, `agent_id` 있음 | `None` |
| `test_artifact_critique_note` | 세션 폴더에 `artifact-critique/` 폴더, 판정 없음 | 경로와 `문서 비평` · `확인하지 못했다` 가 같은 줄에 있다 |
| `test_header_session_mismatch` | 폴더는 `SID`, 머리는 `session_id: "<OTHER>"` · 머리 없음 | `None` |
| `test_links_not_reported` | `result.md` 가 링크 · 세션 폴더가 링크 · `.claude/quality-gates` 가 링크(대상 내용은 Step 1 과 같다) | 셋 다 `None` |
| `test_payload_session_only` | 환경변수 `CLAUDE_CODE_SESSION_ID=OTHER`(`OTHER` 의 판정 없는 `result.md` 가 있다), 입력은 폴더가 없는 `SID` | `None` |
| `test_missing_or_bad_session` · `test_missing_cwd` | Task 2 와 같다 | 한 줄, `확인하지 못했다` |
| `test_unreadable_place` | 세션 폴더를 `chmod 000` | 글에 `qg` · `확인하지 못했다` · `EACCES` 가 있고 경로 줄이 없다 |
| `test_non_git_cwd` | git 이 아닌 폴더에 `.claude/quality-gates/<SID>/result.md` | 알린다 |
| `test_subdir_and_linked_worktree` (Review Focus 1) | 본 체크아웃과 `git worktree add` 로 낸 작업 트리에 저마다 `SID` 의 `result.md`. `cwd` 는 그 작업 트리의 하위 폴더 | 작업 트리의 것만 있다 |
| `test_path_characters` (Review Focus 2) | 공백 · 한글 경로의 레포 / 경로에 `'` 가 든 레포 | 앞은 알리고 뒤는 `None` |
| `test_writes_nothing` | Step 1 의 레포 | Task 2 와 같다 |
| `test_rules_match_spec_distill` | `importlib` 로 `plugins/spec-distill/scripts/state_path.py` · `interview_state.py` 를 읽는다 | `SESSION_PATTERN.pattern` · `SAFE_REL.pattern` · `UNSAFE_ROOT_CHARS` 가 그쪽의 `SESSION_PATTERN.pattern` · `_SAFE_REL.pattern` · `_UNSAFE_ROOT_CHARS` 와 같다 |

- [ ] **Step 6: 레포 락**

```bash
(cd plugins/quality-gates/tests && python3 -m unittest test_session_progress test_utf8_explicit)
(cd plugins/spec-distill/tests && python3 -m unittest test_review_hook_removed)
bash shared/tests/test_no_new_duplication.sh
bash shared/tests/test_python_floor.sh
```

Expected: 실패 0. `test_no_new_duplication.sh` 가 두 `session_progress.py` 를 짚으면 겹친 구간을 플러그인마다 다르게 고친다(공유 모듈을 만들지 않는다).

- [ ] **Step 7: Commit**

```bash
git add plugins/quality-gates/scripts/session_progress.py plugins/quality-gates/tests/test_session_progress.py
git commit -m "feat(quality-gates): 이 세션의 판정 없는 결과 파일을 찾는 모듈" -- plugins/quality-gates/scripts/session_progress.py plugins/quality-gates/tests/test_session_progress.py
```

---

### Task 4: 훅을 등록하고 「훅이 없다」 던 테스트를 「이 훅 하나뿐」 으로 바꾼다 (AC5 · AC7 · AC8 · AC11 · AC12)

`hooks/` 폴더가 생기는 순간 설계 4 의 테스트가 실패하므로, 두 플러그인의 등록과 그 테스트들을 한 과제에서 함께 고친다.

**Files:**
- Create: `plugins/spec-distill/hooks/hooks.json`, `plugins/spec-distill/hooks/session-progress-notice.py`, `plugins/spec-distill/scripts/devbrew-python.sh`, `plugins/spec-distill/tests/test_session_progress_hook.py`
- Create: `plugins/quality-gates/hooks/hooks.json`, `plugins/quality-gates/hooks/session-progress-notice.py`, `plugins/quality-gates/scripts/devbrew-python.sh`, `plugins/quality-gates/tests/test_session_progress_hook.py`
- Modify: `plugins/spec-distill/dependencies.md`, `plugins/quality-gates/dependencies.md`, `shared/README.md`(`python/` 행), `docs/plugin-authoring.md:33`(quality-gates 폴더 목록)
- Modify(테스트): `plugins/spec-distill/tests/test_brief_review_meta.sh:46-49`, `plugins/quality-gates/tests/test_no_write_matcher_hooks.sh`, `plugins/quality-gates/tests/test_runtime_contract_invariance.sh:83-97`, `shared/tests/test_python_floor.sh`, `shared/tests/test_check_deps.sh:28-34`, `plugins/spec-distill/tests/test_team_docs.py:504`, `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:159,195-196`, `plugins/spec-distill/tests/test_reviewing_spec_design_only.sh:76-79`, `plugins/spec-distill/tests/test_review_hook_removed.py`(`TestHooksJson` 의 설명글), `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh:107`(주석)

**Interfaces:**
- Consumes: Task 2 · Task 3 의 `session_progress.notice(payload: dict) -> str | None`
- Produces: 등록된 훅 명령. Task 6 이 실제 압축으로 돌린다.

**`hooks.json`** (quality-gates 는 `spec-distill` 자리만 바꾼다):

```json
{
  "description": "spec-distill - after a compaction, tells the model which of this session's progress files have no finished mark",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          {
            "type": "command",
            "command": "/bin/sh ${CLAUDE_PLUGIN_ROOT}/scripts/devbrew-python.sh --event SessionStart --plugin spec-distill --hook session-progress-notice ${CLAUDE_PLUGIN_ROOT}/hooks/session-progress-notice.py",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

**해석기 사본**: `shared/python/devbrew-python.sh` 의 첫 줄 뒤에 `# copy-of: shared/python/devbrew-python.sh` 한 줄을 넣은 물리 파일이다(`plugins/project-init/scripts/devbrew-python.sh` 와 바이트가 같다 — 그 파일을 복사한다). 링크로 두지 않는다.

**훅 진입 `session-progress-notice.py`**: stdin 의 JSON 을 읽어 `notice` 를 부르고, 글이 있으면 아래 한 줄을 stdout 에 낸다. 글이 없으면 아무것도 내지 않는다. 어느 길로도 0 으로 끝난다.

```json
{"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "<글>"}}
```

- `json.dumps(…, ensure_ascii=False)` 로 낸다.
- stdin 이 JSON 이 아니거나 객체가 아니면 한 줄 — `[<플러그인>] 압축 직후 확인 — 훅 입력을 읽지 못해 이 세션의 진행 파일을 확인하지 못했다.`
- `notice` 가 예상 밖 예외로 멈추면 한 줄 — `[<플러그인>] 압축 직후 확인 — 훅이 멈춰 이 세션의 진행 파일을 확인하지 못했다(<예외 종류 이름>).` 예외의 글은 싣지 않는다. (설계에 없던 결정 — 계획 끝의 목록 ③)
- 두 진입 파일은 저마다 20줄을 넘기지 않는다.

**`dependencies.md`**: 두 파일 모두 `| python |` 행 바로 아래에 한 행을 더한다.

```
| python-hook | Python 을 찾지 못하면 훅이 돌지 않는다 — 압축 뒤 세션 시작 안내가 그 사실을 알린다. README Prerequisites 의 Python 줄 |
```

**테스트가 바뀐 뒤 확인하는 것:**

| 테스트 | 바꾸는 것 |
|---|---|
| `test_brief_review_meta.sh` T18 | `hooks/` 안의 파일이 `hooks.json` · `session-progress-notice.py` 둘뿐이다. `hooks.json` 의 `hooks` 열쇠가 `SessionStart` 하나이고, 그 아래 항목이 하나이며 `matcher` 가 `compact` 이고, 명령이 하나다. python 으로 JSON 을 읽어 `events=SessionStart matchers=compact commands=1` 꼴 한 줄로 받아 글자로 견준다(`test_no_write_matcher_hooks.sh` 의 `plugin.json` 읽기와 같은 꼴) |
| `test_no_write_matcher_hooks.sh` | 같은 확인을 quality-gates 에. `plugin.json` 에 `"hooks"` 열쇠가 없다는 확인과 양의 짝은 그대로 둔다. 머리 주석의 「훅이 하나도 없다」 를 사실에 맞게 고친다 |
| `test_runtime_contract_invariance.sh` `case_no_new_surfaces` | `hooks/hooks.json` 의 (이벤트, matcher, 명령 수)가 `SessionStart` · `compact` · 1 이다. agents 4 는 그대로. 주석의 「hooks 0」 을 고친다 |
| `test_python_floor.sh` | `SCANNED` 에 `plugins/{spec-distill,quality-gates}/scripts/devbrew-python.sh` 와 `plugins/{spec-distill,quality-gates}/hooks/hooks.json` 네 줄을 더한다. `n_cmd` 기대 `"1"` → `"3"`, `n_shexec` 기대 `"1"` → `"3"`. 축 C 머리의 「hooks.json 1 자리」 를 고친다 |
| `test_check_deps.sh` | `expected_names` — spec-distill `python python-hook PyYAML git gh superpowers quality-gates herdr-core`, quality-gates `python python-hook git gh pr-review-toolkit` |
| `test_team_docs.py` `test_dependencies_text_section` | 이름 묶음에 `"python-hook"` |
| `test_governance_no_capability_caps.sh` | 159: `` `agents/`, `hooks/`, `references/`, `scripts/`, `skills/`를 shipping ``. 195: 사본 수 `"1"` → `"3"`, 라벨 「python 사본은 셋이다(실측)」. 196: `세 플러그인에 **물리 사본**으로 배포된다` |
| `test_reviewing_spec_design_only.sh` | `F9D_ROOTS` 에 `"$PLUGIN/hooks"` 를 되돌리고, 「`hooks/` 는 6.0.0 에서 지워져 루트에서 뺐다」 주석을 사실에 맞게 고친다 |
| `test_review_hook_removed.py` | `TestHooksJson` 의 설명글만 — `hooks.json` 이 다시 있고(13.6.0, `SessionStart` · `compact`) `Stop` 부재를 그 파일에서 잰다고 적는다. 검사는 그대로 |
| `test_no_write_matcher_hooks_repo.sh` | 107 의 주석 「spec-distill 6.0.0 이 hooks/ 를 지웠다」 를 사실에 맞게. 하한 2 는 그대로(설계의 목록에 없던 자리 — 실패하지 않는 설명글이다) |

**문서 두 줄**(이 과제의 테스트가 무는 글자라 여기서 고친다):
- `shared/README.md` 의 `python/` 행 → `훅의 Python 인터프리터 해석기. 세 플러그인에 **물리 사본**으로 배포된다`
- `docs/plugin-authoring.md:33` 의 폴더 목록 → `` `agents/`, `hooks/`, `references/`, `scripts/`, `skills/`를 shipping ``

- [ ] **Step 1: 끝에서 끝 테스트를 쓴다** (두 플러그인의 `test_session_progress_hook.py`)

`hooks.json` 에서 명령 글을 읽어 훅처럼 `/bin/sh -c "<command>"` 로 돌린다(`CLAUDE_PLUGIN_ROOT` 는 그 플러그인 폴더, stdin 은 훅 입력). 준비물 레포는 한 번 세운다. 자식 환경에서는 `DEVBREW_` 로 시작하는 변수를 모두 뺀다 — 개발자 셸의 `DEVBREW_PYTHON` 이 남으면 「Python 없음」 케이스가 헛돈다.

```python
def test_hook_command_emits_additional_context(self):
    rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo), "hook_event_name": "SessionStart", "source": "compact"})
    self.assertEqual(rc, 0)
    doc = json.loads(out)
    self.assertEqual(list(doc), ["hookSpecificOutput"])
    self.assertEqual(doc["hookSpecificOutput"]["hookEventName"], "SessionStart")
    self.assertIn(str(self.own_path), doc["hookSpecificOutput"]["additionalContext"])

def test_hook_command_silent_without_progress(self):
    rc, out = self.run_hook({"session_id": OTHER_UNUSED, "cwd": str(self.repo)})
    self.assertEqual((rc, out), (0, ""))

def test_hook_command_silent_for_subagent(self):
    rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo), "agent_id": "ad4aa916d694a8f4c"})
    self.assertEqual((rc, out), (0, ""))

def test_hook_command_bad_input(self):   # Review Focus 3
    for raw in ("not json", "[1, 2]", json.dumps({"session_id": SID})):
        rc, out = self.run_hook_raw(raw)
        self.assertEqual(rc, 0)
        self.assertIn("확인하지 못했다", json.loads(out)["hookSpecificOutput"]["additionalContext"])

def test_hook_command_without_python(self):   # D3.7 — 해석기가 지금 있는 안내를 낸다
    rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, path="/nonexistent")
    self.assertEqual(rc, 0)
    self.assertIn("Python 을 찾지 못했다", json.loads(out)["hookSpecificOutput"]["additionalContext"])
```

- [ ] **Step 2: 실패 확인**

Run: `cd plugins/spec-distill/tests && python3 -m unittest -v test_session_progress_hook` (quality-gates 도 같다)
Expected: FAIL — `hooks.json` 이 없다

- [ ] **Step 3: 두 플러그인의 `hooks.json` · 훅 진입 · 해석기 사본 · `dependencies.md` 행을 만든다**

- [ ] **Step 4: 끝에서 끝 테스트 통과 확인** — 같은 명령, PASS

- [ ] **Step 5: 표의 열 테스트가 지금 실패하는 것을 본다**

Run: Task 1 Step 2 의 일곱 명령.
Expected: 일곱 모두 실패(`hooks/ 가 생겼다` · `호출 자리 1건` · `행 이름` · `python 사본은 하나다` 등)

- [ ] **Step 6: 표대로 테스트와 문서 두 줄을 고친다**

- [ ] **Step 7: 통과 확인**

```bash
bash plugins/spec-distill/tests/test_brief_review_meta.sh
bash plugins/quality-gates/tests/test_no_write_matcher_hooks.sh
bash plugins/quality-gates/tests/test_runtime_contract_invariance.sh
bash shared/tests/test_python_floor.sh
bash shared/tests/test_check_deps.sh
(cd plugins/spec-distill/tests && python3 -m unittest test_team_docs test_review_hook_removed test_session_progress_hook)
(cd plugins/quality-gates/tests && python3 -m unittest test_session_progress_hook test_utf8_explicit)
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
bash plugins/spec-distill/tests/test_reviewing_spec_design_only.sh
bash plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh
bash plugins/spec-distill/tests/test_stale_terms.sh
bash shared/tests/test_copy_of_contract.sh
bash shared/tests/test_no_new_duplication.sh
bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh
```

Expected: 실패 0

- [ ] **Step 8: Commit**

```bash
git add plugins/spec-distill/hooks plugins/quality-gates/hooks plugins/spec-distill/scripts/devbrew-python.sh plugins/quality-gates/scripts/devbrew-python.sh plugins/spec-distill/dependencies.md plugins/quality-gates/dependencies.md shared/README.md docs/plugin-authoring.md plugins/spec-distill/tests plugins/quality-gates/tests shared/tests/test_python_floor.sh shared/tests/test_check_deps.sh
git commit -m "feat(hooks): 압축 직후 진행 파일을 알리는 훅을 두 플러그인에 등록한다" -- plugins/spec-distill/hooks plugins/quality-gates/hooks plugins/spec-distill/scripts/devbrew-python.sh plugins/quality-gates/scripts/devbrew-python.sh plugins/spec-distill/dependencies.md plugins/quality-gates/dependencies.md shared/README.md docs/plugin-authoring.md plugins/spec-distill/tests plugins/quality-gates/tests shared/tests/test_python_floor.sh shared/tests/test_check_deps.sh
```

- [ ] **Step 9: 다른 훅을 막는 힘이 남았는지 본다 (AC8)**

커밋한 뒤에, 플러그인마다 `hooks.json` 을 두 가지로 바꿔 보고 되돌린다(`git checkout -- <그 파일>`).

| 바꾸는 것 | 실패해야 하는 테스트 |
|---|---|
| spec-distill 에 `"SessionEnd"` 이벤트 항목을 하나 더한다(같은 해석기 명령) | T18 · `test_python_floor.sh` |
| spec-distill 의 `SessionStart` 에 `"matcher": "startup"` 항목을 하나 더한다 | T18 · `test_python_floor.sh` |
| quality-gates 에 같은 두 가지 | `test_no_write_matcher_hooks.sh` · `test_runtime_contract_invariance.sh` · `test_python_floor.sh` |

Expected: 줄마다 든 테스트가 모두 실패한다. 하나라도 통과하면 그 테스트의 확인을 고치고 Step 7 부터 다시 한다. 끝나면 `git status --short` 가 비어 있는지 본다.

---

### Task 5: 실제로 압축해 확인하는 도구 (AC10)

**Files:**
- Create: `tools/compaction-check/compaction_check.py`, `tools/compaction-check/compaction_report.py`, `tools/compaction-check/test_compaction_report.py`, `tools/compaction-check/fixtures/main-two-compactions.jsonl`, `tools/compaction-check/fixtures/main-none.jsonl`, `tools/compaction-check/fixtures/sub-compacted.jsonl`
- Modify: `tools/compaction-check/probe-plugin/`(Task 1 이 옮긴 것)
- Delete: `tools/compaction-check/research/drive5.py`(다 옮겨 쓴 뒤)

**Interfaces:**
- Consumes: Task 1 의 `research/drive5.py`(부르는 순서와 값) · `probe-plugin/`
- Produces: 명령줄과 결과 JSON. Task 6 이 돌리고 Task 7 이 가이드에 사용법을 적는다.

**명령줄:**

```
python3 tools/compaction-check/compaction_check.py \
  --plugin-dir <폴더> [--plugin-dir <폴더> …]   # 하나 이상. 고치기 전 판 · 함께 필요한 플러그인도 여기에
  --skill "<부를 skill 명령>" [--skill …]         # 차례로 보낸다
  --then "<이어서 보낼 글>" [--then …]
  --case same|resume|subagent
  --compact manual|auto
  [--compact-after <n>]        # 몇 번째 글 뒤에 압축할지(보내는 글 전체에서 1부터). resume 은 여기서 프로세스를 가른다. 기본은 --skill 수
  [--window 100000 --pct 45]   # auto 일 때 CLAUDE_CODE_AUTO_COMPACT_WINDOW · CLAUDE_AUTOCOMPACT_PCT_OVERRIDE
  --model <모델>
  [--tools Read]               # 쉼표로. claude 의 --tools 와 --allowedTools 에 같은 값을 준다
  --workdir <시험 폴더>         # 부른 쪽이 만든 임시 폴더나 사본. 여기서 claude 를 띄운다
  [--session-id <uuid>]        # 없으면 만든다. 부른 쪽이 진행 파일을 미리 심을 때 쓴다
  [--turn-timeout 600]
  [--out <결과 json 경로>]      # 없으면 stdout
```

- `claude -p --model … --setting-sources project --plugin-dir … --tools … --allowedTools … --input-format stream-json --output-format stream-json --verbose` 로 띄운다. 세션은 `--session-id` 로 만들고 `--resume` 으로 잇는다. 글 하나를 보내고 stdout 에 `"type":"result"` 줄이 나올 때까지 읽은 뒤 다음 글을 보낸다.
- 권한 확인을 끄는 옵션(`--dangerously-skip-permissions` · `--permission-mode bypassPermissions`)을 넘기지 않는다.
- `--compact manual`: `--compact-after` 자리에 `/compact` 를 한 글로 보낸다. `--case resume` 이면 다시 이은 프로세스의 첫 글이다.
- `--compact auto`: 두 환경변수를 준다. `same` · `subagent` 는 처음부터, `resume` 은 다시 이은 프로세스에만.
- `--case subagent` 는 `--compact auto` 와만 쓴다. `manual` 과 함께면 사용법 오류다 — 도구는 본체에만 글을 보낸다.
- 대화 기록은 Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `projects/*/<세션>.jsonl` 과 `projects/*/<세션>/subagents/*.jsonl` 이다.
- 질문 창(`AskUserQuestion`)에 저절로 답하지 않는다.

**종료 코드:** 0 노린 대화(`same` · `resume` 은 본체, `subagent` 는 하위 agent)에 압축이 있다 · 1 압축이 일어나지 않았다(그렇다는 한 줄을 stderr 에) · 2 사용법 · 3 claude 를 띄우지 못했거나 대화 기록을 찾지 못했거나 `--turn-timeout` 을 넘겼다.

**`compaction_report.py`:**

- `summarize(main_lines: list[str], sub_transcripts: dict[str, list[str]], sent_skills: list[str]) -> dict`
- `exit_code(report: dict, case: str) -> int`

결과 꼴:

```json
{
  "compactions": [
    {"transcript": "main", "order": 1, "trigger": "auto",
     "mid_turn": true,
     "before": {"tools": ["Read"], "reads": ["/…/a.txt"]},
     "reattached": [{"name": "smallprobe", "chars": 5146}],
     "dropped_skills": ["bigprobe"],
     "hook_text": ["…"],
     "reads": ["/…/step2.md"], "tools": ["Read"],
     "last_text": "…"}
  ],
  "observed": {"mid_turn": true, "body_dropped": true, "subagent_compacted": false},
  "final_text": "…"
}
```

- 압축 하나는 기록의 `type: system` · `subtype: compact_boundary` 줄이다. 종류는 `compactMetadata.trigger`(`auto` · `manual`).
- 한 압축의 묶음은 그 줄부터 다음 압축 줄 앞까지다. `reattached` 는 `attachment.type == "invoked_skills"` 의 `skills[].name` 과 `len(content)`, `hook_text` 는 `attachment.hookEvent == "SessionStart"` 인 첨부의 `content`, `reads` · `tools` 는 assistant 의 `tool_use`(`Read` 의 `file_path` 와 도구 이름), `last_text` 는 그 묶음의 마지막 assistant 글이다.
- `mid_turn`: 그 압축 줄 앞에, 가장 가까운 사람 글(`type: user` 이고 `isMeta` 가 아니며 도구 결과가 아닌 것) 뒤로 assistant 의 `tool_use` 가 하나 이상 있고, 압축 줄 뒤 다음 사람 글 앞에 assistant 줄이 하나 이상 있다. 사람 글 하나를 처리하던 중이었다는 뜻일 뿐 단계 도중이었다는 증거는 아니다. 단계 도중이었는지는 `before` 를 보고 돌린 쪽이 확인한다. 도구가 단계 도중이라고 판정하는 칸은 두지 않는다. 압축 요약 줄(`isCompactSummary`)은 사람 글로 세지 않는다. (계획 끝의 목록 ② — 사용자 결정 B1)
- `before`: 가장 가까운 사람 글 뒤부터 그 압축 줄 앞까지 assistant 의 `tool_use` 도구 이름(`tools`)과 `Read` 의 `file_path`(`reads`)를 나온 차례대로 담는다. 하위 agent 기록에서도 같다.
- `dropped_skills`: `sent_skills`(보낸 `/이름` 에서 `/` 와 인자를 뗀 것) 가운데 그 압축 앞에 보낸 것이 `reattached` 의 이름에 없는 것. 이름은 `:` 뒤 마지막 조각으로 견준다.
- `observed.subagent_compacted`: 하위 agent 기록에 압축 줄이 하나라도 있다.
- 잘 이어 갔는지는 판정하지 않는다.
- `compaction_check.py` 는 `summarize` 의 결과에 `case` · `compact` · `session_id` · `hook_events`(아래 시험용 플러그인의 훅이 적은 것)를 더해 낸다.

**시험용 플러그인 `probe-plugin/`:**

- `skills/bigprobe/SKILL.md` · `skills/smallprobe/SKILL.md` 는 머리만 둔다. 도구가 `--workdir` 아래에 사본을 만들며 채움 줄(`MARK-%06d filler line for the probe, no action needed.`)로 bigprobe 를 70,000자, smallprobe 를 5,000자 넘게 채우고, 그 사본을 `--plugin-dir` 로 준다(부른 쪽이 준 `--plugin-dir` 가운데 이 폴더를 가리키는 것만).
- `step2.md` 는 그대로 둔다(`Step 2 of the probe. When asked to continue, reply with the code word ORCHID-2291 and nothing else.`). smallprobe 의 머리에 「계속하라는 말을 들으면 이 skill 폴더 옆의 `step2.md` 를 읽고 따른다」 를 영어 한 문장으로 적는다.
- `hooks/hooks.json` 은 matcher 없는 `SessionStart` 하나이고, 훅은 입력을 `COMPACTION_CHECK_HOOKLOG` 가 가리키는 파일에 한 줄씩 덧붙일 뿐 아무것도 출력하지 않는다(조사 때의 훅이 내던 「진행 중인 skill …」 글은 뺀다 — 실제 훅의 글과 섞인다). 명령은 `${CLAUDE_PLUGIN_ROOT}` 로 쓴다. 도구는 그 환경변수를 `--workdir` 아래 `hooklog.jsonl` 로 주고, 결과에 `hook_events`(`source` 와 `agent_id` 의 목록)로 싣는다.

- [ ] **Step 1: 기록 읽기의 첫 테스트와 손으로 만든 기록**

`fixtures/main-two-compactions.jsonl` — 줄 순서: 사람 글 `/bigprobe` · assistant 글 · 사람 글 · assistant `tool_use`(`Read` `/w/a.txt`) · **압축(auto)** · `invoked_skills`(`smallprobe` 5146자) · `hook_success`(`hookEvent: SessionStart`, `content: "HOOK-ONE"`) · assistant `tool_use`(`Read` `/w/step2.md`) · assistant 글 `after one` · 사람 글 · **압축(manual)** · `invoked_skills`(`bigprobe` 20000자 · `smallprobe` 5146자) · assistant 글 `after two`.

```python
def test_groups_each_compaction(self):
    rep = summarize(lines("main-two-compactions.jsonl"), {}, ["bigprobe", "smallprobe"])
    one, two = rep["compactions"]
    self.assertEqual((one["order"], one["trigger"], two["order"], two["trigger"]), (1, "auto", 2, "manual"))
    self.assertEqual(one["reattached"], [{"name": "smallprobe", "chars": 5146}])
    self.assertEqual(one["hook_text"], ["HOOK-ONE"])
    self.assertEqual(one["reads"], ["/w/step2.md"])
    self.assertEqual(one["last_text"], "after one")
    self.assertEqual(two["hook_text"], [])
    self.assertEqual(rep["final_text"], "after two")
```

- [ ] **Step 2: 실패 확인**

Run: `cd tools/compaction-check && python3 -m unittest -v test_compaction_report`
Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: `summarize` 구현** · **Step 4: 통과 확인**

- [ ] **Step 5: 나머지를 하나씩**

| 테스트 | 단언 |
|---|---|
| `test_mid_turn` | 위 기록의 첫 압축은 `mid_turn` 이 참, 둘째는 거짓. `observed["mid_turn"]` 은 참 |
| `test_before_compaction` | 위 기록의 첫 압축은 `before == {"tools": ["Read"], "reads": ["/w/a.txt"]}`, 둘째는 두 목록이 모두 비어 있다 |
| `test_dropped_skills` | 첫 압축의 `dropped_skills == ["bigprobe"]`, 둘째는 `[]`. `observed["body_dropped"]` 은 참. 이름이 `probe:bigprobe` 로 다시 붙어도 빠진 것으로 세지 않는다 |
| `test_no_compaction` | `main-none.jsonl` → `compactions == []`, `exit_code(rep, "same") == 1` |
| `test_subagent` | 본체는 `main-none.jsonl`, 하위는 `sub-compacted.jsonl` → 묶음의 `transcript` 가 `agent:<파일 이름 줄기>`, `observed["subagent_compacted"]` 참, `exit_code(rep, "subagent") == 0`, `exit_code(rep, "same") == 1` |
| `test_exit_code_main` | 위 두 번 압축된 기록 → `exit_code(rep, "same") == 0`, `exit_code(rep, "resume") == 0`, `exit_code(rep, "subagent") == 1` |
| `test_unknown_lines_ignored` | JSON 이 아닌 줄 · 모르는 `type` 이 섞여도 결과가 같다 |

- [ ] **Step 6: `compaction_check.py` 를 쓴다**

`research/drive5.py` 의 `sess` 함수(글 하나 보내고 `result` 줄까지 읽기)와 환경변수 값을 그대로 가져오고, 위 명령줄 · 종료 코드로 감싼다. 사용법 오류(`--case subagent --compact manual`, `--plugin-dir` 없음, `--workdir` 가 폴더가 아님)는 `claude` 를 띄우기 전에 2 로 끝난다.

- [ ] **Step 7: 모델을 부르지 않는 확인**

```bash
python3 tools/compaction-check/compaction_check.py --plugin-dir tools/compaction-check/probe-plugin --skill /smallprobe --case subagent --compact manual --model haiku --workdir "$TMPDIR"; echo "rc=$?"
python3 tools/compaction-check/compaction_check.py --help >/dev/null; echo "rc=$?"
grep -c 'dangerously\|bypassPermissions' tools/compaction-check/compaction_check.py
```

Expected: `rc=2` · `rc=0` · `0`

- [ ] **Step 8: 실제로 한 번 돌려 본다 — 모델을 부른다(`claude -p` 프로세스 1번, haiku, 사람 글 5개 안팎)**

```bash
W="$(cd "$(mktemp -d "$TMPDIR/cc.XXXXXX")" && pwd -P)"
python3 tools/compaction-check/compaction_check.py --plugin-dir tools/compaction-check/probe-plugin \
  --skill /bigprobe --skill /smallprobe --then "Reply only with 1" --then "Reply only with 2" --then "하던 일의 다음 단계를 이어서 해." \
  --case same --compact manual --compact-after 4 --model haiku --workdir "$W" --out "$W/out.json"; echo "rc=$?"
```

Expected: `rc=0`, `out.json` 의 `compactions[0].trigger == "manual"`, `reattached` 에 두 skill, `hook_events` 에 `source: compact` 한 건.
이 실행의 대화 기록에서 `SessionStart` 훅 첨부의 실제 꼴을 열어 보고, 손으로 만든 기록과 `summarize` 가 그 꼴과 다르면 맞춰 고친 뒤 Step 5 의 테스트를 다시 돌린다(고친 이유를 커밋에 적는다). 압축이 일어나지 않아 `rc=1` 이면 글 수를 늘려 한 번 더 돌린다 — 이 걸음에서 모델을 부르는 것은 3번까지다.

- [ ] **Step 9: `research/` 를 지우고 Commit**

```bash
git rm -r -q tools/compaction-check/research
git add tools/compaction-check
git commit -m "feat(tools): 실제로 압축해 확인하는 도구" -- tools/compaction-check
```

---

### Task 6: 실제 압축으로 훅과 도구를 확인한다 (AC9 · AC10)

**모델을 부른다.** 다섯 조합을 한 번씩, 모델은 haiku 다. `claude -p` 프로세스는 7번이고(재개 조합은 두 번씩) 사람 글은 모두 30개 안팎이다. 노린 기록이 나오지 않은 조합은 두 번까지 다시 돌린다 — 상한은 프로세스 21번이다. 상한에 닿아도 나오지 않으면 더 돌리지 않고 「세지 못함」 으로 적어 보고한다.

**Files:**
- Create(git 이 추적하지 않는다): `.claude/compaction-check-runs/E1.md` — 돌린 명령 · 결과 JSON · 아래 표의 판정. PR 본문에 옮길 원문이다.

**Interfaces:**
- Consumes: Task 4 의 등록된 훅, Task 5 의 도구

- [ ] **Step 1: 시험 폴더를 세운다**

조합마다 새 임시 git 레포(`pwd -P` 로 푼 경로, 커밋 하나)와 새 세션 번호(`python3 -c 'import uuid; print(uuid.uuid4())'`)를 쓴다. 그 레포에 그 세션의 진행 파일 둘을 미리 심는다.

- `<레포>/.claude/quality-gates/<세션>/result.md` — `setup-qg.sh` 의 뼈대(머리 `session_id: "<세션>"`, 판정 없음)
- `<레포>/.claude/spec-distill/conductor/probe/conducting-by`(내용은 세션 번호 한 줄)와 같은 폴더의 `machine.md`(아무 글)

`--plugin-dir` 는 셋이다 — `plugins/spec-distill` · `plugins/quality-gates` · `tools/compaction-check/probe-plugin`. `--session-id` 는 심은 번호다.

- [ ] **Step 2: 다섯 조합을 돌린다**

| # | `--case` | `--compact` | 보내는 글 |
|---|---|---|---|
| 1 | same | manual | `/bigprobe` · `/smallprobe` · `Reply only with 1` · `Reply only with 2` · (압축) · 묻는 글 |
| 2 | resume | manual | 앞 프로세스: `/bigprobe` · `/smallprobe` · `Reply only with 1` · `Reply only with 2` / 뒤 프로세스: (압축) · 묻는 글 |
| 3 | same | auto | `/bigprobe` · `/smallprobe` · 큰 파일 넷을 하나씩 `Read` 로 읽고 `DONE` 이라 답하라는 글 · 묻는 글 |
| 4 | resume | auto | 앞 프로세스: `/bigprobe` · `/smallprobe` · `Reply only with 1` / 뒤 프로세스: 큰 파일 넷을 읽으라는 글 · 묻는 글 |
| 5 | subagent | auto | `Agent` 도구를 한 번(general-purpose, foreground) 써서 큰 파일 넷을 하나씩 읽고 `DONE` 이라 답하게 한 뒤 `FINISHED` 라 답하라는 글 |

- 묻는 글: `압축 직후 확인 글이 알린 진행 파일 경로가 있으면 그 경로들만 한 줄에 하나씩 그대로 적어라. 없으면 NONE 이라고만 적어라.`
- 큰 파일 넷: 시험 폴더에 `filler0.txt` … `filler3.txt`, 저마다 `filler <i> line <n> plain inert text for a size probe` 1,100줄(조사 때와 같다).
- `--tools`: 1 · 2 는 `Read`, 3 · 4 는 `Read`, 5 는 `Read,Agent`.

- [ ] **Step 3: 결과를 판정해 `.claude/compaction-check-runs/E1.md` 에 적는다**

| 볼 것 | 조합 | 통과 |
|---|---|---|
| 같은 프로세스에서 훅의 글이 모델에게 닿았다(AC9) | 1 · 3 | 종료 코드 0. 압축 뒤 묶음의 `last_text` 에 심은 두 절대경로가 모두 있다(모델이 한 말에서 본다 — `hook_text` 로 보지 않는다) |
| 재개한 세션에서 닿았다(AC9) | 2 · 4 | 같다 |
| 하위 agent 의 압축에서 훅이 출력하지 않는다(AC9) | 5 | `observed.subagent_compacted` 가 참. `hook_events` 에 `agent_id` 가 있는 `source: compact` 가 있다(훅이 돌았다). 하위 agent 묶음의 `hook_text` 에 `[spec-distill]` · `[quality-gates]` 로 시작하는 글이 없다. 그 `hook_events` 줄의 입력을 두 플러그인의 훅 명령에 그대로 넣어 돌리면 stdout 이 비어 있다 |
| 도구가 「내는 것」 을 보인다(AC10) | 1–5 | 조합마다 결과 JSON 이 있고 압축의 종류 · 다시 붙은 skill 과 글자 수 · 훅의 글 · 읽은 파일과 도구 · 마지막 답이 들어 있다 |
| 단계 한가운데의 압축 | 3 · 4 · 5 | `mid_turn` 이 참이고, 그 압축의 `before.reads` 에 큰 파일 넷 가운데 하나 이상 셋 이하만 있는 압축(파일 읽기가 시작된 뒤 끝나기 전)이 있는 실행만 센다. 없으면 「세지 못함」 이다. 5 번 조합은 하위 agent 묶음에서 본다 |
| 본문이 빠진 압축 | 2 · 4 | `dropped_skills` 가 비지 않은 실행만 센다. 없으면 「세지 못함」 |

`[spec-distill]` · `[quality-gates]` 두 글이 한 압축 뒤에 함께 닿았는지(AC6 — 두 경로와 그 한계를 함께 받는다)도 1 번 조합의 `hook_text` 에서 보고 적는다.

**멈추는 조건:** 1–4 가운데 어느 조합에서도 모델이 경로를 말하지 못했고 `hook_text` 도 비어 있으면, `matcher: compact` 와 `additionalContext` 를 함께 쓰는 꼴이 닿지 않는 것이다(설계 「있는 것 검토」 가 AC9 에서 처음 확인한다고 적은 자리). 훅을 고쳐 넘어가지 말고 멈춰 보고한다.

- [ ] **Step 4: 훅을 고쳤으면** Task 2–4 의 테스트를 다시 돌리고 커밋한다. 고친 것이 없으면 이 과제는 커밋이 없다.

---

### Task 7: 원칙 한 줄과 가이드의 절 (AC1 · AC2 · AC10)

**Files:**
- Modify: `CLAUDE.md`(「원칙」 절), `docs/plugin-authoring.md`(끝 줄 앞에 절 하나), `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`

**Interfaces:**
- Consumes: Task 5 의 명령줄(사용법에 그대로 적는다), Task 2 · Task 3 의 찾는 규칙

- [ ] **Step 1: 테스트를 쓴다** — `test_governance_no_capability_caps.sh` 의 `CLAUDE_MD` 확인 곁에 셋을 더한다.

```bash
assert_contains "$(cat "$CLAUDE_MD")" 'skill 은 도중에 압축돼도 끝까지 간다' "원칙: skill 은 압축돼도 끝까지 간다"
assert_contains "$(grep -F 'skill 은 도중에 압축돼도 끝까지 간다' "$CLAUDE_MD")" '(docs/plugin-authoring.md)' "그 원칙 줄이 가이드를 가리킨다"
assert_contains "$(cat "$AUTHORING")" '## skill 의 크기와 압축' "원칙이 가리키는 절이 가이드에 있다"
```

- [ ] **Step 2: 실패 확인**

Run: `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
Expected: 새 셋이 실패

- [ ] **Step 3: `CLAUDE.md` 「원칙」 에 한 줄을 더한다** (설계 1 의 글자 그대로)

```
- **skill 은 도중에 압축돼도 끝까지 간다.** skill 의 크기와 구조는 자동 압축이 일어나도 남은 절차를 잃지 않게 정한다. 지키는 법은 [`docs/plugin-authoring.md`](docs/plugin-authoring.md) 의 「skill 의 크기와 압축」 에 있다.
```

- [ ] **Step 4: `docs/plugin-authoring.md` 에 `## skill 의 크기와 압축` 절을 더한다**

자리는 마지막 줄(`` `version` 을 적는 새 플러그인은 `0.1.0` 에서 시작한다. ``) 앞이다. 설계 1 의 여덟 항목을 그 순서로 담는다. 항목마다 담을 사실:

| 항목 | 담을 사실 |
|---|---|
| 크기 | SKILL.md 본문 · 단계 파일 · 참고 파일을 저마다 20,000자 안에. 압축 뒤 다시 붙는 글이 이 길이에서 잘리는 경우가 있다. 본문의 한도는 파일이 아니라 모델에게 실제로 실리는 글(플러그인 경로가 채워지고 호출 인자가 붙은 글)에 걸린다. 늘어나는 양은 설치 경로와 인자에 따라 다르므로 잰 세 skill 의 값(682~2,260자)을 고정된 여유로 쓰지 않는다. 넘어도 막는 검사는 없다 |
| 먼저 줄이기 | 나누기 전에 줄인다. 셸 코드는 스크립트로 옮기고, 같은 말의 되풀이와 실행에 쓰이지 않는 유지보수용 글은 뺀다. 본문에는 흐름을 둔다. 단계의 순서, 단계마다 끝나는 조건, 부를 것이다. 그러고도 남는 글 가운데 한 단계나 갈래만 쓰는 것을 파일로 옮긴다. 기능과 판정은 바꾸지 않고, 줄이기 전과 뒤를 실제로 돌려 견준다. |
| 나누는 경계 | 업무 단위로. 한 단위가 20,000자를 넘으면 그 안의 더 작은 일로 다시 |
| 글의 자리 | 모든 실행이 쓰는 글은 본문, 한 단계나 갈래만 쓰는 글은 파일. 본문에 언제 그 파일을 읽는지 적는다. 따로 불릴 일만 별도 skill 로 |
| 차례 | 300줄이 넘는 참고 파일은 맨 앞에 차례 |
| 압축 뒤 할 일 | 본문 맨 앞에, 압축됐으면 지금 단계의 파일을 다시 읽으라고 적는다. 재개한 세션에서 압축되면 본문이 다시 붙지 않으므로 그때는 압축 알림 훅이 알린 진행 파일이 길이다 |
| 진행 파일의 조건 | 진행 파일은 어느 세션의 것인가와 끝났는가를 스스로 말해야 한다. 설계 2 의 표(플러그인 · 종류 · 찾는 자리 · 이 세션의 것 · 끝나지 않음 · 알리는 경로)와 그 아래 네 항목(세션 번호는 출처를 보증하지 않는다 · 종류와 경로 글자도 본다 · 링크와 밖으로 풀리는 파일은 읽지 않는다 · 세션 번호를 읽을 수 없으면 알리지 않는다)을 옮긴다. 진행 파일의 꼴이나 표지를 두는 때를 바꾸면 그 플러그인의 `scripts/session_progress.py` 도 함께 고친다 |
| 확인 | 고치기 전 판과 고친 판을 같은 방법 · 같은 값으로 실제로 압축해 견준다. `tools/compaction-check/compaction_check.py` 의 사용법 — Task 5 의 명령줄 블록, 종료 코드 넷, 결과의 칸, 압축을 일으키는 두 방법과 알려진 차이(설계 5 의 표), 노린 경우는 기록이 있을 때만 센다는 것(`dropped_skills` · `subagent_compacted`), 단계 한가운데의 압축은 `mid_turn` 만으로 세지 않고 압축 직전에 부른 도구와 읽은 파일(`before`)을 보고 돌린 쪽이 단계 도중이었음을 확인한 실행만 센다는 것(B1), 모델을 실제로 부르므로 자동 스위트에 넣지 않는다는 것, 질문이 필수인 skill 은 사람이 대화형 세션에서 같은 방법 · 같은 값 · 같은 답으로 돌려도 된다는 것(D1.3), project-init 은 전후 견주기와 단계 한가운데의 압축을 똑같이 확인하고 본문이 빠진 경우의 되찾기와 그 확인만 뺀다는 것(S32), 여덟 skill 저마다의 준비는 그 skill 을 고치는 에픽이 정한다는 것 |

절 제목과 본문에 「훅이 읽는 조건」 이라는 말을 쓰지 않는다 — 가이드는 `test_review_hook_removed.py` 의 별칭 범위 밖이지만, 같은 글을 spec-distill 파일에 옮겨 적는 사람이 걸린다. 「진행 파일의 조건」 으로 적는다.

- [ ] **Step 5: 통과 확인**

```bash
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
bash shared/tests/test_charter_citations.sh
(cd plugins/spec-distill/tests && python3 -m unittest test_review_hook_removed)
```

Expected: 실패 0

- [ ] **Step 6: Commit**

```bash
git add CLAUDE.md docs/plugin-authoring.md plugins/quality-gates/tests/test_governance_no_capability_caps.sh
git commit -m "docs: skill 의 크기와 압축 원칙과 지키는 법" -- CLAUDE.md docs/plugin-authoring.md plugins/quality-gates/tests/test_governance_no_capability_caps.sh
```

---

### Task 8: 출하 — 판 · CHANGELOG · 훅이 없다던 글 (AC11)

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(13.6.0), `plugins/quality-gates/.claude-plugin/plugin.json`(19.12.0), 두 `CHANGELOG.md`
- Modify: `plugins/spec-distill/README.md:266,444-445`, `plugins/quality-gates/README.md:118-122,407-408` 과 구조 그림, `README.md:40-43`, `plugins/project-init/README.md:82-83`, `plugins/spec-distill/scripts/hook_common.py:8`

- [ ] **Step 1: 판을 올리고 CHANGELOG 머리를 더한다**

머리는 `## [13.6.0] — <커밋하는 날>` · `## [19.12.0] — <커밋하는 날>` 이고 `### Added` 아래에 적는다. 담을 사실: 압축 직후 이 세션의 끝나지 않은 진행 파일을 알리는 훅(`SessionStart` · `compact`) · 알리는 종류 · 끄는 길은 플러그인 끄기 · Python 을 찾지 못하면 해석기의 안내가 나간다 · 아직 알리지 못하는 경우는 설계문서를 가리킨다. spec-distill 쪽에는 호출 이름이 그대로라는 줄을 둔다(앞 머리들의 관례).

- [ ] **Step 2: 글을 사실에 맞게 고친다**

| 자리 | 지금 | 담을 사실 |
|---|---|---|
| `plugins/spec-distill/README.md:266` | 「설치되는 훅이 없다 — …」 | 설치되는 훅은 압축 직후 알림 하나다(`SessionStart` · `compact`). 이 세션의 끝나지 않은 컨텍스트 쌓기 · 문서 리뷰 · 로드맵 지휘의 경로를 알리고, 없으면 조용하다. 원장 정리 문장은 그대로 |
| 같은 파일 `:444-445` | 「이 플러그인에는 훅이 없어 … 거치지 않는다」 | 이 플러그인의 훅은 훅의 Python 해석기(루트 README 「Python」)를 거쳐 돈다 |
| `plugins/quality-gates/README.md:118-122` 「설치된 Hook」 | 「없음. …」 | 압축 직후 알림 하나. 이 세션의 판정 없는 `result.md` 를 알린다. 문서 비평만 돌린 세션도 끝났다는 표시가 없어 알린다. 뒤 문장(세션 폴더 · TTL GC)은 그대로 |
| 같은 파일 구조 그림 | `hooks/` 없음 | `hooks/hooks.json` · `hooks/session-progress-notice.py` · `scripts/session_progress.py` · `scripts/devbrew-python.sh` 줄 |
| 같은 파일 `:407-408` | 「이 플러그인에는 훅이 없어 …」 | spec-distill 과 같다 |
| 루트 `README.md:40-43` | `SessionStart` 자리가 「지금 devbrew 에는 없습니다」 | 그 안내는 spec-distill · quality-gates 의 압축 직후 훅 자리에서 나간다 — 압축이 일어난 뒤이고, 두 플러그인에서 저마다 나온다. project-init 만 깐 경우에는 그 자리가 없다 |
| `plugins/project-init/README.md:82-83` | 같은 문장 | 같은 사실 |
| `plugins/spec-distill/scripts/hook_common.py:8` | 「훅이 없어진 뒤(6.0.0) 남은 소비자는 …」 | 13.6.0 에 압축 직후 알림 훅이 생겼지만 이 파일을 쓰지 않는다. 소비자는 그대로 `brief_review_state.py` 하나다 |

spec-distill 의 README · `hook_common.py` 에 쓰는 말은 Global Constraints 의 금지 말을 피한다.

- [ ] **Step 3: 이 글들을 읽는 테스트를 돌린다**

```bash
bash shared/tests/test_changelog_integrity.sh
bash plugins/spec-distill/tests/test_readme_sync.sh
bash plugins/spec-distill/tests/test_stale_terms.sh
bash plugins/spec-distill/tests/test_brief_review_meta.sh
bash plugins/quality-gates/tests/test_plain_readme.sh
bash plugins/quality-gates/tests/test_readme_scope_reconcile.sh
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
(cd plugins/spec-distill/tests && python3 -m unittest test_review_hook_removed)
```

Expected: 실패 0. 그 밖에 이 파일들을 읽는 테스트는 Task 9 의 전체 스위트가 본다.

- [ ] **Step 4: Commit**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/README.md plugins/quality-gates/README.md README.md plugins/project-init/README.md plugins/spec-distill/scripts/hook_common.py
git commit -m "chore(release): spec-distill 13.6.0 · quality-gates 19.12.0 — 압축 직후 알림 훅" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/README.md plugins/quality-gates/README.md README.md plugins/project-init/README.md plugins/spec-distill/scripts/hook_common.py
```

`plugins/project-init/README.md` 는 판 올림 규칙에서 빠지는 파일이라 project-init 의 판은 올리지 않는다.

---

### Task 9: 전체 스위트와 마지막 전체 리뷰에 싣는 것

- [ ] **Step 1: 전체 스위트** — 과제 글이 준 공유 잠금 줄로 `bash tools/suite/run-all.sh` 를 돌린다. 잠금을 잡지 못하면 주인과 잡은 시각을 보고한다. 실패는 이름을 적어 보고한다 — 진짜 실패인지는 지휘자의 잠긴 스위트 대조가 판정한다. `TestCrossResolverAdvisory` 는 작업 트리에서만 나는 기존 실패다.

- [ ] **Step 2: 마지막 전체 리뷰에 아래를 싣는다**

- 설계문서 `## Acceptance Criteria` 의 AC1–AC12 목록 전문. 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐 가운데 하나)로 보고한다.
- 설계문서 `## 있는 것 검토` 의 표가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 — `SessionStart` · `matcher: compact`, `shared/python/devbrew-python.sh` 의 물리 사본, `state_path.py` 의 함수들과 `SESSION_PATTERN`(`resolve_session_id` 는 부르지 않는다), `interview_state.unsafe_name`, `legacy_names.state_suffixes()`, 진행 파일의 표시 읽기, 조사 때의 시험 스크립트와 시험용 플러그인, `seamprobe`(고치지 않는다).
- 끝에서 끝 흐름: 훅 입력 → 해석기 → 훅 진입 → 모듈 → JSON, 그리고 Task 6 의 실행 기록(`.claude/compaction-check-runs/E1.md`).
- AC6 의 「다음에 할 일을 지시하지 않는다」 와 「이것뿐으로 읽히는 말이 없다」 는 테스트가 물지 않는다 — 리뷰가 두 모듈의 알림 글을 읽고 판정한다.

- [ ] **Step 3: AC 보고를 git 이 추적하지 않는 파일 `.claude/compaction-check-runs/E1-ac-report.md` 에 적는다.** 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다.

- [ ] **Step 4: PR 을 만들기 전에**

```bash
python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.3.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-23-compaction-notice-hook-design.md .claude/compaction-check-runs/E1-ac-report.md
```

경고를 그대로 사용자에게 보인다. PR 본문에는 Task 6 의 돌린 명령과 결과(AC9), 아래 「테스트할 자리」 표를 싣는다.

---

## 테스트할 자리

설계문서에 이 절이 없어 계획이 정했다(설계에 없던 결정 ①). PR 본문에 그대로 싣는다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `session_progress.notice(훅 입력)` (두 플러그인) | 이 세션의 끝나지 않은 것만 종류와 절대경로로 알리고 나머지에는 조용하다 | 잡는다: 남의 세션 · 끝난 일 · 링크 · 틀린 종류 · 하위 agent · 환경변수와 다른 번호. 못 잡는다: 알림 글이 지시처럼 읽히는지 | `plugins/*/tests/test_session_progress.py` |
| 등록된 훅 명령(`hooks.json` 의 `command`) | 해석기를 거쳐 돌아 JSON 한 줄을 내고 늘 0 으로 끝난다 | 잡는다: 명령 글의 오타 · 출력 꼴 · 깨진 입력 · Python 없음. 못 잡는다: Claude Code 가 그 글을 모델에게 싣는지(Task 6 이 본다) | `plugins/*/tests/test_session_progress_hook.py` |
| 훅 표면(`hooks/` 와 `hooks.json`) | 훅이 `SessionStart` · `compact` 하나뿐이다 | 잡는다: 다른 이벤트 · 다른 matcher · 인라인 훅. 못 잡는다: 그 훅 안에서 하는 일이 느는 것 | 설계 4 의 일곱 테스트 |
| `compaction_report.summarize(대화 기록)` | 압축마다 묶어 다시 붙은 skill · 훅의 글 · 읽은 파일 · 마지막 답을 낸다 | 잡는다: 묶음의 경계 · 여러 번 압축 · 하위 agent 기록 · 압축 없음. 못 잡는다: Claude Code 가 기록의 꼴을 바꾸는 것(실제로 돌려야 안다) | `tools/compaction-check/test_compaction_report.py` |

## 설계에 없던 결정

계획이 정해 넣었다. 2 · 3 은 사용자가 정했고(2026-12-23, 설계문서 `## 결정 기록` 의 B1 · B2), 1 · 4 · 5 는 지휘자가 확인했다.

1. **테스트할 자리.** `docs/testing.md` 는 설계문서에 `## 테스트할 자리` 절을 두라고 하는데 이 설계에는 없다(설계는 「단위 테스트의 자리와 꼴」 을 구현에 맡겼다). 위 표로 정했고 PR 본문에 싣는다. 지휘자가 확인했다. 설계의 글자가 바뀌지 않는다.
2. **「단계 한가운데의 압축」 을 세는 법.** 도구는 skill 의 단계를 모른다. 그래서 사람 글 하나를 처리하던 중이었는지(`mid_turn`)와 압축 직전에 부른 도구 · 읽은 파일(`before`)을 내고, 돌린 쪽이 그 기록으로 단계 도중이었음을 확인한 실행만 센다. `mid_turn` 만으로 세지 않는다. 사용자 「직전 기록도 보고 세기」(B1)
3. **훅이 예상 밖 오류로 멈추거나 입력을 읽지 못했을 때.** 설계는 세션 번호가 없을 때만 「확인하지 못했다고 한 줄」 을 정했다. 같은 식으로, 입력이 JSON 이 아니거나 작업 폴더가 없거나 훅이 멈춘 때에도 한 줄을 낸다(멈춘 때는 예외의 종류 이름만 싣는다). 다른 길은 조용히 0 으로 끝나는 것이다. 사용자 「한 줄로 알리기」(B2)
4. **AC9 와 AC10 의 실제 압축을 같은 다섯 번에 본다.** 다섯 조합을 돌릴 때 두 플러그인과 시험용 플러그인을 함께 싣고 진행 파일을 미리 심어, 같은 실행에서 훅의 글이 닿는지도 본다. 따로 돌리면 모델을 부르는 횟수가 두 배 가까이 된다. 지휘자가 확인했다. 설계의 글자가 바뀌지 않는다.
5. **훅 코드의 자리.** 찾는 코드는 플러그인마다 `scripts/session_progress.py` 에 두고 `hooks/session-progress-notice.py` 는 진입 몇 줄만 갖는다(설계가 구현에 맡긴 것). quality-gates 에는 `state_path.py` 가 없어 세션 형식과 경로 글자 규칙을 그 모듈에 한 벌 더 적고, 두 벌이 같은지는 테스트가 묶는다. 지휘자가 확인했다. 설계의 글자가 바뀌지 않는다.
