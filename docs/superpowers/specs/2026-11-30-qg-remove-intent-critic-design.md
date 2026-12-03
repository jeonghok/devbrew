---
name: qg-remove-intent-critic
type: design
created_at: 2026-11-30
next_phase: superpowers:writing-plans
---

# qg 의도 점검 걷어내기 — 설계

qg 의 마지막 단계인 의도 점검(intent-critic)을 통째로 걷어낸다. 그 답에 기대던 지휘자(spec-distill)의 qg 자리 둘(설계 승인 앞 · 로드맵 끝)과 답 기록 장치도 같이 걷어낸다.

## Context / Why

- 사용자 원문(2026-11-30):
  - 「qg에서 의도다 의도가 아니다 하는 부분 없애도록하자」
  - 「askquestion 잡아줘야하는게 많았고 내가 선택한거다 보니 intent 관점에서 상위로 올라가 이게 나중에 유동적으로 바뀌기 어려운 프리즈된 결정으로서 동작하여 완성도를 저하하거나 잘못된 선택으로 쭉 가는경우가 생김」
  - 길은 B(단계 통째로 걷어내기)를 골랐다. 지휘자의 빈 자리 둘도 「둘 다 걷어낸다」를 골랐다.
- 문제는 두 가지다.
  1. **질문 부담.** PR 마다 질문 창이 최대 3개 떴고, 지휘자를 거치면 같은 질문이 다시 옮겨져 왔다.
  2. **굳은 결정.** 「의도다」 답이 답 파일 · 리뷰 기록 파일로 커밋된다. 다음 실행은 그 답을 「이미 답함」으로 걸러 다시 묻지 않는다(`--answered` · `qg_answered.py`). 그때 고른 것이 위 단계 의도처럼 굳는다. 나중에 틀린 것으로 드러나도 다시 열리지 않는다. 레포의 금지 패턴 「Sealed decision」이 qg 안에서 생긴다.
- 지금 상태(조사로 확인):
  - qg: 판정 · 게시 뒤 `references/intent-critic.md` 의 I0~I7 을 돈다. 리뷰어 `quality-gates:intent-critic` 을 많아야 두 번 부르고, 다른 팀 읽기(`other_teams.py`)를 돌린다. 질문을 띄우고, 답 파일을 `docs/qg-intent-answers/` 에 커밋한다(qg 의 유일한 저장소 쓰기다). 돌려주는 꼴 `intent-return.md`(3판)을 쓴다.
  - 지휘자: `skills/epic-conductor/references/qg-review.md` 의 절반 가까이가 이 단계에 기댄다. 리뷰 결과가 왔는지의 표지(`intent-return.md` 있음) · 보낸 범위 확인(`reviewed_base` · `reviewed_head`) · 질문 옮기기 · 기록 파일 · 기록 브랜치 · 「잘못 골랐다」 의 행선 · `--answered` 를 쓴다.
  - qg 의 의도 출처(P3 — `discover-spec.sh` 가 만든 `intent.md`)는 이것과 다른 것이다. 리뷰어들이 판정 기준으로 쓴다. 이 설계는 그것을 건드리지 않는다.

## Goals

1. qg 실행이 게시(또는 게시 건너뜀 공시)와 완료 보고로 끝난다. 의도 점검 질문 · 답 파일 · 답 커밋 · 다른 팀 읽기가 없다. quality-pipeline 실행은 저장소에 쓰지 않는다(같은 플러그인의 artifact-critique 는 이 일과 상관없다).
2. qg 가 `--origin` · `--answered` 인자를 받지 않는다.
3. 지휘자는 qg 를 **머지 앞**(그 좁은 재리뷰 포함)과 **이름으로 청함**에서만 부른다. 설계 승인 앞 · 로드맵 끝 자리가 없다.
4. 지휘자가 리뷰 결과를 qg 의 `result.md` 로 읽는다(왔는지 · 보낸 범위인지 · 판정 · 지적). `intent-return.md` 를 읽지 않는다.
5. 리뷰 기록 파일(`reviews/*.md`) · 기록 브랜치 · 「이미 답한 것」 파일(`qg_answered.py`) · 「잘못 골랐다」 의 행선이 없다.

## Non-goals

- qg 의 판정 쪽(탐지 리뷰어 · 재비판 · 차등 테스트 · e2e 걷기 · 합성 · 게시)은 바꾸지 않는다.
- qg 의 의도 출처(P3)와 그것을 쓰는 리뷰어 입력은 바꾸지 않는다.
- 지휘자의 머지 앞 리뷰 흐름(되돌리기 · 좁은 재리뷰 두 번까지 · 고치지 않은 막는 지적 질문 · 제안 · 낮춘 지적 되올리기)은 바꾸지 않는다.
- 이미 커밋된 지난 기록(로드맵 폴더의 `reviews/*.md`, 지난 설계문서 · 계획 · 인터뷰 문서)은 고치거나 지우지 않는다. 역사 기록이다.
- 다른 팀과 겹치거나 갈라지는 것을 잡는 새 장치를 만들지 않는다. 사용자가 B 를 고르면서 받아들인 손실이다.

## Anti-goals

- 걷어낸 질문이 다른 이름으로 돌아오는 것. 예: 의도 점검 대신 판정 뒤에 「방향이 맞나」를 묻는 새 질문 자리.
- 사용자 답을 기록해 다음 실행에서 거르는 장치가 어디든 남는 것. 굳은 결정의 원인이 이것이다.
- 지휘자가 qg 결과를 읽지 못했는데 조용히 「막는 지적 없음」으로 넘어가는 것. 지금의 「셀 수 없음」 공시는 `result.md` 기준으로 옮겨 지킨다.

## Constraints

