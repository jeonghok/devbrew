# 기본 브랜치에서 「이어서」 가 main 에 커밋하지 않게 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 컨텍스트 쌓기가 진입 때 워크트리를 묻고, 끝의 「이어서」 는 미커밋이면 부르지 않으며, 의도 맞추기의 넘기기 직전 커밋은 브랜치 기준으로 판정한다.

**Architecture:** spec-distill 은 skill 글(Markdown) + 글 안의 bash 펜스 + 파이썬 해결자로 돈다. 새 판정은 펜스 하나(`context-worktree-check`)로 두고 판결 줄(`worktree-ask: ASK|SKIP <사유>`)을 모델이 읽는다. 커밋 판정은 컨텍스트 쌓기 펜스의 브랜치 두 줄을 의도 맞추기 펜스로 옮긴다.

**Tech Stack:** Markdown skill 글 · bash 3.2 호환 펜스 · python3 해결자(`repo_defaults.py` · `raw_source.py`) · bash 테스트(`shared/tests/assert.sh`).

**Spec:** `docs/superpowers/specs/2026-12-15-branch-safe-handoff-design.md`

> 구현 뒤 검사에서 바뀐 자리는 설계가 정본이다. 아래 펜스와 절차는 쓸 때의 것이고, 그 뒤 seed 도 걷혔다.

## Global Constraints

- 레포 문서 · 커밋 설명은 한국어. 커밋은 Conventional Commits, `type(scope)` 영어(scope `spec-distill`).
- 사람에게 보이는 새 글은 평범한 말로 쓴다. 고정 문구 · 문구 락을 필요 이상으로 늘리지 않는다 — 잠그는 것은 동작을 정하는 글뿐.
- 펜스는 macOS bash 3.2 에서 돈다. `$var` 바로 뒤에 한글 · 「」 같은 비ASCII 글자가 오면 반드시 `${var}` 로 쓴다.
- 새 `tests/*.sh` 는 `chmod +x` 하고 `git ls-files -s` 로 100755 를 확인한다(아니면 차등 테스트가 집지 않는다).
- 테스트는 `PYTHONDONTWRITEBYTECODE=1` 로 돌리고, `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- 구현자는 자기 Task 의 테스트 파일만 돈다. 전체 스위트는 머지 전에 한 번(Task 4 뒤) 돈다.
- 새 단언은 양성 대조와 짝을 이룬다. 거절 갈래 단언은 지키는 줄을 지운 사본에서 RED 를 한 번 본다(`docs/testing.md`).
- 지금 checkout 의 브랜치를 바꾸는 명령(`git switch` · `git checkout -b`)을 skill 글에 넣지 않는다(설계 Anti-goals).

## Review Focus

1. seed 가 로컬 main 에만 커밋되고 push 되지 않았다 — 새 워크트리(origin 기준)에 seed 가 없다. 사용자는 복사된 seed 로 그대로 이어 가기를 기대한다 → Task 1 의 복사 절차가 「없거나 다르면 복사」 이고 그 문장을 잠근다. *(qg 5차 뒤 정정: 다른 파일은 덮지 않고 사용자에게 보인다 — 설계 2차 E)*
2. seed 의 의도 맞추기 audit 에 «워크트리 없음 — 거절» 이 §5 밖(예: §1 원문 인용)에만 있다 — 다시 물어야 한다 → Task 1 테스트 C6.
3. origin/HEAD 가 없어 기본 브랜치를 판정하지 못한다 — 묻지 않고 사유 한 줄 → Task 1 테스트 C7.
4. 기능 브랜치의 평범한 checkout 에서 의도 맞추기 워크트리를 거절했다 — seed 가 커밋되고 brainstorming 까지 간다 → Task 3 테스트 B3.
5. 의도 맞추기가 detached HEAD 에서 끝난다 — 커밋도 stage 도 생기지 않는다 → Task 3 테스트 B2.

---

### Task 1: 컨텍스트 쌓기 진입 — 워크트리 질문

**Files:**
- Create: `plugins/spec-distill/skills/context-build/references/worktree-entry.md`
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md` (진입 단계 3.6 끝, `### 4. 본 절차로` 앞)
- Modify: `plugins/spec-distill/skills/context-build/references/state-file.md` (`### 처음 만들 때` 첫 줄 · `### 원자료 — 판결 뒤` · `### 상태 파일 본문의 절`)
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md` (Step A 4 의 audit §5 옮김 줄 곁)
- Test: `plugins/spec-distill/tests/test_context_worktree_entry.sh` (새 파일, 100755)

**Interfaces:**
- Produces: 펜스 `<!-- context-worktree-check:begin -->` … `<!-- context-worktree-check:end -->` (worktree-entry.md 안). 입력 자리표 `SEED_ABS='<…>'`. stdout 마지막 줄은 `worktree-ask: ASK` 또는 `worktree-ask: SKIP <사유>`.
- Produces: 상태 파일 본문 절 `## 워크트리 대기 줄` — 줄 하나 `- 워크트리 없음 — <거절|EnterWorktree 부재>`. Step A 4 가 audit `## 5. 프로세스 로그` 로 글자 그대로 옮긴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_finish_commit_roadmap.sh` 의 머리(ROOT · assert.sh · `PYTHONDONTWRITEBYTECODE` · mktemp 가드)를 따른다. 펜스는 마커 사이를 awk 로 떠서 `SEED_ABS='…'` 줄을 바꿔 `bash -c` 로 돈다. 임시 레포는 bare origin + `remote set-head origin --auto` 로 기본 브랜치 `main` 을 갖게 한다(`test_request_framing_entry.sh` R8 의 꼴).

