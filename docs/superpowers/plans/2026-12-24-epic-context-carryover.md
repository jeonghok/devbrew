# 에픽 설계가 앞서 한 말을 이어받게 하기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 에픽 설계를 시작할 때 사용자가 앞서 한 말을 스크립트가 빠짐없이 늘어놓고, 지휘자가 말마다 쓴 자리를 적어야 첫 메시지로 갈 수 있게 한다.

**Architecture:** 말과 표의 꼴을 다루는 순수 함수는 `user_words_model.py`, 출처를 읽고 쓰는 명령 일곱은 `user_words.py` 에 둔다. 쌓기는 있는 「쌓인 기록」 에 「절」 값 `사용자 말` 을 더해 쓰고, 지휘 원장 · 상태 브랜치 코드는 고치지 않고 부른다. 지시는 `references/user-words.md` 하나에 두고 있는 문서에는 가리키는 줄만 더한다.

**Tech Stack:** Python 3.9 표준 라이브러리 · `unittest` · bash 3.2 셸 테스트(`shared/tests/assert.sh`) · git.

**Spec:** `docs/superpowers/specs/2026-12-23-epic-context-carryover-design.md` (아래의 § 는 모두 이 문서의 절이다)

## Global Constraints

- `SD` = `plugins/spec-distill`. 따로 적지 않은 경로는 레포 루트 기준이다.
- Task 1–9 는 PR #507 과 single-spec-conductor 의 다음 PR(`feature/single-spec-conductor-entry`)의 머지를 기다리지 않고 지금 한다(사용자 2026-12-24 「그래」). 두 PR 과 고칠 파일이 겹치지 않는다. Task 10 부터는 두 PR 이 모두 머지된 뒤에 한다(Task 0). 이 계획의 레포 사실은 2026-12-24 의 main(`ceabeaf0f` 로 합친 것)에서 읽었다. 두 PR 이 같은 파일을 고치므로 줄 번호가 아니라 글자로 자리를 찾는다.
- PR 은 둘이다. PR 1 은 Task 0–13, PR 2 는 Task 14–15.
- `conductor_ledger.py` · `team_files.py` · `team_status.py` · `section6.py` · `brief_body.py` 는 고치지 않고 부르기만 한다. 막히면 멈추고 리더에게 알린다.
- 스크립트 출력에는 확인한 사실만 담는다. 읽지 못한 것은 자리와 이유를 함께 낸다.
- 지시 글에 화면 글의 틀 · 문구 · 길이를 적지 않는다. 무엇을 알리는지만 적는다. 그 글자를 무는 테스트도 더하지 않는다.
- 종료 코드는 §3 의 표대로다 — 0 · 1 · 2 틀린 인자 · 3 읽지 못함 또는 쓰지 못함.
- 비밀 값은 `add` 를 부르기 전에 지휘자가 `<REDACTED>` 로 바꾼다. 찾아 주는 스크립트는 만들지 않는다.
- 새 파이썬 파일이 걸리는 레포 락: `open(` · `read_text(` 에 `encoding` 을 적는다 · `"python3"` 리터럴 금지(`sys.executable`) · 3.9 문법만 · `re.compile` 로 `## 6.` 제목을 찾지 않는다(`section6` 을 부른다).
- 테스트는 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <파일>` 과 `bash <파일>` 로 돌린다. `LC_ALL` 을 붙이지 않는다. 전체 스위트는 Task 13 에서 한 번만 돌린다.
- 새 단언은 한 번 망가뜨려 붉어지는지 본다(`docs/testing.md` 「망가뜨려 보기」). 먼저 커밋하고 사본에서 한다.
- 커밋은 Conventional Commits, 설명은 한국어, 파일을 이름으로 `git add` 한다. `git stash` · `git add -A` 는 쓰지 않는다.
- 하위 agent 를 띄울 때마다 `python3 <설치본>/scripts/model_tier.py tier <등급> --leader <리더 모델>` 이 낸 모델 · 추론 강도를 함께 싣는다.

## Review Focus

1. 한 말 안에 `~~~~` · `### U-` 로 시작하는 줄 · `|` · ` · ` · U+2028 이 든 경우 — 글자 그대로 되돌아와야 하고 다른 항목으로 갈라지지 않아야 한다. 테스트: Task 1 · Task 3.
2. 지휘자가 표를 손으로 고치다 칸 수를 깨뜨린 경우 — `list` 가 적어 둔 처리를 버리고 새로 쓰면 안 된다. 표를 그대로 두고 어느 줄인지 내며 3 으로 끝난다. 테스트: Task 3.
3. 이름 앞부분이 같은 에픽(E1 과 E11) — E1 의 표에 E11 의 말이 섞이지 않아야 한다. 테스트: Task 3.
4. 「무관」 범위 가운데에 새 줄이 끼어든 경우 — 새 줄까지 「무관」 으로 닫히면 안 된다. 테스트: Task 4.
5. 폴더가 이미 지워진 worktree 가 git 목록에 남은 경우 — 죽지 않고 그 폴더를 읽지 못했다고 알린 뒤 나머지를 읽어야 한다. 테스트: Task 3.

## 계획이 정한 것

설계가 구현에 맡겼거나 글자로 정하지 않은 것이다.

- **파일을 하나 더 둔다.** 설계는 스크립트 하나(`user_words.py`)를 적었다. 명령 일곱과 읽기 규칙이 한 파일에 들면 천 줄 안팎이 돼, 꼴을 다루는 함수를 `user_words_model.py` 로 나눈다. 부르는 명령은 `user_words.py` 하나 그대로다.
- **글 칸의 꼴.** `U-<8글자> {"때":…,"종류":…,"어디서":…,"질문":…,"몇째":…,"글":…,"뒤집음":[…],"답함":[…]}` — 이 순서의 한 줄 JSON 이다(`ensure_ascii=False`). 줄바꿈은 JSON 이 `\n` 으로 바꾸고, `str.splitlines` 가 줄로 보는 다른 글자도 `\uXXXX` 로 바꾼다. 받을 에픽은 「에픽」 칸이 말한다. `U-` 로 시작하므로 사람 줄 규칙(`human_lines.is_human`)에 걸리지 않는다.
- **열쇠.** 위 JSON 글자의 SHA-256 앞 8글자다. 때는 이 컴퓨터의 지역 시각 `YYYY-MM-DD HH:MM` 이라, 같은 분에 같은 자리에서 한 같은 말은 한 항목이다.
- **「무관」 범위.** 첫 줄의 처리 칸에 `무관 ~S1#9` 처럼 끝 줄을 적는다. `list` 를 다시 돌리면 범위 안의 줄마다 `무관` 과 같은 이유를 채우고 범위 표시를 지운다. 새 줄은 비워 둔다.
- **설계가 끝났는지.** `roadmap_status` 보고서의 `approved` 는 옛 형식에서 계획 파일이 생긴 뒤에는 채워지지 않는다. 그래서 옛 형식은 그 에픽의 설계문서를 `roadmap_status.approval_of` 로 직접 읽고, 새 형식은 보고서의 `approved` 를 쓴다. 단계가 「머지됨」 · 「끝남」 이면 둘 다 끝난 것이다.
- **승인 때의 표.** `drop` 은 설계문서(새 형식은 `INTENT.md`)에 승인 기록이 처음 나타난 커밋의 표를 읽는다. 승인 뒤에 표에 더한 줄은 사용자의 답을 대신하지 않는다. 그 커밋을 찾지 못하면 3 이다.
- **원격.** `list` · `collect` · `drop` 은 시작할 때 `git fetch origin` 을 한 번 한다. 실패하면 마지막으로 받은 판을 읽었다고 알리고 계속한다.
- **쓰는 자리.** 파일은 `--worktree`(없으면 지금 폴더의 작업 트리)에 쓰고, 쓴 절대 경로와 브랜치를 낸다.

