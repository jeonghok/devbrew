#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""deferral.py — 미룸 답 줄 · 넘김 확인 줄 · 끝내기 관문(single-spec-conductor AC10 · AC12).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_deferral.py
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import deferral  # noqa: E402
import roadmap_model as M  # noqa: E402
import team_files as TF  # noqa: E402
import test_conductor_ledger as TCL  # noqa: E402 — 임시 레포(Repo)와 team 과제 폴더(team_tree)


KEY = "2e6f29cc"   # printf 'E1\ndocs/s.md\n항목 하나' | shasum -a 256 의 앞 8자 — 손으로 구했다
ODD = "`a.py` 의 갈래 · 둘째"
TABLE = ("# s\n\n## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|\n| 항목 하나 | 이유 | 버림 |\n"
         "| `a.py` 의 갈래 · 둘째 | 이유 | 새 에픽 |\n| 넘길 일 | 이유 | E2 |\n")
SPEC = TABLE + "\n## 지휘 기록\n\n- spec 승인 · 2026-12-22 · 「승인」\n"
OLD_HEAD = "---\nroadmap: %s\n---\n\n" % TCL.RM   # 옛 형식 로드맵을 가리키는 머리말
OLD = OLD_HEAD + SPEC
UNNAMED = (("머리말이 없음", ""), ("머리말에 roadmap: 이 없음", "---\ntype: report\n---\n\n"), ("roadmap: 값이 비었음", "---\nroadmap:\n---\n\n"))
DROP_LINE = "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다」"


def row(state, giver="E1", recv="E2", old=False, item="항목 하나", reason="이유"):
    return {"state": state, "giver": giver, "receiver": recv, "item": item, "reason": reason,
            "basis": "근거", "spec": "docs/s.md", "old": old, "bundle": None}


def block(**more):
    return dict({"id": "E2", "kind": "bundle", "stage": "머지됨", "reason": "", "specs": [], "extras": {}}, **more)


def verdict(handoffs, **more):
    rep = {"handoffs": handoffs, "unknown_reasons": [], "format_errors": [], "blocks": []}
    rep.update(more)
    return deferral.finish_verdict(rep)


