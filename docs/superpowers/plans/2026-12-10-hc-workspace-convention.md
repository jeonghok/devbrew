# 작업 자리 약속 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 뿌리 기록 · worktree 주인 기록 · 한눈 목록을 내는 `shared/workspace/workspace.py` 와 짧은 약속 문서를 만들고, worktree 를 만들고 지우는 devbrew 자리마다 그것을 부르는 한 줄을 둔다.

**Architecture:** 모듈 하나가 git 전역 키(뿌리) · 레포 공용 git config(주인) · `git worktree list --porcelain` · `hc ls` · claude 프로세스 작업 폴더를 그때 읽어 엮는다. 자리를 따로 적는 파일은 없다. 두 플러그인(spec-distill · quality-gates)이 `scripts/workspace.py` 와 `references/workspace-convention.md` 를 심볼릭 링크로 싣고, 쓰는 자리는 한 줄로 부른다. 기록 실패는 경고만 하고 부른 쪽을 막지 않는다.

**Tech Stack:** Python 3.9(레포 바닥) · git · bash · `hc`(있으면) · `ps`/`lsof`(macOS).

**Spec:** `docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md`

## Global Constraints

- 레포 문서 · 커밋 설명 · PR 본문은 한국어. 커밋은 Conventional Commits(`feat(workspace): …`).
- `plugins/**/*.py`(링크로 실린 `workspace.py` 포함)에 `"python3"` 글자를 쓰지 않는다. 3.9 문법만.
- 모든 `open(` · `.read_text(` · `.write_text(` 에 `encoding="utf-8"`.
- `re.compile` 리터럴이 `"## 6. 사용자 원문"` 앞머리 3글자 이상과 맞지 않게 한다(머리글은 문자열 메서드로).
- 새 셸 테스트는 실행 비트 100755.
- 테스트는 사용자의 실제 `~/.gitconfig` 와 메모리 폴더를 건드리지 않는다 — `HOME` · `GIT_CONFIG_GLOBAL` · `GIT_CONFIG_NOSYSTEM=1` 를 임시로 둔다.
- 사람에게 보일 질문 문장 · 선택지 설명을 미리 적지 않는다(AC10). 새 글자 핀을 더하지 않는다(AC16).
- 경로 · 기본 브랜치 · 브랜치 이름은 박지 않고 그때 읽는다.
- 판 올림: 설치본이 바뀌는 두 플러그인(spec-distill · quality-gates)을 이 PR 에서 한 번씩 올리고 CHANGELOG 에 적는다(AC20).
- 스위트 전체는 구현자가 돌리지 않는다 — 과제마다 그 과제의 시험만. 전체 대조는 머지 전에 한 번(Task 10).

## 계획에서 정한 것 (설계 「구현자 몫」 · Deferred to plan 처리)

설계가 구현자에게 넘긴 것과 리뷰 참고 6건을 이렇게 정했다. 모두 모델 판단이다.

