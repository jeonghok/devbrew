# 글 수리 — 지시문 · 문서 · 템플릿 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 이슈 #337 의 글 항목 서른셋 가운데 스물둘을 설계가 정한 꼴대로 고치고, 열하나의 처분을 PR 본문과 설계문서 `## 미룸` 표에 남긴다.

**Architecture:** 더하지 않고 빼는 쪽이 기본이다. 더하는 것은 셋뿐이다 — 원자료를 찾는 셸 줄이 실패할 때 잡힌 줄을 찍는 한 줄(RC73 · RC74) · spec-review 진입의 멈춤 문장 하나(RC106) · 문서에 빠진 설명(RC70 · RC71 · RC107 · RC195). 스크립트는 멈춤 줄 앞머리 두 곳의 글자만 바꾸고 판정 · 종료 코드는 그대로 둔다. RC119 는 seed 를 다루는 펜스들이 모두 앞에 이어 붙이는 `## 상태` 블록에 레포 꼭대기로 옮기는 한 줄을 둔다.

**Tech Stack:** Markdown(skill · reference · README), bash 펜스(bash 3.2 와 zsh 에서 돈다), Python 3(`roadmap_draft_entry.py` · unittest), bash 셸 테스트(`shared/tests/assert.sh`).

**Spec:** `docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md`

## Global Constraints

