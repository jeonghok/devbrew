---
name: remove-cold-read
type: design
created_at: 2026-11-29
next_phase: superpowers:writing-plans
---

# 냉독 단계 제거 · Design

> spec-distill 의 냉독 두 자리 — intent-sync 의 seed 냉독(`seed-readback`)과 reviewing-brief 의 brief 냉독(`brief-readback` + G1–G7 대조) — 를 한 PR 에서 통째로 지운다. 지운 단계에만 기대던 갈래 · 기록 · 테스트도 함께 지운다.

## Context / Why

사용자는 냉독을 빼고 싶어 한다. 이유는 「모델의 발전으로 냉독이 필요 없어졌음」(사용자, 2026-11-29)이다. 냉독은 맥락 없는 agent 에게 문서를 읽혀 「이해한 것」 을 산문으로 받아, 문서가 하류에 뜻대로 읽히는지 재는 단계였다. 두 자리 모두 판정 경로 밖(`fail-open` · advisory)이라 게이트의 판정은 바뀌지 않는다 — 잃는 것은 사람이 받던 정보와 그 정보를 만드는 비용(agent 한 번 · 대조 한 번)이다.

지금(spec-distill 10.1.0):

- **intent-sync** `### 냉독` — 마지막 라운드 게이트 뒤 한 번 `seed-readback` 을 띄운다. 출력은 판정 없이 proceed 게이트 앞 글과 audit `## 4. 비평과 냉독` 에 실린다. 「다시 검증할 것 —」 문단이 없을 때 그 사실을 사람에게 보이는 유일한 자리이기도 하다.
- **reviewing-brief** `## 냉독` — `build_brief_inline_blob.py` 로 payload 를 펴서 `brief-readback` 에 주고, 요약을 brief §0–§3 · §7 과 대조해 G1–G7 로 분류한다. 작은 일이면 「읽어 보기」 로 건너뛸 수 있고, 건너뛴 것은 `finishing.md` B-S 에서 나중에 돌린다.

## Goals

- **G1.** 두 냉독 단계와 두 agent 를 지운다.
- **G2.** 냉독에만 기대던 것을 함께 지운다 — G1–G7 대조, 「읽어 보기」 건너뜀과 그 되돌리기 갈래, degrade 표의 `readback` 행, 냉독 전용 스크립트, 냉독을 가리키는 README · 템플릿 · 테스트 문장.
- **G3.** 지운 뒤 두 skill 의 흐름이 이어진다 — reviewing-brief 는 게이트 → Step B 로, intent-sync 는 마지막 라운드 게이트 → proceed 게이트로 곧장 간다.

## Non-goals

- 냉독을 대신할 새 장치(가독성 검사 · 다른 agent · 기계 검사)를 두는 것.
- 「다시 검증할 것 —」 문단의 부재를 알리는 장치를 옮겨 두는 것 — 사용자가 「같이 버린다」 를 골랐다(2026-11-29). 문단을 쓰라는 지시(intent-sync SKILL.md · `references/compression.md`)는 그대로 남는다.
- 과거 기록(`docs/archive/` · `docs/superpowers/` 의 설계 · 계획 · 인터뷰 · 이미 커밋된 audit)을 고치는 것. 그것은 그때의 사실이다.
- 리뷰 엔진(탐지 · 재비판 · codex)과 seed 의 마커 검사(`seed_provenance.py marks`)를 바꾸는 것.

## Anti-goals

- **흐름이 끊김.** 냉독 자리를 지운 뒤 skill 이 지운 절을 가리키거나(「`## 냉독` 을 돌리고 …」) Step B 가 셋째 산출물을 기다리면 실패다.
- **남은 이름.** 지운 agent · 스크립트 이름이 살아 있는 skill · reference · 템플릿 · README 에 남아, 모델이 없는 것을 부르려 하면 실패다.

## Constraints

- CLAUDE.md 「사용자가 명시 결정한 재건은 deprecation 창 없이 제거하고 CHANGELOG Removed 에 적는다」 — 유예 판 없이 지운다.
- 테스트를 지우거나 줄이는 것은 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 을 따른다 — 표(다섯 칸)를 먼저 사용자에게 승인받고 지우는 커밋을 만든다. 확인이 사라지는 것은 `docs/removed-tests.md` 에 한 줄씩 남긴다. 판정은 앞선 PR #347 처럼 「지우기(동작이 사라져 지킬 문장이 없음)」 다. 보안 갈래(agent `tools:` · 믿지 않는 입력의 경계)가 섞인 파일은 냉독 몫만 줄 범위로 가르고 나머지는 그대로 둔다.
- `plugin.json` 판을 올린다. 앞선 agent 제거(3.2.0 — `seed-critic` 등)가 minor 였으므로 minor(10.1.0 → 10.2.0, 머지 때 기준 판 위로)다. 호출 이름(skill · slash)은 바뀌지 않는다.
- `build_seed_inline_blob.py` 는 지우지 않는다 — `build_brief_bundle.py` · `check_seed.py` · 리뷰 번들이 쓴다.

