# 원문 그대로 보이기와 화면 글 줄이기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 화면에 원문을 그대로 · 빠짐없이 · 두 번 보이게 시키던 skill 글을 걷어, 무엇을 얼마나 보일지를 모델이 정하게 한다 — 스크립트 · agent · 관문이 되읽는 글자와 짧은 알림은 그대로 둔다.

**Architecture:** 글을 고치는 일이다. 줄마다의 판정과 「전 · 후」 글자는 부록 자리 표(`2026-12-08-screen-text-reduce-sites.md`)가 정본이고, 과제는 그 표의 B 번호를 파일 묶음별로 나눠 고친다. 스크립트는 `qg_review_state.py` 의 `render --kind approval` 갈래와 그 갈래를 부르던 `pr_confirm.py` 를 지운다. 걷은 자리에 새 문장 · 틀 · 검사를 넣지 않는다.

**Tech Stack:** Markdown(skill · reference) · Python 3(`qg_review_state.py` · unittest) · bash 테스트 · `claude plugin validate`.

**Spec:** `docs/superpowers/specs/2026-12-05-screen-text-reduce-design.md` — 실행하는 쪽은 이 계획 · 부록 자리 표 · 설계문서 셋을 함께 읽는다.

## Global Constraints

- 지운 자리에 다른 문장을 넣지 않는다. 문장이 지워져 앞뒤가 끊기면 이어 주는 낱말만 고친다(설계 §2).
- 걷은 자리에 새 화면 틀 · 표 · 요약 규칙 · 검사가 없다(AC8). seed 본문에 칸 존재 검사를 더하지 않는다.
- 스크립트의 동작 변경은 `qg_review_state.py` 의 approval 갈래 삭제와 `pr_confirm.py` 삭제뿐이다(AC7). `qg_review_file.py` · `merge_prep.py` 는 주석 한 줄씩만 고친다.
- 글자는 부록 B 의 「전 · 후」 그대로다. 표에 없는 문장을 고치게 되면 멈추고 리더에게 묻는다.
- 「남긴다 · 범위 밖」 행의 글자는 PR 앞뒤로 같다(AC6).
- 끄는 스위치 질문(SKILL.md 진입 단계의 「계속할까?」 — 지금 8곳): 질문 문장 · 선택지 이름 · 「추천을 달지 않는다 — …」 구절은 글자 그대로 둔다. 보안 컨트롤이다.
- 비밀값 확인 질문(`finishing.md` 104–105행): 선택지 이름과 질문 문장을 바꾸지 않는다. 「「비밀값이 아니다 — 그대로 싣는다」면 그 값을 원문 글자 그대로 첫 칸에 싣는다 — 결과물과 그 사본에 실려 B-3 의 커밋 펜스로 git 이력에 남는다.」 도 글자 그대로 둔다.
- 역할 파일(`plugins/*/agents/*.md`)은 고치지 않는다. `relay-checker.md` 는 손으로 고치지 않는다 — 승인된 표의 글자대로만(부록 E: 걷는 행 없음).
- 플러그인은 셋이다(spec-distill · quality-gates · project-init). 설계의 「넷」 과 plugin-audit 행은 뺀다.
- 판 번호는 숫자로 박지 않는다. 올림 폭만 정했다 — spec-distill 마이너 · quality-gates 마이너. project-init 은 올리지 않는다(설치본이 바뀌지 않는다). 숫자는 PR 을 열 때 기본 브랜치의 판에서 센다.
- 테스트는 과제가 적은 파일만 돌린다. 전체 스위트는 구현 담당자가 돌리지 않는다 — 머지 전 대조에서 한 번 돈다. 꼭 돌려야 하면 리더가 보낸 글에 있는 공유 스위트 잠금 줄로만 돌린다(하위 agent 에 보내는 글에도 그 줄을 그대로 싣는다).
- 테스트 · 셸 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- 커밋은 Conventional Commits(설명은 한국어), pathspec 으로 한다. push 는 리더가 정한다.

## Review Focus

설계가 품고 있지만 과제의 테스트가 그냥은 닿지 않는 다섯이다. 줄마다 그것을 무는 확인을 맡은 과제에 넣었다.

1. **옛 판을 읽은 지휘 세션이 `render --kind approval` 을 부른다** — 세션은 시작 때의 판을 쓴다. 조용히 빈 글이 아니라 인자 오류(종료 코드 2)와 받는 종류 이름이 나와야 한다 → Task 3 의 `test_render_refuses_approval_kind`. 옛 판의 걸음 5 는 `pr_confirm.py` 도 부른다 — 파일이 없어 그 호출이 실패하는 것은 받아들인다(조용히 빈 글이 아니다).
2. **상태 파일이 없는 「qg 없음」 PR 에서 `render --kind pr-body --no-qg`** — 거절(종료 코드 4)이고, 사유에 지운 갈래(`--kind approval`)를 권하는 말이 남지 않아야 한다 → Task 3 의 `test_render_no_qg_without_state_is_refused`.
3. **걸음을 지우다 관문 문장까지 지운다** — 「리더가 쓰지 않은 고침이 있으면 머지 명령 줄을 내지 않고」 와 `confirm --confirmed <확인할 끝>` 문장이 걸음 5 에 한 번씩 남아야 한다 → Task 2 의 고친 `once 5` 셋과 변이 넷.
4. **같은 문장이 세 skill 에 있는데 하나만 고친다** — 질문 재료 문장(B24–B26)은 세 파일이 같은 글자여야 한다 → Task 7 의 `test_plain_gate_templates.sh` S1.
5. **사유가 둘 이상인 qg 판정** — 머리의 괄호는 첫 사유만 싣는다. 전부가 글자로 나오는 `reasons:` 줄이 정리 과정에서 빠지지 않아야 한다. 글만으로는 테스트가 닿지 않는다 → Task 9 의 손 확인 둘째에 「사유가 둘 이상인 실행」 을 조건으로 넣었다.

---

## 다시 확인 — 설계와 달라진 자리

