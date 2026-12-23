# Lookout 로드맵 · 에픽 화면 Implementation Plan (E1 계획 3 / 3)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Lookout 화면에 로드맵 화면(개요 · 타임라인 · 보드 · 문서)과 에픽 화면(개요 · 스펙 · 계획 · 세션), 에픽 팝업을 더하고, 옆줄과 보드 카드에서 그 화면으로 가게 잇는다.

**Architecture:** 계획 2 가 만든 mod(`plugins/spec-distill/herdr/lookout/`)에 화면 둘과 그리는 조각 넷을 더한다. 문서에서 절을 읽기 · 그래프 배치 · 간트의 조각 · 문서를 청하는 인자는 herdr 를 부르지 않는 모듈에 두고 `node --test` 로 시험하며, 그리는 코드는 그 결과만 받는다. 문서 본문은 화면이 직접 읽지 않고 그 머신의 수집기 `doc` 명령에 청해 받는다 — 화면이 프로그램을 띄우는 자리는 계획 2 의 한 자리 그대로다. 화면이 처음 그려지는지는 자료와 문서 본문을 미리 넣은 사본에 `herdr-app check` 를 돌려 본다.

**Tech Stack:** JavaScript(ES 모듈 — herdr 의 `gpui-kit` · `gpui-base` · `herdr`) · Python 3.9+(표준 라이브러리만) · `node --test` · unittest · `herdr-app check`.

**Spec:** `docs/superpowers/specs/2026-12-10-lookout-status-board-design.md`

## 계획 나누기

E1 은 계획 셋 = PR 셋이다(결정 B26). 이 문서는 계획 3 이다.

| 계획 | 내용 | 맡는 AC |
|---|---|---|
| 1 (머지됨) | 수집기와 테스트 — `docs/superpowers/plans/2026-12-12-lookout-collector.md` | AC1 · AC2 · AC3 · AC5, 걸친 AC 의 수집기 몫 |
| 2 | mod 틀 · 넣고 여는 skill · 홈 · 입력 대기 · 전체 보드 · 세션 · GitHub 칸 — `docs/superpowers/plans/2026-12-21-lookout-screen-shell.md` | AC6 – AC9 · AC15 – AC18 · AC22 · AC27 – AC29, AC4 · AC21 · AC26 의 화면 몫, AC10 의 네 화면 몫 |
| 3 (이 문서) | 로드맵 · 에픽 화면(방향 · 간트 · 구조 그림 · 문서 보기) · 에픽 팝업 | AC10 의 나머지 · AC11 · AC12 · AC13 · AC14, AC20 · AC24 · AC25 의 화면 몫, AC19 의 이 PR 판 · CHANGELOG |

- 대조: `check_bundle_coverage.py --plan <설계문서> <이 계획> --acs "AC10 · AC11 · AC12 · AC13 · AC14 · AC20 · AC24 · AC25"`.
- 걸친 AC 는 구현 보고에서 「구현됨 — 계획 3 몫」 으로 적는다.
- **이 계획은 계획 2 가 머지된 뒤에 구현한다.** 이름 · 인자 · 꼴은 계획 2 의 PR #495 브랜치(`feature/lookout-screen-shell`)의 코드와 견줘 적었다(2026-12-23). 머지될 때까지 그 코드가 더 바뀔 수 있어 Task 1 이 머지된 코드와 한 번 더 견준다.

## 사용자가 정한 것

B40 – B44 는 2026-12-22, B55 – B58 은 2026-12-23 에 리더 세션에서 받은 답이다. 설계문서의 `## 결정 기록` 에는 계획 2 가 머지된 뒤 리더가 넣는다. 그 사이의 번호(B45 – B54)는 설계문서에 이미 있다 — 이 계획에 닿는 것은 머지 수의 B48 · B49 · B51 – B53 과 역할 이름의 B54(「리더」)다.

| 결정 | 정한 것 | 과제 |
|---|---|---|
| B40 | 문서 보기는 경로에 `.git` 이 든 파일을 열지 않는다(대소문자를 가리지 않는다). 수집기가 거절하고 화면은 그 자리에 이유를 보인다. `.md` 로 좁히지는 않는다 | Task 2 |
| B41 | 문서 보기는 1 MiB 를 넘는 문서를 열지 않고 이유와 크기를 보인다 | Task 2 |
| B42 | 수집기 출력의 에픽마다 스펙 · 계획을 읽은 자리(`docs_at` — 브랜치 이름과 커밋)를 싣고 출력 꼴 번호(`schema`)를 3 으로 올린다 | Task 3 · Task 5 |
| B43 | 에픽 팝업은 herdr 의 대화창이 아니라 Lookout 화면 안에 뜨는 창으로 그린다 — 설계 §8 의 「herdr 의 대화창으로 뜨고」 는 「화면 가운데에 창으로 뜨고」 가 된다 | Task 15 |
| B44 | 화면 글 둘을 바꾼다 — 간트의 상태 글은 단계 낱말을 그대로 쓰고(「완료 · 4일 걸림」 → 「머지됨 · 4일 걸림」), 방향의 묶음 이름 「목표와 까닭」 · 「정한 것과 까닭」 은 「목표와 이유」 · 「정한 것과 이유」 로 쓴다 | 「화면 글 목록」 · Task 8 · Task 12 |
| B55 | GitHub 조회가 끊겨 로드맵의 이슈 일부를 받지 못했으면 앞에서 받은 목록을 그대로 보인다. 수집기 출력의 로드맵마다 답을 다 받았는지 알리는 칸(`issues_read`)을 더한다 — 에픽의 `prs_read` 와 같은 규칙. 앞에서 받은 것이 없으면 「연결된 이슈와 PR 이 없습니다」 라고 하지 않는다. 출력 꼴 번호는 B42 의 3 하나로 간다 | Task 3 · Task 10 |
| B56 | 에픽 화면의 세션 목록은 상태 · 이름 · 역할 · 모델만 있는 짧은 줄로 따로 그린다. 세션 화면의 아홉 칸 표는 옮기지 않는다 | Task 10 · Task 14 |
| B57 | 어색한 표시 넷을 고친다 — ① 수집기의 사유를 평소 쓰는 말로 ② 세션의 마지막 답에 보이는 마크다운 기호 ③ Lookout 을 닫은 뒤 남는 Dock 배지 ④ 폴더가 없는 머신의 세션에서 끝나지 않는 「불러오는 중」 | ① Task 3-1 · ② – ④ Task 3-2 |
| B58 | 다른 명령과 함께 쓰는 사유 글은 고치지 않고, Lookout 에는 쉬운 한 줄과 볼 곳(`/spec-distill:roadmap-status`)만 보인다. 에픽 단계의 근거 글(`epics[].reason`)은 받은 그대로 둔다 | Task 3-1 |

실행 방식은 Subagent-driven 이다(사용자 답 · 2026-12-22). 구현은 계획 2 가 머지된 뒤 새 구현 담당자 세션이 한다.

## 받은 것과 그 자리

| 받은 것 | 어디서 왔나 | 이 계획의 자리 |
|---|---|---|
| 옆줄의 로드맵 · 에픽 항목에 누르기 잇기 | 계획 2 「계획 3 이 받는 것」 | Task 4 |
| 보드 카드에 누르기 잇기(누르면 에픽 팝업) | 계획 2 · 설계 §8 | Task 15 |
| team 형식 로드맵을 열었을 때의 목록 | 계획 2 · 설계 §8 | Task 13 |
| 머지 수가 전체 수를 넘을 때 간트의 진하기(결정 B35 — `board.js` 의 `mergeCount` 를 쓴다) | 계획 2 | Task 11 |
| `## 미룸` 의 계획 3 행 — 문서 보기가 `.git` 안을 읽는 것 · 본문 크기 | 설계 `## 미룸` | Task 2(결정 B40 · B41) |
| `## 미룸` 의 두 행 — 화면에 남은 어색한 것 넷 · GitHub 조회가 중간에 끊기면 로드맵의 이슈가 빠지는 것 | 설계 `## 미룸` | Task 3-1 · Task 3-2(결정 B57 · B58) · Task 3 · Task 10(결정 B55) |
| 계획 2 의 코드와 어긋난 이름 · 인자 · 꼴 일곱 | PR #495 통합 리뷰의 계획 3 몫 | Task 1 의 표 · Task 3 · 4 · 7 · 10 · 11 · 13 |
| 문서마다 읽을 작업 트리 또는 git 리비전을 경로와 함께 넘긴다. 방향 · 본문 · 목차가 같은 사본을 읽는다 | 설계 `### Deferred to plan` 의 참고 지적(be6276ae) | Task 3(결정 B42) · Task 5(본문 하나를 받아 방향 · 본문 · 목차가 함께 쓴다) |
| 선이 겹치지 않게 하는 방법(연결점 · 통로 배정)은 계획이 정한다 | 같은 절의 참고 지적(e77cdb2c) | Task 9 |
| 간트의 빈 기간 · 방향 절을 무엇으로 확인하는지(AC12 · AC13) | 같은 절의 첫 줄(2e6610eb) | Task 11 · Task 6 의 시험 |
| 기준별 확인 상태는 문서에 그 칸이 생길 때까지 보이지 않는다 | 설계 §9 · 참고 지적(45eb3ecc) | Task 6(자리를 만들지 않는다) |
| JavaScript 계산(그래프 배치 · 시간축 · 문서 절 읽기)의 테스트를 무엇으로 돌릴지 | 설계 `## Handoff Context` | 계획 2 와 같다 — `node --test` |
| 화면 글을 평소 쓰는 말로 · 화면 글 목록 · 설계 글을 바꾸자는 안은 표로 | 리더가 옮긴 사용자 말(2026-12-21) · 결정 B36 | 아래 「화면 글 목록」 |
| 에픽 팝업과 「크게 열기」 · 목차로 절 가기 · 간트 확대 · 축소를 실제 창에서 걸어 본다 | 설계 Verification Plan 3 | Task 17 |

## Global Constraints

계획 2 의 Global Constraints 가 그대로 선다. 아래는 그 가운데 이 계획이 닿는 것과 더하는 것이다.