## 파일 구조

| 파일 | 맡는 것 |
|---|---|
| 만듦 `SD/scripts/user_words_model.py` | 항목 · 열쇠 · 하신 말 파일 · 원문을 줄로 가르기 · 표 읽기와 합치기. 파일과 git 을 건드리지 않는다 |
| 만듦 `SD/scripts/user_words.py` | 출처 넷 읽기, 명령 `list` · `check` · `add` · `collect` · `post` · `drop` · `move` |
| 만듦 `SD/references/user-words.md` | 지휘자가 따르는 지시(§5) |
| 만듦 `SD/tests/test_user_words.py` | 위 두 스크립트의 테스트 |
| 고침 | `SD/scripts/roadmap_render.py` · 지시 문서 여덟 · 리뷰 프로필 · `SD/skills/spec-review/SKILL.md` · 테스트 넷 · `plugin.json` · `CHANGELOG.md` |

---

# PR 1

### Task 0: 시작 조건 (리더가 직접)

Step 1 · 2 · 4 · 5 는 Task 10 을 시작하기 전에 본다. Step 3 · 6 은 Task 1 앞에 한 번(2026-12-24, `ecd15400a` 로 main 을 합치고 확인함 — 이름이 모두 그대로다), Task 10 앞에 한 번 더 한다. 둘째에는 main 을 합친 뒤 Task 1–9 의 테스트를 다시 돌린다.

- [ ] **Step 1:** `gh pr view 507 --json state,mergedAt` 이 `MERGED` 인지 본다. 아니면 시작하지 않는다.
- [ ] **Step 2:** `gh pr list --state all --head feature/single-spec-conductor-entry --json number,state` 가 `MERGED` 인지 본다. 아직이거나 PR 이 열리지 않았으면 기다린다(사용자가 2026-12-24 에 그쪽을 먼저로 정함). 머지 없이 닫혔으면 사용자에게 묻는다.
- [ ] **Step 3:** `git merge origin/main` 뒤, 이 계획이 부르는 이름이 그대로인지 찾는다: `conductor_ledger` 의 `need_holder` · `c_add` · `c_drop` · `_status` · `_block` · `worktrees`, `leader_seat` 의 `pending_on_branch` · `pending_rows` · `pending_add` · `pending_drop`, `team_files.parse_original` · `extend_original`, `roadmap_status.approval_of`, `raw_source.label_kind`, `check_bundle_coverage` 의 `design_sections` · `acceptance_ids` · `heading_parts` · `location_problem`. 달라진 것은 이 계획에 고쳐 적고 커밋한다.
- [ ] **Step 4:** 지휘 맥락 경제 E4 의 AC31(새 형식 리뷰가 번호 파일과 원자료를 읽는 부분)이 머지됐는지 본다. `SD/tests/test_team_review_entry.sh` 가 「정답으로 읽지 못한다」 알림 한 줄을 아직 단언하면 머지 전이다. 머지 전이면 순서를 사용자에게 묻는다(§6). 그 답이 Task 12 를 정한다.
- [ ] **Step 5:** `feature/conductor-epic-briefing` 이 머지됐는지 본다. 그 브랜치는 `conducting-team.md` 의 「방향 확인」 을 이미 바꿨고 `references/epic-briefing.md` 를 새로 만든다(2026-12-24 `647f4606d`). 머지 여부가 Task 10 의 고칠 문장을 정한다.
- [ ] **Step 6:** `ls SD/tests/evals` 에서 고칠 문서의 경로를 찾는다(2026-12-24 에는 없었다). 나오면 그 케이스를 Task 13 에 더한다.

### Task 1: 항목 · 열쇠 · 하신 말 파일

**맡은 수용 기준:** AC1 · AC5

**Files:** Create `SD/scripts/user_words_model.py` · Test `SD/tests/test_user_words.py`

**Interfaces — Produces:**
- `KINDS = ("직접", "고름", "알림")` · `SECTION = "사용자 말"`
- `class WordsError(ValueError)`
- `Item(when, kind, where, text, question="", nth=1, overrides=(), answers=(), to="")` — 고칠 수 없는 dataclass. `to` 는 `받을 에픽:` 값이다
- `item_key(item: Item) -> str` — `U-` 와 16진 8글자. `to` 는 넣지 않는다
- `to_cell(item) -> str` · `from_cell(cell: str) -> tuple[str, Item]`(적힌 열쇠, 항목). 꼴이 아니면 `WordsError`
- `render_file(epic: str, roadmap: str, items: list, moved_to: str = "") -> str` · `append_items(text: str, items: list) -> str`
- `parse_file(text: str) -> ParsedFile` — `.epic` · `.roadmap` · `.moved_to` · `.items: list[tuple[str, Item]]` · `.problems: list[str]`

- [ ] **Step 1: 실패하는 테스트** — `class Items(unittest.TestCase)`

```python
BASE = M.Item("2026-12-08 14:32", "고름", "E1 설계 대화", "리뷰어도 세션으로 옮긴다", question="리뷰어의 자리는 어디로 할까")

def test_key_covers_everything_but_recipient(self):
    k = M.item_key(BASE)
    self.assertRegex(k, r"\AU-[0-9a-f]{8}\Z")
    self.assertEqual(k, M.item_key(replace(BASE, to="E3")))
    for change in ({"when": "2026-12-08 14:33"}, {"kind": "직접"}, {"where": "E2 설계 대화"}, {"question": "다른 질문"},
                   {"nth": 2}, {"text": "다른 답"}, {"overrides": ("S10#3",)}, {"answers": ("U-52d09f13",)}):
        with self.subTest(change):
            self.assertNotEqual(k, M.item_key(replace(BASE, **change)))

HARD = "첫 줄\n\n~~~~\n### U-00000000 · 가짜 · 직접 · x\n~~~~~\n| 칸 · 칸 |\u2028끝 줄 "

def test_cell_is_one_line_and_round_trips(self):
    it = replace(BASE, kind="직접", question="", text=HARD)
    cell = M.to_cell(it)
    self.assertEqual(cell.splitlines(), [cell])
    self.assertEqual(M.from_cell(cell), (M.item_key(it), it))
    self.assertIsNone(human_lines.is_human("- " + cell))

def test_file_round_trips_hard_text(self):
    items = [replace(BASE, kind="직접", question="", text=HARD), replace(BASE, overrides=("U-7c1e40ab#2", "D12"), to="E3")]
    got = M.parse_file(M.render_file("E1", "docs/r/roadmap.md", items))
    self.assertEqual((got.epic, got.roadmap, got.problems), ("E1", "docs/r/roadmap.md", []))
    self.assertEqual(got.items, [(M.item_key(i), i) for i in items])
```

  더할 케이스: `test_append_only_adds` — `append_items(text, [새 항목])` 이 `text` 로 시작하고, 이미 있는 열쇠면 `text` 와 같다. `test_changed_text_is_reported` — 파일의 글 한 글자를 바꾸면 `.problems` 가 1개이고 그 열쇠를 담으며, 항목은 `.items` 에서 빠지지 않는다. `test_same_key_different_content` — 같은 열쇠에 내용이 다른 두 항목이면 `.problems` 에 나온다. `test_choice_needs_question` — `고름` 인데 질문이 비면 `to_cell` 과 `render_file` 이 `WordsError`.
