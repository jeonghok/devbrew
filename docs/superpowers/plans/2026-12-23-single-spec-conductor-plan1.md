# 미룬 것 모으고 정하기 (계획 1 / 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 모든 옛 형식 로드맵에서 미룬 항목마다 받는 곳(새 에픽 · 이슈 · 버림 · 도는 에픽)이 정해지고 넘겨받은 일이 확인돼야 로드맵이 끝나게 한다.

**Architecture:** 받는 곳 판정과 항목 키는 공유 정본 `shared/settings/roadmap_model.py` 한 곳에 두고, 상태 보기 · 구현 대조 · 컨트롤 플레인 · 원장이 그 함수를 쓴다. 답 줄 쓰기 · 넘김 확인 줄 쓰기 · 끝내기 관문은 새 모듈 `scripts/deferral.py` 에 두고 `conductor_ledger.py` 에는 하위 명령 진입 줄만 더한다. 리더가 따르는 규칙은 새 reference `references/deferrals.md` 한 파일에 모으고 걸음 지시서에는 그 파일을 가리키는 한 문장씩만 더한다.

**Tech Stack:** Python 3.9(표준 라이브러리만) · bash 테스트(`shared/tests/assert.sh`) · unittest.

**Spec:** `docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md` — 이 계획은 §3 과 「로드맵이 없는 설계문서」 를 맡는다. 맡는 수용 기준: AC8 · AC9 · AC10 · AC11 · AC12 · AC13 · AC18. 나머지(AC1~AC7 · AC14~AC17 · AC19)는 계획 2(`docs/superpowers/plans/2026-12-23-single-spec-conductor-plan2.md`)다.

**브랜치:** `feature/single-spec-conductor`(지금 브랜치). PR 하나.

## Global Constraints

- 옛 형식 로드맵에만 만든다. 머리말이 `layout: team` 인 로드맵에는 새 동작을 걸지 않는다(설계 「제약」).
- 「나눈 일」 의 동작은 그대로 둔다.
- 사용자의 답 없이 버리지 않는다 — `버림` 은 답 줄이 있을 때만 받는 곳이다.
- 낱말: 새로 쓰거나 고치는 지시서 · 스크립트 출력은 「리더」 · 「리더 세션」 이다. 「지휘자」 를 새로 쓰지 않는다. 파일 이름과 `## 지휘 기록` 같은 절 이름은 그대로다.
- 리더 지시서에 더하는 글은 무엇을 언제 묻는지와 조건만 적는다. 질문 문장 · 선택지 설명을 미리 짓지 않는다(다른 로드맵의 E8 이 그런 글을 걷는 중이다). 받는 곳 칸에 적는 값 `새 에픽` · `버림` · `#<번호>` 는 스크립트가 글자로 읽는 값이라 그대로 쓴다.
- 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다(`CLAUDE.md` 「글」). 스크립트의 판정 줄과 스크립트가 글자로 읽는 줄은 여기에 들지 않는다.
- 테스트는 `docs/testing.md` 를 따른다. 하나씩 쓴다 — 테스트 하나, 실패 확인, 구현, 통과. 구현 · 리뷰 담당자는 고친 파일을 덮는 테스트만 돌린다. 전체 스위트는 머지 준비 담당자가 공유 잠금 아래 한 번만 돌린다.
- 플러그인을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다. 새 책임은 별도 모듈로 두고 기존 파일에는 진입 한 줄만 더한다.
- 새 Python 은 3.9 문법만 쓴다. `open(` · `.read_text(` 에는 `encoding` 을 적는다. `plugins/**/*.py` 에 `"python3"` 리터럴을 쓰지 않는다(`sys.executable`). 제목 줄을 정규식으로 맞추지 않는다(문자열 메서드). 새 셸 테스트는 실행 비트(`100755`)로 커밋한다.
- 커밋은 Conventional Commits 이고 설명은 한국어다. `git add -- <경로>` 와 `git commit --only -- <경로>` 로 그 과제의 파일만 넣는다.
- 판 올림: 판 숫자를 미리 정하지 않는다. 마지막 과제에서 `origin/main` 의 판을 읽고 그 위로 올린다. `shared/settings/` 를 바꾸므로 spec-distill 과 quality-gates 를 함께 올린다.
- 겹치는 파일은 막지 않고 진행하되 머지 직전에 기본 브랜치를 합치고 겨냥 테스트를 다시 돌린다(Task 7). 겹치는 곳:

  | 파일 | 함께 고치는 쪽 |
  |---|---|
  | `shared/settings/roadmap_model.py` · `scripts/conductor_state.py` · `conductor_ledger.py` · `control_plane.py` · `references/conducting-step-5.md` · `roadmap-ontology.md` · `epic-handoff.md` · `README.md` | 지휘 로드맵 E4 |
  | `scripts/roadmap_status.py` | 지휘 로드맵 E4 · 열린 PR #497 |
  | `references/brief-handoff.md` · `README.md` | 지휘 로드맵 E5 · 브랜치 `feature/consumer-principles` |
  | `references/conducting-step-6.md` · `conducting-step-7.md` | 지휘 로드맵 E6 |
  | `skills/epic-conductor/references/qg-review.md`(「되돌리기」 절) · `epic-handoff.md` | 브랜치 `feature/consumer-principles` |
  | `references/` · `skills/epic-conductor/` 의 질문 글 | 로드맵 `2026-11-29-obvious-tradeoff-text-brief` E8(`feature/conductor-text-strip`) |

아래에서 폴더를 적지 않은 경로는 `plugins/spec-distill/` 아래다.

## Review Focus

설계가 뜻하지만 과제의 기본 테스트가 지나치기 쉬운 입력이다. 줄마다 그것을 무는 테스트를 맡은 과제에 넣었다.

1. 항목 글에 백틱 · ` · ` · `\|` 가 든 행 — 키는 `deferred_rows` 가 낸 항목 글 그대로로 계산돼야 하고, `defer-answer --item` 이 표의 글과 한 글자라도 다르면 쓰지 않고 그렇게 말한다(Task 3).
2. 손으로 고쳐 꼴이 어긋난 답 줄(날짜 없음 · 닫는 `」` 없음) — 답으로 읽지 않고 상태 계산이 죽지 않는다(Task 2).
3. `## 지휘 기록` 절이 없는 설계문서에 답 줄 적기 — 절을 만들어 적고 승인 줄 읽기가 깨지지 않는다(Task 3).
4. `record --line` 으로 답 줄을 쓰려는 호출 — 거절하고 `defer-answer` 를 가리킨다(Task 3).
5. `unconfirmed_before` 값의 꼴 — 쉼표 · ` · ` 구분, 따옴표, 빈 값, 로드맵에 없는 번호(Task 2).

## 받는 곳과 상태 — 이 계획의 정본 표

`handoff_rows` 가 이 표대로 판정한다. 「하나뿐」 은 그 설계문서의 `## 미룸` 표에 글자가 같은 항목이 그 행 하나라는 뜻이다.

| 받는 곳 칸 | 조건 | 상태 |
|---|---|---|
| `#<번호>` | — | `이슈` |
| `버림` | 하나뿐이고, 준 에픽의 지휘 기록에 그 키의 `버림` 답 줄이 있다 | `버림` |
| `버림` | 그 밖 | `받는 곳 없음` |
| `새 에픽` | 하나뿐이고, 준 에픽의 지휘 기록에 그 키의 `새 에픽 <묶음 이름>` 답 줄이 있다 | `새 에픽 기다림` |
| `새 에픽` | 그 밖 | `받는 곳 없음` |
| 로드맵의 에픽 번호 | 하나뿐이고, 받는 에픽의 지휘 기록에 그 키의 넘김 확인 줄이 있다 | `확인됨` |
| 로드맵의 에픽 번호 | 받는 에픽이 머지됨 · 끝남 | `처리됨` |
| 로드맵의 에픽 번호 | 그 밖 | `열림` |
| 그 밖의 글 | — | `받는 곳 없음` |

- 답 줄: `- 미룸 답 · <YYYY-MM-DD> · <키> · <버림 | 새 에픽 <묶음 이름>> · 「<고른 글>」`
- 넘김 확인 줄(꼴은 지금 그대로, 키만 새 계산): `- 넘김 확인 · <준 에픽> · <키> · <근거>`
- 키: `sha256("<준 에픽>\n<설계문서 레포 상대경로>\n<항목 글>")` 의 앞 8자.
- `처리됨` 행의 `old` 는 준 에픽과 받는 에픽이 둘 다 로드맵 머리 `unconfirmed_before` 에 있을 때만 참이다.

---

### Task 1: 가벼운 다시 확인

설계가 근거로 든 자리가 지금 코드에서도 그런지 본다. 하나라도 다르면 고치지 않고 멈춰 리더에게 보고한다.

**Files:** 읽기만 한다.

- [ ] **Step 1: 기본 브랜치와 벌어진 정도를 본다**

