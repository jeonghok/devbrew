---
type: roadmap
source_brief: docs/superpowers/interview/2026-11-14-conductor-context-economy-brief-interview.md
test_command: bash tools/suite/run-all.sh
test_failure_pattern: "^FAILED (.+)$"
---

# 지휘 맥락 경제 — my-team 구조로 지휘 재설계 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### P1 — 토큰 기준선
- 의도: 재설계 전 지휘 세션 · 하위 agent 토큰을 갈라 재어 비교 기준을 남긴다
- 범위: 한다: 백업한 세션 기록으로 캐시 읽기 · 쓰기 · 새 입력 · 출력을 갈라 측정(message.id 중복 제거) / 안 한다: 측정 도구 제품화
- 의존: 없음
- 브랜치: feature/token-baseline
- 묶음: P1.md
- 경로 예약: docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md
- 크기: 작음
- 병렬: R1 과 병렬
- 순서 이유: 재설계 전에 재야 비교가 된다
- 근거: S31 · 조사 14
- 흐름: 조사 — 백업 기록에서 로드맵 세션을 골라 지휘 · 하위로 갈라 집계
- 산출물: docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md

### R1 — 팀 파일 규약
- 의도: 과제 폴더 · INTENT.md · 역할 문서 · 규칙 목차 · 시작 묶음을 세워 읽기 설계의 바닥을 깐다
- 범위: 한다: 에픽 묶음 + 지휘 기록 → INTENT.md, results/, 역할 폴더(레포 공통) · 팀 전용 목록, 규칙 목차(새 이름) · HANDBOOK 운영과 경계 장치, 시작 묶음 고르기 스크립트, devbrew 파일 기준 단계 계산 / 안 한다: 지휘 절차서 개편
- 의존: 없음
- 브랜치: feature/team-file-contract, feature/team-file-read, feature/team-file-rules
- 묶음: R1.md
- 경로 예약: plugins/spec-distill/scripts/roadmap_write.py, plugins/spec-distill/scripts/roadmap_render.py, plugins/spec-distill/scripts/roadmap_model.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/check_bundle_coverage.py, plugins/spec-distill/scripts/spec_review_bundle.py, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/scripts/team_layout.py, plugins/spec-distill/scripts/team_files.py, plugins/spec-distill/scripts/team_check.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/team_rules.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/branch_tip.py, plugins/spec-distill/references/team-files.md, plugins/spec-distill/templates/team/, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/references/roadmap-ontology.md, REVIEW.md, docs/superpowers/roadmaps/HANDBOOK.md, docs/superpowers/roadmaps/leader/, docs/superpowers/roadmaps/designer/, docs/superpowers/roadmaps/writer/, docs/superpowers/roadmaps/worker/
- 크기: 큼
- 병렬: P1 과 병렬
- 순서 이유: 나머지가 이 파일 형식을 읽는다
- 근거: S8 · S21 · S41

### R2 — 지휘 걸음과 관문
- 의도: 지휘의 걸음을 단계표로 세우고 순서 · 승인을 스크립트가 지키게 하며 사용자 자리를 걸음에 못 박는다
- 범위: 한다: 단계표(형식 · 실행기 칸 · 사람 단계), 순서 강제 + 사람 승인 탈출구(승인된 설계 없이는 계획 · 구현이 시작되지 않는다 · 해시 승인), 같은 단계 연속 실패 멈춤, 사용자 자리(방향 · 설계 대화, 계획이 나왔을 때 · 구현 중 설계에 닿는 물음 · PR 전), 담당자 물음을 원문 그대로 옮기기, 담당자는 시작 묶음으로만 보낸다(보내는 글 틀을 시작 묶음으로), 사람 줄은 세션 기록에서 사람이 한 말 · 고른 답을 찾아 적는다(모델이 지어낸 줄은 통과하지 못한다), 동시 수 레포 설정, SDD 고침 루프 위임, superpowers 결합을 단계 맞춤으로, P8 · CLAUDE.md 개정 / 안 한다: 세션으로 보내기 · 거두기, 절차서 쪼개기 · 리더 다시 띄우기, 상태 브랜치
- 의존: R1
- 브랜치: feature/conductor-stage-table, feature/conductor-walk-table
- 묶음: R2.md
- 경로 예약: plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_status.py, docs/philosophy/devbrew-harness-philosophy.md, CLAUDE.md, plugins/spec-distill/references/docreview-profiles/design-doc.md, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/session_record.py, plugins/spec-distill/scripts/human_lines.py, plugins/spec-distill/scripts/walk_table.py, plugins/spec-distill/references/walk-table.md, plugins/spec-distill/scripts/team_files.py, plugins/spec-distill/scripts/roadmap_model.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/team_layout.py, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/dependencies.md, plugins/spec-distill/templates/team/, docs/superpowers/roadmaps/leader/, docs/superpowers/roadmaps/designer/, docs/superpowers/roadmaps/writer/, docs/superpowers/roadmaps/worker/, plugins/spec-distill/scripts/control_plane.py
- 크기: 큼
- 병렬: R3 와 병렬 가능
- 순서 이유: R1 형식 위에서 단계가 돈다
- 근거: S14 · S37

### E1 — 세션 담당자와 위아래 소통
- 의도: 계획부터의 담당자를 세션으로 띄우고 거두며 지휘자 – 담당자 – 하위 사이 소통 창구를 하나로 정한다
- 범위: 한다: 담당자를 세션으로 띄우기(herdr 권장 · 없으면 하위 agent), 결과 파일을 쓰고 닫기 · 띄운 세션 거두기 확인, 위아래 소통 계약(창구 하나 · 받았음과 답했음 · 글이 왔음을 아는 길 · 보낸 쪽 확인 — 양식으로 모델을 묶지 않는다), 도는 담당자에게 닿는 답 · 방향 고침, 사용자가 담당자에게 직접 한 말을 과제 파일로, 담당자끼리는 지휘자가 푼다, 마지막 보고를 결과 파일로, 모델 고르기 지침, 스크립트 · 다른 모델 한곳으로 / 안 한다: 다른 서버에서 띄우기, 로드맵 사이 소통, 단계와 교대 사이, 새 형식을 기본으로 켜기와 앞단 로드맵이 넘긴 셋(E4)
- 의존: R1, R2
- 브랜치: feature/session-workers
- 묶음: E1.md
- 경로 예약: plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/templates/team/, docs/superpowers/roadmaps/leader/, docs/superpowers/roadmaps/worker/, docs/superpowers/roadmaps/designer/, docs/superpowers/roadmaps/writer/, plugins/spec-distill/references/conducting.md, plugins/spec-distill/skills/epic-conductor/SKILL.md
- 크기: 큼
- 병렬: R3 와 병렬 가능
- 순서 이유: 관문이 선 뒤에 세션을 띄워야 설계 없이 개발하지 않는다
- 근거: S4 · 사용자 말 2026-11-17 · 2026-11-18 · 2026-11-22 「좋아 나누자」

