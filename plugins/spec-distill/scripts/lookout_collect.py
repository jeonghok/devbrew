#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_collect.py — Lookout 수집기의 명령줄과 조립. 읽기만 한다.

git 과 파일을 바꾸지 않고 원격을 받아 오지(fetch) 않는다. 바깥에 묻는 것은 GitHub 질의(`gh_repo` 를 거쳐)와 Claude Code 의
세션 목록(`claude agents --json`)뿐이다. 단계는 컨트롤 플레인이 낸 낱말 그대로 싣고 다시 계산하지 않는다.

명령:
  status [--no-github] <폴더>…
      폴더마다 git 공용 폴더의 실제 경로로 같은 레포(worktree 포함)를 묶고, 레포마다의 현황을 「출력 꼴」(schema 2)의 JSON
      한 덩어리로 stdout 에 낸다. git 레포가 아니거나 없는 폴더는 `skipped` 에 싣는다. `--no-github` 면 GitHub 을 묻지 않는다.
  doc --folder <폴더> --branch <브랜치> --path <레포 상대경로> [--commit <커밋>]
      문서 하나의 본문 — `lookout_doc.read_doc` 의 결과에 `schema` 를 더해 낸다.

종료 코드:
  0 — 읽지 못한 부분이 있어도 0 이다. 사유는 출력에 있다(status 는 `problems`, doc 는 `ok: false` 와 `reason`).
  2 — 인자가 틀렸다(status 에 폴더가 하나도 없다 · doc 에 빠진 인자가 있다).
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import stat
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import control_plane as cp  # noqa: E402
import gh_repo  # noqa: E402
import lookout_doc as ld  # noqa: E402
import lookout_epics as le  # noqa: E402
import lookout_github as lg  # noqa: E402
import lookout_sessions as ls  # noqa: E402
from state_path import state_root_for_common  # noqa: E402

SCHEMA = 2
BUDGET = cp.SHOW_BUDGET      # 폴더 하나의 확인 · `doc` 의 문서 하나(초) — 컨트롤 플레인 화면과 같은 값
# 레포 하나의 현황은 몫마다 시간(초)을 따로 잰다 — 앞 몫이 제 시간을 다 써도 뒤 몫은 제 시간으로 시작한다.
MAP_BUDGET = 60.0            # worktree 목록과 지도 — 로드맵마다 상태를 계산해서 가장 오래 걸린다
GH_BUDGET = 30.0             # GitHub — 물을 것 모으기와 질의 전부. 별칭이 많으면 질의가 여럿이다
GH_TIMEOUT = 20.0            # GitHub 질의 하나 — 멈춘 질의 하나가 GitHub 몫을 다 쓰지 않게
DOCS_BUDGET = 30.0           # 로드맵 문서 전부 — 로드맵 · 스펙 · 계획의 글과 커밋 시각, 끝난 에픽의 계획 찾기까지
# `status` 한 번 전체의 상한(초) — 화면이 수집기를 180초 제한으로 부른다. 몫의 시간은 그 몫의 예산과 전체에서 남은 시간
# 가운데 작은 쪽이고, 전체가 다 된 뒤에 차례가 온 레포와 세션 기록은 읽지 않는다(폴더 확인 · GitHub 주소 찾기(`git remote` ·
# `ssh -G`) · 세션 목록은 이 상한 밖이다. 세션 기록은 읽기 시작할 때만 남은 시간을 본다).
TOTAL_BUDGET = 150.0
GH_KEYS = ("login", "open_issues", "prs", "prs_more")
NOT_A_REPO_RC, NOT_A_REPO = 128, "not a git repository"   # git 이 레포 밖에서 내는 종료 코드와 오류 글(LC_ALL=C)


def _why(exc) -> str:
    return "%s: %s" % (type(exc).__name__, exc)


def _problem(repo, part: str, ref: str, reason: str) -> dict:
    return {"repo": repo, "part": part, "ref": ref, "reason": reason}


def _left(total) -> float:
    """전체 시한에서 남은 초 — 다 됐으면 0."""
    return max(0.0, total.end - time.monotonic())


def _share(total, budget: float):
    """몫의 시한 — 그 몫의 예산과 전체에서 남은 시간 가운데 작은 쪽."""
    return cp.Deadline(min(budget, _left(total)))


OUT_OF_TIME = "수집 전체의 시간(%d초)이 다 되어 %%s 읽지 못했다" % TOTAL_BUDGET


def _git(folder: str, deadline, *args):
    """(rc, 표준 출력 글). 폴더가 없거나 git 을 실행하지 못하면 rc 127."""
    rc, out = cp.run_bounded(["git", *args], folder, cp.git_env(), deadline, "git " + args[0])
    return rc, out.decode("utf-8", "surrogateescape")


