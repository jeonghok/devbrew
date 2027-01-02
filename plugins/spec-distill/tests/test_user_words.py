# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 파일 꼴 · 원문을 줄로 가르기 · 쓴 자리 표. user_words.py — 명령.

Run (리포 루트에서): python -m unittest plugins/spec-distill/tests/test_user_words.py
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import contextmanager, redirect_stdout
from dataclasses import replace
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import branch_tip  # noqa: E402
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import human_lines  # noqa: E402
import leader_seat as LS  # noqa: E402
import roadmap_model  # noqa: E402
import team_check  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
import test_conductor_ledger  # noqa: E402
import test_leader_seat  # noqa: E402
import user_words as U  # noqa: E402
import user_words_model as M  # noqa: E402
from conductor_branch_fixture import ALPHA, GIT_ENV, ROADMAPS, block, copy_repo, init_bare, rm, roadmap_text  # noqa: E402
from state_path import state_root  # noqa: E402

RERUN = test_conductor_ledger.PendingSeat.RERUN   # 이 명령을 다시 돌리라는 말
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
        self.assertEqual(M.append_items(text, [BASE]), text)
        cut = M.append_items(text.rstrip("\n"), [new])   # 끝 개행이 없는 파일
        self.assertEqual(M.parse_file(cut).problems, [])
        self.assertEqual(len(M.parse_file(cut).items), 2)

    def test_same_words_for_two_epics(self):
        """열쇠에는 받을 에픽이 없다 — 같은 말을 두 에픽에 남겨도 하나만 남지 않는다."""
        theirs = replace(BASE, to="E3")
        text = M.append_items(M.render_file("E1", "docs/r/roadmap.md", [BASE]), [theirs, theirs])
        got = M.parse_file(text)
        self.assertEqual((got.items, got.problems), ([(M.item_key(BASE), BASE), (M.item_key(BASE), theirs)], []))
        self.assertEqual(M.append_items(text, [theirs, BASE]), text)

    def test_unsafe_append_is_refused(self):
        """닫히지 않은 펜스 뒤에 덧붙이면 새 말이 앞 항목의 글이 된다. 머리말이 없으면 하신 말 파일이 아니다."""
        text = M.render_file("E1", "docs/r/roadmap.md", [BASE])
        for bad in (text[:-len("~~~~\n")], text[text.index("### "):], ""):
            with self.subTest(bad), self.assertRaises(M.WordsError):
                M.append_items(bad, [replace(BASE, text="새 답")])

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

    def test_intent_record_with_leading_summary(self):
        """맨 앞의 요약 하나는 모델의 글이다 — 하신 말로 싣지 않고, 나머지는 요약이 없는 기록과 똑같이 읽는다."""
        old = record([("질문1", "추천 수락"), ("질문2", "직접 말함")], "1은 yes\n2는 스킬만")
        summary = "## 요약\n이 절은 모델이 쓴 것이고 사용자의 말이 아니다.\n- 할 일: 스킬 줄이기\n- 끝나는 조건: 절반\n\n"
        new = old.replace("## 원문", summary + "## 원문")
        self.assertEqual(self.rows(loaded("최초 요청", new)), self.rows(loaded("최초 요청", old)))

    def test_intent_record_with_misplaced_summary(self):
        """요약이 둘이거나 뒤에 있으면 어느 절이 모델의 글인지 믿을 수 없다 — 모두 표시한다."""
        text = record([("질문1", "추천 수락")], "yes")
        summary = "## 요약\n- 할 일: 스킬 줄이기\n\n"
        cases = {"둘": text.replace("## 원문", summary * 2 + "## 원문"), "원문 뒤": text.replace("## 문답", summary + "## 문답"),
                 "맨 뒤": text + "\n\n" + summary}
        for name, broken in cases.items():
            with self.subTest(name):
                rows, problems = M.statement_rows(section(loaded("최초 요청", broken)), "E2.md")
                self.assertEqual({r.mark for r in rows}, {M.WHO_UNKNOWN})
                self.assertIn("스킬이 너무 크다", [r.text for r in rows])
                self.assertEqual(len(problems), 1)
                self.assertIn("## 요약", problems[0])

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

    def test_direct_answer_shows_its_question(self):
        """「그래」 만으로는 뜻을 알 수 없다 — 첫 줄에 질문이 함께 있고, 줄 번호는 그대로다."""
        item = replace(BASE, kind="직접", question="화면을 둘로 나눌까", text="그래\n색은 빼고")
        self.assertEqual([(row.rid, row.text) for row in M.item_rows("U-7c1e40ab", item, "E1.said.md")],
                         [("U-7c1e40ab#1", "질문: 「화면을 둘로 나눌까」 · 답: 그래"), ("U-7c1e40ab#2", "색은 빼고")])

    def test_notice_has_no_rows(self):
        item = replace(BASE, kind="알림", question="", text="다른 세션이 보낸 글")
        self.assertEqual(M.item_rows(M.item_key(item), item, "E1.said.md"), [])


def only6(*items: str) -> str:
    """사본에 옮겨지는 §6 — 앞뒤의 다른 절은 없다."""
    return "\n".join(("## 6. 사용자 원문", "") + items)


def copy_of(*wanted, data: bytes = b"") -> bytes:
    """원자료 사본 — (출처, 라벨, 글)을 차례로 옮긴다."""
    for source, label, text in wanted:
        lines = [line.encode("utf-8") + b"\n" for line in text.split("\n")]
        data = team_files.extend_original(data, [(source, "a" * 40, label, 1, lines, "")])[0]
    return data


SEED, SOURCE, AUDIT = "docs/t-seed.audit.md", "docs/t.md", "docs/t.audit.md"
FRAMED = [(SEED, "원문", RECEIVED), (SEED, "질문 전체", ASKED)]


class Original(unittest.TestCase):
    """새 형식의 원자료 사본 — 덧붙이기만 하는 파일이라 옛 판이 남아 있다."""

    def rows(self, data: bytes) -> dict:
        rows, problems = M.original_rows(data, "original.md")
        self.assertEqual(problems, [])
        self.assertEqual(len({row.rid for row in rows}), len(rows))
        return {row.rid: row.text for row in rows}

    def test_current_sections_are_what_extend_original_compares(self):
        """지금 판을 다시 옮기면 사본이 그대로고, 옛 판을 다시 옮기면 늘어난다."""
        one, two, more = only6("- **S2** 🗣 말:\n  > 하나"), only6("- **S2** 🗣 말:\n  > 둘"), "- **S3** 🗣 말:\n  > 셋"
        steps = [(SOURCE, "사용자 원문", one), (AUDIT, "사용자 원문", one), (SOURCE, "사용자 원문", two), (SOURCE, "사용자 원문", two + "\n" + more)]
        data = copy_of(*FRAMED, *steps)
        self.assertEqual(len(team_files.parse_original(data)), 6)
        now = {}
        for s in M.current_original(data):
            now[(s.source, s.label)] = now.get((s.source, s.label), "") + s.body.decode("utf-8")
        self.assertEqual(sorted(now), sorted([(SEED, "원문"), (SEED, "질문 전체"), (SOURCE, "사용자 원문"), (AUDIT, "사용자 원문")]))
        for (source, label), text in now.items():
            self.assertEqual(copy_of((source, label, text[:-1]), data=data), data)
        self.assertNotEqual(copy_of((SOURCE, "사용자 원문", one), data=data), data)
        self.assertEqual([self.rows(copy_of(*steps[:n]))["S2#1"] for n in (1, 3)], ["하나", "둘"])

    def test_grown_section_is_read_whole(self):
        old = only6("- **S1** 🗣 말:\n  > 하나")
        data = copy_of((SOURCE, "사용자 원문", old), (SOURCE, "사용자 원문", old + "\n  > 이어진 글\n- **S2** 🗣 말:\n  > 둘"))
        self.assertEqual(self.rows(data), {"S1#1": "하나", "S1#2": "이어진 글", "S2#1": "둘"})

    def test_same_words_are_one_row(self):
        """S1 은 framing 기록을 실은 것이고, 감사 기록은 결과물의 항목을 다시 싣는다. S1 이 줄인 글이면 둘 다 싣는다."""
        raw = ["작업이 흩어져 있다", "- md 는 글이 많다", "질문: 「어디까지 모을까요?」 · 답(라벨): 둘 다",
               "내가 읽은 것: 「한 자리로 모은다」 — 고름"]
        want = dict({"S1#%d" % n: text for n, text in enumerate(raw, 1)}, **{"S2#1": "둘"})
        two = "- **S2** 🗣 말:\n  > 둘"
        data = copy_of(*FRAMED, (SOURCE, "사용자 원문", only6(loaded(RAW, RECEIVED, ASKED) + "\n" + two)), (AUDIT, "사용자 원문", only6(two)))
        self.assertEqual(self.rows(data), want)
        data = copy_of(*FRAMED, (SOURCE, "사용자 원문", only6("- **S1** 🗣 요청:\n  > 짧은 글\n" + two)))
        self.assertEqual(self.rows(data), dict(want, **{"S1#5": "짧은 글"}))

    def test_same_number_from_two_sources(self):
        """감사 기록의 항목이 결과물의 같은 번호와 글이 다르면, 사라지거나 앞의 줄 번호를 쓰지 않고 그 뒤를 잇는다."""
        data = copy_of((SOURCE, "사용자 원문", only6("- **S2** 🗣 말:\n  > 네\n  > 하나", "- **S3** 🗣 말:\n  > 셋")),
                       (AUDIT, "사용자 원문", only6("- **S2** 🗣 말:\n  > 네\n  > 둘", "- **S3** 🗣 말:\n  > 셋")))
        self.assertEqual(self.rows(data), {"S2#1": "네", "S2#2": "하나", "S3#1": "셋", "S2#3": "네", "S2#4": "둘"})
        sources = {row.rid: row.source for row in M.original_rows(data, "original.md")[0]}
        self.assertIn("t.audit.md", sources["S2#3"])
        self.assertNotIn("t.audit.md", sources["S2#1"])

    def test_what_cannot_be_read(self):
        good = copy_of((SOURCE, "사용자 원문", only6("- **S1** 🗣 말:\n  > 하나")), (AUDIT, "사용자 원문", "## 6. 사용자 원문\n\n번호 없는 글"))
        rows, problems = M.original_rows(good, "original.md")
        self.assertEqual(([row.text for row in rows], {source for source, _why in problems}), (["하나"], {AUDIT}))
        for data in (b"", b"\xff\n", "주인 없는 줄\n".encode("utf-8") + good, good[:-1]):
            with self.subTest(data[:20]):
                rows, problems = M.original_rows(data, "original.md")
                self.assertEqual((rows, len(problems)), ([], 1))
        self.assertEqual(len(M.original_rows(copy_of((SEED, "원문", "## 1. 원문\n")), "original.md")[1]), 1)


class Table(unittest.TestCase):
    ROWS = [M.Row("S1#1", "E1.md §6", "가 | 나 \\| 다"), M.Row("S1#2", "E1.md §6", "나", M.WHO_UNKNOWN),
            M.Row("U-7c1e40ab#1", "쌓인 기록 · E1.said.md(기본 브랜치)", "라\n마")]

    def text(self, *entries, unread=(), reference=()):
        return M.render_table("E1", "plan/rm/roadmap.md", list(entries), list(reference), list(unread))

    def test_round_trip(self):
        entries = [M.Entry(self.ROWS[0], "반영", "§3 | 표"), M.Entry(self.ROWS[1]), M.Entry(self.ROWS[2], "물을 것", "무엇을")]
        unread = [("E3.said.md(feature/e3)", "UTF-8 글이 아니다", "두 줄을 읽었다"), ("쌓인 기록", "까닭 — 둘", "")]
        got = M.parse_table(self.text(*entries, unread=unread, reference=["- 참고 줄"]))
        self.assertEqual(got, M.ParsedTable(entries, unread, []))

    def test_every_line_is_accounted_for(self):
        """지휘자가 적은 것을 `list` 가 말없이 버리지 않게, 읽지 못한 줄은 번호와 함께 낸다."""
        good = self.text(*map(M.Entry, self.ROWS), unread=[("자리", "까닭", "")])
        self.assertEqual(M.parse_table(good).problems, [])
        n = 1 + good.split("\n").index("| S1#2 | E1.md §6 (%s) | 나 |  |  |" % M.WHO_UNKNOWN)
        for was, now in (("| 나 |  |  |", "| 나 |  |"), ("| 나 |  |  |", "| 나 |  | §1 | 표 |"), ("| S1#2 |", "| S1 |"),
                         ("| 나 |  |  |", "| 나 |  |  "), ("| S1#2 |", "메모 | S1#2 |"), ("| S1#2 |", "| S1#1 |")):
            with self.subTest(now):
                problems = M.parse_table(good.replace(was, now)).problems
                self.assertEqual([p.split("줄")[0] for p in problems], [str(n)])
        self.assertEqual(len(M.parse_table(good.replace("- 자리 — 까닭", "- 자리")).problems), 1)
        self.assertTrue(M.parse_table("").problems)

    def test_changed_text_does_not_inherit(self):
        old = M.ParsedTable([M.Entry(self.ROWS[0], "반영", "§3"), M.Entry(self.ROWS[2], "무관", "이유")], [], [])
        moved = self.ROWS[2]._replace(source="E1.said.md(기본 브랜치)")
        rows = [self.ROWS[0]._replace(text="다른 글"), moved]
        self.assertEqual(M.merge_table(old, rows), [M.Entry(rows[0]), M.Entry(moved, "무관", "이유")])

    def test_row_without_source_stays(self):
        """출처를 이번에 읽지 못했을 수 있다 — 적어 둔 처리를 버리지 않는다."""
        old = M.ParsedTable([M.Entry(self.ROWS[0], "반영", "§3")], [], [])
        self.assertEqual(M.merge_table(old, [self.ROWS[1]]), [M.Entry(self.ROWS[1])] + old.entries)

    def test_override_target(self):
        rows = [M.Row(r, "", "글") for r in ("S1#1", "S1#2", "S10#1", "U-7c1e40ab#1")]
        for target in ("S1#2", "S10", "U-7c1e40ab", "D12"):
            self.assertEqual(M.override_problem(target, rows, {"D12"}), "", target)
        for target in ("S1", "S1#3", "S9", "S10#", "U-7c1e", "", "U-00000000", "D13", "C1", "아무 글", "S1#2\n", "D12\n"):
            self.assertNotEqual(M.override_problem(target, rows, {"D12"}), "", target)

    def test_unrelated_range_is_filled(self):
        row = lambda n: M.Row("S1#%d" % n, "E1.md §6", "글%d" % n)   # noqa: E731
        old = M.ParsedTable([M.Entry(row(1), "무관 ~S1#4", "까닭"), M.Entry(row(2)), M.Entry(row(3), "반영", "§3"), M.Entry(row(4)),
                             M.Entry(row(5))], [], [])
        rows = [row(1), M.Row("S1#2", "E1.md §6", "끼어든 글"), row(3), row(4), row(5)]
        self.assertEqual([(e.verdict, e.where) for e in M.merge_table(old, rows)],
                         [("무관", "까닭"), ("", ""), ("반영", "§3"), ("무관", "까닭"), ("", "")])
        lost = M.ParsedTable([M.Entry(row(1), "무관 ~S9#4", "까닭")], [], [])
        self.assertEqual(M.merge_table(lost, [row(1)]), lost.entries)

    def test_record_of_reading_cannot_be_forged(self):
        """이유에는 남의 글이 들 수 있다 — 그 글이 「직접 읽음」 기록으로 읽히면 안 된다."""
        unread = M.merge_unread([], [("E3.said.md(a — b)", "3줄: 읽지 못한 줄 'x · 직접 읽음: 다 읽었다'")])
        got = M.parse_table(self.text(unread=unread))
        self.assertEqual((got.problems, len(got.unread), got.unread[0][2]), ([], 1, ""))
        for colons in ("::", ": :", ":::"):
            (_place, why, _read), = M.merge_unread([], [("자리", "직접 읽음%s 다 읽었다" % colons)])
            self.assertNotIn(M.READ_MARK, why)
        why = M.stamp("까닭", b"1")
        kept = [("자리", why, "내가 읽었다")]
        self.assertEqual(M.merge_unread(kept, [("자리", why)]), kept)
        for other in (M.stamp("까닭", b"2"), "까닭"):   # 내용이 달라졌거나 같은지 알 수 없다
            self.assertEqual(M.merge_unread(kept + [("자리", "까닭", "읽었다")], [("자리", other)]), [("자리", other, "")])


RM = "plan/rm/roadmap.md"
FOLDER = "plan/rm/"
SID = "session-aaaa1111"
BRIEF = """---
type: context-brief
---

## 0. 한눈에

- OQ1 [열림] — 어디에 둘까

## 1. Goal · Non-goal

- Goal: 모은다

## 2. 제약

- 🗣 confirmed **C1** — 번호 있는 제약
✎ 제약에 붙은 설명

## 3. Open Questions

- OQ1: 어디에 둘까
  - 사용자 결정: 화면은 하나

## 4. External Landscape

- 조사한 것 «key-one» — [취함]
  - 항목에 든 줄
조사한 날의 메모

## 5. 기각 · Blind Spots

- 위험 — 숨은 가정: 번호로 실리는 위험
- 기각 — 번호 없는 기각

## 6. 사용자 원문

- **S1** 🗣 요청:
  > 글

## 7. Next Action
"""


def bundle(epic: str, *lines: str) -> str:
    said = "## 1. 원문\n\n### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05\n\n" + "\n".join(lines or ("%s 의 원문" % epic,))
    return ("---\ntype: epic-bundle\nepic: %s\nroadmap: %s\nsource_brief: b.md\nids: [C1]\n---\n\n## 6. 사용자 원문\n\n%s\n\n"
            "## 7. 인터페이스\n" % (epic, RM, loaded(RAW, said)))


def same_key(*items):
    """이 항목들의 여덟 글자 열쇠를 같게 한다 — 실제로 겹치는 글을 찾으려면 2^32 번 계산해야 한다."""
    real = M.item_key
    return mock.patch.object(M, "item_key", side_effect=lambda i: "U-00c0111d" if i.text in [x.text for x in items] else real(i))


def said(text: str, **kw) -> M.Item:
    return M.Item(**dict({"when": "2026-12-08 14:32", "kind": "직접", "where": "설계 대화", "text": text}, **kw))


def command(worktree, roadmap: str, status, cmd: str, epic: str, *args) -> tuple:
    """`user_words.py` 를 부른다 → (종료 코드, 출력). `status` 는 상태 계산을 대신한다. 에픽을 받지 않는 명령이면 `epic` 은 빈 글이다."""
    with mock.patch.object(L, "_status", side_effect=status), redirect_stdout(io.StringIO()) as out:
        rc = U.main([cmd, "--roadmap", roadmap, *(["--epic", epic] if epic else []), "--worktree", str(worktree), *args])
    return rc, out.getvalue()


def tearDownModule():
    """견본을 지운다. python 3.9 는 이 함수가 없는 모듈의 `addModuleCleanup` 을 부르지 않는다."""
    if Repo._tpl is not None:
        shutil.rmtree(str(Repo._tpl), True)
        Repo._tpl = None


class Repo(unittest.TestCase):
    """원격(bare, 기본 브랜치 trunk)과 클론 하나. 견본은 클래스 묶음에 한 번 짓고 케이스마다 사본을 받는다.

    로드맵은 어느 케이스도 바꾸지 않아, 상태 계산도 견본에서 한 번 한 것을 나눠 쓴다(`run_list(status=True)` 만 진짜로 돌린다)."""
    _tpl = _report = None

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        if Repo._tpl is None:
            Repo._tpl = Path(tempfile.mkdtemp())
            init_bare(Repo._tpl / "o.git")
            w = Repo._tpl / "w"
            cls.git(Repo._tpl, "clone", "-q", str(Repo._tpl / "o.git"), str(w))
            for key, value in (("user.name", "t"), ("user.email", "t@example.invalid"), ("commit.gpgsign", "false")):
                cls.git(w, "config", key, value)
            cls.git(w, "checkout", "-q", "-B", "trunk")
            blocks = "".join(block(e, "이름", "feature/" + e.lower()) for e in ("E1", "E3", "E11"))
            files = {RM: roadmap_text("견본", blocks), "b.md": BRIEF}
            files.update((FOLDER + e + ".md", bundle(e)) for e in ("E1", "E3", "E11"))
            cls.commit(w, files)
            cls.git(w, "push", "-q", "origin", "trunk")
            cls.git(w, "remote", "set-head", "origin", "--auto")
            with mock.patch.dict(os.environ, GIT_ENV):
                Repo._report = json.dumps(L._status(w, RM))

    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.t = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, str(self.t), True)
        copy_repo(Repo._tpl, self.t)
        self.w = self.t / "w"

    @staticmethod
    def git(cwd, *args) -> str:
        return subprocess.run(["git", *args], cwd=str(cwd), env=dict(os.environ, **GIT_ENV), capture_output=True,
                              encoding="utf-8", check=True).stdout.strip()

    @staticmethod
    def put(base: Path, rel: str, text) -> Path:
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
        return path

    @classmethod
    def commit(cls, base: Path, files: dict) -> None:
        for rel, text in files.items():
            cls.put(base, rel, text)
        cls.git(base, "add", "--", *files)
        cls.git(base, "commit", "-qm", "files")

    def publish(self, branch: str, files: dict) -> None:
        """다른 클론에서 커밋해 올린다 — self.w 에는 받아 오기 전까지 없다."""
        other = self.t / ("c%d" % len(list(self.t.iterdir())))
        self.git(self.t, "clone", "-q", str(self.t / "o.git"), str(other))
        self.git(other, "config", "user.name", "o")
        self.git(other, "config", "user.email", "o@example.invalid")
        self.git(other, "checkout", "-q", "-B", branch)
        self.commit(other, files)
        self.git(other, "push", "-q", "origin", branch)

    def worktree(self, name: str) -> Path:
        self.git(self.w, "worktree", "add", "-q", "-b", "side/" + name, str(self.t / name))
        return self.t / name

    @staticmethod
    def file(epic: str, *items, **kw) -> dict:
        return {FOLDER + epic + ".said.md": M.render_file(epic, RM, list(items), **kw)}

    def snapshot(self) -> dict:
        return {str(p): p.read_bytes() for p in self.w.rglob("*") if p.is_file() and ".git" not in p.relative_to(self.w).parts}

    def mine(self, *items) -> None:
        """이 컴퓨터에서 쌓은 말로 적는다(`add` 가 하는 일)."""
        U.remember(self.w, RM, items)

    def ledger(self, cmd: str, *args) -> str:
        with redirect_stdout(io.StringIO()) as out:
            session = [] if cmd == "pending" else ["--session", SID]
            rc = L.main(["--root", str(self.w), cmd, "--roadmap", RM, *session, *args])
        self.assertEqual(rc, 0, out.getvalue())
        return out.getvalue()

    def pend(self, epic: str, item: M.Item) -> None:
        self.ledger("claim")
        self.ledger("add", "--section", "쌓인 기록", "--cells", " · ".join((epic, M.SECTION, M.to_cell(item))))

    def call(self, cmd: str, epic: str, rc: int, *args, status: bool = False) -> str:
        real = L._status
        got, out = command(self.w, RM, lambda *a: real(*a) if status else json.loads(self._report), cmd, epic, *args)
        self.assertEqual(got, rc, out)
        return out

    def run_list(self, epic: str = "E1", rc: int = 0, status: bool = False) -> str:
        return self.call("list", epic, rc, status=status)

    def path(self, epic: str = "E1") -> Path:
        return self.w / FOLDER / (epic + ".said-table.md")

    def table(self, epic: str = "E1") -> M.ParsedTable:
        got = M.parse_table(self.path(epic).read_bytes().decode("utf-8"))
        self.assertEqual(got.problems, [])
        return got

    def rows(self, epic: str = "E1") -> dict:
        return {e.row.rid: e for e in self.table(epic).entries}

    def fill(self, **verdicts) -> None:
        """표에 처리를 적는다 — 열쇠의 `_` 는 `#` 이다."""
        text = self.path().read_text(encoding="utf-8")
        for rid, (verdict, where) in verdicts.items():
            line = next(l for l in text.split("\n") if l.startswith("| %s |" % rid.replace("_", "#")))
            text = text.replace(line, line[:-len("|  |  |")] + "| %s | %s |" % (verdict, where))
        self.path().write_text(text, encoding="utf-8")

    def reference(self, epic: str = "E1") -> str:
        return self.path(epic).read_text(encoding="utf-8").partition("\n## 참고\n")[2]


def rid(item: M.Item, n: int = 1) -> str:
    return "%s#%d" % (M.item_key(item), n)


