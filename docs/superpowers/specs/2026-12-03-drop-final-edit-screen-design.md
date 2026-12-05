---
name: drop-final-edit-screen
type: design
created_at: 2026-12-03
next_phase: superpowers:writing-plans
---

# intent-sync 확정 직전 저자 편집 화면 걷어내기 — 설계

intent-sync 의 확정 게이트 바로 앞에서 도는 「검사 2 — 저자 편집 공시」를 지운다. 라운드 게이트마다 도는 같은 화면은 그대로 둔다.

크기: 작은 변경이다. 이 짧은 설계문서로 가고, 빌더 점검과 spec-review 는 돌리지 않는다(내가 정함 — 지우기만 하는 일이고 새 동작이 없다).

## Context / Why

- 사용자 원문(2026-12-03):
  - 「sync intet 마지막 부분 다 보여주고 놔둘지 선택하는거 별로인듯함 제거」
  - 무엇이 별로였는지 묻자: 「끝에서 한 번 더 묻는 게 군더더기야」
  - 길 셋 가운데 A(그냥 지운다)를 골랐다: 「A 로 가자」
- 지금 동작: 확정 게이트 직전에 검사 넷(표시 · 저자 편집 공시 · 문구 없는 drop · `check_seed.py`)을 돈다. 검사 2 는 기준 사본과 seed 의 diff 를 전부 보이고, 덩어리마다 「그대로 둔다 / 되돌린다」 처분을 받는다(`plugins/spec-distill/skills/intent-sync/SKILL.md` `### 게이트 직전` · `### 저자 편집 공시`).
- 다시 정하는 결정(P23): 처음 설계(`docs/superpowers/specs/2026-09-16-framing-intent-drift-design.md` §5.5 변경 D)는 이 화면을 「마지막 라운드 뒤의 편집이 보이는 유일한 자리」로 두었다. 사용자는 그 틈을 알고 A 를 골랐다. 그 결정을 사용자 동의로 다시 정한다.

## Goals

1. 확정 게이트 직전 검사가 셋이다 — 검사 1 표시 · 검사 2 문구 없는 drop · 검사 3 구조(`check_seed.py`). 덩어리 화면 · 처분 질문이 확정 직전에 뜨지 않는다.
2. 라운드 게이트의 저자 편집 공시(미리 보기 → 이유 파일 → 공시 → 처분)는 동작이 그대로다.
3. 지운 검사를 가리키던 글이 SKILL 에 남지 않는다. 예: 「검사 넷」, 「떼는 것도 편집이라 검사 2 에서」, 「(확정 직전 검사 2 면 …)」, 「확정 게이트 직전 화면에는 권장이 없다」, `hunks-final.json`.

## Non-goals

- 라운드 게이트의 덩어리 화면 · 권장 규칙 · 처분 순서(쓴 지적 목록 → 되돌리기 → 기록 → 기준 사본 교체)를 바꾸지 않는다.
- `seed_edit_diff.py` 의 `init` · `hunks` · `revert` · `accept` 계약을 바꾸지 않는다.
- 「seed 에서 덜어 낸 것 — 되살리기 / 그대로 둔다」 질문은 그대로 둔다.
- 확정 게이트의 선택지(이어서 컨텍스트 쌓기 · 수정 필요 · 멈춤 / 압축 게이트 넷)를 바꾸지 않는다.

## Anti-goals

- 라운드 게이트의 공시까지 사라지거나 약해진다.
- 원장 자리를 거부한 세션(`LEDGER_REFUSED`)이 리뷰 없이 확정 게이트에 닿는다. 지금은 검사 2 · 3 이 둘 다 막는다. 검사 2 가 빠져도 drop 검사(새 검사 2)가 막아야 한다.

## Constraints

