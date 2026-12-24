"""shared/workspace/reclaim.py 의 `sweep` — 남은 qg 담당자 워크트리와 qg 코드 사본을 가려 거둔다.

사용자 폴더를 지우는 코드라 조건마다 「그것 하나만 어긋난 것은 남는다」 를 명령줄 바깥에서 본다. sweep 은 레포 전체를
보므로 케이스마다 임시 레포를 새로 세운다(한 케이스의 워크트리를 다른 케이스가 지우지 않게). 가짜는 `hc` 하나다.
진짜 레포에는 닿지 않는다 — HOME · 전역 git 설정 · PATH 가 임시 폴더의 것이고 `--repo` 를 늘 임시 레포로 준다.
"""
import json
import os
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

    def own(self, wt, purpose="qg 리뷰", pid=None):
        p = self.run([sys.executable, SCRIPTS / "workspace.py", "own", "--worktree", wt,
                      "--purpose", purpose, "--pid", "" if pid is None else pid])
        self.case.assertEqual(p.returncode, 0, p.stderr)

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

    def python(self, code):
        """reclaim 을 읽은 새 파이썬에서 code 를 돌린다 — 명령줄에 없는 시간 제한을 줄 때 쓴다. (줄들, 걸린 초)."""
        start = time.monotonic()
        p = self.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import reclaim\n" + code,
                      SCRIPTS, self.repo])
        self.case.assertEqual((p.returncode, p.stderr), (0, ""))
        return p.stdout.splitlines(), time.monotonic() - start

    def agent(self, num, purpose="qg 리뷰", pid="죽은 번호", repo=None, outer=None):
        """끝난 qg 담당자의 워크트리. purpose 가 None 이면 주인 기록이 없고, pid 가 None 이면 pid 칸이 없다.
        repo 는 레포를 가리키는 다른 표기, outer 는 품을 워크트리."""
        repo = outer or repo or self.repo
        wt = repo / ".claude" / "worktrees" / ("agent-" + num)
        self.worktree(wt, "-b", "worktree-agent-" + num)
        if purpose is not None:
            # 주인을 적는 쪽은 디스크의 표기를 쓴다 — 다른 표기의 경로는 workspace.py own 이 받지 않는다
            self.own((outer or self.repo) / wt.relative_to(repo), purpose, self.dead if pid == "죽은 번호" else pid)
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

    def test_kept_empty_purpose(self):
        self.kept(self.rig.agent("a1", purpose=""), "qg 담당자의 것이 아니다")

    def test_kept_live_creator(self):
        self.kept(self.rig.agent("a1", pid=self.rig.live()), "만든 세션이 살아 있다")

    def test_kept_unknown_creator(self):
        self.kept(self.rig.agent("a1", pid=None), "끝났는지 모른다")

    def test_kept_live_lock_beats_dead_pid(self):
        wt = self.rig.agent("a1")
        self.rig.lock(wt, self.rig.live())
        self.kept(wt, "만든 세션이 살아 있다")

    def test_kept_live_pid_beats_dead_lock(self):
        wt = self.rig.agent("a1", pid=self.rig.live())
        self.rig.lock(wt, self.rig.dead)
        self.kept(wt, "만든 세션이 살아 있다")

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
        self.kept(wt, "만든 세션이 살아 있다")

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

    def test_copy_kept_live_creator(self):
        self.kept(self.rig.copy(self.outer, "qg-base-x1", pid=self.rig.live()), "만든 세션이 살아 있다")

    def test_copy_kept_unknown_creator(self):
        self.kept(self.rig.copy(self.outer, "qg-base-x1", pid=None), "끝났는지 모른다")

    def test_copy_kept_foreign_lock(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.git("worktree", "lock", "--reason", "손으로", wt)
        self.kept(wt, "Claude agent 잠금이 아니다")

    def test_copy_kept_live_lock_beats_dead_pid(self):
        wt = self.rig.copy(self.outer, "qg-base-x1")
        self.rig.lock(wt, self.rig.live())
        self.kept(wt, "만든 세션이 살아 있다")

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
        self.kept(rig.copy(self.outer, "qg-head-x1", oid, "qg-head"), "다른 브랜치에 없는 커밋")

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
        self.kept(wt, "커밋")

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
                self.kept(copy, "%s: 만든 세션이 살아 있다" % wt)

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
        self.assertTrue(line.startswith("남김 — 안쪽 워크트리 %s: 만든 세션이 살아 있다" % inner), line)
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
                self.assertIn("만든 세션이 살아 있다", out[0])

    def test_report_does_not_cover_an_agent_inside(self):
        rig = self.rig
        wt = rig.agent("a1")
        rig.agent("b1", outer=wt, pid=rig.live())
        out = self.reported(wt)
        self.assertEqual(len(out), 1, out)
        self.assertIn("만든 세션이 살아 있다", out[0])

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
                self.kept_after(wt, "git config devbrew.worktree.%s.pid %d" % (wt.name, live), "만든 세션이 살아 있다")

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


class NotTargetTests(SweepCase):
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