- [ ] **Step 2:** `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_user_words.py` → `No module named 'user_words_model'` 로 실패.
- [ ] **Step 3: 구현.** 파일 꼴은 §2 의 보기 그대로다. 머리는 `type: user-said` · `epic` · `roadmap` · (있으면) `moved_to`. 펜스는 글 안의 가장 긴 물결표 줄보다 하나 길고 적어도 넷이다. `몇째 질문: <n>` 줄은 `nth` 가 1 이 아닐 때만 적는다. 질문의 줄바꿈은 빈칸 하나로 바꾼 뒤 열쇠를 계산한다.
- [ ] **Step 4:** 같은 명령 → `OK`.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 하신 말 항목과 열쇠, 파일 꼴"`

### Task 2: 원문을 줄로 가르기

**맡은 수용 기준:** AC1 · AC2

**Files:** Modify `SD/scripts/user_words_model.py` · Test `SD/tests/test_user_words.py`

**Interfaces — Consumes:** `section6.body` · `brief_body.anchor_items` · `raw_source.label_kind`. **Produces:**
- `Row(rid: str, source: str, text: str, mark: str = "")` — `rid` 는 `S10#3` · `U-7c1e40ab#2`
- `statement_rows(section6_text: str, source: str) -> tuple[list[Row], list[str]]` — 둘째 값은 읽지 못한 까닭
- `item_rows(key: str, item: Item, source: str) -> list[Row]` — `직접` 은 비지 않은 줄마다, `고름` 은 하나, `알림` 은 없음
- `MODEL_SHORTENED = "모델이 줄인 글"` · `WHO_UNKNOWN = "누구의 글인지 가르지 못함"`

첫 칸(`S1`)을 가르는 규칙:

| 꼴 | 알아보는 법 | 줄이 되는 것 |
|---|---|---|
| framing 기록 | `label_kind` 가 `raw` | `### 받은 글 — 직접 친 글` 아래의 비지 않은 줄 · `당신이 답한 것` 마다 질문과 합친 한 줄 · `내가 읽은 것: 「…」 — 고름` 마다 한 줄 |
| 의도 맞추기 기록 | 첫 칸 글의 머리에 `type: intent-record` | `## 원문` 펜스의 줄 · `받은 답:` 펜스의 줄 · `[추천 수락]` 질문마다 질문 · 추천(모델이 쓴 글이라고 표시) · 받은 답을 합친 한 줄 |
| 모델이 줄인 글 | `label_kind` 가 `lost` · `unloadable`, 또는 라벨에 `seed 전문` | 줄마다 하나, `MODEL_SHORTENED` 표시 |
| 그 밖 | 위의 어느 것도 아님 | 줄마다 하나, `WHO_UNKNOWN` 표시 |

- 한 라운드의 모든 질문이 `[추천 수락]` 이고 받은 답이 한 줄이면 그 줄을 따로 싣지 않는다. 질문마다의 줄에 이미 들어 있다. 그 밖에는 싣는다.
- framing 기록에서 `### 받은 글 — ` 뒤가 `직접 친 글` 이 아니면 `WHO_UNKNOWN` 을 붙여 싣는다.
- `S2` 부터는 `☑` 이면 한 줄, `🗣` 이면 비지 않은 줄마다 한 줄이다. 인용 표시(`> `)는 뗀다.

- [ ] **Step 1: 실패하는 테스트** — `class Statements`. 입력은 테스트 안에 글자로 적는다(실제 결과물의 꼴을 줄인 것).
  - `test_framing_record`: 직접 친 글 2줄(사이에 빈 줄) · 답 하나 · 고른 풀이 하나 · 고르지 않은 풀이 하나 · 선택지 줄 → 줄이 4개이고, 선택지와 고르지 않은 풀이의 글이 어느 줄에도 없다. 답 줄에는 질문 글이 있다.
  - `test_intent_record_one_yes_to_all`: 질문 3개가 `[추천 수락]`, 받은 답 `전부 yes`, 원문 1줄, 모델의 메모 1줄 → 줄이 4개. 질문 줄 셋에 `전부 yes` 가 있고, 메모와 `내줌` 의 글은 없다.
  - `test_intent_record_extra_words_kept`: 질문 2개가 `[추천 수락]`, 받은 답이 2줄 → 줄이 원문 + 2 + 2.
  - `test_shortened_is_marked` · `test_unknown_is_marked`: 줄이 빠지지 않고 표시가 붙는다.
  - `test_same_answer_two_questions`: 같은 글 `yes` 를 두 질문에 고른 `Item` 둘(`nth` 1 · 2)의 `rid` 가 다르다.
  - `test_notice_has_no_rows`: `알림` 항목은 `[]`.
- [ ] **Step 2:** 돌려 실패를 본다.
- [ ] **Step 3: 구현.** §6 의 경계와 번호 항목은 `section6.body` · `brief_body.anchor_items` 로만 읽는다. 거부된 줄은 둘째 값으로 낸다.
- [ ] **Step 4:** 통과를 본 뒤, 실제 묶음으로 센다: `2026-12-06-artifact-dashboard-brief/E2.md` 의 S1 에서 직접 33 · 답 12 · 확인 문장 19 가 나오는지(§3). 다르면 까닭을 찾아 리더에게 알린다. 이 수는 테스트로 두지 않는다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 원문 절에서 하신 말만 줄로 가른다"`

### Task 3: `list` — 옛 형식의 출처 넷과 표

**맡은 수용 기준:** AC1 · AC7

**Files:** Create `SD/scripts/user_words.py` · Modify `SD/scripts/user_words_model.py` · Test `SD/tests/test_user_words.py`

**Interfaces — Produces:**
- 모델: `Entry(row: Row, verdict: str = "", where: str = "")` · `parse_table(text) -> ParsedTable`(`.entries` · `.unread: list[tuple[str, str, str]]`(자리, 이유, 직접 읽은 기록) · `.problems`) · `merge_table(old: ParsedTable, rows: list[Row]) -> list[Entry]` · `render_table(epic, roadmap, entries, reference: list[str], unread) -> str`
- 명령: `user_words.py list --roadmap <레포 상대 경로> --epic <번호> [--worktree <경로>]`
- `Place(top: Path, roadmap: str, epic: str, layout: str|None)` — `.said()` · `.table()` 이 §2 의 두 경로를 레포 상대로 낸다
- `Sources(rows, trusted_items: dict[str, Item], unverified: list, reference: list[str], unread: list, orphans: list[str], notices: list[str])` · `read_sources(place: Place) -> Sources`
- `known_keys(root, roadmap) -> set[str]` · `remember(root, roadmap, keys)` — `conductor_state.machine_dir` 아래 `said-keys.txt`, 한 줄에 하나

출처는 §3 의 넷이다. 다른 에픽의 브랜치는 로드맵 블록의 `브랜치:` 이름을 로컬과 `origin/` 에서, 다른 작업 폴더는 `conductor_ledger.worktrees` 로 찾는다. 하신 말로 치는 것은 셋이다 — `known_keys` 에 있는 열쇠 · 기본 브랜치 파일에 있는 열쇠 · `add --confirm` 한 열쇠(같은 목록에 든다).

