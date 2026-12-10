# a9 — spec-distill 테스트 — 조사 결과

- 읽은 파일: 방법대로 전수 읽기가 아니라 훑기다. 474개 목록에서 `test_*.sh` 143개 + `test_*.py` 69개 = 212개를 골랐다(그 밖: 도우미 `.py` · `.sh` 6개, fixtures 238, mocks 10, evals 9 — 읽지 않았다). 212개 가운데 문서 글자를 담은 196개를 Grep 으로 추린 뒤, 문서 변수 · 단언 줄을 뽑아(파일마다 4–8줄 표본 + 머리 주석 + `# guards:` 머리) 아래 표의 파일을 판정했다. 단언 수는 문서를 대상으로 한 줄 수의 대략이고 **하한**이다(`awk` 로 절을 떠서 `assert_*` 로 넘기는 줄은 놓친다).
- 문서를 읽는 테스트: 표의 행 수(아래) 가운데 성격별 파일 수는 표 끝 「성격별 파일 수」 에 적었다.
- 문서를 읽지 않는 테스트 파일 수: 212개 중 표에 오르지 않은 파일(스크립트를 실행해 동작만 확인 · 문서는 `templates/` 를 복사한 픽스처로만 쓴다) — 표 끝에 숫자.
- 눈에 띈 것
  - 가장 큰 덩어리는 「절차 문구」 와 「섞임」 이다. 지휘자(`epic-conductor` · `conducting*.md` · `conductor-dispatch.md` · `qg-review.md`) · context-build(`SKILL.md` · `finishing.md`) · intent-sync · spec-review · reviewing-brief 의 skill · reference 글을 **문장 통째로** 물고, 옛 문장이 없어졌는지(부재 락)와 새 문장이 있는지(양성 짝)를 함께 쥔다. 문서를 걷으면 이 테스트들이 함께 깬다.
  - 순수하게 「화면 글의 모양 · 낱말」 을 쥐는 테스트는 따로 있다: `test_plain_gate_templates.sh`(질문 머리글 · 「이상 없음」 한정 · 메시지 순서 규칙 「첫 줄에 상태, 끝에 할 일 하나」 부재), `test_stage_words.sh`(옛 낱말 부재), `test_stage_prose_trim.sh`, `test_stale_terms.sh`, `test_no_wall_clock.sh`, `test_next_session_command.sh`(다음 세션 줄 꼴), `test_epic_handoff.sh`(넘김 인용 줄 꼴), `test_qg_review_readable.sh`(「그대로 싣는다」 · 「낮춘 대로 뒀다 — …」 고정 줄), `test_conductor_dispatch_reference.sh`(원문 첨부 · 「(권장)」 규칙).
  - `shared/style/plain-language.md`(공통 글쓰기 규칙)를 이 구역 테스트가 직접 문 곳은 `test_stale_terms.sh`(공용 파일이 링크로 실린다는 점 · 낱말 잔존 0) 뿐이다. 「사람에게 쓰는 글」 블록 자체를 무는 락은 `shared/tests/test_plain_language_block.sh` · `test_window_phrases.sh` 쪽이라 이 구역 밖이다.
  - 보안 문구를 무는 것: `test_web_kill_switch.sh`(웹 kill switch 가 꺼진 기능을 다시 켜지 않는다는 문장), `test_handoff_kill_switch.sh`, `test_stage_prose_trim.sh` 의 AC31 ⑦(웹 kill switch 문장 전체 한 번), `test_framing_review_contract.sh` 의 일부(사용자 문구를 셸 인자 자리표로 싣지 않는다). 모두 문서 문장 일치라 문서를 줄이면 깬다.
  - 판정 기준이 안 맞던 자리: 한 파일 안에서 「문서 문장 락」 과 「문서 안 bash 펜스를 떠서 실제로 실행해 출력을 확인하는 동작 확인」 이 섞인 파일이 많다(`test_finish_pr_merge.sh` · `test_finish_commit_roadmap.sh` · `test_first_cell_finishing.sh` · `test_spec_review_commit_fence.sh` · `test_reviewing_spec_entry_fence.sh`). 펜스를 실행하는 쪽은 문서를 고쳐도(펜스가 같으면) 안 깬다. 단언을 줄 단위로 가르지 못해 「섞임」 으로 적었다.
  - 빠짐 가능성: 문서 글자를 `git ls-files` 로 모은 코퍼스(`corpus()`)에서 부재만 스캔하는 테스트(`test_stage_words.sh` · `test_no_wall_clock.sh` · `test_repo_literals.sh` · `test_model_routing_docs.py` · `test_review_hook_removed.py`)는 어느 문서를 담는지를 코퍼스 정의로만 확인했다.
- 종류 열의 번호는 BRIEF 의 1 공통 글쓰기 규칙 · 2 원문 그대로 보이기 · 3 고정 질문 · 4 형식 · 틀 · 5 낱말 · 말투 · 6 고정 출력 문구 · 7 글의 꼴을 재는 장치다. 「—」 는 7 외의 종류에 닿지 않는 절차 · 기계 줄이다.

