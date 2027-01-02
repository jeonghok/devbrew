#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_github.py · gh_repo.gh_graphql — 레포마다 GraphQL 질의로 열린 PR · 에픽 PR · 이슈를 읽는다
(Lookout AC21 · AC25 · AC26 의 수집기 몫, AC5 의 gh 실패).

픽스처: origin 이 https://github.com/o/r.git 인 임시 git 레포 + PATH 앞의 가짜 gh(받은 인자를 한 줄에 하나씩 파일에 적고
준비된 JSON 을 낸다). 실제 gh 로 나가지 않는다.

`LookoutGithub` 의 시험은 계획이 정한 테스트다(Lookout 수집기 계획 Task 3). `Batches` · `Budget` 은 나눠 묻기의 시험이다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_github.py
"""
from __future__ import annotations

import json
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
import gh_repo  # noqa: E402
import lookout_github  # noqa: E402

FAKE_GH = """#!/bin/sh
: > "$FAKE_GH_ARGS"
for a in "$@"; do printf '%s\\n' "$a" >> "$FAKE_GH_ARGS"; done
cat "$FAKE_GH_OUT"
exit "${FAKE_GH_RC:-0}"
"""
BRANCH = 'feat/"x"}){viewer'

# 질의 글이 달라고 한 것만, 변수의 값대로 답한다. 부른 차례가 FAKE_GH_FAIL_AT 이면 실패한다. 900 이상의 번호는 NOT_FOUND,
# 브랜치 `empty` 는 PR 이 없다. 받은 질의 · 변수(owner · name 은 뺀다)를 FAKE_GH_LOG 에 한 줄씩 적는다.
ANSWERING_GH = """
import json, os, sys
pairs = dict(a.split("=", 1) for a in sys.argv[1:] if "=" in a)
query = pairs.pop("query")
del pairs["owner"], pairs["name"]
log = os.environ["FAKE_GH_LOG"]
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps({"query": query, "vars": pairs}) + "\\n")
with open(log, encoding="utf-8") as f:
    nth = len(f.readlines())
if str(nth) == os.environ["FAKE_GH_FAIL_AT"]:
    sys.exit("fake gh failed")
def pr(number, branch):
    return {"number": number, "state": "OPEN", "createdAt": "t", "mergedAt": None, "url": "u", "headRefName": branch,
            "baseRefName": "trunk", "isCrossRepository": False}
data, repo, errors = {}, {}, []
if "viewer" in query:
    data["viewer"] = {"login": "me"}
if "totalCount" in query:
    repo["issues"] = {"totalCount": 5}
if "states:OPEN," in query:
    repo["pullRequests"] = {"pageInfo": {"hasNextPage": True}, "nodes": [json.loads(os.environ["FAKE_GH_OPEN"])]}
for alias, value in pairs.items():
    if alias[0] == "b":
        repo[alias] = {"nodes": [] if value == "empty" else [pr(1, value)]}
    elif int(value) >= 900:
        repo[alias] = None
        errors.append({"type": "NOT_FOUND", "path": ["repository", alias], "message": "no"})
    elif alias[0] == "n":
        repo[alias] = pr(int(value), "x")
    else:
        repo[alias] = {"__typename": "Issue", "number": int(value), "title": "t", "state": "OPEN", "url": "u"}