Run: `git fetch origin` 뒤 `git diff --stat HEAD...origin/main -- shared/settings/roadmap_model.py plugins/spec-distill/scripts plugins/spec-distill/references plugins/spec-distill/skills/epic-conductor`
Expected: 아래 Step 2 의 자리를 바꾼 변경이 없다. 있으면 그 파일과 줄을 보고에 적는다.

- [ ] **Step 2: 근거 자리 여덟을 확인한다**

| 확인할 것 | 명령 | 기대 |
|---|---|---|
| 항목 키가 준 에픽과 항목 글만 쓴다 | `grep -n "def handoff_key" -A 2 shared/settings/roadmap_model.py` | 인자가 `giver, item` 둘 |
| 키를 부르는 곳 | `git grep -n "handoff_key\|confirm_line" -- plugins shared ':!*/tests/*'` | `roadmap_model.py` 의 `handoff_rows` 와 `conductor_state.py` 의 `confirm_line` 뿐 |
| 레포의 넘김 확인 줄 | `git grep -c "^- 넘김 확인 · " -- docs` | 출력 없음(0개) |
| 로드맵 없는 구현 대조 | `grep -n 'recv == "없음"' plugins/spec-distill/scripts/check_bundle_coverage.py` | 한 줄 |
| 상태 보기의 경고 | `grep -n "받는 곳 없는 미룸" plugins/spec-distill/scripts/roadmap_status.py` | `receiver_ok` 로 거른 `bad` 로 만든다 |
| 컨트롤 플레인의 열린 넘김 | `grep -n '"확인됨"' plugins/spec-distill/scripts/control_plane.py` | `epic_view` 의 한 줄 |
| 걸음 6 의 확인 줄 자리 | `grep -c "다음 로드맵 수정 PR 본문" plugins/spec-distill/references/conducting-step-6.md` | 1 이상 |
| 걸음 7 의 넘김 확인 | `grep -c "control_plane.py\" show" plugins/spec-distill/references/conducting-step-7.md` | 1 |
| 새 형식 로드맵 | `git grep -l "^layout: team" -- docs/superpowers/roadmaps` | 출력 없음 |

- [ ] **Step 3: 고칠 파일을 코퍼스로 삼는 락을 찾아 적어 둔다**

Run: `git grep -ln "conducting-step-7.md\|roadmap-ontology.md\|미룸 표(항목 · 이유 · 받는 곳)" -- plugins/spec-distill/tests shared/tests tools`
Expected: 나온 테스트 파일 이름을 과제 5 · 6 의 「돌릴 테스트」 에 더한다. 커밋은 없다.

---

### Task 2: 항목 키 · 답 줄 · 넘김 상태

**Files:**
- Modify: `shared/settings/roadmap_model.py`(`handoff_key` · `confirmed_keys` · `handoff_rows` 와 그 위 상수)
- Modify: `plugins/spec-distill/scripts/conductor_state.py`(`confirm_line`)
- Modify: `plugins/spec-distill/tests/test_conductor_state.py`(`Handoffs` 의 두 케이스를 새 인자로)
- Test: `plugins/spec-distill/tests/test_handoff_states.py`(새 파일)

**Interfaces:**
- Consumes: `deferred_rows` 가 내는 `(항목, 이유, 받는 곳)` 행, `split_list`, `RECEIVER_PR_RE` · `RECEIVER_EPIC_RE` · `RECEIVED`.
- Produces(모두 `roadmap_model.py`):
  - `RECEIVER_DROP = "버림"` · `RECEIVER_NEW = "새 에픽"` · `ANSWER_PREFIX = "- 미룸 답 · "`
  - `handoff_key(giver: str, spec: str, item: str) -> str`
  - `answer_line(date: str, key: str, to: str, choice: str) -> str` — `to` 는 `"버림"` 이나 `"새 에픽 <묶음 이름>"`
  - `answers(record_text: str) -> dict` — `{키: [to, …]}`, 글에 나온 차례. 꼴이 어긋난 줄은 읽지 않는다
  - `answered(givers, spec: str, item: str, items: list, record_text: str, to: str)` — `givers` 가운데 하나의 키로 답 줄이 있고 `items`(그 표의 항목 글 전부)에 `item` 이 하나뿐이면 그 `to` 글, 아니면 `None`. `to` 가 `"새 에픽"` 이면 `새 에픽 ` 로 시작하는 마지막 답을 돌려준다
  - `unconfirmed_before(meta: dict) -> frozenset` — 머리 `unconfirmed_before:` 값의 에픽 번호들. 키가 없거나 비면 빈 집합
  - `handoff_rows(givers, stages, records, record_label=None, before=frozenset()) -> list` — 행마다 지금 칸에 `reason`(이유 칸) · `old`(bool) · `bundle`(묶음 이름 또는 `None`) 을 더한다
  - `conductor_state.confirm_line(giver: str, spec: str, item: str, basis: str) -> str`

- [ ] **Step 1: 키 테스트를 쓴다**

```python
import roadmap_model as M
import conductor_state as cs

SPEC, ITEM = "docs/s.md", "항목 하나"
KEY = "2e6f29cc"   # printf 'E1\ndocs/s.md\n항목 하나' | shasum -a 256 의 앞 8자 — 손으로 구했다


class Key(unittest.TestCase):
    def test_key_binds_giver_spec_and_item(self):
        self.assertEqual(M.handoff_key("E1", SPEC, ITEM), KEY)
        self.assertEqual(M.handoff_key("E2", SPEC, ITEM), "483675f5")
        self.assertEqual(M.handoff_key("E1", "docs/t.md", ITEM), "8718bb2f")
        self.assertEqual(M.handoff_key("E1", SPEC, "항목 하나 고침"), "9cf65e78")

    def test_lines_carry_the_key(self):
        self.assertEqual(M.answer_line("2026-12-23", KEY, "버림", "버린다"),
                         "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다」")
        self.assertEqual(cs.confirm_line("E1", SPEC, ITEM, "근거"), "- 넘김 확인 · E1 · 2e6f29cc · 근거")
```

- [ ] **Step 2: 실패를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_handoff_states.py -v`
Expected: FAIL — `handoff_key() takes 2 positional arguments`

- [ ] **Step 3: `handoff_key` · `answer_line` · `confirm_line` 을 위 서명대로 고친다**

`handoff_rows` 안의 `handoff_key` 호출과 `test_conductor_state.py` `Handoffs` 의 두 케이스도 새 인자(`"s.md"` 를 설계문서 경로로)로 맞춘다. Run 을 다시 돌려 PASS 를 본다.

- [ ] **Step 4: `버림` · `새 에픽` 케이스를 하나씩 쓰고 통과시킨다**

케이스마다 테스트 하나, 실패 확인, 구현 순서다. 준비 함수와 단언은 아래 값을 쓴다.

```python
STAGES = {"E1": "구현 끝", "E2": "머지됨", "E3": "설계 중"}
DROP = M.answer_line("2026-12-23", KEY, "버림", "버린다")


def states(table, record="", before=frozenset(), more=()):
    givers = [("E1", SPEC, table)] + list(more)
    rows = M.handoff_rows(givers, STAGES, {"E1": record}, before=before)
    return [(r["spec"], r["item"], r["state"]) for r in rows]
```

| 케이스 | 입력 | 기대 |
|---|---|---|
| 답 줄 없음 | `[(ITEM, "이유", "버림")]`, 기록 없음 | `받는 곳 없음` |
| 답 줄 있음 | 같은 표, 기록 `DROP` | `버림` |
| 다른 항목의 답 줄 | 기록이 키 `9cf65e78` 의 답 줄뿐 | `받는 곳 없음` |
| 항목 글을 고침 | 표의 항목이 `"항목 하나 고침"`, 기록 `DROP` | `받는 곳 없음` |
| 다른 설계문서의 같은 글 | `more=[("E1", "docs/t.md", [(ITEM, "이유", "버림")])]`, 기록 `DROP` | `docs/s.md` 는 `버림`, `docs/t.md` 는 `받는 곳 없음` |
| 한 표에 같은 글 둘 | `[(ITEM, "가", "버림"), (ITEM, "나", "버림")]`, 기록 `DROP` | 둘 다 `받는 곳 없음`, `basis` 에 「항목 글」 이 든다 |
| 칸은 `버림`, 답은 새 에픽 | 기록이 `answer_line(…, KEY, "새 에픽 정리", "…")` | `받는 곳 없음` |
| `새 에픽` + 답 줄 | 칸 `새 에픽`, 기록 `answer_line("2026-12-23", KEY, "새 에픽 정리 묶음", "새 에픽으로")` | `새 에픽 기다림`, 그 행의 `bundle == "정리 묶음"` |
| `새 에픽` + 답 줄 없음 | 칸 `새 에픽`, 기록 없음 | `받는 곳 없음` |
| 로드맵에 없는 번호 | 칸 `E9` | `받는 곳 없음` |
| 어긋난 답 줄 | 기록 `"- 미룸 답 · 2e6f29cc · 버림"` 과 `"- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다"` | `받는 곳 없음`, 예외 없음 |
| 이유 칸 | 답 줄 있는 `버림` 행 | `reason == "이유"` |

- [ ] **Step 5: `unconfirmed_before` 케이스를 쓰고 통과시킨다**

```python
class Before(unittest.TestCase):
    def test_only_pairs_inside_the_list_are_old(self):
        table = [(ITEM, "이유", "E2")]
        old = lambda before: M.handoff_rows([("E1", SPEC, table)], STAGES, {}, before=before)[0]["old"]
        self.assertIs(old(frozenset({"E1", "E2"})), True)
        self.assertIs(old(frozenset({"E2"})), False)      # 받은 에픽만 적혀 있으면 확인 대상이다
        self.assertIs(old(frozenset()), False)

    def test_confirmed_row_is_never_old(self):
        rec = {"E2": cs.confirm_line("E1", SPEC, ITEM, "근거")}
        row = M.handoff_rows([("E1", SPEC, [(ITEM, "이유", "E2")])], STAGES, rec, before=frozenset({"E1", "E2"}))[0]
        self.assertEqual((row["state"], row["old"]), ("확인됨", False))

    def test_head_value_shapes(self):
        self.assertEqual(M.unconfirmed_before({"unconfirmed_before": "E1, E2"}), frozenset({"E1", "E2"}))
        self.assertEqual(M.unconfirmed_before({"unconfirmed_before": '"E1 · E3"'}), frozenset({"E1", "E3"}))
        self.assertEqual(M.unconfirmed_before({"unconfirmed_before": ""}), frozenset())
        self.assertEqual(M.unconfirmed_before({}), frozenset())
