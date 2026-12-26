---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-26-false-failing-tests-brief-context.md
---

# 헛실패 테스트 고치기 — Context Brief — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 헛실패 테스트 고치기
- 의도: 컴퓨터가 바쁘거나 git 이 배경에서 객체를 묶어도 상태줄의 내용을 보는 확인과 git 객체 파일을 치우는 확인이 헛실패하지 않는다
- 범위:
  - 한다: 이슈 #533 · #529 의 테스트와 같은 약점이 있는 테스트 고치기
  - 안 한다: 상태줄 명령의 3초 제한 바꾸기 · 걸린 시간을 재는 확인을 느슨하게 하기 · 전체 테스트 시간 줄이기(#405)
- 의존: 없음
- 브랜치: feature/false-failing-tests-e1
- 묶음: E1.md
- 경로 예약: plugins/spec-distill/tests/test_workspace_invariance.sh,plugins/spec-distill/tests/test_control_plane.sh,plugins/spec-distill/tests/test_default_branch.sh,plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh,plugins/spec-distill/tests/test_team_write.sh,plugins/spec-distill/tests/fixtures/team_repo.sh,plugins/quality-gates/tests/test_compute_test_scope_candidates.sh,shared/tests/test_reclaim.py

## 지휘 절차

이 로드맵은 리더가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-26-false-failing-tests-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 리더 없이 진행하려면 리더를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 리더 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 승인한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 리더가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-26 · 처음 로드맵
- 원문:
  - 「확정하고 이어서 리더 — 로드맵 PR 머지까지」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정 | 실제 실패도 상태줄이 부르는 git 이 느려져서 났다고 본다. 재현은 git 만 0.6초씩 늦춘 것이고, 바쁜 컴퓨터에서 나는 실패를 직접 보지는 않았다 — RC1 (plugins/spec-distill/scripts/control_plane.py#STATUSLINE_BUDGET) [RC1 → OQ1]
- K2 — 위험 — 숨은 가정 | `test_team_write.sh` 의 실패도 `17` 폴더 때문에 묶인 것이라고 본다. 묶는 조건은 작은 레포에서 재 확인했고, 실패한 그 실행에서 묶음 파일이 생겼는지는 보지 않았다 — RC4 (plugins/spec-distill/tests/test_team_write.sh#miss_obj) [RC4 → OQ2]
- K3 — 위험 — 실패 양식 | `test_control_plane.sh` 에는 내용을 보는 확인과 시간을 재는 확인이 섞여 있다. 한꺼번에 제한을 늘리면 시간 초과를 보는 확인이 아무것도 지키지 못한다 — RC2 (plugins/spec-distill/tests/test_control_plane.sh#sl) [RC2 → OQ1]
- K4 — 위험 — 실패 양식 | 없어야 하는 글만 보는 확인은 시간 초과가 나도 통과한다. `test_status_split_brief_without_roadmap.sh` 는 시간 초과 속에서 17개 모두 통과했다. `test_control_plane.sh` 의 일부 변이 확인도 같다 — 글이 없거나 계산 횟수가 그대로면 「변이 잡힘」 으로 센다(392 · 395 · 403 · 628행). 이 확인들도 늘린 제한으로 돌려야 한다 — RC3 (plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh#cp_line) [RC3 → OQ3]
- K5 — 위험 — 실패 양식 | 걸린 시간을 재는 확인은 고치지 않으므로 바쁠 때 여전히 실패할 수 있다(`test_control_plane.sh` 의 `within …` · `test_default_branch.sh` 의 4.5초)
