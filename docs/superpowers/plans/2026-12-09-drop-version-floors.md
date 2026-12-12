# 판 제약 걷어내기(E6) — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 도구의 판을 재거나 견주는 걸음을 모두 지우고 「깔려 있는가」 만 남긴다. 그 원칙을 `docs/plugin-authoring.md` 에 한 줄로 남긴다.

**Architecture:**
- 지우는 일이다. 새로 만드는 파일도 새 의존도 없다.
- 세 자리를 따로 줄인다 — 진입의 의존 확인(`check_deps.py`)과 의존 표, codex 감지기(`detect_codex.sh`), 훅의 Python 해석기(`devbrew-python.sh`).
- skill 이 부르는 명령 줄과 종료 코드 약속(0 · 3 · 2)은 그대로 둔다. 그래서 skill 열 곳은 한 줄씩만 고친다.
- 테스트는 지운 동작의 확인을 지우고, 남는 동작의 확인은 새 동작으로 고친다. 지우는 것은 아래 「지울 · 줄일 확인의 표」 에 있는 것뿐이다.

**Tech Stack:** bash 3.2(macOS `/bin/bash`) · POSIX sh(훅 해석기) · python3 표준 라이브러리(`shutil.which` · `argparse`)

**Spec:** `docs/superpowers/specs/2026-12-09-drop-version-floors-design.md`

## Global Constraints

- **더하지 않는다.** 방어 장치 · 대체 길 · 판 확인 · 새 경고 · 새 알림을 만들지 않는다. 설계문서에 없는 「혹시 모르니」 를 넣지 않는다(사용자 2026-12-09 「안되면 모델이 알아서 대처 할거야 모든걸 다 대비하지 않아도 돼」).
- **화면 글의 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다.** 이 계획은 있는 문구를 줄이기만 한다. 사람만 읽는 문서(README · 의존 표 · `docs/`)의 글자를 무는 테스트도 새로 쓰지 않는다.
- **테스트는 아래 표에 있는 것만 지운다.** 표는 사용자 승인을 받은 것이다. 구현 중에 표에 없는 확인을 지워야 하면 멈추고 지휘자에게 알린다. 고치기(같은 것을 새 동작으로 확인)는 표 밖이어도 된다.
- **구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.** 과제마다 「돌릴 테스트」 에 적힌 파일만 직접 돌린다(`bash <파일>` · `python3 -m unittest <모듈>`). `bash tools/suite/run-all.sh` 를 구현자가 돌리지 않는다. 꼭 돌려야 하면 지휘자가 준 스위트 잠금 줄(`suite_lock.py run --lock <잠금 경로> …`)로만 돈다.
- **판 번호를 미리 정하지 않는다.** 세 플러그인의 판은 Task 6 에서, 그때 기본 브랜치의 판에서 한 번씩 올린다.
- **기본 브랜치는 지휘자가 합친다.** 구현자는 다른 브랜치를 이 브랜치에 합치지 않는다. 줄 번호는 합친 뒤 달라질 수 있으니 이 계획의 줄 번호는 길잡이로만 쓰고, 고칠 자리는 인용한 글자로 찾는다.
- **두 사본은 함께 고친다.**
  - `shared/python/devbrew-python.sh` 와 `plugins/project-init/scripts/devbrew-python.sh` — 둘째 줄의 `# copy-of:` 표시 말고 같아야 한다.
  - `shared/codex/runner_common.sh` 와 `plugins/{quality-gates,spec-distill}/scripts/runner_common.sh` — 표시 줄 말고 같아야 한다.
  - `check_deps.py` · `detect_codex.sh` 는 심볼릭 링크라 정본(`shared/`)만 고친다.
- **셸은 bash 3.2 에서 돈다.** `$var` 바로 뒤에 한글이 오면 `${var}` 로 쓴다. 테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- **변이로 확인할 때**는 `PYTHONDONTWRITEBYTECODE=1` 을 주고, 고친 파일을 먼저 커밋한 뒤 망가뜨리고, `git checkout HEAD -- <파일>` 로 되돌린 다음 `git diff HEAD --stat` 이 비었는지 본다.
- **건드리지 않는 것**(설계 Non-goals).
  - devbrew 가 자기 파일끼리 판을 견주는 곳(`conductor_state.py` · `conductor_ledger.py version` · `conductor_status.py`).
  - 옛 quality-gates 에 `--suite-lock` 을 빼고 다시 부르는 길(`references/qg-review.md`).
  - `pyproject.toml` 의 `requires-python` 값 · `.python-version` · `uv.lock`.
  - 「확인한 판」 기록. 지난 설계문서 · 계획 · 로드맵 · CHANGELOG 의 옛 항목.
- **커밋**은 `<type>(<scope>): <한국어 설명>` 꼴로, pathspec 을 주어 만든다(`git commit -m … -- <경로…>`). 끝에 구현한 모델의 `Co-Authored-By:` 줄을 단다.

## Review Focus

설계가 뜻하지만 글로 다 적지 않은 입력들이다. 줄마다 그것을 확인하는 테스트가 어느 과제에 있는지 적었다.

1. **`--need` 에 스크립트가 모르는 이름이 올 때**(예: `svn`). 표를 읽지 않으니 「행이 없다」 로 멈출 수 없다. `git` · `gh` 와 똑같이 PATH 에서 찾아, 없으면 rc 3 과 `svn 없음`, 있으면 통과한다. → Task 2 걸음 1 의 `entry: 모르는 이름` 둘.
2. **PATH 의 `git` · `gh` 가 깔려는 있지만 `--version` 에 실패하거나 멈추는 것일 때.** 묻지 않으므로 rc 0 이다. → Task 2 걸음 1 의 `entry: 도구를 실행하지 않는다`.
3. **`codex --version` 이 멈추거나 실패하는 codex.** 감지기가 codex 를 실행하지 않으므로 바로 통과한다. → Task 3 걸음 1 의 `Case 6`.
4. **`$DEVBREW_PYTHON` 이 실행 파일이지만 Python 이 아닐 때.** 무시하고 PATH 에서 찾는다. 사유는 환경 변수로만 나간다. → Task 4 걸음 1 의 `A9`.
5. **PATH 의 첫 `python3` 가 답하지 않는 깨진 것이고 뒤에 `python3.x` 가 있을 때.** 다음 `python3` 는 찾지 않고 `python3.*` 로 넘어가 그것으로 훅을 돌린다. → Task 4 걸음 1 의 `I/AC8`.

리뷰에서만 보는 것 — 옛 Python(3.9)에서 훅 코드가 실제로 도는가. 설계가 받아들인 대가라 테스트를 두지 않는다(안 돌면 훅 오류가 보인다).

## 계획이 정한 것

설계의 「Handoff Context — 계획이 정할 것」 다섯이다.

| 정할 것 | 정한 것 | 이유 |
|---|---|---|
| `check_deps.py` 에 남길 꼴 | `entry` 하나. `python` 은 늘 있는 것으로 치고, 그 밖의 이름은 모두 `shutil.which` 로 찾는다. 모르는 이름도 같은 길이다(없으면 rc 3 · `<이름> 없음 · <이름> 을 설치한다`) | 이름마다 갈래를 두지 않아도 되고, 뒤 에픽이 이름을 더할 때 스크립트를 안 고쳐도 된다 |
| 설치 안내의 글자 | 지금 `FIXES` 의 `git` · `gh` 글에서 「하거나 업데이트」 만 뺀다(URL 은 그대로). `python` 항목은 지운다 | `python` 이 없으면 이 스크립트가 돌지 못해 그 글이 나갈 길이 없다 |
| ok 줄 | `[devbrew-deps] ok — python · git · gh` (넘겨받은 이름을 ` · ` 로 잇는다. 판 없음) | 머리 `[devbrew-deps] ok` 를 읽는 skill 열 곳이 그대로 맞는다 |
| 훅 해석기의 「돌아가는 Python 인가」 | 지금의 물음(`-c` 로 major minor 를 찍게 한다)과 답의 꼴 검사(`숫자 공백 숫자`)를 그대로 두고 답을 견주는 것만 지운다 | 이름만 `python3.*` 인 다른 실행 파일을 훅으로 돌리지 않으려면 물어본 답이 근거여야 한다. 고치는 줄이 가장 적다 |
| `$DEVBREW_PYTHON` 을 무시하는 때 | 위 물음에 답하지 못할 때(실행 비트가 없거나 Python 이 아님). 사유 글은 지금의 「실행 불가」 하나만 남는다 | 설계 §4 「실행할 수 없을 때만 무시한다」 |
| 의존 표의 훅 Python 행 | `python` 행에 합치지 않고 `python-hook` 행으로 따로 둔다 | 읽는 쪽이 다르고(진입 · 훅) 없을 때 일도 다르다(멈춤 · 알림 없이 건너뜀). 있는 테스트(`test_python_floor.sh` 축 J)가 이 행 이름으로 훅 있는 플러그인을 가린다 |
| 판을 얼마나 올릴지 | 세 플러그인 모두 minor 한 번. 번호는 Task 6 에서 기본 브랜치 판을 보고 정한다 | 멈추던 자리에서 멈추지 않게 되는 보이는 동작 변화다. 명령 줄과 종료 코드 약속은 그대로라 major 는 아니다 |

## 지울 · 줄일 확인의 표

