#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout 의 시작 글(`herdr/lookout/boot.py`) — Lookout AC8 의 「수집기를 찾는 길」(§4 · 결정 B37).

시작 글은 하위 프로세스 `[sys.executable, "-c", <boot.py 의 글>, …]` 로 부른다 — 화면이 부르는 꼴 그대로다.
Claude Code 설정 폴더는 TMPDIR 아래 임시 폴더(`CLAUDE_CONFIG_DIR`)이고 `HOME` 도 임시 폴더라 실제 `~/.claude` 는
읽지 않는다. 가짜 수집기는 받은 인자를 JSON 으로 찍는 세 줄짜리 파이썬 파일이다. 설치 판 값(`"1.9.0"` ·
`"1.10.0"` 등)은 지어낸 것이다 — 이 플러그인의 판이 아니다.

`Boot` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 7). 도우미와 `More` 의 시험은 구현이 더했다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_boot.py
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BOOT = Path(__file__).resolve().parents[1] / "herdr" / "lookout" / "boot.py"

FAKE_COLLECTOR = """import json, sys
print(json.dumps({"version": %r, "argv": sys.argv[1:]}))
sys.exit(%d)
"""


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="lookout-boot-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.config = self.tmp / "claude-config"
        self.reset()

    def reset(self):
        shutil.rmtree(self.config, True)
        (self.config / "plugins").mkdir(parents=True)
        self.registry = {"version": 2, "plugins": {}}

    def write_registry(self, text):
        (self.config / "plugins" / "installed_plugins.json").write_text(text, encoding="utf-8")

    def fake_collector(self, version, exit_code=0, folder=None):
        folder = folder or self.tmp / "dev" / version
        script = folder / "scripts" / "lookout_collect.py"
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text(FAKE_COLLECTOR % (version, exit_code), encoding="utf-8")
        return script

    def install(self, name, version, collector, remove=False, exit_code=0):
        folder = self.tmp / "cache" / name.replace("@", "-at-") / version
        folder.mkdir(parents=True, exist_ok=True)
        if collector:
            self.fake_collector(version, exit_code, folder)
        if remove:
            shutil.rmtree(folder)
        entry = {"scope": "user", "installPath": str(folder), "version": version}
        self.registry["plugins"].setdefault(name, []).append(entry)
        self.write_registry(json.dumps(self.registry))

    def env(self, **extra):
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CONFIG_DIR"}
        env.update(CLAUDE_CONFIG_DIR=str(self.config), HOME=str(self.tmp / "user"))
        env.update(extra)
        return env

    def boot(self, *args, env=None, cwd=None):
        text = BOOT.read_text(encoding="utf-8")
        done = subprocess.run([sys.executable, "-c", text] + list(args), env=env or self.env(), cwd=cwd,
                              capture_output=True, text=True, encoding="utf-8", timeout=60)
        return done.returncode, done.stdout, done.stderr


class Boot(Base):
    def test_runs_the_newest_installed_collector(self):
        self.install("spec-distill@any-market", "1.9.0", collector=True)
        self.install("spec-distill@any-market", "1.10.0", collector=True)     # 글자 차례로는 1.9.0 이 뒤다
        rc, out, _err = self.boot("status", "--no-github", "/a b/한글 '폴더'")
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out), {"version": "1.10.0", "argv": ["status", "--no-github", "/a b/한글 '폴더'"]})

    def test_skips_versions_without_a_collector(self):
        self.install("spec-distill@any-market", "2.0.0", collector=False)     # 수집기가 생기기 전의 판
        self.install("spec-distill@any-market", "1.0.0", collector=True)
        self.assertEqual(json.loads(self.boot("status", "/w")[1])["version"], "1.0.0")

    def test_other_plugins_are_ignored(self):
        self.install("quality-gates@any-market", "9.0.0", collector=True)
        rc, out, err = self.boot("status", "/w")
        self.assertEqual((rc, out), (3, ""))
        self.assertTrue(err.strip())

    def test_not_found_cases(self):
        for name, make in (("설치 기록 없음", lambda: None),
                           ("기록이 JSON 이 아님", lambda: self.write_registry("{")),
                           ("설치 폴더가 사라짐", lambda: self.install("spec-distill@m", "1.0.0", collector=True, remove=True))):
            with self.subTest(name):
                self.reset()
                make()
                rc, out, _err = self.boot("status", "/w")
                self.assertEqual((rc, out), (3, ""))

    def test_collector_exit_code_and_output_pass_through(self):
        self.install("spec-distill@m", "1.0.0", collector=True, exit_code=2)
        self.assertEqual(self.boot("status")[0], 2)

    def test_no_argument_picks_another_collector(self):     # 결정 B37 — 받은 인자는 모두 수집기의 것이다
        self.install("spec-distill@m", "1.0.0", collector=True)
        mine = self.fake_collector("dev")
        got = json.loads(self.boot("--collector", str(mine), "status", "/w")[1])
        self.assertEqual(got, {"version": "1.0.0", "argv": ["--collector", str(mine), "status", "/w"]})


class More(Base):
    def test_default_config_folder_is_dot_claude_under_home(self):    # CLAUDE_CONFIG_DIR 이 없을 때
        home = self.tmp / "user"
        self.config = home / ".claude"
        self.reset()
        self.install("spec-distill@m", "1.0.0", collector=True)
        env = {k: v for k, v in self.env().items() if k != "CLAUDE_CONFIG_DIR"}
        rc, out, _err = self.boot("status", env=env)
        self.assertEqual((rc, json.loads(out)["version"]), (0, "1.0.0"))

    def test_not_found_reason_is_one_line_on_stderr(self):
        self.write_registry("{")
        _rc, _out, err = self.boot("status")
        self.assertEqual(len(err.strip().splitlines()), 1, err)

    def test_registry_of_another_shape_is_not_found(self):
        for text in ("[]", '{"plugins": []}', '{"plugins": {"spec-distill@m": {"installPath": "/"}}}',
                     '{"plugins": {"spec-distill@m": [null, {"version": "1.0.0"}]}}'):
            with self.subTest(text):
                self.write_registry(text)
                self.assertEqual(self.boot("status")[:2], (3, ""))

    def test_a_version_not_made_of_numbers_loses_to_numbered_ones(self):
        self.install("spec-distill@m", "abc1234", collector=True)
        self.install("spec-distill@m", "0.1.0", collector=True)
        self.assertEqual(json.loads(self.boot("status")[1])["version"], "0.1.0")
        self.reset()
        self.install("spec-distill@m", "abc1234", collector=True)              # 그것뿐이면 그것을 고른다
        self.assertEqual(json.loads(self.boot("status")[1])["version"], "abc1234")

    def test_modules_in_the_current_folder_are_not_imported(self):       # -c 로 돌면 현재 폴더가 경로 맨 앞이다
        self.install("spec-distill@m", "1.0.0", collector=True)
        here = self.tmp / "repo"
        here.mkdir()
        (here / "json.py").write_text("raise SystemExit(99)\n", encoding="utf-8")
        rc, out, _err = self.boot("status", cwd=str(here))
        self.assertEqual((rc, json.loads(out)["version"]), (0, "1.0.0"))


if __name__ == "__main__":
    unittest.main()
