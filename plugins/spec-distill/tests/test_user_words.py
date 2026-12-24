# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 파일 꼴.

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


if __name__ == "__main__":
    unittest.main()
