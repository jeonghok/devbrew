# 재비판 끝 값 실패 줄이기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 큰 diff 에서 재비판 리뷰어가 끝 값을 틀려 판정이 `angle-absent` 로 비는 일을, 칸 지침 한 문장과 재비판 다시 부르기 한 번으로 줄인다(이슈 #431).

**Architecture:** 칸 지침 네 문장의 첫 문장(네 곳에 같은 글)에 「마지막 줄이 `qg-slot-end:` 가 아니면 offset 으로 이어 읽는다」 를 더한다. `quality-pipeline/SKILL.md` Step 3.5 에 재비판 응답 대조 펜스를 두고, `ok` 가 아니면 칸 사본 펜스를 다시 돌려(같은 `t1` 이름을 새 값으로 덮는다) 한 번 더 부른다.

**Tech Stack:** 마크다운(agent 정의 · SKILL), bash 3.2 테스트, python 3.9(`qg_nonce.py` — 바꾸지 않는다).

**Spec:** `docs/superpowers/specs/2026-12-12-recritic-slot-retry-design.md`

## Global Constraints

- 작업 자리: worktree `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/recritic-slot-retry`, 브랜치 `fix/recritic-slot-retry`. 모든 명령은 그 안에서.
- 테스트는 과제의 대상 파일만 돌린다. 전체 스위트는 머지 전에 한 번 따로 돈다 — 구현자가 돌리지 않는다.
- 새 첫 문장(네 곳에 글자 그대로, 한 줄):
  `- 칸의 경로에 있는 파일을 끝까지 읽는다. 칸 파일의 마지막 줄은 늘 \`qg-slot-end: <값>\` 이다. Read 는 큰 파일을 앞부분에서 말없이 끊어 돌려줄 수 있다 — 받은 글의 마지막 줄이 \`qg-slot-end:\` 가 아니면 아직 끝이 아니니, 받은 마지막 줄 다음부터 \`offset\` 으로 이어 읽기를 그 줄에 닿을 때까지 되풀이한다.`
  (역슬래시는 이 계획의 표기일 뿐이다 — 파일에는 백틱 그대로.)
- 테스트의 python here-doc 안에 긴 한글 문자열을 쓸 때는 인접 문자열 리터럴로 나눈다(CPython 이 긴 다중 바이트 줄에서 SyntaxError 를 낸다). `test_slot_files.sh` 의 `SENTENCES` 가 이미 그렇게 쓴다.
- bash 에서 `$var` 바로 뒤에 한글 · 「」 가 오면 `${var}` 로 쓴다(bash 3.2).
- `qg_nonce.py` · `synthesize_findings.py` 는 바꾸지 않는다. 합성 펜스(Step 3.9 · Step 4)의 `S="$RD/review-i1-slot-recritic-b1-t1"` 도 그대로다.
- 판 올림: `plugins/quality-gates/.claude-plugin/plugin.json` 19.6.1 → 19.6.2, `CHANGELOG.md` 머리 `## [19.6.2] — 2026-12-12`.
- 커밋: Conventional Commits, 설명은 한국어, 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. 두 번째 호출이 실패 · 빈 응답일 때 `$RV/recritic.txt` 가 남아 있으면 합성기가 「끝 값 없음」 으로 잘못 알린다 — 지우라는 문장이 있어야 한다(Task 2 의 문장 단언).
2. 칸 사본 펜스를 다시 돌리면 칸 사본 넷의 끝 값이 **모두** 바뀌어야 한다 — 하나라도 그대로면 첫 응답이 다시 부른 뒤에도 `ok` 로 통과할 수 있다(Task 2 의 펜스 단언).
3. 첫 시도가 `ok` 면 다시 부르지 않는다 — 비용이 느는 길은 실패할 때뿐이다(Task 2 의 문장).
4. 네 곳의 첫 문장이 한 곳만 바뀌면 잠금이 그 파일을 집어야 한다(Task 1 의 변이).
5. 대조 펜스가 응답 파일이 없을 때(첫 호출 실패) `fail: 응답 없음` 을 내야 다시 부르기로 간다(Task 2 의 펜스 단언).

