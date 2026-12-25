# 근본 해결 우선 — PR 2(설계와 구현의 글) 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> 2026-12-25 에 사용자가 이 계획대로 이 세션이 직접 구현하는 것을 승인했다. 앞 조건이던 PR(#524 · #525 · #526 · #534 · #536 · #538)은 모두 머지됐고, #550 까지 든 `main`(6edf280f0)에서 자리를 다시 봤다. #548 이 같은 문단 몇 곳을 고치는 중이고, 기다리지 않고 시작해 나중에 충돌을 푸는 것도 사용자가 정했다.

**Goal:** 고치는 일의 설계와 구현이 처음부터 근본 원인을 찾아 없애는 안을 먼저 보고, 그 안이 요청 범위를 넘으면 사용자에게 묻게 한다.

**Architecture:** 이미 읽는 글에 한두 문장씩 싣는다. 설계를 여는 글 세 곳이 문장 D 를, 구현을 여는 글 네 곳이 문장 B 를, 설계 리뷰 프로필의 두 항목이 같은 기준을 싣는다. 새 파일 · 훅 · 스크립트는 없다.

**Tech Stack:** Markdown(모델이 읽는 글), bash 3.2, `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-23-consumer-principles-design.md` — §4 · AC11 · AC12 · AC13 과, 두 PR 에 걸리는 AC14 · AC15.

## Global Constraints

- 새 reference 파일 · 훅 · 스크립트가 없고, 소비 레포에 까는 틀을 고치지 않는다(AC14).
- 문장은 「고치는 일이면」 · 「버그나 테스트 실패를 고칠 때는」 조건으로 시작한다. 새로 만드는 일에는 서지 않는다.
- 묻는 때는 근본 해결이 **요청 범위를 넘을 때만**이다. 범위 안이면 묻지 않고 근본 해결로 간다. 계획만 바꾸면 되는 일은 지금의 계획 바꾸기 절차로 간다.
- 넘김 줄 · 다음 단계 줄 · 지휘 틀은 꺾쇠를 치환할 자리표로 읽고, 한 줄 인라인 코드에 실린다. 새 문장에 역따옴표와 꺾쇠를 쓰지 않는다.
- 화면 글의 모양이나 고정 문구를 새로 정하지 않는다.
- 판은 브랜치에서 올리지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다(#525 의 규칙).
- 테스트를 고치기 전에 `docs/testing.md`, 플러그인 글을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다. 글자 확인은 문장 전체가 아니라 뜻을 싣는 짧은 낱말을 문다.
- Task 2 의 리뷰어 규칙 확인은 보안 갈래다. 변이 전에 커밋하고, 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)이 빨강인지와 변이 없는 판이 초록인지를 본다.

**문장 D — 설계를 여는 글(글자 그대로)**

> 고치는 일이면 근본 원인과 그것을 없애는 안을 먼저 적는다. 더 작은 안을 고르면 남는 실패를 적는다. 근본 해결이 요청 범위를 넘으면 멈추고, 원인과 근본 해결안을 보이고 어디까지 할지 묻는다.

**문장 B — 구현을 여는 글(글자 그대로)**

> 버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. 근본 해결이 승인된 요청의 범위를 넘으면 고치지 않고 멈춰, 원인과 근본 해결안을 보이고 묻는다. 요청 안에서 계획만 바꾸면 되는 일은 계획을 바꾸는 지금의 절차로 간다. 고치는 일을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다.

**문장 B′ — 담당자에게 보내는 틀 둘(글자 그대로)**

> 버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. 근본 해결이 승인된 요청의 범위를 넘으면 고치지 않고 멈춰, 원인과 근본 해결안을 요약에 적어 돌려보낸다. 계획에 있어도 사용자가 뒤에 뺀 수정은 하지 않는다. 요청 안에서 계획만 바꾸면 되는 일은 계획을 바꾸는 지금의 절차로 간다. qg 지적을 돌려받아 고치는 중이면 멈추지 않고, 범위를 넘는 지적은 「손대지 않음」 과 사유로 적고 나머지를 계속한다. 고치는 일을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다.

