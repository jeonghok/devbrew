# 원칙이 내려가고 올라가는 길 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** team 형식에서 레포 원칙이 HANDBOOK 한 자리에 모이고, 일꾼 · 아래 agent · 도는 일꾼에게 내려가며, 팀 규칙이 HANDBOOK 으로 올라가는 길을 지시 글과 틀 몇 줄로 연다.

**Architecture:** 새 스크립트는 없다. 있는 길(시작 묶음 · 「묶음 낡음」 · `team_rules.py candidates` · `rules-branch` · 리더 메시지)을 부르는 지시 글을 더하고, HANDBOOK 틀 머리말에 운영 줄 둘을 더하며, devbrew 의 CLAUDE.md 원칙을 HANDBOOK 규칙 줄로 옮긴다. PR 은 둘이다 — 부분 A(E4 머지 뒤) · 부분 B(E5 머지 뒤, AC2 · AC3).

**Tech Stack:** 마크다운 지시 글 · Python unittest · bash 테스트(`shared/tests/assert.sh`) · 팀 레포 픽스처(`plugins/spec-distill/tests/fixtures/team_repo.sh`).

**Spec:** `docs/superpowers/specs/2026-12-19-principles-flow-design.md`

## 설계 대조 메모 (계획을 쓰며 정한 것 · 보고)

- **AC11 은 아직 못 했다.** 계획을 쓴 2026-12-19 에 E4 는 머지 전이다(E4 계획 3 진행 중). 그래서 §7 의 확인은 Task 0 이 한다. 어긋나면 그 자리에서 멈추고 사용자에게 묻는다. → 2026-12-24 에 Task 0 이 넷을 확인했다. 어긋남은 없었다.
- **E4 리더가 락은 머리말만 견준다고 답했다(2026-12-21).** 그 락은 E4 계획 4(E4 의 마지막 PR)에 머리말만 견주는 꼴로 들어간다. 그래서 E4 「머지됨」 은 계획 4 까지 머지된 뒤다. Task 0 Step 3 의 1 은 여전히 실제 꼴을 확인한다 — 「머리말」 이면 Task 6 Step 5 는 건너뛴다.
- **§7 · AC11 의 「셋」 은 넷이다.** §7 본문 목록이 넷(락 · 걸음 6 · 7 안내 · 보내는 글 낱말 · 결과 대조 거절)이라 Task 0 은 넷을 본다.
- **승격 머지 뒤 사본 맞추기는 상태에 따라 갈린다.** AC5 셋째 줄(`rules-drop`)과 아홉째 줄(`rules-reset` 뒤 `rules-add`)이 부딪힌다. `leader_seat._rules_state` 로 읽으면 — 올린 줄이 사본에만 있던 새 줄이면 머지 뒤 판정은 「올릴 것」 이고 `rules-drop` 하나로 사본이 기본 브랜치와 같아진다. 올린 줄이 기본 브랜치에 이미 있던 줄이면 판정은 「갈라짐」 이고 `rules-reset` 뒤 PR 을 만든 뒤의 사본 고침(더함 · 뺌 · 고침)을 다시 한다. Task 0 이 픽스처에서 두 경우를 걸어 확인하고, Task 3 은 그 결과대로 두 갈래를 적는다. 확인이 이 메모와 다르면 멈추고 묻는다.
- **상태 브랜치를 끈 레포의 줄은 「상태 브랜치가 꺼져 있다」 다**(`conductor_branch.py` `OFF_NOTE`). 설계 §4 의 「쓸 수 없다」 는 뜻이고, 지시 글은 실제 줄을 인용한다.
- **`rules-branch` 의 그 밖의 1 · 3 사유**(상태 브랜치 없음 · 로드맵이 기본 브랜치에 없음 · 남의 고침을 재지 못함 · git 실패)는 `conductor-state-branch.md` 의 표를 따른다. 이름 충돌(3)만 다른 이름으로 다시 만든다.

## Global Constraints

- 레포 문서는 한국어. 영어는 식별자 · 고유명사 · 원문 인용 · 한국어 대응이 없는 기술 용어에만.
- 새 스크립트 · 새 명령 · 새 기록 칸을 만들지 않는다(설계 Anti-goals).
- 틀에 넣는 문장의 글자를 확인하는 테스트를 새로 더하지 않는다(설계 Anti-goals · CLAUDE.md 「글」). 있는 락을 고치는 것은 된다.
- 생성기는 있는 파일의 바이트를 바꾸지 않는다(AC18) — 생성기 코드는 고치지 않는다.
- 옛 형식 로드맵의 보내는 글과 지휘 걸음 동작은 바꾸지 않는다(C13). 걸음 6 · 7 에 더하는 줄은 team 형식일 때만 읽힌다.
- 역할 틀(`templates/team/role-*.md`)은 고치지 않는다 — devbrew 사본과 바이트가 같아야 한다(`test_repo_copies_are_the_templates`).
- 경로 · 역할 이름 · 기본 브랜치 · 모델 같은 레포 전용 값은 지시 글에 박지 않는다.
- 규칙의 꼴: 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」.
- 판 올림: 설치본이 바뀌는 PR 마다 `plugins/spec-distill/.claude-plugin/plugin.json` 판을 한 번 올리고 `CHANGELOG.md` 에 적는다(AC10 — 부분 A · 부분 B 각각).
- 커밋: Conventional Commits, 설명은 한국어, pathspec 커밋. `git stash` 금지.
- 테스트는 바꾼 파일을 코퍼스로 읽는 락까지 넓게 돈다(테스트 안에서 그 파일 이름으로 찾는다). 전체 스위트는 끝에 한 번.

