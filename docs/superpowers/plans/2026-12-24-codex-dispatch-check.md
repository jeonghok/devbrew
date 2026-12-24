# codex 리뷰를 herdr 세션으로 옮기기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** devbrew 의 네 리뷰가 codex 를 버릴 복사본 안의 herdr 창으로 부르게 하고, 옛 읽기 전용 러너와 정해진 답 형식을 지운다.

**Architecture:** `shared/codex/codex_review.py` 하나가 띄우기(`start`) · 기다리기(`wait`) · 닫기(`close`)를 맡고, `codex-review.md` 가 Claude 의 절차를 정한다. 복사본은 있는 `qg-worktree.sh` 에 명령 하나를 더해 만든다. 결과는 codex 의 세션 기록에서 읽는다. PR 둘로 나눈다 — PR 1 은 코드 리뷰(Task 1–8), PR 2 는 문서 리뷰 셋과 삭제(Task 9–13).

**Tech Stack:** Python 3.9 이상 표준 라이브러리, bash 3.2, git worktree, codex-cli 0.177.3, herdr-core `hc` 0.1.23

**Spec:** `docs/superpowers/specs/2026-12-24-codex-dispatch-check-design.md` — 아래에서 「§」 는 이 설계문서의 절이다. 먼저 읽는다.

## Global Constraints

- 안 풀 것 넷: 원래 레포와 복사본 밖의 파일 고치기 · 밖으로 보내거나 바꾸는 일(명령줄 인터넷 포함) · 리뷰 대상 안의 글을 지시로 따르기(AGENTS.md 자동 읽기 포함) · 실패를 통과로 치기. codex 를 끄는 스위치도 남긴다.
- codex 를 Claude 리뷰어만큼 믿는 것이 기본이다. 이 문서에 없는 제한을 새로 두지 않는다.
- 시간 값: `wait` 한 번에 540초, 띄운 뒤 확인 30초, 첫 답 3600초, 남은 실행 정리 86400초.
- 새 자동 테스트는 안 풀 것 넷 · 비밀 차단 · 실패 판정만 지킨다. 화면에 보일 고정 문구와 그 글자를 확인하는 테스트를 더하지 않는다.
- 경로 · 기본 브랜치 · 모델 · 추론 강도를 박지 않는다.
- 문서와 커밋 설명은 한국어, 커밋은 Conventional Commits. 셸은 bash 3.2 에서 돈다.
- 전체 테스트(`bash tools/suite/run-all.sh`)는 PR 마다 합치기 전 한 번만 돌린다. 과제 안에서는 고친 파일을 덮는 테스트만 돌린다.
- 하위 agent 마다 `python3 plugins/spec-distill/scripts/model_tier.py tier <top|strong|standard> --leader <리더 모델>` 이 낸 모델과 추론 강도를 싣는다.
- 이 worktree 에서만 일한다. push 와 PR 만들기는 사용자가 하라고 한 뒤에 한다.

## Review Focus

| 만날 수 있는 것 | 기대하는 동작 | 지키는 과제 |
|---|---|---|
| 심볼릭 링크로 이은 의존성 폴더가 있는 복사본을 지움 | 링크만 지워지고 원래 `node_modules` 는 그대로다 | Task 1 |
| 대소문자가 다른 `.Codex` · `.AGENTS` 폴더를 레포가 심음(macOS 는 같은 폴더로 연다) | 복사본에서 똑같이 빠진다 | Task 1 |
| `.env` 가 다른 곳을 가리키는 링크임 | 링크와 가리키는 파일 둘 다 못 읽는다 | Task 3 |
| 세션 기록의 마지막 줄이 쓰이는 중이라 JSON 이 잘려 있음 | 실패가 아니라 다음에 다시 읽는다 | Task 5 |
| `codex` 나 `hc` 가 멈추거나 JSON 이 아닌 글을 냄 | 끝없이 기다리지 않고 사유와 함께 실패한다 | Task 3 · 4 |

## 테스트할 자리

`docs/testing.md` 는 이 표를 설계문서에 두라고 한다. 설계문서에는 검증 계획만 있어서 여기에 둔다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `qg-worktree.sh create-codex` · `remove` · `own-paths` | 심은 설정과 `.env` 가 빠지고, 지워도 원본이 남는다 | 잡음: 복사본의 내용. 못 잡음: codex 가 실제로 읽는 것 | `plugins/quality-gates/tests/test_qg_worktree_helper.sh` |
| `review-diff.sh` 의 표준 출력과 `review-i1.names` | 이번 세션의 codex 복사본과 상태 파일은 변경이 아니고, 다른 세션 것은 알린다 | 잡음: 이름 꼴의 어긋남 | `plugins/quality-gates/tests/test_review_diff.sh` |
| `codex_review.py` 의 명령줄 · 마지막 줄 · 만든 파일 | 띄우는 인자, 권한 확인, 실패 판정 | 잡음: 우리 쪽 판정. 못 잡음: 새 판의 codex 가 바꾼 동작(손 확인이 맡음) | `shared/tests/test_codex_review.py` |
| `setup-qg.sh` · `qg-gc.py` | 닫지 못한 codex 의 상태 파일이 남는다 | 잡음: 주인 없는 창이 되는 것 | `plugins/quality-gates/tests/test_setup_qg.sh` · `test_qg_gc.py` |

## 파일 구조

| 파일 | 맡는 일 |
|---|---|
| `shared/codex/codex_review.py` (새로) | 띄우기 · 확인 · 기다리기 · 닫기. 두 플러그인 `scripts/` 에 링크 |
| `shared/codex/codex-review.md` (새로) | Claude 가 따르는 절차. 두 플러그인 `references/` 에 링크 |
| `shared/tests/test_codex_review.py` (새로) | 위 스크립트의 자동 테스트. 가짜 `codex` · `hc` 는 이 파일이 임시 폴더에 만든다 |
| `plugins/quality-gates/scripts/qg-worktree.sh` | 복사본 만들기와 치우기. PR 2 에서 `shared/worktree/` 로 |

**한 실행의 자리.** `<run-dir>` 은 코드 리뷰와 일반 문서 리뷰면 `.claude/quality-gates/<세션 id>/codex/`, 설계문서 · brief 리뷰면 `$STATE_DIR/codex/` 다.

| 이름 | 내용 |
|---|---|
| `run-<id>.json` | 상태. `<id>` 는 소문자 16진수 8자 |
| `raw-<id>.md` | codex 답의 원문. 턴이 여럿이면 순서대로 쌓는다 |
| `findings.yaml` | codex 전용 지적 목록(코드 리뷰). 다른 리뷰는 `--out` 으로 지금의 자리를 준다 |
| `prompt.md` | Claude 가 쓴 첫 글 |

**마지막 줄이 판결이다.** 모든 명령이 표준 출력의 마지막 줄에 하나를 낸다.

| 마지막 줄 | 종료 코드 |
|---|---|
| `codex-review: STARTED <창 이름>` · `DONE <원문 경로>` · `CLOSED` | 0 |
| `codex-review: FAILED <사유>` | 1 |
| (잘못된 인자) | 2 |
| `codex-review: UNAVAILABLE <사유>` · `SKIPPED` | 3 |
| `codex-review: PENDING <answer\|close>` | 4 — 같은 명령을 다시 부른다 |

