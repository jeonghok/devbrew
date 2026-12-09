# 모델 라우팅 후속(#416 · #417 · #418) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 적은 설정(등급 · `codex_profile`)이 알림 없이 안 먹거나 출처 표시가 거짓을 말하는 경우를 없앤다. qg 의 오류 두 건(차등 테스트 불러 보기 · `team_layout.py check`)도 고친다.

**Architecture:**
- 두 PR 로 나눈다. PR 1 은 #418 두 건과 새 공유 모듈 `plugin_tag.py`(출력 머리의 플러그인 이름)를 싣는다.
- PR 2 는 #416 · #417 이다. 해결자(`repo_defaults.py`) · 등급 모듈(`model_tier.py`) · 러너 공용 함수(`codex_profile_name`)를 고치고 지침 세 자리에 한 줄씩 더한다.
- PR 2 는 PR 1 이 main 에 머지된 뒤, 이 브랜치를 main 위로 다시 얹어(rebase) 시작한다.

**Tech Stack:**
- Python 3.9(표준 라이브러리만), bash 3.2
- 기존 테스트 틀: `unittest`, `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-07-model-routing-followups-design.md` — 실행자는 이 계획과 설계문서를 함께 읽는다. 결정 기록 D1–D12 · D1.1 · D1.2 가 정답이다.

## Global Constraints

- 파이썬은 3.9 문법만 쓴다. 타입 표기에 `X | None` 을 쓰면 `from __future__ import annotations` 를 둔다.
- `plugins/**/*.py`(링크로 실린 shared 파일 포함)에는 `"python3"` 글자를 쓰지 않는다(`shared/tests/test_python_floor.sh`).
- `open(` · `.read_text(` 에는 늘 `encoding="utf-8"` 를 준다(`plugins/quality-gates/tests/test_utf8_explicit.py` — 주석 안 글자도 걸린다).
- 새 파이썬 파일에 `re.compile(` 리터럴을 두지 않는다(`plugins/spec-distill/tests/test_check_brief.sh` §6단일화 락). `re.fullmatch` · `re.search` 는 된다.
- 같은 20줄(200자 이상) 블록을 두 파일에 두지 않는다(`shared/tests/test_no_new_duplication.sh`).
- `runner_common.sh` 세 벌(`shared/codex/runner_common.sh` · `plugins/quality-gates/scripts/runner_common.sh` · `plugins/spec-distill/scripts/runner_common.sh`)은 `codex_profile_name` 을 글자 하나까지 같게 고친다(`shared/tests/test_copy_of_contract.sh`).
- 사람에게 보이는 글은 아래 「정해진 글」 표의 글자 그대로다. 표에 없는 새 글은 `shared/style/plain-language.md` 를 따른다.
- 커밋 메시지는 `<type>(<scope>): <한국어 설명>` 이다. 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` 를 단다.
- 테스트 돌리기:
  - 과제 구현자 · 리뷰어는 고친 파일을 덮는 테스트와 그 파일을 읽는 락만 돌린다(각 과제의 「돌릴 것」).
  - 전체 스위트는 PR 마다 머지 전 대조로 한 번만 돈다. 과제 안에서 돌리지 않는다.
  - 셸 테스트 명령 앞에 `LC_ALL=en_US.UTF-8` 를 붙이지 않는다 — 한글 awk 락이 깨진다.
- 판 올림: PR 마다 qg 와 spec-distill 을 한 번씩 올리고 `CHANGELOG.md` 에 적는다. 새 머리는 바로 다음 판만 된다(`shared/tests/test_changelog_integrity.sh`).

### 정해진 글

`<tag>` 는 러너가 넘기는 꼬리표(`quality-gates` · `quality-gates artifact` · `docreview`)다. `<플러그인>` 은 `plugin_tag.plugin_name()` 의 값이다.

| 자리 | 글 |
|---|---|
| 출력 머리 | `[<플러그인>] ` — 플러그인 폴더에서 돌면 그 이름, 그 밖이면 `devbrew` |
| `team_layout.py check`(qg 사본) | `[<플러그인>] 이 플러그인에는 check 명령이 없다 — spec-distill 의 scripts/team_layout.py check 로 부른다` |
| 레포 밖 출처 라벨 | `기본값(git 레포 밖)` |
| 홈 없음 | `홈 폴더를 찾지 못해 사용자 설정 파일을 읽지 못했다 — \`CLAUDE_CONFIG_DIR\` 을 정한다` (백틱은 글자 그대로) |
| 등급 모듈 — 해결자를 못 가져옴 | `모델 설정을 읽는 파일이 설치본에 없다(<예외 이름>: <예외>) — 플러그인을 다시 설치하면 고쳐진다` |
| 등급 모듈 — 그 밖 | `내부 오류로 판정하지 못했다(<예외 이름>: <예외>) — 이 줄을 그대로 알린다` |
| 러너 — 설정 못 읽음 | `[<tag>] codex_profile 을 읽지 못해 -p 없이 돈다 — <사유>` |
| 러너 — 적지 않음 + 해결자 알림 | `[<tag>] codex_profile 을 레포 설정에서 읽지 못했을 수 있어 -p 없이 돈다 — <남은 줄>` |
| 러너 — 같은 이름의 옛 표 | `[<tag>] codex_profile <이름> 이 config.toml 의 옛 칸에 있어 -p 없이 돈다 — codex 를 <이름>.config.toml 을 읽는 판(0.172 이상)으로 올리고, 설정을 <폴더>/<이름>.config.toml 로 옮긴 뒤 옛 칸을 지운다` |
| 러너 — 새 자리 파일 없음 | `[<tag>] codex_profile <이름> 이 codex 설정에 없어 codex 기본 설정으로 돈다 — <폴더>/<이름>.config.toml 을 만든다` |
| 문서 비평 러너 — runner_common 없음 | `[quality-gates artifact] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음` |
| 지침 문장(세 자리) | `러너 stderr 에 \`codex_profile\` 이 든 줄이 있으면 그 줄을 그대로 사용자에게 보인다 — 프로필이 안 먹거나 빠진 까닭이다.` |