class Verdict(unittest.TestCase):
    def test_no_handoffs(self):
        self.assertEqual(verdict([]), (0, ["finish-check: DONE"]))

    def test_blocking_states(self):
        for state in ("받는 곳 없음", "새 에픽 기다림", "열림", "처리됨"):
            with self.subTest(state):
                rc, lines = verdict([row(state)])
                self.assertEqual((rc, lines[0]), (1, "finish-check: OPEN 1"))
                self.assertEqual(len(lines), 2, lines)
                for word in (state, "E1", "E2", "항목 하나", "근거"):
                    self.assertIn(word, lines[1])

    def test_finished_only(self):
        rc, lines = verdict([row("확인됨"), row("이슈", recv="#7")])
        self.assertEqual((rc, lines[0]), (0, "finish-check: DONE"))

    def test_old_pairs_do_not_block_and_are_counted_per_receiver(self):
        rc, lines = verdict([row("처리됨", old=True), row("처리됨", old=True), row("처리됨", recv="E3", old=True)])
        self.assertEqual((rc, lines[0]), (0, "finish-check: DONE"))
        self.assertEqual(len(lines), 3, lines)
        self.assertTrue("E2" in lines[1] and "2개" in lines[1], lines)
        self.assertTrue("E3" in lines[2] and "1개" in lines[2], lines)

    def test_only_merged_rows_are_counted_as_old(self):
        rc, lines = verdict([row("셀 수 없음", old=True), row("처리됨", old=True)])
        self.assertEqual(rc, 3)
        self.assertEqual([l for l in lines if "2개" in l], [])
        self.assertEqual(len([l for l in lines if "1개" in l]), 1, lines)

    def test_dropped_items_are_shown_with_the_reason(self):
        rc, lines = verdict([row("버림", recv="버림", reason="값이 없다")])
        self.assertEqual(rc, 0)
        self.assertTrue([l for l in lines if "항목 하나" in l and "값이 없다" in l], lines)

    def test_unread_is_unknown(self):
        gone = "E2 지휘 기록 읽기 불가 — x"
        cases = (("넘김 없음", dict(handoffs=None), ""),
                 ("사유", dict(handoffs=[], unknown_reasons=[gone]), gone),
                 ("사유가 넘김 없음보다 앞", dict(handoffs=None, unknown_reasons=[gone]), gone),
                 ("형식 깨짐", dict(handoffs=[], format_errors=["머리 없음"]), "머리 없음"),
                 ("셀 수 없음 + 열림", dict(handoffs=[row("열림"), row("셀 수 없음")]), "셀 수 없음"),
                 ("단계를 못 센 에픽", dict(handoffs=[], blocks=[block(stage="알 수 없음", reason="ref 를 읽지 못했다")]),
                  "ref 를 읽지 못했다"))
        for name, rep, why in cases:
            with self.subTest(name):
                rc, lines = verdict(**rep)
                self.assertEqual(rc, 3)
                self.assertTrue(lines[0].startswith("finish-check: UNKNOWN "), lines)
                self.assertIn(why, lines[0])

    def test_team_report_is_judged_by_its_rows(self):   # 새 형식의 보고도 남은 넘김 · 셀 수 없는 단계로만 가른다
        for name, want, rows, blocks in (("남은 넘김 없음", 0, [row("확인됨"), row("버림", recv="버림")], []),
                                         ("남은 넘김", 1, [row("열림")], []),
                                         ("단계를 못 센 에픽", 3, [row("열림")], [block(stage="알 수 없음", reason="ref 를 읽지 못했다")])):
            with self.subTest(name):
                self.assertEqual(verdict(rows, layout="team", blocks=blocks), verdict(rows, blocks=blocks))
                self.assertEqual(verdict(rows, layout="team", blocks=blocks)[0], want)

    def test_merged_epic_without_its_documents_is_unknown(self):   # 못 찾은 문서의 미룸 표에 무엇이 있었는지 모른다
        gone, kept = "docs/gone.md", "docs/kept.md"
        cases = (("묶음", block(), "E2 의 설계문서"),
                 ("브랜치", block(kind="branch"), "E2 의 설계문서"),
                 ("일부 머지", block(stage="일부 머지 1/2"), "E2 의 설계문서"),
                 ("산출물 하나도 없음", block(extras={"산출물": gone}), gone),
                 ("산출물 일부만 있음", block(specs=[kept], extras={"산출물": "%s · `%s`" % (kept, gone)}), gone))
        for name, b, why in cases:
            with self.subTest(name):
                rc, lines = verdict([], blocks=[b])
                self.assertEqual(rc, 3, lines)
                self.assertEqual(len(lines), 1, lines)
                self.assertIn("E2", lines[0])
                self.assertIn(why, lines[0])
                self.assertNotIn(kept, lines[0])

    def test_partly_merged_epic_says_where_the_document_was_looked_for(self):   # 거기 없다는 것만 안다 — 잃었다고 말하지 않는다
        kept, gone = "docs/a.md", "docs/b.md"
        tip = "0123456789abcdef0123456789abcdef01234567"
        states = [{"branch": "feature/one", "tip": "f" * 40, "merged": "PR #1"}, {"branch": "feature/two", "tip": tip, "merged": None}]
        at_tip = dict(read_tree="에픽 끝", tip=tip, branch_states=states)
        outputs = dict(specs=[kept], extras={"산출물": "%s · %s" % (kept, gone)})
        for name, more, there, absent in (
                ("남은 브랜치 끝", dict(outputs, **at_tip), (gone, "feature/two", tip[:8]), (kept, "feature/one")),
                ("남은 브랜치 끝 · 설계문서", at_tip, ("설계문서", "feature/two", tip[:8]), ("feature/one",)),
                ("브랜치 이름을 모른다", dict(outputs, **dict(at_tip, branch_states=[])), (gone, "에픽 끝", tip[:8]), ()),
                ("기본 브랜치", dict(outputs, read_tree="기본 브랜치", tip=None, branch_states=[]), (gone, "기본 브랜치"), ("에픽 끝",)),
                ("읽은 자리가 보고에 없다", outputs, (gone,), ("기본 브랜치", "에픽 끝", "None"))):
            with self.subTest(name):
                rc, lines = verdict([], blocks=[block(stage="일부 머지 1/2", **more)])
                self.assertEqual((rc, len(lines)), (3, 1), lines)
                for word in ("E2",) + there:
                    self.assertIn(word, lines[0])
                for word in ("잃",) + absent:
                    self.assertNotIn(word, lines[0])
        for stage in ("머지됨", "끝남"):   # 다 머지된 에픽에서 없는 산출물은 읽지 못한 미룸 표다
            with self.subTest(stage):
                rc, lines = verdict([], blocks=[block(stage=stage, read_tree="기본 브랜치", tip=None, **outputs)])
                self.assertEqual(rc, 3)
                self.assertIn("미룸 표를 읽지 못했다", lines[0])

    def test_epics_with_nothing_missing_are_not_unknown(self):
        kept = ["docs/a.md", "docs/b.md"]
        for name, b in (("결정 에픽은 설계문서가 없다", block(kind="decision", stage="끝남")),
                        ("설계문서가 있다", block(specs=["docs/s.md"])),
                        ("산출물이 모두 있다", block(specs=kept, extras={"산출물": "docs/a.md, `docs/b.md`"})),
                        ("머지 전", block(stage="준비"))):
            with self.subTest(name):
                self.assertEqual(verdict([], blocks=[b]), (0, ["finish-check: DONE"]))

    def test_output_names_with_a_separator_inside(self):   # 하위 목록으로 적은 칸은 보고에서 한 줄로 합쳐져 있다
        listed = ["a.md,b.md", "a.md", "b.md"]
        for name, items, missing in (("쉼표 이름이 있다", ["docs/a, b.md"], []),
                                     ("백틱을 두른 쉼표 이름이 있다", ["`docs/a, b.md`"], []),
                                     ("가운뎃점 이름이 있다", ["docs/a · b.md", "docs/c.md"], []),
                                     ("모두 있다", listed, []),
                                     ("쉼표 이름만 없다", listed, ["a.md,b.md"]),
                                     ("쉼표 이름의 앞 조각과 같은 이름만 없다", listed, ["a.md"]),
                                     ("쉼표 이름의 뒤 조각과 같은 이름만 없다", listed, ["b.md"]),
                                     ("한 줄에 같은 이름이 두 번", ["a.md", "a.md"], [])):
            with self.subTest(name):
                there = [i.strip("`") for i in items if i not in missing]
                rc, lines = verdict([], blocks=[block(specs=there, extras={"산출물": M.field_text(items)})])
                self.assertEqual(rc, 3 if missing else 0, lines)
                for gone in missing:
                    if "," not in gone:
                        self.assertTrue(lines[0].endswith(" — " + gone), lines)

    def test_uncounted_stage_says_the_stage_was_not_read(self):   # 넘김을 못 읽었다고 말하지 않는다 — 못 센 것은 단계다
        _rc, lines = verdict([], blocks=[block(stage="알 수 없음", reason="ref 를 읽지 못했다")])
        self.assertIn("E2 의 단계", lines[0])
        self.assertNotIn("넘김", lines[0])

    def test_unknown_still_shows_every_reason_and_the_blocking_rows(self):
        _rc, lines = verdict([row("열림", item="남은 일")], unknown_reasons=["첫째", "둘째"])
        self.assertEqual(lines[0], "finish-check: UNKNOWN 첫째")
        self.assertTrue([l for l in lines[1:] if "둘째" in l], lines)
        self.assertTrue([l for l in lines[1:] if "남은 일" in l], lines)


