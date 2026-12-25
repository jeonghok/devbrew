"""`merge_pr.py` 테스트의 준비물 — 임시 원격과 작업 레포.

실제 GitHub 과 이 레포의 git 은 건드리지 않는다. 가짜는 원격으로 가는 ssh 와 gh 다.
"""
import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(os.path.dirname(HERE))

CL_P = "plugins/p/CHANGELOG.md"
CL_Q = "plugins/q/CHANGELOG.md"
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

# git 은 마지막 인자로 `git-upload-pack 'me/r.git'` 같은 명령을 준다. `RECEIVE` 는 올리기를 받았을 때 하는 일이다.
SSH = """#!/bin/sh
for last in "$@"; do :; done
hub="$(dirname "$0")/../hub.git"
if [ -e "$0.down" ]; then echo "가짜 ssh: 닿지 않는다" >&2; exit 255; fi
case "$last" in git-receive-pack*)
  RECEIVE
esac
if [ -e "$0.receiving" ]; then : > "$0.asked"; HOLD; fi
exec git upload-pack "$hub"
"""
RECEIVE = {
    "ok": 'exec git receive-pack "$hub"',
    "reject": 'echo "가짜 ssh: 받지 않는다" >&2; exit 1',
    "landed": 'git receive-pack "$hub"; exit 1',
    "blind": ': > "$0.down"; exit 1',
    "other": 'cd "$hub" && git update-ref refs/heads/BRANCH '
             '"$(git commit-tree -p refs/heads/BRANCH -m "남의 커밋" refs/heads/BRANCH^{tree})"; exit 1',
    "last": ': > "$0.down"; exec git receive-pack "$hub"',
    "hold": ': > "$0.receiving"; HOLD; exit 1',
}
HOLD = 'while [ -e "$0" ] && [ ! -e "$(dirname "$0")/go" ]; do sleep 0.05; done'      # `Repo.go` 까지 붙잡는다

# 옆의 gh.json 이 PR 과 설정이다. PR 의 끝 커밋과 머지는 hub.git 에서 진짜로 한다.
GH = r"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "gh.json")


