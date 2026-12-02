# qg 의도 점검 걷어내기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** quality-gates 의 의도 점검 단계와, 그 답에 기대던 지휘자(spec-distill)의 qg 자리 둘 · 질문 옮기기 · 답 기록 장치를 한 PR 에서 걷어낸다.

**Architecture:** 지우기가 거의 전부다 — 새 동작은 「지휘자 결과 읽기가 `result.md` 하나로 간다」 하나뿐이고, 그것도 #357 의 `qg_review_archive.py` 가 이미 한다. 순서는 의존 방향을 따른다: 지휘자 리뷰 상태 스크립트(과제 1) → 지휘자 qg-review.md(과제 2) → 지휘자 나머지 글 · 규모 줄(과제 3) → qg 단계 제거(과제 4) → qg 문서(과제 5) → 부재 락 · 판 · 기록(과제 6). spec-distill 의 락 둘이 qg 의 `intent_critic.py` · `intent_origin.py` 를 읽으므로 그 락을 과제 1 · 2 에서 먼저 떼어야 과제 4 의 파일 지우기가 다른 플러그인 스위트를 깨지 않는다.

**Tech Stack:** bash 테스트(`shared/tests/assert.sh`) · python3 unittest · 마크다운 skill · reference.

**Spec:** `docs/superpowers/specs/2026-11-30-qg-remove-intent-critic-design.md`

## Global Constraints

- **기준.** PR #357(`feature/conductor-qg-review-edges`, 끝 fa7c4b82d)이 머지된 `origin/main`. 이 브랜치는 지금 fa7c4b82d 위에 설계 커밋만 얹혀 있다. 과제 1 Step 1 이 rebase 한다. 줄 번호는 fa7c4b82d 기준이다 — 편집 전에 글자로 찾는다.
- **판.** quality-gates 18.1.1 → **19.0.0** · spec-distill 10.4.0 → **11.0.0**. 머지 때 기준 판이 더 올라 있으면 그 위의 major 로 다시 매긴다.
- **유예 없이 지운다.** CHANGELOG `### Removed` 에 적는다. 하위 호환 갈래 · 옮기는 코드를 두지 않는다(설계 지휘자 7).
- **남기는 것.** qg 의 의도 출처 P3(`discover-spec.sh` · `intent.md` · 리뷰어 슬롯 종류 `intent`) · 공유 모듈 `adjudication` · `doc_paths` · `render_disposition` · `qg_nonce` · 지휘자 `--suite-lock` · #357 의 머지 관문(까닭 1 · 2 · 3 · 4 · 7 · 8) · `conductor_ledger.py` · docreview 엔진의 `ask --answered`(spec-distill `intent-sync/SKILL.md`).
- **과거 기록은 고치지 않는다.** `docs/superpowers/**` · `docs/archive/**` · 두 CHANGELOG 의 옛 절 · `docs/removed-tests.md` 의 옛 줄.
- **테스트 지우기 · 줄이기는 아래 「테스트 판정 표」 대로만 한다.** 이 계획의 승인이 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표 승인이다. PR 본문에 그 표를 그대로 싣는다.
- **겹치는 열린 PR.** #360 · #362 · #363 이 겹치는 파일을 건드린다. rebase 때 이미 지워진 테스트 파일이 있으면 그 행은 건너뛰고 보고에 적는다.
- 셸 테스트는 `bash <파일>` 로 돌린다(Bash 도구 셸이 zsh 라 `PIPESTATUS` 가 비어 있다). python 테스트는 `PYTHONDONTWRITEBYTECODE=1` 을 붙인다.
- 전체 스위트(`tools/suite/run-all.sh`)는 과제 안에서 돌리지 않는다 — 과제 6 끝에 한 번만 돈다. 과제 안에서는 그 과제가 고친 테스트 파일만 돌린다.
- 임시 파일은 `mktemp` 로 만든다.
- 사람에게 보이는 글(스크립트 출력 · skill 문장)은 `shared/style/plain-language.md` 를 따른다.

## 계획이 정한 것(설계가 열어 둔 자리)

- **P1 관문 까닭 번호는 다시 매기지 않는다.** 5(기록 파일 경로가 빔) · 6(「잘못 골랐다」)만 지우고 1 · 2 · 3 · 4 · 7 · 8 은 그대로 둔다 — 문서 표 · 스윕 기대값의 흔들림이 적다.
- **P2 상태 파일 꼴의 판을 올린다.** `qg_review_file.FORMAT_VERSION` 을 `"1"` → `"2"` 로 올린다. 옛 판 파일은 있는 「모르는 판이다」 길로 읽지 못함이 된다(관문 닫힘 · `next` 는 상태 보이기). CHANGELOG 에 「머지 앞 리뷰가 열린 PR 이 없을 때 올린다」를 적는다.
- **P3 범위 견줌은 #357 그대로다.** `_same_commit`(7자 이상 16진 접두 일치)을 바꾸지 않는다. 설계의 「앞 8자」는 보이는 글의 꼴이다. 어긋남의 보이는 줄은 `결과가 보낸 범위의 것이 아니다(<결과의 start 앞 8자>..<결과의 end 앞 8자>)` 다.
- **P4 「결과가 왔다」 는 #357 그대로 `## 판정` 의 `verdict:` 값이 비지 않은 것이다.** 설계의 「`## 판정` 절이 있다」 보다 좁다.
- **P5 `PRE_SEND_FILES` 는 상태 파일 하나다.** 옛 판으로 만든 보관 폴더의 `qg-answered*.yaml|txt` 는 「담당자가 옮긴 파일」 로 읽힌다 — P2 의 올리는 때 안내가 덮는다.
- **P6 AC7 부재 락은 `plugins/spec-distill/tests/test_stage_words.sh` 에 더한다.** 그 코퍼스가 두 플러그인의 설치본 글(테스트 · CHANGELOG 밖)을 이미 읽는다. 끄기 변수 행 두 자리(switches.md · README)는 면제 목록에 둔다.
- **P7 `test_superpowers_presence.sh` 의 「quality-gates 가 없을 때」 문장은 걸음 7 에서 걸음 5 로 옮긴다.** 지휘자가 qg 를 부르는 자동 자리가 걸음 5(머지 앞)만 남는다.
- **P8 `doc_paths.settings_key_changed` 의 `key=` 인자는 그대로 둔다.** 부르는 곳이 사라지지만 설계가 공유 모듈을 건드리지 않기로 했다. `docs/removed-tests.md` 에 그 단언이 사라짐을 적는다.
- **P9 `AGENTS_ROADMAP_END` 는 상수와 그 덧셈째 지운다.**
- **P10 끄기 변수 행은 넷째 칸만 고친다.** `없음 — 읽기만 하는 단계다` → `없음 — 단계를 지웠다(19.0.0)`. 상태 칸 「은퇴」는 그대로다. switches.md 와 README 「끄는 길」 표를 같은 바이트로 고친다.

## Review Focus

1. **다른 플러그인 스위트가 깨짐** — qg 파일을 지우면 spec-distill 의 `test_qg_review_state_locks.sh`(`import intent_critic`) · `test_qg_review_readable.sh`(`intent_origin.py` 읽기) · `test_stage_words.sh`(`other_teams.py` · `intent_origin.py` 양의 짝)가 RED 가 된다. 과제 1 · 2 · 6 이 먼저 떼고, 과제 4 Step 7 이 세 파일을 다시 돈다.
2. **관문이 조용히 열림** — 까닭 5 · 6 을 지우면서 `reasons()` · `inconsistency()` · `refuses_asked` · `counting_from` 가운데 하나라도 빠뜨리면 막혀야 할 PR 이 열린다. 과제 1 Step 2 의 관문 단언(까닭마다 닫힘 · 범위 어긋남은 까닭 3)이 잡는다.
3. **끝 흐름 문장이 지운 것을 가리킴** — SKILL Final verdict 끝 · 흐름 그림 · README 흐름 그림 · qg-review.md 의 `## 묻기` · `## 돌아왔을 때` 를 지운 뒤 남은 문장이 지운 절 · `intent-return.md` · return block 을 가리킨다. 과제 6 의 부재 락과 과제 4 · 5 의 grep 단계가 잡는다.
4. **수 낱말이 남음** — 「agent 다섯」 · 「세 스크립트」 · 「예외는 둘이다」 · 「자리 넷」 · 「맥락 머리 네 줄」 · 「9 × 남은 에픽 수 + 1」 · 「락 5」 처럼 지운 것을 세던 수. 과제마다 grep 단계가 수 낱말을 함께 찾는다.
5. **옛 판 상태 파일** — 올린 뒤 도는 머지 앞 리뷰가 있으면 관문이 「읽지 못함」 으로 닫힌다. 과제 1 Step 2 가 옛 판 파일이 rc 1 · 「모르는 판이다」 로 닫히는지 단언하고, 과제 6 의 CHANGELOG 가 올리는 때를 적는다.

## 테스트 판정 표

판정은 `docs/testing.md` 「값 대비 비용」 의 줄이다. 「지우기(동작 사라짐)」 은 지킬 동작이 없어져 지킨다는 문장을 못 댄다. 「줄임」 은 의도 점검 몫의 원소 · 단언만 빼고 나머지는 그대로 둔다. 「바꾸기」 는 동작이 바뀌어 기대값을 새 문면에 맞춘다(기록 대상 아님). 줄 번호는 fa7c4b82d 기준이다.

