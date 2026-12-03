# 넘김마다 맥락 정리 자리 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec-distill 의 단계 넘김 가운데 맥락이 이어지는 셋(의도 맞추기 → 컨텍스트 쌓기 · 나눈 일의 컨텍스트 쌓기 → 로드맵 잡기 · spec 리뷰 → 계획)에서 게이트 승인 뒤 같은 턴에 다음 skill 을 부르고, `/compact` 는 맥락이 바뀌는 넘김에만 남긴다.

**Architecture:** 정본 `references/proceed-gate.md` 에 넘김 표와 「이어 가는 게이트(선택지 셋)」 꼴을 더하고, 세 채택자(intent-sync · context-build · spec-review)는 지금의 넷짜리 표를 압축 게이트로 남긴 채 이어 가는 게이트를 **표가 아닌 문단**으로 더한다 — 넷짜리 표 · `{label:` 줄 수를 무는 기존 락을 건드리지 않기 위해서다. 표 ↔ 게이트 일치는 `test_proceed_gate_adopters.sh` 가 넘김 표의 행에서 도출해 잰다. spec 리뷰의 승인은 설계문서 하나를 커밋하는 새 펜스를 거친다.

**Tech Stack:** 마크다운 skill 글 · bash 락(`shared/tests/assert.sh`) · python3 판정기(`shared/tests/ask_recommendation.py`) · git.

**Spec:** `docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md`

## 계획에서 정한 것 (사용자 결정 두 개 · 설계자 판단)

- **spec 리뷰 승인 때 설계문서가 커밋 전이면 — 커밋하고 이어서.** 사용자 결정(2026-11-30, 「커밋하고 이어서 (권장)」). 설계 `### Deferred to plan` 의 `15d13084#r1.1` · `db1ff333#r2.1` 을 닫는다.
- **로드맵 PR 머지 뒤(설계 4절 「머지 뒤」 · AC5) — 로드맵 `2026-11-29-issue-337-followup-brief` 의 E2 에 맡긴다.** 사용자 결정(2026-11-30, 「E2 에 맡긴다 (권장)」). 그 에픽이 같은 문단을 「기본은 같은 세션이 지휘로 이어 간다」 로 바꾸기로 확정했다(E2 묶음 C5 · C12 · C21). 이 계획은 `pr-merge.md` 와 `test_finish_pr_merge.sh` 를 고치지 않는다. AC5 는 설계문서 `## 미룸` 표로 간다.
- **AC8 의 예외(`fccf272b#r1.2`)** — 설계 1절 본문대로 intent-sync 의 미커밋은 알리고 부른다. 수용 기준 글을 본문에 맞춘다(Task 1).
- **Constraints 의 「다섯 skill」(`00f4602b#r1.1`)** — intent-sync · context-build · roadmap-draft · spec-review · epic-conductor 로 이름을 적고, 같은 턴에 부르는 외부 skill `superpowers:writing-plans` 도 `disable-model-invocation` 이 없다는 실측(2026-11-30, superpowers 7.0.2)을 적는다(Task 1).
- 설계자 판단(계획): 이어 가는 게이트는 표가 아니라 문단으로 쓴다 · 넘김 표는 `## Step B` 밖의 새 절이다 · spec 리뷰 커밋 펜스는 의도 폴더 검사 대신 `path-inside` · detached · 기본 브랜치 거절을 쓴다(`check-path` 는 `specs_dir` 를 모른다) · 이어 가는 게이트의 기타 칸에 「여기서 계속」 이 적히면 ① 로 읽는다.

## Global Constraints

- 판: spec-distill `plugin.json` 을 **머지 시점 기본 브랜치의 판에서 minor** 로 올린다(설계 때 10.3.0 → 10.4.0). 같은 폴더를 예약한 로드맵 `2026-11-29-issue-337-followup-brief` 의 에픽들도 판을 올리므로, 머지 직전에 `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 의 판과 직접 견준다 — 같은 판으로 올린 plugin.json 은 충돌 없이 조용히 합쳐진다.
- 정본 `proceed-gate.md` 에는 폴더 이름 `roadmap-draft` · `epic-conductor` 를 쓰지 않는다 — 「로드맵 잡기」 · 「지휘자」 로 쓴다(`test_stage_prose_trim.sh:177` 의 부재 확인 · 정본이 이름 대는 skill 을 채택자로 끌어들이는 도출).
- 바꾸는 skill 글(finishing.md · intent-sync · roadmap-draft · context-build SKILL.md)에 설계 번호(`AC<n>` · `D<n>` 등) · 판 문자열 · 날짜를 쓰지 않는다(`test_stage_prose_trim.sh` 의 옛 번호 스캐너).
- 새 선택지 라벨 · 표 행 · B-4 블록 · 정본 Step B · 가드 1/2 에 「바로」 를 쓰지 않는다(여러 락의 부재 확인). 「같은 턴에」 로 쓴다.
- 이어 가는 게이트를 `{label: …}` 줄이나 `| ① |` 표 행으로 쓰지 않는다 — 문단 안의 「…」 라벨과 「얻음: … · 내줌: …」 로 쓴다.
- `> \`…\`` 인용 줄을 새로 만들지 않는다 — 채택자마다 다음 세션 줄 인용은 하나뿐이어야 한다(`test_next_session_command.sh`).
- 사람에게 보이는 선택지: 추천은 첫 자리 + 「(권장)」, 설명은 「얻음: … · 내줌: …」(`shared/style/plain-language.md`).
- 테스트: 작업마다 그 작업이 이름 댄 테스트만 돈다. 전체 스위트(`bash tools/suite/run-all.sh`)는 Task 0 의 기준선과 Task 8 의 머지 전 대조, 두 번만 돈다 — 하위 agent 에게 전체 스위트를 맡기지 않는다.
- 셸 테스트를 새로 만들면 `chmod +x` 하고 `git ls-files -s` 로 100755 인지 확인한다. bash 3.2 에서 `$var` 바로 뒤에 한글 글자를 붙이지 않는다(`${var}` 로).
- 커밋: Conventional Commits, 설명은 한국어, 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. **모델이 같은 턴에 Skill 도구로 다음 skill 을 부를 때 그 skill 의 진입 사전 검사(`!` 줄)가 도는가** — 기대: context-build 첫 출력에 `[devbrew-entry]` 판독이 보인다. 락이 재지 못한다 → Task 8 의 격리 설치 걸어 보기.
2. **spec 리뷰 커밋 펜스가 이미 stage 된 다른 파일을 쓸어 담는가** — 기대: 설계문서 하나만 커밋되고 stage 된 다른 파일은 그대로 남는다 → Task 6 의 펜스 테스트 케이스 「다른 stage 파일을 끌어들이지 않는다」.
3. **나눈 일 ① 에서 커밋 펜스가 커밋을 거절했을 때(기본 브랜치 위 · detached) 로드맵 잡기를 부르는가** — 기대: 부르지 않고 손으로 커밋할 목록과 로드맵 잡기 줄 · 위치를 보이고 턴을 끝낸다 → Task 4 의 `test_decompose_surface.sh` 새 단언.
4. **이어 가는 게이트의 기타 칸에 사용자가 「여기서 계속」 을 적을 때** — 기대: ① 과 같게 간다(다시 묻지 않는다) → 정본 문단 한 줄 · Task 2 의 정본 단언.
5. **의도 맞추기가 워크트리가 아니라 커밋하지 못했을 때** — 기대: 게이트 앞 글의 «미커밋 — <사유>» 를 보인 채 컨텍스트 쌓기를 부른다(멈추지 않는다) → Task 3 의 `test_seed_at_path_handoff.sh` 새 단언.

---

## 파일 지도

| 파일 | 맡는 것 | Task |
|---|---|---|
| `docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md` | 계획 결정 반영 · `## 미룸` 표 | 1 |
| `plugins/spec-distill/references/proceed-gate.md` | 넘김 표 · 이어 가는 게이트 꼴 · 가드 범위 | 2 |
| `plugins/spec-distill/tests/test_proceed_gate_adopters.sh` | 넘김 표 ↔ 채택자 게이트 꼴 락(새 단언) | 2 |
| `plugins/spec-distill/tests/test_seed_at_path_handoff.sh` | 정본 Step B 첫 문장 · 「넷 그대로」 글자 갱신, intent-sync 미커밋 단언 | 2 · 3 |
| `shared/tests/fixtures/ask-sites.tsv` | 새 질문 자리 행 다섯 | 2 · 3 · 4 · 6 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md` | 이어 가는 게이트 · 두 가드 · description | 3 |
| `plugins/spec-distill/skills/context-build/references/finishing.md` | 나눈 일 게이트 셋 · B-1 · B-3 · 로드맵 잡기 줄 · B-4 | 4 |
| `plugins/spec-distill/skills/context-build/SKILL.md` · `references/state-file.md` | 나눈 일 끝 한 줄씩 | 4 |
| `plugins/spec-distill/tests/test_end_gates.sh` · `test_superpowers_presence.sh` · `test_decompose_surface.sh` | 옛 글자 갱신 · 커밋 실패 갈래 단언 | 4 |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | `## 1. 읽기` — 대화를 보탬으로 | 5 |
| `plugins/spec-distill/tests/test_roadmap_draft_skill.sh` | 읽기 문장 갱신 · 대화 근거 단언 | 5 |
| `plugins/spec-distill/skills/spec-review/SKILL.md` | 이어 가는 게이트 · 커밋 펜스 · 정지 요건 범위 | 6 |
| `plugins/spec-distill/tests/test_spec_review_commit_fence.sh` (새) | 커밋 펜스를 뽑아 실제 git 저장소에서 돌린다 | 6 |
| `plugins/spec-distill/README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json` | 흐름 줄 · 기록 · 판 | 7 |

