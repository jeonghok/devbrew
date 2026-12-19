# 스크립트 수리(E6) 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 이슈 #337 의 스크립트 항목 가운데 여덟(RC42 · RC43 · RC104 · RC122 · RC100 둘 · RC85 · RC31)을 고치고, 플러그인 셋의 판을 한 번씩 올린다.

**Architecture:** 고침은 모두 «빼기 · 옮기기» 다 — 번호 꼬리표 · 틀린 구절을 지우고, 목록 차례를 코드 차례에 맞추고, 같은 꼴 블록 둘을 함수 하나로 묶고, 부르는 곳 없는 함수를 지운다. 새 확인 · 새 알림 · 새 화면 글 지시는 더하지 않는다. 테스트에서 하는 일은 바뀐 글자의 기대값 맞추기와 지운 함수의 확인 세 줄 지우기뿐이다.

**Tech Stack:** Python 3(스크립트 · unittest), bash 3.2(`/bin/bash` — 셸 테스트), Markdown(skill · reference · CHANGELOG).

**Spec:** `docs/superpowers/specs/2026-12-12-issue-337-script-repairs-design.md` — 계획은 이 설계에서 나온다. 실행하는 쪽은 둘 다 읽는다.

## Global Constraints

- 자리는 줄 번호가 아니라 글(그 줄의 구절)로 찾는다. 설계의 줄 번호는 기준 `959cee9ae` 의 것이고 구현 때 밀릴 수 있다.
- 계획을 쓰는 동안과 구현하는 동안 기본 브랜치를 이 브랜치에 합치지 않는다. 판 파일의 충돌은 리더가 머지할 때 합쳐 푼다.
- 사용자가 글자를 보고 정한 셋은 글자 그대로 쓴다.
  - RC104: 「(모든 플러그인의 훅과 설정에 직접 적은 훅이 함께 꺼진다)」 — `switches.md` 와 project-init README 를 같은 글자로.
  - RC122: `, hook output retained` 만 지운다. 영어 문장을 다시 쓰지 않는다.
  - RC42: 번호 꼬리표(`N1a` · `N1b` · `N2` · `#13`)만 뗀다(앞머리 `N1b — ` 와 괄호째). 풀어 쓴 말로 바꾸지 않는다.
- 더하지 않는다(설계 Anti-goals · AC10): 새 테스트 파일 · 새 확인 · 새 알림 · 새 화면 글 지시. 고치는 김에 이웃 글이나 코드를 다듬지 않는다. 닫는 스물하나(설계 §3 · `## 미룸`)가 가리킨 글자와 동작은 바꾸지 않는다.
- 이 계획에 적은 것 밖의 확인을 바꾸거나 지워야 하게 되면 스스로 정하지 않고 멈춰 리더에게 묻는다.
- 판: spec-distill · quality-gates · project-init 을 patch 로 한 번씩 올린다. 번호는 구현 때의 기본 브랜치(`origin/main`) 판에서 patch 를 하나 올린 값이다(계획을 쓴 때 12.17.1 · 19.6.1 · 6.2.0). CHANGELOG 항목은 플러그인마다 하나다.
- 테스트 명령에 `LC_ALL` 을 붙이지 않는다. 테스트의 임시 폴더는 레포 밖의 물리 경로(심볼릭 링크를 거치지 않는 경로 — 예: `/private/tmp/…`)에 둔다. 셸 테스트는 `/bin/bash`(3.2)로 돈다 — 셸 파일에 `$var` 를 쓰고 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 감싼다.
- 전체 스위트는 과제에 넣지 않는다 — 지휘자가 머지 전 대조에서 돌린다. 돌려야 할 때는 이 줄로만 돈다(공유 잠금 — 못 잡으면 주인 · 잡은 시각을 보고한다):
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner i337-e6-<과제> --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'`
- 커밋은 pathspec 으로 한다(`git add <파일>` 후 `git commit -m … -- <파일>` 또는 `git commit <파일> -m …`). `git stash` · `git add -A` 를 쓰지 않는다. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.
- 커밋 메시지는 Conventional Commits, 설명은 한국어다(예: `fix(spec-distill): 구조 게이트 거부 말에서 번호 꼬리표를 뗀다`). 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- 구현의 문(설계 §4)에서 사용자가 항목을 처분으로 넘기거나 뒤따르는 PR 로 가르면, 리더가 설계를 그 결정대로 고친 뒤 이 계획의 그 과제와 판 올림 행을 고쳐서 시작한다 — 이 계획은 그 결과를 미리 정하지 않는다.

## Review Focus

설계가 함의하지만 과제의 테스트가 돌리지 않는 자리 다섯이다. 설계 AC10 이 새 확인을 금하므로 각 줄은 새 테스트가 아니라 그 과제의 한 번 하는 확인 걸음(커밋하지 않는다)이나 있는 테스트로 붙든다.

1. RC85 — `check-path` 가 0 도 3 도 아닌 종료 코드를 낼 때(내부 오류 갈래). 고치기 전과 같은 글자의 `InternalError` 가 나야 한다 → Task 5 Step 5(고치기 전 · 뒤 코드를 나란히 읽고 글자 수를 센다).
2. RC85 — `check-path` 가 3 으로 거절했는데 `[spec-distill] ` 사유 줄이 없을 때. 대신 글 「repo_defaults.py check-path 가 사유 없이 거절했다」 가 같은 앞머리 뒤에 나와야 한다 → Task 5 Step 5.
3. RC42 — 꼬리표를 뗀 뒤 거부를 가리는 글자가 다른 거부 말에도 있어 확인이 아무 거부에나 통과하는 경우 → Task 1 Step 4(글자가 코드에 한 번뿐인지) · Task 2 Step 7(거부 말을 일부러 바꿔 확인이 실패하는지).
4. RC104 — 두 끄기 표의 글자가 한쪽만 바뀌는 경우 → 있는 확인 `shared/tests/test_switch_tables.sh` 절 C(Task 6).
5. RC122 — 세션 번호를 못 구한 줄을 «없어야 한다» 로 보는 확인 둘이 남는 글자를 계속 보는가 → 있는 확인 `test_conductor_ledger.py` · `test_conductor_note.py` 의 `session_id unresolved`(Task 3 에서 돌린다).

## 테스트 돌리는 법 (모든 과제 공통)

