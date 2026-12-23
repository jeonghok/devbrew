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


CAPPED = "리더 모델보다 높아 낮췄다: fable → opus(리더 모델 opus)"
NOT_COMPARED = "리더 모델과 비교하지 못했다: "
SHOW = "알림 줄을 사용자에게 보인다(담당자 · 하위 agent 면 보고에 글자 그대로 싣는다)"
AFTER_CAP = "사용자가 이 일에 더 높은 모델을 쓰라고 말했으면 그 모델을 싣"


class LeaderCap(Base):
    """리더보다 높은 모델은 리더 모델로 낮춘다(2026-12-23 leader-model-cap AC1 · AC2 · AC3 · AC4)."""
    TABLE = {"top": "fable high\n", "strong": "opus high\n", "standard": "sonnet high\n", "light": "haiku high\n"}

    def ask(self, tier, *leader):
        return self.cli("tier", tier, "--root", self.outside, *leader)

    def test_opus_leader_lowers_only_top(self):
        for leader in ("opus", "claude-opus-5-6", "Opus 5.6", "opus[1m]"):
            got = {t: self.ask(t, "--leader", leader) for t in rd.TIER_NAMES}
            self.assertEqual({t: g[:2] for t, g in got.items()},
                             {t: (0, v) for t, v in dict(self.TABLE, top="opus high\n").items()}, leader)
            self.assertIn(CAPPED, got["top"][2])
            for t in ("strong", "standard", "light"):
                self.assertNotIn("리더 모델", got[t][2])

    def test_other_leaders_keep_the_table_silently(self):
        for leader in ("fable", "sonnet", "haiku"):
            for t, want in self.TABLE.items():
                rc, out, err = self.ask(t, "--leader", leader)
                self.assertEqual((rc, out), (0, want), (leader, t))
                self.assertNotIn("리더 모델", err)

    def test_unknown_leader_keeps_the_table_and_says_so(self):
        for args in ((), ("--leader", ""), ("--leader", "<리더 모델>"), ("--leader", "모름"), ("--leader", "fable 또는 opus")):
            rc, out, err = self.ask("top", *args)
            self.assertEqual((rc, out), (0, "fable high\n"), args)
            self.assertEqual(err.count(NOT_COMPARED), 1, args)
            self.assertEqual(err.count(SHOW), 1, args)   # 담당자 쪽에서 나온 줄도 사용자까지 간다

    def test_unknown_value_is_told_in_one_line(self):
        for leader in ("a\nb", "a\r\nb", "a\u2028b"):
            rc, out, err = self.ask("top", "--leader", leader)
            self.assertEqual((rc, out), (0, "fable high\n"))
            self.assertIn(NOT_COMPARED + "알아볼 수 없는 값 「a b」 — 표의 모델을 그대로 낸다", err)

    def test_effort_stays_with_the_asked_tier(self):
        self.user_file("---\neffort_top: max\n---\n")
        self.assertEqual(self.ask("top", "--leader", "opus")[:2], (0, "opus max\n"))

    def test_configured_fable_is_lowered_too(self):
        self.user_file("---\nmodel_strong: fable\n---\n")
        rc, out, err = self.ask("strong", "--leader", "opus")
        self.assertEqual((rc, out), (0, "opus high\n"))
        self.assertIn(CAPPED, err)

    def test_lowering_tells_the_caller_what_to_do(self):
        """띄우는 자리마다 문장을 두지 않는다 — 낮춘 때에만 모듈이 예외와 보이기를 함께 말한다. 그 줄은 화면 알림 줄의 머리(「리더 모델」)와 겹치지 않는다."""
        err = self.ask("top", "--leader", "opus")[2]
        line = next(ln for ln in err.splitlines() if AFTER_CAP in ln)
        self.assertIn(SHOW, line)
        self.assertFalse(line.split("] ", 1)[1].startswith("리더 모델"), line)
        self.assertIn("싣고 낮췄다고 알리지 않는다", line)   # 말한 모델로 띄우면서 낮췄다고 하면 틀린 알림이다
        for args in (("--leader", "fable"), ()):
            self.assertNotIn(AFTER_CAP, self.ask("top", *args)[2])

    def test_unreadable_settings_fall_back_to_an_opus_leader(self):
        """모델 칸을 비우면 하위 agent 기본 모델이 Fable 일 때 허락 없이 뜬다 — 리더가 Opus 면 Opus 를 낸다."""
        self.user_file("---\ntest_command: x\n---\n")
        for tier in rd.TIER_NAMES:
            rc, out, err = self.ask(tier, "--leader", "claude-opus-5-6")
            self.assertEqual((rc, out), (0, "opus high\n"), tier)
            line = next(ln for ln in err.splitlines() if "리더 모델로 띄운다: " in ln)
            self.assertIn("test_command", line)           # 읽지 못한 까닭이 같은 줄에 있다 — 옮겨지는 것은 이 줄이다
            self.assertIn(SHOW, err)
            self.assertIn(AFTER_CAP + "고 리더 모델로 띄운다고 알리지 않는다", err)

    def test_other_read_failures_fall_back_to_an_opus_leader(self):
        """설정 값이 틀린 것 말고 읽는 일 자체가 실패해도 같다 — 두 예외 갈래."""
        for exc in (rd.SettingsError("bad_value", "repo", "까닭-가"), RuntimeError("까닭-가")):
            for leader, want in (("opus", (0, "opus high\n")), ("fable", (3, ""))):
                out, err = io.StringIO(), io.StringIO()
                with unittest.mock.patch.object(mt, "resolve_anywhere", side_effect=exc), \
                        contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    rc = mt.main(["tier", "top", "--root", self.outside, "--leader", leader])
                self.assertEqual((rc, out.getvalue()), want, (exc, leader))
                self.assertIn("까닭-가", err.getvalue())
                self.assertEqual(any("리더 모델로 띄운다: " in ln and "까닭-가" in ln for ln in err.getvalue().splitlines()), rc == 0)

    def test_unreadable_settings_stay_rc3_for_other_leaders(self):
        self.user_file("---\ntest_command: x\n---\n")
        for args in (("--leader", "fable"), ("--leader", "sonnet"), ("--leader", "모름"), ()):
            rc, out, err = self.ask("top", *args)
            self.assertEqual((rc, out), (3, ""), args)
            self.assertNotIn("리더 모델", err)


