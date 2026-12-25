---
type: context-audit
payload: 2026-12-23-conductor-resource-use-brief-context.md
created_at: 2026-12-23
session_id: 4e87235c-ec33-4fde-bbec-3960f7128a0c
source: spec-distill context-build
---

# 지휘 중 새는 워크트리 · 임시 파일과 토큰 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 원문의 「디스크 새는 부분이랑 워크트리 새는 부분」 · 「토큰이 너무 낭비되는건 아닌지」 (@S1)
- floor:landscape — closed — Claude Code 의 자체 정리를 그대로 쓰기로 처분 (@S4)
- floor:skepticism — closed — 검토 — steelman 0건(§5) · 부딪친 앞 결정은 근거를 보이고 다시 물음 (@S2 · @S3)
- floor:blind_spot — closed — 주인을 모르는 것 · qg 사본의 이름 겹침 · 무시되는 결과 파일을 처분 (@S4 · @S9 · @S10)
- floor:open_questions — closed — 넷은 해결, 넷은 열린 채 설계로 넘김 (@S7 · @S11 · @S13)
- derived:prior_decisions — closed — 12-09 · 12-10 의 사용자 결정 셋을 뒤집는지; (@S2 · @S3)
- derived:owner_and_liveness — closed — 만든 쪽마다 지울 주인과, 끝났는지의 판정; (@S4)
- derived:waste_metric — closed — 낭비를 무엇으로 재고 agent 이어 부르기를 어떻게 볼지; (@S6 · @S8)
- derived:internal_research — closed — 내부(레포) 조사 축; (@S7 · @S9)

## 2. Budget

- 질문 라운드: 10 · agent dispatch: 19 · coverage-mapper 1 · codex 실호출: 3 (성공 0)
- 조사 호출 5/60 (장치별: 커버리지 1 · 맹점 1 · 반론 0 · 레포 조사 2 · 만든 조사 1 · 본체 직접 7)
- 포화 판정 1: 아직 — 빈 곳 4개
- 사용자 종료(@S13) — 마지막 판정 아직

## 3. Steelman 원문

(steelman 0건 — payload §5 의 「검토」 항목)

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-23) — web: enabled
- check_verbatim_coverage.py — exit 3 (2026-12-23) — 상태 파일의 발화를 한 줄 꼴로 적어 읽지 못했다. 정해진 꼴로 바꿨다
- check_verbatim_coverage.py — exit 0 (2026-12-23)

## 5. 프로세스 로그

- round 1: path b — 지우는 때와 워크트리 자리. 앞 결정 둘과 부딪쳐 근거를 보이고 다시 물었다
- round 2: path b — 주인을 모르는 것의 처분, 토큰을 줄일 곳
- round 3: path b — 토큰을 다시 물었다. 앞 질문이 이미 있는 안내를 밝히지 않았고 비용을 겹쳐 셌다
- round 4: path b — qg 비용 · 겹치는 리뷰 · qg 사본 자리
- round 5: path b — qg agent 워크트리를 지우는 때, 겹치는 PR 과의 순서
- round 6: path a · b — 실험 agent 일곱으로 워크트리가 남는 원인을 확인하고, 지우는 방법과 조사 끝을 물었다
- round 7: path b — 분해 판단
- round 8: path b — brief 리뷰 1라운드의 결정 여섯(질문 호출 둘)
- round 9: path b — brief 리뷰 2라운드의 결정 여섯(질문 호출 둘)
- round 10: path b — brief 리뷰 3라운드의 결정 넷(질문 호출 하나)
- 절차와 달랐던 것 — 맹점 조사에는 조사 주장 계약의 전문 대신 줄인 글을 실었다. 포화 판정자에는 조사 원문을 붙이지 않고 원문을 모은 파일의 경로를 넘겼다
- agent dispatch 13 = 조사 5 · 포화 판정자 1 · 실험 agent 7

