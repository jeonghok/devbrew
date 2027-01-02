---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-06-artifact-dashboard-brief-context.md
---

# 병렬로 흩어진 작업을 한 자리에서 따라가기 — herdr 기반 현황 · 산출물 · 리뷰 배경 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 큰 그림과 현황 화면(칸반) · 산출물
- 의도: 흩어진 병렬 작업의 현황을 한 자리에서 따라가게 한다 — 큰 그림(화면 자리 · 지을 바탕 · 이을 단위)을 사용자와 먼저 잡고 가장 얇은 현황 화면을 끝까지 돌린다
- 범위:
  - 한다: 화면 자리 · 지을 바탕 · 칸반의 카드와 칸을 설계에서 사용자와 정하기, 에픽 단계를 보이는 현황 화면과 산출물(로드맵 · 설계 · 계획) 보기, 구조 그림 · 아키텍처가 올 자리 만들기, 문서의 목표 · 하지 않는 것 · 기준을 읽어 보이기, 세션마다 실제로 돈 모델 · 추론 강도 보이기, team 형식 로드맵을 보드 · 간트 · 흐름 · 방향에 보이기(#450)
  - 안 한다: herdr 대체 경로 걷어 내기, 리뷰 배경, 도표 요구 넣기와 문서 약속 바꾸기(E3), 설정한 모델 · 추론 강도와 견주기(E5)
- 의존: 없음
- 브랜치: feature/status-board-skeleton, feature/lookout-screen-shell, feature/lookout-roadmap-views, feature/lookout-team-roadmaps
- 묶음: E1.md
- 경로 예약: plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/gh_repo.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/dependencies.md, plugins/spec-distill/README.md, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_doc.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/lookout_github.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_install.py, plugins/spec-distill/herdr/lookout/, plugins/spec-distill/skills/lookout-open/, shared/settings/repo_defaults.py, shared/entry/check_invocation_surface.py

### E2 — herdr 필수화와 설치 안내
- 의도: devbrew 전체가 herdr 를 전제로 한 길 하나로 돌게 한다 — herdr 없이 도는 대체 경로를 걷어 내고 herdr 없는 소비자는 진입에서 멈춰 안내한다
- 범위:
  - 한다: 진입에서 hc 설치와 herdr 터미널 안인지 확인하고 멈춰 안내하기, 하위 agent 로 가는 대체 경로와 그것을 고정한 문서 · 테스트 걷어 내기, herdr 쪽으로 옮길 것 옮기기, herdr 앱을 필수로 할지 E1 결과에 맞춰 정하기
  - 안 한다: 리뷰어를 세션으로 옮길지 정하기(E4), 화면 만들기
- 의존: E1
- 브랜치: feature/herdr-required-entry, feature/herdr-worker-cleanup
- 묶음: E2.md
- 경로 예약: plugins/spec-distill/dependencies.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/scripts/conductor_note.py, plugins/spec-distill/scripts/qg_review_state.py, plugins/spec-distill/README.md, shared/deps/check_deps.py, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-resume.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/conductor_sync.py, plugins/quality-gates/dependencies.md, plugins/quality-gates/README.md, plugins/project-init/dependencies.md, plugins/project-init/README.md, shared/README.md, README.md, tools/plugin-evals/

### E3 — 도표와 같은 이해
- 의도: 설계문서와 로드맵을 사용자가 보는 것과 에이전트가 이해하는 것이 같게 한다 — 도표를 필수로 요구하고, 에이전트가 읽는 지침을 사용자가 화면에서 본다
- 범위:
  - 한다: 설계문서 리뷰 프로필과 로드맵 템플릿에 도표 요구 넣기(diagram-design 기본 · 그 HTML 은 원본), 같은 이해를 만드는 길과 로드맵에 더 보일 것을 사용자와 정하기, 화면에 싣는 그림의 꼴 정하기, 에이전트가 읽는 지침을 현황 화면에서 보기(Claude Code 가 싣는 CLAUDE.md · 규칙 · 메모리 · skill · 서브에이전트 정의, 팀 파일 HANDBOOK · RULES · REVIEW · 역할 문서 · INTENT · 시작 묶음, devbrew 가 소비자에게 공통으로 싣는 지침), 세션이 실제로 읽은 지침을 Claude Code 의 설정 훅 기록으로 보이기(CLAUDE.md · 규칙은 InstructionsLoaded, skill 과 서브에이전트에 넘긴 지시는 이름만)
  - 안 한다: 글을 도표로 대체하기, 리뷰 배경의 도표(E4)
- 의존: E2
- 브랜치: feature/diagram-required-docs
- 묶음: E3.md
- 경로 예약: plugins/spec-distill/references/docreview-profiles/design-doc.md, plugins/spec-distill/templates/roadmap-template.md

### E4 — 리뷰 배경과 리뷰어가 herdr 에서 보이게 하기
- 의도: 리뷰 넷에서 사용자가 상황을 이해하고 고를 수 있게 배경의 핵심을 보이고, 리뷰어가 도는 것이 herdr 에서 보이게 한다
- 범위:
  - 한다: 리뷰 넷(문서 리뷰 · 옮긴 질문 · 코드 리뷰 · 승인과 머지)의 배경을 핵심으로 보이는 꼴과 자리를 사용자와 정해 만들기, 리뷰어를 세션으로 옮길지 확인 뒤 사용자와 정하기(품질 게이트 담당자도 함께), 질문 카드 하나를 A2UI 로 그려 Lookout 과 공식 웹 화면에 나란히 견주는 시험(둘째 PR), codex 리뷰 창이 herdr 화면에 보이지 않는 문제(이슈 #604)를 실제로 띄워 확인하고 고치기
  - 안 한다: 열린 이슈 정리 로드맵의 E2(문서 리뷰의 허가 절차 걷기)가 머지되기 전에 구현을 시작하기, codex 창을 부모 없이 띄우기로 한 결정을 사용자에게 묻지 않고 바꾸기, 전문을 그대로 보이기, 패널에서 답 받기를 조사 없이 정하기
- 의존: E3
- 브랜치: feature/review-background-view, feature/a2ui-question-card
- 묶음: E4.md
- 경로 예약: shared/docreview/scripts/docreview_ask.py, shared/docreview/scripts/docreview_state.py, shared/docreview/references/reviewing-document.md, plugins/spec-distill/references/conducting-step-5.md, plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md, shared/codex/codex_review.py

### E5 — 모델 · 추론 강도 표시
- 의도: 자리마다 설정한 모델 · 추론 강도와 실제로 돈 값을 함께 보이고 다르면 표시한다
- 범위:
  - 한다: 띄울 때 정한 값과 실제로 돈 값을 이미 있는 기록에서 읽기, 두 값을 현황 화면에 함께 보이기
  - 안 한다: 열린 이슈 정리 로드맵의 E7(Lookout 의 원격 레포와 태스크 진행)이 머지되기 전에 구현을 시작하기, 넘긴 값을 따로 기록하기, 모델 설정 자체를 바꾸기(옆 일 — main 에 머지됨), 하니스가 바꾼 값을 막기
- 의존: E4
- 브랜치: feature/model-effort-display
- 묶음: E5.md
- 경로 예약: plugins/spec-distill/scripts/lookout_launch.py, plugins/spec-distill/scripts/lookout_subwork.py, plugins/spec-distill/scripts/lookout_compare.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/herdr/lookout/, plugins/spec-distill/dependencies.md, plugins/spec-distill/README.md, shared/settings/repo_defaults.py, shared/settings/model_tier.py

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-07 · 처음 로드맵
- 원문:
  - 「승인 (권장)」

### 2026-12-10 · E1 범위에 그림 자리 · 함께 보는 목록 · 세션의 실제 모델과 추론 강도 표시를 더하고 E5 에서 읽는 자리 정하기를 뺌
- 바뀜: 바뀐 에픽 E1 · E3 · E5 「이대로 고친다 (추천)」
- 원문:
  - 「이대로 고친다 (추천)」

### 2026-12-12 · E1 을 계획 셋 = PR 셋으로 나눠 브랜치 둘을 더하고, 계획이 고치는 파일을 경로 예약에 더하고, 방향 목록의 빈 칸 여섯을 E3 에 넘김
- 바뀜: 바뀐 에픽 E1 · E3 「PR 셋으로」 · 「E3 가 받는다고 적는다」
- 원문:
  - 「PR 셋으로」
  - 「E3 가 받는다고 적는다」

### 2026-12-12 · E3 의 범위에 지침 보기를 더함 — 에이전트가 읽는 지침(Claude Code 가 싣는 것 · 팀 파일 · devbrew 공통 지침)을 현황 화면에서 보고, 세션이 실제로 읽은 지침을 InstructionsLoaded 훅 기록으로 보임
- 바뀜: 바뀐 에픽 E3 「E3 에 넣는다」 · 「적는다」
- 원문:
  - 「E3 에 넣는다」
  - 「적는다」

### 2026-12-12 · E3 의 지침 기록을 skill 과 서브에이전트에 넘긴 지시까지 넓힘 — 본문 없이 이름만 남긴다
- 바뀜: 바뀐 에픽 E3 「넓힌다 — 이름만」
- 원문:
  - 「넓힌다 — 이름만」

### 2026-12-24 · E1 경로 예약에 이미 머지된 계획 1(PR #477)과 열린 PR #495 가 만들고 고치는 자리 열을 더한다 — 에픽 경계 · 범위 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E1
- 원문: 없음 — 승인된 계획이 이미 고치는 파일을 경로 예약에 옮겨 적은 것이다

### 2026-12-25 · E2 를 PR 둘로 나눈 설계대로 둘째 브랜치를 더하고 경로 예약에 빠진 파일을 더함
- 바뀜: 바뀐 에픽 E2 「추가한다 (Recommended)」
- 원문:
  - 「추가한다 (Recommended)」

### 2026-12-25 · 이슈 #450(team 형식 로드맵을 Lookout 에 보이기)을 앞당겨 E1 의 넷째 PR 로 넣음 — 계획 3 이 머지된 뒤에 하고, E2 의 PR 은 이것을 기다리지 않음
- 바뀜: 바뀐 에픽 E1 「좋아」
- 원문:
  - 「좋아」

### 2026-12-26 · E4 에 질문 카드를 A2UI 로 그려 보는 시험을 둘째 PR 로 더함 — 첫 PR 이 머지된 뒤에 하고, E5 는 이것을 기다리지 않음
- 바뀜: 바뀐 에픽 E4 「그래」
- 원문:
  - 「그래」

### 2026-12-28 · E5 의 「넘긴 값 기록하기」 를 이미 있는 기록에서 읽기로 바꾸고 경로 예약을 승인된 계획의 파일로 바꿈
- 바뀜: 바뀐 에픽 E5 「고친다 — 있는 기록을 씀 (Recommended)」 · 「계획과 테스트 변경 모두 승인」
- 원문:
  - 「고친다 — 있는 기록을 씀 (Recommended)」
  - 「계획과 테스트 변경 모두 승인」

### 2026-12-29 · 열린 이슈 정리 로드맵과 순서를 맞춤 — 그쪽 E2 뒤에 E4, 그쪽 E7 뒤에 E5 를 하고, codex 리뷰 창이 보이지 않는 문제(이슈 #604)를 E4 가 맡음
- 바뀜: 바뀐 에픽 E4 · E5 「그래」
- 원문:
  - 「그래」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 「herdr」 를 제품 하나로 보았다. 실제로는 herdr-core(`hc`) · herdr 앱(패널이 사는 곳) · 옛 Herdr TUI(에이전트를 공유하지 않음) 셋이고, 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하며 Intel Mac 은 소스로 빌드해야 한다 — 「필수」 가 무엇의 필수인지 가르지 않으면 「깔았는데 안 된다」 와 SSH · 화면 없는 Linux 소비자의 배제가 생긴다 — herdr.dev/faq · herdr 앱 README 13행(본체 확인). S11 로 코어 필수 · 앱은 화면과 함께로 갈랐다
- K2 — 위험 — 숨은 가정: 그릴 「네이티브」 자리가 herdr 패널뿐이라고 보았다. Claude Code 에 플러그인으로 배포되는 자체 mod 가 있고 패널 · 질문 창 위 요소 · 하위 agent 줄을 그린다 — code.claude.com mods overview · reference(본체 확인). S6 으로 열어 두었다
- K3 — 위험 — 숨은 가정: herdr 의 에이전트 상태를 모으면 단위별 칸반이 된다고 보았다. 상태는 터미널마다 하나이고 프로그램이 스스로 알린 값이라, 하위 agent 로 도는 리뷰 · 대조 · 품질 게이트 단계는 hc 목록에 없고 로드맵 · 에픽 칸은 git 에서 따로 계산해 이어야 한다 — herdr.dev/core · 공식 Board 예제 · RC29 · RC34. hc 가 한 터미널 아래 여러 상태 기록을 싣는지는 설계에서 확인할 것이다 [RC34 → OQ13]
- K4 — 위험 — 숨은 가정: herdr mod 를 배포 · 갱신하는 일이 플러그인 배포 · 갱신과 같다고 보았다. mod 는 herdr 설정 폴더의 파일이라 플러그인 판 올림을 따라가지 않고, 자료 형식(플러그인)과 mod 가 어긋나도 알릴 장치가 없다 — herdr 앱 README 80행 · RC28 · RC35 [RC28 → OQ6]
- K5 — 위험 — 숨은 가정: 걷어 낼 대체 경로가 여럿이라고 보았다. herdr 유무로 갈리는 길은 지휘의 계획 · 구현 담당자 하나이고 quality-gates · project-init 은 herdr 를 쓰지 않는다 — 「전체 필수」 는 쓰지 않는 플러그인에도 문을 달고, 「설치를 요구하거나 멈추지 않는다」 계약과 그 문구를 고정한 시험을 뒤집는 일이다 — RC19 · RC20 · RC21 · RC32 [RC32 → OQ12]
- K6 — 위험 — 숨은 가정: 리뷰어를 세션으로 옮겨도 쓰기 금지와 판정의 독립이 따라온다고 보았다. 지금 띄우는 명령에는 도구 제한 인자가 없고, 세션 담당자는 꼬리표 없는 말을 사용자의 지시로 따르게 돼 있어 판정 중에 말이 끼어들 길이 생긴다 — RC24 · RC25(agent 정의로 시작하면 도구 제한이 걸린다는 것은 본체가 비대화형에서 확인) [RC25 → OQ2]
- K7 — 위험 — 숨은 가정: 배경을 패널에 모아도 승인 판정이 사람의 답을 가려낸다고 보았다. herdr mod 와 Claude Code mod 는 터미널에 글을 보낼 수 있고, 레포는 다른 프로그램이 리더 터미널에 넣은 답이 사람 답과 갈리지 않는다는 것을 재지 못한 것으로 적어 두었다 — RC23 · mods overview [RC23 → OQ17]
- K8 — 위험 — 숨은 가정: 자리별 모델 · 추론 강도 표시는 자료만 모으면 된다고 보았다. hc 목록에는 모델 · 강도 칸이 없고, 레포 규칙(판정 agent 의 모델은 리더가 고르지 않는다 · 생각 깊이는 다루지 않는다 · 모델 이름은 문서에 박지 않는다)과 있는 설정 `review_model` 에 겹친다 — RC26 · RC27. 이 규칙들은 이 작업 트리의 판이고 main 은 모델 설정 일로 바뀌었을 수 있다 [RC26 → OQ4]
- K9 — 위험 — 실패 양식: herdr 판이 바뀌어 패널이 조용히 비거나 깨지는데 대체 경로를 걷어 내 볼 길이 없다. 앱은 배경에서 새 판을 받아 다시 열 때 바뀌고 devbrew 는 herdr 판을 재지 않는다 — herdr 앱 README 94행 · RC22 [RC22 → OQ11]
- K10 — 위험 — 실패 양식: 다른 머신에서 일하는 소비자의 칸반이 빈다. 터미널 목록은 합쳐 보이지만 패널은 이 기계에서 돌아 그 머신의 git · 상태 파일을 따로 읽어야 한다 — herdr.dev/core(조사 보고 · 불확실) · 본체는 `on` 칸의 존재까지만 확인. 뒤에 설치본에서 다른 머신의 파일 읽기(1 MiB)와 명령 실행을 확인했다
- K11 — 위험 — 실패 양식: 상태 칸이 거짓을 보인다. 상태 알림(OSC 7501)을 내지 않는 옛 Claude Code, herdr 안의 tmux 에서는 상태가 오지 않는다 — herdr.dev/faq(본체 확인) · Claude Code 2.1.295 부터 지원한다는 것은 2차 자료(조사 보고). 뒤에 변경 기록 원문으로 2.1.295 를 확인했다
- K12 — 위험 — 실패 양식: 공개 갤러리 후보 위에 지으면 검토되지 않은 남의 코드를 소비자 전원에게 싣는다. mod 는 권한 제한 없이 도는 코드이고 작성자가 손을 떼면 devbrew 가 떠안는다 — herdr.dev/mods · herdr 앱 README 99행
- K13 — 위험 — 실패 양식: 도표 필수 문서를 패널에서 못 그려 둘째 보기 경로가 생긴다. 싣는 길은 herdr 설정 폴더 아래 파일뿐이라 실행 중에 그 폴더에 파일을 써 넣어야 한다 — 설치본 형 정의(본체 확인: 파일 경로로는 그린다 · 글자열 SVG 와 Mermaid 직접 그리기는 없다)
- K14 — 위험 — 실패 양식: herdr 앱이 쓰임 자료 보내기를 기본으로 켜 둔다. 필수로 하면 devbrew 소비자 전원이 그 기본값을 받는다 — herdr 앱 README 98행(본체가 읽다 찾음 · 조사 보고에는 없다)
- K15 — 위험 — 리뷰 참고 | [overdesign] #4-external-landscape — 「있는 표준은 다 따른다」 가 Kanban Guide 의 워크플로 정의 여섯과 꼭 재는 지표 넷(WIP · Throughput · Work Item Age · Cycle Time)까지 「따를 것」 으로 끌어들인다 — 사용자가 말한 목표는 현황을 따라가는 것이다. 리뷰가 낸 줄이는 길: 따를 표준을 두 층(일의 단계 분류 · 에이전트 상태 규격)으로 한정하고 정의 여섯 · 지표 넷은 설계에서 고를 재료로 내린다. 사용자가 「다 따른다」 에 지표까지 든다고 답하면 지표 넷을 요구로 올린다 (리뷰 924351d2#r1.1)