레포 밖 임시 폴더에 아래 스크립트를 한 번 만들어 두고 과제마다 테스트 이름을 넘긴다(레포에 커밋하지 않는다).

```bash
#!/bin/bash
# run-tests.sh <임시 폴더> <테스트 파일>... — 레포 루트에서 부른다
set -u
T=$1; shift; mkdir -p "$T"; export TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1
fail=0
for f in "$@"; do
  case "$f" in *.sh) /bin/bash "$f" ;; *.py) python3 "$f" ;; esac > "$T/last.log" 2>&1
  rc=$?; echo "rc=$rc $f"
  [ "$rc" -eq 0 ] || { fail=1; cp "$T/last.log" "$T/fail-$(echo "$f" | tr / _).log"; tail -15 "$T/last.log"; }
done
exit $fail
```

**고친 파일을 읽는 테스트를 고르는 법** — 과제마다 아래 꼴로 고른다(이름으로 그 파일을 드는 테스트). `test_run_test_selection.sh` 는 `roadmap_draft_entry.py` 경로를 픽스처 글자로만 들고 파일을 읽지 않아 뺀다.

```bash
git grep -l -F -e <파일 이름> [-e <파일 이름>…] -- 'plugins/*/tests/*.sh' 'plugins/*/tests/*.py' 'shared/tests/*.sh' 'shared/tests/*.py' 'tools/*.sh' 'tools/*.py' \
  | grep -v -e '/fixtures/' -e 'test_run_test_selection.sh$'
```

계획을 쓴 때(`959cee9ae`) 이 꼴로 고친 테스트는 고치기 전에 모두 통과했다(계획 결과 파일의 기준 실행). 고치기 전부터 실패하는 테스트가 있으면 그 이름을 결과에 적고, 고친 뒤 같은 테스트의 실패 줄이 같은지만 본다.

---

### Task 1: 구현 시작 때의 다시 확인

설계가 근거로 든 자리가 지금 코드에서도 그런지 본다. 하나라도 다르면 멈추고 리더에게 보고한다(어느 항목 · 지금의 글). 코드는 고치지 않는다. 결과는 리더가 과제 글로 준 결과 파일에 적는다.

**Files:** 읽기만 한다.

- [ ] **Step 1: 여덟 자리가 그대로인가 — 글자로 찾는다**

각 줄이 정확히 한 번 나와야 한다(`grep -c` 가 1).

| 항목 | 파일 | 찾는 글자(`grep -c -F`) |
|---|---|---|
| RC42 웹 끔 알림 | `plugins/spec-distill/scripts/check_brief.py` | `payload 외부 URL 금지(N1a)·§4 «출처키» 요구(#13)·audit §7 결속(N2)은 완화되지 않는다.` |
| RC42 경계 사유 | 같은 파일 | `(「payload에서 §6을 뺀 나머지」(N1a)도 「payload §6」(N1b)도 정의되지 않는다)` |
| RC42 거부 말 | 같은 파일 | `f"N1b — {msg} (payload §6 앵커: {sorted(payload_verbatim_anchors(text))})")` |
| RC43 | `plugins/spec-distill/references/compression.md` | `payload 외부 URL 금지(N1a) · §6 은 사용자 원문 S1~Sn 전부(N1b) ·` 와 `landscape 원자료는 audit 결속(N2). **집행 지점이 다르다는 것만 남긴다**` |
| RC104 | `plugins/project-init/switches.md` · `plugins/project-init/README.md` | `` `disableAllHooks`(모든 플러그인의 훅이 함께 꺼진다) `` (두 파일에 한 번씩) |
| RC122 | `plugins/spec-distill/scripts/state_path.py` | `"state write skipped, hook output retained",` |
| RC100 스크립트 | `plugins/spec-distill/scripts/build_brief_bundle.py` | ``상태 파일을 읽지 못함 · 원자료를 찾았는데 `--raw-audit` 없음 · `--raw-audit` 가 이 컨텍스트 쌓기의 framing 기록 파일이 아님 ·`` 와 그다음 줄 ``찾지 못했는데 `--raw-audit` 를 받음 · framing 기록 파일을 읽지 못함 · framing 기록의 절 구조가 어긋남 ·`` |
| RC100 skill | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | ``상태 파일을 읽지 못함 · 원자료를 찾았는데 `--raw-audit` 없음 · `--raw-audit` 가 이 컨텍스트 쌓기의 framing 기록 파일이 아님 · 찾지 못했는데 `--raw-audit` 를 받음 · framing 기록 파일을 읽지 못함`` |
| RC85 | `plugins/spec-distill/scripts/roadmap_draft_entry.py` | `"check-path"` 가 2, `repo_defaults.py check-path 가 판정하지 못했다 (rc %d): %s` 가 2, `repo_defaults.py check-path 가 사유 없이 거절했다` 가 2 |
| RC31 | `shared/settings/legacy_names.py` | `def roadmap_folder_name(brief_name: str) -> str | None:` |

또 `build_brief_bundle.py` 의 `raw_source_block` 이 가르는 차례가 「판결을 받지 못함(상태 파일) → FOUND 아닌데 `--raw-audit` 받음 → FOUND 인데 `--raw-audit` 없음 → 신원 불일치 → 기록 파일 읽기 실패 → 절 자르기 실패」 인지 읽어 본다(RC100 의 새 차례가 이것을 따른다).

- [ ] **Step 2: 열린 PR 이 `## Files to Modify` 의 파일을 바꾸는가**

설계 `## Files to Modify` 의 파일 스물하나(스크립트 다섯 · 글 넷 · 테스트 다섯 · `docs/removed-tests.md` · 판 파일 여섯)를 한 줄에 하나씩 파일에 쓰고, 열린 PR 마다 `git diff --name-only origin/main...origin/<브랜치>` 를 다른 파일에 써서 `grep -F -x -f <목록 파일> <PR 파일>` 로 견준다. 이 환경의 셸은 변수에 담은 목록을 낱말로 나누지 않으니 목록은 파일로 넘긴다. 「겹침 없음」 을 말하기 전에 목록 파일을 자기 자신과 견줘 스물하나가 나오는지(양성 대조) 본다.

결과에 PR 마다 겹친 파일을 적는다. 판 파일(`plugin.json` · `CHANGELOG.md`) 밖의 겹침이 있으면 리더가 과제 글에 그 처리(설계 §4 의 문)를 적어 주었는지 본다 — 적혀 있으면 그대로 따르고, 없으면 멈추고 보고한다. 묻는 일은 리더가 한다.