| 케이스 | 준비 | 기대 마지막 줄 |
|---|---|---|
| C1 | git 저장소 아닌 임시 폴더 | `worktree-ask: SKIP git 저장소가 아니다` |
| C2 | main 위, SEED_ABS 빈 값 | `worktree-ask: ASK` |
| C3 | `fix/t` 브랜치 위 | `worktree-ask: SKIP 이미 브랜치 fix/t 위다` |
| C4 | detached HEAD (`git checkout -q --detach`) | `worktree-ask: ASK` |
| C5 | main 위, seed + 그 audit(같은 폴더, `.md`→`.audit.md`)의 `## 5. degrade` 아래에 `워크트리 없음 — 거절` | `worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다` |
| C6 | C5 와 같되 그 줄이 `## 1. 원문` 아래에만 | `worktree-ask: ASK` (C5 의 양성 짝) |
| C7 | origin 없는 레포의 main | `worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)` 로 시작 |

seed · audit 파일은 `raw_source.py locate --seed` 가 FOUND 를 내는 자리 · 꼴로 둔다 — 먼저 그 명령을 손으로 돌려 FOUND 를 확인하고 fixture 를 정한다(C5 · C6 의 양성 대조).

글 단언(각각 양성 짝과 함께):
- `SKILL.md` 진입 단계 3.6 에 `references/worktree-entry.md` 를 가리키는 줄이 있다.
- `state-file.md` `### 처음 만들 때` 첫 줄이 「만들기 전에 `worktree-entry.md`」 를 따르라고 한다.
- `worktree-entry.md` 에 `「만들고 시작」` · `「현재 디렉토리에서」` · `EnterWorktree(name=<kebab-topic>)` · `git branch -m <접두><kebab-topic>` · `--purpose context-build` · `## 워크트리 대기 줄` 이 있고, `git switch` · `git checkout -b` 는 없다.
- `worktree-entry.md` 의 복사 문장이 「없거나 내용이 다르면」 복사한다고 한다(Review Focus 1). *(qg 5차 뒤 정정: 다른 파일은 덮지 않고 사용자에게 보인다 — 설계 2차 E)*
- `finishing.md` Step A 4 에 `## 워크트리 대기 줄` 을 audit `## 5. 프로세스 로그` 로 옮긴다는 줄이 있다.

