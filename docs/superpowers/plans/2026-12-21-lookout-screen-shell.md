# Lookout 화면 껍데기 Implementation Plan (E1 계획 2 / 3)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Herdr 창 안에 뜨는 Lookout 화면의 틀과 네 화면(홈 · 입력 대기 · 전체 보드 · 세션), 레포마다의 GitHub 칸, 화면을 넣고 여는 skill 을 spec-distill 에 더한다.

**Architecture:** herdr 네이티브 mod 하나(`plugins/spec-distill/herdr/lookout/`)가 herdr 의 터미널 정보와 머신마다 돌린 수집기 출력을 합쳐 그린다. 합치는 계산(터미널 정보 고르기 · 수집 결과 간직하기 · 세션 잇기와 역할 · 입력 대기 · PR 묶기 · 단계 칸)은 herdr 를 부르지 않는 모듈에 두고 `node --test` 로 시험하며, 그리는 코드는 그 결과만 받는다. 화면이 처음 그려지는지는 자료를 미리 넣은 사본에 `herdr-app check` 를 돌려 본다. 수집기는 칸 하나(`waiting_for`)와 전체 시간 상한을 더한다.

**Tech Stack:** JavaScript(ES 모듈 — herdr 의 `gpui-kit` · `gpui-base` · `herdr`) · Python 3.9+(표준 라이브러리만) · `node --test` · unittest · `herdr-app check`.

**Spec:** `docs/superpowers/specs/2026-12-10-lookout-status-board-design.md`

**실행 방식:** Subagent-driven(사용자 결정 2026-12-21). 구현은 새 구현 담당자 세션이 한다.

## 계획 나누기

계획 1(수집기)은 머지됐다(`docs/superpowers/plans/2026-12-12-lookout-collector.md`). 이 문서는 계획 2 다.

| 계획 | 내용 | 맡는 AC |
|---|---|---|
| 1 (머지됨) | 수집기와 테스트 | AC1 · AC2 · AC3 · AC5, 걸친 AC 의 수집기 몫 |
| 2 (이 문서) | mod 틀 · 넣고 여는 skill · 홈 · 입력 대기 · 전체 보드 · 세션 · GitHub 칸 | AC6 · AC7 · AC8 · AC9 · AC15 · AC16 · AC17 · AC18 · AC22 · AC27 · AC28 · AC29 전부, AC4 · AC21 · AC26 의 화면 몫, AC10 의 네 화면 몫, AC19 의 herdr 앱 줄과 이 PR 의 판 · CHANGELOG |
| 3 | 로드맵 · 에픽 화면(방향 · 간트 · 구조 그림 · 문서 보기) · 에픽 팝업 | AC10 의 나머지 · AC11 · AC12 · AC13 · AC14, AC20 · AC24 · AC25 의 화면 몫 |

- 대조: `check_bundle_coverage.py --plan <설계문서> <이 계획> --acs "AC4 · AC6~AC10 · AC15~AC19 · AC21 · AC22 · AC26~AC29"`.
- 걸친 AC 는 구현 보고에서 「구현됨 — 계획 2 몫(나머지는 계획 3)」 으로 적는다.
- 계획 3 이 받는 것
  - 옆줄의 로드맵 · 에픽 항목과 보드 카드는 이 계획에서 보이기만 한다. 누르기는 계획 3 이 그 화면을 만들며 잇는다.
  - team 형식 로드맵을 열었을 때의 목록(§8).
  - 머지 수가 전체 수를 넘을 때 간트의 진하기(B35 — 계산은 이 계획의 `board.js` `mergeCount` 를 쓴다).
  - `## 미룸` 의 계획 3 행(문서 보기가 `.git` 안을 읽는 것 · 본문 크기).

## 받은 것과 그 자리

| 받은 것 | 어디서 왔나 | 이 계획의 자리 |
|---|---|---|
| `--no-github` 수집에서 비는 이슈 · PR 시각을 앞 값으로 이어 쓰기. 열쇠는 머신 · 레포(`common`) · 로드맵 열쇠 · 에픽 번호 | 넘김 글 1 · 판정 R17 | Task 9 |
| `github_url` 이 사유 없이 null 일 수 있다 | 넘김 글 2 · 판정 R30 | Task 9(앞 값을 잇는다) · Task 13(없으면 링크를 만들지 않는다) |
| `problems[].repo` 는 받은 폴더일 수 있다 | 넘김 글 3 | Task 9(`top` 또는 `folders` 로 맞춘다) |
| 수집 전체에 시간 상한이 없다 | 넘김 글 4 | Task 3(수집기) · Task 12(화면의 제한 시간) |
| 문서 시간이 다 되면 그 로드맵과 뒤 로드맵이 빠진다 | 넘김 글 5 · 판정 R28 | Task 9(사유가 실린 로드맵은 앞 값을 둔다) |
| `waitingFor` 를 쓰려면 수집기 출력에 칸을 더한다 | 넘김 글 6 · 결정 B29 · B32 | Task 2 |
| `collected_at` 은 수집을 시작한 때 · 수집한 머신의 시계 | 넘김 글 7 | Task 10(선택지 판정) · Task 12(「n초 전」 은 화면이 받은 때부터) |
| README · `dependencies.md` 의 herdr 앱 줄 | 계획 1 문서 | Task 6 · Task 18 |
| GitHub 조회는 5분에 한 번, 그 사이는 `--no-github` | 계획 1 문서 | Task 12 |
| 판 표지 파일 | 결정 B33 | Task 5 |
| 머지 수 표기 둘 | 결정 B34 · B35 | Task 11 |
| 화면 글을 평소 쓰는 말로 · 화면 글 목록 · 바꾼 글 여섯 | 리더가 옮긴 사용자 말(2026-12-21) · 결정 B36 | 아래 「화면 글 목록」 · Task 4(`words.js`) |
| 화면을 여는 쪽이 수집기 경로를 주는 길을 배포하는 mod 에 두지 않는다 | 결정 B37 | Task 7 · Task 12(그 길이 없다) · Task 19 Step 2(개발하는 동안의 길) |
| 세션 목록에 줄로 보이는 터미널 | 결정 B38 | Task 10 |

`waitingFor` 재기(결정 B29)는 계획을 쓰며 끝냈다. 과제로 두지 않는다.

- 잰 때와 곳: 2026-12-21 · 이 기기 · Claude Code 2.1.353 · `claude agents --json` 과 `hc get <터미널> --json`.
- 값: 살아 있는 대화형 세션 12개 가운데 질문 창이 열린 하나가 `status: "waiting"` · `waitingFor: "input needed"`. 나머지 11개에는 `waitingFor` 칸이 없다(null 이 아니다).
- 같은 세션을 herdr 는 `status.kind: "question"` 과 `status.msg: "answer: <질문 글> (<선택지> · …)"` 로 알렸다.
- 재지 못한 것: 권한 승인 · 인증 대기일 때의 값.
- 옛 질문 창 호출(`## 미룸`): 입력 대기가 아닌 11개 세션에 수집기가 열린 질문으로 실은 것은 0건이다. 대비를 넣지 않는다.

## Global Constraints

- 화면은 세션에 입력을 보내지 않는다. 링크는 `https://github.com/` 로 시작하는 주소만 연다. 사용자의 `keys.json` 과 herdr 레이아웃 파일을 고치지 않는다(§11 · §5).
- 화면이 밖으로 하는 일은 셋뿐이다. ① `main.js` 의 한 자리에서 `exec` 로 `python3` 를 부른다(시작 글을 거쳐 그 머신에 깔린 수집기) ② herdr 의 명령 넷(`agent.focus` · `terminal.peek` · `mod.open` · `tab.new`)을 `run` 으로 부른다 ③ 링크는 `ui.js` 의 `link()` 한 자리에서 gpui-kit 의 `Link` 부품(`href`)으로 연다. 화면은 git · gh · claude 를 부르지 않고, 화면을 여는 쪽이 수집기 경로를 주는 길을 두지 않는다(결정 B37).
- mod 원본 폴더(`plugins/spec-distill/herdr/lookout/`)에는 직접 쓴 코드와 직접 그린 아이콘만 둔다(AC18). 남의 코드 · 남의 라이선스 고지 파일을 넣지 않고, 남이 만든 herdr mod 를 들여와 돌려 보지 않는다. 시안(`~/.claude/sdd-mirror/artifact-dashboard/herdr-mod/`)은 참고만 하고 코드 · 아이콘을 옮기지 않는다.
- **원본 폴더에 대고 `herdr-app check` 를 돌리지 않는다.** 점검은 그 폴더에 `gpui-kit.d.ts` 와 `jsconfig.json` 을 써 넣는다(계획을 쓰며 확인 — herdr-app 0.1.21). 점검은 임시 사본에만 돌린다.
- herdr mod 를 짓는 법은 `herdr-app --skill` 과 herdr 설치본의 `AGENTS.md` · `herdr.d.ts` · `gpui-kit.d.ts` 를, 터미널은 `hc --skill` 을 그때 읽는다. 기억으로 쓰지 않는다.
- mod 의 파일은 한 폴더에 나란히 둔다(하위 폴더는 `icons/` 하나). herdr 를 부르지 않는 모듈(`shape.js` · `store.js` · `sessions.js` · `waiting.js` · `github.js` · `board.js` · `schedule.js` · `collector.js` · `words.js`)은 `herdr` · `gpui-kit` · `gpui-base` 를 import 하지 않는다 — node 가 그대로 읽는다.
- 화면에 보이는 글은 모두 `words.js` 한 파일에 둔다. 글은 아래 「화면 글 목록」 을 따른다 — 평소 쓰는 말로 짧게, GitHub · Claude Code · herdr 가 이미 쓰는 말은 그대로. 이 레포 문서의 말투(칸 · 꼴 · 까닭 · 싣다 · 판 표지)와 지어낸 낱말은 화면에 쓰지 않는다.
- 테스트는 화면 글을 글자로 물지 않는다. 자료에서 온 값(번호 · 이름 · 수)과 동작(차례 · 갈래 · 빈 값)을 본다. 글쓰기 규칙 문서나 문구를 고정하는 장치를 만들지 않는다.
- 경로 · 기본 브랜치 · 브랜치 이름 · 모델 이름 · 마켓플레이스 이름을 코드에 박지 않는다(C1). 판 번호를 코드 · 테스트 · 문서에 숫자로 박지 않는다 — 판은 `plugin.json` 에서 읽는다.
- 수집기 쪽 규칙은 계획 1 과 같다: 읽기만 한다 · 읽지 못해도 종료 코드 0 과 `problems` · 파이썬은 `sys.executable` 로 · 파일은 `encoding="utf-8"` 로.
- 모든 실패에 대비하지 않는다(`docs/plugin-authoring.md`). 이 계획이 적은 갈래만 만든다.
- 판 올림: `plugins/spec-distill/.claude-plugin/plugin.json` 의 판을 그때 기본 브랜치의 판보다 minor 하나 위로 올리고 `CHANGELOG.md` 머리에 적는다(Task 18). 구현을 시작하기 전에 기본 브랜치를 합친다.
- 테스트는 과제마다 그 과제의 테스트 파일만 돌린다. 전체 스위트는 과제에 넣지 않는다 — 머지 전에 지휘자가 한 번 돌린다. 하위 agent 에게 보내는 글에 아래 줄을 그대로 싣는다:
  「전체 스위트는 `python3 <spec-distill 설치본>/scripts/suite_lock.py run --lock <지휘자가 준 suite-lock 경로> --owner <이름> --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'` 으로만 돌린다. 과제 안에서는 돌리지 않는다.」
- 구현 커밋마다 `Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md` 트레일러를 단다. 커밋 설명은 한국어, `type` · `scope` 는 영어다.
- 새 테스트는 작업 트리 · `~/.claude` · herdr 홈(`~/.config/herdr-app`) · 고정 `/tmp` 경로를 건드리지 않는다. 임시 폴더는 `TMPDIR` 아래에 만들고 끝날 때 비운다.
- 실제 herdr 홈에 쓰는 걸음은 Task 1 Step 4 와 Task 19 둘뿐이다. 띄우기 전에 리더에게 알린다. 띄운 덮개 · 탭은 그 걸음이 끝나면 바로 닫고, herdr 홈에 넣은 폴더는 무엇을 넣었는지 적어 치울지 남길지 리더에게 묻는다 — 답을 받기 전에는 지우지 않는다. 그 밖의 과제는 herdr 홈을 건드리지 않는다.
- 테스트 픽스처에는 지어낸 값만 둔다. 실제 수집 출력(세션의 마지막 답 · 질문 글 · 경로 · 로그인 이름)을 옮기지 않는다.
- 「계획이 정한 테스트」 로 표시한 테스트 코드는 이 계획이 적은 것이다. 리뷰어에게 그 표시를 함께 넘긴다 — 구현만큼 의심해서 본다.

## Review Focus

1. 터미널의 폴더 경로에 공백 · 한글 · 따옴표 · `$` 가 들어 있다 → 폴더가 인자 하나로 글자 그대로 수집기에 간다. 셸을 거치지 않는다(Task 12 — `argv` 시험).
2. 수집기 출력이 JSON 이 아니다(빈 출력 · 중간에서 잘림 · 다른 글이 섞임) → 화면은 앞서 받은 자료를 그대로 두고 그 머신에 이유를 보인다. 터지지 않는다(Task 9 — `failed` · Task 12 — `parse`).
3. 같은 프로세스 번호가 두 머신에 있다 → 같은 머신의 세션에만 잇는다(Task 10).
4. GitHub · 세션에서 온 글(PR 제목 · 마지막 답의 첫 줄 · 질문 선택지)에 마크다운 · 링크 · 아주 긴 줄이 들어 있다 → 글자 그대로 잘려 보이고 링크로 열리지 않는다. 주소가 `https://github.com/` 로 시작하지 않으면 링크를 만들지 않는다(Task 11 — `safeUrl` · Task 4 — 그런 글이 든 픽스처로 점검).
5. herdr 가 준 「상태가 바뀐 때」 가 수집 시각보다 뒤이거나 `collected_at` 을 읽을 수 없다 → 선택지를 붙이지 않는다(Task 10).

## 파일 지도

`plugins/spec-distill/herdr/lookout/` — mod 원본. 깔리는 이름은 `lookout` 이다.

| 파일 | 맡는 것 | herdr 를 부르나 |
|---|---|---|
| `mod.json` | 자리 「없음」 · 덮개 크기 · 명령 창 항목 둘 | — |
| `main.js` | 화면 하나의 상태와 흐름 — 시작 · 주기 · 화면 고르기 · 누르기 | 예 |
| `frame.js` | 맨 위 줄 · 옆줄 · 떠 있는 블록의 숫자 셋 | 예(그리기) |
| `view_home.js` · `view_inbox.js` · `view_board.js` · `view_sessions.js` | 화면 넷 | 예(그리기) |
| `ui.js` | 여러 화면이 함께 쓰는 조각 — 절 머리 · 머신 표지 · 상태 점 · PR 표지 · 버튼 · 아이콘 | 예(그리기) |
| `words.js` | 화면 글 전부 | 아니오 |
| `collector.js` | 수집기 명령의 인자 만들기 · 출력 읽기(명령을 부르는 것은 `main.js`) | 아니오 |
| `boot.py` | 시작 글 — 그 머신에 깔린 spec-distill 가운데 가장 새 판의 수집기를 찾아 돌린다 | — |
| `shape.js` | herdr 가 준 터미널 정보에서 쓰는 값만 고른다 · 머신마다 폴더를 모은다 | 아니오 |
| `store.js` | 머신마다 받은 수집 결과를 간직한다 — 출력 꼴 번호 · 앞 값 잇기 · 실패 | 아니오 |
| `sessions.js` | 터미널과 세션 잇기 · 역할 · 맡은 곳 · 수 | 아니오 |
| `waiting.js` | 입력 대기 목록 · 대기 사유 · 선택지 | 아니오 |
| `github.js` | PR 을 할 일로 묶기 · PR 표지의 상태 · 링크 거르기 | 아니오 |
| `board.js` | 단계 낱말 → 칸 · 머지 수 · 단계 막대 | 아니오 |
| `schedule.js` | 다시 수집할 때 · GitHub 을 물을 때 | 아니오 |
| `seed.js` | 점검 때만 자료와 첫 화면을 미리 넣는 자리. 원본에서는 둘 다 null | 아니오 |
| `icons/*.svg` | 직접 그린 아이콘 | — |

그 밖:

- `plugins/spec-distill/scripts/lookout_install.py` — mod 를 herdr 폴더에 넣고 연다.
- `plugins/spec-distill/skills/lookout-open/SKILL.md` — 여는 skill(`/spec-distill:lookout-open`).
- `plugins/spec-distill/scripts/lookout_collect.py` · `lookout_sessions.py` — 칸 하나와 전체 시간 상한.
- `plugins/spec-distill/tests/` — `lookout_*.test.mjs`(node) · `test_lookout_install.py` · `test_lookout_boot.py` · `test_lookout_mod_files.py` · `test_lookout_mod_check.py` · `fixtures/lookout/seed.json`.
- 로드맵 E1 블록의 경로 예약에 없는 파일: 위의 mod 폴더 · 새 skill · 새 스크립트 · 새 테스트 · `lookout_collect.py` · `lookout_sessions.py` · `CHANGELOG.md` · `plugin.json` · `shared/entry/check_invocation_surface.py` · `shared/tests/test_entry_dep_needs.sh` · `shared/tests/test_invocation_surface.sh` · `shared/tests/test_skill_cost_class_place.sh`. 예약에 있는 파일: `dependencies.md` · `README.md`.

## 자료의 꼴

**수집기 출력(`schema` 2)** — 계획 1 문서의 「출력 꼴」 에서 셋만 달라진다: `schema` 가 2 이고, `sessions[]` 에 `waiting_for`(`claude agents --json` 의 `waitingFor` 글 그대로, 없으면 null)가 더해지고(결정 B32), `epics[]` 에 `prs_read`(참 · 거짓)가 더해진다(결정 B49). `prs_read` 는 이번 수집에서 이 에픽의 모든 브랜치에 대해 GitHub 의 PR 답을 받아 귀속까지 했는지다. GitHub 을 묻지 않은 수집 · 첫 질의의 실패 · 뒤 질의가 끊겨 그 에픽의 브랜치나 적힌 번호의 답이 없는 때 · 기본 브랜치를 몰라 귀속하지 못한 때 · 지휘자의 기록을 읽지 못한 때 · 로드맵 문서가 깨졌거나 상태 계산이 설정을 읽지 못해 에픽의 브랜치를 모르는 때 · 한 브랜치의 PR 이 한 쪽에 다 들어오지 않은 때는 거짓이다. 마지막 경우에는(적힌 번호로 읽는 에픽은 그 목록에 기대지 않아 들지 않는다) 그 브랜치 이름을 github 사유 한 줄로 `problems` 에 싣는다 — 화면이 그 줄로 「이상」 과 까닭을 보인다(설계 §8 — B34 를 리더가 넓힌 것). 답이 「그런 PR 없음」 이면 받은 것이다. `doc` 명령의 `schema` 도 같은 상수라 2 가 된다.

**화면 안의 값** — 아래 이름은 모듈 사이의 약속이다. 과제의 Interfaces 가 이 이름을 쓴다.

