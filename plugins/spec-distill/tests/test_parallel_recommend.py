#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""에픽 병렬 권장 — 공유 파일 설정 키 (뒤 과제가 클래스를 더한다).

Run (리포 루트에서): PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_parallel_recommend.py -v
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import repo_defaults as rd  # noqa: E402
import roadmap_status as rs  # noqa: E402
import control_plane as cp  # noqa: E402
import spec_review_bundle as sb  # noqa: E402
from roadmap_model import DEFAULT_REF  # noqa: E402

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "conductor-e2e"

DEFAULT = ("plugin.json", "CHANGELOG.md", "README.md")


def merged(roadmap=None, repo=None):
    return rd.merge_layers(roadmap, repo, "레포 설정@0123abcd" if repo is not None else None, [])


class SharedFilesSetting(unittest.TestCase):
    def test_absent_is_default(self):
        m = merged(repo={})
        self.assertEqual(m["values"]["shared_files"], DEFAULT)
        self.assertEqual(m["errors"], [])

    def test_value_is_parsed(self):
        m = merged(repo={"shared_files": "plugin.json, CHANGELOG.md, NOTICE"})
        self.assertEqual(m["values"]["shared_files"], ("plugin.json", "CHANGELOG.md", "NOTICE"))
        self.assertEqual(m["warnings"], [])

    def test_broken_values_fall_back_with_warning(self):
        for bad in ("", "a, , b", "a,", "docs/README.md, b"):
            m = merged(repo={"shared_files": bad})
            self.assertEqual(m["values"]["shared_files"], DEFAULT, bad)
            self.assertEqual(m["errors"], [], bad)
            self.assertTrue(any("shared_files" in w for w in m["warnings"]), bad)

    def test_roadmap_layer_is_ignored_with_warning(self):
        m = merged(roadmap={"shared_files": "X.md"}, repo={"shared_files": "Y.md"})
        self.assertEqual(m["errors"], [])
        self.assertEqual(m["values"]["shared_files"], ("Y.md",))
        self.assertTrue(any("shared_files" in w for w in m["warnings"]))

    def test_quoted_whole_value_with_hash(self):
        meta = rd.strict_frontmatter('---\nshared_files: "note #1.md, README.md"\n---\n', "repo")
        m = merged(repo=meta)
        self.assertEqual(m["values"]["shared_files"], ("note #1.md", "README.md"))

    def test_get_prints_comma_list(self):
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@e", GIT_COMMITTER_NAME="t",
                   GIT_COMMITTER_EMAIL="t@e", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)

        def git(cwd, *args):
            subprocess.run(["git", *args], cwd=cwd, env=env, check=True, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)

        with tempfile.TemporaryDirectory() as tmp:
            bare, repo = os.path.join(tmp, "origin.git"), os.path.join(tmp, "repo")
            git(tmp, "init", "--bare", "-b", "trunk", bare)
            git(tmp, "init", "-b", "trunk", repo)
            Path(repo, ".devbrew.md").write_text("---\nshared_files: a.md, b.md\n---\n", encoding="utf-8")
            git(repo, "add", ".devbrew.md")
            git(repo, "commit", "-m", "init")
            git(repo, "remote", "add", "origin", bare)
            git(repo, "push", "-u", "origin", "trunk")
            git(repo, "remote", "set-head", "origin", "--auto")
            proc = subprocess.run([sys.executable, str(SCRIPTS / "repo_defaults.py"), "get", "shared_files",
                                   "--root", repo], env=dict(env, PYTHONDONTWRITEBYTECODE="1"),
                                  capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout, "a.md, b.md\n")


def _blocks(a_res, b_res):
    return [{"id": "A", "deps": [], "reserved": a_res}, {"id": "B", "deps": [], "reserved": b_res}]


class Overlaps(unittest.TestCase):
    def test_folder_and_shared_file_either_order(self):
        for a, b in ((["plugins/x/"], ["plugins/x/README.md"]), (["plugins/x/README.md"], ["plugins/x/"])):
            self.assertEqual(rs.overlaps(_blocks(a, b)), [], (a, b))

    def test_two_folders_still_overlap(self):
        self.assertEqual([o["blocks"] for o in rs.overlaps(_blocks(["plugins/x/"], ["plugins/x/sub/"]))], [["A", "B"]])

    def test_names_argument(self):
        self.assertEqual(rs.overlaps(_blocks(["p/NOTICE"], ["p/NOTICE"]), names=("NOTICE",)), [])
        self.assertEqual(len(rs.overlaps(_blocks(["p/README.md"], ["p/README.md"]), names=("NOTICE",))), 1)