## Approaches

- **한 PR 에서 통째로 제거 (고름).** 위 Goals 전부를 한 번에. 사용자가 이 길을 골랐다(2026-11-29).
- **한 minor 동안 deprecation 표시만.** 버림 — 명시 결정한 제거라 CLAUDE.md 가 창을 면제하고, 창 동안 쓸모없는 단계가 계속 돈다.
- **끄기 스위치로 기본값 끔.** 버림 — 코드가 남고 분기가 하나 는다. 「모델이 좋아져 필요 없다」 는 이유와 반대 방향이고, CLAUDE.md 「끄는 길은 공식 장치 먼저」 의 끄기 변수 자격(내용을 바깥으로 보냄 등)에도 들지 않는다.

## 설계

### §1 지우는 것

| 자리 | 지우는 것 |
|---|---|
| `agents/` | `seed-readback.md` · `brief-readback.md` |
| `scripts/` | `build_brief_inline_blob.py`(유일한 소비자가 brief 냉독) |
| `skills/intent-sync/SKILL.md` | `### 냉독` 절 전체 · 105–111 의 「문단이 없으면 냉독이 …」 문장(마커 오용을 잡는 두 겹 설명은 냉독 언급 없이 남긴다) · 447 의 부품 목록에서 「냉독」 · degrade 표의 `seed_text_rc` 행 · 1148 부근 「냉독 축도 죽을 수 있고 …」 단락 |
| `skills/reviewing-brief/SKILL.md` | `## 냉독 — 엔진 밖, advisory` 절 전체(G1–G7 표 포함) · `## 건너뜀 — 모델 판단` 의 「읽어 보기」 항목과 부품 셋 → 둘 · Step B 로 싣는 셋째(냉독) 항목 · 「`## 냉독` 을 돌리고」 전환 문장 · frontmatter description 의 「then a cold readback」 |
| `skills/context-build/references/finishing.md` | 산출물 셋 → 둘 · B-S 의 「읽어 보기」 갈래와 「나눈 일이라 게이트가 막았을 때」 의 읽어 보기 언급 · B-1/B-2 게이트 앞 글 목록의 「읽어 보기」 · 487 의 readback 요약 항목 |
| `skills/context-build/references/saturation.md` | 리뷰 쪽 건너뜀 자리 셋 → 둘(「읽어 보기」 뺌) |
| `scripts/check_brief.py` | `SKIP_SPOTS` 에서 「읽어 보기」 · 자리 수 문구(여섯 → 다섯) · 머리 docstring 의 brief-readback 언급 |
| `scripts/brief_review_state.py` | `COMPONENTS` · `AXES` · `SHORT_COMPONENT` 의 `readback` |
| `templates/interview-seed-audit-template.md` · intent-sync 의 `### 냉독` 안 `--section` 호출 | 템플릿 `## 4.` 절 안내문의 냉독 문장 · 냉독을 옮기던 `append-verbatim` 호출(절 이름 `## 4. 비평과 냉독` 은 그대로 — §2) |
| `templates/interview-audit-template.md` | 건너뜀 자리 목록의 「읽어 보기」 · §5 의 「냉독: gap …」 줄 |
| `README.md` | 흐름 그림의 냉독 줄 · Law 2 · Law 3 · AP9(agent 13 → 11) · `DISABLE_BRIEF_REVIEW` 행 · P21 한계의 `readback.txt` |
| `docs/plugin-authoring.md` | 「측정(readback 류)」 예시 — 남은 예가 없으므로 「측정」 갈래 문구를 냉독 없이 다시 쓴다 |
| `CHANGELOG.md` · `plugin.json` | `## [10.3.0]` `### Removed` 에 두 agent · 스크립트 · 두 단계 · 「읽어 보기」 건너뜀 자리(audit 절 이름은 유지 — §2) |

### §2 옛 기록과 만났을 때 (빌더 판단으로 정함)

