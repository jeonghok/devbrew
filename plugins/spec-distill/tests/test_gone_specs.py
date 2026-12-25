#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gone_specs.py — 설계문서가 여럿이던 에픽에서 사라진 문서를 `finish-check` 가 알아채는지(single-spec-conductor AC12).

레포 하나를 한 번 세워 나눠 쓴다. 에픽 하나가 사례 하나다 — 로드맵 GONE 의 에픽은 모두 3 의 사유가 되어야 하고,
`kept` 의 에픽은 하나도 되지 않아야 한다. git 이력을 바꾸는 사례는 그 레포의 사본에서 한다.
Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_gone_specs.py
"""
from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor_ledger as L  # noqa: E402
import test_roadmap_write_check as F  # noqa: E402 — brief · audit 견본
from conductor_branch_fixture import ENV, GIT_ENV  # noqa: E402

ROADMAPS, SPECS = "docs/superpowers/roadmaps/", "docs/superpowers/specs/"
RISKS = "- K1 — 위험 — 숨은 가정: 가정 — 근거 약함\n- K2 — 위험 — 실패 양식: 실패 — 근거 약함\n"
DONE = "finish-check: DONE"
GONE = "gone+(1)"   # 정규식에서 뜻이 있는 글자가 든 폴더 이름


def rm(name):
    return ROADMAPS + name + "/roadmap.md"


def bundle(name, epic):
    return ROADMAPS + "%s/%s.md" % (name, epic)


def design(source, *items, table=None, body="본문\n"):
    """설계문서 글. 항목의 받는 곳은 이슈라 남아 있어도 끝내기를 막지 않는다."""
    rows = "".join("| %s | 이유 | #5 |\n" % i for i in items)
    if table is None:
        table = "| 항목 | 이유 | 받는 곳 |\n|---|---|---|\n" + rows if items else "없음\n"
    return "---\nsource_intent: %s\n---\n\n# 설계\n\n%s\n%s\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n| C1 · S1 | 반영 | §1 |\n\n## 미룸\n\n%s" % (
        source, body, "".join("줄 %d\n" % n for n in range(20)), table)


class History(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        cls.addClassCleanup(patcher.stop)
        cls.t = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, str(cls.t), True)
        cls.w = cls.t / "w"
        cls.at = {}   # 사례가 가리키는 커밋
        subprocess.run(["git", "init", "-q", "-b", "main", str(cls.w)], env=ENV, check=True)
        cls.git(cls.w, "remote", "add", "origin", str(cls.t / "none.git"))
        cls.put({"b.md": F.brief(), "b.audit.md": F.AUDIT})
        cls.gone()
        cls.kept()
        cls.part()
        cls.publish(cls.w)
        cls.out = {name: cls.check(cls.w, name) for name in (GONE, "kept")}

    # ── 레포 다루기 ──
    @staticmethod
    def git(at, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@x", "-c", "commit.gpgsign=false", *args],
                              cwd=str(at), env=ENV, capture_output=True, encoding="utf-8", check=True).stdout.strip()

    @classmethod
    def put(cls, files, at=None, drop=(), message="c"):
        """files 를 쓰고 drop 을 지워 커밋 하나로 만든다. 그 커밋을 돌려준다."""
        at = at or cls.w
        for path in drop:
            (at / path).unlink()
        for path, text in files.items():
            (at / path).parent.mkdir(parents=True, exist_ok=True)
            (at / path).write_text(text, encoding="utf-8")
        cls.git(at, "add", "-A")
        cls.git(at, "commit", "-qm", message)
        return cls.git(at, "rev-parse", "HEAD")

    @classmethod
    def move(cls, old, new, text=None, at=None):
        at = at or cls.w
        (at / new).parent.mkdir(parents=True, exist_ok=True)
        cls.git(at, "mv", old, new)
        return cls.put({new: text} if text else {}, at=at)

    @classmethod
    def publish(cls, at):
        """지금 main 을 기본 브랜치(origin/HEAD)로 삼는다."""
        cls.git(at, "update-ref", "refs/remotes/origin/main", "refs/heads/main")
        cls.git(at, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")

    @classmethod
    def roadmap(cls, name, epics, branches=None, merged=None):
        """에픽마다 묶음 하나. 머지됨은 결정 기록의 머지 줄로 센다(PR 캐시가 없는 레포)."""
        blocks = "".join("### %s — 에픽\n- 의도: 가\n- 범위: 한다 가 / 안 한다 나\n- 의존: 없음\n- 브랜치: %s\n- 묶음: %s.md\n- 경로 예약: 없음\n\n"
                         % (e, (branches or {}).get(e, "feature/%s-%s" % (name[:4], e.lower())), e) for e in epics)
        records = "".join("- %s · 머지 · 2026-12-24 · 「%s」\n" % (e, (merged or {}).get(e, "머지")) for e in epics)
        cls.put(dict({rm(name): "---\ntype: roadmap\nsource_brief: b.md\n---\n\n# r\n\n## 에픽\n\n%s## 결정 기록\n\n%s\n## 재분해 이력\n\n- 없음\n\n"
                                "## 위험 번호표\n\n%s" % (blocks, records, RISKS)},
                     **{bundle(name, e): "---\ntype: epic-bundle\nepic: %s\nroadmap: %s\nsource_brief: b.md\nids: [C1, S1]\n---\n\n# %s\n"
                                         % (e, rm(name), e) for e in epics}))

    @classmethod
    def check(cls, at, name):
        """(종료 코드, 줄 목록)."""
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = L.main(["--root", str(at), "finish-check", "--roadmap", rm(name)])
        return rc, buf.getvalue().splitlines()

    def copy(self, *more):
        """이 레포를 새로 받은 사본 — 이력은 more 에 따라 얕을 수 있다."""
        t = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(t), True)
        subprocess.run(["git", "clone", "-q", "--no-local", *more, str(self.w), str(t / "w")], env=ENV, check=True, capture_output=True)
        return t / "w"

    # ── 사라진 것을 알아야 하는 사례 ──
    @classmethod
    def gone(cls):
        epics = ["E%d" % n for n in range(1, 15)]
        cls.roadmap(GONE, epics)
        of = lambda e: bundle(GONE, e)  # noqa: E731
        spec = lambda e, tail: SPECS + "gone-%s-%s.md" % (e.lower(), tail)  # noqa: E731
        broken = "| 항목 | 이유 |\n|---|---|\n| 가 | 나 |\n"
        cls.put(dict({".gitattributes": spec("E11", "*") + " -diff\n"},
                     **{spec(e, "a"): design(of(e), "%s 남은 일" % e) for e in epics},
                     **{spec(e, "b"): design(of(e), "%s 둘째 일" % e) for e in epics[6:]},
                     **{spec("E1", "b"): design(of("E1"), "첫 항목", "둘째 항목"),
                        spec("E2", "b"): design(of("E2"), "출처 항목"),
                        spec("E3", "b"): design(of("E3"), "옮긴 항목"),
                        spec("E4", "b"): design(of("E4"), table=broken),
                        spec("E5", "둘째 설계"): design(of("E5"), "한글 항목"),
                        spec("E6", "b"): design(of("E6"), "처음 항목")}))
        cls.at["E1"] = cls.put({spec("E1", "a"): design(of("E1"), "E1 남은 일", "둘째 항목")}, drop=[spec("E1", "b")])
        # 글에 나오는 묶음 경로의 개수는 그대로다 — 머리의 출처만 바뀐다
        cls.put({spec("E2", "b"): design("notes.md", "출처 항목", body="본문 %s\n" % of("E2"))})
        cls.move(spec("E3", "b"), "docs/old/gone-e3-b.md")
        cls.put({}, drop=[spec("E4", "b"), spec("E5", "둘째 설계"), spec("E6", "b")])
        cls.put({spec("E6", "b"): design(of("E6"), "나중 항목")})
        cls.put({}, drop=[spec("E6", "b")])
        # 머리말이 깨져 출처를 읽지 못한다 — 출처 줄 자체는 그대로다
        unclosed = lambda e: design(of(e), "%s 둘째 일" % e).replace("\n---\n\n#", "\n\n#")  # noqa: E731
        cls.at["E7"] = cls.put({spec("E7", "b"): unclosed("E7")})
        cls.put({spec("E7", "b"): unclosed("E7") + "\n뒤에 덧붙인 글\n"})
        cls.put({spec("E8", "b"): "\n" + design(of("E8"), "E8 둘째 일")})
        cls.put({spec("E9", "b"): unclosed("E9")})
        cls.put({}, drop=[spec("E9", "b")])
        cls.put({spec("E10", "b"): unclosed("E10")})
        cls.move(spec("E10", "b"), spec("E10", "c"))
        # 다른 묶음을 가리키던 문서가 이 에픽의 것이 된 뒤 깨졌다 — 로드맵 폴더 경로의 개수는 내내 같다
        cls.put({spec("E12", "c"): design(bundle(GONE, "E99"), "E12 셋째 일")})
        cls.put({spec("E12", "c"): design(of("E12"), "E12 셋째 일")})
        cls.put({spec("E12", "c"): "\n" + design(of("E12"), "E12 셋째 일")})
        cls.put({}, drop=[spec("E13", "b"), spec("E14", "b")])   # 지운 자리에 파일이 다시 있지만 설계문서로 읽히지 않는다
        cls.put({spec("E13", "b"): unclosed("E13"), spec("E14", "b"): "# 다른 글\n"})
        cls.put({}, drop=[spec("E11", "b")])   # 차이를 보이지 않게 한 파일(.gitattributes)

    def reason(self, epic, out=None):
        """그 에픽을 말하는 사유 줄 하나."""
        rc, lines = out or self.out[GONE]
        self.assertEqual(rc, 3, lines)
        self.assertTrue(lines[0].startswith("finish-check: UNKNOWN "), lines)
        hits = [line for line in lines if "%s 의 설계문서" % epic in line]
        self.assertEqual(len(hits), 1, lines)
        self.assertNotIn("잃", hits[0])   # 확인한 것은 읽지 못했다는 것뿐이다
        return hits[0]

    def test_deleted_document_is_named_with_the_items_not_counted(self):
        line = self.reason("E1")
        for word in (SPECS + "gone-e1-b.md", "첫 항목", self.at["E1"][:8], "기본 브랜치", "파일이 없다", "확인하지 못했다"):
            self.assertIn(word, line)
        for word in ("gone-e1-a.md", "둘째 항목"):   # 남은 문서로 옮긴 항목은 세어지고 있다
            self.assertNotIn(word, line)

    def test_source_change_is_seen_even_when_the_path_count_stays(self):
        line = self.reason("E2")
        self.assertIn("gone-e2-b.md", line)
        self.assertIn("출처 항목", line)

    def test_moved_out_of_the_design_folder(self):   # 상태 계산은 설계문서 폴더만 읽는다
        self.assertIn("옮긴 항목", self.reason("E3"))

    def test_broken_table_of_a_gone_document(self):
        self.assertIn("미룸 표", self.reason("E4"))

    def test_name_with_a_space_and_korean(self):
        line = self.reason("E5")
        self.assertIn(SPECS + "gone-e5-둘째 설계.md", line)
        self.assertIn("한글 항목", line)

    def test_last_version_before_it_went_away_is_judged(self):
        line = self.reason("E6")
        self.assertIn("나중 항목", line)
        self.assertNotIn("처음 항목", line)

    def test_broken_front_matter_is_seen_though_the_source_line_stays(self):
        line = self.reason("E7")
        for word in ("gone-e7-b.md", "E7 둘째 일", self.at["E7"][:8]):   # 깨뜨린 커밋이다 — 그 뒤 고친 커밋이 아니다
            self.assertIn(word, line)
        for epic, how in (("E8", "맨 앞의 빈 줄"), ("E9", "깨진 뒤 지웠다")):
            with self.subTest(how):
                self.assertIn("%s 둘째 일" % epic, self.reason(epic))
        self.assertIn("E12 셋째 일", self.reason("E12"))   # 출처를 바꿔 이 에픽의 것이 된 뒤 깨졌다
        self.assertIn("gone-e10-c.md", self.reason("E10"))   # 깨진 뒤 이름을 바꿨다 — 지금 파일을 가리킨다

    def test_a_file_that_is_there_is_not_called_missing(self):
        dropped = self.check(self.w, "dropped")
        for epic, path, out, how in (("E13", "gone-e13-b.md", None, "지웠다가 깨진 채 되살렸다"),
                                     ("E14", "gone-e14-b.md", None, "지운 자리에 다른 글을 썼다"),
                                     ("E4", "dropped-e4-b.md", dropped, "기본 브랜치는 지웠고 남은 브랜치의 끝에는 깨진 채 있다")):
            with self.subTest(how):
                line = self.reason(epic, out)
                self.assertIn(path, line)
                self.assertNotIn("파일이 없다", line)
        self.assertIn("파일이 없다", self.reason("E5", dropped))   # 기본 브랜치에는 깨진 채 있지만 읽는 곳(남은 브랜치의 끝)에는 없다

    def test_files_whose_diff_is_turned_off_are_seen(self):
        self.assertIn("E11 둘째 일", self.reason("E11"))

    # ── 틀리게 알리면 안 되는 사례 ──
    @classmethod
    def kept(cls):
        cls.roadmap("kept", ["E%d" % n for n in range(1, 15)])
        of = lambda e: bundle("kept", e)  # noqa: E731
        spec = lambda e, tail: SPECS + "kept-%s-%s.md" % (e.lower(), tail)  # noqa: E731
        two = ("E2", "E3", "E4", "E5", "E8", "E9", "E10", "E12", "E13", "E14")
        cls.put(dict({spec("E%d" % n, "a"): design(of("E%d" % n), "E%d 남은 일" % n) for n in range(1, 15)},
                     **{spec(e, "b"): design(of(e), "%s 둘째 일" % e) for e in two}))
        # E1 — 하나뿐. E2 — 둘 다 그대로.
        cls.put({spec("E3", "b"): design(of("E3"))})                        # E3 — 표를 비운 뒤 지웠다
        cls.put({}, drop=[spec("E3", "b")])
        cls.move(spec("E4", "b"), spec("E4", "새 이름"))                     # E4 — 이름만 바꾸고, 그 뒤 항목 글을 고쳤다
        cls.put({spec("E4", "새 이름"): design(of("E4"), "E4 고쳐 쓴 일")})
        cls.at["E5"] = cls.put({}, drop=[spec("E5", "b")])                  # E5 — 지운 뒤에야 항목을 남은 문서로 옮겼다
        cls.put({spec("E5", "a"): design(of("E5"), "E5 남은 일", "E5 둘째 일")})
        cls.git(cls.w, "checkout", "-q", "-b", "draft")                     # E6 — 브랜치에서 쓰다 머지 전에 지운 초안
        cls.put({spec("E6", "b"): design(of("E6"), "초안 일")})
        cls.put({"src.txt": "x\n"}, drop=[spec("E6", "b")])
        cls.git(cls.w, "checkout", "-q", "main")
        cls.git(cls.w, "merge", "-q", "--no-ff", "-m", "draft", "draft")
        cls.put({spec("E7", "b"): design(of("E8"), "E7 언급", body="앞 에픽은 %s\n" % of("E7"))})   # E7 — 다른 에픽 문서가 글로만 가리키다 지워졌다
        cls.put({spec("E7", "b"): design(of("E8"), "E7 언급")})
        cls.put({spec("E8", "b"): design(of("E7"), "E8 둘째 일")})          # E8 — 다른 에픽으로 옮기고, 이름과 항목 글까지 바꿨다
        cls.move(spec("E8", "b"), spec("E8", "c"))
        cls.put({spec("E8", "c"): design(of("E7"), "E8 고쳐 쓴 일")})
        cls.put({}, drop=[spec("E9", "b")])                                 # E9 — 지웠다가 되살리고, 이름과 항목 글을 바꿨다
        cls.put({spec("E9", "b"): design(of("E9"), "E9 둘째 일")})
        cls.move(spec("E9", "b"), spec("E9", "c"))
        cls.put({spec("E9", "c"): design(of("E9"), "E9 고쳐 쓴 일")})
        cls.put({spec("E10", "b"): design(of("E10"), table="표가 아니다\n")})   # E10 — 표가 깨진 채 지웠다가, 되살려 비우고 지웠다
        cls.put({}, drop=[spec("E10", "b")])
        cls.put({spec("E10", "b"): design(of("E10"))})
        cls.put({}, drop=[spec("E10", "b")])

        note = design("notes.md", "E11 이 아닌 일", body="묶음은 %s\n" % of("E11"))   # E11 — 묶음을 인용만 하는 문서
        cls.put({spec("E11", "note"): note})
        cls.put({spec("E11", "note"): "\n" + note})
        cls.put({spec("E12", "b"): "\n" + design(of("E12"), "E12 둘째 일")})   # E12 — 깨진 머리말을 고치고, 그 뒤 항목 글을 고쳤다
        cls.put({spec("E12", "b"): design(of("E12"), "E12 고쳐 쓴 일")})
        cls.put({}, drop=[spec("E13", "b")])                                # E13 — 지웠다가 깨진 채 되살려 고치고, 이름과 항목 글을 바꿨다
        for text in ("\n" + design(of("E13"), "E13 둘째 일"), design(of("E13"), "E13 둘째 일")):
            cls.put({spec("E13", "b"): text})
        cls.move(spec("E13", "b"), spec("E13", "c"))
        cls.put({spec("E13", "c"): design(of("E13"), "E13 고쳐 쓴 일")})
        cls.put({spec("E14", "a"): design(of("E14"), "E14 남은 일", "E14 둘째 일")}, drop=[spec("E14", "b")])
        cls.put({spec("E14", "b") + "/메모.txt": "메모\n"})                 # E14 — 항목을 모두 옮기고 지웠고, 그 자리는 글로 읽을 수 없는 폴더다

    def test_documents_whose_items_are_all_counted_do_not_block(self):
        self.assertEqual(self.out["kept"], (0, [DONE]))

    def test_moving_the_items_to_a_remaining_document_settles_it(self):   # 일부러 지운 문서 때문에 3 이 늘 남으면 안 된다
        w = self.copy()
        self.git(w, "update-ref", "refs/remotes/origin/main", self.at["E5"])   # 지운 직후 — 항목을 옮기기 전
        self.assertIn("E5 둘째 일", self.reason("E5", self.check(w, "kept")))
        self.assertEqual(self.out["kept"], (0, [DONE]))                        # 같은 이력에서 옮긴 뒤

    # ── 일부 머지 — 설계문서를 남은 브랜치의 끝에서 읽는다 ──
    @classmethod
    def part(cls):
        cls.roadmap("part", ["E1"], branches={"E1": "feature/one · feature/two"}, merged={"E1": "feature/one 을 머지했다"})
        of = bundle("part", "E1")
        cls.put({SPECS + "part-a.md": design(of, "남은 일"), SPECS + "part-c.md": design(of, "이름 일")})
        cls.git(cls.w, "checkout", "-q", "-b", "feature/two")
        cls.move(SPECS + "part-c.md", SPECS + "part-d.md")   # 남은 브랜치가 이름을 바꾸고 항목 글을 고쳤다
        cls.put({SPECS + "part-d.md": design(of, "이름 고친 일")})
        cls.git(cls.w, "checkout", "-q", "main")
        for text in (design(of, "뒤에 온 일"), "\n" + design(of, "뒤에 온 일"), design(of, "뒤에 온 일")):   # 깨졌다가 고쳐졌다
            cls.put({SPECS + "part-b.md": text})
        epics = ("E1", "E2", "E3", "E4", "E5")
        cls.roadmap("dropped", epics, branches={e: "feature/one · feature/three" for e in epics},
                    merged={e: "feature/one 을 머지했다" for e in epics})
        spec, of = lambda e, tail: SPECS + "dropped-%s-%s.md" % (e.lower(), tail), lambda e: bundle("dropped", e)
        cls.put({spec(e, tail): design(of(e), "%s 의 %s" % (e, tail)) for e in epics for tail in ("a", "b")})
        cls.at["dropped"] = cls.put({spec(e, "b"): "\n" + design(of(e), "%s 의 b" % e) for e in ("E3", "E5")})   # 갈라지기 전에 기본 브랜치에서 깨졌다
        cls.git(cls.w, "checkout", "-q", "-b", "feature/three")
        cls.put({spec(e, "b"): "\n" + design(of(e), "%s 의 b" % e) for e in ("E2", "E4")}, drop=[spec("E1", "b"), spec("E5", "b")])
        cls.git(cls.w, "checkout", "-q", "main")
        cls.put({}, drop=[spec("E4", "b")])
        # squash 로 머지된 브랜치 위에 쌓은 브랜치 — b 를 받은 적이 있지만 갈라진 곳에는 없다
        epics = ("E1", "E2", "E3")
        cls.roadmap("squash", epics, branches={e: "feature/one · feature/four" for e in epics},
                    merged={e: "feature/one 을 머지했다" for e in epics})
        spec, of = lambda e, tail: SPECS + "squash-%s-%s.md" % (e.lower(), tail), lambda e: bundle("squash", e)
        cls.put(dict({spec(e, "a"): design(of(e), "%s 의 a" % e) for e in epics}, **{spec("E3", "b"): design(of("E3"), "E3 의 b")}))
        one = {spec(e, "b"): design(of(e), "%s 의 b" % e) for e in ("E1", "E2")}
        cls.git(cls.w, "checkout", "-q", "-b", "feature/four")
        cls.put(one)
        cls.put({spec("E2", "b"): "\n" + one[spec("E2", "b")]}, drop=[spec("E1", "b"), spec("E3", "b")])
        cls.git(cls.w, "checkout", "-q", "main")
        cls.put(one, message="squash")   # 글이 같으면 두 커밋의 해시도 같아져 갈라지지 않는다
        cls.move(spec("E3", "b"), spec("E3", "c"))   # 기본 브랜치는 이름을 바꿨고 브랜치는 지웠다

    def test_partly_merged_epic_says_the_default_branch_still_has_it(self):
        line = self.reason("E1", self.check(self.w, "part"))
        tip = self.git(self.w, "rev-parse", "feature/two")
        for word in ("part-b.md", "뒤에 온 일", "feature/two", tip[:8], "기본 브랜치에는 있", "확인하지 못했다"):
            self.assertIn(word, line)
        w = self.copy("--branch", "main")
        self.git(w, "checkout", "-q", "feature/two")
        self.git(w, "merge", "-q", "-m", "기본 브랜치를 합친다", "main")
        self.assertEqual(self.check(w, "part"), (0, [DONE]))

    def test_not_in_the_fork_point_does_not_mean_not_received(self):
        out = self.check(self.w, "squash")
        for epic, how in (("E1", "받았다가 지웠다"), ("E2", "받았다가 머리말을 깨뜨렸다"), ("E3", "기본 브랜치가 이름을 바꾼 문서를 지웠다")):
            with self.subTest(how):
                line = self.reason(epic, out)
                for word in ("%s 의 b" % epic, "feature/four", "확인하지 못했다"):
                    self.assertIn(word, line)
                for word in ("받지 않았다", "빠졌다"):   # 어느 쪽이라고도 하지 않는다
                    self.assertNotIn(word, line)

    def test_document_the_remaining_branch_took_out_is_told_apart(self):   # 기본 브랜치를 합쳐도 풀리지 않는다
        out = self.check(self.w, "dropped")
        for epic, how in (("E1", "지웠다"), ("E2", "머리말을 깨뜨렸다")):
            with self.subTest(how):
                line = self.reason(epic, out)
                for word in ("%s 의 b" % epic, "feature/three", "그 브랜치에서 빠졌다"):
                    self.assertIn(word, line)
                self.assertNotIn("받지 않았", line)
        line = self.reason("E3", out)
        for word in ("E3 의 b", "feature/three", "기본 브랜치 커밋 " + self.at["dropped"][:8]):
            self.assertIn(word, line)

    # ── 이력을 다 볼 수 없을 때 ──
    def test_shallow_clone_says_it_did_not_look(self):
        w = self.copy("--depth", "1")
        self.assertEqual(self.git(w, "rev-parse", "--is-shallow-repository"), "true")
        rc, lines = self.check(w, "kept")
        self.assertEqual((rc, lines[0]), (0, DONE))   # 앞 이력을 모르는 것이지 사라진 것을 찾은 것이 아니다
        self.assertEqual(len(lines), 2, lines)
        self.assertIn("얕은 클론", lines[1])
        self.assertIn("확인하지 못", lines[1])

    def test_unreadable_history_is_unknown(self):   # 지금 파일은 다 있고 옛 판만 없는 클론
        self.git(self.w, "config", "uploadpack.allowFilter", "true")
        w = self.copy("--filter=blob:none")
        rc, lines = self.check(w, "kept")
        self.assertEqual(rc, 3, lines)
        self.assertIn("이력", lines[0])
        self.assertIn("git log 실패", lines[0])


if __name__ == "__main__":
    unittest.main()