---

### Task 0: 기준선

**Files:** 없음(브랜치 맞추기와 기록만)

- [ ] **Step 1: 기본 브랜치를 합친다**

Run: `git fetch origin && git merge --no-edit origin/main`
Expected: 충돌 없이 합쳐진다(들어오는 것은 `docs/superpowers/intent/` · `roadmaps/2026-11-29-issue-337-followup-brief/` 문서뿐이다).

- [ ] **Step 2: 기준선 스위트를 한 번 돌려 실패 목록을 git 이 추적하지 않는 파일에 적는다**

Run: `bash tools/suite/run-all.sh > .superpowers/handoff-compact/baseline.txt 2>&1; echo rc=$?` (폴더는 먼저 만든다 · `.superpowers/` 는 git 이 무시한다 — `git check-ignore .superpowers/handoff-compact/baseline.txt` 로 확인)
Expected: 실패가 있으면 그 이름을 기록해 둔다 — Task 8 대조의 기준이다. 이 계획의 작업이 아닌 기존 실패는 고치지 않는다.

---

### Task 1: 설계문서에 계획 결정을 싣는다

**Files:**
- Modify: `docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md`

**Interfaces:**
- Produces: `## 미룸` 표(칸: 항목 · 이유 · 받는 곳) — Task 8 의 `check_bundle_coverage.py --impl` 과 최종 리뷰가 읽는다.

- [ ] **Step 1: 고친다 — 바뀌는 자리만**
  - Goals 1 표의 「로드맵 잡기 → 지휘자」 행: `/compact` 칸 「—」, 비교 칸 「이 일에서 바꾸지 않는다 — 로드맵 `2026-11-29-issue-337-followup-brief` E2 가 정한다(결정 B6)」.
  - Constraints 의 「다섯 skill 모두」 → 「다섯 skill(intent-sync · context-build · roadmap-draft · spec-review · epic-conductor) 모두 … 같은 턴에 부르는 외부 skill `superpowers:writing-plans` 도 그 키가 없다(2026-11-30 실측, superpowers 7.0.2)」.
  - 설계 1절 실패 문단의 예외 문장 끝에 「spec 리뷰의 미커밋은 예외가 아니다 — 5절대로 커밋한 뒤 부른다」 를 더한다.
  - 설계 4절 「머지 뒤」 불릿을 「머지 뒤 — 이 일에서 바꾸지 않는다(결정 B6 · `## 미룸`)」 한 줄로 바꾼다.
  - 설계 5절 ① 문장을 「① 「승인 — 이어서 계획 작성 (권장)」 → `### 미커밋 확인` → 커밋되지 않은 변경이 있으면 설계문서 하나를 경로 지정으로 커밋(커밋 펜스) → 커밋됐거나 변경이 없으면 같은 턴에 `superpowers:writing-plans` 를 부르고 다음 세션 줄의 운반 문장을 따른다. 커밋 펜스가 커밋하지 않으면 실패 갈래(결정 B5)」 로 바꾼다.
  - AC2 의 「커밋 뒤」 → 「커밋(또는 게이트 앞 글의 미커밋 공시) 뒤」.
  - AC5 → 「**AC5** (미룸 — `## 미룸`) 로드맵 잡기 머지 뒤 출력은 이 일에서 바꾸지 않는다.」
  - AC7 → 「… 승인 → 미커밋 확인 → (변경이 있으면) 설계문서 커밋 → 같은 턴 writing-plans. 커밋하지 못하면 부르지 않고 손 커밋 경로 · 다음 세션 줄 · 위치를 보인다. …(뒤는 그대로)」.
  - AC8 끝에 「단 의도 맞추기의 미커밋(워크트리가 아님 · 경로 판정이 멈춤)은 게이트 앞 글에 미커밋을 알리고 컨텍스트 쌓기를 부른다.」
  - 테스트할 자리 표의 「roadmap-draft 머지 뒤」 행을 지우고, 「spec 리뷰 커밋 펜스 | 변경 없음 · 커밋함 · 거절(기본 브랜치 · detached · 작업 트리 밖)마다 판결 줄 · 다른 stage 파일을 끌어들이지 않음 | 잡는 것: 펜스 동작 회귀 / 못 잡는 것: 모델이 판결을 읽고 부르는지 | `test_spec_review_commit_fence.sh`」 행을 더한다.
  - Files to Modify 에서 `references/pr-merge.md` · `test_finish_pr_merge.sh` 를 빼고 `references/state-file.md` · `test_spec_review_commit_fence.sh`(새) · `shared/tests/fixtures/ask-sites.tsv` 를 더한다.
  - `## 결정 기록` 의 D 줄들 다음(계수 줄 앞)에 손으로 두 줄을 더한다(리뷰가 끝난 문서라 엔진 펜스를 쓰지 않는다):
    - `- B5 · 결정 · 2026-11-30 · spec 리뷰 승인 때 설계문서가 커밋 전이면 커밋하고 이어서 계획 작성을 부른다 — 「커밋하고 이어서 (권장)」`
    - `- B6 · 결정 · 2026-11-30 · 로드맵 PR 머지 뒤 동작은 이 일에서 바꾸지 않고 로드맵 2026-11-29-issue-337-followup-brief 의 E2 에 맡긴다 — 「E2 에 맡긴다 (권장)」`
  - `### Deferred to plan` 표 아래에 `## 미룸` 절을 새로 둔다:

    | 항목 | 이유 | 받는 곳 |
    |---|---|---|
    | AC5 — 로드맵 잡기 머지 뒤 `/compact` 두 줄 | 같은 문단을 「기본은 같은 세션이 지휘로 이어 간다」 로 바꾸기로 확정한 에픽이 있다(결정 B6) | 로드맵 `2026-11-29-issue-337-followup-brief` E2 |

- [ ] **Step 2: 커밋**

```bash
git add docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md
git commit -m "docs(spec-distill): 넘김 맥락 정리 설계에 계획 결정 둘과 미룸 표를 싣는다"
```

---

### Task 2: 정본 — 넘김 표 · 이어 가는 게이트 · 표 ↔ 게이트 락

**AC:** AC1 · AC8(정본 문장)

