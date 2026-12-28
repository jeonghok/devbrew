---
type: devbrew-dependencies
plugin: spec-distill
---

# spec-distill 의존

| 이름 | 없을 때 |
|---|---|
| python | 진입의 의존 확인이 돌지 못해 그 자리에서 멈춘다 |
| python-hook | Python 을 찾지 못하면 훅이 돌지 않는다 — 압축 뒤 세션 시작 안내가 그 사실을 알린다. README Prerequisites 의 Python 줄 |
| PyYAML | 문서 리뷰 엔진이 `pyyaml_missing` 으로 멈춰 리뷰 라운드를 시작하지 않는다. 리뷰 진입의 원장 정리는 「셀 수 없음(pyyaml 없음)」 을 내고 아무것도 지우지 않는다. 리더의 qg 리뷰 상태에서는, 리뷰 상태의 「돌아옴」 은 합치기 전 지적 목록 대신 결과 파일의 고칠 목록에서 옮긴다 — 그렇다고 알린다 |
| git | 진입에서 멈추고 git 을 설치하라고 보인다 |
| gh | gh 를 쓰는 진입(리더 · 분해 뒤 로드맵 흐름)에서 멈추고 gh 설치 방법을 보인다. 인증은 첫 gh 호출이 실패할 때 `gh auth login` 을 보이고 멈춘다. 로드맵 잡기 끝맺음의 PR 열기 · 머지는 멈추지 않고 건너뛴 뒤 직접 PR 을 열어 머지하라고 알린다. 나누지 않은 일은 gh 가 없으면 리더로 넘기지 않고 이유를 보인 뒤 brainstorming · 계획 작성으로 이어 간다 |
| superpowers | 없으면 컨텍스트 쌓기는 brief 까지 만들고 끝 질문으로 끝내며(「확정하고 끝낸다」 는 확정한 뒤 커밋하고 하나짜리 일이면 끝에 superpowers 를 설치한 뒤 새 세션에서 이을 줄을 보이며 「brief만 종료」 는 확정하지 않고 커밋한다 — 어느 쪽도 설계(brainstorming)로 넘기지 않고, 나눈 일이면 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다), 리더는 진입에서 멈춘다 — 로드맵 잡기는 superpowers 없이도 돈다(「spec 하나로」 면 리더를 쓸 수 있는 레포에서는 로드맵을 만들어 리더를 부르고 — 리더는 superpowers 가 없으면 진입에서 멈춘다 — 그 밖에는 superpowers 를 부르는 다음 단계 줄을 보인다) |
| quality-gates | 리더의 품질 게이트 자리 둘(머지 앞 · 이름으로 청한 리뷰)이 자리마다 「품질 게이트 없이 간다」를 알리고 진행한다 |
| herdr-core | 리더의 계획 · 구현 · 머지 준비 담당자는 하위 agent 길로 돈다. 문서 리뷰의 codex 는 띄우지 못한다 — 사유 `hc_missing` 을 알리고 codex 없이 나머지 리뷰를 잇는다 |
| herdr-app | `/spec-distill:lookout-open` 이 진입에서 멈추고 herdr 앱이 필요하다고 보인다. 다른 진입은 그대로 돈다 |
| codex | 선택 의존이다. 깔려 있지 않거나 로그인돼 있지 않으면 사유를 알리고 codex 없이 나머지 문서 리뷰를 잇는다. herdr-core 도 있어야 돈다 |

## 부르는 바깥 skill

의도 맞추기(`intent-sync`)가 질문 라운드를 맡기는 다른 플러그인의 skill 이다. 이 절의 칸은 스크립트가 재지 않는다 — 판과 날짜는 이 판을 만들 때 본 것을 적었다.

- 이름 — `mattpocock-skills:grilling`(플러그인 `mattpocock-skills` · 마켓플레이스 `claude-plugins-official`).
- 본 판 — 1.3.1 · 2026-12-08.
- 없을 때 — 의도 맞추기가 워크트리와 브랜치를 만들기 전에 설치 명령 `/plugin install mattpocock-skills@claude-plugins-official` 을 알리고 멈춘다. 이 skill 을 부르는 것은 의도 맞추기 하나라 다른 진입은 그대로 돈다.

## 세션 기록

team 형식 로드맵의 사람 줄(`references/team-files.md` §2)은 Claude Code 가 쓰는 세션 기록 파일에 기댄다. 읽기만 하고, 마지막 답의 첫 줄과 열려 있는 질문 창의 선택지 말고는 대화 내용을 옮기지 않는다 — 나머지는 칸 이름과 고정 낱말뿐이다. 이 절의 칸은 스크립트가 재지 않는다.

