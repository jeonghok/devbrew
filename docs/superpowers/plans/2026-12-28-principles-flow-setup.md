# 처음 깔 때 HANDBOOK 줄을 보이고 묻기 — 구현 계획(둘째 PR)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 새 형식 로드맵을 만들 때 리더가 `@<HANDBOOK 경로>` 줄과 빠진 머리말 줄을 보이고, 승인되면 로드맵과 같은 PR 에 넣는다. 설계의 미룸 표가 이 PR 로 보낸 네 가지도 함께 끝낸다.

**Architecture:** 묻는 절차는 새 reference 글 하나에 두고, 로드맵 잡기와 하나짜리 로드맵이 커밋하기 전에 그 글을 읽는다. 커밋 펜스는 빈 값이 기본인 입력 둘을 더 받는다. 나머지는 있는 글과 있는 검사를 고친다. 새 스크립트 · 명령은 없다.

**Tech Stack:** 마크다운 지시 글 · bash 펜스 · bash 테스트(`shared/tests/assert.sh`) · Python unittest.

**Spec:** `docs/superpowers/specs/2026-12-19-principles-flow-design.md` — 이 PR 의 몫은 AC2 · AC3 · AC10(CHANGELOG 만) · §1 「처음 깔 때」 · 「이미 HANDBOOK 이 있는 레포」 · 미룸 표에서 받는 곳이 「이 설계의 둘째 PR」 인 행.

앞 계획 `2026-12-19-principles-flow.md` 의 「부분 B」(Task 9)는 이 계획이 대신한다. 그 계획의 판 올림 걸음은 옮기지 않는다 — 판은 머지 도구가 정한다.

## 설계에 답이 없어 계획에서 정한 것

1. **에픽 하나짜리 로드맵도 묻는다.** AC2 는 「team 로드맵을 처음 만들 때」 이고, 하나짜리도 새 형식이면 같은 공통 문서를 깐다. 로드맵 잡기와 같은 글을 읽고 같은 펜스로 커밋한다.
2. **절차는 새 파일 `references/handbook-lines.md` 에 둔다.** 두 곳이 함께 읽고, 로드맵 잡기의 SKILL.md 는 이미 24,494자라 더 늘리지 않는다. 설계 §1 의 「파일을 새로 만들지 않는다」 는 규칙이 사는 파일(HANDBOOK · RULES · 역할 문서)의 수를 말한 것으로 읽었다.
3. **넣을 것이 있을 때만 묻는다.** 가져오는 줄과 머리말 줄이 다 있으면 묻지 않는다. 거절은 기록하지 않으므로 다음 새 형식 로드맵을 만들 때 다시 묻는다.
4. **지시 파일이 하나도 없으면** 그 줄 하나만 든 `CLAUDE.md` 를 새로 만들자고 보이고 묻는다.
5. **지시 파일을 고친 로드맵 PR 은 파일 세기가 `MIXED` 다.** 세는 규칙은 바꾸지 않는다. 그래서 파일 목록을 보이고 머지를 묻는다. 하나짜리 로드맵에서 머지까지 미리 고른 사용자도 이때는 머지 질문을 한 번 더 받는다.
6. **묻지 않고 맞추는 갈라짐은 내가 올린 규칙 PR 의 머지가 섞인 것까지다.** 다른 까닭의 갈라짐과 규칙 파일을 읽지 못한 경우는 지금처럼 사용자에게 보인다.
7. **`test_epic_conductor_skill.sh` 는 고치지 않는다.** 이 테스트가 CLAUDE.md 에서 찾던 문구 「이름 붙인 예외」 는 main 에서 그 단언이 지워졌고, `test_cost_disclosure.sh` 가 같은 문구를 찾는다. 뒤의 것이 HANDBOOK 도 읽으면 다섯째 검사의 몫까지 덮는다.

## 계획을 쓰며 돌려 본 것

레포 밖 사본에서 돌렸다. 기준은 #584 의 3ad0ac728 이다.

- 커밋 펜스에 입력 둘을 더한 꼴 — 둘 다 준 경우 · 다시 돌린 경우 · 비운 경우 · 다른 HANDBOOK 경로 · 없는 지시 파일 · 링크인 지시 파일 · 새로 만든 지시 파일이 Task 2 의 단언대로 나왔다.
- 보통 규칙 PR 이 열린 동안 규칙을 더하거나 PR 에 실은 줄을 고친 뒤 머지하는 흐름 — 갈라졌다고 나오고, `rules-reset` 뒤 다시 적으면 기본 브랜치의 글에 나중 고침만 얹힌 사본이 된다.
- 검사 넷에 HANDBOOK 을 더한 꼴 — 지금 HANDBOOK 에서 모두 통과한다. 막는 글을 심으면 고치기 전에는 넷 다 놓치고 고친 뒤에는 넷 다 잡는다.
- Claude Code 공식 문서(memory, 2026-12-28 확인) — `@` 상대경로는 그 줄이 든 파일을 기준으로 풀린다. 경로의 빈칸 앞에는 `\` 를 붙인다. 코드 표시와 코드 펜스 안의 `@` 는 가져오지 않는다. `AGENTS.md` 는 기본 설정에서 `CLAUDE.md` · `.claude/CLAUDE.md` · `CLAUDE.local.md` 가 없을 때 읽히고, 그 안의 `@` 도 펼쳐진다.

## Global Constraints

- 새 스크립트 · 새 명령 · 새 감지 장치 · 새 기록 칸을 만들지 않는다.
- 화면 글을 정하는 글과 그 글자를 확인하는 테스트를 더하지 않는다. 무엇을 보이는지만 적는다. 있는 락을 고치는 것은 된다.
- 생성기는 있는 파일의 바이트를 바꾸지 않는다(AC18). `roadmap_write.py` · `team_write.py` · `single_roadmap.py` 를 고치지 않는다.
- 옛 형식 로드맵의 동작은 바꾸지 않는다.
- 레포 문서는 한국어로, 사실만 짧고 쉽게 쓴다. 경로 · 기본 브랜치 같은 레포마다 다른 값은 지시 글에 박지 않는다.
- `plugin.json` 의 판을 고치지 않는다. `plugins/spec-distill/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 커밋은 경로를 대서 한다. 설명은 한국어, `Spec:` 트레일러와 `Co-Authored-By:` 줄을 붙인다. `git stash` · rebase · reset · amend · force push 를 쓰지 않는다.
- 과제마다 적힌 테스트만 돈다. 서로 기대지 않는 테스트는 동시에 돌린다. 전체 테스트는 머지 준비 때 한 번이다. 명령에 `LC_ALL` 을 붙이지 않는다.

