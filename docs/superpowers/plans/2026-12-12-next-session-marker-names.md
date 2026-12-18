# 「다음 세션 줄」 → 「다음 단계 줄」 이름 바꾸기 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec-distill 에서 넘기는 줄의 이름 「다음 세션 줄」 · 정본 절 `## 다음 세션 명령` 을 「다음 단계 줄」 · `## 다음 단계 명령` 으로 바꾼다. 표지는 꼬리 없는 `**다음 단계 줄**` 로 바꾼다. seed 설명의 「다음 세션의 첫 턴」 전제도 걷어 낸다.

**Architecture:** 글자 바꾸기다. 표면 문서와 그 글자를 무는 테스트를 같은 커밋에서 옮긴다. 이름 바꾸기(Task 1)는 `perl -pi` 로 한꺼번에 하되, 유지 목록의 줄은 빼고 한다. seed 문장(Task 2)은 손으로 고친다. 새 부재 락은 더하지 않는다.

**Tech Stack:** markdown, bash 테스트(`#!/usr/bin/env bash`, macOS bash 3.2 호환), python3 unittest 스타일 테스트, `git grep`.

**Spec:** `docs/superpowers/specs/2026-12-12-next-session-marker-names-design.md`

## Global Constraints

- 대상은 `plugins/spec-distill/` 아래뿐이다. `CHANGELOG.md` 의 지난 항목, `docs/` 아래 기록, 다른 플러그인은 건드리지 않는다.
- 이름 대응(정확한 글자)
  - 표지 `**다음 세션 줄 — ①/② 공통**` → `**다음 단계 줄**`
  - 「다음 세션 줄」 → 「다음 단계 줄」
  - 「다음 세션 명령」 → 「다음 단계 명령」
- 게이트 동작, 선택지 이름, 표지 아래 인용 줄 안의 지시 문장은 바꾸지 않는다.
- 테스트 파일 이름과 식별자(`nsl`, `NSL_MARK`, `MARK`, 함수 이름)는 그대로 둔다.
- 새 부재 락 · 문구 락을 더하지 않는다.
- 판 12.17.1 → 12.17.2. CHANGELOG 항목은 레포 꼴(`## [12.17.2] — 2026-12-12`)을 따르고, 옛 이름 → 새 이름 대응을 적는다.
- 셸 명령에 `LC_ALL` 을 붙이지 않는다. 한글 awk 락이 깨진다.
- 테스트는 shebang 셸로 돌린다(`bash <파일>` 이 아니라 `./<파일>` 또는 `python3 <파일>`). Bash 도구 셸은 zsh 다.
- 이 계획의 테스트 목록만 돌린다. 전체 스위트는 머지 전에 한 번 돈다(이 계획 밖).

## 유지 목록 — 「다음 세션」 이 남아도 되는 줄 (origin/main 959cee9ae 기준 줄 번호)

이 목록 밖에서 「다음 세션」 이 남으면 결함이다.

| 파일:줄 | 남기는 이유 |
|---|---|
| `README.md:84` · `README.md:106` | 나중 세션 일반(Law 3) |
| `skills/context-build/SKILL.md:623` 의 「기타 칸 「/new 후」 면 다음 세션이 읽는다.」 | 정말 새 세션. 같은 줄의 「다음 세션 줄의 지시」 는 바꾼다 |
| `skills/intent-sync/SKILL.md:1179` | 「/new 후」 갈래의 «다음 세션 첫 턴» 안내 |
| `skills/intent-sync/SKILL.md:177` 의 «다음 세션 첫 턴» 안내 이름 | Task 2 가 문장을 「/new 후」 로 좁히고, 안내 이름은 둔다 |
| `templates/interview-brief-template.md:39` | 나중 세션 일반 |
| `tests/test_brief_no_length_cap.sh:55` | 위 템플릿 문장을 문다 |
| `tests/test_brief_review_ng3.sh:175` · `tests/test_readme_sync.sh:30` | 주석, 나중 세션 일반 |
| `tests/test_conducting_reference.sh:149` · `:186` | 지휘 글에 새 세션 표현이 없음을 보는 금지 정규식 · 목록 |
| `tests/test_end_gates.sh:365` · `:366` · `:367` | context-build SKILL 623 의 「/new 후」 문장을 문다 |
| `tests/test_seed_at_path_handoff.sh:277` | 옛 README 문구 「다음 세션 첫 턴에 붙여넣는 메시지」 의 부재 |
| `tests/test_stage_prose_trim.sh:164` | 옛 제목 「다음 세션 줄 — 분해된 일 ①/② 공통」 의 부재 |
| `tests/test_handover_repairs.sh:50` | 옛 문장을 설명하는 단언 설명 문구 |
| `tests/test_conductor_ledger.py:1235` · `:1237` · `tests/test_roadmap_approval.py:24` | 옛 승인 줄 데이터(「① /compact 후 다음 세션 줄 (권장)」) |

