---
type: context-audit
payload: 2026-12-17-principles-flow-brief-context.md
created_at: 2026-12-19
session_id: c73f734b-e502-43af-9449-9469d4c6afa0
source: spec-distill context-build
---

# 원칙 내려가기 · 올라가기 · 자리 하나 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 사용자 답 (@S1)
- floor:landscape — closed — 사용자 답 (@S5)
- floor:skepticism — closed — 사용자 답 (@S8)
- floor:blind_spot — closed — 사용자 답 (@S6)
- floor:open_questions — closed — 사용자 답 (@S13)
- derived:worker_load_map — closed — 일꾼 길(세션 · 하위 agent · 리더 · 압축 뒤)마다 어느 CLAUDE.md 사본이 실리는가 — 정본 자리를 정하는 전제; 사용자 답 (@S9) (재개방 1회 — agents dispatched by a worker do not receive the start bundle (RC25))
- derived:target_repo_portability — closed — 플러그인 동작이므로 CLAUDE.md 없음 · AGENTS.md · 크기 · .claude 쓰기 경계에서도 성립해야 한다; 사용자 답 (@S5)
- derived:rule_write_promotion_trigger — closed — 규칙 쓰기 · 승격 후보 보기를 지휘 걸음의 어느 자리에서 누가 부르나, 반례 관문을 우회한 길을 막을까; 사용자 답 (@S10)
- derived:running_worker_resync — closed — 「묶음 낡음」 이 CLAUDE.md 를 보지 않음 · 걸음 6 계기 · 있는 전달 길(hc send · task 경계 merge); 사용자 답 (@S7)
- derived:installed_repo_migration — closed — 틀은 없을 때만 깔린다 — 이미 깐 레포 · devbrew 자신에 어떻게 옮기나; 사용자 답 (@S11) · (@S14) (재개방 1회 — S12(devbrew 원칙을 HANDBOOK 으로) 가 앞선 사용자 결정 B31(HANDBOOK 은 틀과 같은 글)과 부딪힌다 — RC36)
- derived:prior_decisions_alignment — closed — E4 · E5 · PR #455 · K2 · OQ40 · D33 · .claude/rules 비목표와의 정합; 사용자 답 (@S3) · (@S4)
- derived:internal_research — closed — 레포 주장(repo_claims) 첫 산출 — 조사 행위가 함의; 사용자 답 (@S6)

## 2. Budget

- 질문 라운드: 8 · agent dispatch: 9 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 7/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 3 · 만든 조사 1 · 본체 직접 6)
- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S15) — 반복 빈 곳

## 3. Steelman 원문

#### ST1 — 레포 전체 원칙의 정본: HANDBOOK(원안) 대 CLAUDE.md(대안)

**dispatch 입력** — goal: 앞 단계(intent-sync 1라운드)의 사용자 답 「내려가기, 올라가기, 자리 하나로」(원자료 audit `## 2` 라운드 1). 전제: P1 원칙의 자리는 하나여야 한다(goal) · P2 다른 레포에서도 도는 플러그인 동작이다(원자료 「플러그인 동작」) · P3 시작 묶음으로 싣고 .claude/rules 는 만들지 않는다(S3) · P4 HANDBOOK 의 계약을 레포 전체 원칙에도 쓸 수 있다(orchestrator 도출) · P5 팀 밖 세션은 CLAUDE.md 가 HANDBOOK 을 가리키거나 @가져오기로 싣는 줄로 원칙을 본다(orchestrator 도출). 제약: S2–S7.

**builder 출력** — 원문 그대로:

> ~~~~
> ```yaml
> case_for_alternative:
>   statement: "레포 전체 원칙의 정본을 레포 뿌리 지시 파일(CLAUDE.md 「원칙」 절)로 모으고, 승격 목적지도 그 절로 하며, 시작 묶음은 기준 커밋의 그 절을 싣는다."
>   strongest: |
>     내려가기 — 뿌리 CLAUDE.md 는 장치 없이 닿는 범위가 가장 넓다. 모든 세션이 시작할 때 싣고, 하위 agent 는 주 대화의 CLAUDE.md 계층을 받고, /compact 뒤에는 디스크에서 다시 실린다.
>     시작 묶음은 묶음 명령을 직접 돌린 담당자에게만 닿는다. 그 담당자가 다시 띄우는 과제 구현 · 리뷰 agent 는 묶음을 돌리지 않는다. team 보내는 글의 틀도 그 agent 들에게 넘길 것으로 잠금 줄 · 임시 폴더 · 락 줄만 적고 규칙은 적지 않는다(RC25). CLAUDE.md 에 두면 그 아래 agent 까지 원칙이 닿는다(사본은 그 담당자 세션이 시작할 때의 것).
>     자리 하나로 — 정본이 곧 실리는 파일이라 「가리키는 줄」 이 필요 없다. 하위 폴더에서 세션을 시작해도 본문이 실린다. 위 폴더 CLAUDE.md 의 @가져오기는 그때 펼쳐지지 않는 버그가 열려 있다(#78697).
>     올라가기 — 승격 PR 이 고치는 파일이 사람들이 이미 원칙을 넣는 파일(#444)과 같아진다. 원칙이 로드맵 밖 PR 로 들어와도 자리가 둘로 갈라지지 않는다.
> case_for_current:
>   strongest: |
>     자리 하나로 — HANDBOOK 은 이미 team 형식의 공통 규칙 정본이고, 낡은 사본을 피하는 장치가 그 경로에 다 걸려 있다. 시작 묶음이 기준 커밋에서 싣고(RC21), 「묶음 낡음」 이 바뀜을 재고(RC22), 결과 대조가 과제 브랜치의 무단 고침을 거절한다(RC23). CLAUDE.md 로 옮기면 이 셋을 꼴을 모르는 파일의 한 절 위에 다시 지어야 한다.
>     다른 레포에서도 — 플러그인은 대상 레포의 지시 파일이 어디인지 모른다. 같은 마켓플레이스의 project-init 이 기본으로 AGENTS.md 를 정본으로 쓰고 CLAUDE.md 는 `@AGENTS.md` 한 줄로 바꾼다(RC26). 그 레포에는 원칙을 쓸 「CLAUDE.md 의 절」 이 없다. HANDBOOK 의 경로는 설정 키 하나에서 나온다.
>     올라가기 — 출처 · 확인 · 반례 확인 칸을 줄마다 기계가 검사한다(RC24). 여러 지시가 섞인 CLAUDE.md 에서는 이 검사가 성립하기 어렵다.
>     바깥 선례 — trigger 의 모순은 생각보다 작다. Codex 문서는 필수 지침을 「AGENTS.md or checked-in documentation」 에 두라고 하고, HANDBOOK 은 커밋된 문서다. Claude Code 는 @가져오기 파일을 시작 때 CLAUDE.md 와 함께 싣는다. OpenAI 는 하나의 큰 AGENTS.md 가 실패해 AGENTS.md 를 목차로, docs/ 를 정본으로 두고 검사를 기계로 돌렸다고 적는다. 「정본은 docs/ 파일, 지시 파일은 그것을 싣는 입구」 는 이 선례와 같은 모양이다.
> premise_refutation:
>   hits: [P5]
>   why: |
>     P5 는 팀 밖 세션이 「CLAUDE.md 가 HANDBOOK 을 가리키거나 @가져오기로 싣는 줄을 통해 원칙을 본다」 고 한다. 두 갈래 모두 근거와 부딪친다.
>     (1) 「가리키는」 갈래 — https://code.claude.com/docs/en/memory 는 다른 파일을 읽으라고 말로만 적은 CLAUDE.md 에 대해 「Claude sees `AGENTS.md` only if it decides to open the file」 이라 한다. 가리키는 줄은 읽을지를 모델에게 맡기므로 「본다」 를 보장하지 못한다.
>     (2) 「@가져오기」 갈래 — https://github.com/anthropics/claude-code/issues/78697 (열림, reproduced 라벨). 하위 폴더에서 시작한 세션은 위 폴더 CLAUDE.md 의 본문만 싣고 @가져오기를 펼치지 않는다. Anthropic 쪽이 2.1.233 에서 재현했고, 2.1.311 에서는 승인 창이 먼저 떴다는 보고가 있다. 레포 뿌리에서 시작한 세션에서는 펼쳐진다.
>     반증의 범위 — (1) 은 가리키기만으로는 모자란다는 것이고, (2) 는 하위 폴더에서 시작한 세션에 한한다. 「레포 뿌리에서 시작한 Claude Code 세션은 @가져오기로 원칙을 본다」 로 좁히면 P5 는 선다. 이 기계의 판(2.1.348)에서 (2) 는 재지 않았다.
>     S5(HANDBOOK 정본) 자체를 뒤집는 근거는 아니다. P1 · P2 · P3 · P4 와 직접 충돌하는 근거는 찾지 못했다.
> premise_list_challenge: |
>   빠진 전제 다섯과 trigger 의 흠 하나다.
>   1. 일꾼이 띄운 agent — 「일꾼」 을 묶음을 직접 돌린 담당자로만 세고 있다. 담당자가 띄우는 과제 구현 · 리뷰 agent 에게는 묶음의 규칙이 닿지 않고, 보내는 글의 틀에도 넘기라는 말이 없다(RC25). 내려가기가 여기까지인지 정해야 한다.
>   2. @가져오기와 겹침 — @가져오기를 두면 세션 길 일꾼은 에픽 브랜치의 옛 HANDBOOK 을 시작 때 싣고, 묶음으로 새 HANDBOOK 을 또 받는다. /compact 뒤에는 뿌리 CLAUDE.md 가 디스크의 옛 사본에서 다시 실리고 앞 대화는 요약된다. S6 의 「옛판·새판 겹침」 은 HANDBOOK 을 골라도 사라지지 않고, P5 를 살릴수록 커진다. 대안도 같은 문제를 갖는다.
>   3. @가져오기 줄을 누가 넣나 — 생성기는 역할 문서 · HANDBOOK · RULES 만 깔고, 이 줄을 대상 레포의 지시 파일에 넣는 주체가 전제에 없다. project-init 을 거친 레포에서는 그 파일이 AGENTS.md 다. Codex 의 AGENTS.md 문서에는 @가져오기 지원이 적혀 있지 않다.
>   4. 「원칙」 의 경계 — devbrew CLAUDE.md 의 나머지 절(git 흐름 · 판 올림 · 글)도 지켜야 할 규칙이다. 무엇이 HANDBOOK 줄이고 무엇이 지시 파일에 남는지 정하지 않으면 다음 원칙이 다시 CLAUDE.md 로 들어가 P1 이 깨진다.
>   5. P4 의 조건 — 형식 검사는 team 로드맵을 인자로 받아야 돌고, 아니면 사용법 오류다(RC24). devbrew 에는 지금 team 로드맵이 없어 원칙만 고치는 로드맵 밖 PR 에서는 검사를 돌릴 수 없다. `- [` 로 시작하지 않는 산문은 세지도 검사하지도 않아, 산문 원칙을 그대로 붙이면 검사를 조용히 지나간다(RC27). 첫 team 로드맵이 생기면 앞의 것은 풀리므로 반증으로 세지 않았다.
>   trigger 의 흠 — 「공식 문서가 저절로 실리는 지시 파일에 두라 한다」 는 Codex 쪽에서는 「또는 checked-in documentation」 까지다. Copilot 쪽은 이번에 확인하지 않았다.
> recommendation: refined
> refined_takes: |
>   정본은 HANDBOOK 하나(S5 그대로) · 줄 꼴과 반례 확인 칸 · 예산 · 시작 묶음이 기준 커밋의 글을 싣는 길 · 「묶음 낡음」 · 과제 브랜치 무단 고침 거절.
>   팀 밖 세션은 지시 파일(CLAUDE.md, 또는 그것이 가리키는 AGENTS.md)의 @가져오기 한 줄로 싣고, 닿는 범위를 「레포 뿌리에서 시작한 Claude Code 세션」 으로 적는다.
>   옛판·새판이 겹칠 때 어느 글이 이기는지(묶음의 기준 커밋 글)를 묶음 쪽에서 말한다.
> refined_drops: |
>   P5 의 「가리키는 줄」 을 원칙이 닿는 길로 세는 것.
>   「어느 세션이든 @가져오기로 본다」 는 범위 없는 주장.
>   대상 레포의 지시 파일이 늘 CLAUDE.md 라는 가정.
>   CLAUDE.md 「원칙」 절에 HANDBOOK 과 같은 원칙의 글을 함께 남겨 두는 것(P1).
> evidence:
>   - url: "https://code.claude.com/docs/en/memory"
>     supports: current
>     claim: "「Imported files are expanded and loaded into context alongside the CLAUDE.md that references them.」 — @가져오기로 실은 HANDBOOK 은 시작 때 CLAUDE.md 와 함께 실린다. 같은 쪽은 가져오기가 맥락 비용을 줄이지 않는다고도 적는다."
>     touches: [P5]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://code.claude.com/docs/en/memory"
>     supports: alternative
>     claim: "AGENTS.md 를 읽으라고 말로만 적은 CLAUDE.md 는 「Claude sees `AGENTS.md` only if it decides to open the file」 — 가리키기만으로는 실리지 않는다."
>     touches: [P5]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://github.com/anthropics/claude-code/issues/78697"
>     supports: alternative
>     claim: "하위 폴더에서 시작하면 위 폴더 CLAUDE.md 의 본문만 실리고 @가져오기는 펼쳐지지 않는다. 열림 · reproduced, 2.1.233 에서 재현, 2.1.311 에서는 승인 창이 뜨는 변형 보고. 이 기계의 2.1.348 에서는 재지 않았다."
>     touches: [P5]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://learn.chatgpt.com/docs/customization/memories.md"
>     supports: current
>     claim: "「Keep required team guidance in `AGENTS.md` or checked-in documentation.」 — 필수 지침의 자리로 커밋된 문서도 받는다. trigger 의 모순을 약하게 한다."
>     touches: []
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://openai.com/index/harness-engineering/"
>     supports: current
>     claim: "하나의 큰 AGENTS.md 는 실패했다고 적고, AGENTS.md 를 목차로, 구조를 갖춘 docs/ 를 정본(system of record)으로 두고, 전용 린터와 CI 로 문서 구조를 검사했다."
>     touches: [P1, P4]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals"
>     supports: both
>     claim: "통과율 — 문서 없음 53%, skill 기본 53%, skill + 명시 지시 79%, AGENTS.md 색인 100%. 늘 실리는 글이 불러야 실리는 글을 이겼다(대안 쪽). 다만 AGENTS.md 에 든 것은 전문이 아니라 별도 파일을 가리키는 8KB 색인이었다(원안 쪽 — 늘 실리는 색인이 있으면 가리키기도 통했다)."
>     touches: [P5]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://code.claude.com/docs/en/sub-agents"
>     supports: alternative
>     claim: "하위 agent 는 주 대화가 싣는 CLAUDE.md 계층을 받는다(Explore · Plan · web-fetch · omitClaudeMd 는 예외). 묶음을 돌리지 않는 아래 agent 에게도 CLAUDE.md 의 원칙은 닿는다. 빠지는 agent 에게 꼭 닿아야 할 규칙은 위임 글에 다시 적으라고 한다."
>     touches: []
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://code.claude.com/docs/en/context-window"
>     supports: alternative
>     claim: "압축 뒤 뿌리 CLAUDE.md 는 디스크에서 다시 실리고 대화는 요약으로 바뀐다. CLAUDE.md 에 둔 원칙은 압축을 넘기지만, 에픽 브랜치에서는 그 사본이 옛판이라 묶음으로 받은 새판보다 오래 남을 수 있다."
>     touches: []
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://learn.chatgpt.com/docs/agent-configuration/agents-md"
>     supports: alternative
>     claim: "Codex 는 폴더마다 AGENTS.override.md · AGENTS.md · 설정한 대체 이름만 찾고 「Filenames not on this list are ignored for instruction discovery」. @가져오기 지원은 이 쪽에 적혀 있지 않다. HANDBOOK 은 그대로는 Codex 세션에 저절로 실리지 않는다."
>     touches: [P5]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: confirmed
>   - url: "https://arxiv.org/abs/2602.11988"
>     supports: both
>     claim: "레포 지시 파일은 성공률을 높이지 못하고 추론 비용을 20% 넘게 올렸으며, 사람이 쓰는 파일은 최소 요구만 적으라고 권한다. 어느 쪽이든 원칙을 모든 세션에 통째로 싣는 비용을 가리킨다. 검색 결과의 초록 요약으로만 봤고 본문은 읽지 않았다."
>     touches: []
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-17"
>     certainty: uncertain
> repo_claims:
>   - id: RC21
>     path: "plugins/spec-distill/scripts/start_bundle.py"
>     anchor: "def rules_block"
>     line: 107
>     claim: "HANDBOOK 은 이미 기준 커밋에서 통째로 실린다. 원칙을 HANDBOOK 줄로 옮기면 새로 보내는 담당자에게는 코드를 더하지 않고 닿는다. CLAUDE.md 는 싣지 않는다."
>     touches: [P3]
>     decides: []
>   - id: RC22
>     path: "plugins/spec-distill/scripts/team_status.py"
>     anchor: "checks = [(team.rules, rules_from, lead), (team_layout.handbook(roadmaps_dir), at, self.main),"
>     line: 435
>     claim: "「묶음 낡음」 은 HANDBOOK 의 그때 글과 지금 기본 브랜치 글을 견준다. 원칙이 로드맵 밖 PR 로 HANDBOOK 에 들어와도 도는 일꾼의 낡음이 잡힌다. CLAUDE.md 는 견주지 않는다."
>     touches: []
>     decides: []
>   - id: RC23
>     path: "plugins/spec-distill/scripts/job_guard.py"
>     anchor: "paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl"
>     line: 140
>     claim: "결과 대조는 과제 브랜치가 HANDBOOK 을 고친 것을 거절한다. CLAUDE.md 는 이 목록에 없어, 정본을 CLAUDE.md 로 두면 일꾼의 원칙 고침을 잡는 자리가 없다."
>     touches: []
>     decides: []
>   - id: RC24
>     path: "plugins/spec-distill/scripts/team_rules.py"
>     anchor: "def open_team"
>     line: 267
>     claim: "규칙 검사는 `--roadmap` 이 필수이고 그 로드맵이 `layout: team` 이 아니면 사용법 오류로 끝난다. 검사가 돌면 HANDBOOK 줄의 출처 · 확인 · 반례 확인 칸이 비었는지 본다(`_rule`). `docs/superpowers/roadmaps/` 에서 줄 머리 `layout: team` 을 찾으면 0건이라 devbrew 에서는 지금 HANDBOOK 만 따로 검사할 길이 없다."
>     touches: [P4]
>     decides: []
>   - id: RC25
>     path: "plugins/spec-distill/references/conductor-dispatch.md"
>     anchor: "### team 형식 — 계획 · 구현 담당자"
>     line: 187
>     claim: "team 보내는 글은 담당자에게 시작 묶음을 첫 걸음으로 돌리게 하지만, 담당자가 띄우는 과제 구현 · 리뷰 agent 에게 규칙이나 HANDBOOK 을 넘기라는 줄은 없다. 넘기라고 적은 것은 잠금 줄과 락 범위 줄이다."
>     touches: []
>     decides: []
>   - id: RC26
>     path: "plugins/project-init/skills/project-init/SKILL.md"
>     anchor: "**AGENTS.md를 canonical content source로**, **CLAUDE.md를 `@AGENTS.md` thin pointer로** 발행한다"
>     line: 200
>     claim: "project-init 은 기본으로 CLAUDE.md 를 `@AGENTS.md` 한 줄로 만든다(사용자가 「CLAUDE.md 에 바로 쓰기」 를 고르면 예외). 그 레포에서는 「CLAUDE.md 의 원칙 절」 이 정본 자리로 성립하지 않고, @가져오기 줄을 넣을 자리도 AGENTS.md 가 된다."
>     touches: [P2, P5]
>     decides: []
>   - id: RC27
>     path: "plugins/spec-distill/scripts/team_rules.py"
>     anchor: "def parse_rules"
>     line: 142
>     claim: "`- [` 로 시작하지 않는 줄은 규칙으로 읽지 않고 어긋남도 내지 않는다. 산문 원칙을 HANDBOOK 에 그대로 옮기면 칸 검사를 받지 않은 채 묶음에 실린다. 계약을 쓰려면 한 줄 꼴로 바꿔야 한다."
>     touches: [P4]
>     decides: []
> ```
> ~~~~

**게이트-전 확인**
- 부착 P5 — memory 「Imported files are expanded …」 — 확인(충돌 아님 — 원안을 받친다)
- 부착 P5 — memory 「only if it decides to open the file」 — 확인 · 충돌: 「가리키는 줄」 갈래
- 부착 P5 — issue #78697 — 확인 · 충돌: 「@가져오기」 갈래, 하위 폴더에서 시작한 세션에 한함. 이 기계에서도 재현(RC28)
- 부착 P1 · P4 — OpenAI harness-engineering — 확인(충돌 아님)
- 부착 P5 — Vercel — 확인(충돌 아님)
- 부착 P5 — Codex agents-md — 인용문을 원문에서 보지 못해 M 에 세지 않음(@가져오기 언급 없음은 확인)
- 리포 주장 RC21–RC27 — 일곱 모두 확인
- 근거 10 중 부착 5 · 리포 주장 7 중 확인 7
- 재검토 자격: 재검토 열림 — 전제 P5 충돌 확인 2건

**사용자 선택** — S8: 보완. 버림(builder 의 refined_drops): 「가리키는 줄」 을 원칙이 닿는 길로 세는 것 · 「어느 세션이든 @가져오기로 본다」 는 범위 없는 주장 · 대상 레포의 지시 파일이 늘 CLAUDE.md 라는 가정 · CLAUDE.md 「원칙」 절에 같은 원칙의 글을 함께 남기는 것. verdict: refined · 부착 5/10

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-19) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-19)