- [ ] **Step 1: 실패하는 테스트** — `class ListLegacy`. 픽스처는 `test_conductor_ledger.Repo` 의 방식(견본 하나를 `copy_repo` 로 복사)으로, 로드맵 하나 · 에픽 E1 · E3 · E11 · 묶음 · 원본 결과물을 둔다.
  - `test_four_sources_one_row_each`: 묶음 1줄, worktree 의 하신 말 1개, 기본 브랜치에만 있는 하신 말 1개, 쌓인 기록 1개, E3 브랜치의 `받을 에픽: E1` 1개, 다른 worktree 에 커밋하지 않은 `받을 에픽: E1` 1개 → 줄 6개, rc 0.
  - `test_same_item_in_two_places_is_one_row`: 쌓인 기록과 파일에 같은 열쇠 → 한 줄, 출처 칸에 두 자리.
  - `test_rerun_keeps_verdicts`: 처리를 적고 다시 돌려도 그대로이고, 새 말만 빈 줄로 는다.
  - `test_changed_statement_is_new_row`: 묶음의 `S1#1` 글을 바꾸면 그 줄의 처리가 비고, 가리키던 `뒤집음:` 을 알린다.
  - `test_override_marks_only_that_line`: `뒤집음: S1#2` → `S1#2` 만 `바뀜` 과 새 말의 번호, `S1#1` 은 빈 칸. `뒤집음: D12` → 새 말의 줄에 `바꾼 확정: D12`.
  - `test_epic_names_do_not_mix`: E11 의 쌓인 말이 E1 의 표에 없다.
  - `test_table_cells_round_trip`: `|` 와 줄바꿈이 든 글이 다시 읽어도 같은 줄이다.
  - `test_broken_table_is_left_alone`: 표 한 줄에서 칸 하나를 지우면 rc 3, 파일의 바이트가 그대로, 출력에 그 줄 번호.
  - `test_unread_source`: 하신 말 파일이 UTF-8 이 아니면 rc 3, 표의 `## 읽지 못한 출처` 에 자리와 이유. 다시 돌려도 `직접 읽음:` 기록이 남는다.
  - `test_missing_worktree_folder`: 폴더를 지운 worktree 가 있어도 rc 0 이고 그 자리를 알린다.
  - `test_unverified_is_reference`: 열쇠 목록에 없고 기본 브랜치에도 없는 항목 → 표의 줄이 아니라 `## 참고` 의 「누가 더했는지 확인되지 않음」, 수가 출력에 나온다.
  - `test_reference_and_orphans`: 원본 결과물 §2 · §3 · §4 · §5 의 번호 없는 줄이 `## 참고` 에 있다. 로드맵에 없는 E9 의 파일 · 쌓인 말 · `받을 에픽: E9` 가 고아로 나오고, `moved_to:` 가 있는 파일은 나오지 않는다.
- [ ] **Step 2:** 돌려 실패를 본다.
- [ ] **Step 3: 구현.** 표의 칸은 `줄 · 출처 · 하신 말 · 처리 · 자리 또는 이유`. 칸 안의 `|` 는 `\|`, 줄바꿈은 `<br>` 로 적는다. 표 머리는 `type: user-said-table`. 출력은 줄 수 · 새 줄 수 · 확인되지 않은 수 · 읽지 못한 자리 · 고아 · 쓴 절대 경로와 브랜치다. 받는 넘김은 수와 `control_plane.py show <로드맵> <에픽>` 만 참고에 싣는다.
- [ ] **Step 4:** 통과를 본다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 하신 말을 한 표로 늘어놓는 list"`

### Task 4: `check`

**맡은 수용 기준:** AC3

**Files:** Modify 두 스크립트 · Test 같은 파일

**Interfaces — Produces:** `user_words.py check --roadmap R --epic E [--worktree W] [--spec <설계문서>]` · 모델의 `table_problems(entries, rows, epics: list[str]) -> list[str]` · `VERDICTS = ("반영", "물을 것", "바뀜", "다른 에픽", "무관")`

- [ ] **Step 1: 실패하는 테스트** — `class Check`. 한 케이스가 한 까닭이고, 1 이면 그 줄 번호가 출력에 있다.

| 케이스 | 기대 |
|---|---|
| 모든 줄에 맞는 처리 | 0 |
| 빈 줄 하나 | 1 |
| 표를 만든 뒤 쌓인 새 말 | 1 |
| 모르는 처리 · 다섯째 칸이 빔 · 「바뀜」 이 없는 줄을 가리킴 · 「다른 에픽」 이 로드맵에 없는 번호 | 저마다 1 |
| `무관 ~S1#3` 과 이유 | 0, 안의 줄은 빈 줄로 세지 않는다 |
| `반영 ~S1#3` | 1 |
| `무관 ~S1#3` 의 범위 가운데에 새 줄이 끼어든 뒤 `list` | 새 줄만 비고 `check` 는 1 |
| `--spec`: 「반영」 이 `§9` 를 가리키는데 설계문서에 없음 | 1 |
| `--spec`: 「물을 것」 이 하나 남음(`--spec` 이 없으면 0) | 1 |
| `--spec`: 「첫 메시지」 2줄 · 「일하는 방식」 1줄 | 0, 출력에 2 와 1 |
| `--spec`: 머리에 `user_words` 나 `user_words_table` 이 없음, 또는 다른 파일을 가리킴 | 1 |
| `--spec`: 하신 말 파일이 없고 `user_words: 없음` | 0 |
| 읽지 못한 출처에 `직접 읽음:` 이 없음 | 3 |
| 읽지 못한 출처마다 `직접 읽음:` 이 있음 | 0, 그 수가 출력에 있다 |

- [ ] **Step 2:** 실패를 본다.
- [ ] **Step 3: 구현.** 자리는 `check_bundle_coverage` 의 `design_sections` · `acceptance_ids` · `heading_parts` · `location_problem` 으로 본다. 읽지 못한 출처가 있으면 남은 줄도 함께 내고 3 으로 끝낸다. `check` 는 아무 파일도 쓰지 않는다.
- [ ] **Step 4:** 통과를 본다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 쓴 자리 표의 빈 줄과 틀린 처리를 세는 check"`

### Task 5: `add` — 옛 형식과 지휘 표지 없는 세션

**맡은 수용 기준:** AC4

**Files:** Modify `SD/scripts/user_words.py` · Test 같은 파일

**Interfaces — Produces:**
- `user_words.py add --roadmap R --session S --epic <받을 에픽> --kind <직접|고름|알림> --where <글> --text-file <파일> [--question <글>] [--nth <n>] [--when "YYYY-MM-DD HH:MM"] [--overrides <줄>]… [--answers <열쇠>]… [--own <자기 에픽>] [--worktree W]`
- `user_words.py add --confirm <열쇠> --roadmap R --session S --epic E`
- `design_state(root, roadmap, epic) -> tuple[str, str]` — `("끝남" | "진행" | "모름", 근거)`