러너 사유 줄의 `<사유>` · `<남은 줄>`:
- 등급 모듈의 stderr 줄마다 맨 앞 `[…] ` 머리를 떼고 ` · ` 로 이어 한 줄로 만든다.
- 받아 둔 줄이 없으면 이렇게 쓴다 — 숫자 rc 는 `종료 코드 <rc>`, `model_tier.py` 가 없으면 `model_tier.py 없음`.
- `model_tier.py 없음` 은 이 계획이 정했다. 설계 §1 의 「rc 를 적는다」 를 §5 의 `runner_common 없음` 과 같은 꼴로 맞춘 것이다.

## Review Focus

1. **`sys.argv[0]` 가 파일이 아닌 실행**(`python -c` · `python -m unittest`) — `plugin_name()` 은 예외 없이 `devbrew` 를 낸다. → Task 1 의 `test_not_a_file`.
2. **옛 표를 다르게 적은 `config.toml`**(`[profiles."deep"]`, 앞뒤 공백, 줄 끝 주석) — 같은 이름의 옛 표로 잡는다. → Task 9 의 `ch-quoted` 경우.
3. **`CODEX_HOME` 이 빈 값이거나, `CODEX_HOME` · `HOME` 이 둘 다 없음** — 빈 값은 `$HOME/.codex` 로 간다. 둘 다 없으면 확인을 건너뛰고 `-p` 를 넘긴다. → Task 9 의 `ch-env` 경우.
4. **공백 문자뿐인 사용자 설정 파일**(`"\r\n"` · `" \t\n\n"`) — 「파일 없음」 과 같다. → Task 6 의 `test_blank_variants_are_absent`.
5. **해결자가 여러 줄을 내고 rc 3** — 러너 stderr 에서 `codex_profile` 이 든 줄은 정확히 하나다(줄바꿈이 새지 않는다). → Task 9 의 `cfg-bad2` 경우.

---

# PR 1 — #418 두 건 (`fix/qg-probe-team-check`)

- `origin/main` 에서 새 worktree 를 만들고 브랜치 `fix/qg-probe-team-check` 를 연다. 본 checkout 에서 브랜치를 만들지 않는다.
- 이 계획 파일은 PR 2 브랜치에 있다. 실행자는 이 worktree 의 경로로 읽는다.

### Task 1: 플러그인 이름 모듈 `plugin_tag.py`

**Files:**
- Create: `shared/settings/plugin_tag.py`
- Create(심볼릭 링크): `plugins/quality-gates/scripts/plugin_tag.py` · `plugins/spec-distill/scripts/plugin_tag.py` → `../../../shared/settings/plugin_tag.py` (다른 링크와 같은 꼴, git mode 120000)
- Modify: `plugins/spec-distill/scripts/control_plane.py:867` — `CODE_STAMP_FILES` 에 `"plugin_tag.py"` 를 더한다
- Test: `plugins/spec-distill/tests/test_plugin_tag.py` (새 파일)

**Interfaces:**
- Produces: `plugin_tag.plugin_name(script: str | None = None) -> str`
  - `script` 가 없으면 `sys.argv[0]` 을 쓴다.
  - 경로를 풀지 않은 채(`Path(script).absolute()`) 본다. 그것이 있는 파일이고 부모 폴더 이름이 `scripts` 이면 그 위 폴더의 `.claude-plugin/plugin.json` 을 읽어 `name` 을 낸다.
  - 이름이 `[a-z0-9][a-z0-9-]{0,63}` 에 `re.fullmatch` 로 맞을 때만 그 이름을 낸다.
  - 그 밖의 모든 경우(파일 아님 · 폴더 이름 다름 · 파일 없음 · JSON 깨짐 · 꼴 틀림 · 어떤 예외든)는 `"devbrew"` 다. 예외를 올리지 않는다.
  - 표준 라이브러리만 가져온다. 맨 위 docstring 에 「표준 라이브러리만 import 한다 — 해결자를 싣지 못한 갈래에서도 쓴다」 를 적는다.
- 부르는 쪽(Task 2 · 5 · 8)의 꼴은 모두 같다:
  ```python
  try:
      import plugin_tag
      tag = plugin_tag.plugin_name()
  except ImportError:
      tag = "devbrew"
  ```

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_plugin_tag.py` 에 `class PluginName(unittest.TestCase)` 를 둔다. `SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"` 로 모듈을 싣는다.
  - `test_runs_from_each_plugin`: `ROOT/"plugins/quality-gates/scripts/plugin_tag.py"` → `"quality-gates"`, `ROOT/"plugins/spec-distill/scripts/plugin_tag.py"` → `"spec-distill"`(링크 경로 문자열 그대로 넘긴다)
  - `test_canonical_place_is_devbrew`: `ROOT/"shared/settings/plugin_tag.py"` → `"devbrew"`
  - `test_not_a_file`: `"-c"` · `""` · `ROOT/"plugins/spec-distill/scripts/no_such.py"` → 모두 `"devbrew"`
  - `test_temp_plugin`: 임시 폴더에 `p/scripts/x.py` 와 `p/.claude-plugin/plugin.json` 을 만든다. 다음을 차례로 단언한다.
    - `{"name": "x-y"}` → `"x-y"` (양성 짝)
    - `{"name": "Bad Name"}` → `"devbrew"`
    - JSON 깨짐(`"{"`) → `"devbrew"`
    - `plugin.json` 없음 → `"devbrew"`
    - `{"name": 3}` → `"devbrew"`
  - `test_default_reads_argv0`: `unittest.mock.patch.object(sys, "argv", [str(ROOT/"plugins/quality-gates/scripts/plugin_tag.py")])` 안에서 `plugin_name()` → `"quality-gates"`
