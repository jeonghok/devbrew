---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.md
---

# skill 크기와 자동 압축 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 원칙과 압축 알림 훅
- 의도: skill 의 크기와 자동 압축을 devbrew 의 원칙으로 세우고, 압축으로 본문이 빠져도 하던 일의 진행 파일을 모델이 알게 한다
- 범위:
  - 한다: CLAUDE.md 원칙 한 줄 · docs/plugin-authoring.md 에 지키는 법(20,000자 · 업무 단위 · 갈래 기준 · 압축 뒤 할 일의 자리) · spec-distill 과 quality-gates 의 압축 직후 훅 · 훅이 없음을 확인하는 테스트 넷 고치기 · 실제로 압축을 일으켜 확인하는 방법과 그 방법으로 훅 확인하기 · 원칙을 옮길 로드맵과 plugins/ 전체를 고칠 로드맵에 알리기
  - 안 한다: skill 의 글 나누기 · 크기를 테스트로 막기 · 이 훅 말고 다른 훅
- 의존: 없음
- 브랜치: feature/compaction-notice-hook
- 묶음: E1.md
- 경로 예약: CLAUDE.md, docs/plugin-authoring.md, plugins/spec-distill/hooks/, plugins/quality-gates/hooks/, plugins/spec-distill/scripts/devbrew-python.sh, plugins/quality-gates/scripts/devbrew-python.sh, plugins/spec-distill/dependencies.md, plugins/quality-gates/dependencies.md, plugins/spec-distill/tests/test_brief_review_meta.sh, plugins/quality-gates/tests/test_no_write_matcher_hooks.sh, plugins/quality-gates/tests/test_runtime_contract_invariance.sh, shared/tests/test_python_floor.sh, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json

### E2 — artifact-critique
- 의도: quality-gates 의 artifact-critique 가 도중에 압축돼도 끝까지 간다
- 범위:
  - 한다: artifact-critique 다시 재기 · 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 파일은 하나로 두고 압축된 뒤에 할 일과 뒤쪽 안전 규칙을 맨 앞에 적기 · 비평이 끝났다는 표시를 남겨 압축 알림 훅이 읽게 하기 · E1 이 넘긴 압축 확인 도구 · 저술 가이드 · 훅의 빈틈 메우기 · 전후를 실제 압축으로 견주기 · 글의 자리를 옛 전제로 확인하는 테스트 고치기 · 비평자 쪽이 원인인 재시도는 비평자부터 다시 돌게 고치기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기
  - 안 한다: 막힘 — 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E4, feature/codex-dispatch-check, feature/codex-doc-reviews 머지가 나올 때까지 시작하지 않는다 · E5 의 첫째 PR 과 동시에 고치기(quality-gates 는 하나씩 한다) · artifact-critique 의 루프 절 옮기기 · project-init(정비 로드맵이 통째로 제거한다) · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다)
- 의존: E1
- 브랜치: feature/small-skill-compaction
- 묶음: E2.md
- 경로 예약: 없음

### E3 — 앞단 skill 셋
- 의도: 의도 맞추기 · 컨텍스트 쌓기 · 로드맵 잡기가 도중에 압축되거나 끊겨도 다음 단계로 넘어간다
- 범위:
  - 한다: PR 둘로 나누기(첫째 context-build 와 압축 알림, 둘째 intent-sync 와 roadmap-draft. 둘째는 첫째가 머지된 뒤) · 셋을 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 본문에는 흐름만 두고 남는 글을 업무 단위의 파일로 옮기기(context-build · finishing.md) · intent-sync 와 roadmap-draft 는 줄이기만 하기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 끊기는 곳 둘 고치기(컨텍스트 쌓기의 마무리 도중 · 의도 맞추기의 넘김 목록) · 끝난 일을 상태 파일에 적어 가르기 · 의도 맞추기와 로드맵 잡기, 지휘자로 넘기는 하나짜리 일도 압축 알림에 넣기 · 다음 단계로 넘기는 경로를 레포 상대경로로 바꾸기 · 셋을 실제 압축으로 전후 견주기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기
  - 안 한다: 막힘 — 첫째 PR 은 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E6 마지막 PR(feature/stale-front-stage-text) 머지가, 둘째 PR 은 거기에 더해 이 에픽의 첫째 PR 과 feature/team-layout-default 머지가 나올 때까지 시작하지 않는다(계획은 먼저 쓴다) · E4 · E6 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 문서 리뷰 엔진 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다)