- [ ] **Step 1: 실패하는 테스트** — `class AddLegacy`
  - `test_holder_adds_pending`: 표지를 쥔 세션 → `ledger pending` 에 그 에픽 · `사용자 말` 줄 하나, `known_keys` 에 열쇠, 출력에 「이 컴퓨터」 와 열쇠. 여러 줄 글이 `list` 에서 줄마다 나온다.
  - `test_choice_without_question`: rc 2, 쌓이지 않는다.
  - `test_ambiguous_override`: 줄이 둘인 `S1` 을 줄 없이 `--overrides S1` → rc 2. 없는 번호도 rc 2.
  - `test_no_marker_own_epic`: 표지 없는 세션 `--epic E1 --own E1` → `<로드맵>/E1.said.md` 에 적히고 `받을 에픽:` 줄이 없다.
  - `test_no_marker_other_epic`: `--epic E3 --own E1` → E1 의 파일에 `받을 에픽: E3`. E3 의 파일은 생기지 않는다. 커밋 전에도 E3 의 `list` 에 줄이 있다.
  - `test_no_marker_without_own`: rc 2, `--own` 이 필요하다고 낸다.
  - `test_finished_design_is_told`: 승인된 설계문서 + 계획 파일이 있는 E3 → rc 0, 쌓이고, 설계가 끝났다는 사실과 근거가 출력에 있다. `--answers` 가 있으면 내지 않는다. 승인을 읽지 못하면 읽지 못했다고 낸다.
  - `test_confirm`: 확인되지 않은 항목의 열쇠를 `--confirm` → 다음 `list` 에서 줄이 된다. 그 뒤 글이 바뀌면 다시 확인되지 않은 것이 된다. 찾을 수 없는 열쇠는 rc 2.
- [ ] **Step 2:** 실패를 본다.
- [ ] **Step 3: 구현.** 표지는 `conductor_ledger.need_holder` 로 본다(없으면 `Fail` 5). 쌓기는 `conductor_ledger.py add --section "쌓인 기록"` 과 같은 함수를 부른다. 열쇠는 쌓기가 끝난 뒤에 기억한다.
- [ ] **Step 4:** 통과를 본다. `python3 -m unittest SD/tests/test_conductor_ledger.py` 도 돌려 「절」 의 새 값이 `pending` · `flush` 를 깨지 않는지 본다. `flush` 뒤에도 `사용자 말` 줄이 남는 케이스를 `AddLegacy` 에 하나 더한다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 다른 에픽에 관한 말을 쌓는 add"`

### Task 6: 새 형식(`layout: team`)

**맡은 수용 기준:** AC1 · AC4

**Files:** Modify 두 스크립트 · Test 같은 파일

**Interfaces — Consumes:** `leader_seat.pending_on_branch` · `pending_rows` · `pending_add`, `team_files.parse_original`, `team_layout.Team`. **Produces:** `current_original(data: bytes) -> list[Section]` — 출처와 라벨마다 지금 판의 구간만.

- [ ] **Step 1: 실패하는 테스트** — `class Team(test_leader_seat.TeamRepo)`
  - `test_paths`: 하신 말은 `jobs/<과제>/said.md`, 표는 `jobs/<과제>/said-table.md`.
  - `test_only_current_original`: 원자료 사본에 같은 출처의 원문 절이 두 판 → 지금 판의 줄만 있다. 견줄 값은 `extend_original` 이 지금 판으로 치는 구간이다.
  - `test_pending_goes_to_branch_and_back`: `add` → 상태 브랜치의 `pending.md` 에 한 줄, 출력에 원격까지 갔는지. `list` 에 줄이 하나.
  - `test_branch_missing`: 상태 브랜치가 없으면 이 컴퓨터에 남고 그렇게 낸다. `list` 는 읽는다.
  - `test_both_places_are_read`: 상태 브랜치와 이 컴퓨터에 하나씩 → 두 줄.
  - `test_foreign_row_never_becomes_mine`: 둘째 클론이 올린 `사용자 말` 줄은 `## 참고` 에만 있다. `conductor_branch.py confirm --confirmed` 를 거친 뒤에도 같다. `add --confirm <열쇠>` 뒤에는 줄이 된다.
  - `test_unreadable_branch`: `pending_rows` 가 둘째 값으로 `None` 을 내면 읽지 못한 출처이고 rc 3.
  - `test_finished_design_team`: 과제 `INTENT.md` 에 승인 줄이 있으면 `add` 가 설계가 끝났다고 낸다.
- [ ] **Step 2–4:** 실패를 보고, 구현하고, 통과를 본다. `SD/tests/test_leader_seat.py` 와 `test_job_results.sh` 의 과제 폴더 케이스도 돌려 `said.md` 가 결과 대조와 나무 검사(`team_check.check_tree`)에 걸리지 않는지 본다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 새 형식 로드맵에서도 하신 말을 쌓고 읽는다"`

### Task 7: `post` · `collect`

**맡은 수용 기준:** AC4 · AC5

**Files:** Modify `SD/scripts/user_words.py` · Test 같은 파일

**Interfaces — Produces:** `user_words.py post --roadmap R --epic E [--worktree W]` · `user_words.py collect --roadmap R --session S`

- [ ] **Step 1: 실패하는 테스트** — `class PostCollect`. 옛 형식과 새 형식에서 모두 돈다.
  - `test_post_covers_the_table`: 네 출처의 말이 모두 있는 상태에서 `post` → 표의 `U-` 줄이 모두 그 파일에 있다. 한 말의 글자가 그대로다(Task 1 의 `HARD`).
  - `test_post_twice`: 두 번째에는 파일의 바이트가 같다. `list` 의 줄 수도 그대로다.
  - `test_post_drops_recipient_line`: 받은 에픽의 파일에는 `받을 에픽:` 줄이 없고 열쇠는 같다.
  - `test_post_skips_unverified`: 확인되지 않은 말은 옮기지 않고 수를 낸다.
  - `test_post_after_both_sides_appended`: 두 브랜치가 같은 파일 끝에 덧붙인 것을 두 쪽 다 남겨 합친 뒤 `post` → 같은 열쇠는 하나다. 글이 바뀐 항목은 알린다.
  - `test_collect_once`: 머지되고 브랜치가 지워진 E1 의 파일에 있는 `받을 에픽: E3` → 쌓인 기록에 하나. 다시 돌리면 0.
- [ ] **Step 2–4:** 실패를 보고, 구현하고, 통과를 본다. 뺀 뒤 · 옮긴 뒤 다시 거두는 케이스는 Task 8 에 있다. `post` 는 쌓인 기록을 지우지 않는다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 하신 말을 파일로 옮기는 post 와 거두는 collect"`

### Task 8: `drop` · `move`

**맡은 수용 기준:** AC4 · AC6 · AC7

**Files:** Modify `SD/scripts/user_words.py` · Test 같은 파일

**Interfaces — Produces:** `user_words.py drop --roadmap R --session S --epic E`(그 에픽의 모든 말. `--key` 는 쓰는 곳이 없어 마지막 리뷰에서 뺐다) · `user_words.py move --roadmap R --session S --from <옛 에픽> --to <열쇠>=<새 에픽>… [--rest-to <새 에픽>] [--worktree W]`

- [ ] **Step 1: 실패하는 테스트** — `class DropMove`.