| 테스트(파일 · 자리) | 판정 | 지키던 것 | 겹침 상대 열어 봄 | 보안 섞임 |
|---|---|---|---|---|
| qg `test_intent_critic.py` 전체 | 지우기(동작 사라짐) | 단계 스크립트 전부 — 답 파일 · 기록 커밋 · 렌더 · 걸러내기 · 설정 키 넓힘(`TestSettingsKey`) | `TestSettingsKey` 의 기본 키 몫은 `test_doc_paths.py` 136–141 이 지킨다 | 예 — 파일 전체(심은 표지 · 계획 주입 · 페르소나 · 답 커밋 범위). 대상 스크립트가 사라진다 |
| qg `test_intent_critic_wiring.sh` 전체 | 지우기(동작 사라짐) | SKILL 의 단계 자리 · 판정 불변 · 답 커밋이 답 파일만 | 끝 흐름은 `test_plain_qg_templates.sh` 44–45 를 바꿔 지킨다 | 예 — 답 커밋 범위. 커밋이 사라진다 |
| qg `test_intent_return.py` · `test_intent_wide.py` · `test_intent_handed.py` · `test_other_teams.py` · `test_other_teams_review_records.py` 전체 | 지우기(동작 사라짐) | 돌려주는 꼴 3판 · 넓게 보기 · 넘겨받은 답 읽기 · 다른 팀 읽기 | 해당 없음 | 예 — handed(넘겨받은 파일의 진위) · other_teams(gh 읽기 전용 · 남의 diff 무해화). 대상이 사라진다 |
| qg `test_setup_qg.sh` 201 · 208–228 · 231–248 | 바꾸기 | 두 인자를 값 하나로 받고 범위로 세지 않음 | 해당 없음 | 아니오 |
| qg `test_review_diff.sh` 344–383 | 지우기(동작 사라짐) | `review-i<N>.mode` 쓰기와 실패 뒤 남지 않음 | 해당 없음 | 아니오 |
| qg `test_slot_files.sh` 머리 · 40 · 43 · 73 · 78 · 84–85 · 114 · 499 · 507 · 555 · 594 · 626 · 632 | 줄임(원소) | intent-critic 의 칸 파일 · 칸 예외 · 변이 셋 · P2 의 intent-slot 지움 | 해당 없음 | 예 — 칸 파일 규칙(입력 격리). 남는 리뷰어 원소 · 변이는 그대로 |
| qg `test_publish_gh_two_files.sh` 3 · 68–81 | 줄임(원소) | `other_teams.py` 의 gh 가 읽기 전용 `pr list` 하나 | 해당 없음 | 예 — gh 쓰기 막기. 남은 파일 단언 그대로 |
| qg `test_one_pipeline_surface.sh` 12 · 160 · 166 | 줄임(원소) | 옛 세션 코퍼스에 의도 점검 reference | 해당 없음 | 아니오 |
| qg `test_heredoc_nonce.sh` 119 · 166 과 `$IC` 를 쓰는 단언 | 줄임(원소) | 의도 점검 reference 의 heredoc nonce | 해당 없음 | 예 — nonce(주입 경계). 남는 코퍼스 그대로 |
| qg `tests/lib/reconstruct-skill.sh` 110–114 | 줄임(원소) | `## Publish` 끝 의도 점검 포인터 예외 | 해당 없음 | 아니오 |
| qg `test_plain_qg_templates.sh` 44–45 | 바꾸기 | 마지막 스크립트 출력의 자리 | 해당 없음 | 아니오 |
| qg `test_v_requirements.sh` 83–84 | 바꾸기 | R1 의 저장소 쓰기 문장 | 해당 없음 | 아니오 |
| qg `test_range_wiring.sh` 151–152 | 바꾸기 | P0 의 `project_dir` 예외 수 | 해당 없음 | 아니오 |
| qg `test_publish_pipeline_wiring.sh` 149–175 | 바꾸기 — 심는 뒤 절 이름만 `## 다음 절` 로 | 게시 절을 고쳐 써도 뒤 절이 남음 | 해당 없음 | 아니오 |
| qg `test_plain_readme.sh` 90–113 | 지우기(동작 사라짐) | README 의 의도 점검 절 글 | 해당 없음 | 아니오 |
| qg `test_run_test_selection.sh` 567 | 바꾸기 — `test_other_teams.py` 를 `test_doc_paths.py` 로 | 레포 파일 여섯이 unittest 로 맡겨짐 | 해당 없음 | 아니오 |
| sd `test_qg_answered.py` 전체 | 지우기(동작 사라짐) | 답 넘기기(기록 읽기 · 같은 열쇠 · 알림 · 읽기 가장자리) | 해당 없음 | 예 — 넘기는 기록의 진위(이름 · 제어 문자). 스크립트가 사라진다 |
| sd `test_qg_review_state.py` 지울 16(과제 1 Step 3 목록) | 지우기(동작 사라짐) | 「잘못 골랐다」 행선 · 표시 · 기록 경로 · 의도 점검 줄 · 거른 목록 | 해당 없음 | 예 — 관문 까닭 5 · 6. 남는 까닭 단언은 `test_gate_each_reason` 이 지킨다 |
| sd `test_qg_review_state.py` 바꿀 23(과제 1 Step 3 목록) | 바꾸기 | 같은 케이스의 남는 동작 | 해당 없음 | 예 — 관문 · 재리뷰 상한. 단언은 줄이지 않고 질문 종류만 남는 것으로 |
| sd `test_qg_review_state_sweep.py` 표 R5 · R6a–R6e · `test_asked_accepted_after_mark` · `test_resplit_mark` | 줄임(원소) · 지우기(동작 사라짐) | 「다음」 표의 기록 파일 쓰기 · 행선 · 표시 행 | 해당 없음 | 예 — `next` 표 전수. 남는 20행은 그대로 전수 |
| sd `test_qg_review_file.py` `test_roundtrip_all_fields` · `test_malformed_state_is_unreadable` | 바꾸기 | 상태 파일 꼴 왕복 · 깨진 꼴 거절 | 해당 없음 | 아니오 |
| sd `test_qg_review_state_locks.sh` 락 3 `reason-words` | 지우기(동작 사라짐) | 지휘자 사유 글이 qg `intent_critic.py` 의 글과 같음 | 해당 없음 | 아니오 |
| sd `test_qg_review_state_locks.sh` 락 4 · 락 5 | 줄임(원소) · 바꾸기 | 지휘자가 읽는 qg 파일 꼴 · 화면에 경로 없음 | 해당 없음 | 아니오 |
| sd `test_qg_review_reference.sh` 과제 2 Step 2 목록의 블록 | 지우기(동작 사라짐) · 바꾸기 | qg-review.md 의 자리 · 질문 · 기록 · 행선 문장 | 해당 없음 | 아니오 |
| sd `test_qg_review_readable.sh` 과제 2 Step 2 목록의 블록 | 지우기(동작 사라짐) · 바꾸기 | 답 이어지기 · 질문 블록 · 기록 틀 · 옛 qg 판 안내 | 해당 없음 | 아니오 |
| sd `test_conducting_loop.sh` 53 · 262–289 의 표시 줄 · 391–392 | 줄임(원소) · 지우기(동작 사라짐) | 걸음 7 의 qg 문장 · 표시 이름 · 표시 때 | 해당 없음 | 아니오 |
| sd `test_epic_conductor_skill.sh` 92 · 240 | 지우기(동작 사라짐) · 바꾸기 | 로드맵 relay 옮김 대조 · 규모 공식 | 해당 없음 | 아니오 |
| sd `test_superpowers_presence.sh` 29 · 96–99 | 바꾸기 — 걸음 5 를 읽는다(P7) | qg 없음 문장 자리 | 해당 없음 | 아니오 |
| sd `test_stage_words.sh` 끝 `some_in` 둘(`other_teams.py` · `intent_origin.py`) · `EXEMPT` 한 줄 | 줄임(원소) | 그 두 파일의 새 글자 · README 표지 목록 면제 | 해당 없음 | 아니오 |
| shared `fixtures/ask-sites.tsv` 140 · 170 | 지우기(동작 사라짐) | 의도 점검 질문 자리 두 곳의 라벨 규칙 | 해당 없음 | 아니오 |

`docs/removed-tests.md` 에 남길 것(과제 6): 「지우기(동작 사라짐)」 행 전부와, 「줄임」 행 가운데 단언이 다른 곳으로 옮겨지지 않고 사라지는 것(slot_files · publish_gh_two_files · one_pipeline_surface · heredoc_nonce · reconstruct-skill · sweep 표 · locks 락 4 · conducting_loop · stage_words). `TestSettingsKey` 의 `key=` 넓힘 줄은 「지금 지키는 것: 없음 — 받아들임(부르는 곳이 사라졌다)」(P8). 나머지는 「지금 지키는 것: 없음 — 받아들임(의도 점검 단계 제거)」.

---

### Task 1: 지휘자 리뷰 상태 스크립트에서 의도 점검 몫을 걷는다 (AC5 · AC6 · AC9)