부재 단언의 처리
- 지금 문구의 부재를 보는 단언은 표면과 함께 새 이름으로 옮긴다. 옮기지 않으면 공허해진다. 예: `test_request_framing_open.sh:127` 의 `'다음 세션 줄을 노출하지 않는다'`, `test_seed_at_path_handoff.sh:185`.
- 옛 문구의 부재를 보는 단언만 위 표대로 둔다.

## Review Focus

- **공허해진 부재 단언**: 표면만 새 이름으로 바뀌고 부재 단언의 글자가 옛 이름으로 남으면, 단언이 아무것도 막지 못한 채 GREEN 이 된다. Task 1 의 양성 대조와 마지막 「옛 이름 잔존 대조」 가 잡는다.
- **표지의 유일성**: 각 채택 파일에서 `**다음 단계 줄**` 단독 줄이 정확히 하나여야 한다. `test_next_session_command.sh` 가 잰다.
- **화면 안내 글자**: `[spec-distill] 다음 단계 줄을 만들 수 없다 — …` 이 네 곳에서 같아야 한다. finishing.md 두 곳, spec-review, roadmap-draft 이고, `test_next_session_command.sh:206` 이 문다.
- **유지 목록 줄을 건드림**: 한꺼번에 바꾸면 유지 목록의 데이터 픽스처(「① /compact 후 다음 세션 줄 (권장)」)까지 바뀐다. 그래서 바꾸기에서 그 파일:줄을 빼고, 마지막 대조로 확인한다.
- **긴 한글 줄의 Python 파싱**: `test_model_routing_docs.py` 를 고친 뒤 `python3 -c "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read())" <파일>` 로 파싱을 확인한다.

---

### Task 1: 이름 바꾸기 — 「다음 세션 줄」 · 「다음 세션 명령」 · 표지

**Files:**
- Modify(표면): `plugins/spec-distill/references/proceed-gate.md`, `references/epic-handoff.md`, `references/conducting-step-3.md`, `dependencies.md`, `README.md`, `skills/context-build/SKILL.md`, `skills/context-build/references/finishing.md`, `skills/intent-sync/SKILL.md`, `skills/roadmap-draft/SKILL.md`, `skills/spec-review/SKILL.md`
- Modify(테스트): `plugins/spec-distill/tests/` 의 `test_conducting_interview_stage.sh`, `test_conducting_reference.sh`(66행만), `test_decompose_surface.sh`, `test_end_gates.sh`, `test_entry_guidance.sh`, `test_epic_handoff.sh`, `test_model_routing_docs.py`, `test_next_session_command.sh`, `test_plain_gate_templates.sh`, `test_request_framing_open.sh`, `test_review_handoff_order.sh`, `test_roadmap_draft_skill.sh`, `test_seed_at_path_handoff.sh`

**Interfaces:**
- Produces: 표지 리터럴 `**다음 단계 줄**`, 정본 절 제목 `## 다음 단계 명령`, 화면 안내 머리 `[spec-distill] 다음 단계 줄을 만들 수 없다`. Task 2 · 3 은 이 이름을 쓴다.

- [ ] **Step 1: 바꾸기 전 기준 기록**

이 Task 의 테스트 목록을 돌려 지금의 통과 · 실패를 적어 둔다. 바꾼 뒤 새로 생긴 실패만 이 Task 의 책임이다.

