"""`merge_pr.py <PR> --bump …` 가 도중에 실패하거나 다른 PR 이 끼어들었을 때. 임시 원격과 가짜 gh · ssh 로 돌린다."""
import glob
import os
import shutil
import subprocess
import time
import unittest

from release_fixture import CL_P, CL_Q, PJ_P, P_LOG, ReleaseCase, headings, released, sections, with_unreleased, write

MINE = "### Fixed\n- 내 수리"


class Failures(ReleaseCase):
    def setUp(self):
        super().setUp()
        self.repo.ready(1, "feature/a", "p", MINE)
        self.before = self.tips()

    def tips(self):
        """(로컬 끝, 원격 끝)."""
        return self.repo.rev(), self.repo.hub_rev("feature/a")

    def merge(self, code):
        got = self.repo.run("1", "--bump", "p=patch")
        self.assertEqual(got.returncode, code, got.stdout + got.stderr)
        self.assertNotIn("Traceback", got.stderr)
        return got

    def assertSays(self, got, *said):
        for text in said:
            self.assertIn(text, got.stdout + got.stderr)

    def test_failing_version_test_takes_the_commit_back(self):        # AC8
        r = self.repo
        r.on_main({CL_P: P_LOG.replace("1.0.0", "0.8.0")})            # main 에 이미 판을 건너뛴 자리가 있다
        r.open(1, "feature/a")
        self.before = self.tips()
        got = self.merge(1)
        self.assertEqual(self.tips(), self.before)
        self.assertEqual(r.git("status", "--porcelain"), "")
        self.assertRegex(got.stderr, r"(?m)^\s*✗ .+")

    def test_unreadable_commit_is_not_called_missing(self):
        # 옛 git(2.43)은 이력을 읽지 못해도 1 로 끝난다. 머리말(`error:`)은 언어 설정을 따라 바뀐다
        r, fake = self.repo, os.path.join(self.repo.root, "bin", "git")
        write(r.root, "bin/git", '''#!/bin/sh
if [ "$1 $2" = "merge-base --is-ancestor" ]; then
  if [ "$LC_ALL" = C ]; then echo "error: Could not read $3" >&2; else echo "오류: Could not read $3" >&2; fi
  exit 1
fi
exec "%s" "$@"
''' % shutil.which("git"))
        os.chmod(fake, 0o755)
        got = self.merge(3)
        os.remove(fake)
        self.assertSays(got, "Could not read " + r.hub_rev("main"))
        self.assertNotIn("들어 있지 않다", got.stderr)
        self.assertEqual(self.tips(), self.before)

    def test_what_the_user_did_while_checking_is_kept(self):
        # 뒤의 둘은 판 커밋이 고치지 않는 파일이다. 판 테스트가 읽으므로, 고친 채 돌리면 올릴 커밋을 본 것이 아니다
        for path, tool in ((CL_P, "ssh"), (PJ_P, "ssh"), (CL_P, "git"), (PJ_P, "git"),
                           (CL_Q, "gh"), ("shared/tests/test_changelog_integrity.sh", "gh")):
            with self.subTest(path, tool=tool):
                self.repo = r = self.new_repo()
                r.ready(1, "feature/a", "p", MINE)
                before, main, text = self.tips(), r.hub_rev("main"), r.read(path)
                r.meanwhile(tool, "echo '# 사용자의 글' >> " + path)     # 테스트 파일에 넣어도 도는 글이다
                got = r.run("1", "--bump", "p=patch")
                self.assertEqual(r.read(path), text + "# 사용자의 글\n", got.stdout + got.stderr)
                self.assertEqual((got.returncode, self.tips(), r.hub_rev("main")), (1, before, main))
                self.assertIn(path, got.stderr)
        with self.subTest("새 파일"):
            self.repo = r = self.new_repo()
            r.ready(1, "feature/a", "p", MINE)
            before, main = self.tips(), r.hub_rev("main")
            r.meanwhile("gh", "echo x > new.py")
            got = self.merge(1)
            self.assertEqual((self.tips(), r.hub_rev("main"), r.read("new.py")), (before, main, "x\n"))
            self.assertSays(got, "new.py")
        with self.subTest("새 커밋"):
            self.repo = r = self.new_repo()
            r.ready(1, "feature/a", "p", MINE)
            before, main = self.tips(), r.hub_rev("main")
            r.meanwhile("gh", "git commit -q --allow-empty -m 사용자의-커밋")
            got = self.merge(1)
            self.assertEqual(r.git("log", "-1", "--format=%s").strip(), "사용자의-커밋", got.stderr)
            self.assertEqual((r.rev("HEAD^"), r.hub_rev("feature/a"), r.hub_rev("main")), before + (main,))
            self.assertSays(got, before[0][:9], r.rev()[:9])
        with self.subTest("판이 이미 적힌 뒤의 새 커밋"):
            self.repo = r = self.new_repo()
            r.ready(1, "feature/a", "p", MINE)
            r.gh(merge="refuse")
            self.merge(1)
            r.gh(merge="ok")
            before, main = self.tips(), r.hub_rev("main")
            r.meanwhile("git", "git commit -q --allow-empty -m 사용자의-커밋")      # 들일 것이 없으면 git 은 거절하지 않는다
            got = self.merge(1)
            self.assertEqual((r.rev("HEAD^"), r.hub_rev("feature/a"), r.hub_rev("main")), before + (main,))
            self.assertSays(got, before[0][:9], r.rev()[:9])
        with self.subTest("버린 커밋"):
            self.repo = r = self.new_repo()
            r.ready(1, "feature/a", "p", MINE)
            kept = r.rev()
            r.write("bad.md", "x\n")
            r.commit("버릴 커밋")
            r.git("push", "-q", "origin", "HEAD:refs/heads/feature/a")
            before, main = self.tips(), r.hub_rev("main")
            r.meanwhile("gh", "git reset -q --hard HEAD^")
            got = self.merge(1)
            self.assertEqual((r.rev(), r.hub_rev("feature/a"), r.hub_rev("main")), (kept, before[1], main))
            self.assertSays(got, before[0][:9], kept[:9])
        with self.subTest("새 브랜치"):
            self.repo = r = self.new_repo()
            r.ready(1, "feature/a", "p", MINE)
            before, main = self.tips(), r.hub_rev("main")
            r.meanwhile("gh", "git switch -q -c feature/z")
            got = self.merge(1)
            self.assertEqual((r.rev("feature/a"), r.hub_rev("feature/a"), r.hub_rev("main")), before + (main,))
            self.assertEqual((r.rev("feature/z"), r.git("status", "--porcelain")), (before[0], ""))
            self.assertSays(got, "feature/a", "feature/z")

    def test_what_changed_while_version_tests_run_stops_the_merge(self):
        path = "plugins/q/a.md"       # 판 테스트의 결과를 바꾸지 않는 파일이다
        edit = "echo 사용자의 글 >> " + path
        for name, script in (("파일 고침", edit), ("새 커밋", edit + " && git commit -qam 사용자의-커밋"),
                             ("다른 브랜치", "git switch -q -c feature/z")):
            with self.subTest(name):
                self.repo = r = self.new_repo()
                r.ready(1, "feature/a", "p", MINE)
                before, main, text = self.tips(), r.hub_rev("main"), r.read(path)
                r.meanwhile("bash", script)
                got = self.merge(1)
                self.assertEqual((r.hub_rev("feature/a"), r.hub_rev("main")), (before[1], main))
                self.assertNotIn("판 테스트가 실패했다", got.stderr)
                if name == "파일 고침":
                    self.assertEqual((r.rev(), r.git("diff", "HEAD", "--name-only").split()), (before[0], [path]))
                    self.assertSays(got, path)
                else:               # 판 커밋 위에서 한 일이라 판 커밋도 남는다
                    made = r.rev("feature/a" if name == "다른 브랜치" else "HEAD^")
                    self.assertEqual((r.rev(made + "^"), r.git("status", "--porcelain")), (before[0], ""))
                    self.assertRegex(got.stderr, r"(?m)^.*%s.*되돌리지 않았다.*feature/a" % made[:9])
                if name == "새 커밋":
                    self.assertEqual(r.git("log", "-1", "--format=%s", "feature/a").strip(), "사용자의-커밋")
                    self.assertSays(got, r.rev()[:9])
                if name == "다른 브랜치":
                    self.assertEqual(r.git("branch", "--show-current").strip(), "feature/z")
                    self.assertSays(got, "feature/z")
                self.assertEqual(r.read(path), text + ("" if name == "다른 브랜치" else "사용자의 글\n"))

    def interrupt(self, *times, meanwhile=lambda: None):
        """`times` 가 하나씩 참이 될 때마다 `meanwhile` 을 하고 Ctrl-C 를 보낸다. 판 테스트가 치우지 않은 폴더가 없는지도 본다."""
        tmp = os.path.join(self.repo.root, "tmp")
        os.makedirs(tmp, exist_ok=True)
        run = self.repo.start("1", "--bump", "p=patch", TMPDIR=tmp)
        for reached in times:
            while not reached(tmp) and run.poll() is None:
                time.sleep(0.01)
            meanwhile()
            self.assertIsNone(run.poll())
            self.repo.ctrl_c(run)
        self.repo.go()
        said = "".join(run.communicate())
        self.assertNotEqual(run.returncode, 0, said)
        self.assertEqual(os.listdir(tmp), [])
        return said

    def in_version_test(self, tmp):
        """판 테스트가 제 폴더에서 돌고 있다."""
        return glob.glob(tmp + "/version-tests.*/*")

    def test_ctrl_c_before_push(self):
        r, hook = self.repo, ".git/hooks/post-merge"
        with self.subTest("판 테스트가 도는 동안"):
            said = self.interrupt(self.in_version_test)
            self.assertEqual(self.tips(), self.before, said)
            self.assertEqual(r.git("status", "--porcelain"), "")
        r.hold_checkout(CL_P)                   # plugin.json 을 쓴 뒤다
        with self.subTest("판 커밋을 들이는 동안"):
            said = self.interrupt(lambda tmp: r.reached("checkout"))
            self.assertEqual(self.tips(), self.before, said)
            self.assertEqual(r.git("status", "--porcelain"), "")
        r.write(".git/info/attributes", "")
        r.write(hook, "#!/bin/sh\nsleep 2\n")
        os.chmod(os.path.join(r.work, hook), 0o755)
        with self.subTest("커밋은 들어왔고 git merge 는 아직 돌아오지 않았다"):
            said = self.interrupt(lambda tmp: r.rev() != self.before[0])
            self.assertEqual(self.tips(), self.before, said)
            self.assertEqual(r.git("status", "--porcelain"), "")

    def test_taking_back_keeps_what_the_user_did_meanwhile(self):
        r = self.repo

        def edit():
            r.write(CL_P, "사용자의 글\n")

        with self.subTest("고친 파일"):
            self.interrupt(self.in_version_test, meanwhile=edit)
            self.assertEqual(r.read(CL_P), "사용자의 글\n")
        self.repo = r = self.new_repo()
        r.ready(1, "feature/a", "p", MINE)
        with self.subTest("새 커밋"):
            self.interrupt(self.in_version_test, meanwhile=lambda: (edit(), r.commit("사용자의 커밋")))
            self.assertEqual(r.git("log", "-1", "--format=%s").strip(), "사용자의 커밋")
        self.repo = r = self.new_repo()
        r.ready(1, "feature/a", "p", MINE)
        with self.subTest("새 브랜치"):
            said = self.interrupt(self.in_version_test, meanwhile=lambda: r.git("switch", "-q", "-c", "mine"))
            left = r.rev("feature/a")
            self.assertEqual((r.rev("mine"), r.rev("feature/a^")), (left, r.hub_rev("feature/a")))
            self.assertRegex(said, r"(?m)^.*%s.*되돌리지 않았다.*feature/a" % left[:9])

    def test_second_ctrl_c_does_not_cut_the_taking_back(self):
        r = self.repo
        said = self.interrupt(self.in_version_test, lambda tmp: r.reached("checkout"),
                              meanwhile=lambda: r.hold_checkout(CL_P))      # plugin.json 을 되돌린 뒤다
        self.assertEqual(self.tips(), self.before, said)
        self.assertEqual(r.git("status", "--porcelain"), "", said)

    def test_second_ctrl_c_does_not_cut_the_cleanup_after_push(self):
        r = self.repo
        r.ssh("hold")
        made = []
        said = self.interrupt(lambda tmp: r.reached("ssh.receiving"), lambda tmp: r.reached("ssh.asked"),
                              meanwhile=lambda: made.append(r.rev()))
        self.assertEqual(self.tips(), self.before, said)
        self.assertRegex(said, r"(?m)^.*%s.*되돌렸다" % made[0][:9])

    def test_ctrl_c_after_push_says_where_the_commit_is(self):
        r = self.repo
        r.gh(mergeable=["UNKNOWN"])
        with self.subTest("GitHub 을 기다리는 동안"):
            said = self.interrupt(lambda tmp: r.reached("gh.counting"))
            self.assertRegex(said, r"(?m)^.*%s.*PR 브랜치.*머지는 부르지 않았다" % r.hub_rev("feature/a")[:9])
        r.gh(mergeable=["MERGEABLE"], merge="hold")
        with self.subTest("머지를 부르는 동안"):
            said = self.interrupt(lambda tmp: r.reached("gh.merging"))
            self.assertRegex(said, r"(?m)^.*%s.*PR 브랜치.*머지를 불렀지만.*확인하지 못했다" % r.rev()[:9])

    def test_rejected_push_takes_the_commit_back(self):               # AC8
        self.repo.ssh("reject")
        got = self.merge(1)
        self.assertEqual(self.tips(), self.before)
        self.assertSays(got, "받지 않는다")

    def test_push_that_landed_goes_on(self):                          # AC8
        self.repo.ssh("landed")
        got = self.merge(0)
        self.assertEqual(self.repo.hub_version("p"), "1.0.2")
        self.assertEqual(got.stderr, "")

    def test_unreadable_remote_keeps_everything(self):                # AC8
        self.repo.ssh("blind")
        got = self.merge(3)
        self.assertEqual(self.repo.rev("HEAD^"), self.before[0])
        self.assertSays(got, self.before[0][:9], self.repo.rev()[:9])

    def test_someone_else_pushed(self):                               # AC8
        self.repo.ssh("other")
        got = self.merge(1)
        self.assertEqual(self.repo.rev("HEAD^"), self.before[0])
        theirs = self.repo.hub_rev("feature/a")
        self.assertNotIn(theirs, (self.before[0], self.repo.rev()))
        self.assertSays(got, self.repo.rev()[:9], theirs[:9])

    def test_commit_pushed_just_before_is_not_overwritten(self):     # AC8
        r, hook = self.repo, ".git/hooks/post-merge"
        r.write(hook, """#!/bin/sh
unset $(git rev-parse --local-env-vars)
cd ../hub.git && git update-ref refs/heads/feature/a \\
  "$(git commit-tree -p refs/heads/feature/a -m "남의 커밋" "refs/heads/feature/a^{tree}")"
""")
        os.chmod(os.path.join(r.work, hook), 0o755)
        got = self.merge(1)
        theirs = r.hub_rev("feature/a")
        self.assertEqual(r._git(r.hub, "log", "-1", "--format=%s", theirs).strip(), "남의 커밋")
        self.assertSays(got, r.rev()[:9], theirs[:9])

    def test_refused_merge_then_again(self):                          # AC9
        r = self.repo
        r.gh(merge="refuse")
        got = self.merge(1)
        left = r.hub_rev("feature/a")
        self.assertEqual((r.rev(), r.rev("HEAD^")), (left, self.before[0]))
        self.assertSays(got, "base branch policy", left[:9])
        r.gh(merge="ok")
        self.merge(0)
        self.assertEqual(r.hub_version("p"), "1.0.2")
        self.assertEqual(headings(r.hub_read(CL_P)), ["1.0.2", "1.0.1", "1.0.0"])

    def test_refused_then_main_moved(self):                           # AC9
        r = self.repo
        r.gh(merge="refuse")
        self.merge(1)
        r.on_main(released("p", "1.0.2", "### Fixed\n- 남의 수리"))
        r.open(1, "feature/a")
        r.gh(merge="ok")
        self.merge(0)
        self.assertEqual(r.hub_version("p"), "1.0.3")
        log = sections(r.hub_read(CL_P))
        self.assertIn("- 내 수리", log["1.0.3"])
        self.assertIn("- 남의 수리", log["1.0.2"])

    def test_refused_then_wrote_more(self):
        r = self.repo
        r.gh(merge="refuse")
        self.merge(1)
        r.write(CL_P, with_unreleased(r.read(CL_P), "### Fixed\n- 거절된 뒤의 수리"))
        r.commit("고침")
        r.open(1, "feature/a")
        self.assertEqual(headings(r.read(CL_P)), ["Unreleased", "1.0.1", "1.0.0"])
        lock = subprocess.run(["bash", "shared/tests/test_changelog_integrity.sh"], cwd=r.work, env=r.env,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
        self.assertEqual(lock.returncode, 0, lock.stdout)
        r.gh(merge="ok")
        self.merge(0)
        self.assertEqual(r.hub_version("p"), "1.0.2")
        self.assertEqual(headings(r.hub_read(CL_P)), ["1.0.2", "1.0.1", "1.0.0"])
        self.assertRegex(sections(r.hub_read(CL_P))["1.0.2"], "- 내 수리\n- 거절된 뒤의 수리\n")

    def test_waits_while_github_is_counting(self):
        self.repo.gh(mergeable=["UNKNOWN", "MERGEABLE"])
        self.merge(0)

    def test_merge_that_failed_but_merged_goes_on(self):
        self.repo.gh(merge="merges_but_fails")
        self.merge(0)
        self.assertEqual(self.repo.hub_version("p"), "1.0.2")

    def test_not_merged_is_not_success(self):                         # AC10
        self.repo.gh(merge="says_ok_but_open")
        got = self.merge(1)
        self.assertSays(got, "OPEN", self.repo.rev()[:9])

    def test_someone_slipped_in(self):                                # AC10
        r = self.repo
        r.gh(before_merge=released("q", "2.3.5", "### Fixed\n- 남의 수리"))
        got = self.merge(0)
        self.assertEqual((r.hub_version("p"), r.hub_version("q")), ("1.0.2", "2.3.5"))
        self.assertRegex(got.stderr, r"(?m)^.*\bp\b.*\b1\.0\.1\b.*\b1\.0\.2\b")
        self.assertSays(got, "끼어", "전체 테스트")

    def test_merged_but_unreadable_afterwards_is_still_success(self):
        self.repo.ssh("last")
        got = self.merge(0)
        self.assertEqual(self.repo.hub_version("p"), "1.0.2")
        self.assertSays(got, "머지됐다", "확인하지 못했다", "닿지 않는다")


if __name__ == "__main__":
    unittest.main()
