# 정리된 글 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 화면 글 공통 지침의 제목 · 목록 줄을 분명히 하고, seed 의 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓰게 하는 지침 셋을 고친다 — 스크립트는 하나도 고치지 않는다.

**Architecture:** 글(지침 · 규약 · 템플릿 예시)만 고친다. 지금 문법과 출처 판정이 이미 그 꼴을 받으므로, 그 사실을 테스트할 자리 두 곳의 테스트로 못 박는다. 판 올림은 PR 직전에 리더가 기본 브랜치의 판 위에서 한다.

**Tech Stack:** 마크다운 지침 글 · bash 테스트(`shared/tests/assert.sh`) · python3 스크립트(읽기만)

**Spec:** `docs/superpowers/specs/2026-12-05-structured-text-guideline-design.md`

## Global Constraints

- 스크립트를 고치지 않는다: `seed_body.py` · `check_seed.py` · `seed_provenance.py` · `seed_edit_screen.py` · `seed_edit_diff.py` · `build_seed_inline_blob.py`. brief 템플릿(`templates/interview-brief-template.md`) · `check_brief.py` · `skills/context-build/` 도 고치지 않는다(설계 §3 · AC4).
- 고친 지침 문장의 글자를 무는 확인을 만들지 않는다(설계 「테스트할 자리」 의 두지 않는 확인). seed 본문에 칸 존재 검사를 더하지 않는다(AC6).
- 공통 지침 파일에서 고치는 줄은 제목 · 목록 줄 하나뿐이다(AC1). 적용 범위 줄과 뒤의 두 문장(표의 칸 · 굵은 글씨)은 글자 그대로 둔다.
- 판 번호를 이 계획에 숫자로 박지 않는다. 얼마나 올릴지(마이너)만 정하고, 숫자는 PR 을 열 때 그때의 기본 브랜치 판 위에서 리더가 정한다. 싣는 플러그인은 「머지 시점에 공통 지침을 링크로 싣는 것 전부」 다(AC7).
- 전체 스위트는 머지 전에 리더의 대조가 한 번 돈다. 과제 안에서는 아래 과제마다 적은 테스트만 돌린다. 전체 스위트를 돌려야 할 때는 이 명령으로만 돌린다 — 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 줄과 경로를 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/suite-lock --owner e5-plan --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`
- 셸 테스트는 `PYTHONDONTWRITEBYTECODE=1` 로 돌리고 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다. 임시 파일은 `TMPDIR=/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-obvious-tradeoff-text-brief/files/tmp/e5-plan` 아래에 둔다.
- 커밋은 pathspec 으로만(`git commit -- <경로>`). `git stash` 를 쓰지 않는다. 커밋 설명은 한국어, `type(scope)` 는 영어.
- 설계문서를 되돌리지 않는다 — 리더가 같은 worktree 에서 고칠 수 있다.
- 로드맵 수정(설계 §4 — E5 블록 · 공통 목표 · 결정 기록)은 이 계획 밖이다. 리더가 따로 로드맵 수정 PR 로 한다. README 는 고치지 않는다(설계 §4).
- 글을 줄바꿈해 감쌀 때는 원래 띄어 쓴 자리에서만 감싼다(아래 확인 절차가 공백을 한 칸으로 접어 대조한다).

## Review Focus

- **확인 표시 문장을 문단의 첫 항목으로 쓴 seed** — 「다시 검증할 것 —」 바로 뒤 문장은 접두를 품어 확인 기록과 글자가 달라지므로 표시가 떨어진다. 지금도 있는 한계로 두기로 했다(설계 지휘 기록 「참고 4건의 처리」). 계획은 지침 글자를 바꾸지 않고 테스트도 두지 않는다 — 한계를 테스트로 박으면 고칠 때 방해가 된다.
- **줄 머리에 번호를 붙인 항목**(`1. …`) — 문법이 「줄 머리가 산문이 아니다」 로 거부한다(2026-12-05 돌려 확인 — rc 1). 조용히 지나가지 않으므로 지침 문장이 미리 말하는 것으로 충분하다. 날짜로 시작하는 줄(`2026-12-05 에 …`)은 목록이 아니라 받는다(돌려 확인 — rc 0).
- **줄 끝 공백 둘(마크다운 강제 줄바꿈)** — 문법이 받고 출처 판정이 줄마다 한 문장으로 가른다(돌려 확인). 테스트하지 않는다.
- **공통 지침이 길어져 사전 검사가 실은 글에서 kill switch 절이 앞 5,000토큰 밖으로 밀림** — 고친 문장을 실은 사본으로 재 보니 kill switch 절 63행 · 경계 151행(지금 154행)이라 여유가 있다. Task 3 이 `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` 를 돌려 지킨다.
- **사람이 마크다운으로 렌더링해 본 seed** — 한 문단 안의 줄이 붙어 보인다. 설계가 받아들인 것이다(Approaches 가 — 에이전트는 원문을 읽는다). 테스트하지 않는다.

---

## File Structure

| 파일 | 하는 일 | 과제 |
|---|---|---|
| `plugins/spec-distill/tests/fixtures/seed-reverify-lines.md` (새 파일) | 한 줄에 한 항목인 「다시 검증할 것」 문단을 가진 seed 픽스처 | 1 |
| `plugins/spec-distill/tests/test_check_seed.sh` | 위 픽스처를 게이트가 받는지 본다 | 1 |
| `plugins/spec-distill/tests/test_seed_provenance.sh` | 그 문단을 출처 판정이 줄마다 가르는지, 확인 표시가 남는지 본다 | 1 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md` | seed 쓰는 지침(「확정 표시와 «다시 검증할 것»」 절) | 2 |
| `plugins/spec-distill/references/compression.md` | 압축 규약(「확정 표시와 마지막 문단」 절) | 2 |
| `plugins/spec-distill/templates/interview-seed-template.md` | seed 예시의 마지막 문단 | 2 |
| `shared/style/plain-language.md` | 공통 지침의 제목 · 목록 줄 | 3 |
| 공통 지침을 싣는 플러그인의 `.claude-plugin/plugin.json` · `CHANGELOG.md` | 판 올림 | 4 (리더, PR 직전) |
| 설계문서 `## 미룸` 표(미룸이 생길 때만) | 마지막 전체 리뷰의 미룸 · 빠짐 | 5 (PR 직전) |