- 한 PR 에서 두 플러그인을 함께 바꾼다. qg 만 먼저 인자를 빼면, 깔린 지휘자가 `--origin` · `--answered` 를 붙여 부르다가 멈춘다. 지휘자만 먼저 바꾸면(옛 qg), 지휘자는 늘 범위 모드로 부르고 범위 모드의 qg 는 묻지 않으므로 질문은 뜨지 않는다 — 대신 qg 가 의도 점검 리뷰어(많아야 넷)와 다른 팀 읽기를 그대로 돌리고, 지휘자는 그 결과를 읽지 않아 비용만 든다.
- 판 올림(CLAUDE.md 「판 올림」): quality-gates 18.1.1 → **19.0.0**(인자 · 단계 제거 = breaking). spec-distill 10.4.0 → **12.0.0**(기준 브랜치가 그사이 11.0.0 을 머지해 그 위 major)(지휘자 자리 · 기록 장치 제거 = breaking). spec-distill `dependencies.md` 의 quality-gates 행은 `check_deps.py measure` 로 다시 잰다.
- 사용자가 명시로 정한 제거라 deprecation 창 없이 지우고 CHANGELOG `Removed` 에 적는다(CLAUDE.md 「사용자가 명시 결정한 재건」). 호출 이름(skill 이름)은 바뀌지 않는다. 지우는 agent `quality-gates:intent-critic` 은 skill 이 아니라 dispatch 대상이다. README 의 agent 목록과 Prerequisites 를 맞춘다.
- 테스트를 지울 때는 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」을 따른다. 표를 사용자에게 보여 승인받은 뒤 지우는 커밋을 만들고, 확인이 사라지는 것은 `docs/removed-tests.md` 에 한 줄씩 남긴다.
- 페르소나 · 리뷰어 파일 삭제는 보안 민감 편집이다(CLAUDE.md 「Persona 파일」). PR 본문에 「지우는 리뷰어는 판정 밖 조언자였고 판정 리뷰어 · 임계치는 그대로」임을 적는다.
- 끄기 변수 `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` 는 이미 은퇴했다(18.0.0). `switches.md` 의 그 행은 「단계 제거(19.0.0)」로 고쳐 남긴다. 옛 이름을 켠 사용자에게 아무 일도 일어나지 않는 것은 그대로다.

## Approaches

- **A — 묻기 · 답 기록만 걷어내기.** 리뷰어와 다른 팀 읽기를 남기고, 의심은 참고 목록으로만 보인다. 굳는 원인은 없어진다. 하지만 같은 의심이 매 실행 다시 보이고 리뷰어 비용이 남는다.
- **B — 단계 통째로 걷어내기 (사용자가 고름).** 리뷰어 · 다른 팀 읽기 · 질문 · 답이 모두 사라진다. 가장 가볍다. 다른 팀과 겹치거나 갈라지는 것을 잡던 눈은 잃는다.
- 지휘자 쪽 빈 자리(설계 승인 앞 · 로드맵 끝): 「둘 다 걷어낸다」(사용자가 고름) · 「자리는 남기고 코드 리뷰만」 · 「설계 승인 앞만 걷어낸다」 가운데 첫째.

## 설계

### qg (quality-gates 19.0.0)

1. **단계 제거.** `SKILL.md` 의 Final verdict 끝에서 「게시 뒤 intent-critic 단계」로 가는 줄을 지운다. 실행의 마지막 스크립트 출력은 게시 줄(또는 게시 건너뜀 공시)이 되고, 그 뒤에 돌려주는 꼴(return block)과 할 일 줄로 끝낸다. 흐름 그림(` └ intent-critic ── …`), frontmatter `description` 의 끝 문장, 「저장소에 쓰는 곳은 답 파일 하나」 문장(쓰는 곳 없음으로), 불변식 표의 IC1 행, gh 를 부르는 스크립트 목록의 `other_teams.py` 도 맞춘다.
2. **지우는 파일.** `agents/intent-critic.md` · `skills/quality-pipeline/references/intent-critic.md` · `scripts/intent_critic.py` · `scripts/intent_answers.py` · `scripts/intent_origin.py` · `scripts/other_teams.py`. 이 넷 밖의 파일은 이 넷을 import 하지 않는다(조사로 확인 — 밖에서 가리키는 것은 `review-diff.sh` 의 주석 하나다). 이 넷이 가져오는 공유 모듈(`adjudication` · `doc_paths` · `render_disposition` · `qg_nonce`)은 다른 스크립트도 쓰므로 지우지 않는다. 계획 단계에서 한 번 더 전수 grep 한다.
3. **인자.** `setup-qg.sh` 의 `--origin` · `--answered` 갈래와 도움말 줄을 지운다. 이제 두 인자는 알 수 없는 인자로 멈춘다(rc 와 사유는 다른 알 수 없는 인자와 같다). `SKILL.md` 의 두 인자 설명 문단도 지운다.
4. **세션 파일.** 시작 때 지우는 목록에서 `other-teams.md` 와 `intent-*` 를 뺀다. `review-diff.sh` 가 쓰는 `review-i<N>.mode` 는 `intent_critic.py filter` 만 읽었다(조사로 확인 — 다른 독자 없음). 그 쓰기와 머리 주석 줄을 지우고, 그 쓰기를 무는 `test_review_diff.sh` 의 `case_mode_file_records_the_mode` 를 지운다. `QG_NAMES` 의 `other-teams\.md` 갈래를 지운다.
5. **문서.** `state-file-format.md` 의 `## intent-critic` 절과 `intent-*` 파일 설명 · README 의 intent-critic 절 · 다른 팀 기록 절 · agent 목록 · CHANGELOG `## [19.0.0]`(Removed: 단계 · agent · 인자 둘 · 답 파일 · 다른 팀 읽기 · 설정 넷)을 맞춘다. 설정 넷은 `intent_critic.py` 만 읽던 것이다 — `DEVBREW_QUALITY_GATES_INTENT_ANSWERS_DIR` · `DEVBREW_QUALITY_GATES_INTENT_CRITIC_MAX_BYTES` · `DEVBREW_QUALITY_GATES_OTHER_TEAMS_MAX_BYTES` · `DEVBREW_QUALITY_GATES_INTENT_DOC_MARKERS`. README 설정 절에서 지우고, CHANGELOG Removed 에 「값을 정해 두었다면 더 읽지 않는다」를 적는다. `SKILL.md` frontmatter `argument-hint` 의 `--origin` · `--answered` 도 지운다.
6. **이미 커밋된 답 파일.** 이 레포에는 `docs/qg-intent-answers/` 파일이 없다. 다른 레포에 남은 답 파일은 그대로 두고 더 읽지 않는다. CHANGELOG 에 「남은 `docs/qg-intent-answers/` 는 지워도 된다」 한 줄을 적는다.

