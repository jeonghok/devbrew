# intent-sync 확정 직전 저자 편집 화면 걷어내기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** intent-sync 확정 게이트 직전의 「검사 2 — 저자 편집 공시」 를 지우고, 확정 직전 검사를 셋(표시 · 문구 없는 drop · 구조)으로 줄인다.

**Architecture:** 지우는 일이다. SKILL 문단과 펜스 둘을 지우고, 그것을 가리키던 문장 · 테스트 · `--final` 인자를 걷어 낸다. 라운드 게이트의 공시는 그대로 둔다. 처분 펜스의 덩어리 JSON 이름은 `hunks.json` 으로 박는다.

**Tech Stack:** Markdown SKILL(펜스 안 bash) · Python 3 스크립트 · bash 테스트(macOS bash 3.2 에서 돈다).

**Spec:** `docs/superpowers/specs/2026-12-03-drop-final-edit-screen-design.md`

## Global Constraints

- 라운드 게이트의 공시(미리 보기 → 이유 파일 → 공시 → 처분)는 동작을 바꾸지 않는다.
- `seed_edit_diff.py` 의 `init` · `hunks` · `revert` · `accept` 계약은 바꾸지 않는다.
- 원장 자리를 거부한 세션(`LEDGER_REFUSED`)이 리뷰 없이 확정 게이트에 닿으면 안 된다. 새 검사 2(drop)가 막는다.
- spec-distill 판은 12.1.1 → 12.2.0 이다. CHANGELOG `Removed` 에 적는다. 기본 브랜치가 그새 판을 올렸으면 그 판에서 minor 를 올린다.
- 셸 테스트는 shebang 셸(`bash`)로 돌린다. 변이는 `PYTHONDONTWRITEBYTECODE=1` 을 켜고, 커밋한 뒤에 하고, `git checkout HEAD -- <파일>` 로 되돌린 뒤 `git diff HEAD --stat` 이 빈지 본다.
- 전체 스위트는 구현 agent 가 돌리지 않는다. 머지 전 한 번만 돈다.
- 커밋 설명은 한국어다. 꼴은 `<type>(spec-distill): …` 이다.

## Review Focus

1. 「되살리기」로 seed 를 고친 뒤 → 검사 셋을 1번부터 다시 돈다. 지운 공시로 보내는 문장이 남지 않는다(Task 1 의 grep 단계가 잡는다).
2. 원장 자리 거부 세션의 확정 → 새 검사 2 가 `final_drops_rc=2` 로 막는다. 남는 T8 단언이 잡는다(Task 1).
3. 엔진 원장이 걷힌 세션의 확정 → drop 검사가 audit `## 6` 으로 대조한다. 있는 I1 단언이 그대로 잡는다(Task 1).
4. 박은 `hunks.json` 으로 처분할 때 번호가 덩어리 전부와 다르면 → 멈춘다. 있는 처분 (i) 단언이 그대로 잡는다(Task 1).
5. 옛 판이 남긴 `hunks-final.json` 이 원장 폴더에 있을 때 → 라운드 공시 펜스의 `find … 'hunks*.json'` 가 지운다. 그 확인 단언은 지운다(받아들임 — 그 파일을 쓰는 곳이 없다).

---