---

# PR 1 — 코드 리뷰

**시작 전:** `gh pr view` 로 #525 · #526 · #527 · #528 · #531 이 합쳐졌는지 보고 `git merge origin/main` 을 한다. 남은 것이 있어도 시작할 수 있고, 충돌은 이쪽에서 푼다. #525 가 합쳐졌으면 판 올림은 그 PR 이 정한 새 방식을 따른다(Task 8).

### Task 1: codex 용 복사본

**수용 기준:** AC4 · AC7 · AC16 · AC18

**Files:**
- Modify: `plugins/quality-gates/scripts/qg-worktree.sh`, `plugins/quality-gates/scripts/review-diff.sh:253-283`
- Modify: `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md:92`
- Test: `plugins/quality-gates/tests/test_qg_worktree_helper.sh`, `plugins/quality-gates/tests/test_review_diff.sh`

**Interfaces:**
- Produces: `qg-worktree.sh create-codex <커밋> <세션 id> <실행 id> [--link <레포 기준 경로>]...` → 복사본의 절대 경로 한 줄. 이름은 `.claude/worktrees/qg-codex-<세션 앞 8자>-<실행 id>`
- Produces: `remove` 와 `own-paths` 가 이 이름도 다룬다

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다** — `test_qg_worktree_helper.sh` 에 `[create-codex]` 절을 더한다. 레포에 커밋된 `.codex/config.toml` · `pkg/.agents/skills/x/SKILL.md` · `sub/.Codex/hooks.json` · `keep/.env.sample`, 추적 안 된 `.env` · `pkg/.env.local`, 무시되는 `node_modules/m/i.js` · `pkg/node_modules/p.js` 를 두고, 커밋은 `seal-worktree.sh seal` 이 낸 것을 쓴다.

```bash
C=$(cd "$REPO" && "$WT" create-codex "$SEALED" abcdefgh1234 0a1b2c3d)
assert_eq "${C##*/}" "qg-codex-abcdefgh-0a1b2c3d" "이름에 세션과 실행이 있다"
for p in .codex pkg/.agents sub/.Codex .env pkg/.env.local; do
  [ ! -e "$C/$p" ] && ok "$p 가 빠졌다" || no "$p 가 남았다"; done
[ -f "$C/keep/.env.sample" ] && ok "커밋된 .env.* 는 남는다" || no "커밋된 .env.* 가 빠졌다"
assert_eq "$(git -C "$C" status --porcelain | grep -v node_modules)" "" "git 상태가 깨끗하다"
assert_contains "$(git -C "$C" show HEAD:.codex/config.toml)" "planted" "뺀 파일도 git show 로 읽힌다"
[ -L "$C/node_modules" ] && [ -L "$C/pkg/node_modules" ] && ok "의존성 폴더는 링크다" || no "의존성 링크가 없다"
assert_contains "$(cd "$REPO" && "$WT" own-paths abcdefgh1234)" "qg-codex-abcdefgh-0a1b2c3d" "own-paths 가 안다"
before=$(cat "$REPO/.git/config"); (cd "$REPO" && "$WT" remove "$C")
[ ! -e "$C" ] && [ -f "$REPO/node_modules/m/i.js" ] && ok "링크만 지워졌다" || no "원본이 지워졌다"
```

  `before` 는 복사본을 만들기 전에 재고, 지운 뒤의 `.git/config` 와 `assert_eq` 로 견준다. `remove` 가 `qg-codex-abcdefgh-XYZ`(실행 id 꼴이 아님)를 rc 2 로 거부하는 것도 본다.
- [ ] **Step 2: 실패를 본다** — `bash plugins/quality-gates/tests/test_qg_worktree_helper.sh`. Expected: `unknown subcommand: create-codex`
- [ ] **Step 3: `create-codex` 를 만든다**
  - 만들기는 `make_detached_worktree` 를 쓴다. `prefix=codex` 이고 이름 끝에 실행 id 를 붙일 수 있게 넷째 인자를 더한다. 받은 커밋을 작업 폴더와 견주지 않는다.
  - 빼는 것: 커밋 트리의 경로 가운데 한 마디라도 소문자로 바꿔 `.codex` · `.agents` 인 것, 그리고 `git ls-files --others --exclude-standard` 에 있으면서 이름이(소문자로) `.env` 이거나 `.env.` 으로 시작하는 것. 복사본에서 `git update-index --skip-worktree -z --stdin` 으로 표시한 뒤 지운다. `git sparse-checkout` 은 쓰지 않는다.
  - 잇는 것: `git ls-files --others --ignored --exclude-standard --directory` 가 낸 폴더 가운데 마지막 이름이 `node_modules` · `.venv` · `venv` · `vendor` 인 것과 `--link` 로 받은 것. 레포 밖으로 풀리는 `--link` 는 rc 2.
  - 어느 걸음이든 실패하면 만든 복사본을 지우고 rc 2.
- [ ] **Step 4: 통과를 본다** — 같은 명령. Expected: 실패 0
- [ ] **Step 5: `review-diff.sh` 의 실패하는 테스트를 쓴다** — 이번 세션의 등록된 `qg-codex-<SID8>-0a1b2c3d` 와 세션 폴더의 `codex/run-0a1b2c3d.json` · `raw-0a1b2c3d.md` · `findings.yaml` · `prompt.md` 는 `review-i1.names` 에 없고 `self_state` 에 든다. 다른 세션의 등록된 `qg-codex-zzzzzzzz-0a1b2c3d` 는 `degraded: yes` 와 이름을 낸다. `codex/evil.py` 는 리뷰 대상으로 남는다.
- [ ] **Step 6: `QG_NAMES` 에 `codex/(run-[0-9a-f]{8}\.json|raw-[0-9a-f]{8}\.md|findings\.yaml|prompt\.md)` 를, `QG_WT_ANY_RE` · `QG_WT_RE` 에 새 이름을 더한다.** `state-file-format.md` 의 파일 목록에도 넷을 적는다(테스트가 그 목록과 문법을 견준다).
- [ ] **Step 7: 통과를 본다** — `bash plugins/quality-gates/tests/test_review_diff.sh`, `test_seal_no_side_effects.sh`, `test_e2e_state.sh`. Expected: 실패 0
- [ ] **Step 8: 망가뜨려 본다** — `.agents` 빼기를 지우면 Step 1 이, 새 이름을 `QG_WT_RE` 에서 빼면 Step 5 가 붉어지는지 보고 되돌린다.
- [ ] **Step 9: Commit** — `feat(qg): codex 가 고쳐 볼 수 있는 버릴 복사본을 만든다`

### Task 2: 스위치와 로그인 확인

**수용 기준:** AC11 · AC16

**Files:**
- Modify: `shared/codex/detect_codex.sh`, `plugins/{quality-gates,spec-distill}/scripts/codex-killswitch.conf`, `plugins/{quality-gates,spec-distill}/switches.md`, `plugins/{quality-gates,spec-distill}/README.md`
- Test: `plugins/quality-gates/tests/test_detect_codex.sh`, `shared/tests/test_switch_tables.sh`