---

### Task 1: 테스트할 자리 두 동작을 테스트로 (AC5)

지금 문법과 출처 판정이 이미 이 꼴을 받는다(설계 §2 「읽는 쪽은 그대로다」). 그래서 새 테스트는 처음부터 통과한다 — 「쓰는 차례」 의 실패 보기는 테스트 자신의 입력을 망가뜨려서 한 번씩 본다(`docs/testing.md` 「망가뜨려 보기」 의 「그 밖에 새로 쓰거나 고친 확인」).

**Files:**
- Create: `plugins/spec-distill/tests/fixtures/seed-reverify-lines.md`
- Modify: `plugins/spec-distill/tests/test_check_seed.sh` (양성 대조 블록 뒤, `finish` 앞)
- Modify: `plugins/spec-distill/tests/test_seed_provenance.sh` (`finish` 바로 앞)

**Interfaces:**
- Consumes: 없음
- Produces: 없음(테스트만)

- [ ] **Step 1: 픽스처를 만든다** — `plugins/spec-distill/tests/fixtures/seed-reverify-lines.md`, 글자 그대로:

```markdown
---
type: interview-seed
next_phase: spec-distill:context-build
audit_file: seed-one-sentence.audit.md
---

로그인이 가끔 실패하는데 왜인지 모르겠다.

다시 검증할 것 — 세션 스토어가 원인이라는 것은 추론이다.
재현 빈도는 묻지 않았다.
모바일에서도 나는지는 확인하지 않았다.
```

- [ ] **Step 2: `test_check_seed.sh` 에 케이스를 더한다** — 양성 대조 블록 뒤, `finish` 앞. 있는 꼴(`run_gate` · `ok`/`no`)을 따른다:

```bash
# 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓴 seed 를 받는다 — 지침(intent-sync · compression.md)이
# 시키는 꼴을 문법이 거부하게 되면 여기가 RED 다(설계 2026-12-05 정리된 글 · 테스트할 자리).
run_gate "$FIX/seed-reverify-lines.md" "$GOOD_AUDIT"
[ $? -eq 0 ] \
  && ok "한 줄에 한 항목인 「다시 검증할 것」 문단을 받는다" \
  || no "한 줄에 한 항목인 「다시 검증할 것」 문단이 막힌다 — 지침이 시키는 꼴을 문법이 거부한다"
```