계획을 쓴 때(2026-12-12)의 겹침: #453 — `reviewing-brief/SKILL.md` · project-init README · `docs/removed-tests.md` · 판 파일 여섯, #459 — project-init README · `docs/removed-tests.md` · 판 파일 여섯. 두 PR 의 README · SKILL 변경은 이 에픽이 고칠 줄과 다른 줄이다.

- [ ] **Step 3: `N1b` 를 찾는 확인이 넷 말고 더 있는가**

```bash
git grep -n -e "grep -q 'N1b'" -e '"N1b' -e "'N1b" -- 'plugins/*/tests/*' 'shared/tests/*' 'tools/*' | grep -v '/fixtures/'
```

나와야 하는 것은 넷이다 — `test_check_brief.sh` 의 `n1b_case drop_s2 'N1b — …'` · `n1b_case add_s4 'N1b — …'`, `test_brief_verbatim_full.sh` 의 `grep -q 'N1b'` 둘. 같은 꼴로 `check_brief.py` 의 거부 글자 `(N1a)` · `(N2)` · `(#13)` · `정의되지 않는다` · `완화된 것은` 을 테스트에서 찾아, 꼬리표가 든 글자를 무는 확인이 없는지 본다(계획을 쓴 때: 없음 — `완화된 것은` · `§6 경계가 유일하게 해석되지 않는다` 를 무는 확인은 꼬리표 밖 글자라 그대로 통과한다). 더 있으면 멈추고 보고한다.

- [ ] **Step 4: 꼬리표를 뗀 뒤 거부를 가릴 글자가 다른 거부 말에 없는가**

Task 2 가 쓸 글자 셋이 스크립트 · 공유 폴더에서 한 자리에만 나오는지 본다.

```bash
git grep -n -F -e '6 앵커:' -e '가 payload §6 에 없다 — payload §6 은 원문 전량이다' -e '원문 번호가 빠졌다' -- plugins shared | grep -v -e '/fixtures/' -e '/tests/'
```

나와야 하는 것: `check_brief.py` 의 `"(payload §6 앵커: …)"` 를 붙이는 줄 하나(거부 말 자리), `"audit §6 의 " + … + " 가 payload §6 에 없다 — payload §6 은 원문 전량이다"` 줄 하나, `"payload §6 의 원문 번호가 빠졌다: "` 줄 하나 — 셋 다 `payload_verbatim_n1b_failures` 와 그 거부 말을 붙이는 자리다. 다른 거부 말 가운데 `payload §6 에 없다` 로 끝나는 것(§1 출처 · 해결 토큰)은 `audit §6 의 ` 로 시작하지 않고 `— payload §6 은 원문 전량이다` 를 달지 않는다. 다른 자리에 나오면 멈추고 보고한다.

- [ ] **Step 5: `roadmap_folder_name` 을 부르는 곳이 새로 생기지 않았는가**

```bash
git grep -n roadmap_folder_name -- plugins shared tools
```

나와야 하는 것: `shared/settings/legacy_names.py` 의 정의 한 줄과 `plugins/spec-distill/tests/test_legacy_names.py` 의 세 줄뿐(링크 사본 `plugins/*/scripts/legacy_names.py` 는 `git grep` 이 내용을 보지 않는다). 더 있으면 멈추고 보고한다.

- [ ] **Step 6: 결과를 적는다**

다섯 걸음의 결과(그대로 · 다름)와 Step 2 의 겹침 표를 결과 파일에 적는다. 커밋할 것은 없다.

---

### Task 2: RC42 · RC43 — 번호 꼬리표 떼기

**AC:** AC1 · AC2 · AC10 · AC11

**Files:**
- Modify: `plugins/spec-distill/scripts/check_brief.py` — 세 자리(웹 끔 알림 상수 `WEB_DISABLED_ADVISORY` · §6 경계 거부 · 원문 전량 거부)
- Modify: `plugins/spec-distill/references/compression.md` — 「seed 와 brief 둘 다 이 계약을 게이트로 집행한다」 절의 문장
- Test: `plugins/spec-distill/tests/test_check_brief.sh` · `plugins/spec-distill/tests/test_brief_verbatim_full.sh` · `plugins/spec-distill/tests/test_distortion_devices.sh`

**Interfaces:** 없음(글자만 바뀐다). 함수 이름 · 반환 꼴은 그대로다.

**거부를 가리는 글자(설계 「테스트할 자리」 가 계획에 맡긴 것)** — 근거는 Task 1 Step 4 와 계획을 쓴 때의 실행: 네 경우 모두 게이트를 돌려 실패 목록을 보았고, 아래 글자는 그 경우의 원문 전량 거부 말에만 있었다.
- `test_check_brief.sh` 의 두 `n1b_case` 는 앞머리만 뗀 사유 글자로 가린다 — 두 글자 모두 `payload_verbatim_n1b_failures` 만 낸다.
- `test_brief_verbatim_full.sh` 의 두 `grep -q 'N1b'` 는 `(payload §6 앵커:` 로 가린다 — 원문 전량 거부 말마다 붙는 꼬리 글이고, 그 꼬리를 붙이는 자리는 스크립트에 하나뿐이다. 들여 쓴 앵커 경우(`n1b_nested`)에는 같은 실행에서 「§0 의 해결 토큰 S3 가 payload §6 에 없다」 · 「§6 밖의 글이 §6 에 없는 원문 번호를 가리킨다」 도 나오지만 둘 다 이 꼬리 글을 달지 않는다.

- [ ] **Step 1: 테스트의 기대 글자를 꼬리표 없는 글자로 맞춘다**

`test_check_brief.sh` — 두 줄:

```bash
n1b_case drop_s2 'audit §6 의 S2 가 payload §6 에 없다' \
```
```bash
n1b_case add_s4 'payload §6 의 원문 번호가 빠졌다: S3' \
```

`test_brief_verbatim_full.sh` — 두 줄(뒤의 `ok` · `no` 줄은 그대로):

```bash
{ [ "$rc" -ne 0 ] && grep -q '(payload §6 앵커:' "$TMP/out"; } \
```
```bash
{ [ "$rc" -ne 0 ] && grep -q '(payload §6 앵커:' "$TMP/out" && grep -q '들여' "$TMP/out"; } \
```