# ── 폴더 → 레포 ───────────────────────────────────────────────────────────────

def common_dir(folder: str) -> tuple:
    """(공용 폴더의 실제 경로 | None, 확인하지 못한 사유 | None). 없거나 · 폴더가 아니거나 · git 이 「레포가 아니다」 라고 하면
    (None, None) — 그때만 레포가 아님을 확인한 것이다. 폴더를 볼 수 없거나(권한 등) · git 을 실행하지 못했거나 · 시간을 넘겼거나 · git 이 다른 까닭으로 멈췄으면
    (예: safe.directory 거절) 사유를 돌려준다. git 의 오류 글은 영어(LC_ALL=C)로 받아 그 낱말로 가른다."""
    try:
        mode = os.stat(folder).st_mode
    except (FileNotFoundError, NotADirectoryError):
        return None, None
    except OSError as exc:
        return None, "폴더를 볼 수 없어 git 레포인지 확인하지 못했다(%s)" % _why(exc)
    if not stat.S_ISDIR(mode):
        return None, None
    try:
        p = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=folder,
                           stdin=subprocess.DEVNULL, capture_output=True, timeout=BUDGET,
                           env=cp.git_env())
    except subprocess.TimeoutExpired:
        return None, "git rev-parse 가 %d초 안에 끝나지 않아 git 레포인지 확인하지 못했다" % BUDGET
    except OSError as exc:
        return None, "git 을 실행하지 못해 git 레포인지 확인하지 못했다(%s)" % _why(exc)
    out = p.stdout.decode("utf-8", "surrogateescape").strip()
    if p.returncode == 0 and out:
        return os.path.realpath(out), None
    err = p.stderr.decode("utf-8", "replace").strip()
    if p.returncode == NOT_A_REPO_RC and NOT_A_REPO in err:
        return None, None
    first = next((line for line in err.splitlines() if line.strip()), "")
    return None, "git rev-parse 가 %d 로 끝나 git 레포인지 확인하지 못했다 — %s" % (p.returncode, first[:200])


def group(folders: list) -> tuple:
    """([(공용 폴더, [받은 폴더 글자 그대로…])], [건너뛴 폴더], [problems 줄]) — 레포는 처음 받은 차례. 건너뛴 폴더는
    없거나 git 이 레포가 아니라고 한 것뿐이고, 확인하지 못한 폴더는 problems 줄(repo 는 받은 폴더 글자)이다."""
    groups, skipped, problems = {}, [], []
    for folder in folders:
        common, why = common_dir(folder)
        if why:
            problems.append(_problem(folder, "roadmap", "", why))
        elif common is None:
            skipped.append(folder)
        else:
            groups.setdefault(common, []).append(folder)
    return list(groups.items()), skipped, problems


def worktrees(folder: str, deadline) -> list:
    """`git worktree list --porcelain` 의 worktree 경로들 — 첫째가 주 worktree 다. 읽지 못하면 RuntimeError."""
    rc, out = _git(folder, deadline, "worktree", "list", "--porcelain", "-z")
    if rc != 0:
        raise RuntimeError("git worktree list 가 %d 로 끝났다" % rc)
    return [f[len("worktree "):] for f in out.split("\0") if f.startswith("worktree ")]


def github_url(folder: str):
    """origin 의 웹 주소 — SSH 별칭은 실제 호스트로 푼다. origin 을 못 읽거나 호스트를 풀지 못하면 None."""
    slug = le.origin_slug(folder)
    return "https://%s/%s/%s" % slug if slug else None


# ── 레포 하나 ────────────────────────────────────────────────────────────────

def blank_repo(common: str, folders: list, github: bool) -> dict:
    return {"name": None, "top": None, "common": common, "github_url": None, "folders": list(folders),
            "default_branch": None, "default_commit": None, "roadmaps": [], "sessions": [], "github": None,
            "github_state": "failed" if github else "skipped"}


