---
type: roadmap
source_brief: docs/superpowers/intent/2026-11-29-obvious-tradeoff-text-brief-context.md
---

# 사람에게 쓰는 글의 낡은 틀 걷어내기 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 공통 지침의 자리
- 의도: 공통 지침을 원본 파일 하나에 두고 SKILL.md 의 사전 검사 줄이 불러오게 해, 뒤 에픽이 지침을 한 파일에서 고치게 한다
- 범위: 한다: 원본 파일 하나를 사전 검사 줄이 불러오게 하기, SKILL.md 11곳의 사본과 사본이 같은지 보는 검사 걷기, 사전 검사 줄이 없는 reviewing-brief 다루기, 사전 검사 스크립트가 종료 코드를 늘 0 으로 내는 성질 지키기, 압축 뒤에도 지침이 남는지 확인하기, 셸 실행을 꺼 둔 환경에서는 지침이 실리지 않는다는 것을 README 전제 조건에 밝히기, devbrew skill 을 쓰지 않는 대화까지 닿게 할지 다시 보기 / 안 한다: 지침 문장의 내용 고치기(뒤 에픽이 한다), 출력 스타일 강제, 플러그인 루트의 CLAUDE.md 에 담기
- 의존: 없음
- 브랜치: feature/guideline-single-source
- 묶음: E1.md
- 경로 예약: shared/style/, shared/entry/, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/scripts/entry_preflight.py, plugins/quality-gates/scripts/entry_preflight.py, plugins/plugin-audit/scripts/entry_preflight.py, plugins/project-init/scripts/entry_preflight.py, shared/tests/plain_language_block.py, shared/tests/test_plain_language_block.sh, shared/tests/test_entry_preflight.sh, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/plugin-audit/README.md, plugins/project-init/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json

### E2 — 선택지 설명과 추천 표시
- 의도: 선택지 설명을 틀에 맞추게 하던 의무 · 표시 규칙 · 검사를 걷어, 모델이 그 자리에서 선택지의 뜻과 고르면 일어날 일을 쓰게 한다
- 범위: 한다: 얻음 · 내줌 꼴 의무와 그 검사 지우기, 추천 표시 규칙 · 질문 자리 목록 · 검사 · 추천을 표시하게 하는 문장 · 꼬리를 떼어 읽으라는 문장 지우기, 추천 쪽만 좋게 쓰지 않는다는 문장 넣기, skill 글에 박힌 선택지 설명 149개 가운데 남길 것의 기준(시스템이 하는 일을 적은 설명 · 다음 단계가 읽는 라벨 · 이 질문에서는 권하지 않는다는 문장 23자리)을 설계에 적고 그 기준대로 걷기, 지울 테스트는 레포 테스트 기준대로 표를 보여 승인받기, 질문 글을 짓는 스크립트 둘 고치기, steelman 질문의 설명을 그때의 내용으로 쓰게 하기, 측정 기준의 글자 비율 항목 지우기, 바뀐 질문 미리 보이기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 고를 근거를 싣는 자리 정하기(E3), 스크립트가 글자로 읽는 라벨과 기록 줄 바꾸기, 걷어낸 자리에 새 검사 · 고정 문구 · 표를 넣어 모델의 말을 잡기
- 의존: E1
- 브랜치: feature/choice-description-cleanup
- 묶음: E2.md
- 경로 예약: shared/style/plain-language.md, shared/docreview/scripts/docreview_ask.py, plugins/spec-distill/scripts/seed_edit_screen.py, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/references/, plugins/spec-distill/agents/relay-checker.md, tools/plain-language/, shared/tests/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, plugins/plugin-audit/tests/, plugins/project-init/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json

