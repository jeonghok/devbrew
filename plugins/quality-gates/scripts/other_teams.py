"""intent-critic 의 다른 팀 읽기 — 기본 브랜치 · 다른 작업(브랜치) 찾기 · 파일 겹침 · 팀 지도 ·
진행 중인 의도 문서 · 열린 PR · 상한 · 기록(`other-teams.md` 의 글).

git 은 `_git` 한 자리로만 부른다 — argv 목록(셸 없음) · `git -C <리포>`. 경로를 pathspec 으로
넘길 때는 `lit` 로 경로마다 `:(literal)` 접두를 붙인다(전역 `--literal-pathspecs` 는 쓰지 않는다).
rev 와 경로를 함께 받는 하위 명령(rev-list · log · diff · ls-tree)은 rev 뒤를 `--` 로 닫는다 — 작업
트리에 rev 와 같은 이름의 파일(`HEAD` · 기본 ref 경로)이 있어도 rev 로만 읽힌다. `log` 는
`--no-show-signature` 를 단다 — 사용자 설정 `log.showSignature` 가 서명 글을 출력에 섞지 않게. 파일 내용은
`intent_origin` 의 `read_tree` · `read_tracked`(추적되는 보통 파일만 · 링크 없음)로만 읽는다.
올리지 않은 브랜치(끝이 어느 원격 브랜치에서도 닿지 않는 로컬 브랜치)는 이름과 겹치는 파일 이름만 싣고
의도 문서 · diff 를 읽지 않는다.
리포를 바꾸는 명령은 쓰지 않는다. 네트워크는 `open_prs` 의 열린 PR 목록 한 번뿐이다.
이 모듈은 `adjudication` 을 쓰지 않는다.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from typing import List, Optional

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import doc_paths  # noqa: E402
import intent_origin as io_  # noqa: E402

FILE = "other-teams.md"
HEAD_OVERLAP = "## 겹치는 곳"
HEAD_UNVERIFIED = "## 확인 못 함"
HEAD_MAP = "## 팀 지도"
HEAD_WORK = "## 다른 작업"
HEAD_CAP = "## 상한"
DIFF_LINES = 120
PR_TIMEOUT = io_.GIT_TIMEOUT
PR_LIMIT = 200

# `## 겹치는 곳` 의 빈 자리 줄 — 겹침을 다 보고 없었음 · 겹침을 정하지 못함(침묵과 0 은 다른 사실이다).
NO_OVERLAP = "- 겹침 없음"
OVERLAP_UNKNOWN = "- 겹침 확인 못 함"
NOTHING_UNVERIFIED = "- 없음"
LINE_NO_ROADMAP = "로드맵 없음"
LINE_NO_DEFAULT = "기본 브랜치를 찾지 못함 — 다른 브랜치와 다른 로드맵을 읽지 않았다"
LINE_NAMES_UNKNOWN = "바뀐 파일 목록을 몰라 파일 겹침을 확인 못 함"
LINE_REFS_UNREADABLE = "브랜치 목록을 읽지 못함 — 다른 브랜치를 읽지 않았다"
LINE_INTERVIEW = "컨텍스트 쌓기 단계의 팀은 확인 못 함 — 그 문서의 표시가 설정에 없다"
LINE_WORKTREES_UNREADABLE = "다른 worktree 를 확인 못 함 — worktree 목록을 읽지 못함"
LINE_NO_FETCH = "원격 브랜치를 새로 받지 않았다 — 오래됐을 수 있다"
LINE_UNSEEN = ("다른 컴퓨터의 작업은 볼 수 없음 · "
               "이 컴퓨터의 올리지 않은 브랜치는 이름과 겹치는 파일만 본다")
# 올리지 않은 브랜치(끝이 어느 원격 브랜치에서도 닿지 않는 로컬 후보)의 작업 줄 표시 · 겹침 없는 그 수 줄 ·
# 가르는 물음이 실패한 실행의 줄.
MARK_UNPUSHED = "올리지 않은 브랜치 — 내용은 읽지 않았다"
LINE_UNPUSHED = "올리지 않은 브랜치 %d개 — 겹침 없음 · 내용은 읽지 않았다"
LINE_PUSH_UNKNOWN = "올린 브랜치인지 가르지 못해 로컬 브랜치 %d개의 내용을 읽지 않았다"
# 브랜치 하나의 읽기가 예외로 끝남(그 브랜치만 빠진다) · 문서 머리가 YAML 로 읽히지 않음.
LINE_BRANCH_FAILED = "브랜치 %s 를 읽지 못함 — %s"
LINE_FRONTMATTER = "%s 의 %s 머리를 읽지 못함 — 의도 문서인지 확인 못 함"
LINE_NO_EPIC = "로드맵 %s 를 읽었지만 에픽 블록을 찾지 못함 — 글자 꼴이 다를 수 있다"
LINE_PR_LIMIT = "열린 PR 이 조회 상한에 닿아 일부를 못 봤을 수 있다"
LINE_DIVERGED = "같은 이름의 원격 사본이 갈라져 있다 — %s"
LINE_FOLDED = "같은 이름의 원격 사본 %d개를 로컬 브랜치와 한 작업으로 묶었다"
# 원격 후보(앞섬 · 리뷰 범위 밖 갈라짐으로 남긴 원격 사본)의 작업 줄 표시 · 작업 줄이 없는 그 후보의 수 줄.
MARK_LOCAL_COMMITS = "원격에 없는 로컬 커밋은 파일 이름만 겹침에 넣었다 — 내용은 읽지 않았다"
LINE_LOCAL_COMMITS = ("원격에 없는 로컬 커밋이 있는 브랜치 %d개 — 겹침 · 의도 문서 없음 · "
                      "그 커밋은 내용을 읽지 않았다")
LINE_SIBLINGS = "토픽 리뷰의 형제 브랜치 %d개를 다른 팀에서 뺐다 — 이번 리뷰 범위다"
LINE_REVIEW_RECORDS = "리뷰 기록 %d개는 다른 팀 근거로 싣지 않았다"
LINE_TIMEOUTS = "git 읽기 %d번이 시간 한도 %d초를 넘겨 그 읽기를 확인 못 함"
# 다른 브랜치 문서를 읽지 못한 사유(시간 한도 · 링크 · 보통 파일 아님 · 경로 꼴) — 그 브랜치 끝에 없는 문서
# (`REASON_UNTRACKED` — 지웠거나 옮긴 문서)는 싣지 않는다.
LINE_DOC_UNREAD = "%s 의 %s 를 읽지 못함 — %s"
# 끝 커밋 이름표(브랜치 목록)를 읽지 못한 실행 — PR 마다의 「그 브랜치가 이 리포에 없다」 대신 한 줄.
LINE_PRS_UNMATCHED = "브랜치 목록을 읽지 못해 열린 PR %d개를 견주지 못했다"
PR_NO_GH = "gh 없음"
PR_NO_ORIGIN = "origin 을 읽지 못함"
PR_TIMED_OUT = "시간 초과"
PR_BAD_REPLY = "gh 응답을 읽지 못함"
# 열린 PR 목록에서 읽는 칸 — 포크 PR 은 머리 브랜치 이름이 이 리포의 이름과 겹칠 수 있어 따로 가린다.
PR_FIELDS = "number,title,headRefName,isCrossRepository"

_EPIC_MARK = "- 의도:"
_EPIC_KEYS = (_EPIC_MARK, "- 범위:", "- 의존:", "- 경로 예약:")
_DECISIONS = "## 결정 기록"

ORIGIN_HEAD = "refs/remotes/origin/HEAD"
_REMOTES = "refs/remotes/"
_HEADS = "refs/heads/"
_SHORT_PREFIXES = ("refs/remotes/origin/", _HEADS, _REMOTES)


_TIMEOUTS = [0]  # 이 모듈의 git 호출 가운데 시간 한도를 넘긴 수 — `collect` 가 시작에 비운다


def _git(repo: str, *args: str):
    try:
        return subprocess.run(["git", "-C", repo] + list(args), capture_output=True,
                              timeout=PR_TIMEOUT)
    except subprocess.TimeoutExpired:
        _TIMEOUTS[0] += 1
        return io_.TIMED_OUT
    except (OSError, ValueError):
        return None


def lit(path: str) -> str:
    return ":(literal)" + path


def _ok(proc) -> bool:
    return proc is not None and proc.returncode == 0


def _text(raw: bytes) -> str:
    # surrogateescape — 읽은 경로를 다시 git 인자로 넘길 때 바이트가 그대로 돌아간다.
    return raw.decode("utf-8", "surrogateescape")


def _rev_ok(rev: str) -> bool:
    """git 인자로 넘길 rev — 비어 있지 않고 `-` 로 시작하지 않으며 한 줄."""
    if not rev or rev.startswith("-"):
        return False
    for ch in rev:
        if ord(ch) < 32 or ord(ch) == 127:
            return False
    return True


def _short_name(ref: str) -> str:
    for prefix in _SHORT_PREFIXES:
        if ref.startswith(prefix) and len(ref) > len(prefix):
            return ref[len(prefix):]
    return ref


def default_branch(repo: str) -> Optional[tuple]:
    """`(짧은 이름, 전체 ref)` — origin/HEAD 의 대상이 실제로 있을 때만."""
    sym = _git(repo, "symbolic-ref", "--quiet", ORIGIN_HEAD)
    if not _ok(sym):
        return None
    ref = _text(sym.stdout).strip()
    if not ref.startswith("refs/") or not _rev_ok(ref):
        return None
    verify = _git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}")
    if not _ok(verify):
        return None
    return (_short_name(ref), ref)


def _ancestor(repo: str, older: str, newer: str) -> Optional[bool]:
    """`older` 가 `newer` 의 조상인가 — git 이 답하지 못하면(실패 · 시간 한도) None."""
    proc = _git(repo, "merge-base", "--is-ancestor", older, newer)
    if proc is None or proc.returncode not in (0, 1):
        return None
    return proc.returncode == 0


def _newest(repo: str, copies: List[tuple]) -> Optional[tuple]:
    """`copies`(ref 이름 순) 가운데 나머지 모두를 조상으로 품은(또는 끝이 같은) 첫 사본 — 없거나 git 이
    답하지 못하면 None."""
    for ref, sha in copies:
        if all(other == sha or _ancestor(repo, other, sha)
               for _other_ref, other in copies if _other_ref != ref):
            return ref, sha
    return None


def _not_older(repo: str, copies: List[tuple]) -> List[tuple]:
    """`copies`(ref 이름 순) 가운데 다른 사본의 조상으로 밝혀지지 않은 것 — 끝이 같은 사본은 이름 순 첫 것만.
    git 이 답하지 못한 물음은 조상이 아닌 것으로 본다(그 사본을 남긴다)."""
    out = []
    for i, (ref, sha) in enumerate(copies):
        older = False
        for j, (_other_ref, other) in enumerate(copies):
            if i == j:
                continue
            if other == sha:
                older = j < i
            else:
                older = _ancestor(repo, sha, other) is True
            if older:
                break
        if not older:
            out.append((ref, sha))
    return out


def _same_name_drops(repo: str, refs: List[tuple], end: str) -> tuple:
    """같은 이름의 원격 사본을 가른다 → (버릴 ref 이름들, 묶은 수, 갈라진 로컬 이름들, carry).

    `carry` 는 남긴 원격 ref(전체 이름) → 그 로컬 끝 sha 다. 원격에 올라간 글은 읽고 로컬에만 있는
    커밋은 바뀐 파일 이름만 겹침에 넣는다. 한 로컬 이름의 원격 사본들을 함께 갈라 carry 는 한 이름에
    많아야 하나다.
    - 로컬이 원격의 조상이면(앞선 사본) 로컬을 버리고 묶음으로 센다.
    - 원격이 로컬의 조상이면(뒤처진 사본) 묶음으로 센다. 로컬 끝이 같은 이름의 다른 사본과 같거나 앞선
      사본에 들면 그 사본을 버린다(로컬 끝은 이미 원격에 있다). 아니면 뒤처진 사본 가운데 가장 새것
      (`_newest`) 하나를 남겨 carry 에 싣고 로컬과 나머지 사본을 버린다 — 가장 새것을 가르지 못하면
      뒤처진 사본을 모두 버리고 로컬을 남긴다(로컬 끝은 올린 브랜치인지 따로 가른다).
    - 서로 조상이 아니면(갈라짐) 로컬 이름을 갈라짐에 남기고 묶음으로 세지 않는다. 로컬 끝이 리뷰
      끝(`end`)에 들거나 git 이 그것을 답하지 못하면 원격을 버린다(리뷰받는 브랜치의 옛 글을 읽지
      않는다). 아니면 다른 갈라진 사본의 조상으로 밝혀진 사본만 버리고 나머지는 모두 남긴다(`_not_older`
      — 가장 새것을 가르지 못하면 사본마다 남는다). 로컬 끝이 이미 원격에 있거나 뒤처진 사본이 있으면 남긴
      사본은 모두 로컬 끝을 싣지 않는 원격 줄이다(로컬 끝은 그쪽 줄에 실린다). 아니면 이름 순 첫 사본
      하나만 carry 에 싣고 로컬을 버린다.
    - 원격이 로컬의 조상인지 git 이 답하지 못하면 그 사본과 로컬을 둘 다 둔다.
    - 사본끼리의 조상 물음을 git 이 답하지 못하면 갈라진 사본은 남기고(`_not_older`) 뒤처진 사본은 가장 새것을
      가르지 못한 것으로 보아 모두 버린다(`_newest`) — 둘이 다르게 넘어진다.
    """
    local: dict = {}
    for ref, sha in refs:
        if ref.startswith(_HEADS):
            local[ref[len(_HEADS):]] = (ref, sha)
    copies: dict = {}
    for ref, sha in sorted(refs):
        if not ref.startswith(_REMOTES):
            continue
        _remote, _sep, name = ref[len(_REMOTES):].partition("/")
        if name in local:
            copies.setdefault(name, []).append((ref, sha))
    drops: set = set()
    folded = 0
    diverged: set = set()
    carry: dict = {}
    for name in sorted(copies):
        local_ref, local_sha = local[name]
        pushed = False
        behind: List[tuple] = []
        split: List[tuple] = []
        for ref, sha in copies[name]:
            if sha == local_sha:
                pushed = True
                continue
            remote_old = _ancestor(repo, sha, local_sha)
            if remote_old:
                behind.append((ref, sha))
                folded += 1
            elif remote_old is False:
                local_old = _ancestor(repo, local_sha, sha)
                if local_old:
                    pushed = True
                    drops.add(local_ref)
                    folded += 1
                elif local_old is False:
                    split.append((ref, sha))
                    diverged.add(name)
        if split:
            if _ancestor(repo, local_sha, end) is not False:
                kept: List[tuple] = []
            else:
                kept = _not_older(repo, split)
            for copy in split:
                if copy not in kept:
                    drops.add(copy[0])
            if kept and not (pushed or behind):
                # 로컬 끝은 이름 순 첫 사본 하나에만 싣는다(표시 한 줄). 그 밖의 남긴 사본과, 로컬 끝이 다른 줄
                # (로컬 · 앞선 사본 · 뒤처진 사본)에 실릴 때의 남긴 사본은 로컬 끝을 싣지 않는 원격 줄이다.
                drops.add(local_ref)
                carry[kept[0][0]] = local_sha
        if behind:
            keep = None if pushed else _newest(repo, behind)
            _keep_one(behind, keep, local_ref, local_sha, drops, carry)
    return drops, folded, sorted(diverged), carry


def _keep_one(copies: List[tuple], keep: Optional[tuple], local_ref: str, local_sha: str,
              drops: set, carry: dict) -> None:
    """`copies` 가운데 `keep` 하나만 남겨 carry 에 싣고 로컬을 버린다 — `keep` 이 None 이면 모두 버린다."""
    for ref, _sha in copies:
        if keep is not None and ref == keep[0]:
            drops.add(local_ref)
            carry[ref] = local_sha
        else:
            drops.add(ref)


def _unpushed(repo: str, local_shas: List[str]) -> Optional[set]:
    """`local_shas` 가운데 어느 원격 브랜치에서도 닿지 않는 끝 — git 에 한 번 묻는다. 답하지 못하면 None."""
    tips = sorted(set(local_shas))
    if not tips:
        return set()
    if not all(_rev_ok(tip) for tip in tips):
        return None
    proc = _git(repo, "rev-list", *tips, "--not", "--remotes", "--")
    if not _ok(proc):
        return None
    return set(_text(proc.stdout).split()) & set(tips)


def _tips(repo: str, end: str, notes: Optional[dict] = None) -> Optional[List[dict]]:
    """후보 `{"name", "sha", "time", "local_sha", "unpushed"}` — `(끝 커밋, local_sha)` 하나에 하나.
    읽지 못하면 None.

    같은 이름의 원격 사본은 접기 전에 가른다(`_same_name_drops` — 리뷰 끝 `end` 를 넘긴다).
    `local_sha` 는 앞섬 · 리뷰 범위 밖 갈라짐으로 남긴 원격 후보의 로컬 끝, 아니면 None. 접는 열쇠에
    `local_sha` 를 넣어 끝이 같아도 로컬 끝이 다른 후보는 따로 남는다(로컬 끝을 잃지 않게). 같은 열쇠
    안에서는 로컬 브랜치 이름이 이긴다.
    `unpushed` 는 남은 로컬 후보의 끝이 어느 원격 브랜치에서도 닿지 않을 때 참이다(`_unpushed` — 로컬
    후보가 있을 때만 한 번 묻는다). 그 물음이 답하지 못하면 로컬 후보를 모두 참으로 둔다(원격 사본과 끝이
    같아 하나로 접힌 로컬도).
    `notes` 가 있으면 `notes["folded"]`(묶은 수) · `notes["diverged"]`(갈라진 로컬 이름들) ·
    `notes["push_unknown"]`(가르는 물음이 답하지 못했을 때 로컬 후보 수, 아니면 0) 을 채운다.
    """
    proc = _git(repo, "for-each-ref",
                "--format=%(refname)%00%(objectname)%00%(committerdate:unix)",
                "refs/heads", "refs/remotes")
    if not _ok(proc):
        return None
    rows = []
    for line in _text(proc.stdout).split("\n"):
        fields = line.split("\0")
        if len(fields) != 3:
            continue
        if fields[0].startswith(_REMOTES) and fields[0].endswith("/HEAD"):
            continue
        rows.append(fields)
    drops, folded, diverged, carry = _same_name_drops(repo, [(f[0], f[1]) for f in rows], end)
    if notes is not None:
        notes["folded"] = folded
        notes["diverged"] = diverged
        notes["push_unknown"] = 0
    chosen = {}
    for ref, sha, when in rows:
        if ref in drops:
            continue
        local = ref.startswith(_HEADS)
        name = ref[len(_HEADS):] if local else ref[len(_REMOTES):]
        try:
            stamp = int(when)
        except ValueError:
            stamp = 0
        rank = (0 if local else 1, name)
        key = (sha, carry.get(ref))
        if key not in chosen or rank < chosen[key]["rank"]:
            chosen[key] = {"rank": rank, "name": name, "sha": sha, "time": stamp,
                           "local_sha": carry.get(ref), "unpushed": False}
    locals_ = [tip for tip in chosen.values() if tip["rank"][0] == 0]
    if locals_:
        unpushed = _unpushed(repo, [tip["sha"] for tip in locals_])
        for tip in locals_:
            tip["unpushed"] = unpushed is None or tip["sha"] in unpushed
        if unpushed is None and notes is not None:
            notes["push_unknown"] = len(locals_)
    out = []
    for tip in chosen.values():
        del tip["rank"]
        out.append(tip)
    return out


def _z_paths(raw: bytes) -> set:
    """`-z` 이름 목록 — NUL 로 나누고 빈 조각과 조각 앞의 커밋 구분 줄바꿈을 걷는다."""
    out = set()
    for piece in _text(raw).split("\0"):
        if piece.startswith("\n"):
            piece = piece[1:]
        if piece:
            out.add(piece)
    return out


def _merge_base(repo: str, a: str, b: str) -> Optional[str]:
    proc = _git(repo, "merge-base", a, b)
    if not _ok(proc):
        return None
    return _text(proc.stdout).strip() or None


def _later_base(repo: str, sha: str, default_ref: str, end: str) -> Optional[str]:
    """두 merge-base 가운데 뒤의 것 — 기본 쪽이 끝 쪽의 조상이면 끝 쪽, 아니면 기본 쪽."""
    on_default = _merge_base(repo, sha, default_ref)
    on_end = _merge_base(repo, sha, end)
    if on_default is None or on_end is None:
        return on_end if on_default is None else on_default
    if on_default == on_end:
        return on_default
    anc = _git(repo, "merge-base", "--is-ancestor", on_default, on_end)
    return on_end if _ok(anc) else on_default


def _changed_paths(repo: str, tips: List[str], default_ref: str, end: str) -> Optional[set]:
    """`tips` 에서 닿고 기본 브랜치에도 `end` 에도 없는 커밋이 바꾼 경로. 읽지 못하면 None."""
    log = _git(repo, "log", "--no-show-signature", "--no-merges", "--no-renames", "--format=",
               "--name-only", "-z", *tips, "--not", default_ref, end, "--")
    if not _ok(log):
        return None
    return _z_paths(log.stdout)


def _branch_entry(repo: str, name: str, sha: str, stamp: int, default_ref: str,
                  end: str, local_sha: Optional[str] = None, unpushed: bool = False) -> tuple:
    """`(항목 | None, 읽기 실패)` — 항목이 None 이고 실패가 아니면 다른 작업이 아니다.

    `local_sha` 가 있으면(원격 후보) 다른 작업인지 가르는 물음 · 겹침 경로를 원격 끝 `sha` 와 로컬
    끝 둘 다에서 모으고, 의도 문서를 고르는 경로(`doc_paths`)는 원격 끝에서만 모은다. `unpushed` 면
    `doc_paths` 는 빈 집합이다 — 겹침 경로(이름)만 모으고 내용은 읽지 않는다.
    """
    tips = [sha] if local_sha is None else [sha, local_sha]
    ahead = _git(repo, "rev-list", "--max-count=1", *tips, "--not", default_ref, end, "--")
    if not _ok(ahead):
        return None, True
    if not ahead.stdout.strip():
        return None, False
    paths = _changed_paths(repo, tips, default_ref, end)
    if paths is None:
        return None, True
    changed: set = set()
    for tip in tips:
        diff = _git(repo, "-c", "core.quotePath=false", "diff", "--no-color", "--no-ext-diff",
                    "--no-textconv", "--no-renames", "--name-only", "-z", default_ref, tip,
                    "--")
        if not _ok(diff):
            return None, True
        changed |= _z_paths(diff.stdout)
    if not paths & changed:
        return None, False
    if unpushed:
        readable: Optional[set] = set()
    elif local_sha is None:
        readable = paths
    else:
        readable = _changed_paths(repo, [sha], default_ref, end)
    if readable is None:
        return None, True
    base = None if unpushed else _later_base(repo, sha, default_ref, end)
    return {"name": name, "sha": sha, "time": stamp, "paths": paths, "doc_paths": readable,
            "base": base, "local_sha": local_sha, "unpushed": unpushed}, False


def other_work(repo: str, default_ref: str, end: str, notes: Optional[dict] = None) -> tuple:
    """`(항목들, 읽지 못한 브랜치 수)` — 기본 브랜치에도 `end` 에도 없는 커밋을 가진 브랜치.

    항목 `{"name", "sha", "time", "paths", "doc_paths", "base", "local_sha", "unpushed"}` 는
    이름 순이다. git 이 실패한 브랜치는 항목에 넣지 않고 수로 센다. 브랜치 목록부터 읽지 못하면
    (또는 rev 가 옵션 꼴이면) 수가 None 이다 — 「셀 수 없음」 은 0 이 아니다.
    """
    if not _rev_ok(default_ref) or not _rev_ok(end):
        return [], None
    tips = _tips(repo, end, notes)
    if tips is None:
        return [], None
    entries = []
    unreadable = 0
    for tip in sorted(tips, key=lambda t: (t["name"], t["sha"])):
        entry, failed = _branch_entry(repo, tip["name"], tip["sha"], tip["time"], default_ref,
                                      end, tip["local_sha"], tip["unpushed"])
        if failed:
            unreadable += 1
        elif entry is not None:
            entries.append(entry)
    return entries, unreadable


def mark_overlaps(branches: List[dict], names: Optional[set]) -> None:
    """항목마다 `"overlap"` — 바뀐 파일 목록(`names`)과 겹친 경로의 정렬된 목록."""
    for branch in branches:
        branch["overlap"] = sorted(branch["paths"] & names) if names is not None else []


# ---------------------------------------------------------------- 한 줄 값 · 팀 지도

def one_line(value: str) -> str:
    """기록의 머리 줄 · 앞 두 절에 쓰는 값 — 인쇄할 수 없는 글자(줄바꿈 · 짝 없는 surrogate 포함)는 `?`."""
    out = []
    for ch in value:
        out.append(ch if ch.isprintable() else "?")
    return "".join(out)


def _clean(text: str) -> str:
    """`\\n` · `\\t` 밖의 인쇄할 수 없는 글자(제어 · 방향 · 짝 없는 surrogate)를 `?` 로 — 근거 줄이 늘지 않고 기록 쓰기가 죽지 않게."""
    out = []
    for ch in text:
        out.append(ch if ch in "\n\t" or ch.isprintable() else "?")
    return "".join(out).encode("utf-8", "replace").decode("utf-8")


def _heading_depth(line: str) -> int:
    depth = len(line) - len(line.lstrip("#"))
    return depth if depth and line[depth:depth + 1] == " " else 0


def _epic_block_lines(block: List[str]) -> List[str]:
    """에픽 블록(`### ` 절)에서 머리 줄 · 의도 · 범위 · 의존 · 경로 예약 줄과 바로 딸린 들여쓴 줄."""
    out = [block[0]]
    keep = False
    for line in block[1:]:
        if line.startswith(_EPIC_KEYS):
            keep = True
            out.append(line)
        elif keep and line[:1] in (" ", "\t") and line.strip():
            out.append(line)
        else:
            keep = False
    return out


def _roadmap_parts(roadmap_text: str) -> tuple:
    """(에픽 블록들 — `- 의도:` 줄이 있는 `### ` 절, `## 결정 기록` 절의 줄들)."""
    epics: List[List[str]] = []
    decisions: List[str] = []
    current: Optional[List[str]] = None
    in_decisions = False
    for raw in roadmap_text.split("\n"):
        line = raw.rstrip("\r")
        depth = _heading_depth(line)
        if 0 < depth <= 2:
            current = None
            in_decisions = line.rstrip() == _DECISIONS
            if in_decisions:
                decisions.append(line)
            continue
        if in_decisions:
            decisions.append(line)
        elif depth == 3:
            current = [line]
            epics.append(current)
        elif current is not None:
            current.append(line)
    marked: List[List[str]] = []
    for block in epics:
        for line in block[1:]:
            if line.startswith(_EPIC_MARK):
                marked.append(block)
                break
    while decisions and not decisions[-1].strip():
        decisions.pop()
    return marked, decisions


def _map_body(marked: List[List[str]], decisions: List[str]) -> str:
    out: List[str] = []
    for block in marked:
        out.extend(_epic_block_lines(block))
    out.extend(decisions)
    return "".join(line + "\n" for line in out)


def epic_lines(roadmap_text: str) -> str:
    """로드맵의 에픽 블록(`- 의도:` 줄이 있는 `### ` 절)의 지도 줄 + `## 결정 기록` 절 통째."""
    return _map_body(*_roadmap_parts(roadmap_text))


def _unique(items) -> List[str]:
    out: List[str] = []
    for item in items:
        if item not in out:
            out.append(item)
    return out


def _commit_time(repo: str, rev: str, rel: str) -> int:
    """rev 에서 rel 을 마지막으로 바꾼 커밋의 시각(unix). 모르면 0."""
    if not _rev_ok(rev):
        return 0
    proc = _git(repo, "log", "--no-show-signature", "-1", "--format=%ct", rev, "--", lit(rel))
    if not _ok(proc):
        return 0
    try:
        return int(_text(proc.stdout).strip() or "0")
    except ValueError:
        return 0


def _siblings(listing: List[str], parent: str, filename: str) -> List[str]:
    """`<parent>/<폴더>/<filename>` 꼴의 경로만(폴더 한 마디)."""
    prefix = parent + "/" if parent else ""
    out: List[str] = []
    for path in listing:
        if not path.startswith(prefix):
            continue
        parts = path[len(prefix):].split("/")
        if len(parts) == 2 and parts[0] and parts[1] == filename:
            out.append(path)
    return out


def _listing(where: str, parent: str, *head: str) -> Optional[List[str]]:
    """`git <head…> -- :(literal)<parent>` 의 `-z` 이름 목록. 실패면 None."""
    args = list(head) + ["--"]
    if parent:
        args.append(lit(parent))
    proc = _git(where, *args)
    if not _ok(proc):
        return None
    return sorted(_z_paths(proc.stdout))


def _map_unit(head: str, rel: str, text: str, unverified: List[str]) -> tuple:
    """팀 지도 항목. 에픽 블록이 하나도 없으면 「확인 못 함」 에 그 로드맵을 남긴다."""
    marked, decisions = _roadmap_parts(text)
    if not marked:
        unverified.append(LINE_NO_EPIC % one_line(rel))
    return ("map", one_line(rel), "%s\n%s" % (head, _map_body(marked, decisions)))


def _team_maps(repo: str, tree_root: str, review_commit: str, roadmaps: List[str],
               default: Optional[tuple], unverified: List[str]) -> List[tuple]:
    """팀 지도 항목 `(종류, 이름, 글)` — 이번 로드맵(리뷰 트리) → 나란한 다른 로드맵."""
    units: List[tuple] = []
    read_ok: List[str] = []  # 신뢰 경계를 지난 로드맵만 나란한 폴더를 찾는 기준이 된다
    for rel in roadmaps:
        text, why = io_.read_tree(tree_root, rel)
        if text is None:
            unverified.append("로드맵 %s 를 읽지 못함 — %s" % (one_line(rel), why))
            continue
        read_ok.append(rel)
        units.append(_map_unit("### 이번 로드맵 %s (리뷰 트리)" % one_line(rel), rel, text,
                               unverified))
    if default is None:
        return units
    short, default_ref = default
    found = []  # (시각, 경로, 기본 브랜치에서인가)
    seen = set(roadmaps)
    for parent, filename in _unique(_parents(read_ok)):
        on_default = _listing(repo, parent, "ls-tree", "-r", "-z", "--name-only", default_ref)
        from_default = bool(on_default)
        listing = on_default if from_default else _listing(tree_root, parent, "ls-files", "-z")
        if listing is None:
            unverified.append("다른 로드맵을 찾지 못함 — %s 폴더 목록을 읽지 못함"
                              % one_line(parent or "."))
            continue
        for rel in _siblings(listing, parent, filename):
            if rel in seen:
                continue
            seen.add(rel)
            rev = default_ref if from_default else review_commit
            found.append((-_commit_time(repo, rev, rel), rel, from_default))
    for _when, rel, from_default in sorted(found):
        if from_default:
            text, why = io_.read_tracked(repo, default_ref, rel)
            where = "기본 브랜치 %s" % one_line(short)
        else:
            text, why = io_.read_tree(tree_root, rel)
            where = "리뷰 트리"
        if text is None:
            unverified.append("로드맵 %s 를 읽지 못함 — %s" % (one_line(rel), why))
            continue
        units.append(_map_unit("### 다른 로드맵 %s (%s)" % (one_line(rel), where), rel, text,
                               unverified))
    return units


def _parents(roadmaps: List[str]) -> List[tuple]:
    """로드맵마다 `(부모 폴더, 파일 이름)` — 폴더가 없는(리포 맨 위) 로드맵은 나란한 폴더가 없다."""
    out: List[tuple] = []
    for rel in roadmaps:
        folder, sep, filename = rel.rpartition("/")
        if not sep or not folder:
            continue
        parent = folder.rpartition("/")[0]
        out.append((parent, filename))
    return out


# ---------------------------------------------------------------- 열린 PR

def _parse_prs(raw: bytes) -> tuple:
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        return None, PR_BAD_REPLY
    if not isinstance(data, list):
        return None, PR_BAD_REPLY
    out = []
    for item in data:
        if not isinstance(item, dict):
            return None, PR_BAD_REPLY
        number, title, branch = item.get("number"), item.get("title"), item.get("headRefName")
        fork = item.get("isCrossRepository")
        if isinstance(number, bool) or not isinstance(number, int):
            return None, PR_BAD_REPLY
        if not isinstance(title, str) or not isinstance(branch, str):
            return None, PR_BAD_REPLY
        if not isinstance(fork, bool):  # 포크인지 모르면 짐작하지 않는다
            return None, PR_BAD_REPLY
        out.append({"number": number, "title": title, "branch": branch, "fork": fork})
    return out, None


def open_prs(repo: str) -> tuple:
    """`(목록 | None, 사유 | None)` — 열린 PR 의 번호 · 제목 · 브랜치 이름 · 포크인가. gh 는 한 번, 30초 안에."""
    try:
        found = subprocess.run(["bash", os.path.join(HERE, "gh-repo.sh")], cwd=repo,
                               capture_output=True, stdin=subprocess.DEVNULL, timeout=PR_TIMEOUT)
    except (subprocess.TimeoutExpired, OSError, ValueError):
        return None, PR_NO_ORIGIN
    if found.returncode == 4:
        return None, PR_NO_GH
    origin = found.stdout.decode("utf-8", "replace").strip()
    if found.returncode != 0 or not origin or origin.startswith("-") or not io_.single_line(origin):
        return None, PR_NO_ORIGIN
    argv = ["gh", "pr", "list", "-R", origin, "--state", "open", "--json", PR_FIELDS, "--limit", str(PR_LIMIT)]
    try:
        proc = subprocess.run(argv, cwd=repo, capture_output=True, stdin=subprocess.DEVNULL,
                              timeout=PR_TIMEOUT)
    except subprocess.TimeoutExpired:
        return None, PR_TIMED_OUT
    except (OSError, ValueError):
        return None, PR_NO_GH
    if proc.returncode != 0:
        return None, "gh 실패(rc %d)" % proc.returncode
    return _parse_prs(proc.stdout)


def _names_by_tip(repo: str) -> Optional[dict]:
    """끝 커밋 → 그 커밋을 가리키는 브랜치 이름들(로컬 이름 · 원격 이름에서 원격 접두를 뗀 것)."""
    proc = _git(repo, "for-each-ref", "--format=%(refname)%00%(objectname)",
                "refs/heads", "refs/remotes")
    if not _ok(proc):
        return None
    names: dict = {}
    for line in _text(proc.stdout).split("\n"):
        ref, sep, sha = line.partition("\0")
        if not sep:
            continue
        if ref.startswith(_HEADS):
            name = ref[len(_HEADS):]
        elif ref.startswith(_REMOTES):
            _remote, sep, name = ref[len(_REMOTES):].partition("/")
            if not sep or not name or name == "HEAD":
                continue
        else:
            continue
        names.setdefault(sha, set()).add(name)
    return names


_UNREAD = object()  # `_attach_prs` 가 끝 커밋 이름표를 스스로 읽는다는 뜻(None 은 「읽지 못함」)


def _without_siblings(entries: List[dict], by_tip: Optional[dict], siblings: set) -> tuple:
    """(형제를 뺀 항목들, 뺀 수) — 항목 이름 · 그 끝 커밋을 가리키는 이름 가운데 하나가 형제면 뺀다."""
    kept: List[dict] = []
    removed = 0
    for entry in entries:
        aliases = {entry["name"]}
        if by_tip is not None:
            aliases |= by_tip.get(entry["sha"], set())
        if aliases & siblings:
            removed += 1
        else:
            kept.append(entry)
    return kept, removed


def _attach_prs(repo: str, entries: List[dict], prs: List[dict],
                by_tip=_UNREAD) -> List[int]:
    """항목마다 `"prs"` 를 단다. 끝 커밋이 같은 다른 이름(가려진 로컬 이름 · 원격 이름)도 견준다.

    돌려주는 것: 내용을 볼 수 없는 PR 번호들 — 포크 PR 전부(머리 이름이 이 리포의 이름과
    같아도 그 브랜치가 아니다), 그리고 브랜치가 이 리포의 어느 ref 에도 없는 PR.
    `"fork"` 가 없는 항목(주입한 목록)은 같은 리포의 PR 로 본다.
    """
    if by_tip is _UNREAD:
        by_tip = _names_by_tip(repo)
    known: set = set()
    if by_tip is not None:
        for names in by_tip.values():
            known |= names
    for entry in entries:
        aliases = {entry["name"]}
        if by_tip is not None:
            aliases |= by_tip.get(entry["sha"], set())
        entry["aliases"] = aliases
        entry["prs"] = []
        known |= aliases
    missing: List[int] = []
    for pr in sorted(prs, key=lambda p: p["number"]):
        if pr.get("fork", False):
            missing.append(pr["number"])
            continue
        hit = False
        for entry in entries:
            if pr["branch"] in entry["aliases"]:
                entry["prs"].append(pr)
                hit = True
        if not hit and pr["branch"] not in known:
            missing.append(pr["number"])
    return missing


def _pr_label(entry: dict, prs_known: bool) -> str:
    if not prs_known:
        return "열린 PR 확인 못 함"
    if not entry["prs"]:
        return "열린 PR 없음"
    labels = []
    for pr in entry["prs"]:
        labels.append(("PR #%d %s" % (pr["number"], one_line(pr["title"]))).rstrip())
    return " · ".join(labels)


# ---------------------------------------------------------------- 다른 작업 항목

def _intent_docs(repo: str, entry: dict, markers: List[str], unverified: List[str],
                 skipped: List[int]) -> List[tuple]:
    """그 브랜치 끝에서 읽은 의도 문서 `(경로, 글)` — 항목의 `doc_paths` 가운데 문서 파일.

    원격 후보의 `doc_paths` 는 원격 끝에서 닿는 커밋이 바꾼 경로뿐이다 — 로컬에만 있는 커밋만 고친
    문서는 원격 끝의 옛 글로도 고르지 않는다.
    읽지 못한 문서는 그 브랜치 · 경로 · 사유를 「확인 못 함」 에 남긴다 — 그 브랜치 끝에 없는 문서(추적 안 된
    파일 또는 없음)만 빼고. 문서 파일인지는 인쇄할 수 없는 글자를 `?` 로 바꾼 이름으로 가린다 — 줄바꿈이 든
    이름의 문서도 사유와 함께 남는다.
    머리가 YAML 로 읽히지 않는 문서는 의도 문서로 세지 않고 「확인 못 함」 에 그 브랜치 · 경로를 남긴다.
    머리의 `type` 이 `roadmap-review` 인 리뷰 기록은 싣지 않고 `skipped[0]` 에 센다.
    """
    docs: List[tuple] = []
    for rel in sorted(entry["doc_paths"]):
        # 「문서 파일」 은 넓이 판정(review_breadth)과 같은 뜻 — 모델이 읽는 파일은 빼고.
        shown = one_line(rel)
        if not doc_paths.is_doc_file(shown) or doc_paths.is_model_read(shown):
            continue
        text, why = io_.read_tracked(repo, entry["sha"], rel)
        if text is None:
            if why != io_.REASON_UNTRACKED:
                unverified.append(LINE_DOC_UNREAD % (one_line(entry["name"]), shown, why))
        elif io_.frontmatter_unreadable(text):
            unverified.append(LINE_FRONTMATTER % (one_line(entry["name"]), one_line(rel)))
        elif io_.frontmatter_value(text, "type") == io_.REVIEW_RECORD_TYPE:
            skipped[0] += 1
        elif io_.is_intent_doc(text, markers):
            docs.append((rel, text))
    return docs


def _overlap_diff(repo: str, base: str, sha: str, rel: str) -> Optional[str]:
    """base..끝 의 그 파일 diff — DIFF_LINES 줄까지, 넘치면 `… <n>줄 더`. 읽지 못하면 None."""
    proc = _git(repo, "-c", "core.quotePath=false", "diff", "--no-color", "--no-ext-diff",
                "--no-textconv", "--no-renames", base, sha, "--", lit(rel))
    if not _ok(proc):
        return None
    lines = proc.stdout.decode("utf-8", "replace").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if len(lines) > DIFF_LINES:
        lines = lines[:DIFF_LINES] + ["… %d줄 더" % (len(lines) - DIFF_LINES)]
    return "".join(line + "\n" for line in lines)


def _with_newline(text: str) -> str:
    return text if not text or text.endswith("\n") else text + "\n"


def _branch_unit(repo: str, entry: dict, default_ref: str, prs_known: bool,
                 unverified: List[str]) -> tuple:
    """작업 줄 하나 — 겹치는 파일 가운데 `doc_paths`(끝 커밋에서 닿는 경로)에 든 것만 diff 를 싣는다."""
    name = one_line(entry["name"])
    stamp = time.strftime("%Y-%m-%d", time.gmtime(entry["time"]))
    head = "### %s · %s · %s · %s" % (name, entry["sha"][:7], stamp, _pr_label(entry, prs_known))
    if entry.get("unpushed"):
        head += " · " + MARK_UNPUSHED
    elif entry.get("local_sha"):
        head += " · " + MARK_LOCAL_COMMITS
    parts = [head + "\n"]
    for rel, text in entry["docs"]:
        parts.append("#### 의도 문서 %s\n%s" % (one_line(rel), _with_newline(text)))
    base = entry["base"] or default_ref
    for rel in entry["overlap"]:
        if rel not in entry["doc_paths"]:
            parts.append("#### 겹치는 파일 %s\n" % one_line(rel))
            continue
        diff = _overlap_diff(repo, base, entry["sha"], rel)
        if diff is None:
            unverified.append("%s 의 %s diff 를 읽지 못함" % (name, one_line(rel)))
            continue
        parts.append("#### 겹치는 파일 %s\n%s" % (one_line(rel), diff))
    return ("work", name, "".join(parts))


def _branch_failed(entry: dict, exc: Exception) -> str:
    return LINE_BRANCH_FAILED % (one_line(str(entry.get("name", "?"))), type(exc).__name__)


def _overlap_line(entry: dict, prs_known: bool) -> str:
    label = ""
    if prs_known and entry["prs"]:
        label = " · " + _pr_label(entry, prs_known)
    paths = []
    for rel in entry["overlap"]:
        paths.append(one_line(rel))
    return "%s%s — %s" % (one_line(entry["name"]), label, " · ".join(paths))


def _other_worktrees(repo: str, tree_root: str) -> Optional[int]:
    proc = _git(repo, "worktree", "list", "--porcelain")
    if not _ok(proc):
        return None
    mine = {os.path.realpath(repo), os.path.realpath(tree_root)}
    count = 0
    for line in _text(proc.stdout).split("\n"):
        if line.startswith("worktree ") and os.path.realpath(line[len("worktree "):]) not in mine:
            count += 1
    return count


def _interview_unmarked(markers: List[str]) -> bool:
    for marker in markers:
        if marker not in io_.DEFAULT_MARKERS:
            return False
    return True


# ---------------------------------------------------------------- 기록

def _cap(units: List[tuple], max_bytes: int) -> tuple:
    """순서대로 싣되 넘치는 항목은 건너뛰고 다음을 본다 → (실린 지도, 실린 작업, 상한 줄, 공시)."""
    maps: List[str] = []
    work: List[str] = []
    skipped: List[str] = []
    used = 0
    for kind, name, text in units:
        size = len(text.encode("utf-8"))
        if used + size > max_bytes:
            skipped.append(name)
            continue
        used += size
        (maps if kind == "map" else work).append(text)
    total = len(units)
    if skipped:
        line = "상한 %d바이트 — %d개 중 %d개만 실었다(뺀 것: %s)" % (
            max_bytes, total, total - len(skipped), " · ".join(skipped))
        return maps, work, line, [line]
    return maps, work, "상한 %d바이트 안에 %d개를 모두 실었다" % (max_bytes, total), []


def _section(head: str, lines: List[str], empty_line: str) -> str:
    """머리 + `- <줄>` 들. 줄이 없으면 `empty_line`(이미 `- ` 가 붙은 줄) 하나."""
    if not lines:
        return "%s\n%s\n" % (head, empty_line)
    return head + "\n" + "".join("- %s\n" % line for line in lines)


def collect(repo: str, tree_root: str, review_commit: str, names: Optional[set],
            roadmaps: List[str], markers: List[str], max_bytes: int, list_prs=open_prs,
            siblings: Optional[set] = None) -> dict:
    """다른 팀 기록 → `{"text": 기록 글, "notices": 공시 줄}`. 파일을 쓰지 않는다.

    git 실패는 값으로 다룬다 — 읽지 못한 것은 「확인 못 함」 줄이 된다.
    """
    _TIMEOUTS[0] = 0
    names = set(names) if names is not None else None
    roadmaps = _unique(roadmaps)
    unverified: List[str] = []
    if not roadmaps:
        unverified.append(LINE_NO_ROADMAP)
    default = default_branch(repo)
    units = _team_maps(repo, tree_root, review_commit, roadmaps, default, unverified)
    overlapped: List[dict] = []
    rest: List[dict] = []
    plain = 0
    local_commits = 0  # 작업 줄이 없는 원격 후보 — 로컬에만 있는 커밋은 내용을 읽지 않았다
    unpushed = 0  # 겹침 없는 올리지 않은 브랜치 — 내용을 읽지 않았다
    notes: dict = {"folded": 0, "diverged": [], "push_unknown": 0}
    entries: List[dict] = []  # 형제를 뺀 다른 작업 — 비면 「묶었다」 줄을 내지 않는다
    dropped_siblings = 0
    review_records = [0]
    prs_known = False
    overlap_known = False  # 기본 브랜치 · 브랜치 목록 · 바뀐 파일 목록이 모두 있어야 「겹침 없음」 이라 말한다
    if default is None:
        unverified.append(LINE_NO_DEFAULT)
    else:
        entries, unreadable = other_work(repo, default[1], review_commit, notes)
        overlap_known = unreadable is not None and names is not None
        if unreadable is None:
            unverified.append(LINE_REFS_UNREADABLE)
        elif unreadable:
            unverified.append("읽지 못한 브랜치 %d개" % unreadable)
        if names is None:
            unverified.append(LINE_NAMES_UNKNOWN)
        for name in notes["diverged"]:
            unverified.append(LINE_DIVERGED % one_line(name))
        if notes["push_unknown"]:
            unverified.append(LINE_PUSH_UNKNOWN % notes["push_unknown"])
        by_tip = _names_by_tip(repo) if unreadable is not None else None
        if siblings:
            entries, dropped_siblings = _without_siblings(entries, by_tip, siblings)
        mark_overlaps(entries, names)
        prs, why = list_prs(repo)
        prs_known = prs is not None
        if not prs_known:
            unverified.append("열린 PR 확인 못 함 — %s" % one_line(str(why)))
        elif len(prs) >= PR_LIMIT:
            unverified.append(LINE_PR_LIMIT)
        missing = _attach_prs(repo, entries, prs or [], by_tip)
        if by_tip is not None:
            for number in missing:
                unverified.append("PR #%d 내용 확인 못 함 — 그 브랜치가 이 리포에 없다" % number)
        elif prs:
            unverified.append(LINE_PRS_UNMATCHED % len(prs))
        for entry in entries:
            entry["docs"] = []
            if not entry.get("unpushed"):  # 올리지 않은 브랜치는 의도 문서를 읽지 않는다
                try:
                    entry["docs"] = _intent_docs(repo, entry, markers, unverified, review_records)
                except Exception as exc:  # noqa: BLE001 — 브랜치 하나의 실패가 기록 전체를 지우지 않게
                    unverified.append(_branch_failed(entry, exc))
            if entry["overlap"]:
                overlapped.append(entry)
            elif entry["docs"]:
                rest.append(entry)
            elif entry.get("unpushed"):
                unpushed += 1
            elif entry.get("local_sha"):
                local_commits += 1
            else:
                plain += 1
        overlapped.sort(key=lambda e: (-len(e["overlap"]), -e["time"], e["name"]))
        rest.sort(key=lambda e: (-e["time"], e["name"]))
        for entry in overlapped + rest:
            try:
                units.append(_branch_unit(repo, entry, default[1], prs_known, unverified))
            except Exception as exc:  # noqa: BLE001 — 같은 까닭(시각이 터무니없는 커밋 등)
                unverified.append(_branch_failed(entry, exc))
    if _interview_unmarked(markers):
        unverified.append(LINE_INTERVIEW)
    worktrees = _other_worktrees(repo, tree_root)
    if worktrees is None:
        unverified.append(LINE_WORKTREES_UNREADABLE)
    elif worktrees:
        unverified.append("다른 worktree %d개의 커밋 안 된 작업은 읽지 않았다" % worktrees)
    if _TIMEOUTS[0]:
        unverified.append(LINE_TIMEOUTS % (_TIMEOUTS[0], io_.GIT_TIMEOUT))
    unverified.extend((LINE_NO_FETCH, LINE_UNSEEN))

    clean_units: List[tuple] = []
    for kind, name, text in units:
        clean_units.append((kind, _clean(name), _clean(text)))
    maps, work, cap_line, notices = _cap(clean_units, max(0, int(max_bytes)))
    overlap_lines: List[str] = []
    for entry in overlapped:
        overlap_lines.append(_overlap_line(entry, prs_known))
    parts = [_section(HEAD_OVERLAP, overlap_lines, NO_OVERLAP if overlap_known else OVERLAP_UNKNOWN),
             _section(HEAD_UNVERIFIED, unverified, NOTHING_UNVERIFIED),
             HEAD_MAP + "\n"] + maps + [HEAD_WORK + "\n"] + work
    if plain:
        parts.append("그 밖의 브랜치 %d개 — 겹침 · 의도 문서 없음\n" % plain)
    if unpushed:
        parts.append(LINE_UNPUSHED % unpushed + "\n")
    if local_commits:
        parts.append(LINE_LOCAL_COMMITS % local_commits + "\n")
    if notes["folded"] and entries:
        parts.append(LINE_FOLDED % notes["folded"] + "\n")
    if dropped_siblings:
        parts.append(LINE_SIBLINGS % dropped_siblings + "\n")
    if review_records[0]:
        parts.append(LINE_REVIEW_RECORDS % review_records[0] + "\n")
    parts.append("%s\n%s\n" % (HEAD_CAP, cap_line))
    return {"text": _clean("".join(parts)), "notices": notices}


def summary(text: str) -> tuple:
    """`(겹치는 곳 줄들, 확인 못 함 줄들)` — `HEAD_MAP` 줄 앞까지만 읽는다(본문의 머리 흉내를 보지 않는다)."""
    overlap: List[str] = []
    unverified: List[str] = []
    target = None
    for raw in text.split("\n"):
        line = raw.rstrip("\r")
        if line == HEAD_MAP:
            break
        if line == HEAD_OVERLAP:
            target = overlap
        elif line == HEAD_UNVERIFIED:
            target = unverified
        elif target is not None and line.strip():
            target.append(line)
    return overlap, unverified
