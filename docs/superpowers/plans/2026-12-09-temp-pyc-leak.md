# 임시 파일 · .pyc 를 만든 쪽이 치운다 — 구현 계획 (#392)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 스위트를 돌린 뒤와 qg · codex 러너를 쓴 뒤에, 시스템 임시 폴더와 `.pyc` 캐시에 새로 남는 것이 없게 한다. 앞으로 남기는 테스트는 스위트가 실패로 알린다.

**Architecture:**
- `run-all.sh` 가 대상마다 빈 `TMPDIR` 를 주고, 끝나면 남은 것을 `FAILED` 줄로 알린 뒤 지운다. `PYTHONDONTWRITEBYTECODE=1` 도 준다.
- macOS `mktemp` 는 `-t` 나 템플릿 없이 부르면 `TMPDIR` 를 무시한다. 그래서 그런 꼴을 경로 템플릿으로 바꾸고, 다시 들어오지 못하게 락으로 막는다.
- 설치본 쪽에서는 codex 러너 둘과 qg 실행 임시 폴더가 스스로 치운다.

**Tech Stack:** bash 3.2(macOS `/bin/bash`), python3 unittest, node --test

**Spec:** `docs/superpowers/specs/2026-12-09-temp-pyc-leak-design.md`

## Global Constraints

- 템플릿 꼴은 정확히 `mktemp [-d] "${TMPDIR:-/tmp}/<이름>.XXXXXX"` 이다. 이름이 없던 자리는 `tmp` 를 쓴다.
- `-t 이름-XXXXXX` 은 `"${TMPDIR:-/tmp}/이름.XXXXXX"` 로 바꾼다. 끝의 `-X…` · `.X…` 를 떼고 `.XXXXXX` 를 붙인다.
- 셸은 bash 3.2 에서 돈다.
  - `$var` 바로 뒤에 한글이 오면 `${var}` 로 쓴다.
  - `LC_ALL=en_US.UTF-8` 을 명령에 붙이지 않는다.
