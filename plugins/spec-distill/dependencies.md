---
type: devbrew-dependencies
plugin: spec-distill
---

# spec-distill 의존

최소 판은 이 플러그인 판을 개발 · 검증할 때 깔려 있던 판이다. 판 칸(`최소 판` · `잰 날짜`)은 플러그인 폴더에서 `python3 scripts/check_deps.py measure --plugin-root . --superpowers-base "<불러온 superpowers skill 의 기준 폴더>"` 가 쓴다 — 손으로 고치지 않는다.

강도: 멈춤 = 없거나 낮으면 멈춘다 · 알림 = 알리고 진행한다 · 기록 = 판을 적어 두기만 한다.

| 이름 | 최소 판 | 잰 날짜 | 강도 | 없을 때 |
|---|---|---|---|---|
| python | 3.9.6 | 2026-12-08 | 멈춤 | 진입에서 멈추고 Python 3 을 설치하거나 업데이트하라고 보인다 |
| PyYAML | 6.0.3 | 2026-12-08 | 알림 | 리뷰 상태의 「돌아옴」 은 합치기 전 지적 목록 대신 결과 파일의 고칠 목록에서 옮긴다 — 그렇다고 알린다 |
| git | 2.54.0 | 2026-12-08 | 멈춤 | 진입에서 멈추고 git 을 설치하거나 업데이트하라고 보인다 |
| gh | 2.88.1 | 2026-12-08 | 멈춤 | gh 를 쓰는 진입(지휘자 · 분해 뒤 로드맵 흐름)에서 멈추고 gh 설치 방법을 보인다. 인증은 첫 gh 호출이 실패할 때 `gh auth login` 을 보이고 멈춘다. 로드맵 잡기 끝맺음의 PR 열기 · 머지는 멈추지 않고 건너뛴 뒤 직접 PR 을 열어 머지하라고 알린다 |
| superpowers | 7.0.2 | 2026-12-08 | 알림 | 없으면 컨텍스트 쌓기는 brief 까지 만들고 끝 질문으로 끝내며(「확정하고 끝낸다」 는 확정한 뒤 커밋하고 「brief만 종료」 는 확정하지 않고 커밋한다 — 어느 쪽도 설계(brainstorming)로 넘기지 않고, 나눈 일이면 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다), 지휘자는 진입에서 멈춘다 — 로드맵 잡기는 superpowers 없이도 돈다(「spec 하나로」 의 다음 세션 줄만 superpowers 를 부른다) |
| quality-gates | 19.2.0 | 2026-12-08 | 알림 | 지휘자의 품질 게이트 자리 둘(머지 앞 · 이름으로 청한 리뷰)이 자리마다 「품질 게이트 없이 간다」를 알리고 진행한다. 깔린 판이 19.0.0 보다 낮으면 qg 가 옛 판의 판정 밖 조언 단계(리뷰어 많아야 넷 · 다른 팀 읽기)를 그대로 돌린다. 지휘자는 그 결과를 읽지 않으므로 비용만 든다 — quality-gates 를 19.0.0 이상으로 올린다. 깔린 판이 18.1.0(`--suite-lock` 이 처음 나온 판)보다 낮으면 qg 가 모르는 인자라며 시작에서 멈추고, 지휘자의 다시 부르기가 그 인자를 빼고 다시 불러 리뷰는 스위트 잠금 자리 없이 돈다 — quality-gates 를 18.1.0 이상으로 올리면 풀린다 |
| claude-code | 2.1.339 | 2026-12-08 | 기록 | 잰 판을 기록만 한다 |
| herdr-core | 0.1.23 | 2026-12-08 | 기록 | 하위 agent 길로 돈다 |

## 세션 기록

team 형식 로드맵의 사람 줄(`references/team-files.md` §2)은 Claude Code 가 쓰는 세션 기록 파일에 기댄다. 읽기만 하고, 마지막 답의 첫 줄과 열려 있는 질문 창의 선택지 말고는 대화 내용을 옮기지 않는다 — 나머지는 칸 이름과 고정 낱말뿐이다. 이 절의 칸은 표의 판 칸과 달리 `check_deps.py` 가 재지 않는다.

- 기대는 칸 — 항목의 종류 · 주 대화 여부(`isSidechain`) · 질문 창 도구(`AskUserQuestion`)의 호출과 그 결과를 잇는 칸(`sourceToolAssistantUUID`) · 결과의 `toolUseResult`(질문 글 · 고른 답) · 답 항목의 `permissionDecision`(`decision` · `source`) · 세션을 띄운 방식 `entrypoint` · 줄에 적을 날짜를 정하는 `timestamp`.
- 확인한 판 — Claude Code 2.1.296 – 2.1.327.
- 사람 답의 조건 셋 — `decision` 이 `accept` · `source` 가 `user_temporary` · `entrypoint` 가 `cli`. 사람이 아니라고 잰 값 둘 — `source` 가 `hook`(훅이 채운 답) · `entrypoint` 가 `sdk-cli`(프로그램이 권한 질문에 대신 답한 세션). 두 목록 어디에도 없는 값이나 없는 칸은 「확인 못 함」 이다.
- 이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다. 바뀌면 판정이 「확인 못 함」 이 되고 지나가는 자리에서 멈춘다 — 여는 길은 레포 설정 `human_gate: 끔` 이다.
- 재지 못한 것 — ① 대화형 세션에서 훅이 답을 채우면 `source: hook` 으로 남는지(프로그램이 대신 답하는 세션에서만 봤다) ② 터미널이 아닌 화면의 `entrypoint` 값(허용 목록에 없어 「확인 못 함」 으로 닫힌다) ③ 다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다).
- Lookout 수집기(`scripts/lookout_sessions.py`)가 기대는 칸 — 항목의 `type`(`assistant` · `api-request`) · `isSidechain` · `timestamp` · 응답의 `message`(`id` · `model` · `content` 의 `text` 블록 · `usage` 의 `input_tokens` · `output_tokens` · `cache_read_input_tokens` · `cache_creation_input_tokens` · `cache_creation`(`ephemeral_5m_input_tokens` · `ephemeral_1h_input_tokens`) · `speed`) · `api-request` 항목의 `params.output_config.effort` · 질문 창 호출(`tool_use` 의 `name` · `id` · `input.questions` 의 `multiSelect` · `options` 의 `label` · `description`)과 결과(`tool_result` 의 `tool_use_id`). 서브에이전트의 기록은 `<기록 폴더>/<세션 번호>/subagents/*.jsonl` 에서 비용을 셀 때만 읽는다. 확인한 판 — Claude Code 2.1.346. 옮기는 글은 마지막 답의 첫 줄(길이를 자른다)과 지금 열려 있는 질문 창의 선택지 이름 · 설명뿐이다.
- Claude Code 의 세션 목록 명령 `claude agents --json` 에서 읽는 칸 — `pid` · `sessionId` · `cwd` · `kind`. 확인한 판 — Claude Code 2.1.346. 이 명령이 없거나 실패하면 수집기는 세션 목록을 비우고 사유를 싣는다.

## 권장 도구

herdr-core(`hc`) — 권장. 있으면 지휘자가 계획 · 구현 담당자를 따로 띄운 세션으로 돌린다. 없을 때는 하위 agent 길 그대로 돈다.
