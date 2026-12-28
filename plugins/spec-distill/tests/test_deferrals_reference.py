#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""references/deferrals.md — 리더가 미룬 것을 모으고 묻고 대조하는 글과, 그 글로 가는 자리(single-spec-conductor AC8 · AC9 · AC11 · AC12 · AC18).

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


def between(text: str, start: str, end: str) -> str:
    """start 로 시작하는 줄부터 end 로 시작하는 줄 앞까지. 둘 가운데 하나라도 하나가 아니면 실패다."""
    lines = text.splitlines()
    a, b = ([i for i, line in enumerate(lines) if line.startswith(mark)] for mark in (start, end))
    if len(a) != 1 or len(b) != 1 or a[0] >= b[0]:
        raise AssertionError("토막을 찾지 못했다: %s(%s) → %s(%s)" % (start, a, end, b))
    return "\n".join(lines[a[0]:b[0]])


def confirm_sentence(step: str) -> str:
    """걸음 6 「기록」 의 옛 형식 넘김 확인 줄 하나."""
    return only_line(step, "걸음 6 의 옛 형식 넘김 확인 줄", lambda line: line.startswith("  - 넘김 확인(옛 형식)"))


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
        self.assertTrue({"defer-answer", "handoff-confirm", "finish-check"} <= named, named)
        self.assertEqual(named - set(L.COMMANDS), set())

    def test_command_examples_take_the_real_arguments(self):
        # 깨지면: 리더가 글대로 친 명령이 사용법 오류로 끝나 답 줄 · 확인 줄이 적히지 않는다
        shown = examples(deferrals())
        self.assertTrue({"defer-answer", "handoff-confirm", "finish-check"} <= {name for name, _args in shown}, shown)
        for name, args in shown:
            with self.subTest(name, args=args):
                parser = argparse.ArgumentParser(prog=name)
                L.COMMANDS[name][1](parser)
                parser.parse_args(args)   # 틀리면 SystemExit

    def test_missing_documents_are_looked_for_even_when_the_exit_code_is_not_three(self):
        # 깨지면: 사라진 문서의 미룬 행을 없는 것으로 읽고 머지한다 — 머지 전 걸음은 finish-check 가 아니라 상태 계산을 읽는다
        line = only_line(deferrals(), "머지된 에픽의 문서를 찾지 못한 경우의 줄",
                         lambda line: line.startswith("- 머지된 에픽의") and "종료 코드" in line)
        for word in ("3 이 아닐 수 있", "빠진다", "`specs` 가 비었", "`specs` 에 없으면", "`산출물`", "일부 머지", "위와 같이 다룬다"):
            with self.subTest(word):
                self.assertIn(word, line)

    def test_missing_files_of_a_partly_merged_epic_are_sorted_one_by_one(self):
        # 깨지면: 다음 브랜치를 아직 만들지 않은 에픽에서, 쓸 차례가 아닌 산출물을 고칠 것으로 보고 멈춘다
        block = between(deferrals(), "- 다만 `일부 머지` 에픽", "- `산출물` 칸이 없고")
        head, ways = block.splitlines()[0], "\n".join(line for line in block.splitlines() if line.startswith("  - "))
        self.assertIn("만들지 않은 브랜치도 남은 브랜치다", head)
        self.assertNotIn("에픽 끝", head)   # 가르는 일은 모든 `일부 머지` 에픽에 걸린다
        merge = only_line(ways, "남은 브랜치 끝만 본 경우의 갈래", lambda line: "`에픽 끝`" in line)
        self.assertIn("기본 브랜치에 있고", merge)
        self.assertIn("`에픽 끝` 이면", merge)   # 기본 브랜치를 읽고도 찾지 못한 파일은 합칠 브랜치가 없다
        self.assertIn("합친 뒤 다시 돌린다", merge)
        go_on = only_line(ways, "아직 쓰지 않은 파일의 갈래", lambda line: "이어 간다" in line)
        self.assertIn("기본 브랜치에 없고", go_on)
        self.assertIn("앞으로 쓸", go_on)
        self.assertIn("다시 돌리지 않", go_on)
        rest = only_line(ways, "가를 수 없는 파일의 갈래", lambda line: "가를 수 없으면" in line)
        self.assertIn("잃은 것으로 다룬다", rest)

    def test_a_document_taken_out_on_purpose_can_be_settled(self):
        # 깨지면: 일부러 지운 설계문서 때문에 finish-check 가 늘 3 이고, 리더가 로드맵을 끝낼 길을 모른다
        block = between(deferrals(), "- `산출물` 칸이 없고", "- 한계 — `finish-check`")
        moved = only_line(block, "일부러 뺀 문서의 갈래", lambda line: line.startswith("  - 일부러 뺀"))
        for word in ("남은 설계문서", "`## 미룸`", "글자 그대로"):
            with self.subTest(word):
                self.assertIn(word, moved)
        self.assertIn("되살려", only_line(block, "표를 읽지 못한 문서의 갈래", lambda line: line.startswith("  - 표를 읽지")))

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

    def test_step_six_adds_the_new_epic(self):
        # 깨지면: 사용자가 「새 에픽」 을 골랐는데 머지 뒤 아무도 에픽을 더하지 않는다
        line = only_line(doc("references/conducting-step-6.md"), "걸음 6 의 옛 형식 넘김 줄",
                         lambda line: line.startswith("  - 넘김(옛 형식)"))
        self.assertIn("deferrals.md", line)
        steps = between(section(deferrals(), "## 머지 뒤 — 새 에픽 더하기"), "**에픽을 더하는 차례.**", "**같은 PR 에 싣는 것.**")
        self.assertIn("redecompose.md", steps)
        # 깨지면: 중간에 끊긴 뒤 다시 들어온 세션이 같은 묶음의 에픽을 한 번 더 더한다
        self.assertIn("재분해 이력", steps)

        # 깨지면: 사용자가 이미 고른 새 에픽을 두고 다시 나눌지 또 묻는다
        answered = only_line(doc("references/redecompose.md"), "미룸 답으로 갈음하는 문단",
                             lambda line: line.startswith("**미룸 답에서 온 새 에픽.**"))
        self.assertIn("질문을 하지 않는다", answered)
        self.assertIn("--approval", answered)

    def test_rows_waiting_for_a_new_epic_are_candidates_too(self):
        # 깨지면: 새 에픽으로 정한 일이 아직 에픽이 아니라는 까닭으로 할 일이 비어도 떠오르지 않는다
        fill = only_line(doc("references/conducting-step-1.md"), "「모자라면 채우기」", lambda line: line.startswith("  - 모자라면 채우기:"))
        self.assertRegex(fill.split("가운데")[0], r"`roadmap_status\.py --json[^`]*`.*`새 에픽 기다림` 행도")     # `show --tasks` 에는 이 행이 없다
        self.assertIn("deferrals.md` 의 「머지 뒤 — 새 에픽 더하기」", fill)
        # 깨지면: 아직 머지되지 않은 설계의 미룸 행으로 에픽을 먼저 더한다
        self.assertIn("git show origin/HEAD:", fill)
        # 깨지면: 목록을 읽지 못한 것을 「그런 일이 없다」 로 읽는다
        self.assertRegex(fill, r"종료 코드가 3 .*없다고 읽지 않고")

    def test_a_pr_without_a_qg_review_has_a_way_through(self):
        # 깨지면: qg 가 없는 레포에서 PR 본문의 리뷰 절을 지으려다 종료 코드 4 에서 멈춘다
        reviewed = between(section(deferrals(), "## 모으기"), "**PR 리뷰에서 온 것.**", "**통합 리뷰에서 온 것.**")
        without = only_line(reviewed, "qg 가 없을 때", lambda line: "--no-qg" in line)
        self.assertIn("짓지 않는다", without)
        self.assertIn("건너뛴 확인", without)

    def test_manual_steps_point_here(self):
        # 깨지면: 리더 없이 손으로 진행할 때 미룬 일을 묻지도 대조하지도 않고 머지하거나 끝낸다
        for head in ("6. **머지 뒤.**", "8. **머지 전 확인.**", "9. **끝.**"):
            with self.subTest(head):
                line = only_line(doc("references/conducting-manual.md"), "손 절차의 걸음 " + head,
                                 lambda line: line.startswith(head))
                self.assertTrue("deferrals.md" in line, "%s 이 deferrals.md 를 가리키지 않는다" % head)

    def test_values_with_a_quote_are_escaped(self):
        # 깨지면: 리뷰어가 쓴 항목 글의 작은따옴표가 인용을 끊어, 뒤의 글이 셸 명령으로 돈다
        line = only_line(section(deferrals(), "## 묻기"), "작은따옴표를 적는 법", lambda line: "'\\''" in line)
        self.assertIn("`'\\''` 로 적는다", line)
        for flag in ("--item", "--bundle", "--choice", "--basis"):
            self.assertIn(flag, line)

    def test_confirm_is_checked_in_the_status(self):
        # 깨지면: 틀린 --giver 나 --spec 으로 적힌 확인 줄을 끝난 것으로 알고 머지한다
        line = only_line(section(deferrals(), "## 넘겨받은 일 대조"), "적은 뒤 상태를 다시 보는 줄",
                         lambda line: "상태 계산을 다시 돌려" in line)
        self.assertIn("`확인됨` 인지 본다", line)

    def test_old_rows_wait_for_the_header_line(self):
        # 깨지면: 도는 로드맵의 첫 머지 뒤에 규칙 전의 넘김을 모두 코드와 대조하고 묻는다
        row = only_line(section(deferrals(), "## 머지 뒤 — 새 에픽 더하기"), "둘 다 머지된 `처리됨` 줄",
                        lambda line: line.startswith("| `giver` 와 `receiver` 가 둘 다"))
        self.assertIn("unconfirmed_before", row)

    def test_steps_do_not_drop_the_old_epic_line(self):
        # 깨지면: 머리로 옮기기 전에 그 줄이 PR 본문에 실리고 빠져, 규칙 전의 넘김이 모두 관문을 막는다
        for rel in ("references/conducting-step-6.md", "references/conducting-step-7.md"):
            with self.subTest(rel):
                line = only_line(doc(rel), "쌓인 기록을 싣고 빼는 줄", lambda line: "절이 `qg 리뷰` 인 줄" in line)
                self.assertIn("unconfirmed_before", line)

    def test_step_seven_runs_the_finish_gate(self):
        # 깨지면: 받는 곳이 정해지지 않은 넘김이 남은 채 로드맵이 끝난다
        line = only_line(doc("references/conducting-step-7.md"), "걸음 7 의 판단 줄", lambda line: line.startswith("- 판단:"))
        self.assertTrue("deferrals.md" in line, "걸음 7 의 판단이 deferrals.md 를 가리키지 않는다")
        self.assertIn("finish-check", section(deferrals(), "## 끝내기 관문"))

    def test_confirm_lines_no_longer_go_to_pr_bodies(self):
        # 깨지면: 확인 줄이 상태 계산이 읽지 못하는 자리에 적혀 「처리됨」 이 풀리지 않는다
        line = confirm_sentence(doc("references/conducting-step-6.md"))
        self.assertNotIn("다음 로드맵 수정 PR 본문 `## 지휘 기록` 절에 싣는다", line)
        self.assertIn("handoff-confirm", line)   # 양의 짝


if __name__ == "__main__":
    unittest.main()