### Task 1: SKILL 에서 확정 직전 공시를 지우고 테스트를 맞춘다

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` (798 · 911 · 974 · 997 · 1031 · 1038 · 1041 · 1087 · 1173 · 1185 · 1193 · 1233 · 1237 · 1248–1250 · 1261–1321 · 1323 · 1367)
- Modify: `plugins/spec-distill/tests/test_framing_review_contract.sh`
- Modify: `plugins/spec-distill/tests/test_ledger_wiring.sh` (929–931 · 966 · 974–985 · 1004–1008)
- Modify: `plugins/spec-distill/tests/test_state_dir_writes.sh` (700 · 706–707)
- Modify: `shared/tests/fixtures/ask-sites.tsv` (99행)

**Interfaces:**
- Produces: SKILL 이 `seed_edit_screen.py screen --final` 을 더는 부르지 않는다(Task 2 가 그 인자를 지운다).

- [ ] **Step 1: 부재 단언으로 뒤집기 (RED)**

`test_framing_review_contract.sh` 194 를 바꾼다.

```bash
assert_not_contains "$FB" 'seed_edit_diff.py" hunks' "확정 직전에는 저자 편집 공시를 하지 않는다(실행 줄)"
assert_not_contains "$FB" 'seed_edit_screen.py" preview' "확정 직전에는 미리 보기 펜스도 없다(실행 줄)"
```

195(`check-drops` 단언)는 양성 짝으로 그대로 둔다.

- [ ] **Step 2: RED 확인**

Run: `bash plugins/spec-distill/tests/test_framing_review_contract.sh 2>&1 | grep -E '^(no|FAIL)|확정 직전에는'`
Expected: 새 두 단언이 실패로 보인다.

- [ ] **Step 3: SKILL 편집**

`plugins/spec-distill/skills/intent-sync/SKILL.md`:

- 1261 「**검사 2 — 저자 편집 공시**」 문단부터 1321(`echo "final_hunks_rc=$final_hunks_rc"` 다음의 닫는 ```` ``` ````)까지 지운다. 그 뒤의 빈 줄은 하나만 남긴다.
- 1323 `**검사 3 — 문구 없는 drop**` → `**검사 2 — 문구 없는 drop**`. 1367 `**검사 4 — 구조**` → `**검사 3 — 구조**`.
- 1193 `### 게이트 직전 — 넷, 이 순서로` → `### 게이트 직전 — 셋, 이 순서로`. 그 아래 첫 문단의 「**직전에** 넷을」 → 「**직전에** 셋을」(「넷을」 과 「돕니다」 사이에 줄바꿈이 있다).
- 1173 「게이트 직전 검사 넷을」 → 「게이트 직전 검사 셋을」.
- 1185 「아래 검사 넷(표시 · 저자 편집 공시 · 문구 없는 drop · `check_seed.py`)을」 → 「아래 검사 셋(표시 · 문구 없는 drop · `check_seed.py`)을」.
- 1232–1233 「떼는\n것도 편집이라 검사 2 에서 사용자 앞에 옵니다.」 문장을 지운다. 1237 「(떼는 것도 편집이라 검사 2 로 옵니다)」 를 지운다.
- 1248–1250 검사 1 펜스: 주석의 「검사 2 · 3 이 엔진 자리에」 → 「검사 2 가 엔진 자리에」, 「검사 2 · 3 은 열리지 않는다」 → 「검사 2 는 열리지 않는다」. 두 echo 의 「검사 2 · 3 은 «검사 불가»로 막힌다」 → 「검사 2 는 «검사 불가»로 막힌다」.
- 1087 「(`### 게이트 직전` 검사 3)」 → 「(`### 게이트 직전` 검사 2)」.
- 911 `### 저자 편집 공시 — 라운드 게이트 앞 · 확정 게이트 앞` → `### 저자 편집 공시 — 라운드 게이트 앞`.
- 974 끝의 「 확정 게이트 직전 화면에는 권장이 없다.」 를 지운다.
- 1031 · 1041 의 「(확정 직전 검사 2 면 그 검사의 두 펜스)」 를 지운다.
- 1038 문장(「처분 펜스의 덩어리 JSON 자리에는 … 그 검사의 사본입니다.」)을 지운다.
- 997 `HUNKS_JSON="$STATE_DIR/<덩어리 JSON 파일 이름>"` → `HUNKS_JSON="$STATE_DIR/hunks.json"`. 그 펜스 머리 주석의 「HUNKS_JSON 은 그 화면을 조립한 덩어리 JSON 이다.」 를 지운다.
- 798 「그 편집은 다음 공시에서 덩어리째 사용자 앞에 다시 온다.」 → 「그 편집은 다음 라운드 게이트의 공시에서 덩어리째 사용자 앞에 온다.」

- [ ] **Step 4: 남은 글자 확인**

Run: `grep -n -E 'hunks-final|--final|final_hunks|final_pv|검사 넷|검사 4|확정 직전 검사 2|확정 게이트 직전 화면|덩어리 JSON 파일 이름|확정 게이트 앞|검사 2 · 3' plugins/spec-distill/skills/intent-sync/SKILL.md`
Expected: 0줄. 양성 대조 — 같은 패턴으로 `git show HEAD:plugins/spec-distill/skills/intent-sync/SKILL.md | grep -c -E '<같은 패턴>'` 이 0 이 아닌지 본다.

- [ ] **Step 5: `test_framing_review_contract.sh` 를 맞춘다**