- **옛 audit 의 「읽어 보기」 건너뜀 줄.** `check_brief.py` 는 모르는 자리를 거절한다. 새 brief 는 그 줄을 쓰지 않으므로 「읽어 보기」 를 그냥 뺀다 — 옛 brief 를 다시 리뷰하다 걸리면 거절 사유가 자리 이름을 대므로 그 줄 하나를 지우면 된다 — 진행 중인 context-build 면 끝맺음이 audit §2 를 상태 파일의 `## audit §2 대기 줄` 블록에서 다시 지으므로 그 블록에서 지운다. 하위 호환 분기를 두지 않는다.
- **옛 경고 원장의 `readback` 기록.** 렌더는 `SHORT_COMPONENT.get(comp, comp)` 로 모르는 이름을 그대로 보이므로 읽기는 깨지지 않는다. 새 기록(`append --component readback`)만 거절된다.
- **seed audit 절 이름 `## 4. 비평과 냉독` 은 바꾸지 않는다.** 이 이름은 `seed_review_log.py` `AUDIT_HEADINGS` 에 있고, 그 목록은 비신뢰 원문이 섞인 audit 의 절 경계를 정하는 유일한 근거다. 바꾸면 업그레이드 전에 만든 audit 을 다음 세션(context-build)이 읽을 때 절 경계가 흐트러지고, 같은 이름을 데이터로 쓰는 보안 경계 테스트(`test_seed_trust_boundary.sh` 등 열 곳 넘게)를 변이와 양성 대조로 다시 재야 한다. 남는 「냉독」 은 절의 식별자일 뿐 단계를 부르지 않는다 — AC2 의 예외다.

### §3 상류 · 하류 연계

- **intent-sync → context-build.** 넘기는 것(seed · audit · 원자료)은 그대로다. context-build 는 seed 의 「다시 검증할 것 —」 문단을 첫 재료로 쓰고, 문단이 없으면 그 재료가 비어 시작한다(사용자 결정 — 알림 없음).
- **reviewing-brief → context-build Step B.** 넘기는 산출물이 셋(게이트 결과 · 냉독 · degrade)에서 둘(게이트 결과 · degrade)로 준다. 받는 쪽(`finishing.md` 「산출물 셋」 문장 · B-1/B-2 게이트 앞 글 목록)을 같은 PR 에서 맞춘다.
- **같은 상태를 읽는 표면.** audit §2 건너뜀 줄은 reviewing-brief(쓰기) · `finishing.md` B-A(다시 짓기) · `check_brief.py`(검사) · 끝 질문 앞 글(보이기)이 함께 읽는다 — 넷에서 「읽어 보기」 를 함께 뺀다. 경고 원장 `brief_review_degradations` 는 `brief_review_state.py`(쓰기 · 렌더)와 reviewing-brief `## degrade 채널`(나열)이 읽는다 — 둘에서 `readback` 을 함께 뺀다.
- **되돌아오는 길.** 냉독이 다시 필요해지면 이 PR 을 되돌리는 것이 길이다 — 새 장치는 두지 않는다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `check_brief.py` (audit §2 건너뜀 줄) | `모델 판단으로 건너뜀 — 읽어 보기: <이유>` 줄이 「모르는 자리」 로 거절되고, 남은 다섯 자리는 그대로 받아진다 | 자리 목록에서 빼기를 잊거나 다른 자리를 같이 뺀 것을 잡는다 · 옛 brief 를 다시 리뷰하는 사람이 겪는 불편은 못 잡는다 | `plugins/spec-distill/tests/test_check_brief.sh`(있는 「읽어 보기」 받음 케이스를 거절 케이스로 고친다) |
| `brief_review_state.py append` | `--component readback` · `--axis readback` 이 거절되고, `critic` 등 남은 이름은 받아진다 | 원장 이름표가 지운 단계를 계속 받는 것을 잡는다 · 옛 원장 렌더는 못 잡는다(§2 — `get` 대체로 깨지지 않음) | `plugins/spec-distill/tests/test_brief_review_state.py`(이름표 거절 케이스가 지금은 없다 — 새로 쓴다) |

그 밖에 냉독 agent 의 `tools:` · 인라인 경계 · G1–G7 · 「읽어 보기」 갈래를 문던 확인은 지킬 동작이 사라져 지운다(Constraints 의 표 · 기록 절차). 「남은 이름」 anti-goal 은 새 부재 락을 두지 않고 Verification Plan 의 grep 으로 확인한다 — 동작을 정하는 문장이 아니라 이름의 잔재라서 `docs/testing.md` 「글을 무는 확인」 의 판별을 넘지 못한다.