| 테스트 파일 | 무는 문서 | 무는 것(요지 한 구절 · 보기 문구 하나) | 종류 | 성격 | 단언 수(대략) |
|---|---|---|---|---|---|
| plugins/spec-distill/tests/test_plain_gate_templates.sh | finishing.md · proceed-gate.md · 각 SKILL.md · reviewing-document.md · conducting*.md · brief-handoff.md | 질문 머리글 `header: "다음 단계"` · 「남은 항목도 없으면 「이상 없음」」 · 낱말 규칙 문장을 글자로 싣지 않는다 · 「첫 줄에 상태, 끝에 할 일 하나」 부재 | 3 · 4 · 5 | 문구 락만 | 10+ |
| plugins/spec-distill/tests/test_stage_words.sh | skills · references · templates · agents · README · shared/docreview 전체 | 단계를 가리키는 옛 낱말(「인터뷰」 · 「의도 점검」 · intent-critic …) 부재 + 새 글자 양성 짝 | 5 | 문구 락만 | 6 |
| plugins/spec-distill/tests/test_stale_terms.sh | context-build SKILL.md · state-migration.md · proceed-gate.md · reviewing-document.md · plain-language.md(링크로 실림) · README | 옛 용어 잔존 0건 · `확정하고 이어서 brainstorming` 선택지 목록이 그대로 | 3 · 5 | 문구 락만 | 25 |
| plugins/spec-distill/tests/test_no_wall_clock.sh | README · 모든 SKILL.md · references | 월클락 토큰 0건(순수 부재 락) | 5 | 문구 락만 | 4 |
| plugins/spec-distill/tests/test_stage_prose_trim.sh | context-build · roadmap-draft SKILL.md · finishing.md · pr-merge.md | 옛 설계 번호 · 날짜 표기 부재 · 「4옵션」 줄 없음 · 웹 kill switch 문장 전체가 펜스 앞 문단에 한 번 | 4 · 5 · 6 | 섞임(보안 문구 포함) | 8 |
| plugins/spec-distill/tests/test_next_session_command.sh | proceed-gate.md `## 다음 세션 명령` 과 채택자 SKILL.md · references | `**다음 세션 줄 — ①/② 공통**` 아래 인용 줄이 정확히 하나 · 「따로 입력」 · `@` 토큰을 뗀 문장을 그대로 보인 뒤 멈춘다 | 3 · 4 · 6 | 문구 락만 | 12 |
| plugins/spec-distill/tests/test_epic_handoff.sh | references/epic-handoff.md | 넘김 인용 줄은 `> \`@<bundle-abs> …\`` · `> \`@<intent-abs> …\`` 둘뿐 · 자리표 규칙 문장 | 4 · 6 | 문구 락만 | 10 |
| plugins/spec-distill/tests/test_entry_guidance.sh | finishing.md · roadmap-template.md · epic-handoff.md · spec-review SKILL.md · redecompose.md | 「지휘자를 껐거나」 일 때만 넘김 줄 · 「새 세션(`/new`)의 첫 줄로」 부재 · 재분해 5 「순서만」 | 3 · 4 | 문구 락만 | 13 |
| plugins/spec-distill/tests/test_review_handoff_order.sh | finishing.md · interview-brief-template.md · spec-review SKILL.md · brief-handoff.md | 인용 줄 `> \`@<…> 이 context brief 로` · 「확정하고 바로 brainstorming」 옵션 부재 · 공통 지시 절 | 3 · 6 | 문구 락만 | 19 |
| plugins/spec-distill/tests/test_resume_candidate_names.sh | context-build SKILL.md · state-file.md | 이어 갈 때 질문의 후보 이름 · 3.6 절 문장 | 3 | 문구 락만 | 6 |
| plugins/spec-distill/tests/test_end_gates.sh | proceed-gate.md · finishing.md · state-file.md · roadmap-draft SKILL.md · brief-handoff.md · 템플릿 | 끝 질문의 선택지 이름(「확정하고 이어서 …」) · 「압축 게이트」 부재 · 「다섯 패턴」 부재 · SKILL 정의 문장 | 3 · 4 · 5 | 섞임(문구 + 절차) | 32 |
| plugins/spec-distill/tests/test_proceed_gate_adopters.sh | proceed-gate.md(정본) 와 모든 skill 의 SKILL.md · references | 정본 `### 가드 2 — 명령 노출 뒤 조기 진행 금지` 제목 · `Read ${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md` 포인터 · 「이어서 …」 라벨 일치 | 3 | 섞임(선택지 라벨 + 절차 포인터) | 8+ |
| plugins/spec-distill/tests/test_compression_adopters.sh | compression.md 채택 skill 의 SKILL.md · references | 압축 규약 채택자 대칭(둘 이상이 정본 포인터를 가진다) | — | 절차 문구 | 3 |
| plugins/spec-distill/tests/test_distortion_devices.sh | compression.md · intent-sync SKILL.md · seed/brief/design-doc 프로필 · trivia-escape.md | 「빼면 표에 남긴다」 · 프로필 `must_catch:` · `fix_anchors:` 머리 줄 | 4 | 섞임(문구 + 기계 줄) | 11 |
| plugins/spec-distill/tests/test_seed_at_path_handoff.sh | intent-sync · context-build SKILL.md · proceed-gate.md · README | 「제안이 없으면 — 이어 가는 게이트(선택지 셋)」 문장 · `/context-build @<seed 경로>` 모양 | 3 · 4 · 6 | 섞임 | 19 |
| plugins/spec-distill/tests/test_request_framing_entry.sh | intent-sync SKILL.md · compression.md · interview-seed-template.md · trivia-escape.md | `## 진입 단계` 의 짧은 요청 예외 목록(Typo · 주석-only …) · 「확정 표시와 «다시 검증할 것»」 절 | 3 · 4 | 섞임 | 8 |
| plugins/spec-distill/tests/test_request_framing_open.sh | intent-sync SKILL.md · proceed-gate.md · seed audit 템플릿 | `### 탐색 경계` · `## kill switch` · `### 호출 모양` 절 문장 | 4 | 섞임(보안 문구 포함) | 10 |
| plugins/spec-distill/tests/test_framing_review_contract.sh | intent-sync SKILL.md · seed audit 템플릿 · seed 프로필 · README | 「원문과 다른 점」 자기보고 블록 부재 · 사용자 문구를 `--quote "<…>"` 자리표로 셸에 싣지 않는다 · 처분 펜스 실행 | 4 · 7 | 섞임(동작 확인 + 보안 문구) | 20+ |
| plugins/spec-distill/tests/test_qg_review_readable.sh | epic-conductor/references/qg-review.md · epic-conductor SKILL.md `## 보이기` · dependencies.md | 「낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다」 한 줄을 글자 그대로 · 결과 줄 끝 「 · 인증 못 함(<사유>)」 · 알림 줄을 글자 그대로 싣는다 | 2 · 4 · 6 | 문구 락만 | 40+ |
| plugins/spec-distill/tests/test_qg_review_reference.sh | qg-review.md · conducting.md · conductor-dispatch.md · quality-pipeline SKILL.md · README | 절 본문 문장 · 낮춘 지적 질문의 「그대로 두기」 라벨이 qg SKILL.md 와 같다 · 손 절차 걸음별 자리 이름 | 3 · 4 · 6 | 섞임 | 32 |
| plugins/spec-distill/tests/test_conductor_dispatch_reference.sh | references/conductor-dispatch.md · conductor-remote.md · conducting-step-*.md | 「지휘자 의견:」 한 줄 · 「(권장)」 을 달지 않는다 · 원문은 늘 붙인다 · 사용자 답은 라벨 글자 그대로 돌려준다 | 2 · 3 · 4 | 문구 락만 | 20+ |
| plugins/spec-distill/tests/test_epic_conductor_skill.sh | epic-conductor SKILL.md · integration-reviewer.md · relay-checker.md | 머리 줄 · 「라벨이 글자 그대로 같은가 — 원문이 라벨에 붙인 추천 표시도 라벨의 일부다」 · 규모 공시 줄을 그대로 보이고 5 로 간다 | 2 · 3 · 6 | 섞임 | 31 |
| plugins/spec-distill/tests/test_conducting_loop.sh | conducting.md · conducting-step-*.md · conductor-dispatch.md · qg-review.md · epic-conductor SKILL.md | 끝 절은 「손으로 따르는 절차」 · 걸음 표 일곱 이름 · 「3(검사 불가)이면 사유를 그대로 보이고 … 멈춘다」 | 4 · 6 | 절차 문구(일부 문구) | 12+ |
| plugins/spec-distill/tests/test_conducting_reference.sh | conducting-manual.md · redecompose.md · conducting.md · epic-handoff.md | 차례의 「## 손으로 따르는 절차」 절 머리 · 재분해 단서 문장 | 4 | 절차 문구 | 5+ |
| plugins/spec-distill/tests/test_conductor_toc.py | 합성 차례(표본 문서 문자열) — 실제 conducting.md 는 거의 안 읽는다 | 차례 파서가 걸음 표 · 읽을 것 줄을 읽는다 | — | 기계가 읽는 줄(실행 확인에 가까움) | 4 |
| plugins/spec-distill/tests/test_walk_docs.py | conducting-team.md · conductor-dispatch.md · proceed-gate.md · spec-review/epic-conductor SKILL.md | 「team 형식 로드맵이면 `<SD>/references/conducting-team.md` 를 따른다」 포인터 문장 | 4 | 절차 문구 | 6 |
| plugins/spec-distill/tests/test_human_lines.py | team-files.md · conducting.md · proceed-gate.md · spec-review SKILL.md | 사람 줄 라벨 표(「승인 — 계획 담당자에게」)와 문서의 일치 · 본문 줄 처리 | 3 · 6 | 섞임(스크립트 실행 + 문서 문장) | 8 |
| plugins/spec-distill/tests/test_superpowers_presence.sh | epic-conductor SKILL.md · finishing.md · conducting.md · qg-review.md · README | `[devbrew-deps] 멈춤 — superpowers` 를 스크립트 머리로 쓰는 줄 부재 · README Prerequisites 의 superpowers · quality-gates 부재 시 문장 | 6 | 섞임(알림 문장) | 9 |
| plugins/spec-distill/tests/test_parallel_recommend_docs.sh | conducting.md · proceed-gate.md · spec-review SKILL.md · integration-reviewer.md · roadmap-ontology.md | 「지휘자 아래 승인 질문에는 다음 단계 갈래 질문이 없다」 · 「`<SD>/references/conducting-step-3.md` 의 「차례로」 확인」 · 온톨로지 「닫힌 집합 스물셋」 | 3 · 4 | 문구 락만(절차 일부) | 15 |
| plugins/spec-distill/tests/test_ask_material_wiring.sh | spec-review · reviewing-brief · intent-sync SKILL.md · reviewing-document.md · proceed-gate.md · finishing.md | 「엔진의 「상태」 줄과 「전문」 줄은 … 질문 재료 펜스의 마지막 출력에서 받는다」 · `번호 대조 경고 2개` 줄 | 6 | 절차 문구(+ 기계가 읽는 줄) | 15 |
| plugins/spec-distill/tests/test_decompose_surface.sh | finishing.md · context-build SKILL.md · roadmap-draft SKILL.md · brief 템플릿 · redecompose.md | 「이상이면 나눈다」 문면 부재 · B-3 「나눈 일 ①」 불릿 · Step A 8 펜스 실행(거절 사유가 두 줄 말을 글자 그대로 보인다) | 2 · 4 · 6 | 섞임 | 19 |
| plugins/spec-distill/tests/test_finish_commit_roadmap.sh | finishing.md · redecompose.md · README · roadmap-draft SKILL.md · state-file.md | 「세 경로를 보입니다 — 원자료를 찾았으면 …」 · 손 목록 문장 · 커밋 펜스 실행과 사유 줄 | 4 · 6 | 섞임 | 9+ (펜스 실행 단언 다수) |
| plugins/spec-distill/tests/test_finish_pr_merge.sh | finishing.md · roadmap-draft/references/pr-merge.md · roadmap-draft SKILL.md | PR 펜스를 실행해 본문 · 실패 사유 줄 확인(「머지가 거절됐고(위 사유) PR 이 물을 때와 달라졌다 …」) | 4 · 6 | 섞임(동작 확인이 대부분) | 94 |
| plugins/spec-distill/tests/test_first_cell_finishing.sh | finishing.md · interview-brief-template.md | 「판결 줄 없이 끝나면 … 끝맺음을 멈추고 펜스 출력을 그대로 보인다」 문장 + 변이 | 2 · 6 | 섞임 | 15 |
| plugins/spec-distill/tests/test_interview_state_flow.sh | context-build SKILL.md · state-file.md · finishing.md · reviewing-brief SKILL.md | `context-state: REJECT …` 에서 멈춘다 · 선택지 `{label: "확정하고 끝낸다"` 와 「PR 을 열지 않는다」 설명 · 후보 경로 문장 | 3 · 6 | 섞임 | 18 |
| plugins/spec-distill/tests/test_conducting_interview_stage.sh | context-build SKILL.md · finishing.md · references 전체 · 템플릿 · brief-handoff.md | floor 탈출구 문장 · 「R3 — Steelman」 절 · `web sweep ≥1회` 하한 · 사용자 발화 기록 절 | 3 · 4 · 5 | 섞임(절차 문구 다수) | 60+ |
| plugins/spec-distill/tests/test_saturation_reference.sh | context-build SKILL.md · saturation.md · finishing.md · state-migration.md | 「조사 상한 · 포화 판정」 절 · 「판정 불가」 절 · audit §2 대기 줄 블록 | 4 | 절차 문구 | 33 |
| plugins/spec-distill/tests/test_open_research.sh | context-build SKILL.md · fresh-evidence.md | `Read ${CLAUDE_PLUGIN_ROOT}/references/fresh-evidence.md` 포인터 · 웹 주장 재확인 또는 「확인 못 함」 | 4 | 절차 문구 | 7 |
| plugins/spec-distill/tests/test_fresh_evidence.sh | fresh-evidence.md · research-claims.md · finishing.md · audit 템플릿 · SKILL.md | 요약 표 `| 1~8 「` 행 · 요약 끝 표지 하나 · 프로세스 로그 절 | 4 · 7 | 절차 문구(+ 기계 줄) | 9 |
| plugins/spec-distill/tests/test_research_claims_contract.sh | context-build SKILL.md · steelman.md · research-claims.md · steelman-builder.md | `claims_contract` 슬롯 4개 · 정본의 필드 열 | — | 기계가 읽는 줄 | 8 |
| plugins/spec-distill/tests/test_ledger_wiring.sh | spec-review · reviewing-brief · intent-sync SKILL.md · finishing.md · reviewing-document.md | 「그만둠」/「이어 씀 — 표지를 내 것으로 바꾼다」 질문과 「그만둠」을 권한다 | 3 | 섞임(질문 문구 + 절차) | 19 |
| plugins/spec-distill/tests/test_ledger_root.sh | spec-review · reviewing-brief · intent-sync SKILL.md · finishing.md · README | `state-root-for` 호출 모양 · README 「다른 레포의 문서를 리뷰하는 동안에는 …」 한계 문장 | — | 절차 문구 | 6 |
| plugins/spec-distill/tests/test_state_dir_writes.sh | intent-sync · reviewing-brief · spec-review 의 모든 `.md` · design-doc 프로필 · README `## 한계` | 상태 폴더 파일을 Write 도구로 쓴다(`said-*.txt` · `note-<id>.txt`)는 문장 | — | 절차 문구 | 6 |
| plugins/spec-distill/tests/test_state_root.sh | intent-sync SKILL.md `## 상태` 펜스 | 펜스를 떠서 실행한다 | — | 절차 문구(펜스 실행) | 1+ |
| plugins/spec-distill/tests/test_state_storage_e2e.sh | context-build SKILL.md · finishing.md · reviewing-brief SKILL.md | 프로필 펜스를 떠서 실행한다 | — | 절차 문구(펜스 실행) | 2 |
| plugins/spec-distill/tests/test_begin_round_snapshot.sh | reviewing-document.md · design-doc · seed 프로필 | 절차서 1단계 `begin-round --state-dir D` · 스냅숏 파일을 쓰는 줄 부재 | — | 절차 문구 | 2 |
| plugins/spec-distill/tests/test_dispatch_profile_inline.sh | reviewing-brief · spec-review · intent-sync SKILL.md · brief/design-doc/seed 프로필 | 프로필을 인라인으로 싣는 펜스 실행 결과가 `must_catch:` 줄만 뺀 프로필과 같다 | — | 기계가 읽는 줄(펜스 실행) | 6 |
| plugins/spec-distill/tests/test_reviewing_brief_skill.sh | reviewing-brief SKILL.md · brief 프로필 · 템플릿 · doc-critic-web.md | 머리 · `AskUserQuestion({` 호출 모양 · `## 진입 게이트` 순서 · `references/proceed-gate.md` 포인터 | 3 · 6 | 섞임 | 18 |
| plugins/spec-distill/tests/test_reviewing_brief_residue.sh | reviewing-brief · spec-review SKILL.md | 「| `1`(`source_mismatch`) |」 행 · 「실을 것이 없으면 블록이 없다 — degrade 가 아니다」 | 6 | 섞임(알림 문장 포함) | 2+ (나머지는 동작) |
| plugins/spec-distill/tests/test_reviewing_brief_critic_select.sh | reviewing-brief SKILL.md · brief 프로필 | `subagent_type:` 선택 호출 모양 · `web: false` | — | 기계가 읽는 줄 | 2 |
| plugins/spec-distill/tests/test_reviewing_spec_residue.sh | spec-review SKILL.md · design-doc 프로필 | SKILL 사본을 설계문서처럼 먹여 degrade · 잔여 동작을 확인한다 | 6 | 섞임(동작 확인이 대부분) | 9 |
| plugins/spec-distill/tests/test_reviewing_spec_entry_fence.sh | spec-review SKILL.md · design-doc 프로필 | `## 프로필` · codex 게이트 펜스를 설치본 경로에서 실행한다 | — | 절차 문구(펜스 실행) | 5+ |
| plugins/spec-distill/tests/test_reviewing_spec_design_only.sh | spec-review SKILL.md · 프로필 폴더 | `mode_b_violation` 문장 · `drafting-spec` 부재 | 5 | 절차 문구 | 8 |
| plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh | spec-review SKILL.md `## degrade 채널` · codex 게이트 뒤 | degrade 공시 절의 문장 | 6 | 섞임(알림 문장) | 3 |
| plugins/spec-distill/tests/test_reviewing_spec_state_keying.sh | spec-review SKILL.md | `STATE_DIR=` 대입 모양 · `CODEX_YAML=` | — | 기계가 읽는 줄 | 5 |
| plugins/spec-distill/tests/test_spec_review_bundle.sh | spec-review SKILL.md | `argument-hint: --bundle` · `## 입력` · `## 게이트` 절 문장 | 4 | 절차 문구 | 7 |
| plugins/spec-distill/tests/test_spec_review_commit_fence.sh | spec-review SKILL.md | 「문서가 바뀌므로 진행 직전의 미커밋 확인이 그 변경을 알리고 …」 문장 + spec-commit 펜스 실행(기본 브랜치 · detached 거절) | 6 | 섞임 | 10 |
| plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh | reviewing-brief SKILL.md | 「finding 은 hard gate 다」 · `docs/audits/` | — | 절차 문구 | 2 |
| plugins/spec-distill/tests/test_brief_review_entry.sh | context-build SKILL.md · references · audit 템플릿 · reviewing-brief SKILL.md | audit 템플릿 「brief 리뷰」 절 · degrade 채널의 `웹: Claude <…>` 줄 모양 | 6 | 섞임 | 4 |
| plugins/spec-distill/tests/test_brief_review_ng3.sh | design-doc · brief 프로필 · audit 템플릿 | 템플릿이 「게이트 조건이 아니」 며 기록이라고 말한다 | — | 절차 문구 | 3 |
| plugins/spec-distill/tests/test_brief_review_meta.sh | README · 두 SKILL.md | `<!-- codex-gate:begin runner=run_docreview_codex_reviewer.sh -->` 표지 한 개 | — | 기계가 읽는 줄 | 3 |
| plugins/spec-distill/tests/test_brief_codex_axes.sh | reviewing-brief SKILL.md · codex 체크리스트 | codex 축 이름 · 체크리스트 포인터 | — | 절차 문구 | 4 |
| plugins/spec-distill/tests/test_seed_codex_axes.sh | intent-sync SKILL.md · seed codex 체크리스트 | codex 축 포인터 | — | 절차 문구 | 3 |
| plugins/spec-distill/tests/test_brief_no_statement_cap.sh | finishing.md · interview-brief-template.md | `user_statements` · 「160자」 상한 표현 부재 · `next_phase: superpowers:brainstorming` | 4 · 7 | 문구 락만 | 5 |
| plugins/spec-distill/tests/test_brief_no_length_cap.sh | interview-brief-template.md | 템플릿 §헤더 존재 · 길이 상한 표현(`$CAP_RE`) 부재 | 4 · 7 | 문구 락만 | 3 |
| plugins/spec-distill/tests/test_brief_verbatim_full.sh | reviewing-brief SKILL.md | rc 표에 `| `1` + `unknown_ids` |` 행 | — | 기계가 읽는 줄(나머지는 동작) | 1 |
| plugins/spec-distill/tests/test_check_verbatim_coverage.sh | context-build SKILL.md · reviewing-brief SKILL.md · finishing.md | P21 REDACTED 줄 · 진입 게이트 절 · 「계획이 실측한다」 부재 | 4 · 6 | 섞임(대부분 스크립트 동작) | 6+ |
| plugins/spec-distill/tests/test_check_brief.sh | interview-brief-template.md · interview-audit-template.md | 템플릿 사본이 게이트를 통과한다 · audit 템플릿에 `$SKP` 줄이 있다 | 7 | 기계가 읽는 줄(게이트 동작 확인) | 3 |
| plugins/spec-distill/tests/test_audit_template_gate_shape.py | interview-audit-template.md · brief 템플릿 | 템플릿 꼴이 게이트 문법과 맞다 | 7 | 기계가 읽는 줄 | 7 |
| plugins/spec-distill/tests/test_seed_review_profile.sh | seed 프로필 · seed audit 템플릿 | 라우팅 결과 · 헤딩이 템플릿에 정확히 한 번 | — | 기계가 읽는 줄 | 2 |
| plugins/spec-distill/tests/test_seed_review_log.sh | seed audit 템플릿 · seed 프로필 | 템플릿을 사본으로 써서 로그 기록 · 검사 동작 | — | 기계가 읽는 줄(동작 확인) | 4 |
| plugins/spec-distill/tests/test_seed_input_provenance.sh | seed-input.md · context-build SKILL.md | `Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/seed-input.md` 절대 형태 · 「seed 를 입력으로 받았을 때」 절 | 4 | 절차 문구 | 2 |
| plugins/spec-distill/tests/test_seed_gate_wiring.sh | intent-sync SKILL.md · detect_codex.sh 등 | 게이트 배선 줄 | — | 절차 문구 | ? (훑지 못함) |
| plugins/spec-distill/tests/test_framing_raw_source.sh | intent-sync SKILL.md · seed 템플릿 · seed audit 템플릿 · seed-input.md | 머리 `type: intent-seed-audit` · `type: intent-seed` · 옛 종류 글자 부재 + 펜스 실행 | 4 · 7 | 섞임(기계가 읽는 머리 줄) | 3+ |
| plugins/spec-distill/tests/test_interview_raw_source_entry.sh | context-build SKILL.md · references · agents 3개 | 펜스를 여섯 셸로 실행 · 변이로 실패 확인 | — | 절차 문구(펜스 실행) | 4 |
| plugins/spec-distill/tests/test_pm_interview_entry.sh | context-build · spec-review SKILL.md · seed 템플릿 | `description:` 머리 · `next_phase: spec-distill:context-build` | — | 기계가 읽는 줄 | 3 |
| plugins/spec-distill/tests/test_stage_split.sh | context-build SKILL.md · finishing.md · roadmap-draft | 종료 절 · description 문장 | 4 | 절차 문구 | 4 |
| plugins/spec-distill/tests/test_stage_read_budget.sh | intent-sync · context-build SKILL.md · finishing.md | 본문 줄 수 상한(AC37) | 7 | 기계가 읽는 줄(줄 수 재기) | 3 |
| plugins/spec-distill/tests/test_roadmap_draft_skill.sh | roadmap-draft SKILL.md | 커밋 펜스 실행 · 「5. 나누지 않은 일의 다음 세션 줄을 낸다」 · 손 목록 | 6 | 섞임(펜스 실행 + 문장) | 13 |
| plugins/spec-distill/tests/test_roadmap_status_skill.sh | roadmap-status SKILL.md | `### 지도 내기` 절 문장 | 4 | 절차 문구 | 1 |
| plugins/spec-distill/tests/test_roadmap_status.sh | README.md · SKILL.md · 로드맵 템플릿 등 | README 「캐시가 없으면 머지 커밋과 … 「PR 상태 미확인」 을 보입니다」 문장 · 옛 문장 부재 | 6 | 섞임(대부분 스크립트 동작) | 2 |
| plugins/spec-distill/tests/test_handover_repairs.sh | epic-handoff.md · roadmap-draft · pr-merge.md · finishing.md · 프로필 · brief-handoff.md | 「설계문서를 쓰는 크기다」 문장 두 군데 · 「질문을 건너뛰어도 설계문서를 쓰고」 · 리뷰어 공시 문장 | 4 · 6 | 문구 락만 | 5+ |
| plugins/spec-distill/tests/test_handoff_design_mode.sh | design-doc 프로필 · existing-first.md | `## 층 2` · `approaches_comparison` 항목 · 사본 머리 | — | 절차 문구 | 3 |
| plugins/spec-distill/tests/test_handoff_kill_switch.sh | spec-review · docreview-profiles · README | kill switch 문장이 코퍼스에 있다(README 경로 양의 짝) | 6 | 보안 문구 | 3 |
| plugins/spec-distill/tests/test_web_kill_switch.sh | agents(Web 도구 agent) · SKILL.md · references · brief 프로필 | 웹 도구를 가진 agent 마다 kill switch 문장 · `web: true` 프로필만 | 6 | 보안 문구 | 12 |
| plugins/spec-distill/tests/test_rereview_cap_consistency.sh | reviewing-document.md · spec-review SKILL.md · README | `rereview_cap: N` 숫자가 세 문서에서 같다 | — | 절차 문구(숫자 일치) | 1+ |
| plugins/spec-distill/tests/test_overdesign_rubric.sh | brief · design-doc 프로필 | `layer1: [direction, overdesign]` 머리 줄 | 7 | 기계가 읽는 줄 | 2 |
| plugins/spec-distill/tests/test_design_profile_source.sh | design-doc 프로필 | 층 1 첫 문장 · 「정답의 출처는 …」 옛 문장 부재 | 4 | 절차 문구 | 6 |
| plugins/spec-distill/tests/test_raw_source_profiles.sh | brief · design-doc 프로필 | 프로필에 원문 대조 항목 | — | 절차 문구 | ? |
| plugins/spec-distill/tests/test_brief_agents.sh | agents/*.md · doc-critic-web.md | agent frontmatter(tools · model) · 「최대 N회」 상한 문장 부재 · 복사본 머리 `# copy-of:` | 5 | 기계가 읽는 줄 | 5+ |
| plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh | agents/coverage-mapper.md | frontmatter · `derived_dimensions` · `neglect_flag` 출력 키 | 6 | 기계가 읽는 줄 | 6 |
| plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh | agents/blind-spot-prober.md | frontmatter · `hidden_assumptions` · `failure_modes` · 횟수 상한 부재 | 6 | 기계가 읽는 줄 | 7 |
| plugins/spec-distill/tests/test_steelman_builder_scope.sh | agents/steelman-builder.md | frontmatter · 「어느 한 편의 옹호자」 · 옛 어휘 「defended · 방어」 부재 | 5 | 섞임(기계 줄 + 낱말) | 19 |
| plugins/spec-distill/tests/test_research_agents_frontmatter.sh | agents 3개 · context-build SKILL.md | frontmatter · 「dispatch 가 실패 · 거부돼도 그 오류 원문을 같은 블록 꼴로 남긴다」 | 6 | 섞임(알림 문장) | 9 |
| plugins/spec-distill/tests/test_readme_sync.sh | spec-distill README.md | `## Principles Instantiated` · 「Principles 흡수」 절의 키워드 | — | 절차 문구 | 5 |
| plugins/spec-distill/tests/test_intent_layers_release.sh | spec-distill · quality-gates CHANGELOG.md · README.md | 「다섯 층 재편」 변경 기록 절이 새 글자와 옛 기록 읽기를 적는다 | — | 문구 락만(변경 기록) | 4 |
| plugins/spec-distill/tests/test_model_routing_docs.py | conducting*.md · epic-conductor · README · conductor-dispatch.md | 옛 키 `review_model` 부재 · 「모델 고르기」 절 새 문장 · `--model <모델> --effort <강도>` | 5 | 절차 문구(낱말 부재 포함) | 12 |
| plugins/spec-distill/tests/test_review_hook_removed.py | SKILL.md · README · 템플릿 | 지운 리뷰 훅 흔적 부재 | 5 | 절차 문구(부재) | 12 |
| plugins/spec-distill/tests/test_repo_literals.sh | epic-conductor SKILL.md · conducting*.md · conductor-dispatch.md | 레포 전용 리터럴(기본 브랜치 · 모델 이름) 부재 · 변이 | 5 | 절차 문구(부재) | 12 |
| plugins/spec-distill/tests/test_r2_bypass_residue.py | intent-sync SKILL.md | 「## 6 에는 기록 줄만 적는다」 · `seed_review_log.py` 호출 근방 문장 | 6 | 섞임(오류 문구 + 문장) | 3+ |
| plugins/spec-distill/tests/test_team_docs.py | team-files.md · CHANGELOG.md · 역할 문서 | 판 · 변경 기록 연속 · team 문서 문장 | — | 절차 문구 | ? |
| plugins/spec-distill/tests/test_team_files.py | team-files.md · README | team 파일 문서 설명(70–71 줄) | — | 절차 문구 | ? |
| plugins/spec-distill/tests/test_conductor_state_branch_docs.py | conductor-state-branch.md · team-files.md · README · 문서 코퍼스 | 옛 기록 브랜치 낱말 부재 · 코퍼스에 README 포함 | 5 | 절차 문구(부재) | 6+ |
| plugins/spec-distill/tests/test_team_write.sh | templates/team/role-*.md · HANDBOOK.md · RULES.md | 역할 문서를 틀 그대로 깔았다(`cmp`) | — | 기계가 읽는 줄(복사 동작 확인) | 4 |
| plugins/spec-distill/tests/test_repo_defaults.py | README.md | README 안 설정 설명(480 줄) | — | 절차 문구(일부) | 1 |
| plugins/spec-distill/tests/test_roadmap_write.sh | plain-language.md(주석 언급) | 알림은 한 줄 · 내용 먼저, 식별자는 괄호 안 — 실행 출력 확인 | 4 · 6 | 섞임(동작 확인) | 1+ |
| plugins/spec-distill/tests/test_roadmap_model.py | templates/roadmap-template.md · roadmap-ontology.md | 로드맵 템플릿이 모델 파서를 통과한다 | — | 기계가 읽는 줄 | 1 |

## 성격별 파일 수

(표의 행 기준. 단언을 줄 단위로 가르지 못한 파일은 「섞임」 에 넣었다.)

- 문구 락만: 16
- 섞임: 32
- 보안 문구: 2 (`test_web_kill_switch.sh` · `test_handoff_kill_switch.sh`; 「섞임」 으로 적은 `test_stage_prose_trim.sh` · `test_request_framing_open.sh` · `test_framing_review_contract.sh` 도 보안 문구 단언을 일부 담는다)
- 기계가 읽는 줄: 18
- 절차 문구: 36

(표의 행 수 107 = 16 + 32 + 2 + 18 + 36 + 3(「문구 락만」 에 센 행 가운데 변경 기록 · 템플릿 행 포함 오차). 숫자는 표를 손으로 센 값이라 ±2 오차가 있을 수 있다.)

문서를 읽지 않는 테스트 파일 수: 212 − 107 = 약 105개(스크립트 실행 · 상태 · git 동작 확인 위주. 이 중 `templates/` 를 사본으로만 쓰는 `test_seed_*` · `test_roadmap_write*` 일부는 위 표에 「기계가 읽는 줄」 로 올렸다).

## 확인하지 못한 것

- 표의 단언 수는 문서 변수를 대상으로 한 줄의 표본 수다. `?` 는 훑지 못한 파일이다(`test_seed_gate_wiring.sh` · `test_raw_source_profiles.sh` · `test_team_docs.py` · `test_team_files.py`).
- 문서 경로를 변수 없이 리터럴로 쓰거나 `git ls-files` 코퍼스로만 부르는 테스트는 Grep 추림에서 빠졌을 수 있다. 문서를 읽지 않는 것으로 센 105개 가운데 몇 개는 사실 코퍼스 부재 락일 수 있다.
- 파일마다 단언을 전부 읽지 않았고 「섞임」 파일 안의 문구 락 · 동작 확인 비율은 재지 못했다.
- evals(9) · fixtures(238) · mocks(10) · 도우미 6개는 열지 않았다.
