---
name: front-stage-cleanup
type: design
created_at: 2026-12-24
source_intent: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E6.md
roadmap: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 앞단과 문서 리뷰 skill 정비 · Design

> 의도 맞추기부터 설계문서 리뷰까지의 글과 스크립트를 지금 동작에 맞추고, 옛 seed 파일로 시작하는 길을 끊는다. 버그와 옛 seed 를 한 PR 로, 나머지 글과 테스트를 다음 PR 로 고친다.

## 의도

- 정비 로드맵의 여섯째 에픽이다. 조사가 찾은 것마다 고치거나, 지우거나, 이유를 적고 닫는다(S30).
- 모델과 사용자에게 틀린 정보를 주는 것부터 고친다(D9). 이 영역에서 그런 것은 이렇다.
  - skill 이 적으라는 대로 적으면 brief 검사가 실패한다.
  - 머지됐을 수 있는데 「머지하지 않았다」 고 하고, 셀 수 없는데 「이웃 에픽 없음」 이라고 한다.
  - 의도 맞추기 기록이 있는데 로드맵 잡기가 「원자료: 없음」 이라고 한다.
  - 옛 기록의 코드 블록에 심은 줄이 사용자의 결정으로 읽힐 수 있다.
- 의도 맞추기는 이제 seed 를 만들지 않는데, 옛 seed 로 컨텍스트 쌓기를 시작하는 길과 그 테스트 2,000여 줄이 남아 있다. 사용자가 지금 끊기로 했다(S17).
- 2026-12-24 에 발견을 코드와 다시 대조했고, 그 뒤 머지된 PR 이 고친 자리를 2026-12-26 에 다시 봤다. 여섯 건은 그사이 다른 PR 이 고쳐 닫았다. 대조하며 셋(새-1 · 새-2 · 새-3)을 더하고 E2 가 넘긴 하나(55-RC11)를 받아 모두 279건이다.
- 이 문서의 줄 번호는 `main` 의 `ca0f1c943` 것이다.

## 목표

- 발견 처분표의 모든 행이 고침 · 지움 · 닫음 · 넘김 가운데 하나로 끝난다. 표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/front-stage-result.md` 에 있다.
- 적힌 대로 하면 실패하는 글이 이 영역에 남지 않는다.
- 옛 seed 를 넣으면(경로로 주든 붙여 넣든) 새 요청으로 읽지 않고 이유를 말하고 멈춘다. 끝난 옛 brief 는 지금처럼 읽힌다.

## 하지 않는 것

- 끝난 옛 brief 를 읽는 옛 이름과 기록 템플릿은 지우지 않는다.
- 옛 seed 로 이미 시작한 상태 파일을 이어 가는 길은 끊지 않는다.
- 끄기 변수를 묻는 질문은 고치지 않는다. 정비 E9 의 몫이다.
- `SKILL.md` 를 나누거나 되풀이되는 설명을 합치지 않는다. skill 크기 줄이기 E3 · E4 의 몫이다.
- 다시 낡지 않게 막는 새 검사 · 훅 · 설정은 만들지 않는다(D8). 번호가 다시 들어오는지 보는 테스트도 만들지 않는다.
- 끝난 설계 · 계획 문서는 고치지 않는다.
- `reviewing-brief/SKILL.md` 의 `PR` 변수는 고치지 않는다. 쓰는 곳이 없다는 보고가 틀렸고, 플러그인 루트로 여러 번 쓰인다.
- 지워진 관측 스크립트의 꼴을 적어 둔 `shared/tests/codex_observation.sh` 는 고치지 않는다. 머리에 「표에 있는 스크립트는 지워졌고 부르는 곳은 없다」 고 이미 적혀 있어 틀린 정보가 없다.
- 진행 중인 다른 일의 상태를 옮기는 길(`migrate-legacy` 와 그 `--seed` · `state-migration.md`)은 건드리지 않는다.

## 피할 것

- 옛 seed 갈래만 떼어, seed 파일이 새 요청으로 읽히는 것(RC81).
- seed 테스트와 함께 유일한 확인을 잃는 것(K12). 옮긴 뒤 지운다.
- 원칙 번호를 빼다가 보호 문장의 범위가 줄거나, 글만 고치고 테스트를 두어 무더기로 실패하는 것(K10).
- 표에 적힌 고치는 법을 그대로 따르다 앞선 결정과 부딪히는 것(K7).

## 방법

| 방법 | 얻는 것 | 내주는 것 |
|---|---|---|
| PR 셋 — 버그 · 옛 seed · 글과 테스트 | 버그가 먼저 머지된다. PR 마다 읽을 것이 가장 적다 | 전체 테스트와 품질 게이트를 세 번 돈다. 지금 전체 테스트는 한 번에 몇 시간이고, 그동안 다른 로드맵의 PR 도 차례를 기다린다. 머지마다 새 `main` 과 합쳐 다시 확인할 일도 는다 |
| **PR 둘 — 버그와 옛 seed · 글과 테스트** (고름) | 몇 시간짜리 확인이 한 번 준다. 둘째 PR 이 고칠 글이 첫째에서 이미 줄어 있다 | 버그 고침이 큰 삭제와 한 PR 에 있다. 커밋을 나눠 읽게 한다(아래). 버그 고침도 옛 seed 걷기와 함께 머지된다 |
| PR 하나 | 한 번만 돈다 | 처분표 202행이 한 PR 에 들어가 리뷰하기 어렵다. 삭제와 글 고침이 섞인다 |

사용자가 2026-12-25 에 둘째를 골랐다(「둘 — 버그와 옛 seed, 글과 테스트 (Recommended)」).

첫 PR 의 커밋 차례는 이렇다: 버그 고침(뿌리마다 하나, 그 테스트와 함께) → 남길 확인 옮기기 → 옛 seed 를 거절로 바꾸기 → 부르는 곳이 없어진 코드 · 글 · 테스트 지우기. 앞의 셋은 코드로 읽고, 마지막은 삭제 표와 견주면 된다. 열린 PR 때문에 뒤로 미루는 파일은 아래 「차례와 기다림」 의 과제 차례를 따른다.

## 설계

「지금」 과 「고친 뒤」 는 피해가 큰 것과 여러 자리에 걸친 것만 적었다. 나머지는 처분표에 행마다 있다.

### PR 1 의 버그 — 적힌 대로 하면 실패하는 글까지

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| `context-build/SKILL.md` 의 일찍 끝내기 근거 글 | `사용자-승인 박제(@사용자 종료 요청)` 라고 적으라 한다. 검사는 원문 번호를 요구한다 | `사용자-승인 박제(@S<n>)`. 그 번호는 끝내자고 한 사용자 발화다 |
| 같은 파일의 조사 agent 를 띄우지 못한 때 | 끝낼 때 audit 에 적으라고만 한다. 그때까지 적어 둘 곳이 없다 | 상태 파일이 있으면 그 순간 `## audit §2 대기 줄` 에 적고 마무리가 옮긴다. 맨 글로 시작해(`NEW`) 아직 상태 파일이 없으면 첫 라운드 기록과 함께 대화에 두었다가 파일을 만들 때 그 절에 옮긴다. `finishing.md` 128–137행이 같은 줄을 스스로 만들므로, 대기 줄이 있으면 그것을 쓰고 새로 만들지 않는다고 고친다 |
| 같은 파일의 비밀값 가리기 | 다른 꼴이면 마지막에 사용자가 판정한다고 한다 | brief 리뷰에 들어갈 때 막힌다고 한다 |
| audit · brief 템플릿의 예시 이름 | 새 꼴 `-context` 로 고정 | `<줄기>` 자리표 |
| `reviewing-brief/SKILL.md` 의 첫 칸 복구 표 | 기록과 다를 때의 길이 없다 | `record_source.py place` 를 더한다 |
| `roadmap_draft_entry.py` 와 로드맵 잡기의 글 | 새 기록으로 시작한 일도 「원자료: 없음」 이라 한다 | `NO-FRAMING` 이면 상태 파일의 `intent_record:` 를 읽어 그 경로를 원자료로 보인다. 커밋되지 않았으면 멈춘다. 그 칸이 가리키는 기록이 없음 · 링크 · 작업 트리 밖 · 종류 다름이면 네 경우 모두 사유를 말하고 멈춘다. 읽을 절(`SKILL.md` 77행)은 새 기록에 없는 이름이라 기록용 문장을 따로 적는다. 손 커밋 목록(171행)과 PR 본문(`pr-merge.md` 56–78행)도 기록을 안다 |
| 로드맵 잡기의 STOP 행과 되돌아가는 길 | 폴더가 링크여도 결과물을 고치는 두 길을 권한다 | 사유가 「링크를 거친다」 면 폴더 배치 문제라고 보이고 멈춘다 |
| `pr-merge.md` 의 머지 블록(199 · 208행) | PR 을 다시 읽지 못해도 「머지하지 않았다」 · 「아직 머지되지 않았다」 | 두 갈래 모두 읽은 값이 비면 「머지됐는지 확인하지 못했다」 |
| `spec_review_bundle.py` 의 이웃 에픽 | 형식이 깨진 로드맵에서 「이웃 에픽 없음」 | 「셀 수 없음: <사유>」. 두 형식 모두 |
| `interview_state.py` 의 작업 트리 확인(기록으로 시작할 때) | git 이 실패하면 「다른 작업 트리에 있다」 | 저장소가 아니라는 답이면 지금처럼 git 이 아닌 폴더의 길로 간다. 그 밖의 실패(거부 · 시간 초과 · git 을 부르지 못함)면 「작업 트리를 확인하지 못했다」 와 git 의 말로 `REJECT` 한다 |
| `roadmap_draft_entry.py` 185–189행 | git 이 어떤 이유로 실패하든 「git 저장소가 아니다」 라고 하고 멈춘다 | 저장소가 아니라는 답일 때만 지금 글자. 그 밖에는 「작업 트리를 확인하지 못했다」 와 git 의 말. 둘 다 지금처럼 멈춘다 |
| `state_path.py` 358–360행(새 상태 파일의 경로) | 같은 단정을 하고 지금 폴더 기준의 경로를 낸다 | 글자만 같은 기준으로 가른다. 경로와 종료 코드는 그대로다 |
| `state_path.py` 391–412행 `payload_root`(brief 리뷰가 부른다) | git 이 어떤 이유로 실패하든 위 폴더에 `.git` 이 보이면 「링크를 거친다」 고 한다 | 저장소가 아니라는 답일 때만 지금 글자. 그 밖에는 「작업 트리를 확인하지 못했다」 와 git 의 말. 멈추는 것과 종료 코드는 그대로다 |
| `roadmap_write.py` 85–92행 `git_top`(`team_write.py` · `single_roadmap.py` 도 부른다) | git 의 말을 버리고 늘 「git 작업 트리 밖이다」 라고 한다 | 같은 기준으로 가른다. 멈추는 것과 종료 코드는 그대로다 |
| 글 속 명령 블록의 `rev-parse` 여덟 자리 — `intent-sync/SKILL.md` 323 · `finishing.md` 628 · `worktree-entry.md` 27 · `roadmap-draft/SKILL.md` 184 · `pr-merge.md` 29 · 146 · 225 · `spec-review/SKILL.md` 900 | git 이 거부한 이유를 숨기고 늘 「git 저장소가 아니다」 라고 단정한다 | git 이 저장소가 아니라고 답한 때(`LC_ALL=C` 로 부른 오류에 `not a git repository (or any `가 있을 때)만 지금 글자를 낸다. 그 밖의 실패는 같은 자리에서 「작업 트리를 확인하지 못했다」 와 git 의 말을 낸다. 다음 걸음을 정하는 글(`finishing.md` 578 · 587 · 619, `intent-sync/SKILL.md` 305)과 테스트 다섯은 「git 저장소가 아니다」 글자를 읽으므로 고치지 않는다 — 새 줄은 그 글의 「그 밖의 결과」 에 들어 다음 단계를 부르지 않는다. 지금도 커밋하지 못한 까닭과 상관없이 이어 가는 자리 둘은 그대로 이어 가고 사유만 바르게 적는다: `worktree-entry.md` 의 물음 건너뛰기, 의도 맞추기가 컨텍스트 쌓기를 부르는 것 |
| `interview_state.py` 의 이어 갈 후보 | 다른 일의 파일도 「후보에서 뺐다」 고 알린다 | 이름 확인과 짝 파일의 링크 확인을 「이 기록의 상태 파일인가」 뒤로 옮긴다. 상태 파일 자신의 링크 확인은 맨 앞에 그대로 둔다 |
| `roadmap_render.py` 의 묶음 위험 칸 | 같은 위험이 두 번, 들여쓰기가 바뀐다 | 한 번, 원문 그대로 |
| `raw_source.py` 의 `decision_lines`(새-3) | 진짜 `## 6. 리뷰 결정` 절이 없는 옛 기록이면, 원문의 코드 블록에 심은 `## 6` 아래 줄을 사용자의 결정으로 읽는다 | 고른 제목 줄이 닫힌 코드 블록 안이면 읽지 않고 `SectionsUnreadable` 로 사유를 낸다. 구간은 `section6.fence_spans_in` 이 잰다. 그 함수는 끝 줄바꿈이 없는 글에서 닫힌 블록과 닫히지 않은 블록의 끝을 같게 내므로, `user_words_model.py` 348–352행처럼 글 끝에 줄바꿈을 붙인 뒤 잰다. 그 예외는 부르는 쪽(`build_brief_bundle.py` · `check_verbatim_coverage.py` · `raw_source.py`)이 이미 한 줄 사유로 바꾼다 |
| `raw_source.py` · `roadmap_write.py` 의 실패 글 | 파이썬 오류 전체 · 하지 않은 일을 대는 글 | 한 줄 사유 · 대상을 틀리게 대지 않는 글 |
| 설계문서 리뷰의 진입 검사 | 알림 스크립트가 깨지면 리뷰가 멈춘다. 은퇴한 이름의 자리가 둘이다 | 이름 일곱을 `switches.md` 에 「은퇴」 행으로 옮긴다. `review_entry.py` 와 `## 진입 검사` 블록을 지운다. 알림은 사전 검사 줄이 낸다. 함께 고칠 곳은 아래 표에 있다 |

**git 의 실패를 가르는 기준은 하나다.** `LC_ALL=C` 로 부른 git 의 오류에 `not a git repository (or any `가 있으면 「저장소가 아니다」, 그 밖은 「확인하지 못했다」 다. 괄호까지 본다 — 연결이 깨진 워크트리에서도 git 은 `not a git repository: <경로>` 라고 하고, `shared/codex/codex_review.py` 272–273행이 같은 까닭으로 이렇게 가른다. 지금 `state_path.worktree_root` 는 두 경우를 모두 `False` 로 돌려주고 git 의 말을 버린다. 그 함수의 반환값은 부르는 곳이 많으므로 그대로 두고, 같은 파일에 실패의 종류와 git 의 말까지 주는 함수를 두어 `worktree_root` 와 위 표의 스크립트 다섯 자리가 함께 쓴다. 명령 블록 여덟 자리는 셸이라 같은 기준을 블록 안에 적는다. `worktree-entry.md` 21행의 보일 사유에 「작업 트리를 확인하지 못했다」 를 더한다 — 지금 글은 다른 사유 하나만 보이라고 해서 새 줄이 숨는다.