`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표다. 판정은 모두 「지우기」 또는 「줄이기」 이고 까닭은 하나다 — 지키던 동작을 이 에픽이 지운다(「값 대비 비용」 첫째 줄: 지운 뒤에는 지키는 것을 댈 수 없다). 줄 번호는 이 브랜치의 `8bb84e17f` 기준이다.

| # | 테스트(파일 · 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|---|
| R1 | `shared/tests/test_check_deps.py` 파일 전체 — `VersionTriple` · `SuperpowersVersion` · `ReadTable`(16) · `WriteAtomic`(3) · `MeasurePyYAML`(2) | 지우기 | 판 문자열 읽기 · superpowers 판 읽기 · 의존 표 파서 · 표를 원자적으로 쓰기 · PyYAML 판 재기 | 겹침 없음. 이 함수들을 부르는 다른 테스트(R2 · R14 · `test_team_docs.py`)를 열어 봤고 함께 고친다 | 아니다 |
| R2 | `shared/tests/test_check_deps.sh` §2 — 「최소 판 · 잰 날짜가 채워져 있다」(셋) · 「판 칸이 —인 행」(셋) · 「예외 문장이 한 번」 · pr-review-toolkit 「강도 기록」 · 「재지 못한다고 말한다」 · 실제 qg 진입 「새 행과 상관없이 통과」 와 `deps_stop_only` | 지우기 | 의존 표의 판 칸이 재어져 있고 강도 칸이 맞다 · 표의 새 행 때문에 실제 진입이 멈추지 않는다 | 겹침 없음. 진입 동작은 같은 파일 §5 가 지킨다(열어 봄) | 아니다 |
| R3 | `shared/tests/test_check_deps.sh` §3 · §4 전체(75–244 줄) — `measure` 의 모든 경우와 훅 Python 판 재기 | 지우기 | `measure` 가 표의 판 칸을 고치고 다른 칸은 그대로 둔다 | 겹침 없음 | 아니다 |
| R4 | `shared/tests/test_check_deps.sh` §5 — python 행 99.0.0 비교(둘) · `python-hook` 행을 보지 않는다(둘) · 「최소 판이 빈 행이면 rc 3」 · `deps_stop_only` 양성 대조(셋) | 지우기 | 진입이 표의 최소 판과 견준다 | 겹침 없음. 같은 절의 나머지(낮은 판 · 판 못 읽음 · 없는 이름 · 깨진 표)는 지우지 않고 새 동작으로 뒤집는다 | 아니다 |
| R5 | `shared/tests/test_check_deps.sh` §6 — `measure --today` 날짜 꼴(둘) | 지우기 | `measure` 의 날짜 인자 검사 | 겹침 없음 | 아니다 |
| R6 | `shared/tests/test_python_floor.sh` — 「출하 바닥을 해석기에서 도출했다」 증인 · A12(바닥과 정확히 같은 판) · A8 의 `mentions_found` · `mentions_floor` · A6 의 「건너뛴 뒤 SessionEnd 는 아무것도 찍지 않는다」 · C2 의 `iso_ver` 증인(갈래 넷) · D 의 「출하 바닥의 major 가 3」 · 「개발 바닥 >= 출하 바닥」 · F 전체(아홉) · J 의 「python-hook 행 앞 두 숫자 = 해석기 바닥」 · G 전체(셋) | 지우기 | 훅의 Python 바닥 3.12 와 그 숫자가 README · 의존 표 · 알림에 같게 적혀 있다 | A6 의 SessionEnd 단언은 같은 파일 A8 의 「`$ev` 는 해석에 실패해도 stdout 이 비어 있다」 가 지킨다(열어 봄). 나머지는 겹침 없음. 같은 파일의 다른 축(A · B · C · E · H · I)은 남긴다(파일 전체를 열어 봄) | 아니다. PATH 불신(축 I) · 입력 물려주지 않기(A18) · 알림에 사용자 경로 안 섞기(A14)는 지우지 않는다 — A14 와 축 I 의 픽스처만 고치고 Task 4 에서 변이로 확인한다 |
| R7 | `plugins/quality-gates/tests/test_detect_codex.sh` — Case 6(고장 난 판) · Case 7(낮은 판) · Case 8(못 읽는 판) · Case 9(바닥 이상 통과) · 「AC7: timeout 5 로 감쌌다」 · 「AC7: timeout_binary_missing 이 있다」 | 지우기 | 감지기가 codex 판을 읽어 건너뛴다 · 판 읽기를 timeout 으로 감쌌다 | Case 9 는 같은 파일 Case 2 와 같은 호출이다(열어 봄). 나머지는 겹침 없음 | 아니다. 끄기 설정 · 끄기 변수 · 샌드박스 · 인증(Case 1–5 · 10–15)은 그대로다 |
| R8 | `plugins/spec-distill/tests/test_detect_codex.sh` — Case 6 · Case 8 · Case 9 · Case 10 | 지우기 | R7 과 같다 | 겹침 없음. Case 7(timeout 없음)은 지우지 않고 뒤집는다 | 아니다 |
| R9 | 가짜 codex — `plugins/quality-gates/tests/mocks/{bad-version,below-floor,unreadable-version,below-floor-capturing}` · `plugins/spec-distill/tests/mocks/{bad-version,below-floor,unreadable-version}` | 지우기 | R7 · R8 · R10 · R11 의 준비물 | 이 폴더들을 읽는 테스트를 모두 찾았다(R7 · R8 · R10 · R11 · sd 의 chmod 줄) | 아니다 |
| R10 | `plugins/quality-gates/tests/test_codex_copies_agree.sh` — 두 감지기 사본이 같은 답을 내는지 보는 시나리오 넷 가운데 셋(`bad-version` · `below-floor` · `unreadable-version`) · 가짜 codex 교집합 하한 8 → 5 | 줄이기 | 판 걸음에서도 두 사본이 같은 답을 낸다 · 두 플러그인이 함께 가진 가짜 codex 가 여덟 | `safe-v1` 시나리오와 끄기 변수 축이 남아 두 사본의 일치를 지킨다(열어 봄). 하한은 남는 수 5 로 맞춘다 | 아니다 |
| R11 | `plugins/quality-gates/tests/test_codex_gate_observation.sh` — 「버전 바닥 미달 → codex 0회」 시나리오(skill 마다 한 번) | 지우기 | 감지기가 판 미달로 안 된다고 하면 codex 를 부르지 않는다 | 같은 파일의 미설치 · 끄기 변수 · 감지기 부재 시나리오가 「감지기가 안 된다고 하면 codex 0회」 를 지킨다(열어 봄) | 아니다. 끄기 변수 시나리오는 그대로다 |
| R12 | `plugins/quality-gates/tests/test_skill_codex_skip_prose.sh` — `visible_patterns` 여섯 가운데 넷(`no .*timeout` · `version known-bad` · `version_below_floor` · `version_unreadable`) | 줄이기 | quality-pipeline SKILL.md 의 건너뜀 사유 표에 그 네 줄이 있다 | 겹침 없음. 남는 둘(`Codex CLI not installed` · `auth missing`)과 AC20 · AC21 은 그대로다 | 아니다 |
| R13 | `plugins/spec-distill/tests/test_gh_single_door.sh` — 「판 측정 예외: argv ("gh", "--version") 는 check_deps.py 에 정확히 하나」 와 예외 픽스처(`probe.py`)의 단언 넷 | 지우기 | gh 를 부르는 문이 하나라는 규칙에서 판 재기만 예외로 둔다 · 그 예외가 넓어지지 않는다 | 겹침 없음. 예외가 사라져 규칙이 더 좁아진다. 「예외 파일이 아닌 곳의 gh --version 은 잡는다」 는 남긴다 | 섞였다(130–178 줄 — gh 호출 경계). 지운 뒤 Task 2 에서 변이 하나로 남는 규칙이 무는지 본다 |
| R14 | `plugins/spec-distill/tests/test_superpowers_presence.sh` — 「superpowers 행이 판과 강도 알림으로 있다」 | 지우기 | 의존 표의 superpowers 행에 판과 강도가 있다 | 같은 파일의 91–93 줄과 「없을 때 칸이 지휘자 흐름의 멈춤을 말한다」 가 행의 있음을 지킨다(열어 봄) | 아니다 |
| R15 | `plugins/spec-distill/tests/test_qg_review_readable.sh` — `deps-min-qg` · `deps-low-qg` · `deps-min-qg-suite-lock` · `deps-low-qg-suite-lock`(294–326 줄, 단언 열) | 지우기 | spec-distill 의존 표의 quality-gates 최소 판이 19.0.0 · 18.1.0 이상이고 낮은 판일 때의 일을 적었다 | 겹침 없음 | 아니다 |
| R16 | `plugins/spec-distill/tests/test_workspace_invariance.sh` — 「-suffix 판 문자열의 진입 확인(AC29)」 블록(단언 여섯) | 지우기 | 진입이 `2.45.0-rc1` 같은 판에서 접미사를 떼고 견준다 | 겹침 없음 | 아니다 |

**고쳐서 남기는 확인**(지우기가 아니다 — 같은 자리를 새 동작으로 확인한다. 참고).

- `test_check_deps.sh` §5 — 낮은 판 · 판을 못 읽는 `git` 은 rc 0 으로 뒤집는다. 「표에 없는 이름」 은 「PATH 에 없는 이름」 으로, 「깨진 표면 rc 3」 은 「표가 깨졌거나 없어도 rc 0」 으로 바꾼다.
- `test_python_floor.sh` — A6 · A7(3.9 만 있으면 건너뛴다)은 「3.9 로 훅을 돌린다」 로 뒤집는다. A8 · A9 · A14 · C2 · I/AC8 은 「바닥 미만」 준비물을 「답하는 Python 이 없다」 로 바꾼다.
- sd `test_detect_codex.sh` Case 7 — `timeout` 이 없어도 통과로 뒤집는다.
- `test_superpowers_presence.sh` 의 하위 명령 목록 `entry measure` → `entry`. `test_codex_profile_arg.sh` 의 안내 글자에서 `(0.172 이상)`. `test_team_docs.py` 의 행 이름 집합에서 `claude-code`.

---

### Task 1: 다시 확인

설계가 근거로 든 자리가 지휘자가 기본 브랜치를 합친 뒤에도 그대로인지 본다. 파일을 고치지 않고 커밋도 없다.

**Files:** 없음(읽기만).

- [ ] **걸음 1: 자리 확인**

```bash
git status --short | wc -l                                              # 0
git grep -c '판을 확인하지 못했다' -- 'plugins/*/skills/*/SKILL.md' | wc -l   # 10
git grep -n 'measure' -- 'plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'plugins/*/scripts/*.sh' | grep -c check_deps   # 0 — measure 를 부르는 코드가 없다
grep -c -e 'timeout_binary_missing' -e 'version_unreadable' -e 'known_bad_version' -e 'version_below_floor' shared/codex/detect_codex.sh   # 4
grep -n -e 'timeout_binary_missing' -e 'known_bad_version' -e 'version_below_floor' -e 'version_unreadable' plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md   # 표의 네 줄 + 열거 두 줄
grep -c '(0.172 이상)' shared/codex/runner_common.sh plugins/quality-gates/scripts/runner_common.sh plugins/spec-distill/scripts/runner_common.sh   # 셋 다 1
grep -n '^FLOOR_M' shared/python/devbrew-python.sh plugins/project-init/scripts/devbrew-python.sh   # 파일마다 둘
grep -n '^| 이름 ' plugins/*/dependencies.md                              # 셋 다 다섯 칸 머리
git grep -n -e 'codex_version' -e 'detected_version' -e 'required_version' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md' | grep -v detect_codex.sh | wc -l   # 0 — 감지기 밖에서 읽는 곳이 없다
ls plugins/quality-gates/tests/mocks plugins/spec-distill/tests/mocks     # 아래 표의 폴더가 있다
```

기대와 다르면 — 줄이 사라졌거나 글자가 바뀌었으면 — 고치지 말고 멈춰 지휘자에게 알린다. 다른 로드맵이 skill 의 화면 글을 걷어내는 중이라 「그 밖」 줄(열 곳)과 건너뜀 사유 표가 바뀌었을 수 있다. 그 경우 그 자리의 걸음(Task 2 걸음 6 · Task 3 걸음 5)은 남아 있는 글자에만 적용한다.

- [ ] **걸음 2: 표의 줄 번호 다시 맞추기**

「지울 · 줄일 확인의 표」 의 테스트 파일 가운데 기본 브랜치에서 바뀐 것이 있는지 본다(`git diff 8bb84e17f HEAD --stat -- shared/tests plugins/*/tests`). 바뀐 파일은 케이스 이름으로 자리를 다시 찾는다. 표의 케이스가 이미 없으면 지휘자에게 알린다.

---

### Task 2: 의존 확인과 의존 표

설계 §1 · §2. AC1 · AC2 · AC3 · AC4 를 닫는다.

**Files:**
- Modify: `shared/deps/check_deps.py`(417 줄 → 60 줄쯤)
- Modify: `plugins/{project-init,quality-gates,spec-distill}/dependencies.md`
- Modify: `plugins/*/skills/*/SKILL.md` 열 곳(한 줄씩)
- Test: `shared/tests/test_check_deps.sh`(고침) · `shared/tests/test_check_deps.py`(지움)
- Test: `plugins/spec-distill/tests/{test_gh_single_door.sh,test_superpowers_presence.sh,test_qg_review_readable.sh,test_workspace_invariance.sh,test_team_docs.py}` · `shared/tests/{test_inline_python_isolated.sh,test_python_floor.sh}` · `plugins/quality-gates/tests/test_publish_gh_two_files.sh`(주석)

**Interfaces:**
- Produces: `python3 check_deps.py entry --plugin-root <R> --need <이름,…>`
  - rc 0 · stdout `[devbrew-deps] ok — <이름> · <이름>…`
  - rc 3 · stdout 에 없는 이름마다 `[devbrew-deps] 멈춤 — <이름> 없음 · <설치 안내>`
  - rc 2 · 사용법 오류(argparse). `measure` 도 여기에 든다.
- Produces: 의존 표의 꼴 `| 이름 | 없을 때 |`. Task 4 가 project-init 표의 `python-hook` 행 글을 고친다.

- [ ] **걸음 1: `test_check_deps.sh` 를 새 동작으로 고친다(실패하는 테스트)**

파일 머리 주석을 「`check_deps.py entry` · 플러그인 배포 링크 · 플러그인 의존 목록」 으로 고친다. §1 은 그대로 둔다.

§2 — 표를 스크립트로 읽지 않고 글로 읽는다.

```bash
expected_names() {
  case "$1" in
    spec-distill)  echo "python PyYAML git gh superpowers quality-gates herdr-core" ;;
    quality-gates) echo "python git gh pr-review-toolkit" ;;
    project-init)  echo "python python-hook" ;;
  esac
}
for p in $PLUGINS; do
  f="$ROOT/plugins/$p/dependencies.md"
  # 첫 표만 읽는다 — 머리 줄에서 시작해 표가 끝나는 첫 줄에서 멈춘다
  names="$(awk -F'|' '/^\| 이름 \|/ {t=1; next} t && /^\|---/ {next} t && !/^\|/ {exit} t {gsub(/^ +| +$/, "", $2); printf "%s ", $2}' "$f" | sed 's/ $//')"
  assert_eq "$names" "$(expected_names "$p")" "$p: dependencies.md 의 행 이름"
  assert_file_grep "$f" "^plugin: ${p}\$" "$p: 머리말 plugin 이 플러그인 이름이다"
done
```

표 R2 의 나머지(§2 의 판 칸 · 강도 · `deps_stop_only` · 실제 qg 진입)와 R3(§3 · §4 전체)을 지운다.

§5 — `write_edemo` 를 지우고 아래로 바꾼다. 가짜 도구는 실행되면 표시를 남긴다.

```bash
EDEMO="$TMP/plugins/edemo"; mkdir -p "$EDEMO" "$TMP/ebin"
mk_tool() {   # mk_tool <이름> <--version 에 답할 글> — 실행되면 $TMP/ran-<이름> 을 남긴다
  printf '#!/bin/sh\n: > "%s/ran-%s"\necho "%s"\n' "$TMP" "$1" "$2" > "$TMP/ebin/$1"; chmod +x "$TMP/ebin/$1"
}
run_entry() {   # run_entry <--need 값> → 출력은 $out, rc 는 $erc
  out="$(PATH="$TMP/ebin:/bin" "$PY" "$ROOT/plugins/spec-distill/scripts/check_deps.py" entry --plugin-root "$EDEMO" --need "$1")"; erc=$?
}
mk_tool git "git version 2.0.0"; mk_tool gh "gh version unknown"
run_entry python,git,gh
assert_eq "$erc" "0" "entry: git · gh 가 PATH 에 있으면 rc 0 — 낮은 판 · 판을 못 읽는 답이어도"
assert_eq "$out" "[devbrew-deps] ok — python · git · gh" "entry: ok 줄에 이름만"
[ ! -e "$TMP/ran-git" ] && [ ! -e "$TMP/ran-gh" ] && ok "entry: 도구를 실행하지 않는다(--version 을 묻지 않는다)" || no "entry: 도구를 실행했다"
# 의존 표를 읽지 않는다 — 표가 없을 때와 깨졌을 때
run_entry python,git
assert_eq "$erc" "0" "entry: 의존 표가 없어도 rc 0"
printf 'garbage\n' > "$EDEMO/dependencies.md"
run_entry python,git
assert_eq "$erc" "0" "entry: 의존 표가 깨졌어도 rc 0"
# gh 없음 — --need 에 gh 가 있을 때만 멈춘다
rm -f "$TMP/ebin/gh"
run_entry python,git
assert_eq "$erc" "0" "entry: gh 를 쓰지 않는 진입은 gh 가 없어도 rc 0"
assert_not_contains "$out" "gh" "entry: gh 를 쓰지 않는 진입은 gh 를 말하지 않는다"
run_entry python,git,gh
assert_eq "$erc" "3" "entry: gh 를 쓰는 진입은 gh 가 없으면 rc 3"
assert_contains "$out" "[devbrew-deps] 멈춤 — gh 없음 · " "entry: 없는 이름을 말한다"
assert_contains "$out" "https://cli.github.com" "entry: gh 설치 안내"
[ -z "$(printf '%s' "$out" | grep -E '[0-9]+\.[0-9]+\.[0-9]+')" ] && ok "entry: 멈춤 줄에 판 숫자가 없다" || no "entry: 멈춤 줄에 판 숫자가 있다: $out"
# 모르는 이름 — git · gh 와 같은 길
run_entry python,svn
assert_eq "$erc" "3" "entry: 모르는 이름이 PATH 에 없으면 rc 3"
assert_contains "$out" "[devbrew-deps] 멈춤 — svn 없음 · " "entry: 모르는 이름도 없음으로 말한다"
mk_tool svn x
run_entry python,svn
assert_eq "$erc" "0" "entry: 모르는 이름이 PATH 에 있으면 rc 0"
```

`--need` 없음 · 빈 이름의 rc 2 둘은 그대로 둔다. 표 R4 의 나머지를 지운다.

§6 — 머리 주석을 「하위 명령은 entry 하나다」 로 고친다. `superpowers` rc 2 와 사용법 확인은 두고, R5(`--today`)를 지우고 아래를 더한다.

```bash
err="$("$PY" "$S" measure --plugin-root "$EDEMO" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "measure 는 없는 하위 명령이다: rc 2"
assert_contains "$err" "invalid choice" "measure: rc 2 의 사유가 하위 명령 선택이다"
```

- [ ] **걸음 2: 실패를 본다**

Run: `bash shared/tests/test_check_deps.sh`
Expected: FAIL — `entry: ok 줄에 이름만` · `entry: 의존 표가 깨졌어도 rc 0` · `measure 는 없는 하위 명령이다` · 행 이름(표를 아직 안 고쳤다) 들이 붉다.

- [ ] **걸음 3: `shared/deps/check_deps.py` 를 줄인다**

남기는 것은 이것뿐이다.

```python
PREFIX = "[devbrew-deps]"
FIXES = {"git": "…", "gh": "…"}        # 지금 글에서 「하거나 업데이트」 만 뺀다. python 항목은 지운다
def _needs(value: str) -> list         # 지금 것 그대로(빈 이름이면 argparse 오류)
def missing(names: list) -> list       # python 은 건너뛴다. 그 밖은 shutil.which(name) 이 None 인 이름을 차례대로
def main(argv=None) -> int             # 하위 명령은 entry 하나 — --plugin-root(required, 값은 쓰지 않는다) · --need(required, type=_needs)
```

- 없는 이름마다 `"{PREFIX} 멈춤 — {이름} 없음 · {안내}"` 를 찍고 rc 3. 안내는 `FIXES.get(이름, "{이름} 을 설치한다")`.
- 모두 있으면 `"{PREFIX} ok — " + " · ".join(이름들)` 과 rc 0.
- `subprocess` 를 가져오지 않는다. 파일을 열지 않는다.
- 머리 주석(docstring)을 새 동작으로 고쳐 쓴다 — `measure` · 표 · 판을 말하는 문장을 지우고, `--plugin-root` 는 받되 쓰지 않는다는 것과 `python` 을 PATH 에서 찾지 않는 까닭(이 스크립트가 `python3` 로 돌고 있다)을 적는다.
- 지금 파일의 나머지(표 파서 · `version_triple` · `_run_version` · `_hook_python_version` · `superpowers_version` · `measure` · `_write_atomic` · `DepsError` · `COLUMNS` · `_HOOK_PROBE` · `_date`)는 모두 지운다.

- [ ] **걸음 4: 의존 표 셋을 고친다**

세 파일 공통 — 머리말(`---` 사이)과 제목은 그대로 둔다. 제목 아래의 두 문단(「최소 판은 …」 · 「강도: …」)을 지운다. 표 머리는 `| 이름 | 없을 때 |` 와 `|---|---|` 다. `claude-code` 행을 지운다. 남는 행은 「없을 때」 칸만 남기되 아래 행은 글을 바꾼다.

| 파일 | 행 | 새 「없을 때」 |
|---|---|---|
| 셋 다 | `python` | 진입의 의존 확인이 돌지 못해 그 자리에서 멈춘다 |
| quality-gates · spec-distill | `git` | 진입에서 멈추고 git 을 설치하라고 보인다 |
| quality-gates | `pr-review-toolkit` | 없으면 이 리뷰어를 건너뛰고 나머지로 진행한다(README Prerequisites 의 optional 의존) |
| spec-distill | `quality-gates` | 지휘자의 품질 게이트 자리 둘(머지 앞 · 이름으로 청한 리뷰)이 자리마다 「품질 게이트 없이 간다」를 알리고 진행한다 |

- 그 밖의 행(`gh` · `PyYAML` · `superpowers` · `herdr-core` · project-init 의 `python-hook`)은 「없을 때」 글을 그대로 옮긴다. `python-hook` 의 글은 Task 4 가 고친다.
- spec-distill 표 아래 「세션 기록」 절의 한 문장만 고친다 — 「이 절의 칸은 표의 판 칸과 달리 `check_deps.py` 가 재지 않는다.」 → 「이 절의 칸은 스크립트가 재지 않는다.」 그 절의 나머지(「확인한 판 — …」 포함)와 「권장 도구」 절은 그대로 둔다.

- [ ] **걸음 5: 표와 `check_deps` 를 읽던 다른 테스트를 고친다**

- `shared/tests/test_check_deps.py` — 지운다(R1). `git rm`.
- `plugins/spec-distill/tests/test_gh_single_door.sh`(R13) — 머리 주석의 「예외 하나」 문단, `py_doors` 의 판 측정 갈래(`probes` · `PROBE` 출력), `PROBE_OK` 를 쓰는 줄과 「판 측정 예외: argv … 정확히 하나」 단언, `probe.py` 픽스처 가운데 예외를 재던 단언 넷을 지운다. 마지막 단언(「예외 파일이 아닌 곳의 gh --version 은 잡는다」)은 라벨을 「gh --version 도 잡는다」 로 바꿔 남긴다 — 픽스처의 `gh --version` 줄이 이제 어디서든 잡혀야 한다.
- `plugins/spec-distill/tests/test_superpowers_presence.sh` — `sprow` 를 `grep -E '^\| superpowers \|' "$SD/dependencies.md"` 로 읽는다. 「판과 강도 알림으로 있다」 단언을 지우고(R14) 「진입에서 멈춘다」 단언은 둔다. 6 절의 기대값 `"entry measure "` → `"entry "`, 라벨과 절 주석의 「entry · measure 둘」 → 「entry 하나」. 머리 주석의 같은 말도 고친다.
- `plugins/spec-distill/tests/test_qg_review_readable.sh` — R15 블록(「# deps-min-qg (AC8)」 주석부터 `deps-low-qg-suite-lock` 마지막 단언까지)을 지운다. 머리 주석에서 `dependencies.md(quality-gates 행)` 을 가리키는 줄을 지운다.
- `plugins/spec-distill/tests/test_workspace_invariance.sh` — R16 블록(`echo "=== -suffix 판 문자열의 진입 확인(AC29) ==="` 부터 그 `done` 까지)을 지운다.
- `plugins/spec-distill/tests/test_team_docs.py` `test_dependencies_text_section` — `check_deps.read_table` 대신 표 줄을 글로 읽어 이름 집합을 만든다(`|` 로 나눈 둘째 칸, 머리 줄 · 구분 줄 제외, 첫 표만). 기대 집합에서 `claude-code` 를 뺀다. `check_deps` 를 가져오던 줄을 지운다. `test_dependencies` 는 고치지 않는다.
- `shared/tests/test_python_floor.sh` 축 J — `hv=` 줄과 그 아래 `assert_eq "${hv:-못 읽음}" …` 를 지운다(R6 의 J 줄. 읽던 칸이 사라진다). 축 J 머리 주석의 둘째 줄(「그 행의 앞 두 숫자가 …」)도 지운다. 이 파일의 나머지는 Task 4 가 고친다.
- `shared/tests/test_inline_python_isolated.sh` — `EXEMPT_REASONS` 의 의존 표 항목 셋에서 `measure` · 판 · 날짜 칸을 말하는 글을 지운다(첫 항목: 「호출이 아니라 의존 표의 행 이름이다(「python」 행)」). 돌려 보고 「예외가 아직 한 줄을 가리킨다」 가 0 으로 붉으면 — 새 행을 스캐너가 더는 집지 않는다는 뜻이다 — 그 표의 항목을 세 배열에서 함께 지운다.
- `plugins/quality-gates/tests/test_publish_gh_two_files.sh` 8 줄쯤의 주석 — `check_deps.py` 가 표를 읽는다는 말을 지운다.

- [ ] **걸음 6: skill 열 곳의 「그 밖」 줄**

열 파일(`git grep -l '판을 확인하지 못했다' -- 'plugins/*/skills/*/SKILL.md'`)에서 「필요한 프로그램의 판을 확인하지 못했다」 → 「필요한 프로그램을 확인하지 못했다」. 그 줄의 다른 글자와 명령 줄은 건드리지 않는다.

- [ ] **걸음 7: 통과를 본다**

```bash
bash shared/tests/test_check_deps.sh
bash shared/tests/test_entry_dep_needs.sh
bash shared/tests/test_inline_python_isolated.sh
bash shared/tests/test_python_floor.sh          # 축 J 만 본다 — 나머지는 Task 4 전이라 그대로 초록이어야 한다
bash plugins/spec-distill/tests/test_gh_single_door.sh
bash plugins/spec-distill/tests/test_superpowers_presence.sh
bash plugins/spec-distill/tests/test_qg_review_readable.sh
bash plugins/spec-distill/tests/test_qg_review_reference.sh
bash plugins/spec-distill/tests/test_workspace_invariance.sh
bash plugins/spec-distill/tests/test_stage_prose_trim.sh
bash plugins/spec-distill/tests/test_stage_words.sh
bash plugins/spec-distill/tests/test_reviewing_brief_skill.sh
bash plugins/spec-distill/tests/test_epic_conductor_skill.sh
python3 tools/suite/run_unittest_dir.py plugins/spec-distill/tests test_team_docs.py
```

Expected: 모두 실패 0. (「그 밖」 줄의 글자를 무는 테스트는 지금 없다.)

- [ ] **걸음 8: gh 문 규칙을 망가뜨려 본다(R13 — 보안 갈래)**

커밋한 뒤에 한다(걸음 9 다음). `plugins/spec-distill/scripts/` 의 아무 `.py` 하나 끝에 `subprocess.run(["gh", "--version"])` 한 줄을 붙이고 `bash plugins/spec-distill/tests/test_gh_single_door.sh` 를 돌린다.
Expected: FAIL(그 파일과 줄을 짚는다). `git checkout HEAD -- <그 파일>` 로 되돌리고 `git diff HEAD --stat` 이 비었는지 본다. 붉지 않으면 예외를 지우면서 규칙까지 지운 것이다 — 고친다.

- [ ] **걸음 9: 커밋**

```bash
git add -A shared/deps shared/tests plugins/project-init/dependencies.md plugins/quality-gates/dependencies.md plugins/spec-distill/dependencies.md plugins/*/skills plugins/spec-distill/tests plugins/quality-gates/tests/test_publish_gh_two_files.sh
git commit -m "feat(deps): 의존 확인이 판을 재지 않고 깔려 있는지만 본다" -- shared/deps shared/tests plugins/project-init/dependencies.md plugins/quality-gates/dependencies.md plugins/spec-distill/dependencies.md plugins/project-init/skills plugins/quality-gates/skills plugins/spec-distill/skills plugins/spec-distill/tests plugins/quality-gates/tests/test_publish_gh_two_files.sh
```

구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.

---

### Task 3: codex 감지기와 러너 안내

설계 §3. AC5 · AC6 · AC7 · AC13 을 닫는다.

**Files:**
- Modify: `shared/codex/detect_codex.sh`
- Modify: `shared/codex/runner_common.sh` · `plugins/quality-gates/scripts/runner_common.sh` · `plugins/spec-distill/scripts/runner_common.sh`
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `plugins/quality-gates/skills/artifact-critique/SKILL.md`
- Delete: `plugins/quality-gates/tests/mocks/{bad-version,below-floor,unreadable-version,below-floor-capturing}` · `plugins/spec-distill/tests/mocks/{bad-version,below-floor,unreadable-version}`
- Test: `plugins/quality-gates/tests/{test_detect_codex.sh,test_codex_copies_agree.sh,test_codex_gate_observation.sh,test_skill_codex_skip_prose.sh,test_codex_profile_arg.sh}` · `plugins/spec-distill/tests/test_detect_codex.sh`
- Modify(주석만): `plugins/quality-gates/tests/lib/codex_observation.sh` · `plugins/quality-gates/tests/mocks/capture-codex/codex`

**Interfaces:**
- Produces: `detect_codex.sh` 의 출력 — 통과하면 `codex_available: true` 와 `codex_path: <경로>` 두 줄. 안 되면 `codex_available: false` 와 `skip_reason:` 이고, 사유는 `killswitch_config_missing` · `killswitch_config_incomplete` · `killswitch_config_invalid` · `kill_switch` · `inside_codex_sandbox` · `not_installed` · `auth_missing` 일곱뿐이다.

- [ ] **걸음 1: 감지기 테스트 둘을 고친다(실패하는 테스트)**

`plugins/quality-gates/tests/test_detect_codex.sh` — R7 을 지우고 Case 6 자리에 하나를 둔다.

```bash
echo "=== Case 6: codex 를 실행하지 않는다 — 판을 묻지 않고 통과한다 ==="
mkdir -p "$TMP/marker-bin"
printf '#!/bin/sh\n: > "%s/codex-ran"\nexit 1\n' "$TMP" > "$TMP/marker-bin/codex"; chmod +x "$TMP/marker-bin/codex"
out="$(PATH="$TMP/marker-bin:/usr/bin:/bin" CODEX_API_KEY=test bash "$PROBE")"
assert_grep "$out" 'codex_available: true' "깔려 있고 인증이 있으면 통과"
[ ! -e "$TMP/codex-ran" ] && ok "감지기가 codex 를 실행하지 않았다" || no "감지기가 codex 를 실행했다(--version 을 물었다)"
```

머리 주석의 케이스 수 말은 고친다. Case 2 · 5 · 10 · 15 의 PATH 에 있는 `$MOCKS/bin-stubs` 는 그대로 둬도 된다.

`plugins/spec-distill/tests/test_detect_codex.sh` — R8 을 지운다. `chmod` 줄에서 지운 폴더 셋을 뺀다. Case 7 은 `no-timeout` 폴더 만들기를 그대로 두고 단언만 뒤집는다.

```bash
assert_grep "$(PATH="$MOCKS/safe-v1:$TMP/no-timeout" CODEX_API_KEY=t bash "$PROBE")" 'codex_available: true' "timeout · gtimeout 이 없어도 통과"
```

Case 7 의 주석과 머리 주석의 「6-case」 도 맞게 고친다.

- [ ] **걸음 2: 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_detect_codex.sh; bash plugins/spec-distill/tests/test_detect_codex.sh`
Expected: FAIL — qg 는 `감지기가 codex 를 실행했다`(그리고 `exit 1` 이라 `version_unreadable`), sd 는 `timeout · gtimeout 이 없어도 통과`.

