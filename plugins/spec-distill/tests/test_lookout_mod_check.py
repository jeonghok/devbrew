#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout 화면 점검 — 자료를 미리 넣은 사본에 `herdr-app check`(Lookout AC10 의 점검 길).

도우미 `check(seed, start, break_main=False)` 는 mod 원본을 임시 herdr 홈(`HERDR_APP_HOME`, TMPDIR 아래)의
`mods/lookout` 에 복사하고, 그 사본의 `seed.js` 를 `SEED` · `START` 로 바꿔 쓴 뒤 `herdr-app check <사본>` 을 돌린다.
원본 폴더와 사용자의 herdr 홈은 읽지도 쓰지도 않는다 — 점검은 대상 폴더에 `gpui-kit.d.ts` · `jsconfig.json` 을 써
넣는다. 뒤 과제가 화면마다 이 도우미로 시험을 더한다. `herdr-app` 이 없는 기기에서는 점검 시험을 건너뛴다.

`Check` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 4). 도우미와 `EMPTY` 는 구현이 더했다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MOD = "plugins/spec-distill/herdr/lookout"
FIXTURE = json.loads((Path(__file__).resolve().parent / "fixtures" / "lookout" / "seed.json").read_text(encoding="utf-8"))
EMPTY = {"raw": {"terminals": [], "agents": [], "panes": [], "spaces": []}, "docs": {}, "missing": [],
         "now": FIXTURE["now"]}
BREAK = '\nthrow new Error("점검 시험이 일부러 깨뜨린 화면");\n'


def check(seed: dict, start: str, break_main: bool = False):
    """(종료 코드, 점검의 stdout + stderr)."""
    tmp = tempfile.mkdtemp(prefix="lookout-check-")
    try:
        home = Path(tmp) / "home"
        copy = home / "mods" / "lookout"
        shutil.copytree(ROOT / MOD, copy)
        (copy / "seed.js").write_text("export const SEED = %s;\nexport const START = %s;\n"
                                      % (json.dumps(seed, ensure_ascii=False), json.dumps(start)), encoding="utf-8")
        if break_main:
            with (copy / "main.js").open("a", encoding="utf-8") as f:
                f.write(BREAK)
        env = dict(os.environ, HERDR_APP_HOME=str(home))
        done = subprocess.run(["herdr-app", "check", str(copy)], env=env, capture_output=True, text=True, timeout=120)
        return done.returncode, done.stdout + done.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@unittest.skipUnless(shutil.which("herdr-app"), "herdr-app 명령이 없어 화면 점검을 돌리지 못한다")
class Check(unittest.TestCase):
    def test_bare_screen_passes_with_and_without_data(self):
        for seed in (FIXTURE, EMPTY):                       # EMPTY — 터미널도 자료도 없는 SEED
            with self.subTest(seed is FIXTURE):
                rc, out = check(seed, "home")
                self.assertEqual(rc, 0, out)

    def test_source_folder_is_left_alone(self):
        before = sorted(p.name for p in (ROOT / MOD).iterdir())
        check(FIXTURE, "home")
        self.assertEqual(sorted(p.name for p in (ROOT / MOD).iterdir()), before)

    def test_a_broken_screen_fails_the_check(self):         # 양성 대조 — 점검이 실제로 터짐을 잡는다
        rc, _out = check(FIXTURE, "home", break_main=True)  # 사본의 main.js 끝에 throw 한 줄을 더한다
        self.assertNotEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
