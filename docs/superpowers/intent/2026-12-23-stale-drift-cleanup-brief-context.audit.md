---
type: context-audit
payload: 2026-12-23-stale-drift-cleanup-brief-context.md
created_at: 2026-12-23
session_id: 9fe482cf-38c6-4afb-a000-25dcc59d7454
source: spec-distill context-build
---

# 낡고 갈라진 곳 정비 — Context Audit

> 순수 텔레메트리 — 다음 단계가 읽는 산출물은 payload 이고, 여기에는 컨텍스트 쌓기가 어떻게 진행됐는지의 기록만 남는다.

## 1. Coverage Ledger

- floor:root_problem — closed — 원문 「갈라지거나 stale한 부분 정리」 · 실제 버그도 함께 (@S1 · @S3)
- floor:landscape — closed — 기성 도구의 근거를 보고 쓰지 않기로 함 (@S8)
- floor:skepticism — closed — 다시 따져 볼 방향 없음(의심 trigger 0건) (@S13)
- floor:blind_spot — closed — 숨은 가정과 실패 양식을 받아 안전 규칙 넷을 넣기로 함 (@S7)
- floor:open_questions — closed — OQ1 – OQ13 모두 답함 (@S15 · @S16 · @S17 · @S18) (재개방 1회 — 새 결정 OQ10–OQ13 이 열렸다)
- derived:known_deferrals — closed — 이미 적힌 미완 이월을 어디서 받을지; (@S12 · @S15 · @S16 · @S17 · @S18) (재개방 1회 — 받는 곳이 적힌 미룸도 그 에픽의 범위 글과 어긋난다)
- derived:irreversible_cleanup — closed — 되돌릴 수 없는 정리의 안전 조건; 묻지 않고 지울 범위와 목록 승인 (@S5 · @S9)
- derived:repair_blast_radius — closed — 수리의 파급과 묶는 단위; (@S6 · @S10)
- derived:consumer_facing_text — closed — 소비자에게 나가는 글과 이 레포 사본; 동작에 맞춰 문서를 고치고 원칙 번호를 걷음 (@S2 · @S4)
- derived:checker_scope_drift — closed — 검사 장치 자신의 범위가 낡음; (@S11)
- derived:evidence_validity — closed — 발견의 재확인 · 증거 보존 · 유효 기간; 고치기 직전에 다시 확인하고 처분을 남김 (@S7)
- derived:internal_research — closed — 레포 주장의 처분; 레포 주장을 영역별 에픽이 받아 처리 (@S3 · @S10 · @S11 · @S12)

## 2. Budget

- 질문 라운드: 7 · agent dispatch: 60 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 55/60 (장치별: 커버리지 1 · 맹점 1 · 반론 0 · 레포 조사 52 · 만든 조사 1 · 본체 직접 8)
- 포화 판정 1: 아직 — 빈 곳 2개
- 포화 판정 2: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 반복 빈 곳 재조사(@S14)
- 포화 판정 3: 아직 — 빈 곳 5개
- 포화 판정 4: 아직 — 빈 곳 4개
- 포화 판정 5: 아직 — 빈 곳 2개
- 포화 판정 5: 사용자 판단 포화(@S19) — 반복 빈 곳

## 3. Steelman 원문

(steelman 0건 — 의심 trigger 가 없었다. payload §5 의 검토 항목이 그 기록이다.)

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-23) — web: enabled
- roadmap_write.py check(위험 번호) — OK (2026-12-23)

## 5. 프로세스 로그

