#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_github.py · gh_repo.gh_graphql — 레포마다 GraphQL 질의 하나로 열린 PR · 에픽 PR · 이슈를 읽는다
(Lookout AC21 · AC25 · AC26 의 수집기 몫, AC5 의 gh 실패).

픽스처: origin 이 https://github.com/o/r.git 인 임시 git 레포 + PATH 앞의 가짜 gh(받은 인자를 한 줄에 하나씩 파일에 적고
준비된 JSON 을 낸다). 실제 gh 로 나가지 않는다.

`cut` 시험(test_cut_counts_aliases_over_max)을 뺀 시험은 계획이 정한 테스트다(Lookout 수집기 계획 Task 3).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_github.py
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
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import gh_repo  # noqa: E402
import lookout_github  # noqa: E402

FAKE_GH = """#!/bin/sh
: > "$FAKE_GH_ARGS"
for a in "$@"; do printf '%s\\n' "$a" >> "$FAKE_GH_ARGS"; done
cat "$FAKE_GH_OUT"
exit "${FAKE_GH_RC:-0}"
"""
BRANCH = 'feat/"x"}){viewer'


def open_pr(**over):
    pr = {
        "number": 7, "title": "고침", "url": "https://github.com/o/r/pull/7", "author": {"login": "lee"},
        "isDraft": False, "headRefName": "feature/x", "baseRefName": "trunk", "isCrossRepository": False,
        "additions": 3, "deletions": 1, "updatedAt": "2026-12-10T01:02:03Z",
        "reviewDecision": "CHANGES_REQUESTED", "mergeStateStatus": "DIRTY", "mergeable": "CONFLICTING",
        "autoMergeRequest": {"enabledAt": "2026-12-10T00:00:00Z"},
        "mergeQueueEntry": {"position": 2, "state": "QUEUED"},
        "reviewRequests": {"nodes": [{"requestedReviewer": {"login": "kim"}},
                                     {"requestedReviewer": {"name": "core"}}]},
        "reviewThreads": {"pageInfo": {"hasNextPage": False},
                          "nodes": [{"isResolved": False}, {"isResolved": True}, {"isResolved": False},
                                    {"isResolved": False}]},
        "commits": {"nodes": [{"commit": {"statusCheckRollup": {"state": "FAILURE"}}}]},
        "closingIssuesReferences": {"nodes": [{"number": 41}]},
        "labels": {"nodes": [{"name": "bug"}]},
    }
    pr.update(over)
    return pr


def epic_pr(**over):
    pr = {"number": 3, "state": "MERGED", "createdAt": "2026-12-01T00:00:00Z", "mergedAt": "2026-12-02T00:00:00Z",
          "url": "https://github.com/o/r/pull/3", "headRefName": BRANCH, "baseRefName": "trunk",
          "isCrossRepository": False}
    pr.update(over)
    return pr


def response(prs=None, more=False, **aliases):
    repo = {"issues": {"totalCount": 5},
            "pullRequests": {"pageInfo": {"hasNextPage": more}, "nodes": [open_pr()] if prs is None else prs}}
    repo.update(aliases)
    return {"data": {"viewer": {"login": "me"}, "repository": repo}}