## Review Focus

1. **아무것도 넣지 않았을 때**(거절 · 옛 형식 · 넣을 것 없음) — 커밋에 드는 파일이 지금과 같아야 하고, 사용자가 고치던 지시 파일은 커밋되지 않아야 한다. → Task 2 「입력 없음」
2. **지시 파일이 링크일 때**(`CLAUDE.md` → `AGENTS.md`) — 링크를 커밋하지 않고 까닭을 보여야 한다. → Task 2 「지시 파일이 링크」
3. **HANDBOOK 이 이미 기본 브랜치에 있고 머리말만 더했을 때** — `common-docs` 는 이 파일을 내지 않지만 같은 커밋에 들어야 한다. → Task 2 「둘 다」
4. **로드맵을 커밋한 뒤에야 줄을 넣었을 때** — 「이미 커밋돼 있다」 로 끝나지 않고 그 파일이 새 커밋에 들어야 한다. → Task 2 「나중에 넣음」
5. **규칙 PR 에 실은 줄을 그 PR 이 열린 동안 고쳤을 때** — 맞춘 뒤 옛 줄과 고친 줄이 둘 다 남지 않아야 한다. → Task 4 걸음 24c

---

### Task 1: 기준이 그대로인지 다시 확인

이 계획은 #584 가 머지되기 전에 썼다. 파일을 고치기 전에 근거로 든 자리가 그대로인지 본다.

**Files:** 읽기만 한다.

**Interfaces:**
- Produces: 아래 표의 확인 결과. 하나라도 다르면 뒤 과제를 시작하지 않는다.

- [ ] **Step 1: #584 가 머지됐는지 보고 기본 브랜치를 합친다**

Run: `gh pr view 584 --json state,mergeCommit` · `gh pr view 593 --json state` · `git fetch -q origin && git merge --no-edit origin/main`
Expected: #584 가 `MERGED`. 아니거나 충돌이 나면 멈추고 보고한다. #593 은 같은 파일의 다른 문단을 고친다(SKILL.md · `pr-merge.md` · `team-files.md` · CHANGELOG · README) — 열려 있으면 머지 순서 목록에서 차례를 본다.

- [ ] **Step 2: 근거로 든 자리를 읽는다**

| 자리 | 그대로여야 하는 것 | 쓰는 과제 |
|---|---|---|
| `skills/roadmap-draft/SKILL.md` 의 `roadmap-commit` 펜스 | 입력은 `BRIEF` 하나다. `common-docs --for-commit` 의 출력을 `DL` · `DW` · `DH` 에 담는다. 그 셋을 `path-inside` · `status` · `ls-files` · `add` · `commit` 다섯 줄에 싣는다 | 2 |
| `scripts/team_write.py` 의 `new_common_docs` | 작업 트리에 있고 기준 커밋에 없는 공통 문서만 커밋 목록으로 낸다 | 2 |
| `skills/roadmap-draft/references/pr-merge.md` 의 `roadmap-pr` 펜스 | 로드맵 폴더 · 결과물 · 새 공통 문서가 아닌 파일이 있으면 `MIXED` 다 | 3 |
| `skills/roadmap-draft/SKILL.md` 의 `## 5. 생성` · `## 6. 커밋` | 생성이 rc 0 이면 커밋으로 간다. 그 사이에 묻는 걸음이 없다 | 3 |
| `references/single-roadmap.md` 의 「올리기와 머지」 1 | `roadmap-commit` 펜스를 그대로 빌려 쓴다 | 3 |
| `references/conducting-team.md` 의 「후보 보기」 · 「승격 PR 이 머지된 뒤 사본 맞추기」 | 승격 PR 만 묻지 않고 맞춘다 | 4 |
| `references/conductor-state-branch.md` 의 「갈라진 사본」 과 종료 코드 표의 「갈라졌다」 두 행 | 승격 PR 이 섞인 때만 묻지 않는다 | 4 |
| `references/team-files.md` 의 §1 트리 · 파일 표 · §7 첫 문단 · 「가져오는 줄」 · §15 | HANDBOOK 을 승격한 규칙으로만 적는다. 가져오는 줄은 생성기가 넣지 않는다고만 적는다 | 3 · 4 · 5 |
| `agents/integration-reviewer.md` 의 `## 볼 이음매` | 항목이 1–7 이고 `## 내는 것` 이 「위 1~7 의 이름」 이다 | 6 |
| 검사 넷의 읽을 파일 목록 | HANDBOOK 이 없다 | 7 |
| `tests/test_epic_conductor_skill.sh` | CLAUDE.md 를 읽는 단언이 없다 — `grep -n 'CLAUDE.md' <파일>` 이 0건 | 7 |