- 화면은 세션에 입력을 보내지 않는다. 링크는 `https://github.com/` 로 시작하는 주소만 연다. 사용자의 `keys.json` 과 herdr 레이아웃 파일을 고치지 않는다(§11 · §5).
- 화면이 밖으로 하는 일은 계획 2 의 셋 그대로다. ① `main.js` 의 한 자리에서 `exec` 로 `python3` 를 부른다 — 이 계획은 그 한 자리로 수집기의 `doc` 명령도 부른다 ② herdr 의 명령 셋(`agent.focus` · `terminal.peek` · `mod.open`)을 `run` 으로 부른다 ③ 링크를 연다. 링크를 여는 자리는 `ui.js` 안의 둘이다: 계획 2 의 `link()` 와, 문서 본문 속 링크를 받는 `markdown()`. 둘 다 `safeUrl` 을 거친다.
- 화면은 문서 파일을 직접 읽지 않는다(§11). `readTextFile` 로 읽는 것은 계획 2 의 시작 글(`boot.py`) 하나다.
- 문서는 믿지 않는 입력이다. 마크다운은 `ui.js` 의 `markdown()` 한 자리에서만 그리고, 그 자리는 HTML 을 그리지 않는다(`raw_html(false)`). 문서의 글을 명령 인자로 쓰지 않는다 — 수집기에 넘기는 경로 · 브랜치 · 커밋은 수집기 출력에서 온 값이고, 인자 하나씩 글자 그대로 간다(셸을 거치지 않는다).
- mod 원본 폴더에는 직접 쓴 코드와 직접 그린 아이콘만 둔다(AC18). 그래프 배치와 시간축도 직접 쓴다. 시안(`~/.claude/sdd-mirror/artifact-dashboard/herdr-mod/`)은 참고만 하고 코드 · 아이콘을 옮기지 않는다. 남이 만든 herdr mod 를 들여와 돌려 보지 않는다.
- **원본 폴더에 대고 `herdr-app check` 를 돌리지 않는다.** 점검은 임시 사본에만 돌린다(계획 2 의 도우미 `check`).
- herdr mod 를 짓는 법은 `herdr-app --skill` 과 herdr 설치본의 `AGENTS.md` · `herdr.d.ts` · `gpui-kit.d.ts` 를, 터미널은 `hc --skill` 을 그때 읽는다. 기억으로 쓰지 않는다. 계획을 쓰며 확인한 것(herdr-app 0.1.21 · 2026-12-21):
  - `TextView` · `ScrollHandle` · `Tabs` · `Tab` · `Accordion` · `AccordionItem` · `AccordionHeader` · `AccordionTrigger` · `AccordionPanel` 은 `gpui-base` 에서, `View` · `div` · `svg` · `PathBuilder` 는 `gpui-kit` 에서 온다.
  - `Tabs` 와 `Accordion` 은 상태를 스스로 갖지 않는다. 고른 탭은 `Tab` 의 `selected(…)` 로 주고 `on_click` 으로 받으며, 펼침은 `AccordionItem` 의 `open(…)` 으로 주고 `AccordionTrigger` 의 `on_change((펼쳤는가, cx) => …)` 로 받는다. 둘 다 아무것도 그리지 않는다 — 모양은 화면이 입힌다.
  - 요소에 올리고 내리는 것은 `on_hover((올렸는가, cx) => …)` 로 받는다. 가로 · 세로로 미는 것은 `overflow_x_scroll()` · `overflow_y_scroll()` 이고 손잡이는 `track_scroll(handle)` 로 단다.
  - 선은 `PathBuilder.stroke(굵기)` 에 `move_to(x, y)` · `line_to(x, y)` 로 긋고 `globalThis.window.paint_path(path.build(), 색)` 으로 그린다(`paint_path` 는 `gpui-kit` 의 export 가 아니다).
  - `globalThis.window.open_dialog` 는 herdr mod 안에서 서지 않는다(「needs a ShellRoot as the window's first view」).
  - 링크를 코드에서 여는 길은 `cx.open_url(주소)` 다. `TextView` 의 `on_link_click(handler)` 는 본문 속 링크를 누를 때의 기본 열기를 대신한다.
  - `ScrollHandle.new()` 는 `init` 에서 만들고, `scroll_to_item(i)` 는 그 손잡이를 단 요소의 i 번째 자식으로 간다.
- 새 모듈 `route.js` · `docs.js` · `docsections.js` · `graph.js` · `timeline.js` 는 `herdr` · `gpui-kit` · `gpui-base` 를 import 하지 않는다 — node 가 그대로 읽는다.
- 화면에 보이는 글은 모두 `words.js` 에 둔다. 글은 아래 「화면 글 목록」 을 따른다 — 평소 쓰는 말로 짧게, GitHub · Claude Code · herdr 가 이미 쓰는 말은 그대로. 이 레포 문서의 말투(칸 · 꼴 · 까닭 · 싣다)와 지어낸 낱말은 화면에 쓰지 않는다.
- 테스트는 화면 글을 글자로 물지 않는다. 자료에서 온 값(번호 · 이름 · 수 · 경로)과 동작(차례 · 갈래 · 빈 값)을 본다. 글쓰기 규칙 문서나 문구를 고정하는 장치를 만들지 않는다.
- `test_lookout_mod_files.py` 는 주석까지 센다 — mod 의 `.js` 주석에 `run` · `exec` · `props` · `href` · `fetch` 를 낱말로 쓰면 실패한다.
- `lookout_main.test.mjs` 와 `lookout_views.test.mjs` 는 `herdr` · `gpui-kit` · `gpui-base` 를 가짜로 바꿔 끼운다. 가짜에 없는 이름을 화면 코드가 import 하면 두 파일이 통째로 실패한다. 새 이름(`TextView` · `ScrollHandle` · `Tabs` · `Tab` · `Accordion` 다섯 · `PathBuilder`)을 처음 들이는 과제가 두 파일의 가짜에 그 이름을 더하고(`init` 이 `cx.focus_handle()` 을 부르면 가짜 `cx` 에도), 화면 코드를 고친 과제는 두 파일을 함께 돌린다.
- 경로 · 기본 브랜치 · 브랜치 이름 · 모델 이름을 코드에 박지 않는다(C1). 판 번호를 코드 · 테스트 · 문서에 숫자로 박지 않는다 — 판은 `plugin.json` 에서 읽는다.
- 수집기 쪽 규칙은 계획 1 과 같다: 읽기만 한다 · 읽지 못해도 종료 코드 0 과 사유 · 파이썬은 `sys.executable` 로 · 파일은 `encoding="utf-8"` 로.
- 모든 실패에 대비하지 않는다(`docs/plugin-authoring.md`). 이 계획이 적은 갈래만 만든다.
- 판 올림: `plugins/spec-distill/.claude-plugin/plugin.json` 의 판을 그때 기본 브랜치의 판보다 minor 하나 위로 올리고 `CHANGELOG.md` 머리에 적는다(Task 16). 구현을 시작하기 전에 기본 브랜치를 합친다.
- 테스트는 과제마다 그 과제의 테스트 파일만 돌린다. 전체 스위트는 과제에 넣지 않는다 — 머지 전에 리더가 한 번 돌린다. 하위 agent 에게 보내는 글에 아래 줄을 그대로 싣는다:
  「전체 스위트는 `python3 <spec-distill 설치본>/scripts/suite_lock.py run --lock <리더가 준 suite-lock 경로> --owner <이름> --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'` 으로만 돌린다. 과제 안에서는 돌리지 않는다.」
- 구현 커밋마다 `Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md` 트레일러를 단다. 커밋 설명은 한국어, `type` · `scope` 는 영어다.
- 새 테스트는 작업 트리 · `~/.claude` · herdr 홈(`~/.config/herdr-app`) · 고정 `/tmp` 경로를 건드리지 않는다. 임시 폴더는 `TMPDIR` 아래에 만들고 끝날 때 비운다.
- 실제 herdr 창에 띄우고 herdr 홈에 쓰는 걸음은 Task 17 하나다. 띄우기 전에 리더에게 알린다. 띄운 덮개 · 탭은 그 걸음이 끝나면 바로 닫고, herdr 홈에 넣은 폴더는 치울지 남길지 리더에게 묻는다 — 답을 받기 전에는 지우지 않는다.
- 테스트 픽스처에는 지어낸 값만 둔다. 실제 수집 출력 · 실제 문서의 글을 옮기지 않는다.
- 「계획이 정한 테스트」 로 표시한 테스트 코드는 이 계획이 적은 것이다. 리뷰어에게 그 표시를 함께 넘긴다 — 구현만큼 의심해서 본다.

## Review Focus

1. 문서가 비었거나, 제목이 하나도 없거나, 코드 울타리가 닫히지 않은 채 끝난다 → 본문은 한 덩어리로 보이고 목차는 비며 방향은 「읽을 수 있는 항목이 없습니다」 로 보인다. 터지지 않는다(Task 6 — `sectionsOf` · `specDirection` 의 빈 문서 시험, Task 7 — 그런 본문으로 점검).
2. 에픽의 의존이 서로를 가리키거나(순환), 자기 자신을 가리키거나, 그 로드맵에 없는 번호를 가리킨다 → 배치가 끝나고, 없는 번호와 자기 자신으로 가는 선은 빠지며, 남은 선은 겹치지 않는다(Task 9).
3. 시각이 뒤바뀌어 있거나(승인이 스펙을 쓴 때보다 앞 · 머지가 연 때보다 앞) 날짜로 읽을 수 없는 글이다 → 그 조각만 그리지 않고 나머지는 그린다. 길이가 음수인 막대가 없다(Task 11).
4. 문서 경로 · 브랜치 이름에 공백 · 한글 · 따옴표 · `$` 가 있거나 `-` 로 시작한다 → 인자 하나로 글자 그대로 수집기에 가고, 선택 인자로 읽히지 않는다(Task 5 — `docArgv` 시험).
5. 보던 로드맵 · 에픽이 다음 수집에서 사라지거나(브랜치가 지워짐 · 터미널을 닫음), 본문을 받는 사이 다른 문서로 옮겨 간다 → 화면은 「찾을 수 없습니다」 를 보이고 터지지 않으며, 늦게 온 본문이 다른 문서 자리에 보이지 않는다(Task 4 — `find` 시험과 사라진 로드맵 점검, Task 5 — `keyOf` 시험).

## 파일 지도

`plugins/spec-distill/herdr/lookout/` — 계획 2 가 만든 mod 원본.

| 파일 | 맡는 것 | herdr 를 부르나 |
|---|---|---|
| `route.js`(새) | 화면의 길 — 길이 가리키는 레포 · 로드맵 · 에픽 찾기 · 점검 때의 첫 길 | 아니오 |
| `docs.js`(새) | 문서 청하기 — 어느 문서를 어느 브랜치에서 청할지 · 수집기 `doc` 명령의 인자 · 출력 읽기 | 아니오 |
| `docsections.js`(새) | 문서에서 절 · 목차 · 방향 목록을 읽는다 | 아니오 |
| `graph.js`(새) | 구조 · 흐름 그림의 선 고르기와 배치 | 아니오 |
| `timeline.js`(새) | 간트의 줄 · 조각 · 눈금 | 아니오 |
| `view_roadmap.js`(새) | 로드맵 화면 — 개요 · 타임라인 · 보드 · 문서, team 형식의 목록 | 예(그리기) |
| `view_epic.js`(새) | 에픽 화면 — 개요 · 스펙 · 계획 · 세션. 개요 조각은 에픽 팝업도 쓴다 | 예(그리기) |
| `view_doc.js`(새) | 문서 보기 조각 — 본문 · 목차 · 어느 판 | 예(그리기) |
| `draw_direction.js`(새) | 방향 조각 | 예(그리기) |
| `draw_graph.js`(새) | 배치 결과를 상자와 선으로 그린다 | 예(그리기) |
| `draw_gantt.js`(새) | 간트를 그린다 | 예(그리기) |
| `main.js`(고침) | 길 둘을 더한다 · 문서 본문을 받아 간직한다 · 에픽 팝업 · 접고 펴기 | 예 |
| `frame.js`(고침) | 옆줄의 로드맵 · 에픽 항목에 누르기 | 예(그리기) |
| `view_board.js`(고침) | 로드맵 한 줄을 그리는 조각을 내보낸다 · 카드에 누르기 | 예(그리기) |
| `ui.js`(고침) | 탭 줄 · 접는 줄 · 마크다운 한 자리 · 단계 막대와 범례(홈에서 옮김) · 짧은 세션 줄 | 예(그리기) |
| `view_home.js`(고침) | 단계 막대와 범례를 `ui.js` 에서 들여온다(Task 10) | 예(그리기) |
| `view_sessions.js` · `sessions.js`(고침) | 마지막 답의 마크다운 기호 떼기 · 「불러오는 중」 의 조건(Task 3-2) | 예(그리기) · 아니오 |
| `store.js`(고침) | 아는 출력 꼴 번호 · 이슈와 기본 브랜치의 앞 값 잇기(Task 3) | 아니오 |
| `boot.py`(고침) | 수집기를 찾지 못한 이유의 글(Task 3-1) | — |
| `words.js`(고침) | 화면 글 | 아니오 |
| `icons/*.svg`(더함) | 탭 · 문서 · 닫기 · 확대 · 축소에 쓸 것 | — |

그 밖:

- `plugins/spec-distill/scripts/lookout_doc.py` — `.git` 과 크기(Task 2). `lookout_epics.py` · `lookout_github.py` · `lookout_collect.py` — `docs_at` · `issues_read` · 출력 꼴 번호(Task 3)와 사유 글(Task 3-1). `lookout_sessions.py` · `lookout_doc.py` · `gh_repo.py` — 사유 글(Task 3-1).
- `plugins/spec-distill/tests/` — 새 `lookout_route.test.mjs` · `lookout_docs.test.mjs` · `lookout_docsections.test.mjs` · `lookout_graph.test.mjs` · `lookout_timeline.test.mjs` · `fixtures/lookout/bodies.json`, 고침 `test_lookout_mod_check.py` · `test_lookout_mod_files.py` · `test_lookout_doc.py` · `test_lookout_epics.py` · `test_lookout_collect.py` · `test_lookout_github.py` · `test_lookout_sessions.py` · `test_gh_repo.py` · `lookout_store.test.mjs` · `lookout_sessions.test.mjs` · `lookout_main.test.mjs` · `lookout_views.test.mjs` · `fixtures/lookout/seed.json`.
- `plugins/spec-distill/README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json`(Task 16).
- 로드맵 E1 블록의 경로 예약에 없는 파일: 위의 mod 폴더 · 테스트 · `lookout_doc.py` · `lookout_epics.py` · `lookout_github.py` · `lookout_sessions.py` · `lookout_collect.py` · `gh_repo.py` · `CHANGELOG.md` · `plugin.json`. 예약에 있는 파일: `README.md`.

## 자료의 꼴

**수집기 출력** — 계획 2 의 꼴(`schema` 2)에서 달라지는 것(Task 3 · 결정 B42 · B55): `schema` 가 3 이고 `epics[]` 에 `docs_at`, `roadmaps[]` 에 `issues_read` 가 더해진다.

```
epics[].docs_at = { branch, commit }
                  수집기가 그 에픽의 스펙 · 계획을 실제로 읽은 자리. 상태 계산이 고른 끝 커밋이 있으면 머지되지 않은
                  첫 브랜치의 이름과 그 커밋, 없으면(모두 머지됨 · 브랜치 없음) 레포의 기본 브랜치 이름과 그 커밋
roadmaps[].issues_read = 이 로드맵 문서가 가리키는 이슈 번호 모두에 GitHub 의 답을 받았으면 true(번호가 없어도 true).
                  묻지 않았거나 하나라도 답을 받지 못했거나 로드맵 문서를 읽지 못했으면 false
```

**문서 명령의 출력**(계획 1 그대로) — `{ schema, ok: true, text, source: { kind: "worktree", path } | { kind: "commit", commit } }` 또는 `{ schema, ok: false, reason }`.

**화면 안의 값** — 계획 2 의 `Term` · `MachineState` · `Session` 에 아래를 더한다. 그리고 `MachineState` 의 로드맵에는 `store.js` 가 `issues_unread: true` 를 붙일 수 있다 — 이슈의 답을 다 받은 적이 한 번도 없다(에픽의 `prs_unread` 와 같은 뜻).

```
RoadmapRef = { machine, common, roadmap }     machine  머신 이름(이 컴퓨터는 null)
EpicRef    = RoadmapRef + { epic }            common   repos[].common · roadmap  roadmaps[].key · epic  epics[].id
Route    = 계획 2 의 { view: "home" | "inbox" | "board" | "sessions", pick }
         | { view: "roadmap", at: RoadmapRef, tab: "overview" | "timeline" | "board" | "docs", doc }
         | { view: "epic",    at: EpicRef,    tab: "overview" | "spec" | "plan" | "sessions", doc }
             doc      그 탭에서 고른 문서의 레포 상대경로 | null(그 탭의 첫 문서)
Found    = { machine, state, repo, roadmap, epic }      못 찾은 것부터 뒤는 null
DocReq   = { machine, folder, branch, path, commit }    수집기 `doc` 명령에 넘길 것. commit 은 null 일 수 있다
DocBody  = { status: "loading" }
         | { status: "ok", text, source }               source 는 문서 명령이 준 그대로
         | { status: "refused", reason }                수집기가 거절했거나 읽지 못했다(사유는 수집기의 글)
         | { status: "failed", reason }                 명령이 실패했다
Section  = { level, title, text }                       level 1–6. 첫 조각은 제목 앞의 글(level 0 · title "")
Item     = { id, text }                                 id  줄 머리의 번호(G1 · C2 · AC3 · B7 · K4 …) | null · text  번호를 뗀 줄(근거 번호는 그대로 남는다)
Direction = { lead, groups: [{ kind, items: [Item] }], sources: [{ kind, path }] }
             kind(groups)   "goals" | "does" | "nongoals" | "antigoals" | "constraints" | "criteria"
                            | "decisions" | "evidence" | "open" | "risks" — 이 차례. 줄이 없는 묶음은 없다
             kind(sources)  "spec" | "bundle" | "brief" | "roadmap"
Layout   = { width, height, nodes: [{ id, x, y, w, h }], edges: [{ from, to, back, points: [[x, y], …] }] }
             back     순환을 끊느라 뒤집어 놓은 선이면 true
Bar      = { kind: "design" | "plan" | "build", from, to, strength }     ms. strength 는 build 만 0–1, 그 밖은 1
GanttRow = { id, title, stage, column, bars: [Bar], dot, end, state, prs: [{ number, state, from, to, url }] }
             dot      승인 기록 없이 스펙을 쓴 때만 있을 때 그 시각(ms) | null
             end      끝 표지를 달 시각(ms) | null
             state    { kind: "done", days } | { kind: "done-unknown" } | { kind: "build", count }
                      | { kind: "wait", after: [<에픽 번호>] } | { kind: "other" }
```

**점검용 자료** — 계획 2 의 `SEED` 에 둘을 더한다. `START` 에 `"roadmap"` · `"epic"` · `"popup"` 이 더해진다.

```
SEED.open   = { machine, common, roadmap, epic, tab, doc }   첫 길이 가리킬 곳(machine 이 빈 글이면 이 컴퓨터). epic 은 START 가 "epic" · "popup" 일 때.
              "popup" 은 전체 보드 위에 그 에픽의 팝업을 띄운 채로 시작한다
SEED.bodies = { "<레포 상대경로>": <문서 명령의 출력> }       그 경로를 청하면 받은 것으로 친다. 없는 경로는 「불러오는 중」
```

## 화면 글 목록

계획 3 이 만드는 화면에 보이는 글 전부다. 계획 2 의 목록에 있는 글(단계 다섯 · 머지 수의 다섯 꼴 — 「PR 머지 수 모름」 포함 · 세션의 상태와 역할 · PR 표지 · 「이전 내용을 보여 줍니다」 · 「일부를 읽지 못했습니다」 · 「지휘하던 세션이 지금은 없습니다」 · 「브랜치로 짐작」 · 「확인할 수 없음」)은 그대로 쓰고 여기 다시 적지 않는다. 「출처」 가 「설계」 인 글은 설계문서의 글 그대로이고, 「계획」 인 글은 이 계획이 지은 것이다. `<…>` 는 자료에서 온 값이다.

### 로드맵 화면

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 머리 | `<레포 이름>` › `<로드맵 제목>` + 머신 표지 | 늘 | 설계 |
| 탭 | 개요 · 타임라인 · 보드 · 문서 | team 형식이 아닌 로드맵 | 설계(§8) |
| 빈 화면 | 이 로드맵을 찾을 수 없습니다 | 보던 로드맵이 자료에서 사라졌을 때 | 계획 |
| 개요 · 절 제목 | 지휘 세션 | 늘 | 설계 |
| 개요 · 지휘 세션 | 지휘 세션이 없습니다 | 지휘 세션이 적혀 있지 않을 때 | 계획 |
| 개요 · 절 제목 | 방향 | 늘 | 설계 |
| 개요 · 절 제목 | 에픽 진행 | 늘(단계 막대와 범례) | 계획 2 의 글 |
| 개요 · 절 제목 | 구조 그림 — 에픽이 넘기고 받는 것 | 늘 | 계획(설계 §8 의 「구조 그림(에픽이 무엇을 넘기고 받는가)」 를 줄임) |
| 개요 · 구조 그림 | 넘기고 받는 것이 문서에 적혀 있지 않습니다 | 그릴 선이 하나도 없을 때 | 계획 |
| 개요 · 구조 그림 아래 | `<에픽 번호>` → `<에픽 번호>` · `<문서에 적힌 줄 그대로>` | 에픽의 상자에 올렸을 때, 그 에픽에 닿는 선마다 | 계획 |
| 개요 · 절 제목 | 흐름 그림 — 먼저 끝나야 하는 에픽 | 늘 | 계획(설계 §8 의 「흐름 그림(의존)」 을 풀어 씀) |
| 개요 · 그림의 상자 | `<에픽 번호>` `<제목>` · `<단계 낱말 그대로>` | 에픽마다 | 설계 |
| 개요 · 절 제목 | 이 로드맵의 세션 | 늘 | 설계 |
| 개요 · 세션 줄 | `<상태>` · `<이름>` · `<역할>` · `<모델>` | 세션마다. 지휘 세션도 같은 줄 | 계획(에픽 화면의 줄 — 사용자 결정 B56 — 을 로드맵 개요에도 쓴다. 낱말은 계획 2 의 글) |
| 개요 · 세션 | 이 로드맵에서 열린 세션이 없습니다 | 없을 때 | 계획 |
| 개요 · 절 제목 | 이슈와 PR | 늘 | 설계 |
| 개요 · 이슈 | #`<번호>` `<제목>` · 열림 · 닫힘 | 로드맵 문서가 가리키는 이슈마다 | 설계(낱말은 GitHub) |
| 개요 · 이슈와 PR | 연결된 이슈와 PR 이 없습니다 | 이슈와 모든 에픽의 PR 답을 받았고 둘 다 없을 때만 | 계획 · 사용자 결정 B55 |
| 개요 · 이슈와 PR | GitHub 확인 중 · GitHub 을 읽지 못했습니다 — `<이유>` · GitHub 에서 일부를 읽지 못했습니다 — `<이유>` · 확인할 수 없음 | 답을 다 받은 적이 없고 보일 이슈가 없을 때 | 계획 2 의 글(쓰는 자리는 사용자 결정 B55) |
| 타임라인 · 범례 | 설계 · 계획 · 구현 · 완료 · PR | 늘 | 설계(네 조각) · 「PR」 은 계획 |
| 타임라인 · 버튼 | 확대 · 축소 | 늘 | 계획 |
| 타임라인 · 눈금 | `<월>`/`<일>` · 오늘 | 늘 | 계획 |
| 타임라인 · 상태 글 | `<단계 낱말>` · `<n>`일 걸림 | 완료 칸의 에픽이고 마지막 머지 시각을 알 때 | 사용자 결정 B44(아래 「설계의 글 → 바꾼 글」) |
| 타임라인 · 상태 글 | `<단계 낱말>` · 끝난 때 모름 | 완료 칸의 에픽인데 머지 시각을 읽지 못했을 때 | 설계 |
| 타임라인 · 상태 글 | `<단계 낱말>` · PR `<m>`/`<t>` 머지(계획 2 의 머지 수 다섯 꼴) | 구현 칸의 에픽 | 설계 |
| 타임라인 · 상태 글 | `<단계 낱말>` — `<에픽 번호>` 다음 | 대기 칸의 에픽이고 끝나지 않은 의존이 있을 때 | 설계 |
| 타임라인 · 상태 글 | `<단계 낱말>` | 그 밖 | 설계 |
| 타임라인 · PR 줄 | #`<번호>` `<열림 · 머지됨 · 닫힘>` — GitHub 링크 | 에픽에 귀속한 PR 마다 | 계획(낱말은 GitHub · 계획 2 의 PR 표지) |
| 타임라인 · 빈 화면 | 날짜 기록이 있는 에픽이 없습니다 | 그릴 조각이 하나도 없을 때 | 계획 |
| 문서 · 고르기 | 로드맵 문서 · 목표가 적힌 문서 | 늘(목표가 적힌 문서는 로드맵이 가리킬 때만) | 설계 |
| team 형식 | team 형식 로드맵은 에픽 목록만 볼 수 있습니다 | team 형식 로드맵을 열었을 때 | 계획 |
| team 형식 · 줄 | `<번호>` `<제목>` · `<단계 글 그대로>` · `<사유>` | 블록마다 | 설계 |

### 방향

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 이끄는 글 | `<제목 아래 인용 줄>` | 스펙에 그 줄이 있을 때 | 설계 |
| 묶음 이름 | 목표와 이유 · 하는 것 · 하지 않는 것 · 지킬 것 · 끝났다고 보는 기준 · 정한 것과 이유 · 근거 · 열린 질문 · 위험 | 그 문서에 줄이 있는 묶음만 | 설계(§9) · 「목표와 이유」 · 「정한 것과 이유」 는 사용자 결정 B44 |
| 접힌 묶음 | `<묶음 이름>` `<n>` | 「목표와 이유」 · 「하지 않는 것」 은 늘 펼쳐 있고, 나머지는 접혀 있다가 누르면 펴진다 | 설계 |
| 딸린 줄의 이름 | 이렇게 되면 실패 | 「하지 않는 것」 바로 아래에, 그 문서에 그 줄이 있을 때(접지 않는다) | 설계(§9 — 「하지 않는 것에 딸린 줄」) |
| 항목 | `<번호>` `<줄 그대로>` `<근거 번호>` — 줄은 문서에 적힌 글자 그대로다(굵게 · 코드 표시를 풀지 않는다) | 줄마다 | 설계 |
| 맨 아래 | 에이전트가 읽는 문서 — `<경로>` | 읽은 문서마다 | 설계 |
| 빈 자리 | 이 문서에서 읽을 수 있는 항목이 없습니다 | 문서를 받았는데 묶음이 하나도 없을 때 | 계획 |
| 빈 자리 | 목표가 적힌 문서가 로드맵에 적혀 있지 않습니다 | 로드맵에 `source_brief` 가 없을 때(로드맵 문서의 결정 기록만 보인다) | 계획 |

### 문서 보기

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 어느 판 | 작업 폴더 — `<경로>` | 그 브랜치의 작업 폴더에서 읽었을 때 | 계획(낱말 「작업 폴더」 · 「커밋」 은 설계 §3) |
| 어느 판 | 커밋 `<앞 8자>` | 커밋에서 읽었을 때 | 계획(낱말은 설계 §3) |
| 옆 | 목차 | 제목이 하나라도 있을 때 | 설계 |
| 본문 자리 | 불러오는 중 | 본문을 받는 동안 | 계획 2 의 글 |
| 본문 자리 | 문서를 열 수 없습니다 — `<수집기가 준 사유 그대로>` | 수집기가 거절했거나 읽지 못했을 때 | 계획(사유를 그 자리에 보이는 것은 설계) |
| 본문 자리 | 문서를 가져오지 못했습니다 — `<이유>` | 명령이 실패했을 때 | 계획 |
| 본문 자리 | 빈 문서입니다 | 받은 본문에 글이 없을 때 | 계획 |

### 에픽 화면

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 머리 | `<레포 이름>` › `<로드맵 제목>` › `<에픽 번호>` `<제목>` · `<단계 낱말>` · 머지 수 | 늘 | 설계 |
| 탭 | 개요 · 스펙 · 계획 · 세션 | 늘 | 설계(§8) |
| 빈 화면 | 이 에픽을 찾을 수 없습니다 | 보던 에픽이 자료에서 사라졌을 때 | 계획 |
| 개요 · 절 제목 | 방향 · 로드맵에서의 자리 · 진행 순서 · 받는 것 · 넘기는 것 · 아키텍처 · 맡은 세션 | 늘 | 설계(§8) · 「로드맵에서의 자리」 · 「진행 순서」 · 「아키텍처」 는 계획이 줄인 것 |
| 개요 · 진행 순서 | 스펙 · 계획 `<n>`개 · 태스크 `<n>`개 · PR #`<번호>` `<상태>`(GitHub 링크) · 머지 수(계획 2 의 다섯 꼴) | 있는 것만. 스펙 · 계획이 없으면 그 상자에 「아직 없음」 | 계획(무엇을 보일지는 설계 §8 · 머지 수는 계획 2 의 글) |
| 개요 · 진행 순서 | `<월>`/`<일>` 씀 · `<월>`/`<일>` 승인 | 스펙의 날짜를 알 때 | 계획 |
| 개요 · 받는 것 · 넘기는 것 | `<문서에 적힌 줄 그대로>`(글자 그대로 — 굵게 · 코드 표시를 풀지 않는다) | 줄마다 | 설계 |
| 개요 · 받는 것 · 넘기는 것 | 적힌 것이 없습니다 | 줄이 없을 때 | 계획 |
| 개요 · 아키텍처 | 이 스펙에는 그림이 없습니다. 스펙에 그림이 실리면 이 자리에 보입니다 | 늘 | 설계 |
| 개요 · 맡은 세션 | 이 에픽을 맡은 세션이 없습니다 | 없을 때 | 계획 |
| 개요 · 세션 — 세션 줄 | `<상태>` · `<이름>` · `<역할>` · `<모델>`, 브랜치 이름으로 이은 것이면 「브랜치로 짐작」 | 세션마다 | 사용자 결정 B56 · 「브랜치로 짐작」 은 설계 §7 |
| 스펙 | 아직 스펙이 없습니다 | 스펙도 묶음도 없을 때 | 계획 |
| 스펙 | 아직 스펙이 없어 에픽 묶음을 보여 줍니다 | 스펙이 없고 묶음이 있을 때 | 계획 |
| 계획 · 접는 칸 | `<파일 이름>` · 태스크 `<n>`개 · `<월>`/`<일>` | 계획마다 | 계획(접는 칸과 태스크 목록은 설계 §8) |
| 계획 · 태스크 | Task `<n>` `<제목>` | 태스크마다 | 계획(번호와 제목을 보이는 것은 설계) |
| 계획 · 본문 자리 | 이 계획을 찾을 수 없습니다 | 화면의 길이 가리키는 계획이 자료에 없을 때 | 계획 |
| 계획 · 버튼 | 본문 보기 | 계획이 둘 이상일 때, 고르지 않은 계획에 | 계획 |
| 계획 | 아직 계획이 없습니다 | 계획이 없을 때 | 계획 |
| 세션 · 절 제목 | 맡은 세션 · 이 단계로 본 근거 · 브랜치 · PR | 늘 | 설계(§8) |
| 세션 · 근거 | `<수집기가 준 근거 그대로>` | 있을 때. 없으면 「적힌 근거가 없습니다」 | 설계 · 「적힌 근거가 없습니다」 는 계획 |
| 세션 · 브랜치 | `<브랜치 이름>` · `<커밋 앞 8자>` | 브랜치마다. 끝 커밋이 없으면 「아직 없음」 | 계획 |
| 세션 · PR | 이 에픽에 연결된 PR 이 없습니다 | PR 답을 받았고(`prs_unread` 가 아니다) 귀속한 PR 이 없을 때. 답을 받은 적이 없으면 「이슈와 PR」 과 같은 글 | 계획 |

### 에픽 팝업

| 어디 | 글 | 언제 보이나 | 출처 |
|---|---|---|---|
| 머리 | `<에픽 번호>` `<제목>` · `<단계 낱말>` | 늘 | 설계 |
| 버튼 | 크게 열기 | 늘 | 설계 |
| 버튼 | 닫기 | 늘(Esc 키와 바깥 누르기로도 닫힌다) | 계획 |

### 수집기가 준 사유

「일부를 읽지 못했습니다 — 」 · 「문서를 열 수 없습니다 — 」 · 「GitHub 을 읽지 못했습니다 — 」 뒤에 붙는 글이다. 지금 글과 바꿀 글은 Task 3-1 의 표에 있다(사용자 결정 B57 · B58).

### 설계의 글 → 바꾼 글

설계문서의 화면 글 가운데 바꾼 것은 셋이다 — 사용자 결정 B44.

| 설계의 글 | 바꾼 글 | 이유 |
|---|---|---|
| 「완료 · 4일 걸림」(§8 간트의 상태 글 예) | 「머지됨 · 4일 걸림」 — 단계 낱말을 그대로 쓴다 | §3 이 「카드와 간트의 상태 글에는 컨트롤 플레인이 낸 단계 낱말을 그대로 적는다」 고 적는다. 「완료」 는 칸 이름이고 단계 낱말은 「머지됨」 · 「끝남」 이다 |
| 「목표와 까닭」(§9 방향의 묶음 이름) | 「목표와 이유」 | 평소 쓰는 말로 |
| 「정한 것과 까닭」(§9) | 「정한 것과 이유」 | 평소 쓰는 말로 |

---

### Task 1: 가벼운 다시 확인

설계문서가 근거로 든 자리와 계획 2 가 약속한 이름이 지금 코드에서도 그런지 본다. 코드를 바꾸지 않는다. 하나라도 다르면 멈추고 무엇이 다른지 보고한다 — 이름을 바꿔 읽고 지나가지 않는다.

**Files:** 없음(결과는 git 이 추적하지 않는 보고 파일에 적는다).

- [ ] **Step 1: 계획 2 가 머지된 기본 브랜치를 합쳤는지 확인**

Run: `git fetch origin` 뒤 `git rev-list --count HEAD..origin/HEAD` 와 `git ls-files plugins/spec-distill/herdr/lookout/frame.js`
Expected: `0` 과 그 파일 한 줄. 아니면 멈추고 리더에게 알린다 — 계획 2 가 아직 머지되지 않았다.

- [ ] **Step 2: 계획 2 의 실제 코드를 그 계획의 Interfaces 와 견준다**

| 볼 곳 | 있어야 하는 것 |
|---|---|
| `main.js` | `this.route` 가 `{ view, pick }` 꼴 · `go(route, cx)`(지금은 `{ view, pick }` 만 남긴다) · `init` 의 `START` 검사(`float` 와 `SCREENS` 밖이면 던진다) · `VIEWS` · `render` 끝의 빈 화면 제목 `W.screens[this.route.view]` · `close(cx)` · `dock(view)` · `jump(주소)` · `peek(주소)` · `this.states`(머신 → MachineState) · 화면이 받는 `view.sessions` · `exec(` 가 한 자리 · `START` 와 `SEED.pick` 을 읽는 자리 |
| `frame.js` | 옆줄이 레포 › 로드맵 › 에픽을 그리는 자리(누르기는 없다) |
| `view_home.js` · `view_inbox.js` · `view_board.js` · `view_sessions.js` | 저마다 `render(t, view)` 하나를 내보낸다 |
| `ui.js` | `SIZE` · `icon` · `machineMark(t, id, machine, path)` · `section(t, scope, title, right, body)` · `statusDot(t, status)` · `link(t, id, label, url)` · `prChip(t, id, pr, now)` · `stageColor(t, column)` · `mergeText(m)`(다섯 꼴, `mergeCount` 가 null 이면 null) · `repoName(repo)`. `.href(` 는 한 자리 |
| `view_home.js` · `view_board.js` · `view_sessions.js` 의 내보내지 않는 함수 | `stageLegend(t, counts)` · `stageBarOf(t, counts)` · `lane(t, key, it)` · `card(t, epic)` · `pending(view, s)` · `nameCell(t, s, depth)` |
| `board.js` | `COLUMNS` · `columnOf(stage)` · `mergeCount(epic, cut)` → `{ merged, total, over, atLeast }` 또는 null. `merged` 는 null 일 수 있다(모름 — 결정 B48) · `stageBar(roadmaps)` · `lanes(states, list)` |
| `sessions.js` | `sessions` · `counts` · `conductorGone(repo, roadmap, list)` · `sessionGroups(list, states)`(`grouped` 는 `github.js` 의 것이다) |
| `github.js` · `store.js` | `safeUrl(url)` · `KNOWN_SCHEMA` · `problemsOf(state, repo)` · 에픽의 `prs_unread` · 머신의 `github_notes[<common>]` |
| `tests/test_lookout_mod_check.py` | `check(seed, start, break_main, poison_words, stub_views)` · `only(seed, …)` · `FIXTURE` · `EMPTY` |
| `tests/test_lookout_mod_files.py` | 순수 모듈 목록 · `ALLOWED_HERDR` · 도우미 `sources()` · 명령 셋 · `exec` 는 `main.js` 의 `"python3"` 하나 · `.href(` 한 자리 · `props()` 는 `overlay` 하나 |

Expected: 모두 있다. 이름이나 꼴이 다르면 멈추고, 다른 것마다 「약속 → 실제」 로 보고한다.

- [ ] **Step 3: 설계가 근거로 든 자리**

- `plugins/spec-distill/scripts/lookout_doc.py` 에 `read_doc` · `_rel_problem` · `_from_worktree` · `_from_commit` 이 있고, `lookout_collect.py` 의 `doc` 명령이 `--folder` · `--branch` · `--path` · `--commit` 을 받는다.
- `lookout_epics.py` 의 `_epic` 이 스펙 · 계획을 `b.get("tip") or atlas.get("default_commit")` 에서 읽고, `branches` 를 `branch_states` 의 `branch` · `tip` 으로 낸다.
- `plugins/spec-distill/references/docreview-profiles/design-doc.md` 의 `protected_headings` 에 `Goals?|목표` · `Non-?goals?|비목표|범위 밖` · `Constraints?|제약` · `Acceptance Criteria|수용 기준` 이 있다(설계 §9 — 방향 절이 찾는 제목 낱말).
- 수집기를 이 레포에서 한 번 돌려(`python3 plugins/spec-distill/scripts/lookout_collect.py status --no-github "$PWD"`) 에픽에 `receives` · `gives` · `deps` · `spec` · `plans` · `prs` · `bundle` 칸이 있는지 본다.

Expected: 모두 그렇다.

- [ ] **Step 4: herdr 의 안내**

- `herdr-app --skill` 을 읽는다.
- herdr 홈의 `gpui-kit.d.ts` 에 `TextView`(`markdown` · `raw_html` · `on_link_click` · `selectable`) · `ScrollHandle`(`scroll_to_item`) · `PathBuilder`(`stroke` · `move_to` · `line_to` · `build`) · `paint_path` · `open_url` · `Accordion` · `Tabs` · `HoverCard` 가 있다.
- 임시 herdr 홈(`HERDR_APP_HOME`)의 탐침 mod 하나에 `herdr-app check` 를 돌려, `gpui-base` 에서 `TextView` · `ScrollHandle` 을 import 할 수 있고 `globalThis.window.paint_path` 가 함수인지 본다. 탐침은 임시 폴더에만 두고 끝나면 지운다.
- `TextView` 의 `raw_html` 안내가 「`false` 면 HTML 태그와 블록을 글자 그대로 보인다」 고 적는지 읽는다 — `<img>` 같은 태그가 그림이 되지 않는다는 근거다(실제 창에서는 Task 17 Step 3 이 본다). `TextView` 에 제목의 글자 크기를 정하는 길이 없는지도 본다(결정 표의 「문서 본문의 글자 크기」 줄 — 길이 있으면 멈추고 보고한다).
- `herdr.d.ts` 의 `exec` 안내에서 출력 한도(계획을 쓸 때 8 MiB)를 읽고, 한도를 넘으면 어떻게 되는지 적혀 있으면 옮겨 적는다(Task 2 의 크기 시험이 이 값을 쓴다).
- 키를 받는 길을 읽는다 — `cx.focus_handle()`(「`init` 이나 이벤트 처리 안에서 만든다」) · `track_focus(handle)` · `on_key_down((event, cx) => …)` · `event.keystroke === "escape"` · `cx.stop_propagation()`, 그리고 그 손잡이로 초점을 옮기는 법. Task 15 가 에픽 팝업을 Esc 로 닫는 데 쓴다. 읽어서 길이 없으면 멈추고 보고한다.

Expected: 모두 그렇다.

- [ ] **Step 5: 결과를 보고 파일에 적는다** — 확인한 것마다 한 줄. 커밋하지 않는다.

---

### Task 2: 수집기 — 문서 보기의 울타리(`.git` · 크기)

**AC:** AC20 의 수집기 몫을 좁힌다 · 설계 `## 미룸` 의 계획 3 행 — 사용자 결정 B40 · B41.

**Files:**
- Modify: `plugins/spec-distill/scripts/lookout_doc.py`
- Test: `plugins/spec-distill/tests/test_lookout_doc.py` · `plugins/spec-distill/tests/test_lookout_collect.py`

**Interfaces:**
- Produces: `lookout_doc.MAX_DOC_BYTES = 1048576`. `read_doc` 의 돌려주는 꼴은 그대로이고 거절하는 경우가 둘 는다.
  1. `rel` 의 조각 가운데 대소문자를 가리지 않고 `.git` 인 것이 있으면 거절한다(규칙 1 에 더한다 — 작업 폴더 길과 커밋 길 모두에 선다). 작업 폴더 길에서는 링크를 다 푼 실제 경로를 그 작업 폴더의 맨 위에서 본 조각에도 같은 규칙을 건다 — 레포 안에 둔 링크(`docs/x.md → ../.git/config`)로 넘어가지 못한다(결정 B40).
  2. 본문이 `MAX_DOC_BYTES` 바이트를 넘으면 읽지 않고 거절한다. 작업 폴더 길은 파일 크기로, 커밋 길은 `git cat-file -s <blob>` 의 크기로 본다. 사유에 크기와 한도를 적는다.
  - 두 사유의 글: 「.git 안의 파일은 열지 않습니다: <경로>」 · 「문서가 너무 큽니다 — <크기>바이트(한도 <한도>바이트)」.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`TestReadDoc` 에 더한다.

```python
def test_rejects_paths_inside_git_folders(self):          # 미룸의 계획 3 행
    def trunk(rel):                                        # 주 작업 폴더 — `.git` 이 진짜 폴더라 그 안의 파일이 읽힌다
        return ld.read_doc(str(self.w), "trunk", rel, None, cp.Deadline(30))
    self.assertTrue((self.w / ".git" / "config").is_file())   # 양성 대조 — 막지 않으면 읽힐 파일이 있다
    for rel in (".git/config", ".git/HEAD", ".GIT/config", "docs/../.git/config"):
        self.assertRejected(trunk(rel), rel)
    self.add_worktree()                                    # 딸린 작업 폴더 — `.git` 이 파일이다
    for rel in (".git", ".Git", "docs/.git/x.md"):
        self.assertRejected(self.read(rel), rel)
    self.g("worktree", "remove", "--force", str(self.wt)); self.wt = None
    self.assertRejected(self.read(".git/config"), "커밋 길")

def test_git_folder_rule_reads_ordinary_neighbours(self):  # 양성 짝 — 이름이 닮았을 뿐인 경로는 그대로 열린다
    wt = self.add_worktree()
    for rel in (".gitignore", "docs/a.git.md", "docs/.github.md"):
        (wt / rel).write_text("x\n", encoding="utf-8")
        self.assertEqual(self.read(rel)["text"], "x\n", rel)
    self.assertEqual(self.read(DOC)["text"], "나\n")

def test_rejects_a_document_over_the_size_limit(self):
    with mock.patch.object(ld, "MAX_DOC_BYTES", 4):         # 「가\n」 는 4바이트 — 한도와 같으면 읽는다
        self.assertIs(self.read(DOC)["ok"], True)
    with mock.patch.object(ld, "MAX_DOC_BYTES", 3):
        got = self.read(DOC)                                # 커밋 길
        self.assertRejected(got, "커밋 길")
        self.assertIn("4", got["reason"])                   # 사유에 크기를 적는다
        self.add_worktree()                                 # 작업 폴더의 「나\n」 도 4바이트
        self.assertRejected(self.read(DOC), "작업 폴더 길")
    self.assertIs(self.read(DOC)["ok"], True)               # 한도가 돌아오면 읽힌다

def test_rejects_a_link_that_resolves_into_the_git_folder(self):   # B40 — 레포 안의 링크로 넘어가지 못한다
    def trunk(rel):
        return ld.read_doc(str(self.w), "trunk", rel, None, cp.Deadline(30))
    docs = self.w / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    os.symlink("../.git/config", str(docs / "to-config.md"))
    os.symlink("../.git", str(docs / "to-git"))
    os.symlink("superpowers/roadmaps/2026-01-01-alpha/roadmap.md", str(docs / "to-roadmap.md"))
    self.assertTrue((docs / "to-config.md").is_file() and (docs / "to-git" / "HEAD").is_file())   # 양성 대조 — 링크가 실제 파일로 풀린다
    self.assertRejected(trunk("docs/to-config.md"), "파일로 가는 링크")
    self.assertRejected(trunk("docs/to-git/HEAD"), "폴더로 가는 링크")
    self.assertIs(trunk("docs/to-roadmap.md")["ok"], True)   # 짝 — 레포 안의 문서로 가는 링크는 그대로 열린다
```

`test_lookout_collect.py` 에 더한다(그 파일에 `lookout_doc` import 가 없으면 `import lookout_doc as ld` 를 더한다).

```python
def test_the_largest_document_fits_the_herdr_exec_output(self):   # B41 · 설계 미룸 — herdr 의 exec 출력 한도
    HERDR_EXEC_OUTPUT = 8 * 1024 * 1024                    # herdr.d.ts 의 exec 안내(Task 1 Step 4 가 다시 읽는다)
    (self.w / "big.md").write_bytes(b"\x01" * ld.MAX_DOC_BYTES)   # JSON 에서 가장 크게 불어나는 글자 — 한 바이트가 여섯 바이트가 된다
    done = self.run_collector("doc", "--folder", str(self.w), "--branch", "trunk", "--path", "big.md")
    out = done.stdout if isinstance(done.stdout, bytes) else done.stdout.encode("utf-8")
    self.assertEqual(done.returncode, 0)
    self.assertIs(json.loads(out)["ok"], True)
    self.assertLess(len(out), HERDR_EXEC_OUTPUT)
```

파일 머리에 `from unittest import mock` 을 더한다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_doc.py -k git_folders -k size_limit`
Expected: FAIL — 주 작업 폴더의 `.git/config` 와 딸린 작업 폴더의 `.git` 이 읽히고, `MAX_DOC_BYTES` 가 없다. `ordinary_neighbours` 는 구현 전에도 PASS 다(막는 규칙이 문서까지 막지 않는지 보는 짝이다). `-k resolves_into` 는 링크가 읽혀 FAIL 이다.

- [ ] **Step 3: 구현한다** — 모듈 머리의 규칙 글에도 두 규칙을 더한다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_doc.py plugins/spec-distill/tests/test_lookout_collect.py`
Expected: PASS(앞서 있던 시험도 모두).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_doc.py plugins/spec-distill/tests/test_lookout_doc.py plugins/spec-distill/tests/test_lookout_collect.py
git commit -m "fix(spec-distill): Lookout 문서 보기가 .git 안과 너무 큰 문서를 열지 않는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 3: 수집기 — 문서를 읽은 자리 · 이슈의 답을 다 받았는지 · 출력 꼴 번호

**AC:** AC24 의 「어느 판을 읽었는지」 가 수집기가 본 사본과 같게 한다 · 설계 `### Deferred to plan` 의 참고 지적(be6276ae) — 사용자 결정 B42 · B55.

**Files:**
- Modify: `plugins/spec-distill/scripts/lookout_epics.py` · `plugins/spec-distill/scripts/lookout_github.py` · `plugins/spec-distill/scripts/lookout_collect.py` · `plugins/spec-distill/herdr/lookout/store.js`
- Test: `plugins/spec-distill/tests/test_lookout_epics.py` · `plugins/spec-distill/tests/test_lookout_github.py` · `plugins/spec-distill/tests/test_lookout_collect.py` · `plugins/spec-distill/tests/lookout_store.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/fixtures/lookout/seed.json`

**Interfaces:**
- Produces: `lookout_epics.docs_at(block: dict, atlas: dict) -> { "branch": <브랜치 이름>, "commit": <커밋> }` 와, 그 값을 실은 `epics[].docs_at` — `_epic` 이 스펙 · 계획을 실제로 읽은 자리 하나다(`tree = b["tip"] or atlas["default_commit"]`).
  - 블록에 끝 커밋(`b["tip"]`)이 있으면: `branch_states` 를 받은 차례로 보아 머지되지 않았고(`merged` 가 비었다) 끝 커밋이 있는 첫 항목의 브랜치 이름과, `b["tip"]`. 상태 계산(`roadmap_status.py`)이 `b["tip"]` 을 고르는 그 항목이다 — 끝 커밋이 같은 브랜치가 여럿이어도 차례로 가른다.
  - 끝 커밋이 없으면(브랜치가 모두 머지됐다 · 결정 기록의 머지 기록으로 끝났다 · 브랜치가 아직 없다): 레포의 기본 브랜치 이름(`atlas["default_branch"]`)과 `atlas["default_commit"]`. 기본 브랜치를 모르면 두 값이 null 이다.
- Produces: `lookout_collect.SCHEMA = 3` · `store.js` 의 `KNOWN_SCHEMA = 3`.
- Produces: `lookout_github.read(…)` 의 결과에 `issues_answered: [번호]` — GitHub 이 답한 이슈 번호. 이슈 · PR · 「없는 번호」 라는 답이 모두 든다. 끊겨서 묻지 못한 번호는 들지 않는다. 여러 질의의 것을 이어 붙인다.
- Produces: `roadmaps[].issues_read: bool` — `gh` 를 받았고, 로드맵 문서를 읽었고, 그 문서의 이슈 번호가 모두 `issues_answered` 에 있을 때만 참. 번호가 하나도 없으면 참이다. `issues_answered` 가 없는 `gh` 는 빈 것으로 본다.
- Produces: `store.js` 의 `accept` 가 로드맵의 이슈를 이렇게 정한다. 지금의 `lost` 로 이슈를 가르던 자리를 이 규칙이 대신한다(레포의 `github` 칸은 그대로 `lost` 를 쓴다).
  1. `issues_read` 가 참이면 이번 값.
  2. 아니고 앞 로드맵이 있으며 그 로드맵에 `issues_unread` 가 없으면 앞 목록 그대로.
  3. 그 밖에는 앞 목록과 이번 목록을 번호로 합쳐(같은 번호는 이번 것) 번호 차례로 두고 `issues_unread: true` 를 붙인다.
- Produces: `store.js` 의 `acceptRepo` 가 앞 값을 잇는 칸(`name` · `top` · `github_url`)에 `default_branch` · `default_commit` 을 더한다 — null 로 오면 앞에서 받은 값을 쓴다. 문서를 청할 자리(Task 5)가 한 번의 실패로 사라지지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`test_lookout_epics.py` 의 `Epics` 에 더한다.

```python
def test_docs_at_is_where_the_spec_and_plans_were_read(self):
    e = self.epic()
    self.assertEqual(e["docs_at"], {"branch": "feature/b1", "commit": self.b1_tip})
    got = ld.read_doc(str(self.w), e["docs_at"]["branch"], e["spec"]["path"], e["docs_at"]["commit"], cp.Deadline(30))
    self.assertIs(got["ok"], True, got)                      # 그 자리에 청하면 스펙이 열린다(AC24)
    self.assertEqual(got["source"], {"kind": "commit", "commit": self.b1_tip})
```

```python
def test_docs_at_of_a_merged_epic_is_the_default_branch(self):
    self.merge_b1()
    atlas = self.atlas()
    e = self.entry(atlas=atlas)[0]["epics"][0]
    self.assertEqual(e["stage"], "머지됨")                    # 전제 — 브랜치는 있고 모두 머지됐다
    self.assertEqual(e["docs_at"], {"branch": atlas["default_branch"], "commit": atlas["default_commit"]})
    got = ld.read_doc(str(self.w), e["docs_at"]["branch"], e["spec"]["path"], e["docs_at"]["commit"], cp.Deadline(30))
    self.assertIs(got["ok"], True, got)                      # 머지된 에픽의 스펙도 그 자리에서 열린다

def test_docs_at_rule(self):                                 # 상태 계산이 끝 커밋을 고르는 항목과 같은 항목
    atlas = {"default_branch": "trunk", "default_commit": "d" * 40}
    tip = "a" * 40
    states = [{"branch": "feature/x-1", "tip": tip, "merged": "머지 메시지 1234abcd"},
              {"branch": "feature/x-2", "tip": tip, "merged": None},     # 끝 커밋이 같은 브랜치 둘 — 머지되지 않은 첫 것
              {"branch": "feature/x-3", "tip": tip, "merged": None}]
    self.assertEqual(le.docs_at({"tip": tip, "branch_states": states}, atlas), {"branch": "feature/x-2", "commit": tip})
    self.assertEqual(le.docs_at({"tip": "b" * 40, "branch_states": [{"branch": "feature/y", "tip": None, "merged": None},
                                                                    {"branch": "feature/z", "tip": "c" * 40, "merged": None}]}, atlas),
                     {"branch": "feature/z", "commit": "b" * 40})        # 커밋은 블록의 끝 커밋이다(team 형식은 끝을 다시 고른다)
    default = {"branch": "trunk", "commit": "d" * 40}
    self.assertEqual(le.docs_at({"tip": None, "branch_states": states}, atlas), default)       # 머지 기록으로 끝난 에픽
    self.assertEqual(le.docs_at({"tip": None, "branch_states": []}, atlas), default)           # 브랜치가 아직 없다
    self.assertEqual(le.docs_at({}, {"default_branch": None, "default_commit": None}), {"branch": None, "commit": None})
```

파일 머리에 `import lookout_doc as ld` 를 더한다. 같은 묶음에 이슈의 답을 보는 시험을 더한다.

```python
def test_issues_read_only_when_every_number_was_answered(self):     # 결정 B55 — BETA 의 문서는 #41 · #337 을 가리킨다
    issue = {"number": 41, "title": "t", "state": "OPEN", "url": "https://github.com/o/r/issues/41"}
    def got(answered, rel=rm(BETA)):
        gh = {"by_number": {}, "by_branch": {}, "issues": {41: issue} if 41 in answered else {}, "issues_answered": answered}
        item = self.entry(rel, gh=gh)[0]
        return item["issues_read"], [i["number"] for i in item["issues"]]
    self.assertEqual(got([41, 337]), (True, [41]))                   # 337 은 PR 이거나 없는 번호 — 답은 받았다
    self.assertEqual(got([41]), (False, [41]))                       # 337 을 묻기 전에 끊겼다
    self.assertEqual(got([]), (False, []))
    self.assertEqual(got([], rm(ALPHA)), (True, []))                 # 가리키는 번호가 없다
    self.assertIs(self.entry()[0]["issues_read"], False)             # GitHub 을 묻지 않았다
```

`test_lookout_github.py` — `test_missing_issue_is_absent` 가 있는 묶음에 더한다.

```python
def test_issues_answered_counts_every_answer(self):                 # 결정 B55
    issue = {"__typename": "Issue", "number": 4, "title": "이슈", "state": "OPEN", "url": "https://github.com/o/r/issues/4"}
    body = response(i0=issue, i1={"__typename": "PullRequest"}, i2=None)
    body["errors"] = [self.not_found("i2", 998)]
    self.answer(body, rc=1)
    self.assertEqual(sorted(self.read(issues=[4, 9, 998])["issues_answered"]), [4, 9, 998])
```

같은 파일의, 뒤 질의가 멈춰 `cut` 이 0 보다 큰 것을 보는 시험에는 이슈 번호를 첫 질의와 멈춘 질의에 하나씩 두고 `issues_answered` 에 첫 질의의 번호만 드는지 보는 단언을 더한다.

`lookout_store.test.mjs` — 도우미 `doc` 에 `issues_read`(기본값은 `github_state` 가 `"ok"` 인가, 두 로드맵 모두) · `default_branch` · `default_commit` 을 덮어쓰는 칸을 더한다. 「a failed github read keeps …」 시험은 다 읽은 수집을 손으로 만들며 `prs_read = true` 를 넣는다 — 같은 자리에서 그 로드맵의 `issues_read` 도 true 로 한다.

```js
const road = (state) => [state.doc.repos[0].roadmaps[0].issues.map((i) => i.number), state.doc.repos[0].roadmaps[0].issues_unread === true];

test("a cut read keeps the issue list received before", () => {                              // 결정 B55
  const first = accept(null, doc({ issues: [{ number: 5 }, { number: 6 }] }), { github: true, at: 1 });
  const cut = accept(first, doc({ issues: [{ number: 5 }], issues_read: false }), { github: true, at: 2 });
  assert.deepEqual(road(cut), [[5, 6], false]);
  assert.deepEqual(road(accept(cut, doc({ issues: [{ number: 5 }] }), { github: true, at: 3 })), [[5], false]);   // 다 받았으면 이번 값
});

test("issues never fully received stay marked until a full answer", () => {                  // 결정 B55 — 모르는 것이다
  const first = accept(null, doc({ issues: [{ number: 6 }], issues_read: false }), { github: true, at: 1 });
  assert.deepEqual(road(first), [[6], true]);
  const more = accept(first, doc({ issues: [{ number: 5 }], issues_read: false }), { github: true, at: 2 });
  assert.deepEqual(road(more), [[5, 6], true]);
  const silent = accept(more, doc({ issues: [], github: null, github_state: "skipped" }), { github: false, at: 3 });
  assert.deepEqual(road(silent), [[5, 6], true]);
  assert.deepEqual(road(accept(silent, doc({ issues: [] }), { github: true, at: 4 })), [[], false]);
  assert.deepEqual(road(accept(null, doc({ issues: [], issues_read: undefined }), { github: true, at: 1 })), [[], true]);   // 옛 수집기 — 칸이 없다
});

test("the default branch and commit stay when a collection does not name them", () => {      // 문서를 청할 자리를 잃지 않는다
  const first = accept(null, doc({}), { github: true, at: 1 });
  const repo = accept(first, doc({ default_branch: null, default_commit: null }), { github: true, at: 2 }).doc.repos[0];
  assert.deepEqual([repo.default_branch, repo.default_commit], ["main", "c0ffee"]);
  const moved = accept(first, doc({ default_commit: "beef" }), { github: true, at: 2 }).doc.repos[0];
  assert.equal(moved.default_commit, "beef");
});
```

- 출력 꼴 번호를 글자로 적은 자리를 찾아 고친다: `git grep -nE '"schema"\]?[:,] ?2|schema: 2|schema=[0-9]|KNOWN_SCHEMA' -- plugins/spec-distill/tests`. 지금 값을 뜻하는 2 는 3 으로, 「더 큼」 을 뜻하는 `only(FIXTURE, schema=3)` 은 4 로 고친다. 「더 작음」 의 `schema=1` 은 그대로 두고, `KNOWN_SCHEMA + 1` 처럼 셈으로 적은 자리도 그대로 둔다.
- `only` 가 옛 꼴을 만드는 자리(`doc["schema"] < 2` 면 `prs_read` 를 뺀다)에 하나를 더한다: `doc["schema"] < 3` 이면 `docs_at` 과 `issues_read` 를 뺀다. `only(…, github="failed")` 는 로드맵의 `issues` 를 비우고 `issues_read` 를 false 로 한다. `only(FIXTURE, schema=2)` 를 「바로 앞 꼴」 로 홈 · 보드 점검에 더한다.
- `fixtures/lookout/seed.json` 의 `schema` 를 3 으로 고치고 로드맵마다 `issues_read`(GitHub 을 읽지 못한 `lab` 의 레포만 false)를, 에픽마다 `docs_at` 을 넣는다 — 위 규칙대로: 머지되지 않은 브랜치가 있는 에픽은 그 가운데 첫 브랜치와 그 끝 커밋, 머지된 에픽(`E1` · `E8`)과 브랜치가 없는 에픽은 기본 브랜치와 `default_commit`.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_epics.py -k docs_at -k issues_read` 와 `node --test plugins/spec-distill/tests/lookout_store.test.mjs`
Expected: FAIL — `KeyError: 'docs_at'` · `KeyError: 'issues_read'`, store 는 새 시험 셋이 FAIL.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_epics.py plugins/spec-distill/tests/test_lookout_github.py plugins/spec-distill/tests/test_lookout_collect.py plugins/spec-distill/tests/test_lookout_mod_check.py` 와 `node --test plugins/spec-distill/tests/lookout_*.test.mjs`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts plugins/spec-distill/herdr/lookout/store.js plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 수집기가 문서를 읽은 자리와 이슈의 답을 다 받았는지를 낸다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 3-1: 화면에 닿는 사유를 평소 쓰는 말로

**AC:** 설계 `## 미룸` 의 「화면에 남은 어색한 것 넷」 ① — 사용자 결정 B57 · B58.

**Files:**
- Modify: `plugins/spec-distill/scripts/lookout_collect.py` · `lookout_epics.py` · `lookout_github.py` · `lookout_sessions.py` · `lookout_doc.py` · `gh_repo.py`, `plugins/spec-distill/herdr/lookout/boot.py`
- Test: `plugins/spec-distill/tests/test_lookout_collect.py` · `test_lookout_epics.py` · `test_lookout_github.py` · `test_lookout_sessions.py` · `test_lookout_doc.py` · `test_lookout_boot.py` · `test_gh_repo.py`

**Interfaces:**
- 사유가 화면에 닿는 길은 넷이다: `problems[].reason`(GitHub 것은 홈의 GitHub 칸, 나머지는 옆줄) · 문서 명령의 `reason`(문서 보기) · 시작 글의 표준 오류(수집기를 찾지 못한 머신) · `epics[].reason`(에픽 단계의 근거 — 결정 B58 로 그대로 둔다).
- 글은 만드는 자리에서 고친다. 화면은 받은 글을 그대로 보인다 — 화면이 글을 읽어 바꾸면 수집기의 글이 바뀔 때 조용히 어긋난다.
- Produces: `lookout_collect._why(exc) -> str` — `cp.TimedOut` 이면 「시간이 모자랐습니다」, `gh_repo.GhStop` 이면 `exc.plain`, 그 밖은 지금처럼 `<예외 이름>: <글>`. 아래 표의 `<예외>` 가 이것이다.
- Produces: `gh_repo.GhStop(message, plain=None)` 의 `plain` — 화면에 보일 글. 주지 않으면 `str(exc)` 와 같다. `str(exc)` 는 한 글자도 바꾸지 않는다: `gh_repo.py` 를 쓰는 다른 명령의 출력은 그대로다. `stop_for` 의 돌려주는 값도 그대로 두고, 같은 갈래를 읽는 `plain_for(rc, stderr, host) -> str` 을 곁에 둔다. `lookout_github.read` 의 `cut_reason` 은 `exc.plain` 이다.
- 다른 명령과 함께 쓰는 글(`roadmap_status.py` · `roadmap_model.py` · `conductor_state.py` · `control_plane.py` · `session_record.py`)은 고치지 않는다(결정 B58). 수집기가 그 글 대신 쉬운 한 줄을 싣는다.

**함께 쓰는 글 → 화면에 실을 한 줄**(결정 B58). 「볼 곳」 은 「 자세한 내용은 /spec-distill:roadmap-status 에서 볼 수 있습니다」 다. `roadmap-status` 가 그 원문을 보이는 것만 붙인다.

| 지금 싣는 것 | 바꿀 글 |
|---|---|
| 보고서의 `format_errors`(로드맵 형식 오류 여럿을 이어 붙인 글) | 로드맵 문서에 형식이 맞지 않는 곳이 `<n>`곳 있습니다. + 볼 곳 |
| 보고서의 `unknown_reasons` | 로드맵의 진행 상태를 다 계산하지 못했습니다. + 볼 곳 |
| 둘 다 비었는데 검사 불가로 끝남 | 로드맵의 진행 상태를 계산하지 못했습니다 |
| `machine_error` | 리더가 남긴 진행 기록을 읽지 못했습니다. + 볼 곳 |
| `select_error` | 로드맵 목록을 읽지 못했습니다. + 볼 곳 |
| `no_default` | 이 레포의 기본 브랜치를 알 수 없어 로드맵을 읽지 못했습니다 |
| 지휘 표지를 읽지 못함(`MachineError` · `OSError`) | 지휘하는 세션의 기록을 읽지 못했습니다 |
| 스펙의 승인 줄이 깨짐(`FormatError`) | `<경로>` 의 승인 기록을 읽지 못했습니다 |
| 세션 기록 — `session_record.Missing` · 그 밖의 `Unreadable` | 세션 기록 파일을 찾지 못했습니다 · 세션 기록을 읽지 못했습니다 |

두 목록이 모두 있으면 두 줄을 싣는다(지금은 `unknown_reasons` 만 싣는다).

**Lookout 만 쓰는 글.** `<…>` 는 지금 싣는 값 그대로다.

| 자리 | 지금 글 | 바꿀 글 |
|---|---|---|
| `lookout_collect.py` 레포 확인 | git rev-parse 가 `<n>`초 안에 끝나지 않아 git 레포인지 확인하지 못했다 | git 이 `<n>`초 안에 답하지 않아 git 레포인지 확인하지 못했습니다 |
| 〃 | git 을 실행하지 못해 git 레포인지 확인하지 못했다(`<예외>`) | git 을 실행하지 못해 git 레포인지 확인하지 못했습니다(`<예외>`) |
| 〃 | git rev-parse 가 `<n>` 로 끝나 git 레포인지 확인하지 못했다 — `<첫 줄>` | git 레포인지 확인하지 못했습니다(git 종료 코드 `<n>` — `<첫 줄>`) |
| 〃 시간 | 수집 전체의 시간(`<n>`초)이 다 되어 이 레포를 · 세션 기록을 읽지 못했다 | 시간(`<n>`초)이 모자라 이 레포를 · 세션 기록을 읽지 못했습니다 |
| 〃 세션 | worktree 목록을 읽지 못해 이 레포의 세션을 싣지 못했다 — `<예외>` | 작업 폴더 목록을 읽지 못해 이 레포의 세션을 알 수 없습니다(`<예외>`) |
| 〃 | 세션 기록을 읽다가 멈췄다 — · 세션을 싣다가 멈췄다 — `<예외>` | 세션 기록을 · 세션을 읽다가 멈췄습니다(`<예외>`) |
| 〃 로드맵 | 로드맵 지도를 읽지 못했다 — `<예외>` | 이 레포의 로드맵을 읽지 못했습니다(`<예외>`) |
| 〃 | `<폴더>` 에서 작업 폴더의 맨 위를 찾지 못해 로드맵을 읽지 못했다 | `<폴더>` 에서 작업 폴더를 찾지 못해 로드맵을 읽지 못했습니다 |
| 〃 | 로드맵을 · 레포를 읽다가 멈췄다 — `<예외>` | 로드맵을 · 레포를 읽다가 멈췄습니다(`<예외>`) |
| 〃 GitHub | GitHub 을 읽지 못했다 — `<예외>` | `<예외>`(화면이 앞에 「GitHub 을 읽지 못했습니다 — 」 를 붙인다) |
| 〃 | GitHub 이 찾지 못한 PR · 이슈 번호: `<번호들>` | GitHub 에 없는 PR · 이슈 번호가 있습니다: `<번호들>` |
| 〃 | GitHub 에서 일부를 읽지 못했다 — `<까닭>`. 읽지 못한 브랜치 · PR 번호 · 이슈: `<n>`개 | `<까닭>`. 읽지 못한 브랜치 · PR · 이슈가 `<n>`개 있습니다(화면이 앞에 「GitHub 에서 일부를 읽지 못했습니다 — 」 를 붙인다) |
| 〃 | PR 이 많아 일부만 읽은 브랜치: `<이름들>` | PR 이 많아 일부만 읽은 브랜치가 있습니다: `<이름들>` |
| 〃 문서 | 시간 초과(`<자리>`, `<n>`초) · 문서를 읽지 못했다 — `<예외>` | `<n>`초 안에 읽지 못했습니다 · 읽는 중에 오류가 났습니다(`<예외>`) |
| `lookout_epics.py` | git log 이 `<n>` 로 끝났다 | git log 종료 코드 `<n>` |
| 〃 | `<경로>` 처음 커밋된 때 — `<까닭>` · `<경로>` 승인된 때 — `<까닭>` | `<경로>` 를 처음 커밋한 때를 · 승인한 때를 읽지 못했습니다(`<까닭>`) |
| 〃 | 스펙을 · 계획을 · 묶음을 읽지 못했다: `<경로>` | 스펙을 · 계획을 · 에픽 묶음을 읽지 못했습니다: `<경로>` |
| 〃 | 끝난 에픽의 계획을 찾지 못했다 — 기본 브랜치 커밋 · 계획 자리(plans_dir) 를 모른다 | 끝난 에픽의 계획을 찾지 못했습니다 — 기본 브랜치를 · 계획 폴더(plans_dir)를 알 수 없습니다 |
| 〃 | 끝난 에픽의 계획 찾기 — `<git 글>` | 끝난 에픽의 계획을 다 찾지 못했습니다(`<git 글>`) |
| 〃 | 로드맵 문서를 기본 브랜치 커밋에서 읽지 못했다 | 로드맵 문서를 기본 브랜치에서 읽지 못했습니다 |
| `lookout_github.py` | GitHub 이 레포를 돌려주지 않았다 — origin 이 가리키는 레포에 접근할 수 있는지 확인한다 | GitHub 에서 이 레포를 찾지 못했습니다. 접근 권한을 확인하세요 |
| 〃 | GitHub GraphQL 응답의 꼴이 예상과 다르다(`<예외>`) | GitHub 의 답을 읽을 수 없습니다(`<예외>`) |
| 〃 | GitHub 을 읽는 시간을 다 썼다 | 시간이 모자랐습니다 |
| `lookout_sessions.py` | claude 명령을 찾지 못했다 | claude 명령을 찾지 못했습니다 |
| 〃 | claude agents --json 이 `<n>`초 안에 끝나지 않았다 · 을 부르지 못했다: `<예외 이름>` · 이 종료 코드 `<n>` 로 끝났다 | 세션 목록을 받지 못했습니다(claude agents — `<n>`초 안에 답하지 않음 · `<예외 이름>` · 종료 코드 `<n>`) |
| 〃 | claude agents --json 의 출력이 JSON 이 아니다 · JSON 배열이 아니다 | 세션 목록을 읽을 수 없습니다(claude agents 의 출력) |
| 〃 | 응답의 토큰 사용량을 읽지 못했다 · 열린 질문 창 호출의 입력을 읽지 못했다 | 세션의 토큰 사용량을 읽지 못했습니다 · 세션이 띄운 질문을 읽지 못했습니다 |
| `lookout_doc.py` | 문서 경로가 비었다 · 에 NUL 이나 줄바꿈이 들어 있다 | 문서 경로가 비어 있습니다 · 에 쓸 수 없는 글자(줄바꿈 등)가 있습니다 |
| 〃 | 문서 경로가 절대경로다: · 에 상위 폴더(..) 조각이 있다: `<경로>` | 절대 경로는 열지 않습니다: · 상위 폴더(..)로 나가는 경로는 열지 않습니다: `<경로>` |
| 〃 | 문서 경로가 worktree 밖으로 풀린다: `<경로>` → `<실제>` | 작업 폴더 밖을 가리키는 경로입니다: `<경로>` → `<실제>` |
| 〃 | worktree 에 그 경로의 일반 파일이 없다: `<경로>` · worktree 의 문서를 읽지 못했다: `<경로>` (`<까닭>`) | 작업 폴더에 그 파일이 없습니다: `<경로>` · 파일을 읽지 못했습니다: `<경로>` (`<까닭>`) |
| 〃 | worktree 목록을 읽지 못했다(git worktree list 가 `<n>` 로 끝났다) | 작업 폴더 목록을 읽지 못했습니다(git 종료 코드 `<n>`) |
| 〃 | 문서 본문이 UTF-8 이 아니다: `<자리>` | UTF-8 로 쓴 문서가 아닙니다: `<자리>` |
| 〃 | 그 브랜치의 worktree 가 없고 읽을 커밋을 받지 못했다 · 커밋이 16진수 40자나 64자가 아니다: `<값>` | 그 브랜치의 작업 폴더도 읽을 커밋도 없습니다 · 커밋 번호가 올바르지 않습니다: `<값>` |
| 〃 | 그 레포에 커밋 `<커밋>` 가 없다 · 커밋 `<커밋>` 에 그 경로가 없다: `<경로>` | 이 레포에 커밋 `<커밋>` 이 없습니다 · 커밋 `<커밋>` 에 그 파일이 없습니다: `<경로>` |
| 〃 | 커밋 `<커밋>` 의 그 경로는 일반 파일이 아니다 · 의 항목을 · 의 문서를 읽지 못했다(git … `<n>` 로 끝났다) | 커밋 `<커밋>` 의 그 경로는 일반 파일이 아닙니다 · 에서 파일을 읽지 못했습니다(git 종료 코드 `<n>`) |
| `gh_repo.py` 의 `plain`(`str` 은 그대로) | origin URL 을 뽑지 못했다 · SSH 호스트를 풀지 못했다 | 이 레포의 origin 주소에서 GitHub 레포를 알 수 없습니다 |
| 〃 | gh 가 없다 · gh 를 실행하지 못했다 | gh 명령이 설치돼 있지 않습니다 · gh 를 실행하지 못했습니다 |
| 〃 | gh 인증이 안 됐다 | GitHub 에 로그인돼 있지 않습니다. 터미널에서 gh auth login --hostname `<호스트>` 를 실행하세요 |
| 〃 | gh 가 origin 을 다루지 못한다 | GitHub 에서 이 레포를 찾지 못했습니다. 접근 권한을 확인하세요 |
| 〃 | gh 가 `<n>`초 안에 끝나지 않았다 | GitHub 이 `<n>`초 안에 답하지 않았습니다. 네트워크를 확인하세요 |
| 〃 | gh 실패(rc `<n>`): `<첫 줄>` | gh 명령이 실패했습니다(종료 코드 `<n>`): `<첫 줄>` |
| 〃 | gh 출력이 JSON 이 아니다 · GraphQL 응답에 data 가 없다 | GitHub 의 답을 읽을 수 없습니다 |
| `boot.py` | Lookout 수집기를 찾지 못했다 — `<까닭>` | Lookout 수집기를 찾지 못했습니다 — `<까닭>` |
| 〃 까닭 | 설치 기록이 없다: · 을 읽지 못했다: · 에 plugins 표가 없다: `<경로>` | 설치 기록이 없습니다: · 을 읽지 못했습니다: · 에 플러그인 목록이 없습니다: `<경로>` |
| 〃 까닭 | 설치 기록에 `<수집기>` 가 있는 spec-distill 이 없다: `<경로>` | Lookout 수집기가 든 spec-distill 이 설치돼 있지 않습니다: `<경로>` |

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

글을 글자로 물지 않는다. 함께 쓰는 원문이 화면으로 새지 않는지와, 다른 명령의 글이 그대로인지를 본다. `test_lookout_epics.py`:

```python
def test_shared_reasons_do_not_reach_the_screen(self):              # 결정 B58
    raw = {"format_errors": ["원문-형식-하나", "원문-형식-둘"], "unknown_reasons": ["원문-계산"], "machine_error": "원문-기록", "exit": 3}
    def reasons(**over):
        atlas = self.atlas()
        self.report(atlas).update(raw, **over)
        return [why for part, ref, why in self.entry(atlas=atlas)[1] if (part, ref) == ("roadmap", rm(BETA))]
    got = reasons()
    self.assertEqual(len(got), 3)                                    # 형식 · 계산 · 기록이 저마다 한 줄
    self.assertNotIn("원문", " ".join(got))
    self.assertEqual([("2곳" in why) for why in got].count(True), 1)  # 형식 오류의 수는 남는다
    self.assertTrue(all("/spec-distill:roadmap-status" in why for why in got))   # 볼 곳
    none = reasons(format_errors=[], unknown_reasons=[], machine_error=None)
    self.assertEqual(len(none), 1)                                   # 까닭 없이 검사 불가 — 볼 곳을 약속하지 않는다
    self.assertNotIn("roadmap-status", none[0])
```

`test_gh_repo.py`:

```python
def test_plain_is_added_and_the_message_stays(self):                 # 결정 B58 — 다른 명령의 출력은 그대로다
    self.assertEqual((str(gh_repo.GhStop("가")), gh_repo.GhStop("가").plain), ("가", "가"))
    both = gh_repo.GhStop("가", plain="나")
    self.assertEqual((str(both), both.plain), ("가", "나"))
```

`test_lookout_collect.py` 에는 `lookout_github.read` 를 `GhStop("원문", plain="쉬운 글")` 을 던지게 바꿔 GitHub 사유가 「쉬운 글」 인지 보는 시험을 더한다.

지금 글을 글자로 물던 자리(`git grep -n '못했다\|멈췄다' -- plugins/spec-distill/tests/test_lookout_*.py` 로 찾는다)는 `part` · `ref` 와 그 글에 든 값(경로 · 예외 이름)을 보게 고친다. `git 을 실행하지 못했다` 를 보는 두 시험은 `roadmap_status` 와 같은 예외 글인지 보는 것이라 그대로 두고, 그 글이 든 사유의 앞머리 비교만 `assertIn` 으로 바꾼다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_epics.py -k shared_reasons` 와 `python3 -m unittest plugins/spec-distill/tests/test_gh_repo.py -k plain`
Expected: 둘 다 FAIL.

- [ ] **Step 3: 구현한다** — 두 표대로.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_*.py plugins/spec-distill/tests/test_gh_repo.py` 와 `bash plugins/spec-distill/tests/test_gh_repo.sh`. `gh_repo.py` 를 쓰는 다른 테스트는 `git grep -l gh_repo -- plugins/*/tests shared/tests` 로 찾아 함께 돌린다.
Expected: PASS. 그다음 `git diff --stat -- plugins/spec-distill/scripts` 에 함께 쓰는 글의 다섯 파일(`roadmap_status.py` · `roadmap_model.py` · `conductor_state.py` · `control_plane.py` · `session_record.py`)이 없는지 본다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts plugins/spec-distill/herdr/lookout/boot.py plugins/spec-distill/tests
git commit -m "fix(spec-distill): Lookout 에 보이는 사유를 평소 쓰는 말로 바꾼다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 3-2: 어색한 표시 셋 — 마크다운 기호 · Dock 배지 · 「불러오는 중」

**AC:** 설계 `## 미룸` 의 「화면에 남은 어색한 것 넷」 ② – ④ — 사용자 결정 B57.

**Files:**
- Modify: `plugins/spec-distill/herdr/lookout/sessions.js` · `view_sessions.js` · `main.js`
- Test: `plugins/spec-distill/tests/lookout_sessions.test.mjs` · `lookout_views.test.mjs` · `lookout_main.test.mjs`

**Interfaces:**
- Produces: `sessions.js` 의 `plainLine(text: string) -> string` — 한 줄에서 마크다운 기호를 뗀다: 줄 머리의 제목(`# ` – `###### `) · 인용(`> `) · 목록(`- ` · `* ` · `+ `), 짝이 맞는 굵게(`**글**`) · 코드(`` `글` ``), 링크와 그림(`[글](주소)` → 글). 수집기가 200자에서 잘라 짝을 잃은 기호는 글에 붙은 여는 쪽만 뗀다. 코드 안의 글은 건드리지 않는다. 다 떼어 빈 글이 되면 받은 글 그대로다. `view_sessions.js` 의 `nameCell` 이 `last_line` 을 그릴 때 쓴다 — 마지막 답을 그리는 자리는 여기 하나다.
- `main.js` — Dock 배지: herdr 의 `setBadge(null)` 이 배지를 지우고, 화면이 닫힐 때(탭 · 덮개 · 떠 있는 블록, 앱 끝내기) `close(cx)` 가 한 번 불린다(`herdr.d.ts` 의 `setBadge` · herdr `AGENTS.md` 의 `close`).
  - 모듈의 값 하나가 열린 사본들과 이 mod 가 마지막으로 단 글을 기억한다. `init` 이 `checking()` 을 지난 뒤 자기를 넣고, `close` 가 자기를 뺀다.
  - 마지막 사본이 닫히고 단 글이 null 이 아니면 `setBadge(null)`. 다른 사본이 남았거나, 이미 닫힌 사본의 `close` 가 다시 불리면 아무것도 하지 않는다.
- `view_sessions.js` 의 `pending(view, s)` — `view.folders.has(s.machine) && !view.states.has(s.machine)`. 폴더가 있는 터미널이 하나도 없는 머신은 수집하지 않으므로 기다릴 것이 없다. 그때는 이미 있는 글 「확인할 수 없음」 · 「레포를 알 수 없는 세션」 이 보인다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`lookout_sessions.test.mjs`:

```js
test("plainLine drops markdown marks and leaves ordinary text alone", () => {                // 결정 B57 ②
  for (const [got, want] of [["**끝났습니다.** 시험 12개 통과", "끝났습니다. 시험 12개 통과"], ["## 결과", "결과"], ["> 인용한 줄", "인용한 줄"],
    ["- 첫째 항목", "첫째 항목"], ["`npm test` 통과", "npm test 통과"], ["[PR 7](https://github.com/o/r/pull/7) 을 열었습니다", "PR 7 을 열었습니다"],
    ["- **`main.js`** 를 고쳤습니다", "main.js 를 고쳤습니다"], ["`**` 는 굵게 표시다", "** 는 굵게 표시다"],
    ["**잘린 긴 글…", "잘린 긴 글…"], ["고친 파일은 `src/ma…", "고친 파일은 src/ma…"]]) assert.equal(plainLine(got), want, got);
  for (const same of ["snake_case 와 __init__", "3 * 4 * 5", "2 ** 3", "#7 을 닫았습니다", "1. 첫째", "a > b", "-rf 는 쓰지 않습니다", "배열 a[0](첫째)", "**", ""]) {
    assert.equal(plainLine(same), same, same);
  }
});
```

`배열 a[0](첫째)` 가 그대로인 것은 링크의 주소가 `http://` · `https://` · `/` · `.` · `#` 으로 시작할 때만 링크로 읽기 때문이다.