- [ ] **Step 2: 실패를 확인한다** — `python3 -m unittest plugins/spec-distill/tests/test_plugin_tag.py` → `ModuleNotFoundError: plugin_tag`
- [ ] **Step 3: `plugin_name` 을 구현하고 두 링크와 `CODE_STAMP_FILES` 항목을 더한다** — 링크는 `ln -s ../../../shared/settings/plugin_tag.py plugins/<X>/scripts/plugin_tag.py` 로 만든다.
- [ ] **Step 4: 통과를 확인한다** — 위 명령이 PASS. 이어서 돌릴 것:
  - `python3 -m unittest plugins/spec-distill/tests/test_control_plane.py` (`CodeStampClosure` 포함) PASS
  - `python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py` PASS
  - `bash shared/tests/test_python_floor.sh` · `bash plugins/spec-distill/tests/test_check_brief.sh` 가 끝 줄에 실패 0
  - `git ls-files -s plugins/*/scripts/plugin_tag.py` 의 mode 가 둘 다 `120000`
- [ ] **Step 5: 커밋** — `feat(settings): 실행 경로에서 플러그인 이름을 읽는 plugin_tag 모듈`

### Task 2: qg 사본의 `team_layout.py check` (#418-1)

**Files:**
- Modify: `shared/settings/team_layout.py:265-271` (`main`)
- Test: `plugins/spec-distill/tests/test_team_layout.py` (새 클래스 `CheckFromEachPlugin`)

**Interfaces:**
- Consumes: `plugin_tag.plugin_name()` (Task 1). `main` 안에서 `team_check` 와 같은 자리에서 가져온다. 맨 위 import 는 표준 라이브러리만 그대로 둔다.
- `main(argv=None) -> int` 의 동작:
  - `team_check` 를 가져오다 `ModuleNotFoundError` 이고 `exc.name == "team_check"` 이면, 정해진 글 한 줄을 stderr 에 내고 `3` 을 돌려준다.
  - 다른 import 오류는 지금처럼 올라간다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 임시 빈 폴더를 `cwd` 로, `[sys.executable, <경로>, "check", "--roadmap", "x.md"]` 를 돌린다.
  - `test_qg_copy_says_why`: `ROOT/"plugins/quality-gates/scripts/team_layout.py"` 로 돌린다.
    - `returncode == 3`
    - `stderr == "[quality-gates] 이 플러그인에는 check 명령이 없다 — spec-distill 의 scripts/team_layout.py check 로 부른다\n"`
    - `"Traceback" not in stderr`
  - `test_spec_distill_copy_still_checks`(양성 짝): `ROOT/"plugins/spec-distill/scripts/team_layout.py"` 로 같은 호출을 한다. `"check 명령이 없다" not in stderr` 이고 `"Traceback" not in stderr` 다 — `team_check` 가 검사를 맡는다.
- [ ] **Step 2: 실패를 확인한다** — `python3 -m unittest plugins/spec-distill/tests/test_team_layout.py` → qg 사본에서 `ModuleNotFoundError` traceback(rc 1)
- [ ] **Step 3: `main` 을 고친다**
- [ ] **Step 4: 통과를 확인한다** — 위 명령 PASS · `python3 -m unittest plugins/spec-distill/tests/test_control_plane.py` PASS
- [ ] **Step 5: 커밋** — `fix(settings): qg 사본의 team_layout check 가 traceback 대신 사유 한 줄`

### Task 3: 불러 보기가 `sys.modules` 도 되돌린다 (#418-2)

**Files:**
- Modify: `shared/test-selection/run-test-selection.sh:184-228` (`UT_PROBE`)
- Test: `plugins/quality-gates/tests/test_run_test_selection.sh` (새 `case_probe_restores_modules`. 맨 아래 `for c in …` 목록에 이름을 더한다)

**Interfaces:**
- `UT_PROBE` 안에 `def _drop_new_modules(before):` 를 둔다. `before` 에 없던 `sys.modules` 키를 모두 지운다.
- 파일마다 시작에 `before = set(sys.modules)` 를 찍는다. 그 파일이 어느 갈래로 끝나든(불러오기 실패 · 검사 실패 · 판정) `finally` 에서 `            _drop_new_modules(before)` 를 정확히 이 한 줄로 부른다. 테스트의 변이가 이 줄을 지운다.
- `sys.path` 되돌리기는 지금 그대로 둔다. `UT_PROBE` 는 작은따옴표 문자열이라 안에 작은따옴표를 쓰지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `mkrepo` 뒤에 아래를 만든다(`tests/` 에 `__init__.py` 없음).
  - `scripts/mod_a.py`: `A = 1`
  - `scripts/mod_b.py`: `B = 1`
  - `tests/_shared_fixture.py`: `import os, sys` 와 `sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))`
  - `tests/test_uses_a.py`: `import _shared_fixture`, `import mod_a`, TestCase 하나
  - `tests/test_uses_b.py`: 같은 꼴에 `mod_b`

  `mktree` 뒤 `assign tests/test_uses_a.py tests/test_uses_b.py` 를 돌리고 단언한다.
  - `arow tests/test_uses_a.py` == `unittest	file`
  - `arow tests/test_uses_b.py` == `unittest	file` — 지금은 `unclaimed	file`

  변이(양성 대조):
  - 정본 `"$SCRIPT_DIR/../../../shared/test-selection/run-test-selection.sh"` 를 `$REPO/mut.sh` 로 복사한다(스크립트는 형제 파일을 싣지 않아 혼자 돈다).
  - `sed 's/^\( *\)_drop_new_modules(before)$/\1pass/'` 를 적용한다. `cmp -s` 로 바뀌었는지 먼저 확인한다(안 바뀌면 `no`).
  - 그 사본으로 같은 배정을 돌려 `arow tests/test_uses_b.py` == `unclaimed	file` 을 단언한다.