- 확인 RC1 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#정리를 자동으로 돌리는 훅 · 주기 작업 — 하지 않는 것으로 적혀 있다
- 확인 RC2 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#worktree 자리 통일은 하지 않는다 — 2026-12-09 사용자 결정이고, 다시 쌓이면 새 이슈로 넘긴다고 적혀 있다
- 확인 RC3 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#「에픽 worktree 는 걸음 6 까지」 — 재리뷰가 같은 agent 를 이어 부르므로 머지 뒤까지 둔다(사용자 결정 2026-12-10)
- 확인 RC4 — 확인 — docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md#주인 기록은 실패해도 경고만 내는 덤 — 지울지는 git 이 보이는 상태로 가른다(사용자 결정 2026-12-10)
- 확인 RC5 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#보낸 담당자는 ledger add — qg agent 의 worktree 는 살아 있는 agent 줄에만 적는다. 리뷰마다 새 격리 agent 를 띄우고 브랜치를 쥐지 않는다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_cleanup_epic — 에픽 칸이 같은 자원 줄만 돌고 worktree 는 지우지 않는다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_resource_dir — 폴더를 만들고 경로만 낸다. 자원 줄은 적지 않는다
- 확인 RC8 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#make_detached_worktree — 지금 선 worktree 꼭대기의 .claude/worktrees 에 만들어 worktree 안에서 돌면 겹친다
- 확인 RC9 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#trap — 끝날 때 작업 폴더를 지운다. 남은 qg-codex-rev 4,514개는 모두 고치기 전 이름 꼴이고 고친 뒤 꼴은 0개다(ls 로 셈)
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#resource_dir — 로드맵 2026-11-14-conductor-context-economy-brief 의 files/tmp 49개 중 32개 · 1,959MB 가 machine.md 에 없다(이름으로 셈 — 적혔다가 빠졌는지는 가리지 않았다)
- 확인 RC11 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#clear_stale_copy — 이름이 같은 브랜치 없는 사본을 --force 로 지우고 다시 만든다. 이름은 세션 id 앞 8자뿐이다. 실측: agent 워크트리들 안의 qg 세션 폴더 가운데 같은 id 앞 8자가 최대 10곳에 있다
- 확인 RC12 — 확인 — .gitignore#/.claude/* — .claude/quality-gates 아래 결과는 git status 에 나오지 않는다. 결과 폴더가 든 agent 워크트리는 97개 중 82개다(97 — 오늘 앞서 셌을 때는 98)
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#끝나 worktree 가 지워진 격리 agent 는 깨우면 — 리더의 worktree 에 다시 묶이니 새 격리 agent 를 보낸다
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md#5분 넘는 기다림 뒤의 캐시 쓰기 — 지휘 본체의 캐시 쓰기 가운데 한 시간 넘게 쉰 뒤의 몫이 A 56.2% · C 64.4%
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#꼭 이어서 해야하는거 아니면 — 「휴식이런거 보다 세션을 죽이고 다시 띄우는게 좋고 그걸 위해 우리 파일 구조를 만든거자나」 가 인용돼 있다(그 로드맵에 적힌 사용자의 말)
- 확인 RC16 — 확인 — plugins/spec-distill/references/conducting-resume.md#끊기 좋은 자리 — 에픽 머지 뒤 · 오래 쉰 뒤 등 다섯 자리에서 /clear 와 다시 부르는 두 줄을 권하라고 이미 적혀 있다(2026-11-29 부터). 하니스의 하위 agent 나 백그라운드 셸 일이 돌면 권하지 않고, hc 가 없어 담당자가 하위 agent 로 도는 동안도 끊는 자리가 아니라고 적혀 있다
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md#탐지 리뷰어 구성 정하기 — qg 의 리뷰어 구성은 그 에픽의 범위다. 끝났다는 기록은 찾지 못했다
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#시간과 쓴 양 — 한 번 평균 기본 리뷰 3.6–3.8달러어치, 지금 qg 36.4–45.9달러어치(차등 테스트를 뺀 값). 탐지만 바꿀 때 줄어드는 양의 답은 아니라고 적혀 있다
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#큰 파일과 묶음 — 쓴 양이 묶음 수와 함께 올랐고(diff 크기 효과와 가르지 못함), 큰 파일 15개 중 13개가 PR 에 함께 든 계획 · 설계 · 조사 문서였다
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#묶음마다 나란히 부른다 — 보안 · 외부 리뷰어를 묶음마다 부르고 리뷰어마다 diff 를 끝까지 읽게 한다
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#_plan_and_held — worktree 를 지울 때 그 안에 겹쳐 등록된 worktree 도 함께 다룬다
- 확인 RC22 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#보내기 — 돌려 본 것(2026-12-23 · Claude Code 2.1.357 · isolation: worktree 인 agent 일곱): 아무것도 안 하고 끝냄 → 지워짐 / origin/HEAD 로 옮겨 섬 → 지워지고 worktree-agent-* 브랜치만 남음 / 다른 커밋으로 옮겨 선 채 끝냄 → 남음 / 다른 커밋으로 갔다가 자기 브랜치로 돌아옴(무시되는 파일 하나를 남김) → 브랜치까지 지워짐 / 배경 작업이 도는 중에 보고 → 남고, 작업이 끝난 뒤에도 남음 / 배경 작업이 끝난 뒤 보고 → 지워짐
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-step-3.md#거절되면 자기 worktree 안쪽에 만든다 — 돌려 본 것(2026-12-23): 격리 agent 가 메인의 .claude/worktrees 바로 아래에 git worktree add · remove 를 부르면 둘 다 rc 0 이다. 지침의 근거인 2026-12-01 의 거절은 이번에 나오지 않았다. 세션을 EnterWorktree 로 연 경우는 재지 않았다
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#마지막 전체 리뷰는 — 과제별 리뷰와 끝 리뷰는 설치된 superpowers 7.0.2 의 subagent-driven-development 가 정한다(과제 리뷰를 건너뛰지 말라고 적혀 있다). devbrew 는 끝 리뷰에 물을 것만 더한다. 모델은 부르는 쪽이 고른다 — 횟수를 줄이는 것은 이 일의 대상 밖으로 둔다(@S8)
- 확인 RC25 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 준비 · 브랜치 없음. 2026-12-23-skill-size-compaction-brief 의 E6(지휘 참고 파일)은 E1 을 기다리는 중이고 같은 지휘 문서를 나눈다. single-spec-conductor E1 은 구현 중(#507). 이슈 #405 · #457 · #479 · #321 은 모두 열려 있다
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#disposable_kind — merge_check.py 가 git worktree add --detach 로 만든 merge-check/run-*/base · merged 를 경로 꼴로 보고 일회용으로 가른다
- 확인 RC27 — 확인 — docs/git-workflow/branch-strategy.md#git worktree add -b — `../<폴더>` 에 만들라고 적혀 있다. plugins/project-init/templates 의 github-flow · git-flow · trunk-based 안 branch-strategy.md 셋도 같다
- 확인 RC28 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#폴더는 머지 뒤 리더가 지운다 — 일회용 사본은 결과를 적은 즉시 지우고 꼭대기 결과물은 두라고 적혀 있다
- 확인 RC29 — 확인 — plugins/quality-gates/README.md#git worktree add ../pr-123 pr-123 — 레포 밖 옆 폴더다
- 확인 RC30 — 확인 — plugins/spec-distill/README.md#`.claude/worktrees/` 는 레포 `.gitignore` 에 더한다 — 더하지 않을 때 qg 판정이 degraded 가 된다고 적혀 있다
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def may_unlock — 잠금 사유에서 프로세스 번호를 읽어 주인이 죽었으면 푼다. 번호는 agent 가 아니라 세션의 것이다. 2026-12-23 에 잰 값: agent 워크트리 96개 중 잠금 없음 95 · 프로세스 살아 있음 1 · 죽음 0
- 확인 RC32 — 확인 — plugins/spec-distill/references/conducting-step-3.md#그 브랜치에 쓸 때(기록 · PR)는 거기서 한다 — 계획 agent 가 돌아온 뒤 지휘가 그 워크트리를 에픽 워크트리로 이어 쓴다

- 대체됨: agent worktree 98개가 새고 있다 → 하니스가 30일 뒤 거두고 있어 한 달 치가 쌓여 있다 (조사 3 · 4)
- 대체됨: 수리 뒤에도 codex 폴더가 샌다 → 남은 것은 모두 고치기 전 코드가 만든 것이다 (조사 4)
- 대체됨: 조사 5 의 비용 몫 → 이어 연 세션이 앞 대화를 복사해 같은 응답을 두 번 셌다(겹친 것 $442). 겹침을 뺀 값: 합 $5,621 · 본 세션 53% · 지휘 22%($1,210) · 리뷰어 agent 18% · 범용 리뷰 10% · 구현 담당 본 세션 10% · qg 본 세션 9% · 구현 agent 7% · qg 담당 agent 5%. 본 세션이 한 시간 넘게 쉰 뒤 다시 쓴 값 $576(10%), 그중 지휘 $318. 본 세션 비용의 73% 가 맥락 20만 넘은 응답에서 났다
- 대체됨: agent 워크트리는 30일 뒤에야 거둬진다 → 깨끗이 끝나면 바로 지워지고, 위 두 경우만 30일을 기다린다 (조사 12)
- 대체됨: 워크트리 안에서 한 층에 만드는 것은 거절된다 → 하위 agent 에서는 되었다 (조사 12)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 1단계에서의 선택: 추가 라운드를 열지 않음. 3라운드의 지적 7건(정할 것 4 · 고칠 것 3)은 모두 문서에 반영했고 구조 게이트를 지났지만, 고친 글을 리뷰어가 다시 보지는 않았다
- 결정: `## 8. 리뷰 결정` 16건 · 열린 채 남은 항목 0건 · 반영했으나 관측되지 않은 항목 7건(abf668a4#r3.1 · abf668a4#r3.2 · abf668a4#r3.3 · abf668a4#r3.4 · 1677e331#r3.1 · 1677e331#r3.2 · eb353eb4#r3.1)
- codex: 없음 — exit_nonzero(사용 한도, 세 라운드 모두 불렀으나 돌지 못함) · 웹: Claude doc-critic-web · codex 부재
- degrade: critic:문서와 프로필을 글로 싣지 않고 같은 바이트의 사본 파일을 읽게 함
- degrade: pipeline:재비판도 같은 방식으로 읽게 함
- 참고: overdesign 1건을 brief §3 OQ10 으로 옮김(41df26ba#r1.1)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (지우는 때):
  > "일하는 자리에서 지우기 — 결과를 거두면 그 작업의 워크트리와 임시 폴더를 바로 지우고, 끊겨 남은 것은 다음 지휘나 qg 를 시작할 때 거둔다. 새 훅은 없다"
- **S3** ☑ 선택 (워크트리 자리):
  > "기본으로, 막지 않기 — devbrew 의 코드와 지시가 늘 .claude/worktrees 바로 아래에 만들고, 환경이 거절하면 지금처럼 다른 곳에 만들고 알린다"
- **S4** ☑ 선택 (주인 모를 것):
  > "적어 둔 것만 지우기 — 만들 때 장부에 자동으로 적히게 고치고 적힌 것만 지운다. 주인 모르는 것은 목록으로 보인다. agent 워크트리는 Claude Code 가 30일 뒤 거둔다"
- **S5** ☑ 선택 (토큰):
  > "지휘 세션 짧게 끊기 — 에픽 하나가 끝나거나 오래 쉬었다 이을 때 새 세션에서 파일에 적힌 상태로 이어 가게 안내한다. 강제하지 않는다"
- **S6** ☑ 선택 (토큰 — 다시 물음):
  > "안내 고치고 리뷰도 조사 — 이미 있는 비우고 잇기 안내가 왜 안 나오는지 찾아 고치고, 리뷰 쪽은 되풀이해 읽는 곳을 조사한 뒤 줄일 것을 하나씩 묻는다 (바로잡은 사실로 S5 를 다시 물은 답)"
- **S7** ☑ 선택 (qg 비용):
  > "qg 로드맵에 넘기기 — 잰 값과 큰 문서가 묶음을 늘린다는 사실을 qg 다시 짜기 E5 에 넘기고 여기서는 qg 리뷰 비용을 고치지 않는다"
- **S8** ☑ 선택 (겹치는 리뷰):
  > "둘 다 그대로 — 구현 끝의 브랜치 전체 리뷰와 머지 앞 qg 를 둘 다 둔다"
- **S9** ☑ 선택 (qg 사본 자리):
  > "이 사본만 안쪽에 — qg 가 잠깐 쓰는 코드 사본은 지금처럼 그 워크트리 안쪽에 두고, 나머지 워크트리는 한 층으로 한다"
- **S10** ☑ 선택 (qg agent 워크트리를 지우는 때):
  > "결과 옮긴 뒤 바로 — 최종 보고를 받고 결과가 보관 폴더에 있는 것을 확인하면 qg agent 의 워크트리를 지운다. 질문을 남기고 멈춘 agent 는 남긴다. 구현 담당의 워크트리는 머지 뒤까지 둔다"
- **S11** ☑ 선택 (겹치는 PR):
  > "설계는 지금, 구현은 뒤 — 겹치는 문서를 고치는 것은 #506 · #507 · #508 이 머지된 뒤에 한다"
- **S12** ☑ 선택 (지우는 방법):
  > "깨끗이 끝내게 하기 — qg agent 가 결과를 보관 폴더로 옮기고, 배경 작업이 끝나길 기다리고, 처음 브랜치로 돌아간 뒤 보고한다. 그러면 Claude Code 가 지우고 남은 것만 지휘가 지운다"
- **S13** ☑ 선택 (조사):
  > "여기서 끝내기 — 조사를 끝내고 정리 문서를 쓴다"
- **S14** ☑ 선택 (분해 판단):
  > "spec 하나로 — 설계는 하나로 쓰고 PR 은 정리 먼저, 안내 나중으로 둘로 나눈다"
- **S15** ☑ 선택 (지우는 근거 — 12-10 결정과의 충돌):
  > "적힌 것만 지우기 — 이번 정리에서만 앞 결정(2026-12-10, 주인 기록은 지울지 가르는 근거로 쓰지 않는다)을 바꿔, 적혀 있어야 지운다. 원래 결정과 다시 정한 결정을 함께 적는다"
- **S16** ☑ 선택 (하지 않는 일 — 리뷰 줄이기):
  > "두 리뷰만 유지로 좁히기 — 하지 않는 일을 구현 끝 전체 리뷰와 머지 앞 qg 중 하나를 빼는 일로 좁힌다. 다른 줄일 방법은 하나씩 묻고 정한다"
- **S17** ☑ 선택 (테스트 대조 사본의 자리):
  > "예외로 두기 — 머지 전 전체 테스트를 견주는 코드 사본은 qg 사본처럼 예외로 적고 지금 자리에 둔다"
- **S18** ☑ 선택 (워크트리 안내 문서):
  > "안내 넷도 바꾸기 — 이 레포의 브랜치 안내와 project-init 안내를 .claude/worktrees/<이름> 으로 고치는 것을 범위에 넣는다"
- **S19** ☑ 선택 (보고 없이 끊긴 agent):
  > "모르면 목록으로만 — 아직 일하는지 알 수 없으면 쓰는 중으로 본다. 다음 시작 때는 끝난 것이 확인된 워크트리와 임시 폴더만 지운다"
- **S20** ☑ 선택 (질문을 남기고 멈춘 qg agent):
  > "남기는 방법 찾기 — 멈출 때 워크트리가 남게 하는 방법을 열린 질문으로 올려 설계에서 정한다"
- **S21** ☑ 선택 (쌓인 것과 장부 조건):
  > "확인받으면 지우기 — 장부 조건은 앞으로의 자동 정리에만 건다. 쌓인 것은 장부에 없어도 목록을 보이고 확인받아 지운다. 주인 모르는 agent 워크트리도 넣는다"
- **S22** ☑ 선택 (담당 agent 의 임시 폴더를 지우는 때):
  > "워크트리와 같이 — qg agent 것은 결과를 옮긴 뒤 바로, 구현 담당 것은 머지 뒤에 지운다. 큰 사본만 지금처럼 즉시 지운다"
- **S23** ☑ 선택 (다른 레포로 나가는 안내):
  > "무시 설정도 안내 — 안내 셋도 고치고, 먼저 .gitignore 에 .claude/worktrees/ 를 넣으라는 한 줄을 더한다. project-init 이 .gitignore 를 직접 고치지는 않는다"
- **S24** ☑ 선택 (qg 설명서의 예시):
  > "설명서도 바꾸기 — 이 설명서의 예시도 같은 자리로 고치는 것을 범위에 넣는다"
- **S25** ☑ 선택 (세션 임시 폴더):
  > "끝난 세션 것만 — 이 레포의 끝난 세션 것만 목록에 올려 확인받고 지운다. 도는 세션과 다른 레포의 것은 뺀다"
- **S26** ☑ 선택 (이름만 남은 브랜치):
  > "이 브랜치만 치우기 — worktree-agent- 로 시작하고 origin/main 에 모두 들어간 브랜치만 이번에 한 번 치울 목록에 넣고 확인받아 지운다. 다른 브랜치는 건드리지 않는다"
- **S27** ☑ 선택 (계획 담당의 워크트리와 임시 폴더):
  > "계획도 머지 뒤 — 에픽 브랜치에서 일한 계획·구현 담당 것은 머지 뒤까지 둔다. 「거두면 바로」는 qg처럼 브랜치를 쥐지 않은 담당만이다. 지휘가 놓은 옛 자리는 지금처럼 확인 뒤 지운다"
- **S28** ☑ 선택 (쌓인 워크트리를 치울 때의 안전 조건):
  > "안전 조건 유지 — 장부 조건만 뺀다. 안 커밋한 변경이 있거나, 커밋이 다른 브랜치에 없거나, 쓰는 세션이 있으면 목록에서 빼고 「남긴 것」으로 까닭과 함께 따로 보인다"
- **S29** ☑ 선택 (끊긴 agent 가 끝났는지 확인하는 방법):
  > "잠금으로 확인 — 잠금에 적힌 프로세스가 죽었으면 끝난 것으로 본다. 살아 있거나 잠금이 없으면 지금 결정대로 목록으로만 보인다. 「방법이 없다」는 위험 줄도 바로잡는다"
- **S30** ☑ 선택 (qg 설명서의 무시 설정):
  > "같은 한 줄 더하기 — quality-gates 설명서의 예시에도 같은 한 줄(먼저 .gitignore 에 .claude/worktrees/ 를 넣는다)을 함께 싣는다"

## 7. 확산 원자료

- «cc-worktrees» — https://code.claude.com/docs/en/worktrees — agent 워크트리의 자동 정리와 30일 정리, 무시되는 파일의 처리
- «cc-changelog» — https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md — 워크트리 정리 수정 이력
- «cc-88255» — https://github.com/anthropics/claude-code/issues/88255 — 쓰던 워크트리가 지워졌다는 보고
- «cc-26725» — https://github.com/anthropics/claude-code/issues/26725 — 비정상 종료 뒤 남는 워크트리
- «cc-hooks» — https://code.claude.com/docs/en/hooks#worktreecreate — 위치를 바꾸는 훅과 자동 정리
- «cc-pricing» — https://platform.claude.com/docs/en/about-claude/pricing — 모델별 단가
- «worktrunk» — https://github.com/max-sixty/worktrunk — 워크트리 관리 도구
- «git-cleanup» — https://github.com/trailofbits/skills/tree/main/plugins/git-cleanup — 확인받고 지우는 플러그인
- «stalewood» — https://github.com/retif/stalewood — 합쳐진 워크트리를 지우는 명령

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.2 · "고친다 — 적힌 것만 지우기" — 「장부에 적힌 것만 지운다」 는 주인 기록을 지울지 가르는 근거로 쓰지 않기로 한 2026-12-10 사용자 결정과 부딪칠 수 있는데, 문서는 모델의 해석으로 이를 풀었고 사용자에게 이 충돌을 보이고 물은 기록이 없다
- D1.2 · r1 · adopt · 0fbd6ae3#r1.1 · "고친다 — 두 리뷰만 유지로 좁히기" — 「리뷰 횟수나 확인 항목을 줄이는 일」 을 통째로 하지 않는 일로 못박았지만, 사용자가 고른 것은 겹치는 두 리뷰를 그대로 둔다는 것뿐이고 다른 줄일 방법은 하나씩 묻기로 열어 두었다
- D1.3 · r1 · adopt · abf668a4#r1.3 · "고친다 — 예외로 두기" — 한 층 규칙의 예외가 qg 의 코드 사본 하나뿐인데, 머지 전 전체 테스트를 견주는 사본도 워크트리이고 지금 지휘 폴더 안에 있어 이 규칙과 어긋난다
- D1.4 · r1 · adopt · abf668a4#r1.4 · "고친다 — 안내 넷도 바꾸기" — devbrew 의 지시는 늘 정해진 한 자리에 워크트리를 만든다고 정했지만, 이 레포의 브랜치 안내와 project-init 이 나눠 주는 안내 셋은 레포 밖 옆 폴더에 만들라고 적고 있고 문서는 이를 다루지 않는다
- D1.5 · r1 · adopt · 402da1b4#r1.1 · "고친다 — 모르면 목록으로만" — 자동으로 지우는 조건에 「쓰는 agent 가 없을 것」 이 들어 있지만, 문서 스스로 그것을 알 방법이 없다고 적으면서 어떻게 가를지는 열린 질문으로 올리지 않았다. 끊겨 남은 워크트리를 다음 시작 때 거두는 일이 여기에 걸린다
- D1.6 · r1 · adopt · abf668a4#r1.1 · "고친다 — 남기는 방법 찾기" — 질문하고 멈춘 qg agent 의 워크트리는 남긴다고 정했지만, 같은 문서가 고른 「깨끗이 끝내 Claude Code 가 지우게 한다」 는 방식에서는 멈춘 agent 의 워크트리도 지휘가 손대기 전에 지워질 수 있다
- D2.7 · r2 · adopt · abf668a4#r2.2 · "고친다 — 확인받으면 지우기" — 장부에 적혀 있어야만 지운다는 조건과, 지금 쌓인 약 18GB 를 확인받고 치운다는 결정이 부딪친다. 지금 쌓인 것은 대부분 장부에 없어서, 조건을 글자대로 따르면 한 번 치우기로 지울 수 있는 것이 거의 없다
- D2.8 · r2 · adopt · abf668a4#r2.4 · "고친다 — 워크트리와 같이" — 결과를 거두면 임시 폴더도 바로 지운다고 정했지만, 지금 지휘 규칙은 담당자의 임시 폴더를 머지 뒤까지 둔다. 머지까지 이어 부르는 구현 담당의 임시 폴더를 언제 지우는지도 적혀 있지 않다
- D2.9 · r2 · adopt · abf668a4#r2.1 · "고친다 — 무시 설정도 안내" — project-init 이 나눠 주는 안내는 다른 레포에서 쓰인다. 워크트리를 레포 안 .claude/worktrees 에 만들라고 바꾸면 그 폴더를 git 이 무시하지 않는 레포에서는 워크트리가 추적 안 된 파일로 나타나는데, 문서는 이를 다루지 않는다
- D2.10 · r2 · adopt · abf668a4#r2.3 · "고친다 — 설명서도 바꾸기" — 워크트리를 레포 밖 옆 폴더에 만들라는 안내가 고치기로 한 넷 말고 하나 더 있다. quality-gates 설명서의 다른 브랜치 검사 방법이다
- D2.11 · r2 · adopt · abf668a4#r2.5 · "고친다 — 끝난 세션 것만" — 치우기로 한 약 18GB 가운데 6.0GB 는 Claude Code 가 세션마다 만드는 임시 폴더다. devbrew 가 만든 것이라는 근거가 없고, 다른 레포나 지금 도는 세션의 파일도 섞여 있을 수 있다
- D2.12 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 이 브랜치만 치우기" — 워크트리가 지워진 뒤 이름만 남은 브랜치 258개도 거둘지를 사용자에게 묻지 않았다고 문서가 스스로 적었지만, 이 물음은 열린 질문 목록에 없고 위험 줄에만 있다
- D3.13 · r3 · adopt · abf668a4#r3.1 · "고친다 — 계획도 머지 뒤" — 계획 담당 agent 의 워크트리와 임시 폴더를 언제 지울지 정해져 있지 않다. 「결과를 거두면 바로 지운다」 는 기본을 그대로 따르면, 지금 지휘가 계획 뒤에 이어 쓰는 워크트리를 지우게 된다
- D3.14 · r3 · adopt · abf668a4#r3.3 · "고친다 — 안전 조건 유지" — 지금 쌓인 워크트리를 확인받고 한 번 치울 때, 커밋하지 않은 변경이 있거나 다른 세션이 지금 쓰는 워크트리도 지울 목록에 들어가는지 정해져 있지 않다. 장부 조건을 뺀다는 것만 적혀 있고, 나머지 안전 조건이 남는지는 두 가지로 읽힌다
- D3.15 · r3 · adopt · abf668a4#r3.4 · "고친다 — 잠금으로 확인" — 끊긴 agent 가 끝났는지 알 방법이 없다는 전제로 「모르면 목록으로만」 을 정했지만, 부분적인 방법은 있다. Claude Code 가 agent 워크트리에 거는 잠금에는 띄운 세션의 프로세스 번호가 적혀 있어, 그 프로세스가 죽었으면 agent 도 끝난 것으로 볼 수 있다. 문서는 이 사실을 적지 않았고, 무엇을 「끝난 것이 확인됐다」 로 볼지도 열린 질문에 없다
- D3.16 · r3 · adopt · abf668a4#r3.2 · "고친다 — 같은 한 줄 더하기" — quality-gates 설명서의 예시도 .claude/worktrees 아래로 옮기기로 했지만, 먼저 그 폴더를 git 이 무시하게 하라는 한 줄은 project-init 안내 셋에만 붙이기로 했다. 이 설명서도 다른 레포에서 읽히고, 무시 설정이 없으면 quality-gates 자신의 판정이 나빠진다
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-resource-use-brief--6405633c1b7d2cde r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-resource-use-brief--6405633c1b7d2cde r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-resource-use-brief--6405633c1b7d2cde r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
