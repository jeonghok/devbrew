#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""human_lines.py — 판 찾기 · 꼴 판정 · 대조 판정 · 관문 표(임시 git 레포와 가짜 세션 기록, AC4 · AC5 · AC8 · AC9 · AC11 · AC12 · AC20).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_human_judge.py
"""
from __future__ import annotations

import ast
import calendar
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[3]
SCRIPTS = REPO / "plugins" / "spec-distill" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(REPO / "plugins" / "spec-distill" / "tests" / "fixtures"))
import session_fixture as SF  # noqa: E402
import human_lines as H  # noqa: E402
import roadmap_status as RS  # noqa: E402
import team_layout  # noqa: E402

S, E = "00000000-0000-4000-8000-00000000aaaa", "00000000-0000-4000-8000-000000000001"
TEAM = team_layout.Team("docs/r/", "tm")
JOB = "E1"
INTENT = "---\njob: E1\n---\n\n## 목표\n\n목표 글\n\n## 지시 원문\n\n## 결정 기록\n받은 말 안의 제목 꼴\n\n## 하지 않을 것\n\n- 없음\n\n## 결정 기록\n"
DESIGN = "# 설계\n\n## Goals\n\n본문 하나\n\n```\n## 결정 기록\n펜스 안 글\n```\n\n## Handoff\n\n넘김\n\n### Deferred to plan\n\n| 항목 |\n\n## 미룸\n\n| 항목 |\n\n## 결정 기록\n\n- D1\n\n## 지휘 기록\n\n- 기록\n"


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = os.path.realpath(tmp.name)
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", GIT_TERMINAL_PROMPT="0")
        self.git_run("init", "-q", "-b", "main")
        self.git = RS.Git(self.dir)
        conf = tempfile.TemporaryDirectory()
        self.addCleanup(conf.cleanup)
        self.conf = os.path.realpath(conf.name)
        patcher = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.conf})   # 실제 설정 폴더를 읽지 않는다
        patcher.start()
        self.addCleanup(patcher.stop)

    def git_run(self, *args):
        proc = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
                              cwd=self.dir, env=self.env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        return proc.stdout.decode("utf-8").strip()

    def commit(self, path, text, msg):
        full = Path(self.dir) / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text(text, encoding="utf-8")
        self.git_run("add", "--", path)
        self.git_run("commit", "-q", "-m", msg, "--", path)
        return self.git_run("rev-parse", "HEAD")

    def commit_many(self, files, msg):
        for path, text in files.items():
            full = Path(self.dir) / path
            full.parent.mkdir(parents=True, exist_ok=True)
            full.write_text(text, encoding="utf-8")
        self.git_run("add", "--", *files)
        self.git_run("commit", "-q", "-m", msg, "--", *files)
        return self.git_run("rev-parse", "HEAD")

    def scope(self, tip, lines=(), gate_on=True):
        return H.Scope(self.git, TEAM, JOB, tip, tuple(lines), gate_on)


class Version(Repo):
    def test_version_is_the_last_commit_that_changed_the_body(self):
        path = TEAM.design(JOB)
        c1 = self.commit(path, DESIGN, "설계")
        self.assertEqual(H.version(self.git, c1, path), c1[:8])
        c2 = self.commit(path, DESIGN.replace("- 기록", "- 기록\n- 둘째"), "기록 절만")
        self.assertEqual(H.version(self.git, c2, path), c1[:8])
        c3 = self.commit(path, DESIGN.replace("본문 하나", "본문 둘"), "본문")
        c4 = self.commit("other.txt", "x", "다른 파일")
        self.assertEqual(H.version(self.git, c4, path), c3[:8])
        c5 = self.commit(path, DESIGN, "본문을 처음 글로 되돌림")
        self.assertEqual(H.version(self.git, c5, path), c5[:8])            # c1 과 본문이 같아도 이어진 구간이 아니다
        self.assertEqual(H.version(self.git, c1, path), c1[:8])            # 끝마다 따로 센다
        self.assertIsNone(H.version(self.git, c5, TEAM.plan(JOB, 1)))

    def test_version_stops_at_a_commit_without_the_file(self):
        path = TEAM.design(JOB)
        c1 = self.commit(path, DESIGN, "설계")
        self.git_run("rm", "-q", "--", path)
        self.git_run("commit", "-q", "-m", "설계 지움", "--", path)
        c3 = self.commit(path, DESIGN, "같은 본문으로 다시")
        self.assertEqual(H.version(self.git, c3, path), c3[:8])   # 파일 없는 커밋에서 멈춘다 — c1 까지 이어 세지 않는다
        self.assertNotEqual(c3[:8], c1[:8])


class ShapeVerdict(Repo):
    def line(self, rev, file="design.md", kind="spec 승인", label="승인 — 계획 담당자에게"):
        return H.render(kind, "2026-11-18", label, file, rev, S, E + "#1")

    def test_verdicts(self):
        path = TEAM.design(JOB)
        c1 = self.commit(path, DESIGN, "설계")
        c2 = self.commit(path, DESIGN.replace("| 항목 |", "| 항목 |\n| 새 미룸 |").replace("- 기록", "- 기록\n- 승인 직전 기록"), "미룸 · 기록 절만")
        c3 = self.commit(path, DESIGN.replace("본문 하나", "본문 둘"), "본문")
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "/nonexistent/claude"}):   # 꼴 판정은 세션 기록을 읽지 않는다
            self.assertEqual(H.shape(self.scope(c1), self.line(c1[:8])).verdict, H.PASS)
            self.assertEqual(H.shape(self.scope(c2), self.line(c1[:8])).verdict, H.PASS)      # AC8 — 기록 절 · 미룸 절
            stale = H.shape(self.scope(c3), self.line(c1[:8]))
            self.assertEqual((stale.verdict, "다시 승인받는다" in stale.why, stale.line.rev), (H.STALE, True, c1[:8]))
            self.assertEqual(H.shape(self.scope(c3), self.line(c3[:8])).verdict, H.PASS)
            self.assertEqual(H.shape(self.scope(c3), self.line("deadbeef")).verdict, H.UNCHECKED)
            self.assertEqual(H.shape(self.scope(c3), self.line(c3[:8], "plan-1.md", "계획 검토", "계획대로 구현한다")).verdict, H.UNCHECKED)
            none = H.shape(self.scope(c3), "- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」")
            self.assertEqual((none.verdict, none.line), (H.NO_EVIDENCE, None))


class RecordHeads(Repo):   # 설계 §2 「본문」 — 기록 절은 정확한 제목과 구현 대조의 정해진 꼬리만
    def test_suffixed_titles_are_body(self):
        base = H.body_of("design.md", DESIGN)
        impl = DESIGN + "\n## 구현 대조 — docs/superpowers/plans/x-plan1.md\n\n- 대조 줄\n"
        self.assertEqual(H.body_of("design.md", impl), base)                              # 정해진 꼬리는 기록 절이다
        self.assertEqual(H.body_of("design.md", DESIGN + "\n## 구현 대조\n\n- 대조 줄\n"), base)
        for heading in ("## 미룸 그리고 새 설계", "## 결정 기록 더함", "## 구현 대조 —", "## 구현 대조 — ", "## 구현 대조 — 경로 둘.md",
                        "## 구현 대조 — x-plan1.txt", "## 판정들"):
            self.assertNotEqual(H.body_of("design.md", DESIGN + "\n%s\n\n설계 글\n" % heading), base, heading)
        deferred = DESIGN.split("### Deferred to plan\n", 1)
        self.assertNotEqual(H.body_of("design.md", deferred[0] + "### Deferred to plan 2\n" + deferred[1]), base)
        self.assertEqual(H.body_of("design.md", DESIGN.split("| 항목 |", 1)[0] + "| 항목 |\n| 바뀐 미룬 항목 |" + DESIGN.split("| 항목 |", 1)[1]), base)   # 양성 대조

    def test_design_under_a_suffixed_title_goes_stale(self):
        path = TEAM.design(JOB)
        sneaky = DESIGN + "\n## 미룸 그리고 새 설계\n\n승인 때의 글\n"
        c1 = self.commit(path, sneaky, "설계")
        c2 = self.commit(path, sneaky.split("승인 때의 글")[0] + "승인 뒤 바꾼 설계\n", "기록 절처럼 보이는 제목 아래 고침")
        line = H.render(H.KIND_SPEC, "2026-11-18", "승인 — 계획 담당자에게", "design.md", c1[:8], S, E + "#1")
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "/nonexistent/claude"}):
            self.assertEqual(H.shape(self.scope(c2), line).verdict, H.STALE)
            c0 = self.commit(path, DESIGN, "되돌림")
            line0 = H.render(H.KIND_SPEC, "2026-11-18", "승인 — 계획 담당자에게", "design.md", c0[:8], S, E + "#1")
            c4 = self.commit(path, DESIGN + "\n## 구현 대조 — docs/superpowers/plans/x-plan1.md\n\n- 대조\n", "구현 대조 절 다시")
            self.assertEqual(H.shape(self.scope(c4), line0).verdict, H.PASS)            # 양성 대조 — 기록 절만 더했다


class SeededRepo(Repo):
    """c1 설계 · c2 plan-1.md · c3 plan-2.md · c4 INTENT.md — 파일마다 다른 커밋이다. tip = c4."""

    def setUp(self):
        super().setUp()
        self.c1 = self.commit(TEAM.design(JOB), DESIGN, "설계")
        self.c2 = self.commit(TEAM.plan(JOB, 1), "# 계획 1\n", "계획 1")
        self.c3 = self.commit(TEAM.plan(JOB, 2), "# 계획 2\n", "계획 2")
        self.c4 = self.commit(TEAM.intent(JOB), INTENT, "INTENT")
        self.tip = self.c4

    def approve(self, tip, kind=H.KIND_SPEC, plan=None, gate=None, picked=None, question=None, rev=None, session=S, when="2026-11-18T12:00:00.000Z", **kw):
        """그 끝의 묶인 파일로 머리를 만들고, 그 머리로 시작하는 질문 창 답을 기록에 지어 넣고, 그 답을 가리키는 줄을 돌려준다."""
        name = H.bound_name(kind, plan)
        rev = rev or H.version(self.git, tip, TEAM.job(JOB, name))
        label = H.RETRY_LABEL if (gate or "").startswith("다시 시도") else H.PASS_LABELS[kind][0]
        text = question or "%s — %s자리표시 질문" % (H.head(JOB, rev, plan if kind == H.KIND_PLAN else None), (gate + " ") if gate else "")
        uid = SF.add_answer(self.conf, session, [(text, picked or label + " (권장)")], when=when, **kw)   # who · drop · sidechain · subagent 는 kw 로
        return H.render(kind, when[:10], label, name, rev, session, uid + "#1", gate=gate)


class Match(SeededRepo):
    def v(self, raw, lines=None, tip=None):
        return H.match(self.scope(tip or self.tip, tuple(lines if lines is not None else [raw])), raw).verdict

    def test_real_line_passes(self):                                     # 양성 대조
        self.assertEqual(self.v(self.approve(self.tip)), H.PASS)
        self.assertEqual(self.v(self.approve(self.tip, H.KIND_PLAN, 1)), H.PASS)
        self.assertEqual(self.v(self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2")), H.PASS)
        self.assertEqual(self.v(self.approve(self.tip, picked="승인 — 계획 담당자에게")), H.PASS)
        self.assertEqual(self.v(self.approve(self.tip, picked="승인 — 계획 담당자에게 (Recommended)")), H.PASS)

    def test_forged_lines_do_not_pass(self):
        real = self.approve(self.tip)
        l = H.parse(real)
        cases = {   # 이름: (줄, 판정, 사유 조각 — human-check 의 `사유:` 줄로 그대로 가는 글)
            "손으로 쓴 줄": ("- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」", H.NO_EVIDENCE, ("근거 칸이 없거나 줄 꼴이 아니다",)),
            "없는 항목": (real.replace(l.entry, "00000000-0000-4000-8000-00000000dead"), H.MISMATCH, ("세션 기록에 없다",)),
            "없는 순번": (real.replace("#1", "#2"), H.MISMATCH, ()),
            "다른 과제의 답": (self.approve(self.tip, question="E2 @%s — 질문" % l.rev), H.MISMATCH, ("시작하지 않는다",)),
            "라벨만 바꾼 줄": (self.approve(self.tip, picked="수정 필요"), H.MISMATCH, ("사람이 고른 라벨은 「수정 필요」",)),
            "머리 앞에 공백": (self.approve(self.tip, question=" " + H.head(JOB, l.rev) + " 질문"), H.MISMATCH, ()),
            "머리 뒤에 16진 글자(더 긴 판)": (self.approve(self.tip, question=H.head(JOB, l.rev) + "0 질문"), H.MISMATCH, ()),
            "사람 아님(수락이 아니다)": (self.approve(self.tip, who="denied"), H.MISMATCH, ()),
            "모르는 출처": (self.approve(self.tip, who="other"), H.UNCHECKED, ("질문 창으로 다시 승인받는다", "fixture_other", "수락의 출처('fixture_other')")),
            "훅이 채운 답": (self.approve(self.tip, who="hook"), H.MISMATCH, ("사람이", "hook")),
            "프로그램이 대신 답한 세션": (self.approve(self.tip, entrypoint="sdk-cli"), H.MISMATCH, ()),
            "모르는 entrypoint": (self.approve(self.tip, entrypoint="fixture_other"), H.UNCHECKED, ("질문 창으로 다시 승인받는다", "fixture_other", "entrypoint: 'fixture_other'")),
            "entrypoint 칸 없음": (self.approve(self.tip, drop=("entrypoint",)), H.UNCHECKED, ()),
            "빈 답": (self.approve(self.tip, empty=True), H.MISMATCH, ("세션 기록에 없다",)),
            "곁가지 항목": (self.approve(self.tip, sidechain=True), H.MISMATCH, ()),
            "하위 agent 기록": (self.approve(self.tip, subagent=True), H.MISMATCH, ()),
            "아는 칸 없음": (self.approve(self.tip, who="unknown"), H.UNCHECKED, ()),
            "기록 파일 없음": (real.replace(S + ":", "00000000-0000-4000-8000-00000000ffff:"), H.UNCHECKED, ()),
            "다른 계획 파일의 답": (self.approve(self.tip, H.KIND_PLAN, 1).replace("plan-1.md@%s" % self.c2[:8], "plan-2.md@%s" % self.c3[:8]), H.MISMATCH, ()),
            "건너뜀 — 질문에 관문 이름 없음": (self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2", question=H.head(JOB, self.c4[:8]) + " 건너뛸까요"), H.MISMATCH, ()),
            "건너뜀 — 다른 관문의 답": (self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 1").replace("계획 검토 plan 1", "계획 검토 plan 2"), H.MISMATCH, ()),
        }
        for name, (raw, want, frags) in cases.items():
            verdict = H.match(self.scope(self.tip, (raw,)), raw)
            self.assertEqual(verdict.verdict, want, name)
            for frag in frags:
                self.assertIn(frag, verdict.why, name)
        self.assertIn("다시 승인받는다", H.match(self.scope(self.tip, (cases["기록 파일 없음"][0],)), cases["기록 파일 없음"][0]).why)

    def test_other_question_of_the_same_call(self):
        rev = self.c1[:8]
        uid = SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " 승인할까요", "수정 필요"), ("다음 에픽도 함께 할까요", "승인 — 계획 담당자에게")],
                            when="2026-11-18T12:00:00.000Z")
        for n in (1, 2):
            raw = H.render(H.KIND_SPEC, "2026-11-18", "승인 — 계획 담당자에게", "design.md", rev, S, "%s#%d" % (uid, n))
            self.assertEqual(self.v(raw), H.MISMATCH, n)
            if n == 2:
                self.assertIn("시작하지 않는다", H.match(self.scope(self.tip, (raw,)), raw).why)

    def test_old_answer_with_a_rewritten_version(self):
        real = self.approve(self.tip)                                    # c1 의 본문을 보고 한 답
        c5 = self.commit(TEAM.design(JOB), DESIGN.replace("본문 하나", "본문 둘"), "승인 뒤 본문 고침")
        self.assertEqual(self.v(real, tip=c5), H.STALE)
        rewritten = real.replace("design.md@" + self.c1[:8], "design.md@" + c5[:8])
        self.assertEqual(H.shape(self.scope(c5, (rewritten,)), rewritten).verdict, H.PASS)   # 꼴만 보면 지난다
        self.assertEqual(self.v(rewritten, tip=c5), H.MISMATCH)                               # 사람이 본 질문에는 옛 판이 있다
        self.assertIn("시작하지 않는다", H.match(self.scope(c5, (rewritten,)), rewritten).why)

    def test_one_answer_two_lines(self):
        real = self.approve(self.tip)
        twin = real.replace("2026-11-18", "2026-11-19")
        self.assertEqual(self.v(real, [real, twin]), H.MISMATCH)
        self.assertIn("같은 답을 근거로 쓴 줄이 또 있다", H.match(self.scope(self.tip, (real, twin)), real).why)
        self.assertEqual(self.v(twin, [real, twin]), H.MISMATCH)
        self.assertEqual(self.v(real, [real, "- 결정 · 2026-11-18 · 「글」"]), H.PASS)   # 여러 끝에서 모은 같은 줄은 한 줄이다(겹침 없이 넘긴다)
        other = "00000000-0000-4000-8000-00000000bbbb"                                    # 이어받은 세션이 같은 uuid 를 복사했다
        SF.add_answer(self.conf, other, [(H.head(JOB, self.c1[:8]) + " 질문", "승인 — 계획 담당자에게")], entry=H.parse(real).entry,
                      when="2026-11-18T12:00:00.000Z")
        self.assertEqual(self.v(copy_alone := real.replace(S + ":", other + ":"), [copy_alone]), H.PASS)   # 이어받은 세션의 답만 있으면 지난다(J3)
        copy = real.replace(S + ":", other + ":").replace("2026-11-18", "2026-11-19")
        self.assertEqual(self.v(copy, [real, copy]), H.MISMATCH)

    def test_one_answer_two_lines_through_collect(self):   # 시작 묶음 · 결과 대조 · human-check 가 줄을 모으는 collect 를 거친다
        real = self.approve(self.tip)
        twin = real.replace("2026-11-18", "2026-11-19")
        alone = self.commit(TEAM.intent(JOB), INTENT + "\n" + real + "\n", "진짜 줄 하나")
        both = self.commit(TEAM.intent(JOB), INTENT + "\n" + real + "\n" + twin + "\n", "같은 답을 근거로 든 줄 둘")
        lines, notes = H.collect(self.git, TEAM, JOB, [alone, self.c1])
        self.assertEqual((lines, notes), ((real,), []))
        self.assertEqual(H.match(self.scope(alone, lines), real).verdict, H.PASS)   # 양성 대조 — 근거를 쓴 줄이 하나뿐이다
        lines, notes = H.collect(self.git, TEAM, JOB, [both, alone, self.c1])
        self.assertEqual((lines, notes), ((real, twin), []))
        apart = self.commit(TEAM.intent(JOB), INTENT + "\n" + twin + "\n", "둘째 줄만 다른 끝에")
        split, notes = H.collect(self.git, TEAM, JOB, [apart, alone])                # 두 줄이 서로 다른 끝에 있다
        self.assertEqual((split, notes), ((twin, real), []))
        for tip, got_lines in ((both, lines), (apart, split)):
            for raw in (real, twin):
                got = H.match(self.scope(tip, got_lines), raw)
                self.assertEqual((got.verdict, got.why), (H.MISMATCH, "같은 답을 근거로 쓴 줄이 또 있다"), raw)

    def test_plan_head_carries_the_plan_number(self):   # 설계 §2 — 계획 파일 둘을 한 커밋이 마지막으로 고쳤다
        both = self.commit_many({TEAM.plan(JOB, 1): "# 계획 1 고침\n", TEAM.plan(JOB, 2): "# 계획 2 고침\n"}, "두 계획을 한 커밋에서")
        self.assertEqual(H.version(self.git, both, TEAM.plan(JOB, 1)), H.version(self.git, both, TEAM.plan(JOB, 2)))   # 판이 같다
        one = self.approve(both, H.KIND_PLAN, 1)
        self.assertIn("근거", one)
        self.assertEqual(self.v(one, tip=both), H.PASS)
        as_two = re.sub(r"plan-1\.md@", "plan-2.md@", one)
        self.assertEqual(H.shape(self.scope(both, (as_two,)), as_two).verdict, H.PASS)      # 꼴만 보면 지난다
        self.assertEqual(self.v(as_two, tip=both), H.MISMATCH)                               # 머리의 계획 번호로 갈린다
        self.assertIn("시작하지 않는다", H.match(self.scope(both, (as_two,)), as_two).why)
        two = self.approve(both, H.KIND_PLAN, 2)
        self.assertEqual(self.v(two, [one, two], tip=both), H.PASS)

    def test_date_is_not_compared(self):   # J28 — 줄을 답에 묶는 것은 근거 칸이다. 날짜는 보이는 값일 뿐이다
        real = self.approve(self.tip, when="2026-11-18T23:30:00.000Z")
        self.assertIn(" · 2026-11-18 · ", real)
        self.assertEqual(self.v(real), H.PASS)
        self.assertEqual(self.v(re.sub("2026-11-18", "2026-12-25", real)), H.PASS)

    def test_gate_names_are_not_matched_as_substrings(self):
        q = H.head(JOB, self.c4[:8]) + " — 계획 검토 plan 12 를 건너뛸까요"
        twelve = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 12", question=q)
        self.assertEqual(self.v(twelve), H.PASS)
        one = re.sub("계획 검토 plan 12 · ", "계획 검토 plan 1 · ", twelve)
        self.assertEqual(H.parse(one).gate, "계획 검토 plan 1")
        self.assertEqual(self.v(one), H.MISMATCH)

    def test_skip_question_names_only_its_gate(self):   # 설계 §2 · §4 · AC5 — 질문 하나가 관문 하나만 가리킨다
        head = H.head(JOB, self.c4[:8])
        both = head + " — spec 승인 은 받았다. 계획 검토 plan 2 를 건너뛸까요"
        self.assertEqual(H.gate_names_in(both), ["spec 승인", "계획 검토 plan 2"])
        real2 = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2", question=both)
        forged = re.sub("계획 검토 plan 2 · ", "spec 승인 · ", real2)                       # 묻지 않은 관문의 줄을 지어냈다
        for raw in (real2, forged):
            got = H.match(self.scope(self.tip, (raw,)), raw)
            self.assertEqual(got.verdict, H.MISMATCH, raw)
            self.assertIn("관문 이름이 둘 이상", got.why)
        self.assertEqual(H.passed(self.scope(self.tip, (forged,)), H.KIND_SPEC, None, True)[0], None)
        plans = head + " — 계획 검토 plan 1 과 계획 검토 plan 2 를 건너뛸까요"
        p1 = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 1", question=plans)
        self.assertEqual([self.v(p1), self.v(re.sub("계획 검토 plan 1 · ", "계획 검토 plan 2 · ", p1))], [H.MISMATCH, H.MISMATCH])
        retries = head + " — 다시 시도 plan 1 시도 3 · 다시 시도 plan 1 시도 4"
        self.assertEqual(self.v(self.approve(self.tip, H.KIND_SKIP, gate="다시 시도 plan 1 시도 3", question=retries)), H.MISMATCH)
        mixed = head + " — 다시 시도 구현 시도 3 (다시 시도 plan 1 시도 3 아님)"
        self.assertEqual(self.v(self.approve(self.tip, H.KIND_SKIP, gate="다시 시도 구현 시도 3", question=mixed)), H.MISMATCH)
        once = head + " — 계획 검토 plan 2 를 건너뛸까요 (계획 검토 plan 2 만)"                # 양성 대조 — 같은 이름을 두 번 쓴 것은 하나다
        self.assertEqual(H.gate_names_in(once), ["계획 검토 plan 2"])
        self.assertEqual(self.v(self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2", question=once)), H.PASS)
        self.assertEqual(H.gate_names_in(head + " — 계획 검토 plan 12 · spec 승인2 · 계획 검토 plan 01"), ["계획 검토 plan 12"])   # 숫자가 이어지면 그 이름이 아니다
        self.assertEqual(H.gate_names_in(head + " — 다시 시도 plan 1 시도 31"), ["다시 시도 plan 1 시도 31"])

    def test_changed_record_shapes_are_unchecked(self):   # J33 — 조용히 「어긋남」 이 되지 않는다
        for drop in (("isSidechain",), ("sourceToolAssistantUUID",), ("answers",), ("toolUseResult",), ("timestamp",)):
            raw = self.approve(self.tip, drop=drop)
            got = H.match(self.scope(self.tip, (raw,)), raw)
            self.assertEqual(got.verdict, H.UNCHECKED, drop)
            self.assertIn("human_gate: 끔", got.why, drop)

    def break_last_call(self, session=S):
        """마지막 질문 창 호출의 질문 칸을 읽지 못하는 꼴로 바꾼다 — 그 결과는 답이 아니라 「읽지 못한 호출」 로 잡힌다."""
        path = SF.record_path(self.conf, session)
        rows = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x]
        rows[-2]["message"]["content"][0]["input"] = {"questions": "자리표시"}
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")

    def test_unreadable_call_at_the_cited_entry_is_unchecked(self):   # 읽지 못한 호출은 답이 아니다. 그 자리를 가리킨 줄은 「어긋남」 이 아니다
        raw = self.approve(self.tip)
        self.assertEqual(self.v(raw), H.PASS)                               # 양성 대조 — 같은 준비에서 깨기 전에는 지난다
        self.break_last_call()
        got = H.match(self.scope(self.tip, (raw,)), raw)
        self.assertEqual(got.verdict, H.UNCHECKED)
        self.assertIn("다시 승인받는다", got.why)
        elsewhere = re.sub(H.parse(raw).entry, "00000000-0000-4000-8000-00000000dead", raw)
        self.assertEqual(self.v(elsewhere), H.MISMATCH)                    # 읽지 못한 호출이 다른 자리에 있으면 「없다」 그대로
        empty = self.approve(self.tip, empty=True)                         # 고른 답이 빈 결과는 답이 아니다(J33)
        self.assertEqual(self.v(empty), H.MISMATCH)
        self.break_last_call()                                             # 질문까지 읽지 못하면 빈 답인지 가를 수 없다 — 닫힌 쪽(확인 못 함)
        self.assertEqual(self.v(empty), H.UNCHECKED)

    def test_a_later_answer_with_another_label_stops_the_line(self):   # K9 — 미룸(AC11) · 승인 뒤 「수정 필요」
        real = self.approve(self.tip)
        l = H.parse(real)
        self.assertEqual(self.v(real), H.PASS)                                         # 양성 대조
        SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — 다시 묻는 자리표시 질문", "수정 필요")])
        got = H.match(self.scope(self.tip, (real,)), real)
        self.assertEqual(got.verdict, H.MISMATCH)
        self.assertIn(H.LATER_ANSWER, got.why)
        self.assertIn("수정 필요", got.why)

    def test_same_label_again_or_other_questions_do_not_stop_it(self):   # 양성 대조
        real = self.approve(self.tip)
        l = H.parse(real)
        SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — 다시 승인", "승인 — 계획 담당자에게 (권장)")])
        SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — spec 승인 건너뛸까요", "건너뛴다")])   # 건너뜀 라벨인 답은 다른 물음이다
        SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — 훅", "수정 필요")], who="hook")     # 사람 아님은 세지 않는다
        SF.add_answer(self.conf, S, [(H.head(JOB, "0" * 8) + " — 다른 판", "수정 필요")])
        self.assertEqual(self.v(real), H.PASS)

    def test_a_gate_word_in_the_requestion_does_not_hide_it(self):   # 「spec 승인」 낱말을 넣어 다시 물은 「수정 필요」 도 어긋남이다
        real = self.approve(self.tip)
        SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(real).rev) + " — spec 승인 다시 확인", "수정 필요")])
        self.assertEqual(self.v(real), H.MISMATCH)
        plan = self.approve(self.tip, H.KIND_PLAN, 1)
        SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(plan).rev, 1) + " — 계획 검토 plan 1 다시", "계획 고침")])
        self.assertEqual(self.v(plan), H.MISMATCH)

    def test_flow_lines_skip_gate_named_questions(self):   # 흐름 승인 — INTENT.md 판 머리를 건너뛰기 질문과 함께 쓴다
        real = self.approve(self.tip, H.KIND_FLOW)
        rev = H.parse(real).rev
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "멈춤")])
        self.assertEqual(self.v(real), H.MISMATCH)   # a7 — 관문 이름을 쓴 질문도 센다(다시 시도 구현 시도 <k> 만 뺀다)
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 설계 없이 가도 될까요", "설계하고 간다")])
        self.assertEqual(self.v(real), H.MISMATCH)

    SKIP_OPTS = ["건너뛴다 (권장)", "멈춤"]

    def test_other_gate_skip_question_does_not_stop_an_approval(self):   # AC12 — 설계 §2.1 첫 행
        tip = self.commit_many({TEAM.design(JOB): DESIGN.replace("본문 하나", "본문 함께"),
                                TEAM.intent(JOB): INTENT.replace("목표 글", "목표 함께")}, "함께")
        real = self.approve(tip)
        rev = H.parse(real).rev
        self.assertEqual(rev, H.version(self.git, tip, TEAM.intent(JOB)))            # 두 머리가 같다(준비 확인)
        v = lambda: H.match(self.scope(tip, (real,)), real).verdict
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "멈춤")], options=self.SKIP_OPTS)
        self.assertEqual(v(), H.PASS)                                                 # 다른 관문의 건너뛰기 질문 + 「멈춤」
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "직접 쓴 답")], options=self.SKIP_OPTS)
        self.assertEqual(v(), H.PASS)                                                 # 직접 쓴 답도
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 다시 시도 plan 1 시도 2 할까요", "멈춤")],
                      options=["다시 시도한다 (Recommended)", "멈춤"])
        self.assertEqual(v(), H.PASS)                                                 # 다시 시도 질문 · 꼬리 붙은 선택지(Review Focus 1)

    def fresh_conf(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.conf = os.path.realpath(d.name)
        patcher = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.conf})
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_requestions_that_still_stop_an_approval(self):   # AC12 — 남는 것들
        cases = {
            "같은 관문 이름의 건너뛰기 질문": ("spec 승인 건너뛸까요", "멈춤", self.SKIP_OPTS),
            "다른 관문 이름이 든 승인 질문 · 수정 필요": ("계획 검토 plan 1 앞서 설계를 다시 볼까요", "수정 필요", ["승인", "수정 필요"]),
            "다른 관문 이름이 든 승인 질문 · 멈춤": ("계획 검토 plan 1 앞서 설계를 다시 볼까요", "멈춤", ["승인", "멈춤"]),
            "그 줄의 관문과 다른 관문이 함께 든 건너뛰기 질문": ("spec 승인 · 계획 검토 plan 1 건너뛸까요", "멈춤", self.SKIP_OPTS),
            "선택지를 읽지 못한 질문": ("계획 검토 plan 1 건너뛸까요", "멈춤", None),
            "관문 이름이 없는 건너뛰기 질문": ("자리표시 다시", "멈춤", self.SKIP_OPTS),
        }
        for name, (tail, picked, opts) in cases.items():
            with self.subTest(name):
                self.fresh_conf()
                real = self.approve(self.tip)
                self.assertEqual(self.v(real), H.PASS)                                # 양성 대조
                kw = {"drop": ("options",)} if opts is None else {"options": opts}
                SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(real).rev) + " — " + tail, picked)], **kw)
                self.assertEqual(self.v(real), H.MISMATCH)

    def test_flow_lines_count_gate_named_requestions(self):   # AC13 — 설계 §2.1 둘째 행
        real = self.approve(self.tip, H.KIND_FLOW)
        rev = H.parse(real).rev
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 다시 시도 구현 시도 2 할까요", "멈춤")], options=["다시 시도한다", "멈춤"])
        self.assertEqual(self.v(real), H.PASS)                                        # 다시 시도 구현 시도 이름만 — 세지 않는다
        for tail in ("spec 승인 없이 진행할까요", "계획 검토 plan 1 건너뛸까요", "설계 없이 가도 될까요",
                     "다시 시도 plan 1 시도 2 할까요", "다시 시도 구현 시도 2 · spec 승인 할까요"):
            with self.subTest(tail):
                self.fresh_conf()
                real = self.approve(self.tip, H.KIND_FLOW)
                self.assertEqual(self.v(real), H.PASS)
                SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(real).rev) + " — " + tail, "멈춤")], options=["설계하고 간다", "멈춤"])
                self.assertEqual(self.v(real), H.MISMATCH)

    def test_answers_before_the_evidence_do_not_count(self):   # a12.4a — 「근거 뒤」 경계
        l = H.parse(self.approve(self.tip))
        SF.add_answer(self.conf, S, [(H.head(JOB, l.rev) + " — 앞선 질문", "수정 필요")], when="2026-11-18T11:00:00.000Z")
        real = self.approve(self.tip, when="2026-11-18T12:00:00.000Z")   # 근거는 그 뒤의 답이다
        self.assertEqual(self.v(real), H.PASS)

    def test_a_touched_check_git_failure_is_unchecked_with_the_reapprove_tail(self):   # a12.4b — 지금 동작을 못 박는다
        real = self.approve(self.tip)
        real_run = self.git.run_err

        def only_log_fails(*args, **kw):
            return (128, "", "fatal") if args and args[0] == "log" else real_run(*args, **kw)
        with mock.patch.object(self.git, "run_err", side_effect=only_log_fails):
            got = H.match(self.scope(self.tip, (real,)), real)
        self.assertEqual(got.verdict, H.UNCHECKED)
        self.assertIn("git 이 읽지 못했다", got.why)
        self.assertTrue(got.why.endswith("질문 창으로 다시 승인받는다"), got.why)

    def test_tailed_skip_labels_are_other_questions(self):   # a12.4c — 관문 이름 없는 질문이라 라벨 규칙만 돈다
        for label in ("건너뛴다 (Recommended)", "다시 시도한다 (권장)"):
            with self.subTest(label):
                self.fresh_conf()
                real = self.approve(self.tip)
                SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(real).rev) + " — 자리표시 다시", label)], options=[label, "멈춤"])
                self.assertEqual(self.v(real), H.PASS)

    def test_a_later_unknown_answer_is_unchecked(self):
        real = self.approve(self.tip)
        SF.add_answer(self.conf, S, [(H.head(JOB, H.parse(real).rev) + " — 다시", "수정 필요")], who="unknown")
        self.assertEqual(self.v(real), H.UNCHECKED)

    def test_skip_lines_compare_only_the_same_gate(self):
        real = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2")
        rev = H.parse(real).rev
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 1 건너뛸까요", "멈춤")])
        self.assertEqual(self.v(real), H.PASS)
        SF.add_answer(self.conf, S, [(H.head(JOB, rev) + " — 계획 검토 plan 2 건너뛸까요", "멈춤")])
        self.assertEqual(self.v(real), H.MISMATCH)

    def test_the_line_rev_must_have_changed_the_file(self):   # K10 — 미룸(AC11)
        # c2 는 plan-1.md 만 고친 커밋이다 — 설계 본문은 c1 과 같아 꼴 판정은 지나지만 그 판으로 물은 답은 근거가 아니다
        line = self.approve(self.tip, rev=self.c2[:8])
        self.assertEqual(H.shape(self.scope(self.tip, (line,)), line).verdict, H.PASS)
        got = H.match(self.scope(self.tip, (line,)), line)
        self.assertEqual(got.verdict, H.MISMATCH)
        self.assertIn(H.NOT_TOUCHED, got.why)


S2, S3 = "bbbbbbbb-0000-4000-8000-00000000bbbb", "cccccccc-0000-4000-8000-00000000cccc"
MISSING_HEAD = "이 세션의 기록이 없어 보지 못했다 — "
UNLISTED_HEAD = "이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다("


class OtherSessions(SeededRepo):   # 설계 §2.2 · AC14 — 표지 세션 이력의 다른 세션 기록도 함께 읽는다
    def v(self, raw, lines=None, tip=None):
        return H.match(self.scope(tip or self.tip, tuple(lines if lines is not None else [raw])), raw).verdict

    def scoped(self, raw, holders, tip=None):   # 이력을 손으로 넘긴 Scope — holder_history 를 거치지 않는다
        box = H.Sessions(lambda: list(holders))
        return H.match(H.Scope(self.git, TEAM, JOB, tip or self.tip, (raw,), True, box), raw), box

    def at(self, s):   # 「2026-11-18T12:00:00Z + s 초」 의 epoch
        return calendar.timegm((2026, 11, 18, 12, 0, 0)) + s

    def stamp(self, s, frac="000"):   # at(s) 의 세션 기록 시각 글자
        return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(self.at(s))) + ".%sZ" % frac

    def back(self, session, raw, s, picked="수정 필요", frac="000", **kw):   # 그 줄과 같은 머리로 다시 물은 답
        return SF.add_answer(self.conf, session, [(H.head(JOB, H.parse(raw).rev) + " — 다시", picked)], when=self.stamp(s, frac), **kw)

    def unrelated(self, session, s):   # 기록은 있되 그 줄과 다른 물음의 답만 있다
        return SF.add_answer(self.conf, session, [(H.head(JOB, "0" * 8) + " — 다른 판", "수정 필요")], when=self.stamp(s))

    def fresh_conf(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.conf = os.path.realpath(d.name)
        patcher = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.conf})
        patcher.start()
        self.addCleanup(patcher.stop)

    def shown(self, raw):   # 알림에 싣는 줄의 꼴 — 계획 승인 줄은 계획 번호와 함께
        line = H.parse(raw)
        plan = " 계획 %d" % line.plan if line.kind == H.KIND_PLAN else ""
        return "%s %s%s@%s" % (line.kind, JOB, plan, line.rev)

    def test_a_later_session_takes_the_approval_back(self):
        real = self.approve(self.tip)                                      # S · 12:00
        rev = H.parse(real).rev
        SF.add_answer(self.conf, S2, [(H.head(JOB, rev) + " — 다시", "수정 필요")], when="2026-11-18T13:00:00.000Z")
        self.assertEqual(self.v(real), H.PASS)                             # 이력 없이는 못 본다(닫기 전 구멍)
        hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))]
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why), (H.MISMATCH, True))
        self.assertIn("수정 필요", got.why)
        self.assertEqual(box.notes(), [])

    def test_a_later_session_with_the_same_label_passes(self):   # 양성 대조 — 같은 라벨 · 다른 물음은 막지 않는다
        real = self.approve(self.tip)
        self.back(S2, real, 1800, "승인 — 계획 담당자에게 (권장)")
        self.unrelated(S2, 2400)
        self.back(S2, real, 3000, "수정 필요", who="hook")                   # 사람 아님은 세지 않는다
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))])
        self.assertEqual((got.verdict, box.notes()), (H.PASS, []))

    def test_three_sessions_and_coming_back(self):
        real = self.approve(self.tip)                                      # S → S2 → S3 이력에서 S3 의 「수정 필요」
        self.unrelated(S2, 2000)
        self.back(S3, real, 3600)
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800)), H.Holder(S3, self.at(2400))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, []))
        self.fresh_conf()                                                  # S 가 적고 S2 로 넘겼다가 S 로 돌아왔다(이력 [S2, S])
        real = self.approve(self.tip)
        self.unrelated(S2, -1000)
        self.back(S, real, 3600)
        got, box = self.scoped(real, [H.Holder(S2, self.at(-1800)), H.Holder(S, self.at(1800))])
        self.assertEqual((got.verdict, box.notes()), (H.MISMATCH, []))
        self.fresh_conf()                                                  # S2 에서 적고(근거 S2) S 로 돌아와 「수정 필요」
        real = self.approve(self.tip, session=S2)
        self.assertEqual(self.v(real), H.PASS)
        self.back(S, real, 3600)
        self.assertEqual(self.v(real), H.PASS)                             # 이력 없이는 못 본다
        got, box = self.scoped(real, [H.Holder(S2, self.at(-3600)), H.Holder(S, self.at(1800))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, []))

    def test_same_second_counts_as_later(self):   # Review Focus 2
        real = self.approve(self.tip, when="2026-11-18T12:00:00.500Z")
        hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(-1800))]
        self.back(S2, real, -1)                                            # 1초 앞 — 세지 않는다(양성 대조)
        self.assertEqual(self.scoped(real, hs)[0].verdict, H.PASS)
        self.back(S2, real, 0, frac="100")                                 # 소수점 아래로는 줄의 답보다 앞이다
        got, box = self.scoped(real, hs)                                   # 같은 초 — 뒤로 센다
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, []))

    def test_unreadable_other_record_is_unchecked(self):
        real = self.approve(self.tip)
        hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))]
        path = SF.record_path(self.conf, S2)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("JSON 이 아닌 줄\n", encoding="utf-8")              # 파일은 있는데 읽은 JSON 줄이 없다
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, box.notes()), (H.UNCHECKED, []))
        self.assertTrue(got.why.startswith("표지 세션 bbbbbbbb 의 기록을 읽지 못했다 — "), got.why)
        self.fresh_conf()                                                  # 같은 세션 기록이 두 프로젝트 폴더에 있다(Review Focus 4)
        real = self.approve(self.tip)
        self.unrelated(S2, 2000)
        SF.add_answer(self.conf, S2, [(H.head(JOB, "0" * 8) + " — 다른 판", "수정 필요")], when=self.stamp(2100), project="other")
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, box.notes()), (H.UNCHECKED, []))   # 알림이 아니다
        self.assertIn("bbbbbbbb", got.why)
        self.assertIn("둘 이상", got.why)

    def test_missing_records_are_one_note_per_output(self):
        spec, plan = self.approve(self.tip), self.approve(self.tip, H.KIND_PLAN, 1)
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S3, self.at(-60)), H.Holder(S, self.at(1800))])
        for raw in (spec, plan, spec):                                     # 같은 줄 · 같은 세션은 한 번만
            got = H.match(H.Scope(self.git, TEAM, JOB, self.tip, (spec, plan), True, box), raw)
            self.assertEqual(got.verdict, H.PASS, raw)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 2개 · 닿는 승인 줄 2개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb · cccccccc / %s, %s)" % (self.shown(spec), self.shown(plan))])
        self.assertEqual(self.shown(plan), "계획 검토 E1 계획 1@%s" % self.c2[:8])

    def test_same_version_plan_lines_are_told_apart(self):   # §3.5 — AC43
        both = self.commit_many({TEAM.plan(JOB, 1): "# 계획 1 고침\n", TEAM.plan(JOB, 2): "# 계획 2 고침\n"}, "두 계획을 한 커밋에서")
        one, two = self.approve(both, H.KIND_PLAN, 1), self.approve(both, H.KIND_PLAN, 2)
        rev = H.parse(one).rev
        self.assertEqual(rev, H.parse(two).rev)   # 전제 — 판이 같다
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S, self.at(1800))])
        for raw in (one, two):
            self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, both, (one, two), True, box), raw).verdict, H.PASS, raw)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 2개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb / 계획 검토 E1 계획 1@%s, 계획 검토 E1 계획 2@%s)" % (rev, rev)])
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S, self.at(1800))])   # 하나만 닿으면 하나만 가리킨다(Review Focus 5)
        self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, both, (one, two), True, box), two).verdict, H.PASS)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 1개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb / 계획 검토 E1 계획 2@%s)" % rev])

    def test_note_counts_sessions_and_lines_apart(self):   # n = 기록이 없는 세션 수 · m = 닿는 승인 줄 수
        spec, plan = self.approve(self.tip), self.approve(self.tip, H.KIND_PLAN, 1)
        box = H.Sessions(lambda: [H.Holder(S2, None), H.Holder(S, self.at(1800))])
        for raw in (spec, plan):
            self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, self.tip, (spec, plan), True, box), raw).verdict, H.PASS)
        self.assertEqual(box.notes(), [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 2개 — 그 줄을 다시 승인받으면 그친다"
                                       "(bbbbbbbb / %s, %s)" % (self.shown(spec), self.shown(plan))])
        got, box = self.scoped(spec, [H.Holder(S2, None), H.Holder(S3, None), H.Holder(S, self.at(1800))])
        self.assertEqual((got.verdict, box.notes()), (H.PASS, [MISSING_HEAD + "세션 2개 · 닿는 승인 줄 1개 — 그 줄을 다시 승인받으면 그친다"
                                                               "(bbbbbbbb · cccccccc / %s)" % self.shown(spec)]))

    def test_ended_session_with_a_record_is_still_read(self):   # 끝난 세션 규칙은 알림에만 — 기록이 있으면 모두 읽는다
        real = self.approve(self.tip)
        self.back(S2, real, 600)                                           # 표지를 넘긴 뒤에도 살아 있던 S2 가 물렸다
        got, box = self.scoped(real, [H.Holder(S2, self.at(-7200)), H.Holder(S, self.at(-3600))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, []))

    def test_time_reference_is_the_line_answer_not_the_last_in_its_file(self):
        real = self.approve(self.tip)
        self.unrelated(S, 3600)                                            # 승인 뒤에도 줄의 세션이 다른 질문을 이어 띄웠다
        self.back(S2, real, 600)                                           # 그 사이 S2 의 「수정 필요」
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(300))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why), (H.MISMATCH, True))

    def test_every_later_answer_of_another_session_counts(self):
        real = self.approve(self.tip)
        self.back(S2, real, 600, "승인 — 계획 담당자에게 (권장)")          # 같은 라벨로 한 번 답한 뒤
        self.back(S2, real, 1200)                                          # 같은 세션에서 「수정 필요」
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(300))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why), (H.MISMATCH, True))

    def test_ended_sessions_leave_the_note(self):
        real = self.approve(self.tip)                                      # 줄의 답 = at(0)
        notes = lambda hs: self.scoped(real, hs)[1].notes()
        self.assertEqual(notes([H.Holder(S2, self.at(-7200)), H.Holder(S, self.at(-60))]), [])   # 넘긴 때 + 60 = 줄의 답
        near = notes([H.Holder(S2, self.at(-7200)), H.Holder(S, self.at(-30))])                  # 분 단위 경계 — 센다
        self.assertEqual(near, [MISSING_HEAD + "세션 1개 · 닿는 승인 줄 1개 — 그 줄을 다시 승인받으면 그친다"
                                "(bbbbbbbb / %s)" % self.shown(real)])
        self.assertEqual(notes([H.Holder(S2, None), H.Holder(S, self.at(-3600))]), near)           # 잡은 때가 「-」
        self.assertEqual(notes([H.Holder(S2, self.at(-7200)), H.Holder(S, None)]), near)           # 넘긴 때를 모른다
        self.assertEqual(notes([H.Holder(S, self.at(-7200)), H.Holder(S2, self.at(-3600))]), near)  # 넘기지 않았다
        self.assertEqual(notes([H.Holder(S2, self.at(-7200)), H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(-1800))]),
                         near)                                                                      # 다시 잡았다

    def test_line_session_missing_is_unchecked_as_before(self):   # 0d02e2a7#r3.2 — 알림 길이 아니다
        real = self.approve(self.tip).replace(S + ":", S3 + ":")
        got, box = self.scoped(real, [H.Holder(S2, self.at(-3600)), H.Holder(S3, self.at(-1800))])
        self.assertEqual((got.verdict, box.notes()), (H.UNCHECKED, []))
        self.assertIn("세션 기록 파일을 찾지 못했다", got.why)

    def test_unknown_time_in_another_session_is_unchecked(self):
        real = self.approve(self.tip)
        self.back(S2, real, 3600, drop=("timestamp",))
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))])
        self.assertEqual((got.verdict, box.notes()), (H.UNCHECKED, []))
        self.assertIn("timestamp", got.why)

    def test_other_answers_go_in_time_order(self):   # 파일 사이의 앞뒤는 답의 시각 · 시각을 읽지 못한 답은 맨 뒤
        real = self.approve(self.tip)
        hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800)), H.Holder(S3, self.at(2400))]
        self.back(S2, real, 7200, who="unknown")                           # 이력에서 앞 세션 · 시각이 뒤인 모르는 답
        self.back(S3, real, 3600)                                          # 이력에서 뒤 세션 · 시각이 앞인 「수정 필요」
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, []))
        self.fresh_conf()
        real = self.approve(self.tip)
        self.back(S2, real, 3600, drop=("timestamp",))                     # 시각을 읽지 못한 답은 「수정 필요」 뒤로
        self.back(S3, real, 7200)
        self.assertEqual(self.scoped(real, hs)[0].verdict, H.MISMATCH)

    def test_copied_entries_count_once(self):
        real = self.approve(self.tip)
        line = H.parse(real)
        hs = [H.Holder(S, self.at(-3600)), H.Holder(S2, self.at(1800))]
        SF.add_answer(self.conf, S2, [(H.head(JOB, line.rev) + " — 자리표시 질문", "승인 — 계획 담당자에게 (권장)")],
                      entry=line.entry, when="2026-11-18T12:00:00.000Z")   # 이어받은 S2 가 근거 항목을 복사했다
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, box.notes()), (H.PASS, []))         # 쌍둥이로 세지 않는다
        later = self.back(S, real, 3600)
        self.back(S2, real, 3600, entry=later)                             # 근거 뒤의 「수정 필요」 를 S2 도 복사했다
        got, _box = self.scoped(real, hs)
        self.assertEqual((got.verdict, got.why.count(H.LATER_ANSWER)), (H.MISMATCH, 1))
        self.fresh_conf()                                                  # 근거 앞(같은 초)의 「수정 필요」 를 S2 가 복사했다
        before = self.back(S, real, 0)
        real = self.approve(self.tip)
        self.back(S2, real, 0, entry=before)
        self.assertEqual(self.v(real), H.PASS)
        got, box = self.scoped(real, hs)
        self.assertEqual((got.verdict, box.notes()), (H.PASS, []))         # 줄의 기록에서 앞이던 답은 복사본도 앞이다

    def test_line_session_not_in_history(self):
        real = self.approve(self.tip)
        note = UNLISTED_HEAD + self.shown(real) + ")"
        got, box = self.scoped(real, [])                                   # 이력이 비었다 — 줄의 세션만 본다
        self.assertEqual((got.verdict, box.notes()), (H.PASS, [note]))
        got, box = self.scoped(real, [H.Holder(S, self.at(-3600))])        # 양성 대조 — 줄의 세션이 이력에 있다
        self.assertEqual((got.verdict, box.notes()), (H.PASS, []))
        self.back(S2, real, 3600)
        got, box = self.scoped(real, [H.Holder(S2, self.at(1800))])
        self.assertEqual((got.verdict, H.LATER_ANSWER in got.why, box.notes()), (H.MISMATCH, True, [note]))

        def broken():
            raise H.HistoryUnreadable("자리표시 사유")
        box = H.Sessions(broken)
        got = H.match(H.Scope(self.git, TEAM, JOB, self.tip, (real,), True, box), real)
        self.assertEqual((got.verdict, got.why), (H.UNCHECKED, "표지 세션 이력을 읽지 못했다 — 자리표시 사유"))
        self.assertEqual(box.notes(), [])
        plan = self.approve(self.tip, H.KIND_PLAN, 1)                       # 계획 승인 줄은 계획 번호와 함께 가리킨다(§3.5 — AC43)
        got, box = self.scoped(plan, [])
        self.assertEqual((got.verdict, box.notes()), (H.PASS, [UNLISTED_HEAD + "계획 검토 E1 계획 1@%s)" % H.parse(plan).rev]))

    def test_history_loads_once(self):   # 처음 판정이 부를 때 한 번만 읽는다
        calls = []
        box = H.Sessions(lambda: calls.append(1) or [H.Holder(S, self.at(-3600))])
        real = self.approve(self.tip)
        for _ in range(3):
            self.assertEqual(H.match(H.Scope(self.git, TEAM, JOB, self.tip, (real,), True, box), real).verdict, H.PASS)
        self.assertEqual(calls, [1])

    def test_without_sessions_nothing_changes(self):   # 부르는 자리의 락은 Task 7
        real = self.approve(self.tip)
        self.back(S2, real, 3600)
        self.assertEqual(self.v(real), H.PASS)
        self.assertIsNone(self.scope(self.tip).sessions)


class Gates(SeededRepo):
    def miss(self, lines, stage, plan=None, plain=False, deep=True, gate_on=True):
        return H.missing(self.scope(self.tip, tuple(lines), gate_on), stage, plan, plain, deep)

    def test_gate_table_is_fixed(self):
        self.assertEqual(H.GATES, {"design": (), "plan": ("spec 승인",), "implement": ("spec 승인", "계획 검토"), "review": ("spec 승인", "계획 검토")})
        self.assertEqual((H.PLAIN_GATES, H.RETRY_STOP, H.GATE_OFF), (("흐름 승인",), 2, "사람 줄 대조가 꺼져 있다"))
        self.assertEqual([H.needed("design", None, False), H.needed("plan", 1, False), H.needed("implement", 2, False), H.needed("review", 2, False)],
                         [[], [("spec 승인", None)], [("spec 승인", None), ("계획 검토", 2)], [("spec 승인", None), ("계획 검토", 2)]])
        for stage in ("design", "plan", "implement", "review"):
            self.assertEqual(H.needed(stage, None, True), [("흐름 승인", None)])
        source = (SCRIPTS / "human_lines.py").read_text(encoding="utf-8")
        for word in ("repo_defaults", "walk_table", "os.environ"):       # AC9 — 관문 표는 설정 · 걸음표 · 환경에서 읽지 않는다
            self.assertNotIn(word, source, word)

    @staticmethod
    def reads_outside(source):
        """모듈 글의 구문 나무에서 — env: 환경 읽기(environ · getenv · 동적 import), settings: 설정 · 걸음표 · 지휘 상태 모듈 import 나 설정 파일 이름."""
        tree = ast.parse(source)
        names, mods = set(), set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Attribute):
                names.add(n.attr)
            elif isinstance(n, ast.Name):
                names.add(n.id)
            elif isinstance(n, ast.Import):
                mods |= {a.name.split(".")[0] for a in n.names}
                names |= {(a.asname or a.name).split(".")[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                mods.add((n.module or "").split(".")[0])
                names |= {a.name for a in n.names}
        texts = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
        env = bool(names & {"environ", "environb", "getenv", "getenvb", "__import__", "import_module"} or mods & {"os", "importlib"})
        settings = bool(mods & {"repo_defaults", "walk_table", "conductor_state"} or any(".devbrew" in x for x in texts))
        return {"env": env, "settings": settings}

    def test_gate_table_reads_no_settings_or_environment(self):   # AC9 · F8 — 글자 부재가 아니라 구문 나무로 본다
        self.assertEqual(self.reads_outside((SCRIPTS / "human_lines.py").read_text(encoding="utf-8")), {"env": False, "settings": False})
        planted = {                                                       # 양성 대조 — 글자 부재 락이 놓치는 꼴을 탐침이 본다
            "from os import getenv\nGATES = getenv('X')\n": "env",
            "from os import environ as e\n": "env",
            "import os as o\nGATES = o.environ.get('X')\n": "env",
            "import importlib\nm = importlib.import_module('o' + 's')\n": "env",
            "m = __import__('o' + 's')\n": "env",
            "from repo_defaults import gate_on\n": "settings",
            "import walk_table as w\n": "settings",
            "import conductor_state\n": "settings",
            "P = '.devbrew.md'\n": "settings",
        }
        for src, axis in planted.items():
            self.assertTrue(self.reads_outside(src)[axis], src)
        self.assertTrue(self.reads_outside((SCRIPTS / "state_path.py").read_text(encoding="utf-8"))["env"])             # 실제 모듈로도
        self.assertTrue(self.reads_outside((SCRIPTS / "conductor_ledger.py").read_text(encoding="utf-8"))["settings"])

    def test_missing(self):
        spec, plan1 = self.approve(self.tip), self.approve(self.tip, H.KIND_PLAN, 1)
        self.assertEqual(self.miss([], "design"), [])
        none = self.miss([], "implement", 1)
        self.assertEqual(len(none), 2)
        self.assertTrue(none[0].startswith("`spec 승인` 줄이 없다") and 'record --human "spec 승인"' in none[0], none[0])
        self.assertTrue(none[1].startswith("`계획 검토` 줄이 없다(계획 1)"), none[1])
        self.assertEqual(self.miss([spec], "plan", 1), [])
        self.assertEqual(len(self.miss([spec], "implement", 1)), 1)
        self.assertEqual(self.miss([spec, plan1], "implement", 1), [])
        self.assertEqual(self.miss([spec, plan1], "review", 1), [])
        two = self.miss([spec, plan1], "implement", 2)                   # 계획 1 의 줄은 계획 2 를 열지 않는다
        self.assertEqual((len(two), "계획 2" in two[0]), (1, True))
        hand = "- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」"
        self.assertIn("근거 없음", self.miss([hand], "plan", 1)[0])
        self.assertIn("record --human", self.miss([hand], "plan", 1)[0])
        hand_plan = "- 계획 검토 · 2026-11-18 · 「계획대로 구현한다」"        # 근거 칸 없는 계획 검토 줄도 「줄이 없다」 로 감추지 않는다
        got = self.miss([spec, hand_plan], "implement", 1)
        self.assertEqual(len(got), 1, got)
        self.assertIn("`계획 검토` 줄이 지나지 못했다", got[0])
        self.assertIn("근거 없음", got[0])

    def test_skip_line_opens_only_its_gate(self):
        spec, plan1 = self.approve(self.tip), self.approve(self.tip, H.KIND_PLAN, 1)
        skip2 = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 2")
        self.assertEqual(self.miss([spec, skip2], "implement", 2), [])
        self.assertEqual(len(self.miss([spec, skip2], "implement", 1)), 1)       # 다른 관문은 그대로
        self.assertEqual(len(self.miss([skip2], "implement", 2)), 1)             # spec 승인은 그대로
        skip_spec = self.approve(self.tip, H.KIND_SKIP, gate="spec 승인")
        self.assertEqual(self.miss([skip_spec], "plan", 1), [])
        got, why = H.passed(self.scope(self.tip, (skip_spec,)), H.KIND_SPEC, None, True)
        self.assertEqual((got, why), (H.Passed("2026-11-18", True), None))
        self.assertEqual(H.passed(self.scope(self.tip, (spec,)), H.KIND_SPEC, None, True)[0], H.Passed("2026-11-18", False))
        self.assertEqual(H.passed(self.scope(self.tip, ()), H.KIND_SPEC, None, True), (None, H.NO_LINE))

    def test_collect_reads_every_tip_once(self):
        one = "- 결정 · 2026-11-18 · 「하나」"
        a = self.commit(TEAM.intent(JOB), INTENT + "\n" + one + "\n", "줄 하나")
        b = self.commit(TEAM.intent(JOB), INTENT + "\n" + one + "\n- 결정 · 2026-11-19 · 「둘」\n", "줄 둘")
        self.assertEqual(H.collect(self.git, TEAM, JOB, [a, b, a, self.c1]), ((one, "- 결정 · 2026-11-19 · 「둘」"), []))   # c1 에는 INTENT.md 가 없다
        broken = self.commit(TEAM.intent(JOB), "머리 없는 글\n", "깨진 INTENT")
        lines, notes = H.collect(self.git, TEAM, JOB, [broken, b, broken])
        self.assertEqual((len(lines), len(notes), broken[:8] in notes[0]), (2, 1, True))   # 같은 끝은 한 번만 읽고 한 번만 알린다

    def test_expected_lines_from_traces(self):   # J24 — human-check 가 「있어야 하는데 없는 줄」 을 찾는 표
        self.assertEqual(H.expected(False, [], [], []), [])
        self.assertEqual(H.expected(False, [], ["design-1.md"], []), [])
        self.assertEqual(H.expected(False, ["plan-1.md"], [], []), [("spec 승인", None, "plan-1.md 가 있다")])
        self.assertEqual(H.expected(False, ["plan-1.md", "plan-2.md"], ["plan-plan-1-1.md", "implement-plan-2-1.md", "review-plan-2-1.md"], []),
                         [("spec 승인", None, "plan-1.md 가 있다"), ("계획 검토", 2, "implement-plan-2-1.md 가 있다")])
        self.assertEqual(H.expected(False, [], [], ["implement-plan-1-2.md"]),
                         [("spec 승인", None, "implement-plan-1-2.md 의 받음 줄이 있다"), ("계획 검토", 1, "implement-plan-1-2.md 의 받음 줄이 있다")])
        self.assertEqual(H.expected(False, [], ["plan-plan-3-1.md"], []), [("spec 승인", None, "plan-plan-3-1.md 가 있다")])
        self.assertEqual(H.expected(True, [], [], []), [])
        self.assertEqual(H.expected(True, [], ["implement-1.md"], []), [("흐름 승인", None, "implement-1.md 가 있다")])
        self.assertEqual(H.expected(True, [], [], ["implement-1.md"]), [("흐름 승인", None, "implement-1.md 의 받음 줄이 있다")])

    def test_received_lines_follow_the_gate_table_by_stage(self):   # J24 · AC23 — 받음 줄도 결과 파일처럼 단계로 가른다
        self.assertEqual(H.expected(False, [], [], ["plan-plan-3-1.md"]), [("spec 승인", None, "plan-plan-3-1.md 의 받음 줄이 있다")])
        self.assertEqual(H.expected(False, [], [], ["design-1.md"]), [])
        self.assertEqual(H.expected(False, [], [], ["review-plan-2-1.md"]),
                         [("spec 승인", None, "review-plan-2-1.md 의 받음 줄이 있다"), ("계획 검토", 2, "review-plan-2-1.md 의 받음 줄이 있다")])
        self.assertEqual(H.expected(False, [], [], ["결과 아님.md"]), [])
        self.assertEqual(H.expected(False, [], ["plan-plan-3-1.md"], ["plan-plan-3-1.md", "implement-plan-3-1.md"]),
                         [("spec 승인", None, "plan-plan-3-1.md 가 있다"), ("계획 검토", 3, "implement-plan-3-1.md 의 받음 줄이 있다")])

    def test_gate_off_guidance_writes_by_text(self):   # §8 — 꺼져 있으면 질문 창 답이 아니라 글로 적는다
        off = self.miss([], "implement", 1, gate_on=False)
        at = TEAM.intent(JOB)                                                             # 과제 폴더 안 경로면 record 가 그 과제의 INTENT.md 에 쓴다
        self.assertEqual(off, ["`spec 승인` 줄이 없다 — 사람 줄 대조가 꺼져 있다 — 글로 적는다: "
                               "`conductor_ledger.py record --spec %s --approval --date <YYYY-MM-DD> --choice \"<고른 글>\"`" % at,
                               "`계획 검토` 줄이 없다(계획 1) — 사람 줄 대조가 꺼져 있다 — 글로 적는다: "
                               "`conductor_ledger.py record --spec %s --line \"계획 검토 · <YYYY-MM-DD> · 「<고른 글>」\"`" % at])
        flow = self.miss([], "implement", None, plain=True, gate_on=False)[0]
        self.assertIn('record --spec %s --line "흐름 승인 · ' % TEAM.intent(JOB), flow)
        on = self.miss([], "implement", 1)                                               # 양성 대조 — 켜져 있으면 질문 창 답에서만
        self.assertTrue(all("record --human" in x and "--line" not in x and "--approval" not in x for x in on), on)
        self.assertTrue(all("record --human" not in x for x in off + [flow]), off)

    def test_gate_off_malformed_spec_line_and_dateless_skip(self):
        bad = "- spec 승인 · 2026-11-1 · 「승인」"                                        # 정해진 꼴의 날짜가 어긋났다(approval_in 의 옛 규칙)
        got, why = H.passed(self.scope(self.tip, (bad,), False), H.KIND_SPEC, None, True)
        self.assertEqual(got, None)
        self.assertTrue(why.startswith("어긋남 — "), why)
        text = self.miss([bad], "plan", 1, gate_on=False)[0]
        self.assertTrue(text.startswith("`spec 승인` 줄이 지나지 못했다: 어긋남 — ") and "record --spec %s --approval --date <YYYY-MM-DD> --choice" % TEAM.intent(JOB) in text, text)
        skip_spec = "- 걸음 건너뜀 · 2026-11-18 · 「건너뛴다」 · spec 승인"
        self.assertEqual(H.passed(self.scope(self.tip, (bad, skip_spec), False), H.KIND_SPEC, None, True), (H.Passed("2026-11-18", True), None))
        dateless = "- 걸음 건너뜀 · 「건너뛴다」 · 계획 검토 plan 1"
        self.assertEqual(H.passed(self.scope(self.tip, (dateless,), False), H.KIND_PLAN, 1, True), (H.Passed("", True), None))
        self.assertEqual(H.passed(self.scope(self.tip, (dateless,), False), H.KIND_PLAN, 2, True), (None, H.NO_LINE))

    def test_collect_notes_a_tip_git_cannot_read(self):   # 없는 것과 읽지 못한 것은 다르다
        b = self.commit(TEAM.intent(JOB), INTENT + "\n- 결정 · 2026-11-19 · 「둘」\n", "줄")
        lines, notes = H.collect(self.git, TEAM, JOB, ["deadbeef", b, self.c1])      # git 이 「객체 이름이 아니다」 로 실패한다(경로 없음이 아니다)
        self.assertEqual((lines, len(notes)), (("- 결정 · 2026-11-19 · 「둘」",), 1))
        self.assertIn("deadbeef 의 결정 기록을 읽지 못했다", notes[0])
        lines, notes = H.collect(self.git, TEAM, JOB, ["deadbeef", b], names={"deadbeef": "feature/x", b: "feature/y"})
        self.assertEqual(len(notes), 1)
        self.assertTrue(notes[0].startswith("feature/x(deadbeef) 의 결정 기록을 읽지 못했다 — "), notes[0])

    def test_rerecord_tail_only_for_no_evidence_and_mismatch(self):
        real = self.approve(self.tip)
        c5 = self.commit(TEAM.design(JOB), DESIGN.replace("본문 하나", "본문 둘"), "승인 뒤 본문 고침")
        stale = H.missing(self.scope(c5, (real,)), "plan", 1, False, True)[0]
        self.assertTrue(stale.startswith("`spec 승인` 줄이 지나지 못했다: 낡음 — ") and "record --human" not in stale, stale)
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "/nonexistent/claude"}):
            unchecked = self.miss([real], "plan", 1)[0]
        self.assertTrue(unchecked.startswith("`spec 승인` 줄이 지나지 못했다: 확인 못 함 — ") and "record --human" not in unchecked, unchecked)
        hand = self.miss(["- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」"], "plan", 1)[0]          # 양성 대조
        self.assertTrue(hand.endswith('— 질문 창으로 승인받고 `conductor_ledger.py record --human "spec 승인"` 로 다시 적는다'), hand)

    def test_failing_skip_line_is_not_hidden_as_no_line(self):
        forged = self.approve(self.tip, H.KIND_SKIP, gate="계획 검토 plan 1")
        forged = re.sub("계획 검토 plan 1 · ", "spec 승인 · ", forged)               # 질문에 spec 승인 이 없다
        self.assertEqual(H.parse(forged).gate, "spec 승인")
        got, why = H.passed(self.scope(self.tip, (forged,)), H.KIND_SPEC, None, True)
        self.assertEqual((got, why), (None, "어긋남 — 그 질문에 관문 이름 spec 승인 이 없다"))
        self.assertTrue(self.miss([forged], "plan", 1)[0].startswith("`spec 승인` 줄이 지나지 못했다: 어긋남 — "))
        self.assertEqual(H.passed(self.scope(self.tip, ()), H.KIND_SPEC, None, True), (None, H.NO_LINE))   # 줄이 정말 없을 때만 「줄이 없다」

    def test_shallow_and_deep(self):
        spec = self.approve(self.tip)
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "/nonexistent/claude"}):
            self.assertEqual(self.miss([spec], "plan", 1, deep=False), [])
            self.assertIn("확인 못 함", self.miss([spec], "plan", 1, deep=True)[0])

    def test_plain_flow(self):
        flow = self.approve(self.tip, H.KIND_FLOW)
        self.assertEqual(self.miss([flow], "implement", None, plain=True), [])
        self.assertEqual(len(self.miss([self.approve(self.tip)], "implement", None, plain=True)), 1)
        self.assertIn("흐름 승인", self.miss([], "implement", None, plain=True)[0])

    def test_retry(self):
        retry = self.approve(self.tip, H.KIND_SKIP, gate="다시 시도 plan 1 시도 3")
        sc = self.scope(self.tip, (retry,))
        self.assertEqual([H.retry_open(sc, 1, 3, True), H.retry_open(sc, 1, 4, True), H.retry_open(sc, 2, 3, True), H.retry_open(sc, None, 3, True)],
                         [True, False, False, False])
        plain = self.approve(self.tip, H.KIND_SKIP, gate="다시 시도 구현 시도 3")
        self.assertTrue(H.retry_open(self.scope(self.tip, (plain,)), None, 3, True))
        self.assertTrue(self.miss([retry], "plan", 1)[0].startswith("`spec 승인` 줄이 없다"))   # 다시 시도 줄은 다른 관문을 열지 않는다
        forged = retry.replace(H.parse(retry).entry, "00000000-0000-4000-8000-00000000dead")   # 꼴은 맞고 근거의 항목을 지어낸 줄
        fsc = self.scope(self.tip, (forged,))
        self.assertFalse(H.retry_open(fsc, 1, 3, True))              # 연속 실패 멈춤은 근거까지 대조한 줄로만 풀린다
        self.assertTrue(H.retry_open(fsc, 1, 3, False))              # 양성 대조 — 꼴만 보면 같은 줄이 지난다

    def test_gate_off_looks_only_for_lines(self):
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "/nonexistent/claude"}):
            self.assertEqual(len(self.miss([], "implement", 1, gate_on=False)), 2)
            lines = ["- spec 승인 · 2026-11-18 · 「승인」", "- 계획 검토 · 2026-11-18 · 「좋다」"]
            self.assertEqual(self.miss(lines, "implement", 7, gate_on=False), [])
            self.assertEqual(self.miss(lines[:1], "plan", 1, gate_on=False), [])
            self.assertEqual(len(self.miss(lines[:1], "implement", 1, gate_on=False)), 1)
            skip = "- 걸음 건너뜀 · 2026-11-18 · 「건너뛴다」 · 계획 검토 plan 1"
            self.assertEqual(self.miss([lines[0], skip], "implement", 1, gate_on=False), [])
            self.assertEqual(len(self.miss([lines[0], skip], "implement", 2, gate_on=False)), 1)
            self.assertEqual(self.miss(["- 흐름 승인 · 2026-11-18 · 「설계 없이 진행」"], "implement", None, plain=True, gate_on=False), [])
            self.assertTrue(H.retry_open(self.scope(self.tip, ("- 걸음 건너뜀 · 2026-11-18 · 「다시 시도한다」 · 다시 시도 plan 1 시도 3",), False), 1, 3, True))
            self.assertEqual(len(self.miss(lines, "implement", 1, gate_on=True)), 2)   # 양성 대조 — 켜면 같은 줄이 지나지 못한다


class ScopeSites(unittest.TestCase):   # 설계 §2.2 · AC14 — 대조 판정이 도는 자리마다 표지 세션 이력을 싣는다
    SITES = {"conductor_ledger.py": 3, "team_status.py": 1}   # 자리마다의 `Scope(` 호출 수 — 더하거나 옮기면 이 원장도 고친다

    @staticmethod
    def bare(src: str) -> list:
        """`<무엇>.Scope(` 호출 가운데 위치 인자가 7개가 아니고 `sessions=` 키워드도 없는 것의 줄 번호."""
        return [n.lineno for n in ast.walk(ast.parse(src))
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "Scope"
                and len(n.args) != 7 and not any(k.arg == "sessions" for k in n.keywords)]

    @staticmethod
    def calls(src: str) -> int:
        return sum(1 for n in ast.walk(ast.parse(src))
                   if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "Scope")

    def test_every_production_scope_carries_sessions(self):   # 한 자리만 옛 판정(줄의 세션만)으로 남지 않게
        self.assertEqual(self.bare("HL.Scope(a, b, c, d, e, f)\n"), [1])   # 양성 대조 — 이력 없는 꼴은 걸린다
        self.assertEqual(self.bare("x = 1\nhuman_lines.Scope(a, b, c, d, e, f, sessions=None if 0 else s)\n"), [])
        self.assertEqual(self.bare("HL.Scope(a, b, c, d, e, f, g)\nHL.Scope(a, b, c, d, sessions=s)\n"), [])
        found, bad = {}, {}
        for path in sorted(SCRIPTS.glob("*.py")):
            src = path.read_text(encoding="utf-8")
            n = self.calls(src)
            if n:
                found[path.name] = n
            if self.bare(src):
                bad[path.name] = self.bare(src)
        self.assertEqual(found, self.SITES)
        self.assertEqual(bad, {})


if __name__ == "__main__":
    unittest.main()
