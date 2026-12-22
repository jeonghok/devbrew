#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_doc.py — 문서 본문과 경로 울타리(Lookout AC20 · AC24 의 수집기 몫).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_doc.py
"""
from __future__ import annotations

import os
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import StateRepo  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import control_plane as cp  # noqa: E402
import lookout_doc as ld  # noqa: E402

BRANCH = "feature/b1"
DOC = "docs/s.md"
LINK_IN_COMMIT = "docs/l.md"


class DocRepo(StateRepo):
    """`feature/b1` 에 `docs/s.md`(본문 「가」)와 그 파일을 가리키는 링크 `docs/l.md` 를 커밋해 둔다. 작업 폴더는 trunk 에 머문다."""

    def setUp(self):
        super().setUp()
        self.wt = None
        self.g("checkout", "-q", "-b", BRANCH, "trunk")
        (self.w / "docs").mkdir(parents=True, exist_ok=True)
        (self.w / DOC).write_text("가\n", encoding="utf-8")
        os.symlink("s.md", str(self.w / LINK_IN_COMMIT))
        self.g("add", "--", DOC, LINK_IN_COMMIT)
        self.g("commit", "-qm", "feat: b1")
        self.tip = self.g("rev-parse", "HEAD")
        self.g("checkout", "-q", "trunk")

    def tearDown(self):
        if self.wt is not None:   # 이 테스트가 만든 worktree 하나만 걷는다
            self.g("worktree", "remove", "--force", str(self.wt), check=False)
        super().tearDown()

    def add_worktree(self) -> Path:
        """그 브랜치를 체크아웃한 worktree 를 임시 폴더 안에 만들고, 작업 폴더의 `docs/s.md` 를 「나」 로 고친다(커밋하지 않는다)."""
        self.wt = self.t / "wt"
        self.g("worktree", "add", "-q", str(self.wt), BRANCH)
        (self.wt / DOC).write_text("나\n", encoding="utf-8")
        return self.wt

    def read(self, rel: str, commit="tip"):
        return ld.read_doc(str(self.w), BRANCH, rel, self.tip if commit == "tip" else commit, cp.Deadline(30))

    def assertRejected(self, result: dict, label: str = ""):
        self.assertIs(result.get("ok"), False, "%s → %r" % (label, result))
        self.assertNotIn("text", result, label)
        self.assertTrue(isinstance(result.get("reason"), str) and result["reason"].strip(), "%s → %r" % (label, result))


class TestReadDoc(DocRepo):
    # ── 계획이 정한 테스트 ────────────────────────────────────────────────────

    def test_worktree_copy_wins(self):   # AC24
        wt = self.add_worktree()
        got = self.read(DOC)
        self.assertIs(got["ok"], True, got)
        self.assertEqual(got["text"], "나\n")
        self.assertEqual(got["source"], {"kind": "worktree", "path": os.path.join(os.path.realpath(str(wt)), "docs", "s.md")})

    def test_commit_when_no_worktree(self):   # AC24
        got = self.read(DOC)
        self.assertIs(got["ok"], True, got)
        self.assertEqual(got["text"], "가\n")
        self.assertEqual(got["source"], {"kind": "commit", "commit": self.tip})

    def test_rejects_absolute_and_parent(self):   # AC20
        bad = ["/etc/hosts", "../x", "docs/../../x", "", "a\nb", "a\x00b",
               "docs/../docs/s.md"]   # 레포 안으로 풀리는 `..` — 뒤 울타리가 못 잡는다. `..` 조각 검사의 몫
        for rel in bad:   # worktree 가 없을 때(커밋 길)
            self.assertRejected(self.read(rel), "commit %r" % rel)
        wt = self.add_worktree()
        inside_abs = os.path.join(os.path.realpath(str(wt)), "docs", "s.md")   # 맨 위 폴더 안을 가리키는 절대경로 — 절대경로 검사의 몫
        for rel in bad + [inside_abs]:   # worktree 가 있을 때
            self.assertRejected(self.read(rel), "worktree %r" % rel)

    def test_rejects_link_leaving_the_repo(self):   # AC20
        wt = self.add_worktree()
        outside = self.t / "outside.md"
        outside.write_text("밖\n", encoding="utf-8")
        os.symlink(str(outside), str(wt / "docs" / "out.md"))
        self.assertRejected(self.read("docs/out.md"), "out.md")
        os.symlink("s.md", str(wt / "docs" / "in.md"))   # 짝: 레포 안 파일을 가리키는 링크는 읽힌다
        got = self.read("docs/in.md")
        self.assertIs(got["ok"], True, got)
        self.assertEqual(got["text"], "나\n")
        self.assertEqual(got["source"]["kind"], "worktree")

    def test_rejects_link_in_commit(self):   # AC20
        self.assertRejected(self.read(LINK_IN_COMMIT), "l.md")
        self.assertIs(self.read(DOC)["ok"], True)   # 짝: 같은 커밋의 일반 파일은 읽힌다

    def test_rejects_bad_commit(self):
        for commit in ("HEAD", "--help", "0" * 40, "0" * 64, self.tip[:12], self.tip + "\n"):
            self.assertRejected(self.read(DOC, commit), "commit %r" % commit)
        self.assertRejected(self.read(DOC, None), "commit None")

    def test_missing_file(self):
        self.assertRejected(self.read("docs/none.md"), "commit none.md")
        self.add_worktree()
        self.assertRejected(self.read("docs/none.md"), "worktree none.md")

    # ── 더한 테스트 ──────────────────────────────────────────────────────────

    def test_deleted_worktree_folder_falls_back_to_the_commit(self):   # AC24 — 폴더는 없고 git 목록에만 남은 worktree
        wt = self.add_worktree()
        shutil.rmtree(str(wt))
        self.assertIn("branch refs/heads/" + BRANCH, self.g("worktree", "list", "--porcelain").splitlines())   # 전제 — 목록에는 남았다
        got = self.read(DOC)
        self.assertIs(got["ok"], True, got)
        self.assertEqual((got["text"], got["source"]), ("가\n", {"kind": "commit", "commit": self.tip}))

    def test_rejects_link_to_prefix_sibling(self):   # AC20 — 맨 위 폴더와 이름 앞부분이 같은 옆 폴더(wt → wt-evil)
        wt = self.add_worktree()
        sibling = self.t / "wt-evil"
        sibling.mkdir()
        (sibling / "x.md").write_text("옆\n", encoding="utf-8")
        os.symlink(str(sibling / "x.md"), str(wt / "docs" / "sib.md"))
        self.assertRejected(self.read("docs/sib.md"), "sib.md")

    def test_rejects_folder(self):
        self.assertRejected(self.read("docs"), "commit docs")
        self.add_worktree()
        self.assertRejected(self.read("docs"), "worktree docs")

    def test_partial_clone_does_not_fetch_the_missing_blob(self):   # 설계 §3 · §11 — 수집기는 원격을 받아 오지 않는다
        self.g("push", "-q", "origin", BRANCH)
        pc = self.partial_clone("pc")   # trunk 만 체크아웃했다 — feature/b1 의 docs/s.md blob 은 원격에만 있다
        blob = self.g("rev-parse", "%s:%s" % (self.tip, DOC))
        self.assertFalse(self.has_object(pc, blob))   # 전제
        got = ld.read_doc(str(pc), BRANCH, DOC, self.tip, cp.Deadline(30))
        self.assertRejected(got, "partial clone")
        self.assertIn("git cat-file", got["reason"])
        self.assertFalse(self.has_object(pc, blob))   # 받아 오지 않았다
        self.assertTrue(self.has_object(pc, blob, fetch=True))   # 양성 대조 — 원격에서 받아 올 수 있던 blob 이다

    def test_rejects_non_utf8(self):
        wt = self.add_worktree()
        (wt / DOC).write_bytes(b"\xff\xfe\x00")
        self.assertRejected(self.read(DOC), "non-utf8")

    def test_main_worktree_of_branch(self):   # 그 브랜치를 체크아웃한 것이 주 작업 폴더여도 같은 규칙이다
        got = ld.read_doc(str(self.w), "trunk", "docs/superpowers/roadmaps/2026-01-01-alpha/roadmap.md", None, cp.Deadline(30))
        self.assertIs(got["ok"], True, got)
        self.assertEqual(got["source"]["kind"], "worktree")
        self.assertEqual(got["source"]["path"], os.path.join(os.path.realpath(str(self.w)),
                                                             "docs/superpowers/roadmaps/2026-01-01-alpha/roadmap.md"))


if __name__ == "__main__":
    unittest.main()
