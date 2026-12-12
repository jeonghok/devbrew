---
name: drop-writing-guideline
type: design
created_at: 2026-12-10
source_intent: docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E3.md
roadmap: docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 공통 글쓰기 규칙 걷기 · Design

진입 skill 마다 맨 앞에 실리던 「사람에게 쓰는 글」 규칙 11줄과 그것을 싣는 장치를 지운다. 모델이 사용자에게 어떻게 말할지는 Claude Code 기본 지침에 맡긴다. 걷어낸 자리에 새 문장이나 장치를 넣지 않는다.

## Context / Why

- 사용자가 2026-12-09 에 방향을 정했다. 모델이 사용자에게 말하는 방식을 정하는 devbrew 의 지침과 장치를 다 걷어내고 Claude Code 기본 지침에 맡긴다. 걷어내는 일이지 새 문장이나 규칙을 더하는 일이 아니다.
- 지금 구조(기본 브랜치 2faad7c8e 에서 읽음):
  - 규칙 원본은 `shared/style/plain-language.md` 하나다(11줄 — 제목 1 · 적용 범위 1 · 규칙 7 · 예시 2).
  - 플러그인 셋(spec-distill · quality-gates · project-init)이 `references/plain-language.md` 심볼릭 링크로 가져간다.
  - 진입 skill 의 사전 검사 줄이 `shared/entry/entry_preflight.py` 를 돌리고, 그 스크립트가 규칙 글 전체를 낸 다음 감시줄(`[devbrew-entry] …`)과 켜진 끄기 변수 줄(`[devbrew-switch] …`)을 낸다. 규칙을 읽지 못하면 그 자리에 `[devbrew-guideline] …` 알림 한 줄을 낸다.
  - 그래서 진입 skill 아홉 개의 글 맨 앞에 규칙 11줄이 실린다. 본문에서 그 규칙을 가리키는 문장은 skill 셋과 reference 넷에 있다.
- 감시줄과 끄기 변수 줄은 규칙과 별개다. 감시줄은 진입 단계가 읽는 줄이고, 끄기 변수 줄은 보안 컨트롤이다. 이 둘은 글자도 동작도 그대로 둔다.

## Goals

- 진입 skill 을 부르면 글쓰기 규칙 없이 본문이 나온다. 사전 검사 출력의 첫 줄이 감시줄이다.
- 규칙 파일 · 링크 · 싣는 코드 · 그것을 가리키는 문장 · 그것을 글자로 확인하는 테스트가 한 PR 에서 함께 사라진다.
- `CLAUDE.md` 가 새 방향을 한 줄로 적어, 같은 종류의 규칙이 다시 들어오지 않게 한다.

## Non-goals

- 걷어낸 자리에 새 지침 문장 · 새 파일 · 새 장치를 넣는 것.
- 고를 근거를 싣는 자리를 정하는 지침(2026-12-09 에 접었다).
- skill 본문에 따로 서 있는 화면 글 지시를 걷는 것 — E4 와 E8 – E11 의 몫이다. 이 에픽은 **이 규칙을 가리키는 구절**만 걷는다.
- 측정 도구(`tools/plain-language/`)를 통째로 정리하는 것 — E7 의 몫이다. 이 에픽은 규칙 파일을 읽는 부분만 고친다.
- 리뷰어 역할 파일(`plugins/*/agents/**` · `shared/docreview/agents/**`)의 문장 — 따로 갈라 승인받는 절차가 있다(묶음 S29). 건드리지 않는다.

## Anti-goals

- 감시줄 · 끄기 변수 줄의 글자나 동작이 달라지는 것. 끄기 변수는 보안 컨트롤이다.
- 규칙이 다른 이름으로 남는 것 — 넘김 프롬프트에 풀어 쓴 사본(「번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에」)이 남으면 규칙은 지운 것이 아니다.
- 승인된 표에 없는 테스트를 지우는 것.

## Constraints

- 스크립트가 글자로 읽는 줄은 건드리지 않는다(묶음 D14). 감시줄 · 끄기 변수 줄 · 진입 단계의 판독 표가 그렇다.
- 진입 단계의 「계속할까?」 질문(끄던 변수가 더 듣지 않을 때)은 질문 문장 · 선택지 이름 · 「추천을 달지 않는다」 구절을 글자 그대로 둔다.
- 테스트는 §5 의 표대로만 지우고 고친다. 구현 중 표에 없는 삭제가 필요해지면 멈추고 사용자에게 묻는다. 표의 줄 번호는 기본 브랜치 2faad7c8e 의 것이다 — 구현 때는 케이스 이름과 글자로 찾는다.
- 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 테스트를 새로 더하지 않는다.
- `entry_preflight.py` 는 어떤 실패에도 종료 코드 0 을 낸다. 이 성질은 그대로다.
- 판: 규칙 파일을 링크로 싣던 플러그인 셋은 설치본이 바뀌므로 판을 올린다. 머지 전에 기본 브랜치를 합쳐 다시 센다.

## Approaches

- **가 — 한 PR 로 함께 걷는다(고름).** 규칙 파일 · 링크 · 싣는 코드를 지우고, 가리키는 구절과 테스트를 같은 PR 에서 정리한다.
- **나 — 나눠서 걷는다.** 먼저 파일을 비우고 다음 PR 에서 코드를 지운다. 중간 상태에서 빈 규칙을 싣는 코드와 깨진 테스트가 남는다. 얻는 것이 없다.
- **다 — 한 줄만 남긴다.** 「안쪽 번호 · 용어는 풀어 쓴다」 한 줄만 남긴다. 한 줄 때문에 파일 · 링크 · 싣는 코드 · 테스트가 모두 남고, 줄이 다시 늘어날 자리가 된다.

사용자가 2026-12-10 에 「전부 걷는다」 를 골랐다(다를 기각). 가와 나 가운데서는 작성자가 가를 골라 알렸다 — 나에는 이점이 없다.

## 설계

### §1 지우는 것

- `shared/style/plain-language.md` — 지우면 `shared/style/` 폴더도 빈다(폴더째 없어진다).
- `plugins/spec-distill/references/plain-language.md` · `plugins/quality-gates/references/plain-language.md` · `plugins/project-init/references/plain-language.md` — 심볼릭 링크 셋.
- `shared/tests/test_plain_language_block.sh` — §5.
- 링크를 지우면 `plugins/project-init/references/` 폴더가 빈다(폴더째 없어진다). 그 폴더를 요구하는 확인은 없다.

규칙 11줄이 하던 말과, 지운 뒤 그 일이 어디에 남는지:

| 규칙 줄 | 지운 뒤 |
|---|---|
| 처음 보는 사람이 이해하게 · 번호 · 해시는 풀어 쓴다 | 기본 지침에 맡긴다. 스크립트가 내는 안쪽 번호가 화면에 그대로 나오는지는 E7 이 실제 화면으로 확인한다 |
| 첫 줄에 상태 · 끝에 할 일 | 기본 지침에 맡긴다 |
| 질문 하나에 결정 하나 · 질문 창만 보고 고를 수 있게 | 질문 도구의 정의가 같은 말을 한다 |
| 한쪽을 권할 때 그쪽만 좋게 쓰지 않는다(E2 가 넣음) | **사라진다.** 받는 자리가 없다 — 아래 「작성자가 짚는 것」 |
| 긴 산문 대신 제목 · 목록(E5 가 고침) | 기본 지침에 맡긴다 |
| 알 필요 없는 글은 쓰지 않는다 · 확인 못 한 것은 따로 쓴다 | 기본 지침에 맡긴다. 자리마다 「그대로 보인다」 고 적은 skill 본문의 지시는 남는다(E8 – E11 이 자리별로 본다) |
| 판정 · 공시 줄은 스크립트가 낸 그대로 | skill 본문이 자리마다 적어 둔 지시가 남는다(예: 진입 단계의 끄기 변수 줄) |
| 대화 언어로 쓴다 | 기본 지침에 맡긴다 |

**작성자가 짚는 것.** 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다」 는 묶음의 위험 K1(추천 쪽 설명이 추천을 따를 확률을 올린다)의 대응으로 E2 가 넣은 문장이다. 규칙 파일과 함께 사라지고 다른 자리로 옮기지 않는다 — 옮기면 새 지침 문장을 더하는 일이 된다. 실제로 한쪽만 좋게 쓰는지는 E7 이 화면을 뽑아 볼 때 함께 본다.

### §2 사전 검사 스크립트

`shared/entry/entry_preflight.py`(플러그인 셋의 `scripts/entry_preflight.py` 는 이 파일의 링크라 따라 바뀐다):

- 지운다: `GUIDE_PREFIX` · `MAX_GUIDE_BYTES` · `GuideError` · `guide_path` · `read_guide` · `guide_unreadable_line` · `_guide_text`.
- `main`: `guide = _guide_text(argv)` 줄을 지우고, 출력에서 `guide +` 를 뺀다. 출력은 감시줄 한 줄과 켜진 끄기 변수 줄들이다.
- 머리 주석: 「공통 지침 글 전체 다음에」 와 「공통 지침(`references/plain-language.md`)」 · 「지침을 읽지 못하면 그 자리에 알림 한 줄을 낸다」 를 걷어 사실대로 적는다.
- 그대로: `sentinel` · `read_table` · `switch_lines` · `TableError` · `table_path` · `_extra_lines` · 종료 코드 0 보장 · stdout 을 devnull 로 돌리는 안전망.

### §3 문서의 글자

