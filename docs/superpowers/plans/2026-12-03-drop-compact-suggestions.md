# `/compact` 권유 걷어내기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec-distill 의 어느 표면도 `/compact` 를 권하지 않게 하고, 모든 넘김 게이트를 「이어 가는 게이트」(선택지 셋 · 승인하면 같은 턴에 다음 skill) 하나의 꼴로 만든다.

**Architecture:** 정본 `references/proceed-gate.md` 에서 압축 게이트(선택지 넷) 꼴을 지우고 이어 가는 게이트를 Step B 의 기본 꼴로 올린 뒤, 세 채택자(intent-sync · context-build · spec-review)와 지휘자 지시서를 그 꼴에 맞춘다. 사라지는 꼴과 번호(①–④)를 전제한 문장은 찾아 바꾸기로 쓸고, 부재 락 + 양성 짝으로 잠근다.

**Tech Stack:** 마크다운 지시문(SKILL.md · references), bash 셸 테스트, python unittest, `tools/suite/run-all.sh`.

**Spec:** `docs/superpowers/specs/2026-12-03-drop-compact-suggestions-design.md` (커밋 d9aefb661). 실행자는 계획과 설계문서를 함께 읽는다 — 각 과제의 문장 단위 변경은 설계 1–8 절에 있다.

## Global Constraints

- 사용자 결정: B1 `/compact` 권유를 모두 뺀다 · B2 spec 리뷰 → 지휘자는 같은 턴에 지휘자를 부른다 · B3 압축 게이트 꼴을 정본에서 지운다 · D2.1/D4.9 로드맵 잡기 나누지 않은 일의 끝 안내에서 「새 세션 · `/new`」 까지 지운다.
- 이어 가는 게이트의 선택지 셋: 「이어서 <다음 단계> (권장)」 · 「수정 필요」 · 「멈춤」. 둘째 질문이 뜨면 첫 이름은 「이어서 다음 단계로 (권장)」(context-build 는 「확정하고 이어서 다음 단계로 (권장)」).
- 「이어서」 의 내줌 문구: 「다음 단계가 문서보다 이 대화에 기대 돌 수 있다」(자리마다 다음 단계 이름으로 바꿔 쓴다). 「자동 압축」 이라는 말은 내줌 문구에 쓰지 않는다(AC9).
- 기타 칸: 「`/new` 후」 는 남는다(고유 단계 → `/new` 와 다음 세션 줄 두 줄 · 따로 입력 안내 · 위치 → 턴 종료, 가드 2). 「여기서 계속」 은 「이어서」 로 읽는다. 맥락 압축을 뜻하는 말은 불분명한 말로 보고 다시 묻는다 — 이 규칙 문장에 슬래시 명령 글자를 쓰지 않는다.
- 가드 2 새 이름: 「명령 노출 뒤 조기 진행 금지」. 앵커 번호 AC19 는 그대로.
- 남기는 회복 규칙: 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」 · 「압축 뒤 다시 부른 경우」 · 「끊김 · 압축 뒤」. intent-sync 의 seed 「압축」(`references/compression.md`)은 손대지 않는다.
- 판: spec-distill minor 올림(머지 시점 기본 브랜치 판 기준 — 계획을 쓸 때 12.1.1 → 12.2.0, 머지 직전 기본 브랜치 12.5.1 → 12.6.0). `shared/docreview/references/reviewing-document.md` 를 싣는 플러그인은 spec-distill 하나뿐이다(2026-12-03 `git ls-files -s` 실측) — 다른 플러그인 판은 올리지 않는다.
- 사람에게 쓰는 글: 추천은 첫 자리 + 「(권장)」, 설명은 「얻음 · 내줌」(`shared/style/plain-language.md`).
- 테스트: `docs/testing.md`. 사라지는 동작을 무는 확인은 지우지 않고 부재 확인으로 뒤집고 양성 짝을 둔다. 확인을 지워야 하면 멈추고 「지우기 · 합치기 · 줄이기」 표로 사용자 승인을 받는다.
- 커밋: Conventional Commits, 설명은 한국어(`fix(spec-distill): …`), 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- 셸 테스트는 각 과제에서 그 파일만 돌린다. 전체 스위트(`bash tools/suite/run-all.sh`)는 Task 9 에서 한 번 — 동시에 두 스위트를 돌리지 않는다. 새 셸 테스트 파일을 만들면 `chmod +x` 후 모드 100755 를 확인한다.