**Files:**
- Modify: `plugins/spec-distill/scripts/qg_review_file.py` · `plugins/spec-distill/scripts/qg_review_archive.py` · `plugins/spec-distill/scripts/qg_review_state.py`
- Delete: `plugins/spec-distill/scripts/qg_answered.py` · `plugins/spec-distill/tests/test_qg_answered.py`
- Modify tests: `plugins/spec-distill/tests/qg_review_state_fixture.py` · `test_qg_review_state.py` · `test_qg_review_state_sweep.py` · `test_qg_review_state_walk.py` · `test_qg_review_file.py` · `test_qg_review_state_locks.sh`

**Interfaces:**
- Produces:
  - `qg_review_file.FORMAT_VERSION == "2"` · `ASK_KINDS == ("지적 목록을 얻지 못함", "고치지 않은 막는 지적", "두 번까지", "담당자가 옮긴 질문")` · `SECTIONS` 에 `거른 질문` 없음 · `HEAD_FIELDS` 에 `닫힘 표시` 없음 · `CLOSE_REASONS` 에서 `REASON_DESIGN` · `REASON_RESPLIT` 빠짐 · `Filtered` · `DESTINATIONS` · `FILTER_LISTS` · `NO_RECORD_BRANCH` · `MARK_*` 없음 · `Result.intent_line` · `Answer.record` · `Review.close_mark` · `Review.filtered_wrong/other` 없음.
  - `qg_review_archive.Outcome` 의 칸: `intent_line` · `filtered_wrong` · `filtered_other` · `asks` 없음. `INTENT_*` · `UNCOUNTABLE` · `UNASKED` · `FILTERED_HEAD` · `WRONG_HEAD` · `ASK_INTENT` 없음.
  - `qg_review_state.REASON_NAMES` 의 열쇠 `{1, 2, 3, 4, 7, 8}` · `ITEM_FIELDS` 의 열쇠에 `record_path` · `route` · `mark` 없음 · `PRE_SEND_FILES == (F.STATE_NAME,)` · `NEXT_ROWS` 에 R5 · R6a–R6e 없음(꼴 「기록 파일 쓰기」 없음).
  - 과제 2 의 문서가 이 이름들을 글로 적는다.