```bash
cd plugins/spec-distill/tests
for t in test_conducting_interview_stage.sh test_conducting_reference.sh test_decompose_surface.sh test_end_gates.sh test_entry_guidance.sh test_epic_handoff.sh test_next_session_command.sh test_plain_gate_templates.sh test_request_framing_open.sh test_review_handoff_order.sh test_roadmap_draft_skill.sh test_seed_at_path_handoff.sh test_stage_prose_trim.sh test_handover_repairs.sh test_proceed_gate_adopters.sh test_compression_adopters.sh test_brief_review_entry.sh test_stale_terms.sh test_readme_sync.sh test_framing_raw_source.sh; do ./$t >/dev/null 2>&1; echo "$t rc=$?"; done > "$TMPDIR/ns-baseline.txt"
for t in test_model_routing_docs.py test_conductor_ledger.py test_roadmap_approval.py; do python3 $t >/dev/null 2>&1; echo "$t rc=$?"; done >> "$TMPDIR/ns-baseline.txt"
cat "$TMPDIR/ns-baseline.txt"
```

Expected: 파일마다 `rc=` 한 줄. 0 이 아닌 것은 기존 실패로 기록한다.

- [ ] **Step 2: 새 이름이 걸릴 부재 락 점검**

```bash
git grep -n "다음 단계 줄\|다음 단계 명령" -- plugins
```

Expected: 0건. 0건이 아니면 그 락의 뜻을 읽는다.
- 넘기는 줄을 지키는 락이면 이 Task 에서 함께 옮긴다.
- 다른 뜻을 지키는 락이면 멈추고 보고한다(설계 「확인」).

- [ ] **Step 3: 한꺼번에 바꾸기 — 유지 목록 줄 제외**

perl 로 바꾼다. 유지 목록의 파일:줄 가운데 「다음 세션 줄」 · 「다음 세션 명령」 이 든 줄은 빼고 바꾼다. 빼는 줄은 `test_stage_prose_trim.sh:164`, `test_handover_repairs.sh:50`, `test_conductor_ledger.py:1235,1237`, `test_roadmap_approval.py:24` 다.

표지 줄은 먼저 통째로 바꾼다. 그다음에 일반 이름을 바꾼다.

```bash
cd plugins/spec-distill
files=$(git grep -l "다음 세션 줄\|다음 세션 명령" -- . ':!CHANGELOG.md')
perl -CSD -Mutf8 -i -pe '
  BEGIN { %skip = map { $_ => 1 } qw(tests/test_stage_prose_trim.sh:164 tests/test_handover_repairs.sh:50 tests/test_conductor_ledger.py:1235 tests/test_conductor_ledger.py:1237 tests/test_roadmap_approval.py:24) }
  next if $skip{"$ARGV:$."};
  s/\*\*다음 세션 줄 — ①\/② 공통\*\*/**다음 단계 줄**/g;
  s/다음 세션 줄 — ①\\\/② 공통/다음 단계 줄/g;
  s/「다음 세션 줄 — ①\/② 공통」/「다음 단계 줄」/g;
  s/다음 세션 줄/다음 단계 줄/g;
  s/다음 세션 명령/다음 단계 명령/g;
} continue { close ARGV if eof;' $files
```

`$.` 가 파일마다 1부터 다시 세도록 `close ARGV if eof` 를 둔다. 이 경로는 `plugins/spec-distill` 기준 상대경로다.

- [ ] **Step 4: 남은 손질**

- `tests/test_review_handoff_order.sh:51` 의 주석 `(①·② 공통)` 을 지운다.
- 같은 파일 313행의 awk 정규식이 `/^\*\*다음 단계 줄\*\*/` 가 됐는지 본다. Step 3 의 둘째 치환이 맞췄어야 한다.
- `proceed-gate.md` 104행의 「단독 줄 `**다음 단계 줄**` 바로 아래의 인용 줄 하나다」 문장이 자연스럽게 읽히는지 본다.
- `proceed-gate.md` 179행의 「세 skill 의 「다음 단계 줄」 블록」 도 같게 본다.
- 조사가 어색한 문장만 다듬는다.

- [ ] **Step 5: 표지 · 파싱 확인**

```bash
cd plugins/spec-distill
for f in skills/intent-sync/SKILL.md skills/context-build/references/finishing.md skills/spec-review/SKILL.md; do printf '%s ' "$f"; grep -cx '\*\*다음 단계 줄\*\*' "$f"; done
python3 -c "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read())" tests/test_model_routing_docs.py && echo AST-OK
for f in tests/*.sh; do bash -n "$f" || echo "SYNTAX $f"; done
```

