# 정비 마무리 PR 1(끄기 질문 · 작은 고침) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

리더 모델: Opus 5.6

**Goal:** 끄기 변수 표를 읽지 못했을 때 진입 skill 아홉이 사실에 맞는 질문을 하게 하고, 정비에서 남은 틀린 설명과 테스트의 작은 문제를 고친다.

**Architecture:** 동작이 달라지는 것(과제 1 · 2)을 먼저, 지우기(3)와 글(4)을 뒤에 둔다. 커밋도 그렇게 나눈다. #592 와 파일이 겹치는 것은 과제 5 하나에 모아 통째로 뺄 수 있게 한다. 새 스크립트와 새 테스트 파일은 없다.

**Tech Stack:** 마크다운 skill 글 · bash 3.2 · Python 3 표준 라이브러리(`unittest`) · git.

**Spec:** `docs/superpowers/specs/2026-12-28-stale-closing-design.md` 의 「PR 1」 절 셋과 「지우는 테스트」. 괄호 안의 번호는 설계의 발견 번호다. 이 계획과 설계가 다르면 설계를 따른다.

## Global Constraints

`$SD` 는 설치된 spec-distill 플러그인 폴더다. `$SD` · worktree · 스위트 잠금 · 결과 폴더 · `TMPDIR` 의 경로는 리더가 보낸 글에서 얻는다.

**자리와 git**
- 일하는 곳은 리더가 보낸 글의 worktree, 브랜치는 `feature/stale-closing` 이다. 브랜치를 옮기지 않고, 이 worktree 밖의 git 은 조작하지 않는다.
- **#593 이 `main` 에 머지되기 전에는 구현을 시작하지 않는다.** 머지는 리더가 알린다. push 도 리더가 말할 때만 한다.
- 금지: 공유 임시 폴더 glob 삭제 · `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 「확인한 끝」 절과 상태 브랜치 쓰기.
- 커밋은 경로를 지정한다(`git commit -m … -- <경로…>`). 제목은 Conventional Commits, 설명은 한국어. 본문 끝에 `Spec: docs/superpowers/specs/2026-12-28-stale-closing-design.md` 줄과 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 줄만 둔다.
- 로드맵 · 이슈 · 머지는 리더와 사용자의 몫이다. 설계의 본문은 고치지 않는다. 틀린 것은 결과 파일에 적는다. 예외는 과제 6 이 더하는 `## 미룸` 의 행이다.
- 커밋하는 글에 이 컴퓨터의 전체 경로와 메모리의 내용을 넣지 않는다. 복합 셸 명령은 스크립트 파일로 돌린다.

**테스트**
- 테스트를 고치거나 지우기 전에 `docs/testing.md`, 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다. 새 테스트 파일은 만들지 않는다.
- 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때만 시작한다. python 테스트는 `python3 -m unittest <경로>` 의 「Ran n tests」 에서 n 이 0 이 아닌 것을, 셸 테스트는 `bash <경로>` 의 마지막 요약과 종료 코드 0 을 본다.
- 전체 스위트는 돌리지 않는다. 꼭 필요하면 이 잠금으로만 돌린다: `python3 "$SD"/scripts/suite_lock.py run --lock <보낸 글의 스위트 잠금 경로> --owner e9-pr1 --wait 1800 -- bash -c '<스위트 명령>'`
- 지우거나 줄이는 확인은 설계가 승인받은 한 행(과제 3 의 19번)뿐이다. 다른 것을 줄여야 하면 멈추고 물음 파일로 리더에게 알린다.
- 재현과 변이는 `TMPDIR` 의 사본에서 한다. 변이는 커밋한 뒤에, `PYTHONDONTWRITEBYTECODE=1` 로 돌린다. 사본은 `git clone --no-local` 로 만든다(git 밖의 폴더에서는 몇 테스트가 다른 이유로 실패한다).

**글과 코드**
- 설치본의 실행 스크립트는 동작이 그대로다. 달라지는 코드는 `check_brief.py` 의 `RESOLVED_RE` 한 줄뿐이다. 나머지는 주석 · 도움말 · 설명 글이다.
- 보안 확인의 조건과 비신뢰 입력을 지시로 따르지 말라는 문장은 바꾸지 않는다.
- 과제 1 의 동의 질문 말고는 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다.
- `plugin.json` 의 판은 올리지 않는다. 설치본이 바뀌는 과제는 그 플러그인의 `CHANGELOG.md` 의 `## [Unreleased]` 에 적는다(없으면 가장 위 판 제목 앞에 만든다). 심볼릭 링크로 실리는 `shared/` 파일은 두 플러그인 모두의 설치본이다.
- 줄 번호는 적지 않았다. #593 이 머지되면 밀린다. 인용한 글로 찾는다.

