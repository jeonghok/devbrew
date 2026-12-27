# E6 발견 처분표 — 앞단과 문서 리뷰 skill

기준은 2026-12-26 의 `main`(`ca0f1c943`)이다. 조사 발견 275건에 재확인 때 더한 3건(새-1 · 새-2 · 새-3)과 E2 가 넘긴 1건(55-RC11)과 E5 가 넘긴 3건(06-RC14 · 06-RC15 · 10-RC9)과 E4 가 넘긴 3건(29-RC2 · 47-RC2 · 46-RC11)과 정비 E7 의 표에 든 2건(41-RC1 · 46-RC16)과 E5 가 공용 절차서만 고치고 남긴 1건(10-RC13)과 E9 준비가 처분이 없다고 알린 2건(53-RC3 · 이슈 #487 의 남은 항목 새-4)을 더한 290건을 209행으로 묶었다. 다른 에픽의 처분표도 세는 번호가 있다 — 표를 더할 때 한 번만 센다: 06-RC14 · 06-RC15 · 10-RC9 · 10-RC13 · 25-RC21 · 31-RC77(E5) · 55-RC11(E2) · 29-RC2 · 46-RC11(E4) · 47-RC2(E4 · E8) · 41-RC1 · 46-RC16(E7). 뿌리가 같은 발견은 한 행이다. 번호의 앞 두 자리는 조사 파일 번호다. 설계는 `docs/superpowers/specs/2026-12-24-front-stage-cleanup-design.md` 다.

- 처분: 고침 170 · 지움 65 · 닫음 37 · 넘김 18.
- PR: PR 1(#583, 버그와 옛 seed) 82건 · PR 2(글과 테스트) 153건 · 이 에픽에서 고칠 것 없음 55건.
- 고치기 직전에 자리를 다시 본다. 줄 번호는 위 커밋의 것이다. 처분이 달라지면 이 표를 같은 PR 에서 고친다.
- 고친 뒤 그 행의 「PR」 칸에 PR 번호를 적는다. 이 표가 E9 에 넘기는 처분 기록이다.
- 「재현됨(R1)」 같은 번호는 맨 아래 「버그 재현」 표의 행이다.

## 가. 옛 seed 와 옛 이름 (#487)

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 55-RC1 | 옛 seed 로 시작하는 판결은 `entry` 의 한 갈래에서만 난다. 그 갈래만 지우면 seed 가 새 요청(`NEW`)으로 읽힌다 | plugins/spec-distill/scripts/interview_state.py:226 | 고침 | 갈래를 `context-state: REJECT` 와 사유 한 줄, 종료 코드 2 로 바꾼다. 그 seed 로 시작한 끝나지 않은 상태 파일은 `candidate:` 줄로 앞에 낸다. 붙여 넣은 옛 seed 도 시작하지 않는다 — `state-file.md` 판결 표의 `NEW` 행에 거절을 먼저 할 일로 적는다. 재현됨(R1) **끝난 자리** — `2807118e3` · `f83644926` · `d8bbff32b` · `b4569f717`. `interview_state.py` 의 `entry` · `refuse_seed`. `state-file.md` 판결 표의 `NEW` 행(`2807118e3`). `interview_state.py` 의 `reject` — 거절 줄은 한 줄이고(`d8bbff32b`), UTF-8 이 아닌 로캘에서도 나온다(`b4569f717`) | #583 |
| 31-RC76 | 이슈 #487 이 걷자고 한 것(seed 스크립트 · 규약 글 · 테스트)이 모두 남아 있다 | plugins/spec-distill/scripts/seed_body.py | 지움 | 아래 행들로 나눠 지운다. 끝난 옛 brief 를 읽는 이름과 기록 템플릿은 남긴다 **끝난 자리** — `87f3566b6` · `6da773927`. `seed_body.py` · `seed_provenance.py` 와 그 전용 테스트를 지우고 `seed_review_log.py` 는 읽기 함수만 남겼다(`87f3566b6`). `seed-input.md` 를 줄였다(`6da773927`). 고치지 않은 자리: `seed_review_log.py` · `seed-input.md` · `interview-seed-audit-template.md` 는 남겼다 — 옛 기록을 읽고 이미 시작한 일을 이어 가는 데 쓴다(설계 「PR 1 의 옛 seed」) | #583 |
| 14-RC7 · 09-RC13 | 기록 파일로 바뀐 뒤에도 컨텍스트 쌓기의 글이 seed 를 기본값으로 말한다. 규약 글 `seed-input.md`, 조사 agent 에 보내는 문구, `SKILL.md` 의 seed 전용 문장이 그렇다 | plugins/spec-distill/skills/context-build/references/seed-input.md · plugins/spec-distill/skills/context-build/SKILL.md:488 | 지움 | `seed-input.md` 는 53줄 가운데 이어 갈 때 쓰는 10줄만 남긴다 — 이어 가는 길은 남기기로 했다(사용자 2026-12-25). `SKILL.md` 에서 seed 로 시작하는 길의 문장을 뺀다. 조사 agent 에 보내는 seed 쪽 설명과 칸 이름 `seed` · `reverify` 는 남긴다(설계 「PR 1 의 옛 seed」 의 「걷는 것과 남기는 것」 표) — 이어 가는 옛 일이 쓰고, 기록으로 시작한 일은 `context-build/SKILL.md` 의 `## coverage-mapper dispatch` 에 있는 「기록으로 시작한 일의 두 칸」 이 바꿔 싣는다 **끝난 자리** — `2807118e3` · `6da773927` · `314898329` · `127873cf6`. `context-build/SKILL.md` 의 seed 로 시작하는 길 · `state-file.md` · `worktree-entry.md`(`2807118e3`). `seed-input.md` · `finishing.md`(`6da773927`). `README.md` 의 옛 seed 안내(`314898329`). `README.md` 의 P21 · P23 항목, `context-build/SKILL.md` 「R2 — 웹 Landscape」 의 「framing」 두 자리, `coverage-mapper.md` 의 보기(`127873cf6`) | #583 |
| 55-RC3 · 14-RC5 · 13-RC8 · 13-RC22 | `seed_provenance.py` 의 `marks` 는 부르는 곳이 없고 `classify` 는 `seed-input.md` 하나만 부른다. `seed_body.py` 는 이 파일만 쓴다 | plugins/spec-distill/scripts/seed_provenance.py:4 · 278 · plugins/spec-distill/scripts/seed_body.py:21 | 지움 | 사용자의 말을 읽는 `user_words_model.py` 가 `parse_reading_line` 을 쓰므로(#538) 그 함수와 상수 셋을 먼저 `seed_review_log.py` 로 옮기고 부르는 곳을 고친다. 그다음 두 파일을 지우고 `shared/settings/brief_body.py` 6 · 473행의 주석을 고친다 **끝난 자리** — `b2d47ae4a` · `87f3566b6` · `6da773927`. `parse_reading_line` 과 상수를 `seed_review_log.py` 로 옮기고 `user_words_model.py` 가 거기서 가져온다(`b2d47ae4a`). `seed_provenance.py` · `seed_body.py` 를 지우고 `brief_body.py` 의 주석 두 곳을 고쳤다(`87f3566b6`). `compression.md` 의 `marks` 를 부르던 글(`6da773927`) | #583 |
| 55-RC4 · 06-RC18 · 13-RC6 · 22-RC1 · 08-RC5 · 09-RC15 | `seed_review_log.py` 의 명령 다섯을 부르는 skill · reference · 스크립트가 없다. 설명도 없어진 seed 리뷰를 말한다 | plugins/spec-distill/scripts/seed_review_log.py:2 · 13 · 354 · 356 | 지움 | 명령과 그 전용 도우미(266–466행)를 지운다. 그러면 쓰는 곳이 없어지는 것도 지운다(설계의 표에 이름이 있다). 읽기 함수 · 정규식 셋과, `user_words.py` 가 쓰는 `one_line` 은 남기고 파일 설명을 다시 쓴다 **끝난 자리** — `87f3566b6`. `seed_review_log.py` 의 명령 다섯과 전용 도우미를 지우고 파일 설명을 다시 썼다 | #583 |
| 13-RC11 | `raw_source.py` 의 명령 `first-cell` · `review-block` 을 부르는 곳이 없다 | plugins/spec-distill/scripts/raw_source.py:7 | 지움 | 명령 둘과 설명 줄을 지운다. 같은 이름의 함수는 쓰이므로 남긴다 **끝난 자리** — `2807118e3` · `314898329`. `raw_source.py` 의 명령 `first-cell` · `review-block` 과 설명 줄(`2807118e3`). `README.md` 의 그 스크립트 설명(`314898329`) | #583 |
| 14-RC1 · 31-RC58 · 55-RC12 · 09-RC14 · 13-RC9 | `interview_state.py seed-audit-for-session` 을 부르는 곳이 없다 | plugins/spec-distill/scripts/interview_state.py:295 · 341 | 지움 | 명령 · `legacy_names.seed_audit_topic` · 그 테스트를 지운다. 이슈 #442 의 8번도 대상이 사라진다 **끝난 자리** — `2807118e3` · `0459ed070`. `interview_state.py` 의 `seed-audit-for-session` 과 `test_interview_state.py` 의 그 테스트(`2807118e3`). `legacy_names.py` 의 `seed_audit_topic` 과 `test_legacy_names.py` 의 그 테스트(`0459ed070`) | #583 |
| 19-RC2 · 13-RC13 · 13-RC14 · 10-RC18 · 52-RC13 | `brief_review_state.py` 의 `--ledger-key` · `framing_degradations` · `suppression` · `direction_reviewer` 는 테스트만 쓴다 | plugins/spec-distill/tests/test_brief_review_state.py:184 · plugins/spec-distill/scripts/brief_review_state.py:9 · 32 · 45 | 지움 | 옵션과 값 셋, 그것만 재는 테스트를 지우고 설명을 고친다 **끝난 자리** — `0459ed070` · `127873cf6`. `brief_review_state.py` 의 옵션과 값 셋 · 파일 설명, `test_brief_review_state.py` 의 그것만 재던 테스트(`0459ed070`). `brief_review_state.py` 의 `cmd_degrade_append` 주석 — 누가 읽는지를 지금대로(`127873cf6`) | #583 |
| 09-RC8 · 52-RC14 · 09-RC9 | 압축 규칙이 덜어 낸 문장을 「표」 에 남기라고 하는데, 그 표는 옛 seed 기록에만 있다. 두 절은 없어진 seed 만들기 단계를 설명한다 | plugins/spec-distill/references/compression.md:15 · 44 | 고침 | 두 절을 지우고 세 물음의 「표에 남긴다」 를 뺀다. `test_distortion_devices.sh` 17–20행이 그 글자를 세 번 요구하므로 함께 고친다 **끝난 자리** — `6da773927`. `compression.md` 의 두 절과 세 물음의 「표에 남긴다」, `test_distortion_devices.sh` 의 그 단언 | #583 |
| 08-RC4 · 13-RC7 · 20-RC7 · 06-RC19 | `interview-seed-audit-template.md` 가 아무도 하지 않는 작성 절차를 지금 일처럼 적는다 | plugins/spec-distill/templates/interview-seed-audit-template.md:6 · 33 · 55 · 65 | 고침 | 파일은 남긴다. 머리에 「옛 기록을 읽을 때만 보는 틀」 이라고 적고 작성 지시를 뺀다. 안내 괄호 글자도 뺀다 — 대조하던 코드(`_template_guidance`)가 명령과 함께 사라진다. 제목 일곱의 글자와 순서, `user_words_model.py` 가 읽는 꼴(`### 받은 글 — ` · `### 라운드 ` · `- 물은 것:` · `- 내가 읽은 것:`)은 그대로다 **끝난 자리** — `87f3566b6` · `0efdf30f2`. `interview-seed-audit-template.md` 의 머리 · 작성 지시 · 안내 괄호 | #583 |
| 31-RC78 | 이슈 #487 의 낡은 글 나머지. `build_brief_bundle.py` 의 주석은 이미 고쳐졌고 옛 type 이름을 쓰는 테스트 입력이 남았다 | plugins/spec-distill/scripts/build_brief_bundle.py:14 | 닫음 | 남은 입력은 옛 기록 읽기를 재는 것이라 둔다. seed 칸을 재는 입력은 위 행들과 함께 사라진다 | — |
| 55-RC14 | 2026-12-08 설계의 AC12 는 옛 seed 진입이 지금과 같게 돈다고 적는다 | docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md:482 | 고침 | 새 설계에 「그 설계의 AC12 를 대신한다」 고 적는다. 끝난 설계문서는 고치지 않는다 **끝난 자리** — `a6c94b8f5`. `2026-12-24-front-stage-cleanup-design.md` 「PR 1 의 옛 seed」 | #583 |
| 55-RC9 | 이어 갈 후보에서 링크를 거르는 확인이 seed 진입으로만 돈다. seed 와 함께 지우면 새 기록 쪽의 보안 확인이 사라진다 | plugins/spec-distill/tests/test_interview_state.py:146 | 고침 | 시작 파일을 `intent-record` 와 `intent_record:` 칸으로 바꿔 옮긴다. 옛 폴더 · 이름 두 꼴 · 겹침 제거 케이스도 함께 옮긴다 **끝난 자리** — `d1ce0fdd3` · `2807118e3`. `test_interview_state.py` 의 링크 후보 · 옛 폴더 · 이름 두 꼴 케이스. `test_resume_candidate_names.sh`(`d1ce0fdd3`) | #583 |
| 55-RC10 | `test_seed_at_path_handoff.sh` 는 이름과 달리 대부분 의도 맞추기의 넘김을 잰다 | plugins/spec-distill/tests/test_seed_at_path_handoff.sh:4 | 고침 | seed 줄만 고치고 파일은 남긴다. 이름은 바꾸지 않는다 **끝난 자리** — `87f3566b6` · `5f82904c5` · `6da773927` · `314898329` · `127873cf6`. `test_seed_at_path_handoff.sh` 의 옛 seed 모양 · 틀 · `seed-input.md` 단언(`87f3566b6` · `5f82904c5` · `6da773927` · `314898329`). `test_seed_at_path_handoff.sh` 의 머리 설명(`127873cf6`) | #583 |
| 21-RC15 · 21-RC5 | `test_r2_bypass_residue.py` 가 부르는 곳 없는 seed 명령과 끝난 설계문서의 글자를 잰다 | plugins/spec-distill/tests/test_r2_bypass_residue.py:1 · 30 | 지움 | seed 명령을 돌리는 클래스 아홉을 지운다. 남는 함수를 재는 케이스 셋은 옮긴다. 끝난 설계문서를 읽는 단언도 그 안에 있다 **끝난 자리** — `87f3566b6` · `d1ce0fdd3`. `test_r2_bypass_residue.py` 의 seed 클래스 아홉과 끝난 설계문서를 읽던 단언(`87f3566b6`). 남는 함수를 재는 케이스 셋을 `test_raw_source_text.py` 로 옮겼다(`test_lone_cr_is_kept` · `test_one_line_collapses_every_line_break` · `test_headings_inside_a_code_block_are_still_sections`)(`d1ce0fdd3`) | #583 |
| 21-RC16 | 의도 맞추기 테스트 둘이 이제 만들지 않는 seed · audit 의 이름과 절차를 글자로 요구한다 | plugins/spec-distill/tests/test_request_framing_entry.sh:63 | 지움 | 그 단언을 지운다 **끝난 자리** — `68ee1d163` · `6da773927` · `127873cf6`. `test_request_framing_entry.sh` 의 그 단언(`68ee1d163` · `6da773927`). `test_request_framing_open.sh` 의 그 단언(`68ee1d163`). `test_request_framing_open.sh` 의 이름 조회 설명 한 줄(`127873cf6`) | #583 |
| 55-RC11 (E2 가 넘긴 몫) | `docs/removed-tests.md` 의 다섯 줄이 「지금 지키는 것」 으로 이 PR 이 지울 옛 seed 테스트를 든다 | docs/removed-tests.md:214 · 238 · 377 · 388 · 389 | 고침 | 다섯 줄은 고치지 않는다 — 그 파일 5행이 그 칸은 적은 때의 사실이고, 지워졌으면 그 이름으로 다시 찾으라고 한다. 지우는 테스트마다 파일 끝에 새 줄을 더해 다시 찾았을 때 나오게 한다 **끝난 자리** — `6da773927`. `removed-tests.md` 끝에 지운 테스트 여섯 파일마다 새 줄을 더했다. 앞의 다섯 줄은 그대로다 | #583 |
| 22-RC16 | `test_seed_review_log.sh` 가 제목 수를 여섯이라고 적었다(실제 일곱) | plugins/spec-distill/tests/test_seed_review_log.sh:29 | 고침 | 남기는 확인(제목 목록이 틀과 같은가)으로 옮기며 개수를 뺀다 **끝난 자리** — `87f3566b6`. `test_seed_review_log.sh` 의 개수를 적은 두 자리 | #583 |
| 22-RC21 | `test_seed_input_provenance.sh` 의 guards 줄이 읽지 않는 파일을 든다 | plugins/spec-distill/tests/test_seed_input_provenance.sh:2 | 지움 | 재는 글이 대부분 사라져 파일째 지운다. 남는 `S1` 규칙은 `test_conducting_interview_stage.sh` 가 이미 잰다 **끝난 자리** — `2807118e3` · `87f3566b6`. `test_seed_input_provenance.sh` 를 파일째 지웠다 | #583 |
| 31-RC79 · 09-RC2 · 26-RC16 · 31-RC80 · 09-RC3 · 50-RC8 | 의도 맞추기의 워크트리 절이 이 skill 에 없는 절과 파일(`## 확산` · `## 상태` · audit · seed)로 말하고, 앞의 대응 목록으로 바꿔 읽게 한다. 이름 조회 출력도 없는 audit 절에 적으라고 한다 | plugins/spec-distill/skills/intent-sync/SKILL.md:84 · 86 · 164 · 263 · plugins/spec-distill/tests/test_context_worktree_entry.sh:176 | 고침 | 절을 지금 이름으로 고쳐 쓰고 대응 목록을 지운다. 물음과 순서는 그대로 둔다. 옛 글자를 요구하는 테스트를 같은 커밋에서 고친다 **끝난 자리** — `68ee1d163` · `2807118e3` · `127873cf6`. `intent-sync/SKILL.md` 의 「워크트리 — 진입 직후」 절과 걸음 3 의 이름 조회 블록, `test_context_worktree_entry.sh` · `test_request_framing_entry.sh` · `test_request_framing_open.sh` 의 옛 단언(`68ee1d163`). `worktree-entry.md` 의 옛 audit 「## 5. degrade」 를 읽는 갈래(`2807118e3`). 이름 조회 블록의 표지를 `name-lookup-web` 으로 바꿨다(`intent-sync/SKILL.md` 와 그것을 읽는 `test_request_framing_open.sh`)(`127873cf6`) | #583 |
| 20-RC6 | 워크트리 테스트의 라벨이 의도 맞추기가 지금 audit §5 에 거절을 적는다고 한다 | plugins/spec-distill/tests/test_context_worktree_entry.sh:176 | 고침 | 위 행과 함께 라벨을 고친다. 그 기록을 읽던 갈래(`worktree-entry.md` 34–40행)와 그 케이스는 지운다 **끝난 자리** — `68ee1d163` · `2807118e3`. `test_context_worktree_entry.sh` 의 그 라벨과 단언, `intent-sync/SKILL.md` 의 고쳐 읽기 목록(`68ee1d163`). `worktree-entry.md` 의 거절 기록을 읽는 갈래와 `test_context_worktree_entry.sh` 의 그 케이스(`2807118e3`) | #583 |
| 31-RC71 · 09-RC25 | 새 워크트리가 origin 에서 갈라진다는 근거가 설정에 따라 틀린다(#480 의 4번). 「워크트리 없음」 을 옛 audit 에서 읽는 줄도 남았다 | plugins/spec-distill/skills/context-build/references/worktree-entry.md:88 | 고침 | 그 근거가 든 seed 복사 문장을 통째로 지우고 audit 을 읽는 줄을 뺀다 **끝난 자리** — `2807118e3` · `68ee1d163` · `cdd22d4b3` · `87f3566b6` · `127873cf6`. `worktree-entry.md` 「만들고 시작」 의 그 문장과 옛 audit 을 읽는 줄(`2807118e3`). `worktree-entry.md` 「언제」 표, `intent-sync/SKILL.md` 의 「기본 base 엔 안 들어온다」(`68ee1d163`). `finishing.md` 의 「커밋 입력 부재」 문장(`cdd22d4b3`). `interview-seed-audit-template.md` 의 「워크트리 없음」 자리(`87f3566b6`). `context-build/SKILL.md` 3.6 과 `worktree-entry.md` 「언제」 표의 「이미 워크트리를 물었다」 — 도구가 없으면 묻지 않으므로 물을지를 의도 맞추기가 정했다고 고쳤다. 다시 묻지 않는 동작은 그대로다(`127873cf6`) | #583 |
| 31-RC86 | `worktree-entry.md` 의 「언제」 표에 겹치는 행이 둘 있다(#488) | plugins/spec-distill/skills/context-build/references/worktree-entry.md:5 | 고침 | 한 행은 「기록을 경로로 받지 않은 `NEW`」 로 좁히고 옛 seed 행은 지워 겹침을 없앤다 **끝난 자리** — `68ee1d163` · `2807118e3`. `worktree-entry.md` 「언제」 표. 고치지 않은 자리: 이슈 #488 의 나머지는 PR 2 가 머지된 뒤 남긴 것마다 까닭을 적어 닫는다(설계 「상류 · 하류 연계」) | #583 |
| 26-RC27 | 의도 맞추기와 워크트리 글이 기본 브랜치를 맨 `git symbolic-ref` 로 찾는다. 같은 파일의 다른 자리는 `repo_defaults.py` 를 쓴다 | plugins/spec-distill/skills/intent-sync/SKILL.md:114 | 고침 | 두 펜스를 `repo_defaults.py default-branch` 로 맞춘다. `merge_prep.py` 쪽은 E7 의 파일이라 넘긴다 **끝난 자리** — `717cf3c61`. `intent-sync/SKILL.md` 워크트리 절과 `worktree-entry.md` 「질문」 의 커밋 수 펜스, `test_context_worktree_entry.sh` 의 `count_fence` 케이스. 고치지 않은 자리: `scripts/merge_prep.py` 의 `current_ends` · `skills/epic-conductor/references/merge-prep.md` 의 「기본 브랜치 합치기」 · `references/redecompose.md` 의 `default-branch`(`--check-remote` 없음). 셋 다 정비 E7 의 경로 예약 안이라 E7 에 넘긴다(설계 「미룸」) | #583 |
| 31-RC74 | 로컬 커밋 수를 세는 펜스를 돌려 보는 테스트가 없고, 앞 반복의 설정에 기대며, 머리 설명이 모자란다(#480 의 11 · 13 · 14번) | plugins/spec-distill/tests/test_context_worktree_entry.sh:131 | 고침 | 케이스 하나를 더하고 설정을 케이스 안으로 옮기고 설명 두 줄을 고친다 **끝난 자리** — `717cf3c61`. `test_context_worktree_entry.sh` 의 로컬 커밋 수 펜스 케이스 · 케이스 안의 설정 · 머리 설명 두 줄 | #583 |
| 31-RC75 | 끝내기 커밋 테스트의 빈칸(#480 의 10번)은 seed 경우만 남았다 | plugins/spec-distill/tests/test_finish_commit_roadmap.sh:362 | 닫음 | seed 로 시작한 상태 파일을 이어 갈 때만 도는 갈래다. 새로 시작하는 일은 이 갈래에 오지 않아 새 케이스를 더하지 않는다 | — |
| 55-RC2 · 55-RC8 | `raw_source.py` · `seed_review_log.py` · `check_verbatim_coverage.first_cell` 은 새 기록과 끝난 옛 brief 도 쓴다 | plugins/spec-distill/scripts/record_source.py:48 · plugins/spec-distill/scripts/check_verbatim_coverage.py:359 | 닫음 | 그대로 남긴다. 고칠 것이 아니라 걷는 폭의 한계다 | — |
| 55-RC6 | 옛 이름 대응(`legacy_names.py`)은 끝난 옛 brief 와 상태 파일을 읽는 도구 대부분이 쓴다 | shared/settings/legacy_names.py:43 | 닫음 | 그대로 남긴다. `seed_audit_topic` 과, 테스트만 쓰는 `head_keys` 를 지운다 | — |
| 55-RC7 | seed 로 시작한 상태 파일 14개에 모두 짝 brief 가 있다 | docs/superpowers/intent/ · docs/superpowers/interview/ 의 `*.state.md` | 닫음 | 고칠 것이 아니라 걷어도 되는 근거다. 진행 중인 일이 0 이다. 다른 레포는 알 수 없다 | — |
| 31-RC77 (E5 가 넘긴 몫) | `seed_review_log.py` 2행의 설명이 낡았다. quality-gates 테스트 쪽은 이미 고쳐졌다(PR #557) | plugins/spec-distill/scripts/seed_review_log.py:2 | 고침 | 설명을 위 행에서 다시 쓴다 **끝난 자리** — `87f3566b6`. `seed_review_log.py` 의 파일 설명 | #583 |
| 새-4 (이슈 #487) | `seed:` 칸과 `intent_record:` 칸이 함께 적힌 상태 파일은 brief 의 첫 칸이 기록과 대조되지 않고 지나간다 | plugins/spec-distill/scripts/check_verbatim_coverage.py 의 `first_cell` | 닫음 | 두 칸을 함께 적는 길이 없다. 새 상태 파일은 `seed:` 를 늘 `없음` 으로 적고, `state-file.md` 의 「처음 만들 때」 가 둘을 함께 적지 말라고 한다. 상태 파일의 머리를 적는 스크립트는 `interview_state.py migrate-legacy` 하나이고 `seed:` 만 적는다. 커밋된 상태 파일 29개에 둘을 함께 적은 것이 없다(2026-12-28) | — |

## 나. 버그와, 적힌 대로 하면 실패하는 글

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 09-RC1 | 사용자가 일찍 끝낼 때 적으라는 근거 글에 원문 번호가 없다. 그대로 적으면 brief 구조 검사가 실패한다 | plugins/spec-distill/skills/context-build/SKILL.md:638 | 고침 | `사용자-승인 박제(@S<n>)` 로 바꾸고, 그 번호가 끝내자고 한 사용자 발화라고 적는다. 재현됨(R4) **끝난 자리** — `27438755e`. `context-build/SKILL.md` 의 일찍 끝내기 문단, `test_check_brief.sh` 의 그 글자를 넣는 케이스 | #583 |
| 46-RC2 | 조사 agent 를 띄우지 못한 이유를 끝낼 때 audit §2 에 적으라고만 하고, 그때까지 적어 둘 곳을 말하지 않는다. 이유가 빠지면 구조 검사가 막는다 | plugins/spec-distill/skills/context-build/SKILL.md:460 · plugins/spec-distill/skills/context-build/references/finishing.md:128 | 고침 | 이유를 상태 파일의 `## audit §2 대기 줄` 에 적고 마무리가 옮기게 한다. 마무리도 같은 줄을 스스로 만들므로(128–137행) 대기 줄이 있으면 그것을 쓰라고 함께 고친다. 이유 없이 0 이면 검사가 실패하는 것은 재현됨(R5) **끝난 자리** — `27438755e` · `6da773927` · `cfbdc0a32`. `context-build/SKILL.md` 의 조사 주장 계약 블록과 coverage-mapper 절(`27438755e`). `finishing.md` Step A 4(`6da773927` · `cfbdc0a32`). `state-file.md` · `saturation.md`(`6da773927`) | #583 |
| 43-RC5 | 템플릿의 예시 이름이 새 꼴(`-context`)로 고정돼, 옛 꼴로 이어 쓰면 틀린 audit 이름을 베낀다 | plugins/spec-distill/templates/interview-audit-template.md:3 | 고침 | `<줄기>` 자리표로 바꾼다(audit 틀 3 · 17행, brief 틀 10행). 재현됨(R6) **끝난 자리** — `27438755e`. `interview-audit-template.md` 두 자리 · `interview-brief-template.md` 한 자리, `test_audit_template_gate_shape.py` 의 기대값 | #583 |
| 09-RC12 | 비밀값을 다른 꼴로 가리면 마지막에 사용자가 판정한다고 적었지만, 실제로는 그보다 앞선 brief 리뷰 진입에서 막힌다 | plugins/spec-distill/skills/context-build/SKILL.md:173 | 고침 | 「리뷰 진입에서 막힌다」 로 고친다. 재현됨(R7) **끝난 자리** — `27438755e`. `context-build/SKILL.md` 의 「Secret 기록 금지」 문단 | #583 |
| 10-RC1 | 첫 칸이 의도 맞추기 기록과 다를 때의 복구 길(`record_source.py place`)이 표에 없다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:262 | 고침 | 원인과 복구 명령을 표의 그 행에 더한다. 코드를 읽어 확인했고 돌려 보지는 않았다 **끝난 자리** — `b3de92be8` · `4e7410fe1`. `reviewing-brief/SKILL.md` 의 `1`(`first_cell`) 행(`b3de92be8`). `test_reviewing_brief_residue.sh` 의 짝 단언(`4e7410fe1`) | #583 |
| 43-RC7 | 로드맵 폴더가 링크라서 거절돼도, 결과물이 틀렸을 때의 길 둘을 권한다. 그 길로는 풀리지 않는다 | plugins/spec-distill/skills/roadmap-draft/SKILL.md:65 · 308 | 고침 | 사유가 「링크를 거친다」 면 폴더 배치 문제라고 보이고 멈춘다고 두 자리에 적는다. 재현됨(R11) **끝난 자리** — `0b3454379`. `roadmap-draft/SKILL.md` 의 `roadmap-entry: STOP` 행과 「되돌아가는 길」 둘째 갈래 | #583 |
| 13-RC1 | 의도 맞추기 기록으로 시작한 결과물에서도 로드맵 잡기가 「원자료: 없음」 이라고 한다. 기록이 커밋되지 않았어도 통과한다 | plugins/spec-distill/skills/roadmap-draft/SKILL.md:75 · 77 · 171 · plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:56 | 고침 | 진입 검사가 상태 파일의 `intent_record:` 를 읽어 경로를 보이고, 커밋되지 않았으면 멈춘다. 기록이 없음 · 링크 · 작업 트리 밖 · 종류 다름이면 사유를 말하고 멈춘다. 읽을 절 이름(77행)은 새 기록에 없으므로 기록용 문장을 따로 적고, 손 커밋 목록(171행)과 PR 본문(`pr-merge.md` 56–78행)도 맞춘다. 재현됨(R10) **끝난 자리** — `937d0f9f9` · `a00b62f6f` · `0b3454379` · `e1cdf1df2` · `ad9735abd`. `roadmap_draft_entry.py` 의 `run`(`937d0f9f9` · `a00b62f6f`). `roadmap-draft/SKILL.md` 「1. 읽기」 · 「6. 커밋」 과 `pr-merge.md` 의 PR 본문(`0b3454379`). `roadmap_draft_entry.py` 의 `main` — 기록 경로와 멈춤 줄이 UTF-8 이 아닌 로캘에서도 나온다(`e1cdf1df2`). `_run_err` · `_as_path` — 하위 스크립트의 사유와 원자료 경로도 깨지지 않는다(`ad9735abd`) | #583 |
| 42-RC2 · 43-RC14 | 머지 명령이 실패한 뒤 PR 상태까지 읽지 못하면 「머지하지 않았다」 고 단정한다. 실제로는 머지됐을 수 있다 | plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:199 · 208 | 고침 | 읽은 값이 비면 「머지됐는지 확인하지 못했다」 로 낸다. 자동 머지를 기다리는 갈래(199행)의 「아직 머지되지 않았다(… 읽지 못함)」 도 같다. 재현됨(R15) **끝난 자리** — `cdd22d4b3` · `48265ad52`. `pr-merge.md` 의 `roadmap-merge` 펜스와 걸음 3 의 글. `test_finish_pr_merge.sh` 가 끝낸 `gh` 가 사라지기를 기다린 뒤에 본다(`48265ad52`) | #583 |
| 45-RC1 | 로드맵 형식이 깨지면 이웃 에픽을 셀 수 없는데도 「이웃 에픽 없음」 이라고 한다 | plugins/spec-distill/scripts/spec_review_bundle.py:160 | 고침 | 형식 오류가 있으면 「셀 수 없음: <사유>」 로 낸다. 재현됨(R12) **끝난 자리** — `2e0c94db5` · `a9eec9226`. `spec_review_bundle.py` 의 `neighbors`. 형식 오류가 있어도 찾은 이웃의 결정은 그대로 내고, 하나도 찾지 못했을 때만 「셀 수 없음」 이다 | #583 |
| 13-RC3 | `--bundle` 의 거절 글이 받는 종류를 둘만 댄다. 실제로는 team 과제 파일(`job`)도 받는다 | plugins/spec-distill/scripts/spec_review_bundle.py:78 | 고침 | 거절 글에 `job` 을 더한다. PR #526 은 글만 고쳤다. 재현됨(R13) **끝난 자리** — `2e0c94db5`. `spec_review_bundle.py` 의 `entry` 거절 글 | #583 |
| 12-RC3 | `roadmap_write.py` 의 다른 명령이 실패해도 「로드맵을 쓰지 않았다」 고 한다 | plugins/spec-distill/scripts/roadmap_write.py:722 | 고침 | 대상을 대지 않는 「쓰지 않았다 — 」 로 바꾼다. 그 글자를 재는 `test_team_sync.sh` 237행 · `test_team_write.sh` 717 · 1654 · 1657행을 함께 고친다. 재현됨(R14) **끝난 자리** — `543188f2f`. `roadmap_write.py` 의 `main`, `test_team_sync.sh` · `test_team_write.sh` 의 네 단언 | #583 |
| 43-RC8 | 권한이 없거나 이름이 너무 길면 `raw_source.py` 가 약속한 한 줄 대신 파이썬 오류 전체를 낸다 | plugins/spec-distill/scripts/raw_source.py:504 | 고침 | `main` 의 예외 처리에 `OSError` 를 더해 한 줄과 종료 코드 2 로 끝낸다. 재현됨(R8) **끝난 자리** — `918fc5527` · `9cb52d62d` · `a00b62f6f` · `d8bbff32b` · `e327325fc` · `e1cdf1df2`. `raw_source.py` 의 `main`(`918fc5527`). `raw_source.py` 의 `_is_file` — 3.14 에서도 「없다」 로 읽지 않는다(`9cb52d62d` · `a00b62f6f`). `raw_source.py` 의 `_err` — 경로에 줄바꿈이 있어도 사유는 한 줄이다(`d8bbff32b`). `print_placed`(`e327325fc`)와 `main`(`e1cdf1df2`) — UTF-8 이 아닌 로캘에서도 판결 줄이 나온다 | #583 |
| 31-RC57 | 이어 갈 후보를 거를 때 이름부터 봐서, 관계없는 기록의 파일도 「후보에서 뺐다」 고 알린다(#442 의 4번) | plugins/spec-distill/scripts/interview_state.py:32 | 고침 | 이름 검사와 짝 파일의 링크 검사(150–157행)를 「이 기록의 상태 파일인가」 확인 뒤로 옮긴다. 상태 파일 자신이 링크인지 보는 첫 검사는 그대로 맨 앞이다. 이슈가 권한 「멈추기」 까지는 하지 않는다. 재현됨(R2) **끝난 자리** — `088853379`. `interview_state.py` 의 `resume_candidates`. 고치지 않은 자리: 이 기록 자신의 상태 파일 이름이 허용 글자 밖이면 지금도 알림 한 줄을 내고 새로 시작한다 — 이슈가 권한 「멈추기」 까지는 하지 않기로 했다 | #583 |
| 31-RC82 | git 이 답하지 못한 때도 「다른 작업 트리에 있다」 고 단정한다(#488) | plugins/spec-distill/scripts/interview_state.py:81 | 고침 | git 이 실패하면 「작업 트리를 확인하지 못했다」 로 낸다. 재현됨(R3) **끝난 자리** — `088853379` · `0b19f9c66` · `7aa32f773` · `c0d6a772b`. `interview_state.py` 의 `unchecked_tree_reason` 과 `cmd_entry` 의 기록 갈래(`088853379`). `interview_state.py` `cmd_entry` 의 상태 파일 갈래와 `record_source.py` 의 `_check_target`(`0b19f9c66`). `record_source.py` 의 `recorded`(`7aa32f773`). `..` 과 링크의 까닭은 git 이 거부해도 그대로 낸다 — `cmd_entry` 의 상태 파일 갈래 · `_check_target` 과 `state_path.py` 의 `OUTSIDE_REASONS`(`c0d6a772b`). 고치지 않은 자리: 옛 seed 를 찾는 `raw_source.py` 의 `locate_from_state` 는 둘째 PR 로 미뤘다 — 고치면 판결과 첫 칸의 라벨이 바뀐다(설계 「미룸」) | #583 |
| 31-RC72 | git 이 거부한 이유를 숨기고 「git 저장소가 아니다」 라고 한다(#480 의 6 · 7번) | plugins/spec-distill/skills/intent-sync/SKILL.md:323 · plugins/spec-distill/skills/context-build/references/finishing.md:628 · plugins/spec-distill/skills/context-build/references/worktree-entry.md:27 · plugins/spec-distill/skills/roadmap-draft/SKILL.md:184 · plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:29 · 146 · 225 · plugins/spec-distill/skills/spec-review/SKILL.md:900 | 고침 | git 이 저장소가 아니라고 답한 때만 지금 글자를 내고, 그 밖의 실패는 「작업 트리를 확인하지 못했다」 와 git 의 말을 낸다. 같은 단정을 하는 `roadmap_draft_entry.py` 185–189행과 `state_path.py` 358–360 · 391–412행, `roadmap_write.py` 85–92행도 함께 고친다(2026-12-26 사용자). 재현됨(R16) **끝난 자리** — `717cf3c61` · `cdd22d4b3` · `543188f2f` · `28552ae75` · `937d0f9f9` · `dfdb6dece` · `6979ea90e` · `2ce98c408` · `181da2b3c` · `dc2f3eedc` · `da577d536` · `000941af4` · `d4e6f12c6` · `5bbaae62d` · `16f6a4691` · `1c2a655e9` · `bcbfd803a` · `381961b22`. `worktree-entry.md` · `intent-sync/SKILL.md` 의 펜스(`717cf3c61`). `finishing.md` · `roadmap-draft/SKILL.md` · `pr-merge.md` 셋의 펜스(`cdd22d4b3`). `spec-review/SKILL.md` 의 펜스와 `roadmap_write.py` 의 `git_top`(`543188f2f`). `state_path.py` 의 `git_tree` · `interview_state_path` · `payload_root`(`28552ae75`). `roadmap_draft_entry.py`(`937d0f9f9`). `single_roadmap.py` 의 `leader-usable` 사유(`dfdb6dece`). 펜스 여덟이 pipefail · errexit 를 켠 셸에서도 git 의 말을 잃지 않는다(`6979ea90e`). `state_path.py` 가 git 이 낸 경로를 로캘의 글자표로 풀지 않는다(`2ce98c408`, 케이스 `16f6a4691` · `1c2a655e9`). `holder_history.py` 의 사본 `state_root` 도 같다(`bcbfd803a`). `state_path.py` 의 `payload-root` · `state-root-for` 가 확인하지 못한 폴더를 밖이라고 하지 않는다(`181da2b3c`, 케이스 `5bbaae62d`). `intent-sync/SKILL.md` · `finishing.md` · `roadmap-draft/SKILL.md` · `spec-review/SKILL.md` 의 커밋 펜스 넷이 브랜치를 읽지 못한 것을 「detached HEAD」 라고 하지 않는다. `reviewing-brief/SKILL.md` 의 머리와 `finishing.md` · `roadmap-draft/SKILL.md` · `pr-merge.md` 의 자리 검사도 확인하지 못한 것을 아니라고 단정하지 않는다(`dc2f3eedc` · `da577d536` · `000941af4`, 기대 `d4e6f12c6`). 펜스 여덟이 한글 경로가 든 git 의 말을 EUC-KR 로캘에서도 끝까지 싣는다(`381961b22`). 고치지 않은 자리: `worktree-entry.md` 의 `context-worktree-check` 펜스와 `pr-merge.md` 의 펜스 셋은 `git branch --show-current` 의 실패를 아직 빈 값으로 넘긴다. 앞의 것은 detached HEAD 처럼 물을 것으로 판결하고(`ASK`), 뒤의 셋은 「지금 브랜치(없음)나 기본 브랜치를 가르지 못했다」 로 멈춘다. 둘 다 detached HEAD 라고 말하지는 않는다 | #583 |
| 42-RC10 | 에픽 묶음에 같은 위험이 두 번 실리고, 원문의 들여쓰기 네 칸이 두 칸으로 바뀐다 | plugins/spec-distill/scripts/roadmap_render.py:418 | 고침 | `K` 번호로 겹침을 거르고 들여쓰기를 그대로 둔다. 재현됨(R17) **끝난 자리** — `9fab37ec1` · `5a7d72cf4` · `b9c68f6a1`. `roadmap_render.py` 의 `bundle_parts` · `_section4_index`. `_section4_index` 가 들여 쓴 첫 「웹 근거」 줄의 들여쓰기도 지킨다(`b9c68f6a1`) | #583 |
| 31-RC70 | 끝내기 글의 세 문장이 어긋난다(#480 의 1 · 2 · 3번). 파일이 없을 때도 「자리표를 채워」 라 하고, 나눈 일 칸에는 다시 돈다는 말이 없고, 커밋 없음 줄이 서로 부딪친다 | plugins/spec-distill/skills/context-build/references/finishing.md:579 · 587 · 603 · 610 · 675 | 고침 | 이슈가 제안한 문장으로 고친다 **끝난 자리** — `cdd22d4b3`. `finishing.md` 의 「커밋 입력 부재」 · 「나눈 일 — 기타 칸」 · 커밋 펜스 앞 글 | #583 |
| 43-RC9 | 나눈 일에서 codex 를 이유만 적고 건너뛰면 막는 곳이 없는데, 구조 검사가 받친다고 적었다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:179 | 고침 | 「적힌 건너뜀 줄은 구조 검사가 막는다」 로 좁힌다 **끝난 자리** — `b3de92be8`. `reviewing-brief/SKILL.md` 의 「건너뜀 — 모델 판단」 | #583 |
| 10-RC2 · 52-RC2 · 29-RC6 | 리뷰 진입 검사는 은퇴한 이름을 알리기만 하는데, 그 스크립트가 깨지면 리뷰 전체가 멈춘다. 은퇴한 이름을 알리는 자리도 둘(표와 이 스크립트)로 갈렸다 | plugins/spec-distill/skills/spec-review/SKILL.md:49 · plugins/spec-distill/scripts/review_entry.py:15 | 고침 | 이름 일곱을 `switches.md` 표로 옮기고 스크립트와 펜스를 지운다(사용자 2026-12-25). 알림은 표를 읽는 사전 검사가 낸다. 함께 고칠 테스트와 글은 설계의 표에 있다 **끝난 자리** — `5520fb83e` · `7c67c332a`. `switches.md` 와 `README.md` 의 표에 「은퇴」 네 행(이름 일곱), `review_entry.py` · `test_review_entry.py` 삭제, `spec-review/SKILL.md` 의 「진입 검사」 절(`5520fb83e`). `removed-tests.md` 의 함께 사라진 확인(`7c67c332a`) | #583 |
| 29-RC7 | README 가 `SKIP_AUTOREVIEW` 를 「읽는 곳이 없다」 고 하지만 알림을 내려고 읽는다 | plugins/spec-distill/README.md:453 | 고침 | 「은퇴한 스위치」 절을 표를 가리키는 한 줄로 바꿔 이 문장도 함께 없앤다 **끝난 자리** — `5520fb83e`. `README.md` 의 「은퇴한 스위치」 절 | #583 |
| 새-3 | 진짜 `## 6. 리뷰 결정` 절이 없는 옛 기록에서, 원문의 코드 블록에 심은 `## 6` 과 결정 줄이 사용자의 결정으로 읽힌다 | plugins/spec-distill/scripts/raw_source.py:336 | 고침 | `decision_lines` 가 고른 제목 줄이 **닫힌** 코드 블록 안이면 읽지 않고 「확인하지 못했다」 는 사유로 거절한다. `section6.fence_spans_in` 을 그대로 쓴다. 닫히지 않은 코드 블록이 제목을 덮는 정직한 기록은 지금처럼 읽는다. 재현됨(R21) **끝난 자리** — `918fc5527` · `2807118e3` · `0b3454379` · `786ff0696` · `13a0e0b88` · `30748fe97` · `7183aed4c` · `872b81ba8` · `50bddb78a`. `raw_source.py` 의 `_refuse_fenced_decision_heading` · `decision_lines`(`918fc5527`). `state-file.md`(`2807118e3`). `roadmap-draft/SKILL.md` 의 같은 기준(`0b3454379`). 재는 방법이 바뀌었다(`50bddb78a`): `section6.fence_spans_in` 으로 안팎을 재는 대신, 제목 앞에 코드 블록 표시가 있고 뒤에 닫는 꼴의 줄이 있으면 거절한다. 목록 · 들여쓰기 · HTML 블록이 그 판정을 뒤집어 심은 줄이 읽혔기 때문이다 | #583 |

## 다. README 와 의존 문서

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 28-RC1 · 09-RC7 · 22-RC33 · 25-RC13 · 25-RC20 | 뜻을 적은 문서가 지워진 원칙 번호(Law · P · AP 따위)가 README · skill · reference · agent 에 근거로 남아 있다. 같은 P21 이 자리마다 다른 뜻으로 쓰인다 | plugins/spec-distill/README.md:70 · 99 · plugins/spec-distill/references/trivia-escape.md:3 · plugins/spec-distill/agents/blind-spot-prober.md:42 · plugins/spec-distill/agents/steelman-builder.md:66 | 고침 | 번호를 빼고 필요한 자리에는 뜻을 짧게 적는다. 자리와 짝 테스트는 설계의 표에 있다. README 의 절 제목은 `docs/plugin-authoring.md` 가 요구하므로 둔다 | PR 2 |
| 25-RC21 (E5 가 넘긴 몫) | agent 소개 글에 `Law 2` 꼬리표가 붙어 있다 | plugins/spec-distill/agents/ 의 blind-spot-prober · coverage-mapper · integration-reviewer · open-researcher · repo-researcher · saturation-judge · steelman-builder | 고침 | 꼬리표만 뺀다. 「읽기 전용」 이라는 말과 도구 목록은 그대로 둔다. 문서 리뷰어 셋은 E5 가 한다 | PR 2 |
| 08-RC3 · 27-RC21 | README 가 지금 `CLAUDE.md` 에 없는 절을 출처로 든다 | plugins/spec-distill/README.md:83 · 155 · 162 | 고침 | 출처 이름을 떼고 규칙만 남긴다 | PR 2 |
| 29-RC2 · 47-RC2 (E4 가 넘긴 몫) | 끄기 변수 안내가 설정 `env` 칸의 값이 Bash 로 도는 스크립트에 닿는지 「재지 않았다」 고 적는다. quality-gates README 는 같은 것을 잰 범위까지 적는다 | plugins/spec-distill/README.md:396 | 고침 | 그 한 문장을 quality-gates README 의 「끄기 변수를 주는 두 길」 처럼 잰 범위(Claude Code 2.1.303 · 헤드리스, 대화형 세션은 재지 않음)로 바꾼다(`6d935a663`). 확인하는 법과 「같은 환경을 물려받는다는 전제에 선다」 는 문장은 둔다. 2026-11-18 설계의 「재지 않았다고 적는다」(47-RC2)를 이 문장이 대신한다 | PR 2 |
| 08-RC11 | 쓰기 도구 없는 agent 목록이 여덟만 든다(빠진 것은 integration-reviewer · steelman-builder 둘이다) | plugins/spec-distill/README.md:79 | 고침 | 이름을 늘어놓지 않고 `agents/*.md` 의 `tools:` 를 가리킨다 | PR 2 |
| 08-RC8 · 16-RC10 | agent 수와 면제 수가 틀렸다 | plugins/spec-distill/README.md:84 | 고침 | 개수를 빼고 면제 목록이 있는 스크립트를 가리킨다 | PR 2 |
| 08-RC12 | 조사 주장 계약을 받는 자리를 넷이라고 적었다(실제 다섯) | plugins/spec-distill/README.md:101 | 고침 | 개수를 빼고 `SKILL.md` 의 나열에 open-researcher 를 더한다 | PR 2 |
| 08-RC13 | 검수 도구를 agent 로만 설명했다. 표에는 skill 도 있다 | plugins/spec-distill/README.md:122 | 고침 | 「통합 리뷰어는 쓰기 도구가 없다」 로 좁힌다 | PR 2 |
| 08-RC9 | 진행 게이트를 함께 쓰는 곳을 둘이라고 적었다(실제 셋) | plugins/spec-distill/README.md:150 | 고침 | 의도 맞추기를 더하고 개수를 뺀다 | PR 2 |
| 08-RC6 | 「스크립트 넷 · 리더 스크립트 둘」 셈과 네트워크 설명이 낡았다 | plugins/spec-distill/README.md:167 | 고침 | 개수를 빼고, 217행은 두 스크립트를 이름으로 적는다 | PR 2 |
| 08-RC2 | 지휘 절차가 team 형식을 아직 다루지 않는다고 적었다 | plugins/spec-distill/README.md:202 | 고침 | 「지휘 절차는 두 형식을 다 다룬다. `--layout team` 을 주지 않으면 옛 형식으로 만든다」 로 바꾼다. PR #526 뒤에도 이 문장은 남아 있다 | PR 2 |
| 08-RC15 | Lookout 수집기 스크립트 여섯(`lookout_collect` · `lookout_doc` · `lookout_epics` · `lookout_github` · `lookout_install` · `lookout_sessions`)이 README 의 스크립트 목록에 없다 | plugins/spec-distill/README.md:165 | 고침 | PR #495 가 「Lookout」 절을 더했지만 목록에는 없다. 한 항목을 더해 그 절을 가리킨다 | PR 2 |
| 08-RC7 | 의존 표에 codex 가 없고 PyYAML 행이 문서 리뷰 엔진의 동작을 빠뜨렸다 | plugins/spec-distill/dependencies.md:12 | 고침 | codex 행을 더하고 PyYAML 행에 문서 리뷰 엔진이 `pyyaml_missing` 으로 멈추는 것을 적는다. `test_check_deps.sh` 의 이름 목록도 함께. project-init 은 E3 가 없애므로 더하지 않는다 | PR 2 |
| 54-RC14 | 의존 표에 project-init 이 없다 | plugins/spec-distill/dependencies.md:8 | 닫음 | E3 가 플러그인을 통째로 없앤다. README 쪽 이름을 빼는 것은 아래 「새-2」 | — |
| 29-RC4 | 검사 하나를 한 번 건너뛰는 변수(`…_SKIP_VC_ONCE`)가 README 와 `switches.md` 에 없다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:239 | 고침 | README 의 스위치 목록에 조건과 함께 한 줄 적는다 | PR 2 |
| 29-RC5 | 세션 id 를 주는 변수를 skill 은 쓰라고 안내하는데 코드 주석은 시험용이라고 부른다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:308 | 고침 | 주석을 「세션 id 를 손으로 댈 때」 로 고치고 README 에 한 줄 적는다 | PR 2 |
| 46-RC4 | 상태줄 예시가 설치 기록의 첫 경로만 쓴다 | plugins/spec-distill/README.md:249 | 닫음 | 같은 플러그인을 여러 범위에 깐 드문 경우이고 예시 글이다. 고르는 코드를 넣으면 예시가 길어진다 | — |
| 08-RC10 | README 가 이 플러그인에 없는 훅을 말한다 | plugins/spec-distill/README.md:394 | 닫음 | PR #515 로 압축 알림 훅이 생겨 글이 맞게 됐다 | — |
| 01-RC20 | 문서의 경로가 대부분 링크가 아니라 백틱이라는 셈 | plugins/spec-distill/README.md:68 | 닫음 | 결함이 아니라 조사 범위를 정하려고 센 수다 | — |
| 새-2 | README 세 자리가 project-init 을 이름으로 든다. E3 가 그 플러그인을 없앤다 | plugins/spec-distill/README.md:227 · 377 · 500 | 고침 | 「그 레포의 브랜치 규칙 문서(`docs/git-workflow/branch-strategy.md`)」 로 바꾸고 준비물의 project-init 줄을 뺀다 | PR 2 |
| 53-RC3 | 공용 테스트가 README 의 「한계」 두 줄을 원칙 번호째 재고, 「Principles 흡수」 절에 그 머리가 없는 것도 번호째 찾는다. README 의 번호만 빼면 「없어야 한다」 는 확인이 늘 통과한다 | shared/tests/test_writer_trust_notice.sh:96 · 103 | 고침 | README 의 번호를 빼는 커밋에서 이 테스트의 줄 머리와 절 제목을 새 글로 함께 바꾸고, 「없어야 한다」 는 확인이 새 머리로도 잡는지 본다 | PR 2 |

## 라. skill · reference · 프로필 · 템플릿의 글

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 53-RC4 · 25-RC1 · 28-RC2 · 50-RC4 · 20-RC5 | 문서 리뷰어의 보호 문장이 뜻을 알 수 없는 번호(`Law 1·2·3`)로 지킬 것을 댄다. 번호만 빼면 보호 대상이 사라진다 | plugins/spec-distill/references/docreview-profiles/brief.md:74 · plugins/spec-distill/references/docreview-profiles/design-doc.md:102 · plugins/spec-distill/tests/test_raw_source_profiles.sh:76 · plugins/spec-distill/tests/test_distortion_devices.sh:64 | 고침 | 번호를 뜻 셋으로 풀고 끄기 변수를 그대로 둔다. 지키는 범위는 줄이지 않는다. 글자를 재는 테스트 셋을 같은 커밋에서 고친다 | PR 2 |
| 43-RC10 | 원문의 `\u2028` 같은 글자를 두고 사용자가 친 것이 아니라고 단정한다. 실제로는 구별하지 못한다 | plugins/spec-distill/references/docreview-profiles/brief.md:100 | 고침 | 「대개 옮기며 적은 것이다. 사용자가 친 것과는 구별되지 않는다」 로 낮춘다 | PR 2 |
| 31-RC85 | 기록 첫 칸을 설명하는 줄이 낡았고, 뒤 라운드의 답이 이긴다는 규칙이 두 프로필에 없다(#488) | plugins/spec-distill/references/docreview-profiles/brief.md:105 | 고침 | 두 프로필에 한 문장씩 더하고 낡은 줄과 `record-input.md` 22 · 30행을 고친다 | PR 2 |
| 31-RC17 | 수용 기준 절이 통째로 빠졌을 때의 처분이 두 줄에서 갈린다(#266 의 9번) | plugins/spec-distill/references/docreview-profiles/design-doc.md:132 | 고침 | 「빠진 절은 fix 나 ask 다」 가 이긴다고 한마디 더한다 | PR 2 |
| 35-RC7 | 가져온 영어 절이 「바로 설치해 쓴다」 고 한다. 컨텍스트 쌓기는 사용자 승인 뒤에만 쓰라고 한다 | plugins/spec-distill/references/existing-first.md:85 | 고침 | 승인 뒤라는 말을 넣고 짝 없는 「Quick Mode」 제목을 바꾼다. 고친 것을 `existing-first.NOTICE.txt` 에 적는다 | PR 2 |
| 09-RC6 · 21-RC11 | 세 번째 채택자를 앞으로 올 일로 말한다. 테스트가 재는 다섯째 항목도 빠졌다 | plugins/spec-distill/references/proceed-gate.md:149 | 고침 | 「새 skill 이 채택하면」 으로 바꾸고 다섯째 항목을 더한다 | PR 2 |
| 09-RC5 · 25-RC4 | 보기로 든 「C4 재결정 프로토콜」 이 그 파일에 없다 | plugins/spec-distill/references/proceed-gate.md:164 · 165 | 고침 | 괄호 속 보기를 지운다 | PR 2 |
| 09-RC10 | 압축 글의 제목과 첫 문장이 같고, 끝내기 글은 「오늘부터」 라는 지난 말을 쓴다 | plugins/spec-distill/references/compression.md:49 | 고침 | 되풀이하는 첫 구절과 「오늘부터」 문장을 지운다 | PR 2 |
| 41-RC9 | 레포 밖 도구를 쟀을 때 근거의 경로로 무엇을 적을지 없다 | plugins/spec-distill/skills/context-build/SKILL.md:290 | 고침 | 「레포 밖 도구를 쟀으면 그 결과가 걸린 레포 파일을 경로로 적는다」 는 구절을 더한다 | PR 2 |
| 25-RC18 | `R1` · `R2` 가 라운드 번호와 정해진 절차의 번호로 함께 쓰인다 | plugins/spec-distill/skills/context-build/SKILL.md:465 | 고침 | 정해진 절차는 이름(landscape 확인 등)으로 부르고 R 은 라운드에만 쓴다. `test_stage_prose_trim.sh` 105행이 글자를 잰다 | PR 2 |
| 09-RC17 | 대안을 세우는 조건을 skill 은 셋으로 닫고 reference 는 열어 둔다 | plugins/spec-distill/skills/context-build/SKILL.md:603 | 고침 | skill 쪽에 「기본은」 을 더한다 | PR 2 |
| 09-RC19 | 웹 끄기 변수가 landscape 만 끈다고 적었다. 실제로는 조사 agent 넷의 웹도 끈다 | plugins/spec-distill/skills/context-build/SKILL.md:667 | 고침 | 「이 skill 의 웹 조사 전부」 로 고친다 | PR 2 |
| 09-RC4 | 끝내는 조건을 둘로만 적었다. 다른 자리는 「모델 판단으로 건너뜀」 도 받는다 | plugins/spec-distill/skills/context-build/references/finishing.md:7 | 고침 | 머리글에 건너뜀을 더한다 | PR 2 |
| 09-RC21 | 돌릴 것이 없는, 주석뿐인 bash 블록이 있다 | plugins/spec-distill/skills/context-build/references/finishing.md:297 | 고침 | 블록을 풀어 문장으로 적는다 | PR 2 |
| 37-RC11 | 나눈 일에서는 뜨지 않는 선택지에 「나눈 일이면」 조건을 달았다 | plugins/spec-distill/skills/context-build/references/finishing.md:606 | 닫음 | 이미 고쳐짐(PR #534). 「확정하고 끝낸다」 에서 그 조건이 빠졌다. 「brief만 종료」 에 남은 조건은 나눈 일에서도 뜨는 선택지라 맞다 | — |
| 09-RC20 | 상태 파일의 본문 절 목록에 조사 원문 블록이 빠졌다 | plugins/spec-distill/skills/context-build/references/state-file.md:125 | 고침 | 목록에 한 줄 더한다 | PR 2 |
| 09-RC16 | 아무도 읽지 않는 상태 칸(`trivia_escape_armed`)과 「이 릴리스」 같은 낡은 말이 남았다 | plugins/spec-distill/skills/context-build/references/state-migration.md:41 | 고침 | 새 상태 파일의 틀(`context-build/SKILL.md` 154행)과 이 글의 보기에서 칸을 빼고 시점 말을 고친다. 이미 있는 상태 파일의 값은 지우지 않고, 옮기는 동작도 바꾸지 않는다 | PR 2 |
| 25-RC3 · 53-RC8 · 09-RC11 | 따로 두는 리뷰가 설계문서에만 적용된다고 적었다. brief 도 받는다 | plugins/spec-distill/skills/context-build/references/steelman.md:143 | 고침 | 「brief 와 설계문서에」 로 고친다 | PR 2 |
| 09-RC18 | 라운드 규약에 추천 꼬리표가 있는 것처럼 말한다 | plugins/spec-distill/skills/context-build/references/steelman.md:95 | 닫음 | 이미 고쳐짐(PR #524). 그 문단이 다시 쓰여 추천 꼬리표를 말하지 않는다 | — |
| 10-RC11 · 26-RC15 | 모든 블록이 같은 머리를 싣는다고 적었지만 다섯은 그렇지 않다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:33 | 고침 | 「머리를 스스로 싣지 않은 블록에는 앞에 붙인다」 로 고친다. 변수 이름은 통일하지 않는다 | PR 2 |
| 10-RC20 | 원장을 여는 자리와 진입 검사의 순서가 두 군데에서 다르게 적혔다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:154 | 고침 | 첫 라운드와 다음 라운드의 순서를 한 줄씩 적는다 | PR 2 |
| 10-RC19 | 이 자리에서 늘 거부되는 `log-decision` 을 쓸 수 있는 명령처럼 적었다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:355 | 고침 | 목록에서 뺀다. 결정은 `decide --log-file` 로 남는다고 이미 적혀 있다 | PR 2 |
| 06-RC6 · 08-RC18 | 같은 절차를 쓰는 자리를 넷이라고 적었다(실제 둘) | plugins/spec-distill/skills/spec-review/SKILL.md:322 | 고침 | 개수를 뺀다 | PR 2 |
| 06-RC10 · 10-RC17 | 절차서에 없는 명령 둘(`record-findings` · `observe-diff`)을 절차서의 명령이라고 한다 | plugins/spec-distill/skills/spec-review/SKILL.md:326 · plugins/spec-distill/skills/reviewing-brief/SKILL.md:354 | 고침 | 두 skill 의 목록에서 두 이름만 뺀다. 엔진의 명령은 E5 의 파일이라 두고, 목록을 대조하는 테스트를 함께 고친다 | PR 2 |
| 06-RC14 · 06-RC15 · 10-RC9 (E5 가 넘긴 몫) | 재비판 입력의 `diff` 를 「싣는 것은 코드 경로뿐」 이라고 하지만 싣는 곳이 없다 | plugins/spec-distill/skills/spec-review/SKILL.md:475 · plugins/spec-distill/skills/reviewing-brief/SKILL.md:604 | 고침 | 두 파일에서 그 구절을 뺀다. 이 자리가 `diff` 를 싣지 않는다는 말과, 못 받으면 재비판자가 그 축을 쓰지 않는다는 말은 둔다 **끝난 자리** — `7a84d89d8` · `b3de92be8`. `spec-review/SKILL.md` 의 재비판 단계(`7a84d89d8`). `reviewing-brief/SKILL.md` 의 재비판 단계(`b3de92be8`). 고치지 않은 자리: 재비판자의 `diff` 입력과 「이 변경이 도입했는가」 축은 `shared/docreview/agents/doc-recritic.md` 에 그대로다 — 선택 입력은 설계 결정(AC18)이라 E5 가 두기로 했다(`shared-engine-result.md` 의 같은 번호 행) | #583 |
| 10-RC12 | `--bundle` 이 받는 것을 둘로만 적었다 | plugins/spec-distill/skills/spec-review/SKILL.md:13 | 닫음 | 이미 고쳐짐(PR #526). 7 · 13 · 132행이 셋을 모두 댄다. 스크립트의 거절 글은 13-RC3 에서 고친다 | — |
| 37-RC13 · 43-RC2 | audit 틀의 주석에 풀 곳이 없는 꼬리표 `(N2)` 가 남았다 | plugins/spec-distill/templates/interview-audit-template.md:136 | 고침 | 꼬리표를 지운다 | PR 2 |
| 08-RC17 | 로드맵 틀이 가리킨 절에 다시 가리키는 줄만 있다 | plugins/spec-distill/templates/roadmap-template.md:15 | 고침 | 틀이 `references/conducting-manual.md` 를 바로 가리키게 한다 | PR 2 |
| 08-RC1 | team 형식 로드맵에도 옛 형식의 규칙 두 줄이 실린다 | plugins/spec-distill/templates/roadmap-template.md:17 · 18 | 고침 | 틀의 두 줄을 형식에 매이지 않는 가리킴으로 바꾼다. 생성기에 갈래를 더하지 않는다 | PR 2 |
| 새-1 | 새 에픽 번호를 E 로 통일한다는 규칙이 로드맵 잡기 skill 에 없다(E8 이 넘긴 규칙) | plugins/spec-distill/skills/roadmap-draft/SKILL.md:95 | 고침 | `## 3. 분해안 표` 의 번호 문장을 바꾼다. 지금의 보기 `R0` · `R1` · `P1` 이 규칙과 반대다 | PR 2 |
| 31-RC52 | 격리 세션에서 bash 블록이 거부되는 문제의 물음이 이슈 #400 에 열려 있다 | plugins/spec-distill/skills | 넘김 | 이슈 #400 에 그대로 둔다 | — |
| 31-RC29 | 격리 세션에서 묶인 bash 블록이 거부된다(#267 의 9번) | plugins/spec-distill/skills/intent-sync/SKILL.md:160 | 넘김 | 같은 문제인 이슈 #400 으로 합친다 | — |
| 31-RC34 | 브랜치 이름 훅과 skill 이 다른 이름을 권한다 | plugins/spec-distill/skills/intent-sync/SKILL.md:160 | 넘김 | 훅이 project-init 의 것이라 정비 E3 이 없앤다 | — |
| 43-RC1 · 43-RC11 | 끄기 변수 표를 읽지 못했을 때도 「켜져 있다」 고 묻는다. 멈추는 갈래에 돌아갈 말이 없다 | plugins/spec-distill/skills/roadmap-draft/SKILL.md:20 · plugins/spec-distill/skills/spec-review/SKILL.md:27 | 넘김 | 정비 E9 이 진입 skill 여덟을 한 PR 에서 고친다 | — |
| 43-RC12 | brief 리뷰를 새 세션에서 바로 돌리면 은퇴한 끄기 변수를 켜 둔 사용자에게 묻지 않는다 | plugins/spec-distill/skills/reviewing-brief/SKILL.md:190 | 닫음 | 앞선 설계가 받아들인 한계이고 E8 의 표에서 닫혔다. 보통은 컨텍스트 쌓기의 질문을 거친다 | — |
| 45-RC6 | 로드맵 만들기가 실패했을 때 커밋하지 않는 것을 글로만 지킨다 | plugins/spec-distill/skills/roadmap-draft/SKILL.md:171 | 닫음 | 글이 분명하고 실제로 어긋난 기록을 찾지 못했다. 막는 코드를 더하면 새 검사가 된다 | — |
| 46-RC6 | 조사 상한 변수에 20자리 수를 넣으면 셸 정수가 넘친다 | plugins/spec-distill/skills/context-build/references/saturation.md:17 | 닫음 | 그런 값을 적을 사람이 없다. 재현됨(R18) | — |
| 26-RC33 | 리뷰가 시작되기 전에 끝나는 자리 하나(후보 고르기 블록)에 돌아갈 말이 없다. 나머지 다섯은 리뷰가 시작된 뒤라 그 말이 맞지 않는다 | plugins/spec-distill/skills/spec-review/SKILL.md:165 | 고침 | 165행의 블록에만 돌아갈 말을 붙인다 | PR 2 |
| 10-RC21 | 모델 등급 블록이 두 skill 에서 갈라질 수 있다고 봤다 | plugins/spec-distill/skills/spec-review/SKILL.md:452 | 닫음 | PR #508 이 머지된 지금 두 skill 의 블록이 같다 | — |
| 11-RC9 | team 형식 로드맵을 만드는 길이 skill 에 없다 | plugins/spec-distill/skills/roadmap-draft/SKILL.md | 넘김 | conductor-context-economy E5 가 새 형식을 기본으로 바꾸는 일이다 | — |
| 14-RC12 | 오래된 상태 파일의 옛 칸 이름을 옮기는 글(`state-migration.md`)이 남아 있다 | plugins/spec-distill/skills/context-build/references/state-migration.md | 닫음 | 필요할 때만 읽는 글이라 평소 비용이 없다. 다른 레포에 끝나지 않은 옛 상태 파일이 있는지 알 수 없다 | — |
| 09-RC22 · 09-RC23 · 09-RC24 · 10-RC6 · 10-RC7 · 10-RC8 · 26-RC24 | 같은 블록과 규칙이 여러 자리에 되풀이된다(워크트리 펜스 · 루트 안내 · 건너뜀 규칙 · 상태 폴더 도출 · 프로필 펜스) | plugins/spec-distill/skills/context-build/references/worktree-entry.md:51 · plugins/spec-distill/skills/context-build/SKILL.md:91 · plugins/spec-distill/skills/context-build/references/saturation.md:135 · plugins/spec-distill/skills/spec-review/SKILL.md:176 · 179 · 307 · plugins/spec-distill/skills/reviewing-brief/SKILL.md:223 | 넘김 | skill 크기 줄이기 E3(컨텍스트 쌓기 · 의도 맞추기) · E4(리뷰 둘)가 겹침 합치기로 받는다. 틀린 글은 없다 | — |
| 01-RC15 · 38-RC8 | 지난 조사에서 확인된 사실이라던 넷 가운데 셋의 전제가 틀렸다는 기록 | plugins/spec-distill/references/research-claims.md:39 | 닫음 | 결함이 아니라 규칙의 근거로 적은 지난 일이다. 이 재확인이 그 규칙을 따랐다 | — |
| 10-RC13 (E5 가 절차서만 고치고 남긴 자리) | 재리뷰 상한은 바꿀 수 있는데 「라운드 4 이상」 을 고정된 수로 적는다 | plugins/spec-distill/skills/spec-review/SKILL.md:324 · plugins/spec-distill/skills/reviewing-brief/SKILL.md:366 · plugins/spec-distill/README.md:154 | 고침 | 공용 절차서처럼 「기본값이면」 을 붙인다. README 의 「재리뷰 상한 2」 는 「기본 2」 로 고친다 | PR 2 |
| 41-RC1 (E7 이 함께 고치는 자리) | 넘기는 글이 `--leader` 뒤의 리더 모델 이름에 따옴표를 치라고 하지 않는다. `Opus 5.6` 을 그대로 붙이면 명령이 실패한다 | plugins/spec-distill/references/brief-handoff.md:20 · plugins/spec-distill/skills/spec-review/SKILL.md:759 | 넘김 | 정비 E7 이 둘째 PR 의 뒷부분에서 일곱 자리를 함께 고친다(`conducting-result.md` 의 41-RC1 행). 여기서 둘만 먼저 고치지 않는다 | — |

## 마. 스크립트의 설명과 안 쓰는 코드

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 13-RC12 | `build_brief_bundle.py` 의 설명이 부르지 않는 함수를 댄다 | plugins/spec-distill/scripts/build_brief_bundle.py:8 | 고침 | 실제로 부르는 함수 이름으로 고친다. 함수는 `raw_source.py locate` 가 쓰므로 둔다 | PR 2 |
| 13-RC16 | `check_brief.py` 의 설명이 모든 수용 기준 번호가 설계 하나를 가리킨다고 한다. 소비자 수도 틀렸다 | plugins/spec-distill/scripts/check_brief.py:5 | 고침 | 「따로 밝히지 않은 번호는」 으로 좁히고 개수를 뺀다 | PR 2 |
| 13-RC15 · 46-RC16 (뒤는 E7 이 넘긴 몫) | `check_brief.py` 의 명령 여덟 가운데 skill 이 부르는 것은 `gate` 하나다. `coverage` 는 `gate` 가 하는 검사의 일부만 낸다 | plugins/spec-distill/scripts/check_brief.py:37 | 고침 | 나머지는 「테스트와 진단용」 이고 통과 여부는 `gate` 만 말한다고 설명에 적는다. 지우면 테스트 여럿을 다시 써야 한다 | PR 2 |
| 26-RC17 | 머리말을 읽는 곳이 하나라고 적었지만 플러그인에는 여럿이다 | plugins/spec-distill/scripts/check_brief.py:251 | 고침 | 「이 스크립트 안에서」 를 더한다 | PR 2 |
| 13-RC2 | `audit_pairing_errors` 의 설명이 이미 막은 구멍을 열려 있다고 한다 | plugins/spec-distill/scripts/check_brief.py:331 | 고침 | 「알려진 한계」 두 문단을 지우고 지금 막는 방법을 한 줄로 적는다 | PR 2 |
| 13-RC4 | 「분해됨」 줄을 읽는 기준을 끝내기 커밋 펜스라고 댄다. 그 펜스는 더는 읽지 않는다 | plugins/spec-distill/scripts/check_brief.py:1585 · plugins/spec-distill/scripts/roadmap_draft_entry.py:67 · 110 | 고침 | 「로드맵 잡기의 커밋 펜스」 로 고친다 | PR 2 |
| 13-RC21 | `hook_common.py` 의 설명이 지워진 파일을 근거로 든다. 담은 함수도 하나다 | plugins/spec-distill/scripts/hook_common.py:38 | 고침 | 설명만 지금 규칙으로 고친다. 옮기거나 이름을 바꾸지 않는다 | PR 2 |
| 43-RC3 | `raw_source.py` 가 작업 트리 밖의 기록을 옆 생성기는 따라 읽는다고 한다. 옆 생성기도 멈춘다 | plugins/spec-distill/scripts/raw_source.py:33 | 고침 | 「다른 것은 트리 안을 가리키는 링크뿐이다」 로 고친다 | PR 2 |
| 31-RC81 | `record_source.py` 의 인자 오류 꼴과 겹치는 경로 식 등 셋(#488) | plugins/spec-distill/scripts/record_source.py:307 | 닫음 | 틀린 정보를 주지 않는 모양 차이다 | — |
| 13-RC5 | brief 의 「분해됨」 줄을 읽는 구현이 넷이다 | plugins/spec-distill/scripts/roadmap_draft_entry.py:109 | 닫음 | 넷이 다르게 읽는 입력을 찾지 못했다. 합치면 검사와 펜스를 다시 짜야 한다 | — |
| 12-RC10 · 28-RC7 | 로드맵 형식의 정본으로 지금 칸들이 없는 옛 설계문서를 가리킨다 | plugins/spec-distill/scripts/roadmap_render.py:5 | 고침 | `references/roadmap-ontology.md` · `references/team-files.md` · `roadmap_model.py` 를 가리킨다 | PR 2 |
| 12-RC9 | `roadmap_write.py` 의 설명에 `check` 명령과 `--base` 가 없다 | plugins/spec-distill/scripts/roadmap_write.py:5 | 고침 | 둘을 더한다 | PR 2 |
| 11-RC25 · 14-RC6 · 22-RC2 · 12-RC15 | 옛 로드맵의 범위 줄을 바꾸는 일회용 명령 `migrate` 를 부르는 곳이 없다. 받기만 하고 쓰지 않는 인자도 있다 | plugins/spec-distill/scripts/roadmap_write.py:15 · 535 · 539 | 지움 | 명령 · README 줄 · `test_roadmap_migrate.py` 를 지운다. 도는 로드맵과 열린 브랜치에서도 부르는 곳을 찾지 못했다 | PR 2 |
| 41-RC8 | 옛 team 폴더에 `designer/CLAUDE.md` 가 남은 채 같은 이름의 팀을 만들면 거절하지 않는 것으로 읽힌다 | plugins/spec-distill/scripts/roadmap_write.py:290 | 넘김 | 막는 자리를 코드에서 찾지 못했지만 돌려 보지 않았다. 새 형식을 맡은 conductor-context-economy E5 로 넘긴다 | — |
| 13-RC19 | `state_path.py` 가 늘 비어 있는 인자를 받고, 실패 글이 훅이 있던 때의 말이다 | plugins/spec-distill/scripts/state_path.py:51 | 고침 | 인자를 빼고 「세션 id 를 환경 변수에서 찾지 못했다」 로 바꾼다 | PR 2 |
| 13-RC18 | `interview_dir()` 를 부르는 코드가 없는데 설명은 둘이 부른다고 한다 | plugins/spec-distill/scripts/state_path.py:260 | 지움 | 함수를 지우고 344행의 설명을 `intent_dirs()` 로 고친다 | PR 2 |
| 09-RC26 · 13-RC17 | `state_path.py` 의 사용법 줄이 명령 여섯 가운데 셋만 댄다 | plugins/spec-distill/scripts/state_path.py:433 | 고침 | 여섯을 모두 적는다 | PR 2 |
| 14-RC10 | 5.x 의 세션 폴더에서 상태를 옮기는 갈래(`LEGACY` · `migrate-legacy`)가 남아 있다 | plugins/spec-distill/scripts/interview_state.py:248 | 닫음 | 사용자의 상태 파일을 옮기는 길이고, 다른 레포에 끝나지 않은 것이 있는지 알 수 없다. git 이 거부한 때 원자료의 자리를 잃던 것은 둘째 PR 이 고쳤다(사용자 2026-12-27). 그 밖의 동작은 그대로 둔다 | — |
| 14-RC8 · 29-RC10 | 옛 이름 · 옛 폴더 · 옛 설정 키를 언제까지 읽을지 적혀 있지 않다 | shared/settings/legacy_names.py:10 · 29 | 닫음 | 끝난 옛 brief 와 로드맵을 읽는 데 쓴다. 로드맵이 남기기로 정한 부분이다 | — |
| 28-RC19 | 의도 폴더가 `interview` 와 `intent` 둘이다 | shared/settings/legacy_names.py | 닫음 | 결함이 아니라 이름을 바꾼 흔적이다. 합치려면 도는 로드맵의 경로부터 바뀐다 | — |
| 43-RC6 | 설정 값이 `~` 나 `null` 이면 그 글자를 경로로 쓴다 | shared/settings/legacy_names.py:52 | 닫음 | 보통 흐름에서 생기지 않는다. E8 의 표에서 닫혔다 | — |
| 14-RC4 | `legacy_names.head_keys` 를 배포 코드가 부르지 않는다 | shared/settings/legacy_names.py:55 | 지움 | 함수를 지운다. `shared/` 파일이라 두 플러그인의 판이 오른다. 같은 파일을 고치는 옛 seed PR 에 싣는다 **끝난 자리** — `0459ed070`. `legacy_names.py` 의 `head_keys` | #583 |
| 26-RC2 | 코드 블록을 알아보는 규칙이 여러 벌이다 | shared/settings/section6.py:44 | 넘김 | 이슈 #468 을 맡은 정비 E7 이 고친다 | — |
| 31-RC55 · 31-RC56 | 코드 블록 안의 제목과 앵커를 잘못 읽는 경우가 남았다(#442 의 1 · 2번, #489) | shared/settings/section6.py:200 · shared/settings/brief_body.py:586 | 넘김 | 위조를 막는 경계와 함께 설계해야 하는 일이라 이슈 #442 에 둔다. #489 는 같은 문제라 합친다 | — |

## 바. 테스트

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | PR |
|---|---|---|---|---|---|
| 53-RC1 · 25-RC23 · 28-RC3 · 38-RC11 · 47-RC6 | 앞단 글에 원칙 번호가 하나도 없으면 실패하는 단언이 있다 | plugins/spec-distill/tests/test_stage_prose_trim.sh:86 | 지움 | 단언을 지운다. 이 파일은 전에 테스트 정리 범위에서 빠져 있었으므로 삭제 표에서 따로 승인받는다. 번호가 다시 들어오는지 보는 새 검사는 만들지 않는다 | PR 2 |
| 25-RC24 | 번호를 글자로 재는 테스트가 더 있다 | plugins/spec-distill/tests/test_readme_sync.sh:175 | 고침 | 글을 고치는 커밋에서 기대하는 글자를 풀어 쓴 뜻으로 바꾼다 | PR 2 |
| 19-RC1 | 실제 문서로 문법을 견주는 검사가 옛 폴더와 옛 type 만 고른다. 지금 만드는 brief 는 모두 빠진다 | plugins/spec-distill/tests/grammar_vs_markdown_it_check.py:349 | 고침 | 새 폴더와 새 type 을 더한다 | PR 2 |
| 19-RC4 | 가짜 codex 스크립트 하나를 쓰는 테스트가 없다 | plugins/spec-distill/tests/mocks/mock-codex-valid-json.sh | 닫음 | 이미 고쳐짐(PR #557 이 그 파일을 지웠다) | — |
| 19-RC5 | 쓰는 테스트가 없는 fixture 가 다섯이다 | plugins/spec-distill/tests/fixtures/reviewer-output-mixed.md:3 | 지움 | 다섯을 지운다 | PR 2 |
| 19-RC28 | agent 의 `model` 칸이 없는지를 여러 테스트가 잰다 | plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh | 닫음 | 저마다 자기 agent 를 잰다. 겹치지 않는다 | — |
| 19-RC7 · 22-RC17 · 17-RC34 · 21-RC9 · 19-RC23 | 주석이 가리키는 줄 번호가 밀렸다 | plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh:37 · plugins/spec-distill/tests/test_steelman_builder_scope.sh:55 · plugins/spec-distill/tests/test_overdesign_rubric.sh:157 · 246 · plugins/spec-distill/tests/test_check_brief_frontmatter.py:12 | 고침 | 줄 번호 대신 함수나 확인 이름으로 적는다 | PR 2 |
| 19-RC10 | 레포에 없는 작업 기록을 근거로 가리킨다 | plugins/spec-distill/tests/test_brief_agents.sh:21 | 고침 | 두 참조를 지운다 | PR 2 |
| 19-RC25 | 같은 옛 함수 이름의 부재를 두 번 잰다 | plugins/spec-distill/tests/test_brief_no_length_cap.sh:74 | 지움 | 74행을 지운다. 83행이 실제 출력을 잰다 | PR 2 |
| 19-RC26 | 공용 `assert.sh` 를 두고 확인 함수를 스스로 만든다. 주석 한 줄 전체를 글자로 잰다 | plugins/spec-distill/tests/test_brief_no_statement_cap.sh | 고침 | 공용 것을 쓰고 65행은 짧은 낱말로 줄인다 | PR 2 |
| 19-RC19 | 다른 테스트의 함수를 다시 쓴다고 네 곳에 적었지만 그 함수가 없다 | plugins/spec-distill/tests/test_brief_review_entry.sh:4 | 고침 | 출처를 적은 말을 지운다 | PR 2 |
| 19-RC20 | 지워진 옛 리뷰 파이프라인 이름의 부재를 여기서도 잰다 | plugins/spec-distill/tests/test_brief_review_entry.sh:181 | 지움 | 181–185 · 243행을 지운다. 189행은 둔다 | PR 2 |
| 19-RC21 | 끝내기 선택지와 옛 이름의 부재를 두 테스트가 잰다 | plugins/spec-distill/tests/test_brief_review_entry.sh:218 | 지움 | 260행만 지운다(전체 낱말 검사가 덮는 것을 열어 봤다). 217–219행은 상대를 확인하지 못해 둔다 | PR 2 |
| 19-RC11 | 주석이 말하는 문구가 제품에 없어 거르는 조건이 할 일이 없다 | plugins/spec-distill/tests/test_brief_review_meta.sh:73 | 고침 | 주석과 거르는 조건을 뺀다 | PR 2 |
| 19-RC13 | 없어진 이름을 훑는 테스트가 `references/` 를 빠뜨린다 | plugins/spec-distill/tests/test_brief_review_ng3.sh:46 | 고침 | 훑는 폴더에 더한다 | PR 2 |
| 19-RC12 | 같은 규칙을 두 테스트가 잰다 | plugins/spec-distill/tests/test_brief_review_ng3.sh:169 | 지움 | `test_brief_review_ng3.sh` 의 T12 를 지운다. 상대는 `test_check_verbatim_coverage.sh` 715–726행이다 | PR 2 |
| 19-RC22 | 「`docs/audits` 가 없어도 도는가」 를 재는데 그 폴더가 레포에 없다 | plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh | 지움 | (1) · (2) 만 지운다. (3)–(5) 는 다른 것을 잰다 | PR 2 |
| 19-RC27 | 세 케이스가 다른 테스트와 같은 동작을 잰다 | plugins/spec-distill/tests/test_brief_verbatim_full.sh | 지움 | 셋을 지운다. 상대 `test_check_verbatim_coverage.sh` 354–396행을 열어 봤다 | PR 2 |
| 19-RC30 | 머리 설명이 audit 절을 여섯으로 센다(실제 일곱). 일곱째 제목을 뺀 케이스를 찾지 못했다 | plugins/spec-distill/tests/test_check_brief.sh:76 | 고침 | 설명을 고치고 그 케이스 하나를 더한다 | PR 2 |
| 19-RC24 | 주석의 기대 행 수가 코드와 다르다 | plugins/spec-distill/tests/test_check_brief.sh:1086 | 고침 | 12 로 고친다 | PR 2 |
| 19-RC3 | 설계문서용 codex 키 묶음을 부르는 제품 코드가 없다 | plugins/spec-distill/tests/test_codex_findings_to_yaml.py | 닫음 | 이미 고쳐짐(PR #557) | — |
| 19-RC8 | 머리 주석이 지워진 확인을 지금 있는 것처럼 가리킨다 | plugins/spec-distill/tests/test_compression_adopters.sh:31 | 고침 | 이력 문단을 줄이고 지금 재는 테스트를 가리킨다 | PR 2 |
| 19-RC9 | 실패할 수 없는 반복문이 있다 | plugins/spec-distill/tests/test_compression_adopters.sh:98 | 지움 | 98–109행을 지운다 | PR 2 |
| 19-RC16 | 테스트 파일 이름이 옛 skill 이름이다 | plugins/spec-distill/tests/test_conducting_interview_stage.sh:6 | 닫음 | 이름을 바꾸면 가리키는 자리가 많고 재는 것은 맞다 | — |
| 19-RC18 | 오래전에 사라진 이름의 부재만 재는 단언이 많다 | plugins/spec-distill/tests/test_conducting_interview_stage.sh:276 | 지움 | 되살아날 길이 없는 이름의 단언만 지운다. 627행의 `general-purpose` 는 도구 제한이 없는 agent 를 막는 확인이라 둔다 | PR 2 |
| 19-RC15 · 19-RC14 | 주석 넷이 지금 단언과 다르거나 제품에 없는 문구를 든다 | plugins/spec-distill/tests/test_conducting_interview_stage.sh:404 · 907 | 고침 | 지금 단언에 맞추거나 지운다 | PR 2 |
| 19-RC17 | 줄 수 상한을 똑같이 두 번 잰다 | plugins/spec-distill/tests/test_conducting_interview_stage.sh:603 | 지움 | 644행을 지운다 | PR 2 |
| 20-RC16 | 커밋 펜스의 같은 거절을 두 테스트가 잰다 | plugins/spec-distill/tests/test_finish_commit_roadmap.sh:182 | 지움 | `test_interview_state_flow.sh` 의 기본 브랜치 · origin/HEAD 없음 단언 넷을 지운다. 링크와 경로를 막는 케이스는 보안이라 둔다 | PR 2 |
| 20-RC1 | 머리 주석이 펜스를 뽑는 파일을 틀리게 적었다 | plugins/spec-distill/tests/test_finish_pr_merge.sh:3 | 고침 | `pr-merge.md` 로 고친다 | PR 2 |
| 41-RC11 | `command -v mktemp` 에 뜻 없는 인자가 붙어 zsh 에서 실패한다 | plugins/spec-distill/tests/test_finish_pr_merge.sh:188 | 고침 | 인자를 뺀다. 재현됨(R9) | PR 2 |
| 20-RC24 | 머리 설명이 지금 재는 범위보다 좁다 | plugins/spec-distill/tests/test_finishing_block_scope.py | 고침 | 낡기 쉬운 목록을 뺀다 | PR 2 |
| 20-RC22 | 만들고 쓰지 않는 변수와 임시 폴더가 있다 | plugins/spec-distill/tests/test_fresh_evidence.sh:11 | 고침 | 지운다. 확인이 아니라 준비 코드다 | PR 2 |
| 20-RC20 | 같은 글을 같은 기대값으로 두 파일이 잰다 | plugins/spec-distill/tests/test_handoff_design_mode.sh:109 | 지움 | 두 짝에서 한쪽씩 지운다. 셋째 짝은 재는 것이 달라 둔다 | PR 2 |
| 20-RC4 | 머리 주석이 없어진 P21 과 끝난 과제 번호를 든다 | plugins/spec-distill/tests/test_handoff_kill_switch.sh:11 | 고침 | 지금 이유 한 줄로 줄인다. 끄기 변수를 지키는 테스트라 확인은 그대로 둔다 | PR 2 |
| 20-RC3 | 이미 나간 판의 CHANGELOG 글을 재는 테스트다 | plugins/spec-distill/tests/test_intent_layers_release.sh:2 | 지움 | 파일째 지운다 | PR 2 |
| 20-RC25 | guards 줄에 실제로 돌리는 `record_source.py` 가 없다(#488) | plugins/spec-distill/tests/test_intent_sync_blocks.sh:2 | 고침 | 두 목록에 더한다 | PR 2 |
| 21-RC22 | 꺾쇠 자리표 규칙을 세 테스트가 잰다 | plugins/spec-distill/tests/test_plain_gate_templates.sh:61 | 지움 | 61–69행을 지운다. 상대 `test_review_handoff_order.sh` 349행과 137–139행을 열어 봤다 | PR 2 |
| 21-RC23 | 지운 명령 파일의 부재를 두 번 재고, 라벨이 재는 것과 다르다 | plugins/spec-distill/tests/test_pm_interview_entry.sh:20 | 지움 | 20–22행을 지우고 23행의 라벨을 고친다 | PR 2 |
| 21-RC10 | 머리가 지금 없는 문장을 인용하고 셋째 채택자를 앞으로 올 일로 말한다 | plugins/spec-distill/tests/test_proceed_gate_adopters.sh:7 | 고침 | 「채택자 셋을 잰다」 로 줄인다 | PR 2 |
| 21-RC1 | 새 명령 파일의 부재를 잰다면서 옛 이름을 본다 | plugins/spec-distill/tests/test_request_framing_entry.sh:43 | 고침 | 재는 경로를 `commands/intent-sync.md` 로 바꾼다 | PR 2 |
| 21-RC2 · 31-RC87 | 절차 여섯 가운데 다섯까지만 센다(#490) | plugins/spec-distill/tests/test_request_framing_entry.sh:77 | 고침 | 번호 줄을 모두 세어 여섯과 견준다. 여섯째를 지워도 통과하는 것은 재현됨(R19) | PR 2 |
| 21-RC21 | 의도 맞추기 커밋 블록을 두 테스트가 따로 돌린다(#488) | plugins/spec-distill/tests/test_request_framing_entry.sh:160 | 지움 | 겹치는 케이스 다섯을 지운다. 상대를 열어 봤다. 여기에만 있는 넷은 둔다 | PR 2 |
| 21-RC7 | 머리가 상수의 자리를 틀리게 적고, 맞는 곳이 없는 말을 찾는다 | plugins/spec-distill/tests/test_rereview_cap_consistency.sh:10 | 고침 | 지금 자리로 고치고 그 말을 뺀다 | PR 2 |
| 21-RC13 · 21-RC12 | 머리에 적은 개수가 실제와 다르다 | plugins/spec-distill/tests/test_research_agents_frontmatter.sh:2 · plugins/spec-distill/tests/test_research_claims_contract.sh:4 | 고침 | 개수를 뺀다 | PR 2 |
| 21-RC19 | 끝난 훅 제거를 재면서 「구조 검증」 · 「born」 같은 일반 낱말까지 금지한다 | plugins/spec-distill/tests/test_review_hook_removed.py:254 | 지움 | 일반 낱말 넷만 뺀다. 지운 파일과 함수 이름은 둔다 | PR 2 |
| 21-RC3 | 훅 파일이 없어 늘 통과한다 | plugins/spec-distill/tests/test_review_hook_removed.py:312 | 닫음 | PR #515 로 훅 파일이 생겨 실제로 잰다 | — |
| 22-RC9 | 지금 `CLAUDE.md` 에 없는 규칙을 「(CLAUDE.md)」 로 인용한다. 하나는 모델이 읽는 실패 글이다 | plugins/spec-distill/tests/test_reviewing_brief_skill.sh:75 · 299 · plugins/spec-distill/tests/test_check_brief.sh:369 · plugins/spec-distill/tests/test_conducting_interview_stage.sh:94 · plugins/spec-distill/scripts/check_brief.py:2007 | 고침 | 인용 표시를 빼고 이유만 남긴다 | PR 2 |
| 46-RC11 (E4 가 넘긴 몫) | 자기 임시 폴더를 만들고 끝에 통째로 지워, 대상이 남긴 것을 전체 실행이 보지 못한다 | plugins/spec-distill/tests/test_grammar_vs_markdown_it.sh:15 | 고침 | 지우기 전에 `uv` 의 잠금 파일(`uv-*.lock`) 밖의 이름이 남았는지 본다. quality-gates 의 도우미(`rts_leftovers.sh`)는 대상의 `mktemp` 줄에서 이름 꼴을 읽는데 이 테스트의 대상(`brief_body.py` · `section6.py`)에는 그 줄이 없어 옮겨 쓸 수 없다. 2026-12-27 에 재니 남은 것은 그 잠금 파일 하나였다 — 볼 것이 없다고 판단하면 PR 2 에서 이유를 적고 닫는다 | PR 2 |
| 22-RC27 | 같은 부재를 두 번 재고, 오래전 이름의 부재를 잰다 | plugins/spec-distill/tests/test_reviewing_spec_design_only.sh:65 | 지움 | 58–66행의 네 이름을 지운다 | PR 2 |
| 22-RC14 | 머리가 본문에 없는 확인을 한다고 적었다 | plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh:12 | 고침 | 그 줄과 개수를 뺀다 | PR 2 |
| 22-RC22 | guards 줄이 읽는 파일 일부를 빠뜨린다 | plugins/spec-distill/tests/test_roadmap_draft_skill.sh:2 | 고침 | 남는 경로를 더한다 | PR 2 |
| 22-RC28 | 아무도 읽지 않는 은퇴 변수를 머리에서 지운다 | plugins/spec-distill/tests/test_roadmap_draft_skill.sh:15 | 고침 | 그 이름만 뺀다 | PR 2 |
| 22-RC18 | 틀이 바뀔 때마다 갈아 끼우는 해시 값을 잰다 | plugins/spec-distill/tests/test_roadmap_write.sh:137 | 지움 | 해시 단언을 지운다. 모양을 재는 단언은 둔다 | PR 2 |
| 22-RC25 | 두 테스트가 같은 입력을 잰다 | plugins/spec-distill/tests/test_roadmap_write_check.py:215 | 지움 | 하나를 지우고 그 사유 글자를 남는 쪽에 넣는다 | PR 2 |
| 44-RC3 | 문장을 글자로 재는 단언 일부가 앞단 로드맵에 알려지지 않았다 | plugins/spec-distill/tests/test_saturation_reference.sh:154 | 닫음 | 모델의 행동을 정하는 문장이라 둔다 | — |
| 22-RC24 | 옛말 넷의 부재를 다른 테스트가 레포 전체에서 잰다 | plugins/spec-distill/tests/test_saturation_reference.sh:161 | 지움 | 넷만 지운다. `probe_count` · `web_budget` 은 그 목록에 없어 둔다 | PR 2 |
| 22-RC23 | 압축 꼴의 부재를 다른 테스트가 이미 잰다 | plugins/spec-distill/tests/test_seed_at_path_handoff.sh:98 | 지움 | 열한 줄을 지운다. 187–191 · 202–205 · 240–242행은 상대가 없어 둔다 | PR 2 |
| 37-RC12 | 링크로 들어온 경로로 설계문서를 넘기는 케이스가 없다 | plugins/spec-distill/tests/test_spec_review_commit_fence.sh | 닫음 | 지금 동작은 맞다. 새 케이스를 더하지 않아도 틀린 정보가 없다 | — |
| 22-RC4 | 읽기 줄 수 상한의 기준이 skill 을 나누기 전 값이다 | plugins/spec-distill/tests/test_stage_read_budget.sh | 지움 | 의도 맞추기 · 로드맵 잡기의 단언을 지운다. 컨텍스트 쌓기의 단언은 둔다 | PR 2 |
| 22-RC6 | 끝난 이름 바꾸기의 옛 표지 둘을 잰다 | plugins/spec-distill/tests/test_stage_split.sh:49 | 지움 | 그 줄을 지운다. `test_stage_words.sh` 가 레포 전체에서 잰다 | PR 2 |
| 22-RC30 | 지운 파일 39개의 부재를 개수까지 잰다 | plugins/spec-distill/tests/test_stale_terms.sh:241 | 지움 | 옛 fixture 와 테스트의 부재만 줄인다. 훅과 명령의 부재는 둔다 | PR 2 |
| 22-RC11 | 주석이 없어진 Stop 훅이 책임을 받았다고 한다 | plugins/spec-distill/tests/test_stale_terms.sh:259 | 고침 | 두 주석을 뺀다 | PR 2 |
| 22-RC7 | 맞는 파일이 없는 정리 줄이 있다 | plugins/spec-distill/tests/test_state_path.sh:115 | 고침 | 지금 이름으로 고친다 | PR 2 |
| 22-RC10 | 옛 낱말 셋의 부재를 재는 이유가 더는 없다 | plugins/spec-distill/tests/test_steelman_builder_scope.sh:81 | 지움 | 세 단언과 주석을 지운다. 권한 칸(`allowedTools`)의 부재는 보안이라 둔다 | PR 2 |
| 22-RC12 | 프로필 수와 끄기 변수 자리 수가 틀렸다 | plugins/spec-distill/tests/test_web_kill_switch.sh:33 | 닫음 | 이미 고쳐짐(PR #557) | — |
| 24-RC31 | 머리말이 필수 칸만 말한다 | shared/tests/test_docreview_profiles.sh:4 | 고침 | 「필수 칸과 선택 칸」 으로 고친다 | PR 2 |
| 31-RC15 | 이슈 #266 의 여섯 항목 | shared/tests/test_docreview_profiles.sh:107 | 닫음 | #337 로드맵의 PR #395 · #433 에서 고쳐졌다. 이슈에 적기만 한다 | — |

## 버그 재현

2026-12-24 에 `3376aaa88` 의 사본에서 돌렸다. `$S` 는 `plugins/spec-distill/scripts` 다. 여기 나오는 스크립트의 버그 난 줄은 `ca0f1c943` 에서도 같다.

| 번호 | 발견 | 명령 | 나온 것 | 나와야 할 것 |
|---|---|---|---|---|
| R1 | 55-RC1 | `python3 $S/interview_state.py entry --arg <interview-seed 파일> --session <id>` | `context-state: NEW-SEED t-brief …`, 종료 0. 갈래만 지운 사본은 `NEW`, 종료 0 | `REJECT`, 종료 2. 거절로 바꾼 사본은 그렇게 나왔다 |
| R2 | 31-RC57 | 의도 폴더에 다른 일의 `…-c++-context.state.md` 를 두고 기록으로 `entry` | 「이어 갈 후보에서 뺐다 …(허용 글자 밖의 이름)」 | 관계없는 파일이면 말하지 않음 |
| R3 | 31-RC82 | 종료 128 을 내는 가짜 `git` 을 앞에 두고 `entry` | `REJECT … (기록 파일이 다른 작업 트리에 있다 …)` | git 을 부르지 못했다는 사유 |
| R4 | 09-RC1 | `python3 $S/check_brief.py gate <brief>` — 근거를 SKILL 의 글자대로 적음 | 종료 1, `floor:landscape evidence cites no S<N> anchor`. `(@S2)` 를 넣으면 통과 | 적힌 대로 적으면 통과 |
| R5 | 46-RC2 | 같은 명령 — `coverage-mapper 0` 에 이유가 없음 | 종료 1, `coverage-mapper 0 without unavailable reason`. 이유가 있으면 통과 | 이유가 상태 파일에 남아 마무리가 옮길 수 있음 |
| R6 | 43-RC5 | 같은 명령 — 옛 꼴 brief 에 템플릿의 예시 이름을 씀 | 종료 1, `audit_file … is not this payload's sidecar` | 통과하는 이름을 틀이 안내 |
| R7 | 09-RC12 | `python3 $S/check_verbatim_coverage.py …` — 원문을 `[비밀 가림]` 으로 가림 | 종료 1, `not_contained: ["S2"]`. `<REDACTED:codex>` 면 종료 3(알림) | 글이 「여기서 막힌다」 고 말함 |
| R8 | 43-RC8 | `python3 $S/raw_source.py locate --interview <권한 없는 폴더 / 300자 이름>` (파이썬 3.9.6) | 파이썬 오류 전체, 종료 1 | `[raw_source] …` 한 줄, 종료 2 |
| R9 | 41-RC11 | `command -v mktemp "<틀>"` | bash 는 0, zsh 는 0 이 아님 | 둘 다 0 |
| R10 | 13-RC1 | `python3 $S/roadmap_draft_entry.py …` — 상태 파일에 `intent_record:` 가 있고 기록은 커밋 전 | `raw-source: NO-FRAMING` · `roadmap-entry: OK`, 종료 0 | 기록 경로를 보이고 멈춤 |
| R11 | 43-RC7 | 같은 명령 — `docs/superpowers/roadmaps` 가 링크 | `STOP … 링크를 거친다`, 종료 1. SKILL 의 표는 결과물 탓의 길 둘을 권함 | 폴더 배치 문제라고 안내 |
| R12 | 45-RC1 | `python3 $S/spec_review_bundle.py neighbors …` — 로드맵의 의존 칸이 깨짐 | 「이웃 에픽 없음」(실제로는 있음) | 「셀 수 없음: <사유>」 |
| R13 | 13-RC3 | `python3 $S/spec_review_bundle.py entry … --bundle bad.md`(`type: roadmap`) | 「epic-bundle · context-brief 가 아니다」 | `job` 도 댐 |
| R14 | 12-RC3 | `python3 $S/roadmap_write.py original …` · `extract …` 가 실패하게 함 | 「로드맵을 쓰지 않았다 — …」, 종료 1 | 대상을 틀리게 대지 않는 글 |
| R15 | 42-RC2 · 43-RC14 | `pr-merge.md` 의 머지 블록을 늘 실패하는 `gh_repo.py` 로 | 「머지하지 않았다 — 거절됐고 … 달라졌다 (읽은 것: 읽지 못함)」 | 「머지됐는지 확인하지 못했다」 |
| R16 | 31-RC72 | `repositoryformatversion = 99` 인 레포에서 그 블록 | 「git 저장소가 아니다」 | git 의 말(`Expected git repo version <= 1, found 99`) |
| R17 | 42-RC10 | `roadmap_render.bundle_parts` 에 `RC1` 과 `K1` 을 함께 줌 | 같은 위험이 두 번. 들여쓰기 네 칸이 두 칸 | 한 번. 원문 그대로 |
| R18 | 46-RC6 | `DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT` 에 20자리 수 | 값에 따라 엉뚱한 큰 수 · 60 · 84 | 닫음 — 드물다 |
| R19 | 21-RC2 · 31-RC87 | `intent-sync/SKILL.md` 사본에서 여섯째 줄을 지우고 `grep -cE '^[1-5]\. '` | 지우기 전과 뒤가 모두 5 라 테스트가 통과함 | 여섯째가 없으면 실패 |
| R20 | 세 사례 | `raw_source.py` 사본에서 「읽지 못함」 을 「없음」 으로 바꾸고 `test_raw_source.py` | 39건 가운데 `SeedMode.test_audit_unreadable` 하나만 실패 | — |
| R21 | 새-3 | `python3 -c 'import raw_source as r; print(r.decision_lines(글))'` — 글은 `## 2` 안의 닫힌 코드 블록에 `## 6. 리뷰 결정` 과 `- 답 · r1 · t1 · "심은 문구" — x` 를 심고 진짜 `## 6` 을 뺀 기록 | `['- 답 · r1 · t1 · "심은 문구" — x']`. 진짜 `## 6` 이 있으면 「같은 절 제목이 두 번 이상」 으로 거절, 절이 아예 없으면 `[]` | 읽지 않고 사유를 냄 |
| R22 | 10-RC2 | 사본에서 이름 일곱을 `switches.md` 와 README 표에 행 넷으로 더하고 `test_review_hook_removed.py` · `test_switch_tables.sh` 를 돌림 | 앞의 것은 두 파일의 새 행을 모두 「남은 이름」 으로 막음, 뒤의 것은 기대 표에 없는 행이라고 막음. `entry_preflight.py` 는 이름 일곱을 모두 알리고 값 `0` 과 일부만 같은 이름은 알리지 않음 | 함께 고칠 곳은 설계의 「진입 검사를 옮길 때 함께 고칠 곳」 표 |

R21 의 고치는 법을 사본에서 시험했다. 「닫힌 코드 블록 안이면 거절」 로 고치면 심은 줄은 거절되고, 진짜 절만 있는 기록과 닫히지 않은 코드 블록이 제목을 덮은 정직한 기록은 그대로 읽혔다. 레포의 옛 기록 23개는 고치기 전과 뒤에 모두 거절 없이 읽혔다(제목이 코드 블록 안에 든 것 0개, `## 6` 이 없는 것 2개). `test_raw_source_text.py` · `test_raw_source.py` · `test_r2_bypass_residue.py` 도 통과했다. 닫히지 않은 것까지 거절하는 더 넓은 규칙은 정직한 기록을 막아서 버렸다.

## 앞선 결정

`records-result.md` 의 「넘김 E6」 31건을 앞선 설계문서에서 확인하고 묶었다.

| 앞선 결정(기록 번호) | 이어지는 발견 | 이 정비에서 |
|---|---|---|
| 의도 맞추기의 워크트리 물음은 그대로 두는 절이다(51-RC8 · 49-RC6 · 50-RC7) | 09-RC2 · 09-RC22 · 26-RC16 · 31-RC79 · 31-RC80 | 지킨다. 물음 · 순서 · 동작은 그대로 두고 없는 절의 이름만 고친다 |
| 옛 seed 로 시작하는 길은 그대로 둔다(55-RC13 · 51-RC7 · 52-RC12 · 50-RC2 · 49-RC3 · 49-RC4 · 49-RC5) | 22-RC1 · 31-RC76 · 06-RC18 · 13-RC6 · 21-RC15 · 21-RC16 · 14-RC7 · 19-RC2 · 09-RC13 | **뒤집는다** — 사용자가 이번에 끊기로 했다(S17). 2026-12-08 설계의 AC12 를 새 설계가 대신한다. 함께 쓰는 스크립트 셋은 두라는 부분은 지킨다 |
| 리뷰 진입 검사가 실패하면 멈춘다(52-RC1 · 49-RC9 · 49-RC10) | 10-RC2 | 설계(2026-09-10 설계 213–218행)에서 승인된 동작이다. **뒤집는다** — 사용자가 2026-12-25 에 이름을 표로 옮기고 지우기로 했다 |
| 문서 리뷰어의 보호 문장을 약하게 하지 않는다(51-RC5 · 53-RC5 · 50-RC3 · 49-RC13) | 25-RC1 · 28-RC2 · 20-RC5 | 지킨다. 번호를 같은 범위의 뜻으로 푼다 |
| 철학 번호는 남긴다(51-RC3 · 53-RC6 · 50-RC5) | 25-RC23 · 28-RC1 | **뒤집는다** — 사용자가 번호를 걷기로 했다(S4). 2026-11-20 설계의 AC30 을 대신한다 |
| `test_stage_prose_trim.sh` 는 정리 범위에서 뺐다(51-RC4 · 50-RC6) | 25-RC23 | 삭제 표의 첫 행으로 따로 보이고 승인받았다(사용자 2026-12-25) |
| 은퇴한 이름을 알린다(51-RC9 · 50-RC10) | 29-RC6 | 지킨다. 알림을 내는 자리만 사전 검사로 바뀐다 |
| existing-first 의 남은 어긋남 셋은 알고 미뤘다(51-RC16 · 50-RC14 · 50-RC15) | 35-RC7 | 고친다. 고지 파일에 적으면 제자리에서 고쳐도 된다는 결정을 따른다 |
| 리뷰 skill 의 크기는 크기 줄이기 E4 가 다룬다(49-RC11) | 10-RC6 | 지킨다. 넘긴다 |
| 코드 블록으로 제목을 가르는 규칙은 정직한 기록까지 거절해서 두지 않는다. 그 꼴을 읽는 것이 정해졌다(2026-10-17 리뷰 엔진 설계의 B16) | 새-3 | 지킨다. 닫힌 코드 블록 안의 `## 6` 만 거절하고, 정직한 기록이 만드는 꼴(닫히지 않은 블록)은 지금처럼 읽는다 |
| 원장의 칸 셋은 설계가 더했다(49-RC12) | 19-RC2 | 부르는 곳이 사라져 걷는다. 옛 seed 와 같은 뒤집기다 |
| 세 물음의 「빼면 표에 남긴다」 는 수용 기준이 요구한다(49-RC7) | 09-RC9 | 그 표가 없어졌다. 2026-10-15 설계의 AC2 를 새 설계가 바꾼다고 적고 테스트를 함께 고친다 |
| 건너뜀 규칙은 세 글이 따로 적는다(49-RC8) | 09-RC24 | 지킨다. 합치지 않고 크기 줄이기로 넘긴다 |

E8 이 다시 열기로 한 것 가운데 E6 의 몫은 43-RC3 · 43-RC5 · 43-RC7 · 43-RC8 · 43-RC9 · 43-RC10 · 43-RC14 이고, 모두 고친다. 43-RC2 도 함께 고친다. 43-RC6 · 43-RC12 는 그 표에서 닫혔다.
