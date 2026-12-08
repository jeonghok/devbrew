# 시험과 락의 맹점 — 첫 PR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지키려던 것이 망가져도 통과하던 확인 열다섯을 테스트 파일만 고쳐 메우고(둘은 승인받은 대로 지운다), 항목마다 「망가뜨리면 실패한다」 를 실제로 본 결과를 PR 본문 초안에 남긴다.

**Architecture:** 플러그인 코드 · skill 글은 건드리지 않는다. 항목 하나를 고치고 → 커밋하고 → 그 항목의 변이를 넣어 고친 확인이 실패하는지 보고 → 되돌려 작업 트리가 깨끗한지 본다. 보안 갈래 넷(268-5b · RC88 · RC89 · RC92)은 고치기 **전에** 옛 확인으로 변이 넷을 먼저 돌려 「옛 확인은 놓친다」 를 보인다(양성 대조). 새 확인의 글과 변이는 계획 단계에서 레포 밖 클론으로 모두 돌려 봤다 — 아래 기대값은 그 실측이다.

**Tech Stack:** bash 셸 시험(`shared/tests/assert.sh` — macOS 기본 bash 3.2 에서 돈다) · Python 3.9(표준 라이브러리 `ast` · `tokenize` · `unittest`, `pytest` 로 돌린다) · git.

**Spec:** `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` — 이 계획은 그 문서의 첫 PR 몫(§1 「첫 PR — 고침 열다섯」 · §3 첫 PR 의 표 · 처분 열)만 싣는다. 둘째 PR 의 항목 열은 넣지 않는다.

## Global Constraints

- **바꾸는 파일(AC1).** 테스트 파일 열셋과 `docs/removed-tests.md`, 그리고 마지막 과제의 설계문서 `## 미룸` 표 한 행뿐이다. 플러그인 코드 · skill 글 · agent 정의 · reference · 프로필 · README 를 바꾸지 않는다. 로드맵을 더 고치지 않는다(`## 결정 기록` 에 줄을 더하지 않는다).
- **판을 올리지 않는다(AC13).** 테스트 폴더와 `docs/` 만 바꾼다 — `CLAUDE.md` 의 판 올림 규칙에서 제외된 자리다. 이유를 PR 본문 초안에 적는다.
- **테스트 기준.** 모든 고침은 `docs/testing.md` 를 따른다 — 「망가뜨려 보기」 · 「보안 갈래」 · 「지우기 · 합치기 · 줄이기의 승인과 기록」.
- **항목 하나씩 · 변이 전에 커밋.** 변이는 커밋된 깨끗한 작업 트리에서만 넣는다. 되돌린 뒤 `git status --porcelain` 이 비어 있어야 한다.
- **지우기는 승인 표의 둘뿐(AC4).** 설계 §3 첫 PR 의 표 두 행은 사용자가 설계 승인과 함께 승인했다(2026-12-05) — 승인을 기다리는 멈춤을 넣지 않는다. 구현 중에 표와 실제가 다르면(겹침 상대가 바뀌었다 · 지울 줄이 다르다) 지우지 않고 물음 파일로 지휘자에게 돌려보낸다.
- **사라진 항목은 고치지 않는다.** 과제 1 에서 이미 고쳐졌거나 대상이 사라진 것으로 드러난 항목은 고치지 않고 설계 `## 미룸` 표에 처분을 적는다 — 비슷한 다른 확인을 대신 골라 고치지 않는다.
- **열린 PR 이 건드리는 테스트 파일의 항목은 이 PR 에서 하지 않는다**(설계 Constraints · Handoff Context 「건드리면 그 항목은 둘째 PR 로 옮긴다」). 판정은 과제 1 이 구현 시점에 다시 한다.
- **닿는 시험만 돌린다.** 과제마다 고친 테스트 파일과, 그 파일을 이름으로 읽는 다른 확인만 돌린다. 전체 스위트는 구현 과제에 넣지 않는다 — 머지 전에 지휘자가 한 번 대조한다. 그래도 전체 스위트가 꼭 필요하면 지휘자가 구현 과제 글에 준 잠금 줄로만 돌린다. 줄이 없으면 이 줄이다(주인 이름만 과제 글의 것으로 바꾼다) — 잠금을 못 잡으면 주인과 잡은 시각을 보고한다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner i337-e7-impl1 --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'`
- **테스트 명령에 `LC_ALL` 을 붙이지 않는다.** 붙이면 한글 awk 락이 무더기로 실패해 새 실패를 가린다.
- **커밋.** pathspec 으로 한다(`git add -A` 금지). Conventional Commits — `type` · `scope` 는 영어, 설명은 한국어. 메시지 끝에 `Co-Authored-By:` 한 줄(세션이 정한 것).
- **하지 않는 것.** `git stash` · 다른 worktree 의 git 조작 · HEAD 를 뒤로 옮기기 · 공유 임시 폴더의 glob 삭제 · 브랜치 옮기기(브랜치는 `feature/issue-337-test-locks` 그대로).
- **사람에게 쓰는 글**(PR 본문 초안 · 보고 · 물음). 첫 줄에 상태, 끝에 읽는 사람이 할 일. 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 둔다. 쉬운 말 · 제목 · 목록으로 쓴다.
- **알림은 지휘자 몫(AC14).** 구현 담당자는 PR 본문 초안 `## 알린 곳` 절에 바꾼 파일과 한 일의 표를 채워 두는 것까지 한다.

### 자리와 도구

| 이름 | 값 |
|---|---|
| 설계문서 `DESIGN` | `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` |
| 지휘 파일 폴더 `F` | `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files` |
| 변이 도구 묶음 `KIT` | `$F/report/E7/plan1-kit` — `mutate.py` · `mut/<이름>.txt`(변이 서른셋) · `new/<이름>.txt`(새 확인 넷의 글 — 이 문서의 블록과 같다) |
| PR 본문 초안 `DRAFT` | `$F/report/E7/pr1-body-draft.md`(git 이 추적하지 않는다) |
| AC 보고 `ACREPORT` | `$F/report/E7/impl1-ac-report.md`(git 이 추적하지 않는다) |
| 물음 파일 | 지휘자가 구현 과제 글에서 준 경로(없으면 `$F/relay/E7/impl-question-<번호>.md`) |

아래 명령의 `$KIT` · `$DRAFT` · `$ACREPORT` 는 이 표의 값이다 — 셸 변수로 쓰려면 명령 앞에서 값을 넣는다(명령 사이에 셸 상태가 이어지지 않으면 명령마다 넣는다).

### 변이를 넣는 법

```bash
python3 "$KIT/mutate.py" <대상 파일> "$KIT/mut/<이름>.txt" <테스트 명령…>
```

- 대상 파일에 변이를 넣고 → 테스트 명령을 돌리고 → `git checkout -q HEAD -- <대상 파일>` 로 되돌린 뒤 → 작업 트리가 깨끗한지 본다.
- 결과는 끝의 `MUT:` 줄이다.
  - `MUT: 실패(rc N) — 변이를 잡았다 · 되돌림 깨끗` — 그 위에 실패한 확인의 이름이 나온다.
  - `MUT: 통과(rc 0) — 변이가 살아남았다 · 되돌림 깨끗`
- 변이의 옛 글이 대상에 정확히 한 번 있지 않거나 작업 트리가 더러우면 돌지 않고 종료 코드 9 다. 9 가 나오면 그 변이는 «돌지 않은 것» 이다 — 잡은 것으로 적지 않는다. 대상 글이 바뀐 것이니 과제 1 의 「달라진 자리」 로 다룬다.
- `KIT` 가 없으면 각 과제의 변이 표 설명대로 손으로 넣고, 테스트 뒤 `git checkout -q HEAD -- <대상 파일>` 과 `git status --porcelain`(빈 출력)으로 되돌림을 확인한다.
- 긴 시험(`test_reviewing_brief_residue.sh` 약 90초 · `test_review_diff.sh` 약 110초)은 변이 하나에 명령 하나로 돌린다.

### 보안 갈래 판정

설계 §1 이 「계획이 판정」 으로 넘긴 셋을 `docs/testing.md` 「보안 갈래」 목록으로 판정했다.

| 항목 | 판정 | 이유 |
|---|---|---|
| 268-5b | 든다(설계자 판정 그대로) | 믿지 않는 입력의 검증 — 파일 이름 · 루트 경로의 글자를 거른다 |
| RC88 | 든다 | 믿지 않는 입력의 검증 — 원자료를 실은 글이 구조 게이트와 첫 칸 검사를 함께 지나는지 본다. 설계 「테스트할 자리」 가 268-5b 와 같은 경계로 묶었다 |
| RC89 | 든다 | 리뷰 skill 표의 「차단 — 건너뛰지 않는다」 행이다. 「리뷰어 정의의 규칙과 문턱」 에 걸칠 수 있어 애매하다 → 보안 갈래로 다룬다 |
| RC92 | 든다 | 믿지 않는 입력의 검증 — 판결을 받지 못했을 때 멈추는 갈래다 |

보안 갈래의 변이 넷은 삭제(`-del`) · 추가(`-add`) · 반전(`-inv`) · 형태 바꾸기(`-shape`)다(AC3).

## Review Focus

설계가 뜻하지만 항목 표의 「재현」 만으로는 닿지 않는 입력이다. 줄마다 그 확인을 맡은 과제에 시험을 넣었다.

1. **파싱하지 못하는 스크립트가 코퍼스에 든다(RC28).** `ast` 는 문법 오류에서 예외를 낸다 — 조용히 건너뛰어 「옛 글자 없음」 으로 통과하지 않고 「스캐너 rc」 확인이 실패해야 하고, 어느 파일인지 보여야 한다. → 과제 6 의 변이 `rc28-syntax` 와 `ast.parse(text, filename=rel)`.
2. **루트 경로의 다른 위험 글자(268-5b).** 받지 않는 글자는 작은따옴표만이 아니라 제어 글자와 DEL 이다 — 작은따옴표 하나만 시험하면 나머지를 집합에서 빼도 통과한다. → 과제 8 의 루트 셋(작은따옴표 · 탭 · DEL)과 변이 `268-5b-ctl`.
3. **`first_cell` 행이 둘이 된다(RC89).** 뒤에 붙은 둘째 행이 반대로 말해도 첫 행만 보면 통과한다. → 과제 10 의 「행이 하나뿐」 확인과 변이 `rc89-dup`.
4. **root 로 돈다(268-10).** 건너뛰는 칸이 넷(확인 일곱)뿐이고 알림이 한 줄 나오며 나머지는 그대로 통과해야 한다. → 과제 3 의 가짜 `id` 걸음.
5. **한 줄에 옛 층 글자가 둘이다(RC25).** 앞 글자만 「옛 」 을 달았을 때 뒤 글자는 걸려야 한다 — 첫 글자만 보는 구현은 통과시킨다. → 과제 5 의 변이 `rc25-two`.

