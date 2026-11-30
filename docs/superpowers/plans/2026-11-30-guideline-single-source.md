# 공통 지침의 자리 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 「사람에게 쓰는 글」 지침을 `shared/style/plain-language.md` 한 곳에만 두고, 진입 skill 의 사전 검사 스크립트가 그 글을 skill 글에 싣게 한 뒤 SKILL.md 11곳의 사본과 사본 대조 검사를 걷는다.

**Architecture:** 플러그인 넷에 `references/plain-language.md` → `../../../shared/style/plain-language.md` 링크를 두고, `shared/entry/entry_preflight.py` 가 `switches.md` 를 찾는 길(부른 경로의 플러그인 폴더)에서 그 파일을 읽어 감시줄 앞에 낸다. 읽지 못하면 그 자리에 알림 한 줄을 내고 rc 0 으로 계속한다. 사본 · 표시 줄 · 사본 대조 검사는 새 장치 없이 지운다.

**Tech Stack:** Python 3.8 문법(표준 라이브러리 `os` · `subprocess` · `sys` 만) · bash 3.2 셸 테스트(`shared/tests/assert.sh`) · git 심볼릭 링크(mode 120000).

**Spec:** `docs/superpowers/specs/2026-11-30-guideline-single-source-design.md` — 계획은 이 설계를 근거로 한다. 실행자는 둘 다 읽는다.

## Global Constraints

- 사전 검사 스크립트의 종료 코드는 늘 0 이다(설계 Constraints — `!` 명령이 실패하면 skill 호출 전체가 끊긴다).
- 스크립트의 import 는 `os` · `subprocess` · `sys` 뿐이고 3.8 문법이다. 형제 모듈을 import 하지 않는다.
- `read_table` · `active_names` 의 이름과 인자를 바꾸지 않는다. import 만으로는 아무것도 출력하지 않는다(`plugins/project-init/hooks/post-tool-use.py` 가 모듈로 import 한다).
- 출력 순서: **지침 글 전체 → 감시줄 → 끄기 변수 줄.** 감시줄(`[devbrew-entry] …`)과 끄기 변수 줄(`[devbrew-switch] …`)의 글자와 서로의 순서는 바꾸지 않는다.
- 지침 글은 파일 바이트 그대로 낸다(끝에 줄바꿈이 없으면 하나 붙인다). 줄이거나 고쳐 쓰지 않는다.
- 읽지 못했을 때의 한 줄(글자 그대로): `[devbrew-guideline] 공통 지침을 싣지 못했다 — <사유>. 플러그인을 다시 설치하면 고쳐진다. 이 줄을 사용자에게 그대로 보인다`
- 읽는 크기 상한: `16 * 1024` 바이트. 넘으면 읽지 못한 것으로 본다.
- 사용법 오류(인자 개수 · 빈 인자)에서는 지침도 끄기 변수 줄도 내지 않는다.
- SKILL.md 11곳의 변경은 사본 블록 삭제뿐이다. 사전 검사 줄 · `allowed-tools` 줄 · `## 진입 단계` 문장은 글자 하나도 바꾸지 않는다. reviewing-brief 에 사전 검사 줄을 더하지 않는다.
- 「사본이 다시 생기지 않는다」 를 재는 검사나 문장을 새로 넣지 않는다(설계 Anti-goals).
- 지침 문장(`shared/style/plain-language.md` 의 표시 줄 둘 밖)은 고치지 않는다.
- 테스트는 `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 끄기 변수 줄을 재는 확인은 보안 갈래다(변이 넷 + 양성 대조).
- 판 올림은 PR 하나에 한 번, 넷 다 patch. 머지 때 기본 브랜치의 판이 달라져 있으면 그 위의 다음 patch 를 쓴다.
- 커밋은 Conventional Commits(`type(scope): 한국어 설명`), 경로를 이름으로 준 pathspec 커밋이다(`git add -A` · `git stash` 금지).
- 임시 폴더: `TMPDIR=/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/tmp/plan-E1`. 공유 임시 폴더를 글롭으로 지우지 않는다.
- 과제 안에서는 그 과제가 고친 테스트 파일과 아래 「과제마다 돌리는 테스트」 만 돌린다. **전체 스위트는 과제에서 돌리지 않는다** — 지휘자의 머지 전 대조가 한 번 돈다. 전체 스위트를 돌려야 하면 이 줄로만 돌린다(지휘자 대조와 같은 공유 잠금):
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.5"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/suite-lock --owner plan-E1 --wait <초> -- bash -c '<스위트 명령>'` — 못 잡으면 주인 · 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 줄과 경로를 그대로 싣는다.
- 셸 함정: Bash 도구 셸은 zsh 다 — 복합 명령 · 변이 스크립트는 파일로 써서 `bash <파일>` 로 돌린다. 변이 전에 커밋하고, 되돌림은 `git checkout HEAD -- <파일>` 뒤 `git diff HEAD -- <파일>` 가 비었는지 본다. 파이썬 변이는 `PYTHONDONTWRITEBYTECODE=1` 로 돈다.