- [ ] **Step 2: 테스트를 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_context_worktree_entry.sh`
Expected: FAIL — 펜스 마커가 없어 C1–C7 과 글 단언이 실패.

- [ ] **Step 3: `worktree-entry.md` 를 쓴다**

절 순서: 언제(설계 「동작 1」 의 판결 표 — RESUME · LEGACY 는 이 파일을 읽지 않는다) → 판정 펜스 → 질문 → 「만들고 시작」 → 「현재 디렉토리에서」 · 도구 없음. 질문 · 접두 펜스 · 로컬 전용 커밋 메모(`LOCAL_ONLY_NOTE`)는 의도 맞추기 `## 워크트리 — 진입 직후` 의 펜스 둘과 질문 꼴을 그대로 옮기고, 질문 글만 설계 「동작 1 · 질문」 대로 바꾼다. `EnterWorktree` 도구가 없으면 펜스를 돌리지 않고 「도구 없음」 갈래로 간다. 판결이 `SKIP <사유>` 면 묻지 않고 진행하고, 사유가 「기본 브랜치를 판정하지 못했다」 일 때만 그 줄을 보인다.

판정 펜스(글자 그대로):

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
SEED_ABS='<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>'
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
[ -n "$top" ] || { echo "worktree-ask: SKIP git 저장소가 아니다"; exit 0; }
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)"; exit 0; }
cur="$(git -C "$top" branch --show-current 2>/dev/null)" || cur=""
[ -z "$cur" ] || [ "$cur" = "$def" ] || { echo "worktree-ask: SKIP 이미 브랜치 ${cur} 위다"; exit 0; }
case "$SEED_ABS" in ""|*"<"*) ;; *)
  rv="$(python3 "$SD/scripts/raw_source.py" locate --seed "$SEED_ABS" --absolute 2>/dev/null)" || rv=""
  case "$rv" in "raw-source: FOUND "*)
    a="${rv#raw-source: FOUND }"
    if awk '/^## /{f=($0 ~ /^## 5\. degrade/)} f' "$a" | grep -qF '워크트리 없음 — 거절'; then echo "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다"; exit 0; fi ;;
  esac ;;
esac
echo "worktree-ask: ASK"
```

실제 펜스는 `plugins/spec-distill/skills/context-build/references/worktree-entry.md` 에 있다.

「만들고 시작」 절차(설계 「동작 1」, 단계마다 단순 명령 하나): `EnterWorktree(name=<kebab-topic>)` → `git branch -m <접두><kebab-topic>` → `python3 "${CLAUDE_PLUGIN_ROOT}"/scripts/workspace.py own --worktree . --purpose context-build`(실패해도 진행) → seed 로 시작했으면 seed 와 그 audit 을 새 워크트리의 같은 상대경로로 복사한다 — 그 자리에 없거나 내용이 다르면 복사한다(push 안 된 커밋 · 커밋 안 된 수정이 새 워크트리에 없다). 복사한 뒤 seed 절대경로는 워크트리 안의 경로로 바꿔 쓰고, 진입 단계 2 의 `seed 원문 대조` 줄을 새 경로로 다시 낸다. *(qg 5차 뒤 정정: 다른 파일은 덮지 않고 사용자에게 보인다 — 설계 2차 E)*

「현재 디렉토리에서」 · 도구 없음: 그대로 진행하고, 상태 파일을 만들 때 본문 `## 워크트리 대기 줄` 절에 `- 워크트리 없음 — <거절|EnterWorktree 부재>` 한 줄을 쓴다. `SKIP` 이면 이 줄을 쓰지 않는다.

- [ ] **Step 4: 들어가는 줄을 단다**