- [ ] **걸음 3: `shared/codex/detect_codex.sh` 에서 걸음 넷을 지운다**

- 5 단계(`timeout` · `gtimeout` 찾기)와 `TIMEOUT_BIN`.
- 6 단계(`codex --version` 읽기와 `CODEX_VERSION`) · 6a(고장 난 판) · 6b(최소 판 `CODEX_VERSION_FLOOR` 와 비교 함수).
- 마지막 단계의 `codex_version:` 줄. 앞 단계들이 안 될 때 함께 내던 `codex_version: ""` 줄도 있으면 지운다 — 통과 · 불통 어디에도 `codex_version` · `detected_version` · `required_version` 이 남지 않는다.
- 0–4 단계(끄기 설정 · 끄기 변수 · 샌드박스 · 깔려 있는가 · 인증)는 한 글자도 건드리지 않는다. 머리 주석의 단계 목록을 남은 단계로 고친다.

- [ ] **걸음 4: 가짜 codex 를 지우고 그것을 읽던 테스트를 고친다**

- `git rm -r` 로 Files 의 Delete 폴더 일곱을 지운다(R9).
- `test_codex_copies_agree.sh`(R10) — `for scenario in safe-v1 bad-version below-floor unreadable-version` → `for scenario in safe-v1`. 교집합 하한 `-ge 8` → `-ge 5`, 그 주석과 두 메시지의 `8` → `5`. 층① 머리 주석의 「§4.2의 버전 바닥은 공통 축이므로 빼지 않는다」 문장을 지운다.
- `test_codex_gate_observation.sh`(R11) — 「# 버전 바닥 미달 — …」 주석부터 그 `case … esac` 까지를 지운다. 머리 주석이 그 시나리오를 세고 있으면 수를 맞춘다.
- `test_skill_codex_skip_prose.sh`(R12) — `visible_patterns` 에서 넷을 빼 `Codex CLI not installed` · `auth missing` 둘을 남긴다. 머리 주석을 맞게 고친다.
- `tests/lib/codex_observation.sh` 의 「timeout/gtimeout이 없으면 detect가 timeout_binary_missing으로 막고 spike는 죽는다」 주석과 `mocks/capture-codex/codex` 의 바닥(0.118.0)을 말하는 주석을 지우거나 사실대로 고친다. 코드는 그대로다.