- 182: 기대 문장 → `"그 화면의 미리 보기 펜스와 공시 펜스를 다시 돌려 다시 처분받습니다."`
- 183: 기대 문장 → `'그 화면의 미리 보기 펜스와 공시 펜스를 다시 돌려 이 처분을 다시 받아라'`
- 184: 메시지의 「— 검사 2 에서 라운드 펜스를 가리킨다」 를 뺀다(단언은 그대로).
- 185 · 187 · 196 · 197: 지운다.
- 186: 아래로 바꾼다 — 처분 펜스가 박은 이름을 쓴다.
  ```bash
  assert_contains "$(nth_bash_with "$DISC" 'seed_edit_diff.py" revert')" 'HUNKS_JSON="$STATE_DIR/hunks.json"' "AC10: 처분 펜스는 라운드 공시의 hunks.json 을 쓴다"
  ```
- 329–336(T10-d 머리 주석부터 336 까지)을 지운다.
- 423 주석의 「같은 두 펜스(라운드 게이트 앞 · 확정 직전)」 → 「라운드 게이트 앞 공시 펜스」.
- 435 `for fence in round_disc final_disc; do` → `for fence in round_disc; do`. 439 줄 뒤쪽의 `; printf 'STALE\n' > "$T/d-$fence/hunks-final.json"` 만 · 440 의 `own`/`other` 줄 · 443–444 의 `$other` 단언 두 줄을 지우고, 445 의 `$own` 을 `hunks.json` 으로 바꾼다.
- 469 줄을 지우고 470 `for fence in round_pv final_pv; do` → `for fence in round_pv; do`.
- 485 · 486 을 지운다(186 의 새 단언이 대신한다).
- `disp_fence()` 의 `JSON_IN="${2:-hunks.json}"` 과 `t = t.replace("<덩어리 JSON 파일 이름>", …)` 줄을 지우고, 머리 주석의 「[덩어리 JSON 파일 이름]」 을 뺀다. 두 번째 인자를 넘기는 호출이 남지 않았는지 `grep -n 'disp_fence .* hunks' ` 로 본다.
- 607–631(처분 (j) 블록 전체 · `why_disp_final`)을 지운다.
- 661–664(I2 검사 2 세 줄)을 지운다. 660 다음 주석이 「(i) 검사 1 · 2」 면 「(i) 검사 1」 로.
- 669 · 670 · 676 · 679 · 683 · 684 · 685 · 695 메시지의 「검사 3」 → 「검사 2」.
- 689 주석 「검사 2 · 3 은 «검사 불가»」 → 「검사 2 는 «검사 불가»」. 693 · 694 를 지운다.
- 697 주석 「검사 2 뒤 되돌림 · 」 를 뺀다. 703 을 지운다.

- [ ] **Step 6: `test_ledger_wiring.sh` 를 맞춘다**

- 929: `C2="$(bash_with "$RF" 'hunks-final.json')"; C3="$(bash_with "$RF" 'gate-final.json')"` → `C2="$(bash_with "$RF" 'gate-final.json')"`.
- 931 반복문 `for v in C1 C2 C3 SRIN …` → `for v in C1 C2 SRIN …`.
- 반복문 `for i in 1 2 3; do`(966 근처) → `for i in 1 2; do`. 그 위 주석의 「검사 1 · 2 · 3」 → 「검사 1 · 2」.
- 974 주석 「확정 직전 검사 2 · 3 은」 → 「확정 직전 검사 2 는」.
- 976 기대 문장 → `"원장 자리를 거부했다(링크 · 레포 밖) — 검사 2 는 «검사 불가»로 막힌다"`, 메시지 → `"T8 관문(a): 검사 1 이 검사 2 가 «검사 불가» 로 막힌다고 알린다"`.
- 977 · 979 · 980 · 981 · 982 를 지운다.
- 978 · 983 · 984 의 `$LKA3` → `$LKA2`, 메시지 「검사 3」 → 「검사 2」.
- 985 `"$LKA2$LKA3"` → `"$LKA2"`.
- 1004 근처 양성 대조의 `$C3` → `$C2`, 1008 메시지 「검사 3 이」 → 「검사 2 가」.

- [ ] **Step 7: `test_state_dir_writes.sh` 를 맞춘다**

700(`printf 'STALE_HUNKS_FINAL\n' …`)과 706–707(`rf_hunks_stale_removed` if/else)을 지운다. 699 주석은 그대로다.

- [ ] **Step 8: `ask-sites.tsv` 99행**