- [ ] **Step 2: 실패를 확인한다** — `bash plugins/quality-gates/tests/test_run_test_selection.sh` → 새 단언 1개 실패, 변이 단언은 「적용 안 됨」 으로 실패
- [ ] **Step 3: `UT_PROBE` 를 고친다**
- [ ] **Step 4: 통과를 확인한다** — 위 명령 끝 줄 실패 0 · `bash -n shared/test-selection/run-test-selection.sh`
- [ ] **Step 5: 커밋** — `fix(test-selection): 불러 보기가 파일마다 sys.modules 도 되돌린다`

### Task 4: PR 1 판 올림 · PR

**Files:**
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json`(19.1.0 → 19.1.1) · `plugins/spec-distill/.claude-plugin/plugin.json`(12.7.0 → 12.7.1)
- Modify: 두 `CHANGELOG.md` — `## [<판>] — 2026-12-07` 아래 `### Fixed`
  - qg 두 줄: 차등 테스트 배정 · team_layout check
  - spec-distill 한 줄: 공유 파일 `team_layout` · `plugin_tag`

- [ ] **Step 1: 판 올리기 전에 main 의 판을 확인한다** — `git show origin/main:plugins/quality-gates/.claude-plugin/plugin.json | grep version`. main 이 이미 움직였으면 그 판의 바로 다음 patch 로 올린다.
- [ ] **Step 2: 판과 CHANGELOG 를 고친다**
- [ ] **Step 3: 확인한다** — `bash shared/tests/test_changelog_integrity.sh` 끝 줄 실패 0
- [ ] **Step 4: 커밋하고 PR 을 연다**
  - 커밋: `chore(release): qg 19.1.1 · spec-distill 12.7.1`
  - PR 본문은 한국어로 쓰고, #418 을 닫는다는 줄과 설계문서 경로를 싣는다.
  - 머지 전 대조(전체 스위트)와 qg 는 지휘 규칙대로 이 PR 에서 한 번 돈다.

---

# PR 2 — #416 · #417 (`fix/model-routing-followups`)

- PR 1 이 머지된 뒤 `git fetch && git rebase origin/main` 으로 이 브랜치를 main 위로 다시 얹는다.
- 얹은 뒤 `shared/settings/plugin_tag.py` 가 있는지 확인하고 시작한다.

### Task 5: 해결자 — 출력 머리 · 레포 밖 라벨 · 레포 안팎 해결 함수 (#416-1 · 3 · 4)

**Files:**
- Modify: `shared/settings/repo_defaults.py`
  - `_say`(681)
  - `main` 의 레포 밖 갈래(782-791)
  - 새 상수와 함수는 `_no_ref_label`(393) 옆에 둔다
- Test: `plugins/spec-distill/tests/test_repo_defaults.py` (새 클래스 `OutputHeaderAndOutsideLabel`)

**Interfaces:**
- Consumes: `plugin_tag.plugin_name()` — `_say` 안에서 Task 1 의 꼴로 가져온다. 맨 위에서 가져오지 않는다. 형제를 골라 복사하는 셸 테스트 다섯 자리가 그 파일 없이도 돈다.
- Produces:
  - `OUTSIDE_LABEL = "기본값(git 레포 밖)"`
  - `resolve_anywhere(cwd: str) -> dict`
    - 레포 밖(`_outside_repo(cwd)`)이면 `_with_user_layer(None, None, None, [<지금의 레포 밖 알림 줄>], OUTSIDE_LABEL)`
    - 레포 안이면 `resolve(cwd)`
  - `main` 의 `get` 레포 밖 갈래는 `resolve_anywhere` 를 쓴다(값 · rc · 줄의 나머지는 그대로).
  - `_say(line) -> None`: `"[%s] %s" % (<플러그인>, line)` 을 stderr 로 낸다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - `test_header_follows_the_plugin`: 임시 레포 밖 폴더에서 `get specs_dir --root <밖>` 을 세 경로로 돌린다. 모두 `CLAUDE_CONFIG_DIR=<빈 폴더>` 다. stderr 첫 글자열을 단언한다.
    - `plugins/spec-distill/scripts/repo_defaults.py` → `[spec-distill] `
    - `plugins/quality-gates/scripts/repo_defaults.py` → `[quality-gates] `
    - `shared/settings/repo_defaults.py` → `[devbrew] `
  - `test_outside_label`: 위 spec-distill 실행의 stderr 에 `값의 출처: 기본값(git 레포 밖)(specs_dir)` 이 있다. `기본 브랜치 없음` 은 없다.
  - `test_no_default_branch_label_unchanged`(양성 짝): `git init` 만 한 레포에서 같은 호출 → `값의 출처: 기본값(기본 브랜치 없음 — 설정 파일 못 읽음)(specs_dir)`
  - `test_resolve_anywhere_both_sides`: 함수 호출로 단언한다.
    - 레포 밖: `rd.resolve_anywhere(<밖>)["sources"]["model_top"] == "기본값(git 레포 밖)"`
    - 레포 안: `rd.resolve_anywhere(<레포>)` 의 `values` 가 `rd.resolve(<레포>)["values"]` 와 같다
- [ ] **Step 2: 실패를 확인한다** — `python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py`
- [ ] **Step 3: 구현한다**
- [ ] **Step 4: 통과를 확인한다**
  - 위 명령 PASS
  - `bash plugins/spec-distill/tests/test_default_branch.sh` · `bash plugins/spec-distill/tests/test_bundle_coverage.sh` · `bash plugins/spec-distill/tests/test_roadmap_status.sh` 끝 줄 실패 0 — 형제 복사 다섯 자리
  - `python3 -m unittest plugins/spec-distill/tests/test_control_plane.py` PASS
- [ ] **Step 5: 커밋** — `fix(settings): 해결자 출력 머리를 실행한 플러그인 이름으로 · 레포 밖 출처 라벨`

### Task 6: 사용자 설정 파일 — 머리말 없음 · 빈 파일 · 홈 없음 · 상태줄 (#416-2 · 5)

