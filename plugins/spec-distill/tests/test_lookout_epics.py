#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_epics.py — 로드맵 · 에픽에 얹는 것(Lookout AC1 의 로드맵 · 에픽 칸, AC25).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_epics.py
"""
from __future__ import annotations

import contextlib
import copy
import importlib
import io
import os
import shutil
import subprocess
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import (ALPHA, BETA, ENV, ROADMAPS, SID, StateRepoCopy, rm,  # noqa: E402
                                      roadmap_text)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import conductor_state as cs  # noqa: E402
import roadmap_status as RS  # noqa: E402
import control_plane as cp  # noqa: E402
import lookout_epics as le  # noqa: E402
from state_path import state_root  # noqa: E402

BUNDLE = ROADMAPS + BETA + "/B1.md"
SPEC = "docs/superpowers/specs/2026-01-03-b1-design.md"
PLAN = "docs/superpowers/plans/2026-01-06-b1.md"
SPEC_A1 = "docs/superpowers/specs/2026-01-07-a1-design.md"
T_SPEC, T_APPROVE, T_PLAN = "2026-01-04T10:00:00+09:00", "2026-01-05T10:00:00+09:00", "2026-01-06T10:00:00+09:00"
ORIGIN = "https://github.com/o/r.git"
# 설정만 읽고 객체에 닿지 않는 git — origin 주소(`gh_repo._origin_url`). 빠진 객체를 받아 올 일이 없다.
CONFIG_ONLY = ("remote",)
HANG = 20   # 가짜 `git grep` 이 멈춰 있는 초 — 로드맵 문서 몫(시험에서는 2초)보다 훨씬 길다


def git_verb(argv: list) -> str:
    """git 명령줄의 하위 명령 — 앞의 `-c <값>` · `-C <폴더>` 는 건너뛴다."""
    rest = argv[1:]
    while rest and rest[0] in ("-c", "-C"):
        rest = rest[2:]
    return rest[0] if rest else ""


def spec_text(bundle: str, record: str = "") -> str:
    return "---\nsource_intent: %s\n---\n\n# 설계\n\n## 지휘 기록\n\n%s" % (bundle, record)


def gh_pr(number: int, state: str, branch: str = "feature/b1", base: str = "trunk", cross: bool = False) -> dict:
    return {"number": number, "state": state, "opened_at": "2026-02-0%dT00:00:00Z" % (number % 9 + 1),
            "merged_at": "2026-03-01T00:00:00Z" if state == "merged" else None,
            "url": "https://github.com/o/r/pull/%d" % number, "branch": branch, "base": base, "cross_repo": cross}


def cache_row(number: str, state: str, branch: str = "feature/b1", base: str = "trunk", cross: str = "아니오") -> dict:
    return {"브랜치": branch, "번호": number, "상태": state, "확인한 때": "2026-02-01 10:00", "headRefOid": "a" * 40,
            "교차 레포": cross, "baseRefName": base, "mergeCommit": "-", "쓴 세션": SID}


def epic_row(number: str, epic: str = "B1", branch: str = "feature/b1") -> dict:
    return {"에픽": epic, "브랜치": branch, "번호": number, "적은 때": "2026-02-01 10:00", "쓴 세션": SID}


class Epics(StateRepoCopy):
    """BETA 에 묶음 B1.md, feature/b1 에 스펙(둘째 커밋이 승인 줄) · 계획. origin 주소는 끝에 GitHub 꼴로 바꾼다(R10)."""

    def build(self):
        super().build()
        beta = roadmap_text("베타 — 로드맵", self.BETA_BLOCKS).replace(
            "# 베타 — 로드맵\n", "# 베타 — 로드맵\n\n관련 이슈 #337 · https://github.com/o/r/issues/41 · "
            "남의 레포 https://github.com/x/y/issues/5\n")
        self.put({rm(BETA): beta,
                  BUNDLE: ("---\ntype: epic-bundle\nepic: B1\nroadmap: %s\nsource_brief: b.md\nids: [C1]\n---\n\n# B1\n\n"
                           "## 7. 인터페이스\n\n- 받는 것: 없음\n- 넘기는 것: 현황 자료\n" % rm(BETA))})
        self.g("checkout", "-q", "-b", "feature/b1", "trunk")
        self.commit_at(T_SPEC, {SPEC: spec_text(BUNDLE)})
        self.commit_at(T_APPROVE, {SPEC: spec_text(BUNDLE, "- spec 승인 · 2026-01-05 · 승인\n")})
        self.commit_at(T_PLAN, {PLAN: ("# 계획\n\n**Spec:** `%s`\n\n### Task 1: 가\n\n```\n### Task 9: 가짜\n```\n\n"
                                       "### Task 2: 나\n" % SPEC)})
        self.g("push", "-q", "origin", "feature/b1")
        self.b1_tip = self.g("rev-parse", "HEAD")
        self.g("checkout", "-q", "trunk")
        self.g("remote", "set-url", "origin", ORIGIN)   # 뒤로는 push 하지 않는다 — 수집기는 원격을 부르지 않는다

    def commit_at(self, when: str, files: dict) -> None:
        for rel, text in files.items():
            (self.w / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.w / rel).write_text(text, encoding="utf-8")
        self.g("add", *files)
        subprocess.run(["git", "commit", "-qm", "docs: " + when], cwd=str(self.w), check=True, capture_output=True,
                       env=dict(ENV, GIT_COMMITTER_DATE=when, GIT_AUTHOR_DATE=when))

    def atlas(self):
        return cp.atlas(str(self.w), cp.Deadline(cp.SHOW_BUDGET))

    def report(self, atlas, rel=rm(BETA)):
        return dict((p, r) for p, r in atlas["items"])[rel]

    def entry(self, rel=rm(BETA), gh=None, atlas=None, machine=None):
        atlas = atlas or self.atlas()
        report = self.report(atlas, rel)
        if machine is not None:
            report["machine"] = machine
        return le.roadmap_entry(str(self.w), rel, report, atlas, state_root(str(self.w)), gh, cp.Deadline(cp.SHOW_BUDGET))

    def epic(self, rel=rm(BETA), bid="B1", **kw):
        item, _problems = self.entry(rel, **kw)
        return next(e for e in item["epics"] if e["id"] == bid)

    # ── 계획이 정한 테스트 ──

    def test_epic_fields(self):
        atlas = self.atlas()
        block = next(b for b in self.report(atlas)["blocks"] if b["id"] == "B1")
        e = self.epic(atlas=atlas)
        self.assertEqual((e["intent"], e["does"], e["does_not"], e["receives"], e["gives"]),
                         ("가", ["x"], ["y"], [], ["현황 자료"]))
        self.assertEqual(e["plans"][0]["tasks"], [{"n": 1, "title": "가"}, {"n": 2, "title": "나"}])
        self.assertEqual((e["stage"], e["reason"]), (block["stage"], block["reason"]))
        self.assertEqual(e["stage"], "계획")   # 양성 대조 — 스펙 · 계획이 있는 블록을 읽었다
        self.assertEqual((e["title"], e["deps"], e["bundle"], e["total"]), ("라", [], BUNDLE, 1))
        self.assertEqual(e["branches"], [{"branch": "feature/b1", "tip": self.b1_tip}])
        self.assertEqual((e["spec"]["path"], e["plans"][0]["path"]), (SPEC, PLAN))

    def test_times_come_from_git(self):
        e = self.epic()
        self.assertEqual((e["spec"]["first_commit_at"], e["spec"]["approved_at"]), (T_SPEC, T_APPROVE))
        self.assertNotEqual(e["spec"]["first_commit_at"], e["spec"]["approved_at"])
        self.assertEqual(e["plans"][0]["first_commit_at"], T_PLAN)
        self.g("checkout", "-q", "-b", "feature/a1", "trunk")   # 승인 줄이 없는 스펙
        self.commit_at(T_SPEC, {SPEC_A1: spec_text(ROADMAPS + ALPHA + "/A1.md", "- 설계 대화 · 2026-01-04\n")})
        self.g("checkout", "-q", "trunk")
        a1 = self.epic(rm(ALPHA), "A1")
        self.assertEqual(a1["spec"]["path"], SPEC_A1)
        self.assertEqual(a1["spec"]["first_commit_at"], T_SPEC)
        self.assertIsNone(a1["spec"]["approved_at"])

    def test_conductor_session(self):
        self.claim(BETA)
        self.assertEqual(self.entry()[0]["conductor_session"], SID)
        self.assertIsNone(self.entry(rm(ALPHA))[0]["conductor_session"])

    def test_recorded_number_wins(self):   # AC25
        gh = {"by_number": {7: gh_pr(7, "open")}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}, "issues": {}}
        e = self.epic(gh=gh, machine={"PR": [], cs.EPIC_PR: [epic_row("#7")]})
        self.assertEqual([p["number"] for p in e["prs"]], [7])
        self.assertEqual((e["prs"][0]["state"], e["merged"]), ("open", 0))

    def test_branch_rule_filters_fork_and_other_base(self):   # AC25
        gh = {"by_number": {}, "issues": {},
              "by_branch": {"feature/b1": [gh_pr(3, "merged"), gh_pr(4, "merged", cross=True), gh_pr(5, "merged", base="dev")]}}
        e = self.epic(gh=gh, machine={"PR": [], cs.EPIC_PR: []})
        self.assertEqual(e["prs"], [{k: gh_pr(3, "merged")[k] for k in ("number", "state", "opened_at", "merged_at", "url", "branch")}])
        self.assertEqual((e["merged"], e["total"]), (1, 1))

    def test_without_github_uses_cache_rows(self):
        e = self.epic(machine={"PR": [cache_row("#3", "머지됨")], cs.EPIC_PR: []})
        self.assertEqual(e["prs"], [{"number": 3, "state": "merged", "opened_at": None, "merged_at": None, "url": None,
                                     "branch": "feature/b1"}])
        self.assertEqual(e["merged"], 1)

    def test_cache_rows_filter_fork_and_other_base(self):   # AC25 — PR 캐시 갈래
        """GitHub 을 묻지 않을 때도 귀속은 같은 레포 · 기본 브랜치로 연 PR 뿐이다. 같은 규칙이 `control_plane.pr_fact` 에도 따로
        적혀 있다 — 한쪽을 바꾸면 다른 쪽도 본다."""
        rows = [cache_row("#3", "머지됨"), cache_row("#4", "머지됨", cross="예"), cache_row("#5", "머지됨", base="dev")]
        e = self.epic(machine={"PR": rows, cs.EPIC_PR: []})
        self.assertEqual(([p["number"] for p in e["prs"]], e["merged"]), ([3], 1))

    def test_unknown_default_branch_attributes_nothing(self):
        atlas = self.atlas()
        atlas["default_branch"] = None
        gh = {"by_number": {}, "issues": {}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}}
        e = self.epic(atlas=atlas, gh=gh, machine={"PR": [cache_row("#3", "머지됨")], cs.EPIC_PR: []})
        self.assertEqual((e["prs"], e["merged"]), ([], 0))
        e = self.epic(atlas=atlas, machine={"PR": [cache_row("#3", "머지됨")], cs.EPIC_PR: []})   # GitHub 없이도
        self.assertEqual((e["prs"], e["merged"]), ([], 0))

    def test_wanted(self):
        branches, numbers, issues = le.wanted(str(self.w), self.atlas(), cp.Deadline(cp.SHOW_BUDGET))
        self.assertEqual(issues, [41, 337])          # 남의 레포 주소(x/y#5)는 들지 않는다(R10)
        self.assertIn("feature/b1", branches)
        self.assertIn("feature/a1", branches)        # ALPHA 의 브랜치도 — 로드맵마다 모은다

    # ── 더한 테스트(컨트롤러 판정 R1 · R9 – R12) ──

    def test_unknown_default_branch_still_takes_the_recorded_number(self):   # R11 — 위 테스트의 짝
        atlas = self.atlas()
        atlas["default_branch"] = None
        gh = {"by_number": {7: gh_pr(7, "merged")}, "issues": {}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}}
        e = self.epic(atlas=atlas, gh=gh, machine={"PR": [], cs.EPIC_PR: [epic_row("#7")]})
        self.assertEqual(([p["number"] for p in e["prs"]], e["merged"]), ([7], 1))

    def test_recorded_number_without_github_reads_the_cache_row(self):
        machine = {"PR": [cache_row("#3", "머지됨"), cache_row("#7", "닫힘")], cs.EPIC_PR: [epic_row("#7")]}
        self.assertEqual([(p["number"], p["state"]) for p in self.epic(machine=machine)["prs"]], [(7, "closed")])
        machine = {"PR": [cache_row("#3", "머지됨")], cs.EPIC_PR: [epic_row("#7")]}   # 캐시에 그 번호가 없다
        e = self.epic(machine=machine)
        self.assertEqual([(p["number"], p["state"]) for p in e["prs"]], [(7, "unknown")])
        self.assertEqual(e["merged"], 0)

    def test_wanted_collects_recorded_numbers(self):
        atlas = self.atlas()
        self.report(atlas)["machine"] = {"PR": [], cs.EPIC_PR: [epic_row("#7")]}
        _b, numbers, _i = le.wanted(str(self.w), atlas, cp.Deadline(cp.SHOW_BUDGET))
        self.assertEqual(numbers, [7])

    def test_wanted_without_default_commit(self):   # R9 — 문서를 읽지 못하면 이슈 번호는 없고 브랜치는 그대로
        atlas = self.atlas()
        atlas["default_commit"] = None
        branches, _n, issues = le.wanted(str(self.w), atlas, cp.Deadline(cp.SHOW_BUDGET))
        self.assertEqual(issues, [])
        self.assertIn("feature/b1", branches)

    def test_issue_links_need_the_origin_repo(self):   # R10 — origin 이 GitHub 꼴이 아니면 주소의 번호는 세지 않는다
        self.g("remote", "set-url", "origin", "file:///nowhere/o.git")
        _b, _n, issues = le.wanted(str(self.w), self.atlas(), cp.Deadline(cp.SHOW_BUDGET))
        self.assertEqual(issues, [337])

    def test_issue_links_compare_the_host_as_github_does(self):   # origin 이 www 여도 origin_repo 는 github.com 이다
        links = ("https://www.github.com/o/r/issues/6 https://github.com/o/r/issues/7 https://WWW.GitHub.com/O/R/issues/8 "
                 "https://github.com.example.org/o/r/issues/9 https://evilgithub.com/o/r/issues/10 https://ghe.example.org/o/r/issues/11")
        with mock.patch.object(le.gh_repo, "_origin_url", return_value="https://www.github.com/o/r\n"):
            le.origin_slug.cache_clear()
            self.addCleanup(le.origin_slug.cache_clear)
            repo = le.origin_repo("/www-origin")
        self.assertEqual(le.doc_issue_numbers(links, repo), [6, 7, 8])
        self.assertEqual(le.doc_issue_numbers(links, ("ghe.example.org", "o", "r")), [11])

    def test_roadmap_issues_come_from_its_document(self):   # R1
        found = {n: {"number": n, "title": "t%d" % n, "state": "OPEN", "url": "https://github.com/o/r/issues/%d" % n}
                 for n in (5, 41, 337)}
        self.assertEqual(self.entry(gh={"by_number": {}, "by_branch": {}, "issues": found})[0]["issues"],
                         [found[41], found[337]])
        only = {337: found[337]}   # GitHub 이 주지 않은 번호는 뺀다
        self.assertEqual(self.entry(gh={"by_number": {}, "by_branch": {}, "issues": only})[0]["issues"], [found[337]])
        self.assertEqual(self.entry()[0]["issues"], [])
        self.assertEqual(self.entry(rm(ALPHA), gh={"by_number": {}, "by_branch": {}, "issues": found})[0]["issues"], [])

    def test_roadmap_head(self):   # R12 — 제목은 문서의 첫 `# ` 줄
        item, _p = self.entry()
        self.assertEqual((item["key"], item["title"], item["path"], item["source_brief"]),
                         (BETA, "베타 — 로드맵", rm(BETA), "b.md"))
        self.assertEqual([e["id"] for e in item["epics"]], ["B1"])

    def test_unchecked_report_carries_its_reason(self):
        atlas = self.atlas()
        report = self.report(atlas)
        self.assertEqual(report["exit"], 3)   # 픽스처의 brief(b.md)가 없다
        item, problems = self.entry(atlas=atlas)
        self.assertEqual([e["id"] for e in item["epics"]], ["B1"])   # 읽힌 칸은 싣는다
        self.assertEqual([(p, r) for p, r, _why in problems], [("roadmap", rm(BETA))])
        self.assertIn("b.md", problems[0][2])
        fine = copy.deepcopy(atlas)
        self.report(fine)["exit"] = 1   # 짝 — 검사할 수 있는 보고서면 사유가 없다
        self.assertEqual(self.entry(atlas=fine)[1], [])

    # ── 리뷰 1차 고침(R13 · I2) ──

    def merge_b1(self):
        """feature/b1 을 trunk 에 머지하고 origin/trunk 를 로컬에서 옮긴다(origin 주소가 GitHub 꼴이라 push 하지 않는다).
        같은 스펙 경로를 글로만 적은 다른 계획도 기본 브랜치에 둔다 — `**Spec:**` 가 다른 스펙이라 그 에픽의 계획이 아니다."""
        self.g("merge", "-q", "--no-ff", "-m", "Merge pull request #7 from o/feature/b1", "feature/b1")
        self.commit_at(T_PLAN, {"docs/superpowers/plans/2026-01-08-other.md":
                                "# 딴 계획\n\n**Spec:** `docs/superpowers/specs/other.md`\n\n%s 를 본떴다\n\n### Task 1: 딴\n" % SPEC})
        self.g("update-ref", "refs/remotes/origin/trunk", "HEAD")

    def test_merged_epic_plans_come_from_the_default_commit(self):   # R13 — 끝난 에픽도 계획 · 태스크를 싣는다
        self.merge_b1()
        atlas = self.atlas()
        block = next(b for b in self.report(atlas)["blocks"] if b["id"] == "B1")
        self.assertEqual((block["stage"], block["plans"], block["tip"]), ("머지됨", [], None))   # 전제 — 상태 계산은 계획을 내지 않는다
        item, problems = self.entry(atlas=atlas)
        e = item["epics"][0]
        self.assertEqual(e["plans"], [{"path": PLAN, "first_commit_at": T_PLAN,
                                       "tasks": [{"n": 1, "title": "가"}, {"n": 2, "title": "나"}]}])
        self.assertEqual((e["stage"], e["spec"]["approved_at"]), ("머지됨", T_APPROVE))
        self.assertEqual([p for p in problems if p[0] == "epic"], [])

    def test_merged_epic_plan_search_stays_inside_the_docs_budget(self):   # 끝난 에픽의 계획 찾기도 로드맵 문서 몫의 마감 안
        self.merge_b1()
        atlas = self.atlas()   # 지도는 진짜 git 으로 미리 — 아래 가짜 git 은 이 프로세스의 수집기 몫만 탄다
        fake = self.t / "hang-bin"
        fake.mkdir()
        (fake / "git").write_text('#!/bin/sh\n[ "$1 $2 $3" = "-c core.quotePath=false grep" ] && exec sleep %d\n'
                                  'exec "%s" "$@"\n' % (HANG, shutil.which("git")), encoding="utf-8")
        (fake / "git").chmod(0o755)
        lc = importlib.import_module("lookout_collect")
        with mock.patch.object(lc.cp, "atlas", return_value=atlas), mock.patch.object(lc, "DOCS_BUDGET", 2.0), \
                mock.patch.object(lc.ls, "list_sessions", return_value=[]), \
                mock.patch.dict(os.environ, {"PATH": str(fake) + os.pathsep + os.environ["PATH"]}):
            start = time.monotonic()
            out = lc.collect([str(self.w)], github=False)
            took = time.monotonic() - start
        self.assertLess(took, HANG / 2, "마감(2초)을 넘긴 git grep 을 기다렸다")
        self.assertEqual([r["path"] for r in out["repos"][0]["roadmaps"]], [rm(ALPHA)])   # 앞 로드맵은 그대로 나온다
        beta = [p for p in out["problems"] if p["part"] == "roadmap" and p["ref"] == rm(BETA)]
        self.assertEqual(len(beta), 1, out["problems"])
        self.assertTrue(beta[0]["reason"].startswith("로드맵을 읽다가 멈췄다 — TimedOut"), beta)

    def test_deadline_git_answers_like_roadmap_status_git(self):   # 마감만 더했다 — 같은 인자에 같은 (rc, 출력, 오류)
        plain, bounded = RS.Git(str(self.w)), le._DeadlineGit(str(self.w), cp.Deadline(30))
        calls = [("grep", "-l", "-z", "-F", "-e", SPEC, "feature/b1", "--", "docs/superpowers/plans"),   # 맞음
                 ("grep", "-l", "-z", "-F", "-e", "없는 글", "feature/b1", "--", "docs"),                 # 맞는 것 없음(rc 1)
                 ("grep", "-l", "-e", "x", "no-such-rev", "--", "docs"),                                  # 실패 — 오류 글
                 ("cat-file", "blob", "feature/b1:" + PLAN)]
        for args in calls:
            got, want = bounded.run_err(*args), plain.run_err(*args)
            self.assertEqual(got, want, args)
        self.assertEqual([plain.run_err(*a)[0] for a in calls], [0, 1, 128, 0])   # 양성 대조 — 갈래가 다 나왔다
        self.assertTrue(plain.run_err(*calls[2])[2].strip())                     # 오류 글이 있는 갈래
        for git in (plain, bounded):   # 허용 밖 하위 명령은 둘 다 거절(변이로 허용 목록이 빠져도 바깥에 나가지 않는 명령으로 잰다)
            with self.assertRaises(RuntimeError):
                git.run_err("status", "--porcelain")

    def test_plan_search_stops_when_cat_file_cannot_start(self):   # 띄우지 못한 git 은 「계획 없음」 이 아니다
        self.merge_b1()
        atlas = self.atlas()   # 지도는 진짜 git 으로 미리 — 아래 가짜는 이 프로세스의 수집기 몫만 탄다
        real = subprocess.Popen

        def popen(argv, *a, **k):   # 시스템 경계(프로세스 띄우기)만 가짜 — grep 은 띄우고 cat-file 은 띄우지 못한다
            if "cat-file" in argv:
                raise FileNotFoundError(2, "No such file or directory", "git")
            return real(argv, *a, **k)

        lc = importlib.import_module("lookout_collect")
        commit, plans_dir = atlas["default_commit"], self.report(atlas)["settings"]["plans_dir"]
        with mock.patch.object(subprocess, "Popen", popen):
            self.assertIn(PLAN, RS.Git(str(self.w)).grep_files(commit, SPEC, plans_dir))   # 전제 — grep 은 된다
            for git in (RS.Git(str(self.w)), le._DeadlineGit(str(self.w), cp.Deadline(30))):   # 물려받은 blob 도 같이
                with self.assertRaisesRegex(RuntimeError, "git 을 실행하지 못했다", msg=type(git).__name__):
                    git.blob(commit, PLAN)
            with mock.patch.object(lc.cp, "atlas", return_value=atlas), \
                    mock.patch.object(lc.ls, "list_sessions", return_value=[]):
                out = lc.collect([str(self.w)], github=False)
        self.assertEqual([r["path"] for r in out["repos"][0]["roadmaps"]], [rm(ALPHA)])   # 앞 로드맵은 그대로 나온다
        beta = [p for p in out["problems"] if p["part"] == "roadmap" and p["ref"] == rm(BETA)]
        self.assertEqual(len(beta), 1, out["problems"])
        self.assertTrue(beta[0]["reason"].startswith("로드맵을 읽다가 멈췄다 — RuntimeError: git 을 실행하지 못했다"), beta)

    def test_deadline_git_stops_like_roadmap_status_git_when_git_cannot_start(self):   # 띄우지 못하면 둘 다 같은 예외
        def no_git(*_a, **_k):
            raise FileNotFoundError(2, "No such file or directory", "git")

        with mock.patch.object(subprocess, "Popen", no_git):
            got = []
            for git in (RS.Git(str(self.w)), le._DeadlineGit(str(self.w), cp.Deadline(30))):
                with self.assertRaises(RuntimeError) as caught:
                    git.grep_files("trunk", SPEC, "docs")
                got.append((str(caught.exception), git.failures))
        self.assertEqual(got[1], got[0])
        self.assertTrue(got[0][0].startswith("git 을 실행하지 못했다"), got)

    def test_merged_epic_without_plans_folder_says_so(self):   # R13 — 계획 자리를 모르면 빈 목록과 사유
        self.merge_b1()
        atlas = self.atlas()
        self.report(atlas)["settings"] = None
        item, problems = self.entry(atlas=atlas)
        self.assertEqual(item["epics"][0]["plans"], [])
        self.assertEqual([(p, r) for p, r, _w in problems if p == "epic"], [("epic", "%s B1" % rm(BETA))])

    def test_broken_machine_state_attributes_nothing(self):   # I2 — AC25: 적힌 번호를 확인하지 못했으면 귀속하지 않는다
        gh = {"by_number": {}, "issues": {}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}}
        atlas = self.atlas()
        report = self.report(atlas)
        report["machine"], report["machine_error"] = None, "3줄: 읽지 못한 줄 'x'"
        item, problems = self.entry(atlas=atlas, gh=gh)
        self.assertEqual((item["epics"][0]["prs"], item["epics"][0]["merged"]), ([], 0))
        self.assertIn(("roadmap", rm(BETA), cp.machine_error_line("3줄: 읽지 못한 줄 'x'")), problems)
        report["machine"], report["machine_error"] = {"PR": [], cs.EPIC_PR: []}, None   # 짝 — 읽은 빈 상태면 브랜치 규칙
        item, problems = self.entry(atlas=atlas, gh=gh)
        self.assertEqual([p["number"] for p in item["epics"][0]["prs"]], [3])
        self.assertFalse([p for p in problems if "기계 상태" in p[2]])

    # ── `prs_read` — 이번 수집에서 그 에픽의 모든 브랜치의 PR 답을 받아 귀속까지 했는가(결정 B49) ──

    def test_prs_read_needs_an_answer_for_every_branch(self):
        """두 브랜치 에픽 하나 — a 는 적힌 번호(#7), b 는 브랜치 규칙. 답이 「그런 PR 없음」 이어도 받은 것이다."""
        machine = {"PR": [cache_row("#7", "머지됨", branch="a"), cache_row("#8", "머지됨", branch="b")],
                   cs.EPIC_PR: [epic_row("#7", branch="a")]}

        def read(by_number, by_branch, base="trunk", rows=machine):
            gh = {"by_number": by_number, "by_branch": by_branch, "issues": {}}
            return le.epic_prs("B1", ["a", "b"], rows, gh, base)[1]

        seven, eight = gh_pr(7, "merged", branch="a"), gh_pr(8, "merged", branch="b")
        cases = [
            ("모두 받음", ({7: seven}, {"a": [], "b": [eight]}), True),
            ("번호를 찾지 못했다는 답 · 빈 목록", ({7: None}, {"b": []}), True),
            ("적힌 번호의 답이 없다", ({}, {"a": [seven], "b": [eight]}), False),
            ("한 브랜치의 답이 없다", ({7: seven}, {"a": []}), False),
            ("아무 답도 없다", ({}, {}), False),
            ("기본 브랜치를 모르면 귀속하지 못한다", ({7: seven}, {"a": [], "b": [eight]}, None), False),
        ]
        for name, args, want in cases:
            with self.subTest(name):
                self.assertIs(read(*args), want)
        both = dict(machine, **{cs.EPIC_PR: [epic_row("#7", branch="a"), epic_row("#8", branch="b")]})
        self.assertIs(read({7: seven, 8: eight}, {}, None, both), True)   # 적힌 번호는 기본 브랜치를 몰라도 귀속한다
        self.assertIs(le.epic_prs("B1", ["a", "b"], machine, None, "trunk")[1], False)   # GitHub 을 묻지 않았다
        later = {"by_number": {7: seven}, "by_branch": {}}
        self.assertIs(le.epic_prs("B1", ["b", "a"], machine, later, "trunk")[1], False)   # 뒤 브랜치의 답이 앞의 빈 답을 덮지 않는다
        cut = {"by_number": {7: seven}, "by_branch": {"b": [eight]}, "branch_more": ["b"]}   # b 의 PR 이 한 쪽에 다 들어오지 않았다
        prs, got = le.epic_prs("B1", ["a", "b"], machine, cut, "trunk")
        self.assertEqual(([p["number"] for p in prs], got), ([7, 8], False))
        self.assertIs(le.epic_prs("B1", ["a", "b"], machine, dict(cut, branch_more=["a"]), "trunk")[1], True)   # a 는 적힌 번호로 읽었다
        self.assertIs(le.epic_prs("B1", [], machine, {"by_number": {}, "by_branch": {}}, "trunk")[1], True)   # 물을 브랜치가 없다
        self.assertIs(le.epic_prs("B1", [], machine, None, "trunk")[1], False)

    def test_prs_read_ignores_reasons_that_are_not_about_prs(self):
        gh = {"by_number": {}, "issues": {}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}}
        with mock.patch.object(le.cs, "holder", side_effect=cs.MachineError("표지가 깨졌다")):
            item, problems = self.entry(gh=gh, machine={"PR": [], cs.EPIC_PR: []})
        self.assertTrue([p for p in problems if "지휘 표지" in p[2]], problems)   # 양성 대조 — 표지를 읽지 못했다
        self.assertIs(item["epics"][0]["prs_read"], True)
        atlas = self.atlas()
        report = self.report(atlas)
        report["machine"], report["machine_error"] = None, "3줄: 읽지 못한 줄 'x'"   # 짝 — 리더의 기록이면 거짓이다
        self.assertIs(self.entry(atlas=atlas, gh=gh)[0]["epics"][0]["prs_read"], False)

    def test_prs_read_of_an_unknown_stage_follows_its_branches(self):
        """단계가 「알 수 없음」 이어도 브랜치를 아는 블록은 답을 받은 대로다 — 모르는 것은 브랜치 목록까지 빈 블록뿐이다."""
        gh = {"by_number": {}, "issues": {}, "by_branch": {"feature/b1": [gh_pr(3, "merged")]}}
        atlas = self.atlas()
        block = self.report(atlas)["blocks"][0]
        for stage, branches, want in (("알 수 없음", ["feature/b1"], (True, 1, 1)), ("알 수 없음", [], (False, 0, 0)),
                                      ("준비", [], (True, 0, 0))):
            with self.subTest(stage=stage, branches=branches):
                block.update(stage=stage, branches=branches)
                got = self.entry(atlas=atlas, gh=gh, machine={"PR": [], cs.EPIC_PR: []})[0]["epics"][0]
                self.assertEqual((got["prs_read"], got["merged"], got["total"]), want)

    # ── 마지막 리뷰의 고침 ──

    def lose(self, commit: str, path: str):
        """그 커밋에 있는 파일의 본문 객체만 지운다 — 목록에는 있는데 읽지 못하는 파일이 된다."""
        blob = self.g("rev-parse", "%s:%s" % (commit, path))
        (self.w / ".git" / "objects" / blob[:2] / blob[2:]).unlink()

    def epic_problems(self, atlas, rel=rm(BETA)):
        item, problems = self.entry(rel, atlas=atlas)
        return item["epics"][0], [p for p in problems if p[0] == "epic"]

    def test_partial_clone_does_not_fetch_the_missing_blob(self):   # 설계 §3 · §11 — 수집기는 원격을 받아 오지 않는다
        pc = self.partial_clone("pc")
        self.g("checkout", "-q", "feature/b1", repo=pc)   # 끝 커밋의 blob 만 받는다 — 승인 전 스펙 판은 원격에만 있다
        self.g("checkout", "-q", "trunk", repo=pc)
        before = self.g("rev-parse", "feature/b1~2:" + SPEC)
        self.assertFalse(self.has_object(pc, before))   # 전제
        atlas = cp.atlas(str(pc), cp.Deadline(cp.SHOW_BUDGET))
        report = dict((p, r) for p, r in atlas["items"])[rm(BETA)]
        item, problems = le.roadmap_entry(str(pc), rm(BETA), report, atlas, state_root(str(pc)), None,
                                          cp.Deadline(cp.SHOW_BUDGET))
        e = next(e for e in item["epics"] if e["id"] == "B1")
        self.assertEqual((e["spec"]["path"], e["spec"]["first_commit_at"]), (SPEC, T_SPEC))   # 양성 대조 — 스펙을 찾아 읽었다
        self.assertIsNone(e["spec"]["approved_at"])   # 승인 줄이 들어온 때는 빠진 판을 견줘야 안다
        self.assertIn(("epic", "%s B1" % rm(BETA), "%s 승인된 때 — git log 이 128 로 끝났다" % SPEC), problems)
        self.assertFalse(self.has_object(pc, before))   # 받아 오지 않았다
        self.assertTrue(self.has_object(pc, before, fetch=True))   # 양성 대조 — 원격에서 받아 올 수 있던 blob 이다

    def test_every_git_call_of_the_collector_stays_local(self):   # 설계 §3 · §11 — 수집기가 부르는 git 전부
        self.merge_b1()   # 끝난 에픽 — 계획 찾기(`plans_on_default` 의 git grep)까지 탄다
        lc = importlib.import_module("lookout_collect")
        calls, real = [], subprocess.Popen

        def spy(*args, **kw):
            argv = [str(a) for a in (args[0] if args else kw["args"])]
            if os.path.basename(argv[0]) == "git":
                env = os.environ if kw.get("env") is None else kw["env"]
                calls.append((git_verb(argv), env.get("GIT_NO_LAZY_FETCH")))
            return real(*args, **kw)

        os.environ.pop("GIT_NO_LAZY_FETCH", None)   # 부른 쪽이 넘기지 않으면 빈 값이다(setUp 의 patch.dict 가 되돌린다)
        with mock.patch.object(lc.ls, "list_sessions", return_value=[]), mock.patch.object(subprocess, "Popen", spy), \
                contextlib.redirect_stdout(io.StringIO()):
            lc.main(["status", "--no-github", str(self.w)])
            lc.main(["doc", "--folder", str(self.w), "--branch", "feature/b1", "--path", SPEC, "--commit", self.b1_tip])
        verbs = {verb for verb, _lazy in calls}
        self.assertLessEqual({"rev-parse", "worktree", "show", "log", "ls-tree", "cat-file", "grep"}, verbs)   # 양성 대조 — 몫마다 불렀다
        self.assertEqual([c for c in calls if c[0] not in CONFIG_ONLY and c[1] != "1"], [])

    def test_unreadable_bundle_says_so(self):
        atlas = self.atlas()
        self.assertEqual(self.epic_problems(atlas)[1], [])   # 짝 — 읽히면 사유가 없다
        self.lose("trunk", BUNDLE)
        e, problems = self.epic_problems(atlas)
        self.assertEqual((e["receives"], e["gives"]), ([], []))
        self.assertEqual(problems, [("epic", "%s B1" % rm(BETA), "묶음을 읽지 못했다: %s" % BUNDLE)])

    def test_unreadable_spec_says_so(self):
        atlas = self.atlas()
        self.lose("feature/b1", SPEC)
        e, problems = self.epic_problems(atlas)
        self.assertEqual((e["spec"]["path"], e["spec"]["approved_at"]), (SPEC, None))
        self.assertEqual(problems, [("epic", "%s B1" % rm(BETA), "스펙을 읽지 못했다: %s" % SPEC)])

    def test_missing_bundle_is_not_a_problem(self):   # 로드맵이 적은 묶음 파일이 원래 없다 · 묶음에 인터페이스 절이 없다
        atlas = self.atlas()
        e, problems = self.epic_problems(atlas, rm(ALPHA))
        self.assertEqual(e["bundle"], ROADMAPS + ALPHA + "/A1.md")
        self.assertNotEqual(self.rc("cat-file", "-e", "trunk:" + e["bundle"]), 0)   # 전제 — 그 파일이 없다
        self.assertEqual((e["receives"], e["gives"], problems), ([], [], []))
        self.commit_at(T_PLAN, {BUNDLE: "# B1\n"})
        atlas["default_commit"] = self.g("rev-parse", "HEAD")
        e, problems = self.epic_problems(atlas)
        self.assertEqual((e["receives"], e["gives"], problems), ([], [], []))

    def test_interface_lines_inside_a_four_backtick_block_are_examples(self):
        block = "````md\n```bash\n- 받는 것: 예시\n```\n- 넘기는 것: 예시\n## 다른 절\n```text\n- 받는 것: 예시\n````\n"
        self.commit_at(T_PLAN, {BUNDLE: "# B1\n\n## 7. 인터페이스\n\n%s- 받는 것: 설정\n- 넘기는 것:\n  - 현황 자료\n    ```text\n    예\n"
                                        "    ```\n  - 로그\n" % block})
        atlas = self.atlas()
        atlas["default_commit"] = self.g("rev-parse", "HEAD")
        e, problems = self.epic_problems(atlas)
        self.assertEqual((e["receives"], e["gives"], problems), (["설정"], ["현황 자료", "로그"], []))

    def test_interface_lines_after_a_list_block_closed_at_another_depth(self):
        self.commit_at(T_PLAN, {BUNDLE: "# B1\n\n## 7. 인터페이스\n\n1. 단계\n\n    ```text\n    x\n   ```\n- 받는 것: 설정\n\n```\ny\n```\n"
                                        "- 넘기는 것: 현황 자료\n"})
        atlas = self.atlas()
        atlas["default_commit"] = self.g("rev-parse", "HEAD")
        e, problems = self.epic_problems(atlas)
        self.assertEqual((e["receives"], e["gives"], problems), (["설정"], ["현황 자료"], []))

    # ── 사용자 답 3 — 로드맵 형식 ──

    def test_layout_is_copied_from_the_report(self):
        gamma = ROADMAPS + "gamma/roadmap.md"
        self.commit_at(T_PLAN, {gamma: roadmap_text("감마 — 로드맵", self.BETA_BLOCKS.replace("B1.md", "jobs/B1/sources.md"))
                                .replace("type: roadmap\n", "type: roadmap\nlayout: team\n").replace("## 결정 기록\n\n", ""),
                                ROADMAPS + "gamma/jobs/B1/sources.md": "---\ntype: job-sources\njob: B1\nids: [C1]\n---\n"})
        self.g("update-ref", "refs/remotes/origin/trunk", "HEAD")
        atlas = self.atlas()
        self.assertEqual(self.report(atlas, gamma)["layout"], "team")   # 전제 — 상태 계산이 team 형식으로 읽었다
        self.assertEqual(self.entry(gamma, atlas=atlas)[0]["layout"], "team")
        self.assertIsNone(self.entry(atlas=atlas)[0]["layout"])         # 옛 형식 — 보고서에 그 칸이 없다
        self.report(atlas)["layout"] = "x"                              # 수집기는 형식을 다시 판정하지 않는다
        self.assertEqual(self.entry(atlas=atlas)[0]["layout"], "x")


if __name__ == "__main__":
    unittest.main()