```
Term     = { address, machine, pid, cwd, branch, name, parent, role, epic,
             status, since, reason_kind, reason_text, records, space, tab }
             machine      그 터미널이 놓인 스페이스의 `machine`(설계 §2). 놓인 스페이스가 없으면(pane 이 없는 터미널)
                          주소의 머신 이름(「머신/터미널」 꼴), 그것도 없으면 null(이 컴퓨터)
             pid · cwd    앞 프로세스의 번호와 폴더(없으면 null)
             branch       그 터미널이 놓인 pane 의 git 브랜치(없으면 null)
             role · epic  hc 꼬리표 `role` · `epic`(없으면 null)
             status       "working" | "blocked" | "done" | "idle" | null(상태를 알리지 않는 터미널)
             since        상태가 바뀐 때(ms) | null
             reason_kind  herdr 가 알린 대기 사유의 종류(예: "question") | null
             reason_text  herdr 가 알린 글 | null
             records      [{ id, app, state, title }] — 서브에이전트 · 백그라운드 기록
             space · tab  그 터미널이 놓인 스페이스와 탭의 이름(pane 이 없으면 둘 다 null)
MachineState = { doc, at, github_at, schema, error, missing, github_notes }
             doc          마지막으로 받은 수집기 출력(앞 값을 이은 것) | null. 이으며 붙이는 표시는 둘이다 —
                          로드맵의 `stale`(앞 값을 둔 로드맵) · 레포의 `sessions_unread`(이번에 세션을 싣지 못했다)
             at           화면이 그 출력을 받은 때(ms, 화면의 시계)
             github_at    GitHub 을 물은 수집을 마지막으로 받은 때(ms) | null
             schema       "same" | "newer" | "older"
             error        이번 수집이 실패한 이유 글 | null
             missing      { folders, why } — 수집기를 찾지 못했을 때 | null
             github_notes { <common>: [이유 글] } — GitHub 을 물은 마지막 수집의 그 레포 GitHub 사유
Session  = Term + { repo, record, role_kind, roadmap, epic_id, guessed }
             repo         { machine, common } | null
             record       그 터미널과 이어진 수집기의 `sessions[]` 항목 | null
             role_kind    "conductor" | "worker" | "session"
             roadmap      로드맵 열쇠(`roadmaps[].key`) | null
             epic_id      에픽 번호 | null
             guessed      브랜치 이름으로 이었으면 true
```

**점검용 자료(`seed.js` 의 `SEED`)** — `{ raw: { terminals, agents, panes, spaces }, docs: { "<머신 이름, 이 컴퓨터는 빈 글>": <수집기 출력> }, missing: ["<머신 이름>"], now: <ms> }`. `START` 는 `"home"` · `"inbox"` · `"board"` · `"sessions"` · `"float"` 가운데 하나다.

## 화면 글 목록

계획 2 가 만드는 화면에 보이는 글 전부다. 사용자가 계획 검토 때 읽었다(2026-12-21) — 아래 「바꾼 글 여섯」 을 모두 골랐고, 그 밖에 따로 짚은 글은 없다. 「출처」 가 「설계」 인 글은 설계문서의 글 그대로이고, 「계획」 인 글은 이 계획이 지은 것이다. `<…>` 는 자료에서 온 값이다.

### 틀

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 제목 | Lookout | 늘 | 설계 |
| 맨 위 줄 | 입력 대기 `<n>` · 작업 중 `<n>` · 턴 종료 `<n>` · 열린 PR `<n>` | 늘 | 설계 |
| 맨 위 줄 | 열린 PR `<n>` 이상 | 열린 PR 을 다 읽지 못한 레포가 있거나, 일부 머신 · 레포의 GitHub 자료를 한 번도 받지 못했거나, 앞 수집 뒤에 새로 생긴 폴더가 있는데 수집이 실패했을 때 | 설계(「이상」 · 결정 B48) |
| 맨 위 줄 | 열린 PR 모름 | GitHub 자료를 한 번도 받지 못했을 때. git 레포가 아니라고 확인한 폴더만 열려 있으면 0 이다 | 설계(결정 B48) |
| 맨 위 줄 | `<세션 이름>` · `<대기 사유>` · `<기다린 시간>` | 입력 대기 세션이 하나라도 있을 때 | 설계 |
| 맨 위 줄 | `<n>`초 전 갱신 | 자료를 한 번이라도 받았을 때 | 설계(결정 B36) |
| 맨 위 줄 | 갱신 중 | 수집기가 도는 동안 | 설계(결정 B36) |
| 맨 위 줄 | 새로 고침 | 늘(버튼) | 설계 |
| 맨 위 줄 | Lookout 화면이 옛 버전입니다 — /spec-distill:lookout-open 을 다시 실행하세요 | 화면이 아는 것보다 큰 출력 꼴 번호를 받았을 때 | 설계(결정 B36) |
| 옆줄 | 홈 · 입력 대기 `<n>` · 전체 보드 · 세션 `<n>` | 늘 | 설계 |
| 옆줄 | `<레포 이름>` + 머신 표지(`<머신 이름>`, 이 컴퓨터면 「이 컴퓨터」) | 레포마다 | 설계(「이 컴퓨터」 는 계획) |
| 옆줄 | `<로드맵 제목>` · `<에픽 번호>` `<에픽 제목>` | 로드맵 · 에픽마다 | 설계 |
| 옆줄 | 지휘하던 세션이 지금은 없습니다 | 로드맵에 지휘 세션이 적혀 있는데 그 세션이 지금 없을 때 | 설계 |
| 떠 있는 블록 | 입력 대기 `<n>` · 작업 중 `<n>` · 턴 종료 `<n>` | 레이아웃에 떠 있는 블록으로 놓였을 때 | 설계 |
| 시간 | 방금 · `<n>`초 · `<n>`분 · `<n>`시간 · `<n>`일 | 기다린 시간 · 지난 시간 | 계획 |
| 시간 | 언제부터인지 모름 | herdr 가 상태가 바뀐 때를 주지 않은 세션 | 설계(결정 B36) |

### 여러 화면에 함께 나오는 글

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 세션의 상태 | 작업 중 · 입력 대기 · 턴 종료 · 쉬는 중 | herdr 가 알린 상태 | 설계(「쉬는 중」 은 결정 B36) |
| 세션의 상태 | 상태 모름 | 수집기가 아는 Claude Code 세션인데 herdr 가 상태를 주지 않을 때 | 설계(결정 B38) |
| 세션의 역할 | 리더 · 담당자 · 세션 | 세션마다 | 설계 |
| 맡은 곳 | 브랜치로 짐작 | 브랜치 이름으로 에픽에 이었을 때 | 설계 |
| 모델 · effort · 컨텍스트 | 확인할 수 없음 | 수집기가 그 값을 읽지 못했을 때 | 설계 |
| 컨텍스트 | `<n>`k 토큰 | 값이 있을 때 | 계획 |
| 머신 | 이 머신에서 spec-distill 을 찾지 못했습니다 | 그 머신에서 수집기를 찾지 못했을 때. 아래에 수집기가 준 까닭과 그 머신의 터미널 폴더를 적는다 | 설계 |
| 머신 | `<머신 이름>` 의 현황을 가져오지 못했습니다 — `<이유>` | 그 머신의 수집이 실패했을 때 | 계획 |
| 머신 · 레포 · 로드맵 | 이전 내용을 보여 줍니다 | 이번에 읽지 못해 앞서 받은 자료를 그대로 보일 때 | 계획 |
| 레포 | 이 머신의 spec-distill 이 옛 버전입니다 | 화면이 아는 것보다 작은 출력 꼴 번호를 받았을 때 | 설계(결정 B36) |
| 머신 · 레포 · 로드맵 | 일부를 읽지 못했습니다 — `<이유>` | 수집기가 사유를 실었을 때. 그 레포 · 로드맵 아래에, 어느 레포의 것도 아닌 사유는 머신 아래에 | 계획 |
| 빈 화면 | 불러오는 중 | 첫 수집이 끝나기 전 | 계획 |
| 빈 화면 | git 레포에서 열린 터미널이 없습니다 | 모든 머신을 읽었고 레포가 하나도 없을 때. 세션이 있으면 화면은 그대로 그리고 이 글은 홈의 에픽 진행 · 전체 보드에만 | 계획 |

### 홈

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 절 제목 | 기다리는 세션 | 늘 | 계획 |
| 기다리는 세션 | 외 `<n>`개 | 입력 대기가 둘 이상일 때 | 계획 |
| 기다리는 세션 | 기다리는 세션이 없습니다 | 입력 대기가 없을 때 | 계획 |
| 절 제목 | 에픽 진행 | 늘 | 계획 |
| 에픽 진행 | 대기 · 설계 · 계획 · 구현 · 완료 | 단계 막대의 범례 | 설계 |
| 절 제목 | 작업 중인 세션 | 늘 | 설계 |
| 작업 중인 세션 | 작업 중인 세션이 없습니다 | 없을 때 | 계획 |
| 절 제목 | GitHub | 레포마다 | 설계 |
| GitHub 칸 머리 | 고칠 것 `<n>` · 리뷰할 것 `<n>` · 열린 이슈 `<n>` | GitHub 을 읽었을 때 | 설계 |
| GitHub 칸 | 고칠 것 · 리뷰할 것 · 머지 준비 · 기다리는 중 · 초안 | 묶음 이름. PR 이 있는 묶음만 | 설계(「머지 준비」 는 결정 B36) |
| GitHub 칸 | 열린 PR 이 없습니다 | 열린 PR 이 0 일 때 | 계획 |
| GitHub 칸 머리 | GitHub 을 읽지 못했습니다 — `<이유>` | GitHub 조회가 실패했을 때 | 계획 |
| GitHub 칸 머리 | GitHub 에서 일부를 읽지 못했습니다 — `<이유>` | 조회가 중간에 실패했거나(결정 B34) 한 브랜치의 PR 이 다 들어오지 않았을 때(리더가 넓힘 — 설계 §8) | 계획 |
| GitHub 칸 | GitHub 확인 중 | 아직 한 번도 GitHub 을 묻지 못했을 때 | 계획 |

### PR 표지

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 번호 | #`<번호>` | 늘 | 설계 |
| 상태 | 열림 · 초안 · 머지됨 · 닫힘 | PR 의 상태 | 설계 |
| 바뀐 줄 | +`<n>` −`<n>` | 값이 있을 때 | 계획 |
| CI | 통과 · 진행 · 실패 | 검사가 있을 때 | 설계 |
| 머지 상태 | 충돌 · 뒤처짐 · 차단 · 머지 가능 | 머지 상태를 읽었을 때 | 설계(「머지 가능」 은 결정 B36) |
| 리뷰 | 승인 · 변경 요청 · 리뷰 필요 | 리뷰 결정이 있을 때 | 설계 |
| 그 밖 | auto-merge · merge queue `<n>`번째 | 켜져 있을 때 | 설계(「`<n>`번째」 는 계획) |
| 리뷰 스레드 | 해결 안 된 스레드 `<n>`개 · `<n>`개 이상 | 1 이상일 때 · 다 읽지 못했을 때 | 설계 |
| 갱신 | `<시간>` 전 | 마지막 갱신 시각이 있을 때 | 계획 |
| 올리면 뜨는 카드 | 닫는 이슈 #`<번호>` · `<라벨>` | 있을 때 | 설계 |

### 입력 대기

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 목록 항목 | `<세션 이름>` · `<대기 사유>` · `<기다린 시간>` | 입력 대기 세션마다 | 설계 |
| 대기 사유 | `<herdr 가 알린 글>` | herdr 가 사유를 줬을 때 | 설계 |
| 대기 사유 | `<waiting_for 값 그대로>`(예: permission prompt) | herdr 가 사유를 주지 않고 수집기에 값이 있을 때 | 설계 |
| 대기 사유 | 입력 대기 | 둘 다 없을 때 | 설계 |
| 선택지 | `<선택지 이름>` — `<설명>` | 질문이고 선택지를 붙일 수 있을 때 | 설계 |
| 선택지 | 여러 개 고를 수 있음 | 여럿 고르는 질문일 때 | 계획 |
| 버튼 | 미리보기에서 답하기 · 터미널로 이동 | 질문일 때 | 설계 |
| 버튼 | 미리보기 · 터미널로 이동 | 질문이 아닐 때 | 설계 |
| 빈 화면 | 기다리는 세션이 없습니다 | 입력 대기가 없을 때 | 계획 |

### 전체 보드

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 칸 머리 | 대기 · 설계 · 계획 · 구현 · 완료 | 늘 | 설계 |
| 카드 | `<에픽 번호>` `<제목>` · `<단계 낱말 그대로>` | 에픽마다 | 설계 |
| 카드 | PR `<m>`/`<t>` 머지 | 보통 | 설계 |
| 카드 | PR `<m>` 이상 / `<t>` 머지 | 그 레포의 GitHub 조회가 중간에 실패했거나(결정 B34) 한 브랜치의 PR 이 다 들어오지 않았을 때(리더가 넓힘) | 설계 §8 |
| 카드 | PR 머지 수 모름 | 그 에픽의 PR 을 GitHub 에서 한 번도 읽지 못했고 머지된 것으로 적힌 PR 도 없을 때 | 설계(결정 B48) |
| 카드 | PR `<m>` 머지 · 브랜치 `<t>` | 머지 수가 전체 수를 넘을 때 | 설계(결정 B35) |
| 카드 | PR `<m>` 이상 머지 · 브랜치 `<t>` | 위 둘이 함께일 때 | 계획 |
| 카드 | `<맡은 세션의 상태>` · `<모델>` | 맡은 세션이 있을 때 | 설계 |
| 카드 | 브랜치로 짐작 | 맡은 세션이 브랜치 이름으로 이어진 것일 때 | 설계(§7) |
| 줄 아래 | 알 수 없음 — `<에픽 번호>` `<사유>` | 단계가 「알 수 없음」 이거나 모르는 낱말인 에픽 | 설계 |
| 줄 | team 형식 로드맵은 아직 보드로 볼 수 없습니다 | team 형식 로드맵 | 계획 |
| 빈 화면 | 로드맵이 없습니다 | 모든 머신과 로드맵을 읽었고 로드맵이 하나도 없을 때 | 계획 |

### 세션

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 표 머리 | 상태 · 역할 · 세션 · 머신 · 맡은 곳 · 모델 · 컨텍스트 · 위치 · 미리보기 | 늘 | 설계(§8 의 칸) |
| 위치 | `<스페이스 이름>` › `<탭 이름>` | 그 터미널이 pane 에 놓여 있을 때. 아니면 비운다 | 설계 |
| 묶음 머리 | `<레포 이름>` › `<로드맵 제목>` | 로드맵마다 | 설계 |
| 묶음 머리 | 로드맵에 속하지 않은 세션 | 그 레포의 세션 가운데 로드맵을 알 수 없는 것 | 계획 |
| 묶음 머리 | 레포를 알 수 없는 세션 | 어느 레포에도 들지 않는 세션 | 계획 |
| 모델 | `<모델>` · effort `<값>` | 값이 있을 때 | 설계 |
| 서브에이전트 · 백그라운드 줄 | `<herdr 가 준 제목>` · `<herdr 가 준 상태>` | 기록이 있을 때 | 설계 |
| 빈 화면 | 열린 세션이 없습니다 | 세션이 없을 때 | 계획 |

### 여는 skill(터미널에 보이는 줄)

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 넣는 스크립트 | Lookout 을 넣었습니다 — `<판>` | 처음 넣었을 때 | 계획 |
| 넣는 스크립트 | Lookout 을 새 버전으로 바꿨습니다 — `<옛 판>` → `<판>` | 판이 달라 다시 넣었을 때 | 계획 |
| 넣는 스크립트 | Lookout 을 열었습니다 | 열었을 때 | 계획 |
| 넣는 스크립트 | Lookout 이 이미 열려 있습니다 | 이미 떠 있을 때 | 계획 |
| 넣는 스크립트 | 같은 이름의 폴더가 이미 있어 넣지 않았습니다 — `<경로>` | Lookout 이 넣은 폴더가 아닐 때 | 계획 |
| 의존 확인 | (`check_deps.py` 가 내는 줄 그대로) | `herdr-app` 명령이 없을 때 | 있는 장치 |

### 바꾼 글 여섯(결정 B36)

설계문서의 화면 글 가운데 여섯을 평소 쓰는 말로 바꿨다. 사용자가 계획 검토에서 여섯을 모두 골랐고, 설계문서 본문도 같은 글로 고쳤다. 위 목록에는 바꾼 글이 적혀 있다.

| 앞 글 | 지금 글 | 까닭 |
|---|---|---|
| 수집 `<n>`초 전 · 수집 중 | `<n>`초 전 갱신 · 갱신 중 | 「수집」 은 이 레포 문서의 말이다. 사용자가 쓴 말은 「갱신」 이다(B28 「언제 갱신된건진」) |
| 플러그인이 화면보다 새 판입니다 | Lookout 화면이 옛 버전입니다 — /spec-distill:lookout-open 을 다시 실행하세요 | 무엇을 하면 되는지가 글에 있다 |
| 이 머신의 플러그인이 화면보다 옛 판입니다 | 이 머신의 spec-distill 이 옛 버전입니다 | 「판」 보다 「버전」 이 흔한 말이다 |
| 유휴 | 쉬는 중 | 「유휴」 는 평소 쓰지 않는 말이다 |
| 병합 준비(묶음) · 준비(PR 표지의 병합 상태) | 머지 준비 · 머지 가능 | 화면의 다른 글이 「머지」 를 쓴다(머지됨 · PR 1/3 머지) |
| 시작 시각 모름 | 언제부터인지 모름 | 무엇의 시작인지 글만으로는 알기 어렵다 |

---

### Task 1: 가벼운 다시 확인

설계문서가 근거로 든 자리가 지금도 그런지 본다. 코드를 바꾸지 않는다. 하나라도 다르면 멈추고 무엇이 다른지 보고한다.

**Files:** 없음(결과는 git 이 추적하지 않는 보고 파일에 적는다).

- [ ] **Step 1: 기본 브랜치를 합쳤는지 확인**

Run: `git fetch origin` 뒤 `git rev-list --count HEAD..origin/HEAD`
Expected: `0`. 아니면 멈추고 지휘자에게 알린다.

- [ ] **Step 2: 수집기**

Run: `grep -n -e "^SCHEMA = 1" -e "^MAP_BUDGET" -e "^GH_BUDGET" -e "^DOCS_BUDGET" -e "^def collect" -e "^def attach_sessions" plugins/spec-distill/scripts/lookout_collect.py` 와 `grep -n -e "^def list_sessions" -e "^FIELDS" plugins/spec-distill/scripts/lookout_sessions.py`
Expected: 여덟 줄이 모두 나온다.

- [ ] **Step 3: herdr 의 안내와 명령**

- `herdr-app --skill` 과 `hc --skill` 을 읽는다.
- `herdr-app commands` 에 `mod.open` · `tab.new` · `agent.focus` · `terminal.peek` · `overlay.close` 가 있다.
- herdr 홈의 `herdr.d.ts` 에 `exec`(`on` · `timeout`) · `readTextFile` · `terminals` · `agents`(`since`) · `panes`(`terminal` · `tab` · `cwd` · `branch`) · `spaces`(`machine` · `name` · `tabs[].id` · `tabs[].name`) · `run` · `setBadge` · `placement` · `checking` · `window` · `props` · `nextCommand` · `appHome` · `closeOverlay` · `theme` 이 있다.
- herdr 홈의 `gpui-kit.d.ts` 에 `Link` 부품과 `href`(「Sets the absolute HTTP(S) target opened by a `Link`」)가 있다 — 화면이 링크를 여는 길이다(Task 13 의 `link()`).
- `node --version` 이 나온다. `plugins/spec-distill/tests/` 밖 임시 폴더에 `export` 가 든 `.js` 하나와 그것을 import 하는 `.test.mjs` 하나를 두고 `node --test` 가 통과하는지 본다(가까운 `package.json` 없이 — 이 계획은 mod 폴더에 `package.json` 을 두지 않는다).

Expected: 모두 그렇다.

- [ ] **Step 4: herdr 가 화면에 주는 것 — 실제 창에서**

herdr 의 점검 안에서는 `terminals()` 가 빈 목록이고, 초점 없이 띄운 배경 탭에서는 mod 가 시작되지 않는다(계획을 쓰며 확인). 그래서 아래 셋은 탐침 mod 를 실제 창에 한 번 띄워 본다. 실제 herdr 홈에 쓰는 걸음이다 — Global Constraints 의 그 줄을 따른다.

탐침: 이름이 `lookout-probe` 인 mod 를 herdr 의 mod 폴더에 넣는다. `mod.json` 은 Task 4 와 같은 덮개 크기이고, `main.js` 는 herdr 가 준 목록의 칸 이름만(값은 쓰지 않는다) 임시 폴더의 파일에 쓴다. `herdr-app do mod.open '{"name": "lookout-probe"}'` 로 띄운다.