- 새 셸 테스트는 `chmod +x` 하고 git 모드 100755 인지 확인한다. 새 Python 은 파일 열기에 `encoding="utf-8"` 를 적는다.
- 사람에게 보이는 글(FAILED 줄 · stderr)은 한국어로 쓴다.
- 커밋은 `<type>(<scope>): <한국어 설명>` 꼴로 쓰고, 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` 를 단다.
- 전체 스위트는 Task 5 에서 한 번, 머지 전 대조로 한 번만 돈다.
  - 다른 세션의 `run-all.sh` · `merge_check.py run` 이 돌고 있으면 끝나기를 기다린다.
  - 그 밖에는 바뀐 대상만 돈다(`SUITE_ONLY_FAILED_FILE` 또는 파일 직접 실행).

## Review Focus

1. **이름에 공백이나 줄바꿈이 든 파일을 남긴 대상.** `FAILED` 줄은 한 줄로 남아야 한다. 줄바꿈 이름이 두 줄로 쪼개지면 결과 목록의 꼴이 깨진다. → Task 1 의 `test_leftover_name_with_newline_stays_one_line`
2. **쓰기 권한을 뺀 폴더를 남긴 대상.** `rm -rf` 가 실패하면 대상 임시 폴더가 바깥에 남는다. 지우기 전에 권한을 되돌려야 한다. → Task 1 의 `test_readonly_leftover_still_removed`
3. **`run-tmp.txt` 가 `qg-run.` 이 아닌 폴더를 가리킬 때.** 손상되거나 모델이 잘못 채운 경우다. 지우지 않고 알려야 한다. → Task 3 의 `rv_guard_refuses_foreign_dir`
4. **RV 를 만들기 전에 끝난 실행(trivia · scope-empty).** `run-tmp.txt` 가 없으면 지우는 펜스는 아무 일 없이 rc 0 으로 끝나야 한다. → Task 3 의 `rv_remove_noop_without_record`
5. **테스트가 끝난 뒤에도 배경 프로세스가 `TMPDIR` 에 쓰는 경우.** 리뷰에서만 본다. 지운 뒤 새로 생기는 것은 잡지 못한다는 것을 알고 넘어간다.

---

### Task 1: run-all 이 대상마다 임시 폴더를 주고 남은 것을 실패로 알린다

**Files:**
- Modify: `tools/suite/run-all.sh`
- Create: `tools/suite/test_suite_leftovers.py`

**Interfaces:**
- Produces: 남긴 것 한 줄의 꼴
  - `FAILED <대상>: 임시 파일을 남겼다 — <n>개: <이름들>`
  - `<이름들>` 은 `ls -A` 순서의 앞 3개다. 줄바꿈은 `?` 로 바꾸고, 이름끼리 ` · ` 로 잇는다.
  - 대상 이름은 기존 `emit` 의 것과 같다(셸 파일 경로 · Python 폴더 · node 파일).
- Produces: 대상마다 `TMPDIR=<빈 폴더>` 를 주고, 바퀴 전체에 `PYTHONDONTWRITEBYTECODE=1` 을 export 한다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_suite_leftovers.py` 에 `RepoMixin` 을 섞은 `LeftoverTests` 를 둔다. 도우미는 `test_suite_timing` 의 `RepoMixin` · `BASH` · `NODE` 를 가져다 쓴다. 각 테스트는 셸 · Python · node 대상 파일을 `make_repo` 로 만든다.
  - `test_sh_leftover_fails`
    - 셸 테스트가 `touch "$TMPDIR/left"` 만 한다.
    - 결과 `(rc, out)` 이 `(1, "FAILED shared/tests/test_left.sh: 임시 파일을 남겼다 — 1개: left\n")` 이다.
  - `test_clean_targets_pass` (양성 짝)
    - 셸 테스트는 `d="$(mktemp -d "$TMPDIR/x.XXXXXX")"; rm -rf "$d"` 를 한다.
    - Python 테스트는 `tempfile.mkdtemp()` 로 만들고 `shutil.rmtree` 로 지운다.
    - 결과가 `(0, "")` 이다.
  - `test_py_dir_leftover_fails`
    - `plugins/p/tests/test_u.py` 가 `tempfile.mkstemp(prefix="keep-")` 를 남긴다.
    - out 이 `FAILED plugins/p/tests: 임시 파일을 남겼다 — 1개: keep-` 로 시작하고 rc 는 1 이다.
  - `test_node_leftover_fails`
    - node 가 없으면 건너뛴다.
    - node 테스트가 `fs.writeFileSync(path.join(os.tmpdir(),"n-left"),"")` 를 한다.
    - out 이 `FAILED plugins/p/tests/n.test.mjs: 임시 파일을 남겼다 — 1개: n-left\n` 이다.
  - `test_each_target_gets_own_empty_tmpdir`
    - 셸 테스트 둘이 각자 확인한다: `[ -z "$(ls -A "$TMPDIR")" ]`, `[ "$TMPDIR" != "$OUTER" ]`.
    - `OUTER` 는 하니스의 `self.tmp` 로 테스트 파일에 박는다.
    - 둘 다 `touch "$TMPDIR/a"` 를 한다.
    - out 은 두 대상의 남긴 줄 두 개뿐이고, `✗` 줄은 없다.
  - `test_failure_and_leftover_both_reported`
    - 셸 테스트가 `touch "$TMPDIR/z"; echo "  ✗ broke"; exit 1` 을 한다.
    - out 이 `FAILED …: broke` 와 남긴 줄, 두 줄이다(정렬된 순서).
  - `test_pythondontwritebytecode_exported`
    - 셸 테스트가 `[ "${PYTHONDONTWRITEBYTECODE:-}" = 1 ] || { echo "  ✗ pyc"; exit 1; }` 를 한다.
    - 결과가 `(0, "")` 이다.
  - `test_target_tmpdirs_removed`
    - 남기는 대상과 깨끗한 대상을 섞어 돈다.
    - 돈 뒤 `self.tmp` 바로 아래에 `run-all.` 로 시작하는 항목이 없다.
  - `test_leftover_name_with_newline_stays_one_line`
    - `touch "$TMPDIR/$(printf 'a\nb')"` 를 한다.
    - out 이 정확히 한 줄이고 `1개: a?b` 로 끝난다.
  - `test_readonly_leftover_still_removed`
    - `mkdir "$TMPDIR/ro"; touch "$TMPDIR/ro/f"; chmod 500 "$TMPDIR/ro"` 를 한다.
    - 남긴 줄이 나오고, 돈 뒤 `self.tmp` 아래에 `run-all.` 항목이 없다.

