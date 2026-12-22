#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout 을 herdr 에 넣고 여는 스크립트(`scripts/lookout_install.py`) — Lookout AC16(결정 B33).

스크립트는 하위 프로세스로 부른다. herdr 홈은 TMPDIR 아래 임시 폴더(`HERDR_APP_HOME`)이고, `herdr-app` 은 임시 `bin/` 의
가짜다 — `PATH` 는 그 `bin/` 하나뿐이라 실제 `herdr-app` 은 불리지 않는다. 가짜는 받은 인자를 로그 파일에 한 줄씩 적고,
`status` 에는 환경 변수 `FAKE_HERDR_STATUS` 가 가리키는 파일의 글을 낸다(꼴은 Task 1 Step 4 에서 실제 창으로 본 것).
`FAKE_HERDR_LATE=<n>` 이면 `do` 를 처음 n 번 거절한다 — herdr 는 새 mod 폴더를 몇 초 뒤에야 알아본다.
`FAKE_HERDR_TOGGLE=1` 이면 `do` 가 `status` 의 덮개를 여닫고, 열 때는 열고도 실패로 답한다.

`Install` 의 시험 가운데 아홉은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 5). 도우미와 `More` 의 시험은 구현이
더했다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_install.py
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

SD = Path(__file__).resolve().parents[1]
SCRIPT = SD / "scripts" / "lookout_install.py"
SOURCE = SD / "herdr" / "lookout"
VERSION = json.loads((SD / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
MARKER = ".lookout-install.json"
CLOSED = {"zoom": 0.9, "layout": "main", "floats": {}, "overlays": [], "errors": []}

FAKE = """#!%s
import json, os, sys
with open(os.environ["FAKE_HERDR_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
fail = os.environ.get("FAKE_HERDR_FAIL")
if fail:
    sys.stderr.write(fail + "\\n")
    sys.exit(1)
if sys.argv[1:2] == ["do"] and int(os.environ.get("FAKE_HERDR_LATE", "0")) > 0:
    with open(os.environ["FAKE_HERDR_LOG"], encoding="utf-8") as f:
        asked = sum(json.loads(line)[:1] == ["do"] for line in f)
    if asked <= int(os.environ["FAKE_HERDR_LATE"]):
        json.dump({"error": 'no mod folder "lookout"'}, sys.stdout)
        sys.exit(1)
if sys.argv[1:2] == ["do"] and os.environ.get("FAKE_HERDR_TOGGLE"):
    with open(os.environ["FAKE_HERDR_STATUS"], encoding="utf-8") as f:
        now = json.load(f)
    was_open = "lookout" in now["overlays"]
    now["overlays"] = [] if was_open else ["lookout"]
    with open(os.environ["FAKE_HERDR_STATUS"], "w", encoding="utf-8") as f:
        json.dump(now, f)
    if not was_open:
        sys.stderr.write("the window did not answer\\n")
        sys.exit(1)
if sys.argv[1:2] == ["status"]:
    with open(os.environ["FAKE_HERDR_STATUS"], encoding="utf-8") as f:
        sys.stdout.write(f.read())
"""


def files_under(folder: Path) -> list:
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p.name != MARKER)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="lookout-install-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.home = self.tmp / "herdr-home"
        self.target = self.home / "mods" / "lookout"
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        fake = self.bin / "herdr-app"
        fake.write_text(FAKE % sys.executable, encoding="utf-8")
        fake.chmod(0o755)
        (self.tmp / "nothing").mkdir()
        self.log = self.tmp / "calls.log"
        self.status = self.tmp / "status.json"
        self.status.write_text(json.dumps(CLOSED), encoding="utf-8")

    def env(self, path_without_herdr=False, **extra):
        env = {k: v for k, v in os.environ.items() if k not in ("HERDR_APP_HOME", "FAKE_HERDR_FAIL")}
        env.update(HERDR_APP_HOME=str(self.home), HOME=str(self.tmp / "user"),   # 기본 경로로 새어도 실제 홈이 아니다
                   FAKE_HERDR_LOG=str(self.log), FAKE_HERDR_STATUS=str(self.status),
                   PATH=str(self.tmp / "nothing") if path_without_herdr else str(self.bin))
        env.update(extra)
        return env

    def run_install(self, path_without_herdr=False, env=None):
        done = subprocess.run([sys.executable, str(SCRIPT)], env=env or self.env(path_without_herdr),
                              capture_output=True, text=True, encoding="utf-8", timeout=60)
        return done.returncode, done.stdout + done.stderr

    def calls(self, kind):
        if not self.log.exists():
            return []
        rows = [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]
        return [row for row in rows if row[:1] == [kind]]

    def clear_calls(self):
        if self.log.exists():
            self.log.unlink()

    def status_says_open(self):
        self.status.write_text(json.dumps(dict(CLOSED, overlays=["lookout", "layout"])), encoding="utf-8")

    def marker(self):
        return json.loads((self.target / MARKER).read_text(encoding="utf-8"))

    def write_marker(self, value):
        (self.target / MARKER).write_text(json.dumps(value), encoding="utf-8")

    def shipped(self):
        return files_under(self.target)

    def source_files(self):
        return files_under(SOURCE)


class Install(Base):
    def test_installs_when_absent_and_opens(self):
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker(), {"installed_by": "spec-distill", "version": VERSION})
        self.assertEqual(self.shipped(), self.source_files())        # 원본의 파일이 모두 깔렸다
        self.assertEqual([(c[1], json.loads(c[2])) for c in self.calls("do")], [("mod.open", {"name": "lookout"})])

    def test_same_version_is_left_alone(self):
        self.run_install()
        (self.target / "main.js").write_text("// 손댄 것\n", encoding="utf-8")
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual((self.target / "main.js").read_text(encoding="utf-8"), "// 손댄 것\n")

    def test_other_version_is_replaced_whole(self):
        self.run_install()
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        (self.target / "gpui-kit.d.ts").write_text("x", encoding="utf-8")   # herdr 가 써 넣은 파일
        (self.target / "gone.js").write_text("x", encoding="utf-8")         # 옛 판에만 있던 파일
        rc, _out = self.run_install()
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker()["version"], VERSION)
        self.assertEqual(self.shipped(), self.source_files())

    def test_foreign_folder_is_not_touched(self):           # 판 표지가 없다
        self.target.mkdir(parents=True)
        (self.target / "main.js").write_text("// 남의 것\n", encoding="utf-8")
        rc, _out = self.run_install()
        self.assertEqual(rc, 4)
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), ["main.js"])
        self.assertEqual(self.calls("do"), [])

    def test_marker_from_someone_else_is_foreign(self):
        self.target.mkdir(parents=True)
        self.write_marker({"installed_by": "other", "version": VERSION})
        self.assertEqual(self.run_install()[0], 4)

    def test_broken_marker_is_foreign(self):
        self.target.mkdir(parents=True)
        (self.target / ".lookout-install.json").write_text("{", encoding="utf-8")
        self.assertEqual(self.run_install()[0], 4)

    def test_already_open_is_not_toggled(self):
        self.run_install()
        self.status_says_open()                              # Task 1 Step 4 에서 본 꼴
        self.clear_calls()
        self.assertEqual(self.run_install()[0], 0)
        self.assertEqual(self.calls("do"), [])

    def test_without_herdr_app(self):
        rc, _out = self.run_install(path_without_herdr=True)
        self.assertEqual(rc, 3)
        self.assertFalse(self.target.exists())

    def test_source_folder_has_no_marker(self):
        self.assertFalse((SOURCE / ".lookout-install.json").exists())