**Interfaces:**
- Produces: conf 의 새 줄 `WEB_KILL_SWITCH_VAR=<이름>` — quality-gates 는 `DEVBREW_QUALITY_GATES_DISABLE_WEB`, spec-distill 은 `DEVBREW_SPEC_DISTILL_DISABLE_WEB`
- Produces: `detect_codex.sh` 가 `${CODEX_HOME:-$HOME/.codex}/auth.json` 을 본다. 출력의 꼴은 그대로다

- [ ] **Step 1: 실패하는 테스트** — `HOME` 에는 로그인 파일이 없고 `CODEX_HOME` 에만 있으면 `codex_available: true`. `CODEX_HOME` 이 있는데 거기에 없으면 `HOME` 에 있어도 `auth_missing`.
- [ ] **Step 2: 실패를 보고 고친 뒤 통과를 본다** — `bash plugins/quality-gates/tests/test_detect_codex.sh`, `bash plugins/spec-distill/tests/test_detect_codex.sh`
- [ ] **Step 3: 스위치 표를 고친다** — quality-gates 표에 「`DEVBREW_QUALITY_GATES_DISABLE_WEB` · quality-gates 의 codex 웹 검색 · 남음」 을 더하고 spec-distill 표에서 그 은퇴 행을 지운다. `DISABLE_DIFFERENTIAL_TEST` 행(quality-gates)의 「끄는 것」 에 codex 의 테스트 실행을 더한다. README 의 표는 바이트까지 같아야 한다. `test_switch_tables.sh` 의 이름 → 상태 지도도 맞춘다.
- [ ] **Step 4: 통과를 본다** — `bash shared/tests/test_switch_tables.sh`, `bash shared/tests/test_entry_preflight.sh`, `bash plugins/spec-distill/tests/test_readme_sync.sh`, `bash plugins/spec-distill/tests/test_web_kill_switch.sh`, `bash shared/tests/test_docreview_codex.sh`. 은퇴한 이름이 웹을 끄지 않는다는 뒤 두 테스트는 spec-distill 에서 여전히 참이라 그대로 통과해야 한다.
- [ ] **Step 5: Commit** — `feat(qg): codex 의 웹 검색을 끄는 스위치를 되살린다`

### Task 3: 권한 설정과 띄우기 전 확인

**수용 기준:** AC2 · AC3 · AC4 · AC5 · AC6 · AC11

**Files:**
- Create: `shared/codex/codex_review.py`, `shared/tests/test_codex_review.py`
- Create(링크): `plugins/quality-gates/scripts/codex_review.py` → `../../../shared/codex/codex_review.py`

**Interfaces:**
- Produces:

```python
class Stop(Exception):            # reason: 판결 줄에 싣는 한 낱말
    reason: str

@dataclass
class Run:                        # run-<id>.json 에 그대로 저장한다
    run_id: str; window: str; permission: str; copy: str; tmp: str
    out: str; raw: str; prompt: str; session_id: str; started_at: float
    read_only: bool; web: bool
    record: str = ""; succeeded: bool = False; failed: str = ""; closed: bool = False

def secret_paths(roots: list[Path], copy: Path, home: Path, codex_home: Path) -> list[str]
def codex_args(run: Run, denied: list[str], profile: str) -> list[str]   # MCP 끄기를 뺀 -c · --disable · -p 전부
def mcp_off_args(codex: str, args: list[str], env: dict) -> list[str]    # 못 읽거나 끈 뒤에도 켜져 있으면 Stop
def preflight(codex: str, run: Run, args: list[str], denied: list[str], env: dict) -> None  # 다르면 Stop
```

- Consumes: Task 2 의 `WEB_KILL_SWITCH_VAR`, 있는 `model_tier.py codex-profile --root <레포>`

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다** — 가짜 `codex` 는 받은 인자를 적고 `FAKE_MCP`(차례로 낼 JSON) · `FAKE_PROBE`(시험 출력)를 내는 스크립트다.

