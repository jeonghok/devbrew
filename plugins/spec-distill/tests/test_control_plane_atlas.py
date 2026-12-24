#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""control_plane.py 의 읽기 길 — `atlas` 와 `show --json`(Lookout AC2 · AC3 의 컨트롤 플레인 몫).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_control_plane_atlas.py
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import ALPHA, BETA, ROADMAPS, SID, StateRepo, rm, roadmap_text  # noqa: E402
import test_control_plane as T  # noqa: E402 — 보고서 · 블록 꼴(report · impl_done_block)을 같이 쓴다
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import control_plane as cp  # noqa: E402
import conductor_state as cs  # noqa: E402
from state_path import state_root  # noqa: E402

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "conductor-e2e"   # 검사를 통과하는 brief · audit


class Atlas(StateRepo):
    def atlas(self):
        return cp.atlas(str(self.w), cp.Deadline(cp.SHOW_BUDGET))

    def gathered(self):
        return cp.gather(str(self.w), None, cp.Deadline(cp.SHOW_BUDGET), {}, detail=False)["items"]

    def stages(self, items):
        return {p: [(b["id"], b["stage"], b["reason"]) for b in r["blocks"]] for p, r in items}

    def checkable_alpha(self):
        """ALPHA 가 검사를 통과하게 — brief · audit · 묶음 · 위험 번호표(test_conductor_state_branch_docs.OldBehaviour 와 같은 꼴).
        픽스처 그대로면 brief 를 못 읽어 검사 불가(exit 3)이고, 옛 길도 검사 불가는 「끝나지 않음」 으로 남긴다."""
        files = {"plan/br/b.md": (FIXTURE / "b.md").read_text(encoding="utf-8"),
                 "plan/br/b.audit.md": (FIXTURE / "b.audit.md").read_text(encoding="utf-8")}
        for eid, ids in (("A1", "C1, S1, OQ1"), ("A2", "«e2e-k», K1")):
            files["%s%s/%s.md" % (ROADMAPS, ALPHA, eid)] = (
                "---\ntype: epic-bundle\nepic: %s\nroadmap: %s\nsource_brief: plan/br/b.md\nids: [%s]\n---\n\n# %s\n"
                % (eid, rm(ALPHA), ids, eid))
        text = roadmap_text("알파 — 로드맵", self.ALPHA_BLOCKS).replace("source_brief: b.md", "source_brief: plan/br/b.md")
        files[rm(ALPHA)] = text.replace("## 위험 번호표\n", "## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 버릴 가정 — 근거 없음\n")
        self.put(files)

    # ── 계획이 정한 테스트(checkable_alpha 한 줄만 더함 — 보고서의 「계획과 다른 점」) ──

    def test_finished_roadmap_is_listed(self):          # 사용자 결정 D2.8
        self.checkable_alpha()
        for name in ("feature/a1", "feature/a2"):
            self.epic_branch(name, {name.replace("/", "-") + ".txt": "x"})
            self.merge_epic(name)
        self.assertNotIn(rm(ALPHA), [p for p, _r in self.gathered()])     # 양성 대조: 옛 길은 거른다
        self.assertEqual(sorted(p for p, _r in self.atlas()["items"]), [rm(ALPHA), rm(BETA)])

    def test_stages_equal_the_show_path(self):          # AC2
        got, want = self.stages(self.atlas()["items"]), self.stages(self.gathered())
        self.assertTrue(want)
        for path in want:
            self.assertEqual(got[path], want[path])

    def test_cache_is_neither_created_nor_changed(self):
        repo = cp.open_repo(str(self.w), cp.Deadline(cp.SHOW_BUDGET))
        cache = Path(cp.cache_file(repo))
        self.atlas()
        self.assertFalse(cache.exists())
        self.gathered()                                  # 옛 길이 캐시를 만든다
        before = (cache.read_bytes(), cache.stat().st_mtime_ns)
        self.atlas()
        self.assertEqual((cache.read_bytes(), cache.stat().st_mtime_ns), before)

    def test_repo_is_untouched(self):                    # AC3
        before = (self.snap(), self.refs())
        self.atlas()
        self.assertEqual((self.snap(), self.refs()), before)

    # ── 계획이 더하라고 한 둘 ──

    def test_open_pr_in_cache_becomes_pr_stage(self):
        self.claim(BETA)
        default_short = cp.default_ref(cp.open_repo(str(self.w), cp.Deadline(cp.SHOW_BUDGET)))[2]
        self.assertTrue(default_short)
        data = cs.empty()
        data["PR"].append({"브랜치": "feature/b1", "번호": "#12", "상태": "열림", "확인한 때": "2026-12-12 10:00",
                           "headRefOid": "a" * 40, "교차 레포": "아니오", "baseRefName": default_short,
                           "mergeCommit": "-", "쓴 세션": SID})
        cs.save(cs.machine_path(state_root(str(self.w)), rm(BETA)), rm(BETA), data, SID)

        def fake(_repo, path):
            return T.report([T.impl_done_block("B1", "feature/b1")], roadmap=path)

        with mock.patch.object(cp, "run_status", fake):
            for items in (self.atlas()["items"], self.gathered()):
                beta = dict(items)[rm(BETA)]
                self.assertEqual([(b["id"], b["stage"]) for b in beta["blocks"]], [("B1", "PR")])
                self.assertEqual(beta["blocks"][0]["pr"]["number"], "#12")
                self.assertIsNone(beta["machine_error"])

    def test_top_fields_name_the_default_branch(self):    # Task 5 · 7 이 이 열쇠 이름으로 읽는다
        got = self.atlas()
        self.assertEqual(sorted(got), sorted(["top", "default_branch", "default_commit", "no_default", "fetched_at",
                                              "select_error", "items"]))
        full = self.g("rev-parse", "--symbolic-full-name", "refs/remotes/origin/HEAD")
        self.assertEqual(got["default_branch"], full.rsplit("/", 1)[1])
        self.assertEqual(got["default_commit"], self.g("rev-parse", "refs/remotes/origin/HEAD^{commit}"))
        self.assertEqual(Path(got["top"]).resolve(), self.w.resolve())
        self.assertIsNone(got["no_default"])
        self.g("remote", "set-head", "origin", "--delete")             # 기본 브랜치를 모르는 레포
        got = self.atlas()
        self.assertEqual((got["default_branch"], got["default_commit"], got["items"]), (None, None, []))
        self.assertTrue(got["no_default"])

    def test_show_json_cli(self):
        script = str(Path(cp.__file__).resolve())
        p = subprocess.run([sys.executable, script, "show", "--json"], cwd=str(self.w),
                           capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        out = json.loads(p.stdout)
        self.assertEqual(sorted(path for path, _r in out["items"]), [rm(ALPHA), rm(BETA)])
        for args in (["--json", "--tasks"], ["--json", rm(ALPHA)], ["--json", rm(ALPHA), "A1"]):
            p = subprocess.run([sys.executable, script, "show", *args], cwd=str(self.w),
                               capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 2, (args, p.stdout, p.stderr))


class ShowJsonFailure(unittest.TestCase):
    def test_crash_still_rc0_with_reason(self):           # 계산이 죽어도 rc 0 이고 사유가 출력에 있다
        buf = io.StringIO()
        with mock.patch.object(cp, "atlas", side_effect=RuntimeError("터짐")), contextlib.redirect_stdout(buf):
            rc = cp.main(["show", "--json"])
        out = json.loads(buf.getvalue())
        self.assertEqual(rc, 0)
        self.assertEqual((out["items"], out["top"]), ([], None))
        self.assertIn("내부 오류(RuntimeError: 터짐)", out["select_error"])


class AtlasOutsideRepo(unittest.TestCase):
    def test_not_a_repo_gives_no_top_and_no_items(self):
        with tempfile.TemporaryDirectory() as d:
            ceiling = {"GIT_CEILING_DIRECTORIES": str(Path(d).resolve().parent)}   # 임시 폴더가 어느 레포 안에 있어도 그 위를 찾지 않는다
            with mock.patch.dict(os.environ, ceiling):
                self.assertIsNone(cp.open_repo(d, cp.Deadline(cp.SHOW_BUDGET)))   # 양성 대조: 정말 레포 밖이다
                got = cp.atlas(d, cp.Deadline(cp.SHOW_BUDGET))
        self.assertIsNone(got["top"])
        self.assertEqual(got["items"], [])


if __name__ == "__main__":
    unittest.main()
