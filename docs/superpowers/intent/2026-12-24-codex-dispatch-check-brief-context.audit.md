---
type: context-audit
payload: 2026-12-24-codex-dispatch-check-brief-context.md
created_at: 2026-12-24
session_id: 33a7ae0f-e457-415b-9461-a56aadf5a047
source: spec-distill context-build
---

# codex 를 부르는 방식 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다.

## 1. Coverage Ledger

- floor:root_problem — closed — 사용자 원문과 라운드 답으로 문제를 닫음 (@S1) (@S5)
- floor:landscape — closed — 외부 근거를 보고 부르는 방법과 방향을 고름 (@S2) (@S9)
- floor:skepticism — closed — 양쪽 논거를 보고 보완을 고름 (@S9)
- floor:blind_spot — closed — 맹점 조사의 위험 넷을 모두 막기로 함 (@S8)
- floor:open_questions — closed — 남은 결정을 설계로 넘기기로 함 (@S13)
- derived:internal_research — closed — 레포 주장을 받았으므로 그 처분을 사용자 답으로 닫는다; 사용자 답으로 닫음 (@S11) (@S12)
- derived:샌드박스 밖 통로 — closed — 앱 · MCP · 웹 검색은 샌드박스가 아니라 각자 설정이 다룬다; 사용자 답으로 닫음 (@S3) (@S8)
- derived:실행 사본의 격리와 수명 — closed — 보통 모드의 codex 는 실제 체크아웃에 서고, 임시 폴더에는 다른 리뷰어의 자료가 있다; 사용자 답으로 닫음 (@S10)
- derived:사본 안에서 테스트가 돌 조건 — closed — git worktree 에는 무시된 의존성 폴더가 없고 명령 네트워크는 닫는다; 사용자 답으로 닫음 (@S10)
- derived:결과를 받는 쪽의 계약 — closed — 답 형식을 바꾸면 추출기와 실패 판정이 함께 움직인다; 사용자 답으로 닫음 (@S5) (@S9)
- derived:바꾸는 동안의 락 이행 — closed — read-only 와 codex exec 글자를 요구하는 테스트가 있다; 사용자 답으로 닫음 (@S11) (@S12)

## 2. Budget

- 질문 라운드: 4 · agent dispatch: 6 · coverage-mapper 1 · codex 실호출: 7 (성공 7)
- 조사 호출 6/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 1 · 만든 조사 2 · 본체 직접 10)
- 사용자 종료(@S13) — 포화 판정 전

## 3. Steelman 원문

#### ST1 — codex 리뷰를 herdr 세션으로 옮기는 방향
- dispatch 입력: goal = S1(원문)과 의도 맞추기 라운드 1 답 · 전제 P1–P4 · 제약 S2–S8
  - P1: herdr 세션으로 좁은 권한의 리뷰를 끝까지 돌리고 결과를 받을 수 있다(RC22, orchestrator 도출)
  - P2: 대화형 세션은 codex exec 보다 덜 억제한다 — 자유 답 · 지켜보기 · 이어 묻기(원문, orchestrator 도출)
  - P3: herdr 가 없으면 codex 를 빼도 된다(S6)
  - P4: 안 풀 것 넷을 세션 방식에서도 막을 수 있다(orchestrator 도출)
- builder 출력: `### 조사 13` 원문
- 게이트-전 확인: 전제 충돌 1건 확인 — P2 의 「자유 답」 은 RC31 · RC33(codex exec 로 나온 결과), 「이어 묻기」 는 `codex exec resume` 과 충돌. 레포 주장 10건 모두 확인. 웹 주장은 본체가 원문으로 다시 보지 않았다
- 사용자 선택: S9 — 보완. 버림: herdr 로 옮기면 억제가 풀린다는 근거 · done 을 리뷰 성공으로 읽기 · 이어 묻기를 필수 걸음으로 두기 · codex 가 hc send 로 끝을 알리기

builder 출력 전문:

~~~~
```yaml
case_for_alternative:
  statement: "`codex exec` 를 유지하고 형식 · 권한 제약만 같은 만큼 푼다. 지켜보고 싶으면 그 `codex exec` 를 herdr 터미널 안에서 돌린다."
  strongest: |
    goal 의 세 물음(낡았나 · 형식이 가두나 · 권한이 억제하나)에 herdr 없이 답이 나온다.
    - 억제한 것은 `codex exec` 가 아니라 우리가 넘긴 인자와 프롬프트다. 자유 글 · 복사본 쓰기 · 테스트 42번 실행은 이미 `codex exec` 로 나온 결과다(기록의 RC31 · RC33). 이어 묻기는 `codex exec resume`, 지켜보기는 `--json` 과 herdr 터미널로 된다.
    - 안 풀 것 넷 가운데 권한 프로필 · 환경 변수 차단 · 앱 끄기는 두 길이 같은 설정을 쓴다. 「실패를 통과로 침」 은 `codex exec` 쪽이 싸다. 종료 코드와 `turn.failed` 가 있고, 지금 추출기가 그것으로 한도 · 인증 실패를 이미 가른다. 가장 잦은 실패가 한도(629번 중 362번)라 이 차이가 크다.
    - 대화형에서 잰 실패 셋(신뢰 질문에 멈춤 · 업데이트 질문에 멈춤 · 안 한 일이 done)은 대화형 창의 성질이다. `codex exec` 는 신뢰하지 않은 폴더에서 프로젝트 설정을 읽지 않은 채 돈다. 대화형은 신뢰하지 않음으로 띄워도 질문에 멈춰서, 신뢰를 주고 `.codex` 를 복사본에서 빼는 우회가 필요하다(RC29 · RC30).
    - 스크립트용 공식 길이고, herdr 없는 설치자도 모델 다양성을 잃지 않는다.
case_for_current:
  strongest: |
    사용자가 물은 「herdr 담당자 방식」 의 핵심은 사람과 리더가 도는 세션에 끼어들 수 있다는 것이고, `codex exec` 에는 이것이 없다.
    - 도는 중에 방향을 고치는 것은 대화형의 기능이다(Enter 로 지금 턴을 고침). `exec resume` 은 끝난 뒤에만 잇는다. 자유 리뷰 한 번이 500초 · 5시간 한도의 약 30% 이므로, 잘못 가는 리뷰를 중간에 돌리는 값이 전보다 커졌다.
    - herdr-core 공식 쪽의 대표 예가 Claude Code 가 `hc run --bg --name review codex "review …"` 로 codex 리뷰어를 띄우고 `hc wait` 로 기다리는 것이다. 상태는 화면 짐작이 아니라 프로그램이 스스로 알린 값이다. 공식 codex 문서와 어긋난다기보다, 스크립트용 길과 agent 가 agent 를 부리는 길이 따로 있는 것이다.
    - 이 컴퓨터에서 좁은 권한 · 상태 알림 · 결과 파일까지 됐고(RC22), 시작 질문 둘은 설정으로 사라졌다(RC23 · RC29). 안 한 일이 done 이 된 실행은 누구 말을 따를지 첫 글에 적지 않은 것이었다. 이 레포의 세션 꼬리에는 그 문장이 이미 있다.
    - 지휘 문서의 세션 규칙(과제는 파일로 · 결과는 파일로 · 상태는 근거가 아님)을 그대로 쓰므로 codex 만의 특별한 통로가 하나 줄어든다. 사용자는 `codex exec` 추천을 보고도 이 길을 골랐다(S2).
premise_refutation:
  hits: [P2]
  why: |
    P2 의 일부만 반증된다. P2 는 대화형이 `codex exec` 「보다 덜 억제한다」 고 하고 근거로 셋을 든다.
    - 「자유롭게 답하고」: docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md 의 「확인 RC31」 · 「확인 RC33」 과 충돌한다. 자유 글 · 복사본 쓰기 · 명령 42번은 `codex exec` 로 돌린 실행이다. 두 길의 차이가 아니라 프롬프트와 권한의 차이다.
    - 「이어 물을 수 있다」: https://learn.chatgpt.com/docs/non-interactive-mode.md 의 `codex exec resume <SESSION_ID>` 와 충돌한다. `codex exec` 도 이어 묻는다. 오히려 대화형에서 이어 시킨 일은 한 번 무시됐다(같은 상태 파일 「확인 RC24」).
    - 남는 것: 도는 중에 방향 고치기와 사람이 그 세션에 직접 말하기. 「지켜보고」 는 `--json` 과 herdr 터미널로 `codex exec` 에서도 되므로 편의의 차이다.
    P1 · P3 · P4 와 직접 충돌하는 근거는 찾지 못했다.
premise_list_challenge: |
  1. P1 은 근거보다 넓게 적혔다. RC22 로 잰 것은 21초짜리 첫 일이다. 실제 크기의 리뷰(RC31, 210초 · 500초)는 둘 다 `codex exec` 로 돌았다. herdr 세션으로 실제 크기의 리뷰를 끝까지 돌린 기록은 없다. 반증은 아니고 확인 안 된 것이다.
  2. 빠진 전제: 「한도 · 인증 · 모델 오류로 끊긴 세션을 완료와 가를 수 있다.」 가장 잦은 실패인데 대화형에서 재지 않았다. 훅은 한도로 멈춘 뒤 `Stop` 이 돌지 않는다는 보고가 열려 있고, 세션 기록의 형식은 안정된 인터페이스가 아니라고 문서가 적는다. P4 의 넷째(실패를 통과로 침)가 여기에 달려 있다.
  3. 빠진 전제: 「리뷰를 부르는 자리에서 `hc` 를 쓸 수 있다.」 지휘 문서는 herdr 유무를 리더 세션 기준으로 정하고, 품질 게이트 담당자는 하위 agent 로 돌린다. 하위 agent 안에서 띄운 codex 의 부모 · 수명 · 정리는 재지 않았다.
  4. P2 는 「대화형 세션은 도는 중에 방향을 고치고 사람이 끼어들 수 있다」 로 좁히는 편이 맞다. 자유 글과 권한 풀기의 이득은 herdr 의 이득으로 적지 않는다.
  5. trigger 가운데 공식 문서 부분은 S2 를 고를 때 이미 조사돼 있었다(조사 2, 라운드 1). S2 뒤에 새로 나온 것은 대화형 실측(RC23 · RC24 · RC29)과 `codex exec` 의 자유 형식 결과(RC31)다. OQ9 를 사용자에게 다시 묻는다면 이 새 사실이 이유다.
  6. herdr 가 없을 때 `codex exec` 로 돌아가는 길은 S6 가 닫았으므로 대안으로 내지 않았다. 그 결과 herdr 없는 설치자의 리뷰에는 모델 다양성이 없다.
  7. 한계: 나는 codex 와 hc 를 돌리지 않았다. 기록의 RC 실측은 상태 파일에 적힌 대로 읽었고 다시 재지 않았다. 웹은 요약 도구를 거쳐 읽었다. `hc wait` 의 종료 코드와 시간 제한은 공개 문서에서 찾지 못했다.
recommendation: refined
refined_takes: |
  - herdr 세션(`codex --no-daemon`)을 리뷰의 길로 둔다. 까닭은 도는 중 방향 고치기와 사람이 끼어들기로 적는다.
  - 완료는 결과 파일로만 판정한다. 이번 실행에서 새로 생긴 파일이고 끝까지 썼다는 표시가 있어야 「돌았다」 다. 없으면 상태가 done 이어도 「돌지 못했다」 다. 지금의 「결과가 확인되지 않으면 통과가 아니다」 판정을 그대로 옮긴다.
  - 기다림에는 시간 제한을 두고, 멈춤 · 시간 초과 · 한도를 「돌지 못했다」 로 알린다.
  - 시작 질문을 없애는 설정, 권한 프로필, 환경 변수 차단, `.codex` · `.agents` 를 뺀 복사본을 띄우는 자리 하나에 모은다.
  - 첫 글에 누구의 말을 따를지 적는다(지휘 문서의 세션 꼬리와 같은 문장).
  - 설계를 굳히기 전에 둘을 잰다: herdr 세션으로 실제 크기의 리뷰 한 번, 한도에 걸린 세션의 모습. 둘째를 완료와 가를 수 없으면 OQ9 를 다시 연다.
refined_drops: |
  - herdr 로 옮기면 억제가 풀린다는 근거(P2 의 자유 글 · 이어 묻기). 억제는 형식 문구와 읽기 전용을 푸는 데서 풀린다.
  - `hc` 의 done 을 리뷰 성공으로 읽는 것.
  - 이어 묻기를 리뷰의 필수 걸음으로 두는 것. 첫 글 하나로 끝나게 하고 이어 묻기는 필요할 때만 쓴다.
  - codex 가 `hc send` 로 끝을 알리는 공식 예의 꼴. 샌드박스 안에서는 `hc` 가 막힌다(RC25).
evidence:
  - url: "https://learn.chatgpt.com/docs/non-interactive-mode.md"
    supports: alternative
    claim: "codex exec 는 CI · 머지 전 검사 · 예약 작업처럼 스크립트에서 부르는 길이다. resume 으로 앞 실행을 잇고(작업 폴더와 샌드박스 권한을 물려받음), --json 은 turn.completed · turn.failed 를 내며, -o 는 마지막 글을 파일에 쓴다. 프로젝트 설정과 프로젝트 MCP 서버는 신뢰한 프로젝트에서만 읽힌다."
    touches: [P2, P4]
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://www.developersdigest.tech/blog/codex-cli-0-169-exec-trust-side-chats-2026"
    supports: alternative
    claim: "0.169.0 부터 codex exec 는 쓰기 샌드박스를 주어도 신뢰하지 않은 폴더의 프로젝트 설정 · MCP 서버를 끈 채로 둔다(릴리스 글 인용). 글쓴이의 실행은 로그인에서 멈춰 모델 쪽 동작은 확인하지 못했다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: secondary
    checked_at: "2026-12-24"
    version: "0.169.0"
    certainty: uncertain
  - url: "https://herdr.dev/core/"
    supports: current
    claim: "herdr-core 공식 쪽의 예가 Claude Code 가 `hc run --bg --name review codex \"review … Done: hc send $HC_TERMINAL_ID\"` 로 codex 리뷰어를 띄우고 `hc wait review` 로 기다리는 것이다. 상태는 프로그램이 OSC 7501 로 알린 값이고 화면을 읽어 짐작하지 않는다."
    touches: [P1]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-core"
    supports: both
    claim: "프로그램이 working · done · blocked · error 를 스스로 알리면 herdr-core 는 그대로 저장하고, 알리지 않는 프로그램에는 상태가 없다. 띄운 agent 는 기본으로 부모와 함께 끝난다. 이 쪽에는 `hc wait` 의 종료 코드 설명이 없다."
    touches: [P1, P4]
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/prompting.md"
    supports: current
    claim: "codex CLI 에서 Enter 는 도는 턴의 방향을 고치고 Tab 은 다음 턴에 줄 세운다. 도는 중에 방향을 고치는 것이 대화형에 남는 고유한 이득이다."
    touches: [P2]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/app-server.md"
    supports: alternative
    claim: "자동화 · CI 에는 Codex SDK 를 쓰라고 안내한다. app-server 의 turn/completed 는 completed · interrupted · failed 셋 중 하나를 준다. 기계가 읽는 끝 상태는 프로그램용 길에 문서로 있다."
    touches: [P4]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/21160"
    supports: alternative
    claim: "한도로 멈추면 Stop 훅이 돌지 않는다는 이슈가 열려 있고, 2026년 10월에는 용량 오류에서도 같다는 댓글이 있다. 세션이 끝났는지를 훅으로만 보면 한도로 끊긴 리뷰를 놓칠 수 있다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://hackernoon.com/how-i-made-codex-cli-resume-itself-after-hitting-a-usage-limit"
    supports: current
    claim: "대화형 세션도 세션 기록의 task_complete 와 그 오류의 usage_limit_exceeded 로 한도에 끊긴 턴을 가른 실제 사례가 있다. 한 개발자의 글이고 공식 문서가 아니다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/hooks.md"
    supports: alternative
    claim: "세션 기록의 형식은 훅이 기댈 안정된 인터페이스가 아니고 바뀔 수 있다. 세션 기록으로 완료 · 한도를 가르면 codex 판이 바뀔 때 깨질 수 있다."
    touches: [P4]
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions.md"
    supports: both
    claim: "권한 프로필은 폴더별 읽기 · 쓰기 · 차단과 명령의 네트워크를 정하고, 작업 폴더의 .git · .agents · .codex · .aws 는 기본으로 읽기 전용이다. 이 쪽은 codex exec 를 따로 말하지 않는다. 두 길에서 같은 프로필이 먹었다는 것은 이 컴퓨터의 실측(RC22 와 codex exec 500초 실행)이 근거다."
    touches: [P4]
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2408.02442"
    supports: both
    claim: "형식 제약이 엄할수록 추론 성능이 떨어진다는 연구다. 자유 글을 고른 S5 를 받쳐 주지만 대화형과 codex exec 를 가르지는 않는다. 코드 리뷰를 잰 것이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
