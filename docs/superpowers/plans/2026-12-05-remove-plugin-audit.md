# plugin-audit 플러그인 걷어내기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `plugins/plugin-audit/` 와 marketplace 항목을 지우고, 지금 살아 있는 파일 가운데 그것을 가리키는 줄을 한 PR 에서 모두 정리한다.

**Architecture:** 새 동작은 없다. 폴더를 먼저 지워 RED 가 나는 락을 드러낸 뒤, 바깥 참조를 설계 2절의 세 갈래(나열에서 빼기 · 지금을 말하는 글 고치기 · 이력 주석 두기)로 다룬다. 대상이 줄어든 락은 남은 대상을 깨는 변이로 이빨을 확인한다.

**Tech Stack:** bash 3.2 셸 테스트 · python3 · git

**Spec:** `docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md` (구현자는 이 계획과 함께 읽는다)

## Global Constraints

- 순서: PR #387 이 머지된 main 위에서만 구현한다. #387 이 열려 있으면 Task 1 에서 멈춘다.
- 옛 기록은 고치지 않는다 — `docs/archive/**` · `docs/superpowers/**`(이 설계문서 · 이 계획 제외) · `docs/qg-intent-answers/**` · 각 `CHANGELOG.md` 의 지난 항목 · `docs/removed-tests.md` 의 지난 줄.
- 지난 일을 말하는 주석은 둔다(설계 2절 (다)). 지금 있는 경로처럼 읽히는 이력 줄만 「옮겼다가 2026-12-05 플러그인째 지웠다」 로 맺는다.
- 「옛 이름을 알아보고 없어졌다고 안내하는 갈래」 를 새로 두지 않는다.
- `codex_jsonl.py` · `runner_common.sh` 는 `shared/codex/` 정본과 qg · spec-distill 실물 사본 셋을 글자까지 똑같이 고친다.
- 지우거나 줄이는 확인은 Task 2 의 다섯 칸 표가 사용자 승인을 받은 뒤에만 지운다.
- 판 번호는 계획에 박지 않는다. Task 7 에서 각 `plugin.json` 에서 읽고 patch 를 하나 올린다.
- 셸 테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다(한글 awk 락이 깨진다).
- 작업 기록(참조 목록 · 다섯 칸 표 · 변이 기록 · AC 보고)은 git 밖 `~/.claude/sdd-mirror/remove-plugin-audit/` 에 둔다. worktree 가 사라져도 남는다.
- 전체 스위트(`tools/suite/run-all.sh`)는 Task 1(기준)과 Task 8(브랜치)에서 한 번씩만 돈다. 스위트 둘을 같은 시각에 돌리지 않는다. Task 3–7 의 구현자는 자기 Task 의 테스트 파일만 돈다.

## 수용 기준 대응

- AC1(폴더 · marketplace 항목 없음) — Task 3 Step 1
- AC2(남은 참조 0건) — Task 6 Step 3–4
- AC3(줄어든 락의 변이 RED) — Task 3 · 4 · 5 의 Step 8, 기록은 Task 8 Step 5 의 PR 본문
- AC4(판 올림 · CHANGELOG) — Task 7
- AC5(다섯 칸 표 승인 · 지운 테스트 기록) — Task 2 · Task 6 Step 1 · Task 8 Step 5
- AC6(스위트 대조에 새 실패 없음) — Task 1 Step 3 · Task 8 Step 1

## Review Focus

1. **공허해진 대조.** 「셋이 같다」 를 「둘이 같다」 로 바꾼 뒤 루프가 하나만 읽어도 통과하는 꼴. 각 축소 락은 남은 대상 하나를 깨는 변이로 RED 를 확인한다(Task 3–5 의 변이 단계).
2. **이름 없는 개수 글.** 「네 플러그인」 · 「세 사본」 · 「러너 넷」 · `len(plugins) == 4` 처럼 plugin-audit 라는 글자 없이 그것을 센 줄. 별칭 grep 으로 안 잡힌다. Task 1 의 개수 글 목록과 Task 6 의 재검색으로 잡는다.
3. **AC2 패턴 밖 별칭.** `PA=` · `smoke-workflow.js` · `audit-workflow.js` · `auditing-plugins` · `codex_audit_to_json` · `assemble-audit-data`. Task 6 의 확장 패턴으로 잡는다.
4. **guards 글롭의 유일 대상.** 지운 파일이 어떤 `# guards:` 글롭의 유일한 대상이었으면 선언이 공허해진다. Task 6 에서 `shared/tests/test_guards_coverage_bidirectional.sh` 로 확인한다.
5. **남는 플러그인을 검사하던 plugin-audit 테스트.** `plugins/plugin-audit/tests/test_check_shape_completeness.py` 의 `test_every_plugin_of_this_repo_has_readers_present` 는 남는 플러그인 전부의 끄기 변수에 읽는 코드가 있는지 본다. Task 2 에서 `shared/tests/test_switch_tables.sh` 절 D 가 같은 것을 지키는지 열어 보고 기록의 「지금 지키는 것」 에 적는다.

---

### Task 1: #387 확인 · 기준 스위트 · 참조 목록 다시 뽑기 (AC6 기준)

