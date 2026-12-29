#!/usr/bin/env python3
"""control_plane.py 의 표시 순수 함수 — 상태줄 · 지도 · 작업 목록 줄의 모양(R6 AC1 · AC2 · AC3).

Run (리포 루트에서):
    python3 -m unittest plugins/spec-distill/tests/test_control_plane.py
"""
from __future__ import annotations

import contextlib
import copy
import io
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import control_plane as cp  # noqa: E402
import conductor_state as cs  # noqa: E402
import roadmap_status  # noqa: E402
import roadmap_status as RS  # noqa: E402,F401

CP = cp

RM = "docs/superpowers/roadmaps/rm/roadmap.md"


def blk(bid, stage, task, deps=(), warnings=(), title=None, reason="이유", **extra):
    b = {"id": bid, "title": title or "에픽 " + bid, "kind": "bundle", "stage": stage, "reason": reason,
         "task_status": task, "deps": list(deps), "warnings": list(warnings), "notes": []}
    b.update(extra)
    return b


def report(blocks, exit_code=0, **kw):
    r = {"roadmap": RM, "source": "origin/main", "fetched_at": "2026-10-15 10:00", "notice": "알림",
         "blocks": blocks, "unassigned": [], "orphans": [], "unknown_ids": [], "overlaps": [],
         "format_errors": [], "unknown_reasons": [], "exit": exit_code}
    r.update(kw)
    return r


BASE = [blk("R1", "설계 중", "in_progress", warnings=["경고 하나"]), blk("R2", "계획", "in_progress"),
        blk("R3", "준비", "pending"), blk("R4", "대기", "pending"), blk("R0", "머지됨", "completed")]
NO_IV = {"items": [], "errors": []}
IV = {"errors": [],
      "items": [{"path": "docs/superpowers/intent/2026-10-15-t-context.state.md", "n": 3, "limit": 20,
                 "last": "포화 판정 1: 아직 — 빈 곳 2개", "mtime": 2.0},
                {"path": "docs/superpowers/intent/2026-10-14-u-context.state.md", "n": 9, "limit": 20,
                 "last": None, "mtime": 1.0}]}

STATE = """---
type: context-state
seed: none
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 1}  # 조사
  research_limit: 20
  saturation_limit: 5
---

## R1

본문.

## audit §2 대기 줄

- 상한 도달 20/20 — 사용자 선택 S4: 연장
- 포화 판정 1: 아직 — 빈 곳 2개
"""


class Statusline(unittest.TestCase):
    def test_base_shape(self):
        self.assertEqual(cp.statusline_text([(RM, report(BASE, 1))], NO_IV, 5),
                         "rm · 설계 1 · 구현 1 · 준비 1 · 경고 1 · 받은 지 5분")

    def test_no_warnings(self):
        line = cp.statusline_text([(RM, report([blk("R3", "준비", "pending")]))], NO_IV, 0)
        self.assertEqual(line, "rm · 설계 0 · 구현 0 · 준비 1 · 경고 없음 · 받은 지 0분")

    def test_top_level_warnings_count(self):
        r = report(BASE, 1, orphans=["S3", "S9"], unassigned=["C4"], unknown_ids=["X1"])
        self.assertIn("· 경고 4 ·", cp.statusline_text([(RM, r)], NO_IV, 5))

    def test_unknown_exit(self):
        line = cp.statusline_text([(RM, report(BASE, 3))], NO_IV, 5)
        self.assertTrue(line.endswith(" · 받은 지 5분 · 검사 불가"), line)

    def test_interview_segment_latest_first(self):
        line = cp.statusline_text([(RM, report(BASE, 1))], IV, 5)
        self.assertTrue(line.endswith(" · 받은 지 5분 · 컨텍스트 쌓기 조사 3/20 외 1"), line)

    def test_no_roadmap_with_interview(self):
        self.assertEqual(cp.statusline_text([], IV, None), "컨텍스트 쌓기 조사 3/20 외 1")

    def test_no_roadmap_no_interview_is_empty(self):
        self.assertEqual(cp.statusline_text([], NO_IV, 3), "")

    def test_interview_error(self):
        iv = {"items": [], "errors": [{"path": "x", "reason": "깨짐"}]}
        self.assertTrue(cp.statusline_text([(RM, report(BASE, 1))], iv, 5).endswith(" · 컨텍스트 쌓기 셀 수 없음"))

    def test_minutes_unknown(self):
        self.assertIn("· 받은 시각 모름", cp.statusline_text([(RM, report(BASE, 1))], NO_IV, None))

    def test_default_branch_named_before_fetch_age(self):
        line = cp.statusline_text([(RM, report(BASE, 1))], NO_IV, 5, None, "feature/x")
        self.assertTrue(line.endswith(" · 경고 1 · 기본 브랜치 feature/x · 받은 지 5분(어느 원격 · 브랜치든)"), line)
        line = cp.statusline_text([(RM, report(BASE, 1))], NO_IV, None, None, "trunk")
        self.assertTrue(line.endswith(" · 기본 브랜치 trunk · 받은 시각 모름"), line)
        self.assertEqual(cp.statusline_text([], NO_IV, 5, None, "trunk"), "")

    def test_many_roadmaps_are_summed(self):
        other = ("docs/superpowers/roadmaps/rn/roadmap.md", report(BASE, 3))
        line = cp.statusline_text([(RM, report(BASE, 1)), other], NO_IV, 5)
        self.assertEqual(line, "rm 외 1 · 설계 2 · 구현 2 · 준비 2 · 경고 2 · 받은 지 5분 · 검사 불가")

    def test_future_stage_names(self):
        r = report([blk("R5", "구현 중", None), blk("R8", "검토", None)])
        self.assertEqual(cp.statusline_text([(RM, r)], NO_IV, 1),
                         "rm · 설계 0 · 구현 1 · 준비 0 · 기타 1 · 경고 없음 · 받은 지 1분")

    def test_select_error(self):
        self.assertEqual(cp.statusline_text([], NO_IV, 2, "목록을 못 읽었다"), "검사 불가")

    def test_control_chars_statusline(self):
        r = report([blk("R1", "설계 중", "in_progress")])
        line = cp.statusline_text([("docs/superpowers/roadmaps/a\x1b[31mb\nc/roadmap.md", r)], NO_IV, 1)
        self.assertNotIn("\x1b", line)
        self.assertNotIn("\n", line)


class Show(unittest.TestCase):
    def show(self, items, iv=NO_IV, notes=(), sel=None):
        return cp.show_text(items, iv, list(notes), cp.first_line, sel).split("\n")

    def test_first_line_is_status_first_line(self):
        r = report(BASE, 1)
        lines = self.show([(RM, r)])
        self.assertEqual(lines[0], roadmap_status.render(r).split("\n")[0])
        self.assertEqual(lines[1], "로드맵: " + RM)

    def test_waiting_marker_only_unfinished_deps(self):
        r = report([blk("R0", "머지됨", "completed"), blk("R2", "설계 중", "in_progress"),
                    blk("R7", "대기", "pending"), blk("R6", "설계 중", "in_progress", deps=["R0", "R2", "R7"]),
                    blk("R9", "준비", "pending", deps=["R0"])])
        lines = self.show([(RM, r)])
        self.assertIn("R6 에픽 R6 — 설계 중 · 이유 ← 기다림: R2 · R7", lines)
        self.assertIn("R9 에픽 R9 — 준비 · 이유", lines)

    def test_block_warnings_indented(self):
        self.assertIn("    경고: 경고 하나", self.show([(RM, report(BASE, 1))]))

    def test_top_level_warning_lines(self):
        r = report(BASE, 1, orphans=["S3", "S9"], unassigned=["C4"], unknown_ids=["X1"])
        lines = self.show([(RM, r)])
        self.assertIn("고아 발화: 2개 — S3 · S9", lines)
        self.assertIn("미배정 번호: 1개 — C4", lines)
        self.assertIn("brief 에 없는 번호: 1개 — X1", lines)

    def test_top_level_uncountable(self):
        lines = self.show([(RM, report(BASE, 3, orphans=None, unassigned=None))])
        self.assertIn("고아 발화: 셀 수 없음", lines)
        self.assertIn("미배정 번호: 셀 수 없음", lines)

    def test_empty_top_level_lines_absent(self):
        text = "\n".join(self.show([(RM, report(BASE, 0))]))
        self.assertNotIn("고아 발화", text)

    def test_unknown_reasons_lines(self):
        r = report(BASE, 3, format_errors=["형식 하나"], unknown_reasons=["로드맵을 못 읽었다: x (origin/main)"])
        lines = self.show([(RM, r)])
        self.assertIn("검사 불가: 형식 깨짐 — 형식 하나", lines)
        self.assertIn("검사 불가: 로드맵을 못 읽었다: x (origin/main)", lines)

    def test_rulings_absent_section_absent(self):
        self.assertNotIn("판정 줄:", self.show([(RM, report(BASE, 1))]))

    def test_rulings_present(self):
        r = report([blk("R5", "구현 중", None, rulings=["실행 판정 하나"]), blk("R6", "계획", "in_progress", rulings=[])])
        lines = self.show([(RM, r)])
        i = lines.index("판정 줄:")
        self.assertEqual(lines[i + 1], "    R5: 실행 판정 하나")

    def test_rulings_present_but_empty(self):
        lines = self.show([(RM, report([blk("R5", "계획", "in_progress", rulings=[])]))])
        i = lines.index("판정 줄:")
        self.assertEqual(lines[i + 1], "    없음")

    def test_no_roadmap(self):
        self.assertEqual(self.show([])[0], "로드맵 없음 — 기본 브랜치에 끝나지 않은 블록이 있는 로드맵이 없다")

    def test_select_error(self):
        self.assertEqual(self.show([], sel="목록을 못 읽었다")[0], "검사 불가: 목록을 못 읽었다")

    def test_interview_sections(self):
        self.assertIn("컨텍스트 쌓기: 진행 중 없음", self.show([], NO_IV))
        lines = self.show([], IV)
        self.assertIn("컨텍스트 쌓기: 진행 중 2개", lines)
        self.assertIn("    docs/superpowers/intent/2026-10-15-t-context.state.md — 조사 3/20 · 마지막 사건: "
                      "포화 판정 1: 아직 — 빈 곳 2개", lines)
        err = {"items": [], "errors": [{"path": "p.state.md", "reason": "깨짐"}]}
        self.assertIn("    p.state.md — 셀 수 없음(깨짐)", self.show([], err))

    def test_cache_note(self):
        self.assertEqual(self.show([], NO_IV, ["캐시 파일이 깨져 있었다"])[-1], "캐시를 쓰지 못했다 — 캐시 파일이 깨져 있었다")

    def test_control_chars_show(self):
        r = report([blk("R1", "설계 중", "in_progress", title="a\x1b]0;x\x07b", warnings=["w\nx"])])
        text = "\n".join(self.show([(RM, r)]))
        self.assertNotIn("\x1b", text)
        self.assertNotIn("\x07", text)
        self.assertIn("    경고: w x", text.split("\n"))