## 5. 프로세스 로그

- round 1: path (b) — 내려가는 길의 범위(S2) · 앞선 결정 테두리(S3) · 역할 수와 무관(S4)
- round 2: path (b) — 정본 자리 HANDBOOK(S5) · 맹점 위험 넷 모두(S6) · 도는 일꾼은 메시지로(S7)
- round 3: path (b) — steelman 처분 보완(S8)
- round 4: path (b) — 아래 agent 에 관련 줄만(S9) · 에픽 머지마다 승격 후보(S10) · 가져오는 줄은 묻고 넣기(S11) · devbrew 원칙 이번에 옮기기(S12)
- round 5: path (b) — 열린 질문을 설계로 넘김(S13)
- round 6: path (a)+(b) — 레포 조사 셋 · 실측(겹침 9조건) 뒤 HANDBOOK 이 틀과 달라져도 된다(S14)
- round 7: path (b) — 포화 판정 2 「아직」 뒤 사용자 판단 포화(S15) · 분해 — spec 하나로(S16)
- 다시 검증할 것 의무 발동 — seed 의 다섯 항목을 RC1–RC14 · RC15 · RC28–RC30 으로 확인
- 대체됨: 승격 후보 계산은 글자가 같은 줄만 센다 → 한 줄의 `출처` 가 둘 이상인지를 센다 · 글자 같음은 check 의 겹침 알림 쪽이다 (조사 9)