**과제마다 돌리는 테스트(설계 Verification Plan 2 가 이름으로 든 것):** `shared/tests/test_copy_of_contract.sh` · `plugins/project-init/tests/test_post_tool_use.py` · `plugins/project-init/tests/test_post_tool_use_branch.sh` · `plugins/project-init/tests/test_no_write_matcher_hooks.sh` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_invocation_surface.sh` · `shared/tests/test_window_phrases.sh`. 셸 테스트는 `bash <경로>`, 파이썬은 `python3 <경로>` 로 돌린다.

## Review Focus

설계가 품지만 어떤 확인도 재지 않던 입력 다섯 — 각 줄의 확인은 Task 2 가 맡는다.

1. **설치본에 `references/` 가 통째로 없거나 링크가 풀리지 않은 채 깨진 경우** — skill 은 계속 돌고, 지침 자리에 알림 한 줄, 감시줄 · 끄기 변수 줄은 그대로여야 한다(Task 2 「읽지 못함」 의 「없음」 · 「링크 고리」).
2. **지침 파일이 비어 있음(0 바이트)** — 조용히 아무것도 안 실리면 사용자가 모른다. 읽지 못한 것으로 보고 알린다(Task 2 「비어 있음」).
3. **정확히 상한(16 KiB)인 파일과 1 바이트 넘는 파일** — 경계에서 앞은 실리고 뒤는 알린다(Task 2 「16 KiB 경계」).
4. **project-init 훅이 스크립트를 모듈로 import 할 때** — 지침을 읽거나 내는 일이 import 시점에 돌면 훅 출력이 오염된다(Task 2 「import 만으로는 아무것도 내지 않는다」).
5. **끄기 변수 줄이 감시줄 앞으로 새는 경우** — 있는 확인은 「감시줄 앞을 떼고」 재므로, 끄기 변수 줄이 지침 자리로 옮겨 가면 뗀 쪽에 숨어 보안 확인이 공허해질 수 있다(Task 2 보안 갈래 변이 「자리 바꾸기」 가 RED 여야 한다).

그 밖에 새 링크가 `plugins/*/references/*.md` 를 훑는 부재 · 꼴 검사(예: `shared/tests/test_ask_recommendation.sh` · `plugins/quality-gates/tests/test_law2_prose.sh` · `test_no_secret_prompts.py`)의 코퍼스에 자동으로 들어간다. quality-gates · plugin-audit · project-init 의 `references/` 에는 지금 링크가 없다. 과제에서는 돌리지 않고(위 Global Constraints), 머지 전 대조에서 드러나면 설계 §5 마지막 줄의 원칙(지키는 것은 그대로, 사본 처리만 걷는다)으로 고치고 PR 본문에 적는다.

---

### Task 1: 기본 브랜치를 합치고 기준을 잡는다

**맡는 AC:** 없음(AC11 의 판 기준을 잡는다).

계획을 쓸 때 브랜치는 `3d0d6c4d` 에서 갈라져 있고 `origin/main` 이 앞서 있다(판: plugin-audit 2.0.1 · project-init 6.0.1 · quality-gates 18.1.1 · spec-distill 10.4.0, 계획 시점). `git merge-tree` 로 충돌 없음을 확인했다.

**Files:** 없음(합침 커밋만)

**Interfaces:**
- Produces: 뒤 과제가 쓰는 판 기준 — 각 플러그인의 합친 뒤 `plugin.json` 판(Task 6 이 그 위 patch 를 쓴다).

- [ ] **Step 1: 합친다**

```bash
git fetch origin
git merge --no-edit origin/main
```
Expected: 충돌 없이 합침 커밋. 충돌이 나면 멈추고 보고한다.

- [ ] **Step 2: 기준 사실을 확인한다**

```bash
git grep -l 'plain-language:begin' -- 'plugins/*/skills/*/SKILL.md' | wc -l     # 11
grep -c '사람에게 쓰는 글' plugins/quality-gates/tests/test_one_pipeline_surface.sh  # 0
for p in plugin-audit project-init quality-gates spec-distill; do grep '"version"' plugins/$p/.claude-plugin/plugin.json; done
```
Expected: 11 · 0(기본 브랜치가 제목 목록 고정을 이미 걷어, 설계 §5 의 「제목 순서 확인」 은 고칠 것이 없다) · 판 넷을 보고에 적는다. 11 이 아니면 멈추고 보고한다.

- [ ] **Step 3: 과제마다 돌리는 테스트를 한 번 돌려 출발점을 적는다**

위 「과제마다 돌리는 테스트」 일곱을 돌린다. Expected: 모두 통과. 실패가 있으면 이름과 줄을 보고에 적고(이 계획 전의 실패), 이후 과제는 그 실패를 새 실패로 세지 않는다.
같은 때 `bash plugins/plugin-audit/scripts/check-plugin-structure.sh plugins/<p>` 를 넷에 돌려 출력을 `$TMPDIR/structure-before-<p>.txt` 에 둔다 — Task 6 Step 5 가 견줄 기준이다.

---

### Task 2: 사전 검사 스크립트가 지침을 싣는다

**맡는 AC:** AC2 · AC3 · AC4 · AC9.

**Files:**
- Modify: `shared/entry/entry_preflight.py`
- Create: `plugins/{plugin-audit,project-init,quality-gates,spec-distill}/references/plain-language.md` (심볼릭 링크 → `../../../shared/style/plain-language.md`)
- Test: `shared/tests/test_entry_preflight.sh`

**Interfaces:**
- Consumes: 없음
- Produces (스크립트 안 — 다른 과제는 바깥 출력만 쓴다):
  - `GUIDE_PREFIX = "[devbrew-guideline]"` · `MAX_GUIDE_BYTES = 16 * 1024`
  - `class GuideError(Exception)` — `.reason: str`
  - `guide_path(script_path: str) -> str` — `os.path.join(<script_path 두 단계 위>, "references", "plain-language.md")` (`table_path` 와 같은 길, 링크를 풀지 않음)
  - `read_guide(path: str) -> str` — 끝이 `"\n"` 인 글. 실패는 `GuideError`
  - `guide_unreadable_line(reason: str) -> str` — Global Constraints 의 한 줄(사유는 `_one_line` 으로 한 줄로)
  - `_guide_text(argv: list) -> str` — 사용법 오류면 `""`, 아니면 지침 글 또는 알림 줄 + `"\n"`. `GuideError` 밖의 예외는 사유를 예외 클래스 이름으로
  - 사유 글자: 없음 `지침 파일이 없다` · 열기 실패(디렉토리 · 링크 고리 포함) `지침 파일을 열지 못했다` · 상한 초과 `지침 파일이 너무 크다` · 디코드 실패 `지침 파일이 UTF-8 이 아니다` · 0 바이트 `지침 파일이 비어 있다`
  - 테스트 도우미(`test_entry_preflight.sh` 안): `cut_guide` — 전역 `out` 에서 첫 `[devbrew-entry] ` 줄 앞을 떼어 `out` 에 감시줄부터 끝까지를 남긴다. 그런 줄이 없으면 `no "지침 떼기: 감시줄이 없다"` 로 실패를 하나 세고 `out` 은 그대로 둔다. `$( )` 안에서 부르지 않는다(셈이 서브셸에서 사라진다).

- [ ] **Step 1: 있는 확인을 「지침 부분을 뗀 나머지」 로 대조하게 고친다 — 기대값은 그대로**

`cut_guide` 를 정의하고, 출력 전체 · 첫 줄 · 줄 수를 보는 확인 앞마다 `out="$(…)"; rc=$?` 다음 줄에 `cut_guide` 를 둔다. 대상: 절 1 · 2 · 4(대조 줄) · 7(첫 줄 · 둘째 줄 · 줄 수 · 값 루프 · SKIP_HOOKS 두 곳 — 마지막 `head -n 1 | awk` 는 `out` 을 받은 뒤 `cut_guide` 하고 `printf '%s\n' "$out" | head -n 1 | awk '{print $2}'` 로) · `run_inst` 를 부르는 모든 확인 · `check_unreadable` · 「정본 경로로 부르면」 두 확인. 사용법 오류 확인(절 6 · `test_usage_error_no_switch_lines`)에는 두지 않는다 — 지침도 내지 않음을 그대로 잰다. `assert_contains` 만 쓰는 확인(절 3 · 5 · 8)은 그대로 둔다.

- [ ] **Step 2: 고친 파일을 돌려 통과를 보고, 도우미의 실패 길을 한 번 본다**

Run: `bash shared/tests/test_entry_preflight.sh` → Expected: 전부 통과(스크립트는 아직 지침을 내지 않아 감시줄이 첫 줄이다).
그다음 커밋해 두고, 스크립트의 `PREFIX = "[devbrew-entry]"` 를 `"[devbrew-entryX]"` 로 바꿔 다시 돌린다 → Expected: `지침 떼기: 감시줄이 없다` 실패가 나온다. `git checkout HEAD -- shared/entry/entry_preflight.py` 로 되돌리고 `git diff HEAD -- shared/entry/entry_preflight.py` 가 빈 것을 본다.

- [ ] **Step 3: 설치본 꼴 픽스처에 지침을 두고 「지침 → 감시줄 → 끄기 변수 줄」 을 재는 확인을 쓴다(실패 먼저)**

`reset_table` 옆에 픽스처를 둔다 — `$TMP/fix/guide.md` 는 `printf '%s\n' '## 픽스처 지침' '첫 규칙 줄'`, `reset_guide() { mkdir -p "$I/references"; rm -rf "$I/references/plain-language.md"; cp "$TMP/fix/guide.md" "$I/references/plain-language.md"; }`. `reset_table` 뒤에 `reset_guide` 를 한 번 부른다(그 뒤의 사용법 오류 확인이 「지침을 내지 않음」 을 실제 파일이 있는 채로 잰다).

```bash
# test_guide_first
reset_guide
out="$(run_inst DEVBREW_FIX_STAY=1)"; rc=$?
assert_eq "$rc" "0" "지침: rc 0"
assert_eq "$out" "$(printf '%s\n%s\n%s\n%s' '## 픽스처 지침' '첫 규칙 줄' "$SENT" "$L_STAY")" "지침: 지침 글 전체 → 감시줄 → 끄기 변수 줄"
```
Run: `bash shared/tests/test_entry_preflight.sh` → Expected: `지침: 지침 글 전체 → …` FAIL(지침이 없다).

- [ ] **Step 4: `read_guide` · `guide_path` · `_guide_text` 를 구현하고 `main` 이 `_guide_text(argv)` 를 감시줄 앞에 쓰게 한다**

`main` 의 쓰기는 `sys.stdout.write(guide + "".join(ln + "\n" for ln in [line] + extras))` 꼴이다. 파일은 `"rb"` 로 `MAX_GUIDE_BYTES + 1` 바이트까지 읽고 `decode("utf-8")` 한다. 모듈 최상위에서는 아무것도 읽지 않는다. 머리 docstring 의 「감시줄 한 줄을 낸다」 를 지침도 낸다는 말로 고친다.
Run: 같은 명령 → Expected: 통과.

- [ ] **Step 5: 끝 줄바꿈 · 읽지 못함 · 경계 · 비어 있음 확인을 하나씩 쓰고 그때마다 실패를 본 뒤 구현한다**

각 줄을 쓰고 돌려 실패를 보고, 그 실패를 없애는 만큼만 구현한다. 공통 기대: `L_GUIDE_ERR="[devbrew-guideline] 공통 지침을 싣지 못했다 — "` · `L_GUIDE_TAIL=". 플러그인을 다시 설치하면 고쳐진다. 이 줄을 사용자에게 그대로 보인다"`.

| 확인 이름 | 픽스처 | 기대 |
|---|---|---|
| 끝 줄바꿈 없음 | `printf '%s' '한 줄 지침'` | 출력 첫 줄 `한 줄 지침`, 둘째 줄 `$SENT` |
| 없음 | `rm -f` 지침 파일 | rc 0 · 첫 줄이 `${L_GUIDE_ERR}지침 파일이 없다${L_GUIDE_TAIL}` 그대로 · `cut_guide` 뒤 `out` 이 `$SENT` + `$L_STAY` · 줄 수 3 |
| 디렉토리 | 지침 자리에 `mkdir` | 위와 같고 사유 `지침 파일을 열지 못했다` |
| 링크 고리 | `ln -s plain-language.md "$I/references/plain-language.md"` | 사유 `지침 파일을 열지 못했다` |
| UTF-8 아님 | `printf '\377\376\n'` | 사유 `지침 파일이 UTF-8 이 아니다` |
| 상한 초과 | `16385` 바이트(`head -c 16385 /dev/zero \| LC_ALL=C tr '\0' 'x'`) | 사유 `지침 파일이 너무 크다` |
| 16 KiB 경계(양의 짝) | 정확히 `16384` 바이트, 끝은 `\n` | 첫 줄이 알림이 아니다 · `cut_guide` 뒤 `out` 이 `$SENT` + `$L_STAY` |
| 비어 있음 | `: > 지침 파일` | 사유 `지침 파일이 비어 있다` |

읽지 못함 갈래 넷 이상은 `check_guide_unreadable <라벨> <사유>` 도우미로 묶는다(rc · 첫 줄 전체 · 뗀 나머지 · 줄 수). 끝나면 `reset_guide`.

- [ ] **Step 6: 레포의 배포 지점 넷에서 지침 부분이 원본과 바이트가 같은지 재는 확인을 쓴다(실패 먼저)**

```bash
# test_repo_guide_matches_canonical
GUIDE="$ROOT/shared/style/plain-language.md"
GN="$(wc -l < "$GUIDE" | tr -d ' ')"
for p in $PLUGINS; do
  (cd "$PLAIN" && $CLEAN "$PY" "$(L "$p")" "$p" x-skill) > "$TMP/out.$p"; rc=$?
  assert_eq "$rc" "0" "$p: 지침을 싣는 호출 rc 0"
  if head -n "$GN" "$TMP/out.$p" | cmp -s - "$GUIDE"; then ok "$p: 지침 부분이 원본과 바이트가 같다"
  else no "$p: 지침 부분이 원본과 바이트가 같다"; fi
  assert_eq "$(sed -n "$((GN + 1))p" "$TMP/out.$p")" "[devbrew-entry] ok plugin=$p skill=x-skill root=$PLAIN root_source=cwd" "$p: 지침 바로 다음 줄이 감시줄이다"
done
```
Run → Expected: 넷 다 FAIL(링크가 없어 알림 줄이 나온다).

- [ ] **Step 7: 링크 넷을 만든다**

```bash
for p in plugin-audit project-init quality-gates spec-distill; do
  mkdir -p plugins/$p/references
  ln -s ../../../shared/style/plain-language.md plugins/$p/references/plain-language.md
done
```
Run: `bash shared/tests/test_entry_preflight.sh` → Expected: 통과. `bash shared/tests/test_copy_of_contract.sh` → Expected: 통과하고 출력에 `plugins/<p>/references/plain-language.md → shared/style/plain-language.md` 줄 넷.

- [ ] **Step 8: import 만으로는 아무것도 내지 않는다는 확인을 쓴다**

```bash
out="$(cd "$PLAIN" && "$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import entry_preflight' "$(dirname "$S")" 2>&1)"; rc=$?
assert_eq "$rc" "0" "import: rc 0"
assert_eq "$out" "" "import 만으로는 아무것도 내지 않는다"
```
이 확인은 이미 통과한다(지금 동작을 지키는 확인이다). 한 번 실패를 보려면 커밋 뒤 모듈 끝에 `sys.stdout.write(_guide_text(["spec-distill", "s"]))` 를 임시로 넣어 FAIL 을 보고 `git checkout HEAD --` 로 되돌린다.

- [ ] **Step 9: 지키는 파일 선언을 맞춘다**

`# guards:` 줄에 `shared/style/plain-language.md plugins/*/references/plain-language.md` 를 더하고, `--emit-scanned` 가 `shared/style/plain-language.md` 와 플러그인마다 `plugins/$p/references/plain-language.md` 를 내게 한다.
Run: `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` → Expected: 통과.

- [ ] **Step 10: 커밋한다**

```bash
git add shared/entry/entry_preflight.py shared/tests/test_entry_preflight.sh \
  plugins/plugin-audit/references/plain-language.md plugins/project-init/references/plain-language.md \
  plugins/quality-gates/references/plain-language.md plugins/spec-distill/references/plain-language.md
