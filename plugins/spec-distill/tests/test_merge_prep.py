#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_prep.py fill — 머지 준비 담당자에게 보내는 글을 틀로 채워 옮김 폴더에 쓴다(설계 §4 · AC22).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import merge_check  # noqa: E402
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
    TARGET = ("--pr", "7")   # 형식이 정하는 대상 인자 — 옛 형식은 `--pr`, team 형식은 `--job` · `--plan`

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

    def fill(self, *extra, branch="feature/a1", target=None, worktree="/w/a1", terminal="t9", **kv):
        args = ["--root", str(self.w), "fill", "--roadmap", RM, "--epic", "A1", "--branch", branch,
                *(self.TARGET if target is None else target), "--worktree", worktree, *extra]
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

    def test_fill_carries_leader_model(self):
        rc, out, err = self.fill("--via", "session", "--leader-model", "opus")
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.sent(out).read_text(encoding="utf-8").count("리더 모델: opus — "), 1)
        self.assertNotIn("리더 모델", out)

    def test_fill_says_when_the_leader_model_is_not_recognised(self):
        for value in ("<리더 모델>", "gpt-9", "opus fable"):
            rc, out, err = self.fill("--via", "session", "--leader-model", value)
            self.assertEqual(rc, 0, out + err)
            self.assertEqual([value in ln for ln in out.splitlines() if ln.startswith("알림: ") and "리더 모델" in ln], [True], out)

    def test_fill_without_leader_model_says_unknown_and_goes_on(self):
        rc, out, err = self.fill("--via", "agent")
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.sent(out).read_text(encoding="utf-8").count("리더 모델: 모름 — "), 1)
        self.assertEqual(sum(ln.startswith("알림: ") and "리더 모델" in ln for ln in out.splitlines()), 1, out)   # 고칠 수 있는 쪽(리더)이 그 자리에서 안다

    def test_fill_refuses_multiline_leader_model(self):
        rc, out, err = self.fill("--via", "session", "--leader-model", "a\nb")
        self.assertEqual(rc, 2, out + err)
        self.assertIn("--leader-model 는 비지 않은 한 줄이어야 한다", out + err)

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

    def test_fill_has_no_model_slot(self):
        """리뷰 모델 자리는 걷혔다(PR #411 — 모델 등급). 통합 리뷰어 자리는 담당자가 등급 모듈로 읽고, fill 은 세 줄만 낸다."""
        self.with_origin()
        rc, out, err = self.fill("--via", "session", "--leader-model", "opus")
        self.assertEqual(rc, 0, err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertNotIn("리뷰 모델", text)
        self.assertEqual(len(out.splitlines()), 3, out)
        self.assertNotIn("리뷰 모델 — ", out)
        # 통합 리뷰어 자리의 등급 줄 — `<SD>` 가 플러그인 절대경로로 바뀌어 담당자 셸에서 돈다
        self.assertIn('tier_line="$(python3 "%s"/scripts/model_tier.py tier strong --leader "<리더 모델>")"' % M.PLUGIN, text)
        self.assertIn('model: "<tier_line 의 첫 낱말>",', text)
        # 읽지 못함 · 등급을 옮김 줄은 담당자가 결과 파일로 옮겨 적는다(리더는 보내는 글을 읽지 않는다)
        self.assertIn("`[모델 등급]` 으로 시작하는 줄(읽지 못함 · 등급을 옮김)이나 등급 모듈의 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)이 나왔으면 그 줄을 결과 파일의 `## 리더가 할 것` 에 글자 그대로 옮겨 적는다", text)
        # 읽지 못함 줄은 「위 사유」만 가리킨다 — 사유를 붙이지 않으면 사용자가 왜 못 읽었는지 못 본다
        self.assertIn("사유 줄을 같은 줄 끝에", text)

    def test_fill_does_not_read_settings(self):
        rc, out, err = self.fill("--via", "session", "--leader-model", "opus")   # origin 이 없어 해결자라면 기본 브랜치를 모른다 — fill 은 해결자를 부르지 않는다
        self.assertEqual(rc, 0, err)
        self.assertEqual(len(out.splitlines()), 3, out)
        self.assertEqual(err, "", err)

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
        rc, out, err = self.fill("--via", "session", target=("--pr", "7x"))
        self.assertEqual(rc, 2, out + err)

    def test_tail_values_are_inserted_once(self):
        rc, out, err = self.fill("--via", "session", branch="feature/<결과 파일>")
        self.assertEqual(rc, 0, out + err)
        # 꼬리 줄 자체를 본다 — 틀 쪽 자리(`{{브랜치}}`)가 낸 같은 글자와 섞이지 않게
        self.assertIn("worktree 이고 feature/<결과 파일> 에 서 있다.", self.sent(out).read_text(encoding="utf-8"))

    def test_fill_replaces_plugin_root_marker(self):
        plugin = str(M.PLUGIN)
        command = 'python3 "%s"/scripts/merge_check.py run --roadmap docs/r/rm/roadmap.md --branch feature/a1 --keep-merged' % plugin
        for via in ("session", "agent"):
            rc, out, err = self.fill("--via", via)
            self.assertEqual(rc, 0, out + err)
            text = self.sent(out).read_text(encoding="utf-8")
            self.assertNotIn("<SD>", text, via)
            self.assertIn(command, text, via)
        # 사용자가 넣은 값 안의 글자는 건드리지 않는다 — 한 번 넣고 다시 보지 않는다
        rc, out, err = self.fill("--via", "session", branch="feature/<SD>")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("feature/<SD>", self.sent(out).read_text(encoding="utf-8"))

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
    TARGET = ("--job", "J1", "--plan", "2")

    def test_fill_team_names_files_by_job_and_plan(self):
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        path = self.sent(out)
        self.assertEqual(path, self.relay / "merge-prep-J1-plan2-1.md")
        text = path.read_text(encoding="utf-8")
        report = self.w / ".claude" / "spec-distill" / "conductor" / "rm" / "files" / "report" / "A1"
        for want in (report / "merge-prep-J1-plan2.md", report / "merge-prep-J1-plan2-suite.txt",
                     report / "merge-prep-J1-plan2-review-1.md"):
            self.assertIn(str(want), text)
        self.assertIn("J1 계획 2", text)
        self.assertNotIn("merge-prep-pr", text)
        self.assertNotIn("#", [ln for ln in text.splitlines() if ln.startswith("너는 머지 준비 담당자다.")][0])

    def test_fill_team_layout(self):
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(M.FORMAT_TEAM, text)
        self.assertNotIn(M.FORMAT_OLD, text)
        self.assertIn("쓴다. 리더에게는 hc send", text)   # 멈춤 문장 자리가 빈 글이고 공백도 남지 않는다
        self.assertNotIn("<멈춤 문장>", text)
        self.assertNotIn("{{", text)

    def test_team_format_sentences_are_pinned(self):
        for want in ("지적 · 새 실패를 고치지 않는다", "리더가 쓴다", "`- 쓴 절:` 은 `%s`" % M.NO_PR_BODY):
            self.assertIn(want, M.FORMAT_TEAM)
        rc, out, err = self.fill("--via", "session", "--mode", "recheck")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("`- 쓴 절:` 은 `%s`" % M.NO_PR_BODY, self.sent(out).read_text(encoding="utf-8"))

    def test_old_layout_has_old_paragraph(self):
        self.roadmap.write_text("---\ntype: roadmap\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=("--pr", "7"))
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn(M.FORMAT_OLD, text)
        self.assertNotIn(M.FORMAT_TEAM, text)

    def test_unknown_layout_is_3(self):
        self.roadmap.write_text("---\ntype: roadmap\nlayout: weird\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 3, out + err)


class ResultArg(FillRepo):   # AC19 — 채운 과제 글의 스위트 대조 명령에 구현 결과 파일 경로가 들어 있다
    LAYOUT = "layout: team\n"
    TARGET = ("--job", "J1", "--plan", "2")
    RES = "docs/r/rm/jobs/J1/results/"

    def setUp(self):
        super().setUp()
        self.with_origin("---\nroadmaps_dir: docs/r/\n---\n")   # 로드맵 폴더 설정 — 팀 폴더가 docs/r/rm 이다

    def branch(self, *names):
        git(self.w, "checkout", "-q", "-b", "feature/a1")
        for name in names:
            path = self.w / self.RES / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x\n", encoding="utf-8")
        git(self.w, "add", "-A")
        git(self.w, "commit", "-q", "--allow-empty", "-m", "결과 파일")
        git(self.w, "checkout", "-q", "main")

    def test_team_fill_carries_the_newest_implement_result(self):
        self.branch("implement-plan-2-1.md", "implement-plan-2-2.md", "implement-plan-1-5.md", "review-plan-2-9.md")
        for mode in ("first", "recheck"):
            rc, out, err = self.fill("--via", "session", "--mode", mode)
            self.assertEqual(rc, 0, out + err)
            text = self.sent(out).read_text(encoding="utf-8")
            self.assertIn("--keep-merged --result %simplement-plan-2-2.md > " % self.RES, text, mode)
            self.assertNotIn("{{", text, mode)
            self.assertNotIn("알림: 구현 결과 파일", out, mode)

    def test_team_fill_falls_back_to_the_planless_implement_result(self):   # 설계 없는 흐름 — 계획 번호 없는 이름
        self.branch("implement-1.md", "implement-3.md", "review-4.md")
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("--keep-merged --result %simplement-3.md > " % self.RES, self.sent(out).read_text(encoding="utf-8"))
        self.assertNotIn("알림: 구현 결과 파일", out)

    def test_team_fill_without_a_result_file_says_so(self):
        self.branch()
        rc, out, err = self.fill("--via", "session")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("--keep-merged > ", text)
        self.assertNotIn("--result", text.split("merge_check.py run", 1)[1].split("`", 1)[0])   # 명령 글(코드 자리)만 — 같은 줄의 더한 문장은 `--result` 를 말한다
        self.assertIn("알림: 구현 결과 파일을 찾지 못해 스위트 대조 명령에 --result 를 싣지 않았다 — ", out)

    def test_old_layout_has_no_result_argument_and_no_notice(self):
        self.roadmap.write_text("---\ntype: roadmap\n---\n", encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=("--pr", "7"))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("--keep-merged > ", self.sent(out).read_text(encoding="utf-8"))
        self.assertNotIn("알림: 구현 결과 파일", out)

    def test_first_fill_does_not_call_an_unseen_failure_a_race(self):   # 설계 §3.1 — 까닭은 가리지 않는다
        self.branch("implement-plan-2-1.md")
        rc, out, err = self.fill("--via", "session", "--mode", "first")
        self.assertEqual(rc, 0, out + err)
        text = self.sent(out).read_text(encoding="utf-8")
        self.assertIn("가리지 않는다", text)
        self.assertNotIn("경합으로 보고", text)


TEAM_ARGS_MSG = "team 형식은 --job 과 --plan 을 받고 --pr 은 받지 않는다"
OLD_ARGS_MSG = "옛 형식은 --pr 을 받고 --job · --plan 은 받지 않는다"
OLD_LAYOUT = "---\ntype: roadmap\n---\n# r\n"
TEAM_LAYOUT = "---\ntype: roadmap\nlayout: team\n---\n# r\n"


class FillTargetArgs(FillRepo):
    """대상 인자는 로드맵 형식이 정한다 — 맞지 않으면 2 와 사유 한 줄이고 아무것도 쓰지 않는다."""

    def refused(self, layout, target, why):
        self.roadmap.write_text(layout, encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=target)
        self.assertEqual((rc, out), (2, ""), out + err)
        self.assertEqual(err, M.PREFIX + why + "\n")
        self.assertFalse((self.w / ".claude").exists())

    def test_team_takes_job_and_plan(self):
        self.roadmap.write_text(TEAM_LAYOUT, encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=("--job", "J1", "--plan", "3"))
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.sent(out), self.relay / "merge-prep-J1-plan3-1.md")

    def test_filled_text_tells_the_worker_the_head_value_check_compares(self):
        """담당자가 결과 머리 `- PR:` 에 쓸 값으로 채운 글이 알리는 것이 `check` 가 견주는 값(`CheckRepo.HEAD` 의 글자)과 같다."""
        for layout, target, want in ((OLD_LAYOUT, ("--pr", "7"), "#7"), (TEAM_LAYOUT, ("--job", "J1", "--plan", "2"), "J1 계획 2")):
            self.roadmap.write_text(layout, encoding="utf-8")
            rc, out, err = self.fill("--via", "session", target=target)
            self.assertEqual(rc, 0, out + err)
            told = re.findall(r"`- PR:` 값은 `([^`]*)` 이다", self.sent(out).read_text(encoding="utf-8"))
            self.assertEqual(told, [want], (layout, told))

    def test_old_takes_pr(self):
        self.roadmap.write_text(OLD_LAYOUT, encoding="utf-8")
        rc, out, err = self.fill("--via", "session", target=("--pr", "12"))
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.sent(out), self.relay / "merge-prep-pr12-1.md")

    def test_team_refuses_pr(self):
        for target in (("--pr", "7"), ("--pr", "7", "--job", "J1", "--plan", "2"), ("--job", "J1"), ("--plan", "2"), ()):
            self.refused(TEAM_LAYOUT, target, TEAM_ARGS_MSG)

    def test_old_refuses_job_and_plan(self):
        for target in (("--job", "J1", "--plan", "2"), ("--pr", "7", "--job", "J1"), ("--pr", "7", "--plan", "2"), ()):
            self.refused(OLD_LAYOUT, target, OLD_ARGS_MSG)

    def test_values_that_are_not_a_name_or_count_are_refused(self):
        for plan in ("0", "x", "-1", "2 ", "\u0662"):
            self.refused(TEAM_LAYOUT, ("--job", "J1", "--plan", plan), "--plan 는 1 이상의 숫자여야 한다: %r" % plan)
        for pr in ("0", "7x", ""):
            self.refused(OLD_LAYOUT, ("--pr", pr), "--pr 는 1 이상의 숫자여야 한다: %r" % pr)
        for job in ("../x", "a/b", "a b", "", "leader", "a\nb", ".hidden", "x" + "\n"):
            self.roadmap.write_text(TEAM_LAYOUT, encoding="utf-8")
            rc, out, err = self.fill("--via", "session", target=("--job", job, "--plan", "2"))
            self.assertEqual((rc, out), (2, ""), (job, out, err))
            self.assertTrue(err.startswith(M.PREFIX + "--job: "), err)
            self.assertFalse((self.w / ".claude").exists(), job)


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

    def test_headings_inside_a_four_backtick_block_are_not_sections(self):   # 닫히지 않은 물결표 줄은 뒤를 가리지 않는다
        block = "````md\n```bash\necho hi\n```\n## 안\n- 예시\n````\n"
        tpl = M.parse_template("# t\n\n## 가\n\n%s\n## 나\n\n~~~\n\n## 다\n" % block)
        self.assertEqual(sorted(tpl.sections), ["가", "나", "다"])
        self.assertEqual(tpl.sections["가"], block.strip())

    def test_odd_blocks_hide_no_later_heading(self):
        for block in (CheckTests.LIST_BLOCK, CheckTests.ONE_LINE):
            tpl = M.parse_template("# t\n\n## 가\n\n%s\n## 나\n\n```bash\n## 안\n```\n\n## 다\n" % block)
            self.assertEqual(sorted(tpl.sections), ["가", "나", "다"], block)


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

    def test_bad_epic_name_is_2_on_read_paths(self):
        for fn in (M.result_read_path, M.suite_read_path):
            for bad in ("../x", "", ".."):
                with self.assertRaises(M.L.Fail) as cm:
                    fn(self.w, RM, bad, 7)
                self.assertEqual(cm.exception.rc, 2, (fn.__name__, bad))
        with self.assertRaises(M.L.Fail) as cm:
            M.review_read_path(self.w, RM, "a/b", 7, 1)
        self.assertEqual(cm.exception.rc, 2)

    def test_path_helpers_share_report_dir(self):
        r = M.result_path(self.w, RM, "A1", 7)
        self.assertEqual(M.suite_path(self.w, RM, "A1", 7).parent, r.parent)
        self.assertEqual(M.review_path(self.w, RM, "A1", 7, 2).parent, r.parent)
        self.assertEqual((r.name, M.suite_path(self.w, RM, "A1", 7).name, M.review_path(self.w, RM, "A1", 7, 2).name),
                         ("merge-prep-pr7.md", "merge-prep-pr7-suite.txt", "merge-prep-pr7-review-2.md"))


SUITE_HEAD = "[spec-distill] 스위트 대조 — feature/a1(%s) 를 기본 브랜치 main(%s) 에 합친 사본(%s)%s"   # 끝 %s 는 merge_check.HEAD_TAILS 의 꼬리
GH_BODY = "## 요약\n\n본문\n\n## 통합 리뷰 인계\n\n- 없음\n\n## 리뷰 뒤 반영\n\n- 없음\n"
RESULT = """## 머리
- PR: {head}
- 브랜치 끝: {tip}
- 기본 브랜치: {base}
- 끝난 때: 2026-12-05 10:00

## 스위트 대조
- 첫 줄: {first}
- 종료 코드: {code}
- 출력 파일: {suite}
- 판정 줄: {verdict}
- 새 실패: {newfail}
- 기준선에도 있는 실패: {baseline}
- 원인과 고친 커밋: 없음

## 통합 리뷰
{review}
### 이 PR 이 고침
- 없음
### 뒤 에픽이 고침
- 없음

## 리뷰 뒤 반영
- 고친 것: 없음
- 좁은 재리뷰: 0번
- 멈춘 조건: 없음

## PR 본문
- 쓴 절: {body}

## 리더가 할 것
- 없음

## 막힘
- 없음
"""


class CheckRepo(unittest.TestCase):
    """원격(진짜 bare)을 가진 임시 레포 — 기본 브랜치 main · 브랜치 feature/a1. 가짜는 PATH 앞의 `gh` 뿐이다.
    GITHUB 면 origin 주소를 GitHub 꼴로 바꾸고(gh 문이 주소를 읽는다) 원격 추적 ref 는 이미 받아 둔 것을 쓴다(`--no-fetch`)."""
    GITHUB = True
    TAIL = "detected"
    STEM, HEAD = "pr7", "#7"   # 파일 이름의 대상 부분과 결과 파일 `- PR:` 값 — 옛 형식
    TARGET = ("--pr", "7")

    def suite_head(self, tip8=None, base8=None):
        return SUITE_HEAD % (tip8 or self.tip[:8], base8 or self.base[:8], "abcdef12", merge_check.HEAD_TAILS[self.TAIL])

    def setUp(self):
        self.t = Path(tempfile.mkdtemp()).resolve()
        self.w = self.t / "w"
        self.bare = self.t / "origin.git"
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.w)], env=env(), check=True)
        self.roadmap = self.w / RM
        self.roadmap.parent.mkdir(parents=True)
        self.roadmap.write_text("---\ntype: roadmap\n---\n# r\n", encoding="utf-8")
        git(self.w, "add", "-A")
        git(self.w, "commit", "-qm", "init")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.bare)], env=env(), check=True)
        git(self.w, "remote", "add", "origin", str(self.bare))
        git(self.w, "push", "-q", "origin", "main")
        git(self.w, "remote", "set-head", "origin", "main")
        git(self.w, "checkout", "-q", "-b", "feature/a1")
        (self.w / "a1.txt").write_text("a1\n", encoding="utf-8")
        git(self.w, "add", "a1.txt")
        git(self.w, "commit", "-qm", "a1")
        git(self.w, "push", "-q", "origin", "feature/a1")
        self.report = self.w / ".claude" / "spec-distill" / "conductor" / "rm" / "files" / "report" / "A1"
        self.report.mkdir(parents=True)
        self.bin = self.t / "bin"
        self.bin.mkdir()
        self.gh_log = self.t / "gh.log"
        self.gh_body = self.t / "gh-body.txt"
        self.gh_body.write_text(GH_BODY, encoding="utf-8")
        fake = self.bin / "gh"
        fake.write_text('#!/bin/sh\necho "$@" >> "%s"\ncat "%s"\n' % (self.gh_log, self.gh_body), encoding="utf-8")
        fake.chmod(0o755)
        self.tip, self.base = self.rev("origin/feature/a1"), self.rev("origin/main")
        if self.GITHUB:
            git(self.w, "remote", "set-url", "origin", "https://github.com/me/r.git")
        self.write_all()

    def tearDown(self):
        shutil.rmtree(str(self.t), ignore_errors=True)

    def rev(self, ref):
        return subprocess.run(["git", "rev-parse", ref], cwd=str(self.w), env=env(), check=True,
                              capture_output=True, encoding="utf-8").stdout.strip()

    def set_layout(self, layout):
        """로드맵 머리말의 형식 — 빈 값이면 옛 형식."""
        self.roadmap.write_text("---\ntype: roadmap\n%s---\n# r\n" % ("layout: %s\n" % layout if layout else ""), encoding="utf-8")

    def go_team(self):
        """로드맵을 team 형식으로 바꾸고 대상 인자와 파일 이름을 `--job J1 --plan 2` 의 것으로 맞춘다 — 파일은 다시 쓴다."""
        self.set_layout("team")
        self.STEM, self.HEAD, self.TARGET = "J1-plan2", "J1 계획 2", ("--job", "J1", "--plan", "2")
        self.write_all(body=M.NO_PR_BODY)

    def write_all(self, **over):
        """맞는 결과 파일 · 스위트 출력 파일 · 리뷰어 원문을 쓴다. over 로 결과 파일의 자리 값을 바꾼다."""
        self.review = self.report / ("merge-prep-%s-review-1.md" % self.STEM)
        self.review.write_text("리뷰어 원문\n", encoding="utf-8")
        self.suite = self.report / ("merge-prep-%s-suite.txt" % self.STEM)
        head = self.suite_head()
        self.verdict = "판정: 새 실패 없음"
        self.suite_text = "[spec-distill] fetch 알림\n%s\n- 이 브랜치에만 있는 실패 0개\n%s\n" % (head, self.verdict)
        self.suite.write_text(self.suite_text, encoding="utf-8")
        vals = dict(head=self.HEAD, tip=self.tip, base=self.base, first=head, suite=str(self.suite), verdict=self.verdict,
                    baseline="없음", code="0", newfail="없음", review="- 리뷰어 원문: %s\n" % self.review, body="통합 리뷰 인계 · 리뷰 뒤 반영")
        vals.update(over)
        self.result = self.report / ("merge-prep-%s.md" % self.STEM)
        self.result.write_text(RESULT.format(**vals), encoding="utf-8")

    def check(self, *extra, fetch=None, target=None):
        fetch = (not self.GITHUB) if fetch is None else fetch
        args = ["--root", str(self.w), "check", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                *(self.TARGET if target is None else target)]
        if not fetch:
            args.append("--no-fetch")
        e = env(PATH="%s%s%s" % (self.bin, os.pathsep, os.environ["PATH"]))
        p = subprocess.run([sys.executable, str(SCRIPT), *args, *extra], env=e, capture_output=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def gh_calls(self):
        return self.gh_log.read_text(encoding="utf-8") if self.gh_log.exists() else ""


class CheckTests(CheckRepo):
    def test_all_five_match(self):
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines()[0], "머지 준비 결과 대조: 받음 — %s" % self.result)
        self.assertEqual(out.splitlines()[1], M.WORKER_FILES)   # 받음 바로 다음 줄 — 담당자가 쓴 파일끼리 견줬다는 것
        self.assertNotIn("기준선에도 있는 실패", out)
        self.assertIn("pr view 7", self.gh_calls())

    def test_accepted_output_says_the_sources_were_written_by_the_worker(self):
        for want in ("스위트 출력 파일과 리뷰어 원문 파일은 담당자가 쓴 것이다", "스위트를 다시 돌리지 않았고",
                     "리뷰어가 돌았는지도 확인하지 못한다", "담당자가 적은 것으로 보인다"):
            self.assertIn(want, M.WORKER_FILES)
        self.write_suite(["- 양쪽 다 있는 실패 1개: a"], "판정: 새 실패 없음", baseline="a")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertEqual(lines[1], M.WORKER_FILES)   # 담당자 파일에서 온 줄(기준선 실패)보다 앞에 온다
        self.assertLess(lines.index(M.WORKER_FILES), next(i for i, ln in enumerate(lines) if ln.startswith("기준선에도 있는 실패")))
        self.review.unlink()   # 짝 — 받지 않을 때는 그 줄을 내지 않는다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn(M.WORKER_FILES, out)

    def test_head_line_tails_of_merge_check_are_accepted(self):
        self.assertEqual(sorted(merge_check.HEAD_TAILS), ["detected", "full", "listed", "skipped"])
        for key in merge_check.HEAD_TAILS:
            self.TAIL = key
            self.write_all()
            rc, out, err = self.check()
            self.assertEqual(rc, 0, (key, out + err))

    def test_suite_head_line_differs(self):
        head = self.suite_head()
        self.write_all(first=head.replace("스위트 대조", "스위트 대조 ", 1))   # 한 글자 다르다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "첫 줄" in ln for ln in out.splitlines()), out)

    def test_suite_head_commits_must_match_head(self):
        for kw in ({"tip8": "deadbeef"}, {"base8": "deadbeef"}):
            head = self.suite_head(**kw)
            self.write_all(first=head)
            self.suite.write_text("%s\n%s\n" % (head, self.verdict), encoding="utf-8")   # 줄은 같고 커밋만 어긋난다
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (kw, out + err))
            self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "deadbeef" in ln for ln in out.splitlines()), out)

    def test_missing_pr_body_section(self):
        self.gh_body.write_text(GH_BODY.replace("## 리뷰 뒤 반영", "### 리뷰 뒤 반영"), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        lines = [ln for ln in out.splitlines() if ln.startswith("- PR 본문:")]
        self.assertEqual(len(lines), 1, out)
        self.assertIn("리뷰 뒤 반영", lines[0])
        self.assertNotIn("통합 리뷰 인계」", lines[0])

    def test_reviewer_file_missing_or_empty(self):
        self.review.write_bytes(b"")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "리뷰어 원문" in ln for ln in out.splitlines()), out)
        self.review.unlink()
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and str(self.review) in ln for ln in out.splitlines()), out)

    def test_reviewer_down_is_refused(self):
        self.write_all(review="- %s: 사용 한도\n" % M.REVIEWER_DOWN)
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "받지 않는다" in ln and "사용 한도" in ln
                            for ln in out.splitlines()), out)

    def test_review_section_without_reviewer_or_reason_is_refused(self):
        self.write_all(review="")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") for ln in out.splitlines()), out)

    def write_suite(self, extra_lines, verdict, baseline="없음", code="0", **over):
        """출력 파일을 `extra_lines` 와 판정 줄로 다시 쓰고 결과 파일이 그 원천을 그대로 적게 한다."""
        head = self.suite_head()
        kw = dict(first=head, verdict=verdict, baseline=baseline, code=code)
        kw.update(over)   # 결과 파일만 출력 파일과 다르게 적을 때
        self.write_all(**kw)
        self.suite.write_text("%s\n%s\n%s\n" % (head, "\n".join(extra_lines), verdict), encoding="utf-8")

    def test_baseline_failures_are_not_a_mismatch(self):
        self.write_suite(["- 양쪽 다 있는 실패 2개: a · b"], "판정: 새 실패 없음", baseline="a · b")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines()[0], "머지 준비 결과 대조: 받음 — %s" % self.result)
        self.assertIn("기준선에도 있는 실패 2개 — 반려 사유가 아니다(사용자에게 따로 보인다): a · b", out.splitlines())

    def test_failed_output_lines_above_the_verdict_are_accepted(self):
        # merge_check.py 가 실패가 있던 쪽마다 `판정:` 줄 위에 내는 「- 실패 출력 — <쪽>: <경로>」 줄이 있어도 받는다
        self.write_suite(["- 양쪽 다 있는 실패 1개: a",
                          "- 실패 출력 — 합친 사본: /w/merge-check/failed-output/run-1-merged.txt",
                          "- 실패 출력 — 기본 브랜치 사본: /w/merge-check/failed-output/run-1-base.txt"],
                         "판정: 새 실패 없음", baseline="a")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines()[0], "머지 준비 결과 대조: 받음 — %s" % self.result)
        self.assertIn("기준선에도 있는 실패 1개 — 반려 사유가 아니다(사용자에게 따로 보인다): a", out.splitlines())

    ALARMS = ["- 알림: 구현 결과를 견준 줄", "- 알림(합친 사본): x", "- 알림(기본 브랜치 사본): y"]
    SHOWN = ["스위트 알림(반려 사유 아님 — 사용자에게 따로 보인다): 합친 사본: x",
             "스위트 알림(반려 사유 아님 — 사용자에게 따로 보인다): 기본 브랜치 사본: y"]

    def test_suite_alarms_are_shown_when_accepted(self):
        self.write_suite(self.ALARMS, "판정: 새 실패 없음")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual([ln for ln in out.splitlines() if ln.startswith("스위트 알림")], self.SHOWN)

    def test_suite_alarms_are_shown_when_refused_and_not_counted(self):
        self.write_suite(self.ALARMS, "판정: 새 실패 1개 — 고치거나 이유를 적는다", code="1", newfail="c")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertEqual(out.splitlines()[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 1개")
        self.assertEqual([ln for ln in out.splitlines() if ln.startswith("스위트 알림")], self.SHOWN)

    def test_new_failure_in_verdict_is_refused(self):
        verdict = "판정: 새 실패 1개 — 고치거나 이유를 적는다"
        self.write_suite(["- 이 브랜치에만 있는 실패 1개: c"], verdict)
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertIn("- 스위트 대조: 새 실패가 남았다 — 반려 사유", out.splitlines())
        self.assertNotIn("기준선에도 있는 실패", out)

    def test_baseline_failures_listed_in_output_must_be_written(self):
        self.write_suite(["- 양쪽 다 있는 실패 2개: a · b"], "판정: 새 실패 없음", baseline="없음")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "기준선에도 있는 실패" in ln for ln in out.splitlines()), out)

    UNSETTLED = "판정: 새 실패는 찾지 못했으나 이름으로 가르지 못한 단위가 있다 — 위 줄을 사용자에게 보인다"

    def test_unsettled_rc4_is_accepted_with_a_note(self):
        self.write_suite(["- 이름 대조 불가 — 단위 수준만 1개: u"], self.UNSETTLED, code="4")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받음 — %s" % self.result)
        self.assertTrue(any("이름으로 가르지 못한 단위" in ln and "반려 사유 아님 — 사용자에게 따로 보인다" in ln and "u" in ln
                            for ln in lines[1:]), out)

    def test_unsettled_rc4_must_match_the_output(self):
        self.write_suite(["- 이름 대조 불가 — 단위 수준만 1개: u"], self.UNSETTLED, code="0")   # 종료 코드가 4 가 아니다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 종료 코드: ") for ln in out.splitlines()), out)
        self.assertNotIn("반려 사유 아님", out)
        self.write_suite(["- 이름 대조 불가 — 단위 수준만 1개: u"], self.UNSETTLED, code="4")   # 판정 줄이 출력 파일과 다르다
        self.result.write_text(self.result.read_text(encoding="utf-8").replace(self.UNSETTLED, "판정: 새 실패 없음", 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 판정 줄: ") for ln in out.splitlines()), out)
        self.assertNotIn("반려 사유 아님", out)

    def test_unknown_verdict_is_not_accepted(self):
        verdict = "판정: 알 수 없는 말"
        self.write_suite([], verdict)
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "판정" in ln for ln in out.splitlines()), out)

    def test_verdict_line_in_result_must_match_output(self):
        self.write_all(verdict="판정: 새 실패 없음 ")   # 결과 파일이 끝에 공백을 더했다
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)   # 끝 공백은 줄 끝을 다듬어 같다
        self.write_all(verdict="판정: 새 실패 0개")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 판정 줄: ") for ln in out.splitlines()), out)

    def test_suite_output_without_head_line(self):
        self.suite.write_text("[spec-distill] 설정 출처 알림\n판정: 새 실패 없음\n", encoding="utf-8")   # 머리 줄 없이 끝난 출력
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("Traceback", err)
        self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "머리 줄이 없다" in ln for ln in out.splitlines()), out)
        self.suite.unlink()
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("Traceback", err)

    def test_result_for_another_pr_is_refused(self):
        self.result.write_text(self.result.read_text(encoding="utf-8").replace("- PR: #7", "- PR: #8", 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- PR: ") and "#8" in ln and "#7" in ln for ln in out.splitlines()), out)

    def test_broken_result_file(self):
        text = self.result.read_text(encoding="utf-8")
        gone = text.replace("## 통합 리뷰\n", "## 통합 리뷰 (고침)\n", 1)
        twice = text + "\n## 통합 리뷰\n- 리뷰어 원문: %s\n" % self.review
        for label, broken, want in (("없다", gone, "「## 통합 리뷰」 절이 없다"), ("두 번", twice, "「## 통합 리뷰」 절이 두 번 있다")):
            self.result.write_text(broken, encoding="utf-8")
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (label, out + err))
            self.assertTrue(any(ln.startswith("- 결과 파일: ") and want in ln for ln in out.splitlines()), (label, out))
            self.assertNotIn("Traceback", err)
        self.result.write_text(text.replace("- 쓴 절: ", "- 쓴 것: ", 1), encoding="utf-8")   # 키가 빠진 절도 빈 값으로 읽지 않는다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 결과 파일: ") and "쓴 절" in ln for ln in out.splitlines()), out)

    def test_missing_result_file_is_3(self):
        self.result.unlink()
        rc, out, err = self.check()
        self.assertEqual(rc, 3, out + err)
        self.assertNotIn("받지 않음", out)

    def test_check_creates_nothing(self):
        def tree():
            return sorted((str(p), p.stat().st_mtime_ns) for p in self.w.rglob("*") if ".git" not in p.relative_to(self.w).parts)
        before = tree()
        self.check()
        self.assertEqual(tree(), before)

    def test_empty_written_sections_is_refused(self):
        for blank in ("", "   "):
            self.write_all(body=blank)
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (blank, out + err))
            self.assertTrue(any(ln.startswith("- PR 본문: ") and "쓴 절" in ln for ln in out.splitlines()), out)
        self.assertEqual(self.gh_calls(), "")

    def test_abbreviated_hash_is_refused(self):
        self.write_all(tip=self.tip[:8])
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 브랜치 끝: ") for ln in out.splitlines()), out)
        self.write_all(base=self.base[:8])
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 기본 브랜치: ") for ln in out.splitlines()), out)

    def test_every_mismatch_is_collected(self):
        self.write_all(tip="0" * 40, verdict="판정: 새 실패 1개 — 고치거나 이유를 적는다")
        self.gh_body.write_text("## 요약\n", encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        lines = out.splitlines()
        for want in ("- 브랜치 끝: ", "- 스위트 대조: ", "- PR 본문: "):
            self.assertTrue(any(ln.startswith(want) for ln in lines), (want, out))
        n = len(lines) - 1
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 %d개" % n, out)
        self.assertGreaterEqual(n, 3)

    def test_reviewer_evidence_must_be_the_expected_file(self):
        other = self.report / "notes.md"
        other.write_text("내용\n", encoding="utf-8")
        outside = self.t / "merge-prep-pr7-review-2.md"
        outside.write_text("밖의 파일\n", encoding="utf-8")
        (self.report / outside.name).write_text("보고 폴더 안의 같은 이름\n", encoding="utf-8")   # 같은 이름이 안에도 있어도 밖의 경로는 받지 않는다
        other_pr = self.report / "merge-prep-pr8-review-1.md"
        other_pr.write_text("다른 PR\n", encoding="utf-8")
        for label, path in (("임의 파일", "/etc/hosts"), ("다른 PR 의 원문", str(other_pr)), ("결과 파일 자신", str(self.result)), ("이름이 다른 파일", str(other)),
                            ("보고 폴더 밖", str(outside))):
            self.write_all(review="- 리뷰어 원문: %s\n" % path)
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (label, out + err))
            self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and path in ln for ln in out.splitlines()), (label, out))

    def test_reviewer_evidence_symlink_is_refused(self):
        real = self.t / "real.md"
        real.write_text("내용\n", encoding="utf-8")
        self.review.unlink()
        os.symlink(str(real), str(self.review))
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "링크" in ln for ln in out.splitlines()), out)

    def test_second_numbered_reviewer_file_is_accepted(self):
        second = self.report / "merge-prep-pr7-review-2.md"
        second.write_text("두 번째\n", encoding="utf-8")
        self.write_all(review="- 리뷰어 원문: %s\n- 리뷰어 원문: %s\n" % (self.report / "merge-prep-pr7-review-1.md", second))
        second.write_text("두 번째\n", encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)

    def test_reviewer_down_in_any_form_is_refused(self):
        valid = "- 리뷰어 원문: %s\n" % self.review
        for label, line in (("대시 꼴", "- %s — 사용 한도\n" % M.REVIEWER_DOWN), ("대시 없는 꼴", "%s: 사용 한도\n" % M.REVIEWER_DOWN),
                            ("키 꼴 + 공백", "-  %s : 사용 한도\n" % M.REVIEWER_DOWN)):
            self.write_all(review=valid + line)
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (label, out + err))
            self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "받지 않는다" in ln for ln in out.splitlines()), (label, out))
        self.write_all(review=valid)   # 짝 — 글자가 없으면 받는다
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)

    def test_reviewer_down_quoted_in_findings_is_not_down(self):
        """지적을 옮겨 적는 소절 안의 키 꼴 아닌 언급 · 펜스 안의 글자는 리뷰어가 돌지 못했다는 말이 아니다 — 받는다.
        소절 안이어도 키 꼴 줄은 진짜 보고와 가를 수 없어 받지 않는다(좁은 재리뷰 1 — 옛 기대값은 받음)."""
        valid = "- 리뷰어 원문: %s\n" % self.review
        quotes = (("이 PR 이 고침 · 대시 꼴", "### 이 PR 이 고침\n", "- 「- %s:」 줄을 여러 원문으로 쓰게 한다\n", 0),
                  ("이 PR 이 고침 · 키 꼴", "### 이 PR 이 고침\n", "- %s: 사용 한도 — 이 글자를 인용한 지적\n", 1),
                  ("뒤 에픽이 고침 · 맨 글", "### 뒤 에픽이 고침\n", "%s 를 고친다\n", 0))
        for label, head, body, want in quotes:
            self.write_all(review=valid)
            text = self.result.read_text(encoding="utf-8")
            self.result.write_text(text.replace(head, head + body % M.REVIEWER_DOWN, 1), encoding="utf-8")
            rc, out, err = self.check()
            self.assertEqual(rc, want, (label, out + err))
        fenced = valid + "```text\n- %s: 사용 한도\n```\n" % M.REVIEWER_DOWN   # 소절 앞이어도 펜스 안은 예시다
        self.write_all(review=fenced)
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)

    def test_reviewer_down_before_subsections_is_still_refused(self):
        """소절 앞 · 펜스 밖이면 어떤 꼴이든 거절 — 펜스 안의 `### ` 줄은 소절 머리가 아니다."""
        valid = "- 리뷰어 원문: %s\n" % self.review
        cases = (("키 꼴", valid + "- %s: 사용 한도\n"), ("대시 꼴", valid + "- %s — 사용 한도\n"),
                 ("인용 꼴", valid + "리뷰는 「%s」 — 사용 한도\n"),
                 ("펜스 안 소절 머리 뒤", valid + "```text\n### 이 PR 이 고침\n```\n- %s: 사용 한도\n"))
        for label, review in cases:
            self.write_all(review=review % M.REVIEWER_DOWN)
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (label, out + err))
            self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "받지 않는다" in ln for ln in out.splitlines()), (label, out))

    def test_reviewer_down_in_subsection_without_evidence_is_refused(self):
        """소절 안의 키 꼴 아닌 언급은 거절 사유로 세지 않지만 — 원문 줄이 없으면 근거 없음으로 받지 않는다."""
        self.write_all(review="")
        text = self.result.read_text(encoding="utf-8")
        self.result.write_text(text.replace("### 이 PR 이 고침\n", "### 이 PR 이 고침\n- 「%s」 를 고친다\n" % M.REVIEWER_DOWN, 1),
                               encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any("리뷰가 돌았다는 근거가 없다" in ln for ln in out.splitlines()), out)

    def test_reviewer_down_with_value_none_is_not_down(self):
        valid = "- 리뷰어 원문: %s\n" % self.review
        for value in ("없음", ""):   # 틀의 「값이 없으면 없음」 을 따른 정직한 담당자 — 리뷰어는 돌았다
            self.write_all(review=valid + "- %s: %s\n" % (M.REVIEWER_DOWN, value))
            rc, out, err = self.check()
            self.assertEqual(rc, 0, (value, out + err))
        self.write_all(review="- %s: 없음\n" % M.REVIEWER_DOWN)   # 짝 — 원문 줄이 없으면 그래도 받지 않는다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any("리뷰가 돌았다는 근거가 없다" in ln for ln in out.splitlines()), out)
        self.write_all(review=valid + "- %s: 사용 한도\n" % M.REVIEWER_DOWN)   # 짝 — 진짜 사유는 그대로 거절
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any("받지 않는다" in ln and "사용 한도" in ln for ln in out.splitlines()), out)

    # 「통합 리뷰어가 돌지 못했다」 판정의 경우 표 — 자리 × 꼴. 리뷰어 원문 줄(파일 있음)은 늘 함께 있다.
    DOWN_FORMS = (("키 꼴 값 있음", "- {X}: 사용 한도\n"), ("키 꼴 + 공백", "-  {X} : 사용 한도\n"),
                  ("키 꼴 값 없음", "- {X}: 없음\n"), ("키 꼴 빈 값", "- {X}:\n"),
                  ("대시 꼴", "- {X} — 사용 한도\n"), ("맨 글", "{X} 를 고친다\n"), ("맨 글 콜론", "{X}: 사용 한도\n"),
                  ("인용 「」", "- 「- {X}:」 줄을 여러 원문으로 쓰게 한다\n"), ("인용 백틱", "- `{X}` 를 인용한 지적\n"),
                  ("줄 가운데", "- 리뷰어 하나는 {X}: 사용 한도 라고 적었다\n"))
    DOWN_KEY_FORMS = ("키 꼴 값 있음", "키 꼴 + 공백")
    DOWN_NONE_FORMS = ("키 꼴 값 없음", "키 꼴 빈 값")

    def place_in_review(self, where, line):
        """맞는 결과 파일을 쓰고 `## 통합 리뷰` 절의 `where` 자리에 `line` 을 넣는다."""
        valid = "- 리뷰어 원문: %s\n" % self.review
        tail = "### 뒤 에픽이 고침\n- 없음\n"
        if where == "소절 앞":
            return self.write_all(review=valid + line)
        if where == "펜스 안 · 소절 앞":
            return self.write_all(review=valid + "```text\n" + line + "```\n")
        if where == "닫히지 않은 펜스 뒤 · 소절 앞":   # 들여 쓴 펜스 — 절 가르기는 펜스로 보지 않아 뒤 절이 살아 있다
            return self.write_all(review=valid + "  ```text\n" + line)
        self.write_all(review=valid)
        text = self.result.read_text(encoding="utf-8")
        old, new = {"이 PR 이 고침": ("### 이 PR 이 고침\n", "### 이 PR 이 고침\n" + line),
                    "뒤 에픽이 고침": ("### 뒤 에픽이 고침\n", "### 뒤 에픽이 고침\n" + line),
                    "절 끝": (tail, tail + line),
                    "펜스 안 · 소절 안": ("### 이 PR 이 고침\n", "### 이 PR 이 고침\n```text\n" + line + "```\n"),
                    "닫히지 않은 펜스 뒤 · 절 끝": (tail, tail + "  ```text\n" + line),
                    "이름 밖 소절": (tail, tail + "### 기타\n" + line)}[where]
        self.assertEqual(text.count(old), 1)
        self.result.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_down_case(self, where, label, want, mark):
        line = dict(self.DOWN_FORMS)[label].format(X=M.REVIEWER_DOWN)
        self.place_in_review(where, line)
        rc, out, err = self.check()
        self.assertEqual(rc, want, (where, label, out + err))
        if want:
            hits = [ln for ln in out.splitlines() if ln.startswith("- 통합 리뷰: ") and "받지 않는다" in ln and mark in ln]
            self.assertTrue(hits, (where, label, mark, out))
        return out

    def test_reviewer_down_key_form_is_refused_anywhere_in_section(self):
        """키 꼴(`- 통합 리뷰어가 돌지 못했다: <사유>`)은 소절 안 · 절 끝에서도 받지 않고 찾은 자리를 사유 줄에 싣는다."""
        marks = {"소절 앞": "첫 소절 앞", "이 PR 이 고침": "「### 이 PR 이 고침」", "뒤 에픽이 고침": "「### 뒤 에픽이 고침」",
                 "절 끝": "「### 뒤 에픽이 고침」", "이름 밖 소절": "「### 기타」"}
        for where, mark in marks.items():
            for label in self.DOWN_KEY_FORMS:
                with self.subTest(where=where, form=label):
                    out = self.assert_down_case(where, label, 1, mark)
                    self.assertTrue(any(mark in ln and "사용 한도" in ln for ln in out.splitlines()), out)
                    line = next(ln for ln in out.splitlines() if ln.startswith("- 통합 리뷰: ") and "사용 한도" in ln)
                    quoted, real = "옮겨 적은 지적이면", "리뷰어가 정말 돌지 못했으면"
                    if where == "소절 앞":   # 자리가 맞는 보고 — 안내를 붙이지 않는다
                        self.assertIn("첫 소절 앞에 있다", line)
                        self.assertNotIn(quoted, line)
                        self.assertNotIn(real, line)
                    else:                    # 소절 머리 뒤 — 두 경우를 다 말하고, 소절 안이라고 단정하지 않는다
                        self.assertIn(mark + " 머리 뒤에 있다", line)
                        self.assertIn(quoted, line)
                        self.assertIn(real, line)
                        self.assertNotIn("소절 안", line)

    def test_reviewer_down_case_table_by_place_and_form(self):
        """자리 × 꼴의 칸마다 — 소절 앞은 그 글자면 받지 않고(값 없음 · 빈 값은 받음), 소절 안은 키 꼴 값 있음만 받지 않고,
        닫힌 펜스 안은 받고, 닫히지 않은 펜스 뒤는 꼴과 상관없이 받지 않는다."""
        for where in ("소절 앞", "이 PR 이 고침", "뒤 에픽이 고침", "절 끝", "펜스 안 · 소절 앞", "펜스 안 · 소절 안",
                      "닫히지 않은 펜스 뒤 · 소절 앞", "닫히지 않은 펜스 뒤 · 절 끝"):
            for label, _ in self.DOWN_FORMS:
                if where.startswith("닫히지 않은"):
                    want, mark = 1, "펜스가 닫히지 않았다"
                elif where.startswith("펜스 안"):
                    want, mark = 0, ""
                elif where == "소절 앞":
                    want, mark = (0 if label in self.DOWN_NONE_FORMS else 1), "첫 소절 앞"
                else:
                    want, mark = (1 if label in self.DOWN_KEY_FORMS else 0), "「### "
                with self.subTest(where=where, form=label):
                    self.assert_down_case(where, label, want, mark)

    def test_unclosed_fence_in_review_section_is_refused(self):
        """닫히지 않은 펜스는 그 뒤 줄을 건너뛰는 허가가 아니다 — 그 글자가 없어도 받지 않는다. 닫힌 펜스는 받는다(짝)."""
        valid = "- 리뷰어 원문: %s\n" % self.review
        self.write_all(review=valid + "  ```text\n- 다른 말\n")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "펜스가 닫히지 않았다" in ln for ln in out.splitlines()), out)
        self.write_all(review=valid + "  ```text\n- 다른 말\n  ```\n")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("펜스가 닫히지 않았다", out)

    def test_four_backtick_quote_in_review_section(self):   # 네 백틱 블록 안의 세 백틱 줄 하나는 블록을 닫지 않는다
        valid = "- 리뷰어 원문: %s\n" % self.review
        quote = "````md\n```text\n### 이 PR 이 고침\n- %s: 예시\n````\n" % M.REVIEWER_DOWN
        self.write_all(review=valid + quote)
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.write_all(review=valid + quote + "- %s: 사용 한도\n" % M.REVIEWER_DOWN)   # 짝 — 블록 뒤의 보고는 소절 앞의 것으로 읽는다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any("사용 한도" in ln and "첫 소절 앞" in ln for ln in out.splitlines()), out)

    def test_four_backtick_quote_of_a_section_head(self):   # 블록 안의 `## 막힘` 은 절이 아니고, 블록 뒤의 절은 절이다
        text = self.result.read_text(encoding="utf-8")
        quote = "````md\n```bash\necho hi\n```\n## 막힘\n- 예시\n````\n"
        self.result.write_text(text.replace("## 막힘\n", quote + "## 막힘\n", 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.result.write_text(text.replace("## 막힘\n", "~~~\n## 막힘\n", 1), encoding="utf-8")   # 닫히지 않은 물결표 줄은 뒤를 가리지 않는다
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)

    LIST_BLOCK = "1. 단계\n\n    ```text\n    x\n   ```\n"   # 네 칸 들여 열고 세 칸에서 닫은 블록
    ONE_LINE = "```x``` 는 값이다\n```text\ny\n```\n"   # 줄 머리의 한 줄 인라인 코드와 보통 블록

    def test_odd_blocks_hide_no_later_section(self):
        """앞 절에 이런 블록이 있고 뒤 절에 보통 블록이 있어도 절과 키를 다 읽는다."""
        for after, block in (("## 통합 리뷰\n", self.LIST_BLOCK), ("## 통합 리뷰\n", self.ONE_LINE), ("## 리뷰 뒤 반영\n", self.LIST_BLOCK)):
            self.write_all()
            text = self.result.read_text(encoding="utf-8").replace("## 막힘\n", "```text\n예\n```\n\n## 막힘\n", 1)
            self.result.write_text(text.replace(after, block + after, 1), encoding="utf-8")   # 블록은 앞 절의 맨 끝에 온다
            rc, out, err = self.check()
            self.assertEqual(rc, 0, (after, block, out + err))

    def test_unclosed_list_fence_names_its_reason_with_a_later_block(self):   # 뒤 절의 블록과 짝지어 「절이 없다」 고 하지 않는다
        self.write_all(review="- 리뷰어 원문: %s\n  ```text\n- 다른 말\n" % self.review)
        text = self.result.read_text(encoding="utf-8")
        self.result.write_text(text.replace("## 막힘\n", "```text\n예\n```\n\n## 막힘\n", 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "펜스가 닫히지 않았다" in ln for ln in out.splitlines()), out)
        self.assertFalse(any(ln.startswith("- 결과 파일: ") for ln in out.splitlines()), out)

    def test_blocked_section_is_a_mismatch(self):
        text = self.result.read_text(encoding="utf-8")
        for body in ("- 막힌 곳: 테스트 명령을 모른다\n", "스위트가 멈췄다\n"):
            self.result.write_text(text.replace("## 막힘\n- 없음\n", "## 막힘\n" + body, 1), encoding="utf-8")
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (body, out + err))
            self.assertTrue(any(ln.startswith("- 막힘: ") and body.strip("- \n") in ln for ln in out.splitlines()), (body, out))
        for ok in ("", "- 없음\n", "없음\n"):   # 짝 — 비었거나 없음이면 받는다
            self.result.write_text(text.replace("## 막힘\n- 없음\n", "## 막힘\n" + ok, 1), encoding="utf-8")
            rc, out, err = self.check()
            self.assertEqual(rc, 0, (ok, out + err))

    def test_keys_inside_fences_are_skipped(self):
        text = self.result.read_text(encoding="utf-8")
        fenced = "## 리뷰 뒤 반영\n```text\n- 고친 것: 예시\n- 쓴 절: 예시\n```\n"
        self.result.write_text(text.replace("## 리뷰 뒤 반영\n", fenced, 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        nested = "## 리뷰 뒤 반영\n````md\n```text\n- 고친 것: 예시\n```\n- 쓴 절: 예시\n````\n"
        self.result.write_text(text.replace("## 리뷰 뒤 반영\n", nested, 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        # 짝 — 펜스 밖이면 겹친 키로 잡힌다
        self.result.write_text(text.replace("## 리뷰 뒤 반영\n", "## 리뷰 뒤 반영\n- 고친 것: 예시\n", 1), encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 결과 파일: ") and "고친 것" in ln for ln in out.splitlines()), out)

    STOP7 = "[spec-distill] 스위트 대조 — 스위트 대조 없음 — 이 레포에서 테스트를 찾지 못했다. 통합 리뷰만 한다"
    NOTE = "반려 사유 아님 — 사용자에게 따로 보인다"

    def write_stop7(self, out_head=None, **over):
        """rc 7 의 실제 출력 순서 — 전체 머리 줄 다음 줄에 정지 줄 — 와 그것을 그대로 적은 결과 파일."""
        head = out_head or self.suite_head()
        vals = dict(first=head, verdict="스위트 대조 없음", code="7")
        vals.update(over)
        self.write_all(**vals)
        self.suite.write_text("[spec-distill] fetch 알림\n%s\n%s\n" % (head, self.STOP7), encoding="utf-8")

    def test_no_tests_rc7_is_accepted_with_a_note(self):
        self.write_stop7()
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받음 — %s" % self.result)
        self.assertTrue(any("스위트 대조 없음" in ln and self.NOTE in ln for ln in lines[1:]), out)

    def test_no_tests_rc7_must_match_the_output(self):
        for label, over in (("종료 코드", {"code": "0"}), ("판정 줄", {"verdict": "판정: 새 실패 없음"}),
                            ("판정 줄 뒤에 말을 덧붙임", {"verdict": "스위트 대조 없음 — 아무 말이나"}),
                            ("첫 줄", {"first": self.suite_head().replace("feature", "feature ")}),
                            ("기준선", {"baseline": "x · y"}), ("새 실패", {"newfail": "x"})):
            self.write_stop7(**over)
            rc, out, err = self.check()
            self.assertEqual(rc, 1, (label, out + err))
            self.assertNotIn(self.NOTE, out)

    def test_no_tests_rc7_head_commits_are_still_compared(self):
        self.write_stop7(out_head=self.suite_head(tip8="deadbeef"), first=self.suite_head(tip8="deadbeef"))
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 스위트 대조: ") and "deadbeef" in ln for ln in out.splitlines()), out)

    def test_stop_line_alone_without_head_line_is_refused(self):
        # 양성 대조 — 실제 출력에는 정지 줄 앞에 전체 머리 줄이 있다. 정지 줄 하나뿐인 지어낸 모양은 받지 않는다.
        self.write_all(first=self.STOP7, verdict="스위트 대조 없음", code="7")
        self.suite.write_text(self.STOP7 + "\n", encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn(self.NOTE, out)

    def test_nul_in_reviewer_path_is_a_mismatch(self):
        bad = "%s/\x00/merge-prep-pr7-review-1.md" % self.report
        self.write_all(review="- 리뷰어 원문: %s\n" % bad)
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") for ln in out.splitlines()), out)

    def test_settled_runs_must_write_their_exit_code(self):
        self.write_all(code="1")   # 출력은 「새 실패 없음」 — 종료 코드 0 이어야 한다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 종료 코드: ") for ln in out.splitlines()), out)

    def test_team_marker_on_old_layout_roadmap_is_refused(self):
        self.write_all(body=M.NO_PR_BODY)   # 로드맵은 옛 형식이다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- PR 본문: ") and "옛 형식" in ln and M.NO_PR_BODY in ln for ln in out.splitlines()), out)
        self.assertEqual(self.gh_calls(), "")

    def test_section_list_on_team_layout_roadmap_is_refused(self):
        self.go_team()
        self.write_all()   # 결과 파일은 절 목록을 적었다
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- PR 본문: ") and "team" in ln for ln in out.splitlines()), out)
        self.assertEqual(self.gh_calls(), "")

    def test_layout_and_marker_agree_are_accepted(self):
        rc, out, err = self.check()   # 옛 형식 + 절 목록
        self.assertEqual(rc, 0, out + err)
        self.go_team()   # team + 표지
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)

    def test_unknown_layout_is_3(self):
        self.set_layout("weird")
        rc, out, err = self.check()
        self.assertEqual(rc, 3, out + err)

class CheckTargetArgs(CheckRepo):
    """`check` 도 대상 인자를 로드맵 형식에 맞춰 받는다 — 맞지 않으면 2 와 사유 한 줄이고 결과 파일 · 원격을 건드리지 않는다."""

    def refused(self, target, why):
        rc, out, err = self.check(target=target)
        self.assertEqual((rc, out), (2, ""), out + err)
        self.assertEqual(err, M.PREFIX + why + "\n")
        self.assertEqual(self.gh_calls(), "")

    def test_old_takes_pr_and_team_takes_job_and_plan(self):
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        old_calls = self.gh_calls()   # 옛 형식은 PR 본문 때문에 gh 를 부른다
        self.go_team()
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(out.startswith("머지 준비 결과 대조: 받음 — "), out)
        self.assertTrue(out.splitlines()[0].endswith("merge-prep-J1-plan2.md"), out)
        self.assertEqual(self.gh_calls(), old_calls)

    def test_old_refuses_job_and_plan(self):
        for target in (("--job", "J1", "--plan", "2"), ("--pr", "7", "--job", "J1"), ("--pr", "7", "--plan", "2"), ()):
            self.refused(target, OLD_ARGS_MSG)

    def test_team_refuses_pr(self):
        self.go_team()
        for target in (("--pr", "7"), ("--pr", "7", "--job", "J1", "--plan", "2"), ("--job", "J1"), ("--plan", "2"), ()):
            self.refused(target, TEAM_ARGS_MSG)

    def test_team_values_that_are_not_a_name_or_count_are_refused(self):
        self.go_team()
        self.refused(("--job", "J1", "--plan", "0"), "--plan 는 1 이상의 숫자여야 한다: '0'")
        self.refused(("--job", "J1", "--plan", "x"), "--plan 는 1 이상의 숫자여야 한다: 'x'")
        rc, out, err = self.check(target=("--job", "../x", "--plan", "2"))
        self.assertEqual((rc, out), (2, ""), out + err)
        self.assertTrue(err.startswith(M.PREFIX + "--job: "), err)

    def test_team_result_of_another_job_or_plan_is_not_the_one_asked_for(self):
        self.go_team()
        rc, out, err = self.check(target=("--job", "J1", "--plan", "3"))   # 그 계획의 결과 파일이 없다
        self.assertEqual(rc, 3, out + err)
        head = self.result.read_text(encoding="utf-8").replace("- PR: J1 계획 2", "- PR: J9 계획 2", 1)
        self.result.write_text(head, encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- PR: ") and "J9 계획 2" in ln and "J1 계획 2" in ln for ln in out.splitlines()), out)

    def test_team_reviewer_evidence_must_carry_the_job_and_plan(self):
        self.go_team()
        wrong = self.report / "merge-prep-pr7-review-1.md"
        wrong.write_text("리뷰어 원문\n", encoding="utf-8")
        self.write_all(review="- 리뷰어 원문: %s\n" % wrong)
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertTrue(any(ln.startswith("- 통합 리뷰: ") and "merge-prep-J1-plan2-review-<번호>.md" in ln for ln in out.splitlines()), out)


class CheckFetchTests(CheckRepo):
    """원격이 진짜 bare 로 남아 `check` 가 받아 온다 — team 형식(`gh` 를 부르지 않는다)."""
    GITHUB = False
    NOTE = "반려 사유 아님 — 사용자에게 따로 보인다"

    def setUp(self):
        super().setUp()
        self.go_team()

    def push_from_clone(self, branch):
        """원격의 branch 를 다른 복제본에서 한 커밋 앞으로 옮긴다."""
        c = self.t / ("c-" + branch.replace("/", "-"))
        subprocess.run(["git", "clone", "-q", "-b", branch, str(self.bare), str(c)], env=env(), check=True)
        (c / "more.txt").write_text(branch, encoding="utf-8")
        git(c, "add", "more.txt")
        git(c, "commit", "-qm", "more")
        git(c, "push", "-q", "origin", branch)

    def test_all_five_match_with_fetch(self):
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.gh_calls(), "")

    def test_ancestor_unread_by_an_old_git_is_none(self):
        # 옛 git(2.43)은 이력을 읽지 못해도 오류 글을 적고 1 로 끝난다 — 「조상이 아니다」 가 아니다
        ids = []
        for n in range(4):
            git(self.w, "commit", "-q", "--allow-empty", "-m", "og%d" % n)
            ids.append(self.rev("HEAD"))
        self.assertIs(M._ancestor(M.roadmap_status.Git(str(self.w)), ids[0], ids[3]), True)
        (self.w / ".git" / "objects" / ids[2][:2] / ids[2][2:]).unlink()
        old = self.t / "oldgit"
        old.mkdir()
        (old / "git").write_text('#!/bin/bash\n"%s" "$@"; rc=$?\n[ "$rc" = 128 ] && { echo "error: Could not read x" >&2; exit 1; }\n'
                                 'exit "$rc"\n' % shutil.which("git"), encoding="utf-8")
        (old / "git").chmod(0o755)
        with mock.patch.dict(os.environ, PATH="%s:%s" % (old, os.environ["PATH"])):
            reader = M.roadmap_status.Git(str(self.w))
            self.assertEqual(reader.run("merge-base", "--is-ancestor", ids[0], ids[3])[0], 1)
            self.assertIsNone(M._ancestor(reader, ids[0], ids[3]))

    def test_stale_branch_tip_is_refused(self):
        self.push_from_clone("feature/a1")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        lines = out.splitlines()
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 1개", out)
        self.assertTrue(lines[1].startswith("- 브랜치 끝: "), out)
        self.assertIn(self.tip[:8], lines[1])

    def test_moved_default_branch_is_refused(self):
        self.push_from_clone("main")
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        lines = out.splitlines()
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 1개", out)
        self.assertTrue(lines[1].startswith("- 기본 브랜치: "), out)
        self.assertIn("「다시 대조」 담당자를 보낸다", lines[1])
        self.assertLess(lines[1].index("먼저 판단"), lines[1].index("「다시 대조」"))   # 기준을 보고 나서 보낸다
        self.assertIn(self.base[:8], lines[1])

    def test_current_ends_says_how_to_set_the_default_branch(self):
        git(self.w, "remote", "set-head", "origin", "--delete")
        with self.assertRaises(M.L.Fail) as ctx:
            M.current_ends(self.w, "feature/a1", False)
        self.assertEqual(ctx.exception.rc, 3)
        self.assertIn("git remote set-head origin --auto", str(ctx.exception))
        rc, out, err = self.check()
        self.assertEqual((rc, out), (3, ""), err)
        self.assertIn("git remote set-head origin --auto", err)

    def test_current_ends_without_origin_says_to_add_it(self):
        git(self.w, "remote", "remove", "origin")
        with self.assertRaises(M.L.Fail) as ctx:
            M.current_ends(self.w, "feature/a1", False)
        self.assertEqual(ctx.exception.rc, 3)
        self.assertIn("git remote add origin", str(ctx.exception))

    def test_current_ends_reads_a_default_branch_not_named_main(self):
        git(self.w, "push", "-q", "origin", "origin/main:refs/heads/release/2")
        git(self.w, "fetch", "-q", "origin")
        git(self.w, "remote", "set-head", "origin", "release/2")
        git(self.bare, "symbolic-ref", "HEAD", "refs/heads/release/2")   # 원격의 기본 브랜치도 같다
        git(self.w, "branch", "origin/release/2", "origin/feature/a1")   # 원격 추적 ref 와 짧은 이름이 같은 로컬 브랜치
        self.push_from_clone("release/2")
        old = self.rev("refs/remotes/origin/release/2")
        tip, base = M.current_ends(self.w, "feature/a1", True)
        self.assertEqual(tip, self.tip)
        self.assertEqual(base, self.rev("refs/remotes/origin/release/2"))
        self.assertNotEqual(base, old)

    def test_default_branch_other_than_the_remotes_is_refused(self):   # 26-RC27
        git(self.w, "push", "-q", "origin", "origin/main:refs/heads/trunk")
        git(self.bare, "symbolic-ref", "HEAD", "refs/heads/trunk")
        for case in ("원격에 옛 이름이 남아 있다", "원격에서 옛 이름이 지워졌다"):
            with self.subTest(case):
                rc, out, err = self.check()
                self.assertEqual((rc, out), (3, ""), err)
                self.assertIn("trunk", err)
                self.assertIn("git remote set-head origin --auto", err)
            git(self.bare, "update-ref", "-d", "refs/heads/main")
        rc, out, err = self.check(fetch=False)   # 받아 오지 않을 때는 원격에 묻지 않는다
        self.assertEqual((rc, err), (0, ""), out)

    def test_unanswered_remote_head_is_told_and_goes_on(self):   # 26-RC27
        git(self.bare, "symbolic-ref", "HEAD", "refs/heads/none")   # 원격이 HEAD 를 대지 않는다
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("main", err)
        self.assertEqual(len(err.splitlines()), 1, err)
        git(self.bare, "symbolic-ref", "HEAD", "refs/heads/main")
        self.assertEqual(self.check()[2], "")   # 짝 — 견주었으면 알림이 없다

    def test_git_failure_is_3_not_a_verdict(self):
        git(self.w, "remote", "set-url", "origin", str(self.t / "nowhere.git"))
        rc, out, err = self.check()
        self.assertEqual(rc, 3, out + err)
        self.assertNotIn("받지 않음", out)

    def test_real_merge_check_rc7_output_is_accepted(self):
        """시스템 경계 가짜가 아니라 실제 `merge_check.py run` — 테스트 없는 레포라 종료 코드 7 이고 출력 순서도 실제다."""
        p = subprocess.run([sys.executable, str(SCRIPTS / "merge_check.py"), "run", "--roadmap", RM, "--branch", "feature/a1",
                            "--root", str(self.w)], env=env(), capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 7, p.stdout + p.stderr)
        head = next(ln for ln in p.stdout.splitlines() if ln.startswith(M.SUITE_HEAD_START))
        self.write_all(first=head, verdict="스위트 대조 없음", code="7", body=M.NO_PR_BODY)
        self.suite.write_text(p.stdout, encoding="utf-8")
        rc, out, err = self.check()
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(any("스위트 대조 없음" in ln and self.NOTE in ln for ln in out.splitlines()[1:]), out)


class StackRepo(CheckRepo):
    """기본 브랜치 위에 a1 과 b1 을 차례로 합친 묶음 — mid 는 a1 까지, top 은 b1 까지. 출력 파일은 top 에서 한 번 돌린 것이다."""
    GITHUB = False

    def setUp(self):
        super().setUp()
        self.set_layout("team")
        self.STEM, self.HEAD, self.TARGET = "J1-plan2", "J1 계획 2", ("--job", "J1", "--plan", "2")
        self.a1 = self.tip
        self.b1 = self.new_branch("feature/b1", "b1.txt")
        self.mid, self.top = self.stack(self.a1, self.b1)
        self.head_line = self.head_of("feature/b1", self.b1, self.top)
        self.write_all()

    def new_branch(self, name, path, start="origin/main"):
        """새 worktree 에서 한 커밋짜리 브랜치를 올리고 그 끝을 낸다."""
        d = self.t / name.replace("/", "-")
        git(self.w, "worktree", "add", "-q", "-b", name, str(d), start)
        self.commit(d, path, name)
        return self.rev("origin/" + name)

    def commit(self, d, path, branch):
        (d / path).write_text(path + "\n", encoding="utf-8")
        git(d, "add", "-A", "--", path)
        git(d, "commit", "-qm", path)
        git(d, "push", "-q", "origin", "HEAD:refs/heads/" + branch)

    def stack(self, *tips):
        """지금 기본 브랜치 끝에 tips 를 차례로 합치고 단계마다의 커밋을 낸다."""
        d = self.t / ("stack-%s" % tips[0][:8])
        git(self.w, "worktree", "add", "-q", "--detach", str(d), "origin/main")
        out = []
        for tip in tips:
            git(d, "merge", "-q", "--no-ff", "--no-edit", tip)
            out.append(subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(d), env=env(), check=True,
                                      capture_output=True, encoding="utf-8").stdout.strip())
        git(self.w, "worktree", "remove", "--force", str(d))
        return out

    def head_of(self, branch, tip, top, base=None):
        return ("[spec-distill] 스위트 대조 — %s(%s) 를 기본 브랜치 main(%s) 에 합친 사본(%s)%s"
                % (branch, tip[:8], (base or self.base)[:8], top[:8], merge_check.HEAD_TAILS["skipped"]))

    def suite_head(self, tip8=None, base8=None):
        return getattr(self, "head_line", None) or super().suite_head(tip8, base8)

    def write_all(self, **over):
        super().write_all(**dict({"body": M.NO_PR_BODY}, **over))

    def merge_to_main(self, tip):
        """남이 GitHub 에서 머지한 것처럼 원격 main 에 tip 을 합치고 새 끝을 낸다."""
        d = self.t / ("land-%s" % tip[:8])
        git(self.w, "worktree", "add", "-q", "--detach", str(d), "origin/main")
        git(d, "merge", "-q", "--no-ff", "--no-edit", tip)
        git(d, "push", "-q", "origin", "HEAD:refs/heads/main")
        git(self.w, "worktree", "remove", "--force", str(d))
        git(self.w, "fetch", "-q", "origin")
        return self.rev("origin/main")


class CheckTestedTests(StackRepo):
    """여러 PR 을 합쳐 한 번 돌린 전체 테스트 — `--tested <이 PR 까지 합친 커밋>`."""

    def run_tested(self, commit, *extra):
        rc, out, err = self.check("--tested", commit, *extra)
        self.assertEqual(err, "")
        return rc, out.splitlines()

    def differing(self, lines):
        got = [ln for ln in lines if ln.startswith("시험한 커밋과 지금 브랜치 끝에서 다른 파일")]
        self.assertEqual(len(got), 1, lines)
        return got[0]

    def refused_once(self, commit, *words):
        rc, lines = self.run_tested(commit)
        self.assertEqual(rc, 1, lines)
        self.assertTrue(lines[0].endswith("어긋남 1개"), lines)
        for w in words:
            self.assertIn(w, lines[1])

    def test_one_output_is_accepted_for_a_lower_pr(self):
        rc, lines = self.run_tested(self.mid)
        self.assertEqual(rc, 0, lines)
        self.assertTrue(self.differing(lines).endswith(": 없음"), lines)

    def test_without_tested_it_is_still_refused(self):
        rc, out, err = self.check()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("시험한 커밋과", out)

    def test_top_commit_itself_is_accepted_for_the_last_pr(self):
        self.tip = self.b1
        self.write_all()
        rc, lines = self.run_tested(self.top, "--branch", "feature/b1")
        self.assertEqual(rc, 0, lines)
        self.assertIn("a1.txt", self.differing(lines))   # 앞 PR 이 아직 머지되지 않았다 — 막지 않고 보인다

    def test_output_of_another_stack_is_refused(self):
        c1 = self.new_branch("feature/c1", "c1.txt")
        other = self.stack(c1)[0]
        self.head_line = self.head_of("feature/c1", c1, other)
        self.write_all()
        self.refused_once(self.mid, other[:8], self.mid[:8])

    def test_tip_or_base_outside_the_tested_commit_is_refused(self):
        self.tip = self.b1   # mid 에는 b1 이 없다
        self.write_all()
        rc, lines = self.run_tested(self.mid, "--branch", "feature/b1")
        self.assertEqual(rc, 1, lines)
        self.assertTrue(any(self.b1[:8] in ln and "들어 있지 않다" in ln for ln in lines[1:]), lines)
        self.tip = self.a1
        moved = self.merge_to_main(self.new_branch("feature/c1", "c1.txt"))
        self.base = moved
        self.head_line = self.head_of("feature/b1", self.b1, self.top, moved)
        self.write_all()
        self.refused_once(self.mid, moved[:8], "들어 있지 않다")

    def test_missing_stack_commit_is_not_called_absent(self):
        self.head_line = self.head_of("feature/b1", self.b1, "1234567890")
        self.write_all()
        self.refused_once(self.mid, "12345678", "확인하지 못했다")
        self.head_line = self.head_of("feature/b1", self.b1, self.top)
        self.write_all()
        self.refused_once("1234567890" * 4, "확인하지 못했다")
        self.assertIn("확인하지 못했다", self.differing(self.run_tested("1234567890" * 4)[1]))   # 견주지 못한 것을 없음이라고 하지 않는다

    def test_head_line_base_must_match_the_result(self):
        self.head_line = self.head_of("feature/b1", self.b1, self.top, "deadbeef")
        self.write_all()
        self.refused_once(self.mid, "deadbeef")

    def test_new_failure_is_still_refused(self):
        self.write_all(verdict="판정: 새 실패 1개", code="1", newfail="a")
        self.suite.write_text("%s\n판정: 새 실패 1개\n" % self.head_line, encoding="utf-8")
        self.refused_once(self.mid, "새 실패가 남았다")

    def test_two_runs_in_one_output_are_refused(self):
        self.suite.write_text("%s\n판정: 새 실패 1개\n%s" % (self.head_line, self.suite_text), encoding="utf-8")
        self.refused_once(self.mid, "머리 줄이 2개")

    def test_one_output_has_one_verdict(self):
        no_suite = "[spec-distill] 스위트 대조 — %s: 돌릴 테스트가 없다" % M.NO_SUITE
        for ends in (("판정: 새 실패 1개 — 고친다", self.verdict), ("판정: 새 실패 1개 — 고친다", no_suite), ("판정:",)):
            self.suite.write_text("\n".join((self.head_line,) + ends) + "\n", encoding="utf-8")
            rc, lines = self.run_tested(self.mid)
            self.assertEqual(rc, 1, (ends, lines))

    def test_the_last_pr_is_not_accepted_as_tested_alone(self):
        """맨 뒤 PR 은 머리 줄의 브랜치 끝이 자기 것이다 — 합쳐 둔 커밋을 시험했다는 줄로 가른다."""
        self.tip = self.b1
        self.write_all()
        text = self.suite_text.replace(self.head_line, "%s\n%s%s" % (self.head_line, M.TESTED_MARK, self.top))
        self.suite.write_text(text, encoding="utf-8")
        rc, out, err = self.check("--branch", "feature/b1")
        self.assertEqual(rc, 1, out + err)
        self.assertIn("--tested", out)
        rc, lines = self.run_tested(self.top, "--branch", "feature/b1")
        self.assertEqual(rc, 0, lines)

    def test_a_tag_object_is_not_a_commit(self):
        git(self.w, "tag", "-a", "-m", "t", "t1", self.mid)
        self.refused_once(self.rev("t1"), "커밋이 아니")
        git(self.w, "tag", "-a", "-m", "t", "t2", self.a1)
        self.tip = self.rev("t2")
        self.write_all()
        rc, lines = self.run_tested(self.mid, "--judged-base", self.base)
        self.assertEqual(rc, 1, lines)
        self.assertTrue(any(self.tip[:8] in ln and "커밋이 아니" in ln for ln in lines), lines)

    def test_a_verdict_before_the_head_line_is_another_run(self):
        self.suite.write_text("%s\n%s\n" % (self.verdict, self.head_line), encoding="utf-8")
        self.refused_once(self.mid, "머리 줄보다 앞")

    def test_the_marked_commit_must_match_the_head_line(self):
        mark = M.TESTED_MARK + "%s — x"
        for marks in ((self.mid,), (self.top, self.mid)):   # 머리 줄은 top 을 시험했다고 한다
            text = "\n".join([self.head_line] + [mark % c for c in marks] + [self.verdict]) + "\n"
            self.suite.write_text(text, encoding="utf-8")
            self.refused_once(self.mid, "시험한 커밋")

    def test_units_without_names_are_not_a_refusal(self):
        verdict = M.VERDICT_UNSETTLED
        self.write_all(verdict=verdict, code="4")
        self.suite.write_text("%s\n- 이름 대조 불가: a\n%s\n" % (self.head_line, verdict), encoding="utf-8")
        rc, lines = self.run_tested(self.mid)
        self.assertEqual(rc, 0, lines)
        self.assertTrue(any("종료 코드 4" in ln for ln in lines), lines)

    def shallow(self, commit):
        (self.w / ".git" / "shallow").write_text(commit + "\n", encoding="utf-8")   # 그 커밋에서 이력이 잘린 클론

    def test_cut_history_is_not_called_absent(self):
        self.shallow(self.mid)
        rc, lines = self.run_tested(self.mid)
        self.assertEqual(rc, 1, lines)
        for sha in (self.a1, self.base):
            self.assertTrue(any(sha[:8] in ln and "확인하지 못했다" in ln for ln in lines[1:]), lines)
        self.assertFalse(any("들어 있지 않다" in ln for ln in lines), lines)

    def test_a_tip_that_may_be_in_the_base_is_shown(self):
        self.shallow(self.base)   # 시험한 커밋까지는 보이고, 끝이 기본 브랜치에 이미 있었는지는 알 수 없다
        rc, lines = self.run_tested(self.mid)
        self.assertEqual(rc, 0, lines)
        self.assertTrue(any(ln.startswith("브랜치 끝") and "확인하지 못했다" in ln for ln in lines), lines)

    def test_a_branch_behind_the_base_must_merge_it_first(self):
        now = self.merge_to_main(self.new_branch("feature/c1", "c1.txt"))
        self.base = now
        mid = self.stack(self.a1)[0]
        self.head_line = self.head_of("feature/a1", self.a1, mid, now)
        self.write_all()
        rc, lines = self.run_tested(mid, "--judged-base", now)
        self.assertEqual((rc, lines[0][-1:]), (1, "개"), lines)
        self.assertIn("아직 합치지 않았다", lines[1])
        git(self.w, "merge", "-q", "--no-edit", "origin/main")
        git(self.w, "push", "-q", "origin", "feature/a1")
        rc, lines = self.run_tested(mid, "--judged-base", now)
        self.assertEqual(rc, 0, lines)

    def test_a_tag_named_like_the_commit_does_not_stand_in(self):
        c1 = self.new_branch("feature/c1", "c1.txt")
        other = self.stack(c1)[0]   # 이 PR 이 들지 않은 묶음
        self.head_line = self.head_of("feature/c1", c1, other)
        self.write_all()
        git(self.w, "tag", other[:8], self.top)
        self.refused_once(self.mid, other[:8], "들어 있지 않다")

    def test_a_tip_that_is_already_in_the_base_is_refused(self):
        c1 = self.new_branch("feature/c1", "c1.txt")
        other = self.stack(c1)[0]
        self.head_line = self.head_of("feature/c1", c1, other)
        self.tip = self.base   # 담당자가 브랜치 끝을 잘못 적었다
        self.write_all()
        rc, lines = self.run_tested(other, "--judged-base", self.base)
        self.assertEqual(rc, 1, lines)
        self.assertIn("이미 들어 있다", lines[1])

    def test_a_commit_added_after_the_test_is_shown(self):
        self.commit(self.w, "late.txt", "feature/a1")
        rc, lines = self.run_tested(self.mid)
        self.assertEqual(rc, 1, lines)   # 판단 없이는 움직인 끝을 받지 않는다
        self.assertIn("late.txt", self.differing(lines))
        rc, lines = self.run_tested(self.mid, "--judged-base", self.base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("late.txt", self.differing(lines))

    def test_after_the_front_pr_is_merged(self):
        now = self.merge_to_main(self.a1)
        d = self.t / "feature-b1"
        git(d, "merge", "-q", "--no-edit", "origin/main")
        git(d, "push", "-q", "origin", "feature/b1")
        self.tip = self.b1
        self.write_all()
        rc, lines = self.run_tested(self.top, "--branch", "feature/b1", "--judged-base", now)
        self.assertEqual(rc, 0, lines)
        self.assertTrue(self.differing(lines).endswith(": 없음"), lines)

    def test_tested_must_be_a_full_commit(self):
        for value in ("", self.mid[:8], "feature/a1", "--all"):
            rc, out, err = self.check("--tested=" + value)
            self.assertEqual((rc, out), (2, ""), (value, err))
            self.assertIn("40자", err, value)


class FillTestedTests(StackRepo):
    """묶음 시험을 쓰는 PR 의 보내는 글 — `--tested` · `--tested-output`."""
    NOT_AGAIN = "`merge_check.py` 를 돌리지 않는다"

    def setUp(self):
        super().setUp()
        self.relay = self.report.parent.parent / "relay" / "A1"
        self.output = self.t / "bundle.txt"
        self.output.write_text(self.suite_text, encoding="utf-8")
        self.suite.unlink()

    def fill(self, *extra, branch="feature/a1", target=None):
        args = ["--root", str(self.w), "fill", "--roadmap", RM, "--epic", "A1", "--branch", branch,
                *(target or self.TARGET), "--worktree", "/w/a1", *extra]
        p = subprocess.run([sys.executable, str(SCRIPT), *args], env=env(HC_TERMINAL_ID="t9"), capture_output=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def sent(self, *extra, **kv):
        rc, out, err = self.fill(*extra, **kv)
        self.assertEqual(rc, 0, out + err)
        return Path(out.splitlines()[0][len(FIRST_LINE):]).read_text(encoding="utf-8")

    def refused(self, rc_want, *extra):
        rc, out, err = self.fill(*extra)
        self.assertEqual((rc, out), (rc_want, ""), err)
        self.assertFalse(self.relay.exists() and list(self.relay.iterdir()), err)
        self.assertFalse(self.suite.exists(), err)
        return err

    def test_tested_goes_into_the_suite_command(self):
        text = self.sent("--tested", self.mid)
        first = text.split("merge_check.py run", 1)[1].split("`", 1)[0]
        again = text.split("`… --keep-merged", 1)[1].split("`", 1)[0]   # 6 의 답을 받아 다시 돌리는 명령
        for command in (first, again):
            self.assertEqual(command.count(" --tested " + self.mid), 1, command)
        self.assertEqual(text.count(" --tested " + self.mid), 2)
        self.assertNotIn(self.NOT_AGAIN, text)

    def test_output_is_copied_and_the_run_is_replaced(self):
        text = self.sent("--tested", self.mid, "--tested-output", str(self.output))
        self.assertEqual(self.suite.read_bytes(), self.output.read_bytes())
        self.assertIn(self.NOT_AGAIN, text)
        for want in (self.a1, self.base, "git worktree add --detach <새 폴더> " + self.mid):
            self.assertIn(want, text)

    def test_without_the_arguments_nothing_is_said(self):
        text = self.sent()
        self.assertNotIn("--tested", text)
        self.assertNotIn(self.NOT_AGAIN, text)

    def test_unreadable_output_writes_nothing(self):
        empty, headless = self.t / "empty.txt", self.t / "headless.txt"
        empty.write_text("", encoding="utf-8")
        headless.write_text("판정: 새 실패 없음\n", encoding="utf-8")
        cut, stopped, mixed = self.t / "cut.txt", self.t / "stopped.txt", self.t / "mixed.txt"
        cut.write_text(self.head_line + "\n", encoding="utf-8")   # 도는 중이거나 끊겼다
        stopped.write_text(self.head_line + "\n[spec-distill] 스위트 대조 — 테스트 명령을 실행하지 못했다(rc 127): x\n", encoding="utf-8")
        mixed.write_text(self.head_line + "\n판정: 새 실패 1개\n" + self.suite_text, encoding="utf-8")   # 두 번 돌린 출력
        half, twice, lost = self.t / "half.txt", self.t / "twice.txt", self.t / "lost.txt"
        half.write_text(self.head_line + "\n판정:", encoding="utf-8")
        twice.write_text(self.head_line + "\n판정: 새 실패 1개 — 고친다\n" + self.verdict + "\n", encoding="utf-8")
        lost.write_text(self.head_of("feature/b1", self.b1, self.top, "deadbeef") + "\n" + self.verdict + "\n", encoding="utf-8")
        early, other = self.t / "early.txt", self.t / "other.txt"
        early.write_text(self.verdict + "\n" + self.head_line + "\n", encoding="utf-8")   # 앞 실행의 판정 뒤에 새 실행의 머리 줄만 있다
        other.write_text("%s\n%s%s — x\n%s\n" % (self.head_line, M.TESTED_MARK, self.mid, self.verdict), encoding="utf-8")
        for path in (self.t / "none.txt", empty, headless, cut, stopped, mixed, half, twice, lost, early, other):
            self.assertIn(str(path), self.refused(3, "--tested", self.mid, "--tested-output", str(path)))

    def test_output_that_cannot_be_copied_sends_nothing(self):
        self.suite.mkdir()
        rc, out, err = self.fill("--tested", self.mid, "--tested-output", str(self.output))
        self.assertEqual((rc, out), (3, ""), err)
        self.assertFalse(self.relay.exists() and list(self.relay.iterdir()), err)

    def test_a_run_without_tests_is_finished(self):
        self.output.write_text("%s\n[spec-distill] 스위트 대조 — %s: 돌릴 테스트가 없다\n" % (self.head_line, M.NO_SUITE), encoding="utf-8")
        self.assertIn(self.NOT_AGAIN, self.sent("--tested", self.mid, "--tested-output", str(self.output)))

    def test_units_without_names_are_finished(self):
        self.output.write_text("%s\n%s\n" % (self.head_line, M.VERDICT_UNSETTLED), encoding="utf-8")
        self.assertIn(self.NOT_AGAIN, self.sent("--tested", self.mid, "--tested-output", str(self.output)))

    def test_a_shallow_clone_is_told(self):
        """이력이 잘려 이 PR 이 기본 브랜치에 이미 들었는지 알 수 없다 — 막지 않고 알린다."""
        (self.w / ".git" / "shallow").write_text(self.base + "\n", encoding="utf-8")
        rc, out, err = self.fill("--tested", self.mid, "--tested-output", str(self.output))
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(any(ln.startswith("알림:") and "이미 들어 있는지 확인하지 못했다" in ln for ln in out.splitlines()), out)

    def test_a_branch_outside_the_fetch_setting_is_read_from_the_remote(self):
        """기본 브랜치도 이 브랜치도 받지 않는 클론 — 받아 둔 옛 끝을 지금 끝으로 읽지 않는다."""
        git(self.w, "config", "remote.origin.fetch", "+refs/heads/x/*:refs/remotes/origin/x/*")
        self.test_a_branch_pushed_from_another_clone_writes_nothing()

    def test_a_branch_pushed_from_another_clone_writes_nothing(self):
        other = self.t / "other"
        subprocess.run(["git", "clone", "-q", "-b", "feature/a1", str(self.bare), str(other)], env=env(), check=True)
        self.commit(other, "late.txt", "feature/a1")
        self.assertIn("들어 있지 않다", self.refused(1, "--tested", self.mid, "--tested-output", str(self.output)))

    def test_seen_failures_are_compared_by_hand(self):
        """묶음 시험은 `--result` 없이 돈다 — 구현 담당자가 본 실패를 견줄 파일과 자리를 글이 알린다."""
        d = self.t / "settings"
        git(self.w, "worktree", "add", "-q", "--detach", str(d), "origin/main")
        (d / ".devbrew.md").write_text("---\nroadmaps_dir: docs/r/\n---\n", encoding="utf-8")
        git(d, "add", "-A")
        git(d, "commit", "-qm", "settings")
        git(d, "push", "-q", "origin", "HEAD:refs/heads/main")
        self.base = self.rev("origin/main")
        res = "docs/r/rm/jobs/J1/results/implement-plan-2-1.md"
        (self.w / res).parent.mkdir(parents=True)
        self.commit(self.w, res, "feature/a1")
        self.a1 = self.rev("origin/feature/a1")
        self.mid = self.stack(self.a1)[0]
        self.output.write_text(self.head_of("feature/a1", self.a1, self.mid) + "\n판정: 새 실패 없음\n", encoding="utf-8")
        text = self.sent("--tested", self.mid, "--tested-output", str(self.output))
        note = next(ln for ln in text.split("\n") if self.NOT_AGAIN in ln)
        for want in (res, "`본 실패:`", "`## 리더가 할 것`", "「없음」"):
            self.assertIn(want, note)
        self.assertNotIn("`본 실패:`", self.sent("--tested", self.mid))   # 담당자가 직접 돌리면 `--result` 가 견준다
        late = res.replace("-1.md", "-2.md")   # 올리지 않은 결과 파일 — 담당자는 읽을 수 없다
        (self.w / late).write_text("x\n", encoding="utf-8")
        git(self.w, "add", late)
        git(self.w, "commit", "-qm", "late")
        rc, out, err = self.fill("--tested", self.mid, "--tested-output", str(self.output))
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(any(ln.startswith("알림:") and late in ln for ln in out.splitlines()), out)
        self.assertNotIn(late, Path(out.splitlines()[0][len(FIRST_LINE):]).read_text(encoding="utf-8").split("merge_check.py run", 1)[0])

    def test_output_that_does_not_cover_the_pr_writes_nothing(self):
        c1 = self.new_branch("feature/c1", "c1.txt")
        other = self.stack(c1)[0]
        self.output.write_text(self.head_of("feature/c1", c1, other) + "\n판정: 새 실패 없음\n", encoding="utf-8")
        self.assertIn(other[:8], self.refused(1, "--tested", self.mid, "--tested-output", str(self.output)))

    def test_a_branch_that_moved_after_the_test_writes_nothing(self):
        self.commit(self.w, "late.txt", "feature/a1")
        self.assertIn("들어 있지 않다", self.refused(1, "--tested", self.mid, "--tested-output", str(self.output)))

    def test_wrong_combinations_are_usage_errors(self):
        for extra in (("--tested-output", str(self.output)), ("--tested", self.mid, "--mode", "recheck"), ("--tested", self.mid[:8])):
            self.assertIn("--tested", self.refused(2, *extra), extra)

    def test_both_texts_say_what_to_do_after_a_fix(self):
        for extra in ((), ("--tested-output", str(self.output))):
            self.assertEqual(self.sent("--tested", self.mid, *extra).count(M.AFTER_FIX_NOTE % self.mid), 1, extra)

    def test_a_failed_bundle_leaves_only_the_new_failure_after_the_fix(self):
        """지시서의 차례 그대로 — 실패한 묶음의 출력으로 보내고, 고침을 올린 뒤, 묶음의 커밋과 `--judged-base` 로 받는다."""
        self.output.write_text("%s\n- 이 브랜치에만 있는 실패 1개: x\n판정: 새 실패 1개\n" % self.head_line, encoding="utf-8")
        self.sent("--tested", self.mid, "--tested-output", str(self.output))
        copied = self.suite.read_text(encoding="utf-8")
        self.commit(self.w, "a1.txt.fix", "feature/a1")
        self.write_all(verdict="판정: 새 실패 1개", code="1", newfail="x")
        self.suite.write_text(copied, encoding="utf-8")
        rc, out, err = self.check("--tested", self.mid, "--judged-base", self.base)
        lines = out.splitlines()
        self.assertEqual((rc, lines[0]), (1, "머지 준비 결과 대조: 받지 않음 — 어긋남 1개"), out + err)
        self.assertIn("새 실패가 남았다", lines[1])
        self.assertTrue(any("a1.txt.fix" in ln for ln in lines[2:]), lines)

    def test_two_prs_share_one_run(self):
        """진짜 `merge_check.py run --tested` 를 한 번만 돌리고, 묶음 속 두 PR 이 모두 그 결과로 받아진다."""
        p = subprocess.run([sys.executable, str(SCRIPTS / "merge_check.py"), "run", "--roadmap", RM, "--branch", "feature/b1", "--root", str(self.w),
                            "--tested", self.top, "--test-command", "test -f a1.txt && test -f b1.txt"],
                           env=env(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES="1000000000000000"), capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.output.write_text(p.stdout, encoding="utf-8")
        head = next(ln for ln in p.stdout.splitlines() if ln.startswith(M.SUITE_HEAD_START))
        for branch, job, tip, commit in (("feature/a1", "J1", self.a1, self.mid), ("feature/b1", "J2", self.b1, self.top)):
            target = ("--job", job, "--plan", "2")
            self.sent("--tested", commit, "--tested-output", str(self.output), branch=branch, target=target)
            self.STEM, self.HEAD, self.tip, self.head_line = "%s-plan2" % job, "%s 계획 2" % job, tip, head
            copied = self.report / ("merge-prep-%s-suite.txt" % self.STEM)
            kept = copied.read_text(encoding="utf-8")
            self.write_all()   # 담당자 몫 — 결과 파일과 리뷰어 원문
            copied.write_text(kept, encoding="utf-8")   # 견줄 것은 옮겨진 진짜 출력이다
            rc, out, err = self.check("--tested", commit, "--branch", branch, target=target)
            self.assertEqual(rc, 0, out + err)
        rc, out, err = self.check("--branch", "feature/b1", target=target)   # 맨 뒤 PR — 진짜 출력의 표시로 가른다
        self.assertEqual(rc, 1, out + err)


class CheckJudgedBaseTests(CheckRepo):
    """리더가 건너뛰기로 판단했을 때 — `--judged-base <판단에 쓴 기본 브랜치 커밋>`."""
    GITHUB = False

    def setUp(self):
        super().setUp()
        self.go_team()
        self.other = self.t / "other"
        subprocess.run(["git", "clone", "-q", str(self.bare), str(self.other)], env=env(), check=True)

    def move_main(self, name="more.txt", text="main\n"):
        """다른 복제본에서 기본 브랜치를 한 커밋 옮기고 그 커밋을 낸다."""
        (self.other / name).write_text(text, encoding="utf-8")
        git(self.other, "add", name)
        git(self.other, "commit", "-qm", "more")
        git(self.other, "push", "-q", "origin", "main")
        git(self.w, "fetch", "-q", "origin")
        return self.rev("origin/main")

    def merge_main(self):
        git(self.w, "merge", "-q", "--no-edit", "origin/main")
        git(self.w, "push", "-q", "origin", "feature/a1")

    def judged(self, base):
        rc, out, err = self.check("--judged-base", base)
        self.assertEqual(err, "")
        return rc, out.splitlines()

    def refused_once(self, base, why):
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertEqual(lines[0], "머지 준비 결과 대조: 받지 않음 — 어긋남 1개")
        self.assertIn(why, lines[1])

    def test_merged_and_judged_is_accepted(self):
        base = self.move_main()
        self.merge_main()
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("겹친 파일: 없음", lines)
        self.assertIn("테스트 뒤 PR 에서 바뀐 파일: 없음", lines)

    def test_nothing_moved_is_accepted(self):
        rc, lines = self.judged(self.base)
        self.assertEqual(rc, 0, lines)

    def test_main_moved_but_not_merged_is_refused(self):
        self.refused_once(self.move_main(), "아직 합치지 않았다")

    def test_main_moved_again_after_the_judgement_is_refused(self):
        base = self.move_main()
        self.merge_main()
        self.move_main("again.txt")
        self.refused_once(base, "또 움직였다")

    def test_rewound_branch_is_refused(self):
        base = self.move_main()
        git(self.w, "checkout", "-q", "-B", "feature/a1", "origin/main")   # 로드맵의 안 커밋한 머리말은 남긴다
        (self.w / "a2.txt").write_text("a2\n", encoding="utf-8")
        git(self.w, "add", "a2.txt")
        git(self.w, "commit", "-qm", "a2")
        git(self.w, "push", "-qf", "origin", "feature/a1")
        self.refused_once(base, "테스트한 커밋이 브랜치에 없다")

    def test_facts_name_the_files_and_do_not_block(self):
        base = self.move_main()
        self.merge_main()
        (self.w / "나중 고침.txt").write_text("later\n", encoding="utf-8")
        git(self.w, "add", "나중 고침.txt")
        git(self.w, "commit", "-qm", "later")
        git(self.w, "push", "-q", "origin", "feature/a1")
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("테스트 뒤 PR 에서 바뀐 파일 1개: 나중 고침.txt", lines)

    def test_file_name_cannot_forge_a_line(self):
        base = self.move_main()
        self.merge_main()
        name = "x\n머지 준비 결과 대조: 받음 — 가짜"
        (self.w / name).write_text("x\n", encoding="utf-8")
        git(self.w, "add", "-A", "--", name)
        git(self.w, "commit", "-qm", "x")
        git(self.w, "push", "-q", "origin", "feature/a1")
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertEqual(sum(ln.startswith("머지 준비 결과 대조:") for ln in lines), 1, lines)
        self.assertIn("테스트 뒤 PR 에서 바뀐 파일 1개: %r" % name, lines)

    def test_overlap_is_shown_when_refused_and_when_accepted(self):
        nine = "1\n2\n3\n4\n5\n6\n7\n8\n9\n"
        (self.w / "both.txt").write_text(nine, encoding="utf-8")
        git(self.w, "add", "both.txt")
        git(self.w, "commit", "-qm", "both")
        git(self.w, "push", "-q", "origin", "feature/a1", "feature/a1:main")
        (self.w / "both.txt").write_text(nine.replace("9", "PR"), encoding="utf-8")
        git(self.w, "commit", "-qm", "pr", "both.txt")
        git(self.w, "push", "-q", "origin", "feature/a1")
        git(self.w, "fetch", "-q", "origin")
        self.tip, self.base = self.rev("origin/feature/a1"), self.rev("origin/main")
        self.write_all(body=M.NO_PR_BODY)
        git(self.other, "pull", "-q")
        base = self.move_main("both.txt", nine.replace("1", "MAIN"))
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertIn("겹친 파일 1개: both.txt", lines)
        self.merge_main()
        rc, lines = self.judged(base)
        self.assertEqual(rc, 0, lines)
        self.assertIn("겹친 파일 1개: both.txt", lines)

    def test_other_mismatches_are_still_refused(self):
        base = self.move_main()
        self.merge_main()
        self.write_all(body=M.NO_PR_BODY, review="- %s: 사용 한도\n" % M.REVIEWER_DOWN)
        self.refused_once(base, "- 통합 리뷰: ")
        self.write_all(body=M.NO_PR_BODY)
        text = self.result.read_text(encoding="utf-8")
        self.result.write_text(text.replace("## 막힘\n- 없음", "## 막힘\n- 충돌"), encoding="utf-8")
        self.refused_once(base, "- 막힘: ")
        self.write_all(body=M.NO_PR_BODY, verdict="판정: 새 실패 1개", code="1", newfail="a")
        self.suite.write_text("%s\n판정: 새 실패 1개\n" % self.suite_head(), encoding="utf-8")
        self.refused_once(base, "새 실패가 남았다")

    def test_unreadable_commit_is_not_called_none(self):
        base = self.move_main()
        self.merge_main()
        self.tip = self.base = "1234567890" * 4
        self.write_all(body=M.NO_PR_BODY)
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertTrue(any(ln.startswith("- 결과 파일의 브랜치 끝: ") and "확인하지 못했다" in ln for ln in lines), lines)
        for name in ("겹친 파일", "테스트 뒤 PR 에서 바뀐 파일"):
            self.assertTrue(any(ln.startswith(name + ": 확인하지 못했다") for ln in lines), lines)

    def test_unreadable_tested_base_alone_is_refused(self):
        base = self.move_main()
        self.merge_main()
        self.base = "1234567890" * 4
        self.write_all(body=M.NO_PR_BODY)
        self.refused_once(base, "- 결과 파일의 기본 브랜치: ")
        self.assertIn("확인하지 못했다", self.judged(base)[1][1])

    def test_cut_history_is_not_called_unmerged(self):
        base = self.move_main()
        self.merge_main()
        (self.w / ".git" / "shallow").write_text(self.rev("origin/feature/a1") + "\n", encoding="utf-8")   # 이력이 잘린 클론
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertFalse(any("아직 합치지 않았다" in ln or "브랜치에 없다" in ln for ln in lines), lines)
        self.assertTrue(any("확인하지 못했다" in ln for ln in lines[1:]), lines)

    def test_judged_base_must_be_a_full_commit(self):
        for value in ("", self.base[:8], "origin/main", "--all"):
            rc, out, err = self.check("--judged-base=" + value)
            self.assertEqual((rc, out), (2, ""), (value, err))
            self.assertIn("40자", err, value)   # 모르는 인자의 2 가 아니라 값을 본 2 다

    def test_result_file_text_never_reaches_git_as_an_option(self):
        base = self.move_main()
        self.merge_main()
        out = self.t / "written-by-git"
        self.tip, self.base = "HEAD", "--output=%s" % out
        self.write_all(body=M.NO_PR_BODY)
        rc, lines = self.judged(base)
        self.assertEqual(rc, 1, lines)
        self.assertFalse(out.exists())
        self.assertTrue(any(ln.startswith("- 결과 파일의 브랜치 끝: ") for ln in lines), lines)
        for name in ("겹친 파일", "테스트 뒤 PR 에서 바뀐 파일"):
            self.assertTrue(any(ln.startswith(name + ": 확인하지 못했다") for ln in lines), lines)


PLUGIN = SCRIPTS.parent


def doc(rel: str) -> str:
    return (PLUGIN / rel).read_text(encoding="utf-8")


def todo_lines(text: str):
    """`## 할 일` 절의 줄(다음 `## ` 머리 앞까지)."""
    lines, on = [], False
    for ln in text.split("\n"):
        if ln.startswith("## "):
            on = ln == "## 할 일"
        elif on:
            lines.append(ln)
    return lines


def step6_recheck_problems(text: str):
    """걸음 6 의 재대조가 갈렸는지 — 「다시 대조」 가 있고, 리더가 열린 브랜치마다 합치고 대조하던 옛 문장이 없다."""
    bad = []
    if "다시 대조" not in text:
        bad.append("다시 대조 없음")
    if any("기본 브랜치를 %s 스위트 대조를 다시 돈다" % verb in text for verb in ("merge 하고", "합치고")):
        bad.append("옛 재대조 문장")
    return bad


def step5_escape_problems(text: str):
    """걸음 5 결과 대조에 담당자의 막힘 · 새 실패가 남은 결과의 길이 있는지 — 없으면 고리가 돌거나 막힌다."""
    bad = []
    if not ("`- 막힘:` 이 있으면 돌려보내지 않고" in text and "충돌" in text.split("`- 막힘:` 이 있으면", 1)[-1][:120]):
        bad.append("막힘 길 없음")
    if "「새 실패가 남았다」 뿐이면 돌려보내지 않고 반려로 다룬다" not in text:
        bad.append("새 실패 반려 길 없음")
    return bad


TEAM_NO_FIX = "형식이 team 이면 고치지 않고 원인만 `- 원인과 고친 커밋:` 에 적은 뒤"


def team_no_fix_problems(text: str):
    """틀의 「맡는 일 — 처음」 1 과 「다시 대조」 2 의 새 실패 문장이 team 형식 예외를 같은 줄에 싣는지 — 없으면 team 담당자가
    새 실패를 고쳐 올려 반려와 다음 구현 걸음을 건너뛴다(설계 §4.1 team 문단)."""
    sections = M.parse_template(text).sections
    bad = []
    for block in (M.S_FIRST, M.S_RECHECK):
        lines = [ln for ln in sections.get(block, "").split("\n") if "종료 코드 1(새 실패)" in ln]
        if len(lines) != 1 or TEAM_NO_FIX not in lines[0]:
            bad.append(block)
    return bad


TEAM_FORM = "team 형식은 `--pr <번호>` 대신 `--job <과제> --plan <n>`"


def step5_team_form_problems(text: str):
    """걸음 5 의 보내기 · 결과 대조 줄이 team 형식의 부르는 꼴(`--job` · `--plan`)을 각각 싣는지 — 없으면 리더가 PR 번호 없는 검수에서 `--pr` 로 불러 2 를 받는다."""
    bad = []
    for cmd in ("merge_prep.py fill", "merge_prep.py check"):
        lines = [ln for ln in text.split("\n") if cmd in ln]
        if len(lines) != 1 or TEAM_FORM not in lines[0]:
            bad.append(cmd)
    return bad


def team_doc_form_problems(text: str):
    lines = [ln for ln in text.split("\n") if "merge_prep.py fill" in ln]
    return [] if len(lines) == 1 and "`--job <과제> --plan <n>`" in lines[0] else ["team 지시서"]


CLOUD = "references/merge-cloud.md"


class DocLocks(unittest.TestCase):
    """리더 지시서 · 역할 문서에서 지우면 리더가 하는 일이 달라지는 문장(설계 §4 · AC21 · AC23 · AC26 · AC29)."""

    def test_step5_rejects_only_new_failures(self):
        for rel in ("references/conducting-step-5.md", "skills/epic-conductor/references/merge-prep.md"):
            self.assertIn("반려는 새 실패가 있을 때다", doc(rel), rel)

    def test_step5_sends_merge_prep_worker(self):
        text = doc("references/conducting-step-5.md")
        for word in ("merge_prep.py fill", "merge_prep.py check"):
            self.assertTrue(word in text, word)

    def test_step5_and_team_guide_send_team_form_by_job_and_plan(self):
        text = doc("references/conducting-step-5.md")
        self.assertEqual(step5_team_form_problems(text), [])
        fill = text.replace("`--pr <번호>` 대신 `--job <과제> --plan <n>` — PR 번호가 없고", "`--pr <번호>` 대신 PR 번호가 없고", 1)   # 양성 짝 — 보내기 줄의 team 꼴이 사라진 문서를 잡는다
        self.assertNotEqual(fill, text)
        self.assertEqual(step5_team_form_problems(fill), ["merge_prep.py fill"])
        check = text.replace("(team 형식은 `--pr <번호>` 대신 `--job <과제> --plan <n>`)를 돌린다", "를 돌린다", 1)   # 양성 짝 — 결과 대조 줄
        self.assertNotEqual(check, text)
        self.assertEqual(step5_team_form_problems(check), ["merge_prep.py check"])
        team = doc("references/conducting-team.md")
        self.assertEqual(team_doc_form_problems(team), [])
        gone = team.replace("PR 번호 대신 `--job <과제> --plan <n>` 으로 부른다", "부른다", 1)   # 양성 짝 — team 지시서
        self.assertNotEqual(gone, team)
        self.assertEqual(team_doc_form_problems(gone), ["team 지시서"])

    def test_step5_later_epic_findings_read_by_leader(self):
        self.assertTrue("리뷰어 원문에서" in doc("references/conducting-step-5.md"))

    def test_step6_recheck_is_split(self):
        text = doc("references/conducting-step-6.md")
        self.assertEqual(step6_recheck_problems(text), [])
        old = "머지를 확인하면(상태 계산의 「머지됨」) 열린 에픽 브랜치마다 기본 브랜치를 merge 하고 스위트 대조를 다시 돈다."
        self.assertEqual(step6_recheck_problems(text + "\n" + old), ["옛 재대조 문장"])   # 양성 짝 — 옛 문장을 잡는다
        variant = "머지를 확인하면 열린 에픽 브랜치마다 기본 브랜치를 합치고 스위트 대조를 다시 돈다."
        self.assertEqual(step6_recheck_problems(text + "\n" + variant), ["옛 재대조 문장"])   # 양성 짝 — 「합치고」 꼴도 잡는다

    def test_step5_mismatch_goes_back_to_worker(self):
        self.assertTrue("첫 어긋남 줄" in doc("references/conducting-step-5.md"))

    def test_step5_has_a_way_out_for_blocked_and_new_failures(self):
        text = doc("references/conducting-step-5.md")
        self.assertEqual(step5_escape_problems(text), [])
        blocked = text.replace("어긋남 줄에 `- 막힘:` 이 있으면 돌려보내지 않고", "어긋남 줄에 막힘이 있으면 돌려보내고")   # 양성 짝 — 막힘 문장이 사라진 문서를 잡는다
        self.assertNotEqual(blocked, text)
        self.assertEqual(step5_escape_problems(blocked), ["막힘 길 없음"])
        failed = text.replace("뿐이면 돌려보내지 않고 반려로 다룬다", "뿐이면 돌려보낸다")   # 양성 짝 — 새 실패 문장이 사라진 문서를 잡는다
        self.assertNotEqual(failed, text)
        self.assertEqual(step5_escape_problems(failed), ["새 실패 반려 길 없음"])

    def test_new_failure_steps_say_team_does_not_fix(self):
        tpl = doc("skills/epic-conductor/references/merge-prep.md")
        self.assertEqual(team_no_fix_problems(tpl), [])
        for block, old in ((M.S_FIRST, "고치거나 이유를 적는다 — 원인과 고친 커밋은 `- 원인과 고친 커밋:` 에. "),
                           (M.S_RECHECK, "고쳤으면 올린 뒤 다시 대조한다")):
            body = M.parse_template(tpl).sections[block]
            line = next(ln for ln in body.split("\n") if "종료 코드 1(새 실패)" in ln)
            gone = tpl.replace(line, line.replace(TEAM_NO_FIX, ""), 1)   # 양성 짝 — 그 자리에서만 지운 틀을 잡는다
            self.assertNotEqual(gone, tpl, block)
            self.assertEqual(team_no_fix_problems(gone), [block])
            self.assertIn(old, line, block)
        moved = tpl.replace(TEAM_NO_FIX, "", 1) + "\n" + TEAM_NO_FIX + "\n"   # 양성 짝 — 틀 밖 자리로 옮긴 글은 세지 않는다
        self.assertEqual(team_no_fix_problems(moved), [M.S_FIRST])

    def test_step5_shows_model_tier_line_from_result(self):
        text = doc("references/conducting-step-5.md")
        line = next(ln for ln in text.split("\n") if "merge_prep.py fill" in ln)
        self.assertIn("`[모델 등급]` 으로 시작하는 줄이나 등급 모듈의 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)이 있으면 그 줄을 그대로 사용자에게 보인다", line)
        self.assertNotIn("리뷰 모델", text)

    def test_step5_merge_prep_worker_stays_on_this_machine(self):
        """PR #374 통합 리뷰 인계 — 머지 준비가 기대는 잠금 · 캐시 · 합친 사본은 이 기계의 파일이다(사용자 2026-12-08)."""
        text = doc("references/conducting-step-5.md")
        line = next(ln for ln in text.split("\n") if "merge_prep.py fill" in ln)
        self.assertIn("이 기계의 에픽 worktree 에서만 띄운다 — 다른 서버에서 띄우지 않는다", line)
        self.assertIn("맞추지 못하면 보내지 않고 사용자에게 알린다", line)

    def test_step5_says_worker_files_are_worker_written(self):
        text = doc("references/conducting-step-5.md")
        line = next(ln for ln in text.split("\n") if "merge_prep.py check" in ln)
        self.assertIn("스위트 출력 파일과 리뷰어 원문 파일도 담당자가 쓴 것이라", line)
        self.assertIn("판정 · 실패 이름 · 리뷰 지적은 담당자가 적은 것으로 보인다", line)

    def test_step5_leader_opened_pr_not_sent_by_default(self):
        self.assertTrue("기본으로 보내지 않는다" in doc("references/conducting-step-5.md"))

    def test_leader_opened_pr_reads_first_block(self):
        head = doc("skills/epic-conductor/references/merge-prep.md").split("\n## ")[0]
        toc = [ln for ln in doc("references/conducting.md").split("\n") if "merge-prep.md" in ln]
        self.assertEqual(len(toc), 1, toc)
        for where, text in (("틀 머리", head), ("차례 줄", toc[0])):
            self.assertTrue("맡는 일 — 처음" in text, where)

    def test_both_blocks_point_at_the_cloud_file(self):
        """가리키는 줄이 한 갈래에만 있으면 그 담당자는 cloud-build 가 깔려 있어도 맥에서 전부 돈다."""
        sections = M.parse_template(doc("skills/epic-conductor/references/merge-prep.md")).sections
        for block in (M.S_FIRST, M.S_RECHECK):
            line = next((ln for ln in sections[block].split("\n") if "`cloud-build:cloud-build`" in ln), "")
            self.assertIn("`<SD>/%s`" % CLOUD, line, block)
            self.assertIn("없으면", line, block)

    def test_cloud_file_commands(self):
        """그 파일의 명령을 그대로 돌린다 — 결과 줄에서 목록을 뽑고, 없는 대상을 알리고, 대조가 준 목록이 우리 목록을 이긴다."""
        blocks = re.findall(r"```bash\n(.*?)```", doc(CLOUD), re.S)
        self.assertEqual(len(blocks), 2, blocks)
        with tempfile.TemporaryDirectory() as d:
            got, listed = Path(d, "got.txt"), Path(d, "list.txt")
            for name in ("B.sh", "a.sh"):
                Path(d, name).touch()
            # 정렬이 로캘을 따르면 B 와 a 의 차례가 바뀌어 두 기계의 체크섬이 어긋난다
            locales = subprocess.run(["locale", "-a"], capture_output=True, encoding="utf-8").stdout.replace("utf8", "UTF-8").split()
            locale = next((n for n in ("en_US.UTF-8", "C.UTF-8") if n in locales), "C")
            on_err = "SKIPPED a.sh: 라 — 까닭\n"
            lines = "FAILED B.sh: 가: 나\nFAILED a.sh: 마\nSKIPPED gone.sh: 다 — 까닭\n" + on_err

            def suite(failed, skipped):
                return "SUITE 커밋 x · Darwin · 파일 9 · 실패 %d · 건너뜀 %d\n" % (failed, skipped)
            Path(d, "o").write_text("앞의 출력\n" + lines.replace(on_err, "") + suite(2, 1), encoding="utf-8")
            Path(d, "e").write_text("알림: FAILED 아님\n" + on_err + "rc 1\n", encoding="utf-8")

            def run(text, ok=0, **kv):
                p = subprocess.run(["bash", "-c", text], cwd=d, env=dict({k: v for k, v in env(LC_ALL=locale).items() if k != "SUITE_ONLY_FAILED_FILE"}, **kv),
                                   capture_output=True, encoding="utf-8")
                self.assertEqual(p.returncode, ok, p.stderr)
                return p.stdout
            sums = set()   # 클라우드에 시킬 말 둘이 내는 LIST 줄 — 이 파일의 명령이 견주는 값과 꼴이 같아야 한다
            skill = (PLUGIN.parent / "cloud-build/skills/cloud-build/SKILL.md").read_text(encoding="utf-8")
            for text, out, err in ((skill, "/tmp/suite.out", "/tmp/suite.err"),
                                   ((PLUGIN.parent.parent / "tools/cloud-env/README.md").read_text(encoding="utf-8"),
                                    "/home/suite/suite.out", "/home/suite/suite.err")):
                sums.add(run(re.search(r'^ +(echo "LIST .*)$', text, re.M).group(1).replace(out, "o").replace(err, "e")))
            self.assertEqual(len(sums), 1, sums)
            mark = sums.pop()
            make = blocks[0].replace("<결과 줄 파일>", str(got)).replace("<목록>", str(listed))
            good = "rc 1\n" + lines + suite(2, 2) + mark
            got.write_text(good, encoding="utf-8")
            self.assertEqual(run(make), mark + "없는 대상: gone.sh\n")
            self.assertEqual(listed.read_text(encoding="utf-8"), "B.sh: 가: 나\na.sh: 마\ngone.sh: 다 — 까닭\na.sh: 라 — 까닭\n")
            seen = re.search(r'^\[ .*grep -Fx "LIST .*$', skill, re.M).group(0).replace("<결과 줄 파일>", str(got))   # 그 skill 의 5
            self.assertEqual(run(seen), mark)
            got.write_text(good.replace("FAILED a.sh: 마\n", ""), encoding="utf-8")
            self.assertEqual(run(seen, ok=1), "")
            got.write_text(good + "LIST 4294967295 0\n", encoding="utf-8")
            self.assertEqual(run(seen, ok=1), "", "두 실행의 결과가 섞였다")
            arg = re.search(r"--test-command '([^']+)'", blocks[1]).group(1)
            cmd = arg.replace("<목록>", str(listed)).replace("<테스트 명령>", "sh -c 'echo \"$SUITE_ONLY_FAILED_FILE\"'")
            self.assertEqual(run(cmd), "%s\n" % listed)
            self.assertEqual(run(cmd, SUITE_ONLY_FAILED_FILE="/tool/list"), "/tool/list\n")
            # 다른 목록으로 대조하면 클라우드에서 난 실패를 맥이 돌지 않는다
            for why, text, said in (
                    ("한 줄을 두 번 적고 다른 줄을 빠뜨렸다", good.replace("FAILED a.sh: 마", "FAILED B.sh: 가: 나"), "목록이 다르다"),
                    ("LIST 줄이 둘이다", good + "LIST 4294967295 0\n", "목록이 다르다"),
                    ("실패 수가 다르다", good.replace("실패 2", "실패 3"), "수가 다르다"),
                    ("건너뜀 수가 다르다", good.replace("건너뜀 2", "건너뜀 21"), "수가 다르다"),
                    ("SUITE 줄이 없다", good.replace(suite(2, 2), ""), "수가 다르다"),
                    ("SUITE 줄이 둘이다", good + suite(2, 2), "수가 다르다")):
                with self.subTest(why):
                    got.write_text(text, encoding="utf-8")
                    other = {"수가 다르다": "목록이 다르다", "목록이 다르다": "수가 다르다"}[said]
                    out = run(make)
                    self.assertIn(said, out)
                    self.assertNotIn(other, out)
            got.write_text("rc 0\n" + suite(0, 0) + "LIST 4294967295 0\n", encoding="utf-8")
            self.assertEqual(run(make), "LIST 4294967295 0\n", "돌릴 것이 정말 없다")
            listed.unlink()
            listed.mkdir()
            got.write_text(good, encoding="utf-8")
            self.assertIn("목록이 다르다", run(make), "목록을 새로 쓰지 못했다")
            listed.rmdir()
            got.unlink()
            out = run(make)
            self.assertIn("목록이 다르다", out, "결과 줄 파일이 없다")
            self.assertIn("수가 다르다", out, "결과 줄 파일이 없다")

    def test_merge_order_points_at_the_cloud_file(self):
        """로드맵이 없는 세션은 머리말의 줄로만 그 파일을 찾는다. 뒤 절들도 그 파일을 대니 머리말만 본다."""
        self.assertIn("`<SD>/%s`" % CLOUD, doc("references/merge-order.md").split("\n## ")[0])

    def test_role_docs_have_merge_prep_line(self):
        line = "- 머지 준비는 담당자에게 맡기고 결과 파일을 산출물과 대조한 뒤 보인다."
        for path in (PLUGIN / "templates" / "team" / "role-leader.md",
                     PLUGIN.parent.parent / "docs" / "superpowers" / "roadmaps" / "leader" / "CLAUDE.md"):
            self.assertIn(line, todo_lines(path.read_text(encoding="utf-8")), str(path))


if __name__ == "__main__":
    unittest.main()