- 확인 RC1 — 확인 — plugins/spec-distill/scripts/start_bundle.py#def rules_block — 역할 문서 · RULES · HANDBOOK · REVIEW 를 싣고 CLAUDE.md 는 싣지 않는다(이슈 확인 1 의 「REVIEW.md 만」 은 HANDBOOK 을 빠뜨렸다)
- 확인 RC2 — 확인 — plugins/spec-distill/templates/team/role-leader.md#규칙을 쓰고, 반증됐거나 낡은 규칙은 지운다. — conducting*.md · epic-conductor 에 team_rules · candidates · 승격 0건, 리더 틀 두 줄뿐
- 확인 RC3 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md## HANDBOOK — 제목과 운영 원칙 한 줄뿐, 승격된 규칙 0
- 확인 RC4 — 확인 — CLAUDE.md### 원칙 — HANDBOOK · roadmaps/ · 반례 언급 0
- 확인 RC5 — 확인 — docs/superpowers/roadmaps#^layout: team — git grep 0건(추적 파일 기준)
- 확인 RC6 — 확인 — plugins/spec-distill/references/conducting-team.md#지휘 순환 걸음 2 · 3 · 4 · 5 는 이 절을 따른다 — 걸음 6 의 합치기는 형식과 무관하게 머지 때만
- 확인 RC7 — 확인 — plugins/spec-distill/references/team-files.md#| 역할 문서 · HANDBOOK.md · REVIEW.md | 기본 브랜치(PR) | — 「묶음 낡음」 표에 CLAUDE.md 행 없음 · 퍼지는 길은 시작 묶음 하나
- 확인 RC8 — 미확인 — plugins/spec-distill/references/conductor-dispatch.md### 늘 싣는 것 — 1. 자리 — 두 길의 자리(isolation worktree + git switch · hc run --cwd 에픽 worktree)는 확인했다. 「하위 agent 일꾼은 리더 세션 사본을 받는다」 는 문서 대조의 추론이고 실측하지 않았다
- 확인 RC9 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#K2 — 위험 — 숨은 가정 — K2 · 대응 시작 묶음(D14 · D33), E1 비목표 .claude/rules
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/build_seed_inline_blob.py#CLAUDE_MD_ABSENT — 통째로 읽고 없으면 한 줄, CLAUDE.md 에 쓰는 코드 없음
- 확인 RC11 — 확인 — plugins/spec-distill/references/team-files.md#틀이 바뀌었으므로 이미 깐 레포는 그 줄을 손으로 더한다 — 틀은 없을 때만 깔린다(482행)
- 확인 RC12 — 확인 — plugins/spec-distill/references/team-files.md#대상 레포의 `.claude/` 아래에는 쓰지 않고 — 생성기가 .claude 경로를 거절
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc send — 도는 담당자에게 닿는 길, 하위 agent 는 걸음 6 의 task 경계 merge 전달
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E4.md#OQ48 [열림] — D33 확정 · OQ41 · OQ48 열림, team-files.md 468행은 역할 넷
- 확인 RC15 — 확인 — CLAUDE.md#- 판 올림 — 실측(2026-12-17): 작업 폴더 CLAUDE.md 끝에 임시 표지 「측정 표지: PRINCIPLES-PROBE-30ec14e5」 를 커밋하지 않고 덧붙인 뒤 하위 agent 둘을 띄웠다. 비격리 agent(같은 작업 폴더) — 시작 지시문에 표지 없음, 디스크 30행에는 있음. 격리 agent(isolation worktree, origin/main bcfeeccd1 에서 갈라진 새 worktree) — 시작 지시문에 표지 없음, 디스크에도 없음. 양성 대조: 비격리 agent 가 시작 지시문의 CLAUDE.md 에서 「- 판 올림」 줄을 글자 그대로 옮겼다. 결론: 하위 agent 는 띄울 때 디스크를 다시 읽지 않고 리더 세션이 시작(또는 압축)할 때 실은 CLAUDE.md 사본을 받는다. 격리 agent 가 리더 사본을 받았는지 자기 worktree 사본을 받았는지는 두 사본이 같아 가르지 못했다(문서는 리더 사본이라 한다). 표지는 git checkout HEAD -- CLAUDE.md 로 걷었다.
- 확인 RC16 — 확인 — plugins/spec-distill/scripts/team_status.py#def stale — 「묶음 낡음」 은 팀 RULES.md · HANDBOOK.md · 그 일꾼의 역할 문서만 견준다(384–390행 docstring). CLAUDE.md 는 견주지 않는다.
- 확인 RC17 — 확인 — plugins/spec-distill/references/team-files.md#「같은 규칙 글」 은 태그를 뺀 규칙 글이 앞뒤 공백을 떼고 글자가 같은 것이다 — 승격 후보의 겹침 판정은 글자 같음뿐이다(501행).
- 확인 RC18 — 확인 — plugins/spec-distill/scripts/team_rules.py#def _candidates — 한 팀의 RULES.md(op.team.rules)만 읽어 출처 둘 이상인 줄을 낸다(338–350행). 팀 · 로드맵을 넘는 되풀이는 세지 않는다.
- 확인 RC19 — 확인 — plugins/spec-distill/references/team-files.md#합치기 · 나이로 넘기기 · 새 규칙 맨 위는 하지 않는다 — RULES 8KB · HANDBOOK 16KB 가 기본 예산이고 근거 측정은 없다고 적혀 있다(519행). 시작 묶음이 둘을 통째로 싣는다.
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/start_bundle.py#def rules_block — HANDBOOK 은 이미 기준 커밋에서 통째로 실리고 CLAUDE.md 는 싣지 않는다
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/team_status.py#checks = [(team.rules, rules_from, lead), (team_layout.handbook(roadmaps_dir), at, self.main), — HANDBOOK 의 그때 글과 지금 기본 브랜치 글을 견준다
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/job_guard.py#paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl — 결과 대조가 지키는 경로에 HANDBOOK 이 있고 CLAUDE.md 는 없다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/team_rules.py#def open_team — 검사는 --roadmap 이 필수(313행)이고 team 형식 로드맵을 연다. devbrew 에는 team 로드맵이 없다(RC5)
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#### team 형식 — 계획 · 구현 담당자 — 담당자가 띄우는 agent 에게 싣으라는 것은 락 범위 줄과 잠금 줄뿐이고, 그 절에 HANDBOOK · RULES 는 0건
- 확인 RC26 — 확인 — plugins/project-init/skills/project-init/SKILL.md#**AGENTS.md를 canonical content source로**, **CLAUDE.md를 `@AGENTS.md` thin pointer로** 발행한다 — 200행
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/team_rules.py#def parse_rules — `- [` 로 시작하는 줄만 규칙으로 읽는다
- 확인 RC28 — 확인 — CLAUDE.md#- 판 올림 — 실측(2026-12-17, Claude Code 2.1.348): 작업 폴더 CLAUDE.md 끝에 본문 표지와 `@docs/superpowers/intent/probe-import-tmp.md`(가져올 파일에 다른 표지)를 임시로 넣고 `claude -p … --model sonnet --no-session-persistence` 를 두 자리에서 두 번씩 돌렸다. 레포 맨 위 — 두 표지 모두 보임(2/2). 하위 폴더 plugins — 본문 표지만 보이고 가져온 표지는 없음(2/2). 앞서 임시 레포에서 잰 실행은 본문 표지도 안 보여(양성 대조 실패) 버렸다. 표지와 파일은 걷었다
- 확인 RC29 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 레포 맨 위에서 시작한 세션은 세 배치에서 모두 HANDBOOK 표지를 봤다(각 2/2): CLAUDE.md 가 `@docs/superpowers/roadmaps/HANDBOOK.md` · CLAUDE.md 가 `@AGENTS.md` 이고 AGENTS.md 안에 그 줄 · CLAUDE.md 없이 AGENTS.md 안에 그 줄
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 첫 배치의 세션이 띄운 하위 agent(general-purpose, 격리 없음)도 본문 표지와 HANDBOOK 표지를 둘 다 봤다(2/2 · 부모가 준 글에는 표지가 없었다)
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/start_bundle.py#rules_block — RC1: 기준 커밋에서 HANDBOOK · RULES 를 통째로 싣는다
- 확인 RC32 — 확인 — plugins/spec-distill/scripts/team_rules.py#open_team — RC2 · RC9: `--roadmap` 필수이고 team 형식이 아니면 사용법 오류. docs/superpowers/roadmaps 의 `layout: team` 은 0건
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#3.3 시작 묶음 — RC3: 남은 고침에 규칙 싣기는 없다
- 확인 RC34 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#§5 하지 않는 것 — RC4: 고르기와 묶음 전체 예산은 사용자 결정 B17 로 미룸. 켜는 조건은 예산 초과 또는 잘못 닿아 오도한 첫 규칙
- 확인 RC35 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#번호 대조 — RC5: OQ41 기각 · OQ48 미룸으로 답함. E4.md 는 둘을 아직 [열림] 으로 적는다
- 확인 RC36 — 확인 — docs/superpowers/specs/2026-11-14-team-file-contract-design.md#B31 — RC6: 사용자 결정(2026-11-16) 「역할 문서 넷과 HANDBOOK.md 는 플러그인 틀과 같은 글로 둔다」. 지금 두 파일은 바이트까지 같고, E4 설계 §4(b19 · AC34)가 HANDBOOK 한 쌍의 바이트 같음 락을 마지막 계획에서 더한다
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/team_status.py#stale — RC7: 견주는 셋은 RULES · HANDBOOK · 역할 문서
- 확인 RC38 — 확인 — plugins/spec-distill/scripts/job_guard.py#_protected — RC8: 과제 브랜치에 남은 HANDBOOK 고침을 거절한다. 다시 짓기 뒤에도 그런지는 미확인(계획이 아직 없다)
- 확인 RC39 — 확인 — shared/settings/team_layout.py#ROLES — RC10: 지금 역할 값은 leader · designer · writer · worker
- 확인 RC40 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#team 형식 — 계획 · 구현 담당자 — RC11: 규칙을 아래 agent 에 넘기라는 문장은 없다
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/team_rules.py#candidates — RC12: 세는 것은 글자 같음이 아니라 한 줄의 `출처` 수(둘 이상)다. RC17 · RC18 을 적을 때의 「글자 같음만 센다」 는 정확하지 않았다 — 글자 같음은 check 의 겹침 알림 쪽이다
- 확인 RC42 — 확인 — plugins/spec-distill/references/conducting-step-6.md#6. 머지 뒤 — 기본값 — RC13: HANDBOOK · RULES · 규칙이라는 낱말 0건
- 확인 RC43 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#AC30 — RC14: 「지휘자」 낱말을 0건으로 만드는 계획이 남아 있고 걸음 6 에 1곳 · 보내는 글 문서에 18곳 남았다
- 확인 RC44 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E4.md#E4 — RC17: PR #455 diff 가 E4 브랜치를 여섯으로 늘린다. diff 는 로드맵 글 셋만 고친다
- 확인 RC45 — 확인 — plugins/spec-distill/references/team-files.md#승격 — RC1 · RC2: 후보는 `출처` 둘 이상(한 팀 안의 두 번도 됨). 말이 다른 되풀이는 사람이나 모델이 같은 뜻임을 알아보고 `출처` 에 덧붙여야 후보가 된다
- 확인 RC46 — 확인 — docs/superpowers/specs/2026-10-19-principles-docs-cleanup-design.md#같은 글자면 — RC3: 같은 판 번호 교훈이 다른 글자로 두 번. 다른 로드맵의 같은 교훈 셋(suite-time-cut · qg-review-only · leader-step-guides)도 열어 글자가 다른 것을 봤다
- 확인 RC47 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#옛 기준으로 도는 대조는 머지에 쓸 수 없어 — RC6: 전체 대조를 다시 도는 쪽
- 확인 RC48 — 확인 — docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md#닿는 테스트 — RC7: 같은 상황에서 닿는 테스트로 좁힌 쪽. 되풀이 수만으로는 이 갈림이 보이지 않는다
- 확인 RC49 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/framing-ledger.md#F194 — RC8: 앞선 결정 D23 「두 팀에서 같은 것이 나오면 공통으로 올린다」
- 확인 RC50 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — RC11: 규칙 줄 0개, 레포에 RULES.md 도 없다(틀 제외)
- 확인 RC51 — 미확인 — docs/superpowers/specs/2026-11-21-suite-time-cut-design.md#지휘 기록 — 묶음 수 14 · 로드맵을 넘는 12 는 agent 가 읽고 가른 값이고 본체는 묶음 1 과 5 의 자리만 열어 봤다. 표본은 47절 가운데 16절의 편의 표본이다
- 확인 RC52 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#받은 고침 줄 — RC1 · RC2 · RC3 · RC15: 도는 중의 방향 고침은 결과 파일의 「받은 고침」 한 줄로 받는다. 줄이 없으면 닿지 않은 것으로 보고 다시 알린다. 세션 담당자 절에만 있고 역할 문서 틀에는 0건
- 확인 RC53 — 확인 — plugins/spec-distill/scripts/team_files.py#_is_machine — RC4: 스크립트는 이 줄을 읽지 않는다(scripts · templates 에서 「받은 고침」 0건)
- 확인 RC54 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#받은 고침 — RC5: 실제로 쓴 기록이 있다
- 확인 RC55 — 확인 — plugins/spec-distill/scripts/team_write.py#cmd_job_sync — RC6 · RC7: 「끝」 줄이 없는 결과 파일의 `bundle_at` · `rules_at` 을 새 값으로 고칠 수 있고, 일꾼이 새 글을 읽었는지는 보지 않는다
- 확인 RC56 — 확인 — plugins/spec-distill/scripts/start_bundle.py#attempt_of — RC8: 도는 일꾼이 시작 묶음 명령을 다시 돌리면 같은 시도 번호를 잇고 새 규칙과 맞추는 명령을 받는다
- 확인 RC57 — 확인 — plugins/spec-distill/tests/test_leader_seat_e2e.sh#이어 쓴 묶음의 결과에는 묶음 낡음이 없다 — RC9 · RC10: 메시지만 보내면 「묶음 낡음」 은 계속 뜨고, 묶음을 다시 받아 머리를 맞추면 사라진다
- 확인 RC58 — 확인 — plugins/spec-distill/references/team-files.md#퍼지는 길은 시작 묶음 하나다 — RC11: 메시지로 규칙을 전하는 길은 형식 정본에 없다. S7 을 이루려면 이 문장을 고쳐야 한다
- 확인 RC59 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#멈춘 세션에 글을 보내면 거절된다 — RC16
- 확인 RC60 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#이어 부르기 — RC12 · RC13 · RC17: 하위 agent 길에는 도는 agent 에게 고침을 보내는 절차가 없고, 리더는 담당자의 하위 agent 에 직접 말하지 않는다
- 확인 RC61 — 미확인 — docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/measurements.md#끝난 agent 를 — RC14: 도는 하위 agent 가 보낸 글을 언제 읽는지 잰 기록은 찾지 못했다
- 확인 RC62 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 새 규칙을 따른 수: 묶음이 첫 지시일 때 sonnet 문장 없음 5/5 · 묶음 머리에 「묶음의 글을 따른다」 5/5 · 지시 파일 쪽에 문장 5/5 · opus 문장 없음 5/5 · 머리에 문장 5/5. 묶음이 명령 출력일 때 sonnet 문장 없음 5/5 · 머리에 문장 5/5 · opus 문장 없음 5/5 · 머리에 문장 5/5. 대조(옛 규칙만) 는 옛 규칙 5/5. 문장이 없어도 새 글을 따랐으므로 이 실측은 그 문장의 효과를 보이지 못한다
- 확인 RC20 — 확인 — plugins/spec-distill/references/team-files.md#| `HANDBOOK.md` | 반례를 확인하고 승격한 규칙 | 리더(PR) | 기본 브랜치 | — team 형식의 공통 규칙 정본은 이미 HANDBOOK 이다(30행)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 9건(D1.1 · D2.2–D2.6 · D3.7–D3.9) · 열린 채 남은 항목 0건(ask · decide). 3라운드 뒤 반영한 결정 셋(D3.7–D3.9)과 고침 둘(0138b17b#r3.1 · 54d639fc#r3.1)은 다음 라운드가 없어 엔진이 적용을 관측하지 못했다(엔진 요약에 「아직 안 고친 곳 2개」로 남는다)
- codex: 있음(3회 호출 · 2회 성공 — 1라운드는 사용량 한도로 실패 exit_nonzero) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:1라운드 exit_nonzero(사용량 한도) · codex:3라운드 지적 6건이 자리 표기를 엔진 앵커 꼴로 쓰지 않아 「항목 파손: anchor/summary 부재」로 판정 없이 보류(x1–x6 — x1 · x2 · x4 는 Claude 지적과 겹침, x5 는 2라운드 기각 재출현, x3 · x6 은 판정 없이 남음) · 리뷰 입력 전달:탐지 · 재비판에 번들 · 프로필 · 지적 목록을 내용이 아니라 worktree 안 파일 경로(.claude/spec-distill/review-input/)로 넘겼다(플러그인 캐시를 하위 agent 가 읽지 못해 복사)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 답:
  > "두 길 다 (권장) — 세션 길과 하위 agent 길 모두 기본 브랜치의 최신 원칙을 받게 한다"