def read_github(repo: dict, folder: str, atlas: dict, add, total):
    """GitHub 질의 — 성공이면 그 결과(roadmap_entry 에 넘길 것), 첫 질의가 실패하면 None 이고 사유를 problems 에. 일부만
    받았으면 받은 것을 돌려주고 나머지의 수와 까닭을, PR 이 한 쪽에 다 들어오지 않아 일부만 읽은 브랜치가 있으면 그 이름을 problems 에."""
    deadline = _share(total, GH_BUDGET)
    try:
        branches, numbers, issues = le.wanted(folder, atlas, deadline)
        gh = lg.read(folder, branches, numbers, issues, timeout=GH_TIMEOUT, budget=deadline.left("gh"))
    except gh_repo.GhStop as exc:
        add("github", "", str(exc))
        return None
    except Exception as exc:  # noqa: BLE001 — 시간 초과 · 그 밖의 오류도 이 레포의 GitHub 칸만 비운다
        add("github", "", "GitHub 을 읽지 못했다 — %s" % _why(exc))
        return None
    repo["github"] = {k: gh[k] for k in GH_KEYS}
    repo["github_state"] = "ok"
    if gh.get("missing"):
        add("github", "", "GitHub 이 찾지 못한 PR · 이슈 번호: %s" % ", ".join("#%d" % n for n in gh["missing"]))
    if gh.get("cut"):
        add("github", "", "GitHub 에서 일부를 읽지 못했다 — %s. 읽지 못한 브랜치 · PR 번호 · 이슈: %d개"
            % (gh["cut_reason"], gh["cut"]))
    partly = le.partly_read(atlas, gh)
    if partly:
        add("github", "", "PR 이 많아 일부만 읽은 브랜치: %s" % ", ".join(partly))
    return gh


def fill_repo(repo: dict, trees: list, github: bool, problems: list, total):
    """repo 를 채운다 — 칸마다 읽는 대로 넣어서, 중간에 예외가 올라가도 읽힌 칸은 남는다. trees 에 worktree 경로를 더한다.
    problems 줄의 repo 는 top, worktree 목록을 읽지 못해 top 이 없으면 받은 첫 폴더 글자다. total 은 수집 전체의 시한이다."""
    first = repo["folders"][0]

    def add(part, ref, reason):
        problems.append(_problem(repo["top"] or first, part, ref, reason))

    deadline = _share(total, MAP_BUDGET)
    atlas = cp.atlas_empty(None)
    try:
        trees.extend(worktrees(first, deadline))
        repo["top"] = trees[0] if trees else None
        repo["name"] = os.path.basename(repo["top"].rstrip("/")) if repo["top"] else None
    except Exception as exc:  # noqa: BLE001 — 목록이 없으면 세션을 가를 수 없다. 지도는 남은 시간으로 읽는다
        add("sessions", "", "worktree 목록을 읽지 못해 이 레포의 세션을 싣지 못했다 — %s" % _why(exc))
    try:
        atlas = cp.atlas(first, deadline)
    except Exception as exc:  # noqa: BLE001 — 지도를 못 받으면 로드맵만 비운다
        add("roadmap", "", "로드맵 지도를 읽지 못했다 — %s" % _why(exc))
    else:
        if atlas.get("top") is None:   # `.git` 안이거나 작업 폴더가 없는 레포 — 지도가 사유 없이 비어 온다
            add("roadmap", "", "%s 에서 작업 폴더의 맨 위를 찾지 못해 로드맵을 읽지 못했다" % first)
    repo["default_branch"], repo["default_commit"] = atlas.get("default_branch"), atlas.get("default_commit")
    for why in (atlas.get("select_error"), atlas.get("no_default")):
        if why:
            add("roadmap", "", why)
    repo["github_url"] = github_url(first)
    gh = read_github(repo, first, atlas, add, total) if github else None
    state_root = state_root_for_common(Path(repo["common"]))
    deadline = _share(total, DOCS_BUDGET)
    for rel, report in atlas.get("items") or []:
        try:
            item, found = le.roadmap_entry(first, rel, report, atlas, state_root, gh, deadline)
        except Exception as exc:  # noqa: BLE001 — 그 로드맵만 빠진다
            add("roadmap", rel, "로드맵을 읽다가 멈췄다 — %s" % _why(exc))
            continue
        repo["roadmaps"].append(item)
        for part, ref, why in found:
            add(part, ref, why)


# ── 세션 ─────────────────────────────────────────────────────────────────────

def _inside(path: str, top: str) -> bool:
    return os.path.commonpath([path, top]) == top


def _record(session_id: str, total) -> tuple:
    """(세션 기록의 칸, [(칸, 사유)]) — 전체 시간이 다 됐거나 읽다가 멈추면 칸은 모두 None 이고 사유가 하나 붙는다."""
    if not _left(total):
        return dict.fromkeys(ls.FIELDS), [("record", OUT_OF_TIME % "세션 기록을")]
    try:
        return ls.read_record(session_id)
    except Exception as exc:  # noqa: BLE001 — 그 세션의 칸만 비운다
        return dict.fromkeys(ls.FIELDS), [("record", "세션 기록을 읽다가 멈췄다 — %s" % _why(exc))]


