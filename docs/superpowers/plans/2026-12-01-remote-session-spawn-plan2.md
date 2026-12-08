# 다른 서버에서 띄우기 (E3 계획 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 리더가 세션 담당자를 다른 서버에서 띄울 때의 자리 · 띄우기 전 확인 · 파일이 닿는 길 · 적기와 거두기를 따로 둔 지시서 하나에 싣고, 기계 상태가 `<서버>:<경로>` 꼴 줄을 다루는 지금 동작을 테스트로 못 박고, 의존 표가 herdr-core 의 판을 잰다.

**Architecture:** 코드 고침은 공유 스크립트 `shared/deps/check_deps.py` 의 재는 이름 하나뿐이다. 다른 서버 절차는 새 지시서 `references/conductor-remote.md` 에 싣는다. 담당자를 보내는 지시서의 `## 세션 담당자` 와 걸음 4 · 6 지시서에는 그 파일을 가리키는 줄만 둔다 — 서버가 붙지 않은 환경의 리더는 그 파일을 읽지 않는다. 기계 상태 스크립트(`conductor_ledger.py`)는 고치지 않는다. 대신 `<서버>:<경로>` 꼴 줄을 적고 · 빼고 · 읽고 · 정리하는 지금 동작을 테스트로 못 박는다.

**Tech Stack:** Python 3.9 표준 라이브러리 · `unittest` · bash 테스트(`shared/tests/assert.sh`) · 마크다운 지시서.