- **S3** ☑ R1 답:
  > "그대로 둔다 (권장) — 시작 묶음으로 싣기 · .claude/rules 안 만듦을 테두리로 둔다"
- **S4** ☑ R1 답:
  > "역할 수와 무관하게 (권장) — 원칙이 역할 문서에 기대지 않게 설계한다"
- **S5** ☑ R2 답:
  > "HANDBOOK 으로 (권장) — 레포 전체 원칙의 정본을 HANDBOOK 으로 모은다"
- **S6** ☑ R2 답:
  > "옛판·새판 겹침, 승격 계산 맹점, 변경 감지 없음, 원칙이 쌓여 준수 하락 — 설계가 다룰 위험 넷 모두"
- **S7** ☑ R2 답:
  > "메시지로 알린다 (권장) — 리더가 바뀐 원칙 줄을 세션 길은 hc send, 하위 agent 길은 SendMessage 로 보낸다"
- **S8** ☑ R3 답:
  > "보완 (builder·orchestrator 추천) — 정본은 HANDBOOK 하나로 두고, 팀 밖 세션에 닿는 범위를 레포 맨 위에서 시작한 Claude Code 세션으로 적고, 지시 파일이 늘 CLAUDE.md 라는 가정을 버리고, 겹치면 묶음의 글이 이긴다고 밝힌다"