끝 앵커 칸 `확정 게이트 직전 화면에는 권장이 없다.` → `질문 기준 길이에 맞춰 끝을 줄인 것을 싣는다.` 탭 구분과 다른 칸은 그대로 둔다(`python3 -c` 로 바꾸고 `awk -F'\t' 'NR==99{print NF}'` 가 바꾸기 전과 같은지 본다).

- [ ] **Step 9: GREEN 확인**

Run, 하나씩:
```bash
bash plugins/spec-distill/tests/test_framing_review_contract.sh
bash plugins/spec-distill/tests/test_ledger_wiring.sh
bash plugins/spec-distill/tests/test_state_dir_writes.sh
bash shared/tests/test_ask_recommendation.sh
```
Expected: 넷 다 exit 0, 실패 0. 지운 단언 말고 다른 단언의 수가 줄지 않았는지 HEAD 판과 통과 수를 견준다(줄어든 수 = 이 Task 에서 지운 단언 수).

- [ ] **Step 10: 커밋**

```bash
git add plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_framing_review_contract.sh plugins/spec-distill/tests/test_ledger_wiring.sh plugins/spec-distill/tests/test_state_dir_writes.sh shared/tests/fixtures/ask-sites.tsv
git commit -m "feat(spec-distill): intent-sync 확정 직전 저자 편집 공시를 걷어낸다"
```

- [ ] **Step 11: 부재 단언 변이**

커밋 뒤, SKILL 의 `## 확정` 절 검사 1 펜스 끝(`echo "marks_rc=$marks_rc"` 다음 줄)에 `python3 "$SD/scripts/seed_edit_diff.py" hunks "$SEED_BASE" "$SEED_ABS"` 한 줄을 넣는다. `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_framing_review_contract.sh` → Step 1 의 첫 단언이 실패하는지 본다. `git checkout HEAD -- plugins/spec-distill/skills/intent-sync/SKILL.md` 뒤 `git diff HEAD --stat` 이 비고, 다시 돌려 GREEN 인지 본다.

---

### Task 2: `seed_edit_screen.py` 의 `--final` 을 지운다

**Files:**
- Modify: `plugins/spec-distill/scripts/seed_edit_screen.py` (6 · 351 · 376 · 469 · 511)
- Modify: `plugins/spec-distill/tests/test_seed_edit_screen.sh` (27 · 315–318 · 552–553 · 592–593)

**Interfaces:**
- Consumes: Task 1 뒤 SKILL 에 `--final` 호출이 없다.
- Produces: `build_screen(hunks_doc: dict, reasons_path: str, state_dir: str, width: int = docreview_config.ASK_WIDTH_DEFAULT) -> dict`. `screen` 은 `--final` 을 받지 않는다(argparse 가 알 수 없는 인자로 rc 2).

- [ ] **Step 1: 실패하는 단언**

`test_seed_edit_screen.sh` 315–318(`scr fixok --final` 과 그 세 단언)을 아래로 바꾼다.

```bash
python3 "$X" screen --hunks "$TMP/fixok/hunks.json" --reasons "$TMP/fixok/state/hunk-reasons.txt" --state-dir "$TMP/fixok/state" --final >/dev/null 2>"$TMP/fixok/final.err"; rc=$?
assert_eq "$rc" "2" "screen 은 --final 을 받지 않는다(알 수 없는 인자)"
assert_contains "$(cat "$TMP/fixok/final.err")" "unrecognized arguments: --final" "--final 을 알 수 없는 인자로 알린다"
```

경로는 `scr()`(27)가 쓰는 경로와 같다. rc 와 사유를 함께 무는 것은 「제거한 플래그가 rc 2 락을 공허하게 만든다」 함정을 막는다 — 다른 이유의 rc 2 로 통과하지 않는다.

- [ ] **Step 2: RED 확인**

Run: `bash plugins/spec-distill/tests/test_seed_edit_screen.sh 2>&1 | grep -E '^(no|FAIL)'`
Expected: 새 두 단언이 실패한다(지금은 `--final` 을 받아 rc 0).

- [ ] **Step 3: 스크립트 편집**

- 6 사용법 줄의 ` [--final]` 을 뺀다.
- 351 `build_screen(..., final: bool = False, width: …)` 에서 `final` 매개변수를 지운다.
- 376 권장 조건 끝의 ` and not final` 을 지운다.
- 469 `sc.add_argument("--final", action="store_true")` 를 지운다.
- 511 `build_screen(doc, a.reasons, a.state_dir, a.final, width)` → `build_screen(doc, a.reasons, a.state_dir, width)`.
- 다른 호출자가 없는지 `git grep -n 'build_screen(' -- plugins shared` 로 본다.

