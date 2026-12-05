---
name: remove-plugin-audit
type: design
created_at: 2026-12-05
next_phase: superpowers:writing-plans
---

# plugin-audit 플러그인 걷어내기 · Design

> 더 쓰지 않는 `plugin-audit` 플러그인을 레포에서 통째로 지우고, 지금 살아 있는 파일 가운데 그것을 가리키는 줄을 한 PR 에서 모두 정리한다.

## Context / Why

- 사용자는 plugin-audit 를 더 쓰지 않는다(2026-12-05 「이제 사용을 안해」). 그래서 대신할 장치는 만들지 않고 걷어내기만 한다.
- plugin-audit(판 2.0.3)는 skill 1 · agent 3 · 스크립트 약 25 · 테스트 40 과 marketplace 항목으로 되어 있다.
- 다른 플러그인은 plugin-audit 의 파일을 실행하지 않는다. 다만 약 50개 파일이 이름 · 경로로 그것을 가리킨다. 대부분은 「플러그인 넷」 을 나열하는 shared 락이고, 나머지는 qg · spec-distill 의 「codex 사본이 서로 같다」 락과 주석 · 문서다.

## Goals

- `plugins/plugin-audit/` 와 marketplace 항목이 사라진다.
- 지금 살아 있는 파일(아래 「남기는 것」 밖) 가운데 plugin-audit 를 가리키는 줄이 남지 않는다. 별칭으로 가리키는 줄도 포함한다 — `PA=` · `plugin-auditor` · `audit-refuter` · `smoke-probe` · `audit-sandbox` · `run_audit_codex_reviewer` 따위.
- plugin-audit 를 빼서 대상이 줄어든 락은 남은 대상에서 여전히 잡는다. 「사본 셋 → 둘」 이 되어도 공허해지지 않는다.
- 전체 스위트가 머지 전 대조에서 이 PR 때문에 새로 깨지지 않는다.

## Non-goals

- 옛 기록은 고치지 않는다 — `docs/archive/**` · `docs/superpowers/**`(이 설계문서 제외) · `docs/qg-intent-answers/**` · 각 플러그인 `CHANGELOG.md` 의 지난 항목 · `docs/removed-tests.md` 의 지난 줄.
- 지난 일을 말하는 주석은 둔다. 예: `codex_jsonl.py` 의 「plugin-audit 사본에만 있던 이 가드를 정본에 흡수했다(2026-08-17 통합)」 는 지금도 참인 이력이다.
- 「플러그인 감사」 를 대신할 장치나 지침을 새로 두지 않는다.
- 사용자 컴퓨터의 설치본(`claude plugin uninstall plugin-audit`)과 예전 감사 결과 폴더(`.claude/plugin-audit/`)는 레포 일이 아니다. PR 머지 뒤 사용자에게 안내만 한다.

## Anti-goals

- 반쯤 걷힌 상태. 폴더는 없는데 주석 · 문서 · 락이 그 파일을 가리키는 것이다.
- 대상만 줄고 확인은 공허해진 락. 예: 「셋이 같다」 를 「둘이 같다」 로 바꿨는데 하나만 읽는 것, 양성 대조가 빠진 부재 단언.
- 옛 이름을 알아보고 「없어졌다」 고 안내하는 갈래를 새로 두는 것.

## Constraints

- **순서.** PR #387(shared 테스트 정리)이 머지된 main 위에서 짠다. 겹치는 다섯 파일은 #387 이 고친 뒤의 꼴을 기준으로 고친다 — `test_copy_of_contract.sh` · `test_cost_disclosure.sh` · `test_dispatch_disposition.sh` · `test_invocation_surface.sh` · `test_switch_tables.sh`. 사용자가 2026-12-05 에 정했다.
  - 계획은 지금 써도 된다. 다섯 파일의 고침은 「구현 시작 때 #387 머지 뒤 main 에서 다시 잰다」 는 조건부 단계로 둔다. 계획의 첫 단계는 #387 머지를 확인하고, 브랜치를 그 main 위로 옮기고, 4절 목록을 다시 뽑는 것이다. #387 이 아직 열려 있으면 그 단계에서 멈춘다(**설계자 판단**).