class Works(unittest.TestCase):
    """리더 수리 2 — 상태 보기의 「작업」 표(로드맵 밖 일 포함) · 돌고 있는 수와 권장 수 · 공유 스위트 잠금."""
    def machine(self, agents=0, works=()):
        data = cs.empty()
        for i in range(agents):
            data["살아 있는 agent"].append({"이름": "a%d" % i, "에픽": "R5", "일": "구현", "worktree": "/w", "보낸 때": "t"})
        for w in works:
            data["작업"].append(dict(zip(cs.COLUMNS["작업"], w)))
        return data

    def lines(self, r):
        return cp.show_text([(RM, r)], NO_IV, [], lambda rep: "첫 줄", None).split("\n")

    def test_table_counts_and_recommended(self):
        r = report([blk("R5", "구현 중", "in_progress")],
                   settings={"parallel_default": 3, "sources": {"parallel_default": "기본값"}},
                   machine=self.machine(2, [("수리 PR", "fix/x", "로드맵 밖", "구현", "conductor-fix2", "/d.md")]),
                   suite_lock="스위트 잠금: 주인 프로세스가 돌고 있다 — 주인 1 impl · 잡은 시각 2026-10-19 08:07:00")
        text = self.lines(r)
        self.assertIn("돌고 있는 큰 작업 3(기계 상태 사본) · 권장 3(기본값 — 상한이 아니다, 사용자가 늘린다)", text)  # agent 둘 + 작업 표에만 있는 수리 담당
        self.assertIn("작업:", text)
        self.assertIn("    수리 PR fix/x — 로드맵 밖 · 구현 · 담당 conductor-fix2 · /d.md", text)
        self.assertIn("스위트 잠금: 주인 프로세스가 돌고 있다 — 주인 1 impl · 잡은 시각 2026-10-19 08:07:00", text)

    def test_recommended_from_frontmatter_and_broken(self):
        r = report([], settings={"parallel_default": 5, "sources": {"parallel_default": "로드맵"}},
                   machine=self.machine(1))
        self.assertIn("돌고 있는 큰 작업 1(기계 상태 사본) · 권장 5(로드맵 — 상한이 아니다, 사용자가 늘린다)", self.lines(r))
        r = report([], settings={"parallel_default": 4, "sources": {"parallel_default": "레포 설정@0123abcd"}},
                   machine=self.machine(1))
        self.assertIn("돌고 있는 큰 작업 1(기계 상태 사본) · 권장 4(레포 설정@0123abcd — 상한이 아니다, 사용자가 늘린다)", self.lines(r))
        r = report([], settings={"parallel_default": None, "sources": {"parallel_default": "로드맵"}},
                   machine=self.machine(1))
        self.assertTrue(any("권장 수 모름" in l for l in self.lines(r)))

    def test_running_counts_repair_agents_only_in_works(self):
        m = self.machine(1, [("수리 PR", "fix/x", "로드맵 밖", "구현", "repair-agent", "/d"),
                             ("구현", "R5 구현", "R5", "구현", "a0", "/e"),
                             ("정리", "x", "로드맵 밖", "끝", "done-agent", "/f"),
                             ("정리", "y", "로드맵 밖", "대기", "없음", "/g")])
        r = report([], settings={"parallel_default": 3, "sources": {"parallel_default": "기본값"}}, machine=m)
        self.assertTrue(any(l.startswith("돌고 있는 큰 작업 2(") for l in self.lines(r)), self.lines(r))

    def test_broken_parallel_default_is_warned(self):
        r = report([], settings={"parallel_default": 3, "sources": {"parallel_default": "기본값(머리말 값이 깨졌다)"},
                                 "warnings": ["레포 설정 parallel_default 는 1 이상의 정수다: 'x' — 기본 3 으로 센다"]},
                   machine=self.machine(1))
        text = self.lines(r)
        self.assertIn("돌고 있는 큰 작업 1(기계 상태 사본) · 권장 3(기본값(머리말 값이 깨졌다) — 상한이 아니다, 사용자가 늘린다)", text)
        self.assertIn("경고: 레포 설정 parallel_default 는 1 이상의 정수다: 'x' — 기본 3 으로 센다", text)

    def test_broken_parallel_default_warned_even_when_nothing_runs(self):
        r = report([blk("R1", "준비", "pending")], machine=self.machine(),
                   settings={"parallel_default": 3, "sources": {"parallel_default": "기본값(머리말 값이 깨졌다)"},
                             "warnings": ["레포 설정 parallel_default 는 1 이상의 정수다: 'x' — 기본 3 으로 센다"]})
        self.assertIn("경고: 레포 설정 parallel_default 는 1 이상의 정수다: 'x' — 기본 3 으로 센다", self.lines(r))

    def test_done_words_come_from_one_place(self):
        self.assertIs(cp.WORK_DONE, cs.WORK_DONE)  # 상태 보기와 지휘 절차 락이 같은 낱말 목록을 본다

    def test_quiet_when_nothing_runs(self):
        r = report([blk("R1", "준비", "pending")], machine=self.machine(), suite_lock="스위트 잠금: 비어 있음")
        text = "\n".join(self.lines(r))
        self.assertNotIn("돌고 있는 큰 작업", text)
        self.assertNotIn("스위트 잠금", text)

    def test_busy_lock_shows_even_without_rows(self):
        r = report([], machine=self.machine(), suite_lock="스위트 잠금: 주인이 살았는지 알 수 없다 — 주인 x · 잡은 시각 t")
        self.assertIn("스위트 잠금: 주인이 살았는지 알 수 없다 — 주인 x · 잡은 시각 t", self.lines(r))

    def test_tasks_add_outside_roadmap_rows(self):
        r = report([blk("R1", "설계 중", "in_progress")],
                   machine=self.machine(0, [("수리 PR", "fix/x", "로드맵 밖", "구현", "a", "/d"),
                                            ("정리", "worktree 정리", "로드맵 밖", "끝", "없음", "/e"),
                                            ("계획", "R1 계획", "R1", "계획", "b", "/f")]))
        out, err, rc = cp.tasks_output([(RM, r)])
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, ["R1 에픽 R1 — 설계 중\tin_progress",
                               "로드맵 밖 수리 PR fix/x — 구현\tin_progress",
                               "로드맵 밖 정리 worktree 정리 — 끝\tcompleted"])


class Tasks(unittest.TestCase):
    def test_lines(self):
        r = report([blk("R1", "설계 중", "in_progress"), blk("R5", "구현 중", None, reason="R5 단계")], 1)
        out, err, rc = cp.tasks_output([(RM, r)])
        self.assertEqual((out, err, rc), (["R1 에픽 R1 — 설계 중\tin_progress",
                                           "R5 에픽 R5 — 구현 중 · 알 수 없음(R5 단계)\tkeep"], "", 0))

    def test_every_line_has_exactly_two_fields(self):
        r = report([blk("R1", "설계 중", "in_progress", title="탭\t제목")], 0)
        out, _err, _rc = cp.tasks_output([(RM, r)])
        self.assertEqual([len(x.split("\t")) for x in out], [2])

    def test_tasks_prints_setting_warnings_to_stderr(self):
        note = "loop_max_rounds 값을 읽지 못했다"
        for code, extra in ((0, {}), (3, {"format_errors": ["묶음 줄이 없다"]})):
            with self.subTest(exit=code):
                plain = report(BASE, code, settings={"warnings": []}, **extra)
                warned = report(BASE, code, settings={"warnings": [note]}, **extra)
                out, err, rc = cp.tasks_output([(RM, plain)])
                got = cp.tasks_output([(RM, warned)])
                self.assertEqual((got[0], got[2]), (out, rc))
                self.assertNotIn(note, err)
                self.assertIn(note, got[1])
                self.assertTrue(got[1].startswith(err), got[1])   # 검사 불가 사유가 앞에 그대로 있다

    def test_not_on_default_prints_nothing(self):
        r = report([blk("R1", "설계 중", "in_progress")], 4)
        out, err, rc = cp.tasks_output([(RM, r)])
        self.assertEqual((out, rc), ([], 4))
        self.assertIn("--roadmap-file", err)

    def test_unknown_exit_prints_nothing(self):
        r = report(BASE, 3, unknown_reasons=["로드맵을 못 읽었다: x (origin/main)"])
        out, err, rc = cp.tasks_output([(RM, r)])
        self.assertEqual((out, rc), ([], 3))
        self.assertEqual(err, "검사 불가 — 로드맵을 못 읽었다: x (origin/main)")

    def test_many_roadmaps(self):
        out, err, rc = cp.tasks_output([(RM, report(BASE)), ("docs/superpowers/roadmaps/rn/roadmap.md", report(BASE))])
        self.assertEqual((out, rc), ([], 2))
        self.assertTrue(err.startswith("로드맵이 여럿이다 — 경로를 하나 주라: "), err)

    def test_none(self):
        self.assertEqual(cp.tasks_output([]), ([], "로드맵 없음 — 작업 목록을 바꾸지 않는다", 3))

    def test_select_error(self):
        self.assertEqual(cp.tasks_output([], "목록을 못 읽었다"), ([], "검사 불가 — 목록을 못 읽었다", 3))


class ShortRead(unittest.TestCase):
    """한 번에 읽기(`cat-file --batch`)의 실패 사유 — rc 0 인데 blob 이 출력에 없으면 짧은 읽기, rc 가 0 이 아니면 그 rc."""
    DIR = "docs/superpowers/roadmaps/"
    PATH = DIR + "a/roadmap.md"
    SHA = "a" * 40

    def why(self, rc, out):
        class Batch:
            def raw(self_, *args, data=None):
                return rc, out
        paths, unchecked, failed = cp.candidates(Batch(), {self.PATH: ("100644", "blob", self.SHA)}, self.DIR)
        self.assertEqual((paths, failed), ([self.PATH], {self.PATH}))
        return unchecked[self.PATH]

    def test_empty_output_with_rc0_is_a_short_read(self):
        why = self.why(0, b"")
        self.assertIn("짧게 읽음", why)
        self.assertNotIn("rc 128", why)
        self.assertNotIn("rc 0", why)

    def test_truncated_body_with_rc0_is_a_short_read(self):
        why = self.why(0, ("%s blob 100\n" % self.SHA).encode("ascii") + b"---\ntype: ")
        self.assertIn("짧게 읽음", why)
        self.assertNotIn("rc 128", why)

    def test_nonzero_rc_names_the_rc(self):
        why = self.why(128, b"")
        self.assertIn("rc 128", why)
        self.assertNotIn("짧게 읽음", why)

    def test_cat_batch_returns_the_rc(self):
        class Batch:
            def raw(self_, *args, data=None):
                return 7, b""
        self.assertEqual(cp.cat_batch(Batch(), [self.SHA]), ({}, 7))
        self.assertEqual(cp.cat_batch(Batch(), []), ({}, 0))