## Review Focus

1. **옛 형식 로드맵의 걸음 6 · 7 이 그대로인가** — 안내 줄은 team 형식일 때만 읽히고 걸음 1 에는 없다. → Task 3 의 `test_walk_docs.py` 가 걸음 1 부재와 걸음 2–7 의 한 줄을 함께 본다.
2. **틀 머리말 두 줄이 규칙 줄로 세지지 않는가** — `>` 줄이 아니면 규칙 검사가 공통 규칙 줄로 센다. → Task 1 이 픽스처 검사에서 「공통 규칙 줄 0개」 를 본다(있는 「빈 틀은 통과」 단언).
3. **devbrew HANDBOOK 의 규칙 줄이 검사를 지나는가** — `반례 확인:` 칸 · 예산 · 꼴. → Task 6 이 그 파일을 픽스처에 깔아 「공통 규칙 줄 1개」 · 종료 코드 0 을 본다.
4. **devbrew 역할 문서 사본이 틀과 같은가** — 역할 틀을 건드리지 않는다. → 매 Task 에서 `test_team_files.py` 를 돈다.
5. **CLAUDE.md 의 가져오는 줄이 실제로 펼쳐지는가** — 경로가 틀리면 조용히 원칙이 사라진다. → Task 8 의 손 확인(AC9).

---

## 부분 A — E4 머지 뒤 PR

### Task 0: 계획 전 확인 · 승격 길 걸어 보기 (AC11)

**Files:**
- 읽기만: `plugins/spec-distill/tests/test_team_files.py` · `plugins/spec-distill/references/conducting-step-6.md` · `conducting-step-7.md` · `conductor-dispatch.md` · `skills/epic-conductor/references/merge-prep.md` · `scripts/job_results.py`
- 메모: git 이 추적하지 않는 `.claude/spec-distill/review-input/principles-flow-precheck.md`

**Interfaces:**
- Produces: 확인 넷의 결과와 승격 머지 뒤 판정 두 경우를 적은 메모. Task 1 · 3 이 읽는다.

- [ ] **Step 1: E4 가 머지됐는지 본다**

Run: `git fetch -q origin && git log --oneline origin/main | head -20` 와 `python3 plugins/spec-distill/scripts/roadmap_status.py` 출력에서 E4 의 단계.
Expected: E4 「머지됨」. 아니면 여기서 멈추고 「E4 머지 전이라 계획을 실행하지 않는다」 를 보고한다.

- [ ] **Step 2: 기본 브랜치를 이 브랜치에 합친다**

Run: `git merge --no-edit origin/main` — 충돌이 나면 멈추고 보고한다.

- [ ] **Step 3: §7 의 넷을 확인하고 메모에 적는다**

1. HANDBOOK 바이트 같음 락: `grep -n 'HANDBOOK' plugins/spec-distill/tests/test_team_files.py` — devbrew HANDBOOK 과 틀을 통째로 견주면 「통째」, 머리말(제목 · `>` 줄)만 견주면 「머리말」.
2. `conducting-step-6.md` · `conducting-step-7.md` 에 `team 형식 로드맵이면 ... conducting-team.md 를 따른다` 줄이 있는가.
3. `conductor-dispatch.md` 「### team 형식 — 계획 · 구현 담당자」 펜스와 `merge-prep.md` 의 통합 리뷰어 부르기 문단의 꼴이 바뀌었는가(이 브랜치 기준 `git diff <설계 커밋>..HEAD -- <두 파일>`).
4. 결과 대조(`job_results.py check`)가 과제 브랜치의 HANDBOOK 고침을 거절하는가.

Expected: 메모에 넷의 사실. 1 이 「통째」 면 Task 6 Step 5 를 한다. 2 가 「있다」 면 Task 3 의 Step 1–4 를 건너뛴다. 3 · 4 가 설계와 어긋나면 멈추고 사용자에게 묻는다.

- [ ] **Step 4: 승격 머지 뒤 판정을 픽스처에서 걸어 본다**

