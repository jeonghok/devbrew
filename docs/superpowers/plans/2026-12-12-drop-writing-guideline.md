# 공통 글쓰기 규칙 걷기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 진입 skill 맨 앞에 실리던 「사람에게 쓰는 글」 규칙과 그것을 싣는 장치 · 가리키는 구절 · 그 글자를 확인하는 테스트를 한 PR 에서 걷어, 사전 검사 출력의 첫 줄이 감시줄이 되게 한다.

**Architecture:** 지우는 일이다 — 새 문장 · 파일 · 장치 · 확인을 더하지 않는다. 차례는 「규칙 파일을 읽던 테스트 · 도구가 그 파일 없이 돌게 한다 → 싣는 코드 · 파일 · 링크와 그것을 설명하던 문서를 지운다 → skill · reference 에서 규칙을 가리키던 구절을 뺀다 → 판을 올린다」 이고, 과제마다 닿는 테스트가 통과한 채로 끝난다. 이 계획의 편집 글자 · 확인 명령 · 변이는 계획 단계에서 기본 브랜치 `8abb07cb5` 의 사본에 모두 적용해 돌려 봤다 — 아래 기대값은 그 실측이다.

**Tech Stack:** Python(3.8 문법 바닥 — `shared/entry/entry_preflight.py`) · bash 셸 테스트(`shared/tests/assert.sh`, macOS 기본 bash 3.2 에서 돈다) · git.

**Spec:** `docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md` — 실행하는 쪽은 이 계획과 함께 읽는다. 이 계획이 「설계 §n」 이라 부르는 것은 그 문서의 절이다.

## Global Constraints

- **걷어내기만 한다.** 걷어낸 자리에 새 지침 문장 · 새 파일 · 새 장치를 넣지 않는다. 화면 글 지시 · 고정 문구 · 그 글자를 확인하는 단언을 새로 짓지 않는다(AC8). 있던 문장을 줄여 남긴 줄(설계 §3 의 「후」)과 그 글자에 맞춘 기대값(설계 §5 의 「고치는 확인」), `CLAUDE.md` 의 새 줄, 「첫 줄이 감시줄」 확인은 새로 지은 것이 아니다.
- **「후」 는 구절을 빼는 것뿐이다.** 남는 문장의 다른 낱말은 고치지 않는다. 이 계획의 「전」 글자는 그 파일에 적힌 횟수만큼만 있다 — 횟수가 다르면 고치지 않고 멈춰 보고한다.
- **그대로 두는 것.** 감시줄(`[devbrew-entry] …`)과 끄기 변수 줄(`[devbrew-switch] …`)의 글자 · 순서 · 동작, `entry_preflight.py` 의 종료 코드 0, 진입 단계의 판독 표와 「계속할까?」 질문(질문 문장 · 선택지 이름 · 「추천을 달지 않는다」).
- **건드리지 않는 파일.** 리뷰어 역할 파일(`plugins/*/agents/**` · `shared/docreview/agents/**`) — AC10. `shared/docreview/references/reviewing-document.md` 의 「줄일 때의 규칙 넷」 문단과 `plugins/spec-distill/tests/test_ask_material_wiring.sh` — 지운 규칙의 문장을 인용한 줄이 하나 남는 것이 맞다(E4 가 걷는다 · 설계 §3).
- **테스트는 설계 §5 의 표대로만 지우고 고친다.** 구현 중 표에 없는 확인을 지워야 통과한다면 지우지 않고 멈춰 물음으로 돌려보낸다(사용자가 표로 승인한다). `shared/tests/test_skill_reference_pointers.sh` 의 쓰이지 않게 되는 갈래는 지우지 않는다 — 주석만 고친다.
- **테스트 기준.** 지우거나 고치는 과제는 `docs/testing.md` 의 「지우기 · 합치기 · 줄이기의 승인과 기록」 과 「망가뜨려 보기」 를 따른다. 설계 §5 의 표는 사용자가 승인했다(2026-12-10 · 2026-12-12) — 승인을 기다리는 멈춤을 넣지 않는다.
- **변이는 커밋한 뒤에.** 변이는 커밋된 깨끗한 작업 트리에서만 넣는다. 변이마다 `git diff --quiet` 가 종료 코드 1(변이가 들어갔다)인지 보고, 되돌릴 때는 `git checkout HEAD -- <파일>` 뒤 `git diff HEAD --quiet` 가 0 인지 본다.
- **전체 스위트를 돌리지 않는다.** 과제는 고친 파일과 닿는 테스트만 돌린다. 전체 스위트는 머지 전에 지휘자가 한 번 대조한다. 그래도 돌려야 하는 일이 생기면 구현을 맡긴 글이 준 공유 잠금 줄로만 돌린다.
- **테스트를 돌리는 법.** 레포 루트에서 `bash <테스트 경로>` — 마지막 줄 `Total: <n> | Pass: <n> | Fail: 0` 이 통과다. 아래 `Total` 숫자는 `8abb07cb5` 사본의 실측이고, 판정은 `Fail: 0` 과 「단언 수 변화」(과제 6 의 표)로 한다.
- **글자로 찾는다.** 줄 번호를 적지 않는다(기본 브랜치가 움직인다). 설계 §5 의 줄 번호는 `2faad7c8e` 의 것이다.
- **판 숫자를 박지 않는다.** 판은 「기본 브랜치를 합친 뒤 그 판 위에서 마이너 하나」 다(과제 5). PR 을 열 때 지휘자가 다시 센다.
- **커밋.** Conventional Commits(`<type>(<scope>): <한국어 설명>`). 본문 끝에 `Spec: docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md` 줄과 Co-Authored-By 줄. 경로를 이름으로 대서 커밋한다(`git commit … -- <경로>`).
- **이 계획에 없는 일.** E4 계획(다른 브랜치)을 고치는 일 · 로드맵의 경로 예약을 맞추는 일은 지휘자 몫이다.

## Review Focus

설계가 암시하지만 과제의 새 테스트가 따로 재지 않는 다섯이다. 새 확인을 더하지 않는 것이 이 일의 제약(설계 「두지 않는 확인」 · AC8)이라, 줄마다 **있는 케이스나 과제의 확인 명령**을 짝으로 적는다.

1. **설치본에 `references/` 폴더가 없는 플러그인에서 진입한다** — 사전 검사는 그 폴더를 더 열지 않고 감시줄부터 낸다. 짝: `test_entry_preflight.sh` 의 설치본 꼴 케이스들이 과제 3 뒤에는 `references/` 픽스처 없이 돈다(`test_lines_by_state` 부터 끝까지).
2. **끄기 변수를 켠 채 진입한다** — 끄기 변수 줄이 감시줄 바로 뒤에 글자 그대로 온다. 짝: 남는 케이스 `test_lines_by_state` · `test_alias` · `test_skip_hooks_tokens` 와 과제 3 의 변이 A2.
3. **인자가 틀렸거나 · 작업 폴더가 지워졌거나 · 읽는 쪽 파이프가 닫혔다** — 그래도 종료 코드 0 이다. 짝: 남는 케이스 5 · 6 · 11(고치지 않는다).
4. **규칙 파일이 없는 트리에서 `token_boundary.py --base <커밋>` 을 돌린다** — 죽지 않고 skill 마다 줄을 낸다. 짝: 과제 2 Step 6 의 실행 확인(이 도구의 `main` 을 재는 테스트는 없고, 새로 두지 않는다).
5. **skill · reference 를 읽는 모델이 없어진 규칙을 가리키는 구절(「위 쉬운 말 규칙」 등)을 만난다** — 가리키는 구절이 남지 않는다. 짝: 과제 6 Step 2 의 다섯 글자 검색(AC5)과 양성 대조.

재지 못하는 것: 규칙이 빠진 뒤 모델의 글이 어떻게 달라지는지(E7) · 옛 판 설치본과 새 판이 섞인 상태(설계 Metadata 「확인하지 못한 것」).

## 파일 지도

| 파일 | 하는 일 | 과제 |
|---|---|---|
| `shared/tests/test_plain_language_block.sh` | 통째로 지운다 | 2 |
| `shared/tests/test_window_phrases.sh` | 규칙 파일 항목 넷과 양의 짝 단언 하나를 뺀다 | 2 |
| `plugins/spec-distill/tests/test_stale_terms.sh` | V15 의 이름 든 파일에서 규칙 파일을 뺀다 | 2 |
| `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` | 5,000토큰 케이스가 규칙 글 대신 감시줄 한 줄만 끼운다 | 2 |
| `tools/plain-language/token_boundary.py` · `README.md` | 규칙 파일을 읽는 두 줄을 빼고 머리 글을 사실대로 | 2 |
| `shared/tests/test_entry_preflight.sh` | 도우미를 「첫 줄이 감시줄」 로 바꾸고 지침 케이스를 지운다 | 3 |
| `shared/entry/entry_preflight.py` | 지침을 읽고 싣는 코드를 지운다 | 3 |
| `shared/style/plain-language.md` · `plugins/{spec-distill,quality-gates,project-init}/references/plain-language.md` | 지운다(파일 하나 · 링크 셋) | 3 |
| `CLAUDE.md` · `docs/plugin-authoring.md` · `shared/README.md` · `plugins/{spec-distill,quality-gates,project-init}/README.md` | 그 장치를 말하던 줄 | 3 |
| `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | `shared/README.md` 의 `style/` 행을 읽는 단언 둘을 지운다 | 3 |
| `shared/tests/test_skill_reference_pointers.sh` | 주석만 | 3 |
| `plugins/spec-distill/skills/{epic-conductor,spec-review}/SKILL.md` · `plugins/spec-distill/references/{brief-handoff,epic-handoff,conductor-dispatch}.md` · `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `plugins/quality-gates/references/e2e.md` | 규칙을 가리키는 구절을 뺀다 | 4 |
| `plugins/spec-distill/tests/test_{epic_conductor_skill,end_gates,review_handoff_order,plain_gate_templates,epic_handoff,framing_review_contract}.sh` | 설계 §5 대로 지우고 맞춘다 | 4 |
| `plugins/spec-distill/tests/test_{stage_words,roadmap_write}.sh` | 주석만 | 4 |
| `docs/removed-tests.md` | 지운 확인마다 한 줄 | 2 · 3 · 4 · 6 |
| 플러그인 셋의 `.claude-plugin/plugin.json` · `CHANGELOG.md` | 판 올림 | 5 |
| 설계문서 `## 미룸` 표 | 한 행 + 리뷰가 미룬 것 | 6 |