class InterviewState(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(cp.parse_interview_state(STATE), {"n": 3, "limit": 20, "last": "포화 판정 1: 아직 — 빈 곳 2개"})

    def test_empty_dispatches(self):
        text = STATE.replace("{coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 1}", "{}")
        self.assertEqual(cp.parse_interview_state(text)["n"], 0)

    def test_no_queue(self):
        self.assertIsNone(cp.parse_interview_state(STATE.split("## audit")[0])["last"])

    def test_bad_inputs(self):
        cases = {
            "no frontmatter": "본문만",
            "unclosed": "---\ntype: context-state\n",
            "wrong type": STATE.replace("type: context-state", "type: context-brief"),
            "old wrong type": STATE.replace("type: context-state", "type: interview-brief"),
            "bad count": STATE.replace("coverage_mapper: 1", "coverage_mapper: x"),
            "no limit": STATE.replace("  research_limit: 20\n", ""),
            "no dispatches": STATE.replace("research_dispatches", "research_other"),
        }
        for name, text in cases.items():
            with self.subTest(name):
                with self.assertRaises(ValueError):
                    cp.parse_interview_state(text)


class InterviewFolders(unittest.TestCase):
    """상태줄 · 지도는 새 · 옛 의도 폴더의 진행 중 일을 함께 세고, 두 키가 같은 폴더면 한 번만 센다."""

    NEW, OLD = "docs/superpowers/intent/", "docs/superpowers/interview/"

    def setUp(self):
        self.top = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(self.top), True)

    def put(self, rel, name, kind="context-state"):
        d = self.top / rel
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(STATE.replace("type: context-state", "type: " + kind), encoding="utf-8")

    def view(self, new, old):
        files, errors = cp.interview_files(str(self.top), new, old, None, cp.Deadline(5))
        return cp.read_interviews(files, errors, cp.Deadline(5))

    def test_statusline_counts_both_folders_once(self):
        self.put(self.NEW, "2026-10-15-t-context.state.md")
        self.put(self.OLD, "2026-10-14-u-interview.state.md", "interview-state")
        iv = self.view(self.NEW, self.OLD)
        self.assertEqual(len(iv["items"]), 2)
        self.assertTrue(cp.interview_segment(iv).endswith(" 외 1"), cp.interview_segment(iv))
        self.assertIn("컨텍스트 쌓기 조사", cp.interview_segment(iv))
        self.assertIn("컨텍스트 쌓기: 진행 중 2개", cp.interview_lines(iv))

    def test_same_folder_counts_once(self):
        self.put(self.OLD, "2026-10-14-u-interview.state.md", "interview-state")
        iv = self.view(self.OLD, self.OLD)
        self.assertEqual(len(iv["items"]), 1)
        self.assertIn("컨텍스트 쌓기: 진행 중 1개", cp.interview_lines(iv))

    def link(self, rel, target):
        path = self.top / rel.rstrip("/")
        path.parent.mkdir(parents=True, exist_ok=True)
        os.symlink(str(self.top / target), str(path))

    def test_same_interview_folder_by_link_is_read_once(self):
        name = "2026-10-15-t-context.state.md"
        self.put(self.NEW, name)
        self.link(self.OLD, self.NEW)
        iv = self.view(self.NEW, self.OLD)
        self.assertEqual([i["path"] for i in iv["items"]], [self.NEW + name])
        self.assertEqual(iv["errors"], [])

    def test_new_folder_linked_to_old_keeps_the_real_folder(self):
        name = "2026-10-14-u-interview.state.md"
        self.put(self.OLD, name, "interview-state")
        self.link(self.NEW, self.OLD)
        iv = self.view(self.NEW, self.OLD)
        self.assertEqual([i["path"] for i in iv["items"]], [self.OLD + name])
        self.assertEqual(iv["errors"], [])

    def test_same_folder_by_other_spelling_counts_once(self):
        self.put(self.NEW, "2026-10-15-t-context.state.md")
        self.assertEqual(len(self.view(self.NEW, "./" + self.NEW)["items"]), 1)

    def test_missing_folder_is_not_compared(self):
        self.put(self.NEW, "2026-10-15-t-context.state.md")
        iv = self.view(self.NEW, self.OLD)   # 옛 폴더가 없다
        self.assertEqual((len(iv["items"]), iv["errors"]), (1, []))

    def test_unreadable_folder_is_not_compared(self):
        """폴더 안을 볼 권한이 없을 때 — 권한을 넘어 읽는 root 에서도 재도록 그 경로의 `stat` · `lstat` 에 오류를 넣는다."""
        self.put(self.NEW, "2026-10-15-t-context.state.md")
        shut = self.top / "locked" / "interview"
        shut.mkdir(parents=True)

        def denied(real):
            def call(path, *a, **k):
                if isinstance(path, (str, os.PathLike)) and Path(path) == shut:
                    raise PermissionError(13, "Permission denied", str(path))
                return real(path, *a, **k)
            return call
        with mock.patch.object(os, "lstat", denied(os.lstat)), mock.patch.object(os, "stat", denied(os.stat)):
            iv = self.view(self.NEW, "locked/interview/")
        self.assertEqual((len(iv["items"]), [e["path"] for e in iv["errors"]]), (1, ["locked/interview"]))

    def test_both_forms_and_finished_pair(self):
        self.put(self.NEW, "2026-10-15-a-context.state.md")
        self.put(self.NEW, "2026-10-15-b-interview.state.md", "interview-state")
        self.put(self.NEW, "2026-10-15-c-context.state.md")
        (self.top / self.NEW / "2026-10-15-c-context.md").write_text("x", encoding="utf-8")   # 짝 결과물이 있다 — 끝난 일
        self.assertEqual(len(self.view(self.NEW, self.NEW)["items"]), 2)

    def pair(self, stem, finished=None, big=None):
        """새 폴더에 상태 파일(머리에 `finished` 칸, None 이면 칸이 없다)과 짝 결과 문서를 둔다."""
        self.put(self.NEW, stem + ".state.md")
        path = self.top / self.NEW / (stem + ".state.md")
        text = path.read_text(encoding="utf-8")
        if finished is not None:
            text = text.replace("type: context-state\n", "type: context-state\nfinished: %s\n" % finished, 1)
        if big is not None:   # big 은 세 바이트짜리 글자들 앞에 둘 글자 수 — 셋을 다 보면 상한 자리에서 글자가 잘리는 경우가 든다
            text = text.replace("finished: no\n", "finished: no\nuser_statements:\n  - text: " + "a" * big + "가" * (cp.STATE_MAX_BYTES // 3 + 1) + "\n", 1)
        path.write_text(text, encoding="utf-8")
        (self.top / self.NEW / (stem + ".md")).write_text("x", encoding="utf-8")
        return self.NEW + path.name

    def test_finished_field_wins_over_the_pair(self):
        going = self.pair("2026-12-29-a-context", "no")
        self.pair("2026-12-29-b-context", "yes")
        self.pair("2026-12-29-c-context")
        self.pair("2026-12-29-d-context", "yes")
        (self.top / self.NEW / "2026-12-29-d-context.md").unlink()   # yes 는 짝이 없어도 끝난 일이다
        iv = self.view(self.NEW, self.NEW)
        self.assertEqual(([i["path"] for i in iv["items"]], iv["errors"]), ([going], []))

    def test_unfinished_pair_too_big_to_parse_is_told(self):
        """크기 상한을 넘는 상태 파일도 끝나지 않았으면 빠뜨리지 않는다 — 짝이 없는 파일과 같이 읽지 못한 까닭이 나온다."""
        big = [self.pair("2026-12-29-%d-context" % n, "no", big=n) for n in range(3)]
        iv = self.view(self.NEW, self.NEW)
        self.assertEqual((iv["items"], [e["path"] for e in iv["errors"]]), ([], big))
        self.assertIn("바이트를 넘는다", iv["errors"][0]["reason"])

    def test_state_file_limit_is_4mb(self):
        """상한은 4MB 다. 꼭 그만큼인 파일은 세고, 한 바이트 넘으면 셀 수 없다고 나온다."""
        self.assertEqual(cp.STATE_MAX_BYTES, 4 * 1024 * 1024)
        name = "2026-12-29-a-context.state.md"
        self.put(self.NEW, name)
        path = self.top / self.NEW / name
        text = path.read_bytes()
        path.write_bytes(text + b"x" * (cp.STATE_MAX_BYTES - len(text)))
        self.assertEqual(len(self.view(self.NEW, self.NEW)["items"]), 1)
        path.write_bytes(text + b"x" * (cp.STATE_MAX_BYTES - len(text) + 1))
        iv = self.view(self.NEW, self.NEW)
        self.assertEqual((iv["items"], len(iv["errors"])), ([], 1))
        self.assertIn("%d바이트를 넘는다" % cp.STATE_MAX_BYTES, iv["errors"][0]["reason"])

    def test_big_files_in_progress_are_counted(self):
        """64KB 를 넘는 상태 파일도 진행 중으로 세고 조사 수를 읽는다 — 라운드 도중(결과 문서 없음)과 마무리 도중(`finished: no`).
        머리가 길어 `finished` 칸이 뒤쪽에 있어도 끝난 일로 빠지지 않는다."""
        words = "user_statements:\n  - text: " + "가" * 70000 + "\n"
        going = ["2026-12-29-a-context", "2026-12-29-b-context", "2026-12-29-c-context"]
        self.put(self.NEW, going[0] + ".state.md")
        self.pair(going[1], "no")
        self.pair(going[2], "no")
        for stem, old, new in ((going[0], "본문.", "가" * 70000), (going[1], "본문.", "가" * 70000),
                               (going[2], "finished: no\n", words + "finished: no\n")):
            path = self.top / self.NEW / (stem + ".state.md")
            path.write_text(path.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
            self.assertGreater(path.stat().st_size, 3 << 16)
        iv = self.view(self.NEW, self.NEW)
        self.assertEqual(iv["errors"], [])
        self.assertEqual([(i["path"], i["n"], i["limit"]) for i in iv["items"]], [(self.NEW + s + ".state.md", 3, 20) for s in going])
        self.assertEqual(cp.interview_segment(iv), "컨텍스트 쌓기 조사 3/20 외 2")
        self.assertEqual(cp.interview_lines(iv)[0], "컨텍스트 쌓기: 진행 중 3개")

    def test_broken_bytes_do_not_hide_an_unfinished_pair(self):
        """UTF-8 이 아닌 바이트가 있어도 머리의 `finished: no` 를 읽을 수 있으면 셀 수 없다고 까닭과 함께 나온다.
        칸을 읽지 못하거나 `yes` 거나 칸이 없으면 짝 결과 문서가 있는 끝난 일이다."""
        no = b"finished: no\n"
        for name, finished, change, told in (
                ("작은 파일의 끝", "no", lambda t: t + b"\xff", True),
                ("64KB 를 넘는 파일의 끝", "no", lambda t: t + b"x" * (1 << 16) + b"\xff", True),
                ("머리의 다른 줄", "no", lambda t: t.replace(no, no + b"note: \xff\n"), True),
                ("칸의 값", "no", lambda t: t.replace(no, b"finished: no\xff\n"), False),
                ("칸의 이름", "no", lambda t: t.replace(no, b"fini\xffshed: no\n"), False),
                ("칸 두 줄 가운데 하나", "no", lambda t: t.replace(no, no + b"finished: \xff\n"), False),
                ("머리의 첫 줄", "no", lambda t: b"\xff" + t, False),
                ("yes", "yes", lambda t: t + b"\xff", False),
                ("칸 없음", None, lambda t: t + b"\xff", False)):
            with self.subTest(name):
                rel = self.pair("2026-12-29-a-context", finished)
                before = (self.top / rel).read_bytes()
                (self.top / rel).write_bytes(change(before))
                self.assertNotEqual((self.top / rel).read_bytes(), before, "전제: 바꿨다")
                iv = self.view(self.NEW, self.NEW)
                self.assertEqual(iv, {"items": [], "errors": [{"path": rel, "reason": "UTF-8 이 아니다"}] if told else []})
                self.assertEqual(cp.interview_segment(iv), "컨텍스트 쌓기 셀 수 없음" if told else "")
                self.assertEqual(any(rel in line and "셀 수 없음(UTF-8 이 아니다)" in line for line in cp.interview_lines(iv)), told)

    def test_unopenable_pair_stays_finished(self):
        path = self.top / self.pair("2026-12-29-a-context", "no")
        path.unlink()
        os.symlink("loop", str(path))
        self.assertEqual(self.view(self.NEW, self.NEW), {"items": [], "errors": []})

    def test_file_limit_counts_only_unfinished(self):
        with mock.patch.object(cp, "STATE_FILES_MAX", 2):
            for n in range(4):
                self.pair("2026-12-29-f%d-context" % n)
            self.assertEqual(self.view(self.NEW, self.NEW), {"items": [], "errors": []})
            for n in range(3):
                self.pair("2026-12-29-g%d-context" % n, "no")
            self.assertIn("2개를 넘는다(3개)", self.view(self.NEW, self.NEW)["errors"][0]["reason"])

    def test_reading_pairs_is_inside_the_time_budget(self):
        self.pair("2026-12-29-a-context", "no")
        with self.assertRaises(cp.TimedOut):
            cp.interview_files(str(self.top), self.NEW, self.NEW, None, cp.Deadline(-1))

    def test_parse_accepts_both_state_kinds(self):
        for kind in ("context-state", "interview-state"):
            self.assertEqual(cp.parse_interview_state(STATE.replace("type: context-state", "type: " + kind))["n"], 3)

    def test_show_label_words(self):
        out = "\n".join(cp.interview_lines(self.view(self.NEW, self.OLD)))
        self.assertIn("컨텍스트 쌓기: 진행 중 없음", out)
        self.assertNotIn("인터뷰", out)
        self.assertNotIn("인터뷰", "\n".join(cp.interview_lines(None)))

    def test_linked_old_folder_is_reported(self):
        self.put(self.NEW, "2026-10-15-t-context.state.md")
        (self.top / "docs/superpowers/real").mkdir(parents=True)
        os.symlink(str(self.top / "docs/superpowers/real"), str(self.top / "docs/superpowers/interview"))
        iv = self.view(self.NEW, self.OLD)
        self.assertEqual(len(iv["items"]), 1)
        self.assertIn("의도 폴더 경로에 링크가 있다", iv["errors"][0]["reason"])


class Failed(unittest.TestCase):
    def test_failed_report_renders(self):
        r = cp.failed_report(RM, "사유")
        self.assertEqual(r["exit"], 3)
        self.assertTrue(cp.first_line(r).startswith("로드맵 상태 — 블록 0개"))


class CodeStamp(unittest.TestCase):
    def test_stamp_covers_roadmap_logic_files(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for name in cp.CODE_STAMP_FILES:
                Path(d, name).write_text("x", encoding="utf-8")
            old = cp.SCRIPTS
            cp.SCRIPTS = Path(d)
            try:
                for edited in ("roadmap_model.py", "section6.py", "check_bundle_coverage.py", "repo_defaults.py"):
                    self.assertIn(edited, cp.CODE_STAMP_FILES)
                    before = cp.code_stamp()
                    Path(d, edited).write_text("changed-longer", encoding="utf-8")
                    self.assertNotEqual(before, cp.code_stamp(), edited)
            finally:
                cp.SCRIPTS = old


class UserSettingsStamp(unittest.TestCase):
    """사용자 설정 파일(devbrew.md)이 바뀌면 상태줄 캐시를 다시 계산한다 — 해결자가 그 파일을 읽는다."""

    def setUp(self):
        from unittest import mock
        self.conf = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.conf, True)
        p = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.conf})
        p.start()
        self.addCleanup(p.stop)

    def key(self):
        class FakeRepo:
            def git(self, *args):
                return 0, "refs/heads/main abc \n"
        return cp.cache_key(FakeRepo(), "c0ffee", "refs/remotes/origin/main", "map", [(RM, "blob")])

    def test_stamp_follows_the_file(self):
        f = Path(self.conf, "devbrew.md")
        absent = cp.user_settings_stamp()
        k0 = self.key()
        f.write_text("---\nmodel_top: opus\n---\n", encoding="utf-8")
        present = cp.user_settings_stamp()
        self.assertNotEqual(absent, present)
        k1 = self.key()
        self.assertNotEqual(k0, k1)
        f.write_text("---\nmodel_top: sonnet-longer\n---\n", encoding="utf-8")
        self.assertNotEqual(present, cp.user_settings_stamp())
        self.assertNotEqual(k1, self.key())
        self.assertEqual(cp.user_settings_stamp(), cp.user_settings_stamp())   # 같은 파일이면 같은 도장

    def test_stamp_survives_missing_home(self):
        from unittest import mock
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": ""}), \
                mock.patch.object(cp.repo_defaults.Path, "home", side_effect=RuntimeError("no home")):
            self.assertEqual(cp.user_settings_stamp(), "devbrew.md:-")


class BrokenSettingsRecommended(unittest.TestCase):
    """해결자가 레포 설정을 읽지 못하면(SettingsError) 권장 수를 기본값으로 단정하지 않는다."""

    def test_settings_error_leaves_recommended_unknown(self):
        import json
        tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", PYTHONDONTWRITEBYTECODE="1")
        subprocess.run(["git", "init", "-q", tmp], check=True, env=env)
        path = os.path.join(tmp, "roadmap.md")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("---\ntype: roadmap\nparallel_default: 2\nparallel_default: 4\n---\n# 로드맵\n")
        script = Path(__file__).resolve().parent.parent / "scripts" / "roadmap_status.py"
        out = subprocess.run([sys.executable, str(script), "--json", "--roadmap-file", path], cwd=tmp, env=env,
                             capture_output=True, text=True, encoding="utf-8")
        r = json.loads(out.stdout)
        self.assertTrue(any("같은 키가 둘이다" in e for e in r["format_errors"]), r["format_errors"])
        self.assertEqual(cp.recommended(r), (None, "레포 설정을 읽지 못해 권장 수를 모른다"))


class Parallel(unittest.TestCase):
    def test_parallel_with_skips_dependents_and_done(self):
        blocks = [{"id": "A", "stage": "설계 중", "deps": []}, {"id": "B", "stage": "준비", "deps": ["A"]},
                  {"id": "C", "stage": "준비", "deps": []}, {"id": "D", "stage": "머지됨", "deps": []}]
        got = roadmap_status.parallel_with(blocks, [{"blocks": ["A", "C"], "paths": ["src/x"]}])
        self.assertEqual(got["A"], [{"id": "C", "overlap": ["src/x"]}])
        self.assertEqual([p["id"] for p in got["B"]], ["C"])
        self.assertEqual(got["D"], [])


def impl_done_block(bid="R5", branch="feature/a", **extra):
    return blk(bid, "구현 끝", "in_progress", branch_states=[{"branch": branch, "tip": "abcdef12", "merged": None}],
               **extra)


class Overlay(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ledger = self.tmp / "progress.md"
        self.ledger.write_text("# SDD ledger — plan: p\nTask 1: Ruling: 가 — 왜 — 비용\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(str(self.tmp))

    def machine(self, pr=None, ledger_for=None):
        data = cs.empty()
        if pr:
            data["PR"].append({"브랜치": "feature/a", "번호": "#12", "상태": pr, "확인한 때": "2026-10-17 10:00",
                               "headRefOid": "a" * 40, "교차 레포": "아니오", "baseRefName": "main",
                               "mergeCommit": "-", "쓴 세션": "session-aaaa1111"})
        if ledger_for:
            data["실행 원장"].append({"에픽": ledger_for, "계획": "p.md", "원장": str(self.ledger), "읽은 줄": "0"})
        return lambda rel: (data, None)

    def test_open_pr_in_machine_turns_impl_done_into_pr(self):
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], self.machine(pr="열림"), True, default_short="main")
        self.assertEqual(r["blocks"][0]["stage"], "PR")
        self.assertEqual(r["blocks"][0]["task_status"], "in_progress")

    def test_unknown_pr_keeps_stage_and_says_so(self):
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], self.machine(), True, default_short="main")
        self.assertEqual(r["blocks"][0]["stage"], "구현 끝")
        self.assertIn("    PR: 알 수 없음 — PR 캐시에 없다 — 리더가 채운다", self.show_lines(r))

    def test_statusline_mode_reads_the_pr_cache(self):
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], self.machine(pr="열림"), False, default_short="main")
        self.assertEqual((r["blocks"][0]["stage"], r["blocks"][0]["pr"]["number"]), ("PR", "#12"))

    def test_statusline_mode_reads_no_ledger_and_no_rulings(self):
        r = report([impl_done_block(rulings_archived=["- 보관"])])
        cp.overlay([(RM, r)], self.machine(ledger_for="R5"), False,
                   read=lambda path, limit: self.fail("원장을 읽었다"))
        self.assertNotIn("rulings", r["blocks"][0])

    def test_gh_fallback_is_gone(self):
        for name in ("gh_lookup_for", "GH_STATES", "GH_CALL_CAP", "shutil"):
            self.assertFalse(hasattr(cp, name), name)

    def test_cmd_statusline_gathers_without_detail(self):
        seen = {}
        orig = (cp.gather, cp.stdin_dir)

        def fake(cwd, arg, deadline, ctx, detail=True, workers=0):
            seen["detail"], seen["workers"] = detail, workers
            return {"items": [], "interview": None, "notes": [], "minutes": None, "select_error": None}
        cp.gather, cp.stdin_dir = fake, lambda: str(self.tmp)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                cp.cmd_statusline()
        finally:
            cp.gather, cp.stdin_dir = orig
        self.assertIs(seen.get("detail"), False)
        self.assertEqual(seen.get("workers"), 1)    # 상태줄은 로드맵을 하나씩 계산한다

    def test_relative_ledger_path_is_unreadable_not_resolved(self):
        (self.tmp / "rel.md").write_text("Task 1: Ruling: 가\n", encoding="utf-8")
        data = cs.empty()
        data["실행 원장"].append({"에픽": "R5", "계획": "p.md", "원장": "rel.md", "읽은 줄": "0"})
        r = report([impl_done_block()])
        cwd = os.getcwd()
        os.chdir(str(self.tmp))
        try:
            cp.overlay([(RM, r)], lambda rel: (data, None), True)
        finally:
            os.chdir(cwd)
        b = r["blocks"][0]
        self.assertEqual(b["ledger_failures"], [{"path": "rel.md", "reason": "절대 경로가 아니다"}])
        self.assertIsNone(b["rulings"])
        lines = self.show_lines(r)
        self.assertIn("    원장 읽기 불가: rel.md — 절대 경로가 아니다", lines)
        self.assertFalse([l for l in lines if "실행 원장도 설계문서" in l])

    def test_ledger_count_is_capped_and_cut_is_disclosed(self):
        data = cs.empty()
        for _ in range(cp.LEDGER_MAX_COUNT + 7):
            data["실행 원장"].append({"에픽": "R5", "계획": "p.md", "원장": str(self.ledger), "읽은 줄": "0"})
        reads = []
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], lambda rel: (data, None), True,
                   read=lambda path, limit: reads.append(path) or "Task 1: Ruling: 가\n")
        self.assertEqual(len(reads), cp.LEDGER_MAX_COUNT)
        self.assertEqual(r["blocks"][0]["ledger_cut"], "원장 %d개 중 %d개만 읽음" % (cp.LEDGER_MAX_COUNT + 7,
                                                                           cp.LEDGER_MAX_COUNT))
        self.assertIn("    원장 %d개 중 %d개만 읽음" % (cp.LEDGER_MAX_COUNT + 7, cp.LEDGER_MAX_COUNT), self.show_lines(r))

    def test_ledger_reads_stop_when_deadline_is_spent(self):
        r = report([impl_done_block()])
        dl = cp.Deadline(0)
        time.sleep(0.01)
        cp.overlay([(RM, r)], self.machine(ledger_for="R5"), True,
                   read=lambda path, limit: self.fail("기한이 지났는데 읽었다"), deadline=dl)
        self.assertEqual(r["blocks"][0]["ledger_failures"][0]["reason"], "시간 초과")

    def test_unreadable_ledger_merges_archive_and_says_so(self):
        good = self.tmp / "plan2.md"
        good.write_text("Task 1: Ruling: 둘째 계획\n", encoding="utf-8")
        data = cs.empty()
        for name in (str(self.tmp / "plan1-missing.md"), str(good)):
            data["실행 원장"].append({"에픽": "R5", "계획": "p.md", "원장": name, "읽은 줄": "0"})
        r = report([impl_done_block(rulings_archived=["- Task 1: Ruling: 첫째 계획 보관"])])
        cp.overlay([(RM, r)], lambda rel: (data, None), True)
        lines = self.show_lines(r)
        self.assertIn("    R5: Task 1: Ruling: 둘째 계획", lines)
        self.assertIn("    R5: - Task 1: Ruling: 첫째 계획 보관", lines)
        self.assertIn("    원장 읽기 불가: %s — 파일이 없다" % (self.tmp / "plan1-missing.md"), lines)
        self.assertFalse([l for l in lines if "실행 원장도 설계문서" in l])

    def test_unreadable_ledger_without_archive_is_uncountable_with_its_own_reason(self):
        data = cs.empty()
        data["실행 원장"].append({"에픽": "R5", "계획": "p.md", "원장": str(self.tmp / "gone.md"), "읽은 줄": "0"})
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], lambda rel: (data, None), True)
        lines = self.show_lines(r)
        self.assertIn("    R5: 셀 수 없음 — 실행 원장을 읽지 못했고 설계문서 `## 판정` 도 없다", lines)

    def test_partial_merge_needs_the_exact_impl_done_shape(self):
        near = blk("R5", "일부 머지 1/2", "in_progress", reason="feature/a — 구현 끝없음 · x",
                   branch_states=[{"branch": "feature/a", "tip": "abcdef12", "merged": None}])
        exact = blk("R6", "일부 머지 1/2", "in_progress", reason="feature/b — 구현 끝 · x",
                    branch_states=[{"branch": "feature/b", "tip": "abcdef12", "merged": None}])
        r = report([near, exact])
        cp.overlay([(RM, r)], self.machine(), True, default_short="main")
        self.assertNotIn("pr", r["blocks"][0])
        self.assertIn("pr", r["blocks"][1])

    def test_rulings_ledger_then_archive_then_uncountable(self):
        r = report([impl_done_block("R5"), impl_done_block("R6", rulings_archived=["- 보관 판정"]),
                    impl_done_block("R7"), blk("R0", "머지됨", "completed")])
        cp.overlay([(RM, r)], self.machine(ledger_for="R5"), True)
        got = dict((b["id"], b.get("rulings", "없음 키")) for b in r["blocks"])
        self.assertEqual(got, {"R5": ["Task 1: Ruling: 가 — 왜 — 비용"], "R6": ["- 보관 판정"], "R7": None,
                               "R0": "없음 키"})
        self.assertIn("    R7: 셀 수 없음 — 실행 원장도 설계문서 `## 판정` 도 없다", self.show_lines(r))

    def test_broken_machine_is_shown_not_emptied(self):
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], lambda rel: (None, "3줄: 모르는 절 'x'"), False)
        self.assertIsNone(r["machine"])
        self.assertIn("기계 상태를 읽지 못했다 — 3줄: 모르는 절 'x'", self.show_lines(r))

    def test_overlap_lines_show_content(self):
        r = report(BASE, overlaps=[{"blocks": ["R1", "R2"], "paths": ["src/x.py", "docs/y/"]}])
        lines = self.show_lines(r)
        self.assertIn("경로 예약 겹침(정보): 1개", lines)
        self.assertIn("    R1 ↔ R2: src/x.py · docs/y/", lines)

    def test_partial_merge_counts_as_implementation(self):
        counts, other = cp.bucket_counts([(RM, report([blk("R5", "일부 머지 1/3", "in_progress")]))])
        self.assertEqual((counts["구현"], other), (1, 0))

    def test_code_stamp_covers_state_computation_modules(self):
        # 기계 상태는 캐시 밖이라 state_path · ledger_marker 는 열쇠가 아니다(컨텍스트 쌓기 지원 토글이 캐시를 밀지 않는다)
        for name in ("conductor_state.py", "repo_defaults.py"):
            self.assertIn(name, cp.CODE_STAMP_FILES)
        self.assertNotIn("state_path.py", cp.CODE_STAMP_FILES)

    def test_machine_for_catches_format_error(self):
        class FakeRepo:
            cwd = "/nonexistent"

            def line(self, *args):
                return ".git"
        orig = (cs.parse_machine, cp.read_capped)

        def boom(text, rel):
            raise cp.FormatError("깨짐")
        cs.parse_machine, cp.read_capped = boom, lambda path, limit: "x"
        try:
            data, why = cp.machine_for(FakeRepo(), RM)
        finally:
            cs.parse_machine, cp.read_capped = orig
        self.assertIsNone(data)
        self.assertIn("깨짐", why)

    def test_machine_for_reports_fifo_oversize_and_link_instead_of_hanging(self):
        top = self.tmp / "top"
        subprocess.run(["git", "init", "-q", str(top)], check=True)
        repo = cp.Repo(str(top), cp.Deadline(5))
        path = cs.machine_path(top / ".claude" / "spec-distill", RM)
        path.parent.mkdir(parents=True)
        os.mkfifo(str(path))
        data, why = cp.machine_for(repo, RM)
        self.assertIsNone(data)
        self.assertIn("일반 파일이 아니다", why)
        os.remove(str(path))
        path.write_text("x" * (cp.MACHINE_MAX_BYTES + 1), encoding="utf-8")
        data, why = cp.machine_for(repo, RM)
        self.assertIsNone(data)
        self.assertIn("넘는다", why)
        os.remove(str(path))
        (self.tmp / "real.md").write_text("---\n", encoding="utf-8")
        os.symlink(str(self.tmp / "real.md"), str(path))
        data, why = cp.machine_for(repo, RM)
        self.assertIsNone(data)
        self.assertIn("링크다", why)
        os.remove(str(path))
        self.assertEqual(cp.machine_for(repo, RM), (cs.empty(), None))

    def show_lines(self, r):
        return cp.show_text([(RM, r)], NO_IV, [], lambda rep: "첫 줄", None).split("\n")