- 의존: E1
- 브랜치: feature/front-stage-compaction, feature/intent-roadmap-compaction
- 묶음: E3.md
- 경로 예약: 없음

### E4 — 문서 리뷰 skill 둘
- 의도: 설계문서와 결과물의 리뷰가 라운드 도중에 압축되거나 끊겨도 하던 라운드를 잇는다
- 범위:
  - 한다: PR 둘로 나누기(첫째 reviewing-brief 와 두 skill 이 함께 쓰는 엔진, 둘째 spec-review. 둘째는 첫째가 머지된 뒤) · spec-review 와 reviewing-brief 를 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 둘에 겹치는 설명 합치기 · 본문에는 흐름만 두고 남는 글을 업무 단위의 파일로 옮기기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 다시 들어올 때 하던 라운드를 잇게 고치기 · 둘을 실제 압축으로 전후 견주기 · spec-review 의 「컨텍스트 쌓기 다시 열기」 가 넘길 것과 끝난 일의 처리 정하기 · spec-review 가 지휘자에게 넘기는 경로를 레포 상대경로로 바꾸기 · 설계 승인을 기다리는 동안에도 압축 알림을 내기 · 설계 승인에서 바로 지휘자로 넘긴 하나짜리 일을 압축 알림에 넣기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기
  - 안 한다: 막힘 — 첫째 PR 은 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E6 마지막 PR(feature/stale-front-stage-text) 머지가, 둘째 PR 은 거기에 더해 이 에픽의 첫째 PR 과 E3 의 두 PR 머지가 나올 때까지 시작하지 않는다 · E3 · E6 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 리뷰어 · 상한 · 판정 기준 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다)
- 의존: E1
- 브랜치: feature/doc-review-compaction, feature/spec-review-compaction
- 묶음: E4.md
- 경로 예약: 없음

### E5 — quality-pipeline 줄이고 나누기
- 의도: 품질 리뷰가 도중에 압축돼도 남은 단계를 잃지 않는다
- 범위:
  - 한다: PR 둘로 나누기(첫째 quality-pipeline, 둘째 qg-review.md. 서로 기다리지 않는다) · quality-pipeline 을 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 본문에는 흐름만 두고 남는 글을 업무 단위의 단계 파일로 옮기기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 판정 뒤 게시 전에 압축되면 게시가 남았다고 알리기 · qg-review.md 줄이고 나누기 · 실제 압축으로 전후 견주고 거기서 드러난 것만 고치기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기
  - 안 한다: 막힘 — 둘째 PR 은 feature/team-layout-default 머지가 나올 때까지 시작하지 않는다(첫째 PR 은 시작했다) · 첫째 PR 을 E2 와, 둘째 PR 을 E3 · E4 · E6 과 동시에 고치기(같은 플러그인은 하나씩 한다) · 끝난 리뷰를 이어 쓰는 장치 만들기(모델과 자동 압축에 맡긴다) · 탐지 리뷰어 교체와 남은 기능의 처분(qg 다시 짜기 로드맵의 E5 가 이 에픽 뒤에 한다) · 판정 기준 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다. 첫째 PR 은 feature/cloud-session-handoff-e1 과 feature/standard-terms-output 을 기다리지 않고, 뒤에 머지하는 쪽이 합친다)