---

### Task 1: 칸 지침 첫 문장에 이어 읽기를 더한다

**Files:**
- Modify: `plugins/quality-gates/agents/security-reviewer.md:33`
- Modify: `plugins/quality-gates/agents/code-recritic.md:48`
- Modify: `plugins/quality-gates/agents/artifact-adversarial.md:36`
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md:497`(External reviewers 프롬프트 펜스 안)
- Test: `plugins/quality-gates/tests/test_slot_files.sh`

**Interfaces:**
- Produces: 새 첫 문장(Global Constraints 의 글자). Task 2 는 이 문장을 쓰지 않는다.

- [ ] **Step 1: 잠금의 기대 문장을 새 글로 바꾼다**

`test_slot_files.sh` 의 python `SENTENCES` 첫 원소를 새 첫 문장으로 바꾼다(인접 문자열 리터럴로 나눠서). 셸 변수 `S1='- 칸의 경로에 있는 파일을 끝까지 읽는다.'` 는 그대로 둔다 — 변이들이 이 앞부분을 부분 문자열로 찾아 바꾸고, 새 줄도 이 글로 시작하므로 변이는 여전히 줄을 다르게 만든다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_slot_files.sh 2>&1 | grep -E 'FAIL|sentences|external_prompt' | head -20`
Expected: `sentences_in_defs` 가 정의 셋에서, `external_prompt_sentences` 가 SKILL 에서 「1 째 문장이 다르다」 · 「1 째 문장이 줄 전체로 한 번이 아니다」 로 RED. `mutations` 의 양성 대조도 RED.

- [ ] **Step 3: 네 곳의 첫 문장을 새 글로 바꾼다**

네 파일에서 `- 칸의 경로에 있는 파일을 끝까지 읽는다.` 한 줄을 새 첫 문장 한 줄로 바꾼다. 다른 세 문장과 그 뒤 빈 줄은 그대로.

- [ ] **Step 4: 이어 읽기 부분을 지우는 변이를 더한다**

`mutations` 절에 변이 하나를 더한다 — code-recritic 의 새 첫 문장에서 ` 칸 파일의 마지막 줄은 늘` 부터 줄 끝까지를 지워 옛 문장으로 되돌리면 `sentences` 가 그 파일을 RED 로 낸다:

```bash
M="$(copy_root m-drop-continue)" && mutate "$M/$REC" "$S1_NEW" "$S1" \
  && expect_red "지우기 — code-recritic 첫 문장의 이어 읽기 부분" "$M" sentences "$REC" \
  || no "변이 준비 실패 — 이어 읽기 지우기"
```

`S1_NEW` 는 새 첫 문장 전체를 담은 셸 변수로, `S1` 정의 바로 아래에 둔다. 머리 주석의 `sentences_in_defs` 설명에 「첫 문장은 마지막 줄이 `qg-slot-end:` 가 아니면 offset 으로 이어 읽으라는 글을 싣는다」 를 더한다.

- [ ] **Step 5: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_slot_files.sh 2>&1 | tail -3`
Expected: 실패 0. 새 변이 줄 `변이 RED — 지우기 — code-recritic 첫 문장의 이어 읽기 부분` 이 보인다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/quality-gates/agents/security-reviewer.md plugins/quality-gates/agents/code-recritic.md \
  plugins/quality-gates/agents/artifact-adversarial.md plugins/quality-gates/skills/quality-pipeline/SKILL.md \
  plugins/quality-gates/tests/test_slot_files.sh
git commit -m "fix(qg): 칸 파일이 잘려 오면 offset 으로 이어 읽게 한다 (#431)"
```