repo_claims:
  - id: RC36
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "확인 RC31"
    line: 1913
    claim: "실제 크기의 리뷰 비교 둘(지금 형식 210초 · 자유 형식 500초)은 모두 `codex exec` 로 돌았다. 자유 글과 복사본 쓰기가 `codex exec` 에서 이미 됐다는 기록이다."
    touches: [P1, P2]
    decides: [OQ9]
  - id: RC37
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "확인 RC22"
    line: 1628
    claim: "herdr 세션 실측은 버릴 레포에서 21초에 끝난 첫 일이다. 좁은 권한 · 상태 알림 · 결과 파일은 확인됐고, 실제 크기의 리뷰를 끝까지 돌린 기록은 아니다."
    touches: [P1]
    decides: [OQ9]
  - id: RC38
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "362번은 `usage_limit_exceeded` 로 결과 없이 끝났고"
    line: 164
    claim: "이 컴퓨터의 리뷰 실행 629번 가운데 362번이 한도로 끝났다. 가장 잦은 실패인데, 대화형 세션이 한도에 걸렸을 때의 모습은 상태 파일의 herdr 실측(RC22–RC25 · RC29)에 없다."
    touches: [P4]
    decides: [OQ3, OQ9]
  - id: RC39
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "def failure_event_text"
    line: 242
    claim: "`codex exec --json` 의 `turn.failed` 글과 stderr 로 한도 · 인증 · 과부하 등을 가른다. herdr 세션으로 옮기면 이 입력이 없어져 실패 사유 가르기를 새로 정해야 한다."
    touches: [P4]
    decides: [OQ6, OQ9]
  - id: RC40
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "#### codex 결과 판정 (러너가 돌고 난 뒤)"
    line: 651
    claim: "산출물이 없거나 비었거나 `meta.codex_failed: false` 가 확인되지 않으면 통과로 읽지 않는다. 종료 코드 0 도 성공 신호가 아니라고 적는다. herdr 의 done 에도 같은 원칙을 적용할 자리다."
    touches: [P4]
    decides: [OQ3, OQ6]
  - id: RC41
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Direct codex invocation — no per-call timeout"
    line: 242
    claim: "지금 러너에는 호출별 시간 제한이 없고 Bash 도구의 시간 제한에 기댄다. 질문 창에 멈출 수 있는 대화형 세션으로 옮기면 기다림의 시간 제한을 새로 두어야 한다."
    touches: [P4]
    decides: [OQ3, OQ6]
  - id: RC42
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "담당자는 대화형 세션으로 띄운다"
    line: 100
    claim: "지휘의 세션 담당자는 헤드리스가 아니라 대화형으로 띄운다. 까닭은 사용자가 그 세션에 직접 말하고, 물음으로 멈춘 세션이 답을 받아 이어 가는 것이다. herdr 방향의 이득도 이 까닭과 같다."
    touches: [P2]
    decides: [OQ9]
  - id: RC43
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "띄울 때 받은 첫 줄과 <hc from=…> 꼬리표가 붙은 글은 리더나 다른 세션이 보낸 것이다"
    line: 120
    claim: "세션 꼬리는 누구의 글을 지시로 따를지 첫 글에 적는다. 이어 시킨 말을 codex 가 다른 agent 의 보고로 본 실행(RC24)에는 이 문장이 없었다. codex 에 이 문장을 준 실행은 상태 파일에 없다."
    touches: [P2]
    decides: [OQ9]
  - id: RC44
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "| 품질 게이트 담당자 | 하위 agent — 지금 그대로 |"
    line: 13
    claim: "품질 게이트 담당자는 하위 agent 로 돌고, hc 가 있다는 판정은 리더 세션 기준이다(17행). 하위 agent 안에서 codex 세션을 띄우는 경우는 이 문서가 정하지 않는다. 14행은 codex 를 있는 러너로만 부르라고 하므로 옮기면 함께 고쳐야 한다."
    touches: [P1, P3]
    decides: [OQ6, OQ9]
  - id: RC45
    path: "plugins/quality-gates/tests/test_sandbox_enforced.sh"
    anchor: "`-s read-only`는 Law 2 codex 격리의 유일한 기둥이다. 인자화·완화 금지."
    line: 13
    claim: "이 테스트는 `codex exec` 호출을 찾아 실제 인자가 `-s read-only` 인지 본다. 권한을 풀면 어느 길이든 바꿔야 하고, herdr 세션으로 옮기면 호출을 찾는 기준(`codex exec` 글자)도 맞지 않게 된다."
    touches: [P4]
    decides: [OQ3, OQ6]