- [ ] **Step 2: 실패를 확인한다.**
  - Run: `python3 tools/suite/run_unittest_dir.py tools/suite`
  - Expected: `LeftoverTests` 의 테스트들이 FAIL 하고, 기존 `test_suite_timing` · `test_suite_only_failed` 는 통과한다.

- [ ] **Step 3: `run-all.sh` 를 고친다.**
  - 위쪽에 `export PYTHONDONTWRITEBYTECODE=1` 을 둔다.
  - 함수 `tmp_open` 을 둔다.
    - `TD="$(mktemp -d "$LIST.t.XXXXXX")"` 로 만든다.
    - 실패하면 `TD=""` 로 둔다.
  - 함수 `tmp_close <대상>` 을 둔다.
    - `TD` 가 비었으면 `FAILED <대상>: 대상 임시 폴더를 만들지 못했다` 를 낸다.
    - 아니면 남은 항목을 센다. 0 보다 크면 Interfaces 의 줄을 낸다.
    - 그 뒤 `chmod -R u+rwx -- "$TD" 2>/dev/null; rm -rf -- "$TD"` 를 한다.
  - 대상 실행 셋을 `tmp_open` 과 `TMPDIR="$TD" <원래 명령>` 과 `tmp_close "$f"`(또는 `"$d"`)로 감싼다. `emit` · `timing_mark` 의 순서는 그대로 둔다.
  - EXIT trap 에 `rm -rf -- "$LIST".t.*` 를 더한다. 그 전에 권한을 되돌리는 것도 같다.
  - 머리 주석에 두 줄을 더한다.
    - 대상마다 빈 `TMPDIR` 를 주고, 남기면 실패로 친다.
    - `PYTHONDONTWRITEBYTECODE=1` 을 준다.

- [ ] **Step 4: 통과를 확인한다.**
  - Run: `python3 tools/suite/run_unittest_dir.py tools/suite`
  - Expected: 출력에 `FAIL:` · `ERROR:` 줄이 없다.

- [ ] **Step 5: 커밋한다.**
  - 메시지: `fix(suite): 대상마다 임시 폴더를 주고 남기면 실패로 친다 (#392)`

### Task 2: codex 러너 둘이 작업 폴더를 지운다

**Files:**
- Modify: `plugins/quality-gates/scripts/run_codex_reviewer.sh`
  - 148행 trap
  - 167행 mktemp
- Modify: `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh`
  - 100행 trap
  - 111행 mktemp
- Modify: `shared/docreview/scripts/run_docreview_codex_reviewer.sh`
  - 90행 mktemp 꼴만 바꾼다. trap 은 이미 지운다.
  - 이 파일은 plugins 둘이 링크로 싣는다.
- Create: `plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh`

