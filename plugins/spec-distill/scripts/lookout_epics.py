#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_epics.py — Lookout 수집기의 로드맵 · 에픽 몫. 읽기만 한다.

컨트롤 플레인 지도(`control_plane.atlas`)의 보고서에 문서 · git 기록 · 지휘 표지 · GitHub 결과에서 읽은 칸을 얹어
「출력 꼴」 의 `roadmaps[]` 항목을 짓는다. 단계와 그 근거는 보고서의 낱말 그대로 싣고 다시 계산하지 않는다.

- `wanted(cwd, atlas, deadline)` — GitHub 질의에 넘길 (브랜치, 적힌 PR 번호, 이슈 번호).
- `roadmap_entry(cwd, rel, report, atlas, state_root, gh, deadline)` — (roadmaps[] 항목, [(part, ref, 사유)]).

로드맵 문서 · 묶음은 기본 브랜치 커밋에서, 스펙 · 계획은 그 블록의 끝 커밋(없으면 기본 브랜치 커밋)에서 읽는다.
git 은 `control_plane.run_bounded` 로 남은 시간 안에서 부른다 — 시간을 넘기면 `control_plane.TimedOut` 이 올라간다.
`roadmap_status.Git` 으로 읽는 끝난 에픽의 계획 찾기(`plans_on_default`)도 같은 마감 안에서 부른다(`_DeadlineGit`).
환경은 `control_plane.git_env` 다 — partial clone 에서 빠진 객체를 원격에서 받아 오지 않는다.
PR 귀속은 컨트롤 플레인(`control_plane.pr_fact`)과 같은 규칙이다: 에픽 PR 절에 적힌 번호가 있으면 그 PR 하나, 없으면 같은
레포에서 그 브랜치로 기본 브랜치에 연 PR 전부(기본 브랜치를 모르면 귀속하지 않는다).
"""
from __future__ import annotations

import functools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor_state as cs  # noqa: E402
import control_plane as cp  # noqa: E402
import gh_repo  # noqa: E402
import roadmap_model as R  # noqa: E402
import roadmap_status as RS  # noqa: E402
import team_files  # noqa: E402
import workflow_superpowers as WS  # noqa: E402

ISSUE_REF_RE = re.compile(r"(?<![0-9A-Za-z_&])#([0-9]+)(?![0-9A-Za-z_])")
ISSUE_URL_RE = re.compile(r"https?://([^/\s]+)/([^/\s]+)/([^/\s]+)/issues/([0-9]+)(?![0-9])")
INTERFACE_WORD = "인터페이스"
RECEIVES, GIVES = "받는 것", "넘기는 것"
DO, DONT = "한다: ", "안 한다: "
PR_STATE = dict(zip(cs.PR_STATES, ("open", "merged", "closed")))   # PR 캐시의 상태 낱말 → 출력 낱말
GH_STATES = ("open", "merged", "closed")
PR_KEYS = ("number", "state", "opened_at", "merged_at", "url", "branch")
UNCHECKED = (3, 4)   # 상태 계산의 검사 불가 종료 코드


# ── git ──────────────────────────────────────────────────────────────────────

def _git(cwd: str, deadline, *args):
    rc, out = cp.run_bounded(["git", *args], cwd, cp.git_env(), deadline, "git " + args[0])
    return rc, out.decode("utf-8", "replace")


class _DeadlineGit(RS.Git):
    """`roadmap_status.Git` 그대로이되 git 을 `control_plane.run_bounded` 로 받은 마감 안에서 부른다 — 넘기면
    `control_plane.TimedOut`. 허용 하위 명령 · 명령줄 · 환경은 `roadmap_status.Git` 의 것이다. git 을 띄우지 못하면
    `roadmap_status.Git` 처럼 RuntimeError 로 멈춘다 — rc 로 돌려주면 물려받은 `blob` 이 None(「없음」)으로 읽는다."""

    def __init__(self, cwd: str, deadline):
        super().__init__(cwd)
        self.deadline = deadline

    def run_err(self, *args, env=None, text=None):
        if not args or args[0] not in RS.GIT_ALLOWED:
            raise RuntimeError("허용하지 않은 git 하위 명령: %r" % (args[:1],))
        try:
            rc, out, err = cp.run_bounded(["git", "-c", "core.quotePath=false", *args], self.cwd,
                                          self.env if env is None else env, self.deadline, "git " + args[0],
                                          data=None if text is None else text.encode("utf-8"), err=True, launch_raises=True)
        except OSError as exc:
            raise RuntimeError("git 을 실행하지 못했다: %s" % exc)
        return rc, out.decode("utf-8", "replace"), err.decode("utf-8", "replace")


def _show(cwd: str, deadline, commit, path: str):
    """그 커밋의 파일 글. 커밋이 없거나 파일이 없으면 None."""
    if not commit:
        return None
    rc, out = _git(cwd, deadline, "show", "%s:%s" % (commit, path))
    return out if rc == 0 else None


def _absent(cwd: str, deadline, commit, path: str) -> bool:
    """그 커밋에 그 경로가 원래 없는가 — git 이 목록에 없다고 답했을 때만 참이다. 확인하지 못하면 거짓."""
    if not commit:
        return False
    rc, out = _git(cwd, deadline, "ls-tree", "--full-tree", "--name-only", commit, "--", path)
    return rc == 0 and not out.strip()


def _log_line(cwd: str, deadline, args: list, last: bool):
    """(시각 | None, 사유 | None) — `git log … --format=%cI` 출력의 마지막(last) 또는 첫 줄."""
    rc, out = _git(cwd, deadline, "log", *args)
    if rc != 0:
        return None, "git log 이 %d 로 끝났다" % rc
    lines = out.split()
    return (lines[-1] if last else lines[0]) if lines else None, None


def first_commit_at(cwd: str, deadline, commit, path: str):
    if not commit:
        return None, None
    return _log_line(cwd, deadline, ["--diff-filter=A", "--format=%cI", commit, "--", path], last=True)


def approval_line(doc_text: str):
    """`## 지휘 기록` 줄 가운데 승인으로 읽히는 줄(approval_in) — 여럿이면 날짜가 가장 늦은 줄(같으면 뒤의 줄). 없으면 None.
    꼴이 깨진 기록은 roadmap_model.FormatError."""
    best = None
    for line in R.section_lines(doc_text, R.RECORD_HEADING) or []:
        date = R.approval_in([line])
        if date and (best is None or date >= best[0]):
            best = (date, line)
    return best[1] if best else None


# ── 문서에서 읽는 것 ─────────────────────────────────────────────────────────

@functools.lru_cache(maxsize=None)
def origin_slug(cwd: str):
    """(host, owner, repo) — SSH 별칭을 실제 호스트로 푼 값(`gh_repo.gh_slug`). origin 을 못 읽거나 호스트를 풀지 못하면
    None. `ssh -G` 를 로드맵마다 다시 부르지 않게 폴더마다 한 번만 푼다."""
    try:
        return gh_repo.gh_slug(cwd)
    except gh_repo.GhStop:
        return None


def origin_repo(cwd: str):
    """(host, owner, repo) 소문자 — 이슈 주소와 견주는 꼴. origin 을 모르면 None."""
    slug = origin_slug(cwd)
    return tuple(part.lower() for part in slug) if slug else None


def doc_issue_numbers(text: str, repo) -> list:
    """문서 글의 `#<숫자>` 와 그 레포(repo = origin_repo)의 이슈 주소가 가리키는 번호 — 정렬한 int 목록. 다른 레포의 주소와
    repo 가 None 일 때의 주소는 세지 않는다(이 레포에 그 번호로 물으면 다른 이슈가 나온다)."""
    found = {int(m.group(1)) for m in ISSUE_REF_RE.finditer(text or "")}
    for m in ISSUE_URL_RE.finditer(text or ""):
        if repo is not None and tuple(g.lower() for g in m.groups()[:3]) == repo:
            found.add(int(m.group(4)))
    return sorted(found)


def doc_title(text: str, fallback: str) -> str:
    """머리말 밖 첫 `# ` 줄, 없으면 fallback."""
    lines = (text or "").splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].strip() == "---"), 0)
    for line in lines[start:]:
        if line.startswith("# ") and line[2:].strip():
            return line[2:].strip()
    return fallback


def scope_parts(value) -> tuple:
    """로드맵 `범위` 칸 → (하는 것, 하지 않는 것). 하위 항목 꼴(`한다: …` · `안 한다: …`)과 한 줄 꼴(`한다 … / 안 한다 …`)."""
    if isinstance(value, list):
        return ([i[len(DO):] for i in value if i.startswith(DO)], [i[len(DONT):] for i in value if i.startswith(DONT)])
    m = team_files.SCOPE_RE.fullmatch(value or "")
    return ([m.group(1)], [m.group(2)]) if m else ([], [])


def interface_items(text: str, key: str) -> list:
    """제목에 「인터페이스」 가 든 절의 `- <key>: <값>` 줄 — 「없음」 이면 빈 목록, 아래 들여 쓴 목록 줄은 줄마다 하나.
    줄이 없으면 빈 목록."""
    prefix = "- %s:" % key
    in_section = in_fence = False
    out, taking = [], False
    for line in (text or "").splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("#"):
            in_section, taking = INTERFACE_WORD in line, False
            continue
        if not in_section:
            continue
        if line.startswith(prefix):
            value = line[len(prefix):].strip()
            if value and value != "없음":
                out.append(value)
            taking = True
        elif taking and line[:1] in (" ", "\t") and line.strip().startswith("- "):
            out.append(line.strip()[2:].strip())
        elif line.strip():
            taking = False
    return out


# ── PR 귀속 ──────────────────────────────────────────────────────────────────

def _number(text):
    digits = str(text or "").lstrip("#")
    return int(digits) if digits.isdigit() else None


def _from_gh(pr: dict) -> dict:
    out = dict((k, pr.get(k)) for k in PR_KEYS)
    out["state"] = pr.get("state") if pr.get("state") in GH_STATES else "unknown"
    return out


def _from_cache(row: dict) -> dict:
    return {"number": _number(row.get("번호")), "state": PR_STATE.get(row.get("상태"), "unknown"), "opened_at": None,
            "merged_at": None, "url": None, "branch": row.get("브랜치")}


def epic_prs(epic: str, branches: list, machine, gh, default_branch) -> tuple:
    """(에픽에 귀속한 PR, 모든 브랜치의 답을 받아 귀속까지 했는가 — 출력의 `prs_read`).

    귀속: 브랜치마다 적힌 번호가 있으면 그 PR 하나(GitHub 결과, 없으면 PR 캐시 줄, 둘 다 없으면 상태 unknown), 없으면 같은
    레포에서 그 브랜치로 기본 브랜치에 연 PR 전부(GitHub 결과, 그 브랜치의 답이 없으면 — 묻지 않았거나 답을 받지 못했으면 —
    PR 캐시 줄). 「그런 PR 없음」(찾지 못한 번호 · 빈 목록)도 받은 답이다."""
    rows = (machine or {}).get("PR") or []
    epic_rows = (machine or {}).get(cs.EPIC_PR) or []
    by_number = (gh or {}).get("by_number") or {}
    by_branch = (gh or {}).get("by_branch") or {}
    more = (gh or {}).get("branch_more") or []   # PR 이 많아 일부만 온 브랜치 — 온 것은 귀속하되 다 읽은 것이 아니다
    out, read = [], gh is not None
    for br in branches:
        number, row = cs.recorded_cache_row(epic_rows, rows, epic, br)
        if number is not None:
            read = read and _number(number) in by_number
            got = by_number.get(_number(number))
            if got:
                out.append(_from_gh(got))
            elif row is not None:
                out.append(_from_cache(row))
            else:
                out.append(dict(dict.fromkeys(PR_KEYS), number=_number(number), state="unknown", branch=br))
            continue
        read = read and bool(default_branch) and br in by_branch and br not in more
        if not default_branch:
            continue
        if gh is not None and br in by_branch:
            out.extend(_from_gh(p) for p in by_branch[br] if p.get("cross_repo") is False and p.get("base") == default_branch)
        else:
            out.extend(_from_cache(r) for r in rows if r.get("브랜치") == br and r.get("번호") != cs.NO_PR
                       and r.get("교차 레포") == "아니오" and r.get("baseRefName") == default_branch)
    return out, read


# ── 두 입구 ──────────────────────────────────────────────────────────────────

def wanted(cwd: str, atlas: dict, deadline) -> tuple:
    """(브랜치 목록, 적힌 PR 번호 목록(int), 이슈 번호 목록(int)) — 지도의 로드맵마다 블록의 브랜치 · 에픽 PR 절의 번호 ·
    기본 브랜치 커밋의 로드맵 문서가 가리키는 이슈. 기본 브랜치 커밋이 없으면 이슈 번호는 없다. 차례는 처음 본 차례."""
    branches, numbers, issues = [], [], set()
    repo = origin_repo(cwd)
    for rel, report in atlas.get("items") or []:
        for b in report.get("blocks") or []:
            branches.extend(br for br in b.get("branches") or [] if br not in branches)
        for row in ((report.get("machine") or {}).get(cs.EPIC_PR) or []):
            n = _number(row.get("번호"))
            if n is not None and n not in numbers:
                numbers.append(n)
        issues.update(doc_issue_numbers(_show(cwd, deadline, atlas.get("default_commit"), rel), repo))
    return branches, numbers, sorted(issues)


def partly_read(atlas: dict, gh: dict) -> list:
    """PR 이 많아 일부만 온 브랜치(`branch_more`) 가운데 그 목록으로 PR 을 읽는 에픽이 있는 것. 적힌 번호로 읽는 에픽뿐이면
    그 PR 은 다 읽은 것이라 뺀다(`epic_prs` 의 귀속과 같은 가름)."""
    leaning = set()
    for _rel, report in atlas.get("items") or []:
        recorded = (report.get("machine") or {}).get(cs.EPIC_PR) or []
        for b in report.get("blocks") or []:
            leaning.update(br for br in b.get("branches") or [] if cs.recorded_number(recorded, b.get("id"), br) is None)
    return [br for br in gh.get("branch_more") or [] if br in leaning]


def _document(cwd, deadline, commit, path: str, team: bool) -> tuple:
    """(문서 글 | None, 「 — <까닭>」) — 새 형식이면 링크를 따라간 파일의 글이다. 까닭은 새 형식의 링크일 때만 안다."""
    if not team or not commit:
        return _show(cwd, deadline, commit, path), ""
    git = _DeadlineGit(cwd, deadline).following()
    text = git.blob(commit, path)
    why = git.why(commit, path) if text is None else ""
    return text, " — " + why if why else ""


def _spec(cwd, deadline, tree, path, ref, problems, team=False):
    first, why = first_commit_at(cwd, deadline, tree, path)
    if why:
        problems.append(("epic", ref, "%s 처음 커밋된 때 — %s" % (path, why)))
    approved = None
    text, why = _document(cwd, deadline, tree, path, team)
    if text is None:
        problems.append(("epic", ref, "스펙을 읽지 못했다: %s%s" % (path, why)))
    try:
        line = approval_line(text or "")
    except R.FormatError as exc:
        line = None
        problems.append(("epic", ref, "%s 승인 줄 — %s" % (path, exc)))
    if line and tree:
        approved, why = _log_line(cwd, deadline, ["--reverse", "--format=%cI", "-S" + line, tree, "--", path], last=False)
        if why:
            problems.append(("epic", ref, "%s 승인된 때 — %s" % (path, why)))
    return {"path": path, "first_commit_at": first, "approved_at": approved}


def _plan(cwd, deadline, tree, path, ref, problems, team=False):
    first, why = first_commit_at(cwd, deadline, tree, path)
    if why:
        problems.append(("epic", ref, "%s 처음 커밋된 때 — %s" % (path, why)))
    text, why = _document(cwd, deadline, tree, path, team)
    if text is None:
        problems.append(("epic", ref, "계획을 읽지 못했다: %s%s" % (path, why)))
    return {"path": path, "first_commit_at": first,
            "tasks": [{"n": n, "title": t} for n, t in WS.task_heads(text or "")]}


def plans_on_default(cwd: str, commit, specs: list, plans_dir, deadline):
    """(계획 경로들, 사유 | None) — 끝 브랜치가 없는 블록(머지됨 · 다음 브랜치 없는 일부 머지)의 계획을 기본 브랜치 커밋에서
    찾는다. 상태 계산(roadmap_status)이 시작 흔적을 볼 때 쓰는 찾기 그대로다: `Git.grep_files` 로 스펙 경로가 적힌 계획
    파일을 고르고 `plan_specs` 로 `**Spec:**` 줄이 그 스펙을 가리키는 것만 남긴다. 단계는 건드리지 않는다.
    git 은 받은 마감 안에서 부른다(`_DeadlineGit`) — 넘기면 `control_plane.TimedOut`."""
    if not commit or not plans_dir:
        return [], "끝난 에픽의 계획을 찾지 못했다 — %s 를 모른다" % ("기본 브랜치 커밋" if not commit else "계획 자리(plans_dir)")
    git = _DeadlineGit(cwd, deadline)
    found = sorted({p for s in specs for p in git.grep_files(commit, s, plans_dir)
                    if RS.plan_specs(git.blob(commit, p) or "") & set(specs)})
    if git.failures:
        return found, "끝난 에픽의 계획 찾기 — %s" % git.failures[0]
    return found, None


def _epic(cwd, deadline, b, fields, atlas, report, gh, rel, problems) -> dict:
    ref = "%s %s" % (rel, b.get("id"))
    tree = b.get("tip") or atlas.get("default_commit")
    specs = b.get("specs") or []
    team = report.get("layout") == RS.team_layout.LAYOUT_TEAM
    does, does_not = scope_parts(fields.get("범위"))
    bundle_text = None
    if b.get("bundle"):   # 로드맵이 적은 경로라 파일이 아직 없을 수 있다 — 없는 것은 사유가 아니다
        bundle_text = _show(cwd, deadline, atlas.get("default_commit"), b["bundle"])
        if bundle_text is None and not _absent(cwd, deadline, atlas.get("default_commit"), b["bundle"]):
            problems.append(("epic", ref, "묶음을 읽지 못했다: %s" % b["bundle"]))
    branches = b.get("branches") or []
    # 상태 계산이 풀지 못한 블록(로드맵 형식 깨짐 · 모르는 형식 · 설정 오류)의 빈 목록은 「브랜치 없음」 이 아니라 「모름」 이다
    branches_unknown = not branches and b.get("stage") == RS.team_status.UNKNOWN
    if report.get("machine_error") or branches_unknown:   # 적힌 번호나 브랜치를 모른다 — 귀속하지 않는다(사유는 로드맵 줄)
        prs, read = [], False
    else:
        prs, read = epic_prs(b.get("id"), branches, report.get("machine"), gh, atlas.get("default_branch"))
    plans = b.get("plans") or []
    if not plans and specs and not b.get("tip"):   # 상태 계산은 끝 브랜치가 없는 블록의 계획을 내지 않는다
        plans, why = plans_on_default(cwd, atlas.get("default_commit"), specs, (report.get("settings") or {}).get("plans_dir"),
                                      deadline)
        if why:
            problems.append(("epic", ref, why))
    return {
        "id": b.get("id"), "title": b.get("title"), "stage": b.get("stage"), "reason": b.get("reason"),
        "deps": b.get("deps") or [],
        "branches": [{"branch": s.get("branch"), "tip": s.get("tip")} for s in b.get("branch_states") or []],
        "spec": _spec(cwd, deadline, tree, specs[0], ref, problems, team) if specs else None,
        "plans": [_plan(cwd, deadline, tree, p, ref, problems, team) for p in plans],
        "bundle": b.get("bundle"),
        "intent": R.field_text(fields["의도"]) if "의도" in fields else None,
        "does": does, "does_not": does_not,
        "receives": interface_items(bundle_text, RECEIVES), "gives": interface_items(bundle_text, GIVES),
        "prs": prs, "prs_read": read, "merged": sum(1 for p in prs if p["state"] == "merged"), "total": len(branches),
    }


def roadmap_entry(cwd: str, rel: str, report: dict, atlas: dict, state_root, gh, deadline) -> tuple:
    """(「출력 꼴」 의 roadmaps[] 항목, [(part, ref, 사유)]). 보고서가 검사 불가(exit 3 · 4)면 읽힌 칸만 싣고
    ("roadmap", rel, 사유) 를 더한다. 기계 상태를 읽지 못했으면(machine_error) 그 사유를 싣고 어느 에픽에도 PR 을 귀속하지
    않는다 — 적힌 번호가 없다는 것을 확인하지 못했다. issues 는 이 로드맵 문서가 가리키는 번호를 gh["issues"] 에서 찾은 것(번호 차례, gh 가
    None 이면 빈 목록)."""
    problems = []
    key = cp.folder_name(rel)
    if report.get("exit") in UNCHECKED:
        why = report.get("unknown_reasons") or report.get("format_errors") or ["상태 계산이 검사 불가로 끝났다"]
        problems.append(("roadmap", rel, " · ".join(str(w) for w in why)))
    if report.get("machine_error"):
        problems.append(("roadmap", rel, cp.machine_error_line(report["machine_error"])))
    text = _show(cwd, deadline, atlas.get("default_commit"), rel)
    if text is None:
        problems.append(("roadmap", rel, "로드맵 문서를 기본 브랜치 커밋에서 읽지 못했다"))
    meta, blocks, _records, _risks, _errors = R.parse_roadmap(text or "")
    fields = dict((b["id"], b["fields"]) for b in blocks)
    session = None
    if state_root is not None:
        try:
            session = cs.holder(cs.machine_dir(state_root, rel))
        except (cs.MachineError, OSError) as exc:
            problems.append(("roadmap", rel, "지휘 표지를 읽지 못했다 — %s" % exc))
    found = (gh or {}).get("issues") or {}
    numbers = doc_issue_numbers(text, origin_repo(cwd)) if gh is not None else []
    item = {
        "key": key, "title": doc_title(text, key), "path": rel, "layout": report.get("layout"),
        "source_brief": R.unquote(meta.get("source_brief") or "") or None,
        "conductor_session": session,
        "issues": [found[n] for n in numbers if n in found],
        "epics": [_epic(cwd, deadline, b, fields.get(b.get("id"), {}), atlas, report, gh, rel, problems)
                  for b in report.get("blocks") or []],
    }
    return item, problems