```

로드맵에 없는 번호가 적혀 있어도 오류로 만들지 않는다 — 그 번호의 행이 없을 뿐이다.

- [ ] **Step 6: 이 과제의 테스트와 기대는 옛 테스트를 돌린다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_handoff_states.py plugins/spec-distill/tests/test_conductor_state.py plugins/spec-distill/tests/test_roadmap_model.py plugins/spec-distill/tests/test_roadmap_ontology.py -v`
Expected: PASS. `bash plugins/spec-distill/tests/test_roadmap_status.sh` 는 키를 두 인자로 부르는 줄(「`c.handoff_key("K2", "넘길 일")`」) 때문에 실패한다 — 그 줄은 Task 4 가 고친다. 이 과제에서는 실패하는 케이스가 그 줄에서 온 것뿐인지 확인한다.

- [ ] **Step 7: Commit**

```bash
git add -- shared/settings/roadmap_model.py plugins/spec-distill/scripts/conductor_state.py plugins/spec-distill/tests/test_handoff_states.py plugins/spec-distill/tests/test_conductor_state.py
git commit --only -m "feat(spec-distill): 항목 키에 설계문서 경로를 넣고 버림 · 새 에픽 상태를 센다" -- shared/settings/roadmap_model.py plugins/spec-distill/scripts/conductor_state.py plugins/spec-distill/tests/test_handoff_states.py plugins/spec-distill/tests/test_conductor_state.py
```

---

### Task 3: 원장 명령 셋 — 답 줄 · 넘김 확인 줄 · 끝내기 관문

AC10 · AC12 를 맡는다.

**Files:**
- Create: `plugins/spec-distill/scripts/deferral.py`
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py`(머리 주석의 명령 목록 · `COMMANDS` 에 세 줄 · 그 세 줄이 부르는 한 줄짜리 함수 셋 · `c_record` 의 거절 한 갈래)
- Test: `plugins/spec-distill/tests/test_deferral.py`(새 파일)

**Interfaces:**
- Consumes: Task 2 의 `handoff_key` · `answer_line` · `answers` · `RECEIVER_DROP` · `RECEIVER_NEW` · `ANSWER_PREFIX`, `check_bundle_coverage.deferred_rows`, `conductor_ledger` 의 `Fail` · `insert_record` · `write_atomic` · `_read` · `_status` · `team_intent` · `_date_shape`.
- Produces:
  - `deferral.answer(L, root, a) -> int` · `deferral.confirm(L, root, a) -> int` · `deferral.finish(L, root, a) -> int` — `L` 은 `conductor_ledger` 모듈이다(`roadmap_write.py` 가 `team_write` 에 자기 모듈을 넘기는 것과 같은 꼴). `conductor_ledger.py` 의 세 함수는 `import deferral` 뒤 이 셋을 부르기만 한다.
  - `deferral.finish_verdict(report: dict) -> tuple` — `(종료 코드, 줄 목록)`. 상태 계산의 JSON 을 받는다.
  - 명령줄:

    ```
    conductor_ledger.py defer-answer --spec <설계문서> --giver <에픽> --item <항목 글> --to <버림|새 에픽>
                                     [--bundle <묶음 이름>] --date <YYYY-MM-DD> --choice <고른 글>
        0 적었다(같은 줄이 이미 있으면 쓰지 않고 0) · 1 쓰지 않았다 · 2 사용법 · 3 읽지 못함
    conductor_ledger.py handoff-confirm --spec <받는 에픽 설계문서> --giver <준 에픽> --giver-spec <준 쪽 설계문서>
                                        --item <항목 글> --basis <근거>
        0 적었다 · 1 쓰지 않았다 · 2 사용법 · 3 읽지 못함
    conductor_ledger.py finish-check --roadmap <로드맵>
        0 남은 넘김 없음 · 1 남은 넘김이 있다 · 3 읽지 못함
    ```

  - 키에 넣는 설계문서 경로는 `--root`(없으면 git 맨 위) 기준 상대경로를 `/` 로 적은 것이다 — 상태 계산이 블록의 설계문서를 적는 꼴과 같다.

**규칙.**

- `defer-answer` 가 쓰지 않고 1 을 내는 때: 그 문서 `## 미룸` 표에 `--item` 과 글자가 같은 항목이 없다 · 둘 이상이다 · 그 행의 받는 곳 칸이 `--to` 와 다르다. 사유 한 줄에 무엇이 달랐는지 적는다(둘 이상이면 항목 글을 다르게 고치라고).
- 2 를 내는 때: `--to 새 에픽` 인데 `--bundle` 이 없다 · `--to 버림` 인데 `--bundle` 이 있다 · `--bundle` 이 `버림` 이다 · 날짜 꼴 · 값에 줄 나눔 글자.
- 3 을 내는 때: 문서를 읽지 못한다 · 표가 깨졌다 · 문서가 team 형식 과제 폴더 안이다(옛 형식에만 쓴다는 한 줄).
- `handoff-confirm` 은 `--giver-spec` 의 표에서 항목을 같은 규칙으로 찾고, 줄은 `--spec` 문서의 `## 지휘 기록` 에 적는다.
- `finish_verdict` 의 차례: 읽지 못함이 하나라도 있으면 3(다른 것보다 앞선다), 아니고 막는 행이 있으면 1, 아니면 0.
  - 읽지 못함: `handoffs` 가 `None` · `unknown_reasons` 나 `format_errors` 가 비지 않음 · 상태가 `셀 수 없음` 인 행 · `layout` 이 `team`(「아직 지원하지 않는다」 는 줄).
  - 막는 행: `받는 곳 없음` · `새 에픽 기다림` · `열림` · `old` 가 거짓인 `처리됨`.
  - 첫 줄은 `finish-check: DONE` · `finish-check: OPEN <막는 행 수>` · `finish-check: UNKNOWN <첫 사유>` 가운데 하나다.
  - 막는 행은 한 줄씩 상태 · 준 에픽 · 받는 곳 · 항목 · 근거를 낸다. `old` 가 참인 `처리됨` 은 받는 에픽마다 개수 한 줄을 낸다. `버림` 행은 종료 코드가 0 이어도 항목과 이유를 한 줄씩 낸다.
- `record --line` 에 `- 미룸 답 · `(앞의 `- ` 가 없어도)로 시작하는 글이 오면 2 로 거절하고 `defer-answer` 를 가리킨다.

- [ ] **Step 1: `finish_verdict` 케이스를 하나씩 쓰고 통과시킨다**

```python
def row(state, giver="E1", recv="E2", old=False, item="항목 하나", reason="이유"):
    return {"state": state, "giver": giver, "receiver": recv, "item": item, "reason": reason,
            "basis": "근거", "spec": "docs/s.md", "old": old, "bundle": None}


def verdict(handoffs, **more):
    rep = {"handoffs": handoffs, "unknown_reasons": [], "format_errors": [], "blocks": []}
    rep.update(more)
    return deferral.finish_verdict(rep)
```

| 케이스 | 입력 | 기대 |
|---|---|---|
| 넘김 없음 | `[]` | `(0, ["finish-check: DONE"])` |
| 끝난 것만 | `[row("확인됨"), row("이슈", recv="#7")]` | 종료 코드 0 |
| 막는 상태 넷 | `받는 곳 없음` · `새 에픽 기다림` · `열림` · `처리됨` 을 하나씩 | 종료 코드 1, 첫 줄 `finish-check: OPEN 1` |
| 옛 것끼리 | `[row("처리됨", old=True), row("처리됨", old=True)]` | 종료 코드 0, `E2` 와 `2개` 가 한 줄에 든다 |
| 받은 에픽만 옛 것 | `[row("처리됨", old=False)]` | 종료 코드 1 |
| 버림 | `[row("버림", recv="버림", reason="값이 없다")]` | 종료 코드 0, 줄에 `항목 하나` 와 `값이 없다` 가 든다 |
| 셀 수 없음 | `handoffs=None` | 종료 코드 3 |
| 읽지 못한 것 | `[]`, `unknown_reasons=["E2 지휘 기록 읽기 불가 — x"]` | 종료 코드 3, 첫 줄이 `finish-check: UNKNOWN` 으로 시작 |
| 3 이 1 보다 앞선다 | `[row("열림"), row("셀 수 없음")]` | 종료 코드 3 |
| 새 형식 | `[]`, `layout="team"` | 종료 코드 3 |