B′ 가 B 와 다른 까닭은 셋이다. 담당자는 사람에게 직접 묻지 않는다. 같은 틀로 qg 지적도 돌려보내므로 AC10 과 부딪치지 않게 예외를 함께 적는다. 담당자는 새로 보내므로 승인 뒤 사용자가 좁힌 범위를 모른다. 구현 agent 틀에는 「사용자가 정한 말」 칸을 두고, team 틀에서는 과제의 결정 기록이 그 말을 싣는다.

끝 문장과 사용자가 뒤에 뺀 수정 문장, 그 칸은 2026-12-26 qg 리뷰의 지적으로 더했다.

## Review Focus

1. 새 기능을 만드는 설계에 문장 D 가 서서 있지도 않은 「근본 원인」 을 적게 한다 → 조건 「고치는 일이면」 이 문장 맨 앞에 있어야 한다(Task 1 의 확인).
2. 담당자가 qg 지적을 고치다가 범위를 넘는다고 멈춰 나머지 지적까지 멎는다 → B′ 의 예외가 두 틀에 다 있어야 한다(Task 1 의 확인).
3. `subagent-driven-development` 는 계획의 빈 곳을 스스로 정하고 멈추지 말라고 한다. 범위를 넘는 수정까지 스스로 정한다 → 「고치지 않고 멈춰」 가 구현을 여는 네 곳에 다 있어야 한다(Task 1 의 확인).
4. 설계 리뷰가 근본 해결안을 과하다며 증상만 막는 안으로 줄이라고 한다 → `overdesign` 의 「자르지 않는 것」 에 선다(Task 2 의 확인).
5. 거꾸로 근본 해결이라는 이름만 붙이면 과한 설계도 줄이지 못한다 → 같은 원인을 없애는 더 단순한 안은 지금처럼 권한다는 말이 함께 있어야 한다(Task 2 의 확인).

## File Structure

| 파일 | 바꾸는 것 | 과제 |
|---|---|---|
| `plugins/spec-distill/references/brief-handoff.md` | 「brainstorming 지시」 절에 D · B | 1 |
| `plugins/spec-distill/references/epic-handoff.md` | 넘김 줄 둘(묶음 · team)에 D | 1 |
| `plugins/spec-distill/references/conductor-dispatch.md` | 구현 agent 틀 · team 틀에 B′ | 1 |
| `plugins/spec-distill/skills/spec-review/SKILL.md` | 다음 단계 줄에 B | 1 |
| `plugins/spec-distill/references/docreview-profiles/design-doc.md` | `problem_definition` · `overdesign` | 2 |
| `plugins/spec-distill/CHANGELOG.md` · `README.md` | 달라진 것 | 3 |

---

### Task 0: 자리를 다시 맞춘다

**Files:** 이 계획 파일만

- [ ] **Step 1: PR 넷이 모두 머지됐는지 본다**

Run: `for n in 524 525 526 534; do gh pr view $n --json number,state -q '"#\(.number) \(.state)"'; done`
Expected: 넷 다 `MERGED`. 하나라도 `OPEN` 이면 멈추고 사용자에게 알린다.

- [ ] **Step 2: 브랜치를 최신 기본 브랜치에 맞추고, 다섯 파일을 예약했거나 고치는 다른 에픽 · PR 을 다시 잰다**

진행 중인 것이 같은 문단을 고치면 멈추고 알린다. 다른 문단이면 PR 본문에 적고 간다.

- [ ] **Step 3: 아래 자리가 그대로인지 본다**

| 자리 | 찾는 글 |
|---|---|
| `brief-handoff.md` 의 지시 문장 수 | `test_review_handoff_order.sh` 의 문장 수 확인이 `19` 다 |
| `epic-handoff.md` 의 두 줄 | `레포 설정에서 읽게 설계한다. 여러 산출물 · 상태가` 가 줄마다 한 번 |
| `conductor-dispatch.md` 의 두 틀 | `### 구현 agent` 의 `미리 받은 답:` 줄, team 틀의 `구현 걸음이면:` 줄 |
| `spec-review/SKILL.md` | `**다음 단계 줄**` 아래의 `계획에 없는 AC 는 계획에 더한다. 고른 실행 방식의` |
| `design-doc.md` | `problem_definition` 불릿 한 줄, `### 자르지 않는 것` 절 |

달라졌으면 이 계획을 고쳐 커밋한다. 뜻이 달라졌으면 멈추고 사용자에게 알린다.

---

### Task 1: 설계와 구현을 여는 글

**AC:** AC11 · AC12