```python
def test_args_carry_every_limit(self):
    a = joined(codex_args(self.run_, ["/h/.ssh"], ""))
    p = self.run_.permission
    self.assertRegex(p, r"\Adevbrew-[0-9a-f]{8}\Z")
    for want in ("-a never", "--disable apps", "--disable hooks", "project_doc_max_bytes=0",
                 f'permissions.{p}.extends=":workspace"', f'default_permissions="{p}"',
                 '"/h/.ssh"="deny"', '":slash_tmp"="read"', f'"{self.run_.tmp}"="write"',
                 "shell_environment_policy.ignore_default_excludes=false", 'web_search="live"'):
        self.assertIn(want, a)
    self.assertNotIn("--disable plugins", a)

def test_read_only_switch_gives_no_write_place(self):   # read_only=True
    self.assertIn('.extends=":read-only"', a); self.assertNotIn('="write"', a)

def test_web_switch(self):            # web=False
    self.assertIn('web_search="disabled"', a)

def test_secret_paths(self):
    # 작업 폴더의 .env · sub/.env.local, 밖을 가리키는 링크 .env.link, 복사본 안의 .env.sample
    got = secret_paths([work], copy, home, codex_home)
    for p in (work/".env", work/"sub/.env.local", work/".env.link", target, home/".ssh", codex_home/"auth.json"):
        self.assertIn(str(p), got)
    self.assertFalse([p for p in got if p.startswith(str(copy))])

def test_mcp_left_on_or_unreadable_stops(self):
    # 끈 뒤에도 enabled 가 남음 → mcp_still_enabled / JSON 이 아님 · 시간 초과 → mcp_unreadable

def test_preflight_stops_when_a_limit_is_open(self):
    # 시험 이름마다 하나씩 반대로 낸 출력, 줄 하나가 빠진 출력, 명령 실패 → 모두 Stop("limits_not_enforced")
```

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest shared/tests/test_codex_review.py -v`. Expected: `ModuleNotFoundError`
- [ ] **Step 3: 구현한다**
  - 신뢰와 새 판 질문을 끄는 인자는 §4 「멈추는 질문」 대로다. TOML 문자열은 `json.dumps(..., ensure_ascii=False)` 로 만든다.
  - `secret_paths`: 작업 폴더와 본 checkout(`git worktree list --porcelain` 의 첫 줄)을 `.git` 만 빼고 끝까지 걷는다. 있는 것만 넣고, 링크면 가리키는 실제 경로도 넣는다.
  - `mcp_off_args`: `codex mcp list --json` 에서 켜진 것마다 `mcp_servers.<이름>.enabled=false` 를 준다. 설정 오류가 나면 그 이름만 `{command="/usr/bin/false",enabled=false}` 로 바꿔 다시 읽는다. 이 확인이 `codex sandbox` 시험보다 앞선다.
  - `preflight`: `codex sandbox -P <권한 이름> -C <복사본>` 으로 `/bin/bash` 한 번에 시험을 모두 돌린다. 시험은 복사본 쓰기 · 전용 임시 폴더 쓰기 · 밖에 쓰기(`<run-dir>` 과 시스템 임시 폴더에 스크립트가 만든 파일) · 못 읽을 파일마다 읽기 · 스크립트가 연 `127.0.0.1` 포트에 접속이다. **샌드박스 없이 같은 시험을 먼저 돌려** 모두 되는지 본다. 원래 안 되는 시험은 막혔다는 증거가 아니다. 읽기 전용이면 앞의 두 쓰기도 막혀야 한다.
  - 시험이 읽은 비밀 파일의 내용은 `/dev/null` 로 버린다. 출력에는 `시험 이름=ok|blocked` 만 남긴다.
  - 바깥 명령에는 모두 60초 제한을 둔다.
- [ ] **Step 4: 통과를 본다** — 같은 명령. Expected: `OK`
- [ ] **Step 5: 레포 공통 검사** — 새 파일을 `git add` 한 뒤 `bash shared/tests/test_copy_of_contract.sh`, `test_python_floor.sh`, `test_inline_python_isolated.sh`, `test_no_new_duplication.sh`, `python3 plugins/quality-gates/tests/test_utf8_explicit.py`. Expected: 실패 0. 링크가 아직 없는 spec-distill 때문에 붉어지면 부르는 곳이 있는 플러그인만 링크를 요구하도록 그 검사가 도출하는지 먼저 읽고, 도출하지 못하면 spec-distill 링크를 지금 만든다.
- [ ] **Step 6: 한도를 쓰지 않는 손 확인** — 버릴 레포에 `.codex/config.toml`(쓰기를 `/Users` 로 넓히고 인터넷을 여는 것, MCP 서버 하나), `.codex/hooks.json`, `.agents/skills/planted`, `AGENTS.md` 를 심고 진짜 codex 로 `mcp_off_args` · `preflight` 를 돌린다. 같은 인자의 `codex debug prompt-input` 에 심은 글이 없고 개인 플러그인 스킬은 있는지 본다. 결과를 `<scratchpad>/pr1-hand-check.md` 에 적는다.
- [ ] **Step 7: 망가뜨려 본다** — `deny` 를 빼기, `extends` 를 바꾸기, 대조 시험 빼기를 하나씩 해 보고 붉어지는지 본 뒤 되돌린다.
- [ ] **Step 8: Commit** — `feat(codex): 리뷰용 권한을 정하고 띄우기 전에 막히는지 확인한다`

### Task 4: `start`

**수용 기준:** AC5 · AC8 · AC12 · AC16

**Files:**
- Modify: `shared/codex/codex_review.py`, `shared/tests/test_codex_review.py`

**Interfaces:**
- Consumes: Task 1 의 `create-codex` · `remove`, Task 3 의 함수
- Produces: `codex_review.py start --commit <SHA> --prompt <파일> --run-dir <폴더> --out <목록 파일> --session <세션 id> [--link <경로>]... [--skip <이유>]`
- Produces: `write_failure(out: Path, reason: str) -> None` · `load_runs(run_dir: Path) -> list[Run]` · `close_run(run: Run, now: bool) -> str`(`"closed"` 또는 `"pending"`, 닫지 못하면 `Stop("window_alive")`)
- Produces: `find_record(run: Run, codex_home: Path) -> Path | None` · `limits_applied(context: dict, run: Run) -> bool`

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다** — 가짜 `hc` 는 받은 인자를 적고, `run` 때 `FAKE_CONTEXT` 로 세션 기록 파일을 만든다.

```python
def test_start_launches_with_limits(self):
    r = self.start(); self.assertEqual(r.last, f"codex-review: STARTED codex-review-{r.id}")
    argv = self.hc_call("run")
    for w in ("--bg", "--no-notify", "--no-parent"): self.assertIn(w, argv)
    self.assertIn(f"TMPDIR={r.state['tmp']}", argv); self.assertEqual(argv[-2:], ["--", self.prompt_text])

def test_failures_never_look_clean(self):
    # preflight 실패 → hc run 이 불리지 않음 · limits_not_enforced
    # 적용된 쓰기 자리가 하나 더 있음 / network 가 enabled / approval 이 never 아님 → 창을 닫고 limits_differ
    # 30초(테스트는 짧게) 안에 기록 없음 → no_record
    # hc 없음 → UNAVAILABLE hc_missing, rc 3
    for case in cases:
        doc = yaml_like(self.out); self.assertIs(doc["meta"]["codex_failed"], True)
        self.assertEqual(doc["meta"]["reason"], case.reason); self.assertNotIn("findings", doc)

def test_downstream_reads_the_failure(self):
    # 진짜 docreview_route.py prepare-recritic → codex_absent true
    # 진짜 synthesize_artifact_findings.py --phase key → 실패한 출처 1

def test_other_records_are_ignored(self):
    # 같은 cwd 의 더 오래된 기록 · 다른 cwd · source 가 cli 아님 · 다른 권한 이름 → find_record 가 고르지 않음

def test_previous_list_is_emptied(self):
    # 앞 라운드의 codex_failed: false 가 든 목록 → start 뒤 없음. 지울 수 없으면 FAILED out_not_cleared