Expected: 세 파일이 각각 `1`, `AST-OK`, `SYNTAX` 줄 없음.

- [ ] **Step 6: 테스트 실행**

Step 1 의 명령을 `$TMPDIR/ns-after1.txt` 로 다시 돌리고 기준과 견준다.

```bash
diff "$TMPDIR/ns-baseline.txt" "$TMPDIR/ns-after1.txt" && echo SAME
```

Expected: `SAME`. 기존 실패는 그대로 실패여도 된다.

- [ ] **Step 7: 양성 대조 — 표지와 부재 단언에 이빨이 있는지**

변이 전에 바꾼 파일을 `cp` 로 `$TMPDIR` 에 떠 두고, 확인한 뒤 그 사본으로 되돌린다. 아직 커밋 전이라 `git checkout` 은 쓰지 않는다. 쓰면 이 Task 의 바꾼 것까지 지워진다.

1. `skills/spec-review/SKILL.md` 의 `**다음 단계 줄**` 을 `**다음 세션 줄**` 로 바꾼다. `./tests/test_next_session_command.sh` 가 RED 여야 한다. 확인한 뒤 되돌린다.
2. `skills/intent-sync/SKILL.md` 의 표지를 같게 바꾼다. `./tests/test_plain_gate_templates.sh` 가 RED 여야 한다. 확인한 뒤 되돌린다.
3. `skills/intent-sync/SKILL.md` 의 `### 호출 모양` 절 안(다음 `###` 제목 앞)에 `다음 단계 줄을 노출하지 않는다` 한 줄을 넣는다. `./tests/test_request_framing_open.sh` 의 127행 부재 단언이 RED 여야 한다(그 단언의 `$CALL` 은 `$RF` 파일의 `### 호출 모양` 절이다). 확인한 뒤 되돌린다.

마지막에 `cmp` 로 사본과 같은지 보고, `git diff --stat` 로 이 Task 의 바꾼 것만 남았는지 확인한다.

Expected: 세 변이 모두 RED, 복원 뒤 Step 6 과 같다.

- [ ] **Step 8: Commit**

```bash
git add -A plugins/spec-distill
git commit -m "fix(spec-distill): 다음 세션 줄을 다음 단계 줄로 — 표지 꼬리 ①/② 를 뗀다 (#381)"
```

---

### Task 2: seed 설명과 intent-sync 의 새 세션 전제