- 의존: E1
- 브랜치: feature/quality-pipeline-compaction, feature/qg-review-split
- 묶음: E5.md
- 경로 예약: plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/skills/quality-pipeline/references/, plugins/quality-gates/references/e2e.md, plugins/quality-gates/references/codex-review.md, plugins/quality-gates/scripts/run_verdict.sh, plugins/quality-gates/scripts/run_cleanup.sh, plugins/quality-gates/scripts/run_start.sh, plugins/quality-gates/scripts/run_record.sh, plugins/quality-gates/scripts/run_publish.sh, plugins/quality-gates/scripts/reviewer_models.sh, plugins/quality-gates/scripts/review_slots.sh, plugins/quality-gates/scripts/differential_axis.sh, plugins/quality-gates/scripts/session_progress.py, plugins/quality-gates/scripts/check-review-scope.sh, plugins/quality-gates/scripts/review-diff.sh, plugins/quality-gates/agents/security-reviewer.md, plugins/quality-gates/hooks/session-progress-notice.py, plugins/quality-gates/README.md, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/tests/, plugins/spec-distill/tests/test_stage_words.sh, plugins/spec-distill/tests/test_qg_review_reference.sh, shared/tests/model-tier-sites.tsv, shared/tests/test_model_tier_sites.sh, shared/tests/test_plugin_root_no_cwd_fallback.sh, shared/tests/test_codex_rounds.py, docs/plugin-authoring.md, docs/removed-tests.md

### E6 — 지휘 참고 파일
- 의도: 지휘 도중 압축돼도 하던 일에 필요한 글만 다시 읽어 이어 간다
- 범위:
  - 한다: team-files.md 와 conductor-dispatch.md 를 다시 재고 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 그래도 넘으면 업무 단위로 나누기 · 그 파일을 가리키는 자리와 글을 확인하는 테스트 옮기기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기
  - 안 한다: 막힘 — 화면 로드맵(2026-12-06-artifact-dashboard-brief) E2 의 PR 둘(feature/herdr-required-entry · feature/herdr-worker-cleanup)과 feature/team-layout-default 머지가 나올 때까지 시작하지 않는다 · E3 · E4 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 기준 안에 있는 epic-conductor 본문 · 형식 정본의 규칙 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다)
- 의존: E1
- 브랜치: feature/conducting-reference-split
- 묶음: E6.md
- 경로 예약: 없음

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-23 · 처음 로드맵
- 원문:
  - 「승인」

### 2026-12-24 · E2 에서 project-init 을 빼고, E2–E6 을 먼저 줄이고 나누는 순서로 바꾸고, 정비 로드맵의 머지를 기다리고, 두 줄로 나란히 고치고, E5 에서 이어 쓰는 장치를 뺀다(D15 · D28 을 따르지 않고 OQ16 을 닫는다 · K29 의 예외도 두지 않는다)
- 바뀜: 바뀐 에픽 E2 · E3 · E4 · E5 · E6 「1~4를 추천대로」 · 「애매한게 이렇게 까지 필요한가」 · 「모델이 알아서 그리고 auto compact 가 알아서 하는거 아니야? 이미」 · 「거기를 벤치마크 해야해」 · 「그리고 스킬이 너무 쓸대 없는거나 방대하거나 한거일수도 있고」 · 「그래」 · 「이대로 다시 나눈다」
- 원문:
  - 「1~4를 추천대로」
  - 「애매한게 이렇게 까지 필요한가」
  - 「모델이 알아서 그리고 auto compact 가 알아서 하는거 아니야? 이미」
  - 「거기를 벤치마크 해야해」
  - 「그리고 스킬이 너무 쓸대 없는거나 방대하거나 한거일수도 있고」
  - 「그래」
  - 「이대로 다시 나눈다」

### 2026-12-25 · 승인된 설계(E2 · E3 · E5 · E6)에 맞춰 E3 과 E5 를 PR 둘로 하고, 기다리는 머지를 다시 적고, 20,000자를 권장으로 바꾸고, E3 이 남긴 일을 E4 에 적는다
- 바뀜: 바뀐 에픽 E2 · E3 · E4 · E5 · E6 「둘로 나누기 (Recommended)」 · 「E9는 기다리지 않기 (Recommended)」 · 「20000자는 권장인거로 하자」 · 「그리고 스킬 서로 잘 호출 되는지도 봐줘」 · 「앞으로」 · 「이대로 다시 나눈다」
- 원문:
  - 「둘로 나누기 (Recommended)」
  - 「E9는 기다리지 않기 (Recommended)」
  - 「20000자는 권장인거로 하자」
  - 「그리고 스킬 서로 잘 호출 되는지도 봐줘」
  - 「앞으로」
  - 「이대로 다시 나눈다」

