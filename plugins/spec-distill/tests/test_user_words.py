# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 파일 꼴 · 원문을 줄로 가르기.

Run (리포 루트에서): python -m unittest plugins/spec-distill/tests/test_user_words.py
"""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import human_lines  # noqa: E402
import user_words_model as M  # noqa: E402

BASE = M.Item("2026-12-08 14:32", "고름", "E1 설계 대화", "리뷰어도 세션으로 옮긴다", question="리뷰어의 자리는 어디로 할까")
HARD = "첫 줄\n\n~~~~\n### U-00000000 · 가짜 · 직접 · x\n~~~~~\n| 칸 · 칸 |\u2028끝 줄 "
# 손으로 적은 칸. 열쇠는 `{…}` 글자를 shasum -a 256 에 넣어 얻은 앞 8글자다.
BASE_CELL = ('U-%s {"때":"2026-12-08 14:32","종류":"고름","어디서":"E1 설계 대화","질문":"리뷰어의 자리는 어디로 할까",'
             '"몇째":1,"글":"리뷰어도 세션으로 옮긴다","뒤집음":[],"답함":[]}')
BASE_KEY = "a6a50b5c"


class Items(unittest.TestCase):
    def test_key_covers_everything_but_recipient(self):
        k = M.item_key(BASE)
        self.assertRegex(k, r"\AU-[0-9a-f]{8}\Z")
        self.assertEqual(k, M.item_key(replace(BASE, to="E3")))
        for change in ({"when": "2026-12-08 14:33"}, {"kind": "직접"}, {"where": "E2 설계 대화"}, {"question": "다른 질문"},
                       {"nth": 2}, {"text": "다른 답"}, {"overrides": ("S10#3",)}, {"answers": ("U-52d09f13",)}):
            with self.subTest(change):
                self.assertNotEqual(k, M.item_key(replace(BASE, **change)))

    def test_cell_form_is_fixed(self):
        """적힌 열쇠는 파일 · 쌓인 기록에 남는다 — 칸의 글자가 달라지면 옛 항목이 모두 「바뀜」 이 된다."""
        self.assertEqual(M.to_cell(BASE), BASE_CELL % BASE_KEY)

    def test_question_line_breaks_become_spaces(self):
        it = replace(BASE, question="첫 줄\r\n둘째\u2028셋째")
        self.assertEqual(it.question, "첫 줄 둘째 셋째")
        self.assertEqual(M.item_key(it), M.item_key(replace(BASE, question="첫 줄 둘째 셋째")))

    def test_cell_is_one_line_and_round_trips(self):
        it = replace(BASE, kind="직접", question="", text=HARD)
        cell = M.to_cell(it)
        self.assertEqual(cell.splitlines(), [cell])
        self.assertEqual(M.from_cell(cell), (M.item_key(it), it))
        self.assertIsNone(human_lines.is_human("- " + cell))
        other = replace(it, text="a\rb\x0bc\x0cd\x1ce\x85f\u2029g\n", overrides=("D12",), answers=("U-52d09f13",), nth=3)
        cell = M.to_cell(other)
        self.assertEqual(cell.splitlines(), [cell])
        self.assertEqual(M.from_cell(cell), (M.item_key(other), other))

    def test_bad_cell(self):
        good = BASE_CELL % BASE_KEY
        for cell in ("", "아무 글", good[2:], good[:-1], good.replace('"몇째":1', '"몇째":"1"'),
                     good.replace('"답함":[]', '"답함":""'), good.replace(',"답함":[]', ""),
                     good.replace('"글":', '"본문":'), good.replace('"고름"', '"추측"'), "U-00000000 [1]"):
            with self.subTest(cell):
                with self.assertRaises(M.WordsError):
                    M.from_cell(cell)

    def test_choice_needs_question(self):
        for q in ("", "  "):
            with self.subTest(q):
                it = replace(BASE, question=q)
                with self.assertRaises(M.WordsError):
                    M.to_cell(it)
                with self.assertRaises(M.WordsError):
                    M.render_file("E1", "docs/r/roadmap.md", [it])

    def test_header_fields_must_fit_one_line(self):
        for change in ({"where": "E1\n설계"}, {"where": ""}, {"when": "어제"}, {"to": "E3\u2028"}, {"kind": "추측"},
                       {"overrides": ("S1#1\nD2",)}, {"nth": 0}, {"text": "\udc80"}):
            with self.subTest(change):
                with self.assertRaises(M.WordsError):
                    M.render_file("E1", "docs/r/roadmap.md", [replace(BASE, **change)])


class Files(unittest.TestCase):
    def test_file_round_trips_hard_text(self):
        items = [replace(BASE, kind="직접", question="", text=HARD),
                 replace(BASE, overrides=("U-7c1e40ab#2", "D12"), to="E3")]
        got = M.parse_file(M.render_file("E1", "docs/r/roadmap.md", items))
        self.assertEqual((got.epic, got.roadmap, got.problems), ("E1", "docs/r/roadmap.md", []))
        self.assertEqual(got.items, [(M.item_key(i), i) for i in items])

    def test_file_form(self):
        """§2 의 보기 그대로."""
        self.assertEqual(M.render_file("E1", "docs/r/roadmap.md", [BASE]),
                         "---\ntype: user-said\nepic: E1\nroadmap: docs/r/roadmap.md\n---\n\n"
                         "### U-%s · 2026-12-08 14:32 · 고름 · E1 설계 대화\n"
                         "질문: 「리뷰어의 자리는 어디로 할까」\n~~~~\n리뷰어도 세션으로 옮긴다\n~~~~\n" % BASE_KEY)

    def test_edge_texts_and_optional_lines(self):
        texts = ["", "끝 개행\n", "\n\n앞뒤 빈 줄\n\n", "끝 빈칸  ", "~~~~~~~~\n", "  ~~~~  "]
        items = [replace(BASE, kind="직접", question="", where="대화 · 둘째 창", text=t) for t in texts]
        items.append(replace(BASE, question="「겹친」 따옴표」", nth=2, answers=("U-52d09f13", "U-7c1e40ab")))
        text = M.render_file("E1", "docs/r/roadmap.md", items, moved_to="E7, E8")
        got = M.parse_file(text)
        self.assertEqual((got.moved_to, got.problems), ("E7, E8", []))
        self.assertEqual(got.items, [(M.item_key(i), i) for i in items])
        self.assertEqual(text.count("\n몇째 질문: "), 1)

    def test_append_only_adds(self):
        text = M.render_file("E1", "docs/r/roadmap.md", [BASE])
        new = replace(BASE, text="새 답")
        out = M.append_items(text, [BASE, new, new])
        self.assertTrue(out.startswith(text))
        self.assertEqual(M.parse_file(out).items, [(M.item_key(BASE), BASE), (M.item_key(new), new)])
        self.assertEqual(M.append_items(text, [BASE, replace(BASE, to="E3")]), text)
        cut = M.append_items(text.rstrip("\n"), [new])   # 끝 개행이 없는 파일
        self.assertEqual(M.parse_file(cut).problems, [])
        self.assertEqual(len(M.parse_file(cut).items), 2)

    def test_append_after_open_fence_is_refused(self):
        """닫히지 않은 펜스 뒤에 덧붙이면 새 말이 앞 항목의 글이 된다."""
        text = M.render_file("E1", "docs/r/roadmap.md", [BASE])[:-len("~~~~\n")]
        with self.assertRaises(M.WordsError):
            M.append_items(text, [replace(BASE, text="새 답")])

    def test_changed_text_is_reported(self):
        text = M.render_file("E1", "docs/r/roadmap.md", [BASE]).replace("옮긴다", "옮겼다")
        got = M.parse_file(text)
        self.assertEqual(len(got.problems), 1)
        self.assertIn(M.item_key(BASE), got.problems[0])
        self.assertEqual(got.items, [(M.item_key(BASE), replace(BASE, text="리뷰어도 세션으로 옮겼다"))])

    def test_same_key_different_content(self):
        text = M.render_file("E1", "docs/r/roadmap.md", [BASE])
        entry = text[text.index("### "):]
        got = M.parse_file(text + "\n" + entry.replace("옮긴다", "옮겼다"))
        # 하나는 「열쇠가 맞지 않는다」, 하나는 「같은 열쇠에 다른 내용」
        self.assertEqual(len(got.problems), 2, got.problems)
        self.assertEqual([k for k, _ in got.items], [M.item_key(BASE)] * 2)
        self.assertEqual(M.parse_file(text + "\n" + entry).problems, [])   # 같은 내용이 두 번인 것은 알리지 않는다

    def test_unreadable_parts_are_reported_not_invented(self):
        hard = replace(BASE, kind="직접", question="", text=HARD)
        good = M.render_file("E1", "docs/r/roadmap.md", [hard])
        forged = "### U-00000000 · 2026-12-08 14:32 · 직접 · x\n~~~~\n가짜\n~~~~"   # 글 안에 항목 꼴
        quoting = M.render_file("E1", "docs/r/roadmap.md", [replace(hard, text=forged)])
        cases = {
            "머리가 깨진 항목의 펜스 안": quoting.replace("· 직접 · E1", "· E1", 1),
            "모르는 줄": good + "<<<<<<< HEAD\n",
            "항목 안의 모르는 줄": good.replace("\n~~~~~~\n", "\n비고: x\n~~~~~~\n", 1),
            "머리말 없음": good[good.index("### "):],
            "다른 type": good.replace("type: user-said", "type: roadmap"),
        }
        for name, text in cases.items():
            with self.subTest(name):
                got = M.parse_file(text)
                self.assertTrue(got.problems)
                self.assertNotIn("U-00000000", [k for k, _ in got.items])
        no_question = M.render_file("E1", "docs/r/roadmap.md", [BASE]).replace("질문: 「리뷰어의 자리는 어디로 할까」\n", "")
        got = M.parse_file(no_question)
        self.assertEqual((got.items, len(got.problems)), ([], 1))


def section(*items: str) -> str:
    """묶음의 §6 — 앞뒤에 다른 절을 둔다."""
    return "## 5. 기각 · 위험\n\n- K1\n\n## 6. 사용자 원문\n\n> **출처 표기** — 🗣 사용자 발화\n\n%s\n\n## 7. 인터페이스\n" % "\n".join(items)


def loaded(label: str, *blocks: str) -> str:
    """첫 칸 — 글마다 열 0 펜스 안에 줄 앞 빈칸 넷."""
    return "- **S1** 🗣 %s:\n" % label + "\n".join(
        "~~~~\n%s\n~~~~" % "\n".join("    " + line for line in b.split("\n")) for b in blocks)


RAW = "최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절)"
RECEIVED = """## 1. 원문

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05