`lookout_views.test.mjs`:

```js
test("sessions: a machine with no folders is not shown as loading", () => {                  // 결정 B57 ④
  const texts = (folders) => {
    const { view } = viewOf({ ...FIXTURE, docs: {}, missing: [] });
    if (folders) view.folders = folders;
    return textsOf([...walk(sessionsView(THEME, view))][0]);
  };
  assert.ok(texts(null).some((x) => x.includes(W.loading)));                                  // 대조 — 폴더가 있으면 첫 수집을 기다린다
  const got = texts(new Map());
  assert.deepEqual([got.some((x) => x.includes(W.loading)), got.some((x) => x.includes(W.noRepoGroup)), got.some((x) => x.includes(W.cannotTell))], [false, true, true]);
});
```

`lookout_main.test.mjs` — 연 사본을 모아 두고 `afterEach` 에서 모두 `close(cx)` 한다(모듈의 값이 시험 사이에 남지 않게). `open()` 과, `new Lookout()` 을 직접 부르는 시험(`grep -n 'new Lookout'` 으로 찾는다)이 모두 그 목록에 넣는다 — 하나라도 빠지면 아래 시험이 「마지막 사본」 을 만들지 못한다.

```js
test("the Dock badge goes away when the last Lookout closes", async () => {                  // 결정 B57 ③
  const badges = () => host.did.splice(0).filter(([what]) => what === "badge").map(([, text]) => text);
  host.agents = () => [{ address: "t1", status: "blocked", since: 1 }];
  const tab = await open();
  await finish(BOTH);
  const over = await open();
  await finish(BOTH);
  tab.render(cx);
  over.render(cx);
  assert.equal(badges().at(-1), "1");
  await over.close(cx);
  assert.deepEqual(badges(), []);                               // 탭이 남아 있다
  await tab.close(cx);
  assert.deepEqual(badges(), [null]);
  await tab.close(cx);
  assert.deepEqual(badges(), []);
});

test("closing Lookout without a badge leaves the Dock alone", async () => {                  // 다른 mod 의 배지를 지우지 않는다
  const copy = await open();
  await finish(BOTH);
  host.did.splice(0);
  await copy.close(cx);
  assert.deepEqual(host.did, []);
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_sessions.test.mjs plugins/spec-distill/tests/lookout_views.test.mjs plugins/spec-distill/tests/lookout_main.test.mjs`
Expected: FAIL — `plainLine` 이 없고, 폴더가 없어도 「불러오는 중」 이 보이며, 마지막 사본이 닫혀도 배지가 남는다. 「without a badge」 는 구현 전에도 PASS 다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: Step 2 의 명령과 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "fix(spec-distill): Lookout 의 마크다운 기호 · 남는 Dock 배지 · 끝나지 않는 「불러오는 중」 을 고친다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 4: 화면의 길 — `route.js` · 탭 · 옆줄에서 가기

