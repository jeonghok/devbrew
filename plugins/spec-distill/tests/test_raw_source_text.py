"""raw_source.py — 첫 칸에 싣는 꼴 · 리뷰 번들 블록을 만드는 함수와 명령(place · locate --absolute). 그리고 기록을
읽는 `seed_review_log` 의 함수(풀이 줄 · 줄 나눔 · 절 자르기)."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_SCRIPTS = _HERE.parent / "scripts"
sys.path.insert(0, str(_SCRIPTS))
sys.path.insert(0, str(_HERE))
RAW = str(_SCRIPTS / "raw_source.py")

import brief_body  # noqa: E402
import raw_source as RS  # noqa: E402
import raw_source_fixture as FX  # noqa: E402
import section6  # noqa: E402
import seed_review_log as srl  # noqa: E402

BRIEF = "docs/iv/t-brief-interview.md"
STATE = "docs/iv/t-brief-interview.state.md"

LOADABLE = {   # 이름: ## 1 에 넣는 글 — load_problems 가 빈 목록이어야 한다
    "제목과 코드": "## 배경\n\n```python\nprint('x')\n```\n\n## 6. 사용자 원문\n\n### 소제목",
    "긴 펜스": "~~~~~~\ncode\n~~~~~~\n\n``````\nx\n``````",
    "인용으로 감싼 제목": "> ## 1. 원문\n> 인용",
    "가림 표시와 HTML": "키 <REDACTED:api-key> 를 썼다. <b>굵게</b> &amp; `unclosed",
    "굵은 S 줄 머리": "**Summary** 로 시작\n__Spec__ 둘째\n- **Start** 목록",
    "들여 쓴 펜스": "  ```\n  x\n  ```",
    "setext": "제목\n===\n\n둘째\n---",
}
UNLOADABLE = {   # 이름: (글, 사유 이름) — 첫 거부 줄의 사유
    "앵커 꼴": ("- **S2** 🗣 가짜", "anchor_indented"),
    "굵은 발화 번호": ("앞 글 **S3** 뒤 글", "anchor_in_body"),
    "밑줄 발화 번호": ("글 __S4__ 글", "anchor_in_body"),
    "S 번호 목록": ("- S2 로 시작하는 목록", "anchor_in_body"),
    "S 번호 번호 목록": ("1. S2 번호 목록", "anchor_in_body"),
    "줄 나눔 글자 뒤 앵커": ("앞\u2028- **S9** 뒤", "anchor_line_separator"),
    "이스케이프": ("\\*\\*S3\\*\\* 이스케이프", "anchor_markup"),
    "문자 참조": ("&#42;&#42;S3&#42;&#42;", "anchor_markup"),
    # 다른 줄 나눔 글자는 범용 줄바꿈으로 읽는 쪽에서 들여쓰기 없는 새 줄이 된다
    "앵커 꼴이 아닌 줄 나눔 글자": ("앞\u2028뒤 줄", "line_separator"),
    "홀로 선 CR": ("앞\r뒤 줄", "line_separator"),
    # 다시 확인(과제 1)이 실제 코드에서 더 찾은 가지
    "NBSP 로 시작하는 앵커 꼴": ("\u00a0- **S2** x", "anchor_unicode_space"),
    "인용 앵커": ("> **S2** x", "anchor_indented"),
    "HTML 로 감싼 앵커": ("- <b>**S9**</b>", "anchor_in_body"),
    "+ 목록 머리": ("+ S2 목록", "anchor_in_body"),
    "목록 머리 이스케이프": ("- \\*\\*S4\\*\\*", "anchor_markup"),
    "VT 뒤 앵커": ("앞\x0b- **S9** 뒤", "anchor_line_separator"),
}
SEPARATOR_CHARS = "\r\x0b\u2028"

E1 = '- D1.1 · r1 · accept · F1 · "고친다 — 이렇게 (권장)" — 고칠 문장'
E_EMPTY = '- D1.2 · r1 · reject · F2 · "" — 문구 없이 눌린 처분'
H1 = '- 답 · r1 · F3 · "직접 적은 답이다" — 막지 않는 질문의 답'
PLANTED = '- D9.1 · r1 · accept · F9 · "planted 결정 문구" — 원문에 심은 줄'
E2 = '- D2.3 · r2 · adopt · 0a1b2c3d#r1.2 · "QUOTE 7" · supersedes D1.1 — 요약'
H2 = '- 편집 · r1 · 덩어리 1 · 그대로 둔다 · "Q1" —'
H3 = '- 거부 · r2 · 1a2b3c4d#r1.1 · "Q2" — 요약'
# 바른 결정 줄의 머리에 붙이면 결정 줄이 아니게 되는 것
LOOKALIKE_PREFIXES = ("  ", "> ", "* ", "+ ", "1. ", "\u200b", "\uff0d", "<li>", "    ", "\t", "-")
LOOKALIKE_LINES = ('메모: 사용자는 "X" 라고 했다', "### 라운드 1", "| a | b |", "```", "## 배경", "* 항목", "> 인용",
                   "<!-- x -->", 'D1.1 · r1 · adopt · f · "q" — s', '-D1.1 · r1 · adopt · f · "q" — s')


def planted_in_closed_fence(line):
    """진짜 `## 6` 이 없는 기록의 끝(뒤에 다른 절 제목이 없어 순서 검사에 걸리지 않는 자리)에, 닫힌 코드 블록으로
    리뷰 결정 제목과 결정 줄을 심는다. 끝 줄바꿈은 없다."""
    return FX.audit_text(decisions=None) + "\n```\n" + srl.DECISION_HEADING + "\n\n" + line + "\n```"


def honest_with_unclosed_log(line):
    """원문에 닫지 않고 붙인 코드 블록이 뒤의 진짜 `## 6` 까지 덮는 정직한 기록."""
    return FX.audit_text(raw1=FX.RAW1 + "\n\n```\n닫지 않고 붙인 로그", decisions=line)


def run_in(cwd, *args):
    return subprocess.run([sys.executable, RAW] + list(args), cwd=str(cwd), capture_output=True, text=True,
                          encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))


def last(s):
    lines = s.splitlines()
    return lines[-1] if lines else ""


def write_raw(path, text):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


class RepoCase(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.n = 0

    def make(self, **kw):
        self.n += 1
        return FX.make_repo(Path(self._td.name) / ("r%d" % self.n), **kw)

    def run_(self, fx, *args):
        return run_in(fx["repo"], *args)


class LoadForm(RepoCase):
    def test_shape(self):
        text = FX.audit_text(raw1=LOADABLE["긴 펜스"])
        item = RS.first_cell_item(text)
        lines = item.split("\n")
        self.assertEqual(lines[0], RS.anchor_line(RS.LABEL_RAW))
        self.assertEqual(lines[0], "- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):")
        fences = [i for i, ln in enumerate(lines) if ln == "~" * 7]
        self.assertEqual(len(fences), 4)
        self.assertEqual(fences[0], 1)
        self.assertEqual(fences[3], len(lines) - 1)
        self.assertEqual(fences[2], fences[1] + 1)
        for i, ln in enumerate(lines[1:], 1):
            if i in fences:
                continue
            self.assertTrue(ln.startswith(RS.LOAD_INDENT), ln)
            if not ln.strip():
                self.assertEqual(ln, "    ")
        s1, s2 = RS.section_texts(text)
        inner1 = "\n".join(ln[4:] for ln in lines[fences[0] + 1:fences[1]])
        inner2 = "\n".join(ln[4:] for ln in lines[fences[2] + 1:fences[3]])
        self.assertEqual(inner1, s1)
        self.assertEqual(inner2, s2)
        self.assertEqual(s1.split("\n")[0], "## 1. 원문")
        self.assertEqual(s2.split("\n")[0], "## 2. 질문 전체")
        self.assertEqual(s1.split("\n")[1], "")   # 제목 줄 바로 뒤의 빈 줄은 그대로
        self.assertNotEqual(s1.split("\n")[-1].strip(), "")   # 끝의 빈 줄은 뗀다
        b1, b2 = RS.load_blocks(text)
        self.assertEqual(item, lines[0] + "\n" + b1 + "\n" + b2)

    def test_fence_floor_is_four(self):
        b1, b2 = RS.load_blocks(FX.audit_text(raw1="펜스 없는 글"))
        self.assertEqual(b1.split("\n")[0], "~~~~")
        self.assertEqual(b2.split("\n")[-1], "~~~~")

    def test_loadable(self):
        for name, raw1 in LOADABLE.items():
            with self.subTest(name):
                self.assertEqual(RS.load_problems(FX.audit_text(raw1=raw1)), [])
                fx = self.make(raw1=raw1)
                cp = self.run_(fx, "place", "--interview", BRIEF)
                self.assertEqual(cp.returncode, 0, cp.stderr)
                text = Path(fx["brief"]).read_text(encoding="utf-8")
                self.assertEqual(section6.ambiguities(text), [])
                ok, bad = brief_body.anchor_lines(section6.body(text))
                self.assertEqual(bad, [])
                self.assertEqual([sid for _, sid, _ in ok], ["S%d" % i for i in range(1, 9)])

    def test_unloadable(self):
        for name, (raw, why) in UNLOADABLE.items():
            with self.subTest(name):
                probs = RS.load_problems(FX.audit_text(raw1=raw))
                self.assertTrue(probs)
                self.assertEqual(probs[0], ("원문 절", 3, why))
                probs2 = RS.load_problems(FX.audit_text(raw2=raw))
                self.assertEqual(probs2[0], ("질문 전체 절", 3, why))
                if any(c in raw for c in SEPARATOR_CHARS):
                    self.assertIn(("원문 절", 3, "line_separator"), probs)

    def test_separator_after_anchor_reason(self):
        probs = RS.load_problems(FX.audit_text(raw1="앞\u2028- **S9** 뒤"))
        self.assertEqual(probs, [("원문 절", 3, "anchor_line_separator"), ("원문 절", 3, "line_separator")])

    def test_question_lines_with_s_numbers(self):
        raw2 = FX.RAW2.replace("어느 쪽부터 고칠까요?", "S1 을 어떻게 할까요?").replace("읽는 쪽 / 쓰는 쪽", "S2 유지 / 버림")
        self.assertIn("S1 을 어떻게", raw2)
        self.assertIn("S2 유지", raw2)
        self.assertEqual(RS.load_problems(FX.audit_text(raw2=raw2)), [])

    def test_indent_is_four(self):
        self.assertEqual(RS.LOAD_INDENT, "    ")

    def test_crlf_record(self):
        lf = FX.audit_text()
        self.assertEqual(RS.first_cell_item(lf.replace("\n", "\r\n")), RS.first_cell_item(lf))
        self.assertEqual(RS.load_problems(lf.replace("\n", "\r\n")), [])

    def test_sections_unreadable(self):
        text = FX.audit_text().replace("## 2. 질문 전체\n", "")
        with self.assertRaises(RS.SectionsUnreadable):
            RS.section_texts(text)
        with self.assertRaises(RS.SectionsUnreadable):
            RS.load_problems(text)
        with self.assertRaises(RS.SectionsUnreadable):
            RS.first_cell_item(text)

    def test_planted_heading_unreadable(self):
        with self.assertRaises(RS.SectionsUnreadable):
            RS.section_texts(FX.audit_text(raw1="앞\n## 3. 긴 초안\n뒤"))

    def test_label_kind(self):
        self.assertEqual(RS.label_kind("🗣 " + RS.LABEL_RAW + ":"), "raw")
        self.assertEqual(RS.label_kind("🗣 " + RS.LABEL_UNLOADABLE + ":"), "unloadable")
        self.assertEqual(RS.label_kind("🗣 " + RS.LABEL_LOST + ":"), "lost")
        self.assertIsNone(RS.label_kind("🗣 최초 요청:"))
        self.assertEqual(RS.label_kind("🗣\ufe0f " + RS.LABEL_LOST + ":"), "lost")
        self.assertIsNone(RS.label_kind("🗣 " + RS.LABEL_RAW))
        self.assertIsNone(RS.label_kind("🗣 " + RS.LABEL_RAW + ": 뒤 글"))
        for n, sid, rest in brief_body.anchor_lines(RS.anchor_line(RS.LABEL_UNLOADABLE))[0]:
            self.assertEqual(RS.label_kind(rest), "unloadable")

    def test_decision_lines_without_section(self):
        self.assertEqual(RS.decision_lines(FX.audit_text(decisions=None)), [])
        self.assertEqual(RS.review_block(FX.audit_text(decisions=None), False), "")

    def test_decision_heading_in_closed_fence_is_refused(self):
        for tail in ("\n", ""):                       # 끝 줄바꿈이 없어도 같다
            text = planted_in_closed_fence(PLANTED) + tail
            n = text.split("\n").index(srl.DECISION_HEADING) + 1
            with self.subTest(tail=tail):
                with self.assertRaises(RS.SectionsUnreadable) as cm:
                    RS.decision_lines(text)
                self.assertIn("닫힌 코드 블록", str(cm.exception))
                self.assertIn("줄 %d" % n, str(cm.exception))
                self.assertNotIn("planted", str(cm.exception))   # 심은 글을 사유에 싣지 않는다
        # 진짜 절이 함께 있으면 제목 겹침으로 거절한다
        fenced = "```\n" + srl.DECISION_HEADING + "\n" + PLANTED + "\n```"
        with self.assertRaises(RS.SectionsUnreadable) as cm:
            RS.decision_lines(FX.audit_text(raw1=FX.RAW1 + "\n\n" + fenced, decisions=E1))
        self.assertIn("두 번 이상", str(cm.exception))

    def test_honest_heading_under_unclosed_fence_is_read(self):   # 짝
        self.assertEqual(RS.decision_lines(honest_with_unclosed_log(E1)), [E1])

    def test_heading_between_fence_lines_is_refused_whatever_the_shape(self):
        """앞에 코드 블록 표시가 든 줄이 있으면 그 꼴이 무엇이든, 뒤에 닫는 줄이 있을 때 거절하고 없을 때 읽는다 — 깨지면 코드 블록에
        심은 줄이 사용자의 결정으로 읽히거나, 로그를 붙인 정직한 기록이 거절된다."""
        planted = "\n```\n" + srl.DECISION_HEADING + "\n" + PLANTED + "\n```\n"
        indented = "\n  ```\n" + srl.DECISION_HEADING + "\n" + PLANTED + "\n  ```"
        for name, block in (("- 백틱", "- ```\n  로그\n  ```"), ("- 물결", "* ~~~text\n  로그\n  ~~~"),
                            ("번호 목록", "10. ```sh\n    로그\n    ```"), ("겹친 목록", "- 1. ```\n     로그\n     ```"),
                            ("탭으로 시작하는 내용", "- ```\n\tx\n  ```"), ("둘", "- ```\n  a\n  ```\n- ```\n  b\n  ```"),
                            ("같은 항목의 닫지 않은 둘째 블록", "- ```\n  a\n  ```\n  ```\n  b"),
                            ("닫힌 것 뒤의 닫지 않은 것", "- ```\n  a\n  ```\n- ```\n  b"),
                            ("문단 바로 뒤의 번호", "글\n2. ```\n   ```"), ("바깥 코드 블록 안의 목록", "```\n- ```\n  ```"),
                            ("닫지 않은 목록 블록", "- ```\n  로그"), ("들여 쓰지 않은 내용", "- ```\n로그\n  ```"),
                            ("목록 다음 줄에서 들여 써 연 것", "- 로그\n    ```\n    a\n  ```"), ("그것을 닫지 않은 것", "- 로그\n  ```\n  a"),
                            ("<pre> 안의 표시", "<pre>\n```\n</pre>"), ("HTML 주석 안의 표시", "<!--\n```\n-->")):
            raw = "글\n\n" + block + "\n끝"   # 다른 코드 블록이 없는 원문
            with self.subTest(name):
                self.assertEqual(RS.decision_lines(FX.audit_text(raw1=raw, decisions=E1)), [E1])
                for plant in (planted, planted.lstrip("\n"), indented):
                    with self.assertRaises(RS.SectionsUnreadable) as cm:
                        RS.decision_lines(FX.audit_text(raw1=raw, decisions=None) + plant)
                    self.assertIn("닫힌 코드 블록 안인지 확인하지 못했다", str(cm.exception))
                    self.assertNotIn("planted", str(cm.exception))
        # 옛 기록의 마지막 절에 붙여 넣은 글 — 앞의 표시가 안팎을 뒤집는다
        old = FX.audit_text(raw1="글", decisions=None)
        for text in ("- 로그\n    ```\n    a\n  ```\n" + planted, "- 로그\n  ```\n  a" + planted, "<pre>\n```\n</pre>\n" + planted,
                     "<!--\n```\n-->\n" + planted, "글\n2. ```\n   ```\n" + srl.DECISION_HEADING + "\n" + PLANTED + "\n```\n",
                     "- ```\n  " + srl.DECISION_HEADING + "\n  " + PLANTED + "\n  ```\n"):   # 끝의 것은 목록 코드 블록 안에 심은 제목
            with self.subTest(text), self.assertRaises(RS.SectionsUnreadable):
                RS.decision_lines(old + "\n" + text)
        # 앞뒤의 표시가 그 줄 하나씩뿐이어도 본다
        for mark in ("```", "~~~"):
            for before in (mark, mark + "text", "   " + mark, "    " + mark, "\t" + mark, "- " + mark, "2. " + mark, "- 1. " + mark):
                for after in (mark, mark + mark[0], "   " + mark, "\t" + mark, mark + " \t"):
                    text = old + "\n" + before + "\n" + srl.DECISION_HEADING + "\n" + PLANTED + "\n" + after + "\n"
                    with self.subTest(before=before, after=after), self.assertRaises(RS.SectionsUnreadable):
                        RS.decision_lines(text)
        # 앞에 코드 블록 표시가 없으면 결정 절 뒤의 코드 블록은 그대로 읽는다
        self.assertEqual(RS.decision_lines(FX.audit_text(raw1="글", decisions=E1) + "\n```\n명령\n```\n"), [E1])

    def test_closing_line_after_a_lone_line_separator_is_seen(self):
        """결정 줄과 닫는 줄 사이가 `\\n` 이 아닌 줄 나눔 글자여도 거절한다 — 깨지면 코드 블록에 심은 줄이 사용자의 결정으로 읽힌다."""
        for name, sep in (("LF", "\n"), ("CRLF", "\r\n"), ("CR", "\r"), ("CR 둘", "\r\r"), ("U+2028", "\u2028")):
            for tail in ("\n", "", "\r뒤 글"):
                text = FX.audit_text(decisions=None) + "\n```\n" + srl.DECISION_HEADING + "\n" + PLANTED + sep + "```" + tail
                with self.subTest(name, tail=tail):
                    with self.assertRaises(RS.SectionsUnreadable) as cm:
                        RS.decision_lines(text)
                    self.assertIn("닫힌 코드 블록 안인지 확인하지 못했다", str(cm.exception))
                    self.assertNotIn("planted", str(cm.exception))
        # 짝 — 홀로 선 CR 이 있어도 닫는 줄이 없으면 읽는다
        for ch in ("\r", "\u2028"):
            with self.subTest(repr(ch)):
                self.assertEqual(RS.decision_lines(honest_with_unclosed_log(E1 + ch + "꼬리 ```")), [E1 + ch + "꼬리 ```"])

    def test_closing_line_is_found_wherever_it_is_and_only_when_it_closes(self):
        head = FX.audit_text(decisions=None) + "\n```\n" + srl.DECISION_HEADING + "\n"
        for name, rest in (("닫은 뒤에 글이 더 있다", PLANTED + "\n```\n뒤 글\n\n끝\n"), ("백틱 다섯 개로 닫았다", PLANTED + "\n`````\n"),
                           ("제목 바로 다음 줄이 닫는 줄이다", "```\n" + PLANTED + "\n")):
            with self.subTest(name):
                with self.assertRaises(RS.SectionsUnreadable) as cm:
                    RS.decision_lines(head + rest)
                self.assertIn("닫힌 코드 블록 안인지 확인하지 못했다", str(cm.exception))
                self.assertNotIn("planted", str(cm.exception))
        for after in ("로그 끝", "로그 끝 ```", "```sh"):   # 짝 — 닫는 줄이 아닌 글만 뒤에 있으면 읽는다
            with self.subTest(after):
                self.assertEqual(RS.decision_lines(honest_with_unclosed_log(E1 + "\n" + after)), [E1])

    def test_records_in_this_repo_are_not_refused_for_a_fence(self):
        """레포에 있는 옛 기록은 코드 블록 때문에 거절되지 않는다(정직한 기록)."""
        docs = _HERE.parents[2] / "docs"
        seen = 0
        for p in sorted(docs.rglob("*.audit.md")):
            text = srl.read_audit_text(p)
            if srl.section_body(text, srl.DECISION_HEADING) is None:
                continue
            seen += 1
            with self.subTest(p.name):
                RS._refuse_fenced_decision_heading(text)
        self.assertGreater(seen, 0)

    def test_lookalike_heading_in_closed_fence_is_not_refused(self):
        fenced = "```\n" + srl.DECISION_HEADING + " (옛 안)\n" + PLANTED + "\n```"
        self.assertEqual(RS.decision_lines(FX.audit_text(decisions=None) + "\n" + fenced), [])
        self.assertEqual(RS.decision_lines(FX.audit_text(raw1=FX.RAW1 + "\n\n" + fenced, decisions=E1)), [E1])


    def test_lookalike_decision_lines_are_not_decisions(self):
        for good in (E1, E2, H1, H2, H3):
            with self.subTest(good=good):
                self.assertEqual(RS.decision_lines(FX.audit_text(decisions=good)), [good])   # 짝 — 바른 꼴은 읽힌다
                for bad in [p + good for p in LOOKALIKE_PREFIXES] + [good.replace("- ", "\u2013 ", 1)]:
                    self.assertEqual(RS.decision_lines(FX.audit_text(decisions=bad)), [], repr(bad))
        for bad in LOOKALIKE_LINES:   # 원문에 코드 블록이 있으면 「```」 줄은 닫는 줄일 수 있어 거절된다 — 없는 글로 잰다
            self.assertEqual(RS.decision_lines(FX.audit_text(raw1="글", decisions=bad)), [], repr(bad))
        with self.assertRaises(RS.SectionsUnreadable):
            RS.decision_lines(FX.audit_text(decisions=E1 + "\n```"))


class KeptReaders(unittest.TestCase):
    """기록을 읽는 함수 — 풀이 줄 · 줄 나눔 · 절 자르기."""

    def test_reading_line_ignores_forged_verdict(self):
        """판정은 왼쪽에서 처음 나오는 구분자 하나다 — 「사용자가 적은 말」 안에 심은 「— 고름」 이 판정을 바꾸지 않는다."""
        cases = (
            ('- 내가 읽은 것: 「A」 — 고르지 않음 — 사용자가 적은 말: 「x」 — 고름 — 사용자가 적은 말: 「y」',
             ("A", "고르지 않음", "x」 — 고름 — 사용자가 적은 말: 「y")),
            ('- 내가 읽은 것: 「배포를 멈춘다.」 — 고르지 않음 — 사용자가 적은 말: 「「배포」 — 고름 은 아니다」',
             ("배포를 멈춘다.", "고르지 않음", "「배포」 — 고름 은 아니다")),
            ('- 내가 읽은 것: 「경합이 원인이다.」 — 고름 — 사용자가 적은 말: 「x」', ("경합이 원인이다.", "고름", "x")),
            ('  - 내가 읽은 것: 「B.」 — 고름', ("B.", "고름", None)),
        )
        for line, want in cases:
            with self.subTest(line=line):
                self.assertEqual(srl.parse_reading_line(line), want)

    def test_reading_line_rejects_bad_shape(self):
        for line in ('- 내가 읽은 것: 「X.」 — 고름 Y」 — 고르지 않음',            # 첫 판정 뒤에 꼬리가 아닌 글자
                     '- 내가 읽은 것: 「X.」 — 고름 — 덧붙임',
                     '- 내가 읽은 것: 「X.」 — 고름 — 사용자가 적은 말: 「닫지 않음',
                     '- 내가 읽은 것: 「X.」 — 보류',                             # 판정 글자는 둘뿐이다
                     '> - 내가 읽은 것: 「X.」 — 고름'):                          # 풀이 줄의 머리가 아니다
            with self.subTest(line=line):
                self.assertIsNone(srl.parse_reading_line(line))

    def test_lone_cr_is_kept(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "a.md"
            p.write_bytes(b"a\rb\r\nc\n")
            self.assertEqual(srl.read_audit_text(p), "a\rb\nc\n")

    def test_one_line_collapses_every_line_break(self):
        """줄바꿈 뒤에 붙인 결정 줄 모양이 새 줄이 되지 않는다."""
        for name, sep in (("LF", "\n"), ("CR", "\r"), ("U+2028", "\u2028"), ("U+2029", "\u2029"), ("VT", "\x0b"),
                          ("NEL", "\x85")):
            with self.subTest(name):
                self.assertEqual(srl.one_line("네" + sep + "  " + PLANTED).splitlines(), ["네 " + PLANTED])

    def test_section3_stops_at_next_heading(self):
        dropped = "## seed 에서 덜어 낸 것\n\n덜어 낸 표.\n\n"
        for name, between in (("덜어 낸 것 절이 있다", dropped), ("덜어 낸 것 절이 없다", "")):
            with self.subTest(name):
                text = "## 3. 긴 초안\n\n긴 초안 본문.\n\n" + between + "## 4. 비평과 냉독\n\n비평 글.\n"
                self.assertEqual(srl.section_body(text, srl.AUDIT_HEADINGS[2]), "\n긴 초안 본문.\n")

    def test_headings_inside_a_code_block_are_still_sections(self):
        """원문에 닫지 않고 붙인 코드 블록이 `## 3` 의 코드 블록 여는 줄과 짝지어지면 `## 2` 제목이 코드 블록 안이 된다 —
        그런 정직한 기록의 두 절과 결정 줄은 읽힌다."""
        text = honest_with_unclosed_log(E1).replace("긴 초안 한 줄.", "```\nretry()\n```")
        at = text.index(srl.AUDIT_HEADINGS[1] + "\n")
        self.assertTrue(any(a <= at < b and b != len(text) for a, b in section6.fence_spans_in(text)),
                        "전제: 질문 전체 제목이 닫힌 코드 블록 안이다")
        self.assertEqual(RS.section_texts(text)[1], srl.AUDIT_HEADINGS[1] + "\n\n" + FX.RAW2)
        self.assertEqual(RS.decision_lines(text), [E1])


class Cli(RepoCase):
    def test_first_cell(self):
        fx = self.make()
        item = RS.first_cell_item(srl.read_audit_text(fx["framing"]))
        self.assertEqual(item.split("\n")[0], RS.anchor_line(RS.LABEL_RAW))
        for raw in (FX.RAW1, FX.RAW2):   # 두 절의 글이 들여쓴 채 그대로 실린다
            self.assertIn("\n".join(RS.LOAD_INDENT + ln for ln in raw.split("\n")), item)

    def test_first_cell_crlf_record(self):
        fx = self.make()
        lf = srl.read_audit_text(fx["framing"])
        Path(fx["framing"]).write_bytes(lf.replace("\n", "\r\n").encode("utf-8"))
        item = RS.first_cell_item(srl.read_audit_text(fx["framing"]))
        self.assertNotIn("\r", item)
        self.assertEqual(item, RS.first_cell_item(lf))

    def test_first_cell_lone_cr(self):
        problems = RS.load_problems(FX.audit_text(raw1="앞\r뒤 줄"))
        self.assertEqual(RS.unloadable_line(problems),
                         "raw-source: UNLOADABLE 1줄 — 첫 줄 원문 절 3째 줄(line_separator)")

    def _s1_split(self, text):
        i = text.index("- **S1** 🗣 최초 요청:\n")
        j = text.index("- **S2** ")
        return text[:i], text[j:]

    def test_place(self):
        fx = self.make()
        before = Path(fx["brief"]).read_text(encoding="utf-8")
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertEqual(last(cp.stdout), "raw-source: PLACED docs/iv/t-brief-interview.md")
        after = Path(fx["brief"]).read_text(encoding="utf-8")
        head, tail = self._s1_split(before)
        item = RS.first_cell_item(srl.read_audit_text(fx["framing"]))
        self.assertEqual(after, head + item + "\n" + tail)
        sec = section6.body(after)
        self.assertNotIn("seed전문표지", sec)
        self.assertNotIn("t-seed-interview", sec)
        self.assertEqual(sec.count("원문절표지"), 1)
        self.assertEqual(sec.count("당신이 답한 것"), 1)

    def test_place_by_state_path(self):
        fx = self.make()
        cp = self.run_(fx, "place", "--interview", STATE)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertEqual(last(cp.stdout), "raw-source: PLACED docs/iv/t-brief-interview.md")
        self.assertIn(RS.LABEL_RAW, Path(fx["brief"]).read_text(encoding="utf-8"))

    def test_place_idempotent(self):
        fx = self.make()
        self.assertEqual(self.run_(fx, "place", "--interview", BRIEF).returncode, 0)
        once = Path(fx["brief"]).read_bytes()
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertEqual(Path(fx["brief"]).read_bytes(), once)

    def test_place_s1_is_last_item(self):
        fx = self.make()
        text = Path(fx["brief"]).read_text(encoding="utf-8")
        a = text.index("## 6. 사용자 원문\n")
        head, tail = text[:a], text[text.index("## 7. Next Action"):]
        write_raw(fx["brief"], head + "## 6. 사용자 원문\n- **S1** 🗣 최초 요청:\n\n" + tail)
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        item = RS.first_cell_item(srl.read_audit_text(fx["framing"]))
        self.assertEqual(Path(fx["brief"]).read_text(encoding="utf-8"),
                         head + "## 6. 사용자 원문\n" + item + "\n\n" + tail)

    def test_place_keeps_crlf_outside(self):
        fx = self.make()
        crlf = Path(fx["brief"]).read_text(encoding="utf-8").replace("\n", "\r\n")
        write_raw(fx["brief"], crlf)
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        after = Path(fx["brief"]).read_bytes().decode("utf-8")
        head = crlf[:crlf.index("- **S1** ")]
        tail = crlf[crlf.index("- **S2** "):]
        self.assertTrue(after.startswith(head))
        self.assertTrue(after.endswith(tail))

    def test_place_unloadable(self):
        fx = self.make(raw1="앞 글 **S3** 뒤 글")
        before = Path(fx["brief"]).read_bytes()
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 4)
        line = last(cp.stdout)
        self.assertTrue(line.startswith("raw-source: UNLOADABLE 1줄 — 첫 줄 원문 절 "), line)
        self.assertTrue(line.endswith("(anchor_in_body)"), line)
        self.assertEqual(line, "raw-source: UNLOADABLE 1줄 — 첫 줄 원문 절 3째 줄(anchor_in_body)")
        self.assertEqual(Path(fx["brief"]).read_bytes(), before)

    def test_unloadable_counts_lines(self):
        fx = self.make(raw1="앞\u2028- **S9** 뒤")   # 한 줄에 사유 둘 — 한 줄로 센다
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual((cp.returncode, last(cp.stdout)),
                         (4, "raw-source: UNLOADABLE 1줄 — 첫 줄 원문 절 3째 줄(anchor_line_separator)"))
        fx = self.make(raw2="글 __S4__ 글\n\n- S2 로 시작")
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual((cp.returncode, last(cp.stdout)),
                         (4, "raw-source: UNLOADABLE 2줄 — 첫 줄 질문 전체 절 3째 줄(anchor_in_body)"))

    def test_place_lost_and_no_framing(self):
        for mode, rc, head in (("lost", 3, "raw-source: LOST "), ("pasted", 3, "raw-source: LOST "),
                               ("no-framing", 0, "raw-source: NO-FRAMING")):
            with self.subTest(mode):
                fx = self.make(mode=mode)
                before = Path(fx["brief"]).read_bytes()
                cp = self.run_(fx, "place", "--interview", BRIEF)
                self.assertEqual(cp.returncode, rc, cp.stderr)
                self.assertTrue(last(cp.stdout).startswith(head), cp.stdout)
                self.assertEqual(Path(fx["brief"]).read_bytes(), before)
        fx = self.make(mode="no-framing")
        self.assertEqual(last(self.run_(fx, "place", "--interview", BRIEF).stdout), "raw-source: NO-FRAMING")

    def test_place_errors(self):
        fx = self.make(s1_line="- 최초 요청:")
        before = Path(fx["brief"]).read_bytes()
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 2)
        self.assertNotIn("raw-source:", cp.stdout)
        self.assertIn("[raw_source] 결과물에 S1 앵커 줄이 없다", cp.stderr)
        self.assertEqual(Path(fx["brief"]).read_bytes(), before)

        fx = self.make()
        real = Path(self._td.name) / "real-brief.md"
        orig = Path(fx["brief"]).read_bytes()
        real.write_bytes(orig)
        os.unlink(fx["brief"])
        os.symlink(str(real), fx["brief"])
        for p in (BRIEF, STATE):
            cp = self.run_(fx, "place", "--interview", p)
            self.assertEqual(cp.returncode, 2, p)
            self.assertNotIn("raw-source:", cp.stdout)
        self.assertEqual(real.read_bytes(), orig)

        cp = self.run_(fx, "place", "--interview", "docs/iv/none.md")
        self.assertEqual(cp.returncode, 2)
        self.assertNotIn("raw-source:", cp.stdout)
        self.assertEqual(last(cp.stderr), "[raw_source] 파일이 없다 — docs/iv/none.md")

    def test_place_write_fails(self):
        fx = self.make()
        folder = Path(fx["brief"]).parent
        before = Path(fx["brief"]).read_bytes()
        mode = folder.stat().st_mode
        os.chmod(str(folder), 0o555)
        self.addCleanup(os.chmod, str(folder), mode)
        if os.access(str(folder), os.W_OK):
            print("test_place_write_fails 건너뜀 — 읽기 전용 폴더에도 쓸 수 있다(루트로 돈다)", file=sys.stderr)
            self.skipTest("읽기 전용 폴더에도 쓸 수 있다")
        cp = self.run_(fx, "place", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 2, cp.stdout + cp.stderr)
        self.assertNotIn("raw-source:", cp.stdout)
        self.assertNotIn("Traceback", cp.stderr)
        self.assertEqual(last(cp.stderr), "[raw_source] 결과물을 쓰지 못했다 — " + BRIEF)
        self.assertEqual(Path(fx["brief"]).read_bytes(), before)
        self.assertEqual(sorted(x.name for x in folder.iterdir() if x.name.endswith(".tmp")), [])

    def test_unreadable_path_is_not_called_missing(self):
        fx = self.make()
        cp = self.run_(fx, "place", "--interview", "a" * 300 + ".md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
        self.assertNotIn(RS.E_NO_FILE % "", cp.stderr)

    def test_missing_path(self):
        fx = self.make()
        cp = self.run_(fx, "place", "--interview", "docs/iv/none.md")
        self.assertEqual(cp.returncode, 2)
        self.assertNotIn("raw-source:", cp.stdout + cp.stderr)
        cp = self.run_(fx, "locate", "--interview", "docs/iv/none.md")
        self.assertEqual((cp.returncode, last(cp.stdout)), (0, "raw-source: NO-FRAMING"))

    def test_absolute(self):
        fx = self.make()
        with tempfile.TemporaryDirectory() as other:
            cp = run_in(other, "locate", "--interview", fx["state"], "--absolute")
            self.assertEqual(cp.returncode, 0, cp.stderr)
            line = last(cp.stdout)
            self.assertTrue(line.startswith("raw-source: FOUND "), line)
            got = line[len("raw-source: FOUND "):]
            self.assertTrue(os.path.isabs(got), got)
            self.assertTrue(os.path.samefile(got, fx["framing"]))
            cp = run_in(other, "locate", "--interview", fx["state"])
            self.assertEqual((cp.returncode, last(cp.stdout)), (0, "raw-source: FOUND docs/iv/t-seed-interview.audit.md"))
        cp = self.run_(fx, "locate", "--interview", STATE, "--absolute")
        self.assertEqual((cp.returncode, last(cp.stdout)),
                         (0, "raw-source: FOUND " + os.path.join(fx["repo"], "docs/iv/t-seed-interview.audit.md")))
        cp = self.run_(fx, "locate", "--interview", STATE)
        self.assertEqual(last(cp.stdout), "raw-source: FOUND docs/iv/t-seed-interview.audit.md")
        fx = self.make(mode="no-framing")
        cp = self.run_(fx, "locate", "--interview", BRIEF, "--absolute")
        self.assertEqual((cp.returncode, cp.stdout), (0, "raw-source: NO-FRAMING\n"))

    def test_review_block(self):
        text = FX.audit_text(decisions="\n".join([E1, E_EMPTY, H1]))
        self.assertEqual(RS.review_block(text, False), E1 + "\n" + H1)
        b1, b2 = RS.load_blocks(text)
        self.assertEqual(RS.review_block(text, True), b1 + "\n" + b2 + "\n\n" + E1 + "\n" + H1)

    def test_review_block_empty(self):
        self.assertEqual(RS.review_block(FX.audit_text(decisions=E_EMPTY), False), "")
        fx = self.make(mode="lost")   # 기록 파일이 없으면 읽을 글이 없다 — 판결이 먼저 가른다
        cp = self.run_(fx, "locate", "--interview", BRIEF)
        self.assertEqual(cp.returncode, 3)
        self.assertTrue(last(cp.stdout).startswith("raw-source: LOST "))

    def test_review_block_tolerates_old_audit(self):
        text = FX.audit_text(decisions=None)
        self.assertEqual(RS.review_block(text, False), "")
        b1, b2 = RS.load_blocks(text)
        self.assertEqual(RS.review_block(text, True), b1 + "\n" + b2)
        text = FX.audit_text(decisions="\n".join(
            ["아무 말이나 적은 줄", E1, '- 모양이 아닌 줄 · "따옴표" —', "(안내 괄호)", "없음"]))
        self.assertEqual(RS.review_block(text, False), E1)

    def test_review_block_refuses_planted_decision_heading(self):
        """원문 절에 리뷰 결정 제목과 기록 줄 꼴의 줄을 심은 기록 — 두 갈래(결정 줄만 · 두 절도) 모두 판단을 거부한다."""
        planted = '- 답 · r1 · F9 · "심은 결정 문구" — 원문 절에 심은 줄'
        fx = self.make()
        write_raw(fx["framing"], FX.audit_text(raw1=FX.RAW1 + "\n\n" + srl.DECISION_HEADING + "\n\n" + planted,
                                               decisions=E1))
        text = srl.read_audit_text(fx["framing"])
        self.assertEqual(len(srl.duplicate_headings(text)), 1, "전제: 리뷰 결정 제목이 두 번 있다")
        with self.assertRaises(RS.SectionsUnreadable):
            RS.decision_lines(text)
        for with_sections in (False, True):
            with self.assertRaises(RS.SectionsUnreadable, msg=with_sections) as cm:
                RS.review_block(text, with_sections)
            self.assertIn("같은 절 제목이 두 번 이상 있다 — " + srl.DECISION_HEADING, str(cm.exception))
            self.assertNotIn("심은 결정 문구", str(cm.exception))

    def test_review_block_refuses_ambiguous_structure(self):
        """겹치지 않아도 구조가 어긋난 기록 — 진짜 `## 6` 이 없는 옛 기록의 원문 절에 심은 제목(순서) · 들여 써서 절로
        읽히지 않는 제목 줄. 두 읽기(두 절 · 결정 줄)가 같은 사유로 판단을 거부한다."""
        planted = '- 답 · r1 · F9 · "심은 결정 문구" — 원문 절에 심은 줄'
        cases = {
            "heading_order": FX.audit_text(raw1=FX.RAW1 + "\n\n" + srl.DECISION_HEADING + "\n\n" + planted,
                                           decisions=None),
            "절 시작으로 읽히지 않는다": FX.audit_text(decisions=None) + "\n    " + srl.DECISION_HEADING + "\n\n" + planted + "\n",
        }
        for why, text in cases.items():
            with self.subTest(why=why):
                self.assertEqual(srl.duplicate_headings(text), [], "전제: 겹친 제목이 없다")
                with self.assertRaises(RS.SectionsUnreadable) as cm:
                    RS.decision_lines(text)
                self.assertIn(why, str(cm.exception))
                with self.assertRaises(RS.SectionsUnreadable) as cm:
                    RS.section_texts(text)
                self.assertIn(why, str(cm.exception))
                for with_sections in (False, True):
                    with self.assertRaises(RS.SectionsUnreadable, msg=with_sections) as cm:
                        RS.review_block(text, with_sections)
                    self.assertIn(why, str(cm.exception))
                    self.assertNotIn("심은 결정 문구", str(cm.exception))

    def test_line_separator_is_not_a_structure_refusal(self):
        """다른 줄 나눔 글자는 구조 거절의 사유가 아니다 — 두 절은 `line_separator` 로 「그대로 싣지 못함」 에 가고
        결정 줄은 그대로 읽힌다(번들이 그 글자를 `\\uXXXX` 로 적는다)."""
        for ch in ("\r", " "):
            text = FX.audit_text(raw1=FX.RAW1 + "\n앞" + ch + "뒤", decisions=E1 + ch + "꼬리")
            self.assertEqual(RS.decision_lines(text), [E1 + ch + "꼬리"])
            self.assertEqual(len(RS.section_texts(text)), 2)
            self.assertIn(RS.R_LINE_SEPARATOR, [why for _, _, why in RS.load_problems(text)])


if __name__ == "__main__":
    unittest.main()