### E3 — 공통 글쓰기 규칙 걷기
- 의도: 모델이 사용자에게 말하는 방식을 플러그인이 정하지 않고 Claude Code 기본 지침에 맡기도록, 공통 글쓰기 규칙과 그것을 싣는 장치를 걷는다
- 범위: 한다: 공통 글쓰기 규칙 파일(「사람에게 쓰는 글」)을 걷기 — 남길 줄이 있는지(이 레포 안쪽 번호와 용어를 풀어 쓴다는 한 줄이 후보)는 설계에서 사용자가 정한다, 사전 검사 스크립트에서 그 파일을 싣는 부분만 떼기(시작 검사 줄과 꺼 둔 기능 알림은 그대로 둔다), 그 규칙을 가리키는 문장과 그 규칙을 글자로 무는 테스트 걷기, CLAUDE.md 와 플러그인 작성 안내에서 「공통 지침을 따르라 · 불러오라」 는 규칙을 걷고 새 방향을 한 줄로 적기(화면 글 지시 · 고정 문구 · 그것을 무는 테스트를 새로 더하지 않는다), README 의 전제 조건 문장 고치기 / 안 한다: 걷어낸 자리에 새 지침 문장이나 장치 넣기, 고를 근거를 싣는 자리를 정하는 지침 만들기(2026-12-09 에 접었다), skill 본문의 화면 글 지시 걷기(E4 · E8 – E11)
- 의존: E2, E5
- 브랜치: feature/drop-writing-guideline
- 묶음: E3.md
- 경로 예약: shared/style/, shared/entry/, plugins/spec-distill/scripts/entry_preflight.py, plugins/quality-gates/scripts/entry_preflight.py, plugins/project-init/scripts/entry_preflight.py, plugins/spec-distill/references/plain-language.md, plugins/quality-gates/references/plain-language.md, plugins/project-init/references/plain-language.md, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/quality-gates/references/, plugins/project-init/skills/, shared/tests/, CLAUDE.md, docs/plugin-authoring.md, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/project-init/README.md, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json

### E4 — 원문 그대로 보이기와 화면 글 줄이기
- 의도: 화면에는 결정에 필요한 것만 정리해 보이고 원문과 기록은 파일에 두게 한다
- 범위: 한다: 옛 모델용 지침을 짚는 네이티브 점검을 skill 폴더에 먼저 돌려 보기, 「그대로 보인다 · 요약 금지 · 하나도 빼지 않는다」 류 지시 307곳에서 남길 것의 기준(사용자의 말을 기록 파일에 남기는 것 · 스크립트가 글자로 읽는 줄 · 꼭 드러내야 하는 짧은 알림)을 설계에 적고 그 기준대로 걷기, 같은 글을 두 번 내라는 지시 · 분량에 상한이 없다는 문장 · 화면과 상태 파일이 같은 꼴인 자리 · 화면을 agent 사이의 통로로 쓰는 자리 고치기, 네이티브 Claude Code 와 겹치는 규칙 대조하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 사용자의 말을 기록 파일에 남기는 것 · 스크립트가 글자로 읽는 줄 · 레포 규칙이 꼭 드러내라고 정한 짧은 알림 걷기, 걷어낸 자리에 새 장치나 표를 넣어 모델의 말을 잡기
- 의존: E1, E2
- 브랜치: feature/screen-text-reduce
- 묶음: E4.md
- 경로 예약: shared/style/plain-language.md, shared/docreview/references/, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/templates/, plugins/quality-gates/agents/, plugins/quality-gates/references/, plugins/plugin-audit/agents/, shared/tests/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, plugins/plugin-audit/tests/, plugins/project-init/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json, plugins/spec-distill/README.md, docs/removed-tests.md, plugins/spec-distill/scripts/