**AC:** AC10 의 로드맵 · 에픽 화면이 서는 자리 · 계획 2 가 넘긴 「옆줄의 누르기」.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/route.js` · `view_roadmap.js` · `view_epic.js` · `icons/*.svg`(이 과제가 쓰는 것)
- Modify: `plugins/spec-distill/herdr/lookout/main.js` · `frame.js` · `ui.js` · `words.js`
- Modify: `plugins/spec-distill/tests/fixtures/lookout/seed.json`
- Test: `plugins/spec-distill/tests/lookout_route.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/test_lookout_mod_files.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Produces: `route.js`(herdr 를 부르지 않는다)
  - `ROADMAP_TABS = ["overview", "timeline", "board", "docs"]` · `EPIC_TABS = ["overview", "spec", "plan", "sessions"]`.
  - `find(states: Map<머신 | null, MachineState>, at: RoadmapRef | EpicRef | null) -> Found` — 머신 › 레포(`common`) › 로드맵(`key`) › 에픽(`id`) 차례로 찾는다. 못 찾은 것부터 뒤는 null 이다. `at.epic` 이 없으면 `epic` 은 null.
  - `refOf(machine, repo, roadmap, epic?) -> RoadmapRef | EpicRef` · `same(a, b) -> boolean`(칸마다 같은가).
  - `startRoute(start: string, open: object | undefined) -> Route` — 점검 때의 첫 길. `"roadmap"` 이면 `{ view: "roadmap", at, tab: open.tab ?? "overview", doc: open.doc ?? null }`, `"epic"` 이면 같은 꼴의 에픽 길, `"popup"` 이면 전체 보드의 길(`{ view: "board", pick: null }` — 그 위에 팝업을 띄우는 것은 Task 15 다). `open.machine` 이 빈 글이면 null 로 읽는다. 이 세 이름만 받는다 — 그 밖의 이름이나 그 화면에 없는 탭이면 던진다.
  - `sideTarget(roadmap, epicId: string | null, at: RoadmapRef) -> Route | null` — 옆줄 항목이 여는 길. 로드맵 항목(`epicId` 가 null)은 로드맵 개요의 길, 에픽 항목은 에픽 개요의 길이다. team 형식 로드맵(`layout` 이 `team`)의 에픽 항목은 null 이다 — 눌러도 에픽 화면이 열리지 않는다(설계 Non-goals · §8 「열면 목록으로만」).
- Produces: `main.js`
  - `this.route` 가 위 `Route` 가 된다. 계획 2 의 `go(route, cx)` 는 `{ view, pick }` 만 남기므로 고친다: `view` 가 `roadmap` · `epic` 이면 `{ view, at, tab, doc: doc ?? null }` 을 모두 두고, 그 밖은 지금 그대로다.
  - `SCREENS` 는 네 화면 그대로 둔다 — 옆줄의 화면 넷과 `herdr-app do lookout.<화면>` 이 쓴다. `VIEWS` 에만 `roadmap` · `epic` 을 더한다.
  - `render` 끝의 빈 화면(`emptyNote` 가 글을 줄 때)은 `W.screens[view]` 를 제목으로 그린다. 새 두 화면에는 그 글이 없으므로 제목을 그리지 않고 글만 보인다.
  - `view.find(at) -> Found` — `find(this.states, at)`.
  - `view.isOpen(key) -> boolean` · `view.setOpen(key, open, cx)` — 접고 펴는 것의 상태. 처음에는 모두 접혀 있다. 뒤 과제의 방향 묶음과 계획의 접는 줄이 쓴다.
  - `START` 가 `"roadmap"` · `"epic"` · `"popup"` 일 때만 `startRoute(START, SEED.open)` 으로 시작한다. `init` 머리의 검사(`float` 와 `SCREENS` 밖의 이름이면 던진다)가 이 세 이름도 받게 한다. 계획 2 의 이름(`home` · `inbox` · `board` · `sessions` · `float`)과 `SEED.pick` 을 읽는 자리는 손대지 않는다 — 떠 있는 블록의 점검과 고른 항목의 점검이 그대로 선다.
- Produces: `ui.js` 의 `tabs(t, id, names, labels, current, onPick)` — 탭 줄. herdr 의 `Tabs` · `Tab` 부품으로 그린다(설계 「있는 것 검토」). 고른 탭을 간직하지 않는다(길이 간직한다).
- Produces: `view_roadmap.js` · `view_epic.js` 의 `render(t, view)` — 이 과제에서는 머리와 탭 줄, 「찾을 수 없습니다」 까지 만든다. 탭의 속은 뒤 과제가 채운다.
  - 로드맵 머리: 레포 이름 · 머신 표지 › 로드맵 제목. 그 로드맵이 앞 값을 둔 것이면(`stale`) 계획 2 의 「이전 내용을 보여 줍니다」.
  - 에픽 머리: 레포 이름 › 로드맵 제목(누르면 그 로드맵의 개요) › 에픽 번호와 제목 · 단계 낱말 · 머지 수. 머지 수의 글은 `mergeText(mergeCount(epic, cut))` 이고 null 이면 그리지 않는다. `cut` 은 `state.github_notes?.[repo.common]` 에 사유가 하나라도 있는가다 — 이 계획에서 머지 수를 그리는 자리는 모두 이 두 함수와 이 `cut` 을 쓴다(결정 B34 · B48 · B51 – B53).
  - `find` 가 로드맵(에픽 화면은 에픽)을 주지 못하면 「찾을 수 없습니다」 만 그린다. 길은 바꾸지 않는다 — 다음 수집에서 돌아오면 다시 보인다.
- 동작 — 옆줄(`frame.js`): 항목을 누르면 `sideTarget(…)` 이 준 길로 `go` 한다. null 이면 누를 수 없는 글로 그린다. 지금 길이 가리키는 항목을 고른 것으로 보인다(`same`). team 형식 로드맵은 로드맵 항목만 누를 수 있다(Task 13 의 목록).
- 픽스처: `seed.json` 의 첫 레포 첫 로드맵(`2026-11-01-alpha`)에 뒤 과제가 쓸 값을 채운다. 지어낸 값만 쓴다. 지금 있는 것은 의존 `E2` ← `E1` · `E5` ← `E3`, `E1` 의 스펙과 계획 하나, `E7` 의 PR 둘(머지 · 열림), `E8` 의 PR 둘이고 `receives` · `gives` 는 모두 비어 있다. 에픽의 차례 · 제목 · 단계 · `merged` · `total` 과 세션은 바꾸지 않는다(계획 2 의 시험이 본다).
  - 의존을 더한다: `E7` ← `E2` · `E4`, `E8` ← `E7` · `E1`(건너뛰는 선 하나).
  - `E2` 의 `receives` 두 줄(하나는 `E1` 을 적고 하나는 에픽 번호가 없다) · `E1` 의 `gives` 한 줄 · `E7` 의 `receives` 한 줄(`E2` 와 `E4` 를 함께 적는다).
  - `E3`(스펙 없음)에 `intent` · `does` · `does_not` · `bundle`. `E1` 에 둘째 계획. `E1` 의 PR 90 은 연 때가 머지한 때보다 뒤다 — 연 때를 계획을 쓴 때와 머지한 때 사이로 고친다. `E7` 에 닫힌 PR 하나를 더한다. `E8` 의 PR 시각은 모두 null 로 한다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`lookout_route.test.mjs`:

```js
const states = new Map([
  [null, { doc: { repos: [{ common: "/w/.git", roadmaps: [{ key: "alpha", epics: [{ id: "E1" }] }] }] } }],
  ["lab", { doc: { repos: [{ common: "/w/.git", roadmaps: [{ key: "beta", epics: [] }] }] } }],
  ["down", { doc: null }],
]);
const at = (over = {}) => ({ machine: null, common: "/w/.git", roadmap: "alpha", epic: "E1", ...over });
const shape = (f) => [f.state !== null, f.repo?.common ?? null, f.roadmap?.key ?? null, f.epic?.id ?? null];

test("find walks machine › repo › roadmap › epic and stops at the first miss", () => {     // Review Focus 5
  assert.deepEqual(shape(find(states, at())), [true, "/w/.git", "alpha", "E1"]);
  assert.deepEqual(shape(find(states, at({ epic: undefined }))), [true, "/w/.git", "alpha", null]);
  assert.deepEqual(shape(find(states, at({ epic: "E9" }))), [true, "/w/.git", "alpha", null]);
  assert.deepEqual(shape(find(states, at({ roadmap: "gone" }))), [true, "/w/.git", null, null]);
  assert.deepEqual(shape(find(states, at({ common: "/x/.git" }))), [true, null, null, null]);
  assert.deepEqual(shape(find(states, at({ machine: "down" }))), [true, null, null, null]);
  assert.deepEqual(shape(find(states, at({ machine: "none" }))), [false, null, null, null]);
  assert.deepEqual(shape(find(states, null)), [false, null, null, null]);
});

test("the same repo path on another machine is another repo", () => {                      // 설계 §2
  assert.deepEqual(shape(find(states, at({ machine: "lab" }))), [true, "/w/.git", null, null]);
  assert.equal(same(at(), at({ machine: "lab" })), false);
  assert.equal(same(at(), at()), true);
});

test("startRoute reads the seeded place and refuses what it does not know", () => {
  const open = { machine: "", common: "/w/.git", roadmap: "alpha", epic: "E1", tab: "plan", doc: "p.md" };
  assert.deepEqual(startRoute("epic", open), { view: "epic", at: at(), tab: "plan", doc: "p.md" });
  assert.deepEqual(startRoute("popup", open), { view: "board", pick: null });            // 팝업은 전체 보드 위에 뜬다
  assert.deepEqual(startRoute("roadmap", { ...open, tab: undefined, doc: undefined }),
    { view: "roadmap", at: { machine: null, common: "/w/.git", roadmap: "alpha" }, tab: "overview", doc: null });
  assert.throws(() => startRoute("roadmap", { ...open, tab: "plan" }));     // 로드맵 화면에 없는 탭
  for (const other of ["home", "inbox", "board", "sessions", "float", "nowhere"]) assert.throws(() => startRoute(other, open), other);   // 계획 2 의 이름은 받지 않는다
});

test("sideTarget: a team roadmap opens as a list and its epics open nothing", () => {       // 설계 Non-goals · §8
  const ref = { machine: null, common: "/w/.git", roadmap: "alpha" };
  assert.deepEqual(sideTarget({ key: "alpha", layout: null }, null, ref), { view: "roadmap", at: ref, tab: "overview", doc: null });
  assert.deepEqual(sideTarget({ key: "alpha", layout: null }, "E1", ref), { view: "epic", at: { ...ref, epic: "E1" }, tab: "overview", doc: null });
  assert.deepEqual(sideTarget({ key: "alpha", layout: "team" }, null, ref), { view: "roadmap", at: ref, tab: "overview", doc: null });
  assert.equal(sideTarget({ key: "alpha", layout: "team" }, "T1", ref), null);
});
```

`test_lookout_mod_check.py` 에 도우미와 시험을 더한다. `opened(seed, **open)` 은 `dict(seed, open=open)` 이다.

```python
ALPHA = dict(machine="", common="/work/alpha/.git", roadmap="2026-11-01-alpha")

def test_roadmap_and_epic_shells(self):
    cases = {"로드맵": ("roadmap", opened(FIXTURE, **ALPHA)),
             "에픽": ("epic", opened(FIXTURE, **ALPHA, epic="E1")),
             "사라진 로드맵": ("roadmap", opened(FIXTURE, **dict(ALPHA, roadmap="gone"))),
             "사라진 에픽": ("epic", opened(FIXTURE, **ALPHA, epic="E99")),
             "다른 머신의 로드맵": ("roadmap", opened(FIXTURE, machine="lab", common="/srv/gamma/.git", roadmap="2026-12-10-gamma")),
             "수집 전": ("epic", opened(only(FIXTURE, docs=False), **ALPHA, epic="E1")),
             "앞 값을 둔 로드맵": ("roadmap", opened(only(FIXTURE, stale=True), **ALPHA))}
    for name, (start, seed) in cases.items():
        with self.subTest(name):
            rc, out = check(seed, start)
            self.assertEqual(rc, 0, out)
```

`lookout_main.test.mjs`:

```js
test("go keeps the whole of a roadmap or epic route", async () => {
  const copy = await open();
  const at = { machine: null, common: "/here/.git", roadmap: "alpha", epic: "E1" };
  copy.go({ view: "epic", at, tab: "plan", doc: "p.md" }, cx);
  assert.deepEqual(copy.route, { view: "epic", at, tab: "plan", doc: "p.md" });
  copy.go({ view: "roadmap", at, tab: "docs" }, cx);
  assert.deepEqual(copy.route, { view: "roadmap", at, tab: "docs", doc: null });
  copy.go({ view: "inbox" }, cx);
  assert.deepEqual(copy.route, { view: "inbox", pick: null });
  await finish(BOTH);
});
```

`lookout_views.test.mjs` — 옆줄의 누르기를 `frame(THEME, view, 빈 요소)` 로 본다: 첫 로드맵의 항목과 그 에픽 `E1` 의 항목을 누르면 `calls` 에 `sideTarget` 이 주는 길이 하나씩 적히고, team 형식 로드맵의 에픽 항목에는 누르기가 없다(`click` 이 null). 항목의 `id` 는 `side-<머신>|<common>|<로드맵>` 과 그 뒤에 `|<에픽>` 이다.

`only(…, stale=True)` 는 첫 레포 첫 로드맵에 `stale: true` 를 단다. `test_lookout_mod_files.py` 의 순수 모듈 목록에 `route` 를 더한다.

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_route.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_*.test.mjs` 와 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py`
Expected: PASS — 계획 2 의 점검 시험도 고친 픽스처로 모두 통과한다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 옆줄에서 로드맵 · 에픽 화면으로 간다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 5: 문서 본문 받기 — `docs.js` 와 `main.js`

**AC:** AC20 · AC24 의 화면 몫(받기) · 설계 §3 「문서 본문」 · §11.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/docs.js`
- Create: `plugins/spec-distill/tests/fixtures/lookout/bodies.json`
- Modify: `plugins/spec-distill/herdr/lookout/main.js` · `words.js`
- Test: `plugins/spec-distill/tests/lookout_docs.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_files.py` · `plugins/spec-distill/tests/lookout_main.test.mjs`

**Interfaces:**
- Consumes: Task 3 의 `docs_at` 과 앞 값을 잇는 `default_branch` · `default_commit`, Task 4 의 `find` · `Route`, 계획 2 의 시작 글(`boot.py` — 받은 인자를 수집기에 그대로 넘긴다).
- Produces: `docs.js`(herdr 를 부르지 않는다)
  - `DOC_TIMEOUT = 45000`(ms — 수집기의 문서 하나 시한 30초보다 길다) · `KEEP = 20`(간직하는 본문 수).
  - `requestOf(found: Found, kind: "roadmap" | "brief" | "bundle" | "spec" | "plan", path?: string) -> DocReq | null`
    - 경로: `roadmap` 은 `roadmap.path`, `brief` 는 `roadmap.source_brief`, `bundle` 은 `epic.bundle`, `spec` 은 `epic.spec?.path`, `plan` 은 받은 `path` — `epic.plans[].path` 가운데 하나일 때만.
    - 브랜치와 커밋: `roadmap` · `brief` · `bundle` 은 레포의 `default_branch` · `default_commit`(설계 §3). `spec` · `plan` 은 `epic.docs_at` 의 것, 그 칸이 없으면(옛 수집기) 기본 브랜치의 것.
    - 폴더: `repo.top`, 없으면 `repo.folders` 의 첫 폴더. 머신: `found.machine`.
    - 경로 · 브랜치 · 폴더 가운데 하나라도 없으면 null. 자료에 없는 경로는 청하지 않는다.
  - `needs(found: Found, route: Route) -> [{ kind, req }]` — 그 길의 화면이 쓰는 문서. `req` 가 null 인 것은 뺀다.
    - 로드맵 개요: `brief` · `roadmap`(방향). 로드맵 문서: `route.doc` 이 `source_brief` 와 같으면 `brief`, 아니면 `roadmap`. 타임라인 · 보드: 없음. team 형식 로드맵: 어느 길이든 없음(로드맵 길도 에픽 길도).
    - 에픽 개요 · 스펙: 스펙이 있으면 `spec`, 없으면 `bundle`. 에픽 계획: `plan`(`route.doc`, 없으면 첫 계획). 에픽 세션: 없음.
  - `docArgv(boot: string, req: DocReq) -> string[]` — `["-c", boot, "doc", "--folder=" + folder, "--branch=" + branch, "--path=" + path]` 에 커밋이 있으면 `"--commit=" + commit`. 값은 `=` 뒤에 붙여 인자 하나로 보낸다 — `-` 로 시작하는 값이 선택 인자로 읽히지 않는다.
  - `parseDoc({ code, stdout, stderr }) -> DocBody` — 종료 코드 0 이고 출력이 JSON 객체일 때: `ok` 가 true 이고 `text` 가 글이면 `ok`(`source` 는 그대로), `ok` 가 false 면 `refused`(사유는 `reason`). 그 밖은 `failed`(종료 코드와 표준 오류의 첫 줄, JSON 이 아니면 그 사실).
  - `keyOf(req: DocReq) -> string` — 다섯 칸이 모두 같을 때만 같은 글.
  - `slotOf(req: DocReq) -> string` — 머신 · 폴더 · 경로가 같으면 같은 글(브랜치와 커밋은 보지 않는다). 「같은 문서의 다른 판」 을 알아보는 데 쓴다.
  - `shownBody(fresh: DocBody | undefined, last: DocBody | undefined) -> DocBody` — 화면에 보일 것. `fresh` 가 `ok` · `refused` · `failed` 면 그것, 아직 없거나 `loading` 이면 `last`(앞서 보이던 본문)가 있을 때 그것, 둘 다 없으면 `{ status: "loading" }`.
- Produces: `main.js`
  - 프로그램을 띄우는 한 자리를 `python(machine, args, timeout)` 으로 묶는다 — 계획 2 의 수집(`status`)과 이 과제의 문서(`doc`)가 함께 쓴다. `exec` 호출은 여전히 하나다.
  - `this.bodies`(`keyOf` → DocBody) · `this.last`(`slotOf` → 마지막으로 받은 `ok` 본문) · `view.bodyOf(req) -> DocBody | null` — `shownBody(this.bodies 의 것, this.last 의 것)`. `req` 가 null 이면 null. `SEED` 가 있으면 `SEED.bodies[req.path]` 를 `parseDoc` 으로 읽은 것(없는 경로는 `loading`).
  - 받는 때: 길이 바뀔 때(`go`) · 에픽 팝업을 열 때(Task 15) · 수집 결과를 받은 뒤(끝 커밋이 바뀌면 열쇠가 바뀐다) · 「새로 고침」(지금 길의 문서를 다시 청한다). 그 길의 `needs` 가운데 아직 없고 받는 중이 아닌 것만 청한다. 열어 둔 문서를 주기마다 다시 받지 않는다.
  - 다시 받는 동안에는 앞서 보이던 본문을 그대로 둔다 — 끝 커밋이 바뀌었거나 「새로 고침」 을 눌러도 「불러오는 중」 으로 바뀌지 않고, 새 본문(이나 거절 · 실패)이 오면 그때 바꾼다. 「불러오는 중」 은 그 문서를 처음 받을 때만 보인다. 읽던 자리(스크롤)도 그대로다 — 길이 바뀔 때만 맨 위로 돌린다.
  - 받은 본문은 청한 열쇠에만 넣는다 — 그 사이 다른 문서로 옮겨 갔으면 화면은 새 열쇠와 새 자리(`slotOf`)를 읽으므로 늦게 온 본문이 다른 문서 자리에 보이지 않는다.
  - 문서 받기는 수집과 겹쳐 돌 수 있다. 한 화면이 청하는 문서는 많아야 둘(팝업이 떠 있으면 셋)이라 동시에 도는 수에 상한을 두지 않는다. 같은 열쇠는 받는 중이면 다시 청하지 않는다.
  - `KEEP` 을 넘으면 지금 길이 쓰지 않는 가장 오래된 것부터 버린다(`bodies` 와 `last` 모두).
  - `checking()` 이면 청하지 않는다.
- Produces: `fixtures/lookout/bodies.json` — `SEED.bodies` 에 넣을 지어낸 문서. 열쇠는 `seed.json` 의 경로다.
  - 로드맵 문서(`## 결정 기록` 에 줄 둘) · 목표가 적힌 문서(`Goal:` · `Non-goal:` 줄, 제약, 열린 질문, 위험, 근거 줄).
  - `E1` 의 스펙: 인용 줄 · `Goals` · `Non-goals` · `Anti-goals` · `Constraints` · `Acceptance Criteria` · `결정 기록` · `미룸`(표), `#` 줄이 든 코드 울타리, `<b>` 와 `<script>` 글, `[글](https://example.com)` · `[PR](https://github.com/team-a/alpha/pull/90)` · `![그림](https://example.com/x.png)`, 300자 넘는 줄. `source` 는 `worktree`.
  - `E1` 의 계획 하나(`source` 는 `commit`), 다른 계획은 `{ "ok": false, "reason": … }`. `E3` 의 묶음(제약 · 열린 질문 · 위험 줄).
  - 제목이 하나도 없는 문서와 빈 문서 하나씩(Review Focus 1 — Task 7 이 쓴다).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`lookout_docs.test.mjs`:

```js
const repo = { top: "/w", folders: ["/w", "/w-2"], default_branch: "main", default_commit: "d".repeat(40) };
const roadmap = { key: "alpha", path: "r/roadmap.md", source_brief: "intent/brief.md", layout: null };
const epic = { id: "E1", bundle: "r/E1.md", spec: { path: "specs/s.md" }, plans: [{ path: "plans/p1.md" }, { path: "plans/p2.md" }],
               docs_at: { branch: "feature/e1", commit: "a".repeat(40) } };
const found = (over = {}) => ({ machine: "lab", state: {}, repo, roadmap, epic, ...over });

test("roadmap documents come from the default branch, spec and plans from where the collector read them", () => {   // 설계 §3 · AC24
  assert.deepEqual(requestOf(found(), "brief"),
    { machine: "lab", folder: "/w", branch: "main", path: "intent/brief.md", commit: "d".repeat(40) });
  assert.equal(requestOf(found(), "roadmap").path, "r/roadmap.md");
  assert.deepEqual([requestOf(found(), "bundle").branch, requestOf(found(), "bundle").path], ["main", "r/E1.md"]);
  assert.deepEqual(requestOf(found(), "spec"),
    { machine: "lab", folder: "/w", branch: "feature/e1", path: "specs/s.md", commit: "a".repeat(40) });
  assert.equal(requestOf(found(), "plan", "plans/p2.md").path, "plans/p2.md");
});

test("nothing is asked for a path the data does not carry", () => {
  assert.equal(requestOf(found(), "plan", "../../etc/hosts"), null);             // 자료에 없는 경로
  assert.equal(requestOf(found({ epic: { ...epic, spec: null } }), "spec"), null);
  assert.equal(requestOf(found({ roadmap: { ...roadmap, source_brief: null } }), "brief"), null);
  assert.equal(requestOf(found({ repo: { ...repo, top: null, folders: [] } }), "roadmap"), null);
  assert.equal(requestOf(found({ epic: null }), "spec"), null);
  const old = requestOf(found({ epic: { ...epic, docs_at: undefined } }), "spec");   // 옛 수집기 — 기본 브랜치로
  assert.deepEqual([old.branch, old.commit], ["main", "d".repeat(40)]);
  assert.equal(requestOf(found({ repo: { ...repo, top: null } }), "roadmap").folder, "/w");
});

test("needs: what each screen reads", () => {
  const kinds = (route, f = found()) => needs(f, route).map((n) => n.kind);
  const r = (tab, doc = null) => ({ view: "roadmap", at: {}, tab, doc });
  const e = (tab, doc = null) => ({ view: "epic", at: {}, tab, doc });
  assert.deepEqual(kinds(r("overview")), ["brief", "roadmap"]);
  assert.deepEqual(kinds(r("docs")), ["roadmap"]);
  assert.deepEqual(kinds(r("docs", "intent/brief.md")), ["brief"]);
  assert.deepEqual([kinds(r("timeline")), kinds(r("board"))], [[], []]);
  assert.deepEqual(kinds(r("overview"), found({ roadmap: { ...roadmap, layout: "team" } })), []);
  assert.deepEqual(kinds(e("spec"), found({ roadmap: { ...roadmap, layout: "team" } })), []);       // team 형식의 에픽은 열리지 않는다
  assert.deepEqual([kinds(e("overview")), kinds(e("spec"))], [["spec"], ["spec"]]);
  assert.deepEqual(kinds(e("overview"), found({ epic: { ...epic, spec: null } })), ["bundle"]);
  assert.deepEqual(needs(found(), e("plan")).map((n) => n.req.path), ["plans/p1.md"]);
  assert.deepEqual(needs(found(), e("plan", "plans/p2.md")).map((n) => n.req.path), ["plans/p2.md"]);
  assert.deepEqual([kinds(e("sessions")), kinds(e("plan"), found({ epic: { ...epic, plans: [] } }))], [[], []]);
  assert.deepEqual(kinds({ view: "home", pick: null }), []);
});

test("docArgv sends every value as one argument that cannot be read as an option", () => {     // Review Focus 4
  const req = { machine: null, folder: "/w/내 폴더 '$HOME'", branch: "-rf", path: "--commit=x/한글 문서.md", commit: null };
  assert.deepEqual(docArgv("BOOT", req),
    ["-c", "BOOT", "doc", "--folder=/w/내 폴더 '$HOME'", "--branch=-rf", "--path=--commit=x/한글 문서.md"]);
  assert.equal(docArgv("BOOT", { ...req, commit: "a".repeat(40) }).at(-1), "--commit=" + "a".repeat(40));
});

test("parseDoc tells a body, a refusal and a failure apart", () => {                             // AC20
  const src = { kind: "worktree", path: "/w/specs/s.md" };
  assert.deepEqual(parseDoc({ code: 0, stdout: JSON.stringify({ schema: 3, ok: true, text: "# 가", source: src }), stderr: "" }),
    { status: "ok", text: "# 가", source: src });
  assert.deepEqual(parseDoc({ code: 0, stdout: JSON.stringify({ schema: 3, ok: false, reason: "레포 밖" }), stderr: "" }),
    { status: "refused", reason: "레포 밖" });
  for (const bad of [{ code: 0, stdout: "", stderr: "" }, { code: 0, stdout: "[]", stderr: "" }, { code: 0, stdout: '{"ok": true}', stderr: "" },
                     { code: 3, stdout: "", stderr: "설치 기록 없음" }, { code: 2, stdout: "", stderr: "usage" }]) {
    const got = parseDoc(bad);
    assert.equal(got.status, "failed", JSON.stringify(bad));
    assert.ok(got.reason.length > 0);
  }
});

test("a document being fetched again keeps showing what was there", () => {                     // 읽던 자리를 잃지 않는다
  const old = { status: "ok", text: "앞 판", source: { kind: "commit", commit: "a".repeat(40) } };
  const now = { status: "ok", text: "새 판", source: { kind: "commit", commit: "b".repeat(40) } };
  assert.deepEqual(shownBody(undefined, undefined), { status: "loading" });                      // 처음 받을 때만
  assert.equal(shownBody(undefined, old), old);
  assert.equal(shownBody({ status: "loading" }, old), old);
  assert.equal(shownBody(now, old), now);
  for (const end of [{ status: "refused", reason: "지워졌다" }, { status: "failed", reason: "x" }]) assert.equal(shownBody(end, old), end);
  const a = requestOf(found(), "spec");
  assert.equal(slotOf(a), slotOf({ ...a, branch: "main", commit: null }));                       // 같은 문서의 다른 판
  assert.equal(new Set([a, { ...a, machine: null }, { ...a, folder: "/x" }, { ...a, path: "p" }].map(slotOf)).size, 4);
});

test("keyOf differs when any part differs", () => {                                              // Review Focus 5
  const a = requestOf(found(), "spec");
  const keys = new Set([a, { ...a, machine: null }, { ...a, folder: "/x" }, { ...a, branch: "b" }, { ...a, path: "p" }, { ...a, commit: null }].map(keyOf));
  assert.equal(keys.size, 6);
  assert.equal(keyOf(a), keyOf({ ...a }));
});
```

`test_lookout_mod_files.py`: 순수 모듈 목록에 `docs` 를 더하고 시험 하나를 더한다. `sources()` 는 그 파일에 이미 있는 도우미다(`.js` 파일마다 `{ 파일 이름: 글 }`).

```python
def test_the_screen_reads_no_document_file_itself(self):          # 설계 §11 — 본문은 수집기가 준다
    sites = {name: text.count("readTextFile(") for name, text in self.sources().items() if "readTextFile(" in text}
    self.assertEqual(sites, {"main.js": 1})                        # 시작 글 하나
```

`lookout_main.test.mjs` 에 더한다.

```js
const AT = { machine: null, common: "/here/.git", roadmap: "alpha", epic: "E1" };
const EPIC = { view: "epic", at: AT, tab: "spec", doc: null };
const docCalls = () => host.calls.filter((c) => c.args[2] === "doc");

// 이 컴퓨터의 자료 — alpha 로드맵의 E1 에 스펙 하나, 그 스펙을 읽은 자리는 feature/e1 의 commit.
function withSpec(commit) {
  const got = doc("here");
  Object.assign(got.repos[0], { default_branch: "main", default_commit: "d".repeat(40), roadmaps: [{
    key: "alpha", title: "알파", path: "r/roadmap.md", layout: null, source_brief: null, issues: [], issues_read: true,
    epics: [{ id: "E1", title: "가", stage: "구현 중", deps: [], receives: [], gives: [], branches: [], prs: [], prs_read: true, merged: 0, total: 0,
      bundle: null, plans: [], spec: { path: "specs/s.md", first_commit_at: null, approved_at: null }, docs_at: { branch: "feature/e1", commit } }] }] });
  return got;
}

// 문서를 청한 부르기를 모두 끝낸다.
async function answerDocs(text) {
  for (const call of docCalls()) {
    host.calls.splice(host.calls.indexOf(call), 1);
    call.resolve({ code: 0, stdout: JSON.stringify({ schema: 3, ok: true, text, source: { kind: "commit", commit: "a".repeat(40) } }), stderr: "" });
  }
  await settle();
}

test("a document is asked once, where the collector read it, and a late answer stays with its document", async () => {   // AC24 · Review Focus 5
  const copy = await open();
  await finish({ "": withSpec("a".repeat(40)), lab: doc("far") });
  copy.go(EPIC, cx);
  await settle();
  assert.deepEqual(docCalls().map((c) => [c.program, c.on, c.args.slice(3)]),
    [["python3", null, ["--folder=/here", "--branch=feature/e1", "--path=specs/s.md", "--commit=" + "a".repeat(40)]]]);
  const req = requestOf(copy.view().find(AT), "spec");
  assert.equal(copy.view().bodyOf(req).status, "loading");
  copy.go({ view: "home" }, cx);                                 // 받는 사이 다른 화면으로 옮겨 간다
  copy.go(EPIC, cx);
  await settle();
  assert.equal(docCalls().length, 1);                            // 받는 중이면 다시 청하지 않는다
  await answerDocs("첫 판");
  assert.equal(copy.view().bodyOf(req).text, "첫 판");
  copy.go({ ...EPIC }, cx);
  await settle();
  assert.equal(docCalls().length, 0);                            // 이미 받은 것은 청하지 않는다
});

test("a new tip fetches the document again and keeps the old text until it comes", async () => {
  const copy = await open();
  await finish({ "": withSpec("a".repeat(40)), lab: doc("far") });
  copy.go(EPIC, cx);
  await settle();
  await answerDocs("앞 판");
  copy.refresh(cx);
  await settle();
  host.calls.splice(0, host.calls.length, ...host.calls.filter((c) => c.args[2] !== "doc"));   // 「새로 고침」 이 청한 것은 답하지 않는다
  await finish({ "": withSpec("b".repeat(40)), lab: doc("far") });
  const req = requestOf(copy.view().find(AT), "spec");
  assert.equal(req.commit, "b".repeat(40));
  assert.equal(docCalls().length, 1);                            // 끝 커밋이 바뀌어 새 판을 청했다
  assert.equal(copy.view().bodyOf(req).text, "앞 판");
  await answerDocs("새 판");
  assert.equal(copy.view().bodyOf(req).text, "새 판");
});
```

파일 머리에서 `requestOf` 를 `docs.js` 에서 들여온다.

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_docs.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_*.test.mjs` 와 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS — `exec` 가 `main.js` 의 `"python3"` 하나라는 계획 2 의 시험도 그대로 통과한다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 이 문서 본문을 수집기에 청해 받는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 6: `docsections.js` — 문서에서 절 · 목차 · 방향 읽기

**AC:** AC13 · AC14 의 계산 몫(설계 §9 · 「테스트할 자리」 의 「문서 절 읽기」).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/docsections.js`
- Test: `plugins/spec-distill/tests/lookout_docsections.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_files.py`(순수 모듈 목록에 `docsections`)

**Interfaces:**
- Produces(herdr 를 부르지 않는다):
  - `sectionsOf(text: string) -> Section[]` — 제목 줄(`#` 하나에서 여섯 개 뒤에 빈칸)마다 나눈다. 조각의 `text` 는 그 제목 줄부터 다음 제목 줄 앞까지다. 첫 제목 앞에 글이 있으면 그것이 첫 조각이다(`level` 0 · `title` 빈 글). 코드 울타리(줄 머리의 `` ``` `` 또는 `~~~` — 같은 글자로 같거나 더 길게 닫힌다) 안의 줄은 제목으로 읽지 않는다. 닫히지 않은 울타리는 문서 끝까지다. 빈 문서는 빈 목록이다.
  - `tocOf(sections) -> [{ index, level, title }]` — `level` 1 – 3 인 조각. `index` 는 `sections` 안의 자리다(그 절로 갈 때 쓴다).
  - `plainImages(text) -> string` — 그림 표시를 뗀다: `[` 바로 앞에 붙은 `!`(여럿이면 모두)를 지운다. 마크다운의 그림은 어느 꼴이든(`![글](주소)` · `![글][이름]` · `![이름][]` · `![이름]` · 대괄호가 겹친 꼴 · 링크 안의 그림) `![` 로 시작하므로, 돌려준 글에는 그림 문법이 남지 않는다 — 그림은 그 글의 링크로 바뀐다. 코드 울타리와 줄 안의 코드도 가리지 않는다(화면이 울타리를 읽는 법과 herdr 가 읽는 법이 어긋나도 그림이 남지 않게).
  - `itemsOf(text) -> Item[]` — 한 절의 줄. 맨 바깥 목록 줄(`- ` · `* ` · `1. `)마다 하나이고, 이어지는 줄과 안쪽 목록 줄(그 표시 `- ` 는 뗀다)은 빈칸으로 이어 붙인다. 목록 줄이 하나도 없고 표가 있으면 표의 자료 줄마다 하나(칸을 ` · ` 로 잇는다). 둘 다 없으면 문단마다 하나. 코드 울타리는 건너뛴다.
    - `id`: 줄 머리의 번호 — 대문자 한 자에서 세 자 뒤에 숫자(`G1` · `AC3` · `OQ12` · `K4` · `R2a`). 굵게 표시(`**`)는 벗겨 읽는다. 번호 앞에 다른 낱말이 둘까지 있어도 읽되(`🗣 confirmed **C1** —` · `위험 K1 —`), 「—」 를 먼저 만나면 번호가 없는 줄이다(`근거 — E1 의 …` 는 번호 없음).
    - `text`: 줄에서 번호(와 그 굵게 표시)를 뗀 글. 번호가 줄의 첫 낱말이었으면 바로 뒤의 구분 글자(`—` · `:` · `·`)도 뗀다 — `위험 K1 — 가정` 은 「위험 — 가정」, `**G1** 목표` 는 「목표」 다. 근거 번호(`⟨S1⟩` · `«key»` · `RC4`)는 줄에 적힌 그대로 남는다.
  - `GROUPS = ["goals", "does", "nongoals", "antigoals", "constraints", "criteria", "decisions", "evidence", "open", "risks"]` · `ALWAYS_OPEN = ["goals", "nongoals", "antigoals"]` — 접지 않는 묶음. `antigoals` 는 「하지 않는 것」 에 딸린 줄이다(§9).
  - `directionOf(kind: "spec" | "bundle" | "brief" | "roadmap", text) -> { lead: string | null, groups: { <묶음>: Item[] } }` — 아래 표대로 읽는다. 줄이 없는 묶음은 열쇠가 없다.
  - `epicDirection(found: Found, texts: { spec?: string, bundle?: string }) -> Direction` · `roadmapDirection(found: Found, texts: { brief?: string, roadmap?: string }) -> Direction` — 읽은 것을 `GROUPS` 차례로 모은다. 받지 못한 문서(`undefined`)는 건너뛴다.
    - 에픽: 스펙이 있으면(`epic.spec`) 스펙 하나만 읽는다. 없으면 블록의 것(`intent` → goals 한 줄 · `does` → does · `does_not` → nongoals — 수집기 출력에서 온다. 출처는 로드맵 문서)과 묶음을 읽는다.
    - 로드맵: 목표가 적힌 문서(`brief`)와 로드맵 문서의 결정 기록.
    - `sources`: 줄을 하나라도 준 문서의 `{ kind, path }` 를 읽은 차례로.

- 읽는 규칙(설계 §9 의 표). 「제목」 은 대소문자를 가리지 않는 정규식이고, 조각은 제 제목이 맞는 묶음에 든다 — 제 제목이 어느 것에도 맞지 않으면 가장 가까운 윗 제목의 묶음을 잇는다. 한 제목은 표의 위에서부터 처음 맞는 묶음 하나에만 든다. 「줄 머리」 는 `itemsOf` 가 낸 줄 가운데 `text` 가 그 글로 시작하는 것만 고른다는 뜻이고 문서 어디에 있어도 된다.

| 문서 | 묶음 | 고르는 법 |
|---|---|---|
| spec | lead | 첫 `# ` 제목 아래, 다음 제목 전의 인용 줄(`> `)을 이은 글 |
| spec | antigoals | 제목 `Anti-?goals?` |
| spec | nongoals | 제목 `Non-?goals?\|비목표\|범위 밖` |
| spec | goals | 제목 `Context\s*/\s*Why` 또는 `\bGoals?\b\|목표` |
| spec | constraints | 제목 `Constraints?\|제약` |
| spec | criteria | 제목 `Acceptance Criteria\|수용 기준\|\bAC\b` |
| spec | decisions | 제목 `결정 기록` |
| spec | open | 제목 `미룸` |
| bundle | constraints | 제목 `제약\|Constraints?` |
| bundle | open | 제목 `열린 질문\|Open Questions?` 의 줄 가운데 `[열림]` 이 든 것 |
| bundle | evidence | 제목 `웹 근거` 의 줄 + 줄 머리 `근거 —` |
| bundle | risks | 줄 머리 `위험`(`K1 — 위험 — …` 과 `위험 K1 — …` 둘 다 번호를 떼면 그 글로 시작한다) |
| brief | goals | 줄 머리 `Goal:` |
| brief | nongoals | 줄 머리 `Non-goal:` |
| brief | constraints | 제목 `제약\|Constraints?` |
| brief | open | 제목 `열린 질문\|Open Questions?` |
| brief | evidence | 줄 머리 `근거 —` |
| brief | risks | 줄 머리 `위험` |
| roadmap | decisions | 제목 `결정 기록` |

  스펙의 근거는 줄마다 붙은 번호로 보인다(묶음을 따로 만들지 않는다 — §9). 「줄 머리」 로 고른 줄은 `text` 에서 그 머리 글(`Goal:` · `Non-goal:`)을 뗀다. 기준별 확인 상태를 읽는 자리는 만들지 않는다(§9).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
const SPEC = [
  "# 알파 설계", "", "> 한 줄로 말하면 이렇다.", "> 둘째 줄.", "",
  "## Context / Why", "", "왜 하는가 문단.", "",
  "## Goals", "", "- **G1** 첫 목표 ⟨S1⟩", "- **G2** 둘째 목표", "  이어지는 줄", "",
  "## Non-goals", "", "- 하지 않는 것 하나", "",
  "## Anti-goals", "", "- 이러면 실패", "",
  "## Constraints", "", "- **C1** 지킬 것 «key»", "",
  "## 설계", "", "```", "## Goals", "- **G9** 울타리 안", "```", "",
  "### 수용 기준 메모", "", "- 설계 아래의 메모", "",
  "## Acceptance Criteria", "", "- **AC1** 기준 하나", "",
  "## 결정 기록", "", "- B1 · 결정 · 2026-01-02 · 「원문」", "",
  "## 미룸", "", "| 무엇 | 왜 | 받는 곳 |", "|---|---|---|", "| 나중 일 | 지금은 아님 | E2 |", "",
].join("\n");