- [ ] **Step 3: `test_seed_provenance.sh` 에 케이스 셋을 더한다** — `finish` 바로 앞. 확인 기록(풀이 줄) 꼴은 이 파일의 「«(사용자 확인)» 은 문장 경계다」 절(`k.audit.md`)과 같다:

```bash
# ── 「다시 검증할 것」 문단 — 한 줄에 한 항목(설계 2026-12-05 정리된 글 §2) ─────────────
# 출처 판정은 줄바꿈이 아니라 문장 부호와 확인 표시 뒤에서 가른다. 지침은 항목마다 마침표로 끝내고,
# 확인 표시 문장은 표시로 줄을 끝내게 한다 — 그 꼴에서 줄마다 문장 하나 · 표시 유지를 본다.
printf -- '---\ntype: interview-seed\n---\n\n로그인이 가끔 실패한다.\n\n다시 검증할 것 — 세션 스토어가 원인이라는 것은 추론이다.\n재현 빈도는 묻지 않았다.\n모바일에서도 나는지는 확인하지 않았다.\n' > "$TMP/r1.md"
python3 "$P" classify "$TMP/r1.md" > "$TMP/r1.json"
assert_eq "$(j "$TMP/r1.json" '[(s["text"], s["basis"]) for s in d["sentences"]][1:]')" \
  "[('다시 검증할 것 — 세션 스토어가 원인이라는 것은 추론이다.', 'reverify_paragraph'), ('재현 빈도는 묻지 않았다.', 'reverify_paragraph'), ('모바일에서도 나는지는 확인하지 않았다.', 'reverify_paragraph')]" \
  "한 줄에 한 항목: 줄마다 문장 하나로 갈리고 전부 「다시 검증할 것」 문단이다"
cat > "$TMP/r2.audit.md" <<'EOF'
---
type: interview-seed-audit
---

## 1. 원문

로그인 고쳐줘.

## 2. 질문 전체

### 라운드 1

- 확인 질문: 라운드 1
  - 내가 읽은 것: 「OAuth 를 쓴다」 — 고름
EOF
printf -- '---\ntype: interview-seed\n---\n\n로그인이 가끔 실패한다.\n\n다시 검증할 것 — 로그는 한 번만 봤다.\nOAuth 를 쓴다 (사용자 확인)\n재현 빈도는 묻지 않았다.\n' > "$TMP/r2.md"
python3 "$P" classify "$TMP/r2.md" --audit "$TMP/r2.audit.md" > "$TMP/r2.json"
assert_eq "$(j "$TMP/r2.json" '[(s["provenance"], s["confirmed"], s["basis"]) for s in d["sentences"] if s["text"] == "OAuth 를 쓴다"]')" \
  "[('user', True, 'confirmed_reading')]" \
  "한 줄에 한 항목: 마침표로 끝난 줄 뒤에 글자 그대로 옮긴 확인 문장이 표시를 지닌다"
assert_eq "$(j "$TMP/r2.json" 'len(d["sentences"]), [s["basis"] for s in d["sentences"] if s["text"] == "재현 빈도는 묻지 않았다."]')" \
  "(4, ['reverify_paragraph'])" \
  "한 줄에 한 항목: 마침표 없는 확인 문장이 표시로 줄을 끝내면 다음 줄은 따로 「다시 검증할 것」 문장이다"
python3 "$P" marks "$TMP/r2.md" "$TMP/r2.audit.md" > "$TMP/r2m.json"; rc=$?
assert_eq "$rc $(j "$TMP/r2m.json" 'd["marked"], d["invalid"]')" "0 (1, [])" "한 줄에 한 항목: marks 도 그 표시를 근거 있는 것으로 본다"
```

