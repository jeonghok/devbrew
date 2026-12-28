#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_status.py — STATUS 의 꼴 · 계산 · sync · waiting.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py
"""
from __future__ import annotations

import contextlib
import datetime
import os
import socket
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import ALPHA, BETA, ENV, OTHER, SCRIPTS, SID, StateRepoCopy, block, rm, roadmap_text  # noqa: E402
sys.path.insert(0, str(SCRIPTS))  # 준비 모듈이 캐시에서 나오면 그쪽 insert 는 다시 돌지 않는다
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import conductor_status as CS  # noqa: E402
import leader_seat as LS  # noqa: E402
from state_path import state_root  # noqa: E402

KST = datetime.timezone(datetime.timedelta(hours=9))
T0 = datetime.datetime(2026, 11, 19, 2, 30, tzinfo=KST)


def at(minutes):
    return T0 + datetime.timedelta(minutes=minutes)


def cli(repo, *args):
    p = subprocess.run([sys.executable, str(SCRIPTS / "conductor_status.py"), "--root", str(repo), *args],
                       cwd=str(repo), env=ENV, capture_output=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


class StatusRepo(StateRepoCopy):
    def build(self):
        super().build()
        self.mdir = self.claim()
        CB.ensure(self.w, rm(ALPHA), SID)
        self.team = CB.team_of(self.w, rm(ALPHA))

    def machine(self, change):
        return L.update(self.w, rm(ALPHA), SID, change)

    def status_text(self):
        return CB.read(self.w, CB.local_tip(self.w, ALPHA), self.team.status)


class Shape(StatusRepo):
    def test_sections_order_and_empty_lines(self):
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        base = self.g("rev-parse", "origin/trunk")[:8]
        self.assertEqual(self.status_text(), (
            "# STATUS — 알파 — 로드맵\n\n- 로드맵: %s\n- 계산: 2026-11-19 02:30 +0900 · 기준 커밋 %s · 리더 세션 aaaa1111\n\n"
            "## 에픽\n- A1 가 · 나 · 준비 · 의존 완료 · 브랜치 없음\n- A2 다 · 준비 · 의존 완료 · 브랜치 없음\n\n"
            "## 열린 PR\n- 없음\n\n## 기다리는 질문\n- 없음\n\n## 작업\n- 없음\n\n"
            "## 안 올린 규칙 고침\n- 0줄\n") % (rm(ALPHA), base))

    def test_read_back_is_byte_equal_even_with_a_separator_in_the_title(self):
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        text = self.status_text()
        parsed = CS.parse_status(text)
        self.assertEqual(CS.render_status(parsed), text)
        self.assertEqual((parsed.roadmap, parsed.computed, parsed.session, len(parsed.base)), (rm(ALPHA), "2026-11-19 02:30 +0900", "aaaa1111", 8))
        self.assertEqual(len(parsed.sections["에픽"]), 2)                       # 제목의 ` · ` 가 줄을 가르지 않는다
        self.assertEqual(list(parsed.sections), list(CS.STATUS_SECTIONS))

    def test_other_shapes_are_refused(self):
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        good = self.status_text()
        for old, new in (("# STATUS — ", "# 현황 — "), ("- 계산: 2026-11-19 02:30 +0900", "- 계산: 2026-11-19 02:30"), ("## 열린 PR\n- 없음\n\n", ""),
                         ("- 계산: 2026-11-19 02:30 +0900", "- 계산: 2026-13-45 99:99 +9999"),          # 꼴은 맞고 달력에 없다
                         ("- 계산: 2026-11-19 02:30 +0900", "- 계산: ٢٠٢٦-11-19 02:30 +0900"),
                         ("## 작업\n- 없음", "## 작업\n없음"), ("## 작업", "## 작업함"), ("기준 커밋 ", "기준 "), ("- 0줄\n", "- 0줄\n\n## 덤\n- x\n")):
            bad = good.replace(old, new, 1)
            self.assertNotEqual(bad, good, old)
            with self.assertRaises(CS.StatusError, msg=old):
                CS.parse_status(bad)

    def test_material_fills_every_section(self):
        self.epic_branch("feature/a1", {"src/a.py": "x\n"})

        def change(d):
            d["PR"].append({"브랜치": "feature/a1", "번호": "#12", "상태": "열림", "확인한 때": "2026-11-19 02:00", "headRefOid": "a" * 40,
                            "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "-", "쓴 세션": SID})
            d["PR"].append({"브랜치": "chore/fix", "번호": "#13", "상태": "열림", "확인한 때": "2026-11-19 02:00", "headRefOid": "b" * 40,
                            "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "-", "쓴 세션": SID})
            d["PR"].append({"브랜치": "feature/old", "번호": "#9", "상태": "머지됨", "확인한 때": "2026-11-19 02:00", "headRefOid": "c" * 40,
                            "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "d" * 40, "쓴 세션": SID})
            d["살아 있는 agent"].append({"이름": "a1-plan", "에픽": "A1", "일": "계획", "worktree": "/w/a1", "보낸 때": "2026-11-19 01:54"})
            d["작업"].append({"종류": "계획", "이름": "A1 계획 1", "에픽": "A1", "단계": "쓰는 중", "담당": "a1-plan", "근거": "docs/p.md"})
            d["작업"].append({"종류": "수리", "이름": "정리", "에픽": "로드맵 밖", "단계": "대기", "담당": "없음", "근거": "x"})
            d["작업"].append({"종류": "구현", "이름": "끝난 일", "에픽": "A2", "단계": "끝", "담당": "없음", "근거": "y"})
        self.machine(change)
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        s = CS.parse_status(self.status_text()).sections
        self.assertEqual(s["열린 PR"], ["A1 · #12 · feature/a1", "로드맵 밖 · #13 · chore/fix"])
        self.assertEqual(s["작업"], ["계획 · A1 계획 1 · 담당자 1 · 2026-11-19 01:54 +0900", "수리 · 정리 · 담당자 0 · -"])
        self.assertTrue(s["에픽"][0].startswith("A1 가 · 나 · 설계 중"), s["에픽"])

    def test_what_must_not_ride_does_not(self):   # AC5 — 재료에 있어도 나오지 않는다
        from unittest import mock
        host = "Build-Host-77.local"

        def change(d):
            d["기다리는 질문"].append({"에픽": "A1", "기대는 일": "구현", "질문": "비밀 질문 본문 — 선택지 가 · 나"})
            d["작업"].append({"종류": "구현", "이름": "%s 에서 %s 고치기" % (host.upper(), self.w / "src/a.py"), "에픽": "A1", "단계": "구현 중",
                              "담당": "없음", "근거": str(self.w / "docs/p.md")})
        self.machine(change)
        with mock.patch.object(socket, "gethostname", return_value=host):   # 기계 이름은 쓸 때 묻는다 — import 때 굳히지 않는다
            CS.sync(self.w, rm(ALPHA), SID, now=T0)
        text = self.status_text()
        for leak in ("비밀 질문 본문", "선택지", str(self.w), "Build-Host-77", "BUILD-HOST-77", "build-host-77", str(Path.home()), SID):
            self.assertNotIn(leak, text, leak)
        self.assertIn("- 구현 · <기계> 에서 <경로> 고치기 · 담당자 0 · -\n", text)
        self.assertEqual(CS.scrub("see /opt/tools/bin/x and a/b and 1/2", self.w), "see <경로> and a/b and 1/2")
        with mock.patch.object(socket, "gethostname", return_value="dev.local"):   # 짧은 이름이 다른 낱말을 깨지 않는다(J18)
            self.assertEqual(CS.scrub("devbrew 의 dev 에서 DEV.local 로", self.w), "devbrew 의 <기계> 에서 <기계> 로")

    def test_rules_gap_counts_lines_on_one_side_only(self):   # J19 — 사본이 없으면 0
        self.assertEqual(CS.rules_gap(self.w, rm(ALPHA), CB.local_tip(self.w, ALPHA)), 0)
        self.put({self.team.rules: "- 규칙 하나\n- 규칙 둘\n"})
        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.rules: "- 규칙 하나\n- 규칙 셋\n- 규칙 넷\n"}, "규칙")
        self.assertEqual(CS.rules_gap(self.w, rm(ALPHA), CB.local_tip(self.w, ALPHA)), 3)   # 뺀 줄 1 + 더한 줄 2
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertIn("## 안 올린 규칙 고침\n- 3줄\n", self.status_text())

    @contextlib.contextmanager
    def unreadable_blob(self, commit):
        """그 커밋의 규칙 파일 blob 을 잠시 치운다 — 파일은 트리에 있고 git 이 읽지 못한다."""
        oid = self.g("rev-parse", "%s:%s" % (commit, self.team.rules))
        blob = self.w / ".git" / "objects" / oid[:2] / oid[2:]
        away = blob.with_name(blob.name + ".away")
        blob.rename(away)
        try:
            self.assertIsNone(CB.read(self.w, commit, self.team.rules))   # 양성 대조 — 정말 읽지 못한다
            yield
        finally:
            away.rename(blob)

    def test_rules_gap_without_a_default_branch_is_not_counted(self):
        """기본 브랜치를 찾지 못하면 견줄 정본을 모른다 — 사본의 줄 전부를 안 올린 고침으로 세지 않는다."""
        self.put({self.team.rules: "- 규칙 하나\n- 규칙 둘\n"})
        self.g("push", "-q", "origin", "trunk")
        no_copy = CB.local_tip(self.w, ALPHA)
        for body, count in (("- 규칙 하나\n- 규칙 둘\n", 0), ("- 규칙 하나\n", 1), ("", 2)):
            with self.subTest(body):
                self.g("remote", "set-head", "origin", "trunk")
                CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.rules: body}, "규칙")
                tip = CB.local_tip(self.w, ALPHA)
                self.assertEqual(CS.rules_gap(self.w, rm(ALPHA), tip), count)   # 양의 짝
                self.g("symbolic-ref", "-d", "refs/remotes/origin/HEAD")
                self.assertIsNone(CS.rules_gap(self.w, rm(ALPHA), tip))
                self.assertEqual(CS.rules_gap(self.w, rm(ALPHA), no_copy), 0)   # 사본이 없으면 견줄 것이 없다
                p = subprocess.run([sys.executable, str(SCRIPTS / "conductor_branch.py"), "--root", str(self.w), "delete",
                                    "--roadmap", rm(ALPHA), "--session", SID], cwd=str(self.w), env=ENV,
                                   capture_output=True, encoding="utf-8")
                self.assertRegex(p.stdout + p.stderr, r"안 올린 규칙 고침 (?!\d).*기본 브랜치")

    def test_unreadable_rules_copy_is_not_zero_unpushed_edits(self):
        self.put({self.team.rules: "- 규칙 하나\n"})
        self.g("push", "-q", "origin", "trunk")
        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.rules: "- 규칙 하나\n"}, "규칙")
        delete = ("conductor_branch.py", "delete")
        branch = ("conductor_branch.py", "rules-branch", "--branch", "chore/alpha-rules")

        def run(script, cmd, *more):
            p = subprocess.run([sys.executable, str(SCRIPTS / script), "--root", str(self.w), cmd, "--roadmap", rm(ALPHA),
                                "--session", SID, *more], cwd=str(self.w), env=ENV, capture_output=True, encoding="utf-8")
            return p.returncode, p.stdout + p.stderr

        def section(tip):
            status = CS.build_status(self.w, rm(ALPHA), SID, tip, now=T0)
            self.assertEqual(CS.parse_status(CS.render_status(status)), status)
            return status.sections[CS.STATUS_SECTIONS[-1]]

        tip = CB.local_tip(self.w, ALPHA)
        self.assertEqual((CS.rules_gap(self.w, rm(ALPHA), tip), section(tip)), (0, ["0줄"]))   # 양의 짝 — 사본이 정본과 같다
        self.assertIn("안 올린 규칙 고침 0줄", run(*delete)[1])
        rc, out = run(*branch)
        self.assertEqual(rc, 1, out)
        self.assertIn(LS.NOTHING, out)

        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.rules: "- 규칙 하나\n- 규칙 둘\n"}, "규칙")
        tip = CB.local_tip(self.w, ALPHA)
        for side, commit in (("사본", tip), ("정본", self.g("rev-parse", "origin/trunk"))):
            with self.subTest(side), self.unreadable_blob(commit):
                self.assertIsNone(CS.rules_gap(self.w, rm(ALPHA), tip))
                self.assertNotRegex(section(tip)[0], r"\d")
                rc, out = run(*delete)
                self.assertEqual(rc, 1, out)
                self.assertIn(CS.STATUS_SECTIONS[-1], out)                # 규칙 칸은 빠지지 않는다
                self.assertNotRegex(out, CS.STATUS_SECTIONS[-1] + r" \d")   # 수를 말하지 않는다
                self.assertIn("수를 센 끝: " + tip, out)
                if side == "사본":
                    rc, out = run(*branch)
                    self.assertEqual(rc, 3, out)
                    self.assertNotIn(LS.NOTHING, out)
                    self.assertIsNone(CB.branch_tip.resolve(self.w, "refs/heads/chore/alpha-rules"))


class Sync(StatusRepo):
    def test_same_material_differs_only_in_the_stamp_line(self):
        a = CS.render_status(CS.build_status(self.w, rm(ALPHA), SID, CB.local_tip(self.w, ALPHA), now=T0))
        b = CS.render_status(CS.build_status(self.w, rm(ALPHA), SID, CB.local_tip(self.w, ALPHA), now=at(5)))
        la, lb = a.splitlines(), b.splitlines()
        self.assertEqual([i for i, (x, y) in enumerate(zip(la, lb)) if x != y], [3])
        self.assertTrue(la[3].startswith("- 계산: "))

    def test_stamp_reads_both_words(self):   # 설계 §5 — 옛 기록의 낱말로 쓰인 계산 줄도 읽는다
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        text = self.status_text()
        old, new = "· 지휘 세션 aaaa1111\n", "· 리더 세션 aaaa1111\n"
        self.assertEqual(text.count(old) + text.count(new), 1)
        as_old = text.replace(new, old)
        self.assertEqual(CS.parse_status(as_old), CS.parse_status(as_old.replace(old, new)))

    def test_no_commit_when_nothing_but_the_stamp_changed_until_an_hour_passes(self):
        first = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        tip = CB.local_tip(self.w, ALPHA)
        again = CS.sync(self.w, rm(ALPHA), SID, now=at(59))
        self.assertEqual((first.wrote, again.wrote, CB.local_tip(self.w, ALPHA)), (True, False, tip))
        self.assertIn("달라진 것이 없다 — 쓰지 않았다", again.notes)
        self.assertFalse(CS.sync(self.w, rm(ALPHA), SID, now=at(60)).wrote)         # 꼭 한 시간은 아직 낡지 않았다
        late = CS.sync(self.w, rm(ALPHA), SID, now=at(61))
        self.assertTrue(late.wrote)
        self.assertIn("- 계산: 2026-11-19 03:31 +0900", self.status_text())
        self.machine(lambda d: d["작업"].append({"종류": "수리", "이름": "새 일", "에픽": "로드맵 밖", "단계": "대기", "담당": "없음", "근거": "x"}))
        self.assertTrue(CS.sync(self.w, rm(ALPHA), SID, now=at(62)).wrote)          # 양성 대조 — 재료가 달라지면 바로 쓴다

    def test_command_writes_pushes_and_leaves_the_checkout_alone(self):
        before = self.snap()
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.snap(), before)
        self.assertEqual(self.g("rev-parse", CB.ref_of(ALPHA), repo=self.o), CB.local_tip(self.w, ALPHA))
        self.assertRegex(self.status_text(), r"- 계산: \d{4}-\d{2}-\d{2} \d{2}:\d{2} [+-]\d{4} · 기준 커밋 [0-9a-f]{8} · 리더 세션 aaaa1111\n")
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", OTHER)
        self.assertEqual(rc, 5, out)

    def split(self):
        """다른 기계가 올린 커밋과 이 기계의 올리지 못한 커밋이 갈라진다. 갈라졌다는 사유를 낼 꼴로 돌려준다."""
        m2 = self.clone("m2")
        self.claim(repo=m2)
        CB.ensure(m2, rm(ALPHA), SID)
        CB.write(m2, rm(ALPHA), SID, lambda base: {self.team.path(CB.PENDING_FILE): "- A1 · 지휘 기록 · 저쪽 줄\n"}, "저쪽 쓰기")
        self.g("fetch", "-q", "origin", "+%s:refs/remotes/origin/conductor/%s" % (CB.ref_of(ALPHA), ALPHA))
        tip = CB.local_tip(self.w, ALPHA)
        self.g("update-ref", CB.ref_of(ALPHA), self.g("commit-tree", tip + "^{tree}", "-p", tip, "-m", "올리지 못한 내 커밋"), tip)
        seen, why = CB.seen_tip(self.w, ALPHA)
        self.assertIsNone(seen)   # 양성 대조 — 정말 갈라졌다
        return CB.visible(why)

    def test_a_split_that_sync_reconciled_is_not_reported(self):
        before = self.split()
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, CB.seen_tip(self.w, ALPHA)), (0, (CB.local_tip(self.w, ALPHA), None)), out)
        self.assertNotIn(before, out)

    def test_a_split_that_sync_could_not_reconcile_is_reported(self):
        self.split()
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", SID)
        seen, why = CB.seen_tip(self.w, ALPHA)
        self.assertEqual((rc, seen), (0, None), out)
        self.assertIn(CB.visible(why), out)

    def test_off_and_missing_branch(self):
        self.claim(BETA)
        rc, out = cli(self.w, "sync", "--roadmap", rm(BETA), "--session", SID)      # ensure 를 돌리지 않았다
        self.assertEqual(rc, 1, out)
        self.assertIn("ensure", out)
        tip = CB.local_tip(self.w, ALPHA)
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, CB.local_tip(self.w, ALPHA)), (0, tip), out)
        self.assertIn("상태 브랜치가 꺼져 있다", out)

    def test_another_session_writing_after_my_claim_is_told(self):   # 설계 §1 · R3 AC22
        marker = self.mdir / cs.MARKER
        cs.takeover(self.mdir, OTHER)
        CS.sync(self.w, rm(ALPHA), OTHER, now=at(0))                                 # 다른 세션이 쓴 현황
        cs.takeover(self.mdir, SID)
        os.utime(str(marker), (at(10).timestamp(), at(10).timestamp()))             # 내가 표지를 잡은 때 = +10분 — 그 현황은 그 앞이다
        quiet = CS.sync(self.w, rm(ALPHA), SID, now=at(90))
        self.assertFalse(any("다른 세션이 이 로드맵의 현황을 쓰고 있다" in n for n in quiet.notes), quiet.notes)
        cs.takeover(self.mdir, OTHER)
        CS.sync(self.w, rm(ALPHA), OTHER, now=at(200))                               # 다른 세션이 +200분에 또 썼다
        cs.takeover(self.mdir, SID)
        os.utime(str(marker), (at(10).timestamp(), at(10).timestamp()))             # 내 표지는 여전히 +10분 — 그 현황은 그 뒤다
        loud = CS.sync(self.w, rm(ALPHA), SID, now=at(300))
        self.assertTrue(any(n.startswith("다른 세션이 이 로드맵의 현황을 쓰고 있다") for n in loud.notes), loud.notes)
        self.assertTrue(loud.wrote)                                                  # 알리기만 한다 — 쓰기는 한다

    def other_machine_syncs(self, minutes):
        """둘째 클론(다른 기계)의 다른 세션이 같은 로드맵의 현황을 올린다. 이 기계는 그 뒤 받아 온다."""
        m2 = self.clone("m2")
        self.claim(repo=m2, session=OTHER)
        CB.ensure(m2, rm(ALPHA), OTHER)
        self.assertTrue(CS.sync(m2, rm(ALPHA), OTHER, now=at(minutes)).wrote)
        self.g("fetch", "-q", "origin")                                              # 지휘 순환의 걸음 1 이 받아 온다 — 로컬 끝은 그대로다
        self.assertNotEqual(CB.local_tip(self.w, ALPHA), self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA))

    def test_status_another_machine_pushed_after_my_claim_is_told(self):   # J21 — 두 기계 사이: 그 현황은 origin 추적 ref 에만 있다  # R3 AC22
        """뒤집으면 붉다 — 지금 STATUS 를 로컬 끝에서 읽으면 다른 기계가 올린 현황이 보이지 않아 알림이 나지 않는다."""
        marker = self.mdir / cs.MARKER
        os.utime(str(marker), (at(10).timestamp(), at(10).timestamp()))             # 내 표지는 +10분에 잡았다
        self.other_machine_syncs(200)                                                # 그 뒤 +200분에 다른 기계가 썼다
        loud = CS.sync(self.w, rm(ALPHA), SID, now=at(300))
        self.assertTrue(any(n.startswith("다른 세션이 이 로드맵의 현황을 쓰고 있다 — 세션 bbbb2222 · ") for n in loud.notes), loud.notes)
        self.assertTrue(loud.wrote)                                                  # 알리기만 한다
        self.assertEqual(self.g("rev-parse", CB.ref_of(ALPHA), repo=self.o), CB.local_tip(self.w, ALPHA))

    def test_status_another_machine_pushed_before_my_claim_is_not_told(self):  # R3 AC22
        marker = self.mdir / cs.MARKER
        self.other_machine_syncs(200)
        os.utime(str(marker), (at(250).timestamp(), at(250).timestamp()))           # 내 표지는 그 현황보다 뒤에 잡았다(넘겨받은 경우)
        quiet = CS.sync(self.w, rm(ALPHA), SID, now=at(300))
        self.assertFalse(any("다른 세션이 이 로드맵의 현황을 쓰고 있다" in n for n in quiet.notes), quiet.notes)
        self.assertTrue(quiet.wrote)

    def test_a_planted_letter_on_another_branch_cannot_stop_sync(self):   # 남이 심은 시각 하나로 sync 가 죽지 않는다
        self.claim(BETA)
        CB.ensure(self.w, rm(BETA), SID)
        beta = CB.team_of(self.w, rm(BETA))
        letter = "---\ntype: conductor-letter\nfrom: %s\nto: %s\nkind: 질문\nsent_at: 2026-13-45 99:99 +9999\n---\n글\n" % (BETA, ALPHA)
        CB.write(self.w, rm(BETA), SID, lambda base: {beta.inbox + "/" + ALPHA + "/2026-11-19-01.md": letter,
                                                     beta.path("received.md"): "- 꼴이 다른 받음 줄\n", beta.status: "깨진 현황\n"}, "심기")
        out = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertTrue(out.wrote)
        self.assertNotIn("## 편지", self.status_text())
        self.assertEqual(list(CS.parse_status(self.status_text()).sections), list(CS.STATUS_SECTIONS))

    def test_status_of_another_roadmap_file_in_the_same_folder_is_not_overwritten(self):   # J22
        other = "docs/superpowers/roadmaps/%s/second.md" % ALPHA
        forged = CS.render_status(CS.build_status(self.w, rm(ALPHA), SID, CB.local_tip(self.w, ALPHA), now=T0)._replace(roadmap=other))
        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.status: forged}, "심기")
        tip = CB.local_tip(self.w, ALPHA)
        rc, out = cli(self.w, "sync", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, CB.local_tip(self.w, ALPHA)), (3, tip), out)


class Scrub(StatusRepo):
    def test_a_private_path_in_the_middle_of_a_word_is_covered(self):   # 낱말 앞에 글자가 붙으면 `/` 로 시작하는 낱말 규칙이 못 본다
        for base in (str(self.w), str(self.w.resolve()), str(state_root(str(self.w))), str(Path.home())):
            out = CS.scrub("파일=%s/src/a.py 와 (%s)" % (base, base), self.w)
            self.assertNotIn(base, out)
            self.assertEqual(out.count("<경로>"), 2, out)
        self.assertEqual(CS.scrub("홈 ~/notes 끝", self.w), "홈 <경로> 끝")
        self.assertEqual(CS.scrub("줄\n바꿈\r끝\u2028x", self.w), "줄 바꿈 끝\\u2028x")

    def test_private_roots_live_in_the_status_module(self):   # AC7 — 상태 루트를 가리는 단언
        roots = CS.private_roots(self.w)
        for base in (str(self.w), str(self.w.resolve()), str(state_root(str(self.w))), str(Path.home())):
            self.assertIn(base, roots)
        self.assertEqual(CS.scrub("x=%s/a" % state_root(str(self.w)), self.w), "x=<경로>")

    def test_paths_glued_to_a_character_are_covered(self):   # AC5 — 앞 글자가 붙은 절대경로
        for text in ("(/var/folders/ab/cd)", "경로=/opt/tools/bin", "위치:/private/tmp/x", "(~/notes/a)",
                     "-/opt/tools/bin", "cd;/private/tmp/x", "->/var/folders/ab/cd", "“/opt/tools/bin", "—~/notes/a"):
            self.assertEqual(CS.scrub(text, self.w).count("<경로>"), 1, text)
            self.assertNotIn("/", CS.scrub(text, self.w).replace("<경로>", ""), text)
        self.assertEqual(CS.scrub("a/b 1/2 and/or", self.w), "a/b 1/2 and/or")   # 양성 대조 — 경로가 아닌 슬래시는 그대로다

    def test_only_a_word_starting_at_a_boundary_is_a_path(self):   # M26 · S4 — 한글 낱말 사이 · `./` 의 `/` 는 경로가 아니다
        self.assertEqual(CS.scrub("리더/담당자/일꾼 · ./a/b · /Users/x/y · ~/k/l · key=/p/q · /나의/폴더", self.w),
                         "리더/담당자/일꾼 · ./a/b · <경로> · <경로> · key=<경로> · <경로>")
        self.assertEqual(CS.scrub("x'/a/b'tail", self.w), "x'<경로>")   # 낱말 안 경계 뒤부터 낱말 끝까지 — 따옴표로 가르는 redact 만으로는 꼬리가 남는다

    def test_two_private_roots_in_one_word_cover_from_the_first(self):   # 한 낱말에 가릴 자리가 둘이면 앞쪽부터 가린다
        home, repo = str(Path.home()), str(self.w)
        text = "가%s/a가%s/b" % (home, repo)
        hits = {text.find(r) for r in CS.private_roots(self.w) if r in text}
        self.assertGreaterEqual(len(hits), 2, "전제: 두 자리가 같아 max 로 자르는 꼴과 가르지 못한다 — %r" % sorted(hits))
        out = CS.scrub(text, self.w)
        self.assertEqual(out, "가<경로>")
        self.assertNotIn(home, out)
        self.assertNotIn(repo, out)


class SessionNoticeAndTwoFiles(StatusRepo):
    def test_my_own_status_written_after_my_claim_is_not_told(self):
        marker = self.mdir / cs.MARKER
        os.utime(str(marker), (at(10).timestamp(), at(10).timestamp()))
        self.assertTrue(CS.sync(self.w, rm(ALPHA), SID, now=at(100)).wrote)
        again = CS.sync(self.w, rm(ALPHA), SID, now=at(200))
        self.assertFalse(any(CS.OTHER_SESSION in n for n in again.notes), again.notes)

    def test_two_roadmap_files_in_one_folder_are_never_mixed(self):
        second = "docs/superpowers/roadmaps/%s/second.md" % ALPHA
        self.put({second: roadmap_text("둘째 — 로드맵", block("Z1", "엉뚱", "feature/z1"))})
        with self.assertRaises(CB.BranchError) as ctx:
            CS.build_status(self.w, second, SID, CB.local_tip(self.w, ALPHA), now=T0)
        self.assertEqual(ctx.exception.rc, 3)
        mine = CS.build_status(self.w, rm(ALPHA), SID, CB.local_tip(self.w, ALPHA), now=T0)
        self.assertEqual((mine.title, mine.roadmap), ("알파 — 로드맵", rm(ALPHA)))
        self.assertTrue(all("엉뚱" not in line for line in mine.sections["에픽"]))


class WindowAndFloor(StatusRepo):
    def ask(self, via, session=SID):
        def change(d):
            d[cs.ASKING].append({"에픽": "A1", "종류": "계획 검토", "건 길": via, "언제부터": "2026-11-19 02:05 +0900", "세션": session})
        self.machine(change)

    def asking(self):
        return [(r["건 길"], r["세션"]) for r in L.load(self.w, rm(ALPHA))[cs.ASKING]]

    def test_window_rows_of_this_session_are_lowered_even_when_the_branch_is_off(self):   # J57
        self.ask(cs.ASK_VIA[0])
        self.ask(cs.ASK_VIA[1])
        self.ask(cs.ASK_VIA[0], OTHER)
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        out = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertIn("상태 브랜치가 꺼져 있다", out.notes[0])
        self.assertEqual(self.asking(), [(cs.ASK_VIA[1], SID), (cs.ASK_VIA[0], OTHER)])

    def test_lower_window_false_keeps_the_rows_and_a_non_holder_lowers_nothing(self):
        self.ask(cs.ASK_VIA[0])
        CS.sync(self.w, rm(ALPHA), SID, now=T0, lower_window=False)
        self.assertEqual(self.asking(), [(cs.ASK_VIA[0], SID)])
        with self.assertRaises(L.Fail) as ctx:
            CS.sync(self.w, rm(ALPHA), OTHER, now=T0)
        self.assertEqual(ctx.exception.rc, 5)
        self.assertEqual(self.asking(), [(cs.ASK_VIA[0], SID)])

    def test_waiting_lines_come_oldest_first_without_the_question(self):
        self.ask(cs.ASK_VIA[1])
        self.machine(lambda d: d[cs.ASKING].append({"에픽": "로드맵 밖", "종류": "머지", "건 길": cs.ASK_VIA[1],
                                                    "언제부터": "2026-11-19 01:00 +0900", "세션": SID}))
        CS.sync(self.w, rm(ALPHA), SID, now=T0, lower_window=False)
        self.assertEqual(CS.parse_status(self.status_text()).sections["기다리는 질문"],
                         ["로드맵 밖 · 머지 · 2026-11-19 01:00 +0900", "A1 · 계획 검토 · 2026-11-19 02:05 +0900"])

    def test_unreadable_previous_status_is_replaced_with_a_note(self):
        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.status: "손으로 고친 글\n"}, "심기")
        out = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertTrue(out.wrote)
        self.assertIn("앞의 STATUS 를 읽지 못해 새로 쓴다", out.notes)
        CS.parse_status(self.status_text())

    def test_old_status_with_a_letters_section_is_rewritten_once(self):   # AC18 — 옛 판이 쓴 현황판
        CS.sync(self.w, rm(ALPHA), SID, now=T0)
        new = self.status_text()
        old = new.replace("## 작업\n- 없음\n\n", "## 작업\n- 없음\n\n## 편지\n- 보낸 글 3 · 받은 글 2\n\n")
        self.assertNotEqual(old, new)
        CB.write(self.w, rm(ALPHA), SID, lambda base: {self.team.status: old}, "옛 현황판")
        out = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertTrue(out.wrote)
        self.assertIn("앞의 STATUS 를 읽지 못해 새로 쓴다", out.notes)
        self.assertEqual(self.status_text(), new)
        again = CS.sync(self.w, rm(ALPHA), SID, now=T0)
        self.assertFalse(again.wrote)
        self.assertNotIn("앞의 STATUS 를 읽지 못해 새로 쓴다", again.notes)


class Waiting(StatusRepo):
    def rows(self):
        return [(r["에픽"], r["종류"], r["건 길"], r["언제부터"], r["세션"]) for r in L.load(self.w, rm(ALPHA))[cs.ASKING]]

    def test_add_shows_in_status_and_the_next_sync_lowers_a_window_question(self):
        """뒤집으면 붉다 — sync 가 건 길을 보지 않고 다 내리면 아래 턴 끝 줄 단언이, 아무것도 내리지 않으면 첫 단언이 실패한다."""
        self.machine(lambda d: d["기다리는 질문"].append({"에픽": "A2", "기대는 일": "A1 구현", "질문": "미뤄 둔 질문"}))
        old_section = L.load(self.w, rm(ALPHA))["기다리는 질문"]
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(0))
        CS.waiting_add(self.w, rm(ALPHA), SID, "A2", "머지", "턴 끝", now=at(1))
        self.assertEqual(self.rows(), [("A1", "계획 검토", "질문 창", "2026-11-19 02:30 +0900", SID), ("A2", "머지", "턴 끝", "2026-11-19 02:31 +0900", SID)])
        self.assertIn("## 기다리는 질문\n- A1 · 계획 검토 · 2026-11-19 02:30 +0900\n- A2 · 머지 · 2026-11-19 02:31 +0900\n", self.status_text())
        CS.sync(self.w, rm(ALPHA), SID, now=at(5))                    # 그 세션이 다시 돌았다 — 질문 창 줄만 내려간다
        self.assertEqual([r[:2] for r in self.rows()], [("A2", "머지")])
        self.assertIn("## 기다리는 질문\n- A2 · 머지 · 2026-11-19 02:31 +0900\n", self.status_text())
        n, _ = CS.waiting_clear(self.w, rm(ALPHA), SID, "A2", now=at(6))
        self.assertEqual((n, self.rows()), (1, []))
        self.assertIn("## 기다리는 질문\n- 없음\n", self.status_text())
        self.assertEqual(L.load(self.w, rm(ALPHA))["기다리는 질문"], old_section)   # 옛 절은 바뀌지 않는다
        self.assertNotIn("미뤄 둔 질문", self.status_text())

    def test_add_does_not_lower_window_rows_of_its_own_sync(self):   # J14 — add 안의 STATUS 쓰기가 줄을 내리면 방금 올린 줄이 사라진다
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(0))
        self.assertEqual([r[:3] for r in self.rows()], [("A1", "계획 검토", "질문 창")])
        CS.waiting_clear(self.w, rm(ALPHA), SID, "A9", now=at(1))     # 내릴 줄이 없는 clear 도 질문 창 줄을 내리지 않는다
        self.assertEqual(len(self.rows()), 1)

    def test_a_window_question_of_another_session_stays(self):   # J14
        self.machine(lambda d: d[cs.ASKING].append({"에픽": "A1", "종류": "spec 승인", "건 길": "질문 창", "언제부터": "2026-11-19 01:00 +0900", "세션": OTHER}))
        CS.sync(self.w, rm(ALPHA), SID, now=at(0))
        self.assertEqual([r[4] for r in self.rows()], [OTHER])
        self.assertEqual(CS.waiting_clear(self.w, rm(ALPHA), SID, "A1", kind="머지", now=at(1))[0], 0)   # 종류가 다르면 내리지 않는다
        self.assertEqual(CS.waiting_clear(self.w, rm(ALPHA), SID, "A1", kind="spec 승인", now=at(2))[0], 1)

    def _lower_others_setup(self):
        row = {"에픽": "A1", "종류": "spec 승인", "건 길": "질문 창", "언제부터": "2026-11-19 01:00 +0900", "세션": OTHER}
        self.machine(lambda d: d[cs.ASKING].extend([
            row, dict(row, **{"에픽": "A2", "종류": "머지", "건 길": "턴 끝"}), dict(row, **{"에픽": "A3", "세션": SID})]))
        return row

    def test_lower_others_takes_only_window_rows_of_other_sessions(self):
        row = self._lower_others_setup()
        gone = CS.lower_others(self.w, rm(ALPHA), SID)
        self.assertEqual(gone, [row])
        self.assertEqual([(r[0], r[2], r[4]) for r in self.rows()], [("A2", "턴 끝", OTHER), ("A3", "질문 창", SID)])
        self.assertEqual(CS.lower_others(self.w, rm(ALPHA), SID), [])   # 다시 부르면 없다

    def test_lower_others_cli_lists_and_counts(self):
        self._lower_others_setup()
        args = ("waiting", "lower-others", "--roadmap", rm(ALPHA), "--session", SID)
        rc, out = cli(self.w, *args)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out, "- A1 · spec 승인 · 2026-11-19 01:00 +0900 · 세션 %s\n[spec-distill] 내린 줄 1\n" % OTHER[:8])
        rc, out = cli(self.w, *args)
        self.assertEqual((rc, out), (0, "[spec-distill] 내린 줄 0\n"))

    def test_lower_others_needs_the_marker(self):
        self._lower_others_setup()
        self.assertEqual(cs.takeover(self.mdir, OTHER), SID)
        rows = self.rows()
        rc, out = cli(self.w, "waiting", "lower-others", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, self.rows()), (5, rows), out)
        with self.assertRaises(L.Fail) as c:
            CS.lower_others(self.w, rm(ALPHA), SID)
        self.assertEqual(c.exception.rc, 5)

    def test_window_question_is_lowered_even_when_nothing_can_be_written(self):   # J57 · AC6
        """뒤집으면 붉다 — 줄 내리기를 쓸 수 있는지 · 브랜치가 있는지 뒤에 두면 꺼진 레포와 브랜치 없는 로드맵에서 줄이 쌓이기만 한다."""
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(0))
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        out = CS.sync(self.w, rm(ALPHA), SID, now=at(5))
        self.assertEqual((self.rows(), out.wrote), ([], False))                      # 꺼져 있어도 기계 상태의 줄은 내려간다
        self.assertIn("상태 브랜치가 꺼져 있다", out.notes)
        self.put({".devbrew.md": "---\nstate_branch: 켬\n---\n"})
        self.claim(BETA)                                                             # 상태 브랜치를 만들지 않은 로드맵
        L.update(self.w, rm(BETA), SID, lambda d: d[cs.ASKING].append(
            {"에픽": "B1", "종류": "머지", "건 길": "질문 창", "언제부터": "2026-11-19 02:30 +0900", "세션": SID}))
        with self.assertRaises(CB.BranchError) as c:
            CS.sync(self.w, rm(BETA), SID, now=at(6))
        self.assertEqual(c.exception.rc, 1)
        self.assertEqual(L.load(self.w, rm(BETA))[cs.ASKING], [])                     # 브랜치가 없어 멈춰도 줄은 내려갔다

    def test_same_question_twice_keeps_the_first_time(self):
        CS.waiting_add(self.w, rm(ALPHA), SID, "로드맵 밖", "그 밖", "턴 끝", now=at(0))
        CS.waiting_add(self.w, rm(ALPHA), SID, "로드맵 밖", "그 밖", "턴 끝", now=at(30))
        self.assertEqual([r[3] for r in self.rows()], ["2026-11-19 02:30 +0900"])

    def test_two_tasks_outside_the_roadmap_are_two_rows(self):   # AC6
        one, two = "로드맵 밖(fix-login)", "로드맵 밖(문서-정리)"
        for epic in (one, two, "로드맵 밖"):
            CS.waiting_add(self.w, rm(ALPHA), SID, epic, "그 밖", "턴 끝", now=at(0))
        self.assertEqual([r[0] for r in self.rows()], [one, two, "로드맵 밖"])
        for epic in (one, two):                                  # 원격에 올라가는 글에도 이름이 그대로다
            self.assertIn("\n- %s · 그 밖 · " % epic, self.status_text())
        CS.waiting_clear(self.w, rm(ALPHA), SID, "로드맵 밖", now=at(1))
        self.assertEqual([r[0] for r in self.rows()], [one, two])
        CS.waiting_clear(self.w, rm(ALPHA), SID, one, now=at(2))
        self.assertEqual([r[0] for r in self.rows()], [two])

    def test_a_task_name_outside_the_shape_is_refused(self):
        for name in ("", "가 나", "가 · 나", "a\u200bb", "a" * 41, "-a", "a)b", "a/b", "a\n", "\u3164", "a\u115fb", "½", "a①"):
            with self.assertRaises(CB.BranchError, msg=repr(name)) as cm:
                CS.waiting_add(self.w, rm(ALPHA), SID, "로드맵 밖(%s)" % name, "그 밖", "턴 끝", now=at(0))
            self.assertEqual(cm.exception.rc, 2, repr(name))
        for epic in ("로드맵 밖(a)\n", "로드맵 밖 (a)", "A1(a)", "A1\n"):
            with self.assertRaises(CB.BranchError, msg=repr(epic)) as cm:
                CS.waiting_add(self.w, rm(ALPHA), SID, epic, "그 밖", "턴 끝", now=at(0))
            self.assertEqual(cm.exception.rc, 2, repr(epic))
        self.assertEqual(self.rows(), [])

    def test_window_question_over_a_turn_end_row_keeps_the_time_and_the_next_sync_lowers_it(self):   # M24 · S9 — 원장 P2 를 고친다
        """뒤집으면 붉다 — 건 길을 바꾸지 않으면 줄이 「턴 끝」 으로 남아 sync 가 내리지 않는다."""
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "머지", "턴 끝", now=at(0))
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "머지", "질문 창", now=at(30))
        self.assertEqual(self.rows(), [("A1", "머지", "질문 창", "2026-11-19 02:30 +0900", SID)])   # 아직 기다리는 질문 — 언제부터는 첫 시각
        CS.sync(self.w, rm(ALPHA), SID, now=at(31))
        self.assertEqual(self.rows(), [])

    def test_window_question_asked_again_by_the_same_session_is_a_new_question(self):   # M24 — 같은 세션이 다시 돈다 = 앞 질문은 답을 받았다
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(0))
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(60))
        self.assertEqual(self.rows(), [("A1", "계획 검토", "질문 창", "2026-11-19 03:30 +0900", SID)])

    def test_window_question_of_another_session_keeps_the_time_and_takes_the_new_session(self):   # M24 — 넘겨받은 세션
        """뒤집으면 붉다 — 세션 대조를 지우면 언제부터가 새 시각이 되고, 세션 칸을 그대로 두면 새 세션의 sync 가 내리지 못한다."""
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "질문 창", now=at(0))
        self.assertEqual(cs.takeover(self.mdir, OTHER), SID)
        CS.waiting_add(self.w, rm(ALPHA), OTHER, "A1", "계획 검토", "질문 창", now=at(60))
        self.assertEqual(self.rows(), [("A1", "계획 검토", "질문 창", "2026-11-19 02:30 +0900", OTHER)])
        CS.sync(self.w, rm(ALPHA), OTHER, now=at(61))
        self.assertEqual(self.rows(), [])

    def test_clear_with_an_unknown_kind_is_a_usage_error_and_lowers_nothing(self):   # I14 — 옛 종류 이름
        CS.waiting_add(self.w, rm(ALPHA), SID, "A1", "계획 검토", "턴 끝", now=at(0))
        rows = self.rows()
        with self.assertRaises(CB.BranchError) as c:
            CS.waiting_clear(self.w, rm(ALPHA), SID, "A1", kind="계획 확인", now=at(1))
        self.assertEqual((c.exception.rc, self.rows()), (2, rows))
        rc, out = cli(self.w, "waiting", "clear", "--roadmap", rm(ALPHA), "--session", SID, "--epic", "A1", "--kind", "계획 확인")
        self.assertEqual((rc, self.rows()), (2, rows), out)
        self.assertEqual(CS.waiting_clear(self.w, rm(ALPHA), SID, "A1", kind="계획 검토", now=at(2))[0], 1)   # 양성 대조

    def test_closed_values(self):
        for epic, kind, via in (("a1", "머지", "턴 끝"), ("A1", "계획", "턴 끝"), ("A1", "계획 검토 ", "턴 끝"), ("A1", "계획 확인", "턴 끝"), ("A1", "머지", "창"), ("A1", "머지", "질문 창 ")):
            with self.assertRaises(CB.BranchError, msg=(epic, kind, via)) as c:
                CS.waiting_add(self.w, rm(ALPHA), SID, epic, kind, via, now=at(0))
            self.assertEqual(c.exception.rc, 2)
        self.assertEqual(self.rows(), [])

    def test_clear_ignores_the_session_column(self):   # 표지를 쥔 세션이 남의 줄도 치운다
        self.machine(lambda d: d[cs.ASKING].append({"에픽": "A1", "종류": "머지", "건 길": "턴 끝", "언제부터": "2026-11-19 01:00 +0900", "세션": OTHER}))
        self.assertEqual(CS.waiting_clear(self.w, rm(ALPHA), SID, "A1", now=at(0))[0], 1)

    def test_command_and_switch_off(self):
        rc, out = cli(self.w, "waiting", "add", "--roadmap", rm(ALPHA), "--session", SID, "--epic", "A1", "--kind", "계획 검토", "--via", "질문 창")
        self.assertEqual(rc, 0, out)
        self.assertRegex(self.status_text(), r"## 기다리는 질문\n- A1 · 계획 검토 · [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} [+-][0-9]{4}\n")
        rc, out = cli(self.w, "waiting", "add", "--roadmap", rm(ALPHA), "--session", OTHER, "--epic", "A2", "--kind", "머지", "--via", "턴 끝")
        self.assertEqual(rc, 5, out)
        rc, out = cli(self.w, "waiting", "clear", "--roadmap", rm(ALPHA), "--session", SID, "--epic", "A1")
        self.assertEqual((rc, self.rows()), (0, []), out)
        self.assertIn("내린 줄 1", out)
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        tip = CB.local_tip(self.w, ALPHA)
        rc, out = cli(self.w, "waiting", "add", "--roadmap", rm(ALPHA), "--session", SID, "--epic", "A2", "--kind", "머지", "--via", "턴 끝")
        self.assertEqual((rc, CB.local_tip(self.w, ALPHA), [r[:2] for r in self.rows()]), (0, tip, [("A2", "머지")]), out)   # 줄은 기계 상태에 올라가고 브랜치에는 쓰지 않는다
        self.assertIn("상태 브랜치가 꺼져 있다", out)
