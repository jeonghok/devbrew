---
name: guideline-single-source
type: design
created_at: 2026-11-30
source_intent: docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E1.md
roadmap: docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 공통 지침의 자리 · Design

> 「사람에게 쓰는 글」 지침을 원본 파일 하나에만 두고, skill 을 부를 때 사전 검사 줄이 그 내용을 불러온다. SKILL.md 11곳의 사본과 사본이 같은지 보던 검사는 걷는다. 지침 문장은 고치지 않는다 — 뒤 에픽이 그 파일 하나만 고치면 되게 하는 것이 이 에픽의 몫이다.

## 목차

- [Context / Why](#context--why) · [Goals](#goals) · [Non-goals](#non-goals) · [Anti-goals](#anti-goals) · [Constraints](#constraints)
- [Approaches](#approaches) · [설계](#설계) · [테스트할 자리](#테스트할-자리) · [지울 테스트](#지울-테스트)
- [묶음과 달라진 것](#묶음과-달라진-것) · [있는 것 검토](#있는-것-검토) · [상류 · 하류 연계](#상류--하류-연계)
- [Acceptance Criteria](#acceptance-criteria) · [Files to Modify](#files-to-modify) · [Verification Plan](#verification-plan) · [Rejected Alternatives](#rejected-alternatives)
- [미룸](#미룸) · [번호 대조](#번호-대조) · [Metadata](#metadata) · [Handoff Context](#handoff-context) · [지휘 기록](#지휘-기록)

## Context / Why

- 지금: 「사람에게 쓰는 글」 지침의 원본은 `shared/style/plain-language.md` 이고, 같은 글이 SKILL.md 11곳에 바이트 그대로 복사돼 있다. `shared/tests/test_plain_language_block.sh` 가 사본마다 원본과 같은지 잰다.
- 문제: 이 로드맵의 뒤 에픽(E2–E6)은 지침 문장을 고친다. 지금 꼴로는 고칠 때마다 11곳을 함께 고쳐야 한다.
- 사용자가 밝힌 이유(2026-11-29): 「비대해진다보다는 표준 권장 방식을 따라가고 싶었던거야 우리만이 바닥부터 지은 방식 말고」. 복사와 동일성 검사는 이 레포만의 장치다.
- 공식 문서가 주는 길: skill 본문의 `` !`명령` `` 줄은 skill 글이 Claude 에게 가기 전에 돌고 그 출력이 그 자리에 들어간다. 플러그인 안의 파일은 skill 여럿이 나눠 쓸 수 있다. 진입 skill 10곳에는 이미 사전 검사 줄이 있다.

## Goals

- **G1** 지침의 글은 레포에 한 곳(`shared/style/plain-language.md`)에만 있다.
- **G2** 진입 skill 을 부르면 지금과 같은 지침 글이 그 skill 글 안에 실린다 — 이 레포에서도, 마켓플레이스로 깐 다른 레포에서도.
- **G3** 뒤 에픽은 지침을 고칠 때 그 파일 하나만 고친다.
- **G4** 사본 · 사본 표시 줄 · 사본 동일성 검사가 흔적 없이 걷힌다.

## Non-goals

- 지침 문장의 내용을 고치는 것 — 뒤 에픽이 한다. 이 에픽에서 원본 파일이 달라지는 것은 표시 줄 두 개가 빠지는 것뿐이다.
- devbrew skill 을 쓰지 않는 대화까지 지침이 닿게 하는 것 — 사용자가 세션 시작 hook 방식을 고르지 않았다(Approaches).
- 출력 스타일 강제, 플러그인 루트의 CLAUDE.md 에 담기.
- 하위 agent 에 지침을 싣는 것. agent 가 쓴 글 가운데 사용자에게 옮겨지는 것(리뷰어의 질문 글 · 커밋 · PR 글)이 있지만, agent 정의에 싣는 길은 이 에픽이 고른 길(사전 검사 줄)과 다른 장치다. 사용자가 의도 점검에서 그대로 두기로 했다(2026-11-30 「의도다」).
- 사전 검사 줄의 자리를 옮기거나 SKILL.md 의 다른 문장을 고치는 것.

## Anti-goals

- 「사본이 다시 생기지 않는다」 를 재는 검사나 그것을 말하는 문장을 새로 넣는 것. 걷어낸 자리는 비워 둔다.
- 지침을 싣다가 skill 호출이 끊기는 것.

## Constraints

- **사전 검사 스크립트의 종료 코드는 늘 0 이다.** `` !`명령` `` 이 실패하면 skill 호출 전체가 끊긴다(공식 문서: 「A failed command aborts the entire skill invocation, not just its own placeholder.」).
- **사전 허용은 한 줄 그대로다.** 허용되지 않은 `!` 명령은 묻지 않고 호출을 끊는다. `CLAUDE.md` 는 skill 의 `allowed-tools` 를 진입 사전 검사 한 줄에만 쓰게 한다.
- **스크립트가 글자로 읽는 줄은 그대로다.** 감시줄(`[devbrew-entry] …`)과 끄기 변수 줄(`[devbrew-switch] …`)의 글자 · 서로의 순서를 바꾸지 않는다. SKILL.md 의 `## 진입 단계` 는 「이 제목 바로 위」 에서 감시줄을 읽는다.
- **스크립트의 바닥.** import 는 `os` · `subprocess` · `sys` 뿐이고 3.8 문법이다(테스트가 잰다). 형제 모듈을 import 하지 않는다.
- **스크립트를 import 하는 곳.** `plugins/project-init/hooks/post-tool-use.py` 가 이 스크립트를 모듈로 import 해 `read_table` · `active_names` 를 쓴다. 두 함수의 이름과 인자를 바꾸지 않고, import 만으로는 아무것도 출력하지 않는다.
- **압축 뒤.** 부른 skill 은 가장 최근 호출의 앞 5,000토큰만 다시 실린다. 지침은 skill 글의 앞쪽에 있어야 남는다.
- **셸 실행을 꺼 둔 환경.** `disableSkillShellExecution` 이 켜져 있으면 `!` 줄 자리에 `[shell command execution disabled by policy]` 만 들어가 지침이 실리지 않는다. 그 환경에서는 지금도 진입 skill 이 「사전 검사 불가」 로 멈춘다. 받아들이고 README 에 밝힌다(K10 · S27).
- **링크가 풀리는 조건.** 플러그인 밖 `shared/` 를 가리키는 링크는 마켓플레이스 설치 때 실제 파일로 풀린다(공식 문서: 「Elsewhere within the same marketplace: the symlink is dereferenced.」). 사전 검사 스크립트 자신이 이미 같은 길로 실린다 — 새 조건이 아니다.
- **테스트 기준.** 테스트를 쓰고 고치고 지우는 일은 `docs/testing.md` 를 따른다. 끄기 변수 줄을 재는 확인은 보안 갈래다.

## Approaches

지침을 한 곳에 두고 skill 에 싣는 길 셋을 견줬다.

| 길 | 어떻게 | 얻는 것 | 내주는 것 |
|---|---|---|---|
| 1. 세션 시작 hook | 플러그인의 `SessionStart` hook 이 지침을 대화에 넣는다(공식 플러그인 explanatory-output-style · superpowers 가 쓰는 방식) | skill 을 안 써도 실린다 · 압축 뒤 다시 넣을 수 있다 | 플러그인이 켜진 모든 세션에 실린다. 넷을 다 켜면 네 번 실린다. 레포에 선례가 없다(RC6) |
| 2. 원본 파일 + 사전 검사 줄 | 플러그인이 원본 파일을 싣고, SKILL.md 의 `!` 줄이 그 내용을 낸다 | skill 을 부를 때만 실린다 · 압축 뒤에도 skill 글 앞쪽에 남는다 · 있는 사전 검사 줄을 그대로 쓴다 | 셸 실행을 꺼 둔 환경에서는 실리지 않는다. 공식 문서의 예시는 `!` 를 실시간 정보에 쓴다 — 고정 파일을 싣는 것은 문서의 두 기능을 엮은 쓰임이다 |
| 3. 원본 파일 + 「읽어라」 한 줄 | SKILL.md 가 `${CLAUDE_PLUGIN_ROOT}` 경로를 가리키고 모델이 읽는다 | 코드가 없다 | 모델이 읽어야 실린다. 압축되면 빠진다 |

- **고른 것: 2.** 사용자가 골랐다(2026-11-29 「2」). 컨텍스트 쌓기의 확정 D6 과 같다.
- 1 을 고르지 않았으므로 「devbrew skill 을 쓰지 않는 대화까지 닿게 할지」(OQ15)는 하지 않는 쪽으로 닫힌다.
- 견주지 않고 뺀 것: 플러그인이 싣는 출력 스타일(골라야 켜지거나, 강제하면 사용자의 스타일을 덮는다) · 따로 둔 skill(컨텍스트 쌓기에서 기각 — RC5).

## 설계

### §1 원본 파일

- 자리는 그대로 `shared/style/plain-language.md` 다. `CLAUDE.md` 와 `shared/tests/test_window_phrases.sh` 가 이 경로를 가리킨다.
- 첫 줄과 끝 줄의 표시 줄(`<!-- plain-language:begin -->` · `<!-- plain-language:end -->`)을 지운다. 사본의 경계를 재려던 줄이라 사본이 없으면 쓸 데가 없다.
- 그 밖의 글자는 바꾸지 않는다. 파일은 `## 사람에게 쓰는 글` 로 시작한다.

### §2 플러그인이 싣는 길

- 플러그인 넷에 링크를 하나씩 둔다 — `plugins/<플러그인>/references/plain-language.md` → `../../../shared/style/plain-language.md`. plugin-audit 와 project-init 에는 `references/` 폴더가 새로 생긴다.
- 사전 검사 스크립트는 `switches.md` 를 찾는 길(부른 경로의 플러그인 폴더, 링크를 풀지 않음)에서 `references/plain-language.md` 를 읽는다.
- 있는 링크 계약 검사(`shared/tests/test_copy_of_contract.sh`)가 `scripts` · `agents` · `references` 아래의 링크마다 있음과 대상을 잰다. 그 검사가 보는 자리에 두어 새 검사 없이 지켜지게 한다.
- 이 레포에서는 링크를 따라 원본을 읽고, 마켓플레이스 설치본에서는 링크가 풀린 실제 파일을 읽는다.

### §3 사전 검사 스크립트(`shared/entry/entry_preflight.py`)

- 출력 순서: **지침 글 전체 → 감시줄 → 끄기 변수 줄.**
  - 감시줄이 여전히 `## 진입 단계` 바로 위에 온다. SKILL.md 의 진입 단계 문장을 고치지 않는다.
  - spec-distill skill 에서는 지금 실리는 순서(지침 → 감시줄)와 같다.
- 지침 글은 파일의 바이트를 그대로 낸다(끝에 줄바꿈이 없으면 하나 붙인다). 줄이거나 고쳐 쓰지 않는다.
- 지침 파일을 읽지 못하면(없음 · 열지 못함 · UTF-8 아님 · 너무 큼 · 비어 있음 · 그 밖의 예외):
  - 지침 자리에 한 줄을 낸다 — `[devbrew-guideline] 공통 지침을 싣지 못했다 — <사유>. 플러그인을 다시 설치하면 고쳐진다. 이 줄을 사용자에게 그대로 보인다`.
  - 이 출력은 skill 글의 일부라 모델이 읽는다. 사용자에게 보이라는 말을 줄 자체가 싣는다 — SKILL.md 의 진입 단계 문장을 고치지 않는다.
  - 감시줄과 끄기 변수 줄은 그대로 낸다. 종료 코드는 0 이다. skill 은 계속 돈다.
  - 스크립트의 동작은 끄기 변수 표를 읽지 못했을 때(한 줄을 내고 계속 간다)와 같다. 다른 점은 보이라는 지시의 자리다 — 끄기 변수 줄은 진입 단계 문장이 보이라고 하고, 이 줄은 줄 자신이 말한다. 사용자가 이 꼴을 골랐다(결정 기록 B1).
- 읽는 크기에 상한을 둔다 — 16KB. 넘으면 읽지 못한 것으로 보고 위 한 줄을 낸다.
  - 압축 뒤 남는 앞 5,000토큰보다 큰 지침은 어차피 잘린다 — 한글 16KB 는 그 창을 넘는 크기다.
  - `!` 출력이 Bash 도구의 인라인 상한을 넘으면 알림 없이 파일 경로와 미리 보기로 바뀐다. 그 상한의 숫자는 확인하지 못했다 — 계획이 공식 문서에서 확인하고, 16KB 가 그보다 크면 이 상한을 그 아래로 낮춘다.
- 인자가 틀린 호출(사용법 오류)에서는 지금 끄기 변수 줄을 내지 않는 것과 같이 지침도 내지 않는다.
- import 는 늘지 않는다.

### §4 SKILL.md 11곳

- 사본 블록(표시 줄 둘과 그 사이)을 지운다. 그 밖의 줄은 고치지 않는다.
  - plugin-audit · project-init · artifact-critique · quality-pipeline · context-build · epic-conductor · intent-sync · reviewing-brief · roadmap-draft · roadmap-status · spec-review
- 사전 검사 줄과 `allowed-tools` 줄은 글자가 같다 — 같은 명령이 지침까지 낸다.
- 지침이 실리는 자리는 사전 검사 줄의 자리다. project-init · artifact-critique · quality-pipeline 은 그 줄이 제목(H1)보다 앞이고, 나머지 일곱은 제목 뒤다. 줄을 옮기지 않는다.
- **reviewing-brief** 는 모델만 부르는 skill 이고 사전 검사 줄이 없다. 사본만 지우고 줄을 더하지 않는다.
  - context-build 가 부를 때는 그 대화에 context-build 의 사전 검사 줄이 실은 지침이 있다.
  - 새 세션에서 모델이 이 skill 만 따로 부르는 길이 있다(`plugins/spec-distill/skills/context-build/references/finishing.md` 의 「세션을 넘겨 따로 부른 리뷰」). 그 세션에서는 지침 없이 돈다 — 받아들인다(사용자 2026-11-30 「그래 추천으로 가자」). 리뷰 판정은 달라지지 않고, 그 세션의 리뷰 결과 글과 질문이 지침 없이 쓰인다.

### §5 테스트

- **사전 검사 스크립트 테스트**(`shared/tests/test_entry_preflight.sh`)
  - 새 확인은 `## 테스트할 자리` 표대로 쓴다.
  - 있는 확인은 출력 전체를 기대값과 대조한다. 지침 부분을 뗀 나머지(감시줄부터 끝까지)를 대조하게 고치고 기대값은 그대로 둔다.
  - 떼는 도우미는 감시줄을 찾지 못하면 실패한다 — 뗀 나머지가 비어 「줄이 없다」 를 보는 확인이 공허하게 통과하지 않게 한다.
  - 끄기 변수 줄 확인은 보안 갈래다 — 고친 뒤 변이(삭제 · 추가 · 반전 · 형태 바꾸기)와 양성 대조를 구현 보고에 싣는다.
- **사본 동일성 검사**는 지운다(`## 지울 테스트`). 같은 파일의 지침 문장 확인은 남긴다.
- **표시 줄에 기대는 자리**는 그 처리를 걷는다.
  - `plugins/spec-distill/tests/test_conducting_interview_stage.sh` · `test_interview_raw_source_entry.sh` — 블록을 뺀 줄 수를 세던 awk 를 파일 줄 수로.
  - `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `test_stage_words.sh` — 블록 안 줄을 건너뛰던 가지.
  - `tools/plain-language/token_boundary.py` — 쓰이지 않는 표시 줄 상수.
  - 넷 다 지키는 것은 그대로다. 옮기거나 줄인 확인은 전에 잡던 것 하나를 고친 뒤에도 잡는지 한 번 본다.
- **끄는 스위치 목록의 자리 확인**(`plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`)
  - 지금은 SKILL.md 파일의 줄로 앞 5,000토큰 경계를 잰다. 사본을 지우면 파일이 짧아져 지침이 실린 실제 글보다 경계가 뒤로 잡힌다.
  - 사전 검사 줄 자리에 원본 지침의 줄을 끼운 글로 재게 고친다.
  - 고친 확인이 실패하는 것을 한 번 본다 — 지침을 길게 늘린 사본으로.
- **`shared/README.md` 의 `style/` 행 확인**(`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`) — 「글롭에서 도출」 을 찾던 양의 확인을 새 행의 글자(플러그인이 링크로 싣는다는 구절)를 찾게 바꾼다. 사본 수 숫자가 없다는 확인은 그대로 둔다.
- **제목 순서 확인**(`plugins/quality-gates/tests/test_one_pipeline_surface.sh`) — quality-pipeline SKILL.md 의 `## ` 제목 목록에서 `## 사람에게 쓰는 글` 을 뺀다.
- 그 밖에 SKILL.md 안의 사본에 기대던 확인이 스위트에서 드러나면 같은 원칙(지키는 것은 그대로, 사본 처리만 걷는다)으로 고치고 PR 본문에 적는다.

### §6 문서 · 판

- **README 넷**의 전제 조건 절(quality-gates 는 `## 사전 요건`, 나머지는 `## Prerequisites`)에 한 줄: skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 공통 지침이 실리지 않는다.
- `shared/README.md` 의 `style/` 행 — 「모든 SKILL.md 에 복사된다 · 같음은 … 가 잰다」 를 「플러그인 넷이 링크로 싣고 사전 검사 줄이 낸다」 로.
- `docs/plugin-authoring.md` 의 플러그인 트리 `references/` 줄에 `plain-language.md` 링크(진입 skill 이 있으면 둔다)를 적는다.
- 플러그인 넷의 판을 patch 로 올리고 CHANGELOG 에 적는다 — 넷 다 `plugins/<X>/` 아래 파일이 바뀐다. 실리는 지침 글은 같다.
- `docs/removed-tests.md` 에 지운 확인의 줄을 남긴다.
- 바꾸지 않는 가리킴: `plugins/quality-gates/references/e2e.md` 의 「SKILL.md `## 사람에게 쓰는 글` 을 따른다」 와 reference 들의 「쉬운 말 규칙」 부름말. 모델이 읽는 실린 skill 글에는 그 절이 그대로 있다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `entry_preflight.py` 의 표준 출력 — 설치본 꼴 픽스처 | 지침 파일이 있으면 그 글 전체가 감시줄 앞에 나온다(기대값은 픽스처에 쓴 아는 글자) | 잡는 것: 지침이 안 실림 · 일부만 실림 · 감시줄 뒤로 밀림 / 못 잡는 것: Claude Code 가 그 출력을 skill 글에 넣는지 | `shared/tests/test_entry_preflight.sh` |
| 같은 자리 — 지침 파일이 없음 · 디렉토리임 · UTF-8 아님 · 상한 초과 | 종료 코드 0 · 지침 자리에 알림 한 줄 · 감시줄과 끄기 변수 줄은 그대로 | 잡는 것: 지침 때문에 skill 이 끊김 · 감시줄 소실 / 못 잡는 것: 알림을 모델이 사용자에게 전하는지 | 같은 파일 |
| 레포의 배포 지점(`plugins/<p>/scripts/entry_preflight.py`) | 링크로 부르면 출력의 지침 부분이 `shared/style/plain-language.md` 와 같다 | 잡는 것: 스크립트가 찾는 자리와 링크를 둔 자리의 어긋남 / 못 잡는 것: 마켓플레이스 설치가 링크를 실제 파일로 푸는지(링크의 있음과 대상은 `test_copy_of_contract.sh` 가 본다) | 같은 파일 |
| artifact-critique SKILL.md 의 `## kill switch` 절 자리 | 지침이 실린 글 기준으로 앞 5,000토큰 안에서 시작한다 | 잡는 것: 지침이 길어져 끄는 스위치 목록이 압축 뒤 잘림 / 못 잡는 것: 근사식과 실제 토큰 수의 차이 | `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` |

- 마켓플레이스 설치본에서 지침이 실리는지와 압축 뒤 남는지는 스위트가 아니라 Verification Plan 의 손 확인이 본다.

## 지울 테스트

`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표다.

| 테스트 | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `shared/tests/test_plain_language_block.sh` 의 사본 대조 부분 — 「대상 도출: git 과 find 가 같은 수를 낸다」 · 「판정 모듈이 rc 0 으로 끝났다」 · 판정 모듈이 내는 줄(대상 수 · 대상마다 「블록이 H1 바로 다음에 있고 정본과 같다」) | 지우기 — 동작이 사라져 지킬 것이 없다 | SKILL.md · 명령 파일마다 지침 사본이 제목 바로 다음에 있고 원본과 바이트가 같다 | 옮길 상대가 없다. 지침이 실리는지는 새 스크립트 확인이 본다 | 섞이지 않았다 |
| `shared/tests/plain_language_block.py`(파일) | 지우기 — 위 확인의 본체다 | 위와 같다 | 위와 같다 | 섞이지 않았다 |

- 승인: 2026-11-30 「djqtdma」(한글 자판으로 「없음」 — 되비춤의 「틀렸거나 빠진 것이 있는지」 에 대한 답). 되비춤에 이 표를 실었다.
- 같은 파일에 남는 것: 원본의 지침 문장 확인(추천 · 예외 · 예시 · 순서 · 「이상 없음」 · brainstorming 예외 문장), 옛 꼬리가 없다는 확인, spec-review · redecompose 의 꼬리 확인. 지침 문장을 고치는 뒤 에픽이 다룬다.

## 묶음과 달라진 것

- 묶음의 열린 질문 OQ15(skill 밖 대화까지)는 설계에서 다시 보라고 넘어왔다. 사용자가 hook 방식을 고르지 않아 「하지 않는다」 로 닫았다.
- 로드맵 E1 블록의 경로 예약에 없는 파일을 고친다 — `plugins/spec-distill/tests/` 넷 · `plugins/quality-gates/tests/` 셋 · `tools/plain-language/token_boundary.py` · `shared/README.md` · `docs/plugin-authoring.md` · `docs/removed-tests.md` · 플러그인 넷의 새 링크(`references/`).
  - 같은 로드맵의 뒤 에픽(E2–E7) 예약과 겹치지만 모두 E1 뒤에 돈다.
  - 다른 로드맵(이슈 337 후속 — `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/`)의 예약과도 겹친다 — 상류 · 하류 연계.
  - 사본이 사라지면 함께 고쳐야 스위트가 서는 자리들이라 이 PR 에 넣는다. 로드맵 블록은 고치지 않는다.

## 있는 것 검토

찾은 곳: Claude Code 공식 문서(skills · plugins reference · hooks guide · output styles · context window · sub-agents · 마켓플레이스 호스팅 — 2026-11-29 조사, 2026-11-30 다시 확인) · 깔려 있는 공식 플러그인 둘의 hook 설정 · 이 레포의 `shared/` 와 플러그인 넷.

| 있는 것 | 쓰는가 | 맞는 곳 | 이유 |
|---|---|---|---|
| skill 본문의 `` !`명령` `` 줄(플랫폼 기본 기능 · 공식 · 이미 진입 skill 10곳이 쓴다) | 쓴다 — 그대로 | G2 · §3 | 출력이 skill 글에 들어가 압축 뒤에도 앞쪽에 남는다 |
| skill `allowed-tools` 의 사전 허용(플랫폼 기본 기능 · 이미 쓴다) | 쓴다 — 그대로 | Constraints | 명령이 같아 한 줄 그대로다 |
| 마켓플레이스 안 링크의 설치 시 풀림(플랫폼 기본 기능 · 공식 문서에 적힌 동작 · 사전 검사 스크립트가 이미 이 길로 실린다) | 쓴다 — 그대로 | G2 · §2 | 원본 하나를 플러그인 넷이 싣는다 |
| `shared/entry/entry_preflight.py`(레포 안) | 쓴다 — 안을 고친다 | §3 | 종료 코드 0 · 플러그인 폴더 찾기 · 읽지 못했을 때 한 줄 내기가 이미 있다 |
| 세션 시작 hook(플랫폼 기본 기능 · 공식 플러그인이 쓴다) | 쓰지 않는다 | — | 사용자가 고르지 않았다(Approaches 1) |
| 플러그인이 싣는 출력 스타일(플랫폼 기본 기능) | 쓰지 않는다 | — | 골라야 켜지거나, 강제하면 사용자의 스타일을 덮는다 |
| agent 정의의 `skills:` 칸(플랫폼 기본 기능) | 쓰지 않는다 | — | 하위 agent 에 싣는 것은 이 에픽의 목표가 아니다 |
| 플러그인 루트의 CLAUDE.md | 쓸 수 없다 | — | 읽히지 않는다(공식 문서: 「To include instructions in a plugin, write them as a skill.」) |

- 새로 들이는 바깥 것은 없다. 직접 만드는 것도 없다 — 있는 스크립트에 지침을 내는 일을 얹는다.
- 승인: 길 2 — 2026-11-29 「2」. 같은 스크립트에 얹기 · 읽지 못했을 때의 동작 — 2026-11-30 「djqtdma」(한글 자판으로 「없음」 — 되비춤의 「틀렸거나 빠진 것이 있는지」 에 대한 답). 링크 자리(`references/`) — 2026-11-30 「references 폴더에 둔다 (권장)」(되비춤에서 보인 자리는 플러그인 꼭대기였고, 품질 게이트의 지적으로 바꾼 뒤 따로 물었다).
- 수용 기준: 고른 것마다 실제로 쓴다(AC2 · AC3 · AC5).

## 상류 · 하류 연계

- **받는 곳.** 없다(로드맵 첫 에픽). 컨텍스트 쌓기의 확정 D6 과 위험 K8 · K10 을 받는다.
- **넘기는 곳.** E2–E6 — 지침을 고칠 때 `shared/style/plain-language.md` 하나만 고친다. 고친 글은 플러그인 넷의 판이 오를 때 설치본에 실린다(그 파일은 링크로 실리는 `shared/` 파일이라 넷의 판 올림 조건에 든다).
  - E2 가 지침 문장을 고치면 `shared/tests/test_plain_language_block.sh` 에 남은 문장 확인과 `shared/tests/test_window_phrases.sh` 의 한 문장이 걸린다.
  - E7(나아졌는지 확인하는 수단)은 `tools/plain-language/` 를 다룬다. `token_boundary.py` 의 측정 본체는 그대로 둔다.
- **되돌아오는 길.** 설치본에서 지침이 실리지 않거나 압축 뒤 빠지는 것이 드러나면 이 설계의 Approaches 로 돌아와 사용자와 다시 정한다. 구현 중 사전 검사 줄 방식이 서지 않는다는 근거가 나오면 구현 담당자가 멈추고 지휘자에게 알린다.
- **같은 상태를 읽는 표면.**
  - `shared/style/plain-language.md` — 사전 검사 스크립트 · `test_plain_language_block.sh` · `test_window_phrases.sh` · `token_boundary.py` · `CLAUDE.md` 의 가리킴.
  - 사전 검사 스크립트의 출력 — SKILL.md 10곳의 `## 진입 단계`(감시줄 · 끄기 변수 줄을 읽는다).
  - 사전 검사 스크립트의 함수 — `plugins/project-init/hooks/post-tool-use.py`(Constraints).
  - 이음매 담당은 지휘자다. 지휘 로드맵(2026-11-14)의 열린 에픽이 `plugins/spec-distill/` 를 고치고 있다. 이슈 337 후속 로드맵의 E4 · E5 · E6 · E7 은 같은 SKILL.md · 테스트 · `shared/entry/entry_preflight.py` 를 예약했다(E6 은 끄기 변수 표를 읽지 못했을 때의 글을 고친다). 순서를 미리 맞추지 않고 간다(사용자 2026-11-30 의도 점검 「의도다」) — PR 을 열기 전에 그 브랜치들의 바뀐 파일과 견주고, 겹치면 그 지휘 세션에 알린다.

## Acceptance Criteria

- **AC1** `shared/style/plain-language.md` 의 변경은 표시 줄 두 개의 삭제뿐이다.
- **AC2** 플러그인 넷에 `plugins/<플러그인>/references/plain-language.md` 가 `../../../shared/style/plain-language.md` 를 가리키는 심볼릭 링크(mode 120000)로 있고, `shared/tests/test_copy_of_contract.sh` 가 통과한다.
- **AC3** 레포의 배포 지점 넷으로 사전 검사 스크립트를 부르면 표준 출력이 지침 글 전체 → 감시줄 → 끄기 변수 줄 순서이고 종료 코드가 0 이다. 지침 부분은 원본 파일과 바이트가 같다.
- **AC4** 지침 파일을 읽지 못하는 설치본 꼴에서 종료 코드가 0 이고, 지침 자리에 알림 한 줄이 나오고, 감시줄과 끄기 변수 줄은 지침 파일이 있을 때와 글자가 같다.
- **AC5** SKILL.md 11곳에 사본이 없다. 그 파일들의 변경은 사본 블록과 그 바로 뒤 빈 줄 하나의 삭제뿐이고, 사전 검사 줄과 `allowed-tools` 줄은 글자가 같다. reviewing-brief 에는 사전 검사 줄이 없다.
- **AC6** 표시 줄 문자열(`plain-language:begin` · `plain-language:end`)이 레포에 없다 — 기록(`docs/superpowers/` · CHANGELOG)은 뺀다.
- **AC7** `shared/tests/plain_language_block.py` 가 없고 `test_plain_language_block.sh` 가 그것을 부르지 않는다. 그 파일에 남은 문장 확인은 통과한다. `docs/removed-tests.md` 에 지운 확인의 줄이 있다. 지우는 커밋은 `## 지울 테스트` 표의 승인 뒤에 있다.
- **AC8** `test_critiquing_artifacts_skill.sh` 의 끄는 스위치 목록 자리 확인이 지침이 실린 글 기준으로 재고, 지침을 늘린 사본에서 실패하는 것을 구현 보고에 싣는다.
- **AC9** `test_entry_preflight.sh` 의 끄기 변수 줄 확인은 기대값이 바뀌지 않았고, 변이 넷과 양성 대조가 구현 보고에 있다.
- **AC10** README 넷에 셸 실행을 꺼 둔 환경에서는 공통 지침이 실리지 않는다는 문장이 있다. `shared/README.md` 의 `style/` 행과 `docs/plugin-authoring.md` 의 트리가 새 꼴을 말한다.
- **AC11** 플러그인 넷의 `plugin.json` 판이 patch 하나씩 올랐고 CHANGELOG 에 항목이 있다.
- **AC12** 마켓플레이스로 깐 설치본(격리 설정 폴더)에서 진입 skill 하나를 불렀을 때 그 skill 글에 지침이 실린 것, 그리고 그 세션을 압축한 뒤 다시 붙은 skill 글에 지침이 남은 것을 PR 본문에 적는다. 구현 담당자가 확인하지 못하면 지휘자가 확인한다. 지휘자도 확인하지 못하면 머지하지 않고 사용자에게 돌아온다. 지침이 실리지 않거나 압축 뒤 빠지는 것이 보이면 길을 고른 자리(Approaches)로 돌아가 사용자와 다시 정한다.
- **AC13** 머지 전 스위트 대조에 새 실패가 없다.

## Files to Modify

| 파일 | 하는 일 |
|---|---|
| `shared/style/plain-language.md` | 표시 줄 둘 삭제 |
| `plugins/{plugin-audit,project-init,quality-gates,spec-distill}/references/plain-language.md` | 새 링크 |
| `shared/entry/entry_preflight.py` | 지침 내기 · 읽지 못했을 때 한 줄 |
| `plugins/*/skills/*/SKILL.md` 11곳 | 사본 블록 삭제 |
| `shared/tests/test_entry_preflight.sh` | 새 확인 · 있는 확인의 대조 범위 · `# guards:` 줄 |
| `shared/tests/test_plain_language_block.sh` · `shared/tests/plain_language_block.py` | 사본 대조 삭제 · `# guards:` 와 `--emit-scanned` 를 남는 확인에 맞춤 / 파일 삭제 |
| `plugins/spec-distill/tests/test_conducting_interview_stage.sh` · `test_interview_raw_source_entry.sh` · `test_stage_prose_trim.sh` · `test_stage_words.sh` | 표시 줄 처리 걷기 |
| `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `test_one_pipeline_surface.sh` · `test_governance_no_capability_caps.sh` | 경계를 실린 글 기준으로 / 제목 목록 / `shared/README.md` 행의 새 글자 |
| `tools/plain-language/token_boundary.py` | 쓰이지 않는 표시 줄 상수 삭제 |
| `plugins/*/README.md` 넷 | 전제 조건 한 줄 |
| `shared/README.md` · `docs/plugin-authoring.md` | 새 꼴 설명 |
| `plugins/*/.claude-plugin/plugin.json` · `plugins/*/CHANGELOG.md` 넷씩 | 판 patch · 항목 |
| `docs/removed-tests.md` | 지운 확인의 줄 |

## Verification Plan

1. 새 스크립트 확인은 하나씩 쓰고 실패를 먼저 본다(AC3 · AC4).
2. 고친 테스트 파일과 `shared/tests/test_copy_of_contract.sh` · `plugins/project-init/tests/` 의 hook 테스트 · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_invocation_surface.sh` · `shared/tests/test_window_phrases.sh` 를 돌린다. 전체 스위트는 머지 전 대조가 한 번 돈다(AC13).
3. 보안 갈래 확인의 변이 넷과 양성 대조(AC9), 끄는 스위치 자리 확인의 실패 보기(AC8)를 구현 보고에 싣는다.
4. `git diff` 로 AC1 · AC5 를, `git grep` 으로 AC6 을 본다. `git ls-files -s` 로 링크의 mode 를 본다(AC2).
5. plugin-audit 의 결정론 검사와 `claude plugin validate` 를 플러그인 넷에 돌린다 — `references/` 에 링크가 하나 는다.
6. 설치본 손 확인(AC12): 격리 설정 폴더에 이 브랜치의 마켓플레이스를 깔고 진입 skill 하나를 부른 뒤 압축한다. 구현 담당자가 하지 못하면 지휘자가 한다.
   - 지침 파일을 뺀 설치본에서도 skill 하나를 불러 알림 줄이 사용자에게 보이는지 한 번 본다(결정 기록 B1).
   - 무엇을 보고 「실렸다 · 남았다 · 보였다」 고 하는지를 PR 본문에 함께 적는다 — 관측 방법은 계획이 정한다.
7. 품질 게이트를 PR 에 돌린다.

## Rejected Alternatives

- **사전 검사 줄 옆에 `cat` 줄을 하나 더 두기.** 파일이 없으면 종료 코드가 0 이 아니어서 skill 호출 전체가 끊기고, `allowed-tools` 에 사전 허용이 한 줄 는다.
- **감시줄을 먼저, 지침을 뒤에 내기.** 있는 테스트의 「첫 줄은 감시줄」 은 그대로 서지만, SKILL.md 의 「이 제목 바로 위」 에 감시줄 대신 지침이 온다 — 10곳의 진입 단계 문장을 고쳐야 한다.
- **지침을 읽지 못하면 skill 을 멈추기(감시줄을 `error` 로).** 있는 멈춤 길을 쓰니 새 줄이 없지만, 글 쓰는 지침이 없다고 일을 못 하게 막는 것은 지나치다.
- **링크를 플러그인 꼭대기(`switches.md` 옆)에 두기.** 처음 안이었다. 있는 링크 계약 검사는 `scripts` · `agents` · `references` 아래에서만 배포 지점을 찾아, 꼭대기 링크는 「배포 지점 0건」 으로 실패한다(품질 게이트의 지적). 검사를 넓히기보다 검사가 이미 보는 자리에 둔다.
- **reviewing-brief 에 사전 검사 줄을 더하기.** 사전 허용 줄과 `## 진입 단계` 절이 따라 붙는다(호출 표면 검사가 사전 검사 줄이 있는 skill 에 그 절을 요구한다). 걷어내는 일에 새 절차를 얹게 된다. 따로 불린 세션의 글이 지침 없이 쓰이는 것은 사용자가 받아들였다(2026-11-30).
- **`test_plain_language_block.sh` 를 파일째 지우기.** 남은 문장 확인은 지침 문장을 지킨다. 문장을 고치지 않는 이 에픽에서 지울 근거가 없다.
- **사본이 없다는 것을 재는 검사를 새로 두기.** 사용자 방향 — 걷어낸 자리에 새 장치를 넣지 않는다.
- **표시 줄을 원본에 남기기.** 실리는 글은 지금과 바이트까지 같아지지만, 쓰는 곳이 없는 줄이 모델이 읽는 글에 남는다.
- **길 1 · 3, 출력 스타일, 따로 둔 skill, SKILL.md 마다 복사 유지** — Approaches.

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| `test_plain_language_block.sh` 에 남은 지침 문장 확인의 정리 | 지침 문장을 고칠 때 함께 다룬다 | E2 |
| `tools/plain-language/token_boundary.py` 의 측정 본체(블록을 넣기 전 · 뒤 견주기)와 그 README 설명 | 나아졌는지 확인하는 수단을 다시 정하는 일이다 | E7 |
| 규칙 문서 · reference 의 「규칙 블록」 이라는 부름말 | 용어를 고치는 일이다 | E6 |
| AC13 머지 전 전체 스위트 대조 | 지휘자의 잠긴 스위트 대조가 머지 전에 한 번 돈다 | #368 |

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C1 | 반영 | Anti-goals · §5 · 지울 테스트 — 사본과 동일성 검사를 새 장치 없이 지운다 |
| C2 | 반영 | G2 · §2 — 설치본에 실리는 길로 다른 레포의 사용자에게도 닿는다 |
| C16 | 반영 | 있는 것 검토 — 플랫폼 기본 기능 위에서 한다 |
| D6 | 반영 | Approaches 2 · §1 · §2 · §3 |
| D13 | 반영 | §3 — 화면에 새로 나갈 수 있는 글은 읽지 못했을 때 모델이 전하는 한 줄뿐이고, 근거는 이 문서와 PR 에 둔다 |
| D14 | 반영 | Constraints · §3 — 감시줄과 끄기 변수 줄은 글자 그대로, 지침은 줄이지 않고 바이트 그대로 싣는다 |
| D15 | 반영 | 이 문서는 E1 의 몫만 다룬다(Non-goals · 미룸) |
| OQ1 | 반영 | Approaches · §1 · §2 · §3 |
| OQ10 | 반영 | §3 — D13 과 같다 |
| OQ11 | 반영 | Constraints · §3 — D14 와 같다 |
| OQ12 | 반영 | 묶음과 달라진 것 — 설계로 넘어온 이 에픽의 열린 질문은 OQ15 하나다 |
| OQ14 | 반영 | 있는 것 검토 — 새 조사는 공식 문서 확인으로 한정했다 |
| OQ15 | 반영 | Approaches · Non-goals — 하지 않는 쪽으로 닫았다(사용자 2026-11-29 「2」) |
| RC2 | 반영 | §4 — 사본은 SKILL.md 11곳이다 |
| RC4 | 반영 | Rejected Alternatives — SKILL.md 마다 복사를 걷는다 |
| RC5 | 반영 | Approaches — 따로 둔 skill 은 뺐다 |
| RC6 | 반영 | Approaches 1 — hook 선례가 레포에 없다 |
| RC7 | 반영 | §4 — reviewing-brief |
| RC9 | 반영 | Constraints · §2 — 링크가 설치 때 실제 파일로 풀린다 |
| K8 | 반영 | Constraints · §3 · AC4 |
| K10 | 반영 | Constraints · §6 · AC10 |
| S1 | 반영 | Context / Why · G1 · G4 |
| S2 | 반영 | Approaches 2 |
| S17 | 반영 | 있는 것 검토 · Non-goals |
| S19 | 반영 | Constraints |
| S20 | 반영 | 묶음과 달라진 것 |
| S21 | 반영 | 있는 것 검토 |
| S22 | 반영 | Non-goals · 미룸 |
| S23 | 반영 | Approaches · Non-goals — 다시 보고 하지 않는 쪽으로 닫았다 |
| S27 | 반영 | Constraints · §6 · AC10 |
| S30 | 반영 | Metadata — 컨텍스트 쌓기의 리뷰는 닫힌 채 받았다 |
| «cc-context-window» | 반영 | Constraints — 압축 뒤 앞 5,000토큰 · AC8 · AC12 |
| «cc-hooks-guide» | 반영 | Approaches 1 |
| «cc-output-styles» | 반영 | Approaches — 견주지 않고 뺀 것 |
| «cc-plugins-reference» | 반영 | 있는 것 검토 — 플러그인 루트 CLAUDE.md 는 쓸 수 없다 |
| «cc-skills» | 반영 | Context / Why · Constraints |
| «cc-sub-agents» | 반영 | Non-goals · 있는 것 검토 — 하위 agent 에는 싣지 않는다 |

## Metadata

- 묶음: `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E1.md` · 로드맵 블록 E1.
- 조사: 2026-11-29 — 공식 문서(code.claude.com/docs)와 깔려 있는 공식 플러그인 둘의 hook 설정을 읽는 담당자 하나, 레포 코드는 지휘 세션이 직접. 2026-11-30 — 결정에 닿는 문서 사실 여섯을 다른 담당자가 다시 확인했다.
  - 문서에 문장이 없어 확인하지 못한 것: 압축 뒤 다시 붙는 skill 글이 `!` 출력이 들어간 글인지. 지휘 세션의 압축 뒤 skill 머리에 감시줄이 남아 있던 것을 직접 봤고, AC12 가 지침으로 다시 본다.
  - `!` 출력의 크기 상한 숫자는 읽지 않았다(문서는 Bash 도구의 인라인 상한을 넘으면 파일 경로와 미리 보기로 바뀐다고만 한다). 지침은 약 3.5KB 다.
- 컨텍스트 쌓기의 리뷰: 추가 라운드를 열지 않고 닫힌 채 받았다(S30).
- 계획 나누기: 계획 하나 · PR 하나.
- 판 올림: 넷 다 patch.

## Handoff Context

**사용자가 정한 것.**
- 이유는 표준 권장 방식을 따르는 것이다(2026-11-29).
- 길 2 — 원본 파일 하나를 사전 검사 줄이 불러온다(2026-11-29 「2」). skill 밖 대화까지는 하지 않는다.
- 걷어낸 자리에 새 장치를 넣지 않는다.
- reviewing-brief 는 사본만 걷는다 — 따로 불린 세션에서 지침이 실리지 않는 것을 받아들인다(2026-11-30 「그래 추천으로 가자」 — 빌더 점검이 물은 것).

**작성자가 정하고 사용자가 되비춤에서 고치지 않은 것(2026-11-30 「djqtdma」(한글 자판으로 「없음」 — 되비춤의 「틀렸거나 빠진 것이 있는지」 에 대한 답)).**
- 같은 스크립트가 지침을 낸다 · 순서는 지침 → 감시줄 · 링크는 플러그인 꼭대기(뒤에 `references/` 로 바꿨다 — 아래 품질 게이트) · 읽지 못하면 한 줄 내고 계속 · reviewing-brief 는 사본만 걷는다 · 표시 줄을 걷는다 · 새 검사를 만들지 않는다 · 끄는 스위치 자리 확인을 실린 글 기준으로 · README 한 줄과 patch 올림 · 예약 밖 경로를 이 PR 에서 고치고 로드맵은 고치지 않는다 · 지울 테스트 표.

**작성자가 정한 것(되비춤에 싣지 않은 세부).**
- 알림 줄의 머리(`[devbrew-guideline]`)와 글(사용자에게 보이라는 말을 줄이 싣는 것 포함) · 16KB 상한 · 사용법 오류 때 지침을 내지 않는 것 · 있는 확인을 「지침 부분을 뗀 나머지」 로 대조하게 고치는 방식 · `test_one_pipeline_surface.sh` 의 제목 목록.

**빌더 점검(2026-11-30 · 읽는 담당자 하나)이 물은 셋과 처리.** ① 알림 줄을 사용자에게 보여야 하는가 → 작성자가 정했다: 줄 자체가 보이라는 말을 싣고 SKILL.md 는 고치지 않는다(§3). ② reviewing-brief 가 따로 불릴 때 → 사용자가 정했다(위). ③ 지침이 커질 때의 상한 → 작성자가 정했다: 16KB(§3). 레포와 어긋난 사실 셋(reviewing-brief 전제 · 테스트 경로 · `e2e.md` 의 가리킴)은 §4 · Verification Plan · §6 에 반영했다.

**품질 게이트(설계 승인 앞 · 2026-11-30)가 짚은 것과 처리.** 막는 지적 하나 — 꼭대기 링크가 링크 계약 검사를 깨뜨린다 → 링크를 `references/` 로 옮겼다(§2 · 되비춤에서 보인 자리와 달라졌다 — 사용자에게 알렸다). 제안 넷 — agent 를 빼는 이유의 글(Non-goals) · 지침 부분을 떼는 도우미가 확인을 공허하게 만들 수 있다(§5) · 같은 파일에 닿는 뒤 에픽을 덜 적었다(묶음과 달라진 것) · hook 이 이 스크립트를 import 한다(Constraints) — 모두 반영했다. 의도 점검 질문 셋(고른 길 · 이슈 337 후속 로드맵과의 순서 · agent 를 지침 밖에 두는 것)은 사용자가 모두 「의도다」 로 답했다. 기록은 `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/reviews/2026-11-30-E1-spec.md` 다.

**설계 리뷰(2026-11-30 · 두 라운드)가 짚은 것과 처리.** 라운드 1 — 사용자가 정한 것 하나: 압축 뒤 확인을 건너뛸 수 없게 한다(AC12 · 결정 기록 D1.1). 바로 고친 것 넷(§3 상한 근거 · Metadata 의 S30 · §6 README 자리 · 있는 것 검토의 승인 줄). 링크 자리(`references/`)는 사용자가 따로 승인했다. 라운드 2 — 막는 지적 없음. 참고 넷은 이 문서에 반영했다: 알림 줄이 사용자에게 닿는 길(사용자가 정했다 — 결정 기록 B1 · §3 · Verification Plan 6) · `shared/README.md` 행을 무는 확인(§5 · Files to Modify) · 상한 숫자 확인과 손 확인의 관측 방법(계획이 정할 것). 라운드 2 뒤에 고친 이 글들은 리뷰가 다시 보지 않았다.

**계획이 정할 것.**
- `!` 출력의 인라인 상한 숫자를 공식 문서에서 확인하고 16KB 상한을 그 아래로 맞추기(§3) · 설치본 손 확인의 관측 방법(Verification Plan 6) · 스크립트 안 함수의 짜임 · 테스트 픽스처의 꼴 · 지침 부분을 떼는 도우미 · 커밋 나누기(지우는 커밋은 표 승인 뒤) · SKILL.md 안의 사본에 기대던 그 밖의 확인을 스위트로 찾는 차례 · quality-pipeline 제목의 판 글자(`v18.0.0`)처럼 판 올림에 따라 붙는 자리.

## 지휘 기록

- 2026-11-29 · 흐름 — 설계 흐름(brainstorming → spec 리뷰 → 계획 → 구현)으로 간다. 로드맵 블록에 `흐름:` 칸이 없다.
- 2026-11-29 · 설계 전 조사 — 공식 문서를 읽는 담당자 하나를 띄웠다. 레포 코드는 지휘 세션이 읽었다.
- 2026-11-30 · 문서 사실 다시 확인 — 담당자 하나(Sonnet — 정해진 쪽을 읽고 인용하는 일).
- 2026-11-30 · 빌더 점검 — 담당자 하나(Opus — 설계의 빈 곳을 판단하는 일). 물은 것 셋 가운데 하나를 사용자에게 옮겼다.
- 2026-11-30 · 품질 게이트(설계 승인 앞) — 담당자 하나(Opus — 긴 절차를 빠짐없이 따르는 일). 범위 3d0d6c4d..009dd35f. 판정 줄 `qg: defect · 막는 지적 1 · 선택 4 · 차등 새 실패 0 · e2e 안 함 · 009dd35f1`. codex 리뷰는 사용 한도로 돌지 못해 다른 모델의 시각이 빠졌다. 지적 다섯은 설계문서에 반영했다(Handoff Context). 보관: 지휘 상태 폴더 `files/report/qg-E1-spec-2026-11-30`. 고친 설계문서에 품질 게이트를 다시 보내지 않았다 — 「잘못 골랐다」 가 없었다.
- 2026-11-30 · 설계 리뷰 — 두 라운드를 돌고 닫았다(재리뷰 1/2). 사용자가 정할 지적은 라운드마다 1 · 0개였고, 라운드 2 의 참고 가운데 하나를 지휘자가 질문으로 만들어 여쭸다(B1). codex 리뷰는 두 라운드 모두 사용 한도로 돌지 못해 다른 모델의 시각이 빠졌다. 탐지 · 재비판에는 문서 · 프로필 · 지적 목록을 경로로 넘겼다(프로필은 임시 폴더의 사본). 번호 대조 진입 검사에는 레포 루트로 이 에픽 worktree 를 줬다 — 지휘 세션의 worktree 를 주면 묶음이 `source_intent` 와 다른 파일로 읽혀 거부된다. 라운드 2 뒤에 고친 글(참고 넷의 반영)은 리뷰가 다시 보지 않았다. 아래 「Deferred to plan」 표의 참고 행은 리뷰가 끝맺으며 박아 둔 것이고 모두 이 문서에서 이미 다뤘다.
- spec 승인 · 2026-11-30 · 「승인 — 계획 담당자에게 (권장)」
- 2026-11-30 · 계획 — 따로 띄운 세션의 담당자 하나(Opus — 설계를 과제로 쪼개는 판단 일). 계획 `docs/superpowers/plans/2026-11-30-guideline-single-source.md`(과제 여덟 · 계획에 없는 AC 없음). 기본 브랜치가 앞서 있어 계획의 첫 과제가 그것을 합친다 — 그 사이 `test_one_pipeline_surface.sh` 의 제목 목록 고정이 기본 브랜치에서 풀려 §5 의 그 항목은 할 일이 없고, 다음 판은 2.0.2 · 6.0.2 · 18.1.2 · 10.4.1 이다. 지침 크기 상한은 공식 문서의 Bash 인라인 상한(약 30,000자) 아래라 16KB 그대로다.
- 2026-11-30 · 계획 검토 — 계획이 낸 설계에 없던 결정 넷을 지휘자가 질문으로 만들어 여쭸고 사용자가 「그대로 간다 (권장)」 로 답했다(결정 기록 B2). 수용 기준 AC5 와 §3 의 글자를 그 답대로 고쳤다. 실행 방식은 계획이 권한 방식(과제마다 구현 · 리뷰 담당자를 따로 두는 방식)이다.
- 2026-12-01 · 구현 — 따로 띄운 세션의 담당자 하나(Opus — 계획을 과제마다 나눠 맡기고 결과를 가르는 일). 과제 여덟을 계획이 권한 방식으로 돌았다: 과제 구현 담당자(스크립트와 보안 변이 과제는 Opus, 나머지는 Sonnet) · 과제 리뷰 담당자(Sonnet) · 마지막 전체 리뷰(Fable). 마지막 전체 리뷰가 낸 중요한 지적 하나(테스트의 지침 떼기 도우미가 감시줄 앞으로 샌 끄기 변수 줄을 놓친다)와 작은 지적 셋을 고쳤고 좁은 재리뷰가 다섯 모두 고쳐졌다고 답했다. 판정 열여덟(`## 판정`)은 지휘자가 읽어 모두 설계 안의 것으로 갈랐다 — 수용 기준이나 의도를 바꾸는 것은 없다. 다만 승인받은 지울 테스트 표에 없던 테스트 변경 하나(판정 11 — `test_conducting_interview_stage.sh` 의 「정확히 15줄」 확인을 「양의 정수」 확인으로)는 사용자에게 여쭌다.
- 2026-12-01 · 기본 브랜치 합침 — 구현이 도는 동안 다른 로드맵의 PR #360 이 먼저 들어와 spec-distill 판이 11.0.0 이 됐다. 이 브랜치의 patch 올림을 10.4.1 에서 11.0.1 로 옮겼다(AC11 은 「patch 하나씩」 이라 글자는 그대로다). 충돌 셋(`plugin.json` · CHANGELOG · `docs/removed-tests.md`)은 두 쪽 기록을 모두 남겨 풀었고, 합친 뒤 이 브랜치가 고친 테스트와 판 · 변경 기록 테스트 16개가 통과했다.
- 2026-12-01 · 설치본 손 확인(AC12) — 구현 담당자는 격리 설정 폴더에 로그인이 없어 세션 안 확인 셋을 하지 못하고 지휘자에게 넘겼다(스크립트 수준 확인은 했다). 지휘자가 봤다: 실렸다 · 압축 뒤 남았다 · 지침 파일을 뺀 설치본에서 알림이 보였다. 설계의 확인 방법과 다른 점 하나 — 격리 설정 폴더로 세션을 띄울 수 없어, 세션은 평소 설정으로 띄우고 격리 폴더에 깐 설치본(판 11.0.1)을 `--plugin-dir` 로 실었다(세션 기록의 skill 폴더 줄이 그 설치본을 가리킨다). 알림 줄의 끝 문장은 모델이 옮기지 않았고 무엇이 안 됐고 어떻게 고치는지는 그대로 보였다. 기록: 지휘 상태 폴더 `files/report/E1/impl-install-check-leader.md`.
- 2026-12-01 · 구현 담당자가 본 테스트 실패 — 전체 스위트를 공유 잠금 아래 한 번 돌려 실패 둘을 봤다: plugin-audit 의 `test_default_helper_is_the_sibling_script_not_cwd`(임시 폴더를 레포 밖으로 주면 통과한다 — 담당자에게 준 임시 폴더가 레포 안이었다) · `test_team_review_entry.sh` 의 두 줄(따로 돌리면 52/52). 새 실패인지는 머지 전 스위트 대조가 판정한다.
- 2026-12-01 · PR #368 를 열었다. 지운 테스트 기록의 PR 번호 자리 둘과 미룸 표의 AC13 받는 곳을 그 번호로 채웠다.
- 2026-12-01 · 품질 게이트(머지 앞 · PR #368) — 담당자 하나(Opus — 긴 절차를 빠짐없이 따르는 일). 범위 d7fa66eb..1b42ff19. 판정 줄 `qg: not-certified (silent-drop) · 막는 지적 0 · 선택 13 · 차등 새 실패 0 · e2e 안 함 · 1b42ff196`. 「인증 못 함」 은 차등 테스트가 이 PR 이 지운 파일(`shared/tests/plain_language_block.py`)을 돌릴 후보로 골라 어느 러너도 맡지 못해서다 — 고른 나머지 91개는 기준 커밋과 끝 커밋 양쪽에서 통과했다. codex 리뷰는 사용 한도로 돌지 못해 다른 모델의 시각이 빠졌다. 막는 지적이 없어 돌려보낸 것이 없고, 제안 13개는 사용자에게 보였다. 의도 점검 질문 하나(알림 줄 끝의 「이 줄을 사용자에게 그대로 보인다」)에 사용자가 「의도다」 로 답했다 — 기록 `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/reviews/2026-12-01-E1-premerge-pr368.md`. 보관: 지휘 상태 폴더 `files/report/qg-E1-premerge-pr368-2026-12-01`.
- 2026-12-01 · 기본 브랜치 다시 합침 — 첫 스위트 대조(기본 브랜치 d7fa66eb · 새 실패 없음)가 도는 동안 다른 로드맵의 PR #366 이 먼저 들어와 spec-distill 판이 11.1.0 이 됐다(기본 브랜치 616f31e65). 이 브랜치의 patch 올림을 11.0.1 에서 11.1.1 로 옮겼다(AC11 은 「patch 하나씩」 이라 그대로). 지운 테스트 기록은 두 쪽 줄을 모두 남겼다. 이 합침으로 사전 검사 스크립트 · 지침 원본 · 진입 skill 은 바뀌지 않아 설치본 손 확인(AC12)은 다시 하지 않았다. 스위트 대조는 새 기본 브랜치에 대해 다시 돈다.
- 2026-12-03 · 기본 브랜치 셋째 합침 — 머지 명령 줄을 내기 전에 다른 로드맵의 PR 넷(#372 · #369 · #362 · #363)이 먼저 들어와 기본 브랜치가 580c1a1d3 가 됐다(quality-gates 19.0.0 · spec-distill 12.1.0). 이 브랜치의 patch 올림을 그 위로 옮겼다 — quality-gates 18.1.2 에서 19.0.1, spec-distill 11.1.1 에서 12.1.1(AC11 은 「patch 하나씩」 이라 그대로). 충돌 열 곳은 통합 리뷰 인계에 적어 둔 풀이대로 풀었다: artifact-critique 의 끄는 스위치 자리 확인은 지침이 실린 글 기준 측정을 두고 라벨만 기본 브랜치 꼴로, intent-sync 의 지침 사본 블록은 지운 채 그 아래 두 줄만 #369 의 글자로. 이 합침으로 사전 검사 스크립트 · 지침 원본 · 진입 skill 의 사전 검사 줄은 바뀌지 않아 설치본 손 확인(AC12)은 다시 하지 않았다 — 진입 skill 여섯의 본문은 기본 브랜치 쪽 변경으로 바뀌었다. 스위트 대조와 통합 리뷰는 새 기본 브랜치에 대해 다시 돈다.

## 결정 기록

- D1.1 · r1 · adopt · 89a93115#r1.1 · "고친다 — 확인 못 함 출구 빼기 (권장)" — 묶음이 하기로 한 「압축 뒤에도 지침이 남는지 확인하기」 가, 확인하지 못해도 통과하는 수용 기준으로 바뀌어 있다 (AC12).
- B1 · 결정 · 2026-11-30 · 지침을 싣지 못했다는 알림 줄(§3) — 지금 꼴을 둔다(보이라는 말을 줄 자신이 싣고 SKILL.md 의 진입 단계 문장은 고치지 않는다). 설치본 손 확인에 지침 파일을 뺀 설치본에서 알림이 사용자에게 보이는지를 더한다. 리뷰 두 라운드가 참고로 짚은 것을 지휘자가 질문으로 만들어 여쭸다 — 「지금대로 + 손 확인 추가 (권장)」
- docreview 계수 — spec-distill-59ec298a/2026-11-30-guideline-single-source-desig-2cd16df0c023d930 r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-30-guideline-single-source-desig-2cd16df0c023d930 r2: advice_new=3 · advice_repeat=0 · mc_preexisting_new=0

### Deferred to plan

| # | 항목 |
|---|---|
| 4ce970ca#r1.1 | 참고(data_flow) #3-사전-검사-스크립트sharedentryentry_preflightpy — 지침을 싣지 못했다는 알림이 사용자에게 닿는 길이 그 줄 자신의 말뿐이고, 닿는지는 어떤 확인도 보지 않는다 — 이 방식은 작성자가 사용자에게 보이지 않고 정했다. — 고치면: 둘 가운데 고른다 — (가) 지금 방식을 두고, 설치본 손 확인에 「지침 파일을 지운 설치본에서 skill 을 불러 알림이 화면에 나오는지」 한 번을 더한다. (나) 진입 단계 10곳에 이 알림 줄도 보이라는 구절을 더한다 — SKILL.md 의 다른 문장을 고치지 않는다는 Non-goal 을 연다. |
| aee216b2#r2.1 | 참고(data_flow) #설계 — 지침 파일을 읽지 못했을 때 내는 알림 줄을 사용자에게 보이라는 지시가 그 줄 자신에게만 있고 진입 skill 의 진입 단계 문장에는 없어, 알림이 사용자에게 닿는다는 약속이 없다 (설계 §3 의 `[devbrew-guideline]` 줄). — 고치면: 둘 가운데 하나다 — ① 진입 skill 10곳의 진입 단계 첫 문단에 「감시줄 위에 `[devbrew-guideline]` 로 시작하는 줄이 있으면 고치지 않고 사용자에게 보인다」 한 문장을 더하고, 「SKILL.md 의 다른 문장을 고치지 않는다」(Non-goals)와 「변경은 사본 블록 삭제뿐」(수용 기준)을 그 한 문장만큼 푼다. ② 지금 꼴을 두되 「지금 방식과 같다」 를 「스크립트 동작은 같고, 보이라는 지시는 줄 자신에게만 있다」 로 고쳐 적고, 설치본 손 확인에 지침 파일을 뺀 설치본에서 알림이 실제로 사용자에게 보이는지를 한 번 더한다. |
| e1b5b3be#r2.1 | 참고(handoff_incomplete) #handoff-context — 본문이 계획에 맡긴 일 하나(사전 검사 줄 출력의 인라인 상한 숫자를 공식 문서에서 확인하고 16KB 상한을 그 아래로 맞추기)가 넘김 절의 「계획이 정할 것」 목록에 빠져 있다. |
| 9cad9456#r2.1 | 참고(handoff_incomplete) #설계 — shared/README.md 의 style 행을 새 꼴로 고치면 그 행에 「글롭에서 도출」 이라는 글자가 있는지 보는 기존 확인이 실패하는데, 그 테스트 파일이 고칠 테스트 목록과 고칠 파일 표 어디에도 없다. — 고치면: §5 에 한 줄을 더한다 — 「shared/README.md 의 style 행 확인(`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`) — 「글롭에서 도출」 을 찾던 양의 확인을 새 행의 글자(플러그인이 링크로 싣는다는 구절)를 찾게 바꾼다. 사본 수 숫자가 없다는 확인은 그대로 둔다.」 같은 파일을 Files to Modify 표와 Verification Plan 2 의 돌릴 테스트에 넣고, 묶음과 달라진 것의 「`plugins/quality-gates/tests/` 둘」 을 셋으로 고친다. 확인을 바꾸지 않고 지우기로 하면 지울 테스트 표에 행을 더하고 승인을 받는다. |
- B2 · 결정 · 2026-11-30 · 계획 검토 — 계획이 낸 설계에 없던 결정 넷을 그대로 간다: 사본 블록과 함께 그 바로 뒤 빈 줄 하나도 지운다(AC5) · 0바이트 지침 파일은 읽지 못한 것으로 보고 알림 줄을 낸다(§3) · 알림 줄의 사유 글자는 「없다 · 열지 못했다 · UTF-8 이 아니다 · 너무 크다 · 비어 있다」 다섯이다 · README 한 줄에 그 환경에서는 진입 skill 도 사전 검사를 못 해 멈춘다는 구절을 더한다. 지휘자가 만든 질문의 답이다 — 「그대로 간다 (권장)」
- B3 · 결정 · 2026-12-01 · 승인받은 지울 테스트 표에 없던 테스트 변경 하나 — `plugins/spec-distill/tests/test_conducting_interview_stage.sh` 의 「SKILL.md 줄 수에서 지침 사본 15줄이 정확히 빠졌다」 확인을 구현 담당자가 「줄 수가 양의 정수다」 로 바꾼 것(판정 11)을 그대로 둔다. 지휘자가 구현 판정을 읽고 질문으로 만들어 여쭸다 — 「바꾼 대로 둔다 (권장)」

## 판정

### docs/superpowers/plans/2026-11-30-guideline-single-source.md

- Final re-review: 5/5 ADDRESSED; new Minor 3 → parked: commit type of 586dcb37a is test() though docs-heavy — Ruling: leave (no history rewrite allowed; cosmetic); trailers verified by controller on all 12 commits; lead check matches [devbrew-switch] at column 1 only — Ruling: matches the script's own line format (lines always start with prefix) — cost: an indented leak would pass, not producible by the single write path.
- Ruling: (1) TMPDIR = .../files/tmp/impl-E1 (run order) instead of plan's tmp/plan-E1 — run order is newer and names this session — cost if wrong: baseline files in a different folder, harmless.
- Ruling: (2) no full suite per task; dispatch says so explicitly; full suite once at end under the lock — run order + leader note — cost if wrong: late detection, conductor comparison still runs.
- Ruling: (3) per task also run tests that name a changed file (grep tests/ for the changed path or basename); T2 additionally runs the Review Focus corpus tests (shared/tests/test_ask_recommendation.sh, plugins/quality-gates/tests/test_law2_prose.sh, test_no_secret_prompts.py) because the new links enter plugins/*/references/*.md globs — run order line 5 — cost: a few extra minutes.
- Ruling: (4) PR not opened by me (leader does). removed-tests `PR #<번호>` stays a placeholder; PR-body items go into the result file — run order "PR 은 열지 않는다" — cost: leader fills the number.
- Ruling: (5) Task 7 — if isolated login needs a human, record what blocked in the result file (not "확인 못 함") and hand to leader — run order leader note — cost: leader does it.
- Ruling: (6) Task 1 run by the controller (merge + baseline commands, no authored code; a task review of an upstream merge has nothing to judge) — cost if wrong: one unreviewed merge commit, conflicts would have stopped it anyway.
- Ruling: (7) models — T2–T6 implementers sonnet (multi-step TDD/prose plans), task reviewers sonnet, T7 sonnet, final review fable (SDD: most capable for final review).
- Ruling: (7b) T2 implementer opus (core script + security mutations, judgment-heavy) — cost: higher spend.
- Ruling: (8) fix the orphan check in T2 with derived owner evidence (plugin's scripts/entry_preflight.py names "references" + the file) + mutation RED — plan Review Focus / design §5 last line (keep guard, adapt to new shape) — cost if wrong: one test edit the final review may challenge.
- Ruling: (9) fix the plan-mandated boundary check (add assertion that the 16383-x first line / guide bytes are present) — spec Review Focus 3 says the boundary file 「실린다」; adding an assertion fulfils the plan's intent, contradicts no text — cost: none.
- Ruling: (10) Minor 1 (orphan evidence = two loose literals; would own plugins/<p>/references/switches.md) folded into the fix round — my Ruling 8 wording caused it; tighten to the joined form `"references", "<f>"` — cost: one line.
- Ruling: (11) test_conducting_interview_stage.sh 「AC3/C9 양의 짝: 블록 14줄 + 뒤 빈 줄 1」 loses its object once markers are gone. T4 rewrites it (not delete) into the non-vacuity guard it also served — design §5 「표시 줄 처리를 걷는다 · 지키는 것은 그대로」 + plan T3 Step 6 — cost if wrong: leader/user may want it listed in the approval table; flagged here. (After the final review it was reduced to `[[ "$_own" =~ ^[1-9][0-9]*$ ]]` and got a docs/removed-tests.md line, 판정 바꾸기.)
- Ruling: (12) Task 7 run by the controller — measurement only, no authored code — cost if wrong: no task review of a measurement record.
- Ruling: (13) fix wave takes all four final-review findings (Important + 3 minors) in one dispatch; cut_guide fix as the reviewer measured; AC12/AC13 go to design ## 미룸 with 받는 곳 = 지휘자(머지 전) per plan Task 8 — cost if wrong: small doc row the leader may reword.
- Ruling: (14) (final re-review park) commit type of 586dcb37a is test() though docs-heavy — leave it (no history rewrite allowed; cosmetic) — cost: one mislabeled commit type.
- Ruling: (15) (final re-review park) cut_guide lead check matches `[devbrew-switch]` at column 1 only — matches the script's own line format (lines always start with the prefix) — cost: an indented leak would pass, not producible by the single write path.
- Ruling: (16) finish = premade answer option 3 (keep branch as-is) — no merge, no push, no PR — run order — cost: none.

## 구현 대조 — docs/superpowers/plans/2026-11-30-guideline-single-source.md

- 구현 대조: 구현 대조: 경고 없음 (AC 13개 · 구현됨 12개 · 미룸 1개) (받는 곳 규칙: 로드맵의 에픽 또는 PR 번호(#숫자) — 작업 트리의 로드맵으로 쟀다)
- 보고: AC 13개 중 구현됨 12 · 미룸 1 · 빠짐 0