def git(*args):
    return subprocess.run(("git", "-C", os.path.join(HERE, "..", "hub.git")) + args, encoding="utf-8",
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def tip(branch):
    return git("rev-parse", "--verify", "refs/heads/" + branch).stdout.strip()


def refuse(why):
    print(why, file=sys.stderr)
    sys.exit(1)


args = sys.argv[1:]
if args[-2:] != ["-R", "github.com/me/r"]:
    refuse("가짜 gh: 다른 레포다 %s" % args)
with open(STATE, encoding="utf-8") as fh:
    state = json.load(fh)
pr = state["prs"].get(args[2])
if pr is None:
    refuse("GraphQL: Could not resolve to a PullRequest with the number of %s." % args[2])
head = pr.get("headRefOid") or tip(pr["headRefName"])


def save():
    with open(STATE, "w", encoding="utf-8") as fh:
        json.dump(state, fh)


def mark(name):
    open(os.path.join(HERE, name), "w").close()


if args[:2] == ["pr", "view"] and args[3] == "--json" and len(args) == 7:
    fields = args[4].split(",")
    if "mergeable" in fields:       # 차례로 하나씩 내고, 마지막 값은 되풀이한다
        pr["mergeable"] = state["mergeable"][0]
        state["mergeable"] = state["mergeable"][1:] or state["mergeable"]
        save()
        mark("gh.counting")
    print(json.dumps({key: head if key == "headRefOid" else pr[key] for key in fields}))
elif args[:2] == ["pr", "merge"] and args[3:5] == ["--merge", "--match-head-commit"] and len(args) == 8:
    if pr["state"] == "MERGED":     # 종료 코드는 진짜 gh 에서 재지 않았다
        print("! Pull request me/r#%s was already merged" % args[2], file=sys.stderr)
        sys.exit(0)
    if pr["state"] != "OPEN":
        refuse("Pull request #%s is not mergeable: the pull request is closed." % args[2])
    if args[5] != head:
        refuse("Head branch was modified. Review and try the merge again.")
    if state["merge"] == "refuse":
        refuse("Pull request #%s is not mergeable: the base branch policy prohibits the merge." % args[2])
    if pr.get("mergeable", state["mergeable"][0]) == "UNKNOWN":        # 셈하는 중에 부르면 거절된다고 본다. 진짜 GitHub 에서 재지 않았다
        refuse("Pull request #%s is not mergeable: GitHub is still computing mergeability." % args[2])
    if state["merge"] == "hold":
        mark("gh.merging")
        while os.path.exists(STATE) and not os.path.exists(os.path.join(HERE, "go")):
            time.sleep(0.05)
        refuse("가짜 gh: 붙잡았다 놓았다")
    if state["merge"] == "says_ok_but_open":
        sys.exit(0)
    if tip("slipped-in"):
        git("update-ref", "refs/heads/" + pr["baseRefName"], tip("slipped-in"))
    main = tip(pr["baseRefName"])
    tree = git("merge-tree", "--write-tree", main, head)
    if tree.returncode:
        refuse("Pull request #%s is not mergeable: the merge commit cannot be cleanly created." % args[2])
    merged = git("commit-tree", tree.stdout.strip(), "-p", main, "-p", head, "-m", "Merge pull request").stdout.strip()
    git("update-ref", "refs/heads/" + pr["baseRefName"], merged, main)
    pr.update(state="MERGED", mergeCommit={"oid": merged}, headRefOid=head)     # 머지된 PR 의 끝은 더 움직이지 않는다
    save()
    if state["merge"] == "merges_but_fails":
        refuse("가짜 gh: 합치고 나서 실패로 끝난다")
else:
    refuse("가짜 gh 가 모르는 명령이다: %s" % args)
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


def sections(text):
    """판 → 절 본문."""
    found = {}
    for part in ("\n" + text).split("\n## [")[1:]:
        heading, _, body = part.partition("\n")
        found[heading[:heading.index("]")]] = body
    return found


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
            PATH=os.path.join(root, "bin") + os.pathsep + env["PATH"],
            GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
            GIT_SSH=os.path.join(root, "bin", "ssh"), GIT_SSH_VARIANT="simple",
            GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t",
            GH_CONFIG_DIR=os.path.join(root, "gh"), PYTHONDONTWRITEBYTECODE="1")
        self.env = env

    def build(self):
        """빈 `root` 에 원격과 두 clone 을 세운다."""
        os.makedirs(os.path.join(self.root, "gh"))
        write(self.root, "bin/ssh", SSH.replace("RECEIVE", RECEIVE["ok"]).replace("HOLD", HOLD))
        write(self.root, "bin/gh", "#!" + sys.executable + "\n" + GH)
        for name in ("ssh", "gh"):
            os.chmod(os.path.join(self.root, "bin", name), 0o755)
        write(self.root, "bin/gh.json", json.dumps({"prs": {}, "merge": "ok", "mergeable": ["MERGEABLE"]}))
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

    def on_main(self, files, to="main"):
        """다른 clone 에서 main 에 커밋해 올린다. 작업 레포는 아직 모른다."""
        self._git(self.other, "pull", "-q", "--ff-only", "origin", "main")
        for path, text in files.items():
            write(self.other, path, text)
        self._git(self.other, "add", "-A")
        self._git(self.other, "commit", "-q", "-m", "main 의 변경")
        self._git(self.other, "push", "-q", "origin", "main:refs/heads/" + to)

    def hub_read(self, path):
        """원격 main 의 글."""
        return self._git(self.hub, "show", "refs/heads/main:" + path)

    def hub_version(self, plugin):
        return json.loads(self.hub_read("plugins/%s/.claude-plugin/plugin.json" % plugin))["version"]

    def pr(self, number, head, **over):
        """가짜 GitHub 에 PR 을 연다. 끝 커밋은 원격 브랜치의 끝이다."""
        opened = dict(number=number, state="OPEN", headRefName=head, baseRefName="main", isCrossRepository=False,
                      mergeCommit=None)
        with open(os.path.join(self.root, "bin", "gh.json"), encoding="utf-8") as fh:
            prs = json.load(fh)["prs"]
        self.gh(prs=dict(prs, **{str(number): dict(opened, **over)}))

    def ssh(self, mode):
        """원격이 올리기를 받는 꼴. reject 받지 않는다 · landed 받고 나서 실패로 끝난다 · blind 받지 않고 그 뒤로 닿지 않는다 ·
        other 지금 브랜치에 남의 커밋을 두고 실패한다 · last 받고 그 뒤로 닿지 않는다 ·
        hold 올리기와 그 뒤의 읽기를 `go` 까지 붙잡고, 올리기는 받지 않는다 · ok 받는다."""
        receive = RECEIVE[mode].replace("BRANCH", self.git("branch", "--show-current").strip())
        write(self.root, "bin/ssh", SSH.replace("RECEIVE", receive).replace("HOLD", HOLD))

    def meanwhile(self, tool, script):
        """`tool` 이 처음 불리는 순간 `work` 에서 셸 `script` 를 한 번 돌린다. 가짜 ssh(원격을 읽을 때)나 gh,
        `git merge` — 만든 커밋을 작업 폴더에 들이기 바로 앞, `bash` — 판 테스트가 읽기 바로 앞이다."""
        path, when = os.path.join(self.root, "bin", tool), '[ "$1" = merge ]' if tool == "git" else "true"
        if tool in ("git", "bash"):
            write(self.root, "bin/%s.real" % tool, '#!/bin/sh\nexec "%s" "$@"\n' % shutil.which(tool))
            os.chmod(path + ".real", 0o755)
        else:
            os.rename(path, path + ".real")
        write(self.root, "bin/" + tool, """#!/bin/sh
if %s && mkdir "$0.once" 2>/dev/null; then (cd "$(dirname "$0")/../work" && %s) </dev/null >/dev/null 2>&1; fi
exec "$0.real" "$@"
""" % (when, script))
        os.chmod(path, 0o755)

    def git_merge_tree(self, says, code):
        """이 뒤로 `git merge-tree` 는 `printf` 꼴의 글 `says` 를 내고 `code` 로 끝난다."""
        write(self.root, "bin/git", """#!/bin/sh
if [ "$1" = merge-tree ]; then printf '%s'; exit %d; fi
exec "%s" "$@"
""" % (says, code, shutil.which("git")))
        os.chmod(os.path.join(self.root, "bin", "git"), 0o755)

    def hold_checkout(self, path):
        """이 뒤로 git 이 작업 폴더에 `path` 를 쓰다가 `go` 까지 멈춘다. 멈추면 `reached("checkout")` 이 참이다."""
        write(self.root, "bin/checkout.sh", '#!/bin/sh\n: > "$(dirname "$0")/checkout"\n%s\ncat\n' % HOLD)
        self.git("config", "filter.hold.smudge", 'sh "%s"' % os.path.join(self.root, "bin", "checkout.sh"))
        self.write(".git/info/attributes", path + " filter=hold\n")

    def reached(self, mark):
        """가짜가 남긴 표지. ssh.receiving 올리기를 받았다 · ssh.asked 그 뒤에 읽으러 왔다 · gh.counting 머지 가능
        여부를 물었다 · gh.merging 머지를 불렀다 · checkout `hold_checkout` 의 파일을 쓰는 중이다."""
        return os.path.exists(os.path.join(self.root, "bin", mark))

    def go(self):
        """붙잡아 둔 가짜 ssh 와 gh 를 놓는다."""
        write(self.root, "bin/go", "")

    def gh(self, before_merge=None, **settings):
        """가짜 gh 의 상태를 바꾼다. `merge` 는 ok(합친다) · refuse(거절한다) · says_ok_but_open(됐다고 하고 합치지 않는다) ·
        merges_but_fails(합치고 나서 실패로 끝난다) · hold(`go` 까지 붙잡고 합치지 않는다),
        `mergeable` 은 차례로 낼 값들, `before_merge` 는 합치기 직전에 main 에 들어갈 파일이다."""
        if before_merge:
            self.on_main(before_merge, to="slipped-in")
        path = os.path.join(self.root, "bin", "gh.json")
        with open(path, encoding="utf-8") as fh:
            state = json.load(fh)
        write(self.root, "bin/gh.json", json.dumps(dict(state, **settings)))

    def ready(self, number, branch, plugin, body):
        """플러그인 하나를 고친 브랜치를 `--sync` 해 올리고 PR 을 연다."""
        log = "plugins/%s/CHANGELOG.md" % plugin
        self.branch(branch)
        self.write(log, with_unreleased(self.read(log), body))
        self.write("plugins/%s/a.md" % plugin, "고침\n")
        self.commit("고침")
        self.open(number, branch)

    def open(self, number, branch):
        """지금 브랜치를 `--sync` 해 올리고 PR 을 연다."""
        done = self.run("--sync")
        if done.returncode:
            raise AssertionError("준비물의 --sync 실패: " + done.stderr)
        self.git("push", "-q", "origin", "HEAD:refs/heads/" + branch)
        self.pr(number, branch)

    def start(self, *args, **env):
        """`run` 과 같되 기다리지 않는다. 제 프로세스 그룹을 주고, 뒤에서 돌면 물려받는 「SIGINT 무시」 를 푼다."""
        with contextlib.suppress(FileNotFoundError):
            os.remove(os.path.join(self.root, "bin", "go"))
        return subprocess.Popen((sys.executable, os.path.join(HERE, "merge_pr.py")) + args, cwd=self.work,
                                env=dict(self.env, **env), encoding="utf-8", stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True,
                                preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))

    def ctrl_c(self, run):
        """터미널처럼 프로세스 그룹 전체에 SIGINT 를 보낸다. 명령이 띄운 git 도 받는다."""
        os.killpg(run.pid, signal.SIGINT)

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
