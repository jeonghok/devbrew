# 헛실패 테스트 고치기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 컴퓨터가 바쁘거나 git 이 배경에서 객체를 묶을 때 멀쩡한 코드를 두고 실패하는 테스트를 고친다(#533 · #529).

**Architecture:** 상태줄의 내용을 보는 확인은 제한을 300초로 늘린 도우미로 부르고, 걸린 시간을 보는 확인은 지금처럼 3초 제한으로 부른다. 객체 파일을 치우는 테스트 레포는 그 레포의 설정에서 자동 묶기를 끈다. 고쳐졌는지는 실패 상황을 일부러 만들어 고치기 전과 뒤를 견준다.

**Tech Stack:** bash 3.2 · Python 3.9 표준 라이브러리 · git 2.54

**Spec:** `docs/superpowers/specs/2026-12-26-false-failing-tests-design.md`

## Global Constraints

- 제품 코드(`plugins/*/scripts` 등)를 고치지 않는다. 바뀌는 것은 `plugins/*/tests` · `shared/tests` · `docs` 아래뿐이다. `STATUSLINE_BUDGET = 3.0` 은 그대로다.
- 판을 올리지 않고 `CHANGELOG.md` 도 고치지 않는다(설치본이 바뀌지 않는다).
- 3초 제한을 바꾸는 설정을 새로 넣지 않는다. 걸린 시간을 재는 확인을 느슨하게 하지 않는다.
- 새 테스트 파일을 두지 않는다. 실패 상황을 만드는 도구는 커밋하지 않는다.
- bash 3.2 로 돈다. 변수 바로 뒤에 한글이 오면 `${v}` 로 쓴다.
- 전체 테스트는 구현한 뒤 머지 전에 한 번만 돈다. 리더의 대조가 그 한 번이다 — 과제 안에서는 과제가 적은 테스트만 돌린다. 꼭 돌려야 하면 과제 글의 `suite_lock.py run` 줄로만 돌린다.
- 테스트의 `TMPDIR` 은 git 레포 밖이어야 한다. `test_control_plane.sh` 의 「레포 밖」 확인이 레포 안 임시 폴더에서는 틀어진다.
- 글과 커밋 메시지는 쉬운 한국어로 쓴다. 커밋 끝에는 하니스가 알려 준 `Co-Authored-By` 줄을 붙인다. 커밋할 때 경로를 적는다(`git commit -- <경로>`, 새 파일은 먼저 `git add <경로>`).

## Review Focus

- 도우미가 실패했는데 부른 쪽이 종료 코드와 출력을 버린다 — 테스트가 끝에서 실패해야 한다(Task 3 의 기록 파일, Task 4 의 끝 확인).
- `STATUSLINE_BUDGET` 의 이름이 바뀐다 — 3초로 조용히 돌지 않고 실패해야 한다(Task 3 의 `h-renamed`).
- 상태줄을 부르는 동안 1분이 지난다 — 「받은 지 0분」 이 그대로여야 한다(Task 4, Task 6 의 벽시계 확인).
- 파이프를 막힌 채 여는 회귀가 난다 — 도우미가 끝없이 기다리지 않고 바깥 상한에서 실패해야 한다(Task 4 의 `slfifo`, Task 6 의 막힘 확인).
- 시간을 보는 확인까지 도우미로 바뀐다 — 3초 제한이 듣는지 아무도 보지 않게 된다(Task 4 의 남은 직접 호출 세기).

## 설계의 `Deferred to plan` 다섯 건

| # | 담은 자리 |
|---|---|
| 3e1bd49e#r1.2 | 설계 §3 의 선택을 따른다: 시간 확인에서 「시간 초과」 를 실패로 치지 않는다. 대신 Task 6 Step 5 에서, 평소 상태에서 파이프 셋의 시간 쪽 부르기가 「시간 초과」 가 아닌 정상 줄로 끝나는지 손으로 한 번 보고 적는다. 느린 git 은 시간 쪽 부르기에도 끼운다 — AC2 의 네 확인이 그 전제로 적혀 있다 |
| fccf272b#r1.1 | Task 4 의 표와 Step 7. AC4 를 이렇게 읽고 확인한다: 시간과 시간 초과 동작을 보는 부르기와 그 변이는 제품의 3초 제한으로, §3 표에서 나눈 내용 확인은 도우미로 |
| 0b618227#r1.1 | Task 2 의 `probe.py`, Task 6 Step 3. 치울 객체가 고치기 전에는 묶였고 고친 뒤에는 낱개로 남았는지 테스트마다 적는다 |
| 9ddc06b3#r2.1 | Task 4 Step 7 이 직접 부르는 채로 둘 자리를 멈춘 git · 취소 신호까지 센다. `test_default_branch.sh` 의 느린 git 은 Task 3 Step 5 가 그대로 두라고 적었다 |
| 79a40acb#r2.1 | Task 6 Step 4. 벽시계 200초 확인의 방법과 통과 기준 |

