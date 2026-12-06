# 있는 테스트 정리 PR 6a — shared 나머지와 느린 테스트 둘 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 6a 판정 표(34행)대로 `shared/tests/` 의 열두 파일을 고친다 — 느린 둘(`test_copy_of_contract.sh` · `test_invocation_surface.sh`)과 `test_conducting_lock_targets.sh` 는 확인을 그대로 두고 판별 프로세스 · 준비만 바꾸고(셋째 줄), 겹치거나 지킬 것이 없는 확인 넷을 지우고(첫째 · 둘째 줄 — `docs/removed-tests.md` 에 한 줄씩), 문장 전체를 무는 핀을 뜻 낱말로 줄이고(넷째 줄), 고친 파일의 이력 주석을 덜어 낸다.

**Architecture:** 행마다 과제 하나(짝이 묶인 행은 함께)다. 구조를 고치는 행은 고치기 전 · 뒤 출력(✓/✗ 라벨 목록과 `Total`)이 같은 것으로 본다. 「보안처럼」 행은 고치기 전 커밋(옛)과 고친 커밋(새)의 git archive 사본에 같은 변이 넷을 걸어 ✗ 라벨 목록이 같은지 견주고 변이 없는 사본으로 양성 대조를 본다. 줄이는 행은 줄인 단언마다 「문장 전체를 지운 사본」 과 「조건 · 규칙 절반만 지운 사본」 에서 그 라벨이 ✗ 인지 본다. 지우는 행은 지우기 전에 받는 쪽이 같은 것을 잡는지 본다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · awk(macOS BWK) · python3 3.9 · git · bsdtar.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §2 · §4 대상 1 · 2 · 3 · 4 · 6 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr6a-final.md` — 머리의 「사용자 답」 · 「갈림의 끝」 · 「지휘자가 정한 것」 · 「지운 것 기록에 줄이 드는 행」 이 정해진 쪽이고, 아래 1 · 2 · 4절은 다시 읽은 담당자 B 의 글이다. B 가 「A 와 같음」 이라 적은 칸의 글은 같은 폴더 `table-pr6-a.md` 1 · 2 · 4절에 있다. 승인 줄은 설계문서 `## 지휘 기록` 끝 줄(842dc8786). 표의 행은 아래에서 파일 이름과 절로 부른다(예: 「copy_of_contract 1c 앵커」). 표의 줄 번호는 origin/main `24e1b9b4` 기준이고, 이 계획도 그 번호를 쓴다 — 과제 1 이 글 조각으로 다시 찾는다.