임시 폴더에서 `plugins/spec-distill/tests/fixtures/team_repo.sh` 의 `new_repo` 로 팀 레포를 세우고 `conductor_branch.py rules-add` · `rules-branch` · (손으로) 승격 커밋 · `main` 에 합치기 · `conductor_branch.py sync` 를 두 경우로 돈다.
- 경우 1: 사본에만 있던 새 줄을 올린다 → 머지 뒤 판정(설계 대조 메모의 예상: 「올릴 것」) → `rules-drop` 뒤 `sync` 가 사본을 지우는가.
- 경우 2: 기본 브랜치에 이미 있던 줄을 올린다 → 머지 뒤 판정(예상: 「갈라짐」) → `rules-reset` 뒤 `rules-add` 로 돌아오는가.

Expected: 두 경우의 판정 줄과 명령 종료 코드를 메모에 적는다. 예상과 다르면 멈추고 보고한다. 임시 폴더는 지운다.

- [ ] **Step 5: 메모 끝에 Task 3 이 쓸 두 갈래를 한 줄씩 적는다** (커밋 없음 — 메모는 git 밖)

---

### Task 1: HANDBOOK 틀 머리말 두 줄 (AC1)

**Files:**
- Modify: `plugins/spec-distill/templates/team/HANDBOOK.md`
- Modify: `docs/superpowers/roadmaps/HANDBOOK.md` (머리말만 — 틀과 같게)
- Test: `plugins/spec-distill/tests/test_team_rules.sh` · `tests/test_team_files.py` · `tests/test_team_write.sh` (있는 것)

**Interfaces:**
- Produces: 틀 머리말 = 제목 + `>` 줄 셋(있는 운영 원칙 · 겹칠 때 따를 글 · 압축 뒤 다시 받기). Task 6 의 devbrew HANDBOOK 이 같은 머리말을 쓴다.

- [ ] **Step 1: 있는 HANDBOOK 락을 돈다(기준)**

Run: `python3 -m unittest plugins/spec-distill/tests/test_team_files.py && bash plugins/spec-distill/tests/test_team_rules.sh && bash plugins/spec-distill/tests/test_team_write.sh`
Expected: 통과.

- [ ] **Step 2: 틀 머리말에 두 줄을 더한다**

있는 `>` 줄 아래에 `>` 로 시작하는 두 줄. 뜻(글자는 다듬어도 된다 — 뜻을 빼지 않는다):
1. 지시 파일이 실은 이 파일의 사본과 시작 묶음이 실은 글이 다르면 시작 묶음의 글을 따른다. 그보다 새 커밋을 알게 되면 시작 묶음을 다시 받는다.
2. team 과제를 하던 일꾼은 맥락이 압축된 뒤 이어 일하기 전에 기본 브랜치를 받아 오고(가져오기만 한다) 시작 묶음을 다시 받는다. 받아 오지 못하면 새 원칙을 받았다고 보지 않고 그 사실을 알린다. 다른 서버의 일꾼은 리더에게 새 묶음 파일을 청한다.

`>` 줄 사이 빈 줄 처리는 있는 줄의 꼴을 따른다.

- [ ] **Step 3: devbrew HANDBOOK 머리말을 틀과 같게 한다**

`docs/superpowers/roadmaps/HANDBOOK.md` 의 제목 · `>` 줄을 틀과 바이트로 같게. 규칙 줄은 Task 6 에서 더한다.

- [ ] **Step 4: 락을 다시 돈다**

Run: Step 1 과 같다.
Expected: 통과 — 특히 `test_team_rules.sh` 의 「규칙 검사: 통과 — 규칙 줄 0개 · 공통 규칙 줄 0개」(두 줄이 규칙으로 세지지 않는다 · Review Focus 2).

- [ ] **Step 5: 커밋**

```bash
git commit -m "feat(spec-distill): HANDBOOK 틀 머리말에 따를 글 · 압축 뒤 다시 받기를 더한다" -- plugins/spec-distill/templates/team/HANDBOOK.md docs/superpowers/roadmaps/HANDBOOK.md
```

---

### Task 2: 아래 agent 에 원칙 줄을 넘기는 지시 (AC4)

**Files:**
- Modify: `plugins/spec-distill/references/conductor-dispatch.md` — 「### team 형식 — 계획 · 구현 담당자」 펜스
- Modify: `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md` — 통합 리뷰어 부르기 문단(「머지 준비 담당자(리더가 스스로 연 PR 이면 리더)가 통합 리뷰를 아래 자리에서 부른다」)
- Test: `tests/test_conductor_dispatch_reference.sh` · `tests/test_merge_prep.py` · `tests/test_model_routing_docs.py` (있는 것)

**Interfaces:**
- Consumes: 없음.
- Produces: 없음(지시 글).

- [ ] **Step 1: 두 파일을 코퍼스로 읽는 락을 찾아 돈다(기준)**

Run: `grep -ln 'conductor-dispatch.md\|merge-prep.md' plugins/spec-distill/tests/*` 로 나온 테스트를 모두 돈다.
Expected: 통과. 목록을 메모한다.