def attach_sessions(entries: list, problems: list, total):
    """세션 목록을 한 번 받아, 작업 폴더의 실제 경로가 어느 레포의 worktree 안인 세션을 그 레포에 싣는다. worktree 가
    겹치면(한 레포가 다른 레포의 폴더 안) 가장 깊은 worktree 의 레포다. 어느 레포의 안도 아닌 세션은 그 세션을 리더로 적은
    로드맵이 있는 첫 레포에 싣고, 그런 로드맵이 없으면 싣지 않는다. entries 는 [(repo, worktree 경로들)]. 세션 기록은
    전체 시한(total) 안에서만 읽고, 다 된 뒤의 세션은 목록의 칸만 싣는다."""
    try:
        rows = ls.list_sessions()
    except ls.SessionsStop as exc:
        problems.append(_problem(None, "sessions", "", str(exc)))
        return
    places = sorted(((os.path.realpath(t), i) for i, (_r, trees) in enumerate(entries) for t in trees),
                    key=lambda place: -len(place[0]))
    for row in rows:
        where = os.path.realpath(row["cwd"])
        hit = next((i for top, i in places if _inside(where, top)), None)
        if hit is None and row["session_id"]:
            hit = next((i for i, (repo, _trees) in enumerate(entries)
                        if any(r["conductor_session"] == row["session_id"] for r in repo["roadmaps"])), None)
        if hit is None:
            continue
        repo = entries[hit][0]
        fields, why = _record(row["session_id"], total)
        repo["sessions"].append(dict(row, **fields))
        for field, reason in why:
            problems.append(_problem(repo["top"], "session", "%s %s" % (row["session_id"], field), reason))


# ── 두 입구 ──────────────────────────────────────────────────────────────────

def collect(folders: list, github: bool = True) -> dict:
    """`status` 가 내는 dict(「출력 꼴」 schema 2). 한 레포를 읽다가 예외가 나면 그 레포의 읽힌 칸은 두고 사유를 problems 에
    싣는다 — 다른 레포는 그대로다."""
    collected_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    groups, skipped, problems = group(folders)
    total = cp.Deadline(TOTAL_BUDGET)
    entries = []
    for common, mine in groups:
        repo, trees = blank_repo(common, mine, github), []
        if not _left(total):   # 전체 시간이 다 됐다 — 이 레포는 빈 채로 두고 읽지 못한 칸마다 사유를 싣는다
            for part in ("roadmap", "sessions") + (("github",) if github else ()):
                problems.append(_problem(mine[0], part, "", OUT_OF_TIME % "이 레포를"))
            entries.append((repo, trees))
            continue
        try:
            fill_repo(repo, trees, github, problems, total)
        except Exception as exc:  # noqa: BLE001 — 이 레포만 멈춘다
            problems.append(_problem(repo["top"] or mine[0], "roadmap", "", "레포를 읽다가 멈췄다 — %s" % _why(exc)))
        entries.append((repo, trees))
    if entries:
        try:
            attach_sessions(entries, problems, total)
        except Exception as exc:  # noqa: BLE001 — 세션은 그때까지 실은 것만 두고, 나머지 자료는 그대로 낸다
            problems.append(_problem(None, "sessions", "", "세션을 싣다가 멈췄다 — %s" % _why(exc)))
    return {"schema": SCHEMA, "collected_at": collected_at, "skipped": skipped,
            "repos": [repo for repo, _t in entries], "problems": problems}


def read_doc(folder: str, branch: str, rel: str, commit) -> dict:
    try:
        got = ld.read_doc(folder, branch, rel, commit, cp.Deadline(BUDGET))
    except cp.TimedOut as exc:
        got = {"ok": False, "reason": "시간 초과(%s, %d초)" % (exc, BUDGET)}
    except Exception as exc:  # noqa: BLE001 — 거절과 같이 사유를 낸다
        got = {"ok": False, "reason": "문서를 읽지 못했다 — %s" % _why(exc)}
    return dict({"schema": SCHEMA}, **got)


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="lookout_collect.py", description="Lookout 수집기 — 레포마다의 현황 · 문서 본문을 JSON 으로.")
    sub = ap.add_subparsers(dest="cmd")
    sp = sub.add_parser("status")
    sp.add_argument("--no-github", action="store_true")
    sp.add_argument("folders", nargs="+")
    dp = sub.add_parser("doc")
    dp.add_argument("--folder", required=True)
    dp.add_argument("--branch", required=True)
    dp.add_argument("--path", required=True)
    dp.add_argument("--commit")
    args = ap.parse_args(argv)
    if args.cmd == "status":
        out = collect(args.folders, github=not args.no_github)
    elif args.cmd == "doc":
        out = read_doc(args.folder, args.branch, args.path, args.commit)
    else:
        ap.print_usage(sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