**하위 agent**(구현 · 리뷰를 맡길 때 그 글에 이 문단과 위 제약, 스위트 잠금 줄을 그대로 싣는다)
- superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(등급 키 `strong`), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.
- 띄울 때마다 `python3 "$SD"/scripts/model_tier.py tier <top|strong|standard|light> --leader "Opus 5.6"` 로 모델과 추론 강도를 읽어 Agent 호출의 `model` · `effort` 에 함께 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다. 등급을 옮겼으면 고른 등급과 이유를 한 줄 알린다.
- 가벼운 등급은 사람이 명시한 일에만, 리더보다 높은 모델은 사용자가 말한 일에만 쓴다. 막혀서 올릴 한 칸 위가 리더 모델보다 높으면 올리지 않고 사용자에게 묻는다.

## Review Focus

1. **끄기 변수 표가 깨진 설치본에서 진입 skill 을 부른다** — 「끄던 변수가 켜져 있다」 고 단정하지 않고, 확인하지 못했다고 묻는다. 두 질문이 뒤바뀌면 테스트가 실패한다. → 과제 1 의 걸음 5
2. **공백이 든 경로의 레포에서 테스트를 부른다** — 루트로 옮기는 줄이 경로를 쪼개지 않는다. → 과제 2 의 걸음 4
3. **claude 가 여럿 도는 컴퓨터에서 세션 테스트를 돌린다** — 시험이 띄운 것만 본다. → 과제 5 의 걸음 3
4. **커밋 블록을 다시 돌려도 또 「커밋 입력 부재」 가 나온다** — 끝없이 되풀이하지 않고, 커밋하지 않은 갈래로 가 다음 단계를 부르지 않는다. → 과제 4 의 걸음 1(12번의 자리)
5. **리뷰어 정의의 정본만 고치고 배포본을 잊는다** — 설치한 사람이 옛 설명을 본다. → 과제 4 의 걸음 4(`test_copy_of_contract.sh`)

---

## 과제와 기다림

| 과제 | 바꾸는 것 | 앞에서 기다리는 것 |
|---|---|---|
| 0 다시 확인 | 없음(main 합치기) | #593 머지 |
| 1 끄기 질문 | 진입 skill 아홉의 동작 | 0 |
| 2 테스트 부르는 자리 | 테스트의 동작 | 0 |
| 3 지우기 | 안 쓰는 코드 · 겹친 확인 | 0 |
| 4 글과 주석 | 글 | 1(같은 `SKILL.md`) · 2 · 3(같은 테스트 파일) |
| 5 #592 와 겹치는 셋 | 테스트 | 0. **#592 가 머지된 뒤가 좋다** |
| 6 마지막 확인 | 미룸 행 | 1 – 5 |

과제 5 는 PR 1 을 열 때까지 #592 가 머지되지 않으면 통째로 PR 2 로 옮긴다. 그때 설계의 15번과 17번의 두 파일(`cases.sh` · `cases_advice.sh`), AC3 의 끝 문장이 함께 간다.

---

### Task 0: main 을 합치고 자리를 다시 확인한다

**Files:** 없음(합친 커밋만).

- [ ] **Step 1: #593 이 머지됐는지 본다.** `gh pr view 593 --json state,mergeCommit`. `MERGED` 가 아니면 멈추고 리더에게 알린다.
- [ ] **Step 2: main 을 합친다.** `git fetch origin main` → `git merge --no-edit origin/main`. 충돌이 이 브랜치의 설계 · 계획 · 로드맵 밖에서 나면 풀지 않고 멈춰 보고한다.
- [ ] **Step 3: 고칠 자리가 그대로인지 본다.** 과제 1 – 5 가 「」 와 백틱으로 인용한 지금 글을 파일마다 `grep -F` 로 찾는다. 결과를 결과 파일에 표로 적는다: 그대로 · 이미 고쳐짐(PR 번호) · 달라짐. 「이미 고쳐짐」 은 그 걸음에서 뺀다. 뜻이 달라진 것이 하나라도 있으면 멈춰 보고한다.
- [ ] **Step 4: 끊긴 이름이 없는지 다시 찾는다.** `git grep -n -w -e obs_invoke -e obs_known_candidates -e obs_argv` 와 `git grep -n -w RESOLVED_RE` 를 이 브랜치와, 열린 PR 의 끝(`git fetch origin pull/<번호>/head`)마다 돌린다. 정의 · 머리 글 · `CHANGELOG.md` · `docs/archive/` 밖에서 나오면 과제 3 의 그 행을 빼고 보고한다.
- [ ] **Step 5: 열린 PR 과 겹치는 파일을 다시 견준다.** 열린 PR 마다 `git diff --name-only origin/main...<PR 끝>` 과 이 계획의 파일을 견줘 결과 파일에 적는다. 2026-12-28 에는 #584 가 `roadmap-draft/SKILL.md`, #592 가 과제 5 의 세 파일이었다(두 `CHANGELOG.md` 는 뺐다). 새로 겹친 파일이 있으면 과제를 시작하기 전에 리더에게 알린다.

