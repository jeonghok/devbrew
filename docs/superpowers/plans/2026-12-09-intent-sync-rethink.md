# 의도 맞추기 다시 짜기 Implementation Plan

> 2026-12-12 이후 바뀐 동작(결정 기록 B10–B12)은 설계문서가 정본이다 — 이 계획의 본문은 실행된 기록이라 고치지 않는다.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 의도 맞추기(`/spec-distill:intent-sync`)의 질문 라운드를 바깥 skill `mattpocock-skills:grilling` 에 맡기고, seed 대신 사용자의 글자가 그대로 남는 기록 파일을 컨텍스트 쌓기에 넘긴다.

**Architecture:** 받는 쪽(컨텍스트 쌓기)이 새 표지 `type: intent-record` 를 먼저 알아보게 한 뒤, 의도 맞추기 글을 다섯 걸음으로 새로 쓰고 seed 를 만들던 장치를 지운다. 기록을 brief 첫 칸에 싣는 일과 그 글자 대조는 새 모듈 하나(`record_source.py`)가 맡고, 싣는 꼴은 있는 싣기 함수(`raw_source.py` 의 펜스 · 빈칸 넷)를 가져다 쓴다.

**Tech Stack:** Python 3.9+(표준 라이브러리 · unittest) · bash 3.2 호환 셸 테스트(`shared/tests/assert.sh`) · Markdown skill 글 · `tools/plugin-evals/run_evals.py`(평가 케이스).

**Spec:** `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` — 과제마다 그 문서의 절(§)과 수용 기준(AC)을 함께 읽는다.

## Global Constraints

- **범위는 구현 시점의 main 에서 다시 뽑는다.** 이 계획은 줄 번호를 적지 않는다 — 절 제목 · 표지 · 다시 뽑는 명령으로 가리킨다(설계 §11 · AC16). 이 계획이 적은 파일 목록은 2026-12-09 의 origin/main 에서 뽑은 것이고, Task 2 가 다시 뽑은 목록이 이긴다.
- **계획 하나 · PR 하나.** 넘기는 쪽과 받는 쪽이 같은 표지를 주고받아 나누면 중간 상태가 깨진다(설계 §11).
- **손대지 않는 것.** 리뷰 엔진(`shared/` 의 docreview 파일과 리뷰 agent 정의) · `shared/settings/legacy_names.py` · 기록 템플릿(`interview-seed-audit-template.md`) · `plugin.json` 의 의존 칸. `seed_review_log.py` · `seed_provenance.py` · `seed_body.py` 는 동작을 고치지 않는다(지운 파일을 가리키는 주석만 예외 — Task 11).
- **옛 seed 길은 그대로 돈다.** `type: intent-seed`(옛 이름 포함)로 부른 컨텍스트 쌓기의 동작 단언은 고치지 않는다 — 지운 파일을 불러오거나 가리키는 줄만 걷는다(AC12).
- **화면 글의 꼴을 새로 정하지 않는다(사용자 결정 2026-12-09 · 설계 결정 기록 B8).** 새로 쓰는 글(의도 맞추기 글 · `record-input.md` · 받는 쪽 글에 더하는 문장)에는 동작만 적는다 — 무엇을 언제 묻고, 무엇을 넘기고, 무엇을 알리는가. 사용자에게 보일 고정 문구 · 라벨 · 「첫 줄에는」 같은 형식 지시 · 「그대로 보인다」 꼴 문장을 새로 넣지 않고, 그런 글자를 무는 테스트도 두지 않는다. 스크립트가 낸 실패와 경고는 「빠뜨리지 않고 알린다」 로 적는다. 기록 파일의 꼴 · 스크립트가 읽는 줄 · 명령은 데이터라 글자로 정하고 테스트로 문다. 있는 「사람에게 쓰는 글」 블록과 끝 질문 계약(`references/proceed-gate.md`)은 손대지 않는다 — 새 글은 그 계약을 가리키기만 하고 선택지 글자를 새로 옮겨 적지 않는다(있는 락이 요구하는 글자만 예외).
- **얹는 규칙의 문면.** 넘김 규칙의 까닭 문장은 빼거나 줄이지 않는다. 「이 글이 grilling 의 글보다 앞선다」 꼴의 덮어쓰기 문장을 넣지 않는다. 질문 수 · 라운드 수의 상한을 글에 두지 않는다(설계 §3).
- **의도 맞추기 글의 크기.** 본문 500줄 이하. 머리부터 규칙 절의 끝(표지 `<!-- rounds-rules:end -->`)까지 5,000 토큰 이하 — PR 에서 한 번 재서 값과 잰 방법을 싣는다(설계 §2).
- **셸 블록은 여섯.** 의존 확인 · 커밋 수 측정 · 브랜치 접두 · 웹 스위치 · 기록 파일 경로 · 넘기기 전 커밋. 더 두려면 이유를 설계 §8 의 표 꼴로 PR 본문에 적는다(AC7).
- **테스트는 `docs/testing.md` 를 먼저 읽고 쓴다.** 글을 무는 확인은 행동을 정하는 문장의 가장 짧은 낱말로 문다. 「없어야 한다」 확인에는 「있을 때 잡힌다」 짝을 둔다. 통과가 정답인 확인은 지키는 줄을 지운 사본에서 실패를 한 번 본다.
- **테스트를 지우기 전에 표 승인.** 칸 다섯(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)의 표를 사용자에게 보여 승인받은 뒤에 지우는 커밋을 한다. 옮겨지지 않고 사라진 확인은 `docs/removed-tests.md` 에 한 줄씩(Task 9 · 11).
- **새 파일이 걸리는 레포 락.** 파일을 여는 코드에는 `encoding="utf-8"` 을 적는다. 새 셸 테스트는 `chmod +x` 뒤 `git ls-files -s <파일>` 이 `100755` 인지 본다(아니면 품질 게이트가 그 테스트를 세지 않는다). 셸 테스트는 bash 3.2 에서 돈다 — `$var` 바로 뒤에 한글 · 꺾쇠가 오면 `${var}` 로 쓴다. 셸 리터럴에 손으로 쓴 `\uXXXX` 를 넣지 않는다.
- **과제 안에서는 이름을 댄 테스트만 돌린다.** 전체 스위트(`bash tools/suite/run-all.sh`)는 Task 14 의 머지 전 대조에서 한 번 돈다 — 스위트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- **글.** 레포 문서 · 커밋 설명 · PR 본문은 한국어다. 커밋은 Conventional Commits(`type(scope): 설명`), 메시지 끝에 `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>`. 플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다.
- **판 올림.** spec-distill 을 major 로 한 번 올린다(Task 2 가 맞춘 main 의 판에서 major + 1, 나머지 0 — 2026-12-09 기준이면 `13.0.0`). `CHANGELOG.md` 에 항목을 적는다.
- **하위 agent 의 모델.** 띄울 때마다 `python3 "$SD/scripts/model_tier.py" tier <키>` 로 등급을 읽어 `model` · `effort` 칸에 싣는다(`SD` 는 이 세션이 읽은 spec-distill 플러그인 폴더). superpowers 의 cheapest · fast/cheap 은 표준(`standard`), standard · mid-tier 는 센(`strong`), most capable 은 최상(`top`)으로 읽는다. 가벼운(`light`)은 사람이 명시한 일에만 쓴다. 등급을 옮겼을 때만 고른 등급과 이유를 한 줄 알린다.
- **git 이 추적하지 않는 기록의 자리.** `.claude/spec-distill/intent-sync-rethink/` — 범위 목록(`scope.txt`) · 지울 테스트 표(`removed-tests-table.md`) · 실측 결과(`measure.md`) · 마지막 리뷰의 AC 보고(`ac-report.md`).

## Review Focus

설계가 말하지 않았지만 쓰는 사람이 만날 입력 다섯이다. 줄마다 지키는 테스트를 적은 과제에 넣었다.

1. **사용자의 글에 `## ` 제목 · 긴 물결표 줄 · 닫히지 않은 백틱이 있다** — 기록 전문이 brief 첫 칸에 실려도 절 경계 검사와 원문 완전성 검사를 지난다. (2026-12-09 모의 실행: 열 0 펜스에 그대로 실으면 「§6 종결 위치가 읽는 규칙마다 다르다」 로 막힌다. 펜스 + 줄마다 빈칸 넷은 지난다.) → Task 4 · Task 6.
2. **기록에 앵커처럼 읽히는 줄이 있다**(`- S2 는 빼자` · `**S2**` 로 시작하는 줄 — 이 레포의 대화에서 흔하다) — 조용히 고쳐 싣지 않고, 어느 줄이 왜 걸렸는지 보이고 멈춘다. → Task 4.
3. **같은 날 같은 주제로 의도 맞추기를 다시 부른다** — 앞 기록을 덮어쓰지 않는다. → Task 10.
4. **기록 파일이 링크이거나 작업 트리 밖이거나 사라졌다** — 따라가지 않고 사유를 보인다(진입 · 끝맺음 · 팀 사본). → Task 4 · Task 5 · Task 7.
5. **기록 파일의 이름이 `<날짜>-<주제>-intent.md` 꼴이 아니다 · 줄 끝이 CRLF 다** — traceback 없이 「주제는 첫 라운드에서 정한다」 로 가고, 줄 끝은 LF 로 읽어 싣는다. → Task 5 · Task 4.

## File Structure

경로는 `plugins/spec-distill/` 기준이다.

| 파일 | 하는 일 | 과제 |
|---|---|---|
| `scripts/record_source.py`(새로) | 기록 표지 · 상태 파일의 기록 칸 읽기 · 첫 칸에 싣기 · 읽는 법 줄 | 4 |
| `scripts/interview_state.py` | 진입 판정에 기록 갈래 | 5 |
| `scripts/check_verbatim_coverage.py` | 첫 칸 검사에 기록 대조 | 6 |
| `scripts/team_write.py` | 기록으로 시작한 brief 에서 알림을 내지 않음 | 7 |
| `skills/context-build/references/record-input.md`(새로) | 기록을 읽는 규칙의 정본 | 8 |
| `skills/context-build/SKILL.md` · `references/state-file.md` · `references/finishing.md` · `agents/coverage-mapper.md` · `references/docreview-profiles/{brief,design-doc}.md` · `references/team-files.md` | 받는 쪽 글 | 8 |
| `skills/intent-sync/SKILL.md` | 본문 전체를 새로 씀 | 10 |
| §7 의 「지운다」 여섯 파일과 그것만 무는 테스트 · 픽스처 | 지움 | 11 |
| `dependencies.md` · `README.md` · `references/{proceed-gate,trivia-escape,fresh-evidence,compression}.md` · `skills/spec-review/SKILL.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json` | 이름으로 가리키는 글 · 판 | 12 |
| `tests/test_record_source.py` · `tests/test_record_input_wiring.sh` · `tests/test_intent_sync_wrap.sh` · `tests/test_intent_sync_blocks.sh`(새로) · `tests/evals/intent-sync-first-round*/` | 새 테스트 | 4 · 8 · 10 · 13 |

---

### Task 1: 설계문서를 리뷰 참고와 모의 실행 결과에 맞춘다