### E2 — 리더 덜기와 다시 띄우기
- 의도: 지휘 절차서를 걸음별 지시서로 쪼개 그 걸음에서만 읽고 손 일을 담당 세션으로 넘기며 리더 세션을 끊고 다시 띄울 수 있게 한다
- 범위: 한다: 걸음별 지시서 · 손 절차 분리, 머지 전 확인(스위트 대조 · 통합 리뷰 · PR 본문)을 담당 세션으로, 리더가 끊는 자리와 적고 나가는 것, 「지휘자」를 「리더」로 맞추는 낱말 / 안 한다: 상태 브랜치
- 의존: R2, E1
- 브랜치: feature/conductor-step-guides, feature/leader-clear-resume, feature/merge-prep-worker, feature/leader-wording
- 묶음: E2.md
- 경로 예약: plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/scripts/conductor_ledger.py, docs/superpowers/roadmaps/leader/, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/skills/epic-conductor/references/, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/templates/team/role-leader.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-2.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-step-7.md, plugins/spec-distill/references/conducting-resume.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/scripts/conductor_toc.py, plugins/spec-distill/scripts/conductor_sync.py, plugins/spec-distill/scripts/conductor_state.py, docs/git-workflow/branch-strategy.md, docs/testing.md, plugins/project-init/README.md, plugins/quality-gates/README.md, plugins/quality-gates/scripts/qg-worktree.sh, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md, plugins/spec-distill/README.md, plugins/spec-distill/dependencies.md, plugins/spec-distill/switches.md, plugins/spec-distill/agents/relay-checker.md, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/pr_confirm.py, plugins/spec-distill/scripts/qg_review_state.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/skills/context-build/references/finishing.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/templates/roadmap-template.md, shared/docreview/references/reviewing-document.md, shared/settings/repo_defaults.py, shared/settings/roadmap_model.py, shared/settings/team_layout.py, shared/suite-lock/README.md, shared/suite-lock/suite_lock.py
- 크기: 중간
- 병렬: R3 와 병렬 가능
- 순서 이유: 걸음과 세션 담당자가 선 뒤에 리더의 일을 덜 수 있다
- 근거: S13 · S18 · 사용자 말 2026-11-18

### E3 — 편지 걷기와 다른 서버에서 띄우기
- 의도: 로드맵 사이 편지 장치를 걷어 리더끼리 살아 있는 세션으로 직접 소통하게 하고, 담당자 세션을 다른 서버에서 띄울 때의 자리를 정한다
- 범위: 한다: 상태 브랜치의 편지(받은 글 폴더와 보내기 · 읽기 · 받음 명령)를 알림 기간 없이 걷기 · 다른 로드맵의 리더 세션과 직접 글을 주고받을 수 있다는 것을 지휘 지시서에 적기 · 다른 서버에서의 자리(이 기계와 같은 경로 · 사람이 지정 · 못 찾으면 멈추고 알린다) · 다른 서버의 담당자에게 과제 글과 물음 파일이 닿는 길 · 의존 표에서 hc 판을 재는 행 / 안 한다: 로드맵 사이 글의 수단 · 꼴 · 받는 자리를 정하기(정하면 제약이 된다 — 사용자 2026-11-29) · 등록된 서버에서 재 보기(이 기계에 등록된 서버가 없다 — 서버가 붙은 환경에서 처음 쓸 때 잰다) · 서버 안 권한과 git 에 없는 파일의 규칙(정하지 않는다) · 상태 브랜치의 현황판 · 감시 · 표시
- 의존: E1
- 브랜치: feature/roadmap-mail-retire, feature/remote-session-spawn
- 묶음: E3.md
- 경로 예약: plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/dependencies.md, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/conductor_mail.py, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/conductor_sync.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/check_deps.py, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/README.md, docs/git-workflow/branch-strategy.md, shared/deps/check_deps.py, plugins/spec-distill/references/conducting-step-6.md
- 크기: 중간
- 순서 이유: 이 기계에서 세션 담당자가 돈 뒤에 넓힌다 — 지휘 지시서와 지휘 스크립트에 닿는 계획은 E2 계획 1 이 머지된 뒤에 시작한다
- 근거: 사용자 말 2026-11-17 · 2026-11-29 「길은 하나인게 좋아」 · 「바로 걷자」 · 「가로 가자」 · 「이거 자체가 제약이 되어버릴텐데」 · 「소통이 가능하다는거는 적었음 좋겠는데」