- **파일 이름**: 약속 문서 `shared/workspace/workspace-convention.md`. 시험 `shared/tests/test_workspace.py`(unittest).
- **주인 키 `<키>`**: git 관리 이름(`<common>/worktrees/<이름>`의 `<이름>`). 설계 기본 그대로.
- **종료 코드**: `0` 값 있음 · 성공 / `1` 기록 없음 / `2` 사용법 / `3` 거부 / `4` 실패(읽기 · 쓰기 · 잠금). `list` 는 사용법 오류가 아니면 늘 0 이다 — 읽지 못한 원천은 자료 안의 「알 수 없음」으로 낸다.
- **다른 서버**(참고 9e1f84a8): `root` · `set-root` · `repo-path` 에 `--on <서버>` 를 둔다. 붙으면 이 기계의 키를 읽지 않고 `hc exec --on <서버>` 로 그 서버의 `devbrew.workspaceRoot` 를 읽고 쓴다. 하위 명령은 여섯 그대로다. 이 기계의 뿌리가 서버로 번지지 않는다는 참고의 뜻을 지키면서, AC17 의 `hc exec` 흉내 시험을 스크립트에 걸 수 있다. 이름이 같은 다른 레포는 원격 지시서 걸음 4(브랜치 끝 대조)가 그대로 막는다.
- **원격 거두기**(2라운드 c2): 그 서버의 worktree 에는 `own` 을 부르지 않으므로(§5) 원격 거두기에 `disown` 을 두지 않는다. 원격 지시서 걸음 7 이 이 기계에 두는 worktree 는 `own` 하고, 그 worktree 는 `ledger cleanup` 이 지울 때 `disown` 된다.
- **주인 기록 재사용**(참고 720d5a56): `own` 은 쓰기 전에 그 키의 절을 통째로 지운다. `list` 는 `.created` 가 `<common>/worktrees/<이름>/commondir` 의 수정 시각보다 2초 넘게 이르면 주인 칸을 `stale`(주인 기록이 이 worktree 보다 오래됨)로 낸다. `commondir` 은 git 이 worktree 를 만들 때 한 번 쓰고 다시 쓰지 않는다.
- **동시 쓰기와 AC4**(참고 fccf272b): 쓰기마다 잠금 실패(stderr 에 `could not lock config file`)면 20–120ms 무작위로 쉬고 최대 30번 다시 한다. 시험은 20개 프로세스가 함께 써도 키 80칸이 모두 남는 것을 보고(AC4), 잠금이 풀리지 않는 경우엔 rc 4 와 경고 한 줄로 끝나는 것을 본다. AC4 는 「다시 시도가 다 실패하지 않는 한 사라지지 않고, 다 실패하면 경고한다」로 읽는다.
- **목록의 「없음」과 「못 읽음」**(참고 da13f7f5): 칸마다 셋을 가른다 — 값 · 기록 없음 · 알 수 없음(사유). 주인 칸은 `known` · `none`(키 없음 — `git config --get-regexp` rc 1) · `stale` · `unknown`(그 밖의 rc — 사유)이다. 뿌리 폴더를 못 열거나 레포의 porcelain 을 못 읽으면 그 단위에 `error: "알 수 없음 — <사유>"` 를 두고 빈 목록으로 내지 않는다.
- **이행 때 세는 세션**(참고 13d43aa5): 옛 clone 경로 **아래 어디든**(그 worktree 들 포함) 작업 폴더가 있는 live hc 세션과 claude 프로세스를 센다. `list --repo <옛 clone> --json` 의 모든 worktree 세션 칸이 `none_visible` 이고 원천 둘 다 읽혔을 때만 다음 걸음으로 간다.
- **원격 문구 핀**(참고 0b618227): 원격 지시서를 고친 뒤 `test_conductor_dispatch_reference.sh` 에서 실패하는 글자 핀은 **고친 글에서 사라진 글자를 문 것만** 지운다. 새 핀은 더하지 않는다.
- **중첩**: 다른 **링크된** worktree 경로 아래에 있는 worktree 만 중첩으로 본다(메인 체크아웃 아래 `.claude/worktrees/*` 는 보통 배치라 중첩이 아니다).
- **세션이 어느 worktree 것인가**: 작업 폴더를 담는 가장 깊은 worktree(메인 포함).
- **`disown` 이 지운 뒤 불릴 때**: 경로가 아직 등록돼 있으면 관리 이름으로 키를 찾는다. 등록이 없으면 관리 폴더가 없는 키 가운데 이름이 `basename(경로)` 이거나 그 뒤에 숫자만 붙은 것을 지운다. 후보가 둘 이상이면 아무것도 지우지 않고 rc 4 경고.
- **글자 핀**: 지휘자 · intent-sync 의 새 한 줄에 글자 확인을 두지 않는다. 링크가 실리는지는 `shared/tests/test_copy_of_contract.sh` 가 플러그인 글의 `scripts/workspace.py` · `references/workspace-convention.md` 참조에서 도출해 잰다.
- **#393**: 2026-12-10 지금 열려 있다(머지 안 됨). Task 9 에서 다시 보고, 그때도 아니면 `## 미룸` 에 올린다(AC18).

## AC14 다시 훑기 결과 (만드는 자리 · 지우는 자리 짝)

`git grep -E 'worktree (add|remove)|EnterWorktree|"worktree", *"(add|remove)"'`(tests · CHANGELOG 제외, 2026-12-10):

