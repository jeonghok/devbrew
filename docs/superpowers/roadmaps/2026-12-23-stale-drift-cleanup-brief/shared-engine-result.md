# E5 발견 처분표 — 공용 엔진과 전체 테스트 실행기

기준은 2026-12-24 의 `main`(`24f58c524`)이다. 조사 발견 161건에 재확인 때 찾은 3건(새-1 · 새-2 · 새-3)과 2026-12-25 에 찾은 1건(새-4)을 더한 165건이고, 뿌리가 같은 발견은 한 행에 묶었다. 설계는 `docs/superpowers/specs/2026-12-24-shared-engine-cleanup-design.md` 다.

- 처리: 고침 93(PR #540 에서 13 · PR #576 에서 80) · 지움 7(PR #576) · 이유 적고 닫음 57 · 다른 에픽으로 8.
- 고치기 직전에 자리를 다시 본다. 줄 번호는 위 커밋의 것이다. 처리가 달라지면 이 표를 같은 PR 에서 고친다.
- 고친 뒤 그 행의 「어디서」 칸에 PR 번호를 적는다. 이 표가 E9 에 넘기는 처분 기록이다.

## 가. 문서 리뷰 엔진 (`shared/docreview/`)

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 26-RC1 | 코드 블록 안의 `#` 줄을 제목으로 읽어 절이 거기서 끝나고, 새 줄이 코드 블록 안에 들어간다. 세 백틱 · 네 백틱을 가르지 않는 자리도 같은 파일에 있다 | shared/docreview/scripts/docreview_state.py:1338–1353 `_section_span` · 388 `parse_sections` | 고침 — 펜스 판별 도우미 하나를 두고 두 함수가 함께 쓴다. 찾는 제목은 닫힌 코드 블록 안에서는 찾지 않는다. #468 의 일곱 파일은 E7 | PR #540 |
| 06-RC1 · 10-RC5 · 13-RC23 | 절차서가 없어진 seed 리뷰와 intent-sync 를 지금 있는 것처럼 말한다 | shared/docreview/references/reviewing-document.md:23 · 67 · 73 | 고침 — 세 자리의 말을 뺀다 | PR #576 |
| 06-RC2 | seed 전용 지적 종류 넷의 한국어 이름이 남았다 | shared/docreview/scripts/docreview_state.py:2126 | 다른 에픽으로 — 화면 글 로드맵 E10 의 승인된 설계 §7 이 `CATEGORY_GLOSS` 표를 통째로 지운다 | 넘김 |
| 06-RC3 | 참고 축이 빈 프로필용 갈래의 예가 없어진 seed 다 | shared/docreview/scripts/docreview_state.py:2513 | 고침 — 갈래는 일반 규칙으로 두고 seed 라는 말만 뺀다 | PR #576 |
| 06-RC4 | 프로필이 넷이라고 적었다(실제 셋) | shared/docreview/scripts/run_docreview_codex_reviewer.sh:24 · 271 · 397 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 06-RC5 · 08-RC14 | 탐지 리뷰어의 소개 글이 seed 를 검토 대상으로 든다 | shared/docreview/agents/doc-critic.md:4 와 사본 | 고침 — 소개에서 seed 만 뺀다. 역할 파일이라 E10 의 역할 파일 표와 차례를 맞춘다 | PR #576 |
| 06-RC7 · 28-RC8 | 머리말이 옛 계획의 D13 표를 규칙의 원본이라 한다 | shared/docreview/scripts/docreview_state.py:12 | 고침 — 같은 파일의 두 표를 가리키게 한다 | PR #576 |
| 06-RC8 · 10-RC16 | 머리말의 명령 목록에 여섯이 빠졌다 | shared/docreview/scripts/docreview_state.py:10 | 고침 — 목록을 지우고 `--help` 를 가리킨다 | PR #576 |
| 06-RC9 | `fix` 의 `--scope` 와 `unhold` 는 쓰는 곳이 없고 `intent-pass` 는 늘 거절된다 | shared/docreview/scripts/docreview_state.py:2933–2934 | 지움 — `unhold` 만 지운다. `intent-pass` 는 안내 오류로 두고, `--scope` 는 그 옛 부름 꼴을 받는 테스트가 있어 함께 둔다 | PR #576 |
| 06-RC11 | 테스트만 부르는 명령이 있다 | shared/docreview/scripts/docreview_anchor.py:227 | 고침 — 머리말에 「테스트용」 이라고 적는다 | PR #576 |
| 06-RC12 · 10-RC3 | `--fix-rows` · `--ask-rows` 는 테스트만 쓴다 | shared/docreview/scripts/docreview_state.py:2949 | 다른 에픽으로 — 화면 글 E10 이 `ask-material` 을 없앤다. `--detectors` 는 공개한 기능이라 둔다 | 넘김 |
| 10-RC4 | 승인 게이트의 열린 행에 질문 재료가 나오지 않는다 | shared/docreview/references/reviewing-document.md:31 · 44 | 다른 에픽으로 — 화면 글 E10 이 재료 명령과 이 절을 바꾼다 | 넘김 |
| 06-RC14 · 06-RC15 · 10-RC9 | 재비판 입력을 절차서는 셋, SKILL 은 다섯이라 한다. `diff` 는 「코드 경로가 싣는다」 고 하지만 싣는 곳이 없다 | shared/docreview/references/reviewing-document.md:26 · shared/docreview/agents/doc-recritic.md:54 | 고침 — 「필수 셋 + 선택 둘」 로 맞춘다. 선택 입력 자체는 설계 결정(AC18)이라 둔다. 같은 틀린 말(「싣는 것은 코드 경로뿐이고」)이 `spec-review` 와 `reviewing-brief` 의 SKILL.md 에 남았다 — 두 파일은 E6 의 예약이라 E6 에 넘긴다 | PR #576 |
| 06-RC16 · 10-RC10 | 절차서는 `: >` 로 비우라 하고 SKILL 은 링크를 안 따라가는 명령을 쓴다 | shared/docreview/references/reviewing-document.md:22 | 이유 적고 닫음 — 절차서에 `: >` 가 없다. 새 스크립트가 목록 자리를 스스로 비운다 — #557 | 닫음 |
| 06-RC22 | `RENDER_CAP` 은 정의만 있고 쓰지 않는다 | shared/docreview/scripts/docreview_advice.py:23 | 지움 — 옆의 `SUMMARY_WIDTH` 는 화면 글 E10 이 없앤다 | PR #576 |
| 06-RC23 | 경고 두 가지에 쉬운 글이 없어 원문이 나온다 | shared/docreview/scripts/docreview_route.py:1085 · 1087 · docreview_state.py:2212 | 이유 적고 닫음 — 원문이 이미 한국어 문장이고 버려지지 않는다 | 닫음 |
| 10-RC13 | 사용자가 바꿀 수 있는 상한을 고정 숫자로 적었다 | shared/docreview/references/reviewing-document.md:5 · 16 · 78 | 고침 — 「기본값이면」 을 붙인다 | PR #576 |
| 10-RC14 | 문서 이름 없는 「§6.4」 | shared/docreview/references/reviewing-document.md:33 | 고침 — 뺀다 | PR #576 |
| 10-RC22 · 15-RC12 · 24-RC13 · 26-RC4 · 07-RC6 | 함께 쓰는 스크립트가 한쪽 플러그인 이름으로 오류를 낸다 | shared/docreview/scripts/run_docreview_codex_reviewer.sh:92 · shared/codex/runner_common.sh:98 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 14-RC22 | 옛 원장을 읽는 갈래가 남았다 | shared/docreview/scripts/docreview_state.py:520 · docreview_config.py:91 | 이유 적고 닫음 — 화면 글 E10 설계가 「옛 판이 쓴 원장도 계속 읽는다」 고 정했다 | 닫음 |
| 25-RC15 · 25-RC16 · 28-RC13 | 「설계 §N」 · 작업 번호를 문서 이름 없이 인용한다 | shared/docreview/scripts/ · shared/codex/ 여러 곳 | 고침 — 이 에픽이 고치는 파일에서만 번호를 빼고 이유를 남긴다. 나머지는 닫는다 | PR #576 |
| 34-RC17 | 없는 CLAUDE.md 문장과 없는 `docs/philosophy/` 를 가리킨다 | shared/docreview/scripts/docreview_route.py:764 · 876 · 923 · shared/entry/check_invocation_surface.py:78 | 고침 — 출처를 떼고 이유만 남긴다. 뒤 파일의 `docs/philosophy/` 는 #575 가 먼저 지웠다 | PR #576 · PR #575 |
| 06-RC21 | 폴더 나이 설명이 원장의 옛 자리를 지금 자리로 적었다 | shared/gc/gc_common.py:126 | 고침 — 「옛 상태가 있을 수 있다」 로 | PR #576 |
| 14-RC11 | 옛 세션 폴더를 옮기고 치우는 갈래 | plugins/spec-distill/scripts/ledger_sweep.py:117–222 | 이유 적고 닫음 — 이 컴퓨터에는 옛 폴더가 없지만 다른 컴퓨터에 남았는지 모른다 | 닫음 |
| 새-1 | 설계문서의 마지막 절이 `## 미룸` 이면 리뷰 엔진이 붙인 참고 표까지 미룸 표로 읽어 「검사 불가」 가 된다 | 쓰는 쪽 docreview_state.py `append_under_heading` · 읽는 쪽 plugins/spec-distill/scripts/check_bundle_coverage.py:607 `deferred_rows` | 다른 에픽으로 — 정비 E7 이 읽는 쪽을 고친다: 첫 `### ` 앞까지만 읽는다 | 넘김 |
| 새-2 | 테스트 네 개가 실제 리뷰 기록 폴더에 시험용 폴더를 남긴다. 리뷰를 열 때마다 그 이름이 모두 화면에 나온다 | test_reviewing_brief_residue.sh · test_reviewing_spec_residue.sh · test_dispatch_profile_inline.sh · test_ledger_root.sh · ledger_sweep.py:233–235 | 고침 — 네 테스트 머리에서 임시 폴더가 git 안이면 `/tmp` 를 쓰고, 정리 스크립트는 이름을 셋까지만 낸다 | PR #540 |

## 나. codex 연결 (`shared/codex/`)

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 새-3 | codex 사용 한도 초과가 qg 화면에 `exit_nonzero` 로만 나온다 | plugins/quality-gates/skills/quality-pipeline/SKILL.md:659–668 · plugins/quality-gates/skills/artifact-critique/SKILL.md:247 · shared/docreview/scripts/docreview_route.py:408 | 이유 적고 닫음 — 새 스크립트가 codex 가 적은 오류 이름(`usage_limit_exceeded` 등)을 판결 줄과 목록의 사유에 싣고, 엔진과 두 skill 이 그 값을 그대로 낸다 | 닫음 |
| 31-RC25 | 인증 실패 세 가지가 `other` 로 나뉜다 | shared/codex/codex_findings_to_yaml.py:192–208 | 이유 적고 닫음 — 글을 보고 나누는 분류표가 없어졌다. 인증 실패는 codex 가 적은 이름 `unauthorized` 로 나온다 | 닫음 |
| 15-RC11 · 29-RC9 · 30-RC3 | 로그인 확인이 `CODEX_HOME` 을 보지 않는다 | shared/codex/detect_codex.sh:79 | 고침 — `${CODEX_HOME:-${HOME:-/nonexistent}/.codex}/auth.json` 을 본다. 30-RC3 의 OS 저장소 로그인은 확인 못 함 | PR #540 |
| 04-RC32 · 05-RC18 · 10-RC15 · 15-RC3 · 29-RC15 | 이미 있는 테스트를 「아직 없다」 고 적었다 | shared/codex/detect_codex.sh:15–17 | 고침 — 현재형으로 | PR #576 |
| 15-RC4 · 26-RC12 · 28-RC11 · 24-RC9 | 없는 CLAUDE.md 줄을 근거로 든다 | shared/codex/detect_codex.sh:31 · 49 · runner_common.sh:65 · shared/tests/test_copy_of_contract.sh:1164 등 | 고침 — 인용을 빼고 이유만 남긴다 | PR #576 |
| 07-RC4 | `source` 하지 않는 러너가 있다고 적었지만 그 러너도 `source` 한다 | shared/codex/runner_common.sh:14 와 사본 둘 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 07-RC5 · 15-RC5 · 26-RC13 · 15-RC6 | 줄 번호 인용이 모두 어긋났다 | shared/codex/runner_common.sh:20 · 37 · 40 · 48 · codex_findings_to_yaml.py:383 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 07-RC16 | 적힌 `grep -l` 로는 폴더를 찾지 못하고 빌더 수도 틀렸다 | shared/codex/codex_prompt_common.py:4 · runner_common.sh:7 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 06-RC20 · 07-RC18 · 15-RC7 · 26-RC21 · 29-RC16 | 부르는 곳이 없는 함수 `codex_extract_or_fallback` | shared/codex/runner_common.sh:176–210 과 사본 둘 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 15-RC8 | spec-distill 의 프롬프트 조각 사본을 쓰는 코드가 없다 | plugins/spec-distill/scripts/codex_prompt_common.py | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 15-RC9 | 쓰는 곳이 없는 design 출력 갈래 | shared/codex/codex_findings_to_yaml.py:67 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 36-RC6 | 깨진 바이트를 바꾼 사실을 남기지 않는다 | shared/codex/codex_findings_to_yaml.py:296 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 14-RC23 | 옛 codex 출력 꼴을 읽는 갈래 | shared/codex/codex_jsonl.py:13 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 25-RC17 · 53-RC10 | P21 이 자리마다 다른 뜻으로 쓰인다 | shared/codex/prompt-preamble.md:14 · codex_prompt_common.py:40 · shared/docreview/references/reviewing-document.md:20 · shared/docreview/scripts/run_docreview_codex_reviewer.sh:100 · 112–114 · 411–428(P11 은 102 · 469) · shared/docreview/scripts/docreview_route.py:446(P9) · shared/codex/codex_findings_to_yaml.py:393 | 고침 — 글에서는 뜻을 쓴다 | PR #576 |
| 25-RC21 | agent 13개가 「Law 2」 꼬리표를 단다 | shared/docreview/agents/ 셋과 사본 | 고침 — 문서 리뷰어 셋만 「읽기 전용」 으로. 나머지 agent 는 E4 · E6 · E7 | PR #576 |

## 다. 전체 테스트 실행기 · 잠금 · 테스트 고르기

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 31-RC6 · 34-RC10 · 16-RC16 | 테스트를 하나도 찾지 못해도 성공으로 끝난다 | tools/suite/run-all.sh:235–243 · 282 | 고침 — 전체 실행에서만 0개면 실패. `test_*.py` 가 없는 폴더는 대상으로 세지 않는다 | PR #540 |
| 50-RC13 | 목록 모드의 0개는 정상이라는 테스트가 있다 | tools/suite/test_suite_only_failed.py:137 · 203 | 이유 적고 닫음 — 결함이 아니라 지킬 동작이다 | 닫음 |
| 41-RC6 | 테스트가 임시 폴더를 지우거나 잠그면 남긴 것 0개로 센다 | tools/suite/run-all.sh:59 | 고침 — `ls` 가 실패하면 FAILED 줄을 낸다 | PR #540 |
| 36-RC4 | 버린 목록 줄의 원문을 알림에 싣는다 | tools/suite/run-all.sh:213 | 고침 — 원문 대신 줄 번호 | PR #540 |
| 46-RC7 | macOS 에서 `chmod … --` 가 오류를 낸다 | tools/suite/run-all.sh:37 · 65 | 고침 — `--` 를 뺀다. 해는 없었다 | PR #540 |
| 31-RC48 | 로케일이 `en_US.UTF-8` 이면 awk 가 한글 제목을 서로 같다고 읽는다 | tools/suite/run-all.sh | 고침 — 머리에서 정렬만 `C` 로 두고 글자는 UTF-8 로 읽게 한다 | PR #540 |
| 16-RC15 | node 갈래가 돌릴 파일이 없다 | tools/suite/run-all.sh:265 | 이유 적고 닫음 — 지금은 0개지만 #495 가 `.test.mjs` 를 열 개 이상 더한다 | 닫음 |
| 16-RC17 | 테스트만 부르는 옵션이 있다 | tools/suite/suite_peers.py:109 | 이유 적고 닫음 — 겹친 테스트를 재는 손 도구이고 잠금 결정(#321)에 쓴다 | 닫음 |
| 36-RC5 | 시험이 0.25 · 0.65초 위쪽 문턱에 기댄다 | tools/suite/test_suite_timing.py:479 · 481 · 491 | 이유 적고 닫음 — 대상이 지워져 닫음 — #568 | 닫음 |
| 41-RC5 | 템플릿 없는 `mktemp` 를 찾는 테스트가 네 꼴을 놓친다 | tools/suite/test_mktemp_template.py:47 | 이유 적고 닫음 — 레포에 그 꼴이 0건이다 | 닫음 |
| 31-RC36 | 전체 테스트 잠금이 로드맵마다 따로다 | shared/suite-lock/suite_lock.py `lock_path` | 이유 적고 닫음 — 사용자가 2026-12-24 에 그대로 두기로 했다. PR 1 이 머지되면 이슈 #321 을 이유와 함께 닫는다 | 닫음 |
| 31-RC39 | 다른 파일이 든 폴더를 잠금으로 읽는다 | shared/suite-lock/suite_lock.py:93 | 고침 — `describe` 가 `lock_shaped` 를 먼저 본다. 리더의 보내기 전 확인(`qg-review.md`)에도 그 글일 때 할 일을 한 문장 더한다 | PR #576 |
| 31-RC53 | 테스트를 하나씩 차례로 돌린다 | tools/suite/run-all.sh:235 | 이유 적고 닫음 — 새 기능이라 이 에픽에서는 하지 않는다. 이슈 #405 는 열어 둔다 | 닫음 |
| 31-RC62 | 임시 폴더를 준비 명령에만 준다 | shared/test-selection/run-test-selection.sh:433–435 | 이유 적고 닫음 — 소켓 경로 길이 때문에 일부러 둔 것이고 주석에 이유가 있다 | 닫음 |
| 31-RC41 | 테스트를 불러 보는 단계에 시간 한도가 없다 | shared/test-selection/run-test-selection.sh:535 | 이유 적고 닫음 — 폴더 README 가 이미 한계로 적었고 멈춘 사례가 없다 | 닫음 |
| 05-RC17 · 18-RC1 | 없어진 게이트가 `same_as_head` 를 읽는다고 적었다 | shared/test-selection/resolve-baseline.sh:18–37 | 고침 — 주석만 줄인다. 출력 키는 둔다 | PR #576 |
| 13-RC24 | `--emit-guards` 는 테스트만 부른다 | shared/test-selection/compute-test-scope-candidates.sh:6 | 이유 적고 닫음 — 진단용으로 만든 것이다 | 닫음 |
| 15-RC18 | 같은 이름 규칙이 세 곳에 따로 있다 | shared/test-selection/compute-test-scope-candidates.py:288 | 이유 적고 닫음 — 세 곳이 다르게 움직인 사례가 없다. 대조 테스트를 새로 만들지 않는다 | 닫음 |
| 15-RC17 | 필수 인자인데 값을 쓰지 않는다 | shared/deps/check_deps.py:47 | 이유 적고 닫음 — 진입 skill 열 곳을 고치는 데 견줘 얻는 것이 없다 | 닫음 |
| 31-RC16 | #266 의 네 항목은 대상이 없어졌다 | 이슈 #266 | 이유 적고 닫음 — #403 · #453 | 닫음 |
| 31-RC26 | #267 의 네 항목은 이미 고쳐졌다 | 이슈 #267 | 이유 적고 닫음 — #346 · #452 · #474 · #500 | 닫음 |

## 라. 테스트와 검사 도구

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 36-RC19 | 가짜 codex 를 만들다 실패하면 실제 codex 를 부를 수 있다 | shared/tests/test_docreview_codex.sh:51–52 | 이유 적고 닫음 — `test_codex_review.py` 의 `setUp` 이 PATH 의 codex · hc 가 가짜인지 먼저 확인한다. PR #540 이 한 번 고쳤고, 고친 파일은 #557 이 지웠다 | 닫음 |
| 24-RC4 · 26-RC19 | 하한 44 인데 지금은 142곳이라 백 곳 가까이 사라져도 통과한다 | shared/tests/test_plugin_root_no_cwd_fallback.sh:507 | 고침 — 하한을 157 로, 축 2 하한 19 는 40 으로 | PR #576 |
| 24-RC5 | 루트 변수 이름 목록이 낡았다 | shared/tests/test_plugin_root_no_cwd_fallback.sh:85 | 고침 — 이름은 코드가 모으므로 머리말의 이름 목록을 뺀다. PR 이 안 쓰인다는 말은 틀렸다(reviewing-brief 에 14곳) | PR #576 |
| 26-RC18 | 같은 목록에 `PI` 가 없고 `commands` 글롭이 비었다 | shared/tests/test_plugin_root_no_cwd_fallback.sh:85 · 82 · 131 | 고침 — 위와 함께 `commands` 글롭을 지운다. `PI` 는 더하지 않는다 — 쓰던 곳이 #575 가 지운 project-init 뿐이다 | PR #576 |
| 24-RC1 | 부르는 곳이 없다고 적은 러너를 skill 둘이 부른다 | shared/tests/test_runner_disposition.sh:40 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 24-RC2 | 대상만 고치면 차등 테스트가 이 테스트를 고르지 않는다 | shared/tests/test_runner_disposition.sh:2 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 24-RC3 | 대상만 고치면 차등 테스트가 이 테스트들을 고르지 않는다 | shared/tests/test_nofollow_write.sh 등 | 고침 — `# guards:` 줄을 채운다 | PR #576 |
| 23-RC18 · 24-RC7 | 두 케이스를 변이 테스트만 부른다 | shared/tests/test_docreview_mutations.sh:296 · 415 | 고침 — test_docreview_state.sh 의 목록에 더한다 | PR #576 |
| 24-RC8 | 헬퍼를 쓰는 테스트가 다섯인데 셋만 본다 | shared/tests/test_presence_corpus_behavior.sh:29 | 고침 — 목록에 둘을 더하고 수를 뺀다 | PR #576 |
| 31-RC21 | SKILL.md 만 보고 references 는 보지 않는다 | shared/tests/test_cost_disclosure.sh:2 · 13 | 고침 — 훑는 글롭에 references 를 더한다 | PR #576 |
| 31-RC83 | 쓰지 않는 함수와 빠진 선언 | plugins/spec-distill/tests/test_state_dir_writes.sh:20 | 지움 — `sha_of` 를 지우고 `# guards:` 를 단다 | PR #576 |
| 21-RC4 | 지금은 쓰지 않는 옛 원장 자리를 원장이라며 확인한다 | plugins/spec-distill/tests/test_reviewing_brief_residue.sh:490 · 498 · 511 | 고침 — 라벨을 「옛 폴더의 파일」 로 | PR #576 |
| 21-RC18 | 지워진 옛 스크립트를 꺼내 돌리는 테스트 | plugins/spec-distill/tests/test_ledger_sweep.py:381–420 | 이유 적고 닫음 — 늘 같은 결과라는 이유가 틀렸다. 지금 코드의 모듈 셋(`state_path.py` · `legacy_names.py` · `gc_common.py`)을 함께 써서 그 코드가 바뀌면 실패할 수 있다 | 닫음 |
| 19-RC29 | 싣지 않는 seed 프로필의 사본으로 잰다 | plugins/spec-distill/tests/test_begin_round_snapshot.sh:21 | 이유 적고 닫음 — 제목 없는 문서용 재료라고 주석에 적혀 있다 | 닫음 |
| 22-RC13 | 없는 테스트를 형제로 가리킨다 | plugins/spec-distill/tests/test_reviewing_spec_residue.sh:10–16 | 이유 적고 닫음 — #557 이 그 머리말을 다시 쓰며 비교 글도 없앴다 | 닫음 |
| 31-RC77 | #487 이 적은 낡은 글 네 자리 | 절차서:23 · test_reviewing_spec_residue.sh:10 · plugins/spec-distill/scripts/seed_review_log.py:2 · plugins/quality-gates/tests/test_codex_gate_observation.sh:272 | 다른 에픽으로 — 첫째는 06-RC1 행의 몫이고, 둘째는 22-RC13 행에서 닫았다. 뒤의 둘은 정비 E6 | 넘김 |
| 23-RC1 | 쓰지 않는 재료 파일 | shared/tests/fixtures/adjudication/block_disposition_good.py | 지움 — 파일 하나 | PR #576 |
| 23-RC2 · 16-RC12 · 23-RC14 | 판정 소비자를 여섯이라 적었다(실제 경로 넷) | shared/tests/test_adjudication_consumed.sh:32 · tools/adjudication/check_consumed.py:12 · fixtures/adjudication/{run_consumed,consumed_partial}.py | 고침 — 수를 뺀다 | PR #576 |
| 23-RC3 · 16-RC13 | 앵커 수와 나눔이 옛 값이다 | shared/tests/test_adjudication_wiring.sh:26 | 고침 — 수를 뺀다 | PR #576 |
| 23-RC4 | 없는 CLAUDE.md 규정과 「헌장」 을 근거로 든다 | tools/adjudication/check_wiring.py:92 · 121 · 218 · 553 등 | 고침 — 출처를 떼고 이유만 | PR #576 |
| 23-RC5 · 23-RC6 · 16-RC11 | 옛 skill 이름과, 아홉 · 열로 갈린 면제 수 | tools/adjudication/check_wiring.py:27–35 · 155 · 228 · 236 · 357 | 고침 — 이름을 `spec-review` 로, 수를 뺀다 | PR #576 |
| 23-RC7 · 16-RC14 · 24-RC16 · 24-RC17 | 없는 `commands/` 폴더를 훑고 설명한다 | shared/tests/test_agent_input_slots.sh:14 · test_docreview_copy_set.sh:23 · test_dispatch_name_defined.sh:6 · tools/adjudication/check_names.py:4 | 고침 — 글롭과 설명을 지운다 | PR #576 |
| 23-RC8 | 없어진 호출 꼴로 이유를 설명한다 | shared/tests/test_agent_input_slots.sh:85–94 | 고침 — 예를 뺀다 | PR #576 |
| 23-RC9 · 16-RC9 | agent 수와 슬롯 수가 옛 값이다(지금 agent 14개) | tools/adjudication/check_slots.py:26 · 48–54 · 82 | 고침 — 수를 뺀다 | PR #576 |
| 23-RC10 | 면제가 낡아도 알리지 않는다 | tools/adjudication/check_slots.py:47 | 이유 적고 닫음 — 지금 셋은 모두 유효하다. 새 검사를 만들지 않는다 | 닫음 |
| 23-RC11 · 24-RC24 | 정답 파일 수가 옛 값이다(케이스 다섯 · 파일 스물) | shared/tests/docreview_fixture_corpus.sh:6 · test_docreview_golden.sh:5 | 고침 — 수를 뺀다 | PR #576 |
| 23-RC12 | 정답 스무 개를 쓰고 열이라 알린다 | shared/tests/fixtures/docreview/capture_finalize_golden.sh:92 | 고침 — 네 종류를 모두 센다 | PR #576 |
| 23-RC13 | 재료를 쓰는 테스트 목록이 빠졌다 | shared/tests/fixtures/docreview/cases.sh:20 | 고침 — 목록을 지운다 | PR #576 |
| 23-RC15 | 모든 셸 테스트가 이 헬퍼를 쓴다고 적었다(여덟은 따로 둔다). `.gitignore` 의 `lib/` 규칙 설명도 틀린 말이 된다 — E2 의 PR #539 가 그 규칙과 예외 줄을 바꾼다(E2 가 넘김) | shared/tests/assert.sh:2 · 9–11 | 고침 — 두 자리의 문장을 고친다 | PR #576 |
| 24-RC10 | 없는 파일과 절을 이유로 든다 | shared/tests/test_skill_reference_pointers.sh:8 | 고침 — `differential-test.md` 로 바꾼다 | PR #576 |
| 24-RC29 | 지나는 파일이 없는 갈래 | shared/tests/test_skill_reference_pointers.sh:294 | 지움 — 갈래와 글롭 | PR #576 |
| 24-RC14 · 36-RC17 | 줄 번호와 「오늘」 수가 어긋났다 | shared/tests/test_dispatch_disposition.sh:102 · 172 · 261 등 | 고침 — 제목 인용으로 바꾼다 | PR #576 |
| 24-RC15 | 훑는 자리에 `plugins/*/references/` 가 없다 | shared/tests/test_dispatch_disposition.sh:84 | 이유 적고 닫음 — 거기에 해당하는 호출이 0건이다 | 닫음 |
| 24-RC20 | 맞는 파일이 없는 글롭 | shared/tests/test_codex_runner_scratch_trap_order.sh:43 | 이유 적고 닫음 — 대상이 지워져 닫음 — #557 | 닫음 |
| 24-RC21 | 끝난 계획의 과제 번호로 설명한다 | shared/tests/test_assert_behavior.sh:109 | 고침 — 지금 쓰는 파일 이름으로. #528 뒤에 | PR #576 |
| 24-RC22 | 두 방향이라 적었지만 한 방향만 남았다 | shared/tests/test_copy_of_contract.sh:922 | 고침 — 문장을 고친다 | PR #576 |
| 24-RC23 · 24-RC25 | 프로필 · 슬롯 수가 틀렸다 | shared/tests/test_docreview_layer1_wiring.sh:4 · test_docreview_agents.sh:4 · 43 | 고침 — 수를 고친다 | PR #576 |
| 24-RC26 | 코퍼스를 도출한다면서 경로 여섯을 손으로 적었다 | shared/tests/test_docreview_agent_fields.sh:12 · 88 · 101 | 고침 — 머리말을 고친다. 그 단언은 화면 글 E10 도 바꾼다 | PR #576 |
| 24-RC28 · 26-RC23 | 없는 도구 `knee.py` 를 쓰라고 한다 | shared/tests/test_no_new_duplication.sh:48 · 244 | 고침 — 안내를 지운다. 훑는 범위는 넓히지 않는다 | PR #576 |
| 46-RC15 · 46-RC20 | 이름만 바뀐 사본과 쓰지 않는 import 꼴을 잡지 못한다 | shared/tests/test_copy_of_contract.sh:784 · 658 | 이유 적고 닫음 — 그 꼴의 파일이 없다. 새 검사를 만들지 않는다 | 닫음 |
| 새-4 | 컴퓨터가 바쁘면 codex 러너 테스트가 헛실패한다 — 러너를 2초 뒤에 무조건 중단시켜, 그 안에 가짜 codex 까지 가지 못하면 실패한다 | shared/tests/abort_trigger.sh:42 `run_until_aborted` | 이유 적고 닫음 — 시간으로 끊던 `abort_trigger.sh` 가 지워졌다. 새 테스트는 가짜 `hc` 가 불린 것을 본 뒤 신호를 보낸다 | 닫음 |

## 마. 그 밖의 도구

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 37-RC5 | 작업 폴더 뿌리가 `~/…` 나 상대경로여도 그대로 낸다 | shared/workspace/workspace.py `get_root` | 고침 — 절대경로가 아니면 사유와 함께 실패 | PR #540 |
| 37-RC9 | 지금 폴더를 못 읽으면 까닭 없이 빈 목록을 낸다 | shared/workspace/workspace.py:1010 | 이유 적고 닫음 — 다시 돌려 보니 이미 「뿌리: 알 수 없음 — fatal: Unable to read current working directory」 를 낸다 | 닫음 |
| 37-RC17 | 이 컴퓨터의 다른 claude 에 결과가 흔들리는 시험 | shared/tests/test_workspace.py:1187 | 고침 — 이웃 시험처럼 `fake_ps_path` 를 쓴다 | PR #576 |
| 37-RC18 | 주석과 약속 문서 세 문장이 코드와 다르다 | shared/workspace/workspace.py:661 · 827 · workspace-convention.md:57 | 고침 — 세 문장을 맞춘다 | PR #576 |
| 16-RC6 | 기준 커밋에 없던 SKILL.md 가 있으면 예외로 끝난다 | tools/plain-language/token_boundary.py:53 | 이유 적고 닫음 — 사용자가 2026-12-24 에 화면 글 로드맵 E7 에서 `tools/plain-language/` 를 폴더째 지우기로 했다 | 닫음 |
| 16-RC8 · 35-RC6 | 쓸모가 줄어든 측정 도구와 옛 기준 | tools/plain-language/README.md:7–8 | 다른 에픽으로 — 화면 글 로드맵 E7 이 측정 도구 정리를 맡았다 | 넘김 |
| 14-RC19 · 29-RC12 | 읽는 곳이 없는 옛 끄기 변수를 넘긴다 | tools/plugin-evals/run_evals.py:44 | 지움 — 정규식의 옛 꼴과 테스트 한 줄 | PR #576 |
| 41-RC14 | 공급자 변수 셋이 빠졌다 | tools/plugin-evals/run_evals.py:47 | 이유 적고 닫음 — PR #349 에서 사용자가 멈추기로 했다 | 닫음 |
| 02-RC18 | 배포에 필요한 것이 Python 하나라고 적었다 | pyproject.toml:4 | 고침 — 「개발용 설정. 의존은 각 `dependencies.md`」 로 | PR #576 |