1. **칸 이름** — `terminals()` 항목의 `address` · `foreground.pid` · `foreground.cwd` · `labels` · `parent` · `report`(`kind` · `msg`) · `records`, `agents()` 항목의 `since`, `panes()` 항목의 `terminal` · `tab` · `cwd` · `branch`, `spaces()` 항목의 `machine` · `name` · `tabs[].id` · `tabs[].name`.
2. **떠 있는 덮개가 `herdr-app status` 에 나오는 꼴** — 탐침이 떠 있는 동안 `herdr-app status` 의 덮개 항목을 보고 파일에 옮겨 적는다. Task 5 의 가짜 `herdr-app` 이 이 꼴을 낸다.
3. **미리보기가 덮개 위에 뜨는가** — 탐침이 떠 있는 동안 `herdr-app ls` 에서 고른 터미널 하나로 `herdr-app do terminal.peek '{"terminal": "<주소>"}'` 을 부르고 `herdr-app shot <파일>` 로 찍어, 미리보기가 덮개 위에 보이는지 덮개에 가려지는지 본다. 미리보기는 `herdr-app commands` 에서 읽은 닫는 명령으로 닫는다.

끝나면 탐침 덮개를 닫는다.

Expected: 1 의 칸이 모두 있다. `foreground.pid` 가 없으면 멈추고 보고한다 — 터미널과 세션을 잇는 길(AC4)이 서지 않는다. 2 · 3 은 본 대로 적는다 — 3 의 결과가 Task 15 의 「미리보기」 동작을 정한다.

- [ ] **Step 5: 결과를 보고 파일에 적는다** — 확인한 것마다 한 줄. 커밋하지 않는다.

---

### Task 2: 수집기 — 세션의 대기 사유 칸과 출력 꼴 번호

**AC:** AC4 의 대기 사유 몫 · AC19 의 세션 목록 칸(결정 B32).

**Files:**
- Modify: `plugins/spec-distill/scripts/lookout_sessions.py`(`list_sessions`)
- Modify: `plugins/spec-distill/scripts/lookout_collect.py`(`SCHEMA` · 머리말의 「schema 1」)
- Modify: `plugins/spec-distill/dependencies.md`(「세션 기록」 절의 `claude agents --json` 줄)
- Test: `plugins/spec-distill/tests/test_lookout_sessions.py` · `plugins/spec-distill/tests/test_lookout_collect.py`

**Interfaces:**
- Produces: `lookout_sessions.list_sessions()` 의 항목에 `"waiting_for"` — 세션 목록 항목의 `waitingFor` 가 글이면 그 글 그대로, 칸이 없거나 글이 아니면 None.
- Produces: `lookout_collect.SCHEMA == 2` — `status` 와 `doc` 의 `schema` 가 2 다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`test_lookout_sessions.py` 의 `Listing` 에 더한다(`fake_claude` 는 그 클래스의 도우미다).

```python
def test_waiting_for_is_carried_as_given(self):           # 결정 B32
    rows = [{"pid": 1, "sessionId": SID, "cwd": "/w", "kind": "interactive", "status": "waiting",
             "waitingFor": "input needed"},
            {"pid": 2, "sessionId": SID, "cwd": "/w", "kind": "interactive", "status": "busy"},
            {"pid": 3, "sessionId": SID, "cwd": "/w", "kind": "interactive", "waitingFor": 7}]
    self.fake_claude(json.dumps(rows))
    got = ls.list_sessions()
    self.assertEqual([r["waiting_for"] for r in got], ["input needed", None, None])
    self.assertEqual(set(got[0]), {"pid", "session_id", "cwd", "kind", "waiting_for"})
```

같은 클래스의 `test_list_sessions` 는 항목 전체를 견준다 — 기대 값에 `"waiting_for": None` 을 더한다.

`test_lookout_collect.py` 에서 고친다.
- `test_session_entry_has_exactly_the_remaining_fields` 의 칸 집합에 `"waiting_for"` 를 더하고, `self.sessions([...])` 에 넘기는 항목에 `"waitingFor": "permission prompt"` 를 넣어 `entry["waiting_for"] == "permission prompt"` 를 단언한다.
- `got["schema"]` 를 1 과 견주는 단언 넷을 2 로 바꾼다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_sessions.py plugins/spec-distill/tests/test_lookout_collect.py`
Expected: FAIL — `KeyError: 'waiting_for'` 와 `1 != 2`.

- [ ] **Step 3: 구현한다**

`list_sessions` 가 항목마다 `waitingFor` 를 읽어 `waiting_for` 로 넣고, `SCHEMA` 를 2 로 올린다. 수집기 머리말의 「schema 1」 을 맞춘다.

- [ ] **Step 4: `dependencies.md` 의 줄을 고친다**

`claude agents --json` 에서 읽는 칸에 `waitingFor` 를 더하고, 확인한 판에 2.1.353 을 더한다(대화형 세션에서 질문 창이 열렸을 때 `input needed` — 2026-12-21). 권한 승인 · 인증 대기의 값은 재지 못했다고 적는다.

- [ ] **Step 5: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_sessions.py plugins/spec-distill/tests/test_lookout_collect.py plugins/spec-distill/tests/test_lookout_doc.py` 와 `bash plugins/spec-distill/tests/test_repo_literals.sh`
Expected: 모두 PASS.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_sessions.py plugins/spec-distill/scripts/lookout_collect.py plugins/spec-distill/dependencies.md plugins/spec-distill/tests/test_lookout_sessions.py plugins/spec-distill/tests/test_lookout_collect.py
git commit -m "feat(spec-distill): 수집기가 세션의 대기 사유를 싣는다 — 출력 꼴 2" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 3: 수집기 — 수집 전체의 시간 상한

**AC:** AC5 의 연장(넘김 글 4). 출력 꼴은 바꾸지 않는다.

**Files:**
- Modify: `plugins/spec-distill/scripts/lookout_collect.py`(`collect` · `fill_repo` · `attach_sessions` · 머리말)
- Test: `plugins/spec-distill/tests/test_lookout_collect.py`(`Budgets` 클래스)

**Interfaces:**
- Produces: `lookout_collect.TOTAL_BUDGET = 150.0`(초) — `status` 한 번 전체의 상한.
- 동작
  - 몫(지도 · GitHub · 문서)의 시간은 「그 몫의 예산」 과 「전체에서 남은 시간」 가운데 작은 쪽이다.
  - 전체 시간이 다 된 뒤에 차례가 온 레포는 `blank_repo` 그대로 내고 `problems` 에 두 줄을 싣는다: 둘 다 `repo` 는 받은 첫 폴더 · `ref` 는 `""` 이고, `part` 는 `"roadmap"` 과 `"sessions"` 다. `"sessions"` 줄은 worktree 목록을 읽지 못한 레포에 수집기가 이미 싣는 줄과 같은 꼴이다 — 화면은 이 줄을 보고 그 레포의 세션을 앞 값으로 둔다(Task 9).
  - 세션 기록 읽기도 전체 시간 안에서만 한다. 시간이 다 되면 남은 세션은 목록의 칸(`pid` · `session_id` · `cwd` · `kind` · `waiting_for`)만 싣고 나머지 칸은 None, `problems` 에 `part` `"session"` 줄을 싣는다.
  - 종료 코드는 0 이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`Budgets` 에 더한다. 둘째 레포는 `InProcess.setUp` 처럼 `self.clone("w2")` 로 만든다. 시계는 그 클래스의 멈춘 대역이다. 레포 하나의 몫 예산을 다 더해도(60 + 30 + 30) 전체 상한에 못 미치므로, 전체 상한은 레포가 둘 이상이거나 세션 기록을 읽을 때만 걸린다 — 시험도 그 두 자리를 본다.

```python
def slow_trees(self, spend, seen):
    """worktree 목록을 읽을 때마다 남은 시간을 seen 에 적고 spend 초를 쓴다."""
    real = self.lc.worktrees
    def trees(*args):
        seen.append(args[-1].left("worktrees"))
        self.now += spend
        return real(*args)
    return mock.patch.object(self.lc, "worktrees", trees)

def test_a_later_repo_gets_only_what_is_left_of_the_total(self):
    self.assertEqual(self.lc.TOTAL_BUDGET, 150)
    w2, seen = self.clone("w2"), []
    with self.slow_trees(130, seen):                       # 첫 레포가 130초를 쓴다
        self.lc.collect([str(self.w), str(w2)], github=False)
    self.assertEqual(seen, [60, 20])                       # 둘째 레포의 지도 몫은 60초가 아니라 남은 20초다

def test_a_repo_after_the_total_budget_is_blank_with_a_reason(self):
    w2, seen = self.clone("w2"), []
    with self.slow_trees(150, seen):                       # 첫 레포가 전체 시간을 다 쓴다
        got = self.lc.collect([str(self.w), str(w2)], github=False)
    self.assertEqual(len(seen), 1)                         # 둘째 레포는 읽기를 시작하지 않는다
    second = got["repos"][1]
    self.assertEqual((second["roadmaps"], second["top"], second["sessions"]), ([], None, []))
    self.assertEqual({(p["part"], p["ref"]) for p in got["problems"] if p["repo"] == str(w2)},
                     {("roadmap", ""), ("sessions", "")})   # 로드맵도 세션도 읽지 못했다고 싣는다

def test_session_records_stop_at_the_total_budget(self):
    rows = [{"pid": i, "session_id": "s-%d" % i, "cwd": str(self.w), "kind": None, "waiting_for": "input needed"}
            for i in (1, 2)]
    def slow_record(sid, *rest):
        self.now += 150
        return dict(dict.fromkeys(self.lc.ls.FIELDS), model="m-x"), []
    with mock.patch.object(self.lc.ls, "list_sessions", return_value=rows), \
            mock.patch.object(self.lc.ls, "read_record", slow_record):
        got = self.lc.collect([str(self.w)], github=False)
    sessions = got["repos"][0]["sessions"]
    self.assertEqual([(s["pid"], s["model"], s["waiting_for"]) for s in sessions],
                     [(1, "m-x", "input needed"), (2, None, "input needed")])   # 둘째는 목록의 칸만 실린다
    self.assertEqual([p["ref"].split()[0] for p in got["problems"] if p["part"] == "session"], ["s-2"])
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_collect.py -k Budgets`
Expected: FAIL — `module 'lookout_collect' has no attribute 'TOTAL_BUDGET'`.

- [ ] **Step 3: 구현한다**

`collect` 가 전체 시한 하나를 만들어 `fill_repo` 와 `attach_sessions` 에 넘긴다. 몫의 `Deadline` 은 남은 시간과 예산 가운데 작은 쪽으로 만든다. `worktrees(folder, deadline)` 의 인자 꼴은 그대로 둔다(있는 시험이 마지막 인자로 남은 시간을 읽는다). 폴더 확인(`group`)의 git 호출은 그대로 둔다. 머리말의 예산 설명에 한 줄을 더한다. 있는 `Budgets` 시험 넷이 그대로 통과해야 한다 — 몫마다의 예산은 바뀌지 않는다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_collect.py plugins/spec-distill/tests/test_lookout_epics.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_collect.py plugins/spec-distill/tests/test_lookout_collect.py
git commit -m "feat(spec-distill): 수집 한 번 전체에 시간 상한을 둔다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 4: mod 의 뼈대 — 폴더 · 설명 파일 · 화면 글 · 점검 길