**Files:**
- Modify: `plugins/spec-distill/references/brief-handoff.md` · `epic-handoff.md` · `conductor-dispatch.md`
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md`(다음 단계 줄)
- Test: `plugins/spec-distill/tests/test_end_gates.sh` · `test_epic_handoff.sh` · `test_conductor_dispatch_reference.sh` · `test_review_handoff_order.sh`

**Interfaces:**
- Produces: 문장 D · B · B′(위 「글자 그대로」). Task 3 의 README 줄이 뜻만 옮긴다.

- [ ] **Step 1: 설계를 여는 글의 확인을 쓴다**

`test_end_gates.sh` 의 「있는 것 먼저」 확인 곁에 둔다. `$BSS`(brief 지시 절) · `$EL`(에픽 넘김 줄)은 이미 있다. team 넘김 줄은 같은 `nsl` 로 `**team 형식 넘김 줄**` 아래에서 뜬다.

```bash
TL="$(nsl "$EH" '**team 형식 넘김 줄**')"
for lit in '고치는 일이면 근본 원인과 그것을 없애는 안을 먼저' '남는 실패를 적는다' '요청 범위를 넘으면 멈추고'; do
  assert_contains "$BSS" "$lit" "근본 해결: brief 지시 절 — $lit"
  assert_contains "$EL" "$lit" "근본 해결: 에픽 넘김 줄 — $lit"
  assert_contains "$TL" "$lit" "근본 해결: team 넘김 줄 — $lit"
done
```

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_end_gates.sh | grep '근본 해결'`
Expected: 아홉 줄 모두 ✗

- [ ] **Step 3: 문장 D 를 세 곳에 싣는다**

- `brief-handoff.md`: 「설계문서에 ## 있는 것 검토 절(…」 불릿 바로 다음에 새 불릿 하나.
- `epic-handoff.md`: 두 줄 모두 `레포 설정에서 읽게 설계한다.` 와 `여러 산출물 · 상태가` 사이.

- [ ] **Step 4: 통과를 본다** — 같은 명령, 아홉 줄 모두 ✓

- [ ] **Step 5: 구현을 여는 글의 확인을 쓴다**

`test_conductor_dispatch_reference.sh`(틀 둘)와 `test_end_gates.sh`(brief 지시 절 · spec-review 다음 단계 줄)에 둔다.

```bash
# test_conductor_dispatch_reference.sh — $TPL 은 이미 있다
for t in '### 구현 agent' '### team 형식 — 계획 · 구현 담당자'; do
  blk="$(printf '%s\n' "$TPL" | awk -v h="$t" '$0==h{f=1;next} f&&/^### /{exit} f')"
  for lit in 'superpowers:systematic-debugging 으로 원인을 먼저' '승인된 요청의 범위를 넘으면 고치지 않고 멈춰' '요약에 적어 돌려보낸다' \
             'qg 지적을 돌려받아 고치는 중이면 멈추지 않고'; do
    assert_contains "$blk" "$lit" "근본 해결: ${t} 틀 — $lit"
  done
done
```

```bash
# test_end_gates.sh
RL="$(nsl "$SD/skills/spec-review/SKILL.md" '**다음 단계 줄**')"
for lit in 'superpowers:systematic-debugging 으로 원인을 먼저' '승인된 요청의 범위를 넘으면 고치지 않고 멈춰' '계획을 바꾸는 지금의 절차로'; do
  assert_contains "$BSS" "$lit" "근본 해결: brief 지시 절 — $lit"
  assert_contains "$RL" "$lit" "근본 해결: spec-review 다음 단계 줄 — $lit"
done
```

- [ ] **Step 6: 실패를 본다** — 두 파일을 돌려 새 확인 열넷이 ✗ 인지 본다

- [ ] **Step 7: 문장 B · B′ 를 네 곳에 싣는다**

- `brief-handoff.md`: 「고른 실행 방식의 마지막 전체 리뷰에」 불릿 바로 앞에 새 불릿(B).
- `spec-review/SKILL.md`: 다음 단계 줄의 `계획에 없는 AC 는 계획에 더한다.` 와 `고른 실행 방식의` 사이(B).
- `conductor-dispatch.md`: `### 구현 agent` 틀은 `미리 받은 답:` 줄 다음에 새 줄(B′). team 틀은 `구현 걸음이면:` 줄의 앞머리(B′) — 계획 걸음에는 서지 않는다.

