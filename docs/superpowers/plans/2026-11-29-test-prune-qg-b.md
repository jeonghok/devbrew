# 있는 테스트 정리 PR 5b — quality-gates 정리(#347 뒤) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 5b 판정 표(24행 + 표 밖 둘)대로 `plugins/quality-gates/tests/` 의 #347 과 겹치던 테스트를 정리한다 — 준비물 셋(review_diff · intent_critic · intent_wide)을 한 번 지어 복사하고, 겹치는 확인을 받는 쪽으로 옮기거나 지우고, 글자에 묶인 확인을 뜻 낱말로 줄이며, 사라진 확인마다 `docs/removed-tests.md` 에 한 줄을 남긴다.

**Architecture:** PR 5a(#352)가 머지된 main 위에서 한다(과제 1 이 관문). 표 행마다(관련 행은 묶어) 과제 하나 — 옮김 · 줄임은 사본에서 실패를 먼저 보고, 보안이 섞인 행은 고치기 전 사본(옛)과 고친 뒤 사본(새)에 같은 변이 넷(삭제 · 추가 · 반전 · 형태)을 걸어 견주고 양성 대조를 본다. 이력 주석 · 꼬리표는 고친 파일 안에서 끝에 한 번 쓴다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · python3 3.9 · unittest · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §1 PR 5 · §4 대상 1–6 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr5b-final.md`(원문 `table-pr5b-a.md` · `table-pr5b-b.md` — 같은 폴더 · 그 파일의 「사용자 답 (2026-11-29)」 절이 함께 정한 것). 승인 줄은 설계문서 `## 지휘 기록` 의 「판정 표 승인 · 2026-11-29 · PR 5b」. 머지 순서 풀이: 같은 폴더 `merge-order-notes.md`. 표의 행은 아래에서 첫 칸 번호(`①1` … `④24`)와 「표 밖 1 · 2」 로 부른다. 줄 번호는 main f9fe5ecc 기준이고 과제 1 이 다시 맞춘다.

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 17 Step 5(PR 본문 재료 — 승인 표 · 승인 줄 · 담당자 A · B · 갈린 행) |
| AC6 | 과제 1 Step 5(고칠 행이 표의 행뿐) · 과제 16 Step 4(바뀐 파일 대조) |
| AC7 | 과제 3 · 6 · 13 의 변이 표 · 과제 3 · 4 · 5 의 준비만 바꾼 보안 범위 대조(K3) |
| AC8 | 지우는 과제마다 기록 줄 · 과제 16 Step 4 의 줄 수(10) · 과제 17 Step 6(PR 번호) |
| AC9 | 과제 16 Step 2(이 브랜치가 지운 파일 0 — `--diff-filter=D` 빈 출력) |
| AC10 | 과제 16 Step 2 · 3(§5 점검 · 테스트 다섯) |
| AC11 | 과제 15 |
| AC12 · AC14 | 과제 16 Step 4(금지 파일 · 판 올림 없음) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 과제 17 Step 5(줄인 글자 확인 가운데 평가 「쓰는 조건」 넷에 드는 것 — pipeline_verdict · e2e_docs · governance · critiquing 을 본다) |
| AC16 | 과제 16 Step 4(이 PR 이 고친 테스트를 돈 뒤 `git status --porcelain` 빈 것 — 대상 5 의 qg 넷은 PR 5a 몫) |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 과제 17 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. 지휘자가 읽고 사용자에게 물을지 정한다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수)를 바꾸는 것.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ | 설계문서 `## 미룸` 의 「받는 곳 = E4 PR 5b(#347 뒤)」 네 행(#352 가 더함) | 과제 17 에서 이 PR 이 끝낸 행을 지운다(끝내지 못한 몫이 있으면 그 행만 남기고 이유를 고친다) | 받은 일을 끝낸 뒤에도 행이 남으면 다음 세션이 아직 남은 일로 읽는다 · PR 1 선례(e4c4a577 이 끝난 미룸 행을 지움) | 「끝남 — PR #<번호>」 로 표시해 남김 · 지휘자에게 맡김 |
| K2 ✎ | 이력 주석 · 꼬리표 쓸기의 범위 | 주석 한 줄만 고치는 spec-distill 두 파일(`test_brief_review_meta.sh` · `test_readme_sync.sh`)은 쓸기에서 뺀다 | 그 폴더의 정리는 PR 4 몫 · PR 5a 가 주석만 고친 `shared/tests/test_adjudication_wiring.sh` 를 PR 6 에 남긴 선례 | 두 파일도 쓴다 |
| K3 | 준비만 바꾸는 보안 범위(①1 · ①3 · ①6) | 변이 넷을 걸지 않는다 — 고치기 전 · 뒤 같은 시험 이름 · 결과(셸 ok/no 줄 · unittest `-v` 줄 대조)와 사본 격리 확인(K4)을 증거로 삼는다 | 표가 「준비만 바꾸고 확인은 옮기지 않음」 으로 판정 · PR 5a 계획 과제 24 · 25 와 같다 | 보안 범위마다 변이 넷 |
| K4 ✎ | 준비물 사본 확인 | 한 번 지어 복사하는 준비물마다(review_diff · intent_critic 둘 · intent_wide) 그 파일 안에 격리 확인 하나 — 셸은 케이스 목록 맨 끝, python 은 시험 하나 + `tearDownModule` 의 견본 지문 대조 · 사본에서 `git diff-files --quiet` 0(index stat 이 낡지 않음)도 잰다 · Total 이 는다 | 설계 「테스트할 자리」 첫 줄 · PR 5a 리뷰가 맨 앞 자리로는 앞 케이스의 견본 오염을 못 잡는다고 짚었다 · 복사한 리포의 index stat 이 낡으면 plumbing 이 바뀐 파일로 본다 | 사본 확인을 구현 보고에만 |
| K5 ✎ | `_origin_repo` | ①3 의 새 진입점을 `_git_repo_copy` 와 `_origin_repo_copy` 둘로 둔다(옛 둘은 그대로) | 표 ①3 첫 칸이 `_origin_repo` 를 함께 들었고 같은 짓기를 시험마다 한다 | `_git_repo_copy` 하나만 |
| K6 ✎ | 표 밖 1(`TestGate.test_retired_switches_do_not_skip`) 의 기록 줄 | 사용자 답은 「변이 넷 + 양성 대조 뒤」 지움만 말했다 — `docs/testing.md` 규칙(옮겨지지 않고 사라지면 한 줄)대로 한 줄을 남긴다 | 상대가 다 지켜도 「지금 지키는 것」 에 경로를 적는 것이 규칙이다 | 줄 없음 |
| K7 ✎ | 이력 주석 · 꼬리표 쓸기의 대상 | 주석과 함께 **실패 메시지**의 결정 · 지적 · 계획 번호 꼬리표도 던다. 둠: 단언 대상 글자 · 함수 · 케이스 이름 · 제품 쪽 참조 이름(그 낱말이 `plugins/quality-gates` 의 skills · references · scripts · agents · README 에 꼬리표로 나오면 — 예: SKILL :1399 가 부르는 `R24`, SKILL 걸음 이름 `E3` · `E2c`) · `# guards:` 줄 | 지휘자 지시 · PR 5a qg 에서 라운드마다 나왔다 | 주석만 |
| K8 ✎ | 메시지를 고친 뒤의 「같은 동작」 비교 | `declare -f` / `ast` 비교를 「주석 · 독스트링 · 단언 메시지 인자만 다름」 판정으로 넓힌 비교기(`msgnorm.py` — 과제 15 Interfaces)로 본다 | 메시지를 고치면 옛 비교기가 같지 않다고 낸다 | 사람이 diff 를 읽음 |
| K9 | ①4 의 결과 줄 기대값 | `scripts/intent_critic.py` 의 `GATE_SKIPS` 를 부르지 않고 글자로 적는다 — `skills/quality-pipeline/references/intent-critic.md:38–39` 와 대조해 손으로 | 「좋은 테스트」 의 기대값 출처 규칙(검사 대상과 같은 식 금지) | `ic.GATE_SKIPS` 에서 꺼냄 |
| K10 ✎ | 변이 자리 | 과제 3 · 6 · 13 의 변이 넷을 이 계획이 자리와 글자로 정한다(과제 본문) · 과제 13 은 받는 쪽에 토큰을 더하기 전 「추가」 변이를 새 쪽이 못 잡는 것을 먼저 본다 | 앞 PR 의 교훈 — 변이가 락의 전제를 공유하면 이빨을 못 잰다 | 구현자가 고름 |
| K11 ✎ | 설계문서 합침의 같은 날 줄 | 「판정 표 승인 · 2026-11-29 · PR 5b」 줄은 날짜 차례 — main 에 2026-11-29 줄이 있으면 그 줄들 뒤(줄에 시각이 없어 main 쪽을 앞에 둔다) | merge-order-notes 는 날짜 차례만 말하고 같은 날을 말하지 않는다 | 그 줄들 앞 |
| K12 ✎ | plain_readme 의 남는 둘 | ①10 · ②18 뒤 `case_readme_rows_10_26_32` 에 :113–115(review-diff.sh 머리 주석 · 칸 수)만 남는다 — 그 단언을 :41–42 옆 맨 위로 옮기고 빈 케이스 셋과 실행 루프를 지운다 | 남는 확인이 README 행 번호를 이름에 단 함수 안에 있으면 꼬리표 이름만 남는다 | 함수를 남김 |
| K13 | 시간 재기 목록 | 이 PR 이 고치는 qg 테스트 11개만 잰다 — 받는 쪽 · 주석만 고친 spec-distill 둘은 돌리기만 | 사용자 규칙(대상 파일만 · 공유 잠금) · §3 「대상 파일」 | 받는 쪽도 잼 |
| K14 | #352 머지 전 | 과제 1 Step 1 에서 멈추고 지휘자에게 알린다(기다린다) | 지휘자 지시 · 설계문서 · `docs/removed-tests.md` 충돌을 한 번에 풀기 위해 | — |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 「둠」 행(①7 · ①8 의 단언 · ①12 · ①13 의 받는 쪽 밖 · ①15 · ④21–④24)은 건드리지 않는다 — ①8 의 :197 주석 한 줄 · ①13 의 받는 쪽 단언 넷은 표가 든 고침이다. 고칠 파일 밖에서 바꾸는 것은 spec-distill 주석 둘 · `docs/removed-tests.md` · 설계문서 `## 미룸`(K1)뿐이다. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **보안 확인**(표 「보안 확인이 섞였는가」 칸의 줄 범위 — ①15 의 :311 · :387 포함)은 첫째 · 넷째 줄로 지우거나 줄이지 않는다. 옮기거나 고친 보안 확인은 변이 넷과 양성 대조를 구현 보고에 싣는다(`docs/testing.md` 「망가뜨려 보기」). 고치기 전에 그 파일의 「둠」 행 보안 범위를 HEAD 에서 다시 열고, 과제가 그 줄을 건드리지 않았음을 `git diff` hunk 로 보고한다.
- **변이 견주기의 꼴.** 사본은 `git archive <커밋> | tar -x -C "$TMPDIR/e4-pr5b/<이름>"` 로 뜬다(작업 트리를 고치지 않는다). 옛 = 그 과제의 고치기 전 커밋, 새 = 고친 커밋. 같은 변이를 같은 글자로 건다 — 변이 자리가 0개 · 둘 이상이면 무효로 보고 자리를 고친다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`. 기대: 옛 ✗ ⇒ 새 ✗. 변이 없는 사본은 둘 다 실패 0(양성 대조). 옛만 잡는 변이가 나오면 그 단언을 받는 쪽 테스트로 옮겨 다시 견주고 보고에 적는다(받는 쪽이 이 PR 의 파일이 아니면 멈추고 보고).
- **옮기기만 한 비보안 확인**은 옮긴 뒤 사본에서 그 확인이 지키던 코드 · 문장을 한 번 망가뜨려 ✗ 를 본다. **줄인 확인**은 남긴 뜻 낱말이 든 문장을 지운 사본에서 ✗ 를 한 번 본다. 줄인 단언은 줄이기 전과 같은 창(절 · 펜스 · 표지 사이)에서 문다.
- **기록 줄**은 `docs/removed-tests.md` 머리 꼴 그대로: `- 2026-11-29 · <테스트 파일[ · 케이스]> · 지키던 것: <표 칸> · 판정: <「값 대비 비용」 의 어느 줄> · 지금 지키는 것: <경로 | 없음 — 받아들임> · PR #<번호>`. 날은 지운 커밋의 날이다(계획을 쓴 날 2026-11-29 — 뒤 날에 지우면 그날). `## 항목` 끝에 붙인다. 옮긴 합침과 줄임은 줄을 남기지 않는다. 이 PR 의 줄은 열(①2 하나 · ①5 넷 · ①10+②18 하나 · ①14 하나 · ①16 하나 · 표 밖 1 하나 · 표 밖 2 하나).
- 새 파일을 만들지 않는다(사본 확인은 그 준비물을 쓰는 테스트 파일 안). 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755.
- 판을 올리지 않는다 — 바뀌는 파일이 `plugins/*/tests/` · `docs/` 뿐이어야 한다(CLAUDE.md 판 올림 규칙의 제외). `plugin.json` · `CHANGELOG.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `docs/testing.md` 를 바꾸지 않는다.
- bash 3.2: 연관 배열 · `${v,,}` 없음. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}`. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구 셸은 zsh — 파이프 종료 코드는 `bash -c` 안에서. python 파일 읽기 · 쓰기에 `encoding="utf-8"`. git 경로 꼴은 `'plugins/*/tests/*'`(`'plugins/*/tests'` 는 0건).
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일 · 받는 쪽 · 그 파일을 읽는 레포 락만 돈다. AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-qg-b --wait 7200 -- bash "$TMPDIR/e4-pr5b/time.sh" <목록 파일> <결과 tsv>`. `time.sh` 는 PR 5a 의 것(`…/files/tmp/e4-impl-qg/e4-pr5/time.sh` — 목록 파일마다 `/usr/bin/time -p` 로 한 번 · `real` 초 · rc · 시작 · 끝 부하)을 복사해 쓴다. 지휘자가 dispatch 에 다른 잠금 명령을 주면 그것을 따른다. 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다.
- git: 커밋은 pathspec 으로만(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(qg): …` — 설명은 한국어). 본문 끝 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>`. 금지: `git stash` · `git checkout --` · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git. 변이 전에는 커밋해 둔다. 격리 자리의 셸이 복합 명령을 막으면 스크립트 파일로 써서 `bash <파일>` 로 돈다.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-qg-b`)이고 기준값 · 보고 · 사본은 그 아래 `e4-pr5b/` 에 둔다. 진행 원장 사본도 거기에 둔다(worktree 가 세션 재개에 사라질 수 있다).
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus. 주석만 덜기 · 단순 지움 · 재기만 하는 걸음은 Sonnet 을 허락한다(과제 머리에 표시). 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 쓴 테스트 코드 · 계획이 정한 변이」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 표 · 다시 읽은 것 · 근거).