test("sectionsOf splits on headings and never inside a fence", () => {                      // AC14 · 설계 §9
  const s = sectionsOf(SPEC);
  assert.deepEqual(s.map((x) => x.title).slice(0, 4), ["알파 설계", "Context / Why", "Goals", "Non-goals"]);
  assert.equal(s.filter((x) => x.title === "Goals").length, 1);             // 울타리 안의 「## Goals」 는 제목이 아니다
  assert.ok(s.find((x) => x.title === "설계").text.includes("G9"));         // 그 글은 「설계」 조각의 본문이다
  assert.equal(s.map((x) => x.text).join(""), SPEC);                        // 잃은 글자가 없다
  assert.deepEqual(sectionsOf("머리말\n\n# 가\n").map((x) => [x.level, x.title]), [[0, ""], [1, "가"]]);
});

test("sectionsOf survives an empty document, no headings, an unclosed fence", () => {       // Review Focus 1
  assert.deepEqual(sectionsOf(""), []);
  assert.deepEqual(sectionsOf("제목 없는 글\n둘째 줄\n").map((x) => x.level), [0]);
  const open = sectionsOf("# 가\n\n```\n# 나\n## 다\n");
  assert.deepEqual(open.map((x) => x.title), ["가"]);
  assert.deepEqual(sectionsOf("#해시태그\n####### 일곱\n").map((x) => x.level), [0]);       // 제목 꼴이 아닌 줄
  assert.deepEqual(sectionsOf("~~~\n# 가\n```\n# 나\n~~~\n# 다\n").map((x) => x.title), ["", "다"]);   // 다른 글자로는 닫히지 않는다
});

test("tocOf keeps levels 1–3 and points back into the sections", () => {                    // AC14
  const s = sectionsOf("# 가\n## 나\n### 다\n#### 라\n## 마\n");
  assert.deepEqual(tocOf(s), [{ index: 0, level: 1, title: "가" }, { index: 1, level: 2, title: "나" },
                              { index: 2, level: 3, title: "다" }, { index: 4, level: 2, title: "마" }]);
  assert.deepEqual(tocOf(sectionsOf("글만\n")), []);
});

test("itemsOf reads list lines, table rows, then paragraphs — with the leading number", () => {
  assert.deepEqual(itemsOf("- **G2** 둘째 목표\n  이어지는 줄\n  - 안쪽\n- 번호 없는 줄\n"),
    [{ id: "G2", text: "둘째 목표 이어지는 줄 안쪽" }, { id: null, text: "번호 없는 줄" }]);
  assert.deepEqual(itemsOf("- 🗣 confirmed **C1** — 지킬 것 ⟨S1⟩\n- 위험 K1 — 숨은 가정\n- OQ5 [열림] — 물음\n- OQ7: 물음\n"
    ).map((i) => i.id), ["C1", "K1", "OQ5", "OQ7"]);
  assert.equal(itemsOf("- 근거 — E1 의 파일이 그렇다 — RC4\n")[0].id, null);              // 「—」 뒤의 번호는 줄의 번호가 아니다
  assert.equal(itemsOf("- OQ5 [열림] — 물음\n")[0].text, "[열림] — 물음");
  assert.deepEqual(itemsOf("- 위험 K1 — 가정\n- K2 — 위험 — 둘째\n- 🗣 confirmed **C1** — 지킬 것\n").map((i) => i.text),
    ["위험 — 가정", "위험 — 둘째", "🗣 confirmed — 지킬 것"]);
  assert.deepEqual(itemsOf("| 무엇 | 왜 |\n|---|---|\n| 나중 일 | 지금은 아님 |\n"), [{ id: null, text: "나중 일 · 지금은 아님" }]);
  assert.deepEqual(itemsOf("문단 하나.\n같은 문단.\n\n문단 둘.\n").map((i) => i.text), ["문단 하나. 같은 문단.", "문단 둘."]);
  assert.deepEqual(itemsOf("```\n- 울타리 안\n```\n"), []);
  assert.deepEqual(itemsOf(""), []);
});

test("directionOf(spec) follows the table and leaves out what the document lacks", () => {  // AC13
  const d = directionOf("spec", SPEC);
  assert.equal(d.lead, "한 줄로 말하면 이렇다. 둘째 줄.");
  assert.deepEqual(Object.keys(d.groups).sort(), ["antigoals", "constraints", "criteria", "decisions", "goals", "nongoals", "open"]);
  assert.deepEqual(d.groups.goals.map((i) => i.id), [null, "G1", "G2"]);     // Context / Why 의 문단 + Goals 의 줄
  assert.deepEqual(d.groups.nongoals.map((i) => i.text), ["하지 않는 것 하나"]);   // Non-goals 는 goals 에 들지 않는다
  assert.deepEqual(d.groups.antigoals.map((i) => i.text), ["이러면 실패"]);
  assert.deepEqual(d.groups.criteria.map((i) => i.id), [null, "AC1"]);       // 「설계」 아래의 「수용 기준 메모」 도 제 제목이 맞아 든다
  assert.equal(d.groups.goals.some((i) => i.id === "G9"), false);
  assert.equal(d.groups.open[0].text, "나중 일 · 지금은 아님 · E2");
  assert.ok(d.groups.constraints[0].text.includes("«key»"));                 // 근거 번호는 줄에 남는다
  assert.deepEqual(directionOf("spec", "# 제목만\n"), { lead: null, groups: {} });
  assert.deepEqual(directionOf("spec", ""), { lead: null, groups: {} });
});
```

```js
const BUNDLE = [
  "# E3", "", "## 1. Goal · Non-goal", "", "- 의도: 묶음에 적힌 의도", "",
  "## 2. 제약", "", "- 🗣 confirmed **C1** — 첫 제약 ⟨S1⟩", "- ☑ confirmed **C2** — 둘째 제약", "",
  "## 3. 열린 질문", "", "- OQ5 [열림] — 아직 모르는 것", "- OQ1 [해결 ⟨S2⟩] — 풀린 것", "",
  "## 4. 웹 근거", "", "- 어떤 사실 «key» — [취함] — 까닭", "",
  "## 5. 기각 · 위험", "", "- 근거 — 레포에서 본 것 — RC4 (a.py)", "- 기각 — 버린 안", "- K1 — 위험 — 숨은 가정: 그렇다", "",
].join("\n");
const BRIEF = [
  "# 목표", "", "## 1. Goal · Non-goal", "", "- Goal: 로드맵의 목표 ⟨S1⟩", "- Non-goal: 하지 않는 것", "",
  "## 2. 제약", "", "- **C1** 제약 하나", "", "## 3. Open Questions", "", "- OQ5: 열린 물음", "",
  "## 5. 기각 · Blind Spots", "", "### 위험", "", "- 위험 K1 — 가정 하나", "", "### 레포에서 확인한 사실", "", "- 근거 — 본 것", "",
].join("\n");

test("directionOf(bundle · brief · roadmap)", () => {                                       // AC13
  const b = directionOf("bundle", BUNDLE).groups;
  assert.deepEqual(Object.keys(b).sort(), ["constraints", "evidence", "open", "risks"]);    // 묶음의 Goal 절은 읽지 않는다(블록의 것을 쓴다)
  assert.deepEqual(b.open.map((i) => i.id), ["OQ5"]);                                       // 풀린 것은 열린 질문이 아니다
  assert.deepEqual(b.evidence.length, 2);
  assert.deepEqual(b.risks.map((i) => i.id), ["K1"]);
  const r = directionOf("brief", BRIEF).groups;
  assert.deepEqual([r.goals[0].text, r.nongoals[0].text], ["로드맵의 목표 ⟨S1⟩", "하지 않는 것"]);
  assert.deepEqual([r.constraints[0].id, r.open[0].id, r.risks[0].id, r.evidence.length], ["C1", "OQ5", "K1", 1]);
  assert.deepEqual(directionOf("roadmap", "# 로드맵\n\n## 결정 기록\n\n- E1 · 결정 · 2026-01-02 · 「가」\n").groups.decisions.length, 1);
  assert.deepEqual(directionOf("roadmap", BRIEF).groups, {});
});

const found = (epic) => ({ machine: null, state: {}, repo: {}, roadmap: { path: "r/roadmap.md", source_brief: "i/brief.md" }, epic });

test("epicDirection: the spec alone, or the block and the bundle before a spec exists", () => {   // AC13 · §9 표의 세 열
  const withSpec = epicDirection(found({ spec: { path: "s.md" }, bundle: "r/E1.md", intent: "블록 의도", does: ["x"], does_not: ["y"] }),
    { spec: SPEC, bundle: BUNDLE });
  assert.deepEqual(withSpec.sources, [{ kind: "spec", path: "s.md" }]);
  assert.equal(withSpec.groups.some((g) => g.kind === "does"), false);
  assert.equal(withSpec.lead, "한 줄로 말하면 이렇다. 둘째 줄.");
  const before = epicDirection(found({ spec: null, bundle: "r/E3.md", intent: "블록 의도", does: ["한다 하나"], does_not: ["안 한다 하나"] }),
    { bundle: BUNDLE });
  assert.deepEqual(before.groups.map((g) => g.kind), ["goals", "does", "nongoals", "constraints", "evidence", "open", "risks"]);   // GROUPS 차례
  assert.deepEqual(before.groups[0].items, [{ id: null, text: "블록 의도" }]);
  assert.deepEqual(before.sources, [{ kind: "roadmap", path: "r/roadmap.md" }, { kind: "bundle", path: "r/E3.md" }]);
  const bare = epicDirection(found({ spec: null, bundle: null, intent: "", does: [], does_not: [] }), {});
  assert.deepEqual(bare, { lead: null, groups: [], sources: [] });           // 아무것도 없으면 빈 채로
  assert.deepEqual(epicDirection(found({ spec: { path: "s.md" } }), {}).groups, []);   // 스펙을 아직 받지 못했다
});

test("roadmapDirection reads the brief and the roadmap's decisions", () => {
  const d = roadmapDirection(found(null), { brief: BRIEF, roadmap: "## 결정 기록\n\n- E1 · 결정 · 2026-01-02 · 「가」\n" });
  assert.deepEqual(d.groups.map((g) => g.kind), ["goals", "nongoals", "constraints", "decisions", "evidence", "open", "risks"]);
  assert.deepEqual(d.sources, [{ kind: "brief", path: "i/brief.md" }, { kind: "roadmap", path: "r/roadmap.md" }]);
  assert.deepEqual(roadmapDirection(found(null), { roadmap: "# 결정 없음\n" }).sources, []);
});