def pr_row(num, state, cross="아니오", base="main", when="2026-10-17 10:00", branch="feature/a"):
    return {"브랜치": branch, "번호": num, "상태": state, "확인한 때": when, "headRefOid": "a" * 40, "교차 레포": cross,
            "baseRefName": base, "mergeCommit": "-", "쓴 세션": "session-aaaa1111"}


def epic_pr_row(num, epic="R5", branch="feature/a"):
    return {"에픽": epic, "브랜치": branch, "번호": num, "적은 때": "2026-10-23 09:00", "쓴 세션": "session-aaaa1111"}


def recorded_fixture():
    """적은 #7(머지됨) 곁에 이름으로 먼저 잡히는 줄 — 상태 보기는 열린 #9, 머지된 PR 목록은 더 새 머지 #11 을 고른다."""
    return [pr_row("#7", "머지됨"), pr_row("#9", "열림"), pr_row("#11", "머지됨")]


class PrCache(unittest.TestCase):
    """PR 은 PR 캐시만 읽는다 — 같은 head 이름의 fork · 다른 base PR 은 고르지 않고, 줄 순서가 고르기를 바꾸지 않는다."""

    def overlaid(self, rows, default_short="main"):
        data = cs.empty()
        data["PR"].extend(rows)
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], lambda rel: (data, None), True, default_short=default_short)
        return r["blocks"][0]

    def test_fork_row_written_last_does_not_decide(self):
        b = self.overlaid([pr_row("#12", "열림"), pr_row("#99", "열림", cross="예")])
        self.assertEqual((b["stage"], b["pr"]["number"]), ("PR", "#12"))
        b = self.overlaid([pr_row("#12", "닫힘"), pr_row("#99", "열림", cross="예")])
        self.assertEqual((b["stage"], b["pr"]["number"], b["pr"]["state"]), ("구현 끝", "#12", "닫힘"))

    def test_other_base_is_ignored(self):
        b = self.overlaid([pr_row("#12", "닫힘"), pr_row("#50", "열림", base="release")])
        self.assertEqual((b["stage"], b["pr"]["number"]), ("구현 끝", "#12"))

    def test_open_first_then_newest_regardless_of_order(self):
        for rows in ([pr_row("#7", "닫힘"), pr_row("#9", "열림"), pr_row("#11", "머지됨")],
                     [pr_row("#11", "머지됨"), pr_row("#9", "열림"), pr_row("#7", "닫힘")]):
            self.assertEqual(self.overlaid(rows)["pr"]["number"], "#9")
        for rows in ([pr_row("#7", "닫힘"), pr_row("#11", "닫힘")], [pr_row("#11", "닫힘"), pr_row("#7", "닫힘")]):
            self.assertEqual(self.overlaid(rows)["pr"]["number"], "#11")

    def test_only_foreign_rows_mean_no_own_pr(self):
        b = self.overlaid([pr_row("#99", "열림", cross="예"), pr_row("#50", "열림", base="dev")])
        self.assertEqual(b["stage"], "구현 끝")
        self.assertEqual(cp.pr_text(b["pr"]), "없음(PR 캐시 — fork PR 1개 · base dev 로 연 PR 1개는 세지 않았다)")

    def test_stacked_prs_are_counted_by_base_name(self):
        b = self.overlaid([pr_row("#20", "열림", base="feature/a"), pr_row("#21", "닫힘", base="feature/a"),
                           pr_row("#22", "열림", base="feature/b"), pr_row("#99", "열림", cross="예"),
                           pr_row("#98", "닫힘", cross="예", base="dev")])
        self.assertEqual(cp.pr_text(b["pr"]), "없음(PR 캐시 — fork PR 2개 · base feature/a 로 연 PR 2개 · "
                                              "base feature/b 로 연 PR 1개는 세지 않았다)")

    def test_no_pr_marker_states_when_it_was_checked(self):
        b = self.overlaid([cs.no_pr_row("feature/a", "2026-10-22 09:00", "session-aaaa1111")])
        self.assertEqual(b["stage"], "구현 끝")
        self.assertEqual(cp.pr_text(b["pr"]), "없음(PR 캐시 — 확인함 · PR 0개 · 2026-10-22 09:00)")
        b = self.overlaid([cs.no_pr_row("feature/a", "2026-10-22 09:00", "session-aaaa1111")], default_short=None)
        self.assertEqual(b["pr"]["state"], "없음")

    def test_unknown_default_branch_does_not_guess(self):
        b = self.overlaid([pr_row("#12", "열림")], default_short=None)
        self.assertEqual((b["stage"], b["pr"]["state"]), ("구현 끝", "알 수 없음"))
        self.assertEqual(b["pr"]["source"], cp.PR_NO_DEFAULT)

    def test_other_branch_rows_are_not_this_branch(self):
        b = self.overlaid([pr_row("#3", "열림", branch="feature/b")])
        self.assertEqual(cp.pr_text(b["pr"]), "알 수 없음 — PR 캐시에 없다 — 리더가 채운다")

    def test_fingerprint_ignores_order_and_sees_one_cell(self):
        a, b = pr_row("#1", "열림"), pr_row("#2", "닫힘")
        fp = cp.pr_cache_fingerprint({"PR": [a, b]})
        self.assertEqual(fp, cp.pr_cache_fingerprint({"PR": [b, a]}))
        self.assertNotEqual(fp, cp.pr_cache_fingerprint({"PR": [a, dict(b, 상태="머지됨")]}))
        self.assertNotEqual(fp, cp.pr_cache_fingerprint({"PR": [a, dict(b, mergeCommit="b" * 40)]}))
        self.assertEqual(cp.pr_cache_fingerprint(None), cp.pr_cache_fingerprint(cs.empty()))
        self.assertNotEqual(fp, cp.pr_cache_fingerprint(cs.empty()))

    def test_fingerprint_includes_epic_pr(self):
        a = pr_row("#1", "열림")
        fp = cp.pr_cache_fingerprint({"PR": [a]})
        self.assertEqual(fp, cp.pr_cache_fingerprint({"PR": [a], "에픽 PR": []}))
        self.assertNotEqual(fp, cp.pr_cache_fingerprint({"PR": [a], "에픽 PR": [epic_pr_row("#1")]}))
        self.assertNotEqual(cp.pr_cache_fingerprint({"PR": [a], "에픽 PR": [epic_pr_row("#1")]}),
                            cp.pr_cache_fingerprint({"PR": [a], "에픽 PR": [epic_pr_row("#2")]}))

    def test_pr_fact_uses_recorded(self):
        rows, rec = recorded_fixture(), [epic_pr_row("#7")]
        got = cp.pr_fact(rows, "feature/a", "main", cp.PR_MISSING, epic="R5", epic_rows=rec)
        self.assertEqual((got["number"], got["state"], got["source"]), ("#7", "머지됨", "PR 캐시 — 적은 번호"))
        self.assertEqual(cp.pr_fact(rows, "feature/a", "main", cp.PR_MISSING)["number"], "#9")  # 양의 짝
        self.assertEqual(cp.pr_fact(rows, "feature/a", "main", cp.PR_MISSING, epic="R9", epic_rows=rec)["number"], "#9")
        gone = cp.pr_fact([r for r in rows if r["번호"] != "#7"], "feature/a", "main", cp.PR_MISSING,
                          epic="R5", epic_rows=rec)
        self.assertEqual((gone["number"], gone["state"]), ("#7", "알 수 없음"))
        self.assertIn("PR #7 캐시에 없음", cp.pr_text(gone))
        data = cs.empty()
        data["PR"].extend(rows)
        data["에픽 PR"].extend(rec)
        r = report([impl_done_block()])
        cp.overlay([(RM, r)], lambda rel: (data, None), True, default_short="main")
        self.assertEqual((r["blocks"][0]["stage"], r["blocks"][0]["pr"]["number"]), ("구현 끝", "#7"))
        self.assertEqual(self.overlaid(rows)["pr"]["number"], "#9")  # 양의 짝: 적은 번호 없으면 지금 그대로

    def test_merged_prs_uses_recorded(self):
        rows, rec = recorded_fixture(), [epic_pr_row("#7")]
        b = blk("R5", "머지됨", "completed", branch_states=[{"branch": "feature/a", "tip": None, "merged": "x"}])
        self.assertEqual([p["number"] for _br, p in cp.merged_prs(b, rows, "main", epic_rows=rec)], ["#7"])
        self.assertEqual([p["number"] for _br, p in cp.merged_prs(b, rows, "main")], ["#11"])  # 양의 짝
        data = cs.empty()
        data["PR"].extend(rows)
        data["에픽 PR"].extend(rec)
        r = report([b])
        cp.overlay([(RM, r)], lambda rel: (data, None), True, focus="R5", default_short="main")
        self.assertEqual([p["number"] for _br, p in r["blocks"][0]["merged_prs"]], ["#7"])

    def test_statusline_segment_age(self):
        now = cp.datetime.datetime(2026, 10, 17, 15, 30)
        with_rows = {"machine": {"PR": [pr_row("#1", "열림", when="2026-10-17 10:00"),
                                        pr_row("#2", "닫힘", when="2026-10-17 13:00")]}}
        self.assertEqual(cp.pr_cache_segment([(RM, with_rows)], now), "PR 캐시 2시간 전")
        self.assertEqual(cp.pr_cache_segment([(RM, {"machine": cs.empty()})], now), "PR 캐시 없음")
        self.assertEqual(cp.pr_cache_segment([(RM, {"machine": None, "machine_error": "깨짐"})], now), "PR 캐시 읽기 불가")
        bad = {"machine": {"PR": [pr_row("#1", "열림", when="어제")]}}
        self.assertEqual(cp.pr_cache_segment([(RM, bad)], now), "PR 캐시 나이 모름(확인한 때를 읽지 못했다)")
        future = {"machine": {"PR": [pr_row("#1", "열림", when="2026-10-18 10:00")]}}
        self.assertEqual(cp.pr_cache_segment([(RM, future)], now), "PR 캐시 0시간 전")
        broken = {"machine": None, "machine_error": "깨짐"}
        self.assertEqual(cp.pr_cache_segment([(RM, with_rows), ("other/roadmap.md", broken)], now),
                         "PR 캐시 2시간 전(일부 읽기 불가)")
        self.assertEqual(cp.pr_cache_segment([(RM, broken), ("other/roadmap.md", bad)], now),
                         "PR 캐시 나이 모름(확인한 때를 읽지 못했다)(일부 읽기 불가)")
        self.assertEqual(cp.pr_cache_segment([(RM, with_rows), ("other/roadmap.md", {"machine": None})], now),
                         "PR 캐시 2시간 전")

    def test_statusline_puts_the_segment_after_fetch_time(self):
        line = cp.statusline_text([(RM, report(BASE, 1))], IV, 5, None, "main", "PR 캐시 3시간 전")
        self.assertTrue(line.endswith(" · 받은 지 5분(어느 원격 · 브랜치든) · PR 캐시 3시간 전 · 컨텍스트 쌓기 조사 3/20 외 1"), line)
        self.assertEqual(cp.statusline_text([], NO_IV, 5, None, "main", "PR 캐시 없음"), "")

    def test_machine_reader_reads_each_file_once(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(tmp), True)
        subprocess.run(["git", "init", "-q", str(tmp)], check=True)
        repo = cp.Repo(str(tmp), cp.Deadline(5))
        path = cs.machine_path(tmp / ".claude" / "spec-distill", RM)
        path.parent.mkdir(parents=True)
        data = cs.empty()
        data["PR"].append(pr_row("#1", "열림"))
        path.write_text(cs.render_machine(RM, data), encoding="utf-8")
        reads, orig = [], cp.read_capped
        cp.read_capped = lambda p, limit: reads.append(p) or orig(p, limit)
        try:
            read = cp.machine_reader(repo)
            got = [read(RM), read(RM), read(RM.replace("roadmap.md", "A1.md"))]
        finally:
            cp.read_capped = orig
        self.assertEqual(len(reads), 1)
        self.assertEqual(got[0][0]["PR"][0]["번호"], "#1")
        self.assertIsNone(got[2][0])
        self.assertIn("다른 로드맵", got[2][1])