class More(Base):
    """구현이 더한 시험 — 갈래의 나머지와 기본 경로 · 임시 폴더."""

    def test_status_is_asked_before_opening(self):
        self.run_install()
        self.assertEqual([c[0] for c in self.calls("status") + self.calls("do")], ["status", "do"])

    def test_other_overlays_do_not_count_as_open(self):     # Task 1 Step 4 — 다른 알림 덮개가 떠 있던 꼴
        self.status.write_text(json.dumps(dict(CLOSED, overlays=["toast", "layout"])), encoding="utf-8")
        self.assertEqual(self.run_install()[0], 0)
        self.assertEqual([c[1] for c in self.calls("do")], ["mod.open"])

    def test_foreign_folder_asks_herdr_nothing(self):
        self.target.mkdir(parents=True)
        self.write_marker({"installed_by": "other", "version": VERSION})
        rc, out = self.run_install()
        self.assertEqual(rc, 4)
        self.assertEqual(self.calls("status"), [])
        self.assertIn(str(self.target), out)

    def test_herdr_app_failure_passes_its_error(self):
        rc, out = self.run_install(env=self.env(FAKE_HERDR_FAIL="가짜 herdr 오류 7"))
        self.assertEqual(rc, 5)
        self.assertIn("가짜 herdr 오류 7", out)

    def test_no_temporary_folder_is_left(self):
        self.run_install()
        self.assertEqual(sorted(p.name for p in self.home.iterdir()), ["mods"])
        self.assertEqual(sorted(p.name for p in (self.home / "mods").iterdir()), ["lookout"])
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        self.run_install()
        self.assertEqual(sorted(p.name for p in self.home.iterdir()), ["mods"])
        self.assertEqual(sorted(p.name for p in (self.home / "mods").iterdir()), ["lookout"])

    def test_versions_are_shown(self):
        _rc, out = self.run_install()
        self.assertIn(VERSION, out)
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        _rc, out = self.run_install()
        self.assertIn("0.0.1-older", out)
        self.assertIn(VERSION, out)

    def test_default_home_comes_from_repo_defaults(self):
        sys.path.insert(0, str(SD / "scripts"))
        try:
            import repo_defaults
        finally:
            sys.path.pop(0)
        fake_user = self.tmp / "user"
        env = self.env()
        del env["HERDR_APP_HOME"]
        self.assertEqual(self.run_install(env=env)[0], 0)
        self.assertTrue(repo_defaults.HERDR_HOME.startswith("~/"))
        home = fake_user / repo_defaults.HERDR_HOME[2:]
        self.assertTrue((home / "mods" / "lookout" / MARKER).is_file())
        self.assertNotIn(repo_defaults.HERDR_HOME, SCRIPT.read_text(encoding="utf-8"))   # 기본 경로는 상수에만


