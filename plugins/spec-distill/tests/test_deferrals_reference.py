#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""references/deferrals.md — 리더가 미룬 것을 모으고 묻고 대조하는 글과, 그 글로 가는 자리(single-spec-conductor AC8 · AC9 · AC11 · AC18).

글이 있는지만 본다 — 리더가 그대로 따르는지는 재지 못한다.
Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_deferrals_reference.py
"""
from __future__ import annotations

import argparse
import re
import shlex
import sys
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PLUGIN / "scripts"))
import conductor_ledger as L  # noqa: E402
from roadmap_model import section_body  # noqa: E402

COMMAND_RE = re.compile(r"conductor_ledger\.py\"? ([a-z][a-z-]+)")


def doc(rel: str) -> str:
    return (PLUGIN / rel).read_text(encoding="utf-8")


def deferrals() -> str:
    return doc("references/deferrals.md")


def section(text: str, heading: str) -> str:
    body = section_body(text, heading)
    if not (body or "").strip():
        raise AssertionError("절이 없거나 비었다: %s" % heading)
    return body


def only_line(text: str, what: str, pick) -> str:
    """pick 이 고른 줄 하나. 없거나 둘 이상이면 실패다 — 못 찾은 채 지나가지 않는다."""
    hits = [line for line in text.splitlines() if pick(line)]
    if len(hits) != 1:
        raise AssertionError("%s — 하나여야 하는데 %d개다" % (what, len(hits)))
    return hits[0]


def examples(text: str) -> list:
    """코드 펜스 안의 conductor_ledger.py 명령 줄들 — [(하위 명령, 인자 목록)]."""
    out, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif fenced and "conductor_ledger.py" in line:
            words = shlex.split(line)
            at = next(i for i, w in enumerate(words) if w.endswith("conductor_ledger.py"))
            out.append((words[at + 1], words[at + 2:]))
    return out


class Reference(unittest.TestCase):
    def test_commands_named_in_the_reference_exist(self):
        # 깨지면: 리더가 없는 하위 명령을 부르고 답 줄을 손으로 적는다
        named = set(COMMAND_RE.findall(deferrals()))
        self.assertTrue({"defer-answer", "handoff-confirm"} <= named, named)
        self.assertEqual(named - set(L.COMMANDS), set())

    def test_command_examples_take_the_real_arguments(self):
        # 깨지면: 리더가 글대로 친 명령이 사용법 오류로 끝나 답 줄 · 확인 줄이 적히지 않는다
        shown = examples(deferrals())
        self.assertTrue({"defer-answer", "handoff-confirm"} <= {name for name, _args in shown}, shown)
        for name, args in shown:
            with self.subTest(name, args=args):
                parser = argparse.ArgumentParser(prog=name)
                L.COMMANDS[name][1](parser)
                parser.parse_args(args)   # 틀리면 SystemExit

    def test_step_five_and_gate_point_here(self):
        # 깨지면: 머지 준비 전에 미룬 것을 묻지 않고 머지한다
        only_line(doc("references/conducting-step-5.md"), "걸음 5 의 읽을 것 밖에서 deferrals.md 로 가는 줄",
                  lambda line: "deferrals.md" in line and not line.startswith("- 읽을 것:"))
        gate = only_line(doc("skills/epic-conductor/references/qg-review.md"), "qg-review.md 의 관문 문단",
                         lambda line: line.startswith("**관문.**"))
        self.assertTrue("deferrals.md" in gate, "관문 문단이 deferrals.md 를 가리키지 않는다")

    def test_step_four_fills_the_table_first(self):
        # 깨지면: 구현에서 빠진 항목이 표에 오르지 않은 채 질문으로 간다
        line = only_line(doc("references/conducting-step-4.md"), "걸음 4 의 구현 대조 문장",
                         lambda line: "check_bundle_coverage.py --impl" in line)
        self.assertTrue("deferrals.md" in line, "구현 대조 문장이 deferrals.md 를 가리키지 않는다")

    def test_ac_items_are_asked_one_by_one_without_recommending_drop(self):
        # 깨지면: 수용 기준을 미룬 항목이 묶음 속에서 버림으로 넘어간다
        line = only_line(section(deferrals(), "## 묻기"), "「묻기」 의 AC<n> 항목", lambda line: "AC<n>" in line)
        self.assertIn("묶지 않는다", line)
        self.assertIn("권하지 않는다", line)


if __name__ == "__main__":
    unittest.main()
