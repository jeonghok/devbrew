"""`merge_pr.py --sync` 의 종료 코드와 남은 커밋 · 파일. 임시 원격과 작업 레포에서 돌린다."""
import json
import os
import time
import unittest

from release_fixture import (CL_P, CL_Q, PJ_P, P_LOG, ReleaseCase, headings, manifest, released, version,
                             with_section, with_unreleased)

MINE = "### Fixed\n- 내 수리"
THEIRS = "### Fixed\n- 남의 수리"


def edited(text, **values):
    """`plugin.json` 의 맨 위 값을 바꾼 글."""
    return json.dumps(dict(json.loads(text), **values), ensure_ascii=False, indent=2) + "\n"


class SyncCommand(ReleaseCase):
    def on_branch(self, files, repo=None):
        """`feature/a` 를 만들어 파일을 커밋한 레포."""
        r = repo or self.repo
        r.branch("feature/a")
        for path, text in files.items():
            r.write(path, text)
        r.commit("고침")
        return r

    def assertDone(self, got):
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)

    def assertUntouched(self, repo, before, got, code=1):
        """끝 커밋이 그대로이고 합치는 중도 고친 파일도 없다."""
        self.assertEqual(got.returncode, code, got.stdout + got.stderr)
        self.assertEqual(repo.rev(), before)
        self.assertEqual(repo.git("status", "--porcelain"), "")
        self.assertFalse(os.path.exists(os.path.join(repo.work, ".git", "MERGE_HEAD")))

    def test_puts_this_branch_on_top_of_a_released_main(self):       # AC2
        r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        r.on_main(released("p", "1.0.2", THEIRS))
        self.assertDone(r.run("--sync"))
        self.assertEqual(headings(r.read(CL_P)), ["Unreleased", "1.0.2", "1.0.1", "1.0.0"])
        self.assertEqual(version(r, "p"), "1.0.2")
        self.assertEqual(r.git("rev-parse", "HEAD^2").strip(), r.rev("origin/main"))   # 합침 커밋
        self.assertNotEqual(r.hub_rev("main"), r.rev())                                # 올리지 않는다

    def test_mode_and_other_bytes_survive(self):                     # AC2
        r = self.repo
        r.branch("feature/a")
        path = os.path.join(r.work, CL_P)
        with open(path, "wb") as fh:
            fh.write(with_unreleased(P_LOG, MINE + " BYTE").encode("utf-8").replace(b"BYTE", b"\xff"))
        os.chmod(path, 0o755)
        r.commit("고침")
        r.on_main(released("p", "1.0.2", THEIRS))
        self.assertDone(r.run("--sync"))
        self.assertTrue(r.git("ls-tree", "HEAD", CL_P).startswith("100755 "))
        with open(path, "rb") as fh:
            text = fh.read()
        self.assertIn(b" \xff\n", text)
        self.assertIn(b"## [1.0.2]", text)

    def test_twice_is_the_same(self):                                # AC2
        r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)})
        r.on_main(released("p", "1.0.2", THEIRS))
        self.assertDone(r.run("--sync"))
        once = r.rev()
        self.assertDone(r.run("--sync"))
        self.assertEqual(r.rev(), once)

    def test_untouched_plugin_follows_main(self):                    # AC2
        r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)})
        r.on_main(released("q", "2.3.5", THEIRS))
        self.assertDone(r.run("--sync"))
        self.assertEqual(r.read(CL_Q), r.git("show", "origin/main:" + CL_Q))

    def stacked(self, below, above):
        """feature/a 위에 쌓은 feature/b. 둘 다 --sync 한 뒤 a 가 1.0.3 으로 나가 갈라진 자리가 둘이다."""
        r = self.on_branch(below, self.new_repo())
        r.branch("feature/b", "feature/a")
        for path, text in above.items():
            r.write(path, text)
        r.commit("뒤 PR")
        r.on_main(released("p", "1.0.2", THEIRS))
        for name in ("feature/a", "feature/b"):
            r.git("checkout", "-q", name)
            self.assertDone(r.run("--sync"))
        r.git("checkout", "-q", "feature/a")
        r.write(CL_P, r.read(CL_P).replace("## [Unreleased]", "## [1.0.3] — 2026-02-02"))
        r.write(PJ_P, edited(r.read(PJ_P), version="1.0.3"))
        r.commit("1.0.3")
        r.git("checkout", "-q", "--detach", "origin/main")
        r.git("merge", "-q", "--no-ff", "-m", "앞 PR 머지", "feature/a")
        r.git("push", "-q", "origin", "HEAD:main")
        r.git("checkout", "-q", "feature/b")
        self.assertEqual(len(r.git("merge-base", "--all", "HEAD", "origin/main").split()), 2)
        return r

    def test_items_of_the_branch_below_are_not_carried_again(self):  # AC2
        r = self.stacked({CL_P: with_unreleased(P_LOG, "### Fixed\n- 앞 PR")},
                         {CL_P: with_unreleased(P_LOG, "### Fixed\n- 앞 PR\n- 뒤 PR")})
        self.assertDone(r.run("--sync"))
        text = r.read(CL_P)
        self.assertEqual(headings(text), ["Unreleased", "1.0.3", "1.0.2", "1.0.1", "1.0.0"])
        self.assertEqual((text.count("- 앞 PR"), text.count("- 뒤 PR")), (1, 1))
        self.assertLess(text.index("- 뒤 PR"), text.index("## [1.0.3]"))
        self.assertEqual(version(r, "p"), "1.0.3")

    def test_json_value_of_the_branch_below(self):                   # AC3 · AC4
        first = manifest("p", "1.0.1")
        below = {CL_P: with_unreleased(P_LOG, "### Fixed\n- 앞 PR"), PJ_P: edited(first, description="앞 PR 의 설명")}
        with self.subTest("그대로 둠"):
            r = self.stacked(below, {"plugins/p/a.md": "x\n"})
            self.assertDone(r.run("--sync"))
            self.assertEqual(r.read(PJ_P), r.git("show", "origin/main:" + PJ_P))
        with self.subTest("처음 값으로 되돌림"):
            r = self.stacked(below, {PJ_P: first})
            before = r.rev()
            got = r.run("--sync")
            self.assertUntouched(r, before, got)
            self.assertIn(PJ_P, got.stderr)
            self.assertIn("description", got.stderr)

    def test_old_way_branch_becomes_new_way(self):                   # AC3
        for main in ("1.0.1", "1.0.2"):
            with self.subTest(main=main):
                r = self.on_branch({
                    CL_P: with_section(P_LOG, "## [1.0.2] — 2026-02-03", MINE),
                    PJ_P: edited(manifest("p", "1.0.2"), description="고친 설명")}, self.new_repo())
                if main != "1.0.1":
                    r.on_main(released("p", main, THEIRS))
                self.assertDone(r.run("--sync"))
                self.assertEqual(version(r, "p"), main)
                self.assertEqual(headings(r.read(CL_P))[0], "Unreleased")
                self.assertIn("- 내 수리", r.read(CL_P))
                self.assertEqual(json.loads(r.read(PJ_P))["description"], "고친 설명")
                self.assertEqual(r.git("status", "--porcelain"), "")

    def test_plugin_json_keeps_both_sides(self):                     # AC3
        # 안쪽에도 `version` 이 있는 값을 둔다 — 맞추는 것은 맨 위의 판뿐이다
        r = self.on_branch({PJ_P: edited(manifest("p", "1.0.1"), description="고친 설명", mcp={"version": "9"})})
        r.on_main({PJ_P: edited(manifest("p", "1.0.2"), author={"name": "남"})})
        self.assertDone(r.run("--sync"))
        self.assertEqual(json.loads(r.read(PJ_P)), {
            "name": "p", "description": "고친 설명", "version": "1.0.2", "author": {"name": "남"},
            "mcp": {"version": "9"}})

    def test_version_line_alone_changes(self):                       # AC3
        text = '{"mcp": {"version": "1.0.2"},\n "name": "p", "version" : "1.0.2", "description": "고친 설명"}\n'
        r = self.on_branch({PJ_P: text})
        self.assertDone(r.run("--sync"))
        self.assertEqual(r.read(PJ_P), text.replace('"version" : "1.0.2"', '"version" : "1.0.1"'))

    def test_same_json_value_changed_twice_stops(self):              # AC4
        r = self.on_branch({PJ_P: edited(manifest("p", "1.0.1"), description="내 설명")})
        r.on_main({PJ_P: edited(manifest("p", "1.0.2"), description="남의 설명")})
        before = r.rev()
        got = r.run("--sync")
        self.assertUntouched(r, before, got)
        self.assertIn(PJ_P, got.stderr)

    def test_broken_plugin_json_stops(self):                         # AC4
        for whose, moved in (("이 브랜치", False), ("이 브랜치", True), ("origin/main", True)):
            with self.subTest(whose=whose, moved=moved):
                broken = whose == "이 브랜치"
                r = self.on_branch({PJ_P: "{\n" if broken else edited(manifest("p", "1.0.1"), description="내 설명")},
                                   self.new_repo())
                if moved:
                    r.on_main({"plugins/q/a.md": "x\n"} if broken else {PJ_P: "{\n"})
                before = r.rev()
                got = r.run("--sync")
                self.assertUntouched(r, before, got)
                self.assertRegex(got.stderr, PJ_P + " — " + whose)
                self.assertNotIn("직접 합쳐", got.stderr)     # 합쳐서 풀리는 일이 아니다

    def test_other_conflict_is_undone(self):                         # AC4
        r = self.on_branch({"plugins/p/a.md": "내 것\n", CL_P: P_LOG.replace("- 하나", "- 하나 고침")})
        r.on_main(dict(released("p", "1.0.2", THEIRS), **{"plugins/p/a.md": "남의 것\n"}))
        before = r.rev()
        got = r.run("--sync")
        self.assertUntouched(r, before, got)
        self.assertIn("plugins/p/a.md", got.stderr)
        self.assertIn(CL_P, got.stderr)

    def test_conflict_without_a_file_name_says_why(self):            # AC4
        # 스크립트가 푸는 파일이 함께 충돌해도 이름 없는 충돌이 묻히지 않는다
        json_too = {PJ_P: edited(manifest("p", "1.0.1"), description="고친 설명")}
        for name, mine, theirs in (("혼자", {}, {}),
                                   ("CHANGELOG 도", {CL_P: with_unreleased(P_LOG, MINE)}, released("p", "1.0.2", THEIRS)),
                                   ("plugin.json 도", json_too, {PJ_P: manifest("p", "1.0.2")})):
            with self.subTest(name):
                r = self.new_repo()
                r.on_main({"d/a": "하나\n둘\n셋\n", "d/b": "넷\n다섯\n여섯\n"})
                r.git("fetch", "-q", "origin")
                r.branch("feature/a")
                for old, new in (("d/a", "e/a"), ("d/b", "g/b")):       # 폴더 하나를 둘로 나눠 옮긴다
                    os.makedirs(os.path.join(r.work, os.path.dirname(new)))
                    r.git("mv", old, new)
                for path, text in mine.items():
                    r.write(path, text)
                r.commit("나눠 옮김")
                r.on_main(dict(theirs, **{"d/new": "x\n"}))
                before = r.rev()
                got = r.run("--sync")
                self.assertUntouched(r, before, got)
                self.assertRegex(got.stderr, r"CONFLICT \(directory rename split\).* d ")
                for path in mine:       # 풀 수 있는 파일은 말하지 않는다
                    self.assertNotIn(path, got.stderr)

    def test_file_renamed_differently_on_both_sides_stops(self):     # AC4
        r = self.repo
        r.on_main({"d.md": "하나\n둘\n셋\n"})
        r.git("fetch", "-q", "origin")
        r.branch("feature/a")
        r.git("mv", "d.md", "e.md")
        r.commit("옮김")
        os.remove(os.path.join(r.other, "d.md"))
        r.on_main({"f.md": "하나\n둘\n셋\n"})
        before = r.rev()
        got = r.run("--sync")
        self.assertUntouched(r, before, got)
        self.assertNotIn("Traceback", got.stderr)
        self.assertRegex(got.stderr, r"(?m)^\s*d\.md, e\.md, f\.md — 충돌")

    def test_conflict_git_does_not_explain_stops(self):
        # 충돌이라고 끝나면서(1) 파일 이름도 `CONFLICT` 알림도 내지 않는 git
        r = self.on_branch({"plugins/p/a.md": "x\n"})
        r.on_main({"plugins/q/a.md": "x\n"})
        before = r.rev()
        r.git_merge_tree("%s\\0\\0001\\0d\\0Directory split\\0처음 보는 알림\\n\\0" % r.rev("HEAD^{tree}"), 1)
        got = r.run("--sync")
        self.assertUntouched(r, before, got, code=3)
        self.assertNotIn("Traceback", got.stderr)
        self.assertIn("처음 보는 알림", got.stderr)

    def test_file_git_merged_by_itself_is_not_a_conflict(self):
        lines = "하나\n둘\n셋\n넷\n다섯\n"
        self.repo.on_main({"plugins/p/a.md": lines})
        self.repo.git("fetch", "-q", "origin")
        r = self.on_branch({"plugins/p/a.md": "내 것\n" + lines, CL_P: with_unreleased(P_LOG, MINE)})
        r.on_main(dict(released("p", "1.0.2", THEIRS), **{"plugins/p/a.md": lines + "남의 것\n"}))
        self.assertDone(r.run("--sync"))
        self.assertEqual(r.read("plugins/p/a.md"), "내 것\n" + lines + "남의 것\n")
        self.assertEqual(headings(r.read(CL_P))[:2], ["Unreleased", "1.0.2"])

    def test_nothing_is_written_when_only_some_conflicts_can_be_solved(self):     # AC4
        r = self.on_branch({"plugins/p/a.md": "내 것\n", CL_P: with_unreleased(P_LOG, MINE)})
        r.on_main(dict(released("p", "1.0.2", THEIRS), **{"plugins/p/a.md": "남의 것\n"}))

        def state():
            # 썼다가 되돌린 것도 드러나게 고친 때를 함께 본다
            return r.git("ls-files", "-s"), [(path, r.read(path), os.stat(os.path.join(r.work, path)).st_mtime_ns)
                                             for path in ("plugins/p/a.md", CL_P, PJ_P)]
        before, was = r.rev(), state()
        got = r.run("--sync")
        self.assertUntouched(r, before, got)
        self.assertEqual(state(), was)
        self.assertIn("plugins/p/a.md", got.stderr)
        self.assertNotIn(CL_P, got.stderr)

    def test_edited_past_section_survives(self):                     # AC4
        r = self.on_branch({CL_P: with_unreleased(P_LOG.replace("- 하나", "- 하나 고침"), MINE)})
        r.on_main({"plugins/q/a.md": "x\n"})
        self.assertDone(r.run("--sync"))
        self.assertIn("- 하나 고침", r.read(CL_P))

    def test_stops_before_touching_anything(self):
        def edit(r):
            r.write("plugins/p/a.md", "고침\n")

        def add(r):
            r.write("new.py", "x\n")

        cases = (("고친 파일", edit, "plugins/p/a.md"), ("추가하지 않은 파일", add, "new.py"),
                 ("main 위", lambda r: r.git("checkout", "-q", "main"), "main"),
                 ("떨어진 HEAD", lambda r: r.git("checkout", "-q", "--detach"), ""))
        for name, prepare, said in cases:
            with self.subTest(name):
                r = self.new_repo()
                r.branch("feature/a")
                r.on_main({"plugins/q/a.md": "x\n"})
                prepare(r)
                before, status = r.rev(), r.git("status", "--porcelain")
                got = r.run("--sync")
                self.assertEqual(got.returncode, 1, got.stderr)
                self.assertIn(said, got.stderr)
                self.assertEqual((r.rev(), r.git("status", "--porcelain")), (before, status))

    def test_file_edited_meanwhile_is_kept(self):
        # 합칠 것이 있는 때와 main 이 그대로라 판 파일만 고쳐 쓰는 때, 저마다 받는 동안과 들이기 바로 앞
        for moved, tool in ((True, "ssh"), (True, "git"), (False, "ssh"), (False, "git")):
            for path in (CL_P, PJ_P):
                with self.subTest(moved=moved, tool=tool, path=path):
                    r = self.on_branch(released("p", "1.0.2", MINE), self.new_repo())
                    r.git("config", "merge.autostash", "true")       # 켜 두면 git 이 거절하지 않고 고친 글을 치운다
                    if moved:
                        r.on_main(released("p", "1.0.3", THEIRS))
                    before, text = r.rev(), r.read(path)
                    r.meanwhile(tool, "echo 사용자의 글 >> " + path)
                    got = r.run("--sync")
                    self.assertEqual(r.read(path), text + "사용자의 글\n", got.stdout + got.stderr)
                    self.assertEqual((got.returncode, r.rev()), (1, before))
                    self.assertEqual(r.git("diff", "HEAD", "--name-only").split(), [path])
                    self.assertIn(path, got.stderr)
        with self.subTest("새로 만들 커밋이 없다"):
            r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)}, self.new_repo())
            before = r.rev()
            r.meanwhile("ssh", "echo x >> plugins/p/a.md")
            got = r.run("--sync")
            self.assertEqual((got.returncode, r.rev()), (1, before), got.stdout + got.stderr)
            self.assertIn("plugins/p/a.md", got.stderr)
            self.assertEqual(r.read("plugins/p/a.md"), "# 처음\nx\n")

    def test_commit_dropped_while_fetching_does_not_come_back(self):
        for moved in (True, False):         # False 면 새로 만들 커밋이 없다
            with self.subTest(moved=moved):
                r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)}, self.new_repo())
                kept = r.rev()
                r.write("bad.md", "x\n")
                r.commit("버릴 커밋")
                dropped = r.rev()
                if moved:
                    r.on_main(released("p", "1.0.2", THEIRS))
                r.meanwhile("ssh", "git reset -q --hard HEAD^")
                got = r.run("--sync")
                self.assertUntouched(r, kept, got)
                self.assertIn(dropped[:9], got.stderr)
                self.assertIn(kept[:9], got.stderr)

    def test_branch_switched_while_fetching(self):
        for name, switch in (("main", "git switch -q main"), ("feature/z", "git switch -q -c feature/z")):
            with self.subTest(name):
                r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)}, self.new_repo())
                r.on_main(released("p", "1.0.2", THEIRS))
                before, main = r.rev(), r.rev("main")
                r.meanwhile("ssh", switch)
                got = r.run("--sync")
                self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
                self.assertEqual((r.rev("feature/a"), r.rev("main")), (before, main))
                self.assertEqual(r.rev(), main if name == "main" else before)
                self.assertEqual(r.git("status", "--porcelain"), "")
                self.assertRegex(got.stderr, "feature/a.*" + name)

    def test_ctrl_c_while_landing_does_not_cut_it(self):
        r = self.on_branch({"plugins/q/README.md": "x\n"})
        r.on_main({"plugins/p/a.md": "x\n", "shared/s.py": "x\n"})
        before = r.rev()
        r.hold_checkout("shared/s.py")          # plugins/p/a.md 를 쓴 뒤다
        run = r.start("--sync")
        while not r.reached("checkout") and run.poll() is None:
            time.sleep(0.01)
        self.assertIsNone(run.poll())
        r.ctrl_c(run)
        r.go()
        said = "".join(run.communicate())
        self.assertNotEqual(run.returncode, 0, said)
        self.assertEqual(r.git("status", "--porcelain"), "", said)
        self.assertEqual(r.rev("HEAD^"), before)
        self.assertIn(r.rev()[:7], said)

    def test_merge_already_in_progress_is_left_alone(self):
        r = self.on_branch({"plugins/p/a.md": "내 것\n"})
        r.on_main({"plugins/p/a.md": "남의 것\n"})
        r.git("fetch", "-q", "origin")
        r.git("merge", "-q", "--no-commit", "-s", "ours", "origin/main")     # 고친 파일은 없고 합치는 중이다
        got = r.run("--sync")
        self.assertEqual(got.returncode, 1, got.stderr)
        self.assertEqual(r.rev("MERGE_HEAD"), r.rev("origin/main"))

    def test_merge_that_fails_halfway_names_what_is_left(self):
        r = self.on_branch({"plugins/q/a.md": "x\n"})
        r.on_main({"shared/s.py": "x\n", "plugins/p/new.md": "x\n"})
        shared = os.path.join(r.work, "shared")
        os.chmod(shared, 0o555)         # git 이 새 파일을 쓴 뒤 여기서 실패한다
        self.addCleanup(os.chmod, shared, 0o755)
        before = r.rev()
        got = r.run("--sync")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertEqual(r.rev(), before)
        self.assertEqual(r.git("status", "--porcelain"), "?? plugins/p/new.md\n")
        self.assertIn("plugins/p/new.md", got.stderr)

    def test_ignored_file_in_the_way_is_kept(self):
        for mine, added in (("local.cfg", "local.cfg"), ("local", "local/x.cfg"), ("local/x.cfg", "local")):
            with self.subTest(mine=mine, added=added):
                r = self.on_branch({".gitignore": "/local*\n", "plugins/p/a.md": "내 것\n"}, self.new_repo())
                r.write(mine, "사용자의 것\n")
                r.on_main({added: "main 의 것\n", "plugins/p/a.md": "남의 것\n"})
                before = r.rev()
                got = r.run("--sync")
                self.assertUntouched(r, before, got)
                self.assertIn(mine, got.stderr)
                self.assertEqual(r.read(mine), "사용자의 것\n")

    def test_file_this_branch_stopped_tracking_is_not_in_the_way(self):
        r = self.repo
        r.branch("feature/a")
        r.write(".gitignore", "/plugins/q/a.md\n")
        r.git("rm", "-q", "--cached", "plugins/q/a.md")
        r.commit("추적을 그만둠")
        r.on_main({"plugins/p/a.md": "x\n"})
        self.assertDone(r.run("--sync"))
        self.assertEqual(r.read("plugins/q/a.md"), "# 처음\n")

    def test_unknown_default_branch(self):
        r = self.on_branch({"plugins/p/a.md": "x\n"})
        r.git("remote", "set-head", "origin", "-d")
        r.git("config", "remote.origin.followRemoteHEAD", "never")    # 새 git 은 fetch 하며 스스로 세운다
        before = r.rev()
        got = r.run("--sync")
        self.assertUntouched(r, before, got, code=3)
        self.assertIn("git remote set-head origin -a", got.stderr)

    def test_runs_from_a_subfolder(self):
        r = self.on_branch({CL_P: with_unreleased(P_LOG, MINE)})
        r.on_main(released("p", "1.0.2", THEIRS))
        self.assertDone(r.run("--sync", cwd="plugins/p"))
        self.assertEqual(headings(r.read(CL_P))[:2], ["Unreleased", "1.0.2"])

    def test_wrong_calls(self):
        for args in ((), ("--sync", "5"), ("--sync", "--bump", "p=patch"), ("--bump", "p=patch"),
                     ("5", "--bump", "p=big"), ("5", "--bump", "p=minor", "--bump", "p=patch")):
            with self.subTest(args):
                got = self.repo.run(*args)
                self.assertEqual(got.returncode, 2, got.stdout + got.stderr)


if __name__ == "__main__":
    unittest.main()