## 미리 넣어 본 결과

이 계획의 편집을 버릴 사본에 모두 넣고 돌렸다(2026-12-26, 컴퓨터가 바쁜 때). 구현한 뒤의 값이 이와 다르면 까닭을 찾는다.

| 확인 | 고치기 전 | 넣은 뒤 |
|---|---|---|
| 평소 상태 `test_control_plane` · `test_workspace_invariance` · `test_default_branch` · `test_status_split_brief` | — | 226 · 90 · 43 · 17개 모두 통과 |
| 느린 git `test_control_plane`(다섯으로 나눔) | 62가지 확인이 실패 | AC2 의 네 확인만 실패 |
| 느린 git `test_workspace_invariance` · `test_default_branch` | 3 · 2개 실패 | 0 · 0 |
| 늘 묶이는 git `test_team_write` · `test_team_tasks` · `test_team_review_entry` · `test_compute` | 13 · 1 · 2 · 3개 실패, 객체는 모두 묶음 | 모두 0, 객체는 모두 낱개 |
| 벽시계 200초 앞 `test_control_plane` · `test_default_branch` | 25 · 1개 실패 | 0 · 0 |

평소 상태에서 `test_reclaim.py` 와, `team_repo.sh` 를 쓰는 나머지 13개도 모두 통과했다. 레포 규칙 검사(Task 6 Step 6)도 통과했다. 넷씩 동시에 돌려 `test_reclaim.py` 가 14분, `test_job_results.sh` 가 13분, `test_team_status.sh` 가 8분 걸렸다.

## File Structure

| 파일 | 맡는 일 |
|---|---|
| `plugins/spec-distill/tests/fixtures/statusline_long.py`(새로) | 300초 제한으로 상태줄을 한 번 내고, 실패를 종료 코드와 기록 파일로 알린다 |
| `plugins/spec-distill/tests/test_control_plane.sh` | 도우미의 실패 알림 확인 · 내용은 도우미로 · 시간은 직접 · 끝에서 기록 확인 |
| `plugins/spec-distill/tests/test_workspace_invariance.sh` · `test_default_branch.sh` · `test_status_split_brief_without_roadmap.sh` | 내용을 보는 자리만 도우미로 |
| `plugins/spec-distill/tests/test_team_write.sh` · `fixtures/team_repo.sh` · `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` · `shared/tests/test_reclaim.py` | 레포를 만들 때 자동 묶기를 끈다 |

아래에서 `$WORK` 는 구현하는 사람이 레포 밖에 만드는 임시 폴더다(세션의 scratchpad 아래). `$SD` 는 `plugins/spec-distill/tests` 다.

---

### Task 1: 다시 확인

**Files:** 없음(읽기만 한다)

- [ ] **Step 1:** 설계가 근거로 든 자리가 지금도 그런지 본다. 아래와 다르면 멈추고 보고한다.

```bash
grep -c '^STATUSLINE_BUDGET = 3.0$' plugins/spec-distill/scripts/control_plane.py        # 1
grep -c 'max(0, int((time.time() - stamp) // 60))' plugins/spec-distill/scripts/control_plane.py   # 1 — 미래 시각은 0분
grep -c 'control_plane.py" statusline' $SD/test_control_plane.sh                          # 25
grep -c 'g fetch -q origin' $SD/test_control_plane.sh                                     # 3
grep -c 'control_plane.py" statusline' $SD/test_workspace_invariance.sh $SD/test_default_branch.sh   # 2 · 2
grep -c 'run cp_line python3 "$CP" statusline' $SD/test_status_split_brief_without_roadmap.sh        # 1
grep -c '^fresh src$' $SD/test_team_write.sh                                              # 1
grep -c 'git init -q -b main "$W"' $SD/fixtures/team_repo.sh                               # 1
grep -rl 'team_repo.sh' $SD --include='test_*.sh' | wc -l                                 # 15
```