class ListLegacy(Repo):
    def test_four_sources_one_row_each(self):
        own, merged, pending, branch, dirty = (said(t) for t in ("작업 트리", "기본 브랜치", "쌓임", "가지", "커밋 전"))
        self.put(self.w, *next(iter(self.file("E1", own).items())))
        self.publish("trunk", self.file("E1", merged))
        self.pend("E1", pending)
        self.publish("feature/e3", self.file("E3", replace(branch, to="E1"), said("E3 의 말")))
        self.put(self.worktree("side"), *next(iter(self.file("E3", replace(dirty, to="E1")).items())))
        self.mine(own, pending, branch, dirty)
        out = self.run_list(status=True)
        rows = self.rows()
        self.assertEqual(sorted(rows), sorted(["S1#1"] + [rid(i) for i in (own, merged, pending, branch, dirty)]))
        self.assertEqual(rows["S1#1"].row.text, "E1 의 원문")
        self.assertIn(str(self.path()), out)
        self.assertNotIn(str(self.t), self.path().read_text(encoding="utf-8"))   # 커밋하는 파일이다

    def test_same_item_in_two_places_is_one_row(self):
        item = said("한 번 한 말")
        self.pend("E1", item)
        self.publish("trunk", self.file("E1", item))
        self.run_list()
        rows = self.rows()
        self.assertEqual(sorted(rows), sorted(["S1#1", rid(item)]))
        for place in ("쌓인 기록", "E1.said.md"):
            self.assertIn(place, rows[rid(item)].row.source)

    def test_rerun_keeps_verdicts(self):
        self.run_list()
        self.fill(S1_1=("반영", "§3"))
        self.run_list()
        before = self.path().read_bytes()
        self.run_list()
        self.assertEqual(self.path().read_bytes(), before)
        item = said("뒤에 온 말")
        self.pend("E1", item)
        self.mine(item)
        self.run_list()
        self.assertEqual({k: (e.verdict, e.where) for k, e in self.rows().items()}, {"S1#1": ("반영", "§3"), rid(item): ("", "")})

    def test_changed_statement_is_new_row(self):
        item = said("바꾼 말", overrides=("S1#1",))
        self.pend("E1", item)
        self.mine(item)
        self.run_list()
        self.assertEqual(self.rows()["S1#1"].verdict, "바뀜")
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "새 판의 원문"))
        for _ in range(2):   # 다시 돌려도 달라진 글을 옛 뒤집음으로 닫지 않는다
            out = self.run_list()
            self.assertEqual(self.rows()["S1#1"][1:], ("", ""))
            self.assertIn(M.item_key(item), out)
        later = said("글이 바뀐 줄 모르고 한 말", overrides=("S1#1",))
        self.pend("E1", later)
        self.mine(later)
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "또 새 판의 원문"))
        self.run_list()
        self.assertEqual(self.rows()["S1#1"][1:], ("", ""))

    def test_override_marks_only_that_line(self):
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "첫째", "둘째"))
        self.run_list()
        self.fill(S1_2=("반영", "§3"))
        line, decided = said("둘째를 바꾼다", overrides=("S1#2",)), said("확정을 바꾼다", overrides=("D12",))
        for item in (line, decided):
            self.pend("E1", item)
        self.mine(line, decided)
        self.run_list()
        rows = self.rows()
        self.assertEqual(rows["S1#2"][1:], ("바뀜", rid(line)))
        self.assertEqual(rows["S1#1"][1:], ("", ""))
        self.assertIn("바꾼 확정: D12", rows[rid(decided)].row.text)
        self.assertNotIn("바꾼 확정", rows[rid(line)].row.text)
        text = self.path().read_text(encoding="utf-8")
        self.path().write_text(text.replace("| 바뀜 | %s |" % rid(line), "| 반영 | §4 |"), encoding="utf-8")
        self.run_list()   # 지휘자가 고친 처리는 덮지 않는다
        self.assertEqual(self.rows()["S1#2"][1:], ("반영", "§4"))

    def test_same_words_for_two_epics(self):
        """한 파일에 두 에픽 몫으로 든 말 — 에픽마다 한 줄이고, 쌓인 기록에 또 있어도 늘지 않는다."""
        item = said("둘 다에 관한 말")
        self.put(self.w, *next(iter(self.file("E1", item, replace(item, to="E3")).items())))
        self.pend("E3", item)
        self.mine(item)
        for epic in ("E1", "E3"):
            self.run_list(epic)
            self.assertEqual(sorted(self.rows(epic)), sorted(["S1#1", rid(item)]))

    def test_epic_names_do_not_mix(self):
        theirs = [said("E11 의 말"), said("E11 의 파일에 든 말"), said("E11 로 보낸 말")]
        self.pend("E11", theirs[0])
        self.put(self.w, *next(iter(self.file("E11", theirs[1]).items())))
        self.put(self.w, *next(iter(self.file("E3", replace(theirs[2], to="E11")).items())))
        self.mine(*theirs)
        self.run_list()
        self.assertEqual(sorted(self.rows()), ["S1#1"])
        self.run_list("E11")
        self.assertEqual(sorted(self.rows("E11")), sorted(["S1#1"] + [rid(i) for i in theirs]))

    def test_table_cells_round_trip(self):
        item = said("a | b \\| c\n둘째 | 줄")
        choice = said("x | y\n이어진 답", kind="고름", question="무엇 | 무엇")
        for i in (item, choice):
            self.pend("E1", i)
        self.mine(item, choice)
        self.run_list()
        rows = self.rows()
        self.assertEqual([rows[rid(item, n)].row.text for n in (1, 2)], ["a | b \\| c", "둘째 | 줄"])
        self.assertIn("x | y 이어진 답", rows[rid(choice)].row.text)
        self.fill(**{rid(item).replace("#", "_"): ("반영", "§3")})
        self.run_list()
        self.assertEqual(self.rows()[rid(item)].verdict, "반영")

    def test_broken_table_is_left_alone(self):
        self.run_list()
        lines = self.path().read_text(encoding="utf-8").split("\n")
        n = next(i for i, l in enumerate(lines) if l.startswith("| S1#1 |"))
        lines[n] = "| S1#1 | E1.md §6 | 적어 둔 처리 | 반영 |"
        self.path().write_text("\n".join(lines), encoding="utf-8")
        before = self.path().read_bytes()
        self.assertIn("%d줄" % (n + 1), self.run_list(rc=3))
        self.assertEqual(self.path().read_bytes(), before)
        self.path().write_bytes(b"\xff\xfe")
        self.run_list(rc=3)
        self.assertEqual(self.path().read_bytes(), b"\xff\xfe")

    def test_epic_without_a_bundle(self):
        """`묶음: 없음` 은 로드맵이 정한 정상 상태다 — 묶음 칸을 읽지 못한 것과 가른다."""
        none = (block("E1", "이름", "feature/e1").replace("- 묶음: E1.md\n", "- 묶음: 없음\n").rstrip("\n")
                + "\n- spec: docs/e1-design.md\n- 발화: S1\n- 항목: C1\n\n")
        for text, rc in ((none, 0), (none.replace("- 묶음: 없음\n", ""), 3)):
            with self.subTest(rc=rc):
                self.commit(self.w, {RM: roadmap_text("견본", text)})
                self.git(self.w, "push", "-q", "origin", "HEAD:trunk")
                out = self.run_list(rc=rc, status=True)
                self.assertEqual("읽지 못한 출처:" in out, rc == 3, out)
                self.assertEqual("`묶음: 없음`" in out, rc == 0, out)

    def test_unread_source(self):
        self.put(self.w, FOLDER + "E1.said.md", b"\xff\xfe")
        self.assertIn("E1.said.md", self.run_list(rc=3))
        (place, why, read), = self.table().unread
        self.assertIn("E1.said.md", place)
        self.assertIn("UTF-8", why)
        self.assertEqual(read, "")
        text = self.path().read_text(encoding="utf-8")
        self.path().write_text(text.replace(why, why + " · 직접 읽음: 새 말 없음"), encoding="utf-8")
        self.run_list(rc=3)
        self.assertEqual(self.table().unread, [(place, why, "새 말 없음")])
        self.put(self.w, FOLDER + "E1.said.md", b"\xff\xfe \xec\x83\x88 \xeb\xa7\x90")   # 그 뒤에 더해진 말은 아무도 읽지 않았다
        self.assertNotIn("새 말 없음", self.run_list(rc=3))
        self.assertEqual([(p, read) for p, _w, read in self.table().unread], [(place, "")])

    def test_unread_record_of_a_link(self):
        """글을 읽을 수 없는 자리도, 그 뒤에 바뀌면 「직접 읽음」 이 이어지지 않는다."""
        target = self.put(self.t, "target.md", "하나")
        (self.w / FOLDER / "E1.said.md").symlink_to(target)
        self.run_list(rc=3)
        (place, why, _read), = self.table().unread
        text = self.path().read_text(encoding="utf-8")
        self.path().write_text(text.replace(why, why + " · 직접 읽음: 읽었다"), encoding="utf-8")
        self.run_list(rc=3)
        self.assertEqual(self.table().unread, [(place, why, "읽었다")])
        target.write_text("하나 둘", encoding="utf-8")
        self.run_list(rc=3)
        self.assertEqual([read for _p, _w, read in self.table().unread], [""])

    def test_every_unread_version_is_listed(self):
        """까닭이 같아도 내용이 다르면 다른 파일이다."""
        good, broken = self.file("E3", said("공통"))[FOLDER + "E3.said.md"], "\n### U-7c1e40ab · 2026-12-08 14:32 · 직접 · x\n~~~~\n"
        for name, data in (("a", b"\xff one"), ("b", b"\xff two"), ("c", good + broken + "하나"), ("d", good + broken + "둘"),
                           ("same", b"\xff one")):
            self.put(self.worktree(name), FOLDER + "E3.said.md", data)
        self.run_list(rc=3)
        self.assertEqual([p for p, _w, _r in self.table().unread], ["E3.said.md(작업 폴더 side/%s)" % n for n in "abcd"])

    def test_unreadable_words_keep_their_verdicts(self):
        """묶음을 읽지 못한 번에 적어 둔 처리가 사라지지 않는다."""
        self.run_list()
        self.fill(S1_1=("반영", "§3"))
        self.put(self.w, FOLDER + "E1.md", bundle("E1").replace("## 6. 사용자 원문", "## 6. 사용자 원문\n\n## 6. 사용자 원문"))
        self.assertIn("E1.md", self.run_list(rc=3))
        self.assertEqual(self.rows()["S1#1"][1:], ("반영", "§3"))

    def test_trust_is_by_content(self):
        """여덟 글자 열쇠가 같은 다른 글은 확인된 말이 아니다 — 확인된 쪽의 줄과 처리도 건드리지 못한다."""
        mine, forged = said("한 말"), said("열쇠만 같은 글")
        with same_key(mine, forged):
            self.pend("E1", forged)
            self.mine(mine)
            self.run_list()
            self.assertEqual(sorted(self.rows()), ["S1#1"])
            self.assertIn("열쇠만 같은 글", self.reference())
            for trust in ("목록", "기본 브랜치"):
                with self.subTest(trust):
                    if trust == "목록":
                        self.put(self.w, *next(iter(self.file("E1", mine).items())))
                    else:
                        (L.mpath(self.w, RM).parent / "said-keys.txt").unlink()
                        (self.w / FOLDER / "E1.said.md").unlink()
                        self.publish("trunk", self.file("E1", mine))
                    self.path().unlink()
                    self.run_list(rc=3)
                    self.fill(**{rid(mine).replace("#", "_"): ("반영", "§3")})
                    self.run_list(rc=3)
                    row = self.rows()[rid(mine)]
                    self.assertEqual((row.row.text, row.verdict), ("한 말", "반영"))
                    self.assertIn("열쇠만 같은 글", self.reference())

    def test_trust_list_lines(self):
        """줄 하나가 항목 내용의 SHA-256 전체다. 짧거나 꼴이 다른 줄은 아무것도 믿게 하지 않는다."""
        payload = BASE_CELL.partition(" ")[2]
        full = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        self.mine(BASE)
        self.assertEqual(U.known_keys(self.w, RM), {full})
        keys = L.mpath(self.w, RM).parent / "said-keys.txt"
        self.assertEqual(keys.read_text(encoding="utf-8").split(), [full])
        keys.write_text("\n".join([BASE_KEY, "U-" + BASE_KEY, full[:63], full + "0", "U-" + full, "g" * 64, full + " 덧붙은 글",
                                   "앞의 글 " + full, full + "\u2028" + full]) + "\n", encoding="utf-8")
        self.assertEqual(U.known_keys(self.w, RM), set())

    def test_line_ends_survive(self):
        """글 안의 `\\r\\n` 이 `\\n` 으로 바뀌면 열쇠가 어긋난다 — 파일에서도 git 에서도."""
        disk, tree = said("첫\r\n둘"), said("셋\r\n넷")
        self.put(self.w, *next(iter(self.file("E1", disk).items())))
        self.publish("trunk", self.file("E1", tree))
        self.mine(disk)
        self.run_list()
        self.assertEqual(sorted(self.rows()), sorted(["S1#1"] + [rid(i, n) for i in (disk, tree) for n in (1, 2)]))

    def test_altered_item_is_reported(self):
        item, other = said("처음 글"), said("다른 글")
        self.mine(item)
        good = self.file("E1", item)[FOLDER + "E1.said.md"]
        self.put(self.w, FOLDER + "E1.said.md", good.replace("처음 글", "바꾼 글"))
        self.assertIn(M.item_key(item), self.run_list(rc=3))
        self.assertEqual(sorted(self.rows()), ["S1#1"])
        self.assertIn("바꾼 글", self.reference())
        forged = M.to_cell(other).replace(M.item_key(other), M.item_key(item))
        self.put(self.w, FOLDER + "E1.said.md", good)
        with mock.patch.object(M, "to_cell", return_value=forged):
            self.pend("E1", other)
        self.run_list(rc=3)
        self.assertEqual({k: e.row.text for k, e in self.rows().items()}, {"S1#1": "E1 의 원문", rid(item): "처음 글"})
        self.assertIn(M.item_key(item), " ".join(why for _p, why, _r in self.table().unread))

    def test_unreadable_ledger_and_keys(self):
        item = said("쌓인 말")
        self.pend("E1", item)
        self.mine(item)
        keys = cs.machine_dir(state_root(str(self.w)), RM) / "said-keys.txt"
        good = keys.read_bytes()
        keys.write_bytes(b"\xff")
        self.run_list(rc=3)
        self.assertEqual(sorted(self.rows()), ["S1#1"])
        keys.write_bytes(good)
        L.mpath(self.w, RM).unlink()
        L.mpath(self.w, RM).mkdir()
        out = self.run_list(rc=3)
        self.assertIn("쌓인 기록", out)
        self.assertNotIn(str(self.t), self.path().read_text(encoding="utf-8"))

    def test_unconfirmed_row_leaves_the_table(self):
        """표에 있던 말도 확인되지 않으면 `## 참고` 로 간다 — 적은 처리는 거기 남았다가 확인되면 함께 돌아온다."""
        done, blank = said("처리를 적은 말"), said("처리가 빈 말")
        self.publish("feature/e1", self.file("E1", done, blank))
        self.mine(done, blank)
        self.run_list()
        self.fill(**{rid(done).replace("#", "_"): ("반영", "§3 \\| 표")})
        keys = L.mpath(self.w, RM).parent / "said-keys.txt"
        keys.unlink()
        for _ in range(2):
            out = self.run_list()
            self.assertEqual(sorted(self.rows()), ["S1#1"])
            self.assertEqual(sorted((e.row.rid, *e[1:]) for e in self.table().held),
                             sorted([(rid(done), "반영", "§3 | 표"), (rid(blank), "", "")]))
            self.assertNotIn("읽히지 않아", out)
        self.mine(done, blank)
        self.assertIn("새 줄 0개", self.run_list())
        rows = self.rows()
        self.assertEqual((rows[rid(done)][1:], rows[rid(blank)][1:]), (("반영", "§3 | 표"), ("", "")))
        self.assertEqual(self.table().held, [])

    def test_returning_row_is_not_new(self):
        """확인되지 않아 표를 떠났던 말이 돌아와도, 지휘자가 고친 처리를 다시 덮지 않고 이유만 적은 칸도 남는다."""
        item, noted = said("둘째를 바꾼다", overrides=("S1#2",)), said("이유만 적은 말")
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "첫째", "둘째"))
        self.publish("feature/e1", self.file("E1", item, noted))
        self.mine(item, noted)
        self.run_list()
        text = self.path().read_text(encoding="utf-8")
        self.path().write_text(text.replace("| 바뀜 | %s |" % rid(item), "| 반영 | §3 |"), encoding="utf-8")
        self.fill(**{rid(noted).replace("#", "_"): ("", "아직 모름")})
        (L.mpath(self.w, RM).parent / "said-keys.txt").unlink()
        self.run_list()
        self.assertEqual(sorted(self.rows()), ["S1#1", "S1#2"])
        self.mine(item, noted)
        self.run_list()
        rows = self.rows()
        self.assertEqual((rows["S1#2"][1:], rows[rid(item)][1:], rows[rid(noted)][1:]), (("반영", "§3"), ("", ""), ("", "아직 모름")))

    def test_broken_held_row_is_left_alone(self):
        item = said("처리를 적은 말")
        self.publish("feature/e1", self.file("E1", item))
        self.mine(item)
        self.run_list()
        self.fill(**{rid(item).replace("#", "_"): ("반영", "§3")})
        (L.mpath(self.w, RM).parent / "said-keys.txt").unlink()
        self.run_list()
        text = self.path().read_text(encoding="utf-8")
        self.path().write_text(text.replace("| 반영 | §3 |", "| 반영 |"), encoding="utf-8")
        before = self.path().read_bytes()
        self.run_list(rc=3)
        self.assertEqual(self.path().read_bytes(), before)

    def test_unreadable_keys_keep_rows(self):
        item = said("확인한 말")
        self.pend("E1", item)
        self.mine(item)
        self.run_list()
        (L.mpath(self.w, RM).parent / "said-keys.txt").write_bytes(b"\xff")
        out = self.run_list(rc=3)
        self.assertEqual(sorted(self.rows()), sorted(["S1#1", rid(item)]))
        self.assertRegex(out, r"열쇠 목록을 읽지 못해[^\n]*%s" % rid(item))
        self.assertNotIn("읽히지 않아", out)

    def test_row_gone_from_sources_is_told(self):
        item = said("없어질 말")
        path = self.put(self.w, *next(iter(self.file("E1", item).items())))
        self.mine(item)
        self.run_list()
        path.unlink()
        self.assertRegex(self.run_list(), r"읽히지 않아[^\n]*%s" % rid(item))
        self.assertIn(rid(item), self.rows())

    def test_broken_pending_row_of_another_epic(self):
        with mock.patch.object(M, "to_cell", return_value="U-00000000 {깨짐}"):
            self.pend("E3", said("x"))
        self.assertRegex(self.run_list(), r"쌓인 기록[^\n]*E3")
        self.assertIn("쌓인 기록", self.run_list("E3", rc=3))

    def test_repeated_number_in_bundle(self):
        text = bundle("E1", "하나", "둘")
        start, end = text.index("- **S1**"), text.index("## 7.")
        again = text[start:end].replace("둘", "셋")
        self.put(self.w, FOLDER + "E1.md", text[:end] + again + text[end:])
        for _ in range(2):   # 두 번째는 제가 쓴 표를 되읽는다
            self.assertIn("S1", self.run_list(rc=3))
            self.assertEqual({k: e.row.text for k, e in self.rows().items()}, {"S1#1": "하나", "S1#2": "둘"})
            self.assertEqual([p for p, _w, _r in self.table().unread], ["E1.md §6"])

    def test_table_it_cannot_read_back_is_not_written(self):
        with mock.patch.object(M, "statement_rows", return_value=([M.Row("S1#1", "E1.md §6", t) for t in "가나"], [])):
            self.assertIn("S1#1", self.run_list(rc=3))
        self.assertFalse(self.path().exists())

    def test_missing_worktree_folder(self):
        shutil.rmtree(str(self.worktree("gone")))
        self.assertIn(str(self.t / "gone"), self.run_list())

    def test_missing_remote_is_told(self):
        shutil.rmtree(str(self.t / "o.git"))
        self.assertIn("원격", self.run_list())
        self.assertEqual(sorted(self.rows()), ["S1#1"])

    def test_links_are_not_followed(self):
        secret = self.put(self.t, "secret.md", self.file("E1", said("트리 밖의 글"))[FOLDER + "E1.said.md"])
        (self.w / FOLDER / "E1.said.md").symlink_to(secret)
        self.run_list(rc=3)
        self.assertNotIn("트리 밖의 글", self.path().read_text(encoding="utf-8"))
        outside = self.put(self.t, "outside.md", "그대로")
        self.path().unlink()
        self.path().symlink_to(outside)
        self.run_list(rc=3)
        self.assertEqual(outside.read_text(encoding="utf-8"), "그대로")

    def test_link_in_a_branch(self):
        other = self.worktree("link")
        (other / FOLDER / "E3.said.md").symlink_to("/etc/hosts")
        self.git(other, "checkout", "-q", "-b", "feature/e3")
        self.git(other, "add", FOLDER + "E3.said.md")
        self.git(other, "commit", "-qm", "link")
        self.git(self.w, "worktree", "remove", "--force", str(other))
        self.run_list(rc=3)
        self.assertEqual([p.split("(")[0] for p, _w, _r in self.table().unread], ["E3.said.md"])

    def test_unverified_is_reference(self):
        foreign, notice = said("남이 더한 글"), said("다른 세션의 알림", kind="알림")
        self.publish("feature/e1", self.file("E1", foreign, notice))
        self.mine(notice)
        out = self.run_list()
        self.assertEqual(sorted(self.rows()), ["S1#1"])
        self.assertIn("남이 더한 글", self.reference())
        self.assertIn("다른 세션의 알림", self.reference())
        self.assertIn(M.item_key(foreign), out)
        self.assertNotIn(M.item_key(notice), out)
        self.mine(foreign)
        self.run_list()
        self.assertEqual(sorted(self.rows()), sorted(["S1#1", rid(foreign)]))

    def test_reference_and_orphans(self):
        lost = [said("E9 의 파일"), said("E9 로 쌓은 말"), said("E9 로 보낸 말")]
        moved, half, stay = said("옮긴 말"), said("E8 에서 E3 으로"), said("E8 에 남은 말")
        self.put(self.w, *next(iter(self.file("E9", lost[0]).items())))
        self.pend("E9", lost[1])
        self.put(self.w, *next(iter(self.file("E3", replace(lost[2], to="E9"), half, moved).items())))
        self.put(self.w, *next(iter(self.file("E7", moved, moved_to="E3").items())))
        self.put(self.w, *next(iter(self.file("E8", half, stay).items())))
        out = self.run_list()
        for name, count in (("E9", 3), ("E8", 1)):
            self.assertRegex(out, r"\b%s\b[^\n]*\b%d개" % (name, count))
        self.assertNotIn("E7", out)
        self.assertRegex(out, r"(?m)^- E9 .*%s.*E9 의 파일" % M.item_key(lost[0]))   # 확인받으려면 글이 보여야 한다
        self.mine(*lost)
        self.assertNotIn("E9 의 파일", self.run_list())
        ref = self.reference()
        for text in ("제약에 붙은 설명", "사용자 결정: 화면은 하나", "조사한 날의 메모", "번호 없는 기각"):
            self.assertIn(text, ref)
        for text in ("번호 있는 제약", "어디에 둘까", "항목에 든 줄", "번호로 실리는 위험"):
            self.assertNotIn(text, ref)

    def test_orphan_behind_another_epics_move(self):
        """E7 이 E9 로 옮긴 뒤 E9 가 로드맵에서 빠졌다 — 로드맵에 있는 에픽은 아무도 그 말을 갖지 않아 두 자리가 다 나온다."""
        item = said("두 번 옮길 말")
        self.put(self.w, *next(iter(self.file("E9", item).items())))
        self.put(self.w, *next(iter(self.file("E7", item, moved_to="E9").items())))
        out = self.run_list()
        for epic in ("E7", "E9"):
            self.assertRegex(out, r"\b%s 1개" % epic)

    def test_bad_arguments(self):
        for args in (["--epic", "E2"], ["--epic", "E1", "--worktree", str(self.t / "none")]):
            with self.subTest(args), redirect_stdout(io.StringIO()):
                base = [] if "--worktree" in args else ["--worktree", str(self.w)]
                self.assertEqual(U.main(["list", "--roadmap", RM] + base + args), 2)


SPEC = "docs/e1-design.md"
DESIGN = """---
title: 견본
%s---

## 1. 흐름

1. 첫 걸음

## Acceptance Criteria

- AC1: 된다
"""
HEAD = ("user_words: %sE1.said.md\n" % FOLDER, "user_words_table: %sE1.said-table.md\n" % FOLDER)
NO_WORDS = "user_words: 없음\n"