- [ ] **걸음 5: SKILL.md 둘의 건너뜀 사유**

- `quality-pipeline/SKILL.md` 「Codex skip 안내」 의 visible 표에서 `timeout_binary_missing` · `known_bad_version` · `version_below_floor` · `version_unreadable` 네 줄을 지운다.
- `artifact-critique/SKILL.md` 의 `<skip_reason>` 열거에서 같은 넷을 뺀다 — 「`not_installed`·`auth_missing`·`kill_switch`·`inside_codex_sandbox` 외에 …」 로 이어지게 한다.
- 두 파일의 다른 글자는 건드리지 않는다. E1 이 같은 `quality-pipeline/SKILL.md` 의 다른 자리를 고친다.

- [ ] **걸음 6: 러너 안내의 판 숫자**

세 `runner_common.sh` 의 한 줄에서 `읽는 판(0.172 이상)으로 올리고` → `읽는 판으로 올리고`. 그 줄을 둘러싼 검사는 그대로다.
`test_codex_profile_arg.sh` 의 `LEG=` 글자에서 `\(0\.172 이상\)` 을 뺀다(…`읽는 판으로 올리고, 설정을 `).

- [ ] **걸음 7: 통과를 본다**

```bash
bash plugins/quality-gates/tests/test_detect_codex.sh
bash plugins/spec-distill/tests/test_detect_codex.sh
bash plugins/quality-gates/tests/test_codex_copies_agree.sh
bash plugins/quality-gates/tests/test_codex_gate_observation.sh
bash plugins/quality-gates/tests/test_skill_codex_skip_prose.sh
bash plugins/quality-gates/tests/test_codex_profile_arg.sh
bash shared/tests/test_copy_of_contract.sh
git grep -n -e 'timeout_binary_missing' -e 'known_bad_version' -e 'version_below_floor' -e 'codex_version' -e 'bad-version' -e 'below-floor' -e 'unreadable-version' -- shared plugins ':!*CHANGELOG.md'
```

