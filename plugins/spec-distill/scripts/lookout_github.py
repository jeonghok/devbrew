#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_github.py — Lookout 수집기의 GitHub 몫. GraphQL 질의로 읽는다(gh 는 `gh_repo.gh_graphql` 로만).

첫 질의에만 담는 것:
  - 조회한 사용자의 로그인 이름 · 열린 이슈 수
  - 열린 PR(최근 갱신 차례로 `PR_PAGE` 개)과 PR 마다 해결 안 된 리뷰 스레드(`THREAD_PAGE` 개까지). 다 읽지 못했으면
    `prs_more` · `threads_more` 가 참이다
별칭으로 묻는 것:
  - 에픽 PR: 브랜치마다 그 브랜치로 연 PR(`b<i>`), 적힌 번호마다 그 PR(`n<i>`)
  - 로드맵 문서가 가리키는 이슈(`i<i>`) — PR 번호면 싣지 않는다
  - GitHub 이 찾지 못한 번호 · 이슈(`missing`) — 그 별칭의 NOT_FOUND 만은 질의를 멈추지 않는다

브랜치 이름 · 번호는 질의 글에 넣지 않고 변수로 넘긴다. 별칭(브랜치 · 번호 · 이슈를 합친 것)은 질의 하나에 `ALIAS_MAX` 개씩
나눠 차례로 묻고 결과를 합친다 — 넘지 않으면 질의는 하나다. GitHub 이 준 낱말(`CLEAN` · `APPROVED` …)은
그대로 싣고, 에픽 PR 의 상태만 소문자로 옮긴다.
첫 질의의 실패는 `gh_repo.GhStop` 을 그대로 올린다. 뒤 질의가 실패하거나 시간이 다하면 멈추고 그때까지 받은 것을 돌려주며, 답을
받지 못한 별칭 수와 까닭을 `cut` · `cut_reason` 에 싣는다.
"""
from __future__ import annotations

import time

import gh_repo

PR_PAGE = 50
THREAD_PAGE = 50
ALIAS_MAX = 60

OPEN_FIELDS = (
    "number title url author{login} isDraft headRefName baseRefName isCrossRepository additions deletions updatedAt "
    "reviewDecision mergeStateStatus mergeable autoMergeRequest{enabledAt} mergeQueueEntry{position state} "
    "reviewRequests(first:100){nodes{requestedReviewer{... on User{login} ... on Team{name}}}} "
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


def _batches(branches, numbers, issues) -> list:
    """[(브랜치, 번호, 이슈)] — 겹침을 빼고 브랜치 · 번호 · 이슈 차례로 이어 `ALIAS_MAX` 개씩. 하나도 없어도 빈 묶음 하나다."""
    groups = (_unique(branches), _unique(numbers, int), _unique(issues, int))
    flat = [(kind, item) for kind, group in enumerate(groups) for item in group]
    out = []
    for at in range(0, max(len(flat), 1), ALIAS_MAX):
        part = flat[at:at + ALIAS_MAX]
        out.append(tuple([item for kind, item in part if kind == k] for k in range(len(groups))))
    return out


def build_query(branches: list, numbers: list, issues: list, first: bool = True) -> tuple:
    """(질의 글, 변수 dict). 브랜치는 문자열 변수 `b<i>`, 번호 · 이슈는 정수 변수 `n<i>` · `i<i>` 로 간다. owner · name 은
    `gh_graphql` 이 붙인다. 로그인 이름 · 열린 이슈 수 · 열린 PR 은 `first` 일 때만 묻는다."""
    decls = ["$owner:String!", "$name:String!"]
    parts = ["issues(states:OPEN){totalCount}",
             "pullRequests(states:OPEN, first:%d, orderBy:{field:UPDATED_AT, direction:DESC})"
             "{pageInfo{hasNextPage} nodes{%s}}" % (PR_PAGE, OPEN_FIELDS)] if first else []
    variables = {}
    for i, branch in enumerate(branches):
        decls.append("$b%d:String!" % i)
        parts.append("b%d: pullRequests(headRefName:$b%d, first:10, states:[OPEN,MERGED,CLOSED]){pageInfo{hasNextPage} nodes{%s}}"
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
    query = "query(%s){%srepository(owner:$owner, name:$name){%s}}" % (
        ", ".join(decls), "viewer{login} " if first else "", " ".join(parts))
    return query, variables


def _nodes(conn):
    return [n for n in ((conn or {}).get("nodes") or []) if isinstance(n, dict)]


def _open_pr(node: dict) -> dict:
    threads = node.get("reviewThreads") or {}
    commits = _nodes(node.get("commits"))
    rollup = (commits[-1].get("commit") or {}).get("statusCheckRollup") if commits else None
    queue = node.get("mergeQueueEntry")
    people, teams = [], []
    for req in _nodes(node.get("reviewRequests")):   # 질의가 사람에게만 login 을, 팀에게만 name 을 묻는다 — 낸 칸으로 가른다
        who = req.get("requestedReviewer") or {}
        if who.get("login"):
            people.append(who["login"])
        elif who.get("name"):
            teams.append(who["name"])
    return {
        "number": node["number"], "title": node["title"], "url": node["url"],
        "author": (node.get("author") or {}).get("login"), "draft": node["isDraft"],
        "branch": node["headRefName"], "base": node["baseRefName"], "cross_repo": node["isCrossRepository"],
        "additions": node["additions"], "deletions": node["deletions"], "updated_at": node["updatedAt"],
        "ci": (rollup or {}).get("state"), "merge_state": node["mergeStateStatus"], "mergeable": node["mergeable"],
        "review_decision": node.get("reviewDecision"), "review_requests": people, "review_request_teams": teams,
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


def _shape(data: dict, branches, numbers, issues, first: bool) -> dict:
    repo = data.get("repository")
    if not isinstance(repo, dict):
        raise gh_repo.GhStop("GitHub 이 레포를 돌려주지 않았다 — origin 이 가리키는 레포에 접근할 수 있는지 확인한다")
    out = {"by_branch": {}, "branch_more": [], "by_number": {}, "issues": {}, "missing": []}
    if first:
        pulls = repo["pullRequests"]
        out.update(login=(data.get("viewer") or {}).get("login"), open_issues=repo["issues"]["totalCount"],
                   prs=[_open_pr(n) for n in _nodes(pulls)],
                   prs_more=bool((pulls.get("pageInfo") or {}).get("hasNextPage")))
    for i, branch in enumerate(branches):
        conn = repo.get("b%d" % i)
        if conn is not None:
            out["by_branch"][branch] = [_epic_pr(n) for n in _nodes(conn)]
            if (conn.get("pageInfo") or {}).get("hasNextPage"):
                out["branch_more"].append(branch)
    for i, number in enumerate(numbers):
        if "n%d" % i in repo:
            node = repo["n%d" % i]
            out["by_number"][number] = _epic_pr(node) if isinstance(node, dict) else None
    for i, number in enumerate(issues):
        node = repo.get("i%d" % i)
        if isinstance(node, dict) and node.get("__typename") == "Issue":
            out["issues"][number] = {k: node[k] for k in ("number", "title", "state", "url")}
    out["missing"] = [n for alias, n in _number_aliases(numbers, issues) if alias in repo and repo[alias] is None]
    return out


def _number_aliases(numbers, issues) -> list:
    return [("n%d" % i, n) for i, n in enumerate(numbers)] + [("i%d" % i, n) for i, n in enumerate(issues)]


def _ask(cwd: str, batch: tuple, timeout: float, first: bool) -> dict:
    """묶음 하나를 질의 하나로 묻는다. gh 실패 · 응답 꼴이 다름은 GhStop."""
    branches, numbers, issues = batch
    query, variables = build_query(branches, numbers, issues, first)
    data = gh_repo.gh_graphql(cwd, query, variables, timeout,
                              missing_ok=[("repository", alias) for alias, _n in _number_aliases(numbers, issues)])
    try:
        return _shape(data, branches, numbers, issues, first)
    except (KeyError, TypeError, AttributeError) as exc:
        raise gh_repo.GhStop("GitHub GraphQL 응답의 꼴이 예상과 다르다(%s: %s)" % (type(exc).__name__, exc))


def read(cwd: str, branches: list, numbers: list, issues: list, timeout: float = 20.0, budget=None) -> dict:
    """모든 질의를 합친 결과: `login` · `open_issues` · `prs` · `prs_more` · `by_branch`(브랜치 → 에픽 PR 목록) ·
    `branch_more`(PR 이 한 쪽에 다 들어오지 않은 브랜치) · `by_number`(번호(int) → 에픽 PR 또는 None) ·
    `issues`(번호(int) → {number, title, state, url}) · `missing`(GitHub 이 찾지 못한 PR · 이슈 번호, 정렬한 int 목록) · `cut`(답을 받지 못한 별칭 수) · `cut_reason`(그 까닭 한 줄, 없으면 None).
    응답에 없는 별칭과 답을 받지 못한 별칭은 싣지 않는다 — PR 이 없는 브랜치는 빈 목록이다.
    `timeout` 은 질의 하나의 한도(초), `budget` 은 모든 질의를 합친 한도(초, None 이면 `timeout`)다.
    번호 · 이슈 별칭의 NOT_FOUND 만은 질의를 멈추지 않는다 — 그 번호는 `by_number` 에서 None, `issues` 에서 빠지고
    `missing` 에 든다. 그 밖의 gh 실패 · 응답 꼴이 다름은 첫 질의면 GhStop, 뒤 질의면 거기서 멈추고 `cut` 에 싣는다."""
    budget = timeout if budget is None else budget
    end = time.monotonic() + budget
    batches = _batches(branches, numbers, issues)
    out = _ask(cwd, batches[0], min(timeout, budget), True)
    out.update(cut=0, cut_reason=None)
    for at, batch in enumerate(batches[1:], 1):
        left, why = end - time.monotonic(), None
        if left <= 0:
            why = "GitHub 을 읽는 시간을 다 썼다"
        else:
            try:
                got = _ask(cwd, batch, min(timeout, left), False)
            except gh_repo.GhStop as exc:
                why = str(exc)
        if why:
            out.update(cut=sum(len(group) for rest in batches[at:] for group in rest), cut_reason=why)
            break
        for key in ("by_branch", "by_number", "issues"):
            out[key].update(got[key])
        for key in ("missing", "branch_more"):
            out[key] += got[key]
    out["missing"] = sorted(set(out["missing"]))
    return out