`test_distortion_devices.sh` — 압축 규약(`$C`)을 보는 두 줄만(`$FN` — `finishing.md` 를 보는 줄은 이 에픽이 그 문서를 고치지 않으므로 그대로 둔다):

```bash
hasnt "$C"  '§6 은 `S1` 만' "N7(부재): 압축 규약의 「§6 은 S1 만」이 없다"
has   "$C"  'S1~Sn 전부' "N7: 압축 규약이 §6 은 S1~Sn 전부라고 말한다"
```

- [ ] **Step 2: 세 테스트를 돌린다 — 지금 코드에서도 통과한다**

Run: `run-tests.sh <임시 폴더> plugins/spec-distill/tests/test_check_brief.sh plugins/spec-distill/tests/test_brief_verbatim_full.sh plugins/spec-distill/tests/test_distortion_devices.sh`
Expected: 셋 다 `rc=0`. 새 기대 글자는 지금 출력 · 지금 글의 부분 글자라 붉어지지 않는다 — 꼬리표의 부재는 확인이 아니라 Step 5 의 한 번 하는 찾기로 본다(설계 AC10 — 확인을 더하지 않는다).

- [ ] **Step 3: `check_brief.py` 의 세 자리에서 꼬리표만 뗀다**

고친 뒤의 글 전체:

```python
WEB_DISABLED_ADVISORY = (
    "[spec-distill] DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 — 이 게이트 실행에서 완화된 것은 "
    "**하나**다: §4 External Landscape가 항목 없이 web-disabled sentinel로 만족될 수 있다. "
    "payload 외부 URL 금지·§4 «출처키» 요구·audit §7 결속은 완화되지 않는다."
)
```

```python
            + " (「payload에서 §6을 뺀 나머지」도 「payload §6」도 정의되지 않는다)")
```

```python
            failures.append(
                f"{msg} (payload §6 앵커: {sorted(payload_verbatim_anchors(text))})")
```

주석 · docstring 의 `N1a` · `N1b` · `N2` · `#13` 은 스크립트가 내는 글이 아니므로 둔다(설계 AC1 의 대상은 「내는 글자」).

- [ ] **Step 4: `compression.md` 의 문장에서 괄호 셋을 지운다**

고친 뒤의 글 전체(줄 나눔은 그대로):

```markdown
brief 도 이 계약을 게이트로 집행한다 — payload 외부 URL 금지 · §6 은 사용자 원문 S1~Sn 전부 ·
landscape 원자료는 audit 결속. **집행 지점이 다르다는 것만 남긴다**: seed 는
`check_seed.py`, brief 는 `check_brief.py`.
```

- [ ] **Step 5: 꼬리표가 내는 글에서 사라졌는지 한 번 찾는다(커밋하지 않는 확인)**

```bash
grep -n -e '(N1a)' -e '(N1b)' -e '(N2)' -e '(#13)' -e 'f"N1b — ' plugins/spec-distill/scripts/check_brief.py plugins/spec-distill/references/compression.md
```

Expected: `check_brief.py` 의 docstring · 주석 넷만 나온다 — `**하나**…` 상수 아래 함수 docstring 의 `§4 «출처키» 요구(#13)·§5 verdict` 줄과 `payload 외부 URL 금지(N1a)·audit §7 결속(N2)은` 줄, `"""**부재 검사용 코퍼스(N1a)**` 줄, `«출처키»↔audit §7(N2)가 이미 결속한다.` 줄. `WEB_DISABLED_ADVISORY` 의 문자열 · §6 경계 거부 · `f"N1b — ` 줄과 `compression.md` 의 줄은 하나도 없어야 한다.

- [ ] **Step 6: 닿는 테스트를 돌린다**

고르는 법의 꼴로 `-e check_brief.py -e compression.md` 를 고른 것(계획을 쓴 때 34개) + `plugins/spec-distill/tests/test_legacy_literals.sh`(스크립트의 문자열 조각까지 읽는다).
Expected: 모두 `rc=0`(고치기 전부터 실패하던 것은 같은 실패 줄).

- [ ] **Step 7: 커밋한다**

```bash
git add plugins/spec-distill/scripts/check_brief.py plugins/spec-distill/references/compression.md plugins/spec-distill/tests/test_check_brief.sh plugins/spec-distill/tests/test_brief_verbatim_full.sh plugins/spec-distill/tests/test_distortion_devices.sh
git commit -m "fix(spec-distill): 구조 게이트 글과 압축 규약에서 번호 꼬리표를 뗀다" -- plugins/spec-distill/scripts/check_brief.py plugins/spec-distill/references/compression.md plugins/spec-distill/tests/test_check_brief.sh plugins/spec-distill/tests/test_brief_verbatim_full.sh plugins/spec-distill/tests/test_distortion_devices.sh
```

- [ ] **Step 8: 거부 말을 일부러 바꿔 고친 확인이 실패하는지 본다(설계 Verification Plan — 확인을 더하지 않는다)**

커밋한 뒤에 한다. 변이 셋을 하나씩 — 바꾸고 · 돌리고 · `git checkout HEAD -- plugins/spec-distill/scripts/check_brief.py` 로 되돌리고 · `git diff HEAD --quiet -- plugins/spec-distill/scripts/check_brief.py` 가 0 인지 본다. 바꾸기는 파이썬 한 줄(`str.replace` 후 바뀐 수가 1 인지 단언)로 한다.

| 변이 | 바꾸는 글자 | 돌리는 테스트 | 붉어져야 하는 줄(`✗`) |
|---|---|---|---|
| M1 | `(payload §6 앵커: ` → `(payload §6 anchors: ` | `test_brief_verbatim_full.sh` | `n1b_missing_audit: rc=…` · `n1b_nested: rc=…` |
| M2 | ` 가 payload §6 에 없다 — payload §6 은 원문 전량이다` → ` 가 payload §6 에서 빠졌다 — payload §6 은 원문 전량이다` | `test_check_brief.sh` | `U2-T3: audit 에만 있는 S2 가 안 잡힌다: …` |
| M3 | `원문 번호가 빠졌다: ` → `원문 번호가 비었다: ` | `test_check_brief.sh` | `U2-T3: payload §6 번호 빠짐이 안 잡힌다: …` |