Expected: 테스트는 모두 실패 0. 마지막 `git grep` 은 0 줄이다(`version_unreadable` 은 `conductor_status.py` 의 다른 뜻이라 찾지 않는다). 지운 가짜 codex 를 읽는 다른 테스트가 나오면 그 테스트를 열어 지휘자에게 알린다 — 표에 없는 것은 지우지 않는다.

- [ ] **걸음 8: 커밋**

```bash
git add -A shared/codex plugins/quality-gates/scripts/runner_common.sh plugins/spec-distill/scripts/runner_common.sh plugins/quality-gates/skills plugins/quality-gates/tests plugins/spec-distill/tests
git commit -m "feat(codex): 감지기가 codex 판과 timeout 을 보지 않는다" -- shared/codex plugins/quality-gates/scripts/runner_common.sh plugins/spec-distill/scripts/runner_common.sh plugins/quality-gates/skills plugins/quality-gates/tests plugins/spec-distill/tests
```

구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.

---

### Task 4: 훅의 Python 해석기

설계 §4. AC8 · AC9(해석기 쪽) · AC10 을 닫는다.

**Files:**
- Modify: `shared/python/devbrew-python.sh` · `plugins/project-init/scripts/devbrew-python.sh`(같은 편집)
- Modify: `plugins/project-init/dependencies.md`(`python-hook` 행의 글)
- Test: `shared/tests/test_python_floor.sh`(파일 이름은 그대로 둔다)