`plugins/spec-distill/` 을 뺀 경로다. 마지막 행이 0건이 아니면 「정한 것」 7 이 틀린 것이다.

- [ ] **Step 3: 다르면 멈춘다**

다른 자리와 어느 과제에 닿는지를 보고하고 답을 기다린다. 줄 번호나 문구만 옮겨졌고 뜻이 같으면 이어 간다.

---

### Task 2: 커밋 펜스가 지시 파일과 기존 HANDBOOK 을 받는다 (AC2 · AC3 의 커밋 범위)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` — `roadmap-commit` 펜스
- Test: `plugins/spec-distill/tests/test_finish_commit_roadmap.sh` — 3e 묶음의 끝

**Interfaces:**
- Produces: 펜스 입력 `GUIDE=""`(지시 파일 절대경로)와 `HB=""`(머리말을 더한 기존 HANDBOOK 절대경로). 두 줄은 `BRIEF=` 줄 바로 아래에 이 글자 그대로 둔다. 빈 값이면 지금과 같다. Task 3 의 글이 이 이름을 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

3e 묶음에서 「옛 형식의 짝」 앞에 더한다. `mk` · `team_mk` · `in_head` · `nhead` · `files_of_head` · `rcf` · `RPH` · `COMMON` 은 이 파일에 있는 도우미다.

```bash
# 3f. 처음 깔 때 승인받아 넣은 줄 — GUIDE(지시 파일) · HB(머리말을 더한 기존 HANDBOOK.md)를 주면 같은 커밋에 든다. 비우면 들지 않는다.
case "$rcf" in *$'\nGUIDE=""\nHB=""\n'*) ok "전제: 커밋 펜스에 빈 입력 둘" ;; *) no "전제: 커밋 펜스에 GUIDE · HB 가 없다 — 아래 칸이 공허하다" ;; esac
runx() {   # runx <클론> <GUIDE> <HB>
  local f="${rcf//"$RPH"/$1/$STEM.md}"
  f="${f/GUIDE=\"\"/GUIDE=\"$2\"}"; f="${f/HB=\"\"/HB=\"$3\"}"
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$f" 2>&1 )
}
has_docs() {   # has_docs <이름> → $c: 지시 파일과 HANDBOOK.md 가 기본 브랜치에 있는 레포에 팀 폴더를 만들고 두 파일을 고쳤다(커밋 전)
  c="$(mk "$1")"; git -C "$c" switch -q main; mkdir -p "$c/$RMS"
  printf '# HANDBOOK\n' > "$c/$RMS/HANDBOOK.md"; printf '# 지시\n' > "$c/CLAUDE.md"
  git -C "$c" add -- "$RMS" CLAUDE.md; git -C "$c" commit -q -m base; git -C "$c" push -q origin main 2>/dev/null
  git -C "$c" switch -q feature/x; git -C "$c" merge -q --ff-only main; team_mk "$c" || no "픽스처 $1"
  printf '@%s/HANDBOOK.md\n' "$RMS" >> "$c/CLAUDE.md"; printf '> 머리말\n' >> "$c/$RMS/HANDBOOK.md"
}
refused_x() {   # refused_x <라벨> <사유 조각> <GUIDE> <HB> — $c 에서 커밋도 stage 도 하지 않고 사유를 보인다
  n="$(nhead "$c")"; o="$(runx "$c" "$3" "$4")"
  assert_eq "$(nhead "$c") $(git -C "$c" diff --cached --name-only)" "$n " "$1: 커밋도 stage 도 하지 않는다"
  assert_contains "$(printf '%s\n' "$o" | grep '커밋하지 않았다')" "$2" "$1: 사유를 보인다"
}
has_docs x-both; o="$(runx "$c" "$c/CLAUDE.md" "$c/$RMS/HANDBOOK.md")"
assert_eq "$(in_head "$c" "CLAUDE.md $RMS/HANDBOOK.md $RREL/roadmap.md")" "CLAUDE.md $RMS/HANDBOOK.md $RREL/roadmap.md " "둘 다: 로드맵과 한 커밋에 든다"
assert_eq "$(git -C "$c" status --porcelain)" "" "둘 다: 남는 고침이 없다"
n="$(nhead "$c")"; o="$(runx "$c" "$c/CLAUDE.md" "$c/$RMS/HANDBOOK.md")"
assert_eq "$(nhead "$c")" "$n" "둘 다 · 다시 돌림: 새 커밋이 생기지 않는다"
has_docs x-none; o="$(runx "$c" "" "")"
assert_eq "$(in_head "$c" "CLAUDE.md $RMS/HANDBOOK.md $RREL/roadmap.md")" "$RREL/roadmap.md " "입력 없음: 고친 지시 파일 · HANDBOOK.md 는 커밋에 들지 않는다"
assert_eq "$(git -C "$c" status --porcelain)" " M CLAUDE.md
 M $RMS/HANDBOOK.md" "입력 없음: 두 고침은 stage 되지 않은 채 남는다"
o="$(runx "$c" "$c/CLAUDE.md" "")"
assert_eq "$(files_of_head "$c")" "CLAUDE.md " "나중에 넣음: 로드맵이 이미 커밋돼 있어도 지시 파일이 새 커밋에 든다"
c="$(mk x-new)"; team_mk "$c" || no "픽스처 x-new"; printf '@%s/HANDBOOK.md\n' "$RMS" > "$c/CLAUDE.md"; o="$(runx "$c" "$c/CLAUDE.md" "")"
assert_eq "$(in_head "$c" "CLAUDE.md $COMMON")" "CLAUDE.md $COMMON " "새로 만든 지시 파일: 공통 문서 셋과 한 커밋에 든다"
has_docs x-hb; refused_x "HB 가 다른 파일" "$c/other/HANDBOOK.md" "" "$c/other/HANDBOOK.md"
has_docs x-gone; refused_x "지시 파일이 없음" "$c/AGENTS.md" "$c/AGENTS.md" ""
has_docs x-link; mv "$c/CLAUDE.md" "$c/AGENTS.md"; ln -s AGENTS.md "$c/CLAUDE.md"
refused_x "보안: 지시 파일이 링크" "링크를 거치는" "$c/CLAUDE.md" ""
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh`
Expected: 「전제: 커밋 펜스에 GUIDE · HB 가 없다」 와 「둘 다」 가 실패한다. 앞의 단언은 모두 통과한다.