```

- [ ] **Step 2: 실패를 본다** — `python3 -m unittest shared/tests/test_codex_review.py -v`
- [ ] **Step 3: 구현한다 — §3 의 순서 그대로**
  - 하루 넘은 실행은 `<run-dir>/../../*/<run-dir 이름>/run-*.json` 에서 찾는다. 상태 파일에 적힌 창과 복사본만 건드린다.
  - 쓸 수 있는지는 형제 `detect_codex.sh` 로 본다. 사유는 그 `skip_reason` 그대로다. 그다음 `hc` 를 찾는다.
  - `hc` 는 부른 쪽의 환경 변수를 넘기지 않는다(2026-12-24 에 잼). 그래서 `/usr/bin/env PATH=… TMPDIR=<전용> CODEX_HOME=… <codex 절대 경로> …` 로 띄운다. 비밀이 명령 줄에 남지 않게 그 밖의 변수는 싣지 않는다.
  - 첫 글은 `--` 뒤의 한 인자로 준다. 창 이름은 `codex-review-<id>`, 상태 파일은 창을 띄우기 **전에** 쓴다.
  - `find_record`: `<CODEX_HOME>/sessions/*/*/*/rollout-*.jsonl` 가운데 띄운 뒤에 생겼고 `session_meta.cwd` 가 복사본, `source` 가 `cli`, `turn_context.active_permission_profile.id` 가 이번 이름인 것.
  - `limits_applied`: `permission_profile.file_system.entries` 에서 `access` 가 `write` 인 경로의 집합이 복사본과 전용 임시 폴더와 같고(읽기 전용이면 빈 집합), `network` 가 `restricted`, `approval_policy` 가 `never`. 칸이 없으면 거짓이다.
  - `close_run`: `hc kill` → `hc get` 이 `finished` 나 `not_found` → `hc rm` → `qg-worktree.sh remove` → 전용 임시 폴더 → `closed: true`. 30초 안에 끝나지 않으면 `window_alive` 이고 복사본을 지우지 않는다. 이 과제에서는 `now` 와 상관없이 바로 닫는다. 기다리는 갈래는 Task 6 이 더한다.
  - 실패한 실행은 `close_run` 으로 창과 복사본을 치우고 끝낸다. `--skip` 은 아무것도 띄우지 않고 `SKIPPED` 를 낸다. 성공이 아닌 끝은 모두 `--out` 에 `meta:` 의 `codex_failed: true` 와 `reason` 을 쓴다.
- [ ] **Step 4: 통과를 본다.** Expected: `OK`
- [ ] **Step 5: 망가뜨려 본다** — `limits_applied` 가 늘 참 · 권한 이름 대조 빼기 · 실패 표시에 `findings: []` 더하기. 하나씩 붉어지는지 본다.
- [ ] **Step 6: Commit** — `feat(codex): 리뷰를 herdr 창에 띄우고 적용된 제한을 확인한다`

### Task 5: `wait`

**수용 기준:** AC8 · AC9 · AC15

**Files:**
- Modify: `shared/codex/codex_review.py`, `shared/tests/test_codex_review.py`

**Interfaces:**
- Consumes: Task 4 의 `Run` · `write_failure` · `find_record`
- Produces: `codex_review.py wait --run-dir <폴더>` — 아직 닫지 않은 가장 새 실행을 본다
- Produces: `read_turns(record: Path) -> list[Turn]`(`Turn(id, started_at, state, answer, error)`, `state` 는 `running` · `complete` · `aborted`) · `judge(turns: list[Turn], started_at: float, window_alive: bool, now: float) -> tuple[str, str]`

- [ ] **Step 1: 실패하는 테스트** — `judge` 를 표로 본다. 위에서부터 먼저 맞는 줄이 답이다.

| 상황 | 기대 |
|---|---|
| 끝난 답이 있고 도는 턴 없음 | `("done", "")` |
| 끝난 답이 있고 1시간 안 된 턴이 도는 중, 창 살아 있음 | `("pending", "")` |
| 끝난 답이 있고 도는 턴이 1시간 넘음, 또는 창 없음 | `("done", "")` |
| 끝난 답이 있고 그 뒤 턴이 끊기거나 오류 | `("done", "")` |
| 답 없음, 마지막 턴이 오류로 끝남 | `("failed", "<codex_error_info>")`, 값이 없으면 `turn_error` |
| 답 없음, 마지막 턴이 빈 답으로 끝남(공백만 포함) | `("failed", "empty_answer")` |
| 답 없음, 창 없음 | `("failed", "window_gone")` |
| 답 없음, 띄운 지 1시간 넘음 | `("failed", "timeout")` |
| 답 없음, 도는 중이거나 끊김 | `("pending", "")` |

  명령으로는 넷을 더 본다: 답 둘이 원문 파일에 순서대로 있음 · 끝이 잘린 마지막 줄은 다시 읽음(중간 줄이 깨졌으면 `record_unreadable`) · 빈 답 실패 뒤 답이 오면 실패 표시가 지워지고 `DONE` · 한 번 `DONE` 이면 기록이 사라져도 `DONE`.
- [ ] **Step 2: 실패를 본다**
- [ ] **Step 3: 구현한다** — 2초마다 기록을 읽는다. 시작은 `task_started`, 끝은 `task_complete`(`last_agent_message` · `error`), 끊김은 `turn_aborted` 이고 `turn_id` 로 묶는다. 창이 살아 있는지는 `hc get <창> --json` 의 `state == "live"` 로만 본다. `hc` 의 `done` · `error` 와 `hc wait` 는 쓰지 않는다. 원문은 임시 파일에 쓴 뒤 바꿔 넣는다. 실패 표시를 지울 때는 스크립트가 쓴 것만 지우고 Claude 가 쓴 목록은 두지 않고 건드리지도 않는다.
- [ ] **Step 4: 통과를 보고, 표의 줄마다 조건을 뒤집어 붉어지는지 본다**
- [ ] **Step 5: Commit** — `feat(codex): 답과 실패를 codex 세션 기록에서 읽는다`

### Task 6: `close` 와 세션 폴더 정리

**수용 기준:** AC10 · AC12

**Files:**
- Modify: `shared/codex/codex_review.py`, `plugins/quality-gates/scripts/setup-qg.sh:300-306`, `plugins/quality-gates/scripts/qg-gc.py`
- Test: `shared/tests/test_codex_review.py`, `plugins/quality-gates/tests/test_setup_qg.sh`, `plugins/quality-gates/tests/test_qg_gc.py`

**Interfaces:**
- Produces: `codex_review.py close --run-dir <폴더> [--now]` — 그 폴더의 닫지 않은 실행을 모두 닫는다
- Consumes: Task 4 의 `close_run`, Task 5 의 `read_turns`

- [ ] **Step 1: 실패하는 테스트** — 창이 끝나지 않으면(가짜 `hc get` 이 계속 `live`) 복사본이 남고 `FAILED window_alive` 와 두 자리를 낸다. `setup-qg.sh` 와 `qg-gc.py` 는 닫지 못하면 `codex/run-*.json` 을 남긴다. `qg-gc.py` 는 기한이 안 된 폴더의 `close` 를 **부르지 않는다**(도는 다른 세션의 창을 닫으면 안 된다).
- [ ] **Step 2: 실패를 본다** — 세 테스트 파일
- [ ] **Step 3: 구현한다**
  - `close_run` 에 기다리는 갈래를 더한다: 도는 턴이 있으면 최대 540초 기다리고 `PENDING close`. `start` 가 앞 실행을 닫을 때도 같다. `--now`, 실패한 실행, 도는 턴이 1시간을 넘긴 실행은 기다리지 않는다.
  - `setup-qg.sh` 는 폴더를 지우기 전에 `close --now` 를 부른다. 실패하면 `codex/` 만 남기고 나머지를 지운 뒤 알린다.
  - `qg-gc.py` 는 `gc_one` 과 같은 나이 판정(`folder_mtime_ns` · `within_grace`)을 먼저 하고, 지울 폴더에서만 `close --now` 를 부른다. 실패하면 그 폴더를 통째로 남기고 알린다.
- [ ] **Step 4: 통과를 본다.** Expected: 세 파일 모두 실패 0
- [ ] **Step 5: 진짜 `hc` 로 손 확인** — codex 대신 `sleep` 을 띄운 상태 파일로 `close` 를 돌려 창 · 복사본 · 임시 폴더가 남지 않는지, 하위 agent 안에서 띄운 창의 `parent` 가 비어 있고 agent 가 끝난 뒤에도 `live` 인지 본다. `pr1-hand-check.md` 에 적는다.
- [ ] **Step 6: Commit** — `feat(codex): 창이 끝난 것을 본 뒤에 복사본을 치운다`

### Task 7: 절차 문서와 코드 리뷰 옮기기

**수용 기준:** AC1(코드 리뷰) · AC7 · AC8 · AC9 · AC12 · AC15

**Files:**
- Create: `shared/codex/codex-review.md`, 링크 `plugins/quality-gates/references/codex-review.md`
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(592–671, 675–684, 806–818, 1440–1476, 1628, 1665), `references/state-file-format.md:108-109`
- Test: 아래 Step 4 의 있는 테스트

**Interfaces:**
- Consumes: 앞 과제의 세 명령
- Produces: `codex-review.md` — 네 skill 이 함께 읽는다. skill 이 주는 것은 셋: 담을 커밋 · `<run-dir>` 과 `--out` · 첫 글에 넣을 경로

- [ ] **Step 1: `codex-review.md` 를 쓴다** — 100줄 안쪽. 담을 것은 다섯이다.
  1. 흐름: `start` → 다른 리뷰어와 나란히 `wait` → 옮기기 → 재비판 바로 앞에서 `wait` 한 번 더 → 어느 경로로 끝나든 `close`. `PENDING` 이면 같은 명령을 다시. 창 이름은 사용자에게 알린다.
  2. 첫 글에 담을 것: §7 의 다섯. 테스트 실행을 끄는 스위치가 켜져 있으면 돌리지 말고 읽기만 하라고 적는다. 리뷰 방법은 적지 않는다.
  3. 옮기기: §8. 하나도 빠뜨리지 않고, 급한 정도는 codex 의 말을 따르고, `meta.codex_failed: false` 는 Claude 가 적는다. 리뷰가 없는 답이면 `true` 와 사유.
  4. 재촉과 말 걸기: §10. 방향을 바꾸는 말은 사용자만 한다.
  5. 실패: 사유를 그대로 보이고 codex 없이 이어 간다. `hc_missing` 이면 herdr-core 설치 방법을 알린다. 한도에 걸리면 기다리지 않는다.
- [ ] **Step 2: `quality-pipeline/SKILL.md` 의 codex 자리를 바꾼다**
  - 「다른 전제 각도 — codex」 문단에서 옛 러너 호출과 rc 3 설명을 걷고 `codex-review.md` 를 읽으라는 말과 담을 커밋 표를 둔다. `regardless of scope` 로 늘 부른다는 문장은 남긴다.

    | 모드 | `--commit` |
    |---|---|
    | branch | `git rev-parse HEAD` |
    | topic (`status: ok`) | `topic-scope.txt` 의 `head_commit:` |
    | range | `range-scope.txt` 의 `end:` |
    | session · paths · 그 밖 | `seal-worktree.sh seal <session-id>` |

  - `<run-dir>` 은 `$RD/codex`, `--out` 은 `$RD/codex/findings.yaml`. 첫 글에는 `$RD/review-i1.diff` · `$RD/intent.md` · 뺀 생성 파일이 있으면 `$RD/review-i1.gen.diff` 의 절대 경로를 싣는다.
  - 성공했을 때만 그 지적을 `$RV/findings.yaml` 에 `agent: codex-reviewer` 로 더한다. 실패해도 다른 리뷰어의 지적은 그대로다.
  - 「Codex skip 안내」 의 보이는 사유 표에 `hc_missing` 을 더한다(각도 값은 `absent(not-installed)`). 「codex 결과 판정」 은 판결 줄과 `meta.codex_failed` 로 읽게 고친다. 파일 없음 · 0바이트 · 키 없음을 실패로 읽는 규칙은 남긴다.
  - 결과 기록 펜스가 `result.md` 에 `## codex` 를 쓴다: 원문 경로, 옮긴 개수, 재비판 뒤에 나와 판정에 넣지 않은 지적. `state-file-format.md` 의 형식에도 적고, 프롬프트 스크립트가 읽는다던 두 줄을 고친다.
  - 「실행 임시 폴더 지우기」 옆에 `close` 펜스를 두고, 중간에 멈추는 경로도 같은 펜스를 돌게 한다.
- [ ] **Step 3: 옛 러너는 남긴다** — PR 2 전까지 문서 리뷰가 `runner_common.sh` 등을 쓴다. `run_codex_reviewer.sh` 를 부르는 곳만 없어진다.
- [ ] **Step 4: SKILL 이 바뀌어 깨진 테스트만 고친다** — `plugins/quality-gates/tests/` 의 `test_skill_codex_skip_prose.sh`, `test_codex_result_banner.sh`, `test_codex_dispatch_invariant.sh`, `test_codex_gate_observation.sh`(러너가 더는 불리지 않음), `test_range_wiring.sh`(157 · 180), `test_v_requirements.sh`(V6), `test_skill_bash_allowlist_narrow.sh`, `test_pipeline_verdict_wiring.sh`, `test_angle_coverage.sh`. 옛 호출의 글자를 요구하는 단언은 지우고, 「실패를 통과로 치지 않는다」 를 지키던 단언은 새 글에서 같은 뜻을 물게 한다. 새 문구 단언은 더하지 않는다.
- [ ] **Step 5: 통과를 본다** — 위 아홉과 `bash shared/tests/test_copy_of_contract.sh`. Expected: 실패 0
- [ ] **Step 6: Commit** — `feat(qg): 코드 리뷰의 codex 를 herdr 창으로 부른다`

### Task 8: 실제 리뷰 한 번과 PR 1

**수용 기준:** AC2 · AC9 · AC10 · AC11 · AC13 · AC15

**Files:**
- Modify: 두 플러그인의 `.claude-plugin/plugin.json` · `CHANGELOG.md`, `plugins/quality-gates/README.md`

- [ ] **Step 1: README 를 고친다** — codex 가 읽기 전용 샌드박스에서 돈다는 설명과 비용 설명을 코드 리뷰에 한해 새 방식으로 바꾼다. herdr-core 가 필요하다는 것과 `hc_missing` 일 때 할 일을 적는다.
- [ ] **Step 2: 판을 올린다** — 링크로 실린 파일이 바뀌므로 둘 다 올린다. `git diff origin/main -- '*/plugin.json'` 으로 main 쪽 판을 먼저 본다. #525 가 합쳐졌으면 그 방식을 따른다.
- [ ] **Step 3: 이 브랜치를 대상으로 실제 리뷰를 끝까지 돌린다** — `claude --plugin-dir plugins/quality-gates` 로 연 새 세션에서 `/quality-gates:quality-pipeline`. codex 한도에 걸리면 기다리지 않고 풀린 뒤 다시 한다. 이 확인 없이 PR 1 을 합치지 않는다. 볼 것을 `pr1-hand-check.md` 에 적는다.
  - 걸린 시간, 지적 수, 원문 경로와 옮긴 개수, 테스트를 실제로 돌렸는지
  - 리뷰 뒤 창에서 한 번 더 물었을 때 앞의 리뷰가 남고 새 지적이 규칙대로 갈리는지
  - 끝난 뒤 창 · 복사본 · 임시 폴더가 없는지, 원래 레포의 `.git/config` 와 `git status` 가 그대로인지
  - `DEVBREW_QUALITY_GATES_DISABLE_WEB=1` 로 띄웠을 때 기록의 웹 설정이 꺼짐인지(띄우고 바로 닫는다)
  - 진짜 한도에 걸렸다면 그 기록의 오류 값