- [ ] **Step 2:** `git diff --stat $(git merge-base HEAD origin/main) origin/main` 에 File Structure 의 파일이 없는지 본다. 있으면 멈추고 보고한다. 기본 브랜치를 합치지는 않는다(리더가 구현 뒤에 한다).

### Task 2: 실패 상황을 만드는 도구와 고치기 전의 값

**Files:** 레포에는 아무것도 더하지 않는다. 모두 `$WORK` 아래다.

**Interfaces:**
- Produces: `$WORK/before`(고치기 전 사본) · `$WORK/tools/{slowpy/python3,slowgit/git,pack/git,pack/seeds,probe.py,one.sh}` · `$WORK/evidence.md`(잰 값을 적는 곳. PR 본문의 재료다). `one.sh <사본> <plain|slow|pack> <테스트 경로> [<k>/<n>]` 는 끝에 `<사본> <상황> <테스트> rc=… 실패=… · <마지막 줄>` 한 줄을 낸다.

- [ ] **Step 1: 사본** — `git archive HEAD | tar -x -C $WORK/before`. 사본은 git 레포 안에 두지 않는다.

- [ ] **Step 2: 느린 git** — `slowgit/git` 은 `/bin/sleep 0.6` 뒤 `exec /usr/bin/git "$@"`. `slowpy/python3` 은 PATH 맨 앞에 두는 대역으로, 상태줄을 부를 때만 `slowgit` 을 PATH 에 끼운다. 끼우는 자리는 진짜 git 이 처음 나오는 폴더 바로 앞이다. 그래야 테스트가 앞에 둔 멈춘 git 을 가리지 않고, 좁힌 PATH(git 링크만 있는 폴더)에서도 듣는다. 두 파일에 실행 비트를 준다.

```sh
#!/bin/sh
case "$*" in
  *statusline_long.py*|*control_plane.py*statusline*)
    slow=1
    if [ -n "$SLOW_PART" ]; then   # <k>/<n> — 부른 차례를 n 으로 나눈 나머지가 k 인 호출만 늦춘다
      echo x >> "$SLOW_COUNT"; c=$(/usr/bin/wc -l < "$SLOW_COUNT")
      [ $((c % ${SLOW_PART#*/})) -eq "${SLOW_PART%/*}" ] || slow=
    fi
    new=; seen=; [ -n "$slow" ] || seen=1; IFS=:
    for d in $PATH; do
      if [ -z "$seen" ] && [ "$d/git" -ef /usr/bin/git ]; then new="$new:<WORK 의 절대 경로>/tools/slowgit"; seen=1; fi
      new="$new:$d"
    done
    unset IFS; PATH="${new#:}"; export PATH ;;
esac
exec /usr/bin/python3 "$@"
```

`SLOW_PART` 는 `test_control_plane.sh` 를 다섯으로 나눠 동시에 돌리려는 것이다. `0/5` 부터 `4/5` 까지 돌리면 모든 상태줄 호출이 한 번씩 느린 git 을 만난다. 다섯 실행의 실패를 합친 것이 그 테스트의 실패다.

- [ ] **Step 3: 늘 묶이는 git** — `pack/seeds` 에는 `git hash-object` 값이 `17` 로 시작하는 한 줄짜리 글을 600개 넣는다(`sha1("blob <길이>\0" + 글)` 을 세면 몇 초면 찾는다). `pack/git`(bash)은 하위 명령이 `commit` 일 때만 다음을 하고, 나머지는 `/usr/bin/git` 에 그대로 넘긴다. 하위 명령은 `-C <폴더>` · `-c <값>` 을 건너뛰고 찾는다.
  1. `rev-parse --path-format=absolute --git-common-dir` 의 폴더에 둔 번호 파일을 읽어, 아직 심지 않은 seed 셋을 `hash-object -w --stdin` 으로 심고 번호를 3 올린다.
  2. `/usr/bin/git -c maintenance.autoDetach=false <받은 인자 그대로>` 를 부른다. `git maintenance run` 을 직접 부르지 않는다(설정으로 꺼도 묶인다).

- [ ] **Step 4: 묶였는지 보는 줄** — `probe.py <사본>` 은 사본의 테스트에서 객체를 치우는 줄 바로 앞에, `PROBE_LOG` 가 있으면 그 객체가 `낱개` · `묶음` · `없음` 가운데 무엇인지 적는 줄을 끼운다. 낱개는 `.git/objects/<앞 두 글자>/<나머지>` 파일이 있는 것, 묶음은 그 파일은 없고 `git cat-file -e` 가 되는 것이다. 자리는 다섯이다.

