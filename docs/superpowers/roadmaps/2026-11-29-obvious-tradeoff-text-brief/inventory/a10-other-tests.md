# a10 — quality-gates · project-init · shared 테스트 — 조사 결과 (문구 락 목록)

- 읽은 파일: 목록 422개 가운데 `test_*.sh` · `test_*.py` 194개를 골랐다(나머지 228개는 fixtures · mocks · golden · lib · 도우미로 테스트 본체가 아니다). 194개 가운데 문서 글자를 보는 후보 155개를 grep 으로 추렸고, 그 가운데 아래 표의 파일을 열어 단언 줄을 봤다. 6만 줄을 다 읽지는 않았다.
- 성격별 파일 수(표 기준): 문구 락만 9 · 섞임 24 · 보안 문구 3 · 기계가 읽는 줄 29 · 절차 문구 27 · 문서를 입력으로 쓰는 동작 확인 1 (합 93; 보안 문구가 섞인 파일은 섞임 쪽에 센다: test_e2e_docs · test_writer_trust_notice)
- 문서를 읽지 않는 테스트 파일 수: 101 (194개 − 표에 오른 93개. 스크립트를 실행해 동작만 보거나, 임시 디렉터리에 만든 가짜 `.md` 만 쓰는 파일이다)
- 눈에 띈 것
  - 진짜 「화면 글 문구 락」 은 적다 — `test_plain_qg_templates.sh` · `test_plain_language_block.sh` · `test_window_phrases.sh` · `test_plain_init_text.py` · `test_docreview_round_gate_split.sh` · `test_gate_era_prose_absent.sh` · `test_publish_surface_removed.sh` · `test_skill_codex_skip_prose.sh` 정도다. 나머지 대부분은 SKILL.md 의 절차(펜스 · 순서 · rc 갈래)를 지키는 「절차 문구」 이거나 frontmatter · 사본 일치 같은 「기계가 읽는 줄」 이다.
  - 가장 큰 「섞임」 은 quality-pipeline SKILL.md 를 무는 한 무리다: `test_e2e_docs.sh`(90) · `test_critiquing_artifacts_skill.sh`(84) · `test_differential_procedure.sh`(72) · `test_range_wiring.sh`(66) · `test_lowered_gate_wiring.sh`(55) · `test_review_scope_composition.sh`(53) · `test_plain_field_path.sh`(46) · `test_pipeline_verdict_wiring.sh`(46). SKILL 의 고정 출력 줄 · 고정 질문 글자를 걷으면 이 파일들에서 그 단언만 골라 지워야 하고, 펜스 · rc 단언은 남아야 한다.
  - 공통 글쓰기 규칙을 직접 무는 락: `test_plain_language_block.sh`(정본 `shared/style/plain-language.md` 줄 전체 일치 · 모든 SKILL.md 의 옛 꼬리 부재) · `test_window_phrases.sh`(목록 `tools/plain-language/window_phrases.txt` 의 5개 문구를 skills · references · agents 전량에서 부재 확인 + 정본 3곳의 양의 짝) · `test_entry_preflight.sh`(진입 때 `plugins/*/references/plain-language.md` 를 읽어 싣는 장치 — 지침 파일이 없거나 16 KiB 를 넘을 때의 동작). 규칙 문서를 지우면 이 셋이 먼저 깨진다.
  - 보안 문구 락: `test_no_secret_prompts.py`(비밀값 유도 질문 부재) · `test_codex_prompt_untrusted_clause.sh` · `test_artifact_critique_truths.sh`(egress 문장) · `test_writer_trust_notice.sh`(신뢰 공시 문장 설계 그대로) · `test_e2e_docs.sh` 의 CLI 실행 승인 문장 · `test_cost_disclosure.sh`(지출 승인 질문 부재 — 동의 근처라 보안 문구에 가깝게 읽을 수 있음).
  - 글의 꼴을 재는 락(종류 7): `test_docreview_gate_plain.sh`(게이트 렌더 · 골든 gate.txt 20개의 괄호 밖에 지적 id · AC 번호 · § 부재) · `test_plain_synth_output.sh`(합성기 출력의 첫 줄 · 머리글 · 표 머리). 이 둘은 문서가 아니라 스크립트 출력을 문다.
  - 문서가 아닌 골든: `shared/tests/fixtures/docreview/golden/*.gate.txt` 같은 골든 파일은 이 표의 테스트 파일이 아니라 입력이다(`test_docreview_golden.sh` · `test_docreview_gate_plain.sh` 가 읽는다). 화면 글을 바꾸면 골든 재생성이 따라온다.
