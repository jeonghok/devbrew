# -*- coding: utf-8 -*-
"""plugin_tag.plugin_name — 실행 경로에서 플러그인 이름을 읽는다."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
ROOT = SCRIPTS.parent.parent.parent
sys.path.insert(0, str(SCRIPTS))

import plugin_tag  # noqa: E402


class PluginName(unittest.TestCase):
    def test_runs_from_each_plugin(self):
        self.assertEqual(plugin_tag.plugin_name(str(ROOT / "plugins/quality-gates/scripts/plugin_tag.py")), "quality-gates")
        self.assertEqual(plugin_tag.plugin_name(str(ROOT / "plugins/spec-distill/scripts/plugin_tag.py")), "spec-distill")

    def test_canonical_place_is_devbrew(self):
        self.assertEqual(plugin_tag.plugin_name(str(ROOT / "shared/settings/plugin_tag.py")), "devbrew")

    def test_not_a_file(self):
        for arg in ("-c", "", str(ROOT / "plugins/spec-distill/scripts/no_such.py")):
            with self.subTest(arg=arg):
                self.assertEqual(plugin_tag.plugin_name(arg), "devbrew")

    def test_temp_plugin(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "p"
            (p / "scripts").mkdir(parents=True)
            (p / ".claude-plugin").mkdir()
            script = p / "scripts" / "x.py"
            script.write_text("", encoding="utf-8")
            manifest = p / ".claude-plugin" / "plugin.json"
            manifest.write_text(json.dumps({"name": "x-y"}), encoding="utf-8")
            self.assertEqual(plugin_tag.plugin_name(str(script)), "x-y")
            manifest.write_text(json.dumps({"name": "Bad Name"}), encoding="utf-8")
            self.assertEqual(plugin_tag.plugin_name(str(script)), "devbrew")
            manifest.write_text("{", encoding="utf-8")
            self.assertEqual(plugin_tag.plugin_name(str(script)), "devbrew")
            manifest.write_text(json.dumps({"name": 3}), encoding="utf-8")
            self.assertEqual(plugin_tag.plugin_name(str(script)), "devbrew")
            manifest.unlink()
            self.assertEqual(plugin_tag.plugin_name(str(script)), "devbrew")
            # 폴더 이름이 scripts 가 아니면 유효한 plugin.json 이 옆에 있어도 devbrew
            manifest.write_text(json.dumps({"name": "x-y"}), encoding="utf-8")
            (p / "bin").mkdir()
            other = p / "bin" / "x.py"
            other.write_text("", encoding="utf-8")
            self.assertEqual(plugin_tag.plugin_name(str(other)), "devbrew")

    def test_default_reads_argv0(self):
        with mock.patch.object(sys, "argv", [str(ROOT / "plugins/quality-gates/scripts/plugin_tag.py")]):
            self.assertEqual(plugin_tag.plugin_name(), "quality-gates")


if __name__ == "__main__":
    unittest.main()
