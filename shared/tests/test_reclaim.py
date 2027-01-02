"""shared/workspace/reclaim.py 의 `sweep` — 남은 qg 담당자 워크트리와 qg 코드 사본을 가려 거둔다.

사용자 폴더를 지우는 코드라 조건마다 「그것 하나만 어긋난 것은 남는다」 를 명령줄 바깥에서 본다. sweep 은 레포 전체를
보므로 케이스마다 임시 레포를 새로 세운다(한 케이스의 워크트리를 다른 케이스가 지우지 않게). 가짜는 `hc` 와, 명령 하나만
실패하거나 늦는 `git` 이다.
진짜 레포에는 닿지 않는다 — HOME · 전역 git 설정 · PATH 가 임시 폴더의 것이고 `--repo` 를 늘 임시 레포로 준다.
"""
import json
import os
import select
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "plugins" / "spec-distill" / "scripts"
QG_SCRIPTS = ROOT / "plugins" / "quality-gates" / "scripts"
SAFE_PATH = "/usr/bin:/bin:/usr/sbin:/sbin"
# 가짜 hc — `ls` 마다 $FAKE_HC_LS 를 낸다. n 번째로 불릴 때 `$FAKE_HC_LS.<n>` 스크립트가 있으면 먼저 돌린다 —
# 정리가 도는 사이에 다른 쪽이 한 일을 만든다(첫 번째는 처음 판정, 두 번째는 지우기 직전의 판정에서 불린다).
FAKE_HC = """#!/bin/bash
[ "$1" = ls ] || exit 64
echo x >> "$FAKE_HC_LS.calls"
step="$FAKE_HC_LS.$(wc -l < "$FAKE_HC_LS.calls" | tr -d ' ')"
[ ! -f "$step" ] || bash "$step" || exit 1
cat "$FAKE_HC_LS"
"""