class LookoutGithub(unittest.TestCase):
    def setUp(self):
        base = tempfile.mkdtemp(prefix="lookout-gh-")
        self.addCleanup(shutil.rmtree, base, True)
        self.t = Path(os.path.realpath(base))
        (self.t / "bin").mkdir()
        gh = self.t / "bin" / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(0o755)
        self.repo = self.t / "repo"
        self.repo.mkdir()
        self.args_file, self.out_file = self.t / "args", self.t / "out"
        env = {"PATH": "%s:%s" % (self.t / "bin", os.environ.get("PATH", "")), "GIT_CONFIG_GLOBAL": "/dev/null",
               "GIT_CONFIG_NOSYSTEM": "1", "GIT_CEILING_DIRECTORIES": str(self.t),
               "FAKE_GH_ARGS": str(self.args_file), "FAKE_GH_OUT": str(self.out_file), "FAKE_GH_RC": "0"}
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        for cmd in (["init", "-q"], ["remote", "add", "origin", "https://github.com/o/r.git"]):
            subprocess.run(["git", "-C", str(self.repo), *cmd], check=True, capture_output=True)

    def answer(self, body, rc=0):
        self.out_file.write_text(body if isinstance(body, str) else json.dumps(body), encoding="utf-8")
        os.environ["FAKE_GH_RC"] = str(rc)

    def read(self, branches=(), numbers=(), issues=()):
        return lookout_github.read(str(self.repo), list(branches), list(numbers), list(issues))

    def args(self):
        return self.args_file.read_text(encoding="utf-8").split("\n")[:-1]

    def assert_pair(self, flag, value):
        got = self.args()
        hits = [i for i, a in enumerate(got) if a == value]
        self.assertTrue(hits, "%r 가 gh 인자에 없다: %r" % (value, got))
        self.assertEqual(got[hits[0] - 1], flag, "%r 앞이 %s 가 아니다" % (value, flag))

    # Review Focus 1 — 브랜치 이름은 질의 글이 아니라 변수로 간다
    def test_branch_goes_as_variable_not_text(self):
        query, variables = lookout_github.build_query([BRANCH], [], [])
        self.assertNotIn(BRANCH, query)
        self.assertIn(BRANCH, variables.values())
        self.answer(response(b0={"nodes": []}))
        self.read(branches=[BRANCH])
        got = self.args()
        self.assert_pair("-f", "b0=" + BRANCH)
        self.assertNotIn("-R", got)
        self.assertEqual(got[got.index("--hostname") + 1], "github.com")
        self.assertEqual(got[:2], ["api", "graphql"])
        self.assert_pair("-f", "owner=o")
        self.assert_pair("-f", "name=r")

    def test_number_goes_typed(self):
        self.answer(response(n0=epic_pr(number=12)))
        self.read(numbers=[12])
        self.assert_pair("-F", "n0=12")

    def test_open_pr_fields(self):
        self.answer(response())
        got = self.read()
        self.assertEqual(got["login"], "me")
        self.assertEqual(got["open_issues"], 5)
        self.assertEqual(len(got["prs"]), 1)
        pr = got["prs"][0]
        self.assertEqual(pr["ci"], "FAILURE")
        self.assertEqual(pr["merge_state"], "DIRTY")
        self.assertEqual(pr["mergeable"], "CONFLICTING")
        self.assertEqual(pr["review_decision"], "CHANGES_REQUESTED")
        self.assertEqual(pr["review_requests"], ["kim", "core"])
        self.assertIs(pr["auto_merge"], True)
        self.assertEqual(pr["queue_position"], 2)
        self.assertEqual(pr["threads_unresolved"], 3)
        self.assertEqual(pr["closes"], [41])
        self.assertEqual(pr["labels"], ["bug"])
        self.assertEqual(pr["updated_at"], "2026-12-10T01:02:03Z")
        self.assertEqual((pr["number"], pr["title"], pr["url"], pr["author"], pr["draft"], pr["branch"], pr["base"],
                          pr["cross_repo"], pr["additions"], pr["deletions"]),
                         (7, "고침", "https://github.com/o/r/pull/7", "lee", False, "feature/x", "trunk", False, 3, 1))
        self.assertEqual(set(pr), {"number", "title", "url", "author", "draft", "branch", "base", "cross_repo",
                                   "additions", "deletions", "updated_at", "ci", "merge_state", "mergeable",
                                   "review_decision", "review_requests", "auto_merge", "queue_position",
                                   "threads_unresolved", "threads_more", "closes", "labels"})

    def test_open_pr_empty_fields(self):
        # 짝: 없는 auto-merge · 큐 · CI 는 False · None 으로
        self.answer(response(prs=[open_pr(autoMergeRequest=None, mergeQueueEntry=None, commits={"nodes": []},
                                          author=None)]))
        pr = self.read()["prs"][0]
        self.assertIs(pr["auto_merge"], False)
        self.assertIsNone(pr["queue_position"])
        self.assertIsNone(pr["ci"])
        self.assertIsNone(pr["author"])

    def test_more_flags(self):
        threads = {"pageInfo": {"hasNextPage": True}, "nodes": [{"isResolved": False}]}
        self.answer(response(prs=[open_pr(reviewThreads=threads)], more=True))
        got = self.read()
        self.assertIs(got["prs_more"], True)
        self.assertIs(got["prs"][0]["threads_more"], True)
        self.answer(response())
        got = self.read()
        self.assertIs(got["prs_more"], False)
        self.assertIs(got["prs"][0]["threads_more"], False)

    def test_epic_pr_times(self):
        self.answer(response(b0={"nodes": [epic_pr()]}))
        got = self.read(branches=[BRANCH])["by_branch"][BRANCH][0]
        self.assertEqual(got["state"], "merged")
        self.assertEqual(got["opened_at"], "2026-12-01T00:00:00Z")
        self.assertEqual(got["merged_at"], "2026-12-02T00:00:00Z")
        self.assertEqual(got, {"number": 3, "state": "merged", "opened_at": "2026-12-01T00:00:00Z",
                               "merged_at": "2026-12-02T00:00:00Z", "url": "https://github.com/o/r/pull/3",
                               "branch": BRANCH, "base": "trunk", "cross_repo": False})
        self.answer(response(b0={"nodes": [epic_pr(state="OPEN", mergedAt=None)]}))
        got = self.read(branches=[BRANCH])["by_branch"][BRANCH][0]
        self.assertEqual(got["state"], "open")
        self.assertIsNone(got["merged_at"])

    def test_by_number_keys_are_int(self):
        self.answer(response(n0=epic_pr(number=12, state="CLOSED", mergedAt=None), n1=None))
        got = self.read(numbers=[12, 13])["by_number"]
        self.assertEqual(set(got), {12, 13})
        self.assertEqual(got[12]["state"], "closed")
        self.assertIsNone(got[13])

    def test_issue_alias_keeps_only_issues(self):
        issue = {"__typename": "Issue", "number": 4, "title": "이슈", "state": "OPEN",
                 "url": "https://github.com/o/r/issues/4"}
        self.answer(response(i0={"__typename": "PullRequest"}, i1=issue))
        got = self.read(issues=[9, 4])["issues"]
        self.assertEqual(got, {4: {"number": 4, "title": "이슈", "state": "OPEN",
                                   "url": "https://github.com/o/r/issues/4"}})

    def test_failure_is_ghstop(self):
        self.answer("", rc=1)
        with self.assertRaises(gh_repo.GhStop):
            self.read()
        # 종료 코드만으로도 멈춘다 — gh 는 GraphQL 오류에서 rc 1 과 함께 응답 몸을 stdout 에 낼 수 있다
        self.answer(response(), rc=1)
        with self.assertRaises(gh_repo.GhStop) as cm:
            self.read()
        self.assertIn("rc 1", str(cm.exception))
        self.answer({"errors": [{"message": "Something went wrong"}]})
        with self.assertRaises(gh_repo.GhStop) as cm:
            self.read()
        self.assertIn("Something went wrong", str(cm.exception))
        self.answer("not json")
        with self.assertRaises(gh_repo.GhStop):
            self.read()

    # 컨트롤러 판정 R6 — 없는 번호 하나가 GitHub 칸 전체를 실패시키지 않는다. 응답 꼴은 실제 gh 에서 잰 것이다:
    # rc 1 · stdout 에 data(그 별칭만 null) + errors[{type: NOT_FOUND, path: ["repository", "<별칭>"], message}]
    @staticmethod
    def not_found(alias, number):
        return {"type": "NOT_FOUND", "path": ["repository", alias], "locations": [{"line": 1, "column": 95}],
                "message": "Could not resolve to a PullRequest with the number of %d." % number}

    def test_missing_number_is_none(self):
        body = response(n0=None, n1=epic_pr(number=12))
        body["errors"] = [self.not_found("n0", 999)]
        self.answer(body, rc=1)
        got = self.read(numbers=[999, 12])
        self.assertIsNone(got["by_number"][999])
        self.assertEqual(got["by_number"][12]["number"], 12)
        self.assertEqual(got["missing"], [999])
        self.assertEqual(len(got["prs"]), 1)

    def test_missing_issue_is_absent(self):
        issue = {"__typename": "Issue", "number": 4, "title": "이슈", "state": "OPEN",
                 "url": "https://github.com/o/r/issues/4"}
        body = response(i0=issue, i1=None)
        body["errors"] = [self.not_found("i1", 998)]
        self.answer(body, rc=1)
        got = self.read(issues=[4, 998])
        self.assertEqual(set(got["issues"]), {4})
        self.assertEqual(got["missing"], [998])

    def test_missing_is_empty_when_all_found(self):
        self.answer(response(n0=epic_pr(number=12)))
        self.assertEqual(self.read(numbers=[12])["missing"], [])

    def test_other_errors_still_stop(self):
        cases = {
            "다른 type": [dict(self.not_found("n0", 999), type="FORBIDDEN")],
            "브랜치 별칭 자리": [self.not_found("b0", 999)],
            "레포 자리": [dict(self.not_found("n0", 999), path=["repository"])],
            "NOT_FOUND 와 다른 오류가 섞임": [self.not_found("n0", 999), {"type": "RATE_LIMITED", "message": "x"}],
            "path 없음": [{"type": "NOT_FOUND", "message": "x"}],
            "errors 빈 목록": [],
        }
        for name, errors in cases.items():
            with self.subTest(name):
                body = response(n0=None, b0={"nodes": []})
                body["errors"] = errors
                self.answer(body, rc=1)
                with self.assertRaises(gh_repo.GhStop):
                    self.read(branches=["x"], numbers=[999])
        body = {"data": {"viewer": {"login": "me"}, "repository": None}, "errors": [self.not_found("n0", 999)]}
        self.answer(body, rc=1)
        with self.assertRaises(gh_repo.GhStop):
            self.read(numbers=[999])
        self.answer({"errors": [self.not_found("n0", 999)]}, rc=1)
        with self.assertRaises(gh_repo.GhStop):
            self.read(numbers=[999])

    def test_null_repository(self):
        self.answer({"data": {"viewer": {"login": "me"}, "repository": None}})
        with self.assertRaises(gh_repo.GhStop):
            self.read()

    # 컨트롤러 판정 R2 — 별칭 한도를 넘는 것은 묻지 않고 수를 싣는다
    def test_cut_counts_aliases_over_max(self):
        self.answer(response())
        self.assertEqual(self.read(branches=["a"], numbers=[1], issues=[2])["cut"], 0)
        m = lookout_github.ALIAS_MAX
        branches = ["b%d" % i for i in range(m)]
        got = self.read(branches=branches, numbers=[1, 2], issues=[3])
        self.assertEqual(got["cut"], 3)
        sent = [a.split("=", 1)[0] for a in self.args() if "=" in a and not a.startswith("query=")]
        self.assertEqual(len(sent), m + 2)          # 별칭 60 + owner · name
        self.assertNotIn("n0", sent)
        self.assertNotIn("i0", sent)
        query = [a for a in self.args() if a.startswith("query=")][0]
        self.assertNotIn("$n0", query)
        self.assertEqual(set(got["by_branch"]), set())   # 응답에 없는 별칭은 싣지 않는다
        self.assertEqual(got["by_number"], {})


if __name__ == "__main__":
    unittest.main()
