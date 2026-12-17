# 지휘자 없이 승인한 로드맵 에픽의 승인 줄 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec 리뷰의 「로드맵 에픽이면 — 이어 가는 게이트」 갈래가 승인 뒤 설계문서 `## 지휘 기록` 에 spec 승인 줄을 적어, 이어 부른 지휘자가 승인을 다시 묻지 않게 한다(이슈 #382).

**Architecture:** `skills/spec-review/SKILL.md` 에 새 펜스(표지 `roadmap-approval`)를 `### 미커밋 확인` 과 `### 커밋 — 이어 가는 게이트의 승인` 사이에 둔다. 펜스는 있는 `conductor_ledger.py record --spec … --approval` 을 부르고 판결 줄 하나(`approval-line: …`)를 낸다. 갈래 문단은 승인이면 그 펜스를 커밋 펜스 앞에 돌라고 적는다. 읽는 쪽(`roadmap_model.approval_date`)과 지휘자는 고치지 않는다.

**Tech Stack:** bash(펜스 · 셸 테스트, macOS bash 3.2 와 Bash 도구의 zsh 양쪽에서 돈다), python3(있는 `conductor_ledger.py` · `roadmap_model.py`).

**Spec:** `docs/superpowers/specs/2026-12-15-spec-review-roadmap-approval-line-design.md`

> 실행 뒤 리뷰 · qg 수정으로 코드가 이 계획에서 나아갔다(판 번호 · 빈 고른 글 · team 판별 · 인자 꼴 · 건너뛰는 경우). 펜스의 정본은 `skills/spec-review/SKILL.md` 의 `roadmap-approval` 펜스이고, 바뀐 까닭은 설계문서의 「구현자에게 남긴 것」 · 수용 기준에 있다.

## Global Constraints

- 승인 줄 꼴은 있는 그대로: `- spec 승인 · <YYYY-MM-DD> · 「<고른 선택지 원문>」`(`conductor_ledger.approval_line`). 새로 만들지 않는다.
- team 형식 과제(설계 파일 옆에 `INTENT.md`)면 `record` 를 부르지 않는다.
- 펜스는 어떤 경우에도 rc 0 으로 끝나고 흐름을 막지 않는다(플러그인 루트 미해석만 rc 1 — 커밋 펜스와 같다). 적지 못한 경우의 글은 「지휘자가 이 에픽의 spec 승인을 다시 물을 수 있다」 이다. 확인하지 않은 결론을 단정하지 않는다(CLAUDE.md 원칙).
- 펜스 안에서 한글 바로 앞의 변수는 `${var}` 로 감싼다(bash 3.2 다중 바이트 함정). `PIPESTATUS` 를 쓰지 않는다(zsh).
- 사용자 글(`approval_choice`)은 경로 대입 줄(따옴표 heredoc)로만 받는다. 펜스 안에서는 늘 `"${approval_choice:-}"` 로 따옴표를 쳐서 쓴다.
- spec-distill 판: `12.18.2` → `12.18.3`(patch). 머지 직전에 main 의 판보다 하나 위인지 다시 본다(같은 판으로 올리면 충돌 없이 조용히 합쳐진다).
- 스위트 전체는 구현 과제에서 돌리지 않는다. 과제마다 아래에 적힌 파일만 돌린다. 전체 대조는 머지 전에 한 번.

## Review Focus

1. **고른 글이 셸 문자를 담는다**(기타 칸에 `"$HOME"` · 역따옴표 · `'`). 글자 그대로 승인 줄에 들어가야 하고 명령이 돌면 안 된다 → Task 1 `test_approval_choice_literal`.
2. **고른 글이 비었다**(대입을 빠뜨림). 빈 「」 줄을 쓰지 않고 FAILED → Task 1 `test_approval_empty_choice`.
3. **`## 지휘 기록` 머리가 둘인 깨진 문서.** `record` 가 rc 3 이면 FAILED 로 알리고 펜스는 rc 0, 이어 도는 커밋 펜스는 평소대로 → Task 1 `test_approval_record_fails`.
4. **team 형식 과제.** INTENT.md · 설계문서 모두 바뀌지 않는다 → Task 1 `test_approval_team_skips`.
5. **커밋 펜스가 승인 줄을 함께 담는가.** 승인 줄은 같은 문서 안이라 `--only -- <spec>` 커밋에 들어가야 한다 → Task 1 `test_approval_then_commit`.