### Task 2: 재비판 끝 값이 틀리면 한 번 다시 부른다

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md` Step 3.5(707줄 「재비판은 한 번 부르므로 …」 문장 · 738–743줄 step 4)
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json`, `plugins/quality-gates/CHANGELOG.md`
- Test: `plugins/quality-gates/tests/test_slot_files.sh`(새 케이스 `recritic_retry`)

**Interfaces:**
- Consumes: `qg_nonce.py check --response <파일> --slot <칸>...` — 마지막 줄 `ok` · `fail: 끝 값 없음` · `fail: 읽지 못함` · `fail: 응답 없음`(파일이 없거나 공백뿐), rc 0/1. Step 3.5 step 2 의 칸 사본 펜스(표지 `synthesize_findings.py" prepare`).
- Produces: Step 3.5 의 새 대조 펜스. 표지로 쓸 글자 `--response "$RV/recritic.txt"`(본문에 한 번만).

- [ ] **Step 1: 새 케이스 `recritic_retry` 를 쓴다**

`recritic_dispatch_paths` 뒤에 둔다. 앞 케이스들이 세운 `G` · `RDIR` · `RVD` · `fence_run` 을 쓴다(`$RDIR/review-i1.diff` · `review-i1.names` · `$RVD/intent-src.txt` 가 없으면 이 케이스에서 만든다). 단언:

```bash
note "── recritic_retry"
printf -- '- agent: security-reviewer\n  file: src/a.py\n  line: 1\n  severity: SUGGESTION\n  summary: "s"\n  proposed_fix: "f"\n' > "$RVD/findings.yaml"
prep() { fence_run 'synthesize_findings.py" prepare' prep --sub "$P_RV" "$RVD"; }
rcheck() { fence_run '--response "$RV/recritic.txt"' rcheck --sub "$P_RV" "$RVD"; }
RS="$RDIR/review-i1-slot-recritic-b1-t1"
prep >/dev/null
v1="$(tail -q -n 1 "$RS"-scope.txt "$RS"-findings.txt "$RS"-diff.txt "$RS"-intent.txt)"
rm -f "$RVD/recritic.txt"
assert_eq "$(rcheck | tail -1)" "fail: 응답 없음" "응답 파일이 없으면 응답 없음(첫 호출 실패 → 다시 부르기로)"
printf '%s\n\n```qg-recritic\nverdicts: []\n```\n' "$v1" > "$RVD/recritic.txt"
assert_eq "$(rcheck | tail -1)" "ok" "끝 값 넷을 적은 응답은 ok"
printf 'qg-slot-end: 0123456789abcdef\n' > "$RVD/recritic.txt"
assert_eq "$(rcheck | tail -1)" "fail: 끝 값 없음" "지어낸 값은 끝 값 없음"
printf '%s\n' "$v1" > "$RVD/recritic.txt"
prep >/dev/null
v2="$(tail -q -n 1 "$RS"-scope.txt "$RS"-findings.txt "$RS"-diff.txt "$RS"-intent.txt)"
assert_eq "$(printf '%s\n%s\n' "$v1" "$v2" | sort | uniq -d | wc -l | tr -d ' ')" "0" "칸 사본 펜스를 다시 돌리면 끝 값 넷이 모두 바뀐다"
assert_eq "$(rcheck | tail -1)" "fail: 끝 값 없음" "다시 돌린 뒤에는 첫 응답이 통과하지 않는다"
S35R="$(awk '/^### Step 3\.5 /{f=1;next} f&&/^### /{exit} f' "$SKILLF")"
assert_contains "$S35R" "한 번 다시 부른다" "Step 3.5 — 재비판도 한 번 다시 부른다"
assert_contains "$S35R" 'rm -f "$RV/recritic.txt"' "Step 3.5 — 두 번째 호출이 실패면 응답 파일을 지운다"
assert_not_contains "$S35R" "재비판은 한 번 부르므로" "Step 3.5 — 옛 「늘 한 번」 문장이 없다"
```

