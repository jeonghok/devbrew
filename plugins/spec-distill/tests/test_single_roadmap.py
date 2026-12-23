#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""single_roadmap.py — 에픽 하나짜리 로드맵(하나짜리 로드맵 설계 AC1 · AC6 · AC7).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py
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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_roadmap_write_check as F  # noqa: E402 — brief · audit 견본

SR = F.SCRIPTS / "single_roadmap.py"
INTENT = "docs/superpowers/intent/"
ROADMAPS = "docs/superpowers/roadmaps/"
RM = ROADMAPS + "2026-01-02-topic/roadmap.md"
BRIEF_BYTES = F.brief().encode("utf-8")
STATE = "---\ntype: context-state\n---\n\n# 상태\n\n## 메모\n\n앞 단계의 글\n"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")


class Make(unittest.TestCase):
    SAY = ("--name", "한 에픽", "--intent", "뜻", "--scope", "한다 x / 안 한다 y")
    SPEC = "docs/superpowers/specs/s-design.md"

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(os.path.realpath(tmp.name)) / "repo"
        subprocess.run(["git", "init", "-q", "-b", "feature/topic", str(cls.root)], check=True, env=ENV)

    def setUp(self):
        # 레포는 한 번 세우고 문서 폴더만 새로 쓴다.
        shutil.rmtree(str(self.root / "docs"), ignore_errors=True)
        self.place("2026-01-02-topic-context")

    def place(self, stem):
        folder = self.root / INTENT
        folder.mkdir(parents=True, exist_ok=True)
        self.brief = folder / (stem + ".md")
        self.state = folder / (stem + ".state.md")
        self.brief.write_bytes(BRIEF_BYTES)
        (folder / (stem + ".audit.md")).write_text(F.AUDIT, encoding="utf-8")
        self.state.write_text(STATE, encoding="utf-8")

    def make(self, *extra):
        cmd = [sys.executable, str(SR), "--root", str(self.root), "make", "--brief", str(self.brief),
               "--approval", "확정하고 이어서 리더 — 로드맵 PR 머지까지", "--date", "2026-01-03"] + list(extra)
        p = subprocess.run(cmd, capture_output=True, encoding="utf-8", env=ENV)
        self.err = p.stderr
        return p.returncode, p.stdout

    def status(self, roadmap):
        p = subprocess.run([sys.executable, str(F.RS), "--roadmap-file", roadmap, "--json"],
                           cwd=str(self.root), capture_output=True, encoding="utf-8", env=ENV)
        return json.loads(p.stdout)

    def block(self):
        text = (self.root / RM).read_text(encoding="utf-8")
        return text.split("### E1 — ", 1)[1].split("\n## ", 1)[0].splitlines()

    def refused(self, *extra, rc=1):
        """만들지 않았고 상태 파일도 로드맵 폴더도 부르기 전 그대로다. 사유를 돌려준다."""
        before = F.digest(self.root / "docs")
        got, out = self.make(*self.SAY, *extra)
        self.assertEqual(got, rc, out + self.err)
        self.assertEqual(out[:len("single-roadmap: REFUSED ")], "single-roadmap: REFUSED ", self.err)
        self.assertEqual(len(out.splitlines()), 1, out)
        self.assertEqual(F.digest(self.root / "docs"), before)
        return out

    def test_bundle_kind_from_a_single_brief(self):
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)
        rep = self.status(RM)
        self.assertEqual([b["id"] for b in rep["blocks"]], ["E1"])
        self.assertEqual((rep["unassigned"], rep["orphans"], rep["format_errors"]), ([], [], []))
        self.assertEqual(rep["blocks"][0]["branch"], "feature/topic-e1")
        self.assertTrue((self.root / RM).parent.joinpath("E1.md").is_file())
        self.assertEqual(self.brief.read_bytes(), BRIEF_BYTES)      # brief 를 고치지 않는다
        self.assertIn(F.W.RISK_ORDER_NOTICE, out)   # 생성기의 알림을 삼키지 않는다

    def test_branch_kind_points_at_the_spec(self):
        # 설계문서는 작업 브랜치에만 있다 — 이 worktree 에 없어도 만든다.
        rc, out = self.make(*self.SAY, "--spec", self.SPEC, "--branch", "feature/work")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- spec: " + self.SPEC, self.block())
        self.assertEqual(self.status(RM)["blocks"][0]["branch"], "feature/work")
        self.assertFalse((self.root / RM).parent.joinpath("E1.md").exists())

    def test_spec_without_branch_is_usage(self):
        rc, out = self.make(*self.SAY, "--spec", self.SPEC)
        self.assertEqual((rc, out), (2, ""))
        self.assertFalse((self.root / ROADMAPS).exists())

    def test_bad_arguments_are_usage(self):
        for extra in (("--intent", "두\n줄"), ("--name", " "), ("--flow", "조사"), ("--output", "docs/x.md"),
                      ("--date", "2026-1-3"), ("--spec", "/abs/s-design.md", "--branch", "feature/work"),
                      ("--brief", str(self.root / "docs")), ("--brief", str(self.root.parent / "x.md"))):
            with self.subTest(extra):
                self.assertEqual(self.make(*self.SAY, *extra)[0], 2)
        self.assertEqual(self.state.read_text(encoding="utf-8"), STATE)

    def test_flow_and_output_reach_the_block(self):
        rc, out = self.make(*self.SAY, "--flow", "조사", "--output", "docs/research/x.md")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- 흐름: 조사", self.block())
        self.assertIn("- 산출물: docs/research/x.md", self.block())

    def test_split_brief_is_refused(self):
        split = F.brief().replace("## 7. Next Action\n\n", "## 7. Next Action\n\n분해됨 — %s\n\n" % RM)
        self.brief.write_text(split, encoding="utf-8")
        self.refused()
        self.assertFalse((self.root / ROADMAPS).exists())

    def test_bundle_epic_cannot_use_the_current_branch(self):
        self.refused("--branch", "feature/topic")

    def test_unreadable_inputs(self):
        for name in ("brief", "audit", "state"):
            with self.subTest(name):
                self.setUp()
                {"brief": self.brief, "state": self.state,
                 "audit": self.brief.with_suffix(".audit.md")}[name].unlink()
                self.refused(rc=3)

    def test_brief_without_a_title_is_unreadable(self):
        self.brief.write_text(F.brief().replace("# 검사용 brief\n", ""), encoding="utf-8")
        self.refused(rc=3)

    def test_old_tail_names_the_same_folder(self):
        shutil.rmtree(str(self.root / INTENT))
        self.place("2026-01-02-topic-interview")
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)

    def test_detached_head_needs_a_branch(self):
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                        "commit", "-q", "--allow-empty", "-m", "x"], check=True, env=ENV)
        self.addCleanup(subprocess.run, ["git", "-C", str(self.root), "checkout", "-q", "feature/topic"], env=ENV)
        subprocess.run(["git", "-C", str(self.root), "checkout", "-q", "--detach"], check=True, env=ENV)
        self.refused(rc=3)
        self.assertEqual(self.make(*self.SAY, "--branch", "feature/work")[0], 0, self.err)

    # 앞서 에픽 둘로 나눴다가 되돌아온 상태 파일 — 표와 생성 기록이 남아 있고 뒤에 다른 절이 있다.
    OLD_STATE = STATE + "\n" + F.table(F.E1, F.E2).split("\n", 2)[2] + (
        "\n승인: 「옛 승인」\n\n## 생성 기록\n\n- %s\n- docs/old/E2.md\n\n## 뒤 절\n\n뒤의 글\n" % RM)

    def test_old_table_without_files_is_replaced(self):
        self.state.write_text(self.OLD_STATE, encoding="utf-8")
        rc, out = self.make(*self.SAY)
        self.assertEqual(rc, 0, out + self.err)
        text = self.state.read_text(encoding="utf-8")
        rows = [ln for ln in text.splitlines() if ln.startswith("| E")]
        self.assertEqual([r.split(" | ")[1] for r in rows], ["한 에픽"])
        self.assertIn("\n승인: 「확정하고 이어서 리더 — 로드맵 PR 머지까지」\n", text)
        self.assertNotIn("옛 승인", text)
        self.assertTrue(text.startswith(STATE))
        self.assertIn("## 뒤 절\n\n뒤의 글\n", text)

    def test_a_recorded_file_left_behind_is_refused(self):
        self.state.write_text(self.OLD_STATE, encoding="utf-8")
        left = self.root / "docs/old/E2.md"
        left.parent.mkdir()
        left.write_text("옛 묶음\n", encoding="utf-8")
        self.assertIn("docs/old/E2.md", self.refused())

    def test_making_twice_is_refused(self):
        self.assertEqual(self.make(*self.SAY)[0], 0, self.err)
        self.refused()

    def test_generator_refusal_leaves_nothing(self):
        # 앞의 것은 쓰기 전에, 뒤의 것은 로드맵을 쓴 뒤 검증에서 실패한다.
        for extra, why in ((("--approval", "짝 없는 「"), "짝이 맞아야"), (("--branch", "a · a"), "브랜치가 두 번 있다")):
            with self.subTest(why):
                self.assertIn(why, self.refused(*extra))
                self.assertFalse((self.root / ROADMAPS).exists())

    def test_foreign_roadmap_is_not_overwritten(self):
        foreign = self.root / RM
        foreign.parent.mkdir(parents=True)
        foreign.write_text("남의 글\n", encoding="utf-8")
        self.assertIn(RM, self.refused())

    def test_unread_settings_are_said_on_stderr(self):
        # 기본 브랜치(origin/HEAD)가 없어 레포 설정을 읽지 못하고 기본 폴더에 만든다 — 그 사실을 삼키지 않는다.
        settings = self.root / ".devbrew.md"
        settings.write_text("---\nroadmaps_dir: docs/rm/\n---\n", encoding="utf-8")
        self.addCleanup(settings.unlink)
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)
        self.assertIn("origin/HEAD", self.err)


if __name__ == "__main__":
    unittest.main()