### Task 1: 끄기 변수 질문 둘 (1 · 2)

**맡은 AC:** AC1 · AC2(spec-distill README 는 PR 2)

**Files:**
- Modify: `plugins/spec-distill/skills/{context-build,epic-conductor,intent-sync,lookout-open,roadmap-draft,roadmap-status,spec-review}/SKILL.md`, `plugins/quality-gates/skills/{artifact-critique,quality-pipeline}/SKILL.md` — `## 진입 단계` 의 「이 절이 다른 모든 절보다 먼저 돈다.」 로 시작하는 줄
- Modify: `plugins/quality-gates/README.md`, 두 플러그인의 `CHANGELOG.md`
- Test: `shared/tests/test_switch_tables.sh` 절 E2

**Interfaces:**
- Consumes: `shared/entry/entry_preflight.py` 가 내는 두 줄. 스크립트는 고치지 않는다.
- Produces: 아홉 줄에서 「… 물을 수 없거나 답이 없으면 멈춘다.」 까지는 지금 글 그대로다. 그 뒤가 이 글로 바뀐다(한 줄이고, 줄 끝까지다).

```text
 「더 듣지 않는다」 줄이면 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 「끄기 변수 표를 읽지 못했다」 줄이면 질문 `켜 둔 끄기 변수가 있는지 확인하지 못했다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 두 질문 모두 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)
```

- [ ] **Step 1: 절 E2 를 먼저 고친다.** `Q` 를 `Q1`(지금 글) · `Q2`(새 질문)로 나누고, `g2` 의 기대값을 아래로 바꾼다. 확인의 수와 나머지는 그대로다. 통과 · 실패 이름표의 「질문」 은 「줄마다 제 질문」 으로 고친다.

```python
want = (" 「더 듣지 않는다」 줄이면 질문 `" + Q1 + "` · 「끄기 변수 표를 읽지 못했다」 줄이면 질문 `" + Q2
        + "` · 두 질문 모두 선택지 " + OPT1 + " · " + OPT2 + ". " + G8)
if g2 == want: ...
```

- [ ] **Step 2: 실패를 본다.** `bash shared/tests/test_switch_tables.sh`. 기대: 진입 skill 마다 하나씩 9개 실패, 나머지는 통과.
- [ ] **Step 3: 아홉 `SKILL.md` 의 줄을 위 글로 바꾼다.** 이어서 `spec-review/SKILL.md` 의 그 줄과 표 사이에 문단 하나를 넣는다: 「여기서 멈출 때도 아래 표의 복귀 문장을 낸다.」
- [ ] **Step 4: 통과를 본다.** `test_switch_tables.sh`(실패 0) · `shared/tests/test_entry_preflight.sh` · `shared/tests/test_invocation_surface.sh` · `plugins/quality-gates/tests/test_artifact_critique_skill.sh`(앞 20,000자 안에 있어야 하는 절) · `plugins/spec-distill/tests/test_reviewing_spec_entry_fence.sh`.
- [ ] **Step 5: README 와 CHANGELOG 를 고치고 커밋한 뒤 변이를 본다.**
  - quality-gates `README.md`: 「통째 끄기 변수가 켜져 있으면 진입 skill 이」 → 「통째 끄기 변수가 켜져 있거나 끄기 변수 표를 읽지 못했으면 진입 skill 이」. spec-distill README 의 같은 문장은 PR 2 가 고친다.
  - 두 `CHANGELOG.md` 의 `### Fixed`: 표를 읽지 못했을 때 「끄던 변수가 켜져 있다」 고 단정하던 질문을 「확인하지 못했다」 로 바꿨다는 한 줄. spec-distill 쪽에는 `spec-review` 의 복귀 문장도 적는다.
  - 커밋: `fix(entry): 끄기 변수 표를 읽지 못했을 때 확인하지 못했다고 묻는다`. 아홉 skill 과 테스트가 한 커밋이다.
  - 사본에서 한 skill 의 `Q1` 과 `Q2` 를 서로 바꾸면 `test_switch_tables.sh` 가 실패한다. 다른 skill 에서 `Q2` 를 지워도 실패한다. 바꾸지 않은 사본은 통과한다.
- [ ] **Step 6: 평가 둘을 돌린다.** `roadmap-status/SKILL.md` 를 고쳤으므로 `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case roadmap-status-arg-accept` 와 `--case roadmap-status-arg-reject`. 요약 줄을 결과 파일에 적어 PR 본문에 싣게 한다. 돌지 못하면 까닭을 적는다.

### Task 2: 어디서 불러도 도는 테스트 다섯과 틀린 식 (14 · 16)

**맡은 AC:** AC3 의 앞 두 문장