기준은 `061088c62`(기본 브랜치 `681fdafa8` 을 합친 트리 — E2 PR #391 머지 뒤)다. 달라진 것은 수 · 줄 번호 · 플러그인 수이고, 설계의 글자나 수용 기준을 바꿔야 풀리는 차이는 아래 「설계에 없던 결정」 과 부록 D 로 올렸다.

| 설계가 적은 것 | 지금 |
|---|---|
| 첫 식 전체 319줄(spec-distill 243 · quality-gates 47 · plugin-audit 11 · project-init 2 · shared 16) | 312줄(241 · 49 · 0 · 2 · 20) |
| 첫 식 글 파일 229 · 스크립트 83 | 223 · 83 |
| 둘째 식 50줄 · 파일 20 · 둘째 식에만 걸리는 줄 41 | 49줄 · 20 · 40 |
| (적지 않음) 두 식 합 | 263줄 · 파일 41 |
| 그 낱말을 무는 테스트 파일 206 | 204 |
| agent 정의 파일 일곱(+ 둘째 식 하나) | 다섯(+ 하나) — plugin-audit 셋이 사라지고 `relay-checker.md` 가 새로 걸린다 |
| 플러그인 넷 · `claude plugin validate` 넷(AC12 · AC13) | 셋 |
| README 한계 문단 425행 | 432행 |
| `conductor-dispatch.md` 의 가리킴 하나 | 같은 꼴이 `conductor-remote.md` 35행에도 있다(B11) |
| `steelman.md` 의 걷는 문장 셋 | 화면 제시 절(Step 3)에 같은 꼴 하나가 더 있다(99행 — B20) |
| `team-files.md` · `roadmap-draft/SKILL.md` 를 고칠 파일로 들었다 | 걷는 행이 없다 — 고치지 않는다 |
| 미룸 표 E5 행 | 「하지 않음」 으로 이미 고쳐져 있다 |

### 둘째 다시 확인 — 2026-12-19

리더가 구현을 보내기 전에 다시 봤다. 새 기준은 `49e81f6f2`(기본 브랜치 `13005d8a5` 을 합친 트리 — E3 의 PR #459 와 그 뒤의 #467 머지 뒤)다. 아래 「설계에 없던 결정」 의 줄 번호와 부록의 줄 번호는 새 기준의 것이다.

| 처음 기준(`061088c62`)에서 | 지금 |
|---|---|
| 두 식 합 263줄 · 파일 41 | 263줄 · 파일 43 — 글자가 그대로인 줄 251, 사라지거나 바뀐 줄 12, 새 줄 12. 새로 걷을 줄은 없다(부록 A). 그 뒤 #467 이 들어와 한 줄이 더 걸린다(`finishing.md` 149행 — audit 에 옮겨 쓰는 글 · 범위 밖) — 264줄 |
| `shared/style/plain-language.md` 를 고친다(B1 · B2 · 설계 §7) | 파일이 없다 — E3 이 지웠다. 설계 §7 은 하지 않는다(승인 뒤 고침). B1 · B2 를 뺐다 |
| 걸음 5 의 승인 기록 다시 보이기 문장(10행) | 11행이고 `pr_confirm.py` 를 부르는 문장으로 바뀌었다(PR #396). 사용자가 스크립트까지 없애기로 했다(2026-12-19) — B46–B49 · T22–T26 |
| 걸음 5 의 스위트 대조 · 통합 리뷰 문장(6행 · `epic-conductor/SKILL.md` 124 · 136행) | 머지 준비 담당자의 지시서(`merge-prep.md` 36 · 106행)로 옮겨 갔고 결과 파일에 적는 글이 됐다 — 범위 밖 |
| 판 올림 셋(spec-distill · quality-gates · project-init) | 둘 — project-init 은 설치본이 바뀌지 않는다 |
| 못 가름 한 줄(부록 D) | 닫았다 — 사용자 2026-12-08 「남긴다」 |
| 테스트 표의 줄 번호 | 새 기준으로 옮겼다. T17 의 겹침 근거(93행의 부재 짝)는 E3 이 그 단언을 지워 고쳐 적었다 |

## 설계에 없던 결정

계획이 정한 것이다. 사용자가 계획 검토에서 본다.

1. **판정 이름 「고친다」**(Deferred a542cc16). 설계가 글자를 정했거나 걸음 이름을 따라 고치는 행은 「남긴다」 가 아니라 「고친다」 로 적는다. AC6 의 글자 대조는 「남긴다 · 범위 밖」 행만 본다. 고친 뒤에도 식에 걸리는 줄은 부록 B 에 「남는 몫」 의 판정을 적었다(AC3).
2. **식을 넓히지 않는다**(Deferred b68f1045). 식 밖의 같은 꼴은 이 PR 이 고치는 파일을 읽어 찾고 부록 C 에 올렸다. 고치지 않는 파일까지 넓히지 않는다.
3. **좁힌 문장의 글자**(Deferred fccf272b). 설계 §1 셋째 불릿 · §6 · §8 이 「좁힌다」 고만 적은 자리의 글자를 계획이 정했다 — B24–B26 · B30 · B32 · B40. AC8 의 더한 줄 목록은 이 좁힌 문장을 포함해 읽는다.
4. **`reviewing-document.md` 46행의 앞머리**(Deferred 861ae671). 공통 지침의 문장(E3 이 그 파일을 지웠다)을 인용한 「…의 예외는 이 자리의 두 칸뿐이다.」 를 지우고 규칙 넷은 남긴다(B41). 그 줄을 무는 단언은 남는 글자로 줄인다(T20).
5. **`intent-sync` 게이트 앞 공시**(Deferred 74ad6487). 먼저 나오는 자리(검사 셋을 돌기 전)를 남기고 게이트 앞 글의 둘째 자리를 지운다(B29). 되살리기 질문이 끼어 턴이 갈려도 걷는다 — 되살리면 seed 가 고쳐져 검사 셋을 1번부터 다시 거치며 이 절로 돌아와 새 줄을 보이고(내용이 바뀐 뒤의 새 출력), 「그대로 둔다」 면 줄이 그대로라 사용자가 방금 보고 정한 것이다.
6. **미룸을 받는 곳**(Deferred 0459cd4a). 설계 `## 미룸` 표가 이미 행마다 받는 곳을 적었다(E6 · E7 · 하지 않음 · 받는 에픽 없음). 계획은 표를 바꾸지 않는다.
7. **걷기 전후 본보기**(Deferred 010609ad). 설계 「걷으면 달라지는 화면」 의 qg 본보기가 이미 합성 출력 전체와 「모델이 정리한 지적 본문」 을 적는다. skill 글에는 싣지 않는다.
8. **설계가 꼽지 않은 줄 넷을 같은 규칙으로 고친다** — B11(`conductor-remote.md` 39행) · B20(`steelman.md` 99행) · B45(`conducting-manual.md` 15행의 「그대로」) · B5(`conducting-team.md` 16행의 「원문 그대로」).
9. **`render` 의 `--no-qg` 인자는 남긴다.** `gate` · `next` 와 함께 넘기는 인자이고(`qg-review.md`), 상태 파일이 있을 때의 알림 줄이 `render` 에서도 난다. 상태 파일이 없으면 종류와 상관없이 거절한다.
10. **자리 표를 따로 된 파일로 둔다.** 천 줄 남짓이라 계획 본문에 넣지 않았다.
11. **PR 은 하나다.** 설계 §10 대로다. 걸음 삭제(문서 · 스크립트 · 테스트)와 나머지 글 고침이 같은 판 올림에 묶여 있어 나누면 판과 CHANGELOG 가 두 번 움직인다.
12. **부록 C 의 남기기로 한 식 밖 자리 여덟**과 부록 A 의 판단 자리(qg 결과 글의 칸 둘 · 통합 리뷰와 옮김 대조의 「전부」 넷 · 상태 브랜치의 「낸 차이를 그대로 보이고」 셋 · `intent-sync` 의 seed 전문 둘)는 남겼다. 근거는 표의 칸에 있다.

## 열린 PR 과 겹치는 파일

읽기만 했다(2026-12-19). 판과 CHANGELOG 숫자는 PR 을 열 때 맞춘다.

| PR | 겹치는 파일(판 · CHANGELOG 밖) |
|---|---|
| #467 기본 브랜치에서 「이어서」 | `plugins/spec-distill/skills/intent-sync/SKILL.md` |
| #475 의도 맞추기를 다시 짓는다 | `plugins/spec-distill/skills/intent-sync/SKILL.md` · `plugins/spec-distill/skills/spec-review/SKILL.md` |
| #476 · #477 · #478 | 없음 |

#475 가 먼저 머지되면 `intent-sync/SKILL.md` 의 행(B23 · B24 · B27 – B29)이 크게 달라진다 — Task 1 의 첫 걸음이 그것을 잡는다.

## 지울 · 줄일 테스트 표

`docs/testing.md` 의 칸 다섯이다. 사용자 승인(Task 1) 뒤에 지운다. 표에 없는 단언이 걷는 글을 물면 설계 「지울 테스트」 의 규칙 셋대로 한다 — 같은 사실을 무는 다른 단언이 남으면 줄이거나 빼고 이 표와 `docs/removed-tests.md` 에 행을 더해 끝 보고에 싣고, 하나도 남지 않거나 새 문장을 무는 확인으로 바꿔야 하면 고치기 전에 묻는다.

파일은 `plugins/spec-distill/tests/` 아래다(T14 · T15 만 `plugins/quality-gates/tests/`).

| # | 테스트(파일과 케이스) | 판정(「값 대비 비용」 의 줄) | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가(줄 범위) |
|---|---|---|---|---|---|
| T1 | `test_conducting_loop.sh` 318–320행 `once 5` 셋(다시 보인다 · 「담당자 세션에서 들음」 줄 전부 · 「하신 적 없는 승인이나 말」) | 지우기 — 지키던 문장이 사라진다 | 걸음 5 에 승인 기록을 다시 보이는 문장 셋이 한 번씩 있다 | 겹침 없음 | 예(318–320) — 꾸민 답을 사람이 잡던 걸음의 문장이다. 사용자가 걸음째 없애기로 했다(설계 §3 · 2026-12-05) |
| T2 | 같은 파일 321행 `once 5 '목록도 함께 싣는다 — …'` | 고친다 — 리터럴을 `'목록을 보인다 — 그 가운데 리더가 쓰지 않은 고침이 있으면 머지 명령 줄을 내지 않고 사용자에게 알린다'` 로 | 리더가 쓰지 않은 고침이 있으면 머지 명령 줄을 내지 않는다(관문) | 322 · 323행이 같은 불릿의 앞뒤 문장을 문다 — 열어 봤다 | 예(321–323) — 고친 뒤 변이 넷과 양성 대조를 돌린다(Task 2) |
| T3 | 같은 파일 398–404행 approval 불릿 블록(불릿 읽기 1 · `onein` 1 · 옛 문장 부재 셋) | 지우기 — 불릿이 사라진다 | qg 몫이 `render --kind approval` 의 글이고 옛 읽기 문장이 없다 | 부재 셋은 사라지는 불릿 안만 본다 — 남기면 불릿 읽기 전제에서 실패한다 | 아니오 |
| T4 | 같은 파일 468행 | 지우기 — 문장이 사라진다 | team PR 전 확인이 qg 답을 걸음 5 공통 문장으로 가리킨다 | 겹침 없음 | 아니오 |
| T5 | `test_walk_docs.py` `test_team_guide_carries_the_three_handed_over_items` 의 163행 리터럴과 167행 | 줄이기 — 리터럴을 ``"`<SD>/references/conducting-step-5.md` 의 「남의 고침 확인」"`` 으로, 167행을 `"남의 고침 확인"` 으로 | team 지시서가 걸음 5 의 그 불릿을 가리키고 그 불릿이 실재한다 | 같은 케이스의 `confirm --confirmed` 리터럴이 남는다 — 열어 봤다 | 아니오 |
| T6 | `test_qg_review_reference.sh` 635행 | 지우기 — 문장이 사라진다 | `qg-review.md` 에 approval 문장이 있다 | 634행(`render --kind pr-body` 양성)이 남는다 — 열어 봤다 | 아니오 |
| T7 | 같은 파일 633행의 메시지 글 · 627행 주석 | 고친다 — 단언은 그대로, 메시지의 양성 짝 이름을 `render --kind pr-body` 로, 주석에서 지운 테스트 이름을 뺀다 | 기록 파일의 `- 답:` 줄을 읽는 자리가 없다 | 양성 짝은 634행이다 | 아니오 |
| T8 | `test_qg_review_state.py` `approval_sets`(1459–1486) · `test_approval_has_every_answer_left_and_reason`(1488–1521) · `test_approval_no_review_top_with_fixed`(1547–1564) | 지우기 — 갈래가 사라진다 | approval 글이 답 전부 · 남긴 지적 · 닫힘 사유를 싣고 「리뷰 없이 감」 을 맨 위에 둔다 | `test_pr_body_has_no_review_line`(1566–)이 `pr-body` 의 「리뷰 없이 감」 줄 · 남긴 지적 줄과 양의 짝을 본다 — 열어 봤다. `test_display_has_no_paths` 에 `pr-body` · `team-fence` 글의 답 줄 `"  답 · 지우지 않는다"` 단언을 하나 더했다(사용자 답 2026-12-19 · 물음 1 「가」) | 예(1488–1521) — 답 전부를 싣는다는 확인은 꾸민 답을 드러내던 화면의 것이다. 사용자가 갈래째 지우기로 했다(설계 §3) |
| T9 | 같은 파일 `test_approval_no_qg_top_line`(1523–1534) | 줄이기 — approval 단언 둘(1524 · 1526)을 지우고, 「`pr-body --no-qg` 는 상태 파일이 없으면 거절」(1527)과 「상태 파일이 있으면 그 인자를 쓰지 않고 알림은 표준 오류로」(1528–1533)는 `pr-body` 로 옮겨 남긴다. `NO_QG_LINE` 상수(42행)는 쓰는 곳이 없어지면 뗀다 | 「qg 없음」 인자의 처리 | `gate` 의 「qg 없음」 열림 줄은 1166행 언저리의 단언들이 본다 — 열어 봤다 | 아니오 |
| T10 | `test_conductor_dispatch_reference.sh` 24행 | 고친다 — 설계 §4 의 새 처분 줄 글자로 | 처분 줄이 설계 글자 그대로 한 줄이다 | `shared/tests/test_dispatch_disposition.sh` 가 꼴을 본다 | 아니오 |
| T11 | 같은 파일 34행 리터럴 `'원문은 늘 붙인다'` · 37행 리터럴 · 27행 Ruling 주석 | 지우기 — 문장 둘이 사라진다 | 사람 자리 문단에 그 두 문장이 있다 | 겹침 없음 | 아니오 |
| T12 | 같은 파일 237행 리터럴 `'세션을 닫기 전 · 머지 전에 다시 보이기 앞에'` | 줄이기 — `'세션을 닫기 전 · 머지 명령 줄을 내기 전에'` | 원격 지시서가 사용자 말 파일을 읽는 때 셋을 적는다 | 겹침 없음 — 때는 그대로다 | 아니오 |
| T13 | `test_conducting_reference.sh` 128행 리터럴 `'원문은 늘 붙인다'` | 지우기 — 문장이 사라진다 | 손 지휘 지시서에 그 문장이 있다 | 같은 줄의 다른 리터럴(「지휘자 의견:」 등)이 문단을 문다 | 아니오 |
| T14 | `test_topic_scope_wiring.sh` `case_scope_block_surfaces`(229–238)와 300행의 등록 이름 | 지우기 — 단언 둘이 모두 걷는 글자를 문다 | 범위 블록이 두 자리 모두 글자 그대로 나간다(앞선 설계의 수용 기준) | `test_scope_tuple.sh` 118행(`status:` 가 `scope:` 블록에 공시된다 — 스크립트 출력)이 남는다 — 열어 봤다 | 아니오 |
| T15 | `test_range_wiring.sh` 181행 리터럴 | 줄이기 — `` '`$RD/range-scope.txt` 를 보인다' `` | 범위 모드면 Step 4.5 가 범위 파일을 보인다 | 겹침 없음 — 사실은 그대로다 | 아니오 |
| T16 | `test_conducting_interview_stage.sh` 89행 | 지우기 — 계약 문장이 사라진다. 남기면 파일의 다른 `verbatim` 낱말로 공허하게 통과한다 | context-build 가 반대 논거 글을 약화 없이 통과시킨다 | `test_steelman_builder_scope.sh` 49행이 agent 정의의 같은 낱말을 본다(출력 계약 — 화면이 아니다) | 아니오 |
| T17 | `test_plain_gate_templates.sh` 82행 리터럴 | 줄이기 — `'공시 펜스가 낸 화면 글은 게이트 앞 글에 한 번 싣는다'`, 끝의 Ruling 주석도 같은 글자로 | 저자 편집 화면은 게이트 앞 글에 싣고 질문 본문에는 결정 한 줄만 둔다 | 겹침 없음 — 93행에 있던 부재 짝은 E3(PR #459)이 지웠다. 줄인 뒤에도 이 단언이 같은 사실을 문다 | 아니오 |
| T18 | 같은 파일 104행 `S1` | 고친다 — B24 의 「후」 글자가 든 문장으로 | 세 skill 의 8단계 질문 본문 문장이 같고 절차서 8단계를 가리킨다 | 106–109행이 그 `S1` 을 세 파일에서 센다 | 아니오 |
| T19 | `test_framing_review_contract.sh` 108행 확인과 121행 변이 쌍 `hunk_sentences` | 지우기 — 문장이 사라진다 | 저자 편집 공시에 「바뀐 문장은 하나도 빼지 않는다」 가 있다 | 겹침 없음 — 화면 분량 규칙이다 | 아니오 |
| T20 | `test_ask_material_wiring.sh` 57행 리터럴 · 55행 Ruling 주석 | 줄이기 — `'**줄일 때의 규칙 넷** — ① 리뷰어가 고치는 길을 둘 이상 냈으면'` | 절차서에 「줄일 때의 규칙 넷」 문단이 있다 | 같은 줄의 `'리뷰어가 낸 길이 아니다'` 가 규칙 ② 를 문다 | 아니오 |
| T21 | `test_rereview_cap_consistency.sh` 66행 주석의 인용 | 고친다 — 주석만(단언 아님) | — | — | 아니오 |
| T22 | `test_pr_confirm.py` 파일 전체(`OldRepo` 13 · `TeamCase` 5 — 18 케이스) | 지우기 — 스크립트가 사라진다 | `pr_confirm.py` 가 승인 기록을 절마다 모아 내고 읽기만 한다 | 겹침 없음 — 지키던 대상이 사라진다 | 예(236–245 `test_relay_symlink_is_refused` · 253–270 `test_does_not_write` · 353– `test_team_confirm_is_read_only`) — 스크립트째 없애기로 했다(사용자 2026-12-19 「스크립트까지 없앤다」 · 「표대로 승인」) |
| T23 | `test_merge_prep.py` `test_same_refusal_as_pr_confirm`(324–334)과 274행 클래스 설명의 「(`pr_confirm.py` 와 같다)」 | 지우기(케이스) · 고친다(설명 글) — 견줄 상대가 사라진다 | 잘못된 대상 인자의 종료 코드와 사유 줄이 두 스크립트에서 같다 | 같은 클래스의 `test_team_refuses_pr` · `test_old_refuses_job_and_plan` 이 종료 코드 2 와 사유 글자를 직접 문다 — 열어 봤다 | 아니오 |
| T24 | 같은 파일 `test_step5_sends_merge_prep_worker`(1246행)의 낱말 셋 | 줄이기 — `"pr_confirm.py"` 를 뺀 둘 | 걸음 5 가 머지 준비 명령 둘(`merge_prep.py fill` · `check`)을 든다 | 남는 두 낱말이 그대로 문다 | 아니오 |
| T25 | `test_repo_literals.sh` 21행 대상 목록의 `scripts/pr_confirm.py` | 줄이기 — 목록에서 뺀다 | 그 스크립트에 레포 전용 글자가 없다 | 겹침 없음 — 대상이 사라진다 | 아니오 |
| T26 | `test_qg_review_reference.sh` 480행의 걸음 5 차례 리터럴 | 고친다 — 「 → 승인 기록 다시 보이기」 를 뺀 글자로(B46) | 걸음 5 기본값의 차례가 한 문장에 있다 | 나머지 차례 글자는 그대로 문다 | 아니오 |
| T27 | `test_conducting_reference.sh` 128행 걸음 4 리터럴 `'한 줄로만 쓰고'` | 줄이기 — `'한 줄로만'` 으로(B12 가 「한 줄로만 쓰고, 원문은 늘 붙인다.」 를 「한 줄로만 쓴다.」 로 바꾼다). 구현 중(Task 4) 위 머리글의 규칙(같은 사실을 무는 다른 단언이 남으면 줄인다)으로 더한 행이다 — 사용자 승인을 받은 표 밖이다 | 손 지휘 지시서가 지휘 세션의 의견을 한 줄로만 쓰게 한다 | 줄인 같은 리터럴 `'한 줄로만'` 이 걸음 4 에서 정확히 한 번을 문다 — 열어 봤다 | 아니오 |

## 사용자 승인을 받는 표

- 역할 파일 문장: 부록 E(여섯 파일 · 아홉 줄 — 걷는 행 없음).
- 지울 · 줄일 테스트: 위 표(T1–T26) — T1–T21 은 2026-12-08, T22–T26 은 2026-12-19 에 승인받았다.
- 못 가름: 부록 D(한 줄) — 2026-12-08 「남긴다」 로 닫았다.

---

### Task 1: 구현 앞 확인과 사용자 승인

**Files:**
- Read: 이 계획 · `docs/superpowers/plans/2026-12-08-screen-text-reduce-sites.md` · 설계문서

**Interfaces:**
- Produces: 리더가 적은 승인(역할 파일 표 · 테스트 표 · 못 가름 한 줄의 답). 뒤 과제는 이것이 있어야 시작한다.

- [ ] **Step 1: 기준이 그대로인지 본다**

Run: `git diff --stat 49e81f6f2 HEAD -- shared/docreview/references plugins/spec-distill/references plugins/spec-distill/skills plugins/quality-gates/skills plugins/spec-distill/scripts/qg_review_state.py plugins/spec-distill/scripts/qg_review_file.py plugins/spec-distill/scripts/pr_confirm.py plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/README.md`
Expected: 출력 없음. 줄이 나오면 그 파일의 부록 B 「전」 글자가 아직 정확히 한 번 있는지 보고, 없으면 멈추고 리더에게 알린다.

- [ ] **Step 2: 승인은 받아 두었다**

리더가 사용자에게 보이고 답을 받았다 — 부록 E(역할 파일을 고치지 않는다 · 2026-12-08) · 테스트 표 T1–T21(2026-12-08 「표대로 승인」) · T22–T26(2026-12-19 「표대로 승인 (권장)」) · 부록 D(2026-12-08 「남긴다」 — `epic-conductor/SKILL.md` 69행은 고치지 않는다). 이 걸음에서 할 일은 없다. 표에 없는 문장이나 단언을 고치게 되면 멈추고 리더에게 묻는다.

### Task 2: 승인 기록 다시 보이기 걸음을 글에서 없앤다

**Files:**
- Modify: `plugins/spec-distill/references/conducting-step-5.md:4,11-12`(B46 · B3 · B4) · `conducting-team.md:29,34`(B6 · B7) · `conductor-dispatch.md:137`(B10) · `conductor-remote.md:39`(B11) · `conductor-state-branch.md:62`(B13)
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:177,184`(B14 · B15) · `plugins/spec-distill/README.md:185,435`(B47 · B43) · `plugins/spec-distill/scripts/qg_review_file.py:134`(B44)
- Test: `plugins/spec-distill/tests/test_conducting_loop.sh`(T1–T4) · `test_walk_docs.py`(T5) · `test_qg_review_reference.sh`(T6 · T7 · T26) · `test_conductor_dispatch_reference.sh:237`(T12)

**Interfaces:**
- Produces: 걸음 5 의 불릿 이름 「남의 고침 확인」 — `conducting-team.md` · `conductor-state-branch.md` 가 이 이름으로 가리킨다.

- [ ] **Step 1: 테스트를 표대로 고친다(T1–T7 · T12 · T26)**

T2 의 리터럴 · T5 의 두 줄 · T26 의 차례 리터럴이 새 글자를 문다. 지우는 것은 T1 · T3 · T4 · T6 이다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_conducting_loop.sh; python3 -m unittest plugins/spec-distill/tests/test_walk_docs.py; bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh; bash plugins/spec-distill/tests/test_qg_review_reference.sh`
Expected: FAIL — 「목록을 보인다」 · 「남의 고침 확인」 · 「머지 명령 줄을 내기 전에」 · 걸음 이름을 뺀 차례가 아직 글에 없다.

- [ ] **Step 3: 글을 부록 B 대로 고친다**

B46 으로 4행의 차례에서 걸음 이름이 빠진다. B3 은 11행을 줄째 지운다. B4 로 12행이 `  - 남의 고침 확인:` 으로 시작하는 불릿이 된다. B47 은 README 185행을 줄째 지운다. 나머지는 「전 · 후」 그대로다.

- [ ] **Step 4: 통과를 본다**

Run: Step 2 의 명령과 `bash plugins/spec-distill/tests/test_qg_review_reference.sh`
Expected: PASS — 걸음 5 에 「남의 고침 확인」 불릿이 있고 `confirm --confirmed` 문장이 남아 있다(AC5).

- [ ] **Step 5: 관문 문장을 변이로 흔든다(보안 갈래 — AC5 · Review Focus 3)**

`conducting-step-5.md` 의 사본에서 넷을 따로 해 보고 `test_conducting_loop.sh` 가 그때마다 실패하는지 본다 — 삭제(「머지 명령 줄을 내지 않고」 를 지운다) · 추가(같은 문장을 한 번 더 넣는다) · 반전(「내지 않고」 → 「내고」) · 형태 바꾸기(`confirm --confirmed <확인할 끝>` → `confirm`). 양성 대조: 고치지 않은 사본에서는 통과한다. 살아남는 변이가 있으면 고치지 않고 리더에게 알린다. 사본은 `$TMPDIR` 에 둔다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/references/conducting-step-5.md plugins/spec-distill/references/conducting-team.md plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/references/conductor-remote.md plugins/spec-distill/references/conductor-state-branch.md plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/README.md plugins/spec-distill/scripts/qg_review_file.py plugins/spec-distill/tests/test_conducting_loop.sh plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/tests/test_qg_review_reference.sh plugins/spec-distill/tests/test_conductor_dispatch_reference.sh
git commit -m "feat(spec-distill)!: 승인 기록 다시 보이기 걸음을 없애고 남의 고침 확인을 제 불릿으로 세운다"
```

### Task 3: `render --kind approval` 갈래와 `pr_confirm.py` 를 지운다

**Files:**
- Modify: `plugins/spec-distill/scripts/qg_review_state.py`(`RENDER_KINDS` 1348행 · `NO_QG_LINE` 1349행 · `_kept_lines` 1435행 · `approval_lines` 1442–1468행 · `c_render` 1503–1527행)
- Delete: `plugins/spec-distill/scripts/pr_confirm.py`(B49) · `plugins/spec-distill/tests/test_pr_confirm.py`(T22)
- Modify: `plugins/spec-distill/scripts/merge_prep.py:174`(B48 — 주석)
- Test: `plugins/spec-distill/tests/test_qg_review_state.py`(T8 · T9) · `test_merge_prep.py`(T23 · T24) · `test_repo_literals.sh`(T25)

**Interfaces:**
- Produces: `RENDER_KINDS = ("pr-body", "return-list", "team-fence")`. `render --kind approval` 은 argparse 가 종료 코드 2 로 거절한다. `render` 는 `--no-qg` 를 계속 받는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

```python
    def test_render_refuses_approval_kind(self):
        proc = self.render("approval")
        self.assertEqual(proc.returncode, 2)
        for kind in ("pr-body", "return-list", "team-fence"):
            self.assertIn(kind, proc.stderr)

    def test_render_no_qg_without_state_is_refused(self):
        proc = self.render("pr-body", "--no-qg")
        self.refused(proc)
        self.assertNotIn("approval", proc.stdout + proc.stderr)
```

T9 대로 `test_approval_no_qg_top_line` 의 뒤 절반(상태 파일이 있으면 `--no-qg` 를 쓰지 않고 알림은 표준 오류로만)을 `render("pr-body", "--no-qg")` 로 옮긴 케이스 `test_render_no_qg_with_state_is_ignored` 를 둔다 — 단언은 「`NO_QG_NOTICE` 가 표준 오류에 있고 표준 출력에 없다」 둘이다. T8 의 셋을 지운다.

- [ ] **Step 2: 실패를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_qg_review_state.py -k render`
Expected: FAIL — `approval` 이 아직 종료 코드 0 이고 거절 사유에 `--kind approval` 이 있다.

- [ ] **Step 3: 갈래를 지운다**

`RENDER_KINDS` 에서 `"approval"` 을 빼고 `approval_lines` · `_kept_lines` · `NO_QG_LINE` 을 지운다. `c_render` 는 상태 파일이 없으면 종류와 상관없이 `까닭 · 대상 <대상> 의 상태 파일이 없다` 로 거절한다(「— qg 없음이면 …」 꼬리를 뗀다). `_answer_lines` 의 `order` 인자는 부르는 곳이 없어지면 함께 뗀다. 다른 갈래는 건드리지 않는다.

- [ ] **Step 3b: `pr_confirm.py` 를 지운다**

`git rm plugins/spec-distill/scripts/pr_confirm.py plugins/spec-distill/tests/test_pr_confirm.py`. `merge_prep.py` 174행의 주석은 B48 대로 고친다(동작은 그대로다). T23 — `test_same_refusal_as_pr_confirm` 케이스를 지우고 274행 클래스 설명에서 「(`pr_confirm.py` 와 같다)」 를 뗀다. T24 — 낱말 목록에서 `"pr_confirm.py"` 를 뺀다. T25 — 21행 `TARGETS` 에서 `scripts/pr_confirm.py` 를 뺀다. 이 스크립트를 부르거나 가리키는 글은 Task 2 가 고친다(B3 · B6 · B47).

Run: `python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py; bash plugins/spec-distill/tests/test_repo_literals.sh`
Expected: PASS — `merge_prep.py` 의 거절(종료 코드 2 · 사유 글자)은 `test_team_refuses_pr` · `test_old_refuses_job_and_plan` 이 그대로 문다.

- [ ] **Step 4: 통과를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_qg_review_state.py`
Expected: PASS — `pr-body` · `return-list` · `team-fence` 와 `gate` 의 케이스가 그대로 통과한다(설계 「테스트할 자리」 둘째 · 셋째 행). T8 의 겹침 확인: 사용자 답이 `pr-body` 글에 실리는 것을 무는 단언이 남아 있는지 보고, 없으면 지우기 전에 리더에게 묻는다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/qg_review_state.py plugins/spec-distill/tests/test_qg_review_state.py plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/tests/test_merge_prep.py plugins/spec-distill/tests/test_repo_literals.sh
git commit -m "feat(spec-distill)!: 승인 기록을 짓던 approval 갈래와 pr_confirm.py 를 지운다"
```

### Task 4: 옮긴 질문의 원문 첨부 · 문장 수 규칙을 걷는다

**Files:**
- Modify: `plugins/spec-distill/references/conductor-dispatch.md:45,60`(B8 · B9) · `conducting-manual.md:14,15`(B12 · B45) · `conducting-team.md:16`(B5)
- Test: `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`(T10 · T11) · `test_conducting_reference.sh`(T13) · `shared/tests/test_dispatch_disposition.sh`(고치지 않고 돌린다)

- [ ] **Step 1: 테스트를 표대로 고친다(T10 · T11 · T13)**

T10 의 리터럴은 `'**처분** — consumer=orchestrator · fail-closed · disclosure=하위가 돌려보낸 사람 자리 · 판정 목록 · AC 보고를 사용자에게 보인다'` 다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`
Expected: FAIL — 처분 줄이 아직 옛 글자다.

- [ ] **Step 3: 글을 부록 B 대로 고친다**

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh; bash plugins/spec-distill/tests/test_conducting_reference.sh; bash shared/tests/test_dispatch_disposition.sh`
Expected: PASS — 처분 줄의 칸(`disclosure=`)이 모든 dispatch 자리에 그대로 있다(AC6).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/references/conducting-manual.md plugins/spec-distill/references/conducting-team.md plugins/spec-distill/tests/test_conductor_dispatch_reference.sh plugins/spec-distill/tests/test_conducting_reference.sh
git commit -m "feat(spec-distill)!: 옮긴 질문에서 원문 첨부와 문장 수 규칙을 걷는다"
```

### Task 5: 반대 논거 글과 context-build 의 화면 문장을 걷는다

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md:168,590`(B16 · B17) · `references/finishing.md:281`(B18) · `references/steelman.md:89,99,104,145`(B19–B22)
- Test: `plugins/spec-distill/tests/test_conducting_interview_stage.sh`(T16) · `test_distortion_devices.sh` · `test_first_cell_finishing.sh` · `test_steelman_builder_scope.sh`(셋은 고치지 않고 돌린다)

- [ ] **Step 1: T16 을 지운다**

- [ ] **Step 2: 글을 부록 B 대로 고친다**

`steelman.md` 119행(audit 에 builder 출력을 글자 그대로 적는 문장)과 `finishing.md` 104–105행(비밀값 확인)은 건드리지 않는다.

- [ ] **Step 3: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_conducting_interview_stage.sh; bash plugins/spec-distill/tests/test_distortion_devices.sh; bash plugins/spec-distill/tests/test_first_cell_finishing.sh; bash plugins/spec-distill/tests/test_steelman_builder_scope.sh`
Expected: PASS — 「전부 보기」 로 펼치는 길(`test_distortion_devices.sh` 183행)이 그대로 있다.

- [ ] **Step 4: 커밋**

```bash
git add plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/context-build/references/steelman.md plugins/spec-distill/tests/test_conducting_interview_stage.sh
git commit -m "feat(spec-distill)!: 반대 논거 글과 라운드 출력의 화면 쪽 꾸밈말을 걷는다"
```

### Task 6: qg 판정 화면을 좁힌다

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md:860-863,877-878,1435`(B30–B34)
- Test: `plugins/quality-gates/tests/test_topic_scope_wiring.sh`(T14) · `test_range_wiring.sh`(T15) · `test_scope_tuple.sh`(고치지 않고 돌린다)

- [ ] **Step 1: 테스트를 표대로 고친다(T14 · T15)**

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_range_wiring.sh`
Expected: FAIL — 「`$RD/range-scope.txt` 를 보인다」 가 아직 없다.

- [ ] **Step 3: 글을 부록 B 대로 고친다**

B32 는 862행과 863행에 걸쳐 있다. B33 은 877–878행에서 문장 하나를 지운다 — 줄 나눔은 남은 글에 맞춘다. B34 는 1435행을 줄째 지운다. 865–873행(`판정 degrade` · `dropped as malformed` · `resolution_disclosure:`)과 290행(`review-diff:`)은 건드리지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_topic_scope_wiring.sh; bash plugins/quality-gates/tests/test_range_wiring.sh; bash plugins/quality-gates/tests/test_scope_tuple.sh`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/tests/test_topic_scope_wiring.sh plugins/quality-gates/tests/test_range_wiring.sh
git commit -m "feat(qg)!: 판정 화면에서 통째 원문과 둘째 범위 블록을 걷고 알림 줄만 글자 그대로 둔다"
```

### Task 7: 리뷰 절차 · 지도의 꾸밈말을 걷는다

**Files:**
- Modify: `shared/docreview/references/reviewing-document.md:31,46,48`(B40–B42)
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md:225,802,1007,1015,1198`(B23 · B24 · B27–B29) · `spec-review/SKILL.md:549,606,683,693`(B25 · B37–B39) · `reviewing-brief/SKILL.md:661`(B26) · `roadmap-status/SKILL.md:16`(B35 — B36 은 2026-12-19 에 「남긴다」 로 되돌렸다)
- Test: `plugins/spec-distill/tests/test_plain_gate_templates.sh`(T17 · T18) · `test_framing_review_contract.sh`(T19) · `test_ask_material_wiring.sh`(T20) · `test_rereview_cap_consistency.sh`(T21) · `shared/tests/test_switch_tables.sh`(고치지 않고 돌린다)

- [ ] **Step 1: 테스트를 표대로 고친다(T17–T21)**

T18 의 `S1` 은 `'질문 본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 싣고(「상태」 · 「덧줄」 · 「전문」 줄은 글자 그대로), 선택지 설명 · 줄일 때의 규칙 넷 · 기타 칸의 「전문」은 절차서 8단계대로 한다 — 질문을 띄우기 직전마다 아래 질문 재료 펜스를 돈다.'` 다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_plain_gate_templates.sh; bash plugins/spec-distill/tests/test_ask_material_wiring.sh`
Expected: FAIL — 세 skill 과 절차서가 아직 옛 글자다.

- [ ] **Step 3: 글을 부록 B 대로 고친다**

B24–B26 은 세 파일에 같은 글자를 넣는다(Review Focus 4). `reviewing-document.md` 92행(「덧줄」 을 질문 본문에 그대로 싣는다)과 `spec-review/SKILL.md` 681행(번호 대조 경고) · `epic-conductor/SKILL.md` 69행(부록 D — 남긴다)은 건드리지 않는다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_plain_gate_templates.sh; bash plugins/spec-distill/tests/test_framing_review_contract.sh; bash plugins/spec-distill/tests/test_ask_material_wiring.sh; bash plugins/spec-distill/tests/test_rereview_cap_consistency.sh; bash shared/tests/test_switch_tables.sh`
Expected: PASS — 끄는 스위치 알림 문장이 진입 단계마다 글자 그대로 있다(설계 「테스트할 자리」 다섯째 행).

- [ ] **Step 5: 커밋**

```bash
git add shared/docreview/references/reviewing-document.md plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/roadmap-status/SKILL.md plugins/spec-distill/tests/test_plain_gate_templates.sh plugins/spec-distill/tests/test_framing_review_contract.sh plugins/spec-distill/tests/test_ask_material_wiring.sh plugins/spec-distill/tests/test_rereview_cap_consistency.sh
git commit -m "feat(shared)!: 리뷰 절차와 skill 글에서 원문 보존 · 분량 · 두 번 내기 문장을 걷는다"
```

### Task 8: 기록과 판

**Files:**
- Modify: `docs/removed-tests.md` · `plugins/spec-distill/CHANGELOG.md` · `plugins/quality-gates/CHANGELOG.md` · 두 플러그인(spec-distill · quality-gates)의 `.claude-plugin/plugin.json`
- Test: `shared/tests/test_changelog_integrity.sh`(고치지 않고 돌린다)

- [ ] **Step 1: 지운 확인을 `docs/removed-tests.md` 에 적는다**

표의 지우기 · 줄이기 행마다 한 줄이다 — 그 파일의 지금 줄 꼴(`- <날짜> · <파일> <케이스> · 지키던 것: … · 판정: … · 지금 지키는 것: … · PR #<번호>`)을 따른다. 「고친다」 행(T2 · T7 · T10 · T18 · T21 · T26)은 적지 않는다.

- [ ] **Step 2: 판을 올린다**

기본 브랜치의 지금 판에서 센다 — spec-distill 마이너 · quality-gates 마이너. project-init 은 올리지 않는다. 열린 PR 이 같은 판을 잡았는지 `gh pr list -R jeonghok/devbrew` 와 `gh pr diff <번호> -R jeonghok/devbrew` 로 보고 겹치면 리더에게 알린다.

- [ ] **Step 3: CHANGELOG 를 쓴다**

두 파일에 새 판 머리 하나씩. `### Removed` 에 걷은 것을 적는다 — spec-distill: 승인 기록 다시 보이기 걸음 · `qg_review_state.py render --kind approval` · `pr_confirm.py` · 옮긴 질문의 원문 첨부와 문장 수 규칙 · 반대 논거 글의 화면 쪽 계약 문장 · 게이트 앞 공시의 둘째 싣기. quality-gates: 판정 화면의 통째 원문 표면화와 끝 출력의 둘째 범위 블록. 옛 낱말(지운 걸음 이름 등)은 CHANGELOG 에만 쓴다.

- [ ] **Step 4: 통과를 본다**

Run: `bash shared/tests/test_changelog_integrity.sh; for p in spec-distill quality-gates project-init; do claude plugin validate plugins/$p; done`
Expected: PASS · 셋 모두 valid.

- [ ] **Step 5: 커밋**

```bash
git add docs/removed-tests.md plugins/spec-distill/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json
git commit -m "chore: 화면 글 줄이기의 판 올림 · CHANGELOG · 지운 테스트 기록"
```

### Task 9: 검증과 마지막 전체 리뷰

**Files:**
- Create(git 이 추적하지 않는 자리): AC 보고 파일 · 손 확인 기록 — 리더가 준 보고 폴더에 둔다.
- Modify: 설계문서 `## 미룸` 표(미룸 · 빠짐이 생겼을 때만)

- [ ] **Step 1: 자리 표를 다시 센다(AC1 · AC2 · AC3)**

설계 Metadata 의 식 둘을 PR 뒤 트리의 글 파일 경로에 `git grep -nE` 로 돌린다. 걸린 줄마다 그 글자가 (가) 부록 A 의 「남긴다 · 범위 밖」 행의 글자와 같거나 (나) 부록 B 가 「PR 뒤: 계속 걸린다」 로 적은 줄이어야 한다. 그 밖의 줄이 하나라도 있으면 실패다. 못 가름이 0 인지(AC1), 부록 B 의 「걷는다」 행마다 「원문이 남는 곳」 이 채워져 있는지(AC2)도 본다.

- [ ] **Step 2: 없어야 할 글자를 본다(AC4)**

Run: `git grep -nE '승인 기록 다시 보이기|kind approval|"approval"|pr_confirm' -- plugins shared ':!*CHANGELOG.md'`
Expected: `qg_review_state.py` 의 갈래 흔적 · 걸음 이름 · `pr_confirm` 이 0줄. `--approval`(원장 · 로드맵 생성기의 인자)과 `approval_date` 같은 다른 이름은 이 식에 걸리지 않는다.
양성 대조: `git grep -cE '승인 기록 다시 보이기|pr_confirm' 49e81f6f2 -- plugins shared ':!*CHANGELOG.md'` 가 0 이 아니다.

- [ ] **Step 3: 남긴 줄을 글자로 대조한다(AC6)**

부록 A 의 「남긴다 · 범위 밖」 행 전부(표본이 아니다)에 대해, `git show 49e81f6f2:<파일>` 의 그 줄 글자가 PR 뒤 파일에 그대로 있는지 본다. 식 밖의 몫이 B 에 있는 줄(부록 A 가 「식 밖의 몫은 B…」 로 적은 줄)은 그 「후」 글자로 견준다. 끄는 스위치 질문 8곳과 `finishing.md` 104–105행은 `git diff 49e81f6f2 -- <파일>` 에 그 줄이 나오지 않는지 따로 본다.

- [ ] **Step 4: 더한 줄을 본다(AC7 · AC8 · AC9)**

Run: `git diff 49e81f6f2 --stat -- plugins shared` 와 `git diff 49e81f6f2 -- 'plugins/*.py' 'plugins/*.sh' 'shared/*.py' 'shared/*.sh' ':!plugins/*/tests/*' ':!shared/tests/*'`
Expected: 스크립트 diff 는 `qg_review_state.py`(갈래 삭제) · `pr_confirm.py`(파일 삭제) · `qg_review_file.py` 와 `merge_prep.py`(주석 한 줄씩)뿐이다. 그 사이 리더가 기본 브랜치를 다시 합쳤으면 기준을 그 합침 커밋으로 바꿔 본다(리더가 알린다). 글 파일의 더한 줄은 부록 B 의 「후」 글자뿐이다 — 새 표 · 틀 · 요약 규칙이 없다.

- [ ] **Step 5: 좁은 테스트를 한 번에 돌린다(AC13)**

Task 2–8 이 적은 테스트 파일과, 고친 파일을 코퍼스로 읽는 락을 돌린다: `plugins/spec-distill/tests/test_review_hook_removed.py` · `shared/tests/test_no_new_duplication.sh` · `shared/tests/test_dispatch_disposition.sh` · `shared/tests/test_switch_tables.sh` · `shared/tests/test_changelog_integrity.sh` · `claude plugin validate` 셋. 분리 worktree 에서 `TestCrossResolverAdvisory` 가 실패하면 이 변경과 무관한 기존 실패다 — 이름을 적어 보고한다. 전체 스위트는 돌리지 않는다.

- [ ] **Step 6: 손 확인 셋(AC14)**

새 판을 읽은 세션에서 걷기 전과 견준다. 돌리지 못한 것은 어디까지 했는지와 이유를 적고 설계 `## 미룸` 표에 올린다.
- spec-review 한 라운드: 게이트 앞 글과 질문에 지적이 빠짐없이 닿는가 · 같은 줄이 두 번 나오지 않는가.
- qg 한 번(사유가 둘 이상인 실행이면 더 좋다 — Review Focus 5): 판정 줄 · 사유 줄 둘 · 처분 줄 · 배관 손실 줄이 글자 그대로인가 · 지적 본문은 모델이 정리했는가 · 범위가 한 번만 나오는가 · 범위 상태 줄과 빠진 리뷰어 줄이 글자 그대로 보이는가.
- 지휘자의 옮긴 질문 하나: 선택지 수 · 순서 · 라벨이 원문과 같은가 · 설명에서 조건이 빠지지 않았는가(옮김 기록 파일과 견준다).

- [ ] **Step 7: 마지막 전체 리뷰**

고른 실행 방식의 마지막 전체 리뷰에 설계 `## Acceptance Criteria` 의 AC1–AC14 를 싣는다. 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐)로 보고하고, 그 보고를 git 이 추적하지 않는 파일에 적는다. 함께 묻는다:
- 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는가(같은 것을 다시 만들지 않았는가).
- 끝에서 끝 흐름: 지휘자가 머지 준비에서 부르는 명령 가운데 `render --kind approval` 과 `pr_confirm.py` 가 글 어디에도 남지 않았는가 · `gate` 의 종료 코드를 읽는 자리가 그대로인가.
- 관문 문장(걸음 5 의 남의 고침 확인)이 약해지지 않았는가 — 보안 리뷰(설계 Verification Plan 6).
- 계획이 쓴 테스트 코드(Task 3 Step 1)가 재려는 것을 재는가.

- [ ] **Step 8: 대조하고 PR 본문 재료를 모은다**

Run(`<SD>` 는 리더가 보낸 글에 있는 spec-distill 플러그인 폴더다): `python3 "<SD>"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-05-screen-text-reduce-design.md <AC 보고 파일>`
경고를 리더에게 보인다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. PR 본문에 실을 것: 「역할 파일은 고치지 않았다」(AC10) · 지울 · 줄일 테스트 표 그대로(AC11) · 표에 없던 단언을 줄였으면 그 행 · 손 확인 기록.

---

## AC 대응

| AC | 과제 |
|---|---|
| AC1 · AC2 | 부록 자리 표 · Task 1(못 가름 닫기) · Task 9 Step 1 |
| AC3 | Task 9 Step 1 |
| AC4 | Task 2 · Task 3 · Task 9 Step 2 |
| AC5 | Task 2(B4 · T2 · 변이) |
| AC6 | Task 4 · Task 6 · Task 7 · Task 9 Step 3 |
| AC7 | Task 2(B44) · Task 3 · Task 9 Step 4 |
| AC8 · AC9 | Task 9 Step 4 · 부록 B |
| AC10 | 부록 E · Task 1 · Task 9 Step 8 |
| AC11 | 지울 · 줄일 테스트 표 · Task 1 · Task 8 Step 1 |
| AC12 | Task 8 |
| AC13 | Task 8 Step 4 · Task 9 Step 5 |
| AC14 | Task 9 Step 6 |