- **S9** ☑ R4 답:
  > "관련 줄만 넘긴다 (권장) — 담당자가 아래 agent 에게 보내는 글에 그 일에 닿는 원칙 줄을 골라 싣는다"
- **S10** ☑ R4 답:
  > "에픽이 머지될 때마다 (권장) — 지휘 걸음 6(머지 뒤)에서 리더가 승격 후보를 본다"
- **S11** ☑ R4 답:
  > "묻고 넣는다 (권장) — HANDBOOK 을 처음 깔 때 넣을 파일과 줄을 보이고 사용자가 좋다고 하면 같은 PR 에 넣는다"
- **S12** ☑ R4 답:
  > "이번에 옮긴다 (권장) — devbrew CLAUDE.md 「원칙」 절을 HANDBOOK 줄 꼴로 옮기고 그 자리에 가져오는 줄을 둔다"
- **S13** ☑ R5 답:
  > "이대로 넘긴다 — 열린 질문 일곱을 설계 단계로 넘긴다"
- **S14** ☑ R6 답:
  > "달라져도 된다 (Recommended) — devbrew 의 HANDBOOK 에 devbrew 만의 원칙을 담아 플러그인 틀과 달라지게 한다"
- **S15** ☑ R7 답:
  > "충분하다고 보고 끝낸다 (Recommended) — 반복 빈 곳(OQ13)과 나머지 넷을 설계의 입력으로 넘기고 결과 문서로 간다"