- [ ] **Step 2: team 펜스에 한 줄을 더한다**

「네가 띄우는 하위 agent」 를 말하는 줄 가까이에 한 줄. 뜻: 아래 agent(과제 구현 · 리뷰)를 띄울 때 시작 묶음으로 받은 HANDBOOK · 팀 규칙 줄 가운데 그 일에 닿는 줄을 글자 그대로 싣는다. 고르는 것은 담당자의 판단이고 규칙 줄의 `조건:` 칸은 판단을 돕는 데만 쓴다. superpowers 의 구현자 · 리뷰어 글은 고치지 않고 맥락 칸에 싣는다.

- [ ] **Step 3: merge-prep 통합 리뷰어 부르기에 team 형식 한 줄을 더한다**

뜻: 형식이 team 이면 리뷰 요청에 이 PR 에 닿는 HANDBOOK · 팀 규칙 줄을 글자 그대로 싣는다. 받는 곳은 합친 사본(`merge_check.py --keep-merged`)의 HANDBOOK 과 그 로드맵의 팀 규칙이다. 아직 올라가지 않은 상태 브랜치 사본의 고침은 싣지 않는다.

- [ ] **Step 4: Step 1 의 락을 다시 돈다**

Expected: 통과. 펜스 줄 수 · 첫 두 줄을 무는 락이 깨지면 그 락이 무엇을 지키는지 읽고, 지키는 뜻을 그대로 두는 쪽으로 줄 자리를 옮긴다(락을 약하게 고치지 않는다).

- [ ] **Step 5: 커밋**

```bash
git commit -m "feat(spec-distill): team 담당자가 아래 agent 에 원칙 줄을 넘기게 한다" -- plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/skills/epic-conductor/references/merge-prep.md
```

---

### Task 3: 지휘 — 걸음 6 · 7 승격, 도는 일꾼 알리기 (AC5 · AC6)

**Files:**
- Modify: `plugins/spec-distill/tests/test_walk_docs.py:143-150`
- Modify: `plugins/spec-distill/references/conducting-step-6.md` · `conducting-step-7.md` — `- 부를 skill:` 바로 앞에 안내 한 줄
- Modify: `plugins/spec-distill/references/conducting-team.md` — 적용 범위 문장(3행) · 새 항목 둘
- Test: `tests/test_walk_docs.py` · `tests/test_conducting_loop.sh` · `tests/test_conducting_reference.sh` · `tests/test_team_docs.py`

**Interfaces:**
- Consumes: Task 0 메모의 두 갈래(승격 머지 뒤 판정 → 할 명령).
- Produces: 없음.

- [ ] **Step 1: 안내 줄 락을 걸음 6 · 7 까지 넓힌다(실패 먼저)**

`test_one_pointer_per_step_before_the_skill_cell` 의 반복을 `for n in (2, 3, 4, 5, 6, 7):` 로, 부재 반복을 `for n in (1,):` 로 바꾼다.

- [ ] **Step 2: 실패를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_walk_docs.py`
Expected: FAIL — 걸음 6 에서 안내 줄 0개.

- [ ] **Step 3: 걸음 6 · 7 에 안내 줄을 더한다**

두 파일 모두 `- 부를 skill:` 줄 바로 앞에 `- team 형식 로드맵이면 \`<SD>/references/conducting-team.md\` 를 따른다.` (걸음 2–5 와 같은 글자).

- [ ] **Step 4: 통과를 본다**

Run: Step 2 와 같다. Expected: PASS.

- [ ] **Step 5: `conducting-team.md` 적용 범위와 승격 항목을 쓴다**