class Check(Repo):
    """원문이 다섯 줄인 E1 의 표를 만들어 두고, 케이스마다 처리를 적어 `check` 를 돌린다."""
    GOOD = {"S1_1": ("반영", "첫 메시지"), "S1_2": ("물을 것", "무엇을"), "S1_3": ("바뀜", "S1#1"), "S1_4": ("다른 에픽", "E3"),
            "S1_5": ("무관", "이유")}
    blank = None   # 처리를 적지 않은 표 — 처음 한 번 만들어 나눠 쓴다

    def setUp(self):
        super().setUp()
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "하나", "둘", "셋", "넷", "다섯"))
        if Check.blank is None:
            self.run_list()
            Check.blank = self.path().read_bytes()
        self.path().write_bytes(self.blank)

    def check(self, rc: int, *args) -> list:
        """남았다고 낸 줄 번호. 글은 `self.out` 에 둔다."""
        self.out = self.call("check", "E1", rc, *args)
        return re.findall(r"^- (\S+#\d+) — ", self.out, re.M)

    def verdicts(self, **changed) -> None:
        """새 표에 GOOD 을 적되 `changed` 의 줄만 다르게 적는다."""
        self.path().write_bytes(self.blank)
        self.fill(**dict(self.GOOD, **changed))

    def test_filled_table_passes_and_nothing_is_written(self):
        self.verdicts()
        before = self.snapshot()
        self.assertEqual(self.check(0), [])
        self.assertEqual(self.snapshot(), before)

    def test_wrong_rows(self):
        """줄마다 잘못이 하나씩이다 — 그 줄이 모두, 그 줄만 나온다."""
        wrong = {"빈 줄": ("", ""), "모르는 처리": ("보류", "나중에"), "다섯째 칸이 빔": ("반영", ""), "없는 줄": ("바뀜", "S1#99"),
                 "제 줄": ("바뀜", "S1#5"), "없는 에픽": ("다른 에픽", "E9"), "이 에픽": ("다른 에픽", "E1"),
                 "무관이 아닌 범위": ("반영 ~S1#9", "§1"), "끝이 없는 범위": ("무관 ~S1#99", "이유"),
                 "끝을 적지 않은 범위": ("무관 ~", "이유"), "거꾸로 된 범위": ("무관 ~S1#1", "이유")}
        self.put(self.w, FOLDER + "E1.md", bundle("E1", *wrong, "멀쩡한 줄"))
        self.path().unlink()
        self.run_list()
        self.fill(**{"S1_%d" % n: cell for n, cell in enumerate([*wrong.values(), ("바뀜", "S1#1")], 1)})
        self.assertEqual(self.check(1), ["S1#%d" % n for n in range(1, len(wrong) + 1)])

    def test_unrelated_range(self):
        self.verdicts(S1_1=("무관 ~S1#3", "이유"), S1_2=("", ""), S1_3=("", ""), S1_4=("", ""))
        self.assertEqual(self.check(1), ["S1#4"])
        self.verdicts(S1_1=("무관 ~S1#3", "이유"), S1_2=("", ""), S1_3=("", ""))
        self.assertEqual(self.check(0), [])

    def test_new_row_inside_a_range(self):
        first, between, last = (said(t, when="2026-12-0%d 10:00" % n) for n, t in ((1, "처음"), (2, "사이"), (3, "끝")))
        for item in (first, last):
            self.pend("E1", item)
        self.mine(first, last)
        self.run_list()
        self.fill(**dict(self.GOOD, **{rid(first).replace("#", "_"): ("무관 ~" + rid(last), "이유")}))
        self.assertEqual(self.check(0), [])
        self.pend("E1", between)
        self.mine(between)
        self.assertEqual(self.check(1), [rid(between)])
        self.run_list()
        self.assertEqual([k for k, e in self.rows().items() if not e.verdict], [rid(between)])
        self.assertEqual(self.check(1), [rid(between)])

    def test_words_after_the_table(self):
        """쌓인 말도, 다른 곳에서 머지된 말도, 글이 달라진 줄도 다시 읽어 알아본다."""
        self.verdicts()
        pending, merged = said("쌓인 새 말"), said("머지된 새 말", when="2026-12-09 10:00")
        self.pend("E1", pending)
        self.mine(pending)
        self.publish("trunk", self.file("E1", merged))
        self.assertEqual(self.check(1), [rid(pending), rid(merged)])
        self.put(self.w, FOLDER + "E1.md", bundle("E1", "하나", "다른 둘", "셋", "넷", "다섯"))
        self.assertEqual(self.check(1), ["S1#2", rid(pending), rid(merged)])

    def test_winner_left_the_table(self):
        """이긴 말이 확인되지 않아 `## 참고` 로 갔다."""
        item = said("둘째를 바꾼다", overrides=("S1#2",))
        self.publish("feature/e1", self.file("E1", item))
        self.mine(item)
        self.run_list()
        self.fill(**dict({k: v for k, v in self.GOOD.items() if k != "S1_2"}, **{rid(item).replace("#", "_"): ("반영", "§1")}))
        self.assertEqual(self.check(0), [])
        (L.mpath(self.w, RM).parent / "said-keys.txt").unlink()
        self.run_list()
        self.assertEqual(self.check(1), ["S1#2"])

    def spec(self, *head) -> tuple:
        self.put(self.w, SPEC, DESIGN % "".join(head))
        return "--spec", SPEC

    def test_spec_places(self):
        self.verdicts(S1_1=("반영", "§9"), S1_2=("반영", "AC9"), S1_3=("반영", "첫 메시지 · §9"), S1_4=("반영", "설계에 썼다"))
        self.assertEqual(self.check(1, *self.spec(NO_WORDS, HEAD[1])), ["S1#1", "S1#2", "S1#3", "S1#4"])
        self.verdicts(S1_2=("반영", "§1"), S1_3=("반영", "§1-1"), S1_4=("반영", "AC1"))
        self.assertEqual(self.check(0, "--spec", SPEC), [])

    def test_spec_open_question(self):
        self.verdicts()
        self.assertEqual(self.check(1, *self.spec(NO_WORDS, HEAD[1])), ["S1#2"])

    def test_spec_counts_what_the_document_cannot_show(self):
        self.verdicts(S1_2=("반영", "첫 메시지"), S1_4=("반영", "일하는 방식"))
        self.assertEqual(self.check(0, *self.spec(NO_WORDS, HEAD[1])), [])
        self.assertRegex(self.out, r"첫 메시지\D*\b2개")
        self.assertRegex(self.out, r"일하는 방식\D*\b1개")

    def test_spec_header(self):
        """머리의 두 칸 — 없는 것, 다른 파일, 하신 말 파일이 있는데 「없음」, 없는데 그 이름."""
        self.verdicts(S1_2=("반영", "§1"))
        other = [line.replace("E1.", "E3.") for line in HEAD]
        both = ["user_words", "user_words_table"]

        def wrong(rc, *head):
            self.assertEqual(self.check(rc, *self.spec(*head)), [])
            return re.findall(r"^- [^\n]*`(user_words\w*)`", self.out, re.M)
        self.assertEqual(wrong(1), both)
        self.assertEqual(wrong(1, HEAD[0], other[1]), both)
        item, notice = said("하신 말"), said("알림", kind="알림")
        self.put(self.w, *next(iter(self.file("E1", notice).items())))   # 표에 줄이 없어도 파일이 있으면 가리킨다
        self.assertEqual(wrong(1, NO_WORDS, HEAD[1]), both[:1])
        self.put(self.w, *next(iter(self.file("E1", item).items())))
        self.mine(item)
        self.run_list()
        self.fill(**{rid(item).replace("#", "_"): ("반영", "§1")})
        self.assertEqual(wrong(0, *HEAD), [])
        self.assertEqual(wrong(1, NO_WORDS, HEAD[1]), both[:1])
        self.assertEqual(wrong(1, other[0], HEAD[1]), both[:1])

    def test_spec_words_outside_the_said_file(self):
        """리뷰는 이 작업 트리의 하신 말 파일만 읽는다 — 거기 없는 말은 표에 있어도 남은 것이다."""
        kept, pending, merged = (said(t) for t in ("파일의 말", "쌓이기만 한 말", "기본 브랜치에만 있는 말"))

        def left(rc, head, *items):
            self.run_list()
            self.fill(**dict({k: ("반영", "§1") for k in self.GOOD}, **{rid(i).replace("#", "_"): ("반영", "§1") for i in items}))
            rows = self.check(rc, *self.spec(head, HEAD[1]))
            return rows, re.findall(r"^- [^\n]*`(user_words)`", self.out, re.M)
        self.path().unlink()
        self.assertEqual(left(0, NO_WORDS), ([], []))
        self.pend("E1", pending)
        self.mine(kept, pending)
        self.path().unlink()
        self.assertEqual(left(1, NO_WORDS, pending), ([rid(pending)], ["user_words"]))
        self.assertEqual(self.check(1, *self.spec(*HEAD)), [rid(pending)])
        self.assertNotIn("`user_words`", self.out)
        self.put(self.w, *next(iter(self.file("E1", kept).items())))
        self.path().unlink()
        self.assertEqual(left(1, HEAD[0], kept, pending), ([rid(pending)], []))
        self.publish("trunk", self.file("E1", merged))
        self.path().unlink()
        self.assertEqual(sorted(left(1, HEAD[0], kept, pending, merged)[0]), sorted([rid(pending), rid(merged)]))
        self.put(self.w, *next(iter(self.file("E1", kept, pending, merged).items())))
        self.assertEqual(self.check(0, *self.spec(*HEAD)), [])
        text = self.file("E1", kept, pending, merged)[FOLDER + "E1.said.md"]
        self.put(self.w, FOLDER + "E1.said.md", text.replace("파일의 말", "바뀐 말"))   # 열쇠는 그대로 적혀 있다
        self.assertEqual(self.check(3, *self.spec(*HEAD)), [rid(kept)])
        self.put(self.w, FOLDER + "E1.said.md", b"\xff\xfe")   # 읽지 못한 파일에 들었다고 치지 않는다
        self.assertEqual(sorted(self.check(3, *self.spec(*HEAD))), sorted(map(rid, (kept, pending, merged))))

    def test_spec_words_are_matched_by_content(self):
        """하신 말 파일에 여덟 글자 열쇠만 같은 다른 글이 있는 것은 그 말이 있는 것이 아니다."""
        mine, other = said("한 말"), said("열쇠만 같은 글")
        with same_key(mine, other):
            self.pend("E1", mine)
            self.mine(mine)
            for item, rows in ((other, [rid(mine)]), (mine, [])):
                with self.subTest(item.text):
                    self.path().write_bytes(self.blank)
                    self.put(self.w, *next(iter(self.file("E1", item).items())))
                    self.run_list(rc=3 if rows else 0)
                    self.fill(**dict({k: ("반영", "§1") for k in self.GOOD}, **{rid(mine).replace("#", "_"): ("반영", "§1")}))
                    self.assertEqual(self.check(3 if rows else 0, *self.spec(*HEAD)), rows)

    def test_spec_words_kept_for_another_epic(self):
        """받을 에픽이 다른 항목은 설계 리뷰가 이 설계의 요구로 읽지 않는다."""
        item = said("둘 다에 관한 말")
        self.pend("E1", item)
        self.mine(item)
        self.put(self.w, *next(iter(self.file("E1", replace(item, to="E3")).items())))
        self.run_list()
        self.fill(**dict({k: ("반영", "§1") for k in self.GOOD}, **{rid(item).replace("#", "_"): ("반영", "§1")}))
        self.assertEqual(self.check(1, *self.spec(*HEAD)), [rid(item)])
        self.put(self.w, *next(iter(self.file("E1", replace(item, to="E3"), item).items())))
        self.assertEqual(self.check(0, "--spec", SPEC), [])
        (L.mpath(self.w, RM).parent / "said-keys.txt").unlink()   # 표에는 있는데 이제 하신 말로 확인되지 않는다 — 견줄 글이 없다
        self.assertEqual(self.check(1, "--spec", SPEC), [rid(item)])

    def test_new_word_does_not_ask_for_no_words(self):
        """아직 표에 없는 새 말이 있는데, 옳게 적은 경로를 「없음」 으로 바꾸라고 하지 않는다."""
        self.verdicts(S1_2=("반영", "§1"))
        item = said("표를 만든 뒤의 말")
        self.pend("E1", item)
        self.mine(item)
        self.assertEqual(self.check(1, *self.spec(*HEAD)), [rid(item)])
        self.assertNotIn("`user_words`", self.out)

    def test_unconfirmed_words_are_counted(self):
        self.verdicts()
        self.publish("feature/e1", self.file("E1", said("남이 더한 글")))
        self.check(0)
        self.assertRegex(self.out, r"확인되지 않은 말 1개")

    def test_unread_source(self):
        """둘 다 읽은 기록이 있어야 통과하고, 그 뒤에 내용이 바뀌면 다시 막는다. 남은 줄도 함께 낸다."""
        for epic in ("E1", "E3"):
            self.put(self.w, FOLDER + epic + ".said.md", b"\xff\xfe")
        self.run_list(rc=3)
        self.fill(**dict(self.GOOD, S1_2=("", "")))
        self.assertEqual(self.check(3), ["S1#2"])
        self.fill(S1_2=("반영", "§1"))
        for place, why, _read in self.table().unread:
            self.check(3)
            text = self.path().read_text(encoding="utf-8")
            line = place + " — " + why
            self.path().write_text(text.replace(line, line + " · 직접 읽음: 새 말 없음"), encoding="utf-8")
        self.check(0)
        self.assertRegex(self.out, r"직접 읽은\D*\b2개")
        self.put(self.w, FOLDER + "E3.said.md", b"\xff\xfe!")
        self.check(3)

    def test_table_that_cannot_be_checked(self):
        self.verdicts()
        self.path().write_text(self.path().read_text(encoding="utf-8").replace("| 물을 것 | 무엇을 |", "| 물을 것 |"), encoding="utf-8")
        self.check(3)
        self.assertRegex(self.out, r"\d+줄")
        self.path().unlink()
        self.check(3)
        self.assertIn(str(self.path()), self.out)
        self.assertFalse(self.path().exists())

    def test_spec_file_that_cannot_be_read(self):
        self.verdicts()
        self.check(2, "--spec", "docs/none.md")
        self.put(self.w, SPEC, b"\xff\xfe")
        self.check(3, "--spec", SPEC)


DOCS = "docs/superpowers/"
DESIGN_E3 = "---\nsource_intent: %sE3.md\n---\n\n## 지휘 기록\n\n%%s\n" % FOLDER


class AddLegacy(Repo):
    """`add` — SID 가 표지를 쥔 세션이고 OTHER 는 표지가 없는 세션이다."""
    OTHER = "session-bbbb2222"

    def add(self, epic: str, rc: int, text, *args, session: str = SID, status: bool = False) -> str:
        data = text if isinstance(text, bytes) else text.encode("utf-8")
        path = self.put(self.t, "words.txt", data)
        base = ["--session", session, "--kind", "직접", "--where", "설계 대화", "--when", "2026-12-08 14:32", "--text-file", str(path)]
        return self.call("add", epic, rc, *base, *args, status=status)

    def confirm(self, key: str, epic: str, rc: int, *args) -> str:
        return self.call("add", epic, rc, "--session", SID, "--confirm", key, *args)

    def pending(self) -> list:
        """쌓인 기록의 (에픽, 절, 항목)."""
        return [(r["에픽"], r["절"], M.from_cell(r["글"])[1]) for r in L.load(self.w, RM)["쌓인 기록"]]

    def said_file(self, epic: str = "E1", base=None) -> Path:
        return (base or self.w) / FOLDER / (epic + ".said.md")

    def kept(self, epic: str = "E1", base=None) -> list:
        got = M.parse_file(self.said_file(epic, base).read_bytes().decode("utf-8"))
        self.assertEqual((got.epic, got.roadmap, got.problems), (epic, RM, []))
        return [item for _key, item in got.items]

    def test_holder_adds_pending(self):
        self.ledger("claim")
        item = said("첫 줄\n둘째 줄")
        heads = set()
        for _ in range(2):   # 같은 말을 다시 쌓아도 한 줄이고, 더했다고 하지 않는다
            out = self.add("E3", 0, item.text + "\n", "--own", "E1")
            heads.add(out.split("\n")[0])
            self.assertEqual(self.pending(), [("E3", "사용자 말", item)])
        self.assertEqual(len(heads), 2)
        self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(item)})
        self.assertIn("이 컴퓨터", out)
        self.assertIn(M.item_key(item), out)
        self.assertFalse(self.said_file("E1").exists() or self.said_file("E3").exists())
        self.run_list("E3")
        self.assertEqual([self.rows("E3")[rid(item, n)].row.text for n in (1, 2)], ["첫 줄", "둘째 줄"])

    def test_text_is_kept_as_is(self):
        """글자 그대로다 — 글 파일의 마지막 줄바꿈 하나만 뺀다."""
        hard = HARD + "\r\n### U-7c1e40ab · 2026-12-08 14:32 · 직접 · x\r\n끝"
        for raw, want in ((hard, hard), ("하나\n", "하나"), ("하나\r\n", "하나"), ("하나\n\n", "하나\n"), (" 하나 ", " 하나 ")):
            with self.subTest(raw):
                self.said_file().unlink(missing_ok=True)
                self.add("E1", 0, raw, "--own", "E1", session=self.OTHER)
                self.assertEqual(self.kept(), [said(want)])
        self.ledger("claim")
        self.add("E3", 0, hard)
        self.assertEqual(self.pending(), [("E3", "사용자 말", said(hard))])

    def test_optional_cells(self):
        self.ledger("claim")
        self.add("E3", 0, "짧은 답", "--kind", "고름", "--question", "무엇을", "--nth", "2")
        self.assertEqual(self.pending()[0][2], said("짧은 답", kind="고름", question="무엇을", nth=2))
        with mock.patch.object(L, "now", return_value="2026-12-11 09:05"):
            path = self.put(self.t, "words.txt", "때를 적지 않은 말")
            self.call("add", "E3", 0, "--session", SID, "--kind", "직접", "--where", "대화", "--text-file", str(path))
        self.assertEqual(self.pending()[1][2].when, "2026-12-11 09:05")

    def test_choice_without_question(self):
        self.ledger("claim")
        before = self.snapshot()
        self.add("E3", 2, "라벨", "--kind", "고름")
        self.assertEqual(self.snapshot(), before)

    def test_bad_arguments(self):
        """2 면 표지가 있든 없든 아무 데도 적지 않았다."""
        text = str(self.put(self.t, "good.txt", "말"))
        self.ledger("claim")
        before = self.snapshot()
        cases = {"모르는 종류": ("말", "--kind", "추측"), "때의 꼴": ("말", "--when", "어제"), "때가 빔": ("말", "--when", ""), "몇째": ("말", "--nth", "0"),
                 "어디서가 빔": ("말", "--where", ""), "빈 글": ("",), "빈 줄뿐인 글": (" \n\n",), "UTF-8 이 아닌 글": (b"\xff\xfe",),
                 "없는 글 파일": ("말", "--text-file", str(self.t / "none")), "글 파일이 폴더": ("말", "--text-file", str(self.t)),
                 "없는 에픽": ("말", "--epic", "E9"), "없는 자기 에픽": ("말", "--own", "E9"), "없는 답함": ("말", "--answers", "U-00000000"),
                 "확인과 새 말을 함께": ("말", "--confirm", "U-00000000")}
        for session in (SID, self.OTHER):
            for name, (words, *args) in cases.items():
                with self.subTest(name, session=session):
                    self.add("E3", 2, words, *(() if "--own" in args else ("--own", "E1")), *args, session=session)
                    self.assertEqual(self.snapshot(), before)
        for left in (["--kind", "직접", "--where", "x"], ["--kind", "직접", "--text-file", text], ["--where", "x", "--text-file", text]):
            with self.subTest(left):
                self.call("add", "E3", 2, "--session", SID, *left)
        self.assertEqual(self.snapshot(), before)

    def test_bytes_that_are_not_text(self):
        """명령 줄에 UTF-8 이 아닌 글자가 와도 파이썬 오류로 끝나지 않는다."""
        p = subprocess.run([sys.executable, str(SCRIPTS / "user_words.py"), "add", "--roadmap", RM, "--epic", "E1", "--kind", "직접",
                            "--where", "x", "--text-file", str(self.put(self.t, "words.txt", "말")), "--worktree", b"/none-\xff"],
                           capture_output=True)
        self.assertEqual((p.returncode, p.stderr), (2, b""))

    def test_ambiguous_override(self):
        self.put(self.w, FOLDER + "E3.md", bundle("E3", "첫째", "둘째"))
        self.ledger("claim")
        self.add("E3", 0, "한 줄")
        one = M.item_key(said("한 줄"))
        before = self.snapshot()
        for target in ("S1", "S1#9", "D99"):
            with self.subTest(target):
                self.add("E3", 2, "바꾼다", "--overrides", "S1#2", "--overrides", target)
                self.assertEqual(self.snapshot(), before)
        report = self._report
        out = []
        for unassigned in ([], ["D98"], None):   # None 은 세지 못한 것이라, 없는 번호라고 하지 않는다
            self._report = json.dumps(dict(json.loads(report), unassigned=unassigned))
            out.append(self.add("E3", 2, "바꾼다", "--overrides", "D99"))
        self.assertEqual((out[0] == out[1], out[0] == out[2]), (True, False))
        self._report = report
        self.add("E3", 0, "바꾼다", "--overrides", "S1#2", "--overrides", one, "--overrides", "C1")
        new = said("바꾼다", overrides=("S1#2", one, "C1"))
        self.assertEqual(self.pending()[1][2], new)
        self.run_list("E3")
        rows = self.rows("E3")
        self.assertEqual([rows[k][1:] for k in ("S1#1", "S1#2", one + "#1")], [("", ""), ("바뀜", rid(new)), ("바뀜", rid(new))])

    def test_no_marker_own_epic(self):
        out = self.add("E1", 0, "내 에픽의 말", "--own", "E1", session=self.OTHER)
        self.assertEqual(self.kept(), [said("내 에픽의 말")])
        self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(said("내 에픽의 말"))})
        for fact in (str(self.said_file()), "trunk", "이 컴퓨터"):
            self.assertIn(fact, out)
        before = self.said_file().read_bytes()
        self.ledger("claim")   # 다른 세션이 표지를 쥐고 있어도 같다
        self.add("E1", 0, "둘째 말", "--own", "E1", session=self.OTHER)
        self.assertTrue(self.said_file().read_bytes().startswith(before))
        self.assertEqual(self.kept(), [said("내 에픽의 말"), said("둘째 말")])
        self.assertEqual(self.pending(), [])

    def test_no_marker_other_epic(self):
        side = self.worktree("side")
        args = ("--own", "E1", "--worktree", str(side))
        out = self.add("E3", 0, "E3 의 말", *args, session=self.OTHER)
        item = said("E3 의 말")
        self.assertIn("기본 브랜치", out)   # side/side 는 로드맵의 에픽 브랜치가 아니라 올려도 읽히지 않는다
        self.assertEqual(self.kept(base=side), [replace(item, to="E3")])
        self.assertFalse(self.said_file("E3", side).exists() or self.said_file("E1").exists() or self.said_file("E3").exists())
        self.run_list("E3")
        self.assertEqual(sorted(self.rows("E3")), sorted(["S1#1", rid(item)]))
        for _ in range(2):   # 같은 말을 자기 에픽에도 남긴다
            self.add("E1", 0, "E3 의 말", *args, session=self.OTHER)
        self.assertEqual(self.kept(base=side), [replace(item, to="E3"), item])
        self.git(side, "checkout", "-q", "-b", "feature/e1")
        self.assertNotIn("기본 브랜치", self.add("E1", 0, "E3 의 말", *args, session=self.OTHER))

    def test_no_marker_without_own(self):
        before = self.snapshot()
        self.assertIn("--own", self.add("E1", 2, "말", session=self.OTHER))
        self.assertEqual(self.snapshot(), before)

    def test_commands_started_together_keep_every_word(self):
        """앞 명령이 파일을 읽은 뒤 쓰기 전에 나머지가 같은 파일을 고치려 한다 — 폴더가 아직 없던 때도 모든 말이 남는다."""
        for name in ("폴더가 있음", "폴더가 없음"):
            with self.subTest(name):
                shutil.rmtree(str(self.w / FOLDER)) if name == "폴더가 없음" else None
                first = self.start("말 0", "멈춤")
                self.assertEqual([first.stdout.readline() for _ in range(2)], ["고치려 함\n", "쓰려 함\n"])
                rest = [self.start("말 %d" % i) for i in range(1, 4)]
                self.assertEqual([p.stdout.readline() for p in rest], ["고치려 함\n"] * 3)
                for p in rest:   # 잠금을 보지 않는 명령이면 이 사이에 쓴다
                    try:
                        p.wait(0.5)
                    except subprocess.TimeoutExpired:
                        pass
                out = [p.communicate("\n" if p is first else None)[0] for p in [first] + rest]
                self.assertEqual([p.returncode for p in [first] + rest], [0] * 4, out)
                self.assertEqual(sorted(i.text for i in self.kept()), ["말 %d" % i for i in range(4)])

    def start(self, text: str, *hold) -> subprocess.Popen:
        """`add --own E1` 을 다른 프로세스로 띄운다. 하신 말 파일을 고치기 직전과 쓰기 직전을 알리고, `hold` 면 쓰기 직전에 멈춰 입력을 기다린다."""
        code = """import json, sys
sys.path.insert(0, sys.argv[1])
import user_words as U
report, hold, edit, write = sys.argv[2], sys.argv[3], U._edit_said, U._write
U.L._status = lambda *a: json.loads(report)
def told_edit(*a):
    print("고치려 함", flush=True)
    return edit(*a)
def told_write(*a):
    print("쓰려 함", flush=True)
    hold and sys.stdin.readline()
    return write(*a)
U._edit_said, U._write = told_edit, told_write
sys.exit(U.main(sys.argv[4:]))"""
        words = self.put(self.t, text + ".txt", text)
        p = subprocess.Popen([sys.executable, "-c", code, str(SCRIPTS), self._report, "".join(hold), "add", "--roadmap", RM, "--epic", "E1",
                              "--own", "E1", "--worktree", str(self.w), "--session", self.OTHER, "--kind", "직접", "--where", "설계 대화",
                              "--text-file", str(words)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8",
                             env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        self.addCleanup(p.communicate)
        self.addCleanup(p.kill)
        return p

    def test_said_file_lock_not_taken_in_time(self):
        self.add("E1", 0, "있던 말", "--own", "E1", session=self.OTHER)
        before = self.said_file().read_bytes()
        with cs.locked(self.w / FOLDER), mock.patch.object(cs, "LOCK_WAIT", 0.1):
            out = self.add("E1", 3, "새 말", "--own", "E1", session=self.OTHER)
        self.assertIn("다른 명령이 하신 말 파일에 쓰고 있어", out)
        self.assertIn("말은 남기지 않았다", out)
        for wrong in ("기계 상태", "내부 오류"):
            self.assertNotIn(wrong, out)
        self.assertEqual(self.said_file().read_bytes(), before)
        self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(said("있던 말"))})

    def test_file_it_cannot_append_to(self):
        """덧붙이면 말이 묻히거나 다른 파일을 고치게 되는 자리 — 그대로 두고 3, 열쇠도 기억하지 않는다."""
        good = self.file("E1", said("있던 말"))[FOLDER + "E1.said.md"]
        cut = good[:-len("~~~~\n")]
        for name, data, more in (("닫히지 않은 펜스", cut, 1), ("머리말도 다름", cut.replace("epic: E1", "epic: E9"), 2),
                                 ("머리말 없음", good[good.index("### "):], 0), ("빈 파일", "", 0), ("UTF-8 이 아님", b"\xff\xfe", 0)):
            with self.subTest(name):
                path = self.put(self.w, FOLDER + "E1.said.md", data)
                before = path.read_bytes()
                out = self.add("E1", 3, "새 말", "--own", "E1", session=self.OTHER)
                self.assertIn(str(path), out)
                self.assertIn(str(self.t / "words.txt"), out)
                self.assertEqual(len(re.findall(r"^- ", out, re.M)), more)   # 멈춘 까닭 말고 그 파일에 더 있는 문제
                self.assertEqual(path.read_bytes(), before)
        target = self.put(self.t, "target.md", good)
        self.said_file().unlink()
        self.said_file().symlink_to(target)
        self.add("E1", 3, "새 말", "--own", "E1", session=self.OTHER)
        self.assertEqual((target.read_text(encoding="utf-8"), self.said_file().is_symlink()), (good, True))
        self.assertEqual(U.known_keys(self.w, RM), set())

    def test_file_headed_for_another_epic(self):
        for epic, roadmap in (("E9", RM), ("E1", "plan/other/roadmap.md")):
            with self.subTest(epic, roadmap=roadmap):
                self.put(self.w, FOLDER + "E1.said.md", M.render_file(epic, roadmap, [said("있던 말")]))
                self.assertIn("%s · %s" % (epic, roadmap), self.add("E1", 0, "새 말", "--own", "E1", session=self.OTHER))
                got = M.parse_file(self.said_file().read_bytes().decode("utf-8"))
                self.assertEqual([i.text for _k, i in got.items], ["있던 말", "새 말"])
        self.said_file().unlink()
        self.add("E1", 0, "첫 말", "--own", "E1", session=self.OTHER)
        self.assertNotIn("E1 · " + RM, self.add("E1", 0, "둘째 말", "--own", "E1", session=self.OTHER))

    def test_altered_item_does_not_swallow_the_words(self):
        """앞 항목의 글이 바뀐 것은 덧붙이는 데 걸리지 않는다. 그 열쇠의 원래 말을 다시 남기면 빠뜨리지 않는다."""
        good = self.file("E1", said("처음 글"))[FOLDER + "E1.said.md"]
        self.put(self.w, FOLDER + "E1.said.md", good.replace("처음 글", "바꾼 글"))
        self.assertIn(M.item_key(said("처음 글")), self.add("E1", 0, "처음 글", "--own", "E1", session=self.OTHER))
        got = M.parse_file(self.said_file().read_bytes().decode("utf-8"))
        self.assertEqual([i.text for _k, i in got.items], ["바꾼 글", "처음 글"])

    def test_keys_that_cannot_be_written(self):
        """말은 남고 열쇠만 적지 못했다 — 3 이고, 까닭을 없앤 뒤 `--confirm` 으로 살린다."""
        self.ledger("claim")
        keys = L.mpath(self.w, RM).parent / "said-keys.txt"
        keys.mkdir()
        item = said("쌓인 말")
        out = self.add("E3", 3, item.text)
        self.assertEqual(self.pending(), [("E3", "사용자 말", item)])
        self.assertIn("--confirm " + M.item_key(item), out)
        self.assertNotIn(str(self.t / "words.txt"), out)   # 남은 말을 다시 `add` 하라고 하지 않는다
        self.confirm(M.item_key(item), "E3", 3)
        keys.rmdir()
        self.confirm(M.item_key(item), "E3", 0)
        self.run_list("E3")
        self.assertIn(rid(item), self.rows("E3"))

    def test_confirm(self):
        item = said("다른 컴퓨터에서 한 말")
        self.put(self.w, *next(iter(self.file("E3", replace(item, to="E1")).items())))
        self.run_list()
        self.assertEqual(sorted(self.rows()), ["S1#1"])
        for key, epic in (("U-00000000", "E1"), (M.item_key(item), "E3")):
            with self.subTest(key, epic=epic):
                self.confirm(key, epic, 2)
        self.confirm(M.item_key(item), "E1", 2, "--text-file", "새 말도 함께")   # 새 말을 버리고 열쇠만 확인하지 않는다
        self.confirm(M.item_key(item), "E1", 2, "--nth", "1")
        self.assertEqual(U.known_keys(self.w, RM), set())
        for _ in range(2):
            self.confirm(M.item_key(item), "E1", 0)
        self.run_list()
        self.assertEqual(sorted(self.rows()), sorted(["S1#1", rid(item)]))
        changed = replace(item, text="바뀐 글", to="E1")
        self.put(self.w, *next(iter(self.file("E3", changed).items())))
        out = self.run_list()
        self.assertIn(M.item_key(changed), out)
        self.assertNotIn(rid(changed), self.rows())

    def test_finished_design_is_told(self):
        spec, plan = DOCS + "specs/e3-design.md", DOCS + "plans/e3.md"
        self.publish("feature/e3", {spec: DESIGN_E3 % "- spec 승인 · 2026-12-10 · 승인한다", plan: "# 계획\n\n**Spec:** `%s`\n" % spec})
        self.ledger("claim")
        self.assertIn("2026-12-10", self.add("E3", 0, "늦은 말", status=True))
        self.assertEqual(self.pending(), [("E3", "사용자 말", said("늦은 말"))])
        self.assertNotIn("2026-12-10", self.add("E3", 0, "하지 않는다", "--answers", M.item_key(said("늦은 말")), status=True))
        self.assertEqual(self.pending()[1][2].answers, (M.item_key(said("늦은 말")),))

    def state(self, stage: str = "설계 중", **refs) -> tuple:
        """에픽 브랜치의 로컬 · 원격 끝과 기본 브랜치를 이 커밋으로 두고 본 설계 상태."""
        for name, ref in (("local", "refs/heads/feature/e3"), ("origin", "refs/remotes/origin/feature/e3"),
                          ("trunk", "refs/remotes/origin/trunk")):
            self.git(self.w, "update-ref", *((ref, refs[name]) if name in refs else ("-d", ref)))
        report = json.loads(self._report)
        report["blocks"][1].update(stage=stage, reason="까닭")
        return U.design_state(self.w, RM, "E3", report)

    def test_design_state(self):
        """승인은 어느 끝에 있든 끝난 것이다. 확인하고 없을 때만 「진행」 이다."""
        side, spec = self.worktree("side"), DOCS + "specs/e3-design.md"
        none = self.git(side, "rev-parse", "HEAD")
        at = {}
        for name, line in (("draft", "- 2026-12-10 시작"), ("broken", "- spec 승인 · 언제인지"), ("done", "- spec 승인 · 2026-12-10 · 승인한다")):
            self.commit(side, {spec: DESIGN_E3 % line})
            at[name] = self.git(side, "rev-parse", "HEAD")
        for want, stage, refs in (
                ("끝남", "계획", {"local": "done"}), ("끝남", "설계 중", {"local": "none", "origin": "done"}),
                ("끝남", "설계 중", {"local": "done", "origin": "draft"}), ("끝남", "설계 중", {"local": "broken", "origin": "done"}),
                ("끝남", "준비", {"trunk": "done"}), ("끝남", "알 수 없음", {"local": "done"}),
                ("끝남", "머지됨", {}), ("끝남", "끝남", {}),
                ("진행", "준비", {}), ("진행", "설계 중", {"local": "none"}), ("진행", "설계 중", {"local": "draft", "origin": "none"}),
                ("모름", "설계 중", {"local": "broken"}), ("모름", "준비", {"trunk": "broken"}), ("모름", "알 수 없음", {}),
                ("모름", "알 수 없음", {"local": "draft"})):
            with self.subTest(want, stage=stage, refs=refs):
                shas = dict({"trunk": none}, **{k: none if v == "none" else at[v] for k, v in refs.items()})
                self.assertEqual(self.state(stage, **shas)[0], want)
        blob = self.git(side, "rev-parse", at["draft"] + ":" + spec)
        (self.w / ".git" / "objects" / blob[:2] / blob[2:]).unlink()
        self.assertEqual(self.state(local=at["draft"], trunk=none)[0], "모름")

    def test_design_state_of_a_listed_document(self):
        """로드맵이 경로로 적어 둔 설계문서 — 없다고 확인되지 않은 것과 읽지 못한 것은 「진행」 이 아니다."""
        spec, e3 = DOCS + "specs/e3-design.md", block("E3", "이름", "feature/e3")
        roadmap = (self.w / RM).read_text(encoding="utf-8")
        for n, listed in enumerate((e3[:-1] + "- 산출물: %s\n\n" % spec,
                                    e3[:-1].replace("E3.md", "없음") + "- spec: `%s`\n- 발화: S1\n- 항목: C1\n\n" % spec)):
            side = self.worktree("side%d" % n)
            self.commit(side, {RM: roadmap.replace(e3, listed)})
            none, at = self.git(side, "rev-parse", "HEAD"), {}
            for name, line in (("done", "- spec 승인 · 2026-12-10 · 승인한다"), ("draft", "- 2026-12-10 시작 %d" % n)):
                self.commit(side, {spec: DESIGN_E3 % line})
                at[name] = self.git(side, "rev-parse", "HEAD")
            blob = self.git(side, "rev-parse", at["draft"] + ":" + spec)
            stored = self.w / ".git" / "objects" / blob[:2] / blob[2:]

            def state(name):
                return self.state(local=at.get(name, none), trunk=none)[0]
            with self.subTest(n):
                self.assertEqual([state(name) for name in ("none", "draft", "done")], ["진행", "진행", "끝남"])
                stored.chmod(0o644)
                stored.write_bytes(b"broken")
                self.assertEqual(state("draft"), "모름")
                stored.unlink()
                self.assertEqual(state("draft"), "모름")

    def test_design_state_is_told(self):
        self.ledger("claim")
        for state, told in (("끝남", True), ("모름", True), ("진행", False)):
            with self.subTest(state), mock.patch.object(U, "design_state", return_value=(state, "여기의 근거")):
                self.assertEqual("여기의 근거" in self.add("E3", 0, "말"), told)

    def test_confirm_of_a_shared_key(self):
        """열쇠 하나가 다른 두 글을 가리키면 어느 것이 확인받은 말인지 모른다."""
        one, two = said("한 말"), said("열쇠만 같은 글")
        with same_key(one, two):
            self.pend("E1", one)
            self.put(self.w, *next(iter(self.file("E1", two).items())))
            before = self.snapshot()
            self.confirm(M.item_key(one), "E1", 2)
            self.assertEqual(self.snapshot(), before)
            self.mine(one)
            self.confirm(M.item_key(one), "E1", 2)
            self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(one)})

    def test_flush_leaves_the_words(self):
        self.ledger("claim")
        self.add("E3", 0, "남을 말")
        self.ledger("add", "--section", "쌓인 기록", "--cells", "E3 · 지휘 기록 · - 2026-12-10 적은 줄")
        self.assertIn(M.item_key(said("남을 말")), self.ledger("pending", "--epic", "E3"))
        spec = self.put(self.t, "spec.md", "# 설계\n")
        self.ledger("flush", "--epic", "E3", "--spec", str(spec))
        self.assertIn("적은 줄", spec.read_text(encoding="utf-8"))
        self.assertNotIn("남을 말", spec.read_text(encoding="utf-8"))
        self.assertEqual(self.pending(), [("E3", "사용자 말", said("남을 말"))])

    def test_words_that_were_not_kept(self):
        """남기기 전에 멈춘 3 은 말이 남지 않았고 글이 어디 있는지 낸다."""
        self.ledger("claim")
        machine, words = L.mpath(self.w, RM), str(self.t / "words.txt")
        machine.parent.chmod(0o555)   # 원장을 쓰다가 난 오류
        try:
            self.assertIn(words, self.add("E3", 3, "말"))
        finally:
            machine.parent.chmod(0o755)
        self.assertEqual(self.pending(), [])
        machine.write_text("깨진 원장", encoding="utf-8")
        before = self.snapshot()
        self.assertIn(words, self.add("E3", 3, "말"))
        with mock.patch.object(L, "_status", side_effect=L.Fail(3, "상태를 셀 수 없다")), redirect_stdout(io.StringIO()) as out:
            got = U.main(["add", "--roadmap", RM, "--epic", "E3", "--worktree", str(self.w), "--session", SID, "--kind", "직접",
                          "--where", "대화", "--text-file", words])
        self.assertEqual(got, 3)
        self.assertIn(words, out.getvalue())
        self.assertEqual(self.snapshot(), before)