git commit -m "feat(entry): 사전 검사가 공통 지침을 감시줄 앞에 싣는다"
git ls-files -s -- 'plugins/*/references/plain-language.md'   # 넷 다 120000
```

- [ ] **Step 11: 보안 갈래 — 끄기 변수 줄 확인의 변이 넷과 양성 대조**

커밋 뒤 아래 다섯을 차례로 한다. 변이마다 `bash shared/tests/test_entry_preflight.sh` 를 돌리고 RED 인 확인 이름을 적은 뒤 `git checkout HEAD -- shared/entry/entry_preflight.py` 와 `git diff HEAD --` 빈 확인으로 되돌린다.

| 변이 | `entry_preflight.py` 에서 | Expected |
|---|---|---|
| 삭제 | `switch_lines` 가 늘 `[]` 를 낸다 | 남음 · 은퇴 예정 · 은퇴 · 별칭 · 토큰 확인 RED |
| 추가 | `switch_lines` 가 꺼지지 않은 행에도 `꺼져 있다` 줄을 낸다 | 「값이 … 이면 줄이 없다」 · 「표에 없는 끄기 변수는 줄이 없다」 RED |
| 반전 | `if not names: continue` → `if names: continue` | 남음 · 값 루프 RED |
| 자리 바꾸기(형태) | `main` 이 끄기 변수 줄을 감시줄 **앞**(지침과 감시줄 사이)에 쓴다 | 남음 · 은퇴 예정 · 은퇴 확인 RED(뗀 나머지에 끄기 변수 줄이 없다) |
| 양성 대조 | 변이 없이 같은 명령 | 전부 통과 |

다섯의 결과(변이 · RED 확인 이름 · 양성 대조 통과 줄)를 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E1/impl-security-mutations.md` 에 적는다 — PR 본문이 이것을 싣는다(AC9). 「자리 바꾸기」 가 RED 가 아니면 멈추고 보고한다(Review Focus 5).