- round 1: path b — 맞는 쪽 · 버그 · 원칙 번호 · 워크트리를 정했다
- round 2: path b — 기다릴 범위 · 안전 규칙 · 기성 도구 · 메모리와 이슈를 정했다
- round 3: path b — 나누기 · 테스트 · 미룬 일을 정하고 방향을 다시 볼지 물었다
- round 4: path b — 두 번째 포화 판정 뒤 한 번 더 조사하기로 했다
- round 5: path b — R5 로 미룬 수리 · 리더 재기 · 옛 seed · 끄기 변수 질문을 정했다
- round 6: path b — 다섯 번째 포화 판정 뒤 충분한 것으로 보고 끝냈다
- round 7: path b — 로드맵으로 나누기로 했다
- round 8 · 9: path b — 먼저 할 정리 · 동시 진행 · project-init 제거와 리뷰 1라운드의 결정을 받았다
- round 10 · 11: path b — 리뷰 2 · 3라운드의 결정을 받았다
- 규약에서 벗어난 점: 조사 주장 계약과 공통 지시를 agent 에게 레포 안 파일 경로로 넘겼다. 포화 판정자에게 조사 원문을 경로로 넘겼다(약 1.3MB 라 글로 싣지 못했다).
- 싣지 않은 것: Claude 메모리를 조사한 보고 두 개의 원문은 공개 레포라 상태 파일에 싣지 않았다. 이 컴퓨터의 조사 폴더에만 있다.
- 돌리지 않은 것: 전체 테스트. 변이와 재현은 레포 사본에서 해당 테스트만 돌렸다.
- 확인 RC1 — 확인 — README.md#플러그인 표 — spec-distill 이 없고, 없는 `/external_plugins` 와 옛 설치 주소를 적는다 [RC1 → OQ2]
- 확인 RC2 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#316행 범위 알림 — 기본(session) 범위가 branch 보다 좁다고 거꾸로 알린다(README 351행도) [RC2 → OQ4]
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#delete 거절 글(1023–1024) — 없는 명령 send · ack 를 댄다 [RC3 → OQ4]
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_state.py#confirm_line — 운영 코드 · 명령에서 부르는 곳이 없다 [RC4 → OQ4]
- 확인 RC5 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#dirty_lines — git 이 무시하는 파일을 보이지 않는다 [RC5 → OQ3, OQ4]
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_drop — 칸 값만 보아 다른 에픽의 같은 행도 지운다 [RC6 → OQ4]
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/review_intents.py#_section — 「머지됨」만 끝으로 보아 「끝남」 에픽을 「열림」으로 적는다 [RC7 → OQ4]
- 확인 RC8 — 확인 — plugins/spec-distill/scripts/merge_check.py#_compare_command — 합친 사본과 기준 사본이 둘 다 이름 없이 실패한 갈래에서만 재지 않은 것을 「고쳐짐 0개」 로 낸다(기준 사본이 통과한 갈래의 0 은 잰 값이다 — 조사 40 으로 고쳐 적음) [RC8 → OQ4]
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/merge_check.py#drop_copy — rmtree 실패를 확인하지 않고 「폴더만 지웠다」 고 말한다 [RC9 → OQ4]
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#Git.is_ancestor — git 오류를 「조상 아님」으로 읽는다 [RC10 → OQ4]
- 확인 RC11 — 확인 — shared/docreview/scripts/docreview_state.py#_section_span — 코드 펜스 안의 # 주석을 절의 끝으로 본다(재현함) [RC11 → OQ4]
- 확인 RC12 — 확인 — tools/suite/run-all.sh#282행 — 찾은 테스트가 0개여도 rc 0 이다(코드로 확인, 돌려 보지 않음). 목록을 받아 도는 부분 실행은 0개가 정상일 수 있어 전체 실행만 해당한다 [RC12 → OQ4]
- 확인 RC13 — 확인 — plugins/project-init/hooks/post-tool-use.py#543행 — Bad 에 feature/Bad 를 권해 권한 이름도 규칙에 어긋난다 [RC13 → OQ4]
- 확인 RC14 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#사용자-승인 박제(@사용자 종료 요청) — 이 글자대로 적으면 check_brief.py 가 실패로 낸다 [RC14 → OQ4]
- 확인 RC15 — 확인 — plugins/spec-distill/references/conducting-team.md#32행 — 「다음 걸음이 검수」 조건이 walk_table.py 와 어긋나고 통합 리뷰어를 부르는 쪽이 둘이다 [RC15 → OQ2]
- 확인 RC16 — 확인 — plugins/spec-distill/references/redecompose.md#43 · 102행 — 「열한 칸」 이라 하나 코드의 표는 선택 칸과 team 칸이 더 있다 [RC16 → OQ2]
- 확인 RC17 — 확인 — plugins/spec-distill/references/existing-first.md#85 · 86행 — 「바로 설치해 쓴다」 가 context-build SKILL 328행의 「사용자 검토 뒤에만」 과 어긋난다 [RC17 → OQ2]
- 확인 RC18 — 확인 — docs/git-workflow/commit-conventions.md#17행 — 영어 명령형을 요구해 CLAUDE.md 의 한국어 규칙과 부딪힌다 [RC18 → OQ2]
- 확인 RC19 — 확인 — docs/plugin-authoring.md#11행 Principles Instantiated — 정의 없는 원칙 번호 절을 필수로 요구한다 [RC19 → OQ5]
- 확인 RC20 — 확인 — plugins/spec-distill/tests/test_roadmap_status.sh#mut3 사본 — holder_history 가 없어 import 에서 죽고 부재 단언이 늘 통과한다(다시 돌려 확인) [RC20 → OQ8]
- 확인 RC21 — 확인 — plugins/quality-gates/tests/test_qg_false_clean_floor.sh#floor_verdict — 실제 판정이 아니라 테스트 안의 함수를 잰다 [RC21 → OQ8]
- 확인 RC22 — 확인 — shared/tests/test_docreview_codex.sh#51–52행 — 가짜 codex 자리를 만드는 두 줄이 실패해도 멈추지 않는다 [RC22 → OQ8]
- 확인 RC23 — 확인 — docs/testing.md## guards: 선언 — 셸 테스트 315개 중 194개에 선언이 없다(세어 확인) [RC23 → OQ8]
- 확인 RC24 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### R5 — 다른 설계가 R5 로 넘긴 conductor-remote 수리가 R5 글에 0건이고 경로 예약에 없는 conductor_mail.py 가 있다 [RC24 → OQ7]
- 확인 RC25 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#305행 — E1 이 넘긴 다섯을 E5 설계 첫 걸음에서 정한다고 적는다 [RC25 → OQ7]
- 확인 RC26 — 확인 — .claude-plugin/marketplace.json#열린 PR 의 판 — #504 · #506 · #507 이 모두 spec-distill 13.6.0 이다(각 브랜치의 plugin.json 에서 읽음) [RC26 → OQ2]
- 확인 RC27 — 반증 — CLAUDE.md#없는 plain-language.md 를 가리킨다는 보고 — 본 checkout 에 그 파일이 있다 [RC27 → 없음]
- 확인 RC28 — 확인 — docs/testing.md#git worktree list 로 잰 값 — 본 checkout 을 뺀 깨끗 · 머지됨 · 잠금 없음 워크트리 127개, 그중 18개에 git 밖 기록, .env 꼴 파일 0개 [RC28 → OQ3]
- 확인 RC29 — 확인 — docs/plugin-authoring.md#상대 링크 — 산 md 의 상대 링크는 11파일 20줄이다(앞 조사의 8파일 11줄은 더 좁게 센 값) [RC29 → OQ1]
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#### E6 — plugins/ · shared/ · tools/ 와 규칙 문서를 통째로 예약했고 다른 에픽 여덟에 의존한다 [RC30 → OQ9]
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#경로 예약 — E2–E6 의 예약이 「없음」 이다 [RC31 → OQ2]
- 확인 RC32 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh#AC30 — P17 · P21 · P23 이 하나도 없으면 실패한다. 번호를 걷으면 테스트도 함께 바뀐다 [RC32 → OQ2]
- 확인 RC33 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#version — main 이 13.6.0 이 됐고 열린 #506 · #507 도 13.6.0 이다 [RC33 → OQ2]
- 확인 RC34 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#열린 PR — 주장의 path 를 열린 PR 다섯의 파일과 견주면 겹침 241 · 겹치지 않음 665(메모리 조사 둘 제외) [RC34 → OQ9]
- 확인 RC35 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#머지가 거절됐고 — PR 을 다시 읽지 못한 것(pr 이 빈 값)도 「거절됐고 달라졌다」 로 낸다 [RC35 → OQ4]
- 확인 RC36 — 확인 — plugins/quality-gates/scripts/verdict.py#new_failures — 차등 결과가 없을 때의 기본값이 0 이라 재지 않은 것과 잰 0 이 같다(코드로 읽음) [RC36 → OQ4]
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/conductor_state.py#ledger_rulings — splitlines 로 나눠 U+2028 같은 글자가 든 판정 줄이 잘린다(코드로 읽음) [RC37 → OQ4]
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting-manual.md#gh pr list --state all --head — 레포를 지정하지 않는다 [RC38 → OQ7]
- 확인 RC39 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#--leader — 따옴표 안내가 없어 `--leader Opus 5.6` 이 종료 코드 2 로 끝난다(돌려 봄). 열린 #508 의 바뀐 줄에도 그 안내가 없다 [RC39 → OQ7]
- 확인 RC40 — 반증 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#PR= — 그 자리는 플러그인 루트 변수로 PR 을 여러 번 쓰고, 조사 24 의 주장은 쓰는 곳이 없다는 것이었다 [RC40 → OQ8]
- 확인 RC41 — 확인 — shared/codex/runner_common.sh#grep -l runner_common.sh — 재귀 grep 은 심볼릭 링크를 건너뛴다(작은 폴더로 돌려 봄). 주장이 권한 -r 로도 고쳐지지 않는다 [RC41 → OQ4]
- 확인 RC42 — 미확인 — plugins/quality-gates/scripts/qg-worktree.sh#clear_stale_copy — 다른 저장소의 worktree 를 지울 수 있다는 것은 코드로만 읽었고 재현하지 않았다. 그 이름의 자리에 있어야 해 드물다 [RC42 → OQ4]
- 확인 RC43 — 확인 — docs/plugin-authoring.md#상대 링크 — 기록물과 CHANGELOG 를 뺀 md 의 상대 링크 27개(앞의 20줄보다 넓게, 심볼릭 링크 경로와 CLAUDE.md 까지 셈)를 하나씩 열었다. 끊긴 것 0개다. 이 레포에 없는 둘은 plugins/project-init/templates/project/agents-md-section.md 9행의 것으로, 다른 프로젝트에 복사해 쓰는 템플릿이다. 앵커 둘도 있다 [RC43 → OQ1]
- 확인 RC44 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#열린 PR — 열린 PR 다섯(#495 · #497 · #506 · #507 · #508)의 파일을 다시 받아 path 가 있는 주장 946개(중복 포함, 메모리 조사 둘과 표본 재확인 둘 제외)와 견줬다. 보고에 줄여 쓴 경로(SD/ · QG/ · PI/)도 풀어서 셌다. 고칠 파일이 직접 겹침 251, 이름으로 찾은 짝 테스트까지 넣으면 286, 겹치지 않음 660 [RC44 → OQ9]
- 확인 RC45 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#지휘 영역 — 영역별 겹침(짝 테스트 포함): 지휘 170 가운데 117(피해 높음 · 중간은 57 가운데 43), 앞단 · 리뷰 232 가운데 45, 품질 게이트 210 가운데 62, shared · tools 197 가운데 23, 첫 문서 · 레포 규칙 64 가운데 12, 로드맵 · 기록물 50 가운데 27, project-init 23 가운데 0. 영역은 경로의 낱말로 나눈 어림이다. 통째로 막힌 영역은 없고 지휘가 가장 많이 막혔다 [RC45 → OQ2 · OQ9]
- 확인 RC46 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#version — 열린 PR 다섯이 모두 이 파일과 plugins/spec-distill/CHANGELOG.md 를 고치고, 셋(#495 · #507 · #508)은 quality-gates 의 같은 두 파일도 고친다. 이 둘까지 기다릴 파일로 치면 두 플러그인의 수리가 전부 막힌다. CLAUDE.md 의 판 올림 규칙은 PR 마다 판을 올리게 하므로 이 두 파일은 어느 PR 이나 함께 고친다 [RC46 → OQ9]
- 확인 RC47 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#브랜치 — PR 없이 진행 중인 브랜치 여덟(compaction-notice-hook · conductor-epic-briefing · conductor-resource-use · consumer-principles · epic-context-carryover · front-stage-text-strip · lookout-roadmap-views · principles-flow)이 main 과 다르게 고친 파일과 주장 946개를 견줬다. 겹침 100, 그중 열린 PR 과는 겹치지 않아 새로 막히는 것 10이다. 겹침은 consumer-principles 94 · lookout-roadmap-views 6 이고 나머지 여섯은 0이다. 아직 고치지 않은 예약은 세지 않았다 [RC47 → OQ9]
- 확인 RC48 — 확인 — shared/tests/test_version_bump_merge.sh#판 겹침 — 같은 판으로 합쳐진 변경을 잡는 테스트는 있지만 최신 main 을 합친 뒤 돌려야 잡힌다(이슈 #470 의 글). 머지 직전에 판을 다시 정하는 걸음은 산 문서에서 찾지 못했다. 이슈 #470 에는 판을 머지 직전에 고른다는 사용자 결정(2026-12-16)이 적혀 있고 아직 열려 있다 [RC48 → OQ9 · OQ2]
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#철학 번호 P · AP · Law 는 남긴다 — 주장과 일치. S4(번호를 걷는다)가 더 늦은 사용자 결정이라 이 설계와 AC30 을 뒤집는다 [→ OQ5]
- 확인 RC50 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#받는 쪽이 옛 seed 를 읽는 길은 이번에 걷지 않는다 — 주장과 일치. 옛 seed 를 걷는 일은 후속(#487)으로 미뤘다 [→ OQ6]
- 확인 RC51 — 확인 — docs/superpowers/specs/2026-11-22-qg-review-only-design.md#는 그대로 둔다. Task 13 Step 2 — 주장과 일치. e2e-scenarios.md 를 지우거나 줄이려면 이 Ruling 을 다시 정해야 한다 [→ OQ8]
- 확인 RC52 — 확인 — shared/codex/codex_findings_to_yaml.py#|401|403|forbidden|unauthor|credential|quota|billing|subscription|expired) — 주장과 일치. 인증 정규식이 quota 를 받아, 적힌 고치는 법대로면 한도 초과가 auth 로 바뀔 수 있다 [→ OQ4]
- 확인 RC53 — 확인 — shared/entry/entry_preflight.py#켜진 끄기 변수가 있는지 알 수 없다 — 주장과 일치. 진입 skill 의 질문은 같은 때에도 「끄던 변수가 켜져 있지만」 이라고 단정한다. 하지 않음(E6 · #472)으로 닫은 항목이다 [→ OQ7]
- 확인 RC54 — 확인 — plugins/spec-distill/scripts/merge_check.py#("unittest", re.compile(r"^(?:FAIL|ERROR): (.+)$", re.M)) — 주장과 일치. ERROR: 진단 줄이 실패 이름으로 세지고 test_merge_check.sh 의 기대값이 그것을 굳혀 두었다 [→ OQ4]
- 확인 RC55 — 확인 — plugins/spec-distill/skills/context-build/references/saturation.md#컨텍스트 쌓기 중에는 audit 파일이 없다 — 주장과 일치. SKILL 은 mapper 를 못 띄운 사유를 그때 audit §2 에 적으라고 한다 [→ OQ4]
- 확인 RC56 — 확인 — docs/superpowers/specs/2026-10-17-epic-conductor-design.md#이미 머지됐으면 다음 로드맵 수정 PR 본문의 `## 지휘 기록` 절에 적는다 — 주장과 일치. 27-RC17 은 문서와 설계가 같고 동작만 다르다 — 모아서 묻는다 [→ OQ6]
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py#결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다 — 주장과 일치. 폴더가 링크를 거쳐 거절돼도 결과물 탓으로 읽힌다. 하지 않음으로 닫은 항목이다 [→ OQ7]
- 확인 RC58 — 확인 — plugins/spec-distill/scripts/workflow_superpowers.py#for raw in ledger_text.splitlines(): — 주장과 일치. RC37 과 같은 줄 나눔이 한 자리 더 있다 [→ OQ4]
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/raw_source.py#링크이거나 작업 트리 밖인 seed · 기록 파일을 옆 생성기는 따라 읽고 — 주장과 일치. roadmap_write.rel 은 트리 밖이면 Usage 로 멈춘다 [→ OQ7]
- 확인 RC60 — 확인 — docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md#은 레포 규칙 이름이라 그대로 둔다 — 주장과 일치. Principles Instantiated 절의 제목은 남기고 번호만 걷으면 부딪히지 않는다 [→ OQ5]
- 확인 RC61 — 확인 — docs/superpowers/specs/2026-12-12-issue-337-script-repairs-design.md#드문 경우에 대한 대비 — 아홉 — 하지 않음으로 닫힌 것은 대부분 사용자가 2026-12-05 · 12-09 · 12-12 에 정했다(PR #448 · #472 의 처분 표). 끄기 변수 질문 글도 같은 설계가 닫았다 [→ OQ13]
- 확인 RC62 — 확인 — shared/entry/entry_preflight.py#def unreadable_line — 표를 읽지 못한 때에도 진입 skill 여덟의 질문은 「끄던 변수가 켜져 있지만」 으로 시작한다 — CLAUDE.md 첫 원칙과 부딪힌다 [→ OQ13]
- 확인 RC63 — 확인 — plugins/quality-gates/tests/test_skill_codex_skip_prose.sh#silent_reasons=(kill_switch inside_codex_sandbox) — 복제한 사본에서 돌림: 그대로 rc 0 · 앞에 n 이 없는 안내 문장 rc 1 · n 이 있는 안내 문장 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC64 — 확인 — plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh#PASS AC44: Bash allowlist narrow — 사본에서 allowed-tools 에 Bash 를 더해도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC65 — 확인 — plugins/spec-distill/tests/test_request_framing_entry.sh#명령 파일이 없다 (skill 이 진입점) — 사본에서 commands/intent-sync.md 를 만들어도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC66 — 확인 — plugins/quality-gates/tests/test_no_secret_prompts.py#LEAK_PATTERN — 사본에서 영어 문장은 rc 1, 한국어 문장과 agent 파일의 영어 문장은 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC67 — 확인 — plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py#CORPUS_DIRS — 사본에서 은퇴 이름을 SKILL 에 심으면 rc 1, references 에 심으면 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC68 — 확인 — tools/suite/run-all.sh#[ -s "$LIST" ] && exit 1 || exit 0 — 테스트가 하나도 없는 임시 레포에서 전체 실행이 rc 0 으로 끝난다 [→ OQ4]
- 확인 RC69 — 확인 — plugins/spec-distill/scripts/conductor_state.py#def ledger_rulings — U+2028 이 든 Ruling 줄을 넣어 돌리니 그 뒤 글이 사라졌다. workflow_superpowers.ledger_lines 도 같다 [→ OQ4]
- 확인 RC70 — 확인 — plugins/spec-distill/scripts/raw_source.py#except ValueError as exc: — Python 3.9.6 에서 is_file 이 긴 이름(errno 63) · 막힌 폴더(errno 13)에 OSError 를 낸다. 사용자가 하지 않기로 한 드문 경우다 [→ OQ7]
- 확인 RC71 — 확인 — shared/codex/codex_findings_to_yaml.py#STDERR_KINDS — quota exceeded 를 넣어 돌리니 지금은 quota 로 맞게 나뉜다. 고칠 때 이 동작을 지킨다 [→ OQ4]
- 확인 RC72 — 확인 — plugins/spec-distill/references/conducting-step-6.md#넘김 — 열린 PR 여섯(#495 · #497 · #506 · #507 · #508 · #509)의 diff 가 그 줄을 바꾸는 주장은 963건 중 25건이다. 27-RC17 은 #507 의 handoff-confirm 이 받는 설계문서에 적게 해 풀릴 것으로 본다 [→ OQ9]
- 확인 RC73 — 확인 — docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md#끈 스위치를 무시할 위험이 자동 리뷰 한 번을 잃는 비용보다 크다 — 진입 검사 실패를 끔으로 친 것은 모델이 정하고 알린 항목이고, 이유이던 스위치는 은퇴했다 — 에픽 설계에서 정한다 [→ OQ6]
- 확인 RC74 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#미룸 표의 받는 곳은 지휘자 제안대로 둔다 — R5 로 보낸 행 열하나는 사용자가 2026-11-21 「그래」 로 받아들였다 [→ OQ10]
- 확인 RC75 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#안 한다: 새 기능 — 그 R5 의 범위 글은 새 기능을 하지 않는다고 적어 위와 어긋난다 [→ OQ10]
- 확인 RC76 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-12-01-E2-premerge-pr367.md#- 답: 의도다 — 재기 전에 머지해도 된다는 답이고, 재지 않기로 한 것은 아니다 [→ OQ11]
- 확인 RC77 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#사용자가 C 를 골랐다(2026-12-08) — 옛 seed 를 걷는 일은 후속 이슈(#487)로 미룬 사용자 선택이다 [→ OQ12]
- 확인 RC78 — 확인 — docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md#C3 — 사용자 결정 (2026-08-02 — 보안 리뷰어에 웹 도구를 주지 않는 것은 사용자 결정이고 제한을 푸는 일은 #430 에 따로 있다 — 이 로드맵에서 열지 않는다 [→ OQ7]
- 확인 RC79 — 확인 — docs/superpowers/specs/2026-11-26-test-prune-design.md#그대로 받는다 (권장) — qg-review 의 긴 단언을 남긴 것은 사용자 답이라 그대로 둔다 [→ OQ8]
- 확인 RC80 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#Law 2 분리 reviewer 는 오직 design doc — brief 도 분리 리뷰를 받으므로 틀린 문장이다 [→ OQ5]
- 확인 RC81 — 확인 — plugins/spec-distill/scripts/interview_state.py#INTENT_SEED) — 복제한 사본에서 이 갈래만 떼고 실제 seed 로 entry 를 돌리니 NEW-SEED 대신 NEW 가 나왔다 — 거절 줄이 함께 필요하다 [→ OQ12]
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/record_source.py#import seed_review_log as srl — 새 기록 길이 raw_source 와 seed_review_log 를 import 한다 — 두 파일은 통째로 지울 수 없다 [→ OQ12]
- 확인 RC83 — 확인 — plugins/spec-distill/tests/test_resume_candidate_names.sh#interview-seed — 후보 이름의 셸 명령이 돌지 않는지 보는 테스트가 seed 로 시작한다 — 기록 진입으로 옮긴 뒤 지운다 [→ OQ8]
- 확인 RC84 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#def classify — 부르는 비테스트 자리는 seed-input.md 하나다 [→ OQ12]
- 확인 RC85 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#### E9 — 앞단 skill 의 화면 글 지시 걷기 — context-build · scripts · tests 를 경로 예약해 seed 걷기와 겹친다 [→ OQ9]
- 확인 RC86 — 확인 — shared/settings/roadmap_model.py#def receiver_ok — 받는 곳은 같은 로드맵의 에픽 번호나 #숫자만 받는다 — 이 정비 로드맵 이름으로 바꿔 적으면 받는 곳 없음이 된다 [→ OQ10]
- 확인 RC87 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#def _state_tails — 브랜치 목록을 못 읽어도 빈 목록이라 꼴 틀린 브랜치 0 으로 나온다 [→ OQ10]
- 확인 RC88 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#ABSOLUTE_RE — 사본에서 돌림: 공백 · 여는 괄호 뒤 절대경로는 잡고 - ; > | · 뒤는 놓친다 [→ OQ10]
- 확인 RC89 — 확인 — plugins/spec-distill/scripts/conductor_status.py#row["에픽"] == epic and row["종류"] == kind — 로드맵 밖 과제는 에픽 칸이 모두 같아 같은 종류의 질문 줄이 하나로 합쳐진다 [→ OQ10]
- 확인 RC90 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#장악을 걸어 보기로 확인하기(AC36) — 리더 재 보기 행의 받는 곳은 R5 가 아니라 E2 다 — 고쳐야 R5 가 찾는다 [→ OQ11]
- 확인 RC91 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#R5 — 로드맵 폴더 전체에 layout: 줄이 0건이라 새 형식 로드맵이 없다 — 새 형식에서만 나는 수리 아홉은 지금 겪는 곳이 없다 [→ OQ10]
- 확인 RC92 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#- 의존: R1, R2, R3, E1, E2, E3, E4, E5, E6 — R5 는 새 형식을 켜는 E5 뒤에 온다. 새 형식에서만 나는 수리 아홉을 R5 에 두면 켠 뒤 R5 까지 실제로 겪는다 — @S15 의 글자대로 이 로드맵이 받고 E5 가 머지되기 전에 끝낸다. 사용자는 2026-11-25 에도 켜기 전에 고치자고 했다 [→ OQ10]
- 확인 RC93 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E4 — 새 형식 켜기 전 수리 — E4 의 범위는 미룸 표의 받는 곳이 E4 인 행이고 그 경로 예약에 leader_seat.py · conductor_branch.py 가 없어 아홉은 E4 의 몫이 아니다 [→ OQ10]
- 확인 RC94 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#재측정 비교 — 리더 재 보기를 R5 로 옮기면 E1–E6 이 끝난 뒤에 재게 된다. 그때의 리더가 마지막 꼴이라 견줄 값(33만 토큰 · 174KB)과의 비교는 여전히 뜻이 있다 [→ OQ11]
- 확인 RC95 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#옛 이름 읽기 — #487 의 걷을 것 가운데 옛 이름 읽기와 기록 템플릿은 끝난 옛 brief 를 읽는 데 쓰여 남긴다. 나머지를 걷고 이유를 적어 #487 을 닫는 안을 이슈 목록에 올린다 [→ OQ12]
- 확인 RC96 — 확인 — docs/superpowers/specs/2026-12-23-front-stage-text-strip-design.md(feature/front-stage-text-strip 4cfe8c84f)#읽는 길은 이슈 #487 이 받는다 — E9 브랜치에는 오늘 승인된 설계만 있고 PR 이 없다. 그 설계는 옛 seed 읽는 길을 건드리지 않지만 같은 글(state-file · seed-input · worktree-entry)을 고친다 — 시작할 때 E9 의 PR 이 열려 있으면 기다린다 [→ OQ9]
- 확인 RC97 — 확인 — plugins/spec-distill/tests/test_raw_source_text.py#test_review_block_refuses_planted_decision_heading — 남는 읽는 쪽에 심은 리뷰 결정 제목 · 순서 어긋남 · 들여 쓴 제목의 거절을 이미 잰다 — test_seed_trust_boundary.sh 의 그 몫은 겹친다 [→ OQ8]
- 확인 RC98 — 확인 — plugins/spec-distill/tests/test_raw_source.py#def test_audit_unreadable — 사본에서 「읽지 못함」 을 「없음」 으로 바꾸니 SeedMode 만 실패하고 InterviewMode 는 통과했다 — 이 사례와 빈 type · 다른 이름 꼴 사례를 상태 파일 길로 옮긴 뒤 SeedMode 를 지운다 [→ OQ8]
- 확인 RC99 — 확인 — plugins/spec-distill/tests/test_seed_review_log.sh## guards: plugins/spec-distill/scripts/seed_review_log.py — 남는 파일 seed_review_log.py 를 이름으로 지키는 테스트는 셋이고 둘은 지울 후보라, 이 파일의 선언을 남겨야 한다 [→ OQ8]
- 확인 RC100 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — E5 는 브랜치도 PR 도 없고 의존하는 E4 는 여섯 브랜치 가운데 넷만 머지됐다(#497 열림 · team-layout-wording 시작 전). 새 형식 전용 수리 아홉을 먼저 끝낼 시간이 있다. E5 의 순서 이유에 이 정비를 기다린다고 더한다 [→ OQ10]
- 확인 RC101 — 확인 — .claude/spec-distill/.docreview#probe-topic-intent — 원장 폴더 778개 가운데 읽지 못한 것 725개. 이름이 plugins/spec-distill/tests/test_state_dir_writes.sh 등의 시험용 이름과 같다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 8건 · 열린 채 남은 항목 0건 (라운드 3 의 9건은 반영했고, 추가 라운드가 없어 엔진 원장에는 「반영 확인 전」 으로 남는다)
- codex: 있음(라운드 2 · 3) · 라운드 1 은 없음 — 사용 한도(exit_nonzero) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: 라운드 1 codex: 사용 한도로 돌지 못했다
- 라운드 3 의 지적 아홉은 반영했고, 반영한 글은 다시 리뷰받지 않았다(추가 라운드를 열지 않음 @S33). 구조 검사만 거쳤다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (맞는 쪽):
  > "동작에 맞춰 문서를 고친다"
- **S3** ☑ 선택 (동작 결함):
  > "함께 고친다 — 조사에서 나온 실제 버그도 이 정비 로드맵에서"
- **S4** ☑ 선택 (원칙 번호):
  > "번호를 걷는다"
- **S5** ☑ 선택 (워크트리와 브랜치):
  > "안전한 것만 묻지 않고 — 워크트리와 머지된 로컬 브랜치"
- **S6** ☑ 선택 (기다림):
  > "열린 PR 의 파일만 기다린다"
- **S7** ☑ 선택 (안전 규칙):
  > "넷 다 넣는다 — 고치기 전 재확인 · 설계 먼저 보기 · 지우기 전 로드맵과 브랜치까지 찾기 · 끝의 기준"
- **S8** ☑ 선택 (기성 도구):
  > "쓰지 않는다 — 링크 검사기나 안 쓰는 코드 검사기 같은 기성 도구"
- **S9** ☑ 선택 (메모리와 이슈):
  > "목록을 보고 한 번에 승인 — Claude 메모리와 GitHub 이슈"
- **S10** ☑ 선택 (나누기):
  > "영역별로"
- **S11** ☑ 선택 (테스트):
  > "고치고, 겹치는 것은 지운다 — 쓸모가 약한 테스트"
- **S12** ☑ 선택 (미룬 일):
  > "이 로드맵이 받아 정한다 — 받는 곳이 없는 미룬 일"
- **S13** ☑ 선택 (방향):
  > "없다, 이대로 간다 — 다시 따져 볼 방향이나 더 정할 것"
- **S14** ☑ 선택 (조사 마무리):
  > "한 번 더 조사 — 닫힌 로드맵이 받기로 한 일 · 고치는 법과 설계 · 테스트의 충돌"
- **S15** ☑ 선택 (R5 수리):
  > "이 정비 로드맵이 받는다 — R5 로 미룬 작은 수리. 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것만 R5 에 남긴다"
- **S16** ☑ 선택 (리더 재기):
  > "R5 의 재측정 때 함께 — 비우고 이은 리더가 지휘를 잇는지 재기"
- **S17** ☑ 선택 (옛 seed):
  > "지금 끊는다 — 옛 seed 로 컨텍스트 쌓기를 시작하는 길"
- **S18** ☑ 선택 (끄기 질문):
  > "다시 열어 고친다 — 끄기 변수 표를 읽지 못했을 때의 질문 문장"
- **S19** ☑ 선택 (조사 마무리):
  > "포화로 보고 종료 — 새 형식에서만 생기는 수리 9건은 에픽이 고치기 직전에 재현한다"
- **S20** ☑ 선택 (분해 판단):
  > "나눈다 — 확정 뒤 로드맵 잡기로"
- **S21** ☑ 선택 (정리 시점):
  > "지금 먼저 정리한다 — 안전한 워크트리와 머지된 로컬 브랜치. 로드맵을 기다리지 않는다"
- **S22** ☑ 선택 (동시 진행):
  > "겹치지 않으면 모두 동시에 — 로드맵이 승인된 뒤의 에픽"
- **S23** 🗣 직접 말함 (project-init):
  > "project init을 제거하는건 어때"
- **S24** ☑ 선택 (project-init):
  > "통째로 제거한다 — project-init 플러그인"
- **S25** ☑ 선택 (skill 나누기):
  > "고친다 — 정비를 먼저 — skill 크기 줄이기 로드맵이 파일을 나누기 전에 겹치는 skill 의 정비를 끝낸다"
- **S26** ☑ 선택 (닫힌 항목):
  > "고친다 — 틀린 정보는 묻는다 — 「하지 않음」 으로 닫힌 항목 가운데 모델이나 사용자에게 틀린 정보를 주는 것은 목록으로 묻는다"
- **S27** ☑ 선택 (설계와 버그):
  > "고친다 — 설계대로면 바로 수리 — 설계와 문서가 같은 말을 하고 코드만 다르면 버그로 보고 묻지 않고 고친다. 설계를 바꿔야 풀리는 것만 모아서 묻는다"
- **S28** ☑ 선택 (설치자 정리):
  > "고친다 — 제거 기록 남기기 — 마켓플레이스의 renames 에 project-init 을 null 로 남긴다"
- **S29** ☑ 선택 (다른 로드맵):
  > "고친다 — 두 로드맵에서 뺀다 — 화면 글 걷기 E11 과 skill 크기 줄이기 E2 에서 project-init 에만 해당하는 일을 걷는다"
- **S30** ☑ 선택 (끝의 기준):
  > "고친다 — 둘 다 그대로 정한다 — 이번에 찾은 것마다 고침 · 지움 · 이유를 적고 닫음 가운데 하나로 처리하면 정비가 끝난다. 미룬 일은 새 기능이나 큰 것만 모아 묻는다"
- **S31** ☑ 선택 (안내 문서):
  > "고친다 — 제거가 우선 — 워크트리 · 임시 폴더 정리 설계에서 project-init 안내 셋 · 판 올림 · 그 테스트를 걷고, 압축 알림 훅 설계의 project-init 설명서 수정도 걷는다. 이 레포의 안내와 quality-gates 설명서를 고치는 일은 남긴다"
- **S32** ☑ 선택 (README 겹침):
  > "고친다 — README 도 겹침 — 같은 README 를 고치는 일은 한 에픽에 묶거나 순서를 정하고, 나머지 에픽은 승인 뒤 동시에 진행한다"
- **S33** ☑ 선택 (추가 리뷰):
  > "열지 않음 — 결과물 리뷰의 추가 라운드"

## 7. 확산 원자료

- «survey» — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md — 전수 조사 원문(조사 1–63 블록). 레포 주장의 출처
- «lychee» — https://github.com/lycheeverse/lychee — 링크 검사 범위 · 판 · 라이선스
- «remark-links» — https://github.com/remarkjs/remark-validate-links — 로컬 링크 검사 범위 · 판
- «vulture» — https://github.com/jendrikseipp/vulture — 확신도 · 거짓 양성 · 판

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 27d0b627#r1.1 · "고친다 — 정비를 먼저" — 같은 날 확정된 skill 크기 줄이기 로드맵이 이 정비가 고칠 skill 파일들을 여러 파일로 나눌 예정인데, 두 로드맵의 순서가 문서에 없다.
- D1.2 · r1 · adopt · 5d052b11#r1.1 · "고친다 — 틀린 정보는 묻는다" — 「하지 않음」 으로 닫힌 항목은 하나만 빼고 모두 다시 열지 않는다는 제외 규칙이 사용자 선택으로 적혀 있지만, 사용자가 고른 것은 그 하나를 다시 여는 것뿐이다.
- D1.3 · r1 · adopt · abf668a4#r1.1 · "고친다 — 설계대로면 바로 수리" — 승인된 설계와 다르게 움직이는 코드에 두 규칙이 함께 걸린다. 하나는 고치지 말고 모아서 물으라 하고, 다른 하나는 실제 버그이니 함께 고치라 한다. 어느 쪽이 먼저인지 문서에 없다.
- D2.4 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 제거 기록 남기기" — project-init 제거 범위가 저장소 안에서 끝나 기존 설치자의 설정에 남는 이름을 어떻게 처리할지 정해지지 않았다.
- D2.5 · r2 · adopt · 27d0b627#r2.2 · "고친다 — 두 로드맵에서 뺀다" — project-init을 제거해도 다른 로드맵에는 그 플러그인을 다시 측정하고 고치는 일이 남는다. 제거와 함께 그쪽 작업 범위도 줄일지 정해야 한다.
- D2.6 · r2 · adopt · 671c9601#r2.1 · "고친다 — 둘 다 그대로 정한다" — 목표 절에서도 정비가 끝나는 기준과 미룬 일 가운데 다시 물을 범위가 사용자가 고른 것으로 적혀 있는데, 남아 있는 사용자 답에는 그 구체적인 내용이 없다.
- D3.7 · r3 · adopt · 27d0b627#r3.1 · "고친다 — 제거가 우선" — project-init 을 통째로 제거한다는 결정이, 같은 날 사용자가 다른 일에서 확정한 「project-init 의 안내 문서 셋을 고친다」 와 부딪힌다. 걷기로 한 두 로드맵 밖의 일이라 이 문서에는 나오지 않는다.
- D3.8 · r3 · adopt · abf668a4#r3.1 · "고친다 — README 도 겹침" — 저장소의 병렬 판정은 같은 README를 고치는 에픽도 겹치지 않는 것으로 처리한다. 이번 정비에서는 README도 겹침에 포함할지 정해야 한다.
- docreview 계수 — spec-distill-59ec298a/2026-12-23-stale-drift-cleanup-brief-con-e86eb98e1bab8b9d r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-stale-drift-cleanup-brief-con-e86eb98e1bab8b9d r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-23-stale-drift-cleanup-brief-con-e86eb98e1bab8b9d r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