**Interfaces:**
- Consumes: Task 2 가 만든 project-init 의존 표(`| 이름 | 없을 때 |`).
- Produces: 해석기의 동작 — `$DEVBREW_PYTHON` → PATH 의 절대 경로 항목에서 처음 나오는 `python3` → 절대 경로 항목의 `python3.*`. 차례대로 물어 처음 답하는 것으로 `exec`. 못 찾으면 rc 0, stdout 은 `--event SessionStart` 일 때만 JSON 한 줄.

- [ ] **걸음 1: `test_python_floor.sh` 를 새 동작으로 고친다(실패하는 테스트)**

머리 — `# guards:` 줄에서 `README.md plugins/*/README.md` 를 빼고, `SCANNED` 에서 README 넷을 뺀다(축 F · G 가 사라져 읽지 않는다). 의존 표 셋은 남긴다(축 J 가 읽는다). 머리 주석을 「훅의 Python 해석기가 살아 있는가 — 찾는 차례 · PATH 불신 · 배포 · 배선」 으로 고치고 축 목록에서 D 의 「두 바닥」 · F · G · J 의 말을 맞춘다. 「이 락이 스스로 못 지키는 것」 문단은 「가짜 인터프리터가 답한다고 거짓말하는 것 자체는 못 잰다」 로 줄인다.

준비물 — `FLOOR_MAJOR_VAL` · `FLOOR_MINOR_VAL` 도출과 증인(R6)을 지운다. `atfloor` 준비물을 지운다. `plainfloor/python3` 는 `echo "3 99"` 를 답하게 글자로 쓴다. 빈 폴더 `$TMP/none` 을 만든다(답하는 Python 이 없는 PATH).

이 파일은 `set -u` 라 두 변수를 쓰는 곳이 하나라도 남으면 죽는다. 단언 라벨의 `${FLOOR_MAJOR_VAL}.${FLOOR_MINOR_VAL}` 도 모두 걷는다 — 끝나면 `grep -c 'FLOOR_' shared/tests/test_python_floor.sh` 가 0 이다. 라벨의 「바닥을 만족」 · 「바닥 미만」 은 「답하는」 · 「답하지 않는」 으로 바꾼다.

축마다(라벨은 지금 것을 쓴다):

| 축 | 하는 일 |
|---|---|
| A19 · A4b · A5 · A17 · A10 · A18 | 그대로. 주석의 「바닥을 만족」 은 「답한다」 로 |
| A20 | 음의 짝은 그대로. 양의 짝이 물던 `^FLOOR_MAJOR=` 를 해석기 본문에만 있는 `^first_python3\(\)` 로 바꾼다 |
| A12 | 지운다(R6) |
| A6 · A7 | 뒤집는다 — PATH 에 `sub/python3.9` 만 있으면 출력에 `EXECED-SUBFLOOR` 가 있다. PATH 에 `plain/python3`(3.9 를 답한다)만 있으면 `EXECED-PLAIN-PYTHON3` 가 있다(AC8). A6 의 SessionEnd 단언은 지운다(R6) |
| A8 | PATH 를 답하는 Python 이 없는 폴더로 바꾼다(빈 폴더 `$TMP/none`). JSON 한 줄 · 키 둘 · 이벤트 이름 · `mentions_fix` 는 둔다. `mentions_found` · `mentions_floor` 를 지운다(R6) — 알림에 판 숫자가 없다는 것(AC9)은 걸음 5 에서 읽어 확인한다. SessionEnd · PostToolUse 의 빈 stdout 은 그대로 |
| A9 | 앞 절반(쓸 수 있는 `$DEVBREW_PYTHON` 은 쓴다)은 그대로 두되 3.9 를 답하는 `sub/python3.9` 를 가리키게 해 `EXECED-SUBFLOOR` 를 본다(AC8). 뒷 절반은 `$DEVBREW_PYTHON` 을 실행 파일이지만 Python 이 아닌 것(`printf '#!/bin/sh\necho hello\n'`)으로 두고, PATH 의 `floor/python3.99` 로 훅이 돌며 자식 환경의 `DEVBREW_PYTHON_IGNORED` 가 그 경로와 「실행할 수 없거나」 를 담는지 본다 |
| A14 | `$DEVBREW_PYTHON` 을 따옴표 · 백슬래시가 든 경로의 실행 못 하는 파일로 두고 PATH 는 `$TMP/none`. `IGNORE_SENTENCE="무시했다: 실행 불가."`. JSON 이 파싱되고 그 경로가 stdout 에 없다는 단언은 그대로 |
| I | `mk_canary` 가 `3 99` 를 글자로 답하게 한다. I/AC1–AC7 은 그대로. I/AC8 은 「첫 `python3` 가 답하지 않으면(`exit 1`) 다음 `python3` 를 찾지 않고 `python3.*` 로 간다」 로 준비물만 바꾼다 |
| B · C · E · H | 그대로. C/AC9 가 `python3.9` 가짜로 「훅이 돌지 않는다」 를 보고 있으면 PATH 를 `$TMP/none` 으로 바꾼다 |
| C2 | `iso_ver` 증인을 지운다(R6). rc 0 · 빈 stdout · 카나리아가 돌지 않았다는 셋을 `$TMP/none` PATH 에서 본다(AC9) |
| D | `assert_eq "$FLOOR_MAJOR_VAL" "3" …` 과 마지막 `if … 개발 바닥 >= 출하 바닥` 블록을 지운다(R6). `DEV_MINOR` · `PV_MINOR` 증인과 `.python-version` = `pyproject.toml` 은 둔다(축 H 가 `DEV_MINOR` 를 쓴다). 축 제목과 주석을 「개발 환경의 두 자리가 같다」 로 |
| F · G | 지운다(R6) |
| J | Task 2 에서 바닥 대조를 지웠다. 제목을 「python-hook 행은 훅이 있는 플러그인에만」 으로 |

- [ ] **걸음 2: 실패를 본다**

Run: `bash shared/tests/test_python_floor.sh 2>&1 | tail -30`
Expected: FAIL — A6 · A7 · A9 앞 절반(3.9 로 돌지 않는다) · A14 의 사유 문장이 붉다. A20 양의 짝은 통과한다(`first_python3()` 가 이미 있다).

- [ ] **걸음 3: 해석기 두 사본을 고친다**

두 파일에 같은 편집을 한다.

- 지운다: `FLOOR_MAJOR=` · `FLOOR_MINOR=` 두 줄, `satisfies()`, `note_best()` 와 `BEST_MAJOR` · `BEST_MINOR`, 1 단계의 `IGNORED_REASON="Python … < …"` 갈래.
- `probe()` 는 그대로 둔다(물음 · `</dev/null` · 답의 꼴 검사). `PROBE_MAJOR` · `PROBE_MINOR` 를 더는 읽는 곳이 없으면 그 대입은 지워도 된다.
- 1 단계: `probe "$DEVBREW_PYTHON"` 이 되면 바로 `exec`. 안 되면 지금의 「실행 불가」 갈래(`IGNORED_REASON` · `IGNORED` · `export DEVBREW_PYTHON_IGNORED`).
- 2 단계: `if first_python3 && probe "$FIRST_PY3"; then exec "$FIRST_PY3" "$@"; fi`.
- 3 단계: `scan_path` 안에서 `probe "$_cand" || continue` 다음에 바로 `FOUND="$_cand"; return 0`.
- 4 단계의 알림 글:

```sh
  _extra=""
  [ -n "$IGNORED_REASON" ] && _extra=" \$DEVBREW_PYTHON 은 무시했다: ${IGNORED_REASON}."
  _msg="[devbrew] 이 세션에서 devbrew 훅이 비활성이다 — PATH 에서 Python 을 찾지 못했다.${_extra} 고치는 법: Python 3 을 설치해 PATH 에 두거나, 이미 있다면 \$DEVBREW_PYTHON 에 그 경로를 지정하라."
```

  `_seen` 은 지운다. `printf` 줄과 `exit 0` 은 그대로다.
- 주석: 머리의 「바닥을 만족하는 인터프리터를 찾아」 → 「돌아가는 Python 을 찾아」, 「`--event` 는 바닥 미만 안내를 낼 때만 쓴다」 → 「`--event` 는 Python 을 못 찾았다는 안내를 낼 때만 쓴다」, 「출하 바닥 도출 규칙」 세 줄을 지우고 찾는 차례 한 줄로 바꾼다. 「버전 판정」 절 제목은 「돌아가는 Python 인가 — 이름이나 실행 권한이 아니라 물어본 답이 근거다」. 2 단계 주석의 「그것이 바닥 미만이면」 → 「그것이 답하지 않으면」. 4 단계 주석의 JSON 에 들어가는 것 목록에서 `BEST_*` · `FLOOR_*` 를 뺀다.
- 건드리지 않는다: 인자 읽기, `first_python3` · `scan_path` 의 `case "$_dir" in /*) ;; *) continue ;; esac`, `*-config` 제외, `probe` 의 `</dev/null`, `IGNORED` 와 `IGNORED_REASON` 을 가르는 주석.