| 테스트 | 바로 뒤에 오는 줄 | 객체 |
|---|---|---|
| `test_team_write.sh` | `mv "$broken_obj" ` · `mv "$miss_obj" ` | `$broken_oid` · `$miss_oid`(레포 `$SRC`) |
| `test_team_tasks.sh` | `if [ -f "$GONE_OBJ" ]` | `$GONE`(레포 `$W`) |
| `test_team_review_entry.sh` | `[ -f "$BLOB_FILE" ] && rm` | `$BLOB`(레포 `$W`) |
| `test_compute_test_scope_candidates.sh` | `rm -f "$R/.git/objects/${oid:0:2}/${oid:2}"` | `$oid`(레포 `$R`) |

- [ ] **Step 5: 돌리는 스크립트** — `one.sh` 는 사본 폴더에서 테스트 하나를 돌린다. 실행마다 제 `TMPDIR`(레포 밖)과 `SLOW_COUNT` · `PROBE_LOG` 를 준다. `slow` 는 `slowpy` 를, `pack` 은 `pack` 을 PATH 앞에 둔다. `.py` 는 `python3 -m unittest <경로>`, `.sh` 는 `bash <경로>` 로 돌린다. 실패 수는 `^  ✗ ` 와 `^(FAIL|ERROR):` 줄로 센다.

- [ ] **Step 6: 고치기 전의 값** — `probe.py` 를 사본에 넣고 아래를 `xargs -P 4` 로 동시에 돌린다(배경으로. 하나가 4–9분, 모두 합쳐 15분 안팎이다). 결과 줄과 실패한 이름, `PROBE_LOG` 를 `evidence.md` 에 적는다.

```
before slow $SD/test_control_plane.sh 0/5 … 4/5
before slow $SD/test_default_branch.sh · test_workspace_invariance.sh · test_status_split_brief_without_roadmap.sh
before pack $SD/test_team_write.sh · test_team_tasks.sh · test_team_review_entry.sh
before pack plugins/quality-gates/tests/test_compute_test_scope_candidates.sh
```

Expected(계획을 쓰며 잰 값): `test_default_branch` 41/43 · `test_workspace_invariance` 87/90 · `test_status_split_brief` 17/17(시간 초과를 받고도 통과) · `test_control_plane` 은 다섯을 합쳐 60가지 안팎 실패. 늘 묶이는 git 에서는 `test_team_write` 13 · `test_team_tasks` 1 · `test_team_review_entry` 2 · `test_compute` 3개 실패이고, 실패한 테스트의 객체는 `묶음` 이다. `없음` 이 나오거나, 실패하지 않은 테스트의 객체가 `낱개` 면 도구가 듣지 않은 것이다 — 고치고 다시 돌린다.

### Task 3: 도우미와 작은 테스트 셋

**Files:**
- Create: `plugins/spec-distill/tests/fixtures/statusline_long.py`
- Modify: `plugins/spec-distill/tests/test_control_plane.sh`(머리 변수 · `# ── 픽스처 ──` 바로 앞) · `test_workspace_invariance.sh:238,281` · `test_default_branch.sh:169-170` · `test_status_split_brief_without_roadmap.sh:74`

**Interfaces:**
- Produces: `python3 statusline_long.py <control_plane.py 경로>` — 표준 입력 · 환경 · 작업 폴더를 물려받는다. 종료 코드 0 은 상태줄을 냄, 97 은 300초로도 「시간 초과」(출력은 그대로 낸다), 2 는 다른 파일이 불려 왔거나 `STATUSLINE_BUDGET` 이 없거나 소수가 아님, 1 은 그 밖의 예외. 환경 변수 `STATUSLINE_LONG_FAILS=<파일>` 이 있으면 0 이 아닌 끝마다 그 파일에 한 줄을 더한다.
- Produces: `test_control_plane.sh` 의 셸 변수 `SLONG`(도우미 경로)과 `export STATUSLINE_LONG_FAILS="$T/statusline-long-fails"`.

- [ ] **Step 1: 실패하는 확인을 쓴다** — `test_control_plane.sh` 의 `W=… CACHE=…` 줄 아래에 `SLONG` 과 `STATUSLINE_LONG_FAILS` 를 두고, `# ── 픽스처 ──` 앞에 넣는다.

