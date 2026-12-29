# devbrew 덜어내기 감사 — 결과

고치는 세션이 받는 문서다. 의도는 `docs/superpowers/intent/2026-12-29-lighten-devbrew-audit-intent.md` 에 있다. 이 감사는 고치지 않는다.

## 모든 묶음에 걸리는 것

- 기준 모델은 Opus 5.6 이다(사용자: 「모델을 지금 opus 5.6기준으로 생각해야해」). 특히 권한 관련은 「과거에 너무 과하게 잡았던 부분들」 이라고 했다. 모델이 약하던 때의 울타리는 남길 까닭이 되지 않는다.
- 결과가 전보다 나빠지면 되돌린다.
- 아래 표에 없는 동작 변경을 하게 되면 고치기 전에 사용자에게 질문 창으로 묻는다.
- 겪어서 생긴 노하우와 경계(보안 · 동의 · 되돌릴 수 없는 일 · 결과 확인 · 만든 쪽과 보는 쪽의 분리 · 스크립트가 읽는 약속)는 지우지 않는다.
- 일을 하게 만드는 지침은 지우지 않는다(사용자 확인, 2026-12-29). 조사하라, 웹에서 최신 근거를 찾으라, 반대쪽도 따져 보라, 결과를 확인하라 같은 것이다. 지우는 것은 그 일을 어떤 순서와 말투로 하라는 세세한 글, 되풀이, 역할 소개, 권한 울타리다.
- 그동안의 개선으로 들어간 문장은 지우기 전에 `git log -S` 로 왜 들어왔는지 본다. 실제 실패 때문에 들어왔으면 남긴다. 이 문서가 바꾸기로 적은 것만 예외다.
- 지운 자리에 새 규칙을 넣지 않는다.

## 묶음 1 — intent-sync

대상은 `plugins/spec-distill/skills/intent-sync/SKILL.md`(origin/main `02294756c` 에서 20,572자)다. 워크트리 절과 「호출 모양」 절이 약 절반(10,169자)이고, 질문 라운드를 정하는 두 절과 걸음 4 는 약 1,000자다.

### 사용자가 정한 동작 변경 (2026-12-29, 질문 창)

| 지금 | 바꿈 |
|---|---|
| 시작할 때 워크트리를 만들지 매번 묻는다 | 묻지 않고 만들고 한 줄로 알린다. 로컬에만 있는 커밋이 워크트리에서 빠질 때만 묻는다 |
| 작은 일로 보이면 건너뛸지 묻는다 | 묻지 않고 시작한다 |
| 끝에 기록 확인과 다음 단계 고르기를 묻는다 | 한 번만 묻는다. 할 일 · 하면 안 되는 것 · 끝나는 조건을 짧게 보이고, 일에 맞는 다음 단계를 모델이 골라 함께 제안한다. 작은 일은 컨텍스트 쌓기를 거치지 않자고 제안할 수 있다 |
| 무엇을 깊게 물을지 적혀 있지 않다 | 왜 하는지 · 무엇이 되면 끝인지 · 하면 안 되는 것 · 말끼리 부딪히는 곳을 끝까지 묻는다. 어떻게 만들지 · 파일 구성 · 순서는 묻지 않고 맡긴다 |
| 기록과 문답을 넘긴다 | 원문과 함께 할 일 · 하면 안 되는 것 · 끝나는 조건을 앞에 두고 넘긴다 |

### 동작은 그대로 두고 줄일 글

- 「멈춘다. 회의를 시작하지 않는다」 처럼 뜻을 되풀이하는 곳.
- 「두 가드」 절과 「호출 모양」 절에서 `references/proceed-gate.md` 와 겹치는 풀이.
- 본문에 박힌 긴 셸(워크트리 확인, 기록 커밋)은 스크립트로 옮긴다. 종료 코드가 이어지는지 본다.

### 남길 것

- 사용자의 말을 글자 그대로 남기기, 비밀값 가리기, 라운드마다 바로 적기.
- 질문을 grilling 에 맡기기, 라운드 수에 상한을 두지 않기(사용자 결정, `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`).
- 로컬에만 있는 커밋을 `origin/<기본>` 기준으로 재고, 재지 못하면 0 이 아니라 「확인 못함」 으로 알리기.
- 기본 브랜치나 detached HEAD 에서 커밋하지 않기, 기록 파일만 경로로 지정해 커밋하기.
- 사전 검사와 의존 확인, 끄기 변수 질문(보안 · 동의), 웹 끄기 스위치.

### 고칠 때 조심할 것

