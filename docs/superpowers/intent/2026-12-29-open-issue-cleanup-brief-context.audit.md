---
type: context-audit
payload: 2026-12-29-open-issue-cleanup-brief-context.md
created_at: 2026-12-29
session_id: 9a94f2b0-82ba-4e68-8e2d-3c978aa08064
source: spec-distill context-build
---

# 열린 이슈 정리 — Context Audit

## 1. Coverage Ledger

- floor:root_problem — closed — 의도 맞추기 기록의 원문 절과 받은 답 (@S1)
- floor:landscape — closed — 외부 선례 무관 (@S4)
- floor:skepticism — closed — §5 의 검토 항목(steelman 0건), 경계와 순서는 규칙으로 정함 (@S7)
- floor:blind_spot — closed — 맹점 조사의 위험 아홉을 규칙 다섯으로 받음 (@S7)
- floor:open_questions — closed — 설계로 넘길 질문의 목록을 확인 (@S8)
- derived:internal_research — closed — 레포 주장을 산출했다; 조사 결과를 규칙과 범위로 처분 (@S7)
- derived:closing_evidence — closed — 이슈마다 닫는 증거가 정해져야 로드맵이 끝난다; 범위와 끝나는 기준 (@S2 · @S3 · @S5 · @S6)

## 2. Budget

- 질문 라운드: 3 · agent dispatch: 3 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 2/60 (장치별: 커버리지 1 · 맹점 1 · 반론 0 · 레포 조사 0 · 만든 조사 0 · 본체 직접 2)
- 포화 판정 1: 아직 — 빈 곳 6개
- 사용자 종료(@S9) — 마지막 판정 아직

## 3. Steelman 원문

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-29) — web: enabled
- check_verbatim_coverage.py — pass (2026-12-29)

## 5. 프로세스 로그

- round 1: b — 맡을 이슈의 범위, 다섯 항목, 외부 선례를 정했다
- round 2: b — 끝나는 기준, 재현되지 않을 때, 규칙 다섯, 넘길 질문을 정했다
- round 3: a · b — 넘긴 질문의 코드를 읽고 조사를 마쳤다. 나누기로 했다