**Files:**
- Create(git 밖): `~/.claude/sdd-mirror/remove-plugin-audit/refs.txt` · `counts.txt` · `baseline-failed.txt`

**Interfaces:**
- Produces: `refs.txt`(별칭 패턴에 걸린 파일 목록) · `counts.txt`(개수 글 줄 목록) · `baseline-failed.txt`(main 의 `FAILED` 줄). Task 3–8 이 읽는다.

- [ ] **Step 1: #387 상태를 본다**

Run: `gh pr view 387 --json state -q .state`
Expected: `MERGED`. `OPEN` 이면 여기서 멈추고 사용자에게 「#387 이 아직 열려 있어 구현을 시작하지 않았다」 고 알린다.

- [ ] **Step 2: 브랜치를 최신 main 위로 옮긴다**

Run: `git fetch origin && git rebase origin/main`
Expected: 충돌 없음. 이 브랜치에는 설계문서 · 계획 커밋만 있어 충돌이 나지 않아야 한다.

- [ ] **Step 3: 기준 스위트를 main 에서 한 번 돈다**

main 을 git 밖 임시 worktree 로 떠서(`git worktree add <tmp> origin/main`) 그 안에서 `bash tools/suite/run-all.sh 2>&1 | grep '^FAILED' | sort > ~/.claude/sdd-mirror/remove-plugin-audit/baseline-failed.txt` 를 돈 뒤 그 worktree 를 지운다.
Expected: 파일이 생긴다(비어도 된다). worktree 전용 기존 실패 `TestCrossResolverAdvisory` 가 있어도 그대로 둔다.

- [ ] **Step 4: 별칭 참조 목록을 뽑는다**

Run: `git ls-files -z | xargs -0 grep -lE 'plugin-audit|plugin_audit|PLUGIN_AUDIT|plugin-auditor|audit-refuter|smoke-probe|smoke-workflow|audit-workflow|audit-sandbox|audit-rt-|run_audit_codex|codex_audit_to_json|assemble-audit|auditing-plugins|(^|[^A-Za-z_])PA=' | grep -vE '^(docs/archive/|docs/superpowers/|docs/qg-intent-answers/|plugins/plugin-audit/)|CHANGELOG\.md$|^docs/removed-tests\.md$' > ~/.claude/sdd-mirror/remove-plugin-audit/refs.txt`
Expected: 설계 4절 목록과 견줘 더 나온 파일이 있으면 그 파일도 이 계획의 해당 Task(경로로 정한다 — `shared/` 는 Task 4, `plugins/quality-gates/` · `plugins/project-init/` · `tools/` · `docs/` 는 Task 5, codex 셋은 Task 3)에 더한다. `git ls-files` 라 심볼릭 링크와 `.claude/` 도 본다.

- [ ] **Step 5: 개수 글 목록을 뽑는다**

Run: `git grep -nE '네 플러그인|플러그인 넷|세 플러그인|세 사본|사본 셋|세 링크|러너 넷|배포 지점 넷|len\(plugins\) *== *4' -- shared plugins/quality-gates plugins/spec-distill plugins/project-init tools docs/testing.md docs/plugin-authoring.md ':!**/CHANGELOG.md' > ~/.claude/sdd-mirror/remove-plugin-audit/counts.txt`
Expected: 각 줄을 열어 plugin-audit 를 센 것인지 가린다. 2026-12-05 에 확인한 것: `shared/README.md:31·32·38` · `shared/codex/detect_codex.sh:5·12` · `plugins/quality-gates/tests/test_codex_copies_agree.sh:15·208·226` · `test_codex_runner_degrade_contract.sh:25·241·248` · `shared/tests/test_switch_tables.sh:3·71` · `shared/tests/test_check_deps.sh:17` · `shared/tests/test_entry_preflight.sh:77` · `shared/tests/test_no_new_duplication.sh:245`. 다른 것을 센 줄(예: 칸 넷 · 등급 넷)은 지운다.

- [ ] **Step 6: 기록을 남긴다(커밋 없음)**

`refs.txt` · `counts.txt` 의 줄 수를 Task 2 의 표 머리에 적는다.

---

### Task 2: 다섯 칸 표 만들기와 사용자 승인 (AC5)

**Files:**
- Create(git 밖): `~/.claude/sdd-mirror/remove-plugin-audit/removal-table.md`

**Interfaces:**
- Consumes: Task 1 의 `refs.txt` · `counts.txt`
- Produces: 승인받은 `removal-table.md`. Task 3–6 은 이 표의 행만 지운다. Task 6 의 `docs/removed-tests.md` 줄과 Task 8 의 PR 본문이 이 표를 쓴다.

표의 칸은 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 대로 다섯이다 — 테스트(파일과 케이스) · 판정(「값 대비 비용」 의 어느 줄) · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가(줄 범위).

- [ ] **Step 1: 지우거나 줄이는 확인을 행으로 적는다**

아래는 이 계획이 정한 판정이다. 구현자는 각 자리를 열어 사실을 확인하고 칸을 채운다.