- [ ] **Step 12: 과제마다 돌리는 테스트를 돌린다**

위 일곱. Expected: Task 1 Step 3 와 같은 결과.

---

### Task 3: 원본의 표시 줄과 SKILL.md 11곳의 사본을 걷고 사본 대조를 지운다

**맡는 AC:** AC1 · AC5 · AC7.

지우는 커밋이다 — 설계 `## 지울 테스트` 표의 승인(2026-11-30)이 이미 있다.

**Files:**
- Modify: `shared/style/plain-language.md` (첫 줄 · 끝 줄 삭제)
- Modify: SKILL.md 11곳 — `plugins/plugin-audit/skills/plugin-audit/SKILL.md` · `plugins/project-init/skills/project-init/SKILL.md` · `plugins/quality-gates/skills/{artifact-critique,quality-pipeline}/SKILL.md` · `plugins/spec-distill/skills/{context-build,epic-conductor,intent-sync,reviewing-brief,roadmap-draft,roadmap-status,spec-review}/SKILL.md`
- Modify: `shared/tests/test_plain_language_block.sh`
- Delete: `shared/tests/plain_language_block.py`
- Modify: `docs/removed-tests.md`

**Interfaces:**
- Consumes: Task 2 의 지침 싣기(사본을 지워도 skill 글에 지침이 실린다).
- Produces: 표시 줄 문자열이 SKILL.md · 원본에서 사라진 상태(Task 4 가 그 처리를 걷는다).

