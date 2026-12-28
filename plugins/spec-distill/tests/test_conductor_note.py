#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_note.py — 리더 자리 글 쓰기 · 보기 · 지난 시간(설계 §3.1 · §3.2 · §3.7 · AC15).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_conductor_note.py
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import conductor_note as N  # noqa: E402

NOTE = SCRIPTS / "conductor_note.py"
LEDGER = SCRIPTS / "conductor_ledger.py"
RM = "docs/r/rm/roadmap.md"
SID, OTHER = "session-aaaa1111", "session-bbbb2222"
DROP = ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID", "HC_TERMINAL_ID", "GIT_DIR", "GIT_WORK_TREE")
BODY = ("## 지금 자리\n\n- E1 · 걸음 4 · 계획 거두기\n- E2 · 걸음 2 · 설계 승인 기다림\n\n"
        "## 아직 문서에 없는 것\n\n- 없음\n\n"
        "## 열어 둔 질문\n\n- E2 · 범위를 줄일까 · 2026-11-29 16:00\n\n"
        "## 들고 있는 것\n\n- E3 은 E2 머지를 기다린다\n")


def env(**kv):
    """세션 · 터미널 변수를 지운 환경에 kv 를 얹는다(값이 None 이면 넣지 않는다)."""
    e = {k: v for k, v in os.environ.items() if k not in DROP}
    e.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
    e.update({k: v for k, v in kv.items() if v is not None})
    return e