| 자리 | 계획의 판정 |
|---|---|
| `plugins/plugin-audit/tests/` 전부(묶음 한 줄, 개수는 그때 센다) | 동작이 사라져 지킬 문장이 없음. 단 아래 행은 따로 본다 |
| `test_check_shape_completeness.py::test_every_plugin_of_this_repo_has_readers_present` | `shared/tests/test_switch_tables.sh` 절 D(`kept_names_have_readers`)를 열어 견준다. 절 D 는 `entry_preflight.py` 가 있는 플러그인만 보는데, 지운 뒤 남는 셋(project-init · quality-gates · spec-distill)이 모두 그것을 가져 대상이 같다. 같은 이름 집합 · 같은 읽기 꼴을 보면 「지금 지키는 것: `shared/tests/test_switch_tables.sh` 절 D」, 다르면 차이를 표에 적고 사용자에게 묻는다 |
| `test_governance_no_capability_caps.sh` 의 `/plugin-audit:plugin-audit` 완전명 양성 단언(156행 근처) | 가이드에서 「검증」 줄을 지우므로 지킬 문장 없음 |
| 같은 파일 153행 근처 `for gone in …` 의 `` `/plugin-audit` ( `` 부재 토큰 | 양의 짝(156행)이 함께 사라진다. 토큰만 빼고 표에 올린다 |
| `test_plain_readme.sh:16` 「옛 제목이 없다」 부재 단언 | 지운다(판정: 지키던 이유가 사라짐). 15행 양성 단언은 둔다 |
| `check_invocation_surface.py` 의 `OLD_NAME_RE` 갈래 `auditing-plugins` · `commands/…plugin-audit…` | 지운다 — 없어진 플러그인의 옛 이름을 잡는 갈래는 지킬 것이 없고, 남기면 살아 있는 파일에 plugin-audit 글자가 남는다 |
| `test_inline_python_isolated.sh` 의 plugin-audit 스크립트 실행 절 둘(심은 모듈 · 비 UTF-8 로캘 한국어 JSON) | 같은 성질을 다른 플러그인 스크립트로 무는 절이 그 파일 안에 있는지 연다. 있으면 그 경로, 없으면 「없음 — 받아들임」 |
| `test_web_kill_switch.sh` 의 `run_audit_codex_reviewer.sh` 갈래 | 은퇴한 감사 웹 끄기. 지킬 것 없음 |
| `test_post_tool_use_branch.sh:284` 근처 `audit-rt-…\|audit-sandbox.sh` 쌍 | `qg-base-…` 쌍이 같은 동작을 문다 — 「지금 지키는 것」 에 그 쌍 |
| `check_slots.py` 의 `("plugin-audit:audit-refuter", "findings")` 면제와 `test_slot_files.sh` 의 개수 4 | 면제를 빼고 `EXEMPT_SLOTS_BASELINE` · `test_slot_files.sh` 의 기대값을 3 으로 맞춘다(축소). 줄어든 개수 단언이 여전히 이빨이 있는지 Task 5 에서 변이로 본다 |
| `test_codex_project_doc_off.sh` 의 plugin-audit 러너 양성 대조 | 원소 빼기. 남는 러너로 도출이 공허하지 않은지 Task 4 에서 본다 |
| 3절 그 밖의 원소 빼기(`test_invocation_surface.sh` F · `v-c9` 변이, 사본 · 러너 락) | 옮기면 표에 안 올린다(확인이 남는다). 지우면 올린다 |

- [ ] **Step 2: 보안 확인 칸을 채운다**

`docs/testing.md` 의 보안 갈래 목록과 견준다. `test_web_kill_switch.sh` · `test_inline_python_isolated.sh` · `check_invocation_surface.py` 행은 끄기 · 격리 · 호출 표면이라 보안에 닿는지 반드시 적는다.

- [ ] **Step 3: 사용자 승인을 받는다**

표를 대화에 보이고 `AskUserQuestion` 하나로 묻는다 — 「승인 (권장)」 / 「고칠 행이 있다」. 승인 전에는 Task 3 이후의 지우는 커밋을 만들지 않는다.
Expected: 승인. 고칠 행이 있으면 고쳐 다시 묻는다.

---

### Task 3: 폴더 · marketplace · codex 계열 정리 (AC1 · AC3)

**Files:**
- Delete: `plugins/plugin-audit/` · `shared/codex/read_preamble.sh`(Step 2 확인 뒤)
- Modify: `.claude-plugin/marketplace.json`
- Modify(사본 셋 같이): `shared/codex/codex_jsonl.py` · `plugins/quality-gates/scripts/codex_jsonl.py` · `plugins/spec-distill/scripts/codex_jsonl.py` · `shared/codex/runner_common.sh` · `plugins/quality-gates/scripts/runner_common.sh` · `plugins/spec-distill/scripts/runner_common.sh`
- Modify: `shared/codex/detect_codex.sh` · `shared/codex/codex_findings_to_yaml.py` · `plugins/quality-gates/scripts/{qg-worktree.sh,run_codex_reviewer.sh,run_artifact_codex_reviewer.sh}`
- Test(고침): `plugins/quality-gates/tests/{test_codex_copies_agree.sh,test_codex_runner_degrade_contract.sh,lib/codex_observation.sh,test_codex_gate_observation.sh,test_codex_prompt_untrusted_clause.sh,test_codex_runner_no_effort_pin.sh,test_detect_codex.sh}` · `plugins/spec-distill/tests/{test_detect_codex.sh,test_brief_review_no_external_precondition.sh,test_web_kill_switch.sh}` · `shared/tests/test_codex_project_doc_off.sh`

**Interfaces:**
- Consumes: Task 2 의 승인받은 표
- Produces: 폴더가 없는 트리. Task 4–5 는 이 트리에서 RED 가 난 락을 고친다.

- [ ] **Step 1: 폴더와 marketplace 항목을 지운다**

`git rm -r plugins/plugin-audit` 하고 `.claude-plugin/marketplace.json` 의 plugin-audit 객체를 뺀다. 링크 다섯의 정본(`shared/style/plain-language.md` · `shared/codex/prompt-preamble.md` · `shared/deps/check_deps.py` · `shared/codex/detect_codex.sh` · `shared/entry/entry_preflight.py`)은 둔다.
Run: `python3 -c 'import json;d=json.load(open(".claude-plugin/marketplace.json"));print([p["name"] for p in d["plugins"]])'`
Expected: `plugin-audit` 이 없는 목록.

- [ ] **Step 2: `read_preamble.sh` 소비자를 다시 센다**

Run: `git grep -n read_preamble -- . ':!docs/archive' ':!docs/superpowers'`
Expected: `shared/codex/read_preamble.sh` 자신만 나온다 → `git rm`. 다른 자리가 나오면 지우지 않고 머리 주석만 지금 꼴로 고친다.

- [ ] **Step 3: codex 사본 셋의 주석을 고친다**

`codex_jsonl.py` 4–5 · 24–25행 근처의 「plugin-audit의 `codex_audit_to_json.py`」 를 지금 소비자만 말하도록 고치고, `runner_common.sh` 18–19행 근처의 「소비자 `plugins/plugin-audit/scripts/assemble-audit-data.py:8`」 구절을 지운다. 2026-08-17 통합 이력 주석(설계 2절 (다))은 둔다. 세 파일을 같은 글자로 고친다.
Run: `cmp shared/codex/codex_jsonl.py plugins/quality-gates/scripts/codex_jsonl.py && cmp shared/codex/codex_jsonl.py plugins/spec-distill/scripts/codex_jsonl.py && cmp shared/codex/runner_common.sh plugins/quality-gates/scripts/runner_common.sh && cmp shared/codex/runner_common.sh plugins/spec-distill/scripts/runner_common.sh && echo same`
Expected: `same`. (`codex_jsonl.py` 의 사본이 정본과 줄 번호가 하나 어긋나 있으면 지금 그 차이를 사본 락이 어떻게 허용하는지 `test_codex_copies_agree.sh` 를 읽고 따른다.)

- [ ] **Step 4: 나머지 codex 스크립트 주석을 고친다**

`detect_codex.sh` 5 · 12행의 「세 플러그인(… · plugin-audit)」 · 「세 사본」 을 둘로, `codex_findings_to_yaml.py` · qg 스크립트 셋의 plugin-audit 언급을 설계 2절 (나)대로 고친다. 「형제 `run_audit_codex_reviewer.sh` 의 형태」 같은 구절은 지운다.

- [ ] **Step 5: codex 락들을 고친다**

설계 2절 (가)대로 원소를 뺀다 — `test_codex_copies_agree.sh` 의 `PA=` 와 plugin-audit 사본 대조, 15 · 208 · 226행 「세 링크」 · 「세 사본」 → 둘. `test_codex_runner_degrade_contract.sh` 의 `PA=`(295행 근처) · `codex_audit_to_json.py` 픽스처(368–369행 근처) · 「러너 넷」(25 · 241 · 248행) → 셋. `test_codex_gate_observation.sh:154` 의 `PA="$plugin_root"` 를 뺀다. `test_web_kill_switch.sh` 의 감사 갈래는 표 승인대로 지운다. `test_codex_project_doc_off.sh` 의 양성 대조에서 plugin-audit 러너를 뺀다.

- [ ] **Step 6: 이 Task 의 테스트를 돈다**

Run: `for t in plugins/quality-gates/tests/test_codex_copies_agree.sh plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh plugins/quality-gates/tests/test_codex_gate_observation.sh plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh plugins/quality-gates/tests/test_detect_codex.sh plugins/spec-distill/tests/test_detect_codex.sh plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh plugins/spec-distill/tests/test_web_kill_switch.sh shared/tests/test_codex_project_doc_off.sh; do bash "$t" >/dev/null 2>&1 && echo "ok $t" || echo "RED $t"; done`
Expected: 전부 `ok`.

- [ ] **Step 7: 커밋한다**

```bash
git add -A plugins/quality-gates plugins/spec-distill shared/codex shared/tests/test_codex_project_doc_off.sh .claude-plugin/marketplace.json
git commit -m "chore(plugin-audit): 폴더 · marketplace 항목과 codex 계열 참조를 걷는다"
```
(`git rm` 한 폴더는 이미 stage 돼 있다. `git add -A` 는 이 경로들에만 건다.)

- [ ] **Step 8: 줄어든 대조에 변이를 건다(AC3)**

커밋 뒤에 건다. 변이마다 걸고 → 락을 돌려 RED 를 보고 → `git checkout HEAD -- <파일>` 로 되돌리고 → `git diff HEAD` 가 빈지 본다.
- `test_codex_copies_agree.sh`: `plugins/spec-distill/scripts/codex_jsonl.py` 에 주석 한 줄을 더한다 → RED. `runner_common.sh` 사본에도 한 번.
- `test_codex_runner_degrade_contract.sh`: 남는 러너 하나(`run_artifact_codex_reviewer.sh`)의 degrade 계약 줄 하나를 바꾼다 → RED.
- `test_codex_project_doc_off.sh`: 남는 러너 하나에서 project-doc 끄기 인자를 지운다 → RED.

각 결과를 `~/.claude/sdd-mirror/remove-plugin-audit/mutations.md` 에 「파일 · 변이 · 결과」 한 줄로 적는다.

---

### Task 4: shared 락 · 호출 표면 · README (AC3)

**Files:**
- Modify: `shared/entry/check_invocation_surface.py` · `shared/README.md`
- Test(고침): `shared/tests/{assert.sh,fixtures/ask-sites.tsv,test_assert_behavior.sh,test_check_deps.sh,test_copy_of_contract.sh,test_cost_disclosure.sh,test_dispatch_disposition.sh,test_entry_dep_needs.sh,test_entry_preflight.sh,test_inline_python_isolated.sh,test_invocation_surface.sh,test_plugin_description_parity.sh,test_python_floor.sh,test_runner_disposition.sh,test_skill_cost_class_place.sh,test_switch_tables.sh,test_no_new_duplication.sh}`

**Interfaces:**
- Consumes: Task 3 의 폴더 없는 트리 · Task 2 의 표
- Produces: 없음(다른 Task 가 이 파일들의 이름을 쓰지 않는다)

`test_copy_of_contract.sh` · `test_cost_disclosure.sh` · `test_dispatch_disposition.sh` · `test_invocation_surface.sh` · `test_switch_tables.sh` 다섯은 #387 이 고친 꼴을 기준으로 다시 읽고 고친다.

- [ ] **Step 1: 호출 표면 검사를 고친다**

`check_invocation_surface.py` 에서 `ENTRY_SKILLS` 의 `("plugin-audit", "plugin-audit")` 행을 빼고, `USER_ONLY = frozenset({("project-init", "project-init")})`, 198행 메시지를 `"disable-model-invocation: true 는 project-init 에만 둔다"` 로 바꾼다. `OLD_NAME_RE` 에서 `auditing-plugins` 와 `commands/(…)` 속 `plugin-audit` 갈래를 표 승인대로 뺀다.

- [ ] **Step 2: `test_invocation_surface.sh` 의 변이를 옮긴다**

「F 반전: plugin-audit 에서 제거」 변이를 project-init SKILL 대상으로 옮긴다(같은 변이가 이미 있으면 지운다). 축 C `v-c9`(사전 검사 스크립트 삭제) 변이는 `plugins/project-init/scripts/entry_preflight.py` 대상으로 옮긴다. 84행 근처 `PA=` 는 뺀다.
Run: `bash shared/tests/test_invocation_surface.sh`
Expected: 전부 통과. 옮긴 두 변이가 각각 RED 를 낸다는 줄이 출력에 있다.

- [ ] **Step 3: 나열 락에서 원소를 뺀다**

Task 1 `refs.txt` 의 shared 테스트마다 plugin-audit 원소 · `PA=` · 경로를 뺀다(설계 2절 (가)). 개수 글도 맞춘다 — `test_switch_tables.sh` 3행 「넷」 · 71행 `len(plugins) == 4` → 3 과 메시지 「셋」, `test_check_deps.sh:17` · `test_entry_preflight.sh:77` 「배포 지점 넷」 → 셋, `test_no_new_duplication.sh:245` 주석의 「네 플러그인」 은 그 문장이 plugin-audit 를 센 것이면 맞춘다. `test_dispatch_disposition.sh` 95 · 219행 근처의 `smoke-workflow.js` 주석은 지금 꼴로 고치거나 지운다. `test_cost_disclosure.sh` 97–100행의 `PA` 창은 뺀다.

- [ ] **Step 4: 실행 절과 머리 주석을 정리한다**

`test_inline_python_isolated.sh` 405행 근처부터의 plugin-audit 실행 절을 표 승인대로 지운다. `test_plugin_description_parity.sh` 머리 주석의 「`check-staleness.py` 의 `scan_description_drift` 와 같다」 를 지운다.

- [ ] **Step 5: `shared/README.md` 를 고친다**

31 · 32행 「네 플러그인에 심볼릭 링크」 → 「세 플러그인에」, 38행 「플러그인 넷이」 → 「셋이」. `python/` 행의 「심볼릭 링크는 plugin-audit 의 containment 검사를 깬다」 이유 구절만 지우고 물리 사본 배포 글은 둔다.

- [ ] **Step 6: 이 Task 의 테스트를 돈다**

Run: Task 4 Files 의 테스트 파일마다 `bash <파일>`(`assert.sh` · `ask-sites.tsv` 는 그것을 읽는 테스트로 대신 돈다 — `test_assert_behavior.sh` 와, `ask-sites.tsv` 를 읽는 테스트는 `git grep -l ask-sites.tsv shared/tests` 로 찾는다)
Expected: 전부 통과.

- [ ] **Step 7: 커밋한다**

```bash
git add shared/entry shared/README.md shared/tests
git commit -m "chore(shared): plugin-audit 를 나열하던 락 · 호출 표면 · README 를 셋으로 줄인다"
```

- [ ] **Step 8: 줄어든 락에 변이를 건다(AC3)**

Task 3 Step 8 과 같은 꼴로 건다.
- `check_invocation_surface.py`(축 F): project-init SKILL 에서 `disable-model-invocation: true` 를 지운다 → `test_invocation_surface.sh` RED. quality-gates 진입 SKILL 하나에 그 줄을 더한다 → RED.
- `test_switch_tables.sh`: 남는 플러그인 하나의 `switches.md` 에서 「남음」 행의 변수 하나를 읽는 코드를 지운다 → 절 D RED.
- `test_codex_project_doc_off.sh` 는 Task 3 에서 했다.

`mutations.md` 에 적는다.

---

### Task 5: quality-gates · project-init 락, tools, 레포 문서 (AC3)

**Files:**
- Modify: `plugins/quality-gates/README.md` · `tools/adjudication/check_slots.py` · `tools/plain-language/measure_output.py` · `docs/testing.md` · `docs/plugin-authoring.md`
- Test(고침): `plugins/quality-gates/tests/{test_governance_no_capability_caps.sh,test_agent_model_mutation.sh,test_plain_readme.sh,test_slot_files.sh}` · `plugins/project-init/tests/test_post_tool_use_branch.sh`

**Interfaces:**
- Consumes: Task 2 의 표
- Produces: 없음

- [ ] **Step 1: 저술 가이드와 테스트 문서를 고친다**

`docs/plugin-authoring.md`
- 50행 「검증 — `/plugin-audit:plugin-audit` …」 줄을 지운다.
- 26행 `reference: plugins/plugin-audit/agents/*.md` → `reference: plugins/spec-distill/agents/*.md`(2026-12-05 확인: 그 폴더의 agent 는 모두 `model` 키가 없다).
- 27행 「(예: `smoke-probe`)」 괄호를 지운다. 남는 agent 는 모두 판정이나 결정 재료를 내고 smoke-probe 처럼 사람이 읽는 출력만 내는 것이 없다(**계획자 판단**).

`docs/testing.md` 77행의 예시 `plugins/plugin-audit/tests/test_preamble_schema_parity.py` 를 지우고 `shared/tests/test_charter_citations.sh` 하나로 둔다.

- [ ] **Step 2: 규칙 검사 락을 고친다**

`test_governance_no_capability_caps.sh`: 156행 근처 양성 단언을 지우고, 153행 근처 `for gone in` 목록에서 `` `/plugin-audit` ( `` 토큰을 뺀다. 140행 근처 「예시 이름 실재」 루프에서 plugin-audit 경로 둘을 빼고, 183행 근처 「락 · 스크립트 · skill 이면 그것을 고친다」 루프는 qg README 하나로 준다. 남은 루프가 원소 하나여도 실제로 그 파일을 읽는지 본다.

- [ ] **Step 3: agent 모델 변이 락의 대상을 옮긴다**

`test_agent_model_mutation.sh` 61행 근처 `f="plugins/plugin-audit/agents/smoke-probe.md"` → `f="plugins/spec-distill/agents/relay-checker.md"`. relay-checker 는 `pairs` 목록에 없어, 「스윕만이 그 변이를 잡는다」 는 뜻이 그대로 남는다.
Run: `bash plugins/quality-gates/tests/test_agent_model_mutation.sh`
Expected: 「양성 — 스윕 GREEN (변이 전)」 과 변이마다 「스윕: «…» → RED」 가 ok.

- [ ] **Step 4: README 락과 qg README 를 고친다**

`test_plain_readme.sh` 16행을 표 승인대로 지운다(15행은 둔다). `plugins/quality-gates/README.md:503` 근처의 「`plugins/plugin-audit` 로 옮겨 갔다(`DEVBREW_PLUGIN_AUDIT_DISABLE_RUNTIME_SANDBOX`)」 를 「plugin-audit 로 옮겼다가 2026-12-05 플러그인째 지웠다」 로 맺는다(설계 2절 (다)). 그 문장의 변수 이름은 지운다.

- [ ] **Step 5: project-init 락과 tools 를 고친다**

`test_post_tool_use_branch.sh:284` 근처에서 `audit-rt-…|audit-sandbox.sh` 쌍을 뺀다. `check_slots.py` 에서 `("plugin-audit:audit-refuter", "findings")` 면제와 45–47행 근처 `plugin-auditor` 판정 근거 bullet 을 빼고 `EXEMPT_SLOTS_BASELINE = 3` 으로 둔다. 56행 근처 주석의 「5→4」 이력 뒤에 「→3(2026-12-05 plugin-audit 제거)」 를 잇는다. `test_slot_files.sh` 의 `len(table) != 4` · `base != 4` · 메시지 「넷」 · 13행 머리 설명과 검사 이름 `exempt_count_4` 를 3 으로 맞춘다(이름을 바꾸면 그 이름을 부르는 자리도 함께). `measure_output.py` 의 `DEVBREW_PLUGINS` 에서 plugin-audit 를 뺀다.

- [ ] **Step 6: 이 Task 의 테스트를 돈다**

Run: `for t in plugins/quality-gates/tests/test_governance_no_capability_caps.sh plugins/quality-gates/tests/test_agent_model_mutation.sh plugins/quality-gates/tests/test_plain_readme.sh plugins/quality-gates/tests/test_slot_files.sh plugins/project-init/tests/test_post_tool_use_branch.sh; do bash "$t" >/dev/null 2>&1 && echo "ok $t" || echo "RED $t"; done`
Expected: 전부 `ok`. `check_slots.py` 를 돌리는 다른 락이 있으면(`git grep -l check_slots -- '*/tests/*'`) 그것도 돈다.

- [ ] **Step 7: 커밋한다**

```bash
git add plugins/quality-gates plugins/project-init tools docs/testing.md docs/plugin-authoring.md
git commit -m "chore(qg): plugin-audit 를 가리키던 락 · 슬롯 면제 · 저술 가이드를 정리한다"
```

- [ ] **Step 8: 줄어든 락에 변이를 건다(AC3)**

- `test_slot_files.sh`: `check_slots.py` 의 `EXEMPT_SLOTS` 에서 artifact-adversarial 면제를 지운다 → RED(「면제 등록이 셋이 아니다」). `EXEMPT_SLOTS_BASELINE = 4` 로 되돌린다 → RED.
- `test_governance_no_capability_caps.sh`: 「예시 이름 실재」 루프에 남은 경로가 가리키는 파일 하나를 사본에서 지운다 → RED.
- `test_post_tool_use_branch.sh`: `qg-base-…` 쌍의 판정을 깨는 변이 하나 → RED.

`mutations.md` 에 적는다.

---

### Task 6: 기록 · guards · 남은 참조 0건 (AC2 · AC5)

**Files:**
- Modify: `docs/removed-tests.md`
- 그 밖: Step 3–4 가 찾은 자리

**Interfaces:**
- Consumes: Task 2 의 승인받은 표 · Task 1 의 `counts.txt`
- Produces: AC2 가 0건인 트리

- [ ] **Step 1: 지운 테스트 기록을 쓴다**

`docs/removed-tests.md` 의 「줄의 꼴」 대로 쓴다. plugin-audit 테스트 폴더는 한 줄 — 테스트 칸 `plugins/plugin-audit/tests/(<그때 센 개수>개)`, 지키던 것 「plugin-audit 플러그인의 동작」, 판정 「동작이 사라져 지킬 문장이 없음」, 지금 지키는 것 「없음 — 받아들임」. 다만 `test_every_plugin_of_this_repo_has_readers_present` 는 Task 2 결과대로 따로 한 줄을 두고 「지금 지키는 것」 에 그 경로를 적는다. 바깥 락에서 빠진 단언은 표의 행마다 한 줄이다. PR 번호는 PR 을 연 뒤 채운다(Task 8).

- [ ] **Step 2: guards 커버리지 락을 돈다**

Run: `bash shared/tests/test_guards_coverage_bidirectional.sh`
Expected: 통과. 지운 파일(`plugins/plugin-audit/**` · `shared/codex/read_preamble.sh`)이 어떤 `# guards:` 글롭의 유일한 대상이어서 RED 가 나면 그 선언을 남는 대상으로 고치거나 지운다(지우면 Task 2 표에 행을 더해 다시 승인받는다).

- [ ] **Step 3: 확장 패턴으로 남은 참조를 찾는다**

Run: `git ls-files -z | xargs -0 grep -nE 'plugin-audit|plugin_audit|PLUGIN_AUDIT|plugin-auditor|audit-refuter|smoke-probe|smoke-workflow|audit-workflow|audit-sandbox|audit-rt-|run_audit_codex|codex_audit_to_json|assemble-audit|auditing-plugins|(^|[^A-Za-z_])PA=' | grep -vE '^(docs/archive/|docs/superpowers/|docs/qg-intent-answers/)|CHANGELOG\.md:|^docs/removed-tests\.md:'`
Expected: 남는 줄은 설계 2절 (다)의 이력 주석뿐이다(예: `codex_jsonl.py` 의 2026-08-17 통합 이력, qg README 의 「옮겼다가 … 지웠다」). 각 줄을 열어 이력인지 확인한다. 이력이 아니면 고친다.

- [ ] **Step 4: 개수 글을 다시 찾는다**

Task 1 Step 5 의 명령을 다시 돈다.
Expected: plugin-audit 를 세던 줄이 남지 않는다(`counts.txt` 와 견준다).

- [ ] **Step 5: 커밋한다**

```bash
git add docs/removed-tests.md
git commit -m "docs(removed-tests): plugin-audit 를 걷으며 사라진 확인을 적는다"
```
Step 2–4 에서 고친 파일이 있으면 그 파일도 이 커밋에 싣는다.

---

### Task 7: 판 올림과 CHANGELOG (AC4)

**Files:**
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`
- project-init: 설치본이 바뀌었을 때만(아래 Step 1)

**Interfaces:**
- Consumes: Task 3–6 의 커밋

- [ ] **Step 1: 설치본이 바뀐 플러그인을 가린다**

Run: `git diff --name-only origin/main...HEAD -- plugins/quality-gates plugins/spec-distill plugins/project-init | grep -vE '/tests/|/CHANGELOG\.md$|/README\.md$'`
Expected: quality-gates · spec-distill 의 `scripts/` 파일이 나온다. 링크로 싣는 `shared/codex/detect_codex.sh` · `codex_findings_to_yaml.py` 를 바꿨으므로 둘 다 올린다. project-init 의 `scripts/` 등이 나오지 않으면 project-init 은 올리지 않는다.

- [ ] **Step 2: 판을 올린다**

각 `plugin.json` 의 `version` 을 읽어 patch 를 하나 올린다. 같은 판으로 올린 다른 PR 이 먼저 머지됐는지 `git diff origin/main -- plugins/*/.claude-plugin/plugin.json` 로 직접 견준다(같은 판은 충돌 없이 조용히 합쳐진다).

- [ ] **Step 3: CHANGELOG 에 적는다**

각 `CHANGELOG.md` 맨 위 항목 꼴을 따라 새 판 항목을 쓴다 — 「plugin-audit 플러그인을 지우며 codex 사본 · 러너 주석과 락에서 그 갈래를 뺐다」. 판이 연속인지(앞 판 + 1) 본다.

- [ ] **Step 4: 판 락을 돈다**

Run: `git grep -l 'CHANGELOG' -- 'shared/tests/*.sh' 'plugins/*/tests/*.sh' | head` 로 판 · CHANGELOG 연속 락을 찾아 돈다.
Expected: 통과.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(release): quality-gates · spec-distill patch 판 올림"
```

---

### Task 8: 브랜치 전체 확인 · PR (AC6 · AC3 · AC5 기록)

**Files:**
- Create(git 밖): `~/.claude/sdd-mirror/remove-plugin-audit/branch-failed.txt` · `ac-report.md`
- Modify: `docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md`(미룸 표가 생길 때만) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 브랜치 스위트를 한 번 돌아 기준과 견준다**

Run: `bash tools/suite/run-all.sh 2>&1 | grep '^FAILED' | sort > ~/.claude/sdd-mirror/remove-plugin-audit/branch-failed.txt; comm -13 ~/.claude/sdd-mirror/remove-plugin-audit/baseline-failed.txt ~/.claude/sdd-mirror/remove-plugin-audit/branch-failed.txt`
Expected: 빈 출력(새 실패 없음). worktree 전용 `TestCrossResolverAdvisory` 는 새 실패로 세지 않는다. 기준이 Task 1 이후 main 에서 달라졌으면(다른 PR 머지) 기준을 다시 잰다.

- [ ] **Step 2: 마지막 전체 리뷰에 AC 를 싣는다**

고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 1–6 을 그대로 싣고, AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 한다. 리뷰에 함께 묻는다 — 설계문서에 `## 있는 것 검토` 절이 없으니(새로 만드는 것이 없다) 이 PR 이 대신할 장치나 새 갈래를 만들지 않았는가(Non-goals · Anti-goals). 보고를 `~/.claude/sdd-mirror/remove-plugin-audit/ac-report.md` 에 적는다.

- [ ] **Step 3: 미룸 · 빠짐을 설계문서에 올린다**

미룸 · 빠짐과 리뷰 후속으로 미룬 것이 있으면 설계문서에 `## 미룸` 표(항목 · 이유 · 받는 곳)를 만들어 올리고 커밋한다.

- [ ] **Step 4: 묶음 대조를 돈다**

Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.2.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md ~/.claude/sdd-mirror/remove-plugin-audit/ac-report.md`
Expected: 경고가 있으면 사용자에게 그대로 보인다.

- [ ] **Step 5: PR 을 연다**

본문(한국어)에 싣는다 — 승인받은 다섯 칸 표 그대로 · `mutations.md` 의 변이 기록(AC3) · 판 올림 · 「머지 뒤 할 일: `claude plugin uninstall plugin-audit`, `.claude/plugin-audit/` 폴더는 지워도 된다」. PR 번호를 `docs/removed-tests.md` 의 이번 줄들에 채워 커밋 · push 한다.

- [ ] **Step 6: #388 지휘에 알린다**

#388 의 로드맵 지휘(또는 그 PR 의 담당)에게 「plugin-audit 테스트 정리는 이 PR 이 폴더째 지우므로 빼고 project-init 만 남겨 달라」 고 알린다. 지휘 세션을 찾지 못하면 #388 PR 댓글로 남기기 전에 사용자에게 묻는다.