**Interfaces:**
- Consumes: 기존 러너 테스트의 가짜 codex 준비. `test_codex_runner_degrade_contract.sh` 의 형제 복사 방식과 `tests/lib/codex_observation.sh` 를 읽고 그대로 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - 러너 셋 각각을 빈 폴더 `$tmp/tdir` 을 `TMPDIR` 로 주고 두 경로로 돌린다.
    - (가) 가짜 codex 가 정상 응답을 낸다.
    - (나) 가짜 codex 가 rc 1 로 죽는다.
  - 단언은 셋이다.
    - 러너가 끝난 뒤 `ls -A "$tmp/tdir"` 가 비었다. 메시지는 `<러너> <경로>: 작업 폴더가 남지 않는다`.
    - 산출물(`--output`)은 `$tmp/out` 아래에 있고 0바이트가 아니다.
    - 양성 대조: 러너가 도는 동안 `$tmp/tdir` 아래에 작업 폴더가 생겼다. 가짜 codex 가 자기 cwd 나 프롬프트 경로를 `$tmp/seen` 에 적게 하고, 그 경로가 `$tmp/tdir/` 로 시작하는지 본다.
  - 양성 대조가 없으면 "아예 다른 곳에 만들어서 비었다"를 통과로 읽는다.
  - 파일 머리 주석에 이 테스트가 막는 실패를 적는다. 스위트 한 번에 러너 폴더 1,096개가 남았다(2026-12-09 측정).
  - `chmod +x` 한다.
- [ ] **Step 2: 실패를 확인한다.**
  - Run: `bash plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh`
  - Expected:
    - qg 러너 둘이 비었는지 보는 단언에서 `✗` 가 난다.
    - 세 러너 모두 양성 대조에서 `✗` 가 난다. 아직 `-t` 꼴이라 `TMPDIR` 밖에 만들기 때문이다.
- [ ] **Step 3: 러너를 고친다.**
  - qg 러너 둘의 trap 맨 앞에 `[ -n "${SCRATCH:-}" ] && rm -rf -- "$SCRATCH";` 를 더한다. 선례는 docreview 러너 92행이다.
  - 러너 셋의 mktemp 를 Global Constraints 꼴로 바꾼다. 이름은 `qg-codex-rev` · `qg-art-codex` · `docreview-codex` 이다.
- [ ] **Step 4: 통과를 확인한다.**
  - Run: 새 테스트, 그리고 `bash plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh`, `bash plugins/quality-gates/tests/test_artifact_codex_reviewer.sh`
  - Expected: `✗` 가 없다.
- [ ] **Step 5: 커밋한다.**
  - 메시지: `fix(qg): codex 러너가 끝날 때 작업 폴더를 지운다 (#392)`

