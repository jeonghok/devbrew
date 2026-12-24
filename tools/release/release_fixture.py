"""`merge_pr.py` 테스트의 준비물 — 임시 원격과 작업 레포.

실제 GitHub 과 이 레포의 git 은 건드리지 않는다. 가짜는 원격으로 가는 ssh 다.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(os.path.dirname(HERE))

CL_P = "plugins/p/CHANGELOG.md"
PJ_P = "plugins/p/.claude-plugin/plugin.json"

P_LOG = """# Changelog

## [1.0.1] — 2026-01-02

### Fixed
- 둘

## [1.0.0] — 2026-01-01

### Added
- 하나
"""
Q_LOG = """# Changelog

## [2.3.4] — 2026-01-04

### Changed
- 넷

## [2.3.3] — 2026-01-03

### Fixed
- 셋
"""
LOGS = {"p": P_LOG, "q": Q_LOG}

# git 은 마지막 인자로 `git-upload-pack 'me/r.git'` 같은 명령을 준다.
SSH = """#!/bin/sh
for last in "$@"; do :; done
command=${last%% *}
exec git "${command#git-}" "$(dirname "$0")/../hub.git"
"""


def manifest(plugin, version):
    """`plugin.json` 의 글."""
    return json.dumps({"name": plugin, "description": plugin + " 설명", "version": version,
                       "author": {"name": "me"}}, ensure_ascii=False, indent=2) + "\n"


def with_section(text, heading, body):
    """첫 `## [` 앞에 절을 끼운다."""
    head, mark, rest = text.partition("## [")
    return head + heading + "\n\n" + body + "\n\n" + mark + rest


def with_unreleased(text, body):
    return with_section(text, "## [Unreleased]", body)


def released(plugin, version, body):
    """준비물의 판 위에 새 판을 낸 `plugin.json` 과 CHANGELOG."""
    return {"plugins/%s/.claude-plugin/plugin.json" % plugin: manifest(plugin, version),
            "plugins/%s/CHANGELOG.md" % plugin:
                with_section(LOGS[plugin], "## [%s] — 2026-02-01" % version, body)}


def headings(text):
    """절 제목의 `[` 와 `]` 사이."""
    return [line[4:line.index("]")] for line in text.splitlines() if line.startswith("## [")]


def version(repo, plugin):
    return json.loads(repo.read("plugins/%s/.claude-plugin/plugin.json" % plugin))["version"]


def write(root, path, text):
    full = os.path.join(root, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(text)


class Repo:
    """`root` 아래의 원격 `hub.git`, 작업 레포 `work`, main 에 올리는 다른 clone `other`."""

    def __init__(self, root):
        self.root = root
        self.hub, self.work, self.other = (os.path.join(root, n) for n in ("hub.git", "work", "other"))
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GH_"))}
        env.update(
            GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
            GIT_SSH=os.path.join(root, "bin", "ssh"), GIT_SSH_VARIANT="simple",
            GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t",
            GH_CONFIG_DIR=os.path.join(root, "gh"), PYTHONDONTWRITEBYTECODE="1")
        self.env = env

    def build(self):
        """빈 `root` 에 원격과 두 clone 을 세운다."""
        os.makedirs(os.path.join(self.root, "gh"))
        write(self.root, "bin/ssh", SSH)
        os.chmod(self.env["GIT_SSH"], 0o755)
        self._git(self.root, "init", "-q", "--bare", "-b", "main", self.hub)
        self._git(self.root, "init", "-q", "-b", "main", self.work)
        for path in (self.hub, self.work):
            self._git(path, "config", "gc.auto", "0")       # 케이스가 끝난 뒤까지 도는 정리를 막는다
            self._git(path, "config", "maintenance.auto", "false")
        self.git("remote", "add", "origin", "git@github.com:me/r.git")

        for plugin, number in (("p", "1.0.1"), ("q", "2.3.4")):
            self.write("plugins/%s/.claude-plugin/plugin.json" % plugin, manifest(plugin, number))
            self.write("plugins/%s/CHANGELOG.md" % plugin, LOGS[plugin])
        for path in ("plugins/p/a.md", "plugins/p/README.md", "plugins/q/a.md", "shared/s.py", "shared/t.py"):
            self.write(path, "# 처음\n")
        os.makedirs(os.path.join(self.work, "plugins/p/tests"))
        os.symlink("../../shared/s.py", os.path.join(self.work, "plugins/p/s.py"))
        os.symlink("../../../shared/t.py", os.path.join(self.work, "plugins/p/tests/t.py"))
        os.makedirs(os.path.join(self.work, "shared/tests"))
        for name in ("assert.sh", "test_changelog_integrity.sh", "test_version_bump_merge.sh"):
            shutil.copy(os.path.join(TOP, "shared/tests", name), os.path.join(self.work, "shared/tests", name))
        self.commit("처음")
        self.git("push", "-q", "origin", "main")
        self.git("fetch", "-q", "origin")
        self.git("remote", "set-head", "origin", "-a")
        shutil.copytree(self.work, self.other, symlinks=True)

    def _git(self, cwd, *args):
        done = subprocess.run(("git",) + args, cwd=cwd, env=self.env, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if done.returncode:
            raise AssertionError("준비물의 git %s 실패: %s" % (" ".join(args), done.stderr))
        return done.stdout

    def git(self, *args):
        return self._git(self.work, *args)

    def write(self, path, text):
        write(self.work, path, text)

    def read(self, path):
        with open(os.path.join(self.work, path), encoding="utf-8") as fh:
            return fh.read()

    def commit(self, message, *paths):
        """`paths` 만, 없으면 모두 커밋한다."""
        self.git("add", *(("--",) + paths if paths else ("-A",)))
        self.git("commit", "-q", "-m", message)

    def branch(self, name, start="origin/main"):
        self.git("checkout", "-q", "--no-track", "-b", name, start)

    def rev(self, ref="HEAD"):
        return self.git("rev-parse", "--verify", ref).strip()

    def hub_rev(self, branch):
        return self._git(self.hub, "rev-parse", "--verify", "refs/heads/" + branch).strip()

    def on_main(self, files):
        """다른 clone 에서 main 에 커밋해 올린다. 작업 레포는 아직 모른다."""
        self._git(self.other, "pull", "-q", "--ff-only", "origin", "main")
        for path, text in files.items():
            write(self.other, path, text)
        self._git(self.other, "add", "-A")
        self._git(self.other, "commit", "-q", "-m", "main 의 변경")
        self._git(self.other, "push", "-q", "origin", "main")

    def run(self, *args, cwd=None):
        """이 레포의 `merge_pr.py` 를 `work`(또는 그 아래 `cwd`)에서 부른다."""
        return subprocess.run((sys.executable, os.path.join(HERE, "merge_pr.py")) + args,
                              cwd=os.path.join(self.work, cwd or "."), env=self.env, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)


class ReleaseCase(unittest.TestCase):
    """클래스마다 틀을 한 번 세우고, 케이스마다 복사한 새 `self.repo` 를 준다."""

    @classmethod
    def setUpClass(cls):
        cls._base = tempfile.mkdtemp(prefix="release.")
        cls.addClassCleanup(shutil.rmtree, cls._base)
        cls._copies = 0
        cls._template = os.path.join(cls._base, "template")
        os.mkdir(cls._template)
        Repo(cls._template).build()

    def setUp(self):
        self.repo = self.new_repo()

    def new_repo(self):
        cls = type(self)
        cls._copies += 1
        root = os.path.join(cls._base, str(cls._copies))
        shutil.copytree(cls._template, root, symlinks=True)
        return Repo(root)
