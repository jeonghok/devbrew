# 리더보다 높은 모델은 쓰지 않기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 등급 표의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춰 띄운다. 사용자가 말한 일만 예외다.

**Architecture:** 비교는 등급 모듈(`shared/settings/model_tier.py`)의 새 인자 `--leader` 하나가 한다. 모듈을 부르는 모든 자리가 그 인자를 넘기고, 담당자에게 보내는 글이 `리더 모델:` 줄로 맨 위 리더의 모델을 내려보낸다.

**Tech Stack:** Python 표준 라이브러리 · bash · Markdown skill 문서 · pytest / 레포의 셸 단언(`shared/tests/assert.sh`)

**Spec:** `docs/superpowers/specs/2026-12-23-leader-model-cap-design.md`

## Global Constraints

- 리더가 `fable` · `sonnet` · `haiku` 면 stdout 은 지금과 글자까지 같다. 낮추는 것은 리더가 `opus` 이고 표의 모델이 `fable` 일 때뿐이다.
- stdout 의 꼴 `<모델> <강도>` 와 종료 코드(0 · 2 · 3)는 바뀌지 않는다. 리더 모델을 모른다고 멈추지 않는다.
- 추론 강도는 물은 등급의 값을 그대로 쓴다.
- skill · reference 에는 등급 이름만 쓰고 모델 이름을 적지 않는다. 문서는 한국어로 쓴다.
- 등급 표의 기본값 · 설정 키 · codex · agent frontmatter 는 바꾸지 않는다. 훅을 더하지 않는다.
- `model_tier.py` 는 두 플러그인 `scripts/` 에 심볼릭 링크로 실린다 — `shared/settings/` 의 정본만 고친다.
- 커밋은 Conventional Commits 꼴에 한국어 설명, 트레일러 `Spec: docs/superpowers/specs/2026-12-23-leader-model-cap-design.md`.
- 테스트는 서로 독립이다 — 여러 파일은 한 번에 함께 돌린다(동시 6개까지).

## Review Focus

1. 리더 값이 계열 이름이 아닌 꼴(`claude-opus-5-6` · `Opus 5.6` · `opus[1m]`) — 같은 계열로 읽는다(과제 1).
2. 채우지 않은 자리표 `<리더 모델>` 이 그대로 넘어옴 — 표 값을 내고 비교하지 못했다고 알린다(과제 1).
3. 계열 이름이 둘 든 값(`fable 또는 opus`) — 짐작하지 않고 알아볼 수 없는 값으로 다룬다(과제 1).
4. 사용자가 최상의 추론 강도를 따로 정했는데 모델만 낮아짐 — 강도는 최상의 값이 남는다(과제 1).
5. 리더 모델 없이 머지 준비 글을 채움 — 멈추지 않고 `리더 모델: 모름` 을 싣는다(과제 3).

---

### Task 1: 등급 모듈의 `--leader`

**받는 AC:** AC1 · AC2 · AC3 · AC4(모듈의 줄)

**Files:**
- Modify: `shared/settings/model_tier.py`
- Test: `plugins/spec-distill/tests/test_model_tier.py`

**Interfaces:**
- Consumes: `repo_defaults.MODEL_NAMES`(높은 쪽부터 `("fable", "opus", "sonnet", "haiku")`)
- Produces: `python3 model_tier.py tier <등급> --leader "<값>"`. 함수 `leader_family(text: str | None) -> str | None` 와 `cap_to_leader(model: str, leader: str | None) -> tuple[str, str | None]`(낸 모델, 알림 줄 또는 None). 알림 줄은 둘 다 `리더 모델` 로 시작한다 — 과제 2 의 펜스가 이 머리로 고른다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_model_tier.py` 에 클래스 `LeaderCap(Base)` 를 더한다.

```python
CAPPED = "리더 모델보다 높아 낮췄다: fable → opus(리더 모델 opus)"
NOT_COMPARED = "리더 모델과 비교하지 못했다: "