**Files:**
- Modify: `plugins/quality-gates/tests/` 의 `test_synthesize_artifact_findings.sh` · `test_codex_dispatch_invariant.sh` · `test_security_reviewer_persona.sh` · `test_git_derived_scope.sh` · `test_no_write_matcher_hooks.sh` · `test_codex_result_banner.sh`

- [ ] **Step 1: 실패를 재현한다.** 앞의 다섯을 세 자리에서 부르는 스크립트를 `TMPDIR` 에 만든다: 레포 루트에서 · 레포 밖(`TMPDIR`)에서 절대 경로로 · `plugins/quality-gates/tests` 안에서 `bash <이름>` 으로. 자리마다 종료 코드와 마지막 요약 줄을 남긴다. 기대: 루트에서는 다섯 다 통과, 레포 밖에서는 다섯 다 실패, 테스트 폴더 안에서는 `test_synthesize_artifact_findings.sh` 만 실패.
- [ ] **Step 2: 다섯을 고친다.** `set` 줄 바로 다음에 이 줄을 넣는다.

```bash
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
```

  - `test_synthesize_artifact_findings.sh` · `test_codex_dispatch_invariant.sh` · `test_security_reviewer_persona.sh`: `$0` 으로 `assert.sh` 를 찾는 줄을 `. shared/tests/assert.sh` 로 바꾼다. 그대로 두면 옮긴 뒤에 상대 경로가 엉뚱한 자리로 풀린다.
  - `test_git_derived_scope.sh` · `test_no_write_matcher_hooks.sh`: `cd "$(git rev-parse --show-toplevel)"` 줄을 지운다.
- [ ] **Step 3: 같은 스크립트로 통과를 본다.** 기대: 세 자리에서 다섯 다 통과하고, 나온 글이 고치기 전 레포 루트에서 돌린 것과 같다(임시 경로가 든 줄은 빼고 견준다). `test_synthesize_artifact_findings.sh` 는 48개다.
- [ ] **Step 4: 공백이 든 경로를 본다.** `TMPDIR` 의 `a b` 폴더에 이 브랜치를 `git clone --no-local` 로 받아 고친 다섯을 덮어 두고, 레포 밖에서 절대 경로로 부른다. 기대: 다섯 다 통과.
- [ ] **Step 5: 틀린 식을 고친다(16).** `test_codex_result_banner.sh` 의 `findings: \[\][^\n]*clean` 을 `findings: \[\].*clean` 으로 바꾼다. 고치기 전후를 식만 떼어 확인한다: `printf 'findings: [] is not clean\n' | grep -cE '<식>'` 이 고치기 전 0, 고친 뒤 1. 그 테스트도 통과한다.
- [ ] **Step 6: 커밋.** `fix(tests): qg 테스트 다섯이 어디서 불러도 돌게 하고 틀린 식을 고친다`

### Task 3: 지우기 (18 · 19 · 48)

**맡은 AC:** AC4 · AC5

**Files:**
- Modify: `plugins/quality-gates/tests/lib/codex_observation.sh` · `plugins/spec-distill/tests/test_team_docs.py` · `plugins/spec-distill/scripts/check_brief.py` · `docs/removed-tests.md` · `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: 겹침 상대가 지키는지 먼저 본다(AC4).** 사본에서 `plugins/spec-distill/dependencies.md` 첫 표의 `| codex |` 행을 지우고 `bash shared/tests/test_check_deps.sh` 를 돌린다. 기대: 실패. 바꾸지 않은 사본은 통과. 실패하지 않으면 19번을 지우지 않고 멈춰 보고한다.
- [ ] **Step 2: 지운다.**
  - 19(승인된 한 행): `test_dependencies_text_section` 에서 주석 「첫 표의 행 이름 — …」 부터 `assertEqual(names, …)` 까지. 그 위의 「권장 도구」 확인은 남긴다. `lines` 는 그 확인이 쓰므로 둔다.
  - 18: 함수 `obs_invoke` · `obs_known_candidates` · `obs_argv` 와 그것만 설명하는 주석, 머리 글에서 셋을 말하는 문장. `codex_candidates` · `obs_setup` · `obs_call_count` 는 그대로다.
  - 48: `check_brief.py` 의 `RESOLVED_RE = …` 한 줄과 그것만 설명하는 주석. `S3_RESOLVED_RE` 는 둔다.
- [ ] **Step 3: `docs/removed-tests.md` 끝에 한 줄을 더한다.** 파일 머리가 정한 꼴이다. PR 번호는 PR 을 연 뒤 채운다.

```text
- <지운 날> · plugins/spec-distill/tests/test_team_docs.py · `test_dependencies_text_section` 의 끝부분 · 지키던 것: 의존 표에 이름 열이 있다 · 판정: 겹침 · 지금 지키는 것: shared/tests/test_check_deps.sh · PR #<번호>
```

- [ ] **Step 4: 테스트를 돌린다.** `test_team_docs.py`(테스트 수는 그대로다) · `plugins/quality-gates/tests/test_codex_gate_observation.sh` · `plugins/spec-distill/tests/test_check_brief.sh` · `test_check_brief_frontmatter.py` · `test_first_cell_check.py` · `test_handover_repairs.sh`(`removed-tests.md` 를 읽는다).
- [ ] **Step 5: 커밋 둘.** `refactor(spec-distill): 쓰는 곳 없는 RESOLVED_RE 를 지운다`(CHANGELOG `### Removed` 한 줄 포함) · `test: 겹친 의존 표 확인과 부르는 곳 없는 함수를 지운다`