class Docs(TCL.Repo):
    def setUp(self):
        super().setUp()
        (self.w / "docs").mkdir()
        self.spec = self.doc("s.md", OLD)

    def doc(self, name, text):
        path = self.w / "docs" / name
        path.write_text(text, encoding="utf-8")
        return path

    def answer(self, *more, item="항목 하나", to="버림", spec=None, date="2026-12-23", choice="버린다", giver="E1"):
        return self.cli("defer-answer", "--spec", str(spec or self.spec), "--giver", giver, "--item", item, "--to", to,
                        "--date", date, "--choice", choice, *more)

    def team(self):
        """team 과제 E1 · E2 의 (INTENT.md, design.md) 넷 — 두 design.md 의 글은 SPEC 이다."""
        intent, design = TCL.team_tree(self)
        job = intent.parent.parent / "E2"
        job.mkdir()
        other = job / intent.name
        other.write_text(intent.read_text(encoding="utf-8").replace("job: E1", "job: E2"), encoding="utf-8")
        for path in (design, job / design.name):
            path.write_text(SPEC, encoding="utf-8")
        return intent, design, other, job / design.name

    def outputs(self, intent, broken="", **cells):
        """그 팀의 로드맵을 에픽 E1 · E2 · E3 으로 다시 쓴다 — cells 는 에픽마다의 `산출물` 칸 값, broken 은 형식을 깨는 줄. 로드맵의
        레포 상대경로를 돌려준다."""
        blocks = "".join("### %s — 가\n- 의도: 가\n- 범위:\n  - 한다: x\n  - 안 한다: y\n- 의존: 없음\n- 브랜치: feature/%s\n"
                         "- 묶음: jobs/%s/sources.md\n- 경로 예약: 없음\n%s\n"
                         % (e, e.lower(), e, "- 산출물: %s\n" % cells[e] if e in cells else "") for e in ("E1", "E2", "E3"))
        text = TCL.roadmap(blocks + broken).replace("type: roadmap\n", "type: roadmap\nlayout: team\n")
        self.assertEqual(bool(M.parse_roadmap(text)[4]), bool(broken))
        path = intent.parent.parent.parent / "roadmap.md"
        path.write_text(text, encoding="utf-8")
        return path.relative_to(self.w).as_posix()

    def named(self, roadmap, name="named.md"):
        """머리말 `roadmap:` 이 그 로드맵인, 과제 폴더 밖 문서 — (경로, 글)."""
        text = "---\nroadmap: %s\n---\n\n%s" % (roadmap, SPEC)
        return self.doc(name, text), text

    def inner(self, layout):
        """로드맵(E1 의 산출물이 docs/named.md)은 바깥 checkout 에만 있고 문서는 안쪽 worktree 에 있다 — 그 뒤 self.w 는 안쪽이다.
        문서의 (경로, 글)."""
        roadmap, out = "plan/late/roadmap.md", self.w / "plan/late"
        out.mkdir()
        text = (self.w / TCL.RM).read_text(encoding="utf-8")
        (out / "roadmap.md").write_text(text.replace("type: roadmap\n", "type: roadmap\n" + layout), encoding="utf-8")
        wt = self.w / ".claude/worktrees/a"
        TCL.sh(self.w, "worktree", "add", "-q", "-b", "feature/a", str(wt))
        self.assertFalse((wt / roadmap).exists())
        self.w = wt
        (wt / "docs").mkdir()
        return self.named(roadmap)

    def bare(self):
        """머리말이 없는, 과제 폴더 밖 문서 — 글은 SPEC 이다."""
        return self.doc("bare.md", SPEC)

    def key(self, path, item, giver="E1"):
        return M.handoff_key(giver, path.relative_to(self.w).as_posix(), item)

    def decisions(self, intent):
        return TF.decision_lines(intent.read_text(encoding="utf-8"))

    def files(self):
        """작업 폴더의 파일마다 바이트 — 남은 임시 파일도 보인다."""
        return {str(p.relative_to(self.w)): p.read_bytes() for p in self.w.rglob("*") if p.is_file() and ".git" not in p.parts}

    def refused(self, want, got, path=None, text=OLD):
        """그 종료 코드로 멈췄고 문서가 그대로다. 낸 글을 돌려준다."""
        self.assertEqual(got[0], want, got[1])
        self.assertEqual((path or self.spec).read_text(encoding="utf-8"), text)
        return got[1]