```
~~~~

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-24) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-24)

## 5. 프로세스 로그

- round 1: a · b — 부르는 방법 · 웹과 비밀 · 한도 초기화를 정함
- round 2: a · b — 답 형식 · herdr 없을 때 · 문서 리뷰 · 막을 위험을 정함
- round 3: a · b — 양쪽 논거를 보고 herdr 방향을 보완으로 정함
- round 4: b — 복사본 · 지울 것 · 옮기는 순서 · 조사 마무리를 정함. 이어서 설계 하나로 가기로 함

- 대체됨: 읽기 전용이 앱 도구의 쓰기도 막을지 모른다 → 샌드박스는 명령만 묶고 앱 · MCP · 웹 검색은 따로 끈다 (조사 3)
- 대체됨: 대상 레포의 글은 `project_doc_max_bytes=0` 으로 지시에서 빠진다 → AGENTS.md 만 빠지고 레포 스킬은 실린다 (조사 7)
- 대체됨: herdr 는 화면을 읽어 codex 상태를 짐작한다 → 그것은 이름이 비슷한 다른 도구의 설명이고, herdr-core 는 codex 가 스스로 알리는 상태를 쓴다 (조사 8)

- 확인 RC1 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — `codex sandbox -P :read-only -C <버릴 worktree> -- <탐침>`(codex-cli 0.177.3, macOS, 모델을 부르지 않음)로 쟀다: worktree · /tmp · $TMPDIR 쓰기가 모두 막히고, tempfile 을 쓰는 unittest 가 실패한다. git status · git diff 는 된다
- 확인 RC2 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — 같은 탐침을 `-P :workspace` 로, 홈 아래의 버릴 레포 안 worktree 와 따로 뜬 clone 두 자리에서 쟀다: 그 폴더 · /tmp · $TMPDIR 쓰기와 tempfile unittest 가 되고, 원래 레포 폴더와 홈 폴더 쓰기 · 인터넷 접속은 막힌다. 그 폴더 자신의 git 커밋과 새 worktree 만들기도 막힌다(.git 보호). 하위 폴더에 새로 `git init` 한 레포의 커밋은 된다
- 확인 RC3 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — 두 프로필 모두 `~/.ssh` 폴더 목록을 읽는다. `gh auth token` 은 두 프로필 모두 샌드박스 안에서 토큰을 찾지 못했다
- 확인 RC4 — 확인 — shared/codex/detect_codex.sh#`# 5. All checks pass` — 감지기는 끄기 스위치 · 재귀 · 설치 · 로그인만 보고 한도를 보지 않는다. `codex app-server` 의 `account/rateLimits/read` 는 모델을 부르지 않고 5시간 창 21% · 주간 창 100%(`ordinaryUsageAllowed: false`)와 풀리는 시각을 냈다
- 확인 RC5 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — `codex features list` 에 `apps` · `plugins` · `hooks` 가 stable · 켜짐으로 있고, `codex exec --help` 에 `--disable <FEATURE>` 가 있다. 러너는 이것을 넘기지 않는다. 끈 효과는 아직 재지 않았다
- 확인 RC6 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`**P0 — project_dir.**` — 보통 모드의 codex 는 사용자의 실제 체크아웃에 서고, 예외는 범위 모드의 리뷰 트리 하나다(조사 1 의 RC6)
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#`make_detached_worktree` — 일회용 worktree 를 `<레포>/.claude/worktrees/qg-<이름>-<세션>` 에 만들고 같은 이름이면 지우고 다시 만든다. codex 전용 사본에는 다른 이름이 필요하다(조사 1 의 RC7)
- 확인 RC8 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`리뷰어가 읽는 동안 트리가 바뀌지 않고` — 범위 모드의 리뷰 트리는 모든 리뷰어가 함께 읽는다(조사 1 의 RC8)
- 확인 RC9 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`RV="$(mktemp -d "${TMPDIR:-/tmp}/qg-run.XXXXXX")"` — 다른 리뷰어의 자료가 $TMPDIR 아래에 있어, 임시 폴더를 통째로 열면 codex 가 그것도 쓸 수 있다(조사 1 의 RC9)
- 확인 RC10 — 확인 — shared/codex/codex_jsonl.py#`extract_last_agent_message` — 마지막 답 하나만 읽고 앞의 중간 글은 버린다(조사 1 의 RC2)
- 확인 RC11 — 확인 — shared/codex/codex_findings_to_yaml.py#`parse_fenced_json` — 펜스 JSON 이나 통째 JSON 만 푼다. 자유 글은 이 추출기로 읽을 수 없다(조사 1 의 RC3)
- 확인 RC12 — 확인 — shared/docreview/scripts/run_docreview_codex_reviewer.sh#`print("\n<document>\n" + doc + "\n</document>")` — 문서 리뷰는 경계 값 없는 태그로 문서를 감싸고, 코드 리뷰는 경계 값을 쓴다(조사 1 의 RC5)
- 확인 RC13 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#`in a read-only sandbox.` — 프롬프트가 읽기 전용이라 파일을 고치지 말라고 한다. 문서 리뷰 프롬프트도 같다. 권한만 풀면 이 문장이 남는다(조사 1 의 RC23)
- 확인 RC14 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`인자화·완화 금지` — 테스트가 read-only 를 글자로 요구한다(조사 1 의 RC14)
- 확인 RC15 — 확인 — plugins/quality-gates/tests/lib/codex_observation.sh#`OBS_INVOKE=` — 호출 찾기가 `codex exec` 글자에 걸려 있어 다른 연결 방식은 보지 못한다(조사 1 의 RC15)
- 확인 RC16 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#`'있는 codex 러너로만'` — 지휘 문서의 그 문장을 테스트가 고정한다(조사 1 의 RC16 · RC17)
- 확인 RC17 — 확인 — shared/codex/runner_common.sh#`**지금 이 함수를 부르는 러너는 없다.**` — plugins · shared 의 `git grep` 에서도 부르는 곳이 없다(조사 1 의 RC20)
- 확인 RC18 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 이 컴퓨터의 `codex exec --help` 는 `-c, --config` 를 Deprecated 라 적고 전용 플래그나 config.toml 을 권한다. 조사 1 의 웹 근거(EV8, 불확실)가 어긋난다고 한 자리이고, 설치된 판의 도움말이 맞다
- 확인 RC19 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — `codex sandbox -P devbrew` 에 `:workspace` 를 잇는 프로필(공용 임시 폴더 둘은 read, codex 전용 임시 폴더는 write, `~/.ssh` 와 `~/.codex/auth.json` 은 deny)을 주고 레포 안 worktree 에서 쟀다: 복사본 · 전용 임시 폴더 쓰기, tempfile unittest, git status 는 되고, 원래 레포 · /tmp · 원래 $TMPDIR 쓰기, 인터넷, 두 비밀 자리 읽기는 막힌다. git 의 xcrun 경고도 없다. 모델을 부르는 실행에서는 아직 재지 않았다
- 확인 RC20 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`project_doc_max_bytes=0` — `codex debug prompt-input` 으로 쟀다: 이 값은 대상 레포의 AGENTS.md 를 빼지만, 대상 레포의 `.agents/skills` 와 `.codex/skills` 스킬 이름은 developer 지시에 그대로 실린다. `--disable apps --disable plugins --disable hooks` 를 더해도 남고, `skills.include_instructions=false` 를 더하면 빠진다(그때 개인 스킬 안내도 함께 빠진다)
- 확인 RC21 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 이 컴퓨터의 codex 설정에는 Slack · Google Calendar · computer-use 를 포함한 플러그인과 MCP 서버 둘, 모든 이벤트의 개인 훅이 있고, 러너는 이것을 끄지 않는다. 리뷰 실행에서 훅이 실제로 도는지는 재지 않았다
- 확인 RC22 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — `hc run --bg … codex --no-daemon` 으로 버릴 레포에서 실제로 돌렸다(codex-cli 0.177.3 · hc 0.1.23): codex 는 idle · done · blocked 상태를 herdr-core 에 스스로 알리고 `hc wait` 가 그것으로 돌아온다. 첫 일은 21초에 끝나 결과 파일을 전용 임시 폴더에 썼다. 세션 기록의 권한은 넘긴 프로필 그대로였다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 처음 보는 폴더에서는 신뢰 질문에서 멈추고(기록 `startup/trust` blocked, `hc wait` 는 돌아오지 않고 시간 초과), 답은 사용자 설정에 저장된다고 적혀 있다. `-c 'projects={"<경로>"={trust_level="trusted"}}'` 표 꼴이면 질문 없이 뜨고 `~/.codex/config.toml` 은 바뀌지 않았다. 점을 이은 키 꼴로는 넘어가지 못했다. trusted 로 두면 대상 레포의 `.codex` 설정이 켜질 수 있다(조사 3, 재지 않음)
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — `hc send` 로 이어 시킨 일을 codex 가 다른 agent 의 보고로 보고 하지 않았다. 상태는 done 이었다. 첫 글에 누구의 말을 따를지 적지 않은 실행이다. done 은 시킨 일을 했다는 뜻이 아니다
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`보내기가 거절되면` — 샌드박스 안에서는 `hc ls` · `hc run` 과 herdr 소켓 직접 연결이 모두 막힌다. 그래서 herdr 로 샌드박스 밖 프로그램을 띄우지 못하고, codex 가 `hc send` 로 끝을 알리지도 못한다
- 확인 RC26 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — `--disable plugins` 를 주어도 사용자 설정의 MCP 서버(node_repl)는 뜨려 했다. MCP 서버는 따로 꺼야 한다
- 확인 RC27 — 반증 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 조사 9 의 추론(신뢰한 레포의 `sandbox_mode` 한 줄이 권한 프로필을 끈다)은 codex-cli 0.177.3 에서 맞지 않았다. `codex debug prompt-input` 으로 쟀다: `-c` 로 준 프로필이 있으면 workspace-write 그대로였다. 프로필을 주지 않은 대조는 danger-full-access 가 되었다
- 확인 RC28 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`project_doc_max_bytes=0` — 신뢰한 레포의 `.codex/config.toml` 에 적힌 `developer_instructions` 는 codex 지시에 그대로 실린다. 신뢰하지 않음이면 실리지 않는다. `project_doc_max_bytes=0` 은 이것을 막지 않는다
- 확인 RC29 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 신뢰하지 않음(표 꼴)으로 띄워도 「Open restricted」 창에서 멈춘다(`startup/trust` blocked). 새 판이 있으면 업데이트 질문에서도 멈춘다(`startup/update` blocked) — `check_for_update_on_startup=false` 로 사라졌다. 두 창 모두 `status` 는 비어 있었다
- 확인 RC30 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-C "$PROJECT_DIR"` — 복사본에서 `git sparse-checkout set --no-cone '/*' '!.codex/' '!.agents/'` 로 두 폴더를 빼고 신뢰함으로 재면 레포가 심은 지시문과 스킬 이름이 모두 사라졌다(빼지 않은 대조에서는 둘 다 실렸다). git status 는 깨끗하고 파일은 `git show` 로 읽힌다. 개인 스킬은 그대로 실린다
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-inputs/truth/truth.json#`A-pr388` — 같은 범위(#388, 알려진 결함 11개)를 `codex exec` 로 한 번씩 돌렸다(codex-cli 0.177.3, 오늘 17:12). 지금 형식 · 읽기 전용: 9개(그중 A388-4 는 부분), 210초, 입력 2.69M 토큰. 자유 형식 · 복사본 쓰기: 7개, 500초, 입력 8.78M 토큰. 맞춤 판정은 본체가 형식을 아는 채로 했다
- 확인 RC32 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-inputs/match/tally-codex.json#`C-pr388` — 12월 19일의 지금 형식 실행은 같은 범위에서 7개를 맞췄다. 지금 형식끼리도 7과 9로 갈리므로 RC31 의 차이로 형식의 우열을 가르지 못한다. 정답은 지금 형식을 포함한 옛 구성이 잡은 것이라 지금 형식에 유리하다
- 확인 RC33 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#`Do not output any text after the closing fence.` — 자유 형식은 테스트와 재현을 실제로 돌리고(명령 42번, 지금 형식 18번), 막을 것 5행과 덜 급한 것 8행을 나눴다. 지금 형식은 13개 가운데 12개를 막는 등급으로 냈다. 자유 형식만 낸 지적이 있고(예: 설정 오류 사유가 stdout 으로 나오는 계약) 참인지는 따로 확인하지 않았다
- 확인 RC34 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 세션 기록의 한도 수치로 나누면 5시간 한도에서 지금 형식은 약 15–18%, 자유 형식은 약 29–32% 를 썼다(두 실행이 겹쳐 돌아 몫은 어림값). 17:21 에 52% 를 썼고 22:08 에 풀린다. 같은 시간에 다른 세션의 머지 전 리뷰도 codex 를 썼다
- 확인 RC35 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 가짜 값을 넣은 `PROBE_API_KEY` · `PROBE_TOKEN` · `PROBE_PLAIN` 으로 codex 에게 `env` 를 돌리게 했다(codex-cli 0.177.3, 세 번). 기본값은 셋 다 보였고, `-c shell_environment_policy.ignore_default_excludes=false` 는 KEY · TOKEN 이름 둘만 빠졌고, `-c shell_environment_policy.inherit="core"` 는 셋 다 빠졌다. 이름이 평범한 비밀은 앞의 설정으로는 남는다
- 확인 RC46 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 한도 오류(429 usage_limit_reached)를 돌려주는 가짜 서버에 codex 를 붙여 herdr 세션으로 띄웠다(codex-cli 0.177.3 · hc 0.1.23, 두 번). 상태는 idle → working → `error` 로 바뀌고 done 이 되지 않았다. 띄운 쪽에는 「hit an error」 알림이 왔다. `hc wait` 는 이때도 종료 코드 0 이고, 사유는 JSON 의 `status: error` 에만 있다. 진짜 서버의 한도 오류로는 재지 않았다
- 확인 RC47 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 띄우자마자 `hc wait` 를 부르면 일을 시작하기 전의 idle 을 보고 1초 만에 돌아온다(turn 0). turn 이 1 이상인지와 결과 파일을 함께 봐야 한다. `hc wait` 의 기본 시간 제한은 180초다(`hc wait --help`)
- 확인 RC36 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md#`확인 RC31` — 주장과 일치
- 확인 RC37 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md#`확인 RC22` — 주장과 일치
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-intent.md#`usage_limit_exceeded` — 주장과 일치. 빠졌던 한도 세션은 RC46 에서 쟀다
- 확인 RC39 — 확인 — shared/codex/codex_findings_to_yaml.py#`def failure_event_text` — 주장과 일치
- 확인 RC40 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`codex 결과 판정` — 주장과 일치
- 확인 RC41 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`no per-call timeout` — 주장과 일치
- 확인 RC42 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`담당자는 대화형 세션으로 띄운다` — 주장과 일치
- 확인 RC43 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`꼬리표가 붙은 글은` — 주장과 일치
- 확인 RC44 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`| 품질 게이트 담당자 |` — 주장과 일치
- 확인 RC45 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`Law 2 codex 격리의 유일한 기둥` — 주장과 일치
- 확인 RC106 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`다른 전제 각도 — codex` — 주장과 일치
- 확인 RC115 — 확인 — shared/codex/runner_common.sh#`호출 자체는 여기 넣지 않는다` — 주장과 일치. 공통 자리에 모으지 않은 까닭은 테스트의 스캐너다
- 확인 RC124 — 확인 — shared/codex/prompt-preamble.md#`<파일 전체>` — 내용은 주장과 맞고 앵커 「P21 세 문장」 은 조사자가 줄여 쓴 말이다
- 확인 RC129 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`Law 2 codex 격리의 유일한 기둥` — 주장과 일치
- 확인 RC170 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`project_dir=$(pwd)` — 보통 모드의 codex 는 사용자의 실제 작업 폴더에 선다
- 확인 RC172 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#`make_detached_worktree` — 범위 모드의 트리는 레포 안 worktree 이고 커밋된 상태만 담는다
- 확인 RC173 — 확인 — plugins/quality-gates/scripts/seal-worktree.sh#`워크트리 생성 없이` — 작업 폴더의 수정 · 삭제 · 추적 안 된 파일을 커밋 하나로 묶고, `qg-worktree.sh create-head` 가 그 커밋으로 복사본을 만든다. `differential-test.md` 의 보통 · 토픽 · 범위 갈래가 모두 이 길을 쓴다. 앞 조사가 놓친 것을 brief 리뷰가 짚었다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 14건(채택 13 · 버림 1) · 열린 채 남은 항목 1건(91725a35#r2.1 — 머리의 「전부 잠정」 줄. 확정하면 지운다)
- 라운드 3 의 지적 다섯은 모두 문서에 반영했다. 추가 라운드를 열지 않아 그 수정은 다시 검토되지 않았다
- codex: 라운드 1 · 2 있음 · 라운드 3 없음 — 사용 한도(exit_nonzero · quota) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:exit_nonzero(라운드 3 — 사용 한도에 걸려 결과를 내지 못했다)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (부르는 방법):
  > "herdr 세션으로 옮기기 — codex 리뷰를 부르는 방법"
- **S3** ☑ 선택 (웹 검색과 비밀):
  > "둘 다 열고 비밀만 막기 — 디스크 읽기와 웹 검색을 열고 비밀 자리만 못 읽게 한다"
- **S4** ☑ 선택 (한도 초기화):
  > "초기화하고 비교 — 한도 초기화를 직접 한 뒤 지금 형식과 자유 형식을 비교한다"
- **S5** ☑ 선택 (답 형식):
  > "자유 글 — codex 는 자유롭게 쓰고 Claude 가 지적을 목록으로 옮기며 원문도 남긴다"
- **S6** ☑ 선택 (herdr 없을 때):
  > "빼고 알리기 — herdr 가 없으면 codex 없이 리뷰를 끝내고 돌지 못했다는 것과 herdr 설치 방법을 알린다"
- **S7** ☑ 선택 (문서 리뷰):
  > "기준 없이 돌리기 — 문서 리뷰에서도 지금처럼 늘 부르고, 한도에 걸리면 알리고 넘어간다"
- **S8** ☑ 선택 (막을 위험):
  > "넷 다 막기 — 레포가 심는 지시 · 환경 변수의 키 · PR 댓글로 나가는 비밀 · 멈춤이나 안 한 일을 끝남으로 읽는 것"
- **S9** ☑ 선택 (herdr 방향):
  > "보완 — herdr 로 옮기되 이유는 도중에 끼어들 수 있다는 것으로 바로잡고, 완료는 결과 파일로 판정하고, 시간 제한을 두고, 이어 묻기는 필요할 때만 한다. 구현할 때 실제 크기의 리뷰를 한 번 돌려 확인한다"
- **S10** ☑ 선택 (복사본):
  > "의존성 폴더만 더 — 모든 리뷰에 복사본을 만들고 커밋하지 않은 변경도 넣는다. git 이 무시하는 것 가운데 의존성 폴더만 읽기용으로 이어 주고 .env 는 뺀다"
- **S11** ☑ 선택 (지울 것):
  > "다 지우고 새로 조금만 — 쓸모없어진 스크립트와 테스트를 모두 지우고 안 풀 것 넷과 비밀 차단만 새 테스트로 지킨다"
- **S12** ☑ 선택 (옮기는 순서):
  > "코드 리뷰 먼저 — 첫 PR 에서 코드 리뷰만 옮겨 실제 리뷰로 확인하고, 둘째 PR 에서 나머지 셋을 옮기며 옛 것을 지운다"
- **S13** ☑ 선택 (조사 마무리):
  > "마치고 설계로 — 남은 구체적인 방법은 설계에서 정한다. 조사가 충분한지 따로 판정하는 단계는 건너뛴다"
- **S14** ☑ 선택 (나누기):
  > "설계 하나로 — 설계문서는 하나로 쓰고 구현만 PR 두 개로 나눈다"
- **S15** ☑ 선택 (herdr 로 옮기는 이유):
  > "herdr 유지, 이유만 바로잡기 — 이유를 「사람이 같은 화면에서 지켜보고 직접 말할 수 있다」로 바꾸고, SDK로도 끼어들 수 있다는 사실을 조사 절에 적습니다."
- **S16** ☑ 선택 (커밋 안 한 변경):
  > "커밋 범위 리뷰만 예외 — 커밋 범위를 리뷰할 때는 끝 커밋만 담은 복사본을 쓰고, 그 밖의 리뷰에만 커밋 안 한 변경을 넣습니다."
- **S17** ☑ 선택 (웹 검색의 범위):
  > "끄는 설정 우선, 종류별로 정하기 — 리뷰 종류별로 허용 범위를 정하고, 사용자가 웹을 꺼 두면 그 설정을 우선합니다. 웹을 안 쓰던 리뷰를 새로 허용할지는 설계에서 정합니다."
- **S18** ☑ 선택 (결과 파일):
  > "결과 파일 보호를 조건으로 — 테스트가 결과를 만들거나 바꾸지 못하게 하는 방법과 이번 실행의 결과인지 확인하는 방법을 설계에서 정합니다. 확인 못 하면 리뷰 실패로 남깁니다."
- **S19** ☑ 선택 (끼어들기):
  > "사용자만 — Claude는 처음 글을 보내고, 멈췄거나 결과 파일이 없을 때 끝내라고 재촉하는 것까지만 합니다."
- **S20** ☑ 선택 (herdr 터미널 밖):
  > "hc 명령만 있으면 띄우기 — herdr 터미널 밖에서도 띄웁니다. 되는지는 설계에서 재고, 명령이 없을 때만 codex를 빼며 설치 방법을 알립니다."
- **S21** ☑ 선택 (권한 확인):
  > "권한 확인 못 하면 중단 — 실제로 적용된 제한을 확인하고, 확인하지 못하면 codex를 실행하지 않고 실패로 남깁니다. 문서의 단정한 문장도 「이 컴퓨터에서 시험한 조합」으로 좁힙니다."
- **S22** ☑ 선택 (복사본 내용):
  > "리뷰가 보는 코드와 똑같이 — 브랜치 리뷰는 현재 커밋만, 토픽 리뷰는 합친 코드, 커밋 범위 리뷰는 끝 커밋, 나머지는 커밋 안 한 변경까지 넣습니다."
- **S23** ☑ 선택 (세션 정리):
  > "남은 세션 종료까지 조건으로 — 부른 쪽이 끝나거나 시간이 초과된 뒤에도 세션이 남는지 재고, 남은 세션을 끝낸 뒤 복사본을 치우는 방법을 설계에서 정합니다."
- **S24** ☑ 선택 (복사본 도구):
  > "있는 스크립트 이어 쓰기 — 조사 줄을 사실대로 고치고, 있는 스크립트를 기본안으로 둡니다. 설계에는 codex용 이름 · 의존성 폴더 잇기 · 치우는 때만 남깁니다."
- **S25** ☑ 선택 (스크립트 자리):
  > "함께 쓰는 길을 설계 목록에 — 두 플러그인이 함께 쓰도록 shared/ 로 옮길지와 브랜치 리뷰용 길을 어떻게 더할지를 설계에서 정합니다. 이어 쓴다는 기본안은 그대로입니다."
- **S26** ☑ 선택 (결과 받는 법):
  > "마지막 답 받기를 첫 후보로 — codex의 Stop 훅이 넘기는 마지막 답을 받아, 부른 쪽이 codex가 못 쓰는 자리에 파일을 씁니다. 되는지는 설계에서 잽니다."
- **S27** ☑ 선택 (실행 스위치):
  > "켜져 있으면 읽기만 — 스위치가 켜져 있으면 codex는 테스트와 재현 코드를 돌리지 않고 읽기만 하는 리뷰를 합니다. 실제로 막는 방법은 설계에서 정합니다."

## 7. 확산 원자료

- «codex-noninteractive» — https://learn.chatgpt.com/docs/non-interactive-mode.md — codex exec 의 지위와 기본 권한
- «herdr-core» — https://herdr.dev/core/ — codex 리뷰어를 띄우는 공식 예와 상태의 출처. 수명은 https://github.com/herdrdev/herdr-core
- «codex-prompting» — https://learn.chatgpt.com/docs/prompting.md — 도는 턴의 방향 고치기
- «codex-app-server» — https://learn.chatgpt.com/docs/app-server — 도는 턴에 말을 더하고 멈추는 기능
- «codex-sdk» — https://learn.chatgpt.com/docs/codex-sdk.md — Python SDK 의 안정 표시
- «codex-plugin-cc» — https://github.com/openai/codex-plugin-cc — 별 · 유지 · 라이선스와 리뷰 방식
- «format-tax» — https://arxiv.org/abs/2604.03616 — 형식 지시의 손실(초록)
- «codex-19816» — https://github.com/openai/codex/issues/19816 — --output-schema 가 도중 글에 걸림
- «codex-pricing» — https://learn.chatgpt.com/docs/pricing.md — 로컬 리뷰의 한도
- «codex-hooks» — https://learn.chatgpt.com/docs/hooks — Stop 훅이 넘겨받는 칸(brief 리뷰어가 읽음)
- «codex-permissions» — https://learn.chatgpt.com/docs/permissions.md — 권한 프로필의 범위와 베타 표시
- «codex-websearch» — https://learn.chatgpt.com/docs/web-search — 웹 검색이 도는 곳과 정도
- «kudelski-coderabbit» — https://kudelskisecurity.com/research/how-we-exploited-coderabbit-from-a-simple-pr-to-rce-and-write-access-on-1m-repositories — 리뷰 서비스의 키 유출 사례
- «datadog-trust» — https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt.md — 신뢰한 프로젝트의 MCP 실행
- «local-measure» — 상태 파일의 조사 4 · 7 · 8 · 11 — 이 컴퓨터에서 직접 돌려 잰 것. 값은 §5 의 확인 줄에 있다
- «repo-code» — 이 레포의 파일 — 경로와 자리는 §5 의 확인 줄에 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.4 · "고친다 — herdr 유지, 이유만 바로잡기" — herdr 로 옮기는 유일한 이유로 남은 「도중에 끼어들기」는 OpenAI 공식 Python SDK 와 codex app-server 로도 된다. brief 는 이 사실을 적지 않은 채 SDK 를 「사용자가 herdr 를 골랐다」는 이유로만 뺐다.
- D1.2 · r1 · adopt · abf668a4#r1.3 · "고친다 — 커밋 범위 리뷰만 예외" — 모든 리뷰의 복사본에 커밋하지 않은 변경을 넣겠다는 결정이, 이미 있는 커밋 범위만 리뷰하는 모드의 규칙과 정면으로 부딪친다. 그 모드는 커밋하지 않은 코드를 리뷰어가 보지 못하게 일부러 막고 있다.
- D1.3 · r1 · adopt · abf668a4#r1.2 · "고친다 — 끄는 설정 우선, 종류별로 정하기" — 모든 리뷰에서 웹 검색을 열면 문서별 웹 사용 규칙과 사용자가 웹을 끄는 설정이 충돌한다. 기존 웹 차단 설정과 리뷰별 허용 범위를 유지할까?
- D1.4 · r1 · adopt · 402da1b4#r1.1 · "고친다 — 결과 파일 보호를 조건으로" — 리뷰 대상의 테스트가 결과 파일까지 쓸 수 있으면 그 파일만으로 리뷰 완료를 신뢰할 수 없다. 테스트가 결과를 바꿀 수 없는 경계를 완료 판정의 조건으로 둘까?
- D1.5 · r1 · adopt · abf668a4#r1.1 · "고친다 — 사용자만" — codex 리뷰 도중에 누가 끼어드는지가 두 가지로 읽힌다. 사용자가 직접 말하는 것인지, 리뷰를 부른 Claude 가 방향을 고치는 것까지인지 문서가 정하지 않았다.
- D1.6 · r1 · adopt · abf668a4#r1.5 · "고친다 — hc 명령만 있으면 띄우기" — 「herdr 가 없으면」이 무엇을 뜻하는지 정해져 있지 않다. 이 레포의 기존 기준은 설치 여부만이 아니라 지금 세션이 herdr 터미널 안에서 도는지까지 보므로, herdr 를 설치한 사람도 다른 터미널이나 앱에서 일하면 codex 리뷰가 매번 빠질 수 있다.
- D1.7 · r1 · drop · 2a6d8b14#r1.1 · "이 줄은 확정 항목이 0개일 때 구조 검사가 글자 그대로 요구하는 표식이라 확정 전에는 바꿀 수 없다. 끝 질문에서 확정하면 이 줄을 지운다" — 모든 항목을 잠정으로 관리하는 문서 상태를 사용자가 직접 전부 잠정으로 판단한 결과라고 적었다.
- D2.8 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 권한 확인 못 하면 중단" — 권한 프로필을 넘기면 기존 설정이 제한을 풀 수 없다는 결론은 Codex의 설정 우선순위와 충돌한다. 기존 샌드박스 설정과 충돌할 때 실행을 중단하도록 정할까?
- D2.9 · r2 · adopt · abf668a4#r2.1 · "고친다 — 리뷰가 보는 코드와 똑같이" — 브랜치 리뷰는 커밋된 변경만 비교하는데 복사본에는 커밋하지 않은 변경까지 들어간다. 브랜치 리뷰도 커밋 범위 리뷰와 같은 예외로 둘까?
- D2.10 · r2 · adopt · b73addba#r2.1 · "고친다 — 남은 세션 종료까지 조건으로" — herdr 터미널 밖에서 띄운 세션에는 호출자가 끝날 때 함께 종료된다는 보장이 없다. 터미널 밖 실행에도 별도 종료와 정리 확인을 요구할까?
- D2.11 · r2 · adopt · b73addba#r2.2 · "고친다 — 있는 스크립트 이어 쓰기" — 복사본을 만드는 스크립트가 커밋된 상태만 담는다고 적었지만, 레포에는 커밋 안 한 변경과 새 파일까지 담은 버릴 복사본을 만드는 길이 이미 있고 차등 테스트가 쓰고 있다.
- D3.12 · r3 · adopt · 402da1b4#r3.1 · "고친다 — 함께 쓰는 길을 설계 목록에" — 이어 쓰기로 한 복사본 스크립트는 코드 리뷰 플러그인에만 있고 브랜치 리뷰의 복사본은 만들지 못하는데, 문서는 이름 · 의존성 폴더 · 치우기만 정하면 되는 것으로 적었다. 스크립트를 함께 쓰는 자리로 옮기고 브랜치 리뷰용 길을 더하는 쪽과, 문서 리뷰용 복사본은 따로 만드는 쪽이 있다.
- D3.13 · r3 · adopt · 402da1b4#r3.2 · "고친다 — 마지막 답 받기를 첫 후보로" — codex 가 직접 쓰는 결과 파일은 codex 가 돌린 테스트도 같은 권한으로 쓸 수 있어 지키기 어려운데, codex 프로그램이 마지막 답을 샌드박스 안 파일 없이 넘겨주는 공식 기능이 후보에 없다. 결과를 codex 의 마지막 답에서 받아 부른 쪽이 파일로 남기는 쪽과, codex 가 직접 파일을 쓰게 하고 보호 방법을 따로 찾는 쪽이 있다.
- D3.14 · r3 · adopt · abf668a4#r3.1 · "고친다 — 켜져 있으면 읽기만" — 리뷰 대상 저장소의 코드를 이 컴퓨터에서 돌리지 않게 하는 보안 스위치가 코드 리뷰에 이미 있는데, 문서는 codex 에게 테스트를 돌리게 하면서 이 스위치를 켠 사용자를 다루지 않는다. 스위치가 켜져 있으면 codex 도 저장소 코드를 돌리지 않는 쪽과, 스위치와 상관없이 복사본 안에서는 돌리는 쪽이 있다.
- docreview 계수 — spec-distill-59ec298a/2026-12-24-codex-dispatch-check-brief-co-6378cb9763502cd0 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-codex-dispatch-check-brief-co-6378cb9763502cd0 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-codex-dispatch-check-brief-co-6378cb9763502cd0 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