| 자리 | 전 | 후 |
|---|---|---|
| `CLAUDE.md` `## 글` 둘째 줄 | 「플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다.」 | 「모델이 사용자에게 말하는 방식(글의 모양 · 순서 · 낱말 · 길이)은 플러그인이 정하지 않고 Claude Code 기본 지침에 맡긴다. skill · 스크립트에 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 보안 · 동의를 묻는 질문과 스크립트가 글자로 읽는 이름 · 줄은 여기에 들지 않는다.」 (사용자 승인 2026-12-10) |
| `docs/plugin-authoring.md` 트리의 `plain-language.md` 줄 | 「│   └── plain-language.md     # 진입 skill 이 있으면 둔다 — …」 | 줄을 지운다 |
| `shared/README.md` 의 `style/` 행 | 표 한 행 | 행을 지운다 |
| 플러그인 README 셋의 전제 조건(spec-distill · quality-gates · project-init — 같은 글) | 「- **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다. skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 지침이 실리지 않고, 진입 skill 은 사전 검사를 하지 못해 멈춘다.」 | 「- **skill 의 셸 실행** — skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 진입 skill 이 사전 검사를 하지 못해 멈춘다.」 |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md` `## 보이기` | 「사람에게 쓰는 글은 위 쉬운 말 규칙을 따른다. 지휘자가 정할 질문 …」 | 첫 문장을 뺀다 — 「지휘자가 정할 질문 …」 으로 시작한다 |
| 같은 문단 | 「… 을 따른다 — 위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며, 지휘 소식(…)은 그 메시지에 얹지 않고 따로 된 메시지로 보인다.」 | 「… 을 따른다 — 지휘 소식(…)은 그 메시지에 얹지 않고 따로 된 메시지로 보인다.」 |
| `plugins/spec-distill/skills/spec-review/SKILL.md` 의 다음 세션 줄 | 「… 사용자에게 보인다. 사람에게 쓰는 글 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에, 첫 줄에 상태, 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다))을 지킨다. superpowers 의 …」 | 그 한 문장을 뺀다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md` 이해글 문단 | 「… 이미지·HTML 태그를 쓰지 않는다(외부로 새는 길이다). `## 사람에게 쓰는 글` 을 따르되 아래 네 줄 형식이 먼저다.」 | 끝 문장을 뺀다 — 다음 줄이 이미 「형식(아래 네 줄을 줄머리 공백 없이):」 으로 형식을 정한다 |
| `plugins/quality-gates/references/e2e.md` | 「- 질문 본문 · 선택지의 `label` · `description` 은 SKILL.md `## 사람에게 쓰는 글` 을 따른다. 부팅 명령은 글자 그대로 둔다.」 | 「- 부팅 명령은 글자 그대로 둔다.」 |
| `plugins/spec-distill/references/brief-handoff.md` `## brainstorming 지시` | 「- 사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지키고, 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 | 「- 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 |
| 같은 파일 `## 공통 지시` | 「- 사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지킨다.」 | 줄을 지운다 |
| `plugins/spec-distill/references/epic-handoff.md` 의 넘김 줄 둘 | 「… 사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지키고, 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 | 「… 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 |
| `plugins/spec-distill/references/conductor-dispatch.md` `## 사람 자리` | 「… 질문만 봐도 결정할 수 있게 묻는다(지휘자 skill 의 쉬운 말 규칙 블록). 선택지는 …」 | 괄호를 뺀다 |

- 표의 「후」 는 구절을 빼는 것뿐이다. 남는 문장의 다른 낱말은 고치지 않는다.
- `e2e.md` 의 「부팅 명령은 글자 그대로 둔다」 는 e2e 실행 승인 질문의 조건이라 남긴다.
- **이 에픽이 걷지 않고 남기는 인용 하나.** `shared/docreview/references/reviewing-document.md` 의 「줄일 때의 규칙 넷」 문단이 규칙 파일의 문장 「스크립트·subagent 가 낸 원문은 고치지 않는다」 를 인용해 그 예외를 정하고, `plugins/spec-distill/tests/test_ask_material_wiring.sh` 가 그 인용을 글자로 확인한다. 「원문 그대로 보이기」 를 걷는 E4 의 계획에 이 인용을 걷는 항목이 이미 있어 E4 에 맡긴다(사용자 2026-12-12). E4 가 머지될 때까지 그 문서에 지운 규칙의 문장이 한 줄 남는다 — AC5 가 찾는 다섯 글자에는 걸리지 않는다. 인용 뒤의 규칙 넷은 건드리지 않는다.
- 줄 번호를 적지 않았다 — 기본 브랜치가 자주 움직여 구현 때 글자로 찾는다. 표의 「전」 글자는 그 파일에 한 번씩만 있다(`epic-handoff.md` 는 두 번 — 둘 다 고친다. `brief-handoff.md` 의 구절은 두 줄에 한 번씩이다).

### §4 측정 도구

`tools/plain-language/token_boundary.py` 는 기준 커밋과 지금의 skill 글을 견주어 앞 5,000토큰 경계 밖으로 밀려난 절을 재는 도구다. `main` 이 규칙 파일을 읽어 그 글의 근사 토큰 수를 한 줄 내는데, 규칙 파일이 없어지면 거기서 죽는다. 나머지(두 시점의 skill 을 견주는 일)는 규칙 파일 없이 돈다. `toks` · `boundary` 함수는 quality-gates 테스트 하나도 가져다 쓴다(§5).

- `token_boundary.py`: 규칙 파일을 읽는 줄과 그 토큰 수를 내는 줄, 둘만 뺀다. `--base` 로 두 시점을 견주는 기능 · `toks` · `boundary` · 나머지 함수는 그대로 둔다. 머리 주석의 「규칙 블록 때문에」 는 사실대로 고친다(사용자 2026-12-12 — 설계 초안은 함수만 남기고 `main` 을 지운다고 적었다).
- `tools/plain-language/README.md`: `token_boundary.py` 항목의 「규칙 블록 때문에」 를 같은 뜻으로 고친다.
- 이 도구를 남길지 없앨지와 나머지(`measure_output.py` · `measure_questions.py` · `window_phrases.txt` · 시험 둘)는 E7 이 정리한다.

### §5 테스트

`docs/testing.md` 의 「지우기 · 합치기 · 줄이기의 승인과 기록」 대로 다섯 칸 표로 적는다. 판정 칸의 「첫째 줄」 은 「값 대비 비용」 의 첫째 줄(지키는 것을 댈 수 없다)이다 — 여기서는 지키던 대상이 이 PR 로 없어진다. PR 본문에 이 표를 그대로 싣는다.