- [ ] **Step 1: 원본의 표시 줄 둘을 지운다**

`shared/style/plain-language.md` 의 첫 줄 `<!-- plain-language:begin -->` 과 끝 줄 `<!-- plain-language:end -->` 만 지운다. 파일은 `## 사람에게 쓰는 글` 로 시작하고 끝에 줄바꿈 하나다.
Run: `git diff --numstat -- shared/style/plain-language.md` → Expected: `0	2`.

- [ ] **Step 2: SKILL.md 11곳에서 사본 블록과 그 뒤 빈 줄 하나를 지운다**

파일마다: 표시 줄이 각각 정확히 한 번인지, 끝 표시 줄 다음 줄이 빈 줄인지 확인하고 `lines[b : e + 2]` 를 지운다(블록 14줄 + 빈 줄 1). 조건이 어긋나면 그 파일을 건드리지 않고 멈춘다. 블록 앞의 빈 줄은 남는다 — 빈 줄 두 개가 잇따르지 않는다.
Run: `git diff --numstat -- 'plugins/*/skills/*/SKILL.md'` → Expected: 11줄, 모두 `0	15`. `git diff -U0 -- 'plugins/*/skills/*/SKILL.md' | grep '^+' | grep -v '^+++'` → Expected: 빈 출력(더한 줄 없음).

- [ ] **Step 3: `test_plain_language_block.sh` 에서 사본 대조를 지운다**

지우는 것: `derive_git` · `LIST`/`RES` 임시 파일과 그 trap · 「대상 도출: git 과 find 가 같은 수를 낸다」 단언(FIND_N · GIT_N) · `plain_language_block.py` 호출과 결과 읽기 루프 · 머리 주석의 「블록 동일성」 설명(남는 확인 — 지침 문장 · 옛 꼬리 부재 · spec-review · redecompose 꼬리 — 을 말하는 한 줄로). 남기는 것: 그 밖의 단언 전부.
`# guards:` 를 `shared/style/plain-language.md plugins/*/skills/*/SKILL.md plugins/spec-distill/references/redecompose.md` 로, `--emit-scanned` 가 `shared/style/plain-language.md` · `plugins/spec-distill/references/redecompose.md` · `git ls-files -- 'plugins/*/skills/*/SKILL.md'` 를 내게 한다.
Run: `bash shared/tests/test_plain_language_block.sh` → Expected: 통과. `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` → Expected: 통과.

- [ ] **Step 4: 판정 모듈 파일을 지운다**

```bash
git rm shared/tests/plain_language_block.py
```

- [ ] **Step 5: `docs/removed-tests.md` 에 한 줄을 남긴다**

`## 항목` 끝에 파일의 꼴대로:
```
- <커밋 날> · shared/tests/test_plain_language_block.sh 사본 대조(「대상 도출: git 과 find 가 같은 수를 낸다」 · 「판정 모듈이 rc 0 으로 끝났다」 · 판정 모듈이 낸 대상마다의 줄) · shared/tests/plain_language_block.py(파일) · 지키던 것: SKILL.md · 명령 파일마다 지침 사본이 제목 바로 다음에 있고 원본과 바이트가 같다 · 판정: 지우기(동작이 사라져 지킬 것이 없다) · 지금 지키는 것: 없음 — 받아들임(사본이 없다. 지침이 skill 에 실리는지는 `shared/tests/test_entry_preflight.sh` 가 문다) · PR #<번호>
```
`<번호>` 는 PR 을 연 뒤 채운다(Task 8).

- [ ] **Step 6: 돌린다**

과제마다 돌리는 테스트 일곱 + `bash plugins/quality-gates/tests/test_one_pipeline_surface.sh`(Task 1 이 본 대로 고칠 것 없이 통과해야 한다) + `bash shared/tests/test_entry_preflight.sh`. Expected: 모두 통과. 사본에 기대던 다른 확인이 여기서 드러나면 설계 §5 마지막 줄의 원칙으로 고치고, 고친 파일과 이유를 보고에 적는다(PR 본문에 싣는다).

- [ ] **Step 7: 커밋한다**

```bash
git add shared/style/plain-language.md plugins/plugin-audit/skills/plugin-audit/SKILL.md \
  plugins/project-init/skills/project-init/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md \
  plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/spec-distill/skills/context-build/SKILL.md \
  plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/intent-sync/SKILL.md \
  plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/roadmap-draft/SKILL.md \
  plugins/spec-distill/skills/roadmap-status/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md \
  shared/tests/test_plain_language_block.sh docs/removed-tests.md
git commit -m "refactor(style): SKILL.md 11곳의 지침 사본과 사본 대조를 걷는다"
```
(`git rm` 한 파일은 이미 스테이징돼 있다.)