### 지휘자 (spec-distill 12.0.0)

1. **호출 줄.** `qg-review.md` `## 호출 줄` 을 `/quality-gates:quality-pipeline range <시작>..<끝> --suite-lock '<스위트 잠금 경로>'` 로 줄인다 — `--origin` · `--answered` 만 빼고 스위트 잠금 인자는 남긴다. 담당자의 「모르는 인자면 빼고 다시 부른다」 예외는 `--suite-lock` 하나만 남긴다(`--answered` 갈래와 그 보고 줄을 지운다).
2. **자리.** 자리 표를 두 행(머지 앞 · 이름으로 청함)으로 줄인다. 표의 「원문」 · 「잘못 골랐다」 · 「기록이 실리는 곳」 칸도 지운다. 지울 것:
   - `### spec 승인 앞` 절, 그리고 `conducting-step-3.md` 의 「spec 리뷰를 부르기 전에 품질 게이트 리뷰를 끝낸다」 줄. 설계 → spec 리뷰로 바로 간다. `spec-resend` 표지도 없어진다.
   - `### 로드맵 끝` 절, 그리고 `conducting-step-7.md` 의 로드맵 끝 qg 리뷰 · 그 담당자의 옮김 대조 줄. epic-conductor `SKILL.md` 의 `### 7. 옮김 대조` 에 있는 「로드맵 끝(걸음 7)에는 로드맵 리뷰 담당자의 relay 폴더(`--name roadmap`)로 같은 자리를 한 번 부르고」 문장과, 사람에게 쓰는 글 규칙 문단의 「로드맵 리뷰면 「로드맵」」 꼬리도 지운다. 걸음 7 은 끝에서 끝 확인 → 지휘 기록을 실은 로드맵 수정 PR(지금 「기록 브랜치의 PR 이 없으면」 갈래)로 닫는다. `### 이미 보낸 것` 의 「로드맵을 닫는 PR 이 머지된 로드맵에서는 자동 자리를 보내지 않는다」 문단(`reviews/<날짜>-roadmap-end.md` 표지)은 대신할 표지를 두지 않고 지운다 — 남는 자동 자리(머지 앞 · 좁은 재리뷰)는 둘 다 열린 에픽 PR 이 있어야 생기므로 닫힌 로드맵에서는 애초에 생기지 않는다. *(설계자 판단 — 지휘자가 PR 없이 스스로 보내는 자동 자리가 다시 생기면 그때 정리 뒤에도 남는 표지를 새로 정한다)*
   - `### 이미 보낸 것` 의 자동 자리는 머지 앞과 그 좁은 재리뷰 둘이 된다. 머지 앞의 「보내도 되는 횟수」 식에서 `premerge-resend-pr<번호>` 항을 지운다 — 그 표지를 만들던 곳은 「잘못 골랐다」 행선 하나뿐이라 이제 늘 0 이다. 머지 앞은 PR 마다 한 번이다. team 형식 자리 글자 목록의 `premerge-resend-<과제>-plan<n>` 도 지운다.
3. **이름으로 청함.** 대상 상태별 갈래를 이렇게 바꾼다.
   - 머지된 에픽 · 구현이 끝난 머지 전 에픽 · 구현 중인 에픽: 지금 범위 그대로 보낸다.
   - 설계만 있는 에픽(spec 승인 전): 「설계는 spec 리뷰가 본다 — qg 로 볼 코드가 없다」를 알리고 보내지 않는다. *(설계자 판단)*
   - 로드맵 이름: 「로드맵 단위 qg 리뷰는 없다 — 에픽 이름으로 청한다」를 알리고 보내지 않는다. 기록 브랜치가 없어져 볼 범위가 없다. *(설계자 판단)*
   - 이름으로 청한 리뷰의 지적은 지금처럼 후속 PR 의 고칠 목록에 올린다.