**지우는 확인**

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `shared/tests/test_plain_language_block.sh` — 파일 전체(단언 열) | 첫째 줄(규칙 파일의 문장 다섯) · 나머지 다섯은 사용자가 2026-12-10 에 함께 지우기로 정함 | 규칙 파일의 문장 다섯(예외 문장 · 순서 줄 · 「이상 없음」 줄 · 옛 꼬리 둘의 부재) / skill 본문에 옛 꼬리 「끝에 할 일 하나)」 가 없는 것 · spec-review 와 `redecompose.md` 의 새 꼬리 | 없음 — 이 파일의 `# Ruling` 주석 셋이 「다른 테스트가 물지 않는다」 고 적었고, 꼬리를 무는 다른 테스트를 찾지 못했다 | 없음 |
| `shared/tests/test_entry_preflight.sh` — `test_repo_guide_matches_canonical` · `test_guide_first` · `test_guide_no_trailing_newline` · `test_guide_unreadable`(읽지 못하는 여섯 경우와 16 KiB 경계 하나) · 지침 픽스처 · `# guards:` 와 `--emit-scanned` 의 규칙 파일 항목 | 첫째 줄 | 지침이 원본과 같게 실리는 것 · 지침 → 감시줄 → 끄기 변수 줄의 순서 · 지침을 못 읽으면 알림 한 줄을 내고 종료 코드 0 인 것 | 해당 없음(대상이 없어진다) | 섞였다. 이 파일의 끄기 변수 확인(깨끗한 환경 39–55행 · `test_lines_by_state` 218–234행 · `test_alias` 280행부터 끝)은 보안 갈래이고 지우지 않는다. 지우는 케이스 안의 「지침을 못 읽어도 끄기 변수 줄은 그대로」 단언(258 · 276행)은 그 조건(지침 읽기 실패)이 없어져 함께 사라진다 |
| `shared/tests/test_window_phrases.sh` — 양의 짝 단언 하나(56행 — 규칙 파일에 「추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다.」) · 목록의 규칙 파일 항목(`# guards:` · `RULE` · 목록 도출 두 갈래) | 첫째 줄 | 규칙 파일에 그 문장이 있는 것 | 없음 — 그 줄의 `# Ruling` 이 같은 문장을 물던 다른 확인은 #391 이 지웠다고 적었다 | 없음 |
| `plugins/spec-distill/tests/test_stale_terms.sh` — V15 의 이름 든 파일 셋 가운데 규칙 파일 항목(단언 하나) | 첫째 줄 | `/compact` 권유가 없는지 보는 검사의 대상에 규칙 파일이 드는 것 | 해당 없음 | 없음 |
| `plugins/spec-distill/tests/test_epic_conductor_skill.sh` — 「보이기」 필수 구절 다섯 가운데 「위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며」 | 첫째 줄 | 그 구절이 지휘자 skill 에 있는 것 | 없음 — 바로 위 `# Ruling` 이 다른 테스트가 물지 않는다고 적었다 | 없음 |
| `plugins/spec-distill/tests/test_end_gates.sh` — 「다른 다음 단계의 줄」 문단의 부재 목록 넷 가운데 「사람에게 쓰는 글의 낱말 규칙(…)을 지킨다.」 | 첫째 줄 | 그 문장이 그 문단에 글자로 실리지 않는 것(지시 파일에만 사는 것) | `test_review_handoff_order.sh` 의 공통 지시 대조를 열어 봤다 — 그 문장이 지시 파일에서도 없어져 짝이 함께 없어진다 | 없음 |
| `plugins/spec-distill/tests/test_review_handoff_order.sh` — 공통 지시 기대 문장 넷 가운데 넷째(「…낱말 규칙…을 지킨다.」). 「네 문장」 이 「세 문장」 이 된다 | 첫째 줄 | 공통 지시 절이 그 문장을 싣는 것 | 위 줄과 같다 | 없음 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` — 「낱말 규칙」 단언 넷(finishing.md 에 0 · 지시 파일에 두 줄 · 절마다 하나씩)과 「사람에게 쓰는 글 규칙」 단언 셋(spec-review 의 다음 세션 줄에 한 번 · 인용 줄 한 곳 · 줄 하나) | 첫째 줄 | 넘김 지시와 다음 세션 줄이 규칙 유지 문장을 싣는 것 | 해당 없음 | 없음 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` 와 `plugins/spec-distill/tests/test_epic_handoff.sh` — 넘김 줄에 옛 문구 「첫 줄에 상태, 끝에 할 일 하나」 가 없는지 보는 확인 하나씩(앞 파일은 단언 하나, 뒤 파일은 옛 문구 셋 가운데 그 항목) | 첫째 줄 — 그 문구는 지우는 규칙에서 나온 것이고 양성 짝(지시 파일의 규칙 문장 단언)이 위 줄에서 함께 없어진다. 사용자가 2026-12-12 에 함께 지우기로 정함 | 넘김 줄에 옛 글쓰기 순서 문구가 돌아오지 않는 것 | 없음 — 두 파일의 그 줄을 열어 봤다. 양성 짝은 이 표의 `test_plain_gate_templates.sh` 줄이 지운다 | 없음 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` 와 `plugins/spec-distill/tests/test_framing_review_contract.sh` — 규칙 파일의 옛 문구 「따로 정한 자리」 가 없는지 보는 확인 하나씩(앞 파일은 「규칙 블록의 「따로 정한 자리」」 가 intent-sync 의 리뷰 문서에 없는지, 뒤 파일은 저자 편집 공시 절에 「따로 정한 자리」 가 없는지) | 첫째 줄 — 그 문구는 지우는 규칙 파일의 적용 범위 줄에서 나온 것이다. 사용자가 2026-12-12 에 함께 지우기로 정함 | 규칙의 옛 예외 문구가 그 두 글에 돌아오지 않는 것 | 두 파일의 그 줄을 열어 봤다 — 바로 옆에서 실제 공시 문장과 실행 줄을 확인하는 단언(양성 짝)은 남는다 | 없음 |
| `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` — `shared/README.md` 의 `style/` 행을 읽는 단언 둘(「사본 수 숫자가 없다」 · 「링크로 싣는다고 말한다」) | 첫째 줄 | 그 행이 사본 수를 적지 않고 링크로 싣는다고 말하는 것 | 해당 없음(그 행이 없어진다) | 없음 — 이 두 단언은 문서 문장 확인이다 |

**지우지 않고 고치는 확인**

| 테스트 | 무엇을 고치나 | 보안 확인인가 |
|---|---|---|
| `shared/tests/test_entry_preflight.sh` 의 도우미 `cut_guide` | 감시줄 앞의 지침을 떼던 도우미다. 「출력의 첫 줄이 감시줄이다」 를 보는 것으로 바꾼다 — 도우미가 하던 확인 둘(감시줄이 있다 · 감시줄 앞에 끄기 변수 줄이 새지 않는다)이 그대로 남는다 | 뒤쪽 확인이 보안 갈래다. 남는다 |
| `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` 의 5,000토큰 케이스 | 끄는 스위치 목록 절이 압축 뒤 다시 붙는 앞부분 안에 있어야 한다는 조건은 규칙과 상관없다. 규칙 글 대신 감시줄 한 줄만 끼워 같은 경계를 잰다 | 보안 갈래(끄는 스위치가 읽히는가). 남는다 |
| `plugins/spec-distill/tests/test_epic_handoff.sh` 의 넘김 줄 구절 | 기대 글자를 §3 의 「후」 로 맞춘다 — 「메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 | 아니다 |
| `plugins/spec-distill/tests/test_review_handoff_order.sh` 의 brainstorming 지시 열아홉째 문장 | 같은 글자로 맞춘다. 문장 수 열아홉과 낱말 대조(「메시지 모양」)는 그대로다 | 아니다 |

**주석만 고치는 것(단언은 그대로)**

- `shared/tests/test_skill_reference_pointers.sh` — 규칙 파일을 예로 든 주석. 사전 검사 스크립트가 `references` 의 파일을 이름으로 읽으면 주인으로 치는 갈래는 지금 규칙 파일 링크만 지나간다. 걷은 뒤에는 지나가는 파일이 없지만 갈래는 지우지 않는다 — 지우면 표에 없는 삭제다.
- `plugins/spec-distill/tests/test_stage_words.sh` · `plugins/spec-distill/tests/test_roadmap_write.sh` — 규칙 파일을 말하는 주석 한 줄씩.

지운 확인은 다른 테스트로 옮겨지지 않으므로 `docs/removed-tests.md` 에 그 파일의 줄 꼴대로 적는다.

### §6 판

| 플러그인 | 기본 브랜치(2faad7c8e) | 이 PR |
|---|---|---|
| spec-distill | 12.14.0 | 마이너 하나 위 |
| quality-gates | 19.5.0 | 마이너 하나 위 |
| project-init | 6.2.0 | 마이너 하나 위 |

숫자는 머지 시점의 기본 브랜치에서 센다. 셋 다 CHANGELOG 에 적는다 — 진입 skill 이 더는 글쓰기 규칙을 싣지 않는다는 것과 `[devbrew-guideline]` 알림이 없어졌다는 것.

## 테스트할 자리

새 테스트 파일은 없다. 있는 확인 넷을 고친다(§5 의 「지우지 않고 고치는 확인」 과 같은 넷이다).

| 자리(바깥에서 부르는 경계) | 확인할 동작 | 잡는 것과 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 사전 검사 스크립트의 출력 | 출력의 첫 줄이 감시줄이다 | 규칙이 다시 실리거나 끄기 변수 줄이 감시줄 앞으로 새면 잡는다. 감시줄 뒤에 끼는 글은 다른 케이스의 등호 단언이 잡는다 | `shared/tests/test_entry_preflight.sh` |
| artifact-critique skill 글(사전 검사 줄 자리에 감시줄을 끼운 것) | 끄는 스위치 목록 절이 앞 5,000토큰 안에서 시작한다 | 그 절이 뒤로 밀리면 잡는다. 근사 토큰 수라 경계 가까이의 작은 차이는 못 잡는다 | `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` |
| 에픽 넘김 줄 | 줄에 「메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」 가 있다 | 그 문장이 빠지면 잡는다. 규칙 구절이 돌아와도 못 잡는다(그 확인은 두지 않는다) | `plugins/spec-distill/tests/test_epic_handoff.sh` |
| 넘김 지시 파일의 brainstorming 지시 절 | 문장이 열아홉이고 열아홉째가 「메시지 모양」 을 싣는다 | 문장이 빠지거나 차례가 바뀌거나 더해지면 잡는다 | `plugins/spec-distill/tests/test_review_handoff_order.sh` |

두지 않는 확인:

- `CLAUDE.md` 의 새 줄 글자를 무는 확인.
- 「규칙 파일이 없다」 를 따로 무는 확인 — 링크와 싣는 코드가 없으면 파일이 돌아와도 실리지 않는다.

## 묶음과 달라진 것

- **남길 줄은 없다.** 묶음은 「남길 줄이 있는지는 설계에서 사용자가 정한다」 고 열어 두었다. 사용자가 2026-12-10 에 전부 걷기로 정했다.
- **README 의 전제 조건 문장은 줄이되 지우지 않는다.** 묶음 S27 은 「셸 실행을 꺼 둔 환경에서는 공통 지침이 실리지 않는다」 를 밝히라고 했다. 실릴 지침이 없어져 그 부분은 걷고, 「진입 skill 이 멈춘다」 는 사실이라 남긴다.
- **넘김 프롬프트에 풀어 쓴 규칙도 걷는다.** `brief-handoff.md` · `epic-handoff.md` · spec-review 의 다음 세션 줄은 규칙 파일을 가리키면서 그 내용을 괄호로 풀어 적었다. 가리키는 구절로 보고 이 에픽에서 걷는다.

## 있는 것 검토

찾은 곳: 기본 브랜치의 `shared/` · 플러그인 셋 · `tools/` · 루트 문서(2026-12-10 읽는 담당자 하나 + 작성자가 문장을 다시 뽑아 확인). 로드맵 폴더의 `inventory/`(2026-12-09 전수 조사)도 읽었다. 레포 밖은 찾지 않았다 — 지우는 일이라 들일 바깥 것이 없다.

| 있는 것 | 쓰는가 | 맞는 곳 | 이유 |
|---|---|---|---|
| Claude Code 기본 지침 가운데 규칙과 같은 말을 하는 것 — 질문 도구의 정의(질문 창만 보고 고를 수 있게 · 선택지 설명 칸의 뜻) | 기댄다 | §1 | 원본 brief 의 2026-11-29 한 세션 관찰이다. 묶음 C16 — 네이티브가 이미 하는 것은 다시 만들지 않는다. 그 뒤 다시 확인하지는 않았다(확인 못 함 — 판과 설정에 따라 다를 수 있다) |
| Claude Code 기본 지침에 없다고 관찰된 것 — 글 순서(첫 줄 상태 · 끝에 할 일) · 안쪽 번호 가리기 · 서식 · 「이상 없음」 한 줄 · 대화 언어 | 기대지 않는다 — 대신할 것 없이 걷는다 | §1 | 같은 관찰(원본 brief)이 기본 지시에 들어 있지 않았다고 적었다. 겹쳐서 걷는 것이 아니라 사용자의 2026-12-09 방향(플러그인이 말하는 방식을 정하지 않는다)으로 걷는다. 걷은 뒤 무엇이 달라지는지는 E7 이 본다 |
| 사전 검사 스크립트의 감시줄 · 끄기 변수 줄 | 쓴다 — 그대로 | §2 | 규칙과 별개의 장치다. 진입 단계와 훅이 읽는다 |
| `token_boundary.py`(두 시점 비교 · `toks` · `boundary`) | 쓴다 — 규칙 파일을 읽는 두 줄만 빼고 그대로 | §4 | 끄는 스위치 목록의 자리를 재는 테스트가 함수를 쓰고, 비교 기능은 규칙 파일 없이 돈다 |
| 끄는 스위치 목록의 5,000토큰 확인 | 쓴다 — 규칙 글만 뺀다 | §5 | 규칙과 상관없는 보안 쪽 조건이다 |
| skill 본문이 자리마다 적어 둔 「그대로 보인다」 지시 | 건드리지 않는다 | — | E8 – E11 이 자리별로 실제 문장을 보이고 정한다 |
| 한 줄만 남기는 길 | 쓰지 않는다 | — | 방법 다 — 장치 전체가 남는다 |

결론: 지운다. 새로 만드는 것은 없다 — 사용자 승인 2026-12-10.

## 상류 · 하류 연계

| 갈래 | 누구 | 무엇 |
|---|---|---|
| 받는 곳 | E1(머지됨) · E5(머지됨) | 규칙 원본 파일과 그것을 싣는 사전 검사 줄 — 이 에픽이 둘 다 걷는다 |
| 앞 에픽의 넘김 | E5 | E5 설계문서가 「모델이 고친 지침을 실제로 따르는지 보기」 를 E7 로, 「고친 지침 문장」 을 E6 · E7 로 넘겼다. 지침 문장이 없어져 그 넘김은 대상이 없다. E7 은 대신 걷은 뒤의 실제 화면을 본다(로드맵 E7 블록에 이미 있다) |
| 같은 파일 | E4(계획 승인됨 · 구현 전) | E4 계획(`feature/screen-text-reduce` 의 `docs/superpowers/plans/2026-12-08-screen-text-reduce.md` 와 `…-sites.md`)에서 규칙 파일을 가리키는 자리는 여섯이다 — 규칙 파일의 두 줄(적용 범위 줄 · 「판정 · 공시 줄」 줄)을 고치는 편집 항목 둘, 그 파일을 드는 작업 지시와 고칠 파일 목록과 끝쪽의 한 줄(계획 29 · 328 · 357행), 자리 표의 「남긴다 — 짧은 알림의 공통 문장」 항목(자리 표 984행). 파일이 없어지므로 여섯 자리를 모두 고친다 — 편집 항목 둘은 빼고, 「남긴다」 의 근거로 든 자리는 그 근거가 없어졌다고 적어 E4 가 다시 정한다. 지휘자가 E4 구현을 보내기 전에 한다 |
| 같은 파일 | E4 · E6 · E7 · E8 – E11(모두 구현 전) | 이 에픽이 고치는 파일 가운데 로드맵이 그 에픽들에 예약한 자리에 있는 것 — 목록은 Files to Modify 의 표. 이 에픽이 먼저 머지되고 그 에픽들은 머지된 기본 브랜치에서 시작한다 |
| 같은 파일 | 다른 로드맵(qg-rethink 의 판 제약 걷기) | skill 열 곳의 의존 확인 표 한 줄 · `docs/plugin-authoring.md` · quality-pipeline skill. 줄이 달라 글자 충돌은 작을 것으로 본다. 머지 때 본다 |
| 넘기는 곳 | E8 – E11 | 규칙을 싣지 않는 사전 검사 줄과 `CLAUDE.md` 의 방향 한 줄 — 그 방향대로 skill 본문을 걷는다 |
| 넘기는 곳 | E7 | 걷은 뒤 실제 화면에서 볼 것 넷(미룸 표의 첫 행) · 남은 측정 도구 |
| 이음매 담당 | 지휘자 | 판 번호 맞추기 · E4 계획 고치기 |

## Acceptance Criteria

- AC1: `shared/style/plain-language.md` 와 플러그인 셋의 `references/plain-language.md` 링크가 없다.
- AC2: `entry_preflight.py` 의 출력 첫 줄이 감시줄이고, 켜진 끄기 변수 줄이 그 뒤에 온다. 출력에 `[devbrew-guideline]` 이 없다. 스크립트에 §2 가 꼽은 이름 일곱이 없다.
- AC3: 감시줄과 끄기 변수 줄의 글자 · 순서 · 종료 코드 0 이 PR 앞뒤로 같다 — `test_entry_preflight.sh` 의 남은 케이스가 통과한다.
- AC4: §3 표의 자리가 모두 「후」 글자다. 「후」 에 「전」 에 없던 낱말이 더해지지 않았다(`CLAUDE.md` 의 새 줄은 예외 — 승인된 글자다).
- AC5: 역사 기록(`docs/superpowers/**` · `docs/archive/**` · `docs/qg-intent-answers/**` · `CHANGELOG.md` · `docs/removed-tests.md`)과 테스트 폴더 밖에서 `plain-language.md` · `사람에게 쓰는 글` · `쉬운 말 규칙` · `낱말 규칙` · `devbrew-guideline` 을 찾으면 0건이다.
- AC6: 지우거나 고친 확인이 §5 의 표 셋과 같다. 표에 없는 확인은 줄지 않았다. 지운 것은 `docs/removed-tests.md` 에 있고, PR 본문이 §5 의 첫 표를 그대로 싣는다.
- AC7: 끄는 스위치 목록의 5,000토큰 확인이 규칙 글 없이 남아 통과한다. `token_boundary.py` 가 `toks` · `boundary` 를 낸다.
- AC8: 이 PR 이 더한 줄에 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 단언이 없다(`CLAUDE.md` 의 새 줄과 「첫 줄이 감시줄」 확인은 예외).
- AC9: 머지 시점에 플러그인 셋의 판이 기본 브랜치보다 올랐고 CHANGELOG 에 적혔다.
- AC10: 리뷰어 역할 파일(`plugins/*/agents/**` · `shared/docreview/agents/**`)이 PR 앞뒤로 글자가 같다.

## Files to Modify

- 지움: `shared/style/plain-language.md` · `plugins/{spec-distill,quality-gates,project-init}/references/plain-language.md` · `shared/tests/test_plain_language_block.sh`
- 스크립트: `shared/entry/entry_preflight.py` · `tools/plain-language/token_boundary.py`
- 문서: `CLAUDE.md` · `docs/plugin-authoring.md` · `shared/README.md` · `plugins/{spec-distill,quality-gates,project-init}/README.md` · `tools/plain-language/README.md` · `docs/removed-tests.md`
- skill · reference: `plugins/spec-distill/skills/epic-conductor/SKILL.md` · `plugins/spec-distill/skills/spec-review/SKILL.md` · `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `plugins/quality-gates/references/e2e.md` · `plugins/spec-distill/references/brief-handoff.md` · `plugins/spec-distill/references/epic-handoff.md` · `plugins/spec-distill/references/conductor-dispatch.md`
- 테스트: `shared/tests/test_entry_preflight.sh` · `shared/tests/test_window_phrases.sh` · `shared/tests/test_skill_reference_pointers.sh`(주석) · `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `plugins/spec-distill/tests/test_stale_terms.sh` · `test_epic_conductor_skill.sh` · `test_end_gates.sh` · `test_epic_handoff.sh` · `test_review_handoff_order.sh` · `test_plain_gate_templates.sh` · `test_framing_review_contract.sh` · `test_stage_words.sh`(주석) · `test_roadmap_write.sh`(주석)
- 판: 플러그인 셋의 `.claude-plugin/plugin.json` · `CHANGELOG.md`

**로드맵의 E3 경로 예약 밖에 있는 파일(열일곱).** 위 목록 가운데 아래는 로드맵의 E3 블록이 예약하지 않았고 다른 에픽 블록이 예약한 자리다(로드맵의 경로 예약 줄과 맞춰 봤다 — 기본 브랜치 2faad7c8e). 사용자가 2026-12-12 에 로드맵을 먼저 고치지 않고 여기 적고 진행하기로 정했다. 그 에픽들은 모두 구현 전이다. E3 브랜치가 머지될 때까지 로드맵 상태 화면에 「경로 예약 위반」 알림이 뜬다 — 예약은 다음 로드맵 수정 때 맞춘다.

| 파일 | 수 | 그 자리를 예약한 에픽 |
|---|---|---|
| `plugins/spec-distill/references/` 의 `brief-handoff.md` · `epic-handoff.md` · `conductor-dispatch.md` | 3 | E4 · E8 · E9 · E10 |
| `plugins/spec-distill/tests/` 의 `test_stale_terms.sh` · `test_epic_conductor_skill.sh` · `test_end_gates.sh` · `test_epic_handoff.sh` · `test_review_handoff_order.sh` · `test_plain_gate_templates.sh` · `test_framing_review_contract.sh` · `test_stage_words.sh` · `test_roadmap_write.sh` | 9 | E4 · E8 · E9 · E10 |
| `plugins/quality-gates/tests/` 의 `test_critiquing_artifacts_skill.sh` · `test_governance_no_capability_caps.sh` | 2 | E4 · E10 · E11 |
| `tools/plain-language/` 의 `token_boundary.py` · `README.md` | 2 | E7 |
| `shared/README.md` | 1 | E6(`shared/` 전체) |

## Verification Plan

- AC1 · AC5: `git ls-files` 와 `git grep` 으로 센다(Grep 도구는 심볼릭 링크를 건너뛴다).
- AC2 · AC3: `test_entry_preflight.sh` 를 돌린다. 「첫 줄이 감시줄」 확인은 스크립트가 감시줄 앞에 한 줄을 더 내게 바꿔 보면 실패해야 한다.
- AC4: `git diff` 의 더한 줄을 §3 의 「후」 와 견준다.
- AC6: `git diff --stat -- '*/tests/*'` 의 파일 목록을 §5 · Files to Modify 와 견주고, 파일마다 지워진 단언을 §5 의 첫 표와 견준다.
- AC7: 그 테스트를 돌리고, 끄는 스위치 절을 파일 끝으로 옮겨 보면 실패해야 한다.
- AC10: `git diff --stat -- 'plugins/*/agents' 'shared/docreview/agents'` 가 비어 있다.
- 전체 테스트는 머지 전에 지휘자가 한 번 대조한다. 구현 담당자는 고친 파일과 닿는 테스트만 돌린다.