- 사용자가 받아들인 손실: 마지막 라운드 뒤의 편집은 따로 보이지 않고 확정으로 간다. 대상은 셋이다 — 마지막 라운드에서 「적용」을 고른 `fix`, 「되살리기」로 다시 넣은 문장, 근거 없는 확인 표시를 뗀 편집. 사용자가 다시 보고 싶으면 확정 게이트의 「수정 필요」가 남는다.
- 판 올림: spec-distill 설치본(`skills/` · `scripts/`)이 바뀌므로 `plugin.json` 판을 올린다. 12.1.1 → 12.2.0 이다(내가 정함 — 고침이 아니라 동작을 빼는 변경이고, 호출 이름은 그대로다). CHANGELOG `Removed` 에 적는다. 계획을 쓸 때 기본 브랜치의 판을 다시 확인한다.
- 추천 전수 검사 표(`shared/tests/fixtures/ask-sites.tsv` 99행)의 끝 문장이 지우는 문장(「확정 게이트 직전 화면에는 권장이 없다.」)이다. 그 행의 끝 앵커를 남는 문장으로 옮긴다.

## Approaches

| 길 | 무엇 | 얻는 것 · 잃는 것 | 결과 |
|---|---|---|---|
| A. 그냥 지운다 | 검사 2 를 통째로 지우고 검사를 셋으로 줄인다 | 끝에서 다시 묻지 않고 코드가 준다 · 마지막 라운드 뒤 편집의 관측을 잃는다 | **사용자가 고름** |
| B. 보여 주기만 | 확정 게이트 앞 글에 diff 를 싣고 묻지 않는다 | 편집이 계속 보인다 · 끝에서 읽는 부담이 남는다. 처음 설계가 「공시는 무응답이 가능하다」로 버린 꼴이다 | 버림 |
| C. 이유 없는 편집만 묻는다 | 저자가 이유를 「없음」으로 댄 덩어리가 있을 때만 화면을 띄운다 | 평소엔 묻지 않는다 · 이유는 저자의 말이라 지적 하나만 대면 빠져나간다. 복잡함만 는다 | 버림 |

## 바꾸는 것

### `plugins/spec-distill/skills/intent-sync/SKILL.md`

- `### 게이트 직전 — 넷, 이 순서로` → `### 게이트 직전 — 셋, 이 순서로`. 「검사 2 — 저자 편집 공시」 문단과 그 펜스 둘(확정 직전 미리 보기 · `hunks-final.json` 공시)을 지운다. 옛 검사 3 · 4 를 검사 2 · 3 으로 번호를 옮긴다.
- 검사 1 문단에서 「떼는 것도 편집이라 검사 2 에서 사용자 앞에 옵니다」 · 「(떼는 것도 편집이라 검사 2 로 옵니다)」를 지운다. 검사 1 펜스의 주석과 알림 「검사 2 · 3」 을 「검사 2」 로 바꾼다.
- `### 게이트 앞 공시` 의 「검사 넷」 두 곳(본문 첫 줄 · 되살리기 문단의 「검사 넷(표시 · 저자 편집 공시 · 문구 없는 drop · `check_seed.py`)」)을 셋으로 고친다.
- `## degrade 채널` 의 「(`### 게이트 직전` 검사 3)」 → 「검사 2」.
- `### 저자 편집 공시`:
  - 제목 「— 라운드 게이트 앞 · 확정 게이트 앞」 → 「— 라운드 게이트 앞」.
  - 「확정 게이트 직전 화면에는 권장이 없다.」 를 지운다.
  - 「(확정 직전 검사 2 면 그 검사의 두 펜스)」 세 곳(rc 4 문단 · 처분 펜스의 revert 실패 알림 · 처분 펜스 아래 문단)을 지운다.
  - 처분 펜스의 덩어리 JSON 을 자리표에서 `HUNKS_JSON="$STATE_DIR/hunks.json"` 으로 박는다. 화면이 하나뿐이라 고를 이름이 없다. 「처분 펜스의 덩어리 JSON 자리에는 그 화면의 공시 펜스가 쓴 파일 이름을 넣습니다 — …」 문장도 지운다(내가 정함 — 자리표를 두면 남은 화면 하나에도 이름을 잘못 넣는 길이 열려 있다).
- `### 게이트` 규칙 1 의 「그 편집은 다음 공시에서 덩어리째 사용자 앞에 다시 온다」 → 「그 편집은 다음 라운드 게이트의 공시에서 덩어리째 사용자 앞에 온다」.