class DeferAnswer(Docs):
    def test_drop_is_written_once(self):
        for _again in range(2):
            rc, out = self.answer()
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.spec.read_text(encoding="utf-8"), OLD + DROP_LINE + "\n")

    def test_makes_the_record_section_when_missing(self):
        self.spec.write_text(OLD_HEAD + TABLE, encoding="utf-8")
        rc, out = self.answer()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.spec.read_text(encoding="utf-8"), OLD_HEAD + TABLE + "\n## 지휘 기록\n\n" + DROP_LINE + "\n")

    def test_new_epic_answer_reads_back_as_the_same_bundle(self):
        rc, out = self.answer("--bundle", "정리 묶음", item=ODD, to="새 에픽", choice="새 에픽으로")
        self.assertEqual(rc, 0, out)
        text = self.spec.read_text(encoding="utf-8")
        self.assertIn(" · 새 에픽 정리 묶음 · 「새 에픽으로」\n", text)
        self.assertEqual(M.answers(text), {M.handoff_key("E1", "docs/s.md", ODD): ["새 에픽 정리 묶음"]})

    def test_going_back_to_an_earlier_bundle_is_read_as_the_last_answer(self):
        for name in ("가 묶음", "나 묶음", "가 묶음", "가 묶음"):   # 끝의 되풀이는 줄을 더하지 않는다
            rc, out = self.answer("--bundle", name, item=ODD, to="새 에픽", choice="새 에픽으로")
            self.assertEqual(rc, 0, out)
        got = M.answers(self.spec.read_text(encoding="utf-8"))[M.handoff_key("E1", "docs/s.md", ODD)]
        self.assertEqual(got, ["새 에픽 가 묶음", "새 에픽 나 묶음", "새 에픽 가 묶음"])

    def test_not_written_when_the_table_disagrees(self):
        self.refused(1, self.answer(item="항목 하나."))
        out = self.refused(1, self.answer(item="넘길 일"))
        self.assertIn("E2", out)      # 칸에 적힌 받는 곳을 말한다
        twice = OLD.replace("| 항목 하나 | 이유 | 버림 |\n", "| 항목 하나 | 이유 | 버림 |\n| 항목 하나 | 둘째 | E2 |\n")
        self.spec.write_text(twice, encoding="utf-8")
        self.assertIn("항목 글", self.refused(1, self.answer(), text=twice))

    def test_usage_errors(self):
        new = dict(item=ODD, to="새 에픽")
        for name, got in (("묶음 이름 없음", self.answer(**new)),
                          ("버림에 묶음 이름", self.answer("--bundle", "정리")),
                          ("묶음 이름이 버림", self.answer("--bundle", "버림", **new)),
                          ("잘려 읽히는 묶음 이름", self.answer("--bundle", "정리 · 「둘」 묶음", **new)),
                          ("날짜 꼴", self.answer(date="2026-12-32")),
                          ("준 에픽이 번호 꼴이 아님", self.answer(giver="에픽 하나")),
                          ("고른 글 없음", self.answer(choice="")),
                          ("줄 나눔 글자", self.answer(choice="버린\u2028다"))):
            with self.subTest(name):
                self.refused(2, got)

    def test_unreadable_documents(self):
        rc, _out = self.answer(spec=self.w / "docs/none.md")
        self.assertEqual(rc, 3)
        broken = OLD.replace("| 넘길 일 | 이유 | E2 |", "| 넘길 \\| 일 | 이유 | E2 |")   # 표 읽기가 칸 넷으로 센다
        self.spec.write_text(broken, encoding="utf-8")
        self.refused(3, self.answer(), text=broken)

    def test_team_answer_goes_to_the_job_file(self):
        intent, design, other, _ = self.team()
        before = other.read_bytes()
        for _again in range(2):   # 바로 이은 같은 답은 줄을 더하지 않는다
            rc, out = self.answer(spec=design)
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.decisions(intent), ["- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」" % self.key(design, "항목 하나")])
            self.assertIn(str(intent), out)
        self.assertEqual((design.read_text(encoding="utf-8"), other.read_bytes()), (SPEC, before))

    def test_team_answer_changed_back_is_read_as_the_last_one(self):
        intent, design, _other, _ = self.team()
        for to, more in (("버림", ()), ("새 에픽", ("--bundle", "정리")), ("버림", ())):
            design.write_text(SPEC.replace("| 항목 하나 | 이유 | 버림 |", "| 항목 하나 | 이유 | %s |" % to), encoding="utf-8")
            rc, out = self.answer(*more, to=to, spec=design)
            self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.decisions(intent)), 3)
        self.assertEqual(M.answers("\n".join(self.decisions(intent))),
                         {self.key(design, "항목 하나"): ["버림", "새 에픽 정리", "버림"]})

    def test_team_output_outside_the_job_folder(self):   # 과제 폴더 밖 산출물 — 로드맵이 형식을, --giver 가 과제를 말한다
        intent, _design, other, _ = self.team()
        roadmap = (intent.parent.parent.parent / "roadmap.md").relative_to(self.w).as_posix()
        doc, before = self.bare(), intent.read_bytes()
        rc, out = self.answer("--roadmap", roadmap, spec=doc, giver="E2")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.decisions(other), ["- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」" % self.key(doc, "항목 하나", "E2")])
        self.assertEqual((doc.read_text(encoding="utf-8"), intent.read_bytes()), (SPEC, before))

    def test_output_of_another_epic_is_refused(self):   # 적으면 준 에픽의 INTENT.md 에 아무도 찾지 않는 키가 남는다
        intent, _design, other, _ = self.team()
        doc, _text = self.named(intent.parent.parent.parent.joinpath("roadmap.md").relative_to(self.w).as_posix())
        rel = doc.relative_to(self.w).as_posix()
        for name, cells, writes in (("다른 에픽 하나의 산출물", dict(E2=rel), False),
                                    ("다른 에픽 둘의 산출물", dict(E2="docs/x.md, " + rel, E3="`%s`" % rel), False),
                                    ("준 에픽의 산출물", dict(E1=rel), True),
                                    ("준 에픽과 다른 에픽의 산출물", dict(E1=rel, E2=rel), True),
                                    ("어느 칸에도 없음", dict(E2="docs/x.md"), True),
                                    ("로드맵 형식이 깨짐", dict(E2=rel, broken="- 엉뚱\n"), True)):
            roadmap = self.outputs(intent, **cells)
            for how, more in (("--roadmap", ("--roadmap", roadmap)), ("문서의 roadmap:", ())):
                with self.subTest(name, how=how):
                    kept, before = intent.read_bytes(), self.files()
                    rc, out = self.answer(*more, spec=doc)
                    self.assertEqual(rc, 0 if writes else 2, out)
                    if writes:
                        self.assertEqual("확인하지 못했다" in out, rel not in cells.get("E1", ""), out)   # 견주지 못했으면 말한다
                        self.assertEqual(len(self.decisions(intent)), 1)
                        intent.write_bytes(kept)
                    else:
                        self.assertIn("E2", out)
                    self.assertEqual(self.files(), before)

    def test_team_roadmap_named_by_the_document_is_used(self):   # --roadmap 을 안 주어도 준 것과 같다
        intent, _design, _other, _ = self.team()
        doc, text = self.named(self.outputs(intent, E1="docs/named.md"))
        rc, out = self.answer(spec=doc)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.decisions(intent), ["- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」" % self.key(doc, "항목 하나")])
        self.assertEqual(doc.read_text(encoding="utf-8"), text)

    def test_roadmap_argument_wins_over_the_one_in_the_document(self):
        intent, _design, _other, _ = self.team()
        doc, text = self.named(self.outputs(intent, E2="docs/named.md"))   # 이 로드맵을 보면 2 로 멈춘다
        rc, out = self.answer("--roadmap", TCL.RM, spec=doc)
        self.assertEqual(rc, 0, out)
        self.assertEqual(doc.read_text(encoding="utf-8"), text + "- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」\n" % self.key(doc, "항목 하나"))

    def test_old_roadmap_named_by_the_document_keeps_the_record_in_the_design(self):
        doc, text = self.named(TCL.RM)
        rc, out = self.answer(spec=doc)
        line = "- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」" % self.key(doc, "항목 하나")
        self.assertEqual((rc, doc.read_text(encoding="utf-8")), (0, text + line + "\n"), out)
        self.assertEqual(out.strip(), "적었다(커밋은 리더가) — %s: %s" % (doc, line))   # 덧붙는 줄이 없다

    def test_unread_roadmap_named_by_the_document_writes_nothing(self):   # 형식을 모르면 어느 자리에 적을지 모른다
        (self.w / "plan/bad.md").write_bytes(b"\xff\xfe")
        for name in ("plan/none/roadmap.md", "plan/bad.md"):
            with self.subTest(name):
                doc, text = self.named(name)
                rc, out = self.answer(spec=doc)
                self.assertEqual(rc, 3, out)
                self.assertEqual(doc.read_text(encoding="utf-8"), text)
                self.assertIn(name, out)

    def test_old_roadmap_only_in_the_outer_checkout_is_read_there(self):   # 구현 대조가 로드맵을 찾는 자리와 같다
        doc, text = self.inner("")
        rc, out = self.answer(spec=doc)
        line = "- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」" % self.key(doc, "항목 하나")
        self.assertEqual((rc, doc.read_text(encoding="utf-8")), (0, text + line + "\n"), out)

    def test_roadmap_only_in_the_outer_checkout_that_is_not_old_writes_nothing(self):   # 안쪽에는 적을 INTENT.md 가 없다
        doc, text = self.inner("layout: team\n")
        self.refused(3, self.answer(spec=doc), path=doc, text=text)

    def test_old_roadmap_argument_keeps_the_record_in_the_design(self):
        doc = self.bare()
        rc, out = self.answer("--roadmap", TCL.RM, spec=doc)
        self.assertEqual(rc, 0, out)
        self.assertEqual(doc.read_text(encoding="utf-8"), SPEC + "- 미룸 답 · 2026-12-23 · %s · 버림 · 「버린다」\n" % self.key(doc, "항목 하나"))

    def test_document_of_an_unknown_roadmap_writes_nothing(self):   # 짝 — --roadmap 을 주면 적는 것은 위 테스트
        self.team()
        for name, head in UNNAMED:
            with self.subTest(name):
                doc = self.doc("bare.md", head + SPEC)
                before = self.files()
                rc, out = self.answer(spec=doc)
                self.assertEqual(rc, 3, out)
                self.assertIn("--roadmap", out)
                self.assertIn(str(doc), out)
                self.assertEqual(self.files(), before)

    def test_team_refusals_write_nothing(self):
        intent, design, other, _ = self.team()
        roadmap = (intent.parent.parent.parent / "roadmap.md").relative_to(self.w).as_posix()
        broken = other.read_text(encoding="utf-8").replace("## 결정 기록", "## 결정 기록 아님")
        other.write_text(broken, encoding="utf-8")
        before = self.files()
        for name, want, got in (("준 과제와 문서의 과제가 다름", 2, lambda: self.answer(spec=design, giver="E2")),
                                ("표에 없는 항목", 1, lambda: self.answer(spec=design, item="없는 일")),
                                ("받는 곳 칸이 다름", 1, lambda: self.answer(spec=design, item="넘길 일")),
                                ("결정 기록 칸을 못 읽음", 3, lambda: self.answer("--roadmap", roadmap, giver="E2")),
                                ("그 과제의 INTENT.md 가 없음", 3, lambda: self.answer("--roadmap", roadmap, giver="E9")),
                                ("로드맵이 없음", 3, lambda: self.answer("--roadmap", "plan/none/roadmap.md"))):
            with self.subTest(name):
                rc, out = got()
                self.assertEqual(rc, want, out)
                self.assertEqual(self.files(), before)

    def test_team_failed_write_leaves_the_files(self):
        from unittest import mock
        _intent, design, _other, _ = self.team()
        before = self.files()
        with mock.patch.object(TCL.L.os, "replace", side_effect=OSError("흉내")):
            self.assertEqual(self.answer(spec=design)[0], 3)
        self.assertEqual(self.files(), before)

    def test_document_of_another_checkout_is_refused(self):   # 레포 상대경로가 달라 상태 계산이 찾을 수 없는 키가 된다
        TCL.sh(self.w, "add", "docs")
        TCL.sh(self.w, "commit", "-qm", "docs")
        TCL.sh(self.w, "worktree", "add", "-q", "-b", "feature/a1", str(self.w / "wt"))
        self.assertIn("--root", self.refused(2, self.answer(spec=self.w / "wt/docs/s.md"), path=self.w / "wt/docs/s.md"))

    def test_record_line_cannot_write_an_answer(self):
        for line in (DROP_LINE, DROP_LINE[2:]):   # `- ` 가 없어도 record 가 붙여 쓴다
            with self.subTest(line):
                out = self.refused(2, self.cli("record", "--spec", str(self.spec), "--line", line))
                self.assertIn("defer-answer", out)

    def test_pending_rows_cannot_carry_an_answer(self):   # flush 가 쌓인 기록의 글을 지휘 기록에 그대로 옮긴다
        self.cli("claim", "--roadmap", TCL.RM, "--session", TCL.SID)
        for line in (DROP_LINE, DROP_LINE[2:]):
            with self.subTest(line):
                rc, out = self.cli("add", "--roadmap", TCL.RM, "--session", TCL.SID, "--section", "쌓인 기록",
                                   "--cells", "A1 · 지휘 기록 · " + line)
                self.assertEqual(rc, 2, out)
                self.assertIn("defer-answer", out)
        self.assertEqual(TCL.cs.load(TCL.L.mpath(self.w, TCL.RM), TCL.RM)["쌓인 기록"], [])