## Review Focus

1. **복사한 리포의 index stat 이 낡는다.** `cp -R` · `copytree` 사본은 inode · ctime 이 달라 `git diff-files` 류 plumbing 이 추적 파일을 바뀐 것으로 볼 수 있다 — 사본 확인이 `git diff-files --quiet` 0 을 잰다(K4). 0 이 아니면 진입점이 사본마다 `git update-index -q --refresh` 를 부른다(과제 3 · 4 · 5).
2. **사본이 견본을 가리킨다.** 사본 R 의 `origin` 이 견본 A 를 가리키거나, 사본의 `.git` 에 견본 절대 경로가 박히면 케이스끼리 상태가 샌다 — 사본 확인이 `remote get-url` 과 `grep -rlF <견본 경로>` 0 을 잰다(과제 3 · 4 · 5).
3. **한 시험이 견본을 고친다.** 견본에 커밋 · worktree 를 더하는 시험이 있으면 뒤 시험이 고친 견본을 받는다 — 셸은 케이스 목록 맨 끝의 사본 확인, python 은 `tearDownModule` 의 견본 지문 대조가 잡는다(과제 3 · 4 · 5).
4. **받는 쪽 단언이 옮김 뒤 공허하다.** 옮긴 글자 · 토큰이 받는 쪽에서 다른 갈래 · 다른 펜스와 맞아 늘 통과하면 옮김이 이빨을 잃는다 — 옮긴 단언마다 그것만 잡는 망가뜨림으로 ✗ 를 본다(과제 6 · 7 · 13).
5. **줄인 낱말이 창 밖에서 맞는다.** 뜻 낱말로 줄인 단언을 파일 전체에 대고 물면 다른 절의 같은 낱말로 통과한다 — 줄이기 전의 창 변수(`$fv` · `$E3` · `section …`)를 그대로 쓰고, 그 창의 문장을 지운 사본에서 ✗ 를 본다(과제 9–12 · 14).