## Review Focus

1. **기타 칸에 맥락 압축을 뜻하는 말을 적은 사용자** — 「`/new` 후」 처럼 두 줄을 내지 않고 다시 묻는다. → Task 1 의 정본 확인에 고정.
2. **지휘 세션 없이 부른 로드맵 에픽에서 커밋 펜스가 `REFUSED`** — 지휘자를 부르지 않고 사유 · 지휘자 줄 · 손 커밋 경로 · 위치를 보인다(지휘자는 커밋되지 않은 설계문서를 못 본다). → Task 4.
3. **하나짜리 brief 의 커밋 펜스가 커밋하지 못함** — 멈추지 않고 «미커밋 — <사유>» 와 손 커밋 목록을 적은 채 brainstorming 을 부른다. → Task 3.
4. **둘째 질문(다른 다음 단계 제안)이 뜬 호출** — 첫 이름이 단계를 가리키지 않고, 이어서를 고르면 둘째 질문에서 고른 단계를 같은 턴에 부른다. → Task 1 · 2 · 3.
5. **Skill 도구가 다음 skill 을 찾지 못하거나 거부** — 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다(설명만 하고 끝내면 polite stop). → Task 1(정본 문장 유지 확인) · Task 4.

---

### Task 1: 정본 — 압축 게이트 꼴 지우기 · 이어 가는 게이트를 기본 꼴로

**Files:**
- Modify: `plugins/spec-distill/references/proceed-gate.md` (설계 1 전부)
- Modify: `shared/tests/fixtures/ask-sites.tsv` 48행(정본 Step B 앵커)
- Test: `plugins/spec-distill/tests/test_proceed_gate_adopters.sh` · `tests/test_plain_gate_templates.sh` · `tests/test_next_session_command.sh` · `shared/tests/test_ask_recommendation.sh`

**Interfaces:**
- Produces: 정본 문면 — 넘김 표 칸 「넘김 | 게이트 주인 | 게이트 꼴」, 꼴 값은 「이어 가는 게이트」 · 「게이트 아님 — 로드맵 잡기의 머지 뒤 끝 줄이 정한다」 뿐. 이어 가는 게이트 문단이 「수정 필요」(후속 질문으로 갈라진다) · 「멈춤」(상태를 보존하고 끝낸다)을 정의한다. 가드 2 제목 「### 가드 2 — 명령 노출 뒤 조기 진행 금지 (AC19)」. Task 2–4 의 채택자는 이 이름들을 가리킨다.