### Task 4: 글과 주석 (4 · 6 · 7 · 8 · 9 · 10 · 12 · 13 · 16 · 17 · 52)

**맡은 AC:** AC5

글만 바뀐다. 새 테스트는 만들지 않는다. 아래에 적은 문장이 테스트의 확인 조건이면(`pin_line` 말고) 고치지 말고 보고한다.

**Files:** 아래 표의 파일과 두 `CHANGELOG.md`.

- [ ] **Step 1: 설치본의 글을 고친다.**

| 발견 | 파일 | 지금 → 고친 뒤 |
|---|---|---|
| 4 | `quality-pipeline/SKILL.md` · 그 `references/state-file-format.md` | 끊겨 남은 것을 「다음 실행의 P2 가」 지운다 → 「같은 세션의 다음 실행의 P2 가」 |
| 6 | `shared/adjudication/adjudication.py` | 「공시하고 차단하지 않는다(헌장).」 → 「(헌장)」 을 뺀다 |
| 7 | `shared/docreview/scripts/docreview_anchor.py` | 「`diff` · `protected` · `refs` 하위 명령은」 → 「`snapshot` · `diff` · `protected` · `refs` 하위 명령은」. 뒤 문장의 함수 목록 맨 앞에 `snapshot_of` 를 더한다 |
| 8 | `quality-pipeline/SKILL.md` 의 `fail: 끝 값 없음` 줄 **과** `test_detector_failure_e2e.sh` 의 `pin_line` | 「(아래 fail-closed)」 → 「(위 fail-closed)」. 두 글이 다른 파일로 나뉘었으면 그 절의 이름과 파일을 적는다 |
| 8 | `setup-qg.sh` 의 `--ensure` 도움말 | 「Keep this session's folder if it already exists」 → 「Leave this session as is if its result.md already exists」. 뒤의 괄호는 그대로 |
| 8 | 같은 파일의 `# --ensure:` 주석 | 「이 세션 폴더가 이미 있으면」 → 「이 세션의 `result.md` 가 이미 있으면」 |
| 8 | `secret-scan.py` 의 `STARTS` 위 주석 | 「except for these two.」 뒤에 「`pem-private-key` starts with `-`, so there is no word boundary in front of it.」 |
| 8 | quality-gates `README.md` | 「`result.md` 와 `artifact-critique/` 는 세션 폴더와 수명이 같다.」 → 「`result.md` 는 세션 폴더와 수명이 같다. `artifact-critique/` 는 같은 세션에서 새 비평이 이 폴더를 열 때도 지운다.」 |
| 9 | `shared/docreview/agents/doc-critic.md` 와 사본 `plugins/spec-distill/agents/doc-critic.md` | 「Reads the document and its profile only; never edits files」 → 「only」 만 뺀다. 사본의 `# copy-of:` 줄은 그대로 |
| 9 | `docreview_state.py` 의 `decide_choices` 설명 | `_decision_view` 의 자리가 「`_decide_choices_for` 를 직접 쓴다」 → 「`offered_choices_for` 를 쓴다」 |
| 9 | 같은 파일의 `_rg_decide` 주석 | 「실제로 성립하는 유일한 자리다」 → 「실제로 성립하는 자리다」 |
| 12 | `seed_review_log.py` | 「(`\r` 은 파일을 읽을 때 `\n` 으로 바뀐다)」 → 파일을 읽을 때 `\r\n` 만 `\n` 으로 바뀌고 홀로 선 `\r` 은 남는다 |
| 12 | `context-build/references/finishing.md` 의 「나눈 일 ①」 · 「로드맵 잡기 줄 — 나눈 일」 둘째 문단 | 「커밋하지 않았으면」 으로 시작하는 문장 **바로 앞**에(둘째 문단은 「커밋 펜스가 커밋하지 않았으면」): 「「커밋 입력 부재」 줄이면 `BRIEF` 를 Step A.5 의 PAYLOAD 절대경로로 다시 채워 펜스를 다시 돈 뒤 그 결과로 정한다.」 다시 돌아도 커밋하지 못하면 뒤 문장의 갈래로 간다 |
| 52 | `hook_common.py` 의 `_yaml_scalar` 설명 | 「인용하지 않는다 — YAML 이 그 값을 글자로 읽지 않는다.」 → 「인용하지 않는다. 이것은 한계다 — YAML 은 그 값을 글자가 아니라 참거짓 · 빈 값 · 숫자로 읽는다.」 |
| 52 | `docreview_state.py` 의 `main` 주석 | 「저장된 글자는 뒤 라운드의 출력에서 죽는다」 → 「저장되면 뒤 라운드의 출력에 UTF-8 이 아닌 바이트가 그대로 나온다」 |