### `plugins/spec-distill/scripts/seed_edit_screen.py`

- `screen` 의 `--final` 인자와 `build_screen(..., final=...)` 매개변수를 지운다. 머리 주석의 사용법 줄에서도 뺀다. 부르는 곳이 확정 직전 공시 하나뿐이다.

### 그 밖

- `shared/tests/fixtures/ask-sites.tsv` 99행의 끝 앵커를 옮긴다.
- `plugins/spec-distill/CHANGELOG.md` `## [12.2.0]` 에 `Removed` 를 적는다. `plugin.json` 판을 올린다.
- `docs/removed-tests.md` 에 아래 표의 줄을 남긴다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 확정 절의 실행 줄 | `## 확정` 절 bash 가 `seed_edit_diff.py" hunks` · `seed_edit_screen.py" preview` 를 부르지 않는다. 양성 짝: 같은 절이 `seed_review_log.py" check-drops` 를 부른다(있는 단언) | 잡는 것: 확정 직전 화면이 다시 들어오는 회귀 / 못 잡는 것: 실제 실행에서 질문이 뜨는지 | `test_framing_review_contract.sh` (AC6 줄 194 를 부재 단언으로 뒤집는다) |
| 원장 거부 세션의 확정 | 링크된 `.docreview` 아래에서 검사 1 · 2(drop)가 죽지 않고, 새 검사 2 가 「엔진 리뷰 없이 drop 검사를 통과시키지 않는다」 · `final_drops_rc=2` 로 막는다 | 잡는 것: 검사가 줄어 리뷰 없이 확정에 닿는 회귀 / 못 잡는 것: — | `test_ledger_wiring.sh` T8 관문(a) (C1 · C2 두 펜스로 줄이고 있던 drop 단언을 그대로 둔다) |
| 라운드 공시 | 라운드 공시 · 미리 보기 · 처분 펜스의 있는 단언이 그대로 GREEN 이다. 처분 펜스는 박은 `hunks.json` 으로 돈다 | 잡는 것: 라운드 쪽을 함께 깨뜨리는 편집 / 못 잡는 것: — | `test_framing_review_contract.sh` (반복문을 `round_disc` · `round_pv` 하나로, `disp_fence` 의 이름 치환을 뺀다) |

새 테스트는 쓰지 않는다. 첫 행은 있는 단언 하나를 뒤집고, 나머지는 있는 단언을 그대로 쓴다.

### 지우거나 줄이는 확인

판정은 `docs/testing.md` 「값 대비 비용」 의 줄이다. 셋 다 확인한 동작이 사라져 지킬 문장이 없다.

