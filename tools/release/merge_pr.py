#!/usr/bin/env python3
"""판 파일을 맞추고 PR 을 머지한다. 지금 폴더의 git 레포에서 일한다.

  merge_pr.py --sync                          전체 테스트 앞 — 기본 브랜치를 합치고 CHANGELOG 와 판 줄을 맞춘다
  merge_pr.py <PR> --bump <플러그인>=<자리>   판을 적고 머지한다. 자리는 major · minor · patch

종료 코드: 0 됨 · 1 멈춤(이유를 적는다) · 2 부른 꼴이 틀림 · 3 읽지 못함(git · gh 나 파일)
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

import changelog
from plugin_version import (MANIFEST, JsonConflict, bump, changed_plugins, merge_json, plugin_files, version_of,
                            with_version)

GH_REPO = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "plugins", "spec-distill", "scripts", "gh_repo.py")
sys.path.append(os.path.dirname(GH_REPO))
import gh_repo  # noqa: E402
from branch_tip import ancestor_answer  # noqa: E402

CHANGELOG = re.compile(r"plugins/[^/]+/CHANGELOG\.md")
BUMP = re.compile(r"([^=/\s]+)=(major|minor|patch)")
ORIGIN = "refs/remotes/origin/"
VERSION_TESTS = ("shared/tests/test_changelog_integrity.sh", "shared/tests/test_version_bump_merge.sh")
PAUSE = 2       # GitHub 을 다시 읽는 간격(초)
COUNTING = 45   # GitHub 이 머지 가능 여부를 셈하기를 기다리는 시간(초)


class Stop(Exception):
    """사람이나 부른 쪽이 풀어야 해서 멈춘다."""


class Unread(Exception):
    """git 이나 gh 가 실패해 이어 갈 수 없다."""


class NotReleasable(Exception):
    """이 플러그인에 새 판을 적을 수 없다. 메시지가 그 이유다."""


# ── git ──────────────────────────────────────────────────────────────────────

_apart = False      # git 을 다른 세션으로 띄우는가. `interrupt_later` 가 켠다


def _run(*args, text="", index=None, english=False):
    # UTF-8 이 아닌 바이트와 줄 끝을 그대로 돌려 쓰려고 바이트로 주고받는다.
    # `english` 는 오류 글을 읽어 판정하는 호출에만 준다 — 커밋과 올리기에 주면 훅의 로캘까지 바뀐다.
    more = {**({"GIT_INDEX_FILE": index} if index else {}), **({"LC_ALL": "C"} if english else {})}
    done = subprocess.run(("git",) + args, input=text.encode("utf-8", "surrogateescape"), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, start_new_session=_apart,
                          env=dict(os.environ, **more) if more else None)
    return done.returncode, _text(done.stdout), _text(done.stderr)


def _text(raw):
    return raw.decode("utf-8", "surrogateescape")


def _failed(args, code, out, err):
    return Unread("git %s 가 실패했다(종료 코드 %d)\n%s" % (" ".join(args), code, (err.strip() or out.strip())))


def git(*args: str, **given) -> str:
    """git 의 표준 출력. 실패하면 Unread. `text` 는 표준 입력, `index` 는 대신 쓸 index 파일이다."""
    code, out, err = _run(*args, **given)
    if code:
        raise _failed(args, code, out, err)
    return out


def _names(*args):
    """`-z` 를 붙여 부른 git 이 낸 이름들."""
    return [name for name in git(*args).split("\0") if name]


def _branch():
    """지금 브랜치의 이름. 떨어진 HEAD 면 빈 글."""
    return _run("symbolic-ref", "-q", "--short", "HEAD")[1].strip()


def _changed():
    """커밋과 다른 파일. 추적하지 않는 파일도 센다. 무시되는 파일은 빼고."""
    return [entry[3:] for entry in _names("status", "--porcelain", "-z", "--no-renames", "--untracked-files=normal")]


# ── 시작하기 전 ──────────────────────────────────────────────────────────────

def ready_branch():
    """고친 파일이 없고 합치는 중이 아닌 지금 (브랜치의 이름, 끝 커밋). 아니면 Stop."""
    left = _changed()
    if left:
        raise Stop("커밋하지 않은 파일이 있다:\n" + _listed(left))
    if _run("rev-parse", "-q", "--verify", "MERGE_HEAD")[0] == 0:
        raise Stop("합치는 중이다(MERGE_HEAD 가 있다) — 커밋하거나 되돌린 뒤 다시 부른다")
    branch = _branch()
    if not branch:
        raise Stop("브랜치 위가 아니다(떨어진 HEAD)")
    return branch, git("rev-parse", "HEAD").strip()


def default_branch(branch):
    """`origin/HEAD` 가 가리키는 이름, 없으면 None. 지금 브랜치가 그것이면 Stop."""
    code, out, _ = _run("symbolic-ref", "-q", ORIGIN + "HEAD")
    if code:
        return None
    name = out.strip()[len(ORIGIN):]
    if name == branch:
        raise Stop("기본 브랜치 %s 위다 — PR 브랜치에서 부른다" % name)
    return name


def fetch_main(branch):
    """origin 을 받고 (기본 브랜치 이름, 그 끝 커밋)을 낸다."""
    default_branch(branch)
    git("fetch", "origin")
    name = default_branch(branch)
    if name is None:
        raise Unread("기본 브랜치를 모른다(origin/HEAD 가 없다) — `git remote set-head origin -a` 뒤 다시 부른다")
    # 다른 worktree 의 fetch 가 도중에 origin/<main> 을 옮길 수 있어, 이 뒤로는 커밋으로만 가리킨다.
    return name, git("rev-parse", "--verify", ORIGIN + name + "^{commit}").strip()


# ── --sync ───────────────────────────────────────────────────────────────────

def version_files(rev):
    """그 커밋의 CHANGELOG 와 plugin.json: 경로 → blob. 링크는 뺀다."""
    return {path: blob for path, (mode, blob) in plugin_files(git, rev).items()
            if mode.startswith("100") and (CHANGELOG.fullmatch(path) or MANIFEST.fullmatch(path))}


def settle(name, head, main, forks):
    """(맞춘 글: 경로 → 글, 맞출 수 없는 파일: 경로 → 이유). head 와 main 양쪽에 있는 파일만 본다."""
    sides = [("이 브랜치", head), ("origin/" + name, main)] + [("갈라진 자리 " + rev[:9], rev) for rev in forks]
    files = [version_files(rev) for _, rev in sides]
    how = "이 파일을 고친다" if main in forks else "origin/%s 을 직접 합쳐 푼다" % name
    texts, stuck = {}, {}
    for path in sorted(set(files[0]) & set(files[1])):
        if files[0][path] == files[1][path]:
            continue
        is_log = CHANGELOG.fullmatch(path)
        mine, theirs, *bases = [git("cat-file", "blob", found[path]) if path in found else ("" if is_log else "{}")
                                for found in files]
        try:
            if is_log:
                texts[path] = changelog.sync(bases[0], mine, theirs, bases[1:])
            elif all(base == mine for base in bases):
                texts[path] = theirs
            else:
                broken = unreadable([whose for whose, _ in sides], [mine, theirs] + bases, how)
                if broken:
                    stuck[path] = broken
                elif version_of(mine) is not None and version_of(theirs) is not None:
                    texts[path] = merge_json(bases[0], mine, theirs, bases[1:])
        except changelog.PastEdited:
            stuck[path] = "양쪽에서 바뀌어 스크립트가 합칠 수 없다. " + how
        except JsonConflict as e:
            stuck[path] = "%s. %s" % (e, how)
    return texts, stuck


def unsolved(found, texts):
    """`texts` 로 다 풀리지 않는 충돌: 관련 경로 → git 의 글들. `found` 는 `merge-tree` 가 tree 뒤에 낸 칸들이다."""
    gap = found.index("")       # 충돌한 파일 이름들, 빈 칸, 그 뒤로 알림마다 경로 수 · 경로들 · 종류 · 글
    names, rest = found[:gap], found[gap + 1:]
    left, told = {}, set(texts)
    while len(rest) > 1:
        end = 1 + int(rest[0])
        paths, kind, said, rest = rest[1:end], rest[end], rest[end + 1].strip(), rest[end + 2:]
        # `Auto-merging` 같은 알림도 온다. 폴더를 나눠 옮긴 충돌은 파일 이름에 없고 여기에만 있다
        if kind.startswith("CONFLICT") and not set(paths) <= set(texts):
            left.setdefault(", ".join(paths), []).append(said)
            told.update(paths)
    left.update((path, []) for path in names if path not in told)
    return left


def unreadable(names, texts, how):
    """JSON 으로 읽을 수 없는 첫 글의 주인과 이유, 할 일. 없으면 None. 셋째부터는 갈라진 자리의 글이라 고칠 수 없다."""
    for n, (whose, text) in enumerate(zip(names, texts)):
        try:
            version_of(text)
        except JsonConflict as e:
            return "%s 의 글: %s. %s" % (whose, e, "그 글을 고친다" if n < 2 else how)
    return None


def in_the_way(head, main, forks):
    """main 이 새로 더하거나 고친, head 에 없는 경로를 막는 추적하지 않는 파일. git 은 무시되는 파일을 말없이 덮는다."""
    absent = set(_names("diff", "--name-only", "-z", "--no-renames", "--diff-filter=A", head, main))
    coming = set()
    for fork in forks:
        coming |= absent & set(_names("diff", "--name-only", "-z", "--no-renames", fork, main))
    if not coming:
        return []
    ignore_case = _run("config", "--type=bool", "core.ignorecase")[1].strip() == "true"
    fold = str.casefold if ignore_case else str
    coming = {fold(path) for path in coming}
    folders = {parent for path in coming for parent in _parents(path)}
    found = []
    for path in _names("ls-files", "--others", "-z"):
        own = fold(path.rstrip("/"))
        if own in coming or own in folders or not coming.isdisjoint(_parents(own)):
            found.append(path)
    return found


def _parents(path):
    parts = path.split("/")
    return ["/".join(parts[:n]) for n in range(1, len(parts))]


def sync():
    branch, head = ready_branch()
    name, main = fetch_main(branch)
    forks = git("merge-base", "--all", head, main).split()
    blocking = in_the_way(head, main, forks)
    if blocking:
        raise Stop("origin/%s 이 더하는 파일의 자리에 git 이 추적하지 않는 파일이 있다. 합치면 덮인다:\n%s\n"
                   "옮긴 뒤 다시 부른다." % (name, _listed(blocking)))
    texts, stuck = settle(name, head, main, forks)
    merge = ("merge-tree", "--write-tree", "-z", "--name-only", "--messages", head, main)
    code, out, err = _run(*merge)
    merged, *found = out.split("\0")
    if code not in (0, 1) or not merged:      # 충돌이 아닌 실패도 1 로 끝날 수 있다. 그때는 tree 가 없다
        raise _failed(merge, code, out, err)
    if code and not unsolved(found, {}):      # 푼 것을 빼지 않고 본다. 판 파일만 충돌한 때는 여기 들지 않는다
        raise Unread("git merge-tree 가 충돌이 있다고 했는데(종료 코드 %d), 무엇이 충돌했는지 그 출력에서 읽지 못했다. "
                     "아무것도 쓰지 않았다. git 의 출력:\n%s" % (code, _listed(filter(None, map(str.strip, found + [err])))))
    for paths, said in unsolved(found, texts).items():
        stuck.setdefault(paths, " ".join(["충돌. origin/%s 을 직접 합쳐 푼다." % name] + said))
    if stuck:
        raise Stop("맞추지 못한 것이 있다. 아무것도 쓰지 않았다. 푼 뒤 다시 부른다:\n"
                   + _listed("%s — %s" % pair for pair in sorted(stuck.items())))
    message, others = "chore(release): origin/%s 을 합치고 판 파일을 맞춘다", [main]
    if main in forks:       # 이미 들어 있다
        message, others = "chore(release): 판 파일을 origin/%s 에 맞춘다", []
    commit = commit_of(tree_with(merged, texts), message % name, head, *others)
    with interrupt_later():
        land(branch, head, commit)
        if commit == head:
            print("바뀐 것이 없다 — origin/%s(%s) 이 이미 들어 있고, 양쪽에 있는 CHANGELOG 의 새 절과 plugin.json 에서 맞출 것을 찾지 못했다"
                  % (name, main[:9]))
            return
        print("%s 커밋 %s — CHANGELOG 의 새 절과 plugin.json 을 origin/%s(%s) 에 맞췄다. 올리지 않았다(push 는 부른 쪽이 한다)."
              % (branch, commit[:9], name, main[:9]))


# ── 커밋을 밖에서 만들어 들이기 ──────────────────────────────────────────────

def tree_with(rev, texts):
    """그 커밋이나 tree 에서 파일의 글만 바꾼 tree. 작업 폴더와 index 는 건드리지 않는다."""
    files, new = plugin_files(git, rev), []
    for path, text in texts.items():
        new += ["--cacheinfo", "%s,%s,%s" % (files[path][0], git("hash-object", "-w", "--stdin", text=text).strip(), path)]
    with tempfile.TemporaryDirectory(prefix="release-index.") as tmp:
        index = os.path.join(tmp, "index")
        git("read-tree", rev, index=index)
        git("update-index", *new, index=index)
        return git("write-tree", index=index).strip()


def commit_of(tree, message, head, *others):
    """head 위에 만든 커밋. 다른 부모가 없고 바뀐 것도 없으면 head 다. 어느 브랜치도 옮기지 않는다."""
    if not others and tree == git("rev-parse", head + "^{tree}").strip():
        return head
    parents = [arg for parent in (head, *others) for arg in ("-p", parent)]
    return git("commit-tree", tree, *parents, "-m", message).strip()


def still(branch, head, when, done):
    """브랜치 · 끝 커밋 · 파일이 그대로가 아니면 Stop. 멈춤 글에 `when`(언제 바뀌었나)과 `done`(어디까지 했나)을 싣는다."""
    there = _branch() or "떨어진 HEAD"
    if there != branch:
        raise Stop("%s 브랜치가 %s 에서 %s 로 바뀌었다. %s" % (when, branch, there, done))
    now, left = git("rev-parse", "HEAD").strip(), _changed()
    if now != head:
        raise Stop("%s 끝 커밋이 %s 에서 %s 로 바뀌었다. %s" % (when, head[:9], now[:9], done))
    if left:
        raise Stop("%s 파일이 바뀌었다. %s:\n%s" % (when, done, _listed(left)))


def land(branch, head, commit):
    """만든 커밋을 지금 브랜치와 작업 폴더에 들인다. 부르기 전과 브랜치 · 끝 커밋 · 파일이 다르면 들이지 않고 Stop."""
    # git 은 덮일 파일만 거절한다. main 이나 뒤로 간 끝도 만든 커밋의 조상이라, 보지 않으면 거기에 들어간다
    still(branch, head, "확인하는 사이", "아무것도 쓰지 않았다")
    # merge.autostash 가 켜져 있으면 git 이 거절하지 않고 고친 글을 치운다
    code, out, err = _run("merge", "--ff-only", "--no-autostash", "-q", commit)
    now = git("rev-parse", "HEAD").strip()
    if code or now != commit:       # 새로 만든 커밋이 없으면 끝이 앞서 있어도 git 은 거절하지 않는다
        left = _changed()
        raise Stop("커밋 %s 를 %s 에 들이지 못했다. 부르기 전 끝 커밋 %s · 지금 %s\n%s%s"
                   % (commit[:9], branch, head[:9], now[:9], err.strip() or out.strip(),
                      "\n커밋과 다른 파일:\n" + _listed(left) if left else ""))


def _listed(lines):
    return "\n".join("  " + line for line in lines)


# ── 머지 ─────────────────────────────────────────────────────────────────────

@dataclass
class Plan:
    """확인을 마친 것. 새 판은 늘 main 의 판에서 셈한다."""
    main: str                   # 확인한 origin/<main> 커밋
    head: str                   # 부르기 전 끝 커밋
    branch: str
    versions: dict[str, str]    # 플러그인 → 새 판
    where: str = ""             # 올리기를 부른 뒤: 커밋이 어디 있고 머지가 어떻게 됐나. 도중에 끊기면 이 글을 낸다


def view(pr, fields=None):
    """PR 의 지금 상태. `fields` 를 주면 그 칸만 읽는다."""
    try:
        if fields:
            return gh_repo.gh_json(os.getcwd(), ["pr", "view", str(pr), "--json", fields])
        return gh_repo.pr_view(os.getcwd(), pr)
    except gh_repo.GhStop as e:
        raise Unread("PR #%d 을 읽지 못했다: %s" % (pr, e))


def check(pr: int, bumps: dict[str, str]) -> Plan:
    """머지해도 되는지 본다. 아무것도 바꾸지 않는다. 어긋나면 Stop."""
    gone = [path for path in VERSION_TESTS if not os.path.isfile(path)]
    if gone:
        raise Stop("판 테스트가 이 레포에 없어 돌릴 수 없다:\n" + _listed(gone))
    branch, head = ready_branch()
    name, main = fetch_main(branch)
    check_pr(pr, branch, name, head)
    code, out, err = _run("merge-base", "--is-ancestor", main, head, english=True)
    inside = ancestor_answer(code, err)
    if inside is None:
        raise _failed(("merge-base", "--is-ancestor", main, head), code, out, err)
    if not inside:
        raise Stop("origin/%s(%s) 이 지금 브랜치에 들어 있지 않다 — `--sync` 로 맞추고, 전체 테스트를 다시 돌릴지 pr-process.md 의 3 으로 정한 뒤 부른다"
                   % (name, main[:9]))
    return Plan(main, head, branch, check_plugins("origin/" + name, main, head, bumps))


def check_pr(pr, branch, name, head):
    """열려 있고, 이 레포의 지금 브랜치에서 기본 브랜치로 가고, 끝 커밋이 지금 커밋인가."""
    seen = view(pr)
    wrong = [said for right, said in (
        (seen["state"] == "OPEN", "열려 있지 않다(상태 %s)" % seen["state"]),
        (seen["isCrossRepository"] is False, "다른 레포의 브랜치에서 왔다"),
        (seen["headRefName"] == branch, "%s 에서 왔다. 지금 브랜치는 %s 다" % (seen["headRefName"], branch)),
        (seen["baseRefName"] == name, "%s 으로 간다. 기본 브랜치는 %s 이다" % (seen["baseRefName"], name)),
        (seen["headRefOid"] == head, "끝 커밋이 %s 다. 지금 커밋은 %s 다" % (seen["headRefOid"][:9], head[:9])),
    ) if not right]
    if wrong:
        raise Stop("PR #%d 을 이 브랜치에서 머지할 수 없다:\n%s" % (pr, _listed(wrong)))


def check_plugins(origin, main, head, bumps):
    """플러그인 → 새 판. 설치본이 바뀐 플러그인과 `bumps` 가 다르거나 적을 절이 없으면 Stop."""
    theirs, ours = version_files(main), version_files(head)
    changed = changed_plugins(git, main, head)
    wrong = ["%s — 설치본이 바뀌었는데 `--bump` 로 주지 않았다. 바뀐 파일: %s" % (plugin, ", ".join(changed[plugin]))
             for plugin in sorted(set(changed) - set(bumps))]
    versions = {}
    for plugin, part in bumps.items():
        try:
            versions[plugin] = next_version(plugin, part, plugin in changed, origin, theirs, ours)
        except NotReleasable as e:
            said = "%s — %s" % (plugin, e)
            if plugin not in changed:
                under = _names("diff", "--name-only", "-z", "--no-renames", main, head, "--", "plugins/%s/" % plugin)
                said += ". plugins/%s/ 아래 바뀐 파일: %s" % (plugin, ", ".join(under) or "없음")
            wrong.append(said)
    if wrong:
        raise Stop("판을 올릴 플러그인이 맞지 않는다:\n" + _listed(wrong))
    # 거절된 앞 부름이 이 브랜치에서 이미 판을 적은 절은 머지되면 main 에 남지 않는다 — 양쪽에 남은 것만 알린다.
    left = [path.split("/")[1] for path in sorted(set(theirs) & set(ours)) if CHANGELOG.fullmatch(path)
            and path.split("/")[1] not in versions
            and None not in (changelog.residue(_read(theirs, path)), changelog.residue(_read(ours, path)))]
    if left:
        print("%s 의 CHANGELOG 맨 위에 `Unreleased` 가 남아 있고 이번에 판을 적지 않는 플러그인: %s. "
              "내용이 있는 절은 설치본을 고치지 않은 PR 에서도 `--bump` 로 내보낼 수 있다."
              % (origin, ", ".join(left)), file=sys.stderr)
    going = written_before(theirs, ours, versions)
    if going:
        print("이번 `--bump` 에 없지만 이 브랜치에 %s 과 다른 판이 이미 적혀 있어, 머지되면 함께 나가는 플러그인:\n%s"
              % (origin, _listed(going)), file=sys.stderr)
    return versions


def written_before(theirs, ours, versions):
    """거절된 앞 부름이나 손이 이 브랜치에 적어 둔 판. 이번에 새로 적는 플러그인은 뺀다."""
    found = []
    for path in sorted(set(theirs) & set(ours)):
        plugin = MANIFEST.fullmatch(path)
        if plugin and plugin.group(1) not in versions and theirs[path] != ours[path]:
            old, new = version_of(_read(theirs, path)), version_of(_read(ours, path))
            if new is not None and new != old:
                found.append("%s %s (main 은 %s)" % (plugin.group(1), new, old or "판 없음"))
    return found


def next_version(plugin, part, changed, origin, theirs, ours):
    """main 의 판에서 한 칸 올린 판. 적을 판이나 절이 없으면 NotReleasable."""
    manifest, log = manifest_of(plugin), log_of(plugin)
    versions = []
    for whose, files in ((origin, theirs), ("이 브랜치", ours)):
        if manifest not in files:
            raise NotReleasable("%s 에 %s 이 없다" % (whose, manifest))
        try:
            versions.append(version_of(_read(files, manifest)))
        except JsonConflict as e:
            raise NotReleasable("%s 의 %s: %s" % (whose, manifest, e))
        if versions[-1] is None:
            raise NotReleasable("%s 의 %s 에 글자로 적은 `version` 이 없다" % (whose, manifest))
    left = changelog.residue(_read(theirs, log))
    if not changed and left is None:
        raise NotReleasable("`--bump` 로 주었지만 판 줄 말고는 설치본이 %s 과 같고, 거기 CHANGELOG 맨 위에 `Unreleased` 도 없다" % origin)
    own = changelog.own_section(_read(theirs, log), _read(ours, log))
    if own is None:
        raise NotReleasable("이 브랜치의 CHANGELOG 에 %s 의 판 절들 위로 새 절이 정확히 하나 있어야 하는데 그렇지 않다" % origin)
    if not changelog.items(own):
        raise NotReleasable("이 브랜치의 CHANGELOG 맨 위 절에 내용이 없다")
    if changed and left is not None and changelog.items(own) == changelog.items(left):
        raise NotReleasable("CHANGELOG 맨 위 절이 %s 에 남아 있던 `Unreleased` 그대로다. 이 PR 이 적은 것이 없다" % origin)
    try:
        return bump(versions[0], part)
    except ValueError as e:
        raise NotReleasable("%s 의 %s" % (origin, e))


def manifest_of(plugin):
    return "plugins/%s/.claude-plugin/plugin.json" % plugin


def log_of(plugin):
    return "plugins/%s/CHANGELOG.md" % plugin


def _read(files, path):
    """version_files 가 낸 파일의 글. 없으면 빈 글."""
    return git("cat-file", "blob", files[path]) if path in files else ""


def write_versions(plan):
    """판과 날짜를 적은 커밋을 만든다. 이미 그대로 적혀 있으면 부르기 전 끝을 낸다. 브랜치에는 아직 들이지 않는다."""
    files, today, texts = version_files(plan.head), datetime.date.today().isoformat(), {}
    for plugin, version in plan.versions.items():
        manifest, log = manifest_of(plugin), log_of(plugin)
        try:
            texts[manifest] = with_version(_read(files, manifest), version)
        except JsonConflict as e:
            raise Stop("%s 에 판을 적지 못했다: %s. 아무것도 바꾸지 않았다" % (manifest, e))
        texts[log] = changelog.release(_read(files, log), version, today)
    return commit_of(tree_with(plan.head, texts), "chore(release): " + _versions(plan), plan.head)


def take_back(plan, commit):
    """이 부름이 만든 판 커밋을 되돌리고, 어떻게 됐는지를 글로 낸다. PR 브랜치 위이고 HEAD 가 그 커밋일 때만 되돌린다."""
    if commit == plan.head:
        return "이 부름이 만든 커밋은 없다."
    try:
        branch = _branch() or "떨어진 HEAD"
        now = git("rev-parse", "HEAD").strip()
        if (branch, now) != (plan.branch, commit):
            there = git("for-each-ref", "--format=%(refname:short)", "--contains", commit, "refs/heads").split()
            if not there:
                return "판을 적은 커밋 %s 는 어느 로컬 브랜치에도 없다. 지금 자리는 %s(%s) 다." % (commit[:9], branch, now[:9])
            return ("지금 자리가 %s(%s) 라, 판을 적은 커밋 %s 를 되돌리지 않았다. 그 커밋이 든 로컬 브랜치: %s"
                    % (branch, now[:9], commit[:9], ", ".join(there)))
        git("reset", "-q", "--keep", plan.head)
    except Unread as e:
        return "판을 적은 커밋 %s 를 되돌리지 못했다: %s" % (commit[:9], e)
    return "판을 적은 커밋 %s 를 되돌렸다. 이 브랜치의 끝은 %s 다." % (commit[:9], plan.head[:9])


def _versions(plan):
    return " · ".join("%s %s" % pair for pair in plan.versions.items())


def run_version_tests():
    """판 테스트 둘을 함께 돌리고 둘 다 기다린다. 하나라도 실패하면 Stop. 도중에 끊기면 테스트도 끝낸다."""
    runs, failed = [], []
    # 끊긴 테스트는 제 폴더를 다 못 치울 수 있어, 임시 폴더를 따로 주고 여기서 지운다.
    with tempfile.TemporaryDirectory(prefix="version-tests.") as tmp:
        try:
            with interrupt_later():     # 띄우다 끊기면 막 띄운 테스트가 `runs` 에 들지 못하고 남는다
                for path in VERSION_TESTS:
                    # 저마다 프로세스 그룹을 줘야 테스트가 띄운 git 까지 함께 끝낼 수 있다.
                    runs.append(subprocess.Popen(("bash", path), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                                 stderr=subprocess.STDOUT, start_new_session=True,
                                                 env=dict(os.environ, TMPDIR=tmp)))
            for path, run in zip(VERSION_TESTS, runs):
                out = _text(run.communicate()[0])
                if run.returncode:
                    failed.append("%s (종료 코드 %d)\n%s" % (path, run.returncode, out.rstrip()))
        except BaseException:
            with interrupt_later():
                end([run for run in runs if run.returncode is None])
            raise
    if failed:
        raise Stop("판 테스트가 실패했다. 올리지도 머지하지도 않았다.\n" + "\n".join(failed))


@contextlib.contextmanager
def interrupt_later():
    """이 안에서 온 Ctrl-C 를 미뤘다가 나갈 때 낸다. 안에서 예외가 나면 그 예외만 나간다.

    터미널의 Ctrl-C 는 띄운 git 에도 가므로, 이 안의 git 은 다른 세션으로 띄운다. 그 git 은 암호를 묻지 못한다.
    """
    global _apart
    came = []
    before = signal.signal(signal.SIGINT, lambda *_: came.append(True))
    _apart = True
    try:
        yield
    finally:
        _apart = False
        signal.signal(signal.SIGINT, before)
    if came and before is not signal.SIG_IGN:
        raise KeyboardInterrupt


def end(runs):
    """도는 프로세스 그룹을 끝내고, 그룹이 빌 때까지 기다린다. 5초 안에 비지 않으면 강제로 끝낸다."""
    for run in runs:
        with contextlib.suppress(ProcessLookupError, PermissionError):      # 그룹에 남은 것이 없다
            for how in (signal.SIGTERM, signal.SIGKILL):
                os.killpg(run.pid, how)
                for _ in range(500):
                    run.poll()
                    time.sleep(0.01)
                    os.killpg(run.pid, 0)


def push(plan, commit):
    """그 커밋을 PR 브랜치에 올린다. 실패로 보여도 원격 끝이 그 커밋이면 올라간 것이다. 올라간 것을 안 때만 돌아온다."""
    up = "커밋 %s 는 이 브랜치와 PR 브랜치에 있다. 머지는 부르지 않았다." % commit[:9]
    plan.where = ("올리는 도중에 멈췄다. 올라갔는지 모른다. 부르기 전 커밋 %s · 올리려던 커밋 %s"
                  % (plan.head[:9], commit[:9]))
    try:
        git("push", "origin", "%s:refs/heads/%s" % (commit, plan.branch))
    except Unread as e:
        with interrupt_later():
            settle_push(plan, commit, str(e))
            plan.where = up
    except (KeyboardInterrupt, OSError):        # 올라갔어도 머지로 이어 가지 않는다
        with interrupt_later():
            try:
                settle_push(plan, commit, "올리는 도중에 멈췄다.")
                plan.where = up
            except (Stop, Unread) as e:
                plan.where = str(e)
        raise
    plan.where = up


def settle_push(plan, commit, why):
    """끝나지 못한 올리기 뒤에 원격 끝을 읽는다. 그 커밋이면 돌아오고, 부르기 전 커밋이면 되돌리고 Stop."""
    both = "부르기 전 커밋 %s · 올리려던 커밋 %s" % (plan.head[:9], commit[:9])
    ref = "refs/heads/" + plan.branch
    try:
        rows = [row.split("\t") for row in git("ls-remote", "origin", ref).splitlines()]
    except Unread as e:
        raise Unread("%s\n원격 끝도 읽지 못해 올라갔는지 모른다. 아무것도 되돌리지 않았다. %s\n%s" % (why, both, e))
    tip = {name: oid for oid, name in rows}.get(ref)        # ls-remote 는 뒤가 같은 다른 이름도 낸다
    if tip == commit:
        return
    if tip == plan.head:
        raise Stop("%s\n원격 끝은 부르기 전 커밋 그대로다. %s" % (why, take_back(plan, commit)))
    raise Stop("%s\n%s. 아무것도 되돌리지 않았다. %s"
               % (why, "원격 끝이 다른 커밋 %s 다" % tip[:9] if tip else "원격에 브랜치 %s 가 없다" % plan.branch, both))


def wait_for_github(pr, plan, commit):
    """GitHub 이 그 커밋의 머지 가능 여부를 셈하기를 기다린다. 끝내 못 봐도 돌아온다 — 머지를 불러 답을 듣는다."""
    until = time.monotonic() + COUNTING
    while True:
        try:
            seen = view(pr, "headRefOid,mergeable,state")
        except Unread as e:
            raise Unread("%s\n%s" % (e, plan.where))
        if seen["state"] != "OPEN" or (seen["headRefOid"] == commit and seen["mergeable"] != "UNKNOWN"):
            return
        if time.monotonic() + PAUSE > until:
            return
        time.sleep(PAUSE)


def merge(pr, plan, commit):
    """PR 의 끝이 그 커밋일 때만 머지한다. 그 커밋으로 머지됨을 읽은 뒤에만 돌아오고, 그때 읽은 PR 을 낸다."""
    wait_for_github(pr, plan, commit)
    plan.where = "커밋 %s 는 이 브랜치와 PR 브랜치에 있다. 머지를 불렀지만 됐는지는 확인하지 못했다." % commit[:9]
    done = subprocess.run((sys.executable, GH_REPO, "pr-merge", str(pr), "--merge", "--match-head-commit", commit),
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    said = "머지 명령의 답(종료 코드 %d): %s" % (done.returncode, _text(done.stdout).strip() or "출력 없음")
    try:
        seen = view(pr)
        for _ in range(0 if done.returncode else 5):        # 됐다고 했는데 아직 열려 있으면 잠시 더 본다
            if seen["state"] != "OPEN":
                break
            time.sleep(PAUSE)
            seen = view(pr)
    except Unread as e:
        raise Unread("%s\n%s\n%s" % (e, plan.where, said))
    if seen["state"] != "MERGED":
        raise Stop("PR #%d 이 머지된 것을 확인하지 못했다(상태 %s). 커밋 %s 는 PR 브랜치에 올라가 있다.\n%s"
                   % (pr, seen["state"], commit[:9], said))
    if seen["headRefOid"] != commit:
        plan.where = ("PR #%d 은 이 명령이 올린 커밋이 아닌 끝으로 머지됐다. 머지된 끝 %s · 올린 커밋 %s"
                      % (pr, seen["headRefOid"][:9], commit[:9]))
        raise Stop("%s\n%s\n%s" % (plan.where, _listed(landed(plan)), said))
    plan.where = "PR #%d 은 커밋 %s 로 머지됐다. 그사이 끼어든 PR 이 있는지는 확인하지 못했다." % (pr, commit[:9])
    return seen


def landed(plan):
    """적은 판이 지금 원격의 기본 브랜치에 있는가, 플러그인마다 한 줄."""
    if not plan.versions:
        return ["적은 판은 없다"]
    try:
        name, main = fetch_main(plan.branch)
        files, lines = version_files(main), []
        for plugin, version in plan.versions.items():
            there = version in changelog.versions(_read(files, log_of(plugin)))
            lines.append("%s %s — origin/%s 의 CHANGELOG 에 %s. 거기 판: %s"
                         % (plugin, version, name, "있다" if there else "없다. 이 판은 들어가지 않았다",
                            version_in(main, plugin)))
        return lines
    except (Stop, Unread) as e:
        return ["적은 판(%s)이 기본 브랜치에 들어갔는지 확인하지 못했다: %s" % (_versions(plan), e)]


def version_in(rev, plugin):
    """그 커밋에 적힌 판. 읽지 못하면 그렇다고 하는 글."""
    try:
        return version_of(git("cat-file", "blob", "%s:%s" % (rev, manifest_of(plugin)))) or "없음"
    except (JsonConflict, Unread) as e:
        return "확인하지 못했다(%s)" % e


def slipped_in(plan, seen):
    """머지 커밋의 첫 부모가 확인한 main 이 아니면 알릴 글, 같으면 빈 글. 머지는 이미 됐으니 읽지 못해도 멈추지 않는다."""
    try:
        merged = (seen["mergeCommit"] or {}).get("oid")
        if not merged:
            raise Unread("gh 가 머지 커밋을 내지 않았다")
        git("fetch", "origin")
        before = git("rev-parse", "--verify", merged + "^1").strip()
        if before == plan.main:
            return ""
    except Unread as e:
        return "머지는 됐지만, 그사이 끼어든 PR 이 있는지는 확인하지 못했다: %s" % e
    return ("확인하고 머지하는 사이 main 에 다른 변경이 끼어들었다(%s → %s). 합쳐진 main 은 전체 테스트를 거치지 않았으니 "
            "main 에서 전체 테스트를 돌린다.\n%s"
            % (plan.main[:9], before[:9],
               _listed("%s — 끼어든 main 의 판: %s · 이 PR 의 판: %s" % (plugin, version_in(before, plugin), version)
                       for plugin, version in plan.versions.items()))).rstrip()


def merge_pr(pr, bumps):
    """확인하고, 판을 적고, 판 테스트를 거쳐 올리고 머지한다."""
    plan = check(pr, bumps)
    commit = write_versions(plan)
    try:
        with interrupt_later():
            land(plan.branch, plan.head, commit)
        run_version_tests()
        # 바뀌었으면 판 테스트가 올릴 커밋이 아닌 글을 읽었을 수 있다
        still(plan.branch, commit, "판 테스트가 도는 사이", "올리지도 머지하지도 않았다")
    except BaseException:
        with interrupt_later():
            print(take_back(plan, commit), file=sys.stderr)
        raise
    try:
        push(plan, commit)
        seen = merge(pr, plan, commit)
        print("PR #%d 이 머지됐다(커밋 %s) — %s" % (pr, commit[:9], _versions(plan) or "판을 올린 플러그인은 없다"))
        notice = slipped_in(plan, seen)
        if notice:
            print(notice, file=sys.stderr)
    except (KeyboardInterrupt, OSError):
        with interrupt_later():
            print(plan.where, file=sys.stderr)
        raise


# ── 명령줄 ───────────────────────────────────────────────────────────────────

def pr_number(text):
    if not re.fullmatch(r"[1-9][0-9]*", text):
        raise argparse.ArgumentTypeError("PR 번호가 아니다: %s" % text)
    return int(text)


def plugin_part(text):
    found = BUMP.fullmatch(text)
    if not found:
        raise argparse.ArgumentTypeError("<플러그인>=<major|minor|patch> 꼴이 아니다: %s" % text)
    return found.groups()


def parse(argv):
    parser = argparse.ArgumentParser(description="판 파일을 맞추고(--sync) PR 을 머지한다(<PR> --bump …).",
                                     allow_abbrev=False)
    parser.add_argument("pr", nargs="?", type=pr_number, metavar="PR")
    parser.add_argument("--sync", action="store_true", help="기본 브랜치를 합치고 CHANGELOG 와 판 줄을 맞춘다")
    parser.add_argument("--bump", action="append", type=plugin_part, default=[], metavar="<플러그인>=<major|minor|patch>")
    args = parser.parse_args(argv)
    if args.sync == (args.pr is not None) or (args.sync and args.bump):
        parser.error("--sync 만 주거나, PR 번호와 --bump 를 준다")
    names = [name for name, _ in args.bump]
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
        parser.error("--bump 를 두 번 준 플러그인: %s" % ", ".join(twice))
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse(argv)
    try:
        os.chdir(git("rev-parse", "--show-toplevel").rstrip("\n"))
        if args.sync:
            sync()
        else:
            merge_pr(args.pr, dict(args.bump))
    except (Stop, JsonConflict) as e:
        print(e, file=sys.stderr)
        return 1
    except (Unread, OSError) as e:
        print(e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