class LeaderCap(Base):
    TABLE = {"top": "fable high\n", "strong": "opus high\n", "standard": "sonnet high\n", "light": "haiku high\n"}

    def ask(self, tier, *leader):
        return self.cli("tier", tier, "--root", self.outside, *leader)

    def test_opus_leader_lowers_only_top(self):
        for leader in ("opus", "claude-opus-5-6", "Opus 5.6", "opus[1m]"):
            got = {t: self.ask(t, "--leader", leader) for t in rd.TIER_NAMES}
            self.assertEqual({t: g[:2] for t, g in got.items()},
                             {t: (0, v) for t, v in dict(self.TABLE, top="opus high\n").items()}, leader)
            self.assertIn(CAPPED, got["top"][2])
            for t in ("strong", "standard", "light"):
                self.assertNotIn("리더 모델", got[t][2])

    def test_other_leaders_keep_the_table_silently(self):
        for leader in ("fable", "sonnet", "haiku"):
            for t, want in self.TABLE.items():
                rc, out, err = self.ask(t, "--leader", leader)
                self.assertEqual((rc, out), (0, want), (leader, t))
                self.assertNotIn("리더 모델", err)

    def test_unknown_leader_keeps_the_table_and_says_so(self):
        for args in ((), ("--leader", ""), ("--leader", "<리더 모델>"), ("--leader", "모름"), ("--leader", "fable 또는 opus")):
            rc, out, err = self.ask("top", *args)
            self.assertEqual((rc, out), (0, "fable high\n"), args)
            self.assertEqual(err.count(NOT_COMPARED), 1, args)

    def test_effort_stays_with_the_asked_tier(self):
        self.user_file("---\neffort_top: max\n---\n")
        self.assertEqual(self.ask("top", "--leader", "opus")[:2], (0, "opus max\n"))

    def test_configured_fable_is_lowered_too(self):
        self.user_file("---\nmodel_strong: fable\n---\n")
        rc, out, err = self.ask("strong", "--leader", "opus")
        self.assertEqual((rc, out), (0, "opus high\n"))
        self.assertIn(CAPPED, err)

    def test_unreadable_settings_still_rc3_without_cap_line(self):
        self.user_file("---\ntest_command: x\n---\n")
        rc, out, err = self.ask("top", "--leader", "opus")
        self.assertEqual((rc, out), (3, ""))
        self.assertNotIn("리더 모델", err)
```

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m pytest -q plugins/spec-distill/tests/test_model_tier.py -k LeaderCap`
Expected: FAIL — `unrecognized arguments: --leader`