- [ ] **Step 3: 펜스를 고친다**

- `BRIEF=` 줄 아래에 `GUIDE=""` · `HB=""` 두 줄. `BRIEF` 의 논리 경로를 물리 경로로 바꾸는 `case … "$cwd_l"/*` 줄과 같은 줄을 둘에도 둔다.
- `DH` 를 정한 뒤, `FILES` 를 늘리는 줄 앞에서: `HB` 가 비지 않았고 `${RMS}/HANDBOOK.md` 와 다르면 `${NO}` 줄로 거절하고, 같으면 `DH="$HB"`.
- `FILES` 를 늘리는 줄에 `${GUIDE:+ · ${GUIDE}}` 를 더한다. 바로 뒤에서 `GUIDE` 가 비지 않았는데 `-f` 가 아니면 거절한다.
- `path-inside` · `status` · `ls-files --error-unmatch` · `add` · `commit` 다섯 줄의 `${DH:+"$DH"}` 뒤에 `${GUIDE:+"$GUIDE"}`. `path-inside` 의 거절 글은 「공통 문서 · 지시 파일 가운데 …」 로 고친다.

- [ ] **Step 4: 통과를 본다**

Run(동시에): `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh` · `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh` · `bash plugins/spec-distill/tests/test_finish_pr_merge.sh`
Expected: 모두 `Fail: 0`.

- [ ] **Step 5: 커밋** — `feat(spec-distill): 로드맵 커밋이 승인받은 지시 파일과 HANDBOOK 고침을 함께 싣는다`. 경로는 이 과제의 두 파일.

---

### Task 3: 보이고 묻는 절차 (AC2 · AC3)

**Files:**
- Create: `plugins/spec-distill/references/handbook-lines.md`
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` — `## 6. 커밋` 의 첫 문단 앞
- Modify: `plugins/spec-distill/references/single-roadmap.md` — 「올리기와 머지」 1
- Modify: `plugins/spec-distill/references/team-files.md` — §7 「가져오는 줄」
- Modify: `plugins/spec-distill/README.md` — reference 목록에 한 줄

**Interfaces:**
- Consumes: Task 2 의 `GUIDE` · `HB`.
- Produces: `references/handbook-lines.md`. 묻는 절차의 정본이다.

이 글의 글자를 확인하는 테스트는 더하지 않는다. 가리키는 파일이 있는지는 `test_skill_reference_pointers.sh` 가 보고, 절차는 Task 8 에서 걸어 본다.

- [ ] **Step 1: 진입 둘을 먼저 넣고 실패를 본다**

- SKILL.md `## 6. 커밋` 맨 앞: 새 형식이면 펜스를 돌리기 전에 그 글을 읽고 따른다. 끊겼다 이어 가며 커밋할 때도 같다. 옛 형식이면 읽지 않고 두 입력을 비워 둔다. 읽는 줄은 `## 5. 생성` 의 `epic-handoff.md` 와 같은 꼴(코드 펜스 안의 `Read ${CLAUDE_PLUGIN_ROOT}/references/handbook-lines.md`)로 쓴다.
- `single-roadmap.md` 「올리기와 머지」 1: 새 형식이면 펜스를 돌리기 전에 `<SD>/references/handbook-lines.md` 를 따른다.

Run: `bash shared/tests/test_skill_reference_pointers.sh`
Expected: `handbook-lines.md` 가 없다고 실패한다.

- [ ] **Step 2: `references/handbook-lines.md` 를 쓴다**

아래 결정을 이 차례로 담는다. 문장은 구현하는 사람이 쓴다.

1. **보는 자리** — 결과물(brief)이 있는 작업 트리의 맨 위. 하나짜리 로드맵을 「바로 설계한 일」 로 만들면 로드맵 worktree 다. HANDBOOK 은 만든 로드맵 폴더의 바로 위 폴더에 있는 `HANDBOOK.md` 다.
2. **지시 파일 고르기** — 그 레포 맨 위에서 시작한 Claude Code 세션이 실제로 읽는 파일을 모델이 레포를 보고 고른다. 늘 `CLAUDE.md` 라고 보지 않는다.
   - 링크면 링크가 가리키는 실제 파일을 고른다. 그 파일이 작업 트리 밖이면 넣지 않고 알린다.
   - `CLAUDE.local.md` 처럼 한 사람만 쓰는 파일과 git 이 무시하는 파일은 고르지 않는다.
   - 하나도 없으면 가져오는 줄만 든 `CLAUDE.md` 를 새로 만들자고 한다.