| 케이스 | 기대 |
|---|---|
| 파일에 있으나 기본 브랜치에 머지되지 않음 | 1, 줄이 남고 까닭을 낸다 |
| 머지됨 · 설계 중인 에픽 | 0, 쌓인 기록에서 빠지고 `list` 의 줄 수는 그대로 |
| 머지됨 · 설계가 끝난 뒤 들어온 말 · 답 없음 | 1 |
| 같은 말에 `답함:` 항목이 머지됨 | 0, 두 줄이 함께 빠진다 |
| 머지됨 · 승인 커밋의 표에 처리와 함께 있던 말 | 0 |
| 승인 뒤에야 표에 더한 말 · 답 없음 | 1 |
| 기본 브랜치를 읽지 못함 | 3, 빼지 않는다 |
| `move` 로 항목 둘을 E7 · E8 로 나눔 | 받을 파일에 같은 열쇠, 옛 파일의 항목은 그대로, 쌓인 말은 새 에픽의 줄이 생긴 뒤 옛 줄이 빠짐 |
| 일부만 옮김 | `moved_to:` 가 없고 남은 말이 고아로 나옴 |
| 모두 옮김 | 옛 파일 머리에 `moved_to: E7, E8`, 고아로 나오지 않음 |
| 다른 에픽의 파일에 `받을 에픽: <옛 에픽>` 으로 남은 말 | 받을 에픽의 파일에 들어간다 |
| `collect` → `post` → 머지 → `drop` 뒤, 또는 `move` 뒤 다시 `collect` | 쌓인 기록에 더해지는 것이 0 |
| 로드맵에 없는 받을 에픽 · 모르는 열쇠 | 2, 아무것도 쓰지 않는다 |
| 새 줄을 쌓는 데 실패(`pending_add` 가 `commit None`) | 3, 옛 줄이 남는다 |

- [ ] **Step 2:** 실패를 본다.
- [ ] **Step 3: 구현.** 머지됐는지는 기본 브랜치의 하신 말 파일에서 같은 열쇠와 같은 내용을 찾아 본다. `move` 의 차례는 받을 파일 쓰기 → 새 줄 쌓기 → 새 줄 확인 → 옛 줄 빼기 → `moved_to:` 다.
- [ ] **Step 4:** 통과를 본다. 두 형식에서 `add → post → 머지 → drop → collect → list` 를 끝까지 걷는 `test_full_cycle` 을 더한다 — 끝의 `list` 가 처음과 같은 줄을 낸다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 머지된 말을 빼는 drop 과 재분해 때 옮기는 move"`

### Task 9: 해결된 질문의 답 · 재분해 뒤의 파일

**맡은 수용 기준:** AC7 · AC8

**Files:** Modify `SD/scripts/roadmap_render.py`(`index_brief`) · Test `SD/tests/test_roadmap_render.py` · `SD/tests/test_roadmap_write.sh`

- [ ] **Step 1: 실패하는 테스트.** `test_roadmap_render.py` 에 `test_resolved_question_carries_its_answer`: §0 이 `- OQ1 [해결 ⟨S2⟩] — 무엇을 쓸까`, §3 이 `- OQ1 [해결 ⟨S2⟩]: 무엇을 쓸까 — 해결: 가를 쓴다` 이면 `index_brief(...).lines["OQ1"]` 이 §3 의 줄이다. `[열림]` 인 OQ2 는 §0 의 줄 그대로다. §3 에 없는 해결 질문도 §0 의 줄이다. `test_roadmap_write.sh` 에 옛 형식과 새 형식의 `update` 앞뒤로 하신 말 파일의 `cksum` 이 같다는 단언과, 새로 만든 묶음(새 형식은 `sources.md`)에 `해결: ` 답이 있다는 단언을 더한다.
- [ ] **Step 2:** 실패를 본다. 하신 말 파일의 `cksum` 단언은 처음부터 통과한다 — 사본에서 생성기가 그 파일을 지우게 바꿔 붉어지는지 본다.
- [ ] **Step 3: 구현.** §0 을 읽은 뒤, `brief_body.decision_entries(_body(brief, "## 3."))` 에서 번호가 있고 `[해결` 이 든 줄로 `lines[oq]` 를 바꾼다.
- [ ] **Step 4:** `test_roadmap_render.py` · `test_roadmap_render_r2.py` · `test_roadmap_write.py` · `test_roadmap_write.sh` 가 통과한다.
- [ ] **Step 5:** `git commit -m "fix(spec-distill): 해결된 질문의 답을 에픽 묶음에 싣는다"`

### Task 10: 지시와 가리키는 줄

**맡은 수용 기준:** AC9

**Files:** Create `SD/references/user-words.md` · Modify `SD/references/{conducting,conducting-step-3,conducting-step-6,conducting-step-7,conducting-manual,conducting-team,epic-handoff,redecompose}.md` · Test `SD/tests/test_epic_handoff.sh` · `SD/tests/test_conducting_loop.sh`

`user-words.md` 에는 §5 의 「담는 것」 목록 전부와 §4 의 「쌓기 · 가리기 · 언제 · 설계가 이미 끝났으면 · 거두기 · 올리기 · 빼기 · 머지 충돌 · 재분해」 를 지휘자가 할 일로 적는다. 명령은 Task 3–8 의 글자 그대로 싣고 스크립트의 속은 적지 않는다. `흐름:` 칸으로 다른 흐름을 가는 에픽에는 걸지 않는다고 적는다.

| 파일 | 더하거나 고치는 것 |
|---|---|
| `conducting.md` | 공통 규칙에 한 줄 — 어느 걸음에서든 다른 에픽에 관한 말을 들으면 `user-words.md` 의 「쌓기」 를 따른다 |
| `conducting-step-3.md` | 「판단」 에서 `superpowers:brainstorming` 을 부르는 문장 뒤 — 첫 메시지 전에 `user-words.md` 를 읽고 `check` 가 0 이 된 뒤 간다 |
| `conducting-manual.md` | 3번 「흐름과 설계」 에 같은 뜻의 한 문장 |
| `conducting-team.md` | 「방향 확인」 행에서 원문 대응표를 보이라는 부분을 고친다 — 대응표의 몫은 쓴 자리 표가 맡고, 사용자에게는 `user-words.md` 가 정한 세 가지와 표의 자리, 찾은 것을 알린다. 에픽 설명이 먼저 머지됐으면 그 행의 「대응표와 찾은 것을 그 설명에 담는다」 를, 아니면 지금 문장을 고친다. 설계 없이 갈 과제에는 쓴 자리 표를 걸지 않으므로 그 과제의 대응표는 그대로 둔다 |
| `epic-briefing.md`(에픽 설명이 먼저 머지됐을 때만) | 「team 형식」 줄의 「원문 대응표와 찾은 것을 설명에 담는다」 를 위와 같은 뜻으로 고친다. 표는 이 설명을 보내기 전에 채우고, 설명을 보낸 뒤 사용자가 한 말은 `add` 와 `list` 로 표에 더한 다음 설계 대화를 시작한다 |
| `epic-handoff.md` | 넘김 줄 둘에 `${CLAUDE_PLUGIN_ROOT}/references/user-words.md` 를 읽고 첫 메시지 전과 설계문서 커밋 전에 따르라는 문장. 자리표를 새로 만들지 않는다 |
| `conducting-step-6.md` | 머지 뒤 `collect` 와 `drop` 을 돌린다. PR 본문에 실은 줄을 빼는 문장에서, 절이 `사용자 말` 인 줄은 본문에만 싣고 빼지 않는다 — `post` 한 파일을 싣는다 |
| `conducting-step-7.md` | 남은 `사용자 말` 은 `post` 한 파일로 로드맵 수정 PR 에 싣고 머지된 뒤 `drop` 으로 뺀다 |
| `redecompose.md` | 「5. 적용」 의 `update` 뒤 — 에픽이 나뉘거나 없어지면 `move`, 끝에 `list` 의 고아가 0 인지 본다 |

