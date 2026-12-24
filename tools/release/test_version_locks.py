"""판 테스트가 CHANGELOG 의 `## [Unreleased]` 절을 읽는 꼴.

진짜 `shared/tests/test_changelog_integrity.sh` 와 `assert.sh` 의 사본을 임시 레포에 두고 거기서 돌린다.
"""
import os
import shutil
import subprocess
import tempfile
import unittest

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

V = "## [1.0.1] — 2026-01-02\n\n### Fixed\n- 둘\n\n## [1.0.0] — 2026-01-01\n\n### Added\n- 하나\n"
U = "## [Unreleased]\n\n### Fixed\n- 셋\n\n"


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


class ChangelogIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = tempfile.mkdtemp(prefix="version-locks.")
        cls.addClassCleanup(shutil.rmtree, cls.repo)
        # 훅 안에서 돌 때 GIT_DIR 같은 값이 남아 있으면 이 레포를 건드리게 된다.
        cls.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        os.makedirs(os.path.join(cls.repo, "shared", "tests"))
        for name in ("test_changelog_integrity.sh", "assert.sh"):
            shutil.copy(os.path.join(TOP, "shared", "tests", name), os.path.join(cls.repo, "shared", "tests", name))
        write(cls.repo, "plugins/p/.claude-plugin/plugin.json", '{"name":"p","version":"1.0.1"}\n')
        for args in (["init", "-q"], ["add", "plugins", "shared"]):
            subprocess.run(["git"] + args, cwd=cls.repo, env=cls.env, check=True)

    def run_with(self, changelog):
        write(self.repo, "plugins/p/CHANGELOG.md", changelog)
        return subprocess.run(
            ["bash", "shared/tests/test_changelog_integrity.sh"], cwd=self.repo, env=self.env,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")

    def test_unreleased_on_top_is_accepted(self):
        got = self.run_with("# Changelog\n\n" + U + V)
        self.assertEqual(got.returncode, 0, got.stdout)

    def test_two_unreleased_fail(self):
        got = self.run_with("# Changelog\n\n" + U + U + V)
        self.assertEqual(got.returncode, 1, got.stdout)
        self.assertIn("Unreleased", got.stdout)

    def test_unreleased_below_a_version_fails(self):
        first, second = V.split("## [1.0.0]")
        got = self.run_with("# Changelog\n\n" + first + U + "## [1.0.0]" + second)
        self.assertEqual(got.returncode, 1, got.stdout)

    def test_section_under_unreleased_must_match_plugin_json(self):
        # 맨 위가 Unreleased 여도 그 아래 첫 판은 plugin.json 과 같아야 한다
        got = self.run_with("# Changelog\n\n" + U + "## [1.0.2] — 2026-01-03\n\n- 넷\n\n" + V)
        self.assertEqual(got.returncode, 1, got.stdout)

    def test_only_unreleased_says_there_is_no_version_section(self):
        # 진짜 레포처럼 판 절이 있는 플러그인을 하나 더 둔다 — 없으면 전 코퍼스를 세는 확인도 함께 걸린다
        write(self.repo, "plugins/q/.claude-plugin/plugin.json", '{"name":"q","version":"1.0.1"}\n')
        write(self.repo, "plugins/q/CHANGELOG.md", "# Changelog\n\n" + V)
        self.addCleanup(shutil.rmtree, os.path.join(self.repo, "plugins", "q"))
        self.addCleanup(subprocess.run, ["git", "rm", "-r", "-q", "-f", "--cached", "plugins/q"],
                        cwd=self.repo, env=self.env, check=True)
        subprocess.run(["git", "add", "plugins/q"], cwd=self.repo, env=self.env, check=True)
        got = self.run_with("# Changelog\n\n" + U)
        self.assertEqual(got.returncode, 1, got.stdout)
        self.assertIn("판 절이 하나도 없다", got.stdout)
        self.assertNotIn("0개", got.stdout)


if __name__ == "__main__":
    unittest.main()