양성 대조: 변이 전 커밋 상태에서 두 테스트가 `rc=0` 이었다(Step 6). 어느 변이에서도 기대한 줄이 붉어지지 않으면 멈추고 보고한다. 결과(변이마다 붉어진 줄)를 결과 파일에 적는다.

---

### Task 3: RC122 — 세션 번호 못 구한 줄의 틀린 구절 빼기

**AC:** AC4 · AC11

**Files:**
- Modify: `plugins/spec-distill/scripts/state_path.py` — `session_id unresolved` 를 내는 `print`

**Interfaces:** 없음.

- [ ] **Step 1: 고치기 전에 닿는 테스트를 돌려 둔다**

고르는 법의 꼴로 `-e state_path.py` 를 고른 것(계획을 쓴 때 28개) + `plugins/spec-distill/tests/test_conductor_ledger.py` · `plugins/spec-distill/tests/test_conductor_note.py`.
Expected: 모두 `rc=0`. 이 글자를 무는 확인은 없다 — 남는 글자 `session_id unresolved` 의 부재를 보는 확인 둘(`test_conductor_ledger.py` · `test_conductor_note.py`)만 있다.

- [ ] **Step 2: `, hook output retained` 만 지운다**

고친 뒤의 글 전체:

```python
        print(
            "[spec-distill] session_id unresolved (env+payload empty) — "
            "state write skipped",
            file=sys.stderr,
        )
```

내는 줄: `[spec-distill] session_id unresolved (env+payload empty) — state write skipped`

- [ ] **Step 3: 같은 테스트를 돌린다**

Expected: Step 1 과 같다. 이어 `plugins/spec-distill/tests/test_legacy_literals.sh` 도 `rc=0`.

- [ ] **Step 4: 커밋한다**

```bash
git add plugins/spec-distill/scripts/state_path.py
git commit -m "fix(spec-distill): 세션 번호를 못 구한 줄에서 없는 훅을 말하는 구절을 뺀다" -- plugins/spec-distill/scripts/state_path.py
```

---

### Task 4: RC100 — 종료 2 사유 목록을 코드 차례로

**AC:** AC5 · AC11

**Files:**
- Modify: `plugins/spec-distill/scripts/build_brief_bundle.py` — 머리말 `exit:` 의 종료 2 목록
- Modify: `plugins/spec-distill/skills/reviewing-brief/SKILL.md` — `blob_rc == 2` 뒤 괄호
- Test: `plugins/spec-distill/tests/test_handover_repairs.sh` — 「종료 2 목록: 결과물 리뷰 skill 의 종료 2 사유가 이 차례다」 줄

**Interfaces:** 없음. 바뀌는 것은 「찾지 못했는데 `--raw-audit` 를 받음」 의 자리 하나다 — 「원자료를 찾았는데 `--raw-audit` 없음」 앞으로. 다른 낱말과 차례는 그대로다.

- [ ] **Step 1: 테스트의 기대 글자를 새 차례로 바꾼다**

고친 뒤의 줄 전체(`# Ruling:` 주석은 그대로 둔다):

```bash
has "$RB" '상태 파일을 읽지 못함 · 찾지 못했는데 `--raw-audit` 를 받음 · 원자료를 찾았는데 `--raw-audit` 없음 · `--raw-audit` 가 이 컨텍스트 쌓기' "종료 2 목록: 결과물 리뷰 skill 의 종료 2 사유가 이 차례다 — 상태 파일을 읽지 못함 · 찾지 못했는데 --raw-audit 를 받음 · 원자료를 찾았는데 --raw-audit 없음 · --raw-audit 가 …"  # Ruling: 옛 문장 그대로 — 「이 컨텍스트 쌓기」 을 다른 테스트가 물지 않는다
```

- [ ] **Step 2: 그 테스트가 실패하는지 본다**

Run: `run-tests.sh <임시 폴더> plugins/spec-distill/tests/test_handover_repairs.sh`
Expected: `rc=1`, `✗ 종료 2 목록: 결과물 리뷰 skill 의 종료 2 사유가 이 차례다 — … — 없다: «…»` 한 줄만 붉다.

- [ ] **Step 3: SKILL 의 괄호를 새 차례로**

괄호 안 해당 조각의 고친 뒤 글(앞뒤 글자는 그대로):

```
· 상태 파일을 읽지 못함 · 찾지 못했는데 `--raw-audit` 를 받음 · 원자료를 찾았는데 `--raw-audit` 없음 · `--raw-audit` 가 이 컨텍스트 쌓기의 framing 기록 파일이 아님 · framing 기록 파일을 읽지 못함 ·
```

- [ ] **Step 4: 스크립트 머리말을 같은 차례로**

고친 뒤의 두 줄(그 위 `exit: 0 정상 / 2 …audit §6 없음 ·` 줄과 아래 `payload · audit §6 사본 …` 줄은 그대로):

```
상태 파일을 읽지 못함 · 찾지 못했는데 `--raw-audit` 를 받음 · 원자료를 찾았는데 `--raw-audit` 없음 ·
`--raw-audit` 가 이 컨텍스트 쌓기의 framing 기록 파일이 아님 · framing 기록 파일을 읽지 못함 · framing 기록의 절 구조가 어긋남 ·
```

- [ ] **Step 5: 닿는 테스트를 돌린다**