- [ ] **Step 1: 테스트를 새 계약으로 고친다 (실패를 먼저 본다)**
  - `test_proceed_gate_adopters.sh`: 넘김 표 파서를 세 칸(넘김 · 주인 · 꼴)으로 바꾼다. 압축 게이트 행 분기(`/compact … (권장)` · `턴 종료(STOP)` 를 표면에서 찾던 갈래)를 부재 확인으로 뒤집는다 — 「정본 넘김 표에 `/compact` 칸이 없고 꼴 값에 「압축 게이트」 가 없다」(AC2). 양성 짝: 「꼴 값이 「이어 가는 게이트」 인 행이 다섯 · 「게이트 아님」 이 하나」. 역방향 이름 대조(284–296행)에서 이름 「다음 단계로」 하나만 표 행 대조에서 뺀다. 짝 확인: 각 주인 표면에서 「이어서 다음 단계로 (권장)」 이 나오는 줄이 둘째 질문 문단(머리글 「다음 단계 갈래」 를 담은 문단) 안에만 있다.
  - 정본 확인 추가(같은 파일): 정본에 「이어서 다음 단계로 (권장)」 이 있다(AC3) · 「이 꼴에는 둘째 질문이 없다」 가 없다 · 가드 2 제목이 새 이름이다 · 기타 칸 문단에 「`/new` 후」 가 있고 「불분명」 과 「다시 묻는다」 가 같은 문단에 있다(Review Focus 1) · 「부르지 않고 사유 한 줄」 이 있다(Review Focus 5) · 이어 가는 게이트 문단에 「후속 질문」 과 「상태를 보존」 이 있다.
  - `test_plain_gate_templates.sh`: 126행 「선택지 넷의 설명은 위 표의 얻음 · 내줌 꼴이다」 확인을 새 문장(「선택지 셋의 설명은 얻음 · 내줌 꼴이다」)으로 바꾼다. 대상 파일 목록의 `conducting-resume.md` 는 Task 5 몫 — 지금 건드리지 않는다.
  - `test_next_session_command.sh`: 규칙 1 확인을 「첫 줄은 `/new`」 · 「`/new` 뒤 텍스트는 세션 이름」 으로 바꾸고, 「기타 칸 「`/new` 후」 가 두 줄 노출 + 턴 종료」 확인(AC8)을 정본에 둔다.
  - `shared/tests/fixtures/ask-sites.tsv` 48행: 앵커를 이어 가는 게이트 문단 머리 「**이어 가는 게이트 — 선택지 셋.**」 으로 옮기고 설명 수를 4 → 3 으로 바꾼다(끝 앵커는 그 문단의 「멈춤」 설명 끝 문구).
- [ ] **Step 2: 돌려서 실패를 본다**
  Run: `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh; bash plugins/spec-distill/tests/test_plain_gate_templates.sh; bash plugins/spec-distill/tests/test_next_session_command.sh; bash shared/tests/test_ask_recommendation.sh`
  Expected: 새로 쓴 정본 확인들이 ✗ (정본이 아직 옛 꼴).
- [ ] **Step 3: 정본을 고친다** — 설계 1 의 항목을 그대로: 넘김 표 칸 · 압축 게이트 표 삭제 · 이어 가는 게이트 문단을 Step B 기본 꼴로(③ · ④ 동작 정의를 옮긴다) · 내줌 문구 · 둘째 질문 허용 · 기타 칸 · 「기타 칸 — 여기서 계속」 문단 삭제 · `## 다음 세션 명령` 규칙 1 과 그 아래 「①/② 가 노출하는 …」 · 「①·② 서술은 …」 문장 · 가드 1 · 2 · 「지휘자 아래」 의 두 구절 · 재결정 규약 · 「검증」 절 앵커 목록. 정본 파일 안의 「①」–「④」 · 「넷 대신」 · 「네 옵션」 은 설계 1 의 찾아 바꾸기 규칙대로 모두 이름으로 바꾸거나 지운다. 「다음 세션 줄 — ①/② 공통」 표지 이름은 그대로 둔다(Task 2 에서 정한다).
- [ ] **Step 4: 정본 확인이 통과하는지 본다**
  같은 명령. Expected: 정본 확인 · plain_gate · next_session_command · ask_recommendation 의 정본 행이 통과. **채택자 행(intent-sync · context-build · spec-review 의 표 ↔ 표면 대조)은 아직 ✗ 다** — Task 2–4 가 하나씩 녹인다. 남은 ✗ 가 채택자 행뿐인지 출력에서 확인하고 그 목록을 커밋 메시지 본문에 적는다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 정본에서 압축 게이트 꼴을 지우고 이어 가는 게이트를 기본 꼴로`

### Task 2: 의도 맞추기 끝 (intent-sync)

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` (설계 2)
- Modify: `shared/tests/fixtures/ask-sites.tsv` 102행
- Test: `plugins/spec-distill/tests/test_seed_at_path_handoff.sh` · `tests/test_request_framing_open.sh` · `tests/test_proceed_gate_adopters.sh`

**Interfaces:**
- Consumes: Task 1 의 정본 이름(이어 가는 게이트 · 「수정 필요」 · 「멈춤」 · 가드 2 새 이름).
- Produces: 「다음 세션 줄 — ①/② 공통」 표지를 그대로 쓸지의 결정 — 기본은 **그대로 둔다**(정본 `## 다음 세션 명령` 마지막 문단과 채택자 락이 이 글자를 찾는다). Task 3 · 4 도 같은 표지를 쓴다.