---

### Task 1: 승인 줄 펜스와 실행 테스트

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md` — `### 미커밋 확인 — 진행 직전` 절의 펜스 끝(`<!-- uncommitted-check:end -->`) 다음, `### 커밋 — 이어 가는 게이트의 승인` 앞에 새 절. 그리고 「경로 대입 줄」 변수 목록(`- bundle_path — …` 다음)에 한 줄.
- Modify: `plugins/spec-distill/tests/test_spec_review_commit_fence.sh` — 같은 파일의 `fence` · `mkrepo` · `g` 를 다시 쓴다(새 파일로 복사하지 않는다 — 20줄 중복 락).
- Modify: `plugins/spec-distill/tests/test_ledger_wiring.sh` — AC14 자리별 목록 `SITES` 에 `("roadmap-approval", "spec_path approval_choice")` 한 항목.

**Interfaces:**
- Produces: 펜스 표지 `<!-- roadmap-approval:begin -->` / `<!-- roadmap-approval:end -->`. 입력 변수 `spec_path` · `approval_choice`. 마지막 줄 판결은 넷 가운데 하나다. `approval-line: WRITTEN` · `approval-line: SKIPPED team` · `approval-line: SKIPPED 입력 없음` · `approval-line: FAILED rc <n>`. Task 2 의 문단이 이 절 제목 `### 승인 줄 — 지휘자 없이 승인한 로드맵 에픽` 과 판결 이름을 가리킨다.

- [ ] **Step 1: 테스트 먼저 — `test_spec_review_commit_fence.sh` 끝(`finish` 앞)에 케이스를 더한다**

`ABODY="$(fence "$SR" roadmap-approval)"` 를 뽑고, 비었으면 양성 실패를 낸다(아래 단언이 공허하다). 위 `BODY` 와 같은 꼴이다. 돌리는 도우미:

```bash
run_approval() {   # run_approval <spec_path> <choice> <cwd> → 경로 대입 줄 두 개 + 승인 줄 펜스의 출력
  ( cd "$3" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "IFS= read -r spec_path <<'DEVBREW_PATH_EOF'
$1
DEVBREW_PATH_EOF
IFS= read -r approval_choice <<'DEVBREW_PATH_EOF'
$2
DEVBREW_PATH_EOF
$ABODY" 2>&1 )
}
appr_date() { git -C "$1" show "HEAD:$2" | PYTHONPATH="$SD/scripts" python3 -c 'import sys, roadmap_model as m; print(m.approval_date(sys.stdin.read()))'; }
```

설계문서는 frontmatter `roadmap: docs/r/roadmap.md` 를 갖게 만든다(`mkrepo` 뒤 덮어쓰고 커밋). 케이스와 단언:

- `test_approval_then_commit` — choice 는 `승인 — 이어서 지휘자`. 승인 줄 펜스의 마지막 줄 == `approval-line: WRITTEN`. 이어 `run` 으로 커밋 펜스를 돌리면 `spec-commit: COMMITTED …`. `appr_date` == `$(date +%F)`. `git show HEAD:<spec>` 에 `- spec 승인 · $(date +%F) · 「승인 — 이어서 지휘자」` 가 있다. 커밋 뒤 `git status --porcelain` 이 비었다.
- `test_approval_choice_literal` — choice 는 `여기서 계속 "$HOME" \`touch $T/pwned-a\` '$(touch $T/pwned-b)'`. WRITTEN 이다. 작업 파일에 choice 가 글자 그대로 든 줄이 있다. `ls "$T" | grep -c '^pwned-'` == `0`.
- `test_approval_empty_choice` — choice 는 빈 값. 마지막 줄 == `approval-line: FAILED rc 2`. 설계문서가 바뀌지 않는다(`git diff --quiet`).
- `test_approval_record_fails` — 설계문서 본문에 `## 지휘 기록` 머리를 둘 넣어 커밋한다. 마지막 줄 == `approval-line: FAILED rc 3`. 펜스의 rc 가 0 이다. 출력에 `spec 승인을 다시 물을 수 있다` 가 있다. 이어 커밋 펜스가 `spec-commit: CLEAN` 이다.
- `test_approval_team_skips` — 설계문서 옆에 `INTENT.md` 를 두고 커밋한다. 마지막 줄 == `approval-line: SKIPPED team`. `git status --porcelain` 이 비었다.
- `test_approval_empty_spec_path` — spec_path 가 빈 값. 마지막 줄 == `approval-line: SKIPPED 입력 없음`.