**AC:** AC18 · AC9 의 명령 창 항목 · AC10 의 점검 길.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/mod.json` · `main.js` · `seed.js` · `words.js` · `ui.js` · `icons/*.svg`
- Create: `plugins/spec-distill/tests/fixtures/lookout/seed.json`
- Test: `plugins/spec-distill/tests/test_lookout_mod_files.py` · `plugins/spec-distill/tests/test_lookout_mod_check.py`

**Interfaces:**
- Produces: `mod.json` — `place` 는 `"none"`, `focusable` 은 true, `overlay` 는 창의 대부분(`width` 0.96 · `height` 0.94), `palette` 는 둘: `mod.open {name: "lookout"}` 과 `tab.new {mod: "lookout", name: "Lookout"}`.
- Produces: `seed.js` — `export const SEED = null; export const START = null;`.
- Produces: `words.js` — `export const W = { … }`. 「화면 글 목록」 의 글 전부. 값이 끼는 글은 함수다(예: `W.prs(m, t)`).
- Produces: `main.js` — `export default class Lookout extends View`. 이 과제에서는 `SEED` 가 있으면 그것을, 없으면 herdr 의 `terminals()` · `agents()` · `panes()` · `spaces()` 를 한 자리(`raw()`)에서 읽고, `START` 또는 기본 화면 이름을 제목과 함께 그리는 데까지 만든다. `checking()` 이면 명령 실행과 타이머를 시작하지 않는다.
- Produces: `test_lookout_mod_check.py` 의 도우미 `check(seed: dict, start: str) -> (rc, 출력)` — mod 원본을 임시 폴더에 복사하고, 그 사본의 `seed.js` 를 `SEED` · `START` 로 바꿔 쓴 뒤 `herdr-app check <사본>` 을 돌린다. 뒤 과제가 화면마다 이 도우미로 시험을 더한다.
- Produces: `fixtures/lookout/seed.json` — 위 「점검용 자료」 꼴. 지어낸 값으로 아래를 모두 담는다.
  - 머신 둘(이 컴퓨터와 이름 있는 머신 하나), 이 컴퓨터에 레포 둘.
  - 놓인 자리: 터미널은 pane · 탭 · 스페이스에 놓여 있고(`panes[].tab` · `spaces[].tabs[]`), 이름 있는 머신의 스페이스는 `machine` 이 그 이름이다. pane 이 없는 터미널 하나.
  - 로드맵: 다섯 칸마다 에픽이 하나 이상 · 단계 「알 수 없음」 하나 · 단계 「일부 머지 1/3」 하나 · `merged` 가 `total` 보다 큰 에픽 하나 · team 형식(`layout: "team"`) 로드맵 하나 · 지휘 세션이 적혀 있는데 그 세션이 없는 로드맵 하나.
  - 세션: 지휘자 하나 · 그 지휘자가 부모인 담당자 하나(`role=worker` · `epic`) · 부모가 없는 담당자 하나 · 브랜치가 에픽 브랜치와 같은 세션 하나 · 수집기가 아는 세션인데 herdr 가 상태를 주지 않는 터미널 하나(「상태 모름」) · 일반 셸 하나(줄로 보이지 않는다) · 입력 대기 셋(질문 창이 열린 것 · `waiting_for` 만 있는 것 · 사유가 없고 `since` 가 null 인 것) · 서브에이전트 기록이 딸린 세션 하나 · 모델 · effort · 컨텍스트가 null 인 세션 하나.
  - GitHub: 다섯 묶음마다 PR 하나 이상 · `prs_more: true` 인 레포 하나 · `threads_more: true` 인 PR 하나 · 주소가 `https://github.com/` 로 시작하지 않는 PR 하나 · GitHub 사유(`part: "github"`)가 실린 레포 하나.
  - Review Focus 4: PR 제목 · 마지막 답의 첫 줄 · 선택지 설명에 `[글](https://example.com)` · `<b>` · 300자 넘는 줄.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`test_lookout_mod_files.py`:

```python
MOD = "plugins/spec-distill/herdr/lookout"
ALLOWED = re.compile(r"^(mod\.json|boot\.py|[a-z_]+\.js|icons/[a-z-]+\.svg)$")

class ModFiles(unittest.TestCase):
    def tracked(self):
        out = subprocess.run(["git", "ls-files", "--", MOD], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return [line[len(MOD) + 1:] for line in out.splitlines()]

    def test_only_our_own_kinds_of_files(self):             # AC18
        files = self.tracked()
        self.assertIn("mod.json", files)
        self.assertEqual([f for f in files if not ALLOWED.match(f)], [])

    def test_no_generated_or_notice_files_on_disk(self):    # 점검이 원본 폴더에 써 넣은 파일이 남지 않았다
        here = {p.name.lower() for p in (ROOT / MOD).iterdir()}
        self.assertEqual(here & {"gpui-kit.d.ts", "jsconfig.json", "license", "notice", "package.json"}, set())

    def test_manifest(self):                                # AC9 · §5
        m = json.loads((ROOT / MOD / "mod.json").read_text(encoding="utf-8"))
        self.assertEqual(m["place"], "none")
        self.assertEqual({(p["command"], p["args"].get("name") or p["args"].get("mod")) for p in m["palette"]},
                         {("mod.open", "lookout"), ("tab.new", "lookout")})

    def test_seed_is_empty_in_the_source(self):
        text = (ROOT / MOD / "seed.js").read_text(encoding="utf-8")
        self.assertRegex(text, r"SEED\s*=\s*null")
        self.assertRegex(text, r"START\s*=\s*null")

    def test_pure_modules_do_not_import_herdr(self):
        for name in ("shape", "store", "sessions", "waiting", "github", "board", "schedule", "collector", "words"):
            path = ROOT / MOD / (name + ".js")
            if path.exists():
                self.assertNotRegex(path.read_text(encoding="utf-8"), r'from\s+"(herdr|gpui-kit|gpui-base)"', name)
```

`test_lookout_mod_check.py`:

```python
@unittest.skipUnless(shutil.which("herdr-app"), "herdr-app 명령이 없어 화면 점검을 돌리지 못한다")
class Check(unittest.TestCase):
    def test_bare_screen_passes_with_and_without_data(self):
        for seed in (FIXTURE, EMPTY):                       # EMPTY — 터미널도 자료도 없는 SEED
            with self.subTest(seed is FIXTURE):
                rc, out = check(seed, "home")
                self.assertEqual(rc, 0, out)

    def test_source_folder_is_left_alone(self):
        before = sorted(p.name for p in (ROOT / MOD).iterdir())
        check(FIXTURE, "home")
        self.assertEqual(sorted(p.name for p in (ROOT / MOD).iterdir()), before)

    def test_a_broken_screen_fails_the_check(self):         # 양성 대조 — 점검이 실제로 터짐을 잡는다
        rc, _out = check(FIXTURE, "home", break_main=True)  # 사본의 main.js 끝에 throw 한 줄을 더한다
        self.assertNotEqual(rc, 0)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: FAIL — mod 폴더가 없다.

- [ ] **Step 3: 뼈대를 만든다**

- 아이콘은 직접 그린다(한 색 선 그림 · 24×24). 이 과제에서는 화면 넷 · 레포 · 로드맵 · 에픽 · 세션 · 머신 · PR · 이슈 · 새로 고침 · 미리보기 · 이동에 쓸 것만 만든다. 아이콘 경로는 herdr 홈 기준(`mods/lookout/icons/<이름>.svg`)이다.
- 임시 사본의 점검에서 아이콘 파일을 찾지 못해 점검이 실패하면, 도우미 `check` 가 임시 herdr 홈(`HERDR_APP_HOME`)을 만들어 그 안 `mods/lookout` 에 사본을 두고 점검한다. 어느 쪽이든 사용자의 herdr 홈과 원본 폴더에는 쓰지 않는다.
- 글자 크기는 여섯 단계만 쓴다(쪽 제목 · 이끄는 글 · 절 제목 · 본문 · 곁글 · 표지 — §5). `ui.js` 에 상수로 둔다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS(herdr-app 이 없으면 점검 시험은 사유와 함께 건너뛴다).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/fixtures/lookout
git commit -m "feat(spec-distill): Lookout mod 의 뼈대와 화면 점검 길" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 5: 넣는 스크립트 — `lookout_install.py`

**AC:** AC16(결정 B33).

**Files:**
- Create: `plugins/spec-distill/scripts/lookout_install.py`
- Test: `plugins/spec-distill/tests/test_lookout_install.py`

**Interfaces:**
- Produces: 명령줄 `lookout_install.py`(인자 없음) — 넣고(필요하면) 연다.
  - 원본: 스크립트 옆 `../herdr/lookout`. 판: `../.claude-plugin/plugin.json` 의 `version`.
  - 깔 자리: `<herdr 홈>/mods/lookout`. herdr 홈은 환경 변수 `HERDR_APP_HOME`, 없으면 `~/.config/herdr-app`.
  - 판 표지: 깔린 폴더의 `.lookout-install.json` — `{"installed_by": "spec-distill", "version": "<판>"}`. 원본 폴더에는 없다.
- 판단

| 깔 자리의 상태 | 하는 일 | 종료 코드 |
|---|---|---|
| 폴더가 없다 | 원본을 복사하고 판 표지를 쓴다 | 0 |
| 폴더가 있고 판 표지가 없거나 `installed_by` 가 다르다 | 아무것도 바꾸지 않는다 | 4 |
| 판 표지의 `version` 이 플러그인의 판과 다르다 | 폴더를 통째로 새 것으로 바꾸고 판 표지를 쓴다 | 0 |
| 판이 같다 | 그대로 둔다 | 0 |

- 열기: 종료 코드 0 인 갈래에서 `herdr-app status` 로 Lookout 덮개가 이미 떠 있는지 보고, 떠 있지 않을 때만 `herdr-app do mod.open '{"name": "lookout"}'` 을 부른다(`mod.open` 은 떠 있는 것을 다시 부르면 닫는다).
- `herdr-app` 명령이 없으면 종료 코드 3, herdr-app 이 실패하면 그 오류 글을 그대로 내고 종료 코드 5.
- 출력: 한 일마다 한 줄(「화면 글 목록」 의 「여는 skill」).

- [ ] **Step 1: 떠 있는 덮개가 `herdr-app status` 에 나오는 꼴을 읽는다**

Task 1 Step 4 의 보고 파일에 적힌 꼴을 읽는다(탐침의 이름 `lookout-probe` 자리가 `lookout` 이 된다). 이 과제는 실제 herdr 홈에 쓰지 않는다. Step 2 의 가짜 `herdr-app` 이 그 꼴을 그대로 낸다.

- [ ] **Step 2: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

가짜 `herdr-app` 은 임시 `bin/` 에 두고 `PATH` 앞에 끼운다 — 받은 인자를 로그에 적고, `status` 에는 환경 변수가 가리키는 파일의 글을 낸다. `HERDR_APP_HOME` 은 임시 폴더다. 스크립트는 하위 프로세스로 부른다. 플러그인의 판은 `plugin.json` 에서 읽어 `VERSION` 에 둔다.

```python
class Install(unittest.TestCase):
    def test_installs_when_absent_and_opens(self):
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker(), {"installed_by": "spec-distill", "version": VERSION})
        self.assertEqual(self.shipped(), self.source_files())        # 원본의 파일이 모두 깔렸다
        self.assertEqual([(c[1], json.loads(c[2])) for c in self.calls("do")], [("mod.open", {"name": "lookout"})])

    def test_same_version_is_left_alone(self):
        self.run_install()
        (self.target / "main.js").write_text("// 손댄 것\n", encoding="utf-8")
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual((self.target / "main.js").read_text(encoding="utf-8"), "// 손댄 것\n")

    def test_other_version_is_replaced_whole(self):
        self.run_install()
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        (self.target / "gpui-kit.d.ts").write_text("x", encoding="utf-8")   # herdr 가 써 넣은 파일
        (self.target / "gone.js").write_text("x", encoding="utf-8")         # 옛 판에만 있던 파일
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker()["version"], VERSION)
        self.assertEqual(self.shipped(), self.source_files())

    def test_foreign_folder_is_not_touched(self):           # 판 표지가 없다
        self.target.mkdir(parents=True)
        (self.target / "main.js").write_text("// 남의 것\n", encoding="utf-8")
        rc, _out = self.run_install()
        self.assertEqual(rc, 4)
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), ["main.js"])
        self.assertEqual(self.calls("do"), [])

    def test_marker_from_someone_else_is_foreign(self):
        self.target.mkdir(parents=True)
        self.write_marker({"installed_by": "other", "version": VERSION})
        self.assertEqual(self.run_install()[0], 4)

    def test_broken_marker_is_foreign(self):
        self.target.mkdir(parents=True)
        (self.target / ".lookout-install.json").write_text("{", encoding="utf-8")
        self.assertEqual(self.run_install()[0], 4)

    def test_already_open_is_not_toggled(self):
        self.run_install()
        self.status_says_open()                              # Task 1 Step 4 에서 본 꼴
        self.clear_calls()
        self.assertEqual(self.run_install()[0], 0)
        self.assertEqual(self.calls("do"), [])

    def test_without_herdr_app(self):
        rc, _out = self.run_install(path_without_herdr=True)
        self.assertEqual(rc, 3)
        self.assertFalse(self.target.exists())

    def test_source_folder_has_no_marker(self):
        self.assertFalse((SOURCE / ".lookout-install.json").exists())
```

- [ ] **Step 3: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_install.py`
Expected: FAIL — 스크립트가 없다.

- [ ] **Step 4: 구현한다**

폴더를 바꿀 때는 herdr 홈 안 `mods/` 밖의 임시 이름 폴더에 다 쓴 뒤 이름을 바꿔 넣는다 — 반쯤 복사된 폴더가 `lookout` 이라는 이름으로 보이지 않게 한다. 판 표지는 복사가 끝난 뒤에 쓴다.

- [ ] **Step 5: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_install.py` 와 `bash plugins/spec-distill/tests/test_repo_literals.sh`
Expected: PASS.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_install.py plugins/spec-distill/tests/test_lookout_install.py
git commit -m "feat(spec-distill): Lookout 을 herdr 에 넣고 여는 스크립트" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 6: 여는 skill — `/spec-distill:lookout-open`

**AC:** AC16 의 skill 몫 · AC9 의 「넣는 법」.

**Files:**
- Create: `plugins/spec-distill/skills/lookout-open/SKILL.md`
- Modify: `shared/entry/check_invocation_surface.py`(`ENTRY_SKILLS`) · `shared/tests/test_entry_dep_needs.sh`(`expected_need` · `shape` · 끝의 목록) · `shared/tests/test_invocation_surface.sh`(`ENTRY`) · `shared/tests/test_skill_cost_class_place.sh`(값 표)
- Modify: `plugins/spec-distill/README.md`(「쓰는 법」 의 skill 수와 한 줄 · Lookout 절)

**Interfaces:**
- Consumes: Task 5 의 `lookout_install.py` 와 그 종료 코드.
- Produces: skill `lookout` — `metadata.cost_class: low`. 꼴은 `docs/plugin-authoring.md` 가 가리키는 본보기(`skills/spec-review/SKILL.md` · 번호 꼴은 `skills/roadmap-status/SKILL.md`)를 따른다: `allowed-tools` 한 줄 · `!` 사전 검사 줄 · `## 진입 단계`.
  - 의존 확인: `check_deps.py entry --need python,herdr-app`. `herdr-app` 이 없으면 그 줄을 보이고 멈춘다(§6 — 있는 장치가 한다).
  - 넣고 열기: `python3 "$SD/scripts/lookout_install.py"` 를 한 번 돌리고 출력을 그대로 보인다. 인자를 받지 않는다.
- skill 은 화면 글을 정하지 않는다 — 스크립트가 낸 줄을 보이라는 것까지만 적는다.

- [ ] **Step 1: 락 넷에 새 skill 을 더한다(실패하는 테스트)**

- `ENTRY_SKILLS` 와 `ENTRY` 에 `("spec-distill", "lookout")` 을 더한다.
- `expected_need` 에 `spec-distill/lookout` → `python,herdr-app`, `shape` 에 `numbered`, 끝의 목록에 `spec-distill/lookout`.
- 값 표에 `plugins/spec-distill/skills/lookout-open/SKILL.md low`.

Run: `bash shared/tests/test_invocation_surface.sh; bash shared/tests/test_entry_dep_needs.sh; bash shared/tests/test_skill_cost_class_place.sh`
Expected: FAIL — skill 파일이 없다.

- [ ] **Step 2: `SKILL.md` 를 쓴다**

`roadmap-status` 의 진입 단계에서 지도 내기 자리만 넣고 열기로 바꾼 꼴이다. 종료 코드마다 할 일은 이렇다: 0 이면 출력을 보인다 · 4 면 출력을 보이고 멈춘다 · 그 밖이면 종료 코드와 출력을 보이고 멈춘다.

- [ ] **Step 3: README 를 고친다**

- 「쓰는 법」 의 진입 skill 수와 `/lookout` 한 줄.
- Lookout 절 하나: 무엇을 보이는가 · 여는 법(skill · herdr 명령 창의 두 항목) · 떠 있는 블록을 레이아웃에 넣는 법(사용자가 직접 넣는다 — 레이아웃 파일의 `floating` 목록에 `{"id": "lookout", "content": {"mod": "lookout"}, "edge": …, "align": …}`. 정확한 꼴은 herdr 설치본의 `AGENTS.md` 에서 읽어 적는다) · 다른 머신의 레포를 보려면 그 머신에 spec-distill 과 `python3` 가 있어야 한다는 것.
- README 의 글은 레포 문서의 규칙(한국어)을 따른다.

- [ ] **Step 4: 통과를 확인한다**

Run: `bash shared/tests/test_invocation_surface.sh; bash shared/tests/test_entry_dep_needs.sh; bash shared/tests/test_skill_cost_class_place.sh; python3 shared/entry/check_invocation_surface.py`
Expected: 모두 PASS. README 의 skill 수를 무는 락이 있으면 그 테스트도 돌린다(`git grep -l "여섯" -- plugins/spec-distill/tests shared/tests`).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/skills/lookout-open shared/entry/check_invocation_surface.py shared/tests/test_entry_dep_needs.sh shared/tests/test_invocation_surface.sh shared/tests/test_skill_cost_class_place.sh plugins/spec-distill/README.md
git commit -m "feat(spec-distill): Lookout 을 여는 skill" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 7: 시작 글 — `boot.py`

**AC:** AC8 의 「수집기를 찾는 길」(§4).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/boot.py`
- Modify: `plugins/spec-distill/dependencies.md`(Claude Code 의 플러그인 설치 기록에 기댄다는 줄)
- Test: `plugins/spec-distill/tests/test_lookout_boot.py`

**Interfaces:**
- Produces: `python3 -c "<boot.py 의 글>" <수집기 인자…>`
  - Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR`, 없으면 `~/.claude`)의 `plugins/installed_plugins.json` 에서 `plugins` 의 열쇠가 `spec-distill@` 로 시작하는 항목들을 읽는다. 항목의 `installPath` 아래 `scripts/lookout_collect.py` 가 파일인 것 가운데 `version` 이 가장 큰 것(점으로 나눈 수의 차례)을 고른다.
  - 고른 수집기를 같은 파이썬으로 남은 인자와 함께 돌리고, 그 표준 출력과 종료 코드를 그대로 낸다.
  - 찾지 못하면 표준 출력에는 아무것도 내지 않고 표준 오류에 이유 한 줄, 종료 코드 3.
  - 수집기를 고르는 인자를 받지 않는다(결정 B37). 받은 인자는 모두 고른 수집기에 그대로 넘긴다.
- 표준 라이브러리만 쓴다. 파이썬 3.9 에서 돈다. 마켓플레이스 이름과 판을 글에 박지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

시험은 `[sys.executable, "-c", BOOT_TEXT, …]` 로 부른다(`BOOT_TEXT` 는 `boot.py` 의 글). `CLAUDE_CONFIG_DIR` 는 임시 폴더다. 가짜 수집기는 받은 인자를 JSON 으로 찍는 세 줄짜리 파이썬 파일이다.

```python
class Boot(unittest.TestCase):
    def test_runs_the_newest_installed_collector(self):
        self.install("spec-distill@any-market", "1.9.0", collector=True)
        self.install("spec-distill@any-market", "1.10.0", collector=True)     # 글자 차례로는 1.9.0 이 뒤다
        rc, out, _err = self.boot("status", "--no-github", "/a b/한글 '폴더'")
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out), {"version": "1.10.0", "argv": ["status", "--no-github", "/a b/한글 '폴더'"]})

    def test_skips_versions_without_a_collector(self):
        self.install("spec-distill@any-market", "2.0.0", collector=False)     # 수집기가 생기기 전의 판
        self.install("spec-distill@any-market", "1.0.0", collector=True)
        self.assertEqual(json.loads(self.boot("status", "/w")[1])["version"], "1.0.0")

    def test_other_plugins_are_ignored(self):
        self.install("quality-gates@any-market", "9.0.0", collector=True)
        rc, out, err = self.boot("status", "/w")
        self.assertEqual((rc, out), (3, ""))
        self.assertTrue(err.strip())

    def test_not_found_cases(self):
        for name, make in (("설치 기록 없음", lambda: None),
                           ("기록이 JSON 이 아님", lambda: self.write_registry("{")),
                           ("설치 폴더가 사라짐", lambda: self.install("spec-distill@m", "1.0.0", collector=True, remove=True))):
            with self.subTest(name):
                self.reset()
                make()
                rc, out, _err = self.boot("status", "/w")
                self.assertEqual((rc, out), (3, ""))

    def test_collector_exit_code_and_output_pass_through(self):
        self.install("spec-distill@m", "1.0.0", collector=True, exit_code=2)
        self.assertEqual(self.boot("status")[0], 2)

    def test_no_argument_picks_another_collector(self):     # 결정 B37 — 받은 인자는 모두 수집기의 것이다
        self.install("spec-distill@m", "1.0.0", collector=True)
        mine = self.fake_collector("dev")
        got = json.loads(self.boot("--collector", str(mine), "status", "/w")[1])
        self.assertEqual(got, {"version": "1.0.0", "argv": ["--collector", str(mine), "status", "/w"]})
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_boot.py`
Expected: FAIL — `boot.py` 가 없다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: `dependencies.md` 에 한 줄을 더한다**

Lookout 화면이 다른 머신에서 수집기를 찾을 때 Claude Code 의 플러그인 설치 기록(`plugins/installed_plugins.json` 의 `plugins.<이름@마켓플레이스>[].installPath` · `version`)에 기댄다 · 확인한 판(Claude Code 2.1.353) · 이 파일은 Claude Code 문서에 없고 판에 따라 바뀔 수 있으며, 읽지 못하면 화면이 그 머신에 「찾지 못했습니다」 를 보인다 · 공개된 `claude plugin list --json` 도 같은 값을 내지만, 그 머신의 비대화형 셸에 `claude` 가 없으면 수집기를 아예 찾지 못해 파일을 읽는다.

- [ ] **Step 5: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_boot.py plugins/spec-distill/tests/test_lookout_mod_files.py`
Expected: PASS.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/boot.py plugins/spec-distill/dependencies.md plugins/spec-distill/tests/test_lookout_boot.py
git commit -m "feat(spec-distill): Lookout 이 그 머신의 수집기를 찾는 시작 글" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 8: `shape.js` — herdr 가 준 정보 고르기

**AC:** AC4 의 화면 몫(프로세스 번호) · AC8 의 머신마다 폴더 모으기.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/shape.js`
- Test: `plugins/spec-distill/tests/lookout_shape.test.mjs`

**Interfaces:**
- Produces: `machineOf(address: string) -> string | null` — `"mac2/t7"` 이면 `"mac2"`, `"t7"` 이면 null.
- Produces: `terms(raw) -> Term[]` — `raw` 는 `{ terminals, agents, panes, spaces }`(herdr 가 준 그대로). 터미널 차례를 지킨다.
  - 놓인 자리: `panes` 에서 `terminal` 이 그 주소인 항목의 `tab` 을 `tabs[].id` 로 가진 `spaces` 항목과 그 탭. `space` · `tab` 은 그 둘의 `name` 이고, pane 이 없으면 둘 다 null.
  - `machine` 은 놓인 스페이스의 `machine`(설계 §2). 놓인 스페이스가 없을 때만 `machineOf(address)`.
  - `pid` 는 `foreground.pid` 가 정수일 때만, `cwd` 는 `foreground.cwd`(없으면 그 터미널 pane 의 `cwd`, 그것도 없으면 터미널의 `cwd`).
  - `status` · `since` 는 `agents` 에서 주소가 같은 항목의 것. 없으면(`agents` 는 pane 이 있는 터미널만 싣는다) 그 터미널의 `status`(`error` 는 `blocked` 로, `done` 은 `idle` 로 — 결정 B45) · `status_ms`. 그것도 없으면 null.
  - `branch` 는 `panes` 에서 `terminal` 이 그 주소인 항목의 것.
  - `reason_kind` · `reason_text` 는 `report.kind` · `report.msg`. 글 앞의 `answer:` 는 뗀다.
  - `records` 는 `records`(없으면 `report.records`)의 값들에 열쇠를 `id` 로 붙인 목록.
  - `name` 은 `name`, 없으면 `title`, 없으면 주소.
- Produces: `foldersByMachine(list: Term[]) -> Map<string | null, string[]>` — 머신마다 `cwd` 가 있는 터미널의 폴더. 겹침 없이 처음 본 차례.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
import test from "node:test";
import assert from "node:assert/strict";
import { machineOf, terms, foldersByMachine } from "../herdr/lookout/shape.js";

const raw = {
  terminals: [
    { address: "t1", name: null, title: "claude", parent: null, labels: { role: "worker", epic: "E2" },
      foreground: { pid: 501, cwd: "/w/repo a" }, cwd: "/home", report: { kind: "question", msg: "answer: 어느 쪽? (가 · 나)" },
      records: { r9: { app: "claude-code", state: "working", title: "Task 3" } } },
    { address: "mac2/t4", name: "remote", parent: "mac2/t1", labels: {}, foreground: { pid: 501, cwd: "/srv/repo" } },
    { address: "t3", name: "shell", labels: {}, foreground: { cwd: "/w/repo a" } },
    { address: "t5", name: "bare", labels: {} },
    { address: "mac2/t9", name: "parked", labels: {}, foreground: { pid: 77, cwd: "/srv/other" } },
  ],
  agents: [{ address: "t1", status: "blocked", since: 1000 }, { address: "mac2/t4", status: "working", since: null }],
  panes: [{ terminal: "t1", tab: "tab1", cwd: "/w/repo a", branch: "feature/x" }, { terminal: "t5", tab: "tab1", cwd: "/w/other", branch: null },
          { terminal: "mac2/t4", tab: "mac2/tab1", cwd: "/srv/repo", branch: "main" }, { terminal: null, mod: "lookout", tab: "tab2" }],
  spaces: [{ id: "s1", name: "work", machine: null, tabs: [{ id: "tab1", name: "main" }, { id: "tab2", name: "2" }] },
           { id: "mac2/s1", name: "far", machine: "mac2", tabs: [{ id: "mac2/tab1", name: "1" }] }],
};

test("machineOf", () => {
  assert.equal(machineOf("mac2/t4"), "mac2");
  assert.equal(machineOf("t1"), null);
});

test("terms picks what the screen uses", () => {
  const [a, b, c, d, e] = terms(raw);
  assert.deepEqual([a.machine, a.pid, a.cwd, a.branch, a.role, a.epic], [null, 501, "/w/repo a", "feature/x", "worker", "E2"]);
  assert.deepEqual([a.status, a.since, a.reason_kind, a.reason_text], ["blocked", 1000, "question", "어느 쪽? (가 · 나)"]);
  assert.deepEqual(a.records, [{ id: "r9", app: "claude-code", state: "working", title: "Task 3" }]);
  assert.deepEqual([a.space, a.tab], ["work", "main"]);                        // 놓인 스페이스와 탭
  assert.deepEqual([b.machine, b.pid, b.parent, b.status, b.since, b.space, b.tab],
    ["mac2", 501, "mac2/t1", "working", null, "far", "1"]);
  assert.deepEqual([c.pid, c.status, c.name, c.space, c.tab], [null, null, "shell", null, null]);   // 상태도 pane 도 없다
  assert.deepEqual([d.cwd, d.branch], ["/w/other", null]);                     // 폴더는 pane 에서
  assert.deepEqual([e.machine, e.space], ["mac2", null]);                      // pane 이 없으면 머신은 주소에서
});

test("the machine comes from the space the terminal sits in", () => {           // 설계 §2
  const moved = { ...raw, spaces: [{ ...raw.spaces[0], machine: "mac3" }, raw.spaces[1]] };
  assert.equal(terms(moved)[0].machine, "mac3");
});

test("folders are grouped by machine without repeats", () => {
  const got = foldersByMachine(terms(raw));
  assert.deepEqual(got.get(null), ["/w/repo a", "/w/other"]);
  assert.deepEqual(got.get("mac2"), ["/srv/repo", "/srv/other"]);
});

test("missing lists do not throw", () => {
  assert.deepEqual(terms({ terminals: [], agents: [], panes: [], spaces: [] }), []);
  assert.equal(terms({ terminals: [{ address: "t9" }], agents: [], panes: [], spaces: [] })[0].records.length, 0);
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_shape.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다** — Task 1 Step 4 에서 본 칸 이름에 맞춘다. 다르면 이 모듈만 고친다.

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_shape.test.mjs`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/shape.js plugins/spec-distill/tests/lookout_shape.test.mjs
git commit -m "feat(spec-distill): Lookout 이 herdr 의 터미널 정보에서 쓰는 값만 고른다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 9: `store.js` — 받은 수집 결과 간직하기

**AC:** AC17 · AC8 의 「찾지 못한 머신」 · 넘김 글 1 · 2 · 3 · 5(판정 R17 · R28 · R30) · 넘김 글 4 의 화면 몫(빈 채로 온 레포).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/store.js`
- Test: `plugins/spec-distill/tests/lookout_store.test.mjs`

**Interfaces:**
- Produces: `KNOWN_SCHEMA = 2`.
- Produces: `accept(prev: MachineState | null, doc, { github: boolean, at: number }) -> MachineState` — 수집기 출력 하나를 받는다. `github` 은 이번 수집이 GitHub 을 물었는지다.
  - `schema`: `doc.schema` 가 `KNOWN_SCHEMA` 보다 크면 `"newer"`, 작으면 `"older"`, 같으면 `"same"`.
  - GitHub 을 묻지 않은 수집(`github: false`)이면 레포마다(`common` 으로 맞춘다) 앞 값을 잇는다: `github` · `github_state` 는 앞의 것, 로드맵(`key`)의 `issues` 는 앞의 것. `github_at` · `github_notes` 는 그대로 둔다.
  - GitHub 을 물은 수집이면 `github_at` 은 `at`, `github_notes` 는 레포마다 그 레포의 `part: "github"` 사유 글들. 그 레포의 `github_state` 가 `"failed"` 이고 앞 값의 `github` 이 있으면 앞의 `github` 을 두고, 로드맵의 `issues` 도 앞의 것을 둔다.
  - 에픽(`id`)의 PR 과 머지 수는 수집기가 낸 `prs_read` 만 보고 가른다(결정 B49). 참이면 이번 값 그대로다. 참이 아니면(칸이 없는 옛 수집기도) 이번 PR 에 앞 값을 잇는다: 이번에 없는 PR(`number`)은 덧붙이고, `opened_at` · `merged_at` · `url` 이 null 이거나 상태가 `unknown` 이면 앞의 것을 쓰고, 머지됐다고 알던 PR 은 PR 캐시가 다른 상태를 내도 머지된 것으로 둔다. 이은 것이 있으면 `merged` 를 다시 센다(`total` 이 0 이면 PR 만 잇고 세지 않는다). 로드맵에 사유가 있고 에픽이 실리지 않았으면 앞 에픽을 `epics_lost`(화면 안의 칸)에 간직해 다음 수집에 잇는다. 앞에서도 답을 받은 적이 없으면 `prs_unread: true` 를 붙인다(화면 안의 칸 — 수집기 출력에는 없다).
  - 사유가 실린 로드맵은 앞 값을 둔다: 앞 자료에 있던 로드맵이 새 자료에 없고, 그 레포의 `problems` 에 `part: "roadmap"` 이고 `ref` 가 그 로드맵의 `path` 이거나 `""` 인 줄이 있으면, 앞의 로드맵 항목을 `stale: true` 와 함께 넣는다. 사유 없이 사라진 로드맵은 넣지 않는다.
  - 세션을 싣지 못한 레포: 그 레포에 걸린 `part: "sessions"` 줄이 있으면(`repo` 가 null 인 줄은 모든 레포에 걸린다 — 세션 목록 자체를 받지 못했다) 그 레포에 `sessions_unread: true` 를 붙이고, 앞 자료에 같은 `common` 의 레포가 있으면 `sessions` 는 앞의 것을 둔다.
  - 레포의 `name` · `top` · `github_url` 이 null 이면 앞 자료의 같은 레포 값을 쓴다(읽기를 시작하지 못한 레포는 이 칸들이 비어 온다 — Task 3 · 넘김 글 2).
  - `problems` 의 줄이 어느 레포의 것인지는 `repo` 가 그 레포의 `top` 이거나 `folders` 에 있는지로 가른다.
- Produces: `failed(prev, why: string, at) -> MachineState` — 명령이 실패했거나 출력을 읽지 못했다. `doc` · `github_at` · `github_notes` 는 앞의 것, `error` 는 `why`.
- Produces: `notFound(folders: string[], why: string, at) -> MachineState` — `doc` 은 null, `missing` 은 `{ folders, why }`.
- Produces: `problemsOf(state, repo | null) -> [{ part, ref, reason }]` — 그 레포의 사유 줄. `repo` 가 null 이면 어느 레포의 것도 아닌 줄(`repo` 가 null 이거나 어느 레포의 `top` · `folders` 에도 없는 폴더) — 화면이 머신 아래에 보인다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`doc(…)` 은 시험 파일의 도우미다 — 레포 하나(`name: "w"` · `common: "/w/.git"` · `top: "/w"` · `folders: ["/w", "/w/sub"]` · `sessions: []`)와 로드맵 둘(`alpha` · `beta`), `alpha` 에 에픽 `E1`(PR #7)을 가진 출력을 만들고 인자로 받은 것만 덮어쓴다. 에픽의 `prs_read` 는 `github_state` 가 `"ok"` 면 참이다.

```js
test("schema newer, older, same", () => {
  assert.equal(accept(null, doc({ schema: 3 }), { github: true, at: 1 }).schema, "newer");
  assert.equal(accept(null, doc({ schema: 1 }), { github: true, at: 1 }).schema, "older");
  assert.equal(accept(null, doc({ schema: KNOWN_SCHEMA }), { github: true, at: 1 }).schema, "same");
});

test("a no-github collection keeps what the last github collection read", () => {
  const first = accept(null, doc({ github: { login: "me", open_issues: 3, prs: [{ number: 7 }], prs_more: false },
    issues: [{ number: 12 }], pr: { number: 7, opened_at: "2026-01-01T00:00:00Z", merged_at: null, url: "https://github.com/o/r/pull/7" } }),
    { github: true, at: 100 });
  const next = accept(first, doc({ github: null, github_state: "skipped", github_url: null, issues: [],
    pr: { number: 7, opened_at: null, merged_at: null, url: null } }), { github: false, at: 200 });
  const repo = next.doc.repos[0];
  assert.equal(repo.github.open_issues, 3);
  assert.equal(repo.github_state, "ok");
  assert.equal(repo.github_url, "https://github.com/o/r");
  assert.deepEqual(repo.roadmaps[0].issues, [{ number: 12 }]);
  assert.equal(repo.roadmaps[0].epics[0].prs[0].opened_at, "2026-01-01T00:00:00Z");
  assert.deepEqual([next.at, next.github_at], [200, 100]);
});

test("carry-over is keyed by repo, roadmap and epic — not by position", () => {
  const first = accept(null, doc({ common: "/w/.git", pr: { number: 7, opened_at: "A" } }), { github: true, at: 1 });
  const other = accept(first, doc({ common: "/elsewhere/.git", github: null, github_state: "skipped", pr: { number: 7, opened_at: null } }),
    { github: false, at: 2 });
  assert.equal(other.doc.repos[0].github, null);
  assert.equal(other.doc.repos[0].roadmaps[0].epics[0].prs[0].opened_at, null);
});

test("a roadmap that dropped out with a reason keeps its last value", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const timedOut = doc({ roadmaps: ["alpha"], problems: [{ repo: "/w", part: "roadmap", ref: "docs/roadmaps/beta/roadmap.md", reason: "TimedOut" }] });
  const got = accept(first, timedOut, { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, Boolean(r.stale)]), [["alpha", false], ["beta", true]]);
});

test("a roadmap that is simply gone is dropped", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const got = accept(first, doc({ roadmaps: ["alpha"] }), { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => r.key), ["alpha"]);
});

test("a repo-wide reason keeps every roadmap, matched by a received folder too", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const empty = doc({ roadmaps: [], problems: [{ repo: "/w/sub", part: "roadmap", ref: "", reason: "전체 시간" }] });
  const got = accept(first, empty, { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, r.stale]), [["alpha", true], ["beta", true]]);
});

test("a repo that came back blank keeps its last sessions and name", () => {      // 넘김 글 4 — 전체 시간이 다 된 레포
  const first = accept(null, doc({ sessions: [{ pid: 10, session_id: "s-cond" }] }), { github: true, at: 1 });
  const blank = doc({ name: null, top: null, roadmaps: [], sessions: [],
    problems: [{ repo: "/w/sub", part: "roadmap", ref: "", reason: "전체 시간" }, { repo: "/w/sub", part: "sessions", ref: "", reason: "전체 시간" }] });
  const repo = accept(first, blank, { github: false, at: 2 }).doc.repos[0];
  assert.deepEqual([repo.name, repo.top, repo.sessions_unread], ["w", "/w", true]);
  assert.deepEqual(repo.sessions.map((s) => s.session_id), ["s-cond"]);
  assert.deepEqual(repo.roadmaps.map((r) => [r.key, r.stale]), [["alpha", true], ["beta", true]]);
});

test("sessions that could not be listed at all are marked on every repo", () => {
  const none = accept(null, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "claude 없음" }] }), { github: true, at: 1 });
  assert.deepEqual([none.doc.repos[0].sessions_unread, none.doc.repos[0].sessions], [true, []]);     // 앞 값이 없으면 빈 채로
  const fine = accept(none, doc({ sessions: [{ pid: 1, session_id: "s" }] }), { github: true, at: 2 });
  assert.equal(Boolean(fine.doc.repos[0].sessions_unread), false);
  const again = accept(fine, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "claude 없음" }] }), { github: true, at: 3 });
  assert.deepEqual(again.doc.repos[0].sessions.map((s) => s.session_id), ["s"]);
});

test("reasons no repo owns belong to the machine", () => {
  const got = accept(null, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "가" },
    { repo: "/nowhere", part: "roadmap", ref: "", reason: "나" }, { repo: "/w/sub", part: "epic", ref: "E1", reason: "다" }] }), { github: true, at: 1 });
  assert.deepEqual(problemsOf(got, null).map((p) => p.reason), ["가", "나"]);
  assert.deepEqual(problemsOf(got, got.doc.repos[0]).map((p) => p.reason), ["다"]);
});

test("github notes come from the last collection that asked", () => {
  const asked = accept(null, doc({ problems: [{ repo: "/w", part: "github", ref: "", reason: "일부" }] }), { github: true, at: 1 });
  assert.deepEqual(asked.github_notes["/w/.git"], ["일부"]);
  const later = accept(asked, doc({ github: null, github_state: "skipped" }), { github: false, at: 2 });
  assert.deepEqual(later.github_notes["/w/.git"], ["일부"]);
  const clean = accept(later, doc({}), { github: true, at: 3 });
  assert.deepEqual(clean.github_notes["/w/.git"] ?? [], []);
});

test("a failed github read keeps the last github block", () => {
  const first = accept(null, doc({ github: { login: "me", open_issues: 3, prs: [], prs_more: false } }), { github: true, at: 1 });
  const bad = accept(first, doc({ github: null, github_state: "failed", problems: [{ repo: "/w", part: "github", ref: "", reason: "인증" }] }),
    { github: true, at: 2 });
  assert.equal(bad.doc.repos[0].github.open_issues, 3);
  assert.deepEqual(bad.github_notes["/w/.git"], ["인증"]);
});

test("failed keeps the document and says why; notFound has no document", () => {   // Review Focus 2
  const first = accept(null, doc({}), { github: true, at: 1 });
  const bad = failed(first, "출력이 JSON 이 아니다", 9);
  assert.deepEqual([bad.doc === first.doc, bad.error, bad.github_at], [true, "출력이 JSON 이 아니다", 1]);
  assert.equal(failed(null, "x", 9).doc, null);
  const none = notFound(["/a", "/b"], "설치 기록 없음", 9);
  assert.deepEqual([none.doc, none.missing.folders], [null, ["/a", "/b"]]);
});

test("unknown fields and missing lists do not throw", () => {                     // AC17 — 아는 칸만
  const odd = { schema: 9, collected_at: "x", repos: [{ common: "/w/.git", extra: 1 }], brand_new: {} };
  const got = accept(null, odd, { github: true, at: 1 });
  assert.equal(got.schema, "newer");
  assert.deepEqual(problemsOf(got, got.doc.repos[0]), []);
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_store.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다** — 받은 `doc` 을 고치지 않고 새 값을 만든다. 없는 목록(`repos` · `roadmaps` · `epics` · `prs` · `problems`)은 빈 목록으로 읽는다.

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_store.test.mjs`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/store.js plugins/spec-distill/tests/lookout_store.test.mjs
git commit -m "feat(spec-distill): Lookout 이 받은 수집 결과를 간직한다 — 출력 꼴 번호 · 앞 값 잇기" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 10: `sessions.js` 와 `waiting.js` — 세션 잇기 · 역할 · 입력 대기

**AC:** AC4 의 화면 몫 · AC6 · AC29 · AC22 의 차례 · AC27 · AC28 의 계산.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/sessions.js` · `plugins/spec-distill/herdr/lookout/waiting.js`
- Test: `plugins/spec-distill/tests/lookout_sessions.test.mjs` · `plugins/spec-distill/tests/lookout_waiting.test.mjs`

**Interfaces:**
- Consumes: Task 8 의 `Term`, Task 9 의 `MachineState`.
- Produces: `sessions(list: Term[], states: Map<string | null, MachineState>) -> Session[]`
  - 잇기: 같은 머신의 수집 결과 안에서 `sessions[].pid` 가 `Term.pid` 와 같은 항목이 `record` 다.
  - 세션으로 보이는 터미널: `status` 가 null 이 아니거나 `record` 가 있는 것. 그 밖의 터미널(셸 등)은 결과에 넣지 않는다.
  - `repo`: `record` 가 있으면 그것이 든 레포. 없으면 `cwd` 가 그 머신 어느 레포의 `folders` 에 글자 그대로 있는 레포. 없으면 null.
  - `role_kind` 와 맡은 곳

| 차례 | 조건 | `role_kind` | `roadmap` · `epic_id` |
|---|---|---|---|
| 1 | `record.session_id` 가 그 레포 어느 로드맵의 `conductor_session` 과 같다 | `conductor` | 그 로드맵 · null |
| 2 | 꼬리표 `role` 이 `worker` | `worker` | 부모 터미널이 지휘자이고 그 지휘자와 머신 · 레포(`common`)가 같으면 그 지휘자의 로드맵과 꼬리표 `epic`. 아니면 둘 다 null(결정 B24 — 꼬리표만으로 로드맵을 짐작하지 않는다 · 로드맵 열쇠는 「레포/로드맵」 이다 — 설계 §2) |
| 3 | 그 밖 | `session` | `branch` 가 그 레포의 에픽 브랜치(`epics[].branches[].branch`)와 같은 에픽이 정확히 하나면 그 로드맵과 에픽, `guessed: true`. 아니면 둘 다 null |

- Produces: `counts(list: Session[]) -> { blocked, working, done }` — `status` 가 null 인 줄은 세지 않는다(§7).
- Produces: `conductorGone(repo, roadmap, list: Session[]) -> boolean` — `conductor_session` 이 적혀 있는데 그 번호의 `record` 를 가진 세션도, 수집기가 낸 그 레포의 `sessions` 에 그 번호도 없다(herdr 밖이나 tmux 안에서 도는 세션은 수집기만 안다). 그 레포의 세션을 이번에 싣지 못했으면(`repo.sessions_unread`) 거짓이다 — 읽지 못한 것을 「없다」 고 말하지 않는다.
- Produces: `waiting(list: Session[]) -> Session[]` — `status` 가 `blocked` 인 것만. `since` 가 작은 것부터, `since` 가 null 인 것은 그 뒤에 받은 차례로.
- Produces: `reason(s: Session) -> { from: "herdr" | "claude" | "none", text: string | null, question: boolean }` — herdr 가 알린 글이 있으면 그것, 없으면 `record.waiting_for`, 둘 다 없으면 `from: "none"`. `question` 은 `record.question` 이 있는지다.
- Produces: `options(s: Session, collectedAt: string | null) -> questions[] | null` — 질문이고, `since` 가 null 이 아니고, `collectedAt` 을 시각으로 읽을 수 있고, 그 시각이 `since` 보다 뒤일 때만 `record.question.questions`. 아니면 null.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`state(…)` · `term(…)` 은 시험 파일의 도우미다. 기본 자료: 이 컴퓨터의 레포 하나(`common: "/w/.git"` · `folders: ["/w"]`), 로드맵 `alpha`(`conductor_session: "s-cond"`, 에픽 `E1` 브랜치 `feature/one` · `E2` 브랜치 `feature/two`)와 `beta`(에픽 `E1` 브랜치 `feature/b-one`), 수집기 세션 `{pid: 10, session_id: "s-cond"}` · `{pid: 11, session_id: "s-w1"}` · `{pid: 12, session_id: "s-plain"}`.

```js
test("roles: conductor by the mark, worker by the label, the rest are sessions", () => {      // AC6
  const got = sessions([term("t1", { pid: 10 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
                        term("t3", { pid: 12 })], states());
  assert.deepEqual(got.map((s) => [s.address, s.role_kind, s.roadmap, s.epic_id]),
    [["t1", "conductor", "alpha", null], ["t2", "worker", "alpha", "E2"], ["t3", "session", null, null]]);
});

test("a conductor without workers is still a conductor", () => {                              // AC6
  assert.equal(sessions([term("t1", { pid: 10 })], states())[0].role_kind, "conductor");
});

test("a worker whose parent is not a live conductor has no roadmap", () => {                  // AC29 · B24
  const orphan = sessions([term("t2", { pid: 11, role: "worker", epic: "E1", parent: "t9" })], states())[0];
  assert.deepEqual([orphan.role_kind, orphan.roadmap, orphan.epic_id, orphan.repo.common], ["worker", null, null, "/w/.git"]);
  const underPlain = sessions([term("t3", { pid: 12 }), term("t2", { pid: 11, role: "worker", epic: "E1", parent: "t3" })], states())[1];
  assert.equal(underPlain.roadmap, null);
});

test("a plain session is tied to an epic only by an unambiguous branch", () => {              // §7
  const tied = sessions([term("t3", { pid: 12, branch: "feature/two" })], states())[0];
  assert.deepEqual([tied.roadmap, tied.epic_id, tied.guessed], ["alpha", "E2", true]);
  const twice = states({ betaBranch: "feature/two" });                                        // 두 로드맵에 같은 브랜치
  assert.equal(sessions([term("t3", { pid: 12, branch: "feature/two" })], twice)[0].epic_id, null);
});

test("pid joins only inside the same machine", () => {                                        // Review Focus 3
  const got = sessions([term("mac2/t1", { pid: 10 })], states())[0];
  assert.deepEqual([got.record, got.role_kind, got.repo], [null, "session", null]);
});

test("terminals that are neither agents nor known sessions are not listed", () => {
  const got = sessions([term("t7", { pid: 999, status: null }), term("t8", { pid: 12, status: null })], states());
  assert.deepEqual(got.map((s) => s.address), ["t8"]);          // 수집기가 아는 세션은 상태를 몰라도 보인다
});

test("counts leave out sessions with no reported status", () => {                             // §7
  const got = counts(sessions([term("t1", { pid: 10, status: "blocked" }), term("t2", { pid: 11, status: "working" }),
                               term("t3", { pid: 12, status: null }), term("t4", { status: "done" })], states()));
  assert.deepEqual(got, { blocked: 1, working: 1, done: 1 });
});

test("conductorGone — and never when the sessions could not be read", () => {
  const alive = states();
  const gone = new Map([[null, machine(SESSIONS.filter((x) => x.session_id !== "s-cond"))]]);
  const [repo, left] = [alive, gone].map((m) => m.get(null).doc.repos[0]);
  const alpha = repo.roadmaps[0];
  assert.equal(conductorGone(left, alpha, sessions([term("t3", { pid: 12 })], gone)), true);
  assert.equal(conductorGone(repo, alpha, sessions([term("t1", { pid: 10 })], alive)), false);
  assert.equal(conductorGone(repo, alpha, sessions([term("t3", { pid: 12 })], alive)), false);   // herdr 터미널에 없어도 수집기는 안다
  assert.equal(conductorGone(left, { key: "x", conductor_session: null }, []), false);
  assert.equal(conductorGone({ ...left, sessions_unread: true }, alpha, []), false);
});
```

```js
test("waiting is oldest first; unknown start goes last", () => {                              // AC22 · §8
  const list = [s("a", { status: "blocked", since: 300 }), s("b", { status: "blocked", since: null }),
                s("c", { status: "working", since: 1 }), s("d", { status: "blocked", since: 100 }),
                s("e", { status: "blocked", since: null })];
  assert.deepEqual(waiting(list).map((x) => x.address), ["d", "a", "b", "e"]);
});

test("reason: herdr first, then waiting_for, then nothing", () => {                           // AC28 · B29
  assert.deepEqual(reason(s("a", { reason_text: "어느 쪽?", record: { waiting_for: "input needed", question: {} } })),
    { from: "herdr", text: "어느 쪽?", question: true });
  assert.deepEqual(reason(s("b", { record: { waiting_for: "permission prompt", question: null } })),
    { from: "claude", text: "permission prompt", question: false });
  assert.deepEqual(reason(s("c", { record: null })), { from: "none", text: null, question: false });
});

test("options only when the read is later than the wait began", () => {                       // AC28 · Review Focus 5
  const q = { asked_at: "2026-01-01T00:00:00Z", questions: [{ multi_select: false, options: [{ label: "가", description: "" }] }] };
  const at = (ms) => new Date(ms).toISOString();
  const asking = (since) => s("a", { status: "blocked", since, record: { question: q, waiting_for: null } });
  assert.deepEqual(options(asking(1000), at(2000)), q.questions);
  assert.equal(options(asking(3000), at(2000)), null);          // 수집이 먼저 — 앞 질문의 선택지일 수 있다
  assert.equal(options(asking(2000), at(2000)), null);          // 같은 때는 뒤가 아니다
  assert.equal(options(asking(null), at(2000)), null);          // 언제부터인지 모른다
  assert.equal(options(asking(1000), "어제쯤"), null);           // 시각을 읽을 수 없다
  assert.equal(options(asking(1000), null), null);
  assert.equal(options(s("b", { status: "blocked", since: 1000, record: { question: null } }), at(2000)), null);
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_sessions.test.mjs plugins/spec-distill/tests/lookout_waiting.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: 위와 같다.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/sessions.js plugins/spec-distill/herdr/lookout/waiting.js plugins/spec-distill/tests/lookout_sessions.test.mjs plugins/spec-distill/tests/lookout_waiting.test.mjs
git commit -m "feat(spec-distill): Lookout 의 세션 잇기 · 역할 · 입력 대기 계산" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 11: `github.js` 와 `board.js` — PR 묶기 · 단계 칸 · 머지 수

**AC:** AC21 의 화면 몫 · AC26 · AC15 의 링크 · 결정 B34 · B35.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/github.js` · `plugins/spec-distill/herdr/lookout/board.js`
- Test: `plugins/spec-distill/tests/lookout_github.test.mjs` · `plugins/spec-distill/tests/lookout_board.test.mjs`

**Interfaces:**
- Produces: `GROUPS = ["fix", "review", "ready", "waiting", "draft"]` — 보이는 차례(고칠 것 · 리뷰할 것 · 머지 준비 · 기다리는 중 · 초안).
- Produces: `groupOf(pr, login: string | null) -> string` — 아래 차례로 먼저 맞는 곳(§8). GitHub 의 낱말은 수집기가 실은 그대로다.

| 차례 | 조건 | 묶음 |
|---|---|---|
| 1 | `draft` 가 참 | `draft` |
| 2 | `author` 가 `login` 이고, `ci` 가 `FAILURE` · `ERROR` 이거나 `mergeable` 이 `CONFLICTING` 이거나 `merge_state` 가 `DIRTY` 이거나 `review_decision` 이 `CHANGES_REQUESTED` | `fix` |
| 3 | `review_requests` 에 `login` 이 있다 | `review` |
| 4 | `merge_state` 가 `CLEAN` · `HAS_HOOKS` 이고 `ci` 가 `SUCCESS` 이거나 null | `ready` |
| 5 | 그 밖 | `waiting` |

  `login` 이 null 이면 2 · 3 은 맞지 않는다.
- Produces: `grouped(prs, login) -> { fix, review, ready, waiting, draft }` — 묶음 안은 받은 차례.
- Produces: `ciOf(pr) -> "pass" | "running" | "fail" | null` — `SUCCESS` → pass · `PENDING` · `EXPECTED` → running · `FAILURE` · `ERROR` → fail · 그 밖 null.
- Produces: `mergeOf(pr) -> "conflict" | "behind" | "blocked" | "ready" | null` — `mergeable` `CONFLICTING` 또는 `merge_state` `DIRTY` → conflict · `BEHIND` → behind · `BLOCKED` → blocked · `CLEAN` · `HAS_HOOKS` → ready · 그 밖 null.
- Produces: `reviewOf(pr) -> "approved" | "changes" | "required" | null`.
- Produces: `safeUrl(url) -> string | null` — 글이고 `https://github.com/` 로 시작할 때만 그 글.
- Produces: `openCount(states, folders) -> { n, more }` — 모든 레포의 열린 PR 수와, 다 읽지 못했거나 아직 받지 못한 레포 · 머신이 있는지. `folders`(머신 → 지금 터미널이 열린 폴더들) 는 마지막 수집이 실패한 머신에서만 앞서 받은 문서와 견준다 — 레포의 `folders` 에도 `skipped` 에도 없는 폴더는 아직 받지 못한 것이다. GitHub 자료를 받은 레포가 하나도 없고 받지 못한 것이 있으면 `n` 은 null 이다(결정 B48).
- Produces: `COLUMNS = ["wait", "design", "plan", "build", "done"]`.
- Produces: `columnOf(stage: string | null) -> string | null` — 대기 · 준비 → wait · 「설계」 로 시작 → design · 「계획」 으로 시작 → plan · 구현 중 · 구현 끝 · PR · 「일부 머지」 로 시작 · 진행 중 · 결과 받음 → build · 머지됨 · 끝남 → done · 「알 수 없음」 과 그 밖의 낱말 → null.
- Produces: `mergeCount(epic, cut: boolean) -> { merged, total, over, atLeast } | null` — `over` 는 `merged > total`, `atLeast` 는 `cut` 이거나 에픽에 `prs_unread`(Task 9)가 있을 때 참. `prs_unread` 인데 `merged` 가 0 이면 `merged` 를 null 로 낸다(결정 B48). `merged` 와 `total` 이 둘 다 0 이면 null(보이지 않는다). `cut` 은 그 레포의 `github_notes` 가 하나라도 있는지다.
- Produces: `stageBar(roadmaps) -> { wait, design, plan, build, done, unknown }` — team 형식 로드맵은 세지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
const pr = (over) => ({ number: 1, author: "me", draft: false, ci: "SUCCESS", merge_state: "BLOCKED", mergeable: "MERGEABLE",
  review_decision: null, review_requests: [], review_request_teams: [], ...over });

test("each PR lands in exactly one group, first match wins", () => {                // AC21 · §8
  const cases = [
    [pr({ draft: true, ci: "FAILURE" }), "draft"],                                  // 초안이 먼저
    [pr({ ci: "FAILURE" }), "fix"], [pr({ ci: "ERROR" }), "fix"],
    [pr({ mergeable: "CONFLICTING" }), "fix"], [pr({ merge_state: "DIRTY" }), "fix"],
    [pr({ review_decision: "CHANGES_REQUESTED" }), "fix"],
    [pr({ author: "you", ci: "FAILURE" }), "waiting"],                              // 남이 만든 PR 의 실패
    [pr({ author: "you", review_requests: ["me"] }), "review"],
    [pr({ author: "you", review_request_teams: ["me"] }), "waiting"],               // 팀으로 온 요청은 세지 않는다
    [pr({ author: "me", ci: "FAILURE", review_requests: ["me"] }), "fix"],          // 고칠 것이 리뷰할 것보다 먼저
    [pr({ merge_state: "CLEAN" }), "ready"], [pr({ merge_state: "HAS_HOOKS", ci: null }), "ready"],
    [pr({ merge_state: "CLEAN", ci: "PENDING" }), "waiting"],
    [pr({ merge_state: "BEHIND" }), "waiting"], [pr({ merge_state: null, ci: null, mergeable: null }), "waiting"],
  ];
  for (const [p, want] of cases) assert.equal(groupOf(p, "me"), want, JSON.stringify(p));
  assert.equal(groupOf(pr({ ci: "FAILURE" }), null), "waiting");                    // 누가 조회했는지 모른다
});

test("grouped keeps order and loses nothing", () => {
  const prs = [pr({ number: 1, draft: true }), pr({ number: 2, ci: "FAILURE" }), pr({ number: 3, ci: "FAILURE" }), pr({ number: 4 })];
  const got = grouped(prs, "me");
  assert.deepEqual(got.fix.map((p) => p.number), [2, 3]);
  assert.equal(GROUPS.reduce((n, g) => n + got[g].length, 0), prs.length);
  assert.deepEqual(GROUPS, ["fix", "review", "ready", "waiting", "draft"]);
});

test("marks follow GitHub's words; unknown words give no mark", () => {
  assert.deepEqual(["SUCCESS", "PENDING", "EXPECTED", "FAILURE", "ERROR", null, "NEW_WORD"].map((ci) => ciOf(pr({ ci }))),
    ["pass", "running", "running", "fail", "fail", null, null]);
  assert.deepEqual(["DIRTY", "BEHIND", "BLOCKED", "CLEAN", "HAS_HOOKS", "UNSTABLE", null].map((m) => mergeOf(pr({ merge_state: m }))),
    ["conflict", "behind", "blocked", "ready", "ready", null, null]);
  assert.equal(mergeOf(pr({ mergeable: "CONFLICTING", merge_state: "BLOCKED" })), "conflict");
  assert.deepEqual(["APPROVED", "CHANGES_REQUESTED", "REVIEW_REQUIRED", null].map((r) => reviewOf(pr({ review_decision: r }))),
    ["approved", "changes", "required", null]);
});

test("only github.com links are links", () => {                                     // AC15 · Review Focus 4
  assert.equal(safeUrl("https://github.com/o/r/pull/7"), "https://github.com/o/r/pull/7");
  for (const bad of ["http://github.com/o/r", "https://github.com.evil.example/o", "https://example.com", "javascript:alert(1)",
                     " https://github.com/o/r", "", null, undefined, 7]) assert.equal(safeUrl(bad), null, String(bad));
});

test("openCount adds repos and remembers an unfinished list", () => {               // AC26
  assert.deepEqual(openCount(statesWith([{ prs: [1, 2], prs_more: false }, { prs: [3], prs_more: true }, null])), { n: 3, more: true });
  assert.deepEqual(openCount(statesWith([])), { n: 0, more: false });
});
```

```js
test("stage words fall into five columns; the rest stay out", () => {               // §3
  const want = { 대기: "wait", 준비: "wait", "설계 중": "design", 계획: "plan", "구현 중": "build", "구현 끝": "build", PR: "build",
    "일부 머지 3/4": "build", "진행 중": "build", "결과 받음": "build", 머지됨: "done", 끝남: "done" };
  for (const [stage, col] of Object.entries(want)) assert.equal(columnOf(stage), col, stage);
  for (const stage of ["알 수 없음", "처음 보는 낱말", "", null]) assert.equal(columnOf(stage), null, String(stage));
});

test("merge count: plain, at least, over", () => {                                  // 결정 B34 · B35
  assert.deepEqual(mergeCount({ merged: 1, total: 3 }, false), { merged: 1, total: 3, over: false, atLeast: false });
  assert.deepEqual(mergeCount({ merged: 1, total: 3 }, true), { merged: 1, total: 3, over: false, atLeast: true });
  assert.deepEqual(mergeCount({ merged: 3, total: 2 }, false), { merged: 3, total: 2, over: true, atLeast: false });
  assert.equal(mergeCount({ merged: 3, total: 3 }, false).over, false);
  assert.equal(mergeCount({ merged: 0, total: 0 }, false), null);
  assert.deepEqual(mergeCount({ merged: 0, total: 0 }, true), null);
});

test("stage bar counts every epic once and skips team roadmaps", () => {
  const roadmaps = [{ layout: null, epics: [{ stage: "대기" }, { stage: "PR" }, { stage: "머지됨" }, { stage: "알 수 없음" }] },
                    { layout: "team", epics: [{ stage: "구현 중" }] }];
  assert.deepEqual(stageBar(roadmaps), { wait: 1, design: 0, plan: 0, build: 1, done: 1, unknown: 1 });
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_github.test.mjs plugins/spec-distill/tests/lookout_board.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: 위와 같다.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/github.js plugins/spec-distill/herdr/lookout/board.js plugins/spec-distill/tests/lookout_github.test.mjs plugins/spec-distill/tests/lookout_board.test.mjs
git commit -m "feat(spec-distill): Lookout 의 PR 묶기 · 단계 칸 · 머지 수 계산" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 12: 수집 부르기 — `schedule.js` · `collector.js` · `main.js` 의 주기

**AC:** AC8 · §4(사용자 결정 B28) · AC7 의 자료 몫.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/schedule.js` · `plugins/spec-distill/herdr/lookout/collector.js`
- Modify: `plugins/spec-distill/herdr/lookout/main.js`
- Test: `plugins/spec-distill/tests/lookout_schedule.test.mjs` · `plugins/spec-distill/tests/lookout_collector.test.mjs`

**Interfaces:**
- Consumes: Task 7 의 `boot.py`, Task 8 의 `foldersByMachine`, Task 9 의 `accept` · `failed` · `notFound`.
- Produces: `schedule.js`
  - `EVERY = 60000` · `GITHUB_EVERY = 300000` · `EXEC_TIMEOUT = 180000`(ms).
  - `due(clock: { running, finished_at, visible }, now) -> boolean` — 돌고 있지 않고, 화면이 보이고(창 · 탭), 한 번도 끝난 적이 없거나 끝난 뒤 `EVERY` 가 지났을 때 참.
  - `wantsGithub(state: MachineState | null, now, manual: boolean) -> boolean` — 사용자가 「새로 고침」 을 눌렀거나, GitHub 을 물은 적이 없거나, 물은 뒤 `GITHUB_EVERY` 가 지났을 때 참.
- Produces: `collector.js`(herdr 를 부르지 않는다)
  - `argv(boot: string, folders: string[], opts: { github: boolean }) -> string[]` — `python3` 에 넘길 인자: `["-c", boot, "status", ...(github ? [] : ["--no-github"]), ...folders]`. 그 밖의 인자는 없다(결정 B37).
  - `parse(result: { code, stdout, stderr }) -> { kind: "ok", doc } | { kind: "not-found", why } | { kind: "failed", why }` — 종료 코드 3 이면 `not-found`(이유는 표준 오류의 첫 줄), 0 이고 표준 출력이 `repos` 목록과 정수 `schema` 를 가진 JSON 객체면 `ok`, 그 밖은 `failed`(이유는 종료 코드와 표준 오류에서 까닭이 든 줄 — 파이썬 오류와 인자 오류는 마지막 줄, 그 밖은 첫 줄. 받은 내용을 읽지 못했으면 그 사실).
- Produces: `main.js` 의 주기
  - 시작 글은 처음 한 번 `readTextFile(<herdr 홈>/mods/lookout/boot.py)` 로 읽는다.
  - 머신 하나의 수집: `exec("python3", argv(…), { on: <머신>, timeout: EXEC_TIMEOUT })` 를 부르고 `parse` 한다. `exec` 가 거절하면(머신에 닿지 못함 · `python3` 없음) 그 이유로 `failed`.
  - 1초 타이머가 「지난 시간」 글을 다시 그리고, `due` 가 참이면 한 번의 수집을 시작한다: `foldersByMachine` 의 머신마다 위 수집을 함께 부르고, 끝난 머신부터 `accept` · `notFound` · `failed` 로 `this.states` 를 바꾼 뒤 다시 그린다. 모든 머신이 끝나야 다음 수집을 시작할 수 있다(겹쳐 돌지 않는다).
  - 폴더가 하나도 없는 머신에는 수집기를 부르지 않고, 수집을 시작할 때 그 머신의 앞 자료를 지운다(설계 Non-goals). 연결이 끊긴 머신은 터미널이 목록에 남으므로 여기 들지 않는다 — 실패한 수집으로 앞 값을 둔다(결정 13).
  - 화면이 보이는지는 `window()?.visible` 과, 탭이면 `panes()` · `spaces()` 로 Lookout 탭이 앞에 있는지로 본다. 덮개는 창만 본다.
  - 떠 있는 사본(탭 · 덮개)이 둘 이상이어도 수집은 한 번에 하나만 돈다. 그동안 모든 사본이 「갱신 중」 을 보인다. 수집 중에 닫은 사본은 자리를 비우지만 이미 띄운 수집기는 끝까지 돈다 — 바로 다시 열면 그 수집기와 새 수집기가 함께 돌 수 있다(사용자 결정 B50).
  - 「새로 고침」 은 돌고 있지 않을 때만 바로 한 번 시작하고 GitHub 도 다시 묻는다.
  - `checking()` 이거나 떠 있는 블록(`placement()` 이 null 이 아님)이면 수집기를 부르지 않는다.
  - `exec` 는 이 한 자리에서만 부른다. 화면을 연 쪽이 준 값으로 수집기를 고르지 않는다 — 화면이 `props()` 에서 읽는 것은 `props().overlay` 하나다(결정 B37).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
test("due: not while running, not while hidden, a minute after the last one ended", () => {   // B28
  assert.equal(due({ running: false, finished_at: null, visible: true }, 0), true);          // 열 때
  assert.equal(due({ running: true, finished_at: null, visible: true }, 0), false);          // 겹치지 않는다
  assert.equal(due({ running: false, finished_at: 1000, visible: true }, 1000 + EVERY - 1), false);
  assert.equal(due({ running: false, finished_at: 1000, visible: true }, 1000 + EVERY), true);
  assert.equal(due({ running: false, finished_at: 1000, visible: false }, 1000 + 10 * EVERY), false);
});

test("github is asked on the first run, on refresh, and every five minutes", () => {
  assert.equal(wantsGithub(null, 0, false), true);
  assert.equal(wantsGithub({ github_at: null }, 0, false), true);
  assert.equal(wantsGithub({ github_at: 1000 }, 1000 + GITHUB_EVERY - 1, false), false);
  assert.equal(wantsGithub({ github_at: 1000 }, 1000 + GITHUB_EVERY, false), true);
  assert.equal(wantsGithub({ github_at: 1000 }, 1001, true), true);
  assert.ok(EXEC_TIMEOUT > 150000);                              // 수집기의 전체 상한보다 길다
});
```

```js
test("argv passes folders as they are, one argument each", () => {                 // Review Focus 1
  const folders = ["/w/repo a", "/w/한글 '폴더'", "/w/$HOME;rm"];
  assert.deepEqual(argv("BOOT", folders, { github: true }), ["-c", "BOOT", "status", ...folders]);
  assert.deepEqual(argv("BOOT", ["/w"], { github: false }), ["-c", "BOOT", "status", "--no-github", "/w"]);
  assert.deepEqual(argv("BOOT", ["/w"], { github: true, collector: "/dev/c.py" }), ["-c", "BOOT", "status", "/w"]);   // 결정 B37 — 수집기를 고르는 길이 없다
});

test("parse tells a result, a missing collector and a failure apart", () => {      // AC8 · Review Focus 2
  const ok = parse({ code: 0, stdout: JSON.stringify({ schema: 2, repos: [] }), stderr: "" });
  assert.deepEqual([ok.kind, ok.doc.schema], ["ok", 2]);
  assert.deepEqual(parse({ code: 3, stdout: "", stderr: "설치 기록 없음\n둘째 줄" }), { kind: "not-found", why: "설치 기록 없음" });
  for (const bad of [{ code: 0, stdout: "", stderr: "" }, { code: 0, stdout: '{"schema": 2, "repos": [', stderr: "" },
                     { code: 0, stdout: "warning\n{}", stderr: "" }, { code: 0, stdout: "[]", stderr: "" },
                     { code: 0, stdout: '{"schema": 2}', stderr: "" }, { code: 1, stdout: "{}", stderr: "Traceback" },
                     { code: 2, stdout: "", stderr: "usage" }]) {
    const got = parse(bad);
    assert.equal(got.kind, "failed", JSON.stringify(bad));
    assert.ok(got.why.length > 0);
  }
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_schedule.test.mjs plugins/spec-distill/tests/lookout_collector.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: 위의 두 시험과 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/lookout_schedule.test.mjs plugins/spec-distill/tests/lookout_collector.test.mjs plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 이 머신마다 수집기를 돌린다 — 끝난 뒤 1분 · GitHub 5분" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 13: 틀 — 맨 위 줄 · 옆줄 · 머신 표지 · 떠 있는 블록 · Dock 배지

**AC:** AC9 · AC27 · AC17 의 보이기 · AC7 의 옆줄 · AC8 의 보이기 · AC15 의 링크.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/frame.js`
- Modify: `plugins/spec-distill/herdr/lookout/main.js` · `ui.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py`

**Interfaces:**
- Consumes: Task 9 – 12 의 모듈.
- Produces: 화면의 길 — `this.route = { view: "home" | "inbox" | "board" | "sessions", pick: <터미널 주소> | null }`. `go(route, cx)` 가 바꾸고 다시 그린다. 뒤 과제의 화면은 `render(t, view)` 하나를 내보내고(`t` 는 `theme()`, `view` 는 `main.js` 의 화면 객체) `view.sessions` · `view.states` · `view.route` · `view.go` 를 쓴다.
- Produces: `ui.js` 의 조각 — `machineMark(t, id, machine, path)`(아이콘과 머신 이름 · 이 컴퓨터가 아니면 테두리를 또렷하게 · 올리면 경로) · `section(t, scope, title, right, body)`(무엇의 것인지 표지와 제목) · `statusDot(t, status)` · `link(t, id, label, url)`(gpui-kit 의 `Link` 부품에 `.href(safeUrl(url))` 을 준다 — 화면에서 `.href(` 를 쓰는 자리는 여기 하나다. `safeUrl` 이 null 이면 링크가 아닌 글로 그린다) · `prChip(t, id, pr)`.
- 동작
  - 맨 위 줄: 수 넷 · 가장 오래 기다린 세션 한 줄(`waiting(list)[0]` — 누르면 `go({ view: "inbox", pick: 그 주소 })`) · 지난 시간과 「새로 고침」 · 출력 꼴 번호가 더 큰 머신이 있으면 알림 글.
  - 옆줄: 화면 넷 · 그 아래 레포마다(이름 · 머신 표지) 로드맵과 에픽. 로드맵 · 에픽 항목은 누를 수 없다(계획 3). 레포 이름을 읽지 못했으면(`name` null) 받은 첫 폴더의 마지막 이름을 보인다. 「지휘하던 세션이 지금은 없습니다」 는 `conductorGone(repo, roadmap, view.sessions)` 가 참인 로드맵 아래에 보인다.
  - 수집기를 찾지 못한 머신 · 수집이 실패한 머신은 옆줄 아래에 머신 이름과 글, 그 머신의 터미널 폴더를 보인다. 어느 레포의 것도 아닌 사유(`problemsOf(state, null)`)도 그 머신 이름 아래에 보인다.
  - 떠 있는 블록(`placement()` 이 null 이 아니거나 `START === "float"`)이면 숫자 셋만 그리고, 누르면 `run("mod.open", { name: "lookout" })`.
  - Dock 배지: 입력 대기 수가 바뀔 때만 `setBadge` 를 부른다. 0 이면 null. `checking()` 이면 부르지 않는다.
  - 명령: `nextCommand()` 가 준 이름이 화면 넷 가운데 하나면 그 화면으로 간다(`herdr-app do lookout.<화면>`).
  - 모든 누를 수 있는 것에 `id` 를 준다. `cx` 를 간직하지 않는다.

- [ ] **Step 1: 실패하는 점검 시험을 더한다(계획이 정한 테스트)**

`test_lookout_mod_check.py` 의 `Check` 에 더한다. `only(…)` 는 픽스처에서 일부만 남긴 SEED 를 만드는 도우미다. `unread_sessions` 는 첫 레포의 `sessions` 를 비우고 `part: "sessions"` 사유를 싣고, `blank_repo` 는 첫 레포를 수집기의 `blank_repo` 꼴(이름 · 맨 위 폴더 · 로드맵 · 세션 없음)로 바꾸고 사유 둘(`roadmap` · `sessions`)을 싣는다.

```python
def test_frame_cases(self):
    cases = {"자료 전부": FIXTURE, "터미널 없음": EMPTY,
             "입력 대기 없음": only(FIXTURE, blocked=False),
             "수집기를 찾지 못한 머신": only(FIXTURE, missing=True),
             "출력 꼴 번호가 더 큼": only(FIXTURE, schema=3), "출력 꼴 번호가 더 작음": only(FIXTURE, schema=1),
             "첫 수집 전": only(FIXTURE, docs=False),
             "세션을 싣지 못한 레포": only(FIXTURE, unread_sessions=True), "빈 채로 온 레포": only(FIXTURE, blank_repo=True)}
    for name, seed in cases.items():
        for start in ("home", "float"):
            with self.subTest(name=name, start=start):
                rc, out = check(seed, start)
                self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: FAIL — `float` 를 모른다(또는 틀이 없어 자료를 그리지 못한다).

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/test_lookout_mod_check.py
git commit -m "feat(spec-distill): Lookout 의 틀 — 맨 위 줄 · 옆줄 · 떠 있는 블록" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 14: 화면 — 홈

**AC:** AC10 의 홈 · AC21 의 GitHub 칸 · AC26 · AC7.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/view_home.js`
- Modify: `main.js` · `ui.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py`

**Interfaces:**
- Consumes: `waiting` · `reason` · `options` · `stageBar` · `columnOf` · `grouped` · `GROUPS` · `prChip` · `mergeCount`.
- Produces: `render(t, view)` — 위에서 아래로
  1. 기다리는 세션 — 가장 오래 기다린 것 하나(이름 · 대기 사유 · 기다린 시간 · 질문이면 선택지). 나머지는 수. 누르면 입력 대기 화면의 그 항목.
  2. 에픽 진행 — 전체 에픽의 단계 막대(범례와 함께)와 로드맵별 점 줄. 점 하나가 에픽 하나이고 올리면 그 에픽의 카드(번호 · 제목 · 단계 낱말 · 머지 수)가 뜬다. team 형식 로드맵은 이름만 보인다.
  3. 작업 중인 세션 — `status` 가 `working` 인 세션.
  4. 레포마다 GitHub 칸 — 머리(고칠 것 수 · 리뷰할 것 수 · 열린 이슈 수 · 사유가 있으면 그 글), 묶음 다섯을 `GROUPS` 차례로(PR 이 있는 묶음만), PR 마다 `prChip`. 열린 PR 을 다 읽지 못했으면 수에 「이상」 을 붙인다.
- 레포가 둘 이상이면 2 · 4 는 레포마다 나뉘어 보인다(AC7).

- [ ] **Step 1: 실패하는 점검 시험을 더한다(계획이 정한 테스트)**

```python
def test_home_cases(self):
    cases = {"자료 전부": FIXTURE, "레포 하나": only(FIXTURE, repos=1), "레포 없음": only(FIXTURE, repos=0),
             "GitHub 을 읽지 못함": only(FIXTURE, github="failed"), "GitHub 을 아직 묻지 않음": only(FIXTURE, github=None),
             "열린 PR 없음": only(FIXTURE, prs=0), "로드맵 없음": only(FIXTURE, roadmaps=0)}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "home")
            self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k home_cases` · Expected: FAIL(홈이 자료를 그리지 않는다 — 양성 대조로 `view_home.js` 가 없는 채 `main.js` 가 그것을 import 하게 먼저 고쳐 실패를 본다).

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py` · Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/test_lookout_mod_check.py
git commit -m "feat(spec-distill): Lookout 홈 — 기다리는 세션 · 에픽 진행 · GitHub 칸" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 15: 화면 — 입력 대기

**AC:** AC10 의 입력 대기 · AC22 의 목록 · AC27 의 「그 항목이 열린다」 · AC28 · AC15.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/view_inbox.js`
- Modify: `main.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py`

**Interfaces:**
- Consumes: `waiting` · `reason` · `options` · `machineMark`.
- Produces: `render(t, view)` — 왼쪽에 `waiting(view.sessions)` 차례의 목록, 오른쪽에 고른 항목.
  - 고른 항목은 `view.route.pick` 의 주소, 없거나 목록에 없으면 첫 항목이다.
  - 고른 항목: 세션 이름 · 머신 표지 · 대기 사유 · 기다린 시간. `options` 가 목록을 주면 질문마다 선택지(이름과 설명)를 보이고, 여럿 고르는 질문이면 그 표시를 한다.
  - 버튼 둘은 `main.js` 의 두 함수를 부른다(Task 16 의 세션 화면도 같은 함수를 쓴다).
    - `view.jump(주소)` — 터미널로 이동: `run("agent.focus", { terminal: 주소 })` 뒤, 덮개로 떠 있으면(`props().overlay`) 덮개를 닫는다(`closeOverlay`).
    - `view.peek(주소)` — 미리보기: `run("terminal.peek", { terminal: 주소 })`. 덮개는 Task 1 Step 4 의 셋째 결과를 따른다 — 미리보기가 덮개 위에 보이면 닫지 않고(보던 자리가 남는다), 덮개에 가려지면 닫는다.
  - 선택지는 보이기만 한다 — 누를 수 없다. 화면은 세션에 입력을 보내지 않는다.

- [ ] **Step 1: 실패하는 점검 시험을 더한다(계획이 정한 테스트)**

```python
def test_inbox_cases(self):
    cases = {"자료 전부": FIXTURE, "입력 대기 없음": only(FIXTURE, blocked=False),
             "질문이 아닌 것만": only(FIXTURE, questions=False), "기다린 때를 모르는 것만": only(FIXTURE, since=None),
             "고른 항목이 목록에 없음": dict(FIXTURE, pick="t-none")}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "inbox")
            self.assertEqual(rc, 0, out)
```

`SEED.pick` 이 있으면 `main.js` 가 첫 길의 `pick` 으로 쓴다(점검에서만).

- [ ] **Step 2: 실패를 확인한다** — Task 14 Step 2 와 같은 방식.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 화면이 밖으로 하는 일을 센다(계획이 정한 테스트)**

`test_lookout_mod_files.py` 에 더한다 — Global Constraints 의 「밖으로 하는 일은 셋뿐」 을 문다(AC15 · §11 · 결정 B37). 막을 이름을 늘어놓지 않고 쓰는 것을 센다: herdr 에서 가져다 쓰는 이름 · `run` 으로 부르는 명령 · `exec` 로 띄우는 프로그램 · 링크를 여는 자리 · `props()` 에서 읽는 칸. 터미널에 글이나 글쇠를 넣는 길(`terminal.send_key` · `terminal.paste` · `hc`)과 파일 쓰기(`writeTextFile`)는 이 목록들에 없어서 걸린다. herdr 에서 가져오는 것은 `import { … } from "herdr"` 꼴로만 쓰고, `props()` 는 `props().overlay` 꼴로만 읽는다.

```python
ALLOWED_HERDR = {"exec", "readTextFile", "terminals", "agents", "panes", "spaces", "run", "setBadge", "placement",
                 "checking", "window", "props", "nextCommand", "appHome", "closeOverlay", "theme"}

def sources(self):
    return {p.name: p.read_text(encoding="utf-8") for p in sorted((ROOT / MOD).glob("*.js"))}

def test_what_the_screen_takes_from_herdr(self):
    names = set()
    for name, text in self.sources().items():
        self.assertNotRegex(text, r'import\s*\*\s*as\s+\w+\s+from\s*"herdr"', name)
        for found in re.findall(r'import\s*\{([^}]*)\}\s*from\s*"herdr"', text):
            names |= {part.split(" as ")[0].strip() for part in found.split(",") if part.strip()}
    self.assertLessEqual(names, ALLOWED_HERDR)
    self.assertLessEqual({"exec", "run", "terminals"}, names)       # 양성 대조 — 찾는 꼴이 실제 import 를 잡는다

def test_commands_the_screen_runs(self):                            # 명령 넷
    used = set()
    for text in self.sources().values():
        used |= set(re.findall(r'run\(\s*"([a-z_.]+)"', text))
    self.assertLessEqual(used, {"agent.focus", "terminal.peek", "mod.open", "tab.new"})
    self.assertLessEqual({"agent.focus", "terminal.peek"}, used)

def test_the_only_program_the_screen_starts_is_python(self):        # 링크나 그 밖의 것을 exec 로 띄우지 않는다
    started = {name: found for name, text in self.sources().items()
               if (found := re.findall(r'(?<![.\w])exec\(\s*([^,)\s]+)', text))}
    self.assertEqual(started, {"main.js": ['"python3"']})

def test_links_open_in_one_place(self):                             # 모든 링크가 link() 의 safeUrl 을 거친다
    sites = {name: text.count(".href(") for name, text in self.sources().items() if ".href(" in text}
    self.assertEqual(sites, {"ui.js": 1})
    for name, text in self.sources().items():
        self.assertNotIn("open_url", text, name)

def test_props_carry_nothing_but_the_overlay(self):                 # 결정 B37 — 여는 쪽이 수집기를 고르지 못한다
    read = set()
    for text in self.sources().values():
        read |= set(re.findall(r'props\(\)\??\.(\w+)', text))
    self.assertEqual(read, {"overlay"})
```

- [ ] **Step 5: 통과를 확인한다** — Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py` · Expected: PASS.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 입력 대기 — 오래 기다린 순 · 대기 사유 · 선택지" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 16: 화면 — 세션

**AC:** AC10 의 세션 · AC6 · AC7 · AC15 · AC22 의 「지난 시간」 · AC29.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/view_sessions.js`
- Modify: `main.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_sessions.test.mjs`

**Interfaces:**
- Produces: `sessions.js` 에 `grouped(list: Session[], states) -> [{ machine, repo, roadmap, rows: [{ session, depth }] }]` — 세션 화면의 묶음과 줄 차례.
  - 묶음 차례: 레포(받은 차례) › 그 레포의 로드맵(받은 차례) › 그 레포의 「로드맵에 속하지 않은 세션」 › 맨 끝에 「레포를 알 수 없는 세션」. 세션이 없는 묶음은 내지 않는다.
  - 줄 차례: 지휘자(`depth` 0) 바로 아래에 그 지휘자가 부모인 담당자(`depth` 1), 그 뒤에 나머지.
  - 로드맵을 알 수 없는 담당자(`roadmap` null)는 그 레포의 「로드맵에 속하지 않은 세션」 묶음에만 든다(AC29).
- Produces: `view_sessions.js` 의 `render(t, view)` — `grouped` 의 묶음마다 머리와 표.
  - 칸: 상태와 그 상태가 된 뒤 지난 시간 · 역할 · 이름과 마지막 답의 첫 줄 · 머신 표지 · 맡은 곳(로드맵 › 에픽, 짐작이면 그 글) · 모델과 effort · 컨텍스트 · 스페이스와 탭(`Term.space` › `Term.tab` — 둘 다 null 이면 비운다) · 미리보기.
  - 세션 줄 아래에 서브에이전트 · 백그라운드 기록을 들여 보인다(herdr 가 준 제목과 상태).
  - 줄을 누르면 `view.jump(주소)`, 「미리보기」 는 `view.peek(주소)`(Task 15 의 두 함수 — 덮개를 닫는 규칙도 같다).
  - 모델 · effort · 컨텍스트가 null 이면 「확인할 수 없음」.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`lookout_sessions.test.mjs` 에 더한다(Task 10 의 도우미를 쓴다).

```js
test("grouped: repo › roadmap, conductors lead their workers, strays go last", () => {      // AC7 · AC29
  const list = sessions([term("t3", { pid: 12 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
                         term("t1", { pid: 10 }), term("t5", { status: "working", cwd: "/elsewhere" }),
                         term("t6", { pid: 13, role: "worker", epic: "E1", parent: "t9" })], states({ extraSession: 13 }));
  const got = grouped(list, states({ extraSession: 13 }));
  assert.deepEqual(got.map((g) => [g.repo?.common ?? null, g.roadmap, g.rows.map((r) => [r.session.address, r.depth])]), [
    ["/w/.git", "alpha", [["t1", 0], ["t2", 1]]],
    ["/w/.git", null, [["t3", 0], ["t6", 0]]],              // 로드맵을 알 수 없는 담당자는 여기에만
    [null, null, [["t5", 0]]],
  ]);
});
```

`test_lookout_mod_check.py`:

```python
def test_sessions_cases(self):
    cases = {"자료 전부": FIXTURE, "세션 없음": only(FIXTURE, sessions=0), "레포 하나": only(FIXTURE, repos=1),
             "수집 전(세션만 있음)": only(FIXTURE, docs=False), "수집기를 찾지 못한 머신": only(FIXTURE, missing=True)}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "sessions")
            self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다** — Run: `node --test plugins/spec-distill/tests/lookout_sessions.test.mjs` · Expected: FAIL — `grouped` 가 없다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다** — Run: `node --test plugins/spec-distill/tests/lookout_sessions.test.mjs` 와 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py` · Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/lookout_sessions.test.mjs plugins/spec-distill/tests/test_lookout_mod_check.py
git commit -m "feat(spec-distill): Lookout 세션 — 레포 › 로드맵으로 나눈 표와 역할" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 17: 화면 — 전체 보드

**AC:** AC10 의 전체 보드 · AC7 · 결정 B34 · B35.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/view_board.js`
- Modify: `main.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_board.test.mjs`

**Interfaces:**
- Produces: `board.js` 에 `lanes(states, list: Session[]) -> [{ machine, repo, roadmap, team, columns: { wait, design, plan, build, done }, unknown: [epic], … }]` — 레포(받은 차례) › 로드맵(받은 차례)마다 한 줄. 칸마다 그 칸의 에픽을 받은 차례로. 에픽마다 `count`(`mergeCount` — `cut` 은 그 레포의 `github_notes`)와 `owners`(`roadmap` 과 `epic_id` 가 그 에픽인 세션)를 붙인다. team 형식 로드맵은 `team: true` 이고 칸이 비어 있다.
- Produces: `view_board.js` 의 `render(t, view)` — 레포마다 머리(이름 · 머신 표지), 로드맵마다 한 줄에 칸 다섯.
  - 카드: 에픽 번호와 제목 · 단계 낱말(컨트롤 플레인이 낸 그대로) · 머지 수(「화면 글 목록」 의 다섯 꼴) · 맡은 세션의 상태 점과 모델. 맡은 세션이 브랜치 이름으로 이어진 것이면(`guessed`) 그 세션 옆에 「브랜치로 짐작」 을 적는다(§7 · Anti-goals — 짐작을 사실처럼 보이지 않는다).
  - 줄 아래: 「알 수 없음」 에픽은 번호와 사유(`reason`)를 칸 밖에 따로 보인다(§3).
  - team 형식 로드맵은 이름과 글 한 줄만 보인다.
  - 카드는 누를 수 없다(계획 3).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`lookout_board.test.mjs` 에 더한다.

```js
test("lanes: one per roadmap, epics in their columns, unknown apart, owners attached", () => {   // AC7
  const st = statesOf({ roadmaps: [
    { key: "alpha", layout: null, epics: [epic("E1", "머지됨", 1, 1), epic("E2", "구현 중", 3, 2), epic("E3", "알 수 없음", 0, 1)] },
    { key: "team-one", layout: "team", epics: [epic("T1", "구현 중", 0, 0)] }] });
  const owner = { roadmap: "alpha", epic_id: "E2", repo: { machine: null, common: "/w/.git" }, address: "t2", guessed: true };
  const [alpha, team] = lanes(st, [owner]);
  assert.deepEqual(alpha.columns.done.map((e) => e.id), ["E1"]);
  assert.deepEqual(alpha.columns.build.map((e) => [e.id, e.count.over, e.owners.map((s) => [s.address, s.guessed])]),
    [["E2", true, [["t2", true]]]]);                         // 짐작으로 이은 세션은 그 표시를 카드까지 들고 간다
  assert.deepEqual(alpha.unknown.map((e) => e.id), ["E3"]);
  assert.deepEqual([team.team, team.columns.build.length], [true, 0]);
});

test("lanes mark every card of a repo whose github read was cut", () => {                        // 결정 B34
  const st = statesOf({ roadmaps: [{ key: "alpha", layout: null, epics: [epic("E1", "PR", 1, 3)] }], notes: ["일부"] });
  assert.equal(lanes(st, [])[0].columns.build[0].count.atLeast, true);
});
```

`test_lookout_mod_check.py`:

```python
def test_board_cases(self):
    cases = {"자료 전부": FIXTURE, "로드맵 없음": only(FIXTURE, roadmaps=0), "레포 하나": only(FIXTURE, repos=1),
             "team 형식만": only(FIXTURE, layout="team"), "수집 전": only(FIXTURE, docs=False)}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "board")
            self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다** — Run: `node --test plugins/spec-distill/tests/lookout_board.test.mjs` · Expected: FAIL — `lanes` 가 없다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다** — Run: `node --test plugins/spec-distill/tests/lookout_board.test.mjs` 와 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py` · Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/lookout_board.test.mjs plugins/spec-distill/tests/test_lookout_mod_check.py
git commit -m "feat(spec-distill): Lookout 전체 보드 — 로드맵마다 한 줄 · 단계 다섯 칸" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 18: 문서와 판

**AC:** AC19.

**Files:**
- Modify: `plugins/spec-distill/dependencies.md` · `plugins/spec-distill/README.md` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json`

- [ ] **Step 1: `dependencies.md` 의 의존 표에 herdr 앱 줄을 더한다**

`herdr-app`(herdr 앱) — 없으면 `/spec-distill:lookout-open` 이 진입에서 멈추고 herdr 앱이 필요하다고 보인다. 다른 진입은 그대로 돈다. 「권장 도구」 절에 Lookout 화면은 herdr 앱 안에서 뜬다는 한 줄을 더한다. 설치 안내와 필수화는 E2 가 한다 — 여기서 정하지 않는다.

- [ ] **Step 2: README 의 Prerequisites 에 herdr 앱 줄을 더한다** — Task 6 의 Lookout 절이 가리키는 줄이다.

- [ ] **Step 3: 판을 올리고 CHANGELOG 에 적는다**

`git fetch origin` 뒤 기본 브랜치의 `plugin.json` 판을 읽어 그보다 minor 하나 위로 올린다. CHANGELOG 머리에 적는다: 호출 이름이 하나 는다(`/spec-distill:lookout-open`) · Lookout 화면(틀 · 홈 · 입력 대기 · 전체 보드 · 세션 · GitHub 칸) · 넣는 스크립트와 판 표지 · 수집기 출력 꼴이 2 가 되고 `sessions[].waiting_for` 가 더해진다 · 수집 한 번 전체의 시간 상한 · 새로 기대는 것(herdr 앱 · Claude Code 의 플러그인 설치 기록 · `claude agents --json` 의 `waitingFor`).

- [ ] **Step 4: 문서 락을 돌린다**

Run: `bash plugins/spec-distill/tests/test_repo_literals.sh` 와 `git grep -l "dependencies.md\|CHANGELOG" -- plugins/spec-distill/tests shared/tests | head` 로 찾은, 이 두 문서를 무는 테스트.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/dependencies.md plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json
git commit -m "docs(spec-distill): Lookout 화면의 의존 · 쓰는 법 · 판 올림" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 19: 실제 창에서 걸어 보기

**AC:** AC7 · AC8 · AC9 · AC15 · AC16 의 실제 창 확인(설계 Verification Plan 3 · 4 · 5 가운데 이 계획의 화면 몫).

herdr 의 점검은 처음 그리는 한 화면만 본다. 누르기 · 올리기 · 다른 머신은 실제 창에서 본다. 창을 덮으므로 시작하기 전에 리더에게 알린다. 결과는 git 이 추적하지 않는 보고 파일에 걸음마다 「됨 · 안 됨 · 사람이 봐야 함」 으로 적는다.

**Files:** 없음.

- [ ] **Step 1: 넣고 열기** — 작업 폴더의 `lookout_install.py` 를 돌린다. 덮개가 뜬다. 한 번 더 돌리면 닫히지 않고 「이미 열려 있습니다」 가 나온다. `plugin.json` 의 판을 잠깐 바꿔(커밋하지 않는다) 다시 돌리면 폴더가 바뀐다. 끝나면 판을 되돌린다.
- [ ] **Step 2: 작업 폴더의 수집기로 탭 열기** — 깔리는 파일에는 수집기를 고르는 길이 없다(결정 B37). 그래서 이 걸음에서만, Step 1 이 실제 herdr 홈에 깐 사본의 `boot.py`(`<herdr 홈>/mods/lookout/boot.py`)를 작업 폴더의 수집기를 바로 돌리는 세 줄로 손으로 바꿔 쓴다: `sys.argv` 의 첫 칸을 `<작업 폴더>/plugins/spec-distill/scripts/lookout_collect.py` 로 바꾸고 `runpy.run_path(그 경로, run_name="__main__")` 로 돌린다. 이 세 줄은 레포에 두지 않는다. 그다음 `herdr-app do tab.new '{"mod": "lookout", "name": "Lookout"}'`. 자료가 뜨고 지난 시간이 흐르며 1분 뒤 다시 갱신된다. `herdr-app shot` 으로 화면 넷을 찍어 보고 파일 옆에 둔다.
- [ ] **Step 3: 명령 창 항목 둘** — herdr 명령 창에 두 항목이 있고 각각 덮개 · 탭으로 연다.
- [ ] **Step 4: 떠 있는 블록** — 사용자의 레이아웃을 고치지 않는다. README 에 적은 넣는 법이 herdr 설치본의 안내와 맞는지만 확인하고, 실제로 놓아 보는 것은 「사람이 봐야 함」 으로 적는다.
- [ ] **Step 5: 터미널로 이동 · 미리보기** — 세션 줄을 눌러 그 터미널로 가는지, 「미리보기」 가 herdr 의 미리보기를 띄우는지 본다(Task 1 Step 4 에서 본 대로 — 덮개 위에 뜨면 덮개가 그대로 남는지, 가려지면 덮개가 닫히고 미리보기가 보이는지). 입력 대기 세션에는 아무 글도 가지 않는다.
- [ ] **Step 6: GitHub 링크 · 머신 표지 · Dock 배지** — PR 표지를 누르면 GitHub 주소가 열리고, 머신 표지에 올리면 경로가 뜨며, Dock 배지가 입력 대기 수와 같다.
- [ ] **Step 7: 레포 둘** — 임시 레포 하나를 만들어 그 안에서 터미널을 하나 더 열고, 옆줄 · 보드 · 세션 · GitHub 칸이 레포마다 나뉘는지 본다(AC7). 끝나면 그 터미널과 임시 레포를 지운다.
- [ ] **Step 8: 다른 머신** — 먼저 Step 2 에서 바꿔 쓴 `boot.py` 를 원본과 같게 되돌린다(`cmp <원본> <깔린 것>` 이 같다고 나온다) — 다른 머신은 그 머신에 깔린 수집기를 찾아야 한다. 이 컴퓨터도 이때부터 깔린 spec-distill 의 수집기를 쓰므로, 그 판이 이 브랜치보다 옛 것이면 「이 머신의 spec-distill 이 옛 버전입니다」 가 보이는 것이 맞다(AC17). `hc machine ls` 에 머신이 있으면 그 머신의 터미널이 있는 채로 열어, 그 머신에서 수집된 레포가 머신 표지와 함께 보이는지, spec-distill 이 없는 머신이면 머신 이름 · 폴더 · 글이 보이고 그 머신의 세션이 계속 보이는지 본다(AC8). 등록된 머신이 없으면 멈추고 리더에게 확인할 머신을 청한다 — 건너뛰지 않는다.
- [ ] **Step 9: 정리** — 내가 띄운 탭 · 덮개 · 터미널을 닫는다. 깔린 `boot.py` 가 원본과 같은지 `cmp` 로 다시 본다(Step 8 에서 멈췄어도 여기서 되돌린다). 실제 herdr 홈에 넣은 `mods/lookout` 은 판 표지가 있는 우리 폴더이므로 그대로 둘지 지울지를 리더에게 묻는다.

---

## 설계에 없던 결정

계획이 정한 것이다. 틀리면 어디를 고치는지를 함께 적는다. 1 – 20 은 계획 검토 때 사용자에게 보였다(2026-12-21) — 그 가운데 8 과 15 는 사용자가 정했다(결정 B38 · B37). 21 – 31 은 그 뒤 리더의 검토를 받아 표에 올린 것이다. 32 는 Task 19 의 결함을 고치며 담당자가 더했다(2026-12-22 — 결과 파일로 리더에게 알림).

| # | 정한 것 | 틀리면 |
|---|---|---|
| 1 | 이름 — mod 원본 `plugins/spec-distill/herdr/lookout/` · 깔리는 이름 `lookout` · skill `/spec-distill:lookout-open` · 스크립트 `scripts/lookout_install.py` | 이름만 바꾼다(mod 이름은 아이콘 경로 · 명령 창 항목에 함께 있다) |
| 2 | 수집 한 번 전체는 150초, 화면이 수집기 명령에 주는 제한은 180초 | 상수 둘 |
| 3 | 이 계획에서는 옆줄의 로드맵 · 에픽 항목과 보드 카드를 누를 수 없다(계획 3 이 잇는다) | — |
| 4 | 「n초 전」 은 화면이 자료를 받은 때부터 화면의 시계로 센다. 선택지는 수집기의 `collected_at` 이 herdr 의 「상태가 바뀐 때」 보다 뒤일 때만 붙인다 | `waiting.js` 의 한 줄 |
| 5 | GitHub 은 5분에 한 번 묻는다. 「새로 고침」 은 GitHub 도 다시 묻는다 | 상수 하나 |
| 6 | 단계 낱말 「진행 중」 · 「결과 받음」 은 구현 칸, 모르는 낱말은 「알 수 없음」 처럼 칸 밖 | `columnOf` |
| 7 | 계산은 `node --test`, 화면은 자료를 미리 넣은 사본에 `herdr-app check` 로 시험한다. herdr-app 이 없는 기기에서는 화면 점검을 건너뛴다 | — |
| 8 | 세션 줄로 보이는 터미널은 herdr 가 상태를 알리는 것과, 수집기의 세션과 프로세스 번호가 맞는 것이다. 일반 셸은 줄로 보이지 않고(폴더만 레포를 찾는 데 쓴다), tmux 안에서 도는 세션은 목록에 나오지 않을 수 있다 — 사용자 결정 B38 | `sessions.js` 의 조건 |
| 9 | 「브랜치로 짐작」 은 그 브랜치의 에픽이 그 레포에 하나뿐일 때만 잇는다. 세션의 브랜치는 herdr 가 주는 pane 정보에서 읽는다 | `sessions.js` 의 조건 |
| 10 | PR 묶기에서 「머지 준비」 는 GitHub 의 병합 상태가 `CLEAN` · `HAS_HOOKS` 이고 검사가 통과했거나 없을 때다 | `groupOf` 의 한 줄 |
| 11 | 결정 B34 의 「이상」 은 그 레포에 GitHub 사유가 하나라도 실렸으면 붙인다(조회가 통째로 실패했을 때 · GitHub 이 번호를 찾지 못했을 때 · 한 브랜치의 PR 이 다 들어오지 않았을 때도) | `mergeCount` 에 넘기는 값 |
| 12 | 머지 수가 넘고 GitHub 도 일부 실패면 「PR 3 이상 머지 · 브랜치 2」 | `words.js` |
| 13 | 읽지 못한 것은 앞서 받은 값을 그대로 보이고 이유를 함께 보인다 — 수집이 실패한 머신의 자료 전부 · GitHub 조회가 실패한 레포의 GitHub 칸과 로드맵의 이슈 · 이번에 GitHub 의 PR 답을 받지 못한 에픽(`prs_read` 가 거짓)의 PR · 머지 수 · 사유가 실린 로드맵 · 세션을 싣지 못한 레포의 세션 · 빈 채로 온 레포의 이름과 맨 위 폴더. 앞 값이 없으면 빈 채로 이유만 보인다. 세션을 싣지 못한 레포에는 「지휘하던 세션이 지금은 없습니다」 를 보이지 않는다. 사유 없이 사라진 로드맵은 지운다 | `store.js` · `sessions.js` 의 `conductorGone` |
| 14 | 시작 글은 Claude Code 의 플러그인 설치 기록(`plugins/installed_plugins.json`)에서 수집기를 찾는다. 공개된 명령 `claude plugin list --json` 도 같은 값(`installPath` · `version`)을 내지만 쓰지 않았다 — 그 머신의 비대화형 셸에 `claude` 가 없으면 수집기를 아예 찾지 못해 로드맵 · GitHub 자료까지 잃고(파일을 읽으면 세션 칸만 빈다), 수집 때마다 `claude` 를 한 번 더 띄운다(잰 값 0.8초 — 2026-12-21 · Claude Code 2.1.353). 이 레포는 같은 파일을 README 의 상태줄 스크립트에서 이미 읽는다. 파일의 꼴이 바뀌면 그 머신에 「찾지 못했습니다」 가 보인다. `dependencies.md` 에 적는다 | `boot.py` 의 찾는 함수 하나를 명령으로 바꾼다 |
| 15 | 깔리는 파일에는 수집기를 고르는 길이 없다(사용자 결정 B37). 개발하는 동안 작업 폴더의 수집기로 실제 창을 보는 길은 Task 19 Step 2 하나다 — 실제 herdr 홈에 깐 사본의 `boot.py` 를 손으로 세 줄로 바꿔 쓰고, 끝나면 원본과 같게 되돌려 `cmp` 로 확인한다. Task 2 – 18 은 실제 창 없이 테스트로만 확인한다 | Task 19 Step 2 |
| 16 | 판이 다르면 깔린 폴더를 통째로 바꾼다(herdr 가 그 폴더에 써 넣은 파일 포함) | `lookout_install.py` |
| 17 | 화면 글은 `words.js` 한 파일에 모으고, 테스트는 글을 글자로 물지 않는다 | — |
| 18 | Dock 배지는 Lookout 이 떠 있는 동안만 바뀐다. 떠 있는 블록은 수집기를 부르지 않는다 | `frame.js` |
| 19 | 명령 창 항목은 설계의 둘만 싣는다. 화면을 고르는 명령(`lookout.<화면>`)은 받지만 명령 창에는 싣지 않는다 | `mod.json` |
| 20 | 답 없이 남은 옛 질문 창 호출의 대비를 넣지 않는다(잰 값 0건) | `waiting.js` 에 조건을 더한다 |
| 21 | 덮개가 이미 떠 있으면 넣는 스크립트가 `mod.open` 을 부르지 않는다(설계 §6 은 「그다음 `mod.open` 을 부른다」 — 떠 있는 것을 다시 부르면 닫힌다). 떠 있는지는 `herdr-app status` 로 본다 | `lookout_install.py` 의 열기 |
| 22 | 터미널의 폴더는 앞 프로세스의 폴더 → 그 pane 의 폴더 → 터미널의 폴더 차례로 처음 있는 것을 쓴다(설계 §4 는 「프로그램 쪽을 쓴다」 — 뒤의 둘은 프로그램 쪽이 없을 때만) | `shape.js` 의 한 줄 |
| 23 | 머신 이름은 설계대로 그 터미널이 놓인 스페이스의 `machine` 에서 읽는다. pane 이 없는 터미널(치워 둔 것 · 서브에이전트)은 놓인 스페이스가 없어 주소의 머신 이름(「머신/터미널」)에서 읽는다 | `shape.js` |
| 24 | 세션 화면의 「스페이스와 탭」 은 그 터미널이 놓인 스페이스와 탭의 이름이다. pane 이 없으면 비운다 | `shape.js` |
| 25 | 머지된 수와 전체 수가 둘 다 0 이면 카드에 머지 수를 보이지 않는다 | `mergeCount` |
| 26 | team 형식 로드맵의 에픽은 홈의 단계 막대에 세지 않는다(단계를 다섯 칸에 대응하는 것은 #450) | `stageBar` |
| 27 | 다시 넣을 때 herdr 홈 안, `mods/` 밖에 임시 폴더를 만들어 다 쓴 뒤 이름을 바꿔 넣는다 | `lookout_install.py` |
| 28 | 「미리보기」 를 누를 때 덮개는 Task 1 에서 실제 창으로 본 대로 한다 — 미리보기가 덮개 위에 뜨면 닫지 않고, 가려지면 닫는다. 「터미널로 이동」 은 늘 닫는다 | `main.js` 의 `peek` |
| 29 | 링크는 gpui-kit 의 `Link` 부품(`href`)으로 연다. 화면에서 그것을 쓰는 자리는 `ui.js` 의 `link()` 하나다 | `ui.js` |
| 30 | 보드 카드의 맡은 세션이 브랜치 이름으로 이어진 것이면 카드에도 「브랜치로 짐작」 을 적는다 | `view_board.js` |
| 31 | 레포 이름을 읽지 못했으면 받은 첫 폴더의 마지막 이름을 보인다 | `frame.js` |
| 32 | 이번에 폴더를 놓았으면 `mod.open` 이 실패해도 30초까지 0.5초마다 다시 부른다 — herdr 는 새 mod 폴더를 바로 알아보지 못한다(잰 값 1초 안 – 13초). 다시 부르기 전마다 `herdr-app status` 를 봐 떠 있는 덮개를 닫지 않는다 | `lookout_install.py` 의 `NOTICE_WAIT` · `open_mod` |

## 마지막 전체 리뷰에 싣는 것

- 설계문서 `## Acceptance Criteria` 목록을 싣고, 이 계획의 AC 마다 `AC6: 구현됨 — <근거>` 꼴(구현됨 · 미룸 · 빠짐)로 git 이 추적하지 않는 파일에 보고하게 한다. 걸친 AC 는 「구현됨 — 계획 2 몫」 으로 적는다.
- 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 묻는다 — herdr 의 터미널 목록 · 명령 실행(`on`) · 덮개 · 미리보기 · Dock 배지 · 부품을 그대로 썼는가, 배치 계산이나 아이콘에 남의 것이 들어가지 않았는가.
- 끝에서 끝 흐름을 따라가게 한다: herdr 의 터미널 → `shape.js` → 폴더 → `collector.js` → `boot.py` → 수집기 → `store.js` → `sessions.js` → 화면. 과제 사이에서 이름과 꼴이 어긋난 자리를 찾는다.
- 「계획이 정한 테스트」 표시가 붙은 시험을 구현만큼 의심해서 본다.
- 미룸 · 빠짐은 설계문서 `## 미룸` 표에 받는 곳과 함께 넣는다. PR 전에 `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌린다.