class CodexProfileCli(Base):
    def test_unset_rc1(self):
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (1, ""))

    def test_unset_outside_repo_keeps_only_source_line(self):
        # 레포 밖에는 놓칠 레포 설정이 없다 — 「레포 밖이라」 알림을 내면 러너가 「레포 설정에서 읽지 못했을 수 있어」 로 싣는다
        rc, out, err = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (1, ""))
        self.assertNotIn("레포 밖이라", err)
        self.assertEqual(err.splitlines(), ["[spec-distill] 값의 출처: 기본값(git 레포 밖)(codex_profile)"], err)

    def test_unset_outside_repo_tier_still_says_outside(self):
        # 음의 짝 — 등급(tier)은 레포 밖 알림을 그대로 낸다. 줄이는 것은 codex-profile 의 rc 1 갈래뿐이다
        rc, out, err = self.cli("tier", "top", "--root", self.outside)
        self.assertEqual(rc, 0, err)
        self.assertTrue(out.strip(), err)
        self.assertIn("레포 밖이라", err)

    def test_set_rc0(self):
        self.user_file("---\ncodex_profile: deep\n---\n")
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (0, "deep\n"))

    def test_user_typo_rc3(self):
        self.user_file("---\ntest_command: x\n---\n")
        rc, out, _ = self.cli("codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))

    def test_unset_hides_unrelated_warning(self):
        # 레포 설정 파일은 읽었다 — 다른 키의 경고를 내면 러너가 「레포 설정에서 읽지 못했을 수 있어」 로 싣는다
        repo = self.repo_with("---\nparallel_default: x\n---\n")
        rc, out, err = self.cli("codex-profile", "--root", repo)
        self.assertEqual((rc, out), (1, ""))
        self.assertNotIn("parallel_default", err)
        self.assertEqual([ln for ln in err.splitlines() if "값의 출처:" not in ln], [], err)
        rc, _out, err = self.cli("tier", "strong", "--root", repo)   # 양성 짝: 같은 레포의 등급 질문엔 그 경고가 보인다
        self.assertEqual(rc, 0)
        self.assertIn("parallel_default", err)

    def test_unset_keeps_no_default_branch_notice(self):
        repo = os.path.join(self.tmp, "nohead")
        self.git("init", "-q", repo)
        self.git("-C", repo, "commit", "-q", "--allow-empty", "-m", "init")
        rc, out, err = self.cli("codex-profile", "--root", repo)
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("기본 브랜치를 알 수 없어", err)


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

    def copy_install(self) -> str:
        """설치본 모양 복사 — 링크는 풀어 복사한다. 복사본의 model_tier.py 경로를 돌려준다."""
        dst = os.path.join(self.tmp, "plug", "scripts")
        shutil.copytree(str(SCRIPTS), dst)
        return os.path.join(dst, "model_tier.py")

    def run_copy(self, path, *args):
        p = subprocess.run([sys.executable, path, *args], env=self.env, capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def test_resolver_missing_is_reinstall(self):
        path = self.copy_install()
        os.remove(os.path.join(os.path.dirname(path), "repo_defaults.py"))
        for args in (("codex-profile", "--root", self.outside), ("tier", "strong", "--root", self.outside)):
            rc, out, err = self.run_copy(path, *args)
            self.assertEqual((rc, out), (3, ""), args)
            self.assertIn("플러그인을 다시 설치하면 고쳐진다", err, args)
            self.assertIn("ModuleNotFoundError", err, args)

    def test_old_resolver_missing_name_is_reinstall(self):
        path = self.copy_install()
        rdp = os.path.join(os.path.dirname(path), "repo_defaults.py")
        text = Path(rdp).read_text(encoding="utf-8")
        self.assertIn("def resolve_anywhere(", text)
        Path(rdp).write_text(text.replace("def resolve_anywhere(", "def resolve_anywhere_gone("), encoding="utf-8")
        rc, out, err = self.run_copy(path, "codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("다시 설치", err)
        self.assertIn("ImportError", err)

    def test_resolver_internal_error(self):
        path = self.copy_install()
        rdp = os.path.join(os.path.dirname(path), "repo_defaults.py")
        with open(rdp, "a", encoding="utf-8") as fh:
            fh.write("\n_undefined_name_for_test\n")
        rc, out, err = self.run_copy(path, "codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (3, ""))
        self.assertIn("내부 오류로 판정하지 못했다", err)
        self.assertIn("NameError", err)
        self.assertNotIn("다시 설치", err)

    def test_broken_plugin_tag_is_internal_error(self):
        path = self.copy_install()
        tag = os.path.join(os.path.dirname(path), "plugin_tag.py")
        Path(tag).write_text("def plugin_name(:\n", encoding="utf-8")
        for args in (("codex-profile", "--root", self.outside), ("tier", "strong", "--root", self.outside)):
            rc, out, err = self.run_copy(path, *args)
            self.assertEqual((rc, out), (3, ""), (args, err))
            self.assertIn("내부 오류로 판정하지 못했다", err, args)
            self.assertIn("SyntaxError", err, args)
            self.assertNotIn("Traceback", err, args)

    def test_full_copy_positive_pair(self):
        path = self.copy_install()
        rc, out, err = self.run_copy(path, "codex-profile", "--root", self.outside)
        self.assertEqual((rc, out), (1, ""))
        self.assertNotIn("다시 설치", err)
        self.assertNotIn("내부 오류", err)

    def test_import_as_module_raises(self):
        path = self.copy_install()
        d = os.path.dirname(path)
        code = "import sys; sys.path.insert(0, sys.argv[1]); import model_tier"
        ok = subprocess.run([sys.executable, "-c", code, d], env=self.env, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(ok.returncode, 0, ok.stderr)   # 양성 짝
        os.remove(os.path.join(d, "repo_defaults.py"))
        p = subprocess.run([sys.executable, "-c", code, d], env=self.env, capture_output=True, text=True, encoding="utf-8")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("ModuleNotFoundError", p.stderr)
        self.assertNotIn("다시 설치", p.stderr)

    def test_resolver_missing_positive_pair(self):
        rc, out, err = self.cli("codex-profile", "--root", self.outside)   # 형제가 있으면 같은 호출이 rc 1(값 없음)이다
        self.assertEqual((rc, out), (1, ""))
        self.assertNotIn("다시 설치", err)

    def test_tier_values_where(self):
        self.user_file("---\ntest_command: x\n---\n")
        with self.assertRaises(rd.SettingsError) as cm:
            mt.tier_values(self.outside, "strong")
        self.assertEqual(cm.exception.where, "user")
        repo = self.repo_with("---\nzz: 1\n---\n")
        with self.assertRaises(rd.SettingsError) as cm:
            mt.tier_values(repo, "strong")
        self.assertEqual(cm.exception.where, "repo")

    def test_tier_typo_is_usage_error(self):
        rc, _out, _err = self.cli("tier", "bogus")
        self.assertEqual(rc, 2)

    def test_header_follows_the_plugin(self):
        _rc, _out, err = self.cli("tier", "top", "--root", self.outside)
        # 첫 줄은 「레포 밖이라 기본값」 알림이다 — 출처 줄이 그 다음 줄이다
        self.assertTrue(err.splitlines()[0].startswith("[spec-distill] "), err)
        self.assertTrue(err.splitlines()[1].startswith("[spec-distill] 값의 출처: 기본값(git 레포 밖)(model_top)"), err)
        qg = SCRIPTS.parent.parent / "quality-gates" / "scripts" / "model_tier.py"
        _rc, _out, err = self.run_copy(str(qg), "tier", "top", "--root", self.outside)
        self.assertTrue(err.startswith("[quality-gates] "), err)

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