- [ ] **걸음 4: 의존 표의 훅 행**

`plugins/project-init/dependencies.md` 의 `python-hook` 행 「없을 때」 — 「Python 을 찾지 못하면 훅이 돌지 않고 알림 없이 건너뛴다 — README Prerequisites 의 Python 줄」.

- [ ] **걸음 5: 통과를 본다**

```bash
bash shared/tests/test_python_floor.sh
bash shared/tests/test_copy_of_contract.sh
bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
python3 tools/suite/run_unittest_dir.py plugins/project-init/tests test_post_tool_use.py
diff shared/python/devbrew-python.sh <(sed 2d plugins/project-init/scripts/devbrew-python.sh) && echo SAME
grep -n -e '_msg=' -e 'FLOOR' -e 'BEST_' shared/python/devbrew-python.sh
```

Expected: 모두 실패 0 · `SAME`. 마지막 `grep` 은 `_msg=` 한 줄만 내고 그 줄에 숫자가 `3`(「Python 3 을 설치해」) 말고 없다(AC9 — 알림에 판 숫자가 없다). guards 락이 「선언은 있는데 읽지 않는다」 로 붉으면 `# guards:` 와 `SCANNED` 를 다시 맞춘다.

- [ ] **걸음 6: 커밋한 뒤 망가뜨려 본다(보안 갈래 — 축 I · A18 · A14)**

먼저 걸음 7 의 커밋을 만든다. 그다음 `shared/python/devbrew-python.sh` 를 하나씩 망가뜨리고 `PYTHONDONTWRITEBYTECODE=1 bash shared/tests/test_python_floor.sh` 를 돌린 뒤 `git checkout HEAD -- shared/python/devbrew-python.sh` 로 되돌린다(축 B 가 두 사본이 다르다고 함께 붉는 것은 정상이다).

| 변이 | 붉어야 하는 것 |
|---|---|
| 삭제 — `first_python3` 의 `case "$_dir" in /*) ;; *) continue ;; esac` 줄 | I/AC2 |
| 삭제 — `scan_path` 의 같은 줄 | I/AC1 |
| 삭제 — `probe` 의 `</dev/null` | A18/C6 |
| 추가 — `_msg` 끝에 `${IGNORED}` | A14/C7 |
| 반전 — `first_python3` 의 그 줄을 `case "$_dir" in /*) continue ;; esac` 로 | I/AC2 · I/AC4 |
| 형태 바꾸기 — `first_python3` 본문을 `FIRST_PY3="$(command -v python3)"` 로 | I/AC2 |

양성 대조 — 되돌린 뒤 한 번 더 돌려 실패 0 과 `git diff HEAD --stat` 이 빈 것을 본다. 붉지 않는 변이가 있으면 걸음 1 에서 그 축의 준비물을 잘못 바꾼 것이다 — 준비물을 고친다(새 축을 더하지 않는다).

- [ ] **걸음 7: 커밋**

```bash
git add shared/python/devbrew-python.sh plugins/project-init/scripts/devbrew-python.sh plugins/project-init/dependencies.md shared/tests/test_python_floor.sh
git commit -m "feat(project-init): 훅 해석기가 Python 판을 따지지 않는다" -- shared/python/devbrew-python.sh plugins/project-init/scripts/devbrew-python.sh plugins/project-init/dependencies.md shared/tests/test_python_floor.sh
```

구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.

---

### Task 5: 문서와 원칙

설계 §5. AC11 · AC12 · AC9(문서 쪽)를 닫는다. 테스트를 새로 쓰지 않는다 — 고친 파일을 읽어 확인하고, 그 문서를 읽는 있는 테스트를 돌린다.

**Files:**
- Modify: `docs/plugin-authoring.md` · `README.md` · `pyproject.toml`(주석만) · `shared/README.md`
- Modify: `plugins/project-init/README.md` · `plugins/quality-gates/README.md` · `plugins/spec-distill/README.md`

- [ ] **걸음 1: `docs/plugin-authoring.md`**

- 「**devbrew 를 고칠 때의 규칙:**」 목록 끝에 한 줄을 더한다. 글자 그대로다.

  ```
  - 모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다. 확인하지 않은 조건(필요 판 같은 것)을 검사나 안내로 만들지 않는다. 틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다.
  ```

- 트리의 `├── dependencies.md` 줄 주석 → `# 기대는 도구 · 다른 플러그인의 표(이름 · 없을 때)`. 줄 자체(`├── dependencies.md`)는 남긴다 — `test_governance_no_capability_caps.sh` 가 읽는다.

- [ ] **걸음 2: 루트 `README.md` 의 「Python」 절**

- 첫 문단(「훅은 Python 3.12 이상을 요구합니다 … `python` 행.」 다섯 줄)을 한 문장으로 줄인다 — 「devbrew의 **훅**은 PATH 의 Python 3 로 돕니다.」
- 둘째 문단 — 「바닥 미만 머신에서」 → 「Python 을 찾지 못한 머신에서」, 「바닥 미만이면 훅은 안내 없이 건너뜁니다」 → 「Python 을 찾지 못하면 훅은 안내 없이 건너뜁니다」. `SessionStart` 훅 자리가 지금 없다는 설명과 `$DEVBREW_PYTHON` · 「스킬 · 커맨드가 Bash 로 부르는 자리는 범위 밖」 문장은 둔다.
- 셋째 문단 — 「개발·검증은 uv로 재현합니다. 개발 환경의 Python 은 `pyproject.toml`의 `requires-python`입니다.」 로 줄인다(「출하 바닥과 같은 숫자지만 …」 을 뺀다). 아래 명령 블록의 주석 「개발 바닥」 은 「개발 환경」 으로.

- [ ] **걸음 3: `pyproject.toml` · `shared/README.md`**

- `pyproject.toml` — `requires-python` 위 주석 세 줄을 한 줄로: `# 개발 · 검증 환경의 Python. 집행자는 uv 다.` 값은 그대로.
- `shared/README.md` — `deps/` 줄: 「진입의 의존 확인 — 깔려 있는지만 본다(`check_deps.py`, 세 플러그인에 심볼릭 링크)」. `python/` 줄: 「훅의 Python 인터프리터 해석기. `project-init` 에 **물리 사본**으로 배포된다」.

- [ ] **걸음 4: 플러그인 README 셋**

- 셋 다 — 「**P8 (이식성) — 의존 판**」 항목 한 줄을 지운다. Prerequisites(qg 는 「사전 요건」) 첫 문단을 「의존마다 없을 때의 동작은 [`dependencies.md`](dependencies.md) 에 있다. 진입마다 쓰는 의존이 깔려 있는지 보고(`scripts/check_deps.py entry`) 없으면 멈추고 설치하라고 알린다.」 로 바꾼다. project-init 은 뒤의 「이 플러그인은 gh 를 쓰지 않는다」 를 남기고 「— 훅의 Python 바닥은 아래 줄과 표의 `python-hook` 행이다」 를 「— 훅의 Python 은 아래 줄이다」 로.
- project-init — 「**Python 3.12+**」 항목을 아래로 바꾼다.

  ```
  - **Python 3** — 이 플러그인의 훅은 PATH 의 Python 3 로 돕니다. Python 을 찾지 못하면 훅은 **막지 않고** 건너뜁니다. 그 사실을 알리는 세션 시작 안내는 `SessionStart`
    훅 자리에서만 나가는데, 지금 devbrew 에는 그 자리가 없어 안내 없이 조용히 건너뜁니다.
    `$DEVBREW_PYTHON`으로 인터프리터를 직접 지정할 수 있습니다.
  ```

- quality-gates · spec-distill — 「**Python 3**」 항목의 「이 플러그인에는 훅이 없어 devbrew 의 출하 Python 바닥(루트 README 「Python」)을 집행하는 해석기를 거치지 않는다.」 → 「이 플러그인에는 훅이 없어 훅의 Python 해석기(루트 README 「Python」)를 거치지 않는다.」 spec-distill 의 뒤 문장(PyYAML)은 그대로.
- quality-gates — 스크립트 트리의 `detect_codex.sh` 주석 「Codex CLI 10-case probe (killswitch-conf/version/auth/sandbox/kill-switch/timeout)」 → 「Codex CLI probe (killswitch-conf/kill-switch/sandbox/install/auth)」.
- spec-distill — herdr-core 항목 끝의 「판은 의존 표의 herdr-core 행이 기록한다 — 진입에서 멈추거나 알리지 않는다.」 를 지운다.

- [ ] **걸음 5: 읽어 확인한다**

```bash
git grep -n -e '최소 판' -e '잰 날짜' -e 'check_deps.py measure' -e '출하 바닥' -e '출하 Python' -e '바닥 미만' -e 'FLOOR_' -e '3\.12 이상' -e '3\.12+' -e 'python-hook. 행' -- README.md docs/plugin-authoring.md pyproject.toml shared/README.md plugins/project-init/README.md plugins/quality-gates/README.md plugins/spec-distill/README.md
grep -n '모든 실패에 대비하지 않는다' docs/plugin-authoring.md
```