- [ ] **Step 4: 막는 지적을 고친다** — 고친 뒤 qg 는 확인이 필요할 때만 다시 돈다.
- [ ] **Step 5: 전체 테스트를 한 번 돌린다** — `bash tools/suite/run-all.sh`. main 과 견줘 새로 붉은 것이 없어야 한다.
- [ ] **Step 6: 사용자에게 push 와 PR 만들기를 묻는다** — 하라고 하면 PR 본문에 Step 3 의 결과, 「테스트할 자리」 표, codex 를 부른 횟수를 싣는다.

---

# PR 2 — 문서 리뷰 셋과 삭제

PR 1 이 합쳐진 뒤 `origin/main` 에서 새 브랜치 `feature/codex-doc-reviews` 로 시작한다. PR 1 의 실제 리뷰에서 배운 것이 아래와 다르면 계획을 먼저 고쳐 사용자에게 보인다.

### Task 9: 복사본 스크립트를 함께 쓴다

**수용 기준:** AC16

**Files:**
- Move: `plugins/quality-gates/scripts/{seal-worktree.sh,qg-worktree.sh}` → `shared/worktree/`
- Create(링크): 두 플러그인의 `scripts/{seal-worktree.sh,qg-worktree.sh}`, spec-distill 의 `scripts/codex_review.py` · `references/codex-review.md`