- [ ] **Step 3: 구현한다**
  - `leader_family`: 소문자로 바꾼 글을 영문 글자가 아닌 곳에서 자르고, `MODEL_NAMES` 에 드는 낱말이 정확히 한 가지면 그 이름, 아니면 `None`.
  - `cap_to_leader`: 리더가 `opus` 이고 `model` 이 `fable` 이면 `("opus", CAPPED 꼴 줄)`. 계열을 모르면 `(model, 까닭 줄)`. 그 밖은 `(model, None)`.
  - 까닭 줄 둘: `리더 모델과 비교하지 못했다: --leader 를 받지 않았다 — 표의 모델을 그대로 낸다`(넘기지 않음 · 빈 값) · `리더 모델과 비교하지 못했다: 알아볼 수 없는 값 「<값>」 — 표의 모델을 그대로 낸다`.
  - `main` 의 `tier` 갈래만 고친다: 「값의 출처」 줄 다음에 알림 줄을 `_say` 로 낸다. `codex-profile` 과 `tier_values` 는 그대로다. 파일 머리 docstring 의 쓰는 법에 `[--leader 모델]` 을 더한다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m pytest -q plugins/spec-distill/tests/test_model_tier.py`
Expected: 모두 PASS(있던 테스트 포함)

- [ ] **Step 5: 커밋** — `feat(settings): 등급 모듈이 리더보다 높은 모델을 리더 모델로 낮춘다`

---

### Task 2: dispatch 펜스와 리뷰어 모델 알림

**받는 AC:** AC4(qg 알림) · AC5(dispatch 자리)

**Files:**
- Modify: `model-tier-sites.tsv` 열아홉 행의 펜스가 있는 파일 열 개 — `plugins/quality-gates/skills/{artifact-critique,quality-pipeline}/SKILL.md`, `plugins/spec-distill/skills/{context-build,epic-conductor,reviewing-brief,spec-review}/SKILL.md`, `plugins/spec-distill/skills/context-build/references/{saturation,steelman}.md`, `plugins/spec-distill/skills/epic-conductor/references/{merge-prep,qg-review}.md`
- Test: `shared/tests/test_model_tier_sites.sh`, `plugins/quality-gates/tests/{test_review_scope_composition,test_skill_run_contract}.sh`, `plugins/spec-distill/tests/{test_epic_conductor_skill,test_reviewing_brief_skill}.sh`, `plugins/spec-distill/tests/test_merge_prep.py`(141행)

**Interfaces:**
- Consumes: 과제 1 의 `--leader` 와 `리더 모델` 머리 알림 줄
- Produces: 펜스 줄의 꼴. 줄 수가 늘지 않게 설명을 같은 줄 끝에 둔다.

```bash
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
```

- [ ] **Step 1: 검사를 먼저 고친다**
  - `test_model_tier_sites.sh` 의 `tl` 두 꼴(가드 변수 · `<SD>`)을 위 줄로 바꾼다. 양성 대조 1b 의 정규식 `tier (…)\)` 도 `--leader` 가 뒤에 오는 꼴로 맞춘다.
  - 같은 파일에 대조를 하나 더한다: 첫 자리의 ` --leader "<리더 모델>"` 을 지운 사본은 rc 4 이고 사유가 「앞 bash 펜스에 줄이 없다」.
  - 같은 파일에 Step 3 첫 펜스를 실제로 돌리는 단언 둘을 더한다. 펜스의 `<리더 모델>` 을 `opus` 로 바꾸고 `model_strong: fable` 을 적은 설정 폴더로 돌리면 `> [quality-gates] 리뷰어 모델: opus · ` 줄과 `> [quality-gates] 리더 모델보다 높아 낮췄다: fable → opus(리더 모델 opus)` 줄이 나온다. 설정이 없는 폴더로 돌리면 `리더 모델보다 높아` 가 없다.
  - 나머지 다섯 테스트의 고정 글자를 새 줄로 바꾼다. 단언을 지우거나 느슨하게 하지 않는다. `test_reviewing_brief_skill.sh:384` 의 `TIER_L2_RE` 는 인자와 줄 끝 설명까지 글자로 문다.

- [ ] **Step 2: 실패를 확인한다**

Run: 위 셸 테스트 다섯과 `python3 -m pytest -q plugins/spec-distill/tests/test_merge_prep.py` 를 함께 돌린다.
Expected: 여섯 파일 모두 FAIL — 옛 펜스 줄 때문이다.

- [ ] **Step 3: 펜스를 고친다**
  - 열 파일의 `tier_line=` 줄을 위 꼴로 바꾼다(루트 변수는 그 파일의 것 그대로).
  - `quality-pipeline` Step 3 첫 펜스는 두 번 부르는 줄에 모두 `--leader "<리더 모델>"` 을 `2>` 앞에 넣는다. `tier_src=` 줄 끝에 `; tier_cap="$(printf '%s\n' "$tier_note" | grep '^리더 모델' | head -1)"` 를, `if … fi` 줄 끝에 `; if [ -n "$tier_cap" ]; then echo "> [quality-gates] ${tier_cap}"; fi` 를 붙인다.

- [ ] **Step 4: 통과를 확인한다** — Step 2 의 명령. Expected: 모두 PASS.

- [ ] **Step 5: 커밋** — `feat(model-tier): 하위 agent 를 띄우는 모든 자리가 리더 모델을 넘긴다`

---

### Task 3: 담당자에게 보내는 글과 넘김 글

**받는 AC:** AC5(문서의 자리) · AC6 · AC7

**Files:**
- Modify: `plugins/spec-distill/references/{conductor-dispatch,brief-handoff,epic-handoff,conducting-manual,conducting-step-5}.md`, `plugins/spec-distill/skills/spec-review/SKILL.md`(다음 단계 줄), `plugins/spec-distill/skills/epic-conductor/references/{merge-prep,qg-review}.md`(보내는 글 펜스), `plugins/spec-distill/scripts/merge_prep.py`, `plugins/spec-distill/README.md`(185행 사용법)
- Test: `plugins/spec-distill/tests/test_model_routing_docs.py`, `test_merge_prep.py`, `test_conductor_dispatch_reference.sh`, `test_qg_review_reference.sh`, `test_review_handoff_order.sh`(95행), `test_end_gates.sh`(133행), `shared/tests/test_model_tier_sites.sh`

**Interfaces:**
- Consumes: 과제 1 의 `--leader`, 과제 2 의 자리표 `<리더 모델>`
- Produces: 보내는 글의 줄 `리더 모델: <값> — 네가 다시 보내는 글에도 이 줄을 그대로 싣는다.` · `merge_prep.py fill --leader-model <값>`(기본 `모름`)

고정 문장 둘. 일곱 넘김 자리(`test_model_routing_docs.py` 의 `places()`)가 글자 그대로 싣는다.

- `LOAD_TIER`(바뀜): `하위 agent 를 띄울 때마다 python3 {root}/scripts/model_tier.py tier 뒤에 등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 --leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다).`
- `LEADER_CAP`(새로, 가벼운 등급 문장 바로 뒤): `리더 모델보다 높아 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 사용자에게 보인다. 리더 모델보다 높은 모델은 사용자가 쓰라고 말한 일에만 싣고, 막혀서 올릴 한 칸 위가 리더 모델보다 높으면 올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.`

- [ ] **Step 1: 검사를 먼저 고친다**
  - `test_model_routing_docs.py`: `LOAD_TIER` 를 바꾸고 `LEADER_CAP` 을 더해 `four()` 를 다섯 문장으로 늘린다(이름은 `five`). `test_mutations_are_caught` 에 경우 둘을 더한다 — spec-review 줄에서 `LEADER_CAP` 삭제, 구현 틀에서 `쓰라고 말한 일에만` → `필요한 일에`. 「모델 고르기」 절의 `PRESENT` 에 `리더 모델보다 높은 모델은 사용자가 쓰라고 말한 일에만 싣는다` 와 `맨 위 리더의 모델과 비교한다` 를 더한다.
  - 같은 파일에 `test_letters_carry_leader_model` 을 더한다: 지휘 틀 셋과 qg-review 「### 보내는 글」 펜스에 `리더 모델: <리더 모델> — 네가 다시 보내는 글에도 이 줄을 그대로 싣는다.` 가 한 번씩, merge-prep 「## 보내는 글」 펜스에는 자리표가 `{{리더 모델}}` 인 같은 줄이 한 번. 줄을 지운 사본이 잡히는 대조를 둔다.
  - `test_model_tier_sites.sh`: 훑는 범위의 `model_tier.py tier` 자리마다 같은 줄의 뒤 90자 안에 `--leader` 가 있는지 센다. 빠진 자리가 있으면 파일과 줄을 보이고 RED. 하나를 지운 사본의 대조를 둔다.
  - `test_merge_prep.py`: `--leader-model opus` 면 보낸 글에 `리더 모델: opus — ` 가 한 번, 인자가 없으면 `리더 모델: 모름 — ` 이 한 번이고 rc 0, `"a\nb"` 면 rc 2.
  - `test_merge_prep.py:144`: 결과 파일로 옮겨 적는 줄에 `리더 모델보다 높아 낮췄다` 로 시작하는 줄도 든다.
  - 나머지 셸 테스트의 고정 글자를 새 문장으로 바꾼다. `test_conductor_dispatch_reference.sh:115` 의 명령은 `` `python3 "<SD>"/scripts/model_tier.py tier <등급 키> --leader "<리더 모델>"` ``.

- [ ] **Step 2: 실패를 확인한다** — 위 Test 목록을 함께 돌린다. Expected: `test_qg_review_reference.sh` 를 뺀 여섯 파일이 FAIL.

- [ ] **Step 3: 글과 스크립트를 고친다**
  - 일곱 넘김 자리에 두 문장을 싣는다. `brief-handoff.md` 는 문장마다 한 항목이다.
  - 보내는 글 다섯에 `리더 모델:` 줄을 싣는다.
  - `conductor-dispatch.md` 「모델 고르기」 첫 항목의 명령을 위 꼴로 바꾸고 항목 하나를 더한다: 바로 위 세션이 아니라 맨 위 리더의 모델과 비교한다 · 리더 모델보다 높은 모델은 사용자가 쓰라고 말한 일에만 싣는다 · 그 일을 담당자에게 맡기면 보내는 글에 `더 높은 모델: <일> — <모델>(사용자가 말함)` 줄을 싣고 그 일에만 쓴다 · 막히면 묻는다(담당자는 멈춰 돌려보낸다).
  - `conducting-manual.md` 21행 명령에 `--leader "<리더 모델>"` 을, `conducting-step-5.md` 의 `fill` 명령과 README 사용법에 `--leader-model <리더 모델>` 을 더한다.
  - `merge-prep.md` 의 「`[모델 등급]` 으로 시작하는 줄 … 옮겨 적는다」 문장과 `conducting-step-5.md` 의 그 줄을 사용자에게 보이라는 문장에 `리더 모델보다 높아 낮췄다` 로 시작하는 줄을 더한다.
  - `merge_prep.py`: `fill` 하위 명령에 `--leader-model`(기본 `모름`)을 더해 자리 `리더 모델` 을 채운다. `_NAME_FIELDS` 의 한 줄 검사에 넣고, 오류 글의 인자 이름은 `--leader-model` 로 나오게 한다.

- [ ] **Step 4: 통과를 확인한다** — Step 2 의 명령. Expected: 모두 PASS.

- [ ] **Step 5: 커밋** — `feat(conductor): 보내는 글과 넘김 글이 리더 모델과 예외 규칙을 싣는다`

---

### Task 4: 문서 · 판 · 전체 확인

**받는 AC:** AC8 · AC9

**Files:**
- Modify: `docs/plugin-authoring.md`(26행 「dispatch 시점의 모델」 항목), `plugins/quality-gates/README.md`(「### 리뷰어 모델」), `plugins/spec-distill/README.md`(모델 등급 설정 절), 두 플러그인의 `.claude-plugin/plugin.json` · `CHANGELOG.md`
- Test: `shared/tests/test_model_tier_sites.sh`, 전체 스위트

- [ ] **Step 1: 검사를 먼저 쓴다** — `test_model_tier_sites.sh` 에 세 문서가 `리더의 모델보다 높으면 리더의 모델로 낮춘다` 를 한 번씩 싣는지 묻는 단언을 더하고, 돌려서 셋이 RED 인 것을 본다.

- [ ] **Step 2: 문서를 고친다** — 세 문서에 그 문장과 함께 적는다: 리더는 사용자가 직접 연 맨 위 세션이다 · 예외는 사용자가 말한 일뿐이고 설정 파일에 적은 값은 예외가 아니다 · 리더가 Sonnet · Haiku 면 표 그대로다(README 둘에만) · 리더 모델을 모르면 표대로 띄우고 알린다.

- [ ] **Step 3: 판을 올린다** — `git fetch origin` 뒤 `origin/main` 의 두 `plugin.json` 판에서 minor 를 하나 올린다(계획을 쓸 때는 spec-distill 13.3.0 · quality-gates 19.10.0). CHANGELOG 두 곳에 바뀐 동작(리더가 Opus 면 계획 담당자 · 마지막 전체 리뷰가 리더 모델로 돈다)과 `--leader` · `--leader-model` 을 적는다.

- [ ] **Step 4: 겨냥한 테스트를 돌린다** — 과제 1–3 의 테스트와 아래로 찾은 테스트를 한 번에 6개씩 함께 돌린다.

Run: `grep -rlE 'model_tier|tier_line|등급 모듈|conductor-dispatch|merge-prep\.md|qg-review\.md|brief-handoff|epic-handoff|CHANGELOG|plugin\.json' plugins/*/tests shared/tests --include='test_*'`
Expected: 모두 rc 0. 오래 도는 파일(`test_merge_prep.py` · `test_qg_review_state.py` · `test_conducting_loop.sh` · `test_roadmap_status.sh` · `test_reviewing_brief_residue.sh` · `test_review_diff.sh`)은 시간 제한으로 끊지 않고 끝까지 본다.

- [ ] **Step 5: 커밋** — `docs(model-tier): 리더 모델 규칙을 문서에 적고 두 플러그인 판을 올린다`

- [ ] **Step 6: 전체 스위트를 돌린다**

Run: `bash tools/suite/run-all.sh`(배경으로)
Expected: `FAILED` 줄 없음. 있으면 그 테스트를 `origin/main` 에서도 돌려 새 실패인지 가르고, 새 실패면 고친다.