- `SKILL.md` 3.6 끝: 판결이 NEW-SEED · ASK 의 「새로 시작」 · NEW 면 상태 파일을 만들기 직전에 `${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/worktree-entry.md` 를 읽고 따른다는 한 줄(이 파일의 다른 `Read` 줄과 같은 꼴 · 같은 「루트 변수」 안내).
- `state-file.md` `### 처음 만들 때` 맨 앞: 만들기 전에 `worktree-entry.md` 를 따른다 — 워크트리로 들어갔으면 경로 펜스(`state_path.py context-state`)는 워크트리 안에서 돈다.
- `state-file.md` `### 원자료 — 판결 뒤`: `SEED_ABS` 는 워크트리로 옮겼으면 옮긴 경로다.
- `state-file.md` `### 상태 파일 본문의 절` 목록에 `## 워크트리 대기 줄` 불릿 — 누가 쓰고(진입의 워크트리 절차) 어디로 옮기는지(Step A 4 → audit §5).
- `finishing.md` Step A 4 의 「확인 RC<n>」 옮김 줄 바로 뒤: state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮긴다. 없으면 쓰지 않는다.

- [ ] **Step 5: 테스트를 돌려 통과를 본다**

Run: `chmod +x plugins/spec-distill/tests/test_context_worktree_entry.sh && PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_context_worktree_entry.sh`
Expected: 모두 ok, 실패 0.

- [ ] **Step 6: 망가뜨려 보기**

펜스 사본에서 (a) `[ -z "$cur" ] || [ "$cur" = "$def" ] || …` 줄을 지우면 C3 이 RED, (b) awk 의 `^## 5\. degrade` 를 `^## ` 로 바꾸면 C6 이 RED, (c) 거절 `if` 줄을 지우면 C5 가 RED 인 것을 본다. 같은 사본에서 C2 는 GREEN 이어야 한다(사본이 멀쩡하다는 증거). 결과를 커밋 메시지 본문에 한 줄씩 적는다.

- [ ] **Step 7: 커밋**

```bash
git ls-files -s plugins/spec-distill/tests/test_context_worktree_entry.sh   # 커밋 뒤 100755 확인
git add plugins/spec-distill/skills/context-build plugins/spec-distill/tests/test_context_worktree_entry.sh
git commit -m "feat(spec-distill): 컨텍스트 쌓기도 진입 때 워크트리를 묻는다"
```

---

### Task 2: 컨텍스트 쌓기 끝 — 미커밋이면 부르지 않는다

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md` (B-3 「확정하고 이어서 brainstorming」 불릿 · B-4 「AP2 polite-stop 금지」 불릿)
- Test: `plugins/spec-distill/tests/test_end_gates.sh` (AC5 블록, `# AC5 — 「이어서」 는 커밋 펜스 뒤` 부터 `B3_OPT1_WANT` 단언까지)

**Interfaces:**
- Consumes: `context-commit` 펜스의 출력 줄(바꾸지 않는다) — `커밋하지 않았다 — git 저장소가 아니다` · 그 밖의 `커밋하지 않았다` · `커밋이 실패했다` · `brief · audit · 상태 파일을 커밋했다`.

- [ ] **Step 1: 테스트를 새 동작으로 바꾼다**

AC5 블록의 주석을 「미커밋이면 부르지 않는다 — git 저장소가 아닐 때만 부른다(2026-12-15 설계 AC5)」 로 바꾸고:
- 옛 두 `assert_contains`(「멈추지 않는다 — brainstorming 은 작업 트리의 brief 파일만 있으면 시작한다」 · 「«미커밋 — <사유>» 와 손으로 커밋할 파일 목록을 적은 채 부른다」)를 `assert_not_contains` 로 뒤집는다.
- 새 `assert_contains`: `'「커밋하지 않았다 — git 저장소가 아니다」 줄을 냈으면 게이트 뒤 글에 «미커밋 — <사유>» 를 적은 채 부른다'` · `'그 밖에 커밋하지 않았으면(「커밋하지 않았다」 · 「커밋이 실패했다」 줄) 부르지 않고'`.
- `턴을 끝낸다` 개수 기대를 `1` → `2` 로, 메시지를 「미커밋 갈래 · 찾지 못함 · 거부 갈래 두 번」 으로.
- `B3_OPT1_WANT` 를 아래 Step 3 불릿 전문으로 바꾼다.
- AP2 단언 하나 더: B-4 의 AP2 불릿에 `'커밋하지 못해 부르지 않고 턴을 끝내는 B-3 의 갈래는 polite stop 이 아니다'` 가 있다.