---

### Task 4: 표시 줄에 기대던 처리를 걷는다

**맡는 AC:** AC6.

**Files:**
- Modify: `plugins/spec-distill/tests/test_conducting_interview_stage.sh` (`skill_own_lines`)
- Modify: `plugins/spec-distill/tests/test_interview_raw_source_entry.sh` (`entry_fails` 의 `own=`)
- Modify: `plugins/spec-distill/tests/test_stage_prose_trim.sh` (파이썬 조각의 `inside` 가지)
- Modify: `plugins/spec-distill/tests/test_stage_words.sh` (파이썬 조각의 `inside` 가지)
- Modify: `tools/plain-language/token_boundary.py` (`BEGIN, END` 상수 줄)

**Interfaces:**
- Consumes: Task 3 뒤의 상태(표시 줄이 없다).
- Produces: 레포에 표시 줄 문자열이 기록(`docs/superpowers/` · CHANGELOG) 밖에 없는 상태(AC6).

- [ ] **Step 1: 줄 수 둘을 파일 줄 수로 바꾼다**

`skill_own_lines` 본문과 `entry_fails` 의 `own=` 를 `wc -l < "<파일>" | tr -d ' '` 로 바꾸고, 그 위 주석의 「규칙 블록을 뺀 줄 수」 설명을 지운다(함수 이름은 둔다). 사본과 그 뒤 빈 줄이 함께 지워졌으므로 수는 Task 3 전 awk 의 값과 같다.

- [ ] **Step 2: 블록 안 줄을 건너뛰던 가지 둘과 상수를 지운다**

`test_stage_prose_trim.sh` · `test_stage_words.sh` 의 `inside` 변수와 두 `if` 가지를 지운다(다른 줄 처리는 그대로). `token_boundary.py` 의 `BEGIN, END = …` 줄을 지운다(측정 본체는 그대로 — 설계 미룸 E7).

- [ ] **Step 3: 옮기거나 줄인 확인이 전에 잡던 것을 아직 잡는지 한 번씩 본다**

커밋 뒤 하나씩 하고 되돌린다:
- `test_conducting_interview_stage.sh`: context-build SKILL.md 끝에 빈 줄을 래칫 상한을 넘길 만큼 더해 줄 수 확인 RED.
- `test_interview_raw_source_entry.sh`: 같은 변이로 `skill_lines` 가 나오는 확인 RED.
- `test_stage_prose_trim.sh` · `test_stage_words.sh`: 각 조각이 찾는 옛 낱말 하나를 그 조각이 훑는 파일의 본문에 넣어 RED.
Expected: 넷 다 RED, 되돌린 뒤 통과. 결과를 보고에 적는다.

- [ ] **Step 4: AC6 을 확인하고 돌린다**

```bash
git grep -n 'plain-language:begin\|plain-language:end' -- ':!docs/superpowers/' ':!*CHANGELOG.md'
```
Expected: 빈 출력. 그다음 고친 네 테스트 파일 + `python3 tools/plain-language/token_boundary.py --help` (가져오기가 깨지지 않았는지) + 과제마다 돌리는 테스트 일곱. Expected: 통과.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/tests/test_conducting_interview_stage.sh plugins/spec-distill/tests/test_interview_raw_source_entry.sh \
  plugins/spec-distill/tests/test_stage_prose_trim.sh plugins/spec-distill/tests/test_stage_words.sh tools/plain-language/token_boundary.py
git commit -m "test(spec-distill): 지침 표시 줄에 기대던 줄 세기와 건너뛰기를 걷는다"
```

---

### Task 5: 끄는 스위치 목록의 자리를 지침이 실린 글로 잰다

**맡는 AC:** AC8.

**Files:**
- Modify: `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` (`AC2` 앞 5,000토큰 확인)

**Interfaces:**
- Consumes: `tools/plain-language/token_boundary.boundary(lines: list, prof: str, body: bool) -> int | None` · `shared/style/plain-language.md`.

- [ ] **Step 1: 실린 글을 만들어 재게 고친다**

`bound=` 와 `ks_lines` 의 경계 비교를 파이썬 한 조각으로 바꾼다 — SKILL.md 줄 목록에서 `!` 로 시작하고 `entry_preflight.py` 를 담은 줄 하나를 찾아(정확히 하나가 아니면 그 사실을 `no` 로), 그 자리를 「원본 지침의 줄들 + 감시줄 한 줄(`[devbrew-entry] ok plugin=quality-gates skill=artifact-critique root=/r`)」 로 바꾼 목록을 만들고, 그 목록에서 `## kill switch` 의 줄 번호와 `boundary(목록, "cons", True)` 를 낸다. 지침 파일 경로는 조각의 둘째 인자로 받는다(테스트는 원본을 준다). `ks_lines < gate_line` 확인은 파일 기준 그대로 둔다. 주석의 「규칙 블록을 넣은 뒤에도」 를 「사전 검사 줄이 지침을 실은 뒤에도」 로 고친다.
Run: `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` → Expected: 통과.

- [ ] **Step 2: 지침을 늘린 사본에서 실패하는 것을 본다(AC8)**

커밋 뒤 `shared/style/plain-language.md` 를 원본을 여러 번 이어 붙인 글로 임시로 바꿔 돌린다 — 실패할 때까지 배수를 올리고 그 배수를 적는다. Expected: `AC2: kill switch 목록 절(…)이 앞 5,000토큰 경계(…) 밖이다` RED. 되돌리고(`git checkout HEAD --` · `git diff HEAD --` 빈 확인) 다시 통과를 본다. 배수 · RED 줄 · 되돌린 뒤 통과를 보고에 적는다(PR 본문에 싣는다).