**Files:**
- Modify: `plugins/spec-distill/references/proceed-gate.md`
- Modify: `plugins/spec-distill/tests/test_proceed_gate_adopters.sh`
- Modify: `plugins/spec-distill/tests/test_seed_at_path_handoff.sh:155-162`
- Modify: `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Produces (세 채택자가 자기 표면에 써야 하는 앵커 — 락이 문다):
  - 꼴 이름 `이어 가는 게이트`
  - 첫 선택지 라벨이 정규식 `이어서 [^」"|]* \(권장\)` 에 맞는 줄
  - 한 줄 안에 `같은 턴에` 와 `부른다` 가 함께 있는 줄(완료 동작)
  - 실패 갈래 낱말 `부르지 않고 사유 한 줄`
  - 압축 게이트 쪽: `/compact` 와 `(권장)` 이 한 줄에 있는 줄 · `턴 종료(STOP)`
- Produces: 정본 절 `## 넘김 표` 의 표 — 칸 `넘김 | 게이트 주인 | \`/compact\` | 게이트 꼴`. 게이트 주인 칸은 백틱으로 감싼 skill 폴더 이름이거나 `—`.

- [ ] **Step 1: 락을 먼저 쓴다 — `test_proceed_gate_adopters.sh` 끝(`finish` 앞)에 넘김 표 절을 더한다**

동작(코드 블록이 아닌 걸음 — 본체는 구현자가 쓴다):
  - 정본에서 `^## 넘김 표` 부터 다음 `^## ` 앞까지를 뽑는다. 없으면 `no "정본에 ## 넘김 표 가 없다"`.
  - 본문 행(`^\| ` 이고 머리 · 구분 행이 아닌 것)마다 둘째 칸에서 백틱을 뗀 값을 주인으로, 넷째 칸을 꼴로 읽는다. 주인이 `—` 면 건너뛴다.
  - 주인 표면 = `skills/<주인>/SKILL.md` + `skills/<주인>/references/*.md`(정본 제외 — 위쪽 코퍼스 규칙 그대로). 폴더가 없으면 `no`.
  - 꼴에 `이어 가는 게이트` 가 있으면 주인 표면에서 다섯을 잰다: `grep -qF '이어 가는 게이트'` · `grep -qE '이어서 [^」"|]* \(권장\)'` · `grep -E '같은 턴에' | grep -q '부른다'` · `grep -qF '부르지 않고 사유 한 줄'`. 하나라도 없으면 `no "<주인>: 넘김 표가 이어 가는 게이트라는데 <없는 앵커> 가 표면에 없다"`.
  - 꼴에 `압축 게이트` 가 있으면: `grep -E '/compact' | grep -qF '(권장)'` · `grep -qF '턴 종료(STOP)'`.
  - 역방향: 위 `adopters` 의 모든 skill 이 표의 주인 칸에 한 번 이상 나와야 한다 — 없으면 `no "<skill>: 정본을 채택했는데 넘김 표에 행이 없다"`.
  - 표의 꼴 칸 전체에 `이어 가는 게이트` 와 `압축 게이트` 가 각각 한 번 이상 있어야 한다(공허 통과 방지).

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh`
Expected: FAIL — 「정본에 ## 넘김 표 가 없다」.

- [ ] **Step 3: 정본을 고친다 — `proceed-gate.md`**
  - `## Step A` 앞(머리글 문단들 뒤)에 `## 넘김 표` 절을 둔다. 첫 줄: 「각 skill 은 자기 넘김의 행을 따른다. 「함」 은 압축 게이트(아래 Step B 의 선택지 넷), 「안 함」 은 이어 가는 게이트(아래 「이어 가는 게이트 — 선택지 셋」)다.」 표 여섯 행(설계 Goals 1 의 행을 이 꼴로):

    | 넘김 | 게이트 주인 | `/compact` | 게이트 꼴 |
    |---|---|---|---|
    | 의도 맞추기 → 컨텍스트 쌓기 | `intent-sync` | 안 함 — 둘째 질문이 뜨는 호출은 함 | 이어 가는 게이트 · 둘째 질문이 뜨면 압축 게이트 |
    | 컨텍스트 쌓기 → brainstorming (하나짜리 brief) | `context-build` | 함 | 압축 게이트 |
    | 컨텍스트 쌓기 → 로드맵 잡기 (나눈 일 · superpowers 가 없을 때의 끝 질문 포함) | `context-build` | 안 함 | 이어 가는 게이트 |
    | 로드맵 잡기 → 지휘자 | — | — | 게이트 아님 — 로드맵 잡기의 머지 뒤 끝 줄이 정한다 |
    | spec 리뷰 → 계획 (로드맵 에픽 아님 · 지휘 세션 없음) | `spec-review` | 안 함 | 이어 가는 게이트 |
    | spec 리뷰 → 지휘자 (지휘 세션 없이 부른 로드맵 에픽) | `spec-review` | 함 | 압축 게이트 |

    표 아래 한 줄: 「지휘 세션이 리뷰를 돌린 로드맵 에픽은 이 표 밖이다 — Step B 의 「지휘자 아래 — 승인 질문 하나」 다.」
  - `## Step B` 첫 문장 `옵션은 넷이고 순서가 고정이다(지휘 세션이 리뷰를 돌린 로드맵 에픽은 아래 「지휘자 아래 — 승인 질문 하나」)` → `압축 게이트의 옵션은 넷이고 순서가 고정이다(넘김 표가 「안 함」 인 넘김은 아래 「이어 가는 게이트 — 선택지 셋」, 지휘 세션이 리뷰를 돌린 로드맵 에픽은 아래 「지휘자 아래 — 승인 질문 하나」)`.
  - 「지휘자 아래 — 승인 질문 하나」 문단의 끝 문장 `컨텍스트 쌓기 끝 · \`intent-sync\` · 지휘 세션 없이 부른 \`spec-review\` 의 질문은 넷 그대로다.` → `압축 게이트인 넘김의 질문은 넷 그대로다.`
  - 「기타 칸 — 「여기서 계속」」 문단 끝에 한 문장: 「이어 가는 게이트의 기타 칸은 아래 그 문단이 정한다.」
  - 「지휘자 아래」 문단 뒤에 새 문단 `**이어 가는 게이트 — 선택지 셋.**` 을 둔다. 담을 것(문장은 구현자가 다듬되 낱말은 지킨다):
    - 선택지와 설명: 「이어서 <다음 단계> (권장)」(얻음: 이 대화의 맥락을 안고 <다음 단계> 를 같은 턴에 시작한다 · 내줌: 맥락이 무거우면 다음 단계 중간에 자동 압축이 끼어들 수 있다) · 「수정 필요」(Step B ③ 의 설명) · 「멈춤」(Step B ④ 의 설명). 「수정 필요」 는 ③ 과, 「멈춤」 은 ④ 와 같게 간다.
    - 완료 동작: skill 고유 단계(커밋 · 미커밋 확인 등)를 마친 뒤 같은 턴에 다음 skill 을 부른다 — 다음 세션 줄이 slash 줄이면 그 skill 을 같은 인자로 Skill 도구로 부르고, 평문 줄(외부 skill)이면 `@` 경로의 파일을 이 세션에서 읽고 그 skill 을 부른 뒤 운반 문장의 지시를 따른다.
    - 실패 갈래: 「부르기에 실패하거나 고유 단계가 끝나지 않으면(skill 을 찾지 못함 · 거부 · 커밋 실패 · 커밋을 거절한 갈래) 부르지 않고 사유 한 줄 · 다음 세션 줄(손으로 할 일이 있으면 그 목록) · 위치를 보이고 턴을 끝낸다.」 다음 skill 이 고유 단계의 결과 없이도 시작할 수 있는 넘김은 그 skill 이 이름으로 밝힌다(예외는 채택자의 글에 있다).
    - 가드: 가드 1 이 선다 — ① 을 고르고 부르지 않은 채 설명만 하고 끝내면 polite stop 이다. 명령을 노출하지 않으므로 가드 2 가 다루는 자리가 아니다.
    - 기타 칸: 「`/compact` 후」 · 「`/new` 후」(같은 뜻의 말 포함)를 적으면 고유 단계를 마친 뒤 그 명령과 다음 세션 줄 두 줄 · 따로 입력 안내 · 위치를 보이고 턴을 끝낸다 — 압축 게이트의 ① · ② 와 같고 가드 2 가 선다. 「여기서 계속」(같은 뜻의 말 포함)은 ① 로 읽는다. 그 밖에 불분명하면 다시 묻는다.
    - 둘째 질문: 이 꼴에는 둘째 질문이 없다 — 둘째 질문을 띄워야 하는 호출은 압축 게이트로 띄운다.
  - `## 다음 세션 명령` 첫 문장 `①/② 가 노출하는 명령의 공통 규칙이다.` 뒤에: 「이어 가는 게이트에서는 그 줄이 ① 이 같은 턴에 따를 지시이자 부르지 못할 때 보일 줄이다.」
  - `### 가드 1` 둘째 문장 뒤에(기존 문장은 글자 그대로 둔다): 「이어 가는 게이트의 ① 의 완료 동작은 고유 단계를 마친 뒤 같은 턴에 다음 skill 을 부르는 것이다 — 부르지 않고 설명만 하고 끝내면 polite stop 이다.」
  - `### 가드 2` 끝에: 「이 가드는 압축 게이트의 ①/② 와 이어 가는 게이트의 기타 칸 「`/compact` 후」 · 「`/new` 후」 에 선다.」
  - `## 검증` 의 리뷰 레이어(2.) 뒤에: 「이어 가는 게이트는 ① 의 서술 블록 안에서 완료 동작(같은 턴 호출) · polite stop 금지 · 실패 갈래 셋이 함께 명시됐는가를 리뷰가 본다. 넘김 표의 행마다 그 주인 표면에 게이트 꼴의 앵커가 있는지는 `test_proceed_gate_adopters.sh` 가 잰다.」 `### 앵커는 각 skill 에 있고…` 첫 문단의 열거 끝에 「, 이어 가는 게이트 문단(intent-sync 「호출 모양」 · context-build 「나눈 일 — 이어 가는 게이트」 · spec-review 「로드맵 에픽이 아니면 — 이어 가는 게이트」)」 를 더한다.

- [ ] **Step 4: 정본 글자를 문 락을 새 글에 맞춘다**

`test_seed_at_path_handoff.sh:155-162`: `지휘 세션 없이 부른 \`spec-review\` 의 질문은 넷 그대로다` → `압축 게이트인 넘김의 질문은 넷 그대로다`, `옵션은 넷이고 순서가 고정이다(지휘 세션이 리뷰를 돌린 로드맵 에픽은 아래 「지휘자 아래 — 승인 질문 하나」)` → `압축 게이트의 옵션은 넷이고 순서가 고정이다(`. 같은 파일에 단언 하나를 더한다 — Step B 평탄화에 `**이어 가는 게이트 — 선택지 셋.**` · `부르지 않고 사유 한 줄` · `「여기서 계속」(같은 뜻의 말 포함)은 ① 로 읽는다` 가 있다.

- [ ] **Step 5: 질문 자리 목록에 정본 행을 더한다**

`shared/tests/fixtures/ask-sites.tsv` 의 proceed-gate 행들(46–48행) 뒤에:
`plugins/spec-distill/references/proceed-gate.md	꼬리	**이어 가는 게이트 — 선택지 셋.**			3`

- [ ] **Step 6: 돌린다**

Run: `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh; bash plugins/spec-distill/tests/test_seed_at_path_handoff.sh; bash shared/tests/test_ask_recommendation.sh; bash plugins/spec-distill/tests/test_stage_prose_trim.sh; bash plugins/spec-distill/tests/test_next_session_command.sh; bash plugins/spec-distill/tests/test_request_framing_open.sh; bash plugins/spec-distill/tests/test_end_gates.sh; bash plugins/spec-distill/tests/test_plain_gate_templates.sh`
Expected: `test_proceed_gate_adopters.sh` 만 FAIL 이고, 실패 줄은 세 채택자(`intent-sync` · `context-build` · `spec-review`)의 이어 가는 게이트 앵커 부재뿐이다 — Task 3 · 4 · 6 이 하나씩 푼다. 나머지는 PASS.

- [ ] **Step 7: 커밋**

```bash
git add plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/tests/test_proceed_gate_adopters.sh plugins/spec-distill/tests/test_seed_at_path_handoff.sh shared/tests/fixtures/ask-sites.tsv
git commit -m "feat(spec-distill): 진행 게이트 정본에 넘김 표와 이어 가는 게이트를 더한다"
```

- [ ] **Step 8: 망가뜨려 보기 — 락의 이빨(커밋 뒤에 한다)**

하나씩 바꾸고 `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh` 를 돌린 뒤 `git checkout HEAD -- plugins/spec-distill/references/proceed-gate.md` 로 되돌리고 `git diff HEAD --stat` 이 빈 것을 확인한다:
  - 표의 꼴 칸에서 `이어 가는 게이트` 를 모두 지운다 → 공허 통과 방지 단언 RED.
  - 표에서 `spec-review` 행 둘을 지운다 → 역방향 단언 RED(「정본을 채택했는데 넘김 표에 행이 없다」).
  - (양성 대조) 아무것도 바꾸지 않고 돌린다 → Step 6 과 같은 실패 줄만 나온다.

---

### Task 3: 의도 맞추기 끝 — 이어 가는 게이트

**AC:** AC2 · AC8(intent-sync 의 미커밋 예외)

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md` (frontmatter 1–8 · 32 · 371 근처 · `### 호출 모양` 1117–1180 · `### 두 가드` 1397–1405)
- Modify: `plugins/spec-distill/tests/test_seed_at_path_handoff.sh`
- Modify: `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Consumes: Task 2 의 앵커 다섯 · 정본 문단 이름 「이어 가는 게이트 — 선택지 셋」.

- [ ] **Step 1: 실패하는 단언을 쓴다 — `test_seed_at_path_handoff.sh`**

`### 호출 모양` 평탄화(`call`)에 대해: `이어서 컨텍스트 쌓기 (권장)` · `같은 턴에 Skill 도구로 \`spec-distill:context-build\` 를 \`@<seed 경로>\` 인자로 부른다` · `부르지 않고 사유 한 줄` · `«미커밋 — <사유>» 를 적은 채 부른다` 가 있다. `### 두 가드` 의 polite stop 불릿에 `컨텍스트 쌓기를 부르지 않고 설명만 하고 끝내는 것` 이 있다.

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_seed_at_path_handoff.sh`
Expected: FAIL — 새 단언 넷.

- [ ] **Step 3: intent-sync 를 고친다**
  - frontmatter `description`: 「다음 세션 첫 턴의 `/spec-distill:context-build @<seed 경로>` 가 가리키는」 → 「다음 단계의 첫 입력 `/spec-distill:context-build @<seed 경로>` 가 가리키는」, 「산출물은 문서가 아니라 다음 세션의 첫 턴이다.」 → 「산출물은 문서가 아니라 다음 단계(컨텍스트 쌓기)의 첫 입력이다.」 본문 32행 · 371행 근처의 같은 뜻 문장도 같게 맞춘다.
  - `### 호출 모양` 첫 문장 `**다음 세션의 첫 턴은 …** 한 줄입니다.` → `**다음 단계의 첫 입력은 \`/spec-distill:context-build @<seed 경로>\` 한 줄입니다.**`(뒤 `<seed 경로>` 는 `$SEED` 의 실제 값 … 문장은 그대로).
  - `게이트의 네 옵션은 이 모양을 그대로 씁니다` 문장 **앞**에 새 문단 `**제안이 없으면 — 이어 가는 게이트(선택지 셋).**` 을 둔다. 담을 것:
    - 「게이트 진입 때 읽은 정본의 「이어 가는 게이트 — 선택지 셋」 이다.」
    - 선택지: 「이어서 컨텍스트 쌓기 (권장)」(얻음: 이 대화의 맥락을 안고 컨텍스트 쌓기를 같은 턴에 시작한다 · 내줌: 맥락이 무거우면 컨텍스트 쌓기 중간에 자동 압축이 끼어들 수 있다) · 「수정 필요」(아래 표 ③ 의 설명 · 갈래) · 「멈춤」(아래 표 ④).
    - 완료 동작: 「아래 handoff 직전 커밋을 한 뒤 같은 턴에 Skill 도구로 `spec-distill:context-build` 를 `@<seed 경로>` 인자로 부른다.」
    - 미커밋 예외: 「커밋 판정이 멈추거나 워크트리가 아니어서 커밋하지 못했어도 멈추지 않는다 — 게이트 앞 글에 «미커밋 — <사유>» 를 적은 채 부른다(컨텍스트 쌓기는 seed 파일만 있으면 시작한다).」
    - 실패: 「Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다.」
    - 기타 칸: 「`/compact` 후」 · 「`/new` 후」 면 커밋한 뒤 아래 노출 모양의 두 줄과 따로 입력 안내 · 위치를 보이고 턴을 끝낸다(아래 두 가드의 cross-compact 가 선다). 「여기서 계속」 은 이어서 컨텍스트 쌓기로 읽는다.
  - `게이트의 네 옵션은 이 모양을 그대로 씁니다 — …` 문장 앞에 「**둘째 질문이 뜨면 — 압축 게이트(선택지 넷).**」 한 줄을 두고, 그 문장은 글자 그대로 둔다. 표 ① 행: `` `/compact` 후 다음 세션 줄(`/spec-distill:context-build @<seed 경로>` 또는 둘째 질문에서 고른 단계의 줄) (권장) — 커밋 후, 두 줄 명령을 노출하고 **턴 종료** `` · ② 행도 같은 꼴로 `/new`. 표 ③ · ④ 행과 설명 칸은 그대로(`tsv:98` 의 끝 글자 `컨텍스트 쌓기가 시작되지 않아 다시 불러야 이어진다 |` 를 지킨다).
  - **handoff 직전 커밋** 머리 `(①/② 에서만)` → `(이어 가는 게이트의 「이어서 컨텍스트 쌓기」 · 기타 칸의 「/compact 후」 · 「/new 후」 · 압축 게이트의 ①/② 에서만)`. 「명령 노출(①/②) 바로 앞입니다」 는 「같은 턴 호출 또는 명령 노출(①/②) 바로 앞입니다」 로 — `명령 노출(①/②) 바로 앞` 글자를 지킨다. 「③(수정)·④(멈춤)에서는」 → 「수정 · 멈춤에서는」.
  - `### 두 가드`:
    - polite stop 불릿: 첫 문장 `①/② 는 둘 다 핸드오프입니다.` 앞에 「이어 가는 게이트의 「이어서 컨텍스트 쌓기」 에서 polite stop 은 컨텍스트 쌓기를 부르지 않고 설명만 하고 끝내는 것입니다.」 를 두고 뒤 글은 그대로.
    - cross-compact 불릿: `①/② 어느 쪽이든` → `압축 게이트의 ①/② 어느 쪽이든`(뒤 글 그대로). 끝에 「이어 가는 게이트의 「이어서 컨텍스트 쌓기」 는 명령을 노출하지 않으므로 이 가드가 서지 않는다 — 같은 턴에 컨텍스트 쌓기를 부르는 것이 그 완료다.」
  - `정본(\`proceed-gate.md\`)의 본문 규칙대로` 는 이 파일에 한 번뿐이어야 한다 — 새 문단에 다시 쓰지 않는다. `다음 세션 줄을 노출하지 않는다` 라는 글자를 `### 호출 모양` 에 쓰지 않는다.

- [ ] **Step 4: 질문 자리 목록에 행을 더한다**

tsv 99행 뒤: `plugins/spec-distill/skills/intent-sync/SKILL.md	꼬리	**제안이 없으면 — 이어 가는 게이트(선택지 셋).**			3`

- [ ] **Step 5: 돌린다**

Run: `bash plugins/spec-distill/tests/test_seed_at_path_handoff.sh; bash plugins/spec-distill/tests/test_request_framing_open.sh; bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh; bash shared/tests/test_ask_recommendation.sh; bash plugins/spec-distill/tests/test_stage_prose_trim.sh; bash plugins/spec-distill/tests/test_next_session_command.sh; bash plugins/spec-distill/tests/test_plain_gate_templates.sh; bash plugins/spec-distill/tests/test_framing_raw_source.sh`
Expected: 모두 PASS, 단 `test_proceed_gate_adopters.sh` 는 `context-build` · `spec-review` 의 이어 가는 게이트 앵커 부재만 FAIL 로 남는다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/tests/test_seed_at_path_handoff.sh shared/tests/fixtures/ask-sites.tsv
git commit -m "feat(spec-distill): 의도 맞추기 끝에서 승인하면 같은 턴에 컨텍스트 쌓기를 부른다"
```

---

### Task 4: 컨텍스트 쌓기 끝 — 나눈 일의 이어 가는 게이트

**AC:** AC3 · AC4(하나짜리 brief 의 넷짜리 호출 · `/compact` 권장 · 가드 2 는 글자 그대로 — `test_conducting_interview_stage.sh` · `test_brief_review_entry.sh` 의 기존 단언이 지킨다) · AC8(커밋하지 못한 갈래)

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md` (B-0 271 근처 · B-1 442–466 · B-2 533–543 · B-3 568–590 · 「로드맵 잡기 줄」 654–657 · B-4 659–669)
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md:570`
- Modify: `plugins/spec-distill/skills/context-build/references/state-file.md:129`
- Modify: `plugins/spec-distill/tests/test_end_gates.sh` · `test_superpowers_presence.sh` · `test_decompose_surface.sh`
- Modify: `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Consumes: Task 2 의 앵커 다섯.
- Produces: B-3 의 새 불릿 머리 `- **나눈 일 ① 확정하고 이어서 로드맵 잡기**:` — 락의 창 시작점. `- **① ` 으로 시작하지 않아 기존 `b3_opt1` · `b3_opt2` 창(`^- \*\*① ` ~ `^- \*\*② ` ~ `^- \*\*③ `)을 건드리지 않는다. 이 불릿은 ④ 불릿 뒤 · `**끝내기 커밋` 앞에 둔다.

- [ ] **Step 1: 실패하는 단언을 쓰고 옛 글자를 새 글자로 바꾼다**
  - `test_decompose_surface.sh`: `^- \*\*나눈 일 ① ` 부터 다음 `^- \*\*` 앞까지 창에 `같은 턴에 Skill 도구로 \`spec-distill:roadmap-draft\` 를` · `커밋하지 않았으면(「커밋하지 않았다」 · 「커밋이 실패했다」 줄) 부르지 않고` · `손으로 커밋할 파일 목록` 이 있다. 105행 `나눈 일은 B-3 의 「로드맵 잡기 줄 — 나눈 일」 대로 끝낸다.` → `나눈 일은 이 선택지 대신 「확정하고 이어서 로드맵 잡기 (권장)」 를 띄운다`.
  - `test_superpowers_presence.sh`: 78행 → 위와 같은 새 글자. 81행 `나눈 일은 「확정하고 끝낸다」 의 절차를 …` → `나눈 일의 기타 칸은 B-3 「나눈 일 — 기타 칸」 을 따른다`. B-1 의 `{label:` 줄 수 3 단언(67행)은 그대로 둔다(새 라벨을 `{label:` 줄로 쓰지 않는다).
  - `test_end_gates.sh`: 43행(B-2 이름 표의 분해된 일 행) → B-2 창에 `**나눈 일 — 이어 가는 게이트(선택지 셋).**` · `「확정하고 이어서 로드맵 잡기 (권장)」` 가 있고 `확정하고 /compact 후 로드맵 잡기로` 가 없다. 77행 → `「같은 턴에서 호출하지 말 것」은 압축 게이트(하나짜리 brief)에만 선다`. 269행 → `로드맵 잡기를 같은 턴에 부르지 않고 끝나는 갈래`. 44행(`| 로드맵 잡기 — 결과물을 읽어 에픽 표를 짜고 로드맵을 만든다 |`)은 지운다 — 그 행이 사라진다. 지운 확인은 `docs/testing.md` 「지우기 · 합치기 · 줄이기」 대로 커밋 메시지 본문에 한 줄 기록한다(뭘 · 왜: 행이 문단으로 옮겼고 새 단언이 같은 뜻을 문다).

- [ ] **Step 2: 돌려 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_decompose_surface.sh; bash plugins/spec-distill/tests/test_superpowers_presence.sh; bash plugins/spec-distill/tests/test_end_gates.sh`
Expected: FAIL — 바꾼 · 더한 단언들.

- [ ] **Step 3: finishing.md 를 고친다**
  - **B-1**: JS 블록(세 `{label:`)은 그대로 둔다. 블록 아래 「끝 질문의 답은 …」 문장 앞에 한 문장: 「나눈 일이면 첫 선택지를 「확정하고 이어서 로드맵 잡기 (권장)」(얻음: 확정을 커밋하고 이 대화의 맥락을 안고 로드맵 잡기를 같은 턴에 시작한다 · 내줌: 맥락이 무거우면 로드맵 잡기 중간에 자동 압축이 끼어들 수 있다)로 바꿔 띄운다 — 로드맵 잡기는 superpowers 없이 돈다.」 「**확정하고 끝낸다**」 불릿에서 `나눈 일이면 Step A 8 의 위험 번호 검사 → ` 를 빼고, 끝 문장 `나눈 일은 B-3 의 「로드맵 잡기 줄 — 나눈 일」 대로 끝낸다.` → `나눈 일은 이 선택지 대신 「확정하고 이어서 로드맵 잡기 (권장)」 를 띄운다.` 그 아래 새 불릿 `- **확정하고 이어서 로드맵 잡기**(나눈 일) — B-3 의 「나눈 일 ①」 과 같다.` 기타 칸 불릿의 나눈 일 문장 → `나눈 일의 기타 칸은 B-3 「나눈 일 — 기타 칸」 을 따른다.` (「(b) superpowers 가 없을 때의 B-1 끝 질문 (선택지 셋)」 은 그대로 맞다 — 선택지는 여전히 셋이다.)
  - **B-2**: `**①② 이름 — 일의 모양에 따라.**` 문단의 첫 줄 `위 호출은 하나짜리 brief 에 둘째 질문이 없을 때의 모양이다. 선택지 넷의 …` → `위 호출은 하나짜리 brief 에 둘째 질문이 없을 때의 모양이다. 하나짜리 brief 에서는 선택지 넷의 개수 · 순서 · \`(권장)\` 은 어느 경우든 그대로이고 …`(`선택지 넷의 개수 · 순서 · \`(권장)\` 은 어느 경우든 그대로` 글자를 지킨다). 이름 표에서 「분해된 일」 행을 지운다. 표 아래 「분해된 일의 ①② 설명은 …」 문장(541행 뒷부분)을 지운다. 그 자리에 새 문단 `**나눈 일 — 이어 가는 게이트(선택지 셋).**`: 「「나눈다」 로 끝난 일은 위 호출 대신 정본의 「이어 가는 게이트 — 선택지 셋」 으로 묻는다 — 질문 본문 · 게이트 앞 글은 위와 같고 선택지만 다르다: 「확정하고 이어서 로드맵 잡기 (권장)」(얻음: 확정을 커밋하고 이 대화의 맥락을 안고 로드맵 잡기를 같은 턴에 시작한다 · 내줌: 맥락이 무거우면 로드맵 잡기 중간에 자동 압축이 끼어들 수 있다) · 「확정 목록 수정」(위 호출의 같은 이름 설명) · 「brief만 종료」(위 호출의 같은 이름 설명). 응답은 B-3 의 「나눈 일 ①」 · 「나눈 일 ② · ③」 이다.」 — 설명 셋의 「얻음:」 · 「내줌:」 을 이 문단 안에 글자로 쓴다(질문 자리 목록이 센다). `**둘째 질문 — 다른 다음 단계.**` 문단은 글자 그대로 둔다.
  - **B-3**: 「이름이 바뀌어도 절차는 같다.」 문단 → 「아래 ①② 는 B-2 이름 표의 어느 이름으로 골랐든 같은 절차이고 둘째 줄만 다르다 — 둘째 질문에서 제안을 골랐으면 위 「다른 다음 단계의 줄」, 그 밖에는 위 brief 줄이다. 「같은 턴에서 호출하지 말 것」은 압축 게이트(하나짜리 brief)에만 선다 — 그 줄이 부르는 skill(고른 skill 포함) 모두에. 나눈 일은 아래 「나눈 일 ①」 이 같은 턴에 로드맵 잡기를 부른다.」 ① 불릿에서 `분해된 일이면 Step A 8 의 위험 번호 검사 → ` 와 `(분해된 일이면 아래 「로드맵 잡기 줄 — 나눈 일」)` 를 뺀다. ③ 불릿 끝에 「나눈 일이면 「나눈 일 ①」(B-1 의 같은 이름 포함)도 같다.」 ④ 불릿의 `— 나눈 일이면 그 한 줄 뒤에 아래 「로드맵 잡기 줄 — 나눈 일」 을 낸다` 는 그대로. ④ 불릿 뒤에 새 불릿 셋:
    - `- **나눈 일 ① 확정하고 이어서 로드맵 잡기**: 확정 반영 절차 → brief 재저장 → \`check_brief.py gate\` 재실행(통과 확인) → Step A 8 의 위험 번호 검사 → 아래 커밋 펜스(\`context-commit\`) → 펜스가 「brief · audit · 상태 파일을 커밋했다」 줄을 냈으면 같은 턴에 Skill 도구로 \`spec-distill:roadmap-draft\` 를 \`@<결과물 절대경로>\` 인자로 부른다(경로 치환은 아래 「로드맵 잡기 줄 — 나눈 일」 과 같다). 커밋하지 않았으면(「커밋하지 않았다」 · 「커밋이 실패했다」 줄) 부르지 않고 사유 한 줄 · 손으로 커밋할 파일 목록 · 로드맵 잡기 줄 · 위치를 보이고 턴을 끝낸다 — 로드맵 잡기는 커밋된 결과물이 있어야 시작한다. Skill 도구가 그 skill 을 찾지 못하거나 거부해도 부르지 않고 사유 한 줄 · 로드맵 잡기 줄 · 위치를 보이고 턴을 끝낸다. 부르지 않은 채 설명만 하고 끝내면 polite stop 이다.`
    - `- **나눈 일 ② 확정 목록 수정 · ③ brief만 종료**: 위 ③ · ④ 그대로.`
    - `- **나눈 일 — 기타 칸**: 「/compact 후」 · 「/new 후」 면 「나눈 일 ①」 을 커밋 펜스까지 돈 뒤 그 명령과 로드맵 잡기 줄 두 줄을 아래 문단대로 보이고 **턴 종료(STOP)** 한다 — 같은 턴에서 로드맵 잡기를 호출하지 않고, 진입은 사용자가 두 줄을 입력한 **다음 턴**의 사용자 트리거로만 일어난다. 「여기서 계속」 은 「나눈 일 ①」 로 읽는다.`
  - **끝내기 커밋** 굵은 문장은 글자 그대로 두고 바로 뒤에: 「나눈 일 ①(B-1 의 같은 이름 포함)은 확정 반영 · 게이트 재실행 통과 · 위험 번호 검사 통과 뒤 로드맵 잡기를 부르기 전, 한 번.」
  - **B-0**(271행 근처) 「…「확정하고 끝낸다」 를 고를 때만 일어납니다.」 문장은 그대로 두고 뒤에: 「나눈 일이면 「확정하고 이어서 로드맵 잡기」(B-2 · B-1)를 고를 때도 일어난다.」
  - **로드맵 잡기 줄 — 나눈 일**(654행) 첫 두 문장 → 「「나눈다」 로 끝난 일이 로드맵 잡기를 같은 턴에 부르지 않고 끝나는 갈래 — `brief만 종료`(나눈 일 ③ · B-1) · 「나눈 일 ①」 에서 부르지 못함 · 「나눈 일 — 기타 칸」 — 는 커밋했으면 로드맵 잡기 줄 `/spec-distill:roadmap-draft @<결과물 절대경로>` 를 *그대로 보이게* 노출하고 git 작업 트리 루트의 절대경로를 함께 낸다. 기타 칸의 「/compact 후」 면 맨 `/compact` 를, 「/new 후」 면 맨 `/new` 를 첫 줄로 더해 두 줄을 따로 입력하라는 안내를 함께 낸다. 그 밖의 갈래는 로드맵 잡기 줄 한 줄이다.」 655 · 656 행은 그대로. 657행 → 「「나눈 일 ①」 로 이 세션에서 이어 가도 로드맵 잡기는 결과물 읽기를 기준으로 하고 이 대화는 보탬으로만 쓴다(로드맵 잡기 `## 1. 읽기`). 「spec 하나로」 면 위 brief 줄 그대로다.」
  - **B-4**: polite stop 불릿의 괄호 `(①/② 의 완료는 B-3 대로 두 줄과 위치를 노출하고 턴을 끝내는 것이다 — 분해된 일이면 둘째 줄이 로드맵 잡기 줄이다)` → `(하나짜리 brief 의 ①/② 의 완료는 B-3 대로 두 줄과 위치를 노출하고 턴을 끝내는 것이다. 나눈 일의 이어 가는 게이트에서 「나눈 일 ①」 의 완료는 같은 턴에 로드맵 잡기를 부르는 것이다 — 부르지 않고 설명만 하고 끝내도 polite stop 이다)`. `(a) 위 proceed 게이트를 거치거나(①/②/③/④)` → `(a) 위 proceed 게이트를 거치거나(①/②/③/④ · 나눈 일은 선택지 셋)`. cross-compact 불릿은 `예외는 없습니다` 를 지키고 그 앞에 「이 가드는 하나짜리 brief 의 ①/② 와 「나눈 일 — 기타 칸」 의 「/compact 후」 · 「/new 후」 에 선다 — 「나눈 일 ①」 은 명령을 노출하지 않는다.」 를 둔다.
- [ ] **Step 4: context-build SKILL.md · state-file.md**
  - `SKILL.md:570` 「나누면 결과물을 확정 · 커밋한 뒤 로드맵 잡기 줄을 낸다」 → 「나누면 결과물을 확정 · 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다」.
  - `state-file.md:129` 괄호 `(①/② 와 B-1 끝 질문의 「확정하고 끝낸다」` 에 「 · 「나눈 일 ①」」 를 더한다.
- [ ] **Step 5: 질문 자리 목록**

tsv 29행 뒤: `plugins/spec-distill/skills/context-build/references/finishing.md	꼬리	**나눈 일 — 이어 가는 게이트(선택지 셋).**			3`. B-1 의 새 문장(얻음 · 내줌 한 쌍)은 24행의 범위(`multiSelect: false` 까지) 밖이다 — 행을 더한다: `…finishing.md	꼬리	나눈 일이면 첫 선택지를 「확정하고 이어서 로드맵 잡기 (권장)」			1`. 판정기가 그 문장이 다른 행의 범위를 넘는다고 하면 앵커 글을 줄인다.

- [ ] **Step 6: 돌린다**

Run: `for t in test_decompose_surface test_superpowers_presence test_end_gates test_conducting_interview_stage test_brief_review_entry test_interview_state_flow test_review_handoff_order test_next_session_command test_stage_prose_trim test_plain_gate_templates test_proceed_gate_adopters; do bash plugins/spec-distill/tests/$t.sh >/dev/null 2>&1 && echo "PASS $t" || echo "FAIL $t"; done; bash shared/tests/test_ask_recommendation.sh; bash shared/tests/test_window_phrases.sh`
Expected: `test_proceed_gate_adopters` 는 `spec-review` 의 이어 가는 게이트 앵커 부재만 FAIL, 나머지 PASS. FAIL 이면 그 테스트를 단독으로 돌려 줄을 읽는다.

- [ ] **Step 7: 망가뜨려 보기** — 「나눈 일 ①」 불릿에서 `부르지 않고` 를 지우면 `test_decompose_surface.sh` RED, 그 불릿 머리를 `- **① 확정하고 이어서…` 로 바꾸면 `test_conducting_interview_stage.sh` 의 b3 창 단언 RED 를 확인하고 되돌린다.

- [ ] **Step 8: 커밋**

```bash
git add plugins/spec-distill/skills/context-build plugins/spec-distill/tests/test_end_gates.sh plugins/spec-distill/tests/test_superpowers_presence.sh plugins/spec-distill/tests/test_decompose_surface.sh shared/tests/fixtures/ask-sites.tsv
git commit -m "feat(spec-distill): 나눈 일의 컨텍스트 쌓기 끝에서 승인하면 같은 턴에 로드맵 잡기를 부른다"
```

---

### Task 5: 로드맵 잡기 — 같은 세션 대화를 보탬으로

**AC:** AC6

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md:92`
- Modify: `plugins/spec-distill/tests/test_roadmap_draft_skill.sh:48`

- [ ] **Step 1: 단언을 바꾼다** — 48행 `같은 세션에서 이어 왔어도 대화가 아니라 이 읽기부터 한다` → 셋: `같은 세션에서 컨텍스트 쌓기에 이어 불렸어도 이 읽기부터 한다` · `대화(조사 · 사용자 말)는 에픽 표를 짜는 보탬으로 쓴다` · `대화에서 온 근거: <에픽 번호> — <한 줄>`. 부재 하나: `대화가 아니라 이 읽기부터`.
- [ ] **Step 2: 돌려 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh` · Expected: FAIL.
- [ ] **Step 3: 고친다** — 92행 마지막 문장 `같은 세션에서 이어 왔어도 대화가 아니라 이 읽기부터 한다.` → 「같은 세션에서 컨텍스트 쌓기에 이어 불렸어도 이 읽기부터 한다 — 기준은 결과물이다. 그 대화(조사 · 사용자 말)는 에픽 표를 짜는 보탬으로 쓴다. 대화에만 있고 결과물에 없는 것을 분해안에 쓰면 `## 2.` 의 근거 줄과 같은 자리(표 아래)에 `대화에서 온 근거: <에픽 번호> — <한 줄>` 줄로 밝힌다 — 표에 칸을 더하지 않는다.」 번호 · 날짜 · 판 문자열을 쓰지 않는다.
- [ ] **Step 4: 돌린다** — Run: `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh; bash plugins/spec-distill/tests/test_stage_prose_trim.sh; bash plugins/spec-distill/tests/test_decompose_surface.sh; bash plugins/spec-distill/tests/test_entry_guidance.sh` · Expected: PASS.
- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/tests/test_roadmap_draft_skill.sh
git commit -m "feat(spec-distill): 로드맵 잡기가 같은 세션의 대화를 보탬으로 쓰고 출처를 밝힌다"
```

---

### Task 6: spec 리뷰 승인 — 이어 가는 게이트와 설계문서 커밋 펜스

**AC:** AC7 · AC8(커밋 거절 · 부르기 실패 갈래)

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md` (`## 게이트` 700–824)
- Create: `plugins/spec-distill/tests/test_spec_review_commit_fence.sh`
- Modify: `shared/tests/fixtures/ask-sites.tsv`

**Interfaces:**
- Produces: 펜스 표지 `<!-- spec-commit:begin -->` · `<!-- spec-commit:end -->`. 펜스 입력은 앞에 붙인 `spec_path` 경로 대입 줄과 `SD`. 마지막 줄 판결 셋:
  - `spec-commit: CLEAN` — 커밋되지 않은 변경이 없다
  - `spec-commit: COMMITTED <짧은 해시>` — 설계문서 하나를 커밋했다
  - `spec-commit: REFUSED <사유>` — 커밋하지 않았다(그 앞 줄 `[spec-distill] 커밋하지 않았다 — <사유>. 직접 커밋하라: <spec_path>`)
- 판정 차례(`context-commit` 펜스의 본): `spec_path` 비었거나 없음 → REFUSED · `git -C <폴더> rev-parse --show-toplevel` 실패 → REFUSED(git 저장소가 아니다) · `state_path.py path-inside --root "$top" "$spec_path"` 실패 → REFUSED(작업 트리 밖 · 링크) · `git status --porcelain -- <spec>` 가 비면 CLEAN · `repo_defaults.py default-branch --check-remote --root "$top"` 실패 → REFUSED · 지금 브랜치 없음(detached) → REFUSED · 지금 브랜치 = 기본 브랜치 → REFUSED · `git add -- "$spec_path"` 뒤 `git commit -q --only -m "docs(spec): <파일 이름에서 .md 를 뗀 것> 리뷰 결과" -- "$spec_path"` 실패 → REFUSED(커밋이 실패했다 rc N) · 성공 → COMMITTED.

- [ ] **Step 1: 펜스 테스트를 먼저 쓴다 — `test_spec_review_commit_fence.sh`**

본: `plugins/spec-distill/tests/test_ledger_wiring.sh` 의 펜스 뽑기. SKILL.md 에서 두 표지 사이 bash 블록을 뽑아, 케이스마다 `mktemp -d` 아래 새 git 저장소(`git init -q -b feat` · `origin` 은 같은 폴더의 bare 저장소로 두고 `main` 을 기본으로 push · `git remote set-head origin main`)에 설계문서 하나를 두고 `spec_path=<절대경로>` 대입 줄 + 펜스를 `bash` 로 돌린다. `cd ""` 함정을 피해 `mktemp` 결과가 비면 멈춘다. 케이스(마지막 줄을 잰다):
  - `test_clean` — 커밋된 그대로 → `spec-commit: CLEAN`
  - `test_commits_only_spec` — 설계문서를 고치고 다른 파일 `other.txt` 를 `git add` 해 둔 채 → `spec-commit: COMMITTED `, `git show --name-only HEAD` 에 설계문서만, `git diff --cached --name-only` 에 `other.txt` 가 남는다
  - `test_refuses_default_branch` — `main` 위에서 고친 채 → `spec-commit: REFUSED ` 와 앞 줄 `직접 커밋하라: <spec_path>`, HEAD 그대로
  - `test_refuses_detached` — `git checkout -q --detach` 뒤 → `REFUSED`
  - `test_refuses_outside_git` — git 밖 폴더의 파일 → `REFUSED`
  - `test_refuses_empty_input` — `spec_path=` 빈 값 → `REFUSED`

  `chmod +x` 하고 `git ls-files -s` 로 100755 확인(커밋 단계에서).

- [ ] **Step 2: 돌려 실패를 본다** — Run: `bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh` · Expected: FAIL — 표지가 없다.

- [ ] **Step 3: SKILL.md 를 고친다**
  - `승인 게이트 **2단계**의 옵션 넷 — …` 문장 **앞**(「승인 게이트를 띄우기 직전에 `$spec_path` …」 문단 뒤)에 새 문단 `**로드맵 에픽이 아니면 — 이어 가는 게이트(선택지 셋).**`. 담을 것:
    - 「설계문서 frontmatter 에 `roadmap:` 줄이 없고 지휘 세션 없이 부른 리뷰면 2단계 질문은 정본의 「이어 가는 게이트 — 선택지 셋」 이다 — 「승인 — 이어서 계획 작성 (권장)」(얻음: 이 대화의 맥락을 안고 계획 작성을 같은 턴에 시작한다 · 내줌: 맥락이 무거우면 계획 작성 중간에 자동 압축이 끼어들 수 있다) · 「수정 필요」(얻음: 넘기기 전에 지적대로 설계를 고칠 길이 열린다 · 내줌: 리뷰를 다시 돌아 계획 시작이 늦어진다) · 「멈춤」(얻음: 리뷰 상태를 그대로 두고 끝낸다 · 내줌: 계획이 시작되지 않아 다시 불러야 이어진다). 「수정 필요」 는 아래 ③ 의 후속 갈래 그대로, 「멈춤」 은 ④ 다.」
    - 완료 동작: 「승인이면 `### 미커밋 확인` 을 돈 뒤 아래 커밋 펜스를 돈다. 판결이 `spec-commit: CLEAN` 이나 `spec-commit: COMMITTED` 면 같은 턴에 아래 다음 세션 줄의 지시를 따른다 — `@<spec_path>` 는 이 세션에서 그 파일을 읽는 것으로 갈음하고, Skill 도구로 `superpowers:writing-plans` 를 부른 뒤 운반 문장의 지시를 따른다.」
    - 실패: 「판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없거나 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 한 줄 · 다음 세션 줄 · 손으로 커밋할 설계문서 경로(커밋하지 못했을 때) · 위치를 보이고 턴을 끝낸다. 승인을 고르고 계획 작성을 부르지 않은 채 설명만 하고 끝내면 polite stop 이다.」
    - 기타 칸: 「`/compact` 후」 · 「`/new` 후」 면 미커밋 확인 · 커밋 펜스를 돈 뒤 그 명령과 다음 세션 줄 두 줄을 아래 ①/② 와 같이 보이고 턴을 끝낸다(아래 정지 요건이 선다). 「여기서 계속」 은 승인으로 읽는다.
  - `승인 게이트 **2단계**의 옵션 넷 — 정본 Step B 표를 이 skill 어휘로 채운 것이다(…)` 의 앞 글자 `승인 게이트 **2단계**의 옵션 넷` 은 그대로 두고, 바로 뒤를 「— 지휘 세션 없이 부른 로드맵 에픽(설계문서 frontmatter `roadmap:`)의 압축 게이트다. 정본 Step B 표를 이 skill 어휘로 채운 것이다(지휘 세션이 돌린 로드맵 에픽은 아래 「지휘 세션이 돌린 리뷰면 — 승인 질문 하나」 셋):」 로. 표 네 행은 글자 그대로 둔다(`| ① |` · `| ② |` 각 한 행 · 둘 다 `미커밋 확인` — `test_review_hook_removed.py` · `test_review_handoff_order.sh` 가 문다). 712행 「지휘 세션 없이 부른 로드맵 에픽의 리뷰면 위 표의 설명에서 …」 → 「이 표는 로드맵 에픽의 것이라 설명의 「계획 작성」 · 「계획 시작」 · 「계획이 시작」은 「지휘자 호출」 쪽 말로 바꿔 쓴다 — …(뒤 그대로)」.
  - 다음 세션 줄 아래 「①/② 는 첫 줄(…)과 이 줄을 노출하고 …(규칙 1 · 7).」 뒤에: 「이어 가는 게이트의 「승인」 은 이 줄의 지시를 같은 턴에 따르고, 부르지 못할 때 이 줄을 보인다.」
  - `- **①/② 의 정지 요건**` 불릿: 머리와 뒤 글을 그대로 두고 `— 두 줄을 노출한 자리에서` → `— 압축 게이트(로드맵 에픽)나 기타 칸의 「/compact 후」 · 「/new 후」 로 두 줄을 노출한 자리에서`.
  - `- **polite stop 금지 (AP2)**` 불릿: `①/② 의 완료는 미커밋 확인 → 두 줄과 위치 노출 → 턴 종료다.` 뒤에 「이어 가는 게이트의 「승인」 의 완료는 미커밋 확인 → 커밋 펜스 → 같은 턴에 `writing-plans` 를 부르는 것이다.」
  - `### 미커밋 확인 — ①/② 직전` → `### 미커밋 확인 — 진행 직전`. 「진행은 막지 않는다.」 → 「압축 게이트에서는 진행을 막지 않는다. 이어 가는 게이트의 「승인」 이면 이 펜스 다음에 아래 커밋 펜스를 돈다.」
  - `<!-- uncommitted-check:end -->` 뒤(같은 `## 게이트` 안, `## degrade 채널` 앞)에 `### 커밋 — 이어 가는 게이트의 승인` 절: 한 문장 「설계문서 하나만 경로를 정해 커밋한다 — 이미 stage 된 다른 파일을 끌어들이지 않는다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다.」 + 표지 둘 사이 bash 펜스(Interfaces 의 판정 차례 그대로 · 첫 줄은 이 파일의 다른 펜스와 같은 `SD=` 줄 · 모든 출구에서 마지막 줄이 판결).
- [ ] **Step 4: 질문 자리 목록** — tsv 66행 앞: `plugins/spec-distill/skills/spec-review/SKILL.md	꼬리	**로드맵 에픽이 아니면 — 이어 가는 게이트(선택지 셋).**			3`
- [ ] **Step 5: 돌린다**

Run: `for t in test_spec_review_commit_fence test_review_handoff_order test_entry_guidance test_reviewing_spec_entry_fence test_proceed_gate_adopters test_next_session_command test_plain_gate_templates test_seed_at_path_handoff; do bash plugins/spec-distill/tests/$t.sh >/dev/null 2>&1 && echo "PASS $t" || echo "FAIL $t"; done; python3 plugins/spec-distill/tests/test_review_hook_removed.py; bash shared/tests/test_ask_recommendation.sh; bash shared/tests/test_docreview_advice_procedure.sh`
Expected: 모두 PASS — `test_proceed_gate_adopters.sh` 도 이제 전부 PASS 다.

- [ ] **Step 6: 망가뜨려 보기** — 펜스의 `--only` 를 지우면 `test_commits_only_spec` RED · 기본 브랜치 비교 줄을 지우면 `test_refuses_default_branch` RED 를 확인하고 되돌린다(`git diff HEAD` 로 원상 확인).
- [ ] **Step 7: 커밋**

```bash
chmod +x plugins/spec-distill/tests/test_spec_review_commit_fence.sh
git add plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/tests/test_spec_review_commit_fence.sh shared/tests/fixtures/ask-sites.tsv
git ls-files -s plugins/spec-distill/tests/test_spec_review_commit_fence.sh   # 100755 확인
git commit -m "feat(spec-distill): spec 리뷰 승인 뒤 설계문서를 커밋하고 같은 턴에 계획 작성을 부른다"
```

---

### Task 7: README · CHANGELOG · 판

**AC:** AC9

**Files:**
- Modify: `plugins/spec-distill/README.md` (40–42 · 56 · 61 · 147 · 431 근처)
- Modify: `plugins/spec-distill/CHANGELOG.md` (맨 위 새 항목)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`

- [ ] **Step 1: README** — 40–41행 「다음 세션 첫 턴」 → 「다음 단계 첫 입력」(`/context-build @<seed 경로>` 글자는 지킨다). 42행 → `▼ [확정 — proceed 게이트] ①이어서 컨텍스트 쌓기 · ②수정 필요 · ③멈춤  (다른 다음 단계를 제안하면 ①/compact 후 · ②/new 후 · ③수정 필요 · ④멈춤)`. 56행 → 하나짜리 brief 는 지금 그대로, 나눈 일은 `①확정하고 이어서 로드맵 잡기 · ②확정 목록 수정 · ③brief만 종료` 를 덧붙인다. 61행 → `[5] proceed 게이트 → 승인이면 설계문서 커밋 뒤 같은 턴에 writing-plans (로드맵 에픽은 /compact 후 지휘자 줄 · 지휘 세션이 돌린 로드맵 에픽은 승인 질문 하나 → 같은 턴에 계획 담당자)`. 147행 AP2 요약과 431행 superpowers 부재 끝 질문 설명을 같은 뜻으로 맞춘다(431행의 `「brief만 종료」 는 확정하지 않고 커밋` 글자는 지킨다).
- [ ] **Step 2: CHANGELOG** — 맨 위에 `## [<머지 시점 판의 다음 minor>] — <머지 날짜>`:
  - 머리 한 줄: 「호출 이름(slash 명령 · skill 이름)은 그대로다.」
  - `### Changed` — ① 진행 게이트 정본의 넘김 표 · 「이어 가는 게이트 — 선택지 셋」(승인하면 같은 턴에 다음 skill 을 부른다 · 부르지 못하면 사유 · 줄 · 위치) ② intent-sync 끝(제안이 없으면 이어 가는 게이트 · 미커밋이어도 알리고 부른다) ③ context-build 나눈 일 끝(superpowers 가 없을 때 포함 · 커밋하지 못하면 부르지 않는다) ④ spec-review 승인(로드맵 에픽이 아니면 설계문서를 경로 지정 커밋한 뒤 같은 턴에 writing-plans · 로드맵 에픽은 그대로) ⑤ roadmap-draft 가 같은 세션 대화를 보탬으로 쓰고 「대화에서 온 근거」 줄로 밝힌다. 재결정 기록 세 칸: 원래 「세 넘김 게이트의 첫 선택지는 `/compact` 후 다음 단계 (권장)(2026-10-12 — 작업 목록이 `/compact` 뒤에 남는다)」 / 재결정 「맥락이 바뀌는 넘김에만 `/compact` — 이어지는 넘김은 승인하면 같은 턴에 잇는다」 / 근거 「사용자 원문 2026-11-30 — 「brainstorming 같이 내 생각에 맥락이 바뀌는 곳에서 하는거가 맞지 않나인데」 · 「의도 맞추기 다음은 compact 안 해」」.
  - `### Removed` — 이어 가는 게이트(의도 맞추기 끝의 제안 없는 호출 · 나눈 일의 컨텍스트 쌓기 끝 · 로드맵 에픽이 아닌 spec 리뷰 승인)의 `/compact` · `/new` 선택지. 사용자가 설계 승인 게이트에서 승인한 재건(2026-11-30, 「미커밋 확인 → /compact 후 계획 (권장)」)이라 deprecation 창 없이 뺀다 — 같은 일은 기타 칸 「/compact 후」 · 「/new 후」 로 남는다.
  - `### Added` — spec-review `## 게이트` 의 설계문서 커밋 펜스(판결 줄 `spec-commit: CLEAN` · `COMMITTED <해시>` · `REFUSED <사유>`).
- [ ] **Step 3: 판** — `git fetch origin && git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep version` 의 판에서 minor 를 올려 `plugin.json` 에 적고 CHANGELOG 머리 판과 맞춘다. 판 · 날짜는 머지 직전에 다시 견준다(Global Constraints).
- [ ] **Step 4: 돌린다** — Run: `bash plugins/spec-distill/tests/test_readme_sync.sh; bash plugins/spec-distill/tests/test_seed_at_path_handoff.sh; bash plugins/spec-distill/tests/test_stage_prose_trim.sh; bash plugins/spec-distill/tests/test_end_gates.sh` · Expected: PASS.
- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json
git commit -m "docs(spec-distill): 넘김 맥락 정리를 README · CHANGELOG 에 싣고 판을 올린다"
```

---

### Task 8: 머지 전 대조 · 걸어 보기 · 최종 리뷰

**AC:** AC10 · (AC5 는 미룸 — Task 1)

**Files:** 없음(확인 · 보고 파일만 — git 이 추적하지 않는 `.superpowers/handoff-compact/`)

- [ ] **Step 1: 기본 브랜치를 다시 합친다** — `git fetch origin && git merge --no-edit origin/main`. 로드맵 `2026-11-29-issue-337-followup-brief` 의 에픽(E4 · E5 등)이 같은 파일을 바꿨으면 충돌을 풀고, 판은 Task 7 Step 3 대로 다시 견준다.
- [ ] **Step 2: 전체 스위트** — Run: `bash tools/suite/run-all.sh > .superpowers/handoff-compact/final.txt 2>&1; echo rc=$?` · Expected: Task 0 기준선에 없던 실패가 없다. 새 실패면 그 테스트를 단독으로 돌려 원인을 본다.
- [ ] **Step 3: 걸어 보기(설계 Verification Plan 2)** — 격리 설치: 빈 `CLAUDE_CONFIG_DIR=<빈 tmp>` 를 먼저 만들어 비어 있음을 보인 뒤, 이 브랜치의 마켓플레이스를 깔고 작은 요청으로 `/spec-distill:intent-sync` 를 끝까지 돌려 「이어서 컨텍스트 쌓기 (권장)」 을 고른다. 관측: 사용자 입력 없이 같은 턴에 context-build 의 진입 사전 검사 판독이 나오고 시작한다. 결과(관측 줄 · 실패면 사유)를 `.superpowers/handoff-compact/walk.txt` 에 적는다. 걸어 보기를 못 하면 못 했다고 적고 사용자에게 알린다.
- [ ] **Step 4: 최종 전체 리뷰** — 고른 실행 방식의 마지막 전체 리뷰(가장 강한 모델의 새 리뷰어 · 쓰기 도구 없음)에 다음을 싣는다:
  - 설계문서 `## Acceptance Criteria` 의 AC1–AC10 목록 — AC 마다 한 줄 `AC<n>: <구현됨 | 미룸 | 빠짐> — <근거>` 로 보고하게 하고, 그 보고를 `.superpowers/handoff-compact/ac-report.md` 에 적는다. AC5 는 `미룸 — 결정 B6`.
  - 설계문서 `## 있는 것 검토` 가 고른 넷(기타 칸 「여기서 계속」 · 「지휘자 아래 — 승인 질문 하나」 · 자동 압축 · 지휘자의 `/compact 시점`)을 실제로 썼는지 — 같은 것을 다시 만들지 않았는지.
  - 세 채택자의 이어 가는 게이트 블록 안에 완료 동작 · polite stop 금지 · 실패 갈래가 함께 있는지(정본 `## 검증` 리뷰 레이어).
  - 끝에서 끝 흐름: intent-sync ① → context-build 진입 · 나눈 일 ① → roadmap-draft 진입(커밋 판결 읽기) · spec-review 승인 → 커밋 펜스 판결 → writing-plans 진입. 각 넘김에서 판결 줄을 누가 읽고 무엇으로 갈라지는지.
- [ ] **Step 5: 미룸 표** — 리뷰가 미룸 · 빠짐으로 본 것과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고 커밋한다.
- [ ] **Step 6: 묶음 대조** — PR 을 만들기 전에 Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.2.0/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md .superpowers/handoff-compact/ac-report.md` · 경고를 사용자에게 그대로 보인다.