**Files:**
- Modify: `shared/settings/repo_defaults.py`
  - `strict_frontmatter`(160) — 머리말이 없을 때 `where` 가 `"repo"` 나 `"user"` 이면 `unreadable` 을 낸다. 로드맵 층은 지금처럼 `{}`.
  - `user_settings_path`(559) — `Path.home()` 의 `RuntimeError` · `KeyError` 를 받아 `SettingsError("unreadable", "user", <홈 없음 글>)` 를 낸다.
  - `read_user_file`(567) — 내용이 `text.strip(" \t\r\n") == ""` 이면 `(None, label)` 을 돌려준다.
- Modify: `plugins/spec-distill/scripts/control_plane.py:885-892` `user_settings_stamp`
  - `repo_defaults.SettingsError` 를 잡아 `"%s:-" % repo_defaults.USER_SETTINGS_FILE` 를 돌려준다.
- Test: `plugins/spec-distill/tests/test_repo_defaults.py` (새 클래스 `UserFileShape`) · `plugins/spec-distill/tests/test_model_tier.py` · `plugins/spec-distill/tests/test_control_plane.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - `test_model_tier.py` 의 `Base` 를 쓴다.
    - `test_user_file_without_frontmatter_stops_tiers`: `user_file("model_top: opus\n")` → `cli("tier","top","--root",outside)` 가 `(3, "")` 이고, stderr 에 `머리말이 없다` 가 있다
    - `test_blank_variants_are_absent`: `""` · `"\n"` · `"\r\n"` · `" \t\n\n"` 마다 `cli("tier","top",…)` == `(0, "fable high\n", …)` 이고, stderr 에 `경고` 가 없다
  - `test_repo_defaults.py` `UserFileShape`
    - `test_other_key_warns_not_stops`: 머리말 없는 사용자 파일에서 `get specs_dir --root <밖>`(spec-distill 경로) → rc 0, stdout `docs/superpowers/specs/`, stderr 에 `사용자 설정 경고: ` 와 `머리말이 없다`
    - `test_home_missing`: `unittest.mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": ""})` 로 비우고(`test_model_tier.py` 에서는 `os.environ["CLAUDE_CONFIG_DIR"] = ""` — `Base` 가 되돌린다) `unittest.mock.patch.object(rd.Path, "home", side_effect=RuntimeError("no home"))` 를 건다. `KeyError("HOME")` 로도 같은 일을 한다.
      - `rd.user_settings_path()` 가 `SettingsError` 를 내고 `where == "user"`, `str(exc)` 는 정해진 글 그대로다
      - `rd.resolve_anywhere(<밖>)["user_errors"]` 에 그 글이 있다
      - `rd.main(["get","specs_dir","--root",<밖>])` == 0
    - 같은 패치 아래 `test_model_tier.py` 에서 `mt.main(["tier","top","--root",outside])` == 3 이고, stderr 에 `홈 폴더를 찾지 못해`
  - `test_control_plane.py`: 같은 패치 아래 `cp.user_settings_stamp()` 가 예외 없이 `"devbrew.md:-"`. 양성 짝은 있는 `test_stamp_follows_the_file` 이다.
- [ ] **Step 2: 실패를 확인한다** — 세 파일 `python3 -m unittest …` 에서 새 테스트들이 실패
- [ ] **Step 3: 구현한다**
- [ ] **Step 4: 통과를 확인한다** — 세 파일 PASS · `bash plugins/spec-distill/tests/test_workspace_invariance.sh` 끝 줄 실패 0
- [ ] **Step 5: 커밋** — `fix(settings): 사용자 설정의 머리말 없음 · 홈 없음을 사용자 층 오류로`

### Task 7: `codex_profile` 첫 글자 규칙 (#417-4)

**Files:**
- Modify: `shared/settings/repo_defaults.py:357-367` `_user_layer_value`
  - 정규식: `[A-Za-z0-9][A-Za-z0-9_-]{0,63}`
  - 거절 글: `%s 는 영문 글자 · 숫자 · \`-\` · \`_\` 로만 64자까지이고 첫 글자는 영문 글자 · 숫자다(%r) — codex 설정 폴더 밖의 파일을 가리키지 못하게 \`/\` · \`.\` 은 받지 않고, codex 옵션으로 읽히지 않게 \`-\` 로 시작하지 않는다`