4. **결과 읽기.** 담당자가 옮기는 파일은 `result.md` · `findings-pre-merge.yaml`(있으면)이다. `intent-return.md` · 다른 팀 기록은 옮기지 않는다.
   - 결과가 왔는지의 표지는 「보관 폴더에 `## 판정` 절이 있는 `result.md`」다.
   - 보낸 범위의 것인지는 `result.md` 의 `## 범위`(range-scope 원문)의 `start` · `end` 를 호출 줄의 시작 · 끝과 앞 8자로 견준다. 지금의 `reviewed_base` · `reviewed_head` 확인은 의도 점검 질문을 옮길지만 갈랐다 — 지적 목록은 담당자 보고에서 와서 그대로 썼다. 새 확인은 **리뷰 전체를 셀지**를 가른다 — 담당자 보고의 지적도 같은 qg 세션 폴더(`findings-pre-merge.yaml`)에서 나오므로, 범위가 다르면 보고도 다른 실행의 것으로 본다. *(사용자 결정 — 리뷰 3라운드)*
     - 범위가 다르거나 `## 범위` 가 없으면 담당자 보고가 있든 없든 지적을 싣지 않고 결과 줄 전체를 「셀 수 없음 — 결과가 보낸 범위의 것이 아니다(<start 앞 8자>..<end 앞 8자>)」 로 쓴다. 그 뒤는 지금의 `### 보내지 못했거나 셀 수 없이 끝난 리뷰` 그대로다(사유와 함께 보이고 쌓인 기록에 한 줄 · 스스로 다시 보내지 않고 사용자가 이름으로 청하면 다시 시도한다). 머지 앞이면 #357 의 머지 관문을 따른다 — 그 리뷰는 「얻지 못함」 이라 관문이 닫히고, `next` 가 「리뷰가 지적 목록을 얻지 못했을 때」 질문(다시 보낸다 · 리뷰 없이 간다 · 멈춘다)을 낸다. *(사용자 결정 — 계획 단계)*
   - 「· 의도 점검은 셀 수 없음」 꼬리 · 「물을 것」 줄 · 「전에 답해 묻지 않은 것」 · `qg-answered-notices.txt` 줄 · 「원문 없음 / 로드맵 없음」 공시 줄은 지운다.
5. **지우는 것.** `## 묻기` 의 의도 점검 질문 블록 · 질문 틀 · `## 「잘못 골랐다」 의 행선` · `## 보관과 기록 파일` 의 `### 기록 파일` · `### 기록 브랜치` · `### 이미 답한 것` · 「좁은 재리뷰의 의도 점검」 문단 · `scripts/qg_answered.py` 를 지운다. `## 보관과 기록 파일` 은 `### 보관` 만 남긴다.
   - `## 묻기` 의 다른 질문(고치지 않은 막는 지적 · 두 번까지)은 `## 되돌리기` 에 있어 남는다.
   - 「질문이 없는 리뷰」의 쌓인 기록 한 줄은 모든 리뷰의 한 줄이 된다: `<자리 글자> · <범위> · <판정 줄> · <보관 폴더 이름>`.
   - `conducting-step-5.md` 의 「승인 기록 다시 보이기」는 머지 앞 기록 파일의 `- 답:` 줄을 읽었다. 그 출처를 뺀다.
6. **규모 줄.** 지휘자 시작의 규모 줄 agent 수가 지운 두 자리를 세지 않게 한다. `conductor_sync.py` 의 `AGENTS_PER_EPIC` 은 9 → 8(qg 담당자 4 → 3: 머지 앞 1 · 좁은 재리뷰 기본 2), `AGENTS_ROADMAP_END` 는 1 → 0(또는 상수와 그 덧셈을 지운다 — 계획이 고른다). epic-conductor `SKILL.md` 의 「`9 × 남은 에픽 수 + 1` 대략」 문장과 그 풀이를 `8 × 남은 에픽 수` 로 고친다.
7. **도는 로드맵.** 업그레이드 때 도는 로드맵의 기계 상태에 의도 점검의 `## 기다리는 질문` 줄이나 기록 브랜치 worktree 자원이 남을 수 있다. 옮기는 코드를 두지 않는다. CHANGELOG `## [12.0.0]` 에 「남은 줄은 `ledger drop` 으로, 기록 브랜치는 그대로 두거나 지운다」를 적는다. *(설계자 판단 — 지금 도는 로드맵이 없으면 이 한 줄로 충분하다)*
8. **문서.** README(지휘자 절 · Prerequisites 의 qg 판), `dependencies.md` 의 quality-gates 행(「없을 때」 칸에서 `--answered` · 3판 · 의도 점검 문장을 빼고, 반대 조합을 적는다 — 「깔린 판이 19.0.0 보다 낮으면 qg 가 의도 점검 리뷰어(많아야 넷)와 다른 팀 읽기를 그대로 돌린다. 지휘자는 그 결과를 읽지 않으므로 비용만 든다 — quality-gates 를 19.0.0 이상으로 올린다」. 같은 문장을 spec-distill README Prerequisites 에도 싣는다), `conducting.md` 의 걸음 표 「읽을 것」 칸, `conducting-team.md` · `conducting-manual.md` 가 의도 점검 · 기록 파일을 가리키는 줄, CHANGELOG `## [12.0.0]` 을 맞춘다.

### shared

- `shared/tests/fixtures/ask-sites.tsv` 의 두 행(qg `intent-critic.md` 의 질문 · 지휘자 `qg-review.md` 의 「의도 점검 질문」)을 지운다.
- `test_dispatch_disposition.sh` 가 세는 dispatch 자리에서 intent-critic 두 자리가 빠진다. 앵커 수를 고정해 세는 곳이 있으면 맞춘다.

## 있는 것 검토

| 후보 | 어디 | 맞음 판정 | 쓰나 |
|---|---|---|---|
| qg `result.md` 의 `## 판정` · `## 범위` | `state-file-format.md` | 결과가 왔는지 · 보낸 범위인지를 가를 값이 이미 있다(범위 모드에서 range-scope 원문을 싣는다) | 씀 — `intent-return.md` 대신 |
| 지휘자 「보고 없이 다시 들어왔을 때」 | `qg-review.md` | 이미 `result.md` · `findings-pre-merge.yaml` 에서 판정 · 지적을 다시 싣는 길이다 | 씀 — 기본 길로 넓힌다 |
| 걸음 7 의 「기록 브랜치의 PR 이 없으면 로드맵 수정 PR 에 싣는다」 갈래 | `qg-review.md` · `conducting-step-7.md` | qg 가 없을 때 로드맵을 닫던 길이 이미 있다 | 씀 — 유일한 길로 |
| 은퇴한 끄기 변수 | `switches.md` | 이미 은퇴했다 | 행만 고친다 |

