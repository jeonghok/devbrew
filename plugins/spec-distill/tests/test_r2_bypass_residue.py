# -*- coding: utf-8 -*-
"""R2 「알려진 우회」 나머지 — 우회마다 재현 테스트 하나(AC20).

인라인 코드 안 `##` 은 «그 줄을 제목으로 읽는 판독기가 없다» 를 판독기마다 잠그고, brief 짝 audit 의 §6 앞 절이 §6 머리의 상태를
바꾸는 꼴은 게이트와 로드맵 판독기가 거부하는지 본다. 손대지 않은 짝이 통과하는 양성 대조가 있다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_r2_bypass_residue.py
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import seed_review_log  # noqa: E402
import roadmap_model  # noqa: E402 — 맨 위에서 가져온다(설치본 대역 프로브가 모듈 본문만 돌려 지연 import 를 못 본다)

AUDIT_OK = (
    "## 1. 원문\n\n로그인이 가끔 실패한다.\n\n## 2. 질문 전체\n\n### 라운드 1\n\n- 확인 질문: 최초 요청\n"
    "  - 내가 읽은 것: 「배포를 멈춘다.」 — 고름\n\n## 3. 긴 초안\n\n초안.\n\n## seed 에서 덜어 낸 것\n\n없음\n\n"
    "## 4. 비평과 냉독\n\n## 5. degrade\n\n없음\n\n## 6. 리뷰 결정\n\n")


def run(script, *args):
    r = subprocess.run([sys.executable, str(SCRIPTS / script)] + [str(a) for a in args], capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout, r.stderr


class Tmp(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.dir = pathlib.Path(self._td.name)

    def write(self, name, text):
        p = self.dir / name
        p.write_bytes(text.encode("utf-8"))
        return p


class InlineCodeHeading(unittest.TestCase):
    """백틱 안 `##` — 해당 없음: 그 줄을 제목으로 읽는 판독기가 없다(모든 제목 판독은 줄 머리에 닻을 내린다). 판독기마다 잠근다."""

    LINES = ["`## 6. 리뷰 결정` 은 코드 칸이다", "`## 2. 질문 전체`", "`# 제목` 도 마찬가지", "문장 `## 6.` 가운데"]

    def test_no_heading_reader_treats_it_as_a_heading(self):
        import brief_body
        import section6
        for ln in self.LINES:
            with self.subTest(ln):
                self.assertIsNone(section6.HEADING_SHAPED_RE.match(ln))
                self.assertIsNone(section6.ATX_HEADING_RE.match(ln))
                self.assertIsNone(section6.BRIEF_SECTION_HEAD_RE.match(ln))
                self.assertIsNone(section6.BRIEF_HEADLIKE_RE.match(ln))
                self.assertIsNone(section6.START_RE.search(ln))
                self.assertIsNone(section6.END_STRICT_RE.search(ln))
                self.assertIsNone(brief_body.is_section_head(ln))
                for h in seed_review_log.AUDIT_HEADINGS:
                    self.assertEqual(seed_review_log.heading_lines(ln, h), [])
                self.assertEqual(seed_review_log.heading_structure(ln), [])
                self.assertEqual(brief_body.head_problems(ln), [])

    def test_section_readers_keep_the_section_whole(self):
        audit = AUDIT_OK.replace("로그인이 가끔 실패한다.", "로그인이 가끔 실패한다. `## 6. 리뷰 결정` 을 적었다.")
        self.assertEqual(seed_review_log.heading_structure(audit), [])
        self.assertIn("`## 6. 리뷰 결정`", seed_review_log.section_body(audit, "## 1. 원문"))


def brief_body_module():
    import brief_body
    return brief_body


class AuditWholeBodySubsetRules(Tmp):
    """audit 전체에 payload 와 같은 부분집합 규칙(S19) — §6 앞 절의 열린 HTML 블록 · 들여 쓴 펜스가 §6 머리의 상태를 바꿔 가짜 앵커를
    그리지 못한다. 게이트는 빨갛고 로드맵 판독기는 FormatError 다."""

    FX = HERE / "fixtures"
    BT3 = "`" * 3
    CASES = [
        ("여는 주석이 §6 머리를 삼킨다", "<!--"),
        ("div 가 §6 머리 앞에 열려 있다", "<div>"),
        ("들인 펜스가 상태를 뒤집는다", "- a\n   " + "`" * 3 + "\n" + "`" * 3),
        ("문자 참조", "표 &amp; 표"),
        ("물결 들인 펜스", "  " + "~" * 3),
    ]

    def pair(self, extra):
        brief = (self.FX / "interview-brief-valid.md").read_text(encoding="utf-8")
        audit = (self.FX / "interview-brief-valid.audit.md").read_text(encoding="utf-8")
        if extra:
            audit = audit.replace("\n## 6. 사용자 원문", "\n" + extra + "\n\n## 6. 사용자 원문", 1)
        return brief, audit

    def write_pair(self, extra):
        brief, audit = self.pair(extra)
        self.write("interview-brief-valid.audit.md", audit)
        return self.write("interview-brief-valid.md", brief)

    def test_the_gate_is_red_for_each_case(self):
        for name, extra in self.CASES:
            with self.subTest(name):
                rc, out, err = run("check_brief.py", "gate", self.write_pair(extra))
                self.assertNotEqual(rc, 0, out)
                self.assertIn("audit 에 읽는 쪽마다 다르게 읽히는 글이 있다", out)

    def test_the_roadmap_readers_raise_format_error(self):
        import roadmap_render
        for name, extra in self.CASES:
            with self.subTest(name):
                brief, audit = self.pair(extra)
                with self.assertRaises(roadmap_model.FormatError):
                    roadmap_model.brief_universe(brief, audit)
                with self.assertRaises(roadmap_model.FormatError):
                    roadmap_render.index_brief(brief, audit)

    def test_refusal_line_numbers_point_outside_fences_and_are_never_zero(self):
        import check_brief
        text = "---\nname: x\n---\n" + self.BT3 + "\n<div>\n" + self.BT3 + "\n본문\n<div>\n끝\n"
        self.assertEqual(check_brief._line_no(text, "<div>"), 8)      # 펜스 안 같은 글자(5번째 줄)가 아니라 펜스 밖
        for name, extra in self.CASES:
            with self.subTest(name):
                _brief, audit = self.pair(extra)
                for ln, _why in brief_body_module().audit_subset_problems(audit):
                    self.assertGreater(check_brief._line_no(audit, ln), 0, ln)

    def test_positive_control_the_untouched_pair_passes(self):
        rc, out, err = run("check_brief.py", "gate", self.write_pair(""))
        self.assertEqual(rc, 0, out)
        brief, audit = self.pair("")
        roadmap_model.brief_universe(brief, audit)


if __name__ == "__main__":
    unittest.main()