class Race(Base):
    """원본을 복사하는 동안 깔 자리에 다른 폴더가 생긴다 — 옮기기 직전에 다시 본다(AC16)."""

    def run_while_copying(self, marker):
        code = ("import json, sys; from pathlib import Path; sys.path.insert(0, %r); import lookout_install as m\n"
                "copy, target, marker = m.shutil.copytree, Path(%r), json.loads(%r)\n"
                "def late(*args, **kw):\n"
                "    out = copy(*args, **kw)\n"
                "    m.shutil.rmtree(str(target), ignore_errors=True)\n"
                "    target.mkdir(parents=True)\n"
                "    (target / 'theirs.js').write_text('x', encoding='utf-8')\n"
                "    if marker: (target / m.MARKER).write_text(json.dumps(marker), encoding='utf-8')\n"
                "    return out\n"
                "m.shutil.copytree = late\n"
                "sys.exit(m.main())" % (str(SCRIPT.parent), str(self.target), json.dumps(marker)))
        done = subprocess.run([sys.executable, "-c", code], env=self.env(), capture_output=True, text=True, encoding="utf-8", timeout=60)
        return done.returncode, done.stdout + done.stderr

    def test_a_foreign_folder_that_appears_is_left_alone(self):
        rc, out = self.run_while_copying(None)
        self.assertEqual(rc, 4, out)
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), ["theirs.js"])
        self.assertEqual(sorted(p.name for p in self.home.iterdir()), ["mods"])       # 임시 폴더도 남지 않는다
        self.assertEqual(self.calls("do"), [])

    def test_a_foreign_folder_that_replaces_ours_is_left_alone(self):
        self.run_install()
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        self.clear_calls()
        self.assertEqual(self.run_while_copying({"installed_by": "other", "version": "1"})[0], 4)
        self.assertTrue((self.target / "theirs.js").is_file())

    def test_our_own_folder_that_appears_is_replaced(self):   # 두 세션이 함께 넣었다 — 남의 것이 아니다
        rc, out = self.run_while_copying({"installed_by": "spec-distill", "version": VERSION})
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.shipped(), self.source_files())


class Late(Base):
    """herdr 가 방금 놓은 폴더를 아직 모른다 — `mod.open` 이 「no mod folder」 로 거절한다(실제 창 · 떼어 낸 창에서 봄)."""

    def run_with_wait(self, seconds, late=0, **extra):
        code = ("import sys; sys.path.insert(0, %r); import lookout_install as m; m.NOTICE_WAIT = %r; m.NOTICE_PAUSE = 0.01; "
                "sys.exit(m.main())" % (str(SCRIPT.parent), seconds))
        done = subprocess.run([sys.executable, "-c", code], env=self.env(FAKE_HERDR_LATE=str(late), **extra),
                              capture_output=True, text=True, encoding="utf-8", timeout=60)
        return done.returncode, done.stdout + done.stderr

    def test_opens_once_herdr_notices_the_new_folder(self):
        rc, out = self.run_with_wait(30, late=3)
        self.assertEqual(rc, 0, out)
        self.assertEqual([c[1] for c in self.calls("do")], ["mod.open"] * 4)   # 열린 뒤에는 다시 부르지 않는다(닫힌다)
        self.assertNotIn("no mod folder", out)

    def test_waits_after_a_replacement_too(self):
        self.run_install()
        self.write_marker({"installed_by": "spec-distill", "version": "0.0.1-older"})
        self.clear_calls()
        self.assertEqual(self.run_with_wait(30, late=2)[0], 0)
        self.assertEqual(len(self.calls("do")), 3)

    def test_a_retry_never_closes_an_open_overlay(self):    # mod.open 은 토글이다 — 실패로 답했어도 떠 있으면 다시 부르지 않는다
        rc, out = self.run_with_wait(30, FAKE_HERDR_TOGGLE="1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.calls("do")), 1)
        self.assertEqual(json.loads(self.status.read_text(encoding="utf-8"))["overlays"], ["lookout"])

    def test_gives_up_with_herdrs_own_error(self):
        rc, out = self.run_with_wait(0.2, late=10 ** 6)
        self.assertEqual(rc, 5)
        self.assertEqual(out.count("no mod folder"), 1)
        self.assertGreater(len(self.calls("do")), 1)

    def test_a_folder_left_alone_is_not_waited_for(self):
        self.run_install()
        self.clear_calls()
        rc, out = self.run_with_wait(30, late=10 ** 6)
        self.assertEqual(rc, 5)
        self.assertIn("no mod folder", out)
        self.assertEqual(len(self.calls("do")), 1)


if __name__ == "__main__":
    unittest.main()