- [ ] **Step 3: 커밋한다**

```bash
git add plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
git commit -m "test(qg): 끄는 스위치 목록 자리를 지침이 실린 skill 글 기준으로 잰다"
```

---

### Task 6: 문서와 판

**맡는 AC:** AC10 · AC11.

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` (`AC8` 양의 확인)
- Modify: `shared/README.md` (`style/` 행)
- Modify: `docs/plugin-authoring.md` (트리)
- Modify: `plugins/{plugin-audit,project-init,spec-distill}/README.md` `## Prerequisites…` · `plugins/quality-gates/README.md` `## 사전 요건`
- Modify: `plugins/*/.claude-plugin/plugin.json` 넷 · `plugins/*/CHANGELOG.md` 넷

**Interfaces:**
- Consumes: Task 1 Step 2 에서 적은 판.

- [ ] **Step 1: `shared/README.md` 행 확인을 새 글자로 바꾸고 실패를 본다**

`assert_contains "$STYLE" '글롭에서 도출' …` 을 `assert_contains "$STYLE" '링크로 싣' "AC8: shared/README 가 플러그인이 링크로 싣는다고 말한다(양)"` 로. `[0-9]+곳` 부재 확인은 그대로.
Run: `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh` → Expected: 그 확인 FAIL.

- [ ] **Step 2: `shared/README.md` 의 `style/` 행을 고친다**

```
| `style/` | 「사람에게 쓰는 글」 지침의 원본(`plain-language.md`) — 플러그인 넷이 `references/plain-language.md` 링크로 싣고, 진입 skill 의 사전 검사 줄(`entry/entry_preflight.py`)이 skill 글에 낸다 |
```
Run: 같은 명령 → Expected: 통과.

- [ ] **Step 3: `docs/plugin-authoring.md` 트리와 README 넷**

트리의 `references/` 줄 바로 아래에:
```
│   └── plain-language.md     # 진입 skill 이 있으면 둔다 — ../../../shared/style/plain-language.md 의 심볼릭 링크. 사전 검사 줄이 이 글을 skill 글에 싣는다
```
README 넷의 전제 조건 절, 첫 문단 다음 목록 맨 위에 한 줄:
```
- **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다. skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 지침이 실리지 않고, 진입 skill 은 사전 검사를 하지 못해 멈춘다.
```

- [ ] **Step 4: 판을 올리고 CHANGELOG 에 적는다**

각 `plugin.json` 의 `version` 을 Task 1 에서 적은 판의 다음 patch 로(계획 시점이면 2.0.2 · 6.0.2 · 18.1.2 · 10.4.1). 각 CHANGELOG 맨 위에 `## [<새 판>] — <커밋 날>` 과 `### Changed` 한 항목:
```
- 「사람에게 쓰는 글」 공통 지침을 SKILL.md 마다 복사해 두지 않는다. 진입 skill 의 사전 검사 줄이 `references/plain-language.md`(공통 원본의 링크)를 읽어 감시줄 앞에 싣는다 — 실리는 글은 전과 같다. 지침 파일을 읽지 못하면 그 자리에 알림 한 줄을 내고 skill 은 계속 돈다.
```
spec-distill 항목에는 한 문장을 더한다: `reviewing-brief 를 새 세션에서 따로 부르면 지침이 실리지 않는다(사전 검사 줄이 없는 skill 이다).`
quality-pipeline SKILL.md 제목의 `(v18.0.0)` 은 고치지 않는다 — 판을 따르지 않는 글자다(계획 시점 판 18.1.1 에도 18.0.0).

- [ ] **Step 5: 결정론 검사와 validate**

```bash
for p in plugin-audit project-init quality-gates spec-distill; do
  bash plugins/plugin-audit/scripts/check-plugin-structure.sh plugins/$p
  claude plugin validate plugins/$p
done
```
Expected: 구조 검사 출력을 Task 1 의 `$TMPDIR/structure-before-<p>.txt` 와 견줘 새로 생긴 오류 · 경고가 없다(`references/` 의 링크로 생긴 것이 있으면 그대로 보고에 적는다). validate 는 오류 없음. `claude` 를 부를 수 없으면 「validate 를 돌리지 못했다 — 이유」 를 보고에 적는다. 그다음 과제마다 돌리는 테스트 일곱 + `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh`.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/quality-gates/tests/test_governance_no_capability_caps.sh shared/README.md docs/plugin-authoring.md \
  plugins/plugin-audit/README.md plugins/project-init/README.md plugins/quality-gates/README.md plugins/spec-distill/README.md \
  plugins/plugin-audit/.claude-plugin/plugin.json plugins/project-init/.claude-plugin/plugin.json \
  plugins/quality-gates/.claude-plugin/plugin.json plugins/spec-distill/.claude-plugin/plugin.json \
  plugins/plugin-audit/CHANGELOG.md plugins/project-init/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/CHANGELOG.md