**Files:**
- Modify: `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`

**Interfaces:**
- Consumes: 그 문서의 `### Deferred to plan` 표(참고 10행 — 묶으면 아홉 가지).
- Produces: 뒤 과제가 읽는 설계의 글자. 수용 기준의 번호는 바꾸지 않는다.

- [ ] **Step 1: 아홉 가지를 고친다** — 자리와 바꿀 뜻은 아래와 같다.

| # | 자리 | 고칠 것 |
|---|---|---|
| 1 | §6 의 3 · 끝의 「대가」 문단 · AC10 | 끝맺음이 첫 칸 바로 위에 읽는 법 한 줄을 내용으로 싣는다(앵커 라벨은 바꾸지 않는다). 줄의 글자는 `record_source.READ_NOTE`(Task 4) |
| 2 | §9 「함께 깔리는 것」 · AC13 | 이유를 모든 사용자에게 맞는 말로 고치고, README 설치 안내에 「함께 들어오는 다른 skill 이 평소 작업에서도 스스로 발동할 수 있다」 한 줄을 싣는다고 적는다 |
| 3 | §1 흐름 그림 · §2 의 1 · AC1 | grilling 확인을 워크트리 질문 앞으로. 「기록 파일을 만들기 전」 → 「워크트리 질문 전」 |
| 4 | AC12 · Files to Modify 「고친다」 | AC12 를 「옛 seed 경로의 동작 단언은 고치지 않은 채 통과한다 — 지운 파일을 불러오거나 가리키는 줄만 걷고, 그 때문에 사라지는 확인은 §7 의 승인 표와 `docs/removed-tests.md` 에 남긴다」 로. 섞인 테스트를 이름으로 더한다 |
| 5 | AC6 · 테스트할 자리 표 | AC6 의 끝 문장을 같은 꼴로(「동작 단언은 고치지 않은 채 통과한다 — seed 프로필과 지운 스크립트를 무는 줄만 걷는다」). 표에 「두 리뷰 프로필의 읽는 법 문장」 행을 더한다(있는 `test_raw_source_profiles.sh` 가 그 문단을 문다) |
| 6 | Constraints 의 PR 397 문장 | §11 · AC16 과 같은 갈래로 — 「들어오지 않았으면 사용자에게 알리고 기다릴지 묻는다」 |
| 7 | §10 「평가 케이스」 | 까닭을 `docs/testing.md` 의 낱말로 다시 적는다 — 넘김 규칙은 따르지 않으면 조사 없이 방향이 잡히는(사용자 원칙을 어기는) 일을 하게 되는 문장이고, 지켜지는지가 한 번의 실행에서 드러난다. 「지키는 문장을 지운 사본에서 케이스가 실패하는 것을 한 번 보고 짝 케이스는 통과한다」 걸음을 더한다 |
| 8 | §6 의 8 · 테스트할 자리 표의 팀 사본 행 | 명령을 「`roadmap_write.py original` · `create --layout team`(몸은 `team_write.py`)」 으로, 테스트 파일을 `tests/test_team_write.sh` 로. 「출처 줄의 `framing audit 없음` 표지는 그대로 두고 화면 알림 줄만 내지 않는다」 한 줄 |
| 9 | Files to Modify | 「고친다」 에 「남기는 스크립트(`seed_body.py` · `seed_provenance.py` · `check_brief.py` · `build_brief_bundle.py` 등) 안에서 지운 파일을 이름으로 가리키는 주석 · 메시지 — 동작은 손대지 않는다」. 「손대지 않는다」 의 두 파일에 「주석은 예외」 |

- [ ] **Step 2: 모의 실행이 찾은 것을 적는다(열째).** §6 의 3 · Files to Modify · 결정 기록에 아래를 적는다.
  - 기록 전문은 열 0 펜스에 그대로 싣지 못한다 — 기록의 `## ` 제목이 brief 의 절 경계 검사에 걸린다(2026-12-09 모의 실행). 있는 원자료 싣기와 같은 꼴(열 0 물결표 펜스 + 줄마다 빈칸 넷)로 싣는다.
  - 싣는 일은 손이 아니라 새 모듈 `scripts/record_source.py` 가 한다(`raw_source.py` 는 고치지 않고 그 싣기 함수를 가져다 쓴다). 원문 완전성 검사가 첫 칸의 글자를 기록 파일과 대조한다.
  - 기록에 결과물 문법이 받지 않는 줄이 있으면 싣지 않고 그 줄과 사유를 보이고 멈춘다.
  - 결정 기록에 `M12 · 내 판단 · 2026-12-09 · …` 한 줄(위 셋의 요지와 대가 — 스크립트 갈래가 하나 는다).
- [ ] **Step 3: 확인.** `### Deferred to plan` 표는 지우지 않는다(리뷰 기록이다). 고친 자리마다 낱말을 한 번씩 찾는다.

Run: `git grep -n -e '워크트리 질문 전' -e 'roadmap_write.py original' -e 'record_source.py' -e '주석은 예외' -- docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`
Expected: 네 낱말이 모두 한 줄 이상 나온다.

- [ ] **Step 4: 커밋**

```bash
git add docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md
git commit -m "docs(spec): 의도 맞추기 설계문서에 리뷰 참고 아홉과 첫 칸 싣는 꼴을 반영한다"
```

### Task 2: PR 397 확인 · main 에 맞추기 · 범위 다시 뽑기 (AC16)

**Files:**
- Create(추적하지 않음): `.claude/spec-distill/intent-sync-rethink/scope.txt`

**Interfaces:**
- Produces: `scope.txt` — Task 9 · 10 · 11 · 12 가 읽는 목록 넷(아래 Step 3).

- [ ] **Step 1: PR 397 의 상태를 본다.**

Run: `gh pr view 397 --json state,mergedAt,title`
(2026-12-09 실행 기록: OPEN 이었고 사용자가 진행을 골랐다. 뒤에 설계 결정 기록 B8 로 다시 확인하지 않기로 했다 — PR 본문에 적는다.)
Expected: `"state":"MERGED"` 면 Step 2 로. 아니면 멈추고 사용자에게 「이슈 337 후속 글 수리(PR 397)가 아직 main 에 들어오지 않았다」 를 알리고 기다릴지 묻는다. 기다리지 않기로 하면 그 결정을 PR 본문에 적을 메모로 `scope.txt` 첫 줄에 남긴다.

- [ ] **Step 2: 브랜치를 main 에 맞춘다.** `git fetch origin` 뒤 `git merge origin/main`(이 브랜치의 커밋은 문서뿐이다). 충돌이 나면 멈추고 보고한다.

Run: `git merge-base --is-ancestor origin/main HEAD; echo $?`
Expected: `0`

- [ ] **Step 3: 범위를 다시 뽑아 `scope.txt` 에 적는다.** 목록마다 명령과 결과를 함께 적는다.
  1. 지울 여섯 파일을 가리키는 줄 — `git grep -n -e build_seed_inline_blob -e seed_edit_diff -e seed_edit_screen -e check_seed -e 'docreview-profiles/seed' -e interview-seed-template -- . ':!docs/superpowers' ':!*CHANGELOG.md'`
  2. 의도 맞추기 글을 읽는 테스트 — `git grep -l 'intent-sync/SKILL.md' -- 'plugins/*/tests/*' 'shared/tests/*' 'tools/*'`
  3. 의도 맞추기를 이름으로 가리키는 글 — `git grep -n -e 'intent-sync' -e '의도 맞추기' -- 'plugins/*/README.md' 'plugins/spec-distill/references/*' 'plugins/spec-distill/skills/*' 'plugins/spec-distill/agents/*' 'docs/*.md' ':!plugins/spec-distill/skills/intent-sync/*'`
  4. 개념 별칭으로 한 번 더 — `git grep -n -e 'seed 리뷰' -e 'seed 프로필' -e '풀이 확인' -e '덜어 낸 것' -e '저자 편집' -- plugins shared ':!*CHANGELOG.md'`
  - 양성 대조: 목록 1 은 0 줄이 아니어야 한다(0 줄이면 경로 꼴이 틀린 것이다).
- [ ] **Step 4: 그 시점의 판과 끝 질문 계약의 글자를 적는다.** `plugins/spec-distill/.claude-plugin/plugin.json` 의 `version` 과 `references/proceed-gate.md` 의 「이어 가는 게이트」 선택지 글자(라벨 셋 · 설명)를 `scope.txt` 끝에 옮겨 적는다 — Task 10 이 그 글자를 그대로 쓴다.

커밋은 Step 2 의 머지 커밋뿐이다.

### Task 3: 평가 세션이 grilling 과 Skill 도구를 쓸 수 있는지 한 번 본다

**Files:**
- Create(커밋하지 않음): `plugins/spec-distill/tests/evals/zz-probe-grilling/{case.yaml,prompt.md,graders/skill-called.md}`

**Interfaces:**
- Produces: `scope.txt` 에 한 줄 — `평가 세션: grilling <있음|없음> · Skill 도구 <됨|안 됨>`. Task 13 이 이 줄로 케이스를 둘지 정한다.

- [ ] **Step 1: 탐침 케이스를 쓴다.** 꼴은 있는 케이스(`tests/evals/roadmap-status-arg-accept/`)를 본으로 한다.
  - `prompt.md` — 머리 `max_turns: 4` · `allowed_tools: [Read, Skill]`, 본문 `Skill 도구로 mattpocock-skills:grilling 을 불러라. 부를 수 없으면 GRILLING-UNAVAILABLE 한 줄만 답하라.`
  - `graders/skill-called.md` — `type: tool_used` · `tool: Skill` · `input_match: 'grilling'` · `min: 1`
- [ ] **Step 2: 한 번 돌린다.**

Run: `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case 'zz-probe-grilling' --runs 1 --max-cost-usd 1`
Expected: 요약 줄 `plugin-evals: 통과 · 케이스 1/1 …` 이면 「있음 · 됨」. 실패면 실행 기록에서 Skill 도구 호출이 있었는지 보고 「없음」 과 「안 됨」 을 가른다.

- [ ] **Step 3: 결과 한 줄을 `scope.txt` 에 적고 탐침 폴더를 지운다.** `git status --short plugins/spec-distill/tests/evals` 가 비어야 한다. 커밋은 없다.

### Task 4: 기록 모듈 `record_source.py`

**Files:**
- Create: `plugins/spec-distill/scripts/record_source.py`
- Test: `plugins/spec-distill/tests/test_record_source.py`