- 대체됨: 원격 머신이 등록되지 않은 환경이다 → 머신 하나(`air`)가 등록돼 있고 지금 닿지 않는다 (조사 4)
- 확인 RC1 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC2 — 확인 — docs/superpowers/specs/2026-12-29-open-issue-fixes-1-design.md#4-PR 표(PR 1~4 와 닫는 이슈) — 주장과 일치
- 확인 RC3 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md##442 의 8번 항목 · #487 의 build_brief_bundle.py 「형제」 주석 항목 — 이전 조사의 기록이 그렇게 적었다는 것까지만 맞다. 이슈 본문과는 대조하지 않았다
- 확인 RC4 — 확인 — plugins/quality-gates/scripts/verdict.py#new_failures_value — 잰 수가 0 이면 `unmeasured` 를 낸다. 돌린 파일 안에서 건너뛴 테스트의 경우는 이 자리로 알 수 없다
- 확인 RC5 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#에픽의 칸 목록 — 주장과 일치
- 확인 RC6 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#E9 — 이 로드맵이 받은 이슈 닫기 — 주장과 일치
- 확인 RC7 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#E4 — reviewing-brief 와 두 skill 이 함께 쓰는 엔진 — 주장과 일치
- 확인 RC8 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#E4 의 경로 예약 — 주장과 일치
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#overlaps — 주장과 일치
- 확인 RC10 — 확인 — shared/docreview/scripts/docreview_state.py#exempt_scopes — 주장과 일치
- 확인 RC11 — 확인 — shared/docreview/scripts/docreview_state.py#GATE_ROWS — 주장과 일치
- 확인 RC12 — 확인 — shared/docreview/scripts/docreview_state.py#observe_ledger — `adopted` 를 `applied` · `expired` 로 옮기는 자리가 여기다. 걷으면 막힌다는 것은 코드를 읽은 판단이고 돌려 보지 않았다
- 확인 RC13 — 확인 — shared/docreview/scripts/docreview_state.py#g["stagnation"] — 진행 0 이고 열린 계보가 같으면 선다. 걷으면 거짓으로 선다는 것은 코드를 읽은 판단이다
- 확인 RC14 — 확인 — shared/docreview/scripts/docreview_route.py#_permit_covers — 허가가 앵커를 덮지 않으면 보호 절 지적을 decide 로 올린다. 라운드마다 되묻는다는 것은 코드를 읽은 판단이다
- 확인 RC15 — 확인 — shared/docreview/scripts/docreview_route.py#_auto_decides — 주장과 일치
- 확인 RC16 — 확인 — plugins/spec-distill/references/docreview-profiles/brief.md#immutable: ["^6\\."] — 주장과 일치
- 확인 RC17 — 확인 — shared/docreview/scripts/docreview_anchor.py#cmd_check_intent — 주장과 일치
- 확인 RC18 — 확인 — shared/tests/fixtures/docreview/cases.sh#case_T18_adopt_issues_permit — 주장과 일치
- 확인 RC19 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#낮춘 지적 질문과 판정 펜스의 QG_ARGS_RR — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#PICK_KINDS = ("고른 제안", "되올린 지적") — 주장과 일치
- 확인 RC22 — 확인 — docs/superpowers/specs/2026-09-06-document-review-redesign-design.md#C2 · D12 — 주장과 일치
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/user_words.py#_droppable — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/user_words_model.py#hold_unconfirmed — 주장과 일치
- 확인 RC25 — 확인 — docs/testing.md#지우기 · 합치기 · 줄이기의 승인과 기록 — 주장과 일치
- 확인 RC26 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC27 — 확인 — plugins/spec-distill/references/merge-order.md#전체 테스트를 건너뛰는 기준 2 — 주장과 일치
- 확인 RC28 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#dedup — 주장과 일치
- 확인 RC29 — 확인 — plugins/spec-distill/agents/coverage-mapper.md#tools: — 주장과 일치
- 확인 RC30 — 확인 — plugins/spec-distill/references/conducting.md#알림 도구(`PushNotification`) — #265 의 11번: 「보고 있으면 보내지 않는다」 문장은 없고 도구가 없을 때 할 일이 적혀 있다. 지휘 세션 본체에 도구가 있는지는 재지 않았다
- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/worktree-entry.md#EnterWorktree(name=<kebab-topic>) — #265 의 20번 자리는 여기와 intent-sync SKILL.md 의 「승낙 시 절차」 둘이다. 1 이나 2 가 실패하면 멈추라고 적혀 있고, 방금 만든 작업 트리인지 보는 검사는 없다
- 확인 RC32 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하나면 그것 — #266 의 12번: 남은 하나가 「검사 불가」 일 때 고를지 적혀 있지 않다
- 확인 RC33 — 미확인 — plugins/spec-distill/references/conducting-step-3.md#옮겨 가는 길 — #265 의 10번: 다른 작업 폴더의 하위 agent 가 메인 체크아웃의 `.claude` 파일을 읽을 수 있다는 정비 로드맵 E7 의 기록(conducting-result.md 31-RC13)을 읽기만 했고 다시 재지 않았다
- 확인 RC44 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#이번 라운드의 마지막 판결이 `DONE` 이거나 — 마지막 판결이 FAILED 면 원문이 있어도 실패로 알리고 codex 의 목록을 싣지 않는다. 앞선 DONE 의 원문에서 다시 옮기는 길은 목록이 깨졌을 때만 있다
- 확인 RC45 — 확인 — plugins/quality-gates/scripts/artifact_round.sh#merge — `--codex` 를 받을 때만 codex 의 목록을 병합에 싣는다. 싣는지는 skill 의 글이 정한다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#reasons — 관문을 닫는 까닭을 고르면서 git 상태를 쓰지 않는다(`del git_state`). 막는 지적 없이 닫힌 리뷰 뒤의 새 커밋은 까닭에 들지 않는다
- 확인 RC47 — 확인 — plugins/spec-distill/references/conducting-step-5.md#관문(`gate`)→ 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 — 관문을 지난 뒤에도 정해진 순서대로 커밋이 더 생긴다. 새 커밋이면 모두 막는 규칙은 이 순서와 부딪힌다
- 확인 RC48 — 확인 — plugins/spec-distill/herdr/lookout/sessions.js#repoRef — 레포를 머신 이름과 git 공용 폴더로 가린다. 수집기는 레포마다 `github_url` 도 낸다
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#다른 머신의 레포로 본다(AC8) — `hc machine ls` 로 재니 머신 하나(`air`)가 등록돼 있고 상태는 unreachable(ssh 시간 초과)이다
- 확인 RC50 — 확인 — shared/docreview/scripts/docreview_state.py#GATE_ROWS — 승인을 막는 줄은 다섯이다. 허가 절차에서 나오는 것(반영 대기 · 만료)을 빼면 사용자가 정할 지적, 반영하지 않은 고치기, 범위 검사(`docreview_anchor.py` 의 check-intent)가 거부한 고치기가 남는다. 막는 물음은 라운드 질문만 연다(brief 리뷰 1 · 3라운드에서 바로잡음)
- 확인 RC51 — 확인 — shared/docreview/scripts/docreview_route.py#_auto_decides — 지적 없이 바뀐 절 · check-intent 거부 · 채택 후 미적용 셋을 스스로 질문으로 올린다. 보호 절 승격은 `_classify_items` 에 따로 있어 허가를 걷어도 남는다(brief 리뷰 1라운드에서 바로잡음)
- 확인 RC52 — 확인 — plugins/spec-distill/skills/context-build/references/worktree-entry.md#1 이나 2 가 실패하면 다음으로 가지 않고 — 브랜치 이름을 바꾸기 전에 방금 만든 워크트리인지 보는 걸음이 없다(#265 의 20번에 고칠 것이 있다)
- 확인 RC53 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하나면 그것 — 셀 수 없는 줄 하나뿐일 때 할 일이 적혀 있지 않다(#266 의 12번에 고칠 것이 있다)
- 확인 RC34 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md#31-RC13 — 원격 브랜치 `origin/feature/stale-conducting-team-fixes` 의 글로 확인했다
- 확인 RC35 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md#31-RC19 — 위와 같다
- 확인 RC36 — 확인 — plugins/spec-distill/scripts/conductor_status.py#cross_view — 다른 로드맵과의 예약 겹침과 바꾼 파일 겹침을 계산한다. RC9 는 `roadmap_status.py` 의 `overlaps` 에만 맞는 말이다
- 확인 RC37 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#### E4 — 문서 리뷰 skill 둘 — 엔진을 고치는데 경로 예약은 「없음」 이고, 같은 파일을 예약한 다른 로드맵에 브랜치가 생기면 그 머지를 기다린다
- 확인 RC38 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#K8 — 위험 — 실패 양식 — 주장과 일치
- 확인 RC39 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#### E8 — 로드맵 · 이슈 · 메모리 · 남은 브랜치 — 이슈 번호를 「한다」 줄에 적은 선례가 있다
- 확인 RC40 — 확인 — shared/docreview/scripts/docreview_state.py#scope_problem — 원문 · 결정 기록 절의 보호가 허가와 일반 fix 에 함께 쓰인다
- 확인 RC41 — 확인 — shared/tests/fixtures/docreview/cases.sh#permit — 다시 세어 이 파일 194줄, shared/tests 전체 19파일 263줄
- 확인 RC42 — 확인 — plugins/spec-distill/references/conducting-step-3.md#이 세션이 한 번에 한 에픽씩, 의존 사슬의 앞쪽부터 직접 한다 — 주장과 일치
- 확인 RC43 — 확인 — docs/testing.md#PR 하나가 묶음 하나이고 승인도 한 번이다. — 주장과 일치

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 9건 · 열린 채 남은 항목 0건 · 3라운드의 고치기 9건은 문서에 반영했고 다시 리뷰받지 않았다(사용자가 추가 라운드를 열지 않았다)
- codex: 있음 — 3라운드 `codex/raw-e6ba8417.md` · 옮긴 지적 9개(재비판이 2개를 기각) · 1 · 2라운드는 없음(usage_limit_exceeded). 부른 횟수 4, 답 1 · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:usage_limit_exceeded(1 · 2라운드)
- 절차와 다르게 한 것: 3라운드에서 한도로 실패한 codex 를 같은 라운드에 다시 띄웠다 · 재비판에 준 번들에서 같은 글이 되풀이되는 두 곳(frontmatter 의 D1 – D20, audit §6 사본)을 「위와 같다」 로 줄였다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 답:
  > ①②③ 모두 (Recommended) — 코드를 고치거나 걷어내면 닫히는 것 · 직접 돌려 보고 결과를 적어야 닫히는 것 · 동작을 먼저 함께 정해야 하는 것을 모두 이 로드맵이 맡는다
- **S3** ☑ R1 답:
  > 맡아서 해결 (Recommended) — #265 의 10 · 11 · 16 · 20번과 #266 의 12번
- **S4** ☑ R1 답:
  > 외부 선례 무관 (Recommended) — 레포 안의 결함을 고치고 걷어내는 일이라 지금은 찾지 않는다. 필요한 에픽만 설계할 때 찾는다
- **S5** ☑ R2 답:
  > 구현해서 머지까지 (Recommended) — 동작을 먼저 정해야 하는 이슈는 설계를 함께 정하고 만들어 머지한 뒤 닫는다
- **S6** ☑ R2 답:
  > 잰 것을 적고 닫기 (Recommended) — 무엇을 몇 번 돌릴지 먼저 정해 돌리고, 조건과 결과를 이슈에 적고 닫는다. 나중에 실제로 생기면 다시 연다
- **S7** ☑ R2 답:
  > 다섯 다 두기 (Recommended) — (1) 고치기 직전에 코드를 다시 확인한다 (2) 문서 리뷰 엔진은 이 로드맵이 먼저 고치고 다른 두 로드맵이 그 뒤에 고치며, 사용자 원문을 못 고치게 하는 보호는 남긴다 (3) 이슈는 모든 항목이 끝난 것을 확인한 뒤 사용자 승인을 받아 닫고, PR 에 자동으로 닫는 말을 쓰지 않는다 (4) 지휘 도구의 결함을 새로 찾아도 이 로드맵에 더하지 않는다 (5) 에픽은 되도록 적게 나눈다. 로드맵 문서에만 적고 레포의 지침이나 장치는 바꾸지 않는다
- **S8** ☑ R2 답:
  > 이대로 넘기기 (Recommended) — 넷(문서 리뷰에 남은 멈추는 질문과 그 기준 · #590 의 1번 · #377 의 새 커밋 · #451 의 확인 방법)을 열린 질문으로 적고 해당 에픽의 설계 대화에서 정한다
- **S9** ☑ R3 답:
  > 여기서 마치기 (Recommended) — 판정이 「아직」 인 채로 조사를 마쳤다고 기록에 남긴다. 남은 넷은 에픽마다 설계할 때 코드를 다시 확인하고 정한다
- **S10** ☑ R3 답:
  > 그때 켜 두겠음 (Recommended) — #451 을 확인할 차례에 맥북에어를 켜 달라고 말하면 켜 둔다
- **S11** ☑ R3 답:
  > 나눈다 — 로드맵 잡기로 (Recommended) — 지금까지의 내용을 문서로 확정한 뒤 에픽 표를 만들어 승인받는다. 에픽은 열 개보다 적게 묶는다
- **S12** ☑ R4 답:
  > 여기서 해결 (Recommended) — 다섯을 그대로 맡고, 정비 로드맵이 먼저 닫지 않게 한다는 것을 문서에 적는다. 「맡은 곳이 없는」 이라는 말은 사실대로 고친다.
- **S13** ☑ R4 답:
  > 여기가 먼저 (Recommended) — #451 · #456 을 E5 앞에 하고 대시보드 로드맵에 알린다. 지금 그쪽 E1 이 같은 파일을 고치고 있어 E1 의 머지는 기다린다(E1 조건은 리뷰어가 아니라 제가 더한 것).
- **S14** ☑ R4 답:
  > 원문은 막고 되돌리기 (Recommended) — 사용자 원문이 바뀌면 승인을 막고 되돌리게 한다. 보이기만 하는 것은 목표 · 범위 같은 절에만 적용한다.
- **S15** ☑ R4 답:
  > 확인 둘은 여기서 (Recommended) — 글 세 칸은 E7 이 고치고, 재 보는 일 둘은 이 로드맵이 맡는다. 정비 로드맵에 알리고 나눠 맡는 이슈로 적는다.
- **S16** ☑ R4 답:
  > 알리고 예약하기 (Recommended) — 에픽 표를 승인받으면 곧바로 두 로드맵의 리더에게 순서를 알리고, 엔진 에픽에 고칠 폴더를 예약으로 적는다.
- **S17** ☑ R4 답:
  > 한 번 정하면 안 묻기 (Recommended) — 이미 고치기로 하신 보호 절은 다음 라운드에 다시 묻지 않게 이 부분도 함께 손본다. 처음 한 번은 묻는다.
- **S18** ☑ R4 답:
  > 게시도 skill 로 (Recommended) — 둘째 항목도 이 로드맵이 해결한다. 어떤 skill 로 할지는 그 에픽의 설계 대화에서 정한다.
- **S19** ☑ R5 답:
  > 남은 것도 해결 (Recommended) — 두 부분을 걷은 뒤 남는 항목도 이 로드맵이 해결한다. 먼저 재현해 보고, 재현되지 않으면 정하신 대로 잰 것을 적고 끝낸다. 일이 꽤 는다.
- **S20** ☑ R5 답:
  > 덧붙인 말을 뺀다 (Recommended) — 「새로 찾은 지휘 도구의 결함을 고치는 일」 만 범위 밖으로 남긴다. 이슈에 적힌 확인은 범위 안이다.

## 7. 확산 원자료

- «repo» — 이 레포와 이 컴퓨터의 설치본 — audit §5 의 확인 줄에 경로와 앵커가 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "여기서 해결 (Recommended)" — D5 가 맡기로 한 #265 의 10 · 11 · 16 · 20번과 #266 의 12번은 「맡은 곳이 없는」 항목이 아니다. 정비 로드맵 E7 이 이미 고치지 않고 「닫음」 으로 처분했는데, brief 는 이 사실도 두 처분을 맞추는 일도 적지 않았다.
- D1.2 · r1 · adopt · abf668a4#r1.2 · "여기가 먼저 (Recommended)" — Lookout 화면 묶음(#451 · #456)의 시작 조건이 「설계 먼저」 뿐인데, 대시보드 로드맵 E5 가 같은 파일을 경로 예약으로 잡고 있다. 어느 쪽이 먼저인지 정해져 있지 않다.
- D1.3 · r1 · adopt · abf668a4#r1.3 · "원문은 막고 되돌리기 (Recommended)" — D1(허가 절차를 통째로 걷고 바뀐 절은 보이기만 한다)과 D9(사용자 원문을 못 고치게 하는 보호는 남긴다)가 사용자 원문 절이 실제로 고쳐진 경우에 부딪힌다. 그 변경을 잡아 멈추는 길이 D1 이 걷는 길과 같다.
- D1.4 · r1 · adopt · abf668a4#r1.4 · "확인 둘은 여기서 (Recommended)" — #492 를 시작 조건 「없음」 으로 이 로드맵에 넣었는데, 정비 로드맵 E7 이 같은 이슈를 이미 범위로 갖고 있다. brief 의 나눠 맡는 이슈 목록에도 #492 가 없다.
- D1.5 · r1 · adopt · abf668a4#r1.5 · "알리고 예약하기 (Recommended)" — D9 의 순서(이 로드맵이 먼저, 다른 두 로드맵이 그 뒤)를 상대 로드맵 둘은 모른다. 두 문서에 이 순서가 없고, 한쪽은 우리가 엔진 파일을 예약하고 브랜치를 만들어야만 기다린다.
- D1.6 · r1 · adopt · b73addba#r1.2 · "한 번 정하면 안 묻기 (Recommended)" — 허가 절차를 걷으면 엔진이 스스로 올리는 질문이 함께 없어진다는 §4 의 줄이 코드와 다르다. 보호 절에 난 고치기를 질문으로 올리는 자리는 그대로 남고, 허가라는 면제가 사라져 더 자주 묻는다.
- D1.7 · r1 · adopt · f0f95e2d#r1.4 · "게시도 skill 로 (Recommended)" — #361 의 둘째 항목 「게시를 skill 로」 의 처분이 brief 에서 빠졌고, 원문이 두 가지로 읽힌다. 라운드 1 에서는 하지 않고 닫기로 했는데 라운드 2 의 직접 답은 하지 않음 처리를 뒤집었다.
- D2.8 · r2 · adopt · f0f95e2d#r2.3 · "남은 것도 해결 (Recommended)" — #542 의 작은 문제들을 고칠지가 brief 에 없고, 원문이 두 가지로 읽힌다. 라운드 1 에서는 고치지 않고 두 부분만 걷어낸 뒤 닫기로 했는데, 라운드 2 의 직접 답은 하지 않음 처리를 뒤집었다.
- D2.9 · r2 · adopt · a6484ced#r2.1 · "덧붙인 말을 뺀다 (Recommended)" — Non-goal 의 「지휘 도구를 시험하는 일」 이 이 로드맵이 맡기로 한 돌려 보기와 부딪힌다. #511 과 #265 의 11번은 지휘 도구를 실제로 돌려 재는 일이고, 표시된 근거 S7 에는 시험을 하지 않는다는 말이 없다.
- docreview 계수 — spec-distill-469f7b22/2026-12-29-open-issue-cleanup-brief-cont-f98ec855407c4069 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-469f7b22/2026-12-29-open-issue-cleanup-brief-cont-f98ec855407c4069 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-469f7b22/2026-12-29-open-issue-cleanup-brief-cont-f98ec855407c4069 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=2