- [ ] **Step 2: 테스트를 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_end_gates.sh`
Expected: FAIL — AC5 의 새 단언 · 핀 · AP2 단언.

- [ ] **Step 3: B-3 불릿을 바꾼다**

「확정하고 이어서 brainstorming」 불릿 전문(글자 그대로):

```markdown
- **확정하고 이어서 brainstorming**: 확정 후보를 `status: confirmed`로 반영 → brief 재저장 →
  `check_brief.py gate` 재실행(통과 확인) → 아래 커밋 펜스(`context-commit` — 세 파일) → 같은 턴에 위 다음 단계 줄(둘째 질문에서 제안을 골랐으면 「다른 다음 단계의 줄」)을
  따른다 — 이 세션에서 brief 를 읽고 Skill 도구로 `superpowers:brainstorming`(또는 고른 skill)을 부른 뒤 운반 문장의 지시(`brief-handoff.md` 의 절을 읽고 따른다)를 따른다.
  펜스가 「커밋하지 않았다 — git 저장소가 아니다」 줄을 냈으면 게이트 뒤 글에 «미커밋 — <사유>» 를 적은 채 부른다 — 다음 단계도 커밋할 곳이 없다.
  그 밖에 커밋하지 않았으면(「커밋하지 않았다」 · 「커밋이 실패했다」 줄) 부르지 않고 사유 한 줄 · 손으로 커밋할 파일 목록 · 다음 단계 줄 · 위치를 보이고, 브랜치에서 커밋한 뒤 다음 단계 줄을 입력하라고 알린 뒤 턴을 끝낸다 — 다음 단계는 커밋된 brief 를 받아야 하고, 기본 브랜치 위면 다음 단계가 설계문서를 그 브랜치에 커밋한다.
  Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 한 줄 · 다음 단계 줄 · 위치를 보이고 턴을 끝낸다.
  부르지 않은 채 설명만 하고 끝내면 polite stop 이다.
```

B-4 「AP2 polite-stop 금지」 불릿의 괄호 안 「부르지 않고 설명만 하고 끝내도 polite stop 이다」 바로 뒤에 `커밋하지 못해 부르지 않고 턴을 끝내는 B-3 의 갈래는 polite stop 이 아니다.` 를 넣는다.

- [ ] **Step 4: 테스트를 돌려 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_end_gates.sh && PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_conducting_interview_stage.sh`
Expected: 둘 다 실패 0. 둘째 파일의 B-3 창 낱말(`«미커밋 — <사유>` · `손으로 커밋할 파일 목록` · `부르지 않고 사유 한 줄`)은 새 불릿에도 있어 그대로 통과해야 한다 — 실패하면 불릿 글자를 맞춘다(테스트를 고치지 않는다).

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/tests/test_end_gates.sh
git commit -m "fix(spec-distill): 컨텍스트 쌓기 끝의 「이어서」 는 미커밋이면 부르지 않는다"
```

---

### Task 3: 의도 맞추기 — 브랜치 기준 커밋과 부를지 규칙

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` (`**handoff 직전 커밋**` 문단과 펜스 · 그 뒤 「워크트리가 아니면」 문단 · `**제안이 없으면 — 이어 가는 게이트**` 문단 · `**다른 다음 단계(둘째 질문)**` 문단)
- Test: `plugins/spec-distill/tests/test_request_framing_entry.sh` (`# 경로 지정 커밋` 블록부터 R8 블록 앞까지)