- [ ] **Step 4: 두 테스트를 돌려 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_check_seed.sh && PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_seed_provenance.sh`
Expected: 두 파일 모두 `Fail: 0`. `test_check_seed.sh` 는 Total 7(지금 6 + 1), `test_seed_provenance.sh` 는 Total 87(지금 83 + 4).

- [ ] **Step 5: 커밋한다** — 아래 망가뜨려 보기가 작업 트리를 고치기 전에 커밋해 둔다.

```bash
git add plugins/spec-distill/tests/fixtures/seed-reverify-lines.md
git commit -m "test(spec-distill): 한 줄에 한 항목인 「다시 검증할 것」 문단을 게이트와 출처 판정이 받는지 본다" -- plugins/spec-distill/tests/fixtures/seed-reverify-lines.md plugins/spec-distill/tests/test_check_seed.sh plugins/spec-distill/tests/test_seed_provenance.sh
```

- [ ] **Step 6: 새 확인이 실패할 수 있음을 한 번씩 본다** — 변이마다 고치고, 돌리고, `git checkout HEAD -- <파일>` 로 되돌린다. 넷 다 끝나면 `git diff HEAD --stat` 가 빈 것을 본다.

| 변이 | 고치는 곳 | 실패해야 하는 단언 |
|---|---|---|
| M1 | 픽스처의 「재현 빈도는」 줄 머리에 `- ` 를 붙인다 | `test_check_seed.sh` 「한 줄에 한 항목인 … 받는다」 |
| M2 | `test_seed_provenance.sh` 의 r1 `printf` 에서 「모바일에서도」 앞의 `\n` 을 `\n\n` 으로 | 「줄마다 문장 하나로 갈리고 전부 …」 |
| M3 | r2 `printf` 의 「로그는 한 번만 봤다.」 에서 마침표를 뺀다 | 「마침표로 끝난 줄 뒤에 … 표시를 지닌다」 |
| M4 | r2 `printf` 에서 ` (사용자 확인)` 을 뺀다 — 같은 글자가 위 `k.md` 의 `printf` 에도 있으니 r2 줄(「…\n재현 빈도는」 앞)에서만 | 「마침표 없는 확인 문장이 표시로 줄을 끝내면 …」 |

Run (변이마다): 해당 테스트 파일 하나
Expected: 그 단언이 `✗` 로 나오고 Fail ≥ 1. 되돌린 뒤 다시 돌려 `Fail: 0`. (2026-12-05 계획 때 복사본에서 넷 모두 RED 를 확인했다.)

---

### Task 2: seed 쓰는 지침 셋 (AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` — 「### 확정 표시와 «다시 검증할 것»」 절의 둘째 불릿(지금 84–87행)
- Modify: `plugins/spec-distill/references/compression.md` — 「## 확정 표시와 마지막 문단」 절의 첫 문단(지금 56–59행)
- Modify: `plugins/spec-distill/templates/interview-seed-template.md` — 예시 펜스 안 마지막 문단

**Interfaces:**
- Consumes: Task 1 의 두 테스트(돌리기만)
- Produces: 없음

- [ ] **Step 1: AC2 · AC3 확인을 고치기 전에 돌려 지금 상태를 본다** — 커밋하지 않는 확인이다. AC2 의 「산문으로 나열」 은 intent-sync 에서 두 줄에 걸쳐 있어(「…산문으로」 / 「나열합니다.」) 한 줄 검색은 고치기 전에도 통과한다 — 그래서 공백(줄바꿈 포함)을 한 칸으로 접고 굵은 글씨 표시 `**` 를 뗀 글에서 찾고, 옛 문장의 없음과 함께 새 문장의 있음을 본다. 아래를 `$TMPDIR/ac23.py` 로 저장해 쓴다.

```python
import re
def flat(p):
    return re.sub(r"\s+", " ", open(p, encoding="utf-8").read().replace("**", ""))
SK = "plugins/spec-distill/skills/intent-sync/SKILL.md"
CM = "plugins/spec-distill/references/compression.md"
want = {
    SK: "마지막 문단은 «다시 검증할 것 —»로 시작해, Phase 0 이 추론·외부·열린 것으로 아는 항목을 한 줄에 하나씩 씁니다. 항목마다 온전한 문장으로 쓰고 마침표로 끝냅니다 — 마침표가 없으면 다음 줄과 한 문장으로 읽힙니다. «(사용자 확인)» 이 붙은 문장은 글자를 고치지 않고 그 표시로 줄을 끝냅니다 — 마침표를 더하면 확인 기록과 글자가 달라져 표시가 떨어집니다. 줄 머리에 `-` 나 번호를 붙이지 않습니다 — seed 검사가 목록 표지를 거부합니다. 항목 안에서 줄을 바꾸지 않습니다 — 줄 하나가 항목 하나로 읽히게 하려는 것입니다. 줄 사이에 빈 줄도 넣지 않습니다 — 빈 줄은 문단을 갈라 뒤 항목이 이 문단에서 빠집니다.",
    CM: "마지막 문단은 «다시 검증할 것 —»로 시작해 추론·외부·열린 항목을 한 줄에 하나씩 쓴다 — 항목마다 마침표로 끝내되 «(사용자 확인)» 이 붙은 문장은 글자를 고치지 않고 그 표시로 줄을 끝내고, 줄 머리 표지(`-` · 번호) · 항목 안 줄바꿈 · 빈 줄을 넣지 않는다.",
}
for p, s in want.items():
    t = flat(p)
    print("AC2", p, "옛 문장 남음" if "산문으로 나열" in t else "옛 문장 없음", "/", "새 문장 있음" if s in t else "새 문장 없음")
tpl = open("plugins/spec-distill/templates/interview-seed-template.md", encoding="utf-8").read()
last = re.search(r"```markdown\n(.*?)\n```", tpl, re.S).group(1).strip().split("\n\n")[-1].split("\n")
print("AC3", len(last), all(l.endswith(".") for l in last), last[0].startswith("다시 검증할 것 —"))
```