- [ ] **Step 2: `defer-answer` 케이스를 하나씩 쓰고 통과시킨다**

준비물은 `test_conductor_ledger.py` 의 `record` 테스트가 쓰는 임시 레포 준비를 그대로 쓴다(한 번 세워 나눠 쓴다). 설계문서는 `docs/s.md` 이고 표는 아래다.

```
## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 항목 하나 | 이유 | 버림 |
| `a.py` 의 갈래 · 둘째 | 이유 | 새 에픽 |
| 넘길 일 | 이유 | E2 |
```

| 케이스 | 호출 | 기대 |
|---|---|---|
| 버림 적기 | `--giver E1 --item "항목 하나" --to 버림 --date 2026-12-23 --choice 버린다` | rc 0, 파일에 `- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다」` 한 줄 |
| 두 번 부름 | 같은 호출을 한 번 더 | rc 0, 그 줄이 여전히 하나 |
| 절이 없던 문서 | `## 지휘 기록` 없는 사본에 같은 호출 | rc 0, `## 지휘 기록` 절이 생기고 줄이 그 아래 있다 |
| 글자가 든 항목 | ``--item '`a.py` 의 갈래 · 둘째' --to "새 에픽" --bundle "정리 묶음"`` | rc 0, 줄이 `· 새 에픽 정리 묶음 · 「` 를 담고 키는 `handoff_key("E1", "docs/s.md", "`a.py` 의 갈래 · 둘째")` 와 같다 |
| 한 글자 다름 | `--item "항목 하나."` | rc 1, 파일 그대로 |
| 칸과 다른 답 | `--item "넘길 일" --to 버림` | rc 1, 파일 그대로 |
| 같은 글 둘 | 표에 `항목 하나` 행을 하나 더한 사본 | rc 1, 사유에 「항목 글」 |
| 묶음 이름 없음 | `--to "새 에픽"` 만 | rc 2 |
| `record --line` 우회 | `record --spec docs/s.md --line "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「x」"` | rc 2, 파일 그대로 |

- [ ] **Step 3: `handoff-confirm` 케이스를 쓰고 통과시킨다**

호출 `handoff-confirm --spec docs/r.md --giver E1 --giver-spec docs/s.md --item "넘길 일" --basis "tests/t.py"` 뒤 `docs/r.md` 에 `- 넘김 확인 · E1 · <키> · tests/t.py` 가 있고, 그 키가 `handoff_key("E1", "docs/s.md", "넘길 일")` 이다. `--item` 이 준 쪽 표에 없으면 rc 1 이고 `docs/r.md` 는 그대로다.

- [ ] **Step 4: `finish-check` 가 상태 계산을 읽어 `finish_verdict` 로 넘기는 줄을 잇는다**

`deferral.finish` 는 `L._status(root, a.roadmap)` 의 결과를 `finish_verdict` 에 넘기고 줄을 낸 뒤 종료 코드를 돌려준다. `_status` 가 던지는 `Fail(3, …)` 은 그대로 올라가 3 이 된다. 끝에서 끝 확인은 Task 4 Step 5 가 한다.

- [ ] **Step 5: 이 과제의 테스트와 원장 테스트를 돌린다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_deferral.py plugins/spec-distill/tests/test_conductor_ledger.py -v`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
git add -- plugins/spec-distill/scripts/deferral.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/tests/test_deferral.py
git commit --only -m "feat(spec-distill): 미룸 답 줄 · 넘김 확인 줄 · 끝내기 관문 명령" -- plugins/spec-distill/scripts/deferral.py plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/tests/test_deferral.py
```

---

### Task 4: 상태 보기 · 구현 대조 · 컨트롤 플레인이 같은 규칙으로 읽기

AC13 과 AC9 · AC10 의 끝에서 끝 확인을 맡는다.

**Files:**
- Modify: `plugins/spec-distill/scripts/roadmap_status.py`(`compute` 의 「받는 곳 없는 미룸」 세 줄 · `build` 의 `handoff_rows` 호출 둘레)
- Modify: `plugins/spec-distill/scripts/check_bundle_coverage.py`(`check_impl` 의 받는 곳 규칙과 그것을 부르는 자리)
- Modify: `plugins/spec-distill/scripts/control_plane.py`(`epic_view` 의 열린 넘김)
- Modify: `plugins/spec-distill/tests/test_roadmap_status.sh` · `test_coverage_scope.py` · `test_bundle_coverage.sh` · `test_control_plane.py`

**Interfaces:**
- Consumes: Task 2 의 `handoff_rows(…, before=)` · `unconfirmed_before` · `answered` · `RECEIVER_DROP` · `RECEIVER_NEW`, Task 3 의 `defer-answer` 명령.
- Produces:
  - 상태 계산 JSON 의 `handoffs` 행에 `reason` · `old` · `bundle` 칸. 블록의 경고 「받는 곳 없는 미룸 N개」 는 상태가 `받는 곳 없음` 인 행으로 센다(글은 지금 그대로) — `새 에픽 기다림` · `버림` 인 행은 이 경고에 들지 않고 넘김 목록에 그 상태로 보인다.
  - `check_impl(spec_text, report_text, only=None, epic_ids=None, receiver_problem=None, spec_rel=None)`. 받는 곳 규칙 줄:
    - 로드맵 없음: `로드맵 없음 — #<번호> 만 받는 곳으로 센다`
    - 로드맵 있음: `로드맵의 에픽 · #<번호> · 새 에픽 · 답 줄 있는 버림 — 작업 트리의 로드맵으로 쟀다`

**규칙.**

- 상태 보기는 로드맵 머리의 `unconfirmed_before` 를 읽어 `handoff_rows` 에 넘긴다.
- 구현 대조, 로드맵이 없는 문서: 받는 곳이 `#<번호>` 가 아니면 모두 「받는 곳 없는 미룸」 이다(`후속 이슈` · `후속 PR` · `없음` · `새 에픽` · `버림` 포함).
- 구현 대조, 로드맵이 있는 문서: 로드맵의 에픽 번호 · `#<번호>` · `새 에픽` 은 경고하지 않는다. `버림` 은 그 문서 `## 지휘 기록` 에 답 줄이 있을 때만 경고하지 않는다 — 준 에픽을 따로 찾지 않고 `answered(로드맵의 에픽 번호 전부, spec_rel, …)` 로 본다. `spec_rel` 은 로드맵을 찾은 레포 기준 상대경로다.
- 컨트롤 플레인의 「열린 넘김」 은 `확인됨` 과 `버림` 을 세지 않는다. `old` 가 참인 행은 목록에 싣지 않고 개수 한 줄로 낸다.
- `roadmap_status.py` 는 다른 브랜치도 고치는 파일이다. 위 두 자리 밖은 건드리지 않는다.

- [ ] **Step 1: 로드맵 없는 구현 대조 테스트를 쓰고 실패를 본다(AC13)**

`test_coverage_scope.py` 에 더한다. 설계문서는 AC1 하나, 보고는 `AC1: 구현됨 — x`, 미룸 표는 아래 다섯 행이다.

```python
ROWS = [("가", "후속 이슈"), ("나", "후속 PR"), ("다", "없음"), ("라", "#12"), ("마", "버림"), ("바", "새 에픽")]

    def test_without_roadmap_only_issue_numbers_are_receivers(self):
        r = cbc.check_impl(spec_with(ROWS), "AC1: 구현됨 — x")
        self.assertEqual(r["no_receiver"], ["가", "나", "다", "마", "바"])
        self.assertEqual(r["receiver_rule"], "로드맵 없음 — #<번호> 만 받는 곳으로 센다")
```

Run: `python3 -m unittest plugins/spec-distill/tests/test_coverage_scope.py -v`
Expected: FAIL — `no_receiver` 가 `["다"]`

- [ ] **Step 2: 로드맵 없는 갈래를 고쳐 통과시킨다**

같은 파일 · `test_bundle_coverage.sh` 에서 옛 규칙 줄(「`「없음」만 받는 곳 없음으로 센다`」)을 기대하던 단언을 새 줄로 맞춘다.

- [ ] **Step 3: 로드맵 있는 구현 대조 테스트를 쓰고 통과시킨다**