- 확인하지 못한 것: 표 가운데 단언 수에 「~」 가 붙은 줄은 어림이다. 아래 파일은 이름 · 헤더 · 몇 줄만 보고 성격을 적었다 — `test_fix_list_split.sh` · `test_readme_scope_reconcile.sh` · `test_codex_result_banner.sh` · `test_docreview_layer1_wiring.sh` · `test_charter_citations.sh` · `test_changelog_integrity.sh` · `test_switch_tables.sh` · `test_angle_coverage.sh`. 단언 수는 `assert_*` · `assertIn` 줄 수 기준 어림이고, 펜스 실행으로 재는 단언은 「절차 문구」 로 넣었다.

종류 칸: 1 공통 글쓰기 규칙 · 2 원문 그대로 보이기 · 3 고정 질문 · 4 형식 · 틀 · 5 낱말 · 말투 · 6 고정 출력 문구 · 7 글의 꼴을 재는 장치 · 「—」 는 1–7 에 해당 없음(구조 · 규약 · 리뷰어 행동 규칙). 2 번(원문 그대로 보이기)을 직접 무는 테스트는 찾지 못했다 — 해당 지시는 SKILL 의 펜스 · 절차 단언 속에 묻혀 있을 수 있다.

경로 약어: Q = `plugins/quality-gates/tests/` · S = `shared/tests/` · P = `plugins/project-init/tests/`