### 2026-12-28 · 머지된 것을 기다린다는 글을 빼고, E4 를 승인된 설계대로 PR 둘로 하고, 설계 승인을 기다리는 동안의 압축 알림을 E4 에 더하고, E5 첫째 PR 의 경로 예약을 적는다
- 바뀜: 바뀐 에픽 E3 · E4 · E5 · E6 「이대로 다시 나눈다 (Recommended)」
- 원문:
  - 「이대로 다시 나눈다 (Recommended)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 압축 뒤 모델이 단계 파일을 다시 읽는다고 본다. 가장 잘된 선례인 지휘자도 압축 구간 126 가운데 10 에서는 지시서도 본문도 다시 읽지 않았다(그 구간이 단계를 빠뜨렸는지는 재지 않았다). 본문이 「압축 뒤 진행 파일을 확인하고 지금 단계의 파일을 다시 읽으라」 고 말해야 한다. 훅은 진행 파일의 경로와 종류만 알리고, 무엇을 이을지는 모델이 정한다 ⟨S29⟩ — RC36 [RC36 → OQ14]
- K2 — 위험 — 숨은 가정: 본문이 기준 안이면 압축 뒤 남는다고 본다. 재개한 세션의 압축에서는 5,000자짜리도 돌아오지 않았다. 훅이 이 경우를 맡는다 — RC53 [RC53 → OQ11]
- K3 — 위험 — 숨은 가정: 마지막으로 부른 skill 이 도는 skill 이라고 본다. reviewing-brief 를 부른 뒤의 압축은 도는 일이 그것인지 그것을 부른 context-build 인지 부른 차례만으로 갈리지 않는다 — RC78 [RC78 → OQ15]
- K4 — 위험 — 숨은 가정: qg 결과 폴더가 있으면 quality-pipeline 이 돈다고 본다. artifact-critique 도 같은 세션 폴더를 만든다 — RC81 [RC81 → OQ15]
- K5 — 위험 — 숨은 가정: 리뷰 결과는 검사받는 코드가 돌기 전의 값이라고 본다. 리뷰어들이 리뷰 도중 레포의 테스트와 스크립트를 돌린다. 처음에는 검사받는 코드가 기록을 고치지 못하게 설계하기로 했고 ⟨S6⟩, 뒤에 리뷰어가 돌린 코드가 기록을 고쳤을 가능성만 받아들였다 ⟨S24⟩. 기록을 보호하라는 요구 자체는 남아 있다 — RC75 [RC75 → OQ16 · OQ18]
- K6 — 위험 — 숨은 가정: 파일의 글자 수를 재면 된다고 본다. 한도는 플러그인 경로가 치환되고 인자가 붙은 글에 걸리고, 늘어나는 몫은 설치 경로 길이에 따라 다르다. 세 skill 에서 682~2,260자가 늘었다 — RC29 [RC29 → OQ2]
- K7 — 위험 — 숨은 가정: 모델이 skill 을 다시 부를 수 있다고 본다. project-init 은 모델이 부를 수 없게 돼 있고 진행 파일도 없어, 본문이 빠진 경우의 되찾기와 확인에서 뺐다 ⟨S32⟩ — RC43 [RC43 → OQ15]
- K8 — 위험 — 실패 양식: 이어 가는 사이 커밋이나 작업 트리가 바뀌면 옛 리뷰가 새 코드의 판정이 된다. 판정 줄의 커밋은 판정할 때의 HEAD 이고 리뷰한 커밋과 견주지 않는다 — RC80 [RC80 → OQ16]
- K9 — 위험 — 실패 양식: 되찾으려고 다시 부르면 시작 절차가 앞 결과를 먼저 지운다. 이어 갈지를 그 앞에서 정해야 한다 — RC60 [RC60 → OQ16]
- K10 — 위험 — 실패 양식: 차등 테스트가 시작됐다는 표시가 없는 것을 시작 전으로 읽으면, 표시가 지워졌거나 쓰기 전에 압축됐을 때 다시 돌려야 할 결과를 이어 쓴다. 표시가 없으면 다시 도는 쪽이 안전하지만 그때는 앞 실행이 찾은 지적이 말없이 사라진다(맹점 조사의 추론)
- K11 — 위험 — 실패 양식: 압축 훅이 하위 agent 의 압축에서도 돌아 하위 agent 에게 본체의 할 일을 알린다. 훅 입력에 agent_id 가 있으면 가릴 수 있다 — RC77 [RC77 → OQ15]
- K12 — 위험 — 실패 양식: 글을 옮긴 뒤 테스트가 초록이지만 지키는 것이 없다. SKILL.md 만 보고 「이 글이 없다」 를 확인하는 테스트는 글이 파일로 가면 늘 통과한다. 펜스를 SKILL.md 에서 뽑아 돌리는 테스트도 겨냥을 함께 옮겨야 한다 ⟨S16⟩ — RC12 [RC12 → OQ14]
- K13 — 위험 — 실패 양식: 옛 전제를 묶은 테스트가 새 배치를 막는다. artifact-critique 와 intent-sync 의 테스트는 「압축 뒤 앞 5,000토큰만 남는다」 로 글의 자리를 확인한다 — RC67 [RC67 → OQ14]
- K14 — 위험 — 실패 양식: quality-pipeline 에 단계 파일을 가리키는 줄을 더하면 테스트 헬퍼가 실패한다. 지금은 두 절만 안다 — RC69 [RC69 → OQ14]
- K15 — 위험 — 실패 양식: 겹친 설명을 합치다 규칙이 약해진다. superpowers v6.2.0 은 절 하나를 지웠더니 지켜지던 규칙이 측정될 만큼 나빠졌다고 적었다(맹점 조사가 가져온 근거 — 직접 확인하지 않음). 사용자는 합칠 때 규칙을 지키기로 했다 ⟨S16⟩. 합친 자리를 표로 남기고 앞뒤를 견주는 것은 모델이 낸 방법이고, 설계가 다른 방법을 고를 수 있다
- K16 — 위험 — 실패 양식: 여섯은 지금 한도에서 고치기 전에도 본문이 통째로 남아, 고친 판만 확인하면 나눈 효과를 알 수 없다. 고치기 전 판과 견준다 ⟨S11⟩ — RC22 [RC22 → OQ8]
- K17 — 위험 — 실패 양식: 한 브랜치가 절을 옮기는 동안 다른 브랜치가 그 절을 고치면 수정이 새 파일에 옮겨지지 않는다. 2026-12-23 15:16 에 PR #496 은 머지됐고, feature/leader-model-cap(PR #502)이 다섯 SKILL.md 의 모델 줄을, 화면 글 지시를 걷는 로드맵의 E9 가 앞단 셋을 고치고 있었다(RC84). 겹치는 브랜치가 머지된 뒤 고치기로 했다 ⟨S27⟩ — RC47 [RC47 → OQ4]
- K18 — 위험 — 실패 양식: quality-pipeline 을 먼저 나누면 qg 다시 짜기 E5 가 곧 지울 글을 옮기게 될 수 있다. 사용자가 알고 고른 대가다 ⟨S15⟩ — RC45 [RC45 → OQ10]
- K19 — 위험 — 실패 양식: artifact-critique 의 루프 절을 옮기면 2026-11-16 의 사용자 결정(줄이거나 옮기지 않는다)을 뒤집는다. 앞쪽의 진입 글을 옮기는 쪽이 그 결정과 맞는다 — RC41 [RC41 → OQ9]
- K20 — 위험 — 실패 양식: 설치본의 단계 파일을 읽을 때 권한 질문이 뜰 수 있다. 최근 9일 플러그인 폴더 읽기 804번에서는 거부가 없었다. 이 컴퓨터 한 대의 값이라 설치본에서 한 번 더 본다 ⟨S16⟩ — RC51 [RC51 → 없음]
- K21 — 위험 — 실패 양식: 커밋과 작업 트리가 그대로인데 비교 기준만 바뀌어, 서로 다른 변경 범위를 본 리뷰와 테스트가 한 판정에 섞인다. 기본 브랜치에 새 커밋이 쌓이는 것만으로는 바뀌지 않고, 이 브랜치의 앞 커밋이 기본 브랜치에 들어가거나 기본 브랜치가 다른 브랜치로 바뀔 때 바뀐다. 비교 기준까지 같을 때만 잇는다 ⟨S30⟩ — RC86 [RC86 → OQ16 · OQ18]
- K22 — 위험 — 실패 양식: 컨텍스트 쌓기의 마무리 도중 끊기면 다시 불러도 이미 끝난 일이라며 거절해 이을 수 없다 — RC33 [RC33 → OQ7]
- K23 — 위험 — 실패 양식: 문서 리뷰 도중 끊긴 뒤 다시 들어가면 하던 라운드를 잇지 않고 새 라운드를 열어 재리뷰 횟수를 쓴다 — RC34 [RC34 → OQ7]
- K24 — 위험 — 실패 양식: 의도 맞추기 도중 압축되면 뒤로 넘길 결정과 메모가 파일에 없어 사라진다 — RC35 [RC35 → OQ7]
- K25 — 위험 — 실패 양식: 훅을 더하면 훅이 없음을 확인하는 테스트 셋(spec-distill 하나 · quality-gates 둘)이 실패한다. 앞 결정을 이 훅 하나에만 바꾸므로 ⟨S33⟩, 다른 훅까지 막던 힘을 잃지 않게 고쳐야 한다. 어떻게 고칠지는 설계가 정한다 — RC87 [RC87 → OQ11]
- K26 — 위험 — 숨은 가정: 이번 훅은 앞서 기각된 이유를 피한다고 본다. 2026-09 의 설계는 압축 직후 훅을, 진행을 요청하지 않은 세션에도 다음 단계 지시가 도착한다는 이유로 기각했다. 이번 훅은 진행 파일만 알리고 없으면 조용하기로 했다 ⟨S33⟩. 그래도 그만두기로 한 일의 진행 파일이 남아 있으면 그것을 알릴 수 있다 — RC16 [RC16 → OQ11]
- K27 — 위험 — 실패 양식: E6 이 plugins/ 전체의 말투를 고치는 때가 나누는 도중과 겹치면, 고친 글이 옮겨진 파일에 실리지 않는다. E6 이 나뉜 파일 위에서 하도록 그쪽에 알린다 ⟨S34⟩ — RC88 [RC88 → OQ4]
- K28 — 위험 — 실패 양식: PR 본문의 요구사항이 바뀌었는데 옛 요구사항으로 끝낸 리뷰를 이어 쓴다. 요구사항도 같을 때만 잇는다 ⟨S36⟩ — RC89 [RC89 → OQ16 · OQ18]
- K29 — 위험 — 실패 양식: 지휘자가 보낸 qg 담당자가 도중에 압축되면 「두 번 부르지 않는다」 는 지시 때문에 이어 가지 못한다. 이어 가기 위한 호출만 예외로 둔다 ⟨S37⟩. 담당자가 하위 agent 일 때 훅을 하위 agent 에서 끄면(K11) 담당자는 알림도 받지 못한다 — 이 부분은 모델 추론이고 설계가 함께 정한다 — RC90 [RC90 → OQ16]
- K30 — 위험 — 실패 양식: 훅을 더하면 K25 의 셋 말고도 공유 테스트 하나가 실패한다. 레포 전체의 훅 명령 수를 1 로 고정해 두었다. 사용자에게는 셋이라고 물었으므로 ⟨S33⟩ 함께 고칠 테스트는 넷이 된다 — RC91 [RC91 → OQ11]