작업이 흩어져 있다

- md 는 글이 많다"""
ASKED = """## 2. 질문 전체

### 라운드 1

- 물은 것: 어디까지 모을까요?
  - 선택지: 로드맵만 / 레포 전부
  - 당신이 답한 것 (라벨): 둘 다
- 물은 것: 언제 볼까요?
  - 선택지: 아침 / 저녁
  - 당신이 답한 것: (답 없음)
- 확인 질문: 라운드 1 의 풀이
  - 내가 읽은 것: 「한 자리로 모은다」 — 고름
  - 내가 읽은 것: 「HTML 로 만든다」 — 고르지 않음"""


def record(questions: "list[tuple[str, str]]", answer: str, fence: str = "~~~") -> str:
    """의도 맞추기 기록 — 원문 한 줄, 라운드 하나."""
    asked = "\n".join("- Q%d 물은 것: %s\n  - 추천: 추천%d · 근거: 모델 짐작 · 내줌: 대가%d\n  - 답: [%s]" % (n, q, n, n, tag)
                      for n, (q, tag) in enumerate(questions, 1))
    return ("---\ntype: intent-record\n---\n\n## 원문\n~~~\n스킬이 너무 크다\n%s\n\n## 문답\n\n### 라운드 1\n%s\n\n"
            "받은 답:\n~~~\n%s\n~~~\n\n## 뒤 단계로 넘김\n- 넘긴 결정\n\n## 모델의 메모\n이 절은 모델이 쓴 것이다.\n- 추론: 메모 한 줄"
            % (fence, asked, answer))


class Statements(unittest.TestCase):
    def rows(self, *items: str):
        rows, problems = M.statement_rows(section(*items), "E2.md")
        self.assertEqual(problems, [])
        return rows

    def test_framing_record(self):
        rows = self.rows(loaded(RAW, RECEIVED, ASKED))
        self.assertEqual([(r.rid, r.source, r.mark) for r in rows], [("S1#%d" % n, "E2.md", "") for n in (1, 2, 3, 4)])
        self.assertEqual([r.text for r in rows[:2]], ["작업이 흩어져 있다", "- md 는 글이 많다"])
        self.assertIn("어디까지 모을까요?", rows[2].text)
        self.assertIn("둘 다", rows[2].text)
        self.assertIn("한 자리로 모은다", rows[3].text)
        for absent in ("레포 전부", "HTML 로 만든다", "답 없음"):
            self.assertNotIn(absent, "\n".join(r.text for r in rows))

    def test_framing_words_beside_a_reading_are_kept(self):
        """풀이 줄 끝의 「사용자가 적은 말」 은 하신 말이다 — 고르지 않은 풀이여도 그 말은 남고 풀이 글은 남지 않는다."""
        asked = ASKED.replace("」 — 고름", "」 — 고름 — 사용자가 적은 말: 「좀더 보자」").replace(
            "고르지 않음", "고르지 않음 — 사용자가 적은 말: 「패널로 하자」")
        texts = [r.text for r in self.rows(loaded(RAW, RECEIVED, asked))]
        self.assertEqual(len(texts), 5)
        self.assertIn("한 자리로 모은다", texts[3])
        self.assertIn("좀더 보자", texts[3])
        self.assertIn("패널로 하자", texts[4])
        self.assertNotIn("HTML 로 만든다", "\n".join(texts))

    def test_framing_other_text_is_marked(self):
        received = RECEIVED + "\n\n### 받은 글 — 다른 세션이 넘긴 글 · 이슈 본문 · 2026-12-15\n\n넘겨받은 글"
        rows = self.rows(loaded(RAW, received, ASKED + "\n  답에 이어진 줄"))
        self.assertEqual([(r.rid, r.text) for r in rows if r.mark == M.WHO_UNKNOWN],
                         [("S1#3", "넘겨받은 글"), ("S1#6", "답에 이어진 줄")])
        self.assertEqual(len(rows), 6)

    def test_separator_inside_pasted_text(self):
        """붙여 넣은 글이 옛 기록이면 「직접 친 글」 구분 줄도 들어 있다 — 진짜 구분 줄과 글자로 가를 수 없다."""
        received = (RECEIVED + "\n\n### 받은 글 — 붙여 넣은 글 · 사용자 · 2026-12-15\n\n옛 기록이다\n\n"
                    "### 받은 글 — 직접 친 글 · 사용자 · 2026-11-01\n\n남이 옛날에 한 말\n\n"
                    "### 받은 글 — 직접 친 글 · 사용자 · 2026-12-15 · 라운드 1 의 답\n\n둘 다")
        rows = self.rows(loaded(RAW, received, ASKED))
        self.assertEqual([(r.text, r.mark) for r in rows[:5]],
                         [("작업이 흩어져 있다", ""), ("- md 는 글이 많다", ""), ("옛 기록이다", M.WHO_UNKNOWN),
                          ("남이 옛날에 한 말", M.WHO_UNKNOWN), ("둘 다", M.WHO_UNKNOWN)])
        self.assertEqual([r.mark for r in rows[5:]], ["", ""])   # 질문 전체 절은 그대로 읽는다

    def test_intent_record_one_yes_to_all(self):
        rows = self.rows(loaded("최초 요청", record([("질문%d" % n, "추천 수락") for n in (1, 2, 3)], "전부 yes")))
        self.assertEqual([(r.rid, r.mark) for r in rows], [("S1#%d" % n, "") for n in (1, 2, 3, 4)])
        self.assertEqual(rows[0].text, "스킬이 너무 크다")
        for n, row in enumerate(rows[1:], 1):
            for part in ("질문%d" % n, "추천(모델이 쓴 글): 추천%d" % n, "전부 yes"):
                self.assertIn(part, row.text)
        for absent in ("메모", "대가", "모델 짐작", "넘긴 결정"):
            self.assertNotIn(absent, "\n".join(r.text for r in rows))

    def test_intent_record_extra_words_kept(self):
        rows = self.rows(loaded("최초 요청", record([("질문1", "추천 수락"), ("질문2", "추천 수락")], "yes\n그리고 로드맵도")))
        self.assertEqual(len(rows), 1 + 2 + 2)
        self.assertEqual([r.text for r in rows[3:]], ["yes", "그리고 로드맵도"])

    def test_intent_record_own_words(self):
        """추천을 받아들이지 않은 질문이 하나라도 있으면 받은 답을 따로 싣고, 그 추천은 싣지 않는다."""
        rows = self.rows(loaded("최초 요청", record([("질문1", "직접 말함"), ("질문2", "추천 수락 · 직접 말함")], "1은 스킬만, 2는 yes")))
        self.assertEqual(len(rows), 1 + 1 + 1)
        self.assertIn("추천2", rows[1].text)
        self.assertEqual(rows[2].text, "1은 스킬만, 2는 yes")
        self.assertNotIn("추천1", "\n".join(r.text for r in rows))

    def test_intent_record_with_broken_fence(self):
        """펜스가 어긋나면 모델의 글이 원문 펜스 안으로 들어온다 — 어느 줄도 하신 말로 단정하지 않는다."""
        broken = loaded("최초 요청", record([("질문1", "추천 수락")], "yes", fence=""))
        rows, problems = M.statement_rows(section(broken, "- **S2** ☑ 선택 (R1 — 범위):\n  > 전부"), "E2.md")
        self.assertEqual({r.mark for r in rows if r.rid.startswith("S1#")}, {M.WHO_UNKNOWN})
        self.assertIn("스킬이 너무 크다", [r.text for r in rows])
        self.assertEqual(len(problems), 1)
        self.assertIn("S1", problems[0])
        self.assertEqual((rows[-1].rid, rows[-1].mark), ("S2#1", ""))

    def test_intent_record_with_repeated_section(self):
        """펜스 밖에 절 제목이 또 나오면 메모 속 글이 원문으로, 원문이 메모로 읽힌다 — 빼지 않고 모두 표시한다."""
        text = record([("질문1", "추천 수락")], "yes")
        cases = {"메모가 옛 기록을 옮김": (text + "\n## 원문\n~~~\n남의 옛 원문\n~~~", "남의 옛 원문"),
                 "답 속의 짧은 펜스": (text.replace("yes", "yes\n~~~\n## 모델의 메모\n~~~\n끝말"), "끝말"),
                 "펜스가 문답 제목을 삼킴": (text.replace("너무 크다", "너무 크다\n~~~py\nx = 1\n~~~").replace("yes", "yes\n~~~\n끝말"),
                                  "- 답: [추천 수락]")}
        for name, (broken, line) in cases.items():
            with self.subTest(name):
                rows, problems = M.statement_rows(section(loaded("최초 요청", broken)), "E2.md")
                self.assertEqual({r.mark for r in rows}, {M.WHO_UNKNOWN})
                texts = [r.text for r in rows]
                self.assertIn("스킬이 너무 크다", texts)
                self.assertIn(line, texts)
                self.assertEqual(len(problems), 1)

    def test_intent_record_without_answer_block(self):
        text = record([("질문1", "추천 수락")], "yes").replace("받은 답:\n~~~\nyes\n~~~\n", "")
        rows, problems = M.statement_rows(section(loaded("최초 요청", text)), "E2.md")
        self.assertEqual([r.mark for r in rows], ["", M.WHO_UNKNOWN])
        self.assertIn("질문1", rows[1].text)
        self.assertEqual(len(problems), 1)

    def test_shortened_is_marked(self):
        body = "  > ---\n  > type: interview-seed\n  > ---\n  >\n  > 첫 문단\n  > 둘째 문단"
        for label in ("최초 요청(원자료를 찾지 못함 — 모델이 줄인 글)", "최초 요청(Phase 0 seed 전문)",
                      "최초 요청(원자료를 그대로 싣지 못함 — 모델이 줄인 글. 원자료는 framing 기록의 원문 절과 질문 전체 절)"):
            with self.subTest(label):
                rows = self.rows("- **S1** 🗣 %s:\n%s" % (label, body))
                self.assertEqual([r.text for r in rows], ["---", "type: interview-seed", "---", "첫 문단", "둘째 문단"])
                self.assertEqual({r.mark for r in rows}, {M.MODEL_SHORTENED})

    def test_unknown_is_marked(self):
        rows = self.rows("- **S1** 🗣 최초 요청:\n  > 첫 줄\n  >\n  > 둘째 줄", "- **S2** ✎ 추론:\n  > 셋째 줄")
        self.assertEqual([(r.rid, r.text, r.mark) for r in rows],
                         [("S1#1", "첫 줄", M.WHO_UNKNOWN), ("S1#2", "둘째 줄", M.WHO_UNKNOWN), ("S2#1", "셋째 줄", M.WHO_UNKNOWN)])

    def test_later_cells(self):
        rows = self.rows("- **S1** 🗣 최초 요청:\n  > 요청", "- **S2** ☑ 선택 (R1 — 어디까지 옮길까):\n  > 전부\n  > 옮긴다",
                         "- **S3** 🗣 R2 답:\n  > 1, 2이고\n  >\n  > 3은 > 모르겠네", "- **S4** 🗣 발화:\n~~~~\n<플러그인> 은\n  > 인용한 줄\n~~~~\n  가 > 나")
        self.assertEqual([(r.rid, r.text, r.mark) for r in rows[1:]],
                         [("S2#1", "선택 (R1 — 어디까지 옮길까): 전부 옮긴다", ""), ("S3#1", "1, 2이고", ""), ("S3#2", "3은 > 모르겠네", ""),
                          ("S4#1", "<플러그인> 은", ""), ("S4#2", "> 인용한 줄", ""), ("S4#3", "가 > 나", "")])

    def test_text_before_first_item_is_reported(self):
        """어느 항목의 글인지 알 수 없어 줄로 싣지 않고 자리를 알린다. 틀이 두는 안내 두 줄은 알리지 않는다."""
        note = "> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다."
        rows, problems = M.statement_rows(section(note, "처음 한 말", "", "  > 더 한 말", "- **S1** 🗣 최초 요청:\n  > 요청"), "E2.md")
        self.assertEqual([r.text for r in rows], ["요청"])
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("5 · 7째 줄", problems[0])

    def test_text_under_refused_anchor_is_marked(self):
        """번호를 읽지 못한 항목의 글이 앞 항목의 하신 말로 붙지 않는다."""
        first, last = "- **S1** 🗣 최초 요청:\n  > 요청", "- **S4** 🗣 답:\n  > 네"
        cases = {
            "선택 뒤의 들여 쓴 앵커": ("- **S2** ☑ 선택 (범위):\n  > 전부\n - **S3** 🗣 R2 답:\n  > 아니다", "선택 (범위): 전부", "아니다"),
            "모델의 추론": ("- **S2** 🗣 답:\n  > 좋다\n* **S3** ✎ 추론:\n  > 짐작", "좋다", "짐작"),
            "태그가 든 앵커": ("- **S2** 🗣 답:\n  > 좋다\n- **S3** ✎ <b>추론</b>:\n  > 짐작", "좋다", "짐작"),
        }
        for name, (middle, kept, under) in cases.items():
            with self.subTest(name):
                rows, problems = M.statement_rows(section(first, middle, last), "E2.md")
                self.assertEqual((rows[1].rid, rows[1].text, rows[1].mark), ("S2#1", kept, ""))
                self.assertEqual([r.mark for r in rows[2:]], [M.WHO_UNKNOWN, M.WHO_UNKNOWN, ""])
                self.assertEqual((rows[3].text, rows[4].rid), (under, "S4#1"))
                self.assertEqual(len(problems), 1, problems)

    def test_refused_line_in_own_anchor_or_fence(self):
        for name, item in {"앵커 줄": "- **S2** ☑ 선택 **S3** 모델 글\n  > 전부",
                           "펜스 안": "- **S2** 🗣 발화:\n~~~~\n앞\n - **S3** ✎ 추론\n뒤\n~~~~"}.items():
            with self.subTest(name):
                rows, problems = M.statement_rows(section("- **S1** 🗣 최초 요청:\n  > 요청", item), "E2.md")
                self.assertEqual({r.mark for r in rows[1:]}, {M.WHO_UNKNOWN})
                self.assertIn(item.split("\n")[-1 if name == "앵커 줄" else -2].strip(" >"), [r.text for r in rows])
                self.assertEqual(len(problems), 1, problems)   # 닫힌 펜스를 닫히지 않았다고 알리지 않는다

    def test_unreadable_section_is_reported(self):
        cases = {
            "절이 없음": ("## 5. 위험\n\n- K1\n", 0, "절이 없다"),
            "절이 둘": (section("- **S1** 🗣 최초 요청:\n  > 요청") * 2, 0, "§6"),
            "들여 쓴 앵커": (section("- **S1** 🗣 최초 요청:\n  > 요청", " - **S2** 🗣 답:\n  > 네"), 1, "6째 줄"),
            "글이 없는 항목": (section("- **S1** 🗣 최초 요청:\n  > 요청", "- **S2** ☑ 선택 (범위):"), 1, "S2"),
            "항목이 없음": (section(""), 0, "항목이 없다"),
        }
        for name, (text, least, where) in cases.items():
            with self.subTest(name):
                rows, problems = M.statement_rows(text, "E2.md")
                self.assertGreaterEqual(len(rows), least)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(where, problems[0])

    def test_crlf_reads_the_same(self):
        for cell in (loaded(RAW, RECEIVED, ASKED), loaded("최초 요청", record([("질문1", "추천 수락")], "yes"))):
            self.assertEqual(M.statement_rows(section(cell).replace("\n", "\r\n"), "E2.md"), (self.rows(cell), []))

    def test_rows_are_one_line(self):
        rows = self.rows("- **S1** 🗣 최초 요청:\n  > 앞\u2028뒤\r")
        self.assertEqual([r.text for r in rows], ["앞 뒤"])

    def test_same_answer_two_questions(self):
        rows = []
        for n in (1, 2):
            item = replace(BASE, text="yes", question="질문%d" % n, nth=n)
            got = M.item_rows(M.item_key(item), item, "E1.said.md")
            self.assertEqual(len(got), 1)
            self.assertIn("질문%d" % n, got[0].text)
            self.assertIn("yes", got[0].text)
            rows += got
        self.assertNotEqual(rows[0].rid, rows[1].rid)

    def test_direct_item_has_row_per_line(self):
        item = replace(BASE, kind="직접", question="", text="첫 줄\r\n\n  둘째 줄\n")
        self.assertEqual(M.item_rows("U-7c1e40ab", item, "E1.said.md"),
                         [M.Row("U-7c1e40ab#1", "E1.said.md", "첫 줄"), M.Row("U-7c1e40ab#2", "E1.said.md", "둘째 줄")])

    def test_notice_has_no_rows(self):
        item = replace(BASE, kind="알림", question="", text="다른 세션이 보낸 글")
        self.assertEqual(M.item_rows(M.item_key(item), item, "E1.said.md"), [])


if __name__ == "__main__":
    unittest.main()