`P_RV` 이 이 파일에 정의돼 있지 않으면 `P_RV='<Step 3 의 RV 절대 경로>'` 로 둔다. 머리 주석의 케이스 목록에 `recritic_retry` 한 줄을 더한다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_slot_files.sh 2>&1 | sed -n '/recritic_retry/,/──/p'`
Expected: 대조 펜스가 없어 `FENCE-EXTRACT-FAILED` 와 그에 걸린 단언들, 그리고 문장 단언 셋이 RED. 칸 사본 펜스 단언(끝 값 넷이 모두 바뀐다)은 지금도 GREEN 이어야 한다 — RED 면 멈추고 보고한다.

- [ ] **Step 3: SKILL Step 3.5 를 고친다**

- step 2 끝 문장 「재비판은 한 번 부르므로 시도 번호는 늘 `t1` 이다.」 를 바꾼다: 재비판을 다시 부를 때도 이 펜스를 다시 돌린다 — 칸 사본 넷이 같은 이름(`t1`)에 새 끝 값으로 덮이고, 앞 응답의 값은 더 맞지 않는다.
- step 4(응답을 `$RV/recritic.txt` 에 쓰는 걸음) 바로 뒤에 대조 펜스를 둔다. 다른 펜스와 같은 머리(`QG=` 가드 · `TOP=` · `RD=` · `RV=`) 다음에:

```bash
S="$RD/review-i1-slot-recritic-b1-t1"
python3 "$QG/scripts/qg_nonce.py" check --response "$RV/recritic.txt" \
  --slot "${S}-scope.txt" "${S}-findings.txt" "${S}-diff.txt" "${S}-intent.txt"
```

- 펜스 아래 규칙 문장(뜻을 지키면 글은 자유, 단 아래 낱말은 그대로): 마지막 줄이 `ok` 면 다시 부르지 않는다. `fail: …` 이면 **한 번 다시 부른다** — step 2 펜스를 다시 돌리고, 같은 dispatch 를 다시 하고, 그 응답으로 `$RV/recritic.txt` 를 덮는다. 두 번째 호출이 실패했거나 빈 응답이면 `rm -f "$RV/recritic.txt"` 로 첫 응답을 지운다(남으면 합성기가 「끝 값 없음」 으로 잘못 알린다). 두 번째 응답은 대조하지 않는다 — 합성기가 견준다. 다시 부르는 것은 한 번뿐이다.
- step 4 의 「If the dispatch failed or returned nothing, do not create the file」 은 첫 호출에도 그대로다 — 그러면 대조가 `fail: 응답 없음` 을 내 다시 부르기로 간다.

- [ ] **Step 4: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_slot_files.sh 2>&1 | tail -3 && bash plugins/quality-gates/tests/test_detector_failure_e2e.sh 2>&1 | tail -3`
Expected: 둘 다 실패 0.

- [ ] **Step 5: 판을 올리고 CHANGELOG 를 적는다**

`plugin.json` 의 `"version": "19.6.1"` → `"19.6.2"`. `CHANGELOG.md` 의 `## [19.6.1]` 위에:

```markdown
## [19.6.2] — 2026-12-12

### Fixed
- 큰 diff 에서 재비판이 끝 값을 틀려 판정이 「재비판 각도 없음」 으로 비던 일을 줄였다(#431). 리뷰어 칸 지침이 「받은 글의 마지막 줄이 끝 값 줄이 아니면 offset 으로 이어 읽는다」 를 싣고, 재비판도 끝 값이 맞지 않으면 칸 사본을 새로 만들어 한 번 다시 부른다.
```

Run: `bash shared/tests/test_changelog_integrity.sh 2>&1 | tail -2`
Expected: 실패 0.

- [ ] **Step 6: 커밋**

```bash
git add plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/tests/test_slot_files.sh \
  plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md
git commit -m "fix(qg): 재비판 끝 값이 틀리면 한 번 다시 부른다 (#431)"
```
