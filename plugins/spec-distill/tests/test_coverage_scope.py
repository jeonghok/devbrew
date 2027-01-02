#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_bundle_coverage.py — 자리 표기 · 에픽 이름 · AC 고르기 · 받는 곳 규칙(R5 AC11 · AC13 · AC14 · AC40).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_coverage_scope.py
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import check_bundle_coverage as cbc  # noqa: E402
import roadmap_model as M  # noqa: E402
from roadmap_model import FormatError  # noqa: E402

SPEC = ("---\nroadmap: rm/roadmap.md\n---\n\n# 설계\n\n## 2. 이름 붙은 절\n\n1. 첫째\n\n"
        "## Acceptance Criteria\n\n- AC1 가\n- AC2 나\n- AC3 다\n- AC4 라\n\n"
        "## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|\n| AC3 넘김 | 이유 | R9 |\n| 다른 일 | 이유 | #4 |\n")
PLAN = "# 계획\n\n### Task 1: 하나\n\nAC1 · AC2\n"
REPORT = "AC1: 구현됨 — a\nAC2: 구현됨 — b\nAC3: 미룸 — c\nAC4: 구현됨 — d\n"
REPORT_NO4 = "AC1: 구현됨 — a\nAC2: 구현됨 — b\nAC3: 미룸 — c\n"
REPORT_DROP4 = REPORT_NO4 + "AC4: 빠짐 — d\n"
ROADMAP = ("---\ntype: roadmap\nsource_brief: b.md\n---\n\n## 에픽\n\n### R5 — 가\n- 의도: i\n- 범위: s\n- 의존: 없음\n"
           "- 브랜치: feature/a\n- 묶음: R5.md\n- 경로 예약: 없음\n\n## 결정 기록\n\n## 재분해 이력\n\n- 없음\n")
ROWS = [("가", "후속 이슈"), ("나", "후속 PR"), ("다", "없음"), ("라", "#12"), ("마", "버림"), ("바", "새 에픽")]


def spec_with(rows, record=None):
    """AC1 하나와 미룸 표(항목, 받는 곳). record 를 주면 `## 지휘 기록` 절에 그 글을 싣는다."""
    return ("# 설계\n\n## Acceptance Criteria\n\n- AC1 가\n\n## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|\n"
            + "".join("| %s | 이유 | %s |\n" % row for row in rows)
            + ("\n## 지휘 기록\n\n%s\n" % record if record else ""))


class Locations(unittest.TestCase):
    def test_numbered_h2_resolves_section(self):
        sections = cbc.design_sections(SPEC)
        self.assertIn(2, sections)
        self.assertIsNone(cbc.location_problem("§2 · §2-1", sections, ["AC1"], cbc.heading_parts(SPEC)))
        self.assertIsNotNone(cbc.location_problem("§3", sections, ["AC1"], cbc.heading_parts(SPEC)))

    def test_year_heading_is_not_a_section_and_subsections_end_the_body(self):
        text = "## 2026 회고\n\n본문\n\n## 3. 셋\n\n1. 가\n\n### 3.1 하위\n\n1. 나\n"
        sections = cbc.design_sections(text)
        self.assertEqual(sorted(sections), [3])
        self.assertEqual([l for l in sections[3] if l.strip()], ["1. 가"])


class EpicNames(unittest.TestCase):
    def test_capital_digits_optional_lowercase(self):
        self.assertEqual(cbc.epic_refs("P3 결정은 R2a · X9 범위, S36 은 발화", {"P3", "R2a"}), ["P3", "R2a", "X9"])
        self.assertEqual(cbc.epic_refs("AC12 와 RC85 는 에픽이 아니다", {"R5"}), [])
        self.assertEqual(cbc.epic_refs("S36 이 에픽이면", {"S36"}), ["S36"])