| 테스트(파일 · 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인 |
|---|---|---|---|---|
| `test_framing_review_contract.sh` T10-b 185 · AC10 187 · AC9 196 · 197 | 지우기 | 검사 2 의 rc 4 · `hunks-final.json` · 미리 보기 · `--final` 실행 줄 | 해당 없음(동작 사라짐) | 없음 |
| 같은 파일 T10-b 182 · 183 · 186 | 줄임 | 라운드 화면의 rc 4 · revert 실패 · `hunks.json` 문장 — 괄호 구절과 「그 화면의」 를 뺀 새 문장으로 문다 | — | 없음 |
| 같은 파일 T10-d(329–336) | 지우기 | 확정 직전 공시가 기준 사본 부재를 「저자 편집 없음」 으로 내지 않는다 | 라운드 공시 쪽 같은 갈래는 `final_disc` 반복문 밖에 따로 없다 — 받아들임(라운드 펜스의 rc 3 문장은 그대로 남는다) | 없음 |
| 같은 파일 공시 반복문의 `final_disc` 회차 · `$other` 단언 · 미리 보기 반복문의 `final_pv` 회차 | 줄임 | 두 화면이 서로의 JSON 을 지운다 · 확정 직전 펜스도 같은 공시 규칙을 지킨다 | `round_disc` · `round_pv` 회차가 같은 규칙을 그대로 문다 | 없음 |
| 같은 파일 AC10 485 · 486(처분 펜스 자리표) | 줄임 | 처분 펜스가 JSON 이름을 박지 않는다 → 박은 이름이 `hunks.json` 이다 | — | 없음 |
| 같은 파일 처분 (j) 묵은 덩어리 JSON(607–631) | 지우기 | 라운드 JSON 이름으로 검사 2 화면을 처분하면 번호 대조가 멈춘다 | 해당 없음(화면이 하나라 다른 화면의 JSON 이 없다) | 없음 |
| 같은 파일 I2 검사 2(662–664) · 빈 STATE_DIR 검사 2(693–694) · 「되돌린다를 받으면 검사 1 부터」(703) | 지우기 | 검사 2 의 엔진 자리 부재 · 빈 자리 · 되돌림 뒤 재검사 | 해당 없음(동작 사라짐) | 없음 |
| `test_ledger_wiring.sh` T8 관문(a) 의 검사 2 단언 다섯(977 · 979 · 980 · 981 · 982)과 C2 펜스 · 976 문구 | 지우기(976 은 줄임) | 원장 거부 세션에서 저자 편집 공시가 「검사 불가」 로 막는다 | drop 검사의 같은 단언(978 · 983 · 984 · 985)이 「리뷰 없이 확정에 닿지 않는다」 를 그대로 문다 | **있음** — 경로 · 링크 울타리. 976–985. 남는 drop 단언으로 울타리가 유지된다 |
| `test_seed_edit_screen.sh` AC4 `scr fixok --final` 세 단언(315–318) · 설명 꼴 `q5f --final`(552–553) | 지우기 | 확정 직전 화면엔 권장이 없고 이유 줄 · 설명 꼴은 같다 | 해당 없음(`--final` 사라짐) | 없음 |
| `test_state_dir_writes.sh` `rf_hunks_stale_removed`(700 · 706–707) | 지우기 | 라운드 공시가 지난 `hunks-final.json` 을 지운다 | 해당 없음(그 파일을 쓰는 곳이 없다) | 없음 |

메시지 문자열에 검사 번호(「검사 3」)를 적은 단언은 새 번호로 고친다. 동작은 같다.

## Files to Modify

- `plugins/spec-distill/skills/intent-sync/SKILL.md`
- `plugins/spec-distill/scripts/seed_edit_screen.py`
- `plugins/spec-distill/tests/test_framing_review_contract.sh` · `test_ledger_wiring.sh` · `test_seed_edit_screen.sh` · `test_state_dir_writes.sh`
- `shared/tests/fixtures/ask-sites.tsv`
- `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`
- `docs/removed-tests.md`

## Verification Plan

1. 전수 grep — `hunks-final` · `--final` · `검사 넷` · `확정 직전 검사 2` · `확정 게이트 직전 화면` 이 spec-distill 설치본(`plugins/spec-distill/` 와 그것이 링크로 싣는 `shared/`)과 `shared/tests/` 에 0건이다. 지우기 전에 같은 명령이 건수를 내는지 먼저 본다(양성 대조).
2. 고친 테스트 넷과 `shared/tests/test_ask_recommendation.sh`(ask-sites 를 읽는 검사)를 돌린다. 스위트 전체는 머지 전 한 번 돈다.
3. 첫 행의 부재 단언은 변이로 이빨을 본다. 확정 절에 `seed_edit_diff.py" hunks` 줄을 되살린 사본에서 RED 를 보고, 되돌려 GREEN 을 본다.
4. `claude plugin validate plugins/spec-distill`.

## Rejected Alternatives

- **B · C** — 위 Approaches 표.
- **라운드 게이트 화면까지 지우기** — 사용자가 「끝에서 한 번 더 묻는 게」 군더더기라고 했다. 라운드 화면은 범위 밖이다.

## 빌더에게 맡기는 것

- 단언을 지울지 새 문장으로 줄일지가 표와 어긋나 보이는 자리는 표의 「지키던 것」 을 기준으로 고르고, PR 본문에 적는다.
- 공시 펜스의 `find … 'hunks*.json'` 지움은 그대로 둔다. 링크를 writer 앞에서 걷어 내는 몫이 있다(`test_state_dir_writes.sh` 의 링크 단언).