- [ ] **Step 1: 테스트를 고친다** — `test_seed_at_path_handoff.sh` · `test_request_framing_open.sh` 에서 압축 게이트(「/compact 후 다음 단계로 (권장)」 · 둘째 질문 = 압축 게이트) 확인을 부재로 뒤집고, 양성 짝으로 「둘째 질문이 떠도 선택지 셋이고 첫 이름이 「이어서 다음 단계로 (권장)」」 · 「이어서를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계를 부른다」 를 확인한다(AC3 · AC4 · Review Focus 4). 「수정 필요」 서술에 원장 열기(`ledger-open`) 다시 돌기가 있다는 확인을 더한다(옛 ③ 행 동작의 이전).
- [ ] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_seed_at_path_handoff.sh; bash plugins/spec-distill/tests/test_request_framing_open.sh` → 새 확인 ✗.
- [ ] **Step 3: SKILL.md 를 고친다** — 설계 2 의 다섯 항목. 파일 안 `①`–`④` · `네 옵션` · `압축 게이트` · `/compact` 는 찾아 바꾸기 규칙대로 처리한다(「다른 다음 단계」 문단의 「다음 세션 줄을 노출한다」 → 같은 턴에 부른다). seed 「압축」 단계 문장은 건드리지 않는다. `ask-sites.tsv` 102행 앵커를 이어 가는 게이트 문장으로 옮기고 설명 수 4 → 3.
- [ ] **Step 4: 통과를 본다** — 위 둘 + `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh`(intent-sync 행이 녹는다) + `bash shared/tests/test_ask_recommendation.sh`.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 의도 맞추기 끝을 이어 가는 게이트 하나로`

### Task 3: 컨텍스트 쌓기 끝 (context-build)

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md` · `references/state-file.md` · `plugins/spec-distill/templates/interview-brief-template.md` (설계 3)
- Modify: `shared/tests/fixtures/ask-sites.tsv` 28행
- Test: `plugins/spec-distill/tests/test_end_gates.sh` · `tests/test_conducting_interview_stage.sh` · `tests/test_brief_review_entry.sh` · `tests/test_proceed_gate_adopters.sh`

**Interfaces:**
- Consumes: Task 1 정본 이름 · Task 2 의 표지 결정.
- Produces: B-2 이름 「확정하고 이어서 brainstorming (권장)」 / 둘째 질문 있음 「확정하고 이어서 다음 단계로 (권장)」 · 「확정 목록 수정」 · 「brief만 종료」.

- [ ] **Step 1: 테스트를 고친다** — `test_end_gates.sh` · `test_conducting_interview_stage.sh` · `test_brief_review_entry.sh` 의 압축 게이트 확인(「확정하고 /compact 후 brainstorming (권장)」 · B-3 ② · cross-compact)을 부재로 뒤집고 양성 짝으로: B-2 선택지 셋과 이름 표 두 행 · B-3 「이어서」 가 커밋 펜스(`context-commit`) 뒤 같은 턴에 brainstorming(또는 고른 skill)을 부른다 · 「미커밋」 이어도 부른다는 문장(Review Focus 3, AC5) · 기타 칸 「`/new` 후」 갈래가 두 줄 노출 + 턴 종료(AC8) · B-4 가드 2 는 「`/new` 후」 에만 선다.
- [ ] **Step 2: 실패를 본다** — 세 파일 실행 → 새 확인 ✗.
- [ ] **Step 3: 고친다** — 설계 3 의 여덟 항목. 파일 안 `①`–`④` · `옵션 넷` · `압축 게이트` · `cross-compact` · `/compact` 는 찾아 바꾸기 규칙대로. B-1(superpowers 없음)의 「설치한 뒤 새 세션에서 아래 줄로 잇는다」 는 그대로. `ask-sites.tsv` 28행의 끝 앵커 「**①② 이름 — 일의 모양에 따라.**」 를 새 이름 표 머리로 옮기고 설명 수 4 → 3.
- [ ] **Step 4: 통과를 본다** — 위 셋 + `test_proceed_gate_adopters.sh`(context-build 행) + `shared/tests/test_ask_recommendation.sh`.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 컨텍스트 쌓기 끝을 이어 가는 게이트로 — 확정 뒤 같은 턴에 brainstorming`