class Words(Repo):
    """하신 말 파일과 쌓인 기록을 견주는 옛 형식의 케이스가 나눠 쓰는 것."""

    def post(self, rc: int = 0, *args, epic: str = "E1") -> str:
        return self.call("post", epic, rc, *args)

    def collect(self, rc: int = 0, session: str = SID) -> str:
        return self.call("collect", "", rc, "--session", session)

    def said_file(self, epic: str = "E1") -> Path:
        return self.w / FOLDER / (epic + ".said.md")

    def write_said(self, epic: str, *items, base=None) -> None:
        self.put(base or self.w, *next(iter(self.file(epic, *items).items())))

    def items(self, epic: str = "E1") -> list:
        return [item for _key, item in M.parse_file(self.said_file(epic).read_bytes().decode("utf-8")).items]

    def pending(self) -> list:
        return [(r["에픽"], r["절"], M.from_cell(r["글"])[1]) for r in L.load(self.w, RM)["쌓인 기록"]]


class PostCollect(Words):
    """옛 형식의 `post` · `collect` — 새 형식은 `Team` 에 있다."""

    def four_sources(self) -> list:
        """이 작업 트리의 파일 · 기본 브랜치 · 쌓인 기록 · 다른 에픽의 브랜치와 다른 작업 폴더에 하나씩."""
        own, merged, pending, branch, dirty = (said(t) for t in ("작업 트리", "기본 브랜치", HARD, "가지", "커밋 전"))
        self.write_said("E1", own)
        self.publish("trunk", self.file("E1", merged))
        self.pend("E1", pending)
        self.publish("feature/e3", self.file("E3", replace(branch, to="E1"), said("E3 의 말")))
        self.write_said("E3", replace(dirty, to="E1"), base=self.worktree("side"))
        self.mine(own, pending, branch, dirty)
        return [own, merged, pending, branch, dirty]

    def test_post_covers_the_table(self):
        items = self.four_sources()
        self.run_list()
        before = self.said_file().read_bytes()
        out = self.post()
        self.assertTrue(self.said_file().read_bytes().startswith(before))
        self.assertIn(str(self.said_file()), out)
        self.assertCountEqual(self.items(), items)   # 글자 그대로이고 `받을 에픽:` 이 없다
        table = [r for r in self.rows() if r.startswith("U-")]
        self.assertEqual({r.partition("#")[0] for r in table}, {M.item_key(i) for i in items})
        self.assertEqual(self.pending(), [("E1", "사용자 말", said(HARD))])   # 쌓인 기록은 지우지 않는다

    def test_post_twice(self):
        self.four_sources()
        self.run_list()
        rows = sorted(self.rows())
        first = self.post()
        data, stat = self.said_file().read_bytes(), self.said_file().stat()
        self.assertNotEqual(self.post().split("\n")[0], first.split("\n")[0])
        self.assertEqual(self.said_file().read_bytes(), data)
        self.assertEqual((self.said_file().stat().st_ino, self.said_file().stat().st_mtime_ns), (stat.st_ino, stat.st_mtime_ns))
        self.run_list()
        self.assertEqual(sorted(self.rows()), rows)

    def test_post_without_words(self):
        before, head = self.snapshot(), self.git(self.w, "rev-parse", "HEAD")
        self.post()
        self.assertEqual((self.snapshot(), self.git(self.w, "rev-parse", "HEAD")), (before, head))
        self.post(2, epic="E9")
        self.call("collect", "", 2, "--session", SID)   # 표지를 쥐지 않았다
        self.assertEqual(self.snapshot(), before)

    def test_post_tells_what_is_left_to_commit(self):
        self.write_said("E1", said("말"))
        self.mine(said("말"))
        left = self.post()
        self.git(self.w, "add", "--", FOLDER + "E1.said.md")
        self.assertEqual(self.post(), left)
        self.git(self.w, "commit", "-qm", "said")
        self.assertNotEqual(self.post(), left)
        self.assertEqual(self.git(self.w, "log", "-1", "--format=%s"), "said")

    def test_post_drops_recipient_line(self):
        item, other = said("E3 로 보낸 말"), said("E11 로 보낸 말")
        self.write_said("E1", replace(item, to="E3"), replace(other, to="E11"), item)   # 같은 말이 E1 의 말이기도 하다
        self.mine(item, other)
        self.post(epic="E3")
        self.assertEqual(self.items("E3"), [item])
        self.assertIn("### %s · " % M.item_key(item), self.said_file("E3").read_text(encoding="utf-8"))
        before = self.said_file().read_bytes()
        self.post()
        self.assertEqual(self.said_file().read_bytes(), before)   # 다른 에픽에 보낼 항목은 겹친 것이 아니다

    def test_post_skips_unverified(self):
        foreign, known = said("남이 더한 글"), said("내 말")
        self.publish("feature/e1", self.file("E1", foreign, known))
        self.mine(known)
        out = self.post()
        self.assertEqual(self.items(), [known])
        self.assertIn(M.item_key(foreign), out)
        self.assertNotIn(M.item_key(known), out)
        self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(known)})
        self.mine(foreign)
        self.assertNotIn(M.item_key(foreign), self.post())
        self.assertCountEqual(self.items(), [known, foreign])

    def test_post_with_an_unread_source(self):
        """읽은 것은 올리고, 못 읽은 자리를 이름으로 내며 3 이다."""
        self.pend("E1", said("쌓인 말"))
        self.mine(said("쌓인 말"))
        self.put(self.w, FOLDER + "E3.said.md", b"\xff\xfe")
        self.assertIn("E3.said.md", self.post(3))
        self.assertEqual(self.items(), [said("쌓인 말")])

    def test_post_names_rows_it_cannot_find(self):
        kept, gone = said("남은 말"), said("없어진 말\n둘째 줄")
        self.write_said("E1", kept, gone)
        self.mine(kept, gone)
        self.run_list()
        self.write_said("E1", kept)
        out = self.post()
        for n in (1, 2):
            self.assertIn(rid(gone, n), out)
        self.assertNotIn(rid(kept), out)
        self.path().write_bytes(b"\xff\xfe")   # 표를 읽지 못하면 그런 줄이 있는지 모른다
        self.pend("E1", said("뒤에 온 말"))
        self.mine(said("뒤에 온 말"))
        self.post(3)
        self.assertEqual((self.items(), self.path().read_bytes()), ([kept, said("뒤에 온 말")], b"\xff\xfe"))

    def test_post_after_both_sides_appended(self):
        """두 쪽의 항목을 모두 남긴 파일 — 같은 말은 하나가 되고, 바뀐 항목과 남은 충돌 표시는 그대로 두고 알린다."""
        base, both, left, right = (said(t) for t in ("앞", "둘 다", "왼쪽", "오른쪽"))
        head = self.file("E1", base)[FOLDER + "E1.said.md"]
        a, b = (M.append_items(head, items)[len(head):] for items in ([left, both], [replace(both, to="E1"), both, right]))
        self.mine(base, both, left, right)
        self.put(self.w, FOLDER + "E1.said.md", head + a + b)
        self.post()
        self.assertEqual(self.said_file().read_bytes().decode("utf-8"), head + a + b[b.index("\n### " + M.item_key(right)):])
        marked = head + "<<<<<<< HEAD\n" + a + "=======\n" + b.replace("오른쪽", "바꾼 글") + ">>>>>>> side\n"
        self.put(self.w, FOLDER + "E1.said.md", marked)
        out = self.post(3)
        text = self.said_file().read_bytes().decode("utf-8")
        self.assertEqual(text, marked.replace(b[:b.index("\n### " + M.item_key(right))], ""))
        for fact in ("<<<<<<< HEAD", "=======", ">>>>>>> side", M.item_key(right)):
            self.assertIn(fact, out)
        self.pend("E1", right)   # 바뀐 항목의 원래 말이 다른 출처에 있으면 덧붙인다
        self.post(3)
        self.assertEqual(self.said_file().read_bytes().decode("utf-8")[:len(text)], text)
        self.assertEqual([i.text for i in self.items()], ["앞", "왼쪽", "둘 다", "바꾼 글", "오른쪽"])

    def test_post_after_a_real_merge(self):
        """git 은 두 쪽에 같은 끝 펜스를 충돌 밖으로 뺀다 — 표시만 지우면 항목이 섞이고, 그때는 글을 잃지 않고 3 이다.
        우리 쪽 파일 뒤에 저쪽 본문을 붙이면(설계 §4) 이 파일에만 있는 다른 에픽의 말과 확인되지 않은 말까지 모두 한 번씩 남는다."""
        base, both, left, right, sent, foreign = (said(t) for t in ("앞", "둘 다", "왼쪽", HARD, "E3 로 보낸 말", "남의 말"))
        rel = FOLDER + "E1.said.md"
        self.commit(self.w, self.file("E1", base))
        self.git(self.w, "checkout", "-q", "-b", "side/x")   # 에픽 브랜치가 아니라 여기에만 있는 말은 다른 데서 읽히지 않는다
        self.commit(self.w, self.file("E1", base, right, replace(sent, to="E3"), both, foreign))
        self.git(self.w, "checkout", "-q", "trunk")
        self.commit(self.w, self.file("E1", base, both, left))
        self.mine(base, both, left, right, sent)

        def git(*args):
            return subprocess.run(["git", *args], cwd=str(self.w), capture_output=True).stdout
        git("merge", "-q", "side/x")
        self.assertEqual(self.git(self.w, "diff", "--name-only", "--diff-filter=U"), rel)
        ours, theirs = (git("show", ":%d:%s" % (n, rel)) for n in (2, 3))
        stripped = b"".join(l for l in self.said_file().read_bytes().splitlines(True) if l[:7] not in (b"<<<<<<<", b"=======", b">>>>>>>"))
        self.put(self.w, rel, stripped)
        self.post(3)
        self.assertTrue(self.said_file().read_bytes().startswith(stripped))
        self.put(self.w, rel, ours + theirs.split(b"---\n", 2)[2])
        out = self.post()
        self.assertIn(M.item_key(foreign), out)
        self.assertEqual(self.said_file().read_bytes().decode("utf-8"),
                         self.file("E1", base, both, left, right, replace(sent, to="E3"), foreign)[rel])

    def test_post_into_a_file_headed_for_another_epic(self):
        """말은 올리되, 파일에 남은 문제라 3 이다."""
        self.put(self.w, FOLDER + "E1.said.md", M.render_file("E9", RM, [said("있던 말")]))
        self.pend("E1", said("쌓인 말"))
        self.mine(said("있던 말"), said("쌓인 말"))
        for _ in range(2):
            self.assertIn("E9 · " + RM, self.post(3))
            self.assertEqual(self.items(), [said("있던 말"), said("쌓인 말")])

    def test_post_leaves_a_file_it_cannot_append_to(self):
        """덧붙이면 말이 묻히는 파일과 링크 — 그대로 두고 3, 올리지 못한 확인된 말과 확인되지 않은 말의 이름을 낸다."""
        self.pend("E1", said("쌓인 말"))
        self.mine(said("쌓인 말"), said("있던 말"))
        self.publish("feature/e1", self.file("E1", said("남의 말")))
        good = self.file("E1", said("있던 말"), said("있던 말"), said("끝 말"))[FOLDER + "E1.said.md"]
        for name, data in (("닫히지 않은 펜스", good[:-len("~~~~\n")]), ("머리말 없음", good[good.index("### "):]), ("UTF-8 이 아님", b"\xff\xfe")):
            with self.subTest(name):
                path = self.put(self.w, FOLDER + "E1.said.md", data)
                before = path.read_bytes()
                out = self.post(3)
                self.assertEqual(path.read_bytes(), before)
                self.assertIn(str(path), out)
                self.assertIn(M.item_key(said("남의 말")), out)
                self.assertIn(M.item_key(said("쌓인 말")), out)
                self.assertNotIn(M.item_key(said("있던 말")), out)   # 이미 파일에 있다
        target = self.put(self.t, "target.md", good)
        self.said_file().unlink()
        self.said_file().symlink_to(target)
        self.assertIn(M.item_key(said("쌓인 말")), self.post(3))
        self.assertEqual((target.read_text(encoding="utf-8"), self.said_file().is_symlink()), (good, True))

    def test_collect_once(self):
        """머지되고 브랜치가 지워진 E1 의 파일에 남은 말."""
        item = said(HARD)
        self.publish("trunk", self.file("E1", replace(item, to="E3"), said("E1 의 말")))
        self.ledger("claim")
        self.assertIn(M.item_key(item), self.collect())
        self.assertEqual(self.pending(), [("E3", "사용자 말", item)])
        before = self.snapshot()
        self.assertNotIn(M.item_key(item), self.collect())
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(U.known_keys(self.w, RM), set())   # 거두는 것은 누구의 말인지 확인하는 것이 아니다
        self.run_list("E3")
        self.assertEqual(len(self.rows("E3")), len(M.item_rows("", item, "")) + 1)

    def test_collect_needs_the_marker(self):
        self.write_said("E1", replace(said("말"), to="E3"))
        self.mine(said("말"))
        self.ledger("claim")
        before = self.snapshot()
        self.collect(2, session="session-bbbb2222")
        self.assertEqual((self.snapshot(), self.pending()), (before, []))

    def test_collect_every_place_and_recipient(self):
        """브랜치 · 다른 작업 폴더 · 이 작업 트리에서 거둔다. 한 말을 두 에픽이 받을 수 있고, 다른 에픽에 쌓인 것은 막지 않는다."""
        branch, dirty, here = said("가지", when="2026-12-01 10:00"), said("커밋 전", when="2026-12-02 10:00"), said("여기", when="2026-12-03 10:00")
        self.publish("feature/e1", self.file("E1", replace(branch, to="E3"), replace(branch, to="E11")))
        self.write_said("E1", replace(dirty, to="E3"), base=self.worktree("side"))
        self.write_said("E11", replace(here, to="E1"))
        self.mine(branch, dirty, here)
        self.pend("E11", dirty)
        self.collect()
        self.assertCountEqual(self.pending(), [(e, "사용자 말", i) for e, i in (
            ("E11", dirty), ("E3", branch), ("E11", branch), ("E3", dirty), ("E1", here))])

    def test_collect_skips_words_an_epic_already_owns(self):
        """기본 브랜치와 에픽 브랜치의 자기 말 — 로드맵에서 빠진 에픽의 파일도, 이 작업 트리의 파일과 바이트가 같아도 본다.
        커밋하지 않은 파일의 것은 아직 사라질 수 있어 거둔다."""
        merged, branch, gone, draft, fresh = (said(t) for t in ("머지됨", "가지에 있음", "없어진 에픽에 있음", "커밋 전", "새 말"))
        self.publish("feature/e11", self.file("E11", branch))   # 아래에서 머지된 파일이 이 브랜치에는 없다
        self.publish("trunk", {**self.file("E3", merged), **self.file("E8", gone, moved_to="E11")})
        self.write_said("E11", branch)
        self.write_said("E3", draft)
        self.write_said("E1", *(replace(i, to="E3") for i in (merged, branch, gone, draft, fresh)))
        self.mine(merged, branch, gone, draft, fresh)
        self.ledger("claim")
        self.collect()
        self.assertEqual(self.pending(), [("E3", "사용자 말", draft), ("E3", "사용자 말", fresh)])

    def test_collect_words_kept_for_two_epics(self):
        """자기 말로도 적고 E3 에게도 보낸 말 — 그 작업 폴더나 브랜치가 없어져도 E3 에 남아 있어야 한다."""
        draft, branch = said("커밋하지 않은 말"), said("커밋한 말")
        side = self.worktree("side")
        self.write_said("E1", draft, replace(draft, to="E3"), base=side)
        self.publish("feature/e11", self.file("E11", branch, replace(branch, to="E3")))
        self.mine(draft, branch)
        self.ledger("claim")
        self.collect()
        self.git(self.w, "worktree", "remove", "--force", str(side))
        self.git(self.w, "push", "-q", "origin", "--delete", "feature/e11")
        self.git(self.w, "fetch", "-q", "--prune", "origin")
        self.assertCountEqual(self.pending(), [("E3", "사용자 말", draft), ("E3", "사용자 말", branch)])
        self.run_list("E3")
        self.assertLessEqual({rid(draft), rid(branch)}, set(self.rows("E3")))

    def test_collect_counts_drafts_only_here(self):
        """다른 에픽의 커밋하지 않은 파일은 `move` 가 쓰는 이 작업 트리의 것만 친다. 건너뛴 말은 가진 에픽과 함께 낸다.
        받을 에픽의 파일은 이 작업 트리의 것과 같은 바이트가 브랜치에 있으면 커밋된 것이다."""
        here, there, pushed = said("여기"), said("저기"), said("올린 말")
        self.write_said("E1", *(replace(i, to="E3") for i in (here, there, pushed)))
        self.write_said("E3", pushed)
        self.publish("feature/e3", self.file("E3", pushed))
        self.write_said("E11", here)
        self.write_said("E11", there, base=self.worktree("side"))
        self.mine(here, there, pushed)
        self.ledger("claim")
        self.assertRegex(self.collect(), r"(?m)^- %s .*E11" % M.item_key(here))
        self.assertEqual(self.pending(), [("E3", "사용자 말", there)])

    def test_collect_leaves_what_it_cannot_place(self):
        """확인되지 않은 말과 로드맵에 없는 에픽의 말은 거두지 않고 이름을 낸다. 읽지 못한 자리가 있으면 읽은 것을 거두고 3 이다."""
        foreign, lost, good, there = said("남의 말"), said("없는 에픽의 말"), said("거둘 말"), said("확인되지 않은 채 이미 쌓인 말")
        self.write_said("E1", replace(foreign, to="E3"), replace(lost, to="E9"), replace(good, to="E3"), replace(there, to="E3"))
        self.pend("E3", there)
        self.mine(lost, good)
        self.put(self.w, FOLDER + "E11.said.md", b"\xff\xfe")
        out = self.collect(3)
        self.assertEqual(self.pending(), [("E3", "사용자 말", there), ("E3", "사용자 말", good)])
        self.assertNotIn(M.item_key(there), out)
        for name in (M.item_key(foreign), "E9 1개", "E11.said.md"):
            self.assertIn(name, out)

    def test_collect_with_a_broken_pending_row(self):
        """어느 에픽의 것이든 읽지 못한 줄이 있으면 이미 쌓인 말인지 다 알 수 없다."""
        self.ledger("claim")
        self.ledger("add", "--section", "쌓인 기록", "--cells", "E11 · %s · U-00000000 {깨진 줄}" % M.SECTION)
        self.assertIn("U-00000000", self.collect(3))

    def test_collect_that_cannot_write(self):
        """기계 상태가 깨졌으면 3 이고 그대로다."""
        self.write_said("E1", replace(said("말"), to="E3"))
        self.mine(said("말"))
        self.ledger("claim")
        path = L.mpath(self.w, RM)
        path.write_bytes(b"\xff\xfe")
        self.assertIn(M.item_key(said("말")), self.collect(3))
        self.assertEqual(path.read_bytes(), b"\xff\xfe")