3행의 「걸음 2 · 3 · 4 · 5」 를 걸음 6 · 7 의 이 항목까지 넓힌다. 새 항목 「**걸음 6 · 7 — 교훈 적기와 승격.**」 이 다음을 말한다(설계 §4 · AC5):
- 걸음 6: 후보를 보기 전에 그 에픽의 검수 지적 · 판정에서 다시 쓸 교훈을 본다. 적용 조건과 확인 방법을 말할 수 있으면 `rules-add` 로 팀 규칙에 적는다. 같은 뜻의 줄이 이 팀 · 다른 팀 RULES.md 에 있으면 새 줄 대신 출처를 덧붙이고, 다른 팀에만 있으면 이 팀에 새 줄로 두 출처를 적는다. 처음 적기를 놓친 에픽은 다음 걸음 6 에서 함께 본다.
- 후보: `team_rules.py candidates` — 아직 올리지 않은 사본 고침이 있으면 `rules-branch` 로 브랜치를 한 번 만들어 `--ref` 로 주고, 그 브랜치를 승격에도 쓴다. 「올릴 규칙 고침이 없다」(1)면 기본 브랜치 끝을 준다. 이름 충돌(3)이면 다른 이름으로. 그 밖의 1 · 3 사유는 `conductor-state-branch.md` 의 표대로. 상태 브랜치가 꺼져 있으면(「상태 브랜치가 꺼져 있다」, 0) 교훈 줄과 승격을 기본 브랜치에서 딴 PR 로 고치고 후보는 기본 브랜치 끝에서 본다.
- 고르기: 출처 수는 자격일 뿐 — 후보마다 반례를 찾고 올릴 줄만 고른다. 올린 줄에는 `반례 확인:` 칸이 있다. 문턱은 바꾸지 않는다.
- 승격 PR: 한 커밋에서 이 팀 규칙 파일의 그 줄을 빼고 HANDBOOK 에 더한다. 다른 팀의 같은 글은 빼지 않는다(그 팀 리더 몫 — 그 로드맵이 닫혀 상태 브랜치가 없을 때만 같은 PR 에서 뺀다). 사본의 줄은 PR 이 머지될 때까지 둔다. 열린 규칙 PR 이 있으면 그 PR 머지 뒤에 승격 PR 을 만든다.
- 머지 뒤 사본: Task 0 메모의 두 갈래 그대로 — 판정이 「올릴 것」 이면 `rules-drop`, 「갈라짐」 이면 `rules-reset` 뒤 PR 을 만든 뒤의 사본 고침을 다시 한다. 사본이 없었으면 할 일이 없다.
- 지우기: 반증됐거나 낡은 줄은 팀 규칙 · HANDBOOK 둘 다에서 지운다.
- 걸음 7: 상태 브랜치를 지우기 전에 열린 규칙 PR 과 올리지 않은 고침을 본다. 마지막 후보 검토 뒤 바뀐 규칙 PR 은 머지 뒤 다시 보고, 먼저 닫아야 하면 다시 볼 사람과 때를 사용자에게 보이고 로드맵 닫기 기록(마지막 로드맵 수정 PR 본문 `## 지휘 기록`)에 남긴다.

- [ ] **Step 6: 알리기 항목을 쓴다**

새 항목 「**도는 일꾼에게 바뀐 원칙 알리기.**」 (설계 §3 · AC6):
- 리더는 걸음 4 · 5 · 6 · 7 과 상태 브랜치 사본을 고친 직후에 로드맵 지도(`control_plane.py show <로드맵>`)에서 「묶음 낡음」 을 본다 — 작업 목록에는 나오지 않는다.
- 낡은 일꾼에게 바뀐 양과 관계없이 보낸다: 파일마다 더한 줄 · 뺀 줄(글자 그대로) · 그 커밋(HANDBOOK · 역할 문서는 기본 브랜치, 팀 규칙은 사본을 고쳤으면 상태 브랜치) · 「다음 걸음 전에 기본 브랜치를 받아 오고(가져오기만) 시작 묶음을 다시 받는다. 다시 맞춘 결과 파일 머리는 다음 커밋과 함께 올린다」. 길면 줄을 담은 파일을 쓰고 경로를 싣는다.
- 세션 길은 `hc send`, 하위 agent 길은 `SendMessage`. 다른 서버의 일꾼은 `conductor-remote.md` 의 길(Task 4).
- 알림이 사라진 것은 다시 받았다는 뜻이고 메시지를 읽었다는 뜻이 아니다. 끝난 결과 파일은 보지 않고, 재지 못하면 받았다고 보지 않는다.