---

### Task 1: 다시 확인 — 자리 · 열린 PR · 기준 통과 수

**Files:**
- Create: `$DRAFT`(git 밖)
- 읽기만: 아래 표의 파일들

**Interfaces:**
- Produces: 「이 PR 에서 하는 항목」 목록과 항목마다의 기준 통과 수 — 뒤 과제는 여기서 「하지 않는다」 로 판정된 항목의 걸음을 통째로 건너뛴다.

- [ ] **Step 1: 자리 확인** — `git rev-parse --abbrev-ref HEAD` 가 `feature/issue-337-test-locks` 이고 `git status --porcelain` 이 비어 있다. `ls "$KIT/mutate.py" "$KIT/mut" "$KIT/new"` 가 된다(안 되면 「변이를 넣는 법」 의 손으로 하는 길).

- [ ] **Step 2: 열린 PR 이 첫 PR 의 테스트 파일을 건드리는지 본다**

  `gh pr list --state open --limit 100 --json number,headRefName` 으로 번호를 얻고, PR 마다 `gh pr diff <번호> --name-only` 의 출력을 아래 열세 파일과 견준다.

  ```
  plugins/quality-gates/tests/test_governance_no_capability_caps.sh
  plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
  plugins/quality-gates/tests/test_review_diff.sh
  plugins/project-init/tests/test_post_tool_use.py
  plugins/spec-distill/tests/test_conductor_e2e.sh
  plugins/spec-distill/tests/test_resume_candidate_names.sh
  plugins/spec-distill/tests/test_bundle_coverage.sh
  plugins/spec-distill/tests/test_stage_words.sh
  plugins/spec-distill/tests/test_legacy_literals.sh
  plugins/spec-distill/tests/test_stage_prose_trim.sh
  plugins/spec-distill/tests/test_first_cell_check.py
  plugins/spec-distill/tests/test_reviewing_brief_residue.sh
  plugins/spec-distill/tests/test_check_brief.sh
  ```

  - 계획 단계에서 본 것(2026-12-05 15:55 무렵, 열린 PR 열하나): 선택지 설명을 걷는 PR(#391)이 `test_critiquing_artifacts_skill.sh` 와 `test_stage_prose_trim.sh` 를 건드린다. 나머지 열은 열세 파일을 건드리지 않는다.
  - **규칙:** 열린 PR 이 건드리는 파일의 항목은 이 PR 에서 하지 않는다 — 그 항목의 걸음을 건너뛰고 `$DRAFT` 의 「다시 확인에서 본 것」 에 「둘째 PR 로 옮김 — 열린 PR <번호> 가 그 파일을 건드린다」 로 적는다. 그 PR 이 이미 머지돼 이 브랜치에 들어와 있으면 그 항목을 한다(자리는 Step 3 의 글로 다시 찾는다).
  - 승인 표의 행이 걸린 파일(`test_governance_no_capability_caps.sh` · `test_conductor_e2e.sh`)을 열린 PR 이 건드리면 지우지 않고 물음 파일로 지휘자에게 돌려보낸 뒤, 나머지 과제를 계속한다.
  - `docs/removed-tests.md` 는 이 판정에서 뺀다 — 확인을 지우는 PR 마다 끝에 줄을 덧붙이는 기록 파일이라 열린 PR 일곱이 함께 건드린다. 끝 줄 충돌은 뒤에 머지되는 쪽이 줄을 다시 맞춘다.

- [ ] **Step 3: 열다섯 자리를 글로 다시 찾는다** — 줄 번호가 아니라 아래 글이 든 줄의 수로 본다(`grep -cF -- '<글>' <파일>`). 수가 다르면 그 항목은 「달라진 자리」 다.

  | 항목 | 파일(`plugins/` 아래) | 찾을 글 | 줄 수 |
  |---|---|---|---|
  | 266-6 | `quality-gates/tests/test_governance_no_capability_caps.sh` | `for f in plugins/quality-gates/README.md plugins/plugin-audit/README.md plugins/plugin-audit/skills/plugin-audit/SKILL.md; do` | 1 |
  | 266-6 | `plugin-audit/skills/plugin-audit/SKILL.md` | `이 감사의 compounding 은` — 그 줄에 `락 · 스크립트 · skill 이면 그것을 고친다` 가 함께 있다 | 1 |
  | 266-8 | `project-init/tests/test_post_tool_use.py` | `self.assertFalse(p.match("docs/x"))` | 1 |
  | 266-16 | `spec-distill/tests/test_conductor_e2e.sh` | `원장에 approval 하위 명령이 없다(argparse rc 2)` | 1 |
  | 266-16 | `spec-distill/tests/test_conductor_e2e.sh` | `SCALE` | 2 |
  | 266-16 | `spec-distill/tests/test_conductor_ledger.py` | `class RetiredApproval(Repo):` — 그 시험이 종료 코드 2 · `invalid choice` · `'%s'" % cmd` 를 함께 문다 | 1 |
  | 266-18 | `quality-gates/tests/test_critiquing_artifacts_skill.sh` | `assert_contains "$E3" 'effective_max_rounds' "E3 effective_max_rounds"` | 1 |
  | 266-18 | `quality-gates/skills/artifact-critique/SKILL.md` | `` `effective_max_rounds:` 값을 읽어 `` · `` 최대 `<effective_max_rounds>`라운드 `` | 각 1 |
  | 268-5b | `spec-distill/tests/test_resume_candidate_names.sh` | `3: 허용 글자 밖 상태 파일 경로를 직접 넘기면 REJECT` | 1 |
  | 268-10 | `spec-distill/tests/test_bundle_coverage.sh` | `chmod 000 "$T/repo` | 4 |
  | RC25 | `spec-distill/tests/test_stage_words.sh` | `bool(LAYER.search(line)) and "옛 " not in line` · `LAYER.search(line) and "옛 " in line:` | 각 1 |
  | RC28 | `spec-distill/tests/test_legacy_literals.sh` | `STEM_F` · `FSTRING_MIDDLE` | 각 3 |
  | RC60 | `spec-distill/tests/test_stage_prose_trim.sh` | `grep -cx '4옵션'` | 1 |
  | RC61 | `spec-distill/tests/test_stage_prose_trim.sh` | `'경고 원장에 남지 않는다'` | 1 |
  | RC61 | `spec-distill/skills/intent-sync/SKILL.md` | `` `handoff` · `raw-source` 행은 경고 원장 `` | 1 |
  | RC88 | `spec-distill/tests/test_first_cell_check.py` | `for name in ("제목과 코드", "긴 펜스"):` | 1 |
  | RC88 | `spec-distill/tests/test_raw_source_text.py` | `LOADABLE = {` — 항목이 일곱이다 | 1 |
  | RC89 | `spec-distill/tests/test_reviewing_brief_residue.sh` | `RS 문면: vc_rc 표에 first_cell 행이 있다` | 1 |
  | RC89 | `spec-distill/skills/reviewing-brief/SKILL.md` | `` `1`(`first_cell`) ``(표의 그 행) | 1 |
  | RC92 | `spec-distill/tests/test_reviewing_brief_residue.sh` | `# RS 문면 — vc_rc 표의 두 행과` | 1 |
  | RC92 | `spec-distill/skills/reviewing-brief/SKILL.md` | `원자료 판결을 받지 못했다(rc ${rs_rc})` | 1 |
  | RC103 | `quality-gates/tests/test_review_diff.sh` | `case_branch_holding_same_name_worktree`(정의와 호출) | 2 |
  | RC103 | `quality-gates/tests/test_review_diff.sh` | `# 걸러진 diff 는 남길 경로를 묶음으로 나눠 부른다` | 1 |
  | RC68 | `spec-distill/tests/test_check_brief.sh` | `audit 5섹션` — 2 · 76줄. `spec-distill/scripts/check_brief.py` 의 `AUDIT_SECTIONS` 는 일곱이다 | 2 |

  - 「달라진 자리」 가 나오면: 대상이 사라졌거나 이미 고쳐졌으면 고치지 않고 마지막 과제에서 설계 `## 미룸` 표에 처분 행을 더한다. 승인 표의 행(266-6 · 266-16)이면 지우지 않고 물음 파일로 돌려보낸다. 글만 조금 바뀌어 같은 빈틈이 그대로면 그 글에서 고친다.

- [ ] **Step 4: 기준 통과 수를 잰다** — 하는 항목의 파일마다 한 번 돌려 끝 줄을 `$DRAFT` 에 적는다. 계획 단계의 값(커밋 `96654749c`)과 다르면 그 수를 기준으로 쓴다. 실패가 있으면 이름을 적고 멈춰 보고한다(이 PR 이 만든 실패가 아니다).

  | 파일 | 명령 | 계획 단계의 값 |
  |---|---|---|
  | `test_governance_no_capability_caps.sh` | `bash plugins/quality-gates/tests/<파일>` | 72 |
  | `test_critiquing_artifacts_skill.sh` | 같은 꼴 | 99 |
  | `test_review_diff.sh` | 같은 꼴 | 564 |
  | `test_post_tool_use.py` | `python3 -m pytest -q plugins/project-init/tests/test_post_tool_use.py` | 65 passed |
  | `test_conductor_e2e.sh` | `bash plugins/spec-distill/tests/<파일>` | 39 |
  | `test_resume_candidate_names.sh` | 같은 꼴 | 11 |
  | `test_bundle_coverage.sh` | 같은 꼴 | 104 |
  | `test_stage_words.sh` | 같은 꼴 | 22 |
  | `test_legacy_literals.sh` | 같은 꼴 | 20 |
  | `test_stage_prose_trim.sh` | 같은 꼴 | 69 |
  | `test_first_cell_check.py` | `python3 -m pytest -q plugins/spec-distill/tests/test_first_cell_check.py` | 31 passed |
  | `test_reviewing_brief_residue.sh` | `bash plugins/spec-distill/tests/<파일>` | 166 |
  | `test_check_brief.sh` | 같은 꼴 | 565 |

- [ ] **Step 5: `$DRAFT` 의 뼈대를 만든다** — 절 제목만: `## 요약`(첫 줄에 상태) · `## 항목마다 한 일`(항목 · 파일 · 한 일 · 통과 수 앞 → 뒤) · `## 변이 결과`(항목 · 변이 · 고친 확인 · 옛 확인[보안 갈래만]) · `## 지운 확인의 승인 표`(설계 §3 첫 PR 의 표 두 행을 그대로) · `## 처분 열`(설계 `## 미룸` 표를 그대로) · `## 다시 확인에서 본 것` · `## 판을 올리지 않은 이유` · `## 알린 곳`(바꾼 파일 · 한 일 표 — 알림은 지휘자가 PR 을 열 때 한다) · `## 남은 일`. Step 2 · 3 · 4 에서 본 것을 「다시 확인에서 본 것」 에 적는다. 커밋할 것은 없다.

---

### Task 2: 승인받은 지우기 둘 — 266-6 · 266-16 (AC4 · AC5)

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(세 파일 `for` 루프)
- Modify: `plugins/spec-distill/tests/test_conductor_e2e.sh`(「2 — 표지」 절)
- Modify: `docs/removed-tests.md`(`## 항목` 끝에 두 줄)
- 변이 대상(되돌린다): `plugins/plugin-audit/skills/plugin-audit/SKILL.md` · `plugins/spec-distill/scripts/conductor_ledger.py`

**266-6 — plugin-audit SKILL 은 그 걸음 줄로 좁히고 README 둘의 확인은 지운다**

- [ ] **Step 1: 세 파일 루프(`for f in … done` 세 줄)를 아래로 바꾼다**

```bash
# plugin-audit SKILL 의 종료 보고 걸음에서 「이 감사의 compounding 은 …」 을 말하는 그 줄 안에서 문다 — 문장이 다른 문단으로
# 옮겨 가면 실패한다. README 둘의 같은 확인은 지웠다(사람만 읽는 글 — docs/removed-tests.md).
PA_SKILL=plugins/plugin-audit/skills/plugin-audit/SKILL.md
assert_contains "$(grep -F '이 감사의 compounding 은' "$PA_SKILL")" '락 · 스크립트 · skill 이면 그것을 고친다' \
  "plugin-audit SKILL 의 종료 보고 걸음 줄이 같은 뜻"
```

- [ ] **Step 2: 돌린다** — `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh` → `Total: 70 | Pass: 70 | Fail: 0`(72 에서 README 둘 몫 2 가 준다 — 승인 표 둘째 행).

- [ ] **Step 3: 기록 한 줄** — `docs/removed-tests.md` `## 항목` 끝에(날짜는 지운 날, PR 번호는 자리표시 그대로 둔다):

  `- <지운 날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「plugins/quality-gates/README.md 가 같은 뜻」 · 「plugins/plugin-audit/README.md 가 같은 뜻」 · 지키던 것: README 둘이 「락 · 스크립트 · skill 이면 그것을 고친다」 를 말한다 · 판정: 지우기(첫째 줄 — 사람만 읽는 글이라 깨져도 누구에게 무엇이 잘못되는지 댈 수 없다) · 지금 지키는 것: 없음 — 받아들임(같은 문장을 무는 확인은 plugin-audit SKILL 의 것 하나만 남는다) · PR #<번호>`

- [ ] **Step 4: 커밋** — pathspec 은 테스트 파일과 `docs/removed-tests.md`. 메시지: `test(qg): plugin-audit skill 의 락 문장 확인을 그 걸음 줄로 좁히고 README 둘의 확인을 지운다 (266-6)`.

- [ ] **Step 5: 변이** — `python3 "$KIT/mutate.py" plugins/plugin-audit/skills/plugin-audit/SKILL.md "$KIT/mut/266-6.txt" bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh`

  | 변이 | 무엇을 바꾸나 | 옛 확인(계획 단계 실측) | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-6` | 그 문장을 걸음 줄에서 떼어 다음 문단으로 옮긴다(`맡는다 — 그 버그를 …` → `맡는다.` + 빈 줄 + `그 버그를 …`) | 통과(놓침) | `✗ plugin-audit SKILL 의 종료 보고 걸음 줄이 같은 뜻` — 일흔 가운데 하나 실패 |

  결과 줄을 `$DRAFT` 「변이 결과」 에 적는다.

**266-16 — 종료 코드만 보던 줄을 지운다(사유까지 무는 확인이 따로 있다)**

- [ ] **Step 6: 겹침 상대를 다시 연다(AC4)** — `plugins/spec-distill/tests/test_conductor_ledger.py` 의 `RetiredApproval.test_retired_subcommands_are_unknown` 이 `approval` 에 대해 `returncode == 2` · `"invalid choice"` · `"'approval'"` 셋을 함께 무는지 읽는다. 그리고 되살린 `approval` 을 그 시험이 잡는지 본다:

  `python3 "$KIT/mutate.py" plugins/spec-distill/scripts/conductor_ledger.py "$KIT/mut/266-16.txt" python3 -m pytest -q plugins/spec-distill/tests/test_conductor_ledger.py -k RetiredApproval`

  | 변이 | 무엇을 바꾸나 | 기대 |
  |---|---|---|
  | `266-16` | 원장 파서에 `approval` 하위 명령을 되살린다(`define(sub.add_parser(name))` 루프 뒤에 `sub.add_parser("approval").add_argument("--scale")`) | `FAILED …::RetiredApproval::test_retired_subcommands_are_unknown` · `MUT: 실패` |

  - 같은 변이를 `bash plugins/spec-distill/tests/test_conductor_e2e.sh` 로 돌리면 통과한다(계획 단계 실측 — 지울 줄은 `--roadmap` 이 없어서 나는 다른 까닭의 종료 코드 2 도 받는다). 이 결과도 적는다.
  - 겹침 상대가 그 셋을 물지 않거나 변이를 잡지 못하면 **지우지 않고** 물음 파일로 돌려보낸다.

- [ ] **Step 7: 지운다** — `test_conductor_e2e.sh` 에서
  - `L approval --roadmap "$RM" --session "$SID" --scale "$SCALE" >/dev/null 2>&1; assert_eq "$?" "2" "원장에 approval 하위 명령이 없다(argparse rc 2)"` 줄을 지운다.
  - 그 줄에서만 쓰던 `SCALE="남은 에픽 2(E1 · E2) · agent 약 6 · 순서 E1 → E2"` 줄을 지운다.
  - 주석 `# 2 — 표지 · 규모 공시(원장에 승인 하위 명령이 없다)` 를 `# 2 — 표지(원장에 approval 하위 명령이 없다는 것은 test_conductor_ledger.py 의 RetiredApproval 이 종료 코드와 사유로 문다)` 로 바꾼다.

- [ ] **Step 8: 돌린다** — `bash plugins/spec-distill/tests/test_conductor_e2e.sh` → `Total: 38 | Pass: 38 | Fail: 0`(39 에서 1 이 준다 — 승인 표 첫째 행).

- [ ] **Step 9: 기록 한 줄** — `docs/removed-tests.md` `## 항목` 끝에:

  `- <지운 날> · plugins/spec-distill/tests/test_conductor_e2e.sh 「원장에 approval 하위 명령이 없다(argparse rc 2)」 · 지키던 것: 지운 하위 명령 approval 이 되살아나지 않는다 · 판정: 겹침(둘째 줄 — 같은 것을 다른 테스트가 종료 코드와 사유로 지킨다) · 지금 지키는 것: plugins/spec-distill/tests/test_conductor_ledger.py `RetiredApproval.test_retired_subcommands_are_unknown` · PR #<번호>`

- [ ] **Step 10: 커밋** — `test(spec-distill): 종료 코드만 보던 approval 확인을 지운다 — 사유까지 무는 확인이 따로 있다 (266-16)`. `$DRAFT` 「남은 일」 에 「`docs/removed-tests.md` 의 이 PR 두 줄 끝 `PR #<번호>` 를 PR 을 연 뒤 번호로 채운다」 를 적는다.

---

### Task 3: 작은 조이기 셋 — 266-8 · 268-10 · RC68 (AC5 · AC7 · AC8)

**Files:**
- Modify: `plugins/project-init/tests/test_post_tool_use.py`(`test_rule_without_docs_rejects_docs_branch`)
- Modify: `plugins/spec-distill/tests/test_bundle_coverage.sh`(`chmod 000` 네 칸)
- Modify: `plugins/spec-distill/tests/test_check_brief.sh`(머리 주석 2 · 3줄)
- 변이 대상(되돌린다): `plugins/project-init/hooks/post-tool-use.py`

**266-8 — 양성 대조를 더한다**

- [ ] **Step 1:** `self.assertFalse(p.match("docs/x"))` 줄 바로 뒤에 넣는다.

```python
        for ok in ("chore/x", "feature/x", "fix/x"):   # 양성 대조 — 남은 접두는 여전히 받는다
            self.assertTrue(p.match(ok), ok)
```

- [ ] **Step 2: 돌린다** — `python3 -m pytest -q plugins/project-init/tests/test_post_tool_use.py` → `65 passed`.
- [ ] **Step 3: 커밋** — `test(project-init): docs 를 뺀 규칙 시험에 남은 접두의 양성 대조를 더한다 (266-8)`.
- [ ] **Step 4: 변이** — `python3 "$KIT/mutate.py" plugins/project-init/hooks/post-tool-use.py "$KIT/mut/266-8.txt" python3 -m pytest -q plugins/project-init/tests/test_post_tool_use.py -k ThisRepoBranchStrategyTest`

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-8` | 규칙 정규식에 `docs` 가 없으면 아무 접두도 받지 않는 `^$` 로 읽게 한다 | 통과(놓침) | `FAILED …::ThisRepoBranchStrategyTest::test_rule_without_docs_rejects_docs_branch` · `1 failed, 5 passed` |

**268-10 — root 일 때 권한에 기대는 네 칸을 건너뛰고 알린다**

- [ ] **Step 5:** `cp -R "$R" "$T/repo4"; chmod 000 …` 줄 바로 위(라벨 `N17: 셀 수 없음 사유가 깨진 표를 댄다` 가 든 줄 바로 뒤)에 넣는다.

```bash
# root 로 돌면 chmod 000 이 읽기를 막지 못한다 — 권한에 기대는 네 칸(repo4 · repo5 · repo6 · repo7 의 못 읽는 갈래)은 건너뛰고 한 줄로 알린다.
IS_ROOT=0; [ "$(id -u)" = "0" ] && IS_ROOT=1
[ "$IS_ROOT" = 0 ] || note "root 로 돌아 chmod 000 이 읽기를 막지 못한다 — 권한에 기대는 칸 넷(못 읽는 설계문서 · 무관한 못 읽는 문서 · 못 읽는 폴더 · 브랜치 블록의 상위 폴더)을 건너뛴다"
```

- [ ] **Step 6:** 아래 네 구간을 각각 `if [ "$IS_ROOT" = 0 ]; then` … `fi` 로 감싸고 안쪽을 두 칸 들인다. 구간은 첫 줄부터 끝 줄까지 이어진 줄 전부다(권한을 되돌리는 `chmod 644` · `chmod 755` 줄과 `out=` 줄이 안에 든다). 구간 위의 설명 주석과 그 밖의 줄(`mk_branch_r8` · repo7 의 양성 짝 · 「spec 이 아직 없으면」 칸)은 밖에 둔다.

  | 칸 | 첫 줄 | 끝 줄(그 확인의 라벨) | 줄 수 | 확인 수 |
  |---|---|---|---|---|
  | repo4 | `cp -R "$R" "$T/repo4"; chmod 000 …` | `N17: 셀 수 없음 사유가 못 읽은 문서를 댄다` | 5 | 2 |
  | repo5 | `cp -R "$R" "$T/repo5"; printf 'x\n' > …` | `N17: 기각 없는 S8 만 그 못 읽은 문서 때문에 셀 수 없음이다` | 5 | 2 |
  | repo6 | `cp -R "$R" "$T/repo6"; chmod 000 …` | `N17: 설계문서 폴더를 못 읽으면 그 폴더의 묶음이 배정받은 S8 · S9 는 셀 수 없음이다` | 4 | 1 |
  | repo7 | `chmod 000 "$T/repo7/docs/superpowers/specs/sub"` | `브랜치 블록: 셀 수 없음 사유가 못 읽은 문서를 댄다` | 5 | 2 |

- [ ] **Step 7: root 가 아닌 환경** — `bash -n plugins/spec-distill/tests/test_bundle_coverage.sh` 통과 · `bash plugins/spec-distill/tests/test_bundle_coverage.sh` → `Total: 104 | Pass: 104 | Fail: 0`(앞과 같다 — AC7).

- [ ] **Step 8: root 흉내(Review Focus 4)** — `0` 을 내는 가짜 `id` 를 임시 폴더에 두고 `PATH` 앞에 둔다.

```bash
mkdir -p "$TMPDIR/fakebin" && printf '#!/bin/sh\necho 0\n' > "$TMPDIR/fakebin/id" && chmod +x "$TMPDIR/fakebin/id"
PATH="$TMPDIR/fakebin:$PATH" bash plugins/spec-distill/tests/test_bundle_coverage.sh | grep -E 'root 로 돌아|^  ✗ |^Total: '
```

  기대: 알림 줄(`root 로 돌아 chmod 000 이 …`)이 정확히 한 줄 · `Total: 97 | Pass: 97 | Fail: 0`(104 − 7).

- [ ] **Step 9: 커밋** — `test(spec-distill): root 로 돌 때 권한에 기대는 네 칸을 건너뛰고 알린다 (268-10)`. 변이는 없다(지키는 것이 바뀌지 않는다) — `$DRAFT` 에 Step 7 · 8 의 두 수를 적는다.

**RC68 — 머리 주석을 지금 섹션 수로**

- [ ] **Step 10:** `test_check_brief.sh` 2 · 3줄을 아래로 바꾼다. 76줄의 `# T2: audit 5섹션을 각각 제거 → red ×5` 는 사실이라 둔다.

```bash
# check_brief.py gate (2파일 계약) — payload 8섹션 + audit 7섹션.
# T1/T2  — 각 섹션 제거 시 red (payload 8 / audit 앞 다섯 — §6 은 U2-T2), 런타임 생성 픽스처.
```

- [ ] **Step 11: 돌린다** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_check_brief.sh` → `Total: 565 | Pass: 565 | Fail: 0`(앞과 같다 — AC8).
- [ ] **Step 12: 커밋** — `test(spec-distill): check_brief 시험의 머리 주석을 지금 audit 섹션 수로 고친다 (RC68)`.

---

### Task 4: 열린 PR 과 겹치는 파일의 셋 — 266-18 · RC60 · RC61 (AC2)

과제 1 Step 2 가 「하지 않는다」 로 판정했으면 이 과제를 통째로 건너뛴다(계획 단계에는 선택지 설명을 걷는 PR(#391)이 두 파일을 건드리고 있었다).

**Files:**
- Modify: `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`(E3 의 `effective_max_rounds` 줄)
- Modify: `plugins/spec-distill/tests/test_stage_prose_trim.sh`(`4옵션` 줄 · 경고 표 줄)
- 변이 대상(되돌린다): `plugins/quality-gates/skills/artifact-critique/SKILL.md` · `plugins/spec-distill/skills/intent-sync/SKILL.md`

**266-18 — 두 자리를 각각 문다**

- [ ] **Step 1:** `assert_contains "$E3" 'effective_max_rounds' "E3 effective_max_rounds"` 한 줄을 아래 세 줄로 바꾼다.

```bash
# E3 의 두 자리를 각각 문다 — 한도를 읽는 문장(콜론 꼴)과 질문 틀의 상한 자리(꺾쇠 꼴). 하나를 지우면 다른 하나로 통과하지 않는다.
assert_contains "$E3" '`effective_max_rounds:` 값을 읽어' "E3 effective_max_rounds: 한도 값을 읽는 문장"
assert_contains "$E3" '최대 `<effective_max_rounds>`라운드' "E3 effective_max_rounds: 질문 틀의 상한 자리"
```

- [ ] **Step 2: 돌린다** — `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` → 기준 + 1(계획 단계: `Total: 100 | Pass: 100 | Fail: 0`).
- [ ] **Step 3: 커밋** — `test(qg): E3 의 effective_max_rounds 두 자리를 각각 문다 (266-18)`.
- [ ] **Step 4: 변이 둘** — 대상 `plugins/quality-gates/skills/artifact-critique/SKILL.md`, 테스트는 Step 2 의 명령.

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-18-a` | 질문 틀의 `` 최대 `<effective_max_rounds>`라운드 `` → `최대 5라운드` | 통과(놓침) | `✗ E3 effective_max_rounds: 질문 틀의 상한 자리` |
  | `266-18-b` | `` `effective_max_rounds:` 값을 읽어 `` → `한도 값을 읽어` | 통과(놓침) | `✗ E3 effective_max_rounds: 한도 값을 읽는 문장` |

**RC60 — 앞뒤 공백이 있어도 센다**

- [ ] **Step 5:** `grep -cx '4옵션'` 이 든 줄을 아래로 바꾼다.

```bash
assert_eq "$(grep -cE '^[[:space:]]*4옵션[[:space:]]*$' "$ROOT/$IS" || true)" "0" "AC29 ⑥: 끊긴 「4옵션」 줄이 없다(앞뒤 공백이 있어도)"
```

- [ ] **Step 6: 돌리고 커밋** — `bash plugins/spec-distill/tests/test_stage_prose_trim.sh` → 기준과 같은 수(계획 단계: 69). 커밋: `test(spec-distill): 끊긴 「4옵션」 줄을 앞뒤 공백이 있어도 센다 (RC60)`.

**RC61 — 그 문장이 든 줄에서 두 이름을 함께 본다**

- [ ] **Step 7:** `has   "$IS" '경고 원장에 남지 않는다' "경고 표 행 이름 둘: …"` 한 줄을 아래로 바꾼다.

```bash
# 그 문장이 든 줄에서 두 행 이름을 함께 본다 — 하나를 빼면 실패한다.
grep -F '경고 원장에 남지 않는다' "$ROOT/$IS" | grep -F '`handoff`' | grep -qF '`raw-source`' \
  && ok "경고 표 행 이름 둘: handoff · raw-source 행이 원장 밖이라고 적는다" \
  || no "경고 표 행 이름 둘: 「경고 원장에 남지 않는다」 줄에 handoff · raw-source 가 함께 있지 않다 ($IS)"
```

- [ ] **Step 8: 돌리고 커밋** — 같은 명령 → 기준과 같은 수(69). 커밋: `test(spec-distill): 경고 표 문장을 그 줄의 두 행 이름과 함께 문다 (RC61)`.
- [ ] **Step 9: 변이 둘** — 대상 `plugins/spec-distill/skills/intent-sync/SKILL.md`, 테스트는 Step 6 의 명령.

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `rc60` | 「…경고 원장에 남지 않는다 — 게이트 앞 글에만 있다.」 줄 뒤에 끝에 공백이 붙은 `4옵션 ` 줄을 더한다 | 통과(놓침) | `✗ AC29 ⑥: 끊긴 「4옵션」 줄이 없다(앞뒤 공백이 있어도)` |
  | `rc61` | `` `handoff` · `raw-source` 행은 경고 원장 `` → `` `raw-source` 행은 경고 원장 `` | 통과(놓침) | `✗ 경고 표 행 이름 둘: 「경고 원장에 남지 않는다」 줄에 handoff · raw-source 가 함께 있지 않다` |

- [ ] **Step 10: 겹침 메모** — 그 PR 이 아직 열려 있는데 이 과제를 했다면(지휘자가 그렇게 정했을 때만) `$DRAFT` 「남은 일」 에 적는다: 「`test_critiquing_artifacts_skill.sh` 의 E3 줄 묶음에서 그 PR 과 충돌한다 — 푸는 법: 그 PR 쪽 줄을 받고 `'effective_max_rounds'` 한 줄 대신 이 PR 의 세 줄을 둔다. 합친 나무에서 이 PR 의 두 확인은 통과한다(계획 단계에 클론에서 합쳐 봤다).」

---

### Task 5: RC25 — 「옛 」 규칙을 층 글자 앞 열 글자로 좁힌다 (AC2 · AC6)

**Files:**
- Modify: `plugins/spec-distill/tests/test_stage_words.sh`(주석 · `layer_hit` · 받은 줄 세기 · `EXEMPT`)
- 변이 대상(되돌린다): `plugins/spec-distill/README.md`

고른 길: 단순한 거리 규칙 + 면제 셋. 「같은 구절」 을 흉내 내는 파서는 새 맹점이 된다. 새로 걸리는 세 줄의 글은 고치지 않는다.

- [ ] **Step 1: 주석** — `# 옛 층 글자 — 스크립트 밖 글에서는 같은 줄에 「옛 」 이 있을 때만 받는다(옛 기록을 가리키는 말).` 한 줄을 아래 두 줄로 바꾼다.

```python
# 옛 층 글자 — 스크립트 밖 글에서는 그 글자 바로 앞 열 글자 안에 「옛 」 이 있을 때만 받는다(옛 기록을 가리키는 말).
# 줄 어딘가에 「옛 」 이 있다고 그 줄의 층 글자를 모두 받지는 않는다. 옛 기록을 가리키지만 이 꼴에 안 드는 줄은 면제 목록에 이유와 함께 둔다.
```

- [ ] **Step 2: `layer_hit`** — 함수 두 줄(`def layer_hit(rel, line):` 과 그 `return`)을 아래로 바꾼다. 그 함수 앞뒤에 원래 있던 빈 줄 둘씩은 그대로 둔다.

```python
OLD_WINDOW = 10


def layer_ok(line, m):
    return "옛 " in line[max(0, m.start() - OLD_WINDOW):m.start()]


def layer_hit(rel, line):
    return not rel.endswith(".py") and any(not layer_ok(line, m) for m in LAYER.finditer(line))
```

- [ ] **Step 3: 받은 줄 세기** — `if not rel.endswith(".py") and LAYER.search(line) and "옛 " in line:` 을 아래로 바꾼다(받은 줄 = 층 글자가 있고 걸리지 않은 줄). 받은 줄 수를 숫자로 고정하는 확인은 두지 않는다(AC6).

```python
        if not rel.endswith(".py") and LAYER.search(line) and not layer_hit(rel, line):
```

- [ ] **Step 4: 면제 셋** — `EXEMPT` 목록 끝(닫는 `]` 앞)에 더한다.

```python
    ("plugins/spec-distill/references/research-claims.md", "`docs/archive/interview/2026-07-12-project-init-audit-interview.md`",
     "옛 기록의 실제 파일 경로 — 「옛 기록」 이 경로 앞에 있지만 경로가 길어 층 글자까지 열 글자를 넘는다"),
    ("plugins/spec-distill/references/roadmap-ontology.md", "`source_interview` → 옛 문서의 에픽 묶음",
     "옛 머리 키가 가리키는 곳을 적은 표 칸 — 「옛 」 이 그 글자 뒤에 온다"),
    ("plugins/spec-distill/skills/context-build/SKILL.md", "(옛 기록은 `interview-seed` · `interview-state`)",
     "옛 종류 글자 둘을 한 괄호에 늘어놓았다 — 둘째 글자는 「옛 」 에서 열 글자를 넘는다"),
```

- [ ] **Step 5: 돌린다** — `bash plugins/spec-distill/tests/test_stage_words.sh` → 기준과 같은 수(계획 단계: `Total: 22 | Pass: 22 | Fail: 0`). 출력의 `「옛 」 규칙으로 받은 줄 수: 17` · `면제한 줄 수: 5` 와 「면제 목록의 줄이 모두 아직 쓰인다」 통과를 본다.
  - 새로 걸리는 줄이 이 셋이 아니면(그사이 글이 바뀌었다) 그 줄의 글을 고치지 않는다 — 옛 기록을 가리키는 줄이면 같은 꼴로 면제에 이유와 함께 올리고, 아니면 멈춰 물음 파일로 돌려보낸다.
- [ ] **Step 6: 커밋** — `test(spec-distill): 「옛 」 규칙을 층 글자 앞 열 글자 안으로 좁힌다 (RC25)`.
- [ ] **Step 7: 변이 둘** — 대상 `plugins/spec-distill/README.md`, 테스트는 Step 5 의 명령.

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `rc25` | 머리 아래에 ``옛 방식과 달리 지금은 설정의 `interview_dir` 값을 그대로 읽는다.`` 줄을 더한다(「옛 」 이 멀다) | 통과(놓침) | `✗ 옛 낱말 · 표지 1곳` |
  | `rc25-two` | ``옛 `interview_dir` 값과 지금 설정의 `interview_dir` 값은 다르다.`` 줄을 더한다(앞 글자만 「옛 」 을 달았다 — Review Focus 5) | 통과(놓침) | `✗ 옛 낱말 · 표지 1곳` |

---

### Task 6: RC28 — 문자열을 `ast` 로 읽는다 (AC2)

**Files:**
- Modify: `plugins/spec-distill/tests/test_legacy_literals.sh`(안에 든 파이썬 스캐너)
- 변이 대상(되돌린다): `plugins/spec-distill/scripts/interview_state.py`

`ast` 는 f-string 의 글자 조각과 이어 붙인 문자열을 파이썬 판에 관계없이 합친 값으로 준다. 값에는 바깥 따옴표가 없으므로 줄기 정규식은 「값의 끝이거나 값 안의 따옴표 앞」 으로 바꾼다. 주석은 `ast` 가 버리므로 지금처럼 `tokenize` 로 읽는다.

- [ ] **Step 1: 머리 주석과 import** — `# 파이썬은 tokenize 로 문자열 · 주석 토큰만 본다(…)` 줄을 `# 파이썬은 문자열을 ast 의 값으로, 주석을 tokenize 로 본다(변수 · 함수 이름은 보지 않는다). 셸은 본문 전체를 본다.` 로 바꾸고, 스캐너의 `import io` 위에 `import ast` 를 더한다.

- [ ] **Step 2: 줄기 정규식과 조각 읽기** — `STEM = …` · `STEM_F = …` · `KINDS = …` 세 줄을 아래로 바꾼다. 블록 뒤에 빈 줄 둘을 두고 그 아래에 원래의 `hits = []` 가 이어진다.

```python
# 줄기를 짓는 문자열 조각 — 문자열 값의 끝이나 값 안의 따옴표 앞에서 본다(값은 ast 가 주는 것이라 바깥 따옴표가 없다).
STEM = re.compile(r"(?<!-)-interview(?=[\"']|\Z)")


def py_pieces(text, rel):
    """(줄 번호, 종류, 글) — 문자열은 ast 의 값으로 읽는다: f-string 의 글자 조각과 이어 붙인 문자열이 파이썬 판에 관계없이
    합친 값으로 나온다. 주석은 ast 가 버리므로 tokenize 로 읽는다."""
    for node in ast.walk(ast.parse(text, filename=rel)):
        if isinstance(node, ast.Constant) and isinstance(node.value, (str, bytes)):
            value = node.value if isinstance(node.value, str) else node.value.decode("latin-1")
            yield node.lineno, "STRING", value
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.COMMENT:
            yield tok.start[0], "COMMENT", tok.string
```

- [ ] **Step 3: 쓰는 자리** — `.py` 갈래의 토큰 루프 다섯 줄(`pieces = []` 부터 `pieces.append(…)` 까지)을 `pieces = sorted(py_pieces(text, rel))` 한 줄로 바꾼다. `FSTRING_MIDDLE` 갈래 두 줄(`if name == "FSTRING_MIDDLE" and STEM_F.search(s):` 와 그 `bad.append`)을 지운다. 걸린 줄을 적는 자리의 `s.strip().splitlines()[0][:120]` 을 `(s.strip().splitlines() or [""])[0][:120]` 로 바꾼다(빈 문자열 값에서 죽지 않게).

- [ ] **Step 4: 돌린다** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_legacy_literals.sh` → 기준과 같은 수(계획 단계: `Total: 20 | Pass: 20 | Fail: 0`) — 고치기 전과 통과 수가 같고 「스캐너가 돌았다」 · 「대응표 모듈 밖의 스크립트에 옛 글자 리터럴이 없다」 가 통과한다. `grep -c 'STEM_F\|FSTRING_MIDDLE' plugins/spec-distill/tests/test_legacy_literals.sh` 는 `0` 이다.
- [ ] **Step 5: 커밋** — `test(spec-distill): 옛 글자 스캐너가 문자열을 ast 로 읽는다 — f-string 가운데 · 이어 붙인 조각을 본다 (RC28)`.
- [ ] **Step 6: 변이 다섯** — 대상 `plugins/spec-distill/scripts/interview_state.py`(`LEGACY_NAME = "state.local.md"` 줄 뒤에 한 줄을 심는다), 테스트는 Step 4 의 명령.

  | 변이 | 심는 줄 | 옛 확인(3.9.6 실측) | 고친 확인의 기대 |
  |---|---|---|---|
  | `rc28-fmid` | `E7_PROBE = f"{LEGACY_NAME}-interview{LEGACY_NAME}"` | 통과(놓침) | `✗ 옛 글자 리터럴 1곳` |
  | `rc28-concat` | `E7_PROBE = "-inter" "view.md"` | 통과(놓침) | `✗ 옛 글자 리터럴 1곳` |
  | `rc28-stem` | `E7_PROBE = LEGACY_NAME + "-interview"` | 실패(잡음) | `✗ 옛 글자 리터럴 1곳` — 전에 잡던 것을 계속 잡는다 |
  | `rc28-comment` | `# source_interview 를 읽는다` | 실패(잡음) | `✗ 옛 글자 리터럴 1곳` — 주석을 계속 본다 |
  | `rc28-syntax` | `E7_PROBE = )`(문법 오류 — Review Focus 1) | 실패(잡음) | `✗ 스캐너 rc=1` — 조용히 건너뛰지 않는다 |

---

### Task 7: RC103 — 다른 세션 접미 + 브랜치를 쥔 worktree 케이스 (AC2)

**Files:**
- Modify: `plugins/quality-gates/tests/test_review_diff.sh`(케이스 하나와 호출 한 줄)
- 변이 대상(되돌린다): `plugins/quality-gates/scripts/review-diff.sh`

- [ ] **Step 1: 케이스** — `# 걸러진 diff 는 남길 경로를 묶음으로 나눠 부른다` 로 시작하는 주석 줄(뒤에 글이 더 이어진다) 바로 앞에 넣는다. 블록의 닫는 `}` 와 그 주석 줄 사이에 빈 줄 하나를 둔다.

```bash
# 다른 세션 접미의 같은 이름 꼴(qg-base-<다른 세션 8자>)이 브랜치를 쥐고 있어도 사용자 것이다: 이전 실행이 남긴
# 트리로 알려 worktree remove 를 권하지 않고, 사용자 worktree 처럼 중첩 레포로 알린다.
# 짝(같은 이름의 detached 등록 사본은 이전 실행의 트리로 알린다)은 case_other_session_worktree_degraded 가 잰다.
case_branch_holding_other_session_name_worktree() {
  echo "[브랜치를 쥔 다른 세션 접미 worktree — 이전 실행의 트리로 알리지 않고 중첩 레포로 알린다]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000"; mkdir -p "$S"
  git -C "$R" worktree add -q -b userbr-rc103 "$R/.claude/worktrees/qg-base-sessBBBB" "$C0" \
    && ok "브랜치를 쥔 다른 세션 접미 worktree 를 등록했다" || no "브랜치를 쥔 worktree 를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_absent "$ROOT/err" 'worktree remove' "git worktree remove 를 권하지 않는다"
  assert_file_absent "$ROOT/err" '이전 qg 실행이 남긴' "이전 실행이 남긴 트리로 알리지 않는다"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/qg-base-sessBBBB/$' "names 에는 있다(사용자 worktree 처럼 다룬다)"
  assert_file_grep "$ROOT/err" "중첩 레포 \.claude/worktrees/qg-base-sessBBBB/ ${NESTED_TAIL}\$" "사용자 worktree 처럼 중첩 레포로 알린다"
  assert_file_absent "$S/review-i1.self-state" 'qg-base-sessBBBB' "self_state 에 없다"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
}
```

- [ ] **Step 2: 호출** — 파일 끝쪽 호출 목록에서 `case_branch_holding_same_name_worktree` 한 줄(줄 전체가 그 이름인 줄) 바로 뒤에 `case_branch_holding_other_session_name_worktree` 한 줄을 넣는다.
- [ ] **Step 3: 돌린다** — `bash -n` 통과 · `bash plugins/quality-gates/tests/test_review_diff.sh` → 기준 + 9(계획 단계: `Total: 573 | Pass: 573 | Fail: 0`, 약 110초).
- [ ] **Step 4: 커밋** — `test(qg): 다른 세션 접미로 브랜치를 쥔 worktree 케이스를 더한다 (RC103)`.
- [ ] **Step 5: 변이** — `python3 "$KIT/mutate.py" plugins/quality-gates/scripts/review-diff.sh "$KIT/mut/rc103.txt" bash plugins/quality-gates/tests/test_review_diff.sh`

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `rc103` | 자기 이름 꼴 판정을 넓힌다 — 등록된 detached 사본이 아니어도 «다른 세션 접미» 이기만 하면 이전 실행의 트리로 본다 | 통과(놓침 — 기존 세 케이스로는 안 보인다) | 새 케이스의 확인 셋 실패(`이전 실행이 남긴 트리로 알리지 않는다` · `git worktree remove 를 권하지 않는다` · 중첩 레포 알림 가운데) · `MUT: 실패` |

---

### Task 8: 보안 갈래 — 268-5b 루트 글자와 줄바꿈 이름 (AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/tests/test_resume_candidate_names.sh`
- 변이 대상(되돌린다): `plugins/spec-distill/scripts/interview_state.py`

- [ ] **Step 1: 양성 대조 — 고치기 전에 옛 확인으로 변이 넷을 돌린다**

  `python3 "$KIT/mutate.py" plugins/spec-distill/scripts/interview_state.py "$KIT/mut/268-5b-<이름>.txt" bash plugins/spec-distill/tests/test_resume_candidate_names.sh`

  | 변이 | 무엇을 바꾸나 | 옛 확인의 기대(계획 단계 실측) |
  |---|---|---|
  | `268-5b-del`(삭제) | 루트 글자 검사(`_UNSAFE_ROOT_CHARS.intersection(real_root)`)를 조건에서 뺀다 | **통과(놓침)** |
  | `268-5b-add`(추가) | 허용 글자 `_SAFE_REL` 에 줄바꿈을 더한다 | **통과(놓침)** |
  | `268-5b-inv`(반전) | 루트 글자 검사를 `not` 으로 뒤집는다 | 실패(잡음) |
  | `268-5b-shape`(형태) | `_SAFE_REL.fullmatch(rel)` → `.match(rel)` | 실패(잡음) |

  넷 가운데 하나 이상이 통과해야 한다(계측기가 살아 있다). 결과 네 줄을 `$DRAFT` 「변이 결과」 의 「옛 확인」 칸에 적는다.

- [ ] **Step 2: 케이스를 더한다** — `3: 허용 글자 밖 상태 파일 경로를 직접 넘기면 REJECT` 가 든 줄 바로 뒤에 넣는다. 블록의 첫 줄이 빈 줄이다. 블록 뒤에는 원래 있던 빈 줄이 이어지므로 더하지 않는다.

```bash

# 5: 작업 트리 루트 경로에 받지 않는 글자(작은따옴표 · 제어 글자 · DEL)가 들면 이름이 멀쩡한 후보도 내지 않는다 — 루트의 글자는
# 상대 경로 검사에 보이지 않는다. 펜스(셸 리터럴)를 거치지 않고 스크립트를 직접 부른다: 이 경로는 리터럴에 붙이는 순간 리터럴을 깬다.
entry_at() {   # entry_at <저장소> <--arg 값>
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" python3 "$SD/scripts/interview_state.py" entry --arg "$2" --session sess-candname1 2>&1 )
}
bad_root() {   # bad_root <라벨> <루트 경로> — 이름이 멀쩡한 seed 와 상태 파일을 그 루트의 저장소에 두고 부른다
  local QR="$2" QD QSEED QGOOD o
  mkdir -p "$QR"; git -C "$QR" init -q -b main
  git -C "$QR" config user.email t@t.t; git -C "$QR" config user.name t
  QD="$QR/docs/superpowers/interview"; mkdir -p "$QD"
  QSEED="$QD/2026-10-25-cand-interview.md"; QGOOD="$QD/2026-10-25-cand-brief-interview.state.md"
  printf -- '---\ntype: interview-seed\n---\n\n## 요청\n\n후보 이름.\n' > "$QSEED"; printf -- "$st" > "$QGOOD"
  git -C "$QR" add -- docs; git -C "$QR" commit -q -m seed
  o="$(entry_at "$QR" "$QSEED")"
  assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "" "5($1): 루트 경로에 받지 않는 글자가 들면 이름이 멀쩡한 후보도 내지 않는다"
  assert_contains "$o" "허용 글자" "5($1): 뺀 후보와 그 사유를 알린다"
  o="$(entry_at "$QR" "$QGOOD")"
  assert_contains "$(printf '%s\n' "$o" | tail -n 1)" "context-state: REJECT" "5($1): 그 루트의 상태 파일 경로를 직접 넘기면 REJECT"
}
bad_root "작은따옴표" "$T/ro'ot"
bad_root "탭" "$T/ro"$'\t'"ot"
bad_root "DEL" "$T/ro"$'\177'"ot"
# 양성 짝 — 같은 꼴의 저장소라도 루트 경로가 멀쩡하면 그 후보를 낸다(위 칸들이 다른 까닭으로 비지 않았다)
o="$(entry_at "$R" "$SEED")"
assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "$GOOD" "5(양성 짝): 루트 경로가 멀쩡하면 직접 불러도 후보를 낸다"

# 6: 이름에 줄바꿈이 든 후보는 내지 않는다 — candidate 줄은 한 줄에 경로 하나다.
NL="$D/2026-10-25-nl"$'\n'"x-interview.state.md"
printf -- "$st" > "$NL"
o="$(entry_at "$R" "$SEED")"
assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "$GOOD" "6: 이름에 줄바꿈이 든 후보는 내지 않는다"
assert_eq "$(printf '%s\n' "$o" | grep -c '^x-interview\.state\.md$')" "0" "6: 줄바꿈 뒤 조각이 제 줄로 새어 나오지 않는다"
rm -f -- "$NL"
```

  이 블록은 그 파일이 이미 정한 `T` · `R` · `D` · `SD` · `SEED` · `GOOD` · `st` 를 쓴다 — 새로 정하지 않는다.

- [ ] **Step 3: 돌린다** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_resume_candidate_names.sh` → 기준 + 12(계획 단계: `Total: 23 | Pass: 23 | Fail: 0`).
- [ ] **Step 4: 커밋** — `test(spec-distill): 루트 경로의 위험 글자와 줄바꿈 든 이름의 후보 케이스를 더한다 (268-5b)`.
- [ ] **Step 5: 변이 다섯 — 고친 확인은 모두 실패해야 한다**(명령은 Step 1 과 같다)

  | 변이 | 고친 확인의 기대(계획 단계 실측) |
  |---|---|
  | `268-5b-del` | 5(작은따옴표) · 5(탭) · 5(DEL) 의 확인 아홉 실패 |
  | `268-5b-add` | `✗ 6: 이름에 줄바꿈이 든 후보는 내지 않는다` · `✗ 6: 줄바꿈 뒤 조각이 제 줄로 새어 나오지 않는다` |
  | `268-5b-inv` | 실패(기존 1 과 새 5 여럿) |
  | `268-5b-shape` | 실패(기존 1 · 2 · 3 과 새 6 여럿) |
  | `268-5b-ctl`(Review Focus 2 — 받지 않는 글자를 작은따옴표 하나로 줄인다) | 5(탭) · 5(DEL) 의 확인 여섯 실패. 옛 확인으로는 통과(놓침) |

---

### Task 9: 보안 갈래 — RC88 풀리는 글 일곱 전부로 (AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/tests/test_first_cell_check.py`(`test_gate_and_coverage_together`)
- 변이 대상(되돌린다): `plugins/spec-distill/scripts/raw_source.py` · `plugins/spec-distill/scripts/brief_body.py`

테스트 명령(이 과제 전부): `python3 -m pytest -q plugins/spec-distill/tests/test_first_cell_check.py -k test_gate_and_coverage_together`

- [ ] **Step 1: 양성 대조 — 고치기 전에 옛 확인으로 변이 넷**

  | 변이 | 대상 | 무엇을 바꾸나 | 옛 확인의 기대(계획 단계 실측) |
  |---|---|---|---|
  | `rc88-del`(삭제) | `raw_source.py` | 실은 글의 줄 머리 들여쓰기(`LOAD_INDENT +`)를 뺀다 | 실패(잡음) |
  | `rc88-add`(추가) | `brief_body.py` | 굵은 S 줄 머리 판정(`_EMPH_S_HEAD`)이 받는 들여쓰기를 `{0,3}` → `{0,4}` 로 넓힌다 | **통과(놓침)** |
  | `rc88-inv`(반전) | `raw_source.py` | 펜스 길이의 `max(4, longest + 1)` → `min(4, longest + 1)` | **통과(놓침)** |
  | `rc88-shape`(형태) | `raw_source.py` | `LOAD_INDENT` 를 빈칸 넷 → 하나 | **통과(놓침)** |

  `python3 "$KIT/mutate.py" <대상> "$KIT/mut/rc88-<이름>.txt" <테스트 명령>` 으로 돌려 네 줄을 적는다.

- [ ] **Step 2: 고친다** — `for name in ("제목과 코드", "긴 펜스"):` 를 아래로 바꾼다(`LOADABLE` 은 그 파일이 이미 `test_raw_source_text` 에서 들여온다).

```python
        for name in LOADABLE:   # 풀리는 글 전부 — 꼴마다 구조 게이트와 첫 칸 검사를 함께 지난다
```

- [ ] **Step 3: 돌린다** — `python3 -m pytest -q plugins/spec-distill/tests/test_first_cell_check.py` → 기준과 같은 수(계획 단계: `31 passed`).
- [ ] **Step 4: 커밋** — `test(spec-distill): 구조 게이트와 첫 칸 검사를 풀리는 글 일곱 전부로 함께 돌린다 (RC88)`.
- [ ] **Step 5: 변이 넷 — 고친 확인은 모두 실패해야 한다** — Step 1 의 네 명령을 다시 돌린다. 기대: 넷 다 `FAILED …::FirstCell::test_gate_and_coverage_together` · `MUT: 실패`.

---

### Task 10: 보안 갈래 — RC89 · RC92 (AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/tests/test_reviewing_brief_residue.sh`(RS 절)
- 변이 대상(되돌린다): `plugins/spec-distill/skills/reviewing-brief/SKILL.md`

테스트 명령(이 과제 전부, 한 번에 약 90초): `bash plugins/spec-distill/tests/test_reviewing_brief_residue.sh`

- [ ] **Step 1: 양성 대조 — 고치기 전에 옛 확인으로 변이 여덟**(변이 하나에 명령 하나)

  `python3 "$KIT/mutate.py" plugins/spec-distill/skills/reviewing-brief/SKILL.md "$KIT/mut/<이름>.txt" bash plugins/spec-distill/tests/test_reviewing_brief_residue.sh`

  | 변이 | 무엇을 바꾸나 |
  |---|---|
  | `rc89-del`(삭제) | `first_cell` 행에서 `**차단 — 건너뛰지 않는다.**` 를 지운다 |
  | `rc89-add`(추가) | 그 행 끝의 「…끝난 결과물이라 고치지 않는다」 뒤에 ` — 다만 첫 칸은 고친다` 를 덧붙인다 |
  | `rc89-inv`(반전) | `**차단 — 건너뛰지 않는다.**` → `**알림 — 건너뛴다.**` |
  | `rc89-shape`(형태) | 「이 리뷰를 다른 세션에서 따로 불렀다면 …」 문장을 다음 행(`source_mismatch`)으로 옮긴다 |
  | `rc92-del`(삭제) | 번들 펜스의 `*)` 갈래에서 `exit 1` 을 지운다 |
  | `rc92-add`(추가) | `*)` 갈래 앞에 빈 판결을 그냥 지나가게 하는 `"") ;;` 갈래를 더한다 |
  | `rc92-inv`(반전) | 그 갈래의 `exit 1` → `exit 0` |
  | `rc92-shape`(형태) | 그 갈래의 `exit 1` → `( exit 1 )`(멈추지 않는 꼴) |

  옛 확인의 기대: 여덟 모두 **통과(놓침)** — 계획 단계에 고치기 전의 전체 파일로 쟀다(`Total: 166 | Pass: 166 | Fail: 0`). 갈래(RC89 · RC92)마다 하나 이상이 통과해야 한다. 결과 여덟 줄을 `$DRAFT` 에 적는다.

- [ ] **Step 2: RC89 — 행 한 줄 안을 문다** — `RS 문면: vc_rc 표에 first_cell 행이 있다` 가 든 줄을 아래로 바꾼다(같은 파일의 `sm_row_ok` 와 같은 꼴이다).

```bash
fc_row_ok() {   # fc_row_ok <SKILL 사본> — first_cell 행이 하나뿐이고 그 한 줄 안에 차단과 따로 부른 리뷰의 갈래가 다 있는가(갈래 문장이 행의 끝이다)
  local row
  [ "$(grep -cF '| `1`(`first_cell`) |' "$1")" = "1" ] || return 1
  row="$(grep -F '| `1`(`first_cell`) |' "$1")"
  printf '%s\n' "$row" | grep -qF '| **차단 — 건너뛰지 않는다.** ' || return 1
  case "$row" in *' 이 리뷰를 다른 세션에서 따로 불렀다면 끝난 결과물이라 고치지 않는다 |') return 0 ;; esac
  return 1
}
fc_row_ok "$SKILL" && ok "RS 문면: first_cell 행이 하나이고 차단 · 따로 부른 리뷰는 고치지 않음 두 갈래를 한 줄에 싣는다" \
  || no "RS 문면: first_cell 행이 하나가 아니거나 그 행에 차단이나 따로 부른 리뷰의 갈래가 없다"
```

- [ ] **Step 3: 돌리고 커밋** — `bash -n` 통과 · 테스트 명령 → 기준과 같은 수(확인 하나를 하나로 바꿨다 — 계획 단계의 기준 166). 커밋: `test(spec-distill): first_cell 행을 한 줄 안의 차단 · 따로 부른 리뷰 갈래로 문다 (RC89)`.

- [ ] **Step 4: RC92 — 판결 줄 없이 끝나는 실제 입력으로 펜스를 돌린다** — `# RS 문면 — vc_rc 표의 두 행과` 가 든 줄 바로 앞에 넣는다(블록과 그 줄 사이에 빈 줄을 두지 않는다 — 블록 앞은 원래 빈 줄이다). 실제 입력은 «UTF-8 로 읽지 못하는 상태 파일» 이다 — `raw_source.py` 가 판결 줄 없이 종료 코드 2 로 끝난다. 레포의 스크립트를 가짜로 바꾸지 않는다.

```bash
# RS(판결 없음) — 상태 파일을 UTF-8 로 읽지 못하면 raw_source.py 가 판결 줄 없이 rc 2 로 끝난다. 펜스는 직전 라운드
# 번들을 치우고 그 사실을 알린 뒤 rc 1 로 멈춘다 — 번들을 조립하지 않는다. 스크립트는 레포의 것 그대로다.
m="$(rs_repo "$SCRATCH/rs-nov" recorded)"; rsb="$(rs_kv brief "$m")"; rsa="$(rs_kv audit "$m")"; rss="$(rs_kv state "$m")"
printf '\377\376' > "$rss"
mkdir -p "$SCRATCH/rb46rsnv"
rs_root="$(cd "$SCRATCH/rb46rsnv" && python3 "$RPR/scripts/state_path.py" state-root-for "$rsb")"
bnd="$(python3 "$RPR/scripts/docreview_state.py" state-dir-for --root "$rs_root" --doc "$rsb")/brief-bundle.md"
mkdir -p "$(dirname "$bnd")"; printf 'bundle from the previous round\n' > "$bnd"
rc=0; alone rb46rsnv "$BUNDLE_BLK" "$RPR" PAYLOAD="$rsb" AUDIT="$rsa" || rc=$?
rs_last="$(tail -n 1 "$SCRATCH/rb46rsnv.alone.err" 2>/dev/null)"
{ [ "$rc" = "1" ] && [ ! -e "$bnd" ] \
    && [ "$rs_last" = "[spec-distill] 원자료 판결을 받지 못했다(rc 2) — 이 라운드를 시작하지 않는다(record 후 Step B)." ]; } \
  && ok "RS(판결 없음): 판결 줄을 받지 못하면 직전 번들을 치우고 알린 뒤 rc 1 로 멈춘다 — 그 알림이 마지막 줄이다" \
  || no "RS(판결 없음): rc=$rc · 번들 $(state_of "$bnd") · 마지막 줄: $rs_last"
```

  이 블록은 그 파일의 RS 절이 이미 쓰는 도우미(`rs_repo` · `rs_kv` · `alone` · `state_of`)와 변수(`SCRATCH` · `RPR` · `BUNDLE_BLK`)를 쓴다 — 새로 정하지 않는다. 알림 줄이 «마지막 줄» 인지까지 보는 까닭: `exit 1` 이 사라지면 흐름이 번들 조립으로 이어져 다른 알림이 뒤에 붙는다.

- [ ] **Step 5: 돌리고 커밋** — `bash -n` 통과 · 테스트 명령 → 기준 + 1(계획 단계: `Total: 167 | Pass: 167 | Fail: 0`). 커밋: `test(spec-distill): 판결 줄 없이 끝나는 입력으로 번들 펜스의 멈춤을 본다 (RC92)`.
- [ ] **Step 6: 변이 아홉 — 고친 확인은 모두 실패해야 한다**(명령은 Step 1 과 같다)

  | 변이 | 고친 확인의 기대(계획 단계 실측) |
  |---|---|
  | `rc89-del` · `rc89-add` · `rc89-inv` · `rc89-shape` | `✗ RS 문면: first_cell 행이 하나가 아니거나 그 행에 차단이나 따로 부른 리뷰의 갈래가 없다` |
  | `rc89-dup`(Review Focus 3 — 반대로 말하는 둘째 `first_cell` 행을 더한다) | 같은 확인 실패 |
  | `rc92-del` · `rc92-add` · `rc92-shape` | `✗ RS(판결 없음): rc=1 · 번들 absent · 마지막 줄: [spec-distill] 번들 조립 실패(rc 2) …` |
  | `rc92-inv` | `✗ RS(판결 없음): rc=0 · 번들 absent · 마지막 줄: [spec-distill] 원자료 판결을 받지 못했다(rc 2) …` |

---

### Task 11: 넓게 돌기 · 바뀐 파일 대조 · PR 본문 초안 (AC1 · AC5 · AC11 · AC12 · AC13 · AC14)

**Files:**
- Modify: `$DRAFT`(git 밖)

- [ ] **Step 1: 고친 테스트 파일을 이름으로 읽는 다른 확인을 돈다**(설계 Verification Plan 3) — 한 항목을 하지 않았으면 그 줄은 건너뛴다. 모두 통과여야 한다.

  | 고친 파일 | 그 파일을 읽는 확인 | 계획 단계의 값 |
  |---|---|---|
  | `test_review_diff.sh` | `bash plugins/quality-gates/tests/test_topic_scope_wiring.sh` | 55 |
  | `test_bundle_coverage.sh` | `python3 -m pytest -q plugins/spec-distill/tests/test_legacy_forms.py` | 14 passed |
  | `test_reviewing_brief_residue.sh` | `bash plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `bash plugins/spec-distill/tests/test_reviewing_brief_skill.sh` | 64 · 128 |
  | `test_post_tool_use.py` | `python3 -m pytest -q plugins/quality-gates/tests/test_utf8_explicit.py` | 5 passed |
  | 셸 테스트 전부(20줄 중복 검사) | `bash shared/tests/test_no_new_duplication.sh` | 3 |

  새 실패가 있으면 이름과 출력을 적고 멈춰 보고한다. 전체 스위트는 돌리지 않는다 — 지휘자의 머지 전 대조에 맡긴다.

- [ ] **Step 2: 바뀐 파일을 AC1 의 목록과 견준다** — `git diff --name-only <과제 1 을 시작한 커밋>..HEAD` 의 출력이 과제 1 Step 2 의 열세 파일 가운데 한 것 + `docs/removed-tests.md` 뿐이어야 한다. `plugins/*/tests/` 밖의 `plugins/` 파일이 하나라도 있으면 변이를 되돌리지 못한 것이다 — 그 파일을 `git diff` 로 보고 멈춰 보고한다. `git status --porcelain` 은 비어 있다.

- [ ] **Step 3: `$DRAFT` 를 채운다**
  - `## 요약` — 첫 줄에 상태(예: 「테스트 파일 열셋의 확인 열다섯을 고쳤다 — 둘은 승인받은 대로 지웠다. 머지 전 전체 스위트 대조가 남았다.」).
  - `## 항목마다 한 일` — 한 항목마다 한 줄: 항목 · 파일 · 한 일 · 통과 수 앞 → 뒤. 준 수는 승인 표의 행으로 설명한다(AC5 — `test_governance_no_capability_caps.sh` −2 · `test_conductor_e2e.sh` −1).
  - `## 변이 결과` — 변이마다 한 줄: 고친 확인의 `MUT:` 줄과 실패한 확인 이름(AC2). 보안 갈래 넷은 변이 넷의 실패와 「옛 확인」 결과를 함께(AC3). 돌지 않은 변이(종료 코드 9)는 「돌지 않음」 으로 적는다.
  - `## 지운 확인의 승인 표` — 설계 §3 첫 PR 의 표 두 행 그대로 + 겹침 상대를 다시 열어 본 결과(과제 2 Step 6).
  - `## 처분 열` — 설계 `## 미룸` 표 그대로(AC11). 이 PR 의 고침과 처분을 합쳐 첫 PR 몫 스물다섯 항목이 한 곳씩 나오는지 센다(AC12 의 첫 PR 몫).
  - `## 다시 확인에서 본 것` — 과제 1 의 결과(옮긴 항목 · 달라진 자리).
  - `## 판을 올리지 않은 이유` — 「테스트 폴더와 `docs/` 만 바꿨다 — `CLAUDE.md` 의 판 올림 규칙에서 제외된 자리다」(AC13).
  - `## 알린 곳` — 바꾼 파일과 한 일의 표를 채운다. 그 아래 한 줄: 「테스트 정리 로드맵의 리더에게 알리는 일은 지휘자가 PR 을 열 때 한다」(AC14).
  - `## 남은 일` — `docs/removed-tests.md` 두 줄의 PR 번호 · 열린 PR 과의 겹침(있으면 푸는 법) · 머지 전 전체 스위트 대조.

---

### Task 12: 마지막 전체 리뷰 — 수용 기준마다 한 줄 (AC1–AC14)

실행 방식이 무엇이든 브랜치 전체를 보는 마지막 리뷰에 아래를 그대로 싣는다.

**Files:**
- Create: `$ACREPORT`(git 밖)
- Modify: `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md`(`## 미룸` 표에 행 — 미룸 · 빠짐이 있을 때만)

- [ ] **Step 1: 리뷰에 싣는 것**
  - 설계 `## Acceptance Criteria` 의 AC1–AC14 원문 전부, 이 계획, `$DRAFT`, 브랜치의 diff.
  - 요구 1 — AC 마다 한 줄, 정확히 이 꼴로 보고한다: `AC1: 구현됨 — <근거 한 줄>`. 판정은 `구현됨` · `미룸` · `빠짐` 셋뿐이다.
    - 두 PR 에 걸친 기준(AC1 · AC2 · AC12 · AC13 · AC14)은 첫 PR 몫으로 판정하고 근거를 「첫 PR 몫: …」 으로 시작한다.
    - 둘째 PR 만의 기준(AC9 · AC10)은 `미룸 — 둘째 PR(브랜치 feature/issue-337-test-locks-2)이 채운다` 로 적는다.
    - AC8 은 첫 PR 몫(RC68)만 본다. 과제 1 에서 둘째 PR 로 옮긴 항목이 있으면 그 항목이 걸린 기준의 근거에 적는다.
  - 요구 2 — 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 줄마다 답한다: RC89 가 `sm_row_ok` 꼴을 썼는가 · 268-10 이 `test_publish_comment_sink.sh` · `test_seed_provenance.sh` 의 root 가드 꼴을 썼는가 · 266-16 이 `RetiredApproval` 에 맡기고 지웠는가 · RC88 이 `LOADABLE` 을 그대로 가져다 썼는가 · RC25 가 `EXEMPT`(파일 · 글자 · 이유)를 썼는가 · RC28 이 문자열을 표준 `ast` 로, 주석을 `tokenize` 로 읽고 f-string 을 손으로 가르지 않았는가 · 새로 만든 장치가 없는가.
  - 요구 3 — 끝에서 끝으로 본다: 변이를 되돌리지 못한 자리가 없는가(`plugins/*/tests/` 밖 diff 없음) · 새 확인의 리터럴이 그 자리에 하나뿐인 글자인가(머리나 다른 문단이 대신 만족시키지 않는가) · 지운 확인이 승인 표의 둘뿐인가 · 받은 줄 수를 숫자로 고정한 확인이 없는가(AC6) · 이 계획이 쓴 테스트 코드(계획이 글자로 준 블록)도 다른 코드와 같은 눈으로 봤는가.

- [ ] **Step 2: 보고를 파일로** — 리뷰의 AC 줄 열넷을 `$ACREPORT` 에 그대로 적는다(그 아래에 요구 2 · 3 의 답).

- [ ] **Step 3: 미룸 · 빠짐을 설계 `## 미룸` 표에 올린다** — 표의 칸은 항목 · 이유 · 받는 곳 셋이다.
  - 둘째 PR 만의 기준: `| AC9 · AC10 — 둘째 PR 의 수용 기준 | 둘째 PR(브랜치 feature/issue-337-test-locks-2)이 채운다 — 첫 PR 의 범위 밖이다 | E7 |`
  - 과제 1 에서 사라진 것으로 드러난 항목이 있으면 그 처분 행(받는 곳은 설계의 다른 처분 행과 같은 꼴).
  - 그 밖의 `미룸` 은 받는 곳(로드맵의 에픽 번호나 `#<PR 번호>`)을 지휘자에게 물음 파일로 물어 채운다. `빠짐` 은 머지 전에 고치거나, 사용자가 미룸으로 옮기기로 한 것만 표에 올린다 — 스스로 미룸으로 바꾸지 않는다.
  - 커밋: `docs(spec): E7 첫 PR 의 미룸을 미룸 표에 올린다`.

- [ ] **Step 4: 기계 대조** — 아래를 돌려 출력 전부를 `$DRAFT` 끝과 결과 보고에 싣는다. 경고는 고쳐서 없애지 않고 그대로 지휘자에게 넘긴다(사용자에게 보이는 것은 지휘자다). 이미 있는 처분 행의 받는 곳 「없음 — 처분으로 닫는다」 는 「받는 곳 없는 미룸」 경고로 나온다 — 설계가 그렇게 닫은 것이니 표를 고치지 않는다.

```bash
python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl \
  "$PWD/docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md" "$ACREPORT"
```

- [ ] **Step 5: 끝 보고** — 지휘자가 구현 과제 글에서 정한 결과 파일에: 커밋 목록 · `$DRAFT` 와 `$ACREPORT` 의 경로 · Step 4 의 첫 줄 · 하지 않은 항목과 까닭 · 본 테스트 실패(없으면 「없음」) · 남은 일.

---

## 계획 단계 실측

레포 밖 클론(커밋 `96654749c`, python 3.9.6, bash 3.2.57)에서 이 계획의 고침과 변이를 모두 돌려 본 결과다. 구현 때 값이 다르면 이 표가 아니라 그때의 값을 적고, 다른 까닭을 한 줄로 밝힌다.

| 항목 | 통과 수 앞 → 뒤 | 옛 확인 × 변이 | 고친 확인 × 변이 |
|---|---|---|---|
| 266-6 | 72 → 70 | 통과 | 실패 |
| 266-8 | 65 passed 그대로 | 통과 | 실패 |
| 266-16 | 39 → 38 | (지울 줄) 통과 | (겹침 상대) 실패 |
| 266-18 | 99 → 100 | 둘 다 통과 | 둘 다 실패 |
| 268-5b | 11 → 23 | del · add · ctl 통과 / inv · shape 실패 | 다섯 다 실패 |
| 268-10 | 104 그대로 · root 흉내 97 | — | — |
| RC25 | 22 그대로 | 둘 다 통과 | 둘 다 실패 |
| RC28 | 20 그대로 | fmid · concat 통과 / stem · comment · syntax 실패 | 다섯 다 실패 |
| RC60 · RC61 | 69 그대로 | 둘 다 통과 | 둘 다 실패 |
| RC88 | 31 passed 그대로 | del 실패 / add · inv · shape 통과 | 넷 다 실패 |
| RC89 | 166 → 167(RC92 와 함께) | 다섯 다 통과(전체 파일) | 다섯 다 실패 |
| RC92 | 위와 같다 | 넷 다 통과(전체 파일) | 넷 다 실패 |
| RC103 | 564 → 573 | 통과 | 실패 |
| RC68 | 565 그대로 | — | — |

- 열다섯 고침을 한 나무에 모은 뒤 과제 11 Step 1 의 확인들은 모두 통과했다.
- 선택지 설명을 걷는 PR(#391)을 그 나무에 합쳐 봤다: 충돌은 `test_critiquing_artifacts_skill.sh` 의 E3 줄 묶음 한 곳이고, 풀고 나면 이 계획의 확인들은 통과한다(`test_governance…` 70 · `test_stage_prose_trim` 69 · `test_stage_words` 22 · `test_legacy_literals` 20 · `test_first_cell_check` 31 passed).
