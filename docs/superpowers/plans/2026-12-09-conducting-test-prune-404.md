# 지휘 절차 테스트 둘의 글자 대조 줄이기 (#404) 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `test_conducting_reference.sh` N10–N15 와 `test_conducting_loop.sh` N17–N25 의 문장 전체 단언을, 승인된 표 B 와 짧은 설계의 낱말로 줄인다.

**Architecture:** 테스트 두 파일만 고친다. 지휘 문서는 고치지 않는다. 줄인 단언마다 떨어진 조각을 뒤집은 사본으로 다른 확인이 붉어지는지 본다. 붉어지지 않으면 그 조각의 낱말을 하나 더 물거나 옛 글자로 둔다.

**Tech Stack:** bash 테스트(`shared/tests/assert.sh`), `plugins/spec-distill/tests/conducting_corpus.sh`

**Spec:** `docs/superpowers/specs/2026-12-09-conducting-test-prune-404-design.md`(승인 2026-12-09). 근거 표는 #404 본문의 담당자 B 표다.

## Global Constraints

- 줄 번호는 origin/main `81ce12bf3` 기준이다.
- reference 의 옛 :133(N15 첫 조각)은 이제 부재 락(지금 :122)이다. 대상이 아니다.
- 다섯째(둠) 행인 N16 · N24 는 손대지 않는다. loop :49 「3(검사 불가)…」(N18 :48)도 손대지 않는다. #396 이 다시 쓰는 자리다.
- 새로 무는 낱말은 그 걸음 글에 정확히 1회여야 한다. 계획 작성 때 모두 1회로 셌다. 고친 뒤 테스트 자체가 다시 센다.
- 표 B 가 피한 2회 이상 낱말은 쓰지 않는다: 「다시 부른다」 · 「상한이 아니다」 · 「하니스 agent 목록」 · `## 세션 담당자` · 「qg 리뷰」 · 「스위트 대조」.
- 셸 테스트는 `bash <파일>` 로 돌린다. Bash 도구 셸은 zsh 다. `LC_ALL` 을 붙이지 않는다.
- `plugins/spec-distill/tests/` 만 바뀌므로 판을 올리지 않는다.

## Review Focus

1. **조건 소실.** 줄인 뒤 조건절 · 갈래를 지운 사본에서도 통과하면 이빨이 없다. Task 1 · 2 의 변이 단계가 행마다 잰다.
2. **순서 공허.** `chain` 조각이 흔한 낱말이면 순서를 뒤집어도 yes 다. 새 `chain` 마다 같은 파일에 뒤집은 글의 양성 대조(`no`)를 둔다.
3. **받는 쪽 끊김.** `test_parallel_recommend_docs.sh` 「cyc 4」(:101 · :102)가 loop :59 와 짝이다. loop :59 가 「구현 담당자 앞의 「차례로」 확인」 을 계속 물어야 한다.
4. **변이 계측기 고장.** 변이가 0곳에 적용되면 RED 가 없어도 거짓 증거가 된다. 변이 도구는 정확히 1곳일 때만 돌린다. 지킨 조각을 바꾸는 양성 대조가 RED 를 낼 때만 결과를 믿는다.
5. **복원 실패.** 변이 뒤 문서가 HEAD 와 다르면 다음 결과가 오염된다. 변이마다 `git checkout HEAD -- <문서>` 와 `git diff HEAD --quiet` 로 복원을 확인한다.

---

### Task 0: 변이 도구(커밋하지 않음)

**Files:**
- Create: `/private/tmp/claude-501/s/260708444672/scratchpad/mut.sh`(scratchpad · 레포 밖)