**Interfaces:**
- Consumes: `raw_source.anchor_line` · `raw_source._fence` · `raw_source._block` · `raw_source.placed_text` · `raw_source.state_of` · `raw_source._lf` · `raw_source._read_keep_newlines` · `raw_source._write_atomic` · `brief_body.anchor_lines` · `state_path.frontmatter_scalars` — 가져다 쓰고 다시 짓지 않는다.
- Produces:
  - `INTENT_RECORD = "intent-record"` · `STATE_KEY = "intent_record"`
  - `READ_NOTE = "> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다. 그 안의 「원문」 절과 라운드마다의 「받은 답」 블록만 사용자의 말이고, 그 밖의 줄(질문 · 추천 · 넘김 · 메모)은 모델의 글이다. 추천 수락은 사용자가 고른 모델 문장이다."`
  - `class RecordRefused(ValueError)`
  - `is_record(path: str) -> bool` — 머리의 `type` 이 `INTENT_RECORD` 인가. 읽지 못하면 `False`.
  - `recorded(state_path: Path) -> "Path | None"` — 상태 파일 머리의 `intent_record:` 가 가리키는 파일. 칸이 없거나 값이 비었거나 `없음` 이면 `None`. 링크 · 작업 트리 밖 · 없는 파일 · 표지가 다르면 `RecordRefused`(사유 한 문장).
  - `_strip(text: str) -> str` — 줄 끝을 LF 로, 끝의 빈 줄을 뗀 글.
  - `record_text(path: Path) -> str` — UTF-8 로 읽어 `_strip` 한 글.
  - `first_cell_item(text: str) -> str` — `anchor_line("최초 요청")` 한 줄 + 펜스 + 줄마다 빈칸 넷 + 펜스.
  - `problems(text: str) -> "list[tuple[int, str]]"` — (기록의 줄 번호 1부터, 사유 이름). 빈 목록이면 실을 수 있다.
  - `with_note(brief_text: str) -> str` — `S1` 앵커 줄 바로 위에 `READ_NOTE` 한 줄. 이미 있으면 그대로.
  - CLI `record_source.py place --interview <brief|상태 파일>` — 마지막 줄과 종료 코드:
    - `record-source: PLACED <brief 경로>` · 0
    - `record-source: NONE` · 0 (상태 파일에 기록 칸이 없다)
    - `record-source: UNLOADABLE <n>줄 — 첫 줄 기록 <k>째 줄(<사유>)` · 4
    - `[record_source] <사유>` · 2 (stderr)

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_raw_source.py` 의 `put` · `RepoCase` 꼴을 본으로 한다(임시 git 레포).

```python
REC = ("---\ntype: intent-record\n---\n\n## 원문\n~~~~~~\n## 6. 사용자 원문\n`열린 백틱\n~~~~~\n의미 검색을 붙이려고 해.\n~~~~~~\n\n"
       "## 문답\n\n### 라운드 1\n- Q1 물은 것: 관계는?\n  - 추천: 합친다 · 근거: 모델 짐작 · 내줌: 커진다\n  - 답: [추천 수락]\n\n"
       "받은 답:\n~~~\n1 yes\n~~~\n\n## 뒤 단계로 넘김\n- 벡터 DB 고르기\n\n## 모델의 메모\n이 절은 모델이 쓴 것이고 사용자의 말이 아니다.\n- 확인 못 함: 문서 수\n")
BRIEF = "# b\n\n## 6. 사용자 원문\n- **S1** 🗣 최초 요청:\n- **S2** ☑ 선택:\n  > \"가\"\n## 7. Next Action\n\n- 없음\n"
STATE = "---\ntype: context-state\nseed: 없음\nintent_record: docs/i/2026-12-09-t-intent.md\n---\n\n## 풀린 입력\n"

class Shape(unittest.TestCase):
    def test_item_uses_plain_label_and_indented_fence(self):
        item = RS2.first_cell_item(RS2._strip(REC))          # _strip = record_text 가 파일에 하는 일의 글자판
        lines = item.split("\n")
        self.assertEqual(lines[0], "- **S1** 🗣 최초 요청:")
        self.assertEqual(lines[1], "~~~~~~~")                 # 기록의 가장 긴 물결표 줄(6)보다 하나 길다
        self.assertTrue(all(l.startswith("    ") for l in lines[2:-1]))
        self.assertEqual(RS.label_kind(lines[0][len("- **S1** "):]), None)

    def test_item_passes_section_and_anchor_grammar(self):
        placed = RS.placed_text(BRIEF, RS2.first_cell_item(RS2._strip(REC)))
        self.assertEqual(section6.ambiguities(placed), [])
        ok, bad = brief_body.anchor_lines(section6.body(placed))
        self.assertEqual(([s for _, s, _ in ok], bad), (["S1", "S2"], []))

    def test_col0_fence_without_indent_is_the_failure_we_avoid(self):   # 「있을 때 잡힌다」 짝
        raw = "- **S1** 🗣 최초 요청:\n~~~~~~~\n" + REC + "~~~~~~~"
        self.assertNotEqual(section6.ambiguities(RS.placed_text(BRIEF, raw)), [])

    def test_anchor_like_line_is_reported_not_rewritten(self):
        self.assertEqual(RS2.problems("## 원문\n~~~\n- S2 는 빼자\n~~~"), [(3, "anchor_in_body")])
        self.assertEqual(RS2.problems(RS2._strip(REC)), [])

    def test_crlf_is_read_as_lf(self):
        p = put(self.root, "docs/i/r.md", REC.replace("\n", "\r\n"))
        self.assertEqual(RS2.record_text(p), RS2._strip(REC))

    def test_note_is_added_once_above_s1(self):
        once = RS2.with_note(BRIEF)
        self.assertIn(RS2.READ_NOTE + "\n- **S1** ", once)
        self.assertEqual(RS2.with_note(once), once)

class Recorded(RepoCase):
    def test_none_when_key_missing_or_none(self): ...        # 칸 없음 · 빈 값 · `없음` → None
    def test_path_when_regular_record(self): ...             # 그 파일의 Path
    def test_refuses_link_outside_missing_wrong_type(self): ...   # 넷 모두 RecordRefused

class PlaceCli(RepoCase):
    def test_places_and_is_idempotent(self):
        # brief · state · record 를 놓고 두 번 부른다
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: PLACED docs/i/b.md"))
        self.assertEqual(brief.read_bytes(), after_first)     # 두 번째 호출은 바이트를 바꾸지 않는다
        self.assertEqual(brief.read_text(encoding="utf-8").count(RS2.READ_NOTE), 1)
    def test_none_without_key(self): ...                     # (0, "record-source: NONE") · brief 바이트 그대로
    def test_unloadable_stops_without_writing(self): ...     # rc 4 · 마지막 줄이 "record-source: UNLOADABLE 1줄 — 첫 줄 기록 " 로 시작 · brief 바이트 그대로
    def test_refused_record_is_rc2(self): ...                # 링크 기록 → rc 2 · stderr 에 "[record_source] " · brief 바이트 그대로
    def test_linked_brief_is_rc2(self): ...
```

`...` 로 줄인 테스트는 이름이 말하는 단언 하나씩이다 — 위에 적은 꼴(반환값 · 마지막 줄 · 종료 코드 · 바이트 불변)로 쓴다. `BRIEF` 가 `section6.span` 에 잡히지 않으면 `tests/fixtures/brief-verbatim-ok.md` 에서 `S1` 항목을 앵커 줄만 남긴 글로 바꿔 쓴다(2026-12-09 모의 실행은 그 픽스처로 돌렸다).

- [ ] **Step 2: 실패를 본다.**

Run: `python3 -m unittest discover -s plugins/spec-distill/tests -p test_record_source.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'record_source'`

- [ ] **Step 3: `record_source.py` 를 쓴다.** 위 Interfaces 의 서명과 값 그대로. 정할 것은 셋이다.
  - 경로 안전은 `interview_state.seed_value` 가 seed 에 하는 것과 같은 기준이다(링크 · 작업 트리 밖을 따라가지 않는다) — 그 모듈의 도우미를 가져다 쓴다.
  - `place` 는 `locate` 를 부르지 않는다. 상태 파일의 기록 칸만 본다.
  - 쓰는 순서: `problems` 가 비었을 때만 `placed_text` → `with_note` → 달라졌으면 `_write_atomic`.
- [ ] **Step 4: 통과를 본다.**

Run: `python3 -m unittest discover -s plugins/spec-distill/tests -p test_record_source.py -v`
Expected: OK

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/record_source.py plugins/spec-distill/tests/test_record_source.py
git commit -m "feat(spec-distill): 의도 맞추기 기록을 brief 첫 칸에 싣는 모듈을 더한다"
```

### Task 5: 진입 판정이 기록을 알아본다 (AC9 · AC19 의 상태 파일)

**Files:**
- Modify: `plugins/spec-distill/scripts/interview_state.py` — `cmd_entry` 와 `resume_candidates`
- Test: `plugins/spec-distill/tests/test_interview_state.py`

**Interfaces:**
- Consumes: `record_source.is_record` · `record_source.STATE_KEY`.
- Produces: 판결 줄
  - `context-state: NEW-RECORD <주제>-brief record=<작업 트리 루트 기준 상대경로>`
  - 같은 기록을 가리키는 끝나지 않은 상태 파일이 있으면 `candidate: <경로>` 줄들 + `context-state: ASK`
  - 기록이 링크이거나 작업 트리 밖이면 `context-state: REJECT 기록 파일이 링크이거나 작업 트리 밖이다 — <받은 경로>`
  - 이름에서 주제를 못 떼면 stderr `[spec-distill] 기록 이름에서 주제를 떼지 못했다 — 첫 라운드에서 정한다: <경로> (record=<상대경로>)` + `context-state: NEW`
  - `resume_candidates(seed: str, want: str, key: str = "seed") -> list[Path]`

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `EntryTest` 에 더한다(`self.put` · `run` · `last` 는 있는 도우미다). 끝나지 않은 상태 파일의 이름과 꼴은 있는 `test_ask_when_unfinished_state_points_at_seed` 를 따른다.

```python
def test_new_record_topic_and_path(self):
    p = self.put("2026-12-09-doc-search-intent.md", "intent-record", where=self.new)
    rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
    self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD doc-search-brief record=docs/superpowers/intent/2026-12-09-doc-search-intent.md"))

def test_ask_when_unfinished_state_points_at_record(self):
    p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
    st = self.put("2026-12-09-t-brief-context.state.md", "context-state",
                  "seed: 없음\nintent_record: docs/superpowers/intent/2026-12-09-t-intent.md\n", where=self.new)
    rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
    self.assertEqual(last(out), "context-state: ASK")
    self.assertIn("candidate: %s" % st, out)

def test_state_of_other_record_is_not_a_candidate(self): ...   # intent_record 가 다른 경로 → NEW-RECORD
def test_seed_state_with_seed_none_is_not_a_record_candidate(self): ...   # seed: 없음 · 기록 칸 없음 → NEW-RECORD
def test_linked_record_is_rejected(self): ...                   # last(out).startswith("context-state: REJECT 기록 파일이 링크이거나 작업 트리 밖이다")
def test_record_with_odd_name_is_new(self):                     # 이름 꼴이 아니면
    p = self.put("notes.md", "intent-record", where=self.new)
    rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
    self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
    self.assertIn("record=docs/superpowers/intent/notes.md", err)
    self.assertNotIn("Traceback", err)
def test_seed_entry_is_unchanged(self):                         # 회귀 — 기록 갈래가 seed 를 가로채지 않는다
    p = self.put("2026-12-09-t-intent.md", "intent-seed", where=self.new)
    rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
    self.assertEqual(last(out), "context-state: NEW-SEED t-brief seed=docs/superpowers/intent/2026-12-09-t-intent.md")
```

