#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""지휘 지침의 모델 고르기와 `review_model` 삭제(설계 docs/superpowers/specs/2026-12-06-model-routing-design.md
§5 · §10 · §11 — AC5 · AC6 · AC11 일부).

- 부재: 옛 키 이름이 해결자 · 지휘 문서 · 지휘 skill · README · 테스트(이 파일 제외) · 옛 로드맵 머리말에 없다.
  CHANGELOG 와 `docs/superpowers/` 의 지난 기록은 뺀다. 코퍼스는 `git ls-files` 로 모은다(심볼릭 링크 포함).
- 존재 짝: 지휘 문서 「모델 고르기」 절의 새 문장 · 세션을 띄우는 줄의 `--model <모델> --effort <강도>` ·
  지휘의 담당자 대체 틀(hc 가 없을 때의 하위 agent — 설계 §5 스물한째 자리)이 Agent 호출의 두 칸에 싣는다는 문장.
- 부재 검사마다 양성 대조(그 글을 코퍼스 사본에 넣으면 잡힌다)를 둔다 — 부재 검사만으로는 파일을 통째로 지워도 통과한다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py -v
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SELF = "plugins/spec-distill/tests/test_model_routing_docs.py"
SCRIPTS = ROOT / "plugins" / "spec-distill" / "scripts"
CD = "plugins/spec-distill/references/conductor-dispatch.md"
OLD_ROADMAP = "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md"
OLD_KEY = "review" + "_model"  # 이 파일만 코퍼스에서 빠지지만, 글자를 한 곳에 모아 둔다

sys.path.insert(0, str(SCRIPTS))
import repo_defaults as rd  # noqa: E402  # type: ignore[import-not-found]


def ls_files(*specs: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "--", *specs], cwd=ROOT, capture_output=True,
                         text=True, encoding="utf-8", check=True).stdout
    return [p for p in out.splitlines() if p]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def frontmatter(text: str) -> str:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def corpus() -> dict[str, list[str]]:
    """자리 이름 → 파일 목록. 테스트 폴더는 바이트로 읽는다(글이 아닌 준비물이 섞여 있다)."""
    return {
        "해결자": ls_files("shared/settings/repo_defaults.py", "plugins/*/scripts/repo_defaults.py"),
        "지휘 문서": ls_files("plugins/spec-distill/references/conduct*.md",
                          "plugins/spec-distill/references/roadmap-ontology.md"),
        "지휘 skill": ls_files("plugins/spec-distill/skills/epic-conductor/*"),
        "README": ls_files("plugins/*/README.md"),
        "테스트": [p for p in ls_files("plugins/*/tests/*", "shared/tests/*") if p != SELF],
    }


def hits(token: str, files: list[str], override: dict[str, bytes] | None = None) -> list[str]:
    want = token.encode("utf-8")
    found = []
    for rel in files:
        data = (override or {}).get(rel)
        if data is None:
            path = ROOT / rel
            if not path.is_file():
                continue
            data = path.read_bytes()
        if want in data:
            found.append(rel)
    return found


def model_block(text: str) -> str:
    """conductor-dispatch 의 「모델 고르기」 절 — 머리 줄부터 「걸음표에는 칸을 더하지 않는다」 줄 앞까지."""
    m = re.search(r"^\*\*모델 고르기\.\*\*\n(.*?)^걸음표에는 칸을 더하지 않는다", text, re.S | re.M)
    return m.group(1) if m else ""


def spawn_fence(text: str) -> str:
    """「띄우는 명령의 꼴」 머리 뒤 첫 text 펜스의 본문."""
    m = re.search(r"\*\*띄우는 명령의 꼴\.\*\*.*?^```text\n(.*?)^```", text, re.S | re.M)
    return m.group(1) if m else ""


PRESENT = (
    "등급 모듈을 읽어 모델과 추론 강도를 싣는다",
    "계획 담당자는 최상",
    "구현 담당자는 센",
    "기본 등급에서 옮겼을 때만 고른 등급과 이유를 한 줄 알린다",
    "가벼운 등급은 사람이 명시한 일에만 쓴다",
    "한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다",
    # 설정을 읽지 못했을 때 — 빈 칸을 채우거나 모델 이름을 짐작하지 않고 두 칸을 뺀다
    "등급 모듈이 값을 내지 못하면(설정을 읽지 못함) 두 칸을 빼고 띄우고 그 사유 줄을 보인다",
    # 지휘의 담당자 대체 틀(설계 §5 스물한째 자리) — hc 가 없을 때의 하위 agent 도 두 칸에 싣는다
    "하위 agent 는 Agent 호출의 `model` · `effort` 칸에 싣는다",
    "hc 가 없어 하위 agent 로 보낼 때도 같다",
)
ABSENT_CD = (
    "모델 이름은 문서에 박지 않는다",
    "생각 깊이는 다루지 않고",
    "역할에 맞는 모델을 이름으로",
    "등급은 넷이다",
)


