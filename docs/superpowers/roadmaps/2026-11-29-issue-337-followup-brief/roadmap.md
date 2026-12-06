---
type: roadmap
source_brief: docs/superpowers/intent/2026-11-29-issue-337-followup-brief-context.md
---

# 이슈 #337 후속 수리 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 정해진 수리 둘 — 옛 이름 지우기와 Law 1 낱말
- 의도: 사용자가 이미 하기로 정한 수리 둘을 먼저 끝낸다 — 유예가 지난 옛 스크립트 이름을 받는 갈래를 지우고 CLAUDE.md Law 1 문장의 낱말을 철학 문서와 맞춘다
- 범위:
  - 한다: state_path.py 의 interview-state 하위 명령과 repo_defaults.py 의 interview_dir 인자를 받는 갈래 지우기 · 옛 키 인자의 출처 줄 정리 · 「다음 minor 판에서 지운다」 알림 글 정리 · 그 갈래를 부르는 시험 줄 고치기 · CLAUDE.md 의 「인터뷰 brief」 를 「context brief」 로 맞추고 두 글자를 따로 박은 시험 줄을 같은 커밋에서 고치기
  - 안 한다: 설정 파일의 옛 키 읽기와 옛 종류 글자 지우기(같은 상수를 쓴다) · 그 밖의 스크립트 수리(E6)
- 의존: 없음
- 브랜치: feature/legacy-names-law1-word
- 묶음: E1.md
- 경로 예약: plugins/spec-distill/scripts/state_path.py, plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/legacy_names.py, plugins/spec-distill/tests/test_state_path.sh, plugins/spec-distill/tests/test_repo_defaults_git.sh, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, CLAUDE.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh

### E2 — 머지 뒤 지휘로 이어 가기
- 의도: 로드맵 PR 머지가 확인된 턴에 멈추지 않고 같은 세션이 지휘로 이어 가게 한다 — 박힌 명령 줄이나 순서가 아니라 모델이 상황을 보고 판단한다
- 범위:
  - 한다: 머지가 확인되고 origin 을 받은 턴의 기본을 「이어 간다」 로 바꾸기 · 경계 셋(이어 갈 수 없는 판결이면 지금처럼 줄과 사유 · 맥락이 무거우면 지휘자 줄과 비우기 권함 · 알림 턴에도 지휘자 진입 검사를 거친 뒤 규모 공시) · 머지 선택지 설명에 지휘 시작을 밝히기 · 그 문장을 무는 락을 판단을 지키는 락으로 바꾸기 · 2026-11-20 결정의 재결정 세 칸 기록 · 지휘 걸음 지시서 로드맵의 리더에게 이 이음매 알리기
  - 안 한다: 지휘 도중의 멈춤 둘 · 지휘 쪽 끊기 좋은 자리 목록과 끊고 잇기 지시서 고치기 · 지휘자 진입 검사 바꾸기
- 의존: 없음
- 브랜치: feature/merge-continue-conducting
- 묶음: E2.md
- 경로 예약: plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/tests/test_finish_pr_merge.sh, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json

### E3 — 보안이 민감한 몫
- 의도: 보안 리뷰가 따르는 수리 셋을 다듬기와 섞지 않고 따로 승인받는다
- 범위:
  - 한다: 범위 조사 agent 정의(coverage-mapper)의 데이터 문장 · 경로 검사 사유 글에 홈 경로가 실리는 자리(「사용자 결정」 행이라 고치면 재결정 세 칸과 사용자 동의가 따른다) · 원문 대조 스크립트가 framing 기록을 읽을 때 링크를 따라가는 창 · 보이는 글자나 동작이 바뀌는 항목은 표로 사용자가 정한다
  - 안 한다: 다른 agent 정의 편집 · 그 밖의 스크립트 수리(E6)
- 의존: E1
- 브랜치: feature/issue-337-security-repairs
- 묶음: E3.md
- 경로 예약: plugins/spec-distill/agents/coverage-mapper.md, plugins/spec-distill/scripts/check_verbatim_coverage.py, plugins/spec-distill/scripts/state_path.py, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json

### E4 — 이유 문장 열넷
- 의도: 시험이 글자로 무는 이유 문장 열넷을 걷을지 정하고 그 처분을 테스트 정리 로드맵에 알린다
- 범위:
  - 한다: 열넷의 문장과 그것을 무는 시험 줄을 지금 기본 브랜치에서 다시 찾기 · 처분(열넷 모두 둔다)을 로드맵 결정 기록과 로드맵 폴더의 처분 표에 남기기 · 테스트 정리 로드맵이 묻는 목록(문서 · 문장 · 무는 테스트)에 답하고 처분 알리기
  - 안 한다: 열넷의 문장 걷기 · 그 문장을 무는 시험 확인 고치기와 지우기 · 테스트 정리 설계문서 고치기