**Spec:** `docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md` — 이 계획은 §2(다른 서버에서 띄우기)와 AC10 – AC16 만 맡는다. §1 · AC1 – AC9 는 계획 1 이 끝냈다(PR #360).

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 아래다.
- 판: spec-distill 은 **그때의 기본 브랜치 판에서 minor** 로 올린다(설계 Metadata). `shared/deps/check_deps.py` 를 링크로 싣는 다른 플러그인 셋(quality-gates · plugin-audit · project-init)은 **그때의 기본 브랜치 판에서 patch** 로 올리고 CHANGELOG 에 한 줄을 적는다 — PyYAML 재기를 더할 때와 같은 꼴(「의존 측정(`check_deps.py measure`)이 … 판을 잰다 — 공유 파일 변경.」). 번호는 PR 을 만들 때 `origin/HEAD` 의 각 `plugin.json` 에서 잡는다 — 이 계획은 번호를 못 박지 않는다. 같은 판 문자열로 올린 다른 PR 과는 충돌 없이 합쳐질 수 있으니, 합치기 전에 기본 브랜치 쪽 판을 `git diff` 로 직접 견준다.
- 기계 상태의 형식(`scripts/conductor_state.py`)과 기계 상태 스크립트(`scripts/conductor_ledger.py`)는 고치지 않는다. 과제 2 의 테스트가 붉으면 고치지 말고 멈춰 리더에게 돌려보낸다(설계가 「지금도 그 글자를 없는 경로로 판정한다」 고 근거로 든 사실이 달라진 것이다).
- 고치지 않는 파일: `scripts/team_layout.py` · `scripts/start_bundle.py` · `scripts/team_status.py` · `scripts/conductor_state.py` · `scripts/leader_seat.py` · `skills/epic-conductor/SKILL.md` · `references/conducting.md`(걸음 표의 「함께 읽는 것」 칸은 바꾸지 않는다 — 가리키는 줄은 걸음 4 · 6 지시서의 `- 판단:` 아래 줄로 둔다).
- 다른 서버 지시서에 서버 안 권한과 git 에 없는 파일(데이터 · env · secret)을 다루는 문장을 넣지 않는다. 「풀어 둔다」 같은 문장도 넣지 않는다(설계 §3 · Anti-goals · 사용자 「풀어둘거라면 굳이 언급하지 말자 권한도」).
- 돌려 보지 못한 길을 돌려 본 것처럼 적지 않는다(Anti-goals). 「돌려 보지 않았다」 는 지시서 첫 줄 · README · CHANGELOG 에 적는다.
- 모델이 읽는 지시서에 설계의 근거 · 이력 · 「리더가 정함」 · 「설계 리뷰의 참고 지적」 · 「대가:」 · 「남는 것:」 같은 출처 글을 옮기지 않는다(Self-narrating artifact). 행동에 필요한 문장만 싣는다.
- 지시서에 레포 구조 경로(`.claude/worktrees` · `docs/superpowers` · `plugins/spec-distill` · `.superpowers`) · 브랜치 접두(`feature/` · `fix/`) · 기본 브랜치 이름 · 모델 이름을 글자로 쓰지 않는다(`tests/test_repo_literals.sh`). worktree 자리는 「worktree 홈」 · `ledger worktree-path` 로 말한다.
- 이 기계의 절대경로 · 기계 이름 · secret 을 추적 파일에 쓰지 않는다(설계 Constraints).
- 파이썬은 3.9 문법만 쓴다. `plugins/**/*.py` 에 `"python3"` 글자를 쓰지 않는다. 파일 읽기 · 쓰기에 `encoding` 을 적는다. `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.
- 테스트: `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 지금 동작을 못 박는 테스트(과제 2)는 처음부터 통과하므로 변이로 이빨을 본다. 없어야 한다는 단언마다 있어야 한다는 짝을 같은 테스트에 둔다. 새 셸 테스트 파일은 만들지 않는다(고치는 셸 테스트의 실행 비트 100755 는 그대로).
- 설계가 말하지 않은 붉은 테스트는 고치지 않고 멈춰 돌려보낸다. 깨지는 기존 테스트는 아래 「뒤집히는 것 · 없어지는 것」 표에 있는 것만 고친다.
- 과제 경계에서는 그 과제가 바꾼 파일과 그 파일을 읽는 락까지만 돌린다(과제마다 「돌릴 락」). **과제 구현 agent 에게 전체 스위트를 맡기지 않는다.** 전체 스위트는 구현이 끝난 뒤 머지 전 대조에서 한 번, 공유 잠금으로만 돈다:
  `python3 "<리더가 과제 글에 실은 플러그인 경로>"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-14-conductor-context-economy-brief/files/suite-lock --owner e3-plan2 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`
  플러그인 경로는 구현 때 깔린 가장 새 판의 경로로, 리더가 구현 과제 글에 싣는다. 이 줄과 잠금 경로를 과제 구현 · 리뷰 하위 agent 에게 보내는 글에 그대로 싣는다(못 잡으면 주인 · 잡은 시각을 보고).
- 하위 agent 를 띄울 때마다 역할에 맞는 모델을 이름으로 싣는다(superpowers:subagent-driven-development 「Model Selection」). 과제 1 – 3 · 5 는 정해진 고침이라 구현 · 과제 리뷰를 중간 등급(sonnet)으로, 과제 4(지시서 글 — 설계 §2 를 행동 문장으로 옮긴다)는 구현을 가장 능력 있는 등급(opus)으로, 마지막 전체 리뷰도 가장 능력 있는 등급(opus)으로 띄운다.
- 커밋은 pathspec 으로 한다(`git add -- <경로>` · `git commit -- <경로>`). `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git 금지. 숨김 폴더를 건너뛰지 않게 셸 grep 대신 `git grep` 을 쓴다. 변이로 이빨을 볼 때는 변이 전에 커밋하고 `git checkout HEAD -- <파일>` 로 되돌린 뒤 `git diff HEAD` 로 확인한다.
- 커밋 메시지: Conventional Commits, 설명은 한국어(예: `feat(spec-distill): 다른 서버에서 띄울 때의 지시서를 둔다`). 구현 커밋마다 트레일러 `Spec: docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md`.

## Review Focus

설계가 함의하지만 과제 테스트가 따로 짚지 않으면 사람을 물 다섯이다. 줄마다 그 테스트를 맡은 과제에 넣었다.

1. **`<서버>:<경로>` 의 경로 부분이 이 기계의 진짜 worktree 와 같은 글자다**(서버마다 같은 경로가 기본이라 흔하다). `cleanup` · `cleanup-check` 가 이 기계의 그 worktree 를 지우거나 「깨끗하다 — 지워도 된다」 로 내면 안 된다. → 과제 2 `test_cleanup_never_touches_this_machine_for_a_remote_row`.
2. **`cleanup-check` 를 `--roadmap` 과 함께 준다**(일회용 판정 갈래를 지난다). 원격 줄이 일회용으로 읽혀 확인 없이 지우는 길로 가면 안 된다. → 같은 테스트의 `--roadmap` 갈래.
3. **원격 줄이 있는 기계 상태에서 맞추기를 처음 돈다**(표지를 새로 잡아 주인 모를 worktree 구간이 돈다). 그 구간이 죽거나 원격 줄을 주인 모를 것으로 내면 안 된다. → 과제 2 `test_views_and_sync_read_remote_rows`.
4. **hc 는 있는데 판 글자를 뽑을 수 없는 출력을 낸다**(`hc dev` 같은 개발판). 행은 그대로 두고 못 뽑았다고 알려야 한다. → 과제 3 `measure: herdr-core 판을 못 뽑으면 행은 그대로`.
5. **hc 가 없는 기계에서 measure 를 돈다.** herdr-core 행만 그대로 두고 알리며, 다른 행은 같은 실행에서 잰다. 진입 확인은 hc 와 상관없이 돈다. → 과제 3 `measure: hc 가 없으면 herdr-core 행은 그대로` · `entry 는 herdr-core 를 부르지 않는다`.

---

## 다시 확인 (계획을 쓸 때 — 2026-12-01, 바탕 `d7fa66eb1` = `origin/main`)

설계가 근거로 든 자리를 지금 글자로 읽었다. 과제 1 이 구현 때 같은 것을 다시 본다.

| 자리 | 설계가 든 것 | 지금 | 판정 |
|---|---|---|---|
| `references/conductor-dispatch.md` `## 세션 담당자` | 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다」 문장이 있다 | 「어디서 일할지는 띄울 때 정한다」 문단 끝에 있다 | 같다 |
| `references/conducting-step-4.md` · `-6.md` | 돌아오기 · 머지 뒤 거두기 | 걸음 4 의 `- 판단:` 아래에 세션 담당자 줄들(`  - 세션 담당자 거두기:` 등)이 있다. 걸음 6 은 `ledger cleanup-check` 뒤 `ledger cleanup` 이다 | 같다 |
| `scripts/conductor_ledger.py` `c_cleanup_check` · `c_cleanup` | `<서버>:<경로>` 를 없는 경로로 판정한다 | `Path(a.path)` 가 상대경로로 풀려 `is_dir()` 가 거짓이다 → `cleanup-check` rc 2 「worktree 가 아니다」, `cleanup` 은 `Fail(2, "폴더가 없다")`. 일회용 판정(`disposable_kind`)도 맞지 않는다 | 같다 |
| `c_orphans` · `c_add` · `c_drop` | 형식 그대로 적고 뺀다 | `split_cells` 는 ` · ` 로만 가른다. `orphans` 는 자원 경로를 `resolve()` 하는데 예외가 없다 | 같다 |
| `control_plane.py` · `roadmap_status.py` | 기계 상태를 읽는다 | `machine_for` 가 모든 로드맵의 기계 상태를 읽고, 에픽 화면(`show <로드맵> <에픽>`)이 자원 · 살아 있는 agent 줄을 그대로 보인다 | 같다 |
| `shared/deps/check_deps.py` | 이름별 재기(`git` · `gh` · `claude-code` 와 같은 꼴) | `_measure_row` 의 이름별 분기 · `_run_version([...])` | 같다 |
| `dependencies.md` `## 권장 도구` | 「본 판은 hc 0.1.21(2026-11-22)이다」 · 「`check_deps.py` 가 판을 재지 않는다」 | 같은 글자 | 같다 |
| `scripts/state_path.py state-root <cwd> --ensure` | 상태 루트와 자기 `.gitignore` 를 만든다 | 있다. PR #366 이 지우는 것은 `interview-state` 와 `repo_defaults.py` 의 `interview_dir` 인자다 — 이 계획은 둘을 쓰지 않는다 | 같다 |
| `scripts/start_bundle.py` `sync_line` | 「맞추는 명령」 에 이 기계의 플러그인 스크립트 절대경로가 든다 | `Path(__file__).resolve().parent / "roadmap_write.py"` 를 싣는다 | 같다 |
| hc 판 | `hc --skill` 0.1.22 | `hc --version` → `hc 0.1.22` · `hc machine ls` → `{"machines":[]}` | 같다 |

**설계와 다른 것 둘(고칠 파일 목록에 더했다 — 설계의 `## Files to Modify` · `## 테스트할 자리` 도 같은 글자로 고쳤다, `54784b9c0`).**

- `tests/test_team_docs.py` 의 `SessionWorkerDocs.test_dependencies_text_section` 이 `## 권장 도구` 절의 「판을 재지 않는다」 · 「hc 0.1.21」 과 의존 표의 이름 일곱을 문다. 설계 `## Files to Modify` 에 없는 파일이다 → 「뒤집히는 것」 표에 올리고 과제 3 이 고친다.
- 설계가 테스트 파일로 든 `shared/tests/test_check_deps.py` 에는 재기(`measure`) 테스트가 PyYAML 하나뿐이다. 가짜 실행 파일로 판을 재는 테스트와 플러그인마다 행 이름을 무는 테스트는 `shared/tests/test_check_deps.sh` 에 있다 → AC15 의 테스트는 `test_check_deps.sh` 에 둔다.

**머지된 PR.** #355 · #357 · #359 · #360 · #364 모두 `origin/main` 에 들어 있다. 이 계획이 고치는 자리(`## 세션 담당자` 의 그 문장 · 걸음 4 · 6 의 `- 판단:` 아래 · 의존 표 · `check_deps.py` 의 재기 · 기계 상태의 자원 정리)는 그 PR 들로 바뀌지 않았다.

### hc 명령 글자 대조 (설계 `## Verification Plan` 계획 2 줄)

`hc --skill`(hc 0.1.22, 2026-12-01)의 `## Other machines and files` 절과 견줬다. 다른 서버 길은 이 기계에서 돌려 보지 못한다(등록된 서버가 없다).

| 설계가 쓴 명령 | `hc --skill` 의 글자 | 판정 · 지시서에 싣는 꼴 |
|---|---|---|
| `hc exec --on <서버> --cwd <레포 자리> git rev-parse --show-toplevel` | `hc exec --on vps --cwd /srv/app git diff` | 같다 |
| `hc exec` 의 시간 상한(기본 60초 · 많아야 600초) | 「`exec` ends the command … after 60 s by default (`--timeout S`, at most 600)」 | 같다 — 받아 오기 · worktree 만들기에 `--timeout <초>` 를 붙인다 |
| `hc file write --on <서버> <경로>` | `hc file write --on vps /srv/app/src/y.rs < content.txt` | **글은 표준 입력으로 준다** — 지시서는 `hc file write --on <서버> <경로> < <이 기계의 파일>` 로 싣는다 |
| `hc file read --on <서버> <경로>` | `hc file read --on vps /srv/app/src/x.rs --offset 200 --limit 100` · 「Piped output is JSON except `run`, `exec`, `read`, and `file read` (text)」 | 같다. 읽기 상한은 8 MB 다(`hc file read --help` 의 `--limit` 「default: all, up to 8 MB」). 출력을 제자리로 바로 돌리면(`> <이 기계의 같은 경로>`) 읽기가 돌기 전에 그 파일이 비워지거나 빈 파일로 생긴다 — 아직 없는 물음 · 멈춤 · 결과 파일이 「있다」 로 읽힌다. 지시서는 임시 파일로 받고(`> <임시 파일>`) 종료 코드가 0 일 때만 제자리로 옮기는 꼴로 싣는다. 이 기계에서 없는 파일을 읽으면(`--on` 없이) 종료 코드 3 · 표준 출력 0 바이트 · 표준 오류에 `"kind":"not_found"` JSON 이다. 그 서버에서(`--on`) 없는 파일을 읽었을 때 무엇을 내는지는 모른다 — 모르는 것에 더한다(지시서의 꼴은 어느 쪽이든 빈 파일을 제자리에 남기지 않는다) |
| `hc run --on <서버> --cwd <그 서버의 worktree>` | `hc run --on vps --cwd /srv/app cargo test # returns vps/t3; use that full address` | 같다 — 안내서의 예는 `vps/t3` 을 돌려준다. 다른 서버의 담당자 주소의 꼴은 설계 §2.5 가 모르는 것으로 든 것이라, 지시서는 꼴을 적지 않고 「띄운 명령이 낸 주소」 로 보내고 기다린다고 싣는다 |
| `hc machine ls` 의 이름 | `hc machine ls` lists configured machines | 같다 |
| 「`--cwd` 에 준 홈 기준 경로」 | 「Remote paths start at that machine's home unless you set `--cwd`」 | 같다 — 설계 §2.1 대로 절대경로는 확인 명령이 낸 값을 쓴다 |
| 그 서버의 담당자가 리더에게 보내는 주소 | `<t>` 는 「an ID (`t7`), a name (`review`), or `machine/t7`」 · 받은 글의 `reach="hc send t3 …"` | 꼴은 안내서에 있으나 그 서버에서 이 기계를 부르는 이름은 재지 못한다 — 지시서는 「그 서버에서 닿는 꼴(hc 안내서에서 읽는다)」 로 채운다고만 싣는다. 닿지 않는 것은 지시서 첫 줄의 「아래와 다르게 돌면 멈춰 사용자에게 알린다」 의 한 경우다 — 따로 멈출 조건을 세우지 않는다 |
| 그 서버의 플러그인 설치 경로와 판 | (hc 밖 — Claude Code) | 이 기계에서 `claude plugin list --json` 이 플러그인마다 `installPath` · `version` 을 낸다(2.1.332). 지시서는 이 꼴을 싣고 「처음 쓸 때 그 서버에서 확인한다」 를 붙인다 |

---

## 뒤집히는 것 · 없어지는 것 (깨지는 기존 테스트)

`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표다 — 계획 승인 때 함께 승인받는다. PR 본문에 이 표를 그대로 싣는다.

### 없어지는 것

없음.

### 뒤집히는 것(같은 자리 · 기대만 바뀐다)

| 테스트 | 지금 기대 | 바뀐 기대 | 과제 |
|---|---|---|---|
| `tests/test_team_docs.py` `SessionWorkerDocs.test_dependencies_text_section` | `## 권장 도구` 에 「판을 재지 않는다」 · 「hc 0.1.21」 이 있다 · 표 이름이 일곱(`python` … `claude-code`) | 그 두 글자가 **없다**(「herdr-core」 · 「하위 agent 길」 은 그대로 있다 — 양의 짝) · 표 이름에 `herdr-core` 가 더해져 여덟 | 3 |
| `shared/tests/test_check_deps.sh` §2 `expected_names spec-distill` | `python PyYAML git gh superpowers quality-gates claude-code` | 끝에 `herdr-core` | 3 |

---

### Task 1: 다시 확인 — 구현 때의 바탕에서도 그런가

**Files:** 읽기만 한다.

**Interfaces:**
- Consumes: 위 「다시 확인」 표
- Produces: 확인 결과 한 덩이(과제 2 에 들어가기 전에 보고에 적는다). 다르면 멈춘다.

- [ ] **Step 1: 바탕이 움직였는지 본다**

Run: `git fetch origin && git log --oneline -1 origin/main && git diff --stat HEAD origin/main -- plugins/spec-distill shared`
Expected: 계획을 쓸 때의 바탕은 `d7fa66eb1` 이다. 기본 브랜치가 앞서 있으면(예: 이 로드맵 E2 의 `feature/leader-clear-resume` 이 머지됐다) 이 브랜치에 기본 브랜치를 merge 하고(`git merge origin/main`) 아래 Step 2 를 그 위에서 본다. 합친 뒤 충돌이 나면 풀지 않고 멈춰 충돌한 파일 목록과 함께 리더에게 알린다.

- [ ] **Step 2: 근거 자리를 하나씩 본다**

Run (각각):
- `git grep -n '다른 서버에서 띄우는 자리는 이 절이 다루지 않는다' -- plugins/spec-distill/references` → `conductor-dispatch.md` 한 줄
- `git grep -n -E '^### (세션 꼬리|리더 쪽)$|^## 틀$' -- plugins/spec-distill/references/conductor-dispatch.md` → 세 머리가 이 차례로 있다
- `git grep -n -E '^- (판단|기계 상태):' -- plugins/spec-distill/references/conducting-step-4.md plugins/spec-distill/references/conducting-step-6.md` → 파일마다 하나씩
- `git grep -n -E 'def (c_cleanup_check|c_cleanup|c_orphans|disposable_kind|require_user_worktree)' -- plugins/spec-distill/scripts/conductor_ledger.py` → 다섯이 있고, `c_cleanup` 의 worktree 갈래에 `Fail(2, "폴더가 없다: %s"` 가 있다
- `git grep -n -E 'if name == "(git|gh|claude-code)"' -- shared/deps/check_deps.py` → 셋
- `git grep -n -E '본 판은 hc|판을 재지 않는다|판은 재지 않는다' -- plugins/spec-distill/dependencies.md plugins/spec-distill/README.md` → `dependencies.md` 한 줄(「판을 재지 않는다」)과 README 한 줄(「판은 재지 않는다」)
- `git grep -n 'roadmap_write.py' -- plugins/spec-distill/scripts/start_bundle.py` → `sync_line` 의 한 줄
- `hc --version` → `hc 0.1.x`. `hc --skill` 의 `## Other machines and files` 절의 명령 꼴이 위 대조 표와 같다

Expected: 위와 같다. 하나라도 다르면 과제 2 로 가지 말고 멈춰 「무엇이 · 어디서 · 설계의 어느 줄과 다른가」 를 리더에게 보고한다. hc 의 판이 0.1.22 가 아니고 명령 꼴이 달라졌으면 그 차이를 보고하고 과제 4 의 지시서는 새 꼴로 쓴다(설계의 글자와 다르면 멈춘다).

- [ ] **Step 3: 같은 파일을 고치는 열린 일을 다시 본다**

Run: `git diff --name-only origin/main...origin/feature/leader-clear-resume` · `git diff --name-only origin/main...origin/feature/team-layout-repairs` · `gh pr list --state open` 의 PR 마다 `gh pr view <n> --json files -q '.files[].path'`
Expected: 이 계획 끝 「이음매」 와 같다. 새 겹침은 보고에 더하고 일은 계속한다 — 누가 먼저 머지할지는 미리 맞추지 않는다(설계 「이음매 담당」).

커밋 없음.

---

### Task 2: 기계 상태의 `<서버>:<경로>` 줄 — 적기 · 빼기 · 읽기 · 정리 (AC10 · AC14)

**Files:**
- Test: `plugins/spec-distill/tests/test_conductor_ledger.py` — 새 클래스 `RemoteRows(Repo)` 를 `class LiveAgent` 뒤 · `class Audit` 앞에 둔다(`Resources` 를 물려받으면 그 클래스의 테스트가 한 번 더 돈다 — `add_wt = Resources.add_wt` 로 도우미만 빌린다)
- Test: `plugins/spec-distill/tests/test_conductor_sync.py` — 새 클래스 `RemoteRows(SyncRepo)` 를 `class OldLetters` 뒤 · `class Steps` 앞에 둔다
- 고치지 않음: `scripts/conductor_ledger.py` · `scripts/conductor_state.py`

**Interfaces:**
- Consumes: `conductor_ledger.py` 명령 `claim` · `add --section "자원" | "살아 있는 agent"` · `drop --where "<칸>=<값>"` · `resources` · `live-agent` · `cleanup-check [--roadmap] --path` · `cleanup --roadmap --session --path` · `release`, 모듈 함수 `L.load(root, roadmap) -> dict`
- Produces: 과제 4 의 지시서가 쓰는 명령 꼴 — 원격 자원 줄은 `ledger drop --roadmap <로드맵> --section "자원" --where "경로=<서버>:<경로>"` 로 뺀다(`cleanup` 은 그 줄에서 rc 2 로 끝나고 줄을 둔다)

- [ ] **Step 1: 적고 빼는 테스트를 쓴다** (`test_conductor_ledger.py`)

```python
class RemoteRows(Repo):   # E3 계획 2 AC10 · AC14 — 경로 칸이 `<서버>:<경로>` 인 줄(설계 §2.4)
    FAR = "srv1:/home/u/r/wt/a1"
    add_wt = Resources.add_wt

    def test_remote_rows_are_added_and_dropped(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                           "--cells", "worktree · %s · A1 · 계획 · t" % self.FAR)
        self.assertEqual(rc, 0, out)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                           "--cells", "plan-a1 · A1 · 계획 · %s · t" % self.FAR)
        self.assertEqual(rc, 0, out)
        m = L.load(self.w, RM)
        self.assertEqual([r["경로"] for r in m["자원"]], [self.FAR])
        self.assertEqual([r["worktree"] for r in m["살아 있는 agent"]], [self.FAR])
        self.assertIn(self.FAR, self.cli("resources", "--roadmap", RM)[1])
        self.assertEqual(self.cli("live-agent", "--roadmap", RM, "--epic", "A1", "--work", "계획")[0], 0)
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "자원",
                                  "--where", "경로=" + self.FAR)[0], 0)
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                  "--where", "이름=plan-a1")[0], 0)
        m = L.load(self.w, RM)
        self.assertEqual((m["자원"], m["살아 있는 agent"]), ([], []))
```

- [ ] **Step 2: 정리가 이 기계를 건드리지 않는 테스트를 쓴다** (같은 클래스 — Review Focus 1 · 2)

```python
    def test_cleanup_never_touches_this_machine_for_a_remote_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt-far", "feature/a1")   # 이 기계의 진짜 worktree — 원격 줄의 경로 부분과 같은 글자
        far = "srv1:%s" % p
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 계획 · t" % far)
        for extra in ((), ("--roadmap", RM)):
            rc, out = self.cli("cleanup-check", *extra, "--path", far)
            self.assertEqual(rc, 2, out)
            self.assertIn("worktree 가 아니다", out)
            self.assertNotIn("지워도 된다", out)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", far)
        self.assertEqual(rc, 2, out)
        self.assertTrue(p.is_dir())
        self.assertIn(str(p.resolve()), sh(self.w, "worktree", "list", "--porcelain"))
        self.assertEqual([r["경로"] for r in L.load(self.w, RM)["자원"]], [far])   # 줄은 drop 이 뺀다
        # 양성 대조 — 같은 worktree 를 이 기계의 경로로 주면 지운다(위 단언이 「아무것도 안 지우는 명령」 을 잰 것이 아니다)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 계획 · t" % p)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
```

- [ ] **Step 3: 화면과 맞추기가 읽는 테스트를 쓴다** (`test_conductor_sync.py` — Review Focus 3)

```python
class RemoteRows(SyncRepo):   # E3 계획 2 AC10 — 경로 칸이 `<서버>:<경로>` 인 줄이 있는 기계 상태
    FAR = "srv1:/home/u/r/wt/e1"

    def test_views_and_sync_read_remote_rows(self):
        cp0 = self.run_py(SCRIPTS / "control_plane.py", "show", RM, "E1")
        rs0 = self.run_py(SCRIPTS / "roadmap_status.py", RM)
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        for sec, cells, where in (("자원", "worktree · %s · E1 · 계획 · t" % self.FAR, "경로=" + self.FAR),
                                  ("살아 있는 agent", "plan-e1 · E1 · 계획 · %s · t" % self.FAR, "이름=plan-e1")):
            self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", sec, "--cells", cells)[0], 0)
            self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", sec, "--where", where)
        self.ledger("release", "--roadmap", RM, "--session", SID)   # 다음 맞추기가 표지를 새로 잡아 주인 모를 worktree 구간을 돈다
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("주인 모를 worktree — 없음", out.splitlines())
        self.assertNotIn("Traceback", out + err)
        m = self.machine()   # 맞추기를 지난 뒤에도 두 줄이 그대로 읽힌다 — roadmap_status 의 read_machine 과 같은 파서
        self.assertEqual([r["경로"] for r in m["자원"]], [self.FAR])
        self.assertEqual([r["worktree"] for r in m["살아 있는 agent"]], [self.FAR])
        rc, out, err = self.run_py(SCRIPTS / "control_plane.py", "show", RM, "E1")
        self.assertEqual(rc, cp0[0], out + err)
        self.assertIn(self.FAR, out)
        self.assertNotIn("Traceback", out + err)
        rc, out, err = self.run_py(SCRIPTS / "roadmap_status.py", RM)
        self.assertEqual(rc, rs0[0], out + err)
        self.assertNotIn("Traceback", out + err)
        for why in ("기계 상태를 읽지 못했다", "PR 캐시를 읽지 못했다"):   # 원격 줄이 든 기계 상태를 읽었다
            self.assertNotIn(why, out + err)
            self.assertNotIn(why, rs0[1] + rs0[2])
```

`roadmap_status.py` 는 기계 상태에서 PR 캐시만 보이고 자원 줄은 보이지 않는다 — 그래서 「다른 서버 줄을 읽었다」 의 양의 확인은 ① `control_plane.py show` 출력의 `assertIn(self.FAR, …)` ② 같은 파서(`conductor_state.load`)로 읽은 두 줄 ③ `roadmap_status.py` 의 읽기 실패 사유(`read_machine` · `pr_cache_of` 가 내는 글자)가 없다는 것, 셋이다. 실패 사유 글자가 그 스크립트에 지금도 있는지는 Step 4 전에 `git grep -n -e '기계 상태를 읽지 못했다' -e 'PR 캐시를 읽지 못했다' -- plugins/spec-distill/scripts/roadmap_status.py` 로 본다(둘 다 있어야 한다 — 없으면 이 단언이 공허하니 멈춰 보고한다).

- [ ] **Step 4: 돌린다**

Run: `cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_ledger.RemoteRows test_conductor_sync.RemoteRows -v`
Expected: PASS(지금 동작을 못 박는 테스트다 — 설계 AC14 「코드 고침이 없을 수 있다」). FAIL 이면 고치지 말고 멈춰 출력과 함께 보고한다.

- [ ] **Step 5: 커밋한 뒤 변이로 이빨을 본다**

```bash
git commit -m "test(spec-distill): 기계 상태의 다른 서버 줄을 적고 빼고 읽고 정리하는 지금 동작을 못 박는다" \
  -m "Spec: docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md" \
  -- plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_conductor_sync.py
```

변이 셋을 하나씩(매번 `git checkout HEAD -- plugins/spec-distill/scripts/conductor_ledger.py` 로 되돌리고 `git diff HEAD --stat` 이 비었는지 본다):
1. `c_cleanup` 첫머리에 `a.path = a.path.split(":", 1)[-1]` → `test_cleanup_never_touches_this_machine_for_a_remote_row` 가 FAIL(이 기계의 worktree 가 지워진다).
2. `c_cleanup_check` 첫머리에 같은 줄 → 같은 테스트가 FAIL(rc 0 「깨끗하다」).
3. `c_orphans` 의 `Path(r["경로"]).resolve()` 를 `Path(r["경로"]).resolve(strict=True)` 로 → `test_views_and_sync_read_remote_rows` 가 FAIL(주인 모를 worktree 구간이 이상).

Expected: 셋 다 FAIL, 되돌린 뒤 PASS. 결과를 보고에 적는다.

**돌릴 락:** `test_conductor_ledger.py` · `test_conductor_sync.py` 전체(`cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_ledger test_conductor_sync`).

---

### Task 3: 의존 표의 herdr-core 행 (AC15)

**Files:**
- Modify: `shared/deps/check_deps.py` — `_measure_row` 에 이름 하나
- Modify: `plugins/spec-distill/dependencies.md` — 표에 행 하나(맨 끝, `claude-code` 아래) · `## 권장 도구` 의 두 문장 빼기
- Modify: `plugins/spec-distill/README.md` — Prerequisites 의 herdr-core 줄의 「판은 재지 않는다(`dependencies.md` 의 `## 권장 도구`).」 (미룬 항목 `de57e4ee#r3.1`)
- Test: `shared/tests/test_check_deps.sh` · `plugins/spec-distill/tests/test_team_docs.py`

**Interfaces:**
- Consumes: `check_deps._run_version(argv) -> (triple | None, reason)`
- Produces: `_measure_row("herdr-core", plugin_root, superpowers_base, plugin)` → `_run_version(["hc", "--version"])`. 진입 확인(`entry --need …`)이 부르는 이름 목록은 바꾸지 않는다

- [ ] **Step 1: 재기 테스트를 쓴다** (`test_check_deps.sh` — 「판을 못 뽑는 출력」 블록 뒤, 「깨진 표」 블록 앞)

```bash
# herdr-core — hc --version 으로 잰다(E3 계획 2 AC15). 강도 기록 · 진입 확인은 이 행을 부르지 않는다.
printf '#!/bin/sh\necho "hc 0.1.22"\n' > "$TMP/bin/hc"; chmod +x "$TMP/bin/hc"
write_demo '| herdr-core |  |  | 기록 | 하위 agent 길로 돈다 |'
out="$(PATH="$TMP/bin:/usr/bin:/bin" "$PY" "$S" measure --plugin-root "$TMP/plugins/demo" --today 2026-10-22)"
assert_eq "$(row herdr-core)" "| herdr-core | 0.1.22 | 2026-10-22 | 기록 | 하위 agent 길로 돈다 |" "measure: herdr-core 는 hc --version 의 판"
printf '#!/bin/sh\necho "hc dev"\n' > "$TMP/bin/hc"
write_demo '| herdr-core |  |  | 기록 | 하위 agent 길로 돈다 |'
out="$(PATH="$TMP/bin:/usr/bin:/bin" "$PY" "$S" measure --plugin-root "$TMP/plugins/demo" --today 2026-10-22)"
assert_eq "$(row herdr-core)" "| herdr-core |  |  | 기록 | 하위 agent 길로 돈다 |" "measure: herdr-core 판을 못 뽑으면 행은 그대로"
assert_contains "$out" "herdr-core 못 쟀다" "measure: herdr-core 를 못 쟀다고 알린다"
rm -f "$TMP/bin/hc"
[ ! -e "$TMP/bin/hc" ] && ! PATH="$TMP/bin" command -v hc >/dev/null 2>&1 \
  && ok "전제: 가짜 바이너리 PATH 에 hc 가 없다" || no "전제: 가짜 바이너리 PATH 에 hc 가 있다"
write_demo '| herdr-core | 0.1.20 | 2000-01-01 | 기록 | 하위 agent 길로 돈다 |'
out="$(PATH="$TMP/bin" "$PY" "$S" measure --plugin-root "$TMP/plugins/demo" --today 2026-10-23)"; rc=$?
assert_eq "$rc" "0" "measure(hc 없음): rc 0"
assert_eq "$(row herdr-core)" "| herdr-core | 0.1.20 | 2000-01-01 | 기록 | 하위 agent 길로 돈다 |" "measure: hc 가 없으면 herdr-core 행은 그대로"
assert_contains "$out" "herdr-core 못 쟀다 — hc 가 없다" "measure: hc 없음을 알린다"
assert_eq "$(row python | cut -d'|' -f4 | tr -d ' ')" "2026-10-23" "measure(hc 없음): 다른 행은 같은 실행에서 잰다"
needs="$(cd "$ROOT" && git grep -h -- '--need ' -- 'plugins/*/skills/*/SKILL.md' || true)"
[ -n "$needs" ] && ok "전제: 진입 확인 줄을 읽었다" || no "전제: 진입 확인 줄이 0 — 아래 단언이 공허하다"
assert_eq "$(printf '%s\n' "$needs" | grep -c 'herdr-core' || true)" "0" "entry 는 herdr-core 를 부르지 않는다"
real="$(grep '^| herdr-core |' "$ROOT/plugins/spec-distill/dependencies.md" || true)"
assert_eq "$(printf '%s' "$real" | grep -c . || true)" "1" "spec-distill: dependencies.md 에 herdr-core 행이 하나"
assert_eq "$(printf '%s' "$real" | cut -d'|' -f5 | sed 's/^ *//; s/ *$//')" "기록" "spec-distill: herdr-core 행의 강도 칸은 기록"
assert_eq "$(printf '%s' "$real" | cut -d'|' -f6 | sed 's/^ *//; s/ *$//')" "하위 agent 길로 돈다" "spec-distill: herdr-core 행의 없을 때 칸"
```

(`cut -d'|'` 의 칸 번호 — 행이 `|` 로 시작하므로 이름이 2, 최소 판 3, 잰 날짜 4, 강도 5, 없을 때 6 이다. 위 `row python | cut -d'|' -f4` 와 같은 셈.)

그리고 §2 의 `expected_names` 에서 spec-distill 줄을 `python PyYAML git gh superpowers quality-gates claude-code herdr-core` 로 바꾼다(뒤집히는 것).

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash shared/tests/test_check_deps.sh`
Expected: FAIL — 「measure: herdr-core 는 hc --version 의 판」(지금은 「이 이름을 재는 방법이 없다」 로 행이 그대로) · 「spec-distill: dependencies.md 의 행 이름」 · 「spec-distill: dependencies.md 에 herdr-core 행이 하나」 와 그 칸 단언 둘.

- [ ] **Step 3: `_measure_row` 에 `herdr-core` → `_run_version(["hc", "--version"])` 를 `claude-code` 갈래 뒤에 더한다** (`shared/deps/check_deps.py`)

`FIXES` · `entry` 는 바꾸지 않는다.

- [ ] **Step 4: 의존 표와 README 를 고친다**

- `dependencies.md` 표 끝(`claude-code` 행 아래)에 `| herdr-core |  |  | 기록 | 하위 agent 길로 돈다 |` 를 더한 뒤 판 칸은 손으로 적지 않고 잰다: `cd plugins/spec-distill && PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_deps.py measure --plugin-root . --superpowers-base "<불러온 superpowers skill 의 기준 폴더>"` — 다른 행의 판 · 날짜도 함께 바뀐다(손으로 되돌리지 않는다). 첫 줄이 「못 잰 행 0개」 여야 한다. 아니면 그 이유를 보고한다.
- `## 권장 도구` 에서 「본 판은 hc 0.1.21(2026-11-22)이다.」 와 「이 절은 표가 아니고 `check_deps.py` 가 판을 재지 않는다.」 두 문장을 뺀다. 남는 글: 「herdr-core(`hc`) — 권장. 있으면 지휘자가 계획 · 구현 담당자를 따로 띄운 세션으로 돌린다. 없을 때는 하위 agent 길 그대로 돈다.」
- README Prerequisites 의 herdr-core 줄에서 「판은 재지 않는다(`dependencies.md` 의 `## 권장 도구`).」 를 「판은 의존 표의 herdr-core 행이 기록한다 — 진입에서 멈추거나 알리지 않는다.」 로 바꾼다. 같은 줄의 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 · 「`hc --skill`」 은 그대로 둔다(`test_team_docs.py` 가 문다).

- [ ] **Step 5: `test_team_docs.py` 를 뒤집는다**

`SessionWorkerDocs.test_dependencies_text_section`: 있어야 할 낱말을 `("herdr-core", "하위 agent 길")` 로 줄이고, `for word in ("판을 재지 않는다", "본 판은"): self.assertNotIn(word, sec, word)` 를 더하고, 이름 집합에 `"herdr-core"` 를 더한다.

- [ ] **Step 6: 돌려 통과를 본다**

Run: `bash shared/tests/test_check_deps.sh && bash shared/tests/test_entry_dep_needs.sh && (cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_team_docs) && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s shared/tests -p 'test_check_deps.py'`
Expected: 모두 PASS.

- [ ] **Step 7: 커밋**

```bash
git commit -m "feat(shared): 의존 표가 herdr-core 의 판을 hc --version 으로 잰다" \
  -m "Spec: docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md" \
  -- shared/deps/check_deps.py shared/tests/test_check_deps.sh plugins/spec-distill/dependencies.md \
     plugins/spec-distill/README.md plugins/spec-distill/tests/test_team_docs.py
```

변이 하나(커밋 뒤): `_measure_row` 의 새 갈래를 지운다 → Step 1 의 첫 단언이 FAIL, 되돌린 뒤 PASS.

**돌릴 락:** `shared/tests/test_check_deps.sh` · `shared/tests/test_check_deps.py` · `shared/tests/test_entry_dep_needs.sh` · `plugins/spec-distill/tests/test_team_docs.py` · `shared/tests/test_python_floor.sh` · `plugins/quality-gates/tests/test_utf8_explicit.py`.

---

### Task 4: 다른 서버 지시서와 가리키는 줄 (AC11 · AC12 · AC13)

**Files:**
- Create: `plugins/spec-distill/references/conductor-remote.md`
- Modify: `plugins/spec-distill/references/conductor-dispatch.md` — `## 세션 담당자` 의 한 문장 빼기 · `### 다른 서버에서 띄울 때` 머리와 한 줄 더하기(`### 리더 쪽` 절 끝 「풀어 두는 것」 문단 뒤 · `## 틀` 앞)
- Modify: `plugins/spec-distill/references/conducting-step-4.md` — `- 판단:` 아래 줄들 가운데 `  - 막힘 되풀이:` 뒤에 한 줄
- Modify: `plugins/spec-distill/references/conducting-step-6.md` — `- 판단:` 줄 바로 뒤에 한 줄
- Modify: `plugins/spec-distill/tests/test_repo_literals.sh` — `TARGETS` 에 `references/conductor-remote.md`
- Modify: `shared/tests/fixtures/ask-sites.tsv` — 지시 행 하나
- Test: `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` — 끝(`finish` 앞)에 블록 하나

**Interfaces:**
- Consumes: 과제 2 의 원격 자원 줄 빼기 꼴(`ledger drop … --where "경로=<서버>:<경로>"`) · 위 「hc 명령 글자 대조」 표의 꼴
- Produces: `references/conductor-remote.md` 의 절 머리 넷 — `## 자리` · `## 띄우기 전 확인과 멈춤` · `## 파일이 닿는 길` · `## 적기와 거두기`. 걸음 4 · 6 의 가리키는 줄이 이 머리를 이름으로 부른다

- [ ] **Step 1: 락을 쓴다** (`test_conductor_dispatch_reference.sh`, `finish` 앞)

```bash
# E3 계획 2 — 다른 서버에서 띄울 때(AC11 · AC12 · AC13). 절차는 따로 둔 지시서 하나에 있고 세션 담당자 절은 가리키기만 한다.
RF="$ROOT/plugins/spec-distill/references/conductor-remote.md"
[ -f "$RF" ] && ok "conductor-remote.md 가 있다" || no "conductor-remote.md 가 없다"
RTXT="$(cat "$RF" 2>/dev/null || true)"
assert_eq "$(sed -n 3p "$RF" 2>/dev/null)" '이 파일은 서버가 붙은 환경에서 돌려 보지 않았다 — 처음 쓸 때는 명령마다 결과를 보고, 아래와 다르게 돌면 멈춰 사용자에게 알린다.' "AC11: 셋째 줄(제목 다음 첫 글)이 「돌려 보지 않았다」"
for h in '## 자리' '## 띄우기 전 확인과 멈춤' '## 파일이 닿는 길' '## 적기와 거두기'; do
  assert_eq "$(printf '%s\n' "$RTXT" | grep -cxF -- "$h" || true)" "1" "AC11: 절 머리 「${h}」 가 하나"
done
for lit in '레포 자리만 그 서버의 것으로 바꾼 경로' '그 서버의 홈 기준으로 같은 경로' '다시 묻지 않고 같은 경로로 간다' \
           '리더가 경로를 따로 정하지 않는다' '그 서버에 깔린 spec-distill 플러그인 폴더의 절대경로' \
           'hc exec --on <서버> --cwd <레포 자리> git rev-parse --show-toplevel' \
           '없거나 명령이 실패하면 띄우지 않고 사용자에게 알린다' '레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다' \
           '`hc exec --on <서버> --cwd <레포 자리> --timeout <초> git fetch origin`' '기본 브랜치도 함께 받아 온다' \
           '끝 커밋이 리더가 올린 브랜치 끝과 같은지' '다르거나 확인하지 못하면 띄우지 않고 사용자에게 알린다' \
           'claude plugin list --json' '리더가 돌고 있는 플러그인 폴더(`<SD>`)의 `.claude-plugin/plugin.json`' \
           '찾지 못하거나 판이 다르면 띄우지 않고 사용자에게 알린다' 'state-root <레포 자리> --ensure' \
           '그때까지 그 서버에 남긴 것(받아 온 브랜치 · 만든 상태 루트 · 만든 worktree 의 경로)' \
           '그 서버의 자원 줄은 worktree 를 만든 직후에 적는다' '이 기계에도 그 브랜치의 worktree 를 둔다' \
           'hc file write --on <서버> <경로> < <이 기계의 파일>' 'hc run --on <서버> --cwd <그 서버의 worktree>' '띄운 명령이 낸 주소' \
           '다른 서버의 담당자는 시작 묶음 명령을 돌리지 않고' '시작 묶음이 0 이 아닌 종료 코드로 끝나면 띄우지 않는다' \
           '「맞추는 명령」 줄의 스크립트 경로는 그 서버의 플러그인 폴더로 바꿔 싣는다' \
           'hc file read --on <서버> <경로> > <임시 파일>' '종료 코드가 0 일 때만' \
           '리더에게 알리기 전에 커밋하지 않은 결과 · 막힘 파일을 커밋하고 브랜치를 origin 에 올린다' \
           '`## 실행 원장` 에 적지 않는다' '이어 가지 않고 사용자에게 알린다' '그 서버에서 닿는 꼴' 'git 브랜치로 나르지 않는다' \
           '자원 줄은 둘이다' '세션을 닫을 때는 세션과 표의 줄만 내린다' \
           'git status --porcelain --untracked-files=all --ignored' \
           'ledger drop --roadmap <로드맵> --section "자원" --where "경로=<서버>:<경로>"' \
           '강제로 지우지 않는다' '리더가 쓴 그 경로들뿐'; do
  assert_eq "$(printf '%s\n' "$RTXT" | grep -cF -- "$lit" || true)" "1" "AC11: 다른 서버 지시서에 「${lit}」 가 한 번"
done
for lit in '올리지 못하면' '`<서버>:<경로>`' 'worktree 를 만들기 전에' '--timeout <초>' '알림에 기대지 않고' '머지 뒤(걸음 6)'; do
  [ "$(printf '%s\n' "$RTXT" | grep -cF -- "$lit" || true)" -ge 1 ] && ok "AC11: 「${lit}」 가 있다" || no "AC11: 「${lit}」 가 없다"
done
# AC11: 사용자 말 파일을 읽어 오는 때 — 한 항목(한 줄) 안에 파일 · 때 · 명령이 함께 있다
both="$(printf '%s\n' "$RTXT" | grep -F '사용자 말 파일' | grep -F '돌아올 때마다' | grep -cF 'hc file read' || true)"
[ "$both" -ge 1 ] && ok "AC11: 사용자 말 파일 · 돌아올 때마다 · hc file read 가 한 줄에" || no "AC11: 사용자 말 파일을 읽어 오는 때가 한 줄에 없다"
# 담당자 주소의 꼴은 모르는 것이다 — 꼴을 적지 않는다(양의 짝은 위 「띄운 명령이 낸 주소」)
for w in '<서버>/<번호>' '<기계>/<번호>'; do
  assert_eq "$(printf '%s\n' "$RTXT" | grep -cF -- "$w" || true)" "0" "다른 서버 지시서에 주소 꼴 「${w}」 가 없다"
done
# AC12 · 설계 §3 — 권한과 git 밖 파일 문장 · 「풀어 둔다」 문장이 없다. 양의 짝은 위 첫 줄 단언과 「리더가 경로를 따로 정하지 않는다」.
for w in '권한' 'secret' '데이터' '환경 변수' '환경변수' '풀어 두' '풀어둔'; do
  assert_eq "$(printf '%s\n' "$RTXT" | grep -ciF -- "$w" || true)" "0" "AC12: 다른 서버 지시서에 「${w}」 가 없다"
done
assert_eq "$(printf '%s\n' "$RTXT" | grep -ciwE -- '\.?env' || true)" "0" "AC12: 다른 서버 지시서에 낱말 env 가 없다(다른 낱말 속 env 는 세지 않는다)"
SES="$(sec '## 세션 담당자')"
assert_eq "$(printf '%s\n' "$SES" | grep -cxF '### 다른 서버에서 띄울 때' || true)" "1" "AC11: 세션 담당자 절에 「### 다른 서버에서 띄울 때」 가 하나"
once '## 세션 담당자' '다른 서버에서 띄울 때만 `<SD>/references/conductor-remote.md` 를 읽고 따른다.'
assert_eq "$(grep -cF '다른 서버에서 띄우는 자리는 이 절이 다루지 않는다' "$F" || true)" "0" "AC11: 옛 문장 「이 절이 다루지 않는다」 가 없다"
once '## 세션 담당자' '**어디서 일할지는 띄울 때 정한다.**'   # 양의 짝 — 그 문단은 남는다
for n in 4 6; do
  g="$ROOT/plugins/spec-distill/references/conducting-step-$n.md"
  line="$(grep -F -- '  - 다른 서버의 담당자: ' "$g" || true)"
  assert_eq "$(printf '%s' "$line" | grep -c . || true)" "1" "AC13: 걸음 ${n} 에 다른 서버의 담당자 줄이 하나"
  assert_contains "$line" '`<SD>/references/conductor-remote.md`' "AC13: 걸음 ${n} 의 그 줄이 다른 서버 지시서를 가리킨다"
  assert_contains "$line" '`## 적기와 거두기`' "AC13: 걸음 ${n} 의 그 줄이 세션을 닫거나 거둘 때의 절에 닿는다"
done
assert_contains "$(grep -F -- '  - 다른 서버의 담당자: ' "$ROOT/plugins/spec-distill/references/conducting-step-4.md" || true)" \
  '`## 파일이 닿는 길`' "AC13: 걸음 4 의 그 줄이 돌아올 때 가져오는 절에 닿는다"
```

(`sec` · `once` · `F` 는 이 파일 머리에 이미 있다. E2 브랜치가 같은 파일의 `## 무엇으로 돌리나` 락에 줄을 더한다 — 이 블록은 파일 끝에 두어 겹치지 않는다.)

이 블록의 단언 글자는 Step 3 의 지시서 글과 한 글자씩 맞아야 한다 — 「한 번」 단언(`grep -cF … = 1`)은 같은 글자가 두 번 나오면 붉으니 지시서에서 그 글자를 한 자리에만 쓴다. 금지 낱말은 지시서 글 전체(첫 줄 · 꼬리 펜스 포함)에 걸린다 — §2.1 의 「리더가 경로를 따로 정하지 않는다」 와 §2.2 의 「어느 쪽으로 갈지는 사용자가 정한다」 는 금지 낱말과 부딪히지 않는다(「정하지 않는다」 를 금지 낱말에 두지 않는 까닭).

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`
Expected: FAIL — 「conductor-remote.md 가 없다」 와 그 뒤 단언들 · 「옛 문장 … 가 없다」.

- [ ] **Step 3: `references/conductor-remote.md` 를 쓴다**

꼴: 첫 줄 `# 지휘 — 다른 서버에서 띄울 때`, 빈 줄, 셋째 줄은 위 락의 「돌려 보지 않았다」 문장 글자 그대로(설계 §2.5 의 인용 줄). 그다음 한 문단: 「`conductor-dispatch.md` 의 `## 세션 담당자` 를 그대로 따르고 이 파일은 다른 서버(`hc machine ls` 의 이름 — 아래 `<서버>`)에서 띄울 때 달라지는 것만 적는다. `<SD>` 는 이 기계의 spec-distill 플러그인 폴더다.」

절 넷의 내용은 설계 §2.1 – §2.4 의 문장을 행동 문장으로 옮긴다. 옮길 때 정할 것:
- 설계의 근거 · 출처 괄호(「리더가 정함」 · 「설계 리뷰의 참고 지적」 · 「대가:」 · 「남는 것:」 · 「사용자 「…」」 · 「(받은 넘김)」)는 싣지 않는다. 문장의 동작은 하나도 빼지 않는다.
- `## 자리` — §2.1 의 다섯 줄(「규칙이 하나라 리더가 경로를 따로 정하지 않는다」 도 그대로). 이 기계의 worktree 경로는 `python3 "<SD>"/scripts/conductor_ledger.py worktree-path --name <이름>` 이 낸 값이고, 그 경로에서 레포 자리만 바꾼다고 적는다. 자원 줄이 없고 사용자가 이 대화에서 자리를 말하지 않았으면 「다시 묻지 않고 같은 경로로 간다」 — 거기에 레포가 없으면 다음 절의 확인에서 멈춘다.
- `## 띄우기 전 확인과 멈춤` — §2.2 의 차례 그대로: 에픽 브랜치를 origin 에 올린다 → 레포 확인(`hc exec … git rev-parse --show-toplevel`) → 「없거나 명령이 실패하면 띄우지 않고 사용자에게 알린다」(레포를 받아 오지 않고 이 기계에서 대신 띄우지도 않는다 — 어느 쪽으로 갈지는 사용자가 정한다) → origin 을 받아 온다(`hc exec --on <서버> --cwd <레포 자리> --timeout <초> git fetch origin` — 브랜치를 이름으로 좁히지 않는다. 「기본 브랜치도 함께 받아 온다」 — 관문 설정과 규칙은 방금 받아 온 그 서버의 `origin/HEAD` 에서 읽힌다) → **worktree 를 만들기 전에** 읽기만 하는 확인 둘: ① 받아 온 그 브랜치의 끝 커밋이 리더가 올린 브랜치 끝과 같은지 — 「다르거나 확인하지 못하면 띄우지 않고 사용자에게 알린다」 ② 그 서버의 플러그인 폴더와 판을 이 기계의 판과 견준다. 이 기계의 판은 「리더가 돌고 있는 플러그인 폴더(`<SD>`)의 `.claude-plugin/plugin.json`」 의 version 이다 — 과제 글과 꼬리를 만드는 판이다(이 기계에 깔린 다른 판이 아니다). 그 서버의 것은 `hc exec --on <서버> claude plugin list --json` 의 spec-distill 항목의 `installPath` · `version` 으로 읽는다 — 이 꼴은 이 기계에서 쟀고, 처음 쓸 때 그 서버에서 그 `version` 이 `installPath` 안 `.claude-plugin/plugin.json` 의 version 과 같은지 확인한다(`hc file read --on <서버> <installPath>/.claude-plugin/plugin.json`). 찾지 못하거나 판이 다르면 띄우지 않고 사용자에게 알린다 → 상태 루트(`hc exec --on <서버> python3 "<그 서버의 SD>"/scripts/state_path.py state-root <레포 자리> --ensure`) → worktree 를 만든다(`--timeout <초>`) → 「그 서버의 자원 줄은 worktree 를 만든 직후에 적는다」. 멈출 때는 「그때까지 그 서버에 남긴 것(받아 온 브랜치 · 만든 상태 루트 · 만든 worktree 의 경로)」 가운데 그때까지 생긴 것을 함께 알린다 — 상태 루트는 worktree 보다 먼저 만든다. 이 기계에도 그 브랜치의 worktree 를 둔다 — 리더가 기록을 쓰는 자리이고, 담당자가 도는 동안 쓰지 않으며, 돌아오면 origin 에서 받아 ff 로 맞춘 뒤 쓰고 올린다.
- `## 파일이 닿는 길` — §2.3 의 일곱 줄과 끝 문장(「과제 글 · 물음 · 사용자 말을 git 브랜치로 나르지 않는다 — 공개 원격에 사용자 말과 물음이 올라간다.」 — 행동의 이유라 남긴다). 새 형식(team)은 리더가 이 기계의 worktree 에서 시작 묶음을 돌려 낸 글을 파일로 그 서버에 쓰고, 보내는 글의 team 형식 틀 첫 줄(시작 묶음 명령) 대신 「<그 서버의 묶음 파일> 을 시작 묶음의 출력으로 읽는다 — 시작 묶음 명령을 돌리지 않는다.」 를 싣는다. 묶음 글의 「「맞추는 명령」 줄의 스크립트 경로는 그 서버의 플러그인 폴더로 바꿔 싣는다」(묶음의 승인 · 규칙 내용과 커밋 값은 그대로). 「시작 묶음이 0 이 아닌 종료 코드로 끝나면 띄우지 않는다」. 받을 때 worktree 밖 파일(옛 형식 결과 · 물음 · 멈춤 · 사용자 말 파일)은 알림에 기대지 않고 지금 규칙의 때마다(돌아올 때마다 · 세션을 닫기 전 · 머지 전에 다시 보이기 앞) 가져온다 — 「사용자 말 파일」 · 「돌아올 때마다」 · `hc file read` 가 한 항목(한 줄)에 든다. 가져오는 꼴은 `hc file read --on <서버> <경로> > <임시 파일>` 이 「종료 코드가 0 일 때만」 그 임시 파일을 이 기계의 같은 폴더 · 같은 이름으로 옮기는 것이다 — 제자리로 바로 돌리면 아직 없는 파일이 빈 파일로 생겨 「있다」 로 읽힌다. 임시 파일은 과제 글의 임시 폴더(이 기계의 것)에 둔다. worktree 안 파일은 브랜치로 온다 — 꼬리에 더하는 줄(아래)을 싣고, 리더는 돌아올 때마다 origin 에서 그 브랜치를 받아 온다. 올리지 못하면 담당자는 그 사실과 명령이 낸 글을 worktree 밖 파일(옛 형식은 결과 파일의 막힘 절 · team 형식은 멈춤 파일)에 쓰고 「막힘 — <경로>」 를 보낸다. 실행 원장은 기계 상태 `## 실행 원장` 에 적지 않는다(필요하면 `hc file read` 로 읽는다). 파일로 보내는 답과 고칠 글도 `hc file write` 로 쓴다. 이어 가기 전에 그 서버의 worktree 를 origin 에서 받아 ff 로 맞추고, 맞추지 못하면 이어 가지 않고 사용자에게 알린다(미룬 항목 `0b618227#r3.1` 의 문장). 꼬리의 리더 주소는 그 서버에서 닿는 꼴로 채운다(hc 안내서에서 읽는다). 담당자에게는 「띄운 명령이 낸 주소」(`hc run --on` 이 돌려준 주소)로 보내고 기다린다 — 주소의 꼴(`<…>/<번호>` 같은 것)은 적지 않는다(설계 §2.5 의 모르는 것). 알림이 닿지 않는 것을 따로 멈출 조건으로 세우지 않는다 — 첫 줄의 「아래와 다르게 돌면 멈춰 사용자에게 알린다」 가 덮는다.
- `### 꼬리에 더하는 줄` 을 `## 파일이 닿는 길` 아래에 두고 그 한 줄을 펜스(`text`)로 싣는다: `리더에게 알리기 전에 커밋하지 않은 결과 · 막힘 파일을 커밋하고 브랜치를 origin 에 올린다. 올리지 못하면 그 사실과 그 명령이 낸 글을 <막힘을 적을 worktree 밖 파일> 에 쓰고 「막힘 — <경로>」 를 보낸다.` — 세션 꼬리 펜스(`conductor-dispatch.md`)는 바꾸지 않는다(E1 설계와 글자 그대로를 무는 락이 있다).
- `## 적기와 거두기` — §2.4 의 세 줄. 자원 줄은 둘이다(이 기계의 worktree 줄 · 경로 칸 `<서버>:<경로>` 인 그 서버 줄 — 이 기계의 줄이 없으면 맞추기가 그 worktree 를 주인 모를 것으로 낸다). `## 살아 있는 agent` 의 worktree 칸도 `<서버>:<경로>`. 「세션을 닫을 때는 세션과 표의 줄만 내린다」. 머지 뒤(걸음 6) 그 서버의 worktree 와 그 서버에 쓴 파일을 거두기 전에 그 서버에서 이 기계의 `ledger cleanup-check` 와 같은 것을 본다(미룬 항목 `18f0ac89#r3.1`): `hc exec --on <서버> --cwd <그 서버의 worktree> git status --porcelain --untracked-files=all --ignored` 로 남은 것(바뀐 파일 · 추적 안 된 파일 전부 · git 이 무시하는 파일 — 실행 방식 작업 폴더가 여기 든다)을 보고(이 기계의 `dirty_lines` 는 무시되는 파일 가운데 실행 방식 작업 폴더만 본다. 그 폴더의 자리는 레포 전용 값이라 지시서에 글자로 쓸 수 없고(`test_repo_literals.sh`) 그 자리를 내는 명령도 없어, 무시되는 파일 전부를 본다 — 더 넓게 보고 보인 뒤 묻는 쪽이라 이 기계의 확인이 잡는 것을 놓치지 않는다), 강제로 지우지 않는다 — 남은 것이 있으면 보이고 묻는다(권하는 쪽이 있으면 첫 자리로 옮기고 라벨 끝에 「(권장)」을 단다). 지우는 것은 리더가 쓴 그 경로들뿐이다. 지운 뒤 그 줄은 `ledger drop --roadmap <로드맵> --section "자원" --where "경로=<서버>:<경로>"` 로 뺀다 — `ledger cleanup` · `cleanup-check` 는 그 꼴 경로를 없는 폴더로 판정해 줄을 둔 채 끝나고 이 기계의 파일을 지우지 않는다. 계획 세션과 구현 세션이 같은 worktree 를 이어 쓴다.

- [ ] **Step 4: 가리키는 줄과 락 대상 · 질문 자리를 고친다**

- `conductor-dispatch.md` — `**어디서 일할지는 띄울 때 정한다.**` 문단 끝의 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다.」 를 뺀다. `### 리더 쪽` 절 끝(「풀어 두는 것」 문단 뒤) · `## 틀` 앞에 머리 `### 다른 서버에서 띄울 때` 와 한 줄 「다른 서버에서 띄울 때만 `<SD>/references/conductor-remote.md` 를 읽고 따른다.」 를 둔다.
- `conducting-step-4.md` — `  - 막힘 되풀이:` 줄 뒤에 `  - 다른 서버의 담당자: 담당자가 다른 서버에서 돌면 `<SD>/references/conductor-remote.md` 를 따른다 — 돌아올 때마다 위 거두기 앞에 그 파일의 `## 파일이 닿는 길` 대로 그 서버의 파일과 브랜치를 먼저 가져오고, 세션을 닫을 때는 `## 적기와 거두기` 대로 한다.`
- `conducting-step-6.md` — `- 판단:` 줄 바로 뒤에 `  - 다른 서버의 담당자: 머지된 에픽의 담당자가 다른 서버에서 돌았으면 그 서버의 worktree 와 파일은 `<SD>/references/conductor-remote.md` 의 `## 적기와 거두기` 대로 거둔다.`
  (두 줄 모두 `- 읽을 것:` 줄은 바꾸지 않는다 — 그 줄은 `conducting.md` 걸음 표와 같아야 한다.)
- `test_repo_literals.sh` 의 `TARGETS` 에서 `references/conductor-dispatch.md` 뒤에 ` references/conductor-remote.md` 를 더한다.
- `shared/tests/fixtures/ask-sites.tsv` 의 `conducting-step-6.md` 행들 뒤에 행 하나(탭 구분 네 칸 — 덮는 수 · 설명 수 칸은 같은 파일의 걸음 6 `지시` 행처럼 비운다): `plugins/spec-distill/references/conductor-remote.md` · `지시` · `<그 문장의 앵커 — 파일에서 한 번 나오는 글자, 예: 「강제로 지우지 않는다」 를 품은 문장 머리>` · `<다음 문장의 머리>`. E2(PR #367)도 이 파일에 `conductor-dispatch.md` 행 하나를 더한다 — 자리가 달라 겹치지 않는다.

- [ ] **Step 5: 돌려 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`
Expected: PASS.

- [ ] **Step 6: 커밋한 뒤 변이로 이빨을 본다**

```bash
git add -- plugins/spec-distill/references/conductor-remote.md
git commit -m "feat(spec-distill): 다른 서버에서 띄울 때의 지시서를 따로 두고 세션 담당자 절 · 걸음 4 · 6 이 가리킨다" \
  -m "Spec: docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md" \
  -- plugins/spec-distill/references/conductor-remote.md plugins/spec-distill/references/conductor-dispatch.md \
     plugins/spec-distill/references/conducting-step-4.md plugins/spec-distill/references/conducting-step-6.md \
     plugins/spec-distill/tests/test_conductor_dispatch_reference.sh plugins/spec-distill/tests/test_repo_literals.sh \
     shared/tests/fixtures/ask-sites.tsv
```

변이 넷을 하나씩(매번 `git checkout HEAD -- <파일>` · `git diff HEAD --stat` 이 빈지 확인):
1. `conductor-remote.md` 에 「서버 안 권한은 사용자가 맡는다.」 한 줄을 더한다 → 「AC12: … 「권한」 가 없다」 FAIL.
2. 「이어 가지 않고 사용자에게 알린다」 문장을 지운다 → 그 단언 FAIL.
3. 셋째 줄 「돌려 보지 않았다」 를 넷째 줄로 민다(앞에 빈 줄) → 첫 줄 단언 FAIL.
4. `conducting-step-6.md` 의 새 줄을 지운다 → 「AC13: 걸음 6 …」 FAIL.
5. 받아 오기 명령을 `… git fetch origin <브랜치>` 로 좁힌다 → 「`hc exec … git fetch origin`」 단언 FAIL.
6. 가져오기를 `hc file read --on <서버> <경로> > <이 기계의 같은 경로>` 로 되돌린다(임시 파일 · 「종료 코드가 0 일 때만」 을 지운다) → 그 두 단언 FAIL.
7. `conducting-step-4.md` 의 새 줄에서 「세션을 닫을 때는 `## 적기와 거두기` 대로 한다」 를 지운다 → 「AC13: 걸음 4 의 그 줄이 세션을 닫거나 거둘 때의 절에 닿는다」 FAIL.
8. 지시서에 「`.env` 는 옮기지 않는다.」 한 줄을 더한다 → 「AC12: … 낱말 env 가 없다」 FAIL. 같은 자리에 「environment」 만 더하면 PASS(다른 낱말에 걸리지 않는다 — 음성 대조).

Expected: 1 – 7 과 8 의 앞쪽은 FAIL, 8 의 음성 대조는 PASS, 되돌린 뒤 PASS.

**돌릴 락:** 바꾼 파일 이름으로 테스트 안에서 찾은 것 — `git grep -l -e 'conductor-dispatch' -e 'conducting-step-[46]' -e 'conductor-remote' -- 'plugins/*/tests/*' 'shared/tests/*'` 의 파일 전부와, `references/*.md` 를 글롭으로 읽는 코퍼스 락: `shared/tests/test_ask_recommendation.sh` · `shared/tests/test_skill_reference_pointers.sh` · `shared/tests/test_conducting_lock_targets.sh` · `shared/tests/test_window_phrases.sh` · `shared/tests/test_no_new_duplication.sh` · `plugins/spec-distill/tests/test_no_wall_clock.sh` · `plugins/spec-distill/tests/test_conducting_interview_stage.sh` · `plugins/spec-distill/tests/test_repo_literals.sh` · `plugins/spec-distill/tests/test_conducting_loop.sh`(걸음 지시서의 꼴 · 「지시서 둘에 같은 문장」 겹침 락). 셸 테스트는 `bash <파일>`, 파이썬은 `cd <폴더> && python3 -m unittest <모듈>`.

---

### Task 5: README · CHANGELOG · 판 (AC16)

**Files:**
- Modify: `plugins/spec-distill/README.md` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json`
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md` · `plugins/plugin-audit/.claude-plugin/plugin.json` · `plugins/plugin-audit/CHANGELOG.md` · `plugins/project-init/.claude-plugin/plugin.json` · `plugins/project-init/CHANGELOG.md`

**Interfaces:**
- Consumes: 과제 3 의 herdr-core 행 · 과제 4 의 `references/conductor-remote.md`
- Produces: 없음(사람이 읽는 글과 판)

- [ ] **Step 1: README 를 고친다** (spec-distill)

- `references/` 목록의 `references/conductor-dispatch.md` 줄 뒤에: 「`references/conductor-remote.md` — 세션 담당자를 다른 서버(`hc machine ls` 의 이름)에서 띄울 때만 읽는 지시서(자리 · 띄우기 전 확인과 멈춤 · 파일이 닿는 길 · 적기와 거두기). 서버가 붙은 환경에서 돌려 보지 않았다 — 처음 쓰는 리더는 명령마다 결과를 보고 다르게 돌면 멈춰 알린다.」
- 「세션 담당자 —」 줄 끝에: 「다른 서버에서 띄울 때는 `references/conductor-remote.md` 를 따른다.」
- Prerequisites 의 herdr-core 줄은 과제 3 이 고쳤다 — 이 과제는 건드리지 않는다.
- 사람이 읽는 글의 새 문장은 테스트로 물지 않는다(설계 「테스트할 자리」 끝).

- [ ] **Step 2: CHANGELOG 와 판 (spec-distill — minor)**

`origin/HEAD` 의 `plugins/spec-distill/.claude-plugin/plugin.json` 판에서 minor 를 올린 번호 `<V>` 로 `plugin.json` 을 고치고 CHANGELOG 맨 위에 `## [<V>] — <머지하는 날>` 을 둔다:
- `### Added` — 다른 서버에서 띄울 때의 지시서 `references/conductor-remote.md` 와 그것을 가리키는 줄(`conductor-dispatch.md` 의 `### 다른 서버에서 띄울 때` · 걸음 4 · 6). 「서버가 붙은 환경에서 돌려 보지 않았다 — 처음 쓸 때 명령마다 결과를 보고 다르게 돌면 멈춘다.」 를 같은 항목에 적는다. 의존 표의 `herdr-core` 행(강도 기록 — `check_deps.py measure` 가 `hc --version` 으로 잰다. 진입 확인은 이 행을 부르지 않는다).
- `### Changed` — README 와 의존 표 `## 권장 도구` 에서 「판은 재지 않는다」 를 뺐다. 기계 상태 줄의 경로 칸에 `<서버>:<경로>` 를 적는다(형식은 그대로).

- [ ] **Step 3: 다른 플러그인 셋 (patch)**

quality-gates · plugin-audit · project-init 마다 `origin/HEAD` 의 판에서 patch 를 올리고 CHANGELOG 맨 위에 `## [<V>] — <머지하는 날>` · `### Changed` · 「의존 측정(`check_deps.py measure`)이 herdr-core 판(`hc --version`)을 잰다 — 공유 파일 변경.」 한 줄. 열린 PR #365(quality-gates) · #366(spec-distill)이 먼저 머지되면 그 판 위에서 다시 잡는다.

- [ ] **Step 4: 돌린다**

Run: `bash shared/tests/test_changelog_integrity.sh && (cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_team_docs) && bash shared/tests/test_check_deps.sh`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git commit -m "chore(spec-distill): 다른 서버 길을 README · CHANGELOG 에 적고 판을 올린다" \
  -m "Spec: docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md" \
  -- plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json \
     plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md \
     plugins/plugin-audit/.claude-plugin/plugin.json plugins/plugin-audit/CHANGELOG.md \
     plugins/project-init/.claude-plugin/plugin.json plugins/project-init/CHANGELOG.md
```

**돌릴 락:** `shared/tests/test_changelog_integrity.sh` · `plugins/spec-distill/tests/test_team_docs.py` · `git grep -l -e 'README.md' -e 'CHANGELOG' -- 'plugins/spec-distill/tests/*' 'shared/tests/*'` 가운데 spec-distill README · CHANGELOG 를 읽는 것.

---

## AC 가르기 (이 계획 몫)

| AC | 과제 | 테스트 |
|---|---|---|
| AC10 | 2 | `test_conductor_ledger.RemoteRows.test_remote_rows_are_added_and_dropped` · `test_conductor_sync.RemoteRows.test_views_and_sync_read_remote_rows` |
| AC11 | 4 | `test_conductor_dispatch_reference.sh` 의 「AC11:」 단언 |
| AC12 | 4 | 같은 파일의 「AC12:」 단언 |
| AC13 | 4 | 같은 파일의 「AC13:」 단언 |
| AC14 | 2 | `test_conductor_ledger.RemoteRows.test_cleanup_never_touches_this_machine_for_a_remote_row` |
| AC15 | 3 | `shared/tests/test_check_deps.sh` 의 herdr-core 블록 · `test_team_docs.SessionWorkerDocs` |
| AC16 | 5 · 3 | 사람이 읽는 글 — 테스트로 물지 않는다. `test_changelog_integrity.sh` 가 판과 CHANGELOG 머리를 본다 |

## 마지막 전체 리뷰 (고른 실행 방식의 끝)

- 리뷰어는 쓰기 도구가 없는 하위 agent(가장 능력 있는 등급 — opus)다. 리뷰어에게 보내는 글에 설계 `## Acceptance Criteria` 의 계획 2 몫 AC10 – AC16 원문을 싣는다. 리뷰는 AC 마다 한 줄씩 `AC10: 구현됨 — <근거>` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고한다. 그 보고를 git 이 추적하지 않는 파일(`ledger resource-dir --kind report` 가 낸 자리)에 적는다.
- 리뷰는 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 묻는다 — hc 의 파일 · 명령을 스크립트로 감싸지 않았는가, 서버 자리를 기계 상태의 새 절이 아니라 자원 줄로 기록하는가, 시작 묶음을 새로 짓지 않고 `start_bundle.py` 의 출력을 나르는가, `check_deps.py` 에 이름 하나만 더했는가, 다른 서버의 경로를 내는 명령을 스크립트에 더하지 않았는가(Rejected Alternatives).
- 리뷰에 끝에서 끝 흐름을 따로 묻는다: 리더가 지시서만 보고 ① 자리를 정하고 ② 확인 · 멈춤 차례대로 띄우고 ③ 파일을 보내고 받고 ④ 물음으로 멈춘 담당자를 이어 가고 ⑤ 머지 뒤 거둘 수 있는가 — 빠진 명령 · 순서가 뒤바뀐 곳 · 설계 §2 에 있는데 지시서에 없는 동작. 그리고 지시서에 근거 · 이력 글(Self-narrating artifact) · 권한과 git 밖 파일 문장 · 「풀어 둔다」 문장이 없는가.
- 계획이 쓴 테스트 코드(과제 2 · 3 · 4 의 코드 블록 — plan-mandated)를 따로 본다: 단언이 공허하지 않은가, 변이 결과가 보고에 있는가.
- 리뷰어에게 보내는 글에 전체 스위트 잠금 줄(Global Constraints)을 싣는다. 리뷰어는 전체 스위트를 돌리지 않는다.
- 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- PR 을 만들기 전에 `python3 "<리더가 과제 글에 실은 플러그인 경로>"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md <보고 파일> --acs "AC10,AC11,AC12,AC13,AC14,AC15,AC16"` 를 돌려 경고를 사용자에게 보인다.
- PR 본문에는 「뒤집히는 것 · 없어지는 것」 표(승인받은 그대로)와 「hc 명령 글자 대조」 표를 싣는다. 사람에게 쓰는 글 규칙(번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 · 첫 줄에 상태 · 끝에 할 일)을 지킨다.

## 이음매(같은 파일을 고치는 열린 일 — 계획을 쓸 때 본 것)

- 이 로드맵 E2 `origin/feature/leader-clear-resume`(PR #367, 2026-12-01 에 본 끝 `20f280b9d` — 이 계획의 구현보다 먼저 머지될 공산이 크다). **같은 줄을 고친다:** `tests/test_repo_literals.sh` 의 한 줄짜리 `TARGETS=` — E2 는 끝에 `scripts/conductor_note.py` 를 더하고 과제 4 는 `references/conductor-dispatch.md` 뒤에 `references/conductor-remote.md` 를 더한다. 뒤에 머지하는 쪽이 두 이름을 모두 둔 한 줄로 합친다. **같은 파일 · 다른 자리:** `shared/tests/fixtures/ask-sites.tsv`(E2 는 `conductor-dispatch.md` 행 · 과제 4 는 `conductor-remote.md` 행) · 걸음 4(E2 는 `- 판단:` 줄 안 문장 · 과제 4 는 `  - 막힘 되풀이:` 뒤 새 줄) · 걸음 6(E2 는 `- 기본값:` 줄 끝 문장 · 과제 4 는 `- 판단:` 뒤 새 줄 — 사이에 `- 판단:` 줄이 있다). 그 밖에 E2 가 고치는 것: `references/conductor-dispatch.md`(`## 무엇으로 돌리나` 에 「hc 가 있는데 세션으로 보내지 못할 때」 문단) · `conducting-step-4.md`(`- 판단:` 줄 안에 한 문장) · `conducting-step-6.md`(`- 기본값:` 줄 안) · `scripts/conductor_ledger.py`(`session_or_fail`) · `README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json`(11.1.0) · `tests/test_conductor_dispatch_reference.sh`(`## 무엇으로 돌리나` 락) · `tests/test_conductor_ledger.py`(`SessionDefault` 근처) · `tests/test_conductor_sync.py`(`SyncRepo` · `Repeat` · `Stops` · `PrCacheFacts` · `Steps` · `Workers` 근처). 이 계획의 자리는 그 브랜치의 어느 바탕에서도 넣을 수 있게 골랐다 — dispatch 는 `## 세션 담당자` 의 한 문장과 `### 리더 쪽` 뒤, 걸음 4 · 6 은 `- 판단:` 아래 새 줄(그 브랜치가 고친 줄과 붙어 있지 않다), 테스트는 파일 끝 · `LiveAgent` 뒤 · `OldLetters` 뒤.
- 이 로드맵 E4 `origin/feature/team-layout-repairs`(구현 중): `README.md` · `tests/test_team_docs.py`(`TeamFilesDoc` · `CarriedRulings` — 이 계획이 고치는 `SessionWorkerDocs` 와 다른 자리).
- 열린 PR: #365 `plugins/quality-gates/.claude-plugin/plugin.json` · `CHANGELOG.md` · #366 `plugins/spec-distill/.claude-plugin/plugin.json` · `CHANGELOG.md`(옛 이름 둘 — `state_path.py interview-state` · `repo_defaults.py` 의 `interview_dir` 인자 — 을 지운다. 이 계획은 그 이름을 쓰지 않는다). #362 · #363 은 이 계획의 파일과 겹치지 않는다.
- 누가 먼저 머지할지는 미리 맞추지 않는다 — 뒤에 머지하는 쪽이 기본 브랜치를 합친다(설계 「이음매 담당」). 판은 합칠 때 그때의 기본 브랜치 판에서 다시 잡는다.

## 계획으로 미룬 항목(설계 `### Deferred to plan`)의 처분

계획 1 에 닿던 둘(`ad547a77#r2.1` · `8774039e#r2.1`)은 계획 1 이 받았다. 나머지 열셋:

| 항목 | 처분 |
|---|---|
| `7ea2945c#r1.1` 서버 자리를 기계 상태 새 절 대신 자원 줄로 | 본문(§2.1 · Rejected Alternatives)이 반영했다. 과제 2 가 자원 줄 `<서버>:<경로>` 를 적고 빼는 동작을 못 박고, 과제 4 가 §2.1 대로 싣는다. 「줄이 없으면 다시 묻는다」 는 뒤 라운드(`16d44000`)에서 「다시 묻지 않고 같은 경로로 간다」 로 바뀐 본문을 따른다 |
| `fad6a72d#r1.1` 같은 레포인지 | 본문 §2.2(끝 커밋 견주기)가 반영했다 → 과제 4 · 락 「끝 커밋이 리더가 올린 브랜치 끝과 같은지」 |
| `4af06bae#r1.1` 원격 실행 원장 | 본문 §2.3 이 「기계 상태에 적지 않는다 · 맞추기는 읽지 않는다」 로 정했다 → 과제 4 · 락. 원장 사본을 가져와 감시하는 길은 받지 않는다(설계 결정) |
| `a63aa54a#r1.1` 새 형식의 시작 묶음 | 사용자가 ②(리더가 돌려 나른다)를 골랐다 → 과제 4 · 락 「다른 서버의 담당자는 시작 묶음 명령을 돌리지 않고」 |
| `16d44000#r2.1` 자원 줄이 없을 때 | 본문 §2.1 이 반영했다 → 과제 4 · 락 「다시 묻지 않고 같은 경로로 간다」 |
| `231dc6ca#r2.1` 확인을 worktree 앞으로 · 남긴 것 알림 | 본문 §2.2 가 반영했다 → 과제 4 · 락 「worktree 를 만들기 전에」 · 「그때까지 그 서버에 남긴 것」 |
| `f410a4a4#r2.1` 묶음 글의 스크립트 경로 | 본문 §2.3 이 반영했다 → 과제 4 · 락 「「맞추는 명령」」. 「다른 예로 경로 검증」 은 받지 않는다 — 바꾸기는 리더의 손 규칙이고 이 레포의 테스트는 hc 를 부르지 않는다(설계 「테스트할 자리」). 과제 1 이 `sync_line` 이 이 기계의 절대경로를 싣는다는 사실을 다시 본다 |
| `a86f8ade#r2.1` 있는 것 검토 표의 칸 | 본문이 반영했다(칸 다섯) — 계획 일 없음 |
| `0f113a02#r3.1` 다른 서버 절차를 따로 둔 지시서에 | **받는다** — 과제 4 가 `references/conductor-remote.md` 에 싣고 세션 담당자 절에는 머리와 한 줄만 둔다. 설계 §2.5 · AC11 의 글자(「`## 세션 담당자` 에 `### 다른 서버에서 띄울 때` 를 두고 §2.1 – §2.4 를 싣는다」)와 달라졌다 — 사용자가 「따로 둔 파일에 싣는다」 를 골랐고 설계 §2.5 · AC11 – AC13 의 글자를 그쪽으로 고쳤다(`54784b9c0`) |
| `18f0ac89#r3.1` 그 서버의 작업 폴더를 지우기 전 확인 | **받는다** — 과제 4 `## 적기와 거두기` 에 「강제로 지우지 않는다 · 남은 것은 보이고 묻는다 · 지우는 것은 리더가 쓴 그 경로들뿐」. 걸음 6 의 이 기계 쪽 규칙과 같은 확인이고 질문 자리 하나가 새로 생겨 `ask-sites.tsv` 에 행을 더한다 — 계획이 정한 것이라 물음 1 에 알렸고 계획과 함께 승인받았다 |
| `de57e4ee#r3.1` README 의 「판은 재지 않는다」 | **받는다** — 과제 3 Step 4 |
| `0b618227#r3.1` 이어 가기 전 맞추기를 AC11 목록에 | 지시서 문장은 §2.3 에 이미 있어 과제 4 가 싣고 락으로 문다(「이어 가지 않고 사용자에게 알린다」). AC11 목록에 그 글자를 더했다(`54784b9c0`) |
| `124a1857#r3.1` 고르지 않은 길의 낡은 조건 문장 | 설계 Rejected Alternatives 의 글자를 고쳤다(`54784b9c0`). 지시서에는 그 조건을 싣지 않는다 |