## AC 대조

| AC | 받는 과제 |
|---|---|
| AC1 | 과제 3(지우기) · 과제 6 Step 1(확인) |
| AC2 | 과제 3 |
| AC3 | 과제 3(남은 케이스 통과 · 변이 A) |
| AC4 | 과제 3 · 과제 4(편집) · 과제 6 Step 3(낱말 단위 대조) |
| AC5 | 과제 6 Step 2 |
| AC6 | 과제 2 · 3 · 4(지운 확인 기록) · 과제 6 Step 4(단언 수 대조) · Step 8(PR 본문 재료) |
| AC7 | 과제 2 |
| AC8 | 과제 6 Step 5 · 마지막 전체 리뷰 |
| AC9 | 과제 5 |
| AC10 | 과제 6 Step 6 |

## 설계 `### Deferred to plan` 의 참고 줄을 받는 곳

| 참고 | 받는 곳 |
|---|---|
| 확인 명령에 기준 커밋이 없다(2e6610eb#r1.1) | 과제 6 의 모든 `git diff` 가 `$BASE` 를 받는다 |
| 보안 갈래 확인 둘의 변이 · 양성 대조(2e6610eb#r1.2) | 과제 2 Step 8(변이 B) · 과제 3 Step 9(변이 A) |
| `plugins/*/agents` 는 폴더 안 파일에 맞지 않는다(2e6610eb#r2.1) | 과제 6 Step 6 — `'plugins/*/agents/*'` 꼴과 양성 대조 |
| 측정 도구는 두 줄만 뺀다(99194afd#r1.1) | 설계 §4 가 받았다 — 과제 2 Step 5 |
| `test_skill_reference_pointers.sh` 의 갈래(dbbbd1b9#r1.1) | 지우지 않는다 — 과제 3 Step 6 은 주석만 |
| AC8 과 「고치는 확인」 의 충돌(fccf272b#r1.1) | Global Constraints 첫 줄의 읽기 |
| `reviewing-document.md` 인용을 미룸 표에(9986768a#r3.1) | 과제 6 Step 7 |
| E4 계획의 자리(59f64459#r2.1 · 89c6be4b#r3.1) | 이 계획 밖 — 지휘자가 E4 계획을 고칠 때 본다 |
| 경로 예약 표 · 가리킴 오류 · 질문 도구 관찰의 범위(1cdda836#r2.1 · e1b5b3be#r2.1 · 12dbc76e#r3.1) | 이 계획 밖 — 승인된 설계문서의 글이고 구현을 바꾸지 않는다. 계획 결과 보고에 적어 지휘자에게 넘긴다 |

---

### Task 1: 다시 확인 — 기본 브랜치를 합치고 계획의 기준과 맞춰 본다

**Files:** 고치는 파일 없음(기본 브랜치를 합치는 커밋 하나).

**Interfaces:**
- Consumes: 없음.
- Produces: `BASE` — 이 브랜치와 기본 브랜치의 갈림 커밋(`git merge-base HEAD origin/<기본 브랜치>`). 과제 6 의 확인 명령이 쓴다.

- [ ] **Step 1: 기본 브랜치를 합친다**

```bash
git fetch origin
DEF="$(git symbolic-ref --short refs/remotes/origin/HEAD)"   # origin/main
git merge-base --is-ancestor "$DEF" HEAD || git merge --no-edit "$DEF"
```

Expected: 이 브랜치는 설계문서만 더했으므로 충돌 없이 합쳐진다. 충돌이 나면 풀지 않고 멈춰 보고한다.

- [ ] **Step 2: 계획의 기준과 지금 사이에 이 계획이 고치는 파일이 달라졌는지 본다**

```bash
git diff --stat 8abb07cb575b21a4b2ab39a7da199dc423e2a384 HEAD -- \
  shared/entry shared/style shared/tests shared/README.md CLAUDE.md docs/plugin-authoring.md docs/testing.md \
  tools/plain-language 'plugins/*/README.md' 'plugins/*/references/plain-language.md' \
  plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md \
  plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/epic-handoff.md \
  plugins/spec-distill/references/conductor-dispatch.md \
  plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/references/e2e.md \
  plugins/spec-distill/tests plugins/quality-gates/tests
```

Expected: 빈 출력 — 이 계획의 글자가 그대로 맞다. 비어 있지 않으면 달라진 파일마다 그 파일을 고치는 과제의 「전」 글자를 `grep -cF -- '<글자>' <파일>` 로 세어 과제에 적힌 횟수와 견준다. 횟수가 다르거나 지울 케이스가 달라졌으면 고치지 않고 멈춰 보고한다.

- [ ] **Step 3: 설계 Metadata 의 「담당자 보고로만 아는 것」 여섯을 맞춰 본다**

계획 담당자가 2026-12-12 에 `8abb07cb5` 에서 읽은 값이다. Step 2 가 비어 있으면 아래 명령 넷만 돌려 값이 같은지 본다.

| 항목 | 확인한 값 |
|---|---|
| `test_entry_preflight.sh` 에서 지울 케이스와 도우미를 부르는 자리 수 | 도우미 `cut_guide` 를 부르는 줄 27(그 가운데 지우는 케이스 안 2 · 남는 25). 지울 케이스는 설계 §5 그대로 |
| `test_window_phrases.sh` 의 목록 도출 두 갈래 | `RULE` 을 쓰는 줄 셋(값 줄 · `derive_git` 의 한 줄 · `FIND_N` 줄) + 양의 짝 `has shared/style/plain-language.md …` 한 줄 |
| `test_stale_terms.sh` 의 목록 항목 | `for v15_named in …` 한 줄의 가운데 항목 |
| 문구 확인 다섯의 자리 | 과제 4 의 파일별 걸음에 글자로 적었다 |
| `test_review_handoff_order.sh` 의 개수 단언 | `assert_eq "$k" "4"` 한 줄과 라벨 「네 문장」 한 줄. 문장 수 열아홉(`"19"`)은 그대로다 |
| `test_stage_words.sh` 의 검사 목록에 규칙 파일이 드는지 | 든다 — 목록을 `git ls-files` 로 도출해 링크가 저절로 든다. 이름을 박은 줄이 없어 링크를 지워도 고칠 것이 없다(사본 실측: 단언 22 → 22) |

```bash
grep -c '^[[:space:]]*cut_guide$' shared/tests/test_entry_preflight.sh        # 27
grep -c 'RULE' shared/tests/test_window_phrases.sh                           # 3
grep -c 'shared/style/plain-language.md' plugins/spec-distill/tests/test_stale_terms.sh   # 1
grep -c 'assert_eq "$k" "4"' plugins/spec-distill/tests/test_review_handoff_order.sh      # 1
```

값이 다르면 멈춰 보고한다.

- [ ] **Step 4: `BASE` 를 적어 둔다**

```bash
git merge-base HEAD "$DEF"
```

이 값을 구현 보고에 적는다(과제 6 이 쓴다).

---

### Task 2: 규칙 파일을 읽던 테스트와 도구가 그 파일 없이 돌게 한다

규칙 파일과 링크는 아직 지우지 않는다(과제 3). 이 과제가 끝나면 그 파일을 읽는 테스트 · 도구는 사전 검사 스크립트와 그 테스트뿐이다.

**Files:**
- Delete: `shared/tests/test_plain_language_block.sh`
- Modify: `shared/tests/test_window_phrases.sh` · `plugins/spec-distill/tests/test_stale_terms.sh` · `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `tools/plain-language/token_boundary.py` · `tools/plain-language/README.md` · `docs/removed-tests.md`

**Interfaces:**
- Consumes: 없음.
- Produces: `tools/plain-language/token_boundary.py` 의 `toks(s, prof)` · `boundary(lines, prof, body)` 는 이름 · 인자 · 반환이 그대로다(AC7). `main` 의 `--base` · `--body` 도 그대로다.

- [ ] **Step 1: `shared/tests/test_plain_language_block.sh` 를 지운다**

```bash
git rm shared/tests/test_plain_language_block.sh
```

- [ ] **Step 2: `shared/tests/test_window_phrases.sh` 에서 규칙 파일을 뺀다**

1. `# guards:` 줄에서 ` shared/style/plain-language.md` 를 뺀다(앞뒤 항목은 그대로).
2. `RULE="shared/style/plain-language.md"` 줄을 지운다.
3. `derive_git` 의 마지막 줄 `  [ -L "$ROOT/$RULE" ] || printf '%s\n' "$RULE"` 를 지운다.
4. `FIND_N=` 줄에서 묶음 괄호와 규칙 파일 갈래를 뺀다 — `&& { find plugins shared` → `&& find plugins shared`, `! -path '*/tests/*'; [ -f "$RULE" ] && [ ! -L "$RULE" ] && echo "$RULE"; } | sort -u` → `! -path '*/tests/*' | sort -u`.
5. `has shared/style/plain-language.md '추천이 있는 질문은 …'` 로 시작하는 줄(뒤의 `# Ruling:` 주석까지 한 줄)을 지운다.

- [ ] **Step 3: `plugins/spec-distill/tests/test_stale_terms.sh` 의 V15 에서 규칙 파일을 뺀다**

1. `for v15_named in "$SHARED_RD" "$REPO_ROOT/shared/style/plain-language.md" "$REPO_ROOT/shared/docreview/scripts/docreview_ask.py"; do` 에서 가운데 항목을 뺀다.
2. 주석 둘: `# 사람에게 보이는 글 규칙(plain-language.md) · 질문 글을 만드는 docreview_ask.py 도 링크로 실린다.` → `# 질문 글을 만드는 docreview_ask.py 도 링크로 실린다.` · `# 이름을 든 공용 파일 — 사람에게 보이는 글 규칙 · 질문 글 · 리뷰 절차가 코퍼스에 실제로 들었는지 본다.` → `# 이름을 든 공용 파일 — 질문 글 · 리뷰 절차가 코퍼스에 실제로 들었는지 본다.`

- [ ] **Step 4: `test_critiquing_artifacts_skill.sh` 의 5,000토큰 케이스가 감시줄 한 줄만 끼우게 한다**

`python3 -c '…'` 블록에서:

1. 규칙 글을 읽는 두 줄을 지운다 — `G = io.open(sys.argv[2], encoding="utf-8").read()` 와 `G = G if G.endswith("\n") else G + "\n"`.
2. `M = L[:pre[0]] + G[:-1].split("\n") + ["[devbrew-entry] ok plugin=quality-gates skill=artifact-critique root=/r"] + L[pre[0] + 1:]` → `M = L[:pre[0]] + ["[devbrew-entry] ok plugin=quality-gates skill=artifact-critique root=/r"] + L[pre[0] + 1:]`
3. 블록 끝의 `' "$S" shared/style/plain-language.md)"` → `' "$S")"`

블록 밖:

4. 주석 `# 사전 검사 줄이 지침을 실은 뒤에도 kill switch 목록 절이 …` 의 앞머리를 `# 사전 검사 줄 자리에 감시줄을 끼운 글에서 kill switch 목록 절이 …` 로(뒤는 그대로).
5. 통과 라벨의 `(지침이 실린 글 L${ks_loaded}` → `(감시줄을 끼운 글 L${ks_loaded}`.

비교하는 조건(`-lt` · 경계 계산)은 건드리지 않는다.

- [ ] **Step 5: `tools/plain-language/token_boundary.py` 와 `README.md`**

1. `main` 에서 두 줄을 지운다 — `canon = io.open("shared/style/plain-language.md", encoding="utf-8").read()` 와 바로 다음 `print("블록 근사 토큰: …` 줄. `import io` 는 아래 줄이 계속 쓴다.
2. 머리 주석 첫 줄의 `경계가 규칙 블록 때문에 어디로 옮겼는지` → `경계가 기준 커밋과 지금 사이에 어디로 옮겼는지`. 머리 주석의 다른 줄과 `--base` 도움말은 그대로 둔다.
3. `README.md` 의 `token_boundary.py` 항목: `— 규칙 블록 때문에 skill 앞` → `— 기준 커밋과 지금 사이에 skill 앞`.

- [ ] **Step 6: 닿는 테스트와 도구를 돌린다**

```bash
bash shared/tests/test_window_phrases.sh | tail -n 1                                  # Total: 19 … Fail: 0  (전 20)
bash plugins/spec-distill/tests/test_stale_terms.sh | tail -n 1                       # Total: 106 … Fail: 0 (전 107)
bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh | tail -n 1       # Total: 98 … Fail: 0  (전 98)
bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh | grep -F '앞 5,000토큰'   # ✓ … (감시줄을 끼운 글 L51 · 경계 L192)
bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh | tail -n 1    # Fail: 0
bash shared/tests/test_entry_preflight.sh | tail -n 1                                 # Fail: 0 (아직 고치지 않았다)
python3 tools/plain-language/token_boundary.py --base HEAD --body | head -n 2; echo "rc=$?"   # skill 마다 「… 경계 L… → L… · 새로 밀린 절: …」 줄
python3 -c 'import sys; sys.path.insert(0, "tools/plain-language"); import token_boundary as tb; print(callable(tb.toks), callable(tb.boundary))'   # True True
```

- [ ] **Step 7: 지운 확인을 `docs/removed-tests.md` `## 항목` 끝에 적고 커밋한다**

`<지운 날>` 은 커밋하는 날(YYYY-MM-DD)로 바꾸고, `PR #<번호>` 는 자리표시 그대로 둔다(과제 6 Step 9 가 채운다).

```
- <지운 날> · shared/tests/test_plain_language_block.sh(파일 전체 — 단언 열) · 지키던 것: 규칙 파일의 문장 다섯(예외 문장 · 순서 줄 · 「이상 없음」 줄 · 옛 꼬리 둘의 부재)과, skill 본문에 옛 꼬리 「끝에 할 일 하나)」 가 없는 것 · spec-review 와 redecompose.md 의 새 꼬리 · 판정: 첫째 줄(지키던 규칙 파일이 이 PR 로 없어진다 — 규칙 파일 밖 다섯은 사용자 2026-12-10 「함께 지운다」) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · shared/tests/test_window_phrases.sh 양의 짝 「shared/style/plain-language.md 에 「추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다.」」 와 목록의 규칙 파일 항목 · 지키던 것: 규칙 파일에 그 문장이 있고 규칙 파일이 문구 부재 검사의 대상에 든다 · 판정: 첫째 줄(지키던 규칙 파일이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_stale_terms.sh V15 「공용 'shared/style/plain-language.md' 가 링크 코퍼스에 들었다」 · 지키던 것: `/compact` 권유가 없는지 보는 검사의 대상에 규칙 파일이 든다 · 판정: 첫째 줄(지키던 규칙 파일이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임(남은 이름 든 파일 둘은 같은 자리의 단언이 문다) · PR #<번호>
```

```bash
git add shared/tests/test_window_phrases.sh plugins/spec-distill/tests/test_stale_terms.sh \
  plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh tools/plain-language/token_boundary.py \
  tools/plain-language/README.md docs/removed-tests.md
git commit -m "test(shared): 글쓰기 규칙 파일을 읽던 확인과 도구를 걷는다" -m "<본문 — 무엇을 왜 · Spec 줄 · Co-Authored-By 줄>" -- \
  shared/tests/test_plain_language_block.sh shared/tests/test_window_phrases.sh plugins/spec-distill/tests/test_stale_terms.sh \
  plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh tools/plain-language/token_boundary.py \
  tools/plain-language/README.md docs/removed-tests.md
```

- [ ] **Step 8: 변이 B — 5,000토큰 확인을 망가뜨려 본다(보안 갈래 · AC7)**

대상은 `plugins/quality-gates/skills/artifact-critique/SKILL.md`(아래 `S`), 돌리는 것은 `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`. 변이마다 넣고 → `git diff --quiet`(1 이어야) → 테스트 → `git checkout HEAD -- "$S"` → `git diff HEAD --quiet`(0 이어야).

| 변이 | 넣는 법 | 기대(사본 실측) |
|---|---|---|
| 양성 대조(변이 전) | 그대로 | `Fail: 0` · `✓ kill switch 목록 절이 앞 5,000토큰 안에서 시작한다(…)` 한 줄 |
| B1 삭제 | `## kill switch` 제목 줄을 지운다 | ✗ 4 — 「kill switch 목록 절은 하나다」 · 「…(L0)이 앞 5,000토큰 경계(L…) 밖이다」 포함 |
| B2 추가 | 사전 검사 줄(`!` 로 시작하고 `entry_preflight.py` 가 든 줄) 바로 뒤에 「가」 6,000자 한 줄을 끼운다 | ✗ 1 — 「kill switch 목록 절(L52)이 앞 5,000토큰 경계(L19) 밖이다」 만 |
| B3 반전 | `## kill switch` 절(다음 `## ` 앞까지)을 파일 끝으로 옮긴다 | ✗ 2 — 「…앞 5,000토큰 경계(L…) 밖이다」 · 「…진입 게이트(L…)보다 앞이 아니다」 |
| B4 형태 | `## kill switch` → `### kill switch` | ✗ 4 — B1 과 같은 라벨 |
| 되돌린 뒤 | — | `Fail: 0` · `git status --porcelain` 빈 출력 |

B2 · B3 은 손으로 옮기지 않고 이것으로 넣는다(`<변이 줄>` 자리에 아래 한 줄):

```bash
S=plugins/quality-gates/skills/artifact-critique/SKILL.md
F="$S" python3 -c "
import io, os
p = os.environ['F']
L = io.open(p, encoding='utf-8').read().split('\n')
<변이 줄>
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))"
```

- B2: `i = [k for k, l in enumerate(L) if l.startswith('!') and 'entry_preflight.py' in l][0]; L.insert(i + 1, '가' * 6000)`
- B3: `i = L.index('## kill switch'); j = next(k for k in range(i + 1, len(L)) if L[k].startswith('## ')); L[:] = L[:i] + L[j:] + L[i:j]`

변이마다 종료 코드 · ✗ 수 · 실패 라벨을 구현 보고에 적는다. 기대와 다르면(변이를 넣었는데 통과한다 · 5,000토큰 라벨이 붉어지지 않는다) 멈춰 보고한다.

---

### Task 3: 싣는 장치를 걷는다 — 사전 검사 스크립트 · 규칙 파일 · 링크 · 그것을 말하던 문서

**Files:**
- Modify: `shared/tests/test_entry_preflight.sh` · `shared/entry/entry_preflight.py`(플러그인 셋의 `scripts/entry_preflight.py` 는 이 파일의 링크다)
- Delete: `shared/style/plain-language.md` · `plugins/spec-distill/references/plain-language.md` · `plugins/quality-gates/references/plain-language.md` · `plugins/project-init/references/plain-language.md`
- Modify: `CLAUDE.md` · `docs/plugin-authoring.md` · `shared/README.md` · `plugins/spec-distill/README.md` · `plugins/quality-gates/README.md` · `plugins/project-init/README.md` · `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `shared/tests/test_skill_reference_pointers.sh`(주석) · `docs/removed-tests.md`

**Interfaces:**
- Consumes: 과제 2 — 규칙 파일을 읽는 테스트 · 도구가 더 없다.
- Produces: `entry_preflight.py <plugin> <skill>` 의 표준 출력 — 첫 줄이 감시줄(`[devbrew-entry] ok|error …`), 그 뒤에 켜진 끄기 변수 줄(`[devbrew-switch] …`)들. 종료 코드는 늘 0. 테스트 도우미 `sentinel_first`(인자 없음 · 전역 `out` 을 읽는다 · `out` 을 바꾸지 않는다).

- [ ] **Step 1: `shared/tests/test_entry_preflight.sh` 를 먼저 고친다**

1. `# guards:` 줄 끝의 ` shared/style/plain-language.md plugins/*/references/plain-language.md` 를 뺀다.
2. `--emit-scanned` 갈래의 두 `printf` 에서 `shared/style/plain-language.md` 와 `"plugins/$p/references/plain-language.md"` 인자를 뺀다.
3. 도우미 `cut_guide`(위의 주석 넉 줄과 함수 전체)를 아래로 바꾼다.

```bash
# sentinel_first — 전역 out 의 첫 줄이 감시줄([devbrew-entry] )인지 본다. 아니면 실패를 하나 센다 —
# 감시줄이 없거나, 감시줄 앞에 다른 글이나 끄기 변수 줄이 새면 여기서 걸린다. out 은 바꾸지 않는다.
# $( ) 안에서 부르지 않는다 — 셈이 서브셸에서 사라진다.
sentinel_first() {
  case "$out" in
    "[devbrew-entry] "*) ;;
    *) no "첫 줄이 감시줄이 아니다"; printf '      첫 줄: %s\n' "$(printf '%s\n' "$out" | sed -n 1p)" ;;
  esac
}
```

4. 케이스를 지운다(설계 §5):
   - `# test_repo_guide_matches_canonical` 주석부터 그 `for … done` 끝까지(`# 3. .git 안` 앞).
   - 지침 픽스처 — `# 지침 픽스처 — …` 주석 · `printf '%s\n' '## 픽스처 지침' '첫 규칙 줄' > "$TMP/fix/guide.md"` · `reset_guide() { … }` 세 줄과, 그 아래 `reset_table` 다음 줄의 `reset_guide` 한 줄.
   - `# test_guide_first` 주석부터 `# test_alias` 앞까지 — `test_guide_first` · `test_guide_no_trailing_newline` · `test_guide_unreadable`(읽지 못하는 여섯 경우와 16 KiB 경계) · 끝의 `reset_guide`.
5. 남은 `cut_guide` 를 부르는 줄을 모두 `sentinel_first` 로 바꾼다(들여쓰기 그대로).

다 고친 뒤:

```bash
grep -c '^[[:space:]]*sentinel_first$' shared/tests/test_entry_preflight.sh   # 25
grep -n -i -e guide -e '지침' shared/tests/test_entry_preflight.sh             # 빈 출력
```

끄기 변수 확인(깨끗한 환경 · `test_lines_by_state` · `test_alias` 부터 끝)의 단언은 한 글자도 바꾸지 않는다 — 바뀌는 것은 그 앞의 도우미 이름뿐이다.

- [ ] **Step 2: 실패를 본다**

Run: `bash shared/tests/test_entry_preflight.sh | tail -n 1`
Expected: FAIL — 스크립트가 아직 규칙 글을 감시줄 앞에 싣는다. `✗ 첫 줄이 감시줄이 아니다` 가 여러 줄 나온다(사본 실측: `Fail: 154`). 이것이 「규칙이 다시 실리면 잡는다」 의 증거다.

- [ ] **Step 3: `shared/entry/entry_preflight.py` 에서 지침을 읽고 싣는 코드를 지운다**

1. 지운다: 상수 `GUIDE_PREFIX` · `MAX_GUIDE_BYTES`, 그리고 `class GuideError` 부터 `_guide_text` 끝까지(`guide_path` · `read_guide` · `guide_unreadable_line` 포함 — `def main():` 앞까지).
2. `main`: `    guide = _guide_text(argv)` 줄을 지우고, `sys.stdout.write(guide + "".join(ln + "\n" for ln in [line] + extras))` → `sys.stdout.write("".join(ln + "\n" for ln in [line] + extras))`.
3. 머리 주석:
   - 첫 줄 `devbrew 진입 skill 사전 검사 — 공통 지침 글 전체 다음에 감시줄 한 줄과 켜진 끄기 변수 줄을 낸다.` → `devbrew 진입 skill 사전 검사 — 감시줄 한 줄과 켜진 끄기 변수 줄을 낸다.`
   - 끝 문단 두 줄(`끄기 변수 표(…)와 공통 지침(…)은 부른 경로의 플러그인 폴더` · `(스크립트 두 단계 위)에서 읽는다 — 링크를 풀지 않는다. 지침을 읽지 못하면 그 자리에 알림 한 줄을 낸다.`) → 한 줄 ``끄기 변수 표(`switches.md`)는 부른 경로의 플러그인 폴더(스크립트 두 단계 위)에서 읽는다 — 링크를 풀지 않는다.``
4. 그대로 둔다: `sentinel` · `read_table` · `switch_lines` · `TableError` · `table_path` · `_extra_lines` · `main` 의 종료 코드 0 보장과 stdout 을 devnull 로 돌리는 안전망.

```bash
grep -c -e GUIDE_PREFIX -e MAX_GUIDE_BYTES -e GuideError -e guide_path -e read_guide -e guide_unreadable_line -e _guide_text shared/entry/entry_preflight.py   # 0
```

- [ ] **Step 4: 규칙 파일과 링크를 지운다**

```bash
git rm shared/style/plain-language.md plugins/spec-distill/references/plain-language.md \
  plugins/quality-gates/references/plain-language.md plugins/project-init/references/plain-language.md
ls -d shared/style plugins/project-init/references   # 둘 다 「No such file or directory」
```

- [ ] **Step 5: 그 장치를 말하던 문서 줄을 고친다(설계 §3)**

| 파일 | 전(그 파일에 한 번) | 후 |
|---|---|---|
| `CLAUDE.md` `## 글` | ``- 플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다.`` | `- 모델이 사용자에게 말하는 방식(글의 모양 · 순서 · 낱말 · 길이)은 플러그인이 정하지 않고 Claude Code 기본 지침에 맡긴다. skill · 스크립트에 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 보안 · 동의를 묻는 질문과 스크립트가 글자로 읽는 이름 · 줄은 여기에 들지 않는다.` (사용자가 승인한 글자 — 그대로 넣는다) |
| `docs/plugin-authoring.md` 트리 | `│   └── plain-language.md     # 진입 skill 이 있으면 둔다 — …` 줄 | 줄을 지운다 |
| `shared/README.md` 표 | ``| `style/` | 「사람에게 쓰는 글」 지침의 원본(…`` 행 | 행을 지운다 |
| `plugins/{spec-distill,quality-gates,project-init}/README.md`(셋 다 같은 글) | ``- **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다. skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 지침이 실리지 않고, 진입 skill 은 사전 검사를 하지 못해 멈춘다.`` | ``- **skill 의 셸 실행** — skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 진입 skill 이 사전 검사를 하지 못해 멈춘다.`` |

- [ ] **Step 6: 두 테스트 파일을 맞춘다**

1. `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` — `shared/README.md` 의 `style/` 행을 읽는 세 줄을 지운다: ``STYLE="$(grep -F '`style/`' shared/README.md)"`` 와 그 아래 단언 둘(라벨 「shared/README 에 사본 수 숫자가 없다」 · 「shared/README 가 플러그인이 링크로 싣는다고 말한다(양)」). 같은 파일의 `entry/` · `python/` 행 단언은 그대로다.
2. `shared/tests/test_skill_reference_pointers.sh` — 주석만 고친다(단언과 갈래는 그대로). 역방향 검사 머리 주석의 넉 줄을:

```
#    `scripts/entry_preflight.py` 의 글에 이어 쓴 리터럴 `"references", "<f>"`(guide_path 의
#    꼴)가 있으면 그 스크립트가 읽는 파일이다 — 두 리터럴을 따로 찾으면 다른 자리의
#    `"switches.md"` 같은 이름이 증거로 새므로 이어 쓴 꼴만 본다(사전 검사가 `references/plain-language.md` 를
#    읽어 진입 skill 출력에 싣는다). 파일마다 이름을 박지 않고 파일 이름에서 도출한다.
```

이렇게:

```
#    `scripts/entry_preflight.py` 의 글에 이어 쓴 리터럴 `"references", "<f>"`(`os.path.join` 에
#    넘기는 꼴)가 있으면 그 스크립트가 읽는 파일이다 — 두 리터럴을 따로 찾으면 다른 자리의
#    `"switches.md"` 같은 이름이 증거로 새므로 이어 쓴 꼴만 본다(지금은 이 갈래를 지나는 파일이
#    없다 — 사전 검사는 `references/` 의 파일을 읽지 않는다). 파일마다 이름을 박지 않고 파일 이름에서 도출한다.
```

- [ ] **Step 7: 닿는 테스트를 돌린다**

```bash
bash shared/tests/test_entry_preflight.sh | tail -n 1                                  # Total: 156 … Fail: 0 (전 197)
bash shared/tests/test_skill_reference_pointers.sh | tail -n 1                         # Total: 176 … Fail: 0 (전 179 — 링크 셋이 목록에서 빠진다)
bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh | tail -n 1     # Total: 68 … Fail: 0 (전 70)
bash shared/tests/test_charter_citations.sh | tail -n 1                                # Fail: 0
bash plugins/spec-distill/tests/test_stale_terms.sh | tail -n 1                        # Fail: 0
bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh | tail -n 1     # Fail: 0
bash shared/tests/test_window_phrases.sh | tail -n 1                                   # Fail: 0
bash plugins/spec-distill/tests/test_stage_words.sh | tail -n 1                        # Total: 22 … Fail: 0
bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh | tail -n 1        # Fail: 0
bash shared/tests/test_switch_tables.sh | tail -n 1                                    # Fail: 0
bash shared/tests/test_invocation_surface.sh | tail -n 1                               # Fail: 0
bash shared/tests/test_copy_of_contract.sh | tail -n 1                                 # Fail: 0
DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 python3 plugins/spec-distill/scripts/entry_preflight.py spec-distill spec-review; echo "rc=$?"
```

마지막 명령의 Expected: 두 줄과 `rc=0` — 첫 줄 `[devbrew-entry] ok plugin=spec-distill skill=spec-review root=<레포 루트>`, 둘째 줄 `[devbrew-switch] 꺼져 있다 — codex 리뷰(DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1)`. `[devbrew-guideline]` 은 없다(AC2).

`test_stale_terms.sh` 는 링크 수를 git 의 색인과 견준다 — `git rm` 으로 지웠으면 맞는다(`rm` 만 했으면 붉어진다).

- [ ] **Step 8: 지운 확인을 `docs/removed-tests.md` 에 적고 커밋한다**

```
- <지운 날> · shared/tests/test_entry_preflight.sh `test_repo_guide_matches_canonical` · `test_guide_first` · `test_guide_no_trailing_newline` · `test_guide_unreadable`(읽지 못하는 여섯 경우와 16 KiB 경계) · 지침 픽스처 · `# guards:` 와 `--emit-scanned` 의 규칙 파일 항목 · 지키던 것: 사전 검사가 공통 지침을 원본과 같게, 지침 → 감시줄 → 끄기 변수 줄 순서로 싣고, 못 읽으면 `[devbrew-guideline]` 알림 한 줄을 내고 종료 코드 0 이다 · 판정: 첫째 줄(싣는 코드가 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임(첫 줄이 감시줄인 것과 끄기 변수 줄은 같은 파일의 `sentinel_first` 와 남은 케이스가 문다) · PR #<번호>
- <지운 날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「shared/README 에 사본 수 숫자가 없다」 · 「shared/README 가 플러그인이 링크로 싣는다고 말한다(양)」 · 지키던 것: `shared/README.md` 의 `style/` 행이 사본 수를 적지 않고 링크로 싣는다고 말한다 · 판정: 첫째 줄(그 행이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
```

```bash
git add shared/tests/test_entry_preflight.sh shared/entry/entry_preflight.py CLAUDE.md docs/plugin-authoring.md shared/README.md \
  plugins/spec-distill/README.md plugins/quality-gates/README.md plugins/project-init/README.md \
  plugins/quality-gates/tests/test_governance_no_capability_caps.sh shared/tests/test_skill_reference_pointers.sh docs/removed-tests.md
git commit -m "feat(entry): 진입 사전 검사에서 글쓰기 규칙 싣기를 걷는다" -m "<본문 — 무엇을 왜 · Spec 줄 · Co-Authored-By 줄>" -- \
  shared/tests/test_entry_preflight.sh shared/entry/entry_preflight.py shared/style \
  plugins/spec-distill/references/plain-language.md plugins/quality-gates/references/plain-language.md plugins/project-init/references/plain-language.md \
  CLAUDE.md docs/plugin-authoring.md shared/README.md plugins/spec-distill/README.md plugins/quality-gates/README.md plugins/project-init/README.md \
  plugins/quality-gates/tests/test_governance_no_capability_caps.sh shared/tests/test_skill_reference_pointers.sh docs/removed-tests.md
git status --porcelain   # 빈 출력
```

- [ ] **Step 9: 변이 A — 「첫 줄이 감시줄」 확인을 망가뜨려 본다(보안 갈래 · AC3)**

대상은 `shared/entry/entry_preflight.py`(아래 `P`), 돌리는 것은 `bash shared/tests/test_entry_preflight.sh`. 변이마다 넣고 → `git diff --quiet`(1 이어야) → 테스트 → `git checkout HEAD -- "$P"` → `git diff HEAD --quiet`(0 이어야). 테스트가 `PYTHONDONTWRITEBYTECODE=1` 을 스스로 건다.

| 변이 | 전 → 후(그 파일에 한 번) | 기대(사본 실측) |
|---|---|---|
| 양성 대조(변이 전) | 그대로 | `Total: 156 … Fail: 0` · `✗ 첫 줄이 감시줄이 아니다` 0줄 |
| A1 추가 — 감시줄 앞에 한 줄 | `sys.stdout.write("".join(` → `sys.stdout.write("x\n" + "".join(` | 실패 · `✗ 첫 줄이 감시줄이 아니다` 59줄 |
| A2 반전 — 끄기 변수 줄이 감시줄 앞으로 | `for ln in [line] + extras))` → `for ln in extras + [line]))` | 실패 · 그 라벨 29줄(끄기 변수를 켠 호출에서만 난다) |
| A3 삭제 — 감시줄을 내지 않는다 | `for ln in [line] + extras))` → `for ln in extras))` | 실패 · 그 라벨 59줄 |
| A4 형태 — 감시줄 머리 글자 | `PREFIX = "[devbrew-entry]"` → `PREFIX = "[devbrew-Entry]"` | 실패 · 그 라벨 59줄 |
| 되돌린 뒤 | — | `Fail: 0` · `git status --porcelain` 빈 출력 |

라벨 수는 `bash shared/tests/test_entry_preflight.sh | grep -cF '✗ 첫 줄이 감시줄이 아니다'` 로 센다. 판정은 「변이마다 그 라벨이 한 줄 이상」 이다 — 수가 실측과 조금 달라도 0 이 아니면 통과다. 변이를 넣었는데 그 라벨이 0 이면 멈춰 보고한다. 결과를 구현 보고에 적는다.

---

### Task 4: skill · reference 에서 규칙을 가리키던 구절을 걷는다

**Files:**
- Modify(글): `plugins/spec-distill/skills/epic-conductor/SKILL.md` · `plugins/spec-distill/skills/spec-review/SKILL.md` · `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `plugins/quality-gates/references/e2e.md` · `plugins/spec-distill/references/brief-handoff.md` · `plugins/spec-distill/references/epic-handoff.md` · `plugins/spec-distill/references/conductor-dispatch.md`
- Modify(테스트): `plugins/spec-distill/tests/` 의 `test_epic_conductor_skill.sh` · `test_end_gates.sh` · `test_review_handoff_order.sh` · `test_plain_gate_templates.sh` · `test_epic_handoff.sh` · `test_framing_review_contract.sh` · `test_stage_words.sh`(주석) · `test_roadmap_write.sh`(주석)
- Modify: `docs/removed-tests.md`

**Interfaces:**
- Consumes: 없음(과제 2 · 3 과 파일이 겹치지 않는다. `docs/removed-tests.md` 만 끝에 줄을 더한다).
- Produces: 없음.

아래에서 `〈낱말 규칙〉` 은 이 글자다: `사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)`. `〈메시지 모양〉` 은 이 글자다: `메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.`

- [ ] **Step 1: 테스트를 먼저 고친다(설계 §5)**

`test_epic_conductor_skill.sh`
1. 「보이기」 필수 구절 목록에서 `'위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며'` 항목을 뺀다(남는 넷은 그대로).
2. 바로 위 `# Ruling:` 주석에서 ` · 「첫 줄 상태」` 를 뺀다.

`test_end_gates.sh`
1. 「다른 다음 단계의 줄」 문단의 부재 목록에서 넷째 항목 `'〈낱말 규칙〉을 지킨다.'` 를 빼고, 셋째 항목 줄을 `…되비춤으로 확인한다.'; do` 로 닫는다.
2. 그 위 주석 `# F4 AC3 — 공통 지시 네 문장은 … 그 절이 네 문장을 싣는지는` 의 「네 문장」 둘을 「세 문장」 으로.

`test_review_handoff_order.sh`
1. `want_bs.txt` 의 열아홉째 줄 `〈낱말 규칙〉을 지키고, 〈메시지 모양〉` → `〈메시지 모양〉`. 문장 수 `"19"` 와 낱말 목록(`want_bs_words.txt` 의 「메시지 모양」)은 그대로다.
2. `want_cm.txt` 의 넷째 줄 `〈낱말 규칙〉을 지킨다.` 를 지운다. 그 위 주석 `# 「다른 다음 단계의 줄」 이 글자로 싣던 네 문장.` → `# 「다른 다음 단계의 줄」 이 글자로 싣던 문장 가운데 남은 세 문장.`
3. 라벨 `"F4 AC3: 공통 지시 절이 네 문장을 싣는다"` → `"…세 문장을 싣는다"`.
4. `assert_eq "$k" "4" "F4 AC3(양성 대조): 공통 지시 문장 넷을 문단과 대조했다"` → `assert_eq "$k" "3" "F4 AC3(양성 대조): 공통 지시 문장 셋을 문단과 대조했다"`.

`test_plain_gate_templates.sh`
1. 「낱말 규칙」 단언 넷을 지운다 — `phrase` 를 쓰는 `assert_eq … "$FIN" … "0"` 한 줄 · `assert_eq … "$BHF" … "2"` 한 줄 · `for sec in 'brainstorming 지시' '공통 지시'; do … done` 넉 줄. 쓰이지 않게 되는 `BHF=…` 와 `phrase='사람에게 쓰는 글의 낱말 규칙'` 두 줄도 지운다. 그 사이의 `l="$(nsl "$FIN")"` · 양성 확인 · 「지시 파일의 절을 가리킨다」 단언은 남긴다.
2. 「사람에게 쓰는 글 규칙」 단언 셋을 지운다 — `rphrase` 를 쓰는 `assert_eq` 세 줄. `f="$RS"; rphrase='사람에게 쓰는 글 규칙'` → `f="$RS"`. 그 아래 `l="$(nsl "$f")"; who=…` 와 양성 확인 줄은 남긴다(아래 꺾쇠 자리표 확인의 짝이다).
3. `assert_not_contains "$(nsl "$FIN")" '첫 줄에 상태, 끝에 할 일 하나' …` 한 줄을 지운다.
4. `assert_file_absent "$FR" '규칙 블록의 「따로 정한 자리」' …` 한 줄을 지운다(바로 아래 양의 짝 `assert_file_grep "$FR" '공시 펜스가 낸 화면 글은 …'` 은 남긴다).
5. 주석 둘: `# ⑥ 다음 세션 줄이 규칙 유지 문장을 싣는다 — 표지 블록의 한 줄에서 재고, 그 구절은 파일에 한 곳뿐이다.` → `# ⑥ 다음 세션 줄 — 표지 블록의 한 줄에서 잰다.` · `# brainstorming 으로 넘기는 줄(finishing.md)은 지시 파일을 가리키고, 낱말 규칙 문장은 그 파일의 두 절에 한 줄씩 산다(F4 AC1 · AC2).` → `# brainstorming 으로 넘기는 줄(finishing.md)은 지시 파일을 가리킨다(F4 AC1).`

`test_epic_handoff.sh`
1. 「지휘자 수리 2」 목록의 넷째 항목 `'〈낱말 규칙〉을 지키고, 〈메시지 모양〉'` → `'〈메시지 모양〉'`.
2. `for old in '사용자 리뷰 게이트' '첫 줄에 상태, 끝에 할 일 하나' '우선한다'; do` 에서 가운데 항목을 뺀다.

`test_framing_review_contract.sh`
1. `assert_not_contains "$DISC" "따로 정한 자리" "AC9: 옛 규칙 문장이 없다 — 따로 정한 자리"` 한 줄을 지운다.

주석만: `test_stage_words.sh` 의 `— py 의 이름(import · 호출)과 쉬운 말 규칙 블록도 건너뛰지 않는다` → `— py 의 이름(import · 호출)도 건너뛰지 않는다` · `test_roadmap_write.sh` 의 `# 알림은 한 줄 · 내용 먼저, 식별자는 괄호 안(shared/style/plain-language.md)` → `# 알림은 한 줄 · 내용 먼저, 식별자는 괄호 안`.

- [ ] **Step 2: 실패를 본다**

```bash
bash plugins/spec-distill/tests/test_review_handoff_order.sh | grep -e '✗' -e '^Total'
```

Expected: `✗ F4 AC3: 공통 지시 절이 세 문장을 싣는다` 한 줄과 `Fail: 1`(글은 아직 네 문장이다). 나머지 다섯 파일은 이 시점에 통과한다 — 단언을 지웠거나, 맞춘 기대값(`〈메시지 모양〉`)이 지금 글의 부분이라서다. 그 맞춘 기대값 둘이 실패하는 것은 Step 7 에서 따로 본다.

- [ ] **Step 3: 글에서 구절을 뺀다(설계 §3)**

| 파일 | 전 | 후 | 횟수 |
|---|---|---|---|
| `epic-conductor/SKILL.md` `## 보이기` | `사람에게 쓰는 글은 위 쉬운 말 규칙을 따른다. 지휘자가 정할 질문` | `지휘자가 정할 질문` | 1 |
| 같은 문단 | `을 따른다 — 위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며, 지휘 소식(` | `을 따른다 — 지휘 소식(` | 1 |
| `spec-review/SKILL.md` 다음 세션 줄 | ` 사람에게 쓰는 글 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에, 첫 줄에 상태, 끝에 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다))을 지킨다.`(앞의 빈칸 하나 포함) | 지운다 | 1 |
| `quality-pipeline/SKILL.md` 이해글 문단 | `` `## 사람에게 쓰는 글` 을 따르되 아래 네 줄 형식이 먼저다.``(앞의 빈칸 하나 포함) | 지운다 | 1 |
| `quality-gates/references/e2e.md` | ``- 질문 본문 · 선택지의 `label` · `description` 은 SKILL.md `## 사람에게 쓰는 글` 을 따른다. 부팅 명령은 글자 그대로 둔다.`` | `- 부팅 명령은 글자 그대로 둔다.` | 1 |
| `brief-handoff.md` `## brainstorming 지시` | `- 〈낱말 규칙〉을 지키고, 〈메시지 모양〉` | `- 〈메시지 모양〉` | 1 |
| `brief-handoff.md` `## 공통 지시` | `- 〈낱말 규칙〉을 지킨다.` 줄 | 줄을 지운다 | 1 |
| `epic-handoff.md` 넘김 줄 둘 | ` 〈낱말 규칙〉을 지키고, 〈메시지 모양〉` | ` 〈메시지 모양〉` | 2 |
| `conductor-dispatch.md` `## 사람 자리` | `질문만 봐도 결정할 수 있게 묻는다(지휘자 skill 의 쉬운 말 규칙 블록). 선택지는` | `질문만 봐도 결정할 수 있게 묻는다. 선택지는` | 1 |

- [ ] **Step 4: 닿는 테스트를 돌린다**

```bash
bash plugins/spec-distill/tests/test_epic_conductor_skill.sh | tail -n 1       # Total: 173 … Fail: 0 (전 174)
bash plugins/spec-distill/tests/test_end_gates.sh | tail -n 1                  # Total: 215 … Fail: 0 (전 216)
bash plugins/spec-distill/tests/test_review_handoff_order.sh | tail -n 1       # Total: 187 … Fail: 0 (전 188)
bash plugins/spec-distill/tests/test_plain_gate_templates.sh | tail -n 1       # Total: 84 … Fail: 0  (전 93)
bash plugins/spec-distill/tests/test_epic_handoff.sh | tail -n 1               # Total: 69 … Fail: 0  (전 70)
bash plugins/spec-distill/tests/test_framing_review_contract.sh | tail -n 1    # Total: 247 … Fail: 0 (전 248)
bash plugins/spec-distill/tests/test_stage_words.sh | tail -n 1                # Fail: 0
bash plugins/spec-distill/tests/test_roadmap_write.sh | tail -n 1              # Fail: 0
bash plugins/spec-distill/tests/test_conductor_dispatch_reference.sh | tail -n 1   # Fail: 0
bash plugins/spec-distill/tests/test_next_session_command.sh | tail -n 1       # Fail: 0
```

- [ ] **Step 5: 평가 케이스가 있는지 찾아본다(`docs/testing.md` 「누가 언제」)**

```bash
grep -rlE 'epic-conductor/SKILL.md|spec-review/SKILL.md|quality-pipeline/SKILL.md|references/e2e.md|brief-handoff.md|epic-handoff.md|conductor-dispatch.md' plugins/*/tests/evals 2>/dev/null
```

나오면 그 케이스를 `python3 tools/plugin-evals/run_evals.py <플러그인 폴더> --case <이름>` 으로 돌리고 요약 줄을 구현 보고에 적는다. 돌리지 못했으면 「평가를 돌리지 못했다 — 이유」 를 적는다. 나오지 않으면 「닿는 평가 케이스 없음」 을 적는다.

- [ ] **Step 6: 지운 확인을 `docs/removed-tests.md` 에 적고 커밋한다**

```
- <지운 날> · plugins/spec-distill/tests/test_epic_conductor_skill.sh 「보이기: 위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며」 · 지키던 것: 지휘자 skill 이 brainstorming 대화에 글쓰기 규칙의 순서를 붙이지 않고 낱말 규칙만 지키게 한다 · 판정: 첫째 줄(그 구절이 가리키던 규칙이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_end_gates.sh 「F4 AC3: 「다른 다음 단계의 줄」 문단에는 글자로 없다 «사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지킨다.»」 · 지키던 것: 그 문장이 문단에 글자로 실리지 않고 지시 파일에만 산다 · 판정: 첫째 줄(그 문장이 지시 파일에서도 없어진다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_review_handoff_order.sh 공통 지시 넷째 문장(「F4 AC3: 공통 지시 절이 네 문장을 싣는다」 의 넷째 줄 · 「F4 AC3: 공통 지시 문장 4 이 문단에 글자로 없다」) · 지키던 것: 공통 지시 절이 글쓰기 규칙 유지 문장을 싣는다 · 판정: 첫째 줄(그 문장이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임(남은 세 문장은 같은 단언이 등호로 문다) · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_plain_gate_templates.sh 「F4 AC1: finishing.md 는 낱말 규칙 문장을 글자로 싣지 않는다」 · 「F4 AC2: 지시 파일에서 그 구절이 든 줄은 정확히 2개다」 · 「F4 AC2: 지시 파일의 「…」 절이 규칙 유지 문장을 한 줄 싣는다」(둘) · 「AC7: … 의 다음 세션 줄이 규칙 유지 문장을 싣는다」 · 「AC7: … 그 구절은 인용 줄(다음 세션 줄) 한 곳뿐이다」 · 「AC7: … 그 구절이 든 줄은 정확히 1개다」 · 지키던 것: 넘김 지시와 다음 세션 줄이 글쓰기 규칙 유지 문장을 싣는다 · 판정: 첫째 줄(그 문장들이 이 PR 로 없어진다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_plain_gate_templates.sh 「지휘자 수리 2: brainstorming 으로 넘기는 줄은 메시지 순서 규칙을 싣지 않는다」 · 지키던 것: 넘김 줄에 옛 글쓰기 순서 문구 「첫 줄에 상태, 끝에 할 일 하나」 가 돌아오지 않는다 · 판정: 첫째 줄(그 문구가 나온 규칙과 양성 짝이 이 PR 로 없어진다 — 사용자 2026-12-12 「함께 지운다」) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_epic_handoff.sh 「지휘자 수리 2: 에픽 넘김 줄에 「첫 줄에 상태, 끝에 할 일 하나」 가 없다」 · 지키던 것: 에픽 넘김 줄에 옛 글쓰기 순서 문구가 돌아오지 않는다 · 판정: 첫째 줄(위 줄과 같다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_plain_gate_templates.sh 「Q4: 저자 편집 덩어리를 질문에 그대로 싣는 예외가 없다」 · 지키던 것: intent-sync skill 에 규칙의 옛 예외 문구 「규칙 블록의 「따로 정한 자리」」 가 돌아오지 않는다 · 판정: 첫째 줄(그 문구가 나온 규칙 파일이 이 PR 로 없어진다 — 사용자 2026-12-12 「함께 지운다」) · 지금 지키는 것: 없음 — 받아들임(같은 자리의 양의 짝 「Q4 양의 짝」 은 남는다) · PR #<번호>
- <지운 날> · plugins/spec-distill/tests/test_framing_review_contract.sh 「AC9: 옛 규칙 문장이 없다 — 따로 정한 자리」 · 지키던 것: 저자 편집 공시 절에 규칙의 옛 예외 문구가 돌아오지 않는다 · 판정: 첫째 줄(위 줄과 같다) · 지금 지키는 것: 없음 — 받아들임(공시 절의 실행 줄 단언은 남는다) · PR #<번호>
```

```bash
git add plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md \
  plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/references/e2e.md \
  plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/epic-handoff.md plugins/spec-distill/references/conductor-dispatch.md \
  plugins/spec-distill/tests/test_epic_conductor_skill.sh plugins/spec-distill/tests/test_end_gates.sh plugins/spec-distill/tests/test_review_handoff_order.sh \
  plugins/spec-distill/tests/test_plain_gate_templates.sh plugins/spec-distill/tests/test_epic_handoff.sh plugins/spec-distill/tests/test_framing_review_contract.sh \
  plugins/spec-distill/tests/test_stage_words.sh plugins/spec-distill/tests/test_roadmap_write.sh docs/removed-tests.md
git commit -m "docs(skills): 글쓰기 규칙을 가리키던 구절을 걷는다" -m "<본문 — 무엇을 왜 · Spec 줄 · Co-Authored-By 줄>" -- \
  plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md \
  plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/references/e2e.md \
  plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/epic-handoff.md plugins/spec-distill/references/conductor-dispatch.md \
  plugins/spec-distill/tests/test_epic_conductor_skill.sh plugins/spec-distill/tests/test_end_gates.sh plugins/spec-distill/tests/test_review_handoff_order.sh \
  plugins/spec-distill/tests/test_plain_gate_templates.sh plugins/spec-distill/tests/test_epic_handoff.sh plugins/spec-distill/tests/test_framing_review_contract.sh \
  plugins/spec-distill/tests/test_stage_words.sh plugins/spec-distill/tests/test_roadmap_write.sh docs/removed-tests.md
git status --porcelain   # 빈 출력
```

- [ ] **Step 7: 맞춘 기대값 둘이 실패하는 것을 한 번 본다(`docs/testing.md` 「망가뜨려 보기」 의 「고친 확인」 줄)**

커밋한 뒤에 한다. 변이마다 넣고 → `git diff --quiet`(1 이어야) → 테스트 → `git checkout HEAD -- <파일>` → `git diff HEAD --quiet`(0 이어야).

| 맞춘 기대값 | 넣는 변이 | 기대(사본 실측) |
|---|---|---|
| `test_epic_handoff.sh` 의 넘김 줄 구절 | `plugins/spec-distill/references/epic-handoff.md` 의 `되비춤)은 brainstorming 을 따른다.` 두 곳을 `되비춤)은 brainstorming 을 따르지 않는다.` 로 | `bash plugins/spec-distill/tests/test_epic_handoff.sh` — `✗ 지휘자 수리 2: 에픽 넘김 줄에 「메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.」` · `Fail: 1` |
| `test_review_handoff_order.sh` 의 열아홉째 문장(이 줄은 「그 문장이 다음 세션 줄에 글자로 없다」 확인이 쓴다) | `plugins/spec-distill/skills/context-build/references/finishing.md` 의 다음 세션 줄(``> `@<brief-path> 이 context brief 로 …`` 로 시작하는 한 줄) 끝의 닫는 백틱 앞에 ` 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다.` 를 끼운다 | `bash plugins/spec-distill/tests/test_review_handoff_order.sh` — `✗ F4 AC1: 지시 문장 19 이 다음 세션 줄에 없다` 포함 · `Fail: 2` |

같은 파일의 낱말 대조(열아홉째 문장이 「메시지 모양」 을 싣는다)는 낱말 하나만 보므로 문장 뒤쪽이 바뀌어도 통과한다 — 있던 그대로이고 이 계획이 고치지 않는다. 결과를 구현 보고에 적는다.

---

### Task 5: 판을 올리고 CHANGELOG 에 적는다

**Files:**
- Modify: `plugins/{spec-distill,quality-gates,project-init}/.claude-plugin/plugin.json` · `plugins/{spec-distill,quality-gates,project-init}/CHANGELOG.md`

**Interfaces:**
- Consumes: 과제 2 – 4 의 커밋(설치본이 바뀌는 파일: 사전 검사 스크립트 · 링크 셋 · skill · reference).
- Produces: 없음.

- [ ] **Step 1: 기본 브랜치를 다시 합친다**

```bash
git fetch origin
DEF="$(git symbolic-ref --short refs/remotes/origin/HEAD)"
git merge-base --is-ancestor "$DEF" HEAD || git merge --no-edit "$DEF"
```

합친 것이 있으면 과제 2 – 4 의 닿는 테스트 가운데 합쳐 들어온 파일을 읽는 것을 다시 돌린다. 충돌이 나면 풀지 않고 멈춰 보고한다.

- [ ] **Step 2: 플러그인 셋의 판을 마이너 하나 올린다**

플러그인마다 지금(기본 브랜치를 합친 뒤)의 `plugin.json` `version` `X.Y.Z` 를 `X.(Y+1).0` 으로 바꾼다. 숫자를 이 계획에서 읽지 않는다 — 파일에서 읽는다.

- [ ] **Step 3: CHANGELOG 맨 위에 새 항목을 끼운다**

있는 맨 위 항목을 고쳐 쓰지 않고 그 **위에** 새 항목을 끼운다. 제목은 `## [<새 판>] — <YYYY-MM-DD>`, 그 밖의 꼴은 그 파일 맨 위 항목을 따른다.

spec-distill:

```
### Removed
- 진입 skill 이 「사람에게 쓰는 글」 공통 지침을 더는 싣지 않는다 — 사전 검사 줄의 출력은 감시줄 한 줄과 켜진 끄기 변수 줄뿐이다. 모델이 사용자에게 말하는 방식은 Claude Code 기본 지침에 맡긴다. `references/plain-language.md` 링크를 지웠다.
- 지침을 읽지 못했을 때 내던 `[devbrew-guideline]` 알림 줄이 없어졌다.
- 그 지침을 가리키던 구절을 걷었다 — 지휘자 skill 의 「보이기」, spec-review 의 다음 세션 줄, 넘김 지시(`brief-handoff.md` · `epic-handoff.md`), `conductor-dispatch.md` 의 「사람 자리」.
```

quality-gates:

```
### Removed
- 진입 skill 이 「사람에게 쓰는 글」 공통 지침을 더는 싣지 않는다 — 사전 검사 줄의 출력은 감시줄 한 줄과 켜진 끄기 변수 줄뿐이다. 모델이 사용자에게 말하는 방식은 Claude Code 기본 지침에 맡긴다. `references/plain-language.md` 링크를 지웠다.
- 지침을 읽지 못했을 때 내던 `[devbrew-guideline]` 알림 줄이 없어졌다.
- 그 지침을 가리키던 구절을 걷었다 — quality-pipeline 의 이해글 문단, `references/e2e.md`.
```

project-init:

```
### Removed
- 진입 skill 이 「사람에게 쓰는 글」 공통 지침을 더는 싣지 않는다 — 사전 검사 줄의 출력은 감시줄 한 줄과 켜진 끄기 변수 줄뿐이다. 모델이 사용자에게 말하는 방식은 Claude Code 기본 지침에 맡긴다. `references/plain-language.md` 링크를 지웠다.
- 지침을 읽지 못했을 때 내던 `[devbrew-guideline]` 알림 줄이 없어졌다.
```

- [ ] **Step 4: 판 · CHANGELOG 락을 돌린다**

```bash
bash shared/tests/test_changelog_integrity.sh | tail -n 1           # Fail: 0
bash shared/tests/test_version_bump_merge.sh | tail -n 1            # Fail: 0
bash shared/tests/test_plugin_description_parity.sh | tail -n 1     # Fail: 0
```

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/project-init/.claude-plugin/plugin.json \
  plugins/spec-distill/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/project-init/CHANGELOG.md
git commit -m "chore(release): 글쓰기 규칙을 걷은 플러그인 셋의 판을 올린다" -m "<본문 — 판 셋 · Spec 줄 · Co-Authored-By 줄>" -- \
  plugins/spec-distill/.claude-plugin/plugin.json plugins/quality-gates/.claude-plugin/plugin.json plugins/project-init/.claude-plugin/plugin.json \
  plugins/spec-distill/CHANGELOG.md plugins/quality-gates/CHANGELOG.md plugins/project-init/CHANGELOG.md
```

---

### Task 6: 끝 확인 · 미룸 표 · PR 본문 재료

**Files:**
- Modify: `docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md`(`## 미룸` 표) · `docs/removed-tests.md`(PR 번호 — PR 을 연 뒤)
- Create(git 이 추적하지 않는 자리): PR 본문 재료 파일 — 구현을 맡긴 글이 정한 보고 폴더, 없으면 `$TMPDIR` 의 `e3-pr-body-material.md`

**Interfaces:**
- Consumes: `BASE`(과제 1 Step 4 — 기본 브랜치를 다시 합쳤으면 `git merge-base HEAD "$DEF"` 로 다시 읽는다) · 과제 2 Step 8 과 과제 3 Step 9 의 변이 결과.
- Produces: 없음.

모든 명령은 `BASE="$(git merge-base HEAD "$(git symbolic-ref --short refs/remotes/origin/HEAD)")"` 를 먼저 건다.

- [ ] **Step 1: AC1 — 지운 파일이 없다**

```bash
git ls-files -- shared/style 'plugins/*/references/plain-language.md' shared/tests/test_plain_language_block.sh | wc -l   # 0
git ls-tree -r --name-only "$BASE" -- shared/style plugins/spec-distill/references/plain-language.md \
  plugins/quality-gates/references/plain-language.md plugins/project-init/references/plain-language.md \
  shared/tests/test_plain_language_block.sh | wc -l                                                                    # 5 (양성 대조 — 기준에는 있었다)
```

Grep · Glob 도구가 아니라 `git ls-files` 로 센다(그 도구들은 심볼릭 링크를 건너뛴다).

- [ ] **Step 2: AC5 — 다섯 글자가 역사 기록과 테스트 폴더 밖에 없다**

```bash
P=(-e 'plain-language\.md' -e '사람에게 쓰는 글' -e '쉬운 말 규칙' -e '낱말 규칙' -e 'devbrew-guideline')
X=(':!docs/superpowers' ':!docs/archive' ':!docs/qg-intent-answers' ':!*CHANGELOG.md' ':!docs/removed-tests.md' ':!*/tests/*')
git grep -n -I "${P[@]}" -- . "${X[@]}" | wc -l              # 0
git grep -n -I "${P[@]}" "$BASE" -- . "${X[@]}" | wc -l      # 0 이 아니다 (양성 대조 — 기준에서는 20)
git grep -n -I "${P[@]}" -- 'plugins/*/tests/*' 'shared/tests/*' | wc -l   # 0 이 아니다 (제외 꼴이 실제로 폴더 안 파일을 집는다)
```

첫 줄이 0 이 아니면 나온 줄을 보고한다 — 기본 브랜치를 합치며 새로 들어온 자리일 수 있다. 설계 §3 의 표에 없는 자리면 고치지 않고 멈춰 묻는다.

- [ ] **Step 3: AC4 — 「후」 에 더해진 낱말이 없다**

```bash
git diff --word-diff=porcelain "$BASE" -- \
  plugins/spec-distill/skills/epic-conductor/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md \
  plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/references/e2e.md \
  plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/epic-handoff.md \
  plugins/spec-distill/references/conductor-dispatch.md docs/plugin-authoring.md shared/README.md | grep '^+[^+]'
```

Expected: `+묻는다.` 한 줄뿐이다(`묻는다(…블록).` 에서 괄호를 뺀 자리를 낱말 단위 비교가 그렇게 보인다). 다른 줄이 나오면 더해진 낱말이다 — 되돌린다. 양성 대조: 같은 명령을 `CLAUDE.md 'plugins/*/README.md'` 에 돌리면 승인된 새 글자(`CLAUDE.md` 의 새 줄 · README 셋의 `이`)가 `+` 줄로 나온다.

- [ ] **Step 4: AC6 — 지우거나 고친 확인이 설계 §5 의 표와 같다**

```bash
git diff --stat "$BASE" -- 'plugins/*/tests/*' 'shared/tests/*' 'tools/*'
```

Expected: 파일 열일곱 — 아래 표의 테스트 열다섯과 `tools/plain-language/` 의 둘. 다른 테스트 파일이 있으면 표에 없는 변경이다.

단언 수 변화(파일마다 `bash <파일> | tail -n 1` 의 `Total` 을 `$BASE` 와 지금에서 견준다. `$BASE` 쪽은 `git stash` 를 쓰지 않고, 과제를 시작하기 전에 적어 둔 값이나 사본 실측값을 쓴다):

| 테스트 파일 | 변화 | 무엇이 준 것인가 |
|---|---|---|
| `shared/tests/test_plain_language_block.sh` | 파일 없음 | 단언 열 |
| `shared/tests/test_entry_preflight.sh` | −41 | 지침 케이스 넷과 그 안에서 부르던 도우미 |
| `shared/tests/test_window_phrases.sh` | −1 | 양의 짝 하나 |
| `plugins/spec-distill/tests/test_stale_terms.sh` | −1 | V15 이름 든 파일 하나 |
| `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | −2 | `style/` 행 단언 둘 |
| `plugins/spec-distill/tests/test_epic_conductor_skill.sh` | −1 | 「보이기」 구절 하나 |
| `plugins/spec-distill/tests/test_end_gates.sh` | −1 | 부재 목록 하나 |
| `plugins/spec-distill/tests/test_review_handoff_order.sh` | −1 | 공통 지시 넷째 문장의 부재 확인 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` | −9 | 4 + 3 + 1 + 1 |
| `plugins/spec-distill/tests/test_epic_handoff.sh` | −1 | 옛 문구 하나 |
| `plugins/spec-distill/tests/test_framing_review_contract.sh` | −1 | 옛 문구 하나 |
| `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `test_stage_words.sh` · `test_roadmap_write.sh` | 0 | 고치거나 주석만 |
| `shared/tests/test_skill_reference_pointers.sh` | −3 | 단언을 지운 것이 아니다 — 링크 셋이 도출 목록에서 빠졌다 |

표와 다르면 무엇이 달라졌는지 보고한다. 그리고 `docs/removed-tests.md` 에 이 PR 의 줄이 열셋인지 센다:

```bash
git diff "$BASE" -- docs/removed-tests.md | grep -c '^+- '   # 13
```

- [ ] **Step 5: AC8 — 더한 줄을 훑는다**

```bash
git diff "$BASE" -- . ':!docs/superpowers' ':!docs/removed-tests.md' ':!*CHANGELOG.md' | grep '^+[^+]'
```

나온 줄마다 아래 가운데 하나인지 본다. 아니면 새로 지은 화면 글 지시 · 고정 문구 · 글자 단언이다 — 되돌린다.

- `CLAUDE.md` 의 새 줄 · README 셋의 줄인 문장 · `e2e.md` 와 `brief-handoff.md` 의 줄인 줄 · 구절을 뺀 긴 줄(넘김 줄 · 「보이기」 · 「사람 자리」 등 — 낱말 단위로는 Step 3 이 봤다)
- 테스트의 도우미 `sentinel_first` 와 그것을 부르는 줄 · 줄인 목록 · 맞춘 기대값(「메시지 모양…」 · 「세 문장」) · 주석
- `entry_preflight.py` 와 `token_boundary.py` 의 줄인 머리 주석과 `main` 의 출력 줄 · `tools/plain-language/README.md` 의 한 줄
- `plugin.json` 의 판

- [ ] **Step 6: AC10 — 리뷰어 역할 파일이 그대로다**

```bash
git diff --stat "$BASE" -- 'plugins/*/agents/*' 'shared/docreview/agents/*'    # 빈 출력
git ls-files -- 'plugins/*/agents/*' 'shared/docreview/agents/*' | wc -l       # 0 이 아니다 (양성 대조 — 사본 실측 18. 끝의 /* 없이 'plugins/*/agents' 로 쓰면 폴더 안 파일을 집지 못한다)
```

- [ ] **Step 7: 설계문서 `## 미룸` 표에 올린다**

표 끝에 한 행을 더한다(설계 `### Deferred to plan` 의 9986768a#r3.1):

```
| `shared/docreview/references/reviewing-document.md` 의 「줄일 때의 규칙 넷」 앞머리 인용(「스크립트·subagent 가 낸 원문은 고치지 않는다」)과 `plugins/spec-distill/tests/test_ask_material_wiring.sh` 의 그 단언 | E4 계획에 걷는 항목이 이미 있다(사용자 2026-12-12 — §3). E4 계획을 고칠 때 그 항목은 빼지 않는다 | E4 |
```

마지막 전체 리뷰가 미룸 · 빠짐으로 판정한 AC 와 리뷰 후속으로 미룬 것이 있으면 같은 표에 행으로 올린다(항목 · 이유 · 받는 곳).

```bash
git add docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md
git commit -m "docs(spec): E3 미룸 표에 E4 로 넘긴 인용을 올린다" -m "<본문 · Spec 줄 · Co-Authored-By 줄>" -- docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md
```

- [ ] **Step 8: PR 본문 재료를 쓴다(AC6)**

git 이 추적하지 않는 파일에 아래를 차례로 싣는다.

1. 설계 §5 의 「지우는 확인」 표 — 머리줄부터 마지막 행까지 **글자 그대로**(다섯 칸 표). 「지우지 않고 고치는 확인」 표와 「주석만 고치는 것」 목록도 그대로 덧붙인다.
2. 변이 결과 — 과제 2 Step 8(B1 – B4)과 과제 3 Step 9(A1 – A4)의 표에 실제 값을 채운 것.
3. Step 4 의 단언 수 변화표(실제 값).
4. 판 셋(전 → 후)과, 평가 케이스 줄(과제 4 Step 5 의 결과).
5. 설계 「묶음과 달라진 것」 · 「미룸」 을 가리키는 한 줄씩.

- [ ] **Step 9: PR 번호를 채운다(PR 을 연 뒤)**

지휘자가 번호를 주면 `docs/removed-tests.md` 의 이 PR 줄 열셋의 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다`). 번호를 받기 전에는 자리표시 그대로 둔다.

---

## 마지막 전체 리뷰에 싣는 것

고른 실행 방식의 마지막 전체 리뷰(브랜치 전체를 보는 리뷰)에 아래를 함께 싣는다.

- 설계문서 `## Acceptance Criteria` 의 AC 목록(AC1 – AC10) 전문. 리뷰가 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 하고, 그 보고를 git 이 추적하지 않는 파일에 적는다. AC9 는 「머지 시점」 의 기준이라 리뷰 시점의 판과 CHANGELOG 로 판정하고, 지휘자가 PR 을 열 때 다시 센다고 적는다.
- 「설계문서 `## 있는 것 검토` 절이 고른 것을 실제로 썼는가(같은 것을 다시 만들지 않았는가)」 — 특히 감시줄 · 끄기 변수 줄을 그대로 썼는지, `token_boundary.py` 에서 두 줄만 뺐는지, 5,000토큰 확인을 남기고 규칙 글만 뺐는지, 걷어낸 자리에 다른 이름의 지침이 들어가지 않았는지.
- 과제 사이 이음매 — 과제 2 뒤(규칙 파일은 있고 읽는 테스트만 걷힌 상태)와 과제 3 뒤의 차이, `docs/removed-tests.md` 의 줄 열셋이 설계 §5 의 행과 하나씩 맞는지, 변이 결과가 보고에 있는지.
- 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다(과제 6 Step 7).
- PR 을 만들기 전에 spec-distill 의 `scripts/check_bundle_coverage.py --impl <설계문서 경로> <보고 파일 경로>` 를 돌려 경고를 사용자에게 보인다(경로는 구현을 맡긴 글이 준 플러그인 폴더의 것을 쓴다).