class EpicView(unittest.TestCase):
    def rep(self):
        data = cs.empty()
        data["자원"].append({"종류": "worktree", "경로": "/w/r5", "에픽": "R5", "용도": "구현", "만든 때": "2026-10-17"})
        data["기다리는 질문"].append({"에픽": "R5", "기대는 일": "구현", "질문": "새 결정 하나"})
        r5 = blk("R5", "일부 머지 1/3", "in_progress", deps=["R1"], bundle="docs/rm/R5.md",
                 specs=["docs/s.md"], plans=["docs/p2.md"],
                 branch_states=[{"branch": "feature/a", "tip": "aaaaaaaa1", "merged": "기본 브랜치의 머지 커밋 1"},
                                {"branch": "feature/b", "tip": "bbbbbbbb2", "merged": None},
                                {"branch": "feature/c", "tip": None, "merged": None}],
                 parallel=[{"id": "R10", "overlap": ["src/x"]}], extras={"크기": "큼", "순서 이유": "R2a 뒤"},
                 rulings=None)
        r = report([blk("R1", "머지됨", "completed"), r5],
                   handoffs=[{"item": "넘길 일", "giver": "R2", "receiver": "R5", "spec": "s", "state": "열림",
                              "basis": "R5 설계 중"},
                             {"item": "끝난 일", "giver": "R5", "receiver": "R8", "spec": "s", "state": "확인됨",
                              "basis": "b"}])
        r["machine"], r["machine_error"] = data, None
        return r

    def test_drill_down_lines(self):
        lines, rc = cp.epic_view(RM, self.rep(), "R5")
        text = "\n".join(lines)
        self.assertEqual(rc, 0)
        for want in ("R5 에픽 R5 — 일부 머지 1/3", "  묶음: docs/rm/R5.md", "  설계문서: docs/s.md", "  계획: docs/p2.md",
                     "  브랜치: feature/a(머지됨) · feature/b(진행 — bbbbbbbb) · feature/c(아직 없음)",
                     "  의존: R1(머지됨)", "  동시에 갈 수 있는 에픽: R10(경로 예약 겹침: src/x)",
                     "  크기: 큼", "  순서 이유: R2a 뒤", "  열린 넘김: 1개", "    받음 ← R2: 넘길 일 · 열림 · R5 설계 중",
                     "  판정 줄: 셀 수 없음 — 실행 원장도 설계문서 `## 판정` 도 없다",
                     "  자원: worktree /w/r5(구현)", "  기다리는 질문: 새 결정 하나"):
            self.assertIn(want, text)
        self.assertNotIn("끝난 일", text)

    def test_unknown_epic(self):
        lines, rc = cp.epic_view(RM, self.rep(), "R9")
        self.assertEqual(rc, 2)
        self.assertIn("있는 에픽: R1 · R5", lines[0])

    def test_cli_rejects_bad_epic_and_tasks_with_epic(self):
        self.assertEqual(cp.main(["show", RM, "r5"]), 2)
        self.assertEqual(cp.main(["show", "--tasks", RM, "R5"]), 2)

    def test_none_is_uncountable_not_empty(self):
        r = self.rep()
        r["handoffs"] = None
        r["blocks"][1]["parallel"] = None
        text = "\n".join(cp.epic_view(RM, r, "R5")[0])
        self.assertIn("  열린 넘김: 셀 수 없음", text)
        self.assertNotIn("열린 넘김: 없음", text)
        self.assertIn("  동시에 갈 수 있는 에픽: 셀 수 없음", text)

    def test_machine_error_ruling_line_and_single_prefix(self):
        r = self.rep()
        r["machine"], r["machine_error"] = None, "기계 상태 파일을 읽지 못했다: /x (권한 없음)"
        text = "\n".join(cp.epic_view(RM, r, "R5")[0])
        self.assertIn("  판정 줄: 셀 수 없음 — 기계 상태를 읽지 못해 원장을 모른다", text)
        self.assertNotIn("실행 원장도 설계문서", text)
        self.assertNotIn("기계 상태를 읽지 못했다 — 기계 상태 파일을", text)
        self.assertIn("  기계 상태 파일을 읽지 못했다: /x", text)
        shown = cp.show_text([(RM, r)], None, [], cp.first_line)
        self.assertNotIn("기계 상태를 읽지 못했다 — 기계 상태 파일을", shown)
        self.assertIn("기계 상태를 읽지 못해 원장을 모른다", shown)

    def view(self, r, epic="R5"):
        return "\n".join(cp.epic_view(RM, r, epic)[0])

    def test_pr_rulings_and_path_lines(self):
        r = self.rep()
        b = r["blocks"][1]
        b["pr"] = {"number": "#12", "state": "열림", "source": "기계 상태"}
        b["rulings"], b["rulings_source"] = ["- 판정 하나", "- 판정 둘"], "실행 원장"
        text = self.view(r)
        self.assertIn("  PR: " + cp.pr_text(b["pr"]), text)
        self.assertIn("  판정 줄: 2개(실행 원장)", text)
        self.assertIn("    - 판정 하나", text)
        self.assertIn("    - 판정 둘", text)
        self.assertIn("  로드맵: " + RM, text)

    def test_ruling_line_by_stage(self):
        r = self.rep()
        b = r["blocks"][1]
        del b["rulings"]
        for stage, want in (("계획", "  판정 줄: 아직 없음(구현 전)"), ("머지됨", "  판정 줄: 없음 — 판정 기록 없이 머지됨"),
                            ("끝남", "  판정 줄: 없음 — 판정 기록 없이 끝남"),
                            ("알 수 없음", "  판정 줄: 셀 수 없음 — 단계를 알 수 없다")):
            b["stage"] = stage
            self.assertIn(want, self.view(r), stage)

    def test_ledger_failure_lines(self):
        r = self.rep()
        b = r["blocks"][1]
        b["ledger_failures"] = [{"path": "led/a.md", "reason": "너무 크다"}]
        b["ledger_cut"] = "원장이 50개에서 잘렸다"
        text = self.view(r)
        self.assertIn("  판정 줄: 셀 수 없음 — 실행 원장을 읽지 못했고 설계문서 `## 판정` 도 없다", text)
        self.assertIn("  원장 읽기 불가: led/a.md — 너무 크다", text)
        self.assertIn("  원장이 50개에서 잘렸다", text)

    def test_other_epics_rows_are_filtered_out(self):
        r = self.rep()
        r["handoffs"].append({"item": "남의 일", "giver": "R8", "receiver": "R9", "spec": "s", "state": "열림", "basis": "x"})
        r["machine"]["자원"].append({"종류": "branch", "경로": "/w/other", "에픽": "R8", "용도": "x", "만든 때": "d"})
        r["machine"]["기다리는 질문"].append({"에픽": "R8", "기대는 일": "x", "질문": "남의 질문"})
        r["machine"]["살아 있는 agent"].append({"이름": "a-mine", "일": "구현", "worktree": "/w/r5", "에픽": "R5"})
        r["machine"]["살아 있는 agent"].append({"이름": "a-other", "일": "구현", "worktree": "/w/o", "에픽": "R8"})
        text = self.view(r)
        for gone in ("남의 일", "/w/other", "남의 질문", "a-other"):
            self.assertNotIn(gone, text)
        self.assertIn("  살아 있는 agent: a-mine(구현 · /w/r5)", text)
        self.assertIn("  열린 넘김: 1개", text)

    def test_warnings_and_notes_lines(self):
        r = self.rep()
        r["blocks"][1]["warnings"], r["blocks"][1]["notes"] = ["경고 하나"], ["정보 하나"]
        text = self.view(r)
        self.assertIn("  경고: 경고 하나", text)
        self.assertIn("  정보: 정보 하나", text)

    def test_uncountable_handoffs_shown_separately(self):
        r = self.rep()
        r["handoffs"] += [{"item": "모름1", "giver": "R5", "receiver": "R7", "spec": "s", "state": "셀 수 없음", "basis": "b"},
                          {"item": "모름2", "giver": "R5", "receiver": "R7", "spec": "s", "state": "셀 수 없음", "basis": "b"}]
        self.assertIn("  열린 넘김: 1개 · 셀 수 없음 2개", self.view(r))

    def test_dropped_and_old_handoffs_are_not_open(self):
        r = self.rep()
        row = {"giver": "R5", "spec": "s", "basis": "b", "reason": "이유", "old": False, "bundle": None}
        r["handoffs"] = [dict(row, item="버린 일", receiver="버림", state="버림"),
                         dict(row, item="옛 일", receiver="R1", state="처리됨", old=True),
                         dict(row, item="남은 일", receiver="R8", state="열림")]
        text = self.view(r)
        self.assertIn("  열린 넘김: 1개\n", text)
        self.assertIn("남은 일", text)
        self.assertNotIn("버린 일", text)
        self.assertNotIn("옛 일", text)
        self.assertEqual(len([l for l in text.splitlines() if "옛 처리됨" in l and "1개" in l]), 1, text)

    def run_show(self, rep, epic, items=None):
        orig = cp.gather
        v = {"items": [(RM, rep)] if items is None else items, "interview": None, "notes": [], "minutes": None,
             "select_error": None}
        cp.gather = lambda *a, **k: v
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = cp.main(["show", RM, epic])
        finally:
            cp.gather = orig
        return rc, buf.getvalue().splitlines()

    def test_cli_epic_branch(self):
        for code in (0, 1):
            r = self.rep()
            r["exit"] = code
            rc, lines = self.run_show(r, "R5")
            self.assertEqual(rc, 0)
            self.assertTrue(lines[0].startswith("R5 에픽 R5 — "), lines[0])
        rc, lines = self.run_show(self.rep(), "R9")
        self.assertEqual(rc, 2)
        self.assertIn("있는 에픽: R1 · R5", lines[0])
        self.assertEqual(cp.main(["show", RM, "R5abc"]), 2)

    def test_cli_fallbacks_say_so(self):
        r = self.rep()
        r["exit"] = 3
        r["blocks"] = []
        rc, lines = self.run_show(r, "R5")
        self.assertEqual(rc, 0)
        self.assertEqual(lines[0], "에픽 보기를 내지 못했다 — 로드맵 검사 불가, 전체 지도를 보인다")
        rc, lines = self.run_show(None, "R5", items=[])
        self.assertEqual(rc, 0)
        self.assertEqual(lines[0], "에픽 보기를 내지 못했다 — 로드맵 검사 불가, 전체 지도를 보인다")
        r = self.rep()
        r["exit"] = 4
        rc, lines = self.run_show(r, "R9")
        self.assertEqual(rc, 2)

    def test_exit4_fallback_names_the_real_cause(self):
        r = report([blk("R1", "머지됨", "completed")], 4, format_errors=["R5 - 머리가 깨짐"])
        rc, lines = self.run_show(r, "R5")
        self.assertEqual(rc, 0)
        self.assertEqual(lines[0], "에픽 보기를 내지 못했다 — 로드맵이 아직 기본 브랜치에 없다, 전체 지도를 보인다")
        self.assertNotIn("검사 불가", lines[0])

    def test_exit3_with_format_errors_falls_back_not_not_found(self):
        r = report([blk("R1", "머지됨", "completed")], 3, format_errors=["R5 - 머리가 깨짐"])
        rc, lines = self.run_show(r, "R5")
        self.assertEqual(rc, 0)
        self.assertEqual(lines[0], "에픽 보기를 내지 못했다 — 로드맵 검사 불가, 전체 지도를 보인다")
        self.assertNotIn("에 없다", "\n".join(lines))

    def test_merged_with_machine_error_is_uncountable(self):
        r = self.rep()
        b = r["blocks"][1]
        del b["rulings"]
        b["stage"] = "머지됨"
        r["machine"], r["machine_error"] = None, "기계 상태 파일을 읽지 못했다: /x"
        self.assertIn("  판정 줄: 셀 수 없음 — 기계 상태를 읽지 못해 원장을 모른다", self.view(r))

    def test_decision_block_has_no_implementation_phrase(self):
        r = self.rep()
        b = r["blocks"][1]
        del b["rulings"]
        b["stage"], b["kind"] = "대기", "decision"
        text = self.view(r)
        self.assertIn("  판정 줄: 아직 없음\n", text + "\n")
        self.assertNotIn("구현 전", text)