---

## 파일 표

`plugins/quality-gates/tests/` 기준(다른 폴더는 레포 기준).

| 파일 | 맡는 일 | 과제 |
|---|---|---|
| `plugins/spec-distill/tests/test_brief_review_meta.sh:21` · `plugins/spec-distill/tests/test_readme_sync.sh:14` | 지운 `test_artifact_metadata.sh` 를 가리키는 주석 구절 덜기 | 1 |
| `test_review_diff.sh` | ①1 견본 복사 · ①2 되풀이 지움 · 사본 확인 | 3 |
| `test_intent_critic.py` | ①3 견본 복사(새 진입점 둘) · ①4 · 표 밖 1 · ①5 · ②17 | 4 · 6 · 7 · 8 |
| `test_intent_wide.py` | ①6 견본 복사 | 5 |
| `test_intent_return.py` | ①4 · ①13 받는 쪽 글자 넷 | 6 |
| `test_pipeline_verdict_wiring.sh` | ①8 :197 주석 · ①9 줄임 | 9 |
| `test_plain_readme.sh` | ①10 · ②18 지움 | 10 |
| `test_governance_no_capability_caps.sh` | ①11 · ②19 줄임 | 11 |
| `test_critiquing_artifacts_skill.sh` | ①14 줄임 · README 지움 · 표 밖 2 | 12 |
| `test_e2e_docs.sh` · `test_differential_procedure.sh` | ③20 옮김 · ①16 지움 · 줄임 | 13 · 14 |
| `docs/removed-tests.md` | 사라진 확인마다 한 줄(열) | 3 · 7 · 6 · 10 · 12 · 14 · 17 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 합침 충돌 풀이 · `## 미룸`(K1) | 1 · 17 |

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`receivers.txt`): `test_intent_handed.py` · `test_other_teams.py` · `test_topic_scope_wiring.sh` · `test_verdict_no_reread.sh` · `test_angle_coverage.sh` · `test_plain_qg_templates.sh` · `test_publish_surface_removed.sh` · `test_artifact_path_auth.sh` · `test_intent_critic_wiring.sh` · `test_entry_safety_e1_e6.sh` · `test_guards_coverage_bidirectional.sh` · `shared/tests/test_switch_tables.sh` · `shared/tests/test_cost_disclosure.sh` · spec-distill 둘.

---

### Task 1: #352 관문 · main 합침 · spec-distill 주석 둘 · 줄 번호 다시 맞추기

**Model:** Opus(합침 충돌 풀이) — Step 4 주석 덜기만 떼면 Sonnet 허락.

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md`(충돌만) · `plugins/spec-distill/tests/test_brief_review_meta.sh:21` · `plugins/spec-distill/tests/test_readme_sync.sh:14`

- [ ] **Step 1: #352 머지 확인(K14)** — `gh pr view 352 --json state,mergeCommit`. `MERGED` 가 아니면 **여기서 멈추고** 지휘자에게 「PR 5b 과제 1 — #352 머지 대기」 를 보고한다(다른 과제로 가지 않는다). `MERGED` 면 `git fetch -q origin` 뒤 `git merge-base --is-ancestor <mergeCommit> origin/main` → 0.
- [ ] **Step 2: #346 확인** — `gh pr view 346 --json state,mergeCommit`. `MERGED` 면 표 「(나)」 다섯 줄대로 줄 번호를 그 main 에서 다시 맞출 것을 Step 5 에 적어 둔다(①1 · ①2 · ④21 의 :558 뒤 +27 · ①3 · ①5 · ②17 의 `_out` · `_filter_rd` 밀림 · ①15 · ③20 의 heredoc 표지 `QG_ARGS_<축>_<8 hex>` · ①16 의 :332 새 문장 · ③20 의 지우는 줄 :73–78).
- [ ] **Step 3: 합친다** — `git merge --no-edit origin/main`. 설계문서 충돌은 `merge-order-notes.md` 풀이로: 미룸 표는 모든 행을 한 표에(먼저 머지된 쪽 행이 위 · 표 안 빈 줄 없음) · `## 판정` 은 하나(`###` 은 머지된 차례로) · `## 구현 대조 — ` 는 계획마다 한 절 · 지휘 기록은 날짜 차례이고 이 브랜치의 「판정 표 승인 · 2026-11-29 · PR 5b」 줄은 main 의 2026-11-29 줄들 뒤(K11). 확인: `grep -c '^## 판정$'` = 1 · `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 구현 대조 — '` 가 `git show origin/main:<설계문서>` 의 같은 수와 같다 · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 없음. `docs/removed-tests.md` 는 이 브랜치에 줄이 없어 충돌이 없어야 한다 — 나면 main 쪽을 그대로 둔다. 다른 파일 충돌은 표에 닿는지 보고 고치기 전에 보고한다.
- [ ] **Step 4: spec-distill 주석 둘** — `test_brief_review_meta.sh:21` 과 `test_readme_sync.sh:14`(줄을 넘으면 :15 까지)의 「(qg 쪽 … test_artifact_metadata.sh 와 동형 …)」 구절만 지운다 — 그 주석의 나머지 뜻은 그대로. 둘 다 돌려 Pass 가 합치기 전과 같다. `git grep -n -F test_artifact_metadata.sh -- 'plugins/*/tests/*' 'shared/tests/*'` → 0건(양성 대조: 같은 명령이 `test_detect_codex.sh` 를 `-F test_detect_codex.sh` 로 찾는다). 커밋 `test(spec-distill): 지운 qg 테스트를 가리키는 주석 둘을 덜어 낸다`.
- [ ] **Step 5: 표의 자리를 다시 연다(AC6)** — 24행과 표 밖 둘이 든 줄 번호(고칠 줄 · 보안 범위 · 받는 쪽)를 합친 HEAD 에서 열어 `anchors.tsv`(행 · 표의 번호 · 지금 번호 · 같은 글인가)에 적는다. 이미 아는 어긋남: ③20 받는 쪽 목록은 표 :160 → main :156(`for ax in synth.out …`). 글이 달라진 자리가 있으면 그 행을 고치기 전에 BLOCKED 로 올린다. 고칠 파일 목록 `files-B.txt`(파일 표의 11개 qg 테스트)가 표의 첫 칸과 표 밖 둘에만 나오는지 본다.

---

### Task 2: 기준값 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만).

**Files:** 없음(`$TMPDIR/e4-pr5b/`)

- [ ] **Step 1: 기준값** — `files-B.txt` · `receivers.txt` 를 하나씩 돌려 출력을 `before/<이름>.out`, 끝 Total/Pass(unittest 는 `Ran N` · `OK`)를 `before-totals.tsv` 에. python 은 `-v` 로도 한 번 돌려 시험 이름 · 결과를 `before/<이름>.v`(K3 의 대조 자료). 실패가 있으면 이름을 적는다.
- [ ] **Step 2: 작업 트리** — 돌린 뒤 `git status --porcelain` 이 비었는지 본다. 비지 않으면 그 테스트와 경로를 적고 `git restore --source=HEAD -- <경로>` 로 되돌린 뒤 보고한다(`test_intent_return.py` 는 고정 레포에 커밋 · reset 하는 시험이 있다).
- [ ] **Step 3: 앞 시간(K13)** — `files-B.txt` 를 Global Constraints 의 잠금 명령으로 `before-times.tsv` 에.

---

### Task 3: review_diff — 견본 복사 · 되풀이 지움(①1 · ①2 · 보안)

**Model:** Opus.

**Files:** Modify `test_review_diff.sh`(`mkfix` :28 · :290–292 · `case_registered_worktree_only_not_degraded` :670–682 와 목록의 이름 · 사본 확인 케이스) · `docs/removed-tests.md`