class Rig:
    """임시 폴더 안의 레포 하나(`<임시>/가 나/repo`)와 가짜 hc."""

    def __init__(self, case, ignore=".claude/\n.superpowers/\n"):
        self.t = Path(tempfile.mkdtemp(prefix="reclaim-test-")).resolve()
        case.addCleanup(shutil.rmtree, str(self.t), True)
        self.case = case
        self.repo = self.t / "가 나" / "repo"
        self.repo.mkdir(parents=True)
        (self.t / "home").mkdir()
        (self.t / "bin").mkdir()
        hc = self.t / "bin" / "hc"
        hc.write_text(FAKE_HC, encoding="utf-8")
        hc.chmod(0o755)
        self.hc_ls = self.t / "hc-ls.json"
        self.terminals([])
        self.env = {
            "HOME": str(self.t / "home"),
            "GIT_CONFIG_GLOBAL": str(self.t / "gitconfig"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CEILING_DIRECTORIES": str(self.t),
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
            "PATH": "%s:%s" % (self.t / "bin", SAFE_PATH),
            "FAKE_HC_LS": str(self.hc_ls),
            "LC_ALL": "en_US.UTF-8",
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        done = subprocess.Popen(["/usr/bin/true"])
        done.wait()
        self.dead = done.pid                     # 실제로 띄웠다 끝낸 프로세스의 번호
        self.git("init", "-q", "-b", "main")
        self.git("config", "maintenance.auto", "false")   # 커밋 뒤의 자동 묶기를 끈다 — 낱개 객체 파일을 치우는 테스트가 있다(#529)
        self.git("config", "gc.auto", "0")
        (self.repo / ".gitignore").write_text(ignore, encoding="utf-8")
        (self.repo / "a.txt").write_text("a\n", encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "init")

    def run(self, cmd, cwd=None, env=None):
        return subprocess.run([str(c) for c in cmd], cwd=str(cwd or self.repo), env=dict(self.env, **(env or {})),
                              capture_output=True, encoding="utf-8", timeout=90)

    def git(self, *args, cwd=None):
        p = self.run(["git", *args], cwd=cwd)
        self.case.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout.strip()

    def terminals(self, items):
        self.hc_ls.write_text(json.dumps({"terminals": items}), encoding="utf-8")

    def meanwhile(self, script, nth=1):
        """nth 번째로 지울 워크트리의 지우기 직전 판정이 도는 사이에 script 가 돈다."""
        Path("%s.%d" % (self.hc_ls, nth + 1)).write_text(script, encoding="utf-8")

    def live(self, cmd=("/bin/sleep", "120"), cwd=None):
        """산 프로세스 하나 — 케이스가 끝나면 죽인다."""
        p = subprocess.Popen(list(cmd), cwd=str(cwd or self.t))
        self.case.addCleanup(p.wait)
        self.case.addCleanup(p.kill)
        return p.pid

    def claude(self, cwd):
        """작업 폴더가 cwd 인, 이름이 claude 인 프로세스."""
        link = self.t / "claude"
        link.symlink_to("/bin/sleep")
        return self.live((str(link), "120"), cwd)

    def own(self, wt, purpose="qg 리뷰", pid=None, tmp=None):
        p = self.run([sys.executable, SCRIPTS / "workspace.py", "own", "--worktree", wt, "--purpose", purpose,
                      "--pid", "" if pid is None else pid, "--tmp", tmp or ""])
        self.case.assertEqual(p.returncode, 0, p.stderr)
        composed = unicodedata.normalize("NFC", str(tmp or ""))
        if composed != str(tmp or ""):   # git 은 받은 인자의 한글을 합쳐 적는다 — 풀어쓴 표기는 파일에 바로 적는다
            conf = self.repo / ".git" / "config"
            text = conf.read_text(encoding="utf-8")
            self.case.assertIn(composed, text)
            conf.write_text(text.replace(composed, str(tmp)), encoding="utf-8")

    def tmp_dir(self, name, roadmap="rm", repo=None):
        """담당자의 임시 폴더 — 지휘 장부의 명령이 만든 자리에 파일 하나를 둔다."""
        p = self.run([sys.executable, SCRIPTS / "conductor_ledger.py", "resource-dir", "--kind", "tmp", "--name", name,
                      "--roadmap", "docs/%s/roadmap.md" % roadmap], cwd=repo)
        self.case.assertEqual(p.returncode, 0, p.stderr)
        folder = Path(p.stdout.splitlines()[-1])
        (folder / "x.txt").write_text("x", encoding="utf-8")
        return folder

    def without(self, name, tmp, what):
        """다른 쪽이 먼저 거둔 것을 만드는 셸 글 — what 은 `folder`(짝) · `record`(기록) · `both`."""
        folder = "rm -r '%s'" % tmp
        record = "git config --file '%s/.git/config' --remove-section devbrew.worktree.%s" % (self.repo, name)
        return {"folder": folder, "record": record, "both": folder + " && " + record}[what]

    def session_in(self, folder):
        """folder 안에서 세션이 열린 것을 만드는 셸 글."""
        text = json.dumps({"terminals": [{"address": "t9", "cwd": str(folder), "state": "live"}]})
        return "printf '%%s' '%s' > '%s'" % (text.replace("%", "%%"), self.hc_ls)

    def take_away(self, wt, record=True):
        """다른 쪽이 wt 를 거둔 것을 만드는 셸 글 — record 가 거짓이면 주인 기록은 아직 있다."""
        gone = "git -C '%s' worktree remove '%s'" % (self.repo, wt)
        return gone + (" && " + self.without(wt.name, None, "record") if record else "")

    def forgotten(self, num, **kw):
        """기록만 남은 담당자 — 워크트리는 Claude Code 가 먼저 지웠다."""
        wt = self.agent(num, **kw)
        self.git("worktree", "remove", wt)
        return wt.name

    def worktree(self, path, *args):
        self.git("worktree", "add", "-q", path, *args)
        return path

    def respelled(self, path, how):
        """같은 폴더를 가리키는 다른 표기 — how 는 `case`(대소문자) · `nfd`(한글 풀어쓰기). 이 디스크가 둘을 다른
        폴더로 보면 케이스를 건너뛴다."""
        def other(p):
            if how == "nfd":
                return Path(unicodedata.normalize("NFD", str(p)))
            return Path(str(p).replace("/가 나/repo", "/가 나/REPO"))
        self.case.assertNotEqual(str(other(self.repo)), str(self.repo))
        if not other(self.repo).exists():
            self.case.skipTest("이 디스크는 표기가 다르면 다른 폴더다: %s" % how)
        return other(path)

    def registered(self):
        """등록된 워크트리의 경로들."""
        out = self.git("worktree", "list", "--porcelain")
        return [l[len("worktree "):] for l in out.splitlines() if l.startswith("worktree ")]

    def python(self, code, env=None):
        """reclaim 을 읽은 새 파이썬에서 code 를 돌린다 — 명령줄에 없는 시간 제한을 줄 때 쓴다. (줄들, 걸린 초)."""
        start = time.monotonic()
        p = self.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import reclaim\n" + code,
                      SCRIPTS, self.repo], env=env)
        self.case.assertEqual((p.returncode, p.stderr), (0, ""))
        return p.stdout.splitlines(), time.monotonic() - start

    def agent(self, num, purpose="qg 리뷰", pid="죽은 번호", repo=None, outer=None, tmp=None):
        """끝난 qg 담당자의 워크트리. purpose 가 None 이면 주인 기록이 없고, pid 가 None 이면 pid 칸이 없다.
        repo 는 레포를 가리키는 다른 표기, outer 는 품을 워크트리."""
        repo = outer or repo or self.repo
        wt = repo / ".claude" / "worktrees" / ("agent-" + num)
        self.worktree(wt, "-b", "worktree-agent-" + num)
        if purpose is not None:
            # 주인을 적는 쪽은 디스크의 표기를 쓴다 — 다른 표기의 경로는 workspace.py own 이 받지 않는다
            self.own((outer or self.repo) / wt.relative_to(repo), purpose, self.dead if pid == "죽은 번호" else pid, tmp)
        return wt

    def copy(self, outer, name, rev="main", purpose="qg-base", pid="죽은 번호", home=".claude/worktrees"):
        """qg 가 outer 안에 만드는 코드 사본. purpose 가 None 이면 주인 기록이 없고, pid 가 None 이면 pid 칸이 없다."""
        wt = outer / home / name
        self.worktree(wt, "--detach", rev)
        if purpose is not None:
            self.own(wt, purpose, self.dead if pid == "죽은 번호" else pid)
        return wt

    def lock(self, wt, pid):
        """Claude Code 가 agent 워크트리에 거는 꼴의 잠금."""
        reason = "claude agent %s (pid %d start Thu Dec 24 10:00:00 2026)" % (wt.name, pid)
        self.git("worktree", "lock", "--reason", reason, wt)

    def commit(self, wt, name="new.txt"):
        (wt / name).write_text(name, encoding="utf-8")
        self.git("add", name, cwd=wt)
        self.git("commit", "-q", "-m", name, cwd=wt)
        return self.git("rev-parse", "HEAD", cwd=wt)

    def commit_tree(self, tree, *parents, title="qg: sealed"):
        """qg 가 만드는 꼴의 커밋 — 어느 ref 도 얻지 않는다."""
        return self.git("commit-tree", tree, *[a for p in parents for a in ("-p", p)], "-m", title)

    def tree(self, rev):
        return self.git("rev-parse", rev + "^{tree}")

    def branch(self, name, **files):
        """main 에서 갈라진 브랜치 하나 — files 의 키가 파일 이름, 값이 내용이다."""
        wt = self.worktree(self.t / ("wt-" + name), "-b", name, "main")
        for key, text in files.items():
            (wt / (key + ".txt")).write_text(text, encoding="utf-8")
        self.git("add", "-A", cwd=wt)
        self.git("commit", "-q", "-m", name, cwd=wt)
        return self.git("rev-parse", "HEAD", cwd=wt)

    def combined(self, *tips):
        """qg 의 합치는 스크립트가 브랜치들을 합쳐 낸 커밋."""
        p = self.run(["bash", QG_SCRIPTS / "combine-tips.sh", *tips])
        out = dict(line.split(": ", 1) for line in p.stdout.splitlines())
        self.case.assertEqual((p.returncode, out["status"]), (0, "ok"), p.stderr)
        return out["intermediates"].split(",")[-1]

    def result(self, wt, session="s1", **files):
        """qg 결과 폴더 — files 의 키는 `result_md` · `findings` · `differential`."""
        names = {"result_md": "result.md", "findings": "findings-pre-merge.yaml", "differential": "differential.yaml"}
        folder = wt / ".claude" / "quality-gates" / session
        folder.mkdir(parents=True)
        for key, text in files.items():
            (folder / names[key]).write_text(text, encoding="utf-8")
        return folder

    def sweep(self, *args, env=None, cwd=None):
        p = self.run([sys.executable, SCRIPTS / "reclaim.py", "sweep", "--repo", self.repo, *args], cwd=cwd, env=env)
        self.case.assertEqual(p.stderr, "")
        return p.returncode, p.stdout.splitlines()

    def snapshot(self):
        """레포 폴더의 모든 파일 — 경로 · 크기 · 고친 시각."""
        out = {}
        for folder, dirs, files in os.walk(str(self.repo)):
            for name in dirs + files:
                st = os.lstat(os.path.join(folder, name))
                out[os.path.join(folder, name)] = (st.st_size, st.st_mtime_ns)
        return out

    def owner_keys(self, name):
        p = self.run(["git", "config", "--local", "--name-only", "--get-regexp", r"^devbrew\.worktree\.%s\." % name])
        return p.stdout.splitlines()

    def branches(self):
        return self.git("for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines()


class SweepCase(unittest.TestCase):
    def setUp(self):
        self.rig = Rig(self)

    def removed(self, wt, **kw):
        rc, out = self.rig.sweep(**kw)
        self.assertEqual(rc, 0)
        self.assertIn("지움 — %s" % wt, out)
        self.assertFalse(wt.exists())
        return out

    def kept(self, wt, *words, **kw):
        """wt 가 남고, 그 경로의 「남김」 줄에 낱말이 있다."""
        rc, out = self.rig.sweep(**kw)
        self.assertEqual(rc, 0)
        self.assertTrue(wt.exists(), out)
        lines = [l for l in out if l.startswith("남김") and str(wt) in l.rpartition(": ")[2].split(", ")]
        self.assertEqual(len(lines), 1, out)
        for word in words:
            self.assertIn(word, lines[0])
        return lines[0]


class RemovedTests(SweepCase):
    def test_finished_qg_worktree_is_removed(self):
        rig = self.rig
        wt = rig.agent("a1")
        rc, out = rig.sweep()
        self.assertEqual(rc, 0)
        self.assertIn("지움 — %s" % wt, out)
        self.assertFalse(wt.exists())
        self.assertEqual(rig.owner_keys("agent-a1"), [])
        self.assertIn("worktree-agent-a1", rig.branches())

    def test_removed_with_lock_of_dead_agent(self):
        wt = self.rig.agent("a1")
        self.rig.lock(wt, self.rig.dead)
        self.removed(wt)

    def test_removed_when_registered_under_another_spelling(self):
        wt = self.rig.agent("a1", repo=self.rig.respelled(self.rig.repo, "case"))
        self.assertIn(str(wt), self.rig.registered())
        self.removed(wt)

    def test_removed_when_registration_is_respelled_meanwhile(self):
        wt = self.rig.agent("a1")
        gitdir = self.rig.repo / ".git" / "worktrees" / "agent-a1" / "gitdir"
        Path(str(self.rig.hc_ls) + ".1").write_text(
            "echo '%s/.git' > '%s'" % (self.rig.respelled(wt, "case"), gitdir), encoding="utf-8")
        self.removed(wt)

    def test_removed_despite_session_whose_folder_is_gone(self):
        self.rig.terminals([{"address": "t9", "cwd": str(self.rig.t / "사라진 폴더"), "state": "live"}])
        self.removed(self.rig.agent("a1"))

    def test_removed_when_hc_is_absent(self):
        self.removed(self.rig.agent("a1"), env={"PATH": SAFE_PATH})

    def test_removed_when_commit_is_on_another_branch(self):
        for num, ref in (("a1", "refs/heads/feature/x"), ("a2", "refs/remotes/origin/feature/x")):
            with self.subTest(ref=ref):
                wt = self.rig.agent(num)
                self.rig.git("update-ref", ref, self.rig.commit(wt, num))
                self.removed(wt)

    def test_removed_when_detached(self):
        wt = self.rig.agent("a1")
        self.rig.git("checkout", "-q", "--detach", cwd=wt)
        self.removed(wt)

    def test_removed_with_result_skeleton(self):
        wt = self.rig.agent("a1")
        self.rig.result(wt, result_md="# 결과\n\n판정은 ## 판정 절에 적힌다\n")
        self.removed(wt)

    def test_removed_when_archived(self):
        wt = self.rig.agent("a1")
        folder = self.rig.result(wt, result_md="## 판정\n", findings="x", differential="x")
        (folder / "archived").write_text("", encoding="utf-8")
        self.removed(wt)


class KeptTests(SweepCase):
    """조건 하나만 어긋난 짝."""

    @staticmethod
    def release(fifo):
        """FIFO 를 열다 멈춘 프로세스가 남아 있으면 놓아준다."""
        try:
            os.close(os.open(fifo, os.O_WRONLY | os.O_NONBLOCK))
        except OSError:
            pass   # 읽으려는 쪽이 없다

    def test_kept_without_owner_record(self):
        self.kept(self.rig.agent("a1", purpose=None), "주인 기록이 없다")

    def test_kept_with_stale_record(self):
        wt = self.rig.agent("a1")
        early = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3600))
        self.rig.git("config", "devbrew.worktree.agent-a1.created", early)
        self.kept(wt, "오래됐다")

    def test_kept_when_record_age_is_unknown(self):
        wt = self.rig.agent("a1")
        self.rig.git("config", "devbrew.worktree.agent-a1.created", "어제")
        self.kept(wt, "확인하지 못했다")

    def test_kept_other_work(self):
        self.kept(self.rig.agent("a1", purpose="구현"), "qg 담당자의 것이 아니다")

    def test_kept_other_work_says_its_creator_is_alive(self):
        # 이 줄을 보고 사용자가 손으로 지울 것을 고른다 — 산 세션의 자리인 것이 보여야 한다
        rig = self.rig
        by_pid, by_lock = rig.agent("a1", purpose="계획", pid=rig.live()), rig.agent("a2", purpose="계획")
        rig.lock(by_lock, rig.live())
        for wt in (by_pid, by_lock):
            with self.subTest(wt.name):
                self.kept(wt, "qg 담당자의 것이 아니다(목적: 계획) · pid ")

    def test_kept_other_work_of_ended_creator_says_only_its_purpose(self):
        wt = self.rig.agent("a1", purpose="계획")
        self.rig.lock(wt, self.rig.dead)
        self.assertEqual(self.kept(wt), "남김 — qg 담당자의 것이 아니다(목적: 계획): %s" % wt)

    def test_kept_empty_purpose(self):
        self.kept(self.rig.agent("a1", purpose=""), "qg 담당자의 것이 아니다")

    def test_kept_live_creator(self):
        self.kept(self.rig.agent("a1", pid=self.rig.live()), "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_kept_unknown_creator(self):
        self.kept(self.rig.agent("a1", pid=None), "끝났는지 모른다")

    def test_kept_live_lock_beats_dead_pid(self):
        wt = self.rig.agent("a1")
        self.rig.lock(wt, self.rig.live())
        self.kept(wt, "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_kept_live_pid_beats_dead_lock(self):
        wt = self.rig.agent("a1", pid=self.rig.live())
        self.rig.lock(wt, self.rig.dead)
        self.kept(wt, "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_kept_foreign_lock(self):
        wt = self.rig.agent("a1")
        self.rig.git("worktree", "lock", "--reason", "손으로", wt)
        self.kept(wt, "Claude agent 잠금이 아니다")

    def test_kept_visible_session(self):
        wt = self.rig.agent("a1")
        (wt / "sub").mkdir()
        self.rig.terminals([{"address": "t9", "cwd": str(wt / "sub"), "state": "live"}])
        self.kept(wt, "안에서 도는 세션")

    def test_kept_visible_claude_process(self):
        wt = self.rig.agent("a1")
        self.rig.claude(wt)
        self.kept(wt, "안에서 도는 세션")

    def test_kept_when_hc_unreadable(self):
        self.kept(self.rig.agent("a1"), "확인하지 못했다", env={"FAKE_HC_LS": str(self.rig.t / "없는 파일")})

    def test_kept_when_process_folder_is_escaped(self):
        # 로캘이 C 면 lsof 가 한글 경로를 \\xNN 으로 낸다 — 다른 자리로 읽으면 안에서 도는 세션을 놓친다
        wt = self.rig.agent("a1")
        self.rig.claude(wt)
        self.kept(wt, "확인하지 못했다", env={"LC_ALL": "C"})

    def test_kept_when_sweep_stands_inside(self):
        wt = self.rig.agent("a1")
        self.kept(wt, "안에서 도는 세션", cwd=wt)

    def test_kept_uncommitted(self):
        wt = self.rig.agent("a1")
        (wt / "a.txt").write_text("고친 것\n", encoding="utf-8")
        self.kept(wt, "커밋하지 않은 변경")

    def test_kept_untracked(self):
        wt = self.rig.agent("a1")
        (wt / "새 폴더").mkdir()
        (wt / "새 폴더" / "b.txt").write_text("b", encoding="utf-8")
        self.kept(wt, "커밋하지 않은 변경")

    def test_kept_untracked_when_git_hides_untracked(self):
        wt = self.rig.agent("a1")
        (wt / "b.txt").write_text("b", encoding="utf-8")
        self.rig.git("config", "status.showUntrackedFiles", "no")
        self.kept(wt, "커밋하지 않은 변경")

    def test_kept_keep_file_even_if_ignored(self):
        rig = Rig(self, ignore=".claude/\ndevbrew-keep.txt\n")
        self.rig = rig
        wt = rig.agent("a1")
        (wt / "devbrew-keep.txt").write_text("질문을 남겼다\n", encoding="utf-8")
        self.assertEqual(rig.git("status", "--porcelain", cwd=wt), "")
        self.kept(wt, "devbrew-keep.txt")

    def test_kept_commit_only_here(self):
        wt = self.rig.agent("a1")
        self.rig.commit(wt)
        self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_kept_commit_only_in_tag(self):
        wt = self.rig.agent("a1")
        self.rig.git("tag", "keep", self.rig.commit(wt))
        self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_kept_commit_only_in_other_head(self):
        wt = self.rig.agent("a1")
        self.rig.worktree(self.rig.t / "other", "--detach", self.rig.commit(wt))
        self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_kept_commit_only_in_own_remote_branch(self):
        for num, remote in (("a1", "origin"), ("a2", "team/fork")):
            with self.subTest(remote=remote):
                wt = self.rig.agent(num)
                self.rig.git("update-ref", "refs/remotes/%s/worktree-agent-%s" % (remote, num),
                             self.rig.commit(wt, num))
                self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_kept_commit_only_in_own_branch_under_another_name(self):
        wt = self.rig.agent("a1")
        self.rig.git("update-ref", "refs/remotes/origin/worktree-agent-a1", self.rig.commit(wt))
        self.rig.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/worktree-agent-a1")
        self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_kept_on_other_branch(self):
        wt = self.rig.agent("a1")
        self.rig.git("checkout", "-q", "-b", "feature/x", cwd=wt)
        self.kept(wt, "다른 일의 브랜치")

    def test_kept_on_branch_named_detached(self):
        wt = self.rig.agent("a1")
        self.rig.git("checkout", "-q", "-b", "detached", cwd=wt)
        self.kept(wt, "다른 일의 브랜치")

    def test_kept_sdd_workspace(self):
        wt = self.rig.agent("a1")
        (wt / ".superpowers" / "sdd").mkdir(parents=True)
        (wt / ".superpowers" / "sdd" / "progress.md").write_text("x", encoding="utf-8")
        self.kept(wt, "실행 방식 작업 폴더")

    def test_removed_when_the_sdd_workspace_has_only_its_ignore_file(self):
        """superpowers 의 sdd-workspace 가 만들고 치우지 않는 `*` 한 줄짜리 `.gitignore` 는 실행 기록이 아니다."""
        wt = self.rig.agent("a1")
        (wt / ".superpowers" / "sdd").mkdir(parents=True)
        (wt / ".superpowers" / "sdd" / ".gitignore").write_text("*\n", encoding="utf-8")
        self.removed(wt)

    def test_kept_when_the_sdd_ignore_file_is_not_the_generated_one(self):
        wt = self.rig.agent("a1")
        (wt / ".superpowers" / "sdd").mkdir(parents=True)
        (wt / ".superpowers" / "sdd" / ".gitignore").write_text("*\n# 남긴 글\n", encoding="utf-8")
        self.kept(wt, "실행 방식 작업 폴더")

    def test_kept_verdict(self):
        wt = self.rig.agent("a1")
        self.rig.result(wt, result_md="# 결과\n\n## 판정\n\nverdict: x\n")
        self.kept(wt, "거두지 않은 qg 결과")

    def test_kept_findings_only(self):
        wt = self.rig.agent("a1")
        self.rig.result(wt, findings="findings: []\n")
        self.kept(wt, "거두지 않은 qg 결과")

    def test_kept_differential_only(self):
        wt = self.rig.agent("a1")
        self.rig.result(wt, differential="x: 1\n")
        self.kept(wt, "거두지 않은 qg 결과")

    def test_kept_when_one_of_two_sessions_is_not_archived(self):
        wt = self.rig.agent("a1")
        done = self.rig.result(wt, "s1", findings="x")
        (done / "archived").write_text("", encoding="utf-8")
        self.rig.result(wt, "s2", findings="x")
        self.kept(wt, "거두지 않은 qg 결과")

    def test_kept_archived_older_than_result(self):
        wt = self.rig.agent("a1")
        folder = self.rig.result(wt, result_md="## 판정\n", findings="x", differential="x")
        (folder / "archived").write_text("", encoding="utf-8")
        early = (folder / "findings-pre-merge.yaml").stat().st_mtime - 60
        os.utime(str(folder / "archived"), (early, early))
        self.kept(wt, "거두지 않은 qg 결과")

    def test_kept_when_result_folder_is_unreadable(self):
        wt = self.rig.agent("a1")
        folder = self.rig.result(wt, findings="x")
        folder.chmod(0)
        self.addCleanup(folder.chmod, 0o755)
        self.kept(wt, "확인하지 못했다")

    def test_kept_with_nested_worktree(self):
        wt = self.rig.agent("a1")
        inner = self.rig.worktree(wt / ".claude" / "worktrees" / "qg-base-x1", "--detach")
        self.assertIn("— 안쪽 워크트리", self.kept(wt))
        self.assertTrue(inner.exists())

    def test_kept_with_nested_worktree_spelled_differently(self):
        for num, how in (("a1", "case"), ("a2", "nfd")):
            with self.subTest(how=how):
                wt = self.rig.agent(num)
                inner = wt / ".claude" / "worktrees" / "my-topic"
                self.rig.worktree(self.rig.respelled(inner, how), "-b", "topic-" + num)
                (inner / "unsaved.txt").write_text("아직", encoding="utf-8")
                self.assertIn("— 안쪽 워크트리", self.kept(wt))
                self.assertTrue((inner / "unsaved.txt").exists())

    def test_kept_with_nested_worktree_whose_folder_is_gone(self):
        wt = self.rig.agent("a1")
        inner = self.rig.worktree(wt / ".claude" / "worktrees" / "qg-base-x1", "--detach")
        shutil.rmtree(str(inner))
        self.assertIn("— 안쪽 워크트리", self.kept(wt, "폴더가 없"))

    def test_kept_visible_session_spelled_differently(self):
        wt = self.rig.agent("a1")
        for how in ("case", "nfd"):
            with self.subTest(how=how):
                self.rig.terminals([{"address": "t9", "cwd": str(self.rig.respelled(wt, how)), "state": "live"}])
                self.kept(wt, "안에서 도는 세션")

    def test_kept_visible_session_in_deleted_subfolder(self):
        wt = self.rig.agent("a1")
        self.rig.terminals([{"address": "t9", "cwd": str(wt / "지운 폴더" / "더"), "state": "live"}])
        self.kept(wt, "안에서 도는 세션")

    def test_kept_when_session_folder_cannot_be_read(self):
        wt = self.rig.agent("a1")
        shut = self.rig.t / "shut"
        (shut / "in").mkdir(parents=True)
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o755)
        self.rig.terminals([{"address": "t9", "cwd": str(shut / "in"), "state": "live"}])
        self.kept(wt, "보이는 세션을 확인하지 못했다")

    def test_kept_when_same_folder_is_registered_twice(self):
        # 폴더를 지우고 다른 표기로 다시 만들면 옛 등록이 남아 두 등록이 한 폴더를 가리킨다
        wt = self.rig.agent("a1")
        twin = self.rig.repo / ".git" / "worktrees" / "twin"
        shutil.copytree(str(self.rig.repo / ".git" / "worktrees" / "agent-a1"), str(twin))
        (twin / "gitdir").write_text("%s/.git\n" % self.rig.respelled(wt, "case"), encoding="utf-8")
        rc, out = self.rig.sweep()
        self.assertTrue(wt.exists(), out)
        self.assertIn("두 번 등록", "\n".join(out))

    def test_kept_when_git_does_not_answer_in_time(self):
        # 쓰는 쪽이 없는 FIFO 를 .gitignore 로 여는 git status 는 끝나지 않는다
        wt = self.rig.agent("a1")
        (wt / "sub").mkdir()
        fifo = str(wt / "sub" / ".gitignore")
        os.mkfifo(fifo)
        self.addCleanup(self.release, fifo)
        out, took = self.rig.python("print(*reclaim.sweep(sys.argv[2], budget_s=3), sep='\\n')")
        self.assertTrue(wt.exists())
        self.assertIn("커밋하지 않은 변경을 확인하지 못했다", out[0])
        self.assertLess(took, 12)

    def test_kept_when_hc_does_not_answer_in_time(self):
        wt = self.rig.agent("a1")
        Path(str(self.rig.hc_ls) + ".1").write_text("exec sleep 40", encoding="utf-8")
        out, took = self.rig.python("reclaim.workspace.RUN_TIMEOUT_S = 1.0\n"
                                    "print(*reclaim.sweep(sys.argv[2]), sep='\\n')")
        self.assertTrue(wt.exists())
        self.assertIn("보이는 세션을 확인하지 못했다", out[0])
        self.assertLess(took, 12)

    def test_kept_when_removal_does_not_finish_in_time(self):
        # 지우는 git 은 레포의 fsmonitor 명령을 부르고, 거두기가 읽는 git 은 부르지 않는다 — 지우기만 느려진다
        wt = self.rig.agent("a1")
        self.rig.lock(wt, self.rig.dead)
        slow = self.rig.t / "slow"
        slow.write_text("#!/bin/bash\nexec sleep 15\n", encoding="utf-8")
        slow.chmod(0o755)
        self.rig.git("config", "core.fsmonitor", str(slow))
        out, took = self.rig.python("reclaim.REMOVE_S = 1.0\nprint(*reclaim.sweep(sys.argv[2]), sep='\\n')")
        self.assertLess(took, 12)
        self.assertEqual(len(out), 1, out)
        for word in ("끝나지 않았다", "등록과 폴더가 남아 있다", "잠금"):
            self.assertIn(word, out[0])
        self.assertIn(str(wt), self.rig.registered())
        self.assertNotEqual(self.rig.owner_keys("agent-a1"), [])

    def test_kept_when_folder_is_gone(self):
        wt = self.rig.agent("a1")
        shutil.rmtree(str(wt))
        rc, out = self.rig.sweep()
        self.assertEqual((rc, len(out)), (0, 1), out)
        self.assertTrue(out[0].startswith("남김 — 폴더가 없") and out[0].endswith(str(wt)), out)
        self.assertIn(str(wt), self.rig.git("worktree", "list", "--porcelain"))

    def test_kept_when_changed_just_before_removal(self):
        wt = self.rig.agent("a1")
        self.rig.meanwhile("echo b > '%s/b.txt'" % wt)
        self.kept(wt, "커밋하지 않은 변경")

    def test_kept_when_locked_again_just_before_removal(self):
        wt = self.rig.agent("a1")
        self.rig.lock(wt, self.rig.dead)
        lock = self.rig.repo / ".git" / "worktrees" / "agent-a1" / "locked"
        self.rig.meanwhile("printf 'claude agent x (pid %d start now)' > '%s'" % (self.rig.live(), lock))
        self.kept(wt, "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_kept_when_git_cannot_remove(self):
        wt = self.rig.agent("a1")
        stuck = wt / ".claude" / "stuck"
        stuck.mkdir(parents=True)
        (stuck / "x").write_text("x", encoding="utf-8")
        stuck.chmod(0o555)
        self.addCleanup(stuck.chmod, 0o755)
        line = self.kept(wt, "등록은 없어지고 폴더만 남았다")
        self.assertNotIn("잠금", line)
        self.assertNotIn(str(wt), self.rig.registered())
        self.assertTrue((stuck / "x").exists())
        self.assertNotEqual(self.rig.owner_keys("agent-a1"), [])   # 다음에 이 폴더를 찾을 실마리다


class CopyRemovedTests(SweepCase):
    def setUp(self):
        super().setUp()
        self.outer = self.rig.worktree(self.rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "feature/my-topic")

    def test_copy_removed_from_another_worktree(self):
        rig = self.rig
        copies = [rig.copy(self.outer, "qg-base-x1"), rig.copy(self.outer, "qg-head-x1", purpose="qg-head"),
                  rig.copy(rig.repo, "qg-base-x2")]
        elsewhere = rig.worktree(rig.t / "elsewhere", "-b", "elsewhere")
        rc, out = rig.sweep("--repo", elsewhere)
        self.assertEqual((rc, sorted(out)), (0, sorted("지움 — %s" % c for c in copies)))
        for wt in copies:
            self.assertFalse(wt.exists())
            self.assertEqual(rig.owner_keys(wt.name), [])
        self.assertTrue(self.outer.exists())

    def test_sealed_copy_with_same_tree_is_removed(self):
        rig = self.rig
        self.removed(rig.copy(self.outer, "qg-head-x1", rig.commit_tree(rig.tree("main"), "main"), "qg-head"))

    def test_combined_copy_is_removed(self):
        # 브랜치 셋을 두 걸음으로 합친 커밋 위에 다시 봉인한 것
        rig = self.rig
        tips = [rig.branch(name, **{name: name}) for name in ("b1", "b2", "b3")]
        merged = rig.combined(*tips)
        self.assertEqual(rig.git("log", "-1", "--format=%s", merged), "qg: combine step 2")
        self.removed(rig.copy(self.outer, "qg-head-x1", rig.commit_tree(rig.tree(merged), merged), "qg-head"))

    def test_copies_inside_a_copy_are_removed_with_it(self):
        wt = self.rig.copy(self.outer, "qg-head-x1", purpose="qg-head")
        inner = self.rig.copy(wt, "qg-base-x2")
        self.assertEqual(self.rig.sweep("--dry-run"), (0, ["지울 것 — %s" % inner, "지울 것 — %s" % wt]))
        self.assertTrue(inner.exists())
        self.assertEqual(self.rig.sweep(), (0, ["지움 — %s" % inner, "지움 — %s" % wt]))

    def test_copies_made_by_qg_itself(self):
        # qg-worktree.sh 가 적는 이름 · 기록 · 봉인을 그대로 읽는지 — 만든 세션은 끝났다
        rig = self.rig
        def make(*args):
            p = rig.run(["bash", QG_SCRIPTS / "qg-worktree.sh", *args], cwd=self.outer,
                        env={"CLAUDE_PID": str(rig.dead), "CLAUDE_CODE_SESSION_ID": "s"})
            self.assertEqual((p.returncode, p.stderr), (0, ""))
            return Path(p.stdout.strip())
        def seal():
            return rig.run(["bash", QG_SCRIPTS / "seal-worktree.sh", "seal", "s"], cwd=self.outer).stdout.strip()
        clean = [make("create-baseline", "main", "aaaaaaaa"), make("create-head", seal(), "aaaaaaaa")]
        (self.outer / "unsaved.txt").write_text("아직", encoding="utf-8")
        dirty = make("create-head", seal(), "bbbbbbbb")
        rc, out = rig.sweep()
        self.assertEqual(sorted(out[:2]), ["지움 — %s" % wt for wt in clean])
        self.assertEqual(len(out), 3, out)
        self.assertIn("다른 브랜치에 없는 커밋", out[2])
        self.assertTrue((dirty / "unsaved.txt").exists())


class CopyKeptTests(SweepCase):
    """조건 하나만 어긋난 qg 사본."""

    def setUp(self):
        super().setUp()
        self.outer = self.rig.worktree(self.rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "feature/my-topic")

    def test_copy_kept_without_record(self):
        self.kept(self.rig.copy(self.outer, "qg-base-x1", purpose=None), "주인 기록이 없다")

    def test_copy_kept_stale_record(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        early = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3600))
        self.rig.git("config", "devbrew.worktree.qg-base-x1.created", early)
        self.kept(wt, "오래됐다")

    def test_copy_kept_wrong_purpose(self):
        for name, purpose in (("qg-base-x1", "qg 리뷰"), ("qg-base-x2", "")):
            with self.subTest(purpose=purpose):
                self.kept(self.rig.copy(self.outer, name, purpose=purpose), "qg 사본이 아니다")

    def test_copy_kept_wrong_purpose_says_its_creator_is_alive(self):
        wt = self.rig.copy(self.outer, "qg-base-x1", purpose="구현", pid=self.rig.live())
        self.kept(wt, "qg 사본이 아니다(목적: 구현) · pid ")

    def test_copy_kept_wrong_purpose_of_ended_creator_says_only_its_purpose(self):
        wt = self.rig.copy(self.outer, "qg-base-x1", purpose="구현")
        self.assertEqual(self.kept(wt), "남김 — qg 사본이 아니다(목적: 구현): %s" % wt)

    def test_copy_kept_live_creator(self):
        self.kept(self.rig.copy(self.outer, "qg-base-x1", pid=self.rig.live()), "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_copy_kept_unknown_creator(self):
        self.kept(self.rig.copy(self.outer, "qg-base-x1", pid=None), "끝났는지 모른다")

    def test_copy_kept_foreign_lock(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.git("worktree", "lock", "--reason", "손으로", wt)
        self.kept(wt, "Claude agent 잠금이 아니다")

    def test_copy_kept_live_lock_beats_dead_pid(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.lock(wt, self.rig.live())
        self.kept(wt, "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_copy_kept_on_branch(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.git("checkout", "-q", "-b", "qg-base-x1", cwd=wt)
        self.kept(wt, "브랜치 qg-base-x1 를 쥐고 있다")

    def test_copy_kept_visible_session(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.terminals([{"address": "t9", "cwd": str(self.rig.respelled(wt, "case")), "state": "live"}])
        self.kept(wt, "안에서 도는 세션")

    def test_copy_kept_untracked(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        (wt / "새 파일.txt").write_text("b", encoding="utf-8")
        self.kept(wt, "커밋하지 않은 변경")

    def test_copy_kept_keep_file(self):
        rig = self.rig = Rig(self, ignore=".claude/\ndevbrew-keep.txt\n")
        wt = rig.copy(rig.repo, "qg-base-x1")
        (wt / "devbrew-keep.txt").write_text("질문을 남겼다\n", encoding="utf-8")
        self.kept(wt, "devbrew-keep.txt")

    def test_copy_kept_when_link(self):
        # 등록된 자리에는 링크가 있고, 그것이 가리키는 폴더도 이름과 자리는 사본의 것이다
        wt = self.rig.copy(self.outer, "qg-base-x1")
        real = wt.with_name("qg-base-x2")
        wt.rename(real)
        wt.symlink_to(real)
        self.kept(real, "링크")
        self.assertTrue(wt.is_symlink())

    def test_copy_kept_commit_only_here(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.commit(wt)
        self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_sealed_copy_with_uncommitted_content_is_kept(self):
        # 지금 작업 트리를 qg 의 봉인 스크립트로 봉인한다 — 커밋하지 않은 파일이 그 커밋에만 있다
        rig = self.rig
        (self.outer / "unsaved.txt").write_text("아직", encoding="utf-8")
        p = rig.run(["bash", QG_SCRIPTS / "seal-worktree.sh", "seal", "s1"], cwd=self.outer)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(rig.git("log", "-1", "--format=%s", p.stdout.strip()), "qg: sealed")
        self.kept(rig.copy(self.outer, "qg-head-x1", p.stdout.strip(), "qg-head"), "다른 브랜치에 없는 커밋")

    def test_combined_title_with_other_content_is_kept(self):
        rig = self.rig
        b1, b2, b3 = [rig.branch(name, **{name: name}) for name in ("b1", "b2", "b3")]
        for name, tree in (("qg-head-x1", rig.tree(rig.combined(b1, b2, b3))), ("qg-head-x2", rig.tree(b1))):
            with self.subTest(name):
                oid = rig.commit_tree(tree, b1, b2, title="qg: combine step 1")
                self.kept(rig.copy(self.outer, name, oid, "qg-head"), "다른 브랜치에 없는 커밋")

    def test_combined_with_conflict_is_kept(self):
        # 충돌해도 git 은 첫 줄에 트리를 낸다 — 충돌 표시가 든 그 트리에 선 사본
        rig = self.rig
        b1, b2 = rig.branch("b1", a="1"), rig.branch("b2", a="2")
        p = rig.run(["git", "merge-tree", "--write-tree", b1, b2])
        self.assertEqual(p.returncode, 1)
        oid = rig.commit_tree(p.stdout.splitlines()[0], b1, b2, title="qg: combine step 1")
        self.kept(rig.copy(self.outer, "qg-head-x1", oid, "qg-head"), "다른 브랜치에 없는 커밋", "견주지 못했다(두 부모를 다시 합치면 충돌한다)")

    def test_unreadable_parent_is_not_called_a_conflict(self):   # git 은 읽지 못한 커밋에도 충돌과 같은 종료 코드 1 을 낸다
        out, _took = self.rig.python("try:\n    reclaim._merged_tree(reclaim.Scan(sys.argv[2]), ['main', '1' * 40])\n"
                                     "except reclaim.Fail as exc:\n    print(exc)")
        self.assertIn("git merge-tree: ", "\n".join(out))
        self.assertNotIn("충돌한다", "\n".join(out))

    def test_sealed_chain_longer_than_the_limit_is_kept(self):
        # 봉인 63개와 브랜치에 있는 부모 하나까지 64개를 본다. 하나 더 쌓은 것은 남긴다
        rig = self.rig
        oid = "main"
        for _ in range(63):
            oid = rig.commit_tree(rig.tree("main"), oid)
        short = rig.copy(self.outer, "qg-head-x1", oid, "qg-head")
        long = rig.copy(self.outer, "qg-head-x2", rig.commit_tree(rig.tree("main"), oid), "qg-head")
        out = self.removed(short)
        self.assertTrue(long.exists(), out)
        self.assertIn("견주지 못했다(커밋 64개까지만 본다)", "\n".join(out))

    def test_copy_whose_content_is_compared_and_differs_says_only_that(self):   # 견준 것과 견주지 못한 것은 다른 말이다
        rig = self.rig
        oid = rig.commit_tree(rig.tree(rig.branch("b1", b1="1")), "main")
        self.assertNotIn("견주지 못했다", self.kept(rig.copy(self.outer, "qg-head-x1", oid, "qg-head"), "다른 브랜치에 없는 커밋"))

    def test_combined_from_unreachable_parent_is_kept(self):
        # 다시 합친 결과와는 같지만 한쪽 부모가 어느 브랜치에도 없고 그 내용도 거기에만 있다
        rig = self.rig
        b1 = rig.branch("b1", b1="1")
        lost = rig.branch("b2", b2="2")
        rig.git("worktree", "remove", rig.t / "wt-b2")
        rig.git("branch", "-D", "b2")
        self.kept(rig.copy(self.outer, "qg-head-x1", rig.combined(b1, lost), "qg-head"), "다른 브랜치에 없는 커밋")

    def test_copy_kept_other_shapes(self):
        # 부모가 없는 것과 셋인 것 — 셋 모두와 트리가 같아도 견주지 않는다
        rig = self.rig
        tree = rig.tree("main")
        a, b = rig.commit_tree(tree, "main", title="a"), rig.commit_tree(tree, "main", title="b")
        for name, parents in (("qg-head-x1", ()), ("qg-head-x2", ("main", a, b))):
            with self.subTest(name):
                self.kept(rig.copy(self.outer, name, rig.commit_tree(tree, *parents), "qg-head"), "다른 브랜치에 없는 커밋")

    def test_sealed_copy_with_missing_parent_is_kept(self):
        rig = self.rig
        gone = rig.commit_tree(rig.tree("main"), "main", title="없어질 부모")
        wt = rig.copy(self.outer, "qg-head-x1", rig.commit_tree(rig.tree("main"), gone), "qg-head")
        (rig.repo / ".git" / "objects" / gone[:2] / gone[2:]).unlink()
        self.kept(wt, "커밋이 다른 브랜치에도 있는지 확인하지 못했다")

    def test_copy_kept_commit_only_on_branch_of_its_agent(self):
        # 사본을 품은 agent 워크트리의 자기 브랜치는 그 워크트리와 함께 없어질 수 있다
        rig = self.rig
        for num, how in (("a1", None), ("a2", "case")):
            with self.subTest(how=how):
                agent = rig.agent(num, pid=rig.live(), repo=rig.respelled(rig.repo, how) if how else None)
                wt = rig.copy(rig.repo / ".claude" / "worktrees" / agent.name, "qg-base-" + num, rig.commit(agent, num))
                self.kept(wt, "다른 브랜치에 없는 커밋")

    def test_copy_kept_when_folder_inside_cannot_be_read(self):
        # git status 는 열지 못한 폴더를 경고만 하고 0 으로 끝난다 — 그 안의 파일은 보지 못했다
        wt = self.rig.copy(self.outer, "qg-base-x1")
        shut = wt / "shut"
        shut.mkdir()
        (shut / "x.txt").write_text("x", encoding="utf-8")
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o755)
        self.kept(wt, "커밋하지 않은 변경을 확인하지 못했다")

    def test_copy_kept_with_kept_worktree_inside(self):
        # git 은 무시되는 폴더 안의 워크트리를 말없이 함께 지운다
        wt = self.rig.copy(self.outer, "qg-head-x1", purpose="qg-head")
        inner = self.rig.copy(wt, "qg-base-x2")
        (inner / "unsaved.txt").write_text("아직", encoding="utf-8")
        for args in ((), ("--dry-run",)):
            rc, out = self.rig.sweep(*args)
            self.assertTrue((inner / "unsaved.txt").exists())
            self.assertIn("남김 — 안쪽 워크트리 %s: 커밋하지 않은 변경 1개(unsaved.txt): %s" % (inner, wt), out)

    def test_copy_whose_place_cannot_be_read_is_reported(self):
        shut = self.rig.t / "shut"
        wt = self.rig.copy(shut, "qg-base-x1", home="in")
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o755)
        rc, out = self.rig.sweep()
        self.assertEqual((rc, len(out)), (0, 1), out)
        self.assertTrue(out[0].startswith("남김 — 폴더를 확인하지 못했다") and out[0].endswith(str(wt)), out)

    def test_copy_kept_while_its_agent_is_alive(self):
        # 세션을 다시 열면 agent 의 기록 · 잠금만 산 번호가 되고, 앞서 만든 사본의 번호는 죽은 채다
        rig = self.rig
        by_pid, by_lock = rig.agent("a1", pid=rig.live()), rig.agent("a2")
        rig.lock(by_lock, rig.live())
        for wt in (by_pid, by_lock):
            copy = rig.copy(wt, "qg-head-" + wt.name[-2:], purpose="qg-head")
            with self.subTest(wt.name):
                self.kept(copy, "%s: pid " % wt)

    def test_copy_removed_when_its_agent_says_nothing(self):
        # 품은 agent 에 번호가 없으면 사본의 기록이 정한다 — 기록이 없는 것도, pid 칸만 없는 것도
        rig = self.rig
        for num, purpose in (("a1", "qg 리뷰"), ("a2", None)):
            with self.subTest(purpose=purpose):
                wt = rig.agent(num, purpose=purpose, pid=None)
                self.removed(rig.copy(wt, "qg-base-" + num))
                self.assertTrue(wt.exists())

    def test_copy_kept_when_liveness_of_its_agent_cannot_be_checked(self):
        rig = self.rig
        wt = rig.agent("a1")
        copy = rig.copy(wt, "qg-base-x1")
        rig.git("config", "devbrew.worktree.agent-a1.pid", "9" * 30)   # 프로세스 번호로 쓸 수 없는 수
        self.kept(copy, "사본을 품은 %s: " % wt, "확인하지 못했다")

    def test_copy_removed_despite_session_in_its_named_worktree(self):
        # 같은 자리에서 다시 시작한 qg 는 옛 사본을 거둘 수 있어야 한다
        rig = self.rig
        copies = [rig.copy(self.outer, "qg-base-x1"), rig.copy(rig.repo, "qg-base-x2")]
        rig.terminals([{"address": "t%d" % n, "cwd": str(p), "state": "live"} for n, p in enumerate((self.outer, rig.repo))])
        rc, out = rig.sweep()
        self.assertEqual((rc, sorted(out)), (0, sorted("지움 — %s" % c for c in copies)))

    def test_copy_kept_visible_session_in_subfolder(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        (wt / "sub").mkdir()
        self.rig.terminals([{"address": "t9", "cwd": str(wt / "sub"), "state": "live"}])
        self.kept(wt, "안에서 도는 세션")


class NestedTests(SweepCase):
    """안쪽에 다른 워크트리가 있는 agent 워크트리 — 모두 지워도 될 때만 안쪽부터 지운다."""

    def test_outer_kept_when_nested_is_kept(self):
        wt = self.rig.agent("a1")
        inner = self.rig.copy(wt, "qg-base-x1")
        self.rig.lock(inner, self.rig.live())
        line = self.kept(wt)
        self.assertTrue(line.startswith("남김 — 안쪽 워크트리 %s: pid " % inner), line)
        self.assertTrue(inner.exists())

    def test_outer_removed_with_clean_nested_copy(self):
        wt = self.rig.agent("a1")
        inner = self.rig.copy(wt, "qg-base-x1")
        self.assertEqual(self.rig.sweep(), (0, ["지움 — %s" % inner, "지움 — %s" % wt]))
        self.assertFalse(wt.exists())

    def test_outer_removed_with_nested_agent(self):
        # 안쪽 agent 는 그것만으로는 대상이 아니다 — 바깥 것과 함께, 안쪽부터 지운다
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.agent("b1", outer=wt)
        self.assertEqual(rig.sweep(), (0, ["지움 — %s" % inner, "지움 — %s" % wt]))
        self.assertEqual(rig.registered(), [str(rig.repo)])
        self.assertEqual(rig.owner_keys("agent-b1"), [])

    def test_dry_run_names_what_goes_with_the_outer_one(self):
        rig = self.rig
        wt = rig.agent("a1")
        copy = rig.copy(wt, "qg-base-x1")
        inner = rig.agent("b1", outer=wt)
        before = rig.snapshot()
        self.assertEqual(rig.sweep("--dry-run"), (0, ["지울 것 — %s" % p for p in (copy, inner, wt)]))
        self.assertEqual(rig.snapshot(), before)

    def test_outer_kept_when_nested_is_named(self):
        # 이름을 붙여 만든 것은 조건이 모두 맞아도 이어 쓰는 자리다
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.worktree(wt / ".claude" / "worktrees" / "my-topic", "--detach")
        rig.own(inner, pid=rig.dead)
        self.kept(wt, "안쪽 워크트리 %s: " % inner)
        self.assertTrue(inner.exists())

    def test_copy_kept_wrong_place(self):
        # 바깥 것을 지우면 함께 없어지므로 안쪽에서도 자리를 본다
        rig = self.rig
        alone = rig.copy(rig.repo, "qg-base-x1", home="tmp")
        wt = rig.agent("a1")
        inner = rig.copy(wt, "qg-base-x2", home=".claude/tmp")
        self.kept(wt, "안쪽 워크트리 %s: " % inner, "바로 아래가 아니다")
        for path in (alone, inner):
            self.assertTrue(path.exists())

    def test_outer_kept_when_nested_agent_is_in_another_place(self):
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.worktree(wt / ".claude" / "agent-b1", "--detach")
        rig.own(inner, pid=rig.dead)
        self.kept(wt, "안쪽 워크트리 %s: " % inner, "바로 아래가 아니다")

    def test_nested_folder_is_not_a_change_where_git_does_not_ignore_it(self):
        rig = self.rig = Rig(self, ignore="")
        wt = rig.agent("a1")
        inner = rig.agent("b1", outer=wt)
        self.assertEqual(rig.git("status", "--porcelain", "--untracked-files=all", cwd=wt),
                         "?? .claude/worktrees/agent-b1/")
        self.assertEqual(rig.sweep("--dry-run"), (0, ["지울 것 — %s" % inner, "지울 것 — %s" % wt]))
        self.assertEqual(rig.sweep(), (0, ["지움 — %s" % inner, "지움 — %s" % wt]))

    def test_other_changes_still_count_where_git_does_not_ignore_nested(self):
        # 등록되지 않은 클론도 git 은 폴더 한 줄로 낸다
        rig = self.rig = Rig(self, ignore="")
        for num, other in (("a1", "clone"), ("a2", "b.txt")):
            with self.subTest(other):
                wt = rig.agent(num)
                inner = rig.agent("b" + num, outer=wt)
                if other == "clone":
                    rig.git("clone", "-q", rig.repo, wt / ".claude" / "worktrees" / other)
                else:
                    (wt / other).write_text("b", encoding="utf-8")
                self.assertIn("커밋하지 않은 변경 1개(", self.kept(wt, other))
                self.assertTrue(inner.exists())

    def test_outer_kept_when_it_changes_while_nested_is_removed(self):
        # hc 가 불리는 차례: 처음 판정 · 바깥 직전 · 안쪽 직전 · 안쪽을 지운 뒤의 바깥
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.agent("b1", outer=wt)
        rig.meanwhile("test ! -e '%s' && echo b > '%s/b.txt'" % (inner, wt), nth=3)
        out = self.kept(wt, "커밋하지 않은 변경 1개(b.txt)")
        self.assertFalse(inner.exists())
        self.assertTrue((wt / "b.txt").exists(), out)

    def test_outer_kept_when_nested_cannot_be_removed(self):
        rig = self.rig
        wt = rig.agent("a1")
        first, second = rig.agent("b1", outer=wt), rig.agent("b2", outer=wt)
        stuck = second / ".claude" / "stuck"
        stuck.mkdir(parents=True)
        (stuck / "x").write_text("x", encoding="utf-8")
        stuck.chmod(0o555)
        self.addCleanup(lambda: stuck.exists() and stuck.chmod(0o755))
        rc, out = rig.sweep()
        self.assertEqual((rc, len(out), out[0]), (0, 2, "지움 — %s" % first))
        self.assertTrue(out[1].startswith("남김 — 안쪽 워크트리 %s: 끝까지 지우지 못했다" % second), out)
        self.assertTrue(out[1].endswith("등록은 없어지고 폴더만 남았다: %s" % wt), out)
        self.assertTrue((wt / "a.txt").exists() and (stuck / "x").exists())
        stuck.chmod(0o755)
        self.kept(wt, "등록되지 않은 것이 있다(agent-b2)")   # 다음 정리에서도 남은 것을 함께 지우지 않는다
        self.assertIn(str(wt), rig.registered())

    def test_nested_is_judged_where_paths_are_spelled_differently(self):
        rig = self.rig
        for num, how in (("a1", "case"), ("a2", "nfd")):
            with self.subTest(how=how):
                wt = rig.agent(num)
                copy = rig.repo / ".claude" / "worktrees" / wt.name / ".claude" / "worktrees" / ("qg-base-" + num)
                rig.worktree(rig.respelled(copy, how), "--detach")
                rig.own(copy, "qg-base", rig.dead)
                (copy / "unsaved.txt").write_text("아직", encoding="utf-8")
                self.kept(wt, "안쪽 워크트리 ", "커밋하지 않은 변경 1개(unsaved.txt)")
                (copy / "unsaved.txt").unlink()
                self.removed(wt)

    def reported(self, wt, call="agent_reasons"):
        """리더가 최종 보고를 받았다고 알릴 때의 까닭들."""
        out, _took = self.rig.python("scan = reclaim.Scan(sys.argv[2])\n"
                                     "w = [i for i in scan.items if i['path'] == %r][0]\n"
                                     "print(*reclaim.%s(scan, w, reported=True), sep='\\n')" % (str(wt), call))
        return [l for l in out if l]

    def test_report_stands_in_for_the_finished_session_of_copies_inside(self):
        rig = self.rig
        wt = rig.agent("a1", pid=rig.live())
        inner = rig.copy(wt, "qg-base-x1", pid=rig.live())
        self.assertEqual(self.reported(inner, "copy_reasons"), [])
        self.assertEqual(self.reported(wt), [])

    def test_live_lock_inside_is_kept_even_when_reported(self):
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.copy(wt, "qg-base-x1")
        rig.lock(inner, rig.live())
        for path, call in ((inner, "copy_reasons"), (wt, "agent_reasons")):
            with self.subTest(call):
                out = self.reported(path, call)
                self.assertEqual(len(out), 1, out)
                self.assertIn("인 프로세스가 있다(만든 세션인지는 확인하지 못했다)", out[0])

    def test_report_does_not_cover_an_agent_inside(self):
        rig = self.rig
        wt = rig.agent("a1")
        rig.agent("b1", outer=wt, pid=rig.live())
        out = self.reported(wt)
        self.assertEqual(len(out), 1, out)
        self.assertIn("인 프로세스가 있다(만든 세션인지는 확인하지 못했다)", out[0])

    def test_report_changes_no_other_condition_of_a_copy(self):
        rig = self.rig
        copies = {name: rig.copy(rig.repo, "qg-base-" + name, purpose=purpose) for name, purpose in
                  (("x1", "구현"), ("x2", None), ("x3", "qg-base"), ("x4", "qg-base"), ("x5", "qg-base"))}
        copies["x6"] = rig.copy(rig.repo, "qg-base-x6", home="tmp")
        (copies["x3"] / "b.txt").write_text("b", encoding="utf-8")
        rig.commit(copies["x4"])
        rig.terminals([{"address": "t9", "cwd": str(copies["x5"]), "state": "live"}])
        for name, word in (("x1", "qg 사본이 아니다"), ("x2", "주인 기록이 없다"), ("x3", "커밋하지 않은 변경"),
                           ("x4", "다른 브랜치에 없는 커밋"), ("x5", "안에서 도는 세션"), ("x6", "바로 아래가 아니다")):
            with self.subTest(word):
                out = self.reported(copies[name], "copy_reasons")
                self.assertEqual(len(out), 1, out)
                self.assertIn(word, out[0])

    def test_outer_kept_when_nested_is_a_link_to_elsewhere(self):
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.worktree(wt / ".claude" / "worktrees" / "my-topic", "-b", "my-topic")
        real = rig.t / "my-topic"
        inner.rename(real)
        inner.symlink_to(real)
        self.kept(wt, "안쪽 워크트리 %s: " % real)
        self.assertTrue(inner.is_symlink())

    def test_outer_kept_when_nested_agent_is_a_link(self):
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.agent("b1", outer=wt)
        real = inner.with_name("agent-b2")
        inner.rename(real)
        inner.symlink_to(real)
        self.kept(wt, "안쪽 워크트리 %s: " % real, "링크")
        self.assertTrue((real / "a.txt").exists())

    def test_outer_kept_when_commit_of_nested_agent_is_only_on_its_branch(self):
        rig = self.rig
        wt = rig.agent("a1")
        rig.git("checkout", "-q", "--detach", cwd=wt)
        inner = rig.agent("b1", outer=wt)
        rig.git("update-ref", "refs/heads/worktree-agent-a1", rig.commit(inner))
        self.kept(wt, "안쪽 워크트리 %s: 다른 브랜치에 없는 커밋" % inner)

    def test_nothing_inside_is_removed_when_one_must_stay(self):
        rig = self.rig
        wt = rig.agent("a1")
        clean, used = rig.agent("b1", outer=wt), rig.agent("b2", outer=wt)
        (used / "unsaved.txt").write_text("아직", encoding="utf-8")
        for args in ((), ("--dry-run",)):
            rc, out = rig.sweep(*args)
            self.assertEqual((rc, out), (0, ["남김 — 안쪽 워크트리 %s: 커밋하지 않은 변경 1개(unsaved.txt): %s" % (used, wt)]))
            self.assertTrue(clean.exists() and (used / "unsaved.txt").exists())


class NestedGoneElsewhereTests(SweepCase):
    """안쪽 워크트리를 다른 쪽이 먼저 거뒀다 — 없는 것이 확인될 때만 바깥 것을 막지 않는다."""

    def test_outer_goes_when_its_copy_went_while_judging_the_copy(self):
        # hc 가 불리는 차례: 사본의 처음 판정 · 사본의 지우기 직전
        for nth in (0, 1):
            for record in (True, False):
                with self.subTest(nth=nth, record=record):
                    rig = self.rig = Rig(self)
                    wt = rig.agent("a1")
                    inner = rig.copy(wt, "qg-base-x1")
                    rig.meanwhile(rig.take_away(inner, record), nth=nth)
                    rc, out = rig.sweep()
                    said = [] if record else ["기록 뺌 — qg-base-x1"]
                    self.assertEqual((rc, sorted(out)), (0, sorted(said + ["지움 — %s" % wt])))
                    self.assertEqual(rig.registered(), [str(rig.repo)])
                    self.assertEqual(rig.owner_keys("qg-base-x1") + rig.owner_keys("agent-a1"), [])

    def test_outer_goes_when_what_is_inside_went_while_judging_the_outer(self):
        # 안쪽 agent 는 바깥 것과 함께만 본다. hc 가 불리는 차례: 바깥의 처음 판정 · 바깥의 지우기 직전
        for nth in (0, 1):
            with self.subTest(nth=nth):
                rig = self.rig = Rig(self)
                wt = rig.agent("a1")
                inner = rig.agent("b1", outer=wt)
                rig.meanwhile(rig.take_away(inner), nth=nth)
                self.assertEqual(rig.sweep(), (0, ["지움 — %s" % wt]))
                self.assertEqual(rig.registered(), [str(rig.repo)])

    def test_worktree_that_went_after_it_was_judged_is_not_named(self):
        # 다른 쪽이 지우는 중이면 파일이 바뀐 것으로 보인다 — 다 본 뒤에 없어졌으면 남긴 것이 아니다
        for whole in (True, False):
            with self.subTest(whole=whole):
                rig = self.rig = Rig(self)
                going, last = rig.agent("a1"), rig.agent("a2")
                (going / "a.txt").unlink()
                rig.meanwhile("git -C '%s' checkout -q . && %s" % (going, rig.take_away(going)) if whole
                              else "rm -r '%s'" % going, nth=1)
                rc, out = rig.sweep()
                self.assertEqual((rc, out[0]), (0, "지움 — %s" % last), out)
                self.assertEqual([l.rpartition(": ")[2] for l in out[1:]], [] if whole else [str(going)])

    def test_dry_run_does_not_name_what_went_while_judging(self):
        rig = self.rig
        wt = rig.agent("a1")
        rig.meanwhile(rig.take_away(rig.agent("b1", outer=wt)), nth=0)
        self.assertEqual(rig.sweep("--dry-run"), (0, ["지울 것 — %s" % wt]))
        self.assertTrue(wt.exists())

    def test_outer_kept_when_only_the_folder_or_the_registration_went(self):
        for nth in (0, 1):
            for what in ("folder", "registration"):
                with self.subTest(what, nth=nth):
                    rig = self.rig = Rig(self)
                    wt = rig.agent("a1")
                    inner = rig.copy(wt, "qg-base-x1")
                    admin = rig.repo / ".git" / "worktrees" / "qg-base-x1"
                    rig.meanwhile("rm -r '%s'" % (inner if what == "folder" else admin), nth=nth)
                    line = self.kept(wt, "qg-base-x1")
                    if what == "folder":
                        self.assertIn("안쪽 워크트리 %s: 폴더가 없고 git 등록만 남았다" % inner, line)
                        self.assertIn(str(inner), rig.registered())
                    else:
                        self.assertTrue((inner / "a.txt").exists())
                        self.assertNotIn("등록만 남았다", line)

    def test_outer_kept_when_registration_inside_cannot_be_read(self):
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.copy(wt, "qg-base-x1")
        rig.meanwhile("%s && echo '[망가진' >> '%s/.git/config'" % (rig.take_away(inner), rig.repo), nth=0)
        line = self.kept(wt, "안쪽 워크트리 %s: 폴더가 없고, git 등록이 남았는지 확인하지 못했다" % inner)
        self.assertNotIn("등록만 남았다", line)

    def test_moved_worktree_is_not_called_registered_again(self):
        for nth in (0, 1):
            for pair in (False, True):
                with self.subTest(nth=nth, pair=pair):
                    rig = self.rig = Rig(self)
                    tmp = rig.tmp_dir("a1") if pair else None
                    wt, there = rig.agent("a1", tmp=tmp), rig.t / "옮긴 자리"
                    rig.meanwhile("git -C '%s' worktree move '%s' '%s'" % (rig.repo, wt, there), nth=nth)
                    rc, out = rig.sweep()
                    self.assertEqual((rc, len(out)), (0, 1), out)
                    self.assertTrue(out[0].startswith("남김") and out[0].endswith(": %s" % (tmp or "agent-a1")), out)
                    self.assertIn("이 이름으로 등록된 워크트리가 있다", out[0])
                    self.assertNotIn("워크트리가 없는", out[0])
                    self.assertTrue((there / "a.txt").exists() and (tmp is None or (tmp / "x.txt").exists()))
                    self.assertNotEqual(rig.owner_keys("agent-a1"), [])


class WhileJudgingTests(SweepCase):
    """지우기 직전의 판정이 세션을 읽는 사이에 바뀐 것 — 지우기 바로 앞에서 다시 본다."""

    def targets(self):
        """(이름, 워크트리) — 조건이 모두 맞는 사본과 agent 워크트리. 하나씩 만든다."""
        rig = self.rig
        yield "사본", rig.copy(rig.repo, "qg-base-x1")
        wt = rig.agent("a1")
        rig.git("checkout", "-q", "--detach", cwd=wt)
        yield "agent", wt

    def kept_after(self, wt, script, *words):
        """처음 판정과 지우기 직전의 판정에서 hc 가 한 번씩 불린다 — 두 번째에 script 를 돌린다."""
        calls = Path(str(self.rig.hc_ls) + ".calls")
        if calls.exists():
            calls.unlink()
        self.rig.meanwhile("cd '%s' && { %s; } > /dev/null 2>&1" % (wt, script))
        self.kept(wt, *words)
        self.rig.meanwhile("true")

    def test_kept_when_committed_while_judging(self):
        for name, wt in self.targets():
            with self.subTest(name):
                self.kept_after(wt, "echo b > b.txt; git add b.txt; git commit -q -m b", "HEAD 가 바뀌었다")
                self.assertEqual(self.rig.git("log", "-1", "--format=%s", cwd=wt), "b")

    def test_kept_when_branch_is_made_while_judging(self):
        for name, wt in self.targets():
            with self.subTest(name):
                self.kept_after(wt, "git checkout -q -b feature/new-%s" % wt.name, "HEAD 가 바뀌었다")

    def test_kept_when_owner_record_changes_while_judging(self):
        # 이어 부른 쪽이 기록의 번호를 산 것으로 고쳤다
        live = self.rig.live()
        for name, wt in self.targets():
            with self.subTest(name):
                self.kept_after(wt, "git config devbrew.worktree.%s.pid %d" % (wt.name, live), "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)")

    def test_kept_when_worktree_is_made_inside_while_judging(self):
        for name, wt in self.targets():
            with self.subTest(name):
                inner = wt / ".claude" / "worktrees" / "my-topic"
                self.kept_after(wt, "git worktree add -q -b topic-%s '%s'" % (wt.name, inner), "안쪽")
                self.assertTrue((inner / "a.txt").exists())


class AskedByNobodyTests(SweepCase):
    """git 이 지우면서 묻지 않고 잃는 것 — 사본과 agent 워크트리에서 같다."""

    def both(self, num="a1"):
        """조건이 모두 맞는 사본과 agent 워크트리를 하나씩 만들어 낸다."""
        yield self.rig.copy(self.rig.repo, "qg-base-" + num)
        yield self.rig.agent(num)

    def test_kept_in_the_middle_of_a_git_operation(self):
        # 모두 작업 트리는 깨끗하고 detached 다 — 하던 자리를 잃는다
        rig = self.rig
        for name in ("two", "three"):
            (rig.repo / name).write_text(name, encoding="utf-8")
            rig.git("add", name)
            rig.git("commit", "-q", "-m", name)
        rig.git("branch", "empty", rig.commit_tree(rig.tree("main~1"), "main~1", title="빈 커밋"))
        stop = "GIT_SEQUENCE_EDITOR='sed -i.bak 1s/^pick/edit/' git rebase -i HEAD~1"
        am = "git format-patch -q -1 --stdout > ../p; git am ../p; rm ../p"
        for num, script, left in (("a1", stop, "rebase-merge"), ("a2", am, "rebase-apply"),
                                  ("a3", "git cherry-pick empty", "CHERRY_PICK_HEAD"),
                                  ("a4", "git revert -n HEAD; git checkout HEAD -- .", "REVERT_HEAD"),
                                  ("a5", "git merge -s ours --no-commit empty", "MERGE_HEAD"),
                                  ("a6", "git bisect start; git bisect bad", "BISECT_LOG"),
                                  ("a7", "git cherry-pick empty main~1; git commit -q --allow-empty -m x", "sequencer")):
            for wt in self.both(num):
                with self.subTest(left, wt=wt.name):
                    rig.git("checkout", "-q", "--detach", cwd=wt)
                    rig.run(["bash", "-c", script], cwd=wt)
                    self.assertEqual(rig.git("status", "--porcelain", cwd=wt), "")
                    self.assertTrue((rig.repo / ".git" / "worktrees" / wt.name / left).exists())
                    self.kept(wt, "끝나지 않은 git 작업이 있다(", left)

    def test_kept_with_unregistered_folder_inside(self):
        rig = self.rig
        for wt in self.both():
            with self.subTest(wt.name):
                clone = wt / ".claude" / "worktrees" / "clone"
                rig.git("clone", "-q", rig.repo, clone)
                rig.commit(clone)
                self.kept(wt, "등록되지 않은 것이 있다(clone)")
                self.assertTrue((clone / "new.txt").exists())

    def test_kept_with_a_file_or_link_inside(self):
        rig = self.rig
        for wt in self.both():
            home = wt / ".claude" / "worktrees"
            home.mkdir(parents=True)
            with self.subTest(wt.name):
                (home / "note.txt").write_text("x", encoding="utf-8")
                (home / "link").symlink_to(rig.t / "없는 곳")
                self.kept(wt, "등록되지 않은 것이 있다(link, note.txt)")

    def test_removed_with_empty_folder_inside(self):
        rig = self.rig
        for wt in self.both():
            with self.subTest(wt.name):
                (wt / ".claude" / "worktrees" / "empty").mkdir(parents=True)
                self.removed(wt)

    def test_kept_when_a_hidden_untracked_file_appears_at_the_last_moment(self):
        # 지우는 git 만 레포의 fsmonitor 명령을 부른다 — 우리가 마지막으로 본 뒤에 생긴 파일이다
        rig = self.rig
        rig.git("config", "status.showUntrackedFiles", "no")
        late = rig.t / "late"
        for wt in self.both():
            with self.subTest(wt.name):
                late.write_text("#!/bin/bash\necho 아직 > '%s/late.txt'\nexit 1\n" % wt, encoding="utf-8")
                late.chmod(0o755)
                rig.git("config", "core.fsmonitor", str(late))
                self.kept(wt, "등록과 폴더가 남아 있다")
                self.assertTrue((wt / "late.txt").exists())
                rig.git("config", "--unset", "core.fsmonitor")

    def test_tracked_file_in_worktree_folder_is_not_counted(self):
        # 커밋된 .gitkeep 은 워크트리마다 들어 있다 — 그 곁의 추적되지 않는 것은 그대로 센다
        rig = self.rig
        home = Path(".claude") / "worktrees"
        (rig.repo / home).mkdir(parents=True)
        (rig.repo / home / ".gitkeep").write_text("", encoding="utf-8")
        rig.git("add", "-f", str(home / ".gitkeep"))
        rig.git("commit", "-q", "-m", "keep")
        for wt in self.both():
            with self.subTest(wt.name):
                (wt / home / "note.txt").write_text("x", encoding="utf-8")
                self.kept(wt, "등록되지 않은 것이 있다(note.txt)")
                (wt / home / "note.txt").unlink()
                self.removed(wt)

    def test_kept_when_worktree_folder_inside_cannot_be_read(self):
        rig = self.rig
        for wt in self.both():
            home = wt / ".claude" / "worktrees"
            for shut in (home, home / "shut"):
                with self.subTest(wt.name, shut=shut.name):
                    shut.mkdir(parents=True, exist_ok=True)
                    shut.chmod(0)
                    self.addCleanup(lambda p=shut: p.exists() and p.chmod(0o755))
                    self.kept(wt, "워크트리 폴더 안의 것을 확인하지 못했다")
                    shut.chmod(0o755)

    def test_kept_with_a_repo_in_an_ignored_folder(self):
        # git 은 무시하는 폴더를 묻지 않고 지운다 — 거기 받아 둔 레포에만 있는 커밋은 되찾을 수 없다
        rig = self.rig
        for wt in self.both():
            with self.subTest(wt.name):
                clone = wt / ".claude" / "scratch" / "clone"
                rig.git("clone", "-q", rig.repo, clone)
                rig.commit(clone)
                self.kept(wt, "git 이 무시하는 폴더에 다른 레포가 있다(.claude/scratch/clone)")
                self.assertTrue((clone / "new.txt").exists())

    def test_kept_with_a_bare_repo_in_an_ignored_folder(self):
        # git 은 bare 레포를 폴더 하나가 아니라 파일마다 낸다
        rig = self.rig
        for wt in self.both():
            with self.subTest(wt.name):
                rig.git("clone", "-q", "--bare", rig.repo, wt / ".claude" / "scratch" / "x.git")
                self.kept(wt, "다른 레포가 있다(.claude/scratch/x.git)")

    def test_first_of_the_repos_is_named_with_the_number_of_the_rest(self):
        rig = self.rig
        wt = rig.agent("a1")
        for name in ("c", "a", "b"):
            rig.git("init", "-q", wt / ".claude" / "scratch" / name)
        self.kept(wt, "다른 레포가 있다(.claude/scratch/a 외 2개)")

    def test_removed_with_ignored_files_that_are_not_a_repo(self):
        for wt in self.both():
            with self.subTest(wt.name):
                scratch = wt / ".claude" / "scratch"
                (scratch / "objects").mkdir(parents=True)
                for name in ("HEAD", "log.txt", "objects/x"):   # HEAD 와 objects 만으로는 bare 레포가 아니다
                    (scratch / name).write_text("x", encoding="utf-8")
                self.removed(wt)

    def test_registered_worktree_in_an_ignored_folder_is_only_judged_as_one(self):
        rig = self.rig
        for wt in self.both():
            with self.subTest(wt.name):
                inner = rig.worktree(wt / ".claude" / "scratch" / "topic", "--detach")
                self.assertEqual(self.kept(wt), "남김 — 안쪽 워크트리 %s: 거두는 대상이 아니다: %s" % (inner, wt))

    def test_kept_when_an_ignored_folder_cannot_be_read(self):
        # git 은 열지 못한 폴더를 경고만 하고 0 으로 끝난다
        for wt in self.both():
            with self.subTest(wt.name):
                shut = wt / ".claude" / "shut"
                shut.mkdir(parents=True)
                shut.chmod(0)
                self.addCleanup(lambda p=shut: p.exists() and p.chmod(0o755))
                self.kept(wt, "다른 레포가 있는지 확인하지 못했다")

    def test_kept_with_a_repo_whose_name_cannot_be_followed(self):
        # 이름의 캐리지 리턴은 git 의 출력을 읽을 때 줄바꿈이 된다. 폴더가 없는 등록이 있어도 그것과 같은 것으로 보지 않는다
        rig = self.rig
        shutil.rmtree(str(rig.worktree(rig.t / "사라진 자리", "--detach")))
        for num, bare in (("a1", ()), ("a2", ("--bare",))):
            for wt in self.both(num):
                with self.subTest(wt.name, bare=bare):
                    rig.git("clone", "-q", *bare, rig.repo, wt / ".claude" / "scratch" / "x\ry")
                    self.kept(wt, "다른 레포가 있는지 확인하지 못했다")

    def test_worktree_that_went_while_listing_is_not_called_a_repo(self):
        # git 이 목록을 낸 바로 뒤에 다른 쪽이 안쪽 워크트리를 지운다
        rig = self.rig
        wt = rig.agent("a1")
        inner = rig.agent("b1", outer=wt)
        real, git = shutil.which("git", path=SAFE_PATH), rig.t / "git-bin" / "git"
        git.parent.mkdir()
        git.write_text("#!/bin/bash\n%s \"$@\" || exit\n[[ \" $* \" == *\" --ignored \"* && $PWD -ef '%s' && -e '%s' ]] && "
                       "%s worktree remove '%s'\nexit 0\n" % (real, wt, inner, real, inner), encoding="utf-8")
        git.chmod(0o755)
        line = self.kept(wt, "다른 레포가 있는지 확인하지 못했다", env={"PATH": "%s:%s" % (git.parent, rig.env["PATH"])})
        self.assertFalse(inner.exists())
        self.assertNotIn("다른 레포가 있다", line)

    def test_kept_when_ignored_folders_cannot_be_listed(self):
        # 이 git 명령만 실패하거나 늦게 할 방법이 레포 안에는 없어, 그 명령에서만 다르게 도는 git 을 PATH 앞에 둔다
        rig = self.rig
        wts = list(self.both())
        git = rig.t / "git-bin" / "git"
        git.parent.mkdir()
        for how, limit in (("exit 1", 20), ("exec sleep 30", 2)):
            git.write_text("#!/bin/bash\n[[ \" $* \" == *\" --ignored \"* ]] && %s\nexec %s \"$@\"\n" % (
                how, shutil.which("git", path=SAFE_PATH)), encoding="utf-8")
            git.chmod(0o755)
            out, took = rig.python("reclaim.COMMAND_S = %d\nprint(*reclaim.sweep(sys.argv[2]), sep='\\n')" % limit,
                                   env={"PATH": "%s:%s" % (git.parent, rig.env["PATH"])})
            with self.subTest(how):
                self.assertLess(took, 25)
                for wt in wts:
                    self.assertTrue(wt.exists(), out)
                self.assertIn("다른 레포가 있는지 확인하지 못했다", "\n".join(out))


class PairTests(SweepCase):
    """워크트리와 함께 거두는 짝 임시 폴더. 워크트리는 모두 지워도 되는 것이라, 폴더가 남으면 폴더의 까닭이다."""

    def pair_kept(self, tmp, *words, num="a1", during=None, **kw):
        """워크트리는 지워지고, 짝 tmp 와 그것을 가리키는 기록은 까닭과 함께 남는다. during 은 워크트리가 지워지는 사이에 돈다."""
        rig = self.rig
        wt = rig.agent(num, tmp=tmp)
        if during:
            self.while_removing(during)
        rc, out = rig.sweep(**kw)
        self.assertEqual((rc, out[0]), (0, "지움 — %s" % wt), out)
        self.tmp_line(out, tmp, *words)
        self.assertIn("devbrew.worktree.agent-%s.tmp" % num, rig.owner_keys("agent-" + num))

    def tmp_line(self, out, tmp, *words):
        lines = [l for l in out if l.startswith("남김") and str(tmp) in l.rpartition(": ")[2].split(", ")]
        self.assertEqual(len(lines), 1, out)
        for word in ("임시 폴더",) + words:
            self.assertIn(word, lines[0])
        self.assertNotIn("지움 — 임시 폴더 %s" % tmp, out)

    def while_removing(self, script):
        """마지막 판정 뒤, git 이 워크트리를 지우는 사이에 script 가 돈다 — 지우는 git 만 fsmonitor 명령을 부른다."""
        hook = self.rig.t / "hook"
        hook.write_text("#!/bin/bash\nunset ${!GIT_*}\n%s\nexit 1\n" % script, encoding="utf-8")
        hook.chmod(0o755)
        self.rig.git("config", "core.fsmonitor", str(hook))

    def test_pair_tmp_goes_with_worktree(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        wt = rig.agent("a1", tmp=tmp)
        self.assertEqual(rig.sweep(), (0, ["지움 — %s" % wt, "지움 — 임시 폴더 %s" % tmp]))
        self.assertFalse(wt.exists() or tmp.exists())
        self.assertTrue(tmp.parent.exists())
        self.assertEqual(rig.owner_keys("agent-a1"), [])

    def test_pair_tmp_goes_when_spelled_differently(self):
        rig = self.rig
        for num, how in (("a1", "case"), ("a2", "nfd")):
            with self.subTest(how=how):
                tmp = rig.tmp_dir(num)
                written = rig.respelled(tmp, how)
                wt = rig.agent(num, tmp=written)
                self.assertEqual(rig.sweep(), (0, ["지움 — %s" % wt, "지움 — 임시 폴더 %s" % written]))
                self.assertFalse(tmp.exists())

    def test_pair_tmp_goes_in_a_bare_repo(self):
        rig = self.rig
        bare = rig.t / "bare"
        rig.git("clone", "-q", "--bare", rig.repo, bare)
        rig.repo = bare
        tmp = rig.tmp_dir("a1", repo=rig.worktree(rig.t / "work", "-b", "work"))
        self.assertTrue(str(tmp).startswith(str(bare) + "/"), tmp)
        wt = rig.agent("a1", tmp=tmp)
        self.assertEqual(rig.sweep(), (0, ["지움 — %s" % wt, "지움 — 임시 폴더 %s" % tmp]))

    def test_dry_run_names_the_pair(self):
        rig = self.rig
        tmp, shared = rig.tmp_dir("a1"), rig.tmp_dir("a2")
        wt, other = rig.agent("a1", tmp=tmp), rig.agent("a2", tmp=shared)
        rig.agent("a3", purpose="구현", tmp=shared)
        before = rig.snapshot()
        rc, out = rig.sweep("--dry-run")
        self.assertEqual((rc, out[:3]), (0, ["지울 것 — %s" % wt, "지울 것 — 임시 폴더 %s" % tmp, "지울 것 — %s" % other]))
        self.tmp_line(out, shared, "agent-a3")
        self.assertEqual(rig.snapshot(), before)

    def test_pair_tmp_stays_when_worktree_stays(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        wt = rig.agent("a1", tmp=tmp)
        (wt / "b.txt").write_text("b", encoding="utf-8")
        self.kept(wt, "커밋하지 않은 변경")
        self.assertTrue((tmp / "x.txt").exists())

    def test_pair_tmp_kept_one_level_deeper(self):
        deep = self.rig.tmp_dir("a") / "b"
        deep.mkdir()
        (deep / "x.txt").write_text("x", encoding="utf-8")
        self.pair_kept(deep, "바로 아래")
        self.assertTrue((deep / "x.txt").exists())

    def test_pair_tmp_kept_in_another_kind_of_folder(self):
        report = self.rig.tmp_dir("a").parents[1] / "report" / "a"
        report.mkdir(parents=True)
        (report / "x.txt").write_text("x", encoding="utf-8")
        self.pair_kept(report, "바로 아래")
        self.assertTrue((report / "x.txt").exists())

    def test_pair_tmp_kept_when_a_link_is_on_the_way(self):
        # 0 이 폴더 자신, 4 가 `conductor` 다
        for up in range(5):
            with self.subTest(up=up):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                link = ([tmp] + list(tmp.parents))[up]
                real = rig.t / "real"
                link.rename(real)
                link.symlink_to(real)
                self.pair_kept(tmp, "링크")
                self.assertTrue(link.is_symlink() and (tmp / "x.txt").exists())

    def test_pair_tmp_kept_when_the_path_is_not_plain(self):
        for num, form in enumerate(("%s/", "%s/.", "%s/../%n", "%s/..", "%s//../%n", "%r/../rm/files/tmp/%n",
                                      "%r//files/tmp/%n", "rm/files/tmp/%n")):
            with self.subTest(form):
                tmp = self.rig.tmp_dir("a0")
                roadmap = tmp.parents[2]
                # 마지막 것은 정리가 선 폴더에서 풀면 바로 그 폴더다
                path = form.replace("%s", str(tmp)).replace("%r", str(roadmap)).replace("%n", tmp.name)
                self.pair_kept(path, num="a%d" % num, cwd=roadmap.parent)
                self.assertTrue((tmp / "x.txt").exists())
                self.rig.git("config", "--remove-section", "devbrew.worktree.agent-a%d" % num)

    def test_pair_tmp_kept_when_it_is_the_place_itself(self):
        tmp = self.rig.tmp_dir("a1")
        for num, up in (("a1", tmp.parent), ("a2", tmp.parents[1]), ("a3", tmp.parents[2]), ("a4", self.rig.repo)):
            with self.subTest(up.name):
                self.pair_kept(up, "바로 아래", num=num)
                self.assertTrue((tmp / "x.txt").exists())
                self.rig.git("config", "--remove-section", "devbrew.worktree.agent-" + num)

    def test_pair_tmp_kept_in_another_repo(self):
        # 로드맵과 폴더의 이름까지 같다 — 이 레포의 같은 이름 폴더도 그대로다
        rig = self.rig
        mine = rig.tmp_dir("a1")
        other = rig.t / "other"
        rig.git("clone", "-q", rig.repo, other)
        tmp = rig.tmp_dir("a1", repo=other)
        self.assertNotEqual(tmp, mine)
        self.pair_kept(tmp, "바로 아래")
        self.assertTrue((tmp / "x.txt").exists() and (mine / "x.txt").exists())

    def test_pair_tmp_kept_when_it_is_a_file(self):
        tmp = self.rig.tmp_dir("a1").with_name("note")
        tmp.write_text("x", encoding="utf-8")
        self.pair_kept(tmp, "폴더가 아니다")
        self.assertTrue(tmp.exists())

    def test_pair_tmp_kept_when_two_records_point_at_it(self):
        rig = self.rig
        for num, how in (("a1", None), ("a2", "case"), ("a3", "nfd")):
            with self.subTest(how=how):
                tmp = rig.tmp_dir(num)
                other = rig.worktree(rig.t / ("other-" + num), "--detach")
                rig.own(other, "구현", tmp=rig.respelled(tmp, how) if how else tmp)
                self.pair_kept(tmp, "other-" + num, num=num)
                self.assertTrue((tmp / "x.txt").exists())
                rig.git("config", "--remove-section", "devbrew.worktree.agent-" + num)
                rig.git("config", "--remove-section", "devbrew.worktree.other-" + num)

    def test_pair_tmp_kept_when_another_record_may_point_at_it(self):
        # 이 폴더의 안쪽을 가리키는 것과, 어디를 가리키는지 모르는 것
        rig = self.rig
        for num, form in (("a1", "%s/sub"), ("a2", "files/tmp/%s")):
            with self.subTest(form):
                tmp = rig.tmp_dir(num)
                (tmp / "sub").mkdir()
                other = rig.worktree(rig.t / ("other-" + num), "--detach")
                rig.own(other, "구현", tmp=form % (tmp if num == "a1" else tmp.name))
                self.pair_kept(tmp, "other-" + num, num=num)
                self.assertTrue((tmp / "x.txt").exists())
                rig.git("config", "--remove-section", "devbrew.worktree.agent-" + num)
                rig.git("config", "--remove-section", "devbrew.worktree.other-" + num)

    def test_pair_tmp_kept_when_a_session_is_inside(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        (tmp / "sub").mkdir()
        rig.terminals([{"address": "t9", "cwd": str(rig.respelled(tmp, "case") / "sub"), "state": "live"}])
        self.pair_kept(tmp, "안에서 도는 세션이 있다(hc t9)")
        rig.terminals([])
        for num, who in (("a2", "claude 프로세스"), ("a3", "이 정리")):
            with self.subTest(who):
                tmp = rig.tmp_dir(num)
                if num == "a2":
                    rig.claude(tmp)
                self.pair_kept(tmp, "안에서 도는 세션이 있다(" + who, num=num, cwd=tmp if num == "a3" else None)

    def test_pair_tmp_kept_with_a_worktree_inside(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        inner = rig.worktree(tmp / "wt", "--detach")
        self.pair_kept(tmp, str(inner))
        self.assertTrue((inner / "a.txt").exists())

    def test_pair_tmp_kept_when_it_cannot_be_read(self):
        tmp = self.rig.tmp_dir("a1")
        shut = tmp.parents[1]
        self.addCleanup(shut.chmod, 0o755)
        shut.chmod(0)
        self.pair_kept(tmp, "확인하지 못했다")
        shut.chmod(0o755)
        self.assertTrue((tmp / "x.txt").exists())

    def test_pair_tmp_kept_when_another_record_cannot_be_followed(self):
        rig = self.rig
        shut = rig.t / "shut"
        (shut / "in").mkdir(parents=True)
        rig.own(rig.worktree(rig.t / "other", "--detach"), "구현", tmp=shut / "in" / "a")
        self.addCleanup(shut.chmod, 0o755)
        shut.chmod(0)
        tmp = rig.tmp_dir("a1")
        self.pair_kept(tmp, "확인하지 못했다")
        self.assertTrue((tmp / "x.txt").exists())

    def test_pair_tmp_kept_when_it_cannot_be_removed(self):
        tmp = self.rig.tmp_dir("a1")
        stuck = tmp / "stuck"
        stuck.mkdir()
        (stuck / "y.txt").write_text("y", encoding="utf-8")
        stuck.chmod(0o555)
        self.addCleanup(stuck.chmod, 0o755)
        self.pair_kept(tmp, "남아 있다")
        self.assertTrue((stuck / "y.txt").exists())

    def test_pair_tmp_kept_when_it_changes_while_the_worktree_goes(self):
        for what in ("link", "shared", "rewritten", "session", "shut"):
            with self.subTest(what):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                shut = tmp.parent
                self.addCleanup(lambda p=shut: p.exists() and p.chmod(0o755))
                conf = "git config --file '%s/.git/config' devbrew.worktree." % rig.repo
                during = {
                    "link": "mv '%s' '%s/real'; ln -s '%s/real' '%s'" % (tmp, rig.t, rig.t, tmp),
                    "shared": conf + "agent-b1.tmp '%s'" % tmp,
                    "rewritten": conf + "agent-a1.session 다른-세션",
                    "session": rig.session_in(tmp),
                    "shut": "chmod 0 '%s'" % shut,
                }[what]
                word = {"link": "링크", "shared": "agent-b1", "rewritten": "바뀌었다", "session": "안에서 도는 세션",
                        "shut": "확인하지 못했다"}[what]
                self.pair_kept(tmp, word, during=during)
                if what == "shut":
                    shut.chmod(0o755)
                self.assertTrue((tmp / "x.txt").exists())

    def gone_elsewhere(self, when):
        """워크트리와 짝 하나씩을 거두는 사이에 다른 쪽이 짝 · 기록을 먼저 거둔다. when(셸 글)이 그때를 정한다."""
        for what in ("folder", "record", "both"):
            with self.subTest(what):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                wt = rig.agent("a1", tmp=tmp)
                when(rig.without("agent-a1", tmp, what))
                rc, out = rig.sweep()
                self.assertEqual((rc, out[0]), (0, "지움 — %s" % wt), out)
                self.assertEqual(rig.owner_keys("agent-a1"), [])
                if what == "record":   # 폴더는 그대로 있고 가리키는 것이 없다 — 지우지 않고 알린다
                    self.assertTrue((tmp / "x.txt").exists())
                    self.tmp_line(out, tmp, "주인 기록이 먼저 없어")
                self.assertEqual(len(out), 2 if what == "record" else 1, out)

    def test_pair_gone_elsewhere_while_the_worktree_goes(self):
        self.gone_elsewhere(lambda script: self.while_removing(script))

    def test_pair_gone_elsewhere_just_before_its_removal(self):
        # hc 가 불리는 차례: 처음 판정 · 워크트리 직전 · 짝 직전
        self.gone_elsewhere(lambda script: self.rig.meanwhile(script, nth=2))

    def test_pair_kept_when_its_name_is_registered_again_without_a_record(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        rig.agent("a1", tmp=tmp)
        rig.meanwhile("%s && cd '%s' && git worktree add -q --detach .claude/worktrees/agent-a1 main" % (
            rig.without("agent-a1", tmp, "record"), rig.repo), nth=2)
        rc, out = rig.sweep()
        self.tmp_line(out, tmp, "이 이름으로 등록된 워크트리가 있다")
        self.assertTrue((tmp / "x.txt").exists() and (rig.repo / ".claude/worktrees/agent-a1/a.txt").exists())


class LeftoverTests(SweepCase):
    """워크트리가 먼저 사라진 주인 기록과 그 짝 임시 폴더."""

    def record_kept(self, name, what, *words):
        """기록 name 이 남고, what(경로 · 이름)의 「남김」 줄에 낱말이 있다."""
        rc, out = self.rig.sweep()
        self.assertEqual(rc, 0)
        lines = [l for l in out if l.startswith("남김") and str(what) in l.rpartition(": ")[2].split(", ")]
        self.assertEqual(len(lines), 1, out)
        for word in words:
            self.assertIn(word, lines[0])
        self.assertNotEqual(self.rig.owner_keys(name), [])
        self.assertNotIn("기록 뺌 — %s" % name, out)

    def test_orphan_tmp_of_qg_worker_is_removed(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        name = rig.forgotten("a1", tmp=tmp)
        self.assertEqual(rig.sweep(), (0, ["지움 — 임시 폴더 %s" % tmp, "기록 뺌 — %s" % name]))
        self.assertFalse(tmp.exists())
        self.assertEqual(rig.owner_keys(name), [])

    def test_orphan_tmp_of_qg_worker_is_kept_unless_its_session_ended(self):
        rig = self.rig
        for num, pid, word in (("a1", rig.live(), "인 프로세스가 있다(만든 세션인지는 확인하지 못했다)"), ("a2", None, "끝났는지 모른다")):
            with self.subTest(word):
                tmp = rig.tmp_dir(num)
                self.record_kept(rig.forgotten(num, pid=pid, tmp=tmp), tmp, word)
                self.assertTrue((tmp / "x.txt").exists())

    def test_orphan_tmp_of_plan_worker_is_kept(self):
        rig = self.rig
        for num, purpose in (("a1", "계획"), ("a2", "구현"), ("a3", ""), ("a4", "qg-base")):
            with self.subTest(purpose):
                tmp = rig.tmp_dir(num)
                self.record_kept(rig.forgotten(num, purpose=purpose, tmp=tmp), tmp, "qg 담당자의 것이 아니다")
                self.assertTrue((tmp / "x.txt").exists())

    def test_orphan_tmp_of_other_work_says_whether_its_creator_is_alive(self):
        # `cleanup --path` 는 이 폴더를 확인 없이 지운다 — 고르는 사용자에게 산 세션의 것인 것이 보여야 한다
        rig = self.rig
        for num, pid, word in (("a1", rig.live(), "인 프로세스가 있다(만든 세션인지는"), ("a2", None, "끝났는지 모른다")):
            with self.subTest(word):
                tmp = rig.tmp_dir(num)
                self.record_kept(rig.forgotten(num, purpose="계획", pid=pid, tmp=tmp), tmp,
                                 "qg 담당자의 것이 아니다(목적: 계획) · ", word)
                self.assertTrue((tmp / "x.txt").exists())

    def test_orphan_tmp_of_other_work_of_ended_creator_says_only_its_purpose(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        rig.forgotten("a1", purpose="계획", tmp=tmp)
        self.assertEqual(rig.sweep(), (0, ["남김 — 짝 임시 폴더: qg 담당자의 것이 아니다(목적: 계획): %s" % tmp]))

    def test_orphan_tmp_is_kept_when_shared(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        rig.agent("b1", purpose="구현", tmp=tmp)
        self.record_kept(rig.forgotten("a1", tmp=tmp), tmp, "agent-b1")
        self.assertTrue((tmp / "x.txt").exists())

    def test_record_without_worktree_and_tmp_is_dropped(self):
        rig = self.rig
        missing = rig.tmp_dir("a3")
        shutil.rmtree(str(missing))
        names = [rig.forgotten("a1"), rig.forgotten("a2", purpose="구현", pid=rig.live()),
                 rig.forgotten("a3", purpose="계획", tmp=missing)]
        self.assertEqual(rig.sweep(), (0, ["기록 뺌 — %s" % n for n in names]))
        for name in names:
            self.assertEqual(rig.owner_keys(name), [])
        self.assertEqual(rig.sweep(), (0, ["거둘 것 없음"]))

    def test_dry_run_names_what_is_left_over(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        rig.forgotten("a1", tmp=tmp)
        rig.forgotten("a2")
        before = rig.snapshot()
        self.assertEqual(rig.sweep("--dry-run"), (0, ["지울 것 — 임시 폴더 %s" % tmp, "뺄 기록 — agent-a1", "뺄 기록 — agent-a2"]))
        self.assertEqual(rig.snapshot(), before)

    def test_record_and_tmp_stay_while_registered_without_folder(self):
        # 디스크가 잠시 떨어진 것일 수 있다
        rig = self.rig
        tmp, other = rig.tmp_dir("a1"), rig.tmp_dir("b1")
        shutil.rmtree(str(rig.agent("a1", tmp=tmp)))
        named = rig.worktree(rig.t / "my-topic", "-b", "my-topic")
        rig.own(named, pid=rig.dead, tmp=other)
        shutil.rmtree(str(named))
        rc, out = rig.sweep()
        self.assertEqual((rc, len(out)), (0, 1), out)
        self.assertTrue((tmp / "x.txt").exists() and (other / "x.txt").exists())
        self.assertTrue(rig.owner_keys("agent-a1") and rig.owner_keys("my-topic"))

    def test_record_kept_when_a_half_removed_folder_is_left(self):
        # 본 체크아웃과 이름 붙인 워크트리의 안쪽
        rig = self.rig
        named = rig.worktree(rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "my-topic")
        for num, home in (("a1", rig.repo), ("a2", named)):
            with self.subTest(home=home.name):
                tmp = rig.tmp_dir(num)
                wt = home / ".claude" / "worktrees" / rig.forgotten(num, tmp=tmp, outer=home)
                (wt / "left").mkdir(parents=True)
                self.record_kept(wt.name, wt.name, "폴더만 남아 있다(%s)" % wt)
                self.assertTrue((tmp / "x.txt").exists())

    def test_record_dropped_when_the_folder_belongs_to_another_registration(self):
        # 같은 폴더 이름이 둘이면 git 은 뒤의 것에 숫자를 붙여 등록한다
        rig = self.rig
        first = rig.copy(rig.repo, "qg-base-x1")
        outer = rig.worktree(rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "my-topic")
        second = rig.copy(outer, "qg-base-x1", pid=rig.live())
        self.assertNotEqual(rig.owner_keys("qg-base-x11"), [])
        rig.git("worktree", "remove", first)
        rc, out = rig.sweep()
        self.assertEqual((rc, out[0], len(out)), (0, "기록 뺌 — qg-base-x1", 2), out)
        self.assertTrue(second.exists())
        self.assertNotEqual(rig.owner_keys("qg-base-x11"), [])

    def test_record_kept_when_tmp_cannot_be_followed(self):
        rig = self.rig
        for form in ("files/tmp/a1", "끊긴 링크", "읽을 수 없음"):
            with self.subTest(form):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                name = rig.forgotten("a1", tmp=form if form.startswith("files") else tmp)
                state = tmp.parents[3]
                if form == "끊긴 링크":
                    state.rename(rig.t / "떼어 낸 디스크")
                    state.symlink_to(rig.t / "없음")
                elif form == "읽을 수 없음":
                    state.chmod(0)
                    self.addCleanup(state.chmod, 0o755)
                self.record_kept(name, form if form.startswith("files") else tmp)

    def test_leftover_gone_elsewhere_is_not_a_failure(self):
        # hc 가 불리는 차례: 짝의 판정 · 지우기 직전
        for nth in (0, 1):
            for what in ("folder", "record", "both"):
                with self.subTest(what, nth=nth):
                    rig = self.rig = Rig(self)
                    tmp = rig.tmp_dir("a1")
                    name = rig.forgotten("a1", tmp=tmp)
                    rig.meanwhile(rig.without(name, tmp, what), nth=nth)
                    rc, out = rig.sweep()
                    self.assertEqual((rc, len(out)), (0, 1), out)
                    self.assertEqual(rig.owner_keys(name), [])
                    if what == "record":
                        self.assertTrue((tmp / "x.txt").exists())
                        self.assertTrue(out[0].startswith("남김") and out[0].endswith(": %s" % tmp), out)
                        self.assertIn("주인 기록이 먼저 없어", out[0])
                    else:
                        self.assertEqual(out, ["기록 뺌 — %s" % name if what == "folder" else "거둘 것 없음"])

    def test_worktree_gone_elsewhere_while_judging_is_not_a_failure(self):
        # hc 가 불리는 차례: 처음 판정 · 워크트리 직전
        for nth in (0, 1):
            with self.subTest(nth=nth):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                wt = rig.agent("a1", tmp=tmp)
                rig.meanwhile("git -C '%s' worktree remove '%s'" % (rig.repo, wt), nth=nth)
                self.assertEqual(rig.sweep(), (0, ["지움 — 임시 폴더 %s" % tmp, "기록 뺌 — agent-a1"]))

    def test_removals_are_told_as_they_happen(self):
        """도중에 끊겨도 이미 지운 것의 줄은 나와 있다. 끝까지 돈 거두기가 내는 줄은 같다."""
        rig = self.rig
        tmp, go = rig.tmp_dir("a1"), rig.t / "go"
        first, second, stays = rig.agent("a1", tmp=tmp), rig.agent("a2"), rig.agent("a3", purpose="구현")
        wait = "for _ in $(seq 1 300); do [ -e '%s' ] && break; sleep 0.1; done" % go
        for n in range(1, 12):   # 첫 워크트리와 그 짝이 없어진 뒤의 첫 부름에서 기다린다
            Path("%s.%d" % (rig.hc_ls, n)).write_text("if [ ! -e '%s' ] && [ ! -e '%s' ]; then %s; fi" % (first, tmp, wait), encoding="utf-8")
        p = subprocess.Popen([sys.executable, str(SCRIPTS / "reclaim.py"), "sweep", "--repo", str(rig.repo)],
                             env=rig.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for undo in (p.stderr.close, p.stdout.close, p.wait, p.kill):
            self.addCleanup(undo)
        told = b""
        want = "지움 — %s\n지움 — 임시 폴더 %s\n" % (first, tmp)
        while len(told) < len(want.encode("utf-8")) and select.select([p.stdout], [], [], 20)[0]:
            chunk = os.read(p.stdout.fileno(), 65536)
            if not chunk:
                break
            told += chunk
        self.assertEqual((told.decode("utf-8"), second.exists(), go.exists()), (want, True, False))
        go.write_text("", encoding="utf-8")
        out, err = p.communicate(timeout=90)
        self.assertEqual((p.returncode, err.decode("utf-8")), (0, ""))
        rest = out.decode("utf-8").splitlines()
        self.assertEqual(rest[0], "지움 — %s" % second)
        self.assertTrue(len(rest) == 2 and rest[1].startswith("남김 — ") and rest[1].endswith(": %s" % stays), rest)

    def test_reader_that_leaves_does_not_stop_the_removal(self):
        """읽는 쪽이 먼저 닫아도 시작한 정리는 짝과 기록까지 끝낸다."""
        rig = self.rig
        tmps = [rig.tmp_dir(n) for n in ("a1", "a2")]
        seats = [rig.agent(n, tmp=t) for n, t in zip(("a1", "a2"), tmps)]
        p = subprocess.Popen([sys.executable, str(SCRIPTS / "reclaim.py"), "sweep", "--repo", str(rig.repo)],
                             env=rig.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        p.stdout.close()
        p.stdout = None
        p.communicate(timeout=90)
        self.assertEqual([x.exists() for x in seats + tmps], [False] * 4)
        self.assertEqual([k for wt in seats for k in rig.owner_keys(wt.name)], [])

    def two_at_once(self):
        """진짜 `sweep` 둘을 겹쳐 돌린다 — 둘 다 남긴 것이 없다."""
        both = [subprocess.Popen([sys.executable, str(SCRIPTS / "reclaim.py"), "sweep", "--repo", str(self.rig.repo)],
                                 env=self.rig.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
                for _ in range(2)]
        said = [p.communicate(timeout=90) for p in both]
        self.assertEqual([(p.returncode, err) for p, (_o, err) in zip(both, said)], [(0, "")] * 2)
        self.assertEqual([l for out, _e in said for l in out.splitlines() if l.startswith("남김")], [])

    def test_two_sweeps_at_once_over_worktrees_with_copies_inside(self):
        rig = self.rig
        tmps, names = [], []
        for n in range(5):
            tmps.append(rig.tmp_dir("a%d" % n))
            wt = rig.agent("a%d" % n, tmp=tmps[-1])
            names += [wt.name] + [rig.copy(wt, "%s-x%d" % (kind, n), purpose=kind).name for kind in ("qg-base", "qg-head")]
        self.two_at_once()
        self.assertEqual(rig.registered(), [str(rig.repo)])
        self.assertEqual(os.listdir(str(rig.repo / ".claude" / "worktrees")), [])
        self.assertEqual([t for t in tmps if t.exists()], [])
        self.assertEqual([k for n in names for k in rig.owner_keys(n)], [])

    def test_two_sweeps_at_once(self):
        rig = self.rig
        for round_ in range(3):
            tmps, names = [], []
            for n in range(6):
                num = "%d%d" % (round_, n)
                tmps.append(rig.tmp_dir(num))
                for sub in range(20):
                    (tmps[-1] / ("d%d" % sub)).mkdir()
                    (tmps[-1] / ("d%d" % sub) / "x.txt").write_text("x", encoding="utf-8")
                names.append(rig.forgotten(num, tmp=tmps[-1]))
            self.two_at_once()
            self.assertEqual([t for t in tmps if t.exists()], [])
            self.assertEqual([k for n in names for k in rig.owner_keys(n)], [])

    def test_leftover_tmp_kept_when_a_session_enters_while_another_goes(self):
        rig = self.rig
        first, second = rig.tmp_dir("a1"), rig.tmp_dir("a2")
        rig.forgotten("a1", tmp=first)
        name = rig.forgotten("a2", tmp=second)
        rig.meanwhile(rig.session_in(second), nth=1)
        self.record_kept(name, second, "안에서 도는 세션")
        self.assertTrue((second / "x.txt").exists() and not first.exists())

    def test_leftover_tmp_kept_when_sessions_cannot_be_read_again(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        name = rig.forgotten("a1", tmp=tmp)
        rig.meanwhile("exit 1", nth=1)
        self.record_kept(name, tmp, "보이는 세션을 확인하지 못했다")
        self.assertTrue((tmp / "x.txt").exists())

    def test_leftover_tmp_kept_when_time_runs_out_before_its_removal(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        name = rig.forgotten("a1", tmp=tmp)
        rig.meanwhile("sleep 11", nth=1)
        out, _took = rig.python("print(*reclaim.sweep(sys.argv[2], budget_s=10), sep='\\n')")
        self.assertEqual(len(out), 1, out)
        self.assertTrue(out[0].startswith("남김") and "시간" in out[0] and out[0].endswith(": %s" % tmp), out)
        self.assertTrue((tmp / "x.txt").exists())
        self.assertNotEqual(rig.owner_keys(name), [])

    def test_record_kept_when_the_half_removed_folder_has_the_shorter_name(self):
        # 같은 폴더 이름이 등록에 이미 있으면 git 은 숫자를 붙여 등록한다
        rig = self.rig
        named = rig.worktree(rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "my-topic")
        rig.worktree(rig.repo / ".claude" / "worktrees" / "agent-a1", "--detach")
        tmp = rig.tmp_dir("a1")
        wt = rig.agent("a1", outer=named, tmp=tmp)
        self.assertNotEqual(rig.owner_keys("agent-a11"), [])
        (wt / "work.txt").write_text("아직", encoding="utf-8")
        shutil.rmtree(str(rig.repo / ".git" / "worktrees" / "agent-a11"))
        self.record_kept("agent-a11", "agent-a11", "폴더만 남아 있다(%s)" % wt)
        self.assertTrue((tmp / "x.txt").exists() and (wt / "work.txt").exists())

    def test_record_whose_name_only_ends_in_digits_is_dropped(self):
        # agent-a1 은 등록된 워크트리다 — agent-a12 가 남긴 것이 아니다
        rig = self.rig
        wt = rig.agent("a1", purpose="구현")
        name = rig.forgotten("a12")
        rc, out = rig.sweep()
        self.assertEqual(out[0], "기록 뺌 — %s" % name)
        self.assertTrue(wt.exists())
        self.assertEqual(rig.owner_keys(name), [])

    def test_values_in_records_cannot_make_lines_of_their_own(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        odd, outside = tmp.with_name("a1\n지움 — z"), rig.t / "b\u2028지움 — z"
        odd.mkdir()
        outside.mkdir()
        rig.agent("a1", tmp=odd)
        rig.agent("a2", purpose="x\n지움 — z")
        rig.forgotten("a3", purpose="x\r지움 — z", tmp=tmp)
        rig.forgotten("a4", tmp=outside)
        for args in (("--dry-run",), ()):
            rc, out = rig.sweep(*args)
            self.assertEqual([l for l in out if l.startswith("지움 — z")], [])
            self.assertEqual(sum("지움 — z" in l for l in out), 4, out)
        self.assertTrue((tmp / "x.txt").exists() and outside.exists() and not odd.exists())

    def test_reasons_given_to_a_caller_are_single_lines(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        wt = rig.agent("a1", purpose="x\n지움 — z", tmp=tmp)
        rig.own(rig.worktree(rig.t / "other", "--detach"), "구현", tmp="b\n지움 — z")
        out, _took = rig.python("scan = reclaim.Scan(sys.argv[2])\n"
                                "w = [i for i in scan.items if i['path'] == %r][0]\n"
                                "print(*reclaim.agent_reasons(scan, w), sep='\\n')\n"
                                "print(reclaim.tmp_reason(scan, 'agent-a1', %r))" % (str(wt), str(tmp)))
        self.assertEqual(len(out), 2, out)
        self.assertTrue(all("지움 — z" in line for line in out), out)

    def test_record_kept_when_it_changes_meanwhile(self):
        # a1 의 폴더를 판정하느라 hc 를 부르는 사이에 바뀐다. a2 는 폴더 없는 기록이다
        for what, change in (("이 이름으로 등록된 워크트리가 있다", "git worktree add -q --detach .claude/worktrees/agent-%s main"),
                             ("고쳐 씀", "git config devbrew.worktree.agent-%s.session 다른-세션")):
            with self.subTest(what):
                rig = self.rig = Rig(self)
                tmp = rig.tmp_dir("a1")
                names = [rig.forgotten("a1", tmp=tmp), rig.forgotten("a2")]
                rig.meanwhile("cd '%s' && %s && %s" % (rig.repo, change % "a1", change % "a2"), nth=0)
                rc, out = rig.sweep()
                self.assertEqual(rc, 0)
                self.assertTrue((tmp / "x.txt").exists(), out)
                for name in names:
                    self.assertNotEqual(rig.owner_keys(name), [])
                    self.assertNotIn("기록 뺌 — %s" % name, out)

    def test_record_kept_when_its_name_is_not_a_folder_name(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        for key, value in (("purpose", "qg 리뷰"), ("pid", str(rig.dead)), ("tmp", str(tmp))):
            rig.git("config", "devbrew.worktree.a/../b." + key, value)
        self.record_kept("a/../b", "a/../b")
        self.assertTrue((tmp / "x.txt").exists())


class RemoveTests(SweepCase):
    """`remove` — 리더가 담당자 하나의 최종 보고를 받고 부르는 자리."""

    def remove(self, wt, args="", before="", me=None):
        """(워크트리가 없어졌나, 줄들). before 는 읽은 뒤 · 지우기 앞에 도는 셸 글, me 는 부르는 세션의 프로세스 번호."""
        out, _took = self.rig.python(
            "import subprocess\nscan = reclaim.Scan(sys.argv[2])\n"
            "w = [i for i in scan.items if i['path'] == %r][0]\n"
            "subprocess.run(['bash', '-c', %r], check=True)\n"
            "done, lines = reclaim.remove(scan, w%s)\nprint(done, *lines, sep='\\n')" % (str(wt), before, args),
            env={"CLAUDE_PID": "" if me is None else str(me)})
        self.assertIn(out[0], ("True", "False"))
        self.assertEqual(out[0] == "False", wt.exists(), out)
        return out[0] == "True", out[1:]

    def gone(self, wt):
        return "git -C '%s' worktree remove '%s'" % (self.rig.repo, wt)

    def test_already_gone_is_not_a_failure(self):
        rig = self.rig
        wt = rig.agent("a1")
        self.assertEqual(self.remove(wt, before=self.gone(wt)), (True, ["기록 뺌 — agent-a1"]))
        self.assertEqual(rig.owner_keys("agent-a1"), [])
        for what, said in (("folder", ["기록 뺌 — agent-a1"]), ("both", []), ("record", None)):
            with self.subTest(what):
                tmp = rig.tmp_dir("a1")
                wt = rig.worktree(wt, "worktree-agent-a1")
                rig.own(wt, pid=rig.dead, tmp=tmp)
                ok, out = self.remove(wt, before="%s && %s" % (self.gone(wt), rig.without("agent-a1", tmp, what)))
                self.assertTrue(ok)
                self.assertEqual(rig.owner_keys("agent-a1"), [])
                if what == "record":
                    self.assertTrue(len(out) == 1 and "주인 기록이 먼저 없어" in out[0], out)
                    self.assertTrue(out[0].startswith("남김") and out[0].endswith(": %s" % tmp), out)
                else:
                    self.assertEqual(out, said)

    def test_already_gone_judges_the_pair_by_the_record(self):
        rig = self.rig
        done, plan, told = [rig.tmp_dir(n) for n in ("a1", "a2", "a3")]
        wt = rig.agent("a1", tmp=done)
        self.assertEqual(self.remove(wt, before=self.gone(wt)),
                         (True, ["지움 — 임시 폴더 %s" % done, "기록 뺌 — agent-a1"]))
        wt = rig.agent("a2", purpose="구현", tmp=plan)
        ok, out = self.remove(wt, before=self.gone(wt))
        self.assertTrue(ok and len(out) == 1 and out[0].startswith("남김 — 짝 임시 폴더: "), out)
        self.assertTrue((plan / "x.txt").exists())
        wt = rig.agent("a3", purpose="조사", pid=rig.live(), tmp=told)
        self.assertEqual(self.remove(wt, ", reported=True", before=self.gone(wt)),
                         (True, ["지움 — 임시 폴더 %s" % told, "기록 뺌 — agent-a3"]))

    def test_half_removed_by_another_is_kept(self):
        rig = self.rig
        wt = rig.agent("a1", tmp=rig.tmp_dir("a1"))
        ok, out = self.remove(wt, before="rm -r '%s'" % (rig.repo / ".git" / "worktrees" / "agent-a1"))
        self.assertEqual((ok, len(out)), (False, 1), out)
        self.assertIn("폴더만 남았다", out[0])
        self.assertNotEqual(rig.owner_keys("agent-a1"), [])

    def test_reported_covers_other_work_of_a_live_session(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        wt = rig.agent("a1", purpose="조사", pid=rig.live(), tmp=tmp)
        self.assertFalse(self.remove(wt)[0])
        self.assertEqual(self.remove(wt, ", reported=True"), (True, ["지움 — %s" % wt, "지움 — 임시 폴더 %s" % tmp]))

    def test_reported_opens_only_the_lock_of_the_calling_session(self):
        rig = self.rig
        wt = rig.agent("a1")
        me = rig.live()
        rig.lock(wt, me)
        for args, who in ((", reported=True", rig.live()), (", reported=True", None), ("", me)):
            with self.subTest(args=args, who=who):
                ok, out = self.remove(wt, args, me=who)
                self.assertIn("pid %d 인 프로세스가 있다(만든 세션인지는 확인하지 못했다)" % me, out[0])
        self.assertEqual(self.remove(wt, ", reported=True", me=me), (True, ["지움 — %s" % wt]))

    def test_own_lock_inside_is_kept(self):
        rig = self.rig
        wt = rig.agent("a1")
        me = rig.live()
        copy = rig.copy(wt, "qg-base-x1")
        rig.lock(copy, me)
        self.assertFalse(self.remove(wt, ", reported=True", me=me)[0])
        rig.git("worktree", "unlock", copy)
        first, inner = rig.agent("b0", outer=wt), rig.agent("b1", outer=wt)
        rig.lock(inner, me)
        self.assertFalse(self.remove(wt, ", reported=True", me=me)[0])
        self.assertTrue(copy.exists() and first.exists() and inner.exists())   # 하나가 남으면 아무것도 지우지 않는다

    def test_reported_removes_live_copies_inside(self):
        rig = self.rig
        me = rig.live()
        wt = rig.agent("a1", pid=me)
        copy = rig.copy(wt, "qg-base-x1", pid=me)
        self.assertEqual(self.remove(wt, ", reported=True", me=me), (True, ["지움 — %s" % copy, "지움 — %s" % wt]))

    def test_with_tmp_false_keeps_the_folder_and_its_record(self):
        rig = self.rig
        tmp, missing = rig.tmp_dir("a1"), rig.t / "없음"
        ok, out = self.remove(rig.agent("a1", tmp=tmp), ", with_tmp=False")
        self.assertTrue(ok and len(out) == 2, out)
        self.assertTrue(out[1].startswith("남김 — 짝 임시 폴더: ") and out[1].endswith(": %s" % tmp), out)
        self.assertTrue((tmp / "x.txt").exists())
        self.assertNotEqual(rig.owner_keys("agent-a1"), [])
        self.remove(rig.agent("a2", tmp=missing), ", with_tmp=False")
        self.assertEqual(rig.owner_keys("agent-a2"), [])

    def test_abandon_skips_only_the_keep_file(self):
        rig = self.rig = Rig(self, ignore=".claude/\ndevbrew-keep.txt\n")
        wt, other = rig.agent("a1"), rig.agent("a2")
        copy = rig.copy(other, "qg-base-x1")
        for folder in (wt, copy):
            (folder / "devbrew-keep.txt").write_text("질문을 남겼다\n", encoding="utf-8")
        self.assertIn("devbrew-keep.txt", self.remove(wt)[1][0])
        folder = rig.result(wt, findings="x")
        self.assertIn("거두지 않은 qg 결과", self.remove(wt, ", abandon=True")[1][0])
        (folder / "archived").write_text("", encoding="utf-8")
        self.assertEqual(self.remove(wt, ", abandon=True"), (True, ["지움 — %s" % wt]))
        self.assertIn("안쪽 워크트리 %s: " % copy, self.remove(other, ", abandon=True")[1][0])


class IgnoredLinesTests(unittest.TestCase):
    """`ignored_lines` — 지우기 전에 보일, git 이 무시하는 파일."""

    def setUp(self):
        self.rig = Rig(self, ignore="*.env\nnode_modules/\n")

    def lines(self, name, path):
        out, _took = self.rig.python("import json\nprint(json.dumps(reclaim.%s(reclaim.Path(%r))))" % (name, str(path)))
        return json.loads(out[0])

    def test_ignored_files_are_listed_by_folder(self):
        w = self.rig.repo
        (w / "node_modules").mkdir()
        for name in (".env", "비밀 값.env", 'q"b\\s.env', "node_modules/a", "node_modules/b"):
            (w / name).write_text("x", encoding="utf-8")
        self.assertEqual(sorted(self.lines("ignored_lines", w)),
                         sorted(["무시된 파일: .env", "무시된 파일: 비밀 값.env", '무시된 파일: q"b\\s.env',
                                 "무시된 파일: node_modules/"]))
        self.assertEqual(self.lines("dirty_lines", w), [])   # 섞으면 지우기가 막힌다

    def test_a_name_with_control_characters_stays_on_one_line(self):
        (self.rig.repo / "a\tb\n무시된 파일: c.env").write_text("x", encoding="utf-8")
        self.assertEqual(self.lines("ignored_lines", self.rig.repo), ["무시된 파일: a\\tb\\n무시된 파일: c.env"])

    def test_ignored_files_unread_is_said(self):
        for path in (self.rig.t / "home", self.rig.t / "nothing"):   # git 레포가 아니다 · 폴더가 없다
            with self.subTest(path):
                out = self.lines("ignored_lines", path)
                self.assertEqual(len(out), 1, out)
                self.assertIn("확인하지 못했다", out[0])
                self.assertIn(str(path), out[0])

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한 없는 폴더도 읽는다")
    def test_a_folder_git_could_not_open_is_said(self):
        w = self.rig.repo
        locked = w / "locked"
        locked.mkdir()
        for path in (w / ".env", locked / "s.env"):
            path.write_text("x", encoding="utf-8")
        self.addCleanup(locked.chmod, 0o755)
        locked.chmod(0)
        out = self.lines("ignored_lines", w)
        self.assertEqual((len(out), out[0]), (2, "무시된 파일: .env"), out)   # 읽은 것은 그대로 보인다
        self.assertIn("확인하지 못했다", out[1])
        self.assertIn("locked/", out[1])


class NotTargetTests(SweepCase):
    def test_unrecorded_agents_are_grouped(self):
        paths = [self.rig.agent(num, purpose=None) for num in ("a1", "a2", "a3")]
        rc, out = self.rig.sweep()
        self.assertEqual((rc, len(out)), (0, 1), out)
        self.assertTrue(out[0].startswith("남김 3개 — "), out)
        for path in paths:
            self.assertIn(str(path), out[0])
            self.assertTrue(path.exists())

    def test_budget_exhausted_keeps_and_says_so(self):
        rig = self.rig
        wt, tmp = rig.agent("a1", tmp=rig.tmp_dir("a1")), rig.tmp_dir("a2")
        name = rig.forgotten("a2", tmp=tmp)
        before = rig.snapshot()
        out, _took = rig.python("print(*reclaim.sweep(sys.argv[2], budget_s=0), sep='\\n')")
        self.assertEqual(rig.snapshot(), before)
        for what in (str(wt), name):
            lines = [l for l in out if l.endswith(": " + what)]
            self.assertEqual(len(lines), 1, out)
            self.assertTrue(lines[0].startswith("남김") and "시간" in lines[0], out)

    def test_sweep_does_not_touch_conductor_ledger(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        ledger = tmp.parents[2] / "machine.md"
        ledger.write_text("## 자원\n\n| 종류 | 자리 |\n|---|---|\n| tmp | %s |\n" % tmp, encoding="utf-8")
        before = (ledger.read_bytes(), ledger.stat().st_mtime_ns)
        rig.forgotten("a1", tmp=tmp)
        ledger.chmod(0)
        self.assertEqual(rig.sweep(), (0, ["지움 — 임시 폴더 %s" % tmp, "기록 뺌 — agent-a1"]))
        ledger.chmod(0o644)
        self.assertEqual((ledger.read_bytes(), ledger.stat().st_mtime_ns), before)

    def test_quality_gates_link_runs(self):
        rig = self.rig
        tmp = rig.tmp_dir("a1")
        wt, keep = rig.agent("a1", tmp=tmp), rig.agent("a2", purpose="구현")
        p = rig.run([sys.executable, "-I", "-X", "utf8", QG_SCRIPTS / "reclaim.py", "sweep", "--repo", rig.repo])
        self.assertEqual((p.returncode, p.stderr), (0, ""))
        self.assertEqual(p.stdout.splitlines()[:2], ["지움 — %s" % wt, "지움 — 임시 폴더 %s" % tmp])
        self.assertTrue(keep.exists() and not wt.exists() and not tmp.exists())

    def test_unignored_result_folder_is_named(self):
        rig = Rig(self, ignore="")
        self.rig = rig
        wt = rig.agent("a1")
        folder = rig.result(wt, result_md="## 판정\n")
        (folder / "archived").write_text("", encoding="utf-8")
        self.kept(wt, ".claude/quality-gates/", "무시")

    def test_named_and_suite_copies_are_never_removed(self):
        rig = self.rig
        named = rig.worktree(rig.repo / ".claude" / "worktrees" / "my-topic", "-b", "worktree-my-topic")
        suite = rig.worktree(rig.repo / ".claude" / "spec-distill" / "conductor" / "rm" / "merge-check" / "run-1" / "base", "--detach")
        elsewhere = rig.worktree(rig.t / "agent-a1", "-b", "worktree-agent-a1")
        for wt in (named, suite, elsewhere):
            rig.own(wt, pid=rig.dead)
        self.assertEqual(rig.sweep(), (0, ["거둘 것 없음"]))
        for wt in (named, suite, elsewhere):
            self.assertTrue(wt.exists())

    def test_dry_run_removes_nothing(self):
        rig = self.rig
        wt = rig.agent("a1")
        rig.lock(wt, rig.dead)
        keep = rig.agent("a2", purpose=None)
        os.utime(str(wt / "a.txt"), (1, 1))   # git status 가 색인을 고쳐 쓰고 싶어지는 상태
        before = rig.snapshot()
        rc, out = rig.sweep("--dry-run")
        self.assertEqual((rc, out), (0, ["지울 것 — %s" % wt, "남김 — 주인 기록이 없다: %s" % keep]))
        self.assertEqual(rig.snapshot(), before)

    def test_same_reason_is_one_line(self):
        a, b = self.rig.agent("a1", purpose=None), self.rig.agent("a2", purpose=None)
        self.assertEqual(self.rig.sweep(), (0, ["남김 2개 — 주인 기록이 없다: %s, %s" % (a, b)]))

    def test_unreadable_repo_is_rc4(self):
        for bad in (self.rig.t, self.rig.t / "없음"):
            p = self.rig.run([sys.executable, SCRIPTS / "reclaim.py", "sweep", "--repo", bad])
            self.assertEqual((p.returncode, p.stdout), (4, ""))
            self.assertIn("레포를 읽지 못했다", p.stderr)

    def test_unreadable_worktree_elsewhere_is_not_a_repo_failure(self):
        shut = self.rig.t / "shut"
        self.rig.worktree(shut / "in" / "agent-b1", "--detach")
        wt = self.rig.agent("a1")
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o755)
        self.kept(wt, "안쪽 워크트리를 확인하지 못했다")

    def test_repo_whose_list_cannot_be_resolved_is_rc4(self):
        rig = self.rig
        loop = rig.worktree(rig.t / "loop", "--detach")
        shutil.rmtree(str(loop))
        loop.symlink_to(loop)
        p = rig.run([sys.executable, SCRIPTS / "reclaim.py", "sweep", "--repo", rig.repo])
        self.assertEqual((p.returncode, p.stdout), (4, ""), p.stderr)
        self.assertNotIn("Traceback", p.stderr)

    def test_failure_on_one_keeps_the_report_of_the_rest(self):
        # 앞의 것을 지운 뒤, 뒤의 것의 잠금 파일이 읽을 수 없는 것으로 바뀐다
        wt, bad = self.rig.agent("a1"), self.rig.agent("a2")
        self.rig.lock(bad, self.rig.dead)
        lock = self.rig.repo / ".git" / "worktrees" / "agent-a2" / "locked"
        self.rig.meanwhile("rm '%s' && mkdir '%s'" % (lock, lock), nth=2)
        rc, out = self.rig.sweep()
        self.assertEqual(rc, 0)
        self.assertTrue(bad.exists())
        self.assertEqual(len(out), 2, out)
        self.assertEqual(out[0], "지움 — %s" % wt)
        self.assertTrue(out[1].startswith("남김 — ") and out[1].endswith(str(bad)), out)

    def test_record_that_cannot_be_dropped_is_named(self):
        wt = self.rig.agent("a1")
        (self.rig.repo / ".git" / "config.lock").write_text("", encoding="utf-8")
        out = self.removed(wt)
        self.assertEqual(len(out), 2, out)
        self.assertIn("워크트리는 지웠", out[1])
        self.assertIn("주인 기록", out[1])

    def test_output_does_not_depend_on_the_terminal_encoding(self):
        self.removed(self.rig.agent("a1"), env={"PYTHONIOENCODING": "ascii"})


if __name__ == "__main__":
    unittest.main()