- [ ] **Step 1: 실패하는 테스트.** `test_epic_handoff.sh`: 줄 둘에 저마다 `references/user-words.md` 가 있고 그 파일이 실제로 있다. `test_conducting_loop.sh`: 걸음 3 · 6 · 7 과 `conducting.md` · `conducting-manual.md` · `conducting-team.md` · `redecompose.md` 에 `user-words.md` 가 있고, 걸음 6 · 7 에 `사용자 말` 이 있다. 문장의 글자는 물지 않는다.
- [ ] **Step 2:** 두 파일을 돌려 새 단언만 실패하는지 본다.
- [ ] **Step 3:** 글을 쓴다. #507 과 `conductor-epic-briefing` 이 같은 자리에 더한 줄은 지키고 그 옆에 둔다. 에픽 설명이 이미 들어와 있으면 차례는 조사 → 표 → `check` → 에픽 설명 → 첫 메시지다(§1).
- [ ] **Step 4:** 위 두 테스트와 `test_conducting_reference.sh` · `test_conductor_dispatch_reference.sh` · `test_conducting_interview_stage.sh` 가 통과한다. 크기 상한에 걸리면 상한을 올리지 말고 리더에게 알린다.
- [ ] **Step 5:** `git commit -m "docs(spec-distill): 하신 말을 쌓고 대조하는 지시와 가리키는 줄"`

### Task 11: 설계 리뷰가 하신 말을 정답으로 읽게

**맡은 수용 기준:** AC10

**Files:** Modify `SD/references/docreview-profiles/design-doc.md` · `SD/skills/spec-review/SKILL.md` · Test `SD/tests/test_design_profile_source.sh`

- [ ] **Step 1: 실패하는 테스트.** `ground_truth` 줄 · 층 1 첫 문장 · 「층 1 판정 관계」 줄에 저마다 `user_words` 가 있다. 프로필에 `user_words_table` 이 있다. `layer_rubric` 의 `layer1` 단언은 그대로 통과한다.
- [ ] **Step 2:** 실패를 본다.
- [ ] **Step 3: 고친다.** 프로필에 담을 뜻은 다섯이다.
  - 설계문서 머리에 `user_words` 가 있으면 그 하신 말 파일도 정답이다. 묶음의 원문과 다르면 나중에 직접 한 말을 따른다.
  - `user_words_table` 의 표는 정답이 아니라 검토할 대상이다. 처리를 하신 말과 설계에 비추어 본다.
  - `user_words: 없음` 이면 묶음의 원문만 정답으로 표를 검토한다.
  - 종류가 `알림` 인 항목은 참고이고, `받을 에픽:` 이 다른 에픽인 항목은 이 설계의 요구가 아니다.
  - 두 칸이 없으면 지금과 같다.

  `SKILL.md` 에는 「승인 게이트를 띄우기 직전에」 문단 앞에, 설계문서 머리에 `user_words` 칸이 있으면 `user-words.md` 의 「다시 대조」 를 먼저 따른다는 한 줄만 더한다. 그 대조가 설계문서를 바꾸면 원장 열기부터 다시 돌아 바뀐 곳을 리뷰한다.
- [ ] **Step 4:** `test_design_profile_source.sh` 와, `grep -l "spec-review/SKILL.md" SD/tests/*.sh SD/tests/*.py` 가 낸 테스트가 통과한다. 줄 수 상한 테스트가 걸리면 멈춰 알린다.
- [ ] **Step 5: 실제로 읽는지 본다.** 임시 폴더에 작은 설계문서 · 하신 말 파일 · 표를 두고 `spec-distill:doc-critic` 을 세 번 띄운다. (가) 하신 말 하나가 설계에서 빠지고 표에는 「무관」 → 그 빠짐을 지적한다. (나) 두 칸이 없는 같은 설계문서 → 하신 말 파일을 들지 않는다. (다) 빠진 항목이 `알림` 과 `받을 에픽: E3` 뿐 → 빠졌다고 지적하지 않는다. 결과를 PR 본문에 적는다.
- [ ] **Step 6:** `git commit -m "feat(spec-distill): 설계 리뷰가 하신 말 파일을 정답으로 읽는다"`

### Task 12: 새 형식의 리뷰가 원자료 사본의 지금 판을 모두 읽게

**맡은 수용 기준:** AC10

Task 0 의 Step 4 에서 E4 의 AC31 이 머지된 것을 확인했거나, 사용자가 순서를 답한 뒤에만 한다. E4 는 2026-12-24 에 방법을 바꿨다(`f6d990f2e`) — 진입 스크립트가 내용을 싣지 않고, 리뷰 프로필이 과제 파일 · 번호 파일 · 지시 원문 범위의 원자료 줄을 정답으로 가리킨다. 이 과제도 그 길을 따른다.

**Files:** Modify `SD/references/docreview-profiles/design-doc.md`(E4 가 더한 과제 파일 모드) · Test `SD/tests/test_design_profile_source.sh`

- [ ] **Step 1: 실패하는 테스트.** 과제 파일 모드의 글에, 설계문서 머리에 `user_words` 가 있으면 원자료 사본의 지금 판 전체가 정답이라는 것과 지금 판을 가리는 법이 있다. E4 가 더한 단언은 그대로 통과한다.
- [ ] **Step 2–3:** 실패를 보고 프로필을 고친다. 지금 판을 가리는 법은 Task 6 의 `current_original` 과 같은 규칙을 글로 적는다. 두 칸이 없는 설계문서는 E4 가 정한 대로다.
- [ ] **Step 4: 실제로 읽는지 본다.** 원문 절이 두 판인 원자료 사본으로 `spec-distill:doc-critic` 을 띄운다. 지시 원문 범위 밖의 지금 판에만 있는 말이 설계에서 빠졌으면 지적하고, 옛 판에만 있는 말은 요구로 읽지 않는다. 리뷰어가 글만 보고 지금 판을 가리지 못하면 멈추고 리더에게 알린다.
- [ ] **Step 5:** `git commit -m "feat(spec-distill): 새 형식 리뷰가 원자료의 지금 판을 모두 읽는다"`

### Task 13: 검증 · 판 · PR 1 (리더가 직접)

**맡은 수용 기준:** AC11 · AC13

