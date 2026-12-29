#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hooks/hooks.json 에 등록된 명령을 훅처럼 돌린다 — `/bin/sh -c "<command>"`, stdin 은 훅 입력, 나온 것은 stdout.

무엇을 찾는지는 test_session_progress.py 가 본다. 여기서는 등록 · 해석기 · 진입 파일이 이어지는지를 본다.
Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_session_progress_hook.py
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

PLUGIN = Path(__file__).resolve().parent.parent
SID = "aaaaaaaa-1111-2222-3333-444444444444"
OTHER_UNUSED = "cccccccc-1111-2222-3333-444444444444"


class HookCommand(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(os.path.realpath(tempfile.mkdtemp()))
        cls.addClassCleanup(shutil.rmtree, str(cls.tmp), True)
        (cls.tmp / "conf").mkdir()
        # DEVBREW_PYTHON 이 남으면 「Python 없음」 이 헛돌고, GIT_* 이 남으면 다른 레포를 본다
        cls.env = {k: v for k, v in os.environ.items() if not k.startswith(("DEVBREW_", "GIT_"))}
        cls.env["CLAUDE_CONFIG_DIR"] = str(cls.tmp / "conf")
        cls.repo = cls.tmp / "작업 폴더" / "repo"
        cls.repo.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(cls.repo)], check=True, env=cls.env)
        review = cls.repo / ".claude" / "spec-distill" / ".docreview" / "t-design"
        review.mkdir(parents=True)
        (review / "reviewing-by").write_text(SID + "\n", encoding="utf-8")
        cls.own_path = review / "docreview-state.md"
        cls.own_path.write_text("---\nround: 1\n---\n", encoding="utf-8")

    def run_hook_raw(self, raw, plugin=PLUGIN, path=None, pycache=None):
        registered = json.loads((PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        command = registered["hooks"]["SessionStart"][0]["hooks"][0]["command"]
        env = dict(self.env, CLAUDE_PLUGIN_ROOT=str(plugin))
        if path is not None:
            env["PATH"] = path
        if pycache is not None:
            env["PYTHONPYCACHEPREFIX"] = str(pycache)
            env.pop("PYTHONDONTWRITEBYTECODE", None)   # 남으면 훅이 끄지 않아도 통과한다
        done = subprocess.run(["/bin/sh", "-c", command], input=raw.encode("utf-8"), stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, env=env, cwd=str(self.repo), timeout=60)
        return done.returncode, done.stdout.decode("utf-8")

    def run_hook(self, payload, **how):
        return self.run_hook_raw(json.dumps(payload), **how)

    def context(self, out):
        return json.loads(out)["hookSpecificOutput"]["additionalContext"]

    def test_hook_command_emits_additional_context(self):
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo),
                                 "hook_event_name": "SessionStart", "source": "compact"})
        self.assertEqual(rc, 0)
        doc = json.loads(out)
        self.assertEqual(list(doc), ["hookSpecificOutput"])
        self.assertEqual(doc["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertIn(str(self.own_path), doc["hookSpecificOutput"]["additionalContext"])

    def test_hook_command_silent_without_progress(self):
        rc, out = self.run_hook({"session_id": OTHER_UNUSED, "cwd": str(self.repo)})
        self.assertEqual((rc, out), (0, ""))

    def test_hook_command_silent_for_subagent(self):
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo), "agent_id": "ad4aa916d694a8f4c"})
        self.assertEqual((rc, out), (0, ""))

    def test_hook_command_bad_input(self):
        for raw, why in (("not json", "훅 입력을 읽지 못해"), ("[1, 2]", "훅 입력을 읽지 못해"),
                         (json.dumps({"session_id": SID}), "작업 폴더를 읽지 못해")):
            with self.subTest(raw=raw):
                rc, out = self.run_hook_raw(raw)
                self.assertEqual(rc, 0)
                self.assertIn("확인하지 못했다", self.context(out))
                self.assertIn(why, self.context(out))

    def test_hook_command_says_git_failed(self):
        """레포의 하위 폴더에서 git 이 답하지 않으면 리뷰를 말없이 빠뜨리지 않는다."""
        sub, fake = self.repo / "sub", self.tmp / "bin" / "git"
        sub.mkdir()
        fake.parent.mkdir()
        fake.write_text("#!/bin/sh\nexit 128\n", encoding="utf-8")
        fake.chmod(0o755)
        rc, out = self.run_hook({"session_id": SID, "cwd": str(sub)}, path=str(fake.parent) + os.pathsep + self.env["PATH"])
        self.assertEqual(rc, 0)
        self.assertIn("- 문서 리뷰: 이 자리는 확인하지 못했다", self.context(out))

    def test_git_wait_fits_in_the_hook_timeout(self):
        """git 을 기다리는 시간이 등록된 제한 시간보다 길면 훅이 끊겨 아무 말도 나오지 않는다."""
        sys.path.insert(0, str(PLUGIN / "scripts"))
        import session_progress
        registered = json.loads((PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        limit = registered["hooks"]["SessionStart"][0]["hooks"][0]["timeout"]
        self.assertLess(max(session_progress.GIT_FIRST, session_progress.GIT_ALL), limit)

    def test_hook_command_writes_no_bytecode(self):
        """`.pyc` 자리를 빈 폴더로 돌려 본다 — Python 마다 다른 기본 자리를 안 봐도 된다.
        이 플러그인의 hooks/ · scripts/ 것만 센다 — 레포 안 가상환경은 Python 이 켜질 때 제 것을 쓴다."""
        pycache = self.tmp / "pycache"
        pycache.mkdir()
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, pycache=pycache)
        self.assertEqual(rc, 0)
        self.assertIn(str(self.own_path), self.context(out))
        written = [str(p.relative_to(pycache)) for p in pycache.rglob("*.pyc")]
        self.assertTrue(written, "Python 이 켜지며 쓰는 표준 라이브러리 것도 없다 — 이 폴더가 훅에 전해지지 않았다")
        ours = tuple(str(PLUGIN / part).lstrip("/") + "/" for part in ("hooks", "scripts"))
        self.assertEqual([name for name in written if name.startswith(ours)], [])

    def test_hook_command_runs_from_path_with_space(self):
        """설치 경로에 공백이 있어도 해석기와 진입 파일이 한 인자씩으로 간다."""
        spaced = self.tmp / "설치 폴더" / "spec-distill"
        for part in ("hooks", "scripts"):
            shutil.copytree(str(PLUGIN / part), str(spaced / part), ignore=shutil.ignore_patterns("__pycache__"))
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, plugin=spaced)
        self.assertEqual(rc, 0)
        self.assertIn(str(self.own_path), self.context(out))

    def test_hook_command_when_module_breaks(self):
        """모듈이 빠진 설치본 — 멈춘 까닭은 예외의 종류 이름만 싣는다."""
        broken = self.tmp / "broken"
        shutil.copytree(str(PLUGIN / "hooks"), str(broken / "hooks"))
        (broken / "scripts").mkdir()
        shutil.copy(str(PLUGIN / "scripts" / "devbrew-python.sh"), str(broken / "scripts"))
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, plugin=broken)
        self.assertEqual(rc, 0)
        self.assertEqual(self.context(out), "[spec-distill] 압축 직후 확인 — 훅이 멈춰 이 세션의 진행 파일을 "
                                            "확인하지 못했다(ModuleNotFoundError).")

    def test_hook_command_without_python(self):
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, path="/nonexistent")
        self.assertEqual(rc, 0)
        self.assertIn("Python 을 찾지 못했다", self.context(out))


if __name__ == "__main__":
    unittest.main()
