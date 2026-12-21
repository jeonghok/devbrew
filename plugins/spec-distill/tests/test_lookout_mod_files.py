#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout mod 원본 폴더의 파일(Lookout AC18 · AC9 의 명령 창 항목).

`ModFiles` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 4). 구현이 고친 두 곳:
- `test_manifest` 는 명령 창 항목의 인자를 `mod` → `name` 차례로 읽는다. 계획 글(`name` → `mod`)대로면
  `tab.new {mod: "lookout", name: "Lookout"}` 이 `"Lookout"` 을 내 늘 실패한다(지휘 세션 판정 C1).
- `test_pure_modules_do_not_import_herdr` 의 import 꼴은 큰 · 작은따옴표를 모두 받는다(판정 C12). 아홉 모듈이 모두
  있다고 먼저 단언한다(Task 12 — 대상이 사라지면 부재 검사가 공허하게 통과하지 않게).

`test_what_the_screen_takes_from_herdr` 부터 `test_props_carry_nothing_but_the_overlay` 까지 다섯은 계획이 정한 테스트다
(Task 15 — 화면이 밖으로 하는 일). 구현이 고친 곳: `test_commands_the_screen_runs` 의 허용 집합에서 `tab.new` 를 뺐다.
`tab.new` 는 `mod.json` 의 명령 창 항목에만 있고 JS 는 부르지 않는다(지휘 판정 C15 — 실제로 쓰는 명령만).
리뷰(Task 15 I1 · I2)를 받아 계획이 말한 「이 꼴로만 쓴다」 를 시험이 지키게 조였다(지휘 판정 — 새 약속이 아니라 계획
글을 무는 일). 따옴표 둘 · 괄호 앞 공백을 받고, `run` · `exec` · `props` · `href` 가 바른 꼴 밖에 나오면(별칭 · 구조 분해 ·
동적 import) 실패한다. `test_where_the_screen_imports_from` 은 모듈이 가져오는 곳을 herdr · 지금 쓰는 gpui 꾸러미 둘 ·
상대 경로로 묶고 `fetch` 같은 herdr 밖의 길을 막는다. 그 낱말들을 주석에 쓰면 이 시험들이 실패한다.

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
ALLOWED_HERDR = {"exec", "readTextFile", "terminals", "agents", "panes", "spaces", "run", "setBadge", "placement",
                 "checking", "window", "props", "nextCommand", "appHome", "closeOverlay", "theme"}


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


    def sources(self):
        return {p.name: p.read_text(encoding="utf-8") for p in sorted((ROOT / MOD).glob("*.js"))}

    def herdr_names(self, text):
        """그 파일이 `import { … } from "herdr"` 로 가져온 이름. 그 꼴 밖에서 herdr 를 가져오면 단언이 실패한다."""
        found = re.findall(r'import\s*\{([^}]*)\}\s*from\s*["\']herdr["\']', text)
        self.assertEqual(len(found), len(re.findall(r'\bfrom\s*["\']herdr["\']', text)))   # 다른 꼴의 import 가 없다
        names = [part.strip() for f in found for part in f.split(",") if part.strip()]
        self.assertEqual([n for n in names if not re.fullmatch(r"\w+", n)], [])           # 별칭(`run as fire`) 없음
        return names

    def assertOnlyIn(self, text, word, sites, name):
        """`word` 가 나오는 자리(앞에 `.` 이 붙은 메서드 이름은 빼고)가 import 와 바른 꼴(sites 개)뿐이다 —
        별칭 대입 · 구조 분해 · 다른 꼴의 호출은 수가 어긋나 실패한다. 주석에 그 낱말을 쓰면 이 단언이 실패한다."""
        mentions = len(re.findall(r'(?<![.\w$])%s\b' % word, text))
        self.assertEqual(mentions, self.herdr_names(text).count(word) + sites, f"{name}: `{word}` 를 다른 꼴로 쓴다")

    def test_where_the_screen_imports_from(self):           # 리뷰 I1 — herdr 밖의 길(fs/promises · fetch …)이 없다
        outside = set()
        for name, text in self.sources().items():
            for _q, spec in re.findall(r'\b(?:from|import)\s*(["\'`])(.*?)\1', text):
                if spec.startswith("."):
                    self.assertRegex(spec, r"^\./[a-z_]+\.js$", name)
                else:
                    outside.add(spec)
            for pattern in (r'\bimport\s*\(', r'\brequire\s*\(', r'\bfetch\b', r'\bXMLHttpRequest\b', r'\bWebSocket\b',
                            r'\blocalStorage\b'):
                self.assertNotRegex(text, pattern, name)
        self.assertEqual(outside, {"herdr", "gpui-kit", "gpui-base"})   # 양성 대조 — 찾는 꼴이 실제 import 셋을 잡는다

    def test_what_the_screen_takes_from_herdr(self):        # Task 15 — 계획이 정한 테스트(AC15 · §11 · 결정 B37)
        names = set()
        for name, text in self.sources().items():
            self.assertNotRegex(text, r'import\s*\*\s*as\s+\w+\s+from\s*["\']herdr["\']', name)
            names |= set(self.herdr_names(text))
        self.assertLessEqual(names, ALLOWED_HERDR)
        self.assertLessEqual({"exec", "run", "terminals"}, names)       # 양성 대조 — 찾는 꼴이 실제 import 를 잡는다

    def test_commands_the_screen_runs(self):                # 명령 셋 — tab.new 는 mod.json 에만 있다(판정 C15)
        used = set()
        for name, text in self.sources().items():
            calls = re.findall(r'(?<![.\w$])run\s*\(\s*(["\'`])(.*?)\1', text)
            self.assertOnlyIn(text, "run", len(calls), name)
            used |= {command for _q, command in calls}
        self.assertLessEqual(used, {"agent.focus", "terminal.peek", "mod.open"})
        self.assertLessEqual({"agent.focus", "terminal.peek"}, used)

    def test_the_only_program_the_screen_starts_is_python(self):        # 링크나 그 밖의 것을 exec 로 띄우지 않는다
        started = {}
        for name, text in self.sources().items():
            found = re.findall(r'(?<![.\w$])exec\s*\(\s*([^,)\s]+)', text)
            self.assertOnlyIn(text, "exec", len(found), name)
            if found:
                started[name] = found
        self.assertEqual(started, {"main.js": ['"python3"']})

    def test_links_open_in_one_place(self):                 # 모든 링크가 link() 의 safeUrl 을 거친다
        sites = {}
        for name, text in self.sources().items():
            n = len(re.findall(r'\.\s*href\s*\(', text))
            self.assertEqual(len(re.findall(r'\bhref\b', text)), n, f"{name}: `href` 를 다른 꼴로 쓴다")
            if n:
                sites[name] = n
            self.assertNotIn("open_url", text, name)
        self.assertEqual(sites, {"ui.js": 1})

    def test_props_carry_nothing_but_the_overlay(self):     # 결정 B37 — 여는 쪽이 수집기를 고르지 못한다
        read = set()
        for name, text in self.sources().items():
            found = re.findall(r'(?<![.\w$])props\(\)\s*\??\.\s*(\w+)', text)
            self.assertOnlyIn(text, "props", len(found), name)       # 구조 분해(`const { … } = props()`)가 없다
            read |= set(found)
        self.assertEqual(read, {"overlay"})


if __name__ == "__main__":
    unittest.main()