```bash
echo "=== 상태줄 도우미 — 실패를 숨기지 않는다 ==="
stub_cp() { mkdir -p "$T/$1" && printf '%s\n' "$2" 'def main(argv):' '    print("상태줄 — 시간 초과")' '    return 0' > "$T/$1/control_plane.py"; }
long_fail() { STATUSLINE_LONG_FAILS="$T/$1.fails" python3 "$SLONG" "$T/$1/control_plane.py" </dev/null 2>/dev/null; echo "rc $?"; }
stub_cp h-late 'STATUSLINE_BUDGET = 3.0'
assert_eq "$(long_fail h-late)" "상태줄 — 시간 초과
rc 97" "늘린 제한에서도 시간 초과면 출력은 그대로 내고 rc 97"
assert_eq "$(wc -l < "$T/h-late.fails" | tr -d ' ')" "1" "그 실패가 기록 파일에 한 줄 남는다(양성 짝: 끝의 빈 기록 확인)"
stub_cp h-renamed 'BUDGET = 3.0'
assert_eq "$(long_fail h-renamed)" "rc 2" "제한 값의 이름이 바뀌면 3초로 돌지 않고 실패한다"
assert_eq "$(long_fail h-none)" "rc 1" "받은 경로에 파일이 없으면 실패한다"
assert_eq "$(cat "$T/h-renamed.fails" "$T/h-none.fails" | wc -l | tr -d ' ')" "2" "두 실패도 기록에 남는다"
```

- [ ] **Step 2:** `bash $SD/test_control_plane.sh | sed -n '1,/상태줄 · 캐시/p'` — Expected: 다섯 확인이 실패한다(도우미가 없다).
- [ ] **Step 3: 도우미를 쓴다** — `importlib.import_module("control_plane")` 을 부르기 전에 받은 파일의 폴더를 `sys.path` 맨 앞에 넣는다. 불려 온 모듈의 `__file__` 이 받은 경로와 같은지, `STATUSLINE_BUDGET` 이 `float` 인지 본 뒤 `300.0` 으로 바꾼다. `cp.main(["statusline"])` 의 표준 출력을 모아 그대로 내고, 거기에 「시간 초과」 가 있으면 97 이다. 표준 출력 · 오류는 UTF-8 로 맞춘다. 0 이 아닌 끝은 예외까지 모두 한 자리에서 표준 오류와 기록 파일에 한 줄로 적는다. 제한 값은 모듈 상수 `LIMIT = 300.0` 한 곳에 둔다(Task 6 이 사본에서 바꾼다). 머리 글에 「제한 시간 자체를 보는 확인은 이것을 쓰지 않는다」 를 적는다.
- [ ] **Step 4:** Step 2 의 명령을 다시 돌린다 — Expected: 다섯 확인이 통과한다.
- [ ] **Step 5: 작은 테스트 셋을 바꾼다**
  - `test_workspace_invariance.sh` 두 곳: `python3 "$S/control_plane.py" statusline` → `python3 "$SD/tests/fixtures/statusline_long.py" "$S/control_plane.py"`
  - `test_status_split_brief_without_roadmap.sh`: `run cp_line python3 "$FX/statusline_long.py" "$CP"`
  - `test_default_branch.sh` 의 `statusline_names_default` 한 곳만(느린 git 확인 `statusline_stays_in_budget` 은 그대로 둔다). 그 앞의 `fetch` 바로 뒤에 받은 시각을 하루 앞으로 맞춘다: `python3 -I -c 'import os, sys, time; t = time.time() + 86400; os.utime(sys.argv[1], (t, t))' "$TW/.git/FETCH_HEAD"`. 까닭(부르는 동안 1분이 지나도 「받은 지 0분」)을 주석 한 줄로 단다.
- [ ] **Step 6:** 바꾼 세 테스트를 동시에 돌린다 — Expected: 90 · 43 · 17개 모두 통과.
- [ ] **Step 7:** 커밋 `test(spec-distill): 상태줄 내용 확인을 300초 도우미로 부른다`(도우미와 네 테스트 파일).

### Task 4: `test_control_plane.sh`

**Files:** Modify: `plugins/spec-distill/tests/test_control_plane.sh`

**Interfaces:** Consumes: Task 3 의 `SLONG` · `STATUSLINE_LONG_FAILS`.

- [ ] **Step 1: 끝 확인을 먼저 쓴다** — `finish` 앞에 넣는다. 짝은 Task 3 의 기록 확인이다.

```bash
[ ! -s "$STATUSLINE_LONG_FAILS" ] && ok "상태줄 도우미가 실패한 적이 없다" || no "상태줄 도우미가 실패했다: $(sort "$STATUSLINE_LONG_FAILS" | uniq -c)"
```

