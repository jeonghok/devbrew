# brief 넘김 지시

넘김 줄이 가리킨 절 하나만 읽고 그 지시를 따른다. 이 파일의 `${CLAUDE_PLUGIN_ROOT}` 는 넘김 줄이 알려 준 플러그인 절대경로로 읽는다.

## brainstorming 지시

- confirmed 항목은 근거 있으면 보고 후 재결정 가능, 임의 변경은 금지.
- brief 의 §2 확정 항목뿐 아니라 §3 열린 질문 · §4 조사 · §5 위험을 번호째 설계의 입력으로 읽는다 — 압축 요약에 기대지 말고 첨부한 brief 를 다시 읽는다.
- 설계문서에 ## 번호 대조 표(칸: 번호 · 반영/기각 · 자리 또는 이유)를 두어 brief 의 모든 번호와 brief frontmatter audit_file(같은 폴더) §6 의 S 번호를 싣고, 설계문서 frontmatter source_intent 에 이 brief 의 레포 루트 기준 상대경로를 적는다.
- 설계문서의 수용 기준은 ## Acceptance Criteria 아래 AC1 · AC2 … 처럼 번호를 단다.
- 설계의 규칙은 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」로 쓰고 정석 흐름(설계 → 계획 → 구현)의 의도는 지킨다.
- 설계문서에 ## 있는 것 검토 절(맞는 있는 것이 있으면 그 위에서 만드는 것이 기본이다 — 찾아본 후보를 이름으로 먼저 적고, 직접 만들려면 그 후보에 대한 구체 이유를 적어 사용자 승인을 받는다. 레포 밖 것은 후보와 차이를 보여 사용자가 승인한 뒤에만 쓴다. 적는 법은 ${CLAUDE_PLUGIN_ROOT}/references/existing-first.md 를 읽어 따른다)과 ## 상류 · 하류 연계 절(이 일이 받는 곳 · 넘기는 곳 · 되돌아오는 길 · 같은 상태를 읽는 다른 표면)을 두고, 경로 · 테스트 명령 · 기본 브랜치 · 브랜치 이름 · 모델 같은 레포 전용 값은 박지 말고 도출하거나 레포 설정에서 읽게 설계한다.
- 이 brief 의 설계는 설계문서를 쓰는 크기다 — 질문을 건너뛰어도 설계문서를 쓰고 spec-review 를 거친다.
- brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.
- 설계문서를 쓰고 커밋한 뒤, brainstorming 의 설계문서 점검(builder check)과 그 질문을 마치고 문서를 승인받는 자리에서 그 설계문서 경로 뒤에 --bundle 과 source_intent 에 적은 것과 같은 상대경로를 붙여 Skill spec-distill:spec-review 를 부른다.
- superpowers:writing-plans 는 spec-review 의 승인 게이트에서 진행이 선택된 뒤에만 부른다.
- spec-review 가 게이트 없이 끝나면 brainstorming 의 문서 승인 자리로 돌아간다.
- writing-plans 가 계획을 쓴 뒤 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --plan 에 설계문서와 계획 경로를 넘겨 돌리고, 계획에 없는 AC 는 계획에 더한다.
- superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.
- 하위 agent 를 띄울 때마다 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/model_tier.py tier 뒤에 등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 --leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다).
- 기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 옮겼을 때만 고른 등급과 이유를 한 줄 알린다.
- 가벼운 등급은 사람이 명시한 일에만 쓴다.
- 등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. 모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.
- 고른 실행 방식의 마지막 전체 리뷰에 설계문서 ## Acceptance Criteria 의 AC 목록을 싣고, 리뷰가 AC 마다 한 줄씩 AC1: 구현됨 — 근거 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 해 그 보고를 git 이 추적하지 않는 파일에 적는다. 그 리뷰가 설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻게 한다.
- 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 ## 미룸 표(항목 · 이유 · 받는 곳)에 올리고, PR 을 만들기 전에 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --impl 에 설계문서와 보고 파일 경로를 넘겨 돌려 경고를 사용자에게 보인다. 받는 곳 칸에는 로드맵이 있으면 같은 로드맵의 에픽 번호나 #<번호>(GitHub 이슈)를 적고, 정하지 못했으면 없음으로 적는다(리더가 머지 준비 전에 사용자에게 묻는다). 로드맵이 없으면 #<번호> 만 받는 곳으로 센다.
- 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.

## 공통 지시

- confirmed 항목은 근거 있으면 보고 후 재결정 가능, 임의 변경은 금지.
- brief 의 §2 확정 항목뿐 아니라 §3 열린 질문 · §4 조사 · §5 위험을 번호째 입력으로 읽는다 — 압축 요약에 기대지 말고 첨부한 brief 를 다시 읽는다.
- brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.