## Acceptance Criteria

- **AC1.** `plugins/spec-distill/agents/` 에 `seed-readback.md` · `brief-readback.md` 가 없고, `scripts/build_brief_inline_blob.py` 가 없다.
- **AC2.** `plugins/` · `shared/` · `CLAUDE.md` · `docs/plugin-authoring.md` 의 살아 있는 파일(CHANGELOG 와 `docs/removed-tests.md` 제외)에 `seed-readback` · `brief-readback` · `build_brief_inline_blob` · `냉독` · `readback`(셸 변수 · 무관한 낱말이 아닌 이 단계를 뜻하는 것) · 건너뜀 자리 「읽어 보기」 가 남지 않는다. 예외: seed audit 절 이름 `## 4. 비평과 냉독`(§2)과 그 이름을 데이터로 쓰는 테스트 · 픽스처.
- **AC3.** reviewing-brief 는 마지막 게이트 뒤 곧장 Step B 로 돌아가고, Step B 는 산출물 둘(게이트 결과 · degrade)을 받는다. intent-sync 는 마지막 라운드 게이트 뒤 곧장 proceed 게이트로 간다.
- **AC4.** 테스트할 자리 표의 두 동작이 테스트로 확인된다.
- **AC5.** spec-distill · shared 스위트가 머지 전 대조에서 새 실패 없이 돈다. 지운 · 줄인 테스트는 승인받은 표대로이고 `docs/removed-tests.md` 에 기록된다.
- **AC6.** `plugin.json` 이 minor 로 오르고 CHANGELOG `### Removed` 에 지운 것이 적힌다. README 의 agent 수 · 흐름 그림이 맞다.

## Files to Modify

§1 표가 목록이다. 테스트는 §1 의 `git grep` 대상 가운데 `plugins/spec-distill/tests/` · `shared/tests/` 의 파일(약 30개 — `test_brief_agents.sh` · `test_seed_agents.sh` · `test_seed_trust_boundary.sh` · `test_reviewing_brief_skill.sh` · `test_brief_inline_blob.sh` · `test_r2_bypass_residue.py` · `test_brief_review_short.sh` · `test_check_brief.sh` · `test_seed_review_log.sh` · `shared/tests/test_writer_trust_notice.sh` · `shared/tests/test_docreview_profiles.sh` 등)을 계획이 파일마다 「지움 · 줄임 · 고침」 으로 가른다. 기록: `docs/removed-tests.md`.

## Verification Plan

1. `git grep -n -i -e 냉독 -e readback -e '읽어 보기' -e build_brief_inline_blob -- plugins shared CLAUDE.md docs/plugin-authoring.md ':!*CHANGELOG.md'` 의 남은 줄을 하나씩 보고, 이 단계를 뜻하는 것이 0 인지 확인한다(AC2). 0건을 말하기 전 지우기 전 판에서 같은 명령이 줄을 내는 것을 양성 대조로 본다.
2. 테스트할 자리의 두 테스트를 고친 뒤 실패를 먼저 보고(옛 동작에서 RED) 구현 후 GREEN 을 본다.
3. 두 skill 을 처음부터 끝까지 읽어 지운 절을 가리키는 문장 · 셋을 전제한 개수 문장이 없는지 본다(AC3) — 리뷰어에게 이 끝에서 끝 흐름을 따로 물어 본다.
4. 머지 전 스위트 대조 한 번(AC5).

## Rejected Alternatives

Approaches 절의 둘(deprecation 한 판 · 끄기 스위치)과 「다시 검증할 것 —」 부재를 `check_seed.py` 한 줄 검사로 옮기는 안(사용자가 「같이 버린다」 를 고름 — 지키는 일을 모델에 맡긴다는 이유와 같은 결).

## Metadata

- 크기: 작은 변경(지우기만 — 새 동작 없음) · PR 하나
- 결정: 두 냉독 모두 제거 · 「다시 검증할 것 —」 부재 알림은 함께 버림 · 한 PR 통째 제거 — 모두 사용자(2026-11-29)
- 빌더 판단으로 정한 것: §2 의 셋(하위 호환 분기 없음 · seed audit 절 이름 유지 — 처음 안의 `## 4. 비평` 개명은 계획 조사에서 보안 경계 근거임이 드러나 되돌림) · minor 판 올림 · 부재 락을 두지 않음
- 기준: `origin/main` f9fe5ecc (spec-distill 10.1.0)