### E4 — 새 형식 켜기 전 수리
- 의도: 새 형식을 켜기 전에 앞 에픽들이 넘긴 수리를 끝낸다
- 범위: 한다: 앞 에픽 설계의 미룸 표에서 받는 곳이 E4 인 행 스물둘(R2 열셋 · E1 일곱 · R1 둘) — 원자료 출처 검사 · 사람 줄 판정(물러선 승인 · 다시 묻기) · 관문 읽기와 관문 이름을 한 곳으로 · 걸음 보기 · 결과 파일의 줄 종류 · 검수 결과 파일과 리뷰어 프로필의 과제 파일 모드 · 담당자가 받는 글 · 담당자의 파일 쓰기를 도구로 막을지 · team 넘김 줄과 spec-review 를 team 형식에 맞추기 · 켜기 전에 볼 작은 것들 · 역할을 leader · worker 둘로 줄이기(designer · writer 역할과 그 문서 · 이름 예약을 걷는다 — 리더와 담당자의 위계 · 단계별 기본 역할 · 결과 파일의 role 키는 그대로) · 결과 대조의 결정 기록 판정과 출처 내용 검사 다시 짓기(지나가는 구멍과 정당한데 거절되는 흐름을 함께 고친다) / 안 한다: 규칙 줄을 조건으로 골라 싣기와 묶음 예산(켜는 조건이 차지 않았다 — 설계 §5) · 새 형식을 기본으로 켜기 · 「로드맵 잡기」 글 · 나누지 않는 일을 리더로 넘기기(E5 — 그 행들 안의 「create 의 기본으로 켜기」 와 「도는 로드맵이 없을 때 단순 작업의 자리」 두 조각도 E5), E2 설계의 미룸 표가 넘긴 행 일곱(E5), 담당자를 세션으로 띄우기 · 위아래 소통(E1), 옛 형식 로드맵을 새 형식으로 옮기기(R5), 옮긴 질문의 선택지 이름을 줄이지 않는다는 문장(옮김 대조와 그 규칙을 PR #506 이 없앴다 — 사용자 2026-12-23 「모두 좋아」)
- 의존: E1
- 브랜치: feature/team-layout-repairs, feature/human-line-sessions, feature/team-roles-two, feature/result-and-walk-repairs, feature/job-guard-rework, feature/team-layout-wording
- 묶음: E4.md
- 경로 예약: plugins/spec-distill/references/team-files.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/scripts/walk_table.py, plugins/spec-distill/scripts/human_lines.py, plugins/spec-distill/scripts/team_rules.py, plugins/spec-distill/scripts/team_check.py, plugins/spec-distill/scripts/team_layout.py, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/team_files.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/session_record.py, plugins/spec-distill/scripts/branch_tip.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/spec_review_bundle.py, plugins/spec-distill/references/docreview-profiles/design-doc.md, plugins/spec-distill/templates/team/, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/scripts/roadmap_write.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/roadmap_model.py, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/README.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/skills/epic-conductor/SKILL.md, docs/superpowers/roadmaps/worker/, docs/superpowers/specs/2026-11-18-conductor-walk-gates-design.md, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/job_guard.py, plugins/spec-distill/scripts/holder_history.py, plugins/spec-distill/references/roadmap-ontology.md
- 크기: 큼
- 순서 이유: 수리가 머지된 뒤에 새 형식을 켠다 — 계획 여섯 모두 E2 계획 1 이 머지된 뒤에 시작한다(지휘 지시서와 E2 가 예약한 스크립트에 닿는다)
- 근거: 사용자 말 2026-11-25 「켜기전에 고치자」 · 「가」 · 사용자 말 2026-12-10 「역할 넷(leader · designer · writer · worker)은 나누지 말자」 · 사용자 말 2026-12-12 「여섯 모두 고친다」

### E5 — 새 형식 켜기와 받는 길
- 의도: 새 형식을 로드맵 만들기의 기본으로 켜고 나누지 않는 작은 일을 리더가 받는 길을 낸다
- 범위: 한다: 새 형식을 기본으로 켜기(생성기 기본값 · 표 검사가 새 표를 읽기 · 옛 형식으로 만들 길), 「로드맵 잡기」 글의 켤 자리 넷(나누기 전에 원자료 파일 만들기 · 승인 화면에 지시 원문 범위 보이기 · 생성 호출의 형식 값 · 커밋 범위와 PR 파일 세기에 역할 문서 둘과 HANDBOOK.md 넣기), 하나짜리 일의 리더 길과 미룬 것 정하기를 새 형식으로 옮기기(#499), 넘김 지시 파일을 읽으라는 문장 대신 첨부로 넘길지, 임시 레포에서 새 형식 로드맵 하나를 끝까지 걸어 보기, 실제 로드맵 하나를 새 형식으로 끝내 보고 결정 · 전달 · 흐름 · 이어 가기 네 기준으로 본 결과를 사용자에게 보인 뒤 기본으로 켜기, 사용자가 한 말을 계획 · 구현 담당자에게 전하기, 승인 뒤 바뀐 설계를 모아 한 번에 묻기, 구현 중 리뷰는 새로 생긴 실패만 반려하기, 틀린 오류 이유 고치기(E4 가 넘긴 것), E2 설계의 미룸 표에서 받는 곳이 「새 형식을 켜는 에픽」 이던 행 일곱(재분해 절차가 새 형식 표를 다루기 · 작업 목록과 상태줄의 로드맵 밖 과제 알림 · 「나를 기다리는 리더」 줄 · 현황 캐시의 열쇠 · 「끝나지 않은 로드맵」 을 가르는 술어 모으기 · 「과제 폴더 없음」 표시 · 새 형식 지시서의 검수 묶음 줄) / 안 한다: 켜기 전 수리(E4), 나누지 않는 일을 로드맵 없이 과제 폴더 하나로 받는 길(에픽 하나짜리 로드맵이 받는다 — 사용자 2026-12-24 「이거 이미 만들었어」), herdr 없이 도는 길 새로 만들기(devbrew 전체가 herdr 필수다 — 사용자 2026-12-24. 묶음 「공통 목표」 의 옛 Non-goal 「herdr 같은 특정 외부 도구에 하드코딩되거나 의존하지 않는다」 대신 이것을 따른다), 옛 형식에서 나누지 않는 일을 리더로 넘기기(로드맵 2026-12-23-single-spec-conductor 의 E1), 옛 형식 로드맵을 새 형식으로 옮기기(R5)
- 의존: E1, E4
- 브랜치: feature/team-layout-default, feature/team-layout-default-on
- 묶음: E5.md
- 경로 예약: plugins/spec-distill/scripts/roadmap_write.py, plugins/spec-distill/skills/roadmap-draft/, plugins/spec-distill/scripts/roadmap_render.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/team_layout.py, plugins/spec-distill/references/team-files.md, plugins/spec-distill/references/brief-handoff.md, plugins/spec-distill/skills/context-build/references/finishing.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/README.md, plugins/spec-distill/skills/roadmap-status/SKILL.md, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/scripts/single_roadmap.py, plugins/spec-distill/scripts/team_files.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/deferral.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/team_check.py, plugins/spec-distill/scripts/check_bundle_coverage.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/references/single-roadmap.md, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-step-7.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/deferrals.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/templates/team/role-worker.md, docs/superpowers/roadmaps/worker/, shared/settings/roadmap_model.py, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/user-words.md, plugins/spec-distill/scripts/human_lines.py, plugins/spec-distill/scripts/job_guard.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/review_intents.py, plugins/spec-distill/scripts/spec_review_bundle.py, plugins/spec-distill/scripts/team_rules.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/user_words.py, plugins/spec-distill/scripts/walk_table.py, shared/settings/team_layout.py, shared/workspace/reclaim.py
- 크기: 중간
- 병렬: E3 와 병렬 가능
- 순서 이유: 수리(E4)가 머지된 뒤에 켠다 — 앞단 로드맵의 남은 계획이 「로드맵 잡기」 글을 고친 뒤에 켤 자리가 굳는다. 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E7 이 새 형식에서만 나는 수리 9건을 머지한 뒤에 이 에픽을 머지한다. PR 은 둘이다 — 첫 PR(새 형식을 고를 수 있게)은 E6 첫 PR 과 #534 · #538 이 머지된 뒤 시작하고, 실제 로드맵으로 해 보기는 첫 PR 과 #450 이 머지된 뒤이며, 둘째 PR(기본으로 켜기)은 해 본 결과를 보고 사용자가 정한 뒤다
- 근거: 사용자 말 2026-11-21 「싣자」 · 2026-11-22 「좋아 나누자」 · 2026-11-25 「가」 · 2026-12-24 「이거 이미 만들었어」 · 2026-12-25 「나」(하나 해 보고 켜기) · 「그래」

### E6 — 원칙이 내려가고 올라가는 길
- 의도: team 형식에서 레포 전체 원칙이 일꾼과 그 아래 agent 에게 내려가고 팀 규칙이 전체 원칙으로 올라가며 원칙이 HANDBOOK 한 자리에 모이게 한다
- 범위: 한다: HANDBOOK 틀 머리말 줄 둘, 아래 agent 에 원칙 줄을 넘기는 지시, 지휘 걸음 6 · 7 의 승격과 도는 일꾼에게 알리기, 형식 정본과 README 맞추기, devbrew 의 CLAUDE.md 원칙을 HANDBOOK 으로 옮기기(로드맵 2026-12-23-skill-size-compaction-brief 의 E1 이 CLAUDE.md 에 더하는 원칙 한 줄도 옮긴다), team 로드맵을 처음 만들 때 가져오는 줄과 빠진 머리말 줄을 보이고 묻기(E5 머지 뒤 둘째 PR) / 안 한다: 옛 형식 로드맵의 보내는 글과 지휘 걸음, .claude/rules 만들기, 새 스크립트와 새 감지 장치, 지시 층의 우선순위 정하기
- 의존: E4
- 브랜치: feature/principles-flow, feature/principles-flow-setup
- 묶음: 없음
- 경로 예약: plugins/spec-distill/templates/team/HANDBOOK.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-step-7.md, plugins/spec-distill/tests/test_walk_docs.py, plugins/spec-distill/tests/test_team_files.py, plugins/spec-distill/references/conductor-remote.md, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/README.md, docs/superpowers/roadmaps/HANDBOOK.md, CLAUDE.md, docs/plugin-authoring.md, plugins/spec-distill/references/handbook-lines.md, plugins/spec-distill/references/single-roadmap.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/agents/integration-reviewer.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/tests/test_finish_commit_roadmap.sh, plugins/spec-distill/tests/test_leader_seat_e2e.sh, plugins/spec-distill/tests/test_parallel_recommend_docs.sh, plugins/quality-gates/tests/test_law2_prose.sh, shared/tests/test_charter_citations.sh, shared/tests/test_cost_disclosure.sh, shared/tests/test_invocation_surface.sh, shared/entry/check_invocation_surface.py
- spec: docs/superpowers/specs/2026-12-19-principles-flow-design.md
- 발화: S26 · S27 · S36
- 항목: D23 · D25 · D30 · OQ45 · K4
- 크기: 중간
- 순서 이유: 첫 PR 은 E4 가 다 머지된 뒤, 둘째 PR 은 E5 가 머지된 뒤에 시작한다 — 고칠 파일이 E4 · E5 의 경로 예약과 겹쳐 E5 와 병렬로 돌리지 않는다
- 근거: 이슈 445 · 사용자 2026-12-21 · 설계문서와 계획은 아직 main 에 없고 feature/principles-flow 브랜치에만 있다(2026-12-24 확인) — 첫 PR 이 머지될 때까지 그 브랜치를 지우지 않는다

### R3 — 지휘자 상태 브랜치 · 편지함
- 의도: 기계를 넘는 지휘자 소통 자리를 세운다
- 범위: 한다: 지휘자 상태 브랜치(코드 없음 · main 에 머지 안 함), 편지함 한 글 한 파일, STATUS.md 계산 · 커밋, 지휘자끼리의 대화 계약(로드맵 사이), 브랜치 규칙 문서 예외 / 안 한다: 감시 · 표시
- 의존: R1
- 브랜치: feature/conductor-state-branch, feature/conductor-leader-seat
- 묶음: R3.md
- 경로 예약: plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/state_path.py, docs/git-workflow/branch-strategy.md, plugins/project-init/hooks/post-tool-use.py, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/conductor_mail.py, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/references/conducting.md, plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/team_layout.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/team_files.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/references/team-files.md, plugins/project-init/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md
- 크기: 중간
- 병렬: R2 와 병렬 가능
- 순서 이유: 감시 mod 가 이 편지함을 본다
- 근거: S35 · 조사 13

### R5 — 이전 · 재측정
- 의도: 기존 기록 · 도는 로드맵을 새 구조로 옮기고 옛 장치를 걷어낸 뒤 기준선과 다시 잰다
- 범위: 한다: 설계문서 지휘 기록 · 에픽 묶음 이전, 도는 로드맵 이전, 이름을 바꾸기 전 폴더(docs/superpowers/interview/)에 남은 옛 인터뷰 기록을 새 폴더(docs/superpowers/intent/)로 옮기고 옛 이름도 함께 읽던 코드를 걷기(2026-11-20-front-stage-restructure 설계가 R5 몫으로 적은 것), 옛 장치 정리, 재측정 비교, 지휘가 잘 되는지 확인 — 결정 · 전달 · 흐름 · 이어 가기 네 기준으로 본다, 비우고 이은 리더가 지휘를 잇는지 재기(2026-11-24-leader-step-guides-restart 설계의 AC18 · AC20 · AC35 · AC36 — 재측정과 함께), 앞 에픽 설계의 미룸 표에서 받는 곳이 R5 인 행 가운데 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것, 앞단 로드맵이 넘긴 저술 가이드(docs/plugin-authoring.md)를 팀 구조에 맞추기 / 안 한다: R5 로 미룬 그 밖의 작은 수리(정비 로드맵 2026-12-23-stale-drift-cleanup-brief 의 E7 이 받는다) · 품질 게이트 담당자를 세션으로 옮기기(로드맵 2026-12-06-artifact-dashboard-brief 의 E4 가 정한다) · herdr 없이 도는 길 새로 만들기(devbrew 전체가 herdr 필수다 — 사용자 2026-12-24. 묶음 「공통 목표」 의 옛 Non-goal 「herdr 같은 특정 외부 도구에 하드코딩되거나 의존하지 않는다」 대신 이것을 따른다) · 새 기능 · 현황 · 감시 mod(만들지 않는다 — 사용자 2026-11-20 「R4는 일단 빼자」. 그 에픽의 번호는 이 에픽이 「하지 않기로 한 것」 으로 적는다)
- 의존: R1, R2, R3, E1, E2, E3, E4, E5, E6
- 브랜치: feature/conductor-migration
- 묶음: R5.md
- 경로 예약: docs/superpowers/specs/, docs/superpowers/roadmaps/, plugins/spec-distill/CHANGELOG.md, docs/plugin-authoring.md, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/references/conductor-state-branch.md, CLAUDE.md, plugins/spec-distill/dependencies.md, shared/deps/check_deps.py, docs/superpowers/interview/, docs/superpowers/intent/, shared/settings/legacy_names.py, shared/settings/repo_defaults.py
- 크기: 중간
- 순서 이유: 모든 새 장치가 선 뒤에 옮긴다
- 근거: S20 · S30 · 사용자 말 2026-11-21 「싣자」 · 2026-12-25 「그래」(옛 인터뷰 기록)

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 인터뷰 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-11-14 · 처음 로드맵
- 원문:
  - 「승인 (권장)」

### 2026-11-14 · R1 설계 승인 뒤 브랜치 · 경로 예약 · 번호 목록을 맞춘다 — 에픽 경계 · 범위 · 의존은 그대로
- 바뀜: 바뀐 에픽 R1 · R2 · R3 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-14 · R2 경로 예약에서 인터뷰 끝맺음 절차 파일을 뺀다 — 그 파일은 앞단 개선 로드맵이 맡는다
- 바뀜: 바뀐 에픽 R2 「뺀다 (권장)」
- 원문:
  - 「뺀다 (권장)」

### 2026-11-15 · R1 경로 예약에 계획 2 가 고치는 스크립트 둘을 더한다 — team 형식의 단계 계산을 담는 새 파일 team_status.py 와 읽기 전용 검사가 받는 꼴로 고치는 branch_tip.py
- 바뀜: 바뀐 에픽 R1 「둘 다 더한다 (권장)」
- 원문:
  - 「둘 다 더한다 (권장)」

### 2026-11-18 · R2 를 넷으로 나눈다 — 지휘 걸음과 관문 · 세션 담당자와 위아래 소통 · 리더 덜기와 다시 띄우기 · 다른 서버에서 띄우기. 사용자가 일꾼의 기본을 세션으로, 지휘 세션을 새로 띄우는 길을 다시 정했고 리더와 담당자 사이 대화 계약을 R3 에서 새 에픽으로 옮긴다
- 바뀜: 바뀐 에픽 R2 · R3 · R5 · 새 에픽 E1 · E2 · E3 「이대로 다시 나눈다 (권장)」 · 「내가 세션을 다시 시작한 이유는 이걸 반드시 반영하고 싶어서야 — 지휘에서 herdr 기본으로 쓰게 권장 하드코딩하지 말것 다만 있는게 좋을듯함, herdr의 세션 스폰 위치에 대해서 고려 필요 보면 알겠지만 다른 서버 그 서버 계정내 위치(가능하면 같은 레포 위치면 좋을거임) 그리고 그 서버 내 권한 해소 그리고 깃으로 추적안되는거(이건 부모 세션을 중점으로 최신이 되게 모이면 좋을듯). 담당자간 담당자와 리더간 서로 대화하는거도 이거로 해소될 수 있음. 이러면 복잡한 방식보다 로드맵간 대화만 해소하면 될듯함. 그리고 이 방식이면 사람인 나도 주도권을 가질 수 있는건지 궁금함 내가 바닐라로 써봤을 때는 대화를 여러번 주고 받느라 지휘자가 정신을 못차리는게 있더라. 우리 intend방식이면 이게 어느정도 해소 되려나, 그리고 brainstorming 무시되는거 설계 안하고 임의로 넘어가는거도 해소 되려나 그리고 몇번 설계 같이 할까요 물어보다가 혼자 설계하더라고, 지휘자가 보고를 대충하고 넘어가는 경우도 꽤 생기더라고. 새로운 지휘 방식에 이미 이야기가 되었겠지만 지휘자는 가능하면 리더, 팀장 pm po 같은 직무로서 오너십을 가지는 주체야.」 · 「물론 이거는 맥미니 하나만이지만 다른 서버에 붙는 경우로도 많이 쓰걷느」 · 「앞으로는 E로 통일하자, herdr 권장으로는 하도록 하자 환경이 되면 까는거로, 추적안되는거 중 필요한거는 대부분 데이터나 env secret이겠지」 · 「지휘자는 지휘에 집중했으면 하는 의미였어 안그래도 지휘로 바쁘니까 그런게 구현을 위해 세션 스폰하는걸 안쓰는 경유도 있더라고 서브에이전트를 써서 에픽을 담당하거나 하는 느낌 가능하면 세션을 스폰하여 각 메인 대화에서 진행되게 하길 원하는 거였던거지」 · 「그리고 판단 근거로 낡을 수 있지만 방향적으로 서브에이전트는 5분 캐시가 유지되고 메인세션은 1시간 캐시가 유지돼 그러니 재시작이나 일을 시킬때 일을 마무리 시킬때 등 토큰 효율을 생각할 부분이 있는거지 꼭 이어서 해야하는거 아니면 휴식이런거 보다 세션을 죽이고 다시 띄우는게 좋고 그걸 위해 우리 파일 구조를 만든거자나」 · 「그리고 자신이 지휘하는 세션 리스트는 네이티브 기능으로 관리 되나? 회수를 안하는 경우가 많네」 · 「주도권은 이미 herdr로 아래 세션에대해 해소되고 서브에이전트도 그래 즉 워커쪽에 내가 주도할 수 있단거지 말한건 리더쪽에서 결정하는것과 나의 의도 결정 이런게 어떻게 가져가야할지인거지 특히 스펙 설계를 안하고 넘기거나 대충하는걸 몇번봐서 더 생각이 들었지」 · 「리더가 오너십가지는거 맞아 그런데 스펙과같이 초반에 방향과 틀을 잡는거와 중반이수 싱크를 맞추는거 등은 내가 해주지 않으면 퀄리티가 떨어질거야」 · 「그리고 세션띄우는거 봤는데 그냥 개발하지는 않겠지? brainstorming으로 가는게 아니라 메시지 받고 그냥 개발하기도 하더라고 물론 이건 r1패치전이야」 · 「담당자한테 넘길때는 계획부터 였자나 그게 맞아 스펙까지는 지금처럼 지휘자가 하는게 맞아」 · 「맞아 그런종류야 앞에 대화가 너무 많아지거나 하는 문제 같긴한데 이거는 지휘 세션을 새로 시작하거나 로드맵을 유사한거끼리만 묶고 다른 로드맵으로 쪼게거나 등 할까생각하는데 다른 에픽에서 문제해결이 필요할거같아 내 생각을 다른쪽으로 해야할거 같음 이야기해」 · 「좋아 그리고 지휘는 나랑 방향잡고 스펙짜는거 까지 포함인거야 계획부터 담당자에게 넘기는거고 이전과동일하지?」 · 「없을때 길은 서브에이전트지뭐 너무 무겁게가지말고」 · 「워커 레이어랑 리더레이어간에 소통방식에대한 내용이 부실하네 다만 모델 제약이 되어선 안돼」 · 「우리 파일방식 r1에서 만든거랑 인터뷰 브리프등 있자나 그거 잊지말고」 · 「다 뼈아프지만 지휘자-담당자-하위 이간 위아래ㅜ소통이 잘되어야겠지 그리고 소통 창구가 뭔지 통일되어야 서로 대화가 될거고 담당자끼리는 지휘자가 풀어야하고」 · 「단계와 교대 사이는 다른 에픽이 풀자」
- 원문:
  - 「이대로 다시 나눈다 (권장)」
  - 「내가 세션을 다시 시작한 이유는 이걸 반드시 반영하고 싶어서야 — 지휘에서 herdr 기본으로 쓰게 권장 하드코딩하지 말것 다만 있는게 좋을듯함, herdr의 세션 스폰 위치에 대해서 고려 필요 보면 알겠지만 다른 서버 그 서버 계정내 위치(가능하면 같은 레포 위치면 좋을거임) 그리고 그 서버 내 권한 해소 그리고 깃으로 추적안되는거(이건 부모 세션을 중점으로 최신이 되게 모이면 좋을듯). 담당자간 담당자와 리더간 서로 대화하는거도 이거로 해소될 수 있음. 이러면 복잡한 방식보다 로드맵간 대화만 해소하면 될듯함. 그리고 이 방식이면 사람인 나도 주도권을 가질 수 있는건지 궁금함 내가 바닐라로 써봤을 때는 대화를 여러번 주고 받느라 지휘자가 정신을 못차리는게 있더라. 우리 intend방식이면 이게 어느정도 해소 되려나, 그리고 brainstorming 무시되는거 설계 안하고 임의로 넘어가는거도 해소 되려나 그리고 몇번 설계 같이 할까요 물어보다가 혼자 설계하더라고, 지휘자가 보고를 대충하고 넘어가는 경우도 꽤 생기더라고. 새로운 지휘 방식에 이미 이야기가 되었겠지만 지휘자는 가능하면 리더, 팀장 pm po 같은 직무로서 오너십을 가지는 주체야.」
  - 「물론 이거는 맥미니 하나만이지만 다른 서버에 붙는 경우로도 많이 쓰걷느」
  - 「앞으로는 E로 통일하자, herdr 권장으로는 하도록 하자 환경이 되면 까는거로, 추적안되는거 중 필요한거는 대부분 데이터나 env secret이겠지」
  - 「지휘자는 지휘에 집중했으면 하는 의미였어 안그래도 지휘로 바쁘니까 그런게 구현을 위해 세션 스폰하는걸 안쓰는 경유도 있더라고 서브에이전트를 써서 에픽을 담당하거나 하는 느낌 가능하면 세션을 스폰하여 각 메인 대화에서 진행되게 하길 원하는 거였던거지」
  - 「그리고 판단 근거로 낡을 수 있지만 방향적으로 서브에이전트는 5분 캐시가 유지되고 메인세션은 1시간 캐시가 유지돼 그러니 재시작이나 일을 시킬때 일을 마무리 시킬때 등 토큰 효율을 생각할 부분이 있는거지 꼭 이어서 해야하는거 아니면 휴식이런거 보다 세션을 죽이고 다시 띄우는게 좋고 그걸 위해 우리 파일 구조를 만든거자나」
  - 「그리고 자신이 지휘하는 세션 리스트는 네이티브 기능으로 관리 되나? 회수를 안하는 경우가 많네」
  - 「주도권은 이미 herdr로 아래 세션에대해 해소되고 서브에이전트도 그래 즉 워커쪽에 내가 주도할 수 있단거지 말한건 리더쪽에서 결정하는것과 나의 의도 결정 이런게 어떻게 가져가야할지인거지 특히 스펙 설계를 안하고 넘기거나 대충하는걸 몇번봐서 더 생각이 들었지」
  - 「리더가 오너십가지는거 맞아 그런데 스펙과같이 초반에 방향과 틀을 잡는거와 중반이수 싱크를 맞추는거 등은 내가 해주지 않으면 퀄리티가 떨어질거야」
  - 「그리고 세션띄우는거 봤는데 그냥 개발하지는 않겠지? brainstorming으로 가는게 아니라 메시지 받고 그냥 개발하기도 하더라고 물론 이건 r1패치전이야」
  - 「담당자한테 넘길때는 계획부터 였자나 그게 맞아 스펙까지는 지금처럼 지휘자가 하는게 맞아」
  - 「맞아 그런종류야 앞에 대화가 너무 많아지거나 하는 문제 같긴한데 이거는 지휘 세션을 새로 시작하거나 로드맵을 유사한거끼리만 묶고 다른 로드맵으로 쪼게거나 등 할까생각하는데 다른 에픽에서 문제해결이 필요할거같아 내 생각을 다른쪽으로 해야할거 같음 이야기해」
  - 「좋아 그리고 지휘는 나랑 방향잡고 스펙짜는거 까지 포함인거야 계획부터 담당자에게 넘기는거고 이전과동일하지?」
  - 「없을때 길은 서브에이전트지뭐 너무 무겁게가지말고」
  - 「워커 레이어랑 리더레이어간에 소통방식에대한 내용이 부실하네 다만 모델 제약이 되어선 안돼」
  - 「우리 파일방식 r1에서 만든거랑 인터뷰 브리프등 있자나 그거 잊지말고」
  - 「다 뼈아프지만 지휘자-담당자-하위 이간 위아래ㅜ소통이 잘되어야겠지 그리고 소통 창구가 뭔지 통일되어야 서로 대화가 될거고 담당자끼리는 지휘자가 풀어야하고」
  - 「단계와 교대 사이는 다른 에픽이 풀자」

### 2026-11-18 · 「담당자는 시작 묶음으로만 보낸다」 를 세션 담당자 에픽에서 R2 로 옮긴다 — 관문이 지금의 하위 agent 담당자에게도 바로 걸리게. 사람 줄은 세션 기록에서 찾아 적는다는 것을 R2 범위에 더한다
- 바뀜: 바뀐 에픽 R2 · E1 「그래」 · 「그니까 모델이 사람이 한거로 치팅 못하게한다는거지? 리워드 해킹같은」
- 원문:
  - 「그래」
  - 「그니까 모델이 사람이 한거로 치팅 못하게한다는거지? 리워드 해킹같은」

### 2026-11-19 · R2 설계 승인 뒤 브랜치와 경로 예약을 맞춘다 — 계획 2 의 브랜치를 더하고 승인된 설계가 고치는 파일 열여섯을 경로 예약에 더한다. 범위 · 의존 · 묶음은 그대로
- 바뀜: 바뀐 에픽 R2 「이대로 다시 나눈다 (권장)」 · 「PR #302에 함께 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」
  - 「PR #302에 함께 (권장)」

### 2026-11-19 · R3 설계 승인 뒤 브랜치와 경로 예약을 맞춘다 — R3 에 계획 2 의 브랜치를 더하고 승인된 설계가 고치는 파일 열일곱을 경로 예약에 더한다. R2 의 경로 예약에 상태 보기 캐시 목록 한 줄을 고치는 control_plane.py 를 더한다. 범위 · 의존 · 묶음은 그대로
- 바뀜: 바뀐 에픽 R2 · R3 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-20 · R4(현황 · 감시 mod)를 뺀다 — 설계 대화에서 사용자가 편지 감시 · 시작 요약 · 토큰 표시 · 담당자 상태를 하나씩 빼고 남은 것이 있는 화면과 겹쳐 만들지 않기로 했다. 그 에픽의 번호는 R5 로 옮기고 R5 의 의존에서 R4 를 뺀다
- 바뀜: 바뀐 에픽 R5 · 사라진 에픽 R4 「R4는 일단 빼자」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「R4는 일단 빼자」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-21 · 앞단 로드맵(framing-interview-constraint-audit)이 넘긴 일을 싣는다 — E1 에 나누지 않는 일을 리더로 넘기기 · 「로드맵 잡기」 글에서 새 형식을 켜기와 켰을 때의 일 셋 · 넘김 지시 파일을 첨부로 넘길지, R5 에 저술 가이드를 팀 구조에 맞추기. 번호와 의존은 그대로다
- 바뀜: 바뀐 에픽 E1 · R5 「싣자」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「싣자」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-22 · E1 · E2 · E3 · R5 경로 예약에 R2 · R3 설계가 미룬 일이 닿는 파일을 더한다 — 에픽 경계 · 범위 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E1 · E2 · E3 · R5 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-22 · E1 에서 새 형식을 기본으로 켜기와 앞단 로드맵이 넘긴 셋을 새 에픽 E4 로 가른다 — 그 일은 앞단 로드맵이 아직 짓지 않은 「로드맵 잡기」 글 위에 서고, E1 에 두면 E2 · E3 이 함께 기다린다
- 바뀜: 바뀐 에픽 E1 · R5 · 새 에픽 E4 「좋아 나누자」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「좋아 나누자」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-25 · E2 설계 승인 뒤 브랜치와 경로 예약을 맞춘다 — 계획 2 · 3 · 4 의 브랜치를 더하고 승인된 설계가 고치는 파일 여섯을 경로 예약에 더한다. 범위 · 의존 · 묶음은 그대로
- 바뀜: 바뀐 에픽 E2 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-25 · E4 를 「새 형식 켜기 전 수리」 로 좁히고 켜기와 받는 길을 새 에픽 E5 로 가른다 — 넘어온 스물두 행을 미루지 않고 켜기 전에 고치기로 해 한 설계문서로는 리뷰할 수 없는 크기가 됐다. 함께 R5 의존에 E5 를 더하고 E2 경로 예약에 계획 1 의 새 파일 열셋을 더한다
- 바뀜: 바뀐 에픽 E2 · E4 · R5 · 새 에픽 E5 「켜기전에 고치자」 · 「가」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「켜기전에 고치자」
  - 「가」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-27 · E4 설계 승인 — 계획 넷의 브랜치를 올리고 설계가 고치는 파일로 경로 예약을 넓히며 범위 글과 병렬 줄을 설계에 맞춘다
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-29 · E3 를 herdr 길 넓히기로 다시 잡는다 — 로드맵 사이 글을 herdr 길 하나로 모으고 편지 명령을 걷으며, 다른 서버 쪽은 자리만 정한다(권한 · git 밖 파일은 정하지 않는다). E4 의 병렬 줄을 맞춘다
- 바뀜: 바뀐 에픽 E3 · E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-29 · E3 의 로드맵 사이 조각을 걷기로 줄인다 — 주고받는 수단과 꼴은 정하지 않고, 리더끼리 직접 소통할 수 있다는 것만 지휘 지시서에 적는다
- 바뀜: 바뀐 에픽 E3 「아니면 이거 자체가 제약이 되어버릴텐데 도움이되는게 아니라」 · 「소통이 가능하다는거는 적었음 좋겠는데」
- 원문:
  - 「아니면 이거 자체가 제약이 되어버릴텐데 도움이되는게 아니라」
  - 「소통이 가능하다는거는 적었음 좋겠는데」

### 2026-11-29 · E2 설계가 「새 형식을 켜는 에픽」 으로 넘긴 행 일곱을 E5 가 받는다 — E4 를 수리와 켜기로 가를 때 어느 쪽에도 실리지 않았다. 함께 E3 경로 예약에 승인된 설계가 고치는 파일 둘을 더하고, 옮긴 질문의 선택지 이름 문장을 E4 계획 4 에 싣는다
- 바뀜: 바뀐 에픽 E3 · E4 · E5 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-29 · E4 경로 예약에 계획 1 이 고치는 파일 둘을 더한다 — 역할 이름 폴더의 로드맵 알림을 현황 화면에도 내려고 현황 계산 파일을 고치고, 지킬 파일 검사는 새 모듈 파일에 둔다
- 바뀜: 바뀐 에픽 E4 「현황 화면에도 낸다 (권장)」
- 원문:
  - 「현황 화면에도 낸다 (권장)」

### 2026-12-07 · E4 경로 예약에 계획 2 가 새로 만드는 파일과 고치는 파일 둘을 더한다 — 에픽 경계 · 범위 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-12 · 역할을 leader · worker 둘로 줄이기를 E4 범위와 경로 예약에 더하고 E5 범위의 「역할 문서 넷」 을 「역할 문서 둘」 로 고친다 — 사용자가 역할을 넷으로 나누는 것은 효과가 없다고 했다. 에픽 경계 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E4 · E5 「역할 넷(leader · designer · writer · worker)은 나누지 말자」 · 「이거는 효과가 없다는게 나왔어」 · 「leader 와 worker 만 남긴다」 · 「위계는 두는거지」 · 「이대로 다시 나눈다」
- 원문:
  - 「역할 넷(leader · designer · writer · worker)은 나누지 말자」
  - 「이거는 효과가 없다는게 나왔어」
  - 「leader 와 worker 만 남긴다」
  - 「위계는 두는거지」
  - 「이대로 다시 나눈다」

### 2026-12-12 · E4 의 계획을 넷에서 여섯으로 늘린다 — 역할을 둘로 줄이기와 결과 대조 · 출처 내용 검사 다시 짓기를 따로 된 계획으로 내고 브랜치 둘을 차례에 끼운다. 범위에 결과 대조 다시 짓기를 더한다. 에픽 경계 · 의존 · 경로 예약은 그대로
- 바뀜: 바뀐 에픽 E4 「여섯 모두 고친다」 · 「그렇게 하자」 · 「이대로 다시 나눈다」
- 원문:
  - 「여섯 모두 고친다」
  - 「그렇게 하자」
  - 「이대로 다시 나눈다」

### 2026-12-19 · E4 경로 예약에 계획 3 이 고치는 파일 둘을 더한다 — 스위트 대조를 부르는 자리가 E2 계획 3 에서 머지 준비 담당자의 과제 글 틀과 그 틀을 채우는 스크립트로 옮겨졌다. 에픽 경계 · 범위 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다」
- 원문:
  - 「이대로 다시 나눈다」

### 2026-12-19 · E2 경로 예약에 계획 4(낱말과 수리 열넷)가 고치는 파일 31개를 더한다 — 낱말 바꾸기가 다른 플러그인과 shared 까지 닿고, 설계가 승인 뒤 로드맵 수정으로 맞추기로 한 것이다
- 바뀜: 바뀐 에픽 E2 「이대로 다시 나눈다」
- 원문:
  - 「이대로 다시 나눈다」

### 2026-12-21 · 이슈 445 의 원칙 길 설계를 새 에픽 E6 으로 싣는다 — 로드맵 밖에서 승인된 설계와 계획이 E4 · E5 머지를 기다리고 있었고, 고칠 파일 열여섯 가운데 여럿이 E2 · E4 · E5 · R5 의 경로 예약과 겹친다. R5 의 의존에 E6 을 더한다
- 바뀜: 바뀐 에픽 R5 · 새 에픽 E6 「이대로 다시 나눈다」
- 원문:
  - 「이대로 다시 나눈다」

### 2026-12-23 · E5 범위에서 옛 형식으로 넘기는 보내는 쪽을 빼고 새 형식으로 옮길 몫(#499)을 넣는다 — 로드맵 2026-12-23-single-spec-conductor 가 옛 형식에 그 길을 먼저 만든다. 로드맵 없이 과제 폴더 하나로 받는 길은 E5 에 남는다. 에픽 경계 · 의존 · 브랜치 · 경로 예약은 그대로
- 바뀜: 바뀐 에픽 E5 「열린 지적 4개를 두고 진행」 · 「고친다 — 이슈 번호로 적기」
- 원문:
  - 「열린 지적 4개를 두고 진행」
  - 「고친다 — 이슈 번호로 적기」

### 2026-12-24 · 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)에서 정한 것을 맞춘다 — R5 로 미룬 작은 수리는 그 로드맵의 E7 이 받고 R5 에는 옮긴 뒤에야 할 수 있는 것과 리더 재기만 남긴다. E5 는 그 E7 이 새 형식 수리 9건을 머지한 뒤에 머지한다. E4 범위에서 선택지 이름 문장을 빼고, 없어진 경로(relay-checker.md · designer/ · writer/ · conductor_mail.py)를 E4 · R5 경로 예약에서 빼고, E5 경로 예약에 이미 받은 행 일곱이 고치는 파일 넷을 더한다. E6 에 설계문서가 있는 브랜치를 적는다. 품질 게이트 담당자를 세션으로 옮기는 일은 현황 화면 로드맵의 E4 가 맡아 R5 에서 뺀다. 에픽 경계 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E4 · E5 · E6 · R5 「이 정비 로드맵이 받는다 — R5 로 미룬 작은 수리. 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것만 R5 에 남긴다」 · 「R5 의 재측정 때 함께 — 비우고 이은 리더가 지휘를 잇는지 재기」 · 「모두 좋아」 · 「현황 화면 E4」
- 원문:
  - 「이 정비 로드맵이 받는다 — R5 로 미룬 작은 수리. 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것만 R5 에 남긴다」
  - 「R5 의 재측정 때 함께 — 비우고 이은 리더가 지휘를 잇는지 재기」
  - 「모두 좋아」
  - 「현황 화면 E4」

### 2026-12-25 · E5 와 R5 를 정한 것에 맞춘다 — E5 에서 로드맵 없이 과제 폴더 하나로 받는 길을 빼고(에픽 하나짜리 로드맵이 이미 받는다), PR 을 둘로 나눠 그 사이에 실제 로드맵 하나를 새 형식으로 끝내 본 뒤 기본으로 켠다. E5 의 경로 예약과 범위를 승인된 설계에 맞춘다. R5 에 지휘가 잘 되는지 네 기준으로 보는 것을 더한다. 두 에픽에 devbrew 전체가 herdr 필수라는 것을 적는다. 에픽 경계와 의존은 그대로
- 바뀜: 바뀐 에픽 E5 · R5 「이거 이미 만들었어」 · 「나」 · 「그래」
- 원문:
  - 「이거 이미 만들었어」
  - 「나」
  - 「그래」

### 2026-12-25 · R5 에 옛 인터뷰 기록 옮기기를 더한다 — 이름을 바꾸기 전 폴더에 남은 기록을 새 폴더로 옮기고 옛 이름도 함께 읽던 코드를 걷는다. 앞단 설계(2026-11-20-front-stage-restructure)가 R5 몫으로 적었는데 R5 범위에 없던 일이다. 에픽 경계와 의존은 그대로
- 바뀜: 바뀐 에픽 R5 「그래」
- 원문:
  - 「그래」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 모든 단계 · 작은 일까지 팀과 지휘자를 거치게 해도 토큰이 준다 — 다중 agent 는 단일 agent 보다 크게 더 쓴다(조사 3, 2차) · 대응: 작은 일은 가볍게(D11)
- K2 — 위험 — 숨은 가정: 역할 폴더 CLAUDE.md · 경로 조건 규칙이 일꾼에게 실린다 — on-demand · 하위 agent 미상속 · 격리 worktree 미적재(조사 3 · 20) · 대응: 시작 묶음(D14 · D33) [RC199 → OQ40]
- K3 — 위험 — 숨은 가정: 120줄 목차 상한이 읽기 비용을 묶는다 — 근거는 자동 메모리 규약이고 줄 수는 바이트 예산이 아니다(조사 18) · 대응: 바이트 예산(D30)
- K4 — 위험 — 숨은 가정: 두 번 나온 지적은 일반화할 만큼 검증됐다 — 같은 오판의 되풀이일 수 있다(조사 18) · 대응: 반례 확인 승격(D30)
- K5 — 위험 — 숨은 가정: 「스크립트가 강제」라고 쓰면 실제로 강제된다 — 강제 장소(rc 를 읽는 스크립트 · 훅)가 정해지지 않았다(조사 18) [RC2 → OQ24]
- K6 — 위험 — 실패 양식: 지휘 세션을 새 세션으로 바꾸면 돌던 하위 agent 의 완료 알림이 끊기고, agent 팀이면 팀이 증발한다(조사 3) · 대응: 사용자 /compact(D16)
- K7 — 위험 — 실패 양식: STATUS 현황이 실제와 어긋난다 — 일꾼이 갱신 없이 끝나거나 멈출 때(조사 3) · 대응: 계산해 쓰는 STATUS(D18)
- K8 — 위험 — 실패 양식: 받음 확인 · 되읽기가 형식만 남아 오해한 채 진행한다(조사 3) · 대응: 산출물 대조(D12)
- K9 — 위험 — 실패 양식: 토큰 계측이 조용히 틀린다 — usage 반복 · 2.1.293–2.1.306 하위 출력 과소(조사 3 · 14) [RC151 → OQ27]
- K10 — 위험 — 실패 양식: 캐시 재작성 폭풍 — 리프레시가 맥락 퍼센트만 낮추고 비용은 올린다(조사 3) · 대응: 품질 신호(D11)
- K11 — 위험 — 실패 양식: 다른 작업 방식의 산출이 조용히 「계획 없음」으로 세어져 압축 뒤 계획 agent 를 다시 보낸다(조사 11) [RC150 → OQ33]
- K12 — 위험 — 실패 양식: mod 가 sandbox 없이 도구 호출을 승인할 수 있고, 이 기계에는 기본 가드를 싣는 관리 설정이 없다(조사 17 · 19) · 대응: 표시 · 감시 전용, validate 락
- K13 — 위험 — 실패 양식: 순서 강제가 정당한 경로를 막아 봉인된 결정이 된다(조사 18) [RC191 → OQ37]
- K14 — 위험 — 실패 양식: P8 · CLAUDE.md 만 고치면 사본 문장과 P8 이름 인용이 옛 뜻으로 남는다(조사 18) [RC189 → OQ24]