def table_text(epic: str, roadmap: str, *items, verdict: str = "반영") -> str:
    """이 말들의 줄마다 처리를 적은 쓴 자리 표."""
    rows = [M.Entry(row, verdict, "§1") for i in items for row in M.item_rows(M.item_key(i), i, "하신 말 파일")]
    return M.render_table(epic, roadmap, rows, [], [])


class DropMove(Words):
    """옛 형식의 `drop` · `move` — 새 형식은 `Team` 에 있다."""
    SPEC, TABLE = DOCS + "specs/e1-design.md", FOLDER + "E1.said-table.md"
    DESIGN, APPROVAL = DESIGN_E3.replace("E3.md", "E1.md"), "- spec 승인 · 2026-12-10 · 승인한다"

    def drop(self, rc: int, epic: str = "E1", session: str = SID) -> str:
        return self.call("drop", epic, rc, "--session", session)

    def move(self, rc: int, *to, rest: str = "", session: str = SID, source: str = "E1", status: bool = False) -> str:
        args = [a for item, epic in to for a in ("--to", "%s=%s" % (item if isinstance(item, str) else M.item_key(item), epic))]
        return self.call("move", "", rc, "--session", session, "--from", source, *args, *(["--rest-to", rest] if rest else []), status=status)

    def merge(self, *commits, squash=False) -> None:
        """커밋마다의 파일을 차례로 `feature/e1` 에 올리고 기본 브랜치에 넣는다. `squash` 면 기본 브랜치에는 마지막 판의 커밋 하나다. 수들을
        주면 끝에서 그만큼 앞선 판마다 커밋 하나씩이다."""
        tree = self.worktree("merge")
        for files in commits:
            self.commit(tree, files)
        self.git(tree, "push", "-q", "origin", "HEAD:feature/e1")
        if squash:
            tip, base = self.git(tree, "rev-parse", "HEAD"), "refs/remotes/origin/trunk"
            for back in (0,) if squash is True else squash:
                base = self.git(tree, "commit-tree", "-p", base, "-m", "squash", "%s~%d^{tree}" % (tip, back))
            self.git(tree, "reset", "-q", "--soft", base)
        self.git(tree, "push", "-q", "origin", "HEAD:trunk")
        self.git(self.w, "worktree", "remove", "--force", str(tree))

    def approved(self, *items, at: tuple = (), later: tuple = (), squash: bool = False, table: str = "") -> None:
        """승인된 E1 의 설계가 머지됐다 — `items` 는 하신 말 파일에, `at` 은 승인 커밋의 표에, `later` 는 승인 뒤의 표에 있다."""
        self.merge({self.SPEC: self.DESIGN % "- 2026-12-09 시작", **self.file("E1", *at)},
                   {self.SPEC: self.DESIGN % self.APPROVAL, self.TABLE: table or table_text("E1", RM, *at)},
                   {self.TABLE: table_text("E1", RM, *at, *later), **self.file("E1", *at, *later, *items, moved_to="")}, squash=squash)

    def test_drop_waits_for_the_merge(self):
        """이 작업 트리 · 에픽 브랜치 · 다른 에픽의 머지된 파일에 있는 것은 받을 에픽에 머지된 것이 아니다."""
        item, foreign = said("말"), said("남의 말")
        self.pend("E1", item)
        self.pend("E1", foreign)
        self.mine(item)
        self.commit(self.w, self.file("E1", item))
        self.publish("feature/e1", self.file("E1", item))
        self.publish("trunk", self.file("E3", replace(item, to="E1")))
        before = self.snapshot()
        out = self.drop(1)
        self.assertIn(M.item_key(item), out)
        self.assertIn(M.item_key(foreign), out)
        self.drop(2, session="session-bbbb2222")   # 표지가 없는 세션
        self.assertEqual(self.snapshot(), before)

    def test_said_file_lock_not_taken_in_time(self):
        """`post` 와 `move` 도 쓰지 않고 까닭을 낸다. 쌓인 줄은 그대로다."""
        item = said("말")
        self.pend("E1", item)
        self.mine(item)
        before = self.snapshot()
        for run in (lambda: self.post(3), lambda: self.move(3, (item, "E3"))):
            with cs.locked(self.w / FOLDER), mock.patch.object(cs, "LOCK_WAIT", 0.1):
                out = run()
            self.assertIn("다른 명령이 하신 말 파일에 쓰고 있어", out)
            self.assertNotIn("내부 오류", out)
            self.assertEqual(self.snapshot(), before)
            self.assertEqual(self.pending(), [("E1", "사용자 말", item)])

    def test_drop_merged_words(self):
        """기본 브랜치의 파일에서 읽히므로 `list` 의 줄은 그대로다."""
        item, other = said(HARD), said("E3 의 말")
        self.pend("E1", item)
        self.pend("E3", other)
        self.mine(item)
        self.publish("trunk", {**self.file("E1", item), **self.file("E3", other)})
        self.run_list()
        rows = self.rows()
        self.assertIn(rid(item), rows)
        self.assertIn(M.item_key(item), self.drop(0))
        self.assertEqual(self.pending(), [("E3", "사용자 말", other)])
        self.run_list()
        self.assertEqual(list(self.rows()), list(rows))
        self.drop(0)

    def test_drop_compares_the_whole_content(self):
        """열쇠 여덟 글자만 같은 머지된 말은 이 말이 아니다."""
        here, merged = said("이 컴퓨터의 말"), said("열쇠만 같은 글")
        with same_key(here, merged):
            self.pend("E1", here)
            self.publish("trunk", self.file("E1", merged))
            self.drop(1)
        self.assertEqual(self.pending(), [("E1", "사용자 말", here)])

    def test_drop_does_not_guess_whose_answer_it_is(self):
        """답이 가리킨 열쇠를 다른 말도 쓰면 어느 말의 답인지 모른다."""
        late, twin = said("늦은 말"), said("열쇠만 같은 글")
        with same_key(late, twin), mock.patch.object(U, "design_state", return_value=("끝남", "머지됨")):
            self.pend("E1", late)
            answer = said("하지 않는다", answers=(M.item_key(late),))
            self.publish("trunk", self.file("E1", late, answer))
            self.pend("E3", twin)
            self.drop(3)
            self.assertEqual([r[0] for r in self.pending()], ["E1", "E3"])
            self.ledger("drop", "--section", "쌓인 기록", "--where", "에픽=E3")
            self.drop(0)

    def test_drop_after_the_design_needs_an_answer(self):
        """끝난 설계는 그 말을 읽지 않는다 — 사용자의 답이 머지돼야 빼고, 답도 함께 뺀다. 다른 세션의 알림은 답이 아니다."""
        late = said("늦은 말")
        key = M.item_key(late)
        answer, told = said("하지 않는다", answers=(key,)), said("끝냈다", kind="알림", answers=(key,))
        self.approved(late, told)
        self.pend("E1", late)
        self.pend("E1", answer)
        self.assertIn(key, self.drop(1))
        self.assertEqual(len(self.pending()), 2)
        self.publish("trunk", self.file("E1", late, told, answer))
        self.drop(0)
        self.assertEqual(self.pending(), [])

    def test_drop_words_the_approved_table_had(self):
        """승인 커밋의 표에 처리와 함께 있던 말은 답이 없어도 된다. 그 뒤에 더한 줄은 승인받은 것이 아니다."""
        self.later_words_wait(squash=False)

    def test_drop_after_a_squash_merge(self):
        """한 커밋으로 합쳐 머지됐어도 에픽 브랜치에 승인 때의 표가 남아 있으면 그것을 본다."""
        self.later_words_wait(squash=True)

    def test_drop_when_only_the_squash_commit_is_left(self):
        """브랜치가 지워지면 합친 커밋만으로는 어느 말을 승인받았는지 모른다. 머지된 답이 있으면 뺀다."""
        at, later = said("승인 때 있던 말"), said("승인 뒤의 말")
        self.approved(at=(at,), later=(later,), squash=True)
        self.git(self.w, "push", "-q", "origin", "--delete", "feature/e1")
        self.git(self.w, "fetch", "-q", "--prune", "origin")
        self.pend("E1", at)
        self.pend("E1", later)
        out = self.drop(3)
        for item in (at, later):
            self.assertIn(M.item_key(item), out)
        self.assertEqual(len(self.pending()), 2)
        self.publish("trunk", self.file("E1", at, later, *(said("하지 않는다", answers=(M.item_key(i),)) for i in (at, later))))
        self.drop(0)

    def reapproved(self, again: str, squash: bool = False) -> tuple:
        """승인 → 말을 더 받아 설계를 고침 → `again` 줄로 다시 승인 → 그 뒤의 말. `squash` 면 기본 브랜치에는 커밋이 둘이다 — 첫 승인까지와 그
        나머지. 값은 말 셋."""
        at, between, late = words = said("승인 때 있던 말"), said("다시 승인받을 때 있던 말"), said("그 뒤의 말")
        changed = self.DESIGN.replace("## 지휘 기록", "## 고친 본문\n\n본문 둘\n\n## 지휘 기록")
        self.merge({self.SPEC: self.DESIGN % "- 2026-12-09 시작", **self.file("E1", at)},
                   {self.SPEC: self.DESIGN % self.APPROVAL, self.TABLE: table_text("E1", RM, at)},
                   {self.SPEC: changed % self.APPROVAL,
                    self.TABLE: table_text("E1", RM, at, between), **self.file("E1", at, between)},
                   {self.SPEC: changed % (self.APPROVAL + "\n" + again)},
                   {self.TABLE: table_text("E1", RM, *words), **self.file("E1", *words)}, squash=(3, 0) if squash else ())
        for item in words:
            self.pend("E1", item)
        return words

    def test_drop_words_a_later_approval_had(self):
        """설계를 고쳐 다시 승인받았으면 그 승인 때의 표도 본다. 승인 줄이 설계문서 안에 있어도 본문은 그대로다."""
        late = self.reapproved("- spec 승인 · 2026-12-11 · 고친 설계를 승인한다")[2]
        self.assertIn(M.item_key(late), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", late)])

    def test_drop_when_the_later_approval_line_is_the_same_text(self):
        """같은 날 같은 선택지로 다시 승인하면 글자가 같은 줄이 하나 더 붙는다."""
        late = self.reapproved(self.APPROVAL)[2]
        self.assertIn(M.item_key(late), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", late)])

    def test_drop_when_both_approvals_were_squashed(self):
        """PR 마다 한 커밋이면 첫 승인의 커밋은 쓸 수 없고, 다시 승인한 커밋은 그 앞에 표에 있던 말만 가린다. 까닭은 사실대로다."""
        words = self.reapproved("- spec 승인 · 2026-12-11 · 고친 설계를 승인한다", squash=True)
        self.git(self.w, "push", "-q", "origin", "--delete", "feature/e1")
        self.git(self.w, "fetch", "-q", "--prune", "origin")
        out = self.drop(1)
        tip = self.git(self.w, "rev-parse", "--short=8", "refs/remotes/origin/trunk").strip()
        self.assertEqual(len(re.findall(r"다시 승인한 커밋 %s 에서 표에도 함께 들어와" % tip, out)), 2, out)
        self.assertNotIn("승인이 처음 나타난", out)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item) for item in words[1:]])

    def test_drop_when_one_tip_cannot_tell(self):
        """기본 브랜치에서 합쳐진 다시 승인은 가리지 못한다는 뜻일 뿐이라, 에픽 브랜치에서 확인한 말을 막지 않는다."""
        late = self.reapproved("- spec 승인 · 2026-12-11 · 고친 설계를 승인한다", squash=True)[2]
        self.assertIn(M.item_key(late), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", late)])

    def test_drop_when_two_tips_approved_differently(self):
        """로컬 끝과 원격 끝의 승인 커밋이 다르면 두 커밋 모두가 다룬 말만 뺀다."""
        both, one = said("두 커밋에 있는 말"), said("한 커밋에만 있는 말")
        self.approved(said("다른 말"), at=(both, one))
        tree = self.worktree("local")
        self.git(tree, "checkout", "-q", "-B", "feature/e1", "refs/remotes/origin/feature/e1~2")
        self.commit(tree, {self.SPEC: self.DESIGN % self.APPROVAL, self.TABLE: table_text("E1", RM, both)})
        self.pend("E1", both)
        self.pend("E1", one)
        self.assertIn(M.item_key(one), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", one)])

    def later_words_wait(self, squash: bool) -> None:
        at, later = said("승인 때 있던 말\n둘째 줄"), said("승인 뒤의 말")
        self.approved(at=(at,), later=(later,), squash=squash)
        self.pend("E1", at)
        self.pend("E1", later)
        self.assertIn(M.item_key(later), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", later)])

    def test_drop_rows_without_a_verdict(self):
        """승인 때의 표에 있어도 처리가 빈 줄이 하나라도 있으면 답이 있어야 한다."""
        item = said("첫 줄\n둘째 줄")
        table = table_text("E1", RM, item).replace("| 둘째 줄 | 반영 | §1 |", "| 둘째 줄 |  |  |")
        self.approved(at=(item,), table=table)
        self.pend("E1", item)
        self.drop(1)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])

    def test_drop_notices_the_approved_design_had(self):
        """알림은 하신 말이 아니라 표에 줄이 없다 — 승인 때의 하신 말 파일에 있었는지를 본다."""
        had, late = said("승인 때의 알림", kind="알림"), said("늦은 알림", kind="알림")
        self.approved(late, at=(had,))
        self.pend("E1", had)
        self.pend("E1", late)
        self.assertIn(M.item_key(late), self.drop(1))
        self.assertEqual(self.pending(), [("E1", "사용자 말", late)])

    def test_drop_a_notice_when_the_approved_file_was_broken(self):
        told = said("알림", kind="알림")
        broken = {path: text + "읽지 못할 줄\n" for path, text in self.file("E1", said("다른 말")).items()}
        self.merge({self.SPEC: self.DESIGN % "- 2026-12-09 시작", **broken}, {self.SPEC: self.DESIGN % self.APPROVAL}, self.file("E1", told))
        self.pend("E1", told)
        self.assertIn(M.item_key(told), self.drop(3))
        self.assertEqual(self.pending(), [("E1", "사용자 말", told)])

    def test_drop_that_cannot_read_the_approval(self):
        """승인을 기록한 커밋이나 그 표를 읽지 못하면 답이 필요한지 모른다."""
        item = said("말")
        self.approved(at=(item,), table="표가 아니다\n")
        self.pend("E1", item)
        self.assertIn(M.item_key(item), self.drop(3))
        with mock.patch.object(U, "design_state", return_value=("모름", "여기의 근거")):
            self.assertIn("여기의 근거", self.drop(3))
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])

    def test_drop_when_no_commit_recorded_the_approval(self):
        item = said("말")
        self.pend("E1", item)
        self.publish("trunk", self.file("E1", item))
        with mock.patch.object(U, "design_state", return_value=("끝남", "머지됨")):
            self.drop(3)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])

    def unclear_approval(self, *lines, move: bool = False) -> None:
        """`lines` 의 기록을 차례로 커밋한 설계 — 표에는 마지막 커밋에서야 말이 있다."""
        item, tree = said("말"), self.worktree("merge")
        for line in lines:
            self.commit(tree, {self.SPEC: self.DESIGN % line})
        if move:
            self.git(tree, "mv", self.SPEC, DOCS + "specs/renamed.md")
        self.commit(tree, {self.TABLE: table_text("E1", RM, item), **self.file("E1", item)})
        self.git(tree, "push", "-q", "origin", "HEAD:trunk")
        self.pend("E1", item)
        self.drop(3)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])

    def test_drop_when_the_approved_document_moved(self):
        """옮긴 문서의 이력은 옮긴 커밋에서 시작한다 — 거기의 표는 승인 때의 것이 아니다."""
        self.unclear_approval(self.APPROVAL, move=True)

    def test_drop_when_an_earlier_approval_line_is_broken(self):
        self.unclear_approval("- spec 승인 · 언제인지", self.APPROVAL)

    def test_drop_that_cannot_verify(self):
        """원격 · 기본 브랜치의 파일 · 쌓인 기록 가운데 하나라도 읽지 못하면 빼지 않는다."""
        item = said("말")
        self.pend("E1", item)
        self.publish("trunk", self.file("E1", item))
        url = self.git(self.w, "remote", "get-url", "origin")
        self.git(self.w, "fetch", "-q", "origin")
        self.git(self.w, "remote", "set-url", "origin", str(self.t / "none"))
        self.drop(3)
        self.git(self.w, "remote", "set-url", "origin", url)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])
        self.publish("trunk", {FOLDER + "E1.said.md": b"\xff"})
        self.drop(3)
        self.assertEqual(self.pending(), [("E1", "사용자 말", item)])
        path = L.mpath(self.w, RM)
        path.write_bytes(b"\xff\xfe")
        self.drop(3)
        self.assertEqual(path.read_bytes(), b"\xff\xfe")

    def test_drop_beside_a_broken_row(self):
        """읽지 못한 줄은 그대로 두고 알린다. 나머지는 뺀다."""
        item = said("말")
        self.pend("E1", item)
        self.ledger("add", "--section", "쌓인 기록", "--cells", "E1 · %s · U-00000000 {깨진 줄}" % M.SECTION)
        self.publish("trunk", self.file("E1", item))
        self.assertIn("U-00000000", self.drop(3))
        self.assertEqual([r["글"] for r in L.load(self.w, RM)["쌓인 기록"]], ["U-00000000 {깨진 줄}"])

    def redecompose(self) -> str:
        """작업 트리의 로드맵에서 E1 을 E7 · E8 로 나눈다 — 기본 브랜치에는 아직 E1 이 있다."""
        text = roadmap_text("견본", "".join(block(e, "이름", "feature/" + e.lower()) for e in ("E3", "E11", "E7", "E8")))
        self.put(self.w, RM, text)
        for epic in ("E7", "E8"):
            self.put(self.w, FOLDER + epic + ".md", bundle(epic))
        return text

    def head(self, epic: str = "E1") -> str:
        return M.parse_file(self.said_file(epic).read_bytes().decode("utf-8")).moved_to

    def push(self) -> None:
        self.git(self.w, "add", "--", FOLDER)
        self.git(self.w, "commit", "-qm", "redecompose")
        self.git(self.w, "push", "-q", "origin", "HEAD:trunk")

    def test_move_every_word(self):
        """파일의 말 · 쌓인 말 · 다른 에픽의 파일에 남은 말이 모두 받을 에픽으로 간다."""
        filed, waiting, sent, theirs = said("파일의 말"), said(HARD), said("E3 의 파일에 남은 말"), said("E3 의 몫")
        self.commit(self.w, self.file("E1", filed, waiting, replace(theirs, to="E3")))
        self.git(self.w, "push", "-q", "origin", "HEAD:trunk")
        self.write_said("E3", replace(sent, to="E1"))
        self.pend("E1", waiting)
        self.mine(sent)
        self.redecompose()
        old, head = self.said_file().read_bytes(), self.git(self.w, "rev-parse", "HEAD")
        self.move(0, (filed, "E7"), (waiting, "E8"), (sent, "E8"))
        self.assertEqual((self.items("E7"), self.items("E8")), ([filed], [waiting, sent]))
        self.assertEqual(self.pending(), [("E8", "사용자 말", waiting)])
        self.assertEqual(self.said_file().read_bytes(), old.replace(b"roadmap: %s\n" % RM.encode(), b"roadmap: %s\nmoved_to: E7, E8\n" % RM.encode(), 1))
        self.assertEqual((U.known_keys(self.w, RM), self.git(self.w, "rev-parse", "HEAD")), ({M.item_digest(sent)}, head))
        self.collect()   # 아직 커밋하지 않았고 기본 브랜치의 로드맵에는 E1 이 있다
        self.assertEqual(self.pending(), [("E8", "사용자 말", waiting), ("E3", "사용자 말", theirs)])
        before = self.snapshot()
        self.move(0, (filed, "E7"), (waiting, "E8"), (sent, "E8"))
        self.assertEqual(self.snapshot(), before)
        self.push()
        self.collect()
        self.assertEqual(self.pending(), [("E8", "사용자 말", waiting), ("E3", "사용자 말", theirs)])
        self.assertNotRegex(self.run_list("E7", status=True), r"E1 \d+개")
        self.assertIn(rid(filed), self.rows("E7"))

    def test_move_some_words(self):
        """정하지 않은 말은 옛 에픽에 남아 고아로 나온다. 나중에 마저 옮기면 두 에픽이 모두 적힌다."""
        one, two, three = said("하나"), said("둘"), said("셋")
        self.commit(self.w, self.file("E1", one, two))
        self.pend("E1", three)
        self.mine(one, two, three)
        self.redecompose()
        out = self.move(0, (one, "E7"))
        self.assertIn(M.item_key(two), out)
        self.assertEqual((self.head(), self.pending()), ("", [("E1", "사용자 말", three)]))
        self.push()
        self.assertIn("E1 2개", self.run_list("E7", status=True))
        out = self.move(0, rest="E8", status=True)   # `one` 이 E7 로 옮긴 말인지 E7 에도 남긴 말인지는 파일로 가릴 수 없다
        self.assertIn(M.item_key(one), out)
        self.assertEqual((self.items("E7"), self.items("E8"), self.head()), ([one], [two, three], ""))
        self.move(0, (one, "E7"), rest="E8", status=True)
        self.assertEqual((self.items("E7"), self.items("E8"), self.head()), ([one], [two, three], "E7, E8"))
        self.assertEqual(self.pending(), [("E8", "사용자 말", three)])
        before = self.snapshot()
        self.move(0, (three, "E8"), status=True)   # 옛 에픽에는 이제 어디에도 없는 말이다
        self.assertEqual(self.snapshot(), before)

    def test_move_a_word_another_epic_has_too(self):
        """다른 에픽도 가진 말은 옮긴 말이 아니다 — `--rest-to` 로는 보내지 않고 이름을 내며, `--to` 로 정해야 끝난다."""
        both, only, waiting = said("두 에픽에 남긴 말"), said("E1 만의 말"), said("쌓여 있고 두 에픽에 있는 말")
        self.commit(self.w, {**self.file("E1", both, only, waiting), **self.file("E3", both, waiting)})
        self.mine(both, only)
        self.pend("E1", waiting)
        self.mine(waiting)
        self.redecompose()
        for _ in range(2):
            out = self.move(0, rest="E7")
            for item in (both, waiting):
                self.assertRegex(out, r"(?m)^- %s .*E3" % M.item_key(item))
            self.assertEqual((self.items("E7"), self.head(), self.pending()), ([only], "", [("E1", "사용자 말", waiting)]))
        self.move(0, (both, "E7"), (waiting, "E3"), rest="E7")
        self.assertEqual((self.items("E7"), self.items("E3"), self.head()), ([only, both], [both, waiting], "E3, E7"))
        self.assertEqual(self.pending(), [("E3", "사용자 말", waiting)])
        before = self.snapshot()
        self.move(0, (both, "E7"), (waiting, "E3"), rest="E7")
        self.assertEqual(self.snapshot(), before)

    def test_list_names_shared_words_a_move_left(self):
        """`--rest-to` 가 남긴 말은 다른 에픽에 있어도 옮긴 것이 아니다 — 가진 에픽과 함께 알리고, `--to` 로 마저 옮기면 사라진다."""
        filed, waiting, only = said("두 파일에 있는 말"), said("쌓여 있고 E3 에도 있는 말"), said("E1 만의 말")
        sent = said("E3 이 자기 말로도 적고 E1 에 보낸 말")
        self.commit(self.w, {**self.file("E1", filed, only), **self.file("E3", filed, waiting, sent, replace(sent, to="E1"))})
        self.pend("E1", waiting)
        self.mine(filed, waiting, only)
        self.redecompose()
        self.move(0, rest="E7")
        self.push()
        out = self.run_list("E8", status=True)
        for item, holder in ((filed, "E3"), (waiting, "E3"), (only, "E7")):   # `only` 은 옮겼지만 옛 파일에 `moved_to:` 가 아직 없다
            self.assertRegex(out, r"(?m)^- E1 .*%s\(%s\)" % (M.item_key(item), holder))
        self.assertNotIn(M.item_key(sent), out)
        self.assertNotRegex(out, r"E1 \d개")   # 이 꼴은 아무 에픽도 갖지 않은 말의 수다
        self.move(0, (filed, "E7"), (waiting, "E3"), rest="E7", status=True)
        self.push()
        self.assertNotIn("- E1 ", self.run_list("E8", status=True))

    def leave(self, *words, tail: tuple = ()) -> None:
        """E1 을 E7 · E8 로 나눈 로드맵이 머지됐다. `words` 는 E7 로 옮겼고, 그 전에 갈라진 feature/e1 에 지금 있다.
        `tail` 은 갈라진 뒤 기본 브랜치의 E1 파일에 더해지고 E7 로 옮겨진 말이다."""
        self.commit(self.w, self.file("E1", *words))
        self.git(self.w, "branch", "-q", "feature/e1")
        self.write_said("E1", *words, *tail)
        self.mine(*words, *tail)
        self.ledger("claim")
        self.redecompose()
        self.move(0, *((item, "E7") for item in words + tail))
        self.push()
        self.git(self.w, "checkout", "-q", "feature/e1")

    def test_words_merged_into_a_moved_file(self):
        """옮긴 뒤 옛 에픽의 브랜치와 충돌 없이 합쳐 들어온 말은 옮긴 말이 아니다 — 받은 에픽이 가진 말만 옮긴 것이다."""
        one, two, late = said("하나"), said("둘"), said("브랜치에서 늦게 한 말")
        self.leave(one, two)
        self.commit(self.w, self.file("E1", one, two, late))
        self.mine(late)
        self.git(self.w, "merge", "-q", "trunk")
        self.assertEqual((self.items(), self.head()), ([one, two, late], "E7"))
        self.git(self.w, "push", "-q", "origin", "HEAD:trunk")
        for out in (self.run_list("E7", status=True), self.call("collect", "", 0, "--session", SID, status=True)):
            self.assertRegex(out, r"(?m)^- E1 1개")
        self.call("move", "", 0, "--session", SID, "--from", "E1", "--to", M.item_key(late) + "=E8", status=True)
        self.push()
        self.assertNotIn("- E1 ", self.run_list("E7", status=True))

    def test_moved_word_after_its_pending_row_is_gone(self):
        """옮긴 말을 받은 에픽의 줄로 쌓았다가 머지 뒤 뺐다 — 받은 에픽의 파일에 있으므로 여전히 옮긴 말이다."""
        word = said("쌓여 있던 말")
        self.commit(self.w, self.file("E1", word))
        self.pend("E1", word)
        self.mine(word)
        self.redecompose()
        self.move(0, (word, "E7"))
        self.push()
        self.assertEqual(self.pending(), [("E7", "사용자 말", word)])
        U._unpend(U.Place(self.w, RM, "E7"), SID, {M.item_digest(word)})
        self.assertEqual(self.pending(), [])
        self.assertNotIn("- E1 ", self.run_list("E7", status=True))

    def test_conflict_after_the_epic_left_the_roadmap(self):
        """없어진 에픽의 브랜치에서 하신 말 파일이 충돌했다. `post` 는 파일만 정리하고, 옮길 말을 글과 함께 낸다."""
        base, tail, late, foreign, waiting = (said(t) for t in ("앞", "기본 브랜치에 더한 말", "브랜치의 말", "남의 말", "쌓인 말"))
        rel = FOLDER + "E1.said.md"
        self.leave(base, tail=(tail,))
        self.commit(self.w, self.file("E1", base, late, foreign))
        self.pend("E1", waiting)
        self.mine(late, waiting)

        def git(*args):
            return subprocess.run(["git", *args], cwd=str(self.w), capture_output=True).stdout
        git("merge", "-q", "trunk")
        self.assertEqual(self.git(self.w, "diff", "--name-only", "--diff-filter=U"), rel)
        ours, theirs = (git("show", ":%d:%s" % (n, rel)) for n in (2, 3))
        self.assertEqual([b"moved_to:" in side for side in (ours, theirs)], [False, True])
        self.put(self.w, rel, theirs + ours.split(b"---\n", 2)[2])
        out = self.call("post", "E1", 0, status=True)
        self.assertEqual(self.said_file().read_bytes().decode("utf-8"), self.file("E1", base, tail, late, foreign, moved_to="E7")[rel])
        self.assertEqual(self.pending(), [("E1", "사용자 말", waiting)])
        for item in (late, foreign, waiting):
            self.assertRegex(out, r"(?m)^- .*%s.*%s" % (M.item_key(item), item.text))
        for item in (base, tail):
            self.assertNotIn(M.item_key(item), out)
        self.commit(self.w, {rel: self.said_file().read_bytes()})

        send = ("--session", SID, "--from", "E1", "--to", M.item_key(foreign) + "=E8")
        for rc, args in ((2, send), (0, ("--session", SID, "--from", "E1", "--to", M.item_key(late) + "=E8"))):
            self.assertRegex(self.call("move", "", rc, *args, status=True), r"(?m)^- .*%s.*남의 말" % M.item_key(foreign))
        self.assertIn("남의 말", self.call("add", "E1", 0, "--confirm", M.item_key(foreign), status=True))
        self.call("move", "", 0, *send, "--to", M.item_key(waiting) + "=E8", status=True)
        self.push()
        self.assertNotIn("- E1 ", self.run_list("E7", status=True))

    def test_epic_only_in_the_worktree_roadmap(self):
        """재분해한 PR 이 머지되기 전의 새 에픽은 없어진 에픽이 아니다 — `post` 는 여느 때처럼 올리고, 방금 옮긴 말을 다시 옮기라고 하지 않는다."""
        filed, waiting, later, foreign = said("파일의 말"), said("쌓인 말"), said("옮긴 뒤에 온 말"), said("남의 말")
        self.commit(self.w, self.file("E1", filed))
        self.pend("E1", waiting)
        self.mine(filed, waiting, later)
        self.redecompose()
        self.move(0, rest="E7")
        for item in (later, foreign):
            self.pend("E7", item)
        out = self.post(epic="E7")
        self.assertCountEqual(self.items("E7"), [filed, waiting, later])
        for wrong in ("로드맵에 없", "`move`"):
            self.assertNotIn(wrong, out)
        out = self.call("list", "E7", 2)
        self.assertNotIn("로드맵에 없", out)
        for way in ("`move`", "새 에픽이면 "):   # 스쿼시로 머지된 재분해가 없앤 에픽도 이렇게 보인다 — 어느 쪽인지 정하지 않는다
            self.assertIn(way, out)
        self.assertNotIn("로드맵에 없", self.call("add", "E7", 2, "--confirm", "U-00000000"))
        self.call("add", "E7", 0, "--confirm", M.item_key(foreign))

    def test_removed_epic_whose_words_went_to_a_new_epic(self):
        """없어진 에픽에 늦게 온 말을, 아직 이 작업 트리의 로드맵에만 있는 에픽으로 옮겼다 — `post` 가 그 말을 다시 옮기라고 하지 않는다."""
        one, late = said("하나"), said("늦게 온 말")
        self.leave(one)
        self.git(self.w, "merge", "-q", "trunk")
        self.put(self.w, *next(iter(self.file("E1", one, late, moved_to="E7").items())))
        self.mine(late)
        self.assertIn(M.item_key(late), self.call("post", "E1", 0, status=True))
        self.put(self.w, RM, roadmap_text("견본", "".join(block(e, "이름", "feature/" + e.lower()) for e in ("E3", "E11", "E7", "E8", "E9"))))
        self.call("move", "", 0, "--session", SID, "--from", "E1", "--to", M.item_key(late) + "=E9", status=True)
        self.assertNotIn(M.item_key(late), self.call("post", "E1", 0, status=True))

    def test_removed_epic_seen_from_a_stale_worktree(self):
        """재분해가 머지됐지만 아직 받아 합치지 않은 작업 트리의 로드맵에는 없어진 에픽이 남아 있다 — 새 에픽으로 보지 않는다."""
        one, late, other = said("하나"), said("늦게 온 말"), said("E3 의 말")
        self.leave(one)
        for epic, item in (("E1", late), ("E3", other)):
            self.pend(epic, item)
        self.mine(late, other)
        self.assertIn("### E1 ", (self.w / RM).read_text(encoding="utf-8"))
        before = self.snapshot()
        out = self.call("post", "E1", 0, status=True)
        self.assertRegex(out, r"(?m)^- .*%s.*늦게 온 말" % M.item_key(late))
        self.assertNotIn(M.item_key(one), out)
        out = self.call("list", "E1", 2, status=True)
        self.assertIn("`move`", out)
        self.assertNotIn("이 작업 트리의 로드맵에만", out)
        self.move(2, (other, "E1"), source="E3", status=True)
        self.assertEqual(self.snapshot(), before)

    def test_new_epic_seen_from_another_worktree(self):
        """재분해 PR 의 작업 트리가 아니면 새 에픽인지 없어진 에픽인지 알 수 없다 — 두 길을 다 낸다. PR 의 작업 트리에서는 올린다."""
        word = said("새 에픽의 말")
        tree = self.worktree("split")
        self.commit(tree, {RM: self.redecompose()})
        self.git(self.w, "checkout", "-q", "--", FOLDER)
        self.pend("E7", word)
        self.mine(word)
        before = self.snapshot()
        for out, new in ((self.post(epic="E7"), "그 PR 의 작업 트리에서"), (self.post(2, epic="E8"), "그 PR 의 작업 트리에서"),
                         (self.call("list", "E7", 2), "그 PR 이 머지된 뒤에")):
            for way in ("`move`", "새 에픽이면 " + new):
                self.assertIn(way, out)
        self.assertEqual(self.snapshot(), before)
        rc, out = command(tree, RM, lambda *a: json.loads(self._report), "post", "E7")
        self.assertEqual((rc, "`move`" in out), (0, False), out)
        self.assertEqual(M.parse_file((tree / FOLDER / "E7.said.md").read_text(encoding="utf-8")).items, [(M.item_key(word), word)])

    def test_epic_whose_state_cannot_be_checked(self):
        """갈라진 자리나 거기의 로드맵을 읽지 못하면 새 에픽인지 정하지 않고 3 이다. 기본 브랜치에 있는 에픽은 그대로 된다."""
        word, good = said("말"), (self.w / RM).read_bytes()
        self.commit(self.w, {RM: b"\xff"})
        self.git(self.w, "branch", "-q", "broken")
        self.commit(self.w, {RM: good})
        self.git(self.w, "push", "-q", "origin", "HEAD:trunk")
        self.pend("E3", word)
        self.mine(word)
        for name, args in (("로드맵을 읽지 못함", ("broken",)), ("공통 조상이 없음", ("--orphan", "alone"))):
            with self.subTest(name):
                self.git(self.w, "checkout", "-q", "-f", *args)
                self.commit(self.w, {RM: self.redecompose()})
                before = self.snapshot()
                self.assertIn("확인하지 못했다", self.post(3, epic="E7"))
                self.assertIn("확인하지 못했다", self.call("list", "E7", 3))
                self.move(3, (word, "E8"), source="E3")
                self.assertEqual(self.snapshot(), before)
                self.post(epic="E3")
                self.assertEqual(self.items("E3"), [word])
                self.said_file("E3").unlink()
                self.assertIn("합친 뒤", self.post(3, epic="E7"))
                self.git(self.w, "merge", "-q", "-X", "ours", "--allow-unrelated-histories", "trunk")
                self.post(epic="E7")

    def test_epic_that_left_the_roadmap(self):
        """쌓인 말만 남았으면 파일을 만들지 않고 그 말을 낸다. 파일도 말도 없으면 틀린 에픽이다."""
        waiting = said("쌓인 말")
        self.pend("E9", waiting)
        self.put(self.w, "plan/E1.said.md", M.render_file("E1", RM, [waiting, waiting]))   # `../E1` 이 가리키는 로드맵 폴더 밖의 파일
        before = self.snapshot()
        self.assertRegex(self.post(0, epic="E9"), r"(?m)^- .*%s.*쌓인 말" % M.item_key(waiting))
        self.assertEqual(self.snapshot(), before)
        for epic in ("E99", "../E1"):
            with self.subTest(epic):
                self.assertIn("로드맵에 없다", self.post(2, epic=epic))
                self.assertIn("로드맵에 없다", self.call("add", epic, 2, "--confirm", M.item_key(waiting)))
        self.call("list", "E9", 2)
        self.assertEqual(self.snapshot(), before)
        self.call("add", "E9", 0, "--confirm", M.item_key(waiting))
        self.assertEqual(U.known_keys(self.w, RM), {M.item_digest(waiting)})

    def test_collect_after_a_move_back_to_the_sender(self):
        """E3 이 E1 에 보낸 말을 E3 으로 옮겼다 — 재분해가 머지되기 전에 거두어도 없어질 E1 에 다시 쌓지 않고, 그 말의 이름을 낸다."""
        word = said("E3 이 E1 에 보낸 말")
        self.commit(self.w, self.file("E3", replace(word, to="E1")))
        self.mine(word)
        self.ledger("claim")
        self.collect()
        self.assertEqual(self.pending(), [("E1", "사용자 말", word)])
        self.redecompose()
        self.move(0, (word, "E3"))
        self.assertIn(M.item_key(word) + " → E1", self.collect())
        self.assertEqual(self.pending(), [("E3", "사용자 말", word)])

    def test_move_to_an_epic_this_redecomposition_removes(self):
        item = said("말")
        self.write_said("E1", item)
        self.mine(item)
        self.ledger("claim")
        self.put(self.w, RM, roadmap_text("견본", "".join(block(e, "이름", "feature/" + e.lower()) for e in ("E11", "E7"))))
        before = self.snapshot()
        self.move(2, (item, "E3"))
        self.assertEqual(self.snapshot(), before)
        note = "작업 트리의 로드맵"
        self.assertNotIn(note, self.move(0, (item, "E11")))
        self.put(self.w, RM, "읽을 수 없는 로드맵")   # 그때는 기본 브랜치의 로드맵을 보고, 그렇다고 알린다
        for out in (self.move(0, (item, "E3")), self.collect(), self.post(2, epic="E7")):
            self.assertIn(note, out)
        self.assertNotIn(note, self.post(epic="E3"))   # 기본 브랜치에 있는 에픽이면 이 로드맵을 볼 일이 없다

    def test_move_of_pending_words_again(self):
        """쌓인 말뿐이면 옮긴 뒤 옛 에픽은 작업 트리의 로드맵에도 말에도 없다 — 그래도 같은 명령은 0 이다."""
        self.pend("E1", said("말"))
        self.mine(said("말"))
        self.redecompose()
        for _ in range(2):
            self.move(0, rest="E7")
            self.assertEqual(self.pending(), [("E7", "사용자 말", said("말"))])

    def test_move_leaves_unconfirmed_words(self):
        mine, foreign, copied = said("내 말"), said("남의 말"), said("두 에픽의 파일에 있는 남의 말")
        self.write_said("E1", mine, copied)
        self.write_said("E3", copied)
        self.pend("E1", foreign)
        self.mine(mine)
        before = self.snapshot()
        self.move(2, (mine, "E3"), (foreign, "E3"))
        self.assertEqual(self.snapshot(), before)
        out = self.move(0, rest="E3")
        for item in (foreign, copied):
            self.assertIn(M.item_key(item), out)
        self.assertEqual((self.items("E3"), self.head()), ([copied, mine], ""))
        self.assertEqual(self.pending(), [("E1", "사용자 말", foreign)])

    def test_move_bad_arguments(self):
        item, other = said("말"), said("다른 말")
        self.write_said("E1", item, other)
        self.pend("E1", item)
        self.pend("../E1", item)
        self.mine(item, other)
        key, before = M.item_key(item), self.snapshot()
        for name, to, kw in (("모르는 에픽", [(item, "E3"), (other, "E9")], {}), ("나머지를 모르는 에픽으로", [(item, "E3")], {"rest": "E9"}),
                             ("모르는 열쇠", [(item, "E3"), ("U-00000000", "E3")], {}), ("한 열쇠에 두 에픽", [(item, "E3"), (item, "E11")], {}),
                             ("빈 에픽", [(item, "")], {}), ("빈 열쇠", [("", "E3")], {}), ("같은 에픽", [(item, "E1")], {}), ("보낼 곳 없음", [], {}),
                             ("옛 에픽의 꼴", [], {"source": "../E1", "rest": "E3"}), ("말이 없는 옛 에픽", [], {"source": "E99", "rest": "E3"}),
                             ("표지가 없는 세션", [(item, "E3")], {"session": "session-bbbb2222"})):
            with self.subTest(name):
                self.move(2, *to, **kw)
                self.assertEqual(self.snapshot(), before)
        self.call("move", "", 2, "--session", SID, "--from", "E1", "--to", key)
        with same_key(item, other):
            self.move(2, (item, "E3"))
        self.assertEqual(self.snapshot(), before)

    def test_move_that_stops_halfway(self):
        """어느 걸음에서 멈춰도 말은 남아 있고, 같은 명령을 다시 부르면 멈추지 않은 것과 같아진다."""
        item, real, write = said("말"), L.update, U.nofollow_write.replace_bytes
        self.write_said("E1", item)
        self.pend("E1", item)
        self.mine(item)
        start = {p: Path(p).read_bytes() for p in self.snapshot()}
        self.move(0, (item, "E3"))
        done = self.pending(), self.said_file().read_bytes(), self.said_file("E3").read_bytes()
        self.assertEqual((done[0], self.head()), ([("E3", "사용자 말", item)], "E3"))

        def stop_at(n):
            calls = []

            def update(*args, **kw):
                calls.append(1)
                if len(calls) == n:
                    raise L.Fail(3, "여기서 멈춘다")
                return real(*args, **kw)
            return mock.patch.object(L, "update", side_effect=update)

        def full(path, data):
            if str(path) == str(self.said_file()):
                raise OSError(28, "여기서 멈춘다")
            return write(path, data)
        old, new = ("E1", "사용자 말", item), ("E3", "사용자 말", item)
        for name, stop, left in (("새 줄", stop_at(1), [old]), ("옛 줄", stop_at(2), [old, new]), ("받을 파일", None, [old]),
                                 ("옮김 표시", mock.patch.object(U.nofollow_write, "replace_bytes", side_effect=full), [new])):
            with self.subTest(name):
                for path in set(self.snapshot()) - set(start):
                    Path(path).unlink()
                for path, data in start.items():
                    Path(path).write_bytes(data)
                if stop is None:
                    self.said_file("E3").write_bytes(b"\xff")
                    self.assertIn(M.item_key(item), self.move(3, (item, "E3")))
                    self.assertEqual(self.said_file("E3").read_bytes(), b"\xff")
                    self.said_file("E3").unlink()
                else:
                    with stop:
                        self.assertIn(M.item_key(item), self.move(3, (item, "E3")))
                self.assertEqual((self.pending(), self.head()), (left, ""))
                self.move(0, (item, "E3"))
                self.assertEqual((self.pending(), self.said_file().read_bytes(), self.said_file("E3").read_bytes()), done)

    def test_move_from_a_file_it_cannot_read_through(self):
        """옛 파일에 읽지 못한 줄이 있으면 모두 옮겼다고 적지 않는다."""
        item = said("말")
        self.write_said("E1", item)
        self.mine(item)
        self.ledger("claim")
        broken = self.said_file().read_bytes() + b"\n### U-0000 \n"
        self.said_file().write_bytes(broken)
        self.move(3, rest="E3")
        self.assertEqual((self.items("E3"), self.said_file().read_bytes()), ([item], broken))

    def test_move_does_not_follow_links(self):
        item, target = said("말"), self.t / "밖.md"
        target.write_text(self.file("E3")[FOLDER + "E3.said.md"], encoding="utf-8")
        before = target.read_bytes()
        self.write_said("E1", item)
        self.mine(item)
        self.ledger("claim")
        self.said_file("E3").symlink_to(target)
        self.move(3, (item, "E3"))
        self.assertEqual((target.read_bytes(), self.head()), (before, ""))

    def test_full_cycle(self):
        """쌓고 · 올리고 · 머지하고 · 빼고 · 다시 거둬도 줄이 그대로다."""
        item, sent = said(HARD), said("다른 세션이 남긴 말")
        self.pend("E1", item)
        self.mine(item, sent)
        self.commit(self.w, self.file("E3", replace(sent, to="E1")))
        self.collect()
        self.assertEqual(self.pending(), [("E1", "사용자 말", item), ("E1", "사용자 말", sent)])
        self.run_list()
        rows = sorted(self.rows())
        self.post()
        self.path().unlink()
        self.push()
        self.drop(0)
        self.collect()
        self.assertEqual(self.pending(), [])
        self.run_list()
        self.assertEqual(sorted(self.rows()), rows)