**표가 정한 것(바꾸지 않는다).** 고치지 않는 행: copy_of_contract 1c 설치본 대역 프로브 · 축 0 · 2 · 3 · 축-실행 감사 · :847 · :863 / invocation_surface 1부 · 2부 · 4부 / test_selection_bundle 나머지 / window_phrases 코퍼스 · 부재 / switch_tables 절 A · B2 · C · D · E · E2 · F / plain_language_block 옛 꼬리 부재 · 새 꼬리 / ask_recommendation 전체(⑤) / charter_citations QG_DESC 전체 일치(③) · 나머지 / cost_disclosure (가) / inline_python_isolated 전체. 「보안처럼」: copy_of_contract 1a · 1b 두 행 · 1c 앵커(B1 · B2). `docs/removed-tests.md:124` 는 고치지 않는다(받은 것 행). 지휘자: REC 둘째 문장은 plain_language_block 쪽에 문장 전체로 남기고 window_phrases :56 쪽을 낱말로 줄인다.

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 14 Step 9(PR 본문 재료 — 승인 표 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행) |
| AC6 | 과제 1 Step 4(고칠 자리가 표의 행뿐) · 과제 14 Step 4(바뀐 파일 대조) |
| AC7 | 과제 5 · 6(보안처럼 행의 변이 넷 + 양성 대조) · 과제 4(보안 확인의 준비만 바꿈 — 통과 수 · 단언 같음 · 빈 status) · 과제 7(지우기 전 B2 변이 넷 + 양성 대조) · 과제마다 남길 글자 대조(inline_python · switch_tables 보안 절 · ask_recommendation 은 바이트 그대로) |
| AC8 | 과제 7 · 8 · 9 · 10 의 기록 줄 R1–R4 · 과제 14 Step 10(PR 번호) |
| AC9 | 「해당 없음」 — 테스트 파일을 지우지 않는다. 과제 14 Step 4 가 `--diff-filter=D` 0 을 보인다 |
| AC10 | 과제 14 Step 3(§5 점검 · 테스트 다섯) · 과제마다 받는 쪽 돌리기 |
| AC11 | 과제 13 |
| AC12 · AC14 | 과제 14 Step 4(판 · 금지 파일) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 표 머리 「줄인 글자 확인 가운데 평가 「쓰는 조건」 넷에 드는 것: 이 PR 의 행에는 없다」. 과제 14 Step 9 에 그대로 적는다 |
| AC16 | 「해당 없음」 — 이 PR 이 고치는 파일 가운데 §4 의 5 에 든 것이 없다(표 B 「A 표에 없는 행」 대상 5). 과제 4 의 되돌림 가드가 작업 트리에 쓰지 않음을 지킨다 · 리뷰가 확인한다 |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수 · 남는 확인)를 바꾸는 것이다.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ | `test_dispatch_disposition.sh:292` 주석 | 「(test_copy_of_contract.sh:916-919 의 형태)」 를 「(test_copy_of_contract.sh 의 「형제-∀ 도출: import-only 정본이 0건」 하한과 같은 꼴)」 로 고친다 — 주석만 · 열두 파일 밖의 열셋째 파일 | 표 「이력 주석 · :60」 행 · 표 A 같은 행의 기대는 곳(「같은 폴더라 이 PR 에서 내용 인용으로 고칠 수 있다」) · 과제 글 8 | 고치지 않음 |
| K2 ✎ | invocation_surface 3부 되돌림 | `reset_cl` 함수 하나: `$CL` 이 비지 않고 `$TMP/` 아래이며 `$ROOT` 와 다를 때만 `git -C "$CL" checkout -q -- . && git -C "$CL" clean -fdq` 를 돌고, 뒤 `git -C "$CL" status --porcelain` 이 비지 않으면 `no`(비면 출력 없음). 마지막 변이 뒤 4부 앞에 `assert_eq "$(git -C "$CL" status --porcelain)" "" "3부 끝: 사본이 HEAD 와 같다 — 4부가 이 사본을 읽는다"` 하나를 더한다 → 통과 수는 옛 + 1 | `git -C ""` 는 cwd(작업 트리)를 되돌리고 지운다 · 중간 찌꺼기는 다음 `expect_red` 를 조용히 통과시킨다(H 의 `commands/` 가 남아도 I 는 rc 1) | 변이마다 ok 단언(+9) |
| K3 ✎ | copy_of_contract 1a 캐시 | 모든 링크 정본 basename 을 한 번에 grep 한 결과를 임시 파일(`lock_tmp_add` 로 지움)에 두고, `prose_consumers` 는 **cwd 의 `pwd -P` 가 `$ROOT` 의 `pwd -P` 와 같고 basename 이 캐시를 지은 집합에 들 때만** 그 파일을 읽는다. 그 밖(:558 프로브 · :565 `doc-critic.md`)은 지금 길 그대로 | 표 B2 의 조건 둘 | cwd 키 캐시 |
| K4 | 보안처럼 행의 판정 | 고친 행이 확인을 바꾸지 않으므로 기대는 「옛 · 새 사본의 `.fails.norm` 이 바이트로 같다」 + 「변이마다 옛에 ✗ 하나 이상」(없으면 그 변이는 무효 — 자리를 바꾼다). 변이 자리는 과제 5 · 6 이 정한다 | `docs/testing.md` 「망가뜨려 보기」 의 「RED 를 보인다」 를 옛 · 새 등호로 세게 읽음 | 「옛 ✗ ⇒ 새 ✗」 만 |
| K5 ✎ | 줄이는 꼴(넷째 줄) | 단언 하나는 단언 하나 · 라벨도 그대로(window_phrases 의 `has` 처럼 라벨이 리터럴로 만들어지는 자리만 함께 바뀐다). 한 단언이 문장 여럿을 물던 자리(plain_language_block REC · NEW)는 같은 파일에 `once_all <파일> <낱말>…`(낱말마다 `grep -cF` = 1 이 아닌 것을 한 줄에 하나 낸다)을 두고 `assert_eq "$(once_all …)" "" <옛 라벨>` 로 쓴다 | 수 · 라벨이 그대로여야 고치기 전 · 뒤 대조가 선다 · 낱말 수만큼 단언을 늘리면 표에 없는 확인이 생긴다 | 낱말마다 단언 |
| K6 ✎ | 낱말 고르기 | 새 낱말은 (1) 옛 문장 안에 있고 (2) 대상 파일에서 정확히 한 번이고 (3) 옛 문장의 **조건 · 규칙 절마다** 그 절의 조각을 하나 이상 싣는다(이유 · 설명 · 예시 절은 떨어뜨려도 된다). 셋을 함께 만족하는 낱말이 없으면 옛 리터럴을 그대로 두고 그 줄 끝에 `# Ruling: 옛 문장 그대로 — <절> 을 다른 테스트가 물지 않는다` 를 달고 `$W/rulings.md` 에 적는다 | 과제 글 6 — 앞 조각 4b-2 의 교훈(절반 낙하) | — |
| K7 ✎ | 줄인 단언의 물기 대조 | `cut.sh`(과제 2): 줄인 단언마다 「전체」(옛 문장을 지운 사본)와 「절반」(조건 · 규칙 절 하나씩만 지운 사본) 줄을 적고, 줄마다 그 라벨이 ✗ 인지 본다. 한 절뿐인 문장은 「절반 — 해당 없음(한 절)」 | 줄 통째 삭제는 한 문장 안 절반 낙하를 못 본다(과제 글 6). plain-language.md 는 한 줄에 문장이 여럿이라 줄 삭제가 「함께 짐」 으로 흐려진다 — 그래서 조각 삭제로 | 줄 삭제 |
| K8 ✎ | cost_disclosure 창 찾기 | `win` 의 시작 · 끝 머리를 줄 맨 앞 ERE 로 바꾼다(`$0 ~ s` · `$0 ~ e`, 머리는 `^` 로 시작) — 시작: `^### [0-9]+\. 규모 공시` · `^[0-9]+\. \*\*범위 고르기 · 규모 공시` · `^### E[0-9]+ — 범위 고르기 · 규모 공시`, 끝: `^##` · `^[0-9]+\. \*\*실행 디렉토리\*\*` · `^##`. COST 는 `grep -E '^- \*\*[^*]*`cost_class`[^*]*\*\*'`. 라벨의 걸음 번호(「### 4.」 · 「step 2」 · 「step 3」 · 「E3」)를 뺀다. 머리 :6 과 절 머리 :118 의 「kill switch」 를 덜어 「루프 상한은 남는다」 로 | 표 「(나) · 규칙 · RC14 의 찾는 꼴」 행의 예시 꼴 · 끝 머리 「3. **실행 디렉토리**」 도 걸음 번호다(04df40999 가 함께 고쳤다) · 라벨에 번호를 남기면 거짓 인용 | 끝 머리 그대로 |
| K9 | 받는 쪽 고르기 | 과제 경계마다 `bash shared/test-selection/compute-test-scope-candidates.sh --topic <그 과제의 앞 커밋> HEAD` 가 낸 테스트(그 과제가 고친 파일을 `# guards:` · 이름으로 잡는 것) ∪ `git grep -l -F <고친 파일 basename> -- 'plugins/*/tests/*' 'shared/tests/*'` 을 돈다 | 과제 글 8 「바꾼 파일을 코퍼스로 읽는 락까지」 · 있는 것 먼저(qg 차등 테스트의 후보 바닥) | 손 목록 |
| K10 | 시간 재기 대상 | 고치는 테스트 파일 열(열두 가운데 ask_recommendation · inline_python_isolated 를 뺌 · dispatch_disposition 은 주석만이라 뺌) | AC14(설계) · 「대상 파일만」 | 열둘 |
| K11 | 미룸 행 | 설계 `## 미룸` 의 「E4 PR 6」 행 셋 가운데 :279(copy_of_contract 층④ 몫)와 :281(COMP_BASELINE)은 이 PR 이 끝내므로 과제 14 Step 7 에서 지운다. :270(cases.sh `dmc`)은 docreview 묶음(PR 6b)의 폴더라 두고 PR 본문에 「PR 6b 몫」 으로 적는다 | 앞 조각들의 「끝낸 미룸 행 지움」 선례 · :270 의 파일은 이 PR 의 열두 밖 | :270 도 여기서 |
| K12 | 계측기 | 앞 조각 구현 폴더(`files/tmp/e4-impl-sd-b2/e4-pr4b2/`)의 `time.sh` · `mut.py` · `keep.py` 를 `$W/` 로 복사해 쓰고, `mut.py` 에 편집 꼴 셋(`delete` · `create` · `symlink`)과 `"stage": true`(편집 뒤 사본에서 `git add -A`)를 더한다 | copy_of_contract 의 1c 앵커 · 1b 후보는 `git ls-files`(인덱스)를 읽어 미추적 파일을 못 본다 — 더한 파일은 인덱스에 올려야 변이가 닿는다 | 새로 씀 |
| K13 ✎ | copy_of_contract 1b 스캔 | 셸 루프에서 `[ -f ] && [ -r ]` 로 거른 목록을 awk 한 번에 넘기고(`xargs` · 오류는 `2>/dev/null`), awk 는 파일마다 `FNR <= HEAD_WINDOW` 안의 **첫** 일치만 `파일<TAB>줄번호<TAB>줄` 로 낸다. 정규식은 `ENVIRON` 으로 넘긴다(`-v` 는 역슬래시를 푼다). 잡힌 줄만 지금 셸 본문(부수 조건 ①–③ · 바이트 비교)을 돈다. 후보 판별은 `SHARED_BASENAMES` 를 awk 가 `ENVIRON` 으로 한 번 읽어 `plugins/` 줄 가운데 basename 이 집합에 든 것만 낸 목록을 돈다 | 표 「1b 스캔」 조건(읽지 못하는 파일 · 미추적이 조용히 넘어가고 첫 일치만) · BWK awk 는 열지 못한 파일에서 멈출 수 있다 · `-v` 에 개행을 넣지 않는다 | 파일마다 awk |
| K14 ✎ | 기록 줄 문안 | R1–R4(아래 「지운 것 기록 줄」) | 표 머리 「지운 것 기록에 줄이 드는 행」 · `docs/testing.md` 기록 규칙 | — |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 고치는 파일은 아래 「파일 표」 뿐이다. 「다섯째(둠)」 행은 고치지 않는다. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **구조를 고치는 행(셋째 줄)은 확인을 바꾸지 않는다.** 단언의 수 · 꼴 · 라벨 · 기대값을 두고 판별 프로세스 · 준비만 바꾼다. 같은 결과의 기준: `bash <파일>` 출력의 `^  [✓✗] ` 줄 목록과 `Total` 줄이 고치기 전과 같다(임시 경로 · 해시는 `mut.py` 의 `.fails.norm` 규칙으로 가린 뒤). 다르면 그 과제를 멈추고 다른 줄을 보고한다(K2 의 더한 라벨 하나만 예외).
- **보안처럼 행 · 보안 확인을 옮기거나 고치는 행**은 변이 넷(삭제 · 추가 · 반전 · 형태)과 양성 대조를 구현 보고에 싣는다(`docs/testing.md` 「망가뜨려 보기」). 사본은 `mut.py` 가 git archive 로 뜬다 — 작업 트리를 고치지 않는다. 변이 전에 커밋해 둔다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`.
- **줄이는 행(넷째 줄)** 은 K5 · K6 · K7 을 따른다. 줄이기는 기록 줄을 남기지 않는다(`docs/testing.md` — 「확인을 옮긴 합치기와 줄이기는 남기지 않는다」). 「없어야 한다」 단언과 그 양성 짝은 짝째 남긴다. 표의 「잃는 확인: 없음」 이 틀린 줄을 만나면 확인을 잃는 쪽으로 가지 않는다 — 옛 글자 그대로 두고 `# Ruling:` 을 달아 `$W/rulings.md` 에 적는다(그 목록은 리더가 PR 때 사용자에게 보인다).
- **남길 글자는 바이트 그대로.** 과제마다 `$W/keep-<과제>.txt` 에 글 조각을 적고 `keep.py <앞 커밋> HEAD <파일> <조각…>` 로 본다: `# guards:` 줄 · `--emit-scanned` 블록 · 다섯째(둠) 행의 단언 줄 · 다른 테스트가 읽는 줄.
- **지운 것 기록(설계 §7).** R1–R4 만 `docs/removed-tests.md` `## 항목` 끝에 한 줄씩. 꼴은 그 파일 머리. 날은 지운 커밋의 날, PR 번호는 PR 을 연 뒤 같은 PR 의 다음 커밋에서 채운다(과제 14 Step 10).
- 새 파일을 만들지 않는다(셸 테스트를 새로 만들게 되면 `git ls-files -s` 로 100755 를 확인한다 — 과제 글 9). 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 100755 그대로.
- 판을 올리지 않는다 — 바뀌는 파일이 `shared/tests/` · `docs/` 뿐이어야 한다. `plugin.json` · `CHANGELOG.md` · `README.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `docs/testing.md` · `CLAUDE.md` · 제품 파일(`plugins/*/scripts|agents|skills|references/*` · `shared/` 의 `tests/` 밖) · `shared/tests/fixtures/ask-sites.tsv` 를 바꾸지 않는다 — 변이는 사본에서만.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}`. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh 다 — 파이프 종료 코드는 `bash -c` 안에서 잡는다. 복합 셸 명령은 `$W/` 의 스크립트 파일로 써서 `bash <파일>` 로 돈다. python 은 `encoding="utf-8"`. git 경로 꼴은 `'shared/tests/*'` 다.
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일과 받는 쪽(K9)만 돈다. AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-6a --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`(지휘자가 다른 잠금 명령 · 주인 이름을 주면 그것). 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 줄과 경로를 그대로 싣는다.
- git: 커밋은 pathspec 으로만(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(shared): …` · `docs: …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>`. 금지: `git stash` · `git checkout --`(작업 트리) · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · 기계 상태(machine.md)의 확인한 끝 절과 상태 브랜치 쓰기.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-6a`)다. 기준값 · 보고 · 사본은 `W=$TMPDIR/e4-pr6a/` 에 둔다.
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus 다. 재기만 하는 걸음(과제 2)은 Sonnet 을 허락한다. 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 정한 낱말 규칙(K6) · 계획이 정한 변이(과제 5 · 6 · 7) · 계획이 쓴 코드 꼴(K2 · K3 · K13)」 을 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **되돌림이 작업 트리를 친다.** invocation_surface 3부의 `git -C "$CL" checkout -- . && clean -fdq` 에서 `$CL` 이 비거나 `$ROOT` 이면 이 worktree 의 고친 파일과 미추적 파일이 사라진다. K2 의 가드가 막고, 과제 4 Step 4 가 가드를 지운 사본이 아니라 `CL=` 빈 값 사본에서 `reset_cl` 이 아무것도 지우지 않고 `no` 를 내는지 본다.
2. **캐시가 프로브를 공허하게 만든다.** 1a 캐시가 cwd 를 보지 않으면 :558 프로브가 본 레포 결과를 읽고, 정본 22 밖의 `doc-critic.md`(:565)에 빈 답을 낸다. 녹색 실행이 둘을 이미 재고(프로브 기대 「c d 」 · 양성 짝), 과제 6 의 변이 하나가 :565 쪽을 친다.
3. **awk 스캔이 조용히 줄인다.** 1b 스캔을 awk 로 바꾸면 열지 못한 파일에서 awk 가 멈추거나, 둘째 마커를 잡거나, 정규식이 `-v` 로 망가져 사본 수가 준다. 고치기 전 · 뒤 라벨 목록(사본 · 후보 수가 라벨에 든다)이 같고, 과제 5 의 「마커를 머리 창 밖으로」 변이가 옛 · 새 같은 ✗ 를 낸다.
4. **헤더로 채워지거나 절반을 떨어뜨린 낱말.** 줄인 낱말이 다른 문장 · 머리 · 라벨로 만족되거나 조건 · 규칙 절을 빠뜨리면 옛 문장이나 그 절을 지워도 통과한다. K7 의 「전체」 · 「절반」 줄이 줄인 단언마다 잰다. cost_disclosure 는 시작 머리를 지운 사본에서 rc 단언이 ✗ 여야 한다(본문 줄 「규모 공시」 에서 창이 시작하면 통과해 버린다).
5. **사본 짓기가 다른 트리를 낸다 · 링크 꼴 TMPDIR.** conducting_lock_targets 의 tar 사본이 작업 트리의 고친 파일을 빠뜨리거나 링크 · 실행 비트를 바꾸면 변이 대조가 다른 것을 잰다. 과제 3 이 cp 사본과 `diff -r` · 실행 비트 수 · 링크 0 을 견준다. 마무리에서 고친 파일을 기본 TMPDIR(`getconf DARWIN_USER_TEMP_DIR` — `/var` 링크 꼴)로 한 바퀴 돈다.

---

## 파일 표

`shared/tests/` 기준(다른 폴더는 레포 기준).

| 파일 | 맡는 일 | 과제 |
|---|---|---|
| `test_conducting_lock_targets.sh` | 사본 짓기(:49) — 셋째 | 3 |
| `test_invocation_surface.sh` | 3부 한 사본 · 되돌림 — 셋째 | 4 |
| `test_copy_of_contract.sh` | 1c 앵커 · 1b 후보 · 1b 스캔 — 셋째(보안처럼) | 5 |
| `test_copy_of_contract.sh` | 1a 산문 도출 캐시 — 셋째(보안처럼) | 6 |
| `test_switch_tables.sh` | 절 B 의 수 세기 넷 지움(두 표 상태 대조는 남김 — 사용자 답) · 머리 :4 — 둘째 | 7 |
| `test_test_selection_bundle.sh` | :27–38 지움 · 머리 :3 — 첫째(B7) | 8 |
| `test_charter_citations.sh` | :274–277 지움 — 둘째 · `# guards:` · `--emit-scanned` 에 `docs/testing.md`(②) | 9 |
| `test_plain_language_block.sh` | EXA 지움 — 첫째 · 정본 문장 핀 — 넷째 | 10 |
| `test_window_phrases.sh` | 양의 짝 18 — 넷째 | 11 |
| `test_cost_disclosure.sh` | (나) · 규칙 · RC14 의 찾는 꼴 — 넷째 · 머리 :6 · :118 | 12 |
| `test_copy_of_contract.sh` · `test_adjudication_wiring.sh`(⑧ :330–414) · `test_dispatch_disposition.sh`(:292 — K1) · 과제 3–12 가 고친 파일 | 이력 주석 · :60 「열셋」 | 13 |
| `docs/removed-tests.md` | R1–R4 · PR 번호 | 7 · 8 · 9 · 10 · 14 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 합침 충돌 · `## 미룸`(K11 · 리뷰 후속) | 1 · 14 |

고치지 않고 돌리기만 하는 표의 파일: `test_ask_recommendation.sh` · `test_inline_python_isolated.sh`.

## 지운 것 기록 줄 (R1–R4)

| # | 과제 | 테스트 · 케이스 | 지키던 것 | 판정 | 지금 지키는 것 |
|---|---|---|---|---|---|
| R1 | 7 | `shared/tests/test_switch_tables.sh` · 절 B 의 수 세기 넷(합계 · 남음 · 은퇴 예정 · 은퇴) | 끄기 변수 표 넷의 행 첫 이름 합계 27 · 남음 7 · 은퇴 예정 0 · 은퇴 20 | 둘째 줄(같은 것을 다른 테스트가 지킨다) | `shared/tests/test_switch_tables.sh`(절 B2 — 플러그인 · 행 첫 이름 → 상태의 기대값 등호라 수가 따라 나온다. 두 표에 실린 이름의 상태가 같은지는 절 B 가 그대로 문다) |
| R2 | 10 | `shared/tests/test_plain_language_block.sh` · 예시 줄 EXA(:19 · :22) | 쉬운 말 정본에 「얻음 · 내줌」 예시 줄이 글자 그대로 있다 | 첫째 줄(지키는 것을 댈 수 없다) | 없음 — 받아들임 |
| R3 | 9 | `shared/tests/test_charter_citations.sh` · marketplace · plugin.json qg 설명 등호(:274–277) | marketplace.json 과 qg plugin.json 의 소개 문구가 같다 | 둘째 줄(같은 것을 다른 테스트가 지킨다) | `shared/tests/test_plugin_description_parity.sh`(앞뒤 빈칸을 잘라 견준다) · 앞뒤 빈칸만 다른 경우는 없음 — 받아들임(승인 표가 적은 차이) |
| R4 | 8 | `shared/tests/test_test_selection_bundle.sh` · 이동 전후 blob 대조(:27–38) | 공유본을 처음 더한 커밋에서 테스트 실행 넷이 이동 전 qg 스크립트와 바이트가 같았다 | 첫째 줄(지키는 것을 댈 수 없다) | 없음 — 받아들임 |

---

### Task 1: 관문 · main 합침 · 다시 확인

**Model:** Opus(합침 충돌 풀이 · 근거 자리 다시 읽기).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` · `docs/removed-tests.md`(충돌만)

- [ ] **Step 1: 브랜치 맞추기** — `git fetch -q origin` · `git status -sb`. `origin/feature/test-prune-shared` 가 앞서 있으면 `git merge --ff-only origin/feature/test-prune-shared`(ff 가 안 되면 멈추고 보고).
- [ ] **Step 2: 기본 브랜치 합침** — `git merge --no-edit origin/main`. 충돌이 설계문서 `## 지휘 기록` 끝이나 `docs/removed-tests.md` 끝이면 main 줄을 글자 · 차례 그대로 먼저 두고 이 브랜치 줄을 뒤에 남긴다(설계문서의 미룸 표 · `## 판정` · `## 구현 대조 — ` 절이 함께 충돌하면 앞 조각들의 `merge-order-notes.md` 풀이 — 미룸 표는 한 표에 먼저 머지된 쪽 행이 위 · `## 판정` 하나 · 계획마다 `## 구현 대조` 한 절). 그 밖의 충돌이면 멈추고 보고한다. 확인: `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 판정$'` ≤ 1 · `git diff origin/main -- docs/removed-tests.md` 가 비었다(이 PR 의 줄은 아직 없다) · 표 승인 줄(「표 승인 · 2026-12-05 · PR 6 셋으로 나눔 …」 — 842dc8786 이 더한 줄)이 `## 지휘 기록` 에 하나다.
- [ ] **Step 3: 열린 PR** — `gh pr list --state open --json number,headRefName` 의 PR 마다 `gh pr diff <번호> --name-only` 를 `$W/open-prs.txt` 에 모은다. (가) 파일 표의 `shared/tests/` 열두 파일과 `test_dispatch_disposition.sh` 를 고치는 PR — 있으면 멈추고 보고. (나) 줄이는 과제가 읽는 문서(`shared/style/plain-language.md` · 과제 11 의 열 문서 · 과제 12 의 SKILL 셋 · `CLAUDE.md` · 철학 문서)와 과제 7 · 9 가 읽는 `plugins/*/switches.md` · `.claude-plugin/marketplace.json` · `plugins/*/.claude-plugin/plugin.json` 을 고치는 PR — 목록으로 `$W/open-prs.md` 에 적고, 과제 10–12 가 낱말을 고를 때 그 PR 의 diff 에서 그 낱말이 남는지 본다(지우면 그 PR 에 남는 낱말로 고른다). (다) `shared/tests/fixtures/ask-sites.tsv` 를 고치는 PR(#367 · #374 · 계획 쓸 때 #383 도)은 이 PR 이 그 파일을 고치지 않으니 목록에만.
- [ ] **Step 4: 근거 자리를 글 조각으로 다시 찾는다(AC6)** — 표가 근거로 든 자리를 지금 HEAD 에서 조각으로 찾아 `$W/anchors.tsv`(행 · 표의 번호 · 지금 번호 · 같은 글인가)에 적는다. 조각: copy_of_contract `[ "$(basename -- "$pp")" = "$sb" ]` · `cb="$(basename -- "$cand")"` · `line="$(head -"$HEAD_WINDOW" -- "$f"` · `prose_consumers() {` · `pb_got="$(cd "$PB_REPO" && prose_consumers` · `prose_consumers doc-critic.md` · `같은 파일의 다른 \`ls-files\` 호출 열셋` / invocation_surface `real() {` · `cp -R "$CL"` · `claude plugin validate --strict --json "$CL/plugins/$p"` / conducting_lock_targets `cp "$p" "$MT/$p"` / switch_tables `note "B. counts"` · `note "B2. names_pinned"` / test_selection_bundle `# 이동이 바이트를 바꾸지 않았는지` / charter `if mk_desc == pj_desc:` · `# guards:` / plain_language_block `EXA=` · `REC=` · `NEW=` / window_phrases `has shared/style/plain-language.md` / cost_disclosure `W_EC="$(win` · `COST="$(grep -F` · `# ── RC14` / adjudication_wiring `COMP_BASELINE=40` / dispatch_disposition `test_copy_of_contract.sh:916-919`. 이어서 표의 「기대는 곳」 근거를 본다: `docs/removed-tests.md` 에 test_selection_bundle 실행 비트를 「지금 지키는 것」 으로 대는 줄(표의 :98) · switch_tables 절 E2 를 대는 줄 둘(:13 · :14) · `docs/removed-tests.md:124` · `test_plugin_description_parity.sh` 의 플러그인 도출 · 소개 문구 등호 · 중복 이름 RED · `test_guards_coverage_bidirectional.sh` 의 방향 A · B · `test_no_new_duplication.sh` 머리(동일성을 copy_of_contract 에 맡김) · `docs/testing.md:77` · 철학 문서 :64 · `plugins/spec-distill/README.md:423` · `CLAUDE.md:78` 이 부르는 이름. 줄 번호만 옮긴 것은 적고 넘어간다. **글이 달라져 행의 판정이나 「고치면 잃는 확인」 이 서지 않는 자리가 있으면 그 행을 고치기 전에 멈추고 보고한다.**
- [ ] **Step 5: 합침 확인** — `git diff origin/main --stat` 이 설계문서(승인 줄)와 이 계획 파일뿐이다. 합침 커밋이 생겼으면 push 하지 않고 다음 과제로(과제 14 Step 5 에서 함께 push).

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기 꼴은 계획이 정한다).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `$W/B0` — 이 과제 시작 HEAD.
  - `$W/targets.txt` — K10 의 열 파일. `$W/table-files.txt` — 열두 파일(돌리기 대조용).
  - `$W/time.sh <목록> <결과 tsv>` · `$W/keep.py <커밋 A> <커밋 B> <파일> <조각…>` — 앞 조각 폴더에서 복사(K12).
  - `$W/mut.py <spec.json>` — 복사 뒤 확장(K12): edits 의 꼴 `{"file": rel, "old": s, "new": s, "nth"?: n}`(지금) · `{"file": rel, "delete": true}` · `{"file": rel, "create": s}` · `{"file": rel, "symlink": target}` · spec 의 `"stage": true` 면 편집 뒤 사본에서 `git add -A`. 출력은 지금처럼 `$W/m/<name>.out` · `.fails` · `.fails.norm` · `.rc`.
  - `$W/labels.sh <파일> <결과>` — `bash <파일>`(python 은 `python3 -m unittest -v`) 출력에서 `^  [✓✗] ` 줄 전부와 `Total` 줄을 `mut.py` 의 `.fails.norm` 규칙으로 가려 낸다.
  - `$W/cut.sh <tsv> <커밋> <명령…>` — tsv 칸: 라벨(그 단언의 ✓ 라벨 앞부분) · 대상 파일(레포 상대) · 지울 조각 · 종류(`전체` | `절반`). 줄마다 `mut.py` 로 그 커밋 사본에서 대상 파일의 조각을 빈 글로 바꾸고(정확히 한 번이 아니면 「무효 — 자리 N개」) 명령을 돌려, `.fails` 에 그 라벨이 있으면 「물림」, 없고 다른 ✗ 가 있으면 「함께 짐 — <✗ 라벨>」, ✗ 가 없으면 「안 물림」 을 `<tsv>.cut` 에 낸다.
  - `$W/before/<이름>.labels` · `$W/before-times.tsv`.

- [ ] **Step 1: 계측기** — 위 Interfaces 대로 복사 · 확장 · 작성한다.
- [ ] **Step 2: 계측기 확인(양성 · 음성 대조)** — (가) `cut.sh` 한 줄: 라벨 `AC1: 정본 3행에 추천` · 대상 `shared/style/plain-language.md` · 조각 `옮긴 질문의 선택지 순서와 설명, ` · 종류 `절반`, 명령 `bash shared/tests/test_plain_language_block.sh` → 「물림」(지금은 문장 전체를 물기 때문). (나) 같은 줄의 조각을 없는 글자로 → 「무효 — 자리 0개」. (다) `mut.py` 의 `delete` 로 `shared/test-selection/README.md` 를 지운 사본에서 `bash shared/tests/test_test_selection_bundle.sh` → `.fails` 에 「소비자 규칙: 묶음 전체를 링크한다」 라벨. (라) `create` + `"stage": true` 로 `plugins/x/scripts/new.py` 를 더한 사본에서 `git -C "$W/m/<name>" ls-files plugins/x/scripts/new.py` 가 그 경로를 낸다. (마) `keep.py "$B0" "$B0" shared/tests/test_charter_citations.sh 'QG_DESC = ('` → rc 0. 하나라도 다르면 계측기를 고친다.
- [ ] **Step 3: 기준값** — `git rev-parse HEAD > $W/B0`. `table-files.txt` 와 `test_dispatch_disposition.sh` 를 `labels.sh` 로 돌려 `$W/before/` 에. 받는 쪽 기준값: `test_no_new_duplication.sh` · `test_plugin_description_parity.sh` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `test_presence_corpus_behavior.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `test_plain_gate_templates.sh`(spec-distill) · `test_repo_literals.sh`(spec-distill) · `test_skill_reference_pointers.sh` 를 돌려 rc 와 `Total` 을 `$W/receivers-before.tsv` 에. 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다).
- [ ] **Step 4: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`.

### Task 3: conducting_lock_targets — 사본 짓기를 tar 한 번으로

**Model:** Opus.

**Files:** Modify `shared/tests/test_conducting_lock_targets.sh:49`

- [ ] **Step 1: 두 길이 같은 트리를 낸다(표의 조건)** — `$W/tree-check.sh`: `git clone -q --no-local <이 worktree> "$W/tc-src"` 로 뜬 사본에서 추적 파일 하나의 끝에 한 줄을 더해(작업 트리만 고친 상태) 그 사본을 cwd 로 같은 `git ls-files -z` 목록(링크 뺌)을 (a) 지금 cp 루프 (b) `tar --null -T - -cf - | tar -xf - -C` 로 `$W/tc-cp` · `$W/tc-tar` 에 짓는다. 기대: `diff -r` 이 비고, (b) 에 더한 한 줄이 있고, 보통 파일 수 · 실행 비트가 선 파일 목록이 같고, 링크 0 · `._` 꼴 0. 다르면 tar 꼴을 고친다.
- [ ] **Step 2: 고친다** — :49 를 `( cd "$ROOT" && git ls-files -z | while IFS= read -r -d '' p; do [ -L "$p" ] || printf '%s\0' "$p"; done | tar --null -T - -cf - ) | tar -xf - -C "$MT"` 꼴로. :50(`git init` · `add -A`)은 그대로. 머리에 이 꼴의 까닭을 쓰지 않는다(이력 주석).
- [ ] **Step 3: 같은 결과** — `labels.sh` 가 `before` 와 같다. 기본 TMPDIR(`TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"`)로 한 번 더 돌아 실패 0(「임시 폴더 경로에 링크가 끼어도」 단언). 받는 쪽(K9 — `test_ask_recommendation.sh` · `test_plain_gate_templates.sh` · `test_repo_literals.sh` · `test_skill_reference_pointers.sh` 가 든다) 실패 0. `keep.py "$B0" HEAD` 로 `# guards:` · `LOCKS=` · 변이 대조 단언 줄이 그대로.
- [ ] **Step 4: 커밋** — `test(shared): conducting_lock_targets 의 사본을 tar 한 번으로 짓는다` → `B3`.

### Task 4: invocation_surface 3부 — 한 사본에서 변이 · 되돌림

**Model:** Opus(작업 트리를 칠 수 있는 되돌림).

**Files:** Modify `shared/tests/test_invocation_surface.sh:257-284`(3부)

**Interfaces:**
- Produces: 함수 `reset_cl`(인자 없음 — `$CL` · `$TMP` · `$ROOT` 를 읽는다 · K2), 3부 끝 단언 라벨 `3부 끝: 사본이 HEAD 와 같다 — 4부가 이 사본을 읽는다`.

- [ ] **Step 1: 고친다** — `real <name>` 을 없애고, 변이 아홉(c · d · f · g · h · i · si · pm · n)을 `$CL` 에 차례로 넣는다: 변이 → `expect_red "$CL" …`(n 은 `expect_green`) → `reset_cl`. 편집 자리 경로는 `$TMP/r-<name>/…` 에서 `$CL/…` 로. 마지막 변이(n — 미추적 `n.py`) 뒤에도 `reset_cl`. 그 뒤 4부 앞에 K2 의 `assert_eq` 하나. `reset_cl` 의 가드: `case "$CL" in "$TMP"/*) ;; *) no "…"; return 1 ;; esac` · `[ -n "$CL" ] && [ "$CL" != "$ROOT" ]` — 가드에 걸리면 git 을 부르지 않는다.
- [ ] **Step 2: 같은 결과** — `labels.sh` 가 `before` 와 같고 K2 의 라벨 하나만 더 있다(✓). D · F 의 단언 이름(`실제 D 추가: …` · `실제 F 반전: …`)과 통과 수가 그대로(AC7 — 보안 확인의 준비만 바뀜). `claude` 가 PATH 에 있으면 4부 셋이 ✓, 없으면 SKIPPED 줄이 고치기 전과 같다.
- [ ] **Step 3: 커밋** — `test(shared): invocation_surface 3부가 한 사본에서 변이하고 되돌린다` → `B4`.
- [ ] **Step 4: 새 확인의 실패를 한 번 본다(`docs/testing.md` 「그 밖에 새로 쓰거나 고친 확인」)** — `mut.py` 사본 셋(커밋 `B4`): (가) `reset_cl` 의 `clean -fdq` 를 지운 사본 → h 의 `commands/` 가 남아 n 의 음성 대조나 3부 끝 단언이 ✗. (나) 마지막 `reset_cl` 호출 하나를 지운 사본 → 3부 끝 단언 ✗. (다) 첫 `reset_cl` 호출 바로 앞에 `CL=""` 를 넣은 사본 → 가드의 `no` 가 나오고, 돌린 뒤 사본의 `git status --porcelain` 에 그 편집(테스트 파일 `M`)이 남아 있다(가드가 없으면 cwd 인 사본 루트를 `checkout -- .` 해 편집이 사라진다). 셋 다 기대대로가 아니면 고친다. 결과를 구현 보고에.

### Task 5: copy_of_contract — 1c 앵커 · 1b 후보 · 1b 스캔(보안처럼)

**Model:** Opus.

**Files:** Modify `shared/tests/test_copy_of_contract.sh:597-642,697-712,942-964`

- [ ] **Step 1: 1c 앵커** — :945 `sb="$(basename -- "$sp")"` → `sb="${sp##*/}"`, :949 `[ "$(basename -- "$pp")" = "$sb" ]` → `[ "${pp##*/}" = "$sb" ]`. 그 밖은 그대로.
- [ ] **Step 2: 1b 후보** — K13 후반: 후보 목록을 awk 한 번으로 낸 뒤 지금 루프 몸통(`[ -L ]` · `[ -f ]` · `n_cand` · 마커 단언)을 그 목록에 돈다. `cb="$(basename …)"` · `printf … | grep -qxF` 는 없어진다. 단언 글 · 차례 그대로(awk 는 CORPUS 차례를 지킨다).
- [ ] **Step 3: 1b 스캔** — K13 전반. 잡힌 줄의 `lineno` 는 awk 의 `FNR`, `line` 은 `<줄번호>:<줄>` 꼴로 맞춰 아래 `target=` 추출 · 부수 조건 ①–③ · `sed "${lineno}d"` 비교를 바꾸지 않는다. `CORPUS=` 도출(:81–82)은 바꾸지 않는다(`test_no_new_duplication.sh` 와 같은 도출).
- [ ] **Step 4: 같은 결과** — `labels.sh` 가 `before` 와 같다(사본 수 · 후보 수 · 축-실행 감사 총수가 라벨에 든다 — 표 A 의 240 은 다시 세지 않고 `before` 와 같은지만). `test_no_new_duplication.sh` · K9 받는 쪽 실패 0. `keep.py "$B0" HEAD` — `CORPUS=` 두 줄 · `MARKER_RE=` · `HEAD_WINDOW=` · 단언 글 줄. 커밋 `test(shared): copy_of_contract 1b · 1c 의 판별을 프로세스 없이 한다` → `B5`.
- [ ] **Step 5: 변이 넷 × 둘 + 양성 대조(AC7 · K4)** — 옛 = `$B0`, 새 = `B5`. 같은 spec 을 두 커밋에 건다(이름 `c5-<변이>-old|new`), 명령 `bash shared/tests/test_copy_of_contract.sh`. 기대: 변이마다 옛 `.fails.norm` 이 비지 않고 옛 · 새 `.fails.norm` 이 바이트로 같다.
  - 1c 앵커: 삭제 — `shared/` 정본의 형제 사본 하나(지금 `codex_jsonl.py` 의 플러그인 사본 셋 가운데 하나)를 `delete` · 추가 — 소비자가 없는 `shared/*.py` 정본 하나와 같은 이름의 일반 파일을 `plugins/<한 플러그인>/scripts/` 에 `create` + `stage`(앵커가 「축 1c 집합에 없다」 ✗) · 반전 — 형제 사본 하나를 정본을 가리키는 `symlink` 로(앵커가 건너뛰는 갈래) + `stage` · 형태 — 형제 사본을 가진 정본의 소비자 import 줄을 다른 모듈 이름으로 바꿔 그 정본이 IMPORT_ONLY 에서 빠지게(표 A 「:960 이 RED 인지」).
  - 1b 두 행(공통): 삭제 — copy-of 사본의 마커 줄을 지움 · 추가 — 사본 본문에 한 바이트 더함 · 반전 — 마커를 머리 창 밖으로(사본 머리에 빈 줄 20 을 더함) · 형태 — 사본의 이름을 정본 basename 과 다르게 바꿔 `create` + 원래 이름 `delete` + `stage`.
  - 양성 대조: 변이 없는 사본에서 옛 · 새 모두 rc 0 · `.fails` 빔.
  - 「옛 ✗ 없음」 이 나온 변이는 자리를 바꿔 다시 돈다. 옛 · 새 가 다르면 그 판별을 고친 걸음으로 돌아가 고친다. 표를 구현 보고에(변이 · 자리 · 옛 ✗ 수 · 같은가).

### Task 6: copy_of_contract — 1a 산문 도출 캐시(보안처럼)

**Model:** Opus.

**Files:** Modify `shared/tests/test_copy_of_contract.sh:360-384`(`prose_consumers`)과 1a ∀ 루프 앞 한 자리(캐시 짓기)

**Interfaces:**
- Produces: 캐시 파일 변수 `PROSE_HITS`(정본 basename 전부를 한 번 grep 한 `파일:줄:글` 줄 · `lock_tmp_add` 로 지움) · 집합 변수 `PROSE_BASES`(캐시를 지은 basename · 줄에 하나) · `PROSE_ROOT_P`(`$ROOT` 의 `pwd -P`).

- [ ] **Step 1: 고친다(K3)** — 1a ∀ 루프 앞에서 `SYMLINK_CANONICALS` 의 basename 으로 `PROSE_BASES` 와 `PROSE_HITS` 를 짓는다 — grep 꼴은 지금 `prose_consumers` 의 첫 grep(`(scripts|agents|references)/<이름>` · 같은 파일 목록 · `/dev/null` 꼬리)과 같고 이름만 `\.` 를 푼 대안 묶음이다. `prose_consumers` 는 `[ "$(pwd -P)" = "$PROSE_ROOT_P" ]` 이고 `$1` 이 `PROSE_BASES` 에 있으면 첫 grep 단 대신 `grep -E "(scripts|agents|references)/${esc_base}" "$PROSE_HITS"` 를 쓰고, 아니면 지금 길 그대로. 그 뒤 단(shared 제외 · awk · sed · 끝 grep · sort)은 두 길이 같다. 함수 머리의 「cwd 의 git 인덱스를 읽는다 — 축 1a 끝의 프로브가 사본 레포에서 같은 함수를 돈다」 는 남기고 캐시 조건 한 줄을 더한다.
- [ ] **Step 2: 같은 결과** — `labels.sh` 가 `before` 와 같다(프로브 · 양성 짝 라벨 포함). `test_no_new_duplication.sh` · K9 받는 쪽 실패 0. 커밋 `test(shared): copy_of_contract 1a 의 산문 도출이 플러그인 파일을 한 번만 훑는다` → `B6`.
- [ ] **Step 3: 변이 넷 × 둘 + 양성 대조(AC7 · K4 · 표 B2 의 조건 둘)** — 옛 = `B5`, 새 = `B6`. 삭제 — 산문 인용은 남기고 그 플러그인의 링크 배포 지점 하나를 `delete`(missing ✗) · 추가 — 배포 지점이 없는 플러그인의 skill · reference 에 `scripts/<링크 정본 basename>` 인용 한 줄을 `create`(또는 `old`/`new` 로 덧붙임) · 반전 — 소비로 세던 인용 하나를 다른 플러그인의 전체 경로(`plugins/<다른>/scripts/<이름>`) 인용으로 바꿔 소비가 아니게 한다(옛 ✗ 가 나는 자리를 고른다 — 그 플러그인에 배포 지점이 있으면 「소비 없는 배포」 쪽으로 드러나는지 먼저 본다) · 형태 — spec-distill 쪽 `doc-critic.md` 인용을 모두 지운 사본(:565 양성 짝 ✗ — 캐시 밖 basename 길). 양성 대조: 변이 없는 사본 둘 다 rc 0. 기대 · 표는 과제 5 Step 5 와 같다.

### Task 7: switch_tables — 절 B 를 지운다(둘째 · 보안 표)

**Model:** Opus.

**Files:** Modify `shared/tests/test_switch_tables.sh:4,82-102` · `docs/removed-tests.md`

- [ ] **Step 1: 지우기 전 — B2 가 B 의 것을 잡는다(변이 넷 + 양성 대조)** — 옛 = 지금 HEAD 의 이 파일(B 있음), 새 = B 를 지운 이 파일을 `mut.py` 편집으로 만든 사본(같은 커밋 · 테스트 파일 편집 + 표 편집). 표 편집은 `plugins/<p>/switches.md` 에: 삭제 — 「남음」 행 하나 · 추가 — 새 이름의 「남음」 행 하나 · 반전 — `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` 의 spec-distill 표 쪽 상태만 「은퇴」(두 표가 어긋남 — B 만의 단언 「두 표에 실린 이름은 두 표의 상태가 같다」 몫) · 형태 — 행 하나의 별칭 꼴을 바꿈(옛 B 는 못 잡고 B2 만 잡는 것으로 기대). 기대: 옛에 `B: ` 로 시작하는 ✗ 가 있는 변이마다 새에 `B2: ` 로 시작하는 ✗ 가 있다(다른 절의 ✗ 는 세지 않는다). 양성 대조: 변이 없는 두 사본 rc 0. 하나라도 어긋나면 지우지 않고 멈춰 보고한다. 표를 구현 보고에.
- [ ] **Step 2: 지운다** — `note "B. counts"` 와 그 `run_section B '…'` 블록을 지운다. 머리 :4 의 「B 수를 센다 · 」 를 지운다. 절 B2 의 `EXPECT` 는 손으로 적은 값 그대로(표의 조건).
- [ ] **Step 3: 돈다** — 라벨 목록이 `before` 에서 `B: ` 라벨 다섯(수 넷 · 두 표 상태 하나)만 빠졌다. `keep.py "$B0" HEAD` — 절 A · B2 · C · D · E · E2 · F 의 단언 줄(보안 — 바이트 그대로). K9 받는 쪽(`plugins/spec-distill/tests/test_review_hook_removed.py` 가 든다 — 주석의 「은퇴 행은 test_switch_tables.sh 가 문다」 는 B2 · F 로 참) 실패 0.
- [ ] **Step 4: 기록 · 커밋** — R1 줄을 `docs/removed-tests.md` 끝에(PR 번호 자리는 `PR #<번호>` 그대로). `test(shared): switch_tables 의 수 세기 절을 지운다 — 이름 지도 절이 같은 것을 문다`.

### Task 8: test_selection_bundle — 이동 전후 blob 대조를 지운다(B7)

**Model:** Opus.

**Files:** Modify `shared/tests/test_test_selection_bundle.sh:3,27-38` · `docs/removed-tests.md`

- [ ] **Step 1: 지운다** — `# 이동이 바이트를 바꾸지 않았는지` 로 시작하는 주석 두 줄과 그 `for n in $NAMES; do … done` 블록(열두 줄)을 지운다. 머리 :3 을 「AC3 · AC4 — 테스트 실행 넷이 qg 에서 공유본으로 가는 상대 링크이고 공유본이 실행 비트를 지키며, 링크 · 다른 플러그인 링크 · 링크를 푼 사본이 같은 결과를 낸다.」 로. :20–26(링크 · 실행 비트 — `docs/removed-tests.md` 가 이 파일의 실행 비트 단언을 「지금 지키는 것」 으로 댄다) · :39 · :40–74 · `# guards:` · `--emit-scanned` 는 그대로(`keep.py`).
- [ ] **Step 2: 돈다** — 라벨 목록이 `before` 에서 「처음 더한 커밋에서 이동 전」 라벨 넷만 빠졌다. K9 받는 쪽 실패 0.
- [ ] **Step 3: 기록 · 커밋** — R4 줄. `test(shared): test_selection_bundle 의 지난 커밋 사이 blob 대조를 지운다`.

### Task 9: charter_citations — 설명 등호를 지우고 `docs/testing.md` 를 선언에 더한다

**Model:** Opus.

**Files:** Modify `shared/tests/test_charter_citations.sh:2,20-24,274-277` · `docs/removed-tests.md`

- [ ] **Step 1: 지우기 전 — parity 가 같은 것을 잡는다** — `mut.py` 사본(지금 HEAD)에서 `.claude-plugin/marketplace.json` 의 quality-gates 항목 `description` 끝에 한 낱말을 더한다. 기대: 옛 charter 의 「marketplace.json 과 plugin.json 의 qg 설명이 같다」 ✗ 이고 `bash shared/tests/test_plugin_description_parity.sh` 도 ✗. 변이 없는 사본은 둘 다 rc 0. 아니면 멈춰 보고.
- [ ] **Step 2: 고친다** — `if mk_desc == pj_desc:` 와 그 `else` 까지 네 줄을 지운다(`mk_desc` 를 읽는 `isinstance` 가드 · 항목 수 단언은 그대로). `# guards:`(:2) 끝에 ` docs/testing.md` 를, `--emit-scanned` 의 `printf` 목록에 `docs/testing.md` 를 더한다(갈림 ②). `QG_DESC` 블록 · 그 단언 · AC20 · 갈래 1 · 2 는 바이트 그대로(`keep.py` — `QG_DESC = (` · `if pj_desc == QG_DESC:` · `FORBID =` · `if cites_testing:`).
- [ ] **Step 3: 돈다** — 라벨 목록이 `before` 에서 그 라벨 하나만 빠졌다. `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 실패 0(방향 A · B — 한쪽만 더하면 실패한다). `test_plugin_description_parity.sh` · K9 받는 쪽 실패 0. `git grep -n 'test_charter_citations' -- docs/testing.md` 가 그대로 부른다(지움을 막는 문서 — 파일은 남는다).
- [ ] **Step 4: 기록 · 커밋** — R3 줄. `test(shared): charter_citations 가 겹친 설명 등호를 지우고 테스트 기준 경로를 선언한다`.

### Task 10: plain_language_block — 예시 줄을 지우고 정본 문장 핀을 줄인다

**Model:** Opus.

**Files:** Modify `shared/tests/test_plain_language_block.sh:14-27` · `docs/removed-tests.md`

- [ ] **Step 1: EXA 를 지운다(첫째)** — `EXA=` 줄과 그것을 무는 `assert_eq … grep -cxF -- "$EXA"` 줄을 지운다. 기록 R2 줄.
- [ ] **Step 2: 줄인다(넷째 · K5 · K6)** — :15(예외 문장 · `assert_file_grep`) · REC · EXC · NEW · N13(:27)을 낱말로. REC 는 `once_all` 로 쓰고 **둘째 문장 「추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다.」 는 낱말 목록에 문장 전체로 둔다**(지휘자 결정). 나머지 문장마다 조건 · 규칙 절의 조각을 고른다(표 A 의 후보: 「첫 자리」 · 「(권장)」 · 「얻음: … · 내줌:」 · 「아무 표시도 쓰지 않는다」 · 「대가를 한 구절」 / EXC 「옮긴 질문의 선택지 순서」 / NEW 「할 일은 기본 하나」 · 「커밋·PR 본문에는 이 순서를 적용하지 않는다」 / N13 「이상 없음」 은 정본에 둘이라 「확인 못 한 것은 다르다」 와 함께 / 예외 「낱말에만 적용」 — 후보는 K6 의 (3) 을 채우는지 다시 본다). NEW 는 지금 `grep -cxF`(줄 전체)라 `once_all` 로 바꾸며 줄 머리 `- 순서:` 조각을 하나 둔다. :23 · :26 · :28–42(옛 꼬리 부재 · 새 꼬리)는 바이트 그대로 — :23 의 부재는 정본 전체를 읽으니 REC 글자에 기대지 않는다.
- [ ] **Step 3: 돈다 · 커밋** — 라벨 목록이 `before` 에서 EXA 라벨 하나만 빠졌고 나머지는 같다. `keep.py "$B0" HEAD` — :23 · :26 · :28–42 · `# guards:` · `--emit-scanned`. 낱말마다 `grep -cF` = 1(정본). 커밋 `test(shared): plain_language_block 이 예시 줄을 물지 않고 정본 규칙은 뜻 낱말로 문다`(R2 포함) → `B10`.
- [ ] **Step 4: 물기 대조(K7)** — `$W/cut-10.tsv`: 줄인 단언마다 「전체」 줄(옛 문장 하나씩 — REC 는 다섯 문장 각각)과 「절반」 줄(조건 · 규칙 절 하나씩). REC 둘째 문장의 「전체」 줄도 넣는다. 명령 `bash shared/tests/test_plain_language_block.sh`, 커밋 `B10`. 기대: 모두 「물림」(또는 사유가 선 「함께 짐」). 「안 물림」 이 나오면 낱말을 고치거나 K6 대로 옛 글자 + `# Ruling:`. 결과를 구현 보고에.

### Task 11: window_phrases — 양의 짝 18 을 줄인다

**Model:** Opus.

**Files:** Modify `shared/tests/test_window_phrases.sh:48-72`

- [ ] **Step 1: 줄인다(넷째 · K6)** — `has` 열여덟 줄은 모두 남긴다(머리 :6 「옛 문구가 있던 자리마다」). 짝마다 그 문장의 조건 · 규칙 절을 싣고 그 파일에서 한 번 나오는 낱말로 리터럴을 바꾼다 — `LEFT` · `BODY` 도 같은 규칙(같은 변수를 쓰는 파일마다 한 번인지 본다). 표의 실측: `전문: <경로>` · `ask-material` · `질문 재료가 낸` · `기타 칸에 「전부」` · `얻음: <제안 이유>` · `질문 창만 보고` 은 각 파일에서 1회 · `신호 셋` 은 finishing.md 에 2회라 그 자리 낱말로 쓰지 않는다. plain-language.md 짝(:56)은 낱말로 줄인다 — 문장 전체는 과제 10 의 REC 가 문다(지휘자 결정). **그 짝이 한 번만 나오는 낱말을 고를 수 없으면 멈추고 알린다**(지휘자가 정한 것의 단서). 코퍼스 · 부재 · 문구 수(:28–46)는 바이트 그대로.
- [ ] **Step 2: 돈다 · 커밋** — 라벨 수 · ✓ 가 `before` 와 같다(라벨 글은 `has` 의 리터럴이 바뀐 만큼만 다르다 — K5). `keep.py "$B0" HEAD` — :28–46 · `# guards:` · `derive_git`. `test(shared): window_phrases 의 양의 짝이 문장 대신 그 자리의 뜻 낱말을 문다` → `B11`.
- [ ] **Step 3: 물기 대조(K7)** — `$W/cut-11.tsv`: 짝마다 「전체」(그 파일의 옛 문장을 지움)와 「절반」(조건 · 규칙 절 하나씩), 명령 `bash shared/tests/test_window_phrases.sh`, 커밋 `B11`. 기대 · 처리는 과제 10 Step 4 와 같다. 「전체」 에서 부재 단언(옛 문구 다섯)이 함께 ✗ 가 나면 「함께 짐」 으로 적는다.

### Task 12: cost_disclosure — 창 찾는 꼴에서 걸음 번호를 뺀다

**Model:** Opus.

**Files:** Modify `shared/tests/test_cost_disclosure.sh:6,94-97,101-106,113,118`

- [ ] **Step 1: 고친다(K8)** — `win()` 을 ERE 줄 맨 앞 맞춤으로 바꾸고(머리 주석의 「머리는 줄 맨 앞 글자 그대로」 를 「머리는 줄 맨 앞 ERE」 로), 세 창의 시작 · 끝 머리와 COST 의 찾는 꼴을 K8 대로. 단언 낱말(「지출 승인을 묻지 않는다」 · 「상한 없음」 · 「「감사자 k · 반박 최대 k · codex 감사 k회」 · 「엔진의 재리뷰 상한까지」 · 철학 P22 · `effective_max_rounds` · `artifact_stagnation.py`)과 (가)(:41–91)는 바이트 그대로. 시작 머리 셋이 각 파일에서 정확히 한 줄에 맞는지(`grep -cE` = 1), COST 꼴이 CLAUDE.md 에서 한 줄인지 본다.
- [ ] **Step 2: 돈다 · 커밋** — 라벨 수 · ✓ 가 `before` 와 같고 라벨 글은 걸음 번호만 빠졌다. `keep.py "$B0" HEAD` — (가) 단언 줄 · 단언 낱말 줄. K9 받는 쪽(`test_charter_citations.sh` — 철학 문서 :64 가 이 파일을 부르는 것을 갈래 1 이 잰다) 실패 0. `test(shared): cost_disclosure 가 걸음 번호 없이 규모 공시 절을 찾는다` → `B12`.
- [ ] **Step 3: 물기 · 줄임의 뜻** — `mut.py` 사본(커밋 `B12`, 옛 = `$B0` 도 같은 spec): (가) 세 SKILL 의 시작 머리 줄을 하나씩 지운 사본 셋 → 새의 rc 단언 ✗(본문의 「규모 공시」 줄 — epic-conductor 본문 첫머리 · plugin-audit frontmatter 설명 — 에서 창이 시작하지 않는다). (나) 세 머리의 걸음 번호만 바꾼 사본(`### 4.` → `### 5.` · `2. **범위 고르기` → `3. **범위 고르기` 와 `3. **실행 디렉토리**` → `4. **실행 디렉토리**` · `### E3 —` → `### E4 —`) → 옛 ✗ · 새 rc 0. (다) CLAUDE.md cost_class 줄의 「어느 클래스의 skill 도 지출 승인을 묻지 않는다」 를 지운 사본 → 새 「규칙: CLAUDE.md cost_class 줄」 ✗. (라) 각 창 안의 「지출 승인을 묻지 않는다」 를 창 밖 다음 절로 옮긴 사본 하나(epic-conductor) → 새 ✗. 기대대로가 아니면 고친다. 결과를 구현 보고에.

### Task 13: 이력 주석 쓸기 · COMP_BASELINE · 줄 번호 인용(AC11 · ⑧ · K1)

**Model:** Opus(copy_of_contract 의 주석은 「왜 이 꼴인가」 와 이력이 한 문단에 섞여 가르는 판단이 든다).

**Files:** Modify `shared/tests/test_copy_of_contract.sh`(주석 · 실패 메시지만) · `shared/tests/test_adjudication_wiring.sh:330-414`(주석만) · `shared/tests/test_dispatch_disposition.sh:292`(주석만) · 과제 3–12 가 고친 파일(주석 · 실패 메시지만)

- [ ] **Step 1: 덜기 전 커밋** — `B14=$(git rev-parse HEAD)`.
- [ ] **Step 2: 남길 줄(바이트 그대로)** — copy_of_contract: `# guards:` · `^# .*방법은 [^ ]+이다:` 줄 · `^#   \([a-z]\) ` 목록 줄 · `^# ── ` 로 시작하는 줄 전부(축 0 이 세고 축-실행 계측이 헤더로 축을 도출한다) · 축 3(:1206–1240) 주석 · 다른 파일이 축 이름(1b · 1c)으로 부르는 자리의 이름. `keep-14.txt` 에 조각으로.
- [ ] **Step 3: 던다** — 주석 · 실패 메시지 안의 이력 조각: 날짜 · 라운드 · 리뷰 · 지적 번호(`〔2026-08-18 fix round 1, F1〕` · `(재리뷰 F-3)` · `Ruling 51` · `PR6 whole-branch 리뷰 L5`), 옛 계획 · 과제 번호(`Task 17 Step 4b` · `B.4 5b` · `plan Task 16 Step 1`), 「실측 재현」 · 「앞 판본은」 의 경위, 줄 번호 인용(`774줄` · `954줄` · `:309 이후` — 내용 인용으로 바꾸거나 지운다). 남긴다: 무엇을 지키는지 · 왜 이 꼴인지 말하는 문장 — 실제 우회 기록(H1–H3 · F2–F4 · M6 의 뚫린 모양)은 지키는 것 한 문장으로 줄여 남긴다(설계 §7 · RC37). :60 의 「다른 `ls-files` 호출 열셋」 은 수를 빼고 자리 목록만 남긴다(표 — 실제는 14). adjudication_wiring 의 `COMP_BASELINE` 주석(:330–414)은 「컴프리헨션 수가 baseline 을 넘으면 버리기가 for 문 밖으로 옮겨갔을 수 있다 — 늘린 커밋이 이유를 적고 baseline 을 올린다」 한 문장만 남기고 단언(:415–418)은 그대로(갈림 ⑧). dispatch_disposition :292 는 K1. 과제 3–12 가 고친 파일에도 같은 꼴로 훑는다 — 후보가 없으면 「없음」.
- [ ] **Step 4: 주석 · 메시지만 바뀌었다** — 셸 파일마다 `bash -n` 통과, `git diff "$B14" -- <파일>` 의 hunk 가 모두 `#` 주석 줄이거나 `no` 의 메시지 인자뿐임을 읽어 보고에 싣는다(✓ 라벨을 내는 `ok` · `assert_*` 의 메시지는 바꾸지 않는다 — 라벨 목록이 그대로여야 한다). `keep.py "$B14" HEAD` → rc 0. 고친 파일을 다시 돌려 라벨 목록이 `$B14` 의 것과 같다(copy_of_contract 는 축 0 의 세 단언 포함). K9 받는 쪽 실패 0.
- [ ] **Step 5: 커밋** — `test(shared): 정리한 테스트에서 이력 주석과 낡은 줄 번호 인용을 덜어 낸다`.

### Task 14: 마무리 — 뒤 시간 · 기본 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** Step 1 Sonnet 허락 · Step 2–5 · 7–10 Opus · 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸`) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 뒤 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/after-times.tsv"`. 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로. 표의 「줄어드는 초」 어림(copy_of_contract 1c −29 · 1b −2.5 · 1a −5 · invocation_surface −4~5 · conducting_lock_targets −9 · 나머지 ≈0)과 견주고, 고친 셋째 줄 파일의 뒤가 앞보다 크면 까닭을 적는다.
- [ ] **Step 2: 기본 TMPDIR 한 바퀴(Review Focus 5)** — 고친 테스트 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돈다(값이 링크 꼴인지 먼저 적는다). 기대: 모두 실패 0.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄: 지움을 막는 문서 — 지운 파일이 없다(`git diff --name-only --diff-filter=D origin/main...HEAD` 0) · `docs/testing.md:77`(charter) · 철학 :64(cost_disclosure) · `plugins/spec-distill/README.md:423`(ask_recommendation) · `CLAUDE.md:78`(invocation_surface) · `docs/plugin-authoring.md` · `shared/README.md` · `shared/suite-lock/README.md`(copy_of_contract)가 그대로 부른다. 실행 · 목록 요구 — conducting_lock_targets 가 `test_ask_recommendation.sh --emit-scanned` 를 실행하고 GREEN. import · 실패 원장(`codex-blessed-red.txt`) — 열둘 0. `# guards:` — `test_guards_coverage_bidirectional.sh`. 이빨 위임 — `test_no_new_duplication.sh`. 부재 락 코퍼스 — switch_tables F · inline_python 정적 겹은 `/tests/` 를 뺀다(코퍼스 줄지 않음 — 두 파일을 돌려 본다). 줄 번호 인용 — dispatch_disposition :292(K1). 그리고 AC10 의 다섯(`plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh`)과 `table-files.txt` · `receivers-before.tsv` 의 받는 쪽을 하나씩 돌려 실패 0 — 다섯을 표에 따로 싣는다. 실패가 있으면 `$B0` 사본에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC9 · AC12 · AC14 · AC16)** — `git diff --name-only origin/main...HEAD` 가 파일 표의 것 · 설계문서 · 이 계획뿐이다(Global Constraints 의 금지 파일 0 · `plugin.json` 0 · `test_stage_prose_trim.sh` 0). `git diff origin/main...HEAD -- docs/removed-tests.md` 는 더한 줄(R1–R4)뿐. 지운 파일 0. 고친 셸 테스트가 100755. 고친 파일 가운데 §4 의 5 에 든 것이 없다(AC16). 판 올림이 없다는 판단을 보고에 한 줄로.
- [ ] **Step 5: push** — `git push origin feature/test-prune-shared`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 쓴다.
- [ ] **Step 7: 미룸** — 설계 `## 미룸` 에서 :279 · :281 행(K11)을 지우고, 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 한 줄씩(항목 · 이유 · 받는 곳) 더한다. 커밋 `docs(spec): E4 PR 6a 의 미룸 줄을 맞춘다` · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력(경고 포함)을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다.
  - 승인 표 — `table-pr6a-final.md` 를 그대로(머리 네 절과 1 · 2 · 4절).
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 PR 6a 표 승인 줄과 사용자 답 네 줄(셋으로 나눔 · 권하는 쪽 그대로 · ③ 둔다 · B7 지운다).
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 세션 담당자 — `table-pr6-a.md` · `table-pr6-b.md`). 갈린 행: ② · ③ · ④ · ⑤ · ⑧ · B1 · B2 · B7 과 1절의 1c 앵커 · 1a 행(A · B 원문 그대로, 정해진 쪽 표시).
  - 시간 앞뒤 — `times.md`. 변이 표 — 과제 5 · 6 · 7 · 9 · 12. 물기 대조 합계 — `cut-*.tsv.cut`(물림 · 함께 짐 · 줄 수). 새 확인의 실패 — 과제 4 Step 4. 기본 TMPDIR 한 바퀴.
  - `# Ruling:` 목록 — `$W/rulings.md`(없으면 「없음」).
  - §5 점검 표 · `docs/removed-tests.md` 에 더한 줄 R1–R4 · AC15 「없음 — 이 PR 의 행에는 평가 「쓰는 조건」 넷에 드는 줄인 글자 확인이 없다(두 담당자 같은 읽기)」.
  - 겹침 — 과제 1 Step 3 의 열린 PR 목록 · 미룸 :270 은 PR 6b 몫(K11).
  - 설계에 없던 결정(K 표).
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 번호를 주면 `docs/removed-tests.md` 의 R1–R4 줄 끝 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다` · push). 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr6a-final.md`) · 표 A 원문(`table-pr6-a.md` 1 · 2 · 4절 — B 의 「A 와 같음」 칸) · 이 계획의 `## AC 가르기` · `## 설계에 없던 결정` · `## 지운 것 기록 줄`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC7 은 과제 5 · 6 · 7 의 변이 표와 과제 4 의 준비만 바뀐 보안 확인 · 다섯째 보안 행(inline_python · switch_tables 보안 절)이 바이트 그대로인지로 본다. AC8 은 R1–R4 가 머리 꼴대로 있고 줄이기 · 구조 행에 줄이 없는 것이 맞는지, PR 번호 칸. AC9 · AC16 은 「해당 없음」 이 맞는지, AC15 는 「없음」 이 맞는지. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 — 새 파일 없음 · 시간은 대상 파일만 공유 잠금 아래 · 기준은 `docs/testing.md` 그대로 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · 받는 쪽 고르기에 qg 의 `compute-test-scope-candidates.sh`.
- 끝에서 끝을 따로 물어라: 구조 행의 라벨 목록이 고치기 전과 같은가(K2 의 하나 빼고) · `reset_cl` 가드가 빈 값 · `$ROOT` 에서 git 을 부르지 않는가 · 1a 캐시가 cwd 와 basename 집합 두 조건을 다 보는가 · 1b awk 가 첫 일치만 · 읽지 못하는 파일을 건너뛰는가 · tar 사본이 작업 트리 파일을 담고 링크를 빼는가 · 줄인 단언마다 「전체」 · 「절반」 이 「물림」 인가(「안 물림」 이 남지 않았는가) · REC 둘째 문장이 plain_language_block 에 문장 전체로 있는가 · window_phrases 짝 18 이 다 남았는가 · cost_disclosure 시작 머리가 각 파일에서 한 줄에만 맞는가 · charter 의 `# guards:` 와 `--emit-scanned` 가 둘 다 `docs/testing.md` 를 냈는가 · QG_DESC · switch_tables 절 E2 · ask_recommendation 이 그대로인가.
- **과제 사이 이음매를 따로 물어라:** 과제 13 의 쓸기가 축 0 이 세는 주석(머리 개수 문장 · (a)(b)(c) 목록 · `# ── 축` 헤더)과 과제 3–12 의 단언 · 라벨 · 물기 대조가 기대는 글자를 바꾸지 않았는가 · 과제 5 · 6 이 같은 파일을 차례로 고치며 과제 5 의 변이 결과가 과제 6 뒤에도 서는가(과제 6 의 옛 = `B5`) · 과제 10 과 11 이 REC 둘째 문장을 한쪽(plain_language_block)에 남겼는가.
- **TMPDIR 링크 꼴을 따로 물어라:** 과제 14 Step 2 의 결과를 근거로.
- 계획이 정한 것(K2 · K3 · K6 · K8 · K13 의 꼴 · 과제 5 · 6 · 7 · 12 의 변이)은 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 | invocation_surface 3부 한 사본(과제 4 — 복사본끼리 새지 않음은 `reset_cl` 의 빈 status · 3부 끝 단언 · 과제 4 Step 4 의 실패) · conducting_lock_targets tar 사본(과제 3 — 원본 경로가 박히지 않음은 cp 사본과의 `diff -r` · 기본 TMPDIR 한 바퀴) |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 합친 행 둘: switch_tables 절 B → B2(과제 7 Step 1 — 보안 표라 변이 넷 · 양성 대조) · charter 설명 등호 → parity(과제 9 Step 1). 보안처럼 행의 구조 고침은 과제 5 · 6 의 변이 넷 · 양성 대조. 줄인 확인은 「그 밖에 고친 확인」 이라 과제 10 · 11 · 12 의 물기 대조가 실패를 본다 |