- [ ] **Step 2: 레포에서만 쓰는 글을 고친다.**

| 발견 | 파일 | 고친 뒤 |
|---|---|---|
| 6 | `shared/tests/test_adjudication_behavior.sh` · `shared/tests/fixtures/adjudication/run_slots.py` | 이름표의 「(헌장)」 과 주석의 「(리포 규약: …)」 에서 인용을 뺀다. 「침묵과 0 은 다른 사실이다」 는 남긴다 |
| 6 | `shared/entry/check_invocation_surface.py` · `shared/tests/test_skill_cost_class_place.sh` | 「(CLAUDE.md 컴포넌트 격리)」 → 「(`docs/plugin-authoring.md`)」 |
| 10 | `docs/plugin-authoring.md` | 「등급의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춘다」 가 든 문장 뒤에 「지금 모듈이 낮추는 것은 리더가 Opus 이고 등급이 Fable 일 때뿐이다.」 |
| 13 | `shared/test-selection/README.md` | 첫 문단: qg 차등 테스트와 spec-distill 의 `merge_check.py` 가 쓴다. 「설치할 때 링크가 실제 내용으로 풀린다.」 → 「설치할 때 링크가 어떻게 되는지는 `shared/README.md` 에 있다.」 |
| 13 | `shared/suite-lock/README.md` | 「링크 꼴」 의 같은 문장을 같은 글로. 쓰는 곳은 이미 두 플러그인을 적었다 |
| 16 | `test_resolve_baseline.sh` | `same_as_head` 를 게이트가 읽는다고 하는 주석과 「AC62 정정」 · 「라운드 7」 · 「집행자」 설명을 줄여, 두 케이스가 지금 확인하는 것만 적는다: ① main 위 미커밋 변경에서 `same_as_head` 는 yes 이고 `changes_exist` 도 yes 다 ② `same_as_head` 가 같아도 `worktree_dirty` 는 갈린다. 통과 이름표의 「판별자 결정 가능」 도 뺀다 |

- [ ] **Step 3: 테스트와 검사 도구의 주석을 고친다(17 · 52).** 확인 조건은 그대로 둔다.