- **#388.** 같은 로드맵의 PR #388 은 plugin-audit 테스트 9개를 정리한다. 그 로드맵 지휘에 plugin-audit 쪽을 빼고 project-init 만 남기라고 알린다(사용자 결정 2026-12-05). 이 PR 은 #388 을 기다리지 않는다. `docs/removed-tests.md` 는 이렇게 다룬다(**설계자 판단**).
  - 이 PR 의 묶음 줄은 「구현 때 `plugins/plugin-audit/tests/` 에 남아 있는 파일 전부」 를 덮는다. 개수는 그때 센다(지금 40).
  - #388 이 plugin-audit 쪽을 뺀 채 머지되면 겹치는 줄이 없다.
  - #388 이 plugin-audit 쪽을 단 채 먼저 머지되면, 그 줄은 지난 줄이라 그대로 두고 묶음 줄만 더한다.
  - 레포에 이미 있는 plugin-audit 테스트의 옛 줄(PR #347 등)도 고치지 않는다.
- **판 올림**(CLAUDE.md). 설치본이 바뀌는 플러그인마다 patch 판을 한 번 올리고 `CHANGELOG.md` 에 적는다. 셋 다 v1.0.0 이상이다.
  - quality-gates: `scripts/` 의 실물 파일 주석(`qg-worktree.sh` · `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` · `codex_jsonl.py` · `runner_common.sh`)과 링크로 싣는 `shared/codex/detect_codex.sh` · `codex_findings_to_yaml.py`.
  - spec-distill: `scripts/` 의 실물 사본 `codex_jsonl.py` · `runner_common.sh` 와 같은 링크 둘.
  - project-init: 바뀌는 것이 `tests/` 뿐이면 올리지 않는다.
  - 판 번호는 박지 않는다. 구현 때 `plugin.json` 에서 읽는다.
- **사본 일치.** `codex_jsonl.py` · `runner_common.sh` 는 `shared/codex/` 정본과 qg · spec-distill 실물 사본이 글자까지 같아야 한다(`test_codex_copies_agree.sh`). 주석은 세 곳을 똑같이 고친다.
- **테스트 지우기 승인**(`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」). 지우거나 줄이는 확인을 다섯 칸 표 하나로 만들어 사용자 승인을 받은 뒤 지우는 커밋을 만든다. 승인받은 표는 PR 본문에 그대로 싣는다.
- **기록.** 확인이 사라지는 것은 `docs/removed-tests.md` 에 남긴다. plugin-audit 테스트 폴더 40개는 「동작이 사라져 지킬 문장이 없음」 으로 한 줄에 묶는다. 바깥 락에서 빠지는 단언은 파일마다 한 줄이다.

## Approaches

| 길 | 얻는 것 | 내주는 것 |
|---|---|---|
| **A. 한 PR 로 통째 걷기 (고름)** | 끝나면 거짓 인용이 남지 않는다. 대상이 준 락을 한자리에서 다 본다 | diff 가 크다(약 50개 파일 + 폴더 삭제) |
| B. 두 PR 로 나누기(삭제 · RED 고침 → 주석 · 문서) | 첫 PR 이 작다 | 그사이 주석 · 문서가 없는 파일을 가리킨다. RED 가 안 나는 공허한 락을 첫 PR 에서 놓치기 쉽다 |

- 「폐기 표시 후 나중에 삭제」 는 처음부터 뺐다. 쓰는 사람이 사용자뿐이고 그 사용자가 쓰지 않는다.
- 사용자가 2026-12-05 에 A 를 골랐다.

## 설계

### 1. 지우는 것

- `plugins/plugin-audit/` 전체. 링크 다섯은 링크만 지우고 정본(`shared/style/plain-language.md` · `shared/codex/prompt-preamble.md` · `shared/deps/check_deps.py` · `shared/codex/detect_codex.sh` · `shared/entry/entry_preflight.py`)은 둔다 — 다른 플러그인도 싣는다.
- `.claude-plugin/marketplace.json` 의 plugin-audit 항목.
- `shared/codex/read_preamble.sh` — 배포되지 않는 참조 구현이다. 머리 주석이 말하는 유일한 소비 자리가 plugin-audit 러너였다. 소비자가 0 이 되므로 지운다(**설계자 판단**). 구현 때 `git grep read_preamble` 로 참조가 이 파일 하나뿐인지 다시 확인한다. 아니면 지우지 않고 주석만 고친다.

### 2. 바깥 참조를 다루는 규칙

참조마다 셋 가운데 하나로 다룬다.

| 갈래 | 무엇 | 다루는 법 |
|---|---|---|
| (가) 나열에서 한 갈래 빼기 | 플러그인 · skill · 사본 · 변수 · 호출 파일을 열거하는 목록, 루프, 표, fixture 행 | 그 원소를 뺀다. 「둘」 · 「셋」 같은 개수 글이나 짝이 있으면 함께 맞춘다 |
| (나) 지금을 말하는 주석 · 문서 | 「소비자는 plugin-audit 의 X 다」, 「세 플러그인의 사본」, 「형제 `run_audit_codex_reviewer.sh` 의 형태를 쓴다」, 저술 가이드의 「검증」 줄 | 사실을 지금 꼴로 고치거나 그 구절을 지운다 |
| (다) 지난 일을 말하는 주석 | 「plugin-audit 사본에만 있던 가드를 흡수했다(날짜)」, 「quality-gates 에서 plugin-audit 로 옮겨 갔다」(qg README · CHANGELOG) | 둔다 — 가리키는 파일이 없어져도 이력으로 참이다. 단, 지금 있는 경로처럼 읽히는 줄(예: qg README 「`plugins/plugin-audit` 로 옮겨 갔다」)은 「옮겼다가 2026-12-05 플러그인째 지웠다」 로 맺는다 |

### 3. 뜻이 바뀌는 자리

단순 원소 빼기가 아니라 확인의 뜻이 달라지는 곳이다. 계획에서 하나씩 다룬다.

- `shared/entry/check_invocation_surface.py`
  - `USER_ONLY` 가 `{project-init}` 하나가 된다. 메시지 「{plugin-audit, project-init} 둘에만」 도 하나로 고친다.
  - 축 F 를 무는 `test_invocation_surface.sh` 의 「F 반전: plugin-audit 에서 제거」 변이는 project-init 대상으로 옮긴다. 이미 같은 변이가 있으면 지운다.
  - 축 C 의 `v-c9`(plugin-audit 의 사전 검사 스크립트 삭제) 변이도 남는 플러그인 하나로 옮긴다.
- `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
  - 저술 가이드에 `/plugin-audit:plugin-audit` 완전명이 **있다** 는 양성 단언은 지운다. 「검증」 줄을 가이드에서 지우므로 지킬 문장이 없다.
  - 「예시 이름 실재」 루프에서 plugin-audit 경로 둘을 뺀다.
  - 「락 · 스크립트 · skill 이면 그것을 고친다」 루프는 qg README 하나로 준다.
- `plugins/quality-gates/tests/test_codex_copies_agree.sh` · `test_codex_runner_degrade_contract.sh` · `tests/lib/codex_observation.sh` · `test_codex_gate_observation.sh`
  - 사본 · 러너 · 끄기 변수 셋이 둘이 된다. 남은 둘을 실제로 대조하는지, 양성 대조가 남았는지 본다.
- `shared/tests/test_codex_project_doc_off.sh` — 「도출 목록에 있다」 양성 대조에서 plugin-audit 러너를 뺀다. 남는 셋으로 도출이 공허하지 않은지 본다.
- `shared/tests/test_inline_python_isolated.sh` — plugin-audit 스크립트 둘을 **실행해** 확인하던 절(심은 모듈이 실행되지 않았다 · 비 UTF-8 로캘에서 한국어 JSON)을 지운다.
  - 같은 성질을 다른 플러그인 스크립트로 이미 무는지 연다. 물면 「지금 지키는 것」 에 그 경로를 적는다. 안 물면 「없음 — 받아들임」 으로 기록한다.
- `plugins/spec-distill/tests/test_web_kill_switch.sh` — `run_audit_codex_reviewer.sh` 갈래(은퇴한 감사 웹 끄기)를 지운다.
- `shared/tests/test_plugin_description_parity.sh` — 머리 주석 「술어는 `check-staleness.py` 의 `scan_description_drift` 와 같다」 를 지운다. 락 자체는 디스크의 `plugin.json` 에서 대상을 도출하므로 그대로 돈다.
- `plugins/project-init/tests/test_post_tool_use_branch.sh` — detached 사본 두 쌍 가운데 `audit-rt-…|audit-sandbox.sh` 쌍을 뺀다. `qg-base-…` 쌍이 같은 동작을 문다.
- `tools/adjudication/check_slots.py` — `plugin-audit:audit-refuter` 슬롯과 그 주석을 뺀다. 이 도구가 슬롯 목록을 기대값과 대조하는 락이 있으면 함께 맞춘다.
- `tools/plain-language/measure_output.py` — `DEVBREW_PLUGINS` 에서 뺀다.
- `shared/README.md` 의 `python/` 행 — 「심볼릭 링크는 plugin-audit 의 containment 검사를 깬다」 는 이유가 사라진다. 물리 사본 배포는 그대로 두고, 그 이유 구절만 지운다. 물리 사본을 링크로 바꾸는 일은 이 PR 밖이다.
- `docs/testing.md` 77행 — 예시 경로 `plugins/plugin-audit/tests/test_preamble_schema_parity.py` 를 지운다. 남는 예시 `shared/tests/test_charter_citations.sh` 하나로 둔다.
- `docs/plugin-authoring.md` 50행 — 「검증 — `/plugin-audit:plugin-audit` …」 줄을 지운다.

### 4. 참조 목록(구현 시작 때 다시 뽑는다)

2026-12-05 main(3916a4408) 기준으로 살아 있는 참조가 있는 파일이다. 별칭 패턴으로 뽑았고 `TIPA` · `STEPA` 같은 오탐은 걸렀다.

- 레포 루트 · 문서: `.claude-plugin/marketplace.json` · `docs/plugin-authoring.md` · `docs/testing.md`
- quality-gates
  - 스크립트: `qg-worktree.sh` · `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` · `codex_jsonl.py` · `runner_common.sh`
  - README: `README.md`
  - 테스트: `lib/codex_observation.sh` · `test_agent_model_mutation.sh` · `test_codex_copies_agree.sh` · `test_codex_gate_observation.sh` · `test_codex_prompt_untrusted_clause.sh` · `test_codex_runner_degrade_contract.sh` · `test_codex_runner_no_effort_pin.sh` · `test_detect_codex.sh` · `test_governance_no_capability_caps.sh` · `test_plain_readme.sh`
- spec-distill
  - 스크립트: `codex_jsonl.py` · `runner_common.sh`
  - 테스트: `test_brief_review_no_external_precondition.sh` · `test_detect_codex.sh` · `test_web_kill_switch.sh`
- project-init: `tests/test_post_tool_use_branch.sh`
- shared
  - codex: `codex_findings_to_yaml.py` · `codex_jsonl.py` · `detect_codex.sh` · `read_preamble.sh` · `runner_common.sh`
  - entry · README: `entry/check_invocation_surface.py` · `README.md`
  - 테스트: `assert.sh` · `fixtures/ask-sites.tsv` · `test_assert_behavior.sh` · `test_check_deps.sh` · `test_codex_project_doc_off.sh` · `test_copy_of_contract.sh` · `test_cost_disclosure.sh` · `test_dispatch_disposition.sh` · `test_entry_dep_needs.sh` · `test_entry_preflight.sh` · `test_inline_python_isolated.sh` · `test_invocation_surface.sh` · `test_plugin_description_parity.sh` · `test_python_floor.sh` · `test_runner_disposition.sh` · `test_skill_cost_class_place.sh` · `test_switch_tables.sh`
- tools: `adjudication/check_slots.py` · `plain-language/measure_output.py`

`plugins/*/scripts/` 의 `detect_codex.sh` · `codex_findings_to_yaml.py` 는 shared 정본의 링크라 정본만 고친다. 목록은 하한이다. 구현 시작 때 #387 머지 뒤 main 에서 다시 뽑는다. 이때 `git ls-files` 로 링크까지 보고, `.claude/` 같은 숨김 디렉토리를 빼먹지 않는다.

## 테스트할 자리

새 동작이 없어 새 테스트는 쓰지 않는다. 있는 락을 고치고, 그 고친 락이 이빨을 지키는지 본다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 남은 참조 grep | 「남기는 것」 밖 살아 있는 파일에 plugin-audit 와 그 별칭이 0건이다 | 별칭 목록에 없는 새 이름은 못 잡는다 · 일회성 검증이라 락으로 남기지 않는다 | 해당 없음 — 검증 계획의 명령 |
| 대상이 줄어든 락 | 「사본 셋 → 둘」 · 「USER_ONLY 둘 → 하나」 따위 락이 남은 대상에서 여전히 RED 를 낸다 | 남은 대상 하나를 깨는 변이로 확인한다 · 변이를 안 건 락은 못 본다 | 3절에 든 파일들 |
| 전체 스위트 | 머지 전 대조에서 이 PR 때문에 새로 깨진 것이 없다 | 기존 실패와 새 실패를 가른다 · 공허해진 락은 못 본다(위 행의 몫) | `bash tools/suite/run-all.sh` |

## Acceptance Criteria

1. `plugins/plugin-audit/` 가 없고, `marketplace.json` 에 `plugin-audit` 항목이 없다.
2. 「남기는 것」 밖의 추적 파일에서 `plugin-audit|plugin_audit|PLUGIN_AUDIT|plugin-auditor|audit-refuter|smoke-probe|audit-sandbox|audit-rt-|run_audit_codex|codex_audit_to_json|assemble-audit` 이 0건이다. 이 설계문서 · 계획 · `CHANGELOG.md` 지난 항목 · `docs/removed-tests.md` 와 2절 (다) 의 이력 주석은 예외다.
3. 3절의 「뜻이 바뀌는 자리」 마다 남은 대상 하나를 깨는 변이가 해당 락을 RED 로 만든다(변이 기록을 PR 본문에 싣는다).
4. quality-gates · spec-distill 의 판이 patch 로 하나씩 오르고 `CHANGELOG.md` 에 이 변경이 적혀 있다. project-init 은 설치본이 바뀌지 않으면 그대로다.
5. 지우거나 줄인 확인의 다섯 칸 표가 사용자 승인을 받았고 PR 본문에 있다. `docs/removed-tests.md` 에 그 줄들이 있다.
6. 전체 스위트 머지 전 대조에서 새 실패가 없다.

## Verification Plan

- AC2: `git ls-files -z | xargs -0 grep -lE '<AC2 패턴>'` 을 돌리고, 나온 목록에서 예외 경로를 빼면 빈 목록이어야 한다.
- AC2 보강: 지우는 파일(`plugins/plugin-audit/**` · `shared/codex/read_preamble.sh`)을 이름이 아니라 경로 글롭으로 잡는 선언이 있는지 본다 — 테스트의 `# guards:` 줄과 `--emit-scanned` 도출. 지운 파일이 어떤 `# guards:` 글롭의 유일한 대상이었으면 그 선언이 공허해지므로 고친다. 레포의 guards 커버리지 락을 돌려 확인한다.
- AC3: 변이는 먼저 커밋한 뒤 걸고 `git checkout HEAD --` 로 되돌린다. 되돌린 뒤 `git diff HEAD` 가 빈지 확인한다.
- AC6: 스위트는 worktree 에서 머지 전 대조로 한 번 돌린다. worktree 전용 기존 실패(`TestCrossResolverAdvisory`)는 새 실패로 세지 않는다.
- 머지 뒤 사용자에게 안내한다: `claude plugin uninstall plugin-audit`, 그리고 `.claude/plugin-audit/` 폴더를 지워도 된다는 것.

## 구현자에게 남기는 것

- 3절 각 자리의 정확한 고침 꼴(지울지, 남은 대상으로 옮길지). 원칙은 「확인이 지키던 동작이 남은 대상에도 있으면 옮기고, plugin-audit 만의 동작이면 지운다」 이다.
- `docs/removed-tests.md` 줄의 묶음 단위(파일마다 한 줄이 기본).
- 커밋 나누기. 다만 지우는 커밋은 표 승인 뒤에 만든다.