- **S16** ☑ R7 답:
  > "spec 하나로 — 이 일을 설계문서 하나로 진행하고 로드맵을 만들지 않는다"
- **S17** ☑ 리뷰 1라운드 답:
  > "고친다 — 압축 뒤 묶음 다시 받기 — 일꾼 지침에 「압축 뒤에는 시작 묶음을 다시 받는다」 한 줄을 더해 있는 경로를 쓰고, 「앞선다」 가 먹히는지는 설계 때 잰다"
- **S18** ☑ 리뷰 2라운드 답:
  > "고친다 — 설계 질문으로 넘기기 — 아직 머지되지 않은 규칙 고침을 후보 검토에 넣을지와 늦게 머지된 규칙을 언제 다시 볼지를 승격 후보 열린 질문에 더한다"
- **S19** ☑ 리뷰 2라운드 답:
  > "고친다 — 설계 질문으로 넘기기 — 재개 때 걸음 6 목록에서 빠진 에픽의 승격 확인을 어떻게 지킬지를 열린 질문에 더한다"
- **S20** ☑ 리뷰 2라운드 답:
  > "고친다 — 로드 조건을 범위에 — 팀 밖 세션의 범위를 HANDBOOK 을 가져오는 지시 파일이 실제로 로드되는 세션으로 적고, AGENTS.md 자동 로드가 꺼진 경우 등을 밝힌다"
- **S21** ☑ 리뷰 2라운드 답:
  > "고친다 — 최신 확인 뒤 다시 받기 — 압축 뒤에는 일꾼 저장소에서 기본 브랜치 최신 상태를 확인하고 묶음을 다시 받는다. 확인하지 못하면 새 원칙을 받았다고 보지 않는다"
- **S22** ☑ 리뷰 2라운드 답:
  > "고친다 — HANDBOOK 틀에 둔다 — 다시 받으라는 줄을 플러그인이 까는 HANDBOOK 틀에 두어 압축 뒤 디스크에서 다시 실리게 한다"
- **S23** ☑ 리뷰 3라운드 답:
  > "고친다 — 목표 줄을 레포 맨 위에서 시작하고 HANDBOOK 을 가져오는 지시 파일이 실제로 로드되는 세션까지로 고치고, AGENTS.md 자동 로드가 꺼졌거나 다른 지시 파일이 앞서는 경우를 적는다"
- **S24** ☑ 리뷰 3라운드 답:
  > "고친다 — 범위로 적고 설계 때 잰다 — 가져오는 줄이 들어가 있고 로드되는 세션에서만 압축 뒤 다시 실린다고 적고, 가져온 HANDBOOK 의 압축 뒤 재로드를 설계 때 1차 실측한다"
- **S25** ☑ 리뷰 3라운드 답:
  > "고친다 — 있는 레포에도 보여 주고 넣기 — 이미 HANDBOOK 이 있는 레포에는 가져오는 줄을 보여 주는 자리에서 이 줄도 보여 주고 좋다고 하면 넣으며, devbrew HANDBOOK 에는 이번 PR 에서 넣는다"