data["repository"] = repo
print(json.dumps({"data": data, "errors": errors} if errors else {"data": data}))
sys.exit(1 if errors else 0)
"""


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


def block(text, at):
    """text[at] 의 여는 괄호부터 그 짝까지. 괄호의 짝이 어긋나면 AssertionError."""
    pairs, open_, start = {")": "(", "}": "{", "]": "["}, [], at
    for i in range(at, len(text)):
        if text[i] in pairs.values():
            open_.append(text[i])
        elif text[i] in pairs:
            if not open_ or open_.pop() != pairs[text[i]]:
                raise AssertionError("괄호의 짝이 다르다: …%s" % text[max(0, i - 60):i + 1])
            if not open_:
                return text[start:i + 1]
    raise AssertionError("닫히지 않은 괄호: …%s" % text[-60:])


def top_aliases(body):
    """`{…}` 안의 맨 윗단 별칭들 — 안쪽 괄호의 글은 보지 않는다."""
    flat, at = "", 1
    while at < len(body) - 1:
        if body[at] in "({[":
            at += len(block(body, at))
            flat += " "
        else:
            flat += body[at]
            at += 1
    return re.findall(r"(\w+)\s*:", flat)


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

    def test_asks_for_every_reviewer_github_gives_on_one_page(self):
        query, _variables = lookout_github.build_query([], [], [])
        self.assertIn("reviewRequests(first:100)", query)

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
        self.assertEqual((pr["review_requests"], pr["review_request_teams"]), (["kim"], ["core"]))   # 사용자 답 3 으로 가름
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
                                   "review_decision", "review_requests", "review_request_teams", "auto_merge",
                                   "queue_position", "threads_unresolved", "threads_more", "closes", "labels"})

    def test_review_requests_split_people_and_teams(self):
        """이름이 같아도 갈린다. 사람도 팀도 아닌 대상(질의가 묻지 않는 꼴은 빈 덩어리로 온다)은 싣지 않는다."""
        def asked(*who):
            self.answer(response(prs=[open_pr(reviewRequests={"nodes": [{"requestedReviewer": w} for w in who]})]))
            pr = self.read()["prs"][0]
            return pr["review_requests"], pr["review_request_teams"]

        self.assertEqual(asked({"name": "core"}, {"login": "core"}, {"login": "kim"}), (["core", "kim"], ["core"]))
        self.assertEqual(asked({"login": "core"}), (["core"], []))
        self.assertEqual(asked({"name": "core"}), ([], ["core"]))
        self.assertEqual(asked({}, None), ([], []))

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

    def test_a_branch_with_more_prs_says_so(self):   # 한 쪽에 다 들어오지 않은 브랜치 — 받은 것은 싣고 덜 읽었다고 알린다
        body = {"nodes": [epic_pr()]}
        self.answer(response(b0=dict(body, pageInfo={"hasNextPage": True}), b1=dict(body, pageInfo={"hasNextPage": False})))
        got = self.read(branches=[BRANCH, "other"])
        self.assertEqual((got["branch_more"], [len(got["by_branch"][b]) for b in (BRANCH, "other")]), ([BRANCH], [1, 1]))
        self.answer(response(b0=dict(body, pageInfo={"hasNextPage": True})))
        with mock.patch.object(lookout_github, "ALIAS_MAX", 1):                   # 뒤 질의의 것도 모은다
            self.assertEqual(self.read(branches=[BRANCH, "other"])["branch_more"], [BRANCH, "other"])
        query, _vars = lookout_github.build_query([BRANCH], [], [], first=False)
        self.assertIn("states:[OPEN,MERGED,CLOSED]){pageInfo{hasNextPage} nodes{", query)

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


class Batches(unittest.TestCase):
    """별칭이 `ALIAS_MAX`(60)를 넘으면 나눠 묻고 합친다. 가짜 gh 는 받은 질의와 변수대로 답한다(`ANSWERING_GH`)."""

    def setUp(self):
        base = tempfile.mkdtemp(prefix="lookout-gh-")
        self.addCleanup(shutil.rmtree, base, True)
        self.t = Path(os.path.realpath(base))
        (self.t / "bin").mkdir()
        (self.t / "answer.py").write_text(ANSWERING_GH, encoding="utf-8")
        gh = self.t / "bin" / "gh"
        gh.write_text('#!/bin/sh\nexec "%s" "%s" "$@"\n' % (sys.executable, self.t / "answer.py"), encoding="utf-8")
        gh.chmod(0o755)
        self.repo, self.log = self.t / "repo", self.t / "log"
        self.repo.mkdir()
        env = {"PATH": "%s:%s" % (self.t / "bin", os.environ.get("PATH", "")), "GIT_CONFIG_GLOBAL": "/dev/null",
               "GIT_CONFIG_NOSYSTEM": "1", "GIT_CEILING_DIRECTORIES": str(self.t), "FAKE_GH_LOG": str(self.log),
               "FAKE_GH_FAIL_AT": "0", "FAKE_GH_OPEN": json.dumps(open_pr())}
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        for cmd in (["init", "-q"], ["remote", "add", "origin", "https://github.com/o/r.git"]):
            subprocess.run(["git", "-C", str(self.repo), *cmd], check=True, capture_output=True)

    def read(self, branches=(), numbers=(), issues=(), **kw):
        self.log.write_text("", encoding="utf-8")
        return lookout_github.read(str(self.repo), list(branches), list(numbers), list(issues), timeout=60.0, **kw)

    def calls(self):
        return [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]

    def sizes(self):
        return [len(c["vars"]) for c in self.calls()]

    def test_sizes_of_each_query(self):
        for count, want in ((0, [0]), (1, [1]), (60, [60]), (61, [60, 1]), (120, [60, 60]), (130, [60, 60, 10])):
            with self.subTest(count):
                names = ["b%d" % i for i in range(count)]
                got = self.read(branches=names)
                self.assertEqual(self.sizes(), want)
                self.assertEqual(list(got["by_branch"]), names)
                self.assertEqual((got["cut"], got["cut_reason"]), (0, None))

    def test_duplicates_do_not_count(self):
        got = self.read(branches=["b%d" % i for i in range(59)] * 2, numbers=[5, "5", 5])
        self.assertEqual(self.sizes(), [60])
        self.assertEqual(list(got["by_number"]), [5])

    def test_branches_then_numbers_then_issues(self):
        self.read(branches=["b%d" % i for i in range(50)], numbers=range(1, 51), issues=range(101, 131))
        kinds = [{k: sum(1 for name in c["vars"] if name[0] == k) for k in "bni"} for c in self.calls()]
        self.assertEqual(kinds, [{"b": 50, "n": 10, "i": 0}, {"b": 0, "n": 40, "i": 20}, {"b": 0, "n": 0, "i": 10}])

    def test_text_of_each_query(self):
        """가짜 gh 는 변수만 보고 답하므로 질의 글의 변수 · 괄호의 짝 · 별칭은 여기서 본다. 칸 이름은 보지 않는다."""
        self.read(branches=["b%d" % i for i in range(70)], numbers=range(1, 21), issues=range(101, 141))
        self.assertEqual(self.sizes(), [60, 60, 10])
        target = "repository(owner:$owner, name:$name)"
        for nth, call in enumerate(self.calls(), 1):
            with self.subTest(nth):
                query, given = call["query"], sorted([*call["vars"], "owner", "name"])
                self.assertTrue(query.startswith("query("), query[:40])
                head = block(query, len("query"))
                body = block(query, len("query") + len(head))
                self.assertEqual(query, "query" + head + body)           # 괄호의 짝이 맞고 뒤에 남는 글이 없다
                declared = re.findall(r"\$(\w+):(\w+)!", head)
                self.assertEqual(sorted(name for name, _kind in declared), given)
                self.assertEqual({name: kind for name, kind in declared if kind != "String"},
                                 {name: "Int" for name in call["vars"] if name[0] in "ni"})
                self.assertEqual(sorted(re.findall(r"\$(\w+)", body)), given)   # 선언한 것만, 한 번씩 쓴다
                self.assertEqual(body.count(target + "{"), 1)
                asked = block(body, body.index(target) + len(target))
                self.assertEqual(sorted(top_aliases(asked)), sorted(call["vars"]))

    def test_open_prs_only_in_the_first_query(self):
        got = self.read(branches=["b%d" % i for i in range(130)])
        first, *rest = [c["query"] for c in self.calls()]
        for word in ("viewer", "totalCount", "states:OPEN,"):
            self.assertIn(word, first)
            for query in rest:
                self.assertNotIn(word, query)
        self.assertEqual((got["login"], got["open_issues"], got["prs_more"]), ("me", 5, True))
        self.assertEqual([p["number"] for p in got["prs"]], [7])

    def test_results_are_merged(self):
        branches = ["b%d" % i for i in range(70)] + ["empty"]
        numbers = list(range(1, 40)) + [901]              # 900 이상은 GitHub 이 찾지 못한 번호
        issues = list(range(101, 118)) + [902, 901]
        got = self.read(branches=branches, numbers=numbers, issues=issues)
        self.assertEqual(self.sizes(), [60, 60, 10])
        self.assertEqual(set(got["by_branch"]), set(branches))
        self.assertEqual([got["by_branch"][b][0]["branch"] for b in branches[:-1]], branches[:-1])
        self.assertEqual(got["by_branch"]["empty"], [])
        self.assertEqual(set(got["by_number"]), set(numbers))
        self.assertEqual([got["by_number"][n]["number"] for n in numbers[:-1]], numbers[:-1])
        self.assertIsNone(got["by_number"][901])
        self.assertEqual({n: i["number"] for n, i in got["issues"].items()}, {n: n for n in range(101, 118)})
        self.assertEqual(got["missing"], [901, 902])
        self.assertEqual((got["cut"], got["cut_reason"]), (0, None))

    def test_second_query_failure_keeps_the_first(self):
        os.environ["FAKE_GH_FAIL_AT"] = "2"
        branches = ["empty"] + ["b%d" % i for i in range(69)]
        got = self.read(branches=branches, numbers=range(1, 61))
        self.assertEqual(self.sizes(), [60, 60])          # 실패한 뒤에는 더 묻지 않는다
        self.assertEqual(got["cut"], 70)
        self.assertIn("fake gh failed", got["cut_reason"])
        self.assertEqual(list(got["by_branch"]), branches[:60])   # 받지 못한 것은 열쇠가 없고, 비어 온 것은 빈 목록이다
        self.assertEqual(got["by_branch"]["empty"], [])
        self.assertEqual((got["by_number"], got["missing"]), ({}, []))
        self.assertEqual([p["number"] for p in got["prs"]], [7])

    def test_first_query_failure_is_ghstop(self):
        os.environ["FAKE_GH_FAIL_AT"] = "1"
        with self.assertRaises(gh_repo.GhStop):
            self.read(branches=["b%d" % i for i in range(61)])
        self.assertEqual(self.sizes(), [60])


class Budget(unittest.TestCase):
    """질의마다 `min(timeout, 남은 예산)` 을 준다. 시계와 `gh_graphql` 을 대역으로 바꿔 시간을 정한다."""

    def read(self, count, costs, **kw):
        """질의 k 가 costs[k] 초 걸린다 — 준 한도를 넘으면 한도까지 쓰고 GhStop. (초, 사유) 면 그만큼 쓰고 그 사유로
        실패한다. (결과, 질의마다 준 한도)."""
        now, given = [100.0], []

        def graphql(_cwd, _query, variables, timeout, missing_ok=()):
            cost = costs[len(given)]
            cost, why = cost if isinstance(cost, tuple) else (cost, None)
            given.append(timeout)
            now[0] += min(cost, timeout)
            if cost > timeout:
                raise gh_repo.GhStop("gh 대역 시간 초과")
            if why:
                raise gh_repo.GhStop(why)
            data = response()["data"] if len(given) == 1 else {"repository": {}}
            data["repository"].update({k: {"nodes": []} for k in variables})
            return data

        with mock.patch.object(gh_repo, "gh_graphql", graphql), \
                mock.patch.object(lookout_github, "time", mock.Mock(monotonic=lambda: now[0])):
            return lookout_github.read("x", ["b%d" % i for i in range(count)], [], [], **kw), given

    def test_each_query_gets_the_smaller_limit(self):
        got, given = self.read(130, [15, 15, 5], timeout=20.0, budget=40.0)
        self.assertEqual(given, [20.0, 20.0, 10.0])
        self.assertEqual((len(got["by_branch"]), got["cut"], got["cut_reason"]), (130, 0, None))

    def test_budget_defaults_to_timeout(self):
        got, given = self.read(61, [12, 3], timeout=20.0)
        self.assertEqual(given, [20.0, 8.0])
        self.assertEqual(got["cut"], 0)

    def test_budget_spent_before_a_later_query(self):
        got, given = self.read(130, [10, 10], timeout=10.0, budget=20.0)
        self.assertEqual(len(given), 2)                   # 셋째는 부르지 않는다
        self.assertEqual((len(got["by_branch"]), got["cut"]), (120, 10))
        self.assertEqual(got["cut_reason"], "GitHub 을 읽는 시간을 다 썼다")

    def test_later_query_runs_out_of_time(self):
        got, given = self.read(130, [15, 9], timeout=20.0, budget=18.0)      # 남은 예산(3초)이 끊었다
        self.assertEqual(given, [18.0, 3.0])
        self.assertEqual((len(got["by_branch"]), got["cut"]), (60, 70))
        self.assertEqual(got["cut_reason"], "gh 대역 시간 초과")
        got, given = self.read(130, [5, 99], timeout=10.0, budget=40.0)      # 짝: 질의 하나의 한도가 끊었다
        self.assertEqual(given, [10.0, 10.0])
        self.assertEqual((got["cut"], got["cut_reason"]), (70, "gh 대역 시간 초과"))

    def test_failure_reason_survives_a_spent_budget(self):
        got, given = self.read(130, [15, (3, "HTTP 502")], timeout=20.0, budget=18.0)   # 실패한 때 예산도 다했다
        self.assertEqual(given, [18.0, 3.0])
        self.assertEqual((got["cut"], got["cut_reason"]), (70, "HTTP 502"))

    def test_first_query_out_of_time_is_ghstop(self):
        with self.assertRaises(gh_repo.GhStop):
            self.read(61, [30], timeout=20.0)


if __name__ == "__main__":
    unittest.main()