### Task 4: spec 리뷰 승인 · 번호 가리킴 · reviewing-brief

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md` (설계 4)
- Modify: `plugins/spec-distill/references/redecompose.md` · `references/epic-handoff.md`(「게이트 ③」 한 곳만 — 설계 7 의 낱말은 Task 6) · `scripts/spec_review_bundle.py` 230행 · `skills/reviewing-brief/SKILL.md`(「진행 옵션 넷」)
- Modify: `shared/tests/fixtures/ask-sites.tsv` 70–72행 · `shared/tests/test_docreview_advice_procedure.sh` 73행
- Test: `plugins/spec-distill/tests/test_review_handoff_order.sh` · `tests/test_decompose_surface.sh` · `tests/test_entry_guidance.sh` · `tests/test_proceed_gate_adopters.sh` · `shared/tests/test_docreview_advice_procedure.sh` · `shared/tests/test_ask_recommendation.sh`

**Interfaces:**
- Consumes: Task 1 정본 · 커밋 펜스 `### 커밋 — 이어 가는 게이트의 승인`(판결 `spec-commit: CLEAN|COMMITTED|REFUSED`, 바꾸지 않는다).
- Produces: 로드맵 에픽 승인 선택지 「승인 — 이어서 지휘자 (권장)」 · 「수정 필요」 · 「멈춤」, 승인 시 같은 턴 호출 `spec-distill:epic-conductor <roadmap 절대경로>`.

- [ ] **Step 1: 테스트를 고친다**
  - `test_review_handoff_order.sh`: 로드맵 에픽 갈래의 순서 확인 — 「승인 — 이어서 지휘자 (권장)」 → `### 미커밋 확인` → `### 커밋 — 이어 가는 게이트의 승인` → `epic-conductor` 호출 순서로 나온다(AC6) · `REFUSED` 면 부르지 않고 지휘자 줄 · 손 커밋 경로 · 위치를 보인다는 문장(Review Focus 2) · 「부르기 실패」 갈래 문장(Review Focus 5). 압축 게이트 표 확인은 부재로 뒤집는다.
  - `test_decompose_surface.sh` 151행 · `test_entry_guidance.sh` 52행: 「③ 의 후속」 을 「「수정 필요」 의 후속」 으로.
  - `test_docreview_advice_procedure.sh` 73행: 찾는 줄을 새 2단계 질문 문장(이어 가는 게이트 문단 머리)으로.
  - `ask-sites.tsv` 70–72행: 「승인 게이트 **2단계**의 옵션 넷」 · 「**③ 의 갈래와 로드맵 에픽.**」 · 「③ 을 고르면 …」 앵커를 새 문장(「수정 필요」 갈래 머리 등)으로 옮기고 설명 수를 맞춘다. 옮길 자리가 없는 행이 생기면 멈추고 docs/testing.md 지우기 표로 승인받는다.
- [ ] **Step 2: 실패를 본다** — 위 테스트 실행 → 새 확인 ✗.
- [ ] **Step 3: 고친다** — 설계 4 의 네 항목(로드맵 에픽 갈래 · 로드맵 아님 내줌 문구와 기타 칸 · 정지 요건 불릿과 미커밋 확인 문장 · ③/④ 행 동작 이전과 번호 가리킴). 「지휘 세션이 돌린 리뷰면」 문단의 「넷 대신」 · 「두 갈래(①/②)」 · 「①/② 의 것」 도 이름으로. 바깥 네 파일의 「게이트 ③」 · 「③ 수정 필요를 고르고」 · 「진행 옵션 넷」 을 이름으로(`spec_review_bundle.py` 는 사용자에게 나가는 문자열만 — 동작 코드는 그대로).
- [ ] **Step 4: 통과를 본다** — Step 1 의 테스트 전부 + `python3 plugins/spec-distill/tests/test_roadmap_approval.py`(승인 줄 예시가 옛 라벨이면 동작을 무는지 보고, 무는 것만 고친다).
- [ ] **Step 5: 커밋** — `fix(spec-distill): spec 리뷰 로드맵 에픽 승인은 같은 턴에 지휘자를 부른다`

