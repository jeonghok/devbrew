#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_github.py — Lookout 수집기의 GitHub 몫. 레포마다 GraphQL 질의 하나로 읽는다(gh 는 `gh_repo.gh_graphql` 로만).

한 질의에 담는 것:
  - 조회한 사용자의 로그인 이름 · 열린 이슈 수
  - 열린 PR(최근 갱신 차례로 `PR_PAGE` 개)과 PR 마다 해결 안 된 리뷰 스레드(`THREAD_PAGE` 개까지). 다 읽지 못했으면
    `prs_more` · `threads_more` 가 참이다
  - 에픽 PR: 브랜치마다 그 브랜치로 연 PR(`b<i>`), 적힌 번호마다 그 PR(`n<i>`)
  - 로드맵 문서가 가리키는 이슈(`i<i>`) — PR 번호면 싣지 않는다
  - GitHub 이 찾지 못한 번호 · 이슈(`missing`) — 그 별칭의 NOT_FOUND 만은 질의 전체를 멈추지 않는다

브랜치 이름 · 번호는 질의 글에 넣지 않고 변수로 넘긴다. 별칭(브랜치 · 번호 · 이슈를 합친 것)은 `ALIAS_MAX` 개까지만 묻고, 넘는
수를 결과의 `cut` 에 싣는다. GitHub 이 준 낱말(`CLEAN` · `APPROVED` …)은 그대로 싣고, 에픽 PR 의 상태만 소문자로 옮긴다.
실패는 `gh_repo.GhStop` 을 그대로 올린다.
"""
from __future__ import annotations

import gh_repo

PR_PAGE = 50
THREAD_PAGE = 50
ALIAS_MAX = 60

OPEN_FIELDS = (
    "number title url author{login} isDraft headRefName baseRefName isCrossRepository additions deletions updatedAt "
    "reviewDecision mergeStateStatus mergeable autoMergeRequest{enabledAt} mergeQueueEntry{position state} "
    "reviewRequests(first:10){nodes{requestedReviewer{... on User{login} ... on Team{name}}}} "
    "reviewThreads(first:%d){pageInfo{hasNextPage} nodes{isResolved}} "
    "commits(last:1){nodes{commit{statusCheckRollup{state}}}} "
    "closingIssuesReferences(first:10){nodes{number}} labels(first:10){nodes{name}}" % THREAD_PAGE)
EPIC_FIELDS = "number state createdAt mergedAt url headRefName baseRefName isCrossRepository"


def _unique(items, kind=None):
    out = []
    for item in items:
        item = kind(item) if kind else item
        if item not in out:
            out.append(item)
    return out


def _within_max(branches, numbers, issues):
    """(브랜치, 번호, 이슈, 묻지 않은 수) — 겹침을 빼고 브랜치 · 번호 · 이슈 차례로 `ALIAS_MAX` 개까지."""
    branches, numbers, issues = _unique(branches), _unique(numbers, int), _unique(issues, int)
    room = ALIAS_MAX
    kept = []
    for group in (branches, numbers, issues):
        kept.append(group[:max(room, 0)])
        room -= len(group)
    cut = len(branches) + len(numbers) + len(issues) - sum(len(k) for k in kept)
    return kept[0], kept[1], kept[2], cut


def build_query(branches: list, numbers: list, issues: list) -> tuple:
    """(질의 글, 변수 dict). 브랜치는 문자열 변수 `b<i>`, 번호 · 이슈는 정수 변수 `n<i>` · `i<i>` 로 간다. owner · name 은
    `gh_graphql` 이 붙인다."""
    decls = ["$owner:String!", "$name:String!"]
    parts = ["issues(states:OPEN){totalCount}",
             "pullRequests(states:OPEN, first:%d, orderBy:{field:UPDATED_AT, direction:DESC})"
             "{pageInfo{hasNextPage} nodes{%s}}" % (PR_PAGE, OPEN_FIELDS)]
    variables = {}
    for i, branch in enumerate(branches):
        decls.append("$b%d:String!" % i)
        parts.append("b%d: pullRequests(headRefName:$b%d, first:10, states:[OPEN,MERGED,CLOSED]){nodes{%s}}"
                     % (i, i, EPIC_FIELDS))
        variables["b%d" % i] = str(branch)
    for i, number in enumerate(numbers):
        decls.append("$n%d:Int!" % i)
        parts.append("n%d: pullRequest(number:$n%d){%s}" % (i, i, EPIC_FIELDS))
        variables["n%d" % i] = int(number)
    for i, number in enumerate(issues):
        decls.append("$i%d:Int!" % i)
        parts.append("i%d: issueOrPullRequest(number:$i%d){__typename ... on Issue{number title state url}}" % (i, i))
        variables["i%d" % i] = int(number)
    query = "query(%s){viewer{login} repository(owner:$owner, name:$name){%s}}" % (", ".join(decls), " ".join(parts))
    return query, variables


def _nodes(conn):
    return [n for n in ((conn or {}).get("nodes") or []) if isinstance(n, dict)]


def _open_pr(node: dict) -> dict:
    threads = node.get("reviewThreads") or {}
    commits = _nodes(node.get("commits"))
    rollup = (commits[-1].get("commit") or {}).get("statusCheckRollup") if commits else None
    queue = node.get("mergeQueueEntry")
    requests = []
    for req in _nodes(node.get("reviewRequests")):
        who = req.get("requestedReviewer") or {}
        name = who.get("login") or who.get("name")
        if name:
            requests.append(name)
    return {
        "number": node["number"], "title": node["title"], "url": node["url"],
        "author": (node.get("author") or {}).get("login"), "draft": node["isDraft"],
        "branch": node["headRefName"], "base": node["baseRefName"], "cross_repo": node["isCrossRepository"],
        "additions": node["additions"], "deletions": node["deletions"], "updated_at": node["updatedAt"],
        "ci": (rollup or {}).get("state"), "merge_state": node["mergeStateStatus"], "mergeable": node["mergeable"],
        "review_decision": node.get("reviewDecision"), "review_requests": requests,
        "auto_merge": node.get("autoMergeRequest") is not None,
        "queue_position": queue.get("position") if isinstance(queue, dict) else None,
        "threads_unresolved": sum(1 for t in _nodes(threads) if not t.get("isResolved")),
        "threads_more": bool((threads.get("pageInfo") or {}).get("hasNextPage")),
        "closes": [n["number"] for n in _nodes(node.get("closingIssuesReferences"))],
        "labels": [n["name"] for n in _nodes(node.get("labels"))],
    }


def _epic_pr(node: dict) -> dict:
    return {"number": node["number"], "state": str(node["state"]).lower(), "opened_at": node["createdAt"],
            "merged_at": node.get("mergedAt"), "url": node["url"], "branch": node["headRefName"],
            "base": node["baseRefName"], "cross_repo": node["isCrossRepository"]}


def _shape(data: dict, branches, numbers, issues) -> dict:
    repo = data.get("repository")
    if not isinstance(repo, dict):
        raise gh_repo.GhStop("GitHub 이 레포를 돌려주지 않았다 — origin 이 가리키는 레포에 접근할 수 있는지 확인한다")
    pulls = repo["pullRequests"]
    out = {"login": (data.get("viewer") or {}).get("login"), "open_issues": repo["issues"]["totalCount"],
           "prs": [_open_pr(n) for n in _nodes(pulls)],
           "prs_more": bool((pulls.get("pageInfo") or {}).get("hasNextPage")),
           "by_branch": {}, "by_number": {}, "issues": {}}
    for i, branch in enumerate(branches):
        if repo.get("b%d" % i) is not None:
            out["by_branch"][branch] = [_epic_pr(n) for n in _nodes(repo["b%d" % i])]
    for i, number in enumerate(numbers):
        if "n%d" % i in repo:
            node = repo["n%d" % i]
            out["by_number"][number] = _epic_pr(node) if isinstance(node, dict) else None
    for i, number in enumerate(issues):
        node = repo.get("i%d" % i)
        if isinstance(node, dict) and node.get("__typename") == "Issue":
            out["issues"][number] = {k: node[k] for k in ("number", "title", "state", "url")}
    return out


def read(cwd: str, branches: list, numbers: list, issues: list, timeout: float = 20.0) -> dict:
    """한 질의의 결과: `login` · `open_issues` · `prs` · `prs_more` · `by_branch`(브랜치 → 에픽 PR 목록) ·
    `by_number`(번호(int) → 에픽 PR 또는 None) · `issues`(번호(int) → {number, title, state, url}) · `cut`(한도를 넘어
    묻지 않은 별칭 수) · `missing`(GitHub 이 찾지 못한 PR · 이슈 번호, 정렬한 int 목록). 응답에 없는 별칭은 싣지 않는다.
    번호 · 이슈 별칭의 NOT_FOUND 만은 질의 전체를 멈추지 않는다 — 그 번호는 `by_number` 에서 None, `issues` 에서 빠지고
    `missing` 에 든다. 그 밖의 gh 실패 · 응답 꼴이 다름은 GhStop."""
    branches, numbers, issues, cut = _within_max(branches, numbers, issues)
    query, variables = build_query(branches, numbers, issues)
    aliases = [("n%d" % i, n) for i, n in enumerate(numbers)] + [("i%d" % i, n) for i, n in enumerate(issues)]
    data = gh_repo.gh_graphql(cwd, query, variables, timeout,
                              missing_ok=[("repository", alias) for alias, _n in aliases])
    try:
        out = _shape(data, branches, numbers, issues)
        repo = data["repository"]
        out["missing"] = sorted({n for alias, n in aliases if alias in repo and repo[alias] is None})
    except (KeyError, TypeError, AttributeError) as exc:
        raise gh_repo.GhStop("GitHub GraphQL 응답의 꼴이 예상과 다르다(%s: %s)" % (type(exc).__name__, exc))
    out["cut"] = cut
    return out