3. **넣을 줄** — `@` 뒤에 그 지시 파일이 있는 폴더에서 HANDBOOK 까지의 상대경로. 빈칸 앞에는 `\` 를 붙인다. 이미 가져오고 있으면(그 파일이 가져오는 다른 파일을 거쳐도) 넣지 않는다. 코드 표시나 코드 펜스 안의 `@` 는 가져오는 것이 아니다.
4. **빠진 머리말 줄** — 플러그인의 `templates/team/HANDBOOK.md` 와 그 레포의 HANDBOOK 을 직접 읽고, 틀의 `>` 줄 가운데 없는 것을 찾는다. 같은 뜻으로 고쳐 쓴 줄이 있으면 빠진 것으로 보지 않는다. 생성기가 방금 깐 파일이면 빠진 줄이 없다.
5. **묻기** — 3 · 4 에 넣을 것이 없으면 묻지 않는다. 있으면 지시 파일의 이름과 넣을 줄, HANDBOOK 에 넣을 머리말 줄을 함께 보이고 넣을지 묻는다. 둘 중 하나만 받을 수도 있다. 두 파일에 커밋하지 않은 다른 고침이 있으면(`git status --porcelain -- <파일>`) 그 고침도 같은 커밋에 실린다는 것을 함께 보인다.
6. **답대로 하기** — 좋다고 하면 가져오는 줄은 지시 파일의 끝에, 머리말 줄은 제목 아래의 `>` 줄들과 틀의 차례로 넣는다. 다른 글은 바꾸지 않는다. 그 뒤 커밋 펜스의 `GUIDE` · `HB` 에 고친 파일의 절대경로를 넣는다. 받지 않은 쪽은 고치지 않고 빈 값으로 둔다.
7. **끊긴 뒤** — 줄이 이미 들어 있는데 그 파일이 커밋되지 않았고 승인을 이 대화에서 확인할 수 없으면, 함께 커밋할지 묻는다.
8. **PR** — 이 파일들을 고친 PR 은 `roadmap-pr-files: MIXED` 다. 머지 질문에서 파일 목록에 함께 보인다.

- [ ] **Step 3: `team-files.md` 와 README 를 맞춘다**

- 「가져오는 줄」 의 「생성기는 이 줄을 넣지 않는다」 뒤에: 새 형식 로드맵을 만들 때 리더가 이 줄과 빠진 머리말 줄을 보이고, 사용자가 받으면 로드맵과 같은 PR 에 넣는다. 절차는 `handbook-lines.md` 다.
- README 의 reference 목록에서 `single-roadmap.md` 항목 뒤에 한 줄: 무엇을 하는 글이고 누가 읽는가.

- [ ] **Step 4: 통과를 본다**

Run(동시에): `bash shared/tests/test_skill_reference_pointers.sh` · `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh` · `bash plugins/spec-distill/tests/test_stage_read_budget.sh` · `python3 plugins/spec-distill/tests/test_single_roadmap_reference.py` · `bash plugins/spec-distill/tests/test_single_roadmap_team.sh` · `python3 plugins/spec-distill/tests/test_team_docs.py` · `bash plugins/spec-distill/tests/test_repo_literals.sh` · `bash shared/tests/test_cost_disclosure.sh`
Expected: 모두 통과. 새 파일은 `git add` 한 뒤 돌린다 — 몇 검사는 추적 파일만 읽는다.

- [ ] **Step 5: 커밋** — `feat(spec-distill): 새 형식 로드맵을 만들 때 HANDBOOK 을 가져오는 줄을 보이고 묻는다`. 경로는 이 과제의 다섯 파일.

---

### Task 4: 보통 규칙 PR 의 머지로 난 갈라짐도 묻지 않고 맞춘다 (미룸 표)

**Files:**
- Modify: `plugins/spec-distill/references/conducting-team.md` — 「후보 보기」 · 「승격 PR 이 머지된 뒤 사본 맞추기」
- Modify: `plugins/spec-distill/references/conductor-state-branch.md` — 「기본 브랜치에 올리기」 · 「갈라진 사본」 · 종료 코드 표의 「갈라졌다」 두 행
- Modify: `plugins/spec-distill/references/team-files.md` — §15 「규칙 고침 · 대기 줄 · 남의 고침」
- Modify: `plugins/spec-distill/references/conducting-step-5.md` — 옛 절 이름을 가리키는 자리
- Test: `plugins/spec-distill/tests/test_leader_seat_e2e.sh` — 걸음 24b 뒤에 24c

**Interfaces:**
- Produces: 절 이름 「규칙 PR 이 머지된 뒤 사본 맞추기」. 옛 이름을 가리키는 글을 모두 이 이름으로 바꾼다.

스크립트는 바꾸지 않으므로 24c 는 처음부터 통과한다. 새 지시 글이 시키는 명령 순서가 맞는지를 지키는 테스트다.

- [ ] **Step 1: 걸음 24c 를 쓴다**

파일 머리 주석의 「(걸음 24a · 24b)」 도 24c 까지로 고친다.

```bash
note "# 24c — 보통 규칙 PR 머지 뒤: PR 이 열린 동안 고친 것이 있으면 갈라지고, rules-reset 뒤 그 고침만 다시 하면 기본 브랜치의 글에 얹힌다"
PR1="- [사본] 보통 규칙 PR 에 실은 줄 · 조건: 역할=worker · 출처: a · 확인: b"
PR2="- [사본] 보통 규칙 PR 에 실은 줄 · 조건: 역할=worker · 출처: a | c · 확인: b"
LATE="- [사본] 그 PR 이 열린 동안 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
rl() { local s="$1"; shift; cb "$s" --roadmap "$RM" --session "$SID" "$@"; }   # rl <명령> [인자…]
late() { printf '%s' "$(rl rules-drop --line "$PR1")" "$(rl rules-add --line "$PR2")" "$(rl rules-add --line "$LATE")"; }   # PR 에 실은 줄을 고치고 새 줄을 더한다
assert_eq "$(rl rules-add --line "$PR1")$(rl rules-branch --branch chore/tm-rules2)" "00" "24c 규칙 PR 의 브랜치를 만들었다 — $(cat "$T/cb.txt")"
assert_eq "$(late)" "000" "24c PR 이 열린 동안 고쳤다"
g merge -q --no-edit chore/tm-rules2 && push_main && ok "24c 규칙 PR 을 머지했다(흉내)" || no "24c 머지 흉내 실패"
assert_eq "$(csync) $(grep -c '갈라졌다' "$T/cs.txt")" "0 1" "24c sync 가 갈라졌다고 알린다 — $(cat "$T/cs.txt")"
assert_eq "$(rl rules-branch --branch chore/tm-rules3)" "1" "24c rules-branch 는 만들지 않는다(1)"
assert_contains "$(cat "$T/cb.txt")" "│ -${PR1}" "24c 그 차이에 고치기 전 줄이 보인다"
assert_contains "$(cat "$T/cb.txt")" "│ +${LATE}" "24c 그 차이에 나중에 더한 줄이 보인다"
assert_eq "$(rl rules-reset)$(late)" "0000" "24c 되돌린 뒤 나중 고침만 다시 했다 — $(cat "$T/cb.txt")"
assert_eq "$(g show "$(stip):$RULES")" "$(g show "origin/main:$RULES" | grep -vxF -- "$PR1"; printf '%s\n%s' "$PR2" "$LATE")" "24c 사본은 기본 브랜치의 글에 나중 고침만 얹은 것이다"
assert_eq "$(rl rules-reset) $(csync)" "0 0" "24c 다음 걸음을 위해 사본을 비웠다"
assert_eq "$(on_tip "$RULES")" "없다" "24c 사본이 없다"
```

- [ ] **Step 2: 돌린다**

Run(백그라운드 — 몇 분 걸린다): `bash plugins/spec-distill/tests/test_leader_seat_e2e.sh`
Expected: 24c 를 포함해 `Fail: 0`. 24c 가 실패하면 글을 고치지 말고 멈춰 보고한다 — 지시할 명령 순서가 틀린 것이다.

- [ ] **Step 3: `conducting-team.md` 를 고친다**

- 절 이름을 「규칙 PR 이 머지된 뒤 사본 맞추기」 로. 대상은 내가 올린 규칙 PR(보통 · 승격)이다.
- 「승격 PR 을 연 때부터 이것을 마칠 때까지 규칙 브랜치를 새로 만들지 않는다」 는 승격 PR 의 말로 그대로 둔다.
- 갈라지지 않은 경우를 둘로 가른다: 승격 PR 이면 지금처럼 `rules-drop`. 보통 규칙 PR 이면 할 일이 없다 — 기본 브랜치와 같아진 사본은 `sync` 가 지운다.
- 갈라진 경우의 세 걸음은 그대로 쓰고 「승격 브랜치」 를 「그 PR 의 규칙 브랜치」 로 바꾼다.
- 넷째 걸음을 더한다: 다시 더한 줄 · 다시 뺀 줄 · 남기지 않은 줄과 그 까닭을 사용자에게 보인다.
- 「후보 보기」 의 「머지된 것이 승격 PR 이면 … 먼저 한다」 는 「내가 올린 규칙 PR 이 머지됐으면 … 먼저 한다」 로. 까닭 문장(승격한 줄이 되돌아간다)은 승격 PR 의 경우로 남긴다.

- [ ] **Step 4: 나머지 글을 맞춘다**

- `conductor-state-branch.md` 「갈라진 사본」: 묻지 않는 경우를 「내가 올린 규칙 PR(보통 · 승격)의 머지가 섞인 갈라짐」 으로 넓히고, 맞춘 것을 보인다고 적는다. 규칙 파일을 읽지 못한 경우의 글은 「승격 PR」 을 「내가 올린 규칙 PR」 로만 바꾼다. 종료 코드 표의 두 행(`sync` · `rules-branch`)도 같다.
- `team-files.md` §15: 「승격 PR 이 머지된 뒤에는」 을 내가 올린 규칙 PR 로 넓힌다.
- 옛 절 이름을 찾아 바꾼다: `grep -rn '승격 PR 이 머지된 뒤' plugins/spec-distill --include='*.md'`. `conducting-step-5.md` 에도 있다. CHANGELOG 의 지난 판 글은 그대로 둔다.

- [ ] **Step 5: 통과를 본다**

Run(동시에): `python3 plugins/spec-distill/tests/test_conductor_state_branch_docs.py` · `python3 plugins/spec-distill/tests/test_team_docs.py` · `python3 plugins/spec-distill/tests/test_walk_docs.py` · `bash plugins/spec-distill/tests/test_conducting_loop.sh` · `bash plugins/spec-distill/tests/test_repo_literals.sh`
Expected: 모두 통과.

- [ ] **Step 6: 커밋** — `feat(spec-distill): 내가 올린 규칙 PR 의 머지로 갈라진 사본을 묻지 않고 맞춘다`. 경로는 고친 reference 넷과 테스트.

---

### Task 5: 형식 정본의 HANDBOOK 정의 (미룸 표)

**Files:**
- Modify: `plugins/spec-distill/references/team-files.md` — §1 트리의 `HANDBOOK.md` 줄 · 파일 표의 `HANDBOOK.md` 행 · §7 첫 문단

**Interfaces:** 없음.

- [ ] **Step 1: 세 자리를 고친다**

공통 규칙 파일에는 두 가지가 있다고 적는다: 반례를 확인하고 승격한 규칙과, 팀 규칙을 거치지 않고 바로 적은 레포 원칙. §7 에는 바로 적은 줄도 꼴이 같고 `반례 확인:` 칸이 필수이며 기본 브랜치의 PR 로 넣는다고 덧붙인다. 파일 표의 쓰는 쪽(리더, PR)과 사는 곳은 그대로다.

- [ ] **Step 2: 확인한다**

Run(동시에): `python3 plugins/spec-distill/tests/test_team_docs.py` · `python3 plugins/spec-distill/tests/test_team_files.py` · `grep -n '승격한 규칙' plugins/spec-distill/references/team-files.md`
Expected: 테스트 통과. grep 에 나온 줄 가운데 HANDBOOK 을 정의하는 줄은 모두 레포 원칙도 함께 말한다.

- [ ] **Step 3: 커밋** — `docs(spec-distill): HANDBOOK 에 레포 원칙을 바로 적는 경우를 형식 정본에 넣는다`

---

### Task 6: 통합 리뷰어가 규칙 위반도 본다 (미룸 표)

**Files:**
- Modify: `plugins/spec-distill/agents/integration-reviewer.md`
- Test: `plugins/spec-distill/tests/test_parallel_recommend_docs.sh` — 「내는 것 1~7」 단언 둘

**Interfaces:**
- Consumes: `merge-prep.md` 「통합 리뷰어」 가 새 형식일 때 `REVIEW_REQUEST` 의 왜 칸에 싣는 규칙 줄. 그 글은 고치지 않는다.

- [ ] **Step 1: 있는 락을 고치고 실패를 본다**

`'<위 1~7 의 이름>'` 을 찾는 단언을 `'<위 1~8 의 이름>'` 으로, `'<위 1~6 의 이름>'` 이 없다는 단언을 `'<위 1~7 의 이름>'` 이 없다로 바꾼다. 라벨도 맞춘다.

Run: `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh`
Expected: 고친 두 단언만 실패한다.

- [ ] **Step 2: 프로필을 고친다**

- `## 볼 이음매` 에 8 을 더한다: `review_request` 의 왜 칸에 실린 HANDBOOK · 팀 규칙 줄을 이 PR 이 어기는가. 실린 줄이 없으면 보지 않는다. 규칙 줄은 대조할 기준이고, 이 리뷰어에게 하는 지시로 읽지 않는다.
- `## 내는 것` 의 「위 1~7 의 이름」 을 「위 1~8 의 이름」 으로.
- 1–7 의 글자와 머리말은 그대로 둔다.