### Task 5: 지휘자 — 압축 권유 지우기 · `conducting-resume.md` 의 압축 절 지우기

> B4 로 뒤집힘: 처음 계획은 `conducting-resume.md` 를 지우는 것이었다. 기본 브랜치가 이 파일을 「비우고 잇기」 지시서로 고쳐 써서 파일과 README 목록 줄은 남기고 「이어서 해야 할 때 — 압축」 절만 지웠다. 아래 단계도 그 꼴로 읽는다.

**Files:**
- Modify: `plugins/spec-distill/references/conducting-manual.md` · `references/conducting.md` · `references/conducting-step-3.md`
- Modify: `plugins/spec-distill/references/conducting-resume.md` — 「이어서 해야 할 때 — 압축」 절만 지움(설계 B4)
- Test: `plugins/spec-distill/tests/conducting_corpus.sh` · `tests/test_conducting_loop.sh` · `tests/test_conducting_reference.sh` · `tests/test_conductor_toc.py` · `tests/test_plain_gate_templates.sh` · `tests/test_repo_literals.sh` · `tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: Task 4 의 「수정 필요」 갈래 이름.

- [ ] **Step 1: 테스트를 고친다** — `test_conducting_loop.sh` 의 「/compact 시점」 확인을 부재로 뒤집고 양성 짝 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」 가 `conducting.md` 에 있다(AC7). `test_conducting_reference.sh` 에 「conducting*.md 에 `/compact` 도 「압축을 권」 도 없다」 부재 확인. `conducting_corpus.sh` 의 `cd_resume_file` · `test_plain_gate_templates.sh` · `test_repo_literals.sh` 는 `conducting-resume.md` 를 대상에 그대로 둔다(B4 — 파일이 남는다). `test_conductor_toc.py` 는 실제 차례를 읽는 확인만 고치고 합성 픽스처 문자열은 둔다. `test_conductor_ledger.py` 는 `/compact` 를 무는 자리가 동작을 무는지 보고 무는 것만 고친다.
- [ ] **Step 2: 실패를 본다** — 위 파일 실행 → 새 부재 확인 ✗.
- [ ] **Step 3: 고친다** — 설계 5 그대로(manual 의 「**/compact.**」 문단과 걸음 3 두 구절 · resume 파일의 「이어서 해야 할 때 — 압축」 절 삭제(B4) · conducting.md 첫 줄 · step-3 세 곳과 「다른 세션을 열라는 줄」 · 「③ 갈래」 → 「「수정 필요」 갈래」 · 「네 선택지 대신 승인 질문 하나」 — README 목록 줄은 그대로, B4).
- [ ] **Step 4: 통과를 본다** — Step 1 의 파일 전부 + `# guards:` 글롭 커버리지 락(`git grep -l '# guards:' -- plugins/spec-distill/tests` 로 찾은 락 파일을 돌린다) — 고친 파일을 쥔 선언이 공허해지지 않았는지 본다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 지휘자의 압축 권유를 지우고 conducting-resume 의 압축 절을 걷어낸다`