| 테스트 파일 | 무는 문서 또는 코퍼스 | 무는 것(요지 · 보기 문구) | 종류 | 성격 | 단언 수 |
|---|---|---|---|---|---|
| P test_command_contract.py | project-init SKILL.md (S2a 행 · S4 · Step 5 · 게이트 문단) | 「`# AGENTS.md`로 재제목」 · 선택지 라벨 「AGENTS.md 로 옮기기」 「CLAUDE.md 에 바로 쓰기」 「중단」 「이대로 진행」 · 보고 「CLAUDE.md 의 관리 절은 갱신하지 않았다 — AGENTS.md 와 다를 수 있다」 | 3,4,6 | 섞임 (고정 질문 라벨 + 절차 문구) | 83 |
| P test_plain_init_text.py | project-init SKILL.md Step 5 보고 블록 | 첫 줄 「…초기화했다」 · 맨 끝 「> 다음 할 일:」 한 줄 · 「새로 만들었거나 바꿨다면…」 세 상태 | 4,6 | 문구 락만 | 15 |
| P test_branch_prefix_templates.py | project-init branch-strategy 템플릿의 regex 펜스 | 템플릿 정규식 펜스 = 훅 정규식 · 옛 `^(feature` 꼴 부재 | — | 기계가 읽는 줄 | 7 |
| P test_branch_strategy_rebase_clause.sh | branch-strategy 템플릿 · 루트 문서 | 「무조건 rebase 금지」 조항 부재 + 완화 조항(공유 여부 기준) 존재 | — (설치되는 규칙 문서) | 절차 문구 | 3 |
| Q test_plain_qg_templates.sh | quality-pipeline SKILL.md · artifact-critique SKILL.md · references/e2e.md | 표 제목 「Quality Gates — 끝」 · 「with one Korean sentence」(완료 보고 첫 줄) · 「작은 수정이라 파이프라인을 건너뛰었다(trivia diff)」 · 「리뷰 범위: 이번 세션」 · 「범위를 확인하지 못했다」 · 영어 라벨 Retry/Accept/Stop 부재 · 결과 토큰 `finished` | 3,4,5,6 | 문구 락만 (`finished` 토큰 한 줄은 기계가 읽는 줄) | 41 |
| Q test_plain_synth_output.sh | synthesize_findings.py 출력(문서 아님) + SKILL | 첫 줄 「리뷰를 합쳤다 — 지적 없음.」 · 머리글 「## 리뷰 지적 (합친 결과)」 · 표 머리 「심각도 · 위치 · 내용 · 낸 곳」 · `blocking: 0` 줄 유지 | 4,6,7 | 섞임 (문구 락 + 기계가 읽는 줄) | 41 |
| Q test_plain_field_path.sh | agents/security-reviewer · artifact-critic · artifact-adversarial · code-recritic, recritic-code-profile.md, SKILL, 합성 출력 | 리뷰어 출력 형식의 `plain:` 칸 「the same finding in one plain sentence」 · 「쉬운 한 문장…내부 번호 없이」 · 합성 표 「plain 먼저, 원래 요약은 뒤 괄호」 | 1,4,7 | 섞임 (하위 agent 에 쉬운 문장 시키기 + 합성 동작) | 46 |
| Q test_plain_readme.sh | qg README.md · review-diff.sh 머리 주석 | 머리 `## Principles Instantiated` · 「stdout 11줄」 | — | 문구 락만 (문서 구조) | 5 |
| S test_plain_language_block.sh | shared/style/plain-language.md · 모든 SKILL.md · redecompose.md | 정본 순서 줄 「첫 줄에 지금 상태…맨 끝에 사용자가 할 일. 할 일은 기본 하나다」 줄 전체 일치 · 「이상 없음」 한 줄 규칙 · 옛 꼬리 「끝에 할 일 하나)」 SKILL 전량 부재 | 1,4 | 문구 락만 | 8 |
| S test_window_phrases.sh | plugins/*/skills/*.md · references/*.md · agents/*.md · shared/*/references/*.md + plain-language.md (목록 tools/plain-language/window_phrases.txt) | 창 문구 5개 부재 + 양의 짝 「추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다.」 · 「질문 본문에는 결정 하나, 경고 줄 하나, 「전문: <경로>」 한 줄을 둔다.」 | 1,3,4 | 문구 락만 | 12 |
| Q test_gate_era_prose_absent.sh | qg 의 *.md + plugin.json (tests · CHANGELOG 제외) | 옛 낱말 「Review gate · Runtime gate · 2-gate」 부재 · security-reviewer 설명 「Phase 1 of the qg review pipeline」 | 5 | 문구 락만 | 5 |
| Q test_law2_prose.sh | CLAUDE.md · docs/plugin-authoring.md · 모든 README · SKILL · references/*.md | `allowedTools` · disallowedTools 배열 리터럴 · kebab 격리 서술 부재 | — (규약 용어) | 절차 문구 | 8 |
| Q test_governance_no_capability_caps.sh | CLAUDE.md · docs/plugin-authoring.md · spec-distill README · plugins/**/*.md 인용부 | fan-out 수량 임계 · 「single-agent default」 · wall-clock 문구 부재 · 「판정에 들어가는 agent 도 모델이 …센 등급 아래로는 고르지 않는다」 · 「리뷰어 모델 알림 줄」 존재 | 5,6 | 절차 문구 | 43 |
| S test_cost_disclosure.sh | 모든 SKILL.md + CLAUDE.md · epic-conductor 규모 공시 절 | 지출 승인 문구 부재 · 「지출 승인을 묻지 않는다」 · 「엔진의 재리뷰 상한까지」 | 3,6 | 절차 문구 (지출 동의 질문을 두지 않음 — 동의 근처) | 6 |
| Q test_one_pipeline_surface.sh | quality-pipeline SKILL.md · references/differential-test.md · references/e2e.md | 흐름 절 ①리뷰→②차등→③합성 순서 · 끝 한 줄 「> [quality-gates] 고칠 목록…result.md…다시 부른다」 · header 「낮춘 지적」 하나 · 옛 낱말 부재 | 4,5,6 | 섞임 | 22 |
| Q test_e2e_docs.sh | quality-pipeline SKILL.md `## e2e` 절 · references/e2e.md · state-file-format.md | 걷기 펜스 rc 갈래(`before rc=3` …) · 「승인된 CLI 명령 줄만 글자 그대로 실행한다」 · 「남은 앱은 사람이 직접 내려야 한다고 알린다」 · CLI 시나리오 description 이 명령 줄을 글자 그대로 담는다 | 6 | 섞임 (보안 문구 + 절차 문구) | 90 |
| Q test_range_wiring.sh | SKILL.md · differential-test.md · state-file-format.md · README | 「범위를 풀지 못했다」 · 「리뷰 범위: <start 앞 12자>..<end 앞 12자>」 · 「설계문서 N개 (<경로> · <경로> …)」 · 「지금 체크아웃으로 대신하지 않는다」 | 4,6 | 섞임 (고정 출력 줄 + 절차 문구) | 66 |
| Q test_differential_procedure.sh | references/differential-test.md D1–D8 + SKILL.md 펜스 | D5 `cp … differential.yaml` 펜스 · 공시 「> [quality-gates] 차등 테스트가 …꺼져 있다 — 이 실행은 not-certified (kill-switch) 다.」 | 6 | 절차 문구 (공시 줄 1건 섞임) | 72 |
| Q test_skill_run_contract.sh | SKILL.md P2 · P3 · F 펜스 (실행해서 rc 도 잰다) | `setup-qg.sh --ensure` 펜스 줄 · 「intent: 없음 (discover-spec rc=<N>)」 · 「git 리포 밖이다」 | 6 | 섞임 (동작 확인 + 절차 문구) | 23 |
| Q test_lowered_gate_wiring.sh | SKILL.md Step 4 · 4.5 | header 「낮춘 지적」 · 선택지 {label: "그대로 둔다"} · 「셋씩 묶어」 · 질문 본문 「전문: <$RV/synth.out 의 경로>」 · 「> [quality-gates] 되올리기를 적용하지 못했다(합성기 rc 2 …)」 | 3,6 | 섞임 (고정 질문 + 알림 줄) | 55 |
| Q test_topic_scope_wiring.sh | SKILL.md Trivia escape · Step 1a–1c | 상태 표 8행 · topic-head.sh 펜스 1개 · 「토픽 · 범위 전체」 trivia 공시 줄(AC28) | 6 | 절차 문구 | 37 |
| Q test_pipeline_verdict_wiring.sh | SKILL.md 디스패치 펜스 · Kill-switch 문단 + verdict.py 출력 | 각도 디스패치 fail-closed 표 · `verdict: not-certified` 줄 · Kill-switch 문단의 env 이름 | 6 | 절차 문구 (기계가 읽는 줄 섞임) | 46 |
| Q test_review_scope_composition.sh | SKILL.md Step 1 · 3, qg README | 구성 표 행 · 시작 줄 「선택: <리뷰어>(근거: <신호>)」 · 「리뷰어 <계획한 수>명…더함」 · 「qg 상태 파일이라 리뷰에서 건너뛴 추적 안 되는 경로 <n>개」 · README 「위 표는 시작 구성이다」 | 4,6 | 섞임 (고정 출력 줄 + 절차 문구) | 53 |
| Q test_publish_pipeline_wiring.sh | SKILL.md 게시 절 (게시 펜스 실행) | 「`## 게시` 는 하나뿐이다 — 다시 돌리면 …바꿔 쓴다」 · already-posted 사유 · 거절 줄 부재 | 6 | 섞임 (동작 확인 + 절차 문구 · 바깥에 글 올리기 절차) | 10 |
| Q test_verdict_no_reread.sh | SKILL.md Final verdict 펜스 (실행) | 판정 줄 「qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · <sha>」 | 6 | 기계가 읽는 줄 (동작 확인 섞임) | 33 |
| Q test_v_requirements.sh | SKILL.md Step 1b · 3 · 4.5 · Differential test 창 | 「You do not choose or edit it (V1)」 · 고칠 목록 따옴표 here-doc 펜스 · 차등을 subagent 에 맡기지 않는다 | — | 섞임 (절차 문구 + 합성 동작) | 17 |
| Q test_fix_list_split.sh | SKILL.md Step 4.5 창 | 고칠 목록 분리 문장 | 4 | 절차 문구 | ~4 |
| Q test_security_reviewer_persona.sh | agents/security-reviewer.md | 「Set `severity` by the `criteria` block.」 · 「Do not report a finding whose attack needs conditions you have no evidence for.」 줄 전체 일치 | — (리뷰어 행동 규칙) | 절차 문구 | 41 |
| Q test_recritic_code_profile.sh | references/recritic-code-profile.md · agents/code-recritic.md 관문 A–D | 「이미 막히면 `reject` 이고, 그 자리를 `evidence` 에 인용한다」 · 「이 점검이 **빠진** 것은 그 자체로 `added` 에 낸다」 | — (재비판 규칙) | 절차 문구 | 37 |
| Q test_security_reviewer_behavior.py | agents/security-reviewer.md `## Output format` yaml 블록 | finding 키 집합 = FINDING_KEYS ∪ OPTIONAL_KEYS | — | 기계가 읽는 줄 | 5 |
| Q test_critiquing_artifacts_skill.sh | artifact-critique SKILL.md | 배선 스크립트 이름(`classify_artifact_target.py` …) · 「no Bash(*)」 · E1–E6 절차 문장 | — | 절차 문구 | 84 |
| Q test_artifact_critique_truths.sh | artifact-critique SKILL.md egress 문장 | 「adversarial 은 egress 도구가 없다」 · 인용한 `tools:` 줄이 실제 agent 와 같다 · 「E2c 가 인가한 그 경로로 읽게」 | — (반출 · 경로 인가) | 보안 문구 | 5 |
| Q test_artifact_slots.sh | artifact-critique SKILL.md 펜스(실행) + agents | 세션 폴더 · 병합 지적 칸 사본 동작 | — | 섞임 (동작 확인 + 절차 문구) | 38 |
| Q test_slot_files.sh | agents 3개(security-reviewer · code-recritic · artifact-adversarial) + SKILL.md 2개 | agent 정의의 `## Inputs` / `## 칸` 절이 칸 파일을 읽는 규칙을 적는다 | — | 절차 문구 (기계가 읽는 줄 섞임) | 24 |
| Q test_qg_critique_routing.sh | quality-pipeline SKILL.md 진입 단계 + setup-qg.sh 출력 | critique 인자 → exit 2 + 「/quality-gates:artifact-critique」 안내 · `setup-qg.sh --ensure --session-id` 펜스 | 6 | 섞임 (동작 확인 + 절차 문구) | 14 |
| Q test_removed_plan_arg.sh | setup-qg.sh 안내 한 줄(출력) + SKILL argument-hint | --plan 안내 한 줄 · 「계획 파일」 부재 · hint 에 --plan 없음 | 6 | 섞임 (출력 문구 락) | 8 |
| Q test_precheck_retired.sh | SKILL.md | `pre-pipeline-check` 호출 · 유령 결과 코드 부재 | — | 절차 문구 | 5 |
| Q test_publish_surface_removed.sh | 레포 전체 살아 있는 코퍼스(≥500 파일, CHANGELOG · archive · superpowers 제외) | 옛 게시 표면 개념 별칭 토큰 0건 | 5 | 문구 락만 (부재 코퍼스) | 4 |
| Q test_skill_codex_skip_prose.sh | SKILL.md | codex 건너뜀 사유 공시 「Codex CLI not installed」 「auth missing」 「version known-bad」 … 6종 등장 | 6 | 문구 락만 (알림 문구) | 12 |
| Q test_skill_drop_notice_consumed.sh | 합성기 stdout 공지 「dropped as malformed」 + SKILL Step 4.5 창 | 소실 공지가 stdout 에 나오고 SKILL 이 그것을 사용자에게 옮기라 한다 | 6 | 섞임 (동작 확인 + 알림 문구) | 12 |
| Q test_skill_orchestration.sh | SKILL.md 정적 grep | 오케스트레이션 단계 언급 | — | 절차 문구 | 3 |
| Q test_skill_bash_allowlist_narrow.sh | SKILL.md frontmatter allowed-tools | `Bash(*)` 부재 | — | 기계가 읽는 줄 | 2 |
| Q test_render_terminal.sh | SKILL.md 본문 · `## Final verdict` | render-terminal 호출 배선 | — | 절차 문구 (동작 확인 섞임) | 4 |
| Q harness/test_skill_orchestration_behavior.sh | SKILL.md 전량 + differential-test.md 재구성 | 프로토콜 모양(단계 순서 · 펜스) | — | 절차 문구 | 12 |
| Q test_codex_dispatch_invariant.sh | SKILL.md (+ differential-test.md 재구성) | codex dispatch 불변식 | — | 절차 문구 | 6 |
| Q test_codex_result_banner.sh | SKILL.md 배너 절 + 스크립트 출력 | codex 결과 배너 줄 | 6 | 섞임 | 6 |
| Q test_synthesize_recritic_slots.py | SKILL.md Step 3.5 펜스 (실행) | 원본이 사본을 만든 뒤에도 바이트 그대로 | — | 절차 문구 (동작 확인) | 3 |
| Q test_heredoc_nonce.sh | SKILL.md · differential-test.md · references 전량 | heredoc 표지가 nonce 꼴 | — | 기계가 읽는 줄 | 7 |
| Q test_readme_scope_reconcile.sh | qg README.md | README 의 리뷰 범위 서술과 스크립트 일치 | — | 절차 문구 | ~3 |
| Q test_with_suite_lock.sh | shared/suite-lock/README.md 「바꿀 때」 | 감싸개가 읽는 정본 출력 글이 README 에 적혀 있다(1 케이스) | — | 절차 문구 | 2 |
| Q test_agent_color.sh | qg agents/*.md frontmatter | color 키 | — | 기계가 읽는 줄 | 4 |
| Q test_agent_frontmatter_keys.sh | agents/*.md frontmatter | 허용 키 집합 | — | 기계가 읽는 줄 | 11 |
| Q test_agent_model_mutation.sh | agents/*.md + 각 frontmatter 테스트(변이) | model 키 주입 시 RED | — | 기계가 읽는 줄 | 6 |
| Q test_agent_model_unpinned_sweep.sh | agents/*.md | model 키 부재 | — | 기계가 읽는 줄 | 2 |
| Q test_agent_tools_lock_mutation.sh | agents/*.md | tools 줄 변이 | — | 기계가 읽는 줄 | 6 |
| Q test_agent_tools_lock_differential.sh | agents/*.md | tools 줄 차등 | — | 기계가 읽는 줄 | 2 |
| Q test_artifact_adversarial_frontmatter.sh | agents/artifact-adversarial.md frontmatter | name · tools: Read, Grep, Glob | — | 기계가 읽는 줄 | 9 |
| Q test_artifact_critic_frontmatter.sh | agents/artifact-critic.md frontmatter | name · tools | — | 기계가 읽는 줄 | 8 |
| Q test_code_recritic_frontmatter.sh | agents/code-recritic.md frontmatter | model 키 부재 · tools: Read, Grep, Glob | — | 기계가 읽는 줄 | 19 |
| Q test_codex_reviewer_frontmatter.sh | codex reviewer agent frontmatter | tools 줄 | — | 기계가 읽는 줄 | 2 |
| Q test_codex_prompt_untrusted_clause.sh | codex 프롬프트 빌더 출력 (+ 프로필 본문을 싣는 러너) | untrusted-data 절 · 무조건 blanket 문장 · 무조건 action 금지 문장이 방출된다 | — (신뢰 경계) | 보안 문구 (출력 문구 락) | 20 |
| Q test_no_secret_prompts.py | SKILL.md · skills/*/references/*.md · 플러그인 references/**/*.md · agents | 비밀값을 묻는 AskUserQuestion 유도 문구 부재(코퍼스별 하한) | — (비밀값) | 보안 문구 | 5 |
| Q test_angle_coverage.sh | agents/security-reviewer.md · SKILL.md 각도 명단 | 각도 명단 리터럴이 구현과 일치 | — | 섞임 (절차 문구 + 동작 확인) | 80 |
| Q test_detector_failure_e2e.sh | SKILL.md 펜스 (실행) | 「security: fail → absent(source-failed)」 대응 두 줄 통째 비교 | 6 | 섞임 (동작 확인 + 기계가 읽는 줄) | 16 |
| S test_docreview_gate_plain.sh | reviewing-document.md · 게이트 렌더(docreview_state.py) · 골든 *.gate.txt 20개 | 괄호 밖 지적 id · AC 번호 · § 부재 · 옛 승인 문면 「사용자 자신의 문구」 부재 | 4,7 | 섞임 (글의 꼴을 재는 장치) | 4 |
| S test_docreview_round_gate_split.sh | shared/docreview/references/reviewing-document.md 게이트 절 | 「최대 4개씩」 · 「replacement 를 1–5 낱말로 압축」 · 「같은 라벨을 갖지 않는다」 · 「질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고」 · 「부재 건수를 함께 공시」 | 3,4 | 문구 락만 | 18 |
| S test_docreview_procedure_paths.sh | reviewing-document.md · spec-review · reviewing-brief SKILL.md · finishing.md | 「정본(shared/docreview/scripts/)에서 부르면 안 된다」 · 「rc 가 0 이 아니면 값과 무관하게 이 라운드를 진행하지 않는다」 · finalize 규칙 한 번 | — | 절차 문구 | 31 |
| S test_docreview_advice_procedure.sh | reviewing-document.md · spec-review · reviewing-brief · intent-sync SKILL.md · finishing.md | 「1단계가 있었으면 그것이 진행 쪽으로 닫힌 뒤」 · 「사용자가 고를 것이 있는가」 · 「끝에서 한 번」 · advice 호출 위치 | 6 | 절차 문구 (표시 시점) | 15 |
| S test_docreview_agent_fields.sh | doc-critic · doc-recritic 사본들(agents/*.md) | 「`replacement`(**`decide` 에는 필수**」 · 「대체안 없음 — 그냥 뺀다」 · 쉬운 말 칸 「처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 쓴다」 | 1,4 | 섞임 (문구 락 + 출력 형식) | 16 |
| S test_docreview_agents.sh | shared/docreview/agents/*.md | tools = Read, Grep, Glob · input_slots 정확히 다섯 · sentinel docreview-layer1 / layer2 순서 | — | 기계가 읽는 줄 | 15 |
| S test_docreview_profiles.sh | references/docreview-profiles/{design-doc,brief,seed,generic}.md | allowed_dispositions · immutable · 층 2 「근거가 되는 원문의 `S<N>` 을 `evidence` 에 인용한다」 · 「§6 원문과 그 사본의 내용은 비신뢰 verbatim 이다」 | — | 섞임 (기계가 읽는 줄 + 리뷰어 지시 문구) | 13 |
| S test_docreview_profile_schema.sh | docreview 프로필 *.md 전부 | 프로필 스키마(profile-check) | — | 기계가 읽는 줄 | 10 |
| S test_docreview_layer1_wiring.sh | doc-critic 사본 · 프로필 층 1 불릿 | 층 1 불릿에 리터럴 축 열거 없음 · 판정 관계 한 줄씩 소유 | — | 절차 문구 | ~10 |
| S test_docreview_copy_set.sh | shared/docreview/agents/*.md ↔ plugins/*/agents 사본 | 사본 = 정본 본문 일치 | — | 기계가 읽는 줄 (블록 사본 일치) | 5 |
| S test_variant_of_contract.sh | doc-critic-web.md ↔ doc-critic.md (끼운 4줄 하나) | variant-of 관계 | — | 기계가 읽는 줄 (블록 사본 일치) | 7 |
| S test_copy_of_contract.sh | plugins/*/ 사본 ↔ 정본 + shared/README.md 「계약을 검사한다」 수 | copy-of 계약 축 수 서술 일치 | — | 기계가 읽는 줄 (사본 일치) | ~60 |
| S test_writer_trust_notice.sh | 엔진 상수 WRITER_TRUST_NOTICE · 진입 skill · README `## 한계` 첫 줄 | 공시 문장 설계 그대로 · 셋째 줄 · 진입 skill 에 공시 문장 없음 · 「샌드박스를 쓰는 사용자는 리뷰 기록 폴더(…) 쓰기를 막을 수 있다」 | 6 | 섞임 (보안 문구 + 동작 확인) | 13 |
| S test_dispatch_disposition.sh | SKILL.md · agents dispatch 줄 | dispatch 줄마다 자기 앵커(처분) 한 개 · 닫힌 어휘 | — | 절차 문구 | 7 |
| S test_dispatch_name_defined.sh | SKILL.md dispatch 이름 ↔ agents 정의 | 이름 정의 존재 | — | 기계가 읽는 줄 | ~4 |
| S test_agent_input_slots.sh | agents frontmatter `input_slots` ↔ dispatch 코퍼스 | 칸 선언 · 전달 일치 | — | 기계가 읽는 줄 | 7 |
| S test_model_tier_sites.sh | spec-distill · qg skills/*.md · references/*.md dispatch 펜스 + model-tier-sites.tsv | 펜스마다 `model:` · `effort:` 한 줄 · 알림 줄 「[모델 등급] <agent>: <기본> → <고른 등급> — <이유>」 형식 · 바닥 문장 | 6 | 섞임 (고정 출력 줄 + 기계가 읽는 줄) | 28 |
| S test_entry_preflight.sh | shared/entry/entry_preflight.py + 설치본 plain-language.md 사본 + switches.md | 진입 때 지침 파일을 읽어 싣는 동작(없음 · UTF-8 아님 · 16 KiB 경계) · 끄기 표 | 1 (지침을 불러오는 장치) | 섞임 (동작 확인 · 공통 글쓰기 규칙 불러오기) | 15 |
| S test_switch_tables.sh | plugins/*/switches.md ↔ README 「끄는 길」 표(바이트 일치) ↔ SKILL.md | 끄기 변수 표 일치 | — | 기계가 읽는 줄 | ~20 |
| S test_skill_reference_pointers.sh | 모든 SKILL.md · references/*.md 의 `references/<file>.md` 포인터 | 포인터 대상 파일 실재 | — | 절차 문구 (구조) | ~15 |
| S test_plugin_root_no_cwd_fallback.sh | skills · commands · references *.md | 플러그인 루트가 cwd 로 풀리지 않는다(Read 줄 · 루트 변수) | — | 절차 문구 (구조) | ~15 |
| S test_skill_body_no_positional_tokens.sh | plugins/*/skills/*/SKILL.md | 위치 인자 토큰 부재 | — | 기계가 읽는 줄 | ~6 |
| S test_inline_python_isolated.sh | 레포 전체 md 펜스 · sh | `python3 -I` 격리 | — | 기계가 읽는 줄 | 8 |
| S test_invocation_surface.sh | SKILL.md 머리 · README 부르는 줄 | 「/p:s 로 부른다」 표면 일치 | — | 기계가 읽는 줄 | 22 |
| S test_skill_cost_class_place.sh | SKILL.md frontmatter `cost_class` 위치 | metadata 아래 | — | 기계가 읽는 줄 | 5 |
| S test_charter_citations.sh | CLAUDE.md 가 인용한 경로 · 플러그인 이름 · docs/testing.md | 인용이 실재 | — | 절차 문구 (인용 실재) | ~8 |
| S test_conducting_lock_targets.sh | 지휘 reference 가 이름 붙인 파일 목록 | 차례가 이름 붙인 파일을 읽었다 | — | 기계가 읽는 줄 | 4 |
| S test_changelog_integrity.sh | CHANGELOG.md 들 | 판 연속 | — | 기계가 읽는 줄 | ~10 |
| S test_docreview_codex.sh | docreview 프로필 *.md (러너 입력) | 러너가 프로필 본문을 `<review_profile>` 절에 그대로 싣는다 | — | 문서를 입력으로 쓰는 동작 확인 (문구 락 아님) | 41 |
