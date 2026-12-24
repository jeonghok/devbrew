#!/usr/bin/env python3
"""판 파일을 맞추고 PR 을 머지한다. 지금 폴더의 git 레포에서 일한다.

  merge_pr.py --sync                          전체 테스트 앞 — 기본 브랜치를 합치고 CHANGELOG 와 판 줄을 맞춘다
  merge_pr.py <PR> --bump <플러그인>=<자리>   판을 적고 머지한다. 자리는 major · minor · patch

종료 코드: 0 됨 · 1 멈춤(이유를 적는다) · 2 부른 꼴이 틀림 · 3 읽지 못함(git 이나 파일)
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

import changelog
from plugin_version import JsonConflict, merge_json, version_of

CHANGELOG = re.compile(r"plugins/[^/]+/CHANGELOG\.md")
MANIFEST = re.compile(r"plugins/[^/]+/\.claude-plugin/plugin\.json")
BUMP = re.compile(r"([^=/\s]+)=(major|minor|patch)")
ORIGIN = "refs/remotes/origin/"


class Stop(Exception):
    """사람이나 부른 쪽이 풀어야 해서 멈춘다."""


class Unread(Exception):
    """git 이 실패해 이어 갈 수 없다."""


# ── git ──────────────────────────────────────────────────────────────────────

def _run(*args):
    # UTF-8 이 아닌 바이트와 줄 끝을 그대로 돌려 쓰려고 바이트로 받는다.
    done = subprocess.run(("git",) + args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return done.returncode, _text(done.stdout), _text(done.stderr)


def _text(raw):
    return raw.decode("utf-8", "surrogateescape")


def _failed(args, code, out, err):
    return Unread("git %s 가 실패했다(종료 코드 %d)\n%s" % (" ".join(args), code, (err.strip() or out.strip())))


def git(*args: str) -> str:
    """git 의 표준 출력. 실패하면 Unread."""
    code, out, err = _run(*args)
    if code:
        raise _failed(args, code, out, err)
    return out


def _names(*args):
    """`-z` 를 붙여 부른 git 이 낸 이름들."""
    return [name for name in git(*args).split("\0") if name]


def _merging():
    return _run("rev-parse", "-q", "--verify", "MERGE_HEAD")[0] == 0


def _changed():
    """커밋과 다른 파일. 추적하지 않는 파일도 센다. 무시되는 파일은 빼고."""
    return [entry[3:] for entry in _names("status", "--porcelain", "-z", "--no-renames", "--untracked-files=normal")]


# ── 시작하기 전 ──────────────────────────────────────────────────────────────

def ready_branch():
    """고친 파일이 없고 합치는 중이 아닌 지금 브랜치의 이름. 아니면 Stop."""
    left = _changed()
    if left:
        raise Stop("커밋하지 않은 파일이 있다:\n" + _listed(left))
    if _merging():
        raise Stop("합치는 중이다(MERGE_HEAD 가 있다) — 커밋하거나 되돌린 뒤 다시 부른다")
    code, out, _ = _run("symbolic-ref", "-q", "--short", "HEAD")
    if code:
        raise Stop("브랜치 위가 아니다(떨어진 HEAD)")
    return out.strip()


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
    found = {}
    for entry in _names("ls-tree", "-r", "-z", rev, "--", "plugins/"):
        info, _, path = entry.partition("\t")
        mode, _, blob = info.split(" ")
        if mode.startswith("100") and (CHANGELOG.fullmatch(path) or MANIFEST.fullmatch(path)):
            found[path] = blob
    return found


def settle(name, main, forks):
    """(맞춘 글: 경로 → 글, 맞출 수 없는 파일: 경로 → 이유). HEAD 와 main 양쪽에 있는 파일만 본다."""
    sides = [("이 브랜치", "HEAD"), ("origin/" + name, main)] + [("갈라진 자리 " + rev[:9], rev) for rev in forks]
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
                broken = unreadable([whose for whose, _ in sides], [mine, theirs] + bases)
                if broken:
                    stuck[path] = broken
                elif version_of(mine) is not None and version_of(theirs) is not None:
                    texts[path] = merge_json(bases[0], mine, theirs, bases[1:])
        except changelog.PastEdited:
            stuck[path] = "양쪽에서 바뀌어 스크립트가 합칠 수 없다. " + how
        except JsonConflict as e:
            stuck[path] = "%s. %s" % (e, how)
    return texts, stuck


def unreadable(names, texts):
    """JSON 으로 읽을 수 없는 첫 글의 주인과 이유. 없으면 None."""
    for whose, text in zip(names, texts):
        try:
            version_of(text)
        except JsonConflict as e:
            return "%s 의 글: %s. 그 글을 고친다" % (whose, e)
    return None


def in_the_way(main, forks):
    """main 이 새로 더하거나 고친, HEAD 에 없는 경로를 막는 추적하지 않는 파일. git 은 무시되는 파일을 말없이 덮는다."""
    absent = set(_names("diff", "--name-only", "-z", "--no-renames", "--diff-filter=A", "HEAD", main))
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
    branch = ready_branch()
    name, main = fetch_main(branch)
    head = git("rev-parse", "HEAD").strip()
    forks = git("merge-base", "--all", "HEAD", main).split()
    blocking = in_the_way(main, forks)
    if blocking:
        raise Stop("origin/%s 이 더하는 파일의 자리에 git 이 추적하지 않는 파일이 있다. 합치면 덮인다:\n%s\n"
                   "옮긴 뒤 다시 부른다." % (name, _listed(blocking)))
    texts, stuck = settle(name, main, forks)
    try:
        merge = ("merge", "--no-ff", "--no-commit", main)
        code, out, err = _run(*merge)
        conflicts = _names("diff", "--name-only", "-z", "--diff-filter=U")
        if code and not conflicts:
            raise _failed(merge, code, out, err)
        for path in conflicts:
            if path not in texts:
                stuck.setdefault(path, "충돌. origin/%s 을 직접 합쳐 푼다" % name)
        if stuck:
            raise Stop("맞추지 못한 파일이 있다. 푼 뒤 다시 부른다:\n"
                       + _listed("%s — %s" % pair for pair in sorted(stuck.items())))
        for path, text in texts.items():
            with open(path, "w", encoding="utf-8", errors="surrogateescape", newline="") as fh:
                fh.write(text)
        if texts:
            git("add", "--", *texts)
        merging = _merging()
        if not merging and not _names("diff", "--cached", "--name-only", "-z"):
            print("바뀐 것이 없다 — origin/%s(%s) 이 이미 들어 있고, 양쪽에 있는 CHANGELOG · plugin.json 에서 맞출 것을 찾지 못했다"
                  % (name, main[:9]))
            return
        git("commit", "-q", "-m", ("chore(release): origin/%s 을 합치고 판 파일을 맞춘다" if merging
                                   else "chore(release): 판 파일을 origin/%s 에 맞춘다") % name)
    except BaseException:
        undo(head, texts)
        raise
    print("%s 커밋 %s — origin/%s(%s) 에 맞췄다. 올리지 않았다(push 는 부른 쪽이 한다)."
          % (branch, git("rev-parse", "--short", "HEAD").strip(), name, main[:9]))


def undo(head, paths):
    """커밋하지 못한 합치기와 고쳐 쓴 파일을 되돌리고, 부르기 전과 같은지 보고 알린다. 남은 파일은 지우지 않는다."""
    steps = []
    if paths:
        steps.append(("checkout", "-q", "HEAD", "--") + tuple(paths))   # 고쳐 쓴 파일이 남으면 --abort 가 거절한다
    if _merging():
        steps.append(("merge", "--abort"))
    said = []
    for step in steps:
        code, out, err = _run(*step)
        if code:
            said.append("되돌리지 못했다: %s" % _failed(step, code, out, err))
    try:
        now, left = git("rev-parse", "HEAD").strip(), _changed()
    except Unread as e:
        said.append("부르기 전과 같은지 확인하지 못했다: %s" % e)
    else:
        if now != head:
            said.append("끝 커밋이 %s 에서 %s 로 바뀌었다." % (head[:9], now[:9]))
        if _merging():
            said.append("아직 합치는 중이다(MERGE_HEAD 가 있다).")
        if left:
            said.append("커밋과 다른 파일이 남았다. 지우지 않았다:\n" + _listed(left))
    print("\n".join(said) or "브랜치와 파일은 부르기 전 그대로다.", file=sys.stderr)


def _listed(lines):
    return "\n".join("  " + line for line in lines)


# ── 명령줄 ───────────────────────────────────────────────────────────────────

def pr_number(text):
    if not re.fullmatch(r"[1-9][0-9]*", text):
        raise argparse.ArgumentTypeError("PR 번호가 아니다: %s" % text)
    return int(text)


def bump(text):
    found = BUMP.fullmatch(text)
    if not found:
        raise argparse.ArgumentTypeError("<플러그인>=<major|minor|patch> 꼴이 아니다: %s" % text)
    return found.groups()


def parse(argv):
    parser = argparse.ArgumentParser(description="판 파일을 맞추고(--sync) PR 을 머지한다(<PR> --bump …).",
                                     allow_abbrev=False)
    parser.add_argument("pr", nargs="?", type=pr_number, metavar="PR")
    parser.add_argument("--sync", action="store_true", help="기본 브랜치를 합치고 CHANGELOG 와 판 줄을 맞춘다")
    parser.add_argument("--bump", action="append", type=bump, default=[], metavar="<플러그인>=<major|minor|patch>")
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
        if not args.sync:
            raise Stop("머지는 아직 만들지 않았다 — 지금 되는 것은 --sync 뿐이다")
        sync()
    except Stop as e:
        print(e, file=sys.stderr)
        return 1
    except (Unread, OSError) as e:
        print(e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