고르는 법의 꼴로 `-e build_brief_bundle.py -e reviewing-brief/SKILL.md` 를 고른 것(계획을 쓴 때 39개 — `test_handover_repairs.sh` 를 포함한다) + `plugins/spec-distill/tests/test_legacy_literals.sh`.
Expected: 모두 `rc=0`.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/scripts/build_brief_bundle.py plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/tests/test_handover_repairs.sh
git commit -m "fix(spec-distill): 번들 조립기의 종료 2 사유 목록을 코드가 가르는 차례로 맞춘다" -- plugins/spec-distill/scripts/build_brief_bundle.py plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/tests/test_handover_repairs.sh
```

---

### Task 5: RC85 — `check-path` 블록 둘을 함수 하나로

**AC:** AC6 · AC9(RC84 가 가리킨 내부 오류 갈래는 자리만 옮긴다) · AC11

**Files:**
- Modify: `plugins/spec-distill/scripts/roadmap_draft_entry.py` — 결과물 자리 블록(`legacy_names.SETTING_KEY` 로 부르는 것) · 로드맵 폴더 꼴 블록(`"roadmaps_dir"` 로 부르는 것). `path-inside` 블록은 거절 판정이 달라(0 아닌 모든 코드) 묶지 않는다.

**Interfaces:**
- Produces: `_check_path(key: str, path: str, top: str) -> str` — 모듈 수준, `_last_said` 바로 아래. `_run_err([sys.executable, str(HERE / "repo_defaults.py"), "check-path", key, path, "--root", top])` 를 부른다. 종료 0 이면 `""`, 종료 3 이면 `_last_said(err) or "repo_defaults.py check-path 가 사유 없이 거절했다"`, 그 밖이면 `raise InternalError("repo_defaults.py check-path 가 판정하지 못했다 (rc %d): %s" % (rc, err.strip()))`. 쓰는 함수는 있는 `_run_err` · `_last_said` 그대로다(설계 「있는 것 검토」).

- [ ] **Step 1: 고치기 전의 통과 수를 적어 둔다**

Run: `run-tests.sh <임시 폴더> plugins/spec-distill/tests/test_roadmap_draft_entry.py` 를 돌리고 로그의 `Ran <N> tests` 와 `OK` 줄을 결과 파일에 적는다.
Expected: `rc=0`.

- [ ] **Step 2: `_check_path` 를 만들고 두 블록이 부르게 한다**

결과물 자리 블록의 고친 뒤 글:

```python
    why = _check_path(legacy_names.SETTING_KEY, given, top)
    if why:
        stops.append("결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: %s" % why)
```

로드맵 폴더 꼴 블록의 `else:` 아래 고친 뒤 글:

```python
            else:
                form = _check_path("roadmaps_dir", os.path.join(top, os.path.dirname(rel)), top)
```

두 멈춤 줄 앞머리(E5 가 넓힌 것)의 글자는 그대로다. 함수의 docstring 은 한 줄로 반환 셋(빈 글 · 사유 · 예외)을 적는다.

- [ ] **Step 3: 같은 테스트를 돌려 통과 수를 견준다**

Run: Step 1 과 같다.
Expected: `rc=0`, `Ran <N> tests` 의 N 이 Step 1 과 같다(설계 AC6).

- [ ] **Step 4: 닿는 나머지 테스트를 돌린다**

`plugins/spec-distill/tests/test_roadmap_draft_skill.sh` · `plugins/spec-distill/tests/test_legacy_literals.sh`.
Expected: 둘 다 `rc=0`.

- [ ] **Step 5: 테스트가 닿지 않는 두 갈래를 나란히 읽어 견준다(설계 Verification Plan — 확인을 더하지 않는다)**

```bash
for s in 'repo_defaults.py check-path 가 판정하지 못했다 (rc %d): %s' 'repo_defaults.py check-path 가 사유 없이 거절했다' '"check-path"'; do
  echo "$s: 전 $(git show HEAD:plugins/spec-distill/scripts/roadmap_draft_entry.py | grep -c -F -- "$s") · 뒤 $(grep -c -F -- "$s" plugins/spec-distill/scripts/roadmap_draft_entry.py)"
done
git diff HEAD -- plugins/spec-distill/scripts/roadmap_draft_entry.py
```

Expected: 셋 다 `전 2 · 뒤 1`. diff 를 읽어 두 블록의 옛 갈래(종료 3 이 아닌 0 아닌 코드 → 같은 글자의 `InternalError` · 사유 줄 없는 종료 3 → 같은 대신 글)가 함수 안에 같은 글자 · 같은 예외로 있는지, `path-inside` 블록이 바뀌지 않았는지 본다. 결과(견준 것과 판정)를 결과 파일에 적는다.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/scripts/roadmap_draft_entry.py
git commit -m "refactor(spec-distill): 로드맵 잡기 진입의 check-path 블록 둘을 함수 하나로 묶는다" -- plugins/spec-distill/scripts/roadmap_draft_entry.py
```

---

### Task 6: RC104 — 끄기 표 「대신」 칸

**AC:** AC3 · AC11

**Files:**
- Modify: `plugins/project-init/switches.md` · `plugins/project-init/README.md` — `DEVBREW_SKIP_HOOKS=project-init:post-tool-use` 행의 「대신」 칸

**Interfaces:** 없음. `entry_preflight.py` 가 `switches.md` 의 이 칸을 은퇴 이름을 켠 사용자의 진입 화면 `대신:` 줄로 낸다 — 코드는 그대로다.

- [ ] **Step 1: 두 파일의 칸을 같은 글자로 고친다**

두 파일에서 고친 뒤의 칸 전체:

```
플러그인 끄기, 또는 설정의 `disableAllHooks`(모든 플러그인의 훅과 설정에 직접 적은 훅이 함께 꺼진다)
```

project-init `CHANGELOG.md` 의 이력 줄에 남은 옛 글자는 이력이라 고치지 않는다.

- [ ] **Step 2: 닿는 테스트를 돌린다**

고르는 법의 꼴로 `-e switches.md -e project-init/README.md` 를 고른 것(계획을 쓴 때 7개 — `shared/tests/test_switch_tables.sh` 를 포함한다).
Expected: 모두 `rc=0`. `test_switch_tables.sh` 절 C(두 표가 같다)가 통과한다.

- [ ] **Step 3: 커밋한다**

```bash
git add plugins/project-init/switches.md plugins/project-init/README.md
git commit -m "fix(project-init): 은퇴한 끄기 이름의 대신 칸이 disableAllHooks 의 범위를 바로 말한다" -- plugins/project-init/switches.md plugins/project-init/README.md
```

---

### Task 7: RC31 — 부르는 곳 없는 `roadmap_folder_name` 지우기

**AC:** AC7 · AC11

**Files:**
- Modify: `shared/settings/legacy_names.py` — `roadmap_folder_name` 정의(함수 전체와 뒤 빈 줄 둘 가운데 하나 — 위아래 함수 사이 빈 줄은 둘로 남긴다)
- Modify: `plugins/spec-distill/tests/test_legacy_names.py` — `test_names` 의 `L.roadmap_folder_name(…)` 단언 세 줄
- Modify: `docs/removed-tests.md` — `## 항목` 끝에 한 줄

**Interfaces:** 없음. `CONTEXT_TAIL` · `OLD_TAIL` 은 다른 곳이 계속 쓰므로 남는다.

- [ ] **Step 1: 테스트의 세 줄을 지운다**

지우는 줄:

```python
        self.assertEqual(L.roadmap_folder_name("2026-01-01-ab-brief-context.md"), "2026-01-01-ab-brief")
        self.assertEqual(L.roadmap_folder_name("2026-01-01-ab-interview.md"), "2026-01-01-ab")
        self.assertIsNone(L.roadmap_folder_name("2026-01-01-ab.md"))
```

- [ ] **Step 2: 함수를 지운다**

- [ ] **Step 3: 부르는 곳이 남지 않았는지 찾는다**

Run: `git grep -n roadmap_folder_name -- plugins shared tools`
Expected: 아무것도 나오지 않는다(설계 AC7).

- [ ] **Step 4: 지운 확인을 기록한다**

`docs/removed-tests.md` 의 `## 항목` 맨 끝에 한 줄(그 파일이 정한 꼴). `<지운 날>` 은 커밋하는 날, PR 번호는 PR 을 연 뒤 리더가 채운다 — 그때까지 `PR #<번호>` 그대로 둔다.

```
- <지운 날> · plugins/spec-distill/tests/test_legacy_names.py `test_names` 의 `roadmap_folder_name` 단언 세 줄 · 지키던 것: 결과물 파일 이름에서 로드맵 폴더 이름을 뽑는 함수의 세 사례(새 꼬리 · 옛 꼬리 · 꼬리 없음) · 판정: 「값 대비 비용」 의 어느 줄에도 들지 않는다 — 지키던 대상(함수)을 지운다 · 지금 지키는 것: 없음 — 받아들임(함수가 사라져 지킬 동작이 없다) · PR #<번호>
```

- [ ] **Step 5: 닿는 테스트를 돌린다**

고르는 법의 꼴로 `-e legacy_names.py -e removed-tests.md` 를 고른 것(계획을 쓴 때 13개 — `test_legacy_names.py` · `test_legacy_literals.sh` 를 포함한다).
Expected: 모두 `rc=0`.

- [ ] **Step 6: 커밋한다**

```bash
git add shared/settings/legacy_names.py plugins/spec-distill/tests/test_legacy_names.py docs/removed-tests.md
git commit -m "refactor(spec-distill): 부르는 곳 없는 roadmap_folder_name 과 그 확인 세 줄을 지운다" -- shared/settings/legacy_names.py plugins/spec-distill/tests/test_legacy_names.py docs/removed-tests.md
```

---

### Task 8: 판 · CHANGELOG

**AC:** AC8

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md`
- Modify: `plugins/project-init/.claude-plugin/plugin.json` · `plugins/project-init/CHANGELOG.md`

**Interfaces:** 없음.

- [ ] **Step 1: 판 번호를 정한다**

플러그인마다 `git show origin/main:plugins/<X>/.claude-plugin/plugin.json` 의 `version` 에서 patch 를 하나 올린다(계획을 쓴 때라면 12.17.2 · 19.6.2 · 6.2.1). 이 브랜치의 `plugin.json` 판이 `origin/main` 과 다르면 그 사실을 결과 파일에 적고 `origin/main` 을 기준으로 한다.

- [ ] **Step 2: 세 `plugin.json` 의 `version` 을 고친다**

- [ ] **Step 3: CHANGELOG 항목을 하나씩 더한다(맨 위 항목 위에, 각 파일의 꼴대로)**

`<판>` 은 Step 1 의 값, `<날짜>` 는 커밋하는 날.

spec-distill:

```markdown
## [<판>] — <날짜>

호출 이름(slash 명령 · skill 이름)은 그대로다. 종료 코드의 뜻도 그대로다.

### Fixed
- 구조 게이트(`check_brief.py`)가 내는 글에서 번호 꼬리표(`N1a` · `N1b` · `N2` · `#13`)를 뗐다. 원문 전량 거부 말은 앞머리 `N1b — ` 없이 사유로 바로 시작한다(예: 「audit §6 의 S2 가 payload §6 에 없다 — payload §6 은 원문 전량이다 (payload §6 앵커: …)」). §6 경계 거부 말의 끝 괄호와 웹 끔 알림에서도 꼬리표만 빠졌고 나머지 글자는 그대로다.
- 세션 번호를 구하지 못했을 때의 stderr 한 줄에서 이제 없는 훅을 말하던 `, hook output retained` 를 지웠다 — 「[spec-distill] session_id unresolved (env+payload empty) — state write skipped」.
- 그 밖에 모델만 읽는 글과 코드를 정리했다(화면 변화 없음) — 압축 규약의 번호 괄호를 뗐고, 결과물 리뷰 번들 조립기의 종료 2 사유 목록을 코드가 가르는 차례로 맞췄고, 로드맵 잡기 진입의 같은 꼴 검사 두 곳을 한 함수로 묶었고, 부르는 곳 없는 함수(`roadmap_folder_name`)를 지웠다.
```

quality-gates:

```markdown
## [<판>] — <날짜>

### Removed
- 동작 변화 없음 — 공유 설정 파일에서 부르는 곳 없는 함수를 지웠다.
```

project-init:

```markdown
## [<판>] — <날짜>

### Fixed
- 은퇴한 끄기 이름(`DEVBREW_SKIP_HOOKS=project-init:post-tool-use` · `…:PostToolUse`)의 「대신」 칸이 `disableAllHooks` 가 끄는 범위를 바로 말한다 — 「(모든 플러그인의 훅과 설정에 직접 적은 훅이 함께 꺼진다)」. 은퇴한 이름을 켠 사용자의 진입 화면 `대신:` 줄과 README 표가 같은 글자로 바뀐다.
```

- [ ] **Step 4: 판 · CHANGELOG 확인을 돌린다**

Run: `run-tests.sh <임시 폴더> shared/tests/test_changelog_integrity.sh shared/tests/test_version_bump_merge.sh`
Expected: 둘 다 `rc=0`.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/project-init/.claude-plugin/plugin.json plugins/project-init/CHANGELOG.md
git commit -m "chore(release): spec-distill · quality-gates · project-init 판을 patch 로 올린다" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/project-init/.claude-plugin/plugin.json plugins/project-init/CHANGELOG.md
```

---

### Task 9: PR 본문 초안

**AC:** AC9(닫는 스물하나의 처분 표)

**Files:**
- Create(git 이 추적하지 않는 파일): 리더가 과제 글로 준 결과 폴더의 `pr-body-draft.md`