| 자리 | 만들기 | 지우기 | 이 계획 |
|---|---|---|---|
| `plugins/quality-gates/scripts/qg-worktree.sh` | `make_detached_worktree` 의 `git worktree add` | `remove` 하위 명령 · `clear_stale_copy` | own · disown 둘 다(Task 6) |
| `plugins/spec-distill/scripts/merge_check.py` | `make_copies` 의 `git worktree add`(base · merged) | `drop_copy` | own · disown(Task 7) |
| `plugins/spec-distill/scripts/conductor_ledger.py` | — | `c_cleanup` 의 두 `worktree remove`(스위트 사본 · 에픽 worktree) | disown(Task 7) |
| `plugins/spec-distill/references/conducting-step-3.md` | 에픽 worktree `git worktree add` · agent 결과 worktree | (거두기는 `ledger cleanup`) | own 두 줄(Task 8) |
| `plugins/spec-distill/references/conductor-remote.md` | 서버 worktree(own 안 함) · 걸음 7 이 기계 worktree | 서버 worktree 거두기(disown 안 함) | 걸음 7 에 own(Task 8) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md` | `EnterWorktree` | — | own(Task 8) |
| `plugins/spec-distill/references/conducting-manual.md` | `superpowers:using-git-worktrees` 로 만듦(손 지휘) | — | own 한 줄(Task 8) |
| `plugins/project-init/*` · 템플릿 · README 예시 | 사용자에게 보이는 예시 · 훅 관찰 | — | 해당 없음(devbrew 가 만들지 않는다) |
| `plugins/quality-gates/scripts/review-diff.sh` · `quality-pipeline/SKILL.md` | — | 사람에게 지우라고 알리는 글 | 해당 없음(스스로 지우지 않는다) |

## Review Focus

1. 이름에 점 · 대문자가 든 worktree(`foo.bar`, `Foo`) — 키를 쓰고 읽어 같은 worktree 에 다시 붙어야 한다(git 은 절 이름의 대소문자를 지킨다). Task 3 에 시험.
2. 폴더가 지워졌지만 등록이 남은(prunable) worktree — 목록에 나오고 주인 칸이 그대로 이어져야 한다(관리 폴더의 `gitdir` 로 잇는다). Task 4 에 시험.
3. `origin/HEAD` 가 없는 레포 — 머지됨 칸이 거짓이 아니라 「알 수 없음 — 기본 브랜치를 정하지 못했다」. Task 4 에 시험.
4. 경로에 공백 · 한글이 든 worktree — porcelain 과 `gitdir` 을 줄 단위로 읽어 깨지지 않아야 한다. Task 4 에 시험.
5. 상대 경로 `--worktree .` — 절대경로로 바꿔 같은 키에 닿아야 한다(intent-sync 의 한 줄이 이것을 쓴다). Task 3 에 시험.

---

### Task 0: 기본 브랜치 위로 올리기

**Files:** 없음(브랜치 작업)

- [ ] **Step 1:** `git fetch origin` 뒤 `git rebase origin/main`. 이 브랜치의 커밋은 문서 넷뿐이라 충돌이 없어야 한다. 충돌이 나면 멈추고 보고한다.
- [ ] **Step 2:** `git log --oneline origin/main..HEAD` 가 이 일의 커밋(intent · brief · 설계 · 리뷰 · 이 계획)만 보이는지 확인.

### Task 1: 모듈 뼈대 · 뿌리(`root` · `set-root`) — AC1 · AC2

기본 등급: 표준(standard) — 시험과 시그니처가 정해진 기계적 구현.

**Files:**
- Create: `shared/workspace/workspace.py`
- Create: `shared/tests/test_workspace.py`

**Interfaces:**
- Produces:
  - CLI `workspace.py root [--on <서버>]` → stdout 절대경로, rc 0 / 기록 없음 rc 1 / 실패 rc 4.
  - CLI `workspace.py set-root <경로> [--on <서버>]` → 절대경로로 바꿔 쓰고 폴더가 없으면 만든다(`--on` 이면 그 서버에서 `mkdir -p`), 쓴 명령을 stdout 한 줄로 낸다. rc 0 / 4.
  - `get_root(on: Optional[str] = None) -> Tuple[int, Optional[str], str]` — (rc, 경로, 사유).
  - `run_git(args: List[str], cwd: Optional[str] = None) -> Tuple[int, str, str]`
  - `hc_exec(server: str, argv: List[str], cwd: Optional[str] = None, timeout: Optional[int] = None) -> Tuple[int, str, str]` — `hc exec --on <서버> [--cwd D] [--timeout N] <argv…>`. `hc` 가 없으면 (4, "", "hc 없음").
  - 상수 `ROOT_KEY = "devbrew.workspaceRoot"`, 종료 코드 `OK=0 · NONE=1 · USAGE=2 · REFUSED=3 · FAILED=4`.

- [ ] **Step 1: 실패하는 시험을 쓴다** — `shared/tests/test_workspace.py` 의 공통 바탕 `IsolatedGit(unittest.TestCase)`: `setUpClass` 에서 진짜 `~/.gitconfig` 의 (있으면) `st_mtime_ns` · 크기를 적고, `setUp` 에서 임시 `HOME` · `GIT_CONFIG_GLOBAL=<tmp>/gitconfig` · `GIT_CONFIG_NOSYSTEM=1` 을 둔 환경으로 모듈을 subprocess 로 부르는 `cli(*args, env_extra=None)` 를 둔다. `tearDownClass` 에서 진짜 파일의 두 값이 그대로인지 단언한다(설계 「테스트할 자리」 — 시험이 스스로 확인).

```python
def test_root_missing_is_rc1_not_empty_success(self):
    rc, out, err = self.cli("root")
    self.assertEqual(rc, 1)
    self.assertEqual(out.strip(), "")

def test_set_root_writes_only_that_key(self):
    self.git_global("user.name", "keep-me")
    rc, out, _ = self.cli("set-root", str(self.t / "ws"))
    self.assertEqual(rc, 0)
    self.assertTrue((self.t / "ws").is_dir())
    self.assertEqual(self.cli("root")[1].strip(), str((self.t / "ws").resolve()))
    self.assertEqual(self.git_global_get("user.name"), "keep-me")
    self.assertEqual(self.global_keys(), {"user.name", "devbrew.workspaceroot"})

def test_set_root_relative_becomes_absolute(self): ...   # cwd=self.t, "ws" → self.t/ws 절대경로
def test_root_on_server_reads_server_key_not_local(self): ...   # 가짜 hc(아래) — 서버 설정에만 키
def test_root_on_server_without_hc_is_rc4(self): ...   # PATH=/usr/bin:/bin:/usr/sbin:/sbin
```

  가짜 `hc` 는 시험 안의 작은 bash 스크립트다 — `exec --on S [--cwd D] [--timeout N] cmd…` 를 받아 `GIT_CONFIG_GLOBAL=$FAKE_SERVER_GITCONFIG` 로 `cmd` 를 (`D` 가 있으면 그 폴더에서) 돌리고 그 종료 코드를 낸다. `ls --json --all` 은 `$FAKE_HC_LS` 파일을 그대로 낸다. PATH 맨 앞에 둔다.

- [ ] **Step 2:** `python3 -m unittest shared/tests/test_workspace.py -v` → 모듈이 없어 FAIL.
- [ ] **Step 3: 구현** — argparse 하위 명령. 진짜 `hc exec` 가 명령의 종료 코드를 그대로 내는지 `hc --skill`(herdr-core 안내서)로 먼저 확인한다. 다르면 멈추고 보고한다.
- [ ] **Step 4:** 같은 명령 → PASS.
- [ ] **Step 5:** 커밋 `feat(workspace): 뿌리 키를 읽고 쓰는 모듈 뼈대`.

### Task 2: 배치(`repo-path`) — AC3 · AC15

기본 등급: 표준(standard).

**Files:** Modify `shared/workspace/workspace.py` · `shared/tests/test_workspace.py`

**Interfaces:**
- Consumes: `get_root` · `run_git` · `hc_exec`.
- Produces: CLI `workspace.py repo-path <레포 이름> [--origin <url>] [--on <서버>]` → stdout `<root>/<레포 이름>`. rc 0 / 뿌리 없음 1 / 그 폴더가 있고 origin 이 다르면 3(폴더를 건드리지 않고 stderr 에 두 origin) / 읽기 실패 4. 레포 이름에 `/` · `..` · 빈 값이 있으면 2. 폴더가 없으면 경로만 내고 rc 0(받아 올 자리).

- [ ] **Step 1: 실패하는 시험**

```python
def test_repo_path_joins_root(self): ...          # → <root>/devbrew, rc 0, 폴더를 만들지 않는다
def test_repo_path_same_origin_ok(self): ...      # 그 자리에 origin=u 인 레포 · --origin u → rc 0
def test_repo_path_other_origin_refused_untouched(self):
    # 그 자리에 origin=a 인 레포, --origin b → rc 3, 폴더 안 파일 목록 · mtime 그대로
def test_repo_path_without_root_is_rc1(self): ...
def test_repo_path_rejects_slash_and_dotdot(self): ...   # "a/b", "..", "" → rc 2
def test_repo_path_on_server(self): ...           # 가짜 hc — 서버 뿌리 + 이름, 서버 쪽 origin 대조
```

- [ ] **Step 2:** 실행 → FAIL. **Step 3:** 구현(서버 쪽 폴더 확인은 `hc_exec(S, ["test","-d",p])`, origin 은 `hc_exec(S, ["git","-C",p,"remote","get-url","origin"])`). **Step 4:** PASS. **Step 5:** 커밋 `feat(workspace): 뿌리 아래 레포 자리를 낸다`.

### Task 3: 주인 기록(`own` · `disown`) — AC4 · AC5

기본 등급: 센(strong) — 잠금 재시도 · 동시 쓰기 · 지운 뒤 키 찾기의 판단이 든다.

**Files:** Modify `shared/workspace/workspace.py` · `shared/tests/test_workspace.py`

**Interfaces:**
- Produces:
  - CLI `workspace.py own --worktree <경로> [--session <id>] [--epic <로드맵/에픽>] [--purpose <글>]` — `--session` 이 없으면 `CLAUDE_CODE_SESSION_ID`, 그것도 없으면 그 칸을 쓰지 않는다. 메인 체크아웃이면 rc 3. 실패하면 stderr 경고 한 줄 + rc 4.
  - CLI `workspace.py disown --worktree <경로>` — 위 「계획에서 정한 것」의 찾기 규칙. 지울 키가 없으면 rc 0(멱등).
  - `own(worktree: str, session: Optional[str], epic: Optional[str], purpose: Optional[str]) -> Tuple[int, str]`
  - `disown(worktree: str) -> Tuple[int, str]` — Task 7 이 import 해 부른다.
  - `admin_name(worktree: str) -> Optional[str]`
  - 키 꼴 `devbrew.worktree.<관리 이름>.{session,epic,purpose,created}` · `created` 는 UTC `YYYY-MM-DDTHH:MM:SSZ`.
  - 상수 `LOCK_RETRIES = 30`, 쉼 20–120ms.

- [ ] **Step 1: 실패하는 시험**

```python
def test_own_writes_shared_config_without_path(self):
    # 임시 레포 + worktree w1 → own --purpose qg-base
    # `git config --local --get-regexp ^devbrew\.` 에 session/purpose/created 가 있고, 값 어디에도 w1 경로가 없다
def test_own_reads_session_env(self): ...          # CLAUDE_CODE_SESSION_ID=abc → .session == abc
def test_own_relative_dot(self): ...               # cwd=w1, --worktree . → 같은 키
def test_own_name_with_dot_and_upper(self): ...    # worktree 이름 "Foo.bar" → 키로 다시 읽힌다
def test_own_main_checkout_refused(self): ...      # rc 3
def test_own_clears_old_fields_first(self):        # epic 을 적은 뒤 purpose 만으로 다시 own → epic 칸이 없다
def test_concurrent_own_keeps_all(self):
    # worktree 20개, 프로세스 20개 동시 own → 키 80칸 모두 남는다(AC4)
def test_held_lock_warns_rc4_quickly(self):
    # <common>/config.lock 을 만들어 둔다 → rc 4, stderr 한 줄, 10초 안에 끝남. 끝나고 lock 을 지운다
def test_disown_registered(self): ...
def test_disown_after_remove_by_basename(self): ... # own → git worktree remove → disown 경로 → 키 없음
def test_disown_ambiguous_does_nothing(self): ...   # 관리 폴더 없는 후보 키 둘(w, w1) → rc 4, 둘 다 남음
def test_disown_no_key_is_rc0(self): ...
```

- [ ] **Step 2:** 실행 → FAIL. **Step 3:** 구현(쓰기는 `git -C <wt> config --local …`, 절 지우기 `--remove-section` 의 「없는 절」 실패는 무시). **Step 4:** PASS. **Step 5:** 커밋 `feat(workspace): worktree 를 만든 주체를 레포 git config 에 적는다`.

### Task 4: 목록(`list`) — AC6 · AC7 · AC7a · AC8 · AC9

기본 등급: 센(strong) — 원천 다섯을 엮고 「없음 / 못 읽음」을 칸마다 가른다.

**Files:** Modify `shared/workspace/workspace.py` · `shared/tests/test_workspace.py`

**Interfaces:**
- Consumes: `get_root` · `run_git` · `admin_name` · 주인 키 꼴.
- Produces:
  - CLI `workspace.py list [--json] [--repo <경로>]…` (rc 0 · 사용법 2).
  - `collect(repos: List[str]) -> dict` · `render_text(data: dict) -> str` — `--json` 과 사람용 글이 같은 `collect` 결과에서 나온다(AC9).
  - `hc_sessions() -> Tuple[Optional[List[dict]], str]` — `hc ls --json --all` 의 `terminals[]` 가운데 `state == "live"` 인 것의 (`address`, `cwd`). 원천 없음 · 실패 → (None, 사유).
  - `process_cwds() -> Tuple[Optional[List[dict]], str]` — `ps -axo pid=,comm=` 에서 `comm` 의 마지막 성분이 `claude` 인 pid 들을 `lsof -a -p <pid,…> -d cwd -Fpn` 한 번으로. claude 가 없으면 ([], "") — 「읽었고 없다」.
  - JSON 꼴(칸 이름은 약속 문서에 적는다):

```json
{
  "root": {"path": "/abs or null", "state": "ok | none | unknown", "reason": null},
  "sources": {"hc": {"state": "ok | unknown", "reason": null}, "processes": {"state": "ok | unknown", "reason": null}},
  "repos": [{
    "path": "/abs", "error": null,
    "worktrees": [{
      "path": "/abs", "main": false, "branch": "feature/x or null", "head": "sha",
      "nested_in": "/abs or null", "locked": null, "prunable": false,
      "sessions": {"state": "seen | none_visible | unknown", "seen": [{"source": "hc | process", "id": "t49 | 5639"}], "reason": null},
      "dirty": {"value": true, "reason": null},
      "merged": {"value": null, "reason": "알 수 없음 — 기본 브랜치를 정하지 못했다"},
      "owner": {"state": "known | none | stale | unknown", "session": null, "epic": null, "purpose": null, "created": null, "reason": null}
    }],
    "orphan_owner_keys": [{"name": "qg-base-1a2b", "session": null, "epic": null, "purpose": "qg-base", "created": "..."}]
  }]
}
```

  `locked` 는 잠기지 않았으면 `null`, 잠겼으면 사유 글(빈 사유면 `""`). `sessions.state` 는 원천 하나라도 그 worktree 의 세션을 봤으면 `seen`, 둘 다 읽혔는데 없으면 `none_visible`, 하나라도 못 읽었고 본 것도 없으면 `unknown`. 판정 칸(「지워도 된다」)은 없다.
  레포 고르기: 뿌리 바로 아래 폴더 가운데 `.git` 이 있는 것 + `--repo` + (뿌리 기록이 없으면) 지금 작업 폴더의 레포. 같은 공용 git 폴더는 한 번만.

- [ ] **Step 1: 실패하는 시험** — 한 번 세운 바탕(뿌리 아래 레포 둘, worktree 셋 — 하나는 다른 링크된 worktree 안 · 하나는 잠김 · 하나는 안 커밋한 변경)으로 칸마다 한 시험:

```python
def test_list_json_shape_and_repos_under_root(self): ...
def test_nested_only_inside_linked_worktree(self): ...      # 메인 아래는 null, 링크된 것 아래는 그 경로
def test_locked_prunable_from_porcelain(self): ...          # 폴더를 rm -rf 한 worktree → prunable true, 주인 칸 이어짐(RF2)
def test_owner_none_vs_unknown(self):
    # 키 없음 → none ; .git/config 를 읽기 불가(chmod 000)로 → unknown + 사유. 끝나고 권한 복구
def test_owner_stale_when_created_before_admin_dir(self):   # os.utime(commondir, now+10) → stale
def test_orphan_owner_keys(self): ...                       # own 뒤 관리 폴더째 지움 → orphan 에 이름
def test_dirty_and_merged(self): ...                        # origin/HEAD 를 둔 레포 — 머지된 브랜치 true
def test_merged_unknown_without_origin_head(self): ...      # RF3 — value null + 사유, 양의 짝은 위 시험
def test_sessions_from_fake_hc(self): ...                   # FAKE_HC_LS 의 live cwd=w1 하위 폴더 → w1 에 seen(hc)
def test_sessions_from_process(self):
    # 임시 폴더의 심볼릭 링크 claude → /bin/sleep 을 w2 를 작업 폴더로 띄움 → w2 에 seen(process). 끝나고 죽인다
def test_sessions_unknown_without_hc_and_lsof(self): ...    # PATH=/usr/bin:/bin → 두 원천 unknown, worktree 들 unknown
def test_root_missing_lists_current_repo_and_says_so(self): ...  # root.state none, 지금 레포만
def test_unreadable_root_dir_is_error_not_empty(self): ...  # 뿌리 폴더 chmod 000 → root.state unknown + 사유
def test_path_with_space_and_korean(self): ...              # RF4
def test_text_and_json_from_same_data(self):
    # render_text(collect(...)) 에 각 worktree 경로와 "알 수 없음" 사유가 나온다
def test_list_writes_nothing(self):
    # 실행 전후로 뿌리 · 레포 · 임시 HOME 의 파일 목록과 mtime 이 같다(AC6)
```

- [ ] **Step 2:** 실행 → FAIL. **Step 3:** 구현. **Step 4:** PASS.
- [ ] **Step 5: 이 Mac 실측(§6)** — 실제 환경에서 읽기만: `python3 shared/workspace/workspace.py list --repo /Users/jeonghokim/Downloads/devbrew --json > <scratchpad>/list.json` 의 걸린 시간을 `time` 으로 재고 worktree 수 · `unknown` 칸 수를 센다. 5초 안이면 나누지 않는다. 넘으면 `--brief`(세션 · 안 커밋 · 머지됨 칸을 읽지 않음)를 더하고 그 결정을 커밋에 적는다.
- [ ] **Step 6:** 커밋 `feat(workspace): 레포 × worktree × 상태 × 주인 목록`.

### Task 5: 약속 문서 · 싣기 — AC9 · AC10

기본 등급: 표준(standard).

**Files:**
- Create: `shared/workspace/workspace-convention.md`
- Create(링크): `plugins/spec-distill/scripts/workspace.py` · `plugins/quality-gates/scripts/workspace.py` → `../../../shared/workspace/workspace.py`
- Create(링크): `plugins/spec-distill/references/workspace-convention.md` · `plugins/quality-gates/references/workspace-convention.md` → `../../../shared/workspace/workspace-convention.md`
- Modify: `shared/README.md`(디렉토리 표에 `workspace/` 한 줄)

- [ ] **Step 1:** 약속 문서 — 설계 §1 의 다섯(뿌리 키 · 배치 · 만들면 `own` · 「어디 있나」는 `list` · JSON 칸 설명)과 두 한계(목록은 그 기계 것만 · 세션 칸은 두 원천이 보는 것만 — `agent-*` 같은 하위 agent 는 「보이는 세션 없음」)와 종료 코드 표. 사람에게 보일 질문 문장 · 선택지 설명은 쓰지 않는다(AC10).
- [ ] **Step 2:** 링크 넷을 `ln -s` 로 만들고 `git ls-files -s` 가 120000 으로 보이는지 확인.
- [ ] **Step 3:** `bash shared/tests/test_copy_of_contract.sh` — 이 단계에선 플러그인 글이 아직 링크 이름을 부르지 않아 「배포 지점 0건」 이 날 수 있다. 그 RED 는 Task 6–8 뒤 Step 4 에서 닫힌다는 것만 확인하고 넘어간다.
- [ ] **Step 4:** (Task 8 끝에서) 같은 시험 PASS · `bash shared/tests/test_no_new_duplication.sh` PASS.
- [ ] **Step 5:** 커밋 `feat(workspace): 약속 문서와 두 플러그인 싣기`.

### Task 6: quality-gates 의 한 줄 — AC4a · AC5 · AC12 · AC14

기본 등급: 표준(standard).

**Files:**
- Modify: `plugins/quality-gates/scripts/qg-worktree.sh`(`make_detached_worktree` 의 `git worktree add` 뒤 · `remove` 의 지운 뒤 · `clear_stale_copy` 의 지운 뒤)
- Test: `plugins/quality-gates/tests/test_qg_worktree_helper.sh`

**Interfaces:**
- Consumes: CLI `own --worktree <wt> --purpose qg-<base|head>` · `disown --worktree <wt>`.
- 부르는 꼴: `python3 -I -X utf8 "$(dirname "${BASH_SOURCE[0]}")/workspace.py" own … >/dev/null 2>"$tmp" || echo "qg-worktree: 주인 기록을 남기지 못했다 — 계속한다: $(head -1 "$tmp")" >&2` — 표준 출력(만든 경로)을 더럽히지 않고, rc 를 바꾸지 않는다(AC5). 임시 파일 대신 변수로 받아도 된다.

- [ ] **Step 1: 실패하는 시험** — 임시 `GIT_CONFIG_GLOBAL` 아래에서:
  - `create-baseline` 뒤 그 레포 `.git/config` 에 `devbrew.worktree.qg-base-<sid8>.purpose = qg-base`, 표준 출력은 경로 한 줄 그대로(AC12).
  - `remove` 뒤 그 키가 없다(AC4a).
  - `workspace.py` 를 지운 사본(또는 `own` 이 늘 rc 4 인 가짜로 바꾼 사본)에서 `create-baseline` 이 rc 0 · 경로를 낸다(AC5).
- [ ] **Step 2:** 실행 → FAIL. **Step 3:** 구현. **Step 4:** `bash plugins/quality-gates/tests/test_qg_worktree_helper.sh` · `bash plugins/quality-gates/tests/test_worktree.sh` PASS.
- [ ] **Step 5:** 커밋 `feat(qg): 일회용 트리를 만들고 지울 때 주인 기록을 적고 지운다`.

### Task 7: spec-distill 스크립트의 한 줄 — AC4a · AC5 · AC14

기본 등급: 표준(standard).

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py`(`make_copies` 의 add 뒤 own `--purpose merge-check` · `drop_copy` 의 지운 뒤 disown)
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py`(`c_cleanup` 의 두 `worktree remove` 성공 뒤 disown)
- Test: `plugins/spec-distill/tests/test_merge_check.sh` · `plugins/spec-distill/tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: `workspace.own(...)` · `workspace.disown(...)`(형제 링크를 `import workspace`). import 실패 · 예외 · rc≠0 은 `[spec-distill] 주인 기록을 …하지 못했다 — 계속한다: <사유>` 한 줄만 내고 하던 일을 잇는다(AC5).

- [ ] **Step 1: 실패하는 시험**
  - `test_conductor_ledger.py`: 에픽 worktree 에 `own` 해 둔 뒤 `cleanup --path` → 지워지고 키도 없다(AC4a). 같은 시험에서 `workspace.disown` 이 예외를 던지게 바꿔도(`unittest.mock.patch`) cleanup rc 0 · 자원 줄이 빠진다(AC5).
  - `test_merge_check.sh`: 사본 두 개를 만든 실행 뒤 그 둘의 키가 있고, `drop_copy` 로 지운 쪽은 키가 없다.
- [ ] **Step 2:** FAIL. **Step 3:** 구현. **Step 4:** 두 시험 PASS. **Step 5:** 커밋 `feat(spec-distill): 대조 사본 · 에픽 worktree 의 주인 기록을 적고 지운다`.

### Task 8: 지휘자 · intent-sync · 원격 지시서 — AC11 · AC13 · AC14 · AC15 · AC16 · AC17

기본 등급: 센(strong) — 모델이 따르는 글이고 원격 갈래를 바꾼다.

**Files:**
- Modify: `plugins/spec-distill/references/conducting-step-3.md` — 에픽 worktree 의 `git worktree add` 문장 바로 뒤: 만든 직후 `python3 "<SD>"/scripts/workspace.py own --worktree <경로> --epic <로드맵/에픽> --purpose 에픽` 을 부르고 실패해도 잇는다. 「돌아오면 agent 가 쓴 worktree 를 `## 자원` … 바꿔 적고」 문장 뒤: 그 경로로 `own … --purpose "agent <이름>"`(세션 칸은 리더의 세션 id — 설계 §5). 그 줄에 약속 문서 `<SD>/references/workspace-convention.md` 를 가리키는 말 한마디.
- Modify: `plugins/spec-distill/references/conducting-manual.md` — 손 지휘의 worktree 만들기 뒤 같은 own 한 줄.
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` — 「승낙 시 절차」 2단계(브랜치 rename) 뒤 새 단계: `python3 "${CLAUDE_PLUGIN_ROOT}"/scripts/workspace.py own --worktree . --purpose intent-sync`(단순 명령 하나 · 실패해도 seed 작성을 막지 않는다). 뒤 단계 번호를 하나씩 민다.
- Modify: `plugins/spec-distill/references/conductor-remote.md`
  - `## 자리` 첫 두 항목: 그 서버의 레포 자리는 `python3 "<SD>"/scripts/workspace.py repo-path <레포 이름> --origin <이 기계의 origin url> --on <서버>` 가 낸 값. rc 1(그 서버에 뿌리 기록 없음)이면 사용자에게 그 서버의 뿌리를 묻고 `workspace.py set-root <답> --on <서버>` 로 쓴 뒤 다시 부른다. rc 3 이면 띄우지 않고 알린다. 사용자가 이 대화에서 자리를 말했으면 그 값을 쓴다. 「앞서 띄운 자리」의 자원 줄 재사용 규칙은 그대로 두고, 「다시 묻지 않고 같은 경로로 간다」 문장과 「그 서버의 홈 기준으로 같은 경로」 문장을 지운다(AC16 · K8).
  - 걸음 2: 레포가 아니면(명령 실패) 받아 올지 사용자에게 한 번 묻고, 승낙하면 `hc exec --on <서버> --timeout <초> git clone <origin url> <레포 자리>` 뒤 걸음 2 를 다시 한다. 거절이면 띄우지 않는다(C4 · AC15). 「레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다」 를 이것으로 바꾼다.
  - 걸음 7: 이 기계에 그 브랜치 worktree 를 둔 직후 `own … --epic <로드맵/에픽> --purpose "원격 <서버> 짝"`.
  - 그 서버의 worktree 거두기에는 `disown` 을 두지 않는다(「계획에서 정한 것」).
- Modify: `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` — 고친 뒤 실패하는 글자 핀 가운데 사라진 글자를 문 것만 지운다(예상: `'그 서버의 홈 기준으로 같은 경로'` · `'다시 묻지 않고 같은 경로로 간다'` · `'레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다'`, 걸음 2 를 고쳤으면 `'없거나 명령이 실패하면 띄우지 않고 사용자에게 알린다'`). 새 핀은 더하지 않는다.

- [ ] **Step 1:** 네 문서를 고친다.
- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` → 실패 목록을 본다. 실패마다 「고친 글에서 그 글자가 사라졌는가」를 확인하고, 맞는 것만 핀을 지운다. 사라지지 않았는데 실패하면 글을 잘못 고친 것이니 글을 고친다.
- [ ] **Step 3:** 같은 시험 PASS · `bash shared/tests/test_copy_of_contract.sh` PASS(Task 5 Step 4) · `bash plugins/spec-distill/tests/test_ledger_wiring.sh` PASS(문서 안 펜스가 바뀌었으면).
- [ ] **Step 4:** 원격 갈래 손 확인(AC17): 가짜 `hc` 를 PATH 에 둔 셸에서 지시서의 새 명령 셋(`repo-path … --on` 키 있음 · 없음 → `set-root --on` · 레포 없음 → 질문 자리)을 그대로 돌려 rc 와 출력이 지시서의 갈래와 맞는지 본다. 결과를 PR 본문에 싣는다. (스크립트 쪽 시험은 Task 1–2 의 `--on` 시험이다.)
- [ ] **Step 5:** 이 기계 갈래 실측(AC17): 이 worktree 에서 `own --worktree . --purpose 실측` → `list --repo <레포> --json` 에 이 worktree 의 주인 칸이 `known` 으로 보이는지 → `disown --worktree .` 로 되돌린다. 결과를 PR 본문에 싣는다.
- [ ] **Step 6:** 커밋 `feat(spec-distill): 지휘자 · intent-sync 가 주인을 적고 원격 레포 자리를 뿌리 키로 정한다`.

### Task 9: 판 올림 · #393 · 미룸 — AC18 · AC20

기본 등급: 표준(standard).

**Files:** Modify `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/quality-gates/.claude-plugin/plugin.json` · 두 `CHANGELOG.md` · (조건부) 설계문서 `## 미룸`

- [ ] **Step 1:** `git show origin/main:<plugin.json>` 의 판을 그때 읽어 두 플러그인 다 minor 를 한 칸 올린다(2026-12-10 기준이면 spec-distill 12.12.0 → 12.13.0 · quality-gates 19.4.0 → 19.5.0). 합치기 전 기준 쪽 판을 `git diff` 로 직접 견준다.
- [ ] **Step 2:** 두 CHANGELOG 에 새 머리와 한두 줄(무엇이 생겼나 · 무엇을 부르나).
- [ ] **Step 3:** `bash shared/tests/test_changelog_integrity.sh` PASS.
- [ ] **Step 4:** `gh issue view 393 --json state` · 그 수리 PR 이 머지됐는지 본다. 머지 안 됐으면 설계문서 `## 미룸` 표에 한 줄 — `#393 정리가 worktree 를 지울 때 주인 키도 지우고 주인 기록을 읽기(§8) | #393 이 아직 머지되지 않음(2026-12-10) | #393` — 을 올리고 「지금은 없음」 문장을 지운다. 머지됐으면 멈추고 사용자에게 알린다(그 코드에 두 가지를 더하는 과제를 이 계획에 덧붙인다).
- [ ] **Step 5:** 커밋 `chore(release): spec-distill · quality-gates 판 올림` (미룸 줄이 있으면 `docs(spec): …` 로 따로).

### Task 10: 마지막 전체 리뷰 · 수용 기준 보고 · PR

등급: 최상(top) — 끝에서 끝 흐름을 보는 리뷰.

- [ ] **Step 1: 전체 리뷰** — 리뷰어에게 싣는 것:
  - 설계문서의 `## Acceptance Criteria` AC1–AC20(AC4a · AC7a 포함) 목록 전문. AC 마다 한 줄 `AC1: 구현됨 — <근거(파일:줄 · 시험 이름)>` 꼴로, 판정은 구현됨 · 미룸 · 빠짐 가운데 하나로 보고하게 한다.
  - 「설계문서 `## 있는 것 검토` 가 고른 것(`git worktree list --porcelain` · git config · `hc ls --json --all` · `gh`/`git clone` 그대로 들이기 · `conductor_ledger.py` `## 자원` 은 그대로 둠 · `roadmap_status.py --json` 은 방식만)을 실제로 썼는가, 같은 것을 다시 만들지 않았는가」 를 묻는다.
  - 끝에서 끝 흐름: qg 실행 한 번(만들기 → own → 지우기 → disown)과 지휘자 cleanup 이 남기는 키, `list` 의 orphan 칸이 그것을 보이는지. own/disown 의 rc 를 부르는 쪽이 어떻게 소비하는지.
  - 이 계획이 시험 코드를 미리 적었다는 사실(plan-mandated) — 그 시험들도 같은 눈으로 보라고.
- [ ] **Step 2:** 리뷰가 낸 AC 보고를 git 이 추적하지 않는 파일(`.claude/` 아래, 예: `.claude/spec-distill/ac-report-hc-workspace-convention.md`)에 적는다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋.
- [ ] **Step 3:** 머지 전 전체 스위트 대조 한 번(Global Constraints) — 그 전에 qg 를 돌린다.
- [ ] **Step 4:** `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.10.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md <보고 파일>` → 경고를 사용자에게 보인다.
- [ ] **Step 5:** PR(`main` 으로, 한국어 본문) — 원격 갈래 손 확인 · 이 기계 실측 · 목록 실측 시간 · 판 올림을 싣는다.

### Task 11: 이 Mac 이행 (머지 뒤 · 사용자 확인 뒤 · 손일) — AC19

이 과제는 PR 밖이다. 머지 뒤, 옛 clone 의 세션이 끝난 뒤 사용자에게 확인을 받고 한다(AC19 · 설계 §9).

- [ ] **Step 1:** 돌리는 자리를 정한다 — 옛 clone 도 새 clone 도 아닌 곳(사용자 터미널 또는 홈에서 연 세션). 4번을 마칠 때까지 `~/workspace/devbrew` 에서 세션을 열지 않는다.
- [ ] **Step 2:** `workspace.py set-root ~/workspace`.
- [ ] **Step 3:** `gh repo clone <owner>/devbrew "$(workspace.py repo-path devbrew)"`.
- [ ] **Step 4:** `workspace.py list --repo ~/Downloads/devbrew --json` 에서 모든 worktree 의 세션 칸이 `none_visible` 이고 두 원천이 `ok` 인지 본다(옛 clone 아래 어디든 — 「계획에서 정한 것」). 아니면 멈춘다.
- [ ] **Step 5:** `~/.claude/projects/<옛 경로 키>/memory/` 를 백업하고, 새 경로 키 폴더에 `memory/` 가 이미 있으면 멈춰 묻는다. 없으면 옮긴다.
- [ ] **Step 6:** 옛 clone 을 지울지 사용자에게 묻는다.
