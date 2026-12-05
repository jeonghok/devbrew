#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_prep.py fill — 머지 준비 담당자에게 보내는 글을 틀로 채워 옮김 폴더에 쓴다(설계 §4 · AC22).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import merge_prep as M  # noqa: E402

SCRIPT = SCRIPTS / "merge_prep.py"
RM = "docs/r/rm/roadmap.md"
DROP = ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID", "HC_TERMINAL_ID", "GIT_DIR", "GIT_WORK_TREE")
TAIL_FIRST = "너는 따로 띄운 세션에서 일한다. 리더의 주소: t9."
FIRST_LINE = "머지 준비 보내는 글 — "
FIRST_BLOCK_LINE = "1. 스위트 대조: worktree 에서"
RECHECK_BLOCK_LINE = "결과를 받은 뒤 기본 브랜치가 움직여 결과 파일이 낡았다."


def env(**kv):
    e = {k: v for k, v in os.environ.items() if k not in DROP}
    e.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
    e.update({k: v for k, v in kv.items() if v is not None})
    return e


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=str(cwd), env=env(),
                   check=True, capture_output=True)


class FillRepo(unittest.TestCase):
    """`git init` 한 임시 레포 — 머리말만 있는 로드맵 파일 하나(옛 형식)."""
    LAYOUT = ""

    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.w = (self.t / "w").resolve()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.w)], env=env(), check=True)
        self.w = self.w.resolve()
        self.roadmap = self.w / RM
        self.roadmap.parent.mkdir(parents=True)
        self.roadmap.write_text("---\ntype: roadmap\n%s---\n# r\n" % self.LAYOUT, encoding="utf-8")
        git(self.w, "add", "-A")
        git(self.w, "commit", "-qm", "init")
        self.relay = self.w / ".claude" / "spec-distill" / "conductor" / "rm" / "files" / "relay" / "A1"

    def tearDown(self):
        shutil.rmtree(str(self.t), ignore_errors=True)

    def with_origin(self, settings=None):
        """원격 origin 과 그 기본 브랜치를 둔다 — 해결자가 기본 브랜치 판 설정 파일을 읽으려면 필요하다."""
        if settings is not None:
            (self.w / ".devbrew.md").write_text(settings, encoding="utf-8")
            git(self.w, "add", "-A")
            git(self.w, "commit", "-qm", "settings")
        bare = self.t / "origin.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(bare)], env=env(), check=True)
        git(self.w, "remote", "add", "origin", str(bare))
        git(self.w, "push", "-q", "origin", "main")
        git(self.w, "remote", "set-head", "origin", "main")

    def fill(self, *extra, branch="feature/a1", pr="7", worktree="/w/a1", terminal="t9", **kv):
        args = ["--root", str(self.w), "fill", "--roadmap", RM, "--epic", "A1", "--branch", branch, "--pr", pr,
                "--worktree", worktree, *extra]
        p = subprocess.run([sys.executable, str(SCRIPT), *args], env=env(HC_TERMINAL_ID=terminal, **kv),
                           capture_output=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def sent(self, out):
        first = out.splitlines()[0]
        self.assertTrue(first.startswith(FIRST_LINE), out)
        return Path(first[len(FIRST_LINE):])


class FillTests(FillRepo):
    def test_fill_writes_all_slots(self):
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        path = self.sent(out)
        self.assertEqual(path, self.relay / "merge-prep-pr7-1.md")
        text = path.read_text(encoding="utf-8")
        self.assertNotIn("{{", text)
        report = self.w / ".claude" / "spec-distill" / "conductor" / "rm" / "files" / "report" / "A1"
        result = str(report / "merge-prep-pr7.md")
        for want in ("t9", "feature/a1", "#7", result, TAIL_FIRST):
            self.assertIn(want, text)
        for kept in ("<hc from=…>", "<경로>"):   # 꼬리에서 틀의 자리가 아닌 꺾쇠 글은 그대로 남는다
            self.assertIn(kept, text)
        self.assertIn("결과 파일 — " + result, out.splitlines())
        self.assertIn("물음 파일 — " + str(self.relay / "merge-prep-pr7-1-ask-1.md"), out.splitlines())

    def test_fill_numbers_each_dispatch(self):
        rc, out1, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, err)
        rc, out2, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.sent(out1).name, "merge-prep-pr7-1.md")
        self.assertEqual(self.sent(out2).name, "merge-prep-pr7-2.md")
        self.assertEqual(out1.splitlines()[1], out2.splitlines()[1])

    def test_fill_stops_on_empty_leader_address(self):
        rc, out, err = self.fill("--via", "session", terminal="")
        self.assertEqual(rc, 1, out + err)
        self.assertIn("채우지 못한 자리: 리더 주소", out + err)
        self.assertEqual(list(self.relay.glob("merge-prep-pr7-*.md")) if self.relay.exists() else [], [])
        self.assertFalse((self.w / ".claude").exists(), "거절이 상태 폴더를 만들었다")

    def test_fill_agent_has_no_tail_but_agent_fence(self):
        rc, out, err = self.fill("--via", "agent", terminal="")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertNotIn("리더의 주소: ", text)
        self.assertNotIn(TAIL_FIRST, text)
        self.assertIn("너는 하위 agent 로 일한다.", text)
        self.assertNotIn("{{", text)

    def test_fill_review_model_absent(self):
        self.with_origin()
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, err)
        self.assertIn("(값 없음 — 모델 칸을 빼 세션 모델로 간다)", self.sent(out).read_text(encoding="utf-8"))

    def test_fill_review_model_unreadable(self):
        rc, out, err = self.fill("--via", "session")   # origin 이 없어 해결자가 기본 브랜치를 모른다(종료 코드 3)
        self.assertEqual(rc, 0, err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("(설정을 읽지 못함 — ", text)
        self.assertIn(" — 모델 칸을 빼 세션 모델로 간다)", text)
        self.assertNotIn(M.MODEL_ABSENT, text)

    def test_fill_mode_picks_one_block(self):
        rc, out, err = self.fill("--via", "session", "--mode", "recheck")
        self.assertEqual(rc, 0, err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(RECHECK_BLOCK_LINE, text)
        self.assertNotIn(FIRST_BLOCK_LINE, text)
        rc, out, err = self.fill("--via", "session", "--mode", "first")
        self.assertEqual(rc, 0, err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(FIRST_BLOCK_LINE, text)
        self.assertNotIn(RECHECK_BLOCK_LINE, text)

    def test_fill_default_mode_is_first(self):
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, err)
        self.assertIn(FIRST_BLOCK_LINE, self.sent(out).read_text(encoding="utf-8"))

    def test_values_are_inserted_once(self):
        rc, out, err = self.fill("--via", "session", branch="feature/{{x}}")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("feature/{{x}}", self.sent(out).read_text(encoding="utf-8"))
        before = sorted(p.name for p in self.relay.iterdir())
        for field in ("worktree", "branch"):
            rc, out, err = self.fill("--via", "session", **{field: "a\nb"})
            self.assertEqual(rc, 2, out + err)
            self.assertEqual(sorted(p.name for p in self.relay.iterdir()), before)
        rc, out, err = self.fill("--via", "session", pr="7x")
        self.assertEqual(rc, 2, out + err)

    def test_tail_values_are_inserted_once(self):
        rc, out, err = self.fill("--via", "session", branch="feature/<결과 파일>")
        self.assertEqual(rc, 0, out + err)
        # 꼬리 줄 자체를 본다 — 틀 쪽 자리(`{{브랜치}}`)가 낸 같은 글자와 섞이지 않게
        self.assertIn("worktree 이고 feature/<결과 파일> 에 서 있다.", self.sent(out).read_text(encoding="utf-8"))

    def test_fill_refuses_linked_relay_dir(self):
        elsewhere = self.t / "elsewhere"
        elsewhere.mkdir()
        self.relay.parent.mkdir(parents=True)
        os.symlink(str(elsewhere), str(self.relay))
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 3, out + err)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_fill_unreadable_roadmap_is_3(self):
        self.roadmap.unlink()
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 3, out + err)