**Files:**
- Modify: `plugins/spec-distill/templates/interview-seed-template.md:4`
- Modify: `plugins/spec-distill/skills/context-build/references/seed-input.md:3`
- Modify: `plugins/spec-distill/templates/interview-seed-audit-template.md:11`
- Modify: `plugins/spec-distill/scripts/seed_body.py:6`(docstring)
- Modify: `plugins/spec-distill/README.md:13`
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md:177`(절차 6) · `:210`
- Test: `plugins/spec-distill/tests/test_framing_raw_source.sh:111,114,115,222`

**Interfaces:**
- Consumes: Task 1 의 이름 「다음 단계 줄」(audit 템플릿 · README 문장에 쓴다).

- [ ] **Step 1: 테스트를 새 문장으로 먼저 바꾼다**

`test_framing_raw_source.sh` 에서 다음을 바꾼다.

- 114행의 기대 문장: `'seed 는 다음 단계에 넘기는, 모델이 줄인 글이다. 사용자의 말은 기록 파일(audit)의 원자료다.'`
- 115행: `'다음 단계에 넘기는, 모델이 줄인 글**이다. 사용자의 말은 seed 옆 기록 파일(audit)의 원자료다.'`
- 222행 변이의 찾을 글: `'다음 단계에 넘기는, 모델이 줄인 글'`
- 111행 주석의 인용: 「다음 단계에 넘기는」

- [ ] **Step 2: RED 확인**

Run: `./plugins/spec-distill/tests/test_framing_raw_source.sh`
Expected: 114 · 115행 단언 FAIL. 표면은 아직 옛 문장이다.

- [ ] **Step 3: 표면 문장 바꾸기**

설계 대응표의 글자 그대로 바꾼다.

- seed 템플릿 4행: 「seed 는 다음 단계에 넘기는, 모델이 줄인 글이다.」
- `seed-input.md` 3행: 「**다음 단계에 넘기는, 모델이 줄인 글**이다」
- `seed_body.py` docstring: 「seed 는 다음 단계에 보내는 메시지이지 문서가 아니다」
- audit 템플릿 11행: 「다음 단계 줄 `/spec-distill:context-build @<seed 경로>` 이 가리키는 것은」
- README 13행: 「다음 단계 줄이 가리킬 요청 요약 파일(`intent-seed`)이 나옵니다.」
- intent-sync 210행: 「다음 세션이 이미 아는 것」 → 「다음 단계가 이미 아는 것」
- intent-sync 177–178행(절차 6) 문장
  - 새 문장: 「6. 진행 게이트에서 기타 칸 「/new 후」 를 고르면 «다음 세션 첫 턴» 안내에 워크트리 **절대경로**를 함께 낸다 — 다른 터미널에서 새 세션을 열 때 그 디렉토리에서 열어야 `/spec-distill:context-build @<seed 경로>` 가 그 파일을 찾는다.」
  - 줄바꿈은 원래 꼴을 따른다.

- [ ] **Step 4: GREEN 확인 · 변이 이빨**

Run: `./plugins/spec-distill/tests/test_framing_raw_source.sh`
Expected: 통과(Task 1 기준선의 이 파일 rc 와 같다). 222행의 변이 단언이 「변이 준비 실패」 를 내지 않아야 한다. 이 메시지가 나오면 찾을 글이 표면에 없다는 뜻이다.

`python3 -c "import ast; ast.parse(open('plugins/spec-distill/scripts/seed_body.py',encoding='utf-8').read())" && echo AST-OK`
Expected: `AST-OK`.

- [ ] **Step 5: 옛 이름 잔존 대조**

```bash
git grep -n "다음 세션" -- plugins/spec-distill ':!plugins/spec-distill/CHANGELOG.md'
```

Expected: 나온 줄이 모두 계획 맨 앞의 「유지 목록」 에 있다. 목록 밖 줄이 있으면 고치거나, 설계 기준으로 둘 이유를 PR 본문 목록에 적는다.

- [ ] **Step 6: Commit**

```bash
git add plugins/spec-distill
git commit -m "fix(spec-distill): seed 설명에서 다음 세션 전제를 걷어 낸다 (#381)"
```

---

### Task 3: 판 올림 · CHANGELOG

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(`"version": "12.17.2"`)
- Modify: `plugins/spec-distill/CHANGELOG.md`(맨 위에 새 항목)
- 판 문자열은 `plugin.json` 한 곳뿐이다(959cee9ae 실측).

- [ ] **Step 1: 판 · 항목 쓰기**

CHANGELOG 새 항목은 이 꼴이다.

```markdown
## [12.17.2] — 2026-12-12

호출 이름(slash 명령 · skill 이름)은 그대로다. 게이트 동작도 그대로다.

### Fixed
- 넘기는 줄의 이름을 「다음 세션 줄」 에서 「다음 단계 줄」 로, 정본 절을 `## 다음 세션 명령` 에서 `## 다음 단계 명령` 으로 바꿨다. 표지는 `**다음 세션 줄 — ①/② 공통**` 에서 `**다음 단계 줄**` 이다. 기본은 같은 세션에서 이어 가므로 「다음 세션」 이 틀린 전제를 실었다. 지난 항목의 「다음 세션 줄」 은 이 줄이다.
- 줄을 만들 수 없을 때의 화면 안내가 「다음 단계 줄을 만들 수 없다」 로 바뀌었다.
- seed 설명을 「다음 세션의 첫 턴에 넘기는 글」 에서 「다음 단계에 넘기는 글」 로 고쳤다. 요청 정리의 새 세션 위치 안내는 기타 칸 「/new 후」 를 골랐을 때만 붙는다.
```

- [ ] **Step 2: 판 · CHANGELOG 락 실행**

Run: `./shared/tests/test_changelog_integrity.sh`
Expected: 통과. 이 락은 새 머리가 바로 다음 판이고 plugin.json 과 같은지 본다.

Run: `cd plugins/spec-distill/tests && python3 test_review_hook_removed.py`
Expected: 기준선과 같은 결과. 새 CHANGELOG 항목은 면제 자리지만 확인한다.

- [ ] **Step 3: Commit**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 12.17.2 — 다음 단계 줄 이름 (#381)"
```