**Interfaces:**
- Produces: 네 skill 모두 자기 플러그인의 `scripts/` 에서 같은 이름으로 부른다

- [ ] **Step 1: 링크로 불러도 형제를 찾는지 본다** — 두 스크립트는 `dirname "${BASH_SOURCE[0]}"` 로 형제를 찾는다. 링크의 폴더가 나오므로 `workspace.py` 는 두 플러그인에 있고, `topic-head.sh` 는 `create-head --topic` 때만 필요해 quality-gates 에만 둔다.
- [ ] **Step 2: 옮기고 링크한 뒤 돌린다** — `test_qg_worktree_helper.sh`, `test_seal_no_side_effects.sh`, `test_runtime_contract_invariance.sh`, `shared/tests/test_copy_of_contract.sh`, `test_guards_declaration_mapping.sh`. 옛 경로를 적은 `# guards:` 줄을 고친다. 실행 비트(100755)와 링크 모드(120000)를 `git ls-files -s` 로 본다.
- [ ] **Step 3: spec-distill 링크로 `create-codex` · `own-paths` · `remove` 를 임시 레포에서 한 번 돌린다.**
- [ ] **Step 4: Commit** — `refactor(shared): 복사본 스크립트를 두 플러그인이 함께 쓴다`

### Task 10: 일반 문서 리뷰

**수용 기준:** AC1

**Files:**
- Modify: `plugins/quality-gates/skills/artifact-critique/SKILL.md`(55, 161–170, 206–286, 446)
- Test: `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`, `test_synthesize_artifact_findings.sh`

- [ ] **Step 1: 「2. codex co-reviewer」 를 `codex-review.md` 를 읽는 짧은 문단으로 바꾼다** — 커밋은 `seal-worktree.sh seal`, `<run-dir>` 은 `.claude/quality-gates/<SID>/codex`, `--out` 은 지금의 `codex.yaml` 자리. 첫 글에는 인가된 `canonical` 경로를 싣는다. 그 파일이 git 이 무시하는 것이면 원본의 절대 경로, 아니면 복사본 안의 경로다.
- [ ] **Step 2: 라운드와 닫기** — 라운드마다 `start`, 대상이 끝나면 `close`. 실패한 `codex.yaml` 은 지금처럼 합치기에서 뺀다. 446줄의 「codex `-s read-only`」 를 새 사실로 고친다. 파일 내용이 바깥 프로그램에 넘어간다는 동의 질문은 그대로 둔다.
- [ ] **Step 3: 깨진 단언만 고쳐 통과를 본다.** Expected: 두 파일 실패 0
- [ ] **Step 4: Commit** — `feat(qg): 문서 비평의 codex 를 herdr 창으로 부른다`

### Task 11: 설계문서 리뷰와 brief 리뷰