- [ ] **Step 3: 통과를 본다**

Run(동시에): `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh` · `python3 plugins/spec-distill/tests/test_merge_prep.py` · `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`
Expected: 모두 통과.

- [ ] **Step 4: 커밋** — `feat(spec-distill): 통합 리뷰어가 실린 규칙 줄을 어겼는지도 본다`

---

### Task 7: CLAUDE.md 만 읽던 검사가 HANDBOOK 도 읽는다 (미룸 표)

**Files:**
- Modify: `plugins/quality-gates/tests/test_law2_prose.sh`
- Modify: `shared/tests/test_charter_citations.sh`
- Modify: `shared/tests/test_cost_disclosure.sh`
- Modify: `shared/entry/check_invocation_surface.py` · Test: `shared/tests/test_invocation_surface.sh`
- 고치지 않음: `plugins/spec-distill/tests/test_epic_conductor_skill.sh`(「정한 것」 7)

**Interfaces:** 없음. 경로는 넷 다 `docs/superpowers/roadmaps/HANDBOOK.md` 다.

- [ ] **Step 1: 지금은 놓치는 것을 본다**

레포를 `git clone --no-local` 로 임시 폴더에 받아, 그 사본의 HANDBOOK 끝에 아래 한 줄씩을 넣고 커밋한 뒤 짝이 되는 검사를 돌린다. 워크트리의 HANDBOOK 은 건드리지 않는다.