class TeamLayout(FillRepo):
    LAYOUT = "layout: team\n"

    def test_fill_team_layout(self):
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(M.FORMAT_TEAM, text)
        self.assertNotIn(M.FORMAT_OLD, text)
        self.assertIn("쓴다. 리더에게는 hc send", text)   # 멈춤 문장 자리가 빈 글이고 공백도 남지 않는다
        self.assertNotIn("<멈춤 문장>", text)
        self.assertNotIn("{{", text)

    def test_old_layout_has_old_paragraph(self):
        self.roadmap.write_text("---\ntype: roadmap\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(M.FORMAT_OLD, text)
        self.assertNotIn(M.FORMAT_TEAM, text)

    def test_unknown_layout_is_3(self):
        self.roadmap.write_text("---\ntype: roadmap\nlayout: weird\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 3, out + err)


class TemplateMatchesConstants(unittest.TestCase):
    def fence(self):
        return M.read_template().sections["결과 파일"]

    def test_template_result_block_matches_constants(self):
        self.assertEqual(M.result_block_problems(self.fence()), [])

    def test_each_missing_name_is_reported(self):
        names = ["## " + n for n in M.RESULT_SECTIONS] + ["### " + n for n in M.REVIEW_SUBSECTIONS]
        for keys in (M.HEAD_KEYS, M.SUITE_KEYS, M.REVIEW_KEYS, M.AFTER_KEYS, M.BODY_KEYS):
            names += ["- %s:" % k for k in keys]
        base = self.fence().split("\n")
        for name in names:
            kept = [ln for ln in base if not ln.startswith(name)]
            self.assertEqual(M.result_block_problems("\n".join(kept)), [name], name)

    def test_missing_key_and_reviewer_down_are_named(self):
        text = self.fence().replace("- 기준선에도 있는 실패:", "- x:").replace(M.REVIEWER_DOWN, "y")
        self.assertEqual(M.result_block_problems(text), ["- 기준선에도 있는 실패:", M.REVIEWER_DOWN])

    def test_headings_inside_fences_are_not_sections(self):
        tpl = M.parse_template("# t\n\n## 가\n\n```text\n## 안\n```\n\n## 나\n\n본문\n")
        self.assertEqual(sorted(tpl.sections), ["가", "나"])
        self.assertEqual(tpl.sections["가"], "## 안")


class ReviewModelPresent(FillRepo):
    def test_fill_review_model_from_settings(self):
        self.with_origin("---\nreview_model: opus\n---\n")
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("리뷰 모델(리더가 해결자에서 읽은 값): opus", text)
        self.assertNotIn(M.MODEL_ABSENT, text)


class Paths(FillRepo):
    def test_read_paths_do_not_create_and_refuse_links(self):
        fresh = self.t / "fresh"
        subprocess.run(["git", "init", "-q", str(fresh)], env=env(), check=True)
        r = M.result_read_path(fresh, RM, "A1", 7)
        self.assertEqual(r.name, "merge-prep-pr7.md")
        self.assertFalse((fresh / ".claude").exists())
        self.assertEqual(M.suite_read_path(fresh, RM, "A1", 7).name, "merge-prep-pr7-suite.txt")
        self.assertEqual(M.review_read_path(fresh, RM, "A1", 7, 3).name, "merge-prep-pr7-review-3.md")
        link = self.w / ".claude" / "spec-distill" / "conductor" / "rm" / "files" / "report" / "A1"
        link.parent.mkdir(parents=True, exist_ok=True)
        os.symlink(str(self.t), str(link))
        with self.assertRaises(M.L.Fail) as cm:
            M.result_read_path(self.w, RM, "A1", 7)
        self.assertEqual(cm.exception.rc, 3)

    def test_path_helpers_share_report_dir(self):
        r = M.result_path(self.w, RM, "A1", 7)
        self.assertEqual(M.suite_path(self.w, RM, "A1", 7).parent, r.parent)
        self.assertEqual(M.review_path(self.w, RM, "A1", 7, 2).parent, r.parent)
        self.assertEqual((r.name, M.suite_path(self.w, RM, "A1", 7).name, M.review_path(self.w, RM, "A1", 7, 2).name),
                         ("merge-prep-pr7.md", "merge-prep-pr7-suite.txt", "merge-prep-pr7-review-2.md"))


if __name__ == "__main__":
    unittest.main()
