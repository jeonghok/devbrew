# 보내는 쪽 경로 공백 검사 걷기 — 짧은 설계

PR #463 의 후속이다. 사용자 방향: 과한 것은 가능하면 걷는다.

## 왜

spec-distill 은 경로에 공백이 있으면 멈춘다. 이 검사가 두 겹으로 걸려 있다.

- **받는 쪽** — 인자를 받는 진입 단계(context-build · roadmap-draft · epic-conductor · roadmap-status)가 공백 든 경로 인자를 거부한다. intent-sync 는 그런 인자를 풀지 않고 받은 그대로 회의 재료로 쓴다.
- **보내는 쪽** — 다음 단계 줄을 만드는 자리마다 같은 검사를 되풀이해, 공백 든 경로면 줄을 보이지 않거나 다음 skill 을 부르지 않는다.

보내는 쪽 검사는 받는 쪽이 어차피 거부하기 때문에 생겼다. 같은 판단을 아홉 곳에서 되풀이하고, 같은 턴에 이어 부르는 일까지 미리 막는다(로드맵 잡기의 「그 턴에도 부르지 않는다」). 이 겹을 걷어 판단을 받는 쪽 한 곳에 맡긴다.

## 방법

- **A. 공백 든 경로를 지원한다 — 고르지 않음.** 조사해 보니 인자를 공백으로 나누는 skill 이 넷(reviewing-brief 의 인자 1 · 2, spec-review 의 `<경로> [--bundle <경로>]`, roadmap-status, epic-conductor 허용 글자)이고, 지휘 문서의 따옴표 없는 경로 자리표가 150곳이 넘는다. 지원하려면 인자 꼴을 바꾸고 「경로는 따옴표로 감싼다」 는 규칙을 대량으로 심어야 한다. 걷는 일이 아니라 더하는 일이다.
- **C. 보내는 쪽 되풀이만 걷는다 — 고름.** 공백 든 경로는 지원하지 않는다는 한계는 그대로 두고, 거부는 받는 쪽 진입 단계에서만 한다.

## 바뀌는 것

보내는 쪽 아홉 곳에서 「경로에 공백이 있으면」 갈래를 지운다. 자리표가 남았는지 보는 검사는 그대로 둔다.

| 자리 | 지금 | 바뀐 뒤 |
|---|---|---|
| `references/proceed-gate.md` 규칙 5 | 자리표가 남거나 경로에 공백이 있으면 노출하지 않는다 | 자리표가 남으면 노출하지 않는다 |
| `references/epic-handoff.md` | 같은 꼴 | 같은 꼴로 |
| `context-build/references/finishing.md` brainstorming 줄 | 같은 꼴 | 같은 꼴로 |
| `context-build/references/finishing.md` 로드맵 잡기 줄 | 공백이면 줄을 숨기고 상대경로 대안 · `intent_dir` 안내 | 공백 갈래 · 그 안내를 지운다 — 로드맵 잡기 진입 단계가 거부하고 사유를 알린다 |
| `spec-review/SKILL.md` writing-plans 줄 | 같은 꼴 | 같은 꼴로 |
| `roadmap-draft/SKILL.md` 지휘자 줄 | 공백이면 줄을 숨기고, 같은 턴에도 부르지 않는다 | 자리표가 남을 때만 그렇다 — 공백 든 경로면 지휘자를 부르고, 지휘자 진입 단계가 거부한다 |
| `roadmap-draft/SKILL.md` brainstorming 줄 | 같은 꼴 | 같은 꼴로 |
| `roadmap-draft/SKILL.md` 되돌아가는 길의 context-build 줄 | 같은 꼴 | 같은 꼴로 |
| `roadmap-draft/references/pr-merge.md` 지휘자를 부르지 못하는 사유 목록 | 「경로에 공백이 있음」 포함 | 그 항목을 뺀다 |

**그대로 두는 것**
- 받는 쪽 진입 검사 다섯 곳과 README 의 설명(「`@` 인자에 공백이 섞이면 멈춘다」)
- 이름(TOPIC 등)에 공백을 막는 검사 — 경로가 아니다
- 스크립트의 공백 처리(`check_brief.py` · `human_lines.py` 등) — 이번 범위 밖

**받는 쪽 검사가 없는 곳**: brainstorming · writing-plans 같은 외부 skill 로 가는 평문 줄은 받는 쪽 검사가 없다. 공백 든 경로면 그 줄이 그대로 보인다. 받는 모델이 줄 안의 경로 글자를 읽는다 — 직접 친 `@` 경로의 첨부가 공백에서 어떻게 되는지는 Claude Code 문서에 없다(내 판단: 이 경우는 모델이 대처한다).

## 테스트

공백 갈래의 글자를 확인하던 단언을 새 문장에 맞추거나, 지운 문장을 확인하던 단언은 지운다. 새 문구 검사는 더하지 않는다.

- `test_next_session_command.sh` — 규칙 5 문장(117행) · 채택 자리 문장(206행) · 머리 주석(14행)
- `test_epic_handoff.sh:57`
- `test_finish_pr_merge.sh:109 · :112`
- `test_stage_prose_trim.sh:137 · :138 · :166`

확인: 고친 뒤 보내는 쪽 자리에 「공백이 있으면」 이 남지 않았는지 전부 꺼내 받는 쪽 다섯 곳과 대조한다. 바꾼 단언마다 옛 문장으로 되돌리면 RED 가 나는지 본다.

## 판

spec-distill 패치 판을 올린다. PR #463(12.18.2) 뒤에 머지하므로 12.18.3. CHANGELOG 에 적는다.

## 하지 않는 것

- 공백 든 레포에서 컨텍스트 쌓기 → reviewing-brief 넘김이 경로를 쪼개는 문제(`finishing.md` 의 `Skill spec-distill:reviewing-brief $PAYLOAD $AUDIT`)