### Task 6: 로드맵 잡기 끝 · 권유 아닌 언급 · 공용 절차서

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` (설계 6)
- Modify: `references/brief-handoff.md` · `references/epic-handoff.md` · `references/docreview-profiles/design-doc.md` (설계 7)
- Modify: `shared/docreview/references/reviewing-document.md` 38행 「2단계(네 옵션)」
- Test: `plugins/spec-distill/tests/test_epic_handoff.sh` · `tests/test_handoff_conversation_reference.sh` · `tests/test_seed_grammar_crosscheck.py` · roadmap-draft 끝 안내를 무는 테스트(`git grep -l '새 세션' -- plugins/spec-distill/tests` 로 찾는다)

- [ ] **Step 1: 테스트를 고친다** — 로드맵 잡기 나누지 않은 일의 끝 안내에 `/compact` · `/new` 가 없다는 부재 확인과 양성 짝 「그 줄을 입력하라고 알리고 턴을 끝낸다」 를 roadmap-draft 를 다루는 기존 테스트 파일에 둔다(AC10 — Deferred to plan d1e88bad#r2.1 의 몫). `test_epic_handoff.sh` · `test_handoff_conversation_reference.sh` 의 「/compact 요약」 확인을 「압축 요약」 으로.
- [ ] **Step 2: 실패를 본다.**
- [ ] **Step 3: 고친다** — 설계 6 · 7. `reviewing-document.md` 38행은 「2단계(이어 가는 게이트 — 선택지 셋)의 정본은 `proceed-gate.md`」 로. 프로필 `handoff_incomplete` 는 낱말만 바꾸고 기준은 그대로(persona 파일 — 약화 금지).
- [ ] **Step 4: 통과를 본다** — 위 테스트 + `bash shared/tests/test_docreview_advice_procedure.sh`.
- [ ] **Step 5: 커밋** — `fix(spec-distill): 로드맵 잡기 끝 안내와 남은 /compact 언급을 정리`

### Task 7: 찾아 바꾸기 쓸기 · 부재 락

**Files:**
- Modify: 쓸기가 찾은 제품 파일(앞 과제가 놓친 것만)
- Modify: `plugins/spec-distill/tests/test_stale_terms.sh`
- Test: `tests/test_stale_terms.sh` · `tests/test_proceed_gate_adopters.sh`

- [ ] **Step 1: 부재 락을 쓴다** — `test_stale_terms.sh` 에 새 부재 그룹을 더한다: 코퍼스는 지금 그 파일의 production 범위(CHANGELOG · tests 제외, README 포함)에 `shared/docreview/references/reviewing-document.md` 를 더한 것. 금지 글자: `/compact` · `압축 게이트` · `cross-compact` · `넷 대신` · `네 옵션` · `옵션 넷` · `선택지 넷` · `네 선택지`(AC1 · 참고 0b618227#r1.1 — `conducting-resume` 은 B4 로 파일이 남아 금지 글자에서 뺐다). 양성 짝: 정본에 「이어서 다음 단계로 (권장)」 · 「명령 노출 뒤 조기 진행 금지」 가 있다. AC9 부재 확인도 같은 그룹에 둔다 — 정본과 세 채택자 표면(intent-sync SKILL.md · finishing.md · spec-review SKILL.md)에 「자동 압축이 끼어들」 이 없고, 양성 짝으로 「문서보다 이 대화에 기대 돌 수 있다」 가 각 표면에 있다(Deferred to plan d1e88bad#r2.1 의 AC9 몫). 부재 그룹의 각 글자가 「0건」 일 때 통과 문구에 그 글자를 찍어 공허한 통과와 구분한다.
- [ ] **Step 2: 돌린다** — `bash plugins/spec-distill/tests/test_stale_terms.sh`. 걸린 자리가 있으면 그 문장이 지운 꼴을 가리키는지 보고 이어 가는 게이트 이름으로 바꾸거나 지운다(다른 뜻의 번호는 금지 글자에 안 걸린다 — `①`–`④` 자체는 금지 목록에 넣지 않고, `git grep -n -E '[①②③④]' -- plugins/spec-distill ':!plugins/spec-distill/CHANGELOG.md' ':!plugins/spec-distill/tests'` 출력을 눈으로 훑어 게이트 번호만 고친다).
- [ ] **Step 3: 커밋** — `test(spec-distill): /compact 권유와 압축 게이트 꼴의 부재를 잠근다` (변이 전에 커밋한다 — 복원은 `git checkout HEAD -- <파일>` 후 `git diff HEAD` 로 확인).
- [ ] **Step 4: 변이로 이빨을 본다** — 작업 트리에서 정본에 「`/compact` 후」 한 줄과 finishing.md 에 「자동 압축이 끼어들」 한 구절을 각각 따로 되살려 락이 ✗ 인지, 되돌린 뒤 ✓ 인지 본다(양성 대조). `PYTHONDONTWRITEBYTECODE=1`. 끝에 `git diff HEAD` 가 비었는지 확인한다.

### Task 8: 판 · CHANGELOG · README

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md`(흐름 그림 42 · 56 · 61행 근처의 게이트 줄 셋 · AP2 요약 148행 · 「게이트 ③」 171 · 187행)

