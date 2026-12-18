# 로드맵의 아직 모르는 부분 (#424) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 로드맵 잡기 · 지휘 걸음 3 · 머지 뒤 · 컨텍스트 쌓기에 지침 문단을 더한다. 그러면 막힌 일과 질문으로 못 적는 미정을 미리 쪼개지 않고, 앞이 풀릴 때 재분해로 올리게 된다.

**Architecture:** 코드는 바꾸지 않는다. 지침 문서 다섯 파일에 문단을 더하고, 막힘 줄이 지금의 생성기(표 → 블록 → 다시 표)를 깨지 않음을 테스트 하나로 잠근다. spec-distill 판을 minor 로 올린다.

**Tech Stack:** Markdown 지침 문서, Python `unittest`(`plugins/spec-distill/tests/test_roadmap_render.py`).

**Spec:** `docs/superpowers/specs/2026-12-09-roadmap-unsettled-design.md`

## Global Constraints

- 코드 · 템플릿은 바꾸지 않는다. `git diff --stat origin/main -- plugins/spec-distill/scripts plugins/spec-distill/templates` 가 비어 있어야 한다(AC8).
- 막힘 줄 글자: `막힘 — <무엇> 이 나올 때까지 시작하지 않는다`. 범위 「안 한다」 갈래 첫머리에 둔다.
- 미정 줄 글자: `미정 — <무엇>` 으로 시작한다.
- 조사 에픽 줄 글자: `끝나면 <무엇> 을 다음 에픽으로 올린다`. 범위 「한다」 갈래 끝에 둔다.
- 막힌 에픽의 경로 예약은 「없음」 이다.
- 이 줄들은 사람과 지휘 모델이 읽는 글이다. 스크립트가 파싱하게 만들지 않는다(Anti-goal).
- 판: spec-distill `12.9.1` → `12.10.0`. (실행 때 Ruling: 기본 브랜치가 이미 12.10.0 이라 합친 뒤 `12.11.0`.) CHANGELOG 에 적는다.
- 레포 문서는 한국어로 쓴다. 커밋은 `<type>(<scope>): <한국어 설명>` 꼴이고, 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` 를 붙인다.
- 테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다(한글 awk 락이 깨진다).

## Review Focus

1. 「안 한다」 갈래에 막힘 줄과 다른 항목이 함께 있는 경우(`막힘 — … · 미정 — … · 다른 것`). 렌더하면 한 하위 항목 줄로 나오고, 다시 읽으면 칸이 그대로 돌아와야 한다. 이 경우는 Task 1 테스트가 맡는다.
2. team 형식 로드맵. `team_files.SCOPE_RE` 가 막힘 줄이 든 범위를 「한다 / 안 한다」 꼴로 받아야 한다. 이 경우도 Task 1 테스트가 맡는다.
3. 상태 화면은 막힌 에픽을 「준비」로 보인다. 지휘 걸음 3 과 손 절차 2 가 둘 다 건너뛰어야 한다. 문면은 Task 3 의 grep 으로 확인한다.
4. 다른 로드맵의 산출물이 생겼는데 막힘 줄을 지우는 재분해 PR 이 아직 열려 있는 경우. 걸음 3 과 걸음 6 이 같은 PR 을 다시 열지 않아야 한다. 문면은 Task 3 · Task 4 의 grep 으로 확인한다.
5. 남은 에픽이 모두 막힌 경우. 기다리는 것을 보이고 멈춰야 한다. 문면은 Task 3 의 grep 으로 확인한다.

## 설계의 「계획에 넘김」 표 반영

설계문서 `### Deferred to plan` 의 참고 여섯 건을 아래처럼 반영한다.