바깥 후보는 찾지 않았다 — 지우는 일이다.

## 상류 · 하류 연계

- 받는 곳: 사용자의 `/quality-gates:quality-pipeline` 호출 · 지휘자 담당자의 호출 줄.
- 넘기는 곳: qg 완료 보고 · `result.md` · PR 코멘트(그대로). 지휘자는 `result.md` · `findings-pre-merge.yaml` 을 읽는다.
- 되돌아오는 길: 방향이 틀렸다는 의심은 이제 qg 가 내지 않는다. 사용자가 알아채면 지금 「한참 뒤에 알아챈 경우」처럼 `/spec-distill:intent-sync` 으로 새 일을 연다. 지휘 중이면 머지 앞 리뷰의 「설계에 닿는 지적」 → `## 사람 자리` 옮기기와 걸음 6 의 남은 에픽 재평가가 피벗 길로 남는다.
- 같은 상태를 읽는 표면: `roadmap-status`(영향 없음 — `roadmap_status.py` 에 reviews · qg 참조가 없다) · `relay-checker`(의도 점검 질문 relay 가 없어질 뿐 다른 relay 는 그대로) · `integration-reviewer`(영향 없음).
- 이음매 담당: 이 PR 하나가 두 플러그인을 함께 바꾼다.

## Acceptance Criteria

- **AC1** qg 실행의 마지막 스크립트 출력이 게시 줄(또는 게시 건너뜀 공시)이다. `SKILL.md` 에 intent-critic 단계로 가는 길 · 단계 이름이 없다. 판정 쪽 동작은 그대로다.
- **AC2** `setup-qg.sh … --answered <p>` 와 `--origin <p>` 가 다른 알 수 없는 인자와 같은 rc · 같은 사유 꼴로 멈춘다.
- **AC3** 지운 여섯 파일이 없고, 플러그인 안 어디에서도 import · 경로로 가리키지 않는다. `quality-gates:intent-critic` agent 가 없다.
- **AC4** quality-pipeline 실행이 저장소에 쓰는 곳이 없다 — quality-pipeline 이 부르는 스크립트 가운데 `git commit` 을 부르는 것이 없다(artifact-critique 의 `artifact_commit.sh` 는 범위 밖이다).
- **AC5** 지휘자 호출 줄이 `range <시작>..<끝> --suite-lock '<스위트 잠금 경로>'` 꼴이다 — `--origin` · `--answered` 가 없고 `--suite-lock` 은 남는다. 담당자의 다시 부르기 예외는 `--suite-lock` 하나다. 자동 자리는 머지 앞 · 좁은 재리뷰뿐이다. 걸음 3 은 설계 → spec 리뷰, 걸음 7 은 끝에서 끝 확인 → 로드맵 수정 PR 이다. 규모 줄의 agent 수가 `8 × 남은 에픽 수` 다.
- **AC6** 지휘자가 결과를 `result.md` 로 가른다: `## 판정` 없음 · `result.md` 없음 → 「셀 수 없음 — <사유>」. `## 범위` 가 없거나 시작 · 끝이 다르면 담당자 보고가 있든 없든 「셀 수 없음 — 결과가 보낸 범위의 것이 아니다」. 어느 갈래도 「막는 지적 없음」으로 넘어가지 않는다.
- **AC7** 「의도다」 · 「잘못 골랐다」 · 「의도 점검」 · `intent-return` · `qg_answered` · 기록 브랜치 · `spec-resend` · `roadmap-end` 가 두 플러그인의 설치본 파일에 남지 않는다. 예외는 CHANGELOG 와 `switches.md` 의 은퇴한 끄기 변수 행 하나다.
- **AC8** 판 19.0.0 · 12.0.0, 두 CHANGELOG(Removed · 남은 파일 · 줄 처리), README, `dependencies.md`, `switches.md` 가 맞춰졌다.
- **AC9** 지운 테스트는 승인받은 표로 지웠고 `docs/removed-tests.md` 에 줄이 있다. qg · spec-distill · shared 스위트가 통과한다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `setup-qg.sh` 인자 해석 | `--origin` · `--answered` 가 알 수 없는 인자로 멈춘다 — rc 와 사유를 함께 본다. 양성 짝: 범위 인자는 그대로 받는다 | 잡는 것: 인자가 조용히 다시 받아지는 회귀 / 못 잡는 것: SKILL 문장의 잔재 | `test_setup_qg.sh` (있는 인자 케이스를 바꾼다) |
| qg SKILL 끝 흐름 | Final verdict 뒤 게시 → return block → 할 일 줄로 끝나고, 단계 참조가 없다. 양성 짝: 게시 · return block 문장이 있다 | 잡는 것: 단계 재도입 · 끝 흐름 문장 소실 / 못 잡는 것: 실제 실행의 끝 출력 | `test_intent_critic_wiring.sh` 를 지우고 이 확인을 `test_runtime_contract_invariance.sh` 또는 끝 흐름을 이미 무는 락으로 옮긴다(계획이 고른다) |
| 지휘자 결과 읽기 | `result.md` 기준 세 갈래(왔음 · 없음/판정 없음 · 범위 불일치)와 각 공시 문장이 `qg-review.md` 에 있다. `intent-return` 이 없다 | 잡는 것: 「막는 지적 없음」으로 조용히 넘어가는 문장 회귀 / 못 잡는 것: 지휘 실행에서의 판독 | `test_qg_review_reference.sh` · `test_qg_review_readable.sh` |
| 지휘자 자리 | 자리 표가 두 행이고 걸음 3 · 7 문서에 qg 자리가 없다 | 잡는 것: 빈 자리의 잔재 / 못 잡는 것: 흐름 전체의 정합(리뷰 몫) | `test_qg_review_reference.sh` · `test_conducting_loop.sh`(「로드맵 끝」 자리를 무는 줄을 고친다) |
| 지휘자 규모 줄 계산 | 남은 에픽 n 개일 때 `conductor_sync.py` 가 내는 규모 줄의 agent 수가 `8 × n` 이다(로드맵 끝 담당자를 더하지 않는다). 양성 짝: 규모 줄 머리(「남은 에픽 n(…)」)는 그대로다 | 잡는 것: 상수만 바뀌고 SKILL 문장과 수가 어긋나는 회귀 · 로드맵 끝 1 이 다시 더해지는 회귀 / 못 잡는 것: 실제 agent 수와 공시의 차이 | `test_conductor_sync.py`(규모 줄 케이스에 agent 수 단언을 더한다) |