class ReviewModelGone(unittest.TestCase):
    """AC5 — 옛 키 이름이 남은 자리가 없다."""

    def test_corpus_is_real(self):
        c = corpus()
        must = {
            "해결자": "shared/settings/repo_defaults.py",
            "지휘 문서": CD,
            "지휘 skill": "plugins/spec-distill/skills/epic-conductor/SKILL.md",
            "README": "plugins/spec-distill/README.md",
            "테스트": "plugins/spec-distill/tests/test_conducting_reference.sh",
        }
        for place, rel in must.items():
            self.assertIn(rel, c[place], "%s 코퍼스에 %s 가 없다 — 경로 꼴이 틀렸다" % (place, rel))
        # 심볼릭 링크로 싣는 해결자 사본도 코퍼스에 든다(Grep · Glob 은 건너뛴다)
        self.assertIn("plugins/spec-distill/scripts/repo_defaults.py", c["해결자"])
        self.assertGreaterEqual(len(c["지휘 문서"]), 10)
        self.assertGreaterEqual(len(c["테스트"]), 100)
        self.assertNotIn(SELF, c["테스트"])

    def test_absent_everywhere(self):
        for place, files in corpus().items():
            self.assertEqual(hits(OLD_KEY, files), [], "%s 에 옛 키 이름이 남았다" % place)

    def test_absent_positive_control(self):
        """같은 판정기가 넣은 글을 잡는다 — 자리마다 한 파일에 옛 키 이름을 넣은 사본."""
        for place, files in corpus().items():
            target = files[0]
            data = (ROOT / target).read_bytes() + ("\n%s: opus\n" % OLD_KEY).encode("utf-8")
            self.assertEqual(hits(OLD_KEY, files, {target: data}), [target], "양성 대조: %s" % place)

    def test_old_roadmap_frontmatter(self):
        fm = frontmatter(read(OLD_ROADMAP))
        self.assertIn("type: roadmap", fm, "머리말을 읽지 못했다 — 부재 검사가 공허하다")
        self.assertFalse(OLD_KEY in fm, "옛 로드맵 머리말에 옛 키 이름이 남았다")
        self.assertIn(OLD_KEY, frontmatter(read(OLD_ROADMAP).replace(
            "type: roadmap\n", "type: roadmap\n%s: opus\n" % OLD_KEY, 1)), "양성 대조: 머리말에 넣으면 잡힌다")

    def test_old_roadmap_resolves(self):
        """옛 로드맵 머리말을 해결자가 모르는 키로 멈추지 않는다(설계 §10).

        해결자 CLI 의 `get --roadmap` 은 로드맵을 기본 브랜치 판에서 읽어 머지 전 브랜치에선 이 고침을 보지 못한다 —
        작업 트리의 글을 roadmap_text 로 넘겨 같은 합치기를 돌린다. 사용자 설정 폴더는 빈 임시 폴더로 막는다."""
        text = read(OLD_ROADMAP)
        with tempfile.TemporaryDirectory() as cfg:
            old = os.environ.get("CLAUDE_CONFIG_DIR")
            os.environ["CLAUDE_CONFIG_DIR"] = cfg
            try:
                out = rd.resolve(str(ROOT), roadmap=OLD_ROADMAP, roadmap_text=text)
                self.assertEqual(out["errors"], [], "해결자가 옛 로드맵 머리말에서 멈춘다")
                self.assertEqual(out["values"]["test_command"], "bash tools/suite/run-all.sh")
                bad = text.replace("type: roadmap\n", "type: roadmap\n%s: opus\n" % OLD_KEY, 1)
                errs = rd.resolve(str(ROOT), roadmap=OLD_ROADMAP, roadmap_text=bad)["errors"]
                self.assertTrue(any("모르는 키" in e and OLD_KEY in e for e in errs),
                                "양성 대조: 옛 키를 넣으면 해결자가 모르는 키로 멈춘다 — %s" % errs)
                r = subprocess.run([sys.executable, str(SCRIPTS / "repo_defaults.py"), "roadmap-check", OLD_ROADMAP],
                                   cwd=ROOT, env=dict(os.environ), capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(r.returncode, 0, "roadmap-check → rc %d: %s" % (r.returncode, r.stderr))
            finally:
                if old is None:
                    os.environ.pop("CLAUDE_CONFIG_DIR", None)
                else:
                    os.environ["CLAUDE_CONFIG_DIR"] = old

    def test_resolver_rejects_old_key(self):
        """해결자 키 목록 · 기본값에 없고, 레포 층에 적으면 모르는 키로 멈춘다(옛 이름을 읽는 이행 기간은 없다)."""
        self.assertNotIn(OLD_KEY, rd.KEYS + rd.ROADMAP_LAYER_KEYS + rd.TEXT_KEYS + tuple(rd._DEFAULTS))
        with self.assertRaises(rd.SettingsError) as c:
            rd.check_layer({OLD_KEY: "opus"}, "repo")
        self.assertEqual(c.exception.kind, "unknown_key")


class ConductorModelSection(unittest.TestCase):
    """AC6 · AC11 — conductor-dispatch 「모델 고르기」 절과 세션을 띄우는 줄."""

    def setUp(self):
        self.text = read(CD)
        self.block = model_block(self.text)

    def test_block_found(self):
        self.assertGreater(len(self.block), 200, "「모델 고르기」 절을 찾지 못했다")

    def test_present_once_in_block(self):
        for lit in PRESENT:
            self.assertEqual(self.block.count(lit), 1, "「모델 고르기」 절에 「%s」 가 정확히 한 번" % lit)

    def test_absent_in_file(self):
        for lit in ABSENT_CD:
            self.assertFalse(lit in self.text, "옛 문장 「%s」 가 남았다" % lit)

    def test_absent_positive_control(self):
        for lit in ABSENT_CD:
            mutated = self.text.replace("**모델 고르기.**\n", "**모델 고르기.**\n\n- %s\n" % lit, 1)
            self.assertNotEqual(mutated, self.text)
            self.assertTrue(lit in mutated, "양성 대조: 「%s」 를 넣으면 잡힌다" % lit)

    def test_wrong_tier_is_caught(self):
        """값 축: 계획 · 구현 담당자의 등급을 바꾸면 존재 검사가 RED."""
        for old, new in (("계획 담당자는 최상", "계획 담당자는 센"), ("구현 담당자는 센", "구현 담당자는 표준")):
            self.assertEqual(self.block.count(old), 1, "바꾸기 전 글에 「%s」 가 있어야 대조가 뜻이 있다" % old)
            mutated = model_block(self.text.replace(old, new))
            self.assertEqual(mutated.count(old), 0, "양성 대조: %s → %s" % (old, new))

    def test_moved_out_of_block_is_caught(self):
        """위치 축: 문장을 절 밖으로 옮기면 절 안 존재 검사가 RED."""
        lit = PRESENT[0]
        self.assertEqual(self.block.count(lit), 1, "옮기기 전 절에 있어야 대조가 뜻이 있다")
        moved = self.text.replace(lit, "", 1) + "\n" + lit + "\n"
        self.assertTrue(lit in moved)
        self.assertEqual(model_block(moved).count(lit), 0)

    def test_spawn_line(self):
        fence = spawn_fence(self.text)
        self.assertIn("hc run --bg --json", fence, "띄우는 명령 펜스를 찾지 못했다")
        self.assertIn('claude --model <모델> --effort <강도> "', fence)
        self.assertNotRegex(fence, r"claude\s+-p\b", "헤드리스로 띄우지 않는다")

    def test_spawn_line_positive_control(self):
        self.assertIn('claude --model <모델> --effort <강도> "', spawn_fence(self.text),
                      "바꾸기 전 펜스에 있어야 대조가 뜻이 있다")
        for bad in ('claude --model <모델> "', 'claude -p --model <모델> --effort <강도> "',
                    'claude --effort <강도> --model <모델> "'):
            mutated = self.text.replace('claude --model <모델> --effort <강도> "', bad, 1)
            fence = spawn_fence(mutated)
            caught = 'claude --model <모델> --effort <강도> "' not in fence or re.search(r"claude\s+-p\b", fence)
            self.assertTrue(caught, "양성 대조: %s" % bad)


if __name__ == "__main__":
    unittest.main()