| 참고 | 반영 자리 |
|---|---|
| 손 절차 2 에 막힘 건너뛰기가 없다(ed9bd740) | Task 3 — `conducting-manual.md` 2 에 한 문장 |
| 제약 절의 생성기 전제가 틀렸다(45aa453b) | Task 6 — 설계문서 Constraints 첫 줄을 바로잡는다 |
| 뒤 에픽에 둔 미정을 아무도 안 읽는다(ec6c2c80) | Task 4 — 재평가가 「머지된 에픽을 의존 칸에 둔 남은 에픽」 의 미정 줄도 읽는다 |
| 잰 값의 경로 · 앵커가 비었다(63f51a31) | Task 5 — 경로는 돌린 파일, 앵커는 돌린 자리, 확인은 다시 돌리기 |
| 「차례 표」 는 없는 이름이다(b9dcbcad) | Task 3 — 기계 상태 `## 작업` 의 그 에픽 줄 |
| 생성기 테스트가 rc 만 본다(2e6610eb) | Task 1 — 렌더된 하위 항목 줄과 되읽기를 단언하고, 변이로 빨개지는지 본다 |

---

### Task 1: 막힘 줄이 생성기를 지나는지 잠그기 (AC9)

**Files:**
- Modify: `plugins/spec-distill/tests/test_roadmap_render.py` — `FormatV2` 클래스 뒤에 새 클래스 `BlockedScope` 를 둔다

**Interfaces:**
- Consumes: `R.parse_table(text)` · `R.render_block(row)` · `R.extract_rows(text, read_bundle)` · `R.team_files.SCOPE_RE` (모두 있는 것)
- Produces: 없음

- [ ] **Step 1: 테스트를 쓴다**

`TABLE` 픽스처와 같은 머리 줄(열한 칸)로 표 하나를 만든다. 행은 하나이고 범위 칸은 다음과 같다.
`한다 결과 반영 / 안 한다 막힘 — E4 조사 결과가 나올 때까지 시작하지 않는다 · 미정 — 캐시 정책`
종류는 「묶음」, 경로 예약은 「없음」, 배정 번호는 `C4` 다. 테스트 셋:

```python
class BlockedScope(unittest.TestCase):
    """#424 AC9 — 막힘 · 미정 줄이 든 범위가 표 → 블록 → 표를 그대로 지난다."""
    SCOPE = "한다 결과 반영 / 안 한다 막힘 — E4 조사 결과가 나올 때까지 시작하지 않는다 · 미정 — 캐시 정책"

    def test_blocked_scope_renders_as_dont_sub_item(self):
        row = R.parse_table(<위 표>)[0]
        self.assertEqual(row.scope, self.SCOPE)
        self.assertIn("  - 안 한다: 막힘 — E4 조사 결과가 나올 때까지 시작하지 않는다 · 미정 — 캐시 정책\n",
                      R.render_block(row))

    def test_blocked_scope_round_trips(self):
        row = R.parse_table(<위 표>)[0]
        # FormatV2.test_block_round_trip_through_parser 와 같은 로드맵 머리 · 묶음 람다로 감싼다
        self.assertEqual(R.extract_rows(<로드맵 글>, <묶음 람다>), [row])

    def test_team_scope_regex_accepts_blocked_scope(self):
        self.assertIsNotNone(R.team_files.SCOPE_RE.fullmatch(self.SCOPE))
```

- [ ] **Step 2: 돌려서 통과하는지 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_roadmap_render.py -k BlockedScope -v`
Expected: 셋 다 PASS. 코드를 바꾸지 않으므로 처음부터 통과해야 하는 락이다.

- [ ] **Step 3: 커밋한다(변이 전에)**

```bash
git add plugins/spec-distill/tests/test_roadmap_render.py
git commit -m "test(spec-distill): 막힘 줄이 든 범위가 생성기를 그대로 지나는지 잠근다"
```

- [ ] **Step 4: 변이로 이빨을 확인한다**

`SCOPE` 와 표 칸을 `막힘 — E4 조사 결과가 나올 때까지 시작하지 않는다 한다 결과 반영 / 안 한다 미정 — 캐시 정책` 로 바꾼다. 막힘 줄을 「한다」 앞으로 옮겨 꼴을 깨는 변이다. Step 2 명령을 다시 돌린다.
Expected: `test_blocked_scope_renders_as_dont_sub_item` 과 `test_team_scope_regex_accepts_blocked_scope` 가 FAIL 한다. 꼴이 깨진 범위는 `- 범위: <원문>` 한 줄로 나오기 때문이다.
그다음 `git checkout HEAD -- plugins/spec-distill/tests/test_roadmap_render.py` 로 되돌리고, `git diff HEAD` 가 비었는지 확인한다.

---

### Task 2: 로드맵 잡기에 미정을 가르는 지침 (AC1 · AC2 · AC3)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` — `## 2.` 의 81줄과 `## 3.` 의 「범위는 …」 불릿(97줄) 바로 아래