class TeamView(unittest.TestCase):   # R1 AC14 · AC27
    def team_report(self):
        e1 = dict(blk("E1", "구현 중", "in_progress"), reason="implement 결과 파일 있음: implement-plan-1-1.md", progress={"done": 3, "total": 7},
                  notes=["막힘: implement plan 1 시도 1 — r/t/jobs/E1/results/BLOCKED.md"], job={"intent": "r/t/jobs/E1/INTENT.md", "plan": 1, "result": "implement-plan-1-1.md"})
        e2 = dict(blk("E2", "구현 중", "in_progress"), progress={"done": None, "total": None, "why": "진행 줄 없음"}, notes=[], job=None)
        e3 = dict(blk("E3", "구현 중", "in_progress"), progress={"done": None, "total": None, "why": "진행 줄 깨짐 — Task 9/3: 끝 — x"}, notes=[])
        e4 = dict(blk("E4", "일부 머지 1/2", "in_progress"), progress={"done": 1, "total": 4}, notes=[])
        e5 = dict(blk("E5", "준비", "pending"), progress=None, notes=[])
        job = {"id": "fix-typo", "kind": "task", "title": "오타 고치기", "stage": "진행 중", "reason": "브랜치 있음", "task_status": "in_progress",
               "branch": "fix/typo", "tip": "a" * 40, "intent": "r/t/jobs/fix-typo/INTENT.md", "progress": None, "notes": ["아직 안 올라옴 — fix/typo 의 로컬 끝"]}
        return report([e1, e2, e3, e4, e5], layout="team", jobs=[job], job_notes=["로드맵 밖 과제 wrong 을 세지 않았다"])

    def test_stage_text(self):
        b = {x["id"]: x for x in self.team_report()["blocks"]}
        self.assertEqual([cp.stage_text(b[k]) for k in ("E1", "E2", "E3", "E4", "E5")],
                         ["구현 중 3/7", "구현 중(진행 줄 없음)", "구현 중(진행 줄 깨짐)", "일부 머지 1/2 · 진행 1/4", "준비"])
        self.assertEqual(cp.stage_text(blk("R1", "구현 중", "in_progress")), "구현 중")   # 옛 형식 블록 — 칸이 없다

    def test_show_lines(self):
        lines = cp.show_text([(RM, self.team_report())], None, [], cp.first_line).split("\n")
        self.assertTrue(any(l.startswith("E1 ") and "— 구현 중 3/7 · " in l for l in lines), lines)
        self.assertIn("    정보: 막힘: implement plan 1 시도 1 — r/t/jobs/E1/results/BLOCKED.md", lines)
        at = lines.index("로드맵 밖 과제:")
        self.assertEqual(lines[at + 1:at + 4], ["    fix-typo 오타 고치기 — 진행 중 · 브랜치 있음",
                                                 "        정보: 아직 안 올라옴 — fix/typo 의 로컬 끝", "    정보: 로드맵 밖 과제 wrong 을 세지 않았다"])

    def test_task_list(self):
        out, err, rc = cp.tasks_output([(RM, dict(self.team_report(), exit=0))])
        self.assertEqual((err, rc), ("", 0))
        self.assertIn("E1 %s — 구현 중 3/7\tin_progress" % self.team_report()["blocks"][0]["title"], out)
        self.assertIn("로드맵 밖 과제 fix-typo — 진행 중\tin_progress", out)

    def test_old_reports_render_as_before(self):   # AC13 — 새 칸이 없는 보고는 한 글자도 달라지지 않는다
        old = report([blk("R1", "구현 중", "in_progress"), blk("R2", "준비", "pending")])
        old["blocks"][0]["notes"] = ["경로 예약 위반: a 은 R2 만 예약했다"]
        text = cp.show_text([(RM, old)], None, [], cp.first_line)
        self.assertNotIn("정보: 경로 예약 위반", text)        # 옛 형식의 지도는 블록 알림을 보이지 않는다(지금 그대로)
        self.assertNotIn("로드맵 밖 과제:", text)
        self.assertIn("R1 %s — 구현 중 · " % old["blocks"][0]["title"], text)

    def test_buckets_count_plain_flow_stages(self):
        counts, other = cp.bucket_counts([(RM, report([blk("E2", "진행 중", "in_progress"), blk("E3", "결과 받음", "in_progress")]))])
        self.assertEqual((counts["구현"], other), (2, 0))

    # ── brief 밖에서 더한 분기 픽스처 ──

    def test_stage_text_reason_without_number_and_empty_progress(self):
        partly = dict(blk("E6", "구현 중", "in_progress"), progress={"done": None, "total": None, "why": "결과 파일을 다 읽지 못했다 — 3줄: 꼴이 아니다"})
        unread = dict(blk("E7", "구현 중", "in_progress"), progress={"done": None, "total": None, "why": "r/t/x.md 를 읽지 못했다"})
        bare = dict(blk("E8", "구현 중", "in_progress"), progress={"done": None, "total": None})
        self.assertEqual([cp.stage_text(b) for b in (partly, unread, bare)],
                         ["구현 중(결과 파일을 다 읽지 못했다)", "구현 중(r/t/x.md 를 읽지 못했다)", "구현 중"])

    def test_show_job_notes_alone_and_untitled_job(self):
        r = report([blk("E1", "준비", "pending")], layout="team", jobs=[], job_notes=["로드맵 밖 과제를 세지 못했다 — 기본 브랜치를 모른다"])
        lines = cp.show_text([(RM, r)], None, [], cp.first_line).split("\n")
        at = lines.index("로드맵 밖 과제:")   # 세지 못함은 없음처럼 보이지 않는다
        self.assertEqual(lines[at + 1], "    정보: 로드맵 밖 과제를 세지 못했다 — 기본 브랜치를 모른다")
        job = dict(self.team_report()["jobs"][0], title=None, notes=[])
        r = report([], layout="team", jobs=[job], job_notes=[])
        lines = cp.show_text([(RM, r)], None, [], cp.first_line).split("\n")
        at = lines.index("로드맵 밖 과제:")
        self.assertEqual(lines[at + 1:at + 2], ["    fix-typo — 진행 중 · 브랜치 있음"])
        self.assertNotIn("None", "\n".join(lines))

    def test_team_report_without_jobs_has_no_section(self):
        r = report([blk("E1", "준비", "pending")], layout="team", jobs=[], job_notes=[])
        self.assertNotIn("로드맵 밖 과제:", cp.show_text([(RM, r)], None, [], cp.first_line))

    def test_task_list_unknown_job_keeps_and_says_why(self):
        job = dict(self.team_report()["jobs"][0], stage="알 수 없음", task_status=None, reason="얕은 클론이라 받음 · 진행을 셀 이력이 없다")
        ready = dict(blk("E5", "준비", "pending"), parallel=[{"id": "E6", "overlap": []}])
        r = report([ready, blk("E6", "설계 중", "in_progress")], layout="team", jobs=[job], job_notes=[])
        out, err, rc = cp.tasks_output([(RM, r)])
        self.assertEqual((err, rc), ("", 0))
        self.assertIn("로드맵 밖 과제 fix-typo — 알 수 없음 · 알 수 없음(얕은 클론이라 받음 · 진행을 셀 이력이 없다)\tkeep", out)
        self.assertNotIn("None", "\n".join(out))
        self.assertTrue(out[-1].startswith(cp.PARALLEL_LINE_HEAD), out)   # 병렬 신호 줄은 여전히 마지막

    def test_epic_view_job_lines(self):
        r = self.team_report()
        lines, rc = cp.epic_view(RM, r, "E1")
        self.assertEqual(rc, 0)
        self.assertTrue(lines[0].startswith("E1 에픽 E1 — 구현 중 3/7 · "), lines[0])
        at = next(i for i, l in enumerate(lines) if l.startswith("  계획: "))
        self.assertEqual(lines[at + 1:at + 3], ["  과제 파일: r/t/jobs/E1/INTENT.md", "  결과 파일: implement-plan-1-1.md"])
        r["blocks"][0]["job"] = dict(r["blocks"][0]["job"], result=None)
        self.assertIn("  결과 파일: 없음", cp.epic_view(RM, r, "E1")[0])
        for bid in ("E2", "E3"):   # job 칸이 None · 없음
            self.assertFalse([l for l in cp.epic_view(RM, r, bid)[0] if l.startswith("  과제 파일:")], bid)

    def test_result_received_gets_the_pr_overlay(self):
        data = cs.empty()
        data["PR"].append({"브랜치": "feature/a", "번호": "#12", "상태": "열림", "확인한 때": "2026-10-17 10:00",
                           "headRefOid": "a" * 40, "교차 레포": "아니오", "baseRefName": "main",
                           "mergeCommit": "-", "쓴 세션": "session-aaaa1111"})
        got = blk("E2", "결과 받음", "in_progress", branch_states=[{"branch": "feature/a", "tip": "abcdef12", "merged": None}])
        r = report([got], layout="team")
        cp.overlay([(RM, r)], lambda rel: (data, None), True, default_short="main")
        self.assertEqual((r["blocks"][0]["stage"], r["blocks"][0]["pr"]["number"]), ("PR", "#12"))

    def test_team_rulings_are_labelled_result_files(self):
        def run(**kw):
            r = report([blk("E1", "구현 끝", "in_progress", rulings_archived=["- Ruling: 가"])], **kw)
            cp.overlay([(RM, r)], lambda rel: (cs.empty(), None), True)
            return r["blocks"][0]["rulings_source"], cp.epic_view(RM, r, "E1")[0]
        source, lines = run(layout="team")
        self.assertEqual(source, "결과 파일")
        self.assertIn("  판정 줄: 1개(결과 파일)", lines)
        self.assertEqual(run()[0], "설계문서 ## 판정")   # 옛 형식은 그대로