class HandoffConfirm(Docs):
    RECEIVED = "# r\n"

    def setUp(self):
        super().setUp()
        self.recv = self.doc("r.md", self.RECEIVED)

    def confirm(self, *more, item="넘길 일", basis="tests/t.py", spec=None, giver_spec=None, giver="E1"):
        return self.cli("handoff-confirm", "--spec", str(spec or self.recv), "--giver", giver,
                        "--giver-spec", str(giver_spec or self.spec), "--item", item, "--basis", basis, *more)

    def written(self, giver_doc):
        """옛 형식으로 적힌 받는 문서의 글."""
        return self.RECEIVED + "\n## 지휘 기록\n\n- 넘김 확인 · E1 · %s · tests/t.py\n" % self.key(giver_doc, "넘길 일")

    def test_written_once_in_the_receiver_document(self):
        for _again in range(2):
            rc, out = self.confirm()
            self.assertEqual(rc, 0, out)
        self.assertEqual(self.recv.read_text(encoding="utf-8"), self.RECEIVED + "\n## 지휘 기록\n\n- 넘김 확인 · E1 · %s · tests/t.py\n"
                         % M.handoff_key("E1", "docs/s.md", "넘길 일"))
        self.assertEqual(self.spec.read_text(encoding="utf-8"), OLD)

    def test_output_shows_the_receiver_cell_and_what_was_not_checked(self):   # 0 은 줄을 적었다는 뜻일 뿐이다 — 칸이 달라도 막지 않는다
        for item, cell in (("넘길 일", "E2"), ("항목 하나", "버림")):
            for _again in range(2):   # 이미 있어 쓰지 않을 때도 같다
                with self.subTest(item):
                    rc, out = self.confirm(item=item)
                    self.assertEqual(rc, 0, out)
                    last = out.strip().splitlines()[-1]
                    for word in (cell, "--giver", "--spec", "확인됨"):
                        self.assertIn(word, last)

    def test_same_text_twice_in_the_giver_table_is_refused(self):   # 적어도 어느 행에도 붙지 않아 「처리됨」 이 풀리지 않는다
        self.spec.write_text(OLD.replace("| 넘길 일 | 이유 | E2 |\n", "| 넘길 일 | 이유 | E2 |\n| 넘길 일 | 둘째 | E3 |\n"), encoding="utf-8")
        self.assertIn("항목 글", self.refused(1, self.confirm(), path=self.recv, text=self.RECEIVED))

    def test_giver_document_of_another_checkout_is_refused(self):
        TCL.sh(self.w, "add", "docs")
        TCL.sh(self.w, "commit", "-qm", "docs")
        TCL.sh(self.w, "worktree", "add", "-q", "-b", "feature/a1", str(self.w / "wt"))
        got = self.confirm(giver_spec=self.w / "wt/docs/s.md")
        self.assertIn("--root", self.refused(2, got, path=self.recv, text=self.RECEIVED))

    def test_team_line_goes_to_the_receiving_job_file(self):
        intent, design, other, other_design = self.team()
        want = ["- 넘김 확인 · E1 · %s · tests/t.py" % self.key(design, "넘길 일")]
        before = (intent.read_bytes(), design.read_bytes(), other_design.read_bytes())
        for spec in (other, other_design):   # 그 과제 폴더의 어느 파일을 주어도 같은 자리다. 같은 줄은 한 번
            rc, out = self.confirm(spec=spec, giver_spec=design)
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.decisions(other), want)
            last = out.strip().splitlines()[-1]   # 준 문서의 과제는 견줬으므로 확인하지 않았다고 말하지 않는다
            self.assertIn("--spec", last)
            self.assertNotIn("--giver", last)
        self.assertEqual((intent.read_bytes(), design.read_bytes(), other_design.read_bytes()), before)

    def test_team_line_without_a_place_or_a_giver_is_not_written(self):   # 짝 — 맞는 인자면 적는 것은 위 테스트, 옛 형식은 그 앞의 테스트들이 본다
        _intent, design, other, other_design = self.team()
        before = self.files()
        for name, word, args in (("--spec 이 과제 폴더 밖", "INTENT.md", dict(giver_spec=design)),
                                 ("준 문서가 다른 과제의 것", "--giver-spec", dict(giver_spec=other_design, spec=other)),
                                 ("준 에픽이 다른 과제", "--giver-spec", dict(giver="E2", giver_spec=design, spec=other))):
            with self.subTest(name):
                rc, out = self.confirm(**args)
                self.assertEqual(rc, 2, out)
                self.assertIn(word, out)
                self.assertEqual(self.files(), before)

    def test_output_of_another_epic_is_refused(self):
        intent, _design, other, _ = self.team()
        doc, rel, kept = self.bare(), "docs/bare.md", other.read_bytes()   # 받는 과제의 자리로 형식을 안다
        for name, cells, writes, seen in (("다른 에픽의 산출물", dict(E3=rel), False, None),
                                          ("준 에픽의 산출물", dict(E1=rel), True, True),
                                          ("어느 칸에도 없음", {}, True, False),
                                          ("로드맵 형식이 깨짐", dict(E3=rel, broken="- 엉뚱\n"), True, False)):
            with self.subTest(name):
                self.outputs(intent, **cells)
                before = self.files()
                rc, out = self.confirm(spec=other, giver_spec=doc)
                self.assertEqual(rc, 0 if writes else 2, out)
                if writes:
                    self.assertEqual(self.decisions(other), ["- 넘김 확인 · E1 · %s · tests/t.py" % self.key(doc, "넘길 일")])
                    self.assertEqual("--giver" in out.strip().splitlines()[-1], not seen)   # 견준 것을 확인하지 않았다고 말하지 않는다
                    other.write_bytes(kept)
                else:
                    self.assertIn("E3", out)
                self.assertEqual(self.files(), before)

    def test_giver_document_of_a_team_roadmap_needs_a_receiving_job(self):   # 두 문서가 모두 과제 폴더 밖이다
        intent, _design, other, _ = self.team()
        doc, _text = self.named(self.outputs(intent, E1="docs/named.md"))
        before = self.files()
        rc, out = self.confirm(giver_spec=doc)
        self.assertEqual(rc, 2, out)
        self.assertIn("INTENT.md", out)
        self.assertEqual(self.files(), before)
        rc, out = self.confirm(giver_spec=doc, spec=other)
        self.assertEqual((rc, len(self.decisions(other))), (0, 1), out)

    def test_giver_document_of_an_old_roadmap_is_as_before(self):
        doc, _text = self.named(TCL.RM)
        self.recv.write_text(self.RECEIVED, encoding="utf-8")
        rc, out = self.confirm(giver_spec=doc)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.recv.read_text(encoding="utf-8"), self.RECEIVED + "\n## 지휘 기록\n\n- 넘김 확인 · E1 · %s · tests/t.py\n"
                         % self.key(doc, "넘길 일"))
        self.assertEqual(len(out.strip().splitlines()), 2, out)

    def test_giver_document_of_a_roadmap_only_in_the_outer_checkout(self):
        doc, _text = self.inner("")
        recv = self.doc("r.md", self.RECEIVED)
        rc, out = self.confirm(giver_spec=doc, spec=recv)
        self.assertEqual((rc, recv.read_text(encoding="utf-8")), (0, self.RECEIVED + "\n## 지휘 기록\n\n- 넘김 확인 · E1 · %s · tests/t.py\n"
                                                                  % self.key(doc, "넘길 일")), out)

    def test_giver_document_of_an_unread_roadmap_writes_nothing(self):
        doc, _text = self.named("plan/none/roadmap.md")
        self.recv.write_text(self.RECEIVED, encoding="utf-8")
        rc, out = self.confirm(giver_spec=doc)
        self.assertEqual((rc, self.recv.read_text(encoding="utf-8")), (3, self.RECEIVED), out)
        self.assertIn("plan/none/roadmap.md", out)

    def test_refused(self):
        intent, design = TCL.team_tree(self)
        design.write_text(SPEC, encoding="utf-8")
        for want, got in ((1, self.confirm(item="넘길 일.")), (2, self.confirm(basis="")), (2, self.confirm(basis="가\n나")),
                          (2, self.confirm(giver="에픽 하나")),
                          (3, self.confirm(giver_spec=self.w / "docs/none.md")), (2, self.confirm(giver_spec=design))):
            self.refused(want, got, path=self.recv, text=self.RECEIVED)
        doc = self.bare()
        rc, out = self.confirm(spec=design, giver_spec=doc)   # 준 문서가 과제 폴더 밖이어도 받는 쪽이 과제 폴더 안이면 INTENT.md 에 적는다
        self.assertEqual((rc, design.read_text(encoding="utf-8")), (0, SPEC), out)
        self.assertEqual(self.decisions(intent), ["- 넘김 확인 · E1 · %s · tests/t.py" % self.key(doc, "넘길 일")])

    def test_giver_document_of_an_unknown_roadmap_writes_nothing(self):   # 두 문서가 모두 과제 폴더 밖이다. 짝 — --roadmap 을 준 아래 테스트들
        self.team()
        named, _text = self.named(TCL.RM)
        for name, head in UNNAMED:
            for recv in (self.recv, named):   # 보는 것은 준 문서의 roadmap: 이다
                with self.subTest(name, recv=recv.name):
                    doc = self.doc("bare.md", head + SPEC)
                    before = self.files()
                    rc, out = self.confirm(spec=recv, giver_spec=doc)
                    self.assertEqual(rc, 3, out)
                    self.assertIn("--roadmap", out)
                    self.assertIn(str(doc), out)
                    self.assertEqual(self.files(), before)

    def test_old_roadmap_argument_keeps_the_record_in_the_receiver_document(self):
        doc = self.bare()
        rc, out = self.confirm("--roadmap", TCL.RM, giver_spec=doc)
        self.assertEqual((rc, self.recv.read_text(encoding="utf-8")), (0, self.written(doc)), out)

    def test_team_roadmap_argument_needs_a_receiving_job(self):
        intent, _design, other, _ = self.team()
        doc, roadmap = self.bare(), self.outputs(intent, E1="docs/bare.md")
        before = self.files()
        rc, out = self.confirm("--roadmap", roadmap, giver_spec=doc)
        self.assertEqual(rc, 2, out)
        self.assertIn("INTENT.md", out)
        self.assertEqual(self.files(), before)
        rc, out = self.confirm("--roadmap", roadmap, giver_spec=doc, spec=other)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.decisions(other), ["- 넘김 확인 · E1 · %s · tests/t.py" % self.key(doc, "넘길 일")])

    def test_roadmap_argument_does_not_move_a_line_of_a_job_folder(self):   # 자리로 형식을 아는 문서 — defer-answer 와 같다
        _intent, design, other, _ = self.team()
        doc, kept = self.bare(), other.read_bytes()
        for giver_spec, spec, want in ((design, other, 0), (doc, other, 0), (design, self.recv, 2)):
            with self.subTest(giver_spec=giver_spec.name, spec=spec.name):
                before = self.files()
                rc, out = self.confirm("--roadmap", TCL.RM, giver_spec=giver_spec, spec=spec)
                self.assertEqual(rc, want, out)
                self.assertEqual(len(self.decisions(other)), 1 if want == 0 else 0)
                other.write_bytes(kept)
                self.assertEqual(self.files(), before)

    def test_unread_roadmap_argument_writes_nothing(self):
        (self.w / "plan/bad.md").write_bytes(b"\xff\xfe")
        (self.w / "plan/odd.md").write_text("---\ntype: roadmap\nlayout: 엉뚱\n---\n", encoding="utf-8")
        doc = self.bare()
        for name in ("plan/none/roadmap.md", "plan/bad.md", "plan/odd.md"):
            with self.subTest(name):
                before = self.files()
                rc, out = self.confirm("--roadmap", name, giver_spec=doc)
                self.assertEqual(rc, 3, out)
                self.assertIn(name, out)
                self.assertEqual(self.files(), before)

    def test_roadmap_argument_wins_over_the_one_in_the_giver_document(self):
        intent, _design, _other, _ = self.team()
        team = self.outputs(intent)
        for name in (team, "plan/none/roadmap.md"):   # 문서의 것을 보면 2 와 3 으로 멈춘다
            with self.subTest(name):
                doc, _text = self.named(name)
                self.recv.write_text(self.RECEIVED, encoding="utf-8")
                rc, out = self.confirm("--roadmap", TCL.RM, giver_spec=doc)
                self.assertEqual((rc, self.recv.read_text(encoding="utf-8")), (0, self.written(doc)), out)
        before = self.files()
        rc, out = self.confirm("--roadmap", team)   # 본 문서의 roadmap: 은 옛 형식이다
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.files(), before)


class FinishCheck(TCL.Repo):   # 넘김이 있는 로드맵으로 끝에서 끝을 도는 것은 test_roadmap_status.sh 다
    def test_reads_the_status_of_the_roadmap(self):
        rc, out = self.cli("finish-check", "--roadmap", TCL.RM)   # 이 픽스처의 로드맵은 없는 brief(b.md)를 가리킨다
        self.assertEqual(rc, 3, out)
        self.assertTrue(out.startswith("finish-check: UNKNOWN ") and "b.md" in out, out)
        self.assertEqual(self.cli("finish-check", "--roadmap", "plan/none/roadmap.md")[0], 3)


if __name__ == "__main__":
    unittest.main()
