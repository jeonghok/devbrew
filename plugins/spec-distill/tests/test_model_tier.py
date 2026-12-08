#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""model_tier.py — 등급 이름을 모델 · 추론 강도로 내는 모듈(model-routing AC4).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_model_tier.py
"""
from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import model_tier as mt  # noqa: E402
import repo_defaults as rd  # noqa: E402

_GIT_ENV = {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "PYTHONDONTWRITEBYTECODE": "1"}
_GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.config = os.path.join(self.tmp, "cfg")   # 개발자 홈의 진짜 사용자 설정이 새지 않게 빈 폴더로 못박는다
        os.makedirs(self.config)
        self.outside = os.path.join(self.tmp, "outside")
        os.makedirs(self.outside)
        self.env = dict(os.environ, CLAUDE_CONFIG_DIR=self.config, **_GIT_ENV)
        old = os.environ.get("CLAUDE_CONFIG_DIR")
        os.environ["CLAUDE_CONFIG_DIR"] = self.config   # 같은 프로세스의 함수 호출(tier_values)도 같은 폴더를 읽는다
        self.addCleanup(self._restore, old)

    @staticmethod
    def _restore(old):
        if old is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = old

    def cli(self, *args):
        p = subprocess.run([sys.executable, str(SCRIPTS / "model_tier.py"), *args], env=self.env,
                           capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def user_file(self, text):
        Path(self.config, "devbrew.md").write_text(text, encoding="utf-8")

    def git(self, *args):
        subprocess.run(_GIT + list(args), check=True, env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def repo_with(self, settings):
        """기본 브랜치(trunk)에 `.devbrew.md` 를 커밋한 레포 — origin/HEAD 까지 갖춘다."""
        d = os.path.join(self.tmp, "repo")
        remote = os.path.join(self.tmp, "remote.git")
        self.git("init", "-q", "--bare", "-b", "trunk", remote)
        self.git("init", "-q", "-b", "trunk", d)
        Path(d, ".devbrew.md").write_text(settings, encoding="utf-8")
        self.git("-C", d, "add", ".devbrew.md")
        self.git("-C", d, "commit", "-qm", "init")
        self.git("-C", d, "remote", "add", "origin", remote)
        self.git("-C", d, "push", "-q", "origin", "trunk")
        self.git("-C", d, "remote", "set-head", "origin", "--auto")
        return d


class TierCli(Base):
    def test_default_strong(self):
        rc, out, err = self.cli("tier", "strong", "--root", self.outside)
        self.assertEqual((rc, out), (0, "opus high\n"))
        self.assertIn("값의 출처", err)

    def test_all_defaults(self):
        got = {t: self.cli("tier", t, "--root", self.outside)[1] for t in rd.TIER_NAMES}
        self.assertEqual(got, {"top": "fable high\n", "strong": "opus high\n", "standard": "sonnet high\n", "light": "haiku high\n"})

    def test_bad_tier_name_rc2(self):
        rc, out, _ = self.cli("tier", "fast", "--root", self.outside)
        self.assertEqual((rc, out), (2, ""))

    def test_user_layer_wins_and_source_names_it(self):
        self.user_file("---\nmodel_standard: haiku\neffort_standard: low\n---\n")
        rc, out, err = self.cli("tier", "standard", "--root", self.outside)
        self.assertEqual((rc, out), (0, "haiku low\n"))
        self.assertIn("model_standard", err)
        self.assertIn("devbrew.md", err)

    def test_repo_layer_beats_user_layer(self):
        self.user_file("---\nmodel_strong: haiku\n---\n")
        repo = self.repo_with("---\nmodel_strong: sonnet\n---\n")
        rc, out, _ = self.cli("tier", "strong", "--root", repo)
        self.assertEqual((rc, out), (0, "sonnet high\n"))

    def test_tier_values_function(self):
        model, effort, source = mt.tier_values(self.outside, "light")
        self.assertEqual((model, effort), ("haiku", "high"))
        self.assertIn("값의 출처", source)
        self.assertIn("model_light", source)
        self.assertIn("effort_light", source)


class CodexProfileCli(Base):
    def test_unset_rc1(self):
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (1, ""))

    def test_set_rc0(self):
        self.user_file("---\ncodex_profile: deep\n---\n")
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (0, "deep\n"))

    def test_user_typo_rc3(self):
        self.user_file("---\ntest_command: x\n---\n")
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))


class ErrorPolicy(Base):   # 0b618227 · b354e737
    def test_repo_unknown_key_rc3(self):
        repo = self.repo_with("---\nwalk_tabel: x\n---\n")
        rc, out, err = self.cli("tier", "strong", "--root", repo)
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("walk_tabel", err)

    def test_user_typo_rc3(self):
        self.user_file("---\ntest_command: x\n---\n")
        rc, out, err = self.cli("tier", "strong", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("test_command", err)

    def test_user_bad_value_rc3(self):
        self.user_file("---\nmodel_top: gpt\n---\n")
        rc, out, err = self.cli("tier", "light", "--root", self.outside)   # 다른 등급을 물어도 그 파일 하나가 깨졌다
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("model_top", err)

    def test_user_file_absent_is_not_error(self):
        rc, out, _ = self.cli("tier", "top", "--root", self.outside)
        self.assertEqual((rc, out), (0, "fable high\n"))

    def test_user_file_without_frontmatter_stops_tiers(self):
        self.user_file("model_top: opus\n")
        rc, out, err = self.cli("tier", "top", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("머리말이 없다", err)

    def test_blank_variants_are_absent(self):
        for text in ("", "\n", "\r\n", " \t\n\n"):
            with self.subTest(text=text):
                Path(self.config, "devbrew.md").write_bytes(text.encode("utf-8"))
                rc, out, err = self.cli("tier", "top", "--root", self.outside)
                self.assertEqual((rc, out), (0, "fable high\n"), err)
                self.assertNotIn("경고", err)

    def test_home_missing_stops_tiers(self):
        os.environ["CLAUDE_CONFIG_DIR"] = ""   # Base 가 되돌린다
        err = io.StringIO()
        with unittest.mock.patch.object(rd.Path, "home", side_effect=RuntimeError("no home")), \
                contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            rc = mt.main(["tier", "top", "--root", self.outside])
        self.assertEqual(rc, 3)
        self.assertIn("홈 폴더를 찾지 못해", err.getvalue())

    def test_tier_values_raises_settings_error(self):
        self.user_file("---\ntest_command: x\n---\n")
        with self.assertRaises(rd.SettingsError) as cm:
            mt.tier_values(self.outside, "strong")
        self.assertIn("test_command", str(cm.exception))


class BrokenInstall(Base):
    """깨짐은 rc 3 이다 — rc 1 은 「codex_profile 을 적지 않음」 이라 러너가 사유 없이 -p 를 뺀다(qg PR #411 리뷰)."""

    def test_resolver_missing_is_rc3_not_rc1(self):
        lone = os.path.join(self.tmp, "lone")   # 형제(repo_defaults · roadmap_model …)가 없는 설치본 모양
        os.makedirs(lone)
        shutil.copy(str(SCRIPTS / "model_tier.py"), lone)
        for args in (("codex-profile", "--root", self.outside), ("tier", "strong", "--root", self.outside)):
            p = subprocess.run([sys.executable, os.path.join(lone, "model_tier.py"), *args], env=self.env,
                               capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((p.returncode, p.stdout), (3, ""), args)
            self.assertIn("설정 해결자를 싣지 못했다", p.stderr, args)

    def test_resolver_missing_positive_pair(self):
        rc, out, err = self.cli("codex-profile", "--root", self.outside)   # 형제가 있으면 같은 호출이 rc 1(값 없음)이다
        self.assertEqual((rc, out), (1, ""))
        self.assertNotIn("싣지 못했다", err)

    def test_internal_error_is_rc3_not_rc1(self):
        def boom(_cwd):
            raise RuntimeError("probe")
        old = rd._outside_repo
        rd._outside_repo = boom
        self.addCleanup(setattr, rd, "_outside_repo", old)
        for args in (["codex-profile", "--root", self.outside], ["tier", "strong", "--root", self.outside]):
            with unittest.mock.patch("sys.stdout", new_callable=io.StringIO) as out, \
                 unittest.mock.patch("sys.stderr", new_callable=io.StringIO) as err:
                rc = mt.main(args)
            self.assertEqual((rc, out.getvalue()), (3, ""), args)
            self.assertIn("내부 오류", err.getvalue(), args)


if __name__ == "__main__":
    unittest.main()