펜스 rc 는 `run_approval` 의 서브셸 rc 로 잰다. 파이프로 잇지 말고 변수에 담은 뒤 `$?` 로 잰다.

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh`
Expected: `roadmap-approval 펜스가 없다` 양성 실패로 끝난다(rc 0 아님).

- [ ] **Step 3: SKILL.md 에 절을 더한다**

절 제목은 `### 승인 줄 — 지휘자 없이 승인한 로드맵 에픽` 이다. 산문 한 문단에 아래를 적는다.

- 언제 도는가: 「로드맵 에픽이면 — 이어 가는 게이트」 의 승인(기타 칸 「여기서 계속」 · 「`/new` 후」 포함)에서, 미커밋 확인 다음 · 커밋 펜스 앞이다.
- 왜 도는가: 지휘자는 `## 지휘 기록` 의 승인 줄로 spec 승인을 세기 때문이다.
- 대입: 펜스 앞에 `spec_path` · `approval_choice` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌린다. 이 문장에 「경로 대입 줄을 붙」 과 두 변수 이름이 백틱째 들어가야 AC14 자리별 락이 통과한다.
- 출력: 나온 `[spec-distill]` 줄을 그대로 보인다. 판결이 무엇이든 이어서 커밋 펜스를 돈다.

「경로 대입 줄」 변수 목록에는 `- \`approval_choice\` — 승인 게이트에서 고른 선택지 원문(기타 칸이면 사용자가 적은 글 그대로)` 을 더한다.

펜스 본문(글자 그대로):

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
again="지휘자가 이 에픽의 spec 승인을 다시 물을 수 있다"
case "${spec_path:-}" in "") echo "[spec-distill] 승인 줄을 적지 않았다 — spec_path 가 비었다. ${again}"; echo "approval-line: SKIPPED 입력 없음"; exit 0 ;; esac
if [ -f "$(dirname -- "${spec_path}")/INTENT.md" ]; then
  echo "[spec-distill] 승인 줄을 적지 않았다 — team 형식 과제다(사람 줄은 지휘자가 질문 창으로 받는다). ${again}"; echo "approval-line: SKIPPED team"; exit 0
fi
a_rc=0
a_out="$(python3 "$SD/scripts/conductor_ledger.py" record --spec "${spec_path}" --approval --date "$(date +%F)" --choice "${approval_choice:-}" 2>&1)" || a_rc=$?
if [ "$a_rc" -ne 0 ]; then
  echo "[spec-distill] 승인 줄을 적지 못했다(rc ${a_rc}): ${a_out} — ${again}"; echo "approval-line: FAILED rc ${a_rc}"
else
  echo "[spec-distill] 승인 줄을 적었다 — 아래 커밋 펜스가 설계문서와 함께 커밋한다"; echo "approval-line: WRITTEN"
fi
```

`test_ledger_wiring.sh` 의 `SITES` 에 `("roadmap-approval", "spec_path approval_choice")` 를 더한다.

- [ ] **Step 4: 돌려서 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh; bash plugins/spec-distill/tests/test_ledger_wiring.sh`
Expected: 두 파일 모두 실패 0.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/tests/test_spec_review_commit_fence.sh plugins/spec-distill/tests/test_ledger_wiring.sh
git commit -m "feat(spec-distill): 승인 줄 펜스 — 지휘자 없이 승인한 로드맵 에픽 (#382)"
```

---

### Task 2: 갈래 문단에 걸음을 잇고 판 올림

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md` — `**로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 지휘자.**` 문단.
- Modify: `plugins/spec-distill/tests/test_review_handoff_order.sh` — 문단 전문 핀 `RM_WANT` 와 순서 단언(250–254행 근처).
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(`12.18.3`) · `plugins/spec-distill/CHANGELOG.md`.