- 의존: 없음
- 완료: 결정 기록
- 묶음: 없음
- 경로 예약: 없음
- 발화: S1 · S8 · S10 · S26
- 항목: C1 · C2 · C13 · C15 · C26 · OQ8 · OQ10 · RC14 · RC15 · RC26 · RC54 · RC212 · K10 · K12

### E5 — 글 수리 — 지시문 · 문서 · 템플릿
- 의도: 이슈 #337 과 작은 수리 가운데 skill 글 · reference · 템플릿 · README 에 있는 항목을 고친다 — 보이는 글자나 동작이 바뀌는 항목은 표로 사용자가 정한다
- 범위:
  - 한다: 옛 번호가 남은 글 다섯 자리 · 옛 코드 번호가 남은 문서 글 · 템플릿 예시 · 경고 표 문장 · 다듬기 항목 · skill 펜스 안의 실패 사유를 버리는 셸 줄 · 멈춤 우선 문장과 종료 코드 3 의 안내(둘 다 「사용자 결정」 행 — 종료 코드 3 은 스크립트의 글까지 여기서 정한다) · README 와 의존 표의 글 · 작은 수리 265-8 · 265-17 · 268-7 · 항목마다 보이는 변화가 있는지 다시 가르고 있으면 묶음마다 표로 여쭙기
  - 안 한다: 이어 가기가 고치는 문장(E2) · 이유 문장 열넷(E4) · 그 밖의 스크립트 안 글(E6)
- 의존: E2
- 브랜치: feature/issue-337-prose-repairs
- 묶음: E5.md
- 경로 예약: plugins/spec-distill/skills/context-build/references/state-file.md, plugins/spec-distill/skills/context-build/references/steelman.md, plugins/spec-distill/skills/context-build/references/state-migration.md, plugins/spec-distill/skills/context-build/references/finishing.md, plugins/spec-distill/skills/context-build/SKILL.md, plugins/spec-distill/skills/intent-sync/SKILL.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md, plugins/spec-distill/skills/reviewing-brief/SKILL.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/references/compression.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/templates/interview-audit-template.md, plugins/spec-distill/templates/interview-brief-template.md, plugins/spec-distill/scripts/roadmap_draft_entry.py, plugins/spec-distill/README.md, plugins/spec-distill/dependencies.md, plugins/project-init/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json

### E6 — 스크립트 수리
- 의도: 이슈 #337 과 작은 수리 가운데 스크립트에 있는 항목을 고친다 — 사용자에게 보이는 글이나 동작이 바뀌는 항목은 표로 사용자가 정한다
- 범위:
  - 한다: 알림 반복 · 버려지는 Python 길 · 대소문자만 다른 경로 겹침 · 머리 키에 값이 없을 때의 읽기(플러그인 둘) · 로드맵 잡기 진입 검사의 남은 넷 · 번들 빌더의 순서와 줄 나눔 글자(「사용자 결정」 행) · 구조 게이트의 거부 말과 거절 글 · 끄기 변수 표를 읽지 못했을 때의 글(공유 폴더) · plugin-audit 끄기 변수 검사의 넷 · 조사 에픽의 상태 표시 · 작은 수리 268-11(정본과 사본 셋) · 항목마다 보이는 변화가 있으면 묶음마다 표로 여쭙기
  - 안 한다: 옛 이름 갈래(E1) · 보안이 민감한 셋(E3) · 종료 코드 3 의 안내 글(E5) · 받는 곳 없는 미룸 여섯의 받는 곳 정하기(E8)
- 의존: E1, E3, E5
- 브랜치: feature/issue-337-script-repairs
- 묶음: E6.md
- 경로 예약: plugins/spec-distill/scripts/repo_defaults.py, plugins/spec-distill/scripts/state_path.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/legacy_names.py, plugins/spec-distill/scripts/roadmap_model.py, plugins/spec-distill/scripts/check_brief.py, plugins/spec-distill/scripts/raw_source.py, plugins/spec-distill/scripts/roadmap_draft_entry.py, plugins/spec-distill/scripts/build_brief_bundle.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/codex_jsonl.py, plugins/quality-gates/scripts/intent_origin.py, plugins/quality-gates/scripts/codex_jsonl.py, plugins/plugin-audit/scripts/check-shape-completeness.py, plugins/plugin-audit/scripts/codex_jsonl.py, shared/entry/entry_preflight.py, shared/codex/codex_jsonl.py, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json