- [ ] **Step 1: 기준을 맞춘다.** `git fetch origin && git merge-base --is-ancestor fa7c4b82d origin/main` 이 rc 0 이어야 한다(#357 머지됨). 아니면 멈추고 「#357 이 아직 머지되지 않았다」 를 보고한다. rc 0 이면 `git rebase origin/main`. 그 뒤 `git diff fa7c4b82d origin/main --stat -- plugins/spec-distill/scripts/qg_review_*.py plugins/spec-distill/skills/epic-conductor/references/qg-review.md` 가 비지 않으면 바뀐 줄을 읽고 이 계획의 줄 번호를 글자로 다시 찾는다. `plugin.json` 두 판이 18.1.1 · 10.4.0 인지 본다(다르면 Global Constraints 의 판 규칙).

- [ ] **Step 2: 실패하는 테스트를 쓴다** — `test_qg_review_state.py` 에 넣는다:

```python
def test_intent_surface_gone(self):
    self.assertEqual(F.FORMAT_VERSION, "2")
    self.assertNotIn("의도 점검", F.ASK_KINDS)
    self.assertEqual(set(Q.REASON_NAMES), {1, 2, 3, 4, 7, 8})
    for kind in ("record_path", "route", "mark"):
        self.assertNotIn(kind, Q.ITEM_FIELDS)
    self.assertEqual(Q.PRE_SEND_FILES, (F.STATE_NAME,))
    self.assertNotIn("기록 파일 쓰기", {row.kind for row in Q.NEXT_ROWS})

def test_old_format_state_is_refused(self):
    # 판 1 로 쓴 상태 파일 — gate 는 rc 1, 까닭 줄에 「모르는 판이다」
    ...  # Rig 으로 열고 상태 파일의 `- 판: 2` 줄을 `- 판: 1` 로 바꾼 뒤 gate
    self.assertEqual(rc, 1)
    self.assertIn("모르는 판이다", out)

def test_range_mismatch_closes_gate_reason_3(self):
    # result.md 의 ## 범위 start/end 가 보낸 범위와 다르다 — 결과 「얻지 못함」 · 관문 까닭 3 · 어긋남 줄 꼴
    ...
    self.assertIn("결과가 보낸 범위의 것이 아니다(%s..%s)" % (seen_start[:8], seen_end[:8]), shown)
    self.assertIn("까닭 3", gate_out)
```

`NEXT_ROWS` 의 행 객체에 `kind` 가 없으면 그 표에서 꼴 글을 꺼내는 실제 이름으로 쓴다. 셋째 단언의 「까닭 3」 꼴은 `gate` 출력의 실제 까닭 줄 꼴에 맞춘다.

- [ ] **Step 3: 지울 케이스와 고칠 케이스를 정리한다** — `test_qg_review_state.py`:
  - 지운다(16): `test_reopen_after_design_mark` · `test_back_range_from_result_scope_when_intent_blank` · `test_back_filtered_lists_split` · `test_back_intent_only_unasked` · `test_back_intent_unreadable_does_not_block` · `test_close_no_blocking_after_answers` · `test_close_wrong_choice_routes` · `test_unrouted_wrong_choice_stays_returned` · `test_open_refuses_closed_review_with_wrong_choice` · `test_intent_answer_needs_record_path` · `test_unanswered_intent_leaves_asks` · `test_wrong_choice_withdraws_two_max` · `test_pick_with_wrong_list_no_two_max` · `test_mark_rejected_on_wrong_reason` · `test_gate_other_filtered_only_opens` · `test_answer_then_cut_before_record`.
  - 고친다(23): `test_cap_counts_only_obtained_rechecks`(표시 사슬 229–238 뺌) · `test_inconsistent_state_refused`(「기록 경로 빔」 갈래 뺌) · `test_back_obtained` · `test_back_no_verdict` · `test_back_trivia_closes_zero` · `test_back_not_certified_is_not_obtained` · `test_back_moves_originals_without_pr_body`(`write_intent_return` · `intent_line` · 거른 목록 뺌) · `test_back_range_mismatch`(의도 · 거른 목록 뺌, 어긋남 줄 꼴 단언 더함) · `test_back_closes_when_nothing`(담당자 질문 subtest 남김) · `test_back_at_cap_adds_two_max`(「거른 「잘못 골랐다」 목록」 갈래 뺌) · `test_back_without_pyyaml`(`UNCOUNTABLE` 뺌) · `test_close_rereview_waits_for_pending_return` · `test_close_resend` · `test_close_epic_stop_even_with_asks` · `test_record_input_and_stage_refusals` · `test_worker_question_not_failed` · `test_approval_has_every_answer_left_and_reason`(질문 종류 `INTENT` → `담당자가 옮긴 질문`, `record_path` 항목 뺌) · `test_epic_stop_reanswer_reopens`(`close_mark` 뺌) · `test_gate_each_reason`(5 · 6 갈래 지움, 4 의 질문 종류 바꿈, 번호는 P1) · `test_next_failed_review_asks`(「의도 점검만 셀 수 없음」 subtest 지움) · `test_halted_and_resplit_wait`(R2 만) · `test_closed_but_gate_closed_rows`(R3b 만) · `test_asked_refused_until_mark`(에픽을 멈춤 · 사용자가 남김 둘만 — 이름은 그대로).
  - 모듈 상수 `RECORD` · `NO_BRANCH` · `UNCOUNTABLE` · `INTENT` · `EARLIER` 와 `answer()` 의 `record` 인자를 지운다. 도우미 `sending`(1494–1498)은 `qg-answered*` 파일을 쓰지 않는다. `display_reviews` 의 금지 목록에서 `RECORD` · `--answered` 를 뺀다.
  - `qg_review_state_fixture.py`: `INTENT_LEAD` · `RETURN_KEYS` · `QUESTION_KEYS` · `PLAIN_KEYS` · `_PLAIN_BAD_START` · `_YAML_WORDS` · `_q` · `_scalar` · `write_intent_return` 을 지우고, `write_result` 의 `filtered` · `wrong` · `over` 인자와 `## intent-critic` 블록을 뺀다.
  - `test_qg_review_state_sweep.py`: `ORDER` · `TABLE_ROWS`(26 → 20) · `EXPECTED` · `KINDS` · `RETURNED` · `CLOSED` · `AFTER`(R4 는 R5 가 아니라 실제 다음 행을 가리키게) · `BUILD` · `DO` · `ASKED_REFUSED`(`n == 2`) 에서 R5 · R6a–R6e 를 빼고, `b_r4_intent` · `b_r5` · `b_r6a_returned` · `b_r6a_closed` · `_wrong_closed` · `b_r6b`–`b_r6e` · `do_r5` · `do_r6a` · `do_r6b` · `do_r6d` · `resplit_then_open` · `test_asked_accepted_after_mark` · `test_resplit_mark` 를 지운다. `test_closed_reasons_sweep` 의 `REASON_DESIGN` · `REASON_RESPLIT` 행 · `test_cap_cases` 의 「거른 「잘못 골랐다」」 subtest 를 뺀다. 머리 문서(1–33)의 행 수 · 이름을 맞춘다.
  - `test_qg_review_state_walk.py`: `qg_finishes`(145)에서 `write_intent_return` 을 뺀다.
  - `test_qg_review_file.py`: `full_review`(25–52) · `test_roundtrip_all_fields` · `test_malformed_state_is_unreadable` 에서 닫힘 표시 · 거른 질문 · 의도 점검 줄 · 답의 기록 칸을 뺀다. 판 단언은 `"2"`.
  - `test_qg_review_state_locks.sh`: 락 3 `reason-words` 를 지운다. 락 4 `qg-file-shape` 에서 `intent_critic` import · `## intent-critic` 머리 · `_filtered` · `## 돌려주는 꼴`/`INTENT_*`/`_intent` 몫을 빼고 판정 · 범위 · 고칠 목록 · 합치기 전 목록 몫은 둔다. 락 5 `no-paths` 의 `live` 낱말과 양의 짝 루프는 `--suite-lock` 하나로, 금지 목록에서 `--answered` 를 뺀다. 끝 `assert_eq "$locks" "5"` → `"4"`.
  - `test_qg_answered.py` 와 `qg_answered.py` 를 `git rm` 한다.

- [ ] **Step 4: 실패를 본다** — `cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_qg_review_state -v 2>&1 | tail -30`. 기대: `test_intent_surface_gone` · `test_old_format_state_is_refused` FAIL(판이 `"1"` · 까닭 5 · 6 있음), 지운 케이스 이름 없음. 다른 케이스의 ImportError(fixture 에서 지운 이름)는 Step 5 뒤에 사라져야 한다 — 이 단계에서는 이름만 적어 둔다.

- [ ] **Step 5: 스크립트를 고친다** — 과제 Interfaces 의 이름 그대로. 자리:
  - `qg_review_file.py`: 상수 45–52 · 72–74 · 89 · 93 · `Filtered`(134–139) · 필드 114 · 155 · 169 · 174–175 · `check` 223–227 · 235–236 · 250–254 · 265–267 · `render` 304 · 309 · 317–321 · 326 · `_read_filtered`(425–428) · `_read_answer` 의 `기록` · `parse` 467–468 · 473–482 · 491–496 · 머리 문서. `FORMAT_VERSION = "2"`.
  - `qg_review_archive.py`: 19–21 · 27 · 32–34 · 37 · `Outcome` 46 · 48–50 · `_list_after` · `_intent` · `_one_line` · `_filtered` · `read_archive` 274–278 · 머리 문서 5–7. 어긋남 줄은 `seen_range` 를 앞 8자 둘로 싣는다(P3) — 지금 이미 그러면 그대로 둔다.
  - `qg_review_state.py`: 상수 47 · 52 · 69 · 84–86 · `inconsistency` 236–241 · 257–258 · `_decide` 275–278 · 300–309 · `_has_wrong` · `_pending_record` · `close_if_ready` 의 `route` 인자와 651 · 662–669 · `_check_item` 749–757 · 773–776 · `Recorder` 784 · 788 · 794–796 · 829–830 · `record_path` · `set_route` · `mark` · 877–878 · 1002–1004 · `REASON_NAMES` 5 · 6 · `reasons()` 1064–1068 · `_e_r5` · `_e_r6a` · `_e_r6b` · `_e_open_after_mark` · `_e_r6d` · `NEXT_ROWS` R5 · R6a–R6e · `_review_values` 1404–1406 · `EARLIER_ANSWERED` · `pr_body_lines` 1601–1602 · `approval_lines` 1647–1653 · `_closing` 1559–1562. `counting_from`(201–206)은 표시가 없으니 첫 리뷰부터 센다 — 함수를 지우고 부르는 곳(`cap` · `counted_rechecks` · `reasons`)에 리뷰 목록 전체를 넘긴다. `apply_outcome`(498–522)은 두 번까지 조건을 `out.blocking and counted >= cap`, 닫힘 조건을 `not out.blocking and not asks` 로. `pick` 918 의 `not _has_wrong(rv) and` 를 뺀다. `PRE_SEND_FILES = (F.STATE_NAME,)` · `ASK_ORDER` 에서 `ASK_INTENT` 를 뺀다 · `refuses_asked` 는 `row.reason == 2`. `bare` · `run` 의 `set_route` 매핑을 뺀다.
  - 남은 낱말을 찾는다: `git grep -n -e '의도 점검' -e '잘못 골랐다' -e 'intent' -e 'route' -e 'record_path' -e '기록 브랜치' -e 'qg-answered' -- plugins/spec-distill/scripts/qg_review_*.py`. 기대: 0건(팀 `INTENT.md` 를 가리키는 `team_layout` 호출이 걸리면 그 줄만 남기고 보고에 적는다).

- [ ] **Step 6: 지나는지 본다** — `cd plugins/spec-distill/tests && for m in test_qg_review_state test_qg_review_state_sweep test_qg_review_state_walk test_qg_review_file; do PYTHONDONTWRITEBYTECODE=1 python3 -m unittest $m 2>&1 | tail -3; done` 와 `bash test_qg_review_state_locks.sh | tail -5`. 기대: 넷 모두 `OK`, 락 파일 실패 0. `git grep -n qg_answered -- plugins shared ':!**/CHANGELOG.md'` 의 남은 줄은 과제 2 · 3 의 글뿐이어야 한다(목록을 보고에 적는다).

- [ ] **Step 7: 변이로 이빨을 본다** — 커밋 뒤 `qg_review_state.py` 의 `refuses_asked` 를 `row.reason in (2, 3)` 으로, `reasons()` 에서 까닭 3 을 빼는 두 변이를 하나씩 넣고 `test_qg_review_state` 를 돌린다. 기대: 변이마다 하나 이상 FAIL. `git checkout HEAD -- plugins/spec-distill/scripts/qg_review_state.py` 로 되돌리고 `git diff HEAD --stat` 이 빈지 본다.

- [ ] **Step 8: 커밋** — `git add -A plugins/spec-distill/scripts plugins/spec-distill/tests && git commit -m "refactor(spec-distill): 머지 앞 리뷰 상태에서 의도 점검 답 · 행선 · 표시를 걷는다"`(끝에 Co-Authored-By 줄).

### Task 2: 지휘자 qg-review.md 를 두 자리로 줄인다 (AC5 · AC6)

**Files:**
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`
- Modify tests: `plugins/spec-distill/tests/test_qg_review_reference.sh` · `test_qg_review_readable.sh` · `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Consumes: 과제 1 의 이름(관문 까닭 번호 · `record` 종류 · `next` 의 꼴).
- Produces: qg-review.md 의 절 — `## 호출 줄` · `## 자리`(`### 한 박자` · `### 이미 보낸 것` · `### 보내지 못했거나 셀 수 없이 끝난 리뷰` · `### 이름으로 청함` · `### 스위트 잠금`) · `## 머지 앞 리뷰 상태` · `## 담당자` · `## 돌아왔을 때` · `## 되돌리기` · `## 보관`. 과제 3 이 이 절 이름을 가리킨다.

- [ ] **Step 1: 락을 먼저 고친다(새 문면의 양성 단언)** — `test_qg_review_reference.sh` 에:
  - 호출 줄 리터럴: `/quality-gates:quality-pipeline range <시작 커밋>..<끝 커밋> --suite-lock '<스위트 잠금 경로>'`(AC5).
  - 자리 표 머리 `| 자리 | 언제 | 시작 | 끝 |` 와 행이 정확히 둘(`머지 앞` · `이름으로 청함`).
  - 다시 부르기 예외 문장에 `--suite-lock` 이 있고 `--answered` 가 없다.
  - 담당자 보내는 글의 복사 목록이 `result.md · findings-pre-merge.yaml(있으면)` 이고 `intent-return.md` 가 없다.
  - `## 돌아왔을 때` 에 세 갈래 공시 — `셀 수 없음 — ` · `결과가 보낸 범위의 것이 아니다(` · 관문 까닭 3 과 「리뷰가 지적 목록을 얻지 못했을 때」 질문으로 간다는 문장(AC6). 음: 그 절에 `막는 지적 없음` 으로 넘어가는 문장이 없다.
  - 처분 줄(`**처분** — consumer=orchestrator`)의 disclosure 에 `의도 점검` · `거른 질문` 이 없다.
  - 그 뒤 과제 판정 표대로 지울 블록(26–32 · 81–84 · 92–100 · 147–218 · 230–245 · 433–474 · 606–611 · 619–633 · 649–663 · 923–964 · 990–1001 · 1021–1026)을 지우고, 바꿀 블록(2–23 의 절 머리 루프 · 44–74 · 85–91 · 110–126 · 141–146 · 219–229 · 246–348 · 354–432 · 480–518 · 664–702 · 739–808 · 981–989 · 1027–1030 · 1058–1079)을 새 절 이름 · 새 문면으로 맞춘다. 판정 표의 「바꾸기」 블록은 단언을 지우지 않고 대상 글자만 바꾼다.
  - `test_qg_review_readable.sh`: 지울 블록 call-line-answered(61–66) · answered-script-order(78–97) · self-filter-gone(98–105) · report-only-wrong-list(106–110) · degrade-lines(130–132) · D34(133–137) · recheck-intent-answered(141–148) · filtered-count(271–277) · record-template-3(278–290) · record-route-required(291–299) · answer-label-only(300–308) · words-in-qr(405–410). 바꿀 블록 back-contract-3(73–77 → `result.md` 읽기) · context-head(`물을 것:` 줄 없음) · question-block(183–208 → 남는 질문 종류만) · result-line-cases(243–255) · back-no-file-split · reenter-*(329–362) · carry-original-onward · skill-show-line · deps-min-qg(418–423, 최소 판 19.0.0) · deps-low-qg(439–441) · readme-new-words · readme-matches-behavior(450–460). 머리 주석의 전제 문장(「넘기는 답 · 돌려주는 꼴 3판」)을 새 전제로 바꾼다.
  - `shared/tests/fixtures/ask-sites.tsv` 170 행(`**의도 점검 질문.**`)을 지운다. 171–173 행은 둔다.

- [ ] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_qg_review_reference.sh 2>&1 | grep -c '^  ✗\|FAIL\|^no '` 를 돌리고 실패 줄을 적는다(출력 꼴에 맞춰 센다). 기대: 새 양성 단언이 RED(호출 줄 · 자리 표 · 복사 목록 · 세 갈래).

- [ ] **Step 3: qg-review.md 를 고친다** — 설계 지휘자 1–5 그대로. 절마다:
  - 지운다: `### spec 승인 앞`(76–85) · `### 로드맵 끝`(96–109) · `### 기록 파일`(405–470) · `### 기록 브랜치`(471–491) · `### 이미 답한 것`(492–505) · `## 「잘못 골랐다」 의 행선`(550–564) · `## 묻기` 의 질문 블록 · 질문 틀(512–548). `## 묻기` 에 남는 글이 없으면 절째 지운다.
  - `## 호출 줄`: 위 리터럴로. 17 의 `--answered` 문장을 지우고 `--suite-lock` 문장은 둔다.
  - `## 자리`: 표를 네 칸 두 행으로. `### 한 박자` 36 · 40 · 42 · 44 에서 spec 승인 앞 · 「이미 답한 것」 파일 만들기 · 로드맵 리뷰를 뺀다.
  - `### 이미 보낸 것`: 자동 자리는 머지 앞과 그 좁은 재리뷰 둘이고 둘 다 상태 파일(`next`)이 횟수를 정한다는 문장으로 줄인다. 닫힌 로드맵 문단(52)은 대신할 표지 없이 지운다. 「보고 없이 다시 들어왔을 때」(66)는 `back` 이 보관 폴더의 `result.md` 로 가른다는 문장으로 둔다.
  - `### 보내지 못했거나 셀 수 없이 끝난 리뷰`: 「셀 수 없음」 의 원인을 「결과 파일을 옮기지 못함 · 판정 없음 · 범위 어긋남」 으로, 90 의 spec · end 글자와 그 셈을, 94 의 기록 브랜치 PR 갈래를 뺀다. 쌓인 기록 한 줄은 모든 리뷰의 `<자리 글자> · <범위> · <판정 줄> · <보관 폴더 이름>` 이다(설계 지휘자 5).
  - `### 이름으로 청함`: 설계 지휘자 3 의 네 갈래. 112 · 115 · 123 의 「잘못 골랐다」 · 기록 자리 글을 뺀다. 123 의 「표시 없는 「잘못 골랐다」」 거절 갈래를 뺀다(「에픽을 멈춤」 은 둔다).
  - `## 머지 앞 리뷰 상태`: `기록 파일 쓰기` 행 · `답 적기` 의 「행선」 · `record` 종류 표의 `record_path` · `route` · `mark` 행 · 169 의 「물을 의도 점검 질문」 · 170 · 207 의 의도 점검 문장 · 218 · 234 의 의도 점검 꼬리를 뺀다. 관문 까닭 표에서 5 · 6 행을 지운다(번호는 P1).
  - `## 담당자`: 252 의 `--answered` 다시 부르기 갈래와 보고 줄, 254 의 복사 목록(`result.md` · `findings-pre-merge.yaml`(있으면)), 256 의 의도 점검 결과 줄 · 원문 없음 · 거른 목록, 266 처분 줄 · 276 의 disclosure 에서 「의도 점검 결과와 질문」 · 「거른 질문 목록」 · 「질문 블록」. `### 결과 글` 에서 `물을 것:` 줄(286) · 290 의 spec · end 쉬운 이름 · 291 · 289 의 로드맵 리뷰 꼬리 · 294–297 · 323–324 · 326 · 328 · 330 의 로드맵 끝 · spec 승인 앞 갈래.
  - `## 돌아왔을 때`: 336 의 `--name roadmap` 꼬리, 344–354 의 `intent-return.md` 읽기 목록을 `back` 의 세 갈래로 바꾼다 — 얻음(판정 · 지적) · 얻지 못함(결과 파일 없음 · 판정 없음 · 범위 어긋남 — 「셀 수 없음 — <사유>」, 범위 어긋남의 사유는 `결과가 보낸 범위의 것이 아니다(<앞 8자>..<앞 8자>)`) · 리뷰할 것 없음. 얻지 못함은 담당자 보고가 있어도 지적을 싣지 않고, 머지 앞이면 관문 까닭 3 으로 닫혀 「리뷰가 지적 목록을 얻지 못했을 때」 질문으로 간다.
  - `## 되돌리기`: 361 의 의도 점검 문단 · 390 「좁은 재리뷰의 의도 점검」 문단을 지운다.
  - `## 보관과 기록 파일` → `## 보관`. 399 · 401 의 「이미 답한 것」 · 기록 파일 이름 · `roadmap` 대상을 뺀다.

- [ ] **Step 4: 남은 낱말을 찾는다** — `git grep -n -e 'intent-return' -e '의도 점검' -e '의도다' -e '잘못 골랐다' -e '기록 브랜치' -e 'spec-resend' -e 'roadmap-end' -e 'premerge-resend' -e 'qg_answered' -e 'qg-answered' -e '--origin' -e '--answered' -e '로드맵 끝' -e 'spec 승인 앞' -e 'reviews/' -- plugins/spec-distill/skills/epic-conductor/references/qg-review.md`. 기대: 0건.

- [ ] **Step 5: 지나는지 본다** — `bash plugins/spec-distill/tests/test_qg_review_reference.sh | tail -3` · `bash plugins/spec-distill/tests/test_qg_review_readable.sh | tail -3` · `bash shared/tests/test_ask_recommendation.sh | tail -3`. 기대: 셋 모두 실패 0. readable 의 deps · readme 블록이 과제 3 의 글을 기다리면 그 단언만 RED 로 남기고 이름을 적는다 — 과제 3 Step 5 에서 GREEN 이어야 한다.

- [ ] **Step 6: 커밋** — `refactor(spec-distill): 지휘자 qg 리뷰를 머지 앞 · 이름으로 청함 두 자리로 줄인다`.

### Task 3: 지휘자 걸음 글 · skill · 규모 줄 · README · 의존 표 (AC5 · AC8)

**Files:**
- Modify: `plugins/spec-distill/skills/epic-conductor/SKILL.md` · `plugins/spec-distill/scripts/conductor_sync.py` · `plugins/spec-distill/references/conducting.md` · `conducting-step-1.md` · `conducting-step-3.md` · `conducting-step-5.md` · `conducting-step-6.md` · `conducting-step-7.md` · `conducting-manual.md` · `plugins/spec-distill/README.md` · `plugins/spec-distill/dependencies.md`
- Modify tests: `plugins/spec-distill/tests/test_conductor_sync.py` · `test_epic_conductor_skill.sh` · `test_conducting_loop.sh` · `test_superpowers_presence.sh`

**Interfaces:**
- Consumes: 과제 2 의 절 이름.
- Produces: 걸음 5 의 문장 `품질 게이트가 설치돼 있지 않을 때는 \`qg-review.md\` 의 \`## 호출 줄\` 대로 한다`(P7).

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - `test_conductor_sync.py` 의 `test_cache_change_is_shown`(361–362)에 `self.assertIn(" · agent 약 8 · ", scale)` 를 더한다(남은 에픽 1).
  - `test_epic_conductor_skill.sh` 240 의 리터럴을 `` '`8 × 남은 에픽 수`' `` 로, 92 의 `--name roadmap` 단언을 지운다. 40 의 `qg 담당자` 리터럴은 둔다.
  - `test_superpowers_presence.sh` 의 `S7` 섹션 읽기를 `^### 5\. 머지 전 확인$` 로 바꾸고 이름 · 라벨의 「걸음 7」 을 「걸음 5」 로(P7).
  - `test_conducting_loop.sh`: 53 의 걸음 7 리터럴 둘을 지우고, 262–289 의 `S.F.MARK_FOR_REASON` 줄 · 정규식 · 「없는 표시」 양성 대조를 빼고, 391–392 mark-timing-step3 을 지운다. 걸음 3 에 `## 「잘못 골랐다」 의 행선` · `mark` 가 없다는 음성 단언과, 걸음 3 의 spec 리뷰 줄이 `spec 리뷰:` 로 시작하고 「품질 게이트 리뷰를 끝낸다」 가 없다는 단언을 더한다.

- [ ] **Step 2: 실패를 본다** — `cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_sync -k cache_change -v` 기대 FAIL(`agent 약 9`). `bash test_epic_conductor_skill.sh | tail -3` · `bash test_superpowers_presence.sh | tail -3` · `bash test_conducting_loop.sh | tail -3` 기대 RED.

- [ ] **Step 3: 고친다.**
  - `conductor_sync.py`: `AGENTS_PER_EPIC = 8   # 계획 1 · 구현 1 · 통합 리뷰 1 · qg 담당자 3(머지 앞 1 · 좁은 재리뷰 기본 2) · spec 리뷰 한 라운드의 리뷰어 2`. `AGENTS_ROADMAP_END` 와 `scale_line` 의 그 덧셈을 지운다(P9).
  - epic-conductor `SKILL.md`: 123 의 공식 · 풀이를 `8 × 남은 에픽 수` · qg 담당자(에픽 PR 마다 머지 앞 1 · 좁은 재리뷰 PR 마다 기본 2 — 사용자가 더 열 수 있다) 합쳐 3 으로. 「spec 승인 앞 1」 · 「끝에 로드맵 끝 qg 담당자 1 을 더한다」 를 뺀다. 158 의 로드맵 끝 relay 문장을 지운다. 172 를 「qg 담당자가 돌려준 리뷰 결과는 `references/qg-review.md` 의 `### 결과 글` 틀대로 … 보인 뒤 묻고, 질문 문장 앞머리에 에픽 이름을 쓴다」 로(의도 점검 질문 · `## 묻기` · 「로드맵」 꼬리를 뺀다).
  - `conducting.md` 26 · 30 의 「읽을 것」 칸에서 `qg-review.md`(spec 승인 앞) · (로드맵 끝)을 뺀다.
  - `conducting-step-1.md` 5 · `conducting-manual.md` 11 의 의도 점검 질문 문장을 지운다. `conducting-manual.md` 27 의 로드맵 끝 qg 꼬리를 지운다.
  - `conducting-step-3.md`: 2 의 qg-review.md 「읽을 것」, 4 의 「잘못 골랐다」 · `mark` 문단, 8 의 「spec 리뷰를 부르기 전에 품질 게이트 리뷰를 끝낸다 — …따른다.」 문장을 지운다.
  - `conducting-step-5.md`: 4(판단)에 P7 문장을 더한다. 17 의 「· 의도 점검 답의 기록 파일은 로드맵의 기록 브랜치」 를 지운다.
  - `conducting-step-6.md` 7: 「절이 `qg 리뷰` 인 줄은 싣지 않고 둔다(로드맵을 닫는 PR 이 싣고 뺀다)」 를 「절이 `qg 리뷰` 인 줄도 다른 줄과 같이 싣는다」 로 — 로드맵을 닫는 기록 브랜치 PR 이 없어졌다.
  - `conducting-step-7.md`: 2 의 qg-review.md 「읽을 것」, 4 의 qg 문장, 5 의 qg 없음 문장 · 로드맵 끝 relay 옮김 대조 문장 · 「(로드맵을 닫는 기록 브랜치 PR 이 있으면 그 PR)」, 6 · 7 의 qg 글을 걷는다. 걸음 7 은 끝에서 끝 확인 → 지휘 기록을 실은 로드맵 수정 PR 이다(AC5).
  - `README.md`: 181 `qg_answered.py` 줄 · 423–425 한계 문단 · 435 의 `qg_answered.py` 반쪽 · 438 quality-gates 항목(자리 넷 → 둘(머지 앞 · 이름으로 청한 리뷰) · 호출 줄 · `--answered` · 3판 · 의도 점검 질문 문장)을 고치고, 「두 플러그인을 함께 올린다 — 새 qg 와 옛 지휘자면 지휘자 qg 리뷰가 셀 수 없음으로 끝난다」 와 설계 지휘자 8 의 「없을 때」 문장을 Prerequisites 에 싣는다. 120 P8 의 「에픽 브랜치의 기록은 답으로 읽지 않고」 구절을 뺀다. 182 의 `qg_review_archive.py` 설명이 `intent-return.md` 를 말하면 뺀다.
  - `dependencies.md`: 15 PyYAML 행의 「답 넘기기는 rc 5 로 … 질문이 더 나온다」 · 「의도 점검은 셀 수 없음으로 둔다」 를 빼고 「리뷰 상태의 「돌아옴」 은 합치기 전 지적 목록 대신 결과 파일의 고칠 목록에서 옮긴다 — 그렇다고 알린다」 로. 19 quality-gates 행의 「없을 때」 칸을 「지휘자의 품질 게이트 자리 둘(머지 앞 · 이름으로 청한 리뷰)이 자리마다 「품질 게이트 없이 간다」를 알리고 진행한다. 깔린 판이 19.0.0 보다 낮으면 qg 가 의도 점검 리뷰어(많아야 넷)와 다른 팀 읽기를 그대로 돌린다. 지휘자는 그 결과를 읽지 않으므로 비용만 든다 — quality-gates 를 19.0.0 이상으로 올린다. 깔린 판이 18.1.0(`--suite-lock` 이 처음 나온 판)보다 낮으면 …(옛 문장 그대로)」 로. 판 · 날짜 칸은 과제 6 이 잰다.

- [ ] **Step 4: 남은 낱말을 찾는다** — 과제 2 Step 4 의 패턴을 `plugins/spec-distill ':!plugins/spec-distill/tests' ':!plugins/spec-distill/CHANGELOG.md' ':!plugins/spec-distill/skills/intent-sync/SKILL.md'` 에 돌린다. 수 낱말도: `git grep -n -e '자리 넷' -e '9 ×' -e '+ 1` 대략' -e '맥락 머리 네 줄' -- plugins/spec-distill ':!**/tests/**' ':!**/CHANGELOG.md'`. 기대: 0건. `intent-sync/SKILL.md` 의 `ask --answered` 두 줄은 남는다(무관).

- [ ] **Step 5: 지나는지 본다** — Step 2 의 네 명령과 `bash plugins/spec-distill/tests/test_qg_review_readable.sh | tail -3`(과제 2 에서 남긴 deps · readme RED 가 풀렸는지). 기대: 모두 실패 0.

- [ ] **Step 6: 커밋** — `refactor(spec-distill): 걸음 글 · 규모 줄 · README 에서 지운 qg 자리를 걷는다`.

### Task 4: qg 의도 점검 단계를 지운다 (AC1 · AC2 · AC3 · AC4)

**Files:**
- Delete: `plugins/quality-gates/agents/intent-critic.md` · `skills/quality-pipeline/references/intent-critic.md` · `scripts/intent_critic.py` · `scripts/intent_answers.py` · `scripts/intent_origin.py` · `scripts/other_teams.py` · tests `test_intent_critic.py` · `test_intent_critic_wiring.sh` · `test_intent_return.py` · `test_intent_wide.py` · `test_intent_handed.py` · `test_other_teams.py` · `test_other_teams_review_records.py`
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `scripts/setup-qg.sh` · `scripts/review-diff.sh`
- Modify tests: `test_setup_qg.sh` · `test_review_diff.sh` · `test_slot_files.sh` · `test_publish_gh_two_files.sh` · `test_one_pipeline_surface.sh` · `test_heredoc_nonce.sh` · `tests/lib/reconstruct-skill.sh` · `test_plain_qg_templates.sh` · `test_v_requirements.sh` · `test_range_wiring.sh` · `test_publish_pipeline_wiring.sh` · `test_run_test_selection.sh` · `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Produces: SKILL Final verdict 끝 문장(아래 Step 1 의 리터럴) · R1 문장 · `setup-qg.sh` 가 `--origin` · `--answered` 를 `*)` 갈래로 거절(rc 1, stderr 첫 줄 `❌ 모르는 인자다(Unknown argument): <인자>`).

- [ ] **Step 1: 실패하는 테스트를 쓴다.**
  - `test_setup_qg.sh` 201 · 208–228 · 231–248 을 지우고 이 케이스로 바꾼다 — 두 인자 각각과 `range x --origin docs/a.md` 조합마다: rc 1 · stderr 첫 줄이 정확히 `❌ 모르는 인자다(Unknown argument): --origin`(또는 `--answered`) · 세션 폴더가 생기지 않음. 양성 짝: `range x` 만이면 rc 0. `--help` 출력에 `--origin` · `--answered` 가 없다(음) · `--suite-lock` 이 있다(양).
  - `test_plain_qg_templates.sh` 44–45: `assert_contains "$SF" "the publish result line (or its skip notice) is the run's last script output."` · `assert_not_contains "$SF" "return block"` · `assert_not_contains "$SF" "intent-critic"`.
  - `test_v_requirements.sh` 83–84: 새 R1 문장 `You do not edit working-tree files in this run, and you do not write to the repository.` 이 문장째 한 번 나온다.
  - `test_range_wiring.sh` 151–152: P0 단락에 `예외는 하나다 — 범위 모드는 P2b 의 리뷰 트리 펜스가 낸` 이 있고 `intent-critic` 이 없다. 문장 전체는 지금 SKILL 76 의 첫 예외 글을 그대로 쓴다.
  - `test_publish_pipeline_wiring.sh` 149–175: 심는 절 이름 `## intent-critic` → `## 다음 절`, 라벨의 「intent-critic 절」 → 「뒤 절」. 단언 수는 그대로.
  - `test_run_test_selection.sh` 567: `test_other_teams.py` → `test_doc_paths.py`.
  - `test_review_diff.sh` 344–383 을 지우고, 한 실행 뒤 세션 폴더에 `review-i1.mode` 가 없다는 음성 단언과 stdout 의 `mode:` 줄이 그대로라는 양성 짝을 둔다.
  - `test_slot_files.sh`: 판정 표의 원소를 뺀다(머리 guards · 40 · 43 · 73 · 78 · 84–85 `EXCEPTION` · 114 · 555 · 594 · 626 · 632). 499 · 507 은 `intent-slot-*` 씨앗과 그 지움 단언을 빼고 `review-i1-slot-*` 몫만 둔다. 514–525 `qg_names_slot` 목록에 `intent-slot-*` 가 있으면 뺀다.
  - `test_publish_gh_two_files.sh` 3 · 68–81: `TEAMS` 케이스와 허용 목록의 `other_teams` 를 뺀다.
  - `test_one_pipeline_surface.sh` 12 · 160 · 166 · `test_heredoc_nonce.sh` 119 · 166 과 `$IC` 를 쓰는 단언 · `tests/lib/reconstruct-skill.sh` 110–114(`keep_intent` 와 그 쓰임)에서 의도 점검 reference 를 뺀다.
  - `shared/tests/fixtures/ask-sites.tsv` 140 행을 지운다.