| 파일 | 고친 뒤 |
|---|---|
| `shared/tests/test_docreview_copy_set.sh` | 「형제 `test_dispatch_disposition.sh:93`」 → 「형제 `test_dispatch_disposition.sh` 의 `NOTATION`」. 「(라운드 1의 실수)」 와 「(리뷰 실측)」 을 뺀다 |
| `shared/tests/test_dispatch_disposition.sh` | 「19 칸 중 A⑤ 하나만 RED」 → 「A⑤ 하나만 RED」 |
| `shared/tests/test_docreview_mutations.sh` | 「스크립트 셋을」 → 「엔진 스크립트를」 |
| `shared/tests/test_docreview_state.sh` · `test_docreview_route.sh` | 「D13 전이표의」 · 「(설계 §6.3 표)」 · 「(§6.2)」 · 「D13 T01~…」 를 뺀다. 상태의 정본은 `docreview_state.py` 의 `GATE_ROWS` 라고 적는다. 케이스 이름은 그대로 |
| `shared/tests/test_docreview_agent_fields.sh` | 「seed · generic 에는 없다」 → 「generic 에는 없다」 |
| `shared/tests/variant_of.py` | 「실제 agent 파일 24개(정본 3 · 배포 21)의」 → 「실제 agent 파일(정본과 배포본)의」 |
| `tools/adjudication/check_wiring.py` 의 `TERMINAL_CONSUMERS` 와 그 위 주석 | 「Task 11b Step 4b」 · 「T6b」 · 「Ruling 8」 · 「이번 확장이 처음으로 드러낸 자리」 를 뺀다. 값의 `C6(2)` 와 「quality-gates 쪽은 어떤 skill 도 이 엔진을 부르지 않는다」 는 남긴다(남기기 전에 지금도 그런지 `git grep` 으로 본다) |
| `plugins/spec-distill/tests/test_qg_review_reference.sh` | `L_failed` 뒤 주석의 줄 번호 「(:131 은 …)」 → 그 확인의 이름 |
| `plugins/spec-distill/tests/test_brief_agents.sh` | 절 IB 의 주석에서 「shared/ 는 읽지 않는다: 이 락은 배포 단위(plugins/spec-distill)만으로 돌아야 한다.」 를 뺀다. 지키는 확인이 없고, 이 파일은 이미 `shared/tests/assert.sh` 를 읽는다 |
| `plugins/spec-distill/tests/test_ledger_wiring.sh` | 원장 쓰기 명령 문단을 재는 자리의 주석 「셋 다 그 skill 의 글(확인 문단은 뺀다)에도 이름이 없어야 한다」 를, 앞의 둘은 두 skill 모두에서, `log-decision` 은 brief 리뷰에서만 이름이 없어야 한다고 고친다. 설계문서 리뷰는 `log-decision` 을 부르고 문단에도 적는다 |
| `plugins/spec-distill/tests/test_stale_terms.sh` | README 를 빼는 까닭 둘(「현실적 릴리스 노트 문장을 README 에 붙이면」 · 「README 는 삭제 연혁을 정직하게 적는 자리라」)을 이미 고친 자리의 말(은퇴한 이름의 표)에 맞춘다 |
| `plugins/spec-distill/tests/test_brief_bundle.sh` | 「task-10 fix, decision 3」 · 「F5 (task-10 fix round 1)」 · 「review round 1」 · 「round 1 mutation」 · 「태스크 인터페이스 계약」 을 빼고 문장을 잇는다. `T7` 같은 케이스 이름은 그대로 |
| `plugins/quality-gates/tests/test_recritic_code_profile.sh` | 「뒤따르는 설명 산문을 통째로 다시 써도 … GREEN.」 → 「이 절의 단언은 마커만 본다. 본문은 아래 단언이 잰다.」 |
| `plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh` | 「R-AA (Task8 (g))」 와 지운 문단의 연혁을 빼고, 머리의 (b)(d) 를 지금 있는 확인 b2 · c · d1 · d2 · d4 · d5 에 맞춘다. 없는 확인의 이름이 남지 않는다 |
| `plugins/quality-gates/tests/test_synthesize_disposition.sh` | 주석과 이름표의 「clean 분기」 → 「남은 지적이 없는(kept=0) 렌더」 |
| `plugins/quality-gates/tests/test_synthesize_findings_adjudication.py` | 「이 전환이 그 채널을 없애면 안 된다.」 → 「이 채널이 없어지면 안 된다.」 |
| `plugins/quality-gates/tests/test_synthesize_recritic.sh` | 「Controller fix round 1, Important 1 —」 을 빼고 「이제 / 재비판 경로에서」 로 끊긴 문장을 한 문장으로 잇는다 |

- [ ] **Step 4: 고친 파일을 읽는 테스트를 돌린다.**
  - 고친 테스트 파일 모두.
  - `shared/tests/`: `test_copy_of_contract.sh` · `test_variant_of_contract.sh` · `test_docreview_agents.sh` · `test_docreview_anchor.sh` · `test_adjudication_wiring.sh` · `test_adjudication_consumed.sh` · `test_agent_input_slots.sh` · `test_model_tier_sites.sh` · `test_test_selection_bundle.sh` · `test_changelog_integrity.sh`
  - `plugins/quality-gates/tests/`: `test_detector_failure_e2e.sh` · `test_setup_qg.sh` · `test_secret_scan.py` · `test_plain_readme.sh` · `test_law2_prose.sh`
  - `plugins/spec-distill/tests/`: `test_seed_review_log.sh` · `test_finish_commit_roadmap.sh` · `test_finishing_block_scope.py` · `test_end_gates.sh` · `test_reviewing_brief_skill.sh`
- [ ] **Step 5: 실행되는 줄이 바뀌지 않았는지 본다.** 고친 `.py` 마다 앞뒤의 `ast.dump` 를 docstring 을 빼고 견준다. 기대: 이름표 글자를 고친 테스트 파일과 `TERMINAL_CONSUMERS` 의 값 말고는 같다. `setup-qg.sh` 의 diff 는 도움말 한 줄과 주석 한 줄뿐이다.
- [ ] **Step 6: 커밋 둘.** `docs(plugins): 설치본의 설명과 주석을 지금 동작에 맞춘다`(`pin_line` 과 두 CHANGELOG 의 `### Changed` 한 줄 포함) · `docs(tests): 테스트와 도구의 낡은 주석을 고친다`

### Task 5: #592 와 겹치는 셋 (15 · 17) — 떼어 낼 수 있다

**맡은 AC:** AC3 의 끝 문장

**Files:**
- Modify: `shared/tests/test_workspace.py` · `shared/tests/fixtures/docreview/cases.sh` · `shared/tests/fixtures/docreview/cases_advice.sh`

**Interfaces:**
- Consumes: 같은 파일의 `fake_ps_path(self, rest=None)`(PATH 문자열을 낸다)와 환경 변수 `FAKE_PS_KEEP`(남길 pid). #592 가 이 도우미에 칸을 더하지만 이 둘은 그대로다.