```python
    def test_with_roadmap_new_epic_passes_and_drop_needs_an_answer(self):
        rows = [("가", "새 에픽"), ("나", "버림"), ("다", "E9"), ("라", "E2")]
        r = cbc.check_impl(spec_with(rows), "AC1: 구현됨 — x", epic_ids={"E1", "E2"}, spec_rel="docs/s.md")
        self.assertEqual(r["no_receiver"], ["나", "다"])
        line = M.answer_line("2026-12-23", M.handoff_key("E1", "docs/s.md", "나"), "버림", "버린다")
        r = cbc.check_impl(spec_with(rows, record=line), "AC1: 구현됨 — x", epic_ids={"E1", "E2"}, spec_rel="docs/s.md")
        self.assertEqual(r["no_receiver"], ["다"])
```

이 파일의 로드맵 있는 규칙 줄 단언 둘도 새 줄로 맞춘다.

- [ ] **Step 4: 상태 보기 테스트를 쓰고 통과시킨다**

`test_roadmap_status.sh` 의 넘김 픽스처(`rm3c` ~ `rm3f` 를 만드는 자리)에 잇는다. 준비물을 새로 세우지 않고 그 로드맵의 준 에픽 설계문서 표에 행 둘(`버릴 일` → `버림`, `새로 할 일` → `새 에픽`)을 더한다.

| 단언 | 기대 |
|---|---|
| 답 줄을 적기 전 두 행의 상태 | 둘 다 `받는 곳 없음`, 그 블록 경고에 `받는 곳 없는 미룸 2개` |
| 「`c.handoff_key("K2", "넘길 일")`」 로 키를 얻던 줄 | 세 인자(준 에픽 · 그 설계문서 경로 · 항목)로 고친다 |
| `conductor_ledger.py defer-answer` 를 실제로 불러 두 답 줄을 적고 커밋한 뒤 | `버릴 일` 은 `버림`, `새로 할 일` 은 `새 에픽 기다림` 이고 `bundle` 이 준 묶음 이름, 그 블록의 경고에 「받는 곳 없는 미룸」 이 없다 |
| 로드맵 머리에 `unconfirmed_before:` 로 `처리됨` 행의 준 에픽 · 받는 에픽을 적은 뒤 | 그 행의 `old` 가 `True` |
| 받는 에픽만 적은 뒤 | 그 행의 `old` 가 `False` |

- [ ] **Step 5: `finish-check` 를 그 픽스처에서 끝까지 돌린다(AC12)**

같은 자리에서 `conductor_ledger.py --root <레포> finish-check --roadmap <로드맵>` 을 부른다.

| 때 | 기대 |
|---|---|
| `새 에픽 기다림` 행이 남아 있다 | rc 1, 첫 줄이 `finish-check: OPEN` 으로 시작 |
| `새 에픽` 칸을 로드맵에 있는 머지된 에픽 번호로 바꾸고 `handoff-confirm` 으로 확인 줄을 적어 커밋한 뒤, 남은 `처리됨` 이 `unconfirmed_before` 의 쌍뿐이다 | rc 0, 줄에 `버릴 일` 과 그 이유가 든다 |
| 지휘 기록 절의 머리를 둘로 만들어 읽지 못하게 한 사본 | rc 3 |

- [ ] **Step 6: 컨트롤 플레인 테스트를 쓰고 통과시킨다**

`test_control_plane.py` 의 `epic_view` 케이스 곁에 더한다. `handoffs` 가 `버림` 행 하나 · `old` 가 참인 `처리됨` 행 하나 · `열림` 행 하나일 때 「열린 넘김」 줄이 `1개` 이고, `버림` 행의 항목은 목록에 없고, `old` 행은 개수 한 줄로 나온다.

- [ ] **Step 7: 고친 파일을 덮는 테스트를 돌린다**

Run: `bash plugins/spec-distill/tests/test_roadmap_status.sh && bash plugins/spec-distill/tests/test_bundle_coverage.sh && python3 -m unittest plugins/spec-distill/tests/test_coverage_scope.py plugins/spec-distill/tests/test_control_plane.py plugins/spec-distill/tests/test_handoff_states.py -v`
Expected: PASS

- [ ] **Step 8: Commit**

```bash
git add -- plugins/spec-distill/scripts/roadmap_status.py plugins/spec-distill/scripts/check_bundle_coverage.py plugins/spec-distill/scripts/control_plane.py plugins/spec-distill/tests/test_roadmap_status.sh plugins/spec-distill/tests/test_coverage_scope.py plugins/spec-distill/tests/test_bundle_coverage.sh plugins/spec-distill/tests/test_control_plane.py
git commit --only -m "feat(spec-distill): 상태 보기 · 구현 대조 · 컨트롤 플레인이 버림과 새 에픽을 같은 규칙으로 읽는다" -- plugins/spec-distill/scripts/roadmap_status.py plugins/spec-distill/scripts/check_bundle_coverage.py plugins/spec-distill/scripts/control_plane.py plugins/spec-distill/tests/test_roadmap_status.sh plugins/spec-distill/tests/test_coverage_scope.py plugins/spec-distill/tests/test_bundle_coverage.sh plugins/spec-distill/tests/test_control_plane.py
```

---

### Task 5: 리더 규칙 — 모으기 · 묻기 · 넘겨받은 일 대조

AC8 · AC9 · AC11 · AC18 을 맡는다. 모델이 따르는 글이다.

**Files:**
- Create: `plugins/spec-distill/references/deferrals.md`
- Modify: `plugins/spec-distill/references/conducting-step-4.md`(「읽을 것」 과 구현 agent 가 돌아왔을 때의 `--impl` 문장 뒤)
- Modify: `plugins/spec-distill/references/conducting-step-5.md`(「읽을 것」 과 「판단」 에 한 항목)
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`(`**관문.**` 문단 끝 한 문장 — 「되돌리기」 절은 건드리지 않는다)
- Test: `plugins/spec-distill/tests/test_deferrals_reference.py`(새 파일)

**Interfaces:**
- Consumes: Task 3 의 세 명령 이름과 인자, Task 4 의 상태 이름.
- Produces: `deferrals.md` 의 절 이름 — `## 모으기` · `## 묻기` · `## 넘겨받은 일 대조` · `## 머지 뒤 — 새 에픽 더하기` · `## 이미 쌓인 것` · `## 끝내기 관문`. 이 과제는 앞 세 절만 쓴다. 뒤 세 절은 Task 6 이 제목째 더한다.

**`deferrals.md` 앞 세 절에 담을 규칙.** 문장은 구현자가 쓴다. 아래 항목이 하나도 빠지지 않아야 하고, 질문 문장과 선택지 설명은 짓지 않는다.

`## 모으기` — 모으는 자리는 설계문서의 `## 미룸` 표 하나다.

| 온 곳 | 표에 올리는 때 | 올리는 사람 |
|---|---|---|
| 설계에서 미룬 것 | 설계할 때(지금 그대로) | 설계 세션 |
| 구현에서 미루거나 빠진 것 | 구현 담당자가 돌아왔을 때 — 구현 대조(`--impl`)가 표에 없는 미룸 · 빠짐이나 보고에 없는 수용 기준을 알리거나 보고를 읽지 못하면 보고와 표를 먼저 채운다 | 리더 |
| 머지 준비의 통합 리뷰가 뒤 에픽 몫으로 넘기거나 남긴 지적 | 머지 준비 결과를 받을 때마다. 리더가 찾은 에픽은 추천 후보일 뿐이고 받는 곳은 사용자가 고른다. PR 본문 `## 통합 리뷰 인계` 의 받는 에픽 칸은 그 답으로 채운다 | 리더 |
| PR 리뷰에서 고치지 않은 것 — 고르지 않은 제안 · 되올리지 않은 낮춘 지적 · 사용자가 남기기로 한 막는 지적 | 리뷰 관문이 열렸을 때 | 리더 |

- 구현 대조가 위 경고를 내는 동안에는 「묻기」 로 가지 않는다.
- 올릴 때 받는 곳을 모르면 `없음` 으로 적는다.

`## 묻기`

- 때: 리뷰 관문이 열린 뒤, 머지 준비 담당자를 보내기 전에 한 번. 답을 표에 적어 커밋한 뒤 머지 준비를 보낸다.
- 묻는 행: 상태 계산이 `받는 곳 없음` 으로 세는 행과 「넘겨받은 일 대조」 에서 하지 않았거나 가르지 못한 항목. 받는 곳이 정해진 행은 묻지 않는다. 물을 행이 없으면 묻지 않는다.
- 꼴: 비슷한 항목을 묶어 묶음마다 받는 곳 하나를 고르게 한다. 항목은 묶음 안에서 한 줄씩 모두 보인다.
- 고를 수 있는 받는 곳과 이어서 하는 일:

  | 고른 것 | 받는 곳 칸 | 이어서 |
  |---|---|---|
  | 새 에픽 | `새 에픽` | 묶음 이름을 정해 항목마다 `defer-answer --to "새 에픽" --bundle <묶음 이름>`. 묶음 이름은 로드맵 안에서 겹치지 않게 짓고, 이름이 같으면 같은 묶음이다 |
  | 이슈 | `#<번호>` | 이슈를 만든다 — 고른 것이 만들어도 된다는 답이다. 다른 로드맵이 맡을 일이면 이슈에 맡을 로드맵과 에픽을 적는다 |
  | 버림 | `버림` | 이유를 이유 칸에 남기고 항목마다 `defer-answer --to 버림` |
  | 도는 에픽 | 그 에픽 번호 | 그 에픽이 머지되기 전에 「넘겨받은 일 대조」 가 확인한다 |