**Interfaces:**
- Consumes: 펜스 입력 환경 변수 `SD` · `AUDIT` · `SEED`(지금과 같다), 커밋 메시지 리터럴 `docs(intent): <topic> intent seed + audit`(지금과 같다).
- Produces: 멈출 때 stderr `[spec-distill] 미커밋 — <사유>` 와 rc 1(지금 꼴 유지).

- [ ] **Step 1: 테스트를 새 동작으로 바꾼다**

기존 AC12 「경로 지정 커밋」 임시 레포에 bare origin 을 붙이고 `remote set-head origin --auto` 한 뒤 `git checkout -q -b fix/t` 에서 펜스를 돌리게 바꾼다(기존 두 단언 — seed · audit 둘만 커밋 · stage 된 other.txt 유지 — 는 그대로). 새 케이스(각각 HEAD 불변 · stage 없음을 함께 본다):

| 케이스 | 준비 | 기대 |
|---|---|---|
| B1 | 기본 브랜치 main 위 | rc 1 · stderr 에 `미커밋 — 기본 브랜치(main)에 있다` · HEAD 그대로 |
| B2 | detached HEAD | rc 1 · `미커밋 — 브랜치 위가 아니다(detached HEAD)` · HEAD 그대로 |
| B3 | 의도 맞추기 워크트리가 아닌 평범한 checkout 의 `fix/t` | 커밋됨(위 바꾼 AC12 가 이 케이스다 — 이름에 B3 를 단다) |
| B4 | origin 없는 레포의 `fix/t` | rc 1 · `미커밋 — 기본 브랜치를 판정하지 못했다` |
| B5 | git 저장소 아닌 폴더 | rc 1 · `미커밋 — git 저장소가 아니다` |

글 단언:
- 게이트 절에 `워크트리 안이면 「이어서」` 와 `«미커밋 — 현재 디렉토리»` 가 없다(양성 짝: `「이어서」 나 「/new 후」 를 고른 직후 handoff 직전` 정규식 단언은 지금처럼 통과).
- `**제안이 없으면**` 문단에 `워크트리가 아니어서` 가 없다.
- `**다른 다음 단계(둘째 질문)**` 문단에 `미커밋이면 컨텍스트 쌓기가 아닌 단계는 git 저장소가 아닐 때만 부른다` 가 있다.