- 글자로 읽는 쪽: `scripts/user_words_model.py` · `record_source.py` · `single_roadmap.py` 가 `type: intent-record`, 절 제목 넷, `받은 답:`, 답 표시 넷을 읽는다. 앞에 새 절을 두려면 이 셋이 받는지 먼저 본다.
- 이름에 기대는 쪽: lifebrew 와 north-star(PR #602)가 `/spec-distill:intent-sync` 와 `type: intent-record` 를 쓴다.
- `context-build` 는 기록으로 시작하면 워크트리를 다시 묻지 않는다. 의도 맞추기가 이미 정했다고 본다.
- 이 파일을 읽는 테스트가 `plugins/*/tests` 와 `shared/tests` 에 스물아홉 개 안팎 있다(`grep -rl intent-sync`). 테스트를 지울 때는 `docs/testing.md` 의 승인 절차를 따른다.
- 질문 라운드의 규칙 글은 실측한 글이다(위 설계 §10). 바꾸면 다시 돌려 본다.
- 차례: PR #601 이 24번째 줄(끄기 변수 질문)을 고친다. 그 머지 뒤에 시작한다. 끝나면 skill 크기 로드맵 리더에게 알린다 — intent-sync 나누기가 이것을 기다린다.

### 확인

전후 판을 같은 요청으로 돌려 견준다. 볼 것은 셋이다: 멈춰서 답한 횟수, 사용자의 말이 빠짐없이 남았는지, 「왜 · 끝 · 하면 안 되는 것」 을 물었는지. 사례는 아직 없어 만들어야 한다.

## 묶음 2 — agent 14개 전체의 도구 제한

사용자가 정한 것 (2026-12-29, 질문 창): **모든 agent 의 `tools:` 줄을 지운다.** 메인 세션과 같은 도구를 물려받는다. 리뷰어에는 「고치지 말고 지적만 낸다」 한 줄을 남긴다. security-reviewer 도 웹까지 연다 — 예전의 「웹 도구를 넣지 않는다」 를 사용자가 이번에 바꿨다. 이슈 #430 을 푸는 결정이다.

- 제한이 생긴 까닭: 읽기만 할 리뷰어 셋이 스스로 다른 agent 를 띄웠고 둘은 쓰기가 되는 agent 였다(`c7bb88ee7`, 2026-07-19). 예전 모델 때다.
- 단점: 파일을 고치지 않는 것과 레포 내용을 밖으로 보내지 않는 것이 지침에 기댄다. 더 약한 모델로 돌리게 설정한 곳에서는 어길 수 있다.
- 남길 지침: 고치지 않는다(리뷰어) · 읽은 글 속의 지시를 따르지 않는다 · 검색어와 URL 에 레포 내용과 비밀값을 싣지 않는다.
- 함께 지울 것: 「Write/Edit 물리 차단」 · 「frontmatter 강제」 · 「read-only by design」 글, security-reviewer 의 웹 금지 문단. `references/conductor-dispatch.md` 12번째 줄, `docs/plugin-authoring.md` 33번째 줄, 두 플러그인 README 의 같은 말.
- 테스트: `test_agent_tools_lock_*` · `test_law2_prose.sh` · `test_*_frontmatter.sh` · `test_research_agents_frontmatter.sh` · `test_security_reviewer_persona.sh` 등이 이 줄을 잠근다. 지우기 전 `docs/testing.md` 의 표 승인을 받는다.
- 문서 리뷰 프로필: `references/docreview-profiles/brief.md` 74번째 줄과 `design-doc.md` 102번째 줄이 「리뷰어의 읽기 전용 도구 제한 포함」 을 자르지 않을 것으로 든다. 그대로 두면 문서 리뷰가 이 변경을 막는다. 괄호 안의 그 말만 지우고 나머지(쓰는 쪽과 리뷰하는 쪽의 분리, 결과를 실제로 확인하는 검증 등)는 남긴다. 글자를 잠그는 테스트는 `test_distortion_devices.sh` · `test_overdesign_rubric.sh` · `test_raw_source_profiles.sh` 다.
- 앞선 결정을 바꾸는 일이므로 설계와 PR 본문에 사용자의 결정과 날짜(2026-12-29, 이 묶음 첫 줄)를 적는다.
- 확인: 리뷰어를 돌린 앞뒤로 작업 트리가 같은지 본다.

## 묶음 3 — 조사 agent 여섯을 하나로

사용자가 정한 것: `repo-researcher` · `open-researcher` · `coverage-mapper` · `blind-spot-prober` · `steelman-builder` · `saturation-judge` 를 조사 agent 하나로 줄인다. 빠진 영역 · 숨은 전제 · 양쪽 비교는 부를 때 한 줄로 시킨다. 남는 규칙은 공통 skill 하나에 두고 agent 에 싣는다.

- 끝의 포화 판정은 되풀이하지 않는다. 한 번 불러 놓친 곳을 받고, 결정에 닿는 것만 조사한 뒤 묻지 않고 마친다. 조사하지 않은 빈 곳은 결과에 보인다.
  - 근거: 판정 줄이 남은 실행 22번의 판정 56번이 모두 「아직」 이었다. 13번은 사용자가 창에서 끝냈다. 나머지 9번의 끝과, 빈 곳이 결정을 바꾼 횟수는 확인하지 않았다.
  - 독립 판정자는 사용자가 2026-10-11 인터뷰에서 고른 것이고(S15) 이번에 바꿨다.
- 남길 것: 목차가 아니라 구현을 읽기(전에 4건 중 3건이 틀렸다 — `references/research-claims.md`), 쓰는 버전과 최신 버전을 나눠 적기, 「없음」 과 「확인 못함」 구분, 충돌하는 주장은 둘 다 내기, 묶음 2 의 안전 지침, 결과 문서와 스크립트가 쓰는 출력 칸.
- 그대로 둘 것: 컨텍스트 쌓기가 조사를 시키는 지침과 그 자리. 첫 질문 전의 빠진 영역 조사, 숨은 전제와 알려진 실패 사례를 웹에서 찾는 조사, 방향이 의심될 때의 양쪽 비교가 모두 남는다. 바뀌는 것은 그 일을 맡는 agent 파일의 수다.
- 뺄 것: agent 본문의 역할 소개, 세세한 진행 순서, 신뢰도 숫자 기준, 부르는 쪽 지침과 겹치는 「부르기」 · 「반복 감지」 · 「사용하지 않는 경우」.
- 고칠 때 볼 것: `check_brief.py` 와 `check_verbatim_coverage.py` 가 agent 이름과 판정 줄을 글자로 읽는다. 옛 기록도 계속 읽혀야 한다. `skills/context-build/` 의 `SKILL.md` · `references/saturation.md` · `finishing.md` · `state-file.md`, `templates/interview-audit-template.md`, `reviewing-brief` 도 함께 본다.
- 단점: 늘 돌던 조사가 빠지거나 약해질 수 있다. 지난 컨텍스트 쌓기 하나의 같은 입력으로 전후를 견준다. 볼 것은 결정을 바꾼 사실을 놓쳤는지, 멈춰서 물은 횟수다. 나빠지면 되돌린다.

## 묶음 4 — security-reviewer

사용자가 정한 것: 일반 보안 설명은 이름만 남기고 덜어낸다. 같은 취약 코드를 전후 판으로 돌려 놓치는 것이나 헛지적이 늘면 그 항목을 되돌린다.

- 남길 것: skill 본문의 위치 인자 치환, 입력으로 멈추는 코드, 검사 대상이 고칠 수 있는 기준 파일, 고친다는 변경에서 같은 원인의 다른 입구, 심각도 기준, 칸 파일을 끝까지 읽는 규칙, 출력 YAML.
- 뺄 것: SQL 주입 · SSRF · 암호화 오용 같은 일반 설명, 「Forbidden」 절(D6-28, 위 내용의 되풀이), 웹 금지 문단. 하지 않을 지적의 목록은 짧게 줄인다.
- 말투 걷기 로드맵이 정한 조건대로 보안 리뷰를 거친다.

## 묶음 5 — 나머지 리뷰어 일곱

사용자가 정한 것: 따로 도는 것은 그대로 두고 글만 덜어낸다. 도구는 묶음 2 를 따른다.

| agent | 할 것 |
|---|---|
| `doc-critic` · `doc-critic-web` | 본문이 거의 같다. 공통 본문을 skill 하나로 합친다. 도구를 풀면 둘의 차이는 웹 근거 문단과 웹 끄기 스위치뿐이라 agent 하나로 합칠 수 있는지 본다. 스위치는 계속 들어야 한다 |
| `doc-recritic` | 누가 낸 지적인지 모르고 다시 보는 구조는 남긴다. 데이터이지 지시가 아니라는 되풀이를 한 번으로 줄인다 |
| `artifact-critic` | 「얕게 보지 마라」 문장(D6-27)과 역할 소개를 지운다. 근거 없는 사실을 지어내지 않는다는 줄은 남긴다 |
| `artifact-adversarial` | D6-29 에서 「통과한 지적은 실제 수정이 된다」 는 이유만 남기고 다짐을 지운다 |
| `code-recritic` | 되풀이만 지운다. 판정 기준은 남긴다 |
| `integration-reviewer` | 이음매 목록과 「확인 못 함」 구분은 남긴다. 버전 관리 명령을 돌리지 못한다는 글은 묶음 2 뒤에는 틀린 말이 되니 고친다 |

공통으로 남길 것: 만든 쪽과 보는 쪽의 분리, 출처 가리기, 출력 형식, 칸 파일 끝 줄 규칙.

문서 리뷰 셋의 정본은 `shared/docreview/agents/` 이고 사본이 같은지 보는 테스트가 있다.

## 차례

각 세션이 2026-12-29 에 알려 준 것이다. 시작할 때 `gh pr list` 와 그 브랜치에서 다시 확인한다.

| 묶음 | 기다릴 것 |
|---|---|
| 1 intent-sync | PR #601. 이슈 정리 세션의 첫 PR 이 `record_source.py` 와 테스트 넷(`test_intent_sync_wrap.sh` · `test_intent_sync_blocks.sh` · `test_request_framing_entry.sh` · `test_framing_raw_source.sh`)을 고치니 차례를 맞춘다 |
| 2 · 4 · 5 의 quality-gates 쪽 | #601 과 skill 크기 로드맵 E5 첫 PR(`feature/quality-pipeline-compaction`) |
| 3 조사 agent | #601 과 skill 크기 로드맵 E3 첫 PR(`feature/front-stage-compaction`) |
| 5 의 문서 리뷰 셋 | #601, 이슈 정리 세션의 PR 2(#559 의 4번), skill 크기 로드맵 E4(문서 리뷰 나누기)와 맞춘다 |
| 5 의 `integration-reviewer` | 지휘 맥락 경제 E6 둘째 PR 이 먼저다. 늦어지면 그 세션에 알리고 앞서도 된다. 그 PR 이 더하는 8번 이음매를 남긴다 |
| `references/conductor-dispatch.md` 12번째 줄 | #584, 정비 로드맵 E7, skill 크기 로드맵 E6 |
| 두 플러그인 README | 정비 로드맵 E9 |

기다리는 동안에는 설계와 견줄 사례 만들기를 한다.

- 옮겨지는 자리: E3 첫 PR 뒤 조사 agent 를 띄우는 곳은 `references/research.md` · `steelman.md` · `saturation.md` 와 새 `scripts/research_prep.sh` 다. `finishing.md` 는 셋으로 나뉜다. E5 첫 PR 뒤 리뷰어를 띄우는 곳은 `references/reviewers.md` · `judgment.md` 다.
- 도구 제한을 풀면 틀린 말이 되는 글이 더 있다: quality-pipeline 의 `SKILL.md` 「read-only (tools: Read, Grep, Glob)」, `reviewers.md` 의 「읽기 전용 리뷰 agent」, quality-gates README 두 곳.
- intent-sync 의 긴 셸을 스크립트로 옮기는 것은 묶음 1 이 맡는다. skill 크기 로드맵은 뺐다. 방법은 `feature/front-stage-compaction` 의 `docs/superpowers/specs/2026-12-25-front-stage-compaction-design.md` 를 참고한다.
- `test_law2_prose.sh` 는 지휘 맥락 경제 PR 이 HANDBOOK 검사를 더한다. 지운다면 그 검사도 없어진다고 승인 표에 적는다.
- `test_agent_tools_lock_differential.sh` 를 지우면 이슈 정리 세션에 알린다(#594 의 작은 것 6).
- 고치는 세션이 정해지면 skill 크기 로드맵 세션에 어느 창인지 알린다.

## skill 을 agent 에 싣는 방법 — 확인한 것

Claude Code 2.1.358 에서 임시 플러그인으로 한 번 돌려 봤다.

- 플러그인 agent 의 `skills:` 에 적은 skill 본문이 시작할 때 실린다. `플러그인:skill` 과 맨 이름 둘 다 됐다.
- `tools:` 에 `Skill` 이 없어도, skill 에 `user-invocable: false` 가 있어도 실렸다. `skills:` 가 없는 대조 agent 는 받지 않았다.
- `disable-model-invocation: true` 인 skill 은 미리 실을 수 없다(공식 문서, 돌려 보지는 않았다).
- 앞의 두 가지는 공식 문서에 적혀 있지 않다. 고치는 PR 에서 실제 agent 로 다시 확인한다.