**Interfaces:** 없음 (Task 3 · 4 가 같은 줄 글자 `막힘 —` · `미정 —` · `끝나면 … 을 다음 에픽으로 올린다` 를 읽는다)

- [ ] **Step 1: 81줄에 예외를 더한다**

「에픽마다 고칠 자리를 코드에서 열어 확인하고, 경로 예약에 그 근거를 함께 적는다.」 뒤에 이 문장을 넣는다.
`막힌 에픽(\`## 3.\` 의 「아직 모르는 일」)은 고칠 자리를 열지 않고 경로 예약을 「없음」으로 둔다.`

- [ ] **Step 2: 97줄 아래에 불릿 하나를 더한다(3칸 들여쓰기, 하위는 5칸)**

```markdown
   - 아직 모르는 일 — 결과물의 미정마다 「그 질문을 지금 적을 수 있는가」를 본다. 기본은 지금처럼 다 자르는 것이고, 실제로 막힌 일에만 아래를 쓴다.
     - 적을 수 있지만 막힌 일은 에픽으로 둔다. 범위의 「안 한다」 갈래 첫머리에 `막힘 — <무엇> 이 나올 때까지 시작하지 않는다` 를 적고 경로 예약은 「없음」이다. 막는 것이 이 로드맵의 다른 에픽이면 그 에픽을 의존 칸에도 적는다 — 상태 계산이 「대기」로 둔다. 다른 로드맵의 아직 없는 산출물이면 의존 칸에 적을 수 없으니 막힘 줄만으로 둔다.
     - 질문으로 적을 수 없는 미정은 에픽으로 쪼개지 않는다. 막는 앞 에픽이나 그 결과에 기대는 가장 가까운 에픽의 「안 한다」 갈래에 `미정 — <무엇>` 으로 시작하는 한 줄로 두고, 그 미정의 열린 질문 번호도 그 에픽에 배정한다. 로드맵 결정 기록에는 적지 않는다.
     - 조사 에픽의 결과로 새 에픽이 생길 때만 범위 「한다」 갈래 끝에 `끝나면 <무엇> 을 다음 에픽으로 올린다` 를 적는다. 그 결과에 기대는 에픽이 이미 막힘 줄을 달았으면 겹쳐 쓰지 않는다 — 같은 일로 재분해가 두 번 열리지 않게.
     - 이 줄들은 사람과 지휘 모델이 읽는 글이고 스크립트는 읽지 않는다. 막힌 에픽과 「없음」 경로 예약은 표에 드러나므로 `## 4.` 의 승인에서 사용자가 그대로 본다 — 따로 묻지 않는다.