class TeamCannotCheck(unittest.TestCase):   # 과제 훑기가 git 을 읽지 못한 team 보고 — 상태 계산이 3 과 사유를 낸다
    WHY = "로드맵 밖 과제를 세지 못했다 — git 읽기 실패"

    def views(self, r):
        lines = cp.show_text([(RM, r)], None, [], cp.first_line).split("\n")
        return lines, cp.tasks_output([(RM, r)]), cp.statusline_text([(RM, r)], None, 3)

    def test_task_scan_failure_shows_cannot_check_with_reason(self):
        r = report([blk("E1", "준비", "pending")], 3, layout="team", jobs=[], job_notes=[self.WHY + "(과제 폴더 이름 목록)"],
                   unknown_reasons=[self.WHY])
        lines, (out, err, rc), status = self.views(r)
        self.assertIn("검사 불가: " + self.WHY, lines)
        at = lines.index("로드맵 밖 과제:")
        self.assertEqual(lines[at + 1], "    정보: " + self.WHY + "(과제 폴더 이름 목록)")
        self.assertEqual((out, err, rc), ([], "검사 불가 — " + self.WHY, 3))
        self.assertTrue(status.endswith(" · 검사 불가"), status)   # 상태줄은 사유 없이 표시만(옛 형식과 같은 길)

    def test_quiet_team_report_has_no_section_and_no_cannot_check(self):   # 양의 짝
        r = report([blk("E1", "준비", "pending")], 0, layout="team", jobs=[], job_notes=[])
        lines, (out, err, rc), status = self.views(r)
        self.assertFalse([l for l in lines if "로드맵 밖 과제" in l or l.startswith("검사 불가:")], lines)
        self.assertIn("검사 불가 0개", lines[0])   # 첫 줄의 수가 0 이다
        self.assertEqual((err, rc), ("", 0))
        self.assertFalse([l for l in out if "로드맵 밖 과제" in l], out)
        self.assertNotIn("검사 불가", status)

    def test_early_return_without_jobs_key(self):   # 형식 깨짐 등 이른 돌아감 — jobs · job_notes 칸이 없다
        r = report([], 3, layout="team", format_errors=["team 로드맵의 자리가 아니다 — x"])
        lines, (out, err, rc), status = self.views(r)
        self.assertIn("검사 불가: 형식 깨짐 — team 로드맵의 자리가 아니다 — x", lines)
        self.assertNotIn("로드맵 밖 과제:", lines)
        self.assertEqual((out, err, rc), ([], "검사 불가 — 형식 깨짐 — team 로드맵의 자리가 아니다 — x", 3))
        self.assertIn("검사 불가", status)