- **구현 시작의 문.** 막는 PR 다섯(#391 · #385 · #374 · #370 · #384)이 모두 머지되거나 닫힌 뒤에 시작한다(설계 §6). 2026-12-06 계획을 쓸 때 #384 만 머지됐다. 일부만 끝났으면 기다린다 — PR 을 나누지 않는다.
- **자리는 글로 찾는다.** 아래 과제의 자리는 «그 줄의 구절»로 가리킨다. 설계와 이 계획의 줄 번호는 `25ebb0df1` 기준이라 구현 때는 밀려 있다. 막던 PR 이 그 줄을 다른 꼴로 바꿨으면 바뀐 꼴에서 결함이 남았는지 본다. 이미 고쳐졌거나 대상이 사라진 항목은 고치지 않고 Task 8 에서 설계문서 `## 미룸` 표에 처분을 적는다. 비슷한 다른 글을 대신 골라 고치지 않는다.
- **글자 그대로 쓰는 둘.** 사용자가 글자를 보고 정했다 — 멈춤 줄 앞머리 `결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: ` · `결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: `.
- **나머지 문장.** 이 계획의 «고친 뒤» 문장을 글자 그대로 쓴다. 문장을 새로 짓지 않는다. 막던 PR 이 앞뒤 글을 바꿔 그대로 들어가지 않으면 고치지 말고 멈춰 보고한다.
- **더하지 않는다.** 알림 문장 · 분기 · 검사를 새로 만들지 않는다. 더해야만 고칠 수 있는 자리를 만나면 고치지 않고 멈춰 보고한다(설계 「되돌아오는 길」).
- **고치지 않는 것.** agent 정의 · 리뷰어 프로필 · `reviewing-brief/SKILL.md` · `references/compression.md` · `templates/interview-brief-template.md` · `plugins/project-init/switches.md` · project-init 의 판 · E6 에 넘긴 RC43 · RC100 · RC104 · 처분 열하나.
- **확인 바꾸기의 한도(AC10).** 기대 글자를 바꾸는 확인은 `test_roadmap_draft_entry.py` 의 상수 둘(`INTENT_STOP` · `FORM`)과 RC179 의 문장을 무는 줄(둘까지)뿐이다. 확인을 지우거나 줄이지 않는다. 그 밖의 확인이 깨지면 고치지 말고 멈춰 보고한다. 더하는 확인은 「테스트할 자리」 표와 AC2 · AC3 · AC7 이 재는 동작뿐이다(Task 2 · 3 · 4 · 5).
- **그대로 통과해야 하는 확인.** `test_handover_repairs.sh` 가 무는 STOP 행의 두 구절(`로드맵 경로나 자리면 결과물 쪽 결함` · ``번호와 같이 `## 되돌아가는 길` 의 둘째 갈래대로 길 둘을 보인다``) · `shared/tests/test_switch_tables.sh` 가 무는 진입 공통 문장 · `test_stage_prose_trim.sh` 의 `경고 원장에 남지 않는다` 와 ``경로에 공백이 있으면 새 `/spec-distill:context-build` 줄을 보이지 않고`` · `test_research_agents_frontmatter.sh` 의 `dispatch 가 실패 · 거부돼도 그 오류 원문을 같은 블록 꼴로 남긴다` · `test_request_framing_entry.sh` 가 줄째 무는 커밋 블록의 `git add -- "$AUDIT" "$SEED"` 와 `git commit -q --only -m 'docs(intent): <topic> intent seed + audit' -- "$AUDIT" "$SEED"` · `test_ledger_root.sh` 가 세는 맨 `state-root --ensure` 호출 하나.
- **RC64 의 줄.** 구절 `경고 원장에 남지 않는다` 와 `` `handoff` `` · `` `raw-source` ``(백틱 그대로)를 한 줄에 둔다(E7 둘째 PR 의 확인이 백틱까지 찾는다).
- **셸 테스트.** bash 3.2(`/bin/bash`)에서 돈다. `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 감싼다. 새 테스트 파일은 만들지 않는다. 테스트 명령에 `LC_ALL` 을 붙이지 않는다. 손으로 쓴 `\uXXXX` 로 한글을 넣지 않는다.
- **닿는 시험만.** 과제마다 Task 1 의 고르개(`$TMPDIR/e5-touched.sh`)로 고친 파일을 이름으로 읽는 테스트와 그 과제가 덧붙여 이름 댄 테스트만 돌린다. 전체 스위트는 구현 과제에 넣지 않는다 — 지휘자의 머지 전 대조가 한 번 돈다. 꼭 돌려야 하면 지휘자가 준 잠금 줄로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner <지휘자가 준 이름> --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'`(기다림은 줄이고, 못 잡으면 주인 · 잡은 시각을 보고).
- **git.** 커밋은 pathspec(`git add -- <경로>` · `git commit -q --only -m … -- <경로>`). `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git · 공유 임시 폴더 glob 삭제 금지. 커밋 설명은 한국어, `type(scope)` 는 영어. 커밋 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` 와 트레일러 `Spec: docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md`.
- **판.** spec-distill 만 한 번 올린다(Task 7). project-init 은 README 만 바뀌어 올리지 않는다.

## Review Focus

- **설정이 깨진 레포의 로드맵 잡기 진입** — `.devbrew.md` 에 모르는 키가 있으면 두 멈춤 줄이 모두 새 앞머리로 설정 사유를 싣고, STOP 행 규칙대로 길 둘이 보이지 않아야 한다. Task 2 의 `test_config_error_carries_widened_prefixes` 가 앞머리를 문다(모델이 길 둘을 빼는지는 재지 못한다).
- **원자료 판결이 LOST 인 로드맵 PR · 끝내기 커밋** — 판결 줄이 화면에 나오고 PR 열기 · 손 목록은 고치기 전과 같아야 한다. Task 3.
- **상태 파일이 깨져 `locate` 가 표준 오류로 실패하는 경우** — 오류 줄이 화면에 나오고 흐름은 같아야 한다. Task 3.
- **레포 하위 폴더에서 연 요청 정리 세션** — seed · 기록 파일 절대경로 · 커밋 · 구조 검사가 레포 꼭대기 기준이어야 한다. Task 4.
- **원자료를 찾은(FOUND) · 원자료 없는(NO-FRAMING) 정상 길** — `locate` 줄을 찍지 않아야 한다. Task 3 의 성공 길 확인.

## 마지막 전체 리뷰에 싣는 것

고른 실행 방식(subagent-driven 의 마지막 브랜치 리뷰 · native 의 마지막 리뷰)의 리뷰어에게 아래를 그대로 싣는다.

- 설계문서 `## Acceptance Criteria` 의 AC1–AC15 원문 전부.
- 지시: 「AC 마다 한 줄씩 `AC1: 구현됨 — <근거>` 꼴로 보고한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다.」
- 지시: 「설계문서 `## 있는 것 검토` 절이 고른 것(원자료 경로의 링크 검사를 더하지 않음 · `rc=0; … || rc=$?` 꼴의 종료 코드 받기 · `git rev-parse --show-toplevel` · 복귀 문장을 가리키기 · 재결정 기록 세 칸)을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 본다.」
- 지시: 「고친 문장이 이 계획의 «고친 뒤» 문장과 글자로 같은지 본다.」
- 이 계획의 Global Constraints 의 잠금 줄과 경로(리뷰어가 전체 스위트를 돌려야 할 때).
- 리뷰 보고는 git 이 추적하지 않는 `$TMPDIR/e5-final-review.md` 에 쓴다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. PR 을 만들기 전에 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/.claude/worktrees/e5-prose-repairs/docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md "$TMPDIR/e5-final-review.md"` 를 돌려 경고를 사용자에게 보인다.

---

### Task 1: 구현 시작 때의 다시 확인

설계 §6 과 Handoff Context 「계획의 첫 과제가 볼 것」 을 본다. 하나라도 계획과 다르면 고치지 않고 멈춰 보고한다(AC14).

**Files:**
- Create(추적하지 않음): `$TMPDIR/e5-touched.sh` · `$TMPDIR/e5-recheck.md` · `$TMPDIR/e5-baseline.txt`

**Interfaces:**
- Produces: `bash "$TMPDIR/e5-touched.sh" <키…>` — 레포 꼭대기에서 `plugins/*/tests` · `shared/tests` · `tools` 의 `test_*.sh` · `test_*.py` 가운데 키(경로 꼬리 글자)를 하나라도 담은 파일과, 키 자리에 테스트 파일 이름을 직접 준 것을 돌려 한 줄씩 `<rc> <실패 줄 수> <파일>` 을 낸다. 뒤 과제가 모두 이것으로 닿는 시험을 돈다.
- Produces: `$TMPDIR/e5-recheck.md` — PR 본문의 「다시 확인」 절이 된다(Task 8).

- [ ] **Step 1: 고르개를 만든다**

`$TMPDIR/e5-touched.sh`(실행 비트):

```bash
#!/bin/bash
# e5-touched.sh <키…> — 키를 글자로 담은 테스트(키가 test_ 로 시작하는 파일 이름이면 그 파일)를 돌린다
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
L="$TMPDIR/e5-touched.list"
git ls-files -- 'plugins/*/tests/test_*.sh' 'plugins/*/tests/test_*.py' 'shared/tests/test_*.sh' 'shared/tests/test_*.py' 'tools/*test_*.sh' 'tools/*test_*.py' > "$L.all"
: > "$L"
for key in "$@"; do
  case "$key" in
    test_*) grep -E "/${key}\$" "$L.all" >> "$L" ;;
    *) while IFS= read -r f; do grep -qF -- "$key" "$f" && printf '%s\n' "$f" >> "$L"; done < "$L.all" ;;
  esac
done
sort -u "$L" -o "$L"
while IFS= read -r f; do
  case "$f" in
    *.py) out="$(PYTHONDONTWRITEBYTECODE=1 python3 "$f" 2>&1)"; rc=$? ;;
    *) out="$(PYTHONDONTWRITEBYTECODE=1 bash "$f" 2>&1)"; rc=$? ;;
  esac
  n="$(printf '%s\n' "$out" | grep -cE '^ *✗ |^ *FAIL: |^FAIL: |^ERROR: ' || true)"
  printf '%s %s %s\n' "$rc" "$n" "$f"
done < "$L"
```

- [ ] **Step 2: 고르개의 양성 대조**

Run: `bash "$TMPDIR/e5-touched.sh" test_roadmap_draft_entry.py`
Expected: `0 0 plugins/spec-distill/tests/test_roadmap_draft_entry.py` 한 줄. 줄이 없으면 고르개가 깨진 것이다 — 고친 뒤 다시 본다.

- [ ] **Step 3: 막는 PR 다섯의 상태**

Run: `gh pr view <번호> --json state,mergedAt -q '.state'` 를 391 · 385 · 374 · 370 · 384 에 하나씩.
Expected: 모두 `MERGED` 또는 `CLOSED`. 하나라도 `OPEN` 이면 멈춘다.

- [ ] **Step 4: 새 열린 PR 과의 겹침**

이 에픽이 바꾸는 파일 목록을 `$TMPDIR/e5-files.txt` 에 한 줄씩 쓴다 — 설계 `## Files to Modify` 의 파일과 `plugins/spec-distill/tests/test_finish_pr_merge.sh` · `plugins/spec-distill/tests/test_finish_commit_roadmap.sh` · `plugins/spec-distill/tests/test_ledger_wiring.sh`. 열린 PR 마다 `git diff --name-only origin/main...origin/<브랜치> > "$TMPDIR/e5-pr.txt"` 를 쓰고 `grep -F -x -f "$TMPDIR/e5-files.txt" "$TMPDIR/e5-pr.txt"` 로 견준다. 「겹침 없음」 을 말하기 전에 `grep -F -x -f "$TMPDIR/e5-files.txt" "$TMPDIR/e5-files.txt" | wc -l` 이 목록 줄 수와 같은지(양성 대조) 본다.
Expected: 겹치는 PR 이 있으면 PR 과 파일을 적고 멈춘다 — 지휘자가 항목마다 사용자에게 묻는다(설계 §6 둘째 줄). 계획을 쓴 2026-12-06 에는 #398(intent-sync SKILL · `test_ledger_wiring.sh`) · #397(intent-sync SKILL) · #396(README · `dependencies.md` · `conductor-dispatch.md` · epic-conductor SKILL)이 겹쳤다.

- [ ] **Step 5: 스물두 자리를 글로 다시 찾는다**

아래 표의 «찾는 글»을 `grep -nF` 로 찾아 자리마다 남아 있음 · 이미 고쳐짐 · 대상이 바뀜 가운데 하나를 `$TMPDIR/e5-recheck.md` 에 적는다.

| 항목 | 파일 | 찾는 글 |
|---|---|---|
| §2 앞머리 | `plugins/spec-distill/scripts/roadmap_draft_entry.py` | `결과물이 의도 폴더 바로 아래가 아니다: ` · `결과물 §7 의 로드맵 자리가 꼴에 맞지 않다: ` |
| §2 STOP 행 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | `그 사유만 보이고 멈춘다 — 길 둘은 보이지 않는다` |
| §2 둘째 갈래 | 같은 파일 | `커밋 전 검사를 거치지 않은 옛 결과물 등): 결과물을 고치지 않고 그 사실을 보이고 멈춘다.` |
| RC73 | `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | `locate --interview "$BRIEF" --absolute 2>/dev/null)"` |
| RC74 | `plugins/spec-distill/skills/context-build/references/finishing.md` | 같다 |
| RC65 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | `사유와 결과물 경로를 보인 뒤 멈춘다` · `사유와 결과물 경로를 보인다` |
| RC106 | `plugins/spec-distill/skills/spec-review/SKILL.md` | `물을 수 없거나 답이 없으면 멈춘다` |
| RC119 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | `SEED_ABS="$(pwd)/$SEED"` · `` | audit (`$AUDIT`) | `` · `` | intent-seed (`$SEED`) | `` · ``**`$AUDIT` 파일의`` |
| RC41 | `plugins/spec-distill/templates/interview-audit-template.md` | `D6 검증 의무 미발동` |
| RC179 | `plugins/spec-distill/references/conductor-dispatch.md` | `(2026-10-19 실측: 도구는 거절, 셸은 됨)` · ``(예: `.claude/tmp/<agent 이름>`)`` |
| RC195 | `plugins/spec-distill/skills/context-build/SKILL.md` | `«지금 이해»에 실은 뒤(V1 확인 뒤)` 가 든 줄 |
| RC37 | `plugins/spec-distill/skills/context-build/references/state-file.md` | `(F3 결정 B9)` |
| RC38 · RC39 | `plugins/spec-distill/skills/context-build/references/steelman.md` | `**양성 부착 주장 전부**(C4)` · `**그대로**(C2)` |
| RC44 | `plugins/spec-distill/references/proceed-gate.md` | `(NG4·P17)` |
| RC64 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | `이 받는 이름 밖이라 경고 원장에 남지 않는다 — 게이트 앞 글에만 있다.` |
| RC66 · RC67 | `context-build/SKILL.md` · `context-build/references/state-migration.md` | `의 스키마의` |
| RC69 | `plugins/spec-distill/README.md` | `질문 하나 + 3-path` |
| RC70 | 같은 파일 | `「확정하고 끝낸다」 는 확정한 뒤 커밋하고, 「brief만 종료」` |
| RC71 | `plugins/spec-distill/dependencies.md` | `「확정하고 끝낸다」 는 확정한 뒤 커밋하고 「brief만 종료」` |
| RC107 | `plugins/project-init/README.md` | `## 설치된 Hook` 절에 끄기 표 덧붙임 설명이 없다 · `plugins/project-init/hooks/post-tool-use.py` 의 `def retired_notice` 가 그대로다 |
| RC176 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | `비었으면 아래 펜스로 찾는다` |

Expected: 모두 남아 있음. 대상이 바뀐 항목은 바뀐 꼴에서 결함이 남았는지 적고, 남았는데 이 계획의 «고친 뒤» 가 그대로 들어가지 않으면 멈춘다.

- [ ] **Step 6: 설계가 든 사실 셋**

- `plugins/spec-distill/scripts/raw_source.py` 머리 docstring 의 「locate 의 판결 줄」 문단으로 `locate` 가 판결 줄(`raw-source: LOST <사유>`, 종료 코드 3)을 표준 출력에, 인자 오류 · 읽지 못함(`[raw_source] …`, 종료 코드 2)을 표준 오류에 내는지 본다.
- `grep -n '$(pwd)' plugins/spec-distill/skills/intent-sync/SKILL.md` 가 `SEED_ABS=` 줄과 `run_docreview_codex_reviewer.sh` 줄 둘뿐인지 본다. 둘 다 `## 상태` 블록을 앞에 이어 붙인 같은 셸에서 돌아 Task 4 의 한 줄로 레포 꼭대기가 된다(따로 고치지 않는다). 셋째가 있으면 멈춘다.
- `git log --oneline -S "질문 하나" -- plugins/spec-distill/README.md` 에 본문만 「질문」 으로 바꾼 커밋(계획을 쓸 때 `2d7989cc1`)이 있는지 본다 — RC69 의 어긋난 부분이 「하나」 임을 확인한다.

- [ ] **Step 7: 닿는 시험의 기준 결과**

Run: `bash "$TMPDIR/e5-touched.sh" roadmap-draft/SKILL.md pr-merge.md context-build/SKILL.md finishing.md state-file.md steelman.md state-migration.md intent-sync/SKILL.md spec-review/SKILL.md epic-conductor/SKILL.md proceed-gate.md conductor-dispatch.md interview-audit-template.md spec-distill/README.md dependencies.md project-init/README.md roadmap_draft_entry.py test_switch_tables.sh test_stage_words.sh test_stale_terms.sh test_legacy_literals.sh > "$TMPDIR/e5-baseline.txt"`
Expected: 파일이 생긴다. rc≠0 인 줄은 고치기 전부터의 실패다 — 이름을 `$TMPDIR/e5-recheck.md` 에 적는다(Task 8 이 견준다).

- [ ] **Step 8: 커밋 없음** — 이 과제는 추적하는 파일을 바꾸지 않는다.

---

### Task 2: 로드맵 잡기 진입의 멈춤 규칙(§2 — RC78 · RC83, AC2)

**Files:**
- Modify: `plugins/spec-distill/scripts/roadmap_draft_entry.py`(`stops.append(` 의 앞머리 두 곳)
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md`(진입 표 `roadmap-entry: STOP` 행 · `## 되돌아가는 길` 둘째 갈래)
- Test: `plugins/spec-distill/tests/test_roadmap_draft_entry.py`

**Interfaces:**
- Produces: 진입 스크립트의 멈춤 줄 `roadmap-entry: STOP 결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: <사유>` · `roadmap-entry: STOP 결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: <사유>`. E6 이 이 위에서 진입 검사의 남은 넷을 고친다.

- [ ] **Step 1: 상수 둘을 새 글자로 바꾸고 케이스 둘을 더한다**

`INTENT_STOP = "roadmap-entry: STOP 결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: "` · `FORM = "roadmap-entry: STOP 결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: "`. `FORM` 을 쓰는 케이스들 뒤에 둘을 더한다.

```python
    def test_config_error_carries_widened_prefixes(self):
        # 레포 설정이 깨져 check-path 가 종료 코드 3 을 내도 두 앞머리가 설정 사유를 싣는다 — 종료 코드는 그대로
        self.build(settings="intent_dir: docs/iv/\nnope_key: x")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        why = "모르는 키가 있다(nope_key)"
        self.assertTrue(any(ln.startswith(self.INTENT_STOP) and why in ln for ln in out.split("\n")), out)
        self.assertTrue(any(ln.startswith(self.FORM) and why in ln for ln in out.split("\n")), out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_content_and_unreadable_reasons_both_listed(self):
        # 결과물 쪽 결함 사유와 읽지 못한 사유가 한 출력에 함께 선다 — 스크립트는 둘 다 낸다(STOP 행이 우선을 정한다)
        self.build(split_value="docs/other/2026-11-20-x/roadmap.md")
        Path(self.audit).unlink()
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        self.assertIn(self.FORM + "부모 폴더가 다르다: ", out)
        self.assertIn("roadmap-entry: STOP 결과물이나 audit 을 읽지 못했다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")
```

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 plugins/spec-distill/tests/test_roadmap_draft_entry.py`
Expected: FAIL — 상수를 쓰는 케이스들(`test_brief_outside_intent_folder_stops` · `test_split_value_*_stops` 등)과 `test_config_error_carries_widened_prefixes` 가 옛 앞머리 때문에 실패하고, `test_content_and_unreadable_reasons_both_listed` 는 앞머리 줄에서 실패한다. 그 밖의 케이스가 실패하면 멈춘다.

- [ ] **Step 3: 앞머리 두 곳을 바꾼다**

`roadmap_draft_entry.py` 의 `"결과물이 의도 폴더 바로 아래가 아니다: %s"` → `"결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: %s"`, `"결과물 §7 의 로드맵 자리가 꼴에 맞지 않다: "` → `"결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: "`. 판정 · 종료 코드 · 사유를 모으는 `stops` 동작은 건드리지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 와 같다.
Expected: OK.

- [ ] **Step 5: STOP 행의 마지막 문장을 고친다**

진입 표 `roadmap-entry: STOP` 행에서 마지막 문장만 바꾼다(앞의 두 잠긴 구절은 그대로).

- 고치기 전: `사유가 결과물이나 audit 을 읽지 못했다는 것이면 그 사유만 보이고 멈춘다 — 길 둘은 보이지 않는다`
- 고친 뒤: `사유 가운데 결과물이나 audit 을 읽지 못했다는 것이 있거나, 앞머리 뒤의 사유가 레포 설정 오류나 내부 오류를 말하면(설정 파일을 읽지 못했다 · 모르는 키가 있다 · 내부 오류로 판정하지 못했다 따위) 다른 사유가 함께 있어도 위 두 갈래보다 먼저다 — 사유를 모두 보이고 멈추며 길 둘은 보이지 않는다. 길 둘은 결과물의 글 자체가 틀렸을 때만 보인다`

- [ ] **Step 6: 「되돌아가는 길」 둘째 갈래에 같은 규칙을 단다**

- 고치기 전: `… 커밋 전 검사를 거치지 않은 옛 결과물 등): 결과물을 고치지 않고 그 사실을 보이고 멈춘다.`
- 고친 뒤: `… 커밋 전 검사를 거치지 않은 옛 결과물 등): 결과물을 고치지 않고 그 사실을 보이고 멈춘다. 진입 검사의 사유에 결과물이나 audit 을 읽지 못했다는 것이나 레포 설정 오류 · 내부 오류를 말하는 것이 섞여 있으면 이 갈래가 아니다 — 사유를 모두 보이고 멈추며 아래 길 둘은 보이지 않는다.`

- [ ] **Step 7: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" roadmap_draft_entry.py roadmap-draft/SKILL.md test_roadmap_draft_entry.py`
Expected: Task 1 기준에서 새 실패가 없다. `test_handover_repairs.sh` 의 「§7 값의 꼴」 두 칸이 통과한다.

- [ ] **Step 8: 커밋**

```bash
git add -- plugins/spec-distill/scripts/roadmap_draft_entry.py plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/tests/test_roadmap_draft_entry.py
git commit -q --only -m "fix(spec-distill): 로드맵 잡기 진입의 멈춤 줄 앞머리를 넓히고 읽지 못함 · 설정 오류면 길 둘을 보이지 않는다" -- plugins/spec-distill/scripts/roadmap_draft_entry.py plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/tests/test_roadmap_draft_entry.py
```

---

### Task 3: 원자료를 찾는 셸 줄이 사유를 버리지 않는다(RC73 · RC74, AC3)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`(`roadmap-pr` 펜스의 `rv=` 줄)
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md`(`context-commit` 펜스의 `rv=` 줄)
- Test: `plugins/spec-distill/tests/test_finish_pr_merge.sh` · `plugins/spec-distill/tests/test_finish_commit_roadmap.sh`

**Interfaces:**
- Consumes: `raw_source.py locate` — LOST 는 표준 출력의 판결 줄(종료 코드 3), 읽지 못함은 표준 오류의 `[raw_source] …`(종료 코드 2), FOUND · NO-FRAMING 은 종료 코드 0.

- [ ] **Step 1: PR 펜스의 케이스를 더한다**

`test_finish_pr_merge.sh` 셸 루프 안, 「원자료 모름」(`n="${P}nobody"`) 블록 뒤에:

```bash
  # RC73 — locate 가 실패하면(판결 줄 LOST · 표준 오류) 그 줄이 출력에 나오고, PR 은 고치기 전처럼 열린다
  n="${P}rawlost"; c="$(mk "$n")" || { no "픽스처 $n"; continue; }
  printf -- '---\ntype: interview-state\nseed: %s\n---\n' "$IDIR/2026-10-15-t-gone-seed.md" > "$c/$STEM.state.md"
  git -C "$c" add -- "$IDIR"; git -C "$c" commit -q -m "docs: lost"
  o="$(run "$n" "$pf")"
  assert_contains "$o" "raw-source: LOST " "RC73: 원자료 판결이 LOST 면 그 줄이 출력에 있다"
  assert_eq "$(last "$o")" "roadmap-pr: OPEN https://github.com/$n/r/pull/7" "RC73: LOST 뒤에도 PR 을 연다(흐름 그대로)"
  n="${P}rawerr"; c="$(mk "$n")" || { no "픽스처 $n"; continue; }
  printf -- '---\ntype: interview-state\nseed: \377\376\n---\n' > "$c/$STEM.state.md"
  git -C "$c" add -- "$IDIR"; git -C "$c" commit -q -m "docs: unreadable"
  o="$(run "$n" "$pf")"
  assert_contains "$o" "[raw_source] 상태 파일을 읽지 못했다" "RC73: locate 가 표준 오류로 실패하면 그 줄이 출력에 있다"
  assert_eq "$(last "$o")" "roadmap-pr: OPEN https://github.com/$n/r/pull/7" "RC73: 읽지 못한 뒤에도 PR 을 연다(흐름 그대로)"
```

「원자료 있음」(`n="${P}body"`) 블록의 `o="$(run "$n" "$pf")"` 뒤에 한 줄: `assert_not_contains "$o" "raw-source: " "RC73: 원자료를 찾으면 locate 줄을 찍지 않는다"`.

- [ ] **Step 2: 끝내기 커밋 펜스의 케이스를 더한다**

`test_finish_commit_roadmap.sh` 의 「기록 파일을 잃음」(`mk raw-lost`) 줄 바로 뒤에 `assert_contains "$o" "raw-source: LOST " "RC74: 원자료 판결이 LOST 면 그 줄이 출력에 있다"`. 그 뒤에:

```bash
c="$(mk raw-err)"; git -C "$c" switch -q main; printf -- '---\ntype: interview-state\nseed: \377\376\n---\nx\n' > "$c/$STEM.state.md"; o="$(runc "$c")"
assert_contains "$o" "[raw_source] 상태 파일을 읽지 못했다" "RC74: locate 가 표준 오류로 실패하면 그 줄이 출력에 있다"
assert_eq "$(hand_of "$o")" "$(want_of "$c" $THREE_REL)" "RC74: 읽지 못한 뒤의 손 목록은 세 파일(흐름 그대로)"
```

「성공 길(기능 브랜치)」(`mk raw-ok`) 블록 끝에 `assert_not_contains "$o" "raw-source: " "RC74: 원자료를 찾으면 locate 줄을 찍지 않는다"`.

- [ ] **Step 3: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_pr_merge.sh` · `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh`
Expected: 「그 줄이 출력에 있다」 칸만 실패한다(PR 펜스는 bash · zsh 두 번). 흐름 칸(`roadmap-pr: OPEN` · 손 목록)과 「찍지 않는다」 칸은 고치기 전 펜스에서도 통과해야 한다 — 실패하면 그 입력이 다른 걸음을 깨뜨리는 것이니 멈추고 보고한다.

- [ ] **Step 4: 두 펜스의 `rv=` 줄을 고친다**

두 파일에서 같은 한 줄을 두 줄로 바꾼다.

- 고치기 전: `rv="$(python3 "$SD/scripts/raw_source.py" locate --interview "$BRIEF" --absolute 2>/dev/null)" || rv=""`
- 고친 뒤:

```bash
rv_rc=0; rv="$(python3 "$SD/scripts/raw_source.py" locate --interview "$BRIEF" --absolute)" || rv_rc=$?
[ "$rv_rc" -eq 0 ] || [ -z "$rv" ] || printf '%s\n' "$rv"
```

뒤의 `case "$rv" in "raw-source: FOUND "*)` 블록은 그대로 둔다(LOST 줄은 FOUND 갈래에 들지 않아 흐름이 같다).

- [ ] **Step 5: 통과를 본다**

Run: Step 3 과 같다.
Expected: 둘 다 실패 줄 없음.

- [ ] **Step 6: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" pr-merge.md finishing.md test_finish_pr_merge.sh test_finish_commit_roadmap.sh`
Expected: Task 1 기준에서 새 실패가 없다.

- [ ] **Step 7: 커밋**

```bash
git add -- plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/tests/test_finish_pr_merge.sh plugins/spec-distill/tests/test_finish_commit_roadmap.sh
git commit -q --only -m "fix(spec-distill): 원자료를 찾지 못하면 locate 가 낸 줄을 버리지 않고 보인다" -- plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/tests/test_finish_pr_merge.sh plugins/spec-distill/tests/test_finish_commit_roadmap.sh
```

---

### Task 4: 하위 폴더에서 연 요청 정리도 레포 꼭대기에 seed 를 둔다(RC119, AC7)

`## 상태` 블록은 seed 를 다루는 모든 펜스(커밋 블록 · 구조 검사 · 리뷰 라운드)가 앞에 이어 붙여 같은 셸로 돈다. 그 블록에서 레포 꼭대기로 옮기면 뒤 펜스의 상대 경로와 `$(pwd)` 가 모두 레포 꼭대기 기준이 된다. 커밋 블록의 두 줄은 `test_request_framing_entry.sh` 가 줄째 물어 고칠 수 없다.

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md`(`## 상태` 블록 · `## 상태` 절의 표 두 행 · `## 확산` 1번)
- Test: `plugins/spec-distill/tests/test_ledger_wiring.sh`(상태 블록을 돌리는 도구 `rf_run` · `rf_repo` · `bash_with` 가 이미 있다)

**Interfaces:**
- Consumes: `rf_run <폴더> <세션 id> <이어 붙일 스크립트>` — 그 폴더로 `cd` 해 TOPIC 을 `rfx` 로 바꾼 상태 블록 + 스크립트를 돈다. `rf_repo <dir>` — seed 하나를 둔 git 저장소를 만들고 seed 절대경로를 낸다.
- Produces: 상태 블록의 변수 `TOP`(레포 꼭대기). 다른 펜스는 이 이름을 쓰지 않는다.

- [ ] **Step 1: 하위 폴더 케이스를 더한다**

`bash_with()` 정의 바로 뒤에:

```bash
# RC119 — 레포의 하위 폴더에서 연 세션도 seed 를 다루는 셸 줄(상태 블록 · 구조 검사 · 커밋 블록)이 레포 꼭대기 기준으로 돈다
rf9="$T/rf9"; sd9="$(rf_repo "$rf9")"; mkdir -p "$rf9/sub/deeper"
git -C "$rf9" config user.email t@t.t; git -C "$rf9" config user.name t; git -C "$rf9" commit -q --allow-empty -m init
printf -- '---\ntype: intent-seed-audit\nsession_id: sess-rf990009\n---\n' > "${sd9%.md}.audit.md"
o="$(rf_run "$rf9/sub/deeper" sess-rf990009 'echo "SEED_ABS=[${SEED_ABS}]"; echo "AUDIT_ABS=[${AUDIT_ABS}]"')"
assert_contains "$o" "SEED_ABS=[${sd9}]" "RC119: 하위 폴더에서 연 세션의 seed 절대경로가 레포 꼭대기의 의도 폴더다"
assert_contains "$o" "AUDIT_ABS=[${sd9%.md}.audit.md]" "RC119: 기록 파일 절대경로도 레포 꼭대기의 의도 폴더다"
CK9="$(bash_with "$RF" 'gate "$SEED" "$AUDIT"')"
[ -n "$CK9" ] && ok "전제: 구조 검사 펜스를 뽑았다" || no "전제: 구조 검사 펜스가 없다 — 아래 칸이 공허하다"
o="$(rf_run "$rf9/sub/deeper" sess-rf990009 "$CK9")"
assert_not_contains "$o" "읽을 수 없다" "RC119: 하위 폴더에서도 구조 검사가 레포 꼭대기의 seed · 기록 파일을 읽는다"
CM9="$(bash_with "$RF" "git commit -q --only -m 'docs(intent): <topic> intent seed + audit'")"
[ -n "$CM9" ] && ok "전제: 커밋 블록을 뽑았다" || no "전제: 커밋 블록이 없다 — 아래 칸이 공허하다"
o="$(rf_run "$rf9/sub/deeper" sess-rf990009 "$CM9")"
rel9="docs/superpowers/intent/$(date +%F)-rfx-intent"
assert_eq "$(git -C "$rf9" show --name-only --pretty=format: HEAD | sed '/^$/d' | LC_ALL=C sort | tr '\n' ' ')" "${rel9}.audit.md ${rel9}.md " "RC119: 하위 폴더에서도 커밋 블록이 레포 꼭대기의 두 파일을 커밋한다"
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_ledger_wiring.sh`
Expected: RC119 칸 넷이 실패한다(절대경로가 `sub/deeper` 아래 · 구조 검사의 「읽을 수 없다」 · 커밋 블록이 `check-path` 에서 멈춤). 두 「전제」 칸은 통과해야 한다 — 실패하면 펜스를 뽑는 글이 바뀐 것이니 멈춘다.

- [ ] **Step 3: 상태 블록에 두 줄을 넣는다**

`[ -n "$IDIR" ] || { echo "[spec-distill] 의도 폴더를 정하지 못했다 …` 줄 바로 뒤에:

```bash
# 레포 꼭대기에서 돈다 — 하위 폴더에서 연 세션도 seed · 기록 파일의 자리와 커밋 · 구조 검사가 레포 꼭대기 기준이다
TOP="$(git rev-parse --show-toplevel)" && cd "$TOP"
```

`SEED_ABS="$(pwd)/$SEED"; AUDIT_ABS="$(pwd)/$AUDIT"` 줄 · 커밋 블록 · 구조 검사 호출 · `run_docreview_codex_reviewer.sh` 줄은 고치지 않는다(같은 셸이라 `pwd` 가 레포 꼭대기다). 화면에 보이는 seed 경로(`$SEED` 의 실제 값)는 그대로다.

- [ ] **Step 4: 모델이 쓸 자리를 가리키는 글 세 곳을 고친다**

- `## 상태` 표 audit 행 — 고치기 전: ``| audit (`$AUDIT`) | 의도 폴더(`intent_dir` — `## 상태` 블록의 `$IDIR`) |`` → 고친 뒤: ``| audit (`$AUDIT_ABS`) | 레포 꼭대기의 의도 폴더(`intent_dir` — `## 상태` 블록의 `$IDIR`) — 쓸 때는 `## 상태` 블록이 낸 절대경로 `$AUDIT_ABS` 를 쓴다 |``(셋째 칸은 그대로)
- 같은 표 intent-seed 행 — 고치기 전: ``| intent-seed (`$SEED`) | 〃 |`` → 고친 뒤: ``| intent-seed (`$SEED_ABS`) | 〃 — 쓸 때는 절대경로 `$SEED_ABS` 를 쓴다 |``(셋째 칸은 그대로)
- `## 확산` 1번 — 고치기 전: ``**`$AUDIT` 파일의`` → 고친 뒤: ``**`$AUDIT_ABS` 파일(레포 꼭대기 기준 절대경로)의``

- [ ] **Step 5: 통과를 본다**

Run: Step 2 와 같다.
Expected: 실패 줄 없음.

- [ ] **Step 6: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" intent-sync/SKILL.md test_ledger_wiring.sh`
Expected: Task 1 기준에서 새 실패가 없다. `test_ledger_root.sh`(맨 `state-root` 호출 하나) · `test_request_framing_entry.sh`(커밋 블록 두 줄) · `test_seed_gate_wiring.sh`(차가운 셸 · `set -u`)가 통과한다.

- [ ] **Step 7: 하위 폴더에서 돌린 결과를 남긴다**

Step 5 출력의 RC119 칸 여섯 줄을 `$TMPDIR/e5-recheck.md` 의 「RC119 하위 폴더 실행」 절에 옮긴다(Task 8 이 PR 본문에 싣는다 — AC7).

- [ ] **Step 8: 커밋**

```bash
git add -- plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_ledger_wiring.sh
git commit -q --only -m "fix(spec-distill): 하위 폴더에서 연 요청 정리도 seed 와 기록 파일을 레포 꼭대기에 두고 커밋한다" -- plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_ledger_wiring.sh
```

---

### Task 5: 사용자가 정한 나머지 글 다섯(RC65 · RC106 · RC41 · RC179 · RC195 — AC4 · AC5 · AC8)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md`(RC65) · `plugins/spec-distill/skills/spec-review/SKILL.md`(RC106) · `plugins/spec-distill/templates/interview-audit-template.md`(RC41) · `plugins/spec-distill/references/conductor-dispatch.md`(RC179) · `plugins/spec-distill/skills/context-build/SKILL.md`(RC195)
- Test: `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`(RC179 의 문장을 무는 줄 — 둘까지)

- [ ] **Step 1: RC179 의 확인부터 고친다**

`test_conductor_dispatch_reference.sh` 에서 `check-ignore` 나 `.claude/tmp/<agent 이름>` 을 기대 글자로 든 확인을 찾는다. 있으면 그 기대 글자를 아래로 바꾸고, 없으면(#384 가 줄였다) `'격리 worktree 에서 일하는 하위는 이 폴더에 Write · Edit 도구로 쓸 수 없다 — 셸 명령 · 스크립트로 쓴다'` 를 무는 줄 바로 뒤에 한 줄을 더한다. 바꾸거나 더하는 확인은 이것 하나다(그 위 주석이 옛 사실을 말하면 주석 한 줄을 함께 고쳐 둘까지).

```bash
once '## 늘 싣는 것' '셸로도 막히면 레포 밖의 다른 임시 자리를 골라 쓰고 그 경로를 마지막 보고에 적는다'
```

Run: `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`
Expected: 그 한 칸만 실패한다.

- [ ] **Step 2: RC179 문장을 고친다**

`## 늘 싣는 것` 의 5(임시 폴더)에서:

- 고치기 전: ``— 셸 명령 · 스크립트로 쓴다(2026-10-19 실측: 도구는 거절, 셸은 됨). 셸로도 막히면 자기 worktree 안 `git check-ignore -q <자리>` 로 무시되는지 확인한 자리(예: `.claude/tmp/<agent 이름>`)를 쓰고 그 경로를 마지막 보고에 적는다 — 지휘자는 그 자리를 `## 자원` 에 옮겨 적는다.``
- 고친 뒤: ``— 셸 명령 · 스크립트로 쓴다. 셸로도 막히면 레포 밖의 다른 임시 자리를 골라 쓰고 그 경로를 마지막 보고에 적는다 — 지휘자는 그 자리를 `## 자원` 에 옮겨 적는다.``

Run: Step 1 과 같다. Expected: 실패 줄 없음.

- [ ] **Step 3: RC65 — 두 문장에서 결과물 경로 요구를 지운다**

- 「나누지 않기로」 5 의 문장 — 고치기 전: `그 줄을 보이지 않고 사유와 결과물 경로를 보인 뒤 멈춘다.` → 고친 뒤: `그 줄을 보이지 않고 사유만 보인 뒤 멈춘다.`
- 바로 아래 「되돌아가는 길」 둘째 갈래의 문장 — 고치기 전: ``새 `/spec-distill:context-build` 줄을 보이지 않고 사유와 결과물 경로를 보인다.`` → 고친 뒤: ``새 `/spec-distill:context-build` 줄을 보이지 않고 사유만 보인다.``

확인: `grep -c '사유와 결과물 경로' plugins/spec-distill/skills/roadmap-draft/SKILL.md` 가 `0`.

- [ ] **Step 4: RC106 — 멈춤 갈래에 복귀 문장을 단다**

`## 진입 단계` 의 공통 문장이 든 줄(`… (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)` 로 끝나는 줄 — 막던 PR 이 그 끝을 바꿨으면 그 줄의 끝)은 글자도 줄 끝도 바꾸지 않는다. 그 줄 바로 아래 새 줄에 한 문장을 둔다(빈 줄 없이, 표 앞의 빈 줄은 그대로):

`이 질문을 물을 수 없거나 답이 없어 멈출 때는 아래 표 `[devbrew-entry] error …` 행의 복귀 문장(`[spec-distill] 리뷰 없이 끝났다 — …`)을 함께 내고 멈춘다.`

- [ ] **Step 5: RC41 — 템플릿의 옛 번호**

- 고치기 전: ``(D6 의무가 미발동이면 그 사실을 한 줄로: `- D6 검증 의무 미발동 — seed 의 «다시 검증할 것» 문단이 비었다`)``
- 고친 뒤: ``(«다시 검증할 것» 의무가 미발동이면 그 사실을 한 줄로: `- 다시 검증할 것 의무 미발동 — seed 의 «다시 검증할 것» 문단이 비었다`)``

- [ ] **Step 6: RC195 — 실패한 조사도 조사 목록에 올린다**

``… «지금 이해»에 실은 뒤(V1 확인 뒤) `research_log` 에 한 항목을 더한다.`` 문장 바로 뒤(같은 줄)에 한 문장을 잇는다: ``실패 · 거부된 조사도 `research_log` 에 한 항목을 더한다 — `changed` · `opened` 는 빈 목록으로 둔다.`` 있는 구절(`dispatch 가 실패 · 거부돼도 그 오류 원문을 같은 블록 꼴로 남긴다`)은 그대로다.

- [ ] **Step 7: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" roadmap-draft/SKILL.md spec-review/SKILL.md interview-audit-template.md conductor-dispatch.md context-build/SKILL.md test_conductor_dispatch_reference.sh test_switch_tables.sh`
Expected: Task 1 기준에서 새 실패가 없다. `test_stage_prose_trim.sh`(AC4 의 잠긴 앞부분) · `shared/tests/test_switch_tables.sh`(AC5) · `test_research_agents_frontmatter.sh`(AC8) · `test_audit_template_gate_shape.py` 가 통과한다.

- [ ] **Step 8: 커밋**

```bash
git add -- plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/templates/interview-audit-template.md plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/tests/test_conductor_dispatch_reference.sh
git commit -q --only -m "fix(spec-distill): 멈춤 글 · 템플릿 번호 · 임시 자리 · 조사 목록을 설계대로 고친다" -- plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/templates/interview-audit-template.md plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/tests/test_conductor_dispatch_reference.sh
```

---

### Task 6: 설계자가 정한 열두 자리(§4 — AC9)

화면도 동작도 달라지지 않는다. 새 확인을 더하지 않는다(「테스트할 자리」 마지막 행 — 옛 번호 지우기 · 조사 고치기 · README 는 `docs/testing.md` 「글을 무는 확인」 의 대상이 아니거나 판별 문장을 댈 수 없다).

**Files:**
- Modify: `context-build/references/state-file.md`(RC37) · `context-build/references/steelman.md`(RC38 · RC39) · `references/proceed-gate.md`(RC44) · `intent-sync/SKILL.md`(RC64) · `context-build/SKILL.md`(RC66) · `context-build/references/state-migration.md`(RC67) · `plugins/spec-distill/README.md`(RC69 · RC70) · `plugins/spec-distill/dependencies.md`(RC71) · `plugins/project-init/README.md`(RC107) · `epic-conductor/SKILL.md`(RC176) — 경로 앞머리 `plugins/spec-distill/skills/` 또는 `plugins/spec-distill/` 는 표의 파일 칸대로

- [ ] **Step 1: 열두 자리를 고친다**

| 항목 | 고치기 전 | 고친 뒤 |
|---|---|---|
| RC37 | `같은 커밋에 든다(F3 결정 B9).` | `같은 커밋에 든다.` |
| RC38 | `- **양성 부착 주장 전부**(C4): ` | `- **양성 부착 주장 전부**: ` |
| RC39 | `전제 목록 P1..Pn **그대로**(C2) →` | `전제 목록 P1..Pn **그대로** →` |
| RC44 | `미진입이다(NG4·P17).` | `미진입이다.`(같은 파일의 다른 `P17` · `P23` 은 그대로) |
| RC64 | ``…`channel_lines` 에 넣는다. `handoff` · `raw-source` 행은 경고 원장(`brief_review_state.py`)이 받는 이름 밖이라 경고 원장에 남지 않는다 — 게이트 앞 글에만 있다.`` | ``…`channel_lines` 에 넣는다. 이 단계는 위 표의 어느 행도 경고 원장(`brief_review_state.py`)에 쓰지 않는다 — 경고는 게이트 앞 글에만 있다. `handoff` · `raw-source` 행도 같다 — 두 이름은 경고 원장이 받는 이름 밖이라 경고 원장에 남지 않는다.``(같은 줄) |
| RC66 | `` `## State location` 의 스키마의 **어떤 키든 부재**면 `` | `` `## State location` 스키마의 **어떤 키든 부재**면 ``(백틱 그대로 — 「 의」 하나만 뺀다) |
| RC67 | `` 「`## State location` 의 스키마의 **부재 키가 있는가**」 `` | `` 「`## State location` 스키마의 **부재 키가 있는가**」 `` |
| RC69 | `· 지금 이해 · 다음 결정 · 질문 하나 + 3-path (web=path(a))` | `· 지금 이해 · 다음 결정 · 질문 + 3-path (web=path(a))`(`3-path` 표기 그대로) |
| RC70 | `「확정하고 끝낸다」 는 확정한 뒤 커밋하고, 「brief만 종료」 는` | `「확정하고 끝낸다」 는 확정한 뒤 커밋하고 하나짜리 일이면 끝에 superpowers 를 설치한 뒤 새 세션에서 이을 줄을 보이며, 「brief만 종료」 는` |
| RC71 | superpowers 행 「없을 때」 칸의 `(「확정하고 끝낸다」 는 확정한 뒤 커밋하고 「brief만 종료」 는` | `(「확정하고 끝낸다」 는 확정한 뒤 커밋하고 하나짜리 일이면 끝에 superpowers 를 설치한 뒤 새 세션에서 이을 줄을 보이며 「brief만 종료」 는`(판 칸 · 잰 날짜는 손대지 않는다) |
| RC107 | `## 설치된 Hook` 의 하위 항목에 끄기 표 덧붙임 설명이 없다 | 「사전 검사 스크립트(`scripts/entry_preflight.py`)나 …」 하위 항목 바로 앞에 새 하위 항목: ``  - 은퇴한 끄기 변수: 사람에게 낼 알림이 있을 때만, 끄기 표(`switches.md`)에서 상태가 「은퇴」 인 행의 이름 가운데 켜져 있는 것이 있으면 알림 끝에 `[devbrew-switch] 더 듣지 않는다 — 플러그인 끄기를 쓴다(<켜진 이름>)` 한 줄을 덧붙인다. 표를 읽지 못하면 덧붙이지 않고 다른 알림은 그대로 낸다.`` |
| RC176 | `비었으면 아래 펜스로 찾는다` | `받은 인자가 비었으면 아래 펜스로 찾는다` |

RC107 의 글은 `plugins/project-init/hooks/post-tool-use.py` 의 `retired_notice` · `main` 을 읽고 쓴 것이다(사람 채널 `human` 이 있을 때만 · `row["state"] == "은퇴"` · 이름은 ` · ` 로 잇는다 · 표를 못 읽으면 `None`). 구현 때 그 함수가 바뀌었으면 고치지 말고 멈춰 보고한다.

- [ ] **Step 2: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" state-file.md steelman.md proceed-gate.md intent-sync/SKILL.md context-build/SKILL.md state-migration.md spec-distill/README.md dependencies.md project-init/README.md epic-conductor/SKILL.md test_switch_tables.sh`
Expected: Task 1 기준과 통과 수가 같다(새 실패 없음). `test_stage_prose_trim.sh` 의 `경고 원장에 남지 않는다` 칸 · `test_finish_commit_roadmap.sh` 의 state-file 줄 칸 · `test_conducting_interview_stage.sh` 의 `<n>-path` 칸 · `test_stage_prose_trim.sh` 의 `로드맵 잡기는 superpowers 없이도 돈다` 칸이 통과한다.

- [ ] **Step 3: RC64 의 줄을 본다**

Run: `grep -n '경고 원장에 남지 않는다' plugins/spec-distill/skills/intent-sync/SKILL.md`
Expected: 한 줄이고 그 줄에 `` `handoff` `` 와 `` `raw-source` `` 가 있다.

- [ ] **Step 4: 커밋**

```bash
git add -- plugins/spec-distill/skills/context-build/references/state-file.md plugins/spec-distill/skills/context-build/references/steelman.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/context-build/references/state-migration.md plugins/spec-distill/README.md plugins/spec-distill/dependencies.md plugins/project-init/README.md plugins/spec-distill/skills/epic-conductor/SKILL.md
git commit -q --only -m "docs(spec-distill): 옛 번호 · 조사 · 빠진 설명을 고친다(화면 변화 없음)" -- plugins/spec-distill/skills/context-build/references/state-file.md plugins/spec-distill/skills/context-build/references/steelman.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/context-build/references/state-migration.md plugins/spec-distill/README.md plugins/spec-distill/dependencies.md plugins/project-init/README.md plugins/spec-distill/skills/epic-conductor/SKILL.md
```

---

### Task 7: 판 · CHANGELOG(AC13)

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: 판을 정한다**

Run: `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"'`
폭은 patch 다(커밋 꼴이 `fix` — `docs/git-workflow/commit-conventions.md` 의 SemVer 표). 번호는 그 판의 patch 자리에 1 을 더한 것이다(계획을 쓸 때 `12.4.0` → `12.4.1`, 열린 PR 들이 먼저 머지되면 그 위). 이 브랜치의 `plugin.json` 판이 그 값과 같은지 `git diff origin/main -- plugins/spec-distill/.claude-plugin/plugin.json` 으로 직접 본다(같은 판으로 올린 두 PR 은 충돌 없이 합쳐진다).

- [ ] **Step 2: `plugin.json` 의 `version` 을 바꾸고 CHANGELOG 맨 위에 항목을 둔다**

```markdown
## [<판>] — <커밋하는 날 YYYY-MM-DD>

호출 이름(slash 명령 · skill 이름)은 그대로다.

### Fixed
- 로드맵 잡기 진입의 멈춤 줄 앞머리를 넓혔다 — 「결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: 」 · 「결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: 」. 레포 설정 · 내부 오류로 판정하지 못한 것도 이 앞머리 뒤 사유로 나온다. 읽지 못했거나 설정 · 내부 오류가 사유에 섞이면 길 둘(spec 하나로 · 새 컨텍스트 쌓기)을 보이지 않고 사유를 모두 보이고 멈춘다.
- 재결정 기록 — 원래: 멈춤 우선 문장 · 종료 코드 3 의 안내는 「보이는 동작을 정하는 일이다 — 사용자 결정」 으로 미뤘다(`2026-11-20-front-stage-restructure-design.md` 의 미룸 표) / 재결정: 두 길은 결과물의 글 자체가 틀렸을 때만 보인다. 읽지 못했거나 설정 · 내부 오류가 사유에 섞여 있으면 사유를 모두 보이고 멈춘다 / 근거: 사용자 2026-12-05 설계 대화 — 읽지도 못한 결과물이나 깨진 설정을 두고 컨텍스트 쌓기를 다시 하라고 권하면 사용자가 엉뚱한 일을 다시 한다.
- 로드맵 PR 펜스와 컨텍스트 쌓기 끝내기 커밋 펜스가 원자료를 찾지 못하면 `raw_source.py locate` 가 낸 판결 줄 · 오류 줄을 버리지 않고 보인다. 그 뒤 흐름은 그대로다.
- 로드맵 잡기가 자리표를 채우지 못했거나 경로에 공백이 있어 멈출 때 결과물 경로를 보이지 않고 사유만 보인다.
- spec-review 진입에서 은퇴한 끄기 변수 질문을 물을 수 없거나 답이 없어 멈출 때 복귀 문장을 함께 낸다.
- 요청 정리를 레포의 하위 폴더에서 열어도 seed 와 기록 파일이 레포 꼭대기의 의도 폴더에 생기고 커밋된다.
- 컨텍스트 쌓기 기록 파일 템플릿의 옛 번호 줄을 뜻으로 바꿨다(「다시 검증할 것 의무 미발동」).
- 하위 agent 가 임시 폴더에 셸로도 쓰지 못하면 레포 밖의 다른 임시 자리를 골라 쓰고 보고한다.
- 컨텍스트 쌓기에서 실패 · 거부된 조사도 조사 목록(`research_log`)에 한 항목으로 남는다.
- 그 밖에 모델만 읽는 글의 옛 번호 · 조사 · 빠진 설명을 고쳤다(화면 변화 없음).
```

- [ ] **Step 3: 닿는 시험**

Run: `bash "$TMPDIR/e5-touched.sh" test_changelog_integrity.sh test_plugin_description_parity.sh test_stage_words.sh`
Expected: 실패 줄 없음(CHANGELOG 연속 · 판 대조).

- [ ] **Step 4: 커밋**

```bash
git add -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -q --only -m "chore(spec-distill): <판> — 글 수리" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
```

---

### Task 8: 넓게 돌기 · 바뀐 파일 대조 · 미룸 표 · PR 본문 초안(AC1 · AC6 · AC9 · AC10 · AC11 · AC12 · AC14 · AC15)

**Files:**
- Modify: `docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md`(`## 미룸` 표 — 바뀐 항목이 있을 때만)
- Create(추적하지 않음): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E5/pr-body-draft.md`

- [ ] **Step 1: 넓게 돈다**

Run: Task 1 Step 7 과 같은 명령을 `"$TMPDIR/e5-after.txt"` 로 돌린 뒤 `diff "$TMPDIR/e5-baseline.txt" "$TMPDIR/e5-after.txt"`.
Expected: 고치기 전부터의 실패 말고 rc≠0 인 줄이 없다. 통과한 파일의 실패 줄 수는 0 이다. 옛 낱말(`test_stage_words.sh` 의 「옛 」 규칙 — 층 글자 앞 열 글자 안에 「옛 」) · 옛 번호(`test_stage_prose_trim.sh` AC30 스캐너 — 날짜 · 판 번호 · `D6` 따위) 확인이 새 글을 잡지 않는다.

- [ ] **Step 2: 바뀐 파일을 견준다(AC1)**

Run: `git diff --name-only origin/main...HEAD`
Expected: 설계 `## Files to Modify` 의 파일 · `test_finish_pr_merge.sh` · `test_finish_commit_roadmap.sh` · `test_ledger_wiring.sh` · 설계문서 · 이 계획뿐이다. agent 정의 · 리뷰어 프로필 · `plugins/project-init/switches.md` · project-init 의 판 파일 · `reviewing-brief/SKILL.md` · `compression.md` · `interview-brief-template.md` 가 없다.

- [ ] **Step 3: 확인을 줄이지 않았는지 본다(AC10)**

Run: `git diff origin/main...HEAD -- 'plugins/*/tests/*' 'shared/tests/*' | grep -E '^-' | grep -vE '^---'`
Expected: 지운 줄은 `INTENT_STOP` · `FORM` 상수 두 줄과 RC179 의 기대 글자 줄(둘까지)뿐이다. 그 밖에 있으면 PR 본문에 이유를 적는다.

- [ ] **Step 4: RC29 에 검사를 더하지 않았는지 본다(AC6)**

Run: `git diff origin/main...HEAD -- plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`
Expected: 바뀐 줄은 Task 3 의 `rv=` 두 줄뿐이다.

- [ ] **Step 5: `## 미룸` 표를 맞춘다(AC11)**

Task 1 에서 「이미 고쳐짐 · 대상이 바뀜」 으로 고치지 않은 항목과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표에 항목 · 이유 · 받는 곳으로 더한다. 처분 열하나(RC29 · RC75 · RC76 · RC118 · RC32 · RC33 · RC111 · RC40 · RC43 · RC100 · RC104)의 행이 있는지 본다. 바꿨으면 그 파일만 커밋한다(`docs(spec): E5 미룸 표 — <무엇>`).

- [ ] **Step 6: PR 본문 초안을 쓴다(AC12 · AC14 · AC15 · AC7 · AC13)**

초안 파일에 절 다섯을 쓴다.
- `## 고친 것` — 스물두 항목마다 한 줄(항목 번호 · 파일 · 고친 꼴).
- `## 처분` — 처분 열하나의 표(항목 · 처분 · 이유 · 받는 곳 — 설계 §5 · `## 미룸` 그대로).
- `## 다시 확인` — `$TMPDIR/e5-recheck.md` 의 내용(막는 PR 상태 · 스물두 자리의 남아 있음 · 이미 고쳐짐 · 대상이 바뀜 · 겹친 새 PR) · RC119 하위 폴더 실행 결과 · project-init 판을 올리지 않은 이유(README 만 바뀐다 — `CLAUDE.md` 판 올림 규칙의 제외 자리).
- `## 알린 곳` — 바꾼 파일과 한 일의 표, 그리고 E6 에 넘긴 것(멈춤 줄 앞머리 · RC43 · RC100 · RC104) · 지휘 맥락 경제 로드맵의 리더(README · `dependencies.md` · `conductor-dispatch.md` · spec-review SKILL · epic-conductor SKILL · `finishing.md`) · 테스트 정리 로드맵의 리더(`test_roadmap_draft_entry.py` · `test_conductor_dispatch_reference.sh` · `test_finish_pr_merge.sh` · `test_finish_commit_roadmap.sh` · `test_ledger_wiring.sh`)에게 알릴 내용. 알리는 일은 리더가 PR 을 열 때 하고 닿지 못하면 그 사실을 적는다.
- 끝 줄: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

- [ ] **Step 7: 마지막 전체 리뷰** — 이 계획의 「마지막 전체 리뷰에 싣는 것」 대로 돈다.