- [ ] **Step 2: 테스트를 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_request_framing_entry.sh`
Expected: FAIL — B1 · B2 · B4 · B5 와 글 단언.

- [ ] **Step 3: 커밋 펜스와 문단을 바꾼다**

펜스(글자 그대로 — `git add` · `git commit` 두 줄은 지금과 같다):

```bash
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
[ -n "$top" ] || { echo "[spec-distill] 미커밋 — git 저장소가 아니다" >&2; exit 1; }
python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$AUDIT" || { echo "[spec-distill] 미커밋 — 위 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$SEED" || { echo "[spec-distill] 미커밋 — 위 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" && [ -n "$def" ] || { echo "[spec-distill] 미커밋 — 기본 브랜치를 판정하지 못했다(위 사유)" >&2; exit 1; }
cur="$(git branch --show-current 2>/dev/null)" || cur=""
[ -n "$cur" ] || { echo "[spec-distill] 미커밋 — 브랜치 위가 아니다(detached HEAD)" >&2; exit 1; }
[ "$cur" != "$def" ] || { echo "[spec-distill] 미커밋 — 기본 브랜치(${def})에 있다" >&2; exit 1; }
git add -- "$AUDIT" "$SEED"
git commit -q --only -m 'docs(intent): <topic> intent seed + audit' -- "$AUDIT" "$SEED"
```

실제 펜스는 `plugins/spec-distill/skills/intent-sync/SKILL.md` 에 있다.

문단(설계 「동작 3 · 4」):
- `**handoff 직전 커밋**` 문단: 「워크트리 안이면」 을 지우고, 「이어서」 나 「/new 후」 를 고른 직후 넘기기 직전에 커밋을 한 번 한다 — 의도 맞추기 워크트리든 평범한 checkout 이든 기본 브랜치 · detached 가 아닌 브랜치 위면 커밋한다. 「단순 명령 넷」 · 「앞 두 판정」 을 펜스에 맞게 고친다(판정이 멈추면 사유를 보이고 git 두 줄을 돌리지 않는다).
- 「워크트리가 아니면(거절·부재·스위치) …」 문단: 첫 문장을 지우고 위치 공시 문장(「/new 후」 의 안내에 위치를 낸다 — 정본 규칙 7)만 남긴다.
- `**제안이 없으면**` 문단: `커밋 판정이 멈추거나 워크트리가 아니어서 커밋하지 못했어도` → `커밋 판정이 멈춰 커밋하지 못했어도`. 괄호 근거(「컨텍스트 쌓기는 seed 파일만 있으면 시작한다」) 뒤에 「— 컨텍스트 쌓기 커밋 펜스가 seed 를 함께 커밋한다. 이 예외는 컨텍스트 쌓기에만 선다」 를 잇는다.
- `**다른 다음 단계(둘째 질문)**` 문단의 「「이어서」 를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계를 부른다」 바로 뒤: `미커밋이면 컨텍스트 쌓기가 아닌 단계는 git 저장소가 아닐 때만 부른다 — 그 밖이면 부르지 않고 사유 한 줄 · 손으로 커밋할 파일 목록 · 다음 단계 줄 · 위치를 보이고, 브랜치에서 커밋한 뒤 다음 단계 줄을 입력하라고 알린 뒤 턴을 끝낸다(polite stop 이 아니다).`

- [ ] **Step 4: 테스트를 돌려 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_request_framing_entry.sh`
Expected: 실패 0.

- [ ] **Step 5: 망가뜨려 보기**

펜스 사본에서 `[ "$cur" != "$def" ] || …` 줄을 지우면 B1 이 RED(커밋이 생김), `[ -n "$cur" ] || …` 줄을 지우면 B2 가 RED 인 것을 본다. 같은 사본에서 B3 은 GREEN. 결과를 커밋 메시지 본문에 적는다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_request_framing_entry.sh
git commit -m "fix(spec-distill): 의도 맞추기 커밋을 브랜치 기준으로 판정하고 미커밋 넘김을 좁힌다"
```

---

### Task 4: 판 올림 · CHANGELOG

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` (`"version": "12.18.2"` → `"12.19.0"`)
- Modify: `plugins/spec-distill/CHANGELOG.md` (맨 위에 `## [12.19.0] — <머지 날짜>`)

- [ ] **Step 1: 판을 올리고 CHANGELOG 를 쓴다**

`### Changed` 아래 불릿 셋 — 컨텍스트 쌓기 진입의 워크트리 질문(언제 묻지 않는지 포함) · 끝의 「이어서」 가 미커밋이면 멈춤(git 저장소 아님만 부름, 2026-12-03 설계의 AC5 를 대신함) · 의도 맞추기 커밋이 브랜치 기준(기능 브랜치의 평범한 checkout 에서도 커밋, 기본 브랜치 · detached 는 커밋하지 않음)과 미커밋 넘김 규칙. 이슈 #401 을 적는다. 호출 이름은 그대로라는 한 줄을 머리에 둔다(앞 항목들의 꼴).

- [ ] **Step 2: 판 · CHANGELOG 락을 돈다**

Run: `git grep -l "CHANGELOG\|plugin.json" -- 'plugins/spec-distill/tests/*.sh' 'shared/tests/*' | head` 로 판 · CHANGELOG 를 읽는 테스트를 찾아 그것만 돈다.
Expected: 실패 0.

- [ ] **Step 3: 커밋**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 12.19.0 — 기본 브랜치에서의 넘김 (#401)"
```