**Interfaces:** 없음. 알리는 일(다른 로드맵의 지휘 세션 · 열린 PR)은 리더가 한다 — 이 과제는 표만 채운다.

- [ ] **Step 1: 고친 것 표를 쓴다**

칸: 번호 · 자리(파일) · 고친 꼴 · 보이는 변화 · 커밋. 행은 설계 §2 의 여덟(RC42 · RC43 · RC104 · RC122 · RC100 스크립트 · RC100 skill · RC85 · RC31)이고 «보이는 변화» 칸은 설계 §2 표의 글자를 옮긴다.

- [ ] **Step 2: 처분 표를 쓴다**

설계 `## 미룸` 표의 열여덟 행(항목 스물하나)을 그대로 옮긴다 — 항목 · 이유 · 받는 곳.

- [ ] **Step 3: 지우는 확인의 승인 표를 그대로 싣는다**

설계 「테스트할 자리」 아래 「지우는 확인의 승인 표」(다섯 칸 · 한 행)를 글자 그대로 옮기고, 그 위에 「사용자가 설계 승인과 함께 승인했다(2026-12-12)」 를 적는다. `docs/removed-tests.md` 에 남긴 줄의 PR 번호는 PR 을 연 뒤 리더가 채운다고 적는다.

- [ ] **Step 4: `## 알린 곳` 절을 쓴다**

칸: 바꾼 파일 · 한 일 · 알릴 곳. 바꾼 파일마다 한 행. 「알릴 곳」 은 설계 §4 의 셋 — 열린 PR(Task 1 Step 2 의 겹침) · 「뻔한 장단점 글」 로드맵(폴더 예약) · 「지휘 맥락 경제」 로드맵(spec-distill CHANGELOG 예약) — 가운데 그 파일에 닿는 것. 「한 일」 칸은 비워 두고 리더가 알린 뒤 채운다고 적는다.

- [ ] **Step 5: `## 미룸` 표가 그대로인지 본다**

리뷰 후속으로 미룬 것이 생겼으면(마지막 전체 리뷰 뒤) 설계 `## 미룸` 표에 행(항목 · 이유 · 받는 곳)으로 올리고 커밋한다 — 아니면 할 일 없음.

---

## 마지막 전체 리뷰

고른 실행 방식의 마지막 전체 리뷰(브랜치 전체)에 아래를 그대로 싣는다.

**설계 `## Acceptance Criteria` 의 AC 목록(글자 그대로):**

- AC1 — RC42: `check_brief.py` 가 내는 글자에 `N1a` · `N1b` · `N2` · `#13` 꼬리표가 없다. 그 세 자리의 나머지 글자는 고치기 전과 같다. 그 글자를 보던 확인들은 꼬리표 없는 글자로 통과하고, 거부를 가리는 힘(그 거부가 아니면 실패한다)을 잃지 않는다.
- AC2 — RC43: `compression.md` 의 그 문장에 번호 괄호 셋이 없고 문장의 나머지는 같다.
- AC3 — RC104: `switches.md` 와 project-init README 의 그 칸이 「(모든 플러그인의 훅과 설정에 직접 적은 훅이 함께 꺼진다)」 다. 두 표가 같은지 보는 확인이 통과한다.
- AC4 — RC122: `state_path.py` 의 그 줄에 `hook output retained` 가 없고 나머지 글자는 같다.
- AC5 — RC100: `build_brief_bundle.py` 머리말과 `reviewing-brief/SKILL.md` 의 목록에서 「찾지 못했는데 `--raw-audit` 를 받음」 이 「원자료를 찾았는데 `--raw-audit` 없음」 앞에 온다. 목록의 다른 낱말과 차례는 같다. 그 차례를 무는 확인이 새 글자로 통과한다.
- AC6 — RC85: `roadmap_draft_entry.py` 의 `check-path` 호출 블록 둘이 한 함수를 부른다. 그 스크립트의 출력 글자 · 종료 코드가 고치기 전과 같다 — `test_roadmap_draft_entry.py` 의 통과 수가 같다.
- AC7 — RC31: `roadmap_folder_name` 이 플러그인과 공유 폴더의 코드 · 테스트에 없다.
- AC8 — 판: spec-distill · quality-gates · project-init 의 판이 이 PR 에서 한 번씩 오르고 CHANGELOG 항목이 하나씩 있다(§5 의 꼴).
- AC9 — 닫는 스물하나: `## 미룸` 표에 이유와 함께 있다. 남아 있는 열다섯이 가리킨 글자와 동작은 이 PR 에서 달라지지 않는다 — RC85 가 묶는 블록 안의 내부 오류 갈래(RC84 가 가리킨 줄)는 자리만 옮겨지고 글자와 예외는 같다.
- AC10 — 이 PR 은 새 테스트 파일 · 새 확인 · 새 알림 · 새 화면 글 지시를 더하지 않는다.
- AC11 — 고친 파일을 읽는 테스트가 통과한다.

**리뷰어에게 묻는 것:**

1. AC 마다 한 줄 — `AC1: 구현됨 — <근거>` 꼴. 판정은 `구현됨` · `미룸` · `빠짐` 가운데 하나다.
2. 설계 `## 있는 것 검토` 절이 고른 것을 실제로 썼는가 — RC100 이 `raw_source_block` 의 차례를 따랐는가(새 목록을 만들지 않았는가) · RC85 의 함수가 `_last_said` · `_run_err` 를 그대로 부르는가 · RC104 가 `test_switch_tables.sh` 절 C 를 그대로 두었는가. 같은 것을 다시 만든 자리가 있으면 적는다.
3. 이 계획이 쓴 테스트 기대 글자(Task 2 · Task 4)는 계획이 정한 것이다(plan-mandated) — 그 글자가 거부 · 차례를 실제로 가리는지 따로 본다.

**보고를 적는 곳:** 리뷰의 AC 보고를 리더가 과제 글로 준 결과 폴더의 git 이 추적하지 않는 파일(`final-review-ac.md`)에 적는다. `미룸` · `빠짐` 과 리뷰 후속으로 미룬 것은 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다(Task 9 Step 5).

**PR 을 만들기 전에:**

```bash
python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/e6-script-repairs/docs/superpowers/specs/2026-12-12-issue-337-script-repairs-design.md <final-review-ac.md 경로>
```

나온 경고를 사용자에게 보인다(리더를 거쳐).