- 도는 에픽을 선택지에 올리는 조건: 넘기는 에픽 자신이 아니다 · 설계문서 없이 결정 기록만으로 끝나는 에픽이 아니다 · 아직 머지되지 않았다 · 로드맵에 적힌 그 에픽의 「한다」 범위 안에서 맡을 수 있다(범위를 넓혀야 하면 올리지 않는다). 어느 범위 줄에 드는지 선택지에 적는다.
- 받는 곳은 같은 로드맵의 에픽만 가리킬 수 있다.
- 하나씩 묻는 항목: 수용 기준(`AC<n>`)이 미뤄지거나 빠진 항목, 사용자가 직접 청한 일을 미룬 항목. 묶지 않는다. 이 질문에서 `버림` 을 권하지 않는다.
- `defer-answer` 는 질문에 답을 받은 뒤에만 부른다. `--choice` 에는 사용자가 고른 글을 그대로 넣는다. 답 줄을 손이나 `record --line` 으로 적지 않는다.
- `defer-answer` 가 1 로 돌아오면(표에 글자가 같은 항목이 둘) 항목 글을 다르게 고친 뒤 다시 부른다.
- 머지 준비의 통합 리뷰가 남길 지적을 새로 내면 그것만 더 묻고, 표를 고친 뒤 「다시 대조」 를 보낸다. 다시 대조에서 또 나오면 같은 방식이다. 표에 없는 지적이 남은 채로 머지하지 않는다.
- 로드맵 수정 PR 의 머지는 지금처럼 사용자가 한다.
- 한계 한 줄: 답 줄도 모델이 부르는 명령이 쓴다. 사용자가 실제로 답했는지를 스크립트가 증명하지는 못한다.

`## 넘겨받은 일 대조` — 「묻기」 와 같은 때(머지 준비를 보내기 전), 받는 에픽마다.

- 그 에픽이 넘겨받은 항목(상태 계산에서 받는 곳이 그 에픽인 행)을 브랜치의 코드와 수용 기준 보고에 대조한다.
- 한 항목: 근거(파일 · 테스트 · 커밋)와 함께 `handoff-confirm` 으로 그 에픽 설계문서의 `## 지휘 기록` 에 적는다. 같은 PR 에 실린다.
- 계획이 여럿인 에픽: PR 마다 그 계획이 맡은 항목만 대조한다. 뒤 계획 몫은 열어 두고, 마지막 계획의 머지 준비 전에 남은 것을 모두 대조한다.
- 하지 않았거나 가르지 못한 항목: 확인 줄을 적지 않고 「묻기」 에 함께 싣는다. 답은 그 에픽의 `## 미룸` 표에 새 행으로 적고, 넘겨받은 항목에는 근거를 「다시 넘김」 으로 한 확인 줄을 적는다.
- 받는 곳이 결정 기록만으로 끝난 에픽이거나 넘기는 에픽 자신인 행: 받는 곳을 다시 묻고 그 칸을 새 답으로 바꾼다.
- 받는 에픽이 이미 머지된 뒤에 넘어온 항목: 넘기는 쪽 PR 에서 대조해 받는 에픽의 설계문서에 적는다.

**걸음 지시서에 더하는 것.**

| 파일 | 자리 | 더하는 뜻 |
|---|---|---|
| `conducting-step-4.md` | 「읽을 것」 · 구현 agent 가 돌아왔을 때 `--impl` 경고를 보이는 문장 뒤 | 경고가 표에 없는 미룸 · 빠짐 · 보고에 없는 수용 기준 · 읽지 못함이면 `deferrals.md` 「모으기」 대로 보고와 표를 먼저 채운다 |
| `conducting-step-5.md` | 「읽을 것」 · 「판단」 | 리뷰 관문이 열린 뒤 머지 준비 담당자를 보내기 전에 `deferrals.md` 의 「모으기」 · 「넘겨받은 일 대조」 · 「묻기」 를 차례로 한다. 머지 준비 결과를 받을 때마다 「모으기」 를 다시 본다. 표에 없는 지적이 남은 채로 머지하지 않는다 |
| `qg-review.md` | `**관문.**` 문단 끝 | 관문이 열리면 머지 준비로 가기 전에 `<SD>/references/deferrals.md` 를 따른다 |

- [ ] **Step 1: 글을 지키는 확인 넷을 쓴다**

`docs/testing.md` 「글을 무는 확인」 의 꼴이다. 확인마다 「깨지면 누구에게 무엇이 잘못되나」 를 주석 한 줄로 적는다.

```python
class Reference(unittest.TestCase):
    def test_commands_named_in_the_reference_exist(self):
        # 깨지면: 리더가 없는 하위 명령을 부르고 답 줄을 손으로 적는다
        named = set(re.findall(r"conductor_ledger\.py\"? ([a-z][a-z-]+)", DEFERRALS))
        self.assertTrue({"defer-answer", "handoff-confirm"} <= named)
        self.assertEqual(named - set(L.COMMANDS), set())

    def test_step_five_and_gate_point_here(self):
        # 깨지면: 머지 준비 전에 미룬 것을 묻지 않고 머지한다
        self.assertIn("deferrals.md", STEP5)
        self.assertIn("deferrals.md", GATE_PARAGRAPH)   # qg-review.md 의 `**관문.**` 문단

    def test_step_four_fills_the_table_first(self):
        # 깨지면: 구현에서 빠진 항목이 표에 오르지 않은 채 질문으로 간다
        self.assertIn("deferrals.md", STEP4)

    def test_ac_items_are_asked_one_by_one_without_recommending_drop(self):
        # 깨지면: 수용 기준을 미룬 항목이 묶음 속에서 버림으로 넘어간다
        para = paragraph_with(ASKING_SECTION, "AC<n>")
        self.assertIn("묶지 않는다", para)
        self.assertIn("권하지 않는다", para)
```

- [ ] **Step 2: 실패를 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_deferrals_reference.py -v`
Expected: FAIL — `deferrals.md` 가 없다

- [ ] **Step 3: `deferrals.md` 의 앞 세 절과 세 파일의 한 문장씩을 쓴다**

파일 머리에 이 파일이 옛 형식 로드맵의 규칙이고 `layout: team` 로드맵에는 쓰지 않는다는 한 줄을 둔다. 명령은 `python3 "<SD>"/scripts/conductor_ledger.py defer-answer …` 꼴로 다른 걸음 지시서와 같게 적는다.

- [ ] **Step 4: 통과와 곁의 락을 본다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_deferrals_reference.py -v && bash plugins/spec-distill/tests/test_epic_conductor_skill.sh && python3 -m unittest plugins/spec-distill/tests/test_conductor_toc.py -v`
Expected: PASS. Task 1 Step 3 에서 찾은 테스트도 함께 돌린다. 줄 수 상한이나 reference 목록을 재는 락이 붉어지면 그 락이 정한 방법(실측값 갱신 · 목록에 새 파일 더하기)으로 맞춘다.

- [ ] **Step 5: 평가 케이스가 이 파일들을 지키는지 본다**

Run: `grep -rl "conducting-step-4.md\|conducting-step-5.md\|qg-review.md" plugins/spec-distill/tests/evals`
Expected: 나오면 그 케이스를 `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case <케이스>` 로 돌리고 요약 줄을 보고에 적는다. 돌리지 못하면 「평가를 돌리지 못했다 — 이유」 를 적는다. 안 나오면 「지키는 케이스 없음」 을 적는다.

- [ ] **Step 6: Commit**

```bash
git add -- plugins/spec-distill/references/deferrals.md plugins/spec-distill/references/conducting-step-4.md plugins/spec-distill/references/conducting-step-5.md plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/tests/test_deferrals_reference.py
git commit --only -m "feat(spec-distill): 리더가 미룬 것을 표에 모으고 머지 준비 전에 묻는다" -- plugins/spec-distill/references/deferrals.md plugins/spec-distill/references/conducting-step-4.md plugins/spec-distill/references/conducting-step-5.md plugins/spec-distill/skills/epic-conductor/references/qg-review.md plugins/spec-distill/tests/test_deferrals_reference.py
```

---

### Task 6: 리더 규칙 — 머지 뒤 · 이미 쌓인 것 · 끝내기 관문과 정의 문서

AC9 · AC12 · AC18 을 맡는다.