### E7 — 시험과 락의 맹점
- 의도: 시험과 락이 놓치는 자리를 테스트 파일만 고쳐 메운다
- 범위:
  - 한다: 이슈 #337 의 락 맹점 · 약한 락 · 사유 낱말 시험 · 소음 항목 · 작은 수리 가운데 테스트 파일 항목 열셋(265-13 · 266-3 · 266-4 · 266-5 · 266-6 · 266-8 · 266-15 · 266-16 · 266-17 · 266-18 · 266-19 · 268-5b · 268-10) · 자리를 정하지 못한 약한 락 둘은 정본 문장에서 다시 찾기 · 265-13 과 266-8 은 대상과 읽기를 먼저 확인하기 · 확인을 지우거나 줄이는 변경은 PR 마다 표 하나로 승인받기
  - 안 한다: 플러그인 코드와 skill 글 고치기 · 이유 문장 열넷의 확인(E4) · 기준 밖 일곱
- 의존: 없음
- 브랜치: feature/issue-337-test-locks, feature/issue-337-test-locks-2
- 묶음: E7.md
- 경로 예약: plugins/spec-distill/tests/test_stage_words.sh, plugins/spec-distill/tests/test_legacy_literals.sh, plugins/spec-distill/tests/test_legacy_names.py, plugins/spec-distill/tests/test_stage_prose_trim.sh, plugins/spec-distill/tests/test_check_brief.sh, plugins/spec-distill/tests/test_first_cell_check.py, plugins/spec-distill/tests/test_reviewing_brief_residue.sh, plugins/spec-distill/tests/test_interview_raw_source_entry.sh, plugins/spec-distill/tests/test_brief_bundle.sh, plugins/spec-distill/tests/test_raw_source_text.py, plugins/spec-distill/tests/test_seed_trust_boundary.sh, plugins/spec-distill/tests/test_handover_repairs.sh, plugins/spec-distill/tests/test_roadmap_draft_skill.sh, plugins/spec-distill/tests/test_epic_conductor_skill.sh, plugins/spec-distill/tests/test_conductor_e2e.sh, plugins/spec-distill/tests/test_conductor_ledger.py, plugins/spec-distill/tests/test_resume_candidate_names.sh, plugins/spec-distill/tests/test_bundle_coverage.sh, plugins/spec-distill/tests/test_roadmap_status.sh, plugins/quality-gates/tests/test_review_diff.sh, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh, shared/tests/test_switch_tables.sh, shared/tests/test_docreview_profiles.sh, shared/tests/test_check_deps.sh, plugins/project-init/tests/test_post_tool_use.py

### E8 — 이슈 닫기 회계
- 의도: 이 일이 맡은 항목이 모두 끝난 뒤 설계문서 두 편의 미룸 표에 완료와 하지 않기로 한 항목의 처분을 되쓰고 이슈 #337 을 닫는다
- 범위:
  - 한다: 받는 곳이 이 이슈인 행(앞단 다시 짜기 설계 29행 · 스위치와 상태 자리 설계 10행)과 댓글 항목마다 완료나 처분 적기 · 받는 곳 없는 미룸 여섯의 받는 곳 정하기 · 이미 풀린 셋의 처분 적기 · 완료를 어느 칸에 어떤 꼴로 적을지 정하기(미룸 읽기 코드가 읽는 꼴에 맞게) · 이유 문장 열넷의 처분이 테스트 정리 로드맵에 전해졌는지 확인하기 · 이슈 닫기
  - 안 한다: 새 미룸 이슈 만들기 · 닫기 전에 옛 표의 받는 곳 고쳐 적기 · 이슈 #277 과 #321 · 기준 밖 일곱 · 걸으며 겪은 둘 · 의도 싱크의 검색 경계
- 의존: E1, E2, E3, E4, E5, E6, E7
- 브랜치: feature/issue-337-closing-accounts
- 묶음: E8.md
- 경로 예약: docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md, docs/superpowers/specs/2026-11-18-official-switches-state-design.md

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

- E4 · 결정 · 2026-12-01 · 「이 목적이면 앞 판정을 그대로 받아 「열넷은 둔다」 로 정하고 알리는 것으로 충분합니다 (…) 이 읽기가 맞으면, 다음 메시지에서 그 방향의 구체안을 정리해 고르실 수 있게 드리겠습니다」 → 「그래」
- E4 · 결정 · 2026-12-01 · 「어느 갈래로 갈까요? — 갈래 1: 「결정」 으로 닫는다(열넷은 모두 두고 처분 표를 로드맵 폴더에 남기며, 테스트 정리 로드맵에 그 확인들을 표 밖으로 빼 둘 이유가 없어졌다고 알린다 — 처분 표: reason-sentences-disposition.md)」 → 「1」

## 재분해 이력

### 2026-11-30 · 처음 로드맵
- 원문:
  - 「승인 (권장)」

