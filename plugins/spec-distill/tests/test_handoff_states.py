#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roadmap_model.py · conductor_state.py — 항목 키 · 미룸 답 줄 · 넘김 상태(single-spec-conductor AC10).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_handoff_states.py
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import conductor_state as cs  # noqa: E402
import roadmap_model as M  # noqa: E402

SPEC, ITEM = "docs/s.md", "항목 하나"
KEY = "2e6f29cc"   # printf 'E1\ndocs/s.md\n항목 하나' | shasum -a 256 의 앞 8자 — 손으로 구했다
STAGES = {"E1": "구현 끝", "E2": "머지됨", "E3": "설계 중"}
DROP = M.answer_line("2026-12-23", KEY, "버림", "버린다")


def rows_of(table, record="", before=frozenset(), more=()):
    givers = [("E1", SPEC, table)] + list(more)
    return M.handoff_rows(givers, STAGES, {"E1": record}, before=before)


def states(table, record="", before=frozenset(), more=()):
    return [(r["spec"], r["item"], r["state"]) for r in rows_of(table, record, before, more)]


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


class Drop(unittest.TestCase):
    TABLE = [(ITEM, "이유", "버림")]

    def test_no_answer_line(self):
        self.assertEqual(states(self.TABLE), [(SPEC, ITEM, "받는 곳 없음")])

    def test_answer_line(self):
        self.assertEqual(states(self.TABLE, DROP), [(SPEC, ITEM, "버림")])

    def test_answer_for_another_item(self):
        other = M.answer_line("2026-12-23", "9cf65e78", "버림", "버린다")
        self.assertEqual(states(self.TABLE, other), [(SPEC, ITEM, "받는 곳 없음")])

    def test_item_text_edited_after_answer(self):
        self.assertEqual(states([("항목 하나 고침", "이유", "버림")], DROP),
                         [(SPEC, "항목 하나 고침", "받는 곳 없음")])

    def test_same_text_in_another_spec(self):
        more = [("E1", "docs/t.md", self.TABLE)]
        self.assertEqual(states(self.TABLE, DROP, more=more),
                         [(SPEC, ITEM, "버림"), ("docs/t.md", ITEM, "받는 곳 없음")])

    def test_same_text_twice_in_one_table(self):
        rows = rows_of([(ITEM, "가", "버림"), (ITEM, "나", "버림")], DROP)
        self.assertEqual([r["state"] for r in rows], ["받는 곳 없음", "받는 곳 없음"])
        for r in rows:
            self.assertIn("항목 글", r["basis"])

    def test_cell_says_drop_but_answer_says_new_epic(self):
        record = M.answer_line("2026-12-23", KEY, "새 에픽 정리", "새 에픽으로")
        self.assertEqual(states(self.TABLE, record), [(SPEC, ITEM, "받는 곳 없음")])


class NewEpic(unittest.TestCase):
    TABLE = [(ITEM, "이유", "새 에픽")]

    def test_answer_line_names_the_bundle(self):
        record = M.answer_line("2026-12-23", KEY, "새 에픽 정리 묶음", "새 에픽으로")
        row = rows_of(self.TABLE, record)[0]
        self.assertEqual((row["state"], row["bundle"]), ("새 에픽 기다림", "정리 묶음"))

    def test_later_answer_wins(self):
        record = "\n".join(M.answer_line("2026-12-23", KEY, "새 에픽 " + name, "새 에픽으로")
                           for name in ("먼저 묶음", "나중 묶음"))
        self.assertEqual(rows_of(self.TABLE, record)[0]["bundle"], "나중 묶음")

    def test_no_answer_line(self):
        self.assertEqual(states(self.TABLE), [(SPEC, ITEM, "받는 곳 없음")])

    def test_cell_says_new_epic_but_answer_says_drop(self):
        self.assertEqual(states(self.TABLE, DROP), [(SPEC, ITEM, "받는 곳 없음")])


class Other(unittest.TestCase):
    def test_epic_not_in_roadmap(self):
        self.assertEqual(states([(ITEM, "이유", "E9")]), [(SPEC, ITEM, "받는 곳 없음")])

    def test_malformed_answer_lines_are_not_answers(self):
        record = ("- 미룸 답 · 2e6f29cc · 버림\n"
                  "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다")
        row = rows_of([(ITEM, "이유", "버림")], record)[0]
        self.assertEqual(row["state"], "받는 곳 없음")
        self.assertNotIn("답 줄이 없다", row["basis"])   # 줄은 있다 — 읽히는 것이 없을 뿐이다
        self.assertIn("읽히는", row["basis"])

    def test_team_reads_answers_like_the_old_layout(self):
        label = "INTENT.md 의 결정 기록"

        def one(table, record=""):
            return [(r["state"], r["basis"]) for r in
                    M.handoff_rows([("E1", SPEC, table)], STAGES, {"E1": record}, record_label=label)]
        self.assertEqual(one([(ITEM, "이유", "버림")], DROP), [("버림", "E1 " + label)])
        for recv in ("버림", "새 에픽"):
            state, why = one([(ITEM, "이유", recv)])[0]
            self.assertEqual(state, "받는 곳 없음")
            self.assertIn("답 줄로 읽히는 줄이 없다", why)
        for _state, why in one([(ITEM, "가", "버림"), (ITEM, "나", "버림")], DROP):
            self.assertIn("항목 글", why)

    def test_confirm_line_does_not_attach_to_a_duplicated_item(self):
        table = [(ITEM, "가", "E2"), (ITEM, "나", "E2")]
        records = {"E2": cs.confirm_line("E1", SPEC, ITEM, "근거")}
        rows = M.handoff_rows([("E1", SPEC, table)], STAGES, records)
        self.assertEqual([r["state"] for r in rows], ["처리됨", "처리됨"])
        for r in rows:
            self.assertIn("항목 글", r["basis"])

    def test_row_carries_the_reason(self):
        self.assertEqual(rows_of([(ITEM, "이유", "버림")], DROP)[0]["reason"], "이유")


class Before(unittest.TestCase):
    def test_only_pairs_inside_the_list_are_old(self):
        table = [(ITEM, "이유", "E2")]
        old = lambda before: M.handoff_rows([("E1", SPEC, table)], STAGES, {}, before=before)[0]["old"]
        self.assertIs(old(frozenset({"E1", "E2"})), True)
        self.assertIs(old(frozenset({"E2"})), False)      # 받은 에픽만 적혀 있으면 확인 대상이다
        self.assertIs(old(frozenset({"E1"})), False)      # 준 에픽만 적혀 있어도 확인 대상이다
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


if __name__ == "__main__":
    unittest.main()