**처분표와 이 절이 다르면 이 절을 따른다.** 처분표에는 자리와 처분이, 여기에는 고치는 법이 있다.

**새-3 에서 닫히지 않은 코드 블록은 거절하지 않는다.** 로드맵 잡기와 이어 가기의 글에 더하는 문장(「상류 · 하류 연계」)도 같은 기준이다 — 닫힌 코드 블록 안에 든 제목만 읽지 않는다고 적는다. 붙여 넣은 로그의 코드 블록이 닫히지 않으면 정직한 기록의 진짜 `## 6` 도 코드 블록 안으로 잡히고, 그런 기록을 읽는 것이 앞선 결정이다(처분표의 「앞선 결정」). `## 6` 은 마지막 절이라 정직한 기록에서는 닫힌 블록 안에 들지 않는다.

진입 검사를 옮기면 표를 읽는 다른 진입 skill 에서도 같은 알림이 나온다. 사용자가 2026-12-25 에 이 길을 골랐다(「이름을 표로 옮기고 지운다 (Recommended)」).

**진입 검사를 옮길 때 함께 고칠 곳** — 사본에서 표를 옮기고 스크립트와 블록까지 지운 뒤 실패한 테스트로 확인했다(표만 옮긴 결과는 처분표의 재현 표 R22).