### 2026-12-01 · E4 를 구현 없는 결정 에픽으로 바꾼다 — 이유 문장 열넷은 모두 둔다
- 바뀜: 바뀐 에픽 E4 · E5 · E7 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 로드맵 뒤 멈춤은 근거 없는 선택이라 같은 세션으로 이어도 잃는 것이 없다고 본다 — 권장한 까닭은 문서에 없지만 공식 문서는 관계없는 일 사이에 맥락을 비우면 답이 낫고 덜 든다고 적는다(Claude Code best-practices — 본체가 원문 확인). 지휘자는 git 과 기계 상태에서 다시 세므로 이어서 얻는 것은 입력 한 줄이다
- K2 — 위험 — 숨은 가정: 판단에 맡긴 동작도 지금처럼 시험으로 지킬 수 있다고 본다 — 지금은 글자 부재 확인이 막는다(RC233). 판단은 글자로 고정되지 않아 다시 멈춤으로 돌아가거나 진행 게이트 없이 직진하는 쪽으로 조용히 미끄러질 수 있다 [RC233 → OQ6]
- K3 — 위험 — 숨은 가정: 로드맵 잡기 쪽 멈춤을 고치면 「자주 멈춘다」 가 풀린다고 본다 — 사용자가 든 세 때 가운데 둘은 지휘자 쪽이고 머지 전인 다른 로드맵의 계획이 받는다(RC168–RC173) [RC168 → OQ7]
- K4 — 위험 — 숨은 가정: 보이는 글자 · 동작 항목을 항목마다 물어도 판단의 질이 유지된다고 본다 — 항목이 수십 개면 승인 피로로 확인이 형식만 남을 수 있다(조사 10 의 웹 근거 — 본체 확인 못 함)
- K5 — 위험 — 숨은 가정: 백 개 안팎의 자리를 spec 하나 · PR 몇 개로 묶어도 리뷰가 실제로 검사한다고 본다 — 성격이 섞이면 보안 리뷰 대상인 agent 정의 편집이 다듬기 사이에 묻히고 판 올림이 여러 플러그인에 한꺼번에 걸린다(조사 10 의 웹 근거 — 본체 확인 못 함)
- K6 — 위험 — 숨은 가정: 옛 스크립트 이름 둘은 부르는 곳이 시험뿐이라 상수째 지워도 안전하다고 본다 — 하위 명령 이름과 옛 종류 글자 · 옛 설정 키 읽기가 같은 상수를 쓴다(RC236 · RC5). 받는 갈래만 지워야 한다 [RC236 → OQ4]
- K7 — 위험 — 실패 양식: 이번 일이 고친 로드맵 잡기 글을 그 폴더를 예약한 다른 에픽이 설계하면서 다시 써 서로의 결정을 덮는다 — 그 에픽의 범위에 로드맵 잡기 글과 「보내는 쪽의 끝」 이 있다(RC237 · RC208) [RC237 → OQ10]
- K8 — 위험 — 실패 양식: 같은 세션 잇기를 판단에 맡겼는데 판단의 근거가 된 대화 속 문장이 자동 압축에서 사라져 사용자가 막으려던 직진이 일어난다 — 공식 문서가 대화로 말한 경계는 압축에서 사라질 수 있다고 적는다(조사 10 — 본체 확인 못 함)
- K9 — 위험 — 실패 양식: 머지 직후 같은 턴에 지휘로 이었는데 origin 을 받지 못해 지휘자가 기본 브랜치에서 로드맵을 찾지 못한다 — 지금은 그 줄을 보이고 끝내는 것으로 덮인다(RC232) [RC232 → OQ6]
- K10 — 위험 — 실패 양식: 열린 PR 과 진행 중인 에픽이 같은 파일을 먼저 바꿔 「셋을 빼고 모두 남아 있다」 는 세기가 낡는다 — 이미 고쳐진 항목을 다시 고치거나 옮겨진 자리를 놓친다(RC212 · RC216–RC221) [RC212 → OQ10]
- K11 — 위험 — 실패 양식: 하지 않기로 한 항목을 남긴 채 이슈 #337 을 닫아 그 항목의 받는 곳이 사라진다 — 정본이 설계문서 미룸 표라 처분을 표에 되쓰지 않으면 다음 세션이 찾지 못한다(RC20) [RC20 → OQ9]
- K12 — 위험 — 실패 양식: 「보이는 변화 없음」 으로 가른 작은 수리에 시험 확인을 줄이는 변경이나 agent 정의 편집이 섞여 승인 표나 보안 리뷰를 건너뛴다 — 가르는 기준이 「보이는 글 · 동작」 하나뿐일 때다(RC14 · RC17) [RC14 → OQ8]