- 단계 전용 테스트(`test_intent_critic.py` · `test_intent_handed.py` · `test_intent_return.py` · `test_intent_wide.py` · `test_other_teams.py` · `test_other_teams_review_records.py` · `test_intent_critic_wiring.sh` · spec-distill `test_qg_answered.py`)는 지운다. 지키던 기능이 사라져 옮길 확인이 없다 — `docs/removed-tests.md` 에 「지금 지키는 것: 없음 — 기능 제거」로 남긴다.
- 옛 글자를 무는 나머지 테스트(`test_plain_qg_templates.sh` · `test_plain_readme.sh` · `test_publish_gh_two_files.sh` · `test_range_wiring.sh` · `test_v_requirements.sh` · `tests/lib/reconstruct-skill.sh` · `test_heredoc_nonce.sh` · `test_one_pipeline_surface.sh` · `test_publish_pipeline_wiring.sh` · `test_run_test_selection.sh` · `test_slot_files.sh` · `test_review_diff.sh`(모드 파일 쓰기 케이스) · spec-distill `test_seed_edit_screen.sh` · `test_stage_words.sh` · `test_epic_conductor_skill.sh`(규모 공식 `9 × 남은 에픽 수 + 1` → `8 × 남은 에픽 수`))는 계획이 전수로 열어 고친다.
- AC7 의 부재 확인은 기존 낡은 말 락(`test_stage_words.sh` 류)에 낱말을 더하는 것으로 한다. 부재 락에는 양성 짝(같은 파일에 남아야 할 낱말)을 함께 둔다.

## Files to Modify