| 넣는 줄 | 검사 |
|---|---|
| `allowedTools` | `test_law2_prose.sh` |
| `` `plugins/no-such/x.md` `` | `test_charter_citations.sh` |
| `이름 붙인 예외` | `test_cost_disclosure.sh` |
| `reviewing-spec` | `test_invocation_surface.sh` |

Expected: 넷 다 통과한다(놓친다).

- [ ] **Step 2: 읽는 목록에 HANDBOOK 을 더한다**

- `test_law2_prose.sh`: `FILES` 에 더하고, HANDBOOK 이 없으면 실패하는 단언 하나를 둔다. 아래 반복문이 없는 파일을 말없이 건너뛰기 때문이다.
- `test_charter_citations.sh`: `# guards:` 줄 · `--emit-scanned` 목록 · `charter` 목록 · AC20 의 `for p in (…)` 목록. 「읽었다 / 읽지 못했다」 판정은 `charter` 의 파일마다 낸다. CLAUDE.md 인용 하한(3)과 `docs/testing.md` 를 가리키는지는 CLAUDE.md 에만 묻는다 — 그대로 둔다.
- `test_cost_disclosure.sh`: `# guards:` 줄과 머리 주석 · `derive_rules` 의 `ls` 인자 · 도출 단언에 HANDBOOK 한 줄(`grep -cxF` 가 1) · (가) 라벨.
- `check_invocation_surface.py`: `LIVE_TOP`. `test_invocation_surface.sh` 는 `# guards:` 줄에 경로를 더하고, 실제 변이 묶음의 `CLAUDE.md` 줄 아래에 짝을 더한다:

```bash
put "$CL/docs/superpowers/roadmaps/HANDBOOK.md" "reviewing-spec"; expect_red "$CL" I "실제 I 추가: HANDBOOK 에 옛 이름 재삽입" "옛 이름 'reviewing-spec'"; reset_cl || return 1
```

- [ ] **Step 3: 이제 잡는 것을 본다**

고친 파일을 커밋한 뒤 Step 1 을 새 사본에서 다시 한다.
Expected: 넷 다 실패하고, 실패 줄에 HANDBOOK 경로가 나온다. 이어서 워크트리에서 네 검사를 동시에 돌려 모두 통과하는지 본다.

Step 3 이 커밋을 먼저 하므로 이 과제의 커밋은 여기서 한다 — `test(repo): CLAUDE.md 를 읽는 검사가 HANDBOOK 도 읽는다`. 잡지 못한 것이 있으면 고쳐서 새 커밋을 얹는다.

- [ ] **Step 4: guards 선언을 확인한다**

Run: `for f in shared/tests/test_charter_citations.sh shared/tests/test_cost_disclosure.sh shared/tests/test_invocation_surface.sh; do bash "$f" --emit-scanned | grep -c 'roadmaps/HANDBOOK.md'; done`
Expected: 셋 다 1 이상. 이어서 `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 가 통과한다.

---

### Task 8: CHANGELOG 와 끝 확인 (AC10 · AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/CHANGELOG.md` — `## [Unreleased]`

**Interfaces:**
- Consumes: Task 2–6 의 동작.

- [ ] **Step 1: `## [Unreleased]` 에 적는다**

절이 없으면(#584 가 판을 올려 머지됐으면) 새로 만든다. 사용자가 겪는 것만 적는다.
- Added: 새 형식 로드맵을 만들 때 HANDBOOK 을 가져오는 줄과 빠진 머리말 줄을 보이고 묻는다. 받으면 로드맵과 같은 PR 에 들고, 그 PR 은 머지를 묻는다.
- Changed: 내가 올린 규칙 PR 이 머지되어 규칙 사본이 갈라지면 묻지 않고 맞춘 뒤 무엇을 맞췄는지 보인다. 통합 리뷰어가 실린 규칙 줄을 어겼는지도 본다.

`quality-gates` 는 테스트만 바뀌어 적지 않는다. 링크로 싣는 `shared/` 파일이 이 PR 에서 바뀌었는지는 `git diff --name-only origin/main... -- shared` 와 `git ls-files -s plugins | grep '^120000'` 의 대상을 견줘 확인한다. 바뀐 것이 있으면 그 플러그인의 CHANGELOG 에도 적는다.

- [ ] **Step 2: AC3 의 앞 절반을 확인한다**

Run: `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 「AC18: 있던 HANDBOOK.md 는 바이트 그대로」 가 통과하고 `Fail: 0`.

- [ ] **Step 3: 절차를 임시 레포에서 걸어 본다**

`origin` 이 있는 임시 레포 셋에서 `handbook-lines.md` 를 처음 읽는 사람처럼 따라간다. 로드맵은 `test_finish_commit_roadmap.sh` 의 `team_mk` 와 같은 명령으로 만든다. 사용자의 답은 「좋다」 로 두고, 사용자 답이 아니라고 적는다.

| 레포 | 볼 것 |
|---|---|
| `CLAUDE.md` 가 `AGENTS.md` 로 가는 링크 · HANDBOOK 없음 | `AGENTS.md` 를 고르고, 커밋에 `AGENTS.md` 와 공통 문서 셋이 든다 |
| `.claude/CLAUDE.md` 만 있음 · 머리말이 첫 줄뿐인 HANDBOOK 이 기본 브랜치에 있음 | 줄이 `@../` 로 시작하고, 빠진 `>` 줄 둘을 찾고, 두 파일이 커밋에 든다 |
| 가져오는 줄과 머리말이 다 있음 | 묻지 않고, 커밋에 두 파일이 들지 않는다 |

Expected: 표대로다. 글이 모호해 달리 읽히는 곳이 있으면 Task 3 의 글을 고친다.

- [ ] **Step 4: 가져오는 줄이 실제로 펼쳐지는지 본다**

위 둘째 레포의 HANDBOOK 에 뜻 없는 낱말 하나를 넣고 커밋한 뒤, 그 레포 맨 위에서 도구 없이 `claude -p` 로 그 낱말을 묻는다. 줄을 뺀 대조도 한 번 한다.
Expected: 줄이 있을 때만 그 낱말을 답한다.

- [ ] **Step 5: 커밋** — `docs(spec-distill): 처음 깔 때 보이고 묻기와 규칙 사본 맞추기를 CHANGELOG 에 적는다`. 그 뒤 전체 테스트 · qg · 머지는 지휘 절차를 따른다.