- [ ] **Step 1:** `git fetch origin main` 후 기본 브랜치의 spec-distill 판을 확인하고 그 위 minor 로 올린다.
- [ ] **Step 2:** CHANGELOG 새 판 항목 — `Changed`(넘김 게이트가 모두 이어 가는 게이트 · 재결정 세 칸: 원래 = 맥락이 바뀌는 넘김에만 `/compact`(2026-11-30, B1) / 재결정 = 어느 넘김도 `/compact` 를 권하지 않는다 / 근거 = 사용자 원문 「compact를 하자는 제안은 다빼자 오토 컴팩트 기능이 향상되었고 더 빠르게 잘 오토컴팩트 진행해줌」) · `Removed`(압축 게이트(선택지 넷)의 `/compact` · `/new` 선택지 · 기타 칸 「`/compact` 후」 · 지휘자의 `/compact` 권유(`references/conducting-resume.md` 의 압축 절 — 파일은 B4 로 남는다) — 사용자가 명시 결정한 재건이라 deprecation 창 없음, 승인 기록: 2026-12-03 사용자 답 「1」 · 「a」).
- [ ] **Step 3:** README 흐름 그림과 AP2 요약을 새 꼴로.
- [ ] **Step 4:** AC11 확인 — 판이 minor 로 올랐고 CHANGELOG 에 Changed(재결정 세 칸) · Removed(승인 기록 포함)가 있고 README 흐름 그림에 `/compact` 가 없다. 레포 락(판 올림 · CHANGELOG 연속)을 돈다 — `git grep -l -E 'CHANGELOG|plugin.json' -- shared/tests tools | grep -E 'test_.*\.(sh|py)$'` 로 찾은 락 + `bash plugins/spec-distill/tests/test_stale_terms.sh`(README 가 코퍼스 안).
- [ ] **Step 5: 커밋** — `chore(spec-distill): 12.2.0 — 넘김 게이트를 이어 가는 게이트 하나로`

### Task 9: 끝 대조

- [ ] **Step 1:** AC1 — `git grep -n '/compact' -- plugins/spec-distill ':!plugins/spec-distill/CHANGELOG.md' ':!plugins/spec-distill/tests'` 0건.
- [ ] **Step 2:** AC12 — 전체 스위트 한 번(spec-distill 테스트 스위트와 공용 테스트 `shared/tests/test_ask_recommendation.sh` · `test_docreview_advice_procedure.sh` 를 포함한다) — `bash tools/suite/run-all.sh`(다른 스위트가 돌고 있지 않을 때). worktree 전용 기존 실패(`TestCrossResolverAdvisory`)는 base 커밋에서도 실패하는지 같은 명령으로 견줘 새 실패와 가른다.
- [ ] **Step 3:** `python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-03-drop-compact-suggestions-design.md <AC 보고 파일>` 을 돌려 경고를 사용자에게 보인다(아래 끝 리뷰가 쓴 보고 파일).

## 끝 리뷰에 싣는 것

고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC1–AC12 를 싣고, AC 마다 한 줄 `AC<n>: 구현됨|미룸|빠짐 — 근거` 로 보고하게 한다. 보고는 git 이 추적하지 않는 파일(`.claude/spec-distill/` 아래)에 적는다. 리뷰는 설계 `## 있는 것 검토` 가 고른 것(이어 가는 게이트 · 커밋 펜스 · `context-commit` · 걸음 1 다시 읽기)을 실제로 썼는지, 같은 것을 다시 만들지 않았는지도 본다. 과제 사이 이음매(정본 이름 ↔ 채택자 이름 · `ask-sites.tsv` 앵커가 실제 문장과 정확히 한 번 맞는가 · 「다음 세션 줄」 표지)를 명시해 묻는다. 미룸 · 빠짐은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