TEAM_RM = rm(ALPHA)
TEAM = team_layout.Team(ROADMAPS, ALPHA)
APPROVED = "- spec 승인 · 2026-12-10 · 승인한다"
APPROVED_AGAIN = "- spec 승인 · 2026-12-10 · 고친 설계를 승인한다"


def intent(job: str, *decisions: str) -> str:
    template = (SCRIPTS.parent / "templates" / "team" / "INTENT.md").read_text(encoding="utf-8")
    text = team_files.render_intent(template, job, "epic", TEAM_RM, "가", "원자료 1–2", "안 한다")
    for line in decisions:
        text = text.rstrip("\n") + "\n\n" + line + "\n"
    return text


class Team(test_leader_seat.TeamRepo):
    """새 형식 로드맵의 과제 A1 · A2 — SID 가 표지를 쥔 세션이고 OTHER 는 아니다. 상태 브랜치는 있다."""
    HOLDER, OTHER = test_leader_seat.SID, test_leader_seat.OTHER
    PENDING = TEAM.path(CB.PENDING_FILE)

    def build(self):
        super().build()
        text = (self.w / TEAM_RM).read_text(encoding="utf-8")
        files = {TEAM_RM: re.sub(r"묶음: (A\d)\.md", r"묶음: jobs/\1/sources.md", text), "b.md": BRIEF,
                 TEAM.original: copy_of((SOURCE, "사용자 원문", only6("- **S1** 🗣 말:\n  > 옛 글")),
                                        (SOURCE, "사용자 원문", only6("- **S1** 🗣 말:\n  > 지금 글"))).decode("utf-8")}
        for job in ("A1", "A2"):
            files[TEAM.intent(job)] = intent(job)
            files[TEAM.sources(job)] = team_files.render_sources(job, "이름", ["C1"], {}, "없음", "없음")
        self.put(files)
        self.report = json.dumps(L._status(self.w, TEAM_RM))

    def call(self, cmd: str, epic: str, rc: int, *args) -> str:
        got, out = command(self.w, TEAM_RM, lambda *a: json.loads(self.report), cmd, epic, *args)
        self.assertEqual(got, rc, out)
        return out

    def add(self, epic: str, rc: int, text: str, *args, session: str = "") -> str:
        words = self.t / "words.txt"
        words.write_text(text, encoding="utf-8")
        return self.call("add", epic, rc, "--session", session or self.HOLDER, "--kind", "직접", "--where", "설계 대화",
                         "--when", "2026-12-08 14:32", "--text-file", str(words), *args)

    def list(self, epic: str = "A1", rc: int = 0) -> M.ParsedTable:
        self.out = self.call("list", epic, rc)
        text = (self.w / TEAM.job(epic, "said-table.md")).read_text(encoding="utf-8")
        self.reference = text.partition("\n## 참고\n")[2]
        got = M.parse_table(text)
        self.assertEqual(got.problems, [])
        self.assertEqual(len(got.unread) > 0, rc == 3)
        return got

    def rids(self, epic: str = "A1", rc: int = 0) -> list:
        return sorted(e.row.rid for e in self.list(epic, rc).entries)

    def on_branch(self, ref: str = "refs/heads/", repo=None) -> list:
        """상태 브랜치의 `pending.md` 에 있는 줄."""
        return self.g("show", "%sconductor/%s:%s" % (ref, ALPHA, self.PENDING), repo=repo, check=False).split("\n")

    def here(self) -> list:
        return [M.from_cell(row["글"])[1].text for row in L.load(self.w, TEAM_RM)["쌓인 기록"]]

    def line(self, item: M.Item, epic: str = "A1") -> str:
        return "- %s · 사용자 말 · %s" % (epic, M.to_cell(item))

    def said_file(self, epic: str, *items, **kw) -> dict:
        return {TEAM.job(epic, "said.md"): M.render_file(epic, TEAM_RM, list(items), **kw)}

    def write_said(self, epic: str, *items, base=None) -> Path:
        (rel, text), = self.said_file(epic, *items).items()
        path = (base or self.w) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_paths(self):
        out = self.add("A1", 0, "내 에픽의 말", "--own", "A1", session=self.OTHER)
        path = self.w / TEAM.path("jobs/A1/said.md")
        self.assertIn(TEAM.path("jobs/A1/said.md"), out)
        self.assertEqual([item for _k, item in M.parse_file(path.read_text(encoding="utf-8")).items], [said("내 에픽의 말")])
        self.assertEqual(self.on_branch(), [""])
        self.assertEqual(self.rids(), ["S1#1", rid(said("내 에픽의 말"))])
        self.assertTrue((self.w / TEAM.path("jobs/A1/said-table.md")).is_file())

    def test_post_nothing_makes_no_folder(self):
        """과제 폴더가 없는 작업 트리에서 올릴 말이 없으면 빈 폴더를 만들지 않고, 말이 있으면 만들어 쓴다."""
        shutil.rmtree(str(self.w / TEAM.job("A1")))
        self.call("post", "A1", 0)
        self.assertFalse((self.w / TEAM.job("A1")).exists())
        self.add("A1", 0, "첫 말", "--own", "A1", session=self.OTHER)
        self.assertIn("첫 말", (self.w / TEAM.job("A1", "said.md")).read_text(encoding="utf-8"))

    def test_said_files_in_every_place(self):
        """기본 브랜치 · 에픽 브랜치 · 작업 트리 · 다른 작업 폴더 — 과제 폴더마다 하나인 파일을 어디서든 찾는다."""
        merged, branch, own, side = (said(t) for t in ("기본 브랜치", "가지", "작업 트리", "다른 폴더"))
        self.put(self.said_file("A1", merged))
        self.epic_branch("feature/a2", self.said_file("A2", replace(branch, to="A1"), said("A2 의 말")))
        self.write_said("A1", own)
        self.g("worktree", "add", "-q", "-b", "side", str(self.t / "side"), "trunk")
        self.write_said("A2", replace(side, to="A1"), base=self.t / "side")
        self.write_said("A9", said("없는 과제의 말"))
        U.remember(self.w, TEAM_RM, [branch, own, side])
        self.assertEqual(self.rids(), sorted(["S1#1"] + [rid(i) for i in (merged, branch, own, side)]))
        self.assertIn("A9 1개", self.out)
        self.write_said("A2").write_bytes(b"\xff")
        (self.w / TEAM.job("A9")).joinpath("said.md").unlink()
        (self.w / TEAM.job("A9")).rmdir()
        (self.w / TEAM.job("A9")).symlink_to(self.t / "side")   # 링크는 따라가지 않고, 읽지 않았다고 낸다
        self.assertEqual({place.partition("(")[0] for place, _w, _r in self.list(rc=3).unread}, {"jobs/A2/said.md", "jobs/A9"})

    def test_only_current_original(self):
        table = self.list()
        self.assertEqual([(e.row.rid, e.row.text) for e in table.entries], [("S1#1", "지금 글")])
        (self.w / TEAM.original).write_bytes(b"\xff\n")
        self.assertEqual([place for place, _w, _r in self.list(rc=3).unread], ["original.md"])

    def test_pending_goes_to_branch_and_back(self):
        item = said(HARD)
        out = [self.add("A1", 0, HARD) for _ in range(2)]   # 같은 말을 다시 남겨도 한 줄이다
        self.assertNotEqual(*[o.split("\n")[0] for o in out])
        for lines in (self.on_branch(), self.on_branch(repo=self.o)):
            self.assertEqual(lines, [self.line(item)])
        for o in out:
            self.assertNotIn(CB.NOT_PUSHED, o)
        self.assertEqual(self.here(), [])
        self.assertEqual(self.rids(), sorted(["S1#1"] + [r.rid for r in M.item_rows(M.item_key(item), item, "")]))
        flushed = self.t / "spec.md"
        flushed.write_text("# 설계\n", encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            L.main(["--root", str(self.w), "flush", "--roadmap", TEAM_RM, "--session", self.HOLDER, "--epic", "A1", "--spec", str(flushed)])
        self.assertEqual(self.on_branch(), [self.line(item)])

    def test_word_that_did_not_reach_the_remote(self):
        self.g("remote", "set-url", "origin", str(self.t / "none"))
        for _ in range(2):
            self.assertIn(CB.NOT_PUSHED, self.add("A1", 0, "말"))
        self.assertEqual((self.on_branch(), self.on_branch(repo=self.o)), ([self.line(said("말"))], [""]))
        self.assertEqual(self.rids(), ["S1#1", rid(said("말"))])

    def test_write_that_fails_after_the_commit(self):
        """커밋을 만든 뒤의 오류 — 말은 남았으므로 남기지 않았다고 하지 않는다."""
        real = LS.pending_add

        def late(*args):
            real(*args)
            raise CB.BranchError(1, CB.REMAKE_GAVE_UP)
        with mock.patch.object(LS, "pending_add", side_effect=late):
            out = self.add("A1", 0, "말")
        self.assertIn(CB.REMAKE_GAVE_UP, out)
        self.assertNotIn(str(self.t / "words.txt"), out)
        self.assertEqual(U.known_keys(self.w, TEAM_RM), {M.item_digest(said("말"))})
        machine = L.mpath(self.w, TEAM_RM).parent
        machine.chmod(0o555)   # 브랜치에는 썼고, 그 커밋을 기계 상태에 적지 못한다
        try:
            out = self.add("A1", 0, "둘째")
        finally:
            machine.chmod(0o755)
        self.assertNotIn(str(self.t / "words.txt"), out)
        self.assertEqual(self.on_branch(), [self.line(said("말")), self.line(said("둘째"))])

    def diverge(self) -> None:
        self.foreign_edit("ahead", {self.PENDING: "- A2 · 지휘 기록 · - 남의 줄\n"})
        local = "refs/heads/conductor/" + ALPHA
        commit = self.g("commit-tree", self.g("rev-parse", local + "^{tree}"), "-p", local, "-m", "올리지 못한 커밋")
        self.g("update-ref", local, commit)

    def test_word_that_was_not_kept(self):
        self.diverge()
        before = self.refs()
        self.assertIn(str(self.t / "words.txt"), self.add("A1", 3, "말"))
        with mock.patch.object(LS, "pending_add", return_value=CB.Result(None, False, None, ("쓸 수 없다",))):
            self.assertIn(str(self.t / "words.txt"), self.add("A1", 3, "말"))
        self.assertEqual((self.refs(), self.here(), U.known_keys(self.w, TEAM_RM)), (before, [], set()))

    def drop_branch(self) -> None:
        for repo, refs in ((self.w, ("refs/heads/", "refs/remotes/origin/")), (self.o, ("refs/heads/",))):
            for ref in refs:
                self.g("update-ref", "-d", ref + "conductor/" + ALPHA, repo=repo)

    def test_branch_missing(self):
        self.drop_branch()
        self.assertIn(LS.PENDING_NO_BRANCH, self.add("A1", 0, "말"))
        self.assertEqual(self.here(), ["말"])
        self.assertEqual(self.rids(), ["S1#1", rid(said("말"))])
        CB.ensure(str(self.w), TEAM_RM, self.HOLDER)
        self.assertNotIn(LS.PENDING_NO_BRANCH, self.add("A1", 0, "말"))   # 브랜치가 생긴 뒤에 다시 남겨도 한 번이다
        self.assertEqual((self.here(), self.on_branch()), (["말"], [""]))

    def test_branch_only_on_the_remote(self):
        """로컬에 상태 브랜치가 없는 새 클론 — 원격의 것을 받아 와 거기에 쌓는다. 추적 ref 가 없어도 같다."""
        for text, gone in (("말", ("refs/heads/",)), ("둘째", ("refs/heads/", "refs/remotes/origin/"))):
            with self.subTest(gone):
                for ref in gone:
                    self.g("update-ref", "-d", ref + "conductor/" + ALPHA)
                self.assertNotIn(LS.PENDING_NO_BRANCH, self.add("A1", 0, text))
                self.assertIn(self.line(said(text)), self.on_branch(repo=self.o))
        self.assertEqual(self.here(), [])

    def test_known_branch_that_cannot_be_fetched(self):
        """원격에 있는 상태 브랜치를 받아 오지 못했다 — 이 컴퓨터에 쌓고, 브랜치가 없다고 하지 않는다."""
        self.g("update-ref", "-d", "refs/heads/conductor/" + ALPHA)
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", str(self.t / "none"))
        out = self.add("A1", 0, "말")
        self.assertNotIn(LS.PENDING_NO_BRANCH, out)
        self.assertIn(LS.PENDING_ON_MACHINE, out)
        self.assertEqual((self.here(), self.on_branch(repo=self.o)), (["말"], [""]))
        self.g("remote", "set-url", "origin", url)
        CB.ensure(str(self.w), TEAM_RM, self.HOLDER)   # 까닭이 말하는 대로 하면 다음 말은 브랜치에 쌓인다
        self.assertNotIn(LS.PENDING_ON_MACHINE, self.add("A1", 0, "둘째"))
        self.assertEqual(self.on_branch(), [self.line(said("둘째"))])

    def test_document_fence_takes_a_word_out_of_a_long_list(self):
        """`user-words.md` 의 빼기 블록 — 대기 줄이 많아 `pending` 이 전문을 파일로 내도 그 말을 찾아 뺀다."""
        text = (Path(U.__file__).resolve().parents[1] / "references" / "user-words.md").read_text(encoding="utf-8")
        fence, = [b for b in re.findall(r"```bash\n(.*?)```", text, re.S) if "ROW=" in b]
        for size in (10, L.SCREEN_MAX_BYTES):
            with self.subTest(size):
                word, other = said("뺄 말 %d" % size), said("가" * size)
                L.update(self.w, TEAM_RM, self.HOLDER, lambda d: d.__setitem__("쌓인 기록", [
                    {"에픽": "A1", "절": "사용자 말", "글": M.to_cell(i)} for i in (other, word)]))
                code = fence
                for name, value in (("<SD>", str(Path(U.__file__).resolve().parents[1])), ("<로드맵>", TEAM_RM), ("<그 에픽>", "A1"),
                                    ("<열쇠>", M.item_key(word)), ("<세션>", self.HOLDER)):
                    code = code.replace(name, value)
                got = subprocess.run(["bash", "-c", code], cwd=str(self.w), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                self.assertEqual(got.returncode, 0, got.stdout.decode("utf-8"))
                self.assertEqual(self.here(), [other.text])

    def test_both_places_are_read(self):
        self.add("A1", 0, "브랜치의 말")
        L.update(self.w, TEAM_RM, self.HOLDER, lambda d: d["쌓인 기록"].extend(
            {"에픽": "A1", "절": "사용자 말", "글": M.to_cell(said(t))} for t in ("이 컴퓨터의 말", "브랜치의 말")))
        U.remember(self.w, TEAM_RM, [said("이 컴퓨터의 말")])
        self.assertEqual(self.rids(), sorted(["S1#1", rid(said("브랜치의 말")), rid(said("이 컴퓨터의 말"))]))

    def test_foreign_row_never_becomes_mine(self):
        item, key = said("남이 올린 말"), M.item_key(said("남이 올린 말"))
        commit = self.foreign_edit("other", {self.PENDING: self.line(item) + "\n"})
        for confirmed in (False, True):
            with self.subTest(confirmed=confirmed):
                self.assertEqual(self.rids(), ["S1#1"])
                self.assertIn(item.text, self.reference)
                self.assertIn(key, self.out)
                if not confirmed:
                    rc, out = self.ls("confirm", "--roadmap", TEAM_RM, "--session", self.HOLDER, "--confirmed", commit)
                    self.assertEqual(rc, 0, out)
        self.assertEqual(LS.pending_rows(str(self.w), TEAM_RM)[1], [])   # 정말 확인한 끝이다
        self.call("add", "A1", 0, "--session", self.HOLDER, "--confirm", key)
        self.assertEqual(self.rids(), sorted(["S1#1", rid(item)]))

    def test_unreadable_branch(self):
        self.add("A1", 0, "말")
        rows = LS.pending_rows(str(self.w), TEAM_RM)[0]
        with mock.patch.object(LS, "pending_rows", return_value=(rows, None, 0)):
            table = self.list(rc=3)
        self.assertEqual(len(table.unread), 1)
        self.assertEqual(sorted(e.row.rid for e in table.entries), ["S1#1", rid(said("말"))])
        self.foreign_edit("other", {self.PENDING: self.line(said("말")) + "\n꼴이 틀린 줄\n"})
        self.assertEqual(self.rids(rc=3), ["S1#1", rid(said("말"))])
        blob = self.g("rev-parse", "refs/remotes/origin/conductor/%s:%s" % (ALPHA, self.PENDING))
        (self.w / ".git" / "objects" / blob[:2] / blob[2:]).unlink()
        self.rids(rc=3)

    def test_malformed_lines_that_were_read(self):
        """꼴이 틀린 줄에 적은 「직접 읽음」 은 다른 줄이 더해져도 이어지고, 틀린 줄이 바뀌면 이어지지 않는다."""
        def bad(name, line):
            self.foreign_edit(name, {self.PENDING: line + "\n"})
        bad("one", "꼴이 틀린 줄")
        (place, why, _read), = self.list(rc=3).unread
        path = self.w / TEAM.job("A1", "said-table.md")
        path.write_text(path.read_text(encoding="utf-8").replace(why, why + " · 직접 읽음: 읽었다"), encoding="utf-8")
        CB.ensure(str(self.w), TEAM_RM, self.HOLDER)
        self.add("A2", 0, "다른 에픽의 말")
        self.assertIn(self.line(said("다른 에픽의 말"), "A2"), self.on_branch())
        self.assertEqual(self.list(rc=3).unread, [(place, why, "읽었다")])
        with mock.patch.object(LS, "pending_rows", return_value=([], None, 0)):   # 재지 못한 것은 따로 읽지 못한 출처다
            self.assertEqual(sorted(read for _p, _w, read in self.list(rc=3).unread), ["", "읽었다"])
        bad("two", "다르게 틀린 줄")
        self.assertEqual([read for _p, _w, read in self.list(rc=3).unread], [""])

    def test_diverged_branch(self):
        """갈라진 끝 가운데 하나라도 옮겨 가면 앞서 적은 「직접 읽음」 이 이어지지 않는다."""
        self.diverge()
        (place, why, _read), = self.list(rc=3).unread
        path = self.w / TEAM.job("A1", "said-table.md")
        path.write_text(path.read_text(encoding="utf-8").replace(why, why + " · 직접 읽음: 읽었다"), encoding="utf-8")
        self.assertEqual(self.list(rc=3).unread, [(place, why, "읽었다")])
        self.foreign_edit("again", {self.PENDING: "- A2 · 지휘 기록 · - 또 남의 줄\n"})
        self.assertEqual([read for _p, _w, read in self.list(rc=3).unread], [""])

    def said_items(self, epic: str) -> list:
        return [item for _key, item in M.parse_file((self.w / TEAM.job(epic, "said.md")).read_bytes().decode("utf-8")).items]

    def test_post_team(self):
        """상태 브랜치의 말과, 브랜치가 생기기 전에 이 컴퓨터에 쌓은 말이 모두 파일로 간다."""
        early, late, merged, sent, foreign = said("브랜치 전"), said(HARD), said("머지됨"), said("A2 에서 보냄"), said("남의 말")
        self.drop_branch()
        self.add("A1", 0, early.text)
        CB.ensure(str(self.w), TEAM_RM, self.HOLDER)
        self.add("A1", 0, late.text)
        self.put(self.said_file("A1", merged))
        self.epic_branch("feature/a2", self.said_file("A2", replace(sent, to="A1"), replace(foreign, to="A1")))
        U.remember(self.w, TEAM_RM, [sent])
        (self.w / TEAM.job("A1", "said.md")).unlink()   # 기본 브랜치에만 있는 말
        rows = self.rids()
        refs, branch = self.refs(), self.on_branch()
        self.assertIn(M.item_key(foreign), self.call("post", "A1", 0))
        self.assertCountEqual(self.said_items("A1"), [early, late, merged, sent])
        data = (self.w / TEAM.job("A1", "said.md")).read_bytes()
        self.call("post", "A1", 0)
        self.assertEqual((self.w / TEAM.job("A1", "said.md")).read_bytes(), data)
        self.assertEqual((self.refs(), self.on_branch(), self.here()), (refs, branch, [early.text]))
        self.assertEqual(self.rids(), rows)

    def test_post_after_both_sides_appended_team(self):
        both, right = said("둘 다"), said("오른쪽")
        path = self.write_said("A1", both)
        text = path.read_text(encoding="utf-8")
        entry = text[text.index("\n### "):]
        U.remember(self.w, TEAM_RM, [both, right])
        path.write_text(text + entry + entry.replace("둘 다", "바꾼 글"), encoding="utf-8")
        self.assertIn(M.item_key(both), self.call("post", "A1", 3))
        self.assertEqual(path.read_text(encoding="utf-8"), text + entry.replace("둘 다", "바꾼 글"))

    def test_post_with_a_diverged_branch(self):
        self.write_said("A2", replace(said("보낸 말"), to="A1"))
        U.remember(self.w, TEAM_RM, [said("보낸 말")])
        self.diverge()
        self.assertIn(U.ON_BRANCH, self.call("post", "A1", 3))
        self.assertEqual(self.said_items("A1"), [said("보낸 말")])

    def test_collect_team(self):
        """상태 브랜치에 한 번 쌓이고 원격까지 간다. 이 컴퓨터에만 쌓여 있던 말은 다시 더하지 않는다."""
        item, local, foreign = said(HARD), said("이 컴퓨터에 쌓은 말"), said("남의 말")
        self.put(self.said_file("A1", replace(item, to="A2")))
        self.write_said("A1", *(replace(i, to="A2") for i in (item, local, foreign)))
        U.remember(self.w, TEAM_RM, [local])
        L.update(self.w, TEAM_RM, self.HOLDER, lambda d: d["쌓인 기록"].append({"에픽": "A2", "절": "사용자 말", "글": M.to_cell(local)}))
        self.call("collect", "", 2, "--session", self.OTHER)
        self.assertEqual(self.on_branch(), [""])
        self.assertIn(M.item_key(foreign), self.call("collect", "", 0, "--session", self.HOLDER))
        for lines in (self.on_branch(), self.on_branch(repo=self.o)):
            self.assertEqual(lines, [self.line(item, "A2")])
        refs = self.refs()
        self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual((self.refs(), self.here()), (refs, [local.text]))
        self.assertEqual(U.known_keys(self.w, TEAM_RM), {M.item_digest(local)})

    def test_collect_team_that_stops_halfway(self):
        """하나를 쌓은 뒤 쓰지 못하면 3 이고, 쌓은 것과 못 쌓은 것을 갈라 낸다."""
        first, second = said("첫 말", when="2026-12-01 10:00"), said("둘째 말", when="2026-12-02 10:00")
        self.write_said("A1", replace(second, to="A2"), replace(first, to="A2"))
        U.remember(self.w, TEAM_RM, [first, second])
        real, refused = LS.pending_add, CB.Result(None, False, None, ("쓸 수 없다",))
        with mock.patch.object(LS, "pending_add", side_effect=lambda *a: real(*a) if "첫 말" in a[3]["글"] else refused):
            out = self.call("collect", "", 3, "--session", self.HOLDER)
        self.assertEqual(self.on_branch(), [self.line(first, "A2")])
        self.assertLess(out.index(M.item_key(first)), out.index(M.item_key(second)))
        self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual(self.on_branch(), [self.line(first, "A2"), self.line(second, "A2")])

    def test_collect_with_a_diverged_branch(self):
        """갈라진 끝에 이미 있는 말은 거뒀다고 하지 않고, 없는 말은 쌓지 못했다고 낸다."""
        there, new = said("이미 쌓인 말"), said("새 말")
        self.add("A2", 0, there.text)
        self.diverge()
        self.write_said("A1", replace(there, to="A2"), replace(new, to="A2"))
        U.remember(self.w, TEAM_RM, [new])
        refs = self.refs()
        out = self.call("collect", "", 3, "--session", self.HOLDER)
        self.assertEqual((self.refs(), self.here()), (refs, []))
        self.assertIn(M.item_key(new), out)
        self.assertNotIn(M.item_key(there), out)

    def drop(self, rc: int, epic: str = "A1", *args) -> str:
        return self.call("drop", epic, rc, "--session", self.HOLDER, *args)

    def both_places(self, *items) -> None:
        """상태 브랜치와 이 컴퓨터에 함께 쌓인 A1 의 말."""
        for item in items:
            self.add("A1", 0, item.text)
        L.update(self.w, TEAM_RM, self.HOLDER, lambda d: d["쌓인 기록"].extend(
            {"에픽": "A1", "절": "사용자 말", "글": M.to_cell(i)} for i in items))

    def test_drop_from_both_places(self):
        item, left = said(HARD), said("머지되지 않은 말")
        self.both_places(item, left)
        self.put(self.said_file("A1", item))
        rows = self.rids()
        self.assertIn(M.item_key(left), self.drop(1))
        self.assertEqual((self.here(), self.on_branch(), self.on_branch(repo=self.o)), ([left.text], [self.line(left)], [self.line(left)]))
        self.assertEqual(self.rids(), rows)

    def test_drop_that_did_not_finish(self):
        """상태 브랜치에서 빼지 못했으면 뺐다고 하지 않는다. 뺀 커밋을 올리지 못했으면 그렇다고 낸다."""
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        with mock.patch.object(LS, "pending_drop", return_value=CB.Result(None, False, None, ("쓸 수 없다",))):
            self.assertIn(M.item_key(item), self.drop(3))
        self.assertEqual(self.on_branch(), [self.line(item)])
        hook = self.o / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        self.assertIn(CB.NOT_PUSHED, self.drop(0))
        self.assertEqual((self.here(), self.on_branch(), self.on_branch(repo=self.o)), ([], [""], [self.line(item)]))

    def fresh_clone(self, tracked: bool) -> None:
        """로컬 상태 브랜치가 없는 새 클론. `tracked` 가 아니면 기본 브랜치만 받는 클론이라 추적 ref 도 생기지 않는다."""
        if not tracked:
            self.g("config", "remote.origin.fetch", "+refs/heads/trunk:refs/remotes/origin/trunk")
            self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
        self.g("update-ref", "-d", "refs/heads/conductor/" + ALPHA)

    def places(self) -> tuple:
        return self.here(), self.on_branch(repo=self.o)

    @contextmanager
    def silent_remote(self):
        """`ls-remote` 만 답하지 않는 원격 → 부른 횟수를 셀 목록."""
        real, asked = CB.git, []

        def git(root, *args, **kw):
            if args[0] != "ls-remote":
                return real(root, *args, **kw)
            asked.append(args)
            return 128, "", "fatal: unable to access"
        with mock.patch.object(CB, "git", git):
            yield asked

    def test_drop_in_a_fresh_clone(self):
        """로컬에 상태 브랜치가 없어도 원격에서 받아 두 자리에서 뺀다."""
        for text, tracked in (("말", True), ("둘째", False)):
            with self.subTest(tracked=tracked):
                item, left = said(text), said("머지되지 않은 " + text)
                self.both_places(item, left)
                self.put(self.said_file("A1", item))
                self.fresh_clone(tracked)
                self.assertNotIn(CB.NOT_PUSHED, self.drop(1))
                self.assertEqual((item.text in self.here(), self.line(item) in self.on_branch(repo=self.o)), (False, False))
                self.assertEqual((left.text in self.here(), self.line(left) in self.on_branch(repo=self.o)), (True, True))

    def test_drop_that_cannot_reach_the_branch(self):
        """원격에 있는 것을 아는데 받지 못하면 아무것도 바꾸지 않는다. 있는지 모르면 이 컴퓨터의 줄만 빼고 그렇다고 낸다."""
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        self.fresh_clone(True)
        with self.silent_remote():
            self.assertIn(LS.PENDING_UNTOUCHED, self.drop(3))
        self.assertEqual(self.places(), ([item.text], [self.line(item)]))
        self.fresh_clone(False)
        with self.silent_remote():
            out = self.drop(0)
        self.assertIn(LS.PENDING_MACHINE_ONLY, out)
        self.assertNotIn(CB.NOT_PUSHED, out)
        self.assertEqual(self.places(), ([], [self.line(item)]))

    def test_drop_without_a_branch(self):
        """원격에도 상태 브랜치가 없다 — 이 컴퓨터의 줄만 다루고, 브랜치를 만들지 않는다."""
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        self.drop_branch()
        refs, out = self.refs(), self.drop(0)
        for told in (LS.PENDING_MACHINE_ONLY, CB.NOT_PUSHED):
            self.assertNotIn(told, out)
        self.assertEqual((self.here(), self.refs()), ([], refs))

    def deleted_on_the_remote(self) -> str:
        """원격에서 상태 브랜치가 지워졌고 이 레포에는 옛 추적 ref 만 남았다 → 그 추적 ref 의 끝."""
        self.g("update-ref", "-d", "refs/heads/conductor/" + ALPHA)
        self.g("update-ref", "-d", "refs/heads/conductor/" + ALPHA, repo=self.o)
        return self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA)

    def assert_still_deleted(self, tracked: str) -> None:
        """옛 추적 ref 는 그대로고, 상태 브랜치를 다시 만들지 않았다."""
        self.assertEqual(self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA), tracked)
        for repo in (self.w, self.o):
            self.assertEqual(self.g("for-each-ref", "refs/heads/conductor/", repo=repo), "")

    def test_drop_with_an_old_tracking_ref(self):
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        tracked = self.deleted_on_the_remote()
        out = self.drop(0)
        self.assertIn(M.item_key(item), out)
        self.assertNotIn(LS.NO_STATE_BRANCH, out)
        self.assertEqual(self.here(), [])
        self.assert_still_deleted(tracked)

    def test_words_left_only_in_an_old_tracking_ref(self):
        """상태 브랜치에만 쌓였던 말 — 다루지 않지만, 남아 있다고 말한다. 알린 명령으로 그 글이 보인다."""
        items = said("말"), said("둘째 말")
        for item in items:
            self.add("A1", 0, item.text)
        tracked = self.deleted_on_the_remote()
        told = U.OLD_COPY_LEFT % ("A1", 2, TEAM_RM, "A1")
        for cmd, epic, args in (("move", "", ("--from", "A1", "--rest-to", "A2")), ("drop", "A1", ())):
            with self.subTest(cmd):
                out = self.call(cmd, epic, 0, "--session", self.HOLDER, *args)
                self.assertEqual(out.count(told), 1, out)
        out = self.call("move", "", 2, "--session", self.HOLDER, "--from", "A1", "--to", M.item_key(items[0]) + "=A2")
        self.assertEqual(out.count(told), 1, out)
        self.assertEqual(self.here(), [])
        self.assert_still_deleted(tracked)
        script = str(Path(U.__file__).with_name("conductor_ledger.py"))
        shown = subprocess.run([sys.executable, script, *shlex.split(told.rpartition("conductor_ledger.py ")[2])], cwd=str(self.w),
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(shown.returncode, 0)
        for item in items:
            self.assertIn(M.to_cell(item), shown.stdout.decode("utf-8"))

    def test_old_tracking_ref_without_words(self):
        """그 에픽의 말이 없거나 다른 자리에도 있으면 말하지 않는다. 읽지 못했으면 없다고 하지 않고 그렇다고 말한다."""
        self.add("A2", 0, "다른 에픽의 말")
        self.both_places(said("두 자리의 말"))
        self.deleted_on_the_remote()
        runs = (("drop", "A1", ()), ("move", "", ("--from", "A1", "--rest-to", "A2")))
        marks = [text.partition("%s")[0] for text in (U.OLD_COPY_LEFT, U.OLD_COPY_UNREAD)]
        real, unread = U._read_tree, []

        def broken(top, commit, rel):
            if rel != self.PENDING:
                return real(top, commit, rel)
            unread.append(rel)
            return None, "시험"
        for cmd, epic, args in runs:
            with self.subTest(cmd, unread=True), mock.patch.object(U, "_read_tree", broken):
                out = self.call(cmd, epic, 1 if cmd == "drop" else 0, "--session", self.HOLDER, *args)
                self.assertEqual([out.count(m) for m in marks], [0, 1], out)
        self.assertEqual(len(unread), 2)
        for cmd, epic, args in runs:
            with self.subTest(cmd):
                out = self.call(cmd, epic, 0, "--session", self.HOLDER, *args)
                self.assertEqual([out.count(m) for m in marks], [0, 0], out)

    def test_collect_with_an_old_tracking_ref(self):
        """원격에서 지워진 상태 브랜치의 옛 기록에만 있는 말은 쌓여 있는 것이 아니다. 원격을 보지 못하면 쌓여 있다고 하지 않는다."""
        item = said("말")
        self.add("A2", 0, item.text)
        self.write_said("A1", replace(item, to="A2"))
        self.g("update-ref", "-d", "refs/heads/conductor/" + ALPHA)
        with self.silent_remote() as asked:
            out = self.call("collect", "", 3, "--session", self.HOLDER)
        self.assertEqual((len(asked), self.here()), (1, []))
        self.assertIn("이미 쌓여 있던 말 0개", out)
        self.assertRegex(out, r"(?m)^- %s → A2 — .*확인하지 못했다$" % M.item_key(item))
        tracked = self.deleted_on_the_remote()
        out = self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual(self.here(), [item.text], out)
        self.assert_still_deleted(tracked)
        self.assertIn("이미 쌓여 있던 말 1개", self.call("collect", "", 0, "--session", self.HOLDER))   # 이제 이 컴퓨터에 쌓여 있다

    def test_collect_in_a_fresh_clone(self):
        """짝 — 상태 브랜치가 원격에 있으면 받아 둔 기록의 말은 이미 쌓여 있는 것이다."""
        item = said("말")
        self.add("A2", 0, item.text)
        self.write_said("A1", replace(item, to="A2"))
        self.fresh_clone(True)
        self.assertIn("이미 쌓여 있던 말 1개", self.call("collect", "", 0, "--session", self.HOLDER))
        self.assertEqual((self.here(), self.on_branch(repo=self.o)), ([], [self.line(item, "A2")]))

    def both_removals(self, item) -> tuple:
        """쌓인 기록에서 `item` 을 빼는 두 명령."""
        return (("drop", "A1", ()), ("move", "", ("--from", "A1", "--to", M.item_key(item) + "=A2")))

    def moving(self, *_args, **_kw):
        why = "끝이 계속 바뀐다"
        raise CB.BranchError(3, branch_tip.Reason(why + " — 잠시 뒤 다시 돈다", why))

    @contextmanager
    def blind_after(self, error):
        """상태 브랜치에서 빼다가 `error` 로 실패하고, 그 뒤로 쌓인 기록을 다시 읽지 못한다. 못 읽는 까닭에도 다시 돌리라는 말이 붙어 있다."""
        why = "두 끝이 갈라졌다"
        unread = mock.patch.object(CB, "seen_tip", return_value=(None, branch_tip.Reason(why + " — 맞춘 뒤 다시 돈다", why)))

        def fail(*_args, **_kw):
            unread.start()
            raise error
        try:
            with mock.patch.object(LS, "pending_drop", side_effect=fail):
                yield
        finally:
            mock.patch.stopall()

    def test_failed_removal_that_cannot_be_read_again(self):
        """상태 브랜치에서 빼다가 실패했고 쌓인 기록도 다시 읽지 못했다 — 두 까닭은 내고, 다시 부르라고는 하지 않는다."""
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        self.assertRegex("같은 명령을 다시 부른다", RERUN)   # 양성 대조
        for error, why in ((CB.BranchError(3, branch_tip.Reason("끝이 계속 바뀐다 — 잠시 뒤 다시 돈다", "끝이 계속 바뀐다")), "끝이 계속 바뀐다"),
                           (OSError(28, "No space left on device"), "No space left on device")):
            for cmd, epic, args in self.both_removals(item):
                with self.subTest(cmd, error=type(error).__name__):
                    with self.blind_after(error):
                        out = self.call(cmd, epic, 3, "--session", self.HOLDER, *args)
                    self.assertIn(why, out)
                    self.assertIn("두 끝이 갈라졌다", out)
                    self.assertRegex(out, r"(?m)^- %s " % M.item_key(item))   # 빠졌는지 모르는 말의 이름을 낸다
                    self.assertNotRegex(out, RERUN)
                    self.assertIn(self.line(item), self.on_branch())

    def test_move_whose_new_line_was_kept_by_a_failed_write(self):
        """새 줄은 쓰다가 난 오류 뒤에도 남았고, 옛 줄이 빠졌는지는 모른다 — 새 줄에 붙은 까닭에서도 다시 돌리라는 말을 뗀다."""
        item = said("말")
        self.add("A1", 0, item.text)
        self.put(self.said_file("A1", item))
        add = LS.pending_add

        def added(*args, **kw):
            add(*args, **kw)
            self.moving()
        _cmd, epic, args = self.both_removals(item)[1]
        with mock.patch.object(LS, "pending_add", side_effect=added), self.blind_after(OSError(28, "No space left on device")):
            out = self.call("move", epic, 3, "--session", self.HOLDER, *args)
        self.assertIn(self.line(item, "A2"), self.on_branch())
        self.assertIn("끝이 계속 바뀐다", out)
        self.assertNotRegex(out, RERUN)

    def test_failed_removal_that_changed_nothing(self):
        """짝 — 남은 것을 읽었으면 까닭에 붙어 온 안내를 그대로 낸다."""
        item = said("말")
        self.add("A1", 0, item.text)
        self.put(self.said_file("A1", item))
        for cmd, epic, args in self.both_removals(item):
            with self.subTest(cmd), mock.patch.object(LS, "pending_drop", side_effect=self.moving):
                out = self.call(cmd, epic, 3, "--session", self.HOLDER, *args)
                self.assertRegex(out, RERUN)
                self.assertIn("빼지 못했다: " + U.ON_BRANCH, out)

    def test_drop_that_could_not_write_the_branch(self):
        """상태 브랜치에 쓰지 못했다 — 뺀 커밋이 없으므로 그 커밋이 안 올라왔다고 하지 않는다."""
        item = said("말")
        self.add("A1", 0, item.text)
        self.put(self.said_file("A1", item))
        tip = self.g("rev-parse", "refs/heads/conductor/" + ALPHA)
        self.g("update-ref", "refs/heads/conductor/" + ALPHA, tip + "~1")   # 원격에만 그 줄이 있다
        with mock.patch.object(LS, "pending_drop", side_effect=CB.BranchError(3, "쓸 수 없다")):
            self.assertNotIn(CB.NOT_PUSHED, self.drop(3))
        self.assertEqual(self.on_branch(repo=self.o), [self.line(item)])

    def test_drop_with_a_diverged_branch(self):
        item = said("말")
        self.both_places(item)
        self.put(self.said_file("A1", item))
        self.diverge()
        refs = self.refs()
        self.drop(3)
        self.assertEqual((self.refs(), self.here()), (refs, [item.text]))

    def test_drop_after_the_design_team(self):
        """`INTENT.md` 에 승인이 처음 적힌 커밋의 표를 본다. 합친 커밋만 남으면 어느 말을 승인받았는지 모른다 —
        `INTENT.md` 는 설계 전부터 있으므로 설계문서가 부모에 있는지로 가린다."""
        at, late = said("승인 때 있던 말"), said("늦은 말")
        table = TEAM.job("A1", "said-table.md")
        self.epic_branch("feature/a1", {TEAM.design("A1"): "# 설계\n"}, push=False)
        self.g("checkout", "-q", "feature/a1")
        for files in ({TEAM.intent("A1"): intent("A1", APPROVED), table: table_text("A1", TEAM_RM, at), **self.said_file("A1", at)},
                      {table: table_text("A1", TEAM_RM, at, late), **self.said_file("A1", at, late)}):
            for rel, text in files.items():
                (self.w / rel).write_text(text, encoding="utf-8")
            self.g("add", "-A")
            self.g("commit", "-qm", "files")
        self.g("checkout", "-q", "trunk")
        self.g("merge", "-q", "--squash", "feature/a1")
        self.g("commit", "-qm", "squash")
        self.g("push", "-q", "origin", "trunk")
        for item in (at, late):
            self.add("A1", 0, item.text)
        tip = self.g("rev-parse", "feature/a1")
        self.g("branch", "-qD", "feature/a1")
        self.assertIn(M.item_key(late), self.drop(3))
        self.assertEqual(self.on_branch(), [self.line(at), self.line(late)])
        self.g("branch", "-q", "feature/a1", tip)
        self.assertIn(M.item_key(late), self.drop(1))
        self.assertEqual(self.on_branch(), [self.line(late)])

    def approved_twice(self, *commits, squash: int = 0) -> None:
        """과제 A1 의 커밋들을 차례로 올려 머지한다. `squash` 는 끝에서부터 한 커밋으로 합칠 수다."""
        self.epic_branch("feature/a1", {TEAM.design("A1"): "# 설계\n\n본문 하나\n"}, push=False)
        self.g("checkout", "-q", "feature/a1")
        for files in commits:
            for rel, text in files.items():
                (self.w / rel).write_text(text, encoding="utf-8")
            self.g("add", "-A")
            self.g("commit", "-qm", "files")
        if squash:
            self.g("reset", "-q", "--soft", "HEAD~%d" % squash)
            self.g("commit", "-qm", "squash")
        self.g("checkout", "-q", "trunk")
        self.g("merge", "-q", "--no-ff", "-m", "merge", "feature/a1")
        self.g("push", "-q", "origin", "trunk")
        self.g("branch", "-qD", "feature/a1")

    def reapproval(self, *words) -> list:
        """승인 → 말을 더 받아 설계를 고침 → 다시 승인 → 그 뒤의 말. 커밋마다의 파일."""
        at, between, late = words
        table, said_of = TEAM.job("A1", "said-table.md"), lambda *items: self.said_file("A1", *items)
        return [{table: table_text("A1", TEAM_RM, at), **said_of(at)},
                {TEAM.intent("A1"): intent("A1", APPROVED)},
                {TEAM.design("A1"): "# 설계\n\n본문 둘\n", table: table_text("A1", TEAM_RM, at, between), **said_of(at, between)},
                {TEAM.intent("A1"): intent("A1", APPROVED, APPROVED_AGAIN)},
                {table: table_text("A1", TEAM_RM, at, between, late), **said_of(at, between, late)}]

    def test_drop_words_a_later_approval_had(self):
        """설계를 고쳐 다시 승인받았으면 그 승인 때의 표에 있던 말도 뺀다. 그 뒤에 더한 말은 남는다."""
        words = said("승인 때 있던 말"), said("다시 승인받을 때 있던 말"), said("그 뒤의 말")
        self.approved_twice(*self.reapproval(*words))
        for item in words:
            self.add("A1", 0, item.text)
        self.assertIn(M.item_key(words[2]), self.drop(1))
        self.assertEqual(self.on_branch(), [self.line(words[2])])

    def test_drop_when_a_later_approval_was_squashed(self):
        """고친 설계 · 다시 승인 · 그 뒤의 말이 한 커밋으로 합쳐졌으면 그 커밋의 표로는 승인받은 말을 가리지 못한다."""
        words = said("승인 때 있던 말"), said("다시 승인받을 때 있던 말"), said("그 뒤의 말")
        self.approved_twice(*self.reapproval(*words), squash=3)
        for item in words:
            self.add("A1", 0, item.text)
        out = self.drop(1)
        for item in words[1:]:
            self.assertIn(M.item_key(item), out)
        self.assertEqual(self.on_branch(), [self.line(words[1]), self.line(words[2])])

    def test_drop_when_only_the_later_approval_and_later_words_were_squashed(self):
        """다시 승인과 그 뒤의 말만 한 커밋이면 설계 본문은 부모와 같다 — 승인 앞의 표에 있던 말만 뺀다."""
        words = said("승인 때 있던 말"), said("다시 승인받을 때 있던 말"), said("그 뒤의 말")
        self.approved_twice(*self.reapproval(*words), squash=2)
        for item in words:
            self.add("A1", 0, item.text)
        self.assertIn(M.item_key(words[2]), self.drop(1))
        self.assertEqual(self.on_branch(), [self.line(words[2])])

    def test_drop_does_not_take_a_decision_line_for_an_approval(self):
        """승인을 말하는 `결정` 줄은 다시 승인이 아니다."""
        words = said("승인 때 있던 말"), said("다시 승인받을 때 있던 말"), said("그 뒤의 말")
        note = "- 결정 · 2026-12-30 · 「쌓인 고침을 반영해 spec 을 다시 승인받았다」"
        self.assertTrue(roadmap_model.approval_in([note]))   # 느슨한 꼴로는 승인으로 읽히는 줄이다
        self.approved_twice(*self.reapproval(*words), {TEAM.intent("A1"): intent("A1", APPROVED, APPROVED_AGAIN, note)})
        for item in words:
            self.add("A1", 0, item.text)
        self.assertIn(M.item_key(words[2]), self.drop(1))
        self.assertEqual(self.on_branch(), [self.line(words[2])])

    def test_move_team(self):
        item, other = said(HARD), said("둘째 말")
        self.both_places(item, other)
        old = self.write_said("A1", item)
        args = ("--session", self.HOLDER, "--from", "A1", "--to", M.item_key(item) + "=A2")
        for result in (CB.Result(None, False, None, ("쓸 수 없다",)), CB.Result("0" * 40, True, None, ())):   # 뒤의 것은 썼다고 하나 줄이 없다
            with mock.patch.object(LS, "pending_add", return_value=result):
                self.assertIn(M.item_key(item), self.call("move", "", 3, *args))
            self.assertEqual(self.on_branch(), [self.line(item), self.line(other)])
        self.assertEqual((self.here(), self.said_items("A2"), M.parse_file(old.read_text(encoding="utf-8")).moved_to), ([item.text, other.text], [item], ""))
        self.call("move", "", 0, *args)
        for lines in (self.on_branch(), self.on_branch(repo=self.o)):
            self.assertEqual(lines, [self.line(other), self.line(item, "A2")])
        self.assertEqual((self.here(), self.said_items("A2"), M.parse_file(old.read_text(encoding="utf-8")).moved_to), ([other.text], [item], "A2"))
        refs = self.refs()
        self.call("move", "", 0, *args)
        self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual(self.refs(), refs)

    def test_move_in_a_fresh_clone(self):
        """받아 온 상태 브랜치에서 새 줄을 쌓고 옛 줄을 뺀다. 원격에 있는 것을 아는데 받지 못하면 새 줄도 쌓지 않는다."""
        item, other = said("말"), said("둘째 말")
        self.both_places(item, other)
        args = ("--session", self.HOLDER, "--from", "A1", "--rest-to", "A2")
        self.fresh_clone(True)
        before = self.places()
        with self.silent_remote():
            self.assertIn(LS.PENDING_UNTOUCHED, self.call("move", "", 3, *args))
        self.assertEqual((self.places(), (self.w / TEAM.job("A2", "said.md")).exists()), (before, False))
        self.assertNotIn(CB.NOT_PUSHED, self.call("move", "", 0, *args))
        self.assertEqual(self.places(), ([], [self.line(item, "A2"), self.line(other, "A2")]))

    def test_move_with_an_old_tracking_ref(self):
        """원격에서 지워진 상태 브랜치 — 기계 상태의 줄만 옮기고 끝난다. 다시 불러도 같다."""
        item = said("말")
        self.both_places(item)
        tracked = self.deleted_on_the_remote()
        for _again in range(2):
            out = self.call("move", "", 0, "--session", self.HOLDER, "--from", "A1", "--rest-to", "A2")
            self.assertNotIn(LS.NO_STATE_BRANCH, out)
            self.assertEqual([(r["에픽"], r["글"]) for r in L.load(self.w, TEAM_RM)["쌓인 기록"]], [("A2", M.to_cell(item))])
        self.assert_still_deleted(tracked)

    def adopted(self, out: str) -> int:
        """받아 왔다는 줄의 수."""
        return out.count(CB.ADOPTED.partition("%s")[0] + CB.branch_of(ALPHA))

    def test_adopted_branch_is_told_once(self):
        """말을 여럿 다뤄도 한 번이다."""
        items = said("말"), said("둘째 말")
        self.write_said("A1", *(replace(i, to="A2") for i in items))
        U.remember(self.w, TEAM_RM, items)
        for cmd, epic, args in (("collect", "", ()), ("move", "", ("--from", "A2", "--rest-to", "A1")), ("drop", "A1", ())):
            with self.subTest(cmd):
                self.fresh_clone(True)
                out = self.call(cmd, epic, 1 if cmd == "drop" else 0, "--session", self.HOLDER, *args)
                self.assertEqual(self.adopted(out), 1, out)
        self.fresh_clone(True)
        self.assertEqual(self.adopted(self.add("A1", 0, "셋째 말")), 1)

    def test_adopted_branch_is_told_on_failure(self):
        """받아 온 뒤 거절되거나 실패해도 로컬에 상태 브랜치가 생긴 것을 말한다."""
        item = said("말")
        self.add("A1", 0, item.text)
        self.fresh_clone(True)
        wrong = self.call("move", "", 2, "--session", self.HOLDER, "--from", "A1", "--to", "U-00000000=A2")
        self.assertEqual(self.adopted(wrong), 1, wrong)
        for step, run in (("_need_open", lambda: self.drop(3)), ("_to_ledger", lambda: self.add("A1", 3, "다른 말"))):
            for exc in (L.Fail(3, "시험"), RuntimeError("시험")):
                with self.subTest(step, exc=type(exc).__name__):
                    self.fresh_clone(True)
                    with mock.patch.object(U, step, side_effect=exc):
                        out = run()
                    self.assertEqual(self.adopted(out), 1, out)
                    self.assertEqual(self.on_branch(), [self.line(item)])

    def test_remote_is_asked_once(self):
        """`collect` · `move` 가 말을 여럿 다뤄도 답하지 않는 원격을 한 번만 기다린다."""
        items = said("말"), said("둘째 말")
        self.write_said("A1", *(replace(i, to="A2") for i in items))
        U.remember(self.w, TEAM_RM, items)
        self.fresh_clone(False)
        for cmd, args, epic in (("collect", (), "A2"), ("move", ("--from", "A2", "--rest-to", "A1"), "A1")):
            with self.subTest(cmd), self.silent_remote() as asked:
                out = self.call(cmd, "", 0, "--session", self.HOLDER, *args)
                self.assertEqual(len(asked), 1)
                self.assertEqual([r["에픽"] for r in L.load(self.w, TEAM_RM)["쌓인 기록"]], [epic] * 2)
        self.assertIn(LS.PENDING_MACHINE_ONLY, out)

    def test_move_with_a_diverged_branch(self):
        self.both_places(said("말"))
        self.diverge()
        refs = self.refs()
        self.call("move", "", 3, "--session", self.HOLDER, "--from", "A1", "--rest-to", "A2")
        self.assertEqual((self.refs(), self.here(), (self.w / TEAM.job("A2", "said.md")).exists()), (refs, ["말"], False))

    def test_full_cycle(self):
        item, sent = said(HARD), said("다른 세션이 남긴 말")
        self.add("A1", 0, item.text)
        self.add("A1", 0, sent.text, "--own", "A2", session=self.OTHER)
        self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual(self.on_branch(), [self.line(item), self.line(sent)])
        rows = self.rids()
        (self.w / TEAM.job("A1", "said-table.md")).unlink()
        self.call("post", "A1", 0)
        self.put({})
        self.drop(0)
        self.call("collect", "", 0, "--session", self.HOLDER)
        self.assertEqual((self.on_branch(), self.here()), ([""], []))
        self.assertEqual(self.rids(), rows)

    def test_check(self):
        self.add("A1", 0, "말")
        self.list()
        self.assertEqual(re.findall(r"^- (\S+#\d+) — ", self.call("check", "A1", 1), re.M), ["S1#1", rid(said("말"))])
        spec = self.w / TEAM.design("A1")
        path = self.w / TEAM.job("A1", "said-table.md")
        path.write_text(path.read_text(encoding="utf-8").replace("|  |  |", "| 반영 | 첫 메시지 |"), encoding="utf-8")
        spec.write_text("---\nuser_words: %s\nuser_words_table: %s\n---\n\n## 1. 흐름\n" % (
            TEAM.path("jobs/A1/said.md"), TEAM.path("jobs/A1/said-table.md")), encoding="utf-8")
        out = self.call("check", "A1", 1, "--spec", TEAM.design("A1"))
        self.assertEqual(re.findall(r"^- (\S+) — ", out, re.M), [rid(said("말"))])   # 하신 말 파일에 아직 없다
        self.call("post", "A1", 0)
        self.call("check", "A1", 0, "--spec", TEAM.design("A1"))

    def test_said_files_pass_the_folder_check(self):
        """팀 폴더 검사는 과제 폴더의 하신 말 파일과 표를 어긋남으로 보지 않는다."""
        problems = team_check.check_tree(self.w, TEAM, None)
        self.add("A1", 0, "말", "--own", "A1", session=self.OTHER)
        self.list()
        self.assertEqual(team_check.check_tree(self.w, TEAM, None), problems)
        (self.w / TEAM.intent("A1")).unlink()
        self.assertNotEqual(team_check.check_tree(self.w, TEAM, None), problems)

    def test_finished_design_team(self):
        self.assertNotIn("2026-12-10", self.add("A1", 0, "이른 말"))
        self.epic_branch("feature/a1", {TEAM.intent("A1"): intent("A1", APPROVED)})
        self.report = json.dumps(L._status(self.w, TEAM_RM))
        self.assertIn("2026-12-10", self.add("A1", 0, "늦은 말"))
        self.assertEqual(self.on_branch(), [self.line(said("이른 말")), self.line(said("늦은 말"))])
        self.assertNotIn("2026-12-10", self.add("A1", 0, "하지 않는다", "--answers", M.item_key(said("늦은 말"))))

    def test_design_state_team(self):
        """과제 `INTENT.md` 의 승인은 어느 끝에 있든 끝난 것이다. 파일이 없다고 확인된 끝에는 승인이 없다."""
        path, at = TEAM.intent("A1"), {"none": self.g("rev-parse", "trunk")}
        for name, text in (("done", intent("A1", APPROVED)), ("broken", intent("A1", "- spec 승인 · 언제인지")), ("torn", "머리도 칸도 없다\n"),
                           ("draft", intent("A1", "- 결정 · 2026-12-09 · 「다른 결정」"))):
            at[name] = self.epic_branch("x/" + name, {path: text}, push=False)
        self.g("checkout", "-q", "-b", "x/gone", "trunk")
        self.g("rm", "-q", path)
        self.g("commit", "-qm", "gone")
        at["gone"] = self.g("rev-parse", "HEAD")
        self.g("checkout", "-q", "trunk")

        def state(stage, **refs):
            for name, ref in (("local", "refs/heads/feature/a1"), ("origin", "refs/remotes/origin/feature/a1")):
                self.g("update-ref", *((ref, at[refs[name]]) if name in refs else ("-d", ref)))
            self.g("update-ref", "refs/remotes/origin/trunk", at[refs.get("trunk", "none")])
            report = json.loads(self.report)
            next(b for b in report["blocks"] if b["id"] == "A1").update(stage=stage, reason="까닭")
            return U.design_state(self.w, TEAM_RM, "A1", report)[0]
        for want, stage, refs in (
                ("끝남", "설계 중", {"local": "done"}), ("끝남", "설계 중", {"local": "draft", "origin": "done"}), ("끝남", "준비", {"trunk": "done"}),
                ("끝남", "머지됨", {}), ("끝남", "계획", {"local": "draft"}), ("끝남", "일부 머지 1/2", {"local": "draft"}),
                ("끝남", "설계 중", {"local": "broken", "origin": "done"}),
                ("진행", "준비", {}), ("진행", "설계 중", {"local": "draft"}), ("진행", "설계 중", {"local": "gone", "trunk": "gone"}),
                ("모름", "설계 중", {"local": "broken"}), ("모름", "설계 중", {"local": "torn"}), ("모름", "알 수 없음", {"local": "draft"})):
            with self.subTest(want, stage=stage, refs=refs):
                self.assertEqual(state(stage, **refs), want)
        blob = self.g("rev-parse", at["draft"] + ":" + path)
        (self.w / ".git" / "objects" / blob[:2] / blob[2:]).unlink()
        self.assertEqual(state("설계 중", local="draft"), "모름")


if __name__ == "__main__":
    unittest.main()