class Acs(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(cbc.parse_acs("AC1~AC3 · AC7, AC39 AC7"), ["AC1", "AC2", "AC3", "AC7", "AC39"])
        self.assertEqual(cbc.parse_acs("AC1~3"), ["AC1", "AC2", "AC3"])
        self.assertEqual(cbc.parse_acs("AC1 ~ AC3 · AC5"), ["AC1", "AC2", "AC3", "AC5"])
        self.assertEqual(cbc.parse_acs("AC1 ~ 2"), ["AC1", "AC2"])
        self.assertEqual(len(cbc.parse_acs("AC1~AC1000")), 1000)
        with self.assertRaises(FormatError) as ctx:
            cbc.parse_acs("AC1~AC99999999")
        self.assertIn("범위가 너무 크다", str(ctx.exception))
        for bad in ("", "AC3~AC1", "X1", "AC1~", "AC1~AC1001"):
            with self.assertRaises(FormatError):
                cbc.parse_acs(bad)

    def test_plan_only_checks_chosen_acs(self):
        self.assertEqual(cbc.check_plan(SPEC, PLAN)["missing"], ["AC3", "AC4"])
        r = cbc.check_plan(SPEC, PLAN, only=["AC1", "AC2"])
        self.assertEqual((r["status"], r["missing"], r["scoped"]), (0, [], True))
        self.assertEqual(cbc.check_plan(SPEC, PLAN, only=["AC9"])["status"], 3)

    def test_impl_only_and_receiver_rule(self):
        r = cbc.check_impl(SPEC, REPORT, only=["AC3"], epic_ids={"R5"})
        self.assertEqual(r["unreported"], [])
        self.assertEqual(r["no_receiver"], ["AC3 넘김"])
        r = cbc.check_impl(SPEC, REPORT_NO4, only=["AC1", "AC2", "AC3"], epic_ids={"R9"})
        self.assertEqual((r["unreported"], r["dropped"], r["scoped"], r["omitted"]), ([], [], True, 1))
        self.assertEqual(r["ac_count"], 3)
        r = cbc.check_impl(SPEC, REPORT_NO4, epic_ids={"R9"})
        self.assertEqual((r["unreported"], r["scoped"], r["omitted"]), (["AC4"], False, 0))
        r = cbc.check_impl(SPEC, REPORT_DROP4, only=["AC1", "AC2", "AC3"], epic_ids={"R9"})
        self.assertEqual(r["dropped"], [])
        r = cbc.check_impl(SPEC, REPORT_DROP4, epic_ids={"R9"})
        self.assertEqual(len(r["dropped"]), 1)
        r = cbc.check_impl(SPEC, REPORT, epic_ids={"R9"})
        self.assertEqual(r["no_receiver"], [])
        r = cbc.check_impl(SPEC, REPORT, receiver_problem="로드맵을 못 읽었다: rm/roadmap.md")
        self.assertEqual(r["receiver_unknown"], ["로드맵을 못 읽었다: rm/roadmap.md"])
        self.assertEqual(r["no_receiver"], [])   # R9 이 로드맵에 있는지 모른다 — 받는 곳 없음으로 단정하지 않는다
        self.assertNotIn("로드맵 없음", r["receiver_rule"])

    def test_without_roadmap_only_issue_numbers_are_receivers(self):
        r = cbc.check_impl(spec_with(ROWS), "AC1: 구현됨 — x")
        self.assertEqual(r["no_receiver"], ["가", "나", "다", "마", "바"])
        self.assertEqual(r["receiver_rule"], "로드맵 없음 — #<번호> 만 받는 곳으로 센다")

    def test_with_roadmap_new_epic_passes_and_drop_needs_an_answer(self):
        rows = [("가", "새 에픽"), ("나", "버림"), ("다", "E9"), ("라", "E2")]
        r = cbc.check_impl(spec_with(rows), "AC1: 구현됨 — x", epic_ids={"E1", "E2"}, spec_rel="docs/s.md")
        self.assertEqual(r["no_receiver"], ["나", "다"])
        line = M.answer_line("2026-12-23", M.handoff_key("E1", "docs/s.md", "나"), "버림", "버린다")
        r = cbc.check_impl(spec_with(rows, record=line), "AC1: 구현됨 — x", epic_ids={"E1", "E2"}, spec_rel="docs/s.md")
        self.assertEqual(r["no_receiver"], ["다"])

    def test_given_record_is_read_instead_of_the_design(self):   # team 형식 — 답 줄은 INTENT.md 의 결정 기록에 있다
        line = M.answer_line("2026-12-23", M.handoff_key("E1", "docs/s.md", "나"), "버림", "버린다")
        for design, given, want in ((None, line, []), (line, "", ["나"]), (line, None, [])):
            r = cbc.check_impl(spec_with([("나", "버림")], record=design), "AC1: 구현됨 — x", epic_ids={"E1"}, spec_rel="docs/s.md",
                               record=given)
            self.assertEqual((r["no_receiver"], r["receiver_unknown"]), (want, []))

    def test_unreadable_roadmap_leaves_only_the_empty_receiver(self):   # 로드맵 형식을 모른다 — 버림 · 새 에픽도 단정하지 않는다
        r = cbc.check_impl(spec_with(ROWS), "AC1: 구현됨 — x", receiver_problem="로드맵을 못 읽었다")
        self.assertEqual((r["no_receiver"], r["receiver_unknown"]), (["다"], ["로드맵을 못 읽었다"]))

    def test_unreadable_record_is_not_a_missing_answer(self):   # 답 줄이 있는지 모르는 버림 행은 받는 곳 없음이 아니라 검사 불가다
        spec = spec_with([("나", "버림"), ("다", "E9"), ("바", "새 에픽")], record="- 메모\n\n## 지휘 기록\n\n- 메모")
        r = cbc.check_impl(spec, "AC1: 구현됨 — x", epic_ids={"E1"}, spec_rel="docs/s.md")
        self.assertEqual(r["no_receiver"], ["다"])
        self.assertEqual(len(r["receiver_unknown"]), 1)
        self.assertIn("지휘 기록", r["receiver_unknown"][0])


class Render(unittest.TestCase):
    def test_scoped_and_rule_markers_in_every_line(self):
        r = cbc._impl_status(cbc.check_impl(SPEC, REPORT_DROP4, only=["AC1", "AC2", "AC3"], epic_ids={"R9"}, spec_rel="spec.md"))
        self.assertEqual(cbc.render_impl(r), "구현 대조: 경고 없음 (AC 3개 · 구현됨 2개 · 미룸 1개 · --acs 로 고른 것 · "
                                            "뺀 AC 1개) (받는 곳 규칙: 로드맵의 에픽 · #<번호> · 새 에픽 · 답 줄 있는 버림 — 작업 트리의 로드맵으로 쟀다)")
        r = cbc._impl_status(cbc.check_impl(SPEC, REPORT_DROP4, only=["AC3", "AC4"], epic_ids={"R5"}, spec_rel="spec.md"))
        lines = cbc.render_impl(r).splitlines()
        self.assertEqual(lines[0], "구현 대조: 경고 3개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 1개 · "
                                   "받는 곳 없는 미룸 1개 · 받는 곳 검사 불가 0개 · 빠짐 1개 (--acs 로 고른 것 · 뺀 AC 2개)")
        self.assertEqual(lines[-1], "(받는 곳 규칙: 로드맵의 에픽 · #<번호> · 새 에픽 · 답 줄 있는 버림 — 작업 트리의 로드맵으로 쟀다)")
        r = cbc.check_plan(SPEC, PLAN, only=["AC1", "AC2"])
        self.assertEqual(cbc.render_plan(r), "계획 대조: 계획에 없는 AC 없음 (AC 2개 · --acs 로 고른 것 · 뺀 AC 2개)")


class Cli(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "rm").mkdir()
        (self.tmp / "rm" / "roadmap.md").write_text(ROADMAP, encoding="utf-8")
        (self.tmp / "spec.md").write_text(SPEC, encoding="utf-8")
        (self.tmp / "report.md").write_text(REPORT, encoding="utf-8")
        (self.tmp / "plan.md").write_text(PLAN, encoding="utf-8")
        (self.tmp / "report3.md").write_text(REPORT_DROP4, encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(str(self.tmp))

    def run_cbc(self, *args):
        proc = subprocess.run([sys.executable, str(SCRIPTS / "check_bundle_coverage.py")] + list(args),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              env=dict(os.environ, GIT_CEILING_DIRECTORIES=str(self.tmp.resolve().parent)))   # 임시 폴더가 어느 레포 안에 있어도 그 위를 찾지 않는다
        return proc.returncode, proc.stdout.decode("utf-8"), proc.stderr.decode("utf-8")

    def test_impl_reads_roadmap_from_spec(self):
        rc, out, _err = self.run_cbc("--impl", str(self.tmp / "spec.md"), str(self.tmp / "report.md"), "--json")
        r = json.loads(out)
        self.assertEqual(r["no_receiver"], ["AC3 넘김"])
        self.assertEqual(rc, 1)

    def test_impl_drop_and_new_epic_count(self):
        self.git("init", "-q")   # 답 줄의 경로는 설계문서의 worktree 에서 잰다
        line = M.answer_line("2026-12-23", M.handoff_key("R5", "docs/s.md", "나"), "버림", "버린다")
        (self.tmp / "docs").mkdir()
        spec = self.tmp / "docs" / "s.md"
        spec.write_text("---\nroadmap: rm/roadmap.md\n---\n\n" + spec_with([("가", "새 에픽"), ("나", "버림"), ("다", "버림")], line),
                        encoding="utf-8")
        (self.tmp / "one.md").write_text("AC1: 구현됨 — x\n", encoding="utf-8")
        team = ROADMAP.replace("type: roadmap\n", "type: roadmap\nlayout: team\n").replace("묶음: R5.md", "묶음: jobs/R5/sources.md")
        unknown = "로드맵의 산출물 칸에 docs/s.md 가 있는 에픽이 0개라 버림 의 답 줄을 읽을 INTENT.md 를 정하지 못했다"
        for text, want, why in ((ROADMAP, ["다"], []), (team, [], [unknown])):   # 이 문서는 team 과제 폴더 밖이다
            (self.tmp / "rm" / "roadmap.md").write_text(text, encoding="utf-8")
            rc, out, _err = self.run_cbc("--impl", str(spec), str(self.tmp / "one.md"), "--json")
            r = json.loads(out)
            self.assertEqual((rc, r["no_receiver"], r["receiver_unknown"]), (1, want, why))
            self.assertIn("새 에픽", r["receiver_rule"])

    def git(self, *args):
        subprocess.run(["git", "-c", "user.email=x@y", "-c", "user.name=x", *args], cwd=str(self.tmp), check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def test_impl_reads_the_answer_of_a_design_in_a_worktree_without_the_roadmap(self):   # 로드맵은 바깥 checkout 에만 있다
        self.git("init", "-q")
        self.git("commit", "-q", "--allow-empty", "-m", "i")
        wt = self.tmp / ".claude" / "worktrees" / "a"
        self.git("worktree", "add", "-q", "-b", "feature/a", str(wt))
        self.assertFalse((wt / "rm").exists())
        (wt / "docs").mkdir()
        spec = wt / "docs" / "s.md"
        spec.write_text("---\nroadmap: rm/roadmap.md\n---\n\n" + spec_with([("가", "새 에픽"), ("나", "버림"), ("다", "버림")]),
                        encoding="utf-8")
        for item, to in (("가", ["새 에픽", "--bundle", "정리"]), ("나", ["버림"])):
            subprocess.run([sys.executable, str(SCRIPTS / "conductor_ledger.py"), "defer-answer", "--spec", str(spec),
                            "--giver", "R5", "--item", item, "--to", *to, "--date", "2026-12-23", "--choice", "고른 글"],
                           cwd=str(wt), check=True, stdout=subprocess.PIPE)
        (self.tmp / "one.md").write_text("AC1: 구현됨 — x\n", encoding="utf-8")
        rc, out, _err = self.run_cbc("--impl", str(spec), str(self.tmp / "one.md"), "--json")
        r = json.loads(out)
        self.assertEqual((rc, r["no_receiver"], r["receiver_unknown"]), (1, ["다"], []))   # 답 줄 없는 버림만 남는다

    def test_impl_without_a_worktree_does_not_judge_drop(self):   # 답 줄의 경로를 모른다 — 있다고도 없다고도 하지 않는다. 새 에픽 은 답 줄을 보지 않는다
        (self.tmp / "one.md").write_text("AC1: 구현됨 — x\n", encoding="utf-8")
        spec = self.tmp / "s.md"
        line = M.answer_line("2026-12-23", M.handoff_key("R5", "s.md", "나"), "버림", "버린다")
        for rows, unknown in (([("나", "버림"), ("다", "E9")], 1), ([("가", "새 에픽"), ("다", "E9")], 0)):
            with self.subTest(rows):
                spec.write_text("---\nroadmap: rm/roadmap.md\n---\n\n" + spec_with(rows, line), encoding="utf-8")
                rc, out, _err = self.run_cbc("--impl", str(spec), str(self.tmp / "one.md"), "--json")
                r = json.loads(out)
                self.assertEqual((rc, r["no_receiver"], len(r["receiver_unknown"])), (1, ["다"], unknown), r)
                self.assertTrue(all("worktree" in why for why in r["receiver_unknown"]), r)

    def test_impl_in_a_refused_worktree_shows_what_git_said(self):   # git 이 거부한 까닭과 고치는 법을 잘라 내지 않는다
        (self.tmp / "one.md").write_text("AC1: 구현됨 — x\n", encoding="utf-8")
        spec = self.tmp / "s.md"
        spec.write_text("---\nroadmap: rm/roadmap.md\n---\n\n" + spec_with([("나", "버림")]), encoding="utf-8")

        def unknown():
            _rc, out, _err = self.run_cbc("--impl", str(spec), str(self.tmp / "one.md"), "--json")
            return json.loads(out)["receiver_unknown"]
        why, = unknown()                                      # 짝 — 저장소가 아니면 이 명령에 없는 --root 를 권하지 않는다
        self.assertIn("git 레포가 아니다", why)
        self.assertNotIn("--root", why)
        self.git("init", "-q")
        self.git("config", "core.repositoryformatversion", "99")
        why, = unknown()
        self.assertIn("작업 트리를 확인하지 못했다: ", why)
        self.assertIn("Expected git repo version", why)

    def test_impl_with_acs_scopes_the_report(self):
        spec, rep = str(self.tmp / "spec.md"), str(self.tmp / "report3.md")
        r = json.loads(self.run_cbc("--impl", spec, rep, "--acs", "AC1~AC3", "--json")[1])
        self.assertEqual((r["dropped"], r["scoped"], r["omitted"]), ([], True, 1))
        r = json.loads(self.run_cbc("--impl", spec, rep, "--json")[1])
        self.assertEqual(len(r["dropped"]), 1)

    def test_plan_with_acs(self):
        rc, out, _err = self.run_cbc("--plan", str(self.tmp / "spec.md"), str(self.tmp / "plan.md"), "--acs", "AC1~AC2")
        self.assertEqual(rc, 0, out)
        self.assertIn("--acs", out)

    def test_acs_needs_plan_or_impl_and_valid_list(self):
        self.assertEqual(self.run_cbc(str(self.tmp / "spec.md"), str(self.tmp / "spec.md"), "--acs", "AC1")[0], 2)
        self.assertEqual(self.run_cbc("--plan", str(self.tmp / "spec.md"), str(self.tmp / "plan.md"),
                                      "--acs", "X1")[0], 2)


class SpecsDir(unittest.TestCase):
    def test_invalid_specs_dir_is_a_reason_not_the_default(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            subprocess.run(["git", "init", "-q", str(tmp)], check=True)   # 폴더는 해결자가 정한다 — git 레포 안에서만 돈다
            (tmp / "rm").mkdir()
            (tmp / "rm" / "roadmap.md").write_text(
                ROADMAP.replace("source_brief: b.md\n", "source_brief: b.md\nspecs_dir: ../design\n"), encoding="utf-8")
            view, why = cbc._roadmap_view({"roadmap": "rm/roadmap.md"}, cbc.Repo(str(tmp)))
            self.assertIsNone(view)
            self.assertTrue(why.startswith("레포 설정이 깨졌다: "), why)
            self.assertIn("specs_dir", why)
        finally:
            shutil.rmtree(str(tmp))

    def test_repo_specs_for_reads_given_folder(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "design").mkdir()
            (tmp / "design" / "a.md").write_text("---\nsource_interview: rm/R5.md\n---\n", encoding="utf-8")
            repo = cbc.Repo(str(tmp))
            self.assertEqual([p for p, _t in repo.specs_for("rm/R5.md", "design/")], ["design/a.md"])
            self.assertEqual(repo.specs_for("rm/R5.md", "other/"), [])
        finally:
            shutil.rmtree(str(tmp))

    def test_other_bundle_design_under_non_default_folder(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            subprocess.run(["git", "init", "-q", str(tmp)], check=True)
            (tmp / "rm").mkdir()
            (tmp / "design").mkdir()
            (tmp / "rm" / "roadmap.md").write_text(
                ROADMAP.replace("source_brief: b.md\n", "source_brief: b.md\nspecs_dir: design\n"), encoding="utf-8")
            other = "---\nsource_interview: rm/R5.md\n---\nOTHER"
            (tmp / "design" / "other.md").write_text(other, encoding="utf-8")
            repo = cbc.Repo(str(tmp))
            view, why = cbc._roadmap_view({"roadmap": "rm/roadmap.md"}, repo)
            self.assertIsNone(why)
            self.assertEqual(view["specs_dir"], "design/")
            block = {"kind": "bundle", "fields": {"묶음": "R5.md"}}
            self.assertEqual(cbc._block_specs(block, view, repo), ([("design/other.md", other)], []))
            self.assertEqual(cbc._block_specs(block, dict(view, specs_dir="docs/superpowers/specs/"), repo), ([], []))
        finally:
            shutil.rmtree(str(tmp))

    def test_caller_resolved_folder_wins_over_roadmap_reread(self):   # R8 — 상태 계산이 해결자로 정한 폴더를 덮지 않는다
        class Resolved:
            specs_dir = "from-resolver/"

            def read(self, rel):
                return ROADMAP if rel == "rm/roadmap.md" else None

            def exists(self, rel):
                return False

        view, why = cbc._roadmap_view({"roadmap": "rm/roadmap.md"}, Resolved())
        self.assertIsNone(why)
        self.assertEqual(view["specs_dir"], "from-resolver/")

    def test_tree_repo_constructor_folder_is_honoured(self):
        import roadmap_status as rs

        class FakeTree:
            def __init__(self):
                self.folders, self.failures = [], []

            def grep_files(self, tree, fixed, pathspec):
                self.folders.append(pathspec)
                return []

        fake = FakeTree()
        repo = rs._GitTreeRepo(fake, "tree", "design/")
        repo.specs_for("rm/R5.md", None)   # 생성자 폴더
        repo.specs_for("rm/R5.md", "other/")
        repo.specs_for("rm/R5.md", "other/")   # 같은 폴더는 메모
        self.assertEqual(fake.folders, ["design/", "other/"])

    def test_tree_repo_unread_spec_is_unknown(self):   # 기본 브랜치 트리에서 찾았지만 못 읽은 설계문서 — 받든다고 치지 않는다
        import roadmap_status as rs

        class FakeTree:
            failures = ()   # 이 가짜의 git 은 실패하지 않는다

            def grep_files(self, tree, fixed, pathspec):
                return ["design/x.md"]

            def blob(self, tree, rel):
                return None

        repo = rs._GitTreeRepo(FakeTree(), "tree", "design/")
        self.assertEqual(repo.specs_for("rm/R5.md", "design/"), [])
        self.assertEqual(repo.unreadable_specs("design/"), ["design/x.md"])
        block = {"id": "R9", "kind": "bundle", "fields": {"묶음": "R5.md"}, "assigned": ["S8"]}
        ok, why = cbc._serves(block, "S8", {"rel": "rm/roadmap.md", "specs_dir": "design/"}, repo, "R1")
        self.assertIsNone(ok)
        self.assertIn("R9 의 설계문서를 못 읽었다: design/x.md", why)

    def test_tree_repo_unread_stays_with_its_bundle(self):   # A 의 못 읽은 문서가 뒤에 본 B 의 판정에 번지지 않는다
        import roadmap_status as rs
        b_doc = ("---\nsource_interview: rm/B.md\n---\n\n## 번호 대조\n\n| 번호 | 처리 | 근거 |\n|---|---|---|\n"
                 "| S9 | 기각 — x | y |\n")

        class FakeTree:
            failures = ()   # 이 가짜의 git 은 실패하지 않는다

            def grep_files(self, tree, fixed, pathspec):
                return {"rm/A.md": ["design/a.md"], "rm/B.md": ["design/b.md"]}[fixed]

            def blob(self, tree, rel):
                return b_doc if rel == "design/b.md" else None

        view = {"rel": "rm/roadmap.md", "specs_dir": "design/"}
        blk = {"A": {"id": "RA", "kind": "bundle", "fields": {"묶음": "A.md"}, "assigned": ["S8"]},
               "B": {"id": "RB", "kind": "bundle", "fields": {"묶음": "B.md"}, "assigned": ["S8"]}}
        for order in (("A", "B"), ("B", "A")):
            repo = rs._GitTreeRepo(FakeTree(), "tree", "design/")
            got = {k: cbc._serves(blk[k], "S8", view, repo, "R1") for k in order}
            self.assertEqual(got["B"], (True, None), order)
            self.assertEqual(got["A"], (None, "RA 의 설계문서를 못 읽었다: design/a.md"), order)

    def test_tree_repo_grep_failure_is_unknown(self):   # git grep 이 실패하면 그 묶음의 설계문서가 있는지 모른다
        import roadmap_status as rs

        class FakeTree:
            def __init__(self):
                self.failures = []

            def grep_files(self, tree, fixed, pathspec):
                self.failures.append("git grep 실패(rc 128): x")
                return []

        repo = rs._GitTreeRepo(FakeTree(), "tree", "design/")
        block = {"id": "R9", "kind": "bundle", "fields": {"묶음": "R5.md"}, "assigned": ["S8"]}
        ok, why = cbc._serves(block, "S8", {"rel": "rm/roadmap.md", "specs_dir": "design/"}, repo, "R1")
        self.assertIsNone(ok)
        self.assertEqual(why, "R9 의 설계문서를 못 읽었다: design/")

    def test_tree_branch_spec_read_error_is_unknown(self):   # 트리의 브랜치 블록 spec — 확인된 부재만 「아직 없음」
        import roadmap_status as rs

        class FakeGit:
            no_links = False

            def __init__(self, err):
                self.err, self.failures = err, []

            def blob(self, rev, path):
                return None

            def run_err(self, *args):
                return 128 if self.err.startswith("fatal") else 1, "", self.err

            def fail(self, sub, rc, err):
                self.failures.append(sub)

        view = {"rel": "rm/roadmap.md", "specs_dir": "design/"}
        block = {"id": "P1", "kind": "branch", "fields": {"spec": "design/p1.md"}, "assigned": ["S8"]}
        for err, want, failed in (("fatal: path 'design/p1.md' does not exist in 'tree'\n", (True, None), []),
                                  ("", (None, "P1 의 설계문서를 못 읽었다: design/p1.md"), ["cat-file"])):
            git = FakeGit(err)
            git.absent, git.link = rs.Git.absent.__get__(git), rs.Git.link.__get__(git)
            repo = rs._GitTreeRepo(git, "tree", "design/")
            self.assertEqual(cbc._serves(block, "S8", view, repo, "R1"), want, err)
            self.assertEqual(git.failures, failed, err)

    def test_git_absent_reads_real_git_messages(self):   # 부재 판독이 실제 git 의 말과 맞는다(흉내 아님)
        import os
        import roadmap_status as rs
        tmp = Path(tempfile.mkdtemp())
        try:
            env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
            for args in (["init", "-q"], ["add", "."], ["-c", "user.email=x@y", "-c", "user.name=x", "commit", "-qm", "i"]):
                if args[0] == "add":
                    (tmp / "d").mkdir()
                    (tmp / "d" / "a.md").write_text("a\n", encoding="utf-8")
                subprocess.run(["git", *args], cwd=str(tmp), env=env, check=True, capture_output=True)
            git = rs.Git(str(tmp))
            self.assertFalse(git.absent("HEAD", "d/a.md"))
            self.assertTrue(git.absent("HEAD", "d/zz.md"))
            self.assertTrue(git.absent("HEAD", "nope/zz.md"))
            self.assertEqual(git.failures, [])
            self.assertFalse(git.absent("deadbeef", "d/a.md"))   # 잘못된 rev — 부재가 아니다
            self.assertEqual(len(git.failures), 1)
        finally:
            shutil.rmtree(str(tmp))

    def test_spec_without_table_serves_broken_table_is_unknown(self):   # 표 없는 옛 설계문서는 기각 기록이 없을 뿐이다
        class OneDoc:
            def __init__(self, text):
                self.text = text

            def read(self, rel):
                return self.text

            def absent(self, rel):
                return False

        view = {"rel": "rm/roadmap.md", "specs_dir": "design/"}
        block = {"id": "P1", "kind": "branch", "fields": {"spec": "design/p1.md"}, "assigned": ["S8"]}
        self.assertEqual(cbc._serves(block, "S8", view, OneDoc("# 옛 설계\n\n본문\n"), "R1"), (True, None))
        ok, why = cbc._serves(block, "S8", view, OneDoc("# 설계\n\n## 번호 대조\n\n| a |\n"), "R1")
        self.assertIsNone(ok)
        self.assertIn("번호 대조 표를 읽지 못했다", why)
        twice = "# 설계\n\n## 번호 대조\n\n| a |\n\n## 번호 대조 (R8)\n\n| b |\n"   # 절이 둘 — 검사 전체가 죽지 않는다
        ok, why = cbc._serves(block, "S8", view, OneDoc(twice), "R1")
        self.assertIsNone(ok)
        self.assertIn("번호 대조 표를 읽지 못했다", why)


if __name__ == "__main__":
    unittest.main()