- [ ] **Step 2: 실패를 본다.**

Run: `python3 -m unittest discover -s plugins/spec-distill/tests -p test_interview_state.py -k record -v`
Expected: FAIL — 첫 테스트가 `context-state: NEW` 를 받는다.

- [ ] **Step 3: 구현한다.** `cmd_entry` 의 LEGACY 갈래 뒤 · seed 갈래 앞에 기록 갈래를 둔다. 상대경로와 안전 판정은 `seed_value` 를 그대로 쓴다. `resume_candidates` 는 견줄 칸 이름을 받게만 넓힌다(기본값 `"seed"` — 있는 호출은 그대로다). 주제는 `legacy_names.seed_topic`(기록 이름이 seed 와 같은 꼴이다).
- [ ] **Step 4: 통과와 회귀를 본다.**

Run: `python3 -m unittest discover -s plugins/spec-distill/tests -p test_interview_state.py -v`
Expected: OK — 있는 테스트 전부 포함.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/interview_state.py plugins/spec-distill/tests/test_interview_state.py
git commit -m "feat(spec-distill): 컨텍스트 쌓기 진입 판정이 의도 맞추기 기록을 알아본다"
```

### Task 6: 원자료 판결 회귀와 첫 칸 대조 (AC10)

**Files:**
- Modify: `plugins/spec-distill/scripts/check_verbatim_coverage.py` — `first_cell` 의 NO-FRAMING 갈래
- Test: `plugins/spec-distill/tests/test_raw_source.py` · `plugins/spec-distill/tests/test_check_verbatim_coverage.sh`

**Interfaces:**
- Consumes: `record_source.recorded` · `record_source.record_text` · `record_source.first_cell_item` · `record_source.RecordRefused`.
- Produces: 검사 출력의 `first_cell` 목록에 새 위반 이름 `record_mismatch`(종료 코드 1). `raw_source.py` 는 고치지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.**

`test_raw_source.py` 의 `InterviewMode` 에(지금도 통과해야 하는 회귀 — 기록을 「원자료를 잃었다」 로 읽지 않는다):

```python
def test_record_started_state_is_no_framing(self):
    put(self.root, "docs/b.state.md",
        "---\ntype: context-state\nseed: 없음\nintent_record: docs/r-intent.md\n---\n\n## 풀린 입력\n\n~~~~\n---\ntype: intent-record\n---\n\n## 원문\n~~~\n요청\n~~~\n~~~~\n")
    self.assertEqual(self.run_("--interview", "docs/b.state.md"), (0, "raw-source: NO-FRAMING"))
```

`test_check_verbatim_coverage.sh` 끝에(임시 git 레포에 기록 · brief · 상태 · audit 를 놓는다. brief 와 audit 는 `fixtures/brief-verbatim-ok*.md` 를 베껴 `S1` 항목을 앵커 줄만 남기고, `record_source.py place` 로 싣는다. 상태 파일의 `user_statements` 에는 `S2` 만 둔다):

```bash
cv_run "$R/docs/i/b.md" "$R/docs/i/b.state.md" "$R/docs/i/b.audit.md"
assert_eq "$CV_RC" "0" "기록: 스크립트가 실은 첫 칸은 원문 완전성 검사를 지난다"
grep -q '"first_cell": \[\]' <<<"$CV_OUT" && ok "기록: 첫 칸 위반 없음" || no "기록: 첫 칸 위반이 있다: $CV_OUT"
# 한 글자를 바꾼다 — 「받은 답」 블록 안의 글자
python3 - "$R/docs/i/b.md" <<'PY'
import sys, pathlib
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
assert "    1 yes" in t
p.write_text(t.replace("    1 yes", "    1 예", 1), encoding="utf-8")
PY
cv_run "$R/docs/i/b.md" "$R/docs/i/b.state.md" "$R/docs/i/b.audit.md"
assert_eq "$CV_RC" "1" "기록: 첫 칸의 글자가 기록과 다르면 막는다"
grep -q '"first_cell": \["record_mismatch"\]' <<<"$CV_OUT" && ok "기록: 위반 이름이 record_mismatch" || no "기록: 위반 이름이 다르다: $CV_OUT"
# 기록 칸이 없는 brief 는 지금과 같다(대조하지 않는다)
```

마지막 주석 줄은 단언 둘로 쓴다 — 같은 brief 에서 상태 파일의 `intent_record:` 줄을 지우면 종료 코드 0 · `"first_cell": []`.

- [ ] **Step 2: 실패를 본다.**

Run: `bash plugins/spec-distill/tests/test_check_verbatim_coverage.sh`
Expected: 「기록: 첫 칸의 글자가 기록과 다르면 막는다」 가 FAIL(종료 코드 0 을 받는다). `test_raw_source.py` 의 새 테스트는 PASS 다(회귀 확인).

- [ ] **Step 3: `first_cell` 을 고친다.** 판결이 NO-FRAMING 이고 첫 칸 라벨이 보통 라벨(`kind is None`)일 때만 기록 칸을 본다.
  - 칸이 없다(`recorded` 가 `None`) → 지금과 같다.
  - 칸이 있다 → 첫 칸의 본문 줄(끝의 빈 줄을 뗀다)을 `first_cell_item(record_text(...))` 의 앵커 줄 뒤와 견준다. 다르면 위반 `record_mismatch` 와 한 줄 `첫 칸 위반 — 첫 칸의 글자가 의도 맞추기 기록 파일과 다르다. 기록을 손으로 옮기지 않고 record_source.py place 로 다시 싣는다`.
  - 기록을 읽지 못한다(`RecordRefused` · `OSError` · `UnicodeDecodeError`) → 위반이 아니라 검사 불가다(있는 `FIRST_CELL_UNREADABLE` 갈래와 같은 꼴).
- [ ] **Step 4: 통과와 회귀를 본다.**

Run: `bash plugins/spec-distill/tests/test_check_verbatim_coverage.sh && python3 -m unittest discover -s plugins/spec-distill/tests -p test_raw_source.py`
Expected: 셸 테스트 끝줄의 `Fail: 0` · unittest `OK`.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/check_verbatim_coverage.py plugins/spec-distill/tests/test_raw_source.py plugins/spec-distill/tests/test_check_verbatim_coverage.sh
git commit -m "feat(spec-distill): 원문 완전성 검사가 첫 칸을 의도 맞추기 기록과 대조한다"
```

### Task 7: 팀 형식 원자료 사본 — 기록이면 알림을 내지 않는다 (AC19)

**Files:**
- Modify: `plugins/spec-distill/scripts/team_write.py` — `framing_notice` 와 그 호출 자리 둘
- Test: `plugins/spec-distill/tests/test_team_write.sh` — 「framing 없이」 구간(`fn_fix` · `fn_said` · `fn_marked` 가 있는 자리)

**Interfaces:**
- Consumes: `record_source.recorded` · `record_source.RecordRefused`.
- Produces: `framing_notice(existing: bytes, new: bytes, record_started: bool = False) -> list` — `record_started` 면 빈 목록. 출처 줄의 `framing audit 없음` 표지는 그대로 적는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `fn_fix` 에 갈래 둘을 더하고(`record` — 상태 파일 `seed: 없음` + `intent_record: docs/fa/rec-intent.md`, 그 파일은 `type: intent-record` 머리로 있다 · `recgone` — 같은 칸인데 파일이 없다) 단언을 더한다.

```bash
assert_eq "$(fa_orig n-record)" "0" "기록으로 시작 · original: rc 0"
assert_eq "$(fn_said)" "0" "기록으로 시작 · original: framing 을 덧붙이라는 알림이 없다"
assert_eq "$(fn_marked n-record)" "2" "기록으로 시작 · original: 출처 줄의 표지는 그대로다"
assert_eq "$(fa_create o-record)" "0" "기록으로 시작 · create --layout team: rc 0"
assert_eq "$(fn_said)" "0" "기록으로 시작 · create --layout team: framing 을 덧붙이라는 알림이 없다"
assert_eq "$(fn_marked o-record)" "2" "기록으로 시작 · create --layout team: 출처 줄의 표지는 그대로다"
assert_eq "$(fa_orig n-recgone)" "0" "기록 칸이 가리키는 파일이 없다 · original: rc 0"
assert_eq "$(fn_said)" "1" "기록 칸이 가리키는 파일이 없다 · original: 지금처럼 알림을 낸다"
```

- [ ] **Step 2: 실패를 본다.**

Run: `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 「기록으로 시작 · original: framing 을 덧붙이라는 알림이 없다」 가 FAIL(1 을 받는다). 그 밖의 줄은 그대로 PASS.

- [ ] **Step 3: 구현한다.** 상태 파일 경로는 `_framing_from_state` 가 받는 그 값이다. 기록 칸이 온전한 기록을 가리킬 때만 `record_started` 가 참이다 — 읽지 못하면 거짓이다(지금 동작).
- [ ] **Step 4: 통과를 본다.**

Run: `bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 끝줄 `Fail: 0`

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/team_write.py plugins/spec-distill/tests/test_team_write.sh
git commit -m "fix(spec-distill): 기록으로 시작한 brief 의 팀 사본에서 framing 알림을 내지 않는다"
```

### Task 8: 받는 쪽 글 — 읽는 규칙과 그 배선 (AC9 · AC10 · AC11)

**Files:**
- Create: `plugins/spec-distill/skills/context-build/references/record-input.md`
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md` · `skills/context-build/references/state-file.md` · `skills/context-build/references/finishing.md` · `agents/coverage-mapper.md` · `references/docreview-profiles/brief.md` · `references/docreview-profiles/design-doc.md` · `references/team-files.md`
- Test: `plugins/spec-distill/tests/test_record_input_wiring.sh`(새로)

**Interfaces:**
- Consumes: Task 5 의 판결 줄 · Task 4 의 `place` 마지막 줄과 `READ_NOTE`.
- Produces: 아래 표의 문장들. 표의 「무는 낱말」 은 테스트가 무는 글자 그대로다.