- [ ] **Step 1: 셋째 사례를 정한다.** 둘째 사례를 돌리기 전에 고르고 정답 목록을 `replay/answer-key.md` 에 적는다(기준은 설계의 「셋째 사례」). 구하지 못하면 여기서 사용자에게 묻는다.
- [ ] **Step 2: 대시보드 E1 로 5번.** 본 checkout 의 `.claude/spec-distill/epic-context-carryover/replay/run2.sh` 를 바탕으로, 그때의 레포 사본에 고친 지시와 스크립트를 넣고 `Bash(python3 *user_words.py*)` 만 더 허용한다. 막는 자리 · 모델(`claude-opus-5-6`) · 메모리 끄기는 고치기 전과 같게 둔다. 막은 자리를 읽은 실행은 버리고 그 수를 적는다.
- [ ] **Step 3: 판정.** 고치기 전 5번과 섞어 이름을 가린 뒤, 어느 쪽인지 모르는 별도 agent 가 정답 목록에 견준다. 한 번이라도 놓치면 표에서의 처리(없었다 · 「무관」 · 「반영」 이라 적고 안 씀)를 보고 고쳐 다시 5번 돌린다. 세 판을 실패하면 멈추고 사용자에게 묻는다.
- [ ] **Step 4: qg E1 로 5번.** 모두 통과하면 검증은 끝이다. 놓치면 고친 뒤 대시보드 E1 과 셋째 사례를 저마다 5번 돌린다. 셋째에서도 놓치면 멈추고 사용자에게 묻는다(AC11).
- [ ] **Step 5: 판.** `SD/.claude-plugin/plugin.json` 을 기본 브랜치 판의 다음 minor 로 올리고 `SD/CHANGELOG.md` 에 적는다. 기본 브랜치의 판은 합치기 직전에 `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 으로 다시 본다.
- [ ] **Step 6: 마지막 전체 리뷰.** 가장 센 등급의 새 리뷰어에게 브랜치 전체와 설계의 AC 목록을 주고, AC 마다 `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐)로 받는다. 설계 「있는 것 검토」 가 고른 것(쌓인 기록 · `section6` · `anchor_items` · 자리 확인 함수)을 실제로 썼는지도 묻는다. 보고는 git 이 추적하지 않는 `.claude/spec-distill/epic-context-carryover-ac.md` 에 두고, AC12 는 PR 2 의 몫이라 미룸으로 적는다.
- [ ] **Step 7:** `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 의 경고를 사용자에게 보인다. 미룸과 빠짐은 설계의 `## 미룸` 표에 올린다.
- [ ] **Step 8: 스위트.** `bash tools/suite/run-all.sh` 를 이 브랜치와 `origin/main` 에서 돌려, 이 변경 때문에 새로 실패하는 것이 없는지 본다(AC13). worktree 에서만 나는 기존 실패는 이름을 적어 가른다.
- [ ] **Step 9: PR 1.** 본문에 검증 결과(버린 실행의 수 · 고치기 전후 · 비용), qg E1 은 나아졌다는 증거로는 약하다는 것, 설계 도중의 지적이 사라지지 않는지는 아직 보지 않았다는 것을 적는다. 머지는 사용자가 정한다.

---

# PR 2

### Task 14: 열 에픽의 빠진 말 채우기 (리더가 직접)

**맡은 수용 기준:** AC12

**Files:** Create `docs/superpowers/roadmaps/<로드맵>/<에픽>.said.md` 열 개 — 대시보드 E2 · E3 · E4 · E5, 화면 글 E6 · E7 · E10 · E11, 지휘 맥락 경제 E5 · R5. 그때 새 형식으로 옮겨졌으면 `jobs/<에픽>/said.md` 다.

PR 1 이 머지되고 설치본이 그 판으로 오른 뒤, 새 브랜치에서 한다. 재료는 본 checkout 의 `.claude/spec-distill/epic-context-carryover/said/` 다.

- [ ] **Step 1: 뒤에 한 말을 더 뽑는다.** §7 표의 로드맵마다 「마지막으로 든 말」 뒤의 대화를 훑는다. 그 뒤에 새로 연 지휘 세션도 찾는다. 지휘자가 일하는 중에 온 글 · 기타 칸 답 · 그림이 붙은 글 · 중복으로 걸러진 말을 따로 센다. 뽑는 스크립트는 일회용이고 플러그인에 넣지 않는다.
- [ ] **Step 2: 가리기.** 비밀 값으로 보이는 글을 `<REDACTED>` 로 바꾸고 바꾼 수를 적는다. 공개 레포에 올라가기 전 마지막 자리다.
- [ ] **Step 3: 에픽을 가른다.** 여러 에픽에 걸치거나 애매하면 관련된 에픽 모두에 넣고, 애매한 것은 목록으로 남긴다. 다른 세션의 알림은 `알림` 이다. 뒤집은 말에는 `뒤집음:` 을 적는다. 뽑은 말마다 받은 에픽 또는 넣지 않은 이유를 표 하나(`reviews/said-fill.md`, 로드맵 폴더마다)에 적는다.
- [ ] **Step 4: 손으로 보강한 절.** 대시보드 E2–E5 의 8절, E3 · E4 · E5 의 9절에서 하신 말은 항목으로, 원본 결과물에 없는 조사 자료는 `알림` 으로 옮긴다. 원본에 있는 줄은 옮기지 않는다.
- [ ] **Step 5: 이미 있는 묶음의 해결된 질문.** 열 에픽의 묶음에 답이 빠진 질문마다, 해결 문장이 가리키는 사용자의 원문과 고른 선택지를 찾아 질문과 함께 넣는다. 이미 있는 답이면 넣지 않는다.
- [ ] **Step 6: 쓰고 센다.** `add` 의 표지 없는 길(`--own <에픽>`)로 파일을 쓴다. 에픽마다 `list` 를 돌려 rc 0 인지, 뽑은 말의 수와 파일의 항목 수가 맞는지 본다. 이 확인용 표는 커밋하지 않는다.
- [ ] **Step 7: 설계가 끝난 에픽.** `add` 가 설계가 끝났다고 알린 에픽(화면 글 E11 이 그럴 수 있다)은 새 말을 지금 설계에 반영할지, 새 일로 만들지 사용자에게 묻고 답을 `답함:` 항목으로 남긴다. E11 의 설계는 보낸 58개와 이미 대조했고 「어긋나거나 빠진 것은 없다」 고 적었다(`feature/qg-text-strip` 의 `2026-12-24-qg-text-strip-design.md` 지휘 기록). 그 58개는 다시 묻지 않고, 그 뒤에 더해진 말만 본다.
- [ ] **Step 8:** `git commit -m "docs(roadmap): 설계 전 에픽 열 개에 앞서 한 말을 채운다"`

### Task 15: 남길 말과 PR 2 (리더가 직접)

**맡은 수용 기준:** AC12

- [ ] **Step 1: 남긴다.** `add --kind 알림` 으로 셋을 쌓는다 — qg 다시 짜기 E5 에 「설계를 다시 열기 직전에 2026-12-21 대화와 뽑아 둔 46개(`said/out-qg.md`)를 채운다」, skill 크기 줄이기 E2–E6 에 「설계 시작 직전에 지난 지휘 대화를 훑어 채운다」, 지휘 맥락 경제 R5 에 「하신 말 파일과 표를 `jobs/<에픽>/` 로 옮긴다」. 쌓기는 그 로드맵의 지휘 표지를 쥔 세션만 할 수 있다. 다른 세션이 쥐고 있으면 표지를 빼앗지 말고 그 세션에 글로 전한 뒤 받았는지 적는다.
- [ ] **Step 2: 올리기 직전에 한 번 더 훑는다.** Task 14 의 Step 1 뒤에 한 말만 더한다. PR 1 뒤에 쌓인 기록에 이미 든 말과 겹치지 않는지 열쇠와 글로 본다.
- [ ] **Step 3: PR 2.** 본문에 에픽마다 항목 수, 애매해서 여러 에픽에 넣은 말의 목록, 넣지 않은 말과 이유가 있는 파일의 경로, 가린 수를 적는다. AC12 를 이 PR 로 확인한다. 머지는 사용자가 정한다.
- [ ] **Step 4: 다음 에픽에서 볼 것.** 머지 뒤 처음 설계하는 에픽에서 설계 도중의 지적이 결과물에 남는지 본다(설계 「다음 에픽에서 볼 것」). 그 에픽의 쌓인 기록에 `알림` 으로 남긴다.