- 기대는 칸 — 항목의 종류 · 주 대화 여부(`isSidechain`) · 질문 창 도구(`AskUserQuestion`)의 호출과 그 결과를 잇는 칸(`sourceToolAssistantUUID`) · 결과의 `toolUseResult`(질문 글 · 고른 답) · 답 항목의 `permissionDecision`(`decision` · `source`) · 세션을 띄운 방식 `entrypoint` · 줄에 적을 날짜를 정하는 `timestamp`.
- 확인한 판 — Claude Code 2.1.296 – 2.1.327.
- 사람 답의 조건 셋 — `decision` 이 `accept` · `source` 가 `user_temporary` · `entrypoint` 가 `cli`. 사람이 아니라고 잰 값 둘 — `source` 가 `hook`(훅이 채운 답) · `entrypoint` 가 `sdk-cli`(프로그램이 권한 질문에 대신 답한 세션). 두 목록 어디에도 없는 값이나 없는 칸은 「확인 못 함」 이다.
- 이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다. 바뀌면 판정이 「확인 못 함」 이 되고 지나가는 자리에서 멈춘다 — 여는 길은 레포 설정 `human_gate: 끔` 이다.
- 재지 못한 것 — ① 대화형 세션에서 훅이 답을 채우면 `source: hook` 으로 남는지(프로그램이 대신 답하는 세션에서만 봤다) ② 터미널이 아닌 화면의 `entrypoint` 값(허용 목록에 없어 「확인 못 함」 으로 닫힌다) ③ 다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다).
- Lookout 수집기(`scripts/lookout_sessions.py`)가 기대는 칸 — 항목의 `type`(`assistant` · `api-request`) · `isSidechain` · `timestamp` · 응답의 `message`(`model` · `content` 의 `text` 블록 · `usage` 의 `input_tokens` · `output_tokens` · `cache_read_input_tokens` · `cache_creation_input_tokens`) · `api-request` 항목의 `params.output_config.effort` · 질문 창 호출(`tool_use` 의 `name` · `id` · `input.questions`(없으면 `input.__unparsedToolInput.raw`) 의 `multiSelect` · `options` 의 `label` · `description`)과 결과(`tool_result` 의 `tool_use_id`). 확인한 판 — Claude Code 2.1.346. 옮기는 글은 마지막 답의 첫 줄(길이를 자른다)과 지금 열려 있는 질문 창의 선택지 이름 · 설명뿐이다.
- Claude Code 의 세션 목록 명령 `claude agents --json` 에서 읽는 칸 — `pid` · `sessionId` · `cwd` · `kind` · `waitingFor`(입력을 기다리는 사유 글 — 글이 아니거나 칸이 없으면 비운다). 확인한 판 — Claude Code 2.1.346 · 2.1.353(`waitingFor` 는 2.1.353 의 대화형 세션에서 질문 창이 열렸을 때 `input needed` 를 봤다 — 2026-12-21). 권한 승인 · 인증을 기다릴 때의 `waitingFor` 값은 재지 못했다. 이 명령이 없거나 실패하면 수집기는 세션 목록을 비우고 사유를 싣는다.

## 플러그인 설치 기록

Lookout 화면의 시작 글(`herdr/lookout/boot.py`)이 그 머신에 깔린 수집기를 찾을 때 Claude Code 의 플러그인 설치 기록에 기댄다. 읽기만 한다. 이 절의 칸은 스크립트가 재지 않는다.

- 기대는 칸 — Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `plugins/installed_plugins.json` 에서 `plugins.<이름@마켓플레이스>[].installPath` · `version`.
- 확인한 판 — Claude Code 2.1.353.
- 이 파일은 Claude Code 문서에 없고 판에 따라 바뀔 수 있다. 읽지 못하면 화면이 그 머신에 「찾지 못했습니다」 를 보인다.
- 공개된 `claude plugin list --json` 도 같은 값을 내지만, 그 머신의 비대화형 셸에 `claude` 가 없으면 수집기를 아예 찾지 못해 파일을 읽는다.

## 권장 도구

herdr-core(`hc`) — 권장. 있으면 리더가 계획 · 구현 · 머지 준비 담당자를 따로 띄운 세션으로 돌리고, 문서 리뷰가 codex 를 창으로 띄운다. 없을 때 담당자는 하위 agent 길로 돌고, 문서 리뷰는 codex 없이 잇는다.

Lookout 화면은 herdr 앱 안에서 뜬다 — herdr 앱(`herdr-app`)이 있어야 `/spec-distill:lookout-open` 이 돈다.