**Interfaces:**
- Produces: `bash mut.sh <문서 레포 경로> <바꿀 조각> <바꾼 조각>`
  - 문서에서 `<바꿀 조각>` 이 정확히 1회일 때만 바꾼다. 아니면 rc 2 로 멈춘다.
  - 바꾼 뒤 후보 테스트를 돌린다. 후보는 `test_conducting_reference.sh` · `test_conducting_loop.sh` 와 `git grep -lF -- <바꿀 조각> -- 'plugins/*/tests/*' 'shared/tests/*'` 이다.
  - 붉어진 파일 이름을 `RED <파일>` 줄로 낸다. 하나도 없으면 `NONE` 을 낸다.
  - 끝에 `git checkout HEAD -- <문서>` 로 복원하고 `git diff HEAD --quiet -- <문서>` 가 실패하면 rc 3 으로 멈춘다.
  - 치환은 `python3 -I` 로 UTF-8 을 명시해 한다. sed 는 쓰지 않는다.

- [ ] **Step 1:** 위 동작으로 `mut.sh` 를 쓴다.
- [ ] **Step 2: 양성 대조.** 지금 HEAD(줄이기 전)에서 loop 걸음 3 의 `갈음하지 않는다` 를 `갈음해도 된다` 로 바꾼다. 기대: `RED plugins/spec-distill/tests/test_conducting_loop.sh`, rc 0, 문서 복원.
- [ ] **Step 3: 0곳 대조.** 없는 조각을 넣는다. 기대: rc 2.

### Task 1: reference 줄이기 (N10–N15)

**Files:**
- Modify: `plugins/spec-distill/tests/test_conducting_reference.sh`

**Interfaces:**
- Consumes: Task 0 의 `mut.sh`
- Produces: 없음. `chain()` 정의를 :237 앞으로 옮기기만 하고, 이름과 꼴은 그대로다.

- [ ] **Step 1: 고친다.** 행마다 옛 리터럴을 아래 조각으로 바꾼다. 목록 안 항목은 그 자리에서 조각 여러 개로 바꾼다.