**Interfaces:**
- Produces: `mkfix` 계약 그대로(지금 채우는 전역 그대로). 안에서는 파일에 한 번 지은 A/R 견본(`_RD_TPL` — 파일 trap 이 지운다)을 케이스마다 새 `mktemp -d` 에 `cp -R` 하고 사본 R 의 `origin` 을 사본 A 로 `git remote set-url`. 견본에는 worktree 를 등록하지 않는다(표 ①1 조건 셋). A 에 커밋을 더하는 `case_keep_batches`(:883)는 사본 A 에서 그대로.

- [ ] **Step 1: 옛 커밋** — `B3=$(git rev-parse HEAD)`.
- [ ] **Step 2: 사본 확인을 쓴다(K4)** — `case_mkfix_copies_are_isolated` 를 케이스 목록 **맨 끝**에: `mkfix` 두 번 — 첫 사본의 R 에 커밋을 더해도 둘째 사본에 없고(`git cat-file -e` 실패) · `git -C "$R" remote get-url origin` 이 그 사본의 A · R · A 의 `.git` 에서 `grep -rlF "$_RD_TPL"` 0건 · 사본 R 에서 `git diff-files --quiet` rc 0 · 견본의 `git worktree list --porcelain` 의 `worktree ` 줄이 하나. 돌려 통과(지금은 새로 지어서).
- [ ] **Step 3: 견본 복사를 넣는다** — 위 Interfaces. 사본에서 `set-url` 을 지워 Step 2 ✗ 를 본다.
- [ ] **Step 4: 지우기 전 짝 상태** — `case_other_session_worktree_degraded` 의 양성 짝(:818–826)이 지울 케이스와 같은 상태(같은 create-baseline · 같은 세션 접미 · degraded no · self_state 1 · `worktree` 알림 없음)인지 열어 본다. 다르면 멈추고 보고.
- [ ] **Step 5: 지운다** — `case_topic_uses_boundary_tree` 끝의 rc 2 되풀이(:290–292 — :377–381 은 남긴다) · `case_registered_worktree_only_not_degraded`(:670–682)와 목록의 이름. 돈다: Fail 0 · Total = 기준값 − 지운 단언 수 + 사본 확인 단언 수. `test_topic_scope_wiring.sh` 는 기준값과 같다. 보안 범위(:103–145 · :420–472 · :498–644 · :797–882 · :945–1158 · :1238–1301)의 ok 줄 글이 기준값 출력과 같다(K3 — 줄이 지운 둘만큼만 다르다).
- [ ] **Step 6: 커밋** — `test(qg): review-diff 테스트가 픽스처를 한 번 지어 복사하고 되풀이 확인을 던다`.
- [ ] **Step 7: 변이 견주기(K10)** — 옛 = `$B3`(지울 케이스), 새 = HEAD(남는 짝 :818–826). `plugins/quality-gates/scripts/review-diff.sh` 의 `is_registered_wt`(:263–275)에: 삭제(물리 경로가 같을 때 참을 돌려주는 줄) · 추가(함수 첫 줄 `return 1`) · 반전(그 경로 비교 `=` → `!=`) · 형태(`pwd -P` 를 지워 글자 경로로 견줌). 기대: 옛 ✗ ⇒ 새 ✗. 양성 대조. 표를 보고에.
- [ ] **Step 8: 기록 한 줄 · 커밋** — 「rc 2 되풀이 · 등록 worktree 짝」(둘째 줄 · 지금 지키는 것: `plugins/quality-gates/tests/test_review_diff.sh`(:377–381 의 rc 2 · `case_other_session_worktree_degraded` 양성 짝)). `docs(test): review-diff 의 지운 되풀이 확인을 기록한다`.

---

### Task 4: intent_critic — 견본 복사(①3)

**Model:** Opus.

**Files:** Modify `test_intent_critic.py`(`_git_repo` · `_origin_repo` 옆 새 진입점 · 부르는 자리 16 · 사본 확인 · `tearDownModule`)

**Interfaces:**
- Produces: `_git_repo_copy(root: str) -> str` · `_origin_repo_copy(root: str) -> str`(K5) — 모듈에서 처음 부를 때 `tempfile.mkdtemp()` 아래에 `_git_repo` · `_origin_repo` 로 견본을 한 번 짓고, 부를 때마다 `shutil.copytree(견본, root, symlinks=True, dirs_exist_ok=True)` 로 복사한 뒤 `root` 를 돌려준다(옛 둘과 같은 반환). `_template_fingerprint(path: str) -> tuple` — (HEAD sha · `status --porcelain --untracked-files=all` 출력 · `.git` 밖 상대 경로 정렬 목록). `tearDownModule()` 이 견본마다 지은 때의 지문과 지금 지문을 견줘 다르면 `AssertionError`, 그 뒤 견본을 지운다. `_git_repo` · `_origin_repo` 는 그대로(import 하는 넷이 쓴다).

- [ ] **Step 1: 사본 확인을 쓴다(K4)** — `TestTemplateCopy.test_copies_are_isolated`: 두 진입점마다 사본 둘 — 한쪽에 커밋 · 파일을 더해도 다른 쪽에 없고 · 사본 `.git` 아래 어느 파일에도 견본 절대 경로 바이트가 없고(`Path.rglob` + `read_bytes`) · `git diff-files --quiet` rc 0. `_origin_repo_copy` 사본의 `docs/link.md` 가 링크이고 `old.md` 를 가리킨다. 돌려 통과.
- [ ] **Step 2: 구현 · 실패를 본다** — 새 진입점과 `tearDownModule` 을 넣고 이 파일 안의 `_git_repo(` · `_origin_repo(` 부름을 새 것으로 바꾼다(import 하는 파일은 고치지 않는다). 사본에서 copytree 대신 견본 경로를 그대로 돌려주게 망가뜨려 Step 1 ✗, 한 시험이 견본에 커밋하게 망가뜨려 `tearDownModule` 오류를 본다.
- [ ] **Step 3: 돈다** — `python3 test_intent_critic.py` → 시험 수 = 기준값 + 1, OK. import 하는 넷(`test_intent_wide.py` · `test_intent_return.py` · `test_other_teams.py` · `test_intent_handed.py`) OK · `test_intent_critic_wiring.sh` 기준값과 같다. 보안 범위(:217–538 · :593–630 · :1266–1284 · :2473–2558 · :2559–2664 · :2973–3148)의 `-v` 줄이 기준값과 같다(K3).
- [ ] **Step 4: 커밋** — `test(qg): 의도 점검 시험이 git 레포를 한 번 지어 복사해 쓴다`.

---

### Task 5: intent_wide — 견본 복사(①6)

**Model:** Opus.

**Files:** Modify `test_intent_wide.py`(`_wide_repo` :48 옆 진입점 · `TestWidePrepare` · `TestOriginTimeout` 의 부름 · `_WideRun._prepare` :1002–1009 · 사본 확인 · `tearDownModule`)

**Interfaces:**
- Consumes: 과제 4 의 `tic._git_repo_copy(root) -> str`(`_WideRun._prepare` 의 리뷰 트리) · `tic._template_fingerprint`.
- Produces: `_wide_repo_copy(root: str) -> str` — 과제 4 와 같은 꼴(모듈 견본 + 부를 때마다 copytree · 이 파일의 `tearDownModule` 이 지문 대조). subTest 안 tearDown/setUp(:562–571)은 그대로 — 그 안의 짓기만 복사로 바뀐다. `TestReadSides` · `TestDifferentialShape` 는 대상 밖.

- [ ] **Step 1: 사본 확인을 쓴다** — `TestWideTemplateCopy.test_copies_are_isolated`: 과제 4 Step 1 과 같은 단언(이 파일의 견본으로). 통과.
- [ ] **Step 2: 구현 · 실패를 본다** — 위 Interfaces. 사본에서 견본 경로를 그대로 돌려주게 망가뜨려 Step 1 ✗.
- [ ] **Step 3: 돈다** — 시험 수 = 기준값 + 1, OK. 보안 범위(:155–253 · :623–640 · :772–827 · :1059–1118 · :1259–1267 · :1420–1425)의 `-v` 줄이 기준값과 같다(K3). 시험이 트리에 링크 · worktree · 커밋을 더하므로 사본은 시험마다다 — `tearDownModule` 이 오류 없이 끝난다.
- [ ] **Step 4: 커밋** — `test(qg): 넓게 보는 리뷰 시험이 리포를 한 번 지어 복사해 쓴다`.