### E5 — 정리된 글
- 의도: 사람에게 보이는 글이 산문보다 정리된 글로 쓰이게 한다
- 범위: 한다: 공통 지침에 정리된 글 문장 넣기(이유를 설명하는 자리는 문장으로 잇는다 포함), seed 의 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓰게 지침과 템플릿 고치기 / 안 한다: 어떤 칸이 있어야 한다는 검사 두기, seed 문법 열기와 seed 스크립트 고치기, brief 를 쓰는 지침과 템플릿 고치기, 스크립트가 글자로 읽는 것 바꾸기
- 의존: E1
- 브랜치: feature/structured-text-guideline
- 묶음: E5.md
- 경로 예약: shared/style/plain-language.md, plugins/spec-distill/scripts/check_seed.py, plugins/spec-distill/scripts/seed_body.py, plugins/spec-distill/scripts/seed_provenance.py, plugins/spec-distill/scripts/seed_edit_screen.py, plugins/spec-distill/scripts/build_seed_inline_blob.py, plugins/spec-distill/templates/, plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/context-build/, plugins/spec-distill/references/compression.md, plugins/spec-distill/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json

### E6 — 문서에 남은 레포 말투 걷기
- 의도: skill 과 참고 문서에 남은 이 레포만의 낱말과 말투를 걷어, 모델이 그 말투를 따라 하지 않게 한다
- 범위: 한다: E3 · E4 · E8 – E11 이 걷고 남은 문서에서 지어낸 낱말(원장 · 공시 · 기계 상태 · 냉독 등)과 이 레포만의 말투를 공식 이름이나 평범한 말로 바꾸기 — 바꿀 말은 설계에서 보이고 사용자가 확인한다, 플러그인이 다른 레포에서 사용자에게 내는 글(스크립트가 화면에 내는 줄 포함)의 지어낸 낱말을 같은 기준으로 한 번 바꾸기, 장단점을 장단점(또는 트레이드오프)으로 부르기, 문서 문장을 글자로 무는 테스트를 그 문장과 함께 정리하기, 있는 레포 규칙 가운데 네이티브 Claude Code 와 겹치는 것 찾기(E4 가 넘긴 일) / 안 한다: 새 문장 · 규칙 · 용어 기준을 문서나 공통 지침에 더하기(2026-12-09 에 접었다 — 걷어내는 일이고 덧붙이는 일이 아니다), 낱말집 · 용어집 · 낱말 표를 플러그인에 두어 모델의 말을 잡기, 용어를 강제하는 검사 만들기, 스크립트가 글자로 읽는 선택지 이름과 기록 줄 바꾸기
- 의존: E2, E3, E4, E5, E8, E9, E10, E11
- 브랜치: feature/standard-terms
- 묶음: E6.md
- 경로 예약: plugins/, shared/, tools/, CLAUDE.md, docs/plugin-authoring.md, docs/philosophy/, docs/testing.md, docs/git-workflow/

### E7 — 낡은 측정 도구 지우기
- 의도: 화면 글이 나아졌는지 확인하지 않기로 해 쓸 곳이 없어진 측정 도구와 테스트를 지운다
- 범위: 한다: tools/plain-language/ 와 옛 문구를 찾던 테스트 지우기, 그 도구를 빌려 쓰던 끄기 안내 테스트를 같은 기준으로 남기기, 실패 · 경고 알림 · 빠진 검사 알림 · 판정 줄 · 꺼 둔 기능 알림 · 동의 질문을 지키는 유일한 확인은 지우지 않고 옮기기, 앞 에픽의 설계문서 미룸 표가 E7 에 넘긴 것을 어떻게 닫았는지 적기 / 안 한다: 화면 글이 나아졌는지 재거나 견주고 결과를 남기기, 남기기로 한 알림이 실제 화면에 나오는지 보기(위험을 받아들인다), 새 측정 도구나 검사 만들기
- 의존: E2, E3, E4, E5, E8, E9, E10, E11
- 브랜치: feature/output-improvement-check
- 묶음: E7.md
- 경로 예약: tools/plain-language/, shared/tests/test_window_phrases.sh, plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh, plugins/spec-distill/tests/test_session_record.py, plugins/spec-distill/tests/test_plain_gate_templates.sh, docs/removed-tests.md