class NoteRepo(unittest.TestCase):
    """`git init` 한 빈 레포 하나 — 로드맵 파일은 없다(경로만 쓴다)."""
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.w = (self.t / "w").resolve()
        subprocess.run(["git", "init", "-q", str(self.w)], env=env(), check=True)
        self.w = self.w.resolve()
        self.mdir = self.w / ".claude" / "spec-distill" / "conductor" / "rm"
        self.note = self.mdir / N.NOTE_FILE

    def tearDown(self):
        import shutil
        shutil.rmtree(str(self.t), ignore_errors=True)

    def claim(self, session=SID):
        p = subprocess.run([sys.executable, str(LEDGER), "--root", str(self.w), "claim", "--roadmap", RM,
                            "--session", session], env=env(), capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def cli(self, *args, stdin=None, **kv):
        p = subprocess.run([sys.executable, str(NOTE), "--root", str(self.w), *args], input=stdin,
                           env=env(**kv), capture_output=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def write(self, body=BODY, session=SID, **kv):
        kv.setdefault("DEVBREW_SPEC_DISTILL_SESSION_ID", session)
        return self.cli("write", "--roadmap", RM, "--from", "-", stdin=body, **kv)

    def show(self, **kv):
        return self.cli("show", "--roadmap", RM, **kv)


class WriteAndShow(NoteRepo):
    def test_write_then_show_round_trip(self):
        self.claim()
        rc, out, err = self.write()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("[spec-distill] 자리 글을 썼다 — ", out)
        lines = self.note.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "## 머리")
        head = [ln for ln in lines[1:6] if ln]
        self.assertEqual(len(head), 3, lines)
        self.assertRegex(head[0], r"^- 적은 때: \d{4}-\d\d-\d\d \d\d:\d\d [+-]\d{4}$")
        self.assertEqual(head[1], "- 적은 세션: " + SID)
        self.assertEqual(head[2], "- 적은 터미널:")
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        shown = out.splitlines()
        note_line = [ln for ln in shown if ln.startswith("자리 글 — ")]
        self.assertEqual(len(note_line), 1, out)
        self.assertRegex(note_line[0], r"^자리 글 — \d{4}-\d\d-\d\d \d\d:\d\d [+-]\d{4} · 세션 %s — 원천과 견줄 주장이다$"
                         % SID[:8])
        self.assertIn("    ## 지금 자리", shown)
        self.assertIn("    - E1 · 걸음 4 · 계획 거두기", shown)
        self.assertIn("    - E3 은 E2 머지를 기다린다", shown)

    def test_non_holder_cannot_write(self):   # AC15 — 쓰기는 표지를 쥔 세션만
        self.claim(OTHER)
        rc, out, err = self.write(session=SID)
        self.assertEqual(rc, 5, out + err)
        self.assertIn("읽기 전용 — 표지를 쥔 세션: " + OTHER, err)
        self.assertFalse(os.path.lexists(str(self.note)))
        self.assertEqual(self.write(session=OTHER)[0], 0)
        before = self.note.read_bytes()
        self.assertEqual(self.write(BODY.replace("E1 ·", "E9 ·"), session=SID)[0], 5)
        self.assertEqual(self.note.read_bytes(), before)

    def test_write_without_marker_is_refused_and_makes_no_folder(self):
        rc, out, err = self.write()
        self.assertEqual(rc, 5, out + err)
        self.assertFalse((self.w / ".claude").exists())

    def test_missing_or_extra_section_is_refused(self):
        self.claim()
        self.assertEqual(self.write()[0], 0)
        before = self.note.read_bytes()
        drop_last = BODY[:BODY.index("## 들고 있는 것")]
        swapped = BODY.replace("## 열어 둔 질문", "## 임시").replace("## 들고 있는 것", "## 열어 둔 질문").replace(
            "## 임시", "## 들고 있는 것")
        with_head = "## 머리\n\n- 적은 때: 2026-11-29 16:00 +0900\n\n" + BODY
        empty = BODY.replace("## 아직 문서에 없는 것\n\n- 없음\n", "## 아직 문서에 없는 것\n")
        stray = BODY.replace("- 없음\n", "- 없음\n그냥 글\n", 1)
        for name, body in (("빠짐", drop_last), ("차례", swapped), ("머리", with_head), ("빈 절", empty),
                           ("그 밖의 줄", stray)):
            with self.subTest(name):
                rc, out, err = self.write(body)
                self.assertEqual(rc, 2, out + err)
                self.assertIn("[spec-distill] 자리 글을 쓰지 않았다 — ", err)
                self.assertEqual(self.note.read_bytes(), before)

    def test_no_session_writes_nothing(self):
        self.claim()
        rc, out, err = self.cli("write", "--roadmap", RM, "--from", "-", stdin=BODY)
        self.assertEqual(rc, 3, out + err)
        self.assertIn("세션 번호를 얻지 못했다", err)
        self.assertNotIn("세션 id 를 환경 변수에서 찾지 못했다", out + err)
        self.assertFalse(os.path.lexists(str(self.note)))

    def test_write_does_not_follow_a_link(self):
        self.claim()
        outside = self.t / "outside.md"
        outside.write_bytes(b"keep\n")
        os.symlink(str(outside), str(self.note))
        rc, out, err = self.write()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(outside.read_bytes(), b"keep\n")
        self.assertFalse(self.note.is_symlink())
        self.assertTrue(self.note.is_file())
        self.assertTrue(self.note.read_text(encoding="utf-8").startswith("## 머리\n"))


class Show(NoteRepo):
    ELAPSED = "지난 시간 — 기계 상태를 마지막으로 쓴 때부터 "
    DOC = " · 지시서: " + str(SCRIPTS.parent / "references" / "conducting-resume.md")

    def age(self, name, seconds):
        stamp = time.time() - seconds
        os.utime(str(self.mdir / name), (stamp, stamp), follow_symlinks=False)

    def test_show_without_note_still_gives_elapsed(self):   # AC15 「자리 글이 없어도」
        self.claim()
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith(self.ELAPSED), out)
        self.assertEqual(lines[1:], ["자리 글 — 없음"])

    def test_elapsed_counts_only_top_level_files(self):   # Deferred 8183996f — 하위 폴더의 담당자 파일은 세지 않는다
        self.claim()
        report = self.mdir / "files" / "report" / "E1"
        report.mkdir(parents=True)
        (report / "x.md").write_text("담당자 보고\n", encoding="utf-8")
        (self.mdir / ".machine.abc.tmp").write_text("", encoding="utf-8")
        os.symlink(str(report / "x.md"), str(self.mdir / "link.md"))
        self.age("machine.md", 90 * 60)
        self.age("conducting-by", 3 * 3600)
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines()[0], self.ELAPSED + "1시간 30분" + self.DOC)

    def test_show_adds_resume_doc_after_an_hour(self):   # 설계 §7 · AC19
        self.claim()
        for seconds, want in ((7200, "2시간 0분" + self.DOC), (59 * 60, "59분")):
            for name in ("machine.md", "conducting-by"):
                self.age(name, seconds + 5)
            with self.subTest(want):
                self.assertEqual(self.show()[1].splitlines()[0], self.ELAPSED + want)

    def test_show_unknown_elapsed_has_no_doc(self):
        self.assertNotIn("지시서", self.show()[1])

    def test_show_without_machine_dir(self):
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines(), ["지난 시간 — 모름(기계 상태 파일이 없다)", "자리 글 — 없음"])
        self.assertFalse((self.w / ".claude").exists())

    def test_folder_without_countable_files_is_unknown(self):   # 하위 폴더 · 점 파일만 있으면 셀 파일이 없다
        (self.mdir / "files" / "report").mkdir(parents=True)
        (self.mdir / ".machine.abc.tmp").write_text("", encoding="utf-8")
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.splitlines()[0], "지난 시간 — 모름(기계 상태 파일이 없다)")

    def test_show_with_a_bad_roadmap_path_is_3(self):
        rc, out, err = self.cli("show", "--roadmap", "roadmap.md")
        self.assertEqual(rc, 3, out + err)

    def test_broken_note_is_shown(self):
        self.claim()
        self.assertEqual(self.write()[0], 0)
        text = self.note.read_text(encoding="utf-8")
        cut = text[:text.index("## 열어 둔 질문")] + text[text.index("## 들고 있는 것"):]
        self.note.write_text(cut, encoding="utf-8")
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        bad = [ln for ln in out.splitlines() if ln.startswith("자리 글 — ")]
        self.assertEqual(len(bad), 1, out)
        self.assertTrue(bad[0].startswith("자리 글 — 이상: 읽지 못했다 — "), out)
        self.assertNotIn("    ## 지금 자리", out)

    def note_lines(self):
        rc, out, err = self.show()
        self.assertEqual(rc, 0, out + err)
        return out, [ln for ln in out.splitlines() if ln.startswith("자리 글 — ")]

    def test_show_does_not_follow_a_link(self):   # Review Focus 2 — 읽는 쪽도 링크를 따라가지 않는다
        self.claim()
        self.assertEqual(self.write()[0], 0)
        outside = self.t / "outside.md"
        outside.write_bytes(self.note.read_bytes().replace("E1 · 걸음 4".encode("utf-8"), "밖의 글".encode("utf-8")))
        os.unlink(str(self.note))
        os.symlink(str(outside), str(self.note))
        out, lines = self.note_lines()
        self.assertEqual(len(lines), 1, out)
        self.assertTrue(lines[0].startswith("자리 글 — 이상: 읽지 못했다 — "), out)
        self.assertNotIn("밖의 글", out)

    def test_empty_note_is_not_read_as_missing(self):   # 0바이트 파일은 「없음」 이 아니라 「이상」
        self.claim()
        self.note.write_bytes(b"")
        out, lines = self.note_lines()
        self.assertEqual(len(lines), 1, out)
        self.assertTrue(lines[0].startswith("자리 글 — 이상: 읽지 못했다 — "), out)

    def test_future_mtime_is_zero(self):
        self.claim()
        self.age("machine.md", -3600)
        rc, out, err = self.show()
        self.assertEqual(out.splitlines()[0], self.ELAPSED + "0분")

    def test_other_terminal_line(self):   # §3.7
        self.claim()
        other = "자리 글을 적은 터미널과 다른 터미널이다 — "
        self.assertEqual(self.write(HC_TERMINAL_ID="t1a")[0], 0)
        out = self.show(HC_TERMINAL_ID="t2b")[1].splitlines()
        self.assertEqual(out[-1], other + "적은 터미널 t1a · 지금 t2b")
        self.assertFalse([ln for ln in self.show(HC_TERMINAL_ID="t1a")[1].splitlines() if ln.startswith(other)])
        self.assertEqual(self.write()[0], 0)
        self.assertIn("\n- 적은 터미널:\n", self.note.read_text(encoding="utf-8"))
        self.assertFalse([ln for ln in self.show()[1].splitlines() if ln.startswith(other)])
        self.assertEqual(self.show(HC_TERMINAL_ID="t2b")[1].splitlines()[-1], other + "적은 터미널 빈 값 · 지금 t2b")


class Elapsed(unittest.TestCase):
    def test_fmt_elapsed(self):
        self.assertEqual(N.fmt_elapsed(59), "0분")
        self.assertEqual(N.fmt_elapsed(3600 * 2 + 60 * 5), "2시간 5분")
        self.assertEqual(N.fmt_elapsed(86400 * 3 + 3600 * 4), "3일 4시간")
        self.assertEqual(N.fmt_elapsed(-5), "0분")


if __name__ == "__main__":
    unittest.main()