git commit -m "docs(plugins): 공통 지침을 사전 검사 줄이 싣는다고 적고 넷의 판을 patch 로 올린다"
```

---

### Task 7: 설치본 손 확인(AC12)

**맡는 AC:** AC12.

스위트가 아니라 사람 · 지휘자가 보는 확인이다. 구현 담당자가 하지 못하면 「하지 못했다 — 이유」 를 보고에 적고 지휘자에게 넘긴다(설계 AC12 — 지휘자도 못 하면 머지하지 않고 사용자에게 돌아온다).

**관측 방법(계획이 정함).** 「실렸다 · 남았다 · 보였다」 는 격리 설정 폴더의 세션 기록 파일(`$CLAUDE_CONFIG_DIR/projects/*/<세션 id>.jsonl`)에서 잰다 — 기록에 실린 skill 글 안에 원본 지침의 머리 `## 사람에게 쓰는 글` 과 그 다음 줄이 감시줄 `[devbrew-entry] ok plugin=spec-distill skill=roadmap-status` 보다 앞에 있으면 「실렸다」. 압축 뒤 다시 붙은 skill 글(압축 다음의 기록 항목)에서 같은 글이 보이면 「남았다」. 모델이 사용자에게 보낸 마지막 글에 `[devbrew-guideline]` 줄이 있으면 「보였다」. 잰 명령 · 찾은 줄 수 · 세션 id 를 PR 본문에 싣는다.

- [ ] **Step 1: 격리 설정 폴더를 세우고 비어 있음을 증명한다**

`CFG="$TMPDIR/e1-install-cfg"` 를 새로 만들고, `ls -A "$CFG"` 가 빈 것을 본 뒤에만 쓴다. 이후 모든 `claude` 호출에 `CLAUDE_CONFIG_DIR="$CFG"` 를 준다. 로그인은 `CLAUDE_CONFIG_DIR="$CFG" claude auth login` — 사람의 손이 필요하면 「하지 못했다 — 로그인」 으로 넘긴다.

- [ ] **Step 2: 이 브랜치의 마켓플레이스를 깔고 링크가 풀렸는지 본다**

이 worktree 경로를 마켓플레이스로 더하고 spec-distill 을 깐다. 깔린 사본의 `references/plain-language.md` 가 `[ -f ] && [ ! -L ]`(실제 파일)인지 본다. 링크로 남아 있으면 디렉토리 소스가 풀림을 거치지 않은 것이다 — 브랜치를 push 한 뒤 git 소스(`<owner>/<repo>#feature/guideline-single-source`)로 다시 깔아 같은 것을 본다.

- [ ] **Step 3: 진입 skill 하나를 부르고 압축한다**

읽기만 하는 `/spec-distill:roadmap-status` 를 이 레포에서 부르고, 같은 세션을 이어 압축(`/compact`)한 뒤 아무 질문 하나를 더 보낸다. 위 관측 방법으로 「실렸다」 · 「남았다」 를 잰다.

- [ ] **Step 4: 지침 파일을 뺀 설치본에서 알림이 보이는지 본다(결정 기록 B1)**

깔린 사본의 `references/plain-language.md` 를 지우고 같은 skill 을 새 세션에서 부른다. 「보였다」 를 잰다. 끝나면 격리 설정 폴더를 지운다(그 폴더만, 경로를 이름으로).

- [ ] **Step 5: 결과를 보고 파일에 적는다**

`/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E1/impl-install-check.md` 에 셋(실렸다 · 남았다 · 보였다)마다 잰 명령 · 찾은 줄 · 판정을 적는다. 셋 가운데 하나라도 아니면 멈추고 지휘자에게 알린다 — 설계 Approaches 로 돌아가 사용자와 다시 정한다.

---

### Task 8: 마무리 — 마지막 전체 리뷰 · 스위트 대조 · PR 앞

**맡는 AC:** AC13 — 머지 전 스위트 대조(전체 스위트)는 지휘자가 한 번 돌린다. 구현 담당자는 새 실패가 나오면 고친다.

- **마지막 전체 리뷰의 요청 글에 싣는 것.**
  - 설계문서 `## Acceptance Criteria` 의 AC1–AC13 을 글자 그대로 싣고, AC 마다 한 줄씩 `AC1: 구현됨 — <근거>` 꼴(판정은 구현됨 · 미룸 · 빠짐 가운데 하나)로 보고하게 한다.
  - 설계 `## 있는 것 검토` 가 고른 것(`!` 사전 검사 줄 · `allowed-tools` 한 줄 · 마켓플레이스 안 링크의 풀림 · `shared/entry/entry_preflight.py`)을 실제로 썼는지, 같은 것을 다시 만들지 않았는지(새 스크립트 · 새 검사 · 새 사전 허용 줄이 없는지) 묻는다.
  - 끝에서 끝 흐름을 묻는다 — 링크 → 스크립트가 찾는 자리 → 출력 순서 → SKILL.md 의 `## 진입 단계` 가 「이 제목 바로 위」 에서 감시줄을 읽는 것.
  - 리뷰어의 AC 보고는 git 이 추적하지 않는 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E1/final-review-ac.md` 에 적는다.
- **미룸.** 리뷰가 미룸 · 빠짐으로 낸 AC 와 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올려 커밋한다.
- **PR 을 열기 전에.**
  - `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.5/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/guideline-single-source/docs/superpowers/specs/2026-11-30-guideline-single-source-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E1/final-review-ac.md` 를 돌려 경고를 사용자에게 보인다.
  - 이슈 337 후속 로드맵(`docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/`)의 열린 브랜치들의 바뀐 파일과 이 브랜치의 바뀐 파일을 견주고, 겹치면 지휘자에게 알린다(설계 상류 · 하류 연계).
  - roadmap-status SKILL.md 를 고쳤으므로 그 평가 두 케이스를 돌린다 — `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case 'roadmap-status-*'`. 요약 줄 또는 「평가를 돌리지 못했다 — 이유」 를 PR 본문에 싣는다(`docs/testing.md` 「누가 언제」).
- **PR 본문에 싣는 것.** 설계 `## 지울 테스트` 의 승인받은 표 그대로 · 보안 갈래 변이 보고(Task 2 Step 11) · 끄는 스위치 자리 확인의 실패 보기(Task 5 Step 2) · 옮긴 확인의 「아직 잡는다」 결과(Task 4 Step 3) · 사본에 기대던 그 밖의 확인을 고쳤으면 그 목록 · 설치본 손 확인(Task 7) · validate 결과. PR 번호가 나오면 `docs/removed-tests.md` 의 `PR #<번호>` 를 채워 커밋한다.
- **사람에게 쓰는 글.** 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 둔다. 첫 줄에 상태, 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다).
- **품질 게이트**는 지휘자가 머지 전에 PR 에 돌린다(설계 Verification Plan 7).