class RoadmapRepo(unittest.TestCase):
    """기본 브랜치가 trunk 인 임시 원격 + 클론. 뒤 과제의 테스트가 이어받는다."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="parrec-")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        PYTHONDONTWRITEBYTECODE="1")
        self.origin = os.path.join(self.tmp, "origin.git")
        self.w = os.path.join(self.tmp, "w")
        self.git(self.tmp, "init", "--bare", "-b", "trunk", self.origin)
        self.git(self.tmp, "init", "-b", "trunk", self.w)
        self.git(self.w, "remote", "add", "origin", self.origin)
        self.git(self.w, "checkout", "-B", "trunk")
        os.makedirs(os.path.join(self.w, "plan", "br"))
        for name in ("b.md", "b.audit.md"):
            shutil.copy(FIXTURE / name, os.path.join(self.w, "plan", "br", name))
        self.n = 0

    def git(self, cwd, *args):
        proc = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                               "-c", "commit.gpgsign=false", *args], cwd=cwd, env=self.env,
                              capture_output=True, text=True, encoding="utf-8")
        if proc.returncode != 0:
            raise AssertionError("git %s: %s" % (" ".join(args), proc.stderr))
        return proc.stdout

    def write(self, root, rel, text):
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        Path(path).write_text(text, encoding="utf-8")

    def roadmap(self, blocks, settings=None, front_extra=""):
        """blocks: (id, deps, reserved 글, ids). 빈 reserved 글은 「없음」."""
        head = ("---\ntype: roadmap\nsource_brief: plan/br/b.md\nspecs_dir: plan/specs/\n"
                "plans_dir: plan/plans/\n%s---\n\n# 버릴 로드맵\n\n## 에픽\n\n" % (front_extra + "\n" if front_extra else ""))
        body = ""
        for eid, deps, reserved, ids in blocks:
            body += ("### %s — 에픽\n- 의도: 한 바퀴\n- 범위:\n  - 한다: 일\n  - 안 한다: 화면\n"
                     "- 의존: %s\n- 브랜치: work/%s\n- 묶음: %s.md\n- 경로 예약: %s\n\n"
                     % (eid, ", ".join(deps) or "없음", eid.lower(), eid, reserved or "없음"))
            self.write(self.w, "plan/rm/%s.md" % eid,
                       "---\ntype: epic-bundle\nepic: %s\nroadmap: plan/rm/roadmap.md\nsource_brief: plan/br/b.md\n"
                       "ids: [%s]\n---\n\n# %s\n" % (eid, ", ".join(ids), eid))
        tail = ("## 지휘 절차\n\n이 로드맵은 리더가 이끈다.\n\n## 결정 기록\n\n## 재분해 이력\n\n- 없음\n\n"
                "## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 버릴 가정 — 근거 없음\n")
        self.write(self.w, "plan/rm/roadmap.md", head + body + tail)
        if settings is not None:
            self.write(self.w, ".devbrew.md", settings)
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-m", "로드맵")
        self.git(self.w, "push", "-u", "origin", "trunk")
        self.git(self.w, "remote", "set-head", "origin", "--auto")

    def start_design(self, epic, extra="", base="origin/HEAD", specs="plan/specs/"):
        path = os.path.join(self.tmp, epic)
        self.git(self.w, "worktree", "add", path, "-b", "work/" + epic.lower(), base)
        self.write(path, "%s%s-design.md" % (specs, epic),
                   "---\nsource_interview: plan/rm/%s.md\nroadmap: plan/rm/roadmap.md\n---\n\n# %s 설계\n\n"
                   "## Goals\n\n- %s 목표\n\n## 결정 기록\n%s\n" % (epic, epic, epic, extra))
        self.git(path, "add", "-A")
        self.git(path, "commit", "-m", "설계 " + epic)
        self.git(path, "push", "-u", "origin", "work/" + epic.lower())
        return path

    def merge(self, epic, squash=False):
        self.n += 1
        self.git(self.w, "checkout", "trunk")
        if squash:
            # 스쿼시 머지 — 기본 브랜치에 커밋 하나만 들고 브랜치 끝은 기본 브랜치의 조상이 아니다
            self.git(self.w, "merge", "--squash", "work/" + epic.lower())
            self.git(self.w, "commit", "-m", "%s (#%d)" % (epic, self.n))
        else:
            self.git(self.w, "merge", "--no-ff", "work/" + epic.lower(), "-m",
                     "Merge pull request #%d from o/work/%s" % (self.n, epic.lower()))
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")

    def status(self):
        proc = subprocess.run([sys.executable, str(SCRIPTS / "roadmap_status.py"), "--json", "plan/rm/roadmap.md"],
                              cwd=self.w, env=self.env, capture_output=True, text=True, encoding="utf-8")
        try:
            return json.loads(proc.stdout)
        except ValueError:
            raise AssertionError("roadmap_status.py 출력이 JSON 이 아니다: rc=%s stderr=%r stdout=%r"
                                 % (proc.returncode, proc.stderr, proc.stdout[:200]))


TWO = [("E1", [], "", ("C1", "S1", "OQ1")), ("E2", [], "", ("«e2e-k»", "K1"))]


class SharedOverlapInStatus(RoadmapRepo):
    def test_plain_fixture_is_clean(self):
        self.roadmap(TWO)
        r = self.status()
        self.assertEqual((r["format_errors"], r["unknown_reasons"], r["overlaps"]), ([], [], []))

    def test_shared_only_overlap_is_not_overlap(self):
        self.roadmap([("E1", [], "plugins/p/README.md, src/a.txt", ("C1", "S1", "OQ1")),
                      ("E2", [], "plugins/p/", ("«e2e-k»", "K1"))])
        self.assertEqual(self.status()["overlaps"], [])

    def test_real_overlap_still_reported(self):
        self.roadmap([("E1", [], "src/a.txt", ("C1", "S1", "OQ1")), ("E2", [], "src/", ("«e2e-k»", "K1"))])
        self.assertEqual([o["blocks"] for o in self.status()["overlaps"]], [["E1", "E2"]])

    def test_repo_setting_changes_shared_list(self):
        self.roadmap([("E1", [], "plugins/p/NOTICE", ("C1", "S1", "OQ1")),
                      ("E2", [], "plugins/p/NOTICE", ("«e2e-k»", "K1"))],
                     settings="---\nshared_files: NOTICE\n---\n")
        self.assertEqual(self.status()["overlaps"], [])

    def test_roadmap_layer_value_does_not_make_status_unknown(self):
        self.roadmap(TWO, front_extra="shared_files: X.md")
        r = self.status()
        self.assertEqual((r["format_errors"], r["unknown_reasons"]), ([], []))
        self.assertTrue(any("shared_files" in w for w in r["settings"]["warnings"]))


class ReservationNoteRespectsSharedList(RoadmapRepo):
    def _notes(self, settings):
        self.roadmap([("E1", [], "plugins/p/", ("C1", "S1", "OQ1")), ("E2", [], "src/b.txt", ("«e2e-k»", "K1"))],
                     settings=settings)
        path = self.start_design("E2")
        self.write(path, "plugins/p/NOTICE", "x\n")
        self.git(path, "add", "-A")
        self.git(path, "commit", "-m", "공지")
        self.git(path, "push", "origin", "work/e2")
        self.git(self.w, "fetch", "origin")
        return next(b for b in self.status()["blocks"] if b["id"] == "E2")["notes"]

    def test_listed_shared_file_gives_no_violation_note(self):
        notes = self._notes("---\nshared_files: NOTICE\n---\n")
        self.assertFalse(any("경로 예약 위반" in n for n in notes), notes)

    def test_without_setting_the_note_appears(self):
        notes = self._notes(None)
        self.assertTrue(any("경로 예약 위반" in n and "plugins/p/NOTICE" in n for n in notes), notes)


def _b(bid, stage, parallel=()):
    return {"id": bid, "stage": stage, "parallel": [{"id": p, "overlap": o} for p, o in parallel]}


class ParallelLineUnit(unittest.TestCase):
    def test_two_ready(self):
        self.assertEqual(cp.parallel_line([_b("R1", "준비", [("R2", [])]), _b("R2", "준비", [("R1", [])])]),
                         "동시에 갈 수 있는 준비 에픽: R1(함께: R2) · R2(함께: R1)")

    def test_filters(self):
        self.assertIsNone(cp.parallel_line([_b("R1", "준비", [("R2", ["x/"])]), _b("R2", "준비", [("R1", ["x/"])])]))
        self.assertIsNone(cp.parallel_line([_b("R1", "준비", [("R2", [])]), _b("R2", "대기", [("R1", [])])]))
        self.assertIsNone(cp.parallel_line([_b("R1", "준비", [("R2", [])]), _b("R2", "알 수 없음", [("R1", [])])]))
        self.assertIsNone(cp.parallel_line([_b("R1", "준비", [])]))
        self.assertIsNone(cp.parallel_line([_b("R1", "설계 중", [("R2", [])]), _b("R2", "설계 중", [("R1", [])])]))

    def test_in_progress_partner(self):
        self.assertEqual(cp.parallel_line([_b("R1", "구현 중", [("R2", [])]), _b("R2", "준비", [("R1", [])])]),
                         "동시에 갈 수 있는 준비 에픽: R2(함께: R1)")

    def test_tasks_output_appends_tabless_last_line(self):
        rep = {"exit": 0, "blocks": [dict(_b("R1", "준비", [("R2", [])]), title="가", task_status="pending"),
                                     dict(_b("R2", "준비", [("R1", [])]), title="나", task_status="pending")]}
        out, err, rc = cp.tasks_output([("rm.md", rep)])
        self.assertEqual(rc, 0)
        self.assertEqual(out[:2], ["R1 가 — 준비\tpending", "R2 나 — 준비\tpending"])
        self.assertEqual(out[2], "동시에 갈 수 있는 준비 에픽: R1(함께: R2) · R2(함께: R1)")
        self.assertNotIn("\t", out[2])


LINE = "동시에 갈 수 있는 준비 에픽: "


class ParallelLineInRepo(RoadmapRepo):
    def tasks(self):
        proc = subprocess.run([sys.executable, str(SCRIPTS / "control_plane.py"), "show", "--tasks",
                               "plan/rm/roadmap.md"], cwd=self.w, env=self.env, capture_output=True,
                              text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout.splitlines()

    def assert_only_last_tabless(self, lines, has_line):
        tabless = [l for l in lines if "\t" not in l]
        self.assertEqual(tabless, lines[-1:] if has_line else [])

    def test_two_ready_no_overlap(self):
        self.roadmap(TWO)
        lines = self.tasks()
        self.assertEqual(lines[-1], LINE + "E1(함께: E2) · E2(함께: E1)")
        self.assert_only_last_tabless(lines, True)

    def test_dependent_has_no_line(self):
        self.roadmap([("E1", [], "", ("C1", "S1", "OQ1")), ("E2", ["E1"], "", ("«e2e-k»", "K1"))])
        lines = self.tasks()
        self.assertIn("\t", lines[-1])
        self.assert_only_last_tabless(lines, False)

    def test_real_overlap_has_no_line(self):
        self.roadmap([("E1", [], "src/a.txt", ("C1", "S1", "OQ1")), ("E2", [], "src/a.txt", ("«e2e-k»", "K1"))])
        self.assert_only_last_tabless(self.tasks(), False)

    def test_shared_file_only_overlap_has_line(self):
        self.roadmap([("E1", [], "plugins/p/README.md", ("C1", "S1", "OQ1")),
                      ("E2", [], "plugins/p/", ("«e2e-k»", "K1"))])
        self.assertEqual(self.tasks()[-1], LINE + "E1(함께: E2) · E2(함께: E1)")

    def test_in_progress_partner(self):
        self.roadmap(TWO)
        self.start_design("E1", extra="\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n"
                                      "| C1 | 반영 | AC1 |\n| S1 | 반영 | AC1 |\n| OQ1 | 반영 | AC1 |\n")
        lines = self.tasks()
        self.assertEqual(lines[-1], LINE + "E2(함께: E1)")
        self.assert_only_last_tabless(lines, True)


class DecisionLines(unittest.TestCase):
    def test_three_forms(self):
        for line in ("- B1 · 결정 · 2026-10-25 · 사용자 — 「가」", "- U3 · 결정 · 나", "- D2.6 · r2 · adopt · x"):
            self.assertTrue(sb.DECISION_LINE_RE.match(line), line)

    def test_not_decision_lines(self):
        for line in ("  - D1.1 · r1 · adopt", "- D2 · 결정 · 가", "- docreview 계수 — x", "- B1 결정"):
            self.assertFalse(sb.DECISION_LINE_RE.match(line), line)


def _table(*ids):
    return ("\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n"
            + "".join("| %s | 반영 | AC1 |\n" % i for i in ids))


class NeighborDecisions(RoadmapRepo):
    E2_DEC = "- U1 · 결정 · 유\n- D1.1 · r1 · adopt · 디\n"

    def neighbors(self):
        return sb.neighbors(os.path.join(self.w, "plan", "rm", "E1.md"), str(self.w))

    def test_parallel_epic_with_design_doc(self):
        self.roadmap(TWO)
        self.start_design("E2", extra=self.E2_DEC + _table("«e2e-k»", "K1"))
        self.start_design("E1", extra=_table("C1", "S1", "OQ1"))
        lines = self.neighbors()
        self.assertTrue(any(l.startswith("  함께 진행 중: E2 ") for l in lines), lines)
        self.assertIn("    - U1 · 결정 · 유", lines)
        self.assertIn("    - D1.1 · r1 · adopt · 디", lines)

    def test_dependent_is_not_parallel(self):
        self.roadmap([("E1", [], "", ("C1", "S1", "OQ1")), ("E2", ["E1"], "", ("«e2e-k»", "K1"))])
        self.start_design("E2", extra=self.E2_DEC + _table("«e2e-k»", "K1"))
        self.start_design("E1", extra=_table("C1", "S1", "OQ1"))
        lines = self.neighbors()
        self.assertTrue(any(l.startswith("  이 에픽에 의존: E2 ") for l in lines), lines)
        self.assertFalse(any("함께 진행 중" in l for l in lines), lines)

    def test_format_error_roadmap_degrades_with_notice(self):
        self.roadmap(TWO)
        path = os.path.join(self.w, "plan", "rm", "roadmap.md")
        text = Path(path).read_text(encoding="utf-8")
        Path(path).write_text(text.replace("- 의존: 없음\n", "- 의존: 없음\n- 의존: 없음\n", 1), encoding="utf-8")
        self.git(self.w, "commit", "-am", "형식 깨뜨림")
        self.git(self.w, "push", "origin", "trunk")
        self.assertTrue(self.status()["format_errors"])
        lines = self.neighbors()
        self.assertTrue(any("로드맵 상태 검사 불가" in l or "보일 수 없다" in l for l in lines), lines)


THREE = [("E1", [], "", ("C1", "OQ1")), ("E2", [], "", ("«e2e-k»", "K1")), ("E3", [], "", ("S1",))]
E1_TABLE = _table("C1", "OQ1")
E2_TABLE = _table("«e2e-k»", "K1")
E2_HEAD = "### E2 plan/specs/E2-design.md(%s)"
E2_BODY = "- E2 목표"
UNVERIFIED = "설계 전 바탕인지 확인하지 못함"
COUNT_LINE = ("머지됨 · 끝남 에픽 %d개는 이 에픽 설계 전에 끝난 바탕인지 확인하지 못해 실었다 — "
              "머릿줄에 「설계 전 바탕인지 확인하지 못함」")
NONE_LINE = "함께 진행된 에픽 없음"
E1_ADDED = "\x00" + "c" * 40 + "\n\nA\ts/E1.md\n"   # 가짜 git 의 이력 — E1 설계문서를 더한 커밋


class IntentsBuildUnit(unittest.TestCase):
    """build 의 갈래 가운데 실제 git 픽스처로 만들기 번거로운 것 — 가짜 git."""

    def build(self, blocks, answers):
        import review_intents as ri

        def git_fn(*args):
            for prefix, ans in answers:
                if args[:len(prefix)] == prefix:
                    return ans
            return (1, "", "없음")
        return ri.build({"blocks": blocks}, "E1", "f" * 40, git_fn)

    def test_no_specs_falls_back_to_merge_base(self):
        text, warns = self.build([{"id": "E1", "stage": "구현 중", "specs": []}],
                                 [(("merge-base", DEFAULT_REF), (0, "a" * 40, ""))])
        first = "기준을 세울 수 없어 갈라진 점(merge-base)으로 쟀다 — E1 의 설계문서 · 산출물이 없다"
        self.assertEqual(text.splitlines()[:2], [first, NONE_LINE])
        self.assertEqual(warns, [first])

    def test_base_is_the_oldest_of_several_design_docs(self):
        newer, older = "a" * 40, "b" * 40   # git log 의 차례 — 새것 먼저
        log = "\x00%s\n\nA\ts/E1-two.md\n\x00%s\n\nA\ts/E1.md\n" % (newer, older)
        for specs in (["s/E1.md", "s/E1-two.md"], ["s/E1-two.md", "s/E1.md"]):
            text, warns = self.build([{"id": "E1", "stage": "구현 중", "specs": specs}], [(("log",), (0, log, ""))])
            self.assertIn(older[:8], text.splitlines()[0])
            self.assertNotIn(newer[:8], text)
            self.assertEqual(warns, [])

    def test_unreadable_unknown_and_docless(self):
        blocks = [{"id": "E1", "stage": "구현 중", "specs": ["s/E1.md"]},
                  {"id": "E2", "stage": "구현 중", "specs": ["s/E2.md"], "tip": "b" * 40},
                  {"id": "E3", "stage": "알 수 없음", "reason": "로드맵 형식 깨짐", "specs": []},
                  {"id": "E4", "stage": "설계 중", "specs": []}]
        text, warns = self.build(blocks, [(("log",), (0, E1_ADDED, "")),
                                          (("show",), (128, "", "fatal: 경로 없음\n둘째 줄"))])
        lines = text.splitlines()
        self.assertEqual(lines[0], "기준 커밋 cccccccc — E1 의 설계문서를 처음 더한 커밋")
        self.assertIn("### E2 s/E2.md(열림)", lines)
        self.assertIn("읽지 못함 — fatal: 경로 없음 둘째 줄", lines)
        self.assertIn("### E3(열림)", lines)
        self.assertIn("단계를 알 수 없다 — 로드맵 형식 깨짐", lines)
        self.assertIn("### E4(열림)", lines)
        self.assertIn("설계문서 없음", lines)
        self.assertEqual(len(warns), 2, warns)
        self.assertTrue(all("\n" not in w for w in warns), warns)

    def test_finished_epic_is_not_shown_as_open(self):
        blocks = [{"id": "E1", "stage": "구현 중", "specs": ["s/E1.md"]},
                  {"id": "E2", "stage": "끝남", "specs": ["s/E2.md"], "tip": "b" * 40},
                  {"id": "E3", "stage": "끝남", "kind": "decision", "specs": []}]
        text, _w = self.build(blocks, [(("log",), (0, E1_ADDED, "")), (("cat-file",), (0, "", "")),
                                       (("show", DEFAULT_REF + ":s/E2.md"), (0, "기본 브랜치의 글", "")),
                                       (("show",), (0, "브랜치 끝의 글", ""))])
        heads = [l for l in text.splitlines() if l.startswith("### ")]
        self.assertEqual([h.split("(")[0] for h in heads], ["### E2 s/E2.md", "### E3"])
        for h in heads:
            self.assertIn("(끝남", h)
            self.assertNotIn("열림", h)
        self.assertIn("기본 브랜치의 글", text)
        self.assertNotIn("브랜치 끝의 글", text)

    def test_first_parent_line_unreadable_keeps_partner(self):
        # 끝으로도 · 설계문서가 든 커밋으로도 확인하지 못했다 — 싣고, 머릿줄 표시와 첫 줄 영역의 개수로 알린다
        blocks = [{"id": "E1", "stage": "구현 중", "specs": ["s/E1.md"]},
                  {"id": "E2", "stage": "머지됨", "specs": ["s/E2.md"],
                   "branch_states": [{"branch": "w/e2", "tip": "b" * 40, "merged": "PR #1"}]}]
        text, warns = self.build(blocks, [(("log",), (0, E1_ADDED, "")), (("cat-file",), (0, "", "")),
                                          (("merge-base", "--is-ancestor"), (0, "", "")), (("show",), (0, "본문", "")),
                                          (("rev-list", "--first-parent"), (128, "", "fatal"))])
        lines = text.splitlines()
        self.assertIn("### E2 s/E2.md(머지됨 · %s)" % UNVERIFIED, lines)
        self.assertEqual(lines[1], COUNT_LINE % 1)
        self.assertEqual(warns, [COUNT_LINE % 1])

    def test_doc_entry_path_excludes_single_branch(self):
        # 끝의 진입 커밋을 못 읽어도 브랜치가 하나면 설계문서를 처음 더한 커밋(첫째 부모 줄)으로 잰다
        blocks = [{"id": "E1", "stage": "구현 중", "specs": ["s/E1.md"]},
                  {"id": "E2", "stage": "머지됨", "kind": "bundle", "specs": ["s/E2.md"],
                   "branch_states": [{"branch": "w/e2", "tip": "b" * 40, "merged": "PR #1"}]}]
        events = "\x00" + "d" * 40 + "\n\nA\ts/E2.md\n"
        answers = [(("log", "--first-parent"), (0, events, "")), (("log",), (0, E1_ADDED, "")),
                   (("cat-file",), (0, "", "")), (("merge-base", "--is-ancestor"), (0, "", "")),
                   (("rev-list", "--first-parent"), (128, "", "fatal"))]
        text, warns = self.build(blocks, answers)
        self.assertEqual(text.splitlines()[1], NONE_LINE)
        self.assertEqual(warns, [])
        # 같은 판정에 브랜치가 둘이면 설계문서 길을 쓰지 않는다(D2.2) — 확인하지 못함
        blocks[1]["branch_states"].append({"branch": "w/e2b", "tip": None, "merged": "PR #2"})
        text, _w = self.build(blocks, answers)
        self.assertIn("### E2 s/E2.md(머지됨 · %s)" % UNVERIFIED, text.splitlines())

    def test_doc_entry_after_base_is_included_unmarked(self):
        # 설계문서가 든 커밋이 기준 뒤면 함께 진행됐다고 확인된 것이다 — 표시 없이 「머지됨」
        blocks = [{"id": "E1", "stage": "구현 중", "specs": ["s/E1.md"]},
                  {"id": "E2", "stage": "머지됨", "kind": "bundle", "specs": ["s/E2.md"],
                   "branch_states": [{"branch": "w/e2", "tip": None, "merged": "PR #1"}]}]
        events = "\x00" + "d" * 40 + "\n\nA\ts/E2.md\n"
        text, warns = self.build(blocks, [(("log", "--first-parent"), (0, events, "")), (("log",), (0, E1_ADDED, "")),
                                          (("cat-file",), (0, "", "")), (("merge-base", "--is-ancestor"), (1, "", "")),
                                          (("show",), (0, "본문", ""))])
        self.assertIn("### E2 s/E2.md(머지됨)", text.splitlines())
        self.assertNotIn(UNVERIFIED, text)
        self.assertEqual(warns, [])


class IntentsPack(RoadmapRepo):
    """review-pack 의 intents.md — 함께 진행된 에픽의 설계문서 전문(설계 §5 · 결정 D2.2 · AC10)."""

    def setUp(self):
        super().setUp()
        self.roadmap(THREE)
        self.bin = os.path.join(self.tmp, "bin")   # git 만 있는 PATH — gh 를 뺀다
        os.makedirs(self.bin)
        os.symlink(shutil.which("git"), os.path.join(self.bin, "git"))
        self.k = 0

    def pack(self, epic):
        import contextlib
        import io
        import conductor_ledger as L
        self.k += 1
        out = Path(self.tmp) / ("pack-%d" % self.k)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = self.bin
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = L.main(["--root", self.w, "review-pack", "--roadmap", "plan/rm/roadmap.md", "--epic", epic,
                             "--branch", "work/" + epic.lower(), "--out", str(out)])
        finally:
            os.environ["PATH"] = old
        return rc, buf.getvalue(), out

    def intents(self, epic="E1", base_line=True):
        rc, stdout, out = self.pack(epic)
        self.assertEqual(rc, 0, stdout)
        readme = (out / "README.txt").read_text(encoding="utf-8").splitlines()
        self.assertTrue(any(l.startswith("intents.md — ") for l in readme), readme)
        self.assertTrue(any(l.startswith("intents.md — ") and ("· %s 표시)" % UNVERIFIED) in l for l in readme), readme)
        text = (out / "intents.md").read_text(encoding="utf-8")
        if base_line:
            self.assertTrue(text.startswith("기준 커밋 "), text[:200])
        return text, stdout

    def stage(self, epic):
        return next(b for b in self.status()["blocks"] if b["id"] == epic)["stage"]

    def design_then_merge_e2(self):
        e1 = self.start_design("E1", extra=E1_TABLE)
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2")
        return e1

    def test_merged_before_design_is_excluded(self):
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2")
        self.start_design("E1", extra=E1_TABLE)
        self.assertEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertNotIn("### E2", text)
        self.assertEqual(text.splitlines()[1], NONE_LINE)

    def test_merged_before_design_is_excluded_under_non_ascii_specs_dir(self):
        # 설계문서 폴더에 영어가 아닌 글자 · 빈칸이 있어도(git 의 core.quotePath 를 켠 레포) 이 에픽 설계 전에 끝난
        # 바탕은 뺀다 — git 이 낸 경로 글자가 따옴표 · 8진 이스케이프로 감싸이면 설계문서를 못 찾아 「확인하지 못함」 으로 실린다.
        specs = "plan/설계 문서/"
        rm = Path(self.w, "plan", "rm", "roadmap.md")
        rm.write_text(rm.read_text(encoding="utf-8").replace("specs_dir: plan/specs/", "specs_dir: " + specs), encoding="utf-8")
        self.git(self.w, "config", "core.quotePath", "true")
        self.git(self.w, "commit", "-qam", "설계문서 폴더")
        self.git(self.w, "push", "origin", "trunk")
        self.start_design("E2", extra=E2_TABLE, specs=specs)
        self.merge("E2")
        self.start_design("E1", extra=E1_TABLE, specs=specs)
        # 브랜치를 지워 끝으로는 재지 못하게 한다 — 설계문서를 처음 더한 커밋(git 이 낸 경로 글자)으로만 잰다
        self.git(self.w, "worktree", "remove", "--force", os.path.join(self.tmp, "E2"))
        self.git(self.w, "push", "origin", "--delete", "work/e2")
        self.git(self.w, "branch", "-D", "work/e2")
        self.git(self.w, "remote", "set-url", "origin", "https://github.com/o/r.git")
        self.assertEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertNotIn("### E2", text)
        self.assertEqual(text.splitlines()[1], NONE_LINE)

    def test_merged_after_design_is_included(self):
        self.design_then_merge_e2()
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "머지됨", text)
        self.assertIn(E2_BODY, text)

    def test_merging_trunk_does_not_move_base(self):
        e1 = self.design_then_merge_e2()
        self.git(e1, "merge", "--no-edit", "origin/trunk")
        self.git(e1, "push", "origin", "work/e1")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "머지됨", text)

    def test_deleted_branch_still_included(self):
        self.design_then_merge_e2()
        self.git(self.w, "worktree", "remove", "--force", os.path.join(self.tmp, "E2"))
        self.git(self.w, "push", "origin", "--delete", "work/e2")
        self.git(self.w, "branch", "-D", "work/e2")
        # 지운 브랜치의 머지는 머지 메시지의 `<owner>/<브랜치>` 로 판정된다 — owner 가 있는 origin 주소가 필요하다.
        # 이 뒤로는 받기 · 밀기가 없다(묶음은 로컬 ref 만 읽는다).
        self.git(self.w, "remote", "set-url", "origin", "https://github.com/o/r.git")
        self.assertEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "머지됨", text)
        self.assertIn(E2_BODY, text)

    def test_open_partner_and_ready_epic(self):
        self.start_design("E1", extra=E1_TABLE)
        self.start_design("E2", extra=E2_TABLE)
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "열림", text)
        self.assertIn(E2_BODY, text)
        self.assertNotIn("### E3", text)

    def test_stacked_branch_is_open(self):
        self.start_design("E2", extra=E2_TABLE)
        self.start_design("E1", extra=E1_TABLE, base="work/e2")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "열림", text)

    def test_stacked_then_merged_is_included(self):
        # E2 끝은 E1 기준의 조상이지만, 기본 브랜치에 든 것(머지 커밋)은 기준 뒤다 — 함께 진행됐다
        self.start_design("E2", extra=E2_TABLE)
        self.start_design("E1", extra=E1_TABLE, base="work/e2")
        self.merge("E2")
        self.assertEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "머지됨", text)

    def test_fast_forward_before_design_is_excluded(self):
        # 머지 커밋 없이 기본 브랜치 첫째 부모 줄에 든 끝 — 그 끝 자체가 기본 브랜치에 든 커밋이다
        self.start_design("E2", extra=E2_TABLE)
        self.git(self.w, "merge", "--ff-only", "work/e2")
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")
        self.start_design("E1", extra=E1_TABLE)
        # 상태 계산은 조상 관계만으로 머지됨을 내지 않는다(PR 캐시가 있을 때 머지됨) — 그 판정을 보고서에 얹어 build 를 직접 부른다
        import conductor_ledger as L
        import review_intents as ri
        report = self.status()
        e2 = next(b for b in report["blocks"] if b["id"] == "E2")
        e2["stage"] = "머지됨"
        for s in e2["branch_states"]:
            s["merged"] = "PR #1 머지됨"
        tip = self.git(self.w, "rev-parse", "work/e1").strip()
        text, _w = ri.build(report, "E1", tip, lambda *a: L.git(self.w, *a))
        self.assertNotIn("### E2", text)
        self.assertEqual(text.splitlines()[1], NONE_LINE)

    def test_fast_forward_not_judged_merged_is_included(self):
        # 같은 빨리 감기 — 상태 계산이 머지됨으로 보지 않으면 확인되지 않은 것이라 싣는다
        self.start_design("E2", extra=E2_TABLE)
        self.git(self.w, "merge", "--ff-only", "work/e2")
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")
        self.start_design("E1", extra=E1_TABLE)
        self.assertNotEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "열림", text)

    def test_merged_before_design_stays_excluded_after_trunk_moves(self):
        # 진입 커밋은 첫째 부모 줄에서 끝의 자손 가운데 가장 오래된 것이다 — 그 뒤 기본 브랜치가 더 가도 그대로
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2")
        self.start_design("E1", extra=E1_TABLE)
        self.write(self.w, "src/later.txt", "뒤\n")
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-m", "뒤 커밋")
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")
        text, _o = self.intents()
        self.assertNotIn("### E2", text)

    def test_stacked_then_more_work_merged_is_included(self):
        e2 = self.start_design("E2", extra=E2_TABLE)
        self.start_design("E1", extra=E1_TABLE, base="work/e2")
        self.write(e2, "src/e2.txt", "더\n")
        self.git(e2, "add", "-A")
        self.git(e2, "commit", "-m", "E2 더")
        self.git(e2, "push", "origin", "work/e2")
        self.merge("E2")
        text, _o = self.intents()
        self.assertIn(E2_HEAD % "머지됨", text)

    def test_renamed_spec_not_in_base_tree_is_included(self):
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2")
        self.start_design("E1", extra=E1_TABLE)
        self.git(self.w, "mv", "plan/specs/E2-design.md", "plan/specs/E2-design-v2.md")
        self.git(self.w, "commit", "-m", "이름 바꿈")
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")
        self.assertEqual(self.stage("E2"), "머지됨")
        text, _o = self.intents()
        self.assertIn("### E2 plan/specs/E2-design-v2.md(머지됨)", text)

    def forced_build(self, more_states=(), **e2_fields):
        """상태 계산은 PR 캐시 없이 스쿼시 머지를 머지됨으로 보지 않는다 — E2 를 머지됨으로 얹어 build 를 직접 부른다.
        more_states 는 E2 블록에 더할 브랜치 상태들, e2_fields 는 E2 블록에 덮을 칸(kind 등)."""
        import conductor_ledger as L
        import review_intents as ri
        report = self.status()
        e2 = next(b for b in report["blocks"] if b["id"] == "E2")
        e2.update(e2_fields)
        e2["stage"] = "머지됨"
        for s in e2["branch_states"]:
            s["merged"] = "PR #1 머지됨"
        e2["branch_states"] += list(more_states)
        e2["branches"] = e2["branches"] + [s["branch"] for s in more_states]
        tip = self.git(self.w, "rev-parse", "work/e1").strip()
        return ri.build(report, "E1", tip, lambda *a: L.git(self.w, *a))

    def test_squash_merged_before_design_is_excluded(self):
        # 스쿼시 머지는 브랜치 끝이 기본 브랜치에 없다 — 브랜치가 하나면 설계문서가 기본 브랜치에 든 커밋(그 머지)으로 잰다
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2", squash=True)
        self.start_design("E1", extra=E1_TABLE)
        text, warns = self.forced_build()
        self.assertNotIn("### E2", text)
        self.assertEqual(text.splitlines()[1], NONE_LINE)
        self.assertEqual(warns, [])

    def test_squash_merged_after_design_is_included(self):
        self.start_design("E1", extra=E1_TABLE)
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2", squash=True)
        text, warns = self.forced_build()
        self.assertIn(E2_HEAD % "머지됨", text)
        self.assertIn(E2_BODY, text)
        self.assertNotIn(UNVERIFIED, text)
        self.assertEqual(warns, [])

    def test_deleted_branch_merged_before_design_is_excluded(self):
        # 브랜치를 지웠어도(끝이 없다) 브랜치가 하나면 설계문서가 기본 브랜치에 든 커밋으로 잰다
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2")
        self.git(self.w, "worktree", "remove", "--force", os.path.join(self.tmp, "E2"))
        self.git(self.w, "push", "origin", "--delete", "work/e2")
        self.git(self.w, "branch", "-D", "work/e2")
        self.git(self.w, "fetch", "--prune", "origin")
        self.start_design("E1", extra=E1_TABLE)
        self.git(self.w, "remote", "set-url", "origin", "https://github.com/o/r.git")
        self.assertEqual(self.stage("E2"), "머지됨")
        e2 = next(b for b in self.status()["blocks"] if b["id"] == "E2")
        self.assertIsNone(e2["branch_states"][0]["tip"])
        text, _o = self.intents()
        self.assertNotIn("### E2", text)
        self.assertEqual(text.splitlines()[1], NONE_LINE)

    def doc_on_trunk_first(self, rel, src_branch=None, text="먼저 있던 글\n"):
        """rel 을 기본 브랜치에 직접 커밋한다 — src_branch 가 있으면 그 브랜치의 사본을."""
        self.git(self.w, "checkout", "trunk")
        if src_branch:
            self.git(self.w, "checkout", src_branch, "--", rel)
        else:
            self.write(self.w, rel, text)
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-m", "먼저 든 글 " + rel)
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")

    def impl_then_squash_e2(self, e2):
        self.write(e2, "impl/e2.txt", "구현\n")
        self.git(e2, "add", "-A")
        self.git(e2, "commit", "-m", "E2 구현")
        self.git(e2, "push", "origin", "work/e2")
        self.merge("E2", squash=True)

    def test_branch_kind_doc_already_on_trunk_is_marked(self):
        # 「브랜치 <설계문서 경로>」 블록은 이미 있던 설계문서를 가리킨다 — 문서가 든 커밋은 그 에픽의 머지가 아니다.
        # 문서가 기본 브랜치에 먼저 들고, 이 에픽 설계 뒤에 구현이 스쿼시 머지됐다 → 싣고 표시한다
        e2 = self.start_design("E2", extra=E2_TABLE)
        self.doc_on_trunk_first("plan/specs/E2-design.md", src_branch="work/e2")
        self.start_design("E1", extra=E1_TABLE)
        self.impl_then_squash_e2(e2)
        text, warns = self.forced_build(kind="branch")
        lines = text.splitlines()
        self.assertIn(E2_HEAD % ("머지됨 · " + UNVERIFIED), lines)
        self.assertEqual(lines[1], COUNT_LINE % 1)
        self.assertIn(COUNT_LINE % 1, warns)

    def test_artifact_field_pre_existing_file_is_marked(self):
        # 산출물 칸이 이미 있던 파일을 가리키는 묶음 에픽 — 같은 까닭으로 문서 길을 쓰지 않는다(실제 로드맵 칸으로)
        rm = os.path.join(self.w, "plan", "rm", "roadmap.md")
        text = Path(rm).read_text(encoding="utf-8")
        old = "- 묶음: E2.md\n"
        self.assertEqual(text.count(old), 1)
        Path(rm).write_text(text.replace(old, old + "- 산출물: plan/pre/E2-out.md\n"), encoding="utf-8")
        self.doc_on_trunk_first("plan/pre/E2-out.md")
        e2 = self.start_design("E2", extra=E2_TABLE)
        self.start_design("E1", extra=E1_TABLE)
        self.impl_then_squash_e2(e2)
        report_e2 = next(b for b in self.status()["blocks"] if b["id"] == "E2")
        self.assertEqual((report_e2["kind"], report_e2["extras"].get("산출물")), ("bundle", "plan/pre/E2-out.md"))
        text, warns = self.forced_build()
        lines = text.splitlines()
        self.assertIn("### E2 plan/pre/E2-out.md(머지됨 · %s)" % UNVERIFIED, lines)
        self.assertEqual(lines[1], COUNT_LINE % 1)

    def test_unverifiable_merged_is_marked_and_counted(self):
        # 브랜치가 둘이면 설계문서 길을 쓰지 않는다(D2.2) — 스쿼시라 끝으로도 확인하지 못해 싣고 머릿줄 · 첫 줄 영역에 알린다
        self.start_design("E2", extra=E2_TABLE)
        self.merge("E2", squash=True)
        self.start_design("E1", extra=E1_TABLE)
        text, warns = self.forced_build([{"branch": "work/e2b", "tip": None, "merged": "PR #2 머지됨"}])
        lines = text.splitlines()
        self.assertIn(E2_HEAD % ("머지됨 · " + UNVERIFIED), lines)
        self.assertNotIn(E2_HEAD % "머지됨", lines)
        self.assertIn(E2_BODY, text)
        self.assertEqual(lines[1], COUNT_LINE % 1)
        self.assertEqual(lines[2], "")
        self.assertIn(COUNT_LINE % 1, warns)

    def test_base_commit_follows_a_renamed_design_doc(self):
        e1 = os.path.join(self.tmp, "E1")

        def commit(msg):
            self.git(e1, "add", "-A")
            self.git(e1, "commit", "-m", msg)
            self.git(e1, "push", "origin", "work/e1")
            return self.git(e1, "rev-parse", "HEAD").strip()

        def base():
            return self.intents()[0].splitlines()[0].split()[2]
        body = "".join("같은 틀의 줄 %d\n" % i for i in range(40))
        # 같은 틀의 다른 문서가 먼저 있고, E1 의 설계문서는 그것을 베껴 더했다 — 베낀 원본의 커밋은 기준이 아니다
        self.doc_on_trunk_first("plan/specs/other-design.md", text="# 다른 문서\n\n" + body)
        self.start_design("E1", extra=E1_TABLE + "\n" + body)
        c1 = self.git(e1, "rev-parse", "HEAD").strip()
        self.assertEqual(base(), c1[:8])
        self.git(e1, "mv", "plan/specs/E1-design.md", "plan/specs/E1-design-v2.md")
        c2 = commit("이름 바꿈")
        self.assertNotEqual(c1, c2)
        self.assertEqual(base(), c1[:8])
        # 거꾸로, 뒤에 E1 의 설계문서를 베껴 더한 다른 문서의 커밋도 기준이 아니다
        text = Path(e1, "plan/specs/E1-design-v2.md").read_text(encoding="utf-8")
        self.write(e1, "plan/specs/third-design.md", text.split("---\n", 2)[2])
        commit("베낀 문서")
        self.assertEqual(base(), c1[:8])

    def test_none(self):
        self.start_design("E1", extra=E1_TABLE)
        text, _o = self.intents()
        self.assertEqual(text.splitlines()[1], NONE_LINE)
        self.assertNotIn("###", text)

    def test_status_failure_keeps_pack(self):
        self.start_design("E1", extra=E1_TABLE)
        path = os.path.join(self.w, "plan", "rm", "E3.md")
        Path(path).write_text(Path(path).read_text(encoding="utf-8").replace("epic: E3", "epic: EX"), encoding="utf-8")
        self.git(self.w, "commit", "-am", "묶음 깨뜨림")
        self.git(self.w, "push", "origin", "trunk")
        self.git(self.w, "fetch", "origin")
        text, stdout = self.intents(base_line=False)
        self.assertTrue(text.startswith("함께 진행된 에픽을 셀 수 없다 — "), text)
        self.assertIn("경고: 함께 진행된 에픽을 셀 수 없다", stdout)


if __name__ == "__main__":
    unittest.main()