## 7. 확산 원자료

- «레포» — 이 레포의 추적 파일(주소 없음) — 항목마다 RC 번호가 붙고, 자리와 판정은 §5 의 확인 줄에 있다
- «memory» — https://code.claude.com/docs/en/memory — 시작 때 읽기 · 어긋난 두 지시 · `@` 가져오기 펼침 · CLAUDE.md 있으면 AGENTS.md 안 읽음
- «plugins-ref» — https://code.claude.com/docs/en/plugins-reference — 플러그인 뿌리 CLAUDE.md 는 맥락에 실리지 않는다
- «worktrees» — https://code.claude.com/docs/en/worktrees — 자기 worktree 의 하위 agent 는 메인 대화의 지시 파일을 받는다
- «issue-78697» — https://github.com/anthropics/claude-code/issues/78697 — 하위 폴더 시작 세션에서 `@` 가져오기가 펼쳐지지 않는 열린 이슈
- «context-window» — https://code.claude.com/docs/en/context-window — 압축 뒤 레포 맨 위 CLAUDE.md 를 디스크에서 다시 싣는다
- «cross-session» — https://code.claude.com/docs/en/cross-session-messaging — 다른 세션에 보낸 글을 읽는 시점
- «codex-agents» — https://learn.chatgpt.com/docs/agent-configuration/agents-md — 지시 사슬을 시작 때 한 번 만든다
- «harness» — https://openai.com/index/harness-engineering/ — 레포 문서를 기록 체계로, 짧은 지시 파일은 목차로
- «vercel» — https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals — 늘 실리는 색인이 부르는 skill 보다 잘 지켜짐
- «context-rot» — https://research.trychroma.com/context-rot — 맥락이 길어지면 지시 준수가 떨어진다
- «copilot-memory» — https://docs.github.com/en/copilot/concepts/agents/copilot-memory — 기억 자동 생성 · 인용을 지금 브랜치에 대어 봄
- «arxiv-mast» — https://arxiv.org/abs/2503.13657 — 다중 agent 실패 분류의 「다른 agent 입력 무시」
- «agents-md» — https://agents.md/ — 사람이 유지하는 문서 · 가장 가까운 파일이 이김

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 압축 뒤 묶음 다시 받기 (Recommended)" — 일꾼의 지시 파일이 가져오는 낡은 HANDBOOK 과 시작 묶음이 싣는 새 HANDBOOK 이 겹칠 때, 「묶음의 글이 앞선다」 고 적는 것만으로는 새 글이 이긴다는 보장이 없습니다. 압축 뒤에는 낡은 쪽만 디스크에서 글자 그대로 다시 실립니다. 이 방향을 그대로 두고 설계 때 재어 볼지, 압축 뒤 겹침을 줄이는 길을 지금 방향에 더할지 정해야 합니다.
- D2.2 · r2 · adopt · 402da1b4#r2.1 · "고친다 — 설계 질문으로 넘기기" — 팀 규칙은 에픽과 별도 PR로 머지되고 승격 계산은 상태 브랜치의 규칙 사본을 직접 읽지 못한다. 에픽 머지 뒤 아직 머지되지 않은 규칙도 후보 검토에 포함할 것인가?
- D2.3 · r2 · adopt · 402da1b4#r2.2 · "고친다 — 설계 질문으로 넘기기" — 현재 머지 뒤 지휘 걸음은 정리할 기록이 남은 에픽만 다시 표시한다. 정리할 기록이 없는 에픽도 승격 후보를 확인할 때까지 지휘 대상에 남길 것인가?
- D2.4 · r2 · adopt · abf668a4#r2.1 · "고친다 — 로드 조건을 범위에" — 레포 맨 위에서 시작해도 Claude Code의 설정과 지시 파일 조합에 따라 AGENTS.md가 읽히지 않는다. 팀 밖 세션의 지원 범위에 실제 지시 파일 로드 조건도 넣을 것인가?
- D2.5 · r2 · adopt · abf668a4#r2.2 · "고친다 — 최신 확인 뒤 다시 받기" — 압축 뒤 시작 묶음을 다시 받아도 일꾼의 저장소가 새 커밋을 받지 않았다면 옛 원칙이 다시 실린다. 묶음을 다시 받기 전에 기본 브랜치의 최신 상태도 확인할 것인가?
- D2.6 · r2 · adopt · abf668a4#r2.3 · "고친다 — HANDBOOK 틀에 둔다" — Compaction may summarize away the one-line worker instruction to re-fetch the start bundle, because the line reaches the worker as conversation text. The constraint does not say where the line lives (role document, send text, or a file reloaded from disk), and only the last of these is still there after compaction.
- D3.7 · r3 · adopt · 6705a285#r3.1 · "고친다" — 목표 절의 팀 밖 세션 줄이 첫 결정(S8)의 범위인 「레포 맨 위에서 시작한 세션까지」 만 적고, 리뷰에서 고친 범위(S20, 가져오는 지시 파일이 실제로 로드되는 세션까지)를 싣지 않습니다. 그래서 목표와 제약 C18 이 서로 다른 범위를 말합니다.
- D3.8 · r3 · adopt · abf668a4#r3.1 · "고친다 — 범위로 적고 설계 때 잰다" — 압축 뒤에 다시 받으라는 줄은 대상 레포의 지시 파일에 가져오는 줄이 있고 그 파일이 실제로 로드될 때만 다시 실립니다. 그런데 그 줄은 사용자가 좋다고 할 때만 들어가고, 공식 문서는 가져온 파일이 압축 뒤 다시 실린다고 적지 않습니다. 반면 압축 뒤 맥락을 다시 넣는 공식 경로(compact 로 시작하는 SessionStart 훅)는 있습니다.
- D3.9 · r3 · adopt · abf668a4#r3.2 · "고친다 — 있는 레포에도 보여 주고 넣기" — 압축 뒤 시작 묶음을 다시 받으라는 줄을 플러그인의 HANDBOOK 틀에만 두면, 이미 HANDBOOK 이 있는 레포에는 닿지 않습니다. 생성기는 HANDBOOK 이 없을 때만 틀을 깔고, 있으면 글자를 바꾸지 않습니다. devbrew 도 이미 HANDBOOK 을 갖고 있습니다.
- docreview 계수 — spec-distill-59ec298a/2026-12-17-principles-flow-brief-context-7fd51ade12a7ebb2 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-17-principles-flow-brief-context-7fd51ade12a7ebb2 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=3
- docreview 계수 — spec-distill-59ec298a/2026-12-17-principles-flow-brief-context-7fd51ade12a7ebb2 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