**Files:**
- Modify: `plugins/spec-distill/references/deferrals.md`(뒤 세 절)
- Modify: `plugins/spec-distill/references/conducting-step-6.md`(「남기는 것」 · 「판단」 의 받는 곳 제안 문장 · 「기록」 의 넘김 확인 문장)
- Modify: `plugins/spec-distill/references/conducting-step-7.md`(「판단」 의 넘김 확인 문장)
- Modify: `plugins/spec-distill/references/conducting-manual.md`(머지 전 확인 · 머지 뒤 · 끝을 말하는 항목에 한 문장씩)
- Modify: `plugins/spec-distill/references/redecompose.md`(`## 5. 적용` 앞이나 `## 1. 신호` 에 한 문단)
- Modify: `plugins/spec-distill/references/roadmap-ontology.md`(「미룸 · 넘김 줄」 · 「넘김 확인 줄」 행과 새 행 하나)
- Modify: `plugins/spec-distill/references/brief-handoff.md` · `epic-handoff.md`(미룸 표를 말하는 문장)
- Modify: `plugins/spec-distill/tests/test_deferrals_reference.py` · `test_roadmap_ontology.py`

**Interfaces:**
- Consumes: Task 3 의 `finish-check` · `handoff-confirm`, Task 5 의 절 이름.
- Produces: 없음(글).

**`deferrals.md` 뒤 세 절에 담을 규칙.**

`## 머지 뒤 — 새 에픽 더하기`

- 때: 넘긴 에픽의 PR 이 머지된 것을 확인한 뒤.
- 상태 계산의 `새 에픽 기다림` 행을 `bundle` 이름으로 묶는다. 이름이 같은 묶음마다 에픽 하나다. 대화가 끊겼다 이어도 답 줄에서 같은 묶음이 나온다.
- 에픽을 더하기 전에 이 로드맵의 열린 로드맵 수정 PR 을 먼저 찾는다. 있으면 새로 열지 않고 그 브랜치에서 이어 간다. 다른 에픽의 `새 에픽` 묶음도 그 PR 에 함께 싣는다.
- 재분해 절차(`redecompose.md`)로 같은 로드맵의 다음 번호에 에픽을 더한다. 다시 나눌지는 또 묻지 않는다 — 승인 원문은 답 줄의 고른 글이다.
- 같은 PR 에서 그 묶음의 행들의 받는 곳 칸을 `새 에픽` 에서 새 에픽 번호로 바꾼다. 이미 번호로 바뀐 행은 다시 더하지 않는다.
- 답 줄이 없거나 맞지 않는 `새 에픽` 행은 상태가 `받는 곳 없음` 이다 — 「묻기」 로 받는 곳을 다시 묻는다.
- 그 PR 이 머지되면 리더가 새 에픽의 설계를 시작한다.
- 이미 머지된 설계문서의 행을 고칠 때와 머지 뒤에 적을 넘김 확인 줄도 로드맵 수정 PR 에 싣는다 — 확인 줄은 `handoff-confirm` 으로 그 설계문서에 적는다. 로드맵 수정 PR 본문에는 넘김 확인 줄을 싣지 않는다(상태 계산이 읽지 못하는 자리다).
- 이미 머지된 에픽의 정해지지 않은 행은 머지를 확인한 자리에서 「묻기」 의 꼴로 묻는다.

`## 이미 쌓인 것`

- 이 규칙 전에 머지된 에픽은 로드맵 머리의 `unconfirmed_before: <에픽 번호들>` 한 줄에 적는다.
- 넘긴 에픽과 받은 에픽이 둘 다 그 줄에 있는 `처리됨` 만 막지 않고 개수로 보인다. 줄이 없으면 모두 확인 대상이다.
- 도는 로드맵에서만, 이 규칙을 쓰기 시작한 뒤 처음 여는 로드맵 수정 PR 에 한 번 적는다. 적는 것은 이 규칙으로 그 로드맵을 처음 연 때 이미 머지돼 있던 에픽뿐이다 — 이 파일을 그 로드맵에서 처음 따를 때 그때 머지돼 있는 에픽 번호를 기계 상태 `## 쌓인 기록` 에 한 줄로 남겨 두고(`conductor_ledger.py add --section "쌓인 기록"`, 머지된 에픽이 없으면 「없음」), 로드맵 수정 PR 을 열 때 그 줄에서 옮긴다. 그 사이에 머지된 에픽은 넣지 않는다.
- 적은 뒤에는 에픽을 더하지 않는다. 새로 만드는 로드맵에는 넣지 않는다.
- 한계 한 줄: 이미 쌓인 것 가운데 실제로 하지 않은 일이 있어도 드러나지 않는다.

`## 끝내기 관문`

- 걸음 7 에서 표지를 풀기 전에 `finish-check --roadmap <로드맵>` 을 부른다. 지금 도는 로드맵도 끝낼 때 이 관문을 지난다.
- 0 이 아니면 로드맵을 끝내지 않는다. 1 이면 낸 목록대로 — `받는 곳 없음` 은 「묻기」 로, `새 에픽 기다림` 은 「머지 뒤 — 새 에픽 더하기」 로, `처리됨` 은 「넘겨받은 일 대조」 로, `열림` 은 받는 에픽이 끝나길 기다린다. 3 이면 사유를 보이고 멈춘다.
- 0 이면 명령이 낸 버린 항목과 이유를 모두 사용자에게 보인다. 사용자가 되살리면 받는 곳을 새 에픽이나 이슈로 바꾼다.
- 새 형식(`layout: team`) 로드맵에서는 부르지 않고 걸음 7 의 지금 확인(`control_plane.py show` 의 열린 넘김)을 쓴다.

**다른 파일에 더하는 것.**

| 파일 | 자리 | 바꾸는 뜻 |
|---|---|---|
| `conducting-step-6.md` | 「판단」 의 「넘김의 받는 곳이 `없음` 이거나 … 이슈를 새로 만드는 것은 그때마다 묻는다」 | 그 문장을 `deferrals.md` 의 「머지 뒤 — 새 에픽 더하기」 를 따른다는 문장으로 바꾼다(머지 뒤에 하나씩 제안하던 것이 머지 직전에 모아 묻는 것으로 옮겨 갔다) |
| `conducting-step-6.md` | 「기록」 의 넘김 확인 문장 · 「남기는 것」 | 넘김 확인 줄은 `handoff-confirm` 으로 받는 에픽 설계문서에 적는다. 받는 에픽이 이미 머지됐으면 로드맵 수정 PR 에서 그 설계문서에 적는다. 「쌓아 다음 로드맵 수정 PR 본문에 싣는다」 는 길은 넘김 확인 줄에 한해 뺀다 — 다른 기록 줄의 길은 그대로다 |
| `conducting-step-7.md` | 「판단」 의 「넘김이 모두 처리됐는지 `control_plane.py show` … 로 확인하고」 | `deferrals.md` 「끝내기 관문」 을 따른다 |
| `conducting-manual.md` | 머지 전 확인 · 머지 뒤 · 끝 | 리더 없이 손으로 갈 때도 같은 세 자리에서 `deferrals.md` 를 따른다 |
| `redecompose.md` | 신호와 승인을 말하는 절 | 미룸 답에서 온 새 에픽은 신호 보고와 승인 질문을 이미 받은 답으로 갈음하고 `--approval` 에 답 줄의 고른 글을 넣는다 |
| `roadmap-ontology.md` | 「미룸 · 넘김 줄」 행 | 상태에 `버림` · `새 에픽 기다림` 을 더한다. 받는 곳 링크에 `새 에픽` · `버림` 을 더한다 |
| `roadmap-ontology.md` | 「넘김 확인 줄」 행 | 식별자를 준 에픽 + 설계문서 경로 + 항목의 해시로, 쓰기를 `conductor_ledger.py handoff-confirm` 으로 고친다 |
| `roadmap-ontology.md` | 그 아래 새 행 | 미룸 답 줄 — 층 기록 · 식별자 같은 키 · 속성 버림 또는 새 에픽 묶음 이름과 고른 글 · 자리 준 쪽 설계문서 `## 지휘 기록` · 쓰기 `conductor_ledger.py defer-answer` · 읽기 `roadmap_model.py` |
| `brief-handoff.md` · `epic-handoff.md` | 「미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 ## 미룸 표(항목 · 이유 · 받는 곳)에 올리고」 | 받는 곳 칸에 적는 값을 잇는다 — 로드맵이 있으면 같은 로드맵의 에픽 번호나 `#<번호>`, 정하지 못했으면 `없음`(리더가 머지 준비 전에 묻는다). 로드맵이 없으면 `#<번호>` 만 받는 곳으로 센다. `epic-handoff.md` 는 두 넘김 줄(옛 형식 · team 형식) 가운데 옛 형식 줄만 고친다 |

`brief-handoff.md` · `epic-handoff.md` 의 그 문장은 다른 파일(`spec-review/SKILL.md` 의 writing-plans 줄 · `conductor-dispatch.md`)에도 같은 글자로 있고 글자를 맞춰 보는 락이 있을 수 있다. 고치기 전에 `git grep -n "미룸 표(항목 · 이유 · 받는 곳)" -- plugins shared` 로 사본과 락을 찾아, 락이 같은 글자를 요구하는 사본은 함께 고친다. `spec-review/SKILL.md` 는 계획 2 도 고치는 파일이라 이 문장 밖은 건드리지 않는다.

- [ ] **Step 1: 글을 지키는 확인 둘을 더한다**