- [ ] **Step 2: 내용만 보는 자리를 도우미로 바꾼다** — 「표시 명령이 멈추지 않는다」 절 앞의 `python3 "<폴더>/control_plane.py" statusline` 은 전부 `python3 "$SLONG" "<폴더>/control_plane.py"` 다: `sl` · `sl2` · `msl` · 끄기 변수 · 설정 폴더 둘 · 레포 밖과 표준 입력 셋 · origin 없는 레포 둘 · origin/HEAD 없음(모두 12곳). 그 뒤에서는 gh 없는 PATH 한 곳(`"$PYBIN" "$SLONG" "$S/control_plane.py"`)이다.

- [ ] **Step 3: 받은 시각** — `push_file` 안, 「받은 시각은 캐시 밖」 절의 끝, 「역할 이름 폴더」 절의 `g fetch -q origin` 세 곳 뒤에 ` && age "$W/.git/FETCH_HEAD" -86400` 을 붙인다. 「10분」 확인은 `assert_grep "$(sl)" "· 받은 지 1[0-5]분\(" …` 으로 바꾼다(부르는 동안 5분까지 지나도 된다).

- [ ] **Step 4: 시간과 내용을 나눈다** — 시간 쪽의 `timed … statusline` 과 `within` 줄은 글자 그대로 두고, 내용 줄만 바꾼다. 파이프 자리에서 쓸 함수를 `body()` 아래에 둔다. 넘으면 `TIMEOUT` 이 나와 단언이 실패한다.

```bash
slfifo() { body "$(cd "$W" && timed 330 python3 "$SLONG" "$S/control_plane.py" </dev/null)"; }   # 파이프가 놓인 자리의 내용 — 상태줄의 제한은 막힌 열기를 끊지 못하니 도우미의 300초보다 긴 바깥 상한을 둔다
```

| 확인 | 내용 줄 |
|---|---|
| 진짜 git 이면 정상 줄 | `timed 15` 호출을 지우고 `assert_eq "$(sl)" "$LINE2" …` |
| 닫히지 않는 표준 입력 | 같은 입력으로 한 번 더: `out="$( (printf '{"cwd": "'; sleep 4) \| (cd "$W" && python3 "$SLONG" "$S/control_plane.py") )"` 뒤 `assert_eq "$out" "$LINE2" …` |
| 큰 상태 파일 · 긴 숫자 | `assert_eq "$(sl)" "$LINE2 · 컨텍스트 쌓기 셀 수 없음" …` |
| 파이프 · 링크 상태 파일 | `assert_eq "$(slfifo)" "$LINE2 · 컨텍스트 쌓기 셀 수 없음" …` |
| FIFO 기계 상태(새로) | `assert_grep "$(slfifo)" '^rm 외 1 · 설계 1 · .* · PR 캐시 읽기 불가$' "FIFO 기계 상태: 상태줄은 정상 줄이고 PR 캐시 자리에 읽기 불가"` |
| FIFO 원장(새로) | `assert_grep "$(slfifo)" '^rm 외 1 · 설계 1 · .* · PR 캐시 [0-9]+시간 전$' "FIFO 원장: 상태줄은 정상 줄이고 PR 캐시 자리에 지난 시간"` |

- [ ] **Step 5: README 스크립트** — 설치본 흉내 폴더에 `cp` 한 바로 뒤, 그 사본에서만 `STATUSLINE_BUDGET = 3.0` 을 `300.0` 으로 바꾼다. 글자가 정확히 한 번이 아니면 `no "설치본 흉내 사본의 제한을 늘리지 못했다 — …"`. 바꾸는 코드는 `mutant` 안의 파이썬 줄과 같은 꼴이다. `mutant` 자체는 쓰지 않는다(다른 폴더에 사본을 만든다).

- [ ] **Step 6:** `bash $SD/test_control_plane.sh` — Expected: 226개 모두 통과(218 + 도우미 다섯 + FIFO 내용 둘 + 끝 확인 하나).

- [ ] **Step 7: 직접 부르는 자리를 센다(AC4)** — `grep -c 'control_plane.py" statusline' $SD/test_control_plane.sh` 는 11 이고, 거기에 취소 신호의 `python3 "$1" statusline` 이 더 있다. 열하나는 멈춘 git · 멈춘 상태 계산 · 표준 입력의 시간 · 큰 파일의 시간 · 파이프의 시간 · 변이 넷(묶음 `group` · 예산 `budget` · 입력 `stdin` · 막힘 `nonblock`) · FIFO 둘의 시간이다. `git diff` 에서 이 줄들이 바뀌지 않았는지 본다. 테스트 출력에서 「변이 잡힘: 묶음째 죽이지 않으면 …」 · 「변이 잡힘: 예산을 늘리면 …」 이 통과인지 본다.