- [ ] **Step 7: 지휘 문서 락을 돈다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/tests/test_team_docs.py && bash plugins/spec-distill/tests/test_conducting_loop.sh && bash plugins/spec-distill/tests/test_conducting_reference.sh` 와 `grep -ln 'conducting-team.md\|conducting-step-6\|conducting-step-7' plugins/spec-distill/tests/*` 로 나온 나머지.
Expected: 통과.

- [ ] **Step 8: 커밋**

```bash
git commit -m "feat(spec-distill): team 지휘에 승격 걸음과 도는 일꾼 알리기를 더한다" -- plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/references/conducting-step-6.md plugins/spec-distill/references/conducting-step-7.md plugins/spec-distill/references/conducting-team.md
```

---

### Task 4: 상태 브랜치 · 원격 절차서 (AC5 · AC6)

**Files:**
- Modify: `plugins/spec-distill/references/conductor-state-branch.md` — 48행 「규칙 PR 은 규칙 파일 하나만 바꾼다」 · 사본 고침 문단(40–47행 근처)
- Modify: `plugins/spec-distill/references/conductor-remote.md` — 「## 파일이 닿는 길」 의 team 형식 항목
- Test: `tests/test_conductor_state_branch_docs.py` · 두 파일 이름으로 찾은 나머지 락

**Interfaces:** 없음.

- [ ] **Step 1: 락을 찾아 돈다(기준)** — `grep -ln 'conductor-state-branch.md\|conductor-remote.md' plugins/spec-distill/tests/*`. Expected: 통과.

- [ ] **Step 2: 상태 브랜치 절차서를 고친다**

- 「규칙 PR 은 규칙 파일 하나만 바꾼다」 에 예외 한 마디: 승격 PR 은 규칙 파일과 HANDBOOK 을 함께 바꾼다(`conducting-team.md` 의 승격 항목).
- 사본을 고치면(`rules-add` · `rules-drop` · `rules-reset`) 도는 일꾼의 묶음이 낡으니 리더가 `conducting-team.md` 의 알리기 항목대로 알린다는 한 문장 — 「이미 도는 일꾼에게는 닿지 않고 현황이 「묶음 낡음」 을 알린다」 문장 옆.

- [ ] **Step 3: 원격 절차서를 고친다**

team 형식 항목에 둘: 묶음이 낡았을 때 리더가 이 기계에서 기본 브랜치를 받아 온 뒤 묶음을 다시 돌려 그 서버에 새 묶음 파일을 쓰고 경로를 보낸다. 압축 뒤 그 일꾼이 자기 저장소에서 기본 브랜치를 받아 오고 새 묶음 파일을 청하면 같은 길로 주고, 새 묶음의 기준 커밋이 일꾼 쪽에서 받아 온 끝을 담는지 견준다. 받아 오지 못했거나 쓰지 못하면 받았다고 보지 않고 알린다.

- [ ] **Step 4: Step 1 의 락을 다시 돈다** — Expected: 통과.

- [ ] **Step 5: 커밋**

```bash
git commit -m "docs(spec-distill): 승격 PR 범위와 원격 일꾼 다시 받기를 절차서에 적는다" -- plugins/spec-distill/references/conductor-state-branch.md plugins/spec-distill/references/conductor-remote.md
```

---

### Task 5: 형식 정본 · README (AC7)

**Files:**
- Modify: `plugins/spec-distill/references/team-files.md` — §7(481행 근처) · §9(546행 근처) · §15(835행 근처)
- Modify: `plugins/spec-distill/README.md:115`
- Test: `grep -ln 'team-files.md\|README.md' plugins/spec-distill/tests/*` 로 나온 락 · `tests/test_team_docs.py` · `tests/test_team_files.py`

**Interfaces:** 없음.

- [ ] **Step 1: 락을 찾아 돈다(기준)** — Expected: 통과.

- [ ] **Step 2: §7 에 다섯을 적는다**

1. 가져오는 줄 — 레포 맨 위 지시 파일의 `@<HANDBOOK 경로>` 로 팀 밖 세션에도 HANDBOOK 이 닿는다. 범위: 레포 맨 위에서 시작했고 그 지시 파일이 실제로 로드되는 세션. 닿지 않는 경우: 하위 폴더에서 시작한 세션 · AGENTS.md 자동 로드가 꺼진 레포 · 다른 지시 파일이 앞서는 경우. team 일꾼은 이와 무관하게 시작 묶음으로 받는다.
2. 머리말 줄 둘(Task 1 의 뜻) — `>` 줄이라 규칙으로 세지 않는다.
3. 예산 문장 — 공통 규칙 파일의 예산은 가져오는 줄이 펼쳐지는 세션이 늘 싣는 양의 상한이기도 하다. 넘으면 검사는 실패하지만 시작 묶음은 알림과 함께 파일 전체를 싣는다.
4. 승격을 보는 걸음 — 걸음 6 · 7(`conducting-team.md`).
5. 같은 뜻의 교훈은 팀 경계를 넘어 출처에 덧붙인다.

- [ ] **Step 3: §9 · §15 에 퍼지는 길 둘을 적는다**

시작 묶음에 더해 리더가 도는 일꾼에게 바뀐 줄 · 커밋 · 다시 받으라는 지시를 메시지로 보낸다(`conducting-team.md`). §15 의 「퍼지는 길은 시작 묶음 하나, 급하면 멈추고 다시 보낸다」 를 이 둘로 바꾼다.

- [ ] **Step 4: README Law 1 을 고친다**

「일꾼에게 닿는 길은 시작 묶음 하나」 → 시작 묶음과, 일하는 동안 바뀌면 리더 메시지(다시 받으라는 지시) 둘. 「묶음 낡음」 문장은 둔다.

- [ ] **Step 5: Step 1 의 락을 다시 돈다** — Expected: 통과.

- [ ] **Step 6: 커밋**

```bash
git commit -m "docs(spec-distill): 형식 정본에 가져오는 줄 · 머리말 · 퍼지는 길 둘 · 승격 걸음을 적는다" -- plugins/spec-distill/references/team-files.md plugins/spec-distill/README.md
```

---

### Task 6: devbrew 옮기기 (AC8)

**Files:**
- Modify: `docs/superpowers/roadmaps/HANDBOOK.md` — 규칙 줄 하나
- Modify: `CLAUDE.md:5-7` — 「원칙」 절 본문
- Modify: `docs/plugin-authoring.md:60` — 「원칙을 장치에 적용하는 법」 항목
- Modify(조건): Task 0 Step 3 의 1 이 「통째」 면 그 HANDBOOK 락 테스트
- Test: `plugins/spec-distill/tests/test_team_rules.sh` (케이스 더함)

**Interfaces:**
- Consumes: Task 1 의 머리말.
- Produces: devbrew HANDBOOK = 틀 머리말 + 규칙 줄 하나.

- [ ] **Step 1: devbrew HANDBOOK 을 픽스처에 까는 케이스를 쓴다(실패 먼저)**

`test_team_rules.sh` 에 케이스: 레포의 `docs/superpowers/roadmaps/HANDBOOK.md` 를 픽스처의 `$HB` 에 복사해 커밋 없이 `check --roadmap "$RM"` →
- `assert_eq "$(run check --roadmap "$RM")" "0" "규칙: devbrew HANDBOOK 은 검사를 지난다"`
- `assert_eq "$(sed -n 1p "$T/out.txt")" "규칙 검사: 통과 — 규칙 줄 0개 · 공통 규칙 줄 1개" "규칙: devbrew HANDBOOK 의 규칙 줄은 하나"`
끝에 `g checkout -q HEAD -- "$HB"` 로 되돌린다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_team_rules.sh` — Expected: FAIL(공통 규칙 줄 0개).

- [ ] **Step 3: 반례를 실제로 찾아본다**

레포의 스크립트 · 훅 · 검사 출력 가운데 확인하지 않은 결론을 내는 자리를 찾아본다(예: `grep -rn '끝났다\|안전하다' plugins/*/scripts plugins/*/hooks`). 찾은 것과 날짜를 `반례 확인:` 칸에 적는다 — 없으면 「찾아봤고 없었다」 와 찾은 방법 · 날짜. 지어 쓰지 않는다.

- [ ] **Step 4: devbrew HANDBOOK · CLAUDE.md · plugin-authoring 을 고친다**

- HANDBOOK 규칙 줄: `- [<태그>] 장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다. · 출처: #444 | #445 · 확인: 스크립트 · 훅 · 검사의 출력과 오류에 확인한 사실만 있는가 · 반례 확인: <Step 3 결과>` — 규칙 글은 CLAUDE.md 원문 그대로, `조건:` 없음. 칸 구분은 `team_rules.py` 의 꼴(` · ` · 표지 낱말)을 따른다.
- CLAUDE.md 「원칙」 절 본문을 `@docs/superpowers/roadmaps/HANDBOOK.md` 한 줄로.
- plugin-authoring 60행: 「CLAUDE.md 「원칙」 의 첫 줄」 을 HANDBOOK 의 원칙 줄을 가리키게 고치고, CLAUDE.md 의 설명 세 문장(「스크립트 · 훅 · 검사가 …」 「확인하지 못한 것은 …」 「근거가 모자라면 …」)을 그 항목 옆에 원문 그대로 옮긴다.
- 뜻으로 찾는다: `grep -rn 'CLAUDE.md 「원칙」\|CLAUDE.md 의 원칙\|#444' --include=*.md .` 에서 `docs/superpowers/{specs,intent,plans}` 밖의 인용도 HANDBOOK 을 가리키게 고친다. 숨은 폴더도 본다(`git ls-files | xargs grep -n ...`).

- [ ] **Step 5(조건): E4 의 HANDBOOK 락을 머리말만 견주게 고친다**

Task 0 Step 3 의 1 이 「통째」 일 때만. 그 테스트가 devbrew HANDBOOK 과 틀의 제목 · `>` 줄만 견주게 바꾼다 — 규칙 줄은 견주지 않는다. 고친 뒤 머리말 한 글자를 바꿔 RED 를 보고(양성 대조) 되돌린다.

- [ ] **Step 6: 통과를 본다**

Run: `bash plugins/spec-distill/tests/test_team_rules.sh && python3 -m unittest plugins/spec-distill/tests/test_team_files.py` 와 `grep -ln 'plugin-authoring.md\|HANDBOOK.md' plugins/*/tests/* tests/* 2>/dev/null` 로 나온 락.
Expected: 통과.

- [ ] **Step 7: 커밋**

```bash
git commit -m "docs: devbrew 원칙을 HANDBOOK 규칙 줄로 옮긴다" -- docs/superpowers/roadmaps/HANDBOOK.md CLAUDE.md docs/plugin-authoring.md plugins/spec-distill/tests/test_team_rules.sh <Step 4 · 5 에서 고친 다른 파일>
```

---

### Task 7: 판 올림 (AC10 — 부분 A)

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: 기준 쪽 판을 본다** — `git diff origin/main -- plugins/spec-distill/.claude-plugin/plugin.json` 와 `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep version`. 기준 판에서 minor 를 하나 올린다(지시 동작이 바뀐다).
- [ ] **Step 2: CHANGELOG 에 판 머리와 `### Changed` 를 적는다** — 머리말 두 줄 · 아래 agent 지시 · 걸음 6 · 7 승격 · 도는 일꾼 알리기 · 원격 다시 받기 · 형식 정본(#445).
- [ ] **Step 3: 판 · CHANGELOG 락을 돈다** — `grep -ln 'CHANGELOG\|plugin.json' plugins/spec-distill/tests/* tests/* 2>/dev/null` 로 나온 것. Expected: 통과.
- [ ] **Step 4: 커밋**

```bash
git commit -m "chore(spec-distill): 판을 올린다" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
```

---

### Task 8: 끝 확인 (AC9 · 전체 리뷰)

- [ ] **Step 1: 전체 스위트를 한 번 돈다** — 레포의 스위트 명령(`.devbrew.md` 의 `test_command`)을 잠금 아래에서. Expected: 기준(origin/main)과 견줘 새 실패 없음.
- [ ] **Step 2: AC9 손 확인** — 레포 맨 위에서 새 Claude Code 세션을 열고(파일을 읽지 말라고 하고) 맥락에 있는 HANDBOOK 원칙 줄을 그대로 인용하게 한다. 인용과 세션 판을 PR 본문에 적는다. 인용하지 못하면 가져오는 줄 경로부터 본다.
- [ ] **Step 3: 마지막 전체 리뷰** — 리뷰어에게 설계 `## Acceptance Criteria` 의 AC1 · AC4 – AC11 을 싣고 AC 마다 한 줄 `AC<n>: 구현됨 | 미룸 | 빠짐 — 근거` 로 보고하게 한다(AC2 · AC3 은 「미룸 — 부분 B」). 설계 `## 있는 것 검토` 가 고른 것(시작 묶음 · 「묶음 낡음」 · candidates/check · hc send/SendMessage · `@` 가져오기 · 리더 압축 관례)을 다시 만들지 않고 썼는지 묻는다. 보고는 git 이 추적하지 않는 `.claude/spec-distill/review-input/principles-flow-ac-report.md` 에.
- [ ] **Step 4: 미룸 표 · 대조** — 미룸 · 빠짐과 리뷰 후속은 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다. 그 뒤 `python3 <SD>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-19-principles-flow-design.md .claude/spec-distill/review-input/principles-flow-ac-report.md` 를 돌려 경고를 사용자에게 보인다.

---

## 부분 B — E5 머지 뒤 PR (AC2 · AC3)

### Task 9: 처음 깔 때 가져오는 줄 · 빠진 머리말 줄 (AC2 · AC3 · AC10)

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md` — E5 가 만든 team 생성 갈래(자리는 E5 머지 꼴에서 찾는다)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `CHANGELOG.md`
- Test: `grep -ln 'roadmap-draft' plugins/spec-distill/tests/*` 로 나온 락

**Interfaces:**
- Consumes: Task 1 의 틀 머리말 · `team_layout.handbook()` · 레포 설정의 로드맵 폴더.

- [ ] **Step 1: E5 머지와 그 갈래의 자리를 확인한다** — E5 「머지됨」 이 아니면 멈춘다. team 생성 갈래와 커밋 범위(E5 가 HANDBOOK 을 넣은 자리)를 찾아 메모한다. 설계와 어긋나면 멈추고 묻는다.
- [ ] **Step 2: 생성 갈래에 지시를 더한다** — 생성기를 돌린 뒤 리더가 (1) 대상 레포 맨 위 세션이 실제로 읽는 지시 파일 이름(늘 CLAUDE.md 라고 가정하지 않는다)과 (2) 넣을 `@<HANDBOOK 경로>`(경로는 레포 설정의 로드맵 폴더와 생성 결과에서 읽는다 — 생성기 출력은 늘리지 않는다)를 보이고 묻는다. 좋다고 하면 생성 결과와 같은 PR 에 넣고, 거절하면 넣지 않는다. HANDBOOK 이 이미 있었으면 생성기는 바이트를 바꾸지 않고, 리더가 틀 머리말과 그 파일을 견주어 빠진 `>` 줄을 함께 보이고 승인되면 넣는다. 커밋 범위를 레포 맨 위 지시 파일까지 넓힌다.
- [ ] **Step 3: 락을 돈다** — Expected: 통과. 생성기 AC18 테스트(있는 HANDBOOK 바이트 그대로)가 통과하는지 특히 본다.
- [ ] **Step 4: 판 올림** — Task 7 과 같은 방법으로 다시 한 번(부분 B 의 PR).
- [ ] **Step 5: 커밋**

```bash
git commit -m "feat(spec-distill): team 로드맵을 처음 만들 때 HANDBOOK 가져오는 줄을 보이고 묻는다" -- plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
```

- [ ] **Step 6: 끝 확인** — Task 8 의 Step 1 · 3 · 4 를 AC2 · AC3 · AC10 으로 다시.
