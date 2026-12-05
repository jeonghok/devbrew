# 있는 테스트 정리 PR 4b-1 — spec-distill 정리(지우기 · 합치기) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 4b-1 판정 표(1–24 + B+1, 받는 쪽 R2–R6)대로 `plugins/spec-distill/tests/` 에서 사람만 읽는 글을 무는 단언을 지우고(첫째 줄), 다른 테스트가 이미 지키는 단언을 덜거나 받는 쪽으로 옮긴다(둘째 줄). 파일째 지우는 것은 다섯이다(handoff 셋 · `test_hooks.sh` · `test_kill_switches_v060.sh`). 옮기지 않고 사라지는 확인은 `docs/removed-tests.md` 에 한 줄씩 적는다(설계 §7).

**Architecture:** PR 4a(#363 · `580c1a1d3`)가 머지된 main 위에서 한다 — 이 브랜치는 main `580c1a1d` 를 합쳤다(`be9627dbe`). `test_check_verbatim_coverage.sh` 는 4a 가 고친 뒤의 줄에서 고친다. 표의 행마다(관련 행은 묶어) 과제 하나다. 옮기는 행은 받는 쪽에 먼저 더해 실패를 본 뒤 옛 자리를 지운다. 보안 행(12 · 13 · 20/R2 · 22/R4)은 변이 넷(삭제 · 추가 · 반전 · 형태)과 양성 대조를 고치기 전 커밋(옛)과 고친 커밋(새)의 `git archive` 사본에 같은 글자로 건다. 19 는 경계라 변이 하나와 양성 대조다. 4b-4 · 4b-10 이 기다리던 #360(`d7fa66eb1`) · #357(`36bd24946`)은 main 에 머지됐다 — 과제 14 · 15 는 다른 과제처럼 돈다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · python3 3.9 · unittest · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §2 · §4 대상 1 · 2 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr4b1-final.md` 의 「먼저 볼 것」 · 「PR 4b-1」 절(1–24 + B+1) · 받는 쪽 R2–R6 · 「A 의 구체 주장 확인」 · 끝의 「사용자 답 (2026-11-29) — PR 4b-1」. 근거 원문은 같은 폴더 `table-pr4-a.md`(4b 절 · §5 교차 참조). #337 목록은 `pr4-337-list.md`, 머지 순서는 `merge-order-notes.md`. 승인 줄은 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-11-29 · PR 4b-1 판정 표」. 앞 PR 계획은 `docs/superpowers/plans/2026-11-29-test-prune-spec-distill.md`(PR 4a — 계측기 꼴을 여기서 가져온다). 표의 행은 아래에서 `4b-<번호>` 로 부른다. 이 계획의 줄 번호는 합친 HEAD(`be9627dbe` — main `580c1a1d` 위) 기준이다. 승인 표의 줄 번호는 `3d0d6c4d6` 기준이라, 두 번호가 다른 자리는 「표 :N」 을 함께 적는다. main 이 더 움직였으면 과제 1 이 다시 맞춘다.

**사용자 답이 정한 것(바꾸지 않는다).** 4b-24 `test_probe_sweep_residue.sh` 둠(고치지 않는다) · 4b-21 `test_hooks.sh` 는 :36 하나만 `test_review_hook_removed.py` 로 옮기고 파일을 지운다 · 4b-23 `test_pm_interview_entry.sh` AC31 은 :48–53 둘째 · :54–70 첫째 · 4b-4 는 #360 뒤 · 4b-10 은 #357 뒤(지휘자 — 둘 다 머지됨) · 4b-14 는 4b-1 이 `test_brief_review_meta.sh` 표 :99–104(지금 :98–103)를 남기는 동안만 선다 · K5 end_gates 표 :83 · :87(지금 :84 · :88) 남김.

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 17 Step 9(PR 본문 재료 — 승인 표 그대로 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행) |
| AC6 | 과제 1 Step 5(고칠 자리가 표의 행뿐) · 과제 17 Step 4(바뀐 파일 대조) |
| AC7 | 과제 7 · 10 · 12 의 변이 넷 표 · 과제 9 Step 5(4b-19 경계 변이) · 보안 범위를 지우지 않음(과제 3 · 5 · 6 의 「남김」 줄) |
| AC8 | 「지운 것 기록 줄」 표의 D1–D27 — 과제마다 그 줄을 더하는 걸음 · 과제 17 Step 10(PR 번호 채움) |
| AC9 | 과제 10 · 11 · 12 의 「지운 이름 찾기」 걸음 · 과제 17 Step 3 |
| AC10 | 과제 17 Step 3(§5 점검 · 테스트 다섯) |
| AC11 | 과제 16 |
| AC12 · AC14 | 과제 17 Step 4(금지 파일 · 판 올림 없음) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 4b-1 에는 넷째 줄로 줄인 글자 확인이 없다(첫째 · 둘째 줄뿐 — 과제 17 Step 9 에 그대로 적는다) |
| AC16 | 「해당 없음」 — 4b-1 이 고치는 파일 가운데 §4 의 5(작업 트리 · `~/.claude` · 고정 `/tmp`)에 든 것이 없다. 리뷰가 확인한다 |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. 지휘자가 읽고 사용자에게 물을지 정한다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수)를 바꾸는 것이다. **표의 「없음」 이 서지 않던 자리 K5 · K6 은 정해졌다 — K5 는 사용자 답(2026-11-29 「남김 (권장)」), K6 은 지휘자 결정(남김). 나머지 K 는 승인 표 · `docs/testing.md` · 앞 PR 선례 안의 구현 선택으로 받았다(지휘자 검토). main `580c1a1d` 를 합친 뒤 바뀐 K2 · K20 · K22 와 새 K23 · K24 는 지휘자 검토 전이다(🆕 표시).**

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ | 4b-1 의 README 핀 :43–48 · :52–81(표 :46–51 · :58–82) | 지운다(첫째 줄 · D3). `:49` `KS` 추출과 `:50` Law 2 단언은 둔다 | 표 칸이 「지우거나 둘 이유를 적는다」 로 맡겼다. README 는 사람만 읽는 글이고 4b-7 · 4b-8 · 4b-10 과 기준을 맞춘다. `KS` 는 둠인 :88–97 이 읽는다. Law 2 줄은 `CLAUDE.md` 「Principles Instantiated」 규칙이 README 에 요구하는 항목이라 4b-8 이 남기는 「Principles 절 실재」 와 같은 기준이다 | 둠 + 이유 한 줄 |
| K2 ✎ 🆕(바뀜) | `test_readme_sync.sh:17` 「qg 락과 같은 관용구로」 · 설계문서 `## 미룸` 의 그 행(:285) | #362 가 두 주석의 qg 파일 이름을 덜고 「spec-distill 주석 둘 … E4 PR 5b」 행을 지웠다 — 그 행은 없다. 대신 #362 가 더한 :285 행(받는 곳 「없음 — E4 PR 4b-1 이 판 하한 문단 … 을 지울 때 함께 사라진다」)이 이 PR 몫이다. :17 은 과제 5 Step 3 이 다시 쓰는 머리말 :1–30 안이라 함께 사라지고, `test_brief_review_meta.sh:23` 「test_readme_sync.sh와 같은 관용구로」 도 과제 3 이 지우는 :18–37 안이다. 과제 17 Step 7(가)가 :285 행을 지운다 | 받은 일이 끝났는데 행이 남으면 다음 세션이 남은 일로 읽는다(4a K8 선례) | 행을 두고 받는 곳만 고침 |
| K3 ✎ | 4b-15 의 딸린 줄 | `test_end_gates.sh` :69 의 `CMS` 추출은 :75 를 지우면 쓰는 곳이 없어 뺀다. `BSS` · `BHF` · `bhsec` 는 남는 :84 · :88 이 읽어 둔다. :70 양성 대조는 `BSS` 하나로 줄인다. :66 주석은 :76 의 양성 짝이 `test_review_handoff_order.sh` 「F4 AC3: 공통 지시 절이 네 문장을 싣는다」 라고 고친다 | 죽은 추출을 남기지 않는다 | `CMS` 추출과 둘짜리 양성 대조를 남김 |
| K4 ✎ | 4b-6 의 딸린 줄 | `test_entry_guidance.sh` 의 `TPL_LINE` · `RM_REL` · `TOK` · 「안내 줄과 로드맵 상대경로를 읽었다」 양성 대조(:31 · :33–35)도 RMAP 비교와 함께 지운다 | 그 줄들은 RMAP 비교에만 쓰인다 | 남김 |
| K5 ✎ **사용자 답** | 4b-15 의 :83 · :87(합친 HEAD :84 · :88 — 같은 두 단언, main 이 위 :43–45 에 한 줄을 더해 밀림. 아래 이 행의 번호는 답할 때의 번호다) | **남긴다**(사용자 답 2026-11-29 「남김 (권장)」). :83 은 「brief 지시 파일과 에픽 넘김 줄의 원칙 문장이 같은 글자」 를, :87 은 마지막 전체 리뷰의 묻는 구절이 같은 글자임을 한 리터럴로 묶는 확인이라, 지우면 한쪽 문서만 고쳐도 아무 테스트가 갈림을 못 잡는다. 4b-15 는 :74(지금 :75 — 공통 지시 네 문장)만 덜어 `test_review_handoff_order.sh` 쪽에 맡긴다 | 표 B 칸 「고치면 잃는 확인: 없음」 이 이 둘에서는 서지 않는다 — 계획 담당자가 짚고 사용자가 정했다 | 표대로 :83 · :87 도 지움 |
| K6 ✎ **지휘자 결정** | 4b-23 AC2 의 description 단언(:30–32) | 지우지 않고 남긴다(확인을 더 남기는 쪽이라 사용자에게 묻지 않음 — 지휘자). 구현 보고와 PR 본문에 「표 범위 안이지만 상대가 없어 남김」 으로 적는다 | `shared/entry/check_invocation_surface.py` 는 name · user-invocable · 공식 키 밖을 보지만 description 실재는 보지 않는다(계획 담당자 확인 — `SKILL_KEYS` 는 키 이름 목록이다). 지키는 것이 남는데 상대가 없다 | 지우고 D25 에 「description 은 없음 — 받아들임」 |
| K7 ✎ | 4b-21 :36 의 받는 꼴 | `test_review_hook_removed.py` `TestDeletedFiles` 에 메서드 `test_gc_script_absent` 를 더한다. `DELETED` 튜플에 넣지 않는다 | `DELETED` 는 BASE 커밋에서 식별자를 도출하는 입력이라, 그 커밋에 없을 수 있는 경로를 넣으면 도출이 달라진다 | `DELETED` 에 넣음 |
| K8 ✎ | 4b-22 의 받는 꼴 | case 5(목록 꼴 토큰)는 `test_retired_switches_do_not_spare` 의 `envs` 에 더하고, case 6 은 메서드 `test_other_plugin_token_does_not_spare`, case 7 · 8 은 메서드 `test_ttl_hours_override` 로 `SafetyTest` 에 더한다. 양성 대조(스위치 없이 돌리면 지운다)는 이미 `OldSessionTest.test_old_folder_without_state_local_removed` 가 같은 준비로 지킨다 — 따로 옮기지 않고 R4 변이 표에 그 케이스를 양성 대조로 적는다 | 같은 준비 · 같은 단언의 케이스를 둘 두지 않는다 | 양성 대조 메서드를 따로 더함 |
| K9 ✎ | 4b-20 의 받는 꼴 | `test_handoff_design_mode.sh` 에 셋을 더한다 — `defer_target` 이 `Deferred to plan` 을 댄다 · `layer1` 에 `handoff_incomplete` 가 없다 · `## 층 2` 창의 `handoff_incomplete` 첫 줄이 `Handoff Context` · `/compact` · `암묵 컨텍스트\|implicit context` 를 함께 댄다(창 비면 ✗). 라벨은 옛 파일의 AC 번호(AC3 · AC2 · AC4)를 앞에 단다 | 옮긴 확인을 옛 라벨로 찾게 한다 | AC7 라벨로 통일 |
| K10 ✎ | 4b-8 의 남는 꼴 | `test_readme_sync.sh` :61 의 낱말 루프는 끄기 변수 이름 둘(`DEVBREW_SPEC_DISTILL_DISABLE_WEB` · `DEVBREW_SPEC_DISTILL_DISABLE_CODEX`)만 남긴다. :66–75 는 `pi_block` 추출을 남기고 단언은 「Principles Instantiated 절을 읽었다」(빈 값이면 ✗) 하나로 바꾼다 — 뒤 :235 · :241 이 그 창을 읽는다 | 표 A 칸 「끄기 변수 이름 둘 · Principles 절이 있는지는 남김」 | :68 의 첫 단언을 그대로 둠 |
| K11 ✎ | 4b-3 · 4b-18 · 4b-1 의 머리말 | 지운 단언을 말하던 파일 머리말 첫 줄을 남는 것에 맞춰 고친다(`test_compression_adopters.sh` :4 「압축 어휘를 갖는가」 · `test_seed_input_provenance.sh` :7 「끝에 … 분류기를 돌려」 · `test_brief_review_meta.sh` :2–3 · `test_readme_sync.sh` :1–30) | 머리말이 없는 확인을 대면 거짓 인용이다 | 과제 16 에서 한 번에 |
| K12 ✎ | 4b-18 의 `# guards:` | `test_seed_input_provenance.sh` 의 `# guards:` · `--emit-scanned` 에서 `plugins/spec-distill/scripts/seed_provenance.py` 를 빼고 `P=` 줄을 지운다. `seed_review_log.py` 는 이 PR 이 만든 일이 아니라 둔다 | 실행 블록을 지우면 이 파일은 그 스크립트를 읽지 않는다. 그 스크립트는 `test_seed_provenance.sh:2` 가 지킨다 | 선언 그대로 둠 |
| K13 ✎ | 4b-4(#360 뒤) | #360 이 `test_readme_and_changelog` 에 더한 `assertNotIn("conductor_mail", readme)`(:190)도 그 케이스와 함께 지운다. 그 몫은 #360 의 `test_mail_command_is_gone_from_every_surface`(:200–208 — README 를 코퍼스에 넣고 :208 이 그 사실을 단언)가 지킨다 — D6 의 「지금 지키는 것」 에 적는다 | 케이스째 지우는 것이 표의 판정이다 | 그 한 줄만 남김 |
| K14 ✎ | 4b-10(#357 뒤) | #357 이 머리말 「잠그는 파일」 줄(:4)에 적은 `plugins/spec-distill/README.md · plugins/spec-distill/CHANGELOG.md(9.2.0 절)` 를 뺀다 | 지운 단언의 대상을 머리말이 계속 대면 거짓 인용이다 | 머리말 그대로 |
| K15 | 변이 자리 | 보안 행마다 이 계획이 자리와 글자를 정한다(과제 본문). 옛에서 붉지 않으면 같은 갈래의 다른 자리를 고르고 까닭을 적는다 | 변이가 락의 전제를 공유하면 이빨을 못 잰다 | 구현자가 고름 |
| K16 | 옛 · 새 대조의 꼴(파일째 지우는 행) | 4b-20 · 4b-22 는 옛 쪽 명령(옛 파일 + 받는 쪽)과 새 쪽 명령(받는 쪽)이 다르다 — 라벨 집합이 아니라 「변이마다 옛 ✗ 하나 이상 · 새 ✗ 하나 이상」 으로 견준다 | 지운 파일의 라벨은 새 쪽에 없다 | — |
| K17 | 옮긴 뒤 한 번(보안 아님) | 4b-14 · 16 · 17 · 18 · 21 · 23 은 변이 하나로 「전에 잡던 것을 옮긴 뒤에도 잡는다」 를 본다(과제 본문이 자리를 정한다) | `docs/testing.md` 「망가뜨려 보기」 셋째 줄 | — |
| K18 | 지운 것 기록의 단위 | 표 행마다 한 줄(4b-1 은 셋, 4b-23 은 둘) — 모두 27줄(D1–D27). 날은 그 줄을 지운 커밋의 날 | 앞 PR 의 꼴(케이스 묶음마다 한 줄) | 단언마다 한 줄 |
| K19 | 기본 TMPDIR 한 바퀴 | 마무리에서 고친 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"`(`/var/…` 링크 꼴)로 한 번 더 돈다 | PR 2 의 C1 을 시간 재기 · 변이 · 지휘자 대조가 모두 놓쳤다 | 지휘자 TMPDIR 만 |
| K20 🆕(바뀜) | 설계문서 합침의 4b-1 승인 줄 | main 이 이미 「표 승인 · 2026-11-29 · PR 4b-1 판정 표 …」 줄을 싣는다(#362 가 옮김 · 4a 계획 검토 줄 뒤). 이 브랜치의 같은 날 줄은 더하지 않고, main 줄에 없던 글(행 수 · 표 경로 · 담당자 · probe_sweep 의 E5 갈림 · removed-tests 한 줄씩)만 그 줄에 합친다 — `be9627dbe` 가 그렇게 풀었다 | 같은 승인을 두 줄로 적으면 다음 세션이 두 번 승인한 것으로 읽는다(4a 선례 — 지휘 기록 4a 승인 줄) | 두 줄을 둠 |
| K21 | 이력 꼬리표 쓸기의 범위 | 4a K7 그대로 — 주석 · 실패 메시지 안의 이력 꼬리(계획 · 과제 · 라운드 · 리뷰 지적 번호 · 커밋 해시 · 날짜+고침 · PR 번호)를 던다. 케이스 라벨 머리(`T18:` · `S2a3:` · `C4(사실):` 등)와 요구 앵커(AC · § · R 번호), 단언 대상 글자, 제품 쪽 참조 이름은 둔다 | 지휘자 지시 | 라벨 머리도 덜기 |
| K22 🆕(바뀜) | 관문 셋 | 셋 다 열렸다 — 4a(#363 · `580c1a1d3`) · #360(`d7fa66eb1`) · #357(`36bd24946`)이 main 에 있고 이 브랜치가 합쳤다. 멈추는 갈래 · 건너뛰는 갈래를 두지 않는다 — 과제 1 은 머지 커밋이 HEAD 의 조상인지만 적는다 | 지휘자 지시(관문) · 쓰지 않는 흐름을 지키는 걸음을 두지 않는다(계획 입력 줄) | 관문 걸음을 그대로 둠 |
| K23 🆕 | 설계문서 `## 미룸` :282 행(M3 · M7) | 행의 M7 절반(`conductor_mail._check_about` — #360 이 그 모듈을 지움)을 덜고 M3 절반과 이유 · 받는 곳은 그대로 둔다. 과제 17 Step 7(나) | #363 통합 리뷰 「뒤 에픽이 고침 — 4b-1(없으면 PR 6)」. 없는 모듈을 가리키는 행은 거짓 인용이다 | 행을 그대로 두고 PR 6 이 덜기 |
| K24 🆕 | 4b-10 의 D12(#357 뒤) | #357 이 세 케이스를 다시 써 README 의 지운 이름 부재 단언 셋(`qg_answered.py` · `--answered` · 「`--answered` 파일은」)이 그 안에 들었다. 표대로 케이스째 지우고, D12 「지금 지키는 것」 에 `qg_answered.py` 의 README 부재는 `plugins/spec-distill/tests/test_stage_words.sh`(GONE 이 README 를 코퍼스에 넣는다)가 지킨다고 적고 `--answered` 의 README 부재는 지키는 곳이 없다(받아들임)고 적는다 | 표의 판정(첫째 — README · 나간 판 절)은 그대로 선다. 바뀐 것은 케이스 안 글자다 — 지휘자 재판정 대기 | `--answered` README 부재 한 줄을 남김 |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 고치는 파일은 아래 「파일 표」 뿐이다. 4b-24 `test_probe_sweep_residue.sh` 는 손대지 않는다(사용자 답 「둠」). 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **#337 표 밖 단언은 바이트 그대로 둔다** — `test_end_gates.sh` 의 B-S 루프 안 「줄만 지우고 audit 을 그대로 두면 …」(:223 · 표 :222) · 「줄 하나만 지우면 …」(:225 · 표 :226) · `BS_NOFENCE` 정의와 두 단언(:234–236 · 표 :236–238). 줄이 옮겨 가도 글자는 같아야 한다(과제 6 Step 5 가 잰다).
- **4b-14 가 기대는 줄은 지우지 않는다.** `test_brief_review_meta.sh` 의 「C4(사실)」 루프(:98–103 · 표 :99–104 — 두 SKILL 에 공유 러너 codex 게이트 펜스가 정확히 하나)는 4b-14 가 `test_brief_codex_axes.sh` :72–78 을 지우는 근거다. 이 PR 안에서도, 과제 16 의 쓸기에서도 그 루프의 단언을 바꾸지 않는다. 뒤 PR 이 그 루프를 줄이려면 4b-14 의 마커 · 러너 호출 확인을 먼저 되살려야 한다 — 이 사실을 PR 본문 「겹침」 에 적는다.
- **보안 범위는 남긴다**(표 「보안 확인이 섞였는가」 칸): `test_brief_review_meta.sh` :82–103(끄기 스위치 서술 · 펜스 사실) · `test_check_verbatim_coverage.sh` :781–802(4a 뒤 · 표 :771–792) · `test_readme_sync.sh` :61 의 끄기 변수 이름 둘 · `test_conductor_state_branch_docs.py` :114–115(secret 두 구절 — #360 이 표 :59–64 의 케이스를 지우고 이 자리에서 다시 문다) · :143–169(`Closure` · 표 :130–158) · `test_blind_spot_prober_frontmatter.sh` :13–16(model 줄 — qg `test_agent_model_mutation.sh` 가 겨눈다) · `test_coverage_mapper_frontmatter.sh` :16–18 · `test_handoff_design_mode.sh` :38–66.
- **지운 것 기록(설계 §7).** 확인이 다른 테스트로 옮겨지지 않고 사라지면 `docs/removed-tests.md` `## 항목` 끝에 아래 「지운 것 기록 줄」 표의 줄을 하나씩 적는다. 상대가 이미 다 지켜 옮길 것이 없던 둘째 줄 덜기도 적고, 「지금 지키는 것」 에 그 경로를 적는다. **받는 쪽으로 옮긴 확인**(4b-20 의 옮긴 셋 · 4b-21 :36 · 4b-22 case 5–8)은 적지 않는다. 꼴: `- <지운 날> · <테스트 파일 · 케이스> · 지키던 것: <한 문장> · 판정: <첫째 줄(지키는 것을 댈 수 없다) | 둘째 줄(같은 것을 다른 테스트가 지킨다)> · 지금 지키는 것: <경로 | 없음 — 받아들임> · PR #<번호>`. 날은 지운 커밋의 날, PR 번호는 PR 을 연 뒤 같은 PR 의 다음 커밋에서 채운다(과제 17 Step 10). 줄 번호는 합친 HEAD 의 번호로 쓴다.
- **옮기는 확인은 받는 쪽 먼저.** 받는 쪽에 더하고 → 그 확인이 실패하는 꼴(변이 사본)을 한 번 보고 → 녹색을 보고 → 커밋한 뒤 옛 자리를 지운다.
- **변이 견주기의 꼴.** `$W/mut.py` 로만 한다(과제 2). 사본은 `git archive <커밋>` 을 `$W/m/<이름>/` 에 푼다 — 작업 트리 · 제품 파일을 고치지 않는다. 옛 = 그 과제의 고치기 전 커밋, 새 = 고친 커밋. 같은 변이를 같은 글자로 건다 — 자리가 0개면 무효, 둘 이상이면 `nth` 로 짚는다. 기대: 변이마다 옛 · 새 모두 ✗ 하나 이상, 변이 없는 두 사본은 실패 0(양성 대조). **옛만 잡는 변이가 나오면** 옮기다 이빨이 빠진 것이다 — 받는 쪽을 고쳐 다시 견준다. 고칠 수 없으면 멈추고 보고한다. 변이가 옛에서도 붉지 않으면 무효다(K15). 변이 전에는 커밋해 둔다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`.
- **같은 결과의 기준.** 셸 테스트는 ✓/✗ 라벨 목록(`^  [✓✗] ` 줄)과 `Total` 줄, python 은 `-v` 케이스 id 와 결과다. 과제마다 고치기 전(과제 2 기준값) · 뒤를 견준다. 다른 것은 그 과제가 정한 뺌 · 더함뿐이어야 한다.
- 새 파일을 만들지 않는다. 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755 다.
- 판을 올리지 않는다 — 바뀌는 파일이 `plugins/spec-distill/tests/` · `docs/` 뿐이어야 한다(CLAUDE.md 판 올림 규칙의 제외). `plugin.json` · `CHANGELOG.md` · `README.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `docs/testing.md` · 제품 파일(`plugins/*/scripts/` · `agents/` · `skills/` · `references/` · `shared/`)을 바꾸지 않는다 — 변이는 사본에서만 건다.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}` 로 쓴다. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh 다 — 파이프 종료 코드는 `bash -c` 안에서 잡는다. python 파일 읽기 · 쓰기에 `encoding="utf-8"` 를 쓰고, 긴 한글 줄은 인접 문자열로 나눈다. git 경로 꼴은 `'plugins/*/tests/*'` 다.
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일 · 받는 쪽 · 그 파일을 읽는 레포 락만 돈다. AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.2.0/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-sd-b1 --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`. 지휘자가 dispatch 에 다른 잠금 명령을 주면 그것을 따른다. 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다.
- git: 커밋은 pathspec 으로만 한다(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(spec-distill): …` · `docs: …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>` 를 단다. 금지: `git stash` · `git checkout --` · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git. 격리 자리의 셸이 복합 명령을 막으면 스크립트 파일로 써서 `bash <파일>` 로 돈다.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-sd-b1`)다. 기준값 · 보고 · 사본 · 진행 원장 사본은 그 아래 `W=$TMPDIR/e4-pr4b1/` 에 둔다(worktree 가 세션 재개에 사라질 수 있다).
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus 다. 재기만 하는 걸음(과제 2)과 주석만 덜기(과제 16) · 단순 지움(과제 머리에 「Sonnet 허락」 으로 적은 과제)은 Sonnet 을 허락한다. 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 쓴 테스트 코드 · 계획이 정한 변이」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **딸린 변수 · 추출이 남거나 먼저 지워진다.** 단언을 지운 뒤 그것만 쓰던 변수(`PJ` · `CL` · `SPEC` · `RMAP` · `CMS` · `BB` · `README_SD` 등)가 남으면 죽은 코드이고, 남는 단언이 쓰는 변수(`KS` · `pi_block` · `ON` · `SHARED` · `USED`)를 지우면 `set -u` 에서 파일이 멈춘다 — 과제마다 「지운 뒤 그 이름을 grep」 걸음과 `bash -n` · 실행으로 본다.
2. **양성 짝을 잃은 부재 단언.** 짝 단언을 지우면 남는 부재 단언이 공허해진다. 남는 부재 단언마다 같은 파일이나 이름으로 댄 다른 파일에 짝이 있는지 본다 — 특히 `test_end_gates.sh` :76 · :85 · :89(과제 6 Step 4) · `test_brief_codex_axes.sh` 부재 락 :41–56(링크 양성 짝 :58–69 는 남김).
3. **새로 들인 글자가 부재 코퍼스에 걸린다.** 받는 쪽에 은퇴 스위치 이름 · gc 파일 이름 · `Handoff Context` 같은 글자를 더하면 `plugins/spec-distill/**` 을 훑는 부재 락(`test_review_hook_removed.py` · `test_probe_sweep_residue.sh`)이나 `shared/tests/test_no_new_duplication.sh` 에 걸릴 수 있다 — 받는 쪽을 고친 과제마다 그 셋을 돈다.
4. **`# guards:` 선언이 지운 대상을 계속 댄다.** `test_end_gates.sh`(CHANGELOG · README) · `test_seed_input_provenance.sh`(K12)의 선언과 `--emit-scanned` 출력이 함께 바뀌어야 한다 — `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 를 그 과제에서 돈다.
5. **링크 꼴 TMPDIR.** 받는 쪽 셋(`test_handoff_design_mode.sh` · `test_review_hook_removed.py` · `test_ledger_sweep.py`)과 `test_state_root.sh` 는 경로를 다룬다 — 마무리에서 기본 TMPDIR 로 한 바퀴 돈다(K19 · 과제 17 Step 2).

---

## 파일 표

`plugins/spec-distill/tests/` 기준(다른 폴더는 레포 기준).

| 파일 | 맡는 일 | 과제 |
|---|---|---|
| `test_brief_review_meta.sh` | 4b-1(+K1) | 3 |
| `test_check_verbatim_coverage.sh` · `test_compression_adopters.sh` · `test_entry_guidance.sh` · `test_parallel_recommend_docs.sh` · `test_handover_repairs.sh` · `test_roadmap_migrate.py` | 4b-2 · 3 · 6 · 9 · 11 · B+1 | 4 |
| `test_readme_sync.sh` | 4b-7 · 4b-8 | 5 |
| `test_end_gates.sh` | 4b-5 · 4b-15(:75 만 — K5) · R6(:66 주석) | 6 |
| `test_blind_spot_prober_frontmatter.sh` · `test_coverage_mapper_frontmatter.sh` | 4b-12 · 4b-13 | 7 |
| `test_brief_codex_axes.sh` | 4b-14 | 8 |
| `test_reviewing_spec_design_only.sh` · `test_reviewing_spec_state_keying.sh` · `test_seed_input_provenance.sh` · `test_workspace_invariance.sh` | 4b-16 · 17 · 18 · 19 | 9 |
| `test_handoff_design_mode.sh` · handoff 셋(지움) | 4b-20 · R2 | 10 |
| `test_review_hook_removed.py` · `test_reviewing_spec_design_only.sh`(:81 주석) · `test_hooks.sh`(지움) | 4b-21 · R3 · R5 | 11 |
| `test_ledger_sweep.py` · `test_kill_switches_v060.sh`(지움) | 4b-22 · R4 | 12 |
| `test_pm_interview_entry.sh` | 4b-23(+K6) | 13 |
| `test_conductor_state_branch_docs.py` | 4b-4 | 14 |
| `test_qg_review_readable.sh` | 4b-10 | 15 |
| 위 파일 전부 | 이력 주석 · 꼬리표 | 16 |
| `docs/removed-tests.md` | D1–D27 · PR 번호 | 3–15 · 17 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | main 이 더 움직였을 때의 합침 충돌(K20) · `## 미룸`(K2 · K23 · 리뷰 후속) | 1 · 17 |

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`$W/receivers.txt`): `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh` · `plugins/spec-distill/tests/test_probe_sweep_residue.sh` · `shared/tests/test_no_new_duplication.sh` · `plugins/spec-distill/tests/test_reviewing_brief_skill.sh`(4b-14 상대) · `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh`(USED 같은 글자) · `plugins/spec-distill/tests/test_reviewing_spec_residue.sh`(4b-17 상대) · `plugins/spec-distill/tests/test_seed_provenance.sh`(4b-18 상대) · `plugins/spec-distill/tests/test_state_root.sh`(4b-19 상대) · `plugins/spec-distill/tests/test_yaml_scalar_single_definition.py`(4b-21 상대) · `shared/tests/test_invocation_surface.sh` · `shared/tests/test_skill_cost_class_place.sh`(4b-23 상대) · `plugins/quality-gates/tests/test_agent_frontmatter_keys.sh` · `plugins/quality-gates/tests/test_agent_model_mutation.sh`(4b-12 · 13 상대 · model 줄).

## 지운 것 기록 줄 (D1–D27)

「테스트 · 케이스」 칸의 경로는 `plugins/spec-distill/tests/` 아래다(줄에는 전체 경로를 쓴다). 줄 번호는 합친 HEAD 에서 맞춘다. 판정 「첫째」 = `첫째 줄(지키는 것을 댈 수 없다)`, 「둘째」 = `둘째 줄(같은 것을 다른 테스트가 지킨다)`.

| # | 과제 | 테스트 · 케이스 | 지키던 것 | 판정 | 지금 지키는 것 |
|---|---|---|---|---|---|
| D1 | 3 | `test_brief_review_meta.sh` · T15 판 하한 · CHANGELOG [0.24.0] · 옛 판 절 셋(:25–37) | plugin.json 판이 0.26 이상이고 CHANGELOG 옛 판 절이 남아 있다 | 첫째 | 없음 — 받아들임 |
| D2 | 3 | `test_brief_review_meta.sh` · T29 · C5 · T31(:110–174) | 2026-07-27 설계문서 §6.3 열거표 · §5.5 정규화 순서 글자 · `check_verbatim_coverage.py` 실재 | 첫째 | 없음 — 받아들임(스크립트 실재는 `plugins/spec-distill/tests/test_check_verbatim_coverage.sh` 가 그 스크립트를 돌려 본다) |
| D3 | 3 | `test_brief_review_meta.sh` · T15 README 컴포넌트 이름 · C4 흐름 그림(:43–48 · :52–81) — K1 | README 가 brief 자리 리뷰어 이름과 흐름 그림의 차례를 적는다 | 첫째 | 없음 — 받아들임 |
| D4 | 4 | `test_check_verbatim_coverage.sh` · README · CHANGELOG 문장(:803–810) | README · CHANGELOG 가 대조의 시점 · 출처 한계를 적는다 | 첫째 | 없음 — 받아들임 |
| D5 | 4 | `test_compression_adopters.sh` · 압축 불변량 · 확산-후-압축 낱말(:120–128) | 채택 skill 표면에 「의도 · steering · 방향 · goal」 · 「확산 … 압축 · 깎」 낱말이 한 줄 이상 있다 | 첫째 | 없음 — 받아들임 |
| D6 | 14 | `test_conductor_state_branch_docs.py` · `Documents.test_readme_and_changelog` · `LeaderSeatDocs.test_readme_and_changelog_section_of_8_28_0` | README 낱말과 CHANGELOG 8.26.0 · 8.28.0 절의 낱말 | 첫째 | 없음 — 받아들임(README 의 `conductor_mail` 부재는 `plugins/spec-distill/tests/test_conductor_state_branch_docs.py` `test_mail_command_is_gone_from_every_surface` — K13) |
| D7 | 6 | `test_end_gates.sh` · CHANGELOG · README 문장(:257–265) | CHANGELOG · README 가 쉬운 말 문장을 쓰고 옛 낱말이 없다 | 첫째 | 없음 — 받아들임 |
| D8 | 4 | `test_entry_guidance.sh` · 옛 로드맵 비교 갈래(RMAP — :11 · :22 의 RMAP · :31–43) | 고치지 않는 기록 로드맵(2026-10-11)의 지휘자 안내 줄이 템플릿 줄과 경로 · 은퇴 구절만 다르다 | 첫째 | 없음 — 받아들임(템플릿 쪽 단언은 같은 파일에 남는다) |
| D9 | 5 | `test_readme_sync.sh` · T20 판 하한 · CHANGELOG 옛 판 절 · XX 자리표시(:40–59) | plugin.json 판이 0.26 이상이고 CHANGELOG 옛 판 절이 남아 있다 | 첫째 | 없음 — 받아들임 |
| D10 | 5 | `test_readme_sync.sh` · README 낱말 열 · AC14 네 사실 · 서두 2파일 쌍 · R10 멈춤 불릿(:61–83 · :239–245) — K10 | README 가 그 낱말 · 문장을 적는다 | 첫째 | 없음 — 받아들임(끄기 변수 이름 둘 · Principles 절 실재는 같은 파일에 남는다) |
| D11 | 4 | `test_parallel_recommend_docs.sh` · plugin.json 판 · CHANGELOG 8.11.0 · README · control_plane docstring · 설계문서 문장(:131–133 · :135–152 · :158 · :175–188) | 사람만 읽는 글과 나간 판 절의 문장 | 첫째 | 없음 — 받아들임 |
| D12 | 15 | `test_qg_review_readable.sh` · readme-new-words · readme-matches-behavior · changelog-reenter-finished(README 핀 · CHANGELOG 9.2.0 절 · :328–346) | README 가 새 동작 이름 · 잠금 인자 하나만 붙인 호출 줄 · 지휘자 qg 자리 둘을 적고 지운 `qg_answered.py` · `--answered` 를 말하지 않으며, 9.2.0 절이 결정 번호를 적는다 | 첫째 | 없음 — 받아들임(README 의 `qg_answered.py` 부재는 `plugins/spec-distill/tests/test_stage_words.sh` 가 지킨다 · `--answered` 의 README 부재는 지키는 곳이 없다 — K24) |
| D13 | 4 | `test_handover_repairs.sh` · 종료 2 목록의 번들 머리말 쪽(:150) | `build_brief_bundle.py` 머리말이 절 구조 사유를 댄다 | 첫째 | 없음 — 받아들임(결과물 리뷰 skill 쪽 두 단언은 같은 파일에 남는다) |
| D14 | 7 | `test_blind_spot_prober_frontmatter.sh` · 금지 도구 일곱 루프(:29–34) | tools 에 쓰기 · 실행 · 위임 도구가 없다 | 둘째 | 같은 파일의 `tools:` 줄 등호 단언 · `plugins/quality-gates/tests/test_agent_frontmatter_keys.sh`(L2 · L3) |
| D15 | 7 | `test_coverage_mapper_frontmatter.sh` · 금지 도구 · MCP · 웹 도구 유지(:31–45) | tools 에 쓰기 · 위임 · MCP grant 가 없고 웹 도구 둘이 있다 | 둘째 | 같은 파일의 `tools:` 줄 등호 단언 · `plugins/quality-gates/tests/test_agent_frontmatter_keys.sh`(L2 · L3) |
| D16 | 8 | `test_brief_codex_axes.sh` · codex 게이트 마커 · 러너 호출(:72–78) | reviewing-brief SKILL 의 codex 게이트가 엔진 러너를 대고 배포 경로로 부른다 | 둘째 | `plugins/spec-distill/tests/test_brief_review_meta.sh` C4(사실) · `plugins/spec-distill/tests/test_reviewing_brief_skill.sh` 7(배선) |
| D17 | 6 | `test_end_gates.sh` · F4 AC3 공통 지시 네 문장(:75) | brief 지시 파일의 `## 공통 지시` 절이 네 문장을 싣는다 | 둘째 | `plugins/spec-distill/tests/test_review_handoff_order.sh`(F4 AC3 등호) |
| D18 | 9 | `test_reviewing_spec_design_only.sh` · (2a) 모드 슬롯(:36–39) | spec-review SKILL 에 `$mode` · `mode: (design\|spec)` 이 없다 | 둘째 | `plugins/spec-distill/tests/test_review_hook_removed.py` `TestReviewingSpecContract.test_old_input_contract_absent` |
| D19 | 9 | `test_reviewing_spec_state_keying.sh` · S1 · S2 · S2a2 · S3 · S5 | 입력 절이 STATE_DIR 을 문서마다 도출하고 CODEX_YAML 이 그 안이며 `$STATE` 가 없다 | 둘째 | `plugins/spec-distill/tests/test_reviewing_spec_residue.sh`(P 칸) · `plugins/spec-distill/tests/test_review_hook_removed.py`(`$STATE` 부재) · 같은 파일 S1b · S2a3 · S4 |
| D20 | 9 | `test_seed_input_provenance.sh` · 분류기 실행 세 단언(:42–52) | classify 가 사용자 원문 · 저자 문장을 가르고 audit 이 없으면 그렇다고 낸다 | 둘째 | `plugins/spec-distill/tests/test_seed_provenance.sh`(classify 절) |
| D21 | 9 | `test_workspace_invariance.sh` · 상태 루트 아래 추적 파일(:338–350) | 추적 파일이면 ensure · claim 이 rc 3 · 지휘 폴더를 만들지 않음 · 풀면 rc 0 | 둘째 | `plugins/spec-distill/tests/test_state_root.sh`(tracked_stops · conductor_claim_stops) |
| D22 | 10 | `test_handoff_context_section_required.sh`(파일) · `test_handoff_context_empty_subsections.sh` · `test_handoff_conversation_reference.sh` 의 프로필 실재 · 추출 · 층 2 등재 · 층 2 본문 발화 조건 | 프로필이 있고 `handoff_incomplete` 가 층 2 에 실려 Handoff Context 부재를 발화 조건으로 댄다 | 둘째 | `plugins/spec-distill/tests/test_handoff_design_mode.sh` |
| D23 | 11 | `test_hooks.sh`(파일) · hooks.json SessionStart · session-anchor · hooks/ · GC 기동 · `_yaml_scalar`(:18–35 · :37–41) | 설치되는 훅이 없고 hook_common 에 GC 기동이 없으며 `_yaml_scalar` 는 남는다 | 둘째 | `plugins/spec-distill/tests/test_brief_review_meta.sh` T18 · `plugins/spec-distill/tests/test_review_hook_removed.py`(TestHooksJson · TestResidue) · `plugins/spec-distill/tests/test_yaml_scalar_single_definition.py` |
| D24 | 12 | `test_kill_switches_v060.sh`(파일) · case 1–4 | 통째 끄기 · 옛 토큰 셋이 원장 정리를 막지 못한다 | 둘째 | `plugins/spec-distill/tests/test_ledger_sweep.py` `SafetyTest.test_retired_switches_do_not_spare` |
| D25 | 13 | `test_pm_interview_entry.sh` · AC1 · AC2(name · cost_class) · AC31 옛 skill 폴더 · seed 템플릿 next_phase(:48–53) | context-build 가 진입 skill 이고 이름 · cost_class 가 맞으며 옛 이름이 남지 않는다 | 둘째 | `shared/tests/test_invocation_surface.sh`(축 A · B · I) · `shared/tests/test_skill_cost_class_place.sh` |
| D26 | 13 | `test_pm_interview_entry.sh` · AC31 README 완전명 · CHANGELOG major Removed 행(:54–70) | README 가 새 완전명을 보이고 CHANGELOG 가 옛 → 새 이름 행을 싣는다 | 첫째 | 없음 — 받아들임 |
| D27 | 4 | `test_roadmap_migrate.py` · `LiveRoadmap.test_no_quote_lost_since_before_migration` · `test_each_history_entry_keeps_its_original_quotes_in_order` | 한 번 끝난 로드맵 옮기기가 옛 인용을 잃지 않았다(고치지 않는 기록에 대어 봄) | 첫째 | 없음 — 받아들임 |

---

### Task 1: 관문 · main 합침 · 줄 번호 다시 맞추기

**Model:** Opus(합침 충돌 풀이).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md`(충돌만)

- [ ] **Step 1: 관문이 HEAD 에 있는지 적는다(K22)** — `git fetch -q origin`. 머지 커밋 셋 `580c1a1d3`(#363 · PR 4a) · `d7fa66eb1`(#360) · `36bd24946`(#357)과 `e53821088`(#362 · PR 5b)에 대해 `git merge-base --is-ancestor <커밋> HEAD` → 모두 0. 결과를 `$W/gates.md` 에 적는다(멈추는 갈래 없음 — 넷 다 main 에 머지됐다).
- [ ] **Step 2: main 이 더 움직였는지 본다** — `git merge-base --is-ancestor origin/main HEAD` 가 0 이면 Step 3 을 건너뛴다(이 브랜치는 `be9627dbe` 에서 main `580c1a1d` 를 합쳤다). 0 이 아니면 `git diff --name-only 580c1a1d3 origin/main` 을 `$W/gates.md` 에 적고 Step 3 으로 간다 — 그 목록에 파일 표의 파일이 있으면 Step 5 에서 그 파일의 줄을 다시 연다.
- [ ] **Step 3: (main 이 움직였을 때만) 합친다** — `git merge --no-edit origin/main`. 설계문서 충돌은 `merge-order-notes.md` 의 풀이로 푼다 — 미룸 표는 모든 행을 한 표에(먼저 머지된 쪽 행이 위 · 표 안 빈 줄 없음) · `## 판정` 은 하나(그 아래 `###` 은 머지된 차례) · `## 구현 대조 — ` 는 계획마다 한 절 · 지휘 기록은 날짜 차례이고 4b-1 승인 줄은 main 줄 하나에 이 브랜치가 합친 글을 둔다(K20). 확인: `grep -c '^## 판정$'` = 1 · `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 구현 대조 — '` 가 `git show origin/main:<설계문서>` 의 같은 수와 같다 · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 가 없다. `docs/removed-tests.md` 는 이 브랜치에 줄이 없어 충돌이 없어야 한다. 다른 파일 충돌이 나면 고치기 전에 보고한다.
- [ ] **Step 4: 받는 곳이 이 PR 인 미룸 행을 적는다** — 합친 설계문서 `## 미룸` 에서 `PR 4b` 가 든 행과 `conductor_mail._check_about` 이 든 행을 `$W/deferred-pr4b1.md` 에 옮긴다. 기대: 둘 — 「PR 5b · `plugins/spec-distill/tests/test_readme_sync.sh:17` 「qg 락과 같은 관용구로」 … 없음 — E4 PR 4b-1 이 판 하한 문단 … 함께 사라진다」 행(:285 · K2)과 「E4 PR 2 보안 변이에서 가르지 못한 원래 있던 빈틈 둘 — M3 shape … · M7 shape …」 행(:282 · K23). 「spec-distill 주석 둘」 행은 없다(#362 가 닫음). 다른 행은 손대지 않는다.
- [ ] **Step 5: 표의 자리를 다시 연다(AC6)** — 표 1–24 + B+1 + R2–R6 이 드는 줄(지울 줄 · 남길 보안 범위 · #337 표 밖 줄 · 받는 쪽 끼울 자리)을 HEAD 에서 열어 `$W/anchors.tsv`(행 · 표의 번호 · 이 계획의 번호 · 지금 번호 · 같은 글인가)에 적는다. 이 계획의 번호는 `be9627dbe` 에서 맞췄다 — 표 번호에서 옮겨 간 자리: `test_brief_review_meta.sh`(#362 · 냉독 지움 — −1 · −2) · `test_readme_sync.sh`(#362 — :15 아래 −1) · `test_end_gates.sh`(main — :43 아래 +1, B-S 루프 −2 · −3) · `test_check_verbatim_coverage.sh`(4a — +10) · `test_conductor_state_branch_docs.py`(#360) · `test_qg_review_readable.sh`(#357). 나머지 파일은 표의 번호 그대로다. Step 3 을 돌았으면 바뀐 파일만 다시 맞춘다. 글이 달라진 자리가 있으면 그 행을 고치기 전에 BLOCKED 로 올린다.
- [ ] **Step 6: 합침 확인** — `git diff origin/main -- docs/superpowers/specs/2026-11-26-test-prune-design.md` 가 한 줄 바꿈뿐이다 — main 의 「표 승인 · 2026-11-29 · PR 4b-1 판정 표」 줄에 행 수 · 표 경로 · 담당자 · E5 갈림 · removed-tests 글을 더한 꼴(K20). 그 밖의 줄이 다르면 고치기 전에 보고한다.

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기는 계획이 정한 꼴대로 쓴다).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `B0` — 이 과제 시작 HEAD(`$W/B0`).
  - `$W/targets.txt` — 시간 재는 목록(레포 상대 경로 한 줄씩): 파일 표의 테스트 전부(지울 다섯 포함 · 과제 14 · 15 의 파일 포함). `$W/receivers.txt` — 위 「받는 쪽 · 읽는 락」 목록.
  - `$W/time.sh <목록> <결과 tsv>` — PR 4a 계획 과제 2 의 `time.sh` 와 같은 꼴(`.py` 는 `python3 -m unittest -q <경로>` · 칸: 파일 · real 초 · rc · 시작 부하 · 끝 부하). 4a 구현 폴더에 남아 있으면 복사하고, 없으면 그 Interfaces 대로 쓴다.
  - `$W/before/<파일 이름>.labels` — 셸은 `^  [✓✗] ` 줄 전부와 `Total` 줄, python 은 `-v` 의 `^test_\S+ \(.*\) \.\.\. ` 줄.
  - `$W/mut.py <spec.json>` — PR 4a 계획 과제 2 의 `mut.py` 와 같은 꼴(spec: `{"commit", "name", "edits": [{"file", "old", "new", "nth"}], "cmd"}` · `git archive` 사본 · 자리 0개나 `nth` 없는 여럿이면 rc 2 · `.out` · `.fails`(셸 `^  ✗ ` · unittest `^(FAIL|ERROR): `) · `.rc`). `cmd` 는 인자 목록이고, 여러 테스트를 이어 돌릴 때는 `["bash", "-c", "<명령>; <명령>"]` 으로 준다.

- [ ] **Step 1: 기준값** — `git rev-parse HEAD > $W/B0`. `targets.txt` 의 파일을 하나씩 돌려 `before/<이름>.labels` 를 만든다. `receivers.txt` 도 하나씩 돌려 rc 와 `Total` 을 `$W/receivers-before.tsv` 에 적는다. 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다).
- [ ] **Step 2: 계측기 확인** — `mut.py` 를 `test_blind_spot_prober_frontmatter.sh` 하나로 시험한다. (가) edits 없이 → rc 0 · `.fails` 빈 파일. (나) `plugins/spec-distill/agents/blind-spot-prober.md` 의 `tools: Read, Grep, Glob, WebSearch, WebFetch` 를 `tools: Read, Grep, Glob, WebSearch, WebFetch, Bash` 로 → `.fails` 에 tools 줄 단언과 「tools: 에 Bash 가 있다」 둘. (다) 없는 글자 → rc 2. 셋 가운데 하나라도 다르면 계측기를 고친다.
- [ ] **Step 3: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`. rc 가 0 이 아닌 줄은 보고에 적는다.

### Task 3: 4b-1 — `test_brief_review_meta.sh` 판 하한 · 옛 설계문서 · README 핀

**Model:** Sonnet 허락(단순 지움 — K1 의 범위는 계획이 정했다).

**Files:** Modify `plugins/spec-distill/tests/test_brief_review_meta.sh` · `docs/removed-tests.md`(D1 · D2 · D3)

- [ ] **Step 1: 지운다** — (가) :18–37(T15 판 하한 머리 주석 · 단언 · CHANGELOG [0.24.0] · 옛 판 셋 루프와 그 주석 — :23 「test_readme_sync.sh와 같은 관용구로」 가 함께 사라진다, K2) (나) :38–48 의 `PRIN` · `RM_SCAN` 추출과 컴포넌트 이름 루프 가운데 루프(:43–48 — 그 주석 포함)와 `RM_SCAN`(:39–42 — 그 주석 포함). `PRIN`(:38)은 :50 이 쓰므로 남긴다 (다) :52–81(C4 흐름 그림 — `FLOW` · `DIAGRAM` · `minlines_ok` · 순서 · 고아 번호) (라) :110–174(T29 · C5 · T31 — 설계문서 §6.3 · §5.5 핀과 `check_verbatim_coverage.py` 실재). 남긴다: :49 `KS` · :50 Law 2 · :82–103 · :105–108(T18) · :175–177(구현이 NFC 를 쓴다 — 머리 주석은 「구현 쪽 정규화」 한 줄로) · :179–208(E10). (표 :27 · :28–38 · :111–176 · :46–51 · :58–82 가 이 자리다.)
- [ ] **Step 2: 딸린 변수를 지운다** — `PJ` · `CL` · `SPEC` 정의 줄(:9 · :10 · :13)을 지운다. `grep -nE '\$(PJ|CL|SPEC|FLOW|DIAGRAM|RM_SCAN)\b'` → 0건. `RM` · `KS` · `PRIN` · `SD` · `HOOKS` 는 남는다. 머리말 :2–3 을 남는 것(Law 2 항목 · 끄기 스위치 서술 · 훅 무증가 · 정규화 구현 · 이빨 없는 체크)에 맞춘다(K11).
- [ ] **Step 3: 돈다** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_brief_review_meta.sh` 실패 0. `before` 라벨과 견주어 빠진 것이 (가)–(라) 의 라벨뿐이고 「C4(사실)」 두 줄 · T18 · Law 2 · 「C4: codex kill switch」 두 줄이 그대로다(Global Constraints — 4b-14 가 기댄다).
- [ ] **Step 4: 기록** — D1 · D2 · D3 세 줄을 `docs/removed-tests.md` `## 항목` 끝에 더한다(`PR #<번호>` 는 그대로).
- [ ] **Step 5: 커밋** — `test(spec-distill): brief_review_meta 가 판 하한 · 옛 설계문서 · README 글자를 물지 않는다` (경로 둘).

### Task 4: 사람 글 · 고치지 않는 기록을 무는 단언 지움 — 4b-2 · 3 · 6 · 9 · 11 · B+1

**Model:** Sonnet 허락(단순 지움). 파일마다 커밋 하나.

**Files:** Modify `test_check_verbatim_coverage.sh` · `test_compression_adopters.sh` · `test_entry_guidance.sh` · `test_parallel_recommend_docs.sh` · `test_handover_repairs.sh` · `test_roadmap_migrate.py` · `docs/removed-tests.md`(D4 · D5 · D8 · D11 · D13 · D27)

- [ ] **Step 1: 4b-2** — `test_check_verbatim_coverage.sh` 의 README · CHANGELOG 단언(:803–810 · 표 :793–800 — `README_SD` · `CL_SD` 와 세 단언)을 지운다. :781 주석(「# 문장 단언 — RB rc 표 · 펜스 · finishing · README」)의 「· README」 를 뺀다. :781–802 는 그대로다. 돈다(실패 0 · 빠진 라벨 셋). D4 · 커밋 `test(spec-distill): check_verbatim_coverage 가 README · CHANGELOG 문장을 물지 않는다`.
- [ ] **Step 2: 4b-3** — `test_compression_adopters.sh` :118–128(불변량 · 확산-후-압축 두 단언과 그 주석)을 지운다. 루프의 「표면 파일 0건」 단언(:110–117)은 남긴다. 하한 2(:87–93) · 정본 제외(:101–105) · `# guards:` :2 · `--emit-scanned` 는 그대로다. 머리말 :4 첫 문장을 「채택자 대칭 — 정본을 채택한 skill 이 둘 이상이고 정본은 코퍼스에 없다」 꼴로 고친다(K11). 돈다 · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 실패 0. D5 · 커밋.
- [ ] **Step 3: 4b-6** — `test_entry_guidance.sh` 에서 `RMAP=` (:11), 루프 머리 `for f in "$TPL" "$RMAP"` → `for f in "$TPL"`, :31–43(K4 — `TPL_LINE` · `RM_LINE` · `RM_REL` · `TOK` · 양성 대조 · 은퇴 구절 짝 둘 · 비교)을 지운다. 루프 몸(:23–29)은 그대로다. `grep -nE 'RMAP|RM_LINE|TPL_LINE|RM_REL|RETIRED_'` → 0건. 돈다(빠진 라벨 = 루프의 RMAP 쪽 여섯 + :35 · :39 · :40 · :43). D8 · 커밋.
- [ ] **Step 4: 4b-9** — `test_parallel_recommend_docs.sh` 의 :131–133 · :135–152(`PJ` · `RM` · `CL` · `CP` · `PJV` · 판 · CHANGELOG 8.11.0 · `RMT` · README), :158(control_plane docstring), :175–188(최종 리뷰 수정 3 · B5 — `CLSEC` 단언 · `SPEC` 셋)을 지운다. `ON=`(:134)과 온톨로지 :153–157 · 프로필 :159–163 · :165–173 은 남긴다. :130 주석을 「온톨로지 · 프로필 description · SKILL intents」 로 고친다. `grep -nE '\$(PJ|PJV|RM|RMT|CL|CLSEC|CP|SPEC)\b'` → 0건. 돈다. D11 · 커밋.
- [ ] **Step 5: 4b-11** — `test_handover_repairs.sh` :150(번들 머리말 단언)을 지운다. `BB=`(:70)가 다른 곳에서 쓰이지 않으면 지운다(`grep -n '\$BB\b'`). `# guards:` · `FILES` 의 `build_brief_bundle.py` 는 그대로 둔다 — 이 파일의 다른 절(머리말 :4 「종료 2 목록」 · `six_cells`)이 그 파일을 쓰는지 `grep -n build_brief_bundle` 로 보고, 쓰지 않으면 그 사실만 보고에 적는다(선언은 표 밖이라 고치지 않는다). 돈다. D13 · 커밋.
- [ ] **Step 6: B+1** — `test_roadmap_migrate.py` `LiveRoadmap` 의 `test_no_quote_lost_since_before_migration` · `test_each_history_entry_keeps_its_original_quotes_in_order`(:167–187)를 지운다. 클래스 독스트링을 「이 로드맵은 옮겨졌다 — 사용자 말 칸과 옛 줄 · 새 항목의 짝이 맞다」 꼴로 남는 케이스에 맞춘다. `_entries` · `test_user_words_column_holds_only_quotes_or_none` 과 그 뒤 케이스는 그대로다. `python3 -m unittest -v plugins/spec-distill/tests/test_roadmap_migrate.py` OK · 케이스 id = `before` − 둘. D27 · 커밋.

### Task 5: 4b-7 · 4b-8 — `test_readme_sync.sh`

**Model:** Sonnet 허락(단순 지움 — K10 의 남는 꼴은 계획이 정했다).

**Files:** Modify `plugins/spec-distill/tests/test_readme_sync.sh` · `docs/removed-tests.md`(D9 · D10)

- [ ] **Step 1: 4b-7** — :40–59(표 :41–60 — 판 하한 · CHANGELOG [0.23.0] · [0.24.0] · XX · [0.20.0] · [0.22.0] · [0.25.0])을 지운다. `PLUGIN_JSON` · `CHANGELOG` 정의(:35 · :36)를 지운다.
- [ ] **Step 2: 4b-8** — :61 루프의 낱말을 `DEVBREW_SPEC_DISTILL_DISABLE_WEB` · `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` 둘로 줄인다(라벨 꼴 그대로). :66–75 는 `pi_block` 추출을 남기고 `[[ -n "$pi_block" ]] && ok "Principles Instantiated 절을 읽었다" || no "Principles Instantiated 절이 없다 — 아래 brief 자리 짝이 공허하다"` 한 단언으로 바꾼다(K10). :77–83(서두 2파일 쌍)을 지운다. :239–245(R10 멈춤 불릿 — 주석 둘 · `stop_row` 와 단언 넷)을 지운다. :246 `rm -f "$LIVE_TMP"` 는 남긴다(표의 「:241–247」 끝 줄은 임시 파일 정리라 단언이 아니다). P18 · live (1)(2)(3) · brief 자리 짝(:235–238)은 그대로다.
- [ ] **Step 3: 머리말** — :1–30 을 남는 것(끄기 변수 공시 이름 둘 · Principles 절 실재 · 죽은 술어 부재와 양의 짝 · 파일 실재 · AP9 목록)을 대는 몇 줄로 다시 쓴다. :9–18 의 판 하한 설명(:17 「qg 락과 같은 관용구로」 포함 — K2 · 설계문서 미룸 :285 행)과 라벨 위생 이력은 지운다(K11). 뒤 `grep -nF 'qg 락과 같은 관용구로' plugins/spec-distill/tests/test_readme_sync.sh` → 0건.
- [ ] **Step 4: 돈다** — `bash -n` · 실행 실패 0. `before` 와 견주어 빠진 것이 Step 1 · 2 의 라벨이고 더한 것이 「Principles Instantiated 절을 읽었다」 하나다. `grep -nE '\$(PLUGIN_JSON|CHANGELOG|stop_row)\b'` → 0건.
- [ ] **Step 5: 기록 · 커밋** — D9 · D10. `test(spec-distill): readme_sync 가 판 하한 · 옛 판 절 · README 문장을 물지 않는다`.

### Task 6: 4b-5 · 4b-15 · R6 — `test_end_gates.sh`

**Model:** Opus(두 파일의 같은 글자 · `# guards:` · #337 표 밖 줄).

**Files:** Modify `plugins/spec-distill/tests/test_end_gates.sh` · `docs/removed-tests.md`(D7 · D17). `test_review_handoff_order.sh` 는 돌리기만 한다(K5 — :84 · :88 이 남아 그 파일 :80 주석의 「같은 글자(test_end_gates.sh)」 가 그대로 참이다)

- [ ] **Step 1: 4b-5** — :257–265(표 :259–267 — 주석 · CHANGELOG · README 단언 · `CL` · `RD`)을 지운다. :2 `# guards:` 와 `--emit-scanned`(:23–24)에서 `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md` 를 함께 뺀다.
- [ ] **Step 2: 4b-15 의 상대가 지키는지 먼저 본다** — `bash plugins/spec-distill/tests/test_review_handoff_order.sh` 에서 「F4 AC2: brainstorming 지시 절이 옛 줄의 지시 문장을 순서대로 모두 싣는다」 · 「F4 AC3: 공통 지시 절이 네 문장을 싣는다」 가 ✓ 이고, 그 기대 문장(`want_cm` 4줄)에 end_gates :71–74 루프의 네 조각이 글자로 들어 있음을 `grep -F` 로 본다. 하나라도 없으면 멈추고 보고한다.
- [ ] **Step 3: 4b-15 · K3** — :75(표 :74 — 루프 안 `assert_contains "$CMS" …` 한 줄)만 지운다. **:84 · :88(표 :83 · :87)은 남긴다(K5 — 사용자 답).** 딸린 줄: :69 에서 `CMS=` 추출을 빼고 `BSS=` 는 남기며, :70 양성 대조는 `[ -n "$BSS" ]` 하나로 줄인다(라벨은 「F4(양성 대조): 지시 파일의 brainstorming 지시 절을 떴다」 · 실패 글은 「지시 파일의 brainstorming 지시 절 부재 — 원칙 문장 · 묻는 구절 단언이 공허하다」). `BHF` · `bhsec` 는 `BSS` 가 쓰므로 남는다. 루프(:71–77)는 :76 의 부재 단언 하나만 남는다. :66 주석을 「공통 지시 네 문장은 지시 파일의 `## 공통 지시` 절에 산다 — 그 절이 네 문장을 싣는지는 `test_review_handoff_order.sh` F4 AC3 가 등호로 본다(아래 부재 단언의 짝)」 꼴로 고친다. :86 주석(표 :85)은 :88 이 남아 그대로 참이라 고치지 않는다(R6 의 몫은 :66 주석 하나가 된다). `SHARED` · `USED` 정의와 :83 · :84 · :85 · :87–90 은 그대로다. `grep -n '\$CMS\b'` → 0건.
- [ ] **Step 4: 남는 부재 단언의 짝(Review Focus 2)** — :85 `assert_not_contains "$BL" "$SHARED"` 의 짝은 :83 · :84, :89 의 짝은 :88 · :90 이다(같은 리터럴 · 같은 파일 — :84 · :88 이 남아 그대로다). :76 의 짝은 :75 를 지우면 같은 파일 안에서 사라진다 — :84 · :88 은 다른 문장(`SHARED` · `USED`)이라 :76 의 네 조각을 짝짓지 않는다. 그 짝은 `test_review_handoff_order.sh` 의 `want_cm` 등호(F4 AC3)이고, 같은 부재 확인을 그 파일 「F4 AC3: 공통 지시 문장 k 이 문단에 글자로 없다」 루프가 짝과 함께 한다. 이 셋을 구현 보고에 한 줄씩 적는다.
- [ ] **Step 5: 돈다 · #337 줄** — `test_end_gates.sh` · `test_review_handoff_order.sh` · `test_conductor_dispatch_reference.sh` · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 실패 0. `before` 와 견주어 end_gates 에서 빠진 것이 Step 1 의 라벨과 :75 의 네 번뿐이고, :70 라벨 하나가 바뀌었다. `git show B0:plugins/spec-distill/tests/test_end_gates.sh` 와 지금 파일에서 「줄만 지우고 audit 을 그대로 두면」 · 「줄 하나만 지우면 남은 줄 때문에」 가 든 줄과 `BS_NOFENCE=` 줄 · 그 뒤 두 단언 줄을 글자로 뽑아 `cmp` 한다 — 같다.
- [ ] **Step 6: 기록 · 커밋** — D7 · D17. `test(spec-distill): end_gates 가 사람 글과 공통 지시 네 문장을 물지 않는다 — 공통 지시는 review_handoff_order 가 등호로 본다`.

### Task 7: 4b-12 · 4b-13 — agent 도구 표면 루프 덜기(보안)

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh:29-34` · `plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh:31-45` · `docs/removed-tests.md`(D14 · D15)

- [ ] **Step 1: 지운다** — blind-spot :29–34(주석 · 금지 도구 루프) · coverage-mapper :31–45(금지 도구 루프 · MCP · 웹 도구 유지 루프와 그 주석). 정확한 `tools:` 줄 단언(blind :21–24 · coverage :23–25) · denylist 부재 · model 줄 · 출력 키 · 상한 문구 부재는 그대로다. 돈다(빠진 라벨 = blind 7 · coverage 7 + MCP 1 + 웹 2). D14 · D15 를 `docs/removed-tests.md` 에 더한다. 커밋 `test(spec-distill): agent 도구 표면 두 락이 tools 줄 등호와 공용 락에 맡긴다`(경로 셋)를 `B7` 로.
- [ ] **Step 2: 변이 넷 × agent 둘(AC7 · 계획이 정한 변이)** — 옛(`B7^`) · 새(`B7`) 사본에 건다. 명령: `["bash", "-c", "bash plugins/spec-distill/tests/test_<blind_spot_prober|coverage_mapper>_frontmatter.sh; bash plugins/quality-gates/tests/test_agent_frontmatter_keys.sh \"$PWD\""]`(공용 락은 사본 뿌리를 받는다).
  - 삭제: `tools: Read, Grep, Glob, WebSearch, WebFetch\n` 줄을 지움 → 등호 ✗ · L2 FAIL.
  - 추가: 같은 줄 끝에 `, Bash`(coverage-mapper 는 `, mcp__github` 로 하나 더) → 등호 ✗ · L3 FAIL.
  - 반전: `tools: Read, Grep, Glob, WebSearch, WebFetch` → `disallowedTools: Write, Edit`(allowlist 를 denylist 로) → 등호 ✗ · denylist 단언 ✗ · L2 FAIL.
  - 형태: 같은 줄을 `tools:\n  - Read\n  - Grep\n  - Glob\n  - WebSearch\n  - WebFetch\n  - Write`(블록 목록) → 등호 ✗ · L2 FAIL — 옛 루프 `^tools:.*Write` 는 이 꼴을 못 잡는다는 것을 옛 사본의 루프 라벨로 함께 적는다.
  - coverage-mapper 하나 더 — 웹 도구 빠짐: `, WebSearch, WebFetch` → 빈 글 → 새 쪽 등호 ✗.
  기대: 변이마다 옛 ✗ · 새 ✗ 하나 이상(새 쪽에서 잡는 단언 이름을 적는다), 변이 없는 두 사본 실패 0(양성 대조). 결과를 `$W/mut-7.md` 에.
- [ ] **Step 3: 읽는 락** — `bash plugins/quality-gates/tests/test_agent_model_mutation.sh` 실패 0(model 줄을 겨눈다).

### Task 8: 4b-14 — `test_brief_codex_axes.sh` 마커 · 러너 호출

**Model:** Opus(짝 관계 — Global Constraints 의 4b-14 조건).

**Files:** Modify `plugins/spec-distill/tests/test_brief_codex_axes.sh:72-78` · `docs/removed-tests.md`(D16)

- [ ] **Step 1: 상대가 지금 지키는지** — `test_brief_review_meta.sh` 의 「C4(사실): reviewing-brief …」 가 ✓ 이고 `test_reviewing_brief_skill.sh` 의 「배선: codex 는 엔진의 단일 러너로 간다 (실행 라인)」 이 ✓ 인지 본다.
- [ ] **Step 2: 지운다** — `if [ -f "$SKILL" ]` 블록 안의 마커 단언 · 러너 호출 단언(:73–78)을 지운다. 처분 앵커 단언(:79–81) · 블록 머리 · `else` 는 그대로다. 링크 양성 짝 :58–69 와 부재 락 :41–56 은 그대로다(Review Focus 2). 머리말 :8–11 의 「skill 의 배선(codex 게이트 마커 · 러너 호출 · 처분 앵커)」 을 「skill 의 처분 앵커(마커 · 러너 호출은 `test_brief_review_meta.sh` C4(사실) · `test_reviewing_brief_skill.sh` 가 본다)」 로 고친다. 돈다. D16 을 더하고 커밋(경로 둘)을 `B8` 로.
- [ ] **Step 3: 옮긴 뒤에도 잡는다(K17)** — 옛(`B8^`) · 새(`B8`) 사본에서 `plugins/spec-distill/skills/reviewing-brief/SKILL.md` 의 `codex-gate:begin runner=run_docreview_codex_reviewer.sh` 를 `codex-gate:begin runner=run_other.sh` 로 바꾸고, 명령 `bash plugins/spec-distill/tests/test_brief_codex_axes.sh; bash plugins/spec-distill/tests/test_brief_review_meta.sh` 를 돈다. 기대: 옛은 brief_codex_axes 의 마커 단언 ✗, 새는 brief_review_meta 「C4(사실): reviewing-brief」 ✗. 결과를 `$W/mut-8.md` 에.

### Task 9: 4b-16 · 17 · 18 · 19 — 겹친 단언 덜기 넷

**Model:** Opus(4b-19 는 경계 변이).

**Files:** Modify `test_reviewing_spec_design_only.sh:36-39` · `test_reviewing_spec_state_keying.sh` · `test_seed_input_provenance.sh` · `test_workspace_invariance.sh:338-350` · `docs/removed-tests.md`(D18 · D19 · D20 · D21). 파일마다 커밋 하나.

- [ ] **Step 1: 4b-16** — design_only (2a) :36–39 를 지운다. 돈다. 옮긴 뒤 한 번(K17 — 덧붙이기는 `cmd` 앞의 `printf '%s\n' '<줄>' >> plugins/spec-distill/skills/spec-review/SKILL.md;` 로 한다. 이 과제의 덧붙이기 변이는 모두 이 꼴): 옛 · 새 사본의 spec-review SKILL 끝에 `$mode` 한 줄을 더하고 `bash …/test_reviewing_spec_design_only.sh; python3 -m unittest -v plugins/spec-distill/tests/test_review_hook_removed.py -k test_old_input_contract_absent` → 옛 (2a) ✗ · 새 그 케이스 FAIL. D18 · 커밋.
- [ ] **Step 2: 4b-17** — state_keying 의 S1(:32–34) · S2(:38–44) · S2a2(:46–54) · S3(:73–83) · S5(:90–95)를 지운다. W · S1b · S2a3 · S4 는 그대로다. 머리말 :4–12 의 「재는 것」 을 남는 넷(입력 창 · state-root-for · 모든 `STATE_DIR=` 대입의 같은 도출 · `--state-dir`)과 「문서별 자리 · CODEX_YAML · `$STATE` 부재는 `test_reviewing_spec_residue.sh` P 칸과 `test_review_hook_removed.py` 가 잰다」 로 고친다. S2a3 주석의 「S2a2 의 짝」 을 「`## 입력` 줄 존재는 S1b 와 residue P 칸이 본다」 꼴로. 상대 확인: `test_reviewing_spec_residue.sh` 에 P1 · P2 · P5 라벨이 있고 ✓ 다. 옮긴 뒤 한 번(K17): 옛 · 새 사본의 spec-review SKILL 끝에 `cat "$STATE"` 한 줄 → 옛 S5 ✗ · 새 `test_review_hook_removed.py -k test_old_input_contract_absent` FAIL. D19 · 커밋.
- [ ] **Step 3: 4b-18** — seed_input_provenance 의 실행 블록 :42–52(주석 · `T` · trap · 픽스처 · `pv` · 세 단언)를 지운다. K12: `P=` 줄 · `# guards:` 와 `--emit-scanned` 의 `seed_provenance.py` 를 뺀다. 머리말 :7(「끝에 … 분류기를 돌려」)을 「분류기 실행은 `test_seed_provenance.sh` 가 잰다」 로(K11). 돈다 · `test_guards_coverage_bidirectional.sh` 실패 0. 옮긴 뒤 한 번(K17): 옛 · 새 사본에서 `plugins/spec-distill/scripts/seed_provenance.py` 의 `r = ("user", False, "verbatim")` → `r = ("author", False, "verbatim")` · 명령 `bash …/test_seed_input_provenance.sh; bash …/test_seed_provenance.sh` → 옛 「§10-4: 확인 표시 없는 사용자 원문」 ✗ · 새 「사용자 원문 그대로 → 사용자 출처」 ✗. D20 · 커밋.
- [ ] **Step 4: 4b-19 지운다** — workspace_invariance :338–350(「상태 루트 아래 추적 파일」 절 — `trk` 픽스처 포함)을 지운다. 다른 절이 `KW` · `trk` 를 쓰지 않는지 grep. 돈다. D21 을 더하고 커밋(경로 둘)을 `B9d` 로.
- [ ] **Step 5: 4b-19 경계 변이(AC7 · 계획이 정한 변이)** — 옛(`B9d^`) · 새(`B9d`) 사본에서 `plugins/spec-distill/scripts/state_path.py` 의 `    if listed.stdout.strip():` → `    if False:`. 명령 `bash plugins/spec-distill/tests/test_workspace_invariance.sh; bash plugins/spec-distill/tests/test_state_root.sh`. 기대: 옛 「추적 파일: state-root --ensure rc 3」 ✗, 새 test_state_root 「tracked_stops: 상태 루트 아래 추적 파일 → rc 3」 ✗ 와 「conductor_claim_stops: 추적 파일 레포에서 표지 잡기가 rc 3」 ✗. 변이 없는 두 사본 실패 0. 결과를 `$W/mut-9.md` 에.

### Task 10: 4b-20 · R2 — handoff 셋을 `test_handoff_design_mode.sh` 로(보안)

**Model:** Opus.

**Files:**
- Modify `plugins/spec-distill/tests/test_handoff_design_mode.sh`(:42 루프 뒤 · :44 앞에 셋)
- Delete `test_handoff_context_empty_subsections.sh` · `test_handoff_context_section_required.sh` · `test_handoff_conversation_reference.sh`
- `docs/removed-tests.md`(D22)

**Interfaces:**
- Produces(이 파일 안 · K9 · 계획이 쓴 테스트 코드): `LAYER1` 추출(`sed -n 's/^[[:space:]]*layer1:[[:space:]]*//p' | head -1`) · `DEFER` 추출(`defer_target:` 값) · `BODY2`(`## 층 2` 창) · `RUBRIC`(창 안 `handoff_incomplete` 첫 줄). 단언 넷:
  - `AC3(받음): defer_target 이 'Deferred to plan' 을 이름으로 가리킨다` — `DEFER` 가 비면 ✗, `Deferred to plan` 이 없으면 ✗.
  - `AC2(받음): handoff_incomplete 는 layer1 에 없다` — `LAYER1` 이 비면 ✗(추출 실패), 들어 있으면 ✗.
  - `AC3(받음): 층 2 창과 handoff_incomplete rubric 줄을 읽었다` — 창이나 줄이 비면 ✗.
  - `AC3 · AC4(받음): rubric 이 Handoff Context 부재와 /compact 뒤 암묵 컨텍스트를 발화 조건으로 댄다` — `RUBRIC` 에 `Handoff Context` · `/compact` · `암묵 컨텍스트|implicit context`(grep -E) 셋이 모두 있어야 ✓.

- [ ] **Step 1: 받는 쪽에 더한다** — 위 넷을 넣는다. :38–66 의 기존 단언은 바꾸지 않는다(넷째 줄 금지 범위).
- [ ] **Step 2: 녹색 · 커밋 · 실패를 본다** — 이 과제 시작 커밋을 `B10a` 로 적는다. Step 1 뒤 작업 트리에서 돌려 실패 0 · 라벨은 `before` + 넷. 커밋 `test(spec-distill): handoff_design_mode 가 handoff 세 락의 남는 확인을 받는다` 를 `B10b` 로. `mut.py` 로 `B10b` 사본의 프로필 `heading: "### Deferred to plan"` 을 `heading: "### X"` 로 바꿔 돌린다 → 「AC3(받음): defer_target」 ✗(새 단언이 실패할 수 있다 — 제품 파일은 사본에서만 바꾼다).
- [ ] **Step 3: 변이 넷(AC7 · 계획이 정한 변이 · K16)** — 프로필 `plugins/spec-distill/references/docreview-profiles/design-doc.md` 에 건다. 옛 = `B10a` 사본 · 명령 `bash -c 'for f in test_handoff_context_empty_subsections test_handoff_context_section_required test_handoff_conversation_reference test_handoff_design_mode; do bash plugins/spec-distill/tests/$f.sh; done'` / 새 = `B10b` 사본 · 명령 `bash plugins/spec-distill/tests/test_handoff_design_mode.sh`.
  - 삭제: `` - `handoff_incomplete` — Handoff Context 가 없거나, `/compact` 뒤 이 문서만 읽고 이어갈 수 없는 암묵 컨텍스트가 남아 있다.\n `` → 빈 글.
  - 추가: `tradeoffs, feasibility, overdesign]` → `tradeoffs, feasibility, overdesign, handoff_incomplete]`(layer1 에 더함).
  - 반전: `` `/compact` 뒤 이 문서만 읽고 이어갈 수 없는 암묵 컨텍스트가 남아 있다. `` → `` `/compact` 뒤 남은 대화 맥락에 기대도 된다. ``.
  - 형태: `heading: "### Deferred to plan"` → `heading: "### Deferred-to-plan"`.
  기대: 변이마다 옛 ✗ 하나 이상 · 새 ✗ 하나 이상(새 쪽 라벨을 적는다), 변이 없는 두 사본 실패 0. 옛만 잡는 변이가 있으면 받는 쪽을 고친다. 결과를 `$W/mut-10.md` 에.
- [ ] **Step 4: 지운다** — `git rm -q --` 세 파일.
- [ ] **Step 5: 지운 이름을 찾는다(AC9 · §5)** — `git grep -n -E 'test_handoff_context_empty_subsections|test_handoff_context_section_required|test_handoff_conversation_reference' -- CLAUDE.md docs/philosophy docs/plugin-authoring.md docs/testing.md docs/git-workflow 'plugins/*/README.md' 'shared/README.md' 'plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'plugins/*/templates/*'` → 0건. 같은 명령을 `'plugins/*/tests/*' 'shared/tests/*'` 로 돌리면 `test_review_hook_removed.py` 의 `EDITED`(BASE 커밋 경로 — 고치지 않는다) 두 줄만 나온다. 양성 대조: `-F test_handoff_design_mode` 로는 1건 이상. 지운 파일을 import · `# guards:` · `codex-blessed-red.txt` 에서 부르는 곳 0. `python3 -m unittest -q plugins/spec-distill/tests/test_review_hook_removed.py` · `bash plugins/spec-distill/tests/test_probe_sweep_residue.sh` · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `bash shared/tests/test_no_new_duplication.sh` 실패 0(부재 락 코퍼스가 줄어도 공허해지지 않는다 · 새 글자가 걸리지 않는다).
- [ ] **Step 6: 기록 · 커밋** — D22. `test(spec-distill): handoff 세 락을 handoff_design_mode 로 합치고 지운다`.

### Task 11: 4b-21 · R3 · R5 — `test_hooks.sh` 의 :36 을 `test_review_hook_removed.py` 로

**Model:** Opus.

**Files:**
- Modify `plugins/spec-distill/tests/test_review_hook_removed.py`(`TestDeletedFiles` 에 메서드 하나 · :311–314 독스트링)
- Modify `plugins/spec-distill/tests/test_reviewing_spec_design_only.sh:80-81`(주석만)
- Delete `plugins/spec-distill/tests/test_hooks.sh`
- `docs/removed-tests.md`(D23)

- [ ] **Step 1: 받는 쪽에 더한다(K7 · 계획이 쓴 테스트 코드)** — `TestDeletedFiles` 에 `def test_gc_script_absent(self):` — `REPO / SD / "scripts" / "spec-distill-gc.py"` 가 `exists()` 도 `is_symlink()` 도 아니다(`assertFalse`, 메시지 「설치되는 GC 스크립트가 되살아났다」). 짝: 같은 메서드 안에서 `(REPO / SD / "scripts" / "ledger_sweep.py").is_file()` 를 `assertTrue`(후계가 같은 폴더에 있다 — 폴더 경로가 틀려 공허하게 통과하지 않는다).
- [ ] **Step 2: 녹색 · 커밋 · 실패를 본다** — 작업 트리에서 `python3 -m unittest -v plugins/spec-distill/tests/test_review_hook_removed.py -k test_gc_script_absent` OK. 커밋을 `B11a` 로. `mut.py` 로 `B11a` 사본을 뜨고 `cmd` 를 `["bash", "-c", ": > plugins/spec-distill/scripts/spec-distill-gc.py; python3 -m unittest -v plugins/spec-distill/tests/test_review_hook_removed.py -k test_gc_script_absent"]` 로 돌린다 → FAIL(빈 edits 는 계측기가 양성 대조로 받는다 — 파일 만들기는 cmd 가 한다).
- [ ] **Step 3: 거짓 인용 둘(R3 · R5)** — `TestHooksJson` 독스트링(:311–314)의 「그 부재는 `test_hooks.sh` 의 AC10 이」 를 「그 부재(`hooks/` 가 없다)는 `test_brief_review_meta.sh` 의 T18 이」 로, `test_reviewing_spec_design_only.sh` :80–81 의 「그 부재는 test_hooks.sh 의 AC10 이 잰다」 를 「그 부재는 test_brief_review_meta.sh 의 T18 이 잰다」 로 고친다. 단언은 바꾸지 않는다.
- [ ] **Step 4: 옮긴 뒤에도 잡는다(K17)** — 옛 = `B11a^` 사본 · `cmd` `["bash", "-c", ": > plugins/spec-distill/scripts/spec-distill-gc.py; bash plugins/spec-distill/tests/test_hooks.sh"]` / 새 = `B11a` 사본 · Step 2 의 `cmd`. 기대: 옛 「AC10: spec-distill-gc.py 가 없다」 ✗ · 새 FAIL. 파일을 만들지 않은 두 사본은 실패 0(양성 대조). 결과를 `$W/mut-11.md` 에.
- [ ] **Step 5: 지운다 · 찾는다(AC9 · §5)** — `git rm -q -- plugins/spec-distill/tests/test_hooks.sh`. 과제 10 Step 5 와 같은 명령을 `-F test_hooks.sh` 로 돌려 막는 문서 0건 · tests 쪽 0건(Step 3 뒤). 상대 확인: `bash …/test_brief_review_meta.sh` 의 T18 ✓ · `python3 -m unittest -q …/test_yaml_scalar_single_definition.py` OK · `test_review_hook_removed.py` 전체 OK · `test_probe_sweep_residue.sh` 실패 0.
- [ ] **Step 6: 기록 · 커밋** — D23. `test(spec-distill): test_hooks 의 GC 스크립트 부재를 review_hook_removed 로 옮기고 지운다`.

### Task 12: 4b-22 · R4 — `test_kill_switches_v060.sh` 를 `test_ledger_sweep.py` SafetyTest 로(보안)

**Model:** Opus.

**Files:**
- Modify `plugins/spec-distill/tests/test_ledger_sweep.py`(`SafetyTest`)
- Delete `plugins/spec-distill/tests/test_kill_switches_v060.sh`
- `docs/removed-tests.md`(D24)

**Interfaces(K8 · 계획이 쓴 테스트 코드):**
- `test_retired_switches_do_not_spare` 의 `envs` 끝에 `{"DEVBREW_SKIP_HOOKS": "spec-distill:SessionEnd,quality-gates:Stop"}` 를 더한다(case 5). 루프의 `envs.index(env)` 폴더 이름 꼴은 그대로다.
- `def test_other_plugin_token_does_not_spare(self):` — `old_session("oldsess91")` · 늙은 문서 없는 원장 하나 → `self.sweep({"DEVBREW_SKIP_HOOKS": "quality-gates:SessionEnd"})` → 둘 다 지워졌다(돌리기 전 있었다는 단언 먼저).
- `def test_ttl_hours_override(self):` — 직속 파일 하나가 있는 `newsess92` 폴더를 `age(s, time.time() - 2 * 3600)` 로 늙힌다 → `self.sweep()` 뒤 남는다(기본 24h) → `self.sweep({"DEVBREW_SPEC_DISTILL_TTL_HOURS": "1"})` 뒤 지워졌다.

- [ ] **Step 1: 받는 쪽에 더한다** — 위 셋.
- [ ] **Step 2: 녹색 · 커밋 · 실패를 본다** — 이 과제 시작 커밋을 `B12a` 로 적는다. 작업 트리에서 `python3 -m unittest -v plugins/spec-distill/tests/test_ledger_sweep.py` OK · 케이스 id = `before` + 둘. 커밋을 `B12b` 로. 새 케이스가 실패할 수 있는지는 Step 3 의 변이 넷이 본다(넷 모두 새 쪽 FAIL 이 기대값이다).
- [ ] **Step 3: 변이 넷(AC7 · 계획이 정한 변이 · K16)** — `plugins/spec-distill/scripts/ledger_sweep.py` 에 건다. 옛 = `B12a` 사본 · 명령 `bash plugins/spec-distill/tests/test_kill_switches_v060.sh` / 새 = `B12b` 사본 · 명령 `python3 -m unittest -v plugins/spec-distill/tests/test_ledger_sweep.py -k SafetyTest`.
  - 삭제(TTL 재정의를 읽지 않음): `    ttl = ttl_ns("DEVBREW_SPEC_DISTILL_TTL_HOURS")` → `    ttl = ttl_ns("DEVBREW_SPEC_DISTILL_TTL_HOURS_X")` → 옛 case 8 ✗ · 새 `test_ttl_hours_override` FAIL.
  - 반전(기본 TTL 이 짧아짐): 같은 줄 → `    ttl = ttl_ns("DEVBREW_SPEC_DISTILL_TTL_HOURS", 1)` → 옛 case 7 ✗ · 새 `test_ttl_hours_override` FAIL.
  - 추가(목록 꼴 토큰을 듣는다): `    if docreview_state.yaml is None:` → `    if "," in os.environ.get("DEVBREW_SKIP_HOOKS", ""):\n        return 0\n    if docreview_state.yaml is None:` → 옛 case 5 ✗ · 새 `test_retired_switches_do_not_spare` FAIL.
  - 형태(다른 플러그인 토큰을 자기 것으로 읽음): 같은 자리 → `    if os.environ.get("DEVBREW_SKIP_HOOKS", "").startswith("quality-gates:"):\n        return 0\n    if docreview_state.yaml is None:` → 옛 case 6 ✗ · 새 `test_other_plugin_token_does_not_spare` FAIL.
  양성 대조: 변이 없는 두 사본 실패 0 — 새 쪽은 `-k SafetyTest -k test_old_folder_without_state_local_removed` 로 돌려 그 케이스(스위치 없이 지운다)도 OK 임을 적는다(K8) — `-v` 출력에 `test_old_folder_without_state_local_removed` 가 `ok` 로 나오는지 본다(0건이면 공허). 결과를 `$W/mut-12.md` 에.
- [ ] **Step 4: 지운다 · 찾는다(AC9 · §5)** — `git rm -q -- plugins/spec-distill/tests/test_kill_switches_v060.sh`. 과제 10 Step 5 와 같은 명령을 `-F test_kill_switches_v060` 으로 → 0건. `test_review_hook_removed.py` · `test_probe_sweep_residue.sh` 실패 0.
- [ ] **Step 5: 기록 · 커밋** — D24. `test(spec-distill): 은퇴 스위치 행렬을 ledger_sweep SafetyTest 로 옮기고 kill_switches_v060 을 지운다`.

### Task 13: 4b-23 — `test_pm_interview_entry.sh`

**Model:** Opus(K6 — 상대 없는 단언을 가른다).

**Files:** Modify `plugins/spec-distill/tests/test_pm_interview_entry.sh` · `docs/removed-tests.md`(D25 · D26)

- [ ] **Step 1: 상대를 다시 본다** — `shared/entry/check_invocation_surface.py` 에서 축 A(name = 폴더) · 축 B(user-invocable: false 인 skill 은 동명사) · 축 I(옛 이름 · ENTRY_SKILLS 양성 짝) 자리와 `shared/tests/test_skill_cost_class_place.sh` 의 `plugins/spec-distill/skills/context-build/SKILL.md variable` 줄을 열어 줄 번호를 보고에 적는다. description 실재를 보는 레포 락이 있는지 `git grep -n -E "description" -- 'shared/entry/*' 'shared/tests/*.sh' 'plugins/plugin-audit/tests/*'` 로 한 번 더 본다 — 있으면 K6 을 「지움」 으로 바꾸고 D25 에 그 경로를 더한다.
- [ ] **Step 2: 지운다** — AC1(:14–24) · AC2 의 name(:27–29) · cost_class 둘(:33–39) · AC31 :48–70 을 지운다. AC2 description(:30–32)은 K6 대로 남긴다. AC3(:41–47)는 그대로다. 머리말 :3–4 를 남는 것(description · 옛 command 부재 · spec-review re-entry)에 맞춘다. `PM_FM` · `frontmatter` 가 남는 곳에서 안 쓰이면 지운다.
- [ ] **Step 3: 돈다 · 옮긴 뒤 한 번(K17)** — 실패 0. 옛 · 새 사본의 `plugins/spec-distill/skills/context-build/SKILL.md` frontmatter `name: context-build` 다음 줄에 `user-invocable: false` 를 더하고, 명령 `bash plugins/spec-distill/tests/test_pm_interview_entry.sh; python3 shared/entry/check_invocation_surface.py --root "$PWD"` → 옛 「AC1: frontmatter 에 user-invocable: 줄이 남았다」 ✗ · 새 축 B 위반(rc ≠ 0 · `context-build` 이름). 결과를 `$W/mut-13.md` 에. `bash shared/tests/test_invocation_surface.sh` · `bash shared/tests/test_skill_cost_class_place.sh` 실패 0.
- [ ] **Step 4: 기록 · 커밋** — D25 · D26. `test(spec-distill): pm_interview_entry 가 공용 진입 락과 겹친 단언과 README · CHANGELOG 글자를 덜어 낸다`.

### Task 14: 4b-4 — `test_conductor_state_branch_docs.py` 두 케이스(#360 뒤)

**Model:** Sonnet 허락(단순 지움).

**Files:** Modify `plugins/spec-distill/tests/test_conductor_state_branch_docs.py` · `docs/removed-tests.md`(D6)

- [ ] **Step 1: 지운다** — `Documents.test_readme_and_changelog`(:184–198)와 `LeaderSeatDocs.test_readme_and_changelog_section_of_8_28_0`(:267–277)를 통째로 지운다(K13 — #360 이 더한 `assertNotIn("conductor_mail", readme)`(:190) 포함). `Procedure` 의 secret 두 구절(:114–115) · `Closure`(:143–169)와 그 밖의 케이스는 그대로다. 상대 확인: `test_mail_command_is_gone_from_every_surface`(:200–208)가 있고 그 코퍼스에 README 가 든다(:208 `assertIn(PLUGIN / "README.md", corpus)`).
- [ ] **Step 2: 돈다 · 기록 · 커밋** — `python3 -m unittest -v plugins/spec-distill/tests/test_conductor_state_branch_docs.py` OK · 케이스 id = 과제 2 의 `before` − 둘. D6. `test(spec-distill): conductor_state_branch_docs 가 README · CHANGELOG 판 절 낱말을 물지 않는다`.

### Task 15: 4b-10 — `test_qg_review_readable.sh` README · 9.2.0 절(#357 뒤)

**Model:** Sonnet 허락(단순 지움).

**Files:** Modify `plugins/spec-distill/tests/test_qg_review_readable.sh` · `docs/removed-tests.md`(D12)

- [ ] **Step 1: 상대를 본다(K24)** — `bash plugins/spec-distill/tests/test_stage_words.sh` 실패 0 이고 그 `--emit-scanned` 목록에 `plugins/spec-distill/README.md` 가 든다(README 의 `qg_answered.py` 부재를 그 파일의 GONE 이 본다). 다르면 멈추고 보고한다.
- [ ] **Step 2: 지운다** — :328–346(표 :439–456) — readme-new-words(:328–333 · `RD` 와 단언 넷) · readme-matches-behavior(:334–338 · 단언 넷) · changelog-reenter-finished(:340–346 · `CL920` · 양성 대조 · `one` 셋 · `zero` 하나)를 그 주석 줄과 함께 지운다. 머리말 「잠그는 파일」 줄(:4)에서 `plugins/spec-distill/README.md · plugins/spec-distill/CHANGELOG.md(9.2.0 절)` 를 뺀다(K14). 다른 단언 · `one` · `zero` · `in_order` 도우미는 그대로다(다른 자리가 쓴다).
- [ ] **Step 3: 돈다 · 기록 · 커밋** — 실패 0 · 빠진 라벨이 Step 2 의 것뿐이다. `grep -nE '\$(RD|CL920)\b'` → 0건. D12. `test(spec-distill): qg_review_readable 가 README 와 나간 판 절을 물지 않는다`.

### Task 16: 이력 주석 · 꼬리표 쓸기(AC11)

**Model:** Sonnet 허락(주석 · 메시지만 덜기). 리뷰는 Opus.

**Files:** Modify — 과제 3–15 가 고친 테스트 파일(지운 파일 빼고)의 주석 · 실패 메시지 · 섹션 머리만

- [ ] **Step 1: 덜기 전 커밋** — `B16=$(git rev-parse HEAD)`.
- [ ] **Step 2: 꼴 목록으로 한 번 훑는다** — 파일마다 4a 계획 과제 16 Step 2 의 정규식(`과제 ?[0-9]+|Task ?[0-9]+|R[0-9]+ 계획 ?[0-9]+|계획 ?[0-9]+|\(round ?[0-9]+\)|round ?[0-9]+|fix round ?[0-9]+|qg iter ?[0-9]+|리뷰 지적|검수 지적|최종 리뷰|whole-branch 리뷰|Review Focus ?[0-9]*|Deferred [0-9a-f]{8}|\b[0-9a-f]{8,40}\b|20[0-9]{2}-[0-9]{2}-[0-9]{2}|PR #[0-9]+|compounding|재조준|코디네이터`)으로 줄을 `$W/history.tsv` 에 적고 줄마다 가른다. 던다: 주석 · 실패 메시지 · 섹션 머리 안의 이력 조각(예: `# R5 계획 3 — ` · `(fix round 3 — 코디네이터 오버룰)` · `〔fix round 1 / F4〕` · `Task 33:` · `(round-2 리뷰가 지적한 shape (c))` · `# --- 최종 리뷰 수정 1: ` · `R1(2026-10-12):`). 둔다(K21): 케이스 라벨 머리 · 요구 앵커(AC · § · R · T 번호) · 단언 대상 글자 · 제품 쪽 참조 이름 · `# guards:` 줄 · 픽스처 글 · 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장(실측 기록 · 우회 기록은 지키는 것 한 문장으로 줄여 남긴다 — 설계 §7). Global Constraints 의 #337 표 밖 줄과 4b-14 가 기대는 「C4(사실)」 루프는 건드리지 않는다.
- [ ] **Step 3: 지운 이름을 부르는 글이 없다** — 고친 파일에 `test_hooks.sh` · `test_kill_switches_v060` · `test_handoff_context_` · `test_artifact_metadata` 를 부르는 주석이 없다(`git grep -n -E` → 0건 — `test_review_hook_removed.py` 의 `EDITED` 두 줄은 BASE 경로라 뺀다).
- [ ] **Step 4: 주석 · 메시지만 바뀌었다** — 셸 파일은 `$B16` 과 지금 파일을 `bash -n` 으로 통과시키고, `git diff "$B16" -- <파일>` 의 hunk 가 모두 `#` 주석 줄이거나 `ok` · `no` · `assert_*` 의 마지막(메시지) 인자뿐임을 읽어 보고에 싣는다. python 은 `ast.dump` 를 견주되 독스트링 · `msg=` · `assert*` 의 메시지 인자를 지운 꼴로 견준다(같아야 한다).
- [ ] **Step 5: 돈다 · 커밋** — 고친 파일을 다시 돌려 실패 0 · 라벨이 덜기 전과 메시지 글만 다르다(수 · ✓/✗ 같음). `test(spec-distill): 정리한 테스트에서 이력 주석과 꼬리표를 덜어 낸다`. 후보가 없던 파일은 「없음」 으로 보고한다.

### Task 17: 마무리 — 뒤 시간 · 기본 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** Step 1 Sonnet 허락 · Step 2–5 · 7–10 Opus · 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` — K2 · K23 · 리뷰 후속) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 뒤 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets-after.txt" "$W/after-times.tsv"`(`targets.txt` 에서 지운 다섯을 뺀 목록). 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로 만든다. 표의 「줄어드는 초」 가 적힌 행(4b-19 −0.5 · 20 −0.3 · 21 −0.1 · 22 −0.9)에서 뒤가 앞보다 작지 않으면 까닭을 적는다. 지운 다섯과 받는 쪽 셋(design_mode · review_hook_removed · ledger_sweep)은 따로 적는다.
- [ ] **Step 2: 기본 TMPDIR 한 바퀴(K19 · Review Focus 5)** — 고친 테스트 파일과 받는 쪽을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돈다. 그 값이 링크 꼴(`realpath` 와 다름)인지 먼저 적는다. 기대: 모두 실패 0. 붉으면 그 파일 · 단언을 적고 고친다 — 지휘자 TMPDIR 에서는 녹색이던 것이면 보고 맨 앞에 싣는다.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄씩(표의 「기대는 곳」 칸과 견준다). 지움을 막는 문서: 과제 10 · 11 · 12 의 찾기(0건). 실행 · 목록 요구: 고친 · 지운 파일 이름마다 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 로 부르는 쪽을 찾아 그쪽을 돈다. import: 지운 파일을 import 하는 곳 0. `# guards:`: `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`. 실패 원장(`codex-blessed-red.txt`) 등재 0. 부재 락 코퍼스: `test_review_hook_removed.py` · `test_probe_sweep_residue.sh`. 같은 글자: `test_conductor_dispatch_reference.sh`. 4b-14 의 짝(「C4(사실)」 루프가 그대로)을 한 줄로. 그리고 `receivers.txt` 를 하나씩 돌려 실패 0 을 본다 — AC10 의 다섯(`test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · `test_epic_conductor_skill.sh` · `test_begin_round_snapshot.sh` · `test_presence_corpus_behavior.sh`)을 표에 따로 싣는다. 실패가 있으면 `B0` 사본에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC12 · AC14)** — `git diff --name-only origin/main...HEAD` 에 `plugin.json` · `CHANGELOG.md` · `README.md` · `test_stage_prose_trim.sh` · `docs/testing.md` · `plugins/*/scripts/*` · `plugins/*/agents/*` · `plugins/*/skills/*` · `plugins/*/references/*` · `shared/*` 가 없다. 바뀐 파일이 파일 표의 것 · 설계문서 · 이 계획뿐이다. `git diff origin/main...HEAD -- docs/removed-tests.md` 는 더한 줄(D1–D27 가운데 한 것)뿐이고 지운 줄이 없다. 지운 파일은 다섯이다(`--diff-filter=D`). 고친 셸 테스트가 100755 다. tests · docs 만 바뀌었으니 판 올림이 없다 — 그 판단을 보고에 한 줄로 적는다.
- [ ] **Step 5: push** — `git push origin feature/test-prune-spec-distill-b`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 쓴다. 이 PR 몫이 아닌 AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적게 한다.
- [ ] **Step 7: 미룸** — (가) K2: 과제 5 Step 3 의 `grep` 이 0건이면 설계문서 `## 미룸` 의 「PR 5b · `plugins/spec-distill/tests/test_readme_sync.sh:17` 「qg 락과 같은 관용구로」 …」 행(과제 1 Step 4 의 첫 행)을 지운다. (나) K23: 「E4 PR 2 보안 변이에서 가르지 못한 원래 있던 빈틈 둘 — M3 shape(…) · M7 shape(…)」 행에서 M7 절반(「 · M7 shape(`conductor_mail._check_about` …: `~bob` · `~` 같은 낱말이 about 을 통과한다)」)을 덜고 「빈틈 둘」 을 「빈틈 하나」 로 고친다 — M3 절반 · 이유 칸 · 받는 곳 칸은 글자 그대로다. 뒤 `grep -c '_check_about' docs/superpowers/specs/2026-11-26-test-prune-design.md` → 0(앞은 1) · `grep -c 'conductor_branch.visible'` 은 그대로(앞과 같은 수). (다) 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 `## 미룸` 표(항목 · 이유 · 받는 곳)에 한 줄씩 더한다. 받는 곳이 이 로드맵의 다음 PR 이면 「E4 PR 4b-2(spec-distill 넷째 줄)」 · 「E4 PR 6」 처럼 쓴다. 커밋 `docs(spec): E4 PR 4b-1 의 미룸 줄을 맞춘다` · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력(경고 포함)을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다(PR 을 여는 일은 지휘 흐름이다).
  - 승인 표 — `table-pr4b1-final.md` 의 「PR 4b-1」 절(1–24 + B+1)과 받는 쪽 R2–R6 을 그대로 싣는다.
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-11-29 · PR 4b-1 판정 표」 와 사용자 답 넷(4b-24 둠 · 4b-21 · 4b-23 B 범위 · 구현 순서).
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 하위 agent). 갈린 행은 4b-21 · 4b-23 · 4b-24 다(A · B 원문 그대로, 고른 쪽 표시).
  - 시간 앞뒤 — `times.md` 표. 변이 표 — `mut-7.md` … `mut-13.md` 와 기본 TMPDIR 한 바퀴 결과.
  - §5 점검 표 · `docs/removed-tests.md` 에 더한 줄 수와 D 번호 · AC15 「없음 — 4b-1 에는 넷째 줄로 줄인 글자 확인이 없다」.
  - 겹침 — PR 4a(#363 머지 뒤 합침) · #360(4b-4 — 그 위에서 · 지운 케이스에 #360 이 더한 README 부재 한 줄은 `test_mail_command_is_gone_from_every_surface` 가 지킨다 · 설계문서 미룸 M7 절반을 덜었다 — K23) · #357(4b-10 — 그 위에서 · K24) · PR 5b(#362 — 주석 둘의 qg 파일 이름은 #362 가 덜었고, #362 가 남긴 `test_readme_sync.sh:17` 은 이 PR 이 판 하한 문단과 함께 지웠다 · 그 미룸 행을 지웠다 — K2) · PR 4b-2(같은 파일 일곱: end_gates · entry_guidance · parallel_recommend_docs · review_handoff_order · seed_input_provenance · handover_repairs · qg_review_readable — 이 PR 이 먼저 간다) · 4b-14 의 조건(`test_brief_review_meta.sh` 「C4(사실)」 루프를 뒤에서 줄이면 마커 · 러너 호출 확인을 되살려야 한다) · qg 차등 러너가 지운 다섯을 맡을 러너가 없어 silent-drop 으로 낼 수 있음(`merge-order-notes` 「로드맵 끝 후보 — qg 차등 러너의 silent-drop 두 꼴」 (1)).
  - 설계에 없던 결정(K 표) — K5(사용자 답 「남김 (권장)」 — end_gates 표 :83 · :87(지금 :84 · :88)을 표와 달리 남김) · K6(지휘자 결정 — description 단언 남김) · K24(#357 뒤 D12 의 「지금 지키는 것」)를 따로 밝힌다.
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 PR 을 열어 번호를 주면, `docs/removed-tests.md` 의 이 PR 줄 끝 `PR #<번호>` 를 그 번호로 바꿔 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다` · push). 이 실행에서 번호를 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr4b1-final.md` 의 「PR 4b-1」 · R2–R6 · 사용자 답) · 이 계획의 `## AC 가르기` · `## 설계에 없던 결정` · `## 지운 것 기록 줄` 표 · `pr4-337-list.md`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC8 은 사라진 확인마다 `docs/removed-tests.md` 에 머리 꼴대로 한 줄이 있는지(D1–D27), 「지금 지키는 것」 경로가 실재하는지, 옮긴 확인(4b-20 의 셋 · 4b-21 :36 · 4b-22 case 5–8)에 줄이 없는 것이 맞는지, PR 번호 칸이 채워졌는지(못 채웠으면 「미룸 — PR 연 뒤」) 본다. AC15 는 「없음」 이 맞는지, AC16 은 「해당 없음」 이 맞는지 본다. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」. AC1 · AC2 의 PR 본문 몫은 「PR 본문 재료 · 과제 17 Step 9」 를 근거로.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 — 받는 쪽은 있는 파일 안에서 고쳤는가(새 파일 없음) · 시간은 대상 파일만 공유 잠금 아래 쟀는가 · 기준은 `docs/testing.md` 그대로인가 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` 를 썼는가 · 평가 장치를 쓰지 않았는가.
- 끝에서 끝을 따로 물어라: 옮긴 확인마다 옛 · 새가 같은 변이를 잡는가(변이 표) · 받는 쪽 넷(design_mode · review_hook_removed · ledger_sweep · state_root 는 상대만)이 새 글자 때문에 부재 락에 걸리지 않는가 · 지운 단언의 딸린 변수가 남거나 남는 단언의 변수가 지워지지 않았는가 · `# guards:` · `--emit-scanned` 가 함께 바뀌었는가 · #337 표 밖 줄이 바이트 그대로인가 · 4b-14 가 기대는 「C4(사실)」 루프가 그대로인가 · 보안 범위(Global Constraints 의 목록)가 그대로인가 · K5 · K6 의 자리가 계획대로인가(end_gates :84 · :88 과 그 추출 `BSS` 가 남고 `CMS` 만 빠졌는가 · pm_interview :30–32 가 남았는가) · K23 이 M3 절반을 글자 그대로 두었는가.
- **과제 사이 이음매를 따로 물어라:** 과제 1 이 main 을 다시 합쳤으면 그 뒤 다른 과제의 커밋이 그대로 사는가 · 과제 16 의 쓸기가 과제 3–15 의 단언 · 라벨 · 변이가 기대는 글자(예: 과제 8 Step 3 의 「C4(사실)」 라벨 · 과제 6 Step 5 의 #337 줄)를 바꾸지 않았는가 · 과제 3 이 지운 `test_brief_review_meta.sh` 의 줄과 과제 8 · 11 이 기대는 줄(C4(사실) · T18)이 겹치지 않는가 · 과제 5 가 지운 머리말과 과제 17 Step 7(가)가 지운 미룸 행이 맞물리는가.
- **TMPDIR 링크 꼴을 따로 물어라:** 고친 테스트와 받는 쪽이 기본 값(`getconf DARWIN_USER_TEMP_DIR` — `/var` → `/private/var` 링크)에서도 도는가 — 과제 17 Step 2 의 결과를 근거로. 특히 `test_ledger_sweep.py` 의 `Path(tempfile.mkdtemp()).resolve()` 와 새 케이스 · `test_state_root.sh`.
- 계획이 쓴 테스트 코드(과제 10 Interfaces · 과제 11 Step 1 · 과제 12 Interfaces)와 계획이 정한 변이(과제 7 · 8 · 9 · 10 · 11 · 12 · 13)는 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다. 고친 기존 시험에서 표 밖 단언 줄이 지워지거나 느슨해지지 않았는지 `git diff "$B0" -- 'plugins/*/tests/*'` 로 보게 한다 — 과제 16 은 주석 · 메시지만이어야 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 | 해당 없음 — 4b-1 은 준비물을 바꾸지 않는다 |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 보안: 과제 7 Step 2(4b-12 · 13) · 과제 10 Step 3(4b-20 · R2) · 과제 12 Step 3(4b-22 · R4) · 경계: 과제 9 Step 5(4b-19). 보안 아님: 과제 8 Step 3(4b-14) · 과제 9 Step 1 · 2 · 3(4b-16 · 17 · 18) · 과제 11 Step 4(4b-21) · 과제 13 Step 3(4b-23) — 변이 하나로 옛 · 새 모두 잡는다 |