## Rejected Alternatives

- **한 줄만 남긴다** — Approaches 의 다. 사용자가 기각했다.
- **규칙 파일을 비워 두고 장치는 남긴다** — 빈 글을 싣는 코드와 그 테스트가 남는다. 다시 채울 자리가 된다.
- **사라지는 문장을 skill 본문으로 옮긴다** — 새 지침 문장을 더하는 일이다. 방향과 어긋난다.
- **`tools/plain-language/` 를 이 에픽에서 통째로 지운다** — 로드맵이 E7 에 둔 일이고, 나머지 도구는 규칙 파일 없이 돈다.

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 걷은 뒤 실제 화면에서 넷을 보기 — 안쪽 번호가 그대로 나오는지 · 권할 때 한쪽만 좋게 쓰는지 · 줄여 옮긴 글이 원문의 조건이나 선택지를 빠뜨리지 않는지 · 설명이 이유와 결과가 끊긴 조각 나열이 되지 않는지 | 실제 화면을 뽑아 보는 일은 확인 수단을 정하는 에픽의 몫이다. 뒤의 둘은 사용자가 2026-12-12 에 확인 목록에 넣기로 정했다 — 규칙 문장으로 지키던 조건(묶음 D14)이라 규칙과 함께 사라지기 때문이다 | E7 |
| 남은 측정 도구(`measure_output.py` · `measure_questions.py` · `window_phrases.txt`)와 `test_window_phrases.sh` 의 정리 | 로드맵이 E7 에 둔 일이다 | E7 |
| `redecompose.md` 의 「다음 할 일을 말하고(기본 하나 — …) 턴을 끝낸다」 처럼 규칙에서 나왔지만 따로 서 있는 지시 | skill 본문의 화면 글 지시다 | E10 |
| `conductor-dispatch.md` · `conducting-manual.md` 의 「배경을 먼저 쉬운 말로 쓰고 …」 지시 | 지휘 문서의 화면 글 지시다 | E8 |
| docreview agent 셋의 「내부 번호 없이 쉬운 말로 쓴다」 줄과 그 테스트 | 리뷰어 역할 파일이라 따로 갈라 승인받는다(묶음 S29) | E10 |
| E4 계획에서 규칙 파일을 가리키는 여섯 자리 고치기(상류 · 하류 연계의 E4 행) | 이 에픽이 머지되면 그 파일이 없다 | E4 |
| `shared/docreview/references/reviewing-document.md` 의 「줄일 때의 규칙 넷」 앞머리 인용(「스크립트·subagent 가 낸 원문은 고치지 않는다」)과 `plugins/spec-distill/tests/test_ask_material_wiring.sh` 의 그 단언 | E4 계획에 걷는 항목이 이미 있다(사용자 2026-12-12 — §3). E4 계획을 고칠 때 그 항목은 빼지 않는다 | E4 |
| `conductor-dispatch.md` · `conducting-manual.md` 의 「내부 기호는 괄호에만」 과 `epic-conductor/SKILL.md` `## 보이기` 의 「배경을 먼저 쉬운 말로 쓴 뒤」 | 지운 낱말 규칙을 풀어 쓴 문장이 규칙을 가리키지 않고 따로 서 있다 — 지휘 문서의 화면 글 지시다. 있는 E8 행에 이름을 더해도 된다 | E8 |
| `tools/plain-language/token_boundary.py` 의 `--base` 도움말 「블록을 넣기 전 커밋」 과 머리 주석의 「넣기 전 · 넣은 뒤」 | 설계 §4 가 두 줄과 한 구절만 고치게 했다. 이 도구를 남길지는 E7 이 정한다 | E7 |
| E4 계획에서 파일 이름 없이 「공통 지침」 이라고만 부르며 그 규칙에 기대는 자리(설계 `### Deferred to plan` 의 59f64459#r2.1 · 89c6be4b#r3.1) | 있는 E4 행은 파일 이름이 적힌 여섯 자리만 센다 | E4 |
| `test_plain_gate_templates.sh` 의 남은 양성 확인 라벨 「AC7(양성)」 과 `test_skill_reference_pointers.sh` 의 지나는 파일이 없는 갈래 | 설계 §5 의 승인 표 밖이라 이번에 지우지 않았다. 올릴지와 받는 곳은 지휘자가 정한다(E7 또는 E10) | E7 |

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C3 | 기각 | E7 — 바뀐 뒤의 질문을 미리 보이는 일은 E2 설계(`docs/superpowers/specs/2026-12-03-choice-description-cleanup-design.md` 의 「미리 보기」 절)가 이미 했다. 이 에픽은 새 모양을 정하지 않아 미리 보일 것이 없다. 걷은 뒤 실제로 나온 화면을 보는 일은 그와 다른 일이고 E7 이 한다 |
| C4 | 기각 | 사용자가 2026-12-09 에 접었다 — 고를 근거를 싣는 지침을 만들지 않는다(Non-goals) |
| C16 | 반영 | 설계 전체 — 네이티브가 하는 것을 플러그인 지침으로 다시 만들지 않는다 |
| D13 | 반영(일부) | 기록 쪽(파일 · 스크립트가 읽는 줄)은 건드리지 않는다(Constraints). 「화면은 결정하는 데 쓴다」 를 지침 문장으로 적지는 않는다 — 2026-12-09 방향 |
| D14 | 반영(일부) | 조건 넷을 따로 적는다. 「스크립트가 글자로 읽는 것은 건드리지 않는다」 — Constraints · §2. 나머지 셋은 규칙 문장으로 지키던 조건이라 규칙과 함께 걷히고, 걷은 뒤 실제로 지켜지는지를 E7 이 화면으로 본다(미룸 표의 첫 행): 「추천이 설득으로 기울지 않게」 · 「줄여 옮길 때 뜻을 지킨다」 · 「정리가 조각 나열이 되지 않게」. 줄여 옮기게 하는 규칙을 걷는 일 자체는 E4 · E8 – E11 이다(K5 줄) |
| D17 | 반영 | 있는 것 검토의 첫 행 — 규칙 파일의 선택지 설명 문장(「설명에는 그 선택지의 뜻과 고르면 일어날 일을 쓴다」)이 사라지면 설명 칸은 질문 도구의 정의대로다. 그 정의가 같은 말을 한다는 것은 2026-11-29 한 세션의 관찰이고 다시 확인하지 않았다 |
| OQ4 | 기각 | 사용자가 2026-12-09 에 접었다 — 싣는 자리와 지침 문장을 정하지 않는다 |
| OQ10 | 반영 | Constraints — 이미 해결(S17)된 방향이다. 기록 쪽은 건드리지 않고, 이 에픽이 그 결정을 바꾸지 않는다 |
| OQ11 | 반영 | Constraints · §1 — 이미 해결(S19). 받아들인 조건 넷이 이 에픽에 닿는 모양은 D14 줄과 같다 |
| RC33 | 기각 | E4 · E8 – E11 — 줄여 옮길 때의 일은 「원문 그대로 보이기」 를 걷는 에픽들이 본다 |
| RC35 | 반영 | Non-goals — 새 칸이나 지침을 만들지 않아 「얻음」 칸이 다른 이름으로 되살아날 자리가 없다 |
| RC39 | 기각 | E4 — 「원문 그대로 보인다」 를 걷는 일 |
| K1 | 반영(위험을 받아들임) | §1 「작성자가 짚는 것」 — 대응 문장이 규칙과 함께 사라진다. E7 이 본다 |
| K3 | 반영 | Non-goals — 새 칸이나 지침을 만들지 않는다(RC35 줄과 같다) |
| K5 | 기각 | E4 · E8 – E11 |
| S1 | 반영 | 「다 걷어버리는건 … 아에 삭제해야하는거지 이상한 우회나 추가 장치를 넣거나 하는거보다」 — 설계 전체 |
| S17 | 반영 | 「네이티브 클로드 코드도 이거를 이미 한다면 우리가 굳이 더 만들필요는 없고」 — 있는 것 검토 |
| S19 | 반영(일부) | 넷 가운데 「기계가 읽는 글자 그대로」 가 이 에픽에 닿는다(Constraints). 나머지는 D14 줄과 같다 |
| «bansal-2021» | 반영(위험을 받아들임) | §1 「작성자가 짚는 것」 — 이 근거로 넣은 대응 문장이 규칙과 함께 사라진다(K1 줄과 같다) |
| «cc-user-input» | 반영 | 있는 것 검토의 첫 행 — 설명 칸은 질문 도구의 정의대로다(D17 줄과 같다) |
| «ipdas-5» | 기각 | 본문을 읽지 못한 근거다. 이 에픽은 균형을 요구하는 지침을 만들지 않는다 |
| «ms-win32-radio» | 반영 | §1 — 모든 선택지에 같은 꼴을 채우게 하는 규칙이 없다 |

## Metadata

- 묶음: `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E3.md` · 로드맵 블록 E3.
- 조사: 2026-12-09 전수 조사(로드맵 폴더 `inventory/` — 기준 4916abd5b) · 2026-12-10 읽는 담당자 하나(Sonnet — 삭제로 깨지거나 낡는 자리의 표 · 트리 e706ce3ab). 작성자가 §3 의 「전」 글자를 기본 브랜치 2faad7c8e 에서 다시 뽑았다.
- 작성자가 직접 읽은 것: 규칙 파일 전문 · `entry_preflight.py` 의 머리 주석과 `main` · `test_plain_language_block.sh` 전문 · `test_critiquing_artifacts_skill.sh` 의 5,000토큰 케이스 · `token_boundary.py` 전문 · §3 의 문장들.
- 담당자 보고로만 아는 것(계획의 첫 과제가 다시 확인한다): `test_entry_preflight.sh` 에서 지울 케이스의 줄 범위와 도우미를 부르는 자리 수 · `test_window_phrases.sh` 의 목록 도출 두 갈래 · `test_stale_terms.sh` 의 목록 항목 · 문구 확인 다섯의 정확한 줄 · `test_review_handoff_order.sh` 의 개수 단언 · `test_stage_words.sh` 의 검사 목록에 규칙 파일이 드는지.
- 확인하지 못한 것: 규칙이 빠진 뒤 모델의 글이 어떻게 달라지는지(E7) · 이미 설치된 옛 판에서의 동작(판이 통째로 바뀌어 섞이지 않을 것으로 본다).
- 판(2026-12-10 기본 브랜치 2faad7c8e): spec-distill 12.14.0 · quality-gates 19.5.0 · project-init 6.2.0.
- 계획 나누기: 계획 하나 · PR 하나.

## Handoff Context

**사용자가 정한 것(2026-12-09 – 12-10 설계 대화 — 직접 친 글).**

- 「좋아 그러면 방향을 다 걷어내는 쪽으로 하고 …」(2026-12-09) — 말하기 지침을 걷어내고 Claude Code 기본 지침에 맡긴다.
- 「그래 그리고 다시 쓴다는거는 오해가 있을거 같아 다시 덧붙이는거 같자나」(2026-12-09) — 걷어내는 일이지 새 문장을 더하는 일이 아니다.
- 「권장으로 가자」(2026-12-10) — 「전부 걷는다 (권장)」 과 「한 줄만 남긴다」 가운데 고른 답.
- 「그래」(2026-12-10) — `CLAUDE.md` 에 적을 줄(§3 첫 행의 「후」)을 보이고 받은 답.
- 「권장으로」(2026-12-10) — 세 칸으로 보인 테스트 표와 「`test_plain_language_block.sh` 를 통째로 지운다 (권장)」 에 한 답. 그 뒤 빌더 점검이 짚은 것을 넣어 §5 를 다섯 칸 표로 다시 썼다 — 달라진 것은 아래 「빌더 점검 뒤」 에 있다.

- 「좋아」(2026-12-10) — 빌더 점검 뒤 다시 보인 다섯 칸 표(§5 — 더한 파일 하나 · 더 지우는 단언 하나 · 글자만 맞추는 두 자리)와 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다」 가 함께 사라진다는 것(§1)을 보이고 받은 답.

**사용자가 정한 것(2026-12-12 spec 리뷰 1라운드 — 질문 창에서 고른 선택지 이름 그대로).**

- 「확인 목록에 넣는다 (권장)」 — 규칙과 함께 사라지는 조건 둘(줄여 옮길 때 뜻 · 조각 나열)을 E7 의 화면 확인 목록에 넣는다(미룸 표의 첫 행).
- 「설계문서에 적고 진행 (권장)」 — 로드맵의 E3 경로 예약 밖 파일은 로드맵을 먼저 고치지 않고 Files to Modify 에 적고 진행한다.
- 「이번에 지운다 (권장)」 — spec-review 의 다음 세션 줄에 있는 「사람에게 쓰는 글 규칙(…)을 지킨다」 문장과 그 확인을 이번에 지운다.
- 「함께 지운다 (권장)」 — 넘김 줄에 옛 문구 「첫 줄에 상태, 끝에 할 일 하나」 가 없는지 보는 확인 둘도 지운다(§5).

**사용자가 정한 것(2026-12-12 spec 리뷰 2 · 3라운드 — 질문 창에서 고른 선택지 이름 그대로).**

- 「E4에 맡긴다 (권장)」(2라운드) — 리뷰 절차 문서에 남는 규칙 문장 인용 하나는 E4 가 걷는다(§3 의 「남기는 인용 하나」).
- 「지금 적힌 대로 둔다 (권장)」(3라운드) — 위 결정이 「반영 관측 없음」 으로 다시 올라온 것에 한 답. 리더가 그 내용을 리뷰가 허가한 절(「묶음과 달라진 것」)이 아니라 §3 에 적어서 생긴 일이고, 내용은 §3 에 있다. 더 고치지 않는다.
- 「함께 지운다 (권장)」(3라운드) — 옛 문구 「따로 정한 자리」 가 없는지 보는 확인 둘도 지운다(§5).
- 「두 줄만 뺀다 (권장)」(3라운드) — 측정 도구는 규칙 파일을 읽는 두 줄만 뺀다(§4).
- 「그 줄을 유지한다 (권장)」(3라운드) — 리뷰 엔진이 `### Deferred to plan` 에 적은 줄을 둔다.
- 「열지 않음 (권장)」(3라운드) — 상한 뒤 추가 라운드를 열지 않는다. 3라운드 뒤에 고친 §4 · §5 의 두 자리는 리뷰어가 다시 보지 않았다.

**작성자가 정한 것.**

- 방법 가(한 PR 로 함께) — 나에는 이점이 없다.
- 5,000토큰 확인은 남기고 규칙 글만 뺀다. `token_boundary.py` 는 함수만 남긴다고 적었다가, 리뷰 3라운드에서 사용자가 「규칙 파일을 읽는 두 줄만 뺀다」 로 정했다(§4).
- 나머지 측정 도구는 E7 로 둔다.
- 규칙에서 나왔지만 따로 서 있는 지시는 E8 – E11 로 둔다. 이 에픽은 가리키는 구절만 걷는다.
- 넘김 프롬프트 셋(`brief-handoff.md` · `epic-handoff.md` · spec-review 의 다음 세션 줄)에 풀어 쓴 규칙은 가리키는 구절로 보고 이 에픽에서 걷는다. 테스트 표를 보일 때 「spec-review 문서의 그 문구는 E10 까지 남는다」 고 말했는데 틀렸다 — spec-review 의 문장은 규칙을 가리키는 문장이라 여기서 걷히고, E10 까지 남는 것은 `redecompose.md` 의 문장이다. 사용자에게 바로잡아 보였고(2026-12-10 대화 글 · 2026-12-12 리뷰 질문), 사용자가 이번에 지우기로 정했다(아래 「spec 리뷰 1라운드」).
- README 의 전제 조건 문장은 줄이되 남긴다.
- 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다」 가 함께 사라지는 것을 §1 에 따로 적었다. 사용자에게 보였다(2026-12-10 — 위 「좋아」 의 답).
- 새 테스트 파일은 두지 않는다. 사전 검사 테스트의 도우미를 「첫 줄이 감시줄」 확인으로 바꾼다.
- 판은 마이너로 올린다.

**빌더 점검 뒤(2026-12-10 — 세 칸 표와 달라진 것).**

- 더한 파일 하나: `test_governance_no_capability_caps.sh` 의 단언 둘 — `shared/README.md` 의 `style/` 행을 읽는다. 그 행을 지우면 깨진다.
- `test_window_phrases.sh` 는 목록 항목만이 아니라 규칙 파일의 문장을 무는 단언 하나도 지운다.
- `test_plain_language_block.sh` 의 단언은 아홉이 아니라 열이다(규칙 파일 다섯 · 그 밖 다섯).
- `test_epic_handoff.sh` 와 `test_review_handoff_order.sh` 의 brainstorming 지시 문장은 지우지 않고 글자를 맞춘다 — 문장의 뒤 절반(「메시지 모양 … 은 brainstorming 을 따른다」)이 남기 때문이다.
- `test_skill_reference_pointers.sh` 의 쓰이지 않게 되는 갈래는 지우지 않는다.

**계획이 정할 것.**

- §5 의 줄 단위 편집.
- `docs/removed-tests.md` 에 적을 줄의 글자.
- 판 숫자(머지 시점에 센다).

## 지휘 기록

- 2026-12-10 · 흐름 — 설계 흐름(brainstorming → spec 리뷰 → 계획 → 구현)으로 간다. 로드맵 블록에 `흐름:` 칸이 없다.
- 2026-12-10 · 설계 대화 — 로드맵 수정 PR #438 의 테스트 대조가 도는 동안 대화를 먼저 열었다(2026-12-09 23:58). 설계문서는 #438 이 머지된 뒤(2faad7c8e) 새 worktree 에서 썼다. brainstorming 은 설계문서를 쓰기 직전에 다시 불렀다 — 그 앞의 대화는 같은 세션에 실려 있던 같은 글을 따라 했다.
- 2026-12-10 · 설계 전 조사 — 읽는 담당자 하나(Sonnet — 정해진 범위를 읽고 사실을 모으는 일). 결과 표는 지휘 폴더의 `files/report/E3/e3-places.md`.
- 2026-12-10 · 빌더 점검(Opus — 문서만 보고 계획할 수 있는지 읽는 일) — 물음 셋(표에 없는 테스트 하나 · `test_window_phrases.sh` 의 단언 하나 · 승인 표의 칸)과 틀린 사실 둘(`test_review_handoff_order.sh` 에서 빼는 줄은 하나 · `test_skill_reference_pointers.sh` 에 쓰이지 않게 되는 갈래). 작성자가 테스트 파일을 직접 읽어 확인하고 §5 를 `docs/testing.md` 의 다섯 칸 표로 다시 썼다. 표가 달라져 사용자에게 다시 보였고 승인받았다(「좋아」).
- 2026-12-10 · 사용자 답이 세 번 모두 권한 쪽 수락이었다. 무엇을 왜 하는지는 2026-12-09 에 사용자가 직접 정했다(방향 전환 · 「걷어낸다」 는 말).
- 2026-12-12 · spec 리뷰 — 세 라운드(재리뷰 상한). 라운드마다 탐지 리뷰어 하나 · codex(세 번 모두 정상 — 호출 3회) · 재비판 리뷰어 하나. 지적 18 → 12 → 6. 사용자 결정 아홉(결정 기록 D1.1 – D3.9). 3라운드 뒤 사용자가 추가 라운드를 열지 않았다 — 그 뒤에 고친 §4 · §5 의 두 자리(D3.6 · D3.7)는 리뷰어가 다시 보지 않았다(승인 때 「열린 지적 3개를 두고 진행」). 참고 9건은 `### Deferred to plan` 에 실렸다. 리더 실수 하나: D2.5 를 허가된 절이 아닌 §3 에 적어 3라운드에 「반영 관측 없음」 으로 다시 올라왔고 사용자가 「지금 적힌 대로 둔다」 로 닫았다(D3.8).
- spec 승인 · 2026-12-12 · 「승인 — 계획 담당자에게 (권장)」
- 2026-12-12 · 계획 검토 — 계획 담당자 세션(e3-plan · 최상 등급)이 계획(docs/superpowers/plans/2026-12-12-drop-writing-guideline.md · da3c14790 · 과제 여섯)을 쓰고 writing-plans 끝 질문에서 돌아왔다. 리더가 계획 전체를 읽고 「설계에 없던 결정」 이 없다고 갈랐다 — 담당자가 낸 아홉(기본 브랜치 합치기 · 지우는 차례 · 테스트 도우미 이름 · 지운 테스트 기록 줄의 글자 · CHANGELOG 글자 · 단언이 아닌 줄 · 맞춘 기대값을 실패시켜 보는 걸음 · AC4 를 재는 명령 · 평가 케이스 찾기)은 절차이거나 설계 §3 – §5 와 docs/testing.md 를 옮긴 것이고, 테스트 삭제 범위는 §5 의 승인된 표와 같다. 사용자에게 묻지 않았다. 실행 방식은 writing-plans 가 권한 Subagent-driven 을 구현 담당자의 미리 받은 답으로 싣는다. 계획 대조 첫 줄: 「계획 대조: 계획에 없는 AC 없음 (AC 10개)」. 계획 담당자가 계획을 기본 브랜치 8abb07cb5 사본에 적용해 전체 스위트를 두 번 돌렸다(공유 잠금 아래 14:08 – 16:02 · 양쪽 실패 204줄이 같고 새로 깨진 것 0 — 실패는 사본을 둔 자리 탓). 그 실행이 기본 checkout 의 리뷰 상태 폴더에 테스트 흔적 51개를 남겼다(지우지 않음).
- 2026-12-12 · 구현 — 구현 담당자 세션(e3-impl · 센 등급 · Subagent-driven)이 계획 과제 여섯을 끝냈다(16:07 – 17:30 · 구현 커밋 여섯 · 기본 브랜치 합침 둘 · 끝 f5eac154c). 과제 리뷰 여섯과 브랜치 전체 리뷰 한 번 — 막는 지적은 판이 기본 브랜치와 겹친 것 하나였고 기본 브랜치(1875c307b)를 다시 합쳐 고쳤다. 판정 18줄은 모두 설계 안이다(## 판정). 표에 없는 테스트 삭제 없음 · 전체 스위트는 돌리지 않았다(머지 전 리더 대조 한 번). 리더가 직접 본 것: 바뀐 파일 44 · 리뷰어 역할 파일 diff 0 · 사전 검사 출력이 감시줄과 끄기 변수 줄 두 줄 · 종료 코드 0 · 구현 대조 경고 없음. 마지막 리뷰가 미룬 넷은 ## 미룸 표에 올랐다 — 넷째 행(남은 양성 확인 라벨 · 지나는 파일 없는 테스트 갈래)의 받는 곳은 리더가 E7 로 둔다(확인 수단을 정하는 에픽).

## 결정 기록

(spec 리뷰가 채운다)
- D1.1 · r1 · adopt · 14a14507#r1.1 · "확인 목록에 넣는다 (권장)" — 후속 화면 확인에 넘겼다는 조건 중에서 요약이 원뜻을 지키는지와 설명이 조각 나열이 되는지를 실제 인계 목록에서 찾을 수 없다.
- D1.2 · r1 · adopt · 3072b521#r1.1 · "설계문서에 적고 진행 (권장)" — 고칠 파일 가운데 열여섯 개가 로드맵이 이 에픽에 예약해 둔 경로 밖이고 다른 에픽이 예약한 자리인데, 문서는 이것을 로드맵을 다시 나눌 신호로 올리지도 연계 표에 적지도 않았다.
- D1.3 · r1 · adopt · 7b5307a8#r1.1 · "이번에 지운다 (권장)" — 사용자는 테스트 표를 승인할 때 spec-review 의 다음 세션 줄에 있는 글쓰기 규칙 문장이 뒤 에픽까지 남는다고 안내받았는데, 문서는 그 문장과 그것을 확인하는 단언을 이번에 지우고, 바로잡은 안내가 사용자에게 갔다는 기록이 없다.
- D1.4 · r1 · adopt · 9cbc52d9#r1.1 · "함께 지운다 (권장)" — 넘김 문장에서 옛 글쓰기 순서를 글자 그대로 검사하는 두 곳이 승인 표에서 빠졌다.
- docreview 계수 — spec-distill-59ec298a/2026-12-10-drop-writing-guideline-design-25faf8d0162131aa r1: advice_new=3 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-10-drop-writing-guideline-design-25faf8d0162131aa r2: advice_new=3 · advice_repeat=2 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-10-drop-writing-guideline-design-25faf8d0162131aa r3: advice_new=3 · advice_repeat=1 · mc_preexisting_new=2

### Deferred to plan

| 2e6610eb#r1.1 | 변경 내역을 확인하는 명령에 기준 커밋이 없어, 이미 커밋한 변경을 놓친다. |
| 2e6610eb#r1.2 | 보안 갈래 확인 둘(감시줄 앞에 끄기 변수 줄이 새지 않는지 보는 도우미 · 끄는 스위치 목록의 5,000토큰 확인)을 고치는데, 망가뜨려 보는 절차가 확인마다 변이 하나씩만 적혀 있고 양성 대조가 없다 — 나머지 절차는 계획이 싣는다. |
- D2.5 · r2 · adopt · ecf55e73#r2.1 · "E4에 맡긴다 (권장)" — 리뷰 절차에는 삭제할 규칙을 그대로 인용하고 예외까지 정한 문장이 남는데, 설계의 편집 표와 잔여 문구 검색이 모두 이 문장을 놓친다.
| 2e6610eb#r2.1 | 리뷰어 역할 파일이 안 바뀌었는지 보는 명령의 경로 꼴 `plugins/*/agents` 는 폴더 안 파일에 맞지 않아, 그 파일이 바뀌어도 결과가 비어 통과로 읽힌다(AC10). |
- D3.6 · r3 · adopt · 9cbc52d9#r3.1 · "함께 지운다 (권장)" — 삭제할 글쓰기 규칙의 옛 예외 문구를 검사하는 두 곳이 승인 표에서 빠졌다.
- D3.7 · r3 · adopt · bee7904c#r3.1 · "두 줄만 뺀다 (권장)" — 규칙 파일을 읽는 부분만 고친다는 범위와 달리, 기준 커밋과 현재 skill을 비교하는 명령까지 없앤다.
- D3.8 · r3 · reject · ecf55e73#r3.1 · "지금 적힌 대로 둔다 (권장)" · supersedes D2.5 — 채택 후 미적용(expired): 리뷰 절차에는 삭제할 규칙을 그대로 인용하고 예외까지 정한 문장이 남는데, 설계의 편집 표와 잔여 문구 검색이 모두 이 문장을 놓친다.
- D3.9 · r3 · adopt · fe31f90c#r3.1 · "그 줄을 유지한다 (권장)" — finding 없이 바뀜: Deferred to plan (modified)

| # | 항목 |
|---|---|
| 99194afd#r1.1 | 참고(overdesign) #4-측정-도구 — shrink: 규칙 파일을 읽는 부분을 떼는 데 필요한 범위를 넘어, 두 버전의 skill을 비교하는 명령까지 없앤다. — 고치면: 규칙 파일을 여는 줄과 그 파일의 토큰 수를 출력하는 줄만 걷는다. 이전 커밋과 현재 skill을 비교해 경계 밖으로 밀린 절을 보여 주는 기능은 그 파일을 쓰지 않으므로 유지하고 README를 맞춘다. └ 천장: 측정 도구 정리를 맡은 후속 작업에서 버전 간 비교도 쓸 곳이 없다고 확인하면 명령을 없앤다. |
| dbbbd1b9#r1.1 | 참고(overdesign) #5-테스트 — delete: 규칙 파일 링크만 지나가던 테스트의 예외 갈래(사전 검사 스크립트가 읽는 reference 파일을 고아가 아닌 것으로 치는 길)를, 지나갈 파일이 없어진 뒤에도 주석만 고쳐 남긴다. — 고치면: 지우는 확인 표에 그 갈래를 한 줄 더해 이번에 함께 지운다 └ 천장: 사전 검사 스크립트가 references 폴더의 다른 파일을 읽게 할 계획이 이미 있으면 남긴다 |
| fccf272b#r1.1 | 참고(ambiguity) #acceptance-criteria — 기존 넘김 문장의 기대값을 짧게 고치라는 요구와, 변경에서 추가된 줄에 고정 문구나 그 단언이 없어야 한다는 기준이 충돌한다. — 고치면: 새로 강제하는 문구나 동작을 기준으로 판정한다. 승인 표에 있는 두 넘김 테스트에서 삭제된 앞부분만 기대값에서 걷고, 남은 ‘메시지 모양 … 은 brainstorming 을 따른다’는 계속 확인하는 변경을 허용한다고 적는다. |
| 59f64459#r2.1 | 참고(component_relations) #상류--하류-연계 — 후속 계획에서 고칠 여섯 자리에는 공통 규칙에 기대어 경고 표시를 줄이는 판단과, 그 규칙의 변경만을 이유로 한 플러그인 배포가 빠졌다. — 고치면: 후속 계획의 자리 표 871행과 994행도 인계 목록에 넣는다. 두 자리에서 공통 지침 없이도 검사 불가·경고·짧은 알림이 전달되는지 다시 판단하도록 적는다. 계획 본문 379행에서 `project-init`의 유일한 변경 사유가 사라지는 점도 표시하고, 실제 설치본 변경을 기준으로 판 올림과 변경 내역을 다시 정하도록 한다. |
| 1cdda836#r2.1 | 참고(handoff_incomplete) #files-to-modify — 경로 예약 표는 용어 정리 작업이 예약한 범위를 공용 안내 파일 한 개에만 표시해, 나머지 열다섯 파일과의 겹침을 빠뜨렸다. — 고치면: 로드맵에서 용어 정리 작업은 `shared/`와 함께 `plugins/`와 `tools/` 전체도 예약한다. 표의 앞 네 행에도 그 작업을 표시하거나, 열여섯 파일 모두에 공통으로 적용되는 예약이라고 표 위에 한 번 적는다. 로드맵을 먼저 고치지 않고 진행한다는 기존 결정은 그대로 적용한다. |
| e1b5b3be#r2.1 | 참고(handoff_incomplete) #handoff-context — 넘김 글의 작성자 결정 목록이 사용자 결정의 자리를 「아래 「spec 리뷰 1라운드」」 라고 가리키는데, 그 묶음은 위에 있고 아래에는 그런 이름의 묶음이 없다. |
| 12dbc76e#r3.1 | 참고(feasibility) #1-지우는-것 — 질문 창만 보고 고를 수 있게 한다는 관찰을 근거로, 질문 하나에 결정 하나만 담는 규칙까지 도구가 제공한다고 적었다. — 고치면: 두 동작을 나누어 적는다. 질문 창 안에서 고를 수 있게 하는 안내는 원본 brief가 한 세션에서 관찰했다. 질문 하나에 결정 하나만 담으라는 안내는 그 관찰에서 확인되지 않았고, 공통 규칙을 지운 뒤에는 모델에 맡긴다. |
| 9986768a#r3.1 | 참고(handoff_incomplete) #미룸 — 리뷰에서 다른 에픽(E4)에 맡기기로 한 인용 하나(리뷰 절차 문서에 남는 지운 규칙의 문장과 그것을 확인하는 테스트)가 미룸 표에 없고 §3 의 한 문단에만 적혀 있다. — 고치면: 미룸 표에 한 행을 더한다 — 항목: reviewing-document.md 의 「줄일 때의 규칙 넷」 앞머리 인용과 test_ask_material_wiring.sh 의 그 단언 · 이유: E4 계획에 걷는 항목이 이미 있다(사용자 2026-12-12) · 받는 곳: E4. E4 계획을 고칠 때 그 항목(B41 · T20)은 빼지 않는다는 것을 함께 적는다. |
| 89c6be4b#r3.1 | 참고(handoff_incomplete) #상류--하류-연계 — 다른 에픽(E4)의 계획에서 고칠 자리를 규칙 파일 이름이 적힌 여섯 곳으로만 세어, 파일 이름 없이 「공통 지침」 이라고만 부르며 그 규칙에 기대는 자리들이 빠졌다. — 고치면: 연계 표의 E4 행을 「파일 이름이 적힌 여섯 곳」 에 더해 「공통 지침」 이라고만 부른 자리까지 넓혀 적는다 — 그 규칙이 알림을 실어 나른다는 것을 근거로 자리의 문구를 걷는 항목(B36)과 못 가름 절의 근거에는 「근거가 없어졌다, E4 가 다시 정한다」 를, 과제 제목 · 커밋 메시지 · project-init 의 CHANGELOG 문장에는 「대상이 없어졌다」 를 적는다. 미룸 표의 「여섯 자리」 도 같은 수로 맞춘다. |

## 판정

### docs/superpowers/plans/2026-12-12-drop-writing-guideline.md

- Ruling: 계획 사전 점검(preflight scan)을 하위 agent(strong)에 맡기고 표를 파일로 받는다 — 리더 지시 「네 맥락은 가볍게」(계획 29k 토큰) — 틀리면 놓친 충돌이 과제 리뷰에서 드러나 재작업.
- Ruling: 과제 1 은 과제 리뷰 agent 를 띄우지 않고 리더가 주장(빈 diff · merge-base)을 명령으로 직접 확인했다 — 과제가 쓴 변경이 없고(upstream 머지뿐 · 문서 #449) 리뷰할 diff 가 없다 — 틀리면 과제 2 이후 「전」 글자가 안 맞아 그 과제가 멈춘다(자연 검출).
- Ruling: F1 BASE 쪽 Total 기록 없음 — 과제 2 · 3 · 4 구현자가 돌리는 테스트마다 고치기 전/뒤 Total 을 보고에 적게 하고, 과제 6 Step 4 의 「미리 적어 둔 값」 은 그 보고 값을 쓴다 — 지금 HEAD 는 BASE 에 설계 문서만 더한 상태라 고치기 전 값이 곧 BASE 값이다 — 틀리면 AC6 단언 수 대조에 기준이 하나 빈다.
- Ruling: F2 전체 스위트 — 리더 지시(common-constraints: 돌리지 않고 물음으로 돌아온다)가 계획 L22 를 덮는다 — 리더 지시가 위다 — 비용 없음.
- Ruling: F3 test_skill_reference_pointers 의 −3 은 단언 삭제가 아니라 도출 코퍼스 축소(링크 셋이 빠짐)다. 설계 §5 가 그 갈래를 남기라 했으므로 받아들이고 PR 본문 재료에 「코퍼스 축소 — 지운 단언 아님」 으로 적는다 — 틀리면 AC6 「표에 없는 확인은 줄지 않았다」 위반으로 지휘자가 되돌린다.
- Ruling: F4 token_boundary 실행 확인은 출력을 파일로 돌려 python 의 rc 를 보게 하고, 과제 3 Step 7(규칙 파일 삭제 뒤)에서 한 번 더 돌린다 — Review Focus 4 를 실제로 재려면 — 비용 실행 한 번.
- Ruling: F5 과제 6 Step 7 은 E4 행(reviewing-document 인용)만 올리고, 마지막 전체 리뷰의 미룸 · 빠짐 행은 리뷰 뒤 별도 커밋으로 올린다 — 리뷰가 과제 6 뒤에 돈다 — 틀리면 미룸 표가 한 번 더 바뀐다.
- Ruling: F6 과제 4 Step 7 변이에 양성 대조(Step 4 통과를 대조로 기록)와 되돌린 뒤 재실행을 더한다. RS 양성 확인 줄의 라벨은 §5 범위 밖이라 그대로 — 리뷰어가 짚으면 이 사정을 댄다 — 틀리면 낡은 라벨 한 줄.
- Ruling: F7 token_boundary 의 「블록」 도움말 문구는 설계 §4 대로 그대로 둔다(E7 몫) — 설계가 「규칙 블록 때문에」 만 고치라 했다 — 리뷰어가 낡은 글로 짚을 수 있다.
- Ruling: F8 과제 6 디스패치에 과제 2 · 3 · 4 보고 파일 경로를 싣는다 — 변이 · 평가 결과가 거기에만 있다 — 비용 없음.
- Ruling: F9 과제 6 Step 7 의 설계문서 미룸 표 편집은 그대로 진행 — 설계 Deferred to plan 9986768a#r3.1 근거 · 역사 기록 폴더 — 비용 없음.
- Ruling: 마지막 리뷰 Important 2(removed-tests 의 PR #<번호> 13자리)는 고치지 않고 둔다 — 리더 지시 21(PR 번호 채우기는 리더 몫) — 틀리면 리더가 PR 연 뒤 한 커밋.
- Ruling: Minor 1 · 2 · 4 · 6 은 고치지 않고 설계 ## 미룸 표에 리뷰가 낸 네 행으로 올린다(F5 ruling 대로 리뷰 뒤 별도 커밋) · Minor 3 은 기준에서도 같고 §5 밖이라 둔다 · Minor 5(PR 재료 표기)는 수정 물결에서 고친다 — 모두 설계 §5 · §4 범위 밖이거나 다른 에픽 몫 — 틀리면 해당 에픽이 행을 다시 정한다.
- Ruling: finishing-a-development-branch 의 Step 1(전체 스위트)을 돌리지 않는다 — 리더 지시 14(전체 스위트는 머지 전에 리더가 한 번 대조) — 틀리면 리더의 대조에서 새 실패가 드러난다.
- Ruling: 머지 메뉴는 미리 받은 답 「브랜치 그대로 두기」(3번) — 리더 지시 4 — 비용 없음.
- Ruling: 실행 방식 끝의 작업 폴더 삭제(rm -rf workspace)를 하지 않고 남긴다 — 리더가 progress.md 의 Ruling: 줄과 과제 보고 · 리뷰 파일을 읽는다(리더 지시 23 · 「남긴 파일」 보고) — 틀리면 git 이 무시하는 폴더 하나가 남는다(리더가 지울 수 있다).
- Ruling: 브랜치를 push 하지 않는다 — 리더 지시 7 은 맥락이 길어질 때의 백업 push 만 허락했고 그 조건에 이르지 않았다 — 틀리면 리더가 PR 을 열기 전에 push 한 번.
- 진행 기록(실행 방식의 ledger — Ruling: 줄): /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/drop-writing-guideline/.superpowers/sdd/2026-12-12-drop-writing-guideline/progress.md

## 구현 대조 — docs/superpowers/plans/2026-12-12-drop-writing-guideline.md

- 구현 대조: 구현 대조: 경고 없음 (AC 10개 · 구현됨 10개 · 미룸 0개)
- 보고: AC 10개 중 구현됨 10 · 미룸 0 · 빠짐 0