- Modify: `plugins/quality-gates/README.md:154` · `plugins/spec-distill/README.md:328` — 값 설명 끝에 「첫 글자는 영문 글자 · 숫자」 를 더한다
- Modify: `docs/superpowers/specs/2026-12-06-model-routing-design.md:106` — 값 검사 문장에 같은 규칙을 더한다
- Test: `plugins/spec-distill/tests/test_repo_defaults.py:680` `test_codex_profile_shape`

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_codex_profile_shape` 를 넓힌다.
  - 나쁜 값 목록에 `"-c"` · `"_x"` · `"-"` 를 더한다.
  - 좋은 값 목록에 `"a-b_1"` · `"0x"` 를 더한다.
  - `"-c"` 의 오류 글에 `첫 글자는 영문 글자 · 숫자` 가 있다.
- [ ] **Step 2: 실패를 확인한다**
- [ ] **Step 3: 구현하고 문서 세 자리를 고친다**
- [ ] **Step 4: 통과를 확인한다** — `python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py plugins/spec-distill/tests/test_model_routing_docs.py` PASS
- [ ] **Step 5: 커밋** — `fix(settings): codex_profile 은 영문 글자 · 숫자로 시작한다`

### Task 8: 등급 모듈 정리와 싣기 실패 (#416-4 · 6 · 7 · 8 · 9 · 10 · 11 · 12)

**Files:**
- Modify: `shared/settings/model_tier.py`
- Test: `plugins/spec-distill/tests/test_model_tier.py` · `shared/tests/test_model_tier_sites.sh`

**Interfaces:**
- Consumes: `resolve_anywhere` · `_say` (Task 5), `plugin_tag.plugin_name()` (Task 1)
- 맨 위에서 `from repo_defaults import CODEX_PROFILE_KEY, TIER_NAMES, SettingsError, _say, _say_or_stop, resolve_anywhere` 로 가져온다. `import repo_defaults as rd` 와 `_result` 는 지운다.
- 가져오기 실패의 갈래(`__name__ == "__main__"` 일 때만 — 모듈로 불러 쓸 때는 그대로 올린다):
  - `ImportError`(`ModuleNotFoundError` 포함) → 「다시 설치」 글
  - 그 밖 → 「내부 오류」 글
  - 머리는 Task 1 의 꼴로 구한 `[<플러그인>] `, rc 3
- `tier_values(cwd: str, tier: str) -> tuple` 는 남긴다(테스트가 쓴다). 내는 `SettingsError` 의 `where` 는 `result["errors"]` 가 있으면 `"repo"`, 없으면(사용자 층 오류뿐) `"user"`.
- `main` 은 파서 만들기부터 `try` 안에 둔다. argparse 의 `SystemExit(2)` 는 그대로 지나간다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_model_tier.py` 의 `BrokenInstall` 을 바꾼다.
  - 도우미 `copy_install(self) -> str`:
    - `shutil.copytree(SCRIPTS, <tmp>/plug/scripts)` (링크는 풀어 복사)
    - 복사본의 `model_tier.py` 경로를 돌려준다
  - `test_resolver_missing_is_reinstall`: 복사본에서 `repo_defaults.py` 를 지운다. `codex-profile` 과 `tier strong` 마다 단언한다.
    - `(rc, stdout) == (3, "")`
    - stderr 에 `플러그인을 다시 설치하면 고쳐진다` 와 `ModuleNotFoundError`
  - `test_old_resolver_missing_name_is_reinstall`: 복사본 `repo_defaults.py` 의 `def resolve_anywhere(` 를 `def resolve_anywhere_gone(` 로 바꾼다(바뀌었는지 먼저 단언). 결과: rc 3, `다시 설치`, `ImportError`
  - `test_resolver_internal_error`: 복사본 `repo_defaults.py` 끝에 `\n_undefined_name_for_test\n` 를 붙인다. 결과: rc 3, `내부 오류로 판정하지 못했다`, `NameError`, `다시 설치` 없음
  - `test_full_copy_positive_pair`: 고치지 않은 복사본 → `codex-profile` 이 `(1, "")` 이고, stderr 에 `다시 설치` · `내부 오류` 가 없다
  - `test_import_as_module_raises` (#416-8):
    - 해결자를 지운 복사본 폴더 `d` 로 `[sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import model_tier", d]` 를 돈다
    - rc ≠ 0, stderr 에 `ModuleNotFoundError`, `다시 설치` 없음
    - 양성 짝: 고치지 않은 복사본은 rc 0
  - `test_tier_values_where`:
    - 사용자 층만 깨짐(`user_file("---\ntest_command: x\n---\n")`) → `cm.exception.where == "user"`
    - 레포 층이 깨짐(`repo_with("---\nzz: 1\n---\n")`) → `"repo"`
  - 있는 `test_internal_error_is_rc3_not_rc1` 은 `rd._outside_repo` 를 패치한다. `resolve_anywhere` 가 그 이름을 해결자 전역에서 찾으므로 그대로 통과해야 한다. 고치지 않는다.
  - `test_tier_typo_is_usage_error`: `cli("tier","bogus")` 의 rc == 2
  - `test_header_follows_the_plugin`: `tier top --root outside` 의 stderr 첫 줄이 경로마다 다르다.
    - spec-distill 링크(`SCRIPTS/model_tier.py`) → `[spec-distill] 값의 출처: 기본값(git 레포 밖)(model_top)` 로 시작
    - `ROOT/plugins/quality-gates/scripts/model_tier.py` → `[quality-gates] ` 로 시작
- [ ] **Step 2: `test_model_tier_sites.sh` 에 #416-12 단언을 더한다** — 「qg: 리뷰어 모델 알림 줄」 절 끝에 둔다.
  - 깨진 복사본: `$TMPD/qg-broken/scripts` 에 `cp -L "$ROOT/plugins/quality-gates/scripts/model_tier.py"` 하나만 둔다. `CLAUDE_PLUGIN_ROOT="$TMPD/qg-broken" bash "$S3F"` 의 `리뷰어 모델:` 줄에 `플러그인을 다시 설치하면 고쳐진다` 가 있다.
  - 양성 짝: `$TMPD/qg-full/scripts` 에 `model_tier.py repo_defaults.py legacy_names.py roadmap_model.py section6.py brief_body.py team_layout.py plugin_tag.py` 를 `cp -L` 로 둔다. 그 줄에 `리뷰어 모델: ${want%% *}` 가 있고 `다시 설치` 가 없다.
- [ ] **Step 3: 실패를 확인한다** — `python3 -m unittest plugins/spec-distill/tests/test_model_tier.py` · `bash shared/tests/test_model_tier_sites.sh`
- [ ] **Step 4: 구현한다**
- [ ] **Step 5: 통과를 확인한다** — 위 두 명령 · `bash plugins/quality-gates/tests/test_skill_run_contract.sh` · `bash plugins/quality-gates/tests/test_review_scope_composition.sh` 끝 줄 실패 0
- [ ] **Step 6: 커밋** — `fix(settings): 등급 모듈이 해결자 이름을 바로 가져오고 싣기 실패를 두 갈래로`

### Task 9: `codex_profile_name` — 사유 줄 · 해결자 알림 · 프로필 자리 (#416-1 · 13 · #417-3 · D1.1 · D8 · D12)

**Files:**
- Modify: `shared/codex/runner_common.sh:103-125` 와 두 사본의 같은 함수(주석 머리 포함, 글자 그대로)
- Test: `plugins/quality-gates/tests/test_codex_profile_arg.sh`

**Interfaces:**
- 부르는 꼴과 돌려주는 값은 그대로다: `codex_profile_name <tag> <plugin_root> <project_dir>`.
  - stdout 에 이름을 내고 rc 0 → 러너가 `-p <이름>` 을 넘긴다
  - rc 1 → `-p` 없음
  - stderr 에는 많아야 한 줄을 낸다
- 등급 모듈의 stdout 과 stderr 를 따로 받는다. stderr 는 `mktemp` 파일로 받고, 만들지 못하면 버린다.
- 갈래:
  1. `model_tier.py` 없음 → `읽지 못해 … — model_tier.py 없음`, rc 1
  2. 등급 모듈 rc 0 + 이름 → 받은 stderr 는 버리고 프로필 자리를 확인한다(아래)
  3. rc 1 → 받은 줄에서 머리를 떼고 `값의 출처:` 로 시작하는 줄을 뺀다. 남으면 「레포 설정에서 읽지 못했을 수 있어」 한 줄을 낸다. rc 1
  4. 그 밖 → 「읽지 못해 … — <사유>」 한 줄, rc 1
- 프로필 자리 확인: 폴더는 `${CODEX_HOME:-}` 이 비었으면 `${HOME:+$HOME/.codex}` 다. 둘 다 비면 확인 없이 이름을 내고 rc 0.
  - `<폴더>/config.toml` 에 `grep -E` 로 `^[[:space:]]*\[profiles\.("?)<이름>\1\][[:space:]]*(#.*)?$` 이 맞으면 → 옛 표 글, rc 1
    - 줄 맞춤이다. 이름은 Task 7 의 값 검사로 영문 · 숫자 · `-` · `_` 뿐이라 그대로 넣는다.
    - 역참조 `\1` 이 BSD grep -E 에서 되는지 Step 3 에서 확인한다. 안 되면 따옴표 있음 · 없음 두 꼴로 나눠 맞춘다.
  - 아니고 `<폴더>/<이름>.config.toml` 이 없으면 → 새 자리 없음 글, 이름을 내고 rc 0
  - 아니면 이름을 내고 rc 0
  - 맨 위 `profile = …` 줄은 보지 않는다(D12).

- [ ] **Step 1: 픽스처를 바꾸고 실패하는 단언을 더한다**
  - 맨 위에서 `export CODEX_HOME="$T/ch-ok"` 로 두고 `$T/ch-ok/deep.config.toml` 을 만든다. 실제 `~/.codex` 가 새지 않게 한다.
  - `$T/proj` 를 기본 브랜치가 있는 레포로 만든다: `git init -q`, 빈 커밋, `git update-ref refs/remotes/origin/main HEAD`, `git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main`. 커밋에는 `-c user.name=t -c user.email=t@t -c commit.gpgsign=false` 를 준다.
  - `$T/proj-nohead` 는 `git init` 과 빈 커밋만 한다.
  - 러너 셋 반복 안 단언(`<tag>` 는 code=`quality-gates` · artifact=`quality-gates artifact` · docreview=`docreview`):
    - cfg-empty: `$T/err.$name` 에 `codex_profile` 과 `값의 출처` 가 없다
    - cfg-deep: 같은 둘이 없다(rc 0 은 조용하다) — 지금은 `값의 출처` 가 새어 실패
    - cfg-bad:
      - `grep -c codex_profile` == 1
      - 그 줄이 `^\[<tag>\] codex_profile 을 읽지 못해 -p 없이 돈다 — .*따옴표가 닫히지 않았다` 에 맞는다
      - 옛 `\(3\)` 단언은 지운다
    - 새 cfg-bad2(Review Focus 5): 사용자 파일 `---\nmodel_top: zz\ncodex_profile: "x\n---\n`. `grep -c codex_profile` == 1 이다.
    - 새 proj-nohead + cfg-empty(D1.1): `grep -c codex_profile` == 1 이고, 그 줄이 `^\[<tag>\] codex_profile 을 레포 설정에서 읽지 못했을 수 있어 -p 없이 돈다 — .*기본 브랜치를 알 수 없어` 에 맞는다. `값의 출처` 는 없다. `run_runner` 에 프로젝트 폴더 인자를 더한다(기본 `$T/proj`).
  - nomod 단언 → `codex_profile 을 읽지 못해 -p 없이 돈다 — model_tier.py 없음`
  - nosib 단언 → `codex_profile 을 읽지 못해 -p 없이 돈다 — .*플러그인을 다시 설치하면 고쳐진다` (#416-13). 양성 짝: 같은 `sroot` 에 `cp -L "$QG/scripts/repo_defaults.py" "$T/sroot/scripts/"` 로 되돌린 뒤 code 러너 → `-p` 1개, 다음 인자 `deep`
  - 프로필 자리(code 러너 하나, cfg-deep, 경우마다 `CODEX_HOME` 을 바꿔 부른다):

    | 경우 | 폴더 내용 | `-p` 수 | stderr 의 `codex_profile` 줄 |
    |---|---|---|---|
    | `ch-legacy` | `config.toml`: `[profiles.deep]\nmodel = "x"\n` + `deep.config.toml` | 0 | 옛 표 글 그대로(`<폴더>` = `$T/ch-legacy`) |
    | `ch-quoted` | `config.toml`: `  [profiles."deep"]  # c\n` | 0 | 옛 표 글 |
    | `ch-missing` | 빈 폴더 | 1 | 새 자리 없음 글 그대로 |
    | `ch-ok` | `deep.config.toml` 만 | 1 | 없음 |
    | `ch-other` | `config.toml`: `[profiles.other]\n` + `deep.config.toml` | 1 | 없음 |
    | `ch-top` | `config.toml`: `profile = "deep"\n` + `deep.config.toml` | 1 | 없음 (D12) |
    | `ch-env` ① | `CODEX_HOME=""`, `HOME=$T/home` 에 `.codex/deep.config.toml` | 1 | 없음 |
    | `ch-env` ② | `env -u CODEX_HOME -u HOME` | 1 | 없음 |
- [ ] **Step 2: 실패를 확인한다** — `bash plugins/quality-gates/tests/test_codex_profile_arg.sh`
- [ ] **Step 3: 세 벌을 고친다** — `bash -n` 으로 세 파일을 확인한다. `grep -E` 역참조를 이 기계(BSD)에서 확인한다.
- [ ] **Step 4: 통과를 확인한다** — 위 테스트 · `bash shared/tests/test_copy_of_contract.sh` · `bash shared/tests/test_no_new_duplication.sh` · `bash shared/tests/test_docreview_copy_set.sh` 끝 줄 실패 0
- [ ] **Step 5: 커밋** — `fix(codex): codex_profile 이 안 먹는 까닭을 한 줄로 알린다 · 옛 프로필 표면 -p 를 뺀다`

### Task 10: 문서 비평 러너 — runner_common 없음 (#417-1)

**Files:**
- Modify: `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh:121-128`
  - `runner_common.sh` 가 파일로 있으면 지금처럼 서브셸에서 싣고 부른다. `codex_profile_name` 의 stderr 는 막지 않는다 — `2>/dev/null` 은 `.` 에만 둔다.
  - 없으면 정해진 글을 stderr 에 내고 `-p` 없이 간다.
- Test: `plugins/quality-gates/tests/test_codex_profile_arg.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - `$T/aroot` 에 `cp -RL "$QG/scripts" "$QG/references"` 하고 `scripts/runner_common.sh` 를 지운다.
  - artifact 러너를 cfg-deep 으로 돌려 단언한다.
    - codex 에 닿았다(양성 짝)
    - `-p` 0
    - stderr 에 정해진 글이 한 줄로 있다(`assert_file_grep` 로 `^\[quality-gates artifact\] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음$`)
- [ ] **Step 2: 실패를 확인한다**
- [ ] **Step 3: 구현한다** — `bash -n` 확인
- [ ] **Step 4: 통과를 확인한다** — `bash plugins/quality-gates/tests/test_codex_profile_arg.sh` 끝 줄 실패 0
- [ ] **Step 5: 커밋** — `fix(qg): 문서 비평 러너가 runner_common 을 못 실으면 사유 한 줄`

### Task 11: 경고를 보이는 지침 세 자리 (#417-2)

**Files:**
- Modify — 정해진 「지침 문장」 을 그대로 둔다:
  - `plugins/quality-gates/skills/quality-pipeline/SKILL.md:570` — `DISABLE_SPEC_CONFORMANCE` 줄을 보이라는 문장 바로 뒤
  - `plugins/quality-gates/skills/artifact-critique/SKILL.md:238` — `run_artifact_codex_reviewer.sh` 를 부르는 줄 바로 다음 줄
  - `shared/docreview/references/reviewing-document.md:19` — 4단계 본문 끝
- 문서 리뷰 세 자리(spec-review · reviewing-brief · intent-sync)의 SKILL 이 `reviewing-document.md` 를 가리키는지 `git grep -n reviewing-document.md -- 'plugins/*/skills/*/SKILL.md'` 로 확인한다. 세 줄이 나와야 한다. 하나라도 빠졌으면 멈추고 보고한다.
- Test: `shared/tests/test_model_tier_sites.sh` (「qg: 외부 리뷰어 문장 · README」 절 뒤에 새 절)

- [ ] **Step 1: 실패하는 단언을 쓴다**
  - 세 파일마다 `assert_contains "$(cat <파일>)" '<지침 문장>'` 을 둔다.
  - 양성 대조: 첫 파일에서 그 문장을 `grep -vF` 로 뺀 사본을 만든다. 거기서 `assert_not_contains` 로 바늘이 그 문장에만 있음을 보인다.
- [ ] **Step 2: 실패를 확인한다** — `bash shared/tests/test_model_tier_sites.sh`
- [ ] **Step 3: 세 자리에 문장을 둔다**
- [ ] **Step 4: 통과를 확인한다** — 위 테스트 · `bash plugins/quality-gates/tests/test_skill_run_contract.sh` · `bash shared/tests/test_docreview_copy_set.sh` 끝 줄 실패 0
- [ ] **Step 5: 커밋** — `docs(qg): 러너의 codex_profile 줄을 그대로 보이라는 지침`

### Task 12: PR 2 판 올림 · 미룸 표 · PR

**Files:**
- Modify: 두 `plugin.json`
  - 머지된 PR 1 의 판에서 다음 minor 로 올린다. 예상: qg 19.1.1 → 19.2.0, spec-distill 12.7.1 → 12.8.0
  - 올리기 전에 `git show origin/main:<경로>` 로 기준 판을 직접 견준다 — 같은 판으로 올리면 조용히 합쳐진다.
- Modify: 두 `CHANGELOG.md` — `### Changed`(출력 머리 · 레포 밖 라벨 · 값 검사) · `### Fixed`(나머지)
- Modify: `docs/superpowers/specs/2026-12-06-model-routing-design.md` 의 `## 미룸` 표 — #416 · #417 행의 「받는 곳」 칸에 「PR <번호> (2026-12-07 후속 설계)」 를 적는다

- [ ] **Step 1: 판 · CHANGELOG · 미룸 표를 고친다**
- [ ] **Step 2: 확인한다** — `bash shared/tests/test_changelog_integrity.sh` · `python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py` 끝 줄 실패 0
- [ ] **Step 3: 커밋하고 PR 을 연다**
  - 커밋: `chore(release): qg 19.2.0 · spec-distill 12.8.0`
  - PR 본문은 한국어로 쓴다. #416 · #417 을 닫는 줄과 설계문서 경로를 싣는다.
  - 머지 전 대조와 qg 는 이 PR 에서 한 번 돈다.
