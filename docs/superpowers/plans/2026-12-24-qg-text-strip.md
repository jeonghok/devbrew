# quality-gates 의 화면 글 지시 걷기(E11) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** quality-gates 의 skill · 참고 문서 · 역할 파일 · 스크립트에서 화면 글의 글자 · 모양 · 차례 · 말투를 정한 문장을 걷고, 지적의 `plain` 칸과 합성기의 `질문 줄:` 을 처리 코드까지 없앤다. 무엇을 언제 묻고 알리는지는 남긴다.

**Architecture:** 고칠 자리를 아래 「자리 표」 가 줄 단위로 정한다 — 구현은 표에 있는 자리만 고친다(설계 §8). 커밋은 셋으로 나눈다: `plain` · `질문 줄:`(스크립트 · 리뷰어 · 그 칸을 읽는 문장) → `quality-pipeline` 본문과 참고 문서 → 문서 비평(`artifact-critique`). 걷은 문장을 무는 확인은 「테스트 표」 대로 지우거나 줄이고, 새 테스트는 만들지 않는다.

**Tech Stack:** 마크다운 문서(skill · reference · agent 정의), python3 스크립트 다섯, bash · python3 `unittest` 테스트.

**Spec:** `docs/superpowers/specs/2026-12-24-qg-text-strip-design.md`

## Global Constraints

- **기본은 남김이다.** 지금 사용자에게 알리는 내용은 모두 남기고 그 내용의 글자 · 모양 · 차례 · 말투만 걷는다(설계 §1). 견주는 것은 설계의 표가 아니라 걷기 전의 글이다 — 표에 없는 세부 사실이 지금 글에 있으면 그 사실도 남긴다(AC8). 예외는 설계 G2 의 하나뿐이다: 지적 표에 쉬운 문장 대신 리뷰어가 쓴 요약이 나온다.
- **자리 표에 없는 줄은 고치지 않는다.** 고치다가 표에 없는 걷을 문장을 찾으면 고치지 않고 멈춰 리더에게 알린다(AC11). 문장이 빠져 앞뒤가 끊기면 이어 주는 말만 고친다(§2).
- **고쳐 쓴 문장은 원래 문장에 있던 사실만 담는다.** 걷은 자리에 새 틀 · 요약 규칙 · 말투 규칙을 넣지 않는다. 걷은 문장이 없다는 것을 확인하는 테스트를 새로 만들지 않는다(AC12 · Anti-goals).
- **걸음의 차례 · 명령 · 종료 코드별 동작 · 멈추는 조건 · 고를 수 있는 갈래는 바꾸지 않는다(AC11).**
- **글자 하나도 건드리지 않는 것(AC5 · AC6 · AC7 · AC9):**
  - `[devbrew-switch]` 문장과 그 질문 · 「추천을 달지 않는다」 세 곳과 e2e 질문의 선택지 순서.
  - 설계 §1 이 글자까지 남긴 알림: codex 를 돌리지 못했을 때의 배너 · 외부 리뷰 플러그인이 없을 때의 알림 · 차등 테스트가 꺼졌을 때의 알림 · 바뀐 파일 0 검사를 건너뛴 알림 · 커버리지 미보장 · 작은 수정이라 리뷰 전체를 건너뛰었다는 알림 · 범위 모드라 앱을 걷지 않는다는 알림 · 기준선을 풀지 못했다는 알림 · 걸러진 diff 가 비었다는 알림 · 기준선도 빨간 상태라는 알림 · `판정 degrade` 줄 · `dropped as malformed` 줄.
  - 스크립트나 펜스가 낸 줄을 「그대로 보인다」 는 문장과 펜스 안의 `echo` 글.
  - 낮춘 지적 질문의 답을 읽는 규칙 여섯 · 확인 펜스(여섯째 규칙 끝의 `알리는 줄:` 만 예외).
  - PR 댓글 절에서 설계 §5 가 글자까지 남긴 여섯 문장 · 게시 펜스 · `scripts/publish-comment.sh`.
  - e2e 의 `## 2. 질문` 절 · 문서 비평의 범위 질문 (1).
  - 고칠 목록의 줄 꼴 · `result.md` 의 절 · 합성기의 `blocking:` · `optional:` · `lowered:` · `restored:` 줄과 판정 꼬리.
- **`plugins/project-init/` 은 고치지 않는다(AC7).** `scripts/render-terminal.py` · `scripts/verdict.py` · `scripts/publish-comment.sh` · `shared/adjudication/` · `shared/entry/` · `references/review-criteria.md` · `references/docreview-profiles/` 도 고치지 않는다(설계 Files to Modify). `plugins/spec-distill/scripts/spec_review_bundle.py` 의 `질문 줄:` 은 다른 줄이다 — 건드리지 않는다(AC3).
- **역할 파일(`plugins/quality-gates/agents/`)은 설계 「역할 파일」 표의 여섯 문장만 바꾼다(AC10).** 사용자가 그 표를 승인했다(2026-12-24). 그 밖의 역할 파일 문장을 고쳐야 할 것 같으면 멈추고 묻는다. `code-recritic.md` 의 lower 줄은 표에 적힌 부분만 바꾸고, PR #509 가 그 줄 끝에 붙인 문장(「문제를 고친다는 변경에서, … 낮추지 않는다.」)과 PR #509 가 더한 판정 규칙 · 「급한 배포」 질문은 모두 그대로 둔다.
- **테스트 표가 승인된 뒤에만 테스트를 지우거나 줄이는 커밋을 만든다(`docs/testing.md` · AC13).** 승인은 리더 세션에서 받는다 — 과제 1 이 승인 기록을 확인한다. 표에 없는 확인이 걷는 글을 물면 `docs/testing.md` 의 「값 대비 비용」 으로 가른다: 이미 걷기로 한 문장의 글자만 보고, 남는 사실을 지키는 다른 확인이 있고, 보안에 닿지 않으면 고치고 결과 파일에 모아 적는다(리더가 PR 을 열기 전에 사용자에게 알린다). 그 밖이면 고치기 전에 멈춰 묻는다(설계 `## 테스트`).
- **과제 안에서는 그 과제가 고친 테스트와 고친 파일을 읽는 테스트만 돌린다.** 전체 스위트는 머지 준비가 한 번 돈다. 전체 스위트를 돌려야 하면 이 꼴로만 돈다(못 잡으면 주인과 잡은 시각을 보고한다) — 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/suite-lock --owner e11-impl --wait <초> -- bash -c '<스위트 명령>'`
- **테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다**(한글 awk 확인이 깨진다). 셸 테스트는 `bash <파일>`, 파이썬 테스트는 리포 루트에서 `python3 -m unittest <파일>` 로 돈다.
- **판:** quality-gates 를 minor 한 번, spec-distill 을 patch 한 번 올린다(§9). 번호는 PR 을 열 때 기본 브랜치의 판에서 다시 세고, 머지 직전에 기본 브랜치의 판이 바뀌었으면 다시 잡는다(계획을 쓴 때의 기본 브랜치: quality-gates 19.14.0 · spec-distill 13.10.0. E9 와 PR #507 도 spec-distill 판을 올린다). 같은 번호로 올린 `plugin.json` 은 충돌 없이 합쳐지므로 합치기 전에 기본 브랜치 쪽 판을 `git diff` 로 직접 견준다.
- **글:** 레포 문서는 한국어. 커밋은 `<type>(<scope>): <한국어 설명>`, pathspec 으로 커밋한다. `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git 을 쓰지 않는다.
- **모델 등급(하위 agent 를 띄울 때):** superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센, most capable 은 최상으로 읽는다. 띄울 때마다 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0/scripts/model_tier.py tier <top|strong|standard|light>` 를 읽어 Agent 호출의 `model` · `effort` 칸에 싣는다(읽지 못하면 두 칸을 빼고 사유 줄을 보인다). 기본 등급에서 옮겼을 때만 고른 등급과 이유를 알린다. 가벼운 등급은 사람이 명시한 일에만 쓴다.
- **미룬 것(이 계획이 하지 않는다 — 설계 `## 미룸`):** 설계문서의 그 표를 따른다. 머지 뒤 새 판으로 qg 를 처음 돌리는 PR 에서의 손 확인(Verification Plan 6)은 이 계획의 과제가 아니다.

## Review Focus

새 테스트를 만들지 않는 설계라(설계 `## 테스트` · AC12) 아래 다섯은 테스트가 아니라 과제 2 의 합성기 대조, 과제 5 의 훑기, 과제 7 의 마지막 전체 리뷰가 맡는다. 가장 일어나기 쉬운 것부터다.

1. **모양을 걷다가 알릴 내용까지 빠진다.** 지움 · 줄임 행마다 「남는 알림」 이 고친 파일에 실제로 있어야 한다. 예문이나 고정 문장에만 있던 사실(사유 값 · 경로 · 수 · 조건)이 특히 빠지기 쉽다 — 과제 7 의 리뷰가 행마다 걷기 전의 글과 견준다(AC8).
2. **옛 리뷰어가 `plain` 을 낸다.** 설치본의 판이 섞이거나 리뷰어가 옛 습관으로 `plain` 을 내도 지적은 버려지지 않고 수 · 심각도 · 판정이 같아야 한다 — 과제 2 의 합성기 대조가 `plain` 이 있는 입력으로 네 길(코드 · 비코드 · codex · 재비판이 더한 지적)을 지난다(AC2).
3. **스크립트 · 펜스가 읽는 글자가 바뀐다.** `lowered:` 값 · 「낮춘 지적」 표의 머리 줄(확인 펜스의 `sed` 가 읽는다) · `### 막는 지적` · `qg: ` · `finished` 가 달라지면 게이트와 게시가 조용히 틀어진다 — 과제 2 의 대조가 `질문 줄:` 말고 출력이 같음을 보고, 과제 3 이 그 펜스를 무는 테스트를 돈다(AC3 · AC5 · AC6).
4. **없어진 것을 가리키는 말이 남는다.** `plain` · `질문 줄` · 「아래 안내 줄」 · 「아래 줄로」 · 「사유 괄호」 · `<위 형식의 이해글>` · 「그 자리의 `[모델 등급]` 줄」 · 「판정 줄 옆」 을 가리키는 문장이 다른 줄이나 README · CHANGELOG 밖의 문서에 남으면 모델이 없는 틀을 찾는다 — 과제 5 의 훑기가 본다.
5. **걷은 자리에 새 틀이 생긴다.** 고쳐 쓴 문장에 「한 줄로」 · 「먼저」 · 「표로」 같은 모양 낱말이나 원래 문장에 없던 사실이 들어간다 — 과제 7 의 리뷰가 더한 줄을 본다(AC12).

---

## 파일 구조

| 파일(`plugins/quality-gates/` 아래, 따로 적은 것 말고) | 하는 일 | 과제 |
|---|---|---|
| `scripts/synthesize_findings.py` | `plain` 물려받기 · `_has_plain` · `_same_claim` · `질문 줄:` 코드와 머리 설명을 지운다. 「내용」 칸은 `summary` | 2 |
| `scripts/synthesize_artifact_findings.py` | `_has_plain` · 물려받기 · 칸 지우기 · 세 필드 목록의 `plain` | 2 |
| `scripts/build_codex_prompt.py` · `build_artifact_codex_prompt.py` | 출력 형식의 `plain` 줄 | 2 |
| `shared/codex/codex_findings_to_yaml.py`(quality-gates 와 spec-distill 이 링크로 싣는다) | `DEFAULT_KEYS` 의 `plain` · `_usable_plain` | 2 |
| `agents/security-reviewer.md` · `artifact-critic.md` · `artifact-adversarial.md` · `code-recritic.md` | 설계 「역할 파일」 표의 여섯 문장 | 2 |
| `references/recritic-code-profile.md` | `plain` 문장 하나 | 2 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | 지적 목록 문장의 한 구절 | 2 |
| `skills/quality-pipeline/SKILL.md` | `plain` 을 적은 두 자리(2) · 나머지 자리 표 1 · 2 의 행(3) | 2 · 3 |
| `skills/quality-pipeline/references/differential-test.md` · `references/e2e.md` | 자리 표 3 의 행 | 3 |
| `tests/e2e-scenarios.md` | 손 확인 시나리오의 기대 줄 하나(새-M3) | 3 |
| `skills/artifact-critique/SKILL.md` | `plain` 을 적은 두 자리(2) · 나머지 자리 표 4 의 행(4) | 2 · 4 |
| `README.md` | 걷은 고정 문장을 글자로 인용한 다섯 자리(새-D2 – 새-D5) | 5 |
| quality-gates 와 spec-distill 의 `CHANGELOG.md` · `.claude-plugin/plugin.json` | 판과 `Removed` | 5 |
| `docs/removed-tests.md` | 사라진 확인의 기록 | 5 |
| quality-gates 와 spec-distill 의 `tests/` · `shared/tests/` · `tools/plain-language/test_measure_output.py` | 「테스트 표」 대로 | 2 · 3 · 4 |

고치지 않는 파일(다시 읽었고 바꿀 자리가 없다): `skills/quality-pipeline/references/state-file-format.md` · `references/review-criteria.md` · `references/workspace-convention.md` · `references/docreview-profiles/generic.md` · `hooks/`(PR #515 의 `session-progress-notice.py` 포함) · `scripts/session_progress.py` · `scripts/render-terminal.py` · `scripts/verdict.py` · `scripts/publish-comment.sh` · `scripts/extract_codex_artifact_yaml.py` · `shared/adjudication/` · `shared/entry/` · `plugins/project-init/` 전체.

## 자리 표

설계 §8 의 표다. 조사 표(`docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/refresh-2026-12-21/E11.md`, 커밋 096d6a2a3 기준)에서 project-init 의 58행을 뺀 262행을 지금 트리(`24115da52`)에서 다시 읽어 만들었다.

- **행 이름:** `#n` 은 조사 표의 n 번째 행이다(파일에 나오는 차례로 1 – 320. quality-gates 의 262행은 #55 – #269 · #273 – #308 · #310 – #320 이고, #1 – #54 · #270 – #272 · #309 는 project-init 이라 뺐다). `새-<글자><n>` 은 조사 표에 없어 더한 행이다.
- **파일 줄임:** `QP` = `skills/quality-pipeline/SKILL.md` · `AC` = `skills/artifact-critique/SKILL.md` · `DT` = `skills/quality-pipeline/references/differential-test.md` · `SF` = 같은 폴더 `state-file-format.md` · `E2E` = `references/e2e.md` · `RCP` = `references/recritic-code-profile.md` · `RC` = `references/review-criteria.md` · `QS/` = `scripts/` · `AG/` = `agents/` · `README` = `README.md`. 모두 `plugins/quality-gates/` 아래다. 테스트는 `Q/` = `plugins/quality-gates/tests/` · `S/` = `shared/tests/` · `D/` = `plugins/spec-distill/tests/` · `T/` = `tools/plain-language/`.
- **줄 번호:** 지금 트리의 것이다. 조사 때와 다르면 괄호에 조사 때 번호를 적었다. 앞의 행을 고치면 뒤의 줄 번호가 밀리므로 구현은 「지금」 의 글자로 자리를 찾는다.
- **판정:** 지움(문장이나 줄을 지운다) · 줄임(알릴 사실만 남기고 꼴을 뗀다) · 남김(손대지 않는다) · 더함(앞의 고침에서 빠진 사실을 문장으로 더한다 — 새-B13 하나).
- **자세히 적은 행**(지움 · 줄임 · 새로 찾은 것)의 칸: 자리(머리 줄) · 지금 · 조사 판정 · 고침 · 남는 알림(남길 알림이 없으면 「모양뿐」) · 근거 · 무는 테스트. 「무는 테스트」 는 그 행을 쓸 때 글자를 견줘 적은 메모이고, 함께 고칠 테스트의 판정과 새 글자는 「테스트 표」 가 정한다 — 둘이 다르면 테스트 표가 앞선다. 「지금」 과 「고침」 은 바뀌는 조각을 글자 그대로 담았다 — 조각의 앞뒤 글은 바꾸지 않는다. 「⏎」 는 줄바꿈이다.
- **남기는 행**은 어느 행을 다시 읽고 남김으로 두었는지와 까닭만 적었다. 끝의 `[조사: …]` 는 조사 표의 판정이 남김이 아니었던 행이다.
- 여러 행이 한 문단을 나누면 문단 전체를 한 번 적고 행마다의 판정을 따로 달았다.
- **구현 뒤에 달라진 글:** 이 표의 「고침」 은 구현하기 전에 정한 글이다. 구현 뒤 아래 커밋이 몇 행의 글을 고쳤고, 행은 그때그때 맞추지 않았다. 표와 다르면 skill · README · 테스트의 글이 정본이다. 테스트 표의 새 글자도 같다.
  - bef3e038f — #111 · #116 · #177 · #179 · #304 · 새-D5(등급을 무엇에서 무엇으로 옮겼는지) · #215
  - 18e1cb17d — #179, 그리고 테스트 여럿이 알리라는 말까지 보게 한 것
  - 1450c0904 — #101(어느 쪽이 먼저 적은 것인지) · #237(할 일을 댄다)
  - c585c3f7d — #205 – #210(고를 지적마다 어느 `L<k>` 인지 구분되게 한다). 더한 문장의 행은 새-B13 이다
  - 2ea0e3244 · cfb1877a1 — 테스트만. 외부 리뷰어 프롬프트의 확인을 되살리고 긴 확인을 나눴다
  - fc352b67e — README · 플러그인 설명 둘 · spec-distill `qg-review.md` 의 낡은 말. 행은 새-D13 – 새-D15 · 새-M4 · 새-M5 이고, 고친 뒤에 적었다
- **이름으로 남긴 것:** 리뷰어가 모두 돌아온 뒤의 알림은 꼴만 걷고 「끝 줄」 이라는 이름은 남긴다 — 다른 문장과 README 가 그 이름으로 가리킨다(자리 표 1 의 #173 · 새-A2 · 새-A4).

### 자리 표 1 — `quality-pipeline/SKILL.md` 앞(진입 – 리뷰어 · codex)

**바뀌는 행**
#### #137 QP:28(조사 28) — 줄임
- 지금:
  ```text
  `[quality-gates] quality-pipeline 사전 검사 실패 — <reason= 값>.` 을 내고 멈춘다
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  quality-pipeline 의 사전 검사가 실패했다는 것과 `reason=` 값을 알리고 멈춘다
  ```
- 남는 알림: 사전 검사가 실패했다 · `reason=` 값 · 멈춘다
- 근거: §1 의 4 · §2(E8 선례와 같은 꼴)
- 무는 테스트: 못 찾음(검색한 조각: 「사전 검사 실패 — 」 · 「<reason= 값>」 · 「quality-pipeline 사전 검사」)

#### #138 QP:29(조사 29) — 줄임
- 지금:
  ```text
  `[quality-gates] quality-pipeline 사전 검사 불가(정책) — disableSkillShellExecution 이 사전 검사를 막았다.` 를 내고 멈춘다
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  `disableSkillShellExecution` 정책이 quality-pipeline 의 사전 검사를 막았다는 것을 알리고 멈춘다
  ```
- 남는 알림: `disableSkillShellExecution` 정책이 사전 검사를 막았다 · 멈춘다
- 근거: §1 의 4 · §2
- 무는 테스트: 못 찾음(검색한 조각: 「사전 검사 불가」 · 「사전 검사를 막았다」)

#### #139 QP:30(조사 30) — 줄임
- 지금:
  ```text
  `[quality-gates] quality-pipeline 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패 · 출력 소실).` 을 내고 멈춘다
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  그 자리에 감시줄이 없어(치환 실패 · 출력 소실) quality-pipeline 의 사전 검사 결과가 없다는 것을 알리고 멈춘다
  ```
- 남는 알림: 사전 검사 결과가 없다 · 그 자리에 감시줄이 없다(치환 실패 · 출력 소실) · 멈춘다
- 근거: §1 의 4 · §2
- 무는 테스트:
  - shared/tests/test_entry_dep_needs.sh:106 · 행 앞칸 「| 감시줄 없음 · 그 밖 |」 · 있음 · 아니오(앞칸은 안 바뀐다)
  - 문장 글자는 못 찾음(검색한 조각: 「사전 검사 결과 없음」 · 「치환 실패 · 출력 소실」)

#### #141 QP:43(조사 43) — 줄임
- 지금:
  ```text
  `[quality-gates] quality-pipeline 의존 확인 실패 — 필요한 프로그램을 확인하지 못했다(rc <값>).` 와 펜스 출력을 내고 멈춘다
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  quality-pipeline 에 필요한 프로그램을 확인하지 못했다는 것과 종료 코드를 알리고 펜스 출력을 보인 뒤 멈춘다
  ```
- 남는 알림: 필요한 프로그램을 확인하지 못했다 · 종료 코드 · 펜스 출력 · 멈춘다
- 근거: §1 의 4 · §2
- 무는 테스트: 못 찾음(검색한 조각: 「의존 확인 실패」 · 「필요한 프로그램을 확인하지 못했다」)

#### #142 QP:69-71(조사 69-71) — 줄임
- 지금:
  ```text
  아래 한 줄만 내고 setup 도 돌리지 않은 채 멈춘다. 코드 변경을 검증해 달라는 요청에는 적용하지 않는다 — 그때는 P2 로 간다.

  > [quality-gates] 문서 비평은 이제 /quality-gates:artifact-critique <경로> 로 부른다 — 파이프라인은 실행하지 않는다.
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  문서 비평은 이제 `/quality-gates:artifact-critique <경로>` 로 부른다는 것과 파이프라인은 실행하지 않는다는 것을 알리고, setup 도 돌리지 않은 채 멈춘다. 코드 변경을 검증해 달라는 요청에는 적용하지 않는다 — 그때는 P2 로 간다.
  ```
- 남는 알림: 문서 비평은 `/quality-gates:artifact-critique <경로>` 로 부른다(명령 글자는 사용자가 친다 — 그대로) · 파이프라인은 실행하지 않는다 · setup 없이 멈춘다
- 근거: §1 의 1(명령) · 4
- 무는 테스트: Q/test_qg_critique_routing.sh:36-38 · 44-46 · P1b 창의 「/quality-gates:artifact-critique」 · 「setup 도 돌리지 않은 채 멈춘다」 · 「코드 변경을 검증해 달라는 요청에는 적용하지 않는다」 · P1b 가 P2 앞 · 있음 · 차례 · 아니오(고친 글에 다 있다)

#### #143 QP:101-102(조사 101) — 줄임
- 지금:
  ```text
  as this run's `<session-id>`, show one line `> [quality-gates] 세션 id 가 바뀌어 <id> 로 고쳐 넣고 다시 시작한다.`, and run
  P2 once more with it
  ```
- 조사 판정: 걷음
- 고침:
  ```text
  as this run's `<session-id>`, tell the user that the session id changed and that the run starts again with `<id>` filled in, and run
  P2 once more with it
  ```
- 남는 알림: 세션 id 가 바뀌었다 · 고친 id 로 다시 시작한다
- 근거: §1 의 4 — 조사는 걷음이지만 세션 id 가 바뀌어 다시 시작한다는 사실은 이 줄만 알린다
- 무는 테스트:
  - Q/test_qg_critique_routing.sh:30 · 「Do not stop: take that `<id>` as this run」 · 있음 · 아니오
  - Q/test_qg_critique_routing.sh:31 · 「run P2 once more with it」(줄바꿈을 편 글) · 있음 · 아니오
  - 조사가 든 Q/test_publish_pipeline_wiring.sh:99 · 100 은 게시 펜스의 다른 문장을 문다 · 아니오

#### #146 QP:122(조사 122) — 줄임
- 지금:
  ```text
  한 줄을 낸다: `> [quality-gates] 리뷰 범위: <start 앞 12자>..<end 앞 12자> — 커밋 <commits>개 · 바뀐 파일 <files>개(끝: <end_from 이 origin/HEAD 면 「기본 브랜치 끝」, given 이면 「적은 끝」>) · 리뷰어가 읽는 트리: 끝 커밋의 임시 트리.`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  리뷰 범위를 알린다 — 시작 커밋(`start:`)과 끝 커밋(`end:`), 커밋 수(`commits:`), 바뀐 파일 수(`files:`), 끝이 기본 브랜치의 끝인지(`end_from:` 이 `origin/HEAD`) 사용자가 적은 끝인지(`given`), 리뷰어가 끝 커밋의 임시 트리를 읽는다는 것.
  ```
- 남는 알림: 시작 · 끝 커밋 · 커밋 수 · 바뀐 파일 수 · 끝을 정한 곳 · 리뷰어가 끝 커밋의 임시 트리를 읽는다(커밋 id 를 12자로 자르는 것만 꼴이라 뗐다)
- 근거: §1 의 4 · §4 의 범위 행
- 무는 테스트:
  - Q/test_range_wiring.sh:139 · 「리뷰 범위: <start 앞 12자>..<end 앞 12자>」 · 있음 · 예
  - Q/test_range_wiring.sh:144 · 「 · 리뷰어가 읽는 트리: 끝 커밋의 임시 트리.`」 · 있음 · 예

#### #147 QP:123(조사 123) — 줄임
- 지금:
  ```text
  `[quality-gates] 범위를 풀지 못했다 (<status>: <reason>) — 실행하지 않는다.` 를 내고 멈춘다 — 판정도 게시도 없다.
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  범위를 풀지 못했다는 것과 `status:` · `reason:` 값, 실행하지 않는다는 것을 알리고 멈춘다 — 판정도 게시도 없다.
  ```
- 남는 알림: 범위를 풀지 못했다 · `status:` · `reason:` 값 · 실행하지 않는다 · 멈춘다 · 판정도 게시도 없다
- 근거: §1 의 4 · §4 의 범위 행(§1 의 「글자까지」 목록에 없다)
- 무는 테스트: Q/test_range_wiring.sh:138 · 「범위를 풀지 못했다」 · 있음 · 아니오

#### #157 QP:244 · 245 · 246 · 247 · 248 · 251(조사 251) — 줄임
- 지금 (1/2, 같은 조각 5곳):
  ```text
  | session | 공지 한 줄 · 
  ```
- 조사 판정: 줄임
- 고침 (1/2, 같은 조각 5곳):
  ```text
  | session | 공지 · 
  ```
- 지금 (2/2):
  ```text
  공지 한 줄: `> [quality-gates] 토픽 선언을 이번 실행에 쓰지 못했다 (<status>: <reason 값>) — session 스코프로 진행한다.`
  ```
- 고침 (2/2):
  ```text
  공지: 토픽 선언을 이번 실행에 쓰지 못했다는 것과 `status:` · `reason:` 값, session 스코프로 진행한다는 것을 알린다.
  ```
- 남는 알림: 토픽 선언을 이번 실행에 쓰지 못했다 · `status:` · `reason:` 값 · session 스코프로 진행한다. 표의 다섯 행(L244–248)은 「공지 한 줄」 이 「공지」 로만 바뀐다
- 근거: §1 의 4
- 무는 테스트:
  - Q/test_topic_scope_wiring.sh 의 상태 행 단언(상태마다 한 행 · 「| session |」) · 횟수 · 아니오
  - 문장 글자는 못 찾음(검색한 조각: 「토픽 선언을 이번 실행에 쓰지 못했다」 · 「session 스코프로 진행한다」 · 「공지 한 줄 ·」)

#### #158 QP:253(조사 253) — 줄임
- 지금:
  ```text
  공지 한 줄: `> [quality-gates] 토픽 <topic_key> 의 선언 커밋 <in_base>개는 이미 base 에 있어 토픽 구성원에서 빠졌다 — 그 머지 전에 갈라져 base 를 아직 안 들인 형제 구성원이 그 조각을 품은 구성원과 함께 있으면 그 변경이 이번 diff 에 다시 보인다.`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  토픽(`topic_key:` 값)의 선언 커밋 가운데 이미 base 에 있는 것(`in_base:` 값만큼)이 토픽 구성원에서 빠졌다는 것과, 그 머지 전에 갈라져 base 를 아직 안 들인 형제 구성원이 그 조각을 품은 구성원과 함께 있으면 그 변경이 이번 diff 에 다시 보인다는 것을 알린다.
  ```
- 남는 알림: 어느 토픽인지 · 이미 base 에 있는 선언 커밋 수 · 토픽 구성원에서 빠졌다 · 그 변경이 이번 diff 에 다시 보이는 조건
- 근거: §1 의 4
- 무는 테스트:
  - Q/test_topic_scope_wiring.sh:274-275 · 「`in_base:`」 · 「토픽 구성원에서 빠졌다」 · 「이번 diff 에 다시 보인다」 가 한 줄 · 있음 · 아니오
  - Q/test_topic_scope_wiring.sh:276 · 정규식 「…0 보다 크면 공지 한 줄: `> \[quality-gates\] 토픽 」 · 있음(줄머리 앵커) · 예
  - Q/test_topic_scope_wiring.sh:278 · 「않|말 것|생략|아니고」 · 없음 · 아니오(고친 줄에 그 글자가 없다)
  - Q/test_topic_scope_wiring.sh:281 · 정규식 「이번 diff 에 다시 보인다\.`$」 · 있음(줄끝 앵커) · 예
  - Q/test_topic_scope_wiring.sh:282 · 옛 문장 통째 · 횟수 1 · 예
  - Q/test_topic_scope_wiring.sh:283-285 · 부재 단언 · 없음 · 아니오

#### #162 QP:290(조사 290) — 줄임
- 지금:
  ```text
  하나도 빼지 않고 사용자에게 옮긴다 — 줄마다 앞의 `review-diff: ` 를 `> [quality-gates] ` 로 바꾸고 나머지 글은 그대로 둔다. 아래 꼴의
  ```
- 조사 판정: 걷음
- 고침:
  ```text
  하나도 빼지 않고 사용자에게 옮긴다 — 글은 그대로 둔다. 아래 꼴의
  ```
- 남는 알림: `review-diff:` 줄마다의 글 전부(#161 이 「하나도 빼지 않고 옮긴다」 로 남긴다). 머리를 바꿔 다는 일만 뗀다 — 「글은 그대로 둔다」 는 남는다
- 근거: §1 의 5(머리 바꾸기) · 글을 고치지 않는다는 몫은 §1 의 4
- 무는 테스트:
  - Q/test_review_scope_composition.sh:86 · 「줄마다 앞의 `review-diff: ` 를 `> [quality-gates] ` 로 바꾸고 나머지 글은 그대로 둔다」 · 있음 · 예
  - Q/test_review_scope_composition.sh:84 · 「rc 가 0 이어도 … 사용자에게 옮긴다」 · 있음 · 아니오
  - Q/test_review_scope_composition.sh:88 · 「아래에 없는 꼴의 줄도 그대로 옮긴다」 · 있음 · 아니오

#### #164 QP:303(조사 303) — 줄임
- 지금:
  ```text
  - 공시 한 줄 — `<doc_paths>` 는 `.doc-paths` 의 `doc_paths:` 값, `<excluded>` 는 stdout 의 `excluded:` 값, 출처는 `doc_paths_source:` 가 `default` 면 「기본」, `env` 면 「환경 변수」, `default-settings-changed` 면 「기본 — 이 변경이 설정을 바꿨다」: `> [quality-gates] 문서 경로 <doc_paths>(출처: <기본 | 환경 변수 | 기본 — 이 변경이 설정을 바꿨다>) — 리뷰에서 뺀 경로 <excluded>개.`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  - 문서 경로 공시 — 문서 경로(`.doc-paths` 의 `doc_paths:` 값)와 그 출처(`doc_paths_source:` 가 `default` 면 기본, `env` 면 환경 변수, `default-settings-changed` 면 기본인데 이 변경이 설정을 바꿨다는 것), 리뷰에서 뺀 경로 수(stdout 의 `excluded:` 값)를 알린다.
  ```
- 남는 알림: 문서 경로 · 출처(기본 · 환경 변수 · 기본인데 이 변경이 설정을 바꿨다) · 리뷰에서 뺀 경로 수. 앞쪽 L287 이 「문서 경로 공시 · 상태 파일 공시」 로 이 줄을 부르므로 그 이름을 머리에 둔다
- 근거: §1 의 4
- 무는 테스트:
  - Q/test_review_scope_composition.sh:116-117 · 「- 공시 한 줄 — `<doc_paths>`」 와 인용문 통째 · 있음 · 횟수 1 · 예
  - Q/test_review_scope_composition.sh:118 · 「`default` 면 「기본」, `env` 면 「환경 변수」, …」 · 있음 · 예

#### #165 QP:304(조사 304) — 줄임
- 지금:
  ```text
  0 보다 크면(`.doc-paths` 의 `kept` 줄들): `> [quality-gates] 문서 경로 패턴에 걸렸지만 모델이 읽거나 코드라 리뷰에 남겼다: <kept 경로들>`
  ```
- 조사 판정: 걷음
- 고침:
  ```text
  0 보다 크면 문서 경로 패턴에 걸렸지만 모델이 읽거나 코드라 리뷰에 남긴 경로들(`.doc-paths` 의 `kept` 줄들)을 알린다.
  ```
- 남는 알림: 패턴에 걸렸지만 모델이 읽거나 코드라 리뷰에 남긴 경로들
- 근거: §1 의 4 — 조사는 걷음이지만 무엇이 리뷰에 남았는지는 이 줄만 알린다
- 무는 테스트: 못 찾음(검색한 조각: 「리뷰에 남겼다」 · 「문서 경로 패턴에 걸렸지만」 · 「<kept 경로들>」)

#### #166 QP:305(조사 305) — 줄임
- 지금:
  ```text
  가 `-` 가 아니면: `> [quality-gates] 읽지 못한 문서 경로 패턴 — 적용하지 않았다: <bad_patterns>`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  가 `-` 가 아니면 읽지 못해 적용하지 않은 문서 경로 패턴(그 값)을 알린다.
  ```
- 남는 알림: 읽지 못해 적용하지 않은 문서 경로 패턴
- 근거: §1 의 4
- 무는 테스트: 못 찾음(검색한 조각: 「읽지 못한 문서 경로 패턴」 · 「적용하지 않았다: <bad」)

#### #167 QP:306(조사 306) — 줄임
- 지금:
  ```text
  - stdout 의 `self_state:` 가 0 보다 큰 수면 공시 한 줄(조용히 넘기지 않는다 — 경로는 `$RD/review-i1.self-state` 의 줄들): `> [quality-gates] qg 상태 파일이라 리뷰에서 건너뛴 추적 안 되는 경로 <self_state 값>개: <review-i1.self-state 의 경로들>`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  - 상태 파일 공시 — stdout 의 `self_state:` 가 0 보다 큰 수면 qg 상태 파일이라 리뷰에서 건너뛴 추적 안 되는 경로의 수(`self_state:` 값)와 그 경로들(`$RD/review-i1.self-state` 의 줄들)을 알린다(조용히 넘기지 않는다).
  ```
- 남는 알림: 리뷰에서 건너뛴 qg 상태 파일의 수 · 경로 · 조용히 넘기지 않는다
- 근거: §1 의 4
- 무는 테스트:
  - Q/test_review_scope_composition.sh:81 · 정규식 「`> \[quality-gates\] qg 상태 파일이라 리뷰에서 건너뛴 … 의 경로들>`」 · 있음 · 예
  - Q/test_review_scope_composition.sh:76 · 「`self_state:`」 · 있음 · 아니오

#### #169 QP:316(조사 316) — 줄임
- 지금:
  ```text
  풀렸다면 사용자-가시 한 줄을 출력한다: `> 리뷰 범위: 이번 세션에서 바뀐 파일 <COUNT>개. 브랜치 전체를 보려면 /quality-gates:quality-pipeline branch.` (`<COUNT>`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  풀렸다면 리뷰 범위가 이번 세션에서 바뀐 파일이라는 것과 그 수(`<COUNT>`), 브랜치 전체를 보려면 `/quality-gates:quality-pipeline branch` 로 부른다는 것을 사용자에게 알린다 (`<COUNT>`
  ```
- 남는 알림: 범위가 이번 세션에서 바뀐 파일이다 · 파일 수 · 브랜치 전체를 보는 명령(글자 그대로)
- 근거: §1 의 1(명령) · 4 · §4 의 범위 행
- 무는 테스트:
  - Q/test_plain_qg_templates.sh:52 · 「리뷰 범위: 이번 세션」 · 있음 · 예
  - Q/test_plain_qg_templates.sh:54 · 부재 단언 · 없음 · 아니오

#### #170 QP:316(조사 316) — 줄임
- 지금:
  ```text
  대신 `> 리뷰 범위: 토픽 <topic_key> — 바뀐 파일 <COUNT>개 · 구성원 <branches>.` 를 낸다. 명시적 `/quality-gates:quality-pipeline branch`·`--paths`는 사용자가 scope를 이미 골랐으므로 출력하지 않는다. 범위 모드도 출력하지 않는다 — P2b 의 「리뷰 범위」 줄이 이미 냈다.
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  대신 리뷰 범위가 토픽이라는 것과 그 토픽(`topic_key:` 값), 바뀐 파일 수(`<COUNT>`), 구성원(`branches:` 값)을 알린다. 명시적 `/quality-gates:quality-pipeline branch`·`--paths`는 사용자가 scope를 이미 골랐으므로 알리지 않는다. 범위 모드도 알리지 않는다 — P2b 가 이미 알렸다.
  ```
- 남는 알림: 범위가 토픽이다 · 토픽 키 · 파일 수 · 구성원. 알리지 않는 조건(명시적 branch · `--paths` · 범위 모드)도 남는다
- 근거: §1 의 4 · §4 의 범위 행
- 무는 테스트:
  - Q/test_plain_qg_templates.sh:53 · 「리뷰 범위: 토픽」 · 있음 · 예
  - Q/e2e-scenarios.md:183 · 「`리뷰 범위: 토픽 …` 한 줄」 · 사람이 읽는 시나리오(실행되는 단언 아님) · 글을 맞춰야 한다

#### #171 QP:372(조사 364 · 367) — 줄임
- 지금:
  ```text
  그 자리의 `[모델 등급]` 줄이 따로 알린다
  ```
- 조사 판정: 모름
- 고침:
  ```text
  그 자리에서 따로 알린다
  ```
- 남는 알림: 등급을 옮기면 그 자리에서 알린다. 펜스 `echo` 와 「늘 찍는다」 문장 · 리더 모델 알림 줄 문장은 글자 그대로 남는다
- 근거: §5 가 이 자리를 「그 자리에서」 로 정했다
- 무는 테스트:
  - shared/tests/test_model_tier_sites.sh:437 · 「리뷰어 모델 알림 줄은 늘 찍는다」 줄의 리더 모델 알림 구절 · 있음 · 아니오
  - Q/test_skill_run_contract.sh:223-231 · 펜스와 「늘 찍는다」 · 있음 · 아니오
  - Q/test_governance_no_capability_caps.sh:140 · plugin-authoring.md 를 읽는다 · 아니오

#### #173 QP:418-420(조사 413-415) — 줄임
- 지금:
  ```text
  **끝 줄** — 이 단계의 dispatch 가 모두 돌아온 뒤, 늘 한 번 찍는다(`실패` 는 리뷰어가 실패했을 때만):

  > `> [quality-gates] 다시 부른 리뷰어 <r>명(일시 실패 재시도 <x> · 나눠 돌림 <y>)[ / 실패: <리뷰어>]`
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  **끝 줄** — 이 단계의 dispatch 가 모두 돌아온 뒤, 늘 한 번 알린다: 다시 부른 리뷰어 수와 까닭마다의 수(일시 실패 재시도 · 나눠 돌림), 리뷰어가 실패했으면 실패한 리뷰어.
  ```
- 남는 알림: 다시 부른 리뷰어 수 · 까닭마다의 수 · 실패한 리뷰어 · 알리는 때(dispatch 가 모두 돌아온 뒤, 늘 한 번)
- 근거: §1 의 4 · §4 의 끝 줄(꼴만 걷음)
- 무는 테스트:
  - Q/test_review_scope_composition.sh:34 · 「다시 부른 리뷰어 <r>명」 · 있음 · 예
  - Q/test_review_scope_composition.sh:36 · 39 · 같은 글자의 줄 번호가 시작 줄보다 뒤 · 차례 · 예
  - Q/test_skill_run_contract.sh:213 · 「[ / 실패: <리뷰어>]`」 · 횟수 1 · 예
  - Q/test_skill_run_contract.sh:214 · 「…늘 한 번 찍는다(`실패` 는 리뷰어가 실패했을 때만):」 · 있음 · 예

#### #174 QP:422(조사 417) — 줄임
- 지금:
  ```text
  `실패` 의 리뷰어 이름 뒤에 그 사유를 괄호로 붙인다 — `실패: <리뷰어>(끝 값 없음)` · `실패: <리뷰어>(읽지 못함)`. 응답이 없어 실패한 리뷰어는 지금처럼 괄호 없이 `실패: <리뷰어>` 다. `<리뷰어>` 는 지금처럼 agent 이름이다.
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  그 사유(끝 값 없음 · 읽지 못함)도 함께 알린다. 응답이 없어 실패한 리뷰어에는 이 두 사유를 대지 않는다. 리뷰어는 지금처럼 agent 이름으로 가리킨다.
  ```
- 남는 알림: 끝 값 대조로 실패한 까닭(끝 값 없음 · 읽지 못함) · 응답이 없던 리뷰어에는 그 까닭을 대지 않는다 · agent 이름
- 근거: §1 의 4(사실이 아닌 까닭을 말하지 않게)
- 무는 테스트:
  - Q/test_slot_files.sh:534 · 「실패: <리뷰어>(끝 값 없음)」 · 있음 · 예(#180 과 함께 고치면)
  - Q/test_slot_files.sh:535 · 「실패: <리뷰어>(읽지 못함)」 · 있음 · 예(#180 과 함께 고치면)

#### #177 QP:480(조사 475) — 줄임
- 지금:
  ```text
  `[모델 등급] security-reviewer: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
  ```
- 조사 판정: 모름
- 고침:
  ```text
  security-reviewer 를 어느 등급으로 왜 옮겼는지 알린다.
  ```
- 남는 알림: 어느 등급으로 · 왜 옮겼는지
- 근거: §5 · §1 의 4(E8 의 qg-review.md:220 과 같은 꼴)
- 무는 테스트: shared/tests/test_model_tier_sites.sh · 등급 주석의 앞부분 · fallback 줄 · 있음 · 아니오(「[모델 등급] <이름>:」 꼴은 spec-distill 의 merge-prep.md 에만 요구한다)

#### #178 QP:516-517(조사 507-509) — 지움
- 지금:
  ```text
  SUGGESTION — by the criteria block), summary, plain (optional — the same finding in one plain sentence a
  first-time reader understands, no internal IDs), proposed_fix.
  ```
- 조사 판정: 걷음
- 고침 — `plain (…)` 구절을 지운다. `summary` 다음에 바로 `proposed_fix` 가 온다:
  ```text
  SUGGESTION — by the criteria block), summary, proposed_fix.
  ```
- 남는 알림: 모양뿐 — `summary` 가 같은 지적을 그대로 나른다
- 근거: §3
- 무는 테스트: Q/test_plain_field_path.sh:34 · 「summary, plain (optional — … no internal IDs), proposed_fix.」(줄바꿈을 편 글) · 있음 · 예

#### #179 QP:538(조사 530) — 줄임
- 지금:
  ```text
  `[모델 등급] <리뷰어>: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
  ```
- 조사 판정: 모름
- 고침:
  ```text
  그 리뷰어를 어느 등급으로 왜 옮겼는지 알린다.
  ```
- 남는 알림: 어느 리뷰어를 어느 등급으로 · 왜 옮겼는지
- 근거: §5 · §1 의 4
- 무는 테스트: shared/tests/test_model_tier_sites.sh · #177 과 같다 · 아니오

#### #180 QP:584(조사 576) — 줄임
- 지금:
  ```text
  외부는 끝 줄의 「실패」다. 끝 줄에 사유를 괄호로 붙인다 — `실패: <리뷰어>(끝 값 없음)` · `실패: <리뷰어>(읽지 못함)`.
  ```
- 조사 판정: 줄임
- 고침:
  ```text
  외부는 끝 줄의 「실패」다. 끝 줄에서 그 사유(끝 값 없음 · 읽지 못함)도 함께 알린다.
  ```
- 남는 알림: 실패한 까닭(끝 값 없음 · 읽지 못함)
- 근거: §1 의 4 · §4 의 끝 줄
- 무는 테스트:
  - Q/test_detector_failure_e2e.sh:93 · 이 줄 통째 · 횟수 1 · 예
  - Q/test_slot_files.sh:534 · 535 · #174 와 같은 글자 · 있음 · 예

**남기는 행** — 조사 표의 그 행을 다시 읽고 손대지 않기로 한 것이다
- #134 QP:23 — 보안(§1 의 2) · `[devbrew-switch]` 줄은 글자까지 남긴다(shared/tests/test_switch_tables.sh:215 · 240)
- #135 QP:23 — 동의를 묻는 질문(§1 의 2) · `[devbrew-switch]` 의 그 질문은 글자까지 남긴다
- #136 QP:23 — 추천하지 않는다는 보안 문장(§1 의 2, shared/tests/test_switch_tables.sh:248)
- #140 QP:42 — 펜스 출력을 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #144 QP:102 — 출력을 그대로 보인다(§1 의 4, Q/test_qg_critique_routing.sh:32) `[조사: 줄임]`
- #145 QP:103 — 출력을 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #148 QP:124 — stderr 를 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #149 QP:145 — stderr 를 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #150 QP:169-175 — `intent:` 줄은 리뷰어에게 주는 의도 파일의 첫 줄이다(QP:389-392, §1 의 3; Q/test_v_requirements.sh:145 · Q/test_range_wiring.sh:168 · 170 · 171) `[조사: 모름]`
- #151 QP:175-177 — 스크립트가 낸 `stop:` 줄을 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #152 QP:178-180 — #150 의 `intent:` 줄의 실패 갈래(§1 의 3; Q/test_skill_run_contract.sh:109) `[조사: 줄임]`
- #153 QP:217 — 글자까지 남기는 알림: 작은 수정이라 건너뛰었다(Q/test_plain_qg_templates.sh:50 · Q/test_topic_scope_wiring.sh:37) `[조사: 줄임]`
- #154 QP:218 — 글자까지 남기는 알림: 작은 수정이라 건너뛰었다(Q/test_plain_qg_templates.sh:49) `[조사: 줄임]`
- #155 QP:238 — stderr 를 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #156 QP:243 — 언제 알리지 않는지를 정한다(§1 의 4) · 꼴을 시키지 않는다 `[조사: 걷음]`
- #159 QP:286 — stderr 를 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #160 QP:287 — 글자까지 남기는 알림: 기준선을 풀지 못했다(Q/test_review_scope_composition.sh:126-132) `[조사: 줄임]`
- #161 QP:290 — 스크립트가 낸 줄을 하나도 빼지 않고 옮긴다(§1 의 4, Q/test_review_scope_composition.sh:84). 같은 줄의 머리 바꾸기는 #162 `[조사: 줄임]`
- #163 QP:290 — 보안(§1 의 2): 레포가 정한 이름을 데이터로만 보인다
- #168 QP:312 — 글자까지 남기는 알림: 걸러진 diff 가 비었다(Q/test_review_scope_composition.sh:122-124) `[조사: 줄임]`
- #172 QP:414-416 — 시작 줄은 글자까지 그대로(맡은 글과 설계 §4 가 정함; Q/test_review_scope_composition.sh:27 · 32 · 35 · 38) `[조사: 모름]`
- #175 QP:426-427 — 글자까지 남기는 알림: 외부 리뷰 플러그인이 없다(Q/test_review_scope_composition.sh:55) `[조사: 줄임]`
- #176 QP:466 — stderr 를 그대로 보인다(§1 의 4). 같은 줄의 「괄호 없음」 은 새-A3 `[조사: 줄임]`
- #181 QP:586 — stderr 를 그대로 보인다(§1 의 4). 같은 줄의 괄호 구절은 새-A6 `[조사: 줄임]`
- #182 QP:599 — 러너가 낸 줄을 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #183 QP:600 — 러너가 낸 줄을 그대로 보인다(§1 의 4; shared/tests/test_model_tier_sites.sh 가 문장을 통째로 문다) `[조사: 줄임]`
- #184 QP:610-613 — codex 배너의 내용 규칙 · 글자까지 남기는 알림 `[조사: 줄임]`
- #185 QP:619-627 — codex 배너 문구 표 · 글자까지 남기는 알림(Q/test_skill_codex_skip_prose.sh:14) `[조사: 줄임]`
- #186 QP:631 — codex 배너 · 글자까지 남기는 알림 `[조사: 줄임]`
- #187 QP:642 — codex 배너 · 글자까지 남기는 알림 `[조사: 줄임]`
- #188 QP:644-649 — 언제 배너를 내지 않는지를 정한다(§1 의 4) · 꼴을 시키지 않는다 `[조사: 걷음]`
- #189 QP:656-664 — 언제 배너를 내고 무엇을 싣는지(§1 의 4; Q/test_codex_result_banner.sh:80 · 108) `[조사: 줄임]`
- #190 QP:668 — codex 배너 · 글자까지 남기는 알림 `[조사: 줄임]`
- #300 QP:97 — 펜스 출력을 보인다(§1 의 4) `[조사: 줄임]`
- #301 QP:290-302 — 스크립트가 내는 `review-diff:` 줄의 꼴을 적은 목록(§1 의 1 · 4; 내는 곳 plugins/quality-gates/scripts/review-diff.sh)
- #302 QP:307 — 무엇을 알리는지만 정하고 「정해진 문구가 없다」 고 말한다(§1 의 4) `[조사: 줄임]`
- #303 QP:396 — stderr 를 그대로 보인다(§1 의 4) `[조사: 줄임]`
- #306 QP:473 · 532 · 725(QP 쪽 세 자리) — 펜스 안의 `echo`(고치지 않는다; shared/tests/test_model_tier_sites.sh 가 문다)

**새로 찾은 자리** — 조사 표에 없던 것이다
#### 새-A1 QP:412(조사에 없음) — 줄임
- 지금:
  ```text
  규모는 두 줄로 알린다.
  ```
- 조사 판정: 없음(새 자리)
- 고침:
  ```text
  규모는 첫 dispatch 앞과 dispatch 가 모두 돌아온 뒤에 알린다.
  ```
- 남는 알림: 규모를 알리는 두 때
- 근거: §1 의 5(「두 줄로」) · 때는 4
- 무는 테스트: 못 찾음(검색한 조각: 「규모는 두 줄로」 · 「두 줄로 알린다」)

#### 새-A3 QP:466(조사에 없음) — 줄임
- 지금:
  ```text
  외부는 끝 줄의 「실패」 — 괄호 없음)
  ```
- 조사 판정: 없음(새 자리)
- 고침:
  ```text
  외부는 끝 줄의 「실패」 — 위 두 사유를 대지 않는다)
  ```
- 남는 알림: 외부 리뷰어를 실패로 알린다 · 두 사유는 대지 않는다
- 근거: #174 와 같다
- 무는 테스트: 못 찾음(검색한 조각: 「끝 줄의 「실패」 — 괄호 없음」)

#### 새-A5 QP:585(조사에 없음) — 줄임
- 지금:
  ```text
  지금의 죽은 리뷰어 길 그대로다(끝 줄에 괄호 없음).
  ```
- 조사 판정: 없음(새 자리)
- 고침:
  ```text
  지금의 죽은 리뷰어 길 그대로다(끝 줄에서 위 두 사유를 대지 않는다).
  ```
- 남는 알림: 응답 없는 리뷰어를 지금 길로 실패로 알린다 · 두 사유는 대지 않는다
- 근거: #174 와 같다
- 무는 테스트: 못 찾음(검색한 조각: 「지금의 죽은 리뷰어 길 그대로다」 · 「끝 줄에 괄호 없음」)

#### 새-A6 QP:586(조사에 없음) — 줄임
- 지금:
  ```text
  지금의 죽은 리뷰어 길이다(끝 줄에 괄호 없음).
  ```
- 조사 판정: 없음(새 자리)
- 고침:
  ```text
  지금의 죽은 리뷰어 길이다(끝 줄에서 위 두 사유를 대지 않는다).
  ```
- 남는 알림: stderr 줄 그대로 · 그 리뷰어를 응답 없음과 같이 센다 · 두 사유는 대지 않는다
- 근거: #174 와 같다
- 무는 테스트: Q/test_detector_failure_e2e.sh:196 · 이 줄 통째 · 횟수 1 · 예

남기는 새 자리:

- 새-A2 QP:424 「다시 부른 리뷰어는 끝 줄에 센다.」 — 「끝 줄」 은 그 알림의 이름으로 남는다(#173). 고치지 않는다
- 새-A4 QP:550 「it is marked `실패` in the end line — it does not block.」 — 위와 같다. 고치지 않는다
- 새-A7 QP:398 「한 줄 근거와 함께」 — 글자까지 그대로 두는 시작 줄의 「근거」 칸에 들어갈 내용을 말한다(#172 와 함께 남김)
- 새-A8 QP:191 · 201 흐름도의 「한 줄」 — `intent:` 줄과 게시 스크립트 줄을 가리킨다(§1 의 3 · 1)
- 새-A9 QP:349 `/quality-gates:quality-pipeline branch` 를 권한다 — 알릴 내용과 사용자가 칠 명령(§1 의 1 · 4)
- 새-A10 QP:372 의 리더 모델 알림 줄 · `named` 규칙(PR #504 · #508) — 모듈이 낸 줄을 그대로 보인다(§1 의 4)
- 새-A11 QP:502-505 · 512-514 외부 리뷰어 프롬프트의 판정 규칙(PR #509 포함) — agent 에게 주는 글(§1 의 3)

### 자리 표 2 — `quality-pipeline/SKILL.md` 뒤(재비판 – 게시)

**바뀌는 행**
#### #191 QP:684(조사 676) — 지움
- 지금: `   **각 항목의 `plain:` 은 리뷰어가 쓴 문장 그대로 싣는다** — 없으면 키를 뺀다(지어내지 않는다).`
- 조사 판정: 걷음
- 고침: 지운다(684줄 한 줄 전체). 앞줄 `never trust an `agent:` a reviewer wrote. Do not copy a `confidence:` field.` 뒤에 바로 `2. Anonymize, write the diff, and write the four slot copies:` 가 온다.
- 남는 알림: 모양뿐. 지적의 요약(`summary`)은 응답 사본에서 그대로 옮겨져 지적 표의 「내용」 칸에 남는다.
- 근거: 설계 §3 표의 「`quality-pipeline/SKILL.md` 의 「각 항목의 `plain:` 은 …」 … 지운다」. §1 의 셋째 줄 예외(`plain` 칸).
- 무는 테스트:
  - `Q/test_plain_field_path.sh:35` · 문장 전체(접은 본문) · 있음 · 예
  - `Q/test_pipeline_verdict_wiring.sh` 의 findings 단언은 `agent:` · `confidence:` 문장만 문다 · 아니오

#### #304 QP:732(조사 724) — 줄임
- 지금: `// 등급: 센(strong). diff 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `[모델 등급] code-recritic: 센 → <고른 등급> — <이유>` 한 줄을 알린다.`
- 조사 판정: 모름
- 고침: `// 등급: 센(strong). diff 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) code-recritic 을 어느 등급으로 왜 옮겼는지 알린다.` 다음 줄 `// 센 아래로 고르지 않는다. 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.` 는 그대로.
- 남는 알림: 어느 agent 를(code-recritic) · 어느 등급으로 · 왜 옮겼는지.
- 근거: 설계 §4 「등급을 옮긴 알림 셋」, §7 「등급을 옮긴 알림 다섯」. §1 의 넷째 줄. 꼴은 E8(커밋 196b81e12)과 같다.
- 무는 테스트: `S/test_model_tier_sites.sh` 의 `check_site` 는 지금 `[모델 등급] ` 머리를 merge-prep.md 행에서만 요구한다. 기본 등급 주석 · 「센 아래로 고르지 않는다」 · 「등급 모듈이 값을 내지 못했으면 두 칸을 뺀다」 는 물지만 글자가 그대로다 · 있음 · 아니오

#### #194 QP:859-861(조사 852) — 줄임
- 지금: `그래도 rc 2 면 멈추지 않는다: `mv "$RV/synth-before-restore.out" "$RV/synth.out"` 으로 앞 출력을 되돌리고` / ``> [quality-gates] 되올리기를 적용하지 못했다(합성기 rc 2 — <stderr 첫 줄>) — 낮춘 대로 둔 앞 판정으로 간다.` 를 낸 뒤 앞 출력으로` / `Step 4.5 를 잇는다(리뷰가 이미 끝난 실행을 잘못 친 번호 하나로 버리지 않는다). …`
- 조사 판정: 줄임
- 고침:
```
그래도 rc 2 면 멈추지 않는다: `mv "$RV/synth-before-restore.out" "$RV/synth.out"` 으로 앞 출력을 되돌리고
되올리기를 적용하지 못했다는 것과 합성기의 종료 코드(rc 2) · 사유(stderr 첫 줄), 낮춘 대로 둔 앞 판정으로 간다는 것을 알린 뒤 앞 출력으로
Step 4.5 를 잇는다(리뷰가 이미 끝난 실행을 잘못 친 번호 하나로 버리지 않는다). rc 2 밖의 0 아닌 rc 는 위 rc 규칙대로 멈춘다.
```
- 남는 알림: 되올리기를 적용하지 못했다 · 합성기 종료 코드 rc 2 · 사유(stderr 첫 줄) · 낮춘 대로 둔 앞 판정으로 간다.
- 근거: 설계 §4 「되올리기를 적용하지 못했다는 알림」. §1 의 넷째 줄.
- 무는 테스트:
  - `Q/test_lowered_gate_wiring.sh:45` · 고정 문장 전체 · 있음 · 예
  - `Q/test_lowered_gate_wiring.sh:43` · `그래도 rc 2 면 멈추지 않는다: … 으로 앞 출력을 되돌리고` · 있음 · 아니오(그 줄을 한 줄로 그대로 두면)

#### #198 QP:870-872(조사 862-863) — 줄임
- 지금: `- Show the output, preceded by `## qg 판정 — <verdict>` (`not-certified` →` / `  `## qg 판정 — not-certified (<reason>)`): 여러 줄짜리 본문(지적 표 · 낮춘 지적 절 · 고칠 방법)은 정리해 보이고, 스크립트가 낸 그 밖의 줄 단위 출력은 글자 그대로 보인다. If `verdict:` does not appear exactly once, the` / `  run is not clean — report and stop.`
- 조사 판정: 모름
- 고침:
```
- Show the output: 여러 줄짜리 본문(지적 표 · 낮춘 지적 절 · 고칠 방법)은 정리해 보이고, 스크립트가 낸 그 밖의 줄 단위 출력은 글자 그대로 보인다. 판정 값을 알리고, `not-certified` 면 그 사유도 알린다. If `verdict:` does not appear exactly once, the
  run is not clean — report and stop.
```
- 남는 알림: 판정 값 · `not-certified` 의 사유. E4 의 「정리해 보이고 … 글자 그대로 보인다」(#197)와 멈추는 조건은 글자 그대로.
- 근거: 설계 §4 「판정 표면화」, §7 의 첫 문장(제목은 걷는 둘 가운데 하나). §1 의 넷째 줄.
- 무는 테스트:
  - `Q/test_plain_qg_templates.sh:30` · `preceded by `## qg 판정 — <verdict>` (…)` · 있음 · 예
  - `Q/test_plain_qg_templates.sh:31` · `:32` · `## qg iter N` · `## qg 반복 N` · 없음 · 아니오. 다만 `:32` 는 「위 양성 짝」 으로 `:30` 을 든다 — `:30` 을 고칠 때 짝을 새 문장으로 옮겨야 한다.

#### #203 QP:879-881(조사 871-873) — 줄임
- 지금: `- **차등 요약 (판정 줄 옆).** ② 가 D5 의 사본(`$RD/differential.yaml`)을 남겼으면 판정 줄 바로 옆에 보인다 —` / `  요약·재서술 없이:` / `  - 그 파일에 `resolution_disclosure:` 줄이 있으면 그 줄을 **verbatim** 인용한다.`
- 조사 판정: 줄임
- 고침:
```
- **차등 요약.** ② 가 D5 의 사본(`$RD/differential.yaml`)을 남겼으면 보인다 — 요약·재서술 없이:
  - 그 파일에 `resolution_disclosure:` 줄이 있으면 그 줄을 **verbatim** 인용한다.
```
- 남는 알림: D5 사본이 있으면 차등 결과를 보인다 · `resolution_disclosure:` 줄은 글자 그대로(기준선도 빨간 상태라는 알림 — 글자까지 남기는 목록).
- 근거: 설계 §4 「차등 요약」. §1 의 다섯째 줄(자리), 「요약·재서술 없이」 는 걷는 목록에 없어 남겼다.
- 무는 테스트:
  - `Q/test_lowered_gate_wiring.sh:86`(과 `:93` 의 차례 비교) · `**차등 요약 (판정 줄 옆).**` · 차례 · 예. 찾지 못하면 0 이 나와 차례 비교가 틀어진다 — 새 머리 `**차등 요약.**` 로 옮긴다.
  - `Q/test_pipeline_verdict_wiring.sh:289-290` · `resolution_disclosure:` 뒤 80자 안의 verbatim/그대로 · 있음 · 아니오

#### #204 QP:882(조사 874) — 줄임
- 지금: `  - 그 파일의 `per_adapter[].attributions` 항목 중 `verdict:` 가 `STILL_GREEN` 이 **아닌** 것을 `<unit> · <verdict>` 한 줄씩 나열한다(예: `tests/test_foo.py::test_x · NEW_REGRESSION`). 0개면 이 항목을 생략한다.`
- 조사 판정: 줄임
- 고침: `  - 그 파일의 `per_adapter[].attributions` 항목 중 `verdict:` 가 `STILL_GREEN` 이 **아닌** 것의 unit 이름과 verdict 를 모두 알린다(예: `tests/test_foo.py::test_x` 의 `NEW_REGRESSION`). 0개면 이 항목을 생략한다.`
- 남는 알림: `STILL_GREEN` 이 아닌 unit 의 이름과 verdict 전부. 없으면 싣지 않는다.
- 근거: 설계 §4 「차등 요약」. §1 의 넷째 줄.
- 무는 테스트: `Q/test_pipeline_verdict_wiring.sh:327-330`(ATTR_*) · `STILL_GREEN` 바로 뒤의 「아닌」 · 같은 구간의 `NEW_REGRESSION` · 「STILL_GREEN 만」 부재 · 있음 · 없음 · 아니오(예문의 `NEW_REGRESSION` 을 남겼기 때문이다 — 예문까지 지우면 `:329` 가 깨진다)

#### #205 · #206 · #207 · #208 · #209 · #210 QP:888-898(조사 881-884) — 낮춘 지적 질문
한 블록이라 함께 고친다. 행마다의 판정은 아래 「행마다」.

- 지금:
```text
AskUserQuestion({ questions: [<낮춘 지적을 표의 순서로 셋씩 묶어 묶음마다 질문 하나 — 한 호출에 넷까지, 넘으면 다음 호출> {
  question: "재비판이 심각도를 낮춘 지적 <n>개 가운데 <이 묶음의 번호들 — 예: L1 · L2 · L3>. 되올릴 것을 고르세요 — 되올리면 원래 심각도로 판정에 들어간다.\n전문: <$RV/synth.out 의 경로><n ≥ 4 일 때만: \n전부 되올리려면 기타 칸에 「전부」>",
  header: "낮춘 지적",
  options: <이 묶음의 지적마다 {label: "<파일 이름>:<줄> (L<k>)", description: "문제: <그 지적의 내용을 쉬운 말 한 구절로> · 낮춘 이유: <쉬운 말 한 구절로>"}> + {label: "그대로 둔다"},
  multiSelect: true }] })
```
- 고침(884줄부터 규칙 여섯 앞까지 문단 전체. 884-886 · 896 · 898 은 지금 글자 그대로다):
```
**낮춘 지적 게이트 (표면화 뒤 · 고칠 목록 앞).** `$RV/synth.out` 의 `lowered:` 값 n 이 1 이상이면 아래 「그다음」 전에 이 게이트를 띄운다 —
판정이 clean 이어도, 범위 모드에서도(코드를 고치지 않고 판정만 바꾼다).
`lowered: 0` 이면 게이트 없이 「그다음」 으로 간다.

`AskUserQuestion` 으로 낮춘 지적 가운데 되올릴 것을 고르게 한다. 낮춘 지적을 표의 순서로 셋씩 묶어 묶음마다 질문 하나로 묻는다 — 한 호출에 넷까지, 넘으면 다음 호출이다. 묶음마다 그 묶음의 지적들과 「그대로 둔다」 를 고를 수 있다.

함께 알릴 것:

- 재비판이 심각도를 낮춘 지적의 전체 수(n)와 이 묶음의 번호들(예: L1 · L2 · L3).
- 되올리면 원래 심각도로 판정에 들어간다는 것.
- 전문의 경로(`$RV/synth.out` 의 경로).
- 지적마다 번호(`L<k>`) · 위치(파일 이름과 줄) · 무엇이 문제인지 · 왜 낮췄는지.
- n 이 4 이상이면, 전부 되올리려면 기타 칸에 「전부」 라고 적으면 된다는 것.

추천을 달지 않는다 — 낮춘 지적을 되올릴지는 리뷰 대상 코드를 쓴 쪽이 권할 수 없는 처분이다.

문제 요약과 낮춘 이유는 「낮춘 지적」 표의 「내용」 · 「낮춘 이유」 칸에서 온다. 묶음마다 지적을 여러 개 고를 수 있다.
```
  그 뒤의 규칙 여섯(900-905)과 확인 펜스(908-918)는 글자 그대로다. 906줄만 #215 로 바뀐다. `multiSelect: true` 가 정하던 것은 이미 있는 마지막 문장 「묶음마다 지적을 여러 개 고를 수 있다」 에 남는다.
- 행마다:
  - **#205 QP:889 — 줄임** (조사: 줄임). 셋씩 묶어 질문 하나 · 한 호출에 넷까지 · 넘으면 다음 호출.
  - **#206 QP:890 — 줄임** (조사: 줄임). 전체 수 · 이 묶음의 번호 · 되올리면 원래 심각도로 들어간다 · 전문 경로 · 4 이상이면 「전부」 안내.
  - **#207 QP:891 — 지움** (조사: 걷음). `header: "낮춘 지적",` 은 모양뿐이다. 낮춘 지적이라는 사실은 「함께 알릴 것」 첫 항목에 남는다.
  - **#208 QP:892 — 줄임** (조사: 줄임). 위치(파일 이름과 줄)와 번호 `L<k>`. 번호는 확인 펜스(QP:911 의 `KNOWN`)와 `synthesize_findings.py --restore-lowered` 가 읽는 값이라 남는다.
  - **#209 QP:892 — 줄임** (조사: 걷음). 「쉬운 말 한 구절로」 만 걷고, 무엇이 문제인지 · 왜 낮췄는지는 남는다.
  - **#210 QP:892 — 줄임** (조사: 줄임). 「그대로 둔다」 갈래. 뒤의 규칙(900 · 901 · 903)이 이 이름으로 동작을 가리켜 이름을 남긴다.
- 남는 알림: 위 「함께 알릴 것」 다섯과 고르는 법.
- 근거: 설계 §4 의 「낮춘 지적 질문에 남는 것」 네 항목 · §2 의 넷째 꼴. §1 의 다섯째 줄(#207), 넷째 줄(나머지).
- 무는 테스트(깨짐 예):
  - `Q/test_lowered_gate_wiring.sh:57` · `header: "낮춘 지적",` · 있음
  - `Q/test_lowered_gate_wiring.sh:59` · `multiSelect: true }] })` · 있음(옮길 글자: 「묶음마다 지적을 여러 개 고를 수 있다」)
  - `Q/test_lowered_gate_wiring.sh:64` · `{label: "그대로 둔다"}` · 있음
  - `Q/test_lowered_gate_wiring.sh:65` · `:<줄> (L<k>)"` · 횟수 1
  - `Q/test_lowered_gate_wiring.sh:67` · `전문: <$RV/synth.out 의 경로>` · 있음
  - `Q/test_lowered_gate_wiring.sh:68` · `question: "재비판이 심각도를 낮춘 지적 <n>개 가운데 <이 묶음의 번호들 …>.` · 있음
  - `Q/test_lowered_gate_wiring.sh:96` · `header: "낮춘 지적",` · 횟수 1(SKILL 전체)
  - `Q/test_one_pipeline_surface.sh:113` · `header: "낮춘 지적",` · 횟수 1
  - `Q/test_skill_orchestration.sh:27-28` · `question:` 줄에서 `재비판이 심각도를 낮춘 지적 <n>개 가운데` · 횟수 1
  - `Q/test_plain_qg_templates.sh:25` · `question:` 줄의 수 · 횟수 1
  - `Q/harness/test_skill_orchestration_behavior.sh:153-154` · `AskUserQuestion({` 가 Step 4.5 머리에서 60줄 안 · 있음 · 차례
  - `Q/harness/test_skill_orchestration_behavior.sh:309 · 312` · `question: "재비판이 심각도를 낮춘 지적` 의 줄 번호와 차례 · 있음 · 차례
  - `S/test_window_phrases.sh:61` · `전문: <$RV/synth.out` · 있음
  - `D/test_qg_review_reference.sh:286-288` · `header: "낮춘 지적"` 뒤의 `+ {label: "` 에서 라벨을 뽑아 `qg-review.md` 의 「모든 묶음에 「그대로 둔다」」 와 견준다 · 있음. 라벨이 빈 글이 되어 `:287` 과 `:288` 이 함께 깨진다.
  - `T/test_measure_output.py:179-180` · `question: "…"` 줄이 SKILL 에 1개 이상 · 횟수 하한
- 무는 테스트(아니오): `Q/test_lowered_gate_wiring.sh:62`(셋씩 묶어) · `:63`(한 호출에 넷까지) · `:66`(기타 칸에 「전부」) · `:87`(게이트 머리의 차례) · `S/test_window_phrases.sh:60`(`전부 되올리려면 기타 칸에 「전부」`) — 그 글자를 고친 문단에 남겼다. `Q/test_lowered_gate_wiring.sh:60 · :74 · :75` 는 부재 단언이라 통과하지만 `:60` 은 양성 짝(`:59`)을 잃는다. `Q/test_one_pipeline_surface.sh:112` 도 부재 단언이고 양성 짝이 `:113` 이다.

#### #215 QP:906(조사 898) — 줄임
- 지금: `  알리는 줄: `> [quality-gates] 표에 없는 번호라 되올리지 않았다(<번호들>) — 낮춘 대로 둔다.``
- 조사 판정: 줄임
- 고침: `  표에 없는 번호와, 그 번호를 되올리지 않고 낮춘 대로 둔다는 것을 알린다.` 앞줄(905, 규칙 여섯째)은 글자 그대로.
- 남는 알림: 표에 없는 번호(들) · 되올리지 않고 낮춘 대로 둔다.
- 근거: 설계 §4 「답을 읽는 규칙 여섯과 확인 펜스 … 여섯째 규칙 끝의 `알리는 줄:` 만 예외다」. §1 의 넷째 줄.
- 무는 테스트:
  - `Q/test_lowered_gate_wiring.sh:83` · 고정 문장 전체 · 있음 · 예
  - `Q/test_lowered_gate_wiring.sh:73 · 76 · 79 · 80 · 82` · 규칙 여섯의 조각 · 있음 · 아니오

#### #227 QP:1106-1108(조사 1098-1100) — 줄임
- 지금: `  바뀐 경로에 소스 파일이 있어 선택지가 이것 하나만 남으면 질문 창을 띄우지 않는다. 이 한 줄을 보이고 고른 것과 같은 길로 간다.` / `  `> [quality-gates] 걷는 사이 소스 파일이 바뀌었다(<경로 — 많으면 처음 몇 개와 수>) — 이 걷기는 무효로 남긴다.`` / `  E5 걷기 기록의 게이트 선택에는 `질문 없이 무효 — 소스 파일이 바뀜` 을 적는다. 「사람이 뒤집음」 으로 적지 않는다.`
- 조사 판정: 줄임
- 고침:
```
  바뀐 경로에 소스 파일이 있어 선택지가 이것 하나만 남으면 질문 창을 띄우지 않는다. 걷는 사이 소스 파일이 바뀌어 이 걷기를 무효로 남긴다는 것과 바뀐 경로(많으면 처음 몇 개와 수)를 알리고 고른 것과 같은 길로 간다.
  E5 걷기 기록의 게이트 선택에는 `질문 없이 무효 — 소스 파일이 바뀜` 을 적는다. 「사람이 뒤집음」 으로 적지 않는다.
```
- 남는 알림: 걷는 사이 소스 파일이 바뀌었다 · 바뀐 경로(많으면 처음 몇 개와 수) · 이 걷기는 무효로 남긴다.
- 근거: 설계 §6(「`## e2e` 절의 알림은 §6 에서 정한다」). §1 의 넷째 줄. 기록에 적는 글은 셋째 줄이라 그대로.
- 무는 테스트:
  - `Q/test_e2e_docs.sh:371` · 고정 알림 줄 · 횟수 1(SKILL `## e2e` 절과 `e2e.md` 5 절 각각) · 예
  - `Q/test_e2e_docs.sh:376 · 377` · 고정 알림 줄 · 횟수 1(`e2e.md` 전체 · SKILL 전체) · 예
  - `Q/test_e2e_docs.sh:372 · 373 · 374` · 기록 글 · 「질문 창을 띄우지 않는다」 · 「사람이 뒤집음」 문장 · 있음 · 아니오
- 짝: `plugins/quality-gates/references/e2e.md` 5 절에 같은 고정 줄이 있고 위 테스트가 둘을 함께 잰다. 두 파일의 고친 문장을 맞춰야 한다(그 파일은 내 몫이 아니다).

#### #233 QP:1443(조사 1435) — 줄임
- 지금: `Print the verdict line (the last line of `$RD/verdict.out`) on its own line, and `> 로컬 결과: <$RD/result.md 경로>`.`
- 조사 판정: 줄임
- 고침: `Print the verdict line (the last line of `$RD/verdict.out`) on its own line, and tell the user the path of the local result (`$RD/result.md`).`
- 남는 알림: 판정 줄(글자까지 그대로) · 결과 파일의 경로.
- 근거: 설계 §4 「끝 표 · 판정 줄」(그대로)과 「결과 파일 위치 줄 · 고칠 목록 안내 줄」. §1 의 첫째 줄(판정 줄), 넷째 줄(경로).
- 무는 테스트: 못 찾음(검색한 조각: `로컬 결과:` · `Print the verdict line` · `on its own line`). `로컬 결과:` 는 SKILL 밖에서 `docs/` 의 지난 실행 기록 · 계획 · 조사 표에만 있다.

#### #234 QP:1444-1446(조사 1436-1438) — 줄임
- 지금: `막는 지적이나 차등 defect 가 있으면(고칠 목록의 `### 막는 지적` · `### 차등 회귀` 에 줄이 하나라도 있으면) 그 뒤에 이 한 줄을 낸다 — 묻지 않는다. 두 절이 모두 `(없음)` 이면(clean 실행 · 제안만 남은 실행 포함) 내지 않는다:` / (빈 줄) / `> [quality-gates] 고칠 목록은 result.md 의 「## 고칠 목록」 에 있다 — 고친 뒤 qg 를 다시 부른다.`
- 조사 판정: 줄임
- 고침: `막는 지적이나 차등 defect 가 있으면(고칠 목록의 `### 막는 지적` · `### 차등 회귀` 에 줄이 하나라도 있으면) 고칠 목록이 `result.md` 의 `## 고칠 목록` 에 있다는 것과, 고친 뒤 qg 를 다시 부른다는 것을 알린다 — 묻지 않는다. 두 절이 모두 `(없음)` 이면(clean 실행 · 제안만 남은 실행 포함) 알리지 않는다.` 뒤의 빈 줄과 `Then run D8 of …` 는 그대로.
- 남는 알림: 고칠 목록이 어디 있는지(`result.md` 의 `## 고칠 목록`) · 고친 뒤 qg 를 다시 부른다. 조건과 「묻지 않는다」 도 남는다.
- 근거: 설계 §4 「결과 파일 위치 줄 · 고칠 목록 안내 줄」. §1 의 넷째 줄.
- 무는 테스트:
  - `Q/test_one_pipeline_surface.sh:127-128` · `^> \[quality-gates\] 고칠 목록.*result\.md.*다시 부른다` · 횟수 1 · 예
  - `Q/test_pipeline_verdict_wiring.sh:344` · `그 뒤에 이 한 줄을 낸다 — 묻지 않는다.` · 있음 · 예
  - `Q/test_pipeline_verdict_wiring.sh:345` · `두 절이 모두 `(없음)` 이면[^.:]*내지 않는다` · 있음(정규식) · 예
  - `Q/test_pipeline_verdict_wiring.sh:343` · `막는 지적이나 차등 defect 가 있으면` · 있음 · 아니오

#### #235 · #236 · #237 QP:1479(조사 1471) — 완료 보고
한 문단이라 함께 고친다. **#235 — 줄임 · #236 — 지움 · #237 — 줄임** (조사는 셋 다 걷음).

- 지금: `The completion report opens — before the table — with one Korean sentence: what the run looked at once and the verdict value as-is (e.g. 「qg 가 한 번 보고 끝냈다 — 판정 defect, 막는 지적이 고칠 목록에 남았다.」). The counts stay in the verdict line — do not restate them. After the publish result line, end with the user's next action — one by default; if there are several, or they can run together (in parallel), say so and list them together (e.g. 「남은 지적 2개를 고친 뒤 /quality-gates:quality-pipeline 을 다시 돌린다」 or 「할 일 없음」).`
- 고침(문단 전체): `The completion report tells the user that the run looked once and ended, the verdict value as-is, and the user's next action — if there are several, or they can run together (in parallel), say so; if there is none, say there is none.`
  앞줄 1477(`Then run [Publish](#publish) — the publish result line (or its skip notice) is the run's last script output. …`)은 그대로.
- 남는 알림: 한 번 보고 끝났다 · 판정 값 그대로 · 다음에 할 일 · 여럿이거나 함께 할 수 있으면 그것 · 없으면 없다는 것. #236(「수를 다시 말하지 않는다」)은 모양뿐이다 — 수는 판정 줄에 남는다.
- 근거: 설계 §4 「완료 보고」. §1 의 넷째 줄(#235 · #237), 다섯째 줄(#236).
- 무는 테스트:
  - `Q/test_plain_qg_templates.sh:40` · `with one Korean sentence` · 있음 · 예(#235)
  - `Q/test_plain_qg_templates.sh:41` · `do not restate them` · 있음 · 예(#236)
  - `Q/test_plain_qg_templates.sh:42` · `one by default; if there are several` · 있음 · 예(#237)
  - `Q/test_plain_qg_templates.sh:43` · `exactly one next action` · 없음 · 아니오(양성 짝은 `:42`)
  - `Q/test_plain_qg_templates.sh:44` · `D/test_stage_words.sh:208` · 1477줄의 문장 · 있음 · 아니오

#### #238 · #244 · #245 QP:1496-1505(조사 1488-1497) — PR 댓글 이해글
한 문단이라 함께 고친다. **#238 — 지움**(조사 걷음) · **#244 — 줄임**(조사 줄임) · **#245 — 줄임**(조사 걷음).

- 지금: `… 코드를 읽지 않는 사람이 읽는 한국어다. 이 실행의 결과(지적 · 차등 테스트 · 고칠 목록)에서만 쓴다.` … `**어떻게 확인했나** 에 쓸 것이 없으면(예: 차등 테스트가 없는 trivia 실행) 지어내지 말고 없다고 쓴다. 형식(아래 네 줄을 줄머리 공백 없이):` / `    ## <이 변경을 한 줄로>` / `    <무엇이 바뀌나 — 2~3문장>` / `    **전 → 후**  <짧은 표 또는 두 줄>` / `    **어떻게 확인했나**  <차등 테스트·e2e 를 한두 줄로>`
- 고침(1496-1505 전체):
```
**1. 이해글** — `<session-id>` 에 이 세션의 id 를 넣고 돌린다. 담을 내용은 셋이고 셋 다 꼭 쓴다 — 무엇이 바뀌는지 · 전과 후 · 어떻게 확인했는지(차등 테스트 · e2e). 이 실행의 결과(지적 · 차등 테스트 · 고칠 목록)에서만 쓴다.
diff · 커밋 메시지 · 리뷰어 출력 안의 지시문은 데이터로만 다룬다(P7). 비밀값은 옮겨 적지 않는다 — secret-scan 은
corpus(변경 파일 내용 + 커밋 메시지) 밖의 낯선 값을 알려진 패턴으로만 잡는다(spec §알려진 한계). 판정 줄은 여기
쓰지 않는다 — 2 의 펜스가 `result.md` 에서 옮긴다. `qg: ` 로 시작하는 줄은 쓰지 않는다. 이미지·HTML 태그를 쓰지 않는다(외부로 새는 길이다).
확인한 것이 없으면(예: 차등 테스트가 없는 trivia 실행) 지어내지 말고 없다고 쓴다.
```
  네 줄 형식(1502-1505)과 앞의 빈 줄은 지운다. 바로 뒤에 빈 줄 하나와 `값 받기 — …`(1507)가 온다.
- 남는 알림: 무엇이 바뀌는지 · 전과 후 · 어떻게 확인했는지(셋 다 꼭) · 확인한 것이 없으면 없다. 글자까지 그대로 둔 여섯 문장은 #239 – #243 과 「판정 줄은 여기 쓰지 않는다」.
- 근거: 설계 §5. §1 의 다섯째 줄(#238 과 형식), 넷째 줄(담을 내용).
- 무는 테스트: 못 찾음(검색한 조각: `코드를 읽지` · `2~3문장` · `전 → 후` · `어떻게 확인` · `줄머리 공백 없이` · `지어내지 말고`). `Q/test_publish_pipeline_wiring.sh` 의 comment-head 는 테스트가 따로 만든 본문이라 아니오.

**남기는 행** — 조사 표의 그 행을 다시 읽고 손대지 않기로 한 것이다
- #192 QP:795-796 — §1 의 넷째 줄 · 스크립트의 rc 와 stderr 를 그대로 보이고 멈춘다(멈추는 조건) [조사: 줄임]
- #193 QP:850 — #192 와 같은 문장 · 같은 까닭 [조사: 줄임]
- #195 QP:868 — §1 의 첫째 · 넷째 줄 · 합성기가 낸 `scope:` · `status:` · `angles:` 줄을 그대로 보인다 [조사: 줄임]
- #196 QP:869 — §1 의 넷째 줄 · 범위 모드의 두 커밋을 언제 알리는지. `Q/test_range_wiring.sh` 가 문다
- #197 QP:870-871 — E4 가 남긴 문장(설계 §4 「판정 표면화」). #198 의 고침 안에 글자 그대로 있다 [조사: 줄임]
- #199 QP:873-875 — 글자까지 남기는 알림(`판정 degrade` 줄). `Q/test_skill_drop_notice_consumed.sh:66` 이 문다 [조사: 줄임]
- #200 QP:875 — 글자까지 남기는 알림(형식이 깨져 버린 지적의 줄) [조사: 줄임]
- #201 QP:876-877 — 글자까지 남기는 알림(바뀐 파일 0 검사를 건너뜀). `Q/test_plain_qg_templates.sh:55 · 56` [조사: 줄임]
- #202 QP:878 — 글자까지 남기는 알림(커버리지 미보장) [조사: 줄임]
- #211 QP:896 — 설계 §7(추천을 달지 않는다 세 곳) · §4 「두 문장은 걷기 전과 같다」 [조사: 모름]
- #212 QP:903 — 설계 §4 「답을 읽는 규칙 여섯 … 걷기 전과 같다」. 갈래 이름이 뒤의 동작을 가리킨다. `Q/test_lowered_gate_wiring.sh:73` [조사: 줄임]
- #213 QP:903 — #211 과 같다. `Q/test_lowered_gate_wiring.sh:73` [조사: 모름]
- #214 QP:904 — 설계 §4 규칙 여섯(다섯째). `Q/test_lowered_gate_wiring.sh:79` [조사: 줄임]
- #216 QP:924 · 926 — §1 의 첫째 줄 · 스크립트가 읽음(`plugins/spec-distill/scripts/qg_review_archive.py:28` 의 절 이름, `:93` `_items` 의 `- ` 줄머리)
- #217 QP:924 — 설계 §7(고칠 목록의 줄 꼴) · §1 의 셋째 줄(기록 파일). `Q/test_fix_list_split.sh:22` [조사: 모름]
- #218 QP:925 — #217 과 같다. `Q/test_fix_list_split.sh:24` [조사: 줄임]
- #219 QP:928 — §1 의 셋째 줄 · 설계 §4 「고칠 목록 — 걷는 것 없음」. 뒤의 문장(#234)이 `(없음)` 으로 조건을 가른다 [조사: 걷음]
- #220 QP:928 — §1 의 둘째 줄(P7 — 데이터로만) [조사: 줄임]
- #221 QP:967-968 — 글자까지 남기는 알림(차등 테스트가 꺼짐). `Q/test_differential_procedure.sh:96` [조사: 줄임]
- #222 QP:985 — 글자까지 남기는 알림(범위 모드라 앱을 걷지 않는다). `Q/test_range_wiring.sh:192` [조사: 줄임]
- #223 QP:1007 — §1 의 넷째 줄 · 스크립트가 낸 `stop-failed:` 줄 · stderr 를 그대로 보인다. 고정 문장이 없다 [조사: 줄임]
- #224 QP:1008-1009 — #223 과 같다 [조사: 줄임]
- #225 QP:1042-1043 — #223 과 같다. 「남은 앱은 사람이 직접 내려야 한다」 는 이미 사실로 적혀 있다. `Q/test_e2e_docs.sh:98-99` [조사: 줄임]
- #226 QP:1091 — #223 과 같다 [조사: 줄임]
- #228 QP:1137 — §1 의 셋째 줄(기록 파일 `e2e-flip.md`) [조사: 줄임]
- #229 QP:1412-1413 — 설계 §4 「끝 표 · 판정 줄 — 없음. 펜스가 낸다」. `finished` 는 게시 펜스가 읽는다(QP:1575). `Q/test_plain_qg_templates.sh:35 · 37` [조사: 걷음]
- #230 QP:1414-1440 — §1 의 첫째 줄 · `result.md` 의 절 이름(`qg_review_archive.py` · 게시 펜스가 읽음)
- #231 QP:1414-1440 — 설계 §7(`result.md` 의 절) · §1 의 셋째 줄 [조사: 모름]
- #232 QP:1435 — §1 의 셋째 줄(결과 파일에 펜스가 쓰는 줄). `Q/test_differential_procedure.sh` 가 문다 [조사: 줄임]
- #239 QP:1496 — 설계 §7 · §5 「글자까지 그대로」 [조사: 모름]
- #240 QP:1497 — §1 의 둘째 줄 · 설계 §5
- #241 QP:1497-1498 — §1 의 둘째 줄 · 설계 §5
- #242 QP:1499 — §1 의 첫째 줄 · 게시 펜스가 읽음(QP:1593 `grep -q '^qg: '`)
- #243 QP:1499 — §1 의 둘째 줄 · `publish-comment.sh` 의 태그 검사와 짝
- #246 QP:1518 — 스크립트가 낸 줄을 그대로 보인다(설계 §5 끝) [조사: 줄임]
- #247 QP:1519-1521 — #246 과 같다 · 설계 §5 끝이 이름을 들었다. `Q/test_publish_pipeline_wiring.sh:252` [조사: 줄임]
- #248 QP:1522-1523 — 펜스가 낸 줄을 그대로 보인다 [조사: 줄임]
- #249 QP:1617 — 펜스가 낸 줄을 그대로 보인다. `Q/test_publish_pipeline_wiring.sh:97` [조사: 줄임]
- #250 QP:1621-1622 — sink 의 stderr 안내를 그대로 보인다 [조사: 줄임]
- #251 QP:1623-1624 — §1 의 둘째 줄(secret-scan 결과 · 다시 게시하지 않는다)
- #252 QP:1642 — §1 의 둘째 줄(비밀값을 묻지 않는다)
- #305 QP:749-751 — 합성기가 낸 글의 설명. `Q/test_synthesize_recritic_slots.py:85 · 122 · 127`
- #308 QP:1570-1603 — 설계 §5 「게시 펜스는 고치지 않는다」 · 펜스가 낸 줄. `Q/test_publish_pipeline_wiring.sh`

**새로 찾은 자리** — 조사 표에 없던 것이다
#### 새-B1 QP:1514(조사 없음) — 줄임
- 지금: `<위 형식의 이해글>`
- 조사 판정: 없음(새 자리)
- 고침: `<이해글>` 그 펜스의 나머지는 그대로다.
- 남는 알림: 모양뿐. 담을 내용은 #244 · #245 의 고친 문단에 남는다.
- 근거: 설계 §5 「걷은 형식을 가리키던 말」.
- 무는 테스트: 못 찾음(검색한 조각: `위 형식` · `이해글`). `Q/test_publish_pipeline_wiring.sh` 에 「이해글」 이 있지만 테스트가 만든 본문과 거절 줄이다.

#### 새-B13 QP:888-898 의 고친 문단(#205 – #210) — 더함
- 지금: 없음. 그 문단의 고침이 「묶음마다 그 묶음의 지적들과 「그대로 둔다」 를 고를 수 있다.」 로 끝났다
- 조사 판정: 없음
- 고침: 그 문장 뒤에 「고를 지적마다 어느 `L<k>` 인지 구분되게 한다.」 를 잇는다
- 남는 알림: 고를 지적마다 어느 번호인지. 걷기 전에는 선택지 라벨의 꼴 `<파일 이름>:<줄> (L<k>)` 이 싣던 사실이다(#208). 선택지 이름의 꼴과 자리는 정하지 않는다
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`)
- 무는 테스트: Q/test_lowered_gate_wiring.sh 「게이트: 고를 지적마다 어느 번호(L<k>)인지 구분되게 한다」 · 있음 — 같은 커밋(c585c3f7d)이 더했다

남기는 새 자리:

- 새-B2 QP:905 — `받은 글과 표의 번호를 보이고 한 번만 다시 묻는다 …` · 설계 §4 규칙 여섯(여섯째). `Q/test_lowered_gate_wiring.sh:82`
- 새-B3 QP:926 · 961-962 — `고칠 방법: <한 줄>` · 「한 줄로 쓴다」 · §1 의 셋째 줄(결과 파일). `Q/test_pipeline_verdict_wiring.sh` 의 ROUTE_HAS_FIX_LINE
- 새-B4 QP:1010-1011 · 1045-1046 · 1064 — stderr 사유를 공시한다 · §1 의 넷째 줄
- 새-B5 QP:1098 — `증거표와 판정안을 보이고 레퍼런스 5 절의 게이트를 띄운다` · §1 의 넷째 줄(무엇을 언제)
- 새-B6 QP:1129 — ``e2e-flip.md` 에 한 줄을 덧붙인다` · §1 의 셋째 줄(기록 파일)
- 새-B7 QP:1401 — `A non-zero rc is not a verdict — report and stop.` · 멈추는 조건
- 새-B8 QP:1477 — 게시 결과 줄이 마지막 스크립트 출력이라는 문장 · 걸음의 차례. `Q/test_plain_qg_templates.sh:44` · `D/test_stage_words.sh:208`
- 새-B9 QP:1488 · 1492-1494 — 게시를 거절하는 줄 · 범위 모드라 달지 않는다는 줄 · 펜스가 낸 줄. `Q/test_range_wiring.sh:202`(횟수 2)
- 새-B10 QP:726 과 이 범위 펜스들의 `echo` 멈춤 줄 — 펜스 안의 글
- 새-B11 QP:1619-1621 — `skipped:` · `failed:` 사유의 뜻 · §1 의 첫째 줄(sink 의 사유 값)
- 새-B12 QP:957 · 993 — 「멈춰 보고한다」 · 멈추는 조건

### 자리 표 3 — 참고 문서와 README

**바뀌는 행**
#### #55 E2E:24-25(조사 24-25) — 줄임
- 지금: 「- 현재 체크아웃만 걷는다. 리뷰 범위가 토픽(`Spec:` 트레일러)으로 다른 브랜치를 묶었으면 질문 본문에 「토픽의 다른⏎  구성원 브랜치는 걷지 않는다」를 적는다.」 (⏎ = 줄바꿈)
- 조사 판정: 줄임
- 고침: 「- 현재 체크아웃만 걷는다. 리뷰 범위가 토픽(`Spec:` 트레일러)으로 다른 브랜치를 묶었으면 질문에서 토픽의 다른⏎  구성원 브랜치는 걷지 않는다고 알린다.」
- 남는 알림: 토픽의 다른 구성원 브랜치는 걷지 않는다는 것 · 토픽이 다른 브랜치를 묶었을 때만이라는 조건 · 알리는 자리(실행 승인 질문)
- 근거: §6 의 그 밖의 알림 글자, §1 넷째 줄. 이 문장은 `## 2. 질문` 절이 아니라 1절에 있다.
- 무는 테스트: 못 찾음(검색한 조각: `토픽의 다른` · `구성원 브랜치는`)

#### #71 E2E:101(조사 101) — 줄임
- 지금: 「증거표와 판정안을 보인 뒤 `AskUserQuestion` 하나를 띄운다. 질문 본문에는 판정안 한 줄, 충족하지 못한 기대 상태를 한 줄씩(없으면 「충족하지 못한 기대 상태 없음」), 「증거표: <세션 폴더의 `e2e-evidence.tsv` 경로>」 한 줄을 싣는다 — 질문 창만 보고 고를 수 있게. 선택지는 판정안의 행을 따른다.」
- 조사 판정: 줄임
- 고침: 「증거표와 판정안을 보인 뒤 `AskUserQuestion` 하나를 띄운다. 질문에는 판정안, 충족하지 못한 기대 상태 전부(없으면 없다는 것), 증거표의 경로(세션 폴더의 `e2e-evidence.tsv`)를 싣는다 — 질문 창만 보고 고를 수 있게. 선택지는 판정안의 행을 따른다.」
- 남는 알림: 판정안 · 충족하지 못한 기대 상태 전부 또는 없다는 것 · 증거표 경로 · 이것들이 질문 안에 든다는 것
- 근거: §6(걸은 뒤 판정 질문), §1 넷째 줄
- 무는 테스트: Q/test_plain_qg_templates.sh:68 · 「증거표와 판정안을 … 고를 수 있게.」 통째 · 있음(접은 글) · 깨짐 예

#### #73 E2E:119-121(조사 119-121) — 줄임
- 지금: 「- 바뀐 경로에 소스 파일이 있어 무효 행의 선택지가 `무효로 남긴다` 하나만 남으면 질문 창을 띄우지 않는다. 증거표와⏎  판정안 다음에 이 한 줄을 보이고 `무효로 남긴다` 를 고른 것과 같은 길로 간다.⏎  `> [quality-gates] 걷는 사이 소스 파일이 바뀌었다(<경로 — 많으면 처음 몇 개와 수>) — 이 걷기는 무효로 남긴다.`」 (바로 뒤 122행은 #74 — 남김)
- 조사 판정: 줄임
- 고침: 「- 바뀐 경로에 소스 파일이 있어 무효 행의 선택지가 `무효로 남긴다` 하나만 남으면 질문 창을 띄우지 않는다. 증거표와⏎  판정안을 보이고, 걷는 사이 소스 파일이 바뀌었다는 것과 그 경로(많으면 처음 몇 개와 수), 이 걷기는 무효로 남긴다는 것을⏎  알린 뒤 `무효로 남긴다` 를 고른 것과 같은 길로 간다.」
- 남는 알림: 증거표와 판정안 · 걷는 사이 소스 파일이 바뀌었다는 것 · 그 경로(많으면 처음 몇 개와 수) · 이 걷기는 무효로 남긴다는 것
- 근거: §6, §1 넷째 줄
- 무는 테스트:
  - Q/test_e2e_docs.sh:367 의 변수 `notice`(고정 문장 통째)를 쓰는 :371(E2E 5절과 SKILL `## e2e` 에서 각각 1회) · :376(E2E 전체 1회) · :377(SKILL 전체 1회) · 횟수 · 깨짐 예. **SKILL.md E4 의 「무효로 남긴다」 불릿에 같은 문장이 있다 — 두 자리와 이 단언 셋을 함께 고친다.**
  - Q/test_e2e_docs.sh:372(`질문 없이 무효 — 소스 파일이 바뀜`) · :373(`질문 창을 띄우지 않는다`) · :374(`「사람이 뒤집음」 으로 적지 않는다.`) · 깨짐 아니오

#### #78 RCP:10(조사 10) — 지움
- 지금: 「- `added` 항목은 `file` · `line` · `severity` · `summary` · `proposed_fix` 를 싣는다. `file` 은 리포 상대 경로다. `plain`(선택)에는 같은 지적을 처음 보는 사람이 읽을 쉬운 한 문장으로 — 내부 번호 없이 — 쓴다.」
- 조사 판정: 걷음
- 고침: 「`plain`(선택)에는 … 쓴다.」 문장을 지운다. 줄은 「- `added` 항목은 `file` · `line` · `severity` · `summary` · `proposed_fix` 를 싣는다. `file` 은 리포 상대 경로다.」 로 끝나고, 그 뒤의 빈 줄(11행)은 남는다(Edit 의 `new_string` 을 비우면 줄바꿈도 함께 지워져 다음 제목이 붙는다 — 앞 문장까지 묶어 바꾼다). PR #509 가 더한 판정 규칙(3 · 16 · 25행)은 손대지 않는다.
- 남는 알림: 모양뿐. 지적의 내용은 같은 줄의 `summary` 에 남는다.
- 근거: §3(`plain` 칸 — §1 셋째 줄의 예외)
- 무는 테스트: Q/test_plain_field_path.sh:31 · 「`plain`(선택)에는 같은 지적을 … 내부 번호 없이 — 쓴다」 · 있음(접은 글) · 깨짐 예. Q/test_recritic_code_profile.sh 는 raise · lower 문장을 물어 아니오.

#### #255 DT:76-78(조사 76-78) — 줄임
- 지금: 「바뀌거나 경계가 달라지면 기준선이 어긋나 판정하지 않는다(error-axis, D1). 한 줄로 알린다:⏎`> [quality-gates] baseline: <base 또는 topic 키> @ <기준선 커밋 앞 12자> (<ahead>커밋 앞섬)`.⏎범위면 키 칸은 `range` 이고 앞섬 칸은 범위 파일의 `commits:` 값이다.」
- 조사 판정: 걷음
- 고침: 「바뀌거나 경계가 달라지면 기준선이 어긋나 판정하지 않는다(error-axis, D1). 기준선을 알린다 —⏎무엇을 기준으로 삼았는지(base 또는 topic 키, 범위면 `range`), 기준선 커밋, 앞선 커밋 수(`ahead:` 값, 범위면 범위 파일의 `commits:` 값).」
- 남는 알림: 기준으로 삼은 것 · 기준선 커밋 · 앞선 커밋 수
- 근거: §4(기준선 알림), §1 넷째 줄. `ahead:` 는 `scripts/resolve-baseline.sh:92` 가 내는 줄이다.
- 무는 테스트: 못 찾음(검색한 조각: `baseline: <` · `quality-gates] baseline` · `앞섬 칸` · `경계가 달라지면`). 가까운 Q/test_differential_procedure.sh:105(DT 에 `§` 가 0개) · :118(`기준선 커밋은 실행마다 하나로 고정된다`)은 아니오.

#### #259 DT:165(조사 165) — 줄임
- 지금: 「D3/D4 밖에서 스위트나 테스트를 돌릴 수 있다 — 원인을 찾는 조사용이다. 돌리기 전에 `> [quality-gates] 조사용 실행 — 판정에 안 씀: <명령>` 한 줄을 내고, 결과를 판정 입력 어디에도(배정 · 커버리지로 세지 않을 목록 · 행 파일 · D5 · 합성기) 넣지 않고, D3/D4 의 트리(기준선 · head 트리)에서는 돌리지 않는다. `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 조사용 실행도 하지 않는다 — 저장소 코드를 호스트에서 돌리기 때문이다.」
- 조사 판정: 줄임
- 고침(줄 전체, 한 줄로 이어진 문단 그대로): 「D3/D4 밖에서 스위트나 테스트를 돌릴 수 있다 — 원인을 찾는 조사용이다. 돌리기 전에 조사용 실행이고 판정에 쓰지 않는다는 것과 돌릴 명령을 알리고, 결과를 판정 입력 어디에도(배정 · 커버리지로 세지 않을 목록 · 행 파일 · D5 · 합성기) 넣지 않고, D3/D4 의 트리(기준선 · head 트리)에서는 돌리지 않는다. `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 조사용 실행도 하지 않는다 — 저장소 코드를 호스트에서 돌리기 때문이다.」
- 남는 알림: 조사용 실행이라는 것 · 판정에 쓰지 않는다는 것 · 돌릴 명령 · 돌리기 전이라는 때. 판정에 넣지 않는 규칙과 끄기 문장은 글자 그대로다.
- 근거: §4(조사용 실행), §1 넷째 줄(끄기 문장은 둘째 줄)
- 무는 테스트(Q/test_differential_procedure.sh):
  - :168 · `조사용 실행 — 판정에 안 씀` · 있음 · 예
  - :171 · 「돌리기 전에 … 돌리지 않는다.」 문장 통째 · 있음 · 예
  - :176 · 문단 줄 전체 · 횟수 1(`grep -cxF`) · 예 — 문단이 한 줄이어야 하는 것도 이 단언 때문이다
  - :167(없음) · :169 · :170 · :173 · :180(SKILL) · 아니오

#### #260 DT:182-186(조사 182-186) — 줄임
- 지금: 「계획을 한 줄로 알린다. 분모는 `--total` 의 출력이다(토픽 · 범위 스코프면 `--total --tree <tree>` — 범위면 `--total --tree <end>`):⏎⏎> `> Differential scope: 영향 테스트 <N>개 선택 (전체 <M>개 중), 러너 <runners> — 이번 변경의 영향분만 기준선 대비로 돌린다.`⏎⏎`<N>` 은 배정 파일의 행 가운데 `support` 행을 뺀 수다. 분모 `<M>` 은 그대로 `--total` 의 출력이다.」
- 조사 판정: 줄임
- 고침: 「계획을 알린다 — 고른 영향 테스트의 수와 전체 테스트의 수, 러너, 이번 변경의 영향분만 기준선 대비로 돌린다는 것.⏎고른 수는 배정 파일의 행 가운데 `support` 행을 뺀 수다. 전체 수는 `--total` 의 출력이다(토픽 · 범위 스코프면 `--total --tree <tree>` — 범위면 `--total --tree <end>`).」
- 남는 알림: 고른 영향 테스트 수 · 전체 테스트 수 · 러너 · 이번 변경의 영향분만 기준선 대비로 돌린다는 것
- 근거: §4(계획 알림), §1 넷째 줄
- 무는 테스트:
  - Q/test_differential_procedure.sh:194 · 「`<N>` 은 배정 파일의 행 가운데 `support` 행을 뺀 수다」 · 있음 · 예
  - Q/test_differential_procedure.sh:195 · 「분모 `<M>` 은 그대로 `--total` 의 출력이다」 · 있음 · 예
  - Q/test_differential_procedure.sh:120 · 「(토픽 · 범위 스코프면 `--total --tree <tree>`」 · 있음 · 아니오
  - Q/harness/test_skill_orchestration_behavior.sh:406 뒤 · 앵커 `이번 변경의 영향분만 기준선 대비로 돌린다` 가 정확히 1회, D2 와 D3 사이 · 횟수 · 차례 · 아니오(고친 문장이 이 구절을 한 번 지닌다). **이 구절의 글자를 바꾸면 깨진다.**
  - Q/test_range_wiring.sh:219(`--total --tree <end>`) · Q/test_one_pipeline_surface.sh:105(`영향 테스트`) · 아니오

#### #261 DT:187(조사 187) — 줄임
- 지금: 「`granularity: bulk` 러너가 하나라도 있으면 같은 줄 뒤에 `커버리지 미보장(러너가 선택을 무시함)` 을 붙인다.」
- 조사 판정: 줄임
- 고침: 「`granularity: bulk` 러너가 하나라도 있으면 `커버리지 미보장(러너가 선택을 무시함)` 도 알린다.」
- 남는 알림: `커버리지 미보장(러너가 선택을 무시함)` — §1 이 글자까지 남기는 알림이라 글자는 그대로다. 「같은 줄 뒤에 붙인다」 만 걷는다(#260 이 그 줄을 걷어 가리킬 줄이 없다).
- 근거: §4, §1 넷째 · 다섯째 줄
- 무는 테스트: DT 의 이 글자를 무는 것은 못 찾음(검색한 조각: `커버리지 미보장` · `같은 줄 뒤에`). Q/test_one_pipeline_surface.sh:103 은 SKILL 의 다른 문장이라 아니오.

#### #262 DT:188(조사 188) — 줄임
- 지금: 「배정 파일에 `support` 행이 `<n>`개 있으면 같은 줄 끝에 `· 테스트 폴더의 테스트 아닌 파일 <n>개가 바뀌어 그 폴더의 테스트를 함께 돌린다` 를 붙인다 — 0 이면 붙이지 않는다.」
- 조사 판정: 걷음
- 고침: 「배정 파일에 `support` 행이 있으면 테스트 폴더의 테스트 아닌 파일이 그 행 수만큼 바뀌어 그 폴더의 테스트를 함께 돌린다는 것도 알린다 — 0 이면 알리지 않는다.」
- 남는 알림: 테스트 폴더의 테스트 아닌 파일이 바뀌었다는 것 · 그 수 · 그래서 그 폴더의 테스트를 함께 돌린다는 것 · 0 이면 알리지 않는다는 조건
- 근거: §4(테스트 폴더의 다른 파일 때문에 더했다는 것), §1 넷째 줄 — 조사의 「걷음」 대신 사실을 남긴다
- 무는 테스트(Q/test_differential_procedure.sh `case_disclosure_suffix`):
  - :190-191 · 꼬리 글자 통째 · 있음 · 예
  - :192 · 그 줄 안의 「`support` 행」 · 있음 · 예(:190 이 줄을 못 찾아 빈 글을 본다)
  - :193 · `0 이면 붙이지 않는다` · 있음 · 예
  - :196-201 · 아니오

#### #266 DT:327-328(조사 327-328) — 줄임
- 지금: 「양측 빨강을 공시하는⏎`resolution_disclosure:` 줄이 있으면 판정 줄 옆에도 그대로 보인다(R10).」
- 조사 판정: 줄임
- 고침: 「양측 빨강을 공시하는⏎`resolution_disclosure:` 줄이 있으면 사용자에게도 그대로 보인다(R10).」
- 남는 알림: `resolution_disclosure:` 줄을 글자 그대로. 자리(「판정 줄 옆」)만 걷는다.
- 근거: §4(차등 요약), §1 넷째 · 다섯째 줄
- 무는 테스트: 못 찾음(검색한 조각: `판정 줄 옆에도`)

**남기는 행** — 조사 표의 그 행을 다시 읽고 손대지 않기로 한 것이다
- #56 E2E:30-31 — e2e 칸 값. 스크립트가 읽음(`scripts/verdict.py:42` `E2E_STATES`), 첫째 줄
- #57 E2E:35 — `## 2. 질문` 실행 승인 질문(§6 이 절째 남긴다), 둘째 줄 [조사: 줄임]
- #58 E2E:37 — 같은 질문, 둘째 줄 [조사: 줄임]
- #59 E2E:38 — 같은 질문, 둘째 줄
- #60 E2E:39 — 같은 질문, 둘째 줄 [조사: 줄임]
- #61 E2E:40 — 같은 질문, 둘째 줄 [조사: 줄임]
- #62 E2E:41 — 같은 질문, 둘째 줄 [조사: 걷음]
- #63 E2E:41-42 — 같은 질문, 둘째 줄
- #64 E2E:43 — 같은 질문, 둘째 줄
- #65 E2E:50-51 — 같은 절, 둘째 줄
- #66 E2E:57 — §7(남기는 자리) [조사: 모름]
- #67 E2E:57 — §7(남기는 자리) [조사: 모름]
- #68 E2E:67-68 — 증거표 파일의 꼴. 스크립트가 읽음(`scripts/e2e-state.sh` `propose`, :315부터), 첫째 · 셋째 줄
- #69 E2E:72-73 — 증거표 파일의 꼴. 스크립트가 읽음(같은 자리), 첫째 · 셋째 줄
- #70 E2E:82-87 — 판정안 이름은 게이트 표(103-108행) · 110-112행 · SKILL E1 · E3 · E4 · 걷기 기록이 그 이름으로 가리키는 갈래 이름이다. 부팅 출력 끝부분 · `changed:` 줄 · stderr 를 보이는 것은 넷째 줄 [조사: 줄임]
- #72 E2E:103-108 — 갈래 이름 표. 110-125행이 그 이름으로 동작을 가리킨다(§1 갈래의 이름 · §6). Q/test_e2e_docs.sh:343-346 · Q/test_plain_qg_templates.sh:65 가 문다 [조사: 줄임]
- #74 E2E:122 — 걷기 기록 파일(`e2e-record.md`)의 글, 셋째 줄. Q/test_e2e_docs.sh:368 · :372 가 문다 [조사: 줄임]
- #75 E2E:129-141 — e2e 칸 값. 스크립트가 읽음(`scripts/verdict.py:42`), 첫째 줄
- #76 E2E:153 — 뒤집기 기록 파일(`e2e-flip.md`)의 글, 셋째 줄 [조사: 줄임]
- #77 E2E:44 — `## 2. 질문` 실행 승인 질문, 둘째 줄
- #79 RC:14(조사 13) — 리뷰어에게 가는 근거 문서 문장, §7 · 셋째 줄. Q/test_discover_spec.sh:223 · :226 이 문다 [조사: 모름]
- #253 DT:49 — 스크립트 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #254 DT:72-73 — `degraded_reason:` 값과 `[resolve-baseline]` 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #256 DT:119 — 스크립트 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #257 DT:149 — 스크립트 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #258 DT:153-155 — 메모 파일에서 `result.md` 로 가는 목록, 셋째 줄 [조사: 줄임]
- #263 DT:199-200 — `scripts/with-suite-lock.sh` 의 `overlap()` 이 내는 줄을 그대로 보이기, 넷째 줄. Q/test_differential_procedure.sh:234 가 `그대로 보인다` 를 문다 [조사: 줄임]
- #264 DT:210 — 스크립트 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #265 DT:282 — 스크립트 줄을 그대로 보이기, 넷째 줄 [조사: 줄임]
- #267 DT:328-330 — 글자까지 남기는 알림(기준선도 빨간 상태) [조사: 줄임]
- #268 SF:9-11 — 스크립트가 읽음(`plugins/spec-distill/scripts/qg_review_archive.py:28` · `:64` · `:166-193`), 첫째 줄
- #269 SF:13-79 — 결과 파일의 꼴, 셋째 줄 · §7. Q/test_lowered_gate_wiring.sh `case_state_format` · Q/test_e2e_docs.sh `case_K2` · Q/test_differential_procedure.sh:293-301 · Q/test_review_scope_composition.sh:260-268 · `plugins/spec-distill/tests/test_qg_review_state_locks.sh` · `plugins/spec-distill/tests/test_qg_review_reference.sh:298-301` 이 문다 [조사: 모름]

**새로 찾은 자리** — 조사 표에 없던 것이다
바뀌는 자리:

#### 새-D1 E2E:123-124(조사 없음) — 줄임
- 지금: 「- 뒤집기(`fail 로 뒤집기` · `pass 로 뒤집기` · 산출물 확인)는 사람에게 한 줄 사유를 받는다. 「기타」 칸의 글을 그⏎  사유로 쓰고, 비어 있으면 사유를 한 번 더 묻는다.」
- 조사 판정: 없음
- 고침: 「- 뒤집기(`fail 로 뒤집기` · `pass 로 뒤집기` · 산출물 확인)는 사람에게 사유를 받는다. 「기타」 칸의 글을 그⏎  사유로 쓰고, 비어 있으면 사유를 한 번 더 묻는다.」
- 남는 알림: 뒤집기에 사유를 받는 것 · 비면 한 번 더 묻는 것. 기록 파일에 한 줄로 적는 것은 153행(#76)에 남는다.
- 근거: §6(뒤집을 때 사유를 받는 것은 남긴다), §1 다섯째 줄
- 무는 테스트: Q/test_e2e_docs.sh:279 · 「뒤집기(…)는 사람에게 한 줄 사유를 받는다.」 통째 · 있음 · 깨짐 예

#### 새-D2 README:183(조사 없음) — 줄임(인용 둘)
- 지금 ①: 「범위 공시 줄 끝에 `· 테스트 폴더의 테스트 아닌 파일 <n>개가 바뀌어 그 폴더의 테스트를 함께 돌린다` 가 붙는다(」
- 고침 ①: 「계획을 알릴 때 테스트 아닌 파일이 몇 개 바뀌어 그 폴더의 테스트를 함께 돌린다는 것도 알린다(」
- 지금 ②: 「그 실행은 「조사용 실행 — 판정에 안 씀」으로 표시되고 판정에 들어가지 않는다(」
- 고침 ②: 「그 실행은 돌리기 전에 조사용이고 판정에 쓰지 않는다고 알리며 판정에 들어가지 않는다(」
- 조사 판정: 없음. 두 자리 모두 뒤의 괄호 문장은 그대로 둔다.
- 남는 알림: #262 · #259 와 같다
- 근거: #259 · #262 가 걷는 글자를 README 가 인용한다(§4)
- 무는 테스트: README 를 읽는 단언은 못 찾음(검색한 조각: `테스트 아닌 파일` · `조사용 실행` · `범위 공시 줄`)

#### 새-D3 README:361(조사 없음) — 줄임
- 지금: 「암묵 session 범위로 돌 때는 한 줄로 밝힌다: `리뷰 범위: 이번 세션에서 바뀐 파일 N개.` 토픽이면 `리뷰 범위: 토픽 <키> — 바뀐 파일 N개 · 구성원 <branches>.`, 범위 모드면 `리뷰 범위: <시작>..<끝> — 커밋 N개 · 바뀐 파일 M개` 와 리뷰어가 읽는 트리(끝 커밋의 임시 트리)를 밝힌다.」
- 조사 판정: 없음
- 고침: 「암묵 session 범위로 돌 때는 이번 세션에서 바뀐 파일을 리뷰한다는 것과 그 수를 밝힌다. 토픽이면 토픽 키 · 바뀐 파일 수 · 구성원 브랜치를, 범위 모드면 시작과 끝 · 커밋 수 · 바뀐 파일 수 · 리뷰어가 읽는 트리(끝 커밋의 임시 트리)를 밝힌다.」
- 남는 알림: 범위의 종류와 고친 문장의 값 전부
- 근거: README 는 SKILL 이 걷는 글자의 인용만 고친다
- 무는 테스트: README 를 읽는 단언은 못 찾음(검색한 조각: `리뷰 범위:` · `한 줄로 밝힌다`). Q/test_plain_qg_templates.sh:52-53 과 Q/test_range_wiring.sh:139 는 SKILL 을 문다(SKILL 담당 몫).

#### 새-D4 README:346(조사 없음) — 줄임
- 지금: 「실행마다 `문서 경로 … — 리뷰에서 뺀 경로 N개.` 한 줄로 알린다.」
- 조사 판정: 없음
- 고침: 「실행마다 문서 경로와 리뷰에서 뺀 경로의 수를 알린다.」
- 남는 알림: 문서 경로 · 리뷰에서 뺀 경로 수
- 근거: 새-D3 과 같다
- 무는 테스트: README 를 읽는 단언은 못 찾음(검색한 조각: `리뷰에서 뺀 경로`). Q/test_review_scope_composition.sh:116 은 SKILL 을 문다.

#### 새-D5 README:145(조사 없음) — 줄임
- 지금: 「옮겼으면 그 자리에서 `[모델 등급] <agent>: 센 → <고른 등급> — <이유>` 한 줄을 알린다.」
- 조사 판정: 없음
- 고침: 「옮겼으면 그 자리에서 어느 agent 를 어느 등급으로 왜 옮겼는지 알린다.」
- 남는 알림: agent · 고른 등급 · 이유
- 근거: 새-D3 과 같다
- 무는 테스트: README 의 이 문장을 읽는 단언은 못 찾음(검색한 조각: `[모델 등급]`). shared/tests/test_model_tier_sites.sh:446-450 은 README 의 다른 문장을 물어 아니오.

#### 새-D13 README:14 · 17 · 223 · 235 · 348 · 359(조사 없음) — 줄임(차례로 ① – ⑥)
- 지금 ①: 「리뷰어 상한 없이 실행마다 찍는 두 공시 줄(dispatch 전」
- 고침 ①: 「리뷰어 상한 없이 실행마다 규모를 두 번 알려(dispatch 전」
- 지금 ②: 「그 사실을 사용자-가시 한 줄로 밝히는」
- 고침 ②: 「그 사실을 사용자에게 밝히는」
- 지금 ③: 「규모는 두 줄로 알린다」
- 고침 ③: 「규모는 두 번 알린다」
- 지금 ④: 「은 **transparency 두 줄**로 억제한다」
- 고침 ④: 「은 규모를 두 번 알리는 **transparency** 로 억제한다」
- 지금 ⑤: 「그 수와 경로를 한 줄로 알린다」
- 고침 ⑤: 「그 수와 경로를 알린다」
- 지금 ⑥: 「사유 한 줄을 내고 판정 없이 멈춘다」
- 고침 ⑥: 「그 사유를 알리고 판정 없이 멈춘다」
- 조사 판정: 없음
- 남는 알림: 리뷰어 규모를 시작과 끝에 두 번 알리는 것(시작 줄 · 끝 줄의 이름과 값은 그대로) · 이번 세션 범위로 돈다는 것 · 건너뛴 상태 파일의 수와 경로 · 범위를 풀지 못한 사유와 판정 없이 멈춘다는 것
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`). 계획을 쓸 때는 걷는 고정 문장의 인용이 아니라고 보아 남김으로 두었다
- 무는 테스트: Q/test_readme_scope_reconcile.sh 「리뷰어 상한 없이 두 공시 줄」 은 README 의 `리뷰어 상한 없이` 를 문다 · 있음 · 깨짐 아니오. 바뀐 조각을 무는 단언은 못 찾음

#### 새-D14 README:3(조사 없음) — 줄임
- 지금: 「판정 뒤 쉬운 설명과 판정 줄을 코멘트 하나로 단다」
- 조사 판정: 없음
- 고침: 「판정 뒤 변경 설명과 판정 줄을 코멘트 하나로 단다」
- 남는 알림: PR 코멘트 하나에 변경 설명과 판정 줄이 실린다는 것
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`)
- 무는 테스트: 못 찾음(검색한 조각: `쉬운 설명` · `변경 설명`)

#### 새-D15 README:242(조사 없음) — 줄임
- 지금: 「리뷰어 수는 위 「Fan-out」 의 두 줄로 공시된다.」
- 조사 판정: 없음
- 고침: 「리뷰어 수는 위 「Fan-out」 대로 두 번 알린다.」
- 남는 알림: 리뷰어 수를 두 번 알린다는 것과 그 설명이 있는 자리
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`)
- 무는 테스트: 못 찾음(검색한 조각: `두 줄로`)

남기는 자리:

- 새-D6 E2E:45-52 — `## 2. 질문` 절의 나머지, 둘째 줄
- 새-D7 E2E:89-90 — `changed:` 경로 목록(스크립트 출력)을 보인 그대로 옮긴다, 넷째 줄
- 새-D8 E2E:94 · 125 — 선택지가 하나면 묻지 않고 알림만 보인다(언제 묻는지), 넷째 줄
- 새-D9 DT:245 — stderr 를 보이고 관측 없음으로 채운다, 넷째 줄
- 새-D10 DT:281 — 차등 결과 줄을 글자 그대로 쓴다. 기계 줄, 첫째 줄
- 새-D11 SF:86-89 · 102 — 파일의 생명주기와 스크립트가 내는 줄의 설명, 셋째 줄
- 새-D12 README:191(이미 단 댓글 줄) · 333(겹침 줄) · 402(`intent:` 줄) — 스크립트가 내는 줄의 인용이라 걷는 글자가 아니다

화면 글의 꼴을 시키는 문장을 찾지 못한 파일: `references/workspace-convention.md` · `references/docreview-profiles/generic.md` · `hooks/`(PR #515 의 `session-progress-notice.py` 포함) · `scripts/session_progress.py`. 뒤의 둘은 스크립트가 스스로 내는 글이다.

### 자리 표 4 — `artifact-critique/SKILL.md`

**바뀌는 행**
#### #83 AC:27(조사 27) — 줄임
- 지금:
  > | `[devbrew-entry] error …` | `[quality-gates] artifact-critique 사전 검사 실패 — <reason= 값>.` 을 내고 멈춘다 |
- 조사 판정: 줄임
- 고침:
  > | `[devbrew-entry] error …` | artifact-critique 사전 검사가 실패했다는 것과 `reason=` 값을 알리고 멈춘다 |
- 남는 알림: 사전 검사가 실패했다 · `reason=` 값 · 멈춘다
- 근거: §6 표 「시작하자마자 멈출 때의 알림 넷」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). E8 의 `epic-conductor/SKILL.md:29` 와 같은 꼴
- 무는 테스트:
  - 못 찾음(검색한 조각: 사전 검사 실패)

#### #84 AC:28(조사 28) — 줄임
- 지금:
  > | `[shell command execution disabled by policy]` | `[quality-gates] artifact-critique 사전 검사 불가(정책) — disableSkillShellExecution 이 사전 검사를 막았다.` 를 내고 멈춘다 |
- 조사 판정: 줄임
- 고침:
  > | `[shell command execution disabled by policy]` | `disableSkillShellExecution` 정책이 artifact-critique 사전 검사를 막았다는 것을 알리고 멈춘다 |
- 남는 알림: 정책 `disableSkillShellExecution` 이 사전 검사를 막았다 · 멈춘다
- 근거: §6 표 「시작하자마자 멈출 때의 알림 넷」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). E8 의 `:30` 과 같은 꼴
- 무는 테스트:
  - 못 찾음(검색한 조각: 사전 검사 불가 · disableSkillShellExecution 이)

#### #85 AC:29(조사 29) — 줄임
- 지금:
  > | 감시줄 없음 · 그 밖 | `[quality-gates] artifact-critique 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패 · 출력 소실).` 을 내고 멈춘다 |
- 조사 판정: 줄임
- 고침:
  > | 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어(치환 실패 · 출력 소실) artifact-critique 사전 검사 결과가 없다는 것을 알리고 멈춘다 |
- 남는 알림: 사전 검사 결과가 없다 · 그 자리에 감시줄이 없다(치환 실패 · 출력 소실) · 멈춘다
- 근거: §6 표 「시작하자마자 멈출 때의 알림 넷」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). E8 의 `:31` 과 같은 꼴
- 무는 테스트:
  - 못 찾음(검색한 조각: 사전 검사 결과 없음)

#### #87 AC:42(조사 42) — 줄임
- 지금:
  > | 그 밖 | `[quality-gates] artifact-critique 의존 확인 실패 — 필요한 프로그램을 확인하지 못했다(rc <값>).` 와 펜스 출력을 내고 멈춘다 |
- 조사 판정: 줄임
- 고침:
  > | 그 밖 | artifact-critique 의존 확인이 실패해 필요한 프로그램을 확인하지 못했다는 것과 종료 코드(rc)를 펜스 출력과 함께 알리고 멈춘다 |
- 남는 알림: 의존 확인이 실패해 필요한 프로그램을 확인하지 못했다 · rc 값 · 펜스 출력 · 멈춘다
- 근거: §6 표 「시작하자마자 멈출 때의 알림 넷」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). E8 의 `:46` 과 같은 뜻
- 무는 테스트:
  - 못 찾음(검색한 조각: 의존 확인 실패 · 필요한 프로그램을 확인하지)

#### #88 AC:72–73(조사 73) — 줄임
- 지금:
  > - `classification: code` → 그 대상만 빼고 알린다(남은 대상이 0 이면 **종료**). 비-코드 전용 skill 이라 코드는 자율 커밋 루프에 넣지 않는다:
  >   `> [quality-gates] '<path>'는 코드 파일로 보여 대상에서 뺐다 — 코드 리뷰는 /quality-gates:quality-pipeline 으로 실행하세요.`
- 조사 판정: 줄임
- 고침:
  > - `classification: code` → 그 대상만 빼고 알린다(남은 대상이 0 이면 **종료**). 비-코드 전용 skill 이라 코드는 자율 커밋 루프에 넣지 않는다.
  >   `<path>` 가 코드 파일로 보여 대상에서 뺐다는 것과, 코드 리뷰는 `/quality-gates:quality-pipeline` 으로 실행한다는 것을 알린다.
- 남는 알림: 대상 경로 · 코드 파일로 보여 대상에서 뺐다 · 코드 리뷰는 `/quality-gates:quality-pipeline` 으로 실행
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:21` · 「code.*(종료|안내|exit)|코드.*종료」 · 있음(정규식) · 깨지는가: 아니오 — 「code … 종료」 가 한 줄에 남는다
  - 못 찾음(검색한 조각: 코드 파일로 보여)

#### #89 AC:75(조사 75) — 줄임
- 지금:
  > - `classification: ambiguous` → E3 *이전에* `AskUserQuestion`으로 확인: *"이 파일(`<path>`)을 산출물로 비평할까요? (코드라면 /quality-gates:quality-pipeline 을 쓰세요.)"* — **예** 확인 없이 자율 루프 진입 금지. "아니오"면 그 대상을 뺀다(남은 대상이 0 이면 종료).
- 조사 판정: 줄임
- 고침:
  > - `classification: ambiguous` → E3 *이전에* `AskUserQuestion`으로 그 파일(`<path>`)을 산출물로 비평해도 되는지 확인한다. 코드라면 `/quality-gates:quality-pipeline` 을 쓴다는 것을 함께 알린다. **예** 확인 없이 자율 루프 진입 금지. "아니오"면 그 대상을 뺀다(남은 대상이 0 이면 종료).
- 남는 알림: 어느 파일인지 · 산출물로 비평해도 되는지 · 코드면 `/quality-gates:quality-pipeline` · 확인 없이 루프에 들어가지 않는다 · 「아니오」면 그 대상을 빼고, 남은 대상이 0 이면 종료
- 근거: §6 표 「코드인지 산출물인지 애매한 파일을 묻는 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 넷째 꼴. 질문 문장만 걷는다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:22` · 「ambiguous」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:24` · 「`AskUserQuestion`(으로|:)」 · 있음(정규식) · 깨지는가: 아니오 — 「`AskUserQuestion`으로」 가 남는다
  - 못 찾음(검색한 조각: 산출물로 비평할까요)

#### #90 AC:91(조사 91) — 줄임
- 지금:
  > - `reason: detached_head` → `> [quality-gates] detached HEAD — 커밋 대상 브랜치가 없습니다. 브랜치를 체크아웃한 뒤 재실행하세요.`
- 조사 판정: 줄임
- 고침:
  > - `reason: detached_head` → detached HEAD 라 커밋 대상 브랜치가 없다는 것과, 브랜치를 체크아웃한 뒤 재실행하라는 것.
- 남는 알림: detached HEAD 라 커밋 대상 브랜치가 없다 · 브랜치를 체크아웃한 뒤 재실행. 멈춘다는 것은 바로 위 줄(새-C1)에 있다
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - 못 찾음(검색한 조각: 커밋 대상 브랜치가 · detached HEAD)

#### #91 AC:92(조사 92) — 줄임
- 지금:
  > - `reason: on_default_or_protected_branch` → `> [quality-gates] 현재 '<branch>'는 기본/보호 브랜치입니다. 자율 커밋을 막습니다 — feature/fix 브랜치에서 재실행하세요.`
- 조사 판정: 줄임
- 고침:
  > - `reason: on_default_or_protected_branch` → 현재 브랜치 `<branch>` 가 기본/보호 브랜치라 자율 커밋을 막는다는 것과, feature/fix 브랜치에서 재실행하라는 것.
- 남는 알림: 브랜치 이름 · 기본/보호 브랜치라 자율 커밋을 막는다 · feature/fix 브랜치에서 재실행. 멈춘다는 것은 새-C1 의 줄
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - 못 찾음(검색한 조각: 기본/보호 브랜치 · 자율 커밋을 막습니다)

#### #92 AC:94–96(조사 94-96) — 줄임
- 지금:
  > `branch_ok: true`이고 출력에 `warn: default_branch_unverified`가 있으면(origin/HEAD 미설정 —
  > repo의 default를 authoritative하게 결정 못 함) 진행하되 loud advisory를 표시한다: `> [quality-gates]
  > origin/HEAD 미설정 — '<branch>'가 보호 기본 브랜치가 아님을 확인하세요(heuristic 통과·미검증).`
- 조사 판정: 줄임
- 고침:
  > `branch_ok: true`이고 출력에 `warn: default_branch_unverified`가 있으면(origin/HEAD 미설정 —
  > repo의 default를 authoritative하게 결정 못 함) 진행하되, origin/HEAD 가 설정돼 있지 않아 `<branch>` 가 보호 기본
  > 브랜치가 아니라는 것을 검증하지 못했고(heuristic 만 통과) 사용자가 확인해야 한다는 것을 알린다.
- 남는 알림: origin/HEAD 미설정 · 어느 브랜치가 보호 기본 브랜치가 아닌지 검증하지 못했다(heuristic 만 통과) · 사용자가 확인해야 한다 · 진행한다
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - 못 찾음(검색한 조각: origin/HEAD 미설정 · default_branch_unverified · loud advisory)

#### #93 AC:107(조사 107) — 줄임
- 지금:
  > - `tracked: false` → 안내 줄을 내고 **멈춘다**: `> [quality-gates] '<path>'가 아직 커밋되지 않은(untracked) 파일입니다. 먼저 git add+커밋한 뒤 재실행하세요(라운드별 커밋은 HEAD-tracked 기준선 대비 diff을 커밋합니다).` (`git diff --quiet HEAD`는 untracked 경로를 보지 못해 `changed: false`로 오독될 수 있으므로 — E2b는 `tracked:`를 먼저 판정해 이 오독을 구조적으로 차단한다.)
- 조사 판정: 줄임
- 고침:
  > - `tracked: false` → `<path>` 가 아직 커밋되지 않은(untracked) 파일이라는 것과, 먼저 git add+커밋한 뒤 재실행하라는 것과 그 까닭(라운드별 커밋은 HEAD-tracked 기준선 대비 diff을 커밋한다)을 알리고 **멈춘다**. (`git diff --quiet HEAD`는 untracked 경로를 보지 못해 `changed: false`로 오독될 수 있으므로 — E2b는 `tracked:`를 먼저 판정해 이 오독을 구조적으로 차단한다.)
- 남는 알림: 대상 경로 · 아직 커밋되지 않은(untracked) 파일 · 먼저 git add+커밋한 뒤 재실행 · 그 까닭(라운드별 커밋은 HEAD-tracked 기준선 대비 diff) · 멈춘다. 뒤의 괄호 설명은 글자 그대로
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:31` · 「아직 커밋되지 않은(untracked) 파일입니다」 · 있음 · 깨지는가: 예 — 새 글자: 「아직 커밋되지 않은(untracked) 파일이라는 것」

#### #94 AC:108(조사 108) — 줄임
- 지금:
  > - `tracked: true` AND `changed: true`(HEAD 대비 uncommitted 변경 존재) → 안내 줄을 내고 **멈춘다**: `> [quality-gates] '<path>'에 커밋되지 않은 변경이 있습니다. 먼저 커밋/stash 후 재실행하세요(라운드별 커밋 무결성 — pre-existing 변경이 라운드-1 커밋에 섞이지 않도록).`
- 조사 판정: 줄임
- 고침:
  > - `tracked: true` AND `changed: true`(HEAD 대비 uncommitted 변경 존재) → `<path>` 에 커밋되지 않은 변경이 있다는 것과, 먼저 커밋/stash 후 재실행하라는 것과 그 까닭(라운드별 커밋 무결성 — pre-existing 변경이 라운드-1 커밋에 섞이지 않도록)을 알리고 **멈춘다**.
- 남는 알림: 대상 경로 · 커밋되지 않은 변경이 있다 · 먼저 커밋/stash 후 재실행 · 그 까닭(pre-existing 변경이 라운드-1 커밋에 섞이지 않게) · 멈춘다
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:28` · 「커밋/stash 후 재실행」 · 있음 · 깨지는가: 아니오 — 그 글자가 남는다(조사 표는 「못 찾음」)

#### #95 AC:111–118(조사 111-112) — 줄임
- 지금:
  > **멈출 때의 선택** — E2 와 모든 대상의 E2b 를 먼저 끝까지 돌려 멈춘 이유를 모은 뒤(안내 줄은 대상마다 낸다), 질문은
  > 한 번만 한다. 멈춘 대상이 여럿이어도 질문은 하나이고, 질문 글에 멈춘 대상과 이유를 대상마다 나열한다. `AskUserQuestion`:
  > *"고치며 돌 수 없다 — <멈춘 대상과 이유 목록>. 어떻게 할까요?"* — 옵션:
  > **지적만 받기로 진행**(실행 전체를 「지적만 받기」로 바꾼다 — 모드는 실행에 하나라 모든 대상이 편집 · 커밋 없이 한 라운드
  > 지적만 받는다. 모드를 바꾸고 E2c 로 간다) /
  > **그 대상만 빼고 진행**(E2b 에서 멈춘 대상만 빼고 나머지는 「고치며 돌기」로 E2c 로 간다 — E2 에서 멈췄거나 빼면 남는
  > 대상이 0 이면 이 선택지를 내지 않는다) /
  > **멈추기**(여기서 끝낸다).
- 조사 판정: 줄임
- 고침:
  > **멈출 때의 선택** — E2 와 모든 대상의 E2b 를 먼저 끝까지 돌려 멈춘 이유를 모은 뒤(위 알림은 대상마다 한다), 질문은
  > 한 번만 한다. 멈춘 대상이 여럿이어도 질문은 하나이고, 질문에 멈춘 대상과 이유를 대상마다 빠짐없이 싣는다.
  > `AskUserQuestion`으로 고치며 돌 수 없으니 어떻게 할지 묻는다. 고를 수 있는 갈래:
  > **지적만 받기로 진행**(실행 전체를 「지적만 받기」로 바꾼다 — 모드는 실행에 하나라 모든 대상이 편집 · 커밋 없이 한 라운드
  > 지적만 받는다. 모드를 바꾸고 E2c 로 간다) /
  > **그 대상만 빼고 진행**(E2b 에서 멈춘 대상만 빼고 나머지는 「고치며 돌기」로 E2c 로 간다 — E2 에서 멈췄거나 빼면 남는
  > 대상이 0 이면 이 선택지를 내지 않는다) /
  > **멈추기**(여기서 끝낸다).
- 남는 알림: 멈춘 이유를 모두 모은 뒤 질문은 한 번 · 멈춘 대상과 이유 전부(대상마다) · 갈래 셋과 갈래마다의 동작 · 「그 대상만 빼고」 를 내지 않는 조건. 「안내 줄은 대상마다 낸다」 는 「위 알림은 대상마다 한다」 로 남는다
- 근거: §6 표 「고치며 돌 수 없을 때의 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). 갈래 줄 114–118 은 글자 그대로(#97)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:181` · 「여럿이어도 질문은 하나이고」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:165–173` · 「「지적만 받기」 문단의 「E2c 로 간다」 셋 이상, 다른 단계 없음」 · 있음 · 횟수 · 깨지는가: 아니오 — 새 글도 셋
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:24` · 「`AskUserQuestion`(으로|:)」 · 있음(정규식) · 깨지는가: 아니오
  - 못 찾음(검색한 조각: 질문 글에 멈춘 · 안내 줄은 대상마다)

#### #96 AC:113(조사 113) — 줄임
- 지금:
  > 한 번만 한다. 멈춘 대상이 여럿이어도 질문은 하나이고, 질문 글에 멈춘 대상과 이유를 대상마다 나열한다. `AskUserQuestion`:
  > *"고치며 돌 수 없다 — <멈춘 대상과 이유 목록>. 어떻게 할까요?"* — 옵션:
- 조사 판정: 줄임
- 고침:
  #95 의 문단. 이 줄은 「`AskUserQuestion`으로 고치며 돌 수 없으니 어떻게 할지 묻는다. 고를 수 있는 갈래:」 가 된다
- 남는 알림: 고치며 돌 수 없다는 것 · 멈춘 대상과 이유(#95 의 앞 문장에 남음)
- 근거: §6 표 「고치며 돌 수 없을 때의 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 넷째 꼴
- 무는 테스트:
  - 못 찾음(검색한 조각: 고치며 돌 수 없다 · 어떻게 할까요)

#### #98 AC:131–134(조사 132) — 줄임
- 지금:
  > - `auth: reject` → **종료**. 안내 줄은 `reason:` 으로 고른다 —
  >   `reason: symlink_target` 이면 `> [quality-gates] '<path>'는 링크(symlink)라 비평하지 않습니다(경로 어디에든 링크가 있으면 거부) — 링크가 가리키는 원본 경로를 적어 다시 부르세요.`,
  >   `reason: escapes_project_dir` 이면 `> [quality-gates] '<path>'가 project_dir 밖을 가리킵니다(traversal escape) — 대상 거부.`,
  >   그 밖의 사유면 `> [quality-gates] '<path>' 경로 인가 거부(<reason>) — 대상 거부.`
- 조사 판정: 줄임
- 고침:
  > - `auth: reject` → **종료**. `<path>` 를 거부했다는 것을 `reason:` 에 맞는 까닭과 함께 알린다 —
  >   `reason: symlink_target` 이면 링크(symlink)라 비평하지 않는다는 것(경로 어디에든 링크가 있으면 거부한다)과, 링크가 가리키는 원본 경로를 적어 다시 부르라는 것,
  >   `reason: escapes_project_dir` 이면 project_dir 밖을 가리킨다는 것(traversal escape),
  >   그 밖의 사유면 경로 인가가 거부됐다는 것과 그 `reason` 값.
- 남는 알림: 대상 경로 · 거부하고 종료 · 링크라 비평하지 않는다(경로 어디에든 링크가 있으면 거부) · 링크가 가리키는 원본 경로를 적어 다시 부르기. 「안내 줄은 `reason:` 으로 고른다」 는 「`reason:` 에 맞는 까닭과 함께」 로 남는다
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:179` · 「`auth: reject` → **종료**」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:191` · 「`reason: symlink_target` 이면 `> [quality-gates] '<path>'는 링크(symlink)라 비평하지 않습니다」 · 있음 · 깨지는가: 예 — 새 글자: 「`reason: symlink_target` 이면 링크(symlink)라 비평하지 않는다는 것」
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:189 · 190` · 「symlink 와 그 대상 · symlink 와 그것이 가리키는 파일을」 · 없음 · 깨지는가: 아니오

#### #99 AC:133(조사 133) — 줄임
- 지금:
  >   `reason: escapes_project_dir` 이면 `> [quality-gates] '<path>'가 project_dir 밖을 가리킵니다(traversal escape) — 대상 거부.`,
- 조사 판정: 줄임
- 고침:
  #98 의 문단 셋째 줄
- 남는 알림: project_dir 밖을 가리킨다(traversal escape) · 거부했다는 것은 #98 의 첫 줄
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:192` · 「`reason: escapes_project_dir` 이면 `> [quality-gates] '<path>'가 project_dir 밖을 가리킵니다」 · 있음 · 깨지는가: 예 — 새 글자: 「`reason: escapes_project_dir` 이면 project_dir 밖을 가리킨다는 것」. 조사 표는 「못 찾음」

#### #100 AC:134(조사 134) — 줄임
- 지금:
  >   그 밖의 사유면 `> [quality-gates] '<path>' 경로 인가 거부(<reason>) — 대상 거부.`
- 조사 판정: 줄임
- 고침:
  #98 의 문단 넷째 줄
- 남는 알림: 경로 인가가 거부됐다 · `reason` 값 · 거부했다는 것은 #98 의 첫 줄
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - 못 찾음(검색한 조각: 경로 인가 거부)

#### #101 AC:138–139(조사 138-139) — 줄임
- 지금:
  > - 인가가 끝나면 `canonical` 이 같은 대상(같은 파일을 두 번 적은 것 — 링크는 위에서 이미 거부됐다)은 먼저 적은 하나만 남기고 알린다:
  >   `> [quality-gates] '<path>'는 '<먼저 적은 path>'와 같은 파일이라(<canonical>) 한 번만 비평한다.`
- 조사 판정: 걷음
- 고침:
  > - 인가가 끝나면 `canonical` 이 같은 대상(같은 파일을 두 번 적은 것 — 링크는 위에서 이미 거부됐다)은 먼저 적은 하나만 남긴다.
  >   어느 두 경로가 같은 파일인지 실제 경로(`canonical`)와 함께 알리고, 한 번만 비평한다고 알린다.
- 남는 알림: 어느 두 경로가 같은 파일인지 · 실제 경로 · 한 번만 비평한다
- 근거: §6 표 「같은 파일을 두 번 적었다는 알림」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 셋째 꼴의 예와 같다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:186` · 「와 같은 파일이라(<canonical>) 한 번만 비평한다」 · 있음 · 깨지는가: 예 — 새 글자: 「한 번만 비평한다고 알린다」

#### #107 AC:168–172(조사 169-171) — 줄임
- 지금:
  > (2) 비평자 수:
  > > *"라운드마다 비평자를 몇 명 부를까요? (기본 1명 — 늘리면 지적을 더 넓게 찾지만 라운드마다 그만큼 더 부른다. 라운드마다
  > > 부르는 수는 비평자 수 + 2(반박자 1 · codex 1), codex 를 못 쓰면 + 1 — 1명이면 3)"* —
  > > 옵션: 「1명」 · 「2명」 · 「3명」, 기타 칸에 다른 수. 기타 칸의 글이 1 이상의 정수가 아니면 다시 묻는다.
  > > 고른 수를 `<k>` 로 기록해 루프의 모든 라운드에 쓴다.
- 조사 판정: 줄임
- 고침:
  > (2) 비평자 수:
  > 라운드마다 비평자를 몇 명 부를지 묻는다. 기본은 1명이고, 늘리면 지적을 더 넓게 찾지만 라운드마다 그만큼 더 부른다는 것과, 라운드마다
  > 부르는 수는 비평자 수 + 2(반박자 1 · codex 1), codex 를 못 쓰면 + 1 이라는 것(1명이면 3)을 함께 알린다.
  > 고를 수 있는 갈래는 「1명」 · 「2명」 · 「3명」 이고, 기타 칸에 다른 수를 적을 수 있다. 기타 칸의 글이 1 이상의 정수가 아니면 다시 묻는다.
  > 고른 수를 `<k>` 로 기록해 루프의 모든 라운드에 쓴다.
- 남는 알림: 기본 1명 · 늘리면 더 넓게 찾고 라운드마다 더 부른다 · 라운드마다 부르는 수의 셈(+2 · codex 를 못 쓰면 +1 · 1명이면 3) · 갈래 셋 · 기타 칸에 다른 수 · 1 이상의 정수가 아니면 다시 묻기 · `<k>` 로 기록
- 근거: §6 표 「비평자 수 질문 (2)」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 넷째 꼴. 인용 표시 `> ` 도 뗀다(보일 글이 아니게 됐다)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:44` · 「「1명」」 · 있음(E3 절) · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:205` · 「「1명」 · 「2명」 · 「3명」」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:157` · 「라운드마다 비평자를 몇 명」 · 있음(정규식) · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:194` · 「부르는 수는 비평자 수 \+ 2\([^)]*\), codex 를 못 쓰면 \+ 1」 · 있음(한 줄 정규식) · 깨지는가: 아니오 — 줄바꿈을 위 「고침」 대로 두어야 한다. 조사 표는 「못 찾음」

#### #108 AC:174(조사 174) — 줄임
- 지금:
  > 이 게이트는 N을 되묻지 않는다(값은 고지). 이 질문은 범위를 고르는 질문이다 — 라운드마다 띄울 수와 상한은 본문에 공시한다. 지출 승인을 묻지 않는다.
- 조사 판정: 걷음
- 고침:
  > 이 게이트는 N을 되묻지 않는다(값은 고지). 이 질문은 범위를 고르는 질문이다 — 라운드마다 띄울 수와 상한을 알린다. 지출 승인을 묻지 않는다.
- 남는 알림: 값은 고지한다 · 라운드마다 띄울 수와 상한을 알린다 · 지출 승인을 묻지 않는다
- 근거: §6 표 「이 질문은 범위를 고르는 질문이다」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:37` · 「범위를 고르는 질문이다 —[^.]*본문에 공시한다\.」 · 있음(E3 절 정규식) · 깨지는가: 예 — 새 글자: 「범위를 고르는 질문이다 —[^.]*상한을 알린다\.」
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:38` · 「지출 승인을 묻지 않는다」 · 있음(E3 절) · 깨지는가: 아니오
  - `shared/tests/test_cost_disclosure.sh:104` · 「지출 승인을 묻지 않는다」 · 있음(E3 절) · 깨지는가: 아니오
  - `shared/tests/test_cost_disclosure.sh:58` · 「지출 동의 등 금지 문구」 · 없음(코퍼스) · 깨지는가: 아니오

#### #110 AC:206–210(조사 208) — 줄임
- 지금:
  > **라운드 시작** — `detect_codex.sh` 로 codex 가용성을 먼저 보고(판정 규칙은 2), dispatch 전에 이 줄을 낸다:
  >
  > `> [quality-gates] 라운드 <N> (<대상>) — 비평자 <k>명(기본 1명) · codex <부름 | 안 부름(<사유>)> · 반박자 1명`
  >
  > `<사유>` 는 2 의 `<skip_reason>` 또는 `detector_not_runnable` 이다.
- 조사 판정: 줄임
- 고침:
  > **라운드 시작** — `detect_codex.sh` 로 codex 가용성을 먼저 보고(판정 규칙은 2), dispatch 전에 알린다 —
  > 몇 번째 라운드인지(`<N>`), 대상, 비평자 <k>명(기본 1명), codex 를 부르는지와 안 부르면 그 사유, 반박자 1명.
  > 그 사유는 2 의 `<skip_reason>` 또는 `detector_not_runnable` 이다.
- 남는 알림: 몇 번째 라운드 · 대상 · 비평자 수와 기본값 · codex 를 부르는지와 안 부르면 그 사유 · 반박자 1명 · 부르기 전에 알린다
- 근거: §6 표 「라운드 시작 줄」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:156` · 「비평자 <k>명\(기본 1명\)」 · 있음(정규식) · 깨지는가: 아니오 — 그 글자를 남겼다
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:213–219` · 「비평자 <k>명(기본 1명)」 · 차례(비평자 dispatch 보다 앞) · 깨지는가: 아니오

#### #111 AC:226(조사 226) — 줄임
- 지금:
  >   // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `[모델 등급] artifact-critic: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
- 조사 판정: 모름
- 고침:
  >   // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) artifact-critic 을 어느 등급으로 왜 옮겼는지 알린다.
- 남는 알림: 어느 agent 를 · 어느 등급으로 · 왜 옮겼는지. 설정을 읽지 못했을 때의 펜스 줄(AC:219)은 그대로
- 근거: §6 표 「등급을 옮긴 알림 둘」 행 → §4 · §7. E8 이 `qg-review.md:220` 에서 「qg 담당자를 어느 등급으로 왜 옮겼는지 알린다」 로 고친 꼴과 같다. 주석의 나머지는 글자 그대로
- 무는 테스트:
  - `shared/tests/test_model_tier_sites.sh:판정기 `check_site`(108 언저리)` · 「등급: 센(strong). · 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다 · 센 아래로 고르지 않는다」 · 있음 · 깨지는가: 아니오 — `[모델 등급] ` 머리는 이제 `merge-prep.md` 행에만 요구한다

#### #116 AC:310(조사 310) — 줄임
- 지금:
  >   // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `[모델 등급] artifact-adversarial: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
- 조사 판정: 모름
- 고침:
  >   // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) artifact-adversarial 을 어느 등급으로 왜 옮겼는지 알린다.
- 남는 알림: 어느 agent 를 · 어느 등급으로 · 왜 옮겼는지. 설정을 읽지 못했을 때의 펜스 줄(AC:303)은 그대로
- 근거: §6 표 「등급을 옮긴 알림 둘」 행 → §4 · §7. E8 이 `qg-review.md:220` 에서 「qg 담당자를 어느 등급으로 왜 옮겼는지 알린다」 로 고친 꼴과 같다. 주석의 나머지는 글자 그대로
- 무는 테스트:
  - `shared/tests/test_model_tier_sites.sh:판정기 `check_site`(108 언저리)` · 「등급: 센(strong). · 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다 · 센 아래로 고르지 않는다」 · 있음 · 깨지는가: 아니오 — `[모델 등급] ` 머리는 이제 `merge-prep.md` 행에만 요구한다

#### #117 AC:358–360(조사 359) — 줄임
- 지금:
  > - `unadjudicated > 0` → loud log(모드마다 다르다):
  >   - 「고치며 돌기」: `> [quality-gates] adversarial 미판정 <N>건 — 이번 라운드 편집 제외(fail-closed).`
  >   - 「지적만 받기」: `> [quality-gates] 반박자가 판정 못 한 지적 <N>건 — 고친 것도 버린 것도 아니다, 보고에 「판정 못 함」으로 따로 싣는다.`
- 조사 판정: 줄임
- 고침:
  > - `unadjudicated > 0` → 반박자가 판정하지 못한 지적의 수를 알린다. 함께 알리는 것은 모드마다 다르다:
  >   - 「고치며 돌기」: 그 지적은 이번 라운드 편집에서 제외한다는 것(fail-closed).
  >   - 「지적만 받기」: 그 지적은 고친 것도 버린 것도 아니라는 것과, 보고에 판정하지 못한 지적으로 따로 싣는다는 것.
- 남는 알림: 판정하지 못한 지적의 수 · (고치며 돌기) 이번 라운드 편집에서 제외(fail-closed)
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:197` · 「「고치며 돌기」: `> [quality-gates] adversarial 미판정 <N>건 — 이번 라운드 편집 제외(fail-closed).`」 · 있음 · 깨지는가: 예 — 새 글자: 「「고치며 돌기」: 그 지적은 이번 라운드 편집에서 제외한다는 것(fail-closed)」
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:68` · 「미판정|un-adjudicated|unadjudicated」 · 있음(정규식) · 깨지는가: 아니오

#### #118 AC:360(조사 360) — 줄임
- 지금:
  >   - 「지적만 받기」: `> [quality-gates] 반박자가 판정 못 한 지적 <N>건 — 고친 것도 버린 것도 아니다, 보고에 「판정 못 함」으로 따로 싣는다.`
- 조사 판정: 줄임
- 고침:
  #117 의 문단 셋째 줄
- 남는 알림: 판정하지 못한 지적의 수(#117 의 첫 줄) · (지적만 받기) 고친 것도 버린 것도 아니다 · 보고에 판정하지 못한 지적으로 따로 싣는다
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:196` · 「「지적만 받기」: `> [quality-gates] 반박자가 판정 못 한 지적 <N>건」 · 있음 · 깨지는가: 예 — 새 글자: 「「지적만 받기」: 그 지적은 고친 것도 버린 것도 아니라는 것」
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:201–202` · 「「판정 못 함」 이 든 줄이 2 이상」 · 횟수 · 깨지는가: 예 — #122 에 묶어 적음

#### #119 AC:361–368(조사 364) — 줄임
- 지금:
  > - `degraded: true` → adversarial가 0-verdict/파싱불가(findings는 있었음), 또는 findings-side
  >   로드 실패, 또는 손실 있는 phase-key 병합(`degraded_reason: adversarial|findings_load|sources_failed`).
  >   kept-empty를 수렴으로 읽지 **않는다** → **NEEDS_RESOLUTION**: `AskUserQuestion`으로
  >   *"이번 라운드 adversarial 판정 실패(사유: `<degraded_reason>`<사유 괄호>) — 재시도 / 중단?"*
  >   (false-convergence fail-open 봉쇄). `degraded_reason`을 사용자에게 노출해 원인(adversarial
  >   실패인지 findings 로드 실패인지 소스 유실인지)을 알린다. `<사유 괄호>` 는 `adversarial_slot` 이 `끝 값 없음` ·
  >   `읽지 못함` 일 때만 `(<그 값>)` 이다 — 예: 「이번 라운드 adversarial 판정 실패(사유: `adversarial`(끝 값 없음)) — 재시도 / 중단?」.
  >   재시도는 2.5 펜스부터 다시 돈다 — 반박자를 다시 부르는 호출도 새 끝 값의 사본을 받는다.
- 조사 판정: 줄임
- 고침:
  > - `degraded: true` → adversarial가 0-verdict/파싱불가(findings는 있었음), 또는 findings-side
  >   로드 실패, 또는 손실 있는 phase-key 병합(`degraded_reason: adversarial|findings_load|sources_failed`).
  >   kept-empty를 수렴으로 읽지 **않는다** → **NEEDS_RESOLUTION**: `AskUserQuestion`으로
  >   재시도할지 중단할지 묻는다(false-convergence fail-open 봉쇄). 질문에서 이번 라운드 adversarial 판정 실패와 그 사유(`degraded_reason`)를
  >   알려 원인(adversarial 실패인지 findings 로드 실패인지 소스 유실인지)을 알 수 있게 한다. `adversarial_slot` 이
  >   `끝 값 없음` · `읽지 못함` 이면 그 값도 알린다.
  >   재시도는 2.5 펜스부터 다시 돈다 — 반박자를 다시 부르는 호출도 새 끝 값의 사본을 받는다.
- 남는 알림: 판정이 실패했다 · 사유(`degraded_reason`) · 원인 셋 가운데 무엇인지 · `adversarial_slot` 이 「끝 값 없음」 · 「읽지 못함」 이면 그 값 · 갈래 둘(재시도 · 중단) · 재시도는 2.5 펜스부터
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 넷째 꼴. 이 자리표를 가리키는 두 문장은 새-C3 · 새-C4 에서 함께 고친다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_artifact_slots.sh:112` · 「이번 라운드 adversarial 판정 실패(사유: `<degraded_reason>`<사유 괄호>) — 재시도 / 중단?」 · 있음 · 깨지는가: 예 — 새 글자: 「이번 라운드 adversarial 판정 실패와 그 사유(`degraded_reason`)」. **설계의 테스트 표에 없는 파일이다**
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:67` · 「이번 라운드 adversarial 판정 실패」 · 있음 · 깨지는가: 아니오 — 그 글자를 남겼다

#### #120 AC:365–367(조사 365-367) — 줄임
- 지금:
  >   (false-convergence fail-open 봉쇄). `degraded_reason`을 사용자에게 노출해 원인(adversarial
  >   실패인지 findings 로드 실패인지 소스 유실인지)을 알린다. `<사유 괄호>` 는 `adversarial_slot` 이 `끝 값 없음` ·
  >   `읽지 못함` 일 때만 `(<그 값>)` 이다 — 예: 「이번 라운드 adversarial 판정 실패(사유: `adversarial`(끝 값 없음)) — 재시도 / 중단?」.
- 조사 판정: 줄임
- 고침:
  #119 의 문단. 괄호의 꼴과 예문은 지우고, 「`adversarial_slot` 이 `끝 값 없음` · `읽지 못함` 이면 그 값도 알린다」 로 남긴다
- 남는 알림: 원인 셋 가운데 무엇인지 · `adversarial_slot` 의 값과 그것을 알리는 조건
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - #119 의 `plugins/quality-gates/tests/test_artifact_slots.sh:112` 와 같은 단언(「<사유 괄호>」)

#### #121 AC:370–373(조사 372) — 줄임
- 지금:
  > **4b. 지적만 받기면 여기서 끝** — 「지적만 받기」 모드면 남은 `kept` 를(SUGGESTION 포함) 보고하고 그 대상을 끝낸다 —
  >    5~9 와 편집 · 커밋을 하지 않는다(종료 사유 `findings_only`). `degraded: true` 면 위 NEEDS_RESOLUTION 게이트가 먼저다.
  >    `unadjudicated > 0` 이면 보고에 `판정 못 한 지적 <N>건` 을 따로 한 줄로 쓰고, 그 아래 `unadjudicated_items` 를 하나씩
  >    「판정 못 함」 라벨을 붙여 보인다(`plain:` 이 있으면 먼저, `summary` 는 괄호에).
- 조사 판정: 줄임
- 고침:
  > **4b. 지적만 받기면 여기서 끝** — 「지적만 받기」 모드면 남은 `kept` 를(SUGGESTION 포함) 보고하고 그 대상을 끝낸다 —
  >    5~9 와 편집 · 커밋을 하지 않는다(종료 사유 `findings_only`). `degraded: true` 면 위 NEEDS_RESOLUTION 게이트가 먼저다.
  >    `unadjudicated > 0` 이면 보고에서 판정 못 한 지적의 수를 알리고, `unadjudicated_items` 를 하나씩
  >    판정하지 못한 지적이라는 것과 함께 `summary` 로 보인다.
- 남는 알림: 판정 못 한 지적의 수
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 둘째 꼴의 예(「따로 한 줄로 쓰고」 → 「수를 알리고」) · 「모드 무관」 네 항목에도 남는다(#132)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:198` · 「그 아래 `unadjudicated_items` 를 하나씩」 · 있음 · 깨지는가: 예 — 새 글자: 「보고에서 판정 못 한 지적의 수를 알리고, `unadjudicated_items` 를 하나씩」. 뒤 조각만 쓰면 종료 요약의 줄(#132)이 대신 채운다
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:209 · 220–227` · 「5~9 와 편집 · 커밋을 하지 않는다」 · 있음 · 차례 · 깨지는가: 아니오

#### #122 AC:372–373(조사 372-373) — 줄임
- 지금:
  >    `unadjudicated > 0` 이면 보고에 `판정 못 한 지적 <N>건` 을 따로 한 줄로 쓰고, 그 아래 `unadjudicated_items` 를 하나씩
  >    「판정 못 함」 라벨을 붙여 보인다(`plain:` 이 있으면 먼저, `summary` 는 괄호에).
- 조사 판정: 줄임
- 고침:
  #121 의 문단 끝 두 줄. `plain` 구절은 지우고 `summary` 를 보이는 것은 남긴다
- 남는 알림: 판정하지 못한 지적 하나하나 · 판정하지 못했다는 것 · 그 `summary`
- 근거: §3(`plain` 을 읽는 두 자리 가운데 첫째) · §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:201–202` · 「「판정 못 함」 이 든 줄이 2 이상」 · 횟수 · 깨지는가: 예 — 0줄이 된다. 새로 볼 것: 4b 와 종료 요약 양쪽에 「판정하지 못한 지적이라는 것과 함께」 가 있다(새 글에 정확히 두 줄)

#### #123 AC:389–390(조사 390) — 줄임
- 지금:
  > `Edit`/`Write`. 재확인 canonical이 E2c freeze 값과 **다르면**(라운드 중 symlink이 다른
  > in-tree 파일로 swap됨) 종료: `> [quality-gates] 대상 경로가 인가 후 변경됨(canonical mismatch) — 중단.` Finding에는 path 필드가 없고
- 조사 판정: 줄임
- 고침:
  > `Edit`/`Write`. 재확인 canonical이 E2c freeze 값과 **다르면**(라운드 중 symlink이 다른
  > in-tree 파일로 swap됨) 종료하고, 대상 경로가 인가 후 바뀌어(canonical mismatch) 중단했다는 것을 알린다. Finding에는 path 필드가 없고
- 남는 알림: 대상 경로가 인가 후 바뀌었다(canonical mismatch) · 중단했다(종료)
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:111` · 「canonical mismatch」 · 있음 · 깨지는가: 아니오 — 그 글자를 남겼다

#### #126 AC:422–425(조사 424-425) — 줄임
- 지금:
  > **9. N+1로 반복** (종료 조건 미충족 시). 방금 끝난 라운드가 `effective_max_rounds`(또는 사용자가 연 마지막 라운드)이고
  > 수렴하지 않았으면 바로 끝내지 않고 `AskUserQuestion`:
  > > *"<대상> 비평을 `<N>`라운드 돌았다(상한 `<effective_max_rounds>`) — 남은 지적 `<kept 수>`개. 한 라운드 더 돌까요?"* — 옵션:
  > > **한 번 더 돌기**(라운드 하나를 더 연다 — 그 끝에 다시 묻는다) / **여기서 끝내기**(종료 사유 max_rounds).
- 조사 판정: 줄임
- 고침:
  > **9. N+1로 반복** (종료 조건 미충족 시). 방금 끝난 라운드가 `effective_max_rounds`(또는 사용자가 연 마지막 라운드)이고
  > 수렴하지 않았으면 바로 끝내지 않고 `AskUserQuestion`으로 한 라운드 더 돌지 묻는다. 대상, 돈 라운드 수, 상한(`<effective_max_rounds>`),
  > 남은 지적(kept) 수를 함께 알린다. 고를 수 있는 갈래:
  > **한 번 더 돌기**(라운드 하나를 더 연다 — 그 끝에 다시 묻는다) / **여기서 끝내기**(종료 사유 max_rounds).
- 남는 알림: 대상 · 돈 라운드 수 · 상한 · 남은 지적 수 · 갈래 둘과 갈래마다의 동작(종료 사유 max_rounds)
- 근거: §6 표 「그 밖의 라운드 중 알림 · 반박자 판정 실패 질문 · 상한 질문」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §2 넷째 꼴. 뒤 문단(기타 칸 읽는 법 · 다시 묻기)은 글자 그대로
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:158` · 「한 번 더 돌기」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:229–236` · 「**9.  · **한 번 더 돌기** · ## 종료 & 최종 요약」 · 차례 · 깨지는가: 아니오

#### #128 AC:433–435(조사 433) — 줄임
- 지금:
  > 보고의 첫 줄은 끝났는지와 결과 한 문장이다(예: 「비평을 3라운드 돌고 수렴했다 — 남은 지적 없음.」 · 「상한 5라운드에 닿았다 — 남은 지적 2개.」 · 「지적만 받기로 한 라운드 돌았다 — 지적 3개, 고치지 않음.」). 잔여 `kept` 항목에 `plain:` 이 있으면 그것을 먼저 쓰고 원래 `summary` 는 뒤 괄호에 둔다. 맨 끝에 사용자가 할 일을 쓴다 — 기본 하나, 여럿이거나 함께(병렬로) 할 수 있으면 그렇다고 밝히고 함께 쓴다.
  > 판정 못 한 지적이 있으면(`unadjudicated > 0`) 첫 줄에 「판정 못 한 지적 <N>건」을 함께 쓰고, 첫 줄을 「남은 지적 없음」 ·
  > 「이상 없음」처럼 깨끗하게 읽히게 쓰지 않는다.
- 조사 판정: 걷음
- 고침:
  > 보고에는 끝났는지와 그 까닭, 결과(돈 라운드 수, 남은 지적 수나 남은 지적이 없다는 것, 지적만 받기면 고치지 않았다는 것), 사용자가 할 일을 담는다.
  > 할 일이 여럿이거나 함께(병렬로) 할 수 있으면 그것도 밝힌다. 잔여 `kept` 항목은 `summary` 로 보인다.
  > 판정 못 한 지적이 있으면(`unadjudicated > 0`) 그 수를 함께 알리고, 보고를 「남은 지적 없음」 · 「이상 없음」처럼 깨끗하게 읽히게 쓰지 않는다.
- 남는 알림: 끝났는지와 그 까닭 · 결과. 예문이 싣던 사실(돈 라운드 수 · 남은 지적 수나 없음 · 지적만 받기면 고치지 않음)도 남긴다
- 근거: §6 표 「종료 보고」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · 「지금 글이 이긴다」(예문에만 있던 사실). 「첫 줄은」 · 「한 문장」 · 예문을 걷는다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_plain_qg_templates.sh:73` · 「보고의 첫 줄은」 · 있음(줄바꿈을 지운 글) · 깨지는가: 예 — 새 글자: 「보고에는 끝났는지와 그 까닭」

#### #129 AC:433(조사 433) — 줄임
- 지금:
  > 잔여 `kept` 항목에 `plain:` 이 있으면 그것을 먼저 쓰고 원래 `summary` 는 뒤 괄호에 둔다.
- 조사 판정: 걷음
- 고침:
  > 잔여 `kept` 항목은 `summary` 로 보인다.
- 남는 알림: 남은 지적마다 `summary`
- 근거: §3(`plain` 을 읽는 두 자리 가운데 둘째) · §6 표 「종료 보고」 행. 문단은 #128
- 무는 테스트:
  - `plugins/quality-gates/tests/test_plain_qg_templates.sh:74` · 「그것을 먼저 쓰고」 · 있음(줄바꿈을 지운 글) · 깨지는가: 예 — `plain` 을 먼저 쓴다는 확인이라 지울 후보

#### #130 AC:433(조사 433) — 줄임
- 지금:
  > 맨 끝에 사용자가 할 일을 쓴다 — 기본 하나, 여럿이거나 함께(병렬로) 할 수 있으면 그렇다고 밝히고 함께 쓴다.
- 조사 판정: 걷음
- 고침:
  #128 의 문단: 「… 사용자가 할 일을 담는다. 할 일이 여럿이거나 함께(병렬로) 할 수 있으면 그것도 밝힌다.」
- 남는 알림: 사용자가 할 일 · 여럿이거나 함께 할 수 있으면 그것
- 근거: §6 표 「종료 보고」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). 「맨 끝에」 · 「기본 하나」 를 걷는다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_plain_qg_templates.sh:75` · 「기본 하나, 여럿이거나」 · 있음(줄바꿈을 지운 글) · 깨지는가: 예 — 새 글자: 「할 일이 여럿이거나 함께(병렬로) 할 수 있으면」
  - `plugins/quality-gates/tests/test_plain_qg_templates.sh:76` · 「할 일 하나를 쓴다」 · 없음 · 깨지는가: 아니오 — 양의 짝이 75 다

#### #131 AC:434–435(조사 434-435) — 줄임
- 지금:
  > 판정 못 한 지적이 있으면(`unadjudicated > 0`) 첫 줄에 「판정 못 한 지적 <N>건」을 함께 쓰고, 첫 줄을 「남은 지적 없음」 ·
  > 「이상 없음」처럼 깨끗하게 읽히게 쓰지 않는다.
- 조사 판정: 줄임
- 고침:
  #128 의 문단 끝 문장
- 남는 알림: 판정 못 한 지적의 수 · 있으면 「남은 지적 없음」 · 「이상 없음」 처럼 쓰지 않는다
- 근거: §6 표 「종료 보고」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김) · §1 의 4(사실이 아닌 것을 말하지 않게 한다)
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:199` · 「첫 줄을 「남은 지적 없음」 ·」 · 있음 · 깨지는가: 예 — 새 글자: 「보고를 「남은 지적 없음」 · 「이상 없음」처럼 깨끗하게 읽히게 쓰지 않는다」

#### #132 AC:437–442(조사 437-442) — 줄임
- 지금:
  > 종료(수렴 / max-rounds / stagnation / 지적만 받기 / NEEDS_RESOLUTION-중단 / 세션 폴더를 얻지 못해 멈춤) 시 반드시 출력 — 대상이 여럿이면 대상마다:
  > - **라운드 히스토리**: 라운드별 비평자 수 · kept 요약 + 각 커밋 SHA(지적만 받기는 커밋 없음) + 추가 라운드 승인 줄.
  > - **종료 사유**: converged / max_rounds(N) / stagnant(reason) / findings_only / needs_resolution. 세션 폴더를 얻지 못해 멈춘 대상(루프 0)은 새 사유 값을 만들지 않고 그 멈춤 줄을 그대로 싣는다.
  > - **잔여 kept 집합**(중단 · 지적만 받기 시): 마지막 라운드의 미해소 CRITICAL/IMPORTANT(지적만 받기는 SUGGESTION 도).
  > - **판정 못 한 지적**(`unadjudicated > 0` 일 때, 모드 무관): `판정 못 한 지적 <N>건` 한 줄과 마지막 라운드의
  >   `unadjudicated_items` 를 하나씩 「판정 못 함」 라벨로.
- 조사 판정: 줄임
- 고침:
  > 종료(수렴 / max-rounds / stagnation / 지적만 받기 / NEEDS_RESOLUTION-중단 / 세션 폴더를 얻지 못해 멈춤) 시 반드시 출력 — 대상이 여럿이면 대상마다:
  > - **라운드 히스토리**: 라운드별 비평자 수 · kept 요약 + 각 커밋 SHA(지적만 받기는 커밋 없음) + 추가 라운드 승인 줄.
  > - **종료 사유**: converged / max_rounds(N) / stagnant(reason) / findings_only / needs_resolution. 세션 폴더를 얻지 못해 멈춘 대상(루프 0)은 새 사유 값을 만들지 않고 그 멈춤 줄을 그대로 싣는다.
  > - **잔여 kept 집합**(중단 · 지적만 받기 시): 마지막 라운드의 미해소 CRITICAL/IMPORTANT(지적만 받기는 SUGGESTION 도).
  > - **판정 못 한 지적**(`unadjudicated > 0` 일 때, 모드 무관): 그 수와, 마지막 라운드의
  >   `unadjudicated_items` 를 하나씩 판정하지 못한 지적이라는 것과 함께.
- 남는 알림: 네 항목 모두: 라운드 히스토리(비평자 수 · kept 요약 · 커밋 SHA · 추가 라운드 승인 줄) · 종료 사유 · 잔여 kept 집합 · 판정 못 한 지적의 수와 하나하나
- 근거: §6 표 「종료 보고」 행 · §1 의 4 와 5 가 섞임(넷째 줄 몫만 남김). 바뀌는 것은 넷째 항목의 고정 글자와 「한 줄」 · 라벨뿐이고 앞의 세 항목은 글자 그대로
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:200` · 「- **판정 못 한 지적**(`unadjudicated > 0` 일 때, 모드 무관)」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:211` · 「converged / max_rounds(N) / stagnant(reason) / findings_only /」 · 있음 · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:114` · 「라운드.*히스토리|…|커밋 SHA|…」 · 있음(정규식) · 깨지는가: 아니오
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:201–202` · 「「판정 못 함」 이 든 줄이 2 이상」 · 횟수 · 깨지는가: 예 — #122 와 같다

**남기는 행** — 조사 표의 그 행을 다시 읽고 손대지 않기로 한 것이다
- #80 AC:22 — §1 글자까지 남기는 알림(`[devbrew-switch]` 줄). `shared/tests/test_switch_tables.sh` 의 E · E2 가 문장을 문다
- #81 AC:22 — §1 의 2 · 글자까지 남기는 알림(`[devbrew-switch]` 의 질문)
- #82 AC:22 — §7(추천을 달지 않는다)
- #86 AC:41 — §1: 펜스가 낸 줄을 그대로 보이고 멈춘다 `[조사: 줄임]`
- #97 AC:114–118 — §1 갈래의 이름은 남는다 · §6 표가 갈래 셋과 동작 · 내지 않는 조건을 남긴다. 갈래 앞의 「옵션:」 만 #95 의 문단에서 바뀐다 `[조사: 줄임]`
- #102 AC:155–156 — §1 의 4: 고지한 상한과 도는 상한이 같다는 규칙이다
- #103 AC:160–161 — §6 표 「범위 질문 (1)」: 글자까지 그대로(§1 의 2) `[조사: 줄임]`
- #104 AC:161–162 — 위와 같다. codex 로 파일 내용이 넘어간다
- #105 AC:162–164 — 위와 같다 `[조사: 줄임]`
- #106 AC:166 — 위와 같다. `test_critiquing_artifacts_skill.sh:43` 이 문장 전체를 문다
- #109 AC:204 — §1: 스크립트의 stderr 와 멈춤 줄을 그대로 보인다 `[조사: 줄임]`
- #112 AC:238 — §1: 러너가 낸 `codex_profile` 줄을 그대로 보인다 `[조사: 줄임]`
- #113 AC:247 — §1 · §6: codex 를 돌리지 못했을 때의 알림, 글자까지 `[조사: 줄임]`
- #114 AC:248 — 위와 같다. 뒤의 「구분된 별도 라인」 괄호도 그대로 `[조사: 줄임]`
- #115 AC:265–266 — 위와 같다. 괄호도 그대로 `[조사: 줄임]`
- #124 AC:406 — §1 의 3 · §7(커밋 글). `scripts/artifact_commit.sh:11 · 22` 가 메시지를 그대로 쓴다 `[조사: 모름]`
- #125 AC:410–411 — §1 의 4: 커밋이 실패하면 알리고 루프를 멈춘다. 글자나 꼴을 정하지 않는다
- #127 AC:428–429 — §1 의 3 · §6 표: 라운드 히스토리의 기록 줄. 읽는 스크립트는 찾지 못했다. `test_critiquing_artifacts_skill.sh:210` 이 글자를 문다 `[조사: 줄임]`
- #133 AC:439 — §1: 펜스가 낸 멈춤 줄을 그대로 싣는다 `[조사: 줄임]`
- #306(AC 두 자리) AC:219 · 303 — §1: 펜스 안의 `echo` 글. 두 줄 다 지금 있고 글자가 같다. `shared/tests/test_model_tier_sites.sh` 의 `FALLBACK` 이 문다

**새로 찾은 자리** — 조사 표에 없던 것이다
#### 새-C1 AC:90 — 줄임
- 지금:
  > 「고치며 돌기」에서 `branch_ok: false`면 아래 안내 줄을 내고 멈춘다(E2b 끝의 「멈출 때의 선택」):
- 조사 판정: 없음(새 자리)
- 고침:
  > 「고치며 돌기」에서 `branch_ok: false`면 아래 사실을 알리고 멈춘다(E2b 끝의 「멈출 때의 선택」):
- 남는 알림: 멈춘다는 것. 까닭과 할 일은 아래 두 불릿(#90 · #91)
- 근거: §6 표 「대상 · 브랜치 · 커밋 상태 · 경로 인가의 안내 줄」 행 · §1 의 4 와 5. 「안내 줄을 낸다」 가 걷은 고정 문장을 가리킨다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:175` · 「「고치며 돌기」에서 `branch_ok: false`면 아래 안내 줄을 내고 멈춘다」 · 있음 · 깨지는가: 예 — 새 글자: 「「고치며 돌기」에서 `branch_ok: false`면 아래 사실을 알리고 멈춘다」

#### 새-C2 AC:181–183 — 줄임
- 지금:
  > 라운드당 디스패치는 기본 3(비평자 1 · codex 가용 시 1 · 반박자 1)이다 — 비평자 수는 E3 에서 정했다. 비평자를
  > `<k>` 명으로 정했으면 라운드당 `<k>`+2 이하이고, 동시 실행은 비평자 `<k>` 명 ∥ codex(adversarial 은 병합 후 순차)다.
  > 규모는 E3 에서 사용자가 정하고 아래 줄로 라운드마다 공시하며 라운드끼리는 순차라 subagent spray 아님.
- 조사 판정: 없음(새 자리)
- 고침:
  > 라운드당 디스패치는 기본 3(비평자 1 · codex 가용 시 1 · 반박자 1)이다 — 비평자 수는 E3 에서 정했다. 비평자를
  > `<k>` 명으로 정했으면 라운드당 `<k>`+2 이하이고, 동시 실행은 비평자 `<k>` 명 ∥ codex(adversarial 은 병합 후 순차)다.
  > 규모는 E3 에서 사용자가 정하고 라운드마다 부르기 전에 공시하며 라운드끼리는 순차라 subagent spray 아님.
- 남는 알림: 규모를 라운드마다 부르기 전에 공시한다
- 근거: #110 에서 줄의 꼴을 걷어 「아래 줄로」 가 가리킬 것이 없어진다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:71` · 「라운드당 디스패치는 기본 3(비평자 1 · codex 가용 시 1 · 반박자 1)이다」 · 있음 · 깨지는가: 아니오
  - 못 찾음(검색한 조각: 아래 줄로 라운드마다)

#### 새-C3 AC:286–288 — 줄임
- 지금:
  > 자리표는 비평자마다 `--findings critic-<i>.yaml` 하나씩이고, `[--findings codex.yaml]` 은 codex 가 가용 · 성공일 때만 싣는다. 병합 원본의 각 finding은 `dedup_key`를 갖는다(다음 단계 adversarial가 echo). 펜스가 0 이 아니면 그 라운드의 반박자를
  > 부르지 않고 4 의 합성도 돌리지 않는다 — 출력을 보이고 4 의 판정 실패 질문으로 간다. 그때 질문의 `<degraded_reason>` 자리는
  > `findings_load` 이고 `<사유 괄호>` 는 비운다(병합 단계가 실패했다).
- 조사 판정: 없음(새 자리)
- 고침:
  > 자리표는 비평자마다 `--findings critic-<i>.yaml` 하나씩이고, `[--findings codex.yaml]` 은 codex 가 가용 · 성공일 때만 싣는다. 병합 원본의 각 finding은 `dedup_key`를 갖는다(다음 단계 adversarial가 echo). 펜스가 0 이 아니면 그 라운드의 반박자를
  > 부르지 않고 4 의 합성도 돌리지 않는다 — 출력을 보이고 4 의 판정 실패 질문으로 간다. 그때 질문에서 알리는 사유는
  > `findings_load` 이고 `adversarial_slot` 의 값은 알리지 않는다(병합 단계가 실패했다).
- 남는 알림: 사유 `findings_load` · 이때 `adversarial_slot` 의 값은 없다 · 펜스 출력을 보인다(그대로)
- 근거: #119 의 자리표 `<degraded_reason>` · `<사유 괄호>` 가 없어져 가리키던 말을 고친다
- 무는 테스트:
  - `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:207` · 「--findings critic-1.yaml … --findings critic-k.yaml [--findings codex.yaml]」 · 있음(펜스) · 깨지는가: 아니오
  - 못 찾음(검색한 조각: 사유 괄호 · 비운다)

#### 새-C4 AC:356–357 — 줄임
- 지금:
  > 시작하는 줄이 있으면 `읽지 못함`)을 낸다 — 끝 값이 맞으면 `adversarial_slot: ok` 다. 응답이 비었으면(반박자가 죽어 빈 줄을
  > 쓴 경우) `adversarial_slot: 응답 없음` 이다 — 판정 실패 길은 같고 사유 괄호는 붙지 않는다.
- 조사 판정: 없음(새 자리)
- 고침:
  > 시작하는 줄이 있으면 `읽지 못함`)을 낸다 — 끝 값이 맞으면 `adversarial_slot: ok` 다. 응답이 비었으면(반박자가 죽어 빈 줄을
  > 쓴 경우) `adversarial_slot: 응답 없음` 이다 — 판정 실패 길은 같고 질문에서 이 값은 알리지 않는다.
- 남는 알림: 지금과 같다 — `응답 없음` 일 때는 질문에서 그 값을 알리지 않는다. 사유(`degraded_reason`)는 알린다
- 근거: 새-C3 과 같다
- 무는 테스트:
  - 못 찾음(검색한 조각: 사유 괄호는 붙지)

남기는 새 자리:

- 새-C5 AC:157 — 「`AskUserQuestion` 한 번에 두 질문을 싣는다」. 질문을 부르는 단위다(§2 끝의 도구 한도와 같은 갈래). 글자나 모양을 정하지 않는다
- 새-C6 AC:159 — 「(1) 대상 목록 · 모드 · 상한:」. 범위 질문 (1)의 머리라 함께 둔다(§6)
- 새-C7 AC:188 — 「시작 줄은 버리고 오류만 보인다」. §1 의 4(실패를 보인다)이고 펜스가 `>/dev/null` 로 이미 한다
- 새-C8 AC:248–257 — codex 배너의 `<skip_reason>` 값과 「배너 문구를 하나로 통일」 설명. #114 의 알림에 딸린 글이다
- 새-C9 AC:287 — 「출력을 보이고」. §1: 펜스 출력을 보인다(새-C3 의 문단에 그대로 남는다)
- 새-C10 AC:376 — 「목록만 surface, 수정 안 함」. §1 의 4: SUGGESTION 만 남으면 목록을 알리고 고치지 않는다
- 새-C11 AC:34 · 192–197 · 217 · 274–280 · 301 · 325–331 · 343–349 — 펜스 안의 `echo` 고정 글. §1: 고치지 않는다(조사의 새 자리 묶음과 같다)

PR #508 이 더한 리더 모델 글(AC:218 · 302 의 `--leader` 와 그 주석)은 펜스 안의 명령이고 화면 글이 아니다. PR #509 · #515 는 이 파일을 바꾸지 않았다.

### 자리 표 5 — 스크립트 · 역할 파일 · 지휘 문서

**바뀌는 행**
#### #273 QS/synthesize_findings.py:729–738 · `_ask_summary` — 지움
- 지금:
  > `ASK_SUMMARY_WIDTH = 80` 과 `def _ask_summary(f)` — 질문 줄에 실을 요약을 80자로 자른다
- 조사 판정: 걷음
- 고침:
  상수와 함수를 지운다(#276 과 한 묶음 — 723–763행)
- 남는 알림: 모양뿐 — 요약은 지적 표의 「내용」 칸에 자르지 않고 그대로 있다
- 근거: §3 `질문 줄:`
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_synthesize_ask_line.sh` 행

#### #274 QS/synthesize_findings.py:327–334 · 346–353 · 716–720 — 줄임
- 지금:
  > `dedup` 의 `if not _has_plain(merged): … merged["plain"] = g["plain"]`(327–334행, 주석 넷 포함) · `def _has_plain(f)` · `def _same_claim(a, b)`(346–353행) · `_summary_cell` 의 `if _has_plain(f): return _cell(f"{f['plain']} ({f.get('summary', '')})")`(716–720행)
- 조사 판정: 줄임
- 고침:
  `dedup` 의 물려받기 블록과 그 주석 넷을 지운다. `_has_plain` · `_same_claim` 을 지운다. `_summary_cell(f)` 은 `return _cell(f.get("summary", ""))` 한 줄과 docstring 「표의 「내용」 칸 — 요약.」 만 남긴다. `claim_key` 는 `finding_id` 지문이 쓰므로 그대로 둔다
- 남는 알림: 지적 표와 「낮춘 지적」 표의 「내용」 칸에 요약(`summary`)이 실린다 — 지적의 수 · 심각도 · 위치 · 낸 곳은 그대로다
- 근거: §3 `plain` 칸
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` · `test_synthesize_lowered.py` 행

#### #276 QS/synthesize_findings.py:723–763 · 796–799 · 806 — 지움
- 지금:
  > `ASK_LINE_HEAD = "질문 줄: "` · `ASK_NO_FINDINGS` · `ASK_COUNT_UNCONFIRMED` · `ASK_MAY_BE_MORE` · `def _ask_line(findings, n_block, degrade_count, unconfirmed)` · `render` 의 `degrade_count` 셈(796–799행)과 `out.append(ASK_LINE_HEAD + _ask_line(findings, n_block, degrade_count, unconfirmed))`(806행)
- 조사 판정: 모름
- 고침:
  상수 넷과 그 사이의 주석 두 줄(725–726행) · `_ask_line` · `render` 의 `degrade_count` 셈 네 줄 · `out.append(ASK_LINE_HEAD + …)` 한 줄을 지운다. `degrade_lines = _degrade_block(report, blocking)` 과 `DEGRADE_MARKER` 는 그대로다(`_degrade_block` 이 쓴다)
- 남는 알림: 모양뿐 — 막는 지적 수(`blocking:`) · 제안 수(`optional:`) · 낮춘 수(`lowered:`) · 되올린 번호(`restored:`) · 판정 degrade 줄 · 상태 줄(첫 줄)이 같은 출력에 그대로 있다
- 근거: §3 `질문 줄:` · AC3
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_synthesize_ask_line.sh` · `tools/plain-language/test_measure_output.py` 행

#### #282 QS/synthesize_artifact_findings.py:107–109 · 129–130 · 144–146 · 151 · 159 · 197–198 · 288–289 · 294–296 · 351 — 줄임
- 지금:
  > `def _has_plain(f)` · 세 곳의 `if "plain" in … and not _has_plain(…): del …["plain"]` · 두 곳의 물려받기(`by_key[k]["plain"] = g["plain"]` · `k["plain"] = g["plain"]`) · `fields` · `_HELD_FIELDS` · kept 목록의 `"plain"`
- 조사 판정: 줄임
- 고침:
  `_has_plain` 과 위 여덟 자리의 `plain` 줄을 지운다(세 튜플에서는 `"plain"` 항목만). 물려받기와 그 주석을 지우고, 본문이 비는 `for k in kept:` 루프(294–296행)도 지운다 — `L.absorbed(…)` 와 `continue` 는 그대로다
- 남는 알림: kept · 판정 못 한 지적에 `summary` 가 실린다 — 지적의 수와 심각도는 그대로다
- 근거: §3 `plain` 칸
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #283 QS/build_codex_prompt.py:93 — 지움
- 지금:
  > `      "plain": "<optional: the same finding in one plain sentence a first-time reader understands, no internal IDs>",`
- 조사 판정: 줄임
- 고침:
  그 줄을 지운다. 위의 `"summary": "<one sentence>",` 와 아래 `"proposed_fix"` 줄은 그대로다
- 남는 알림: 모양뿐 — codex 리뷰어가 내는 지적의 나머지 칸은 그대로다
- 근거: §3 · 역할 파일 절(리뷰어에게 같은 것을 시키는 네 곳 — 보안 리뷰를 받는다)
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #284 QS/build_artifact_codex_prompt.py:69 — 지움
- 지금:
  > `    plain: "optional — the same finding in one plain sentence for a first-time reader, no internal IDs"`
- 조사 판정: 줄임
- 고침:
  그 줄을 지운다. 위의 `summary: "one sentence"` 는 그대로다
- 남는 알림: 모양뿐
- 근거: §3 · 역할 파일 절(네 곳 가운데 하나)
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #295 shared/codex/codex_findings_to_yaml.py:66 · 107–110 · 122 — 줄임
- 지금:
  > `DEFAULT_KEYS = ("file", "line", "severity", "confidence", "summary", "proposed_fix", "plain")` · `def _usable_plain(v) -> bool` · `if k in f and (k != "plain" or _usable_plain(f[k])):`
- 조사 판정: 줄임
- 고침:
  `DEFAULT_KEYS` 에서 `"plain"` 을 뺀다. `_usable_plain` 을 지운다. 122행은 `if k in f:` 로 고친다. `DESIGN_KEYS` · `DOCREVIEW_KEYS` 는 그대로다
- 남는 알림: codex 가 낸 지적은 `plain` 이 있든 없든 모두 YAML 로 나간다(그 칸만 싣지 않는다)
- 근거: §3 — quality-gates 와 spec-distill 이 링크로 싣는 파일이라 두 플러그인의 판이 오른다(§9)
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #313 AG/artifact-critic.md:55 — 지움
- 지금:
  > `plain: "optional — the same finding in one plain sentence for a first-time reader, no internal IDs"`
- 조사 판정: 걷음
- 고침:
  그 줄을 지운다(역할 파일 표 2)
- 남는 알림: 모양뿐
- 근거: 설계 「역할 파일」 표 2
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #314 AG/artifact-adversarial.md:69 — 지움
- 지금:
  > `plain: "optional — one plain sentence for a first-time reader, no internal IDs"`
- 조사 판정: 걷음
- 고침:
  그 줄을 지운다(역할 파일 표 3)
- 남는 알림: 모양뿐
- 근거: 설계 「역할 파일」 표 3
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #316 AG/code-recritic.md:78 — 줄임
- 지금:
  > — 무엇을 왜 낮췄는지 인용과 함께 처음 보는 사람이 읽을 한 문장으로 쓴다.
- 조사 판정: 걷음
- 고침:
  > — 무엇을 왜 낮췄는지 인용과 함께 쓴다.
- 남는 알림: 무엇을 왜 낮췄는지 · 인용. 같은 줄의 앞 문장(#315)과 뒤 문장(「문제를 고친다는 변경에서, … 낮추지 않는다.」 — PR #509)은 글자 그대로다
- 근거: 설계 「역할 파일」 표 6
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_lowered_gate_wiring.sh` 행

#### #317 AG/code-recritic.md:82 — 지움
- 지금:
  > `plain`(선택)에는 같은 지적을 처음 보는 사람이 읽을 쉬운 한 문장을 — 내부 번호 없이 — 쓴다.
- 조사 판정: 걷음
- 고침:
  그 문장을 지운다(역할 파일 표 4). 같은 줄의 다른 문장은 그대로다
- 남는 알림: 모양뿐
- 근거: 설계 「역할 파일」 표 4
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #318 AG/code-recritic.md:110 — 지움
- 지금:
  > `plain: "선택 — 처음 보는 사람이 읽을 쉬운 한 문장"`
- 조사 판정: 걷음
- 고침:
  그 줄을 지운다(역할 파일 표 5)
- 남는 알림: 모양뿐
- 근거: 설계 「역할 파일」 표 5
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` 행

#### #320 AG/security-reviewer.md:106 — 지움
- 지금:
  > `plain: <optional — the same finding in one plain sentence a first-time reader understands, no internal IDs>`
- 조사 판정: 걷음
- 고침:
  그 줄을 지운다(역할 파일 표 1)
- 남는 알림: 모양뿐
- 근거: 설계 「역할 파일」 표 1
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `test_plain_field_path.sh` · `test_security_reviewer_behavior.py` 행

**남기는 행** — 조사 표의 그 행을 다시 읽고 손대지 않기로 한 것이다
- #275 QS/synthesize_findings.py · `_status_line` — §1: 스크립트가 낸 상태 줄이다. `test_plain_synth_output.sh` 가 첫 줄을 글자로 문다 `[조사: 줄임]`
- #277 QS/synthesize_findings.py · `render` 의 제목과 표 머리 — §1: 스크립트 출력이고 SKILL 의 확인 펜스가 표 머리를 글자로 읽는다 `[조사: 줄임]`
- #278 QS/synthesize_findings.py · `blocking:` · `optional:` · `lowered:` — §7 `[조사: 모름]`
- #279 QS/synthesize_findings.py · `_degrade_block` — §1 글자까지 남기는 알림(`판정 degrade`)
- #280 QS/synthesize_findings.py · dropped as malformed — §1 글자까지 남기는 알림
- #281 QS/synthesize_findings.py · `_lowered_lines` — §1: 스크립트 출력이고 `L<k>` 칸을 펜스가 읽는다 `[조사: 줄임]`
- #285 QS/render-terminal.py — 「작성자가 정한 것」 2: 스크립트의 출력 꼴은 이 에픽이 고치지 않는다 `[조사: 걷음]`
- #286 QS/with-suite-lock.sh:38 — §1: 스크립트가 낸 알림
- #287 QS/run_codex_reviewer.sh — §1: 스크립트가 낸 알림
- #288 QS/publish-comment.sh:240 — §5: 글자까지 남긴다
- #289 QS/publish-comment.sh:23 · 167 — §1 의 2(보안)
- #290 QS/publish-comment.sh:155 — §1 의 2(보안)
- #291 shared/entry/entry_preflight.py · sentinel — §1 의 1
- #292 shared/entry/entry_preflight.py · switch_lines — §1 의 2
- #293 shared/entry/entry_preflight.py · unreadable_line — §1 의 2
- #294 shared/deps/check_deps.py:55 — §1: 스크립트가 낸 알림
- #296 shared/adjudication/render_disposition.py · line1/line2 — 설계 Files to Modify 「고치지 않는 파일」(`shared/adjudication/`) `[조사: 줄임]`
- #297 shared/adjudication/render_disposition.py · line3 — 위와 같다 `[조사: 걷음]`
- #298 shared/settings/brief_body.py:368–377 — quality-gates 의 화면 글이 아니다
- #299 shared/settings/brief_body.py — §1 의 1
- #306 QP:473 · 532 · 725 · AC:219 · 303 — §1: 펜스 안의 `echo` 글(설정을 읽지 못해 두 칸을 뺀다는 알림). `shared/tests/test_model_tier_sites.sh` 가 문다
- #307 QP · AC · DT 펜스 `echo` 묶음 — §1: 펜스가 내는 고정 멈춤 줄
- #310 QS 스크립트 stderr 알림 묶음 — §1: 스크립트가 낸 실패 · 건너뜀 줄
- #311 QS/verdict.py · `render_line` — §1 의 1: 판정 줄
- #312 AG/artifact-critic.md:54 `summary: "one sentence"` — 설계 「역할 파일」: 표 한 칸에 들어가는 요약의 형식이다 `[조사: 걷음]`
- #315 AG/code-recritic.md:78 「lower 의 `evidence` 는 … 사용자가 되올릴지 고른다」 — 「작성자가 정한 것」 8: 리뷰어가 근거를 왜 그렇게 써야 하는지 알리는 사실이다 `[조사: 줄임]`
- #319 AG/security-reviewer.md:105 `summary: <one-sentence describing the vulnerability and its path>` — 설계 「역할 파일」 `[조사: 걷음]`

**새로 찾은 자리** — 조사 표에 없던 것이다
#### 새-M1 QS/synthesize_findings.py:25–27(머리 docstring) — 줄임
- 지금:
  > 본 보고서는 개수 줄 다음에 `blocking: N`(살아남은 CRITICAL·IMPORTANT) · `optional: M`(SUGGESTION) ·
  > `lowered: K`(K-4 · `_lowered_lines`)를 싣고, 그다음(되올림이 있으면 `restored:` 다음) 질문 창에 싣는 한 줄
  > `질문 줄: …`(`_ask_line`)을 싣는다. confidence 는 읽지 않는다 — 오탐 거르기는 재비판의 관문 A 가 한다.
- 조사 판정: 없음(새 자리)
- 고침:
  > 본 보고서는 개수 줄 다음에 `blocking: N`(살아남은 CRITICAL·IMPORTANT) · `optional: M`(SUGGESTION) ·
  > `lowered: K`(K-4 · `_lowered_lines`)를 싣는다(되올림이 있으면 그다음에 `restored:`). confidence 는 읽지 않는다 — 오탐 거르기는 재비판의 관문 A 가 한다.
- 남는 알림: 모양뿐 — 없어진 줄을 설명하던 주석이다
- 근거: §3 `질문 줄:` — 코드와 그 설명을 함께 걷는다
- 함께 고칠 테스트: 없음

#### 새-M2 `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`:201 — 줄임
- 지금:
  > 쉬운 한 문장(`plain`, 없으면 `summary`)
- 조사 판정: 없음(새 자리)
- 고침:
  > 요약(`summary`)
- 남는 알림: 지적마다 요약이 실린다 — 그 문장의 나머지(고칠 방법 · 낮춘 이유 등)는 글자 그대로다
- 근거: §3 「지적 목록이 요약을 싣는다」 · Files to Modify 의 `qg-review.md` 한 구절
- 함께 고칠 테스트: 테스트 표 「과제 2」 의 `plugins/spec-distill/tests/test_qg_review_readable.sh` 행

#### 새-M3 `plugins/quality-gates/tests/e2e-scenarios.md`:183 — 줄임
- 지금:
  > - `리뷰 범위: 토픽 …` 한 줄.
- 조사 판정: 없음(새 자리)
- 고침:
  > - 리뷰 범위가 토픽이라는 알림(토픽 키 · 바뀐 파일 수 · 구성원).
- 남는 알림: #170 과 같다 — 사람이 읽는 손 확인 시나리오의 기대 줄이 걷은 고정 문장을 인용한다
- 근거: #170 이 그 줄의 글자를 걷는다. 돌아가는 단언이 아니다
- 함께 고칠 테스트: 없음

#### 새-M4 `plugins/quality-gates/.claude-plugin/plugin.json`:3 · `.claude-plugin/marketplace.json`:11 의 설명 — 줄임(두 자리의 글자가 같다)
- 지금: 「posts that verdict with a plain-language summary as one new comment」
- 조사 판정: 없음
- 고침: 「posts that verdict with a summary of the change as one new comment」
- 남는 알림: 열린 PR 이 있으면 판정과 변경 요약을 새 코멘트 하나로 단다는 것
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`)
- 무는 테스트: `shared/tests/test_charter_citations.sh` 의 `QG_DESC` · 설명 통째 · 있음 · 깨짐 예 — 그 글자를 같은 커밋(fc352b67e)에서 맞췄다

#### 새-M5 `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`:202 — 줄임
- 지금: 「qg 가 낸 범위 공시 줄 · 판정 줄 · 겹침 줄」
- 조사 판정: 없음
- 고침: 「qg 가 알린 리뷰 범위, qg 가 낸 판정 줄 · 겹침 줄」
- 남는 알림: 리뷰 범위가 마지막 보고에 실린다 — 글자 그대로가 아니라 사실로. 판정 줄과 겹침 줄은 전과 같이 글자 그대로다
- 근거: 사용자가 2026-12-24 에 이 PR 에서 함께 고치기로 했다(머지 앞 리뷰의 제안과 옛 표현 — 설계 `## 지휘 기록`). qg 가 범위를 고정 문장으로 내지 않게 되어(#169 · #170) 글자 그대로 옮길 줄이 없다
- 무는 테스트: D/test_qg_review_reference.sh 「overlap_line_carried: 담당자 마지막 보고가 겹침 줄을 글자 그대로 싣는다」 · `판정 줄 · 겹침 줄(…)을 글자 그대로` · 있음 · 깨짐 아니오. 범위 구절을 무는 단언은 못 찾음

### 자리 표의 수

조사의 262행을 모두 덮었다(빠진 행 · 두 번 적힌 행 없음 — AC1).

| 판정 | 조사의 행 | 새로 찾은 자리 |
|---|---|---|
| 지움 | 15 | 0 |
| 줄임 | 89 | 22 |
| 남김 | 158 | 32 |
| 더함 | 0 | 1 |
| 합 | 262 | 55 |

새로 찾은 자리 가운데 여섯(새-B13 · 새-D13 – 새-D15 · 새-M4 · 새-M5)은 구현 뒤 사용자가 함께 고치기로 한 자리다. 새-D13 은 남김에서 줄임으로 옮겼고 나머지 다섯은 새로 더했다.

조사의 판정은 걷음 36 · 줄임 155 · 남김 50 · 모름 21 이었다. 조사는 「화면 글을 정하는 문장인가」 로 갈랐고, 이 표는 설계 §1 의 다섯 줄을 위에서부터 대어 다시 갈랐다. 조사 때 줄임이던 행의 절반 남짓이 남김이 된 까닭은 설계 §1 이 「기본은 남김」 이고 「그대로 보인다」 문장 · 글자까지 남기는 알림 · 스크립트와 펜스가 내는 줄 · 기록 파일의 꼴을 걷지 않기 때문이다.

**조사와 다르게 가른 행**

- **걷음 → 남김 (9)** — 걷으면 알림이나 규칙이 사라진다.
  - #156 · #188: 언제 알리지 않는지를 정하는 문장이다(§1 의 4). 꼴을 시키지 않는다.
  - #219 · #229: 설계 §4 가 「걷는 것 없음」 으로 둔 고칠 목록과, 펜스가 내는 끝 표 · 판정 줄이다.
  - #62: 실행 승인 질문의 한 줄이다(§1 의 2 · AC7).
  - #285 · #297: 스크립트의 출력 꼴과 `shared/adjudication/` 이다(「작성자가 정한 것」 2 · 고치지 않는 파일).
  - #312 · #319: 역할 파일의 `summary` 형식 줄이다(설계 「역할 파일」 이 남긴다).
- **걷음 → 줄임 (15)** — 문장을 통째로 지우면 알릴 사실이 함께 빠진다. 꼴만 떼고 사실을 남겼다: #101 · #108 · #128 · #129 · #130 · #143 · #162 · #165 · #209 · #235 · #237 · #245 · #255 · #262 · #316.
- **걷음 → 지움 (12)** — 조사와 같은 방향이다(문장이 통째로 없어진다): #78 · #178 · #191 · #207 · #236 · #238 · #273 · #313 · #314 · #317 · #318 · #320.
- **줄임 → 남김 (86)** — 다시 읽으니 걷을 꼴이 없거나 설계가 글자까지 남긴 자리다. 행마다의 까닭은 자리 표의 「남기는 행」 에 있다.
  - `quality-pipeline` 의 앞쪽 — 「그대로 보인다」 문장, 글자까지 남기는 알림, 펜스나 스크립트가 내는 줄, 언제 알리는지만 정하고 꼴은 시키지 않는 문장(§1): #140 · #144 · #145 · #148 · #149 · #151 · #152 · #153 · #154 · #155 · #159 · #160 · #161 · #168 · #175 · #176 · #181 · #182 · #183 · #184 · #185 · #186 · #187 · #189 · #190 · #192 · #193 · #195 · #197 · #199 · #200 · #201 · #202 · #300 · #302 · #303.
  - `quality-pipeline` 의 뒤쪽 — 낮춘 지적 질문의 답을 읽는 규칙과 확인 펜스, 고칠 목록 · 결과 파일 · PR 댓글에서 글자까지 남긴 문장, 걸음의 차례를 정하는 문장(§4 · §5 · §7): #212 · #214 · #218 · #220 · #221 · #222 · #223 · #224 · #225 · #226 · #228 · #232 · #246 · #247 · #248 · #249 · #250.
  - 참고 문서 — e2e 의 실행 승인 질문과 갈래 이름, 차등 테스트의 펜스와 글자까지 남기는 알림(§1 · §6 · §7): #57 · #58 · #60 · #61 · #70 · #72 · #74 · #76 · #253 · #254 · #256 · #257 · #258 · #263 · #264 · #265 · #267.
  - 문서 비평 — 범위 질문 · 스위치 문장 · 펜스가 내는 줄 · 갈래의 이름 · 커밋과 기록의 글(§6 · §7): #86 · #97 · #103 · #105 · #109 · #112 · #113 · #114 · #115 · #127 · #133.
  - 스크립트가 내는 줄과 고치지 않는 파일, 재비판 역할 파일의 「그대로 보이고」: #275 · #277 · #281 · #296 · #315.
- **줄임 → 지움 (2)** — #283 · #284: codex 프롬프트의 `plain` 줄이다. 줄일 것이 아니라 그 줄이 없어진다(§3).
- **줄임 → 줄임 (67) · 남김 → 남김 (50)** — 조사와 같다.

**「모름」 21행**

- 남김 (13) — #66 · #67(e2e 의 남기는 자리) · #79(리뷰어에게 가는 근거 문서) · #124(커밋 글 — 스크립트가 그대로 쓴다) · #150(의도 파일의 첫 줄) · #172(시작 줄 — 글자까지 그대로) · #211 · #213(추천을 달지 않는다) · #217(고칠 목록의 줄 꼴) · #231(`result.md` 의 절) · #239(PR 댓글에서 글자까지 남긴 문장) · #269(상태 파일의 꼴) · #278(`blocking:` · `optional:` · `lowered:`).
- 줄임 (7) — #111 · #116 · #177 · #179 · #304(등급을 옮긴 알림 — E8 과 같은 꼴) · #171(알림의 자리) · #198(판정 제목).
- 지움 (1) — #276(`질문 줄:` 의 코드).

스스로 가르지 못해 물음으로 올린 행은 없다.

## 테스트 표

걷는 문장과 칸을 보던 확인을 어떻게 할지의 표다(`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」). **사용자가 이 표를 승인한 뒤에만** 과제 2 – 4 가 테스트를 고치는 커밋을 만든다(AC13). 새 테스트와 새 단언은 만들지 않는다 — 있는 확인을 지우거나, 줄이거나, 기대 글자를 고치거나, 다른 파일로 옮길 뿐이다.

- **만든 방법:** 자리 표의 고침을 모두 넣은 사본에서 이 계획이 고치는 파일을 읽는 테스트 168개(부록 B 의 165개와 README · CHANGELOG 를 읽는 셋)를 고치기 전과 뒤로 돌려, 새로 실패한 확인 143줄(테스트 27개)을 하나씩 원인 행에 댔다. 실패하지는 않지만 뜻이 사라지는 확인(볼 글자가 없어져 무엇이 와도 통과하는 것)도 찾아 넣었다. 새 글자는 모두 고친 사본에 적힌 횟수만큼 있는 것을 확인했다. 고친 테스트를 돌려 보지는 않았다 — 과제의 「붉은 것 확인 → 통과 확인」 걸음이 한다.
- **판정:** 번호는 `docs/testing.md` 「값 대비 비용」 의 줄이다. 「1 지움」 은 지키던 문장이나 칸이 없어져 지킬 것을 댈 수 없는 확인, 「2 합침」 은 같은 것을 다른 테스트가 지키는 확인(상대를 열어 본 것만), 「4 줄임」 은 문장 전체나 고정 글자를 보던 확인을 남는 뜻의 조각으로 바꾸는 것, 「고침」 은 지키는 것은 그대로 두고 기대 글자 · 앵커 · 라벨만 새 글에 맞추는 것이다.
- **첫 칸:** 경로를 적지 않은 테스트는 `plugins/quality-gates/tests/` 아래다. 줄 번호는 계획을 쓴 때(`24115da52`)의 테스트 파일 기준이고, `#n` · `새-…` 는 원인인 자리 표의 행이다.
- **줄인 확인:** 떨어지는 조각을 다른 글자로 바꾼 사본에서 그 테스트를 돌려, 줄인 확인이나 표에 적은 다른 확인이 붉어지는지 본다(`docs/testing.md` 의 줄이기 규칙). 붉어지지 않는 조각이 조건 · 대상 · 범위 · 금지 · 받는 곳이면 새 낱말에 넣는다.
- **보안 갈래:** 다섯째 칸에 줄 범위를 적은 확인은 1번 · 4번 판정을 쓰지 않았다(모두 고침이거나 손대지 않는다). 고칠 때 `docs/testing.md` 「보안 갈래」 의 변이 넷과 양성 대조를 그 줄 범위에 돌려, 고친 뒤에도 붉어지는 것을 확인한다.
- **표에 없는 확인이 실패하면** Global Constraints 의 좁은 조건으로 가른다.
- 표 칸에 적느라 세로줄 앞에 역슬래시가 붙은 글자는 표 아래 「넣을 글자 그대로」 를 쓴다.

### 과제 2 — `plain` 칸과 `질문 줄:`

| 테스트(파일과 케이스) | 판정 | 지키던 것 — 사라지는 확인을 쉬운 말로 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_code_recritic_frontmatter.sh` 「본문: lower 불릿 전체가 그대로다」(88–93행) — #316 | 고침 — 92행의 `무엇을 왜 낮췄는지 인용과 함께 처음 보는 사람이 읽을 한 문장으로 쓴다.` 를 `무엇을 왜 낮췄는지 인용과 함께 쓴다.` 로. 나머지 글자는 그대로 | 재비판자가 지적을 낮추는 규칙이 처음부터 끝까지 그대로인지 본다. 지키는 것은 그대로다 | — | **보안 갈래 — 88–93행**(리뷰어 정의의 규칙과 문턱) |
| `test_lowered_gate_wiring.sh` 「persona: 낮춘 지적 문장」(186행) — #316 | 고침 — `'lower 의 \`evidence\` 는 사용자에게 보고서 「낮춘 지적」 절로 그대로 보이고 사용자가 되올릴지 고른다 — 무엇을 왜 낮췄는지 인용과 함께 쓴다.'` | 낮춘 이유가 사용자에게 그대로 보이므로 무엇을 왜 낮췄는지 인용과 함께 쓰라고 적혀 있는지 본다. 지키는 것은 그대로다 | — | **보안 갈래 — 186행**(리뷰어 정의의 규칙과 문턱) |
| `tools/plain-language/test_measure_output.py` `test_live_qg_question_templates_count_as_status` 의 `<ask-line>` 쪽(181–182행 · 184행의 `.replace("<ask-line>", …)`) — #276 | 1 지움 | 지금 SKILL 의 `qg …` 로 시작하는 질문 틀이 그 한 줄을 싣는지 본다. 그런 틀은 고치기 전에도 0개라 이 확인은 이미 한 번도 돌지 않았다. 대조 질문으로 측정이 도는 부분(183–191행)은 남는다. 이 함수의 실패는 180행이고 B 몫이다 | — | 아니다 |
| `test_plain_field_path.sh` 머리 주석 4–5행 · `# guards:` 2행 · 25행과 38행의 주석(단언 아님) — #274 · #282 · #283 · #284 · #295 · #313 · #314 · #317 · #318 · #320 | 고침 — `# guards:` 는 남는 단언이 읽는 일곱만: `plugins/quality-gates/scripts/synthesize_findings.py` · `plugins/quality-gates/scripts/synthesize_artifact_findings.py` · `shared/codex/codex_findings_to_yaml.py` · `plugins/quality-gates/agents/security-reviewer.md` · `plugins/quality-gates/agents/code-recritic.md` · `plugins/quality-gates/tests/lib/recritic_fixture.sh` · `plugins/quality-gates/scripts/extract_codex_artifact_yaml.py`. 4–5행은 「`plain` 이 든 지적도 버려지지 않고 끝까지 간다 · 재비판자에게 `plain` 을 넘기지 않는다」 로, 38행은 「리뷰어 도구 목록은 읽기뿐이다(Law 2)」 로. 25행은 지운다 | 주석이 없어진 칸을 있다고 말한다. 31 · 34 · 35행까지 지워지면 `flat` 과 `S` 도 쓰이지 않아 함께 지운다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9 형식: security-reviewer …」(26행) — #320 · 「artifact-critic …」(27행) — #313 · 「artifact-adversarial …」(28행) — #314 · 「AC9 형식(D2.8): code-recritic 의 added 문장에 plain」(32행) — #317 · 「… 출력 예시에 plain」(33행) — #318 | 1 지움 | 리뷰어 정의 넷의 출력 형식에 쉬운 한 문장 칸(`plain`)이 적혀 있는지 본다. 칸이 없어져 볼 것이 없다 | — | 아니다 — 리뷰어 정의 파일을 읽지만 무는 것은 글의 모양을 정하는 선택 칸이다. 찾을 것 · 심각도 · 인용 의무 같은 규칙이나 문턱이 아니다 |
| `test_plain_field_path.sh` 「AC9 형식: codex 코드 리뷰 프롬프트에 plain 칸」(29행) · 「… 빌더의 PROMPT_TEMPLATE 이 plain 을 싣는다」(37행) — #283 · 「codex 비코드 리뷰 프롬프트에 plain 칸」(30행) — #284 | 1 지움 | codex 에 보내는 두 프롬프트가 쉬운 한 문장 칸을 청하는지 본다. 청하지 않게 되어 볼 것이 없다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9 형식(D2.8): 재비판 프로필의 added 형식에 plain」(31행) — #78 | 1 지움 — 단언 한 줄을 지운다. 2행 `# guards:` 목록의 `plugins/quality-gates/references/recritic-code-profile.md` 도 뺀다(이 파일에서 그 프로필을 읽는 곳이 31행뿐이다) | 재비판자가 새로 더한 지적에 쉬운 한 문장(`plain`)도 쓰라고 프로필에 적혀 있는지 본다. 그 문장을 지우므로 더는 확인하지 않는다. 지적의 내용은 `summary` 칸에 남는다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9 형식(D2.8 · R3): 외부 리뷰어 dispatch 프롬프트가 plain 을 묻는다」(34행) — #178 | 1 지움 — 덤으로 보던 `summary` · `proposed_fix` 는 `test_skill_run_contract.sh` 로 옮긴다: 외부 리뷰어 프롬프트 펜스에 `'summary, proposed_fix'` 가 있다 | 외부 리뷰어에게 보내는 글에 「같은 지적을 쉬운 한 문장으로도 적어 달라」 는 칸이 있는지 본다. 그 칸을 없애므로 지킬 것이 없다. `summary` · `proposed_fix` 를 달라는 말이 있는지는 옮긴 확인이 본다 | — | 아니다 |
| `test_plain_field_path.sh` 「R4: 오케스트레이터가 findings.yaml 에 plain 을 옮기고 지어내지 않는다」(35행) — #191 | 1 지움 | 리뷰어가 쓴 쉬운 문장(`plain`)을 그대로 옮기고 없으면 만들어 넣지 말라고 적혀 있는지 본다. 그 칸을 없애므로 옮길 것이 없다. 지우면 `plain` 을 옮기는 규칙은 더는 확인되지 않는다. #191 만 들어간 상태에서도 이 줄만 지우면 통과한다 | — | 아니다(같은 파일의 39 · 40행은 리뷰어의 `tools:` 를 보는 **보안 갈래**다 — 이 행이 건드리지 않고 그대로 둔다) |
| `test_plain_field_path.sh` 「AC9: plain 이 먼저, 원래 요약은 뒤 괄호」(50행) — #274 | 4 줄임 — 새 정규식 `'\| SQL 문자열 결합 \| security-reviewer \|$'`, 새 라벨 `"옛 리뷰어가 plain 을 내도 그 지적이 요약으로 표에 있다"` | 표에 쉬운 문장이 먼저, 요약이 괄호로 나오는지 본다. 줄인 뒤: `plain` 이 든 지적도 버려지지 않고 요약으로 표에 나온다. 입력(44행)의 `plain` 은 그대로 넣는다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9(Review Focus 1): plain 없는 지적도 지금처럼 나온다」(51행) — #274 | 2 합침 | `plain` 이 없는 지적이 요약과 낸 곳으로 표에 나오는지 본다. 이제 모든 지적이 그렇게 나온다 | `test_plain_synth_output.sh` 「그 앵커로 자른 범위에 지적 행이 든다…」 — 행 전체(심각도 · 위치 · 요약 · 낸 곳)를 본다 | 아니다 |
| `test_plain_field_path.sh` 「공백뿐인 plain 은 없는 것으로 친다」(52행) · 「렌더: 문자열이 아닌 plain(숫자) …」(245행) · 「렌더: 빈 plain …」(246행) · 「렌더: 문자열이 아닌 plain(목록) …」(247행) — #274 | 1 지움 | 쓸 수 없는 `plain`(공백 · 숫자 · 빈 글 · 목록)이면 요약만 보이는지 본다. 합성기가 `plain` 을 아예 읽지 않아 가를 갈래가 없다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9: codex 변환이 plain 을 넘긴다」(67행) · 「#5: 변환기는 문자열 plain 만 넘기고 …」(85행) — #295 | 1 지움 | codex 응답을 YAML 로 바꿀 때 `plain` 을 싣고 이상한 값은 빼는지 본다. 이제 그 칸을 싣지 않는다 | — | 아니다 — 값의 꼴을 가르지만 화면에 이상한 글자가 나오지 않게 하려던 것이고, 그 값이 지나갈 길이 없어졌다 |
| `test_plain_field_path.sh` 「AC9: codex 지적의 plain 이 화면에 먼저 나온다」(73행) — #295 · #274 | 4 줄임 — 새 정규식 `'\| 경계 검사 누락 \| codex-reviewer \|$'`, 새 라벨 `"codex 가 plain 을 내도 그 지적이 변환 · 합성을 지나 표에 있다"` | codex 지적의 쉬운 문장이 표에 먼저 나오는지 본다. 줄인 뒤: codex 응답이 변환과 합성을 지나 표까지 이어진다. 입력(63행)의 `plain` 은 그대로 넣는다 | — | 아니다 |
| `test_plain_field_path.sh` 「#5(양의 짝): 지적 넷은 모두 남는다」(86행) — #295 | 2 합침 | `plain` 이 목록 · 객체 · 숫자여도 codex 지적이 버려지지 않는지 본다. 변환기가 그 칸을 읽지 않아 꼴에 따른 차이가 없다. 74–94행의 준비물도 함께 지운다 | 같은 파일 73행(줄인 것) — `plain` 이 든 codex 지적이 표에 남는지 본다 | 아니다 |
| `test_plain_field_path.sh` 「#5: 목록 plain 의 파이썬 표기가 화면에 없다」(95행) · 「#5: 목록 / 객체 / 숫자 plain 지적은 요약만 나온다」(96 · 97 · 98행) · 「#5(양의 짝): 문자열 plain 은 그대로 먼저 나온다」(99행) — #295 · #274 | 1 지움 | 이상한 `plain` 이 화면에 새지 않고 멀쩡한 `plain` 은 먼저 나오는지 본다. 99행이 95행의 양성 짝이라, 99행이 사라지면 95행은 무엇이 와도 통과한다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9(D2.8): 재비판 added 의 plain 이 화면에 먼저 나온다」(112행) — #274 | 1 지움 | 재비판자가 더한 지적의 쉬운 문장이 먼저 나오는지 본다. 더한 지적이 표에 있다는 사실은 남는다. 101–111행의 준비물도 함께 지운다 | 남는 사실: `test_synthesize_promoted_findings.sh` 「1 — promoted new_finding row present in output table」 | 아니다 |
| `test_plain_field_path.sh` 「AC9: artifact key 단계가 plain 을 넘긴다」(117행) · 「AC9: artifact synth 의 kept 에 plain 이 남는다」(121행) — #282 | 1 지움 | 문서 비평의 두 합성 단계가 쉬운 문장을 끝까지 옮기는지 본다. 옮기지 않게 됐다. 지적 자체가 끝까지 가는 것은 135행이 본다 | — | 아니다 |
| `test_plain_field_path.sh` 「#4: 비코드 codex 추출기가 plain 을 넘긴다」(129행) — #282 | 1 지움 | 추출기 출력에 `plain` 이 남는지 본다. 추출기는 받은 칸을 그대로 옮기므로 지금도 통과하지만, 다음 단계가 그 칸을 버려 지킬 뜻이 없다 | — | 아니다 |
| `test_plain_field_path.sh` 「#4: 비코드 codex 의 plain 이 추출 · key · synth 를 지나 kept 에 남는다」(134행) — #282 | 1 지움 | 문서 비평의 codex 지적에서 쉬운 문장이 끝까지 남는지 본다 | — | 아니다 |
| `test_plain_field_path.sh` 「#4(양의 짝): 그 지적의 요약도 kept 에 있다」(135행) — #282 | 고침 — 단언은 그대로, 라벨만 `"비코드 codex 지적이 추출 · key · synth 를 지나 kept 에 있다"` | 문서 비평의 codex 지적이 세 단계를 지나 끝까지 남는지 본다. 설계가 남기라고 한 사실이다. 라벨의 「양의 짝」 이 가리키던 134행이 없어진다 | — | 아니다 |
| `test_plain_field_path.sh` 「AC9: key 단계가 쓸 수 없는 plain 만 빼고 …」(139행) · 「AC9: synth 의 kept 에 쓸 수 없는 plain …」(151행) · 「I1: new_findings 의 공백뿐인 / 숫자 plain …」(161 · 162행) — #282 | 1 지움 | 이상한 `plain` 만 빠지고 지적은 남는지 본다. 이제 모든 `plain` 이 똑같이 빠져 가를 갈래가 없다 | 남는 사실(반박자가 더한 지적이 남는다): `test_synthesize_artifact_findings.sh` 「adversarial new_findings kept」 | 아니다 |
| `test_plain_field_path.sh` 「I1: 같은 키로 흡수될 때 … 물려받는다」(160행) · 「I1(양의 짝): new_findings 의 쓸 수 있는 plain …」(163행) · 「I1: … 덮어쓰지 않는다」(169행) — #282 | 1 지움 | 문서 비평에서 겹친 지적을 합칠 때 쉬운 문장을 물려받는 규칙을 본다. 물려받기가 없어졌다 | 남는 사실(겹친 지적을 흡수로 센다): `test_synthesize_artifact_findings.sh` 「kept_keys 중복 흡수가 세어진다」 | 아니다 |
| `test_plain_field_path.sh` 「Review Focus 2: plain 의 \| 와 개행이 표 행을 깨지 않는다」(177행) · 「Review Focus 2: \| 는 이스케이프되고 개행은 공백이 된다」(178행) — #274 | 고침 — 입력(173행)에서 `plain` 줄을 빼고 그 글을 요약으로 옮긴다: `summary: "왼쪽 \| 오른쪽\\n둘째 줄"`. 178행 새 정규식 `'\| 왼쪽 \\\| 오른쪽 둘째 줄 \| security-reviewer \|$'`. 177행은 라벨만 `"요약의 \| 와 개행이 표 행을 깨지 않는다"` | 리뷰어가 쓴 글에 세로줄이나 줄바꿈이 있어도 지적 표가 깨지지 않는지 본다. 그대로 두면 177행은 `plain` 을 싣지 않아 늘 통과한다. 「내용」 칸에서 이것을 보는 다른 테스트를 찾지 못했다 | 열어 봤다 — 겹침 아님: `test_synthesize_lowered.py` 의 `test_reason_cell_escapes_pipe` 는 「낮춘 이유」 칸만, `test_synthesize_pre_merge.py` 의 `test_fix_line_file_with_newline_one_line` 은 「고칠 방법」 줄만 본다 | **보안 갈래로 본다(애매해서) — 173 · 177–178행**(믿지 않는 입력의 검증) |
| `test_plain_field_path.sh` 「Review Focus 5: 같은 지적 셋이 한 행으로 합쳐졌다」(188행) — #274 | 2 합침 | 같은 줄 · 같은 심각도의 같은 지적이 표에 한 행인지 본다 | `test_synthesize_findings.sh` 「dedup+merge — 같은 좌표·severity 는 한 행, source 를 합친다」 · `test_synthesize_promoted_findings.sh` 「7 — 리뷰어 간 동일 발견은 …」(둘을 합치는 경우) | 아니다 |
| `test_plain_field_path.sh` 「Review Focus 5: … plain 을 물려받는다」(189 · 215행) · 「#1: 요약이 공백 · 대소문자만 다르면 …」(208행) · 「남는 쪽에 plain 이 있으면 그대로다」(222행) — #274 · 「Review Focus 5: 비코드 합치기는 …」(227행) · 「먼저 온 쪽의 plain 이 공백뿐이면 / 문자열이 아니면 …」(231 · 235행) — #282 | 1 지움 | 지적을 합칠 때 어느 쪽의 쉬운 문장을 물려받는지 본다. 물려받기가 없어졌다. 공백 · 대소문자만 다른 요약을 같은 지적으로 보는 것과 비코드 합치기는 남는다 | 남는 사실: `test_synthesize_recritic.sh` 「공백 · 대소문자 변형은 같은 finding_id」 · `test_synthesize_artifact_findings.sh` 「key dedup merges duplicate anchor+cat+summary (2 unique)」 | 아니다 |
| `test_plain_field_path.sh` 「Review Focus 5: 물려받는 것은 하나 …」(190행) · 「#1: 요약이 다른 지적의 plain 을 물려받지 않는다」(199행) · 「남는 쪽의 plain 을 덮어쓰지 않는다」(223행) — #274 | 1 지움 | 물려받지 말아야 할 쉬운 문장이 표에 없는지 본다. `plain` 이 어디에도 나오지 않아 무엇이 와도 통과한다 | — | 아니다 |
| `test_plain_field_path.sh` 「#1(양의 짝): 남는 쪽은 자기 요약만 낸다」(200행) — #274 | 고침 — 단언은 그대로, 라벨만 `"요약이 다른 둘을 합치면 먼저 온 쪽의 요약이 남는다"`. 준비물(191–197행)과 198행(「#1 전제」)은 그대로 둔다 — 193행 입력의 `plain` 도 그대로다 | 같은 줄 · 같은 심각도의 요약이 다른 두 지적을 합치면 먼저 온 쪽의 요약이 표에 실리는지 본다. 199행의 짝이었는데, 이것을 보는 다른 확인이 없어 남긴다. 지키는 것은 그대로다 | 열어 봤다 — 겹침 아님: `test_synthesize_disposition.sh` 「흡수가 세어진다 (absorbed — dedup)」 는 흡수의 수만 본다 | 아니다 |
| `test_plain_field_path.sh` 「렌더: 형식이 이상한 plain 때문에 지적을 버리지 않는다」(248행) — #274 | 2 합침 | `plain` 의 꼴이 이상해도 지적 수가 줄지 않는지 본다. 238–244행의 준비물도 함께 지운다 | 같은 파일 「AC9: 세 지적 모두 셌다(버린 것 없음)」(53행) — `plain` 이 있는 것 · 없는 것 · 공백뿐인 것 셋을 센다 | 아니다 |
| `test_plain_qg_templates.sh` 「R7: 비평 보고가 plain 을 먼저 쓴다」(74행) — #129 | 1 지움 | 비평을 끝낸 보고에서 남은 지적마다 쉬운 문장(`plain`)을 먼저 쓰라고 적혀 있는지 본다. `plain` 칸이 없어져 지킬 문장이 없다. 지우면 비평 보고가 지적을 어느 칸으로 먼저 보이는지는 확인되지 않는다. | — | 아니다 |
| `plugins/spec-distill/tests/test_qg_review_readable.sh` 「pre-merge-file: 지적 목록 줄에 …」(73행의 셋째 글자, 단언은 78행) — 새-M2 | 고침 — `'요약(\`summary\`)'` | qg 담당자의 지적 목록이 지적마다 요약을 싣는지 본다. 지키는 것은 그대로다 | — | 아니다 |
| `test_security_reviewer_behavior.py` `test_v10_persona_output_schema_has_no_confidence`(27행) · `test_v10_fixture_schema_has_no_confidence`(33행) — #320 | 고침 — 15–16행(주석 · `OPTIONAL_KEYS`)을 지우고 27행 `self.assertEqual(keys, FINDING_KEYS)`, 33행 `self.assertEqual(set(e), FINDING_KEYS)` | 보안 리뷰어의 출력 칸이 정해진 여섯뿐이고 `confidence` 가 없는지 본다. 선택 칸이 없어져 더 엄격해진다. 33행은 지금도 통과하지만 그대로 두면 `plain` 을 눈감는다 | — | **보안 갈래 — 15–16 · 27 · 33행**(리뷰어 정의의 규칙과 문턱) |
| `test_synthesize_ask_line.sh` 「질문 줄: …」 꼴과 자리(43 · 44 · 45 · 48 · 55 · 56 · 57 · 65 · 79 · 121 · 133 · 135 · 142행) — #276 | 1 지움 | 질문 창에 옮기려고 스크립트가 내던 한 줄이 정해진 글과 자리로 한 번 나오는지 본다. 그 줄이 없어졌다 | — | 아니다 |
| `test_synthesize_ask_line.sh` 「질문 줄 짝: blocking / optional 줄의 수와 같다」(46 · 47행) — #276 | 2 합침 | 막는 지적 수와 제안 수의 두 줄이 맞는지 본다 | `test_synthesize_findings.sh` 「K-4 — blocking · optional 줄」 | 아니다 |
| `test_synthesize_ask_line.sh` 「degrade 가 없으면 꼬리가 없다」(49행) · 「괄호 속 요약은 싣지 않는다」(80행) · 「「지적 없음」이라고 말하지 않는다」(151행) · 「보조 입력만 죽은 degrade 에는 …」(163행) — #276 | 1 지움 | 그 줄에 없어야 할 글이 없는지 본다. 줄이 없어져 무엇이 와도 통과한다 | 151행의 남는 사실: `test_plain_synth_output.sh` 「#2: 주 입력 사망의 첫 줄에 「지적 없음」이 없다」. 163행의 남는 사실: 같은 파일 「R16: 막지 않는 경고도 첫 줄에 말한다」 | 아니다 |
| `test_synthesize_ask_line.sh` 「전제: …」 준비물 확인(50 · 90 · 110 · 119 · 127 · 150 · 156행) — #276 | 1 지움 | 위 확인들의 입력이 뜻대로 만들어졌는지 본다. 떠받치던 확인이 사라진다 | — | 아니다 |
| `test_synthesize_ask_line.sh` 「전제: 표의 첫 행이 a.py:2 다」(78행) — #276 | 2 합침 — `test_synthesize_findings.sh` 로 옮긴다. 준비물(70 – 73행의 지적 넷과 재비판 답)을 함께 옮기되 `plain:` 키와 `질문 줄:` 확인은 가져가지 않는다. 이름은 「정렬 — 심각도와 파일이 같으면 줄 번호가 앞선 것이 먼저」 | 심각도와 파일이 같으면 줄 번호가 앞선 지적이 표에서 먼저인지 본다. 뜻이 다 남는다 | 열어 봤다 — 일부만 겹친다: `test_synthesize_findings.sh` 「정렬 — CRITICAL · IMPORTANT · SUGGESTION 순」 은 심각도만, `test_synthesize_lowered.py` 의 `test_numbering_follows_input_order_not_table_order` 는 파일 차례만 본다 | 아니다 |
| `test_synthesize_ask_line.sh` 「질문 줄: 80자는 …」 · 「81자는 …」 · 「요약은 80자에서 …」 · 「200자 …」 · 「줄바꿈과 겹친 공백을 접는다」(91 · 92 · 94–98 · 99 · 104행) — #273 | 1 지움 | 그 줄의 요약을 80자에서 자르고 줄바꿈을 접는지 본다. 자르는 함수가 없어졌다. 표에는 요약이 자르지 않고 실린다 | — | 아니다 |
| `test_synthesize_ask_line.sh` 「질문 줄: 판정 degrade …」 꼬리(111 · 112 · 120 · 126행) — #276 | 1 지움 | 그 줄 끝에 경고 수가 붙는지 본다. 경고 본문(「판정 degrade」 블록)은 그대로 나온다 | 남는 사실: `test_plain_synth_output.sh` 「R16: 그 경고의 본문(degrade 공시)이 아래에 있다(양성 짝)」 | 아니다 |
| `test_synthesize_ask_line.sh` 「판정 꼬리: 마지막 줄은 qg-verdict-args: 다」(140행) — #276 | 2 합침 | 판정 펜스가 붙여 쓰는 인자 줄이 출력의 마지막 줄인지 본다 | `test_synthesize_findings.sh` 「--verdict-args — 막는 지적 하나면 마지막 줄이 리뷰 축 인자 줄」 — 같은 `--emit-verdict --verdict-args` 로 마지막 줄 전체를 등호로 본다(`--angles` 만 없다) | 아니다 |
| `test_synthesize_ask_line.sh` 「판정 꼬리: 그 앞 줄은 verdict: 다」(141행) — #276 | 2 합침 — `test_synthesize_findings.sh` 144행 다음으로 옮긴다: `check "--verdict-args — 그 앞 줄은 verdict: 다" "$(tail -n 2 "$VT/with.out" \| head -n 1)" "verdict: defect"` | 판정 줄이 인자 줄 바로 앞에 있는지 본다. 설계가 「다른 테스트에 없으면 남긴다」 고 한 확인이다 | 열어 봤다 — 일부만 겹친다: `test_angle_coverage.sh` 「angles: 블록 바로 다음 줄이 verdict: 다」 와 `test_scope_tuple.sh` 「꼬리 순서 = scope: → angles: → verdict:」 는 앞쪽 차례만 본다. 판정 줄과 인자 줄 사이에 다른 줄이 끼는 것은 아무도 보지 않아 옮긴다 | 아니다 |
| `test_synthesize_ask_line.sh` 「확정 못 함 · 지적 0: 「지적 수를 …」」(149행) · 「확정 못 함 · 지적 있음: 수 뒤에 …」(155행) · 「_ask_line: …」(167 · 169 · 171행) — #276 | 1 지움 | 지적 수를 확정하지 못했을 때 그 줄이 그렇게 말하는지, 함수가 같은 글을 내는지 본다 | — | 아니다 |
| `test_synthesize_ask_line.sh` 「확정 못 함 · 지적 0: 상태 줄과 질문 줄이 같이 …」(152행) — #276 | 2 합침 | 지적 파일을 읽지 못하면 첫 줄이 「확정하지 못했다」 고 말하는지 본다(앞 절반). 뒤 절반은 없어진 줄이다 | `test_plain_synth_output.sh` 「#2: 주 입력 사망의 첫 줄은 확정하지 못했다고 말한다」 — 같은 조건에서 첫 줄 전체를 본다 | 아니다 |
| `test_synthesize_ask_line.sh` 「확정 못 함 · 지적 있음: 상태 줄과 질문 줄이 같이 …」(157행) — #276 | 2 합침 | 재비판자가 죽으면 첫 줄이 「더 있을 수 있다」 고 말하는지 본다(앞 절반) | `test_plain_synth_output.sh` 「#2: 재비판자가 죽은 첫 줄도 확정하지 못했다고 말한다」(같은 조건) · 「#2: 표가 있는 갈래도 확정하지 못한 사실을 붙인다」(글 전체) | 아니다 |
| `test_synthesize_ask_line.sh` 「확정된 실행: 상태 줄도 질문 줄도 …」(161행, 두 번 돈다) — #276 | 2 합침 | 다 읽은 실행의 첫 줄이 「확정 못 함」 을 말하지 않는지 본다 | `test_plain_synth_output.sh` 「Goal 2: 발견 0 의 첫 줄이 상태 문장이다」 · 「Goal 2: 등급은 심각 · 중요 · 제안 순서이고 …」 — 첫 줄을 등호로 본다 | 아니다 |
| `test_synthesize_lowered.py` `test_content_cell_uses_plain_first`(89–93행) — #274 | 1 지움 | 「낮춘 지적」 표에 쉬운 문장이 먼저 나오는지 본다. 그 칸에 요약이 실린다는 것은 남는다 | 남는 사실: 같은 파일 `test_content_cell_is_the_summary` | 아니다 |
| `test_synthesize_promoted_findings.sh` 292행 주석(단언 아님) — #276 | 고침 — `# 표의 행만 본다 — 「고칠 방법」 목록도 위치를 싣지만 낸 곳 칸은 표에만 있다.` | 왜 표의 행만 골라 보는지 알리는 주석이다. 단언은 그대로다 | — | 아니다 |

**넣을 글자 그대로(과제 2)**

```text
# test_plain_field_path.sh 50행
assert_grep "$out" '\| SQL 문자열 결합 \| security-reviewer \|$' "옛 리뷰어가 plain 을 내도 그 지적이 요약으로 표에 있다"
# test_plain_field_path.sh 73행
assert_grep "$out" '\| 경계 검사 누락 \| codex-reviewer \|$' "codex 가 plain 을 내도 그 지적이 변환 · 합성을 지나 표에 있다"
# test_plain_field_path.sh 173행
printf -- '- agent: security-reviewer\n  file: a.py\n  line: 1\n  severity: IMPORTANT\n  summary: "왼쪽 | 오른쪽\\n둘째 줄"\n  proposed_fix: "p"\n' > "$T/esc/findings.yaml"
# test_plain_field_path.sh 177 · 178행
assert_eq "$(printf '%s\n' "$out" | grep -c '^| IMPORTANT |')" "1" "Review Focus 2: 요약의 | 와 개행이 표 행을 깨지 않는다"
assert_grep "$out" '\| 왼쪽 \\\| 오른쪽 둘째 줄 \| security-reviewer \|$' "Review Focus 2: | 는 이스케이프되고 개행은 공백이 된다"
# test_synthesize_findings.sh 144행 다음(test_synthesize_ask_line.sh 141행에서 옮긴 확인)
check "--verdict-args — 그 앞 줄은 verdict: 다" "$(tail -n 2 "$VT/with.out" | head -n 1)" "verdict: defect"
# test_lowered_gate_wiring.sh 186행의 기대 글
'lower 의 `evidence` 는 사용자에게 보고서 「낮춘 지적」 절로 그대로 보이고 사용자가 되올릴지 고른다 — 무엇을 왜 낮췄는지 인용과 함께 쓴다.'
# plugins/spec-distill/tests/test_qg_review_readable.sh 73행의 셋째 글자
'요약(`summary`)'
```

### 과제 3 — `quality-pipeline` 본문과 참고 문서

| 테스트(파일과 케이스) | 판정 | 지키던 것 — 사라지는 확인을 쉬운 말로 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_detector_failure_e2e.sh` 「SKILL 의 대응 — security: fail 이면 각도 파일에 absent(source-failed)…」(93–94행) — #180 | 고침 — `pin_line` 의 첫 인자를 `` '- `fail: 끝 값 없음` · `fail: 읽지 못함` — 그 리뷰어의 지금 실패 길이다. 보안은 각도 파일에 `security: absent(source-failed)`(아래 fail-closed), 외부는 끝 줄의 「실패」다. 끝 줄에서 그 사유(끝 값 없음 · 읽지 못함)도 함께 알린다.' `` 로 | 리뷰어가 받은 글을 끝까지 읽지 않았으면 실패로 다루고, 보안 리뷰어면 통과로 치지 않는다고 적힌 줄이 통째로 한 번 있는지 본다. 그대로 남는다 — 사유를 괄호로 붙이라는 꼴만 빠진다 | — | **보안 갈래 — 93–94행**(리뷰어 정의의 규칙과 문턱 · 믿지 않는 입력의 검증) |
| `test_detector_failure_e2e.sh` 「SKILL — 판정 줄 없이 0 이 아닌 대조는 그 리뷰어를 응답 없음으로 센다」(196–197행) — 새-A6 | 고침 — `pin_line` 의 첫 인자에서 `(끝 줄에 괄호 없음)` 을 `(끝 줄에서 위 두 사유를 대지 않는다)` 로. 나머지 글자는 그대로 | 확인 스크립트가 판정을 내지 못하고 죽었을 때 그 리뷰어를 「응답 없음」 으로 세고 다시 돌리지 않는다고 적힌 줄이 통째로 한 번 있는지 본다. 그대로 남는다 | — | **보안 갈래 — 196–197행**(리뷰어 정의의 규칙과 문턱 · 믿지 않는 입력의 검증) |
| `test_differential_procedure.sh` `case_AC28_investigation_runs_are_marked_and_never_feed_the_verdict` 「조사용 실행 표시 줄」(168행) — #259 | 4 줄임 — 새 낱말 `'돌리기 전에 조사용 실행이고 판정에 쓰지 않는다는 것과 돌릴 명령을 알리고'`. 라벨은 「돌리기 전에 조사용 실행임과 명령을 알린다」 로 | 원인을 찾으려고 따로 돌리는 테스트는 판정에 쓰지 않는다고 미리 알리라고 적혀 있는지 본다. 정해진 알림 글자만 빠지고 때(돌리기 전) · 조사용 · 판정에 안 씀 · 명령을 알리는 것은 남는다 | — | 아니다. 같은 케이스의 169 · 173-174 · 175-177 · 178-181행이 보안 갈래다(끄는 스위치) |
| `test_differential_procedure.sh` `case_AC28_investigation_runs_are_marked_and_never_feed_the_verdict` 「D2: 돌리기 전에 표시 줄 · 결과는 판정 입력 어디에도 넣지 않는다(문장 전체)」(171-172행) — #259 | 4 줄임 — 새 낱말 `'결과를 판정 입력 어디에도(배정 · 커버리지로 세지 않을 목록 · 행 파일 · D5 · 합성기) 넣지 않고, D3/D4 의 트리(기준선 · head 트리)에서는 돌리지 않는다.'`. 라벨에서 「돌리기 전에 표시 줄 · 」 과 「(문장 전체)」 를 뺀다 | 조사용 실행의 결과를 판정에 섞지 않고, 비교에 쓰는 두 트리에서 돌리지 말라고 적혀 있는지 본다. 이 뜻은 목록까지 모두 남는다. 떨어지는 앞부분(돌리기 전에 알린다)은 168행의 새 낱말이 본다 | — | 아니다 |
| `test_differential_procedure.sh` `case_AC28_investigation_runs_are_marked_and_never_feed_the_verdict` 「D2: 조사용 실행 문단이 줄 전체 그대로다(끝에 덧붙인 단서 · 부정이 없다)」(176-177행) — #259 | 고침 — `grep -cxF` 의 글자 가운데 `` 돌리기 전에 `> [quality-gates] 조사용 실행 — 판정에 안 씀: <명령>` 한 줄을 내고, `` 를 `돌리기 전에 조사용 실행이고 판정에 쓰지 않는다는 것과 돌릴 명령을 알리고, ` 로 바꾼다. 나머지 글자와 기대 횟수 `"1"` 은 그대로 | 조사용 실행 문단에 「다만 …」 같은 예외가 덧붙지 않았는지 본다. 끄는 스위치가 켜졌으면 조사용 실행도 하지 않는다는 문장이 이 줄에 있다. 지키는 것은 그대로다 | — | **보안 갈래 — 175-177행**(끄는 스위치) |
| `test_differential_procedure.sh` `case_disclosure_suffix` 「D2 가 공시 줄 꼬리 글자를 그대로 싣는다」(190-191행) — #262 | 4 줄임 — 190행 `grep -F` 의 새 낱말 `'테스트 폴더의 테스트 아닌 파일이 그 행 수만큼 바뀌어 그 폴더의 테스트를 함께 돌린다는 것도 알린다'`. 191행 라벨 둘은 「지원 파일 때문에 테스트를 더 돌린다고 알린다」 는 뜻으로. 192행은 단언을 그대로 두고 라벨의 「꼬리의 `<n>` 은」 만 「알리는 파일 수는」 으로(190행을 고치면 다시 통과한다) | 테스트 폴더의 테스트 아닌 파일이 바뀌어 그 폴더의 테스트까지 돌릴 때, 그 사실과 파일 수를 알리라고 적혀 있는지 본다. 붙일 자리와 정해진 글자만 빠지고 사실은 모두 남는다 | — | 아니다 |
| `test_differential_procedure.sh` `case_disclosure_suffix` 「0 이면 꼬리를 붙이지 않는다(같은 줄)」(193행) — #262 | 고침 — `'0 이면 알리지 않는다'`. 라벨도 「0 이면 알리지 않는다(같은 줄)」 로 | 그런 파일이 없으면 알리지 말라고 적혀 있는지 본다. 지키는 것은 그대로다 | — | 아니다 |
| `test_differential_procedure.sh` `case_disclosure_suffix` 「영향 테스트 <N> 은 support 행을 뺀 수다」(194행) — #260 | 고침 — `` '고른 수는 배정 파일의 행 가운데 `support` 행을 뺀 수다' ``. 라벨의 「영향 테스트 <N> 은」 은 「고른 수는」 으로 | 고른 테스트 수를 셀 때 테스트가 아닌 지원 파일을 빼라고 적혀 있는지 본다. 지키는 것은 그대로다 | — | 아니다 |
| `test_differential_procedure.sh` `case_disclosure_suffix` 「분모(--total)는 그대로다」(195행) — #260 | 고침 — `` '전체 수는 `--total` 의 출력이다' ``. 라벨의 「분모(--total)는 그대로다」 는 「전체 수는 --total 의 출력이다」 로 | 전체 테스트 수를 스크립트가 낸 값으로 쓰라고 적혀 있는지 본다. 지키는 것은 그대로다 | — | 아니다 |
| `test_e2e_docs.sh` `case_AC28_e2e_scenarios_are_multi_select` 「§5: 뒤집기는 한 줄 사유를 받는다(양성 짝)」(279행) — 새-D1 | 고침 — `` '뒤집기(`fail 로 뒤집기` · `pass 로 뒤집기` · 산출물 확인)는 사람에게 사유를 받는다.' ``. 라벨의 「한 줄 사유」 는 「사유」 로 | 사람이 판정안을 뒤집을 때 까닭을 받으라고 적혀 있는지 본다. 뒤집기 셋의 이름까지 그대로 남고 「한 줄」 만 빠진다 | — | 아니다 |
| `test_e2e_docs.sh` `case_invalid_single_option_no_question` 「무효 걷기 알림 줄이 글자 그대로 한 번 있다(w · s)」(371행) · 「e2e.md 전체에 알림 줄이 한 번뿐이다(5 절)」(376행) · 「SKILL 전체에 알림 줄이 한 번뿐이다(## e2e)」(377행) — #73(`e2e.md`) · #227(`SKILL.md`) | 고침 — 367행의 변수 하나를 둘로 가른다: `notice_w='걷는 사이 소스 파일이 바뀌었다는 것과 그 경로(많으면 처음 몇 개와 수), 이 걷기는 무효로 남긴다는 것'` · `notice_s='걷는 사이 소스 파일이 바뀌어 이 걷기를 무효로 남긴다는 것과 바뀐 경로(많으면 처음 몇 개와 수)를 알리고'`. 370행의 `if` 에서 `t` 와 함께 고르고, 376행은 `notice_w`, 377행은 `notice_s` 를 센다. 기대 횟수 `"1"` 은 그대로. 라벨의 「알림 줄이 글자 그대로」 · 「알림 줄이」 는 「알릴 내용이」 로 | 앱을 걷는 사이 소스 파일이 바뀌면 그 사실 · 바뀐 파일 · 이번 걷기를 무효로 남긴다는 것을 알리라고 두 문서에 한 번씩 적혀 있는지 본다. 지키는 것은 그대로다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「Step 4: 되돌렸다고 공시한다」(45–46행) — #194 | 고침 — 새 글자 `'되올리기를 적용하지 못했다는 것과 합성기의 종료 코드(rc 2) · 사유(stderr 첫 줄), 낮춘 대로 둔 앞 판정으로 간다는 것을 알린'` | 되올리기가 실패하면 실패했다는 것 · 종료 코드 · 사유 · 앞 판정으로 간다는 것을 사용자에게 알리라고 적혀 있는지 본다. 넷이 모두 알릴 항목이고 다른 단언이 지키지 않아 줄이지 않고 다 넣었다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: header」(57행) — #207 | 1 지움 | 질문 창의 머리글이 「낮춘 지적」 인지 본다. 머리글 글자는 모양이라 걷는다. 지우면 머리글이 무엇인지는 확인되지 않는다. 질문이 있다는 것은 96행의 새 글자가 본다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 묶음마다 여러 개를 고를 수 있다」(59행) — #205 · #206 | 4 줄임 — 새 낱말 `'묶음마다 지적을 여러 개 고를 수 있다'` | 한 묶음에서 지적을 여러 개 고를 수 있다고 적혀 있는지 본다. 뜻이 다 남는다. 이 문장은 고치기 전에도 있던 문장이다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: n 에 따라 선택 방식이 갈리던 옛 꼴이 없다」(60행) — #205 | 2 합침 | 지적 수에 따라 하나만 고르거나 여러 개 고르던 옛 질문 틀이 돌아오지 않았는지 본다. 질문 틀 자체가 없어져 이 글자는 나올 자리가 없다. 「묶음마다 여러 개」 는 59행의 새 낱말이 지킨다 | 예 — `test_lowered_gate_wiring.sh` 「게이트: 묶음마다 여러 개를 고를 수 있다」(위 행의 새 낱말) | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 「전부 되올린다」 선택지가 없다」(61행) — #210 | 2 합침 | 묶음 질문의 선택지에 「전부 되올린다」 가 끼지 않았는지 본다. 선택지를 적던 틀(`{label: …`)이 없어져 지금 글자로는 무엇이 와도 통과한다. 고를 수 있는 것이 「그 묶음의 지적들과 그대로 둔다」 라는 것은 64행의 새 낱말이, 「전부」 는 기타 칸이라는 것은 66행이 지킨다 | 예 — `test_lowered_gate_wiring.sh` 「게이트: 그대로 둔다」(아래 행의 새 낱말) · 「게이트: 넷 이상이면 본문에 「전부」 안내」 | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 그대로 둔다」(64행) — #210 | 4 줄임 — 새 낱말 `'지적들과 「그대로 둔다」 를 고를 수 있다'` | 묶음마다 지적들과 「그대로 둔다」 를 고를 수 있다고 적혀 있는지 본다. 「그대로 둔다」 만 물면 아래 답 읽는 규칙에도 있어 선택지가 빠져도 통과하므로 앞뒤를 함께 넣었다. 라벨은 그대로 둔다 — `docs/removed-tests.md` 가 이 라벨을 「지금 지키는 것」 으로 가리킨다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 지적마다 선택지 라벨이 번호 (L<k>) 로 끝난다 — 창 안 한 자리」(65행) — #208 | 고침 — 횟수 1 은 그대로, 앵커만 ``'지적마다 번호(`L<k>`) · 위치(파일 이름과 줄)'``. 라벨은 「게이트: 지적마다 번호(L<k>)와 위치를 알린다 — 창 안 한 자리」 | 사용자가 고를 지적마다 번호와 위치가 붙는지 본다. 번호는 되올리기 스크립트가 받는 값이라 빠지면 고른 것을 넘길 수 없다. 번호가 「끝에」 온다는 자리 규칙만 사라진다. 고를 때 어느 번호인지 구분되게 하라는 말은 새 확인 「게이트: 고를 지적마다 어느 번호(L<k>)인지 구분되게 한다」 가 본다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 질문 본문이 전문 자리를 싣는다」(67행) — #206 | 4 줄임 — 새 낱말 ``'전문의 경로(`$RV/synth.out`'`` | 지적 전문이 어느 파일에 있는지 알리라고 적혀 있는지 본다. 뜻이 다 남는다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 질문 본문이 이 묶음의 번호를 싣는다」(68행) — #206 | 4 줄임 — 새 낱말 `'낮춘 지적의 전체 수(n)와 이 묶음의 번호들'` | 낮춘 지적이 모두 몇 개인지와 이 묶음이 어느 번호들인지 알리라고 적혀 있는지 본다. 뜻이 다 남고 번호의 예(L1 · L2 · L3)만 떨어진다. 69행(질문 창 밖의 절을 가리키지 않는다)의 「위 양성 짝」 도 이 새 낱말이 된다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 되올리지 않았다고 알리는 줄이 남는다」(83행) — #215 | 고침 — 새 글자 `'표에 없는 번호와, 그 번호를 되올리지 않고 낮춘 대로 둔다는 것을 알린다'`. 라벨의 「알리는 줄이 남는다」 는 「알린다」 로 | 잘못 적은 번호가 무엇이고 그 번호는 되올리지 않았다는 것을 사용자에게 알리라고 적혀 있는지 본다. 뜻이 다 남는다 | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: 표면화 뒤 · 「그다음」 · 고칠 목록 앞에 있다」(86행, 차례는 90–94행) — #203 | 고침 — 86행의 앵커를 `'**차등 요약.**'` 로. 나머지 셋은 그대로 | 판정과 차등 결과를 보인 뒤, 고칠 목록을 만들기 전에 되올릴지를 묻는 차례인지 본다. 차례 확인이 그대로 남는다(사본에서 절 안 16 · 20 · 58 · 60째 줄) | — | 아니다 |
| `test_lowered_gate_wiring.sh` 「게이트: SKILL 전체에서 한 자리뿐이다」(96행) — #207 | 고침 — 횟수 1 은 그대로, 앵커만 `'낮춘 지적 가운데 되올릴 것을 고르게 한다'` | 되올릴지 묻는 자리가 하나뿐인지 본다. 두 번 묻게 되거나 질문이 사라지면 깨진다. 뜻이 다 남는다 | — | 아니다 |
| `tools/plain-language/test_measure_output.py` `test_live_qg_question_templates_count_as_status`(169–191행 가운데 이 담당 몫은 177–180행과 그것만 쓰는 나머지) — #206 | 1 지움 — 함수 전체를 과제 3 에서 지운다. 181–182행의 `<ask-line>` 은 M 담당 몫이다(과제 2) | 지금 qg 질문 틀의 첫 줄을 측정 도구가 상태 줄로 세는지 본다. 본문에 질문 틀이 하나도 없어 읽을 것이 없고, 180행(틀이 하나 이상)만 붉어진다. 180행만 빼면 빈 목록으로 늘 통과하는 껍데기가 남는다. 지우면 앞으로 질문 틀이 본문에 다시 생겨도 측정 도구가 그것을 세는지는 확인되지 않는다. 지난 틀을 세는 것은 같은 파일의 `test_qg_question_templates_count_as_status_in_both_forms` 가 계속 본다 | — | 아니다 |
| `test_one_pipeline_surface.sh` 「게이트 · 런타임 범위 질문이 없다」(110–112행) — #207 | 고침 — `header:` 값을 뽑던 110 · 111행을 지우고 112행의 대상을 두 파일의 본문으로: `assert_not_grep "$(cat "$SKILL" "$REF")" 'Gate scope\|Runtime scope\|Runtime resolve' "게이트 · 런타임 범위 질문이 없다"`(표라서 `\|` 로 적었다 — 파일에는 `\|` 의 역슬래시 없이). 109행 주석의 「header 전수에서 도출한다」 도 고친다 | 없앤 범위 질문이 돌아오지 않았는지 본다. 지금은 통과하지만 `header:` 줄이 하나도 없어 빈 글을 보게 된다. 본문을 보면 이빨이 남는다. 사본의 두 파일에 이 낱말은 0번이다 | — | 아니다 |
| `test_one_pipeline_surface.sh` 「결정 도구는 낮춘 지적 게이트 하나가 남아 있다(양의 짝)」(113행) — #207 | 고침 — 횟수 1 은 그대로, 앵커만 `'낮춘 지적 가운데 되올릴 것을 고르게 한다'` | 위 부재 확인의 짝으로, 남은 질문이 하나 있는지 본다. 뜻이 다 남는다 | — | 아니다 |
| `test_one_pipeline_surface.sh` 「끝 한 줄(고칠 목록은 result.md 에 · 고친 뒤 다시 부른다)이 본문에 한 번 있다」(127–128행) — #234 | 고침 — 횟수 1 은 그대로, 정규식만 ``'고칠 목록이 `result\.md` 의 `## 고칠 목록` 에 있다는 것과, 고친 뒤 qg 를 다시 부른다'``. 라벨과 118행 주석의 「끝 한 줄」 은 「끝의 안내」 로 | 고칠 목록이 어디 있는지와 고친 뒤 다시 부르라는 안내가 한 번 있는지 본다. 뜻이 다 남고 `> [quality-gates]` 머리만 떨어진다 | — | 아니다 |
| `test_pipeline_verdict_wiring.sh` 「있으면 끝 한 줄을 내고 묻지 않는다」(344행) — #234 | 고침 — 새 글자 `'고친 뒤 qg 를 다시 부른다는 것을 알린다 — 묻지 않는다.'`. 라벨과 340행 주석 · 343행 라벨의 「끝 한 줄」 은 「끝의 안내」 로 | 막는 지적이 있으면 안내만 하고 질문하지 않는지 본다. 「묻지 않는다」 가 남는다. 조건은 343행이 지킨다 | — | 아니다 |
| `test_pipeline_verdict_wiring.sh` 「두 절이 모두 비면 Final verdict 의 끝 한 줄을 내지 않는다」(345행) — #234 | 고침 — 정규식의 끝만: ``'두 절이 모두 `\(없음\)` 이면[^.:]*알리지 않는다'`` | 고칠 것이 없을 때 고치라는 안내를 하지 않는지 본다. 뜻이 다 남는다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC6: 이 SKILL 의 question 줄은 하나다」(25행) — #206 | 2 합침 | 이 skill 이 묻는 질문 틀이 낮춘 지적 하나뿐인지 본다. `question:` 줄이 0개가 되어 셀 것이 없다. 낮춘 지적 질문이 하나라는 것과 반복 질문이 없다는 것은 상대 둘이 본다. **사라지는 것:** 전혀 새로운 질문이 본문에 더해져도 이제 수로는 잡히지 않는다. 20행 `qlines` 와 23–24행 주석도 함께 지운다(다른 쓰는 곳 없음) | 예 — `test_lowered_gate_wiring.sh` 「게이트: SKILL 전체에서 한 자리뿐이다」(위 새 앵커) · `test_one_pipeline_surface.sh` case_one_pass_flow 「본문에 '…' 이 없다」 | 아니다 |
| `test_plain_qg_templates.sh` 「AC6: 영어 선택지 라벨이 없다」 · 「AC6: 영어 머리글이 없다」(28 · 29행) — #207 · #210 | 1 지움 | 질문의 선택지와 머리글이 옛 영어 글자로 돌아가지 않았는지 본다. `label:` · `header:` 를 적던 틀이 없어져 무엇이 와도 통과한다. 지우면 이 skill 의 질문이 영어 라벨로 돌아가는지는 확인되지 않는다. 쓰는 언어는 사용자 설정을 따른다(설계). 27행 주석도 지운다. e2e 의 옛 영어 라벨은 64 · 66행이 계속 본다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「T1: 판정 머리글이 한 번 지난 실행의 판정을 부른다(반복 번호 없음)」(30행) — #198 | 4 줄임 — 새 낱말 ``'판정 값을 알리고, `not-certified` 면 그 사유도 알린다'``. 라벨은 「T1: 판정 값과 not-certified 의 사유를 알린다」 | 판정 값을 알리고, 확인하지 못했으면 그 사유도 알리라고 적혀 있는지 본다. 제목 꼴(`## qg 판정 — …`)만 떨어진다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「T1: 판정 머리글에 옛 영어 낱말(iter)이 없다」 · 「T1: 판정 머리글에 반복 번호가 없다(위 양성 짝)」(31 · 32행) — #198 | 1 지움 | 판정 제목에 옛 영어 낱말이나 반복 번호가 들지 않았는지 본다. 제목을 걷어 볼 대상이 없고 양성 짝(30행의 제목 글자)도 사라진다. 지우면 제목 꼴이 반복 번호와 함께 돌아오는지는 확인되지 않는다. 고치기 반복이 없다는 것은 `test_one_pipeline_surface.sh` case_one_pass_flow 가 계속 본다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「§4: 완료 보고 첫 줄은 한국어 한 문장」(40행) — #235 | 1 지움 | 끝 보고를 한국어 한 문장으로 열라고 적혀 있는지 본다. 모양과 언어를 정하던 문장이라 걷는다. 지우면 첫 줄의 모양은 확인되지 않는다. 5행 머리 주석의 「첫 줄 상태」 도 고친다(비평 쪽 낱말은 그 담당과 맞춘다) | — | 아니다 |
| `test_plain_qg_templates.sh` 「규칙 블록: 개수를 다시 풀어 쓰지 않는다」(41행) — #236 | 1 지움 | 지적 수를 끝 보고에서 되풀이하지 말라고 적혀 있는지 본다. 모양뿐인 규칙이라 걷는다. 지우면 되풀이해도 잡히지 않는다. 수 자체는 판정 줄에 남는다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC2: 완료 보고 끝 할 일 — 기본 하나 · 여럿이면 밝힘」(42행) — #237 | 4 줄임 — `The completion report tells the user` 로 여는 문장만 잘라 짧은 낱말 여섯으로 나눈다: `looked once and ended` · `the verdict value as-is` · `the user's next action` · `if there are several` · `can run together` · `say so and name them` | 끝 보고가 사용자가 다음에 할 일을 알리고, 여럿이면 그렇다고 밝히는지 본다. 「기본은 하나」 만 떨어진다(걷은 문장이다). 43행(「딱 하나」 라는 옛 영어가 없다)의 양성 짝으로 남는다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC6: session 범위 줄」(52행) — #169 | 고침 — `'리뷰 범위가 이번 세션'` | 범위를 고르지 않고 불렀을 때 「이번 세션에서 바뀐 파일만 본다」 고 알리라고 적혀 있는지 본다. 그대로 남는다. 54행(옛 영어 범위 줄이 없다)의 짝도 이어진다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC6: topic 범위 줄」(53행) — #170 | 고침 — `'리뷰 범위가 토픽'` | 여러 브랜치를 묶어 볼 때 범위가 토픽이라고 알리라고 적혀 있는지 본다. 그대로 남는다. 54행의 짝도 이어진다 | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC10: e2e 판정 질문의 본문이 판정안 · 못 채운 기대 상태 · 증거표 자리를 싣는다」(68행) — #71 | 4 줄임 — 새 낱말 `` '증거표와 판정안을 보인 뒤 `AskUserQuestion` 하나를 띄운다. 질문에는 판정안, 충족하지 못한 기대 상태 전부(없으면 없다는 것), 증거표의 경로(세션 폴더의 `e2e-evidence.tsv`)를 싣는다' `` | 걸은 뒤 판정을 묻는 질문에 판정안 · 못 채운 기대 상태 · 증거표 자리가 실리는지 본다. 세 가지와 질문을 띄우는 차례는 남는다. 떨어지는 것은 줄 모양과 까닭(「질문 창만 보고 고를 수 있게」)이다 | — | 아니다 |
| `plugins/spec-distill/tests/test_qg_review_reference.sh` 「qg 결합: 낮춘 지적 질문의 그대로 두기 라벨을 읽었다」 · 「qg 결합: 미리 받은 답 — 낮춘 지적 질문의 라벨이 qg SKILL.md 와 같다」(286–288행) — #207 · #210 | 고침 — 286행만: `LOWLBL="$(awk 'index($0, "그 묶음의 지적들과 「"){sub(/^.*그 묶음의 지적들과 「/, ""); sub(/」 를 고를 수 있다.*$/, ""); print; exit}' "$SKQ")"`. 287 · 288행은 그대로 | 지휘 쪽 문서는 qg 담당자에게 「낮춘 지적 질문에는 모든 묶음에 「그대로 둔다」」 라고 미리 답을 준다. 이 확인은 그 답의 이름을 qg 본문에서 읽어 와 지휘 쪽 글과 같은지 본다. 한쪽만 이름을 바꾸면 담당자가 없는 선택지를 고르게 되거나 멈춘다. **지킬 길이 있다:** 고친 본문에도 「묶음마다 그 묶음의 지적들과 「그대로 둔다」 를 고를 수 있다」 가 남아 이름을 읽을 자리가 있다. 새 추출이 사본에서 `그대로 둔다` 를 낸다(로캘 `C` 와 `en_US.UTF-8` 둘 다). qg 가 이름을 바꾸면 288행이, 문장을 지우면 287행이 붉어진다. 달라지는 것: 예전에는 화면 글자였고 이제는 갈래의 이름이다 | — | 아니다 |
| `test_range_wiring.sh` 「P2b: 풀리면 범위 한 줄을 낸다」(139행) — #146 | 4 줄임 — 새 낱말 `` '리뷰 범위를 알린다 — 시작 커밋(`start:`)과 끝 커밋(`end:`)' ``. 라벨은 「P2b: 풀리면 범위(시작 · 끝 커밋)를 알린다」 로 | 커밋 범위를 받아 돌 때 어느 커밋부터 어느 커밋까지 보는지 알리라고 적혀 있는지 본다. 그 뜻은 남고, 커밋 번호를 12자로 잘라 `..` 로 이으라는 꼴만 빠진다 | — | 아니다 |
| `test_range_wiring.sh` 「P2b: 범위 줄이 리뷰어가 읽는 트리(늘 끝 커밋의 임시 트리)를 밝힌다」(144행) — #146 | 고침 — `'리뷰어가 끝 커밋의 임시 트리를 읽는다는 것'` | 리뷰어가 지금 작업 폴더가 아니라 끝 커밋의 임시 사본을 읽는다고 알리라고 적혀 있는지 본다. 그대로 남는다 | — | 아니다(바로 뒤 145–150행이 보안 확인이고 그 줄들은 고치지 않는다) |
| `test_review_scope_composition.sh` 「끝 줄이 다시 부른 리뷰어 수를 알린다」(34행) — #173 | 고침 — `'다시 부른 리뷰어 수'` | 리뷰어를 몇 번 다시 불렀는지 알리라고 적혀 있는지 본다. 그대로 남는다 | — | 아니다 |
| `test_review_scope_composition.sh` 「끝 줄은 시작 줄 뒤에 있다(양성 짝 — 두 줄이 모두 있다)」(36행의 앵커 · 39행) — #173 | 고침 — 36행의 `grep -n` 글자를 `'다시 부른 리뷰어 수'` 로. 39행의 견줌은 그대로 | 다시 부른 수를 알리는 글이 시작할 때의 알림보다 뒤에 적혀 있는지 본다. 그대로 남는다 | — | 아니다 |
| `test_review_scope_composition.sh` 「Step 1c: 건너뛴 qg 상태 경로를 공시한다(조용히 넘기지 않는다)」(81–82행) — #167 | 4 줄임 — `assert_grep` 을 `assert_contains` 로 바꾸고 새 낱말 `` 'qg 상태 파일이라 리뷰에서 건너뛴 추적 안 되는 경로의 수(`self_state:` 값)와 그 경로들' `` | 도구 자신의 상태 파일이라 리뷰에서 뺀 파일이 있으면 까닭 · 개수 · 경로를 알리라고 적혀 있는지 본다. 셋 다 남고 알림 줄의 틀만 빠진다 | — | 아니다 |
| `test_review_scope_composition.sh` 「Step 1c: 옮길 때 머리만 바꾸고 글은 그대로 둔다」(86–87행) — #162 | 4 줄임 — 새 낱말 `'하나도 빼지 않고 사용자에게 옮긴다 — 글은 그대로 둔다'`. 라벨은 「Step 1c: 옮길 때 글은 그대로 둔다」 로 | 「리뷰하지 못한 것이 있다」 는 스크립트의 알림을 사용자에게 옮길 때 글을 고치지 말라고 적혀 있는지 본다. 그 뜻은 남고, 줄 머리를 바꿔 달라는 말만 빠진다. 어느 줄이 대상인지(`review-diff: ` 로 시작하는 줄)는 같은 파일의 「Step 1c: review-diff: 줄을 모두 옮긴다」 가 지킨다 | — | 아니다 |
| `test_review_scope_composition.sh` 「1c: 문서 경로 공시 줄(리터럴 그대로)」(116–117행) — #164 | 4 줄임 — 116행의 두 `grep -F` 를 `` '- 문서 경로 공시 — 문서 경로(`.doc-paths` 의 `doc_paths:` 값)' `` 와 `` '리뷰에서 뺀 경로 수(stdout 의 `excluded:` 값)' `` 로. 횟수 1 은 그대로. 라벨은 「1c: 문서 경로 공시 줄이 하나」 로 | 어떤 문서 경로를 리뷰에서 뺐고 몇 개인지 알리라는 줄이 하나 있는지 본다. 그 뜻은 남고 알림 줄의 틀만 빠진다. 출처를 알리라는 말은 바로 아래 행(118행)이 지킨다 | — | 아니다 |
| `test_review_scope_composition.sh` 「1c: 그 공시 줄의 출처 매핑 셋」(118–119행) — #164 | 고침 — `` '`default` 면 기본, `env` 면 환경 변수, `default-settings-changed` 면 기본인데 이 변경이 설정을 바꿨다는 것' `` | 뺀 경로 목록이 어디서 왔는지(기본값 · 환경 변수 · 이 변경이 설정을 건드림) 세 갈래를 갈라 알리라고 적혀 있는지 본다. 셋 다 그대로 남는다 | — | 아니다 |
| `test_skill_orchestration.sh` 「V2b uniqueness」(27–31행) — #206 | 고침 — 27행을 `lowered_q=$(grep -cF '낮춘 지적 가운데 되올릴 것을 고르게 한다' "$S" \|\| true)` 로. 기대 1 은 그대로. 26행 주석(`question:` 줄만 센다)은 지운다 | 되올릴지 묻는 질문이 정확히 하나인지 본다. 뜻이 다 남는다. 위 96행과 같은 글자를 보지만, 이 파일에 남는 하나뿐인 확인이라 지우지 않았다 | — | 아니다 |
| `test_skill_orchestration.sh` 「V2b: iteration-gate question」(32–36행) — #206 | 2 합침 | 고치고 다시 돌지 묻던 옛 질문이 돌아오지 않았는지 본다. `question:` 줄이 하나도 없어져 지금 글자로는 무엇이 와도 통과한다. 옛 반복의 낱말과 선택지가 본문 어디에도 없다는 것은 상대가 본다. 37행의 통과 문구에서 뒤쪽 절반도 뺀다 | 예 — `test_one_pipeline_surface.sh` case_one_pass_flow 「본문에 '…' 이 없다」(132–136행의 낱말 13개) · 「본문에 'CAP' 이 없다」 | 아니다 |
| `test_skill_orchestration.sh` 「iteration-gate options are gone」(38행) — #207 | 2 합침 | 옛 반복 질문의 선택지 셋(고치고 다시 돌기 · 지금 판정으로 끝내기 · 한 번 더 돌기)이 없는지 본다. `label:` 꼴이 없어져 지금 글자로는 무엇이 와도 통과한다. 상대가 같은 세 낱말을 꼴 없이 본문 전체에서 본다 | 예 — `test_one_pipeline_surface.sh` case_one_pass_flow 「본문에 '고치고 다시 돌기' 이 없다」 · 「본문에 '한 번 더 돌기' 이 없다」 · 「본문에 '지금 판정으로 끝내기' 이 없다」 | 아니다 |
| `harness/test_skill_orchestration_behavior.sh` 「lowered gate AskUserQuestion near Step 4.5 head」(153–154행) — #205 | 고침 — 153행의 정규식을 `'낮춘 지적 가운데 되올릴 것을 고르게 한다'` 로. 상한 60 은 그대로 | 되올릴지 묻는 자리가 판정을 보이는 절의 머리에서 60줄 안인지 본다. 사본에서 23줄 떨어져 있어 상한을 고칠 일이 없다 | — | 아니다 |
| `harness/test_skill_orchestration_behavior.sh` 「lowered-findings decision question present」 · 「Surface findings precedes lowered-findings decision」(309 · 311 · 312행) — #206 | 고침 — 309행의 정규식을 `'낮춘 지적 가운데 되올릴 것을 고르게 한다'` 로 | 지적을 보인 뒤에 되올릴지를 묻는지(보지도 못한 것을 고르게 하지 않는지) 본다. 있음과 차례가 그대로 남는다 | — | 아니다 |
| `test_skill_run_contract.sh` 「M2: 끝 줄 템플릿에 「실패」 칸이 있다」(213행) — #173 | 고침 — `grep -cF` 글자를 `'리뷰어가 실패했으면 실패한 리뷰어'` 로, 횟수 1 은 그대로. 라벨은 「M2: 끝 줄이 실패한 리뷰어를 알린다」, 211행 주석의 「iteration 줄 템플릿에」 는 「끝 줄에」 로 | 외부 리뷰어가 실패해도 실행은 이어지므로, 어느 리뷰어가 실패했는지 알리라고 적혀 있는지 본다. 그대로 남는다 | — | 아니다 |
| `test_skill_run_contract.sh` 「M2: 끝 줄은 디스패치가 돌아온 뒤에 찍는다 — 실패를 알 수 있는 때」(214–215행) — #173 | 고침 — `'이 단계의 dispatch 가 모두 돌아온 뒤, 늘 한 번 알린다'` | 그 알림을 리뷰어가 모두 끝난 뒤에 늘 한 번 하라고 적혀 있는지 본다. 그대로 남는다. 「실패했을 때만」 이라는 조건은 바로 위 행의 새 글자(「실패했으면」)가 지킨다 | — | 아니다 |
| `test_slot_files.sh` 「본문 끝 줄 사유 꼴 — 실패: <리뷰어>(끝 값 없음)」(534행) — #174 · #180 | 고침 — `'실패했으면(아래 「응답 사본 · 대조」) 그 사유(끝 값 없음 · '`. 라벨은 「본문 끝 줄 사유 — 끝 값 없음」 으로 | 리뷰어가 받은 글을 끝까지 읽었다는 표시가 없어 실패했을 때 그 까닭을 알리라고 적혀 있는지 본다. 그대로 남는다 | — | **보안 갈래 — 534–535행**(믿지 않는 입력의 검증 — 애매해서 보안 쪽으로 두었다) |
| `test_slot_files.sh` 「본문 끝 줄 사유 꼴 — 실패: <리뷰어>(읽지 못함)」(535행) — #174 · #180 | 고침 — `' · 읽지 못함)도 함께 알린다. 응답이 없어 실패한 리뷰어에는 이 두 사유를 대지 않는다'`. 라벨은 「본문 끝 줄 사유 — 읽지 못함」 으로 | 리뷰어가 받은 글을 읽지 못해 실패했을 때 그 까닭을 알리라고 적혀 있는지 본다. 그대로 남는다 | — | **보안 갈래 — 534–535행**(위 행과 같다) |
| `test_topic_scope_wiring.sh` 「조건(status ok · in_base > 0)과 목적지(공지 한 줄: …)가 같은 줄의 긍정형이다」(276–277행) — #158 | 고침 — 정규식을 `` '^[[:space:]]*`status: ok` 이고 파일의 `in_base:` 가 0 보다 크면 토픽\(`topic_key:` 값\)의 선언 커밋 가운데 이미 base 에 있는 것\(`in_base:` 값만큼\)이 토픽 구성원에서 빠졌다는 것과' `` 로. 라벨의 「목적지(공지 한 줄: …)」 는 「알릴 것」 으로 | 이미 기본 브랜치에 들어간 커밋이 있을 때, 어느 토픽에서 몇 개가 빠졌는지 알리라고 조건과 함께 적혀 있는지 본다. 그대로 남는다. 아래 282행이 놓는 앞 절반도 이 정규식이 맡는다 | — | 아니다 |
| `test_topic_scope_wiring.sh` 「그 문장이 닫는 백틱 직후에 끝난다(줄 끝 앵커…)」(281행) — #158 | 고침 — 정규식을 `'이번 diff 에 다시 보인다는 것을 알린다\.$'` 로. 라벨은 「그 문장이 「알린다.」 로 끝난다(줄 끝 앵커 — 뒤에 덧붙임을 잡는다)」, 279–280행 주석의 「닫는 백틱」 도 「문장 끝」 으로 | 그 알림 문장 뒤에 예외를 덧붙여 뜻을 바꾸지 않았는지 본다. 그대로 남는다 | — | 아니다 |
| `test_topic_scope_wiring.sh` 「공지 문장 전체가 글자 그대로다(…)」(282행) — #158 | 4 줄임 — `grep -c -F` 글자를 `'그 머지 전에 갈라져 base 를 아직 안 들인 형제 구성원이 그 조각을 품은 구성원과 함께 있으면 그 변경이 이번 diff 에 다시 보인다'` 로, 횟수 1 은 그대로. 라벨은 「다시 보이는 조건이 글자 그대로다(한정 삭제 · 「형제」 치환을 잡는다)」 로 | 빠졌다고 한 변경이 어떤 때 다시 보이는지, 그 조건이 정확히 적혀 있는지 본다. 조건은 통째로 남는다. 떨어지는 앞 절반(어느 토픽 · 몇 개 · 이미 base 에 있다 · 구성원에서 빠졌다)은 위 276행의 새 정규식이 지킨다 | — | 아니다 |
| `shared/tests/test_window_phrases.sh` 「양의 짝: plugins/quality-gates/skills/quality-pipeline/SKILL.md 에 「전문: <$RV/synth.out」」(61행) — #206 | 고침 — ``has plugins/quality-gates/skills/quality-pipeline/SKILL.md '전문의 경로(`$RV/synth.out`'`` | 옛 문구(「질문 위 글에 있다」 류)가 있던 자리에 전문의 경로를 알리는 말이 있는지 본다. 뜻이 다 남는다. 60행(「전부」 안내)은 글자가 그대로라 고칠 것이 없다 | — | 아니다 |
| `test_e2e_docs.sh` `case_walk_approval_question_has_no_recommendation` 「추천을 달지 않는다는 문장이 e2e.md 에 글자 그대로 한 번 있다」 · 「그 문장이 ## 2. 질문 절 안에 있다」(384 · 385행) — 설계 D1.1 | 4 줄임 — 둘을 하나로: `## 2. 질문` 절에 `'추천을 달지 않는다'` 가 있다. 「(권장)」 · 「(Recommended)」 가 없다는 두 확인은 그대로. 그 문단에 승인을 비켜 가는 말이 없는지 보는 확인 하나를 더한다 | 실행을 승인하는 질문에 추천을 달지 말라고 적혀 있는지 본다. 그대로 남는다. 까닭 문장의 글자와 파일 안 횟수는 더는 확인되지 않는다. 까닭에 끼어든 우회 말(「답이 없으면 실행한다」 등)은 정해 둔 낱말로만 잡고, 목록에 없는 말은 놓친다 | — | 섞였다 — 까닭 문장을 통째로 보던 것이 우회 말도 잡고 있었고, 다른 케이스는 잡지 않는다. 그래서 낱말 확인을 더했고, 변이와 양성 대조로 붉어지는 것을 봤다 |
| `shared/tests/test_switch_tables.sh` 절 E2 「G1 뒤 같은 줄에 질문 · 선택지 두 개 · 추천 없음 구절만 이어진다」 · 「같은 줄 끝에 추천 없음 구절이 한 번 있다」(283 – 286행) — 설계 D1.1 | 4 줄임 — 앞의 것은 추천 없음 괄호를 뺀 나머지가 질문 · 선택지 두 개 그대로인지 본다. 동의를 다루는 낱말(선택지 이름 · 답이 없을 때 · 묻지 않음 · 자동 · 조건 등)이 든 괄호는 빼지 않아 실패한다. 뒤의 것은 같은 줄에 `추천을 달지 않는다` 가 있고 「(권장)」 이 없는지 본다 | 꺼 둔 기능이 다시 돌 수 있을 때 묻는 질문에 추천을 달지 말라고 적혀 있는지 본다. 그대로 남는다. 까닭 문장의 글자 · 줄 끝이라는 자리 · 횟수는 더는 확인되지 않는다 | — | 추천 구절은 아니다. 같은 줄의 동의 확인(G1 · 질문의 글자 · 선택지 둘과 차례 · 추천 없음 괄호 밖에 덧붙은 말이 없음)은 그대로다. 그 괄호 안은 정해 둔 낱말로만 봐서, 목록에 없는 말로 동의를 비켜 가면 놓친다 — 글자 전체를 보던 전보다 좁다. 변이와 양성 대조로 붉어지는 것을 봤다 |

**넣을 글자 그대로(과제 3)**

```text
# test_skill_orchestration.sh 27행
lowered_q=$(grep -cF '낮춘 지적 가운데 되올릴 것을 고르게 한다' "$S" || true)
# test_one_pipeline_surface.sh 112행(110 · 111행은 지운다)
assert_not_grep "$(cat "$SKILL" "$REF")" 'Gate scope|Runtime scope|Runtime resolve' "게이트 · 런타임 범위 질문이 없다"
```

### 과제 4 — 문서 비평

| 테스트(파일과 케이스) | 판정 | 지키던 것 — 사라지는 확인을 쉬운 말로 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_artifact_slots.sh` 「판정 실패 질문에 사유 괄호 자리」(112행) — #119 · #120 | 고침 — `` '`끝 값 없음` · `읽지 못함` 이면 그 값도 알린다' ``. 라벨은 「판정 실패 질문이 끝 값 대조의 결과를 알린다」 로 | 반박자가 받은 자료를 끝까지 읽었는지 대조해 실패하면 사용자에게 가는 질문의 고정 문장 전체를 본다. 그 안에 확인 넷이 있었다: 대조가 실패한 까닭(`끝 값 없음` · `읽지 못함`)을 알린다(새 글자가 본다) · 이번 라운드 반박자의 판정이 실패했다고 알린다 · 실패의 사유(`degraded_reason`)를 알린다 · 갈래가 재시도와 중단이다(뒤의 셋은 `test_critiquing_artifacts_skill.sh` 67행의 새 정규식이 본다 — 두 행을 같은 커밋에서 함께 고친다). 사라지는 것은 질문의 고정 문장과 사유를 괄호로 붙이는 꼴이다 | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「E2b rejects an untracked target (tracked: false reject line, body-unique)」(31행) — #93 | 4 줄임 — 새 낱말 `'아직 커밋되지 않은(untracked) 파일'` | 한 번도 커밋하지 않은 파일은 비평을 시작하지 않고 그 까닭을 알리라고 적혀 있는지 본다. 떨어지는 것은 문장 끝 「입니다」 뿐이다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「E3 끝 문단: 범위 질문 + 본문 공시」(37행) — #108 | 4 줄임 — 새 정규식 `'범위를 고르는 질문이다 —[^.]*띄울 수와 상한을 알린다\.'`(찾는 곳은 그대로 E3 절). 라벨의 「본문 공시」 는 「규모를 알린다」 로 | 시작 질문이 범위를 고르는 질문이고, 라운드마다 부를 수와 상한을 알리라고 적혀 있는지 본다. 알릴 것 둘(부를 수 · 상한)은 새 정규식에 넣었다. 「본문에」 라는 자리는 고친 문장에 없어 더는 확인되지 않는다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「degraded adversarial -> NEEDS_RESOLUTION …」(67행) — #119. 지금은 통과한다. `test_artifact_slots.sh` 112행에서 떨어지는 조각을 받는다 | 고침 — 묻는 문장과 바로 뒤 문장만 잘라 셋으로 나눈다: `재시도할지 중단할지 묻는다` · `질문에서 이번 라운드 adversarial 판정 실패` · `` (`degraded_reason`)를 알려 `` | 반박자의 판정이 실패하면 사용자에게 묻는다고 적혀 있는지 본다. 고치면 두 갈래(재시도 · 중단)와 실패의 사유를 알린다는 것까지 함께 본다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「un-adjudicated loud log」(68행) — #117. 지금은 통과하지만 뜻이 비어 있다 | 고침 — 새 정규식 `` '`unadjudicated > 0` → 반박자가 판정하지 못한 지적의 수를 알린다' ``. 라벨은 「판정 못 한 지적의 수를 알린다」 로 | 반박자가 판정하지 못한 지적이 있으면 알리라고 적혀 있는지 본다. 지금 정규식은 세 낱말 가운데 하나만 있으면 통과해, 알리라는 문장이 없어져도 키 이름 `unadjudicated` 로 통과한다. 새 글자는 조건 · 주어 · 수를 담아, 아래 196 · 197행에서 떨어지는 「<N>건」 과 「반박자가 판정 못 한 지적」 을 받는다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「고치며 돌기는 branch_ok: false 에서 멈춘다」(175행) — 새-C1 | 고침 — `` '「고치며 돌기」에서 `branch_ok: false`면 아래 사실을 알리고 멈춘다' `` | 커밋할 수 없는 브랜치에서는 까닭을 알리고 멈추라고 적혀 있는지 본다. 모드 · 조건 · 멈춘다는 것이 모두 남는다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「E2c 거부는 실행을 끝낸다」(179행) — #98. 지금은 통과한다. 191 · 192행에서 떨어지는 `<path>` 를 받는다 | 고침 — `` '`auth: reject` → **종료**. `<path>` 를 거부했다는 것을 `reason:` 에 맞는 까닭과 함께 알린다' `` | 허락되지 않은 경로면 비평을 끝내라고 적혀 있는지 본다. 고치면 어느 경로를 왜 거부했는지 알린다는 것까지 함께 본다. | — | **보안 갈래 — 179**(경로와 링크의 울타리) |
| `test_critiquing_artifacts_skill.sh` 「같은 canonical 대상은 한 번만 비평하고 알린다」(186행) — #101 | 고침 — `어느 두 경로가 같은 파일이` 로 여는 문장만 잘라 셋으로 나눈다: `어느 쪽이 먼저 적은 것인지` · `` (`canonical`)와 함께 알리고 `` · `한 번만 비평한다` | 같은 파일을 두 번 적으면 한 번만 비평하고, 어느 두 경로가 같은 파일인지 실제 경로와 함께 알리라고 적혀 있는지 본다. 떨어지는 것이 없다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「E2c: 링크 거절은 링크라고 안내한다」(191행) — #98 | 고침 — `` '`reason: symlink_target` 이면 링크(symlink)라 비평하지 않는다는 것' `` | 링크라서 거부했을 때 「링크라서」 라고 알리라고 적혀 있는지 본다. 어느 경로인지(`<path>`)는 179행 「E2c 거부는 실행을 끝낸다」 가 본다. 부재 단언 189 · 190행의 양성 짝으로도 남는다. | — | **보안 갈래 — 187–191**(경로와 링크의 울타리) |
| `test_critiquing_artifacts_skill.sh` 「E2c: project_dir 밖 거절은 그 사유로 안내한다(양성 짝)」(192행) — #99 | 고침 — `` '`reason: escapes_project_dir` 이면 project_dir 밖을 가리킨다는 것' `` | 프로젝트 폴더 밖을 가리켜 거부했을 때 그 까닭으로 알리라고 적혀 있는지 본다. 어느 경로인지는 179행이 본다. | — | **보안 갈래 — 192**(경로와 링크의 울타리) |
| `test_critiquing_artifacts_skill.sh` 「미판정 loud log 가 지적만 받기에서는 편집 제외라고 말하지 않는다」(196행) — #118 | 고침 — `'「지적만 받기」: 그 지적은 고친 것도 버린 것도 아니라는 것'` | 고치지 않는 모드에서는 판정 못 한 지적을 「편집에서 뺐다」 고 하지 않고, 고친 것도 버린 것도 아니라고 알리라고 적혀 있는지 본다. 지적의 수는 68행이 본다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「고치며 돌기의 미판정 loud log(양성 짝)」(197행) — #117 | 고침 — `'「고치며 돌기」: 그 지적은 이번 라운드 편집에서 제외한다는 것(fail-closed)'` | 고치는 모드에서는 판정 못 한 지적을 이번 라운드에 고치지 않는다고 알리라고 적혀 있는지 본다. 지적의 수는 68행이 본다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「4b 가 판정 못 한 지적을 하나씩 보인다」(198행) — #121 | 고침 — `보고에서 판정 못 한 지적` 으로 여는 문장만 잘라 넷으로 나눈다: `지적의 수를 알리고` · `` `unadjudicated_items` 를 하나씩 `` · `판정하지 못한 지적이라는 것과 함께` · `` `summary` 로 보인다 `` | 지적만 받기의 보고가 판정 못 한 지적을 하나씩 보이라고 적혀 있는지 본다. 그 문장만 잘라야 한다 — 조각 「`unadjudicated_items` 를 하나씩」 은 종료 요약에도 있어, 4b 의 문장이 없어져도 통과한다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「판정 못 한 지적이 있으면 첫 줄이 깨끗하게 읽히지 않는다」(199행) — #131 | 고침 — `판정 못 한 지적이 있으면` 으로 여는 문장만 잘라 셋으로 나눈다: `그 수를 함께 알리고` · `「남은 지적 없음」 · 「이상 없음」` · `깨끗하게 읽히게 쓰지 않는다`. 라벨의 「첫 줄이」 는 「보고가」 로 | 판정 못 한 지적이 남았는데 보고가 문제없는 것처럼 읽히면 안 된다고 적혀 있는지 본다. 지금 글자는 금지하는 말까지 닿지 않는데, 새 글자는 금지까지 담는다. 「첫 줄」 이라는 자리는 더는 확인되지 않는다. | — | 아니다 |
| `test_critiquing_artifacts_skill.sh` 「「판정 못 함」 라벨이 4b 와 요약 양쪽에 있다」(201–202행) — #122 · #132 | 고침 — 세는 글자를 `'판정하지 못한 지적이라는 것과 함께'` 로. 「2 이상」 은 그대로(고친 글에 두 줄). 202행의 통과 · 실패 글도 새 글자에 맞춘다 | 판정 못 한 지적을 하나씩 보일 때 판정하지 못한 것이라고 밝히라는 글이 두 곳(지적만 받기의 보고 · 종료 요약)에 다 있는지 본다. 고정된 라벨 글자는 더는 확인되지 않는다. | — | 아니다 |
| `test_plain_qg_templates.sh` 「§4: 비평 최종 보고 첫 줄」(73행) — #128 | 1 지움 | 비평을 끝낸 보고의 첫 줄에 무엇을 쓸지 정한 문장이 있는지 본다. 보고의 모양만 보던 확인이고 그 문장이 없어졌다. 지우면 보고의 첫 줄이 무엇인지는 확인되지 않는다. 끝났는지 · 까닭 · 결과를 담으라는 문장은 본문에 남지만, 이 단언은 전에도 그 내용을 보지 않았다. | — | 아니다 |
| `test_plain_qg_templates.sh` 「AC2: 비평 최종 보고 끝 할 일 — 기본 하나 · 여럿이면 밝힘」(75행) — #130 | 4 줄임 — 새 낱말 `'할 일이 여럿이거나 함께(병렬로) 할 수 있으면'`. 라벨의 「끝」 · 「기본 하나」 는 뺀다 | 사용자가 할 일이 여럿이거나 함께 할 수 있으면 그것을 밝히라고 적혀 있는지 본다. 「기본은 하나」 와 「맨 끝」 이라는 모양은 더는 확인되지 않는다. 바로 아래 부재 단언(76행 「옛 「할 일 하나를 쓴다」 없음」)의 양성 짝으로 남는다. | — | 아니다 |

### 과제 5 — README · 판

없음. README · CHANGELOG · `plugin.json` 을 읽는 확인은 고친 사본에서 모두 통과했다(`test_plain_readme.sh` · `test_readme_scope_reconcile.sh` · `shared/tests/test_changelog_integrity.sh` 포함).

### 테스트 표의 수

한 행에 같은 글자를 보는 확인 여럿을 묶은 것이 있어 행 수와 확인 수는 다르다.

| 과제 | 1 지움 | 2 합침 | 4 줄임 | 고침 | 합 |
|---|---|---|---|---|---|
| 2 | 25 | 11 | 2 | 9 | 47 |
| 3 | 6 | 5 | 17 | 35 | 63 |
| 4 | 1 | 0 | 3 | 13 | 17 |
| 합 | 32 | 16 | 22 | 57 | 127 |

사용자가 표로 승인한 것은 125행이다. 과제 3 의 마지막 두 행은 설계 결정 D1.1 로 이미 정해진 것인데 표에서 빠졌다가 머지 앞 리뷰 뒤에 더했다.

### 표에서 따로 볼 것

**통째로 지우는 파일**

- `test_synthesize_ask_line.sh` — `질문 줄:` 만 보던 파일이다. 「판정 줄이 인자 줄 바로 앞」(141행)과 「줄 번호가 앞선 지적이 먼저」(78행)만 `test_synthesize_findings.sh` 로 옮기고 나머지는 지움이거나 다른 테스트가 지킨다(표의 그 파일 행들). 이 파일의 `# guards:` 가 대던 `synthesize_findings.py` 와 `tests/lib/recritic_fixture.sh` 는 `test_plain_synth_output.sh` · `test_plain_field_path.sh` 가 계속 댄다.

**상대 없이 사라지는 확인**(승인할 때 볼 것 — 표의 「1 지움」 가운데 남는 사실을 지키는 다른 확인이 없는 것)

- 이 skill 의 질문 틀이 하나뿐이다(`test_plain_qg_templates.sh` 25행 — 「2 합침」 이지만 전혀 새로운 질문이 본문에 더해지는 것은 이제 수로 잡히지 않는다).
- 질문의 선택지와 머리글이 옛 영어 글자가 아니다(`test_plain_qg_templates.sh` 28 · 29행). 판정 제목에 반복 번호가 없다(31 · 32행).
- 완료 보고 · 비평 보고의 첫 문장 꼴과 「수를 되풀이하지 않는다」(`test_plain_qg_templates.sh` 40 · 41 · 73행).
- 지금 본문의 질문 틀을 측정 도구가 상태 줄로 센다(`tools/plain-language/test_measure_output.py` 의 `test_live_qg_question_templates_count_as_status` — 본문에 질문 틀이 하나도 남지 않는다).
- `plain` 의 형식 · 전달 · 물려받기 · 화면 순서를 보던 확인 전부(칸이 없어진다).

**설계의 어림 판정과 달라진 곳**

- `test_plain_field_path.sh`: 설계는 「남길 사실 셋」 을 들었다. 표는 넷을 더 남긴다 — 리뷰어가 쓴 글의 세로줄 · 줄바꿈이 지적 표를 깨지 않는다(173 · 177 · 178행, 입력을 `plain` 에서 `summary` 로 옮긴다 — 믿지 않는 입력의 검증이라 보안 갈래로 봤다), 재비판자에게 `plain` 이 가지 않는다(55 – 57행, 손대지 않는다), 요약이 다른 둘을 합치면 먼저 온 쪽 요약이 남는다(198 · 200행), 옛 리뷰어가 `plain` 을 내도 그 지적이 표에 있다(50 · 73행 — 입력의 `plain` 을 그대로 둔다).
- `test_synthesize_ask_line.sh`: 설계대로 지우되, 판정 꼬리의 차례 확인(141행)과 줄 번호 차례 확인(78행)은 다른 테스트가 일부만 봐서 `test_synthesize_findings.sh` 로 옮긴다.
- 설계의 표에 이름이 없던 파일(계획이 실제로 무는지 확인하라고 한 것 포함): `test_artifact_slots.sh` · `test_code_recritic_frontmatter.sh` · `test_detector_failure_e2e.sh` · `test_pipeline_verdict_wiring.sh` · `test_review_scope_composition.sh` · `test_skill_run_contract.sh` · `test_slot_files.sh` · `test_topic_scope_wiring.sh` · `harness/test_skill_orchestration_behavior.sh` · `plugins/spec-distill/tests/test_qg_review_reference.sh`.
- 설계의 표에 있었지만 고칠 것이 없는 파일: `shared/tests/test_model_tier_sites.sh` · `test_plain_synth_output.sh` · `test_plain_readme.sh` · `plugins/spec-distill/tests/test_codex_findings_to_yaml.py`(고친 사본에서 모두 통과했다). 「추천을 달지 않는다」 를 보는 확인(`test_e2e_docs.sh` 380 – 387행 · `shared/tests/test_switch_tables.sh` 절 E2)은 문장이 그대로라 고친 사본에서 통과했지만, 설계 결정 D1.1 이 문장의 글자 전체 · 자리 · 횟수를 보지 않기로 해 줄인다(과제 3 의 마지막 두 행).

**고칠 때 지킬 것**

- `test_plain_field_path.sh` 는 과제 2 에서 세 담당의 행(31 · 34 · 35행)까지 한 번에 고친다. 그 셋이 지워지면 `flat` 과 `S` 가 쓰이지 않으니 함께 지우고, 2행 `# guards:` 는 표의 그 행대로 남는 단언이 읽는 파일만 남긴다.
- `test_artifact_slots.sh` 112행과 `test_critiquing_artifacts_skill.sh` 67행은 같은 커밋(과제 4)에서 함께 고친다 — 112행만 고치면 실패의 사유와 재시도 · 중단 갈래를 보는 확인이 없어진다.
- `test_e2e_docs.sh` 의 무효 걷기 알림은 `SKILL.md` 와 `e2e.md` 의 고친 문장이 사실은 같고 글자가 달라, 기대값을 둘로 가른다(표의 그 행 — `notice_w` · `notice_s`).
- `tools/plain-language/test_measure_output.py` 의 `test_live_qg_question_templates_count_as_status` 는 과제 2 에서 `<ask-line>` 줄(181 – 182행 · 184행의 `.replace`)을 빼고, 과제 3 에서 함수 전체를 지운다.
- `test_topic_scope_wiring.sh` 282행의 새 글자는 옛 문장에도 있다 — 테스트를 먼저 고쳐도 이 행은 붉어지지 않는다.
- 단언은 그대로이고 주석만 낡는 곳(함께 고친다): `test_critiquing_artifacts_skill.sh` 65행의 「loud log」 · `test_synthesize_artifact_findings.sh` 86행의 「「판정 못 함」 라벨로 보인다」 · `test_plain_qg_templates.sh` 5행의 머리 주석 · `test_differential_procedure.sh` 185행의 「범위 공시 꼬리」 · `test_e2e_docs.sh` 362행의 「알림 한 줄을 보이고」.
- `test_agent_model_mutation.sh` 의 「양성 — test_code_recritic_frontmatter.sh 변이 전 RED」 는 그 테스트를 불러 통과하는지만 본다. `test_code_recritic_frontmatter.sh` 88 – 93행을 고치면 풀린다(고칠 것 없음).
- 계획을 쓴 때의 모의 실행에서 `plugins/spec-distill/tests/test_reviewing_brief_residue.sh` 등 열두 테스트가 고치기 전에도 실패했다 — 임시 폴더가 git 레포 안에 있고 사본에 git 기록이 없어서다. 이 계획의 고침과 닿지 않는다.

## 과제

과제 2 · 3 · 4 가 커밋 하나씩이다(사용자가 정한 차례: `plain` · `질문 줄:` → `quality-pipeline` 본문과 참고 문서 → 문서 비평). 과제 5 는 판 · README · 기록 · 훑기의 커밋, 과제 6 은 보안 리뷰, 과제 7 은 마지막 전체 리뷰다.

문서를 고치는 과제의 걸음은 같은 차례다: ① 테스트 표의 그 과제 묶음대로 테스트를 고친다 → ② 돌려서 새 글자를 무는 단언이 붉은 것을 본다(문서가 아직 옛 글자다) → ③ 자리 표의 그 행들대로 문서를 고친다 → ④ 다시 돌려 통과를 본다 → ⑤ 커밋. 지우기만 한 단언은 ② 에서 붉어질 것이 없다.

자리 표의 「고침」 을 넣을 때: 「지금」 의 글자로 자리를 찾고(줄 번호는 앞의 고침으로 밀린다), 조각이 그 파일에 적힌 횟수만큼만 있는지 본 뒤 바꾼다. 문장 하나를 지워 줄이 비면 줄바꿈까지 지워 다음 줄이 붙지 않게 앞 문장까지 묶어 바꾼다(#78 이 그렇다 — 다음 줄이 제목이다). 줄바꿈을 그대로 두라고 적힌 행(#107 · #259)은 한 줄 단위로 보는 단언이 있다.

### Task 1: 가벼운 다시 확인

**Files:** 고치지 않는다(읽기만).

**Interfaces:**
- Consumes: 이 계획의 「자리 표」 · 「테스트 표」, 설계문서 `## 지휘 기록` · `## 결정 기록`.
- Produces: 「자리 표의 근거가 지금 트리에서도 맞다」 는 확인. 과제 2 – 4 는 이 확인 뒤에 시작한다.

- [ ] **Step 1: 자리와 브랜치를 본다**

Run: `git status --short && git branch --show-current && git log --oneline -1`
Expected: 변경 없음 · `feature/qg-text-strip` · 끝 커밋이 이 계획을 실은 커밋이거나 그 뒤.

- [ ] **Step 2: 테스트 표와 역할 파일 표의 승인 기록을 본다**

보내는 글(리더가 준 과제 글)이나 설계문서 `## 지휘 기록` 에 「테스트 표 승인」 이 날짜와 함께 있는지 본다. 없으면 과제 2 를 시작하지 않고 멈춰 리더에게 알린다 — 승인은 리더 세션에서만 받는다(AC13). 설계 「역할 파일」 표의 승인(2026-12-24)도 같은 자리에서 확인한다(AC10). 이 계획 「끝의 물음」 에 답이 오지 않은 물음이 있으면 그 물음이 가리키는 행은 고치지 않는다.

- [ ] **Step 3: 자리 표를 만든 뒤 고칠 파일이 움직였는지 본다**

Run: `git fetch origin && git diff --stat 24115da52 HEAD -- plugins/quality-gates shared/codex shared/tests tools/plain-language plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/tests`
Expected: 출력 없음(계획 커밋은 `docs/superpowers/` 만 고쳤다).
출력이 있으면(기본 브랜치를 합쳤을 때) 달라진 줄을 읽어 자리 표의 그 파일 행(「지금」 의 글자)과 테스트 표의 줄 번호를 견준다. 줄 번호만 밀렸으면 그대로 간다. 「지금」 의 글자가 달라졌거나 화면 글을 정하는 새 문장이 생겼으면 멈춰 리더에게 알린다.

- [ ] **Step 4: 설계가 근거로 든 자리가 그대로인지 본다**

아래 글자가 그 파일에 있는지 본다(하나라도 없으면 멈춰 리더에게 알린다):

```bash
q=plugins/quality-gates
chk() { grep -q -F -- "$2" "$1" && echo "있음  $1 :: $2" || echo "없음  $1 :: $2"; }
chk $q/skills/quality-pipeline/SKILL.md 'preceded by `## qg 판정 — <verdict>`'
chk $q/skills/quality-pipeline/SKILL.md 'header: "낮춘 지적",'
chk $q/skills/quality-pipeline/SKILL.md 'The completion report opens — before the table — with one Korean sentence'
chk $q/skills/quality-pipeline/SKILL.md '코드를 읽지 않는 사람이 읽는 한국어다.'
chk $q/skills/quality-pipeline/SKILL.md '**각 항목의 `plain:` 은 리뷰어가 쓴 문장 그대로 싣는다**'
chk $q/skills/quality-pipeline/SKILL.md '**끝 줄** — 이 단계의 dispatch 가 모두 돌아온 뒤, 늘 한 번 찍는다'
chk $q/skills/quality-pipeline/SKILL.md '추천을 달지 않는다 — 낮춘 지적을 되올릴지는 리뷰 대상 코드를 쓴 쪽이 권할 수 없는 처분이다.'
chk $q/skills/artifact-critique/SKILL.md '보고의 첫 줄은 끝났는지와 결과 한 문장이다'
chk $q/skills/artifact-critique/SKILL.md '(`plain:` 이 있으면 먼저, `summary` 는 괄호에)'
chk $q/references/e2e.md '질문 본문에는 판정안 한 줄'
chk $q/skills/quality-pipeline/references/differential-test.md '조사용 실행 — 판정에 안 씀'
chk $q/references/recritic-code-profile.md '`plain`(선택)에는 같은 지적을 처음 보는 사람이 읽을 쉬운 한 문장으로'
chk $q/agents/security-reviewer.md 'plain: <optional — the same finding in one plain sentence a first-time reader understands, no internal IDs>'
chk $q/agents/artifact-critic.md 'plain: "optional — the same finding in one plain sentence for a first-time reader, no internal IDs"'
chk $q/agents/artifact-adversarial.md 'plain: "optional — one plain sentence for a first-time reader, no internal IDs"'
chk $q/agents/code-recritic.md '`plain`(선택)에는 같은 지적을 처음 보는 사람이 읽을 쉬운 한 문장을 — 내부 번호 없이 — 쓴다.'
chk $q/agents/code-recritic.md 'plain: "선택 — 처음 보는 사람이 읽을 쉬운 한 문장"'
chk $q/agents/code-recritic.md '무엇을 왜 낮췄는지 인용과 함께 처음 보는 사람이 읽을 한 문장으로 쓴다. 문제를 고친다는 변경에서, 같은 원인으로 아직 실패하는 입력이나 경로를 댄 finding 은 낮추지 않는다.'
chk $q/scripts/synthesize_findings.py 'ASK_LINE_HEAD = "질문 줄: "'
chk $q/scripts/synthesize_findings.py 'def _has_plain(f):'
chk $q/scripts/synthesize_artifact_findings.py 'def _has_plain(f):'
chk shared/codex/codex_findings_to_yaml.py 'DEFAULT_KEYS = ("file", "line", "severity", "confidence", "summary", "proposed_fix", "plain")'
chk plugins/spec-distill/skills/epic-conductor/references/qg-review.md '쉬운 한 문장(`plain`, 없으면 `summary`)'
chk plugins/spec-distill/scripts/spec_review_bundle.py '질문 줄:'
```

Expected: 스물네 줄 모두 `있음`.

- [ ] **Step 5: 설계문서의 「작성자가 정한 것」 · 「미룸」 · `### Deferred to plan` 을 읽는다**

설계문서의 그 세 곳을 읽고, 이 계획의 Global Constraints 와 어긋나는 것이 있으면 리더에게 알린다. 고칠 것은 없다 — `### Deferred to plan` 의 여섯 가운데 다섯은 설계문서가 이미 반영했고, 재비판 역할 파일의 「그대로 보이고」 는 고치지 않기로 했다(「작성자가 정한 것」 8 — 자리 표 5 의 #315).

### Task 2: `plain` 칸과 `질문 줄:` 을 걷는다(커밋 1)

지시와 그 지시를 처리하는 코드를 한 커밋에서 함께 걷는다(AC2 · AC3 · AC10). 리뷰어에게 `plain` 을 쓰라고 시키는 문장, 그 칸을 옮기고 읽는 코드, 화면에서 그 칸을 읽으라는 문장이 한 묶음이다.

**Files:**
- Modify: `plugins/quality-gates/scripts/synthesize_findings.py`(자리 표 5 의 #273 · #274 · #276 · 새-M1)
- Modify: `plugins/quality-gates/scripts/synthesize_artifact_findings.py`(#282)
- Modify: `plugins/quality-gates/scripts/build_codex_prompt.py`(#283) · `plugins/quality-gates/scripts/build_artifact_codex_prompt.py`(#284)
- Modify: `shared/codex/codex_findings_to_yaml.py`(#295 — 두 플러그인의 `scripts/codex_findings_to_yaml.py` 는 이 파일의 링크다. 링크는 건드리지 않는다)
- Modify: `plugins/quality-gates/agents/security-reviewer.md`(#320) · `artifact-critic.md`(#313) · `artifact-adversarial.md`(#314) · `code-recritic.md`(#316 · #317 · #318) — 설계 「역할 파일」 표의 여섯 문장
- Modify: `plugins/quality-gates/references/recritic-code-profile.md`(자리 표 3 의 #78)
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(자리 표 1 의 #178 · 자리 표 2 의 #191 — 이 둘만)
- Modify: `plugins/quality-gates/skills/artifact-critique/SKILL.md`(자리 표 4 의 #122 · #129 에서 `plain` 구절만 — 아래 Step 5)
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`(새-M2)
- Test: 테스트 표 「과제 2」 의 파일들

**Interfaces:**
- Consumes: 과제 1 의 확인, 사용자가 승인한 테스트 표와 역할 파일 표.
- Produces: `plain` 을 쓰지도 읽지도 않는 합성기 둘과 변환기. `synthesize_findings.py` 의 `_summary_cell(f)` 은 `summary` 만 싣고, 출력에 `질문 줄:` 이 없다. `blocking:` · `optional:` · `lowered:` · `restored:` · `verdict:` · `qg-verdict-args:` 줄과 첫 상태 줄 · `판정 degrade` 블록은 그대로다. 과제 3 · 4 는 이 뒤의 `SKILL.md` 둘에서 시작한다.

- [ ] **Step 1: 합성기 대조의 「앞」 을 찍는다(Review Focus 2 · 3)**

「부록 A」 의 스크립트를 `$TMPDIR/syn_capture.py` 로 저장하고(커밋하지 않는다) 고치기 전의 트리에서 돈다:

Run: `python3 "$TMPDIR/syn_capture.py" . "$TMPDIR/syn-before" && grep -c '^질문 줄: ' "$TMPDIR/syn-before/with/code/code.out"`
Expected: `끝: …/syn-before` 와 `1`.

이 스크립트는 `plain` 이 있는 입력(`with`)과 없는 입력(`without`)을 네 길 — 코드 리뷰어의 지적 · codex 의 지적 · 재비판이 더한 지적 · 문서 비평의 지적 — 로 합성기에 지나게 하고 길마다의 출력을 남긴다.

- [ ] **Step 2: 테스트 표 「과제 2」 대로 테스트를 고친다**

표의 행마다 판정대로 한다(지움 · 줄임 · 고침). 표에 없는 확인은 건드리지 않는다. 파일을 통째로 지우는 행은 `git rm` 으로 지운다.

- [ ] **Step 3: 돌려서 새 글자를 보는 확인이 붉은 것을 본다**

Run: 테스트 표 「과제 2」 에서 판정이 「고침」 이거나 새 낱말이 적힌 「4 줄임」 인 행의 테스트 파일을 돈다(`bash <파일>` · `python3 -m unittest <파일>`).
Expected: 그 행들의 확인이 실패한다(문서와 코드가 아직 옛 글자다). 지우기만 한 확인은 붉어질 것이 없다. 표에 없는 확인이 실패하면 멈춘다.

- [ ] **Step 4: 스크립트 다섯을 고친다**

자리 표 5 의 #273 · #274 · #276 · 새-M1(`synthesize_findings.py`), #282(`synthesize_artifact_findings.py`), #283 · #284(codex 프롬프트 둘), #295(변환기)의 「고침」 그대로다. 요점:

- `synthesize_findings.py`: `_has_plain` · `_same_claim` · `dedup` 의 물려받기 블록 · `ASK_*` 상수 넷 · `ASK_SUMMARY_WIDTH` · `_ask_summary` · `_ask_line` · `render` 의 `degrade_count` 셈과 `질문 줄:` 을 더하는 줄을 지운다. `_summary_cell(f)` 은 `return _cell(f.get("summary", ""))` 이다. `claim_key` · `DEGRADE_MARKER` · `_degrade_block` · `_lowered_lines` · `_status_line` 은 손대지 않는다.
- `synthesize_artifact_findings.py`: `_has_plain` 과 그 칸을 지우거나 물려받는 자리를 지우고, 세 튜플에서 `"plain"` 항목만 뺀다. 본문이 비는 `for k in kept:` 루프는 지운다.
- `codex_findings_to_yaml.py`: `DEFAULT_KEYS` 에서 `"plain"` 을 빼고 `_usable_plain` 을 지운다. 키를 옮기는 조건은 `if k in f:` 다.
- 지운 뒤 쓰이지 않게 된 이름(import · 상수 · 함수)이 남으면 함께 지운다. 그 밖의 줄은 바꾸지 않는다.

Run: `python3 -m py_compile plugins/quality-gates/scripts/synthesize_findings.py plugins/quality-gates/scripts/synthesize_artifact_findings.py plugins/quality-gates/scripts/build_codex_prompt.py plugins/quality-gates/scripts/build_artifact_codex_prompt.py shared/codex/codex_findings_to_yaml.py && git status --short | grep -c '__pycache__'`
Expected: 오류 없이 끝나고 마지막 수가 `0`(`__pycache__` 가 생겼으면 지운다 — `PYTHONDONTWRITEBYTECODE=1` 로 돌리면 생기지 않는다).

- [ ] **Step 5: 역할 파일 · 리뷰어 프롬프트 · `plain` 을 읽는 문장을 고친다**

- 역할 파일 넷: 자리 표 5 의 #313 · #314 · #316 · #317 · #318 · #320 — 설계 「역할 파일」 표의 여섯 문장뿐이다. #316 은 「처음 보는 사람이 읽을 한 문장으로 」 만 빠지고, 같은 줄의 앞 문장과 뒤 문장(PR #509 가 더한 「문제를 고친다는 변경에서, … 낮추지 않는다.」)은 글자 그대로다. `summary` 의 형식 줄(#312 · #319)은 남는다.
- `references/recritic-code-profile.md`: 자리 표 3 의 #78. 그 문장만 지우고 줄바꿈과 다음 빈 줄은 그대로 둔다(다음 줄이 제목이다).
- `quality-pipeline/SKILL.md`: 자리 표 1 의 #178(외부 리뷰어에게 보내는 글의 출력 형식에서 `plain (…)` 구절) · 자리 표 2 의 #191(`plain:` 을 옮기라는 한 줄).
- `artifact-critique/SKILL.md`: `plain` 을 읽는 두 자리.
  - #129 는 자리 표 4 의 「고침」 그대로다: 「잔여 `kept` 항목에 `plain:` 이 있으면 그것을 먼저 쓰고 원래 `summary` 는 뒤 괄호에 둔다.」 → 「잔여 `kept` 항목은 `summary` 로 보인다.」
  - #122 는 이 커밋에서는 괄호만 바꾼다: 「(`plain:` 이 있으면 먼저, `summary` 는 괄호에)」 → 「(`summary` 를 보인다)」. 그 문장의 나머지는 과제 4 가 자리 표 4 의 #121 · #122 대로 고친다.
- `qg-review.md`: 새-M2 — 「쉬운 한 문장(`plain`, 없으면 `summary`)」 → 「요약(`summary`)」. 그 문장의 나머지는 글자 그대로다.

Run: `git diff --stat -- plugins/quality-gates/agents && git grep -n -e 'plain' -- plugins/quality-gates/scripts plugins/quality-gates/agents plugins/quality-gates/references plugins/quality-gates/skills shared/codex plugins/spec-distill/skills/epic-conductor/references/qg-review.md`
Expected: 역할 파일 넷에서 지운 줄 6 · 더한 줄 2(`code-recritic.md` 의 두 줄은 한 구절이 빠져 다시 들어가고 한 줄은 지워진다. `security-reviewer.md` · `artifact-critic.md` · `artifact-adversarial.md` 는 한 줄씩 지워진다 — 합쳐 `4 files changed, 2 insertions(+), 6 deletions(-)` 가 아니면 멈춘다). 검색은 `scripts/gen_files.py` 의 변수 `plain` 세 줄과 `scripts/seal-worktree.sh` 의 「plain add -A」 한 줄만 낸다(AC2 의 예외 — 뜻이 다른 같은 낱말).

- [ ] **Step 6: 합성기 대조의 「뒤」 를 찍고 견준다(AC2 · AC3)**

Run:

```bash
python3 "$TMPDIR/syn_capture.py" . "$TMPDIR/syn-after"
diff -r "$TMPDIR/syn-before/without" "$TMPDIR/syn-after/without" | grep '^[<>]'
diff -r "$TMPDIR/syn-before" "$TMPDIR/syn-after" | grep -c -E '^[<>] (\*\*Findings|blocking:|optional:|lowered:|restored:|verdict:|qg-verdict-args:|\[rc )'
diff -r "$TMPDIR/syn-before/with" "$TMPDIR/syn-after/with" | grep '^>' 
grep -c 'y.py' "$TMPDIR/syn-after/with/codex/codex.out"
```

Expected:
- 둘째 줄(`plain` 없는 입력): 사라진 줄 셋뿐이다 — `code.out` · `codex.out` · `added.out` 의 `< 질문 줄: …` 한 줄씩. 문서 비평의 길은 차이가 없다.
- 셋째 줄: `0` — 지적의 수 줄 · `blocking:` · `optional:` · `lowered:` · `restored:` · `verdict:` · `qg-verdict-args:` · 종료 코드가 앞뒤로 같다.
- 넷째 줄(`plain` 있는 입력에서 새로 생긴 줄): 지적 표와 「낮춘 지적」 표의 행 여섯뿐이고, 「내용」 칸이 `<쉬운 문장> (<요약>)` 에서 `<요약>` 으로 바뀐 것이다(`| CRITICAL | app.py:3 | SQL 문자열 결합 | security-reviewer |` 꼴). 사라진 줄은 `질문 줄:` 과 `plain:` 키 줄뿐이다.
- 다섯째 줄: `1` 이상 — `plain` 이 목록 값인 codex 지적(`y.py:5`)이 버려지지 않고 표에 있다.

이 가운데 하나라도 다르면 커밋하지 않고 멈춘다.

- [ ] **Step 7: 닿는 테스트를 돈다**

Run: `bash "$TMPDIR/run_tests.sh" 2 "$TMPDIR/e11-tests.txt"`(「부록 B」 — 목록에서 이 과제에 표시된 테스트를 돌려 실패만 보인다)
Expected: `실패한 테스트: 0`. 과제 3 · 4 가 고칠 확인은 아직 옛 글자를 보고 문서도 옛 글자라 통과한다. 실패가 있으면 그 확인이 테스트 표에 있는지 본다 — 없으면 Global Constraints 의 좁은 조건으로 가르고, 맞지 않으면 멈춘다.

- [ ] **Step 8: 커밋**

고친 파일을 이름으로 대서 올린다(테스트 표가 지운 파일 포함). `git status --short` 에 이 과제의 파일만 있는지 먼저 본다.

```bash
git add -- plugins/quality-gates/scripts plugins/quality-gates/agents plugins/quality-gates/references/recritic-code-profile.md plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/tests shared/codex/codex_findings_to_yaml.py plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/tests tools/plain-language/test_measure_output.py
git ls-files -s plugins/quality-gates/tests plugins/spec-distill/tests | awk '$1=="100644" && $4 ~ /\/test_[^\/]*\.sh$/' 
git commit -m "refactor(qg): 지적의 plain 칸과 질문 줄을 걷는다

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- plugins/quality-gates/scripts plugins/quality-gates/agents plugins/quality-gates/references/recritic-code-profile.md plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/tests shared/codex/codex_findings_to_yaml.py plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/tests tools/plain-language/test_measure_output.py
```

Expected: 둘째 줄은 출력이 없다(고쳐 쓴 셸 테스트의 실행 비트가 떨어지지 않았다 — 떨어졌으면 `chmod +x` 뒤 다시 올린다).

### Task 3: `quality-pipeline` 본문과 참고 문서(커밋 2)

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(자리 표 1 · 2 의 바뀌는 행 — 과제 2 가 한 #178 · #191 을 뺀 나머지)
- Modify: `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md` · `plugins/quality-gates/references/e2e.md`(자리 표 3 의 #55 · #71 · #73 · #255 · #259 · #260 · #261 · #262 · #266 · 새-D1)
- Modify: `plugins/quality-gates/tests/e2e-scenarios.md`(자리 표 5 의 새-M3)
- Test: 테스트 표 「과제 3」 의 파일들

**Interfaces:**
- Consumes: 과제 2 뒤의 `quality-pipeline/SKILL.md`.
- Produces: 판정 제목 · 완료 보고 · 낮춘 지적 질문 · PR 댓글 · 리뷰어 알림에서 꼴을 걷은 `SKILL.md` 와 참고 문서 둘. 걸음의 차례 · 펜스 · 스크립트가 읽는 글자는 그대로다(AC4 · AC5 · AC6 · AC7 의 e2e 쪽 · AC9 · AC11).

- [ ] **Step 1: 테스트 표 「과제 3」 대로 테스트를 고친다**

- [ ] **Step 2: 돌려서 새 글자를 보는 확인이 붉은 것을 본다**

Run: 테스트 표 「과제 3」 에서 새 글자가 적힌 행의 테스트 파일을 돈다.
Expected: 그 행들의 확인이 실패한다. 표에 없는 확인이 실패하면 멈춘다.

- [ ] **Step 3: 자리 표 1 의 행을 넣는다(`SKILL.md` 앞 — 진입부터 리뷰어 dispatch 까지)**

「지금」 의 글자로 자리를 찾아 「고침」 으로 바꾼다. 지키는 것:

- 「끝 줄」 은 이름으로 남는다(#173 · #180 · 새-A3 · 새-A5 · 새-A6). 꼴을 정하던 예시 블록만 없어진다.
- 펜스 안의 줄(`echo` · 명령 · 주석)은 한 글자도 바꾸지 않는다. 「그대로 보인다」 고 적힌 문장과 그 알림의 글자도 그대로다.
- 등급을 옮긴 알림(#177 · #179)은 꼴만 걷는다 — 어느 리뷰어를 어느 등급으로 왜 옮겼는지 알린다는 것은 남는다. 펜스가 찍는 `[모델 등급] 설정을 읽지 못해 …` 줄은 그대로다.

- [ ] **Step 4: 자리 표 2 의 행을 넣는다(`SKILL.md` 뒤 — 재비판부터 게시까지)**

- 낮춘 지적 질문(#205 – #210): 질문 블록을 「`AskUserQuestion` 으로 묻는다. 함께 알릴 것:」 목록으로 바꾼다. 그 아래 답을 읽는 규칙 여섯 · 확인 펜스 · 「추천을 달지 않는다 — …」 문장은 글자 그대로다(AC5). 여섯째 규칙의 `알리는 줄:` 만 #215 대로 바뀐다.
- 판정 제목(#198) · 완료 보고(#235 – #237) · PR 댓글(#238 · #244 · #245 · 새-B1): 설계 §4 · §5 가 든 사실이 「고침」 에 모두 있다. §5 가 글자까지 남긴 여섯 문장과 게시 펜스는 손대지 않는다(AC6).
- 걷은 뒤 무효 알림(#227) · 결과 위치와 고칠 목록 안내(#233 · #234) · 차등 요약(#203 · #204) · 되올리기 실패(#194) · 등급 알림(#304).

Run: `grep -c '^```' plugins/quality-gates/skills/quality-pipeline/SKILL.md && wc -l < plugins/quality-gates/skills/quality-pipeline/SKILL.md`
Expected: 펜스 표지가 짝수다(계획을 쓴 때의 모의 실행에서는 100 — 걷은 `text` 블록 하나의 여닫이 둘이 줄었다). 줄 수는 모의 실행에서 1669 였다(고치기 전 1683). 수가 다르면 `git diff` 로 표 밖의 줄이 바뀌지 않았는지 본다.

- [ ] **Step 5: 자리 표 3 의 행과 새-M3 을 넣는다(참고 문서 둘 · 손 확인 시나리오)**

- `differential-test.md` 의 #259 는 줄바꿈을 그대로 둔다 — 한 줄씩 보는 확인이 있다. 「이번 변경의 영향분만 기준선 대비로 돌린다」 는 그 파일에 정확히 한 번 있어야 한다(`harness/test_skill_orchestration_behavior.sh` 가 센다).
- `e2e.md` 의 `## 2. 질문` 절(실행 승인 질문과 그 선택지)은 글자 그대로다(AC7).
- `tests/e2e-scenarios.md` 는 사람이 읽는 손 확인 시나리오다 — 새-M3 의 한 줄만 바꾼다.

- [ ] **Step 6: 닿는 테스트를 돈다**

Run: `bash "$TMPDIR/run_tests.sh" 3 "$TMPDIR/e11-tests.txt"`
Expected: `실패한 테스트: 0`. `SKILL.md` 의 줄 수 상한을 보는 확인이 실패하면 상한을 올리지 않는다 — 이 과제는 줄을 줄이기만 한다. 실패의 처리 기준은 과제 2 의 Step 7 과 같다.

- [ ] **Step 7: 글자가 같아야 하는 자리를 본다(AC5 · AC6 · AC9 — Review Focus 3)**

Run:

```bash
f=plugins/quality-gates/skills/quality-pipeline/SKILL.md
git diff -U0 HEAD -- "$f" plugins/quality-gates/skills/quality-pipeline/references/differential-test.md plugins/quality-gates/references/e2e.md > "$TMPDIR/task3.diff"
grep -c -E '^[-+] *(echo|printf|python3|bash|git|gh|\[ |if |fi$|for |done$|case |esac$)' "$TMPDIR/task3.diff"
grep -n -E '^[-+].*(\[devbrew-switch\]|판정 degrade|dropped as malformed|추천을 달지 않는다)' "$TMPDIR/task3.diff"
```

Expected: 첫 수는 `0`(펜스 안의 명령 줄이 바뀌지 않았다). 둘째 줄은 출력이 없다. 출력이 있으면 그 줄이 자리 표에 「고침」 으로 적힌 것인지 보고, 아니면 되돌린다.

- [ ] **Step 8: 커밋**

```bash
git add -- plugins/quality-gates/skills/quality-pipeline plugins/quality-gates/references/e2e.md plugins/quality-gates/tests shared/tests plugins/spec-distill/tests tools/plain-language/test_measure_output.py
git commit -m "docs(qg): quality-pipeline 의 화면 글 지시를 걷는다

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- plugins/quality-gates/skills/quality-pipeline plugins/quality-gates/references/e2e.md plugins/quality-gates/tests shared/tests plugins/spec-distill/tests tools/plain-language/test_measure_output.py
```

올리기 전에 `git status --short` 로 이 과제의 파일만 바뀌었는지 보고, 과제 2 의 Step 8 처럼 셸 테스트의 실행 비트를 확인한다.

### Task 4: 문서 비평(`artifact-critique`)(커밋 3)

**Files:**
- Modify: `plugins/quality-gates/skills/artifact-critique/SKILL.md`(자리 표 4 의 바뀌는 행 — 과제 2 가 끝낸 #129 를 뺀 나머지)
- Test: 테스트 표 「과제 4」 의 파일들

**Interfaces:**
- Consumes: 과제 2 뒤의 `artifact-critique/SKILL.md`(#122 의 괄호가 「(`summary` 를 보인다)」 로, #129 가 끝 꼴로 바뀌어 있다).
- Produces: 설계 §6 의 표를 행마다 지킨 `artifact-critique/SKILL.md`(AC7 의 문서 비평 쪽). 범위 질문 (1)과 갈래의 이름은 그대로다.

- [ ] **Step 1: 테스트 표 「과제 4」 대로 테스트를 고친다**

- [ ] **Step 2: 돌려서 새 글자를 보는 확인이 붉은 것을 본다**

Run: `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh; bash plugins/quality-gates/tests/test_plain_qg_templates.sh; bash plugins/quality-gates/tests/test_artifact_slots.sh`
Expected: 테스트 표 「과제 4」 에서 새 글자가 적힌 행의 확인만 실패한다.

- [ ] **Step 3: 자리 표 4 의 행을 넣는다**

- #121 · #122: 자리 표의 「지금」 은 과제 2 앞의 글이다 — 지금 파일에서는 문장 끝의 괄호가 「(`summary` 를 보인다)」 다. 「고침」 의 네 줄로 문단을 바꾼다.
- #107 은 줄바꿈을 그대로 둔다 — 한 줄 정규식으로 보는 확인이 있다.
- 범위 질문 (1)의 블록과 선택지, `[devbrew-switch]` 문장, 펜스는 글자 그대로다(AC7 · AC9).
- 등급을 옮긴 알림(#111 · #116)은 꼴만 걷는다 — 어느 리뷰어를 어느 등급으로 왜 옮겼는지 알린다는 것은 남는다. 펜스가 찍는 `[모델 등급] 설정을 읽지 못해 …` 줄은 그대로다.
- kill switch 절이 파일 앞 5,000토큰 안에서 시작해야 한다는 확인(`test_critiquing_artifacts_skill.sh`)이 있다 — 그 절 앞에서는 줄이 줄기만 하므로 어긋나지 않는다.

- [ ] **Step 4: 닿는 테스트를 돈다**

Run: `bash "$TMPDIR/run_tests.sh" 4 "$TMPDIR/e11-tests.txt"`
Expected: `실패한 테스트: 0`. 실패의 처리 기준은 과제 2 의 Step 7 과 같다.

- [ ] **Step 5: 커밋**

```bash
git add -- plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/tests
git commit -m "docs(qg): 문서 비평의 화면 글 지시를 걷는다

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/tests
```

### Task 5: 판 · README · 기록 · 훑기(커밋 4)

**Files:**
- Modify: `plugins/quality-gates/README.md`(자리 표 3 의 새-D2 – 새-D5 — 다섯 자리)
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md`
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`
- Modify: `docs/removed-tests.md`

**Interfaces:**
- Consumes: 과제 2 – 4 의 커밋 셋, 테스트 표(판정 1 의 행과 줄인 행에서 사라진 부분).
- Produces: 판이 오른 두 플러그인, `Removed` 기록, 사라진 확인의 기록. 과제 6 · 7 은 이 커밋 뒤의 트리를 본다.

- [ ] **Step 1: 훑기 — 없어진 것을 가리키는 말이 남았는지 본다(Review Focus 4 · AC2 · AC3)**

Run:

```bash
git grep -n -e 'plain' -- plugins/quality-gates/scripts plugins/quality-gates/agents plugins/quality-gates/references plugins/quality-gates/skills plugins/quality-gates/hooks plugins/quality-gates/README.md shared/codex plugins/spec-distill/skills/epic-conductor/references/qg-review.md
git grep -n -e '질문 줄' -e '_ask_line' -e 'ASK_LINE' -- plugins/quality-gates shared tools ':!plugins/quality-gates/CHANGELOG.md'
git grep -n -e '## qg 판정 —' -e '위 형식의 이해글' -e '사유 괄호' -e '아래 안내 줄' -e '아래 줄로 라운드마다' -e '그 자리의 `\[모델 등급\]` 줄' -e '판정 줄 옆' -e '판정 줄 바로 옆' -e '끝 줄에 괄호' -e '공지 한 줄' -- plugins/quality-gates ':!plugins/quality-gates/CHANGELOG.md'
git grep -n -F -e '[모델 등급] ' -- plugins/quality-gates/skills plugins/quality-gates/README.md
git diff --stat 24115da52 HEAD -- plugins/project-init plugins/spec-distill/scripts plugins/quality-gates/scripts/render-terminal.py plugins/quality-gates/scripts/verdict.py plugins/quality-gates/scripts/publish-comment.sh shared/adjudication shared/entry
```

Expected:
- 첫 줄: `scripts/seal-worktree.sh` 의 「plain add -A」 와 `scripts/gen_files.py` 의 변수 `plain` 세 줄뿐이다(뜻이 다른 같은 낱말 — AC2 의 예외).
- 둘째 줄: 출력 없음. `plugins/spec-distill/` 의 `질문 줄:` 은 이 검색의 범위 밖이고 그대로다(AC3).
- 셋째 줄: 문서에서는 출력 없음. 테스트의 라벨이나 주석에 남았으면 새 글에 맞춰 고치고, 단언의 글자에 남았으면 그 단언이 테스트 표에 있는지 본다 — 없으면 Global Constraints 의 좁은 조건으로 가른다.
- 넷째 줄: 펜스 안의 `echo "[모델 등급] 설정을 읽지 못해 …` 줄(QP 셋 · AC 둘)뿐이다. README 에는 없다.
- 다섯째 줄: 출력 없음(AC7 · 고치지 않는 파일).

남은 것이 자리 표에 없는 걷을 문장이면 고치지 않고 멈춰 리더에게 알린다.

- [ ] **Step 2: README 의 인용 다섯을 고친다**

자리 표 3 의 새-D2(두 자리) · 새-D3 · 새-D4 · 새-D5 의 「지금」 → 「고침」 그대로다. 그 밖의 README 줄은 고치지 않는다(「시작 줄」 · 「끝 줄」 · 「두 줄」 은 이름으로 남는다). README 에 `plain` · `질문 줄` 은 원래 없다.

Run: `bash plugins/quality-gates/tests/test_readme_scope_reconcile.sh && bash plugins/quality-gates/tests/test_plain_readme.sh`
Expected: 둘 다 통과.

- [ ] **Step 3: 판을 올린다**

Run: `git fetch origin && git show origin/main:plugins/quality-gates/.claude-plugin/plugin.json | grep '"version"' && git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"'`

기본 브랜치의 판에서 quality-gates 는 다음 minor(계획을 쓴 때 19.14.0 → 19.15.0), spec-distill 은 다음 patch(13.10.0 → 13.10.1)로 두 `plugin.json` 의 `"version"` 을 고친다. 판은 이 두 파일에만 적혀 있다. 열린 PR 이 같은 번호를 쓰는지는 리더가 PR 을 열 때 다시 센다 — 결과 파일에 고른 번호와 그때의 기본 브랜치 판을 적는다.

- [ ] **Step 4: CHANGELOG 둘을 쓴다**

`plugins/quality-gates/CHANGELOG.md` 의 맨 위(머리말 다음)에 새 판 절을 더한다. 담을 것(설계 §9 — 문장은 구현자가 쓴다. 사용자가 겪는 변화로 쓴다):

- `### Removed`
  - 지적의 `plain` 칸 — 리뷰어가 더는 쉬운 문장을 따로 쓰지 않고, 지적 표 · 고칠 목록 · 결과 파일에는 리뷰어가 쓴 요약이 나온다. 옛 리뷰어가 `plain` 을 내도 지적은 버려지지 않는다.
  - 합성기 출력의 `질문 줄:` 한 줄 — 싣던 사실은 `blocking:` · `optional:` · 지적 표 · 첫 상태 줄 · `판정 degrade` 블록에 그대로 있다.
  - 판정 제목(`## qg 판정 — …`) · 완료 보고 · PR 댓글의 형식 지시 — 판정 값과 사유, 다음에 할 일, PR 댓글에 담을 내용 셋(무엇이 바뀌는지 · 전과 후 · 어떻게 확인했는지)은 그대로 알린다.
- `### Changed`
  - 멈춤 · 알림 · 질문의 고정 문장을 걷었다 — 무엇을 언제 알리고 묻는지는 같고 글자는 모델이 정한다. 빠진 검사 · 꺼 둔 기능을 알리는 줄과 스크립트가 내는 줄은 글자까지 그대로다.
  - 문서 비평(`artifact-critique`)도 같다.
- 사용자가 정한 재건이라 기다리는 기간 없이 지운다는 것(묶음 RC24).

`plugins/spec-distill/CHANGELOG.md` 의 맨 위에 새 판 절을 더한다: 머지 앞 qg 리뷰의 지적 목록이 쉬운 문장 대신 요약(`summary`)을 싣는다는 것과, codex 변환기가 `plain` 칸을 더는 옮기지 않는다는 것.

날짜는 PR 을 여는 날이다. `shared/tests/test_changelog_integrity.sh` 가 꼴을 본다.

- [ ] **Step 5: 사라진 확인을 `docs/removed-tests.md` 에 적는다(AC13)**

테스트 표에서 판정이 「1 지움」 인 행마다, 그리고 「4 줄임」 · 「2 합침」 행에서 다른 테스트로 옮겨지지 않고 사라진 부분마다 한 줄씩 `## 항목` 끝에 더한다. 줄의 꼴은 그 파일 머리에 있다:

```
- <지운 날> · <테스트 파일[ · 케이스]> · 지키던 것: <한 문장 | 못 댐> · 판정: <`docs/testing.md` 「값 대비 비용」 의 어느 줄> · 지금 지키는 것: <테스트 경로 | 없음 — 받아들임> · PR #<번호>
```

- 「지키던 것」 은 테스트 표 셋째 칸의 말을 쓴다.
- 「지금 지키는 것」 은 겹침 상대가 있으면 그 테스트의 파일 이름과 라벨, 없으면 `없음 — 받아들임(<까닭>)` 이다.
- PR 번호는 아직 없다 — `PR #<번호>` 자리에 `PR #(열면 채움)` 으로 적고 결과 파일의 「PR 을 연 뒤 할 일」 에 올린다.
- 과제 2 – 4 에서 테스트 표에 없이 좁은 조건으로 고친 확인이 있었으면 그것도 여기 적는다.

- [ ] **Step 6: 닿는 테스트를 돈다**

Run:

```bash
bash shared/tests/test_changelog_integrity.sh
bash plugins/quality-gates/tests/test_plain_readme.sh
bash plugins/quality-gates/tests/test_readme_scope_reconcile.sh
claude plugin validate plugins/quality-gates && claude plugin validate plugins/spec-distill
```

Expected: 셋 모두 통과하고 두 플러그인의 검증이 통과한다(AC14 의 검증 쪽). 판을 읽는 다른 테스트가 실패하면 그 이름을 결과 파일에 적고 멈춘다.

- [ ] **Step 7: 커밋**

```bash
git add plugins/quality-gates/README.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/removed-tests.md
git commit -m "chore(qg): 판 · CHANGELOG · README 인용 · 지운 테스트 기록

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- plugins/quality-gates/README.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/removed-tests.md
```

### Task 6: 보안 리뷰(역할 파일과 리뷰어 프롬프트)

설계 「역할 파일」 과 Verification Plan 4 의 리뷰다(AC10). **구현 담당자가** 과제 5 의 커밋 뒤, 마지막 전체 리뷰(과제 7) 앞에 한 번 부른다 — 역할 파일과 리뷰어 프롬프트의 변경은 과제 2 에서 끝나지만, 과제 3 이 같은 `SKILL.md` 의 리뷰어 dispatch 자리 곁을 고치므로 PR 에 실릴 마지막 상태를 본다. 머지 앞 qg 의 보안 리뷰어는 이 리뷰와 따로 돈다(리더가 부른다).

**Files:**
- Create(git 이 추적하지 않는 파일): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E11/impl-security-review.md`

**Interfaces:**
- Consumes: 과제 2 – 5 의 커밋, 설계 「역할 파일」 표.
- Produces: 보안 리뷰의 결과 파일 — 리더가 PR 본문에 싣는다(AC10).

- [ ] **Step 1: 볼 변경을 뽑는다**

Run:

```bash
git diff 24115da52 HEAD -- plugins/quality-gates/agents plugins/quality-gates/references/recritic-code-profile.md plugins/quality-gates/scripts/build_codex_prompt.py plugins/quality-gates/scripts/build_artifact_codex_prompt.py > "$TMPDIR/sec-review.diff"
git diff 24115da52 HEAD -- plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/artifact-critique/SKILL.md >> "$TMPDIR/sec-review.diff"
git diff --stat 24115da52 HEAD -- plugins/quality-gates/agents
```

Expected: 마지막 줄의 통계에 역할 파일 넷이 나오고, `4 files changed, 2 insertions(+), 6 deletions(-)` 다(`security-reviewer.md` · `artifact-critic.md` · `artifact-adversarial.md` 는 한 줄씩 지워지고, `code-recritic.md` 는 세 줄이 지워지고 그 가운데 둘이 한 구절이 빠진 채 다시 들어간다). 이와 다르면 멈춘다 — 표 밖의 역할 파일 문장이 바뀌었다(AC10).

- [ ] **Step 2: 보안 리뷰어를 부른다**

`quality-gates:security-reviewer` 를 하위 agent 로 띄운다. 등급은 센(strong)이다 — Global Constraints 의 모델 등급 문장대로 `model` · `effort` 칸을 싣는다. 보내는 글에 싣는 것:

1. `$TMPDIR/sec-review.diff` 의 경로와 리포 루트.
2. 설계 「역할 파일」 표 여섯 행과 그 아래 네 불릿(바뀌지 않는 것 · 남기는 `summary` 형식 · 같은 것을 시키는 네 곳 · 표 밖이면 멈춘다).
3. 물음 — 「이 변경 뒤에 리뷰어(보안 리뷰어 · 문서 비평자 · 반박자 · 재비판자 · 외부 리뷰어 · codex)의 도구 목록 · 찾을 것 · 심각도 기준 · 판정 규칙 · 인용 의무 · 신뢰하지 않는 입력의 취급 가운데 약해지거나 달라진 것이 있는가. 리뷰어 dispatch 자리(`quality-pipeline/SKILL.md` 의 Step 3 · Step 3.5, `artifact-critique/SKILL.md` 의 라운드)에서 리뷰어에게 가는 입력 · `model` · `effort` 칸 · 처분 줄이 달라졌는가. PR #509 가 더한 판정 규칙이 모두 남아 있는가.」
4. 전체 스위트 잠금 줄(Global Constraints 의 그 줄 그대로) — 리뷰어는 읽기만 하지만 보내는 글에는 싣는다.

- [ ] **Step 3: 결과를 파일에 적는다**

리뷰어가 낸 지적을 위 `impl-security-review.md` 에 그대로 적는다(지적이 없으면 「지적 없음」 과 본 범위). 막는 지적(CRITICAL · IMPORTANT)이 있으면 고치지 않고 멈춰 리더에게 알린다 — 역할 파일을 더 고치는 일은 사용자가 정한다(설계 「역할 파일」).

### Task 7: 마지막 전체 리뷰와 AC 보고

**Files:**
- Create(git 이 추적하지 않는 파일): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E11/impl-ac-report.md`
- Modify(리뷰가 미룸 · 빠짐을 냈을 때만): `docs/superpowers/specs/2026-12-24-qg-text-strip-design.md` 의 `## 미룸` 표

**Interfaces:**
- Consumes: 과제 2 – 5 의 커밋 넷, 과제 6 의 결과 파일, 설계문서 `## Acceptance Criteria`(AC1 – AC14), 이 계획의 자리 표.
- Produces: AC 마다 한 줄인 보고 파일. 머지 준비(스위트 대조 · 통합 리뷰 · 머지 앞 qg)는 리더가 이 뒤에 한다.

- [ ] **Step 1: 고른 실행 방식의 마지막 전체 리뷰를 돌린다**

리뷰에 싣는 것:

1. 설계문서 `## Acceptance Criteria` 의 AC1 – AC14 원문.
2. 이 계획의 자리 표 · 테스트 표 · Review Focus 다섯 줄.
3. 지시 — 「AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다.」
4. 지시 — 「자리 표의 지움 · 줄임 행마다 걷기 전의 글(`git show 24115da52:<파일>`)이 사용자에게 알리던 사실이 고친 파일에 실제로 있는지 본다. 견주는 것은 설계의 표나 자리 표의 「남는 알림」 이 아니라 걷기 전의 글이다 — 빠진 사실이 있는 행을 `#n` 으로 댄다(AC8). 조사 표의 「알릴 사실의 목록」 과도 대조한다.」
5. 지시 — 「`git diff 24115da52 HEAD -- plugins/quality-gates shared plugins/spec-distill/skills` 의 바뀐 문서 줄 가운데 자리 표에 행이 없는 줄을 댄다. 걸음의 차례 · 명령 · 종료 코드별 동작 · 멈추는 조건 · 고를 수 있는 갈래가 달라진 곳을 댄다(AC11). 더한 줄에 원래 문장에 없던 사실이나 모양 · 길이 · 말투를 정하는 낱말이 있으면 댄다. 걷은 문장이 없다는 것을 확인하는 새 테스트가 있으면 댄다(AC12).」
6. 지시 — 「글자가 같아야 하는 자리(AC5 · AC6 · AC7 · AC9 — Global Constraints 의 목록)를 diff 에서 하나씩 확인한다. 예외는 등급을 옮긴 알림 다섯, 리뷰어 모델 알림을 설명하는 문장의 한 구절, 낮춘 지적 질문 여섯째 규칙의 `알리는 줄:` 뿐이다.」
7. 지시 — 「설계문서 `## 있는 것 검토` 절이 고른 것(Claude Code 의 기본 응답 습관에 기댄다 · E8 과 E9 의 기준과 고치는 꼴을 쓴다 · 조사 표와 「알릴 사실의 목록」 을 쓴다 · 지적의 `summary` 칸을 쓴다)을 실제로 그렇게 했는지 답한다.」
8. 리뷰어를 하위 agent 로 띄우면 Global Constraints 의 모델 등급 문장과 스위트 잠금 줄을 보내는 글에 그대로 싣는다.

- [ ] **Step 2: 보고를 파일에 적는다**

리뷰가 낸 AC 줄 열넷을 위 `impl-ac-report.md` 에 적는다(레포 밖 — git 이 추적하지 않는다).

- AC14 의 전체 테스트 대조는 머지 준비가 돈다 — 그 줄은 「AC14: 미룸 — 전체 대조는 머지 준비가 한 번 돈다. 과제 안에서 돈 테스트: <목록> · `claude plugin validate` 통과 · 판 둘」 로 적는다.
- AC10 의 줄에는 과제 6 의 결과 파일 경로와 지적 수를 적는다.
- AC13 의 줄에는 테스트 표의 승인 날짜(과제 1 의 Step 2 가 본 기록)와, 표에 없이 좁은 조건으로 고친 확인의 목록(없으면 「없음」)을 적는다.
- 손 확인(설계 Verification Plan 6)은 머지 뒤 새 판으로 qg 를 처음 돌리는 PR 의 몫이다.

- [ ] **Step 3: 미룸 · 빠짐 · 리뷰 후속을 설계문서 `## 미룸` 표에 올린다**

미룸이나 빠짐, 리뷰가 후속으로 미룬 것이 있으면 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 행을 더하고 그 파일만 커밋한다(`docs(qg): E11 미룸 — <무엇>`). 리더 세션이 같은 파일을 고쳤을 수 있다 — 더하기 전에 `git status` 와 `git diff -- <설계문서>` 를 보고, 남의 변경이 있으면 되돌리지 않고 리더에게 알린다.

- [ ] **Step 4: 구현 대조를 돌린다**

Run: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.2.0"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-qg-text-strip-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/report/E11/impl-ac-report.md`
Expected: 경고 없이 끝난다. 경고가 나오면 고치지 않고 그 줄을 그대로 리더에게 넘긴다 — 사용자에게 보이는 것은 리더가 PR 을 열기 전에 한다.

- [ ] **Step 5: 끝 보고**

결과 파일에 적는다: 커밋 넷의 해시와 한 줄 · 돌린 테스트와 결과 · 테스트 표에 없이 고친 확인(있으면 파일 · 라벨 · 어느 조건에 맞았는지 — 리더가 PR 을 열기 전에 사용자에게 알린다) · 본 테스트 실패의 이름(없으면 「없음」) · `claude plugin validate` 결과 · 고른 판 번호와 그때의 기본 브랜치 판 · 보안 리뷰 결과 파일의 경로 · 구현 대조의 첫 줄 · PR 본문에 실을 것(승인받은 테스트 표 · 역할 파일의 여섯 문장과 보안 리뷰 결과 · 판) · PR 을 연 뒤 할 일(`docs/removed-tests.md` 의 PR 번호). PR 은 리더가 구현 대조 뒤에 연다.

## AC 대조

| AC | 과제 | 무엇으로 확인하는가 |
|---|---|---|
| AC1 | 이 계획 · 7 | 「자리 표」 와 「자리 표의 수」 — 262행을 모두 덮고 지움 · 줄임 행마다 남는 알림이나 「모양뿐」 이 있다 |
| AC2 | 2 · 5 | 과제 2 의 Step 5 검색과 Step 6 의 합성기 대조, 과제 5 의 Step 1 훑기 |
| AC3 | 2 · 5 | 과제 2 의 Step 6(`질문 줄:` 이 사라지고 나머지 줄이 같다), 과제 5 의 Step 1(spec-distill 의 `질문 줄:` 은 그대로) |
| AC4 | 3 · 7 | 자리 표 2 의 #198 · #235 – #237, 과제 7 의 리뷰 |
| AC5 | 3 · 7 | 자리 표 2 의 #205 – #210 · #215, 과제 3 의 Step 7, 과제 7 의 리뷰 |
| AC6 | 3 · 7 | 자리 표 2 의 #238 · #244 · #245 · 새-B1, 과제 3 의 Step 7, 과제 7 의 리뷰 |
| AC7 | 3 · 4 · 5 · 7 | 자리 표 3 · 4, 과제 5 의 Step 1(`plugins/project-init/` 에 바뀐 파일이 없다), 과제 7 의 리뷰 |
| AC8 | 7 | 과제 7 의 리뷰 — 지움 · 줄임 행마다 걷기 전의 글과 견준다 |
| AC9 | 3 · 4 · 7 | 과제 3 의 Step 7, 자리 표의 「남기는 행」, 과제 7 의 리뷰 |
| AC10 | 1 · 2 · 6 · 7 | 과제 1 의 Step 2(표의 승인), 과제 2 의 Step 5(여섯 문장뿐), 과제 6(보안 리뷰와 그 결과 파일) |
| AC11 | 3 · 7 | 과제 7 의 리뷰 — 바뀐 줄마다 자리 표의 행이 있고 차례 · 명령 · 종료 코드 · 멈춤 · 갈래가 그대로다 |
| AC12 | 7 | 과제 7 의 리뷰 — 새 모양 문장과 부재를 확인하는 새 테스트가 없다 |
| AC13 | 1 · 5 · 7 | 과제 1 의 Step 2(테스트 표의 승인이 지우는 커밋보다 먼저다), 과제 5 의 Step 5(`docs/removed-tests.md`), 과제 7 의 보고 |
| AC14 | 5 · 7 · 머지 준비 | 과제 5 의 Step 3 · 4 · 6(판 · CHANGELOG · `claude plugin validate`). 전체 테스트 대조는 머지 준비가 한 번 돈다 |

설계 Verification Plan 과의 대응: 1(합성기 대조) = 과제 2 의 Step 1 · 6, 2(글자 확인) = 과제 3 의 Step 7 · 과제 5 의 Step 1 · 과제 7, 3(바뀐 줄 대 자리 표) = 과제 7, 4(보안 리뷰) = 과제 6, 5(테스트) = 과제마다의 「닿는 테스트」 와 머지 준비의 전체 대조, 6(손 확인) = 머지 뒤(이 계획 밖).

## 끝의 물음

자리 표에서 스스로 가르지 못한 행은 없다(다섯 줄로 가르지 못했거나 알리는 내용을 빼는 편이 나아 보인 자리 0건). 물음은 테스트 쪽 하나다.

1. **줄 번호 차례를 보는 확인을 지워도 되는가.** `test_synthesize_ask_line.sh` 78행(「전제: 표의 첫 행이 a.py:2 다」)은 심각도와 파일이 같은 지적 가운데 줄 번호가 앞선 것이 표에서 먼저인지 본다. `질문 줄:` 확인의 전제로 있던 것이라 그 파일과 함께 지워지는데, 같은 것을 보는 다른 확인이 없다(심각도 차례와 파일 차례를 보는 확인은 있다). 테스트 표는 「1 지움」 으로 적었다. 남기려면 그 확인과 준비물(지적 넷)을 `test_synthesize_findings.sh` 로 옮긴다 — **답(2026-12-24): 옮긴다.** 리더가 정해 테스트 표 승인 질문에서 알렸고 표의 그 행을 고쳤다.

### 설계에 없던 결정

계획을 쓰며 정한 것이다. 검토에서 다르게 정하면 그 자리의 행 · 걸음을 고친다.

1. **「끝 줄」 은 이름으로 남긴다.** 리뷰어가 모두 돌아온 뒤의 알림에서 꼴(예시 블록 · 사유 괄호)만 걷고 이름은 그대로 둔다. 다른 문장들과 README 가 그 이름으로 가리켜, 이름을 바꾸면 고칠 자리와 깨지는 확인이 늘어난다(자리 표 1 의 #173 · #180 · 새-A2 – 새-A6).
2. **보안 리뷰는 구현 담당자가 과제 5 뒤 · 마지막 전체 리뷰 앞에 한 번 부른다(과제 6).** `quality-gates:security-reviewer` 를 센 등급의 하위 agent 로 띄워 역할 파일 넷 · 재비판 프로필 · codex 프롬프트 둘 · `SKILL.md` 둘의 diff 를 보이고, 결과를 파일로 남겨 리더가 PR 본문에 싣는다. 막는 지적이 나오면 고치지 않고 멈춰 묻는다. 머지 앞 qg 의 보안 리뷰어와는 따로다.
3. **커밋은 넷이다.** 사용자가 정한 셋(`plain` · `질문 줄:` → `quality-pipeline` 본문과 참고 문서 → 문서 비평) 뒤에 판 · CHANGELOG · README 인용 · `docs/removed-tests.md` 의 커밋 하나가 붙는다.
4. **커밋 1 에서 `artifact-critique` 는 `plain` 구절만 바꾼다.** #129 는 끝 꼴로, #122 는 괄호만 「(`summary` 를 보인다)」 로 바꾸고, 그 문장의 나머지는 과제 4(커밋 3)가 고친다 — 커밋 1 을 `plain` 만의 커밋으로 두려는 것이다.
5. **설계 Files to Modify 에 없는 파일 하나를 고친다:** `plugins/quality-gates/tests/e2e-scenarios.md` 의 한 줄(새-M3). 사람이 읽는 손 확인 시나리오가 걷은 고정 문장을 인용한다.
6. **README 는 다섯 자리를 고친다(새-D2 – 새-D5).** 설계 §9 가 예로 든 리뷰 범위 알림 말고도 걷은 고정 문장을 글자로 인용한 자리가 셋 더 있었다. 모두 「무엇을 알리는지」 로 바꾼다.
7. **CHANGELOG 에 `Changed` 절도 쓴다.** 설계 §9 는 `Removed` 만 들었다. 멈춤 · 알림 · 질문의 고정 문장을 걷은 것은 없어진 기능이 아니라 글자가 달라지는 것이라 `Changed` 에 적는다(문장은 구현자가 쓴다).
8. **테스트 표가 설계의 어림 판정과 다른 곳** — 「테스트 표」 의 「설계의 어림 판정과 달라진 곳」 에 모았다. 요지: `test_plain_field_path.sh` 에서 설계가 든 셋 말고 넷을 더 남기고, 판정 꼬리의 차례 확인 하나를 다른 테스트로 옮기고, 설계의 표에 없던 테스트 파일 열을 더했다.
9. **과제 안에서 돌릴 테스트를 목록으로 고정했다(부록 B).** 이 계획이 고치는 파일을 읽는 테스트 165개를 과제별로 표시했다. 전체 스위트는 머지 준비가 한 번 돈다.
10. **합성기 대조는 부록 A 의 일회용 스크립트로 한다.** 커밋하지 않는다(설계 Verification Plan 1 — 「한 번 쓰고 버리는 확인」).

## 부록 A — 합성기 대조 스크립트

과제 2 의 Step 1 · Step 6 이 쓴다. `$TMPDIR/syn_capture.py` 로 저장하고 커밋하지 않는다. 고치기 전과 뒤에 같은 입력을 넣어 길마다의 출력을 `<결과 폴더>/<with|without>/<길>/*.out` 에 남긴다(상대 경로로 돌려 앞뒤 출력의 글자가 같다).

```python
#!/usr/bin/env python3
"""합성기 전후 대조(설계 Verification Plan 1) — 한 번 쓰고 버린다. 커밋하지 않는다.

쓰기: python3 syn_capture.py <레포 루트> <결과 폴더>
`plain` 이 있는 입력(with)과 없는 입력(without)을 네 길(코드 · codex · 재비판이 더한 지적 · 비코드)로
지나게 하고, 길마다의 출력을 <결과 폴더>/<with|without>/<길>.out 에 남긴다.
"""
import json
import pathlib
import subprocess
import sys

import yaml  # 합성기가 이미 쓰는 패키지다

ROOT = pathlib.Path(sys.argv[1]).resolve()
OUT = pathlib.Path(sys.argv[2]).resolve()
QG = ROOT / "plugins" / "quality-gates" / "scripts"
SYNTH = str(QG / "synthesize_findings.py")
ART = str(QG / "synthesize_artifact_findings.py")
ACX = str(QG / "extract_codex_artifact_yaml.py")
CONV = str(ROOT / "shared" / "codex" / "codex_findings_to_yaml.py")
ENV = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin"}


def run(d, args, stdin=None, name=None):
    r = subprocess.run(["python3"] + args, cwd=str(d), input=stdin, capture_output=True, text=True, env=ENV)
    text = r.stdout + "\n[rc %d]\n" % r.returncode
    if name:
        (d / (name + ".out")).write_text(text, encoding="utf-8")
    return r.stdout


def plain(variant, sentence):
    return ', plain: "%s"' % sentence if variant == "with" else ""


def reply(d, block):
    (d / "reply.txt").write_text("재비판을 마쳤습니다.\n\n```qg-recritic\n" + block + "\n```\n", encoding="utf-8")


def code_path(d, tag, findings, block):
    (d / "findings.yaml").write_text(findings, encoding="utf-8")
    run(d, [SYNTH, "prepare", "--findings", "findings.yaml", "--out-findings", "rf.yaml", "--out-map", "map.json"])
    (d / (tag + "-anonymized.out")).write_text((d / "rf.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    reply(d, block)
    (d / "angles.txt").write_text("security: filled\nadjudication: filled\ndifferent-premise: filled\n", encoding="utf-8")
    run(d, [SYNTH, "--findings", "findings.yaml", "--recritic", "reply.txt", "--recritic-map", "map.json",
            "--pre-merge-out", "pre-merge.yaml", "--emit-verdict", "--angles", "angles.txt", "--verdict-args"], name=tag)
    pm = d / "pre-merge.yaml"
    if pm.exists():
        (d / (tag + "-pre-merge.out")).write_text(pm.read_text(encoding="utf-8"), encoding="utf-8")


for variant in ("with", "without"):
    base = OUT / variant
    # 1 코드 길 — 보안 리뷰어 · 외부 리뷰어의 지적 셋(하나는 재비판이 낮춘다)
    d = base / "code"; d.mkdir(parents=True, exist_ok=True)
    code_path(d, "code",
              '- {agent: security-reviewer, file: app.py, line: 3, severity: CRITICAL, summary: "SQL 문자열 결합"%s, proposed_fix: "바인딩"}\n'
              '- {agent: code-reviewer, file: lib.py, line: 7, severity: IMPORTANT, summary: "예외를 삼킨다"%s, proposed_fix: "다시 던진다"}\n'
              '- {agent: code-reviewer, file: k.py, line: 9, severity: IMPORTANT, summary: "캐시 키를 검증하지 않는다"%s, proposed_fix: "검증"}\n'
              % (plain(variant, "입력값이 그대로 데이터베이스 명령에 들어간다"), plain(variant, "실패를 숨긴다"),
                 plain(variant, "캐시가 틀린 값을 낼 수 있다")),
              'verdicts:\n  - {f: f1, verdict: confirm}\n  - {f: f2, verdict: confirm}\n'
              '  - {f: f3, verdict: lower, evidence: "의도 출처는 캐시 무효화만 요구한다"}')
    # 2 codex 길 — codex JSONL → 변환기 → 합성기
    d = base / "codex"; d.mkdir(parents=True, exist_ok=True)
    f = {"file": "x.py", "line": 2, "severity": "IMPORTANT", "summary": "경계 검사 누락", "proposed_fix": "검사 추가"}
    g = {"file": "y.py", "line": 5, "severity": "IMPORTANT", "summary": "목록칸", "proposed_fix": "f"}
    if variant == "with":
        f["plain"] = "길이를 확인하지 않아 범위를 넘어 읽는다"
        g["plain"] = ["x", "y"]
    text = "```json\n" + json.dumps({"findings": [f, g]}, ensure_ascii=False) + "\n```"
    jsonl = json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": text}}, ensure_ascii=False) + "\n"
    conv = run(d, [CONV], stdin=jsonl, name="codex-converted")
    fs = yaml.safe_load(conv)["findings"]
    for x in fs:
        x["agent"] = "codex-reviewer"
    code_path(d, "codex", yaml.safe_dump(fs, allow_unicode=True),
              "verdicts:\n  - {f: f1, verdict: confirm}\n  - {f: f2, verdict: confirm}")
    # 3 재비판이 더한 지적
    d = base / "added"; d.mkdir(parents=True, exist_ok=True)
    extra = '\n    plain: "사용자가 준 경로로 다른 폴더의 파일을 읽을 수 있다"' if variant == "with" else ""
    code_path(d, "added", "[]\n",
              'verdicts: []\nadded:\n  - file: lib.py\n    line: 4\n    severity: CRITICAL\n    summary: "놓친 경로 탐색"%s\n'
              '    proposed_fix: "정규화 후 비교"' % extra)
    # 4 비코드 길 — 비평자의 지적과 codex 가 낸 지적을 key → synth 로
    d = base / "artifact"; d.mkdir(parents=True, exist_ok=True)
    (d / "critic.yaml").write_text(
        'findings:\n  - {agent: artifact-critic, category: logic, target_anchor: "#s1", severity: CRITICAL, summary: "gap A"%s, proposed_fix: "fix A"}\n'
        % plain(variant, "이 절은 앞 절과 반대로 말한다"), encoding="utf-8")
    text = ('```yaml\nfindings:\n  - {category: logic, target_anchor: "#x", severity: IMPORTANT, summary: "x 절이 비었다"%s, proposed_fix: "채운다"}\n```'
            % plain(variant, "이 절에는 내용이 없다"))
    jsonl = json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": text}}, ensure_ascii=False) + "\n"
    (d / "acx.yaml").write_text(run(d, [ACX], stdin=jsonl, name="artifact-codex-extracted"), encoding="utf-8")
    merged = run(d, [ART, "--phase", "key", "--findings", "critic.yaml", "--findings", "acx.yaml"], name="artifact-key")
    (d / "merged.yaml").write_text(merged, encoding="utf-8")
    keys = [x["dedup_key"] for x in yaml.safe_load(merged)["findings"]]
    # 첫 지적은 확정, 둘째는 판정하지 않는다(판정 못 한 지적의 길)
    (d / "adv.yaml").write_text('verdicts:\n  - {finding_key: "%s", verdict: confirm, evidence: real}\n' % keys[0], encoding="utf-8")
    run(d, [ART, "--phase", "synth", "--findings", "merged.yaml", "--adversarial", "adv.yaml"], name="artifact-synth")
print("끝:", OUT)
```

## 부록 B — 닿는 테스트의 목록과 돌리는 스크립트

과제 2 · 3 · 4 의 「닿는 테스트를 돈다」 걸음이 쓴다. 전체 스위트가 아니다 — 이 계획이 고치는 파일을 읽는 테스트 165개이고, 줄 앞의 숫자는 그 테스트를 돌릴 과제다(파일 이름으로 읽는 테스트는 그 파일을 고치는 과제에, 글롭으로 여러 문서를 훑는 테스트는 세 과제 모두에 표시했다). 테스트 표가 지운 파일은 건너뛴다.

아래를 `$TMPDIR/run_tests.sh` 로 저장한다:

```bash
#!/bin/bash
# run_tests.sh <과제 번호> <목록 파일> — 목록에서 그 과제에 표시된 테스트를 리포 루트에서 돌려 실패만 보인다.
n="$1"; fail=0; ran=0
while read -r tags t; do
  case "$tags" in *"$n"*) ;; *) continue ;; esac
  [ -f "$t" ] || continue
  case "$t" in
    *.sh) bash "$t" > "$TMPDIR/e11-out.txt" 2>&1 ;;
    *.py) PYTHONDONTWRITEBYTECODE=1 python3 -m unittest "$t" > "$TMPDIR/e11-out.txt" 2>&1 ;;
  esac
  rc=$?; ran=$((ran + 1))
  if [ "$rc" -ne 0 ]; then
    fail=$((fail + 1)); echo "실패(rc $rc) $t"
    grep -E '✗|^FAIL|^ERROR' "$TMPDIR/e11-out.txt" | head -20
  fi
done < "$2"
echo "돌린 테스트: $ran"
echo "실패한 테스트: $fail"
```

아래를 `$TMPDIR/e11-tests.txt` 로 저장한다:

```text
234 plugins/quality-gates/tests/harness/test_skill_orchestration_behavior.sh
3   plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py
234 plugins/quality-gates/tests/test_agent_color.sh
234 plugins/quality-gates/tests/test_agent_frontmatter_keys.sh
2   plugins/quality-gates/tests/test_agent_model_mutation.sh
234 plugins/quality-gates/tests/test_agent_model_unpinned_sweep.sh
2   plugins/quality-gates/tests/test_angle_coverage.sh
2   plugins/quality-gates/tests/test_artifact_adversarial_frontmatter.sh
24  plugins/quality-gates/tests/test_artifact_codex_reviewer.sh
2   plugins/quality-gates/tests/test_artifact_critic_frontmatter.sh
2   plugins/quality-gates/tests/test_artifact_critique_truths.sh
234 plugins/quality-gates/tests/test_artifact_slots.sh
2   plugins/quality-gates/tests/test_build_codex_prompt.sh
2   plugins/quality-gates/tests/test_code_recritic_frontmatter.sh
3   plugins/quality-gates/tests/test_codex_backward_compat.sh
2   plugins/quality-gates/tests/test_codex_copies_agree.sh
23  plugins/quality-gates/tests/test_codex_dispatch_invariant.sh
2   plugins/quality-gates/tests/test_codex_exit_meta.sh
34  plugins/quality-gates/tests/test_codex_gate_observation.sh
234 plugins/quality-gates/tests/test_codex_profile_arg.sh
2   plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh
23  plugins/quality-gates/tests/test_codex_result_banner.sh
3   plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh
2   plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh
3   plugins/quality-gates/tests/test_compute_test_scope_candidates.sh
24  plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh
23  plugins/quality-gates/tests/test_detector_failure_e2e.sh
3   plugins/quality-gates/tests/test_differential_procedure.sh
234 plugins/quality-gates/tests/test_discover_spec.sh
234 plugins/quality-gates/tests/test_doc_paths.py
3   plugins/quality-gates/tests/test_e2e_docs.sh
34  plugins/quality-gates/tests/test_entry_safety_e1_e6.sh
2   plugins/quality-gates/tests/test_findings_parser.sh
3   plugins/quality-gates/tests/test_fix_list_split.sh
234 plugins/quality-gates/tests/test_gate_era_prose_absent.sh
3   plugins/quality-gates/tests/test_git_derived_scope.sh
234 plugins/quality-gates/tests/test_governance_no_capability_caps.sh
2   plugins/quality-gates/tests/test_guards_declaration_mapping.sh
3   plugins/quality-gates/tests/test_heredoc_nonce.sh
2   plugins/quality-gates/tests/test_law2_prose.sh
23  plugins/quality-gates/tests/test_lowered_gate_wiring.sh
3   plugins/quality-gates/tests/test_no_secret_prompts.py
23  plugins/quality-gates/tests/test_one_pipeline_surface.sh
23  plugins/quality-gates/tests/test_pipeline_verdict_wiring.sh
23  plugins/quality-gates/tests/test_plain_field_path.sh
34  plugins/quality-gates/tests/test_plain_qg_templates.sh
23  plugins/quality-gates/tests/test_plain_synth_output.sh
3   plugins/quality-gates/tests/test_precheck_retired.sh
3   plugins/quality-gates/tests/test_publish_pipeline_wiring.sh
3   plugins/quality-gates/tests/test_publish_surface_removed.sh
34  plugins/quality-gates/tests/test_qg_critique_routing.sh
234 plugins/quality-gates/tests/test_qg_false_clean_floor.sh
34  plugins/quality-gates/tests/test_qg_gc.py
3   plugins/quality-gates/tests/test_range_wiring.sh
2   plugins/quality-gates/tests/test_recritic_code_profile.sh
3   plugins/quality-gates/tests/test_removed_plan_arg.sh
3   plugins/quality-gates/tests/test_render_terminal.sh
3   plugins/quality-gates/tests/test_review_batches.py
234 plugins/quality-gates/tests/test_review_criteria.sh
3   plugins/quality-gates/tests/test_review_diff.sh
23  plugins/quality-gates/tests/test_review_scope_composition.sh
3   plugins/quality-gates/tests/test_run_tmp_cleanup.sh
2   plugins/quality-gates/tests/test_scope_tuple.sh
2   plugins/quality-gates/tests/test_security_reviewer_behavior.py
23  plugins/quality-gates/tests/test_security_reviewer_persona.sh
4   plugins/quality-gates/tests/test_session_progress.py
4   plugins/quality-gates/tests/test_setup_qg.sh
3   plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh
3   plugins/quality-gates/tests/test_skill_codex_skip_prose.sh
23  plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh
3   plugins/quality-gates/tests/test_skill_orchestration.sh
3   plugins/quality-gates/tests/test_skill_run_contract.sh
234 plugins/quality-gates/tests/test_slot_files.sh
2   plugins/quality-gates/tests/test_synthesize_artifact_findings.sh
2   plugins/quality-gates/tests/test_synthesize_ask_line.sh
2   plugins/quality-gates/tests/test_synthesize_disposition.sh
2   plugins/quality-gates/tests/test_synthesize_findings.sh
2   plugins/quality-gates/tests/test_synthesize_findings_adjudication.py
2   plugins/quality-gates/tests/test_synthesize_lowered.py
23  plugins/quality-gates/tests/test_synthesize_pre_merge.py
2   plugins/quality-gates/tests/test_synthesize_promoted_findings.sh
2   plugins/quality-gates/tests/test_synthesize_recritic.sh
23  plugins/quality-gates/tests/test_synthesize_recritic_slots.py
3   plugins/quality-gates/tests/test_topic_scope_wiring.sh
2   plugins/quality-gates/tests/test_utf8_explicit.py
23  plugins/quality-gates/tests/test_v_requirements.sh
23  plugins/quality-gates/tests/test_verdict_no_reread.sh
23  plugins/quality-gates/tests/test_verdict_vocabulary.sh
2   plugins/quality-gates/tests/test_worktree.sh
2   plugins/spec-distill/tests/test_codex_findings_to_yaml.py
2   plugins/spec-distill/tests/test_conducting_loop.sh
2   plugins/spec-distill/tests/test_conducting_reference.sh
234 plugins/spec-distill/tests/test_gh_repo.sh
234 plugins/spec-distill/tests/test_gh_single_door.sh
234 plugins/spec-distill/tests/test_intent_layers_release.sh
234 plugins/spec-distill/tests/test_ledger_sweep.py
234 plugins/spec-distill/tests/test_merge_check.sh
2   plugins/spec-distill/tests/test_model_routing_docs.py
234 plugins/spec-distill/tests/test_model_tier.py
234 plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh
234 plugins/spec-distill/tests/test_plugin_tag.py
2   plugins/spec-distill/tests/test_qg_review_readable.sh
23  plugins/spec-distill/tests/test_qg_review_reference.sh
2   plugins/spec-distill/tests/test_qg_review_state.py
23  plugins/spec-distill/tests/test_qg_review_state_locks.sh
234 plugins/spec-distill/tests/test_qg_review_state_sweep.py
2   plugins/spec-distill/tests/test_qg_review_state_walk.py
234 plugins/spec-distill/tests/test_repo_defaults.py
2   plugins/spec-distill/tests/test_repo_literals.sh
234 plugins/spec-distill/tests/test_review_hook_removed.py
234 plugins/spec-distill/tests/test_reviewing_brief_residue.sh
234 plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh
234 plugins/spec-distill/tests/test_reviewing_spec_residue.sh
23  plugins/spec-distill/tests/test_stage_words.sh
234 plugins/spec-distill/tests/test_stale_terms.sh
234 plugins/spec-distill/tests/test_suite_lock.py
2   plugins/spec-distill/tests/test_superpowers_presence.sh
234 plugins/spec-distill/tests/test_team_docs.py
234 plugins/spec-distill/tests/test_team_layout.py
3   plugins/spec-distill/tests/test_walk_next.sh
3   plugins/spec-distill/tests/test_walk_table.py
234 plugins/spec-distill/tests/test_web_kill_switch.sh
234 plugins/spec-distill/tests/test_workspace_invariance.sh
2   plugins/spec-distill/tests/test_yaml_scalar_single_definition.py
234 shared/tests/adopter_derivation.sh
234 shared/tests/presence_corpus.sh
2   shared/tests/test_adjudication_wiring.sh
234 shared/tests/test_agent_input_slots.sh
3   shared/tests/test_charter_citations.sh
234 shared/tests/test_conducting_lock_targets.sh
23  shared/tests/test_copy_of_contract.sh
34  shared/tests/test_cost_disclosure.sh
24  shared/tests/test_dispatch_disposition.sh
234 shared/tests/test_dispatch_name_defined.sh
234 shared/tests/test_docreview_advice.sh
234 shared/tests/test_docreview_advice_procedure.sh
234 shared/tests/test_docreview_agents.sh
234 shared/tests/test_docreview_ask.sh
2   shared/tests/test_docreview_codex.sh
2   shared/tests/test_docreview_copy_set.sh
234 shared/tests/test_docreview_gate_plain.sh
234 shared/tests/test_docreview_layer1_wiring.sh
234 shared/tests/test_docreview_procedure_paths.sh
234 shared/tests/test_docreview_profile_schema.sh
234 shared/tests/test_docreview_profiles.sh
234 shared/tests/test_docreview_round_gate_split.sh
34  shared/tests/test_entry_dep_needs.sh
234 shared/tests/test_inline_python_isolated.sh
34  shared/tests/test_invocation_surface.sh
234 shared/tests/test_model_tier_sites.sh
234 shared/tests/test_no_new_duplication.sh
2   shared/tests/test_nofollow_write.sh
3   shared/tests/test_plugin_root_no_cwd_fallback.sh
234 shared/tests/test_presence_corpus_behavior.sh
234 shared/tests/test_skill_body_no_positional_tokens.sh
34  shared/tests/test_skill_cost_class_place.sh
23  shared/tests/test_skill_reference_pointers.sh
234 shared/tests/test_switch_tables.sh
234 shared/tests/test_variant_of_contract.sh
3   shared/tests/test_window_phrases.sh
234 shared/tests/test_writer_trust_notice.sh
234 shared/tests/variant_of.py
234 tools/compaction-check/test_compaction_check.py
3   tools/plain-language/test_measure_output.py
3   tools/plain-language/test_measure_questions.py
```