| 자리 | 고칠 것 |
|---|---|
| `test_review_hook_removed.py` 22–30 · 127–130행 | 이름을 적어도 되는 예외. 지운 두 파일을 빼고 `switches.md` 와 README 의 끄기 변수 표 구간을 더한다. README 의 「은퇴한 스위치」 절은 이름이 없어지므로 예외에서 뺀다 |
| 같은 파일 332 · 412 · 459 · 485 · 503행 | 지운 파일과 블록이 있어야 한다는 단언. 이 파일은 E5 의 둘째 PR 도 한 줄을 고친다 |
| `shared/tests/test_switch_tables.sh` 101행부터의 기대 표 · 369 · 372 · 382행 | 새 행 넷을 더하고, 은퇴한 행의 수(지금 17, #567 이 머지되면 18)와 이름의 하한(19)을 그때의 값에 맞춰 올리고, 변수 이름이 나오는 파일을 셋에서 둘로 고친다 |
| `test_review_handoff_order.sh` 224–227행 · `test_reviewing_spec_entry_fence.sh` 2 · 33 · 126–219 · 309행 | 진입 블록을 뽑아 돌리는 케이스와, 지운 스크립트를 드는 guards 줄 · 훑은 목록 · 설치본 복사. 뒤의 파일은 진입 블록을 먼저 뽑으므로, 그것을 걷지 않으면 남기는 케이스도 돌지 않는다 |
| `skills/spec-review/SKILL.md` 21 · 45 · 777행 · `references/proceed-gate.md` 107행 | 진입 검사가 실패한 때를 말하는 글 |
| README 155행, 끄기 변수 표(401–416행), 「설계문서 리뷰를 끄는 법」(426행), 「은퇴한 스위치」 절(446–454행) | 표에 새 행 넷을 넣고 절은 「은퇴한 이름은 위 표에 있다」 한 줄로 줄인다. `GC_VERBOSE` 줄(454행)은 끄는 스위치가 아니고 읽는 곳도 없어 함께 뺀다. 이력은 `CHANGELOG.md` 에 있다 |

README 표 구간의 예외가 있어야 하는 까닭: `test_switch_tables.sh` 가 README 의 표를 `switches.md` 와 글자까지 같게 요구한다. 예외를 `switches.md` 하나만 두면 README 의 표에서 막힌다. 예외의 수는 늘지 않는다 — 절의 예외가 표 구간으로 옮겨 갈 뿐이다.

**테스트 삭제 표 — 버그** (사용자가 2026-12-25 에 삭제 표 셋을 한 번에 승인했다: 「표 셋을 한 번에 승인 (Recommended)」)

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_review_entry.py`(158줄) 파일째 | 확인을 옮기고 지움(줄 2) | 은퇴한 이름 일곱이 알려지고 리뷰를 끄지 않는 것. 대신할 길이 은퇴한 이름을 권하지 않고, 리뷰를 끄던 이름에는 새 길을 대고, 대상이 사라진 이름에는 대안을 대지 않는 것(112–154행) | 열어 봤다 — `test_switch_tables.sh` 의 기대 표(101행부터)가 행마다 이름 · 상태를 잰다. 사본에서 행 넷을 더하니 `entry_preflight.py` 가 이름 일곱을 모두 알리고, 값이 `0` 이거나 이름의 일부만 같으면 알리지 않았다(처분표 R22). 「대신할 길」 칸의 내용은 그 테스트가 재지 않으므로 112–154행의 확인을 그 파일로 옮긴다 | **예** — 끄는 스위치 갈래다. 이름 일곱을 그 테스트의 기대 표에 더한 뒤 지운다 |
| `test_reviewing_spec_entry_fence.sh` 의 진입 펜스 케이스(126–219행과 설치본 케이스 342행의 진입 부분) | 지움(줄 1) | 스크립트가 깨지면 리뷰를 멈추는 것 | 상대 없음. 펜스가 사라진다. 상태 폴더 · 미커밋 · 후보 펜스 케이스는 둔다 | **예, 같은 파일에** — 경로와 루트를 재는 케이스는 둔다 |

### PR 1 의 옛 seed — 시작하는 길 끊기

2026-12-08 설계(`2026-12-08-intent-sync-rethink-design.md`)의 AC12 「옛 seed 진입은 지금과 같게 돈다」 를 이 절이 대신한다. 2026-10-15 설계의 AC2 가운데 「빼면 표에 남긴다」 도 그 표가 없어졌으므로 뺀다.

**거절**

`interview_state.py` 의 `cmd_entry` 에서 seed 갈래를 거절로 바꾼다. 갈래를 지우지 않는다.

```text
context-state: REJECT <경로> (옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. 이미 시작한 일이면 그 상태 파일의 경로로 부른다)
```

- 종료 코드는 2 다. 지금 갈래가 알아보는 `intent-seed` · `interview-seed` 를 모두 거절한다. 그 seed 로 시작한 끝나지 않은 상태 파일이 있어도 seed 경로로 부르면 거절한다. 그때는 지금 있는 후보 찾기(`resume_candidates`)가 찾은 상태 파일을 `REJECT` 줄 앞에 `candidate: <경로>` 로 한 줄씩 낸다 — 기록으로 부른 `ASK` 와 같은 꼴이다. 고르라고 묻지 않고, 사유의 끝 문장이 그 경로로 부르는 길을 알린다. 후보가 없으면 `REJECT` 줄만 낸다.
- 판결 표(`state-file.md`)에서 `NEW-SEED` 를 지운다. `REJECT` 를 받으면 지금처럼 그 줄을 보이고 멈추되, 앞에 `candidate:` 줄이 있으면 함께 보인다(`context-build/SKILL.md` 3.6 의 문장을 그렇게 고친다).
- 후보를 찾을 상대 경로는 `tree_rel` 로 얻는다. seed 가 링크이거나 작업 트리 밖이면 후보를 찾지 않고 `REJECT` 줄만 낸다. seed 가 지금과 다른 작업 트리에 있을 때도(`foreign_tree_reason`) 후보를 내지 않고, 사유에 그 작업 트리에서 상태 파일 경로로 부르라고 적는다 — 다른 트리의 후보는 지금 트리에서 거절된다. `seed_value` 는 상태 파일에 적는 값이라 「seed 를 없음으로 적는다」 는 줄을 함께 내는데, 거절에서는 아무것도 적지 않는다.
- **붙여 넣은 옛 seed 도 시작하지 않는다.** 경로가 없어 스크립트는 `NEW` 를 낸다. 판결 표(`state-file.md`)의 `NEW` 행에 「풀린 입력의 머리가 `type: intent-seed` 나 `interview-seed` 면 같은 거절 글을 보이고 멈춘다」 를 먼저 할 일로 적는다. 첫 라운드 · 워크트리 물음 · 상태 파일보다 앞이다. 같은 말을 하던 79행과 78행은 지운다.
- **옛 상태가 있는 세션** — `LEGACY` 판결이 먼저 나오는 지금 차례를 둔다. 그 세션에서는 seed 를 넣어도 옛 진행 기록을 옮기는 길로 간다.
- `context-build/SKILL.md` 의 3(trivia) · 3.5(조언) 단계는 seed 머리를 보면 질문 없이 3.6 으로 가는 조건을 남긴다. 지우면 거절할 입력에 질문을 먼저 한다.
- 짝 상태 파일로 이어 가는 길(`@<상태 파일>`)은 바뀌지 않는다. 사용자가 2026-12-25 에 정했다(「이어 가는 길은 남긴다 (Recommended)」).

**걷는 것과 남기는 것**

| 자리 | 걷는 것 | 남기는 것 |
|---|---|---|
| `seed_body.py` · `seed_provenance.py` | 파일째(614줄) | `parse_reading_line` 과 그 상수 셋(`READING_HEAD` · `VERDICT_SEPS` · `SAID_HEAD`). 사용자의 말을 읽는 `user_words_model.py` 가 쓴다. 파일을 지우기 전에 `seed_review_log.py` 로 옮기고 `user_words_model.py` 22 · 25 · 385행을 고친다 |
| `seed-input.md`(53줄) | 문장마다 출처를 가르는 규칙과 그 명령, 붙여 넣은 seed | 이어 갈 때의 규칙 10줄 — `S1` 은 원자료다 · 「다시 검증할 것」 문단의 쓰임 · seed 문장은 모두 미확인이다 · seed 를 뒤집는 법 |
| `raw_source.py` | `locate_from_seed` · `--seed` · 명령 `first-cell` · `review-block` | 상태 파일과 brief 에서 찾는 길 · 명령 `place` · 같은 이름의 함수 |
| `seed_review_log.py` | 명령 다섯과 도우미(266–466행). 그러면 쓰는 곳이 없어지는 `require_unambiguous` · `decision_line_problems` · `_template_guidance` · `AuditAmbiguous` · `AuditUnknownLine` · `separator_message` · `fold_for_match` · `HOST_KINDS` · `TEMPLATE_PATH` · `EMPTY_SECTION` | 정규식 셋(`ENGINE` · `HOST` · `COUNT`. `COUNT` 는 `shared/tests/fixtures/docreview/ac15_ident.py` 가 쓴다) · `AUDIT_HEADINGS` · `LINE_BREAK_CHARS` · `read_audit_text` · `separator_lines` · `heading_lines` · `section_body` · `duplicate_headings` · `heading_structure` · `one_line` 과 그것이 쓰는 `to_newlines`(`user_words.py` 와 `user_words_model.py` 가 쓴다). 파일 설명과, 지우는 `require_unambiguous` 를 드는 `raw_source.py` 244행의 설명을 다시 쓴다 |
| `interview_state.py` | `seed-audit-for-session` 과 그 인자 | `migrate-legacy --seed` 와 `seed_value` · `seed_rel` · `tree_rel` · 거절할 때 이어 갈 후보를 찾는 부름(`tree_rel` 로) |
| `brief_review_state.py` | `--ledger-key` · `framing_degradations` · `suppression` · `direction_reviewer` | brief 리뷰의 원장 |
| `shared/settings/legacy_names.py` | `seed_audit_topic` · `head_keys`. `head_keys` 를 쓰는 `test_roadmap_ontology.py` 65행에는 두 이름을 직접 적는다 | 나머지 이름 대응 |
| `interview-seed-audit-template.md` | 작성 지시와 안내 괄호 글자 | 제목 순서와 꼴, `user_words_model.py` 가 읽는 줄 꼴(`### 받은 글 — ` · `### 라운드 ` · `- 물은 것:` · `- 내가 읽은 것:`). 머리에 「옛 기록을 읽을 때만 보는 틀」 |
| `context-build/SKILL.md` | 설명과 인자 안내의 옛 seed(4 · 13행), 「seed 원문 대조」 줄(58–62행), 3.6 의 `NEW-SEED`(93행) | 3 · 3.5 단계의 조건 · 「풀린 입력」 의 풀이(112행) · 조사 agent 에 보내는 seed 쪽 설명(452 · 493 · 507–511행) · `seed-input.md` 를 가리키는 절(615–624행) |
| `state-file.md` | `NEW-SEED` 를 말하는 글(16 · 32 · 37–38행), seed 로 부른 `ASK`(57–63행의 seed 쪽 말), 72행의 마지막 문장(`SEED_ABS` 설명), 「원자료 — 판결 뒤」 표의 76 · 78 · 79행과 77행의 `SEED_ABS` 문장, 블록의 `SEED_ABS` 절반(83 · 87–92행)과 102행 | 기록으로 부른 `ASK` · 이어 갈 때(`RESUME`) 원자료를 찾는 행 · 블록 · 판결 줄 풀이 · 머리의 `seed:` 칸(새로 만들 때는 늘 `없음`) |
| `finishing.md` | 붙여 넣은 seed(281–282 · 286–287행) | 첫 칸에 원자료를 싣는 갈래(73 · 84–86 · 96행. `test_handover_repairs.sh` 72 · 81행이 잰다), 옛 기록과 seed 를 함께 커밋하는 갈래 |
| `worktree-entry.md` | `SEED_ABS` 와 거절 기록을 읽는 갈래(18 · 26 · 34–40 · 45행), 「언제」 표의 `NEW-SEED`(9행), seed 복사(88–89행), 90행의 마지막 문장(「seed 경로로 다시 부르면 …」) | 물음과 판정 · 상태 파일 경로로 이어 가는 안내 |
| `compression.md` · README | seed 를 만드는 절과 표 이야기 · seed 전용 문장. README 는 45행의 옛 seed 안내, 78행의 `seed_body.py`, 171행의 `locate --seed` · `first-cell` · `review-block` 설명 | — |
| `coverage-mapper.md` · `fresh-evidence.md` | — | 칸 이름 `seed` · `reverify` 와 그 설명 한 줄씩 |

이 표의 스크립트 쪽을 사본에서 그대로 걷어 봤다. `parse_reading_line` 을 옮기면 남는 모듈이 모두 import 된다. 아래 삭제 표에서 파일째 지우는 것 밖의 테스트 21개를 돌려 보니, 실패한 것은 `head_keys` · `seed_audit_topic` 을 부르는 `test_legacy_names.py` 와 `test_roadmap_ontology.py` 둘뿐이고 둘 다 이 절의 표에 있다. 스크립트만 걷고 돌린 것이라 글을 재는 테스트는 구현할 때 본다. `seed_review_log.py` 에서 쓰지 않게 되는 import(`argparse` · `json` · `unicodedata`)와 `interview_state.py` 의 `INTENT_SEED_AUDIT` 도 함께 지운다.

`check_verbatim_coverage.first_cell` 은 옛 brief 의 첫 칸과 새 기록의 첫 칸을 한 함수에서 견준다. 통째로 지우지 않는다. `shared/` 의 두 파일(`legacy_names.py` · `brief_body.py`)이 바뀌므로 두 플러그인의 판이 오른다.

**의도 맞추기의 워크트리 절**

- 없는 절과 파일(`## 확산` · `## 상태` · audit · seed)로 된 글을 지금 걸음 이름으로 고쳐 쓰고, 앞의 대응 목록을 지운다.
- 물음 · 선택지 · 순서는 바꾸지 않는다. 명령은 아래의 기본 브랜치 찾기만 바꾼다. 사전 검사 표지 앞 구간(5,000토큰 안)을 늘리지 않는다.
- 두 펜스의 기본 브랜치 찾기를 `repo_defaults.py default-branch` 로 맞춘다. 지금 명령은 원격 참조 전체(`refs/remotes/origin/main`)를, 새 명령은 짧은 이름(`main`)을 준다. 커밋 수는 지금처럼 원격 참조(`refs/remotes/origin/<이름>`)와 견준다 — 짧은 이름을 그대로 쓰면 로컬 브랜치와 견주게 된다. 로컬 `main` 이 원격보다 앞선 케이스에서 원격 기준의 수가 나오는 것과, 이름을 얻지 못하면 「확인 못함」 이 나오는 것을 두 펜스의 테스트에서 잰다. #480 · #488 의 남은 문장을 함께 고친다.

**옮겨 남길 확인** — 지우기 전에 옮기고, 옮긴 자리마다 일부러 깨뜨려(삭제 · 추가 · 반전 · 꼴 바꾸기) 실패하는지와 정상 입력이 통과하는지를 본다.

| 지금 자리 | 확인하는 것 | 옮기는 자리 |
|---|---|---|
| `test_raw_source.py` `SeedMode.test_audit_unreadable` | 깨진 기록은 「없음」 이 아니라 「읽지 못함」 | 같은 파일 InterviewMode |
| `SeedMode.test_audit_type_empty_value` | 빈 `type:` 은 「없음」 | 같은 곳 |
| `SeedMode.test_odd_name` | 이름 꼴이 다른 기록도 찾는다 | 같은 곳 |
| `SeedMode.test_audit_type` 의 뒷부분 | 머리말이 없는 기록 | 같은 곳 |
| `SeedMode.test_not_md` | 이름이 `.md` 로 끝나지 않을 때의 사유 | 같은 곳 |
| `test_interview_state.py` 157–169 · 209–233행 · `test_resume_candidate_names.sh` · `test_state_storage_e2e.sh` 7절 | 이어 갈 후보에서 링크와 이상한 이름을 거른다(보안) | 같은 파일, 시작을 `intent-record` 로 |
| `test_interview_state.py` 270–286 · 830–851행 | 옛 폴더와 이름 두 꼴의 후보를 찾고, 같은 후보를 두 번 내지 않는다 | 같은 파일, 시작을 `intent-record` 로 |
| `test_seed_trust_boundary.sh` 178–194행 | `parse_reading_line` 이 판정을 흉내 낸 글자에 속지 않고, 꼴이 어긋난 줄을 받지 않는다(믿지 않는 입력) | `test_raw_source_text.py` |
| `test_seed_trust_boundary.sh` 의 코드 블록 안 `## 6` | 심은 결정 줄이 읽히지 않고 사유가 나온다(믿지 않는 입력) | `test_raw_source_text.py` |
| `test_seed_grammar_crosscheck.py` 335–394행의 틀린 줄 | 결정 줄과 비슷하기만 한 줄은 결정 줄이 아니다(믿지 않는 입력) | `test_raw_source_text.py` |
| `test_r2_bypass_residue.py` 141–143 · 238–246행 | 홀로 선 CR 을 남겨 읽는다. 제목이 코드 블록에 덮인 정직한 기록도 읽는다 | `test_raw_source_text.py` |
| `test_r2_bypass_residue.py` 388–395행(`test_one_line_collapses_every_line_break`) | 줄바꿈 여섯 종류가 한 줄로 합쳐져 뒤에 붙은 글이 새 줄이 되지 않는다(믿지 않는 입력). 지우는 명령 `one-line` 대신 `seed_review_log.one_line` 을 직접 부른다 | `test_raw_source_text.py` |
| `test_seed_cut_table.sh` 47–51행 | `## 3` 본문에 다음 절이 섞이지 않는다 | `test_raw_source_text.py` |

**테스트 삭제 표 — 옛 seed** · 판정의 「줄」 은 `docs/testing.md` 「값 대비 비용」 의 줄이다.

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_seed_provenance.sh`(565줄) 파일째 | 지움(대상이 없어짐) | `seed_provenance.py` 의 `marks` · `classify` | 상대 없음 | **예** — 260–308행(못 믿을 기록) · 404–415행(받은 글을 오류 출력에 싣지 않음 · 명령 치환이 돌지 않음). 믿지 않는 입력 갈래다 |
| `test_seed_grammar_crosscheck.py`(398줄) 파일째 | 한 케이스 옮기고 지움(대상이 없어짐) | seed 문법, 줄 나눔 글자, 결정 줄을 읽는 쪽들이 같은 답을 내는 것 | 열어 봤다. 줄 나눔 글자는 남는 읽기 쪽에서 `test_raw_source_text.py` 468행이 잰다. 결정 줄과 비슷하기만 한 줄(앞에 빈칸 · `>` · `*` · `1.` 이 붙은 줄)은 짝이 없어 옮긴다 | **예** — 277–333 · 335–394행 |
| `test_seed_trust_boundary.sh`(445줄) 파일째 | 두 케이스 옮기고 지움(대상이 없어짐) | 사용자 말에 심은 제목 · 줄 나눔 글자 · 결정 줄이 기록으로 읽히지 않는 것 | 열어 봤다. `test_raw_source_text.py` 426 · 442 · 468행이 심은 제목 · 순서 · 줄 나눔을 잰다. 코드 블록 안에 심은 `## 6` 과, 남는 `parse_reading_line` 을 재는 178–194행은 짝이 없어 옮긴다 | **예** — 파일 전체. 307–322행은 쓰는 명령의 거절이라 명령과 함께 사라지고, 읽기 쪽은 위 행의 옮긴 케이스가 잰다 |
| `test_seed_body_placeholder.py`(51줄) 파일째 | 지움(대상이 없어짐) | `seed_body.py` 가 정해진 비밀 가림표는 받고 비슷한 꼴은 거절하는 것 | 상대 없음. 새 길의 가림표는 `test_check_verbatim_coverage.sh` 가 잰다 | **예** — 파일 전체(비밀 갈래) |
| `test_seed_cut_table.sh`(76줄) 파일째 | 한 케이스 옮기고 지움(대상이 없어짐) | 덜어 낸 것 표의 꼴, 고르지 않은 풀이가 확인이 되지 않는 것 | 남는 `section_body` 가 `## 3` 의 끝을 맞게 자르는 확인(47–51행)은 짝이 없어 옮긴다 | **예** — 64–74행(확인받지 않은 글이 확인으로 읽히지 않음) |
| `test_seed_input_provenance.sh`(40줄) 파일째 | 지움(줄 2, 나머지는 대상이 없어짐) | `seed-input.md` 의 글 | 열어 봤다. 남는 `S1` 규칙은 `test_conducting_interview_stage.sh` 1236–1238행이 같은 글자로 잰다 | **예** — 31행(기록이 가리키는 다른 파일을 따라가지 않음). 그 칸을 읽는 코드가 남지 않는다 |
| `test_seed_review_log.sh`(344줄) — 29–36행(제목 목록 = 틀)과 274–331행(결정 줄 왕복)을 뺀 나머지 | 지움(대상이 없어짐) | 명령 다섯 | 상대 없음. 남기는 두 묶음은 `raw_source.decision_lines` 로 재게 고친다 | **예** — 121–139(심은 줄이 기록이 되지 않음) · 168–190(절 범위) · 203–205(명령 치환) · 249–272행(인용으로 붙임). 모두 쓰는 명령의 확인이다 |
| `test_r2_bypass_residue.py` 의 클래스 아홉 — SeedFrontmatterGrammar(62) · SeedSection2LineAllowlist(106) · AppendVerbatimSectionChecked(192) · AuditTemplateH1H3(225) · ConfirmationMarkVariants(269) · CharRefsMailtoBareDomain(319) · QuoteFileWrittenByModel(354) · Section2MultiLineAnswerWriterContract(375) · VerbatimUnitsSection1(464) — 과 InlineCodeHeading 의 172–173행 | 세 케이스 옮기고 지움(대상이 없어짐) | seed 를 쓰고 읽는 명령이 틀린 꼴을 거절하는 것 | 클래스마다 열어 봤다. 141–143행(홀로 선 CR 을 남겨 읽음)과 238–246행(제목이 코드 블록에 덮인 정직한 기록), 388–395행(줄바꿈 여섯 종류를 한 줄로)은 남는 함수를 재므로 옮긴다. AuditWholeBodySubsetRules 와 InlineCodeHeading 의 나머지는 둔다 | **예** — 클래스 전체(우회 막기) |
| `test_raw_source.py` SeedMode(63–124행) · 291행의 `--seed` 인자 | 다섯 케이스 옮기고 지움(줄 2) | `locate --seed` 의 판결 | 열어 봤다. 상태 파일 쪽 케이스에 없는 것은 다섯이다(깨진 바이트 · 빈 `type:` · 머리말 없음 · 이름 꼴 · `.md` 아님의 사유). 291행은 옵션이 사라지면 다른 이유로 통과하므로 뺀다 | **예** — 105–123행(링크 · 트리 밖). 짝은 226–279행 |
| `test_raw_source_text.py` 의 `first-cell` · `review-block` 명령줄 — 176 · 203 · 212 · 220 · 365 · 384 · 387 · 395 · 399 · 406 · 409 · 416 · 418 · 423 · 437 · 463행 | 줄임(줄 1) | 두 명령의 출력 | 열어 봤다. 같은 함수를 직접 부르게 바꾼다. 384 · 387행의 `locate --seed` 는 상태 파일로 바꾼다 | **예** — 437 · 463행은 심은 제목 케이스 안에 있다. 거절과 「심은 문구가 나오지 않음」 을 함수로 그대로 잰다 |
| `test_interview_state.py` SeedAuditTest(706–768행) · 824행 케이스 · 853행 케이스의 뒤 세 줄 | 지움(대상이 없어짐) | `seed-audit-for-session` | 상대 없음. 853행 케이스의 앞 절반(깨진 설정이면 상태 경로를 내지 않음)은 둔다 | 아니오 |
| 같은 파일의 `NEW-SEED` 를 기대하는 케이스 — 188 · 194 · 262 · 547행 | 바꿈. 거절을 재는 케이스가 된다 | seed 로 시작하는 판결 | 상대 없음. 두 종류 글자와 옛 `next_phase` 값에서 모두 `REJECT` · 종료 2 를 잰다. 끝나지 않은 상태 파일이 있으면 그 경로의 `candidate:` 줄이 앞에 나오고, 없으면 나오지 않는 것도 잰다 | 아니오 |
| 같은 파일 172행(링크인 seed) | 바꿈 | 링크인 seed 의 경로를 드러내지 않는 것 | 상대 없음. 거절 줄에 트리 밖의 실제 경로가 나오지 않는 것을 잰다 | **예** — 172–180행 |
| 같은 파일 201 · 235 · 243 · 554행 | 지움(줄 2) | seed 진입에서 후보를 고르는 것 | 열어 봤다. 기록 쪽 짝이 310 · 335 · 318 · 327행이다 | 아니오 |
| 같은 파일 157–169 · 209–233 · 270–286 · 830–851행 · `test_resume_candidate_names.sh` 의 seed 진입 · `test_state_storage_e2e.sh` 의 2 · 3 · 7절 진입 | 옮김 | 이어 갈 후보의 링크 · 이름 · 옛 폴더 · 겹침 제거 | 옮기는 것이라 상대가 필요 없다 | **예** — 링크와 이름 케이스. 시작을 `intent-record` 로 바꿔 모두 옮긴다 |
| `grammar_vs_markdown_it_check.py` · `test_grammar_vs_markdown_it.sh` 의 SeedGrammar(435행) | 지움(대상이 없어짐) | seed 문법이 구조를 놓치지 않는 것 | 상대 없음. brief 문법 쪽은 둔다 | **예** — 믿지 않는 입력. 재던 `seed_body.py` 가 사라진다 |
| `test_context_worktree_entry.sh` 의 C5 · C6 · C8 · C9 · C11–C17 · 139–147행(4번 걸음) · 158행의 `NEW-SEED` · 176–177행 | 지움(대상이 없어짐) | 옛 기록에서 「워크트리 없음 — 거절」 을 읽는 갈래 | 상대 없음. C1–C4 · C7 · C10 · P 는 둔다 | **예** — C6 · C9 · C13 · C15(인용한 글을 거절로 읽지 않음). 갈래와 함께 사라진다 |
| `test_brief_review_state.py` 171–206 · 218–250 · 318–380행 | 지움(대상이 없어짐) | `--ledger-key` · `suppression` | 상대 없음. 208–216행은 다른 확인(`readback` 거절)이라 `--ledger-key` 없이 다시 써서 둔다. `test_brief_review_short.sh` 19행의 보기 값도 바꾼다 | 아니오 |
| `test_request_framing_entry.sh` 63–67행 | 줄임(줄 1) | 압축 규칙의 seed 문단 | 상대 없음 | 아니오 |
| 같은 파일 73 · 91 · 132–133행 · `test_request_framing_open.sh` 47–49 · 54행 · `test_framing_raw_source.sh` 의 틀 항목 | 줄임(줄 1) | 이제 없는 기록 파일 · 절 이름과 틀의 작성 지시 | 상대 없음. 워크트리 물음의 순서를 재는 이웃 단언은 둔다 | `test_framing_raw_source.sh` 77 · 119행(비밀값 가리기)은 **예** — 옛 틀에 쓰는 일이 없어 사라진다. 지금 기록의 가리기 111–118행은 둔다. 나머지는 아니오 |
| `test_distortion_devices.sh` 17–20 · 24 · 26 · 28행 | 줄임(줄 1) | 덜어 낸 것 표 | 상대 없음 | 아니오 |
| 같은 파일 93 · 107 · 111행 | 줄임(줄 1) | 붙여 넣은 seed 의 공시, `seed-input.md` 가리킴 | 상대 없음 | 아니오 |
| `test_conducting_interview_stage.sh` 1230–1284행 가운데 분류기를 말하는 단언 · `test_interview_raw_source_entry.sh` 의 `SEED_ABS` 갈래 · `test_interview_state_flow.sh` 62 · 91행 · `test_legacy_names.py` 49–50 · 62행 · `test_seed_at_path_handoff.sh` 265 · 268–276행 | 줄임(줄 1) | 걷는 글과 명령의 글자 | 상대 없음. 이어 갈 때의 규칙(`S1` · 「다시 검증할 것」 · 뒤집기), 조사 agent 에 싣는 두 칸(1253–1262행), 건너뛰기 조건(`test_seed_at_path_handoff.sh` 61–62행)은 둔다 | 아니오 |

「대상이 없어짐」 은 재던 명령이나 갈래가 이 PR 에서 사라진다는 뜻이다. 보안 확인에는 「지키는 것을 못 대면 지운다」(줄 1)를 쓰지 않는 규칙이라 따로 적었다. 옮긴 보안 확인은 변이 넷(삭제 · 추가 · 반전 · 꼴 바꾸기)과 양성 대조를 돌린다.

지운 뒤에는 남는 테스트의 `# guards:` 와 `--emit-scanned` 에서 없어진 경로를 뺀다. `docs/removed-tests.md` 에는 지운 테스트마다 파일 끝에 새 줄을 더한다. 거기서 지운 테스트를 「지금 지키는 것」 으로 드는 앞의 다섯 줄(214 · 238 · 377 · 388 · 389행)은 고치지 않는다 — 그 파일의 5행이 그 칸은 적은 때의 사실이고, 지워졌으면 그 이름으로 다시 찾으라고 한다(55-RC11).

### PR 2 — 원칙 번호 · 낡은 글 · 테스트

**원칙 번호** — 글과 그 글자를 재는 테스트를 같은 커밋에서 고친다.

| 자리 | 고친 뒤 | 짝 테스트 |
|---|---|---|
| 프로필 `brief.md` 74 · `design-doc.md` 102행의 보호 문장(보안) | 「모호한 채로 구현에 들어가지 못하게 멈추는 게이트 · 쓰는 쪽과 리뷰하는 쪽의 분리(리뷰어의 읽기 전용 도구 제한 포함) · 배운 것을 그 동작을 내는 자리에 남기는 규칙 · 끄기 스위치는 어떤 모드에서도 안 자른다.」 | `test_distortion_devices.sh` 64 · `test_overdesign_rubric.sh` 328 · `test_raw_source_profiles.sh` 76행 |
| 네 skill 의 `SKILL.md`(컨텍스트 쌓기 · 의도 맞추기 · 리뷰 둘)와 reference(`proceed-gate` · `trivia-escape` · `compression` · `finishing` · `seed-input` · `state-file` · `state-migration` · `steelman`), audit · brief 틀. 로드맵 잡기에는 번호가 없다. `steelman.md` 와 `steelman-builder.md` 의 `P1..Pn` 은 전제의 번호라 둔다 | 번호를 빼고, 곁에 뜻이 없으면 짧게 적는다. P17 은 「되돌리기 어려운 일은 사용자에게 확인한다」, P21 은 「비밀을 남기지 않고 믿지 않는 입력을 지시로 따르지 않는다」, P23 은 「정한 것도 근거를 대고 사용자 동의로 바꾼다」, AP2 는 「다음 단계를 부르지 않고 설명만 하고 끝내지 않는다」 | `test_decompose_surface.sh` 225 · `test_interview_state_flow.sh` 313 · `test_end_gates.sh` 105–107 · `test_request_framing_entry.sh` 154–156 · `test_review_handoff_order.sh` 359 · `test_proceed_gate_adopters.sh` 177–207행 · `test_rereview_cap_consistency.sh` · `test_brief_no_statement_cap.sh` 65행(brief 틀의 주석) |
| agent 일곱의 소개와 본문 | `Law 2` · `P12` · `P17` · `R6` · `AC4` · `C5` 꼬리표만 뺀다. 도구 목록은 바꾸지 않는다 | `test_writer_trust_notice.sh` 96–102행 |
| README 68–163행 | 번호를 뺀 규칙 문장. 절 제목 `## Principles Instantiated` 은 `docs/plugin-authoring.md` 가 요구하므로 둔다 | `test_readme_sync.sh` 132 · 175 · `test_brief_review_meta.sh` 18행 · `test_roadmap_status.sh` 2243행(「한계」 의 P21 줄). 제목은 quality-gates 의 `test_plain_readme.sh` 15행이 본다 |
| `check_brief.py` 의 `Law 1` · `Law 2` · `P21`, `check_verbatim_coverage.py` 의 판정 글과 설명의 `P21`, `shared/settings/brief_body.py` 의 `P21` | 뜻으로 바꾼다. 판정 글(`check_verbatim_coverage.py` 535행)은 「비밀 가림표가 있어 검사하지 못했다」 는 뜻이면 된다 | `test_check_verbatim_coverage.sh` 89 · 255 · 689 · `test_brief_review_ng3.sh` 58행 |
| `test_stage_prose_trim.sh` 85–86행 | 번호가 남아야 통과하는 단언을 지운다. 2026-11-20 설계의 AC30 을 이 절이 대신한다 | — |

코드 이름 `P21_PLACEHOLDER_RE` 는 둔다. 자리는 고치기 직전에 `git grep -nP` 로 다시 센다(`-E` 의 `\b` 는 어떤 git 에서 조용히 0건을 낸다). 지휘 문서와 스크립트의 번호(`redecompose.md` · `team_write.py` 등)는 E7, 문서 리뷰어 셋의 것은 E5 의 둘째 PR 이 걷는다. #565 뒤의 거버넌스 테스트(`test_governance_no_capability_caps.sh`)는 README 에 `Law` 라는 글자를 요구하지 않는다.

**낡은 글 가운데 여러 자리에 걸친 것**

| 자리 | 지금 | 고친 뒤 |
|---|---|---|
| README · 두 리뷰 `SKILL.md` · 테스트 머리의 개수 | 「열」 · 「넷」 · 「둘」 같은 셈이 낡았다 | 개수를 빼고 이름이나 목록 파일을 가리킨다 |
| README 227 · 377 · 500행 | project-init 을 이름으로 든다 | 「그 레포의 브랜치 규칙 문서(`docs/git-workflow/branch-strategy.md`)」. 500행은 지운다 |
| `roadmap-draft/SKILL.md` 95행 | 번호의 보기가 `R0` · `R1` · `P1` | 「번호는 `E<숫자>` 다(보기: `E1` · `E2`, 먼저 확인할 일도 E 로). 이미 도는 로드맵의 R · F · P 번호는 그대로 둔다.」 |
| `roadmap-template.md` 17 · 18행 | team 형식 로드맵에도 옛 규칙 두 줄이 실린다 | 형식에 매이지 않는 가리킴. 해시를 재는 테스트 단언은 삭제 표에 있다 |
| `existing-first.md` 85 · 86 · 105행 | 「바로 설치해 쓴다」 | 사용자 승인 뒤라고 적는다. 고친 것을 `existing-first.NOTICE.txt` 에 적는다 |
| `steelman.md` 143행 | 따로 두는 리뷰가 설계문서에만 적용된다 | brief 와 설계문서 |
| `roadmap_write.py migrate` | 부르는 곳이 없다 | 명령 · README 줄 · 테스트를 지운다 |

**테스트 삭제 표 — 글과 테스트**

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| **`test_stage_prose_trim.sh` 85–86행** — 전에 정리 범위에서 뺀 파일 | 지움(줄 1) | 원칙 번호가 남아 있는 것 | 상대 없음. 번호를 걷기로 한 결정(S4)과 정면으로 부딪힌다 | 아니오 — 번호가 있는지만 본다. 보안 문장의 뜻은 프로필 테스트 셋이 잰다 |
| `test_intent_layers_release.sh`(32줄) 파일째 | 지움(줄 1 · 4) | 이미 나간 판의 CHANGELOG 글 | 상대 없음 | 아니오 |
| `test_roadmap_migrate.py`(248줄) 파일째 | 지움(줄 1) | 없어지는 명령 `migrate`. 그리고 `LiveRoadmap`(161–244행) — 끝난 로드맵 `2026-10-11-persistent-explore-pm-decompose` 의 이력에 사용자의 승인 말이 글자 · 순서 · 자리 그대로 남아 있는 것 | 상대 없음. 끝난 문서 하나만 재는 확인이라 옮기지 않는다(사용자 2026-12-26). `docs/removed-tests.md` 에 적는다 | 아니오 |
| fixture 다섯(`2026-05-17-test-design-bad.md` · `locked-decisions-spec.md` · `reviewer-output-mixed.md` · `v0.1.x-spec-no-locked.md` · `state-legacy-interview-round.md`) | 지움(줄 1) | 없음 — 쓰는 테스트가 없다 | 이름으로 찾아 부르는 곳이 없음을 봤다(`locked-decisions-spec.md` 는 함께 지우는 `reviewer-output-mixed.md` 안에서만 나온다) | 아니오 |
| `test_compression_adopters.sh` 98–109행 | 지움(줄 1) | 실패할 수 없는 반복문 | 상대 없음 | 아니오 |
| `test_brief_review_ng3.sh` T12(169–178행) | 합침(줄 2) | `check_brief.py` 가 brief 파일만 읽는 것 | 열어 봤다 — `test_check_verbatim_coverage.sh` 715–726행. 거기에 없는 이름 둘(`state.local.md` · `state-root`)을 그 목록에 더한 뒤 합친다 | 아니오 |
| `test_conducting_interview_stage.sh` 644행 | 지움(줄 2) | skill 줄 수 상한 | 열어 봤다 — 같은 파일 603행이 같은 단언이다 | 아니오 |
| 같은 파일 276 · 296–298 · 324 · 330 · 627–629 · 663–666행의 옛 이름 부재 | 줄임(줄 1) | 오래전 이름과 옛 상태 칸이 돌아오지 않는 것 | 상대 없음. 줄마다 재는 글자를 열어 봤다 | 하나만 **예** — 627행의 `general-purpose`(도구 제한이 없는 agent 를 부르지 않는 것). 그 낱말은 둔다. 나머지는 아니오 |
| `test_brief_review_entry.sh` 181–185 · 243행 | 지움(줄 1) | 지워진 리뷰 파이프라인 이름 | 형제 테스트가 그 파일들의 부재를 잰다 | 아니오 |
| 같은 파일 260행 | 지움(줄 2) | `cross-compact` 부재 | 열어 봤다 — `test_stale_terms.sh` 의 V15 | 아니오 |
| `test_brief_review_no_external_precondition.sh` 의 (1) · (2) | 지움(줄 1) | 이제 없는 폴더를 빼고도 도는 것 | 상대 없음. (3)–(5) 는 둔다 | 아니오 |
| `test_brief_no_length_cap.sh` 74행 | 지움(줄 2) | 옛 함수 이름의 부재 | 열어 봤다 — 같은 파일 83행이 실제 출력을 잰다 | 아니오 |
| `test_brief_verbatim_full.sh` 의 `dup_same` · `dup_differs` · `payload_missing` | 지움(줄 2) | 원문 대조의 세 거절 | 열어 봤다 — `test_check_verbatim_coverage.sh` 354–396행 | 아니오 |
| `test_interview_state_flow.sh` 의 기본 브랜치 · origin/HEAD 없음 단언 넷 | 합침(줄 2) | 커밋 펜스의 거절 | 열어 봤다 — `test_finish_commit_roadmap.sh` 182–185 · 200–204행 | **예, 같은 파일에** — 링크와 경로를 막는 케이스가 있다. 건드리지 않는다 |
| `test_handoff_design_mode.sh` 109–110행 · `test_decompose_surface.sh` 의 분해 줄 단언 | 지움(줄 2) | 프로필 목록 · 분해 줄의 글자 | 열어 봤다 — `test_distortion_devices.sh` 75행 · `test_entry_guidance` 의 같은 글자 | 아니오 |
| `test_review_hook_removed.py` 의 별칭 넷(`구조 검증` · `자동 dispatch` · `mandate` · `born`) | 줄임(줄 4) | 일반 낱말의 부재 | 상대 없음 | 파일은 끄는 스위치 갈래다. 넷은 이름이 아니라 일반 낱말이라 지키는 것이 없다 |
| `test_request_framing_entry.sh` 의 B1 · B2 · B3 · B5 · B9 | 합침(줄 2) | 기록 커밋 블록의 성공과 거절 | 열어 봤다 — `test_intent_sync_blocks.sh` 68–72 · 81–88 · 186행과 거절 셋 | B4 · B6 · B7 · B8 은 여기에만 있어 둔다 |
| `test_plain_gate_templates.sh` 61–69행 | 지움(줄 2) | 꺾쇠 자리표 규칙 | 열어 봤다 — `test_review_handoff_order.sh` 349 · 137–139행 | 아니오 |
| `test_pm_interview_entry.sh` 20–22행 | 지움(줄 2) | 지운 명령 파일의 부재 | 열어 봤다 — `test_stale_terms.sh` 의 지운 파일 목록 | 아니오 |
| `test_stage_read_budget.sh` 의 의도 맞추기 · 로드맵 잡기 단언 | 지움(줄 1) | 지금 값의 서너 배인 상한 | 상대 없음. 컨텍스트 쌓기 단언은 둔다 | 아니오 |
| `test_stage_split.sh` 의 옛 표지 둘과 옛 이름 바꿔 보기 | 지움(줄 2) | 끝난 이름 바꾸기 | 열어 봤다 — `test_stage_words.sh` 의 STAGE 정규식 | 아니오 |
| `test_steelman_builder_scope.sh` 의 옛 낱말 셋 | 지움(줄 1) | 오래전 출력 칸의 부재 | 상대 없음 | **예, 같은 파일에** — `allowedTools` 부재는 둔다 |
| `test_roadmap_write.sh` 의 해시 단언 | 지움(줄 4) | 틀의 글자가 바뀌지 않은 것 | 상대 없음. 모양을 재는 단언은 둔다 | 아니오 |
| `test_seed_at_path_handoff.sh` 98 · 99 · 134 · 135 · 136 · 150 · 152 · 180 · 184 · 228 · 232행 | 지움(줄 2) | 압축 꼴의 부재 | 열어 봤다 — `test_stale_terms.sh` 의 V15 | 아니오 |
| `test_saturation_reference.sh` 161–163행의 여섯 낱말 가운데 넷 | 줄임(줄 2) | 옛말의 부재 | 열어 봤다 — `test_stale_terms.sh` 의 V7b · V8 · V13 | 아니오 |
| `test_roadmap_write_check.py` 의 `test_unreadable_table_unknown` | 합침(줄 2) | 표를 읽지 못한 때의 사유 | 열어 봤다 — `test_table_defect_stays_unknown_after_ok_risk` 에 사유 글자를 넣는다 | 아니오 |
| `test_reviewing_spec_design_only.sh` 58–66행 | 지움(줄 1 · 2) | 옛 이름 넷의 부재 | 하나(`drafting-spec`)는 같은 파일 뒤쪽이 잰다 | 아니오 |
| `test_stale_terms.sh` 241–306행 가운데 옛 fixture 와 테스트의 부재 | 줄임(줄 1) | 지운 파일의 부재 | 상대 없음 | 아니오 — 옛 fixture 와 테스트만 줄인다. 훅과 명령의 부재는 끄는 스위치와 이어지므로 둔다. 목록의 개수 39 를 같은 커밋에서 고친다 |

이름을 주석이나 준비 코드로만 고치는 테스트는 이 표에 넣지 않았다. 처분표의 「바. 테스트」 에 있다.

### 차례와 기다림

PR 1 의 브랜치는 `feature/stale-front-stage`, PR 2 는 `feature/stale-front-stage-text` 다. PR 2 는 PR 1 이 머지된 `main` 에서 만든다. 같은 `SKILL.md` 들을 고치므로 겹쳐 열지 않는다. 앞서 기다리던 PR(#495 · #524 · #525 · #526 · #534 · #565)은 모두 머지됐다.

**기다리는 규칙** — 열린 PR 이 고치는 파일만 기다린다. 아래는 2026-12-26 의 것이다. 과제를 시작할 때마다 열린 PR 의 파일 목록을 다시 보고, 머지된 PR 은 뺀다.

| 열린 PR | PR 1 에서 기다리는 파일 | PR 2 에서 기다리는 파일 |
|---|---|---|
| #548 (문서 리뷰의 고정 글 걷기) | README · `finishing.md` · `reviewing-brief/SKILL.md` · `roadmap-draft/SKILL.md` · `pr-merge.md` · `spec-review/SKILL.md` · `proceed-gate.md` · `docs/removed-tests.md` · 테스트 `finish_pr_merge` · `spec_review_bundle` · `review_handoff_order` · `distortion_devices` | 왼쪽 파일과 프로필 둘 · 테스트 `decompose_surface` · `end_gates` · `plain_gate_templates` · `reviewing_brief_skill` · `roadmap_draft_skill` · `stale_terms` · `overdesign_rubric` |
| #561 (승인된 원칙 싣기) | README · `spec-review/SKILL.md` · 테스트 `review_handoff_order` | 왼쪽 파일과 프로필 `design-doc.md` · 테스트 `end_gates` · `overdesign_rubric` |
| #562 (codex 리뷰의 빈틈) | `reviewing-brief/SKILL.md` · `spec-review/SKILL.md` | 왼쪽과 같음 |
| #566 (정비 E7 의 첫 PR) | README · 테스트 `team_sync` | README · 테스트 `roadmap_status` |
| #567 (정비 E4 — quality-gates) | 테스트 `shared/tests/test_switch_tables.sh` | 없음 |
| #563 · #564 | 없음 | 없음 |

두 플러그인의 `CHANGELOG.md` 는 거의 모든 PR 이 고친다. 기다리지 않고, 합칠 때 두 쪽의 줄을 모두 남긴다.

**PR 1 의 과제 차례** — 앞의 넷은 지금 바로 할 수 있다.

1. 스크립트의 버그와 그 테스트: `state_path.py`(git 의 실패를 가르는 함수. 다른 스크립트가 기대므로 맨 먼저 한다)와 `test_state_path.sh` · `interview_state.py` · `raw_source.py`(새-3 포함) · `roadmap_render.py` · `roadmap_draft_entry.py`. `spec_review_bundle.py` 와 `roadmap_write.py` 는 그 테스트가 기다리는 PR 이 있어 5 와 6 에서 고친다.
2. 열린 PR 이 없는 글의 버그: `context-build/SKILL.md` · `worktree-entry.md` · `intent-sync/SKILL.md`(워크트리 절 고쳐 쓰기 포함) · 틀 셋.
3. 남길 확인 옮기기와 `parse_reading_line` 옮기기.
4. 옛 seed 를 거절로 바꾸고 스크립트 · `state-file.md` · `context-build/SKILL.md` 와 `worktree-entry.md` 의 옛 seed 갈래 · seed 테스트를 걷기. `worktree-entry.md` 는 지우는 `locate --seed` 를 오류를 숨긴 채 부르므로 스크립트와 같은 커밋에서 걷는다.
5. #548 뒤: `finishing.md` · `roadmap-draft/SKILL.md` · `pr-merge.md` 의 버그와 옛 seed 글, 그리고 `seed-input.md` · `compression.md`(둘의 글자를 `test_distortion_devices.sh` 가 잰다), 테스트 `finish_pr_merge` · `distortion_devices`, `docs/removed-tests.md`. `spec_review_bundle.py` 와 그 테스트도 여기서 한 커밋으로 고친다.
6. #548 · #561 · #562 뒤: 진입 검사 옮기기(`spec-review/SKILL.md` · `switches.md` · README · 표의 테스트 넷)와 `spec-review/SKILL.md` 900행의 `rev-parse`(`test_spec_review_commit_fence.sh`), `reviewing-brief/SKILL.md`, README 의 옛 seed 글(45 · 78 · 171행), `roadmap_write.py` 와 그 테스트(`team_sync` · `team_write`). 이름을 표에 더하는 것과 스크립트를 지우는 것은 한 커밋에서 한다. README 와 `test_team_sync.sh` 때문에 #566 을, `test_switch_tables.sh` 때문에 #567 을 함께 기다린다.

4 가 끝나고 5 · 6 이 끝나기 전에는 `finishing.md` · `seed-input.md` · `compression.md` · README 가 옛 seed 를 아직 말한다. 이것은 PR 안의 중간 상태다. PR 1 은 여섯이 모두 끝난 뒤에 연다.

**다른 일과의 차례**

- skill 크기 줄이기 E3 · E4 는 이 에픽 뒤에 시작한다(S25). 그 설계(PR #550)와 부딪히는 곳은 없다. 컨텍스트 쌓기와 의도 맞추기의 브랜치 접두 블록은 두 파일의 글자가 같아야 하므로, 고치면 함께 고친다. `SKILL.md` 가 줄면 줄 수 상한 테스트의 값도 「실제 줄 수 + 8」 로 함께 내린다.
- 정비 E5 의 둘째 PR(아직 열리지 않음)은 `test_review_hook_removed.py` 한 줄과 문서 리뷰어 셋을 고친다. 뒤에 머지하는 쪽이 합친 뒤 자기 줄을 다시 본다.
- PR 없이 도는 브랜치가 같은 파일을 고치는지는 과제를 시작할 때 리더에게 묻는다. PR 이 됐으면 같은 규칙으로 기다린다.

**다른 에픽이 예약했지만 이 에픽이 고치는 파일** — 동작을 바꾸는 커밋이 그것을 재는 테스트도 함께 고쳐야 해서 여기서 고친다. 고치는 것은 적힌 줄뿐이다. 먼저 머지하는 쪽을 정하지 않고, 뒤에 머지하는 쪽이 합친 뒤 자기 줄을 다시 본다.

| 파일 | 예약한 에픽 | 여기서 고치는 것 |
|---|---|---|
| `test_team_sync.sh` · `test_team_write.sh` | E7 | `roadmap_write.py` 의 실패 글을 재는 네 줄(PR 1) |
| `test_review_handoff_order.sh` | E7 | 진입 블록 케이스(PR 1) · 번호를 재는 줄(PR 2) |
| `shared/tests/test_switch_tables.sh` | E3 · E9 | 은퇴한 이름의 기대 표(PR 1) |
| `test_end_gates.sh` · `test_roadmap_status.sh` | E7(뒤의 것은 E9 도) | 번호를 재는 줄(PR 2) |
| `shared/tests/test_writer_trust_notice.sh` | E9 | agent 소개의 꼬리표를 재는 줄(PR 2) |
| `test_roadmap_migrate.py` | E7 | 파일째 지움(PR 2) |
| `agents/integration-reviewer.md` | E7 | 소개의 `Law 2` 꼬리표(PR 2) |

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `interview_state.py entry` 의 판결과 종료 코드 | AC1 · AC5 | 두 type 의 seed · 상태 파일이 있는 seed(그 경로가 함께 나온다) · 옛 진행 기록이 있는 세션의 seed(`LEGACY` 가 먼저) · 링크인 seed(「없음으로 적는다」 줄이 없다) · 다른 작업 트리의 seed(후보를 내지 않는다) · 새 기록 · git 이 거부한 폴더의 기록(확인하지 못했다와 git 의 말) · git 이 아닌 폴더의 기록(지금처럼 시작) · 이름 꼴이 다른 다른 일의 상태 파일(알림 줄이 없다) · 후보에 링크 · 못 잡음: 붙여 넣은 seed 의 거절(글이 정한다), 모델이 거절 줄을 읽고 하는 일 | `test_interview_state.py` · `test_resume_candidate_names.sh` |
| `state_path.py context-state` 의 알림 줄 | AC5 | 저장소가 아닌 폴더는 지금 글자, git 이 거부한 폴더는 「확인하지 못했다」 와 git 의 말. 두 경우 모두 경로와 종료 코드는 같다. 연결이 깨진 워크트리는 거부한 쪽이다 | `test_state_path.sh` |
| `state_path.payload_root` 의 거절 사유 | AC5 | git 이 거부한 폴더(「링크」 를 대지 않는다) · 링크를 거친 폴더는 지금 글자 · 저장소가 아닌 폴더는 지금처럼 그 폴더 | `test_state_path.sh` |
| `raw_source.py locate` 의 판결 | AC2 · AC6 | 깨진 바이트 · 빈 type · 이름 꼴 · 머리말 없음 · 권한 없음 · 긴 이름 | `test_raw_source.py` |
| `seed_review_log.one_line` | AC2 | 줄바꿈 여섯 종류 뒤에 붙은 결정 줄 모양의 글 | `test_raw_source_text.py` |
| `seed_review_log.parse_reading_line`(옮긴 자리) | AC2 · AC10 | 판정을 흉내 낸 글자 · 꼴이 어긋난 줄 | `test_raw_source_text.py` |
| `raw_source.decision_lines` | AC2 · AC14 | 코드 블록 안에 심은 제목(진짜 절이 없음 · 있음) · 비슷하기만 한 줄 · 못 잡음: 닫히지 않은 코드 블록에 심은 제목 | `test_raw_source_text.py` |
| `check_brief.py gate` 의 통과 | AC3 | SKILL 의 글자를 그대로 넣은 근거 줄 · 못 잡음: 모델이 다른 글로 적는 것 | `test_check_brief.sh` |
| `roadmap_draft_entry.py` 의 출력 | AC4 · AC5 | 저장소가 아닌 폴더와 git 이 거부한 폴더의 사유 · 기록 있음 · 커밋 전 · 기록이 없음 · 링크 · 트리 밖 · 종류 다름 · 칸 없음 · 옛 seed 로 끝난 brief | `test_roadmap_draft_entry.py` |
| `pr-merge.md` 의 머지 블록 | AC5 | 머지 실패 뒤 읽기도 실패 · 자동 머지 뒤 읽기 실패 · 읽기는 성공 | `test_finish_pr_merge.sh` |
| `spec_review_bundle.py neighbors` | AC5 | 의존 칸이 깨진 로드맵, 두 형식 | `test_spec_review_bundle.sh` |
| 글 속 명령 블록의 `rev-parse` 여덟 자리 | AC5 | 블록마다 저장소가 아닌 폴더에서는 지금 글자가, git 이 다른 이유로 거부한 폴더에서는 「확인하지 못했다」 와 git 의 말이 나오고 「git 저장소가 아니다」 는 나오지 않는 것 · 못 잡음: 모델이 그 줄을 읽고 하는 일 | `test_context_worktree_entry.sh` · `test_finish_commit_roadmap.sh` · `test_intent_sync_blocks.sh` · `test_finish_pr_merge.sh` · `test_spec_review_commit_fence.sh` |
| `roadmap_write.py` 의 실패 글 | AC6 | git 이 거부한 폴더와 저장소가 아닌 폴더의 사유(AC5) · 쓰기 앞에서 멈춤 · 검사에서 멈춤 — 하지 않은 다른 일을 대지 않는다 | `test_team_sync.sh` · `test_team_write.sh` |
| `spec_review_bundle.py entry` 의 거절 글 | AC6 | 받지 않는 종류의 파일을 줌 — 받는 종류를 모두 댄다 | `test_spec_review_bundle.sh` |
| `roadmap_render.bundle_parts` | AC7 | 같은 위험이 두 번호로 옴 · 네 칸 들여쓰기 | `test_roadmap_render.py` |
| 진입 skill 의 `[devbrew-switch]` 줄 | AC8 | 이름 일곱이 각각 켜짐 · 같은 행의 이름 둘이 함께 켜짐 · 「대신할 길」 이 은퇴한 이름을 권하지 않음 · 리뷰를 끄던 이름에는 새 길, 대상이 사라진 이름에는 대안 없음 · 변수 값이 `0` · 이름의 일부만 같음 | `shared/tests/test_switch_tables.sh` |
| 프로필 둘의 보호 문장 | AC9 | 뜻 넷이 모두 있음 | 위 표의 테스트 셋 |

새 테스트 파일은 만들지 않는다. 케이스는 지금 그 자리를 재는 파일에 더한다.

## 있는 것 검토

찾은 곳: 레포의 `shared/` · `tools/` · `plugins/*/scripts`(2026-12-24). 바깥은 찾지 않았다 — 있는 코드의 버그와 낡은 글을 고치는 일이고 새 의존을 들일 자리가 없다. 안 쓰는 코드 검사기는 사용자가 쓰지 않기로 했다(S8).

| 후보 | 쓰는 꼴 | 까닭 |
|---|---|---|
| `entry_preflight.py` 와 `switches.md` | 그대로 쓴다. 표에 행만 더한다 | 쉼표로 나눈 이름 · 전체 일치 · 값 `1` 을 이미 `review_entry.py` 와 같은 방식으로 읽는다 |
| `repo_defaults.py default-branch` | 그대로 부른다 | 같은 파일의 다른 펜스가 이미 부른다 |
| `record_source.py` 의 `recorded` | 로드맵 잡기의 진입 검사가 부른다 | `intent_record:` 를 읽는 코드가 이미 있다. 하나 더 만들지 않는다. `raw_source.py` 의 `NO-FRAMING` 판결은 바꾸지 않는다 |
| `section6.fence_spans_in` | 그대로 부른다 | 심은 `## 6` 을 코드 블록 안으로 맞게 알아봤다(처분표 R21). 정비 E7 이 쓰기로 한 함수이고, spec-distill 의 스크립트 폴더에 이미 연결돼 있다 |
| `REJECT` 판결 | 그대로 쓴다 | 다른 작업 트리의 기록을 거절할 때 이미 쓰는 꼴이다 |

새로 들이는 것도 새로 만드는 장치도 없다.

## 상류 · 하류 연계

- **받는 것**
  - E1 의 판을 적는 순서.
  - E8 이 넘긴 앞선 결정 31건. 지키는 것과 뒤집는 것은 처분표의 「앞선 결정」 표에 있다. 뒤집는 것은 넷이다 — 옛 seed 진입 유지(S17) · 철학 번호 유지(S4) · 「빼면 표에 남긴다」(표가 사라짐) · 진입 검사가 실패하면 멈추는 것(사용자 2026-12-25). 2026-09-10 설계의 그 부분을 이 문서가 대신한다.
  - E8 이 다시 연 항목 43-RC3 · RC5 · RC7 · RC8 · RC9 · RC10 · RC14. 모두 고친다.
  - E2 가 넘긴 55-RC11. 다섯 줄은 고치지 않고 새 줄로 잇는다.
  - E5 가 넘긴 31-RC77(quality-gates 테스트 쪽은 #557 이 고쳤고 설명 한 줄이 남았다)과 25-RC21 의 agent 일곱(`relay-checker` 는 파일이 없다). PR 1 과 PR 2 가 고친다.
- **넘기는 것** — 처분표와 고친 글을 E9 에. 다른 곳으로 넘긴 17건은 이렇다.

| 받는 곳 | 번호 |
|---|---|
| 정비 E9 | 43-RC1 · 43-RC11(끄기 변수 질문) |
| 정비 E7 | 26-RC2(코드 블록 규칙, #468) · 26-RC27 가운데 `merge_prep.py` |
| 정비 E3 | 31-RC34(project-init 훅) |
| skill 크기 줄이기 E3 | 09-RC22 · 09-RC23 · 09-RC24 |
| skill 크기 줄이기 E4 | 10-RC6 · 10-RC7 · 10-RC8 · 26-RC24 |
| 지휘 맥락 경제 E5 | 11-RC9 · 41-RC8(새 형식) |
| 이슈 #400 | 31-RC29 · 31-RC52(격리 세션의 bash 블록) |
| 이슈 #442 | 31-RC55 · 31-RC56(#489 를 합친다) |

- **이슈** — PR 1 이 머지되면 #487 을 닫는다. 옛 이름과 기록 템플릿을 남긴 이유를 적는다(RC95). #442 의 4 · 8번도 적는다. PR 2 가 머지되면 #490 · #480 을 닫고, #488 은 남긴 것마다 이유를 적어 닫는다. #266 의 9번을 적는다. E8 이 승인받은 이슈 처분 목록과 견줘 겹치면 그쪽을 따른다.
- **같은 상태를 읽는 곳** — 판결 줄은 `context-build/SKILL.md` 와 `state-file.md` 가 읽는다. 옛 기록의 결정 줄은 길마다 따로 읽는다.
  - brief 묶음은 PR 1 이 고치는 `raw_source.decision_lines` 로 읽는다. PR 1 뒤에 옛 brief 하나와 새 brief 하나로 돌려 본다.
  - 로드맵 잡기(`roadmap-draft/SKILL.md` 77행)와 이어 가기(`state-file.md` 72 · 104행)는 모델이 기록을 직접 읽는다. 고친 함수를 거치지 않으므로, 두 글에 「닫힌 코드 블록 안에 있는 `## 6. 리뷰 결정` 절은 사용자의 결정으로 읽지 않는다」 는 문장을 더한다.
  - team 형식의 `team_files.decision_lines` 는 이름만 같은 다른 함수이고 `INTENT.md` 를 읽는다. 고치지 않는다.
- **되돌아오는 길** — 고치기 직전 확인에서 표와 다르면 표를 고친다. 다른 에픽이 예약한 파일을 새로 고쳐야 하면 재분해 신호로 리더에게 알린다.

## Acceptance Criteria

- **AC1** — 옛 상태가 없는 세션에서 `type: intent-seed` 나 `interview-seed` 인 파일로 컨텍스트 쌓기를 시작하면 `context-state: REJECT` 와 사유 한 줄이 나오고 종료 코드가 2 다. 그 seed 로 시작한 끝나지 않은 상태 파일이 있으면 그 경로가 함께 나온다. 상태 파일이 새로 생기지 않는다. 붙여 넣은 옛 seed 도 `state-file.md` 의 글이 같은 사유로 멈추게 한다. 공통 사전 검사와 의존 확인을 지난 뒤 거절까지 다른 질문(난이도 · 이어 가기 · 워크트리 · 첫 라운드)이 나오지 않는다. 끄기 변수를 묻는 사전 검사의 질문은 그대로다. 새 기록 · 상태 파일 · 맨 글 · 옛 상태가 있는 세션의 판결은 지금과 같다.
- **AC2** — 「옮겨 남길 확인」 표의 모든 행이 남는 테스트에 있고, 각각 대상 코드를 깨뜨리면 실패한다. 옮긴 커밋이 지우는 커밋보다 앞에 있다.
- **AC3** — `context-build/SKILL.md` 가 적으라는 글자를 그대로 넣은 brief 가 구조 검사를 통과한다(일찍 끝낸 근거 · 조사 agent 부재 · 템플릿의 이름). 비밀값을 다른 꼴로 가리면 막히는 자리가 글과 같다.
- **AC4** — 새 기록으로 시작한 결과물에서 로드맵 잡기가 기록 경로를 보이고, 기록이 커밋되지 않았으면 멈춘다. `intent_record:` 가 가리키는 기록이 없음 · 링크 · 작업 트리 밖 · 종류 다름이면 사유를 말하고 멈춘다. 기록 없이 시작한 일은 지금처럼 간다. 로드맵 폴더가 링크면 폴더 배치 문제라고 말하고 결과물을 고치라고 하지 않는다.
- **AC5** — 확인하지 못한 것을 없다고 하지 않는다. 머지 명령 뒤 PR 을 읽지 못한 때(두 갈래), 로드맵 형식이 깨진 때, git 이 실패한 때(명령 블록 여덟 자리와 스크립트 다섯 자리 `interview_state.py` · `roadmap_draft_entry.py` · `state_path.py` 의 `context-state` 와 `payload_root` · `roadmap_write.py` 의 `git_top`) 각각 확인하지 못했다는 말과 사유가 나온다. 이 자리들이 「git 저장소가 아니다」 나 「작업 트리 밖이다」 라고 하는 것은 git 이 저장소를 찾지 못했다고 답한 때뿐이다. 연결이 깨진 워크트리는 「확인하지 못했다」 쪽이다. git 이 아닌 폴더에서 기록으로 시작하는 길은 지금과 같다. 다른 일의 파일 때문에 「후보에서 뺐다」 는 줄이 나오지 않고, 링크인 후보는 지금처럼 걸러진다.
- **AC6** — `raw_source.py` 는 읽을 수 없는 경로에서 `[raw_source]` 한 줄과 종료 코드 2 로 끝난다. `roadmap_write.py` 의 실패 글은 하지 않은 다른 일을 대지 않는다. `--bundle` 의 거절 글은 받는 종류를 모두 댄다.
- **AC7** — 에픽 묶음의 위험 칸에 같은 위험이 한 번만 나오고 원문의 들여쓰기가 그대로다.
- **AC8** — 은퇴한 이름 일곱 가운데 켜진 것은 모두 알림에 나오고 리뷰는 그대로 돈다. 표의 한 행에 든 이름은 한 줄에 함께 나온다(지금 사전 검사의 꼴). 대신할 길은 은퇴한 이름을 권하지 않는다. 값이 `0` 이면 나오지 않는다. `review_entry.py` 를 부르는 곳이 없다.
- **AC9** — 이 에픽이 맡은 skill · reference · agent · 템플릿 · README 의 글에 뜻을 풀지 않은 원칙 번호가 남지 않는다. README 의 절 제목과 코드 이름은 뺀다. 문서 리뷰어의 보호 문장은 뜻 셋과 끄기 스위치를 모두 댄다. 리뷰어의 도구 제한, 비밀값, 믿지 않는 입력에 관한 문장은 범위가 줄지 않는다.
- **AC10** — 끝난 옛 brief(`interview-brief`)의 구조 검사 · 원문 대조 · 로드맵 상태가 PR 1 앞뒤로 같다. 옛 seed 로 시작한 상태 파일로 이어 가는 판결(`RESUME`)과 원자료 찾기도 같다. 사용자의 말을 모으는 `user_words.py` 가 옛 기록에서 읽는 답과 풀이도 앞뒤로 같다. 옛 seed 로 끝난 brief 의 첫 칸 대조도 돈다.
- **AC11** — 처분표의 모든 행에 끝난 자리(PR 번호 · 닫은 이유 · 받은 곳)가 있다. 고침 · 지움 행이 가리킨 낡은 글은 산 파일에 남지 않는다.
- **AC12** — 지우기 직전에 `main` · 열린 PR · 도는 로드맵 · PR 없이 도는 브랜치에서 지울 함수 · 파일 · 옵션을 부르는 곳을 다시 찾는다. 이 에픽이 같은 PR 에서 함께 걷거나 바꾸는 곳 말고는 없고, 걷은 뒤에는 부르는 곳이 남지 않는다. 다른 일이 아직 쓰는 것은 지우지 않는다. 지우거나 합치거나 줄인 테스트는 사용자가 승인한 표에 있고, 옮기지 못하고 사라진 확인은 `docs/removed-tests.md` 에 있다.
- **AC13** — 새 로드맵의 번호를 `E<숫자>` 로 하라는 문장이 로드맵 잡기 skill 에 있고, 이미 도는 로드맵의 번호는 그대로다.
- **AC14** — 진짜 `## 6. 리뷰 결정` 절이 없는 옛 기록의 닫힌 코드 블록에 심은 결정 줄은 읽히지 않고 사유가 나온다. 닫히지 않은 코드 블록이 제목을 덮는 정직한 기록과, 레포에 있는 옛 기록 23개는 지금처럼 읽힌다.

## 만드는 사람에게 맡기는 것

- 알림과 사유 글의 낱말, 케이스 이름, 커밋 나누기.
- 원칙 번호를 뺀 문장의 글. 위 표의 뜻을 지키면 된다. 곁에 뜻이 이미 있으면 번호만 뺀다.
- PR 2 의 과제 나누기. 처분표의 묶음(README · 글 · 스크립트 · 테스트)을 따르는 것이 쉽다.
- 「고칠 때 행마다 확인」 이라고 적은 삭제 행에서 보안 확인을 찾으면 그 줄은 지우지 않는다.

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C3 | 반영 | `## 의도` — 로드맵 자체에서 끝났다. 이 에픽은 머리의 `roadmap` 이 가리키는 그 로드맵의 일이다 |
| D5 | 반영 | `## 설계` 의 PR 1 · PR 2 — 낡은 글을 지금 동작에 맞춘다 |
| D7 | 반영 | `## 설계` 의 차례와 기다림의 기다리는 규칙 |
| D8 | 반영 | `## 하지 않는 것` · `## 테스트할 자리` 의 끝 문단 |
| D9 | 반영 | `## 방법` — 틀린 정보를 주는 버그가 PR 1 의 앞 커밋이다 |
| D10 | 반영 | `## 설계` 의 PR 1 |
| D11 | 반영 | `## 설계` 의 PR 2 의 원칙 번호 · AC9 |
| D13 | 반영 | `## 의도` 의 다시 대조 · `## 상류 · 하류 연계` 의 앞선 결정 · AC11 · AC12 |
| D14 | 반영 | `## 있는 것 검토` |
| D16 | 반영 | `## 의도` — 이 에픽이 앞단과 문서 리뷰 영역이다 |
| D17 | 반영 | `## 설계` 의 삭제 표 셋 · AC12 |
| D18 | 반영 | `## 상류 · 하류 연계` 의 이슈 — #480 · #487 · #488 · #490 |
| D21 | 반영 | `## 설계` 의 PR 1 의 옛 seed · AC1 |
| D24 | 반영 | `## 의도` — 로드맵으로 나눠 진행하는 여섯째 에픽이다 |
| D25 | 반영 | `## 설계` 의 PR 1 — 코드만 다른 것은 고친다. 승인된 동작을 바꾸는 진입 검사는 물어서 정했다(`## 결정 기록`) |
| D27 | 반영 | `## 설계` 의 차례와 기다림 |
| D29 | 반영 | `## 의도` 의 줄 번호 기준 · `## 설계` 의 차례와 기다림의 기다리는 규칙 |
| D33 | 반영 | `## 목표` · AC11 |
| D35 | 반영 | `## 설계` 의 차례와 기다림의 표 — README 를 고치는 PR 을 기다린다 |
| OQ2 | 반영 | `## 방법` — 해결됨. 피해가 큰 것부터 고친다 |
| OQ4 | 반영 | `## 설계` 의 PR 1 — 해결됨. D10 과 같다 |
| OQ5 | 반영 | `## 설계` 의 PR 2 — 해결됨. D11 과 같다 |
| OQ6 | 반영 | `## 설계` 의 PR 1 · PR 2 — 해결됨. D5 · D25 와 같다 |
| OQ8 | 반영 | `## 설계` 의 삭제 표 셋 — 해결됨. D17 과 같다 |
| OQ9 | 반영 | `## 설계` 의 차례와 기다림 — 해결됨. D7 과 같다 |
| OQ12 | 반영 | `## 설계` 의 PR 1 의 옛 seed — 해결됨. D21 과 같다 |
| RC32 | 반영 | `## 설계` 의 PR 2 의 원칙 번호 — 글과 짝 테스트를 같은 커밋에서 고친다 |
| RC40 | 반영 | `## 하지 않는 것` — `PR` 변수는 고칠 것이 없다 |
| RC49 | 반영 | `## 설계` 의 PR 2 — 번호의 뜻을 적은 문서가 지워졌으므로 뜻을 그 자리에 적는다 |
| RC77 | 반영 | `## 설계` 의 PR 1 의 옛 seed — 미룬 것을 지금 끊는다 |
| RC80 | 반영 | `## 설계` 의 PR 2 의 낡은 글 — `steelman.md` 143행 |
| RC81 | 반영 | `## 설계` 의 PR 1 의 옛 seed 의 거절 · AC1 |
| RC82 | 반영 | `## 설계` 의 PR 1 의 옛 seed 의 걷는 것과 남기는 것 |
| RC95 | 반영 | `## 하지 않는 것` · `## 상류 · 하류 연계` 의 이슈 — #487 에 남긴 이유를 적는다 |
| RC96 | 반영 | `## 설계` 의 차례와 기다림의 표 |
| RC98 | 반영 | `## 설계` 의 PR 1 의 옛 seed 의 옮겨 남길 확인 · AC2 |
| K1 | 반영 | `## 의도` 의 다시 대조 — 처분표의 줄 번호도 고치기 직전에 다시 본다 |
| K2 | 반영 | `## 상류 · 하류 연계` 의 앞선 결정 — 설계를 먼저 봤다 |
| K4 | 반영 | `## 설계` 의 차례와 기다림의 다른 일과의 차례 — PR 없이 도는 브랜치 |
| K7 | 반영 | `## 피할 것` — 조사가 적은 고치는 법을 바꾼 행은 처분표에 바꾼 법이 있다 |
| K8 | 반영 | `## 목표` 의 처분표 — 행마다 끝난 자리를 적는다 |
| K10 | 반영 | `## 피할 것` · `## 설계` 의 PR 2 의 원칙 번호 · AC9 |
| K12 | 반영 | `## 피할 것` · `## 설계` 의 PR 1 의 옛 seed 의 옮겨 남길 확인 · AC2 |
| K13 | 반영 | `## 설계` 의 차례와 기다림의 표 |
| K14 | 반영 | `## 설계` 의 삭제 표 셋 — 먼저 볼 줄과 보안이 섞인 줄을 표시했다 |
| K19 | 반영 | `## 의도` 의 줄 번호 기준 · 처분표 머리 |
| K23 | 반영 | `## 설계` 의 차례와 기다림의 표 — README 를 손으로 견줬다 |
| S1 | 반영 | `## 의도` · `## 하지 않는 것` — 정비만 한다 |
| S2 | 반영 | `## 설계` 의 PR 1 · PR 2 |
| S3 | 반영 | `## 설계` 의 PR 1 |
| S4 | 반영 | `## 설계` 의 PR 2 의 원칙 번호 |
| S6 | 반영 | `## 설계` 의 차례와 기다림 |
| S7 | 반영 | `## 의도` 의 다시 대조 · `## 상류 · 하류 연계` · AC12 |
| S8 | 반영 | `## 있는 것 검토` |
| S10 | 반영 | `## 의도` |
| S11 | 반영 | `## 설계` 의 삭제 표 셋 |
| S12 | 반영 | `## 상류 · 하류 연계` 의 이슈 |
| S17 | 반영 | `## 설계` 의 PR 1 의 옛 seed |
| S20 | 반영 | `## 의도` |
| S22 | 반영 | `## 설계` 의 차례와 기다림 |
| S25 | 반영 | `## 설계` 의 차례와 기다림의 다른 일과의 차례 · `## 하지 않는 것` |
| S27 | 반영 | `## 설계` 의 PR 1 |
| S30 | 반영 | `## 목표` · AC11 |
| S32 | 반영 | `## 설계` 의 차례와 기다림의 표 |
| «survey» | 반영 | 옛 seed 와 `steelman.md` 의 세 근거는 `## 설계` 의 PR 1 의 옛 seed · PR 2. 끄기 변수 질문은 `## 미룸` — E9 가 받는다 |

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 되풀이되는 블록과 규칙 합치기 | 파일을 나누는 일과 함께 해야 한다 | skill 크기 줄이기 E3 · E4 |
| 끄기 변수 표를 읽지 못했을 때의 질문 | 진입 skill 여덟을 한 번에 고친다 | 정비 E9 |
| 코드 블록 안의 제목과 앵커 읽기 가운데 새-3 밖의 것 — 닫히지 않은 코드 블록, `## 2` 의 같은 꼴, HTML 주석 안의 `## 6` | 정직한 기록을 함께 거절하지 않는 규칙이 아직 없다. 위조를 막는 경계와 함께 설계한다 | 이슈 #442 |
| 기본 브랜치를 `repo_defaults.py default-branch --check-remote` 로 찾지 않는 자리 셋 — `merge_prep.py` 의 `current_ends` · `epic-conductor/references/merge-prep.md` 의 「기본 브랜치 합치기」 · `redecompose.md` 의 `default-branch`(26-RC27) | 세 파일 모두 E7 의 경로 예약 안이다 | 정비 E7 |
| `repo_defaults.py` 의 `_toplevel` 이 git 의 거부도 「git 레포가 아니다」 라고 한다 | 이 설계가 적은 고칠 자리 목록 밖이다 | PR 2 — 끝남: `9de3c57a2` · `aa91917b5` |
| git 이 거부한 레포에서 `raw_source.py` 의 `locate_from_state` 가 있는 옛 seed 를 「seed 파일이 없다」 라고 한다 | 고치면 판결과 첫 칸의 라벨이 바뀐다. 앞의 `_toplevel` 줄과 한 뿌리다 | PR 2 — 끝남: `3010b9069` |
| `spec-review/SKILL.md` 의 로드맵 위치 문단 둘이 「로드맵 속 위치를 보일 수 없다」 줄만 「이상 없음」 을 막고 「이웃 에픽의 결정 — 셀 수 없음」 줄은 막지 않는다 | PR 1 의 리뷰에서 나왔다. 설계의 고칠 자리 목록 밖이다 | PR 2 — 끝남: `e89a1f103` |
| `spec_review_bundle.py` 의 `neighbors` 가 위험 번호표만 어긋나고 이웃이 정말 없을 때 「셀 수 없음」 이라 하고, `origin/HEAD` 를 읽지 못할 때는 「없음」 이라 할 수 있다 | 이웃을 세지 못하게 하는 오류와 그렇지 않은 오류를 가르는 기준이 필요하다 | PR 2 — 끝남: `e89a1f103` · `bf6839252` · `8067f8103` · `7bf927ea6`. 이웃 가운데 일부만 읽지 못할 때도 같은 줄에 나오게 한 것은 #593 코드 리뷰의 고침(`0d0ba0a7f` · `ca99671fd`), 읽지 못한 문서 · 브랜치 끝 · 로드맵 사본까지 직접 확인하게 한 것은 재리뷰의 고침(`8ab1289dc` · `b0e9ff417` · `ef9225d13`) |
| AC9 — 맡은 글에 남은 원칙 번호의 뜻 풀기 | 설계가 PR 2 로 나눈 일이다 | PR 2 — 끝남: `fe63af910` · `60d7a8d86` · `256d2bfd8` · `e5d3c8152` · `fcd8cf62a` · `f9468ebd2` |
| AC11 의 둘째 PR 몫 — 처분표의 PR 2 행마다 끝난 자리 적기 | 설계가 PR 2 로 나눈 일이다 | PR 2 — 끝남: 처분표의 끝난 자리 |
| AC13 — 새 로드맵의 번호를 `E<숫자>` 로 하라는 문장 | 설계가 PR 2 로 나눈 일이다 | PR 2 — 끝남: `0291a3497` |
| 지휘 스크립트(`roadmap_status.py` · `conductor_ledger.py` · `team_check.py` 등)가 git 의 거부를 「레포 안이 아니다」 라고 한다 | 지휘 스크립트이고 이 설계가 적은 고칠 자리 목록 밖이다 | 정비 E7 |
| `roadmap_status.py` 의 `find_specs` 가, 로드맵이 경로로 적은 설계문서를 git 이 읽지 못하면 말없이 뺀다(산출물 둘 가운데 하나만 읽지 못할 때도). 묶음으로 찾을 때 쓰는 `Git.grep_files` 도 git grep 이 종료 코드 0 이면 표준 오류를 버려, 다른 문서가 맞으면 읽지 못한 문서를 말없이 뺀다. 설계 리뷰의 이웃 결정(`spec_review_bundle.py`)에서는 둘 다 풀렸고(`8ab1289dc`), 상태 계산 쪽에는 남아 있다(재현함). `find_specs` 는 머리말이 닫히지 않은 설계문서도, `source_intent` 줄이 있어도 그 묶음의 것으로 세지 않아 설계 리뷰에서 「설계문서가 있는 이웃 에픽 없음」 이 된다(재현함) | 지휘 스크립트 셋(`roadmap_status.py` · `gone_specs.py` · `user_words.py`)이 함께 쓴다 | 정비 E7 |
| `roadmap_status.py` 의 `extra_branches` 가 다른 브랜치의 로드맵 사본을 읽지 못하면 말없이 넘겨, 뒤 계획의 브랜치가 남은 에픽을 「머지됨」 으로 센다(재현함 — 부분 클론). 상태 계산은 커밋을 읽지 못한 브랜치 끝도 없는 끝으로 친다(재현함). 설계 리뷰의 이웃 결정에서는 커밋을 읽지 못한 끝을 알린다(`8ab1289dc`). 읽지 못한 로드맵 사본은 이 에픽을 뺀 머지된 에픽 전부와, 상태 계산이 세지 않은 문서가 기본 브랜치에서 읽히는 이웃(team 형식은 의존도 겹침도 없이 함께 갈 수 있는 과제만)에서만 알린다(`b0e9ff417` · `766d6b96a` · `7dbf2007a` · `22a7a3a71` · `a57f2e5fd`). 머지를 알아보지 못한 이웃 가운데 team 형식에서 의존이나 경로 예약 겹침이 있는 것과 옛 형식에서 squash 로 머지됐는데 첫 브랜치가 남은 것은 뒤 계획의 브랜치를 확인하지 않는다(team 형식의 의존과 옛 형식은 재현함, team 형식의 겹침은 코드로만 봄 · `e9f8d466a` 도 같음). 상태 계산의 단계에는 모두 남아 있다. 사본의 형식이 깨져 에픽 블록을 읽지 못하거나 `layout` 이 모르는 값이어도 같은 에픽을 「머지됨」 으로 센다(재현함). 이때는 상태 보기에 깨진 사본 수가 정보 줄로 남을 뿐 설계 리뷰의 이웃 결정에는 나오지 않는다 | 지휘 스크립트이고 단계 계산 전체에 걸린다 | 정비 E7 |
| 머지된 에픽의 origin 끝에 머지된 뒤 더한 결정이 있어도 「머지됨」 이라 하고 기본 브랜치만 읽어, 설계 리뷰의 이웃 결정에서 그 결정이 말없이 빠진다(재현함 — 두 형식 모두) | 브랜치 끝이 기본 브랜치에 다 있는지만 보고 알리면, squash 로 머지한 온전한 레포에서 로컬이 PR 의 끝보다 뒤처졌거나 기본 브랜치를 합친 때마다 헛경고가 난다(재현함). 가르려면 `roadmap_status.py` 의 PR 판정이 필요하다 | 정비 E7 |
| 권한 때문에 열지 못한 참조 파일은 git 이 오류 없이 「없다」 고 답해, 이웃의 브랜치 끝이 없는 것으로 읽힌다(재현함) | 상태 계산과 설계 리뷰가 같은 답을 받는다. 참조를 읽는 길을 함께 정해야 한다 | 정비 E7 |
| 브랜치가 여럿인 이웃 에픽(일부만 머지된 것 포함)은 한 브랜치의 끝만 읽어, 다른 브랜치나 기본 브랜치에만 있는 결정이 빠진다(재현함) | 읽을 끝을 `roadmap_status.py` 가 고른다. 단계 계산 전체에 걸리는 선택이다 | 정비 E7 |
| `roadmap_status.py` 의 `Git.absent` 가 윗폴더의 트리를 읽지 못해도 「없다」 고 답하고 실패를 남기지 않는다 | 지휘 쪽 모듈이다 | 정비 E7 |
| UTF-8 이 아닌 로캘에서 `check_brief.py gate` 와 `ledger_marker.py takeover` 가 글을 내다 죽는다(`takeover` 는 표지를 바꿔 쓴 뒤다). 인자를 latin-1 로 푸는 환경이면 `docreview_state.py log-decision --quote` 가 사용자의 말을 깨진 채 성공으로 적는다 — 그런 환경을 흉내 낸 파이썬에서만 재현했다 | 넘어온 자리 밖이고, 실제로 걸리는 환경이 있는지 아직 모른다 | 정비 E9 |
| git 의 거부를 「레포가 아니다」 라고 하는 나머지 자리 — `merged_pr_range.py` 와 quality-gates · 공용 스크립트(`qg-worktree.sh` 는 코드로만 봤고 재현하지 않았다) | 다른 플러그인과 함께 고칠 일이다 | 정비 E9 |
| 그 밖에 이 PR 이 찾고 고치지 않은 작은 것 — 목록 안의 닫히지 않은 코드 블록에 심은 제목 뒤의 결정 줄을 읽는다 · 설계문서 폴더를 읽지 못하면 `review_intents.py` 가 「설계문서 없음」 이라고 할 수 있다(재현하지 않음) · 세션 id 끝의 줄바꿈을 받는다 · `check_brief.py` 의 `RESOLVED_RE` 를 쓰는 곳이 없고 겹친 `type` 을 통과시킨다 · 진짜 「질문 전체」 절이 없는 옛 기록에 심은 같은 제목을 그 절로 읽는다 · 로드맵 잡기 커밋 블록의 sed 가 고르는 「분해됨」 줄이 다른 두 판독과 다를 수 있다 · 의존 · 겹침 없이 함께 진행 중인 team 에픽은 설계문서가 생기기 전에는 이웃으로 세지 않는다(전부터의 정의) | 설계가 적은 고칠 자리 목록 밖이다 | 정비 E9 |

## 지휘 기록

- spec 승인 · 2026-12-26 · 「승인 — 계획 담당자에게 (Recommended)」
- 코드 블록 안의 `## 6` 을 가르는 규칙이 바뀌었다 · #583 · 「설계」 의 새-3 행과 「있는 것 검토」 는 `section6.fence_spans_in` 으로 구간을 잰다고 적었지만, 목록과 HTML 안의 표시가 그 판정을 뒤집어 쓰지 않는다. 지금은 제목 앞에 코드 블록 표시가 있고 뒤에 닫는 꼴의 줄이 있으면 거절한다.
- `migrate-legacy --seed` 는 git 이 거부하면 옮기지 않고 까닭을 말한다 · 둘째 PR · 사용자 2026-12-27 23:11 「그래」. 「하지 않는 것」 의 「건드리지 않는다」 를 이 버그에만 바꾼다. seed 의 폴더가 있는지 알 수 없을 때도 옮기지 않는다.
- 첫 PR 계획의 `TMPDIR` 줄에서 이 컴퓨터의 전체 경로를 뺐다 · `0db0d974e` · 「하지 않는 것」 의 「끝난 설계 · 계획 문서는 고치지 않는다」 의 예외는 이 줄 하나다. 공개 레포에 이 컴퓨터의 전체 경로를 두지 않기로 한 뒤라(#586) 그 경로만 뺐다.
- 보호 문장에 「결과를 실제로 확인하는 검증」 을 더했다 · #593 · 사용자 2026-12-28 「구절을 하나 더한다(제 추천)」. 옛 Law 2 의 「검증은 load-bearing 인프라, 나중 생각이 아님」 이 승인된 글자에 빠져 있었다. 본문 표의 글자보다 이 줄이 앞선다.
- 옛 진행 기록을 「없다」 고 하던 고침을 `--seed` 없는 `migrate-legacy` 와 `entry` 의 알림까지 넓혔다 · `2ae55718c` · 리더의 지시(2026-12-28, #593 코드 리뷰의 고침). 뿌리가 같다. 사용자의 결정이 아니다.
- 머지된 이웃의 앞선 origin 끝을 알리는 고침은 넣지 않고 정비 E7 로 넘긴다 · #593 · 리더가 정함(2026-12-28). squash 로 머지한 온전한 레포에서 헛경고가 나고, 가르려면 상태 계산의 PR 판정이 필요하다. 사용자의 결정이 아니다.
- 의존도 겹침도 없는 에픽의 뒤 계획 로드맵 사본을 읽지 못한 것을 알리는 고침은 넣지 않고 정비 E7 로 넘긴다 · #593 · 리더가 추천하고 사용자가 「재개하자」 로 이어 가게 했다(2026-12-28). 이 PR 전부터 있던 것이라 한계로 적었다.
- 뒤 계획의 브랜치가 남은 이웃은 머리 줄의 사유만 사실로 바꾸고, 기본 브랜치의 로드맵에 이미 적힌 이름을 빼는 안은 넣지 않는다 · #593 · 리더가 정함(2026-12-28). 이름을 빼면 읽지 않은 결정을 가릴 수 있다. 사용자의 결정이 아니다.
- 의존도 겹침도 없는 에픽의 뒤 계획 로드맵 사본을 읽지 못한 것도 이 PR 에서 알린다 · #593 · `22a7a3a71` · 사용자 2026-12-28 「다시 돌려보낸다」. 이 줄이 위의 「의존도 겹침도 없는 에픽의 뒤 계획 로드맵 사본을 읽지 못한 것을 알리는 고침은 넣지 않고 정비 E7 로 넘긴다」 줄을 바로잡는다. 그 줄은 「재개하자」 를 E7 로 넘기는 것으로 읽었지만 사용자의 뜻이 아니었다.

## 결정 기록

- 2026-12-25 · 사용자 · PR 을 둘로 나눈다(「둘 — 버그와 옛 seed, 글과 테스트 (Recommended)」).
- 2026-12-25 · 사용자 · 설계문서 리뷰의 진입 검사 `review_entry.py` 를 지우고 은퇴한 이름 일곱을 끄기 변수 표로 옮긴다(「이름을 표로 옮기고 지운다 (Recommended)」).
- 2026-12-25 · 사용자 · 옛 seed 로 이미 시작한 일을 이어 가는 길은 끊지 않는다(「이어 가는 길은 남긴다 (Recommended)」).
- 2026-12-25 · 사용자 · 테스트 삭제 표 셋을 승인한다(「표 셋을 한 번에 승인 (Recommended)」).
- 2026-12-26 · 작성자 제안 · 승인 뒤 삭제 표에서 바뀐 것: 이미 지워진 `mock-codex-valid-json.sh` 를 뺐다. `test_seed_trust_boundary.sh` 에서 옮겨 남길 케이스를 하나 더했다. 지우는 것은 늘지 않았다.
- 2026-12-26 · 작성자 제안 · `parse_reading_line` 과 `one_line` 은 남긴다. 표를 만든 뒤 #538 이 둘을 쓰기 시작했다.
- D1.1 · r1 · adopt · 3a029ee9#r1.1 · "그래" — 끝나지 않은 일이 있는 옛 seed 를 경로로 넣으면 이어 갈 후보를 찾지 않고 거절한다. 지금은 찾아서 묻는 길인데, 이 길을 닫는 결정에 사용자 근거도 작성자 제안 표시도 없다.
- D1.2 · r1 · adopt · a51b51d5#r1.1 · "그래" — git 이 다른 이유로 거부한 때에도 명령 블록 여덟 자리가 「git 저장소가 아니다」 라고 계속 단정한다. 수용 기준은 같은 때에 「확인하지 못했다」 는 말이 나오라고 해서 설계와 수용 기준이 서로 어긋난다.
- D2.3 · r2 · adopt · 3a029ee9#r2.1 · "고친다 — 확인을 옮긴다 (Recommended)" — 옛 seed 명령을 지우면서 지금도 사용자의 말을 읽는 함수의 줄바꿈 검증까지 잃는다.
- D2.4 · r2 · adopt · 89a93115#r2.1 · "고친다 — 스크립트 둘도 포함 (Recommended)" — git 이 다른 이유로 거부해도 「git 저장소가 아니다」 라고 단정하는 자리가 스크립트 두 곳에 더 있는데, 설계와 수용 기준은 글 속 명령 블록 여덟 자리와 상태 파일 스크립트 하나만 고친다.
- D3.5 · r3 · adopt · 89a93115#r3.1 · "고친다 — 공통 검사는 예외 (Recommended)" — 옛 seed를 거절하기 전에는 질문이 전혀 없다는 조건이 유지하기로 한 공통 사전 검사와 충돌한다.
- D3.6 · r3 · adopt · 89a93115#r3.2 · "고친다 — 두 곳 더 포함 (Recommended)" — git 이 거부했을 때 틀린 까닭을 대는 스크립트 자리가 둘 더 있는데, 설계는 고치지도 않고 남긴다고 적지도 않았다.
- D3.7 · r3 · reject · cf7cd1c5#r3.1 · "그대로 둔다 — 함께 지운다 (Recommended)" — 로드맵 변환 명령과 함께 지우는 테스트 파일에는 실제 로드맵의 사용자 승인 인용을 지키는 독립적인 검사도 들어 있다.
- D3.8 · r3 · adopt · d38aa9f4#r3.1 · "고친다 — 안내 확인도 옮긴다 (Recommended)" — 은퇴한 스위치 알림을 옮기면서 이미 은퇴한 다른 스위치를 대안으로 권하지 않는다는 확인이 빠진다.
- docreview 계수 — spec-distill-59ec298a/2026-12-24-front-stage-cleanup-design-3b0f63587523b6fa r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-front-stage-cleanup-design-3b0f63587523b6fa r2: advice_new=9 · advice_repeat=1 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-front-stage-cleanup-design-3b0f63587523b6fa r3: advice_new=4 · advice_repeat=3 · mc_preexisting_new=1

### Deferred to plan

| # | 항목 |
|---|---|
| 7b7d0951#r2.1 | 참고(feasibility) #acceptance-criteria — 은퇴한 이름 일곱을 네 행에 넣는 설계로는 여러 이름을 함께 켰을 때 이름마다 한 줄씩 알릴 수 없다. — 고치면: 기존 사전 검사의 행별 출력 규칙을 유지한다. 켜진 이름은 모두 알림에 나타나고 같은 행의 별칭은 한 줄에 함께 나온다고 수용 기준을 고친다. 이름을 하나씩 켠 경우와 같은 행의 별칭을 함께 켠 경우를 모두 확인한다. |
| 10a70e3d#r2.1 | 참고(feasibility) #pr-1-의-버그--적힌-대로-하면-실패하는-글까지 — 작업 트리를 확인하는 기존 함수가 Git 오류를 버리므로 그 함수를 쓰는 진입 검사에서 실패 사유를 전달할 수 없다. — 고치면: state_path.py의 worktree_root가 현재 경로와 참·거짓만 돌려주는 점을 반영해 오류 정보를 얻는 경로를 정한다. 정상적인 저장소 밖 실행과 Git 실행 실패를 구별하고, 기존 호출자의 반환값 계약과 저장소 밖 기록 진입 동작을 유지한다. 로드맵 진입 검사에서도 Git 오류를 저장소 부재로 단정하는 같은 문제를 함께 처리한다. |
| ffdcc216#r2.1 | 참고(data_flow) #pr-1-의-옛-seed--시작하는-길-끊기 — 붙여 넣은 옛 seed의 거절 규칙이 새 요청의 처리 절차보다 뒤에 있어 질문 전에 멈춘다는 보장이 없다. — 고치면: 상태 판결을 받은 직후, 새 요청 처리에 들어가기 전에 붙여 넣은 seed인지 확인한다. 새 요청 판결이면서 입력 머리에 옛 seed 종류가 있으면 즉시 사유를 보이고 멈춘다. 옛 진행 기록을 옮기는 판결의 우선순위는 유지한다. 판결표에도 이 순서를 적는다. |
| 59f64459#r2.1 | 참고(component_relations) #상류--하류-연계 — 옛 기록을 직접 읽는 두 단계와 스크립트가 닫히지 않은 코드 블록 속 결정에 서로 다른 기준을 적용한다. — 고치면: 로드맵 잡기와 이어 가기에도 닫힌 코드 블록 안에 든 리뷰 결정 제목만 거절한다고 적는다. 닫히지 않은 블록이 실제 제목을 덮은 기록은 기존 규칙대로 읽고, 세 경로가 같은 기록에서 같은 결론을 내는지 확인한다. |
| cb964b96#r2.1 | 참고(ambiguity) #pr-1-의-버그--적힌-대로-하면-실패하는-글까지 — git 이 거부한 이유를 숨기는 여덟 자리의 고치는 법이 설계와 처분표에서 서로 다르다. — 고치면: 처분표의 31-RC72 행을 설계의 판별 기준으로 고친다. 55-RC1 행(15행)에도 거절 때 이어 갈 후보를 `candidate:` 줄로 낸다는 것을 더한다. 설계의 이 절에는 두 글이 다르면 설계를 따른다고 한 줄 적는다. |
| 664b3fe2#r2.1 | 참고(ambiguity) #pr-1-의-옛-seed--시작하는-길-끊기 — 링크이거나 작업 트리 밖인 옛 seed 를 거절할 때, 후보를 찾으려고 남기는 함수가 「seed 를 없음으로 적는다」 는 하지 않는 일을 함께 알린다. — 고치면: 거절 갈래는 글을 내지 않는 `tree_rel` 로 상대 경로를 얻어 후보를 찾고, 얻지 못하면 후보 없이 `REJECT` 줄만 낸다고 적는다. `seed_value` 는 `migrate-legacy` 만 쓴다. |
| a86f8ade#r2.1 | 참고(approaches_comparison) #있는-것-검토 — 기본 브랜치 조회 명령을 바꿀 때 원격 기준으로 로컬 커밋 수를 계속 정확히 세는지 확인할 기준이 없다. — 고치면: 기존 명령은 원격 참조 전체를 돌려주고 채택한 명령은 짧은 브랜치 이름을 돌려준다는 차이를 적는다. 짧은 이름으로 원격 참조를 구성해 비교하고, 로컬 기본 브랜치와 원격 기본 브랜치가 서로 다른 경우에도 원격 기준의 커밋 수를 보이며 조회 실패 시에는 확인하지 못했다고 보이는 것을 통과 기준으로 둔다. |
| d1e88bad#r2.1 | 참고(testing) #테스트할-자리 — 상태 파일 스크립트의 진입 판결을 재는 행에, 수용 기준이 요구하는 두 동작(git 이 실패한 때 · 다른 일의 파일이 있는 때)이 빠져 있다. — 고치면: 그 행의 잡는 것에 「git 이 거부함(확인하지 못했다와 git 의 말) · 짝으로 git 이 아닌 폴더의 기록은 지금처럼 진입 · 이름 꼴이 다른 다른 일의 상태 파일(알림 줄 없음)」 을 더한다. |
| f9bb5832#r2.1 | 참고(ambiguity) #하지-않는-것 — 옛 상태를 옮기는 문서를 건드리지 않는다는 범위와 그 문서의 상태 칸을 빼겠다는 처분이 충돌한다. — 고치면: 옛 상태의 이월 동작과 기존 데이터 보존 규칙은 유지한다고 범위를 명시한다. 상태 이월 문서에서 원칙 번호와 낡은 시점 표현은 고치되, trivia_escape_armed는 설명 예시에서만 뺄지 실제 상태에서도 지울지 구분해 처분표에 적는다. |
| 4537b5ab#r3.1 | 참고(data_flow) #pr-1-의-버그--적힌-대로-하면-실패하는-글까지 — 첫 질문 전에 조사 agent를 띄우지 못하면 그 이유를 적을 상태 파일이 아직 없는 경우가 있다. — 고치면: 상태 파일이 있으면 즉시 대기 줄에 적는다. 아직 없으면 첫 라운드 기록과 함께 대화에 보관하고 상태 파일을 만들 때 옮긴다. 마무리에서는 해당 조사 실패 줄이 있을 때만 새로 만들지 않는다. 맨 글로 시작해 첫 질문 전에 조사를 띄우지 못한 경우도 검증한다. |
| f12d88ee#r3.1 | 참고(feasibility) #pr-1-의-옛-seed--시작하는-길-끊기 — 다른 작업 트리에 있는 seed를 거절하면서 지금 작업 트리에서는 이어 갈 수 없는 상태 파일을 후보로 안내할 수 있다. — 고치면: `tree_rel`은 seed가 속한 작업 트리를 기준으로 경로를 검사한다. 후보를 찾기 전에 호출한 작업 트리와 seed의 작업 트리도 대조한다. 서로 다르면 후보를 내지 않고 해당 작업 트리에서 다시 부르는 방법을 안내한다. 같은 작업 트리의 후보는 상태 파일 경로로 다시 불러 실제로 이어지는지 확인한다. |
| 806d3dc8#r3.1 | 참고(handoff_incomplete) #pr-2--원칙-번호--낡은-글--테스트 — brief 검사기의 상태 파일 의존을 확인하는 두 테스트를 합칠 때 한쪽에만 있는 검사 대상이 빠졌다. — 고치면: 남기는 테스트가 이미 확인하는 `user_statements`, `.state.md`, `state_path`에 삭제 쪽만 확인하는 `state.local.md`와 `state-root`를 더한 뒤 합친다고 적는다. |
| 441f0002#r3.1 | 참고(handoff_incomplete) #차례와-기다림 — 첫 PR 의 과제 차례에 새로 고치기로 한 `state_path.py` 가 없고, `spec-review` 의 커밋 블록을 어느 과제에서 고치는지도 없다. — 고치면: 과제 1 에 `state_path.py`(실패의 종류와 git 의 말을 주는 함수 · 358–360행)와 `test_state_path.sh` 를 더하고, 다른 스크립트보다 먼저 한다고 적는다. 과제 6 에 `spec-review/SKILL.md` 900행의 `rev-parse` 와 `test_spec_review_commit_fence.sh` 를 더한다. |