### E8 — 지휘 문서의 화면 글 지시 걷기
- 의도: 지휘 절차 문서가 지휘자의 질문 · 보고 · 옮긴 질문의 글자와 모양을 정하지 않게 한다
- 범위: 한다: 지휘 skill 과 지휘 절차 참고 문서에서 E4 가 걷고 남은 화면 글 지시(미리 적어 둔 질문 문장과 선택지 설명 · 리뷰 결과 글의 틀 · 「첫 줄에 · 앞머리에」 같은 형식 지시 · 멈출 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(옮긴 질문을 원문과 대조하는 agent · agent 수와 모델 등급과 판 차이를 알리는 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기
- 의존: E3, E4
- 브랜치: feature/conductor-text-strip
- 묶음: E8.md
- 경로 예약: plugins/spec-distill/skills/epic-conductor/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/templates/team/, plugins/spec-distill/scripts/, plugins/spec-distill/tests/, shared/tests/, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/spec-distill/README.md, plugins/quality-gates/tests/test_agent_model_mutation.sh, docs/plugin-authoring.md

### E9 — 앞단 skill 의 화면 글 지시 걷기
- 의도: intent-sync · context-build · reviewing-brief 가 질문과 안내의 글자와 모양을 정하지 않게 한다
- 범위: 한다: intent-sync · context-build · reviewing-brief skill 과 그 참고 문서 · 템플릿에서 E4 가 걷고 남은 화면 글 지시(질문 라운드와 게이트의 고정 질문 · 게이트 앞 글의 틀 · steelman 질문의 고정 순서와 표시 · 실패 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(seed 를 산문 문단으로만 쓰게 하는 검사 · 모델이 자기 편집을 스스로 승인하지 않게 하는 질문 · steelman 출력을 그대로 보이는 약속 · 다음 세션에 붙여 넣는 명령 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기
- 의존: E3, E4
- 브랜치: feature/front-stage-text-strip
- 묶음: E9.md
- 경로 예약: plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/context-build/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/templates/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/scripts/, plugins/spec-distill/tests/, shared/tests/, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json

### E10 — 문서 리뷰와 로드맵 skill 의 화면 글 지시 걷기
- 의도: 문서 리뷰 엔진과 spec-review · 로드맵 skill 이 질문과 게이트 글의 글자와 모양을 정하지 않게 한다
- 범위: 한다: spec-review · roadmap-draft · roadmap-status skill 과 문서 리뷰 엔진(shared/docreview)의 문서 · 스크립트에서 E4 가 걷고 남은 화면 글 지시(엔진이 낸 글자를 질문에 그대로 싣는 규칙 · 내부 이름을 사람 말로 바꾸는 표 · 질문 글의 길이 재기와 줄이는 규칙 · 실패 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, reviewing-brief 와 context-build skill 에서 엔진의 질문 재료에 기대던 구절도 함께 고치기, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(리뷰어에게 지적을 쉬운 말로 쓰게 하는 문장 · 모델이 앞 출력의 글자를 다시 읽어 갈래를 가르는 줄 · 테스트 안내 문서의 「글을 무는 확인」 규칙 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기
- 의존: E3, E4, E9
- 브랜치: feature/docreview-text-strip
- 묶음: E10.md
- 경로 예약: plugins/spec-distill/skills/spec-review/, plugins/spec-distill/skills/roadmap-draft/, plugins/spec-distill/skills/roadmap-status/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/skills/context-build/, shared/docreview/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/scripts/, plugins/quality-gates/scripts/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, shared/tests/, docs/testing.md, docs/removed-tests.md, plugins/spec-distill/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json

### E11 — quality-gates 의 화면 글 지시 걷기
- 의도: quality-gates 가 판정 보고 · 질문 · 알림의 글자와 모양을 정하지 않게 한다
- 범위: 한다: quality-gates 의 skill · 참고 문서 · agent 정의 · 스크립트에서 E4 가 걷고 남은 화면 글 지시(빠지거나 실패했을 때 내는 고정 문장 · 「그대로 보인다」 · 질문 틀 · 리뷰어가 쉬운 한 문장을 따로 쓰게 하는 장치)를 걷기 — 걷기 전에 알릴 사실의 목록을 뽑아 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(실행 승인과 낮춘 지적 되올리기 질문의 「추천을 달지 않는다」 · 리뷰어 수와 모델 등급을 알리는 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: project-init 의 화면 글 지시 걷기(사용자가 2026-12-24 에 이 에픽에서 뺐다), 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기
- 의존: E3, E4
- 브랜치: feature/qg-text-strip
- 묶음: E11.md
- 경로 예약: plugins/quality-gates/skills/, plugins/quality-gates/references/, plugins/quality-gates/agents/, plugins/quality-gates/scripts/, plugins/quality-gates/tests/, shared/codex/, shared/adjudication/, shared/tests/, docs/removed-tests.md, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, tools/plain-language/test_measure_output.py

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. `DEVBREW_SPEC_DISTILL_DISABLE=1` 로 꺼 두면 spec-distill 전체(리뷰 · 상태 계산 포함)가 꺼진다 — 지휘자 없이 진행하려면 끄지 말고 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-11-29 · 처음 로드맵
- 원문:
  - 「승인 (권장)」
  - 「우려되는 부분은 미리 표로 만들거나 장치를 통해 간다는건 아니지? 표준 용어 같은 부분 설명이 그런거 같아서 다른곳도 그렇」
  - 「1, 내말은 낫말집이나 그런거로 모델 동작을 잡는거냐 이말이야」

### 2026-12-03 · E3 · E5 경로 예약에 판 올림 파일을 더한다 — 공통 지침 원본 파일을 플러그인 넷이 링크로 싣는다(#368)
- 바뀜: 바뀐 에픽 E3 · E5 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-05 · E4 경로 예약에 파일 셋 · 의존에 E2 를 더하고, E4 가 넘긴 일(네이티브와 겹치는 규칙 찾기)을 E6 범위에 더한다 — E4 설계 승인 뒤
- 바뀜: 바뀐 에픽 E4 · E6 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-05 · E5 의 의도 · 범위 · 넘기는 것을 화면 글 지침으로 좁히고 공통 목표 줄을 사람에게 보이는 글로 좁힌다 — seed 문법 열기 · brief 지침과 E4 가 넘긴 일(스크립트가 짓는 화면 글의 길이와 꼴)은 하지 않는다(E5 설계 승인 뒤)
- 바뀜: 바뀐 에픽 E5 「이대로 다시 나눈다 (권장)」 · 「내가 읽기 보다는 에이전트 입장에서 어떨지 봐줘」 · 「그래 그러자」 · 「고친다 — 로드맵 목표와 기록도 고친다 (권장)」 · 「고친다 — 하지 않는 일로 적는다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」
  - 「내가 읽기 보다는 에이전트 입장에서 어떨지 봐줘」
  - 「그래 그러자」
  - 「고친다 — 로드맵 목표와 기록도 고친다 (권장)」
  - 「고친다 — 하지 않는 일로 적는다 (권장)」

### 2026-12-09 · 방향을 바꾼다 — 모델의 말하기를 정하는 지침과 장치를 걷어내고 Claude Code 기본 지침에 맡긴다: E3 을 공통 글쓰기 규칙 걷기로, E6 을 문서에 남은 레포 말투 걷기로 바꾸고 구역별 걷기 에픽 넷(E8 – E11)을 더한다
- 바뀜: 바뀐 에픽 E3 · E6 · E7 · 새 에픽 E8 · E9 · E10 · E11 「말이 너무 어지러워 뭔가 제약을 가지고 있어? 다 걷어내봐 그리고 장치도 걷어내고 내가 이전에 말했던게 문제이면 그거 전제들 다 걷고」 · 「클로드코드 바닐라 지침으로 간다면 좀더 좋으려나」 · 「좋아 그러면 방향을 다 걷어내는 쪽으로 하고 다른 모든 세션에 이 방향으로 간다고 알려줘 우리가 잘 걷어 냈는데 다시 머지 되어 퍼지면 안되자나 추가로 깃허브 이슈에도 이런거 없는지 보고」 · 「그래 그리고 다시 쓴다는거는 오해가 있을거 같아 다시 덧붙이는거 같자나」 · 「이대로 바꾼다 (권장)」
- 원문:
  - 「말이 너무 어지러워 뭔가 제약을 가지고 있어? 다 걷어내봐 그리고 장치도 걷어내고 내가 이전에 말했던게 문제이면 그거 전제들 다 걷고」
  - 「클로드코드 바닐라 지침으로 간다면 좀더 좋으려나」
  - 「좋아 그러면 방향을 다 걷어내는 쪽으로 하고 다른 모든 세션에 이 방향으로 간다고 알려줘 우리가 잘 걷어 냈는데 다시 머지 되어 퍼지면 안되자나 추가로 깃허브 이슈에도 이런거 없는지 보고」
  - 「그래 그리고 다시 쓴다는거는 오해가 있을거 같아 다시 덧붙이는거 같자나」
  - 「이대로 바꾼다 (권장)」

### 2026-12-22 · E7 범위와 경로 예약에 앞 에픽이 넘긴 손 확인 · 테스트 파일을 더하고, E8 · E11 경로 예약에 조사에서 나온 폴더를 더하고, E8 – E11 이 E4 를 합친 트리로 다시 센 조사 결과를 받는다
- 바뀜: 바뀐 에픽 E7 · E8 · E9 · E10 · E11 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-23 · E8 경로 예약에 파일 셋을 더한다 — 설명서 · 모델 고르기 테스트 · 플러그인 작성 문서(E8 설계 승인 뒤)
- 바뀜: 바뀐 에픽 E8 「승인 — 계획 담당자에게」
- 원문:
  - 「승인 — 계획 담당자에게」

### 2026-12-24 · E11 에서 project-init 을 빼고(그 플러그인을 없애기로 했다), 걷는 글을 읽는 지휘 문서와 spec-distill 의 테스트 · 판 파일, 쉬운 말 측정 도구의 테스트를 경로 예약에 더한다
- 바뀜: 바뀐 에픽 E11 「뺀다 (권장)」
- 원문:
  - 「뺀다 (권장)」

### 2026-12-24 · E10 이 E9 의 뒤에 가게 하고, 엔진의 질문 재료에 기대던 reviewing-brief · context-build 의 구절과 README 를 범위와 경로 예약에 더한다
- 바뀜: 바뀐 에픽 E10 「승인 — 계획 담당자에게」
- 원문:
  - 「승인 — 계획 담당자에게」

### 2026-12-24 · E7 을 낡은 측정 도구를 지우는 일로 줄이고 E6 을 기다리지 않게 한다
- 바뀜: 바뀐 에픽 E6 · E7 「확인 안하기」 · 「그래」 · 「고친다 — 이것도 하지 않는다고 적기」 · 「이대로 다시 나눈다」
- 원문:
  - 「확인 안하기」
  - 「그래」
  - 「고친다 — 이것도 하지 않는다고 적기」
  - 「이대로 다시 나눈다」

### 2026-12-25 · E7 경로 예약에 경고 알림을 보는 확인을 옮겨 받을 테스트를 더한다
- 바뀜: 바뀐 에픽 E7 「옮긴다 (Recommended)」
- 원문:
  - 「옮긴다 (Recommended)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 추천하는 쪽이 쓴 설명은 맞든 틀리든 추천을 따를 확률을 올린다 — 설명 칸에 뜻과 방향을 더하면 추천 쪽 설득력이 커진다 · 대응: 추천 쪽만 좋게 쓰지 않는다(D11 · D14) [RC34 → OQ11]
- K2 — 위험 — 숨은 가정: 고정 문구를 「시스템이 하는 일을 적은 설명」으로 분류해 남기면 계기가 된 steelman 질문의 문장이 그대로 살아남는다 · 대응: 그때의 대안과 버려질 전제를 담아 쓰게 한다(D11) [RC15 → OQ2]
- K3 — 위험 — 숨은 가정: 얻음 칸은 추천의 이유를 질문 창 안에 싣던 자리였다 — 지우면 「고를 근거」가 같은 칸을 다른 이름으로 되살릴 수 있다 · 대응: 설계가 싣는 자리를 정한다 [RC35 → OQ4]
- K4 — 위험 — 숨은 가정: 네이티브 Claude Code 가 이미 한다는 것을 공식 문서로는 확인할 수 없다 — 기본 응답 규칙이 비공개이고 간결함은 기본이 아니다 · 대응: 실제로 돌려 확인하고 판이 바뀔 때 알아채는 수단을 둔다 [RC46 → OQ13]
- K5 — 위험 — 실패 양식: 리뷰 지적이나 하위 agent 보고를 줄여 옮기다 조건이나 선택지가 빠진다 — 옛 측정에서 모델이 줄여 옮긴 리뷰 결정 질문 119개 가운데 19개가 그랬다 · 대응: 줄여 옮길 때 뜻을 지키고 원문은 파일에 둔다(D14) [RC33 → OQ4 · OQ11]
- K6 — 위험 — 실패 양식: 용어를 바꾸거나 글을 줄이는 일이 스크립트가 글자로 읽는 선택지 이름 · 기록 줄에 닿으면 다른 레포에 쌓인 기록을 읽지 못한다 · 대응: 건드리지 않는다(D12 · D14) [RC30 → OQ2 · OQ11]
- K7 — 위험 — 실패 양식: 정리된 글이 짧은 조각 나열로 흐르면 이유와 결과의 연결이 끊긴다 · 대응: 이유를 설명하는 자리는 문장으로 잇는다(D14)
- K8 — 위험 — 실패 양식: 사전 검사 줄의 명령이 실패하면 skill 호출 전체가 끊긴다(공식 문서) · 대응: 지금 사전 검사 스크립트가 종료 코드를 늘 0 으로 내는 성질을 지침을 얹은 뒤에도 지킨다 [RC5 → OQ1]
- K9 — 위험 — 실패 양식: 추천 쪽 단점을 모델이 「없음」으로 판정해 빠뜨리고, 글자 비율을 재던 도구를 지우면 되돌아왔는지 잴 길도 사라진다 · 대응: 확인 수단을 설계가 정한다 [RC32 → OQ7]
- K10 — 위험 — 실패 양식: skill 의 셸 실행을 정책으로 꺼 둔 환경에서는 사전 검사 줄 자리에 고정 문구만 들어가 공통 지침이 실리지 않는다 — 지금은 SKILL.md 에 복사돼 있어 그 환경에서도 글은 실리지만, 그 환경에서는 지금도 진입 skill 이 「사전 검사 불가」 로 멈춘다 · 대응: 받아들이고(S27) README 의 전제 조건에 밝힌다
- K11 — 위험 — 리뷰 참고 | [overdesign] #5-기각--blind-spots — yagni: Claude Code 판이 바뀔 때 알아채는 수단을 둔다고 적었는데, 걷어낸 자리에 새 장치를 넣지 않는다는 사용자 방향과 어긋나고 지금 깨지는 자리도 없다 (K4 · OQ13). (리뷰 668fa289#r1.1)
- K12 — 위험 — 리뷰 참고 | [overdesign] #3-open-questions — yagni: 네이티브에 맡기고 지운 규칙이 Claude Code 판이 바뀔 때 달라지는 것을 알아채는 수단은 사용자가 요청하지 않은 새 장치인데, 열린 질문은 수단이 있다는 전제로 「무엇으로」 를 묻고 위험 대응 줄은 이미 「수단을 둔다」 고 적었다 — 사용자가 설계에 넘기기로 고른 열린 질문 넷에 이 항목은 없고, 문서가 든 관찰은 한 달 사이 문구가 같았다는 것이다 (OQ13 · K4). (리뷰 d5f7195e#r2.1)