- [ ] **Step 2: 실패를 본다** — `bash plugins/quality-gates/tests/test_setup_qg.sh | tail -5` 기대: 두 인자가 rc 0 이라 RED. `bash plugins/quality-gates/tests/test_plain_qg_templates.sh | tail -3` 기대 RED.

- [ ] **Step 3: 고친다.**
  - `setup-qg.sh`: 76–93 의 두 갈래 · 161–163 도움말 줄을 지운다.
  - `review-diff.sh`: 27 · 31 의 mode 파일 말, 121 · 123 의 `$OUT_MODE` · 127 · 150 의 mode 쓰기와 옮기기(`&&` 사슬이 이어지게), `QG_NAMES` 239 `other-teams\.md` · 244 · 250 의 `|mode` · 246 `intent-slot-…` 줄을 지운다. 236 `intent\.md` · 245 슬롯 종류 `intent` 는 의도 출처라 둔다.
  - `SKILL.md`: frontmatter `description` 11–13 의 마지막 문장을 지우고, `argument-hint` 16 에서 `[--origin <경로>] [--answered <경로>]` 를 뺀다. 68–71 의 읽기 전용 목록에서 `intent-critic` 을 빼고 71 을 「차등 테스트의 두 축은 네가 직접 돌리고, 저장소에는 쓰지 않는다 — 세션 상태 폴더와 버리는 worktree 는 저장소 쓰기가 아니다.」 로. 76 P0 예외를 하나로. 99 `rm -f` 의 `"$RD/other-teams.md"` · 101 `intent-*` find 줄 · 111 · 115 설명(114 「첫째 `find` 줄」 은 하나뿐이라 「`find` 줄」 로). 125 `--origin` · `--answered` 문단. 흐름 그림 217 `├ Publish` → `└ Publish` 와 218 지움. 1395 를 「Then run [Publish](#publish) — the publish result line (or its skip notice) is the run's last script output. The session folder stays for the TTL GC.」 로, 1397 끝을 「After the publish result line, end with the user's next action — …」(뒤 글 그대로)로. 1528 의 `## intent-critic` 절 문장을 지운다. 1538–1545 넘김 블록과 Read 펜스를 지운다. 1555–1556 R1 을 Step 1 의 문장으로. 1571 「gh 는 세 스크립트만」 → 「두 스크립트만」, `other_teams.py` 와 답 커밋 문장을 뺀다. 1599 행의 「세 파일」 · `other_teams.py` 를 뺀다. 1605 IC1 행을 지운다.
  - 여섯 파일과 테스트 일곱을 `git rm` 한다.

- [ ] **Step 4: 남은 가리킴을 찾는다** — `git grep -n -e intent-critic -e intent_critic -e intent-return -e intent_answers -e intent_origin -e other-teams -e other_teams -e 'review-i[^ ]*\.mode' -e '--origin' -e '--answered' -e qg-intent-answers -e INTENT_ANSWERS_DIR -e INTENT_CRITIC_MAX_BYTES -e OTHER_TEAMS_MAX_BYTES -e INTENT_DOC_MARKERS -- plugins/quality-gates ':!plugins/quality-gates/CHANGELOG.md'`. 기대: README · state-file-format.md · switches.md 의 줄만 남는다(과제 5 몫). import 는 0건: `git grep -n -E '^\s*(import|from) (intent_|other_teams)' -- plugins shared` 기대 0건(AC3).

- [ ] **Step 5: 저장소 쓰기가 없는지 본다(AC4)** — `git grep -n 'git commit\|git -C [^ ]* commit' -- plugins/quality-gates/scripts plugins/quality-gates/skills/quality-pipeline`. 기대: 0건. `artifact_commit.sh`(artifact-critique)는 경로 밖이라 걸리지 않는다 — 걸리면 그 파일이 quality-pipeline 이 부르는 것인지 SKILL 에서 확인해 보고에 적는다.

- [ ] **Step 6: 지나는지 본다** — Step 1 의 qg 테스트 파일 전부를 `bash` 로, `bash shared/tests/test_ask_recommendation.sh` · `bash shared/tests/test_dispatch_disposition.sh` · `bash shared/tests/test_dispatch_name_defined.sh`. 기대: 실패 0. `test_run_test_selection.sh` 는 `uv` 가 없으면 「돌지 못했다」 로 RED — 그때는 그 사실만 적는다.

- [ ] **Step 7: 다른 플러그인 스위트를 본다** — `bash plugins/spec-distill/tests/test_qg_review_state_locks.sh | tail -3` · `bash plugins/spec-distill/tests/test_qg_review_readable.sh | tail -3` · `bash plugins/spec-distill/tests/test_stage_words.sh | tail -3`. 기대: 앞 둘은 실패 0. `test_stage_words.sh` 는 끝 `some_in` 둘(지운 두 파일)과 `EXEMPT` 가 RED 일 수 있다 — 과제 6 Step 1 이 고친다. 그 밖의 RED 는 멈추고 보고한다.

- [ ] **Step 8: 커밋** — `refactor(qg): 의도 점검 단계 · 인자 둘 · 다른 팀 읽기를 지운다`. 이 커밋은 페르소나 파일을 지운다 — 커밋 본문에 「지운 리뷰어는 판정 밖 조언자였고 판정 리뷰어 · 임계치는 그대로」 를 적는다.

### Task 5: qg 문서를 맞춘다 (AC7 · AC8)

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md` · `plugins/quality-gates/README.md` · `plugins/quality-gates/switches.md`
- Modify tests: `plugins/quality-gates/tests/test_plain_readme.sh`

- [ ] **Step 1: 테스트를 고친다** — `test_plain_readme.sh` 90–113 을 지운다. 대신 README 에 `### intent-critic` 으로 시작하는 머리가 0개이고 `## 의도 출처 (discover-spec.sh)` 머리가 1개라는 단언 둘을 둔다(음과 양).

- [ ] **Step 2: 실패를 본다** — `bash plugins/quality-gates/tests/test_plain_readme.sh | tail -3`. 기대: 음성 단언 RED(머리 넷이 있다).

- [ ] **Step 3: 고친다.**
  - `state-file-format.md`: 9–11 에서 「intent-critic 의 거른 질문 목록 머리 둘」 · 「intent-return.md 의 질문 칸 state」 를 뺀다. `## intent-critic`(72–95)을 지운다. `## 생명주기` 104–106 · 113 의 `review-i1.mode` · 114 · 130–132 를 뺀다. `## 돌려주는 꼴 — intent-return.md (3판)`(134–끝)을 지운다.
  - `README.md`: 11 「agent 다섯(…·intent-critic)」 → 「agent 넷(security-reviewer·code-recritic·artifact-critic·artifact-adversarial)」 · 12 의 Law 2 · C6 불릿 지움 · 66 의 「· 의도 점검의 근거」 · 81 · 101–104 · 121 구조 트리 줄 · 136 Cost Class 문장 · 251 흐름 그림(`├`→`└` 와 마지막 줄) · 402 gh 의 다른 팀 읽기 구절 · 447–450 설정 넷 · 473–522 의 절 넷을 지운다. `## 사전 요건` 에 설계 Rejected Alternatives 끝의 「두 플러그인을 함께 올린다 — 새 qg 와 옛 지휘자면 지휘자 qg 리뷰가 셀 수 없음으로 끝난다」 를 싣는다.
  - `switches.md` 19 와 README 431: 넷째 칸을 `없음 — 단계를 지웠다(19.0.0)` 로(P10). 두 줄은 바이트로 같다.

- [ ] **Step 4: 남은 낱말을 찾는다** — 과제 4 Step 4 의 명령. 기대: switches.md 19 · README 431 의 `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` 행만. `git grep -n -e '의도 점검' -e '의도다' -e '잘못 골랐다' -e 'return block' -e '돌려주는 꼴' -- plugins/quality-gates ':!plugins/quality-gates/tests' ':!plugins/quality-gates/CHANGELOG.md'` 기대: 같은 두 행만.

- [ ] **Step 5: 지나는지 본다** — `bash plugins/quality-gates/tests/test_plain_readme.sh` · `bash shared/tests/test_switch_tables.sh` · `bash plugins/quality-gates/tests/test_state_file_format*.sh 2>/dev/null` (있으면) · `bash plugins/quality-gates/tests/test_gate_era_prose_absent.sh`. 기대: 실패 0. `test_switch_tables.sh` 의 은퇴 20 · 합계 27 은 그대로여야 한다.

- [ ] **Step 6: 커밋** — `docs(qg): 상태 파일 꼴 · README · 끄기 변수 표에서 의도 점검을 걷는다`.

### Task 6: 부재 락 · 판 · 변경 기록 · 지운 테스트 기록 (AC7 · AC8 · AC9)

**Files:**
- Modify: `plugins/spec-distill/tests/test_stage_words.sh` · `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/dependencies.md`(판 칸) · `docs/removed-tests.md` · 설계문서 `## 미룸` 절(필요할 때)

- [ ] **Step 1: 부재 락을 쓴다(P6)** — `test_stage_words.sh` 의 python 블록에 정규식 둘을 더하고 `hits` 판단에 넣는다:

```python
GONE = re.compile(
    r"의도다|잘못 골랐다|의도 점검|intent-return|qg_answered|qg-answered|기록 브랜치|spec-resend|roadmap-end"
    r"|intent-critic|intent_critic|other-teams|other_teams|qg-intent-answers"
    r"|DEVBREW_QUALITY_GATES_(?:INTENT_ANSWERS_DIR|INTENT_CRITIC_MAX_BYTES|OTHER_TEAMS_MAX_BYTES|INTENT_DOC_MARKERS)"
)
GONE_ARGS = re.compile(r"--origin(?![-\w])|--answered(?![-\w])")
GONE_ARGS_FILES = ("plugins/spec-distill/skills/epic-conductor/references/qg-review.md",)
def gone_hit(rel, line):
    if GONE.search(line):
        return True
    return (rel.startswith("plugins/quality-gates/") or rel in GONE_ARGS_FILES) and bool(GONE_ARGS.search(line))
```

`EXEMPT` 의 README 표지 목록 줄(이제 없는 줄)을 지우고 끄기 변수 행 둘을 더한다 — `("plugins/quality-gates/switches.md", "| \`DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC\` | 의도 점검 | 은퇴 |", "은퇴한 끄기 변수 행 — 이름을 남겨 공시한다")` 와 같은 글의 README 짝. 면제 뒤 나머지 글 검사(`rest`)에도 `gone_hit` 을 넣는다. 끝의 `some_in` 둘(`other_teams.py` · `intent_origin.py`)을 지우고, 양의 짝 둘을 더한다: `some_in "plugins/quality-gates/skills/quality-pipeline/SKILL.md" "the publish result line (or its skip notice) is the run's last script output."` · `some_in "plugins/spec-distill/skills/epic-conductor/references/qg-review.md" "--suite-lock '<스위트 잠금 경로>'"`. 머리 주석 2–6 에 「지운 의도 점검의 낱말」 을 더한다.

- [ ] **Step 2: GREEN 과 이빨을 본다** — `bash plugins/spec-distill/tests/test_stage_words.sh | tail -5` 기대 실패 0. 커밋한 뒤 변이 넷을 하나씩: ① qg SKILL 끝에 `의도 점검` 한 줄 ② spec-distill `README.md` 끝에 `qg_answered` 한 줄 ③ qg `setup-qg.sh` 주석에 `--answered` ④ `plugins/spec-distill/skills/intent-sync/SKILL.md` 끝에 `--answered`(이것은 통과해야 한다 — 파일 제한의 양성 대조). 기대: ①②③ RED · ④ GREEN. 매번 `git checkout HEAD -- <파일>` 로 되돌리고 `git diff HEAD --stat` 이 빈지 본다.

- [ ] **Step 3: 판을 올린다** — quality-gates `plugin.json` `"version": "19.0.0"` · spec-distill `"11.0.0"`. CHANGELOG 맨 위에 `## [19.0.0] — <오늘>` · `## [11.0.0] — <오늘>`.
  - qg `### Removed`: 의도 점검 단계 · agent `quality-gates:intent-critic` · 인자 `--origin` · `--answered`(이제 모르는 인자로 멈춘다) · 답 파일과 답 커밋 · 다른 팀 읽기(`other-teams.md`) · 돌려주는 꼴 `intent-return.md` · 세션 파일 `review-i<N>.mode` · 설정 넷(「값을 정해 두었다면 더 읽지 않는다」) · 「남은 `docs/qg-intent-answers/` 는 지워도 된다」. `### Changed`: 실행은 저장소에 쓰지 않는다 · 끝 출력은 게시 줄이다 · 끄기 변수 행의 넷째 칸. 「두 플러그인을 함께 올린다 — 새 qg 와 옛 지휘자면 지휘자 qg 리뷰가 셀 수 없음으로 끝난다」.
  - spec-distill `### Removed`: qg 자리 둘(spec 승인 앞 · 로드맵 끝) · 호출 줄의 `--origin` · `--answered` · 의도 점검 질문 옮기기 · 「잘못 골랐다」 행선과 표시 · 기록 파일 · 기록 브랜치 · `scripts/qg_answered.py` · 관문 까닭 5 · 6 · `record` 종류 `record_path` · `route` · `mark`. `### Changed`: 결과 읽기는 보관한 `result.md` 하나 · 범위가 어긋나면 셀 수 없음이고 머지 앞이면 관문이 닫힌다 · 규모 줄 `8 × 남은 에픽 수` · 리뷰 상태 파일 판 2(「머지 앞 리뷰가 열린 PR 이 없을 때 올린다 — 옛 판 상태 파일은 읽지 못해 관문이 닫힌다」, P2 · P5) · 「도는 로드맵의 `## 기다리는 질문` 에 남은 의도 점검 줄은 `ledger drop` 으로, 기록 브랜치는 그대로 두거나 지운다」 · 「두 플러그인을 함께 올린다 …」.

- [ ] **Step 4: 의존 표 판을 잰다** — 깔린 quality-gates 가 19.0.0 이어야 잴 수 있다. `python3 plugins/spec-distill/scripts/check_deps.py measure --plugin-root plugins/spec-distill` 를 돌려 quality-gates 행의 판 칸이 무엇으로 잡히는지 본다. 19.0.0 이 아니면 손으로 고치지 않고 「잴 수 없음 — 깔린 qg 가 19 가 아니다」 를 보고에 적는다(설치 뒤 다시 잰다 — 미룸 표에 올린다).

- [ ] **Step 5: 지운 테스트를 적는다** — `docs/removed-tests.md` `## 항목` 끝에 판정 표의 기록 대상 행마다 한 줄씩, 그 파일의 줄 꼴(`- <날> · <파일[ · 케이스]> · 지키던 것: … · 판정: … · 지금 지키는 것: … · PR #<번호>`). PR 번호는 PR 을 연 뒤 채운다.

- [ ] **Step 6: 판 · 변경 기록 락을 본다** — `bash shared/tests/test_changelog_integrity.sh | tail -3` · `bash shared/tests/test_switch_tables.sh | tail -3`. 기대: 실패 0.

- [ ] **Step 7: 커밋** — `chore(qg): 의도 점검 걷어내기 판 19.0.0 · 11.0.0 과 부재 락`.

- [ ] **Step 8: 머지 전 확인(한 번)** — 전체 스위트 `tools/suite/run-all.sh`(레포가 정한 잠금 명령으로). 실패가 나면 이 브랜치 탓인지 `origin/main` 에서 같은 테스트를 돌려 가른다 — 이 브랜치 탓이면 고친다. 그 뒤 `claude plugin validate plugins/quality-gates` · `claude plugin validate plugins/spec-distill`. 설계 Verification Plan 3 의 걸어 보기(작은 브랜치에서 `/quality-gates:quality-pipeline` 를 돌려 게시 줄 뒤 질문 창 없이 끝나고 새 커밋이 없는지)는 깔린 판이 19 여야 하므로 PR 본문의 「머지 뒤 확인」 으로 남긴다.

- [ ] **Step 9: 마지막 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC1–AC9 를 싣고, 리뷰가 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐 가운데 하나)로 보고하게 한다. 같은 리뷰가 설계 `## 있는 것 검토` 가 고른 것(qg `result.md` 의 `## 판정` · `## 범위` · 지휘자 「보고 없이 다시 들어왔을 때」 → 이제 `back` · 걸음 7 의 로드맵 수정 PR 갈래 · 은퇴한 끄기 변수 행)을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻는다. 리뷰어 입력에 Review Focus 다섯과 「과제 사이 이음매(qg 끝 흐름 → 지휘자 결과 읽기 → 관문)를 끝에서 끝으로 따라 읽어라」 를 싣는다. 보고를 git 이 추적하지 않는 파일(`.claude/qg-remove-intent-critic/ac-report.md`)에 적는다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서에 `## 미룸` 표(항목 · 이유 · 받는 곳)를 만들어 올린다. PR 을 만들기 전에 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.3.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-30-qg-remove-intent-critic-design.md .claude/qg-remove-intent-critic/ac-report.md` 를 돌려 경고를 사용자에게 보인다.