Run: `python3 "$TMPDIR/ac23.py"`
Expected (고치기 전): AC2 두 줄 모두 `옛 문장 남음 / 새 문장 없음`, `AC3 2 False True`.

- [ ] **Step 2: intent-sync 의 불릿을 고친다** — 지금 불릿(「- **마지막 문단은 «다시 검증할 것 —»로 시작**해, …」 부터 「…dispatch 의 입력으로 씁니다.」 까지 네 줄)을 아래로 바꾼다. 규칙 문장은 설계 §2 의 고친 뒤 글자이고, 예시 두 줄은 이 계획이 정한 글자다(항목 하나가 줄 하나로 보이게 — 예시 줄은 감싸지 않는다). 펜스를 쓰지 않는다 — 이 파일의 펜스 수와 차례를 읽는 테스트가 여럿이다.

```markdown
- **마지막 문단은 «다시 검증할 것 —»로 시작**해, Phase 0 이 추론·외부·열린 것으로 아는 항목을 한 줄에
  하나씩 씁니다. 항목마다 온전한 문장으로 쓰고 마침표로 끝냅니다 — 마침표가 없으면 다음 줄과 한 문장으로
  읽힙니다. «(사용자 확인)» 이 붙은 문장은 글자를 고치지 않고 그 표시로 줄을 끝냅니다 — 마침표를 더하면
  확인 기록과 글자가 달라져 표시가 떨어집니다. 줄 머리에 `-` 나 번호를 붙이지 않습니다 — seed 검사가
  목록 표지를 거부합니다. 항목 안에서 줄을 바꾸지 않습니다 — 줄 하나가 항목 하나로 읽히게 하려는
  것입니다. 줄 사이에 빈 줄도 넣지 않습니다 — 빈 줄은 문단을 갈라 뒤 항목이 이 문단에서 빠집니다. 예:
  «다시 검증할 것 — 종료 술어가 이벤트 완료라는 것은 Phase 0 이 구현을 읽고 본 원인 후보이지 확정이 아니다.
  재현 조건은 사용자에게 묻지 않았다.»
  Phase 1 은 이 문단을 R1 의 «지금 이해»·질문의 재료와 coverage-mapper 첫 dispatch 의 입력으로 씁니다.
```

- [ ] **Step 3: compression.md 의 문장을 고친다** — 「추론·외부·열린 항목을 산문으로 나열한다.」 한 문장만 아래로 바꾼다. 앞의 「**마지막\n문단은 «다시 검증할 것 —»로 시작**해」 와 뒤의 「그 밖의 문장은 전부 미확인이다. 태그가 아니라 산문인 이유는 …」 은 글자 그대로 둔다(설계 §2). 줄 감싸기는 띄어 쓴 자리에서만.

새 문장: `추론·외부·열린 항목을 한 줄에 하나씩 쓴다 — 항목마다 마침표로 끝내되 «(사용자 확인)» 이 붙은 문장은 글자를 고치지 않고 그 표시로 줄을 끝내고, 줄 머리 표지(`-` · 번호) · 항목 안 줄바꿈 · 빈 줄을 넣지 않는다.`

- [ ] **Step 4: 템플릿 예시의 마지막 문단을 고친다** — 펜스 안 마지막 두 줄(「다시 검증할 것 — 클라이언트 경합은 … 서버 로그가 없었다는 것은」 / 「그때 한 번 본 것이라 다시 봐야 한다.」)을 이 계획이 정한 아래 두 줄로 바꾼다. 내용은 같고 항목 경계만 줄로 옮긴다 — 아래 「문장별 판정」 표의 마지막 행은 그대로 참이다.