- [ ] **Step 4: 남은 `--final` 단언 정리**

- 552–553(`cp -R … q5f; scr q5f --final` 과 그 단언)을 지운다.
- 27 `scr()` 머리 주석의 ` [--final]` 을 뺀다.
- 592–593 의 파일 이름 `hunks-final.json` → `hunks-other.json`(두 곳). 동작은 같다 — 「다른 화면의 JSON」 을 흉내 내는 이름일 뿐이다.

- [ ] **Step 5: GREEN 확인**

Run: `bash plugins/spec-distill/tests/test_seed_edit_screen.sh && bash plugins/spec-distill/tests/test_framing_review_contract.sh`
Expected: 둘 다 exit 0.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/seed_edit_screen.py plugins/spec-distill/tests/test_seed_edit_screen.sh
git commit -m "refactor(spec-distill): 부르는 곳이 없어진 seed_edit_screen --final 을 지운다"
```

---

### Task 3: 판 올림 · 기록 · 전수 확인

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`
- Modify: `plugins/spec-distill/CHANGELOG.md`
- Modify: `docs/removed-tests.md`

- [ ] **Step 1: 판**

`git fetch origin main && git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep version` 으로 기본 브랜치 판을 본다. 12.1.1 이면 `"version": "12.2.0"`, 그보다 높으면 그 판의 minor 를 올린다.

- [ ] **Step 2: CHANGELOG**

맨 위에 더한다(날짜는 커밋 날):

```markdown
## [12.2.0] — 2026-12-03

### Removed
- **intent-sync 확정 직전 저자 편집 공시(옛 검사 2)** — 확정 게이트 앞에서 바뀐 문장을 다시 전부 보이고 덩어리마다 「그대로 둔다 / 되돌린다」 를 묻던 화면을 뺀다. 확정 직전 검사는 셋(표시 · 문구 없는 drop · 구조)이다. 라운드 게이트의 공시는 그대로다. 마지막 라운드 뒤의 편집(적용한 `fix` · 되살림 · 표시 떼기)은 따로 보이지 않는다 — 다시 보려면 확정 게이트의 「수정 필요」. `seed_edit_screen.py screen --final` 도 뺀다.
- 재결정 기록 — 원래: 확정 직전 공시는 마지막 라운드 뒤 편집이 보이는 유일한 자리(2026-09-16 framing-intent-drift §5.5 변경 D) / 재결정: 확정 직전에는 묻지 않는다 / 근거: 사용자 「끝에서 한 번 더 묻는 게 군더더기야」(2026-12-03)
```

- [ ] **Step 3: `docs/removed-tests.md`**

`## 항목` 끝에 설계문서 「지우거나 줄이는 확인」 표의 행마다 한 줄을 파일 머리의 꼴로 더한다. 판정은 「지우기(동작이 사라져 지킬 문장이 없음)」 또는 「줄임(…)」, 「지금 지키는 것」 은 표의 겹침 칸대로(T8 행은 `test_ledger_wiring.sh` T8 관문(a) 의 drop 단언). PR 번호 칸은 `PR #<번호>` 로 두고 PR 을 연 뒤 채운다.

- [ ] **Step 4: 전수 grep**

Run:
```bash
git grep -n -E 'hunks-final|seed_edit_screen.py" screen .*--final|검사 넷|확정 직전 검사 2|확정 게이트 직전 화면' -- 'plugins/spec-distill/*' 'shared/*' ':!plugins/spec-distill/CHANGELOG.md'
```
Expected: 0줄. 양성 대조로 `git grep -c 'hunks-final' origin/main -- 'plugins/spec-distill/*'` 가 0 이 아닌지 먼저 본다. `shared/` 아래 심볼릭 링크로 실린 파일은 `git ls-files -s shared | grep ^120000` 로 따로 센다.

- [ ] **Step 5: validate**

Run: `claude plugin validate plugins/spec-distill`
Expected: 오류 없음.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/removed-tests.md
git commit -m "chore(spec-distill): 12.2.0 — 확정 직전 저자 편집 공시 제거 기록"
```

머지 전 스위트 전체 대조는 PR 단계에서 한 번 돈다.