**Interfaces:**
- Consumes: Task 1 의 절 제목 `### 승인 줄 — 지휘자 없이 승인한 로드맵 에픽` 과 판결 이름 `approval-line: …`.

- [ ] **Step 1: 테스트 먼저 — `test_review_handoff_order.sh`**

- `RM_WANT` 를 아래 Step 3 의 새 문단 전문으로 바꾼다.
- 기존 `order "AC6 로드맵 에픽 승인" "$RM" '`### 미커밋 확인`' '`### 커밋 — 이어 가는 게이트의 승인`'` 를 둘로 나눈다. `'`### 미커밋 확인`'` → `'`### 승인 줄 — 지휘자 없이 승인한 로드맵 에픽`'`, 그리고 그것 → `'`### 커밋 — 이어 가는 게이트의 승인`'`.
- 「`/new` 후」 갈래도 승인 줄 펜스를 돈다는 단언을 더한다. `assert_contains "$RM" '「`/new` 후」 갈래도 커밋 펜스 앞에 승인 줄 펜스를 돈다'`.

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_review_handoff_order.sh`
Expected: 「문단 전체가 기대 글자와 같다」 와 새 순서 · 포함 단언이 실패한다.

- [ ] **Step 3: 문단을 고친다 — 달라지는 두 자리만**

① `승인이면 \`### 미커밋 확인\` 을 돈 뒤 아래 \`### 커밋 — 이어 가는 게이트의 승인\` 펜스를 돈다.` 를 다음으로 바꾼다.

`승인이면 \`### 미커밋 확인\` 을 돈 뒤 아래 \`### 승인 줄 — 지휘자 없이 승인한 로드맵 에픽\` 펜스로 설계문서 \`## 지휘 기록\` 에 승인 줄을 적고(판결이 무엇이든 잇는다 — 적지 못했으면 그 줄을 보인다), 아래 \`### 커밋 — 이어 가는 게이트의 승인\` 펜스를 돈다.`

② 문단 끝 `— 지휘자는 커밋되지 않은 설계문서를 보지 못한다.` 바로 뒤에 한 문장을 더한다.

`「\`/new\` 후」 갈래도 커밋 펜스 앞에 승인 줄 펜스를 돈다 — 지휘자는 그 줄로 spec 승인을 센다.`

나머지 글자는 그대로 둔다. `RM_WANT` 는 이 결과 문단과 글자가 같아야 한다.

- [ ] **Step 4: 판 올림 · CHANGELOG**

`plugin.json` 의 `"version": "12.18.2"` 를 `"12.18.3"` 으로 바꾼다. CHANGELOG 맨 위에 `## [12.18.3] — <머지 날짜>` 를 더하고, 둘째 줄은 「호출 이름(slash 명령 · skill 이름)은 그대로다.」 로 한다. 그 아래 `### Fixed` 한 항목을 적는다. 내용은 셋이다. 지휘자 없이 리뷰한 로드맵 에픽을 승인하면 설계문서 `## 지휘 기록` 에 spec 승인 줄을 적어 이어 부른 지휘자가 다시 묻지 않는다(#382). team 형식 과제는 전처럼 지휘자가 묻는다. 적지 못하면 그 사유를 보이고 이어 간다.

- [ ] **Step 5: 돌려서 통과를 본다**

Run: `for t in test_review_handoff_order.sh test_spec_review_commit_fence.sh test_ledger_wiring.sh test_proceed_gate_adopters.sh; do bash plugins/spec-distill/tests/$t >/dev/null 2>&1; echo "$t rc=$?"; done; python3 -m pytest -q plugins/spec-distill/tests/test_review_hook_removed.py plugins/spec-distill/tests/test_roadmap_approval.py`
Expected: 모두 rc 0 · pytest 통과.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/tests/test_review_handoff_order.sh plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "fix(spec-distill): 지휘자 없이 승인한 로드맵 에픽에 승인 줄을 남긴다 (#382)"
```