class CodeStampClosure(unittest.TestCase):   # Q24 — 목록을 고르지 않고 도출한다
    OUTSIDE_THE_CACHE = {"state_path.py", "ledger_marker.py"}   # 기계 상태 쪽 — 캐시 열쇠가 아니다(있는 테스트가 못 박는다). 그 너머로는 따라가지 않는다

    def closure(self, start):
        import ast
        seen, todo = set(), [start]
        while todo:
            name = todo.pop()
            if name in seen or name in self.OUTSIDE_THE_CACHE:
                continue
            seen.add(name)
            tree = ast.parse((cp.SCRIPTS / name).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""] if isinstance(node, ast.ImportFrom) else []
                todo += [m.split(".")[0] + ".py" for m in mods if (cp.SCRIPTS / (m.split(".")[0] + ".py")).is_file()]
        return seen

    def test_every_module_the_status_computation_loads_is_stamped(self):
        need = self.closure("roadmap_status.py")
        self.assertEqual(sorted(need - set(cp.CODE_STAMP_FILES)), [])
        for name in ("team_status.py", "job_results.py", "team_files.py", "team_check.py", "workflow_superpowers.py", "branch_tip.py",
                     "human_lines.py", "session_record.py"):
            self.assertIn(name, need)   # 양성 대조 — 도출이 새 모듈에 닿는다


class TrustInCacheKey(unittest.TestCase):   # I1
    def test_confirm_changes_the_key(self):
        before = {"PR": [], cs.TRUST: [{"끝": "a" * 40, "까닭": "씀", "때": "2026-11-20 10:00 +0900", "세션": "s"}]}
        after = {"PR": [], cs.TRUST: [{"끝": "a" * 40, "까닭": "확인", "때": "2026-11-20 10:05 +0900", "세션": "s"}]}
        targets = [("r.md", "b")]
        self.assertNotEqual(CP.pr_cache_prints(targets, lambda p: (before, None)),
                            CP.pr_cache_prints(targets, lambda p: (after, None)))
        self.assertEqual(CP.pr_cache_prints(targets, lambda p: (before, None)),
                         CP.pr_cache_prints(targets, lambda p: (dict(before), None)))   # 같은 재료면 같다


class StageTableLock(unittest.TestCase):   # R3 AC18 — BUCKETS 와 TASK_STATUS(이빨은 과제 19 의 변이 13)
    def test_every_stage_has_one_place(self):
        bucketed = {s for _name, stages in CP.BUCKETS for s in stages}
        self.assertEqual(bucketed | set(CP.UNCOUNTED), set(RS.TASK_STATUS) | {"알 수 없음"})
        self.assertEqual(bucketed & set(CP.UNCOUNTED), set())   # 같은 단계가 묶음과 「세지 않음」 에 함께 있지 않다


class TeamRulingWording(unittest.TestCase):   # R3 AC18 — team 은 결과 파일
    def b(self, **extra):
        out = {"id": "E1", "title": "가", "stage": "구현 중", "reason": "-", "rulings": None, "warnings": [], "notes": []}
        out.update(extra)
        return out

    def test_epic_view(self):
        team = {"layout": "team", "blocks": [self.b()]}
        old = {"blocks": [self.b()]}
        self.assertIn("결과 파일의 `Ruling:` 줄도 없다", "\n".join(CP.epic_view("r.md", team, "E1")[0]))
        self.assertIn("설계문서 `## 판정` 도 없다", "\n".join(CP.epic_view("r.md", old, "E1")[0]))
        self.assertNotIn("설계문서 `## 판정`", "\n".join(CP.epic_view("r.md", team, "E1")[0]))

    def test_epic_view_ledger_failed(self):
        failed = [{"path": "l.md", "reason": "없다"}]
        team = {"layout": "team", "blocks": [self.b(ledger_failures=failed)]}
        old = {"blocks": [self.b(ledger_failures=failed)]}
        self.assertIn("  판정 줄: 셀 수 없음 — 실행 원장을 읽지 못했고 결과 파일의 `Ruling:` 줄도 없다", CP.epic_view("r.md", team, "E1")[0])
        self.assertIn("  판정 줄: 셀 수 없음 — 실행 원장을 읽지 못했고 설계문서 `## 판정` 도 없다", CP.epic_view("r.md", old, "E1")[0])

    def test_show_text(self):
        for extra, team_line, old_line in (
                ({}, "    E1: 셀 수 없음 — 실행 원장도 결과 파일의 `Ruling:` 줄도 없다",
                 "    E1: 셀 수 없음 — 실행 원장도 설계문서 `## 판정` 도 없다"),
                ({"ledger_failures": [{"path": "l.md", "reason": "없다"}]},
                 "    E1: 셀 수 없음 — 실행 원장을 읽지 못했고 결과 파일의 `Ruling:` 줄도 없다",
                 "    E1: 셀 수 없음 — 실행 원장을 읽지 못했고 설계문서 `## 판정` 도 없다")):
            team = cp.show_text([(RM, report([self.b(**extra)], layout="team"))], None, [], cp.first_line).split("\n")
            old = cp.show_text([(RM, report([self.b(**extra)]))], None, [], cp.first_line).split("\n")
            self.assertIn(team_line, team)
            self.assertIn(old_line, old)
            self.assertFalse([l for l in team if "설계문서 `## 판정`" in l], team)


class NoJobFolder(unittest.TestCase):   # R3 AC18 — 과제 폴더 없는 작업(M22 = 라)
    def report(self, layout):
        row = lambda kind, name, epic, stage="진행", basis="-": {"종류": kind, "이름": name, "에픽": epic, "단계": stage, "담당": "없음", "근거": basis}
        r = {"blocks": [{"id": "E1", "kind": "epic", "job_folder": True}, {"id": "E2", "kind": "epic", "job_folder": False},
                        {"id": "E3", "kind": "epic", "job_folder": None}],
             "jobs": [{"id": "fix-x"}, {"id": "tidy"}],
             "machine": {"살아 있는 agent": [], "작업": [
                 row("구현", "E1 계획 1", "E1"), row("구현", "E2 계획 1", "E2"), row("구현", "E3 계획 1", "E3"),
                 row("구현", "E9 계획 1", "E9"),                                            # 로드맵에 없는 에픽
                 row("수리", "fix-x 마무리", "로드맵 밖"),                                 # 이름 칸의 낱말
                 row("정리", "정리 일", "로드맵 밖", basis="docs/r/a/jobs/tidy/INTENT.md"),   # 근거 칸의 경로
                 row("수리", "리더 수리", "로드맵 밖"),                                   # 어디에도 과제가 없다
                 row("수리", "끝난 일", "로드맵 밖", stage="끝")]}}
        if layout:
            r["layout"] = layout
            r["roadmap"] = "docs/r/a/roadmap.md"
        return r

    def test_team_marks_only_rows_without_a_job(self):
        text = "\n".join(CP.works_lines(self.report("team")))
        marked = [l for l in text.splitlines() if l.endswith(" · " + CP.NO_JOB_FOLDER)]
        self.assertEqual([l.split(" — ")[0].strip() for l in marked], ["구현 E2 계획 1", "구현 E9 계획 1", "수리 리더 수리"])

    def test_old_format_is_unchanged(self):   # AC20
        self.assertNotIn(CP.NO_JOB_FOLDER, "\n".join(CP.works_lines(self.report(None))))

    def test_word_and_path_must_match_exactly(self):   # 낱말은 글자 그대로 · 경로는 그 과제 폴더 아래
        r = self.report("team")
        r["machine"]["작업"] = [
            {"종류": "수리", "이름": "fix-xy 마무리", "에픽": "로드맵 밖", "단계": "진행", "담당": "없음", "근거": "-"},
            {"종류": "정리", "이름": "정리", "에픽": "로드맵 밖", "단계": "진행", "담당": "없음", "근거": "docs/r/a/jobs/tidyup/INTENT.md"},
            {"종류": "정리", "이름": "정리", "에픽": "로드맵 밖", "단계": "진행", "담당": "없음", "근거": "docs/r/b/jobs/tidy/INTENT.md"}]
        marked = [l for l in CP.works_lines(r) if l.endswith(" · " + CP.NO_JOB_FOLDER)]
        self.assertEqual(len(marked), 3, marked)


class RenderOutsideJobs(unittest.TestCase):   # R3 M21 · AC20 — 글 출력의 로드맵 밖 과제(team 보고에만)
    def rep(self, **kw):
        r = report([blk("E1", "구현 중", "in_progress", notes=["블록 알림"])], overlaps=[{"blocks": ["E1", "E2"], "paths": ["a.md"]}],
                   source="origin/main", read_tree="기본 브랜치")
        r.update(kw)
        return r

    def test_team_text_has_jobs_before_overlaps(self):
        job = {"id": "fix-x", "title": "엑스 고치기", "stage": "진행 중", "reason": "브랜치 있음", "notes": ["예약 밖 변경: a.md"]}
        lines = RS.render(self.rep(layout="team", jobs=[job], job_notes=["로드맵 밖 과제 w 을 세지 않았다"])).split("\n")
        at = lines.index("로드맵 밖 과제: 1개")
        self.assertEqual(lines[at:at + 5], ["로드맵 밖 과제: 1개", "    fix-x 엑스 고치기 — 진행 중 · 브랜치 있음",
                                            "        정보: 예약 밖 변경: a.md", "    정보: 로드맵 밖 과제 w 을 세지 않았다",
                                            "경로 예약 겹침(정보): 1개"])

    def test_old_text_is_byte_identical(self):   # AC20 — jobs 칸이 없으면 M21 줄만 빠진 같은 글
        old = RS.render(self.rep())
        self.assertNotIn("로드맵 밖 과제", old)
        team = RS.render(self.rep(jobs=[], job_notes=[])).split("\n")
        self.assertIn("로드맵 밖 과제: 0개", team)
        self.assertEqual("\n".join(l for l in team if l != "로드맵 밖 과제: 0개"), old)


class OutsideLine(unittest.TestCase):   # R3 Q2 — 다섯에서 줄인다(이름 순)
    def test_cut(self):
        self.assertEqual(RS.RESERVE_OUTSIDE_MAX, 5)
        five = ["e.md", "a.md", "c.md", "b.md", "d.md"]
        self.assertEqual(RS.outside_line(five), "e.md · a.md · c.md · b.md · d.md")
        seven = ["g.md", "f.md"] + five
        self.assertEqual(RS.outside_line(seven), "a.md · b.md · c.md · d.md · e.md 외 2개")


if __name__ == "__main__":
    unittest.main()
