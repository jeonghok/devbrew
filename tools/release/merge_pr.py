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


# ── 시작하기 전 ──────────────────────────────────────────────────────────────

def ready_branch():
    """고친 파일이 없고 합치는 중이 아닌 지금 브랜치의 이름. 아니면 Stop."""
    left = [entry[3:] for entry in _names("status", "--porcelain", "-z", "--no-renames", "--untracked-files=normal")]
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


def settle(main):
    """(맞춘 글: 경로 → 글, 합칠 수 없는 파일: 경로 → 이유). HEAD 와 main 양쪽에 있는 파일만 본다."""
    forks = [version_files(rev) for rev in git("merge-base", "--all", "HEAD", main).split()]
    ours, theirs = version_files("HEAD"), version_files(main)
    texts, stuck = {}, {}
    for path in sorted(set(ours) & set(theirs)):
        if ours[path] == theirs[path]:
            continue
        is_log = CHANGELOG.fullmatch(path)
        mine, main_text = git("cat-file", "blob", ours[path]), git("cat-file", "blob", theirs[path])
        bases = [git("cat-file", "blob", fork[path]) if path in fork else ("" if is_log else "{}") for fork in forks]
        try:
            if is_log:
                texts[path] = changelog.sync(bases[0], mine, main_text, bases[1:])
            elif mine == bases[0]:
                texts[path] = main_text
            elif version_of(mine) is not None and version_of(main_text) is not None:
                texts[path] = merge_json(bases[0], mine, main_text)
        except changelog.PastEdited:
            stuck[path] = "양쪽에서 바뀌어 스크립트가 합칠 수 없다"
        except JsonConflict as e:
            stuck[path] = str(e)
    return texts, stuck


def sync():
    branch = ready_branch()
    name, main = fetch_main(branch)
    head = git("rev-parse", "HEAD").strip()
    texts, stuck = settle(main)
    try:
        merge = ("merge", "--no-ff", "--no-commit", main)
        code, out, err = _run(*merge)
        conflicts = _names("diff", "--name-only", "-z", "--diff-filter=U")
        if code and not conflicts:
            raise _failed(merge, code, out, err)
        for path in conflicts:
            if path not in texts:
                stuck.setdefault(path, "충돌")
        if stuck:
            raise Stop("맞추지 못한 파일이 있다:\n%s\norigin/%s 을 직접 합쳐 이 파일을 풀고 커밋한 뒤 다시 부른다."
                       % (_listed("%s — %s" % pair for pair in sorted(stuck.items())), name))
        for path, text in texts.items():
            with open(path, "w", encoding="utf-8", errors="surrogateescape", newline="") as fh:
                fh.write(text)
        if texts:
            git("add", "--", *texts)
        merging = _merging()
        if not merging and not _names("diff", "--cached", "--name-only", "-z"):
            print("바뀐 것이 없다 — origin/%s(%s) 이 이미 들어 있고 판 파일도 맞다" % (name, main[:9]))
            return
        git("commit", "-q", "-m", ("chore(release): origin/%s 을 합치고 판 파일을 맞춘다" if merging
                                   else "chore(release): 판 파일을 origin/%s 에 맞춘다") % name)
    except BaseException:
        undo(head, texts)
        raise
    print("%s 커밋 %s — origin/%s(%s) 에 맞췄다. 올리지 않았다(push 는 부른 쪽이 한다)."
          % (branch, git("rev-parse", "--short", "HEAD").strip(), name, main[:9]))


def undo(head, paths):
    """커밋하지 못한 합치기와 고쳐 쓴 파일을 되돌린다. 시작할 때 고친 파일이 없었으니 잃는 것이 없다."""
    steps = []
    if paths:
        steps.append(("checkout", "-q", "HEAD", "--") + tuple(paths))   # 고쳐 쓴 파일이 남으면 --abort 가 거절한다
    if _merging():
        steps.append(("merge", "--abort"))
    for step in steps:
        code, out, err = _run(*step)
        if code:
            print("되돌리지 못했다 — `git status` 로 남은 것을 본다. %s" % _failed(step, code, out, err), file=sys.stderr)
            return
    if _run("rev-parse", "HEAD")[1].strip() == head:
        print("브랜치와 파일은 부르기 전 그대로다.", file=sys.stderr)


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