- [ ] **Step 8:** 커밋 `test(spec-distill): 상태줄 테스트의 시간 확인과 내용 확인을 나눈다`.

### Task 5: 자동 묶기 끄기

**Files:** Modify: `plugins/spec-distill/tests/test_team_write.sh`(`SRC="$T/src"` 바로 뒤) · `plugins/spec-distill/tests/fixtures/team_repo.sh`(`team_repo` 의 `git init -q -b main "$W"` 바로 뒤) · `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`(`mkrepo` 의 `commit.gpgsign` 줄 바로 뒤) · `shared/tests/test_reclaim.py`(준비 단계의 `git init` 바로 뒤)

- [ ] **Step 1:** 네 자리에 그 레포의 설정으로 `maintenance.auto=false` 와 `gc.auto=0` 을 적는다. 각 파일이 이미 쓰는 git 도우미로 적는다(`gx "$SRC" config …` · `g config …` · `git -C "$R" config …` · `self.git("config", …)`). 까닭을 주석 한 줄로 단다: 커밋 뒤의 자동 묶기를 끈다 — 낱개 객체 파일을 치우는 테스트가 있다(#529).
- [ ] **Step 2: 늘 묶이는 git 으로 본다** — 지금 작업 트리에서 `$WORK/after` 를 만든다: `git archive HEAD` 를 풀고 아직 커밋하지 않은 네 파일을 덮어 복사한 뒤 `probe.py` 를 넣는다. 네 테스트를 `one.sh after pack …` 으로 동시에 돌린다. Expected: `test_team_write` · `test_team_tasks` · `test_team_review_entry` · `test_compute` 모두 실패 0 이고 `PROBE_LOG` 는 모두 `낱개`.
- [ ] **Step 3:** `python3 -m unittest shared/tests/test_reclaim.py` — Expected: `OK`. 실패를 재현하지 못한 예방 고침이라고 `evidence.md` 에 적는다.
- [ ] **Step 4:** 커밋 `test: 객체 파일을 치우는 테스트 레포의 자동 묶기를 끈다`(경로 넷).

### Task 6: 고친 뒤의 값과 마무리

**Files:** 레포에는 설계문서의 `## 미룸` 표(미룬 것이 있을 때만)만 바뀐다. 잰 값은 `$WORK/evidence.md` 에 적는다.

- [ ] **Step 1: 사본 넷** — `$WORK/after`(지금 HEAD)와 그 복사 셋을 만든다. 사본만 고친다.

| 사본 | 바꾸는 것 |
|---|---|
| `short` | 도우미의 `LIMIT` 을 `0.05` 로 |
| `clock-old` | 도우미의 `time.time` 을 200초 앞선 값으로 바꾸고, §4 고침(`age … -86400` 셋 · `os.utime` 줄 · `1[0-5]분`)을 되돌린다 |
| `clock-new` | 도우미의 `time.time` 만 200초 앞선 값으로 |
| `block` | `slfifo` 만 바꾼다: 그 안에서 먼저 `mutant nb 'os.O_RDONLY \| os.O_NONBLOCK \| getattr(os, "O_NOFOLLOW", 0)' 'os.O_RDONLY' >&2` 를 부르고 `$T/m-nb/control_plane.py` 를 상한 8초로 부른다 |

변이는 `mutant` 로 심는다. `$S/control_plane.py` 를 직접 고치면 상한 없이 부르는 `show` 가 파이프에서 끝없이 멈추고, `sed` 로 바꾸면 안 심긴 채 모두 통과할 수 있다(계획을 쓰며 한 번 그랬다).

- [ ] **Step 2: 느린 git(AC1 · AC2)** — Task 2 Step 6 의 `slow` 줄을 `after` 로 돌린다. 통과 기준: `test_workspace_invariance` · `test_default_branch` · `test_status_split_brief` 실패 0. `test_control_plane` 다섯 실행의 실패를 합쳐도 아래 네 확인 밖에서는 나지 않는다 — 「기억한 마지막 줄 + 시간 초과」 · 닫히지 않는 표준 입력의 시간 · 큰 상태 파일의 시간 · 막힘 없이 열기 변이. 그 밖의 실패가 나면 고친다.
- [ ] **Step 3: 늘 묶이는 git(AC5)** — Task 5 Step 2 의 결과에 고치기 전의 값과 `PROBE_LOG` 를 나란히 적는다. 고치기 전에 실패하지 않은 테스트가 있으면 그렇다고, 그때 객체가 묶였는지와 함께 적는다.
- [ ] **Step 4: 시간 초과를 놓치지 않는가(AC3) · 벽시계(§4) · 막힘** — 동시에 돌린다.
  - `one.sh short plain` 으로 `test_status_split_brief_without_roadmap.sh` 와 `test_control_plane.sh`. 앞의 것은 `cp_line: rc 97` 로, 뒤의 것은 다른 확인 여럿과 끝의 「상태줄 도우미가 실패했다」 가 함께 실패해야 한다.
  - `one.sh clock-old plain` · `clock-new plain` 으로 `test_control_plane.sh` 와 `test_default_branch.sh`. `clock-old` 는 「받은 지」 를 보는 확인이 실패하고, `clock-new` 는 모두 통과해야 한다.
  - `one.sh block plain` 으로 `test_control_plane.sh`. 멈추지 않고 끝나며 「파이프 · 링크 상태 파일은 셀 수 없음」 과 「FIFO 기계 상태: 상태줄은 정상 줄이고 …」 둘만 실제 값 `TIMEOUT` 으로 실패해야 한다.
- [ ] **Step 5: 평소 상태(AC6)** — 고친 테스트 파일과 `team_repo.sh` 를 쓰는 15개를 작업 트리에서 `xargs -P 4` 로 돌린다. 모두 통과해야 하고, 확인의 수가 고치기 전보다 적지 않아야 한다. 고치기 전의 수는 `test_control_plane` 218 · `test_workspace_invariance` 90 · `test_default_branch` 43 · `test_status_split_brief` 17 · `test_team_write` 1162 · `test_team_tasks` 170 · `test_team_review_entry` 52 · `test_compute` 266 이다. 나머지는 `before` 사본에서 `one.sh before plain` 으로 돌려 끝줄의 수를 견준다. `after` 사본의 `test_control_plane.sh` 에서 파이프 셋(상태 파일 · 기계 상태 · 원장)의 시간 쪽 `$out` 을 찍어, 평소에는 「시간 초과」 가 아닌 정상 줄로 끝나는지 보고 적는다.
- [ ] **Step 6: 레포 규칙 검사** — `shared/tests/` 의 `test_no_new_duplication.sh` · `test_python_floor.sh` · `test_shell_tests_executable.sh` · `test_inline_python_isolated.sh` · `test_copy_of_contract.sh` · `test_invocation_surface.sh` 와 `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `plugins/spec-distill/tests/test_repo_literals.sh` 를 돌린다. 모두 통과해야 한다.
- [ ] **Step 7: 바뀐 파일(AC4 · AC7)** — `git diff --name-only $(git merge-base HEAD origin/main)..HEAD | grep -vE '^(plugins/[^/]+/tests/|shared/tests/|docs/)'` 의 출력이 비고, `plugins/spec-distill/scripts/control_plane.py` 에 `STATUSLINE_BUDGET = 3.0` 이 그대로다.
- [ ] **Step 8: 마지막 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 을 글자 그대로 싣고, `evidence.md` 를 근거로 준다. AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐 가운데 하나)로 받는다. 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지도 묻는다: `DRIVER` 의 방식 · `conductor_branch_fixture.py` 와 같은 두 설정 · `test_control_plane.sh` 의 `age`. 보고는 git 이 추적하지 않는 파일에 적는다.
- [ ] **Step 9: 대조** — 미룸 · 빠짐과 뒤로 미룬 리뷰 지적은 설계문서 `## 미룸` 표에 올린다. 받는 곳은 이미 정해진 번호만 적고, 정하지 못했으면 `없음` 이다. 표를 고쳤으면 커밋한다. 과제 글이 준 `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 그대로 보고한다.
- [ ] **Step 10: 넘기기** — PR 본문의 재료(실패 상황을 만든 방법 · 고치기 전과 뒤의 표 · 묶였는지 확인 · 벽시계 확인 · `test_reclaim.py` 는 예방 고침이라는 말 · `Fixes #533` · `Fixes #529`)를 `evidence.md` 에 모아 보고에 싣는다. 전체 테스트 · 기본 브랜치 합치기 · 머지는 리더가 한다.