```
다시 검증할 것 — 클라이언트 경합은 내 의심이지 확인된 것이 아니다.
서버 로그가 없었다는 것은 그때 한 번 본 것이라 다시 봐야 한다.
```

- [ ] **Step 5: AC2 · AC3 확인을 다시 돌린다**

Run: `python3 "$TMPDIR/ac23.py"`
Expected: AC2 두 줄 모두 `옛 문장 없음 / 새 문장 있음`, `AC3 2 True True`.

- [ ] **Step 6: 고친 글에 닿는 지금 있는 확인과 Task 1 의 테스트를 돌린다** — 설계가 꼽은 확인 둘(템플릿 예시 · 규칙 문장), 칸 존재 검사 락(AC6), Task 1 의 두 테스트다.

Run:
```bash
for t in test_request_framing_entry test_seed_one_sentence test_check_seed test_seed_provenance; do PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/$t.sh | tail -1; done
(cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 uv run --frozen python -m unittest grammar_vs_markdown_it_check 2>&1 | tail -1)
```
Expected: 셸 테스트 넷 모두 `Fail: 0`, 마지막 줄 `OK`. 하나라도 실패하면 그 단언이 무엇을 지키는지 읽고 — 고친 글이 그 뜻을 그대로 지니는데 글자 대조만 어긋나면 단언을 뜻을 싣는 가장 짧은 낱말로 맞추고(지우지 않는다) 이유를 커밋에 적는다. 뜻이 어긋나면 글을 고친다. (2026-12-05 계획 때 이 다섯은 고치기 전 모두 통과했다.)

- [ ] **Step 7: 커밋한다**

```bash
git commit -m "feat(spec-distill): seed 의 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓰게 한다" -- plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/references/compression.md plugins/spec-distill/templates/interview-seed-template.md
```

---

### Task 3: 공통 지침의 한 줄 (AC1 · AC8)

**Files:**
- Modify: `shared/style/plain-language.md` — 제목 · 목록 줄(지금 6행)

**Interfaces:**
- Consumes: 없음
- Produces: 없음