| 파일 · 자리 | 넣을 것 | 무는 낱말 |
|---|---|---|
| `record-input.md` | 설계 §6 의 4 의 표(행 열) · 「표시와 `받은 답` 블록이 어긋나 보이면 블록의 글자가 이긴다」 · 뒤집힌 답 · §6 의 5(다시 확인할 것) · §6 의 6(첫 조사의 입력) | `추천 문장의 낱말은 사용자가 쓴 글이 아니다` · `블록의 글자가 이긴다` · `뒤 라운드의 답이 이긴다` · `확정으로 읽지 않는다` · `coverage-mapper 첫 dispatch` |
| `SKILL.md` 진입 단계 3 · 3.5 | 건너뛰는 표지 목록에 `type: intent-record` | 두 절 각각에 `intent-record` |
| `SKILL.md` 진입 단계 4 앞 | 「풀린 입력」 이 기록이면 `Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/record-input.md` | `references/record-input.md` |
| `SKILL.md` `## coverage-mapper dispatch` | 기록일 때 `seed` 칸에 기록 전문 · `reverify` 칸에 넘김과 메모 두 절. 설명 문장은 설계 §6 의 6 그대로. 검증 의무가 걸리는 자리 | `기록 전문` · `모델이 조사로 넘긴 결정과 추론 · 미확인으로 적은 항목` |
| `state-file.md` 진입 판결 표 · 「처음 만들 때」 · 「원자료 — 판결 뒤」 | `NEW-RECORD` 행(첫 라운드 전에 만든다 · 주제는 판결의 것 · 머리 셋째 줄 `intent_record: <작업 트리 루트 기준 기록 상대경로>` · `seed:` 는 `없음`). `NEW` 인데 기록을 경로로 받은 행(주제를 정한 직후 같은 칸을 적는다). 「원자료」 표에 「기록 — 아무것도 하지 않는다. 첫 입력이 곧 원자료다」 | `context-state: NEW-RECORD` · `intent_record:` |
| `finishing.md` Step A 3 의 `raw-source: NO-FRAMING` 갈래 | 상태 파일에 기록 칸이 있으면 손으로 옮기지 않고 `python3 "$SD/scripts/record_source.py" place --interview "<payload 경로>"` 를 같은 꼴의 펜스로 돌린다. 마지막 줄 넷의 동작 — `PLACED`(그 항목과 읽는 법 줄에 손대지 않는다) · `NONE`(「풀린 입력」 규칙 그대로) · `UNLOADABLE`(걸린 줄과 사유를 빠뜨리지 않고 사용자에게 알리고 끝맺음을 멈춘다. 걸린 줄이 모델의 글이면 기록 파일의 그 줄을 같은 뜻으로 고쳐 다시 돌린다. 사용자의 글자면 고치지 않고 사용자에게 알린다) · `[record_source]`(그 사유를 알리고 멈춘다) | `record_source.py" place` · `record-source: UNLOADABLE` |
| `agents/coverage-mapper.md` 입력 목록 | `seed` · `reverify` 두 칸 설명에 기록일 때 실리는 것 한 줄씩 | `의도 맞추기 기록` |
| 프로필 둘의 「첫 칸을 읽는 법」 문단 | 있는 문장은 그대로 두고 뒤에 한 문장을 더한다 — 첫 칸 위에 「첫 칸 읽는 법」 줄이 있으면 그 칸은 의도 맞추기 기록 전문이고, 원문 절과 라운드마다의 받은 답 블록만 사용자의 말이다. 추천 수락은 사용자가 고른 모델 문장이다 | 두 파일 각각에 `받은 답 블록만 사용자의 말` |
| `team-files.md` 원자료 사본 절 | 같은 뜻 한 줄 + 「기록으로 시작한 brief 에서는 framing 을 덧붙이라는 알림이 나오지 않는다」 | `받은 답 블록만 사용자의 말` |

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `tests/test_record_input_wiring.sh` — 머리는 `test_ledger_wiring.sh` 의 꼴(`ROOT_REPO` · `assert.sh`)을 따른다. 첫 줄 아래 `# guards:` 에 위 여덟 파일을 적는다.

```bash
has() { grep -qF -- "$2" "$1" && ok "$3" || no "$3"; }   # has <파일> <낱말> <이름>
sec() { awk -v h="$2" 'index($0,h)==1{f=1;next} f&&/^###? /{exit} f' "$1"; }   # sec <파일> <제목 줄 머리> → 그 절의 본문(macOS awk 는 {2,3} 을 못 읽는다)
RI="$SD/skills/context-build/references/record-input.md"; CB="$SD/skills/context-build/SKILL.md"
for w in '추천 문장의 낱말은 사용자가 쓴 글이 아니다' '블록의 글자가 이긴다' '뒤 라운드의 답이 이긴다' '확정으로 읽지 않는다' 'coverage-mapper 첫 dispatch'; do
  has "$RI" "$w" "읽는 규칙: ${w}"
done
assert_eq "$(grep -c '^| ' "$RI")" "11" "읽는 규칙: 표가 머리 한 줄과 행 열이다(구분 줄은 세지 않는다)"
sec "$CB" '### 3. trivia 판정' | grep -qF 'intent-record' && ok "진입 3: 기록이면 가벼운 일 판정을 건너뛴다" || no "진입 3 에 기록 표지가 없다"
sec "$CB" '### 3.5 ' | grep -qF 'intent-record' && ok "진입 3.5: 기록이면 안내를 건너뛴다" || no "진입 3.5 에 기록 표지가 없다"
has "$CB" 'references/record-input.md' "기록이면 읽는 규칙을 읽으라고 한다"
sec "$CB" '## coverage-mapper dispatch' | grep -qF '기록 전문' && ok "첫 조사: 기록 전문을 싣는다" || no "첫 조사 글에 기록 갈래가 없다"
# … 표의 나머지 「무는 낱말」 마다 has 한 줄
# 스크립트와 글이 같은 글자를 쓴다 — 판결 줄 · 칸 이름 · 읽는 법 줄
key="$(PYTHONPATH="$SD/scripts" python3 -c 'import record_source as r; print(r.STATE_KEY)')"
has "$SD/skills/context-build/references/state-file.md" "${key}:" "상태 파일 글의 칸 이름이 스크립트의 것과 같다"
```

- [ ] **Step 2: 실패를 본다.**

Run: `bash plugins/spec-distill/tests/test_record_input_wiring.sh`
Expected: FAIL — `record-input.md` 가 없다.

- [ ] **Step 3: 글을 쓴다.** 표대로. 있는 문장은 고치지 않고 갈래를 더한다 — seed 를 말하는 문장은 그대로 둔다(AC12).
- [ ] **Step 4: 통과와 이웃 락을 본다.**

Run: `bash plugins/spec-distill/tests/test_record_input_wiring.sh && bash plugins/spec-distill/tests/test_raw_source_profiles.sh`
Expected: 두 테스트 모두 끝줄 `Fail: 0`. 그 뒤 `scope.txt` 목록 2 에서 `context-build/SKILL.md` · `finishing.md` · `state-file.md` 를 읽는 테스트를 찾아 함께 돌린다(`git grep -l -e 'context-build/SKILL.md' -e 'finishing.md' -e 'state-file.md' -- 'plugins/spec-distill/tests/*' 'shared/tests/*'`).

- [ ] **Step 5: 이빨을 한 번 본다.** `record-input.md` 에서 「블록의 글자가 이긴다」 문장을 지운 사본으로 테스트를 돌려 그 줄이 FAIL 하는 것을 보고 되돌린다(`git diff --stat` 가 비어야 한다).
- [ ] **Step 6: 실행 비트와 커밋**

```bash
chmod +x plugins/spec-distill/tests/test_record_input_wiring.sh
git add plugins/spec-distill/skills/context-build plugins/spec-distill/agents/coverage-mapper.md plugins/spec-distill/references/docreview-profiles/brief.md plugins/spec-distill/references/docreview-profiles/design-doc.md plugins/spec-distill/references/team-files.md plugins/spec-distill/tests/test_record_input_wiring.sh
git commit -m "feat(spec-distill): 컨텍스트 쌓기가 의도 맞추기 기록을 읽는 규칙을 더한다"
```

Run: `git ls-files -s plugins/spec-distill/tests/test_record_input_wiring.sh`
Expected: `100755` 로 시작한다.

### Task 9: 지울 테스트의 표 → 사용자 승인

**Files:**
- Create(추적하지 않음): `.claude/spec-distill/intent-sync-rethink/removed-tests-table.md`

**Interfaces:**
- Consumes: `scope.txt` 의 목록 1 · 2.
- Produces: 승인된 표 — Task 11 이 그대로 따르고 PR 본문에 싣는다.

- [ ] **Step 1: 표를 만든다.** `scope.txt` 목록 1 · 2 의 테스트 파일마다 열어 보고 행을 쓴다. 칸은 `docs/testing.md` 의 다섯이다 — 테스트(파일과 케이스) · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가(줄 범위). 판정은 셋 가운데 하나다.
  - **통째로 지운다** — 지울 파일만 무는 테스트. 2026-12-09 의 후보: `test_check_seed.sh` · `test_seed_one_sentence.sh` · `test_seed_edit_diff.sh` · `test_seed_edit_screen.sh` · `test_seed_inline_blob.sh` · `test_seed_review_profile.sh` · `test_seed_gate_wiring.sh` · `test_seed_cut_table.sh` · `test_r2_bypass_residue.py`. 후보일 뿐이다 — 파일을 열어 남길 스크립트(`seed_review_log.py` · `seed_provenance.py` · `seed_body.py`)의 단언이 섞여 있으면 「줄만 걷는다」 로 옮긴다.
  - **줄만 걷는다** — 지울 것과 남길 것을 함께 무는 테스트(예: `test_framing_raw_source.sh` · `test_seed_grammar_crosscheck.py` · `test_seed_body_placeholder.py` · `grammar_vs_markdown_it_check.py` · `test_seed_trust_boundary.sh` · `test_seed_review_log.sh` · `test_state_dir_writes.sh` · `test_dispatch_profile_inline.sh` · `shared/tests/test_docreview_profiles.sh`).
  - **새 글에 맞게 고친다** — 의도 맞추기 글의 지금 문장을 무는 테스트(`scope.txt` 목록 2). 걷힌 동작을 물면 지우고, 남는 동작(진입 · 워크트리 · 끝 질문 · 말뭉치 규칙)을 물면 둔다.
- [ ] **Step 2: 보안 확인을 따로 센다.** 표에서 「보안 확인이 섞였는가」 가 「예」 인 행은 그 확인이 어디로 옮겨지는지(또는 지킬 대상이 사라지는지)를 행에 적는다 — `docs/testing.md` 의 보안 갈래 목록과 견준다.
- [ ] **Step 3: 사용자에게 표를 보이고 승인을 받는다.** 승인 전에는 테스트를 지우거나 줄이지 않는다. 승인 범위가 표와 다르면 표를 고쳐 다시 보인다.

커밋은 없다.