```python
    def test_step_seven_runs_the_finish_gate(self):
        # 깨지면: 받는 곳이 정해지지 않은 넘김이 남은 채 로드맵이 끝난다
        self.assertIn("deferrals.md", STEP7)
        self.assertIn("finish-check", section(DEFERRALS, "## 끝내기 관문"))

    def test_confirm_lines_no_longer_go_to_pr_bodies(self):
        # 깨지면: 확인 줄이 상태 계산이 읽지 못하는 자리에 적혀 「처리됨」 이 풀리지 않는다
        self.assertNotIn("다음 로드맵 수정 PR 본문 `## 지휘 기록` 절에 싣는다", confirm_sentence(STEP6))
        self.assertIn("handoff-confirm", confirm_sentence(STEP6))   # 양의 짝
```

`test_commands_named_in_the_reference_exist` 의 기대 집합에 `finish-check` 를 더한다.

- [ ] **Step 2: 실패를 보고, 위 표대로 글을 쓴다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_deferrals_reference.py -v`
Expected: 쓰기 전 FAIL, 쓴 뒤 PASS

- [ ] **Step 3: 온톨로지 테스트를 맞춘다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_roadmap_ontology.py -v`
Expected: 표가 말하는 상태 이름 · 쓰는 곳이 코드와 같은지 보는 케이스가 붉으면 문서를 코드에 맞춘다. 케이스가 옛 값(상태 다섯)을 글자로 기대하면 새 값으로 고친다.

- [ ] **Step 4: 곁의 락과 평가 케이스를 본다**

Run: `bash plugins/spec-distill/tests/test_epic_handoff.sh && bash plugins/spec-distill/tests/test_handoff_design_mode.sh && bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh && bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`
Expected: PASS. Task 1 Step 3 에서 찾은 테스트도 돌린다. 이어서 `grep -rl "conducting-step-6.md\|conducting-step-7.md\|brief-handoff.md\|epic-handoff.md\|redecompose.md" plugins/spec-distill/tests/evals` 로 평가 케이스를 찾아 Task 5 Step 5 와 같이 한다.

- [ ] **Step 5: Commit**

```bash
git add -- plugins/spec-distill/references plugins/spec-distill/tests/test_deferrals_reference.py plugins/spec-distill/tests/test_roadmap_ontology.py
git commit --only -m "feat(spec-distill): 새 에픽 더하기 · 이미 쌓인 것 · 끝내기 관문을 리더 절차에 잇는다" -- plugins/spec-distill/references plugins/spec-distill/tests/test_deferrals_reference.py plugins/spec-distill/tests/test_roadmap_ontology.py
```

같은 글자를 맞추느라 `references/` 밖의 사본을 고쳤으면 그 경로도 두 명령에 더한다.

---

### Task 7: 기본 브랜치 합치기 · 판 올림 · 보고

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md`
- Modify: `docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md`(`## 미룸` 표 — 미룬 것이 있을 때만)

- [ ] **Step 1: 기본 브랜치를 합친다**

Run: `git fetch origin && git merge origin/main`
Expected: 충돌이 나면 「Global Constraints」 의 겹치는 파일 표를 보고 두 쪽의 뜻을 모두 살려 푼다. `roadmap_status.py` · `qg-review.md` · 걸음 지시서는 이 계획이 더한 줄이 적으니 상대 쪽을 바탕으로 이 계획의 줄을 다시 얹는다.

- [ ] **Step 2: 판을 올린다**

Run: `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"'` 와 quality-gates 의 같은 줄.
두 플러그인 모두 그 판에서 minor 를 하나 올린다(동작을 더하는 변경). `CHANGELOG.md` 에는 바로 다음 판의 머리만 쓴다. spec-distill 의 항목에는 바뀐 사실을 적는다 — 항목 키가 바뀌어 옛 키의 넘김 확인 줄은 읽히지 않는다(레포에 그런 줄은 없었다) · 로드맵 없는 설계문서의 구현 대조가 `#<번호>` 아닌 받는 곳을 모두 경고한다 · 새 명령 셋. quality-gates 의 항목은 공유 정본 `roadmap_model.py` 가 바뀌었다는 한 줄이다.
열린 다른 PR 이 같은 판을 적었을 수 있다 — 같은 숫자는 git 이 충돌 없이 합친다. `gh pr list --state open --json number,headRefName` 으로 열린 PR 을 보고, 같은 판을 적은 PR 이 먼저 머지됐으면 이 걸음을 다시 한다.

- [ ] **Step 3: README 의 사실을 맞춘다**

Run: `grep -n "받는 곳 없음\|넘김 확인\|conductor_ledger" plugins/spec-distill/README.md`
Expected: 넘김 상태나 원장 명령을 말하는 줄이 있으면 새 상태 둘과 새 명령 셋을 그 자리에 맞춰 적는다. 없으면 고치지 않는다.

- [ ] **Step 4: 겨냥 테스트를 다시 돌린다**

Run:
```bash
python3 -m unittest plugins/spec-distill/tests/test_handoff_states.py plugins/spec-distill/tests/test_deferral.py plugins/spec-distill/tests/test_deferrals_reference.py plugins/spec-distill/tests/test_conductor_state.py plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_coverage_scope.py plugins/spec-distill/tests/test_control_plane.py plugins/spec-distill/tests/test_roadmap_model.py plugins/spec-distill/tests/test_roadmap_ontology.py plugins/spec-distill/tests/test_conductor_toc.py -v
bash plugins/spec-distill/tests/test_roadmap_status.sh && bash plugins/spec-distill/tests/test_bundle_coverage.sh && bash plugins/spec-distill/tests/test_epic_conductor_skill.sh && bash plugins/spec-distill/tests/test_epic_handoff.sh
bash shared/tests/test_changelog_integrity.sh && bash shared/tests/test_python_floor.sh && bash shared/tests/test_no_new_duplication.sh && python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py
```
Expected: PASS. 전체 스위트는 여기서 돌리지 않는다 — 머지 준비 담당자가 공유 잠금 아래 한 번 돌린다.

- [ ] **Step 5: Commit**

```bash
git add -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md
git commit --only -m "chore(spec-distill): 미룬 것 모으고 정하기 판 올림" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md
```

- [ ] **Step 6: 마지막 전체 리뷰에 수용 기준 보고를 시킨다**

고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC8 · AC9 · AC10 · AC11 · AC12 · AC13 · AC18 원문을 싣고 아래를 시킨다.

- AC 마다 한 줄씩 `AC8: 구현됨 — <근거>` 꼴로 보고한다. 판정은 `구현됨` · `미룸` · `빠짐` 가운데 하나다.
- 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 답한다 — 재분해 절차(`redecompose.md`)로 에픽을 더하는가 · `handoff_rows` 에 갈래를 더했는가(새 계산을 따로 만들지 않았는가) · 걸음 6 의 받는 곳 제안을 옮겼는가(둘이 함께 남지 않았는가).
- AC8 · AC11 · AC18 은 모델이 따르는 글이다. 글이 있는지까지가 `구현됨` 의 근거이고, 실제 지휘에서 걸어 보았는지는 따로 한 줄로 적는다(걸어 보지 못했으면 그렇게).

그 보고를 git 이 추적하지 않는 파일에 적는다.

- [ ] **Step 7: 미룬 것을 표에 올리고 구현 대조를 돌린다**

`미룸` · `빠짐` 과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 받는 곳을 모르면 `없음` 이다.

Run: `python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md <보고 파일> --acs "AC8~AC13 · AC18"`
Expected: 첫 줄과 경고를 그대로 리더에게 돌려준다. 설계문서를 고쳤으면 `git add -- docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md` 뒤 `git commit --only -m "docs(spec): single-spec-conductor 계획 1 미룸" -- <같은 경로>` 로 커밋한다. push 와 PR 은 리더의 절차를 따른다.

## 수용 기준마다 확인하는 법

| AC | 방법 | 자리 |
|---|---|---|
| AC8 | 글 확인 + 이 일 자신의 지휘에서 걸어 본다 | Task 5 · 리더의 머지 준비 |
| AC9 | 단위 테스트(`새 에픽` 이 번호로 읽히지 않음 · 묶음 이름) + 임시 레포의 상태 보기(답 줄 뒤 `새 에픽 기다림`) + 글 확인(끊겼다 이어도 같은 묶음 · 열린 수정 PR 먼저) | Task 2 Step 4 · Task 4 Step 4 · Task 6 |
| AC10 | 단위 테스트 — 답 줄 없음 · 다른 항목의 답 줄 · 고친 항목 글 · 다른 설계문서의 같은 글 · 한 표의 같은 글 둘 | Task 2 Step 4 |
| AC11 | 글 확인 + 걸어 본다 | Task 5 Step 1 |
| AC12 | 단위 테스트 + 임시 레포에서 명령 종료 코드 | Task 3 Step 1 · Task 4 Step 5 · Task 6 Step 1 |
| AC13 | 단위 테스트 | Task 4 Step 1 |
| AC18 | 명령 테스트(확인 줄 → `확인됨`) + 글 확인 + 걸어 본다 | Task 3 Step 3 · Task 4 Step 5 · Task 5 |
