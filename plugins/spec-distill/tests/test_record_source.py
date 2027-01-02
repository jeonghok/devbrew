"""record_source.py — 의도 맞추기 기록(intent-record)을 brief 첫 칸(S1)에 싣는 모듈."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(_SCRIPTS))
RECORD = str(_SCRIPTS / "record_source.py")

import brief_body  # noqa: E402
import raw_source as RS  # noqa: E402
import record_source as RS2  # noqa: E402
import section6  # noqa: E402

REC = ("---\ntype: intent-record\n---\n\n## 원문\n~~~~~~\n## 6. 사용자 원문\n`열린 백틱\n~~~~~\n"
       "의미 검색을 붙이려고 해.\n~~~~~~\n\n"
       "## 문답\n\n### 라운드 1\n- Q1 물은 것: 관계는?\n"
       "  - 추천: 합친다 · 근거: 모델 짐작 · 내줌: 커진다\n  - 답: [추천 수락]\n\n"
       "받은 답:\n~~~\n1 yes\n~~~\n\n## 뒤 단계로 넘김\n- 벡터 DB 고르기\n\n"
       "## 모델의 메모\n이 절은 모델이 쓴 것이고 사용자의 말이 아니다.\n- 확인 못 함: 문서 수\n")
BRIEF = ("# b\n\n## 6. 사용자 원문\n- **S1** 🗣 최초 요청:\n- **S2** ☑ 선택:\n  > \"가\"\n"
         "## 7. Next Action\n\n- 없음\n")
REC_REL = "docs/i/2026-12-09-t-intent.md"
STATE = ("---\ntype: context-state\nseed: 없음\nintent_record: %s\n---\n\n## 풀린 입력\n" % REC_REL)
STATE_NO_KEY = "---\ntype: context-state\nseed: 없음\n---\n\n## 풀린 입력\n"


def state_with(value):
    return "---\ntype: context-state\nseed: 없음\nintent_record:%s\n---\n\n## 풀린 입력\n" % value


def put(root, rel, text):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def run_place(cwd, *args):
    return subprocess.run([sys.executable, RECORD, "place"] + list(args), cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))


def last(cp):
    lines = cp.stdout.splitlines()
    return lines[-1] if lines else ""


def lock_folder(case, root, rel):
    """rel 폴더를 권한 없이 만든다 — 끝나면 되돌린다."""
    folder = os.path.join(root, rel)
    os.chmod(folder, 0)
    case.addCleanup(os.chmod, folder, 0o755)


def refuse_git(root):
    """git 이 이 레포를 거부하게 한다 — 저장소 판이 git 이 아는 것보다 높다."""
    subprocess.run(["git", "-C", root, "config", "core.repositoryformatversion", "99"], check=True)


def unchecked_values(case, root):
    """확인하지 못하는 기록 값 — 너무 긴 이름, 권한 없는 폴더 안(root 로 도는 자리에서는 권한이 막지 않아 뺀다)."""
    os.makedirs(os.path.join(root, "docs/i"), exist_ok=True)     # 부모가 없으면 긴 이름도 그냥 「없다」 다
    values = ["docs/i/%s.md" % ("a" * 300)]
    if os.geteuid() != 0:
        put(root, "docs/locked/r.md", REC)
        lock_folder(case, root, "docs/locked")
        values.append("docs/locked/r.md")
    return values


class RepoCase(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.root = os.path.realpath(self._td.name)
        subprocess.run(["git", "init", "-q", self.root], check=True)

    def outside_dir(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        return os.path.realpath(td.name)


class Shape(unittest.TestCase):
    def test_item_uses_plain_label_and_indented_fence(self):
        item = RS2.first_cell_item(RS2._strip(REC))          # _strip = record_text 가 파일에 하는 일의 글자판
        lines = item.split("\n")
        self.assertEqual(lines[0], "- **S1** 🗣 최초 요청:")
        self.assertEqual(lines[1], "~~~~~~~")                 # 기록의 가장 긴 물결표 줄(6)보다 하나 길다
        self.assertTrue(all(l.startswith("    ") for l in lines[2:-1]))
        self.assertEqual(lines[-1], "~~~~~~~")
        self.assertEqual(RS.label_kind(lines[0][len("- **S1** "):]), None)

    def test_item_passes_section_and_anchor_grammar(self):
        placed = RS.placed_text(BRIEF, RS2.first_cell_item(RS2._strip(REC)))
        self.assertEqual(section6.ambiguities(placed), [])
        ok, bad = brief_body.anchor_lines(section6.body(placed))
        self.assertEqual(([s for _, s, _ in ok], bad), (["S1", "S2"], []))

    def test_col0_fence_without_indent_is_the_failure_we_avoid(self):   # 「있을 때 잡힌다」 짝
        raw = "- **S1** 🗣 최초 요청:\n~~~~~~~\n" + REC + "~~~~~~~"
        self.assertNotEqual(section6.ambiguities(RS.placed_text(BRIEF, raw)), [])

    def test_anchor_like_line_is_reported_not_rewritten(self):
        self.assertEqual(RS2.problems("## 원문\n~~~\n- S2 는 빼자\n~~~"), [(3, "anchor_in_body")])
        self.assertEqual(RS2.problems(RS2._strip(REC)), [])

    def test_refused_lines_in_indented_fence(self):
        cases = (
            ("- S2 가짜", "anchor_in_body"),
            ("- **S2** 🗣 x:", "anchor_indented"),
            ("**S2**", "anchor_indented"),
            ("\t- **S2** 🗣 x:", "anchor_indented"),
            ("앞 - **S2** 🗣 x:", "anchor_line_separator"),
        )
        for line, why in cases:
            with self.subTest(line=line):
                # 줄 나눔 글자가 든 줄은 그 사유(line_separator)가 앵커 사유 뒤에 함께 나온다
                extra = [(2, "line_separator")] if "\u2028" in line else []
                self.assertEqual(RS2.problems("## 원문\n" + line + "\n끝"), [(2, why)] + extra)

    def test_passing_lines_in_indented_fence(self):
        for line in ("S2: 가짜", "<div>", "&amp;", "`열린 백틱", "## 6. 사용자 원문",
                     "## 7. Next Action", "~" * 40):
            with self.subTest(line=line):
                self.assertEqual(RS2.problems("## 원문\n" + line + "\n끝"), [])

    def test_strip_turns_crlf_to_lf_and_drops_trailing_blank_lines(self):
        self.assertEqual(RS2._strip("가\r\n나\r\n\r\n  \n"), "가\n나")

    def test_crlf_is_read_as_lf(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        p = put(td.name, "docs/i/r.md", REC.replace("\n", "\r\n"))
        self.assertEqual(RS2.record_text(p), RS2._strip(REC))

    def test_note_is_added_once_above_s1(self):
        once = RS2.with_note(BRIEF)
        self.assertIn(RS2.READ_NOTE + "\n- **S1** ", once)
        self.assertEqual(RS2.with_note(once), once)

    def test_note_is_not_added_again_when_a_blank_line_follows_it(self):
        for gap in ("\n", "\n \t\n"):
            with self.subTest(gap=gap):
                spaced = RS2.with_note(BRIEF).replace(RS2.READ_NOTE + "\n", RS2.READ_NOTE + "\n" + gap)
                self.assertEqual(RS2.with_note(spaced), spaced)
        above = BRIEF.replace("- **S1** ", "다른 글\n\n- **S1** ")     # 빈 줄 위가 읽는 법이 아니면 더한다
        self.assertEqual(RS2.with_note(above).count(RS2.READ_NOTE), 1)

    def test_without_s1_the_note_is_refused(self):
        for text in ("# b\n", BRIEF.replace("**S1**", "**S3**")):
            with self.subTest(text=text):
                with self.assertRaises(RS.PlaceRefused) as cm:
                    RS2.with_note(text)
                self.assertEqual(str(cm.exception), RS.E_NO_S1)

    def test_note_from_older_version_is_replaced(self):
        """앞 판이 실은 결과물에 다시 부르면 옛 줄을 지금 글로 바꾼다 — 안내 줄이 둘이 되지 않는다."""
        old = RS2.READ_NOTE.replace("요약 · ", "")
        self.assertNotEqual(old, RS2.READ_NOTE)
        once = RS2.with_note(BRIEF)
        self.assertEqual(RS2.with_note(once.replace(RS2.READ_NOTE, old)), once)
        spaced = once.replace(RS2.READ_NOTE + "\n", RS2.READ_NOTE + "\n\n")     # 사이에 빈 줄이 있어도 같다
        self.assertEqual(RS2.with_note(spaced.replace(RS2.READ_NOTE, old)), spaced)

    def test_note_keeps_grammar(self):
        placed = RS2.with_note(RS.placed_text(BRIEF, RS2.first_cell_item(RS2._strip(REC))))
        self.assertEqual(section6.ambiguities(placed), [])
        ok, bad = brief_body.anchor_lines(section6.body(placed))
        self.assertEqual(([s for _, s, _ in ok], bad), (["S1", "S2"], []))


class IsRecord(RepoCase):
    def test_true_only_for_record_type(self):
        self.assertTrue(RS2.is_record(str(put(self.root, "r.md", REC))))
        self.assertFalse(RS2.is_record(str(put(self.root, "s.md", "---\ntype: intent-seed\n---\n"))))
        self.assertFalse(RS2.is_record(os.path.join(self.root, "none.md")))


class Recorded(RepoCase):
    def test_none_when_key_missing_or_none(self):
        for text in (STATE_NO_KEY, state_with(""), state_with(" 없음")):
            with self.subTest(text=text):
                st = put(self.root, "docs/i/b.state.md", text)
                self.assertIsNone(RS2.recorded(st))

    def test_path_when_regular_record(self):
        put(self.root, REC_REL, REC)
        st = put(self.root, "docs/i/b.state.md", STATE)
        self.assertEqual(RS2.recorded(st), Path(self.root) / REC_REL)

    def test_refuses_link_outside_missing_wrong_type(self):
        st = Path(self.root) / "docs/i/b.state.md"
        real = put(self.root, "docs/real.md", REC)
        os.makedirs(os.path.join(self.root, "docs/i"), exist_ok=True)
        os.symlink(str(real), os.path.join(self.root, "docs/i/link.md"))
        os.symlink(os.path.join(self.root, "docs"), os.path.join(self.root, "via"))
        outside = put(self.outside_dir(), "o.md", REC)
        put(self.root, "docs/i/seed.md", "---\ntype: intent-seed\n---\n")
        for value, why in (("docs/i/link.md", RS2.R_UNSAFE % ("docs/i/link.md", "링크를 거친다 (docs/i/link.md)")),
                           ("via/real.md", RS2.R_UNSAFE % ("via/real.md", "링크를 거친다 (via)")),
                           (str(outside), RS2.R_UNSAFE % (outside, "작업 트리 밖이다")),
                           ("../o.md", RS2.R_UNSAFE % ("../o.md", "'..' 성분이 있다")),
                           ("docs/i/none.md", RS2.R_MISSING % "docs/i/none.md"),
                           ("docs/i/seed.md", RS2.R_NOT_RECORD % "docs/i/seed.md")):
            with self.subTest(value=value):
                st.write_text(state_with(" " + value), encoding="utf-8")
                with self.assertRaises(RS2.RecordRefused) as cm:
                    RS2.recorded(st)
                self.assertEqual(str(cm.exception), why)

    def test_unreadable_record_is_reported_as_unreadable_not_wrong_type(self):
        st = put(self.root, "docs/i/b.state.md", STATE)
        p = Path(self.root) / REC_REL
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"---\ntype: intent-record\n---\n\n\xff\xfe\n")   # 머리는 기록인데 UTF-8 이 아니다
        with self.assertRaises(RS2.RecordRefused) as cm:
            RS2.recorded(st)
        self.assertIn("읽지 못했다", str(cm.exception))
        self.assertNotIn("type", str(cm.exception))

    def test_path_that_cannot_be_checked_is_not_called_missing(self):
        st = put(self.root, "docs/i/b.state.md", STATE)
        for value in unchecked_values(self, self.root):
            with self.subTest(value=value[-20:]):
                st.write_text(state_with(" " + value), encoding="utf-8")
                with self.assertRaises(RS2.RecordRefused) as cm:
                    RS2.recorded(st)
                self.assertIn("기록 파일을 확인하지 못했다 — %s: " % value, str(cm.exception))
                self.assertNotIn("없다", str(cm.exception))
        # 양의 짝 — 파일 아래의 이름(ENOTDIR)은 그대로 「없다」 다
        put(self.root, "docs/i/seed.md", "x\n")
        st.write_text(state_with(" docs/i/seed.md/x.md"), encoding="utf-8")
        with self.assertRaises(RS2.RecordRefused) as cm:
            RS2.recorded(st)
        self.assertIn("가리키는 기록 파일이 없다", str(cm.exception))

    def _why(self, st):
        with self.assertRaises(RS2.RecordRefused) as cm:
            RS2.recorded(st)
        return str(cm.exception)

    def test_missing_when_git_refuses_is_not_called_missing(self):
        """git 이 거부하면 상태 파일의 폴더가 기준이 된다 — 레포 루트 기준 값을 거기서 못 찾아도 「없다」 · 「밖이다」 가 아니다."""
        record = put(self.root, REC_REL, REC)
        st = put(self.root, "docs/j/b.state.md", STATE)                 # 다른 폴더 — 절대 경로 값도 그 폴더의 밖이다
        for value in (REC_REL, str(record)):
            st.write_text(state_with(" " + value), encoding="utf-8")
            self.assertEqual(RS2.recorded(st), record)                  # 전제 — git 이 되면 찾는다
        refuse_git(self.root)
        for value in (REC_REL, str(record)):
            with self.subTest(value=value):
                st.write_text(state_with(" " + value), encoding="utf-8")
                why = self._why(st)
                self.assertTrue(why.startswith("작업 트리를 확인하지 못했다 — "), why)
                self.assertIn("Expected git repo version", why)
                self.assertIn(value, why)
                self.assertNotIn("\n", why)
                self.assertNotIn("없다", why)
                self.assertNotIn("밖이", why)
                self.assertNotIn("기준으로만 찾았다", why)              # 폴더 밖의 절대 경로는 찾아보지 않는다

    def test_what_is_found_when_git_refuses_is_judged_as_before(self):
        """찾은 것은 git 이 거부해도 그대로 판정한다 — 기록이면 그 경로, 아니면 그것을 거절하는 사유다."""
        refuse_git(self.root)
        record = put(self.root, "r.md", REC)
        put(self.root, "seed.md", "---\ntype: intent-seed\n---\n")
        os.symlink(str(record), os.path.join(self.root, "link.md"))
        st = Path(self.root) / "b.state.md"
        for value in ("r.md", str(record)):
            with self.subTest(value=value):
                st.write_text(state_with(" " + value), encoding="utf-8")
                self.assertEqual(RS2.recorded(st), record)
        for value, want in (("seed.md", "type 이 intent-record 가 아니다"), ("link.md", "링크를 거친다 (link.md)"),
                            ("../r.md", "'..' 성분이 있다")):
            with self.subTest(value=value):
                st.write_text(state_with(" " + value), encoding="utf-8")
                why = self._why(st)
                self.assertIn(want, why)
                self.assertNotIn("확인하지 못했다", why)

    def test_unchecked_path_when_git_refuses_keeps_its_own_reason(self):
        refuse_git(self.root)
        st = put(self.root, "b.state.md", STATE)
        for value in unchecked_values(self, self.root):
            with self.subTest(value=value[-20:]):
                st.write_text(state_with(" " + value), encoding="utf-8")
                self.assertIn("기록 파일을 확인하지 못했다 — %s: " % value, self._why(st))

    def test_outside_git_missing_is_missing(self):
        """짝 — git 이 저장소가 아니라고 답한 폴더에서는 상태 파일 폴더가 기준이라 「없다」 가 맞다."""
        top = self.outside_dir()
        st = put(top, "b.state.md", state_with(" r.md"))
        self.assertEqual(self._why(st), "상태 파일이 가리키는 기록 파일이 없다 — r.md")
        record = put(top, "r.md", REC)
        self.assertEqual(RS2.recorded(st), record)

    def test_linked_state_folder_shows_no_outside_path(self):
        bad = self.outside_dir()
        put(bad, "wt/.git", "깨진 연결\n")
        put(bad, "wt/b.state.md", STATE)
        said = subprocess.run(["git", "rev-parse"], cwd=os.path.join(bad, "wt"), capture_output=True, text=True,
                              env=dict(os.environ, LC_ALL="C")).stderr
        self.assertIn(bad, said, "전제: git 의 말에 링크 너머의 경로가 들어 있다")
        os.symlink(os.path.join(bad, "wt"), os.path.join(self.root, "lnk"))
        why = self._why(Path(self.root) / "lnk/b.state.md")
        self.assertIn("작업 트리를 확인하지 못했다 — 그 파일의 폴더가 링크를 거친다", why)
        self.assertNotIn(bad, why)
        self.assertIn(bad, self._why(Path(bad) / "wt/b.state.md"))      # 짝 — 링크가 아니면 git 의 말을 그대로 싣는다


class PlaceCli(RepoCase):
    def lay(self, state=STATE, record=REC):
        brief = put(self.root, "docs/i/b.md", BRIEF)
        put(self.root, "docs/i/b.state.md", state)
        if record is not None:
            put(self.root, REC_REL, record)
        return brief

    def test_places_and_is_idempotent(self):
        brief = self.lay()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: PLACED docs/i/b.md"))
        after_first, was = brief.read_bytes(), os.stat(brief)
        self.assertIn(RS2.first_cell_item(RS2._strip(REC)), brief.read_text(encoding="utf-8"))
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: PLACED docs/i/b.md"))
        self.assertEqual(brief.read_bytes(), after_first)     # 두 번째 호출은 바이트를 바꾸지 않는다
        now = os.stat(brief)
        self.assertEqual((now.st_ino, now.st_mtime_ns), (was.st_ino, was.st_mtime_ns))     # 같은 글로 다시 쓰지도 않는다
        self.assertEqual(brief.read_text(encoding="utf-8").count(RS2.READ_NOTE), 1)

    def test_changed_record_replaces_the_first_cell(self):
        brief = self.lay()
        self.assertEqual(run_place(self.root, "--interview", "docs/i/b.md").returncode, 0)
        old, new = "의미 검색을 붙이려고 해.", "검색을 빠르게 하려고 해."
        self.assertIn(old, brief.read_text(encoding="utf-8"))
        changed = REC.replace(old, new)
        put(self.root, REC_REL, changed)
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: PLACED docs/i/b.md"))
        text = brief.read_text(encoding="utf-8")
        self.assertIn(RS2.first_cell_item(RS2._strip(changed)), text)
        self.assertNotIn(old, text)
        self.assertEqual(text.count(RS2.READ_NOTE), 1)

    def test_placed_line_survives_non_utf8_locale(self):
        """한글이 든 절대경로 — 쓴 뒤에 판결 줄을 내다가 실패하면 부른 쪽은 싣지 못한 것으로 읽는다."""
        self.root = os.path.join(self.root, "한글 레포")
        subprocess.run(["git", "init", "-q", self.root], check=True)
        brief = self.lay()
        env = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
        env.update(LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0", PYTHONDONTWRITEBYTECODE="1")
        enc = subprocess.run([sys.executable, "-c", "import sys; print(sys.stdout.encoding)"], env=env,
                             capture_output=True, text=True, encoding="ascii").stdout.strip().lower()
        self.assertNotIn("utf", enc)
        cp = subprocess.run([sys.executable, RECORD, "place", "--interview", str(brief)], cwd=self.root,
                            capture_output=True, env=env)
        self.assertEqual((cp.returncode, cp.stdout.decode("utf-8")), (0, "record-source: PLACED %s\n" % brief), cp.stderr)
        self.assertIn(RS2.READ_NOTE, brief.read_text(encoding="utf-8"))

    def test_accepts_state_path(self):
        brief = self.lay()
        cp = run_place(self.root, "--interview", "docs/i/b.state.md")
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: PLACED docs/i/b.md"))
        self.assertIn(RS2.READ_NOTE, brief.read_text(encoding="utf-8"))

    def test_none_without_key(self):
        brief = self.lay(state=STATE_NO_KEY, record=None)
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: NONE"))
        self.assertEqual(brief.read_bytes(), before)

    def test_line_separator_record_is_not_placed(self):
        brief = self.lay(record=rec_with("가 나\r다"))
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, last(cp)), (4, "record-source: UNLOADABLE 1줄 — 첫 줄 기록 6째 줄(line_separator)"))
        self.assertEqual(brief.read_bytes(), before)

    def test_unloadable_stops_without_writing(self):
        rec = "---\ntype: intent-record\n---\n\n## 원문\n- S2 는 빼자\n"
        brief = self.lay(record=rec)
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual(cp.returncode, 4)
        self.assertTrue(last(cp).startswith("record-source: UNLOADABLE 1줄 — 첫 줄 기록 "), last(cp))
        self.assertEqual(last(cp), "record-source: UNLOADABLE 1줄 — 첫 줄 기록 6째 줄(anchor_in_body)")
        self.assertEqual(brief.read_bytes(), before)
        # 판결 줄 앞에 검사 명령과 같은 걸린 줄 줄 — 줄 번호 · 풀이 글 · 그 줄의 글자
        self.assertEqual(cp.stdout.splitlines()[:-1], ["기록 6째 줄 — %s(anchor_in_body): - S2 는 빼자" % ANCHOR_IN_BODY])

    def test_refused_record_is_rc2(self):
        brief = self.lay(record=None)
        real = put(self.root, "docs/real.md", REC)
        os.symlink(str(real), os.path.join(self.root, REC_REL))
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("[record_source] ", cp.stderr)
        self.assertEqual(brief.read_bytes(), before)

    def test_git_refusal_is_rc2_and_says_so(self):
        brief = self.lay()
        refuse_git(self.root)
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
        self.assertTrue(cp.stderr.startswith("[record_source] 작업 트리를 확인하지 못했다 — "), cp.stderr)
        self.assertEqual(len(cp.stderr.splitlines()), 1, cp.stderr)
        self.assertEqual(brief.read_bytes(), before)

    def test_linked_brief_is_rc2(self):
        real = put(self.root, "docs/real-brief.md", BRIEF)
        put(self.root, "docs/i/b.state.md", STATE)
        put(self.root, REC_REL, REC)
        os.symlink(str(real), os.path.join(self.root, "docs/i/b.md"))
        before = real.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("[record_source] ", cp.stderr)
        self.assertEqual(real.read_bytes(), before)

    def test_brief_without_s1_anchor_is_rc2_refusal(self):
        # PlaceRefused(결과물에 S1 앵커가 없다)는 의도한 거절이라 main 이 거절 줄로 낸다 — traceback 없음 · 결과물 그대로
        brief = put(self.root, "docs/i/b.md", "# b\n\n## 6. 사용자 원문\n- **S2** ☑ 선택:\n  > \"가\"\n## 7. Next Action\n\n- 없음\n")
        put(self.root, "docs/i/b.state.md", STATE)
        put(self.root, REC_REL, REC)
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertIn("[record_source] ", cp.stderr)
        self.assertNotIn("Traceback", cp.stderr)
        self.assertEqual(brief.read_bytes(), before)

    def test_audit_path_argument_is_rc2_refusal(self):
        put(self.root, "docs/i/b.audit.md", "x\n")
        cp = run_place(self.root, "--interview", "docs/i/b.audit.md")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("[record_source] --interview 는", cp.stderr)
        self.assertNotIn("Traceback", cp.stderr)

    def test_missing_interview_file_is_rc2_without_traceback(self):
        cp = run_place(self.root, "--interview", "docs/i/none.md")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("[record_source] ", cp.stderr)
        self.assertNotIn("Traceback", cp.stderr)

    def test_interview_or_state_path_that_cannot_be_checked_is_one_line(self):
        # 248자 이름은 brief 는 있고 `.state.md` 로 바꾼 상태 파일 자리만 너무 길다
        fits = "docs/i/%s.md" % ("a" * 248)
        put(self.root, fits, BRIEF)
        args = ["docs/i/%s.md" % ("a" * 300), fits]
        if os.geteuid() != 0:
            put(self.root, "docs/locked/b.md", BRIEF)
            lock_folder(self, self.root, "docs/locked")
            args.append("docs/locked/b.md")
        for arg in args:
            with self.subTest(arg=arg[-20:]):
                cp = run_place(self.root, "--interview", arg)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                self.assertEqual(len(cp.stderr.splitlines()), 1, cp.stderr)
                self.assertTrue(cp.stderr.startswith("[record_source] "), cp.stderr)
                self.assertNotIn("없다", cp.stderr)
        put(self.root, "docs/i/b.md", BRIEF)      # 양의 짝 — 없는 상태 파일은 그대로 「없다」 다
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertIn("[record_source] 상태 파일이 없다 — ", cp.stderr)

    def test_non_utf8_record_is_rc2_without_traceback(self):
        brief = self.lay(record=None)
        p = Path(self.root) / REC_REL
        p.write_bytes(b"---\ntype: intent-record\n---\n\n\xff\xfe\n")
        before = brief.read_bytes()
        cp = run_place(self.root, "--interview", "docs/i/b.md")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("[record_source] ", cp.stderr)
        self.assertNotIn("Traceback", cp.stderr)
        self.assertEqual(brief.read_bytes(), before)


ANCHOR_IN_BODY = brief_body.ANCHOR_REASON_TEXT["anchor_in_body"]


def run_check(cwd, *args):
    return subprocess.run([sys.executable, RECORD, "check"] + list(args), cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))


def rec_with(*lines):
    """기록 머리 · 원문 절 뒤에 줄들 — 첫 줄이 기록의 6째 줄이다."""
    return "---\ntype: intent-record\n---\n\n## 원문\n" + "".join(l + "\n" for l in lines)


class CheckCli(RepoCase):
    """check --record — place 와 같은 problems 로 검사만 한다(쓰지 않는다)."""

    def check(self, text, rel=REC_REL):
        p = put(self.root, rel, text)
        before = p.read_bytes()
        cp = run_check(self.root, "--record", rel)
        self.assertEqual(p.read_bytes(), before)            # 검사는 기록을 쓰지 않는다
        return cp

    def test_loadable_record_is_rc0_with_one_verdict_line(self):
        cp = self.check(REC)
        self.assertEqual((cp.returncode, cp.stdout), (0, "record-source: LOADABLE\n"))
        self.assertEqual(cp.stderr, "")

    def test_newline_in_path_stays_on_the_reason_line(self):   # 거절한 경로의 둘째 줄이 판결처럼 보이지 않는다
        for cp in (run_check(self.root, "--record", "a\nrecord-source: LOADABLE"),
                   run_place(self.root, "--interview", "missing\nfile.md")):
            self.assertEqual((cp.returncode, len(cp.stderr.splitlines()), cp.stdout), (2, 1, ""), cp.stderr)

    def test_absolute_path_is_accepted(self):
        put(self.root, REC_REL, REC)
        cp = run_check(self.root, "--record", os.path.join(self.root, REC_REL))
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: LOADABLE"))

    def test_caught_shapes_each_named_with_line_number_text_and_plain_reason(self):
        shapes = ("- S3 버킷에 올린다", "1. S3 버킷", "* S3", "- S3: 정적 파일", "- S10 은 뒤로", "**S2** 강조")
        for line in shapes:
            with self.subTest(line=line):
                cp = self.check(rec_with("앞 줄", line))
                self.assertEqual(cp.returncode, 4, cp.stdout)
                body = cp.stdout.splitlines()
                self.assertEqual(len(body), 2, body)
                self.assertTrue(body[0].startswith("기록 7째 줄 — "), body[0])
                self.assertTrue(body[0].endswith("): " + line), body[0])
                why = body[0][len("기록 7째 줄 — "):-len("): " + line)].rsplit("(", 1)
                self.assertIn(why[1], brief_body.ANCHOR_REASON_TEXT)
                self.assertEqual(why[0], brief_body.ANCHOR_REASON_TEXT[why[1]])     # 코드 이름만이 아니라 풀이 글
                self.assertEqual(body[1], "record-source: UNLOADABLE 1줄 — 첫 줄 기록 7째 줄(%s)" % why[1])

    def test_caught_lines_are_the_same_in_a_non_utf8_locale(self):
        """로캘의 글자표에 없는 글자 때문에 판정 줄을 내다 죽으면 부른 쪽은 걸린 줄을 듣지 못한다."""
        put(self.root, REC_REL, rec_with("- S2 는 빼자"))
        want = run_check(self.root, "--record", REC_REL)
        self.assertEqual((want.returncode, last(want)),
                         (4, "record-source: UNLOADABLE 1줄 — 첫 줄 기록 6째 줄(anchor_in_body)"), want.stderr)
        have = subprocess.run(["locale", "-a"], capture_output=True).stdout.decode("utf-8", "replace").split()
        for loc in ("en_US.ISO8859-1", "ko_KR.eucKR"):
            with self.subTest(loc):
                if loc not in have:
                    self.skipTest("%s — locale -a 에 없다" % loc)
                env = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
                env.update(LC_ALL=loc, PYTHONUTF8="0", PYTHONDONTWRITEBYTECODE="1")
                cp = subprocess.run([sys.executable, RECORD, "check", "--record", REC_REL], cwd=self.root,
                                    capture_output=True, env=env)
                self.assertEqual((cp.returncode, cp.stdout), (4, want.stdout.encode("utf-8")), cp.stderr)

    def test_handoff_list_line_is_caught(self):
        cp = self.check(rec_with("찾기", "", "## 뒤 단계로 넘김", "- S3 · R2 가운데 저장소 고르기"))
        self.assertEqual(cp.returncode, 4)
        self.assertEqual(cp.stdout.splitlines()[0],
                         "기록 9째 줄 — %s(anchor_in_body): - S3 · R2 가운데 저장소 고르기" % ANCHOR_IN_BODY)

    def test_neighbour_shapes_are_not_caught(self):
        cp = self.check(rec_with("- AWS S3 에 올린다", "문장 가운데 S3 는 괜찮다", "1. 버킷은 S3", "- 저장소 고르기 — S3 · R2 가운데"))
        self.assertEqual((cp.returncode, cp.stdout), (0, "record-source: LOADABLE\n"))

    def test_several_lines_one_line_each_then_verdict(self):
        cp = self.check(rec_with("- S3 하나", "괜찮은 줄", "- S4 둘", "**S5** 셋"))
        self.assertEqual(cp.returncode, 4)
        lines = cp.stdout.splitlines()
        self.assertEqual([l.split(" — ")[0] for l in lines[:-1]], ["기록 6째 줄", "기록 8째 줄", "기록 9째 줄"])
        self.assertEqual(lines[-1].split(" — ")[0], "record-source: UNLOADABLE 3줄")
        # 판결 줄의 꼬리는 걸린 줄 가운데 첫 줄이다(마지막 줄이 아니다)
        self.assertEqual(lines[-1], "record-source: UNLOADABLE 3줄 — 첫 줄 기록 6째 줄(anchor_in_body)")

    def test_line_break_characters_are_caught_as_line_separator(self):
        # 축은 글자 종류 — seed_review_log.separator_lines 가 잡는 것 전부. 보이는 줄에는 그 글자를 드러낸다.
        for ch, shown in (("\r", "\\u000d"), ("\u2028", "\\u2028"), ("\u2029", "\\u2029"), ("\x85", "\\u0085"),
                          ("\x0b", "\\u000b"), ("\x0c", "\\u000c"), ("\x1c", "\\u001c"), ("\x1d", "\\u001d"),
                          ("\x1e", "\\u001e")):
            with self.subTest(ch=repr(ch)):
                cp = self.check(rec_with("앞 줄", "가 나" + ch + "다"))
                self.assertEqual(cp.returncode, 4, cp.stdout)
                lines = cp.stdout.splitlines()
                self.assertEqual(lines, ["기록 7째 줄 — %s(line_separator): 가 나%s다" % (RS2.reason_text("line_separator"), shown),
                                         "record-source: UNLOADABLE 1줄 — 첫 줄 기록 7째 줄(line_separator)"])
                self.assertNotEqual(RS2.reason_text("line_separator"), "line_separator")     # 코드 이름만이 아니라 풀이 글

    def test_two_reasons_on_one_line_count_as_one_line(self):
        cp = self.check(rec_with("앞\u2028- **S2** 🗣 x:"))
        self.assertEqual(cp.returncode, 4, cp.stdout)
        lines = cp.stdout.splitlines()
        self.assertEqual(len(lines), 2, lines)                       # 걸린 줄 한 줄에 사유 둘이 ` · ` 로 이어진다
        self.assertIn("(anchor_line_separator) · ", lines[0])
        self.assertIn("(line_separator): ", lines[0])
        self.assertEqual(lines[1], "record-source: UNLOADABLE 1줄 — 첫 줄 기록 6째 줄(anchor_line_separator)")

    def test_crlf_line_ends_are_not_caught(self):
        cp = self.check(rec_with("가 나 다", "라 마").replace("\n", "\r\n"))
        self.assertEqual((cp.returncode, cp.stdout), (0, "record-source: LOADABLE\n"))

    def test_anchor_token_anywhere_in_line_is_caught(self):
        for line in ("앞 **S2** 뒤", "앞 __S3__ 뒤"):
            with self.subTest(line=line):
                cp = self.check(rec_with(line))
                self.assertEqual(cp.returncode, 4, cp.stdout)
                self.assertTrue(cp.stdout.splitlines()[0].startswith("기록 6째 줄 — "), cp.stdout)

    def test_invisible_characters_are_shown_escaped(self):
        cp = self.check(rec_with("- S5 nbsp"))
        self.assertEqual(cp.returncode, 4)
        self.assertTrue(cp.stdout.splitlines()[0].endswith(": - S5\\u00a0nbsp"), cp.stdout)

    def test_unreadable_record_is_rc2_not_loadable(self):
        p = Path(self.root) / REC_REL
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"---\ntype: intent-record\n---\n\n\xff\xfe\n")
        cp = run_check(self.root, "--record", REC_REL)
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertIn("[record_source] ", cp.stderr)
        self.assertIn("읽지 못했다", cp.stderr)
        self.assertNotIn("Traceback", cp.stderr)

    def test_body_read_failure_after_head_check_is_rc2_not_loadable(self):
        # 머리 확인은 지났는데 본문을 읽다 실패하는 갈래(파일이 그 사이 바뀜 등) — 걸리는 줄 없음으로 내지 않는다
        put(self.root, REC_REL, REC)
        import contextlib
        import io
        from unittest import mock
        out, err = io.StringIO(), io.StringIO()
        cwd = os.getcwd()
        os.chdir(self.root)
        self.addCleanup(os.chdir, cwd)
        with mock.patch.object(RS2, "record_text", side_effect=UnicodeDecodeError("utf-8", b"\xff", 0, 1, "x")), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = RS2.main(["check", "--record", REC_REL])
        self.assertEqual((rc, out.getvalue()), (2, ""))
        self.assertIn("읽지 못했다", err.getvalue())

    def test_path_that_cannot_be_checked_is_not_called_missing(self):
        for value in unchecked_values(self, self.root):
            with self.subTest(value=value[-20:]):
                cp = run_check(self.root, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                self.assertTrue(cp.stderr.startswith("[record_source] 기록 파일을 확인하지 못했다 — "), cp.stderr)
                self.assertNotIn("없다", cp.stderr)

    def test_directory_at_record_path_is_not_called_missing(self):
        (Path(self.root) / "docs/i/dir-intent.md").mkdir(parents=True)
        cp = run_check(self.root, "--record", "docs/i/dir-intent.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertIn("일반 파일이 아니다", cp.stderr)
        self.assertNotIn("없다", cp.stderr)

    def test_unexpected_error_is_not_shown_as_refusal(self):
        # 의도한 거절(RecordRefused · PlaceRefused)이 아닌 ValueError 는 잡지 않는다 — 결함이 입력 판정처럼 보이지 않게
        put(self.root, REC_REL, REC)
        from unittest import mock
        cwd = os.getcwd()
        os.chdir(self.root)
        self.addCleanup(os.chdir, cwd)
        with mock.patch.object(RS2, "problems", side_effect=ValueError("결함")):
            with self.assertRaises(ValueError):
                RS2.main(["check", "--record", REC_REL])

    def test_refusals_are_rc2_without_verdict(self):
        put(self.root, "docs/i/not.md", "---\ntype: context-state\n---\n")
        real = put(self.root, "docs/real.md", REC)
        os.symlink(str(real), os.path.join(self.root, "docs/i/link-intent.md"))
        out = put(self.outside_dir(), "o-intent.md", REC)
        for arg, word in (("docs/i/not.md", "type"), ("docs/i/none.md", "없다"),
                          ("docs/i/link-intent.md", ": 링크를 거친다 (docs/i/link-intent.md)\n"), ("../o.md", ": '..' 성분이 있다\n"),
                          (str(out), ": 작업 트리 밖이다\n")):
            with self.subTest(arg=arg):
                cp = run_check(self.root, "--record", arg)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""))
                self.assertIn("[record_source] ", cp.stderr)
                self.assertIn(word, cp.stderr)

    def test_missing_argument_is_rc2(self):
        cp = run_check(self.root)
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))

    def test_wrong_arguments_are_one_reason_line(self):
        for args in ([], ["nope"], ["check"], ["place"], ["check", "--record", "a", "--nope"]):
            with self.subTest(args=args):
                cp = subprocess.run([sys.executable, RECORD] + args, cwd=self.root, capture_output=True, text=True, encoding="utf-8")
                self.assertEqual((cp.returncode, cp.stdout), (2, ""))
                self.assertTrue(cp.stderr.startswith("[record_source] "), cp.stderr)
                self.assertEqual(len(cp.stderr.splitlines()), 1, cp.stderr)
        for args in (["--help"], ["check", "--help"]):
            cp = subprocess.run([sys.executable, RECORD] + args, cwd=self.root, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((cp.returncode, cp.stderr), (0, ""))
            self.assertIn("record_source.py", cp.stdout)


INTERVIEW_STATE = str(_SCRIPTS / "interview_state.py")
NG_REC = "docs/superpowers/intent/2026-12-19-ng-intent.md"


class NonGitCheckCli(unittest.TestCase):
    """git 이 아닌 폴더 — 진입이 낸 `record=` 값(의도 폴더 기준 파일 이름)으로 check 가 같은 기록을 찾는다(결정 기록 B13)."""

    def setUp(self):
        td = tempfile.TemporaryDirectory()        # 시스템 임시 자리 — 레포 안이면 git 폴더가 된다
        self.addCleanup(td.cleanup)
        self.top = os.path.realpath(td.name)
        probe = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=self.top,
                               capture_output=True, text=True)
        self.assertNotEqual(probe.returncode, 0, "전제: 임시 폴더가 git 이 아니어야 한다 — %s" % probe.stdout)

    def entry_value(self):
        cp = subprocess.run([sys.executable, INTERVIEW_STATE, "entry", "--arg", NG_REC, "--cwd", self.top],
                            cwd=self.top, capture_output=True, text=True, encoding="utf-8",
                            env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        verdict = last(cp)
        self.assertTrue(verdict.startswith("context-state: NEW-RECORD ng-brief record="), verdict)
        return verdict.split("record=", 1)[1]

    def test_entry_record_value_is_loadable(self):
        put(self.top, NG_REC, REC)
        value = self.entry_value()
        self.assertEqual(value, "2026-12-19-ng-intent.md")      # 진입은 의도 폴더 기준 값(파일 이름)을 낸다
        cp = run_check(self.top, "--record", value)
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: LOADABLE"), cp.stderr)

    def place_rc(self, value):
        """같은 값을 `intent_record:` 에 적었을 때 끝맺음의 종료 코드."""
        put(self.top, "docs/superpowers/intent/b.md", BRIEF)
        put(self.top, "docs/superpowers/intent/b.state.md", state_with(" " + value))
        return run_place(self.top, "--interview", "docs/superpowers/intent/b.md").returncode

    def test_cwd_relative_path_is_refused_with_the_value_to_write(self):
        """작업 폴더 기준 값은 끝맺음이 찾지 못한다 — 처음에 적을 값을 알리고 거절한다. 그 값과 절대 경로는 둘 다 받는다."""
        record = put(self.top, NG_REC, REC)
        cp = run_check(self.top, "--record", NG_REC)
        self.assertEqual((cp.returncode, cp.stdout, self.place_rc(NG_REC)), (2, "", 2), cp.stderr)
        said = cp.stderr.rstrip("\n").rsplit(" ", 1)[1].rstrip(")")
        self.assertEqual(said, os.path.basename(NG_REC), cp.stderr)
        for value in (said, str(record)):
            cp = run_check(self.top, "--record", value)
            self.assertEqual((cp.returncode, last(cp), self.place_rc(value)), (0, "record-source: LOADABLE", 0), cp.stderr)

    def test_refused_git_answers_as_the_end_would(self):
        """git 이 거부한 레포 — 끝맺음이 찾지 못할 값은 작업 트리를 확인하지 못했다는 것과 git 의 말로 거절한다."""
        subprocess.run(["git", "init", "-q", self.top], check=True)
        record = put(self.top, NG_REC, REC)
        out = put(self.top, "notes/n-intent.md", REC)
        refuse_git(self.top)
        for value in (NG_REC, "notes/n-intent.md", str(out)):
            with self.subTest(value=value):
                cp = run_check(self.top, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout, self.place_rc(value)), (2, "", 2), cp.stderr)
                self.assertIn("작업 트리를 확인하지 못했다 — ", cp.stderr)
                self.assertIn("Expected git repo version", cp.stderr)
        for value in (os.path.basename(NG_REC), str(record)):
            with self.subTest(value=value):
                cp = run_check(self.top, "--record", value)
                self.assertEqual((cp.returncode, last(cp), self.place_rc(value)), (0, "record-source: LOADABLE", 0), cp.stderr)

    def test_missing_everywhere_is_rc2_with_value(self):
        put(self.top, NG_REC, REC)
        cp = run_check(self.top, "--record", "2026-12-19-none-intent.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertIn("[record_source] 기록 파일이 없다", cp.stderr)
        self.assertIn("2026-12-19-none-intent.md", cp.stderr)
        self.assertIn("의도 폴더", cp.stderr)          # 어디서 찾았는지를 싣는다
        self.assertIn("git 이 아닌 폴더", cp.stderr)   # 저장소가 아니라는 답일 때의 글

    def test_missing_when_git_refuses_is_not_called_non_git(self):
        """git 이 거부한 레포의 하위 폴더 — 레포 루트 기준 값을 찾지 못해도 git 이 아니라거나 밖이라고 단정하지 않는다."""
        subprocess.run(["git", "init", "-q", self.top], check=True)
        record = put(self.top, NG_REC, REC)
        sub = os.path.join(self.top, "sub")
        os.mkdir(sub)
        for value in (NG_REC, str(record)):
            self.assertEqual(run_check(sub, "--record", value).returncode, 0)       # 전제 — git 이 되면 찾는다
        refuse_git(self.top)
        for value in (NG_REC, str(record)):
            with self.subTest(value=value):
                cp = run_check(sub, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                self.assertIn("작업 트리를 확인하지 못했다 — ", cp.stderr)
                self.assertIn("Expected git repo version", cp.stderr)
                self.assertIn(value, cp.stderr)
                self.assertNotIn("git 이 아닌 폴더", cp.stderr)
                self.assertNotIn("기록 파일이 없다", cp.stderr)
                self.assertNotIn("작업 트리 밖", cp.stderr)
        cp = run_check(self.top, "--record", str(record))
        self.assertEqual((cp.returncode, last(cp)), (0, "record-source: LOADABLE"), cp.stderr)   # 짝 — 찾는 자리는 그대로다

    def test_outside_path_is_called_outside_when_not_a_repo(self):
        """짝 — 저장소가 아니라는 답이면 작업 폴더가 루트라 「작업 트리 밖이다」 가 맞다."""
        record = str(put(self.outside(), "r-intent.md", REC))
        cp = run_check(self.top, "--record", record)
        self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
        self.assertTrue(cp.stderr.rstrip("\n").endswith("%s: 작업 트리 밖이다" % record), cp.stderr)

    def test_dotdot_and_link_keep_their_own_reason(self):
        """`..` 과 링크는 git 과 상관없이 확인한 사실이다 — git 이 거부해도 저장소가 아닌 폴더에서와 같은 까닭을 낸다."""
        far = self.outside()
        os.symlink(str(put(far, "r-intent.md", REC)), os.path.join(self.top, "l-intent.md"))
        os.symlink(far, os.path.join(self.top, "lnk"))
        os.makedirs(os.path.join(self.top, "sub"))
        put(self.top, "x-intent.md", REC)
        for refused in (False, True):
            if refused:
                subprocess.run(["git", "init", "-q", self.top], check=True)
                refuse_git(self.top)
            for cwd, value, why in ((self.top, "l-intent.md", "링크를 거친다 (l-intent.md)"),
                                    (self.top, os.path.join(self.top, "l-intent.md"), "링크를 거친다 (l-intent.md)"),
                                    (self.top, "lnk/none-intent.md", "링크를 거친다 (lnk)"),
                                    (os.path.join(self.top, "sub"), "../x-intent.md", "'..' 성분이 있다"),
                                    (self.top, "../none-intent.md", "'..' 성분이 있다")):
                with self.subTest(refused=refused, value=value):
                    cp = run_check(cwd, "--record", value)
                    self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                    self.assertTrue(cp.stderr.rstrip("\n").endswith("%s: %s" % (value, why)), cp.stderr)
                    self.assertNotIn("확인하지 못했다", cp.stderr)
                    self.assertNotIn(far, cp.stderr)

    def test_path_that_cannot_be_checked_is_not_called_missing(self):
        for value in unchecked_values(self, self.top):
            with self.subTest(value=value[-20:]):
                cp = run_check(self.top, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                self.assertTrue(cp.stderr.startswith("[record_source] 기록 파일을 확인하지 못했다 — "), cp.stderr)
                self.assertNotIn("없다", cp.stderr)

    def test_intent_dir_that_links_to_itself_is_refused(self):
        """자기를 가리키는 의도 폴더 — 파이썬 3.12 까지의 `Path.resolve()` 는 고리에서 RuntimeError 를 낸다."""
        absolute = str(put(self.top, "x-intent.md", REC))
        os.mkdir(os.path.join(self.top, "docs"))
        os.mkdir(os.path.join(self.top, "docs/superpowers"))
        os.symlink("intent", os.path.join(self.top, "docs/superpowers/intent"))
        for value in ("x-intent.md", absolute):
            with self.subTest(value=value):
                cp = run_check(self.top, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout, cp.stderr.count("\n")), (2, "", 1), cp.stderr)
                self.assertTrue(cp.stderr.startswith("[record_source] "), cp.stderr)

    def test_record_outside_the_intent_dir_is_refused_as_the_end_would(self):
        """끝맺음은 상태 파일 폴더(의도 폴더) 아래에서만 기록을 찾는다 — 처음에 받으면 다 쓴 뒤에 멈춘다."""
        absolute = str(put(self.top, "x-intent.md", REC))
        put(self.top, "notes/n-intent.md", REC)
        folder = os.path.join(self.top, "docs/superpowers/intent")
        for made in (False, True):      # 의도 폴더가 아직 없을 때와 있을 때
            if made:
                put(self.top, "docs/superpowers/intent/b.md", BRIEF)
            for value in ("x-intent.md", "notes/n-intent.md", absolute):
                with self.subTest(made=made, value=value):
                    cp = run_check(self.top, "--record", value)
                    self.assertEqual((cp.returncode, cp.stdout), (2, ""), cp.stderr)
                    self.assertIn(folder, cp.stderr)
                    self.assertIn(value, cp.stderr)
                    if made:     # 끝맺음과 같은 답이다
                        put(self.top, "docs/superpowers/intent/b.state.md", state_with(" " + value))
                        self.assertEqual(run_place(self.top, "--interview", "docs/superpowers/intent/b.md").returncode, 2)
        os.rename(absolute, os.path.join(folder, "x-intent.md"))        # 말한 대로 옮기면 둘 다 받는다
        for value in ("x-intent.md", os.path.join(folder, "x-intent.md")):
            cp = run_check(self.top, "--record", value)
            self.assertEqual((cp.returncode, last(cp)), (0, "record-source: LOADABLE"), cp.stderr)
            put(self.top, "docs/superpowers/intent/b.state.md", state_with(" " + value))
            cp = run_place(self.top, "--interview", "docs/superpowers/intent/b.md")
            self.assertEqual(cp.returncode, 0, cp.stderr)

    def test_wrong_record_outside_the_intent_dir_keeps_its_own_reason(self):
        put(self.top, "s-intent.md", "---\ntype: intent-seed\n---\n")
        cp = run_check(self.top, "--record", "s-intent.md")
        self.assertEqual((cp.returncode, cp.stderr), (2, "[record_source] %s\n" % (RS2.R_NOT_RECORD % "s-intent.md")))

    # 의도 폴더가 없는 git 아님 폴더 — 없는 이름에 「밖」 사유를 내지 않는다
    def test_no_intent_dir_missing_name_is_missing_not_outside(self):
        cp = run_check(self.top, "--record", "none-intent.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertIn("기록 파일이 없다", cp.stderr)
        self.assertNotIn("작업 트리 밖", cp.stderr)

    # 경로 안전은 cwd 루트에서 잰다 — 의도 폴더 위나 의도 폴더 자신의 링크도 거절한다
    def outside(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        return os.path.realpath(td.name)

    def test_linked_docs_is_refused(self):
        far = self.outside()
        put(far, "superpowers/intent/l-intent.md", REC)
        os.symlink(far, os.path.join(self.top, "docs"))
        absolute = os.path.join(self.top, "docs/superpowers/intent/l-intent.md")
        for value in ("l-intent.md", absolute):
            with self.subTest(value=value):
                cp = run_check(self.top, "--record", value)
                self.assertEqual((cp.returncode, cp.stdout), (2, ""))
                self.assertTrue(cp.stderr.endswith(": 링크를 거친다 (docs)\n"), cp.stderr)

    def test_linked_intent_dir_is_refused(self):
        far = self.outside()
        put(far, "k-intent.md", REC)
        os.makedirs(os.path.join(self.top, "docs/superpowers"))
        os.symlink(far, os.path.join(self.top, "docs/superpowers/intent"))
        cp = run_check(self.top, "--record", "k-intent.md")
        self.assertEqual((cp.returncode, cp.stdout), (2, ""))
        self.assertTrue(cp.stderr.endswith(": 링크를 거친다 (docs/superpowers/intent)\n"), cp.stderr)

    def test_linked_record_in_intent_dir_is_refused(self):
        real = put(self.top, "notes/n-intent.md", REC)
        os.makedirs(os.path.join(self.top, "docs/superpowers/intent"))
        os.symlink(str(real), os.path.join(self.top, "docs/superpowers/intent/l-intent.md"))
        put(self.top, "docs/superpowers/intent/t-intent.md", "---\ntype: intent-seed\n---\n")
        rel = "docs/superpowers/intent/%s-intent.md"      # 앞자리에 확인한 파일의 경로를 댄다 — 이름만 대면 cwd 의 파일로 읽힌다
        for name, why in (("l", RS2.R_UNSAFE_ARG % (rel % "l", "링크를 거친다 (%s)" % (rel % "l"))), ("t", RS2.R_NOT_RECORD % (rel % "t"))):
            with self.subTest(name=name):
                cp = run_check(self.top, "--record", name + "-intent.md")
                self.assertEqual((cp.returncode, cp.stdout, cp.stderr), (2, "", "[record_source] %s\n" % why))


if __name__ == "__main__":
    unittest.main()
