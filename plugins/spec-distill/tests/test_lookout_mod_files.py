#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout mod 원본 폴더의 파일(Lookout AC18 · AC9 의 명령 창 항목).

`ModFiles` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 4). 구현이 고친 두 곳:
- `test_manifest` 는 명령 창 항목의 인자를 `mod` → `name` 차례로 읽는다. 계획 글(`name` → `mod`)대로면
  `tab.new {mod: "lookout", name: "Lookout"}` 이 `"Lookout"` 을 내 늘 실패한다(지휘 세션 판정 C1).
- `test_pure_modules_do_not_import_herdr` 의 import 꼴은 큰 · 작은따옴표를 모두 받는다(판정 C12). 아홉 모듈이 모두
  있다고 먼저 단언한다(Task 12 — 대상이 사라지면 부재 검사가 공허하게 통과하지 않게).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_files.py
"""
from __future__ import annotations

import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MOD = "plugins/spec-distill/herdr/lookout"
ALLOWED = re.compile(r"^(mod\.json|boot\.py|[a-z_]+\.js|icons/[a-z-]+\.svg)$")


class ModFiles(unittest.TestCase):
    def tracked(self):
        out = subprocess.run(["git", "ls-files", "--", MOD], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return [line[len(MOD) + 1:] for line in out.splitlines()]

    def test_only_our_own_kinds_of_files(self):             # AC18
        files = self.tracked()
        self.assertIn("mod.json", files)
        self.assertEqual([f for f in files if not ALLOWED.match(f)], [])

    def test_no_generated_or_notice_files_on_disk(self):    # 점검이 원본 폴더에 써 넣은 파일이 남지 않았다
        here = {p.name.lower() for p in (ROOT / MOD).iterdir()}
        self.assertEqual(here & {"gpui-kit.d.ts", "jsconfig.json", "license", "notice", "package.json"}, set())

    def test_manifest(self):                                # AC9 · §5
        m = json.loads((ROOT / MOD / "mod.json").read_text(encoding="utf-8"))
        self.assertEqual(m["place"], "none")
        self.assertEqual({(p["command"], p["args"].get("mod") or p["args"].get("name")) for p in m["palette"]},
                         {("mod.open", "lookout"), ("tab.new", "lookout")})

    def test_seed_is_empty_in_the_source(self):
        text = (ROOT / MOD / "seed.js").read_text(encoding="utf-8")
        self.assertRegex(text, r"SEED\s*=\s*null")
        self.assertRegex(text, r"START\s*=\s*null")

    def test_pure_modules_do_not_import_herdr(self):
        names = ("shape", "store", "sessions", "waiting", "github", "board", "schedule", "collector", "words")
        self.assertEqual([n for n in names if not (ROOT / MOD / (n + ".js")).is_file()], [])   # 양의 짝 — 아홉이 모두 있다
        for name in names:
            text = (ROOT / MOD / (name + ".js")).read_text(encoding="utf-8")
            self.assertNotRegex(text, r'from\s+["\'](herdr|gpui-kit|gpui-base)["\']', name)


if __name__ == "__main__":
    unittest.main()