---

### Task 6: TestGate 옮김 · 은퇴 스위치 시험 지움(①4 · ①13 · 표 밖 1 · 보안)

**Model:** Opus.

**Files:** Modify `test_intent_return.py`(`test_skip_and_fail_codes` :77–90) · `test_intent_critic.py`(`TestGate.test_paths` :1162–1177 · `test_tree_failed_writes_return_block` :1179–1185 · `test_retired_switches_do_not_skip` :1148–1160) · `docs/removed-tests.md`

- [ ] **Step 1: 받는 쪽 글자 넷(K9)** — `test_skip_and_fail_codes` 의 `cases` 네 갈래에 기대 결과 줄을 글자로 더하고 `self.assertEqual(tic._last(p), <그 줄>)` 를 단다: `intent-critic — 건너뜀(멈춘 실행)` · `intent-critic — 건너뜀(작은 수정 — trivia)` · `intent-critic — 건너뜀(리뷰할 diff 없음)` · `intent-critic — 리뷰 트리를 만들지 못함`. 넷을 `references/intent-critic.md:38–39` 와 대조했다고 보고에 적는다. 돌려 통과.
- [ ] **Step 2: 실패를 본다** — 사본에서 `scripts/intent_critic.py` `GATE_SKIPS` 의 aborted 줄 「건너뜀(」 을 「건너뜀 (」 로 → 새 단언 ✗. 같은 변이에서 옛 `TestGate.test_paths` 도 ✗ 인지 적는다.
- [ ] **Step 3: TestGate 두 케이스를 지운다** — `test_paths` · `test_tree_failed_writes_return_block`. final 갈래는 `test_retired_switches_do_not_skip` 과 `test_intent_return.py` `test_retired_switches_do_not_skip_gate`(:92–103)가 잰다. 두 파일 · import 하는 셋 OK. 커밋 `test(qg): 의도 점검 gate 결과 줄을 받는 쪽에서 글자로 재고 겹친 케이스를 지운다` — `B6=$(git rev-parse HEAD)`.
- [ ] **Step 4: 은퇴 스위치 시험을 지운다(표 밖 1)** — `test_retired_switches_do_not_skip`. `KILL` 상수는 `test_intent_return.py` 가 `tic.KILL` 로 쓰므로 남긴다 · `GLOBAL_KILL` 은 `git grep -n GLOBAL_KILL -- 'plugins/*/tests/*'` 에 다른 쓰임이 없을 때만 지운다. 돈다. 커밋 `test(qg): 받는 쪽에 다 든 은퇴 스위치 gate 시험을 지운다`.
- [ ] **Step 5: 변이 견주기(K10 · 보안 — 끄는 스위치를 읽지 않음)** — 옛 = `$B6` 의 `test_intent_critic.py`(`test_retired_switches_do_not_skip`), 새 = HEAD 의 `test_intent_return.py`(`test_retired_switches_do_not_skip_gate` · `test_skip_and_fail_codes`). `scripts/intent_critic.py` `cmd_gate`(:391–399)에: 삭제(`print("intent-gate: run")` 줄) · 추가(함수 첫 줄에 `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` 이 `"1"` 이면 건너뜀 줄을 내고 0 을 돌려주는 갈래) · 반전(final 조건을 `args.path == "final" or os.environ.get("DEVBREW_QUALITY_GATES_DISABLE") == "1"` 로 — 켠 환경의 trivia 가 실행 줄을 냄) · 형태(추가 갈래가 읽는 이름을 `DEVBREW_QUALITY_GATES_DISABLE` 로). 기대: 옛 ✗ ⇒ 새 ✗. 양성 대조. 표를 보고에.
- [ ] **Step 6: 기록 한 줄(K6) · 커밋** — 표 밖 1(둘째 줄 · 지키던 것: 은퇴한 의도 점검 끄기 · 통째 끄기를 켜도 gate 가 final 에서 실행 줄을 내고 trivia 는 평소 건너뜀 줄을 낸다 · 지금 지키는 것: `plugins/quality-gates/tests/test_intent_return.py`(test_retired_switches_do_not_skip_gate · test_skip_and_fail_codes)). ①4 는 옮긴 합침이라 줄이 없다. `docs(test): …`.

---

### Task 7: 판정 미룸이던 행 — 지움 넷 · 옮김 둘(①5)

**Model:** Opus.

**Files:** Modify `test_intent_critic.py`(TestRender :2066–2072 · TestRecordSilentDrops :2309 · :2318–2325 · :2327–2329 · TestRecordUnreadAnswers :2377–2387 · :2402–2407 · :2436–2442) · `docs/removed-tests.md`

- [ ] **Step 1: 「한 번」 단언을 옮긴다** — `test_wrong_id_header_is_disclosed` 의 :2309 `self.assertIn(notice, self._rendered())` 를 `self.assertEqual(self._rendered().count("- " + notice + "\n"), 1)` 로. 돌려 통과. 사본에서 그 공시를 result.md 에 두 번 쓰게 망가뜨려 ✗(옛 :2386 도 ✗ 인지 적는다).
- [ ] **Step 2: missing_plan 단언 둘을 옮긴다** — `test_missing_plan_marks_answered_question`(:2436–2442)의 `RECORD_FAILED % (1, reason)` 과 실패 표지가 그 질문 하나뿐이라는 단언을 `TestRecordSilentDrops.test_missing_plan_in_pr_is_disclosed`(:2318–2325)에 더한다(그 클래스에 `_failed_ids` 가 없으면 같은 읽기를 그 자리에 쓴다 · 1질문 fixture 라 「답한 질문에만」 은 설정 못 읽음 갈래가 같은 `if blocked:` 길로 잰다). 돌려 통과. 사본에서 `if blocked:` 길이 실패 표지를 쓰지 않게 망가뜨려 ✗.
- [ ] **Step 3: 지운다** — `test_render_wrong_choice_counted` · `test_blank_input_has_no_drop_notice` · `test_no_header_matched_leaves_questions_unanswered` · `test_text_before_the_first_header_leaves_the_other_unanswered` · `test_missing_plan_marks_answered_question`. 둠 여섯(표 ①5 끝)은 그대로. #346 이 먼저 머지됐으면 옮긴 셋을 새 `_out` 위에서 한 번 더 돌린다.
- [ ] **Step 4: 돈다** — `test_intent_critic.py` · `test_intent_return.py` OK · 시험 수 = 과제 6 뒤 − 5.
- [ ] **Step 5: 기록 넷 · 커밋** — 표 ①5 「기대는 곳」 의 넷 그대로(wrong_choice_counted → `test_intent_return.py` test_result_line_counts_match_states · test_wrong_choice_is_bool_text / no_header_matched → `test_intent_return.py` test_unknown_number_only_disclosed · `test_intent_critic.py` test_wrong_id_header_is_disclosed / text_before_the_first_header → `test_intent_return.py` test_stray_text_does_not_fail_others / blank_input → `test_intent_critic.py` test_question_without_any_answer_text_stays_unanswered) — 판정 둘째 줄. `test(qg): 의도 점검 기록 · 렌더 시험의 겹친 케이스를 지우고 남은 단언을 옮긴다`.

---

### Task 8: TestFilteredListed — 15변형을 단위 확인으로(②17)

**Model:** Opus.

**Files:** Modify `test_intent_critic.py`(`TestFilteredListed.test_mode_file_with_other_text_falls_back_to_the_argument` :2795–2805)

- [ ] **Step 1: 내린다** — 15변형(`bad` 튜플)은 세션 폴더에 그 글의 `review-i<N>.mode` 를 써 두고 `ic._review_mode(rd)` 가 `None` 인지 subTest 로 본다(CLI 없음). CLI 끝에서 끝(filter · render)은 대표 둘(`"garbage\n"` · BOM 붙은 글)만 지금 단언 그대로 남긴다.
- [ ] **Step 2: 실패를 본다** — 사본에서 `scripts/intent_critic.py` `_review_mode`(:1095)가 읽은 글을 `.strip()` 한 뒤 견주게 망가뜨려 단위 subTest ✗ · 대표 둘도 하나 이상 ✗ 인지 적는다.
- [ ] **Step 3: 돈다 · 커밋** — 시험 수 그대로 · OK · 그 시험의 시간을 `-v` 와 `time` 으로 한 번(표: 2.91초 → 약 0.4초). `test(qg): 모드 파일 판독 15변형을 함수 확인으로 내리고 CLI 는 대표 둘만 남긴다`(셋째 — 기록 줄 없음).

---

### Task 9: pipeline_verdict — :197 주석 · 끝 한 줄 · Step 4.5 줄임(①8 · ①9)

**Model:** Opus.

**Files:** Modify `test_pipeline_verdict_wiring.sh:197,351-353,363`

- [ ] **Step 1: 주석** — :197 을 지키는 것 한 문장(「보안 각도 부재는 탐지 0 이어도 not-certified 다」)으로 — 단언 줄 · 케이스 이름 `case_security_switch_…` 은 그대로(보안 범위 :196–211 안이라 주석만).
- [ ] **Step 2: 줄인다(넷째)** — :351–353 의 문장 전체 `endc` 대조를 같은 창(`$fv`)에서 뜻 낱말 단언으로: 「막는 지적이나 차등 defect 가 있으면」 · 「`(없음)` 이면」 과 「내지 않는다」. :363 의 줄 전체 정규식은 Step 4.5 창 안에서 「판정이 무엇이든」 · 「e2e」 · 「묻지 않는다」 를 무는 단언으로.
- [ ] **Step 3: 실패를 본다** — 사본에서 SKILL `## Final verdict` 의 끝 한 줄 조건 문장을 지워 ✗ · Step 4.5 「그다음」 줄을 지워 ✗.
- [ ] **Step 4: 돈다 · 커밋** — Fail 0 · Total 그대로(단언 수가 바뀌면 그 수를 적는다) · `test_angle_coverage.sh` · `test_guards_coverage_bidirectional.sh` 기준값과 같다. `test(qg): 판정 배선 테스트의 문장 전체 대조를 뜻 낱말로 줄인다`.

---

### Task 10: plain_readme — README 글자 단언 지움(①10 · ②18)

**Model:** Sonnet 허락(단순 지움) · 리뷰 Opus.

**Files:** Modify `test_plain_readme.sh` · `docs/removed-tests.md`

- [ ] **Step 1: 지운다** — :16–40(첫 문단 · 쓰는 법 표 · 「친다」 칸 · 옛 「사용」 · 흐름 문단 — :31–32 주석 포함) · :43–45 · :47–48 과 `flat_rm` · `case_readme_one_pass`(:50–77) · `case_readme_limits_one_pass`(:79–87) · `case_readme_rows_10_26_32` 의 :91–112 · :116–117. 남긴다: :41–42(Principles Instantiated) · :113–115(review-diff.sh 칸 수 · 머리 주석).
- [ ] **Step 2: 남는 둘의 자리(K12)** — :113–115 를 :41–42 옆 맨 위 단언 줄로 옮기고 빈 케이스와 실행 루프(:120–122)를 지운다. 머리 주석 :4–6 은 남는 것(원칙 절 제목 · review-diff.sh printf 11칸과 머리 주석 일치)을 말하는 문장으로. `# guards: plugins/quality-gates/README.md` 는 :41–42 가 남아 그대로.
- [ ] **Step 3: 돈다** — Fail 0 · Total 4(:41–42 둘 · :113–115 둘) · `test_guards_coverage_bidirectional.sh` · `test_publish_surface_removed.sh` · `test_plain_qg_templates.sh` 기준값과 같다.
- [ ] **Step 4: 기록 한 줄 · 커밋** — ①10 · ②18 한 줄(첫째 줄 · 지키던 것: 표 ①10 · ②18 칸 · 지금 지키는 것: 없음 — 받아들임). `test(qg): README 문단 · 문장을 무는 단언을 지운다`.

---

### Task 11: governance — 확정 문안 핀 · 규칙 문장 핀을 뜻 낱말로(①11 · ②19)

**Model:** Opus.

**Files:** Modify `test_governance_no_capability_caps.sh:133-149,267-273`

- [ ] **Step 1: 등호를 던다(①11)** — `FIXED_CLAUDE` · `FIXED_P22_1` · `FIXED_P22_2`(:144–149) · `STATE_LINE` · `SWITCH_LINE`(:270–273)의 줄 전체 등호를 던다. 조건 ①: 바로 위 부분 단언(:133–135 · :139–140 · :267–269)이 같은 줄의 낱말을 이미 무는 상수는 새 단언을 더하지 않는다. 조건 ②: STATE_LINE 의 「**Secret 기록 금지**」 · 「마지막 경로 성분의 링크를 따라가지 않는다」 와 SWITCH_LINE 의 「끄기 변수는 보안 컨트롤이다」 · 「무시할 수 없고」 는 그 글머리 줄(`cline`) 창 안의 contains 단언으로 남긴다. 무는 낱말이 없게 되는 상수(예: FIXED_P22_2)는 그 규칙의 가장 짧은 낱말 하나를 같은 줄 창에서 문다.
- [ ] **Step 2: 줄인다(②19)** — 한 문장 전체를 무는 contains(:133–135 · :140)를 뜻 낱말로. 이미 구절 단위(:139 `cost_class: high` 등) · AC8a · AC8e 스캔(:49–125) · 끝의 F7 AC25 덩이(:362–377)는 둔다.
- [ ] **Step 3: 실패를 본다** — 사본에서 CLAUDE.md 의 「지출 승인을 묻지 않는다」 가 든 문장을 지워 ✗ · 같은 사본에서 STATE_LINE 의 「마지막 경로 성분의 링크를 따라가지 않는다」 구절을 지워 ✗ · P22 쪽 하나 더.
- [ ] **Step 4: 돈다 · 커밋** — Fail 0. `test(qg): 규칙 문서 확정 문안의 바이트 핀을 뜻 낱말로 줄인다`(넷째 — 기록 줄 없음).

---

### Task 12: critiquing — E3 문장 줄임 · README · 짝 없는 부재 락(①14 · 표 밖 2)

**Model:** Opus.

**Files:** Modify `test_critiquing_artifacts_skill.sh:59-76,215,238-251` · `docs/removed-tests.md`

- [ ] **Step 1: 줄인다(넷째)** — 문장 전체 단언 :59 · :64 · :66–67 · :238–239 · :241 · :251 을 같은 창(`$E3` · `$(cat "$S")`)의 뜻 낱말로. :66 은 「대상 파일 내용이 바깥 프로그램에 넘어간다」 를 남긴다. 라벨(:61–63 · :68)은 그대로 · 부재(:65 · :70–73 · :242)는 짧은 양성 짝과 함께 남긴다 · :231 · :250 은 보안 범위(①12)라 건드리지 않는다.
- [ ] **Step 2: 지운다** — README 두 단언(:75–76) · 표 밖 2 :215(`critique skipped|critique mode disabled` 부재).
- [ ] **Step 3: 실패를 본다** — 사본에서 SKILL E3 의 범위 질문 문장 · 「내줌」 문장을 하나씩 지워 ✗.
- [ ] **Step 4: 돈다** — Fail 0 · `test_artifact_path_auth.sh` · `shared/tests/test_cost_disclosure.sh` 기준값과 같다 · 보안 범위(:9 · :142–184 · :189–205 · :217–236 · :246–250)가 diff hunk 밖.
- [ ] **Step 5: 기록 둘 · 커밋** — README 두 단언(첫째 · 없음 — 받아들임) · 표 밖 2(첫째 줄 · 지키던 것: 못 댐 — 양성 짝이던 E0 메시지가 은퇴로 사라졌다 · 없음 — 받아들임). `test(qg): 문서 비평 skill 테스트의 E3 문장 단언을 뜻 낱말로 줄이고 README · 짝 없는 부재 단언을 지운다`.

---

### Task 13: differential → e2e_docs — `new_failures:` 부재 옮김(③20 · 보안처럼)

**Model:** Opus.

**Files:** Modify `test_e2e_docs.sh:156`(받는 쪽 목록) · `test_differential_procedure.sh:72-77`

- [ ] **Step 1: 옛 커밋 · 틈을 본다** — `B13=$(git rev-parse HEAD)`. `$B13` 사본 둘을 떠 SKILL `final-verdict` 펜스 안 결과 줄 검사 뒤에 `NF=${D_LINE##*new_failures: }` 한 줄을 더한다 → 옛 `test_differential_procedure.sh` ✗ · 지금 `test_e2e_docs.sh` ✓(받는 쪽이 못 잡는 틈 — 보고에).
- [ ] **Step 2: 받는 쪽에 더한다** — `case_final_verdict_goes_through_verdict_py_with_e2e` 의 부재 목록(`for ax in synth.out … eval`)에 `new_failures:` 를 더한다(펜스 셋 모두에 걸린다 — 지금 셋 다 0회임을 확인했다). 통과. Step 1 의 변이 사본에서 새 `test_e2e_docs.sh` ✗(실패를 먼저 봄).
- [ ] **Step 3: 지운다** — `test_differential_procedure.sh` :72–77(`final` 변수와 그 단언 다섯 — :71 `fv` 는 :78–79 가 써서 남긴다). #346 이 먼저 머지됐으면 :73–78 이고 heredoc 표지가 `<<'QG_ARGS_D_<8 hex>'` 다.
- [ ] **Step 4: 돈다 · 커밋** — 두 파일 Fail 0 · `test_verdict_no_reread.sh` 기준값과 같다. `test(qg): 판정 펜스의 new_failures 재읽기 부재를 e2e 문서 테스트로 옮기고 차등 쪽 겹침을 지운다`.
- [ ] **Step 5: 변이 견주기(K10)** — 옛 = `$B13` 의 `test_differential_procedure.sh`, 새 = HEAD 의 `test_e2e_docs.sh`. SKILL `final-verdict` 펜스에: 삭제(`<<'QG_ARGS_D'` heredoc 자리 줄) · 추가(`NF=${D_LINE##*new_failures: }`) · 반전(D 결과 줄을 heredoc 대신 `< "$RD/differential.yaml"` 에서 읽음) · 형태(`"${D_ARGS[@]}"` → `${D_ARGS[*]}`). 기대: 옛 ✗ ⇒ 새 ✗. 양성 대조. 표를 보고에. 옮긴 합침이라 기록 줄이 없다.

---

### Task 14: e2e_docs — README · P4 단언 지움 · 걸음 문장 줄임(①16)

**Model:** Opus.

**Files:** Modify `test_e2e_docs.sh:252-304,306-358,380-416` · `docs/removed-tests.md`

- [ ] **Step 1: 줄일 줄을 적는다** — :306–358 · :380–416 의 `grep -cxF` 줄 전체 단언마다 「줄 → 남길 뜻 구절」 표를 보고에 쓴다. 빼는 줄: :311 · :387(①15 보안 갈래 — 사용자 답) · 부재 :410–415. 표 행 :400–405 는 선택지 낱말로. 걸음 문장은 「셋을 넘으면 셋만」 · 「선택지는 넷을 넘지 않는다」 꼴. #346 이 먼저 머지됐으면 :332 는 새 문장(「선택지가 하나면 알림만」) 기준.
- [ ] **Step 2: 지운다(첫째)** — :252–304 의 다섯 케이스(`case_AC26_P4_sentence_replaced` · `case_readme_documents_the_switches` · `case_readme_describes_the_e2e_stage` · `case_readme_states_the_e2e_limits` · `case_readme_security_paragraph_and_principle`)와 목록의 이름. 지우기 전에 케이스마다 README · 철학 문서 밖(SKILL · references · scripts)을 읽는 단언이 섞였는지 본다 — 섞였으면 멈추고 보고.
- [ ] **Step 3: 줄인다(넷째)** — Step 1 표대로 같은 창(`$s1` · `$q` …)에서.
- [ ] **Step 4: 실패를 본다** — 줄인 케이스마다 사본에서 남긴 구절이 든 reference 문장 하나를 지워 ✗.
- [ ] **Step 5: 돈다** — Fail 0 · `shared/tests/test_switch_tables.sh` · `test_plain_qg_templates.sh` 기준값과 같다 · 보안 범위(:38–70 · :88–94 · :113–122 · :136–186 · :223–228 · :360–379 · :311 · :387)가 이 과제 diff hunk 밖(과제 13 의 목록 줄 하나만 :136–186 안).
- [ ] **Step 6: 기록 한 줄 · 커밋** — README · P4 단언(첫째 · 없음 — 받아들임). `test(qg): e2e 문서 테스트의 README · 철학 단언을 지우고 걸음 문장을 뜻 구절로 줄인다`.

---

### Task 15: 이력 주석 · 꼬리표 쓸기 — 고친 파일 안에서 한 번

**Model:** Sonnet 허락(주석만) — PR 5a 에서 놓친 꼬리표가 qg 라운드마다 나와 Opus 를 권한다. 리뷰 Opus.

**Files:** 과제 3–14 가 고친 qg 테스트 11개(주석 · 독스트링 · 실패 메시지만). spec-distill 둘은 뺀다(K2).

**Interfaces:**
- Produces: `$TMPDIR/e4-pr5b/msgnorm.py <옛 파일> <새 파일>` — 종료 0 이면 둘의 차이가 주석 · 독스트링 · 단언 메시지 인자뿐이다(K8). python: `ast` 에서 독스트링과 `assert*` 호출의 `msg` 인자(키워드 `msg` 또는 그 메서드의 필수 인자 다음 위치 인자)를 빈 글로 바꾼 뒤 `ast.dump` 비교. 셸: PR 5a 의 `…/files/tmp/e4-impl-qg/e4-pr5/norm.sh`(`declare -f`)로 정규화한 두 출력을 `difflib` 로 짝지어, 다른 줄 짝마다 `ok` · `no` · `assert_*` 호출의 마지막 인자(`shlex.split`)를 뺀 나머지가 같은지 본다. 짝이 안 맞거나 그 밖이 다르면 그 줄을 찍고 1.

- [ ] **Step 1: 덜기 전 커밋** — `B15=$(git rev-parse HEAD)`.
- [ ] **Step 2: 글을 읽는 락을 찾는다** — 파일마다 `git grep -l -F <파일 이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 에서 그 파일을 글자로 읽는 테스트를 적는다. 덜 글이 그 락이 세는 글이면 덜지 않는다.
- [ ] **Step 3: 덜어 낸다(AC11 · K7)** — 언제 · 어느 PR · 라운드 · 누가만 말하는 주석과, 주석 · 메시지 · 독스트링의 결정 · 지적 · 계획 번호 꼬리표(예: `계획 R13 · R17` · `R4 Task 8` · `final-review T11` · `Review Focus 5` · `§6.5.1 9행` · `K-3 · K-7` · `F7 AC8` · `행 10 ①` · `M3`)를 던다. 꼬리표마다 `git grep -n -w <낱말> -- plugins/quality-gates/skills plugins/quality-gates/references plugins/quality-gates/scripts plugins/quality-gates/agents plugins/quality-gates/README.md` 로 제품 쪽에 나오는지 보고 나오면 둔다(예: `R24`). 둠: 단언 대상 글자 · 함수 · 케이스 이름 · `# guards:` 줄 · here-doc · 따옴표 안 대상 글. 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장은 남기고, 판정 근거인 우회 기록 주석은 지키는 것 한 문장으로(§7 RC37).
- [ ] **Step 4: 같은 동작인지 본다** — 파일마다 `python3 msgnorm.py <(git show "$B15":<파일>) <파일>` → 0. 셸 `bash -n` 통과. 독스트링을 고친 python 은 그 차이만 사람이 읽어 보고에 싣는다. 꼬리표 남은 수: 덜기 전 · 뒤에 `grep -nE '\b(R[0-9]+|K-?[0-9]+|F[0-9]+|AC[0-9]+[a-z]?|T[0-9]+|M[0-9]+)\b|Review Focus|Task [0-9]' <파일>` 을 세어 남은 줄마다 「제품 쪽 참조 · 케이스 이름 · 단언 대상」 가운데 어느 것인지 적는다.
- [ ] **Step 5: 돈다 · 커밋** — 고친 파일을 다시 돌려 과제 14 뒤 값과 같다. `test(qg): 정리한 테스트의 이력 주석과 결정 번호 꼬리표를 덜어 낸다`.

---

### Task 16: 마무리 점검 · 뒤 시간 · push

**Model:** Sonnet 허락(돌리고 대조).

**Files:** 없음(`$TMPDIR/e4-pr5b/`)

- [ ] **Step 1: 뒤 시간** — `files-B.txt` 를 잠금 명령으로 `after-times.tsv`. 파일마다 앞 · 뒤 · 차이 · 표 「줄어드는 초」 를 `time-compare.tsv` 에. 표가 음수인 파일에서 뒤가 앞보다 작지 않으면 까닭(부하 · 흔들림 — 두 tsv 의 부하 칸)을 적는다.
- [ ] **Step 2: §5 점검(AC9 · AC10)** — 꼴마다 한 줄(`sec5.tsv`): 지움을 막는 문서(`git diff --name-only --diff-filter=D origin/main...HEAD` 빈 출력 — 지운 파일 0) · 실행 · 목록 요구(`test_entry_safety_e1_e6.sh` · `test_intent_critic_wiring.sh` 통과) · import(`test_intent_critic.py` 를 import 하는 넷 OK · 옛 `_git_repo` · `_origin_repo` 그대로) · 테스트를 시험하는 테스트(`test_agent_model_mutation.sh` 통과) · `# guards:`(`test_guards_coverage_bidirectional.sh`) · 이빨이 기대는 쪽(`shared/tests/test_no_new_duplication.sh`) · 실패 원장(`codex-blessed-red.txt` diff 밖) · 부재 락 코퍼스(`test_publish_surface_removed.sh` · `test_gate_era_prose_absent.sh` 통과).
- [ ] **Step 3: 레포 락** — `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh` · `shared/tests/test_no_new_duplication.sh` · `shared/tests/test_shell_tests_executable.sh`. 실패가 있으면 과제 2 의 HEAD 사본에서도 같은지 가른다.
- [ ] **Step 4: 한 바퀴 · 금지 파일 · 기록 수(AC6 · AC8 · AC12 · AC14 · AC16)** — `files-B.txt` · `receivers.txt` 를 다시 돌려 Fail 0 · Total 차이가 과제마다 적은 늘고 준 수와 맞다(표로). 돈 뒤 `git status --porcelain` 빈 것. `git diff --name-only origin/main...HEAD` 가 `plugins/*/tests/*` · `docs/` 뿐 — 판 올림 없음(`plugin.json` · `CHANGELOG.md` · `test_stage_prose_trim.sh` · `docs/testing.md` 없음) · 바뀐 파일이 파일 표 · 이 계획 · 설계문서뿐. 셸 테스트 100755. `docs/removed-tests.md` 의 이 PR 줄이 10 이고 꼴이 머리와 같다.
- [ ] **Step 5: main 이 움직였으면** — `git fetch -q origin` 뒤 origin/main 이 과제 1 의 합친 끝보다 앞서면 다시 합치고(풀이는 과제 1 Step 3) 바뀐 파일과 겹치는 테스트만 다시 돌린다.
- [ ] **Step 6: push** — `git push origin feature/test-prune-qg-b`.

---

### Task 17: 마지막 전체 리뷰 · AC 보고 · 미룸 · 대조 · PR 재료

**Model:** 리뷰 Opus(쓰기 도구 없는 agent — Law 2) · 미룸 · 번호 커밋은 Sonnet 허락.

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸`) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 구현 보고** — `$TMPDIR/e4-pr5b/impl-report.md`: 과제 1 의 합침 · 다시 연 자리 · 기준값 · 앞뒤 시간 표 · 변이 표(과제 3 · 6 · 13) · K3 대조(과제 3 · 4 · 5) · 옮긴 확인 · 줄인 확인의 실패 보기 · 사본 확인 · §5 점검 · 레포 락 · 꼬리표 남은 줄 표 · K 후보가 실제로 어떻게 들어갔는지 · 구현 중 찾은 새 후보(고치지 않았다).
- [ ] **Step 2: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 띄우고 AC 보고를 `$TMPDIR/e4-pr5b/ac-report.md` 에 쓴다(git 이 추적하지 않는 자리). 이 PR 몫이 아닌 AC3 · AC4 · AC5 · AC17 은 그 보고에 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 한 줄씩이다.
- [ ] **Step 3: 미룸(K1)** — 설계문서 `## 미룸` 에서 받는 곳이 「E4 PR 5b(#347 뒤)」 인 행을 이 PR 이 끝냈으면 지운다(끝내지 못한 몫은 그 행에 남기고 이유를 고친다). 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC1 · AC2 · AC8 번호 · AC13 · AC15 는 PR 본문 · 번호 커밋 · 지휘자 대조 몫이라 올리지 않는다)와 리뷰 후속으로 미룬 것은 한 줄씩(항목 · 이유 · 받는 곳) 더한다. 커밋 `docs(spec): E4 PR 5b 가 끝낸 미룸 행을 지우고 새 미룸을 적는다`.
- [ ] **Step 4: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$TMPDIR/e4-pr5b/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"` 의 출력(경고 포함)을 그대로 지휘자에게 보인다.
- [ ] **Step 5: PR 본문 재료(AC1 · AC2 · AC15)** — 지휘자에게 넘긴다: 승인 표(`table-pr5b-final.md` 그대로 — 사용자 답 절 포함) · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 하위 agent)와 갈린 아홉(표의 「A → B」 절 원문) · 표 밖 둘과 (가) 지휘자 결정(run_evals · TTL 뺌) · 앞뒤 시간 표 · 변이 보고 · §5 점검 · 기록 줄 열 · 줄인 글자 확인 가운데 평가 「쓰는 조건」 넷에 드는 것의 목록(없으면 「없음」 — 과제 9 · 11 · 12 · 14 의 줄인 확인을 조건 넷에 대어 한 줄씩) · K 후보 처리. PR 을 여는 일은 지휘자의 흐름이다.
- [ ] **Step 6: PR 번호(AC8)** — PR 이 열리면 이 PR 의 기록 줄 열에 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs(test): 지운 테스트 기록에 PR 번호를 채운다`).

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 Opus agent 다(Law 2).
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr5b-final.md`) · 이 계획의 `## AC 가르기` · `## 설계에 없던 결정 (K 후보)`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」. AC1 · AC2 · AC8 번호 · AC15 는 「PR 본문 재료 · 과제 17 Step 5–6」 을 근거로.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 — 기준은 `docs/testing.md` 그대로 · 기록은 `docs/removed-tests.md` 줄 꼴 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` 를 썼는가 · 시간은 공유 잠금 아래 대상 파일만 쟀는가 · 평가 케이스 장치를 쓰지 않았는가 · 준비물은 있는 도우미(`mkfix` · `_git_repo` · `_origin_repo` · `_wide_repo`) 옆에 얹었는가(새 도우미 파일 없음).
- 끝에서 끝을 따로 물어라: 지운 확인마다 기록 줄의 「지금 지키는 것」 이 실제로 그것을 재는가(review_diff :377–381 · :818–826 · intent_return :77–103 · K9 의 넷) · 옮긴 단언이 받는 쪽에 남아 있고 그것만 잡는 망가뜨림으로 ✗ 를 봤는가(①4 글자 넷 · ①5 「한 번」 · missing_plan 둘 · ③20 `new_failures:`) · 사본 R 의 origin 이 사본 A 인가 · 사본의 `.git` 에 견본 경로가 없고 `git diff-files` 가 깨끗한가 · `tearDownModule` 이 견본 오염을 실제로 잡는가 · 줄인 단언이 같은 창에서 무는가 · 보안 범위(표 칸 · ①15 의 :311 · :387)가 첫째 · 넷째 줄로 지워지거나 줄지 않았는가 · 꼬리표 쓸기에서 제품 쪽 참조 이름(`R24` 등)이 남았는가 · 합친 설계문서가 `## 판정` 하나 · `## 구현 대조 — ` 수가 main 과 같은가.
- 계획이 쓴 테스트 코드(과제 3 Step 2 · 과제 4 · 5 Step 1 · 과제 6 Step 1 · 과제 7 Step 1–2 · 과제 8 Step 1 · 과제 13 Step 2)와 계획이 정한 변이 · 판정(K1–K14)은 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다. 고친 기존 확인에서 표에 없는 단언이 지워지거나 느슨해지지 않았는지 `git diff <과제 2 HEAD> -- 'plugins/*/tests/*'` 로 보게 한다 — 꼬리표 쓸기(과제 15)는 주석 · 독스트링 · 메시지만이어야 한다.