- [ ] **Step 1: #592 의 상태를 본다.** 머지됐으면 main 을 다시 합치고 한다. 열려 있으면 리더에게 물어 기다리거나 PR 2 로 옮긴다.
- [ ] **Step 2: `test_sessions_from_process` 를 고친다.** `data = self.list_json()` 을 아래로 바꾼다. 확인은 그대로다.

```python
data = self.list_json(env_extra={"PATH": self.fake_ps_path(), "FAKE_PS_KEEP": str(proc.pid)})
```

- [ ] **Step 3: 다른 claude 를 보지 않는지 확인한다.** `python3 -m unittest shared/tests/test_workspace.py` 가 통과한다. 사본에서 `FAKE_PS_KEEP` 을 빈 글자로 바꾸면 그 테스트가 실패한다. 사본에서 같은 폴더(`self.w2`)에 가짜 claude 를 하나 더 띄우고 `w2["seen"]` 에 그 pid 가 없는 것도 본다.
- [ ] **Step 4: 주석 셋을 고친다.**
  - `cases.sh`: T46 설명의 「(reviewing-spec 의 승인 게이트 라벨 · …」 에서 없는 skill 이름을 `spec-review` 로 고친다.
  - `cases.sh`: 「닫힌 열거가 셋이라(codex 변환의 DOCREVIEW_KEYS · normalize 반환 · PUBLIC_FIELDS) 앞의 둘만 고치면」 → 「닫힌 열거가 둘이라(normalize 반환 · PUBLIC_FIELDS) 앞의 것만 고치면」
  - `cases_advice.sh`: 「골든 12파일이」 → 「골든 파일이」
- [ ] **Step 5: 테스트와 커밋.** `test_docreview_state.sh` · `test_docreview_route.sh` 를 돌린다. 커밋: `fix(tests): 세션 테스트가 다른 claude 를 보지 않게 하고 낡은 주석을 고친다`

### Task 6: 마지막 확인

**맡은 AC:** AC5 · AC10

- [ ] **Step 1: 넣지 말 것이 없는지 본다.** `git diff origin/main...HEAD` 에 이 컴퓨터의 전체 경로, 메모리 파일의 글, `plugin.json` 의 변경, 이 계획에 없는 파일이 없다. 비신뢰 입력 문장을 바꾼 줄도 없다. `git diff --check` 가 깨끗하다.
- [ ] **Step 2: 마지막 전체 리뷰를 받는다.** 리뷰어에게 설계의 `## Acceptance Criteria` 목록을 싣고 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고하게 한다(판정은 구현됨 · 미룸 · 빠짐). 설계의 `## 있는 것 검토` 가 고른 넷을 실제로 썼는지, 같은 것을 다시 만들지 않았는지도 묻는다. 보고는 결과 폴더의 `pr1-ac-report.md` 에 적는다(git 이 추적하지 않는다).
- [ ] **Step 3: 미룬 것을 적는다.** 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계의 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 아래 「PR 2 의 계획에서」 의 AC 는 받는 곳을 「PR 2」 로 적는다. 커밋: `docs(spec): 정비 마무리 PR 1 에서 미룬 것을 적는다`
- [ ] **Step 4: 번호를 견준다.** `python3 "$SD"/scripts/check_bundle_coverage.py --impl <설계문서 절대경로> <pr1-ac-report.md 절대경로>`. 경고를 그대로 결과 파일에 싣고 리더에게 알린다.
- [ ] **Step 5: PR 본문에 실을 것을 결과 파일에 모은다.** 승인받은 「지우는 테스트」 표 그대로 · 과제 1 의 평가 요약 줄 · 돌린 테스트와 돌리지 않은 것 · PR 2 로 옮긴 것. PR 을 여는 것은 리더가 말할 때다.

---

## AC 와 과제

| AC | 과제 |
|---|---|
| AC1 | 1 |
| AC2 | 1(`spec-review` · quality-gates README). spec-distill README 는 PR 2 |
| AC3 | 2 · 5 |
| AC4 | 3 |
| AC5 | 1 – 5. 확인은 4 의 걸음 5 와 6 의 걸음 1 |
| AC10 | 6 의 걸음 1. 커밋 글은 모든 과제 |

## PR 2 의 계획에서

이 계획이 하지 않는 것이다. E7 이 끝난 뒤 둘째 계획이 맡는다.

- AC2 의 spec-distill README 문장, AC6(README 의 원칙 번호) · AC7(처분표) · AC8(두 로드맵의 글)
- AC9 — PR 이 아닌 정리(이슈 · 작업 폴더 · 메모리)
- 11번(`merge-prep.md` · `conducting-step-6.md`), 52번의 `front-stage-result.md` 세 행, `test_e2e_docs.sh` 의 주석
- #592 가 늦으면 과제 5