- quality-gates: `skills/quality-pipeline/SKILL.md` · `references/state-file-format.md` · `scripts/setup-qg.sh` · `scripts/review-diff.sh` · `README.md` · `CHANGELOG.md` · `switches.md` · `.claude-plugin/plugin.json`
- quality-gates 지움: `agents/intent-critic.md` · `skills/quality-pipeline/references/intent-critic.md` · `scripts/intent_critic.py` · `scripts/intent_answers.py` · `scripts/intent_origin.py` · `scripts/other_teams.py`
- spec-distill: `skills/epic-conductor/references/qg-review.md` · `skills/epic-conductor/SKILL.md` · `references/conducting.md` · `conducting-step-3.md` · `conducting-step-5.md` · `conducting-step-7.md` · `conducting-manual.md` · `conducting-step-1.md` · `conducting-team.md` · `README.md` · `CHANGELOG.md` · `dependencies.md` · `.claude-plugin/plugin.json`
- spec-distill 지움: `scripts/qg_answered.py`
- spec-distill 리뷰 상태(#357 이 더함): `scripts/qg_review_state.py` · `scripts/qg_review_file.py` · `scripts/qg_review_archive.py` — 의도 점검 줄 · 거른 질문 · 「잘못 골랐다」 닫힘과 표시 · 답의 기록 경로 · 관문 까닭 5 · 6 · 그 `next` 행을 걷는다. 상태 파일 꼴의 판을 올린다(옮기는 코드 없음). `conductor_ledger.py` 는 바꾸지 않는다
- spec-distill 걸음 지시서 하나 더: `references/conducting-step-6.md`(절이 `qg 리뷰` 인 쌓인 기록 줄)
- spec-distill 규모 계산: `scripts/conductor_sync.py`
- shared: `tests/fixtures/ask-sites.tsv`
- docs: `docs/removed-tests.md`
- 테스트: 위 `## 테스트할 자리` 의 목록

## Verification Plan

1. 전수 grep — AC7 의 낱말과 지운 파일 이름이 두 플러그인의 설치본에 0건인지 `git grep` 으로 본다. 양성 대조(지우기 전 같은 명령이 건수를 낸다)를 먼저 확인한다. 심볼릭 링크로 실린 `shared/` 파일도 센다.
2. 스위트 — qg · spec-distill · shared 테스트 전부(머지 전 한 번).
3. 실제 걸어 보기 한 번 — 작은 브랜치에서 `/quality-gates:quality-pipeline` 을 돌려 게시 줄 뒤 질문 창 없이 끝나고, 작업 트리 · 브랜치에 새 커밋이 없는지 본다.
4. `claude plugin validate` 두 플러그인.

## Rejected Alternatives

- **A — 묻기 · 답 기록만 걷어내기:** 굳는 원인은 없애지만 같은 의심이 매 실행 다시 보이고 리뷰어 비용이 남는다. 사용자가 B 를 골랐다.
- **지휘자 빈 자리를 남기고 코드 리뷰만:** 설계문서 diff 를 코드 리뷰하는 값이 작다(설계는 spec 리뷰가 본다). 로드맵 끝은 기록 브랜치가 없어지면 볼 diff 가 거의 없다.
- **설계 승인 앞만 걷어내기:** 로드맵 끝에 볼 범위를 새로 정해야 해서 새 설계가 는다.
- **qg 가 두 인자를 한 판 동안 받고 무시하기:** 같은 PR 에서 지휘자가 인자를 빼므로 두 플러그인을 함께 갱신하면 필요 없다. 지울 코드를 하나 더 만든다. 대가: 새 qg(19) 와 옛 지휘자(10.x)가 만나면 옛 호출 줄의 `--origin` 에서 qg 가 멈추고, 옛 담당자는 `--origin` 을 빼고 다시 부르지 않으므로 지휘자의 qg 리뷰가 매번 「셀 수 없음」으로 끝난다. 옛 spec-distill 의 최소 판(18.1.1)은 19 를 막지 않아 이것을 알리지 못한다. 그래서 두 CHANGELOG 와 두 README 에 「두 플러그인을 함께 올린다 — 새 qg 와 옛 지휘자면 지휘자 qg 리뷰가 셀 수 없음으로 끝난다」를 적는다. *(설계자 판단)*

## Metadata

- 플러그인: quality-gates (18.1.1 → 19.0.0) · spec-distill (10.4.0 → 12.0.0)
- 기준: PR #357(로드맵 「qg 의도 점검」 R9 — 머지 관문 · 리뷰 상태 파일)을 먼저 머지하고 그 위에서 구현한다
- 브랜치: `feature/qg-remove-intent-critic`
- 크기: 한 PR · 한 계획. 과제는 qg 제거 · 지휘자 축소 · 테스트 정리 · 문서 · 판으로 나뉜다.

## Handoff Context

- 이 문서만으로 계획을 쓸 수 있다. 사용자가 정한 것: B(통째로) · 지휘자 빈 자리 둘 다 걷어내기.
- 「설계자 판단」 표시 자리는 사용자가 정하지 않았다 — 리뷰에서 고칠 수 있다: 설계만 있는 에픽 · 로드맵 이름으로 청함의 안내 · 도는 로드맵의 남은 줄 처리 · 인자 호환 창 없음 · 닫힌 로드맵 확인을 대신 표지 없이 지움. (범위 불일치 때의 동작은 사용자가 정했다 — 결정 기록 B1.)
- `### Deferred to plan` 표의 참고 항목은 계획이 받는다 — 특히 끝 흐름에서 「돌려주는 꼴(return block)」을 빼는 것, AC7 의 부재 낱말과 예외(README 의 같은 끄기 변수 행), 끄기 변수 행은 상태 칸 「은퇴」를 바꾸지 않는다는 것, `conducting-step-1.md` 의 의도 점검 질문 줄을 지우는 것.
- 계획이 먼저 확인할 것: 지운 py 넷의 다른 import(한 번 더) · dispatch 앵커 수를 고정해 세는 락.
- 이 문서는 리뷰 1라운드(옛 경로 원장)의 지적을 반영한 뒤 worktree 로 옮겨 새 원장에서 다시 리뷰받는다 — 옛 원장의 결정은 아래 결정 기록 줄로 옮겼다.

## 결정 기록

- 2026-11-30 사용자: 길 B(단계 통째로 걷어내기).
- 2026-11-30 사용자: 지휘자의 설계 승인 앞 · 로드맵 끝 자리 둘 다 걷어낸다.
- 2026-11-30 사용자(리뷰 1라운드): 지휘자 호출 줄에서 `--origin` · `--answered` 만 빼고 `--suite-lock` 은 남긴다.
- 2026-11-30 사용자(계획 단계): 같은 파일을 고치는 열린 PR #357(R9)을 먼저 머지하고 그 위에서 계획 · 구현한다 — 「#357 먼저 머지 (권장)」. #357 이 더한 리뷰 상태 스크립트의 답 · 질문 · 기록 부분도 이 일이 걷는다. 머지 관문처럼 의도 점검과 무관한 부분은 남긴다.
- 2026-11-30 사용자(계획 단계): 머지 앞 리뷰의 범위가 어긋나 셀 수 없을 때 설계의 「머지 준비를 막지 않고 알리기만」 대신 #357 머지 관문을 따른다 — 「관문을 따른다 (권장)」. 근거: 관문을 남기기로 했고, 관문은 얻지 못한 리뷰를 이미 닫는다.
- docreview 계수 — spec-distill-59ec298a/2026-11-30-qg-remove-intent-critic-desig-78aa9ea8c90f64be r1: advice_new=1 · advice_repeat=2 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-30-qg-remove-intent-critic-desig-78aa9ea8c90f64be r2: advice_new=2 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-30-qg-remove-intent-critic-desig-78aa9ea8c90f64be r3: advice_new=5 · advice_repeat=0 · mc_preexisting_new=0

### Deferred to plan

| # | 항목 |
|---|---|
| fccf272b#r1.1 | 참고(ambiguity) #acceptance-criteria — 「git commit 을 부르는 qg 스크립트가 없다」는 수용 기준이 리포 사실과 어긋난다. 같은 quality-gates 플러그인의 문서 비평 스크립트가 git commit 을 부르기 때문에 글자대로는 만족할 수 없다. — 고치면: AC4 를 「quality-pipeline 실행이 저장소에 쓰지 않는다 — quality-pipeline 이 부르는 스크립트 가운데 git commit 을 부르는 것이 없다(artifact-critique 의 artifact_commit.sh 는 범위 밖)」로 좁힌다. |
| 034e43e7#r2.1 | 참고(handoff_incomplete) #qg-quality-gates-1900 — 의도 점검 전용 세션 파일 이름이 지울 목록에서 일부 빠졌습니다. review-diff.sh 의 QG_NAMES 에서 other-teams.md 만 빼고, intent-slot 칸 사본 갈래와 모드 파일 갈래는 남습니다. |
| 31ef411a#r2.1 | 참고(handoff_incomplete) #shared — 지휘자 qg-review.md 의 dispatch 처분 줄 공시 글자에 「의도 점검 결과와 질문」 · 「거른 질문 목록」 이 들어 있는데, 고칠 자리로 적혀 있지 않습니다. shared 절은 intent-critic.md 의 두 자리만 말합니다. |
- D3.1 · r3 · adopt · 8e81e781#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: Constraints (modified)
- D3.2 · r3 · adopt · 93a5c0ad#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: Acceptance Criteria (modified)
- D3.3 · r3 · adopt · 96a7ec6e#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: 지휘자 (spec-distill 11.0.0) (modified)
- D3.4 · r3 · adopt · c934ff7b#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: 상류 · 하류 연계 (modified)
- D3.5 · r3 · adopt · e09185f8#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: Goals (modified)
- D3.6 · r3 · adopt · e3ff3375#r3.1 · "현재 변경 유지 (권장)" — finding 없이 바뀜: Handoff Context (modified)
- B1 · 결정 · 2026-11-30 · 재결정 — 범위 불일치 때의 두 갈래(설계자 판단)를 하나로: 담당자 보고가 있어도 리뷰 전체를 셀 수 없음으로 (근거: 보고의 지적도 같은 세션 폴더에서 나온다 — 리뷰 3라운드 참고 지적) — 「셈 수 없음으로 통일 (권장)」

| # | 항목 |
|---|---|
| 87505d1b#r3.1 | 참고(data_flow) #qg-quality-gates-1900 — qg 실행 끝에 남기기로 한 돌려주는 꼴(return block)은 이번에 지우는 의도 점검 스크립트만 만들던 것이라, 지운 뒤에는 만드는 곳이 없습니다. — 고치면: 끝 흐름을 「게시 줄(또는 게시 건너뜀 공시) → 완료 보고 → 할 일 줄」로 고치고 return block 을 뺍니다. 테스트할 자리의 「qg SKILL 끝 흐름」 행에서도 return block 을 끝 흐름과 양성 짝에서 빼고, 대신 return block 문장이 없다는 확인을 둡니다. |
| 5eb1ed01#r3.1 | 참고(tradeoffs) #지휘자-spec-distill-1100 — 결과 파일의 범위가 보낸 범위와 다를 때, 담당자 보고가 있으면 그 보고의 지적을 그대로 쓰기로 했습니다. 그런데 그 보고의 지적도 같은 qg 세션 폴더의 파일에서 오므로, 다른 실행의 결과를 믿고 머지 앞을 넘길 수 있습니다. — 고치면: 범위가 다르거나 `## 범위` 가 없으면 담당자 보고가 있든 없든 지적을 싣지 않습니다. 결과 줄 전체를 「셀 수 없음 — 결과가 보낸 범위의 것이 아니다(<start 앞 8자>..<end 앞 8자>)」로 쓰고, 그 뒤는 지금의 「보내지 못했거나 셀 수 없이 끝난 리뷰」를 따릅니다. 머지 앞이면 머지 명령 줄 앞에 이 사실을 보입니다. 두 갈래가 하나로 줄고, 수용 기준의 범위 불일치 문장도 이에 맞춰 하나로 줄입니다. |
| 0b618227#r3.1 | 참고(testing) #acceptance-criteria — 남으면 안 되는 낱말을 정한 수용 기준이 실제와 맞지 않습니다. README 의 끄기 변수 표는 switches.md 와 바이트로 같아야 해서 「의도 점검」 행이 README 에도 남는데, 예외 목록에 README 가 없습니다. 또 지우는 기능의 영어 이름(intent-critic · other-teams · 두 인자 · 설정 넷)이 부재 확인 목록에 없습니다. — 고치면: 예외를 「CHANGELOG 와, switches.md 의 은퇴한 끄기 변수 행 · README 「끄는 길」 표의 같은 행(두 표는 바이트로 같다)」으로 넓힙니다. 부재 낱말에는 `intent-critic` · `intent_critic` · `other-teams` · `other_teams` · 설정 네 이름(`DEVBREW_QUALITY_GATES_INTENT_ANSWERS_DIR` · `…_INTENT_CRITIC_MAX_BYTES` · `…_OTHER_TEAMS_MAX_BYTES` · `…_INTENT_DOC_MARKERS`)을 더합니다. `--origin` · `--answered` 는 quality-gates 와 qg-review.md 에서만 부재를 봅니다. |
| 00f4602b#r3.1 | 참고(ambiguity) #constraints — 은퇴한 끄기 변수 행을 「단계 제거(19.0.0)」로 고친다는 문장이 어느 칸을 고치는지 말하지 않습니다. 상태 칸을 고치면 끄기 변수 표 대조 테스트가 깨지고, README 표도 같은 바이트로 함께 바뀌어야 합니다. |
| 03f3f858#r3.1 | 참고(handoff_incomplete) #지휘자-spec-distill-1100 — 걸음 1 지시서(conducting-step-1.md)가 고칠 파일 목록에는 있는데, 무엇을 고칠지는 설계 본문에 없습니다. 그 파일에는 기다리는 질문 가운데 의도 점검 질문을 지울 절(질문 블록)로 보내는 줄이 있습니다. |
