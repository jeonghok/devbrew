#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""repo_defaults.py — 레포 설정 해결자(엄격한 머리말 · 층 · 합치기)와 기본값(R5 AC14 · R8 AC1 · AC2 · AC5).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py
"""
from __future__ import annotations

import ast
import re
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import legacy_names  # noqa: E402
import repo_defaults as rd  # noqa: E402

_CONFIG = {}


def setUpModule():
    """개발자 홈의 진짜 사용자 설정(devbrew.md)이 새지 않게 — 이 파일의 모든 테스트는 빈 임시 설정 폴더에서 돈다."""
    import os, tempfile
    _CONFIG["old"] = os.environ.get("CLAUDE_CONFIG_DIR")
    _CONFIG["dir"] = tempfile.mkdtemp()
    os.environ["CLAUDE_CONFIG_DIR"] = _CONFIG["dir"]


def tearDownModule():
    import os, shutil
    if _CONFIG["old"] is None:
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
    else:
        os.environ["CLAUDE_CONFIG_DIR"] = _CONFIG["old"]
    shutil.rmtree(_CONFIG["dir"], True)


class NoHardcodedFolders(unittest.TestCase):
    """AC14 — 설계문서 · 계획 · SDD 폴더 기본값은 repo_defaults.py 에만 글자로 있다(이어 붙인 꼴 포함)."""
    FILES = ("roadmap_status.py", "check_bundle_coverage.py", "conductor_state.py", "control_plane.py",
             "spec_review_bundle.py", "roadmap_model.py")
    LITERALS = (rd.SPECS_DIR.rstrip("/"), rd.PLANS_DIR.rstrip("/"), rd.SDD_WORKSPACE.rstrip("/"))

    @classmethod
    def hits(cls, text):
        """text 안에서 폴더 기본값이 글자로 있는 꼴 — 슬래시로 이은 꼴, 또는 조각이 따옴표 글자로 이어진 꼴."""
        found = []
        for lit in cls.LITERALS:
            parts = lit.split("/")
            split_form = re.compile(r"\s*[,+]?\s*".join("[\"']" + re.escape(p) + "/?[\"']" for p in parts))
            if lit in text or split_form.search(text):
                found.append(lit)
        return found

    def test_default_folders_only_in_repo_defaults(self):
        for name in self.FILES:
            text = (SCRIPTS / name).read_text(encoding="utf-8")
            self.assertEqual(self.hits(text), [], "%s 에 폴더 기본값이 박혀 있다 — repo_defaults 를 써라" % name)

    def test_lock_sees_planted_literals(self):   # 양성 대조 — 이 락이 두 꼴을 실제로 본다
        for planted in ("x = %r\n" % rd.SPECS_DIR,
                        'p = os.path.join(root, "docs", "superpowers", "specs")\n',
                        'p = "docs/" "superpowers/" "plans"\n'.replace('" "', '", "'),
                        "q = ('.superpowers', 'sdd')\n"):
            self.assertTrue(self.hits(planted), planted)
        self.assertEqual(self.hits('os.path.join(root, "docs", "other")\n'), [])


LABEL = "레포 설정@0123abcd"


class StrictFrontmatter(unittest.TestCase):
    def kind(self, text, where="repo"):
        with self.assertRaises(rd.SettingsError) as c:
            rd.strict_frontmatter(text, where)
        self.assertEqual(c.exception.where, where)
        return c.exception.kind

    def test_bom_is_unreadable(self):
        self.assertEqual(self.kind("﻿---\na: b\n---\n"), "unreadable")

    def test_unclosed_and_trailing_space_fence_are_unreadable(self):
        self.assertEqual(self.kind("---\na: b\n"), "unreadable")
        self.assertEqual(self.kind("--- \na: b\n---\n"), "unreadable")

    def test_no_frontmatter_repo_is_unreadable_other_layers_empty(self):
        self.assertEqual(self.kind("본문만\n"), "unreadable")
        self.assertEqual(rd.strict_frontmatter("본문만\n", "roadmap"), {})

    def test_duplicate_key(self):
        self.assertEqual(self.kind("---\nspecs_dir: a/\nspecs_dir: b/\n---\n"), "duplicate_key")

    def test_unquoted_hash_is_error(self):
        self.assertEqual(self.kind("---\ntest_command: pytest # 빠른 것\n---\n"), "unquoted_hash")

    def test_quoted_hash_is_value(self):
        self.assertEqual(rd.strict_frontmatter('---\ntest_command: "pytest -k \'a#b\' # x"\n---\n', "repo")["test_command"],
                         "pytest -k 'a#b' # x")

    def test_quoted_value_with_trailing_text_is_error(self):
        self.assertEqual(self.kind('---\ntest_command: "pytest" # x\n---\n'), "unquoted_hash")
        self.assertEqual(self.kind("---\ntest_command: 'pytest'\t# x\n---\n"), "unquoted_hash")
        self.assertEqual(self.kind('---\ntest_command: "pytest" -k a\n---\n'), "unreadable")
        self.assertEqual(self.kind('---\ntest_command: "pytest"#x\n---\n'), "unreadable")
        self.assertEqual(self.kind('---\ntest_command: "pytest\n---\n'), "unreadable")

    def test_hash_after_any_whitespace_is_error(self):
        self.assertEqual(self.kind("---\ntest_command: pytest\t# 빠른 것\n---\n"), "unquoted_hash")
        self.assertEqual(rd.strict_frontmatter("---\ntest_command: a#b\n---\n", "repo")["test_command"], "a#b")

    def test_line_rules_skip_indented_list_and_comment_lines(self):
        m = rd.strict_frontmatter("---\n# c\nspecs_dir: s/\n  x: y\n- item\n---\n본문 a: b\n", "repo")
        self.assertEqual(m, {"specs_dir": "s/"})

    def test_colonless_line_unreadable_repo(self):
        with self.assertRaises(rd.SettingsError) as c:
            rd.strict_frontmatter("---\nspecs_dir: s/\nplans_dir s/\n---\n", "repo")
        self.assertEqual((c.exception.kind, c.exception.where), ("unreadable", "repo"))
        self.assertIn("plans_dir s/", str(c.exception))

    def test_colonless_line_unreadable_roadmap(self):
        with self.assertRaises(rd.SettingsError) as c:
            rd.strict_frontmatter("---\ntype: roadmap\nspecs_dir s/\n---\n", "roadmap", "r/roadmap.md")
        self.assertEqual((c.exception.kind, c.exception.where), ("unreadable", "roadmap"))
        self.assertIn("specs_dir s/", str(c.exception))

    def test_skipped_lines_still_skipped(self):
        m = rd.strict_frontmatter("---\n\n  indented no colon\n\ttab no colon\n- x\n# x\nspecs_dir: s/\n---\n", "repo")
        self.assertEqual(m, {"specs_dir": "s/"})

    def test_real_roadmaps_pass(self):
        root = Path(__file__).resolve().parents[3]
        files = sorted(root.glob("docs/superpowers/roadmaps/*/roadmap.md"))
        self.assertTrue(files)
        for f in files:
            rd.strict_frontmatter(f.read_text(encoding="utf-8"), "roadmap", str(f))
        settings = root / rd.SETTINGS_FILE
        if settings.is_file():
            rd.strict_frontmatter(settings.read_text(encoding="utf-8"), "repo")


class FolderSpecialChars(unittest.TestCase):
    def merged(self, key, value):
        return rd.merge_layers(None, {key: value}, LABEL, [])

    def test_folder_special_chars(self):
        for key in ("specs_dir", "plans_dir", "roadmaps_dir", "intent_dir"):
            for ch in ("*", "?", "[", "]", "\\"):
                m = self.merged(key, "docs/a%sb/" % ch)
                self.assertIsNone(m["values"][key], (key, ch))
                self.assertEqual(len(m["errors"]), 1, (key, ch))
                self.assertIn(key, m["errors"][0])
                self.assertIn(ch, m["errors"][0])
            m = self.merged(key, ":(glob)docs/")
            self.assertIsNone(m["values"][key], key)
            self.assertIn(":", m["errors"][0])

    def test_colon_inside_folder_ok(self):
        m = self.merged("specs_dir", "docs/a:b/")
        self.assertEqual((m["values"]["specs_dir"], m["errors"]), ("docs/a:b/", []))

    def test_pattern_keeps_bracket(self):
        m = self.merged("test_failure_pattern", "^\\[x\\]")
        self.assertEqual((m["values"]["test_failure_pattern"], m["errors"]), ("^\\[x\\]", []))

    def test_ordinary_folder_and_defaults_pass(self):
        m = self.merged("plans_dir", "docs/my-plans/")
        self.assertEqual((m["values"]["plans_dir"], m["errors"]), ("docs/my-plans/", []))
        self.assertEqual(rd.merge_layers(None, {}, LABEL, [])["errors"], [])


class Layers(unittest.TestCase):
    def test_typo_key_is_unknown(self):
        with self.assertRaises(rd.SettingsError) as c:
            rd.check_layer({"spec_dir": "x/"}, "repo")
        self.assertEqual(c.exception.kind, "unknown_key")

    def test_roadmap_layer_rejects_pre_roadmap_keys(self):   # AC23b
        for k in ("roadmaps_dir", "intent_dir", legacy_names.OLD_SETTING_KEY, "branch_prefix"):
            with self.assertRaises(rd.SettingsError) as c:
                rd.check_layer({k: "x/"}, "roadmap")
            self.assertEqual(c.exception.kind, "layer_key", k)

    def test_roadmap_layer_accepts_meta_and_its_settings(self):
        rd.check_layer({"type": "roadmap", "source_brief": "b.md", "specs_dir": "s/", "plans_dir": "p/", "test_command": "t",
                        "test_failure_pattern": "f", "parallel_default": "2"}, "roadmap")

    def test_repo_layer_accepts_all_keys_and_not_meta(self):
        self.assertEqual(len(rd.KEYS), 23)
        rd.check_layer({k: "x" for k in rd.KEYS}, "repo")
        with self.assertRaises(rd.SettingsError):
            rd.check_layer({"type": "roadmap"}, "repo")

    def test_machine_layer_is_gone(self):
        """기계 상태 파일은 검사받는 하위 agent 도 쓸 수 있다 — 해결자는 그 층을 갖지 않는다(테스트 명령 · 실패 꼴 포함)."""
        for meta in ({"test_command": "true"}, {"test_failure_pattern": "x"}, {}):
            with self.assertRaises(ValueError) as c:
                rd.check_layer(meta, "machine")
            self.assertNotIsInstance(c.exception, rd.SettingsError, meta)
        import inspect
        self.assertNotIn("machine", inspect.signature(rd.merge_layers).parameters)
        self.assertNotIn("machine_reader", inspect.signature(rd.resolve).parameters)


class Merge(unittest.TestCase):
    def test_missing_key_is_default_not_error(self):
        m = rd.merge_layers(None, {}, LABEL, [])
        self.assertEqual((m["values"]["intent_dir"], m["sources"]["intent_dir"]), (legacy_names.DEFAULT_DIR, "기본값"))
        self.assertEqual((m["values"]["branch_prefix"], m["values"]["roadmaps_dir"]), ("feature/", rd.ROADMAPS_DIR))
        self.assertEqual(m["errors"], [])
        self.assertEqual(list(m["values"]), list(rd.KEYS))

    def test_priority_roadmap_repo_constant(self):
        m = rd.merge_layers({"test_command": "a"}, {"test_command": "b"}, LABEL, [])
        self.assertEqual((m["values"]["test_command"], m["sources"]["test_command"]), ("a", "로드맵"))
        m = rd.merge_layers({}, {"test_command": "b"}, LABEL, [])
        self.assertEqual((m["values"]["test_command"], m["sources"]["test_command"]), ("b", LABEL))
        m = rd.merge_layers({}, {}, LABEL, [])
        self.assertEqual((m["values"]["test_command"], m["sources"]["test_command"]), (None, "기본값"))

    def test_folder_under_git_or_root_is_error(self):
        for bad in (".git/x/", "a/.git/b/", ".GIT/x/", "a/.Git/b/", ".", "./", "/abs/", "a/../b/"):
            m = rd.merge_layers(None, {"specs_dir": bad}, LABEL, [])
            self.assertIsNone(m["values"]["specs_dir"], bad)
            self.assertEqual(len(m["errors"]), 1, bad)

    def test_old_repo_settings_meaning_is_kept(self):
        m = rd.merge_layers({"specs_dir": "design", "plans_dir": '"work/plans/"', "test_failure_pattern": "^F", "test_command": "'make test'"},
                            None, None, [])
        self.assertEqual((m["values"]["specs_dir"], m["values"]["plans_dir"]), ("design/", "work/plans/"))
        self.assertEqual((m["values"]["test_failure_pattern"], m["values"]["test_command"]), ("^F", "make test"))
        m = rd.merge_layers({"test_failure_pattern": ""}, None, None, [])
        self.assertIsNone(m["values"]["test_failure_pattern"])
        self.assertTrue(any("test_failure_pattern" in e for e in m["errors"]))
        for bad in ("0", "-1", "abc", "", "3.5", "３"):
            m = rd.merge_layers({"parallel_default": bad}, None, None, [])
            self.assertEqual(m["values"]["parallel_default"], 3, bad)
            self.assertEqual(m["errors"], [], bad)
            self.assertTrue(any("parallel_default" in w and "기본 3" in w for w in m["warnings"]), bad)
            self.assertEqual(m["sources"]["parallel_default"], "기본값(머리말 값이 깨졌다)", bad)
        m = rd.merge_layers({"parallel_default": "5"}, None, None, [])
        self.assertEqual((m["values"]["parallel_default"], m["sources"]["parallel_default"]), (5, "로드맵"))

    def test_layer_violation_is_an_error_and_notices_pass_through(self):
        m = rd.merge_layers({"branch_prefix": "x/"}, {}, LABEL, ["알림"])
        self.assertEqual(m["values"]["branch_prefix"], "feature/")
        self.assertTrue(m["errors"])
        self.assertEqual(m["notices"], ["알림"])


class InternalErrors(unittest.TestCase):
    """값 없음(rc 1)과 깨짐(rc 3)을 가른다 — 예상 밖 예외도 rc 3 이다. 임시 레포(원격 없음)에서만 돈다."""

    def setUp(self):
        import os, subprocess, tempfile
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, self.tmp, True)
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        subprocess.run(["git", "init", "-q", self.tmp], check=True, env=env)

    def test_git_calls_never_lazy_fetch(self):
        captured = []
        real = rd.subprocess.run

        def spy(cmd, **kw):
            captured.append(kw.get("env") or {})
            return real(cmd, **kw)
        rd.subprocess.run = spy
        self.addCleanup(setattr, rd.subprocess, "run", real)
        rd._git(self.tmp, "cat-file", "-e", "HEAD:x")
        self.assertEqual([env.get("GIT_NO_LAZY_FETCH") for env in captured], ["1"])

    def test_every_git_call_checks_the_allowed_list(self):
        called = []
        real = rd.subprocess.run
        rd.subprocess.run = lambda *a, **_k: called.append(a)
        self.addCleanup(setattr, rd.subprocess, "run", real)
        for args in (("fetch", "origin"), ("config", "user.name", "x"), ()):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    rd._git(self.tmp, *args)
                with self.assertRaises(ValueError):
                    rd._call_git(self.tmp, args, rd.GIT_ALLOWED)
        self.assertEqual(called, [])

    def test_main_turns_unexpected_exception_into_rc3(self):
        import contextlib, io

        def boom(*_a, **_k):
            raise RuntimeError("예상 밖")
        real = rd.resolve
        rd.resolve = boom
        self.addCleanup(setattr, rd, "resolve", real)
        err, out = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
            rc = rd.main(["get", "intent_dir", "--root", self.tmp])
        self.assertEqual((rc, out.getvalue()), (3, ""))
        self.assertIn("내부 오류", err.getvalue())



class IntentDirKey(unittest.TestCase):
    """설정 키 intent_dir — 옛 키 interview_dir 는 레포 층에서만 읽고 한 줄로 알린다."""
    NEW = legacy_names.DEFAULT_DIR
    OLD = legacy_names.OLD_DEFAULT_DIR

    def merged(self, repo):
        return rd.merge_layers(None, repo, LABEL, [])

    def test_no_setting_new_and_old_defaults(self):
        m = self.merged({})
        self.assertEqual(rd.intent_dirs(m), (self.NEW, self.OLD))
        self.assertEqual((m["notices"], m["errors"]), ([], []))

    def test_old_key_only(self):
        m = self.merged({"interview_dir": "docs/a/"})
        self.assertEqual(rd.intent_dirs(m), ("docs/a/", "docs/a/"))
        self.assertEqual(m["sources"]["intent_dir"], LABEL + "(옛 키 interview_dir)")
        self.assertEqual(len(m["notices"]), 1)
        self.assertIn("값(docs/a/)을 그대로 읽는다", m["notices"][0])

    def test_both_keys(self):
        m = self.merged({"intent_dir": "docs/b/", "interview_dir": "docs/a/"})
        self.assertEqual(rd.intent_dirs(m), ("docs/b/", "docs/a/"))
        self.assertEqual(m["sources"]["intent_dir"], LABEL)   # 새 키가 이긴다
        self.assertEqual(len(m["notices"]), 1)
        self.assertIn("함께 있다", m["notices"][0])
        self.assertEqual(m["errors"], [])

    def test_new_key_only(self):
        m = self.merged({"intent_dir": "docs/b/"})
        self.assertEqual(rd.intent_dirs(m), ("docs/b/", self.OLD))
        self.assertEqual((m["notices"], m["errors"]), ([], []))

    def test_old_key_in_roadmap_layer_is_layer_key(self):
        m = rd.merge_layers({"type": "roadmap", "interview_dir": "docs/a/"}, {}, LABEL, [], roadmap_path="r/roadmap.md")
        self.assertEqual(len(m["errors"]), 1)
        self.assertIn("interview_dir", m["errors"][0])
        self.assertIn("레포 설정 파일", m["errors"][0])   # layer_key 사유(unknown_key 가 아니다)
        self.assertNotIn("모르는 키", m["errors"][0])
        self.assertEqual(m["notices"], [])

    def test_broken_old_key_is_error(self):
        m = self.merged({"interview_dir": "/abs"})
        self.assertEqual(len(m["errors"]), 1)
        self.assertIn("interview_dir", m["errors"][0])
        self.assertEqual(rd.intent_dirs(m), (None, None))

    def test_broken_old_key_with_good_new_key(self):
        m = self.merged({"intent_dir": "docs/b/", "interview_dir": "/abs"})
        self.assertEqual(len(m["errors"]), 1)
        self.assertEqual(rd.intent_dirs(m), ("docs/b/", None))

    def test_keys_count_unchanged(self):
        self.assertEqual(len(rd.KEYS), 23)
        self.assertIn("intent_dir", rd.KEYS)
        self.assertNotIn("interview_dir", rd.KEYS)
        self.assertEqual(rd.KEYS.index("intent_dir"), 3)


class CheckPathIntentFolders(unittest.TestCase):
    """check-path intent_dir — 새 폴더는 지금처럼, 옛 폴더는 옛 꼴 이름만. 해결자는 설정 값으로 바꿔 끼운다."""
    OLD = legacy_names.OLD_DEFAULT_DIR
    NEW = legacy_names.DEFAULT_DIR

    def setUp(self):
        import os, subprocess, tempfile
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, self.tmp, True)
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        subprocess.run(["git", "init", "-q", self.tmp], check=True, env=env)

    def check(self, repo, path, key="intent_dir", root=None):
        import contextlib, io
        real = rd.resolve
        rd.resolve = lambda *_a, **_k: rd.merge_layers(None, repo, LABEL, [])
        self.addCleanup(setattr, rd, "resolve", real)
        err, out = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
                rc = rd.main(["check-path", key, path, "--root", root or self.tmp])
        except SystemExit as exc:   # argparse 오류
            rc = exc.code
        finally:
            rd.resolve = real
        return rc, err.getvalue()

    def test_check_path_new_folder_any_name(self):
        self.assertEqual(self.check({}, self.NEW + "notes.md")[0], 0)
        self.assertEqual(self.check({}, self.NEW + "x-context.md")[0], 0)

    def test_check_path_old_folder_old_name(self):
        for name in ("2026-01-01-x-interview.state.md", "2026-01-01-x-interview.md", "2026-01-01-x-interview.audit.md"):
            rc, err = self.check({}, self.OLD + name)
            self.assertEqual(rc, 0, name)
            lines = [l for l in err.splitlines() if l.strip()]
            self.assertEqual(len(lines), 1, err)   # 「값의 출처」 줄 밖은 비었다 — 받았다는 알림이 없다
            self.assertIn("값의 출처", lines[0])

    def test_old_folder_rejects_new_form_and_other(self):
        for name in ("x-context.md", "notes.md", "x-intent.md", "x-context.state.md"):
            rc, err = self.check({}, self.OLD + name)
            self.assertEqual(rc, 3, name)
            self.assertIn(self.OLD, err)
            self.assertIn(self.NEW, err)
            self.assertIn("옛 꼴 이름", err)

    def test_old_folder_name_must_end_old_form(self):
        rc, _ = self.check({}, self.OLD + "x-interview.md.bak")
        self.assertEqual(rc, 3)
        rc, _ = self.check({}, self.OLD + "x-interview-notes.md")
        self.assertEqual(rc, 3)

    def test_old_key_only_same_folder_accepts_both(self):
        repo = {"interview_dir": "docs/a/"}
        self.assertEqual(self.check(repo, "docs/a/x-context.md")[0], 0)
        self.assertEqual(self.check(repo, "docs/a/x-interview.md")[0], 0)

    def test_both_keys_old_folder_old_name_only(self):
        repo = {"intent_dir": "docs/b/", "interview_dir": "docs/a/"}
        self.assertEqual(self.check(repo, "docs/b/anything.md")[0], 0)
        self.assertEqual(self.check(repo, "docs/a/x-interview.state.md")[0], 0)
        self.assertEqual(self.check(repo, "docs/a/x-context.md")[0], 3)

    def test_other_parent_is_rejected_with_old_folder_note(self):
        rc, err = self.check({}, "docs/x/x-interview.md")
        self.assertEqual(rc, 3)
        self.assertIn("부모 폴더가 다르다", err)

    def test_roadmaps_dir_does_not_take_old_folder(self):
        rc, _ = self.check({}, self.OLD + "x-interview.md", key="roadmaps_dir")
        self.assertEqual(rc, 3)

    def test_get_choices(self):
        # 모르는 키는 argparse 오류(rc 2)다 — 옛 키 이름 interview_dir 도 같다.
        import contextlib, io
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as c:
                rd.main(["get", "no_such_dir", "--root", self.tmp])
        self.assertEqual(c.exception.code, 2)

    def test_old_folder_link_rejected(self):
        import os
        link = self.tmp + "-link"
        os.symlink(self.tmp, link)
        self.addCleanup(os.unlink, link)
        rc, err = self.check({}, link + "/" + self.OLD + "x-interview.md")   # 링크로 시작하는 절대 경로 — 레포 밖으로 본다
        self.assertEqual(rc, 3)
        self.assertIn("레포 밖 경로", err)

    def test_old_folder_case_difference_rejected(self):
        rc, err = self.check({}, "docs/superpowers/Interview/x-interview.md")
        self.assertEqual(rc, 3)

    def test_old_key_broken_blocks_check(self):
        rc, _ = self.check({"interview_dir": "/abs"}, self.NEW + "x.md")
        self.assertEqual(rc, 3)


class Budgets(unittest.TestCase):   # R1 AC2
    def test_defaults_and_repo_layer(self):
        m = rd.merge_layers(None, {}, LABEL, [])
        self.assertEqual((m["values"]["rules_budget"], m["values"]["handbook_budget"]), (8192, 16384))
        m = rd.merge_layers(None, {"rules_budget": "4096", "handbook_budget": '"20000"'}, LABEL, [])
        self.assertEqual((m["values"]["rules_budget"], m["values"]["handbook_budget"]), (4096, 20000))
        self.assertEqual((m["sources"]["rules_budget"], m["errors"]), (LABEL, []))

    def test_broken_value_falls_back_with_warning(self):
        for bad in ("0", "-1", "8k", "", "８１９２"):
            m = rd.merge_layers(None, {"rules_budget": bad}, LABEL, [])
            self.assertEqual(m["values"]["rules_budget"], 8192, bad)
            self.assertTrue(any("rules_budget" in w for w in m["warnings"]), bad)

    def test_roadmap_layer_ignores_and_warns(self):
        m = rd.merge_layers({"type": "roadmap", "rules_budget": "1", "handbook_budget": "1"}, {"rules_budget": "4096"}, LABEL, [],
                            roadmap_path="r/roadmap.md")
        self.assertEqual((m["values"]["rules_budget"], m["values"]["handbook_budget"], m["errors"]), (4096, 16384, []))
        self.assertEqual(len([w for w in m["warnings"] if "레포 설정 파일" in w and "budget" in w]), 2)

    def test_unconfirmed_before_is_roadmap_meta(self):   # 넘김 상태가 읽는 머리 — 막히면 그 로드맵은 상태를 못 센다
        rd.check_layer({"type": "roadmap", "source_brief": "b.md", "unconfirmed_before": "E1, E2"}, "roadmap")

    def test_layout_is_roadmap_meta_not_setting(self):
        rd.check_layer({"type": "roadmap", "source_brief": "b.md", "layout": "team"}, "roadmap")
        rd.check_layer({"layout": "no-such"}, "roadmap")   # 값은 해결자가 판정하지 않는다
        with self.assertRaises(rd.SettingsError) as c:
            rd.check_layer({"layout": "team"}, "repo")
        self.assertEqual(c.exception.kind, "unknown_key")
        self.assertNotIn("layout", rd.KEYS)


class ReadmeTable(unittest.TestCase):
    def test_every_key_has_a_row(self):
        text = (Path(__file__).resolve().parents[3] / "plugins/spec-distill/README.md").read_text(encoding="utf-8")
        for key in rd.KEYS:
            self.assertEqual(len([l for l in text.splitlines() if l.startswith("| `%s` |" % key)]), 1, key)
        for key in rd.BUDGET_KEYS:
            row = next(l for l in text.splitlines() if l.startswith("| `%s` |" % key))
            self.assertTrue(row.rstrip().endswith("| 무시하고 경고 |"), row)


class WalkTable(unittest.TestCase):   # R2 AC20 — 계획 2 몫
    def merged(self, repo=None, roadmap=None):
        return rd.merge_layers(roadmap, repo, "레포 설정", [])

    def test_default_is_none_and_place_is_before_human_gate(self):
        out = self.merged()
        self.assertEqual((out["values"]["walk_table"], out["sources"]["walk_table"]), (None, "기본값"))
        self.assertEqual(rd.KEYS[rd.KEYS.index("walk_table") + 1], "human_gate")

    def test_repo_relative_file_path(self):
        out = self.merged(repo={"walk_table": "docs/walk.md"})
        self.assertEqual((out["values"]["walk_table"], out["errors"]), ("docs/walk.md", []))
        self.assertEqual(self.merged(repo={"walk_table": '"docs/a #1.md"'})["values"]["walk_table"], "docs/a #1.md")

    def test_bad_paths_are_errors(self):   # a12.1a · 1b — 사유 글과 가운데 `.git`
        for raw, why in (("/abs/walk.md", "레포 상대경로여야 한다"), ("~/walk.md", "레포 상대경로여야 한다"),
                         ("a/../walk.md", "빈 조각 · . · .. 를 쓰지 않는다"), ("./walk.md", "빈 조각 · . · .. 를 쓰지 않는다"),
                         (".git/walk.md", ".git 아래를 가리킬 수 없다"), ("a/.git/b.md", ".git 아래를 가리킬 수 없다"),
                         ("A/.GIT/walk.md", ".git 아래를 가리킬 수 없다"), ("docs/", None), ("docs/*.md", None), (":walk.md", None), ("", None)):
            out = self.merged(repo={"walk_table": raw})
            self.assertIsNone(out["values"]["walk_table"], raw)
            self.assertTrue(out["errors"] and "walk_table" in out["errors"][0], raw)
            if why is not None:
                self.assertIn(why, out["errors"][0], raw)

    def test_roadmap_layer_does_not_take_it(self):
        out = self.merged(roadmap={"type": "roadmap", "walk_table": "docs/walk.md"})
        self.assertTrue(any("walk_table" in e for e in out["errors"]))
        self.assertIsNone(out["values"]["walk_table"])


class StateBranchKey(unittest.TestCase):   # R3 AC14
    def merged(self, repo=None, roadmap=None):
        return rd.merge_layers(roadmap, repo, LABEL, [])

    def test_default_is_on(self):
        out = self.merged()
        self.assertEqual((out["values"]["state_branch"], out["sources"]["state_branch"]), ("켬", "기본값"))
        self.assertTrue(rd.state_branch_on(out["values"]))

    def test_off_only_by_the_exact_word(self):
        out = self.merged(repo={"state_branch": "끔"})
        self.assertEqual((out["values"]["state_branch"], out["errors"]), ("끔", []))
        self.assertFalse(rd.state_branch_on(out["values"]))
        self.assertTrue(rd.state_branch_on(self.merged(repo={"state_branch": '"켬"'})["values"]))

    def test_other_words_are_errors_and_count_as_off(self):   # 닫는 쪽 — 깨진 값으로는 원격에 쓰지 않는다
        for word in ("off", "false", "0", "꺼짐", "켬켬", "끔끔", ""):
            out = self.merged(repo={"state_branch": '"%s"' % word})
            self.assertIsNone(out["values"]["state_branch"], word)
            self.assertEqual(len(out["errors"]), 1, word)
            self.assertIn("state_branch", out["errors"][0])
            self.assertFalse(rd.state_branch_on(out["values"]), word)

    def test_roadmap_layer_does_not_take_it(self):
        out = self.merged(roadmap={"type": "roadmap", "source_brief": "b.md", "state_branch": "끔"})
        self.assertTrue(any("state_branch" in e for e in out["errors"]))
        self.assertTrue(rd.state_branch_on(out["values"]))   # 로드맵 머리말의 값으로는 꺼지지 않는다

    def test_constants(self):
        self.assertEqual(rd.BRANCH_RULE_FILE, "docs/git-workflow/branch-strategy.md")
        self.assertEqual((rd.VERSION_FILE, rd.SHARED_FILES), ("plugin.json", ("plugin.json", "CHANGELOG.md", "README.md")))
        self.assertEqual(rd.KEYS[rd.KEYS.index("state_branch"):], ("state_branch",) + rd.USER_LAYER_KEYS)


class HumanGate(unittest.TestCase):
    def merged(self, repo=None, roadmap=None):
        return rd.merge_layers(roadmap, repo, "레포 설정", [])

    def test_default_is_on(self):
        out = self.merged()
        self.assertEqual((out["values"]["human_gate"], out["sources"]["human_gate"]), ("켬", "기본값"))
        self.assertTrue(rd.gate_on(out["values"]))

    def test_off_only_by_the_exact_word(self):
        out = self.merged(repo={"human_gate": "끔"})
        self.assertEqual((out["values"]["human_gate"], out["errors"]), ("끔", []))
        self.assertFalse(rd.gate_on(out["values"]))
        self.assertTrue(rd.gate_on(self.merged(repo={"human_gate": '"켬"'})["values"]))

    def test_other_words_are_errors_and_stay_on(self):
        for word in ("off", "false", "0", "꺼짐", ""):
            out = self.merged(repo={"human_gate": word})
            self.assertIsNone(out["values"]["human_gate"], word)
            self.assertEqual(len(out["errors"]), 1, word)
            self.assertIn("human_gate", out["errors"][0])
            self.assertTrue(rd.gate_on(out["values"]), word)

    def test_roadmap_layer_does_not_take_it(self):
        out = self.merged(roadmap={"type": "roadmap", "human_gate": "끔"})
        self.assertTrue(any("human_gate" in e for e in out["errors"]))
        self.assertTrue(rd.gate_on(out["values"]))

    def test_gate_reading_code_does_not_look_at_the_environment(self):   # AC20 — 환경 변수로는 꺼지지 않는다
        def reads_environment(path, name):
            """그 파일에서 이름이 name 인 함수의 몸에 environ · getenv 가 나오는가."""
            tree = ast.parse(path.read_text(encoding="utf-8"))
            found = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name]
            self.assertTrue(found, name)
            return any(getattr(x, "attr", getattr(x, "id", "")) in ("environ", "getenv") for f in found for x in ast.walk(f))
        self.assertFalse(reads_environment(SCRIPTS / "repo_defaults.py", "gate_on"))
        self.assertFalse(reads_environment(SCRIPTS / "repo_defaults.py", "merge_layers"))
        self.assertTrue(reads_environment(SCRIPTS / "state_path.py", "resolve_session_id"))   # 양성 대조 — 탐침이 환경 읽기를 본다


class TierDefaults(unittest.TestCase):          # AC3
    def test_no_settings_gives_builtin_tiers(self):
        out = rd.merge_layers(None, None, None, [])
        self.assertEqual([out["values"][k] for k in rd.TIER_KEYS],
                         ["fable", "high", "opus", "high", "sonnet", "high", "haiku", "high"])
        self.assertIsNone(out["values"]["codex_profile"])
        self.assertTrue(all(out["sources"][k] == "기본값" for k in rd.TIER_KEYS))
        self.assertEqual(out["user_errors"], [])

    def test_constants(self):
        self.assertEqual(rd.TIER_NAMES, ("top", "strong", "standard", "light"))
        self.assertEqual(rd.TIER_KEYS, ("model_top", "effort_top", "model_strong", "effort_strong",
                                        "model_standard", "effort_standard", "model_light", "effort_light"))
        self.assertEqual(rd.USER_LAYER_KEYS, rd.TIER_KEYS + ("codex_profile",))
        self.assertEqual((rd.CODEX_PROFILE_KEY, rd.USER_SETTINGS_FILE), ("codex_profile", "devbrew.md"))
        self.assertEqual(set(rd.MODEL_NAMES), {"fable", "opus", "sonnet", "haiku"})
        self.assertEqual(set(rd.EFFORT_NAMES), {"low", "medium", "high", "xhigh", "max"})


class TierLayers(unittest.TestCase):            # AC1 · AC2
    def test_repo_over_user_over_default(self):
        out = rd.merge_layers(None, {"model_strong": "sonnet"}, "레포 설정@x", [],
                              user={"model_strong": "fable", "effort_top": "max"}, user_label="사용자 설정")
        self.assertEqual(out["values"]["model_strong"], "sonnet")
        self.assertEqual(out["sources"]["model_strong"], "레포 설정@x")
        self.assertEqual(out["values"]["effort_top"], "max")
        self.assertEqual(out["sources"]["effort_top"], "사용자 설정")
        self.assertEqual(out["values"]["model_top"], "fable")
        self.assertEqual(out["sources"]["model_top"], "기본값")
        self.assertEqual((out["errors"], out["user_errors"]), ([], []))

    def test_user_codex_profile(self):
        out = rd.merge_layers(None, None, None, [], user={"codex_profile": '"deep"'}, user_label="사용자 설정(x)")
        self.assertEqual((out["values"]["codex_profile"], out["sources"]["codex_profile"]), ("deep", "사용자 설정(x)"))

    def test_roadmap_layer_rejects_tier_key(self):
        for key in rd.USER_LAYER_KEYS:
            out = rd.merge_layers({key: "opus"}, None, None, [])
            self.assertTrue(any("받지 않는다" in e and key in e for e in out["errors"]), key)
            self.assertEqual(out["user_errors"], [], key)
            self.assertIn("사용자 설정 파일(devbrew.md)로 옮긴다", out["errors"][0], key)
        out = rd.merge_layers({"branch_prefix": "x/"}, None, None, [])
        self.assertIn("레포 설정 파일(.devbrew.md)로 옮긴다", out["errors"][0])   # 레포 몫 키는 옮길 곳이 하나다

    def test_user_layer_rejects_repo_only_key(self):
        out = rd.merge_layers(None, None, None, [], user={"specs_dir": "x/"})
        self.assertEqual(out["errors"], [])
        self.assertTrue(out["user_errors"])
        self.assertIn("specs_dir", out["user_errors"][0])
        self.assertIn("받지 않는다", out["user_errors"][0])
        self.assertTrue(out["user_errors"][0].startswith("사용자 설정 은"), out["user_errors"][0])   # 기본 라벨
        self.assertEqual(out["values"]["specs_dir"], rd.SPECS_DIR)   # 사용자 층 없이 값을 낸다

    def test_user_layer_unknown_key_and_bad_value_are_user_errors(self):
        out = rd.merge_layers(None, None, None, [], user={"modle_top": "opus"})
        self.assertEqual(out["errors"], [])
        self.assertTrue(any("modle_top" in e for e in out["user_errors"]))
        out = rd.merge_layers(None, None, None, [], user={"model_top": "Opus"})
        self.assertEqual(out["errors"], [])
        self.assertIsNone(out["values"]["model_top"])
        self.assertTrue(any("model_top" in e for e in out["user_errors"]))

    def test_user_errors_also_go_to_warnings_once(self):
        out = rd.merge_layers(None, None, None, [], user={"specs_dir": "x/"})
        self.assertEqual(out["warnings"], ["사용자 설정 경고: " + out["user_errors"][0]])

    def test_user_layer_with_errors_does_not_shadow_repo_layer(self):
        out = rd.merge_layers(None, {"model_top": "opus"}, "r", [], user={"model_top": "Opus"})
        self.assertEqual((out["values"]["model_top"], out["user_errors"]), ("opus", []))   # 위 층이 이기면 아래 층 값은 보지 않는다

    def test_fable_accepted_anywhere(self):
        out = rd.merge_layers(None, {"model_light": "fable"}, "r", [])
        self.assertEqual((out["values"]["model_light"], out["errors"]), ("fable", []))
        out = rd.merge_layers(None, None, None, [], user={k: "fable" for k in rd.TIER_KEYS if k.startswith("model_")})
        self.assertEqual((out["errors"], out["user_errors"]), ([], []))


class TierValueCheck(unittest.TestCase):        # Review Focus 3
    def test_bad_values_are_errors_not_defaults(self):
        for meta in ({"model_strong": "Opus"}, {"model_strong": "opus-5.5"}, {"effort_top": "HIGH"},
                     {"effort_light": "ultra"}, {"model_top": ""}, {"model_top": "claude-opus-5-5"}):
            out = rd.merge_layers(None, meta, "r", [])
            self.assertTrue(out["errors"], meta)
            self.assertIn(next(iter(meta)), out["errors"][0], meta)
            self.assertIsNone(out["values"][next(iter(meta))], meta)

    def test_every_listed_value_passes(self):
        for name in rd.MODEL_NAMES:
            self.assertEqual(rd.merge_layers(None, {"model_standard": name}, "r", [])["values"]["model_standard"], name)
        for name in rd.EFFORT_NAMES:
            self.assertEqual(rd.merge_layers(None, {"effort_standard": "'%s'" % name}, "r", [])["values"]["effort_standard"], name)

    def test_codex_profile_shape(self):
        for bad in ("../x", "a/b", "a.b", "", "x" * 65, "a b", "한글", "deep\nx", "~x", "-c", "_x", "-"):
            out = rd.merge_layers(None, {"codex_profile": bad}, "r", [])
            self.assertTrue(out["errors"], bad)
            self.assertIsNone(out["values"]["codex_profile"], bad)
        # 값은 합치기 앞에서 양끝을 벗기므로 합치기 통과로는 끝 개행이 보이지 않는다 — 검사 함수에 날것으로 준다(`$` 는 끝 개행 앞에서도 맞는다)
        self.assertIsNotNone(rd._user_layer_value("codex_profile", "deep\n"))
        self.assertIn("첫 글자는 영문 글자 · 숫자", rd._user_layer_value("codex_profile", "-c"))
        for good in ("deep_1", "a-B-9", "x" * 64, "a-b_1", "0x"):
            self.assertEqual(rd.merge_layers(None, {"codex_profile": good}, "r", [])["values"]["codex_profile"], good)


class UserLayerPath(unittest.TestCase):         # Review Focus 2
    def env(self, value):
        from unittest import mock
        p = mock.patch.dict("os.environ", {"CLAUDE_CONFIG_DIR": value})
        p.start()
        self.addCleanup(p.stop)

    def test_empty_or_missing_dir_means_no_file(self):
        import os, tempfile
        self.env("")
        self.assertEqual(rd.user_settings_path(), str(Path.home() / ".claude" / "devbrew.md"))
        missing = os.path.join(tempfile.mkdtemp(), "no-such-dir")
        self.addCleanup(__import__("shutil").rmtree, os.path.dirname(missing), True)
        self.env(missing)
        path = os.path.join(missing, "devbrew.md")
        self.assertEqual(rd.user_settings_path(), path)
        self.assertEqual(rd.read_user_file(), (None, "사용자 설정(%s)" % path))

    def test_file_is_read_and_broken_file_is_user_error(self):
        import os, tempfile
        d = tempfile.mkdtemp()
        self.addCleanup(__import__("shutil").rmtree, d, True)
        self.env(d)
        path = os.path.join(d, "devbrew.md")
        Path(path).write_text("---\nmodel_top: opus\n---\n본문\n", encoding="utf-8")
        self.assertEqual(rd.read_user_file(), ({"model_top": "opus"}, "사용자 설정(%s)" % path))
        Path(path).write_text("   \n", encoding="utf-8")
        self.assertEqual(rd.read_user_file(), (None, "사용자 설정(%s)" % path))   # 공백뿐이면 층이 없다
        Path(path).write_text("본문만\n", encoding="utf-8")
        with self.assertRaises(rd.SettingsError) as c0:   # 머리말이 없는 글은 오류(#416-2)
            rd.read_user_file()
        self.assertIn("머리말이 없다", str(c0.exception))
        Path(path).write_text("---\nmodel_top: opus\n", encoding="utf-8")
        with self.assertRaises(rd.SettingsError) as c:
            rd.read_user_file()
        self.assertEqual(c.exception.where, "user")
        self.assertIn(path, str(c.exception))
        Path(path).write_bytes(b"---\nmodel_top: \xff\n---\n")
        with self.assertRaises(rd.SettingsError) as c:
            rd.read_user_file()
        self.assertEqual(c.exception.where, "user")


def _git_fixture(test):
    """임시 레포(기본 브랜치 trunk · 원격은 로컬 bare · origin/HEAD 있음)와 빈 사용자 설정 폴더 — (work, 설정 폴더)."""
    import os, subprocess, tempfile
    from unittest import mock
    tmp = os.path.realpath(tempfile.mkdtemp())
    test.addCleanup(__import__("shutil").rmtree, tmp, True)
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    work, remote, conf = os.path.join(tmp, "work"), os.path.join(tmp, "remote.git"), os.path.join(tmp, "conf")
    os.mkdir(conf)

    def g(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                        *args], check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    g("init", "-q", "--bare", "-b", "trunk", remote)
    g("init", "-q", "-b", "trunk", work)
    g("-C", work, "commit", "-q", "--allow-empty", "-m", "init")
    g("-C", work, "remote", "add", "origin", remote)
    g("-C", work, "push", "-q", "origin", "trunk")
    g("-C", work, "remote", "set-head", "origin", "--auto")
    p = mock.patch.dict("os.environ", {"CLAUDE_CONFIG_DIR": conf})
    p.start()
    test.addCleanup(p.stop)
    return work, conf


def _main(*argv):
    import contextlib, io
    err, out = io.StringIO(), io.StringIO()
    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
        rc = rd.main(list(argv))
    return rc, out.getvalue(), err.getvalue()


class RefusedRepo(unittest.TestCase):
    def test_refused_repo_is_not_called_non_repo(self):
        """git 이 거부한 레포(주인이 다른 폴더 등)는 레포가 아니라고 하지 않고 git 의 말을 싣는다."""
        import os, tempfile
        from unittest import mock
        work, _conf = _git_fixture(self)
        env = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}   # 이 컴퓨터의 safe.directory 를 읽지 않는다
        with mock.patch.dict("os.environ", env):
            self.assertEqual(_main("default-branch", "--root", work)[:2], (0, "trunk\n"))   # 전제 — 거부가 없으면 읽는다
            with mock.patch.dict("os.environ", {"GIT_TEST_ASSUME_DIFFERENT_OWNER": "1"}):
                rc, out, err = _main("default-branch", "--root", work)
        self.assertEqual((rc, out), (3, ""), err)
        self.assertIn("작업 트리를 확인하지 못했다: %s — " % work, err)
        self.assertIn("dubious ownership", err)
        self.assertNotIn("git 레포가 아니다", err)
        self.assertEqual(len(err.splitlines()), 1, err)
        plain = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, plain, True)
        rc, out, err = _main("default-branch", "--root", plain)   # 짝 — 저장소가 아니라는 답은 그대로다
        self.assertEqual((rc, out), (3, ""), err)
        self.assertIn("git 레포가 아니다: %s" % plain, err)


class SettingsFileMode(unittest.TestCase):
    def commit(self, link):
        """기본 브랜치에 `.devbrew.md` 를 실행 비트가 붙은 파일로, link 면 링크로 올린다 — (work, git 이 적은 모드)."""
        import os, subprocess
        work, _conf = _git_fixture(self)
        real = Path(work, "real.md" if link else ".devbrew.md")
        real.write_text("---\nspecs_dir: x/\n---\n", encoding="utf-8")
        real.chmod(0o755)
        if link:
            os.symlink("real.md", os.path.join(work, ".devbrew.md"))
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

        def g(*args):
            return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                                   "-C", work, *args], check=True, env=env, capture_output=True, encoding="utf-8").stdout
        g("add", "-A")
        g("commit", "-qm", "s")
        g("push", "-q", "origin", "trunk")
        return work, g("ls-tree", "origin/trunk", "--", ".devbrew.md").split(" ")[0]

    def test_executable_settings_file_is_read(self):
        work, mode = self.commit(link=False)
        self.assertEqual(mode, "100755")
        rc, out, err = _main("get", "specs_dir", "--root", work)
        self.assertEqual((rc, out), (0, "x/\n"), err)

    def test_linked_settings_file_is_refused(self):   # 양의 짝 — 링크는 실행 파일을 가리켜도 거절한다
        work, mode = self.commit(link=True)
        self.assertEqual(mode, "120000")
        with self.assertRaises(rd.SettingsError) as ctx:
            rd.resolve(work)
        self.assertEqual(ctx.exception.kind, "not_regular_file")
        rc, out, _err = _main("get", "specs_dir", "--root", work)
        self.assertEqual((rc, out), (3, ""))


class UserLayerErrorScope(unittest.TestCase):   # D3.4 · Review Focus 1
    def write_user(self, conf, text):
        import os
        Path(os.path.join(conf, "devbrew.md")).write_text(text, encoding="utf-8")

    def check_scope(self, root, conf, text, needle):
        self.write_user(conf, text)
        for key in ("specs_dir", "branch_prefix"):
            rc, out, err = _main("get", key, "--root", root)
            self.assertEqual(rc, 0, (text, key, err))
            self.assertTrue(out.strip(), (text, key))
            self.assertEqual(err.count(needle), 1, (text, key, err))   # 경고로 한 번
            self.assertIn("사용자 설정 경고: ", err)
        for key in ("model_top", "effort_light", "codex_profile"):
            rc, out, err = _main("get", key, "--root", root)
            self.assertEqual((rc, out), (3, ""), (text, key, err))
            self.assertEqual(err.count(needle), 1, (text, key, err))   # 멈출 때도 한 번만
            self.assertNotIn("사용자 설정 경고: ", err)

    def test_typo_in_user_file_blocks_only_tier_keys(self):
        work, conf = _git_fixture(self)
        self.check_scope(work, conf, "---\nspecs_dir: x/\n---\n", "받지 않는다(specs_dir)")
        self.check_scope(work, conf, "---\nmodel_top: Opus\n---\n", "'Opus'")
        self.check_scope(work, conf, "---\nmodel_top: opus\n", "닫히지 않았다")

    def test_outside_repo_reads_user_layer(self):
        import os, tempfile
        _work, conf = _git_fixture(self)
        outside = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, outside, True)
        self.assertTrue(rd._outside_repo(outside))
        self.write_user(conf, "---\nmodel_strong: sonnet\neffort_strong: max\n---\n")
        rc, out, err = _main("get", "model_strong", "--root", outside)
        self.assertEqual((rc, out), (0, "sonnet\n"), err)
        self.assertIn("값의 출처: 사용자 설정(%s)(model_strong)" % os.path.join(conf, "devbrew.md"), err)
        rc, out, _err = _main("get", "model_top", "--root", outside)
        self.assertEqual((rc, out), (0, "fable\n"))
        self.check_scope(outside, conf, "---\ntest_command: x\n---\n", "받지 않는다(test_command)")

    def test_user_layer_in_repo_and_repo_wins(self):
        import os, subprocess
        work, conf = _git_fixture(self)
        self.write_user(conf, "---\nmodel_strong: sonnet\neffort_top: max\n---\n")
        rc, out, err = _main("get", "model_strong", "--root", work)
        self.assertEqual((rc, out), (0, "sonnet\n"), err)
        Path(work, ".devbrew.md").write_text("---\nmodel_strong: haiku\n---\n", encoding="utf-8")
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        for args in (("add", ".devbrew.md"), ("commit", "-qm", "s"), ("push", "-q", "origin", "trunk")):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                            "-C", work, *args], check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        rc, out, err = _main("get", "model_strong", "--root", work)
        self.assertEqual((rc, out), (0, "haiku\n"), err)
        self.assertEqual(_main("get", "effort_top", "--root", work)[:2], (0, "max\n"))
        self.assertEqual(rd.resolve(work)["sources"]["effort_top"], "사용자 설정(%s)" % os.path.join(conf, "devbrew.md"))

    def test_repo_layer_error_still_blocks_every_key(self):   # 레포 층 오류는 지금처럼 어느 키든 멈춘다
        real = rd.resolve
        rd.resolve = lambda *_a, **_k: rd.merge_layers(None, {"walk_table": "/abs"}, LABEL, [])
        self.addCleanup(setattr, rd, "resolve", real)
        work, _conf = _git_fixture(self)
        for key in ("specs_dir", "model_top"):
            self.assertEqual(_main("get", key, "--root", work)[0], 3, key)

    def test_resolve_keeps_unreadable_user_file_as_user_error(self):
        work, conf = _git_fixture(self)
        self.write_user(conf, "---\nmodel_top: opus\nmodel_top: sonnet\n---\n")
        out = rd.resolve(work)
        self.assertEqual(out["errors"], [])
        self.assertEqual(len(out["user_errors"]), 1)
        self.assertIn("같은 키가 둘", out["user_errors"][0])
        self.assertIn("사용자 설정 경고: " + out["user_errors"][0], out["warnings"])
        self.assertEqual(out["values"]["model_top"], "fable")

    def test_resolve_reports_user_file_it_cannot_open(self):   # 설정 파일 자리에 폴더가 있다
        import os
        work, conf = _git_fixture(self)
        os.mkdir(os.path.join(conf, "devbrew.md"))
        out = rd.resolve(work)
        self.assertEqual(out["errors"], [])
        self.assertEqual(len(out["user_errors"]), 1, out["user_errors"])
        self.assertIn("읽지 못했다", out["user_errors"][0])
        self.assertEqual(out["values"]["model_top"], "fable")


class OutputHeaderAndOutsideLabel(unittest.TestCase):   # #416-1 · 3 · 4
    ROOT = Path(__file__).resolve().parents[3]

    def run_get(self, script, root):
        import os, subprocess, tempfile
        conf = tempfile.mkdtemp()
        self.addCleanup(__import__("shutil").rmtree, conf, True)
        env = dict(os.environ, CLAUDE_CONFIG_DIR=conf, GIT_CEILING_DIRECTORIES=os.path.dirname(root))
        return subprocess.run([sys.executable, str(self.ROOT / script), "get", "specs_dir", "--root", root],
                              env=env, capture_output=True, text=True, encoding="utf-8")

    def make_outside(self):
        import os, tempfile
        outside = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, outside, True)
        return outside

    def test_header_follows_the_plugin(self):
        outside = self.make_outside()
        for script, head in (("plugins/spec-distill/scripts/repo_defaults.py", "[spec-distill] "),
                             ("plugins/quality-gates/scripts/repo_defaults.py", "[quality-gates] "),
                             ("shared/settings/repo_defaults.py", "[devbrew] ")):
            r = self.run_get(script, outside)
            self.assertTrue(r.stderr.startswith(head), (script, r.stderr))

    def test_outside_label(self):
        r = self.run_get("plugins/spec-distill/scripts/repo_defaults.py", self.make_outside())
        self.assertIn("값의 출처: 기본값(git 레포 밖)(specs_dir)", r.stderr)
        self.assertNotIn("기본 브랜치 없음", r.stderr)

    def test_no_default_branch_label_unchanged(self):
        import os, subprocess, tempfile
        repo = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, repo, True)
        subprocess.run(["git", "init", "-q", repo], check=True)
        r = self.run_get("plugins/spec-distill/scripts/repo_defaults.py", repo)
        self.assertIn("값의 출처: 기본값(기본 브랜치 없음 — 설정 파일 못 읽음)(specs_dir)", r.stderr)

    def test_resolve_anywhere_both_sides(self):
        work, _conf = _git_fixture(self)
        self.assertEqual(rd.resolve_anywhere(self.make_outside())["sources"]["model_top"], "기본값(git 레포 밖)")
        self.assertEqual(rd.resolve_anywhere(work)["values"], rd.resolve(work)["values"])


class UserFileShape(unittest.TestCase):   # #416-2 · 5
    HOME_MISSING = "홈 폴더를 찾지 못해 사용자 설정 파일을 읽지 못했다 — `CLAUDE_CONFIG_DIR` 을 정한다"

    def outside(self):
        import os, tempfile
        d = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(__import__("shutil").rmtree, d, True)
        return d

    def test_other_key_warns_not_stops(self):
        import os
        _work, conf = _git_fixture(self)
        Path(os.path.join(conf, "devbrew.md")).write_text("model_top: opus\n", encoding="utf-8")
        rc, out, err = _main("get", "specs_dir", "--root", self.outside())
        self.assertEqual((rc, out), (0, "docs/superpowers/specs/\n"), err)
        self.assertIn("사용자 설정 경고: ", err)
        self.assertIn("머리말이 없다", err)

    def test_roadmap_layer_without_frontmatter_stays_empty(self):
        self.assertEqual(rd.strict_frontmatter("본문만\n", "roadmap", "r.md"), {})

    def test_home_missing(self):
        from unittest import mock
        outside = self.outside()
        for exc in (RuntimeError("no home"), KeyError("HOME")):
            with mock.patch.dict("os.environ", {"CLAUDE_CONFIG_DIR": ""}), \
                    mock.patch.object(rd.Path, "home", side_effect=exc):
                with self.assertRaises(rd.SettingsError) as ctx:
                    rd.user_settings_path()
                self.assertEqual(ctx.exception.where, "user")
                self.assertEqual(str(ctx.exception), self.HOME_MISSING)
                self.assertIn(self.HOME_MISSING, rd.resolve_anywhere(outside)["user_errors"])
                self.assertEqual(rd.main(["get", "specs_dir", "--root", outside]), 0)


# 옛 키가 해결자에서 빠졌다는 확인은 test_model_routing_docs.py 의 ReviewModelGone.test_resolver_rejects_old_key 가 한다.


if __name__ == "__main__":
    unittest.main()