- [ ] **Step 1: AC8 확인을 고치기 전에 돌린다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 plugins/spec-distill/scripts/entry_preflight.py spec-distill intent-sync | grep -cF '이유와 결과를 잇는 설명은 문장으로 쓰고 조각으로 끊지 않는다.'`
Expected: `0`

- [ ] **Step 2: 그 줄을 바꾼다** — 한 줄 전체를 바꾼다. 다른 줄은 건드리지 않는다.

- 지금: `- 제목과 목록으로 나누되 표의 칸은 짧게 쓴다. 굵은 글씨는 꼭 필요한 곳에만 쓴다.`
- 고친 뒤: `- 긴 산문 대신 제목 · 목록 · 계층으로 나눠 쓴다 — 훑어 읽고 필요한 곳을 찾기 쉽게 하려는 것이다. 이유와 결과를 잇는 설명은 문장으로 쓰고 조각으로 끊지 않는다. 표의 칸은 짧게 쓴다. 굵은 글씨는 꼭 필요한 곳에만 쓴다.`

- [ ] **Step 3: AC1 · AC8 을 확인한다**

Run:
```bash
git diff --numstat -- shared/style/plain-language.md
PYTHONDONTWRITEBYTECODE=1 python3 plugins/spec-distill/scripts/entry_preflight.py spec-distill intent-sync | grep -cF '이유와 결과를 잇는 설명은 문장으로 쓰고 조각으로 끊지 않는다.'
```
Expected: `1	1	shared/style/plain-language.md` 와 `1`.

- [ ] **Step 4: 공통 지침을 읽는 테스트를 돌린다** — 설계가 꼽은 「공통 지침 파일을 읽는 테스트」 들이다. `test_critiquing_artifacts_skill.sh` 는 지침이 길어져도 kill switch 절이 앞 5,000토큰 안에 남는지 본다(Review Focus).

Run:
```bash
for t in shared/tests/test_plain_language_block.sh shared/tests/test_entry_preflight.sh shared/tests/test_window_phrases.sh shared/tests/test_skill_reference_pointers.sh plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh plugins/spec-distill/tests/test_roadmap_write.sh; do printf '%s ' "$t"; PYTHONDONTWRITEBYTECODE=1 bash "$t" | tail -1; done
```
Expected: 여섯 모두 `Fail: 0`. 실패하면 Task 2 Step 6 과 같은 방식으로 다룬다.

- [ ] **Step 5: 커밋한다**

```bash
git commit -m "feat(shared): 화면 글 지침이 긴 산문 대신 제목 · 목록 · 계층으로, 이유는 문장으로 쓰라고 말한다" -- shared/style/plain-language.md
```

---

### Task 4: 판 올림과 CHANGELOG (AC7) — 리더가 PR 직전에

이 과제는 구현 담당자가 하지 않는다. 리더가 PR 을 열기 직전, 기본 브랜치를 합친 뒤에 돈다(설계 Constraints — PR 을 열기 전과 머지 전에 판을 다시 센다). 합칠 때 PR #391 이 먼저 머지됐으면 `shared/style/plain-language.md` 에서 충돌이 하나 난다 — #391 이 바로 윗줄(선택지 줄)을 고쳐서다. #391 의 선택지 줄과 이 브랜치의 제목 · 목록 줄을 둘 다 남긴다(2026-12-05 `git merge-file` 로 재현해 확인).

**Files:**
- Modify: 머지 시점에 `references/plain-language.md` 링크를 가진 플러그인마다 `plugins/<p>/.claude-plugin/plugin.json` · `plugins/<p>/CHANGELOG.md`

**Interfaces:**
- Consumes: Task 2 · 3 의 커밋
- Produces: 없음

- [ ] **Step 1: 싣는 플러그인을 센다**

Run: `git ls-files -s 'plugins/*/references/plain-language.md' | awk '$1==120000{print $4}' | cut -d/ -f2`
Expected: 지금은 `plugin-audit` · `project-init` · `quality-gates` · `spec-distill` 넷. plugin-audit 를 걷어내는 일이 먼저 머지됐으면 셋이다 — 나온 것 전부를 올린다.

- [ ] **Step 2: 판을 정한다** — 플러그인마다 `git show origin/main:plugins/<p>/.claude-plugin/plugin.json` 의 판에서 마이너 하나를 올린다(`x.y.z` → `x.(y+1).0`). 이 브랜치의 판이 아니라 기본 브랜치 쪽 판을 직접 본다 — 같은 판 숫자로 올린 `plugin.json` 은 충돌 없이 합쳐진다.

- [ ] **Step 3: `plugin.json` 의 `version` 을 바꾸고 CHANGELOG 맨 위에 절을 더한다** — 머리 줄 `## [<새 판>] — <그날 날짜>`, 그 아래 `### Changed` 와 아래 항목. 넷 모두 첫 항목을 싣고, spec-distill 은 둘째 항목도 싣는다.

```markdown
- 「사람에게 쓰는 글」 공통 지침의 제목 · 목록 줄이 긴 산문 대신 제목 · 목록 · 계층으로 나눠 쓰고, 이유와 결과를 잇는 설명은 문장으로 쓴다고 말한다. 적용 범위는 그대로다(사용자에게 보이는 글).
```

```markdown
- intent-sync 가 seed 의 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓴다 — 항목마다 마침표로 끝내고(«(사용자 확인)» 이 붙은 문장은 그 표시로 줄을 끝낸다), 줄 머리 표지 · 항목 안 줄바꿈 · 빈 줄을 넣지 않는다. seed 문법과 검사는 그대로다.
```

- [ ] **Step 4: CHANGELOG 정합을 돌린다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash shared/tests/test_changelog_integrity.sh | tail -1`
Expected: `Fail: 0`

- [ ] **Step 5: 커밋한다**

```bash
git commit -m "chore(release): 공통 지침을 싣는 플러그인의 판을 올린다" -- plugins/*/.claude-plugin/plugin.json plugins/*/CHANGELOG.md
```

---

### Task 5: 고치지 않을 파일 확인과 마지막 전체 리뷰 (AC4) — PR 직전

Task 4 뒤, PR 을 만들기 전에 돈다. 고치는 파일은 없다(리뷰가 미룸을 낳으면 설계문서 `## 미룸` 표만).

**Files:**
- Modify: (미룸이 생길 때만) `docs/superpowers/specs/2026-12-05-structured-text-guideline-design.md` 의 `## 미룸` 표