| 행 | 지금 줄 | 단언 | 조각 |
|---|---|---|---|
| N10 | :69 목록 항목 | `once 3` | `머문 채 격리 없이` · `떠나지 않는` |
| N10 | :70 | `once 3` | `` 에픽마다 `superpowers:brainstorming` 을 다시 부른다 `` · `갈음하지 않는다` |
| N10 | :71 | `once 3` | `접근을 고른 뒤에 쓴다` · `되비춤만으로` · `한마디 수락만으로 쓰지 않는다` · `추천 수락으로만` · `무엇을 왜` |
| N11 | :81 | `once 1` | `바로 보낸다` · `권장 수는 기본 3` · `상한이 아니다` |
| N12 | :86 | `once 4` | `리뷰가 열려 있으면` · `` `decision-line` `` · `리뷰 원장이 없으면(리뷰 전) 손으로 쓴다` · `리뷰가 닫혔으면` · `절 끝(마지막 계수 줄 아래)에 손으로 쓴다` |
| N12 | :87 | `once 4` | `옛 원장이면` · `한 번 묻는다` · `「고친 대로 둠」으로 닫는다` |
| N12 | :88 | `assert_contains "$(cat "$RED")"` | :87 과 같은 셋(redecompose 에 「고친 대로 둠」으로 닫는다 가 2회라 once 가 아니다) |
| N13 | :101 | `once 1` | `「HH:MM 기준」` · `조회하지 않은 숫자` |
| N13 | :102 | `once 1` | `권장 수보다 적으면` · `보내거나 제안한다` |
| N14 | :124 목록 항목 셋 | `once 4` | `선택지의 수 · 순서 · 라벨 글자는 그대로` · `라벨에 표시를 더하지 않는다` / `한 줄로만 쓰고` / `원문 라벨 글자 그대로` · `같은 agent 에 돌려보내` |
| N15 | :237 | `assert_contains "$(cyc 1)"` | `옛 판이 쓴 PR 캐시 줄` · `` `--reset` `` |
| N15 | :240 | `assert_eq "$(chain "$(cyc 5)" …)" "yes"` | `` ${REFRESH} --epic <에픽>` `` → `으로 PR 캐시를 새로 채운 뒤` → `머지 앞 qg 리뷰와 되돌리기` → `` 관문(`gate`) `` → `→ 스위트 대조` |

  - :240 의 바로 아래에 양성 대조를 하나 더한다. 같은 조각을 `→ 스위트 대조` 가 `머지 앞 qg 리뷰와 되돌리기` 보다 앞에 오게 쓴 짧은 글을 넣으면 `no` 가 나와야 한다.
  - `chain()`(지금 :270–281)은 :237 앞으로 옮긴다.
  - 라벨은 지금 라벨의 뜻을 유지한다.

- [ ] **Step 2: 돌린다.** `bash plugins/spec-distill/tests/test_conducting_reference.sh`. 기대: `Fail: 0`.
- [ ] **Step 3: 커밋한다.** `test(spec-distill): 손 절차 테스트의 글자 대조를 뜻 낱말로 줄인다 (#404)`
- [ ] **Step 4: 변이로 잰다.**
  - 행마다, 떨어진 조각 가운데 조건 · 대상 · 범위 · 한정어 · 금지 · 받는 곳 · 목록 항목 · 주어를 뜻이 뒤집히는 글자로 하나씩 바꿔 `mut.sh` 로 돌린다. 문서는 `conducting-manual.md`, 위 :88 만 `redecompose.md`, N15 는 `conducting-step-1.md` · `conducting-step-5.md` 다.
  - 예: N10 :70 의 `설계를 시작하는` → `설계를 마친`, N11 의 `(사용자가 늘린다)` → `(지휘자가 늘린다)`.
  - 같은 변이를 HEAD~1(줄이기 전)에서도 돌려, 옛 단언이 잡던 변이인지 함께 적는다. 옛 단언도 못 잡던 변이는 이 PR 이 잃는 확인이 아니다.
  - 결과를 scratchpad `mut-reference.txt` 에 `행 · 문서 · 바꾼 조각 · 결과` 줄로 남긴다.
- [ ] **Step 5: 잃는 확인을 메운다.** 옛 단언이 잡았는데 지금 `NONE` 인 조각마다 처리한다(지휘자 판단).
  - 그 조각에서 그 걸음 글에 1회인 짧은 낱말을 조각으로 하나 더 문다(절마다 낱말 하나 — 47689260b 의 잣대).
  - 1회인 낱말이 없으면 그 단언을 옛 글자로 되돌리고 `# Ruling: 옛 글자 그대로 — 「<조각>」 을 다른 테스트가 물지 않는다` 를 단다(`docs/testing.md` 승인과 기록 절).
  - 다시 Step 2 를 돌리고, 메운 조각은 Step 4 의 그 변이로 RED 를 확인한다.
- [ ] **Step 6: chain 확인.** `cyc 5` 글의 차례를 바꾼 사본으로 :240 이 RED 인지 본다. `conducting-step-5.md` 에서 `머지 앞 qg 리뷰와 되돌리기` 를 `머지 앞 되돌리기` 로 바꾸면 된다. 그리고 커밋한다.

### Task 2: loop 줄이기 (N17–N25)

**Files:**
- Modify: `plugins/spec-distill/tests/test_conducting_loop.sh`
- Modify: `docs/removed-tests.md`(`## 항목` 끝에 한 줄)

**Interfaces:**
- Consumes: Task 0 의 `mut.sh`
- Produces: loop 에 `chain()` 을 새로 둔다. reference :270 과 같은 몸통이고, `once()`(:21) 바로 아래에 둔다.

- [ ] **Step 1: 고친다.**

| 행 | 지금 줄 | 단언 | 조각 |
|---|---|---|---|
| N17 | :34 둘째 항목 | `once 3` | `지휘 소식` · `얹지 않는다` |
| N17 | :35 두 항목 · :36 첫 항목 | `once 3` | N10 :70 · :71 과 같은 조각 |
| N18 | :45 첫 항목 | `once 4` | `writing-plans 가 권하는 방식` · `설계에 없던 결정이 있을 때만 기다린다` |
| N18 | :55 둘째 항목 | 목록에서 빼고 `assert_eq "$(chain "$(step 5)" …)" "yes"` | `으로 PR 캐시를 새로 채운 뒤` → `머지 앞 qg 리뷰와 되돌리기` → `` 관문(`gate`) `` → `→ 스위트 대조` + 뒤집은 글 양성 대조 `no` |
| N19 | :57–58 `PAR` | `once 1` | `바로 보낸다` · `권장 수는 기본 3` |
| N19 | :59 | `once 4` | `구현 담당자 앞의 「차례로」 확인` · `` `<SD>/references/conducting-step-1.md` 의 판단 칸대로 `` |
| N19 | :60 | `assert_not_contains "$(step 4)"` | `권장 수는 기본 3`(라벨: 양성 짝 once 1) |
| N19 | :57 · :135 | — | `PAR` 를 `PAR_SAMPLE` 로 바꾼다. 주석은 「cap_hits 허용 표본 — 글을 무는 확인이 아니다」. :135 만 쓴다 |
| N20 | :83 | `assert_eq "$(recon_order "$(step 4)")" "yes"` | — |
| N21 | :87 | 지운다 | — |
| N21 | :89 | `assert_contains "$(step 4 \| grep -F -- '- 기록:')"` | N12 :86 과 같은 다섯 조각 |
| N21 | :90 | 같은 칸 | N12 :87 과 같은 셋 |
| N22 | :106 | `once 1` | `돌아오면(거두거나 내리면)` · `담당 칸을 「없음」 으로 바꾼다` |
| N22 | :221 | `assert_eq "$(chain "$(step 3)" …)" "yes"` | `준비된 다음 에픽이 없으면` → `비우기를 권하고` → `아니면 같은 턴에 다음 에픽의 설계로 간다` + 갈래를 맞바꾼 글 양성 대조 `no` |
| N22 | :224 | `once 5` | `지우기 전에` · `바탕을 기본 브랜치로 바꾼다`(이유 절에서 지시 낱말로 옮긴다) |
| N22 | :227 | `$LOOP` 횟수 1 | `설계문서 없이 산출물만 내는 에픽` · `그 산출물 파일에 둔다` |
| N22 | :228 | `step 3` 횟수 1 | `이미 있으면` · `새로 만들지 않고` |
| N23 | :261 | `once 1` | `원천은 둘이다` · `` `parent` 가 내 주소 `` |
| N23 | :262 | `once 1` | `「살아 있음 · 끝남」` |
| N23 | :269 | `once 3` | `따로 띄운 세션으로 보낸다` |
| N23 | :270 | `assert_eq "$(chain "$(step 4)" …)" "yes"` | `결과 파일을 읽는다` → `사용자 말 파일을 읽고` → `` `hc kill` → `hc rm` `` → `표에서 그 줄을 뺀다` → `표에 없는 것이 0 인지 본다` + 뒤집은 글 양성 대조 `no` |
| N23 | :271 | `once 4` | `` `hc wait` `` · `끝으로 읽지 않는다` |
| N23 | :275 | `once 4` | `두 번 이어 막히면` · `세 번째로 보내지 않고` |
| N23 | :280 | `once 4` | `` `### 리더 쪽` `` |
| N25 | :328 · :330 · :332 | `once 1` · `onein "손 절차 1"` | `NEXT_ALIVE` 를 지우고 두 자리에 각각 `qg 담당자와 돌려보낸 구현 담당자` · `「원천」 · 「세션 담당자의 원천」 으로 센다` |
| N25 | :376 둘째 항목 | `onein "team 검수 걸음의 qg"` | `펜스는 표시` · `거기서 읽지 않는다` |
| N25 | :377 둘째 항목 | 같은 곳 | `기본 브랜치 합치기를 하지 않는다` |
| N25 | :421–422 `RCP` | 세 자리 `onein` | `종료 코드의 뜻` · `` `## 머지 앞 리뷰 상태` `` |

  - 손대지 않는 줄: :32 · :49 · :144–148 · :236 · :242–251 · :272 · :278–279 · :281–282 · :304–322 · :329(`NEXT_CALL`) · :337 순서 확인 · :342 · :360–362 · :395.
  - 모두 N24 의 둠이거나 표 밖이다.

- [ ] **Step 2: 돌린다.** `bash plugins/spec-distill/tests/test_conducting_loop.sh` · `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh`. 기대: 둘 다 `Fail: 0`.
- [ ] **Step 3: removed-tests 한 줄을 남긴다.**

```
- 2026-12-09 · plugins/spec-distill/tests/test_conducting_loop.sh 걸음 4 기록 칸의 「리뷰가 열려 있는 문서의 `## 결정 기록` 에 손으로 쓴 줄은 다음 리뷰에서 「허가 없이 바뀜」 으로 돌아온다」 · 지키던 것: 열린 리뷰 문서에 손으로 쓴 결정 줄이 돌아온다는 이유 문장 · 판정: 둘째 줄(합치기 — 같은 뜻의 지시를 같은 파일이 문다 · 사용자 2026-12-02 「지운다」) · 지금 지키는 것: plugins/spec-distill/tests/test_conducting_loop.sh 「걸음 4: 사용자 결정 원문의 세 갈래」 · PR #<번호>
```

  - `<번호>` 는 PR 을 연 뒤 채운다. Task 3 Step 3 에서 한다.
- [ ] **Step 4: 커밋한다.** `test(spec-distill): 지휘 순환 테스트의 글자 대조를 뜻 낱말로 줄인다 (#404)`
- [ ] **Step 5: 변이로 잰다.** Task 1 Step 4 와 같다. 문서는 `conducting-step-N.md` · `conducting-team.md`(N25 :376–377) · `conducting-manual.md`(N25 :332)다. 결과는 `mut-loop.txt` 에 남긴다.
  - :87 은 지웠으므로 `열려 있는` → `닫힌` 변이(그 기록 칸 문장)를 돌린다. 옛 단언만 잡던 변이라면 그것이 removed-tests 줄의 받아들인 손실이다. 결과를 그 줄과 맞춘다.
- [ ] **Step 6: 잃는 확인을 메운다.** Task 1 Step 5 와 같다.
- [ ] **Step 7: chain 확인.** :55 · :221 · :270 마다 문서의 차례를 바꾼 사본으로 RED 를 본다. 그리고 커밋한다.

### Task 3: 기록 · 마무리 확인

**Files:**
- Modify: `docs/superpowers/specs/2026-11-26-test-prune-design.md:285`(미룸 N10–N25 행의 끝 칸)
- Modify: `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 미룸 행을 고친다.** 끝 칸 `#404` 를 `#404 — 2026-12-09 받음(N18 rc 3 단언은 #396 몫으로 남김)` 으로 바꾼다.
- [ ] **Step 2: 지휘 문서를 읽는 테스트를 모두 돌린다.**
  - 대상: `git ls-files 'plugins/*/tests/*' 'shared/tests/*' | xargs grep -l -E 'conducting_corpus|conducting-(manual|step-[1-7])|conducting\.md|redecompose\.md'` 의 파일 전부와 `shared/tests/test_removed_tests*`(있으면).
  - `.sh` 는 `bash`, `.py` 는 `python3 -m pytest -q` 로 돌린다.
  - 기대: 이 브랜치 전(`origin/main`)과 같은 결과. 새 실패가 0 이어야 한다.
- [ ] **Step 3: 커밋 · PR 을 연다.**
  - PR 본문은 한국어로 쓰고 다음을 싣는다.
    - 승인된 표 B 의 링크(#404) · 짧은 설계에서 달라진 다섯 자리
    - 변이 결과 요약(잃은 확인 · 메운 조각 · `# Ruling`)
    - #396 과의 충돌 자리(loop 걸음 5 목록 · :84 근처)
  - removed-tests 의 `PR #<번호>` 를 채워 한 번 더 커밋한다.
  - 머지는 사용자가 한다. #404 는 PR 본문의 `Closes #404` 로 닫는다.
  - 머지 뒤 #404 에 닫는 댓글을 단다. 남긴 N18 rc 3 단언(#396 몫)과 PR 번호를 적는다.