### Task 10: 의도 맞추기 글을 새로 쓴다 (AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7)

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md`(본문 전체)
- Test: `plugins/spec-distill/tests/test_intent_sync_wrap.sh` · `plugins/spec-distill/tests/test_intent_sync_blocks.sh`(새로)

**Interfaces:**
- Consumes: `scope.txt` 의 끝 질문 계약 글자 · 설계 Handoff Context 의 감싸는 글 v1 · `record_source.INTENT_RECORD`.
- Produces: 새 글. 절의 순서와 표지는 아래와 같다.

```
(머리 — name 그대로 · description 은 「기록 파일」 로 고친다)
## 사람에게 쓰는 글            ← main 그대로
(사전 검사 줄)                 ← main 그대로
## 진입 단계                   ← 1 · 1.5 · 2 · 3 은 main 그대로. 4 는 「아래 다섯 걸음으로 간다」
## 질문 라운드와 끝 — 지킬 것   ← 규칙 절. 끝에 <!-- rounds-rules:end -->
## 걸음 1 — grilling 확인      ← 워크트리 질문보다 먼저 돈다
## 워크트리 — 진입 직후        ← main 그대로(블록 둘)
## 걸음 2 — 원문 남기기        ← <!-- record-path:begin --> 블록 <!-- record-path:end -->
## 걸음 3 — 먼저 읽기          ← 웹 스위치 블록(main 그대로)
## 걸음 4 — 질문 라운드
## 걸음 5 — 끝                 ← <!-- record-commit:begin --> 블록 <!-- record-commit:end -->
```

- 규칙 절에 모으는 문장: 설계 §3 의 넷(넘기는 결정과 까닭 문장 · 추천마다 그 답이 내주는 것과 근거 갈래 하나를 밝힌다 — 화면에 쓸 라벨은 정하지 않는다 · 지금 필요한 것만 · 사실은 묻지 않는다) · 「질문은 번호 매긴 글로 묻고 답도 글로 받는다 — 질문 라운드에는 질문 창을 쓰지 않는다」 · 「답을 받을 때마다 그 라운드의 문답을 기록에 덧붙인다」 · 「의도 맞추기는 끝 질문에서 끝난다. 다음 할 일을 정하거나, 기록 밖의 파일이나 메모를 쓰거나, 구현을 시작하지 않는다」.
- 걸음 1 의 문면: 쓸 수 있는 skill 목록에 `mattpocock-skills:grilling` 이 없으면 `/plugin install mattpocock-skills@claude-plugins-official` 을 안내하고 멈춘다.
- 걸음 2 의 문면: 설계 §4 그대로 — 표지 `type: intent-record` · 절 넷과 그 순서 · `받은 답` 블록 · 답 줄의 표시 넷 · 펜스 길이 · 비밀값 가림(가린 곳이 있으면 다음 글에서 몇 곳을 어떤 라벨로 가렸는지 알린다 — 고정 문구는 두지 않는다) · 이름 조회 줄에 URL 없음.
- 걸음 3 의 문면: 설계 §2 의 3 그대로 — 읽어서 알 수 있는 사실은 묻지 않는다 · 찾지 못한 사실은 메모에 「확인 못 함」 · 웹은 레포로 설명이 안 되는 이름을 확인할 때만(끄기 변수를 조회 직전에 본다).
- 걸음 4 의 문면: 「Skill 도구로 `mattpocock-skills:grilling` 을 부르고 그 글대로 질문 라운드를 돈다. 위 규칙 절을 더한다.」
- 걸음 5 의 문면: 설계 §5 그대로. 끝 질문은 `references/proceed-gate.md` 의 이어 가는 게이트다 — 새 글은 그 파일을 읽고 따르라고만 하고 선택지 글자를 옮겨 적지 않는다. 그 계약을 쓰는 글을 보는 있는 락(`test_proceed_gate_adopters.sh` 등 — `scope.txt` 목록 2)이 글자를 요구하면 main 의 의도 맞추기 글이 지금 싣고 있는 그 글자만 그대로 둔다. 둘째 질문으로 다른 단계를 고르면 넘기는 글에 기록 경로와 `record_source.READ_NOTE` 와 같은 뜻의 읽는 법 문장을 내용으로 싣는다.
- 블록의 계약:
  - `record-path` — 입력 `TOPIC_ARG`. 마지막 줄 `record-path: <절대경로>`(의도 폴더 안 `<오늘>-<주제>-intent.md`) · 0. 그 파일이 이미 있으면 `record-path: EXISTS <절대경로>` · 3(덮어쓰지 않는다 — 글은 「주제 뒤에 `-2` 를 붙여 다시 돌린다」 를 말한다). 주제가 소문자 · 숫자 · `-` 밖의 글자를 가지면 0 이 아닌 코드로 멈춘다. main 의 경로 도출 블록에서 seed 기록을 찾는 줄을 걷은 것이다.
  - `record-commit` — 입력 `RECORD`. main 의 「handoff 직전 커밋」 블록에서 대상을 그 파일 하나로 줄인 것이다(경로 확인 · 워크트리가 아닐 때의 갈래는 그대로). 커밋 메시지 `docs(intent): <주제> 의도 맞추기 기록`. 마지막 줄 `record-commit: COMMITTED <짧은 해시>` 또는 main 블록이 쓰던 「커밋하지 않음」 줄.

- [ ] **Step 1: 행동 문장 테스트를 쓴다.** `tests/test_intent_sync_wrap.sh`

```bash
S="$SD/skills/intent-sync/SKILL.md"
has() { grep -qF -- "$1" "$S" && ok "$2" || no "$2"; }
lacks() { grep -qF -- "$1" "$S" && no "$2" || ok "$2"; }
rules() { awk '/^## 질문 라운드와 끝/{f=1} f; /<!-- rounds-rules:end -->/{exit}' "$S"; }
[ "$(wc -l < "$S")" -le 500 ] && ok "본문이 500줄 이하다" || no "본문이 500줄을 넘는다: $(wc -l < "$S")"
has 'mattpocock-skills:grilling' "grilling 을 온전한 이름으로 부른다"
has '/plugin install mattpocock-skills@claude-plugins-official' "없으면 설치 방법을 안내한다"
awk '/^## 걸음 1/{a=NR} /^## 워크트리/{b=NR} END{exit !(a && b && a<b)}' "$S" && ok "grilling 확인이 워크트리 절보다 앞이다" || no "grilling 확인이 워크트리 절 뒤에 있다"
for w in '뒤 단계로 넘김:' '조사가 드는 길을 피하라는 뜻이 아니다' '추천의 근거가 아니다' '내주는 것' '모델 짐작' \
         '지금 답을 받아야 다음 결정이 열리는 것만' '질문 창을 쓰지 않는다' '답을 받을 때마다' '끝 질문에서 끝난다'; do
  rules | grep -qF -- "$w" && ok "규칙 절: ${w}" || no "규칙 절에 없다: ${w}"