**Interfaces:**
- Consumes: Task 1–4 의 커밋
- Produces: `$TMPDIR/e5-final-review.md`(git 이 추적하지 않는 리뷰 보고)

- [ ] **AC4 를 본다** — 기본 브랜치와의 diff 에 고치지 않을 파일이 없는지.

Run: `git diff --name-only origin/main...HEAD -- plugins/spec-distill/scripts/seed_body.py plugins/spec-distill/scripts/check_seed.py plugins/spec-distill/scripts/seed_provenance.py plugins/spec-distill/scripts/seed_edit_screen.py plugins/spec-distill/scripts/seed_edit_diff.py plugins/spec-distill/scripts/build_seed_inline_blob.py plugins/spec-distill/templates/interview-brief-template.md plugins/spec-distill/scripts/check_brief.py plugins/spec-distill/skills/context-build/`
Expected: 빈 출력.

- [ ] **마지막 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC 여덟(AC1–AC8)을 글로 싣는다. 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐 가운데 하나)로 보고하고, 그 보고를 git 이 추적하지 않는 파일(`$TMPDIR/e5-final-review.md`)에 적는다. 리뷰는 설계문서 `## 있는 것 검토` 절이 고른 것(공통 지침의 있는 줄을 고침 · 문법이 문단 안 줄바꿈을 받는 것 · 출처 판정의 문장 가르기 · 네이티브 서식 습관)을 실제로 썼는지 — 같은 것을 다시 만들지 않았는지(새 검사 · 새 문법 · 새 줄) — 도 묻는다. 리뷰 하위 agent 에게 보내는 글에는 Global Constraints 의 전체 스위트 잠금 줄과 경로를 그대로 싣는다.
- [ ] **미룸 정리** — 미룸 · 빠짐 판정과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- [ ] **PR 을 만들기 전에** 아래를 돌려 경고를 사용자에게 보인다.

Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-05-structured-text-guideline-design.md "$TMPDIR/e5-final-review.md"`

- [ ] 사람에게 쓰는 글(보고 · PR 본문)은 공통 지침을 따른다 — 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에, 첫 줄에 상태, 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다).

## 설계에 없던 결정 (계획이 정한 것)

- 판: 공통 지침을 싣는 플러그인 모두 **마이너**로 올린다 — 지침 문장이 모델이 쓰는 글을 바꾸는 변경이고, 같은 파일을 고친 E2(PR #391)도 넷 모두 마이너로 올렸다. 숫자는 리더가 PR 때 정한다(Task 4).
- intent-sync 예시: 두 항목을 줄을 바꿔 보이는 글자 — 「다시 검증할 것 — 종료 술어가 … 확정이 아니다.」 / 「재현 조건은 사용자에게 묻지 않았다.」. 펜스 없이 «…» 안에 쓴다(그 파일의 펜스를 세는 테스트가 여럿이다).
- 템플릿 예시: 지금 두 문장의 경계만 줄로 옮긴다(내용 그대로).
- 맞춰야 하는 지금 있는 테스트: 없다고 보았다 — `test_request_framing_entry.sh` 의 템플릿 마지막 문단 확인은 「마지막 문단이 «다시 검증할 것 —» 로 시작」 갈래로 통과하고, `grammar_vs_markdown_it_check.py` 는 고친 예시도 산문 줄뿐이며, kill switch 토큰 경계는 여유가 있다(63행 < 151행). 과제가 돌려 확인하고, 어긋나면 뜻을 싣는 낱말로 맞춘다(Task 2 Step 6).
- 테스트 자리: 게이트 쪽은 새 픽스처 파일(`fixtures/seed-reverify-lines.md` — 그 파일의 있는 꼴), 출처 판정 쪽은 인라인 입력(그 파일의 있는 꼴).
- 새 테스트의 실패 보기: 동작이 이미 있어 처음부터 통과하므로, 테스트 자신의 입력을 망가뜨린 변이 넷으로 본다(Task 1 Step 6).
- AC2 확인 절차(리뷰 미룸 2e6610eb): 공백을 접고 `**` 를 뗀 글에서 옛 문장의 없음과 새 문장의 있음을 함께 본다. 커밋하지 않는 확인이다.
- 판 올림은 구현 담당자가 아니라 리더가 PR 직전에 한다(Task 4).