test("plainImages leaves no picture syntax in any spelling", () => {                        // 설계 §11 — 문서가 바깥 요청을 내지 못한다
  const cases = ["앞 ![글](https://example.com/x.png) 뒤", "![](https://example.com/x.png)", "![글][이름]", "![이름][]", "![이름]",
    "![겹친 [대괄호] 글](https://example.com/x.png)", "[![글](https://example.com/a.png)](https://example.com)", "!![글](x)", "\\![글](x)",
    "```\n![울타리 안](x)\n```", "`![줄 안의 코드](x)`", "![글](x \"제목\")\n\n[이름]: https://example.com/x.png", "![닫히지 않은"];
  for (const text of cases) assert.equal(plainImages(text).includes("!["), false, text);
  assert.equal(plainImages("앞 ![글](https://example.com/x.png) 뒤"), "앞 [글](https://example.com/x.png) 뒤");   // 그림은 그 글의 링크로 남는다
  const plain = "느낌표! [링크](https://github.com/a/b) 와 a != b 그리고 끝!";
  assert.equal(plainImages(plain), plain);                                                  // 그림이 아닌 느낌표는 그대로
  assert.equal(plainImages(""), "");
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_docsections.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_docsections.test.mjs` 와 `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/docsections.js plugins/spec-distill/tests/lookout_docsections.test.mjs plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 이 문서에서 절 · 목차 · 방향 목록을 읽는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 7: 문서 보기 — 본문 · 목차 · 어느 판

**AC:** AC14 · AC20 · AC24 의 화면 몫 · AC10(로드맵 › 문서 · 에픽 › 스펙).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/view_doc.js`
- Modify: `plugins/spec-distill/herdr/lookout/ui.js` · `main.js` · `view_roadmap.js` · `view_epic.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/test_lookout_mod_files.py`

**Interfaces:**
- Consumes: Task 5 의 `view.bodyOf(req)` · `requestOf`, Task 6 의 `sectionsOf` · `tocOf` · `plainImages`, 계획 2 의 `safeUrl`.
- Produces: `ui.js` 의 `markdown(id, text)` — 화면에서 마크다운을 그리는 한 자리.
  - `TextView.markdown(id, plainImages(text))` 에 `raw_html(false)` · `selectable(true)` · `scrollable(false)` 를 준다 — 글을 골라 복사할 수 있고, 미는 것은 바깥 목록이 한다. 제목의 글자 크기와 줄 바꿈은 부품의 기본 그대로다.
  - `on_link_click` 으로 본문 속 링크의 기본 열기를 대신한다: `safeUrl(주소)` 가 글을 줄 때만 `cx.open_url(그 글)` 을 부른다. 그 밖의 링크는 눌러도 아무 일도 없다.
- Produces: `main.js` 의 `view.docScroll`(`init` 에서 만든 `ScrollHandle` 하나) · `view.toSection(index, cx)`(`scroll_to_item(index)`). 길이 바뀌면(`go`) 맨 위로 돌린다.
- Produces: `view_doc.js` 의 `docView(t, view, id, req: DocReq | null) -> 요소`
  - `view.bodyOf(req)` 가 `loading` 이면 「불러오는 중」, `refused` 면 「문서를 열 수 없습니다 — <사유>」, `failed` 면 「문서를 가져오지 못했습니다 — <이유>」 를 본문 자리에 보인다. `req` 가 null 이면 아무것도 그리지 않는다(부르는 쪽이 제 빈 글을 보인다).
  - `ok` 면: 맨 위에 어느 판(`source.kind` 가 `worktree` 면 「작업 폴더 — <경로>」, `commit` 이면 「커밋 <앞 8자>」)과 문서 경로. 왼쪽에 본문 — `sectionsOf(text)` 의 조각마다 `markdown` 하나를 `view.docScroll` 을 단 세로 목록의 자식으로. 오른쪽에 「목차」 — `tocOf` 의 줄마다 깊이만큼 들여 쓰고, 누르면 `view.toSection(index, cx)`.
  - 받은 본문에 글이 없으면(비었거나 빈칸뿐) 어느 판 줄과 「빈 문서입니다」 를 보인다. 목차가 비면 목차 칸을 그리지 않는다.
- 동작
  - 로드맵 › 문서: 위에 고르기 둘(「로드맵 문서」 · 「목표가 적힌 문서」 — 뒤의 것은 `source_brief` 가 있을 때만). 고르면 `go({ …route, doc })`. `route.doc` 이 `source_brief` 와 같으면 그 문서, 아니면 로드맵 문서를 보인다.
  - 에픽 › 스펙: 스펙이 있으면 스펙, 없고 묶음이 있으면 「아직 스펙이 없어 에픽 묶음을 보여 줍니다」 와 묶음, 둘 다 없으면 「아직 스펙이 없습니다」.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`test_lookout_mod_check.py` — `BODIES` 는 `fixtures/lookout/bodies.json` 이고 `with_bodies(seed, **over)` 는 `dict(seed, bodies=dict(BODIES, **over))` 다.

```python
def test_document_views(self):                      # AC10 · AC14 · AC20 · AC24
    alpha, e1, e3 = opened(FIXTURE, **ALPHA, tab="docs"), dict(ALPHA, epic="E1", tab="spec"), dict(ALPHA, epic="E3", tab="spec")
    brief, spec = "intent/alpha-brief.md", SPEC_PATH                       # seed.json 의 경로
    cases = {"로드맵 문서": ("roadmap", with_bodies(alpha)),
             "목표가 적힌 문서": ("roadmap", with_bodies(opened(FIXTURE, **ALPHA, tab="docs", doc=brief))),
             "스펙 — 작업 폴더에서": ("epic", with_bodies(opened(FIXTURE, **e1))),
             "스펙 대신 묶음": ("epic", with_bodies(opened(FIXTURE, **e3))),
             "받는 중": ("epic", opened(FIXTURE, **e1)),                    # bodies 가 없다
             "수집기가 거절": ("epic", with_bodies(opened(FIXTURE, **e1), **{spec: {"schema": 3, "ok": False, "reason": "레포 밖을 가리킨다"}})),
             "명령이 실패": ("epic", with_bodies(opened(FIXTURE, **e1), **{spec: []})),
             "빈 문서": ("epic", with_bodies(opened(FIXTURE, **e1), **{spec: body("")})),                      # Review Focus 1
             "제목 없는 문서": ("epic", with_bodies(opened(FIXTURE, **e1), **{spec: body("글만 있다\n" * 40)})),
             "닫히지 않은 울타리": ("epic", with_bodies(opened(FIXTURE, **e1), **{spec: body("# 가\n\n```\n# 나\n")})),
             "스펙도 묶음도 없음": ("epic", with_bodies(opened(FIXTURE, **ALPHA, epic="E4", tab="spec")))}
    for name, (start, seed) in cases.items():
        with self.subTest(name):
            rc, out = check(seed, start)
            self.assertEqual(rc, 0, out)
```

`body(text)` 는 `{"schema": 3, "ok": True, "text": text, "source": {"kind": "commit", "commit": "a" * 40}}` 다. `SPEC_PATH` · `PLAN2_PATH` 는 `seed.json` 에서 읽은 `E1` 의 스펙 경로와 둘째 계획의 경로다(글자로 박지 않는다).

`test_lookout_mod_files.py` — 계획 2 의 `test_links_open_in_one_place` 에서 `open_url` 이 없다는 단언 한 줄을 뺀다(`.href(` 가 `ui.js` 한 자리라는 단언은 그대로 둔다). 그 자리를 아래 시험이 대신한다.

```python
def test_markdown_and_link_opening_live_in_one_file(self):     # 설계 §11 — HTML 을 그리지 않는다 · GitHub 주소만 연다
    src = self.sources()
    self.assertEqual({n for n, t in src.items() if "TextView" in t}, {"ui.js"})
    self.assertEqual({n: t.count("open_url") for n, t in src.items() if "open_url" in t}, {"ui.js": 1})
    ui = src["ui.js"]
    self.assertEqual(ui.count("TextView.markdown("), 1)
    self.assertIn(".raw_html(false)", ui)
    self.assertNotIn("raw_html(true)", "".join(src.values()))
    self.assertNotIn("TextView.html(", "".join(src.values()))
    call = ui[ui.index("open_url(") - 200: ui.index("open_url(")]
    self.assertIn("safeUrl(", call)                              # 여는 자리 바로 앞에서 거른다
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k document_views`
Expected: FAIL — 탭의 속이 없어 `view_doc.js` 를 찾지 못한다(또는 `herdr-app` 이 없는 기기에서는 건너뜀 — 그때는 `test_lookout_mod_files.py` 의 새 시험이 FAIL 이다).

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 문서 보기 — 본문 · 목차 · 어느 판을 읽었는지" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 8: 방향 조각 — `draw_direction.js`

**AC:** AC13 의 화면 몫 · AC10(로드맵 › 개요 · 에픽 › 개요의 방향).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/draw_direction.js`
- Modify: `plugins/spec-distill/herdr/lookout/ui.js` · `view_roadmap.js` · `view_epic.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: Task 6 의 `epicDirection` · `roadmapDirection` · `ALWAYS_OPEN`, Task 5 의 `view.bodyOf` · `requestOf`, Task 4 의 `view.isOpen` · `view.setOpen`.
- Produces: `ui.js` 의 `fold(t, id, open, head, body, onChange) -> 요소` — 접는 줄 하나. herdr 의 `Accordion` 부품 다섯으로 그린다(설계 「있는 것 검토」): `open` 을 주고, 머리(`head`)를 누르면 `onChange(펼쳤는가, cx)`.
- Produces: `draw_direction.js` 의 `direction(t, view, id, dir: Direction, waiting: DocBody[], onSource) -> 요소`
  - 이끄는 글(`dir.lead`)이 있으면 맨 위에.
  - 묶음마다 이름과 줄 수. `ALWAYS_OPEN` 의 묶음은 늘 펼쳐 있고 접을 수 없다(§9). 나머지는 접힌 채로 시작하고 이름을 누르면 펴진다 — `fold` 에 `view.isOpen(id + ":" + kind)` 를 주고 `view.setOpen` 으로 받는다.
  - 「이렇게 되면 실패」(`antigoals`)는 따로 선 묶음이 아니다 — 「하지 않는 것」 의 줄 바로 아래에 그 이름을 작은 제목으로 달고 딸린 줄로 보인다(§9). 「하지 않는 것」 이 없는 문서면 그 자리에 홀로 보인다.
  - 줄마다: 번호(`id`)가 있으면 작은 표지로 앞에, 그 뒤에 `text` 를 글자 그대로(마크다운으로 풀지 않는다 — 마크다운을 그리는 자리는 문서 보기 하나다).
  - 맨 아래: `dir.sources` 마다 「에이전트가 읽는 문서 — <경로>」. 누르면 `onSource(source)`.
  - `waiting` 은 이 방향이 읽는 문서 가운데 아직 `ok` 가 아닌 것이다 — 그 글(불러오는 중 · 열 수 없습니다 — 사유 · 가져오지 못했습니다 — 이유)을 묶음 아래에 한 줄씩 보인다.
  - 묶음이 하나도 없고 `waiting` 도 비었으면 「이 문서에서 읽을 수 있는 항목이 없습니다」.
- 동작
  - 로드맵 › 개요의 첫 절 「방향」: `roadmapDirection(found, { brief, roadmap })`. `source_brief` 가 없으면 「목표가 적힌 문서가 로드맵에 적혀 있지 않습니다」 를 함께 보인다. `onSource`: `brief` 는 로드맵 › 문서(`doc` 은 그 경로), `roadmap` 은 로드맵 › 문서.
  - 에픽 › 개요의 첫 절 「방향」: `epicDirection(found, { spec, bundle })`. `onSource`: `spec` · `bundle` 은 에픽 › 스펙, `roadmap` 은 그 로드맵 › 문서.
  - `view_epic.js` 가 `overview(t, view, found, id) -> 요소` 를 내보낸다 — 이 과제에서는 방향만 든다. Task 14 가 나머지를 채우고 Task 15 의 팝업이 같은 것을 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_direction(self):                           # AC13
    road, e1, e3 = opened(FIXTURE, **ALPHA), opened(FIXTURE, **ALPHA, epic="E1"), opened(FIXTURE, **ALPHA, epic="E3")
    cases = {"로드맵 — 목표 문서와 결정 기록": ("roadmap", with_bodies(road)),
             "로드맵 — 받는 중": ("roadmap", road),
             "로드맵 — 목표 문서가 적혀 있지 않다": ("roadmap", with_bodies(opened(FIXTURE, **dict(ALPHA, roadmap="2026-10-10-beta", common="/work/beta/.git")))),
             "에픽 — 스펙": ("epic", with_bodies(e1)),
             "에픽 — 스펙 전(블록과 묶음)": ("epic", with_bodies(e3)),
             "에픽 — 묶음도 없다": ("epic", with_bodies(opened(FIXTURE, **ALPHA, epic="E4"))),
             "에픽 — 읽을 항목이 없는 스펙": ("epic", with_bodies(e1, **{SPEC_PATH: body("# 제목만\n")})),
             "에픽 — 스펙을 열 수 없다": ("epic", with_bodies(e1, **{SPEC_PATH: {"schema": 3, "ok": False, "reason": "읽지 못했다"}}))}
    for name, (start, seed) in cases.items():
        with self.subTest(name):
            rc, out = check(seed, start)
            self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k direction`
Expected: FAIL — `draw_direction.js` 가 없다. 확인하는 법: 구현 전에 `view_roadmap.js` 의 개요에 `direction(` 호출만 먼저 넣고 돌려 「찾을 수 없는 모듈」 로 떨어지는 것을 본다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 로드맵 · 에픽 개요에 방향을 보인다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 9: `graph.js` — 구조 · 흐름 그림의 선과 배치

**AC:** AC11(설계 「테스트할 자리」 의 「그래프 배치」 · `### Deferred to plan` 의 「선이 겹치지 않게 하는 방법」).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/graph.js`
- Test: `plugins/spec-distill/tests/lookout_graph.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_files.py`(순수 모듈 목록에 `graph`)

**Interfaces:**
- Produces(herdr 를 부르지 않는다):
  - `flowEdges(epics) -> [{ from, to }]` — 흐름 그림의 선. 에픽의 `deps` 마다 「의존하는 에픽 → 이 에픽」. 자기 자신 · 그 로드맵에 없는 번호 · 같은 선의 반복은 뺀다. 건너뛰는 선도 뺀다 — 선 a → b 를 빼고도 다른 선들을 따라 a 에서 b 에 닿으면 그 선이다. 다만 b 에서 a 로도 닿으면(둘이 같은 순환 위에 있으면) 빼지 않는다.
  - `structEdges(epics) -> [{ from, to, labels: [string] }]` — 구조 그림의 선. 에픽의 `receives` 줄에 같은 로드맵의 다른 에픽 번호가 낱말로 적혀 있으면(앞뒤가 글자 · 숫자가 아닐 때 — `E1` 은 `E10` 에 맞지 않는다) 「그 에픽 → 이 에픽」, `labels` 는 그 줄들이다. 번호가 적히지 않은 줄은 선이 되지 않는다(설계 `## 미룸` — 「읽히는 것만 그린다」).
  - `layout(ids: [string], edges: [{ from, to }]) -> Layout` — 아래 방법. `ids` 에 없는 끝을 가진 선 · 자기 자신으로 가는 선 · 같은 선의 반복은 버린다. `ids` 가 비면 폭과 높이가 0 이다.
  - `overlaps(layout) -> [[i, j]]` — 서로 다른 선 `i` · `j` 의 같은 방향 조각(가로끼리 · 세로끼리)이 같은 줄 위에서 길이를 가지고 겹치는 쌍. 점 하나에서 만나는 것(가로와 세로가 엇갈리는 것)은 겹침이 아니다.
  - `crossings(layout) -> [[edge, node]]` — 선의 조각이 제 두 끝이 아닌 상자 안을 지나는 쌍.
  - `related(edges, id) -> Set<string>` — `id` 와, 선을 거슬러 닿는 모든 에픽, 선을 따라 닿는 모든 에픽.
  - `BOX = { w: 176, h: 56, gapY: 24, unit: 6, lane: 12, pad: 28 }`.
- 방법 — 선마다 제 자리를 따로 준다.
  1. **순환 끊기**: `ids` 차례로 깊이 우선으로 돌며, 지금 따라가는 길 위의 에픽으로 돌아가는 선을 뒤집어 놓고 `back: true` 를 단다. 그림에서는 본래 방향으로 화살을 그린다.
  2. **칸**: 들어오는 선이 없는 에픽이 0 칸, 그 밖은 앞선 에픽의 칸 가운데 가장 큰 것 + 1. 왼쪽에서 오른쪽으로 놓는다.
  3. **긴 선**: 칸을 둘 이상 건너는 선은 사이 칸마다 보이지 않는 자리 하나를 차지한다 — 그 자리의 높이만큼 상자들이 비켜서, 선이 상자를 가로지르지 않는다.
  4. **칸 안의 차례**: 이웃 칸에 이어진 것들의 평균 자리로 두 번(오른쪽으로 한 번 · 왼쪽으로 한 번) 정렬한다. 같으면 받은 차례.
  5. **드나드는 자리**: 상자의 오른쪽 변에 나가는 선 수만큼, 왼쪽 변에 들어오는 선 수만큼 자리를 나눈다. 자리의 차례는 상대 끝의 세로 차례를 따른다. 나가는 자리는 `unit` 의 짝수 배, 들어오는 자리는 홀수 배 높이에 둔다(상자의 윗변은 `2 × unit` 의 배수) — 나가는 가로 조각과 들어오는 가로 조각이 같은 높이에 놓이지 않는다. 자리가 모자라면 상자의 높이를 늘린다.
  6. **통로**: 칸과 칸 사이의 통로에서 선마다 세로 길을 따로 준다(`lane` 간격). 통로의 폭은 그 통로를 지나는 선 수에 맞춘다. 선은 「나가는 자리 → 가로 → 제 세로 길 → 가로 → 들어오는 자리」 로 간다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
const epic = (id, deps = [], receives = []) => ({ id, deps, receives });
const A = [epic("E1"), epic("E2", ["E1"]), epic("E3", ["E1"]), epic("E4", ["E2", "E3"]), epic("E5", ["E4", "E1"]), epic("E6")];
// 에픽 20 — 한 에픽이 여덟을 기다리고, 칸을 여럿 건너는 선이 있다
const B = Array.from({ length: 20 }, (_, i) => epic("R" + i, i === 0 ? [] : i === 12 ? ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
  : i < 9 ? ["R0"] : ["R" + (i - 1), "R" + (i % 7)]));
const C = [epic("P1", ["P3"]), epic("P2", ["P1", "P2", "P9"]), epic("P3", ["P2"]), epic("P4", ["P3", "P3"])];   // 순환 · 자기 자신 · 없는 번호 · 반복
const pairs = (edges) => edges.map((e) => e.from + ">" + e.to).sort();
const drawn = (epics, edges) => layout(epics.map((e) => e.id), edges);

test("flowEdges: one line per dependency, without self, strangers, repeats and shortcuts", () => {     // Review Focus 2
  assert.deepEqual(pairs(flowEdges(A)), ["E1>E2", "E1>E3", "E2>E4", "E3>E4", "E4>E5"]);        // E1>E5 는 E4 를 거쳐 닿는다
  assert.deepEqual(pairs(flowEdges(C)), ["P1>P2", "P2>P3", "P3>P1", "P3>P4"]);
});

test("structEdges: lines come from the words of what an epic receives", () => {               // 설계 §8 · 미룸
  const got = structEdges([epic("E1"), epic("E10", [], ["E1 의 파일과 E5 가 낸 표", "E1 의 둘째 것", "적힌 번호가 없는 줄", "E10 자신"]),
                           epic("E5", [], ["E10 의 것"]), epic("E2", [], ["없음"])]);
  assert.deepEqual(pairs(got), ["E10>E5", "E1>E10", "E5>E10"]);                                // 글자 차례 — 「0」 이 「>」 보다 앞이다
  assert.deepEqual(got.find((e) => e.from === "E1").labels, ["E1 의 파일과 E5 가 낸 표", "E1 의 둘째 것"]);
  assert.deepEqual(structEdges([epic("E10"), epic("E2", [], ["E1 의 것"])]), []);              // E1 은 E10 이 아니다
});

for (const [name, epics] of [["A", A], ["B", B], ["C", C]]) {
  for (const [kind, edges] of [["흐름", flowEdges(epics)], ["의존 전부", epics.flatMap((e) => e.deps.map((d) => ({ from: d, to: e.id })))]]) {
    test(`layout ${name} · ${kind}: no two lines share a stretch, no line runs through a box`, () => {   // AC11 — 로드맵 셋
      const g = drawn(epics, edges);
      assert.deepEqual(overlaps(g), []);
      assert.deepEqual(crossings(g), []);
      assert.equal(g.nodes.length, epics.length);
      for (const n of g.nodes) assert.ok(n.x >= 0 && n.y >= 0 && n.x + n.w <= g.width && n.y + n.h <= g.height, n.id);
      for (const [i, a] of g.nodes.entries()) for (const b of g.nodes.slice(i + 1))
        assert.ok(a.x + a.w <= b.x || b.x + b.w <= a.x || a.y + a.h <= b.y || b.y + b.h <= a.y, a.id + " 와 " + b.id + " 가 겹친다");
      const at = Object.fromEntries(g.nodes.map((n) => [n.id, n]));
      for (const e of g.edges) {
        const [first, last] = [e.points[0], e.points.at(-1)];
        const [src, dst] = e.back ? [at[e.to], at[e.from]] : [at[e.from], at[e.to]];             // 뒤집어 놓은 선은 그린 방향으로 본다
        assert.equal(first[0], src.x + src.w); assert.ok(first[1] > src.y && first[1] < src.y + src.h);
        assert.equal(last[0], dst.x);          assert.ok(last[1] > dst.y && last[1] < dst.y + dst.h);
        for (let k = 1; k < e.points.length; k++)                                              // 가로 · 세로 조각만
          assert.ok(e.points[k][0] === e.points[k - 1][0] || e.points[k][1] === e.points[k - 1][1]);
      }
    });
  }
}

test("layout puts an epic to the right of what it waits for, and flags the line it had to turn", () => {
  const g = drawn(A, flowEdges(A));
  const x = Object.fromEntries(g.nodes.map((n) => [n.id, n.x]));
  assert.ok(x.E1 < x.E2 && x.E2 < x.E4 && x.E4 < x.E5);
  assert.equal(g.edges.some((e) => e.back), false);
  const c = drawn(C, flowEdges(C));
  assert.equal(c.edges.filter((e) => e.back).length, 1);                                       // 순환 하나에 뒤집은 선 하나
  assert.equal(c.edges.length, 4);
  assert.deepEqual(layout([], []), { width: 0, height: 0, nodes: [], edges: [] });
  assert.equal(layout(["E1"], [{ from: "E1", to: "E9" }]).edges.length, 0);                    // 없는 끝
});

test("overlaps and crossings notice a bad drawing", () => {                                    // 양성 대조 — 재는 함수가 잡는가
  const nodes = [{ id: "a", x: 0, y: 0, w: 10, h: 10 }, { id: "b", x: 100, y: 0, w: 10, h: 10 }, { id: "m", x: 40, y: 0, w: 10, h: 10 }];
  const bad = { width: 200, height: 50, nodes, edges: [
    { from: "a", to: "b", back: false, points: [[10, 5], [100, 5]] },                          // m 을 가로지른다
    { from: "a", to: "b", back: false, points: [[10, 5], [60, 5], [60, 8], [100, 8]] },        // 앞 선과 y=5 에서 겹친다
    { from: "a", to: "b", back: false, points: [[10, 20], [60, 20], [60, 30], [100, 30]] }] }; // x=60 세로 — 둘째와 y 가 닿지 않는다
  assert.deepEqual(overlaps(bad), [[0, 1]]);
  assert.deepEqual(crossings(bad).map(([e, n]) => [e, n]), [[0, "m"], [1, "m"]]);
  const touch = { ...bad, edges: [{ from: "a", to: "b", back: false, points: [[10, 5], [30, 5]] }, { from: "a", to: "b", back: false, points: [[30, 5], [30, 40]] }] };
  assert.deepEqual(overlaps(touch), []);                                                       // 점 하나에서 만나는 것은 겹침이 아니다
});

test("related: everything upstream and downstream of an epic", () => {
  assert.deepEqual([...related(flowEdges(A), "E2")].sort(), ["E1", "E2", "E4", "E5"]);
  assert.deepEqual([...related(flowEdges(A), "E6")], ["E6"]);
  assert.deepEqual([...related(flowEdges(C), "P4")].sort(), ["P1", "P2", "P3", "P4"]);         // 순환에서도 끝난다
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_graph.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다** — 위 「방법」 여섯 걸음.

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_graph.test.mjs`
Expected: PASS. 그다음 겹침 시험이 이빨이 있는지 한 번 본다: 걸음 6 의 세로 길을 선마다가 아니라 통로마다 하나로 바꾸면(커밋하지 않는다) 「layout B」 시험이 FAIL 인지 확인하고 되돌린다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/graph.js plugins/spec-distill/tests/lookout_graph.test.mjs plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 구조 · 흐름 그림의 배치 — 선이 같은 줄에서 겹치지 않는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 10: 로드맵 › 개요 — 그림 그리기와 나머지 절

**AC:** AC10(로드맵 › 개요) · AC11 의 화면 몫 · 사용자 결정 B55 · B56.

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/draw_graph.js`
- Modify: `plugins/spec-distill/herdr/lookout/view_roadmap.js` · `main.js` · `ui.js` · `view_home.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: Task 9 의 `flowEdges` · `structEdges` · `layout` · `related`, 계획 2 의 `stageBar` · `stageColor` · `columnOf` · `conductorGone` · `prChip(t, id, pr, now)` · `link` · `statusDot` · `section`, Task 3 의 `issues_unread`.
- Produces: `main.js` 의 `view.hot(key) -> string | null` · `view.setHot(key, id | null, cx)` — 그림마다 지금 올려 둔 에픽 번호.
- Produces: `ui.js` 의 `stageLegend(t, counts)` · `stageBarOf(t, counts)` — 홈의 단계 막대와 범례다. `view_home.js` 안의 두 함수를 글자 그대로 옮기고 홈이 들여다 쓴다. 단계 색 `stageColor` 는 이미 `ui.js` 에 있다.
- Produces: `ui.js` 의 `sessionLine(t, view, id, session) -> 요소` — 짧은 세션 줄(결정 B56): 상태 점과 상태 글(`W.status`, 모르면 `W.statusUnknown`) · 이름 · 역할(`W.role`, 없으면 뺀다) · 모델(없으면 `W.cannotTell`). 브랜치 이름으로 이은 세션(`guessed`)이면 끝에 `W.guessed`. 줄을 누르면 `view.jump(session.address)`(설계 §8). 「미리보기」 는 두지 않는다. 세션 화면의 표(`view_sessions.js`)는 건드리지 않는다.
- Produces: `ui.js` 의 `githubUnknown(t, state, repo) -> 요소 | 요소[]` — 답을 받지 못해 비어 있는 이슈 · PR 자리에 보일 글. 홈의 GitHub 칸과 같은 차례로 고른다: 아직 묻지 못했으면 `W.githubChecking`, 그 레포의 GitHub 사유가 있으면 사유마다 `W.githubFailed` 또는 `W.githubPartly`, 그 밖에는 `W.cannotTell`.
- Produces: `draw_graph.js` 의 `graph(t, view, key, g: Layout, boxes: Map<번호, { title, stage, column }>, { onOpen, pin }) -> 요소`
  - 크기가 `g.width` × `g.height` 인 판 위에 상자를 제자리에 놓고(`absolute` · `left` · `top` · `w` · `h`), 그 위에 선을 그린다 — `PathBuilder.stroke(1.5)` 에 `move_to` · `line_to` 로 `points` 를 잇고 `globalThis.window.paint_path` 로 그린다. 선 끝에 화살촉을 그린다(`back` 인 선은 처음 점 쪽에). 판이 화면보다 넓으면 가로로 민다.
  - 상자: 에픽 번호와 제목 · 단계 낱말, 왼쪽 띠는 `stageColor(t, column)`. 누르면 `onOpen(번호)`, 올리면(`on_hover`) `view.setHot(key, 번호)`.
  - 올려 둔 에픽(`view.hot(key)`, 없으면 `pin`)이 있으면 `related` 에 든 상자와 그 사이의 선만 또렷하고 나머지는 흐리다.
  - 상자가 없으면 아무것도 그리지 않는다.
- 동작 — 로드맵 › 개요는 위에서부터:
  1. **지휘 세션**: `conductor_session` 과 `record` 번호가 같은 세션을 `sessionLine` 으로. 적혀 있는데 없으면 계획 2 의 「지휘하던 세션이 지금은 없습니다」(`conductorGone`), 적혀 있지 않으면 「지휘 세션이 없습니다」.
  2. **방향**(Task 8).
  3. **에픽 진행**: `stageBar([roadmap])` 의 수로 `stageBarOf` 와 `stageLegend`.
  4. **구조 그림 — 에픽이 넘기고 받는 것**: `structEdges` 에 선이 하나라도 있으면 `layout(에픽 번호 전부, 그 선)` 을 `graph` 로. 올려 둔 에픽이 있으면 그림 아래에 그 에픽에 닿는 선마다 「`<from>` → `<to>`」 와 그 줄들(`labels`)을 보인다. 선이 없으면 「넘기고 받는 것이 문서에 적혀 있지 않습니다」.
  5. **흐름 그림 — 먼저 끝나야 하는 에픽**: `layout(에픽 번호 전부, flowEdges)` 를 `graph` 로.
  6. **이 로드맵의 세션**: `view.sessions` 가운데 머신 · 레포가 같고 `roadmap` 이 이 로드맵인 것을 `sessionLine` 으로.
  7. **이슈와 PR**: `roadmap.issues` 마다 번호 · 제목 · 상태를 `link` 로. 에픽들의 `prs` 를 번호 차례로 — 레포의 GitHub 칸(`repo.github.prs`)에 같은 번호가 있으면 `prChip(…, view.now)`, 없으면 번호와 상태만 `link` 로(주소가 없으면 글로. 상태가 `unknown` 이면 `W.cannotTell`). 이슈가 비었고 `roadmap.issues_unread` 면 이슈 자리에 `githubUnknown`(결정 B55). 「연결된 이슈와 PR 이 없습니다」 는 이슈도 PR 도 없고 `issues_unread` 도 아니며 `prs_unread` 인 에픽도 없을 때만 — 어느 에픽이 `prs_unread` 라서 비었으면 `githubUnknown` 이다.
  - 두 그림의 `onOpen` 은 `go({ view: "epic", at, tab: "overview", doc: null })` 다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_roadmap_overview(self):                    # AC10 · AC11
    beta = dict(machine="", common="/work/beta/.git", roadmap="2026-10-10-beta")
    cases = {"알파 — 선 · 건너뛰는 선 · 지휘 세션": with_bodies(opened(FIXTURE, **ALPHA)),
             "베타 — 지휘 세션이 사라짐 · 구조 그림에 선이 없다": opened(FIXTURE, **beta),
             "다른 머신의 로드맵 — 지휘 세션이 없다": opened(FIXTURE, machine="lab", common="/srv/gamma/.git", roadmap="2026-12-10-gamma"),
             "의존이 서로를 가리킨다": opened(only(FIXTURE, cycle=True), **ALPHA),          # Review Focus 2
             "에픽이 하나도 없다": opened(only(FIXTURE, no_epics=True), **ALPHA),
             "세션이 없다": opened(only(FIXTURE, sessions=0), **ALPHA),
             "이슈의 답을 다 받은 적이 없다": opened(only(FIXTURE, issues_unread=True), **ALPHA),     # B55
             "GitHub 을 읽지 못했다": opened(only(FIXTURE, github="failed"), **ALPHA)}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "roadmap")
            self.assertEqual(rc, 0, out)
```

`only` 에 더하는 것: `cycle=True` 는 첫 로드맵의 `E1` 에 `deps: ["E8", "E1", "E99"]` 를 준다 · `no_epics=True` 는 첫 로드맵의 `epics` 를 비운다 · `issues_unread=True` 는 첫 로드맵의 `issues` 를 비우고 `issues_read` 를 false 로 하며 에픽들의 `prs` 를 비운다. `sessions=0` · `github="failed"` · `docs=False` 는 계획 2 의 것이다.

「없다」 는 글이 잘못 나오는지는 `poison_words` 로 본다 — 그 글을 그리면 점검이 터진다. `noLinks` 는 「연결된 이슈와 PR 이 없습니다」 의 `W` 열쇠다.

```python
def test_unknown_issues_are_not_reported_as_none(self):   # 결정 B55
    unread = opened(only(FIXTURE, issues_unread=True), **ALPHA)
    self.assertEqual(check(unread, "roadmap", poison_words=("noLinks",))[0], 0)
    empty = _copy.deepcopy(unread)                          # 짝 — 답을 다 받았는데 비었으면 그 글을 그린다
    road = empty["docs"][""]["repos"][0]["roadmaps"][0]
    road["issues_read"] = True
    for epic in road["epics"]:
        epic["prs_read"] = True
    self.assertNotEqual(check(empty, "roadmap", poison_words=("noLinks",))[0], 0)
```

`lookout_views.test.mjs`:

```js
test("a short session line goes to its terminal and has nothing else to press", () => {      // 결정 B56
  const { view, calls } = viewOf(FIXTURE);
  assert.ok(view.sessions.some((s) => s.guessed === true) && view.sessions.some((s) => s.record?.last_line));   // 전제
  for (const s of view.sessions) {
    calls.length = 0;
    const root = sessionLine(THEME, view, "line", s);
    press(byId(root, "line"));
    assert.deepEqual(calls, [["jump", s.address]]);
    assert.equal([...walk(root)].filter((n) => n.click !== null).length, 1);
    const texts = textsOf([...walk(root)][0]);
    assert.ok(texts.some((x) => x.includes(s.name)));
    assert.ok(texts.some((x) => x.includes(s.record?.model ?? W.cannotTell)));
    assert.equal(texts.includes(W.guessed), s.guessed === true);
    if (s.record?.last_line) assert.ok(!texts.some((x) => x.includes(s.record.last_line)));
  }
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k roadmap_overview`
Expected: FAIL — `view_roadmap.js` 에 `graph(` 호출을 먼저 넣으면 「찾을 수 없는 모듈」 로 떨어진다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS — 단계 막대와 범례를 옮긴 뒤에도 계획 2 의 홈 점검이 통과한다. `node --test plugins/spec-distill/tests/lookout_*.test.mjs` 도 PASS 다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 로드맵 개요 — 구조 그림 · 흐름 그림 · 세션 · 이슈와 PR" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 11: `timeline.js` — 간트의 줄 · 조각 · 눈금

**AC:** AC12 · AC25 의 화면 몫 · 결정 B35(설계 「테스트할 자리」 의 「시간축 계산」).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/timeline.js`
- Test: `plugins/spec-distill/tests/lookout_timeline.test.mjs` · `plugins/spec-distill/tests/test_lookout_mod_files.py`(순수 모듈 목록에 `timeline`)

**Interfaces:**
- Consumes: 계획 2 의 `columnOf(stage)` · `mergeCount(epic, cut)`.
- Produces(herdr 를 부르지 않는다):
  - `rowsOf(roadmap, { at, cut }) -> GanttRow[]` — 에픽마다 한 줄, 받은 차례. `at` 은 그 머신의 자료를 받은 때(ms), `cut` 은 `mergeCount` 에 넘기는 값이다. 레포의 GitHub 칸은 읽지 않는다 — 간트에 드는 PR 은 수집기가 에픽에 귀속한 것(`epic.prs`)뿐이다(AC25).
  - `spanOf(rows) -> { from, to } | null` — 조각 · 점 · 끝 표지 · PR 줄의 가장 이른 때와 가장 늦은 때. 그릴 것이 없으면 null. 길이가 하루보다 짧으면 끝을 늘려 하루로 한다.
  - `ticksOf(span, width: number) -> [{ at, month, day }]` — 눈금. 그 지역 시각의 자정에 놓고, 간격은 1 · 2 · 7 · 14 · 30일 가운데 눈금 사이가 64 이상(화면 단위)이 되는 가장 작은 것이고, 30일로도 모자라면 30일을 두 배씩 늘린다.
  - `xOf(span, at, width) -> number` — 0 에서 `width` 사이.
  - `ZOOMS = [0.5, 1, 2, 4]`.
- 조각을 정하는 법(설계 §8). 시각은 글(ISO 8601)이다 — 날짜로 읽을 수 없으면 없는 것으로 친다. 끝이 시작보다 앞인 조각은 내지 않는다.

| 값 | 정하는 법 |
|---|---|
| 스펙 쓴 때 · 승인한 때 | `spec.first_commit_at` · `spec.approved_at` |
| 계획 쓴 때 | `plans[].first_commit_at` 가운데 가장 이른 것 |
| `design` 조각 | 스펙 쓴 때 → 승인한 때. 둘 다 있어야 한다 |
| `dot` | 승인한 때가 없고 스펙 쓴 때만 있으면 그 시각(「스펙을 쓴 때만 짧게」) |
| `plan` 조각 | 승인한 때 → 계획 쓴 때. 둘 다 있어야 한다 |
| `build` 조각의 시작 | 계획 쓴 때, 없으면 `prs[].opened_at` 가운데 가장 이른 것. 둘 다 없으면 조각이 없다 |
| `build` 조각의 끝 | 완료 칸의 에픽: `prs[].merged_at` 가운데 가장 늦은 것, 하나도 읽지 못했으면 `at`. 그 밖: `at` |
| `strength` | `mergeCount` 의 `merged / total`. 1 을 넘으면 1(결정 B35 — 넘으면 꽉 찬 것). `mergeCount` 가 null 이거나 `merged` 가 null(모름 — 결정 B48)이면 0 |
| `end` | 완료 칸의 에픽이고 머지 시각을 하나라도 읽었으면 가장 늦은 머지 시각, 아니면 null |
| `state` | 완료 칸: `end` 가 있으면 `{ kind: "done", days }` — 가장 이른 기록부터 `end` 까지를 날로 올림(적어도 1), 없으면 `{ kind: "done-unknown" }`. 구현 칸: `{ kind: "build", count: mergeCount 가 준 그대로 }`(null 일 수도, `merged` 가 null 일 수도 있다). 대기 칸이고, 그 로드맵에 있는 의존(자기 자신은 뺀다) 가운데 완료 칸에 있지 않은 것이 있으면 `{ kind: "wait", after: [그 번호들] }` — 흐름 그림이 긋는 의존과 같은 것만 센다. 그 밖: `{ kind: "other" }` |
| PR 줄 | `epic.prs` 마다. `url` 은 자료의 것 그대로(그릴 때 `link` 가 거른다). `from` 은 `opened_at`. `to` 는 머지됐으면 `merged_at`, 열려 있으면 `at`, 그 밖(닫힘 · 알 수 없음)은 `from`. `from` 이나 `to` 를 읽지 못했거나 `to` 가 `from` 보다 앞이면 둘 다 null 이다(막대 없이 번호와 상태만) |

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```js
const D = (day, hour = 0) => new Date(Date.UTC(2026, 0, day, hour)).toISOString();     // 2026-01-<day>
const ms = (day, hour = 0) => Date.UTC(2026, 0, day, hour);
const AT = ms(20);
const pr = (number, state, opened, merged = null, url = null) => ({ number, state, opened_at: opened, merged_at: merged, url, branch: "b" });
const epic = (over = {}) => ({ id: "E1", title: "가", stage: "구현 중", deps: [], merged: 0, total: 0, spec: null, plans: [], prs: [], ...over });
const row = (over, opts = {}) => rowsOf({ epics: [epic(over)] }, { at: AT, cut: false, ...opts })[0];
const bars = (r) => r.bars.map((b) => [b.kind, b.from, b.to]);

test("the four pieces: design, plan, build and the end mark", () => {                          // AC12
  const r = row({ stage: "머지됨", merged: 2, total: 2, spec: { path: "s", first_commit_at: D(1), approved_at: D(3) },
                  plans: [{ path: "p2", first_commit_at: D(6) }, { path: "p1", first_commit_at: D(5) }],
                  prs: [pr(7, "merged", D(6), D(9), "https://github.com/o/r/pull/7"), pr(8, "merged", D(8), D(11))] });
  assert.deepEqual(bars(r), [["design", ms(1), ms(3)], ["plan", ms(3), ms(5)], ["build", ms(5), ms(11)]]);
  assert.equal(r.end, ms(11));
  assert.deepEqual(r.state, { kind: "done", days: 10 });
  assert.equal(r.bars[2].strength, 1);
  assert.deepEqual(r.prs, [{ number: 7, state: "merged", from: ms(6), to: ms(9), url: "https://github.com/o/r/pull/7" },
                           { number: 8, state: "merged", from: ms(8), to: ms(11), url: null }]);
});

test("a period without a record is not drawn", () => {                                         // AC12 — 기록에 없는 기간
  assert.deepEqual([bars(row({ spec: { path: "s", first_commit_at: D(1), approved_at: null } })), row({ spec: { path: "s", first_commit_at: D(1), approved_at: null } }).dot],
    [[], ms(1)]);                                                                              // 승인 기록이 없으면 점 하나
  const gap = row({ spec: { path: "s", first_commit_at: D(1), approved_at: D(3) }, prs: [pr(7, "open", D(9))] });
  assert.deepEqual(bars(gap), [["design", ms(1), ms(3)], ["build", ms(9), AT]]);               // 계획 문서가 없다 → 계획 조각이 없고 사이는 비어 있다
  assert.deepEqual([bars(row({})), row({}).dot, row({}).end], [[], null, null]);               // 기록이 하나도 없는 에픽
  assert.deepEqual(bars(row({ plans: [{ path: "p", first_commit_at: D(4) }] })), [["build", ms(4), AT]]);
});

test("build reaches the last check while it runs, and the last merge once done", () => {       // 설계 §8
  const running = row({ stage: "일부 머지 1/3", merged: 1, total: 3, plans: [{ path: "p", first_commit_at: D(2) }], prs: [pr(7, "merged", D(3), D(4)), pr(8, "open", D(5))] });
  assert.deepEqual([bars(running), running.end, running.state.kind], [[["build", ms(2), AT]], null, "build"]);
  assert.ok(Math.abs(running.bars[0].strength - 1 / 3) < 1e-9);
  assert.deepEqual(running.prs.map((p) => p.to), [ms(4), AT]);
  const unknown = row({ stage: "머지됨", merged: 1, total: 1, plans: [{ path: "p", first_commit_at: D(2) }], prs: [pr(7, "merged", null, null)] });
  assert.deepEqual([bars(unknown), unknown.end, unknown.state], [[["build", ms(2), AT]], null, { kind: "done-unknown" }]);   // 끝 표지 없이 마지막 확인까지
  assert.deepEqual(unknown.prs, [{ number: 7, state: "merged", from: null, to: null, url: null }]);
  const ended = row({ stage: "끝남" });
  assert.deepEqual([bars(ended), ended.state], [[], { kind: "done-unknown" }]);
});

test("strength follows the merge count and is full when the count runs over", () => {          // 결정 B35
  const p = { plans: [{ path: "p", first_commit_at: D(2) }] };
  assert.equal(row({ ...p, merged: 3, total: 2 }).bars[0].strength, 1);
  assert.equal(row({ ...p, merged: 0, total: 4 }).bars[0].strength, 0);
  assert.equal(row({ ...p, merged: 0, total: 0 }).bars[0].strength, 0);                        // 머지 수를 보이지 않는 에픽
  assert.equal(row({ ...p, merged: 1, total: 2 }, { cut: true }).state.count.atLeast, true);   // 「이상」 은 mergeCount 가 정한 그대로
  const unread = row({ ...p, prs_unread: true, merged: 0, total: 2 });                          // 결정 B48 — 0 은 모르는 것이다
  assert.deepEqual([unread.bars[0].strength, unread.state.count.merged, unread.state.count.total], [0, null, 2]);
});

test("the state line: waiting names what it waits for", () => {
  const got = rowsOf({ epics: [epic({ id: "E1", stage: "머지됨" }), epic({ id: "E2", stage: "구현 중" }),
                               epic({ id: "E3", stage: "대기", deps: ["E1", "E2", "E9", "E3"] }), epic({ id: "E4", stage: "대기", deps: ["E9", "E4"] }),
                               epic({ id: "E5", stage: "설계 중" }), epic({ id: "E6", stage: "알 수 없음" })] }, { at: AT, cut: false });
  assert.deepEqual(got.map((r) => r.state.kind), ["done-unknown", "build", "wait", "other", "other", "other"]);
  assert.deepEqual(got[2].state.after, ["E2"]);                                                // 끝난 E1 · 로드맵에 없는 E9 · 자기 자신은 빠진다(흐름 그림과 같다)
  assert.deepEqual(got.map((r) => r.column), ["done", "build", "wait", "wait", "design", null]);
});

test("reversed or unreadable times drop that piece only", () => {                              // Review Focus 3
  const r = row({ stage: "머지됨", merged: 1, total: 1, spec: { path: "s", first_commit_at: D(5), approved_at: D(3) },   // 승인이 스펙보다 앞
                  plans: [{ path: "p", first_commit_at: "어제쯤" }, { path: "q", first_commit_at: D(4) }],
                  prs: [pr(7, "merged", D(9), D(8)), pr(8, "closed", D(6)), pr(9, "unknown", "x")] });
  assert.deepEqual(bars(r), [["plan", ms(3), ms(4)], ["build", ms(4), ms(8)]]);
  for (const b of r.bars) assert.ok(b.to >= b.from);
  assert.deepEqual(r.prs, [{ number: 7, state: "merged", from: null, to: null, url: null }, { number: 8, state: "closed", from: ms(6), to: ms(6), url: null },
                           { number: 9, state: "unknown", from: null, to: null, url: null }]);
  const late = row({ plans: [{ path: "p", first_commit_at: D(25) }] });                        // 받은 때보다 뒤에 쓴 계획
  assert.deepEqual(bars(late), []);
});

test("spanOf, xOf and ticksOf", () => {
  const rows = rowsOf({ epics: [epic({ spec: { path: "s", first_commit_at: D(1), approved_at: D(3) } }), epic({ id: "E2", prs: [pr(7, "open", D(10))] })] }, { at: AT, cut: false });
  const span = spanOf(rows);
  assert.deepEqual(span, { from: ms(1), to: AT });
  assert.equal(spanOf(rowsOf({ epics: [epic()] }, { at: AT, cut: false })), null);
  assert.equal(spanOf([{ bars: [], dot: ms(1), end: null, prs: [] }]).to - ms(1), 86400000);   // 점 하나뿐이면 하루
  assert.deepEqual([xOf(span, ms(1), 950), xOf(span, AT, 950), xOf(span, ms(1) - 5, 950)], [0, 950, 0]);
  for (const width of [300, 950, 3800]) {
    const ticks = ticksOf(span, width);
    assert.ok(ticks.length >= 1 && ticks.every((t) => t.at >= span.from && t.at <= span.to));
    assert.ok(ticks.every((t) => new Date(t.at).getHours() === 0 && t.day === new Date(t.at).getDate() && t.month === new Date(t.at).getMonth() + 1));
    for (let i = 1; i < ticks.length; i++) assert.ok(xOf(span, ticks[i].at, width) - xOf(span, ticks[i - 1].at, width) >= 64);
  }
  assert.ok(ticksOf(span, 3800).length > ticksOf(span, 300).length);                           // 넓히면 눈금이 는다
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_timeline.test.mjs`
Expected: FAIL — 모듈을 찾지 못한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `node --test plugins/spec-distill/tests/lookout_timeline.test.mjs` 와, 지역 시각이 다른 곳에서도 서는지 `TZ=Pacific/Auckland node --test plugins/spec-distill/tests/lookout_timeline.test.mjs`
Expected: 둘 다 PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout/timeline.js plugins/spec-distill/tests/lookout_timeline.test.mjs plugins/spec-distill/tests/test_lookout_mod_files.py
git commit -m "feat(spec-distill): Lookout 간트의 조각 — 설계 · 계획 · 구현 · 완료, 기록 없는 기간은 비운다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 12: 로드맵 › 타임라인 — 간트 그리기

**AC:** AC10(로드맵 › 타임라인) · AC12 의 화면 몫(범례).

**Files:**
- Create: `plugins/spec-distill/herdr/lookout/draw_gantt.js`
- Modify: `plugins/spec-distill/herdr/lookout/view_roadmap.js` · `main.js` · `words.js` · `icons/*.svg`(확대 · 축소)
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: Task 11 의 `rowsOf` · `spanOf` · `ticksOf` · `xOf` · `ZOOMS`, Task 10 의 `stageColor`, 계획 2 의 `link` · `mergeText`.
- Produces: `main.js` 의 `view.zoom`(`ZOOMS` 가운데 하나, 처음은 1) · `view.setZoom(z, cx)`.
- Produces: `draw_gantt.js` 의 `gantt(t, view, rows: GanttRow[], { at, onOpen }) -> 요소`
  - 위: 범례(설계 · 계획 · 구현 · 완료 · PR — 조각과 같은 색)와 「축소」 · 「확대」 버튼(`ZOOMS` 의 앞 · 뒤 값으로. 끝 값에서는 그 버튼이 꺼진다).
  - 세 칸: 왼쪽에 에픽 번호와 제목(누르면 `onOpen(번호)`), 가운데에 시간 칸, 오른쪽에 상태 글. 시간 칸의 폭은 「기준 폭 960 × `view.zoom`」 이고 넘치면 가로로 민다 — 왼쪽 · 오른쪽 칸은 그대로 있다.
  - 시간 칸: 맨 위에 눈금(`ticksOf` — 「월/일」)과 세로 금, `at` 자리에 「오늘」 금. 에픽 줄에 조각을 `xOf` 자리에 놓는다 — `design` · `plan` 은 그 칸의 색, `build` 는 구현 칸의 색을 `strength` 만큼 진하게(0 이어도 테두리는 보인다), `dot` 은 설계 색의 작은 점(설계의 「스펙을 쓴 때만 짧게 그린다」), `end` 는 완료 색의 끝 표지. 에픽 줄 아래에 PR 마다 한 줄 — `from` 이 있으면 가는 막대(`from` 과 `to` 가 같으면 점), 왼쪽 칸에 「#번호 상태」 를 계획 2 의 `link(t, id, 글, pr.url)` 로(설계 §8 「PR · 이슈 표지는 GitHub 링크다」 — 주소가 없거나 GitHub 주소가 아니면 글로 보인다).
  - 상태 글: 「화면 글 목록」 의 다섯 꼴 — 단계 낱말은 `row.stage` 그대로. 구현 칸의 머지 수는 `mergeText(row.state.count)` 의 글이고(「PR 머지 수 모름」 도 여기서 나온다), null 이면 단계 낱말만 보인다.
  - `spanOf(rows)` 가 null 이면 「날짜 기록이 있는 에픽이 없습니다」 를 보이고, 에픽 번호 · 제목 · 상태 글의 줄은 그대로 보인다.
- 동작 — 로드맵 › 타임라인: `gantt(t, view, rowsOf(roadmap, { at: state.at, cut }), …)`. `cut` 은 계획 2 의 보드가 `mergeCount` 에 넘기는 것과 같은 값이다(`state.github_notes?.[repo.common]` 에 사유가 있는가 — Task 4). `onOpen` 은 에픽 화면으로 간다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_roadmap_timeline(self):                    # AC10 · AC12
    at = dict(ALPHA, tab="timeline")
    cases = {"조각 넷 · 일부 머지 · 끝난 때 모름 · PR 줄": opened(FIXTURE, **at),
             "날짜 기록이 하나도 없다": opened(FIXTURE, machine="lab", common="/srv/gamma/.git", roadmap="2026-12-10-gamma", tab="timeline"),
             "에픽이 하나도 없다": opened(only(FIXTURE, no_epics=True), **at),
             "읽을 수 없는 날짜 · 뒤바뀐 날짜": opened(only(FIXTURE, bad_times=True), **at),          # Review Focus 3
             "받은 때가 없다(수집 전)": opened(only(FIXTURE, docs=False), **at)}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "roadmap")
            self.assertEqual(rc, 0, out)
```

`only(…, bad_times=True)` 는 첫 로드맵 `E1` 의 스펙 시각 둘을 맞바꾸고 `E7` 의 첫 PR 의 `opened_at` 을 `"어제"` 로 바꾼다. 픽스처의 `E1` 에는 스펙 시각 둘 · 계획 시각 · 머지된 PR 의 두 시각이 모두 있어야 하고(Task 4 에서 채운다), `E8` 은 머지됐는데 시각이 없다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k roadmap_timeline`
Expected: FAIL — `gantt(` 호출을 먼저 넣으면 「찾을 수 없는 모듈」 로 떨어진다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 로드맵 타임라인 — 간트와 범례 · 확대와 축소" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 13: 로드맵 › 보드 · team 형식 로드맵의 목록

**AC:** AC10(로드맵 › 보드 · 설계 §8 의 team 형식 줄).

**Files:**
- Modify: `plugins/spec-distill/herdr/lookout/view_board.js` · `view_roadmap.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: 계획 2 의 `lanes(states, list)` 와 `view_board.js` 의 내보내지 않는 `lane(t, key, it)`(줄 머리 · 칸 다섯 · 칸 밖의 에픽).
- Produces: `view_board.js` 가 `lane(t, view, key, it, { head }) -> 요소` 를 내보낸다 — 지금의 `lane(t, key, it)` 에 `view`(Task 15 의 카드 누르기가 쓴다)와 `head` 를 더한 것이다. `key` 는 지금처럼 `<머신>|<common>`, `it` 은 `lanes` 가 준 한 줄이다. `head` 가 거짓이면 로드맵 이름 줄을 그리지 않는다. 전체 보드의 `render` 는 이 함수를 부른다 — 보이는 것은 그대로다.
- 동작
  - 로드맵 › 보드: `lanes(view.states, view.sessions)` 가운데 머신 · 레포(`common`) · 로드맵(`key`)이 같은 한 줄을 `lane(…, { head: false })` 로.
  - team 형식 로드맵(`layout` 이 `team`)을 열면 탭 줄을 그리지 않는다. 머리 아래에 「team 형식 로드맵은 에픽 목록만 볼 수 있습니다」 와, 블록마다 한 줄 — 번호 · 제목 · 단계 글(수집기가 준 그대로) · 사유(`reason`, 있을 때). 줄은 누를 수 없다. `route.tab` 이 무엇이든 같다.
  - 길이 team 형식 로드맵의 에픽을 가리키면(`view: "epic"` — 옆줄에서는 갈 수 없고, 점검 자료나 형식이 바뀐 로드맵에서만 생긴다) 에픽 화면 대신 그 로드맵의 이 목록을 그린다. 전체 보드와 로드맵 보드에서도 team 형식 로드맵의 줄은 팝업을 열지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_roadmap_board_and_team_list(self):         # AC10 · 설계 §8
    team = dict(ALPHA, roadmap="2026-12-01-alpha-team")
    cases = {"로드맵 보드": opened(FIXTURE, **ALPHA, tab="board"),
             "로드맵 보드 — 세션이 없다": opened(only(FIXTURE, sessions=0), **ALPHA, tab="board"),
             "로드맵 보드 — 에픽이 없다": opened(only(FIXTURE, no_epics=True), **ALPHA, tab="board"),
             "team 형식 — 목록": opened(FIXTURE, **team),
             "team 형식 — 다른 탭으로 열어도 목록": opened(FIXTURE, **team, tab="timeline")}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "roadmap")
            self.assertEqual(rc, 0, out)
    for start in ("epic", "popup"):                  # team 형식 로드맵의 에픽을 가리키는 길 — 에픽 화면도 팝업도 열지 않는다
        with self.subTest(start):
            rc, out = check(opened(FIXTURE, **team, epic="T1"), start)
            self.assertEqual(rc, 0, out)
    rc, out = check(FIXTURE, "board")                # 인자를 더한 뒤에도 전체 보드가 그려진다
    self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k board_and_team`
Expected: FAIL — `view_roadmap.js` 에 `lane` import 를 먼저 넣으면 「내보내지 않는 이름」 으로 떨어진다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 로드맵 보드와 team 형식 로드맵의 목록" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 14: 에픽 화면 — 개요 · 계획 · 세션

**AC:** AC10(에픽 › 개요 · 스펙 · 계획 · 세션) · AC24 의 화면 몫(계획 본문).

**Files:**
- Modify: `plugins/spec-distill/herdr/lookout/view_epic.js` · `words.js`
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: Task 7 의 `docView`, Task 8 의 `overview` · `direction` · `fold`, Task 9 · 10 의 `flowEdges` · `layout` · `graph`, Task 10 의 `sessionLine` · `githubUnknown`, Task 5 의 `requestOf`, 계획 2 의 `mergeCount` · `mergeText` · `prChip(t, id, pr, now)` · `link`.
- Produces: `view_epic.js` 의 `overview(t, view, found, id)` 가 아래 일곱 절을 모두 그린다(Task 15 의 팝업이 같은 것을 쓴다).
  1. **방향**(Task 8).
  2. **로드맵에서의 자리**: 그 로드맵의 흐름 그림(`layout(에픽 번호 전부, flowEdges)`)을 `graph` 로 — `pin` 이 이 에픽이라 이 에픽과 앞뒤로 이어진 것만 또렷하다. 상자를 누르면 그 에픽으로 간다.
  3. **진행 순서**: 가로로 이어진 상자 — 스펙(쓴 날 · 승인한 날, 없으면 「아직 없음」) → 계획 `<n>`개 · 태스크 `<n>`개(모든 계획의 태스크 수의 합, 계획이 없으면 「아직 없음」) → PR 마다 하나(#번호 · 상태 — 계획 2 의 `link` 로 GitHub 링크) → 머지 수(`mergeText(mergeCount(epic, cut))` 의 글 전체. null 이면 이 상자가 없다). 태스크는 수로만 보인다(§8).
  4. **받는 것** · 5. **넘기는 것**: `receives` · `gives` 의 줄을 글자 그대로(마크다운으로 풀지 않는다). 없으면 「적힌 것이 없습니다」.
  6. **아키텍처**: 「이 스펙에는 그림이 없습니다. 스펙에 그림이 실리면 이 자리에 보입니다」.
  7. **맡은 세션**: `view.sessions` 가운데 머신 · 레포가 같고 `roadmap` · `epic_id` 가 이 에픽인 것을 `sessionLine` 으로.
- 동작
  - 에픽 › 계획: 계획마다 접는 줄(Task 8 의 `fold`) — 파일 이름 · 태스크 수 · 쓴 날. 펴면(`view.isOpen("plan:" + path)`) 태스크 목록(「Task n 제목」). 고른 계획(`route.doc`, 없으면 첫 계획)은 표시가 다르고, 다른 계획에는 「본문 보기」 — 누르면 `go({ …route, doc: 그 경로 })`. 그 아래에 고른 계획의 `docView`. `route.doc` 이 그 에픽의 계획 목록에 없으면 본문 자리에 「이 계획을 찾을 수 없습니다」 를 보인다(접는 줄은 그대로 보이고, 본문을 청하지 않는다). 계획이 없으면 「아직 계획이 없습니다」.
  - 에픽 › 세션: 맡은 세션(`sessionLine`) · 「이 단계로 본 근거」(`epic.reason`, 없으면 「적힌 근거가 없습니다」) · 브랜치(`branches` 마다 이름과 끝 커밋 앞 8자, 끝 커밋이 없으면 「아직 없음」) · PR(`epic.prs` 마다 — 레포의 GitHub 칸에 같은 번호가 있으면 `prChip(…, view.now)`, 없으면 번호와 상태를 `link` 로. PR 이 없으면 「이 에픽에 연결된 PR 이 없습니다」, 다만 `prs_unread` 면 `githubUnknown`).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_epic_screens(self):                        # AC10 · AC24
    def at(epic, tab, **more):
        return with_bodies(opened(FIXTURE, **ALPHA, epic=epic, tab=tab, **more))
    cases = {"개요 — 스펙 · 계획 둘 · 머지됨": at("E1", "overview"),
             "개요 — 받는 것과 넘기는 것 · 맡은 세션": at("E2", "overview"),
             "개요 — 스펙 전": at("E3", "overview"),
             "개요 — 아무 기록도 없다": at("E6", "overview"),
             "개요 — 머지 수가 넘는다": at("E8", "overview"),
             "개요 — 의존이 서로를 가리킨다": with_bodies(opened(only(FIXTURE, cycle=True), **ALPHA, epic="E1")),
             "계획 — 첫 계획의 본문": at("E1", "plan"),
             "계획 — 둘째 계획은 열 수 없다": at("E1", "plan", doc=PLAN2_PATH),
             "계획 — 자료에 없는 경로": at("E1", "plan", doc="../outside.md"),
             "계획 — 없다": at("E3", "plan"),
             "세션 — 브랜치 · PR 셋": at("E7", "sessions"),
             "세션 — 맡은 세션 없음 · 근거 없음": at("E5", "sessions"),
             "세션 — PR 의 답을 받은 적이 없다": at("E6", "sessions"),
             "세션 — GitHub 을 읽지 못했다": with_bodies(opened(only(FIXTURE, github="failed"), **ALPHA, epic="E7", tab="sessions"))}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "epic")
            self.assertEqual(rc, 0, out)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k epic_screens`
Expected: 탭의 속이 비어 있어도 터지지 않으므로 구현 전에도 PASS 다 — 점검은 터지는지만 본다. 이빨은 Step 4 에서 확인한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py`
Expected: PASS. 그다음 양성 대조를 한 번 한다: 에픽 › 세션을 그리는 함수의 첫 줄에 `throw new Error("x")` 를 넣고(커밋하지 않는다) `-k epic_screens` 의 「세션」 넷이 FAIL 이고 「개요」 · 「계획」 은 PASS 인지 본 뒤 되돌린다 — 점검이 고른 탭을 실제로 그린다는 확인이다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 에픽 화면 — 개요 · 계획 · 세션" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 15: 에픽 팝업 — 보드 카드에서 열기

Lookout 화면 안에 뜨는 창으로 그린다(사용자 결정 B43). herdr 의 대화창(`window.open_dialog`)은 mod 안에서 서지 않고, herdr 의 덮개(`openOverlay`)는 mod 를 하나 더 띄워 자료가 없는 채로 시작한다.

**AC:** AC10(에픽 팝업 · 「전체 보드 카드를 누르면 에픽 팝업」).

**Files:**
- Modify: `plugins/spec-distill/herdr/lookout/main.js` · `frame.js` · `view_board.js` · `words.js` · `icons/*.svg`(닫기 · 크게 열기)
- Test: `plugins/spec-distill/tests/test_lookout_mod_check.py` · `plugins/spec-distill/tests/lookout_main.test.mjs` · `plugins/spec-distill/tests/lookout_views.test.mjs`

**Interfaces:**
- Consumes: Task 14 의 `overview`, Task 4 의 `startRoute`, Task 5 의 `needs`(에픽 개요가 읽는 문서), Task 13 의 `lane`.
- Produces: `main.js` 의 `this.popup: EpicRef | null` · `view.popup` · `view.openEpic(at: EpicRef, cx)` · `view.closeEpic(cx)` · `view.popupFocus`(`init` 에서 `cx.focus_handle()` 로 만든 손잡이 하나).
  - `openEpic` 은 `popup` 을 두고, 그 에픽의 개요가 읽는 문서를 청하고(Task 5 의 받는 때에 든다), 초점을 `popupFocus` 로 옮긴다(Task 1 Step 4 에서 읽은 법으로). team 형식 로드맵의 에픽이면 아무것도 하지 않는다.
  - 길이 바뀌면(`go`) `popup` 을 비운다.
  - `START` 가 `"popup"` 이면 길은 전체 보드이고(Task 4 의 `startRoute`) `popup` 은 `SEED.open` 의 에픽이다.
- 동작
  - `frame.js`: `view.popup` 이 있으면 화면 전체를 덮는 어두운 막을 깔고 그 가운데에 창을 그린다(폭은 화면의 0.7, 많아야 920 · 높이는 화면의 0.8, 넘치면 창 안에서 세로로 민다). 막은 뒤의 누르기를 막고, 막을 누르면 닫힌다. 창 안을 누르는 것은 닫지 않는다.
  - Esc 로도 닫힌다: 창에 `track_focus(view.popupFocus)` 와 `on_key_down` 을 달고, `event.keystroke` 가 `"escape"` 면 `cx.stop_propagation()` 뒤 `view.closeEpic(cx)`. 팝업만 닫히고 Lookout 덮개는 그대로여야 한다 — 실제 창에서 그런지는 Task 17 Step 6 이 본다.
  - 창: 머리에 에픽 번호와 제목 · 단계 낱말, 오른쪽에 「크게 열기」(누르면 `go({ view: "epic", at, tab: "overview", doc: null })` — 길이 바뀌므로 팝업은 닫힌다)와 「닫기」. 그 아래 `overview(t, view, view.find(view.popup), "popup")`.
  - 그 에픽이 자료에서 사라졌으면 창 안에 「이 에픽을 찾을 수 없습니다」 와 「닫기」 만 보인다.
  - `view_board.js` 의 카드를 누르면 `view.openEpic(그 에픽)`. 전체 보드와 로드맵 › 보드가 같다. team 형식 로드맵의 줄은 누를 수 없다.
  - 팝업 안의 그림에서 다른 에픽의 상자를 누르면 그 에픽의 화면으로 간다(팝업은 닫힌다).

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

```python
def test_epic_popup(self):                          # AC10
    cases = {"스펙이 있는 에픽": with_bodies(opened(FIXTURE, **ALPHA, epic="E1")),
             "스펙 전": with_bodies(opened(FIXTURE, **ALPHA, epic="E3")),
             "본문을 받는 중": opened(FIXTURE, **ALPHA, epic="E1"),
             "사라진 에픽": opened(FIXTURE, **ALPHA, epic="E99"),
             "다른 머신의 에픽": opened(FIXTURE, machine="lab", common="/srv/gamma/.git", roadmap="2026-12-10-gamma", epic="E1")}
    for name, seed in cases.items():
        with self.subTest(name):
            rc, out = check(seed, "popup")
            self.assertEqual(rc, 0, out)
```

`lookout_views.test.mjs` — 계획 2 의 「nothing on the board can be pressed」 를 아래로 바꾼다. `viewOf` 의 화면 객체에 `openEpic: (at) => calls.push(["openEpic", at])` 을 더한다.

```js
test("board: pressing a card opens that epic, and nothing else on the board can be pressed", () => {   // §8 · AC10
  const { view, calls } = viewOf(FIXTURE);
  const root = boardView(THEME, view);
  const cards = cardsOf(root);
  assert.ok(cards.length >= 10);
  press(cards[0]);                                               // alpha 의 첫 카드 — 대기 칸의 E5
  assert.deepEqual(calls, [["openEpic", { machine: null, common: "/work/alpha/.git", roadmap: "2026-11-01-alpha", epic: "E5" }]]);
  assert.equal([...walk(root)].filter((n) => n.click !== null).length, cards.length);   // team 형식의 줄 · 칸 밖의 에픽에는 누르기가 없다
});
```

`lookout_main.test.mjs` — Task 5 의 `withSpec` · `AT` 를 쓴다.

```js
test("the epic popup opens over the board, fetches its document, and goes away with the route", async () => {
  const copy = await open();
  await finish({ "": withSpec("a".repeat(40)), lab: doc("far") });
  copy.go({ view: "board" }, cx);
  copy.view().openEpic(AT, cx);
  await settle();
  assert.deepEqual([copy.popup, copy.route.view, docCalls().length], [AT, "board", 1]);
  copy.view().closeEpic(cx);
  assert.equal(copy.popup, null);
  copy.view().openEpic(AT, cx);
  copy.go({ view: "home" }, cx);
  assert.equal(copy.popup, null);
  await answerDocs("본문");
});
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py -k epic_popup`
Expected: 구현 전에는 팝업 없이 전체 보드만 그려져 PASS 다(node 의 새 시험 둘은 FAIL) — 점검 시험은 「팝업이 뜬 채로 처음 그려질 때 터지지 않는다」 만 본다. 이빨은 Step 4 에서 확인한다.

- [ ] **Step 3: 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py plugins/spec-distill/tests/test_lookout_mod_files.py` 와 `node --test plugins/spec-distill/tests/lookout_*.test.mjs`
Expected: PASS — `props()` 는 여전히 `overlay` 하나만 읽고, herdr 에서 새로 들인 이름이 없다. 그다음 양성 대조를 한 번 한다: 팝업 창을 그리는 함수의 첫 줄에 `throw new Error("x")` 를 넣고(커밋하지 않는다) `-k epic_popup` 이 FAIL 인지 본 뒤 되돌린다 — PASS 면 점검이 팝업을 그리지 않은 것이다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/herdr/lookout plugins/spec-distill/tests
git commit -m "feat(spec-distill): Lookout 보드 카드를 누르면 에픽 팝업이 뜬다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 16: 문서와 판

**AC:** AC19 의 이 PR 몫.

**Files:**
- Modify: `plugins/spec-distill/dependencies.md` · `plugins/spec-distill/README.md` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json`

- [ ] **Step 1: `dependencies.md` 의 herdr 앱 줄에 새로 기대는 부품을 적는다** — 계획 2 가 더한 herdr 앱 줄에, 이 PR 부터 화면이 기대는 것을 더한다: `TextView` 의 `markdown` · `raw_html` · `on_link_click` · `selectable` · `scrollable`, `ScrollHandle` 의 `scroll_to_item`, `PathBuilder` 와 export 가 아닌 `globalThis.window.paint_path`, `cx.open_url`, `Tabs` · `Accordion`, 키를 받는 `focus_handle` · `track_focus` · `on_key_down`, 그리고 `exec` 의 출력 한도(문서 하나가 그 안에 든다 — Task 2 의 시험). herdr 가 이 약속을 바꾸면 그 화면이 herdr 의 오류로 보인다(설계 「되돌아오는 길」).

- [ ] **Step 2: README 의 Lookout 절에 화면을 더한다** — 계획 2 가 쓴 절에 로드맵 화면(개요 · 타임라인 · 보드 · 문서)과 에픽 화면(개요 · 스펙 · 계획 · 세션), 보드 카드를 누르면 뜨는 에픽 팝업을 한 문단으로 적는다. 문서 본문은 그 머신의 수집기가 주고, `.git` 안과 1 MiB 를 넘는 문서는 열지 않으며, 본문 속 링크는 GitHub 주소만 열린다는 것을 함께 적는다.

- [ ] **Step 3: 판을 올리고 CHANGELOG 에 적는다**

`git fetch origin` 뒤 기본 브랜치의 `plugin.json` 판을 읽어 그보다 minor 하나 위로 올린다. CHANGELOG 머리에 적는다: 로드맵 · 에픽 화면과 에픽 팝업 · 옆줄과 보드 카드에서 가기 · 수집기 출력 꼴이 3 이 되고 `epics[].docs_at` · `roadmaps[].issues_read` 가 더해진다(옛 화면이 새 수집기의 출력을 받으면 계획 2 의 글 「Lookout 화면이 옛 버전입니다 — /spec-distill:lookout-open 을 다시 실행하세요」 가 보인다 — 결정 B36 · B39) · 문서 보기가 `.git` 안과 1 MiB 를 넘는 문서를 열지 않는다 · GitHub 조회가 끊겨도 로드맵의 이슈가 사라지지 않는다 · 화면에 보이는 사유가 평소 쓰는 말이 된다(다른 명령의 글은 그대로다) · 세션의 마지막 답에서 마크다운 기호를 뗀다 · Lookout 을 닫으면 Dock 배지가 지워진다 · 폴더가 없는 머신의 세션이 「불러오는 중」 에 머물지 않는다 · 새로 기대는 herdr 부품(Step 1). 새로 기대는 외부 명령은 없다.

- [ ] **Step 4: 문서 락을 돌린다**

Run: `bash plugins/spec-distill/tests/test_repo_literals.sh` 와 `git grep -l "dependencies.md\|CHANGELOG\|README" -- plugins/spec-distill/tests shared/tests | head` 로 찾은, 이 세 문서를 무는 테스트.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/dependencies.md plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json
git commit -m "docs(spec-distill): Lookout 로드맵 · 에픽 화면의 의존 · 쓰는 법 · 판 올림" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 17: 실제 창에서 걸어 보기

**AC:** AC10 · AC11 · AC14 · AC20 · AC24 의 실제 창 확인(설계 Verification Plan 3 가운데 이 계획의 화면 몫 — 에픽 팝업과 「크게 열기」 · 목차로 절 가기 · 간트 확대 · 축소).

herdr 의 점검은 처음 그리는 한 화면만 본다. 누르기 · 올리기 · 밀기 · 문서 받기는 실제 창에서 본다. 창을 덮고 herdr 홈에 쓰므로 **시작하기 전에 리더에게 알린다.** 결과는 git 이 추적하지 않는 보고 파일에 걸음마다 「됨 · 안 됨 · 사람이 봐야 함」 으로 적는다.

**Files:** 없음.

- [ ] **Step 1: 넣고 탭으로 열기** — 계획 2 의 Task 19 Step 1 · 2 와 같은 길이다: 작업 폴더의 `lookout_install.py` 를 돌리고, 실제 herdr 홈에 깔린 사본의 `boot.py` 를 작업 폴더의 수집기를 바로 돌리는 세 줄로 손으로 바꿔 쓴 뒤(레포에 두지 않는다) `herdr-app do tab.new '{"mod": "lookout", "name": "Lookout"}'` 로 연다. 깔린 spec-distill 의 수집기는 이 브랜치의 `docs_at` 을 아직 모르므로 이 걸음이 필요하다.
- [ ] **Step 2: 옆줄에서 가기** — 옆줄의 로드맵을 누르면 로드맵 개요가, 에픽을 누르면 에픽 개요가 열린다. 탭 넷을 차례로 누른다. `herdr-app shot` 으로 여덟 화면을 찍어 보고 파일 옆에 둔다.
- [ ] **Step 3: 문서 보기** — 이 레포의 실제 로드맵에서 머지되지 않은 브랜치의 에픽을 열어 스펙 · 계획 본문이 뜨는지, 어느 판(작업 폴더 경로 또는 커밋)을 읽었는지가 보이는지 본다(AC24). 목차의 줄을 누르면 그 절로 간다(AC14). 본문 속 GitHub 링크는 열리고 그 밖의 링크는 눌러도 열리지 않는다. 수집 한 번과 문서 받기가 겹칠 때 화면이 멈추지 않는지 본다. 열어 둔 문서의 브랜치에 커밋을 하나 더한 뒤(임시 레포에서) 다음 수집 때 본문이 「불러오는 중」 으로 바뀌지 않고 읽던 자리에서 새 본문으로 바뀌는지 본다.
- [ ] **Step 3-1: 문서가 바깥 요청을 내지 않는다** — 임시 레포에 문서 하나를 두고 연다: 그림 문법 여러 꼴(`![글](주소)` · `![이름][]` · `![이름]` · 링크 안의 그림)과 `<img src="…">` · `<script>` 태그가 든 문서다. 주소는 이 컴퓨터의 임시 포트(`python3 -m http.server` 를 임시 폴더에서 띄운 것)를 가리키게 해, 그 서버의 기록에 요청이 하나도 찍히지 않는지 본다. 태그는 글자 그대로 보여야 한다. 끝나면 서버와 임시 레포를 지운다.
- [ ] **Step 3-2: 가장 큰 문서** — 같은 임시 레포에 1 MiB 에 조금 못 미치는 문서(한글과 제목 여럿)를 두고 열어, 본문이 화면까지 오는지(herdr 의 `exec` 출력 한도 안)와 목차로 밀리는지 본다. 1 MiB 를 넘는 문서는 「문서를 열 수 없습니다 — 사유」 가 보인다. 제목이 아주 많은 문서에서 화면이 느려지면 「사람이 봐야 함」 으로 적는다.
- [ ] **Step 4: 그림** — 구조 그림 · 흐름 그림에서 상자에 올리면 이어진 줄기만 또렷해지고, 누르면 그 에픽이 열린다. 에픽이 스무 개쯤인 실제 로드맵에서 선이 서로 겹치지 않는지 눈으로 본다(AC11).
- [ ] **Step 5: 간트** — 「확대」 · 「축소」 로 폭이 바뀌고 가로로 밀린다. 조각의 색이 범례와 같고, 기록이 없는 에픽은 글만 보인다.
- [ ] **Step 6: 에픽 팝업** — 전체 보드와 로드맵 보드의 카드를 누르면 팝업이 뜬다. 바깥을 누르거나 「닫기」 를 누르면 닫히고, 「크게 열기」 는 에픽 화면으로 간다. 덮개로 띄운 Lookout(`mod.open`) 안에서도 같은지 본다. Esc 를 누르면 팝업만 닫히고 Lookout 덮개는 그대로인지 본다 — 덮개까지 닫히면 「안 됨」 으로 적고 리더에게 알린다(키로 닫는 길을 뺄지는 그때 정한다). team 형식 로드맵의 에픽은 옆줄에서도 보드에서도 열리지 않는다.
- [ ] **Step 6-1: Dock 배지** — 입력을 기다리는 세션이 있을 때 Lookout 을 탭과 덮개로 함께 띄운다. 덮개만 닫으면 배지가 남고, 탭까지 닫으면 사라지는지 본다. herdr 는 `close` 가 늘 불린다고 약속하지 않는다(비정상 종료) — 그때 남는 것은 「안 됨」 이 아니다.
- [ ] **Step 7: 다른 머신** — `hc machine ls` 에 머신이 있으면 그 머신의 로드맵을 열어 문서 본문이 그 머신에서 오는지 본다(어느 판 줄의 경로가 그 머신의 것이다). 등록된 머신이 없으면 「사람이 봐야 함」 으로 적고 리더에게 알린다.
- [ ] **Step 8: 정리** — 내가 띄운 탭 · 덮개를 닫는다. 깔린 `boot.py` 를 원본과 같게 되돌리고 `cmp <원본> <깔린 것>` 으로 확인한다. 실제 herdr 홈에 넣은 `mods/lookout` 을 그대로 둘지 지울지를 리더에게 묻는다.

---

## 설계에 없던 결정

계획이 정한 것이다. 틀리면 어디를 고치는지를 함께 적는다. 1 – 3 과 35 는 사용자가 정했다(결정 B40 – B44). 58 과 60 – 62 는 사용자 결정(B55 – B58)에 딸린 것이고 「계획이 더 정한 것」 이 이 계획의 몫이다. 5 · 14 · 15 · 23(계획을 쓰기 전)과 1 의 링크 규칙 · 4 · 11 · 15 · 46(계획 검토 때)은 리더가 사용자에게 글로 보였고 다르게 하라는 말이 없었다 — 승인으로 적지 않는다. 44 – 57 은 계획 검토 뒤에, 58 부터는 2026-12-23 에 계획 2 의 코드와 새 결정에 맞추며 올린 것이다.

| # | 정한 것 | 틀리면 |
|---|---|---|
| 1 | 사용자 결정 B40 · B41 — 문서 보기는 경로의 조각 가운데 `.git`(대소문자 무시)이 있으면 열지 않고, 1 MiB 를 넘는 문서는 열지 않으며 사유에 크기를 적는다. 계획이 더 정한 것: 1 MiB 는 1048576바이트이고 한도와 같으면 연다 · 작업 폴더에서 읽을 때와 커밋에서 읽을 때 모두에 선다 · 작업 폴더에서는 링크를 푼 실제 경로에도 같은 규칙을 건다(레포 안의 링크로 `.git` 에 넘어가지 못한다) · 1 MiB 문서의 출력은 가장 불어나도 herdr 의 `exec` 출력 한도(8 MiB) 안이다 | Task 2 |
| 2 | 사용자 결정 B42 — 수집기 출력의 에픽마다 `docs_at`(브랜치 · 커밋)을 더하고 출력 꼴 번호를 3 으로 올린다. 계획이 더 정한 것: 머지되지 않은 브랜치가 없는 에픽은 기본 브랜치와 그 커밋을 싣는다 · 화면은 스펙 · 계획을 그 자리에 청하고, 그 칸이 없는 옛 수집기의 자료면 기본 브랜치에 청한다 | Task 3 · `docs.js` 의 `requestOf` |
| 3 | 사용자 결정 B43 — 에픽 팝업은 herdr 의 대화창이 아니라 Lookout 화면 안에 뜨는 창이다. 계획이 더 정한 것: 화면 전체에 어두운 막을 깔고 가운데에 그린다(폭은 화면의 0.7 · 많아야 920, 높이는 화면의 0.8) | Task 15 |
| 4 | 에픽 팝업은 「닫기」 · 바깥(막) 누르기 · Esc 로 닫는다. Esc 는 팝업만 닫고 Lookout 덮개는 그대로 둔다 — herdr 에 키를 받는 길이 있는 것은 읽어 확인했고, 덮개 안에서 Esc 가 팝업에 먼저 오는지는 Task 17 Step 6 이 실제 창에서 본다(덮개까지 닫히면 리더에게 알리고 키로 닫는 길을 뺄지 정한다). 길이 바뀌면 닫힌다 | `frame.js` · Task 15 |
| 5 | 탭 — 로드맵: 개요 · 타임라인 · 보드 · 문서. 에픽: 개요 · 스펙 · 계획 · 세션. 로드맵 › 문서는 한 탭 안에서 두 문서를 고른다 | `route.js` 의 두 목록 |
| 6 | 옆줄의 로드맵 · 에픽을 누르면 그 화면의 개요가 열린다. 보드 카드는 팝업을, 그림의 상자와 간트의 에픽 이름은 에픽 화면을 연다 | `frame.js` · 그리는 쪽의 `onOpen` |
| 7 | 보던 로드맵 · 에픽이 자료에서 사라지면 「찾을 수 없습니다」 를 보이고 길을 바꾸지 않는다(다음 수집에서 돌아오면 다시 보인다) | `view_roadmap.js` · `view_epic.js` |
| 8 | 화면이 프로그램을 띄우는 자리는 계획 2 의 한 자리 그대로이고, 그 자리로 수집기의 `doc` 명령도 부른다(`python3` · 시작 글 · `doc` · `--folder=` · `--branch=` · `--path=` · `--commit=`). 값은 `=` 뒤에 붙여 보낸다 | `docs.js` 의 `docArgv` |
| 9 | 화면이 문서 명령에 주는 제한은 45초다(수집기의 문서 하나 시한 30초보다 길게) | `DOC_TIMEOUT` |
| 10 | 로드맵 문서 · 목표가 적힌 문서 · 에픽 묶음은 기본 브랜치와 그 커밋에 청한다. 폴더는 레포의 맨 위 폴더, 없으면 받은 첫 폴더다 | `requestOf` |
| 11 | 문서 본문은 그 화면을 열 때 한 번 받고, 「새로 고침」 을 누르거나 수집 결과에서 그 브랜치의 끝 커밋이 바뀌었을 때 다시 받는다. 주기마다 다시 받지 않는다. 다시 받는 동안에는 앞서 보이던 본문과 읽던 자리를 그대로 두고 새 본문이 오면 바꾼다 — 「불러오는 중」 은 처음 받을 때만 보인다. 작업 폴더에서 읽은 문서가 그 사이 고쳐진 것은 「새로 고침」 전에는 보이지 않는다 | `main.js` 의 받는 때 · `docs.js` 의 `shownBody` |
| 12 | 받은 본문은 스무 개까지 화면의 메모리에만 둔다. 사용자 컴퓨터에 파일로 쓰지 않는다 | `KEEP` |
| 13 | 자료에 없는 경로(길의 `doc` 이 수집기 출력의 계획 목록에 없다)는 청하지 않는다 | `requestOf` |
| 14 | 본문 속 링크는 `https://github.com/` 로 시작하는 것만 열리고, 나머지는 눌러도 아무 일도 없다(알림 글도 없다). 여는 자리는 `ui.js` 의 `markdown()` 하나이고 계획 2 의 「어느 파일에도 `open_url` 이 없다」 시험을 「`ui.js` 한 자리」 로 바꾼다 | `ui.js` · `test_lookout_mod_files.py` |
| 15 | 본문의 그림은 불러오지 않는다 — 문서의 내용이 사용자 컴퓨터에서 바깥 요청을 내는 길을 두지 않는다. `[` 앞의 `!` 를 모두 떼어 그림 문법의 어느 꼴도 남지 않게 하고(그림은 그 글의 링크가 된다), 코드 울타리 안도 가리지 않는다 — 그래서 코드 보기 안의 그림 문법은 `!` 없이 보인다. HTML 태그(`<img>`)는 `raw_html(false)` 라 글자 그대로 보인다. herdr 가 바깥 그림을 실제로 불러오는지는 확인하지 못했다(Task 17 Step 3-1 이 요청이 나가지 않는 것을 본다) | `plainImages` |
| 16 | 목차에는 제목 깊이 셋까지 싣는다. 본문은 제목마다 나눠 그리고, 목차를 누르면 그 조각으로 민다 | `tocOf` |
| 17 | 어느 판 — 작업 폴더에서 읽었으면 그 파일의 경로를, 커밋에서 읽었으면 커밋의 앞 8자를 보인다 | `view_doc.js` |
| 18 | 방향의 줄 — 절의 맨 바깥 목록 줄마다 하나(안쪽 줄은 이어 붙인다), 목록이 없으면 표의 줄, 그것도 없으면 문단. 줄 머리의 번호는 표지로 떼어 보이고, 근거 번호는 줄에 적힌 그대로 둔다 | `itemsOf` |
| 19 | 방향이 문서에서 고르는 제목 · 줄 머리는 Task 6 의 표다. 스펙의 `Context / Why` 는 「목표와 이유」 에 들고, 묶음의 「열린 질문」 은 `[열림]` 이 든 줄만, 묶음 · 목표 문서의 「근거」 는 「근거 —」 로 시작하는 줄(묶음은 「웹 근거」 절의 줄도), 「위험」 은 「위험 」 으로 시작하거나 번호 뒤가 「— 위험」 인 줄이다. 옛 꼴의 목표 문서는 맞는 줄이 없으면 그 묶음이 비어 보이지 않는다 | `directionOf` 의 표 |
| 20 | 스펙이 있는 에픽의 방향은 스펙 하나만 읽는다. 스펙 전에는 블록의 의도 · 한다 · 안 한다(수집기 출력)와 묶음을 읽는다. 블록에서 온 줄의 출처는 로드맵 문서로 적는다 | `epicDirection` |
| 21 | 방향 맨 아래의 경로를 누르면 그 문서의 화면으로 간다 — 스펙 · 묶음은 에픽 › 스펙, 목표 문서 · 로드맵 문서는 로드맵 › 문서 | `view_roadmap.js` · `view_epic.js` |
| 22 | 접고 펴는 것(방향의 묶음 · 계획의 태스크 목록)의 상태는 화면이 떠 있는 동안만 기억한다 | `main.js` |
| 23 | 구조 그림의 선은 에픽의 「받는 것」 줄에 같은 로드맵의 다른 에픽 번호가 낱말로 적혀 있을 때만 긋는다. 번호가 없는 줄은 선이 되지 않고, 선이 하나도 없으면 그림 대신 글을 보인다. 「넘기는 것」 줄로는 선을 긋지 않는다 | `structEdges` |
| 24 | 구조 그림에서 에픽에 올리면 그림 아래에 그 에픽에 닿는 선마다 「어디 → 어디」 와 문서의 그 줄을 보인다 | `view_roadmap.js` |
| 25 | 흐름 그림은 다른 선을 따라가도 닿는 의존(건너뛰는 선)을 긋지 않는다. 자기 자신 · 그 로드맵에 없는 번호로 가는 의존도 긋지 않는다 | `flowEdges` |
| 26 | 그림의 배치 방법 — 순환은 선 하나를 뒤집어 끊고, 칸은 가장 긴 길로 정하며, 선마다 상자의 드나드는 자리와 통로의 세로 길을 따로 준다(Task 9 의 여섯 걸음). 상자의 크기와 간격은 `BOX` 의 값이다 | `graph.js` |
| 27 | 간트의 「지금까지」 와 「마지막 확인 시각」 은 둘 다 화면이 그 머신의 자료를 받은 때다 | `rowsOf` 의 `at` |
| 28 | 구현 조각은 그 에픽이 어느 단계든 계획 문서를 쓴 때(없으면 첫 PR 을 연 때)부터 그린다. 계획 쓴 때는 여러 계획 가운데 가장 이른 것이다 | `rowsOf` |
| 29 | 구현 조각의 진하기는 머지 수 ÷ 전체 수이고, 넘으면 꽉 찬 것, 머지 수를 보이지 않는 에픽은 0 이다(테두리는 보인다) | `rowsOf` |
| 30 | 「n일 걸림」 은 그 에픽의 가장 이른 기록부터 마지막 머지까지를 날로 올린 것이다(적어도 1) | `rowsOf` |
| 31 | 간트의 「대기 — E4 다음」 에는 완료 칸에 있지 않은 의존을 모두 적는다. 그 로드맵에 없는 번호와 자기 자신은 적지 않는다 — 흐름 그림이 긋는 의존과 같게 보인다 | `rowsOf` |
| 32 | 간트의 PR 줄 — 연 때를 읽지 못한 PR 은 막대 없이 번호와 상태만, 닫힌 PR 은 연 때에 점으로 보인다. 번호와 상태는 GitHub 링크다(설계 §8). 에픽 개요 「진행 순서」 의 PR 상자도 같다 | `rowsOf` · `draw_gantt.js` · `view_epic.js` |
| 33 | 날짜로 읽을 수 없는 시각은 없는 것으로 치고, 끝이 시작보다 앞인 조각은 그리지 않는다 | `rowsOf` |
| 34 | 간트의 확대 · 축소는 버튼이고 네 단계(0.5 · 1 · 2 · 4 배 — 1 배의 폭은 960)다. 넘치면 가로로 민다. 눈금은 그 지역 시각의 자정에 놓고 「월/일」 로 적는다 | `ZOOMS` · `ticksOf` · `draw_gantt.js` |
| 35 | 사용자 결정 B44 — 간트의 상태 글은 단계 낱말을 그대로 쓰고(「머지됨 · 4일 걸림」), 방향의 묶음 이름은 「목표와 이유」 · 「정한 것과 이유」 다 | `words.js` |
| 36 | team 형식 로드맵을 열면 탭 없이 블록 목록만 보이고 줄은 누를 수 없다 | `view_roadmap.js` |
| 37 | 에픽 › 계획은 계획마다 접는 줄(태스크 목록)을 보이고 본문은 고른 계획 하나만 보인다. 처음에는 첫 계획이다 | `view_epic.js` |
| 38 | 에픽 › 스펙은 스펙이 없고 묶음이 있으면 묶음을 보인다 | `view_epic.js` |
| 39 | 에픽 › 개요의 「진행 순서」 는 스펙 → 계획 → PR 마다 하나 → 머지 수의 상자다. 태스크는 모든 계획의 수를 더해 보인다 | `view_epic.js` |
| 40 | 로드맵 개요의 「이슈와 PR」 은 로드맵 문서가 가리키는 이슈와 그 로드맵의 에픽에 귀속한 PR 이다. 열린 PR 은 레포의 GitHub 칸에 같은 번호가 있으면 그 표지로, 없으면 번호와 상태만 보인다 | `view_roadmap.js` |
| 41 | 계획 2 의 코드 가운데 둘을 함께 쓰게 한다 — 홈의 단계 막대와 범례(`stageBarOf` · `stageLegend` 를 `ui.js` 로 옮김) · 보드의 로드맵 한 줄(`lane` 을 내보냄). 보이는 것은 그대로다. 세션 화면의 표는 옮기지 않는다(사용자 결정 B56) | `ui.js` · `view_home.js` · `view_board.js` |
| 42 | 점검용 자료에 첫 길(`SEED.open`)과 문서 본문(`SEED.bodies`)을 더하고, 점검 이름에 `roadmap` · `epic` · `popup` 을 더한다(56) | `main.js` · `route.js` |
| 43 | 문서 본문을 받는 것 · 목차로 밀기 · 상자에 올리기 · 팝업 닫기 · 간트 밀기는 테스트가 아니라 Task 17 의 실제 창에서 확인한다 | Task 17 |
| 44 | 방향의 줄과 에픽 개요의 「받는 것」 · 「넘기는 것」 줄은 마크다운으로 풀지 않고 문서에 적힌 글자 그대로 보인다(굵게 · 코드 표시가 글자로 보인다). 설계 §9 는 「목록 줄을 그대로 보인다」 — 마크다운을 그리는 자리를 문서 보기 하나로 두려고(§11) 그렇게 읽었다 | `draw_direction.js` · `view_epic.js` 에서 줄을 `markdown()` 으로 그린다 |
| 45 | 「이렇게 되면 실패」 는 따로 접는 묶음이 아니라 「하지 않는 것」 아래에 딸린 줄로 늘 펼쳐 보인다(설계 §9 그대로). 「하지 않는 것」 이 없는 문서면 그 자리에 홀로 보인다 | `draw_direction.js` |
| 46 | team 형식 로드맵은 옆줄의 로드맵 항목만 누를 수 있다. 그 에픽 항목과 보드의 줄은 눌러도 에픽 화면 · 팝업이 열리지 않고, 길이 그런 에픽을 가리키면 그 로드맵의 목록을 보인다(설계 Non-goals · §8) | `route.js` 의 `sideTarget` · `view_epic.js` |
| 47 | 에픽 화면 머리의 로드맵 제목을 누르면 그 로드맵의 개요로 간다. 옆줄은 지금 보는 로드맵 · 에픽 항목을 고른 것으로 보인다(에픽을 보는 동안 그 로드맵 항목은 고른 것으로 보이지 않는다) | `view_epic.js` · `frame.js` |
| 48 | 그림에서 상자에 올리면 그 에픽과, 선을 거슬러 닿는 모든 에픽 · 선을 따라 닿는 모든 에픽, 그 사이의 선만 또렷하고 나머지는 흐리다. 내리면 모두 또렷하게 돌아간다. 에픽 개요의 「로드맵에서의 자리」 는 올린 것이 없을 때 그 에픽의 줄기가 또렷하다 | `graph.js` 의 `related` · `draw_graph.js` |
| 49 | 설계의 「승인 기록이 없으면 스펙을 쓴 때만 설계 색으로 짧게 그린다」 는 그 시각에 점 하나로 그린다 | `rowsOf` 의 `dot` · `draw_gantt.js` |
| 50 | 문서의 제목은 `#` 으로 시작하는 줄만 읽는다(밑줄로 쓰는 제목은 목차에 들지 않고 앞 절의 본문으로 보인다). 본문을 제목마다 따로 그리므로, 다른 절에 정의를 둔 참조식 링크(`[글][이름]`)는 링크가 되지 않고 글자로 보인다 | `sectionsOf` · `view_doc.js` |
| 51 | 문서 본문의 글은 골라 복사할 수 있다 | `ui.js` 의 `markdown()` |
| 52 | 문서 본문의 글자 크기 — 제목 · 본문 · 코드의 크기와 긴 줄의 줄 바꿈은 herdr `TextView` 의 기본 그대로다. 설계 §5 의 여섯 단계에 맞추지 않는다 — 그 부품에 크기를 정하는 길이 없다(Task 1 Step 4 가 다시 읽는다). 어느 판 줄 · 목차 · 빈 글은 여섯 단계를 쓴다 | `ui.js` 의 `markdown()` |
| 53 | 문서의 절 수에 상한을 두지 않는다 — 제목마다 조각 하나를 모두 그린다(이 레포에서 가장 큰 문서가 606 KiB). 느린지는 Task 17 Step 3-2 가 본다 | `view_doc.js` |
| 54 | 문서 받기는 수집과 겹쳐 돌 수 있고, 동시에 도는 수에 상한을 두지 않는다 — 한 화면이 청하는 문서가 많아야 둘(팝업이 떠 있으면 셋)이다. 같은 문서를 받는 중에는 다시 청하지 않는다 | `main.js` 의 받는 때 |
| 55 | 받은 본문에 글이 없으면 「빈 문서입니다」 를, 화면의 길이 가리키는 계획이 그 에픽의 계획 목록에 없으면 「이 계획을 찾을 수 없습니다」 를 보인다 | `view_doc.js` · `view_epic.js` |
| 56 | 점검의 새 이름 셋(`roadmap` · `epic` · `popup`)만 새 길로 시작한다. 계획 2 의 이름과 `SEED.pick` 을 읽는 자리는 그대로다 | `main.js` · `route.js` 의 `startRoute` |
| 57 | 수집기의 `docs_at` 은 상태 계산이 끝 커밋을 고른 그 브랜치(받은 차례로 머지되지 않은 첫 것)의 이름을 싣는다. 끝 커밋이 같은 브랜치가 여럿이어도 차례로 가른다 | `lookout_epics.py` 의 `docs_at` |
| 58 | 사용자 결정 B55 — 이슈의 답을 다 받지 못했으면 앞 목록을 그대로 둔다. 계획이 더 정한 것: 「답」 에는 PR 이라는 답과 없는 번호라는 답도 든다 · 앞에서도 다 받은 적이 없으면 받은 것을 번호로 합쳐 보인다 · 그 칸이 없는 옛 수집기의 자료는 다 받지 못한 것으로 본다 | Task 3 |
| 59 | 답을 받은 적이 없어 비어 있는 이슈 · PR 자리에는 홈의 GitHub 칸과 같은 글(확인 중 · 읽지 못함 · 일부를 읽지 못함 · 확인할 수 없음)을 보인다. 에픽 › 세션의 PR 자리도 같다 | `ui.js` 의 `githubUnknown` |
| 60 | 사용자 결정 B56 — 짧은 세션 줄. 계획이 더 정한 것: 로드맵 개요의 지휘 세션과 세션 목록도 같은 줄이다 · 누르면 그 터미널로 가고(설계 §8) 「미리보기」 는 없다 · 브랜치 이름으로 이은 세션에는 「브랜치로 짐작」 이 붙는다(설계 §7) | `ui.js` 의 `sessionLine` |
| 61 | 사용자 결정 B57 ① · B58 — 사유를 평소 쓰는 말로, 함께 쓰는 글은 쉬운 한 줄과 볼 곳으로. 계획이 더 정한 것: 글은 만드는 자리(수집기 · 시작 글)에서 고치고 화면은 받은 그대로 보인다 · 바꿀 글은 Task 3-1 의 표다 · 예상하지 못한 오류의 이름과 글은 괄호 안에 남긴다 · 볼 곳은 `roadmap-status` 가 원문을 보이는 사유에만 붙인다 · gh 의 사유는 글을 그대로 두고 화면용 글을 따로 둔다(`GhStop.plain`) · 형식 오류와 계산하지 못한 까닭이 함께 있으면 두 줄이다 | Task 3-1 의 표 |
| 62 | 사용자 결정 B57 ② – ④ — 계획이 더 정한 것: 마크다운 기호는 화면이 떼고 수집기의 `last_line` 은 그대로다 · Dock 배지는 열린 Lookout(탭 · 덮개 · 떠 있는 블록)이 모두 닫힐 때 지운다 · 폴더가 없는 머신의 세션에는 이미 있는 글 「확인할 수 없음」 을 보인다 | Task 3-2 |
| 63 | 수집기가 기본 브랜치나 그 커밋을 알아내지 못한 때에는 앞에서 받은 값으로 문서를 청한다(리더가 정함) | `store.js` 의 `acceptRepo` |

## 마지막 전체 리뷰에 싣는 것

- 설계문서 `## Acceptance Criteria` 목록을 싣고, 이 계획의 AC 마다 `AC10: 구현됨 — <근거>` 꼴(구현됨 · 미룸 · 빠짐)로 git 이 추적하지 않는 파일에 보고하게 한다. 걸친 AC 는 「구현됨 — 계획 3 몫」 으로 적는다.
- 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 묻는다 — 문서 본문은 수집기의 `doc` 명령으로 받았는가(화면이 파일을 읽지 않는가), 마크다운은 herdr 의 부품(`TextView`)으로 HTML 없이 그렸는가, 탭 줄과 접는 줄은 herdr 의 `Tabs` · `Accordion` 으로 그렸는가, 그래프 배치 · 시간축 · 아이콘에 남의 것이 들어가지 않았는가(mod 폴더에 남의 라이선스 고지 파일이 없는가), 단계 칸과 머지 수는 계획 2 의 `columnOf` · `mergeCount` 를 그대로 썼는가.
- 끝에서 끝 흐름을 따라가게 한다: 옆줄 · 보드 카드 → `route.js` 의 길 → `docs.js` 의 `needs` · `requestOf` → `main.js` 의 한 자리 → `boot.py` → 수집기 `doc` → `parseDoc` → `docsections.js` → `view_doc.js` · `draw_direction.js`. 그리고 수집기 출력 → `graph.js` · `timeline.js` → `draw_graph.js` · `draw_gantt.js`. 과제 사이에서 이름과 꼴이 어긋난 자리를 찾는다.
- 수집기의 `docs_at` 이 실제로 수집기가 스펙 · 계획을 읽은 그 브랜치 · 커밋인지, 화면이 그 자리에 청했을 때 같은 본문이 오는지 본다.
- 이슈와 머지 수가 「모른다」 를 「없다」 나 0 으로 보이지 않는지 따라가 본다: 수집기의 `issues_read` · `prs_read` → `store.js` 의 `issues_unread` · `prs_unread` → 로드맵 개요 · 에픽 화면 · 간트의 글.
- 함께 쓰는 사유 글의 다섯 파일이 바뀌지 않았고 다른 명령의 출력이 그대로인지 본다(결정 B58).
- 「계획이 정한 테스트」 표시가 붙은 시험을 구현만큼 의심해서 본다. 점검(`herdr-app check`) 시험은 처음 그릴 때 터지는지만 본다 — 그 시험이 통과한 것을 「그 화면이 맞게 보인다」 로 읽지 않는다.
- 화면 글이 「화면 글 목록」 과 같은지, 목록에 없는 글이 화면에 있는지 본다.
- 미룸 · 빠짐은 설계문서 `## 미룸` 표에 받는 곳과 함께 넣는다. PR 전에 `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌린다.