### Task 3: qg 실행 임시 폴더(RV)를 끝에서 지운다

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`
  - Step 3 「실행 임시 폴더 · 의도 원본」 펜스(371행 근처)
  - P2 setup 펜스
  - Final verdict 「리뷰 트리 지우기」 옆(1405행 근처)
- Modify: `plugins/quality-gates/references/state-file-format.md`
  - 세션 폴더 파일 목록에 `run-tmp.txt` 를 더한다(목록이 있으면).
- Modify: `plugins/quality-gates/tests/test_slot_files.sh`
  - 319행 · 340행의 `RV="$(mktemp -d)"` 리터럴
- Modify: `plugins/quality-gates/tests/test_detector_failure_e2e.sh`
  - 47행 리터럴
- Create: `plugins/quality-gates/tests/test_run_tmp_cleanup.sh`

**Interfaces:**
- Produces: `$RD/run-tmp.txt`. 한 줄로 RV 절대 경로를 적는다.
- Produces: RV 꼴은 `"${TMPDIR:-/tmp}/qg-run.XXXXXX"`.
- Produces: 지우는 펜스의 출력.
  - 지웠으면 `run-tmp: removed`
  - 기록이 없으면 아무것도 내지 않는다.
  - 거부하면 stderr 에 `[quality-gates] 실행 임시 폴더 기록이 qg-run. 폴더를 가리키지 않아 지우지 않았다 — <경로>` 를 낸다.
  - 세 경우 모두 rc 0 이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - `test_run_tmp_cleanup.sh` 는 `test_slot_files.sh` 의 `fence_run` 방식을 쓴다. 펜스 추출기 `$FENCE` 로 SKILL.md 펜스를 뽑아 임시 git 저장소에서 돌린다.
  - 펜스는 첫 줄 표지로 찾는다.
    - RV 펜스: `RV="$(mktemp -d "${TMPDIR:-/tmp}/qg-run.XXXXXX")"`
    - 지우는 펜스: `run-tmp: removed` 를 담은 펜스
  - 셀은 넷이다.
    - `rv_records_path`: RV 펜스를 돈 뒤 `$RD/run-tmp.txt` 의 내용이 `RV: ` 줄의 경로와 같다. 경로의 마지막 이름은 `qg-run.` 으로 시작하고, `TMPDIR` 아래에 있다.
    - `rv_remove_deletes_and_clears`: 이어서 지우는 펜스를 돌면 RV 폴더와 `run-tmp.txt` 가 없고, 출력에 `run-tmp: removed` 가 있다.
    - `rv_remove_noop_without_record`: `run-tmp.txt` 없이 돌면 rc 0 이고 출력이 비었다.
    - `rv_guard_refuses_foreign_dir`: `run-tmp.txt` 에 `$T/keepme`(기존 폴더, 안에 파일 하나)를 적고 돌면 그 폴더와 파일이 남는다. stderr 에는 Interfaces 의 거부 줄이 나오고 rc 는 0 이다.
  - `p2_sweeps_stale_rv` 셀도 둔다.
    - `run-tmp.txt` 가 남은 `qg-run.` 폴더를 가리키는 상태를 만든다.
    - 그 상태에서 P2 setup 펜스를 돌리면 폴더와 기록이 없다.
    - P2 펜스를 그대로 돌리기 어렵다면, P2 가 부르는 같은 지우기 줄만 뽑아 돌린다. 그 줄이 P2 펜스 안에 있다는 것을 grep 으로 함께 핀한다.
  - `chmod +x` 한다.
- [ ] **Step 2: 실패를 확인한다.**
  - Run: `bash plugins/quality-gates/tests/test_run_tmp_cleanup.sh`
  - Expected: 펜스를 찾지 못해 `✗` 가 난다.
- [ ] **Step 3: SKILL.md 를 고친다.**
  - **RV 펜스**
    - mktemp 를 RV 꼴로 바꾼다.
    - 바로 뒤에 `printf '%s\n' "$RV" > "$RD/run-tmp.txt"` 를 둔다. 실패하면 RV 를 지우고 기존 멈춤 문구와 같은 꼴로 멈춘다.
    - 설명 문단에 한 줄을 더한다: 경로를 세션 폴더에 적고, 끝에서 「실행 임시 폴더 지우기」 가 지운다.
  - **지우는 펜스 「실행 임시 폴더 지우기」**
    - 「리뷰 트리 지우기」 바로 앞에 둔다.
    - 설명은 리뷰 트리와 같은 말로 쓴다: 실행이 어느 경로로 끝나든(최종 판정 · 중간 멈춤) 마지막에 돈다.
    - 본문은 이 순서로 한다.
      1. `run-tmp.txt` 가 있으면 경로를 읽는다.
      2. 경로의 basename 이 `qg-run.*` 이고 폴더이면 `rm -rf` 로 지운다.
      3. `run-tmp.txt` 를 지운다.
      4. 앞의 조건에 맞지 않으면 거부 줄을 낸다.
  - **P2 setup**
    - P2 의 `rm -f` 목록보다 앞에 같은 지우기 줄을 둔다(앞 실행이 끊겨 남긴 폴더를 지우기 위해).
    - `run-tmp.txt` 는 P2 의 `rm -f` 목록에 넣지 않는다. 지우는 줄이 처리한다.
  - **문서 동기화:** Flow 그림이나 Requirement index 에 RV 수명이 적혀 있으면 맞춘다.
- [ ] **Step 4: 기존 리터럴 핀을 새 꼴로 바꾼다.** `test_slot_files.sh` · `test_detector_failure_e2e.sh` 를 고친다.
- [ ] **Step 5: 통과를 확인한다.**
  - Run: `python3 tools/suite/run_unittest_dir.py plugins/quality-gates/tests`, 그리고 `plugins/quality-gates/tests/test_*.sh` 중 `SKILL.md` 를 읽는 파일 전부. 목록은 `grep -l 'quality-pipeline/SKILL.md' plugins/quality-gates/tests/*.sh` 로 낸다.
  - Expected: `FAIL:` · `ERROR:` · `✗` 가 없다.
  - 특히 펜스 개수나 P2 목록을 세는 락이 깨지면, 그 락의 기대값을 이 변경에 맞춘다. 기대값을 바꾼 까닭은 커밋 본문에 적는다.
- [ ] **Step 6: 커밋한다.**
  - 메시지: `fix(qg): 실행 임시 폴더를 끝에서 지운다 (#392)`

### Task 4: 옛 mktemp 꼴을 막는 락과 기계 치환

**Files:**
- Create: `tools/suite/test_mktemp_template.py`
- Modify: 락이 찾는 자리 전부. 2026-12-09 기준 셸 504곳 · md 6곳이고 `docs/` 는 제외한다. Task 2 · 3 에서 이미 바꾼 자리는 빠진다.

**Interfaces:**
- Produces: `find_bare_mktemp(text: str) -> list[int]`. 위반 줄 번호(1부터)를 낸다.
- Produces: 락의 범위는 `git ls-files -s` 중 모드가 120000 이 아닌 `plugins/**` · `shared/**` · `tools/**` 의 `.sh` · `.md` · `.py` 파일이다.
  - 락 파일 자신(`tools/suite/test_mktemp_template.py`)은 범위에서 뺀다. 판정 규칙을 재는 예시 문자열이 들어 있기 때문이다.
  - 이 제외는 `test_lock_file_excluded_by_name_only` 셀로 핀한다. 같은 예시를 다른 이름의 임시 파일에 두면 잡혀야 한다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 두 클래스를 둔다.
  - `MatcherTests` 는 양성 · 음성 짝이다.
    - 위반으로 잡을 것:
      - `x="$(mktemp)"`
      - `x="$(mktemp -d)"`
      - `x=$(mktemp -d -t qg-x-XXXXXX)`
      - `e="$(mktemp 2>/dev/null || printf /dev/null)"`
      - `` x=`mktemp -d` ``
      - `mktemp -d; echo`
      - `x="$(mktemp -q -d)"`
    - 잡지 않을 것:
      - `x="$(mktemp -d "${TMPDIR:-/tmp}/a.XXXXXX")"`
      - `x="$(mktemp "$base/docreview-nofield-tmp.XXXXXX")"`
      - `# mktemp -d 는 TMPDIR 를 무시한다`
      - `` `mktemp` 은 다음 셸이 재발견하지 못한다 ``
      - `tempfile.mkdtemp()`
  - 판정 규칙은 이렇다.
    - 줄에서 `mktemp` 가 명령 낱말로 나온 자리마다 본다. 명령 낱말이란 줄 머리 · 공백 · `$(` · `` ` `` · `;` · `|` · `&` 뒤에 나온 것이다.
    - 그 자리부터 명령 끝까지 본다. 명령 끝은 `)` · `;` · `|` · `&` · `` ` `` · 줄 끝 중 처음 나오는 것이다.
    - 그 사이에 `XXX` 가 없으면 위반이다.
    - 단, 그 자리 앞에 공백 뒤 `#` 가 있으면(셸 주석) 위반이 아니다. `` `mktemp` `` 꼴의 인라인 코드도 위반이 아니다.
  - `RepoSweepTests.test_no_bare_mktemp` 는 범위 파일 전부에 `find_bare_mktemp` 를 돌린다.
    - 위반이 하나라도 있으면 실패한다.
    - 실패 메시지는 `<경로>:<줄>` 을 전부 나열하고, 고칠 꼴(Global Constraints)을 한 줄 적는다.
- [ ] **Step 2: 실패를 확인한다.**
  - Run: `python3 tools/suite/run_unittest_dir.py tools/suite`
  - Expected:
    - `MatcherTests` 는 통과한다.
    - `test_no_bare_mktemp` 는 FAIL 하고, 위반이 수백 줄이다.
  - 위반 수를 원장에 적는다. 같은 범위의 측정값 510 에서 크게 벗어나면, 판정 규칙이 무엇을 놓치거나 더 잡는지 먼저 확인한다.
- [ ] **Step 3: 치환 도구를 작업 폴더(plan workspace)에 쓰고 돌린다.** 이 도구는 커밋하지 않는다.
  - 도구는 `find_bare_mktemp` 를 import 해 같은 자리만 고친다.
    - `-t NAME` 은 Global Constraints 의 규칙대로 바꾼다.
    - 플래그만 있는 꼴은 끝에 `"${TMPDIR:-/tmp}/tmp.XXXXXX"` 를 더한다. `-d` · `-q` 플래그는 그대로 둔다.
  - `\$(mktemp` 처럼 이스케이프된 자리, 또는 한 줄에 위반이 둘 이상인 자리는 고치지 않는다. 목록으로 내고 손으로 고친다.
  - 바꾼 파일마다 검증한다.
    - `.sh` 는 `bash -n` 을 통과한다.
    - `.md` 는 바뀐 줄을 눈으로 확인한다. 6곳이다.
    - `nofield_profiles.sh` 같은 기존 템플릿 꼴은 손대지 않았다.
- [ ] **Step 4: 통과를 확인한다.**
  - Run: `python3 tools/suite/run_unittest_dir.py tools/suite`
  - Expected: `FAIL:` · `ERROR:` 가 없다.
  - 또 `git diff --stat` 의 파일 수가 Step 2 의 위반 파일 수와 맞는다(Task 2 · 3 에서 고친 것 제외).
- [ ] **Step 5: 바뀐 테스트 파일을 돈다.**
  - 바뀐 `test_*.sh` 목록을 `SUITE_ONLY_FAILED_FILE` 꼴(`<경로>: x` 줄)로 만들어 `bash tools/suite/run-all.sh` 로 돈다.
  - Expected: 새 실패가 `임시 파일을 남겼다` 줄뿐이다. 이것은 Task 5 의 입력이고, 목록을 원장에 적는다.
  - `✗` · `FAIL:` 로 된 실패가 나오면 치환이 동작을 바꾼 것이다. 그 자리를 고친다.
- [ ] **Step 6: 커밋한다.**
  - 메시지: `fix(test): mktemp 를 TMPDIR 를 따르는 꼴로 바꾸고 옛 꼴을 막는다 (#392)`

### Task 5: 새는 테스트를 고친다

**Files:**
- Modify: 스위트가 `임시 파일을 남겼다` 로 알린 테스트들. 2026-12-09 측정에서 미리 알려진 것은 이렇다.
  - `plugins/quality-gates/tests/test_run_test_selection.sh`, `test_runner_adapters.sh`
    - 남긴 것: `uv-*.lock`, `tmp*cacert.pem`
  - `plugins/spec-distill/tests/test_grammar_vs_markdown_it.sh`
    - 남긴 것: `uv-*.lock`
  - `shared/tests/fixtures/docreview/nofield_profiles.sh` 를 쓰는 docreview 테스트 11개
    - 남긴 것: `docreview-nofield-<해시>`
  - `plugins/quality-gates/tests` Python 폴더
    - 남긴 것: `tmp*.yaml`

- [ ] **Step 1: 전체 스위트를 한 번 돈다.** Task 1–4 가 들어간 상태다.
  - Run: `bash tools/suite/run-all.sh > <workspace>/suite1.out`
  - Expected: 실패 줄이 모두 `임시 파일을 남겼다` 줄이다. 다른 실패가 있으면 원장에 적고 원인부터 본다(Task 1–4 의 회귀).
- [ ] **Step 2: 대상마다 고친다.** 원칙은 "만든 쪽이 치운다"이다.
  - 셸은 EXIT trap 에 지우기를 더한다. Python 은 `addCleanup` · `tearDown` 으로 지운다.
  - 외부 도구(`uv` 등)가 남기는 것은 그 테스트가 도구를 부를 때 자기 작업 폴더를 `TMPDIR` 로 주고, 그 폴더를 지운다.
  - `docreview-nofield-<해시>` 캐시는 캐시를 만든 쪽이 지운다. 테스트마다 같은 지우기 줄을 복제하지 않도록 한 자리를 찾는다(`cases.sh` 또는 도우미). 그 판단을 원장에 `Ruling:` 으로 적는다.
  - Python 폴더 대상은 폴더 안 모듈을 하나씩 돌려 범인을 찾는다. `PYTHONDONTWRITEBYTECODE=1 TMPDIR=<빈 폴더> python3 -m unittest <모듈>` 처럼 돈다.
- [ ] **Step 3: 고친 대상만 다시 돈다.**
  - Run: Step 1 출력을 `SUITE_ONLY_FAILED_FILE` 로 줘 `bash tools/suite/run-all.sh` 를 돈다.
  - Expected: 출력이 비었고 rc 0 이다.
- [ ] **Step 4: 커밋한다.**
  - 메시지: `fix(test): 테스트가 만든 임시 파일을 스스로 지운다 (#392)`
  - 커밋을 나눠도 된다.

### Task 6: 문서 · 판 올림

**Files:**
- Modify: `docs/testing.md` 「## 망가뜨려 보기」(129행 근처)
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json`, `plugins/quality-gates/CHANGELOG.md`
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`, `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: `docs/testing.md` 에 한 줄을 더한다.** 표 아래에 쓴다: 변이 사본은 바뀐 폴더만 복사하고(플러그인 폴더 또는 `git archive <rev> <path>`), `PYTHONDONTWRITEBYTECODE=1` 로 돌리며, 결과를 적은 뒤 지운다.
- [ ] **Step 2: 판을 정한다.**
  - `git fetch origin` 뒤 `git show origin/main:plugins/<p>/.claude-plugin/plugin.json` 으로 main 의 판을 본다.
  - 그보다 patch 하나 위로 올린다. 오늘 기준 quality-gates 는 19.2.0 → 19.2.1, spec-distill 은 12.9.0 → 12.9.1 이다.
  - `git diff --name-only origin/main...HEAD` 에서 CLAUDE.md 판 올림 규칙에 걸리는 플러그인이 이 둘뿐인지 확인한다. 다른 플러그인이 걸리면 그것도 올린다.
- [ ] **Step 3: CHANGELOG 에 적는다.** 각 플러그인에 `## [<판>] — <오늘>` 과 `### Fixed` 를 둔다.
  - quality-gates 에 적을 것: codex 러너 작업 폴더 지우기, 실행 임시 폴더 지우기, mktemp 꼴.
  - spec-distill 에 적을 것: docreview 러너와 `pr-merge.md` 의 mktemp 꼴.
- [ ] **Step 4: 판과 변경 기록 락을 돈다.**
  - Run: `git grep -l 'CHANGELOG' -- 'plugins/*/tests/*' 'shared/tests/*' 'tools/*'` 로 나온 판 · 변경 기록 락을 돈다.
  - Expected: 통과한다.
- [ ] **Step 5: 커밋한다.**
  - 메시지: `chore(release): quality-gates 19.2.1 · spec-distill 12.9.1 (#392)`