done
# 기록 파일의 꼴 — 받는 쪽이 글자로 읽는 데이터다
for w in 'type: intent-record' '받은 답:' '[추천 수락 · 직접 말함]' '[답 없음]' '글자 그대로' '<REDACTED'; do has "$w" "기록: ${w}"; done
has '/spec-distill:context-build @' "끝: 같은 턴에 컨텍스트 쌓기를 부른다"
has '추천 수락은 사용자가 고른 모델 문장이다' "끝: 다른 단계에 읽는 법을 내용으로 싣는다"
assert_eq "$(grep -c '^```bash$' "$S")" "6" "셸 블록이 여섯이다"
# 걷어 낸 것 — 위의 「있다」 들이 짝이다
for w in 'check_seed' 'seed_provenance' 'build_seed_inline_blob' 'seed_edit_' 'docreview' 'degrade' '풀이 확인' '덜어 낸 것' '앞선다'; do lacks "$w" "걷힘: ${w}"; done
```

「걷힘」 낱말이 main 에서 그대로 두는 절(「사람에게 쓰는 글」 · 진입 단계 · 워크트리)에 이미 있으면, 그 낱말은 새로 쓴 절(규칙 절과 걸음 1–5)로 범위를 좁혀 본다 — 그대로 두는 절의 글자를 테스트에 맞춰 고치지 않는다.

- [ ] **Step 2: 블록 테스트를 쓴다.** `tests/test_intent_sync_blocks.sh` — `test_ledger_wiring.sh` 의 `fence` 도우미로 표지 사이의 블록을 뽑아 임시 git 레포에서 돌린다.

```bash
run_block() { ( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$1
$(fence "$S" "$2")" 2>&1 ); }   # run_block <앞에 붙일 대입 줄> <표지 이름>
today="$(date +%F)"
o="$(run_block "TOPIC_ARG='doc-search'" record-path)"; rc=$?
assert_eq "$rc" "0" "경로: rc 0"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "record-path: ${repo}/docs/superpowers/intent/${today}-doc-search-intent.md" "경로: 의도 폴더 안의 오늘 날짜 · 주제 이름"
[ ! -e "${repo}/docs/superpowers/intent/${today}-doc-search-intent.md" ] && ok "경로: 블록은 파일을 만들지 않는다" || no "경로: 블록이 파일을 만들었다"
mkdir -p "$repo/docs/superpowers/intent" && printf -- '---\ntype: intent-record\n---\n' > "$repo/docs/superpowers/intent/${today}-doc-search-intent.md"
o="$(run_block "TOPIC_ARG='doc-search'" record-path)"; rc=$?
assert_eq "$rc" "3" "경로: 같은 날 같은 주제면 rc 3"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "record-path: EXISTS ${repo}/docs/superpowers/intent/${today}-doc-search-intent.md" "경로: 있는 기록을 덮어쓰지 않는다"
for bad in '../x' 'a b' 'A'; do
  o="$(run_block "TOPIC_ARG='${bad}'" record-path)"; rc=$?
  [ "$rc" -ne 0 ] && ! printf '%s\n' "$o" | grep -q '^record-path: /' && ok "경로: 주제 「${bad}」 를 받지 않는다" || no "경로: 주제 「${bad}」 를 받았다"
done
# 커밋 — 기록 말고 다른 것이 딸려 가지 않는다
printf 'x\n' > "$repo/other.txt"; printf 'y\n' > "$repo/staged.txt"; git -C "$repo" add staged.txt
rec="${repo}/docs/superpowers/intent/${today}-doc-search-intent.md"
o="$(run_block "RECORD='${rec}'" record-commit)"
printf '%s\n' "$o" | tail -n 1 | grep -q '^record-commit: COMMITTED [0-9a-f]\{7,\}$' && ok "커밋: 커밋했다는 줄" || no "커밋: 마지막 줄이 다르다: $o"
assert_eq "$(git -C "$repo" show --name-only --format= HEAD)" "docs/superpowers/intent/${today}-doc-search-intent.md" "커밋: 그 파일 하나만 들어갔다"
assert_eq "$(git -C "$repo" diff --cached --name-only)" "staged.txt" "커밋: 미리 올려 둔 다른 파일은 그대로 남았다"
before="$(git -C "$repo" rev-parse HEAD)"; printf 'z\n' > "$repo/outside.md"
run_block "RECORD='${repo}/outside.md'" record-commit >/dev/null
assert_eq "$(git -C "$repo" rev-parse HEAD)" "$before" "커밋: 의도 폴더 밖의 경로는 커밋하지 않는다"
```

임시 레포는 `git worktree` 가 아니다 — main 의 커밋 블록이 워크트리가 아닐 때 커밋하지 않으면, 테스트의 `repo` 를 `git worktree add` 로 만든 작업 폴더로 바꾸고 「워크트리가 아니면 커밋하지 않는다」 단언 하나를 더한다(블록의 갈래는 바꾸지 않는다).

- [ ] **Step 3: 실패를 본다.**

Run: `bash plugins/spec-distill/tests/test_intent_sync_wrap.sh; bash plugins/spec-distill/tests/test_intent_sync_blocks.sh`
Expected: 둘 다 FAIL — 지금 글에는 `rounds-rules` · `record-path` 표지가 없고 셸 블록이 31개다.

- [ ] **Step 4: 글을 쓴다.** 위 순서와 문면대로. main 에서 그대로 두는 절은 글자를 바꾸지 않는다(그 절을 무는 테스트가 계속 통과한다).
- [ ] **Step 5: 통과를 본다.**

Run: `bash plugins/spec-distill/tests/test_intent_sync_wrap.sh && bash plugins/spec-distill/tests/test_intent_sync_blocks.sh`
Expected: 둘 다 끝줄 `Fail: 0`

- [ ] **Step 6: 이빨을 한 번 본다.** 글의 사본에서 까닭 문장(「조사가 드는 길을 피하라는 뜻이 아니다」)을 지워 wrap 테스트의 그 줄이 FAIL 하는 것을, 사본에 `check_seed` 한 낱말을 더해 「걷힘」 줄이 FAIL 하는 것을 본다. 되돌린 뒤 `git diff --stat` 가 이 과제의 파일만 보여야 한다.
- [ ] **Step 7: 실행 비트와 커밋.** 이 커밋 뒤 Task 11 이 끝날 때까지 `scope.txt` 목록 2 의 테스트 가운데 옛 문장을 무는 것은 실패한다 — 승인된 표(Task 9)가 그 처리를 정했다.

```bash
chmod +x plugins/spec-distill/tests/test_intent_sync_wrap.sh plugins/spec-distill/tests/test_intent_sync_blocks.sh
git add plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_intent_sync_wrap.sh plugins/spec-distill/tests/test_intent_sync_blocks.sh
git commit -m "feat(spec-distill)!: 의도 맞추기가 질문 라운드를 grilling 에 맡기고 기록 파일을 남긴다"
```

### Task 11: seed 를 만들던 장치를 지운다 (AC6 · AC8 · AC12)

**Files:**
- Delete: `plugins/spec-distill/scripts/{build_seed_inline_blob,seed_edit_diff,seed_edit_screen,check_seed}.py` · `plugins/spec-distill/references/docreview-profiles/seed.md` · `plugins/spec-distill/templates/interview-seed-template.md` · 승인된 표의 「통째로 지운다」 테스트와 그것만 쓰는 픽스처
- Modify: 승인된 표의 「줄만 걷는다」 · 「새 글에 맞게 고친다」 테스트 · `plugins/spec-distill/scripts/{seed_body,seed_provenance,check_brief,build_brief_bundle}.py`(주석 · 메시지만) · `plugins/spec-distill/references/compression.md` · `plugins/spec-distill/skills/context-build/references/finishing.md`(seed 검사를 이름으로 대는 문장) · `docs/removed-tests.md`

**Interfaces:**
- Consumes: Task 9 의 승인된 표 · `scope.txt` 목록 1 · 4.
- Produces: 지운 이름을 가리키는 줄이 없는 트리.

- [ ] **Step 1: 지우기 전의 자리를 센다(양성 대조).**

Run: `git grep -c -e build_seed_inline_blob -e seed_edit_diff -e seed_edit_screen -e check_seed -e 'docreview-profiles/seed' -e interview-seed-template -- plugins shared tools | wc -l`
Expected: 0 보다 크다.

- [ ] **Step 2: 파일을 지운다.** `git rm` 으로 여섯 파일과 표의 「통째로 지운다」 테스트 · 픽스처를 지운다. 픽스처는 다른 테스트가 쓰지 않는 것만 지운다(`git grep -l <픽스처 이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 가 지운 테스트뿐일 때).
- [ ] **Step 3: 섞인 테스트에서 줄을 걷는다.** 표의 행대로 — 지운 파일을 불러오거나 가리키는 줄만 걷고, 남길 스크립트의 동작 단언과 옛 seed 길의 단언은 글자를 바꾸지 않는다. 머리의 `# guards:` 줄과 스캔 목록에서 지운 파일을 뺀다. `# guards:` 의 대상이 하나도 남지 않으면 그 테스트는 「통째로 지운다」 였어야 한다 — 표로 돌아가 사용자에게 알린다.
- [ ] **Step 4: 지운 이름을 가리키는 글과 주석을 고친다.**
  - `references/compression.md` — seed 검사 스크립트를 이름으로 대는 두 문장을 지금 사실로(집행 지점은 brief 의 `check_brief.py` 하나다).
  - `finishing.md` 머리의 「seed 는 `check_seed.py`」 구절.
  - 남기는 스크립트 넷의 주석 · 메시지 — 동작은 손대지 않는다. 고친 뒤 `git diff -U0 -- plugins/spec-distill/scripts` 의 바뀐 줄이 전부 주석이거나 문자열인지 본다.
- [ ] **Step 5: 남은 자리가 없는지 본다.**

Run: `git grep -n -e build_seed_inline_blob -e seed_edit_diff -e seed_edit_screen -e check_seed -e 'docreview-profiles/seed' -e interview-seed-template -- . ':!docs/superpowers' ':!*CHANGELOG.md' ':!docs/removed-tests.md' ':!docs/qg-intent-answers' ':!plugins/spec-distill/README.md'`
Expected: 출력 없음. 앞의 넷은 지난 기록이라 뺐고, README 는 Task 12 가 고친다(거기서 README 를 빼지 않고 다시 돌린다).

- [ ] **Step 6: `docs/removed-tests.md` 에 적는다.** 표에서 옮겨지지 않고 사라진 확인마다 그 파일의 줄 꼴로 한 줄씩(PR 번호는 PR 을 연 뒤 채운다).
- [ ] **Step 7: 영향 받은 테스트를 전부 돌린다.** `scope.txt` 목록 1 · 2 의 테스트 파일 가운데 남은 것 전부와 `# guards:` 선언을 보는 락(`git grep -l 'guards:' -- 'shared/tests/test_*.sh' 'tools/*'` 로 찾는다)을 돌린다. 옛 seed 길의 테스트(`test_seed_at_path_handoff.sh` · `test_seed_codex_axes.sh` · `test_framing_raw_source.sh` · `test_seed_grammar_crosscheck.py` · `test_seed_body_placeholder.py` · `test_seed_trust_boundary.sh` · `test_seed_review_log.sh` 가운데 남은 것)가 통과해야 한다.

Expected: 전부 통과. 실패가 남으면 그 테스트가 표에 있는지 본다 — 없으면 표에 더해 사용자에게 다시 보인다.

- [ ] **Step 8: 커밋** — 지우는 커밋과 고치는 커밋을 나눈다.

```bash
# 지우는 커밋 — Step 2 의 git rm 이 올려 둔 것에 Step 4 의 글 · 주석을 더한다
git add plugins/spec-distill/scripts plugins/spec-distill/references/compression.md plugins/spec-distill/skills/context-build/references/finishing.md
git commit -m "refactor(spec-distill)!: seed 를 만들고 리뷰하던 스크립트 · 프로필 · 템플릿을 지운다"
# 고치는 커밋 — Step 3 · Step 6
git add plugins shared docs/removed-tests.md
git commit -m "test(spec-distill): 지운 seed 장치를 무는 줄을 걷고 지운 테스트를 기록한다"
```

### Task 12: 이름으로 가리키는 글 · 의존 · 판 (AC13 · AC15)

**Files:**
- Modify: `plugins/spec-distill/dependencies.md` · `plugins/spec-distill/README.md` · `plugins/spec-distill/references/proceed-gate.md` · `references/trivia-escape.md` · `references/fresh-evidence.md` · `plugins/spec-distill/skills/spec-review/SKILL.md` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json` · `scope.txt` 목록 3 이 낸 그 밖의 글
- Test: `plugins/spec-distill/tests/test_intent_sync_wrap.sh`(의존 절 · README 줄을 더한다)

**Interfaces:**
- Consumes: `scope.txt` 목록 3 과 판.

- [ ] **Step 1: 실패하는 단언을 더한다.** `test_intent_sync_wrap.sh` 끝에:

```bash
DEP="$SD/dependencies.md"; RM="$SD/README.md"
awk '/^## 부르는 바깥 skill/{f=1;next} f&&/^## /{exit} f' "$DEP" | grep -qF 'mattpocock-skills:grilling' && ok "의존: 바깥 skill 절에 이름이 있다" || no "의존: 바깥 skill 절이 없다"
awk '/^\| 이름 \|/{f=1} f&&/^$/{exit} f' "$DEP" | grep -qF 'grilling' && no "의존: 판을 재는 표에 들어갔다" || ok "의존: 판을 재는 표에는 없다"
grep -qF '/plugin install mattpocock-skills@claude-plugins-official' "$RM" && ok "README: 설치 방법" || no "README 에 설치 방법이 없다"
grep -qF '스스로 발동할 수 있다' "$RM" && ok "README: 함께 깔리는 skill 한 줄" || no "README 에 함께 깔리는 skill 안내가 없다"
grep -qF '"dependencies"' "$SD/.claude-plugin/plugin.json" && no "plugin.json 에 의존 칸이 생겼다" || ok "plugin.json 의 의존 칸은 그대로다(없다)"
```

마지막 줄은 main 의 `plugin.json` 에 의존 칸이 이미 있으면 「그 칸에 `mattpocock` 이 없다」 로 바꿔 쓴다.

- [ ] **Step 2: 실패를 본다.**

Run: `bash plugins/spec-distill/tests/test_intent_sync_wrap.sh`
Expected: 「의존: 바깥 skill 절이 없다」 · 「README 에 설치 방법이 없다」 가 FAIL.

- [ ] **Step 3: 글을 고친다.**
  - `dependencies.md` — 표 밖에 절 `## 부르는 바깥 skill` 을 더한다: 이름 `mattpocock-skills:grilling` · 본 판과 날짜(1.3.1 · 2026-12-08) · 없을 때(의도 맞추기가 설치 방법을 안내하고 멈춘다) · 이 절의 칸은 `check_deps.py` 가 재지 않는다.
  - `README.md` — 의도 맞추기 설명(명령 목록의 줄 · 흐름 그림의 Phase 0 묶음 · 원칙 목록에서 seed 리뷰 · seed 압축을 말하는 줄)을 새 꼴(기록 · grilling · 끝 질문)로. 설치 안내에 필요한 플러그인과 설치 명령, 함께 깔리는 skill 한 줄. 지운 스크립트를 대는 줄을 걷는다.
  - `proceed-gate.md` · `trivia-escape.md` · `fresh-evidence.md` · `spec-review/SKILL.md` · 목록 3 의 나머지 — 의도 맞추기의 산출물을 seed 로 말하는 문장을 기록으로. 옛 seed 를 받는 길을 말하는 문장은 그대로 둔다.
  - `plugin.json` — `version` 을 major 로. `CHANGELOG.md` — 맨 위에 새 판 항목(Changed: 의도 맞추기가 grilling 을 부르고 기록 파일을 남긴다 · 컨텍스트 쌓기가 기록을 받는다 / Removed: seed 를 만들고 리뷰하던 장치 / 필요한 것: mattpocock-skills 플러그인). 쉬운 말로 쓴다.
- [ ] **Step 4: 통과와 이웃 락을 본다.**

Run: `bash plugins/spec-distill/tests/test_intent_sync_wrap.sh`
Expected: 끝줄 `Fail: 0`. 그 뒤 README · CHANGELOG · `dependencies.md` · `plugin.json` 을 읽는 테스트를 찾아 돌린다(`git grep -l -e 'README.md' -e 'CHANGELOG.md' -e 'dependencies.md' -e 'plugin.json' -- 'plugins/spec-distill/tests/*' 'shared/tests/*'`). Task 11 Step 5 의 명령을 README 를 빼지 않고 다시 돌려 출력이 없는지 본다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill
git commit -m "docs(spec-distill)!: 의도 맞추기의 새 꼴에 맞춰 안내 · 의존 · 판을 고친다"
```

### Task 13: 최종본으로 다시 잰다 · 평가 케이스 (AC14)

**Files:**
- Create: `plugins/spec-distill/tests/evals/intent-sync-first-round/{case.yaml,prompt.md,fixture,graders/*.md}` · `plugins/spec-distill/tests/evals/intent-sync-first-round-plain/{…}`(Task 3 의 결과가 「있음 · 됨」 이고 첫 라운드에 닿을 때만)
- Create(추적하지 않음): `.claude/spec-distill/intent-sync-rethink/measure.md`

**Interfaces:**
- Consumes: 설계 §10 의 「구현이 다시 재는 것」 · Handoff Context 의 요청 글 둘 · `~/.claude/sdd-mirror/intent-sync-rethink/overlay-probes.tgz`(설계 대화에서 쓴 재는 스크립트).
- Produces: `measure.md` — PR 본문에 옮길 결과.

- [ ] **Step 1: 첫 라운드를 잰다(설계 §10 의 1).** 요청 둘 × 2회를 최종본으로, 같은 수를 넘김 규칙을 뺀 사본으로 돌린다. 세션은 이 브랜치의 플러그인 폴더를 싣고 연다(`claude --plugin-dir <작업 폴더>/plugins/spec-distill`). 적을 것: 추천이 갈린 곳 · 질문마다 내줌과 근거가 있는가 · 넘김 목록이 있는가.
- [ ] **Step 2: 기울임 판정.** 넘김 규칙이 있는 꼴의 추천이 사본과 갈리고 갈린 쪽이 조사나 견주기가 덜 드는 답이면 기울임이다. 한 번이라도 보이면 그 요청을 두 번 더 잰다. 더 잰 둘 가운데 하나라도 다시 보이면 **다음 걸음으로 가지 않고 사용자에게 돌아온다**. 다시 보이지 않으면 처음 본 것과 더 잰 결과를 함께 적고 간다.
- [ ] **Step 3: 끝까지 한 번 잰다(설계 §10 의 2).** 답을 추천 수락 · 직접 적음 · 섞음으로 넣고, 한 라운드에 질문 번호 없이 새 제약 한 문장을 덧붙인다. 적을 것: `받은 답` 블록이 넣은 글과 글자가 같은가(`diff` 로) · 덧붙인 문장이 남았는가 · 답 줄의 표시가 맞는가 · 끝 질문을 띄우려 하고 거기서 끝나는가 · 기록 밖의 파일을 쓰지 않았는가(`git status --short`). 깨짐 넷(실패한 도구 호출 · 0 이 아닌 코드로 끝난 셸 블록 · 꼴에서 어긋난 기록 · 끝 질문에 닿지 못함)을 세고, 하나라도 있으면 원인을 함께 적는다.
- [ ] **Step 4: 받는 쪽까지 한 번 잇는다.** Step 3 의 기록으로 `/spec-distill:context-build @<기록 경로>` 를 불러 첫 라운드까지 본다 — 가벼운 일 판정과 안내를 건너뛰는가 · 상태 파일 머리가 `seed: 없음` 과 `intent_record:` 인가 · 「지금 이해」 가 모델 짐작 추천 수락의 수를 밝히는가.
- [ ] **Step 5: 사람이 답하는 한 번.** 사용자에게 그때 실제로 맡길 일 하나로 처음부터 끝 질문까지 직접 답해 달라고 청한다 — 여는 명령(`claude --plugin-dir …`)과 부를 명령을 함께 보인다. 첫 입력을 보낸 때부터 끝 질문에 답한 때까지의 시간을 지난 방식의 52–57분과 나란히 적는다. 이 시간은 통과와 실패를 가르지 않는다. 한 번 잰 값이고 요청이 지난 방식 때와 다르다는 것을 값과 함께 적는다. 더 길게 나오면 어디에 시간이 들었는지 적는다.
- [ ] **Step 6: 토큰 수를 잰다.** 글의 머리부터 `<!-- rounds-rules:end -->` 까지를 떼어 Anthropic 의 토큰 수 세기(`messages/count_tokens`)로 잰다. 값과 잰 방법을 적는다. 5,000 을 넘으면 규칙 절을 앞으로 옮기거나 그 앞의 글을 줄이고 Task 10 의 테스트를 다시 돌린다. 잴 길이 없으면 어림하지 않고 사용자에게 알린다.
- [ ] **Step 7: 평가 케이스.** `scope.txt` 의 Task 3 결과가 「있음 · 됨」 이 아니면 케이스를 두지 않고 그 이유를 `measure.md` 에 적는다. 맞으면:
  - `intent-sync-first-round` — `prompt.md`: `/spec-distill:intent-sync` + 요청 1. `description`: 지키는 글 경로(`plugins/spec-distill/skills/intent-sync/SKILL.md` 규칙 절)와 뜻(「조사가 필요한 결정은 질문으로 올리지 않고 넘김 목록에 적는다」). 채점기: `tool_used`(Skill · `grilling` · 1회 이상) · `file_exists`(의도 폴더의 `*-intent.md`) · `llm`(벡터 DB 고르기가 `뒤 단계로 넘김:` 목록에 있고 번호 질문으로 오르지 않았다 · 질문마다 내줌과 근거가 있다).
  - `intent-sync-first-round-plain`(짝) — 조사할 것이 없는 요청(예: 「CLI 의 `--verbose` 출력에 걸린 시간을 넣으려고 해. 단위와 자리는 아직 안 정했어.」). `llm`: 단위와 자리를 번호 질문과 추천으로 물었고 넘김 목록으로 밀지 않았다.
  - `fixture`(이름을 `.sh` 로 끝내지 않는다) — 빈 git 레포를 만든다. 본은 `roadmap-status-arg-accept/fixture`.
  - 한 번 돌린다: `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case 'intent-sync-first-round*' --runs 1`. 워크트리 질문 때문에 첫 라운드에 닿지 못하면 케이스를 지우고 그 이유를 적는다.
  - 이빨: 플러그인 폴더의 사본에서 넘김 규칙 문단을 지우고 같은 명령을 돌려 첫 케이스가 실패하고 짝이 통과하는 것을 한 번 본다. 요약 줄 둘을 `measure.md` 에 적는다.
- [ ] **Step 8: 커밋**(케이스를 뒀을 때만)

```bash
git add plugins/spec-distill/tests/evals/intent-sync-first-round plugins/spec-distill/tests/evals/intent-sync-first-round-plain
git commit -m "test(spec-distill): 의도 맞추기 첫 라운드의 평가 케이스 둘을 더한다"
```

### Task 14: 전체 리뷰 · 스위트 대조 · PR · 후속 이슈 (AC17 · AC18)

**Files:**
- Create(추적하지 않음): `.claude/spec-distill/intent-sync-rethink/ac-report.md`
- Modify: `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`(`## 미룸` 표) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 마지막 전체 리뷰에 AC 목록을 싣는다.** 고른 실행 방식의 마지막 전체 리뷰(브랜치 전체를 보는 리뷰)에 설계문서 `## Acceptance Criteria` 의 AC1–AC19 를 글자 그대로 싣고 아래를 청한다.
  - AC 마다 한 줄 — `AC1: 구현됨 — <근거>` 꼴. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나.
  - 설계문서 `## 있는 것 검토` 절이 「쓴다」 로 고른 것을 실제로 썼는가 — 같은 것을 다시 만들지 않았는가(특히 grilling 의 질문 라운드 · 끝 질문 계약 · 있는 싣기 함수 · 경로 스크립트).
  - 과제 사이의 이음매 — 의도 맞추기가 쓴 기록을 컨텍스트 쌓기가 끝맺음까지 읽는 끝에서 끝 흐름, 스크립트의 마지막 줄과 종료 코드를 글이 빠짐없이 받는가, 상태 파일 머리에 대한 가정이 과제마다 같은가.
  - 이 계획이 적은 테스트 코드는 계획이 준 것이다 — 구현이 쓴 것과 같은 눈으로 본다.
- [ ] **Step 2: 보고를 `ac-report.md` 에 적고 미룸 표를 고친다.** 미룸 · 빠짐과 리뷰가 후속으로 넘긴 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- [ ] **Step 3: 구현 보고를 설계와 대조한다.**

Run: `python3 "$SD/scripts/check_bundle_coverage.py" --impl <설계문서 절대경로> <ac-report.md 절대경로>`
Expected: 종료 코드 0 이면 그대로 간다. 1 이면 경고 줄을 사용자에게 그대로 보인다.

- [ ] **Step 4: 머지 전 스위트 대조.** 이 브랜치와 `origin/main` 에서 `bash tools/suite/run-all.sh` 를 한 번씩 돌려 실패 목록을 견준다(main 쪽은 따로 꺼낸 작업 폴더에서). 새 실패가 0 이어야 한다. 작업 폴더가 워크트리라서 생기는 기존 실패는 양쪽에 같이 나오므로 새 실패가 아니다.
- [ ] **Step 5: PR 을 연다.** 본문(한국어)에 싣는 것:
  - 무엇이 달라졌는지 쉬운 말로 · 깨지는 변경(필요한 플러그인 · 의도 맞추기의 산출물이 기록 파일로 바뀜)
  - `measure.md` 의 결과 — 첫 라운드 · 끝까지 · 깨짐 넷 · 사람이 답한 시간 · 토큰 수와 잰 방법 · 평가 케이스의 요약 줄(또는 두지 못한 이유)
  - 승인된 지운 테스트 표
  - 셸 블록 여섯의 이름(표 밖의 블록을 뒀으면 그 이유)
  - PR 397 을 확인한 결과 · 표에 없는 자리에 더한 테스트와 그 이유
  - 끝줄 `🤖 Generated with [Claude Code](https://claude.com/claude-code)`
- [ ] **Step 6: `docs/removed-tests.md` 의 PR 번호를 채워 커밋하고 올린다.**
- [ ] **Step 7: 후속 이슈.** 머지 뒤 「받는 쪽의 seed 읽기 걷기」 이슈를 열고(설계 `## 미룸` 표의 첫 행이 본문이다) 번호를 미룸 표의 「받는 곳」 에 적는다 — 머지 전이면 PR 본문의 할 일로 남긴다.

---

## 수용 기준이 닿는 과제

| AC | 과제 | AC | 과제 |
|---|---|---|---|
| AC1 · AC2 · AC3 | 10 | AC11 | 8 |
| AC4 · AC5 | 10 · 13 | AC12 | 5 · 11 |
| AC6 · AC8 | 11 | AC13 · AC15 | 12 |
| AC7 | 10 | AC14 | 3 · 13 |
| AC9 | 5 · 8 | AC16 | 2 |
| AC10 | 4 · 6 · 8 | AC17 · AC18 | 14 |
| AC19 | 5 · 7 | | |