- [ ] **Step 8: 문장 수를 세는 확인을 맞춘다**

`test_review_handoff_order.sh` 의 brainstorming 지시 문장이 19 에서 21 로 는다. D 는 일곱째, B 는 열아홉째다.

- `want_bs.txt` 에 두 문장을 그 자리에 넣는다.
- `want_bs_words.txt` 의 일곱째에 `남는 실패를 적는다`, 열아홉째에 `systematic-debugging` 을 넣는다.
- 기대 수 `19` 세 곳(문장 수 · 차례 대조 · 양성 대조)을 `21` 로 고치고, 번호를 든 주석을 맞춘다.

- [ ] **Step 9: 관련 테스트를 돌린다**

Run: `for t in test_end_gates test_epic_handoff test_conductor_dispatch_reference test_review_handoff_order test_conducting_interview_stage test_handover_repairs test_plain_gate_templates test_conducting_loop test_conducting_reference test_decompose_surface test_entry_guidance test_parallel_recommend_docs test_epic_conductor_skill test_qg_review_reference test_reviewing_spec_disclosure test_reviewing_spec_residue test_proceed_gate_adopters test_stage_read_budget; do bash plugins/spec-distill/tests/$t.sh >/dev/null 2>&1 && echo "ok $t" || echo "FAIL $t"; done; python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py plugins/spec-distill/tests/test_walk_docs.py`
Expected: `FAIL` 이 없고 unittest 가 `OK`

- [ ] **Step 10: 커밋**

```bash
git add plugins/spec-distill
git commit -m "feat(spec-distill): 설계와 구현을 여는 글이 근본 원인을 먼저 보게 한다"
```

---

### Task 2: 설계 리뷰 프로필

**AC:** AC13

**Files:**
- Modify: `plugins/spec-distill/references/docreview-profiles/design-doc.md`
- Test: `plugins/spec-distill/tests/test_overdesign_rubric.sh`

- [ ] **Step 1: 확인을 쓴다**

`$DB` 는 프로필 본문이고 이미 있다. 항목 창 안에서만 재려고 `problem_definition` 불릿 한 줄과 「자르지 않는 것」 절을 따로 뜬다.

```bash
PD="$(printf '%s\n' "$DB" | grep -m1 '^- `problem_definition`')"
KEEP="$(printf '%s\n' "$DB" | awk '$0=="### 자르지 않는 것"{f=1;next} f&&/^#/{exit} f')"
has "$PD" '근본 원인을 없애는가' "AC13: problem_definition 이 근본 원인을 없애는지 본다"
has "$PD" '남는 실패와 그 안을 고른 이유' "AC13: 없애지 않는 안이면 남는 실패와 이유를 본다"
has "$KEEP" '증상만 막는 안으로 줄이라고 권하지 않는다' "AC13: overdesign 이 근본 해결안을 줄이지 않는다"
has "$KEEP" '같은 원인을 없애는 더 단순한 안은' "AC13: 더 단순한 근본 해결안은 지금처럼 권한다"
```

- [ ] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_overdesign_rubric.sh | grep AC13` 의 네 줄이 ✗

- [ ] **Step 3: 글을 고친다**

- `problem_definition` 불릿 끝에: `고치는 일의 설계가 그 근본 원인을 없애는가. 없애지 않는 안이면 남는 실패와 그 안을 고른 이유가 적혀 있는가.`
- `### 자르지 않는 것` 에 불릿 하나: `근본 원인을 없애는 안을 증상만 막는 안으로 줄이라고 권하지 않는다. 같은 원인을 없애는 더 단순한 안은 지금처럼 권한다.`

`layer1` · `must_catch` 줄은 고치지 않는다.

- [ ] **Step 4: 통과를 보고 커밋한다**

```bash
git add plugins/spec-distill
git commit -m "feat(spec-distill): 설계 리뷰가 근본 원인을 없애는지 본다"
```

- [ ] **Step 5: 변이 넷과 양성 대조**

사본에서 하나씩 돌리고 되돌린다: 두 글을 지움 · 「권하지 않는다」 를 「권한다」 로 뒤집음 · `problem_definition` 의 새 문장을 다른 항목으로 옮김 · `must_catch` 에 `overdesign` 을 더함(`test_distortion_devices.sh` · `test_handoff_design_mode.sh` 가 잡는다). 모두 빨강, 변이 없는 판은 초록이어야 한다. 결과를 한 줄씩 적는다.