```

- [ ] **Step 3: 문면을 확인한다**

Run: `grep -c "그 질문을 지금 적을 수 있는가\|이 나올 때까지 시작하지 않는다\|미정 — <무엇>\|끝나면 <무엇> 을 다음 에픽으로 올린다\|고칠 자리를 열지 않고" plugins/spec-distill/skills/roadmap-draft/SKILL.md`
Expected: `5` 이상.

- [ ] **Step 4: 이 파일을 읽는 락을 돌린다**

Run: `for t in $(grep -lE "roadmap-draft/SKILL" plugins/spec-distill/tests/*.sh); do bash "$t" >/dev/null 2>&1 || echo "FAIL $t"; done; for t in $(grep -lE "roadmap-draft/SKILL" plugins/spec-distill/tests/*.py); do python3 -m unittest "$t" >/dev/null 2>&1 || echo "FAIL $t"; done`
Expected: `FAIL` 줄이 없다. 있으면 그 락이 겨누는 규칙(줄 길이 · 옛 토큰 · 낱말 수 · 중복)에 맞게 문면을 고친다. 락을 느슨하게 하지 않는다.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/skills/roadmap-draft/SKILL.md
git commit -m "feat(spec-distill): 로드맵 잡기가 막힌 일과 적을 수 없는 미정을 가른다"
```

---

### Task 3: 지휘 걸음 3 과 손 절차 2 가 막힌 에픽을 건너뛴다 (AC4 · AC4b · AC5)

**Files:**
- Modify: `plugins/spec-distill/references/conducting-step-3.md` — 「- 기본값: …」 줄 바로 아래에 새 불릿을 두고, 「병렬 질문:」 하위 불릿의 첫 문장을 고친다
- Modify: `plugins/spec-distill/references/conducting-manual.md:11` — 2 「에픽과 브랜치」

**Interfaces:**
- Consumes: Task 2 의 줄 글자 `막힘 —`
- Produces: 불릿 이름 「막힌 에픽」. 손 절차 2 가 「지휘 순환 걸음 3 의 「막힌 에픽」」 으로 가리킨다

- [ ] **Step 1: 걸음 3 에 「막힌 에픽」 불릿을 더한다(「- 기본값:」 줄 다음)**

```markdown
- 막힌 에픽: 범위의 「안 한다」 갈래에 `막힘 —` 이 있는 에픽은 상태 계산이 「준비」로 세어도 설계를 시작하지 않고, 아래 「병렬 질문」 의 짝으로도 고르지 않는다. 건너뛸 때는 기계 상태 `## 작업` 의 그 에픽 줄을 「막힘 — <무엇>」 으로 두고 사용자에게 한 줄로 알린다. 막힘 줄의 <무엇> 이 다른 로드맵의 산출물이면 건너뛸 때마다 그것이 기본 브랜치에 생겼는지 본다. 생겼으면 그 에픽을 재분해 절차(`redecompose.md`)로 보내 막힘 줄을 지우고 경로 예약을 채운다 — 그 에픽의 로드맵 수정 PR 이 이미 열려 있으면(걸음 6 이 먼저 보냈어도) 다시 보내지 않고 알리는 줄에 그 PR 을 적는다. 로드맵 안의 막힘은 의존 칸이 맡으므로 이 확인을 하지 않는다. 진행 중인 에픽이 없고 남은 에픽이 모두 막혔으며 풀린 것도 없으면, 에픽마다 무엇을 기다리는지 한 줄씩 보이고 지휘를 멈춘다 — 지휘자를 다시 부르면 걸음 1 부터 다시 계산해 잇는다. 그 밖에는 막힘이 풀렸는지 이 걸음이 판단하지 않는다 — 줄이 남아 있는 한 건너뛴다.
```

- [ ] **Step 2: 「병렬 질문:」 첫 문장에 거르기를 넣는다**

`지금 승인하는 에픽(A)을 짝으로 가진 준비 에픽(B…)이 있으면` 을 아래로 바꾼다.
`지금 승인하는 에픽(A)을 짝으로 가진 준비 에픽(B…)이 있으면(범위에 \`막힘 —\` 이 있는 에픽은 B 와 아래 진행 중 에픽 후보에서 뺀다 — 남는 짝이 없으면 이 질문을 붙이지 않는다)`

- [ ] **Step 3: 손 절차 2 에 한 문장을 더한다**

`2. **에픽과 브랜치.** 준비 단계 에픽을 고른다.` 뒤에 이 문장을 넣는다.
`범위의 「안 한다」 갈래에 \`막힘 —\` 이 있는 에픽은 「준비」여도 고르지 않는다 — 건너뛴 이유 · 다른 로드맵 산출물 확인 · 모두 막혔을 때 멈춤은 지휘 순환 걸음 3 의 「막힌 에픽」 대로 한다.`

- [ ] **Step 4: 문면을 확인한다**

Run: `grep -c "막힌 에픽\|막힘 —" plugins/spec-distill/references/conducting-step-3.md; grep -c "막힘 —" plugins/spec-distill/references/conducting-manual.md`
Expected: 첫 수는 `2` 이상(새 불릿 · 병렬 질문 줄), 둘째 수는 `1` 이상.

- [ ] **Step 5: 이 두 파일을 읽는 락을 돌린다**

Task 2 Step 4 의 명령에서 grep 대상을 `conducting-step-3|conducting-manual` 로 바꿔 돌린다.
Expected: `FAIL` 줄이 없다(대응은 Task 2 Step 4 와 같다).

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/references/conducting-manual.md
git commit -m "feat(spec-distill): 지휘자가 막힌 에픽을 건너뛰고 병렬 짝에서 뺀다"
```

---

### Task 4: 머지 뒤 재평가가 졸업 · 풀린 막힘 · 미정을 재분해로 다룬다 (AC6)

**Files:**
- Modify: `plugins/spec-distill/references/conducting-step-6.md` — 「- 기본값:」 줄의 「남은 에픽을 재평가하고, … 로드맵 수정 PR 을 연다.」 뒤
- Modify: `plugins/spec-distill/references/conducting-manual.md:16` — 6 「머지 뒤」 의 「… 로드맵 수정 PR 을 올린다.」 뒤

**Interfaces:**
- Consumes: Task 2 의 줄 글자 셋. Task 3 의 「막힌 에픽」 불릿(같은 PR 을 두 번 열지 않음)

- [ ] **Step 1: 두 자리에 같은 뜻의 문장을 넣는다**

걸음 6 에 넣을 글이다.
```markdown
재평가 때 셋을 함께 본다 — 머지된 에픽이 조사 에픽이고 범위에 「끝나면 … 을 다음 에픽으로 올린다」 줄이 있으면 그 결과로 다음 에픽을 올리고, 남은 에픽의 「막힘 — <무엇>」 이 이 머지나 다른 로드맵의 산출물로 풀렸으면 그 막힘 줄을 지우고 경로 예약을 채우고, 머지된 에픽과 그 에픽을 의존 칸에 둔 남은 에픽의 `미정 — …` 줄이 이제 질문으로 적힐 만해졌으면 에픽으로 올린다. 셋 다 재분해 절차로 하고, 그 에픽의 로드맵 수정 PR 이 이미 열려 있으면(걸음 3 이 먼저 보냈어도) 다시 열지 않는다.
```
손 절차 6 에는 같은 글을 넣되 「걸음 3」 을 「지휘 순환 걸음 3」 으로 쓴다.

- [ ] **Step 2: 두 문서가 같은 뜻인지 확인한다**

Run: `grep -c "끝나면 … 을 다음 에픽으로 올린다" plugins/spec-distill/references/conducting-step-6.md plugins/spec-distill/references/conducting-manual.md; grep -c "의존 칸에 둔 남은 에픽" plugins/spec-distill/references/conducting-step-6.md plugins/spec-distill/references/conducting-manual.md`
Expected: 네 수가 모두 `1`.

- [ ] **Step 3: 이 두 파일을 읽는 락을 돌린다**

Task 2 Step 4 의 명령에서 grep 대상을 `conducting-step-6|conducting-manual` 로 바꿔 돌린다.
Expected: `FAIL` 줄이 없다.

- [ ] **Step 4: 커밋한다**

```bash
git add plugins/spec-distill/references/conducting-step-6.md plugins/spec-distill/references/conducting-manual.md
git commit -m "feat(spec-distill): 머지 뒤 재평가가 졸업 · 풀린 막힘 · 미정을 재분해로 올린다"
```

---

### Task 5: 컨텍스트 쌓기가 돌려 봐야 아는 사실을 잰다 (AC7)

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md` — `## 3-path routing` 의 「매 라운드의 «지금 이해»·«질문» 에 어떤 path 인지 명시하십시오 — …」 문단(260줄 근처) 바로 아래, 「**`repo-researcher` dispatch**」 문단 앞

**Interfaces:** 없음

- [ ] **Step 1: 문단 하나를 더한다**

```markdown
**돌려 봐야 아는 사실.** 결정에 닿는 사실 가운데 코드를 읽어서는 알 수 없고 돌려 봐야만 아는 것(실행 시간 · 출력 크기 · 실제 동작 · 판 차이)은 추측하거나 사용자에게 묻지 않는다 — brief 를 쓰기 전에 실제로 돌려 재고, 잰 결과를 레포 주장(`RC<n>`)으로 싣는다. 그 주장의 경로는 돌린 파일, 앵커는 돌린 자리(함수 · 명령 이름)이고, 주장에는 돌린 명령과 잰 값을 함께 적는다 — V1 의 ③ 은 구현을 읽는 대신 같은 명령을 다시 돌려 같은 값이 나오는지로 확인한다. 누가 재는지는 정하지 않는다 — 본체가 재도 되고 도구가 있는 조사 agent 가 재도 된다. 비용 · 권한 때문에 잴 수 없으면 그 사실을 열린 질문으로 남기고 이유를 적는다.
```

- [ ] **Step 2: 문면을 확인한다**

Run: `grep -c "돌려 봐야 아는 사실\|누가 재는지는 정하지 않는다" plugins/spec-distill/skills/context-build/SKILL.md`
Expected: `2` 이상.

- [ ] **Step 3: 이 파일을 읽는 락을 돌린다**

Task 2 Step 4 의 명령에서 grep 대상을 `context-build/SKILL` 로 바꿔 돌린다. 읽기 예산 · 낱말 수 락(`test_stage_read_budget.sh` · `test_stage_words.sh` 등)이 이 파일을 잴 수 있다.
Expected: `FAIL` 줄이 없다. 예산을 넘으면 문단을 줄인다. 예산 숫자는 올리지 않는다.

- [ ] **Step 4: 커밋한다**

```bash
git add plugins/spec-distill/skills/context-build/SKILL.md
git commit -m "feat(spec-distill): 컨텍스트 쌓기가 돌려 봐야 아는 사실을 brief 전에 잰다"
```

---

### Task 6: 판 올림 · CHANGELOG · 설계문서 바로잡기 (AC8 · AC10 일부)

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json:4` — `"version": "12.10.0"`
- Modify: `plugins/spec-distill/CHANGELOG.md` — 맨 위에 `## [12.10.0] — 2026-12-09`
- Modify: `docs/superpowers/specs/2026-12-09-roadmap-unsettled-design.md` — Constraints 첫 줄 · Files to Modify 의 3번 자리 줄 · Verification Plan 의 AC9 줄

- [ ] **Step 1: 판을 박은 락이 있는지 찾는다**

Run: `grep -rn "12\.9\.1" plugins/spec-distill .claude-plugin --include=*.json --include=*.py --include=*.sh --include=*.md | grep -v CHANGELOG`
Expected: `plugin.json` 한 줄. 다른 자리가 나오면 레포 규칙(minor 불변식만 핀하고 patch 는 핀하지 않는다)에 맞게 고친다.

- [ ] **Step 2: 판을 올리고 CHANGELOG 를 적는다**

`### Added` 아래 네 줄을 적는다(각 줄 끝 괄호에 파일).
1. 로드맵 잡기의 잣대 · 막힘 줄 · 미정 줄 · 「끝나면」 줄(#424, `skills/roadmap-draft/SKILL.md`)
2. 지휘 걸음 3 · 손 절차 2 의 막힌 에픽 건너뛰기 · 병렬 짝 거르기 · 모두 막혔을 때 멈춤(`references/conducting-step-3.md` · `conducting-manual.md`)
3. 머지 뒤 재평가의 졸업 · 풀린 막힘 · 미정(`references/conducting-step-6.md` · `conducting-manual.md`)
4. 컨텍스트 쌓기의 「돌려 봐야 아는 사실」(`skills/context-build/SKILL.md`)

- [ ] **Step 3: 설계문서를 실제에 맞게 바로잡는다**

- Constraints 첫 줄을 아래로 바꾼다.
  「생성기는 범위 칸이 `한다 … / 안 한다 …` 꼴이면 하위 항목 둘(`한다:` · `안 한다:`)로 쓰고, 아니면 한 줄 그대로 쓴다(`roadmap_render.py` `scope_lines`). 다시 표로 읽을 때(`scope_text`)와 옛 로드맵 옮기기는 하위 항목 꼴을 요구한다. 막힘 줄은 「안 한다」 항목 안의 글이라 하위 항목 꼴을 지킨다(D11).」
- Files to Modify 의 3번 자리 줄 끝에 「· 손 절차 2(막힌 에픽 건너뛰기 — AC4)」 를 더한다.
- Verification Plan 의 AC9 줄을 아래로 바꾼다.
  「AC9: `test_roadmap_render.py` 의 `BlockedScope` 가 렌더된 `  - 안 한다: 막힘 — …` 하위 항목 줄과 되읽기를 단언한다. 막힘 줄을 「한다」 앞으로 옮긴 변이에서 빨개진다.」

- [ ] **Step 4: 코드 · 템플릿을 건드리지 않았는지 본다(AC8)**

Run: `git diff --stat origin/main -- plugins/spec-distill/scripts plugins/spec-distill/templates`
Expected: 출력 없음.

- [ ] **Step 5: CHANGELOG · 판 락을 돌린다**

Run: `for t in $(grep -lE "CHANGELOG|plugin\.json" plugins/spec-distill/tests/*.sh tests/*.sh 2>/dev/null); do bash "$t" >/dev/null 2>&1 || echo "FAIL $t"; done`
Expected: `FAIL` 줄이 없다.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/superpowers/specs/2026-12-09-roadmap-unsettled-design.md
git commit -m "chore(spec-distill): 12.10.0 으로 올리고 설계문서의 생성기 전제를 바로잡는다"
```

---

### Task 7: 마무리 — 전체 리뷰 · 보고 대조 · 스위트 · PR (AC10 · AC11)

1. **전체 리뷰.** 브랜치 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC1–AC11 · AC4b 를 싣는다.
   - 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다.
   - 그 보고는 git 이 추적하지 않는 파일에 적는다. 자리는 `.superpowers/sdd/ac-report.md`.
   - 리뷰는 설계문서 `## 있는 것 검토` 가 고른 장치를 실제로 썼는지도 본다. 경로 예약 「없음」 · 조사 에픽 · 재분해 절차 · 배정 검사를 다시 만들지 않았는지 묻는다.
2. **미룸 정리.** 미룸 · 빠짐과 리뷰 후속은 설계문서 `## 미룸` 표에 올린다.
3. **보고 대조.** `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.9.1/scripts/check_bundle_coverage.py --impl <설계문서 절대경로> .superpowers/sdd/ac-report.md` 를 돌리고, 나온 경고를 사용자에게 보인다.
4. **qg 와 스위트.** qg 를 먼저 돌린다(레포 `qg-review.md`). 그다음 레포 전체 스위트를 기준 브랜치와 한 번 대조한다(AC10). worktree 에서만 나는 기존 실패(TestCrossResolverAdvisory)는 새 실패로 치지 않는다.
5. **PR.** 본문은 한국어로 쓴다. `Closes #424` 와 마지막 줄 `🤖 Generated with [Claude Code](https://claude.com/claude-code)` 를 넣는다(AC11).