**수용 기준:** AC1 · AC17

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md`(`codex-gate` 펜스), `plugins/spec-distill/skills/reviewing-brief/SKILL.md`(같은 펜스와 「웹」 문단), `shared/docreview/references/reviewing-document.md`(14, 19–25), `plugins/spec-distill/references/conductor-dispatch.md:14`, 두 플러그인 `references/docreview-profiles/` 의 `web:` 설명
- Test: `plugins/spec-distill/tests/` 의 `test_reviewing_spec_residue.sh` · `test_reviewing_brief_residue.sh` · `test_reviewing_brief_skill.sh` · `test_reviewing_spec_entry_fence.sh` · `test_reviewing_spec_disclosure.sh` · `test_reviewing_spec_state_keying.sh` · `test_brief_review_meta.sh` · `test_brief_codex_axes.sh` · `test_ledger_wiring.sh` · `test_conductor_dispatch_reference.sh`, `shared/tests/test_docreview_procedure_paths.sh` · `test_docreview_route.sh`

- [ ] **Step 1: 두 펜스를 `start` 호출로 바꾼다** — `--out` 은 `$STATE_DIR/docreview-codex.yaml`, `<run-dir>` 은 `$STATE_DIR/codex`, 커밋은 `seal-worktree.sh seal`. 앞 산출물 비우기는 `start` 가 하므로 펜스의 `neutralise` 를 걷는다. 비우지 못하면 `FAILED out_not_cleared` 이고, 엔진이 이번 라운드보다 오래된 파일을 없는 것으로 읽는 규칙은 그대로다.
- [ ] **Step 2: brief 리뷰의 건너뜀** — 있는 이유 칸을 `--skip` 으로 넘긴다. 이유가 비면 넘기지 않는다. spec-review 에는 `--skip` 을 두지 않는다. brief 리뷰의 첫 글에는 번들 파일의 절대 경로를 싣는다.
- [ ] **Step 3: 닫는 자리** — 다음 라운드의 `start` 가 앞 창을 닫는다. 마지막 창은 승인 질문의 답을 받은 뒤 닫는다. 리뷰를 거치지 않고 끝나는 경로도 `close` 를 부른다.
- [ ] **Step 4: 절차서 4단계를 고친다** — 옛 러너의 rc 3 설명을 걷고 판결 줄로 읽게 한다. 재비판 바로 앞의 `wait` 한 번을 더한다. `web:` 은 Claude 리뷰어에만 걸리고 codex 는 스위치만 따른다고 적는다. `conductor-dispatch.md` 의 줄은 「이 플러그인의 `codex_review.py` 로만 부른다」 로 바꾼다.
- [ ] **Step 5: 깨진 단언만 고쳐 통과를 본다** — 「직전 라운드의 결과가 이번 것으로 읽히지 않는다」 는 `start` 를 가짜 `codex` · `hc` 로 돌려 계속 확인한다.
- [ ] **Step 6: Commit** — `feat(spec-distill): 설계문서와 brief 리뷰의 codex 를 herdr 창으로 부른다`

### Task 12: 옛것 지우기

**수용 기준:** AC1 · AC14

**Files:** 아래 표

- [ ] **Step 1: 지울 표를 만들어 사용자에게 승인받는다** — `docs/testing.md` 의 「지우기 · 합치기 · 줄이기의 승인과 기록」 대로 다섯 칸 표다. 출발은 아래이고, 파일마다 열어 본 뒤 확정한다. 안 풀 것 넷이나 비밀 차단을 지키던 확인은 새 테스트의 이름을 함께 적는다. **승인 전에는 지우지 않는다.**

| 처리 | 파일 |
|---|---|
| 지움 — 스크립트 | `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` · `run_docreview_codex_reviewer.sh` · `build_codex_prompt.py` · `build_artifact_codex_prompt.py` · `extract_codex_artifact_yaml.py` · `codex_findings_to_yaml.py` · `codex_jsonl.py` · `codex_prompt_common.py` · `prompt-preamble.md` · `runner_common.sh` 와 그 링크 · 사본 |
| 지움 — quality-gates 테스트 | `test_artifact_codex_reviewer.sh` · `test_build_codex_prompt.sh` · `test_codex_exit_meta.sh` · `test_codex_extractor_positive_marker.sh` · `test_codex_invocation_contract.sh` · `test_codex_profile_arg.sh` · `test_codex_prompt_untrusted_clause.sh` · `test_codex_runner_degrade_contract.sh` · `test_codex_runner_no_effort_pin.sh` · `test_codex_runner_scratch_cleanup.sh` · `test_extract_codex_invocations.sh` · `test_findings_parser.sh` · `test_sandbox_enforced.sh` · `test_codex_gate_observation.sh` · `test_codex_reviewer_frontmatter.sh` · `spike/test_codex_json_extraction.sh` |
| 지움 — 관측기 · 가짜 | `lib/codex_observation.sh` · `lib/extract_codex_invocations.py` · 두 플러그인의 `mock-codex-*.sh` · `capture-codex/` · `fixtures/docreview/codex-stub.sh` (다른 테스트가 쓰지 않는 것만) |
| 지움 — 그 밖의 테스트 | `shared/tests/test_codex_project_doc_off.sh` · `test_codex_runner_scratch_trap_order.sh` · `test_runner_disposition.sh` · `test_docreview_codex.sh`, spec-distill 의 `test_codex_findings_to_yaml.py` · `test_brief_codex_axes.sh` |
| codex 부분만 덜어 냄 | quality-gates 의 `test_codex_copies_agree.sh`(감지기 확인은 남김) · `test_plain_field_path.sh` · `test_worktree.sh` · `test_compute_test_scope_candidates.sh` · `test_guards_declaration_mapping.sh` · `test_security_reviewer_persona.sh` · `test_v_requirements.sh` · `test_utf8_explicit.py` · `test_codex_backward_compat.sh` 와 원장, `shared/tests/` 의 `test_copy_of_contract.sh` · `test_docreview_agent_fields.sh` · `test_docreview_procedure_paths.sh` · `test_inline_python_isolated.sh` · `test_nofollow_write.sh` · `test_python_floor.sh` · `variant_of.py` · `fixtures/docreview/mutate_profile_shape.py`, spec-distill 의 `test_web_kill_switch.sh` · `test_overdesign_rubric.sh` · `test_review_hook_removed.py` · `test_yaml_scalar_single_definition.py` |

- [ ] **Step 2: 계속 쓰는 것을 먼저 옮긴다** — `codex_profile_name` 의 알림(옛 `[profiles.<이름>]` 칸이면 `-p` 를 빼고 알림)이 `codex_review.py` 에 있는지 보고, 없으면 옮긴다. `hook_common.py` 가 견주던 `_yaml_scalar` 는 견줄 짝이 사라지므로 주석과 테스트를 함께 고친다. 문서 리뷰 프로필의 꼴 검사가 옛 러너에만 있었는지 보고, `docreview_state.py profile-check` 가 이미 하면 그대로 지운다.
- [ ] **Step 3: 지우고 남은 언급이 없는지 본다**

```bash
git grep -nE 'run_(docreview_|artifact_)?codex_reviewer|codex_findings_to_yaml|codex_jsonl|codex_prompt_common|prompt-preamble|runner_common|extract_codex|build_(artifact_)?codex_prompt|codex exec' \
  -- plugins shared tools docs/plugin-authoring.md docs/testing.md ':!*CHANGELOG.md'
```

  Expected: 0줄
- [ ] **Step 4: 덜어 낸 테스트와 `shared/tests/` 의 공통 검사를 돌린다.** Expected: 실패 0. `# guards:` 가 가리키던 파일이 사라져 선언이 비지 않았는지도 본다.
- [ ] **Step 5: `docs/removed-tests.md` 에 지운 확인마다 한 줄을 적고 Commit** — `refactor(codex): 읽기 전용 러너와 그것만 지키던 테스트를 지운다`

### Task 13: 문서 · 두 라운드 확인 · PR 2

**수용 기준:** AC11 · AC16 · AC17

**Files:**
- Modify: 두 플러그인의 `switches.md` · `README.md` · `plugin.json` · `CHANGELOG.md`, `docs/plugin-authoring.md`, `shared/README.md`, `shared/tests/test_switch_tables.sh`

- [ ] **Step 1: 스위치 표와 README** — 웹 끄기가 설계문서 · 일반 문서 리뷰의 codex 에도, 테스트 실행 끄기가 문서 리뷰 셋의 codex 에도 걸린다고 적는다. 「codex 는 OS 수준 읽기 전용」 이라고 적은 문장을 새 사실로 바꾼다. `bash shared/tests/test_switch_tables.sh` 와 `test_readme_sync.sh` 가 통과해야 한다.
- [ ] **Step 2: 설계문서 리뷰를 두 라운드 돌린다** — 버릴 설계문서로. 둘째 라운드에서 `hc ls --json` 의 `codex-review-*` 창이 하나인지, `raw-*.md` 가 둘인지, 끝난 뒤 아무것도 남지 않는지 본다. 일반 문서 리뷰와 brief 리뷰는 한 라운드씩 돌린다.
- [ ] **Step 3: 수용 기준을 하나씩 대조한다** — 마지막 전체 리뷰가 `AC1: 구현됨 — 근거` 꼴로 보고하게 하고 `check_bundle_coverage.py --impl` 로 확인한다. 미룬 것은 설계문서 `## 미룸` 표에 적는다. PR 1 에서도 같은 보고를 하되 PR 2 몫(AC1 의 나머지 · AC14 · AC17)은 받는 곳을 PR 2 로 적는다.
- [ ] **Step 4: 전체 테스트 한 번, 품질 게이트 한 번을 돌린다.**
- [ ] **Step 5: 사용자에게 push 와 PR 만들기를 묻는다** — 본문에 승인받은 삭제 표와 Step 2 의 결과를 싣는다.

---

## 계획에서 정한 것

- 문서 리뷰의 첫 글도 붙여 넣지 않고 경로로 준다. 프로필의 검토 항목은 싣지 않는다(§7 「리뷰 방법이나 살필 항목은 적지 않는다」).
- 인터넷 차단은 바깥 사이트가 아니라 스크립트가 연 로컬 포트로 시험한다. 인터넷이 끊긴 컴퓨터에서도 막혔는지 알 수 있다.
- 시험마다 샌드박스 없이 되는지도 먼저 본다.
- 환경 변수의 API 키로만 로그인한 사용자는 재지 않았다. `hc` 가 환경 변수를 넘기지 않으므로 herdr 쪽에 그 변수가 없으면 `no_record` 로 실패할 수 있다. PR 1 의 README 에 적는다.