Expected: 첫 명령 0 줄, 둘째 명령 한 줄. 그리고 고친 일곱 파일의 diff 를 처음부터 끝까지 읽어 AC12 를 본다 — 도구의 「N 이상」 요구가 남지 않았고, 개발 환경이 3.12 를 쓴다는 것(`requires-python` · `uv run` 줄)과 「확인한 판」 기록은 남아 있다. AC9 — 루트 README · project-init README · project-init 의존 표 셋이 「지금은 안내 없이 건너뛴다」 고 적는다.

- [ ] **걸음 6: 이 문서들을 읽는 있는 테스트를 돌린다**

```bash
bash shared/tests/test_python_floor.sh
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh
bash plugins/spec-distill/tests/test_qg_review_reference.sh
bash plugins/spec-distill/tests/test_superpowers_presence.sh
bash plugins/spec-distill/tests/test_stage_prose_trim.sh
bash plugins/spec-distill/tests/test_stage_words.sh
bash shared/tests/test_switch_tables.sh
bash shared/tests/test_invocation_surface.sh
```

Expected: 모두 실패 0. README 의 고친 문장을 글자로 무는 단언이 붉으면 그 단언을 열어 본다 — 지운 동작(판 · 바닥)을 물던 것이면 지휘자에게 알리고(표에 없다), 남는 동작을 물던 것이면 새 글자로 고친다.

- [ ] **걸음 7: 커밋**

```bash
git add README.md docs/plugin-authoring.md pyproject.toml shared/README.md plugins/project-init/README.md plugins/quality-gates/README.md plugins/spec-distill/README.md
git commit -m "docs: 판 제약을 말하던 문장을 걷고 「모든 실패에 대비하지 않는다」 원칙을 적는다" -- README.md docs/plugin-authoring.md pyproject.toml shared/README.md plugins/project-init/README.md plugins/quality-gates/README.md plugins/spec-distill/README.md
```

구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.

---

### Task 6: 지운 확인의 기록과 판 올림

AC14 · AC16 을 닫는다.

**Files:**
- Modify: `docs/removed-tests.md`
- Modify: `plugins/{project-init,quality-gates,spec-distill}/.claude-plugin/plugin.json` · `plugins/{project-init,quality-gates,spec-distill}/CHANGELOG.md`

- [ ] **걸음 1: 지운 것이 표와 같은지 본다**

`git diff <Task 2 앞 커밋>..HEAD --stat -- shared/tests 'plugins/*/tests'` 와 지운 단언을 「지울 · 줄일 확인의 표」 R1–R16 과 하나씩 맞춘다. 표에 없는데 사라진 확인이 있으면 되살리거나 지휘자에게 알린다. 표에 있는데 지우지 않은 것은 그 까닭을 구현 보고에 적는다.

- [ ] **걸음 2: `docs/removed-tests.md` 에 한 줄씩**

파일 머리의 줄 꼴을 따른다 — `- <지운 날> · <테스트 파일[ · 케이스]> · 지키던 것: <한 문장> · 판정: <…> · 지금 지키는 것: <테스트 경로 | 없음 — 받아들임> · PR #<번호>`. 파일 끝에 R1–R16 을 행마다 한 줄로 더한다(R9 의 가짜 codex 는 확인이 아니라 준비물이라 R7 · R8 · R10 · R11 의 줄에 「준비물 … 도 함께」 로 적는다).

- 「지키던 것」 은 표의 그 칸을 옮긴다.
- 「판정」 은 `지우기(지키던 동작을 판 제약 걷어내기가 지웠다 — 사용자 승인 <승인 날짜>)`. 줄인 것(R10 · R12)은 `줄이기(…)`.
- 「지금 지키는 것」 — R7 의 Case 9 는 `plugins/quality-gates/tests/test_detect_codex.sh` Case 2, R10 은 같은 파일의 `safe-v1` 시나리오, R11 은 같은 파일의 미설치 · 끄기 변수 · 감지기 부재 시나리오, R13 은 같은 파일의 「gh --version 도 잡는다」, R14 는 같은 파일의 「없을 때 칸이 지휘자 흐름의 멈춤을 말한다」. 그 밖은 `없음 — 받아들임`.
- PR 번호는 PR 이 열려야 안다. 먼저 `PR #<번호>` 를 글자 그대로 두고 커밋하고, PR 이 열리면 그 번호로 바꿔 한 번 더 커밋한다.
- 이 파일의 글자를 읽는 테스트는 없다. 고친 뒤 줄의 꼴을 머리의 꼴과 눈으로 맞춘다.

- [ ] **걸음 3: PR 본문에 표를 싣는다**

PR 본문에 「지울 · 줄일 확인의 표」 를 승인받은 그대로 싣는다(`docs/testing.md` 의 규칙). 구현하다 표와 달라진 것이 있으면 표 아래에 따로 적는다.

- [ ] **걸음 4: 판을 올린다**

세 플러그인의 `plugin.json` 판을 **지금 기본 브랜치의 판에서** minor 로 한 번씩 올린다(`git show origin/main:plugins/<이름>/.claude-plugin/plugin.json` 으로 본다. 이 브랜치의 판이 아니다). E1 이 quality-gates 판을 함께 올리므로, 뒤에 머지되는 쪽이 다시 올린다 — 머지 직전에 기본 브랜치 판을 한 번 더 본다.

`CHANGELOG.md` 셋에 새 항목을 적는다. 내용은 사용자가 보는 변화다.

- project-init — 훅이 Python 판을 따지지 않고 PATH 의 Python 3 로 돈다 · 진입의 의존 확인이 판을 재지 않는다 · 의존 표의 칸이 이름 · 없을 때 둘이다.
- quality-gates — 진입의 의존 확인이 `git` · `gh` 가 깔려 있는지만 본다 · codex 감지기가 codex 판과 `timeout` 을 보지 않는다(건너뜀 사유 넷이 사라진다) · codex 프로필 안내에서 판 숫자를 뺐다 · 의존 표.
- spec-distill — 진입의 의존 확인 · codex 감지기 · 프로필 안내 · 의존 표(quality-gates 행의 낮은 판 설명과 Claude Code 행을 뺐다).

Run: `bash shared/tests/test_changelog_integrity.sh` — Expected: 실패 0.

- [ ] **걸음 5: 커밋**

```bash
git add docs/removed-tests.md plugins/project-init/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/spec-distill/.claude-plugin/plugin.json plugins/project-init/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/CHANGELOG.md
git commit -m "chore(release): 판 제약 걷어내기 — 지운 확인 기록 · 세 플러그인 판 올림" -- docs/removed-tests.md plugins/project-init/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/spec-distill/.claude-plugin/plugin.json plugins/project-init/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/CHANGELOG.md
```

구현 중에는 고친 파일의 테스트만 돌리고, 전체 스위트는 머지 전 대조에서 지휘자가 한 번 돈다.

---

### Task 7: 마지막 전체 리뷰와 구현 보고

고른 실행 방식의 마지막 전체 리뷰에 아래를 싣는다. AC15 는 지휘자의 머지 전 대조가 닫는다 — 구현자는 전체 스위트를 돌리지 않는다.

**Files:**
- Create(git 이 추적하지 않는 자리): `<지휘자가 준 보고 폴더>/impl-ac-report.md`
- Modify(있을 때만): `docs/superpowers/specs/2026-12-09-drop-version-floors-design.md` 의 `## 미룸` 표

- [ ] **걸음 1: 리뷰어에게 싣는 것**

- 설계문서 `## Acceptance Criteria` 의 AC1–AC16 을 글자 그대로.
- 이 계획의 「Review Focus」 다섯 줄과 「지울 · 줄일 확인의 표」.
- 물음 셋.
  1. AC 마다 `AC1: 구현됨 — <근거: 파일 · 테스트 라벨>` 꼴로 답한다. 값은 `구현됨` · `미룸` · `빠짐` 셋 가운데 하나다. AC15 는 「머지 전 대조 몫」 으로 `미룸` 이 아니라 근거에 그렇게 적는다.
  2. 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는가 — `check_deps.py entry` 의 명령 줄과 `[devbrew-deps]` 줄 · rc 를 그대로 뒀는가, PATH 찾기에 `shutil.which` 를 썼는가, 훅 해석기의 찾는 차례와 PATH 불신을 그대로 뒀는가, codex 감지기의 끄기 설정 · 인증 · 샌드박스 확인을 그대로 뒀는가.
  3. 판 제약이 다른 꼴로 되살아난 곳이 있는가(「권장 판」 문장 · 알림으로 낮춘 멈춤), 그리고 이 변경이 더한 방어 장치 · 새 경고 · 새 글자 테스트가 있는가.
- 과제 사이 이음매로 볼 것 — Task 2 가 고친 의존 표를 Task 4 의 축 J 가 읽는다 · Task 3 이 지운 가짜 codex 를 다른 테스트가 아직 읽는가 · 두 사본(해석기 · 러너 공통 파일)이 같은가.

- [ ] **걸음 2: 보고를 파일로 적는다**

리뷰의 AC 줄을 그대로 `impl-ac-report.md` 에 적는다(레포 밖 — git 이 추적하지 않는다). `미룸` · `빠짐` 과 리뷰 후속으로 미룬 것이 있으면 설계문서에 `## 미룸` 절을 만들어 표(항목 · 이유 · 받는 곳)로 올리고 커밋한다. 없으면 설계문서를 건드리지 않는다.

- [ ] **걸음 3: PR 전에 대조한다**

```bash
python3 "<spec-distill 설치본>/scripts/check_bundle_coverage.py" --impl docs/superpowers/specs/2026-12-09-drop-version-floors-design.md "<보고 폴더>/impl-ac-report.md"
```

나온 경고를 그대로 지휘자에게 넘긴다 — 지휘자가 사용자에게 보인다.