- [ ] **Step 6: 프로필을 읽는 테스트를 돌린다**

Run: `for t in test_design_profile_source test_dispatch_profile_inline test_distortion_devices test_handoff_design_mode test_overdesign_rubric test_brief_review_ng3; do bash plugins/spec-distill/tests/$t.sh >/dev/null 2>&1 && echo "ok $t" || echo "FAIL $t"; done; for t in test_docreview_profile_schema test_docreview_profiles test_docreview_codex; do bash shared/tests/$t.sh >/dev/null 2>&1 && echo "ok $t" || echo "FAIL $t"; done`
Expected: `FAIL` 없음

---

### Task 3: 알림 글과 마무리

**AC:** AC14 · AC15

**Files:**
- Modify: `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`
- Modify: `docs/superpowers/specs/2026-12-23-consumer-principles-design.md`(`## 미룸` 표의 첫 행에 이 PR 을 적는다)

- [ ] **Step 1: `CHANGELOG.md` 의 `## [Unreleased]` 에 쓰는 사람이 겪는 변화를 적는다** — 고치는 일의 설계는 근본 원인부터 적는다 · 범위를 넘으면 묻는다 · 설계 리뷰가 그것을 본다
- [ ] **Step 2: `README.md` 의 「P8 (재사용) — 있는 것 먼저」 줄 곁에 근본 해결을 먼저 본다는 줄을 더한다**
- [ ] **Step 3: AC14 를 확인한다**

Run: `git diff --name-status origin/main...HEAD | grep '^A'`
Expected: 이 계획 파일 한 줄뿐

- [ ] **Step 4: `test_changelog_integrity.sh` · `test_version_bump_merge.sh` 를 돌리고 커밋한다**
- [ ] **Step 5: 마지막 전체 리뷰**

새 리뷰어에게 AC11 · AC12 · AC13 · AC14 · AC15 를 AC 마다 한 줄(`AC11: 구현됨 — 근거`)로 보고하게 한다. Review Focus 다섯도 묻는다.

- [ ] **Step 6: push · PR · qg**

새 테스트 실패가 없고 마지막 리뷰에 막는 지적이 없으면 묻지 않고 push · PR · qg 와 설계 범위 안의 고침까지 한다(사용자 승인 2026-12-25). 범위를 넘는 지적이 나오면 멈추고 묻는다. 머지는 따로 묻는다. 전체 테스트는 #540 이 머지된 뒤, 머지 순서를 맡은 세션과 맞춰 돌린다.

## 모의 실행

2026-12-24 에 #526 브랜치의 사본에서 Task 1 · 2 의 글과 확인을 그대로 넣어 돌렸다. 새 확인은 글을 고치기 전에 모두 실패했고 고친 뒤 모두 통과했다. 두 과제의 관련 테스트도 실패가 없었다. 변이(Task 2 Step 5)는 돌리지 않았다. #524 · #525 · #534 의 변경은 그 사본에 없다. 2026-12-25 에 #524 까지 든 `main`(8cac64e43)과 #526 · #534 의 끝에서 자리가 그대로인지만 다시 봤다.

## 정한 것과 까닭

- **「공통 지시」 절에는 싣지 않는다.** `brief-handoff.md` 의 그 절은 brainstorming 이 아닌 다음 단계를 골랐을 때 쓴다. AC11 이 설계를 여는 글을 셋으로 정했다.
- **에픽 넘김 줄에 문장 B 를 싣지 않는다.** 그 줄로 시작한 설계도 spec-review 를 거치고, 구현을 여는 글은 거기서 나오는 다음 단계 줄이나 지휘 틀이다. AC12 의 네 곳이 그것이다.
- **모델이 따르는지는 재지 않는다.** 글자 확인은 문장이 빠지거나 뒤집힌 것만 잡는다. 여러 단계를 잇는 흐름이라 `docs/testing.md` 의 평가 케이스 대상이 아니다.
- **과제가 셋인 까닭.** 여는 글은 같은 테스트 파일을 함께 고쳐 한 과제로 묶었고, 리뷰 프로필은 보안 갈래의 확인이라 나눴다.
