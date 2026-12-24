"""`merge_pr.py <PR> --bump …` 의 종료 코드와 원격 main. 임시 원격과 가짜 gh 로 돌린다."""
import datetime
import os
import unittest

from plugin_version import bump, changed_plugins
from release_fixture import (CL_P, CL_Q, PJ_P, P_LOG, Q_LOG, ReleaseCase, headings, manifest, released, sections,
                             with_unreleased)

MINE = "### Fixed\n- 내 수리"


class Bump(unittest.TestCase):
    def test_lower_parts_go_back_to_zero(self):
        self.assertEqual([bump("1.2.3", part) for part in ("major", "minor", "patch")], ["2.0.0", "1.3.0", "1.2.4"])


class Merge(ReleaseCase):
    def assertDone(self, got):
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)

    def opened(self, files, main=None):
        """파일을 고친 `feature/a` 를 맞춰 올리고 PR 1 을 연 새 레포. main 은 그 앞에 원격 main 에 넣을 파일이다."""
        r = self.new_repo()
        if main:
            r.on_main(main)
        r.branch("feature/a")
        for path, text in files.items():
            r.write(path, text)
        r.commit("고침")
        r.open(1, "feature/a")
        return r

    def assertStops(self, r, *bumps, said):
        """1 로 끝나고, 로컬과 원격이 부르기 전 그대로이고, 이유에 `said` 가 있다."""
        def state():
            return r.rev(), r.git("status", "--porcelain"), r.hub_rev("feature/a"), r.hub_rev("main")
        before = state()
        got = r.run("1", *[arg for one in bumps for arg in ("--bump", one)])
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertEqual(state(), before)
        self.assertNotIn("Traceback", got.stderr)
        for text in said:
            self.assertIn(text, got.stderr)
        return got

    def test_two_branches_merge_one_after_another(self):              # AC1
        r = self.repo
        for name, body in (("feature/a", "### Fixed\n- 첫째"), ("feature/b", "### Fixed\n- 둘째")):
            r.branch(name)                                            # 둘 다 같은 main 에서 갈라진다
            r.write(CL_P, with_unreleased(r.read(CL_P), body))
            r.write("plugins/p/%s.md" % name[-1], "x\n")
            r.commit("고침")
        days = [datetime.date.today().isoformat()]
        for number, name in ((1, "feature/a"), (2, "feature/b")):
            r.git("switch", "-q", name)
            r.open(number, name)
            self.assertDone(r.run(str(number), "--bump", "p=patch"))
        self.assertEqual(r.hub_version("p"), "1.0.3")
        self.assertEqual(headings(r.hub_read(CL_P)), ["1.0.3", "1.0.2", "1.0.1", "1.0.0"])
        days.append(datetime.date.today().isoformat())               # 도는 사이 날이 바뀔 수 있다
        self.assertIn(r.hub_read(CL_P).split("\n## ")[1].splitlines()[0], ["[1.0.3] — " + day for day in days])
        self.assertIn("- 둘째", sections(r.hub_read(CL_P))["1.0.3"])
        self.assertIn("- 첫째", sections(r.hub_read(CL_P))["1.0.2"])

    def test_main_moved_after_sync(self):                             # AC5
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        r.on_main({"plugins/q/a.md": "x\n"})
        self.assertStops(r, "p=patch", said=["--sync", "전체 테스트"])

    def test_pr_must_be_this_branch(self):
        def ahead(r):
            r.write("plugins/p/a.md", "더\n")
            r.commit("올리지 않은 커밋")

        def other_branch(r):
            r.git("push", "-q", "origin", "HEAD:refs/heads/feature/b")
            r.pr(1, "feature/b")

        cases = (("닫힘", lambda r: r.pr(1, "feature/a", state="CLOSED"), "CLOSED"),
                 ("다른 레포", lambda r: r.pr(1, "feature/a", isCrossRepository=True), "다른 레포"),
                 ("다른 브랜치", other_branch, "feature/b"),
                 ("다른 곳으로 감", lambda r: r.pr(1, "feature/a", baseRefName="dev"), "dev"),
                 ("끝 커밋이 다름", ahead, "끝 커밋"))
        for name, prepare, said in cases:
            with self.subTest(name):
                r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
                prepare(r)
                self.assertStops(r, "p=patch", said=[said])

    def test_dirty_or_unadded_file_stops(self):
        for path in ("plugins/p/a.md", "new.py"):
            with self.subTest(path):
                r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/b.md": "x\n"})
                r.write(path, "고침\n")
                self.assertStops(r, "p=patch", said=[path])

    def test_missing_bump_names_plugin_and_files(self):               # AC6
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        got = self.assertStops(r, said=["  p — ", "plugins/p/a.md"])
        self.assertNotIn(CL_P, got.stderr)

    def test_extra_bump_stops(self):                                  # AC6
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        for name in ("q", "nope"):
            with self.subTest(name):
                got = self.assertStops(r, "p=patch", name + "=patch", said=["  %s — " % name])
                self.assertNotIn("plugins/p/a.md", got.stderr)

    def test_linked_shared_file_counts(self):                         # AC6
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "shared/s.py": "x\n"})
        self.assertStops(r, said=["  p — ", "shared/s.py"])

    def test_plugin_json_counts_except_its_version(self):             # AC6
        with self.subTest("다른 값"):
            r = self.opened({PJ_P: manifest("p", "1.0.1").replace("설명", "고친 설명")})
            self.assertStops(r, said=["  p — ", PJ_P])
        with self.subTest("판만"):
            r = self.opened({"plugins/p/README.md": "x\n"})
            for path, text in released("p", "1.0.2", MINE).items():
                r.write(path, text)
            r.commit("손으로 올린 판")
            r.git("push", "-q", "origin", "HEAD:refs/heads/feature/a")
            got = self.assertStops(r, "p=patch", said=["  p — ", "plugins/p/README.md"])
            self.assertIn("판 줄 말고는", got.stderr)

    def test_files_that_do_not_ship_do_not_count(self):               # AC6
        r = self.opened({"plugins/p/tests/x.sh": "x\n", "plugins/p/README.md": "x\n", "shared/t.py": "x\n"})
        self.assertStops(r, "p=patch", said=["  p — ", "plugins/p/README.md"])

    def test_deleted_or_added_plugin_does_not_count(self):
        r = self.repo
        r.branch("feature/a")
        r.git("rm", "-rq", "plugins/q")
        for path, text in (("plugins/n/.claude-plugin/plugin.json", manifest("n", "0.1.0")),
                           ("plugins/n/CHANGELOG.md", "# Changelog\n\n## [0.1.0] — 2026-02-01\n\n- 처음\n"),
                           ("plugins/p/a.md", "x\n"), (CL_P, with_unreleased(P_LOG, MINE))):
            r.write(path, text)
        r.commit("q 를 지우고 n 을 더함")
        r.open(1, "feature/a")
        self.assertDone(r.run("1", "--bump", "p=patch"))
        self.assertEqual((r.hub_version("p"), r.hub_version("n")), ("1.0.2", "0.1.0"))

    def test_plugin_without_version_does_not_count(self):
        # 명령으로는 판 테스트가 먼저 막아 여기까지 오지 못한다
        r = self.repo
        r.branch("feature/a")
        r.write("plugins/n/.claude-plugin/plugin.json", '{"name": "n"}\n')
        r.commit("판 없는 플러그인")
        before = r.rev()
        for plugin in "np":
            r.write("plugins/%s/a.md" % plugin, "x\n")
        r.commit("고침")
        self.assertEqual(changed_plugins(r.git, before, r.rev()), {"p": ["plugins/p/a.md"]})

    def test_section_missing_empty_or_not_mine(self):                 # AC7
        cases = (("안 고침", {}, None), ("비었음", {CL_P: with_unreleased(P_LOG, "")}, None),
                 ("main 에 남은 그대로", {}, {CL_P: with_unreleased(P_LOG, "### Fixed\n- 남의 수리")}))
        for name, files, main in cases:
            with self.subTest(name):
                r = self.opened(dict(files, **{"plugins/p/a.md": "x\n"}), main)
                self.assertStops(r, "p=patch", said=["  p — "])

    def test_main_version_that_cannot_be_counted_stops(self):
        for number in ("1.0", "1.0.1-rc1"):
            with self.subTest(number):
                r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"},
                                {PJ_P: manifest("p", number)})
                self.assertStops(r, "p=patch", said=["  p — ", number])

    def test_repo_without_the_version_tests_stops(self):
        gone = "shared/tests/test_version_bump_merge.sh"
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        r.git("rm", "-q", gone)
        r.commit("테스트 없음")
        r.git("push", "-q", "origin", "HEAD:refs/heads/feature/a")
        self.assertStops(r, "p=patch", said=[gone])

    def test_leftover_unreleased_is_released_by_another_pr(self):     # AC6
        r = self.repo
        r.on_main({CL_Q: with_unreleased(Q_LOG, "### Fixed\n- 버튼")})
        r.ready(1, "feature/a", "p", MINE)
        self.assertDone(r.run("1", "--bump", "p=patch", "--bump", "q=minor"))
        self.assertEqual((r.hub_version("p"), r.hub_version("q")), ("1.0.2", "2.4.0"))
        self.assertEqual(headings(r.hub_read(CL_Q))[0], "2.4.0")
        self.assertIn("- 버튼", sections(r.hub_read(CL_Q))["2.4.0"])

    def test_leftover_not_given_is_named_and_does_not_stop(self):     # AC6
        r = self.repo
        r.on_main({CL_Q: with_unreleased(Q_LOG, "### Fixed\n- 버튼")})
        r.ready(1, "feature/a", "p", MINE)
        got = r.run("1", "--bump", "p=patch")
        self.assertDone(got)
        self.assertRegex(got.stdout + got.stderr, r"\bq\b")
        self.assertEqual((r.hub_version("q"), headings(r.hub_read(CL_Q))[0]), ("2.3.4", "Unreleased"))

    def test_leftover_already_released_on_this_branch_goes_out_and_is_said(self):
        r = self.repo
        r.on_main({CL_Q: with_unreleased(Q_LOG, "### Fixed\n- 버튼")})
        r.ready(1, "feature/a", "p", MINE)
        r.gh(merge="refuse")
        before = r.hub_rev("main")
        got = r.run("1", "--bump", "p=patch", "--bump", "q=patch")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("base branch policy", got.stderr)
        self.assertEqual(r.hub_rev("main"), before)
        r.gh(merge="ok")
        got = r.run("1", "--bump", "p=patch")
        self.assertDone(got)
        self.assertNotIn("남아", got.stdout + got.stderr)
        self.assertRegex(got.stderr, r"\bq 2\.3\.5\b")              # 이번에 주지 않았어도 함께 나간다
        self.assertEqual(headings(r.hub_read(CL_Q))[0], "2.3.5")

    def test_pr_merged_by_hand_without_the_version_is_not_success(self):
        # 판을 적은 커밋을 올리기 직전에 누가 GitHub 버튼으로 앞 끝을 머지했다
        r = self.opened({CL_P: with_unreleased(P_LOG, MINE), "plugins/p/a.md": "x\n"})
        before = r.rev()
        r.write(".git/hooks/pre-push", "#!/bin/sh\nunset $(git rev-parse --local-env-vars)\n"
                "exec gh pr merge 1 --merge --match-head-commit %s -R github.com/me/r\n" % before)
        os.chmod(os.path.join(r.work, ".git/hooks/pre-push"), 0o755)
        got = r.run("1", "--bump", "p=patch")
        self.assertEqual(r.hub_version("p"), "1.0.1")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertEqual(got.stdout, "")
        for said in (before[:9], r.rev()[:9], "already merged", "p 1.0.2", "1.0.1"):
            self.assertIn(said, got.stderr)


if __name__ == "__main__":
    unittest.main()
