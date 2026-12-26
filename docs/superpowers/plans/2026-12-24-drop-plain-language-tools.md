# 낡은 측정 도구 지우기(E7) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `tools/plain-language/` 와 `shared/tests/test_window_phrases.sh` 를 지우고, 그 도구를 빌려 쓰던 보안 확인은 같은 기준으로 남긴다.

**Architecture:** 보안 테스트가 빌려 쓰던 함수 둘을 테스트 안으로 옮긴다. 그다음 사용자가 승인한 「확인의 표」 대로 확인을 옮기고 지운다. 새 도구와 새 검사는 만들지 않는다. PR 하나다.

**Tech Stack:** bash 테스트, python3 표준 라이브러리, 마크다운.

**Spec:** `docs/superpowers/specs/2026-12-24-drop-plain-language-tools-design.md`

## 구현을 시작하는 조건

아래가 모두 기본 브랜치에 머지되기 전에는 시작하지 않는다.

1. 로드맵과 E7 묶음을 고친 PR
2. E9 (PR #524)
3. E11 (PR #527)
4. E10 (`feature/docreview-text-strip`, 계획을 쓸 때 PR 없음)

지우는 커밋에는 조건이 하나 더 있다. 합친 뒤에 맞춘 「확인의 표」 를 사용자가 리더 세션에서 승인해야 한다.

## Global Constraints

- 고치는 파일은 「파일」 절의 것뿐이다. `plugin.json` · CHANGELOG · skill · 참고 문서 · 로드맵 폴더는 고치지 않는다. PR #525 가 머지돼도 같다.
- 새 측정 도구, 새 검사, 「없다」 를 확인하는 테스트를 만들지 않는다.
- 실패 · 경고 알림, 빠진 검사 알림, 판정 줄, 꺼 둔 기능 알림, 동의 질문을 지키는 유일한 확인은 지우지 않고 옮긴다. 가르지 못하면 남기고 묻는다.
- 테스트는 `docs/testing.md` 를 따른다. 전체 테스트는 돌리지 않는다. 고친 테스트와 고친 파일을 읽는 테스트만 돌린다.
- 전체 테스트가 꼭 필요하면 이 꼴로만 돌린다. 못 잡으면 주인과 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 줄을 싣는다.
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/suite-lock --owner <리더가 준 이름> --wait <초> -- bash -c '<스위트 명령>'`
- 설계의 확정 항목은 근거가 있으면 보고한 뒤 다시 정할 수 있다. 임의로 바꾸지 않는다.
- 커밋은 pathspec 으로 한다. `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git · 공유 임시 폴더를 통째로 지우는 일을 하지 않는다.
- 하위 agent 의 모델: superpowers 의 cheapest · fast, cheap 은 표준(`standard`), standard · mid-tier 는 센(`strong`), most capable 은 최상(`top`)이다. 한 칸 위는 표준 → 센 → 최상이다. 띄울 때마다 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0/scripts/model_tier.py tier <키>` 를 읽어 Agent 호출의 `model` · `effort` 에 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 등급을 옮겼을 때만 고른 등급과 이유를 한 줄 알린다. 가벼운(`light`) 등급은 사람이 명시한 일에만 쓴다.

## Review Focus

테스트로 남기지 않고 한 번 돌려 확인하는 것이다. 새 확인을 만들지 않기로 했기 때문이다.

1. 다른 로드맵이 머지되며 지울 도구를 가리키는 곳이 새로 생긴다 → 지우기 전과 PR 직전에 `git grep` 으로 찾는다(과제 1 · 4).
2. 합친 뒤 받는 테스트의 확인이 사라졌거나 바뀌었다 → 표의 「같은 것을 지키는 확인」 을 다시 열어 본다(과제 1).
3. `artifact-critique` 본문이 5,000토큰보다 짧아져 경계가 없다 → 경계 확인은 통과한다(과제 2 의 `short` 사본).
4. 끄기 설정 안내가 뒤로 밀렸는데 경계 확인이 통과한다 → `pad` 사본에서 실패한다(과제 2).
5. 옮긴 확인이 아무것도 잡지 못한다 → 그 문장을 지운 사본에서 실패한다(과제 3).

## 파일

| 파일 | 하는 일 | 과제 |
|---|---|---|
| `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` | 경계 함수를 안으로 옮긴다 | 2 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` | 확인 한 줄을 받는다(표 10행) | 3 |
| `shared/tests/test_window_phrases.sh` · `tools/plain-language/` | 지운다 | 3 |
| `plugins/spec-distill/tests/test_session_record.py` | 주석 하나를 고친다 | 3 |
| `docs/removed-tests.md` | 사라진 확인을 적는다 | 3 |

`test_plain_gate_templates.sh` 는 설계의 파일 목록에 이름이 없던 파일이다. 표 10행을 옮기기로 하면 로드맵의 E7 경로 예약에도 넣어야 한다. 로드맵은 리더가 고친다.

## 확인의 표

2026-12-24 에 E9(`b767a5fca`) · E11(`495a17aee`)의 글과 E10 의 계획(`196068158`)을 읽고 만들었다. **2026-12-25 에 사용자가 이 표를 승인했다**(E11 이 이미 지운 23행을 뺀 지움 36 · 옮김 1). 과제 1 이 합친 뒤의 글로 맞추고, 달라진 줄이 있을 때만 다시 승인받는다.

보안 확인이 섞인 행은 없다. 「열어 봄」 은 같은 것을 지키는 확인을 실제로 읽었다는 뜻이다. 줄여 쓴 이름은 셋이다.

- 템플릿 테스트: `plugins/spec-distill/tests/test_plain_gate_templates.sh`
- 낮춘 지적 테스트: `plugins/quality-gates/tests/test_lowered_gate_wiring.sh`
- 분해 테스트: `plugins/spec-distill/tests/test_decompose_surface.sh`

「까닭」 의 첫째 줄 · 둘째 줄은 `docs/testing.md` 「값 대비 비용」 의 줄이다.

### `shared/tests/test_window_phrases.sh` — 17행

| # | 확인 | 지키는 것 | 판정 | 까닭 · 지우면 잃는 것 | 열어 봄 |
|---|---|---|---|---|---|
| 1 | 코퍼스가 0개가 아니다 | 4–8행이 빈 목록을 보고 통과하지 않는다 | 지움 | 첫째 줄. 4–8행이 없어지면 할 일이 없다 | 상대 없음 |
| 2 | 두 방법으로 센 파일 수가 같다 | 4–8행이 볼 파일을 빠뜨리지 않는다 | 지움 | 1행과 같다 | 상대 없음 |
| 3 | 문구 목록 파일이 있다 | 4–8행이 읽을 목록이 있다 | 지움 | 1행과 같다 | 상대 없음 |
| 4 | 「위에 적었다」 가 없다 | 질문 창에서 안 보일 수 있는 글을 가리키지 않는다 | 지움 | 첫째 줄. 다른 문서에 이 문구가 돌아와도 모른다. 「경고 N개 — 위에 적었다」 꼴은 템플릿 테스트의 「I2: … 개수를 더하라는 옛 문장이 없다」 · 「M3: …」 가 계속 본다 | 예 |
| 5 | 「이유는 질문 위 글에」 가 없다 | 위와 같다 | 지움 | 첫째 줄. 돌아와도 모른다 | 예. `test_critiquing_artifacts_skill.sh` 의 비슷한 확인은 다른 문장을 본다 |
| 6 | 「제안 이유는 게이트 앞 글」 이 없다 | 위와 같다 | 지움 | 첫째 줄. 돌아와도 모른다 | 상대 없음 |
| 7 | 「(위 「낮춘 지적」 절)」 이 없다 | 위와 같다 | 지움 | 둘째 줄. 이 문구가 있던 질문은 낮춘 지적 테스트의 「게이트: 질문 창 밖의 절을 가리키지 않는다」 가 본다 | 예 |
| 8 | 「옵션 description 에 싣지 않습니다」 가 없다 | 위와 같다 | 지움 | 둘째 줄. 이 문구가 있던 `finishing.md` 는 템플릿 테스트의 「finishing: 옵션 description 에 경고를 싣지 않는다는 옛 문장이 없다」 가 본다 | 예 |
| 9 | 읽은 문구가 다섯이다 | 목록이 줄어 4–8행이 비지 않는다 | 지움 | 1행과 같다 | 상대 없음 |
| 10 | 리뷰 절차서에 질문을 어떻게 쓰는지 적은 문장이 있다 | E10 뒤의 문장은 「질문마다 결정 하나를 묻고 함께 알린다: 무엇이 문제인지, 그 라운드의 경고, …」 다. 질문에서 경고를 함께 알리는 목록이 이 문장에 붙어 있다 | **옮김** → 템플릿 테스트 | 두 리뷰 skill 은 「함께 알릴 것은 절차서 8단계대로」 라고만 적는다(템플릿 테스트의 `S1`). 절차서의 이 문장을 보는 다른 확인은 E10 계획에 없다. **E10 이 다르게 끝나면 지움이 될 수 있다** — 아래 「세 브랜치가 다르게 고친 확인」 | 예(E10 계획의 테스트 표 1) |
| 11 | `proceed-gate.md` 에 「질문 본문은 결정 하나를 묻고」 가 있다 | 승인 질문은 결정 하나를 묻는다 | 지움 | 둘째 줄. 템플릿 테스트의 「I1: 정본(proceed-gate.md)에 승인 게이트의 질문 본문 규칙이 한 번 있다」 가 더 긴 글자(「결정 하나를 묻고 경고를 함께 알린다」)로 본다 | 예 |
| 12 | `finishing.md` 에 「덩어리 수 · 파일 영역 수 · 원문 갈래 수를 함께 알리고」 가 있다 | 일을 나눌지 묻는 질문에서 세 숫자를 함께 알린다 | 지움 | 첫째 줄. **질문에서 세 숫자를 빼도 모른다.** 질문 앞에서 세 숫자를 알리는 것과 두 갈래(「spec 하나로」 · 「나눈다」)가 있는 것은 분해 테스트의 「분해 판단: …」 이 본다. 일하는 길을 고르는 질문이라 동의 질문으로 보지 않았다 | 예 |
| 13 | `finishing.md` 가 `proceed-gate.md` 의 본문 규칙을 가리킨다 | 승인 질문이 따를 규칙이 어디 있는지 안다 | 지움 | 둘째 줄. 템플릿 테스트의 「I1: finishing B-2 가 정본의 본문 규칙을 가리킨다」 · 「질문 본문: finishing B-2」 가 본다 | 예 |
| 14 | `spec-review` 에 질문을 무엇으로 쓰는지 적은 문장이 있다 | 질문을 리뷰 결과 글에서 가져와 쓴다 | 지움 | 둘째 줄. 템플릿 테스트의 `S1` 확인(「I1: F_RS 에 라운드 게이트(8단계) 질문 본문 문장이 한 번 있다」)이 그 문장 전체를 본다. E10 도 `S1` 을 새 문장으로 바꿔 남긴다 | 예 |
| 15 | `reviewing-brief` 에 같은 문장이 있다 | 위와 같다 | 지움 | 둘째 줄. 같은 확인의 `F_RB` 쪽이 본다 | 예 |
| 16 | `quality-pipeline` 에 「전부 되올리려면 기타 칸에 「전부」」 가 있다 | 낮춘 지적이 많을 때 한 번에 되올리는 법을 알린다 | 지움 | 둘째 줄. 낮춘 지적 테스트의 「게이트: 넷 이상이면 본문에 「전부」 안내」 가 본다. E11 의 본문에서 그 글자는 이 자리 하나뿐이다 | 예 |
| 17 | `quality-pipeline` 의 질문이 전문 파일의 경로를 알린다 | 줄이기 전 글을 어디서 보는지 안다 | 지움 | 둘째 줄. 낮춘 지적 테스트의 「게이트: 질문 본문이 전문 자리를 싣는다」 가 본다 | 예 |

### `tools/plain-language/test_measure_output.py` — 8행

모두 `measure_output.py` 의 계산이 맞는지 보는 확인이다. 도구가 없어지면 지킬 것이 없다(첫째 줄, 상대 없음).

| # | 확인 | 지키는 것 | 판정 |
|---|---|---|---|
| 18 | `test_only_human_messages_open_turns` | 사람이 쓴 글만 새 차례로 센다 | 지움 |
| 19 | `test_sdk_session_has_no_turns_and_dup_uuid_counted_once` | 스크립트가 연 세션은 세지 않고, 겹친 기록은 한 번만 센다 | 지움 |
| 20 | `test_unlisted_file_does_not_change_values_and_changed_file_is_reported` | 목록에 든 파일만 재고, 바뀌거나 없어진 파일은 따로 알린다 | 지움 |
| 21 | `test_new_render_first_lines_count_as_status` | 리뷰 결과의 첫 줄을 상태 줄로 센다 | 지움 |
| 22 | `test_qg_question_templates_count_as_status_in_both_forms` | 지난 qg 질문의 첫 줄을 상태 줄로 센다 | 지움 |
| 23 | `test_live_qg_question_templates_count_as_status` | 지금 qg 질문의 첫 줄을 상태 줄로 센다 | 지움(E11 이 이미 지우고 적었다. 합친 뒤에는 없는 행이다) |
| 24 | `test_status_multi_tokens_and_unparsed` | 질문 여럿 · 내부 번호 · 풀지 못한 입력을 나눠 센다 | 지움 |
| 25 | `test_english_final_report_and_devbrew_signals` | 영어로 끝난 보고와 devbrew 를 쓴 차례를 센다 | 지움 |

### `tools/plain-language/test_measure_questions.py` — 13행

모두 `measure_questions.py` 의 계산이 맞는지 보는 확인이다. 까닭은 위와 같다.

| # | 확인 | 지키는 것 | 판정 |
|---|---|---|---|
| 26 | `test_skill_is_the_one_called_just_before` | 질문을 바로 앞에 부른 skill 의 것으로 센다 | 지움 |
| 27 | `test_no_skill_before` | 앞에 부른 skill 이 없으면 「(없음)」 으로 둔다 | 지움 |
| 28 | `test_counts` | 질문 · 추천 · 리뷰 결정의 수를 맞게 센다 | 지움 |
| 29 | `test_review_decision_without_fulltext` | 「전문」 줄이 없는 리뷰 질문을 가려낸다 | 지움 |
| 30 | `test_phrase_in_option_description` | 선택지 설명에 든 문구도 센다 | 지움 |
| 31 | `test_duplicate_uuid_counted_once` | 겹친 기록은 한 번만 센다 | 지움 |
| 32 | `test_pair_by_finding_id_not_nearest_gate` | 질문을 지적 번호로 리뷰 결과와 짝짓는다 | 지움 |
| 33 | `test_non_devbrew_skill_excluded_from_summary` | devbrew 가 아닌 skill 의 질문은 합계에서 뺀다 | 지움 |
| 34 | `test_unparsed_tool_input` | 풀리지 않은 입력에서도 질문을 읽는다 | 지움 |
| 35 | `test_load_phrases_skips_comments_and_blanks` | 문구 목록의 주석과 빈 줄을 건너뛴다 | 지움 |
| 36 | `test_shipped_phrase_file_loads` | 실제 문구 목록을 읽을 수 있다 | 지움 |
| 37 | `test_bad_json_line_is_skipped` | 깨진 줄을 건너뛰고 계속 읽는다 | 지움 |
| 38 | `test_writes_nothing` | 읽은 폴더에 아무것도 쓰지 않는다 | 지움 |

**행 수:** 38행 = 지움 37 · 옮김 1. E11 이 머지되면 23행이 빠져 37행 = 지움 36 · 옮김 1 이다.

### 세 브랜치가 다르게 고친 확인

| 확인 | E9 | E11 | E10(계획) | 합친 뒤 |
|---|---|---|---|---|
| 10행 | 그대로 | 그대로 | **계획 안에서 둘이 다르다.** 「테스트 표 1」 의 한 행은 `질문마다 결정 하나를 묻고 함께 알린다`, 바로 다음 행은 `질문을 띄우기 직전마다 진입 skill 의 결과 글 펜스가` 로 바꾸라고 한다 | 앞의 글자면 옮긴다. 뒤의 글자면 템플릿 테스트의 `STEP8` 과 같은 글자라 지운다 |
| 11 · 12행 | 새 글자로 고침 | 그대로(옛 글자) | E9 의 것을 받음 | E9 의 글자 |
| 14 · 15행 | 그대로 | 그대로 | `결과 글 펜스가 낸 글을 읽고 쓴다` | E10 의 글자 |
| 17행 | 그대로 | 새 글자로 고침 | 그대로 | E11 의 글자 |
| 23행 | 그대로 | 지움 | 그대로 | 없음 |

### 지우지 않는 보안 확인

`plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` 의 「kill switch 목록 절」 확인(지금 116–149행)은 표에 넣지 않았다. 끄기 설정을 지키는 확인이라 지우거나 줄이지 않고, 빌려 쓰던 계산만 같은 파일 안으로 옮긴다(과제 2). E11 도 이 파일을 고치지만 이 줄들은 건드리지 않는다.

---

## 과제

### Task 1: 합친 뒤 다시 확인하고 표를 승인받는다 (AC3 · AC4)

**Files:**
- Modify: 이 계획의 「확인의 표」

**Interfaces:**
- Produces: 승인받은 「확인의 표」. 과제 3 은 이 표에 적힌 것만 지우고 옮긴다.

- [ ] **Step 1: 시작 조건을 본다**

「구현을 시작하는 조건」 의 PR 넷이 머지됐는지 `gh pr view <번호> --json state` 로 본다. 하나라도 아니면 멈추고 보고한다. 모두 머지됐으면 `git fetch origin` 뒤 `git merge origin/main` 으로 합친다.

- [ ] **Step 2: 설계의 근거를 가볍게 다시 본다**

아래가 그대로인지 본다. 달라졌으면 멈추고 보고한다.

- 고친 `E7.md` 와 설계의 Goals · Non-goals · 「지우는 것」 이 맞다.
- 지울 도구를 가리키는 곳이 설계의 「Files to Modify」 밖에 없다.

```bash
git grep -nE 'tools/plain-language|test_window_phrases|measure_output|measure_questions|token_boundary' -- . ':!docs/superpowers' ':!docs/archive' ':!docs/removed-tests.md' ':!*CHANGELOG.md' ':!tools/plain-language' ':!shared/tests/test_window_phrases.sh'
```

Expected: `test_critiquing_artifacts_skill.sh` 의 주석 1줄과 `sys.path.insert` · `import` 2줄, `test_session_record.py` 의 주석 1줄. 모두 4줄이다. 정비 로드맵이 새로 만든 테스트가 나오면 표에 행을 더한다.

- [ ] **Step 3: 앞 에픽이 넘긴 것을 다시 읽는다**

E9(`2026-12-23-front-stage-text-strip-design.md`) · E10(`2026-12-24-docreview-text-strip-design.md`) · E11(`2026-12-24-qg-text-strip-design.md`)의 `## 미룸` 표에서 받는 곳이 E7 인 행을 뽑는다. 설계의 「앞 에픽이 넘긴 것을 닫는 법」 표에 닫는 법이 없는 행이 있으면 멈추고 묻는다. 계획을 쓸 때는 다섯 행(E9 1 · E11 2 · E10 2)이 모두 표에 있었다.

- [ ] **Step 4: 「확인의 표」 를 지금 글에 맞춘다**

세 테스트 파일의 확인을 모두 뽑아 행과 하나씩 맞춘다. 「열어 봄」 이 「예」 인 행은 상대 확인이 아직 있고 같은 것을 보는지 파일을 열어 본다. 상대가 없어졌으면 그 행의 판정을 다시 정한다. 10행은 E10 이 실제로 남긴 글자를 보고 정한다. 달라진 행에는 「합친 뒤 바뀜」 이라고 적는다.

- [ ] **Step 5: 표를 커밋하고 승인을 받는다**

```bash
git commit -m "docs(plan): E7 확인의 표를 합친 뒤의 글에 맞춘다" -- docs/superpowers/plans/2026-12-24-drop-plain-language-tools.md
```

표를 리더에게 보내 사용자의 승인을 기다린다. 사용자가 이미 승인한 표가 있으면 달라진 행만 묻는다. 달라진 행이 없으면 커밋하지 않고 묻지도 않는다. 승인 전에는 과제 3 을 시작하지 않는다. 과제 2 는 지우는 것이 없어 먼저 해도 된다.

### Task 2: 보안 확인이 쓰던 계산을 테스트 안으로 옮긴다 (AC2)

**Files:**
- Modify: `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` (「kill switch 목록 절」 확인의 주석과 파이썬 조각)

**Interfaces:**
- Produces: `tools/plain-language` 를 쓰지 않는 테스트. 과제 3 이 폴더를 지울 수 있다.

- [ ] **Step 1: 어느 경우인지 본다**

Run: `grep -n 'token_boundary' plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`

- **나온다(5,000토큰 확인이 남아 있다):** Step 2 부터 한다.
- **안 나온다(skill 크기 로드맵이 먼저 바꿨다):** 이 파일을 고치지 않는다. `plain-language` 도 나오지 않는지 보고, 테스트를 돌려 통과하는지 본 뒤 과제를 끝낸다. 옛 기준을 되살리지 않는다.

- [ ] **Step 2: 옮기기 전의 출력을 남긴다**

아래에서 `$W` 는 git 저장소 밖의 새 임시 폴더다.

Run: `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh > "$W/before.txt"; echo $?`
Expected: `0`. 출력에 `감시줄을 끼운 글 L<n> · 경계 L<m>` 줄이 있다. 계획을 쓸 때는 기본 브랜치와 E11 모두 `L51 · 경계 L192` 였다.

- [ ] **Step 3: 함수를 옮긴다**

파이썬 조각에서 `sys.path.insert(0, "tools/plain-language")` 와 `import token_boundary as tb` 를 지우고 그 자리에 아래를 넣는다. 부르는 줄은 `b = boundary(M)` 이 된다.

```python
LIMIT = 5000
def toks(s):
    a = sum(1 for c in s if ord(c) < 128)
    return (len(s) - a) + a / 3.0
def boundary(lines):
    start = lines.index("---", 1) + 1 if lines and lines[0] == "---" else 0
    cum = 0.0
    for i in range(start, len(lines)):
        cum += toks(lines[i] + "\n")
        if cum > LIMIT:
            return i
    return None
```

위의 주석 두 줄은 이렇게 바꾼다.

```
# 사전 검사 줄 자리에 감시줄을 끼운 글에서 kill switch 목록 절이 앞 5,000토큰(어림) 안에서 시작한다.
# 어림: frontmatter 를 빼고, ASCII 는 3자에 1토큰 · 그 밖의 글자는 1자에 1토큰으로 센다(많게 잡는 쪽).
```

- [ ] **Step 4: 옮긴 뒤의 출력이 같은지 본다**

Run: `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh > "$W/after.txt"; echo $?; diff "$W/before.txt" "$W/after.txt" && echo SAME`
Expected: `0` 과 `SAME`

- [ ] **Step 5: 사본을 망가뜨려 본다**

보안 확인이라 `docs/testing.md` 의 「보안 갈래」 를 따른다. 아래를 `$W/variants.sh` 로 저장하고 `bash "$W/variants.sh" "$W"` 로 리포 루트에서 돌린다. 사본은 `$W` 안에만 만든다.

```bash
set -u
export PYTHONDONTWRITEBYTECODE=1
W="$1"; R="$(git rev-parse --show-toplevel)"
S=plugins/quality-gates/skills/artifact-critique/SKILL.md
T=plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
cat > "$W/mk.py" <<'PY'
import sys
kind, src, out = sys.argv[1:4]
L = open(src, encoding="utf-8").read().split("\n")
k = L.index("## kill switch")
e = next(i for i in range(k + 1, len(L)) if L[i].startswith("## "))
sec, rest = L[k:e], L[:k] + L[e:]
if kind == "pad": L = L[:k] + ["가" * 100] * 50 + [""] + L[k:]
elif kind == "drop": L = rest
elif kind == "dup": L = L[:e] + sec + L[e:]
elif kind == "after":
    g = next(i for i, l in enumerate(rest) if l.startswith("## 진입 게이트"))
    n = next(i for i in range(g + 1, len(rest)) if rest[i].startswith("## "))
    L = rest[:n] + sec + rest[n:]
elif kind == "shape": L[k] = "### kill switch"
elif kind == "short": L = L[:e + 3]
open(out, "w", encoding="utf-8").write("\n".join(L))
PY
one() {
  mkdir "$W/$1" && (cd "$R" && tar cf - plugins/quality-gates shared) | tar xf - -C "$W/$1"
  python3 "$W/mk.py" "$1" "$R/$S" "$W/$1/$S"
  (cd "$W/$1" && bash "$T" > "$W/$1.txt" 2>&1; echo "== $1 rc=$?" > "$W/$1.res"
   grep -E 'kill switch 목록 절' "$W/$1.txt" >> "$W/$1.res")
}
for v in same pad drop dup after shape short; do one "$v" & done; wait
for v in same pad drop dup after shape short; do cat "$W/$v.res"; done
```

Expected:

| 사본 | 결과 |
|---|---|
| `same` 고치지 않음 | rc 0 |
| `pad` 앞의 글만 늘림 | rc 1. 경계 확인 한 줄만 실패하고 순서 확인은 통과한다 |
| `drop` 안내 절을 지움 | rc 1 |
| `dup` 안내 절이 둘 | rc 1 |
| `after` 진입 게이트 뒤로 보냄 | rc 1. 순서 확인이 실패한다 |
| `shape` 제목의 꼴을 바꿈 | rc 1 |
| `short` 본문이 짧음 | 뒤의 글이 없어 rc 1 이지만 경계 확인 줄은 통과한다 |

다르게 나오면 멈추고 까닭을 찾는다. 결과는 최종 보고에 싣고 `$W` 를 지운다.

- [ ] **Step 6: 커밋**

```bash
git commit -m "test(qg): 끄기 설정 확인이 쓰던 토큰 어림을 테스트 안으로 옮긴다" -- plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
```

### Task 3: 승인받은 표대로 옮기고 지운다 (AC1 · AC3 · AC5 · AC6)

**Files:**
- Modify: `plugins/spec-distill/tests/test_plain_gate_templates.sh`, `plugins/spec-distill/tests/test_session_record.py:380`, `docs/removed-tests.md`
- Delete: `shared/tests/test_window_phrases.sh`, `tools/plain-language/`

**Interfaces:**
- Consumes: 과제 1 의 승인받은 표, 과제 2 의 테스트

- [ ] **Step 1: 승인을 확인한다**

리더가 전한 승인이 지금 표의 모든 행에 닿는지 본다. 아니면 멈춘다.

- [ ] **Step 2: 10행을 옮긴다**

표에서 10행이 「지움」 으로 바뀌었으면 이 걸음과 Step 3 을 건너뛴다. 아니면 템플릿 테스트의 「⑬ 질문 본문의 규칙」 에서 `STEP8` 을 보는 줄 바로 아래에 한 줄을 넣는다. 글자는 지울 테스트가 보던 것 그대로다.

```bash
assert_eq "$(cnt "$F_RD" '질문마다 결정 하나를 묻고 함께 알린다')" "1" "질문 본문: 절차서가 질문마다 함께 알릴 것을 적는다"
```

Run: `bash plugins/spec-distill/tests/test_plain_gate_templates.sh`
Expected: 새 줄을 포함해 모두 통과

- [ ] **Step 3: 옮긴 확인이 잡는지 본다**

git 저장소 밖의 임시 폴더에 `plugins/spec-distill` · `plugins/quality-gates` · `shared` 를 복사한다(링크는 링크로 둔다). 사본의 `shared/docreview/references/reviewing-document.md` 에서 「질문마다 결정 하나를 묻고 함께 알린다」 로 시작하는 문장을 지우고 사본의 템플릿 테스트를 돌린다.
Expected: 새 줄이 실패한다. 고치지 않은 사본에서는 통과한다.

- [ ] **Step 4: 옮긴 것을 커밋한다**

```bash
git commit -m "test(spec-distill): 절차서의 질문 규칙 확인을 템플릿 테스트로 옮긴다" -- plugins/spec-distill/tests/test_plain_gate_templates.sh
```

- [ ] **Step 5: 지운다**

```bash
git rm -r tools/plain-language shared/tests/test_window_phrases.sh
```

`plugins/spec-distill/tests/test_session_record.py` 의 `test_unparsed_input_raw_is_read` 줄 끝 주석을 `# 풀리지 않은 입력은 raw 글에서 읽는다` 로 바꾼다.

- [ ] **Step 6: `docs/removed-tests.md` 에 적는다**

파일 끝에 아래 다섯 줄을 더한다. 표의 「지움」 행만 적고 옮긴 10행은 적지 않는다. 23행은 E11 이 적었다. 표가 바뀌었으면 줄도 맞춘다. `<날>` 은 지운 날이다. PR 번호는 PR 을 연 쪽이 채운다.

```
- <날> · shared/tests/test_window_phrases.sh 코퍼스 확인 둘 · 문구 목록 확인 둘 · 부재 확인 다섯(「위에 적었다」 · 「이유는 질문 위 글에」 · 「제안 이유는 게이트 앞 글」 · 「(위 「낮춘 지적」 절)」 · 「옵션 description 에 싣지 않습니다」) · 지키던 것: 질문 창에서 안 보일 수 있는 글을 가리키는 옛 문구가 돌아오지 않는다 · 판정: 첫째 줄(문장의 글자를 정하지 않기로 했다) · 지금 지키는 것: 「(위 「낮춘 지적」 절)」 은 plugins/quality-gates/tests/test_lowered_gate_wiring.sh, 「옵션 description 에 싣지 않습니다」 와 「경고 N개 — 위에 적었다」 는 plugins/spec-distill/tests/test_plain_gate_templates.sh · 나머지는 없음 — 받아들임 · PR #<번호>
- <날> · shared/tests/test_window_phrases.sh 양의 짝 여섯(proceed-gate.md · finishing.md 의 본문 규칙 · spec-review · reviewing-brief · quality-pipeline 둘) · 지키던 것: 옛 문구가 있던 자리에 새 문장이 있다 · 판정: 둘째 줄(상대가 이미 지킨다) · 지금 지키는 것: 앞의 넷은 plugins/spec-distill/tests/test_plain_gate_templates.sh, 뒤의 둘은 plugins/quality-gates/tests/test_lowered_gate_wiring.sh · PR #<번호>
- <날> · shared/tests/test_window_phrases.sh 양의 짝 「덩어리 수 · 파일 영역 수 · 원문 갈래 수를 함께 알리고」 · 지키던 것: 일을 나눌지 묻는 질문에서 세 숫자를 함께 알린다 · 판정: 첫째 줄 · 지금 지키는 것: 질문 앞에서 세 숫자를 알리는 것과 두 갈래는 plugins/spec-distill/tests/test_decompose_surface.sh · 질문에서 알리는 것은 없음 — 받아들임 · PR #<번호>
- <날> · tools/plain-language/test_measure_output.py 전체(7케이스) · 지키던 것: 세션 기록에서 글의 양과 상태 줄을 세는 계산이 맞다 · 판정: 첫째 줄(확인하던 도구를 지운다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · tools/plain-language/test_measure_questions.py 전체(13케이스) · 지키던 것: 세션 기록에서 질문을 skill 별로 세는 계산이 맞다 · 판정: 첫째 줄(확인하던 도구를 지운다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
```

- [ ] **Step 7: 고친 것과 닿는 테스트를 돌린다**

서로 기대지 않으니 함께 돌린다.

```bash
bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh
bash plugins/spec-distill/tests/test_plain_gate_templates.sh
python3 -m unittest plugins/spec-distill/tests/test_session_record.py
```

Expected: 넷 모두 rc 0

- [ ] **Step 8: 남은 참조를 찾는다**

과제 1 Step 2 의 `git grep` 을 다시 돌린다.
Expected: 0줄. 지난 기록(`docs/removed-tests.md` 의 옛 줄)은 고치지 않는다.

- [ ] **Step 9: 커밋**

```bash
git commit -m "chore(tools): 낡은 측정 도구와 옛 문구 테스트를 지운다" -- tools/plain-language shared/tests/test_window_phrases.sh plugins/spec-distill/tests/test_session_record.py docs/removed-tests.md
```

### Task 4: 마지막 전체 리뷰와 PR 앞 대조 (AC1 · AC2 · AC3 · AC4 · AC5 · AC6)

**Files:**
- Create(git 밖): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E7/impl-ac-report.md`

- [ ] **Step 1: 바뀐 파일을 본다**

Run: `git diff --stat origin/main...HEAD`
Expected: 「파일」 절의 것과 E7 의 설계 · 계획뿐이다. `plugin.json` · CHANGELOG · skill · 참고 문서가 없다. 테스트에 더해진 줄은 과제 2 의 함수와 과제 3 의 한 줄뿐이다.

- [ ] **Step 2: 넘겨받은 것을 다시 본다**

과제 1 Step 3 을 다시 한다. 그 뒤 새로 생긴 E7 행이 없어야 한다.

- [ ] **Step 3: 전체 리뷰를 받는다**

고른 실행 방식의 마지막 전체 리뷰다. 리뷰어는 최상 등급(`top`)으로 띄운다. 넘기는 글에 아래를 싣는다.

1. 설계문서의 `## Acceptance Criteria` 전체. AC 마다 `AC1: 구현됨 — <근거>` 꼴로 한 줄씩 보고하게 한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다.
2. 설계의 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 묻는다.
3. 승인받은 표와 지운 확인, `docs/removed-tests.md` 의 줄이 서로 맞는지 묻는다.
4. 과제 2 의 사본 결과와 이 계획의 Review Focus.
5. Global Constraints 의 전체 테스트 줄.

- [ ] **Step 4: 보고를 적고 대조한다**

AC 줄 여섯을 위 보고 파일에 적는다. 미룸 · 빠짐과 리뷰 뒤로 미룬 것은 설계문서의 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올려 커밋한다.

```bash
python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/output-improvement-check/docs/superpowers/specs/2026-12-24-drop-plain-language-tools-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E7/impl-ac-report.md
```

경고 줄을 하나도 빼지 않고 리더를 거쳐 사용자에게 보인다. PR 본문에는 승인받은 표를 그대로 싣는다. 「`docs/removed-tests.md` 의 PR 번호를 채워야 한다」 를 끝 보고에 적는다.

## 설계에 없던 결정

1. 표 10행을 옮길 곳으로 `test_plain_gate_templates.sh` 를 골랐다. 같은 절차서의 같은 단계를 이미 보는 테스트다. 설계는 「옮길 확인이 나오면」 이라고만 적었다.
2. 표 12행의 질문(일을 나눌지)은 동의 질문으로 보지 않았다.
3. 사본 하나(`short`)를 더했다. 본문이 5,000토큰보다 짧을 때도 경계 확인이 통과하는지 한 번 본다.
