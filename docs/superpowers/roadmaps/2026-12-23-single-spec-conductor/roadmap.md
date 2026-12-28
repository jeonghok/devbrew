---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-23-single-spec-conductor-context.md
---

# spec 하나짜리 일도 지휘자로 — 미룬 것이 사라지지 않게 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 하나짜리 일의 지휘자 길과 미룬 것 정하기
- 의도: spec 하나짜리 일도 지휘자가 끝까지 이끌어 미룬 것이 「후속 PR」 한 줄로 사라지지 않게 한다
- 범위:
  - 한다: 하나짜리 로드맵 만들기와 넘기는 자리 셋(설계 §1 · §2), 미룬 것을 모아 정하고 넘긴 일을 확인하는 끝내기 관문(§3), 이미 묻힌 15줄 정리(§4), 지휘 로드맵 E5 범위 수정(§5)
  - 안 한다: 새 형식(layout: team)으로 옮기기(#499), 하나짜리 일에서 담당자 · 머지 전 확인 · 머지 뒤 정리 줄이기
- 의존: 없음
- 브랜치: feature/single-spec-conductor, feature/single-spec-conductor-entry
- 묶음: 없음
- 경로 예약: plugins/spec-distill/scripts/single_roadmap.py, plugins/spec-distill/skills/context-build/references/finishing.md, plugins/spec-distill/skills/context-build/references/worktree-entry.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md, plugins/spec-distill/skills/intent-sync/SKILL.md, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-step-7.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/references/brief-handoff.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/check_bundle_coverage.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/README.md, shared/settings/roadmap_model.py, plugins/spec-distill/scripts/deferral.py, plugins/spec-distill/references/deferrals.md, plugins/spec-distill/references/single-roadmap.md
- spec: docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 발화: S1
- 항목: C1

### E2 — spec 하나짜리 길을 실제로 끝까지 해 보기
- 의도: 리더가 하나짜리 일을 정말 끝까지 이끄는지 실제 세션과 실제 GitHub 에서 보고, 찾은 것을 고친다
- 범위:
  - 한다: 비공개 시험용 레포에서 상황마다 해 보고 결과 문서 남기기, 찾은 것과 PR #534 재리뷰의 제안 고치기, devbrew 의 실제 일(#533 · #529)을 새 길로 끝내 보기
  - 안 한다: 이미 커밋된 절대 경로 바꾸기(다른 에픽이 한다), 새 형식(layout: team) 로드맵 보기(#499)
- 의존: E1
- 브랜치: docs/single-spec-walkthrough
- 묶음: 없음
- 경로 예약: docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/walkthrough.md, plugins/spec-distill/README.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/deferrals.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/single-roadmap.md, plugins/spec-distill/scripts/single_roadmap.py, plugins/spec-distill/skills/context-build/SKILL.md, plugins/spec-distill/skills/context-build/references/steelman.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/spec-review/SKILL.md
- spec: docs/superpowers/specs/2026-12-24-single-spec-walkthrough-design.md
- 산출물: docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/walkthrough.md
- 발화: S1
- 항목: C1

### E3 — 이미 커밋된 절대 경로 바꾸기
- 의도: 공개 레포의 문서에 홈 폴더 이름이 든 절대 경로가 남지 않고 새로 생기지도 않게 한다
- 범위:
  - 한다: 새 계획 문서와 새로 옮겨 적는 사용자의 말에 전체 경로가 들어가지 않게 하기, 기본 브랜치의 파일에 든 홈 폴더 경로를 레포 기준 경로로 바꾸기(2026-12-26 기준 파일 197개 2,228곳, 2026-12-26 에 열려 있던 PR #566 ~ #571 이 모두 끝난 뒤에 시작), 사용자의 말을 옮긴 기록에서도 경로만 바꾸고 나머지 글자는 그대로 두기(예외 하나 — E5.said.md 와 R5.said.md 의 말 U-49f95ded 는 경로도 그대로 둔다)
  - 안 한다: git 이력 다시 쓰기, 비공개 시험용 레포의 경로 바꾸기, 앞으로 만드는 상태 파일의 경로 고치기(앞 에픽이 한다)
- 의존: E2
- 브랜치: fix/plan-relative-paths, docs/repo-relative-paths
- 묶음: E3.md
- 경로 예약: docs/archive/, docs/superpowers/intent/, docs/superpowers/interview/, docs/superpowers/plans/, docs/superpowers/roadmaps/, docs/superpowers/specs/, plugins/quality-gates/tests/test_verdict_vocabulary.sh, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/skills/context-build/SKILL.md, plugins/spec-distill/skills/intent-sync/SKILL.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/references/brief-handoff.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/references/user-words.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/deferrals.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/single-roadmap.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-23 · 처음 로드맵
- 원문:
  - 「리더로 — 로드맵 PR 머지까지」

### 2026-12-23 · E1 의 PR 을 둘로 나눠 둘째 브랜치를 더하고 새 파일 셋을 경로 예약에 더한다 — 미룬 것 정하기를 먼저, 하나짜리 일의 리더 길을 뒤에 머지한다. 범위 · 의존은 그대로
- 바뀜: 바뀐 에픽 E1 「둘로」
- 원문:
  - 「둘로」

### 2026-12-25 · 미룸 답 「spec 하나짜리 길 실제로 끝까지 해 보기」 → E2 · 새 에픽 「이미 커밋된 절대 경로 바꾸기」 → E3
- 바뀜: 새 에픽 E2 · E3 「그래 넣어」 · 「이미 있는 것도 바꾸기」 · 「둘 다 더하고 머지까지 (Recommended)」
- 원문:
  - 「그래 넣어」
  - 「이미 있는 것도 바꾸기」
  - 「둘 다 더하고 머지까지 (Recommended)」

### 2026-12-25 · E3 범위에 사용자의 말을 옮긴 기록 안의 경로도 바꾸는 것을 더한다
- 바뀜: 바뀐 에픽 E3 「그래」
- 원문:
  - 「그래」

### 2026-12-26 · E3 에 새로 생기는 것 막기를 더해 PR 을 둘로 나누고, 브랜치와 경로 예약을 설계에 맞춘다
- 바뀜: 바뀐 에픽 E3 「2」 · 「고친다 — 새 말씀도 경로만 바꾸기」 · 「이 말씀만 경로 남기기」 · 「아홉 곳 모두 넣기 (Recommended)」
- 원문:
  - 「2」
  - 「고친다 — 새 말씀도 경로만 바꾸기」
  - 「이 말씀만 경로 남기기」
  - 「아홉 곳 모두 넣기 (Recommended)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- 없음
