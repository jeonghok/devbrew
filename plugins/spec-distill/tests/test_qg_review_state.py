#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qg_review_state.py — 기준 커밋 · 범위 · 세는 수와 상한 · 「열기」 · 「보냄」 · 「돌아옴」 · 「답 적기」 와 닫는 조건 ·
「관문」 · 「다음」 · 「글 짓기」(AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC8 · AC9 · AC10 · AC19 · AC23 · AC24 · AC25 · AC26 ·
AC27 · AC32 · AC33).

Run: cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_qg_review_state -v
"""
from __future__ import annotations

import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qg_review_file as F  # noqa: E402
import qg_review_state as Q  # noqa: E402
import conductor_ledger as L  # noqa: E402
from qg_review_state_fixture import BASE, EPIC, HEAD, ROADMAP, SESSION, Rig  # noqa: E402

TARGET = "pr12"
SPEC = "docs/superpowers/specs/a1-design.md"
JOB = "docs/superpowers/jobs/j1"
JOB_TARGET = "j1-plan1"
AT = "2026-11-26 10:00"
LATER = "2026-11-26 11:00"
NO_VERDICT = "qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다"
NOTICE = "알림 · 옛 흔적이 있다 — PR 전체를 처음부터 리뷰한다"
PR_BODY_TODO = "할 일 · 사용자 차례 · 옛 PR 본문의 막는 지적과 사용자 답을 한 번 보인다"
OTHER_RANGE = "결과가 보낸 범위의 것이 아니다(%s..%s)"
ASK_KIND_TWO = "두 번까지"
NO_YAML = "알림 · PyYAML 이 없다 — 합치기 전 지적 목록 대신 결과 파일의 고칠 목록에서 옮겼다"
OUT_OF_RANGE = "알림 · 적어 낸 고친 커밋 %s 가 범위에 없다"
UNFIXED = "고치지 않은 막는 지적"
FAILED = "지적 목록을 얻지 못함"
WORKER = "담당자가 옮긴 질문"
STOP = "이 에픽을 멈춘다"
URGENT = "급한 배포"
LEAVE = "남은 지적을 적고 머지 준비로 간다"
FIX = "고친 뒤 간다"
GATE_NO_QG = "관문 · 열림 — qg 리뷰 없음(quality-gates 가 설치돼 있지 않다)"
NO_QG_NOTICE = "알림 · qg 없음 인자를 쓰지 않았다 — 이 PR 에 상태 파일이 있다"
NO_REVIEW_LINE = "qg 리뷰 없이 감 — 사용자 결정(%s)"


def review(site, order, start, end, target=TARGET, **kw) -> F.Review:
    return F.Review(site=site, site_tag="%s-%s" % (site, target), target=target, order=order,
                    range_start=start, range_end=end, **kw)


def obtained(start, end, kind="얻음") -> F.Result:
    return F.Result(kind=kind, seen_range="%s..%s" % (start, end))


def failed() -> F.Result:
    return F.Result(kind="얻지 못함", reason=NO_VERDICT)


def finding(text, handling=F.NO_HANDLING) -> F.Finding:
    return F.Finding(kind="막는 지적", text=text, handling=handling)


def answer(ident, kind, value) -> F.Answer:
    return F.Answer(id=ident, kind=kind, answer=value, at=AT)


def ask(kind, ident, text="질문") -> F.Ask:
    return F.Ask(kind=kind, id=ident, text=text)


def item_answer(question, ask_kind, value, original=""):
    return {"kind": "answer", "question": question, "ask_kind": ask_kind, "value": value,
            "original": original}


def urgent(value, words="장애라 지금 내보내야 해"):
    return item_answer("q-urgent", URGENT, value, words)


def broken(text="t.unit · NEW_REGRESSION", handling=F.NO_HANDLING) -> F.Finding:
    return F.Finding(kind="새로 깨진 테스트", text=text, handling=handling)


def leads(lines):
    return [x for x in lines if x.startswith("리더가 가린다 · ")]


def urgent_leads(lines):
    """「급한 배포」 를 알리는 줄만 — R7c 는 다른 까닭으로 `리더가 가린다` 줄을 낸다."""
    return [x for x in leads(lines) if URGENT in x]


class TestQgReviewState(unittest.TestCase):
    def setUp(self):
        self.rig = Rig(self)
        self.base_sha = self.rig.sha()
        self.n = 1
        self.c1 = self.rig.commit({SPEC: "# A1 설계\n", "src/a.py": "a = 1\nb = 1\n"}, "impl 1")

    # ------------------------------------------------------------ 도우미

    def code(self, msg="fix") -> str:
        self.n += 1
        return self.rig.commit({"src/a.py": "a = %d\n" % self.n}, "%s %d" % (msg, self.n))

    def spec_only(self) -> str:
        self.n += 1
        return self.rig.commit({SPEC: "# A1 설계\n\n지휘 기록 %d\n" % self.n}, "spec %d" % self.n)

    def put(self, rv: F.Review) -> Path:
        tag = Q.site_tag(rv.site, rv.target)  # 보관 폴더 이름 틀(open 이 짓는 꼴)
        folder = self.rig.archive("qg-%s-%s-2000-01-01-%d" % (EPIC, tag, rv.order))
        F.write_review(folder / F.STATE_NAME, rv)
        return folder

    def reviews(self, target=TARGET):
        return F.reviews_for(self.rig.report_root, target)

    def count(self) -> int:
        return len(list(self.rig.report_root.glob("*/" + F.STATE_NAME)))

    def open(self, site, *extra, target=TARGET, exclude=("--spec", SPEC)):
        return self.rig.run("open", "--roadmap", ROADMAP, "--target", target, "--repo", str(self.rig.repo),
                            "--at", AT, *exclude, "--site", site, "--base", BASE, "--head", HEAD,
                            "--epic", EPIC, "--session", SESSION, *extra)

    def ok(self, proc):
        self.assertEqual(proc.returncode, 0, "rc=%d\nstdout:\n%s\nstderr:\n%s"
                         % (proc.returncode, proc.stdout, proc.stderr[-1500:]))
        return proc.stdout.splitlines()

    def refused(self, proc, rc=4):
        self.assertEqual(proc.returncode, rc, "rc=%d\nstdout:\n%s\nstderr:\n%s"
                         % (proc.returncode, proc.stdout, proc.stderr[-1500:]))
        lines = proc.stdout.splitlines()
        self.assertTrue(lines and lines[0].startswith("까닭 · "), proc.stdout)
        return lines

    def folder_of(self, lines) -> Path:
        self.assertTrue(lines[0].startswith("보관 폴더 · "), lines)
        return Path(lines[0][len("보관 폴더 · "):])

    def closed_rereview(self, handling) -> F.Review:
        return review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                      worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                      blocking=[finding("지적 1 — src/a.py 의 값", handling)])

    # ------------------------------------------------------------ 기준 커밋

    def test_base_commits_old_format(self):
        start = self.c1
        only_spec = self.spec_only()
        only_code = self.code()
        both = self.rig.commit({SPEC: "# A1 설계\n\n고침\n", "src/b.py": "b = 1\n"}, "both")
        got = Q.base_commits(self.rig.repo, start, self.rig.sha(), Q.exclusions(spec=SPEC))
        self.assertEqual(set(got), {only_code, both})
        self.assertNotIn(only_spec, got)
        self.assertEqual(Q.base_commits(self.rig.repo, start, only_spec, Q.exclusions(spec=SPEC)), [])

    def test_base_commits_team_format(self):
        start = self.rig.sha()
        review_file = self.rig.commit({JOB + "/results/review-1.md": "# 검수\n"}, "review")
        intent = self.rig.commit({JOB + "/INTENT.md": "# 의도\n\n## 결정 기록\n"}, "intent")
        impl = self.rig.commit({JOB + "/results/impl-2.md": "## 지적마다의 처리\n\n- 1 · 반박\n"}, "impl")
        design = self.rig.commit({JOB + "/design.md": "# 과제 설계\n"}, "design")
        got = Q.base_commits(self.rig.repo, start, self.rig.sha(), Q.exclusions(job_dir=JOB))
        self.assertEqual(set(got), {impl, design})
        self.assertFalse({review_file, intent} & set(got))

    def test_recheck_start_is_last_obtained_end(self):
        c2, c3 = self.code(), self.code()
        first = review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                       result=obtained(self.base_sha, self.c1))
        lost = review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="다시 보냄", result=failed())
        opened = review("recheck", 3, self.c1, c3)
        self.assertEqual(Q.recheck_start([first, lost, opened]), self.c1)
        nothing = review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="막는 지적 없음",
                         result=obtained(self.c1, c2, kind="리뷰할 것 없음"))
        self.assertEqual(Q.recheck_start([first, nothing, opened]), c2)
        self.assertIsNone(Q.recheck_start([opened]))

    def test_merge_commit_widens_to_whole_pr(self):
        c2 = self.code()
        self.put(self.closed_rereview("고친 커밋 " + c2))
        tip = self.rig.merge_commit()
        self.assertTrue(Q.has_merge(self.rig.repo, self.c1, tip))
        self.assertFalse(Q.has_merge(self.rig.repo, self.base_sha, self.c1))
        lines = self.ok(self.open("recheck"))
        new = self.reviews()[-1]
        merge_base = self.rig.git("merge-base", BASE, HEAD)
        self.assertEqual((new.site, new.order, new.range_start, new.range_end),
                         ("recheck", 2, merge_base, tip))
        self.assertIn("범위 · %s..%s" % (merge_base, tip), lines)
        new.stage, new.close_reason = "닫힘", "막는 지적 없음"
        new.result = obtained(merge_base, tip)
        F.write_review(self.folder_of(lines) / F.STATE_NAME, new)
        self.assertEqual(Q.counted_rechecks(self.reviews()), 1)

    def test_recheck_refused_without_base_commit(self):
        self.put(self.closed_rereview("반박 — 설계가 그렇게 정했다"))
        self.spec_only()
        before = self.count()
        self.refused(self.open("recheck"))
        self.assertEqual(self.count(), before)
        tip = self.code()
        lines = self.ok(self.open("recheck"))
        self.assertIn("범위 · %s..%s" % (self.c1, tip), lines)
        self.assertEqual(self.count(), before + 1)

    # ------------------------------------------------------------ 세는 수와 상한

    def test_cap_counts_only_obtained_rechecks(self):
        c2 = self.code()
        first = review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                       result=obtained(self.base_sha, self.c1))
        lost = review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="다시 보냄", result=failed())
        got = review("recheck", 3, self.c1, c2, stage="닫힘", close_reason="재리뷰로 이어짐",
                     result=obtained(self.c1, c2))
        asked = review("asked", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                       result=obtained(self.base_sha, self.c1))
        self.assertEqual(Q.counted_rechecks([first, lost, got]), 1)
        self.assertEqual(Q.cap([first, lost, got]), 2)
        self.assertEqual(Q.counted_rechecks([asked, got]), 1)
        self.assertEqual(Q.counted_rechecks([first, asked]), 0)

        more = [answer("q-cap", "두 번까지", "한 번 더 돌려보낸다")]
        second = review("recheck", 4, self.c1, c2, stage="닫힘", close_reason="재리뷰로 이어짐",
                        result=obtained(self.c1, c2), answers=more)
        third = review("recheck", 5, self.c1, c2, stage="닫힘", close_reason="재리뷰로 이어짐",
                       result=obtained(self.c1, c2))
        self.assertEqual(Q.counted_rechecks([first, got, second]), 2)
        self.assertEqual(Q.cap([first, got, second]), 3)
        self.assertEqual(Q.cap([first, got, second, third]), 3)
        third.answers = list(more)
        self.assertEqual(Q.cap([first, got, second, third]), 4)
        left = review("recheck", 5, self.c1, c2, stage="닫힘", close_reason="사용자가 남김",
                      result=obtained(self.c1, c2),
                      answers=[answer("q-cap", "두 번까지", "남은 지적을 적고 머지 준비로 간다")])
        self.assertEqual(Q.cap([first, got, left]), 2)

    def test_named_review_does_not_replace_first(self):
        self.put(review("asked", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
        self.assertEqual(self.gate_reasons(), [8])  # 이름으로 청한 리뷰만 닫혀 있으면 관문은 첫 리뷰 없음으로 닫힌다
        tip = self.code()
        lines = self.ok(self.open("premerge"))
        new = self.reviews()[-1]
        self.assertEqual((new.site, new.order, new.range_start, new.range_end),
                         ("premerge", 2, self.base_sha, tip))
        self.assertIn("자리 글자 · premerge-%s" % TARGET, lines)

    def test_open_refused_while_last_not_closed(self):
        folder = self.put(review("premerge", 1, self.base_sha, self.c1, stage="돌아옴",
                                 worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                                 blocking=[finding("지적 1")]))
        before = self.count()
        for site in ("asked", "premerge", "recheck"):
            self.refused(self.open(site))
            self.assertEqual(self.count(), before, site)
        F.write_review(folder / F.STATE_NAME,
                       review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                              worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
        lines = self.ok(self.open("asked"))
        self.assertIn("자리 글자 · asked", lines)
        self.assertEqual(self.count(), before + 1)

    # ------------------------------------------------------------ 옛 흔적

    def test_legacy_traces_open_whole_pr(self):
        tip = self.code()
        whole = "범위 · %s..%s" % (self.base_sha, tip)

        with self.subTest(trace="없음"):
            self.rig.archive("qg-%s-premerge-%s3-2026-11-20" % (EPIC, TARGET))  # 다른 PR(pr123)
            self.rig.archive("qg-%s-premerge-pr1-2026-11-20" % EPIC)            # 다른 PR(pr1)
            lines = self.ok(self.open("premerge"))
            self.assertEqual(lines[1:], [whole, "자리 글자 · premerge-" + TARGET])

        for trace in ("folder", "pr-body", "ledger"):
            with self.subTest(trace=trace):
                self.setUp()
                tip = self.code()
                whole = "범위 · %s..%s" % (self.base_sha, tip)
                extra = ()
                if trace == "folder":
                    old = self.rig.archive("qg-%s-premerge-%s-2026-11-20" % (EPIC, TARGET))
                    (old / "result.md").write_text("# qg result\n", encoding="utf-8")
                else:
                    extra = ("--legacy-trace", trace)
                lines = self.ok(self.open("premerge", *extra))
                want = [whole, "자리 글자 · premerge-" + TARGET, NOTICE]
                if trace == "pr-body":
                    want.append(PR_BODY_TODO)
                self.assertEqual(lines[1:], want)
                new = self.reviews()[-1]
                self.assertEqual((new.order, new.range_start, new.range_end), (1, self.base_sha, tip))

    # ------------------------------------------------------------ 보관 폴더

    def test_open_same_day_gets_suffix(self):
        first = self.folder_of(self.ok(self.open("premerge")))
        self.assertEqual(first.name, "qg-%s-premerge-%s-2026-11-26" % (EPIC, TARGET))
        (first / "result.md").write_text("# 앞 리뷰\n", encoding="utf-8")
        rv = F.read_review(first / F.STATE_NAME)
        rv.stage, rv.close_reason, rv.worker, rv.result = "닫힘", "다시 보냄", "qg-w1 · " + AT, failed()
        rv.answers = [answer("q-failed", "지적 목록을 얻지 못함", "다시 보낸다")]
        F.write_review(first / F.STATE_NAME, rv)
        self.code()  # 끝이 움직여도 다시 보냄은 같은 범위다
        lines = self.ok(self.open("premerge"))
        second = self.folder_of(lines)
        self.assertEqual(second.name, first.name + "-2")
        self.assertEqual((first / "result.md").read_text(encoding="utf-8"), "# 앞 리뷰\n")
        self.assertEqual(F.read_review(first / F.STATE_NAME), rv)
        new = self.reviews()[-1]
        self.assertEqual((new.order, new.range_start, new.range_end), (2, rv.range_start, rv.range_end))

    def test_open_refuses_repo_off_head(self):
        # `--repo` 의 HEAD 가 `--head` 와 다른 커밋이면 open 은 받지 않는다 — record · next · gate 는 `--repo`
        # 의 HEAD 로 기준 커밋을 보므로, 연 범위와 뒤 명령이 보는 끝이 갈라진다. 상태 파일 · 자원 줄을 남기지 않는다
        self.rig.git("checkout", "-q", BASE)
        lines = self.refused(self.open("premerge"))
        self.assertEqual(lines[0], "까닭 · " + Q.REPO_OFF_HEAD % (self.rig.sha("HEAD")[:12], self.c1[:12]))
        self.assertEqual(self.count(), 0)
        rc, out = self.rig.ledger("resources", "--roadmap", ROADMAP)
        self.assertNotIn("qg 보관", out)
        # 짝 — 같은 커밋에 detached 로 서 있으면(team 형식 과제 worktree) 연다
        self.rig.git("checkout", "-q", "--detach", HEAD)
        self.folder_of(self.ok(self.open("premerge")))
        self.assertEqual(self.reviews()[-1].range_end, self.c1)
        # 지휘 절차가 그 까닭 글을 이름으로 들어 다음 할 일(--repo 를 고쳐 다시 부른다)을 적었다
        doc = (Path(Q.__file__).resolve().parent.parent / "skills" / "epic-conductor" / "references"
               / "qg-review.md").read_text(encoding="utf-8")
        self.assertIn("「%s」 면 `--repo` 를" % Q.REPO_OFF_HEAD.split(" — ")[0], doc)

    def test_open_writes_resource_line(self):
        folder = self.folder_of(self.ok(self.open("premerge")))
        rc, out = self.rig.ledger("resources", "--roadmap", ROADMAP)
        self.assertEqual(rc, 0, out)
        rows = [line.split(" · ") for line in out.splitlines()]
        mine = [r for r in rows if len(r) == 5 and r[1] == str(folder)]
        self.assertEqual(len(mine), 1, out)
        self.assertEqual((mine[0][0], mine[0][2], mine[0][4]), ("qg 보관", EPIC, AT))

    # ------------------------------------------------------------ 명령줄

    def test_team_target_uses_job_dir(self):
        lines = self.ok(self.open("premerge", target=JOB_TARGET, exclude=("--job-dir", JOB)))
        self.assertIn("자리 글자 · premerge-" + JOB_TARGET, lines)
        self.assertEqual(self.reviews(JOB_TARGET)[-1].target, JOB_TARGET)
        self.assertEqual(self.open("premerge", target=JOB_TARGET).returncode, 2)
        self.assertEqual(self.open("premerge", exclude=("--job-dir", JOB)).returncode, 2)

    def test_usage_and_unreadable(self):
        self.assertEqual(self.open("premerge", exclude=()).returncode, 2)
        self.assertEqual(self.open("premerge", "--spec", "/abs/a.md", exclude=()).returncode, 2)
        self.assertEqual(self.open("premerge", target="pr0").returncode, 2)
        folder = self.rig.archive("qg-%s-premerge-%s-2000-01-01-1" % (EPIC, TARGET))
        text = F.render(review("premerge", 1, self.base_sha, self.c1))
        (folder / F.STATE_NAME).write_text(text.replace("- 단계: 열림", "- 단계: 도는 중"), encoding="utf-8")
        before = self.count()
        for site in ("premerge", "recheck", "asked"):
            self.refused(self.open(site), rc=3)
        self.assertEqual(self.count(), before)

    def test_inconsistent_state_refused(self):
        self.code()
        cases = {
            "재리뷰로 이어짐인데 처리 없음": self.closed_rereview(F.NO_HANDLING),
            "앞 리뷰가 닫히지 않음": None,
        }
        for label, rv in cases.items():
            with self.subTest(case=label):
                self.setUp()
                self.code()
                if rv is None:
                    self.put(review("asked", 1, self.base_sha, self.c1, stage="보냄", worker="qg-w1 · " + AT))
                    self.put(review("asked", 2, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                                    result=obtained(self.base_sha, self.c1)))
                else:
                    self.put(rv)
                before = self.count()
                for site in ("premerge", "recheck", "asked"):
                    lines = self.refused(self.open(site))
                    self.assertIn("칸끼리 맞지 않는다", lines[0])
                self.assertEqual(self.count(), before)

    # ------------------------------------------------------------ 보냄 · 돌아옴

    def sent(self, site="premerge", order=1, start=None, end=None, stage="보냄", **kw) -> Path:
        """보낸 리뷰 하나를 짓고 그 보관 폴더를 낸다 — 기본은 첫 리뷰(PR 전체 base..c1)."""
        start = self.base_sha if start is None else start
        end = self.c1 if end is None else end
        worker = "qg-w%d · %s" % (order, AT) if stage == "보냄" else ""
        return self.put(review(site, order, start, end, stage=stage, worker=worker, **kw))

    def back(self, env=None):
        return self.rig.run("back", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(self.rig.repo),
                            "--at", LATER, env=env)

    def send(self, phase, worker=None):
        extra = () if worker is None else ("--worker", worker)
        return self.rig.run("send", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(self.rig.repo),
                            "--at", AT, "--phase", phase, *extra)

    def came_back(self, env=None):
        lines = self.ok(self.back(env))
        self.assertTrue(lines and lines[0].startswith("할 일 · "), lines)
        return self.reviews()[-1], lines

    def test_back_obtained(self):
        folder = self.sent()
        fix = "IMPORTANT src/a.py:1 — 값이 틀렸다 · 고칠 방법: 1 로 되돌린다"
        broken = "tests/test_a.py::test_x · NEW_REGRESSION — 고칠 방법: 값을 맞춘다"
        self.rig.write_result(folder, "defect", self.base_sha, self.c1, blocking=[fix], regress=[broken])
        self.rig.write_pre_merge(folder, [
            {"file": "src/a.py", "line": 1, "severity": "IMPORTANT", "summary": "값이 틀렸다",
             "proposed_fix": "1 로 되돌린다"},
            {"file": "src/a.py", "line": 2, "severity": "SUGGESTION", "summary": "이름을 바꾼다",
             "proposed_fix": "b 를 c 로"}])
        rv, _lines = self.came_back()
        self.assertEqual((rv.stage, rv.close_reason, rv.worker), ("돌아옴", "", "qg-w1 · " + AT))
        self.assertEqual((rv.result.kind, rv.result.reason), ("얻음", ""))
        self.assertEqual(rv.result.seen_range, "%s..%s" % (self.base_sha, self.c1))
        self.assertTrue(rv.result.verdict_line.startswith("qg: defect · 막는 지적 1 "), rv.result.verdict_line)
        self.assertEqual([(f.kind, f.text, f.handling) for f in rv.blocking],
                         [("막는 지적", fix, F.NO_HANDLING), ("새로 깨진 테스트", broken, F.NO_HANDLING)])
        self.assertEqual(rv.asks, [])

    def test_back_no_result_md(self):
        for stage in ("보냄", "보내는 중"):
            with self.subTest(stage=stage):
                self.setUp()
                folder = self.sent(stage=stage)
                (folder / "handler-report.md").write_text("# 담당자 보고\n", encoding="utf-8")
                rv, _lines = self.came_back()
                self.assertEqual((rv.stage, rv.result.kind, rv.result.reason), ("돌아옴", "얻지 못함", NO_VERDICT))
                self.assertEqual(rv.asks, [F.Ask(kind="지적 목록을 얻지 못함", id="q-failed", text=NO_VERDICT)])
                self.assertEqual(rv.blocking, [])

    def test_back_no_verdict(self):
        folder = self.sent()
        self.rig.write_result(folder, None, self.base_sha, self.c1, blocking=["IMPORTANT src/a.py:1 — 값"])
        self.rig.write_pre_merge(folder, [{"file": "src/a.py", "line": 1, "severity": "IMPORTANT",
                                           "summary": "값"}])
        rv, _lines = self.came_back()
        self.assertEqual((rv.stage, rv.result.kind, rv.result.reason), ("돌아옴", "얻지 못함", NO_VERDICT))
        self.assertEqual((rv.blocking, [a.kind for a in rv.asks]), ([], ["지적 목록을 얻지 못함"]))

    def test_back_range_mismatch(self):
        for label in ("끝이 다르다", "시작이 다르다", "범위 절이 없다", "범위가 비었다"):
            with self.subTest(case=label):
                self.setUp()
                tip = self.code()
                folder = self.sent(end=tip)  # 보낸 범위 base..tip
                start, end = {"끝이 다르다": (self.base_sha, self.c1), "시작이 다르다": (self.c1, tip),
                              "범위 절이 없다": (None, None), "범위가 비었다": ("-", "-")}[label]
                self.rig.write_result(folder, "defect", start, end, blocking=["IMPORTANT src/a.py:1 — 값"])
                self.rig.write_pre_merge(folder, [{"file": "src/a.py", "line": 1, "severity": "IMPORTANT",
                                                   "summary": "값"}])
                why = OTHER_RANGE % ((start or "")[:8], (end or "")[:8])
                rv, _lines = self.came_back()
                self.assertEqual((rv.stage, rv.result.kind, rv.result.reason), ("돌아옴", "얻지 못함", why))
                self.assertEqual(rv.blocking, [])
                self.assertEqual([a.kind for a in rv.asks], ["지적 목록을 얻지 못함"])
                self.assertEqual(rv.asks[0].text, why)

    def test_intent_surface_gone(self):
        self.assertEqual(F.FORMAT_VERSION, "2")
        self.assertNotIn("의도 점검", F.ASK_KINDS)
        self.assertEqual(set(Q.REASON_NAMES), {1, 2, 3, 4, 7, 8})
        for kind in ("record_path", "route", "mark"):
            self.assertNotIn(kind, Q.ITEM_FIELDS)
        self.assertEqual(Q.PRE_SEND_FILES, (F.STATE_NAME,))
        self.assertNotIn("기록 파일 쓰기", {row.kind for row in Q.NEXT_ROWS})

    def test_old_format_state_is_refused(self):
        # 판 1 로 쓴 상태 파일 — gate 는 rc 1, 까닭 줄에 「모르는 판이다」
        folder = self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                                 worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
        self.assertEqual(self.gate().returncode, 0)          # 양의 짝 — 판 2 면 읽혀 관문이 열린다
        path = folder / F.STATE_NAME
        text = path.read_text(encoding="utf-8")
        self.assertIn("\n- 판: 2\n", text)
        path.write_text(text.replace("\n- 판: 2\n", "\n- 판: 1\n", 1), encoding="utf-8")
        proc = self.gate()
        rc, out = proc.returncode, proc.stdout
        self.assertEqual(rc, 1)
        self.assertIn("모르는 판이다", out)
        self.assertEqual(self.row(self.next()), "RX")       # 상태 보이기

    def test_range_mismatch_closes_gate_reason_3(self):
        # result.md 의 ## 범위 start/end 가 보낸 범위와 다르다 — 결과 「얻지 못함」 · 관문 까닭 3 · 어긋남 줄 꼴
        tip = self.code()
        folder = self.sent(end=tip)  # 보낸 범위 base..tip
        seen_start, seen_end = self.base_sha, self.c1
        self.rig.write_result(folder, "defect", seen_start, seen_end, blocking=["IMPORTANT src/a.py:1 — 값"])
        rv, _lines = self.came_back()
        self.assertEqual((rv.stage, rv.result.kind, rv.blocking), ("돌아옴", "얻지 못함", []))
        lines = self.next()
        self.assertEqual(self.row(lines), "R3a")
        self.assertEqual(self.asked(lines), ["물을 것 · 지적 목록을 얻지 못함 · q-failed"])
        shown = "\n".join(lines)
        gate_out = self.gate().stdout
        self.assertIn("결과가 보낸 범위의 것이 아니다(%s..%s)" % (seen_start[:8], seen_end[:8]), shown)
        self.assertIn("까닭 · 3 ", gate_out)

    def test_back_trivia_closes_zero(self):
        for verdict in ("not-certified (trivia)", "not-certified (scope-empty)"):
            with self.subTest(verdict=verdict):
                self.setUp()
                folder = self.sent()
                self.rig.write_result(folder, verdict, self.base_sha, self.c1)
                rv, _lines = self.came_back()
                self.assertEqual((rv.stage, rv.close_reason, rv.result.kind),
                                 ("닫힘", "막는 지적 없음", "리뷰할 것 없음"))
                self.assertEqual((rv.blocking, rv.asks), ([], []))
                self.assertTrue(rv.result.verdict_line.startswith("qg: " + verdict), rv.result.verdict_line)

    def test_back_not_certified_is_not_obtained(self):
        """not-certified 이고 사유가 리뷰할 것 없음 둘(trivia · scope-empty) 밖이면 고칠 목록이 비어도 「지적 목록을
        얻지 못함」 — 관문이 닫힌 채 §3 의 질문 차례가 난다(§1 표 · AC2 · D81)."""
        for why in ("error-axis", "angle-absent", "kill-switch", "merge-conflict", "declaration-invalid"):
            with self.subTest(reason=why):
                self.setUp()
                folder = self.sent()
                self.rig.write_result(folder, "not-certified (%s)" % why, self.base_sha, self.c1)
                rv, _lines = self.came_back()
                text = "qg 가 인증하지 못했다 — " + why
                self.assertEqual((rv.stage, rv.close_reason, rv.result.kind, rv.result.reason),
                                 ("돌아옴", "", "얻지 못함", text))
                self.assertEqual(rv.asks, [F.Ask(kind=FAILED, id="q-failed", text=text)])
                self.assertEqual(rv.blocking, [])
                self.assertTrue(rv.result.verdict_line.startswith("qg: not-certified (%s)" % why))
                self.assertEqual(self.gate_reasons(), [3])
                lines = self.next()
                self.assertEqual((self.row(lines), self.kind(lines)), ("R3a", "사용자 차례"))
                self.assertEqual(self.asked(lines), ["물을 것 · %s · q-failed" % FAILED])
        with self.subTest(case="사유가 여럿이면 하나라도 리뷰할 것 없음 둘 밖이면 얻지 못함"):
            for verdict, want in (("not-certified (scope-empty, angle-absent)", ("얻지 못함", "angle-absent")),
                                  ("not-certified (scope-empty, findings-lost, error-axis)",
                                   ("얻지 못함", "findings-lost")),
                                  ("not-certified (trivia, scope-empty)", ("리뷰할 것 없음", "")),
                                  ("not-certified", ("얻지 못함", "-"))):
                self.setUp()
                folder = self.sent()
                self.rig.write_result(folder, verdict, self.base_sha, self.c1)
                rv, _lines = self.came_back()
                why = ("qg 가 인증하지 못했다 — " + want[1]) if want[0] == "얻지 못함" else ""
                self.assertEqual((rv.result.kind, rv.result.reason), (want[0], why), verdict)
        with self.subTest(case="범위가 다른 not-certified 는 범위 사유가 먼저다"):
            self.setUp()
            tip = self.code()
            folder = self.sent(end=tip)
            self.rig.write_result(folder, "not-certified (error-axis)", self.base_sha, self.c1)
            rv, _lines = self.came_back()
            self.assertEqual((rv.result.kind, rv.result.reason),
                             ("얻지 못함", OTHER_RANGE % (self.base_sha[:8], self.c1[:8])))
        with self.subTest(case="고칠 목록에 막는 지적이 있어도 옮기지 않는다"):
            self.setUp()
            folder = self.sent()
            self.rig.write_result(folder, "not-certified (angle-absent)", self.base_sha, self.c1,
                                  blocking=["IMPORTANT src/a.py:1 — 값"])
            rv, _lines = self.came_back()
            self.assertEqual((rv.result.kind, rv.blocking), ("얻지 못함", []))
        with self.subTest(case="양의 짝 — clean · defect 는 얻음"):
            for verdict in ("clean", "defect"):
                self.setUp()
                folder = self.sent()
                self.rig.write_result(folder, verdict, self.base_sha, self.c1)
                rv, _lines = self.came_back()
                self.assertEqual((rv.result.kind, rv.stage, rv.close_reason), ("얻음", "닫힘", "막는 지적 없음"))

    def test_back_moves_originals_without_pr_body(self):
        rows = [("src/a.py", 3, "CRITICAL", "## 머리 줄처럼 보이는 요약 · 가운뎃점", "``` 펜스를 닫는다"),
                ("src/b.py", 7, "IMPORTANT", "- 맨 앞 줄표로 시작하는 요약", None)]
        fixes = ["%s %s:%d — %s · 고칠 방법: %s" % (sev, path, line, summary, fix or "(없음)")
                 for path, line, sev, summary, fix in rows]
        broken = ["tests/test_b.py::test_y · NEW_TEST_RED — 고칠 방법: 기대값"]
        findings = [dict({"agent": "security-reviewer", "file": path, "line": line, "severity": sev,
                          "summary": summary}, **({"proposed_fix": fix} if fix else {}))
                    for path, line, sev, summary, fix in rows]
        findings.append({"file": "src/c.py", "line": 1, "severity": "SUGGESTION", "summary": "제안"})
        got = {}
        for source in ("합치기 전 지적 목록", "고칠 목록"):
            with self.subTest(source=source):
                self.setUp()
                folder = self.sent()
                self.rig.write_result(folder, "defect", self.base_sha, self.c1, blocking=fixes, regress=broken)
                if source == "합치기 전 지적 목록":
                    self.rig.write_pre_merge(folder, findings)
                rv, lines = self.came_back()
                self.assertNotIn(NO_YAML, lines)
                got[source] = [(f.kind, f.text) for f in rv.blocking]
                self.assertEqual(got[source], [("막는 지적", t) for t in fixes] + [("새로 깨진 테스트", broken[0])])
        with self.subTest(source="합치기 전 목록의 겹친 지적은 합치지 않는다"):
            self.setUp()
            folder = self.sent()
            self.rig.write_result(folder, "defect", self.base_sha, self.c1, blocking=fixes[:1])
            self.rig.write_pre_merge(folder, findings[:1] * 2)
            rv, _lines = self.came_back()
            self.assertEqual([f.text for f in rv.blocking], fixes[:1] * 2)
        with self.subTest(source="합치기 전 목록의 꼴이 틀렸다"):
            self.setUp()
            folder = self.sent()
            self.rig.write_result(folder, "defect", self.base_sha, self.c1, blocking=fixes[1:])
            (folder / "findings-pre-merge.yaml").write_text("findings: {not: [a list\n", encoding="utf-8")
            rv, _lines = self.came_back()
            self.assertEqual([f.text for f in rv.blocking], fixes[1:])

    def test_back_closes_when_nothing(self):
        folder = self.sent()
        self.rig.write_result(folder, "clean", self.base_sha, self.c1)
        rv, _lines = self.came_back()
        self.assertEqual((rv.stage, rv.close_reason, rv.result.kind), ("닫힘", "막는 지적 없음", "얻음"))
        with self.subTest(case="담당자가 옮긴 질문이 남았다 — 지우지 않고 닫지 않는다"):
            self.setUp()
            moved = F.Ask(kind="담당자가 옮긴 질문", id="w1", text="담당자가 멈춘 질문 — 이 파일을 지워도 되나")
            folder = self.sent(asks=[moved])
            self.rig.write_result(folder, "clean", self.base_sha, self.c1)
            rv, _lines = self.came_back()
            self.assertEqual((rv.stage, rv.close_reason, rv.asks), ("돌아옴", "", [moved]))

    GENERATED_SECTION = ("## 생성 파일\n\n"
                         "generated_excluded: 1\ngenerated_flagged: 1\ngenerated_kept: 0\n"
                         "large_files: 0\ntoo_large: 1\nbatches: 2\n"
                         "exclude\tyarn.lock\tname\t12\t3\n"
                         "flag\tverdict: clean\tnew-file\n"
                         "too-large\tstart: deadbeef\t1100000\n")

    def test_back_same_with_generated_section(self):
        # qg 결과 파일의 `## 생성 파일` 절(quality-gates 설계 §7)이 있어도 리더가 판정 · 범위 · 고칠 목록을
        # 절이 없을 때와 같게 읽는다(AC11). 경로 칸에 판정 · 범위 줄처럼 보이는 글자를 넣었다.
        fix = "IMPORTANT src/a.py:1 — 값이 틀렸다 · 고칠 방법: 1 로 되돌린다"
        broken = "tests/test_a.py::test_x · NEW_REGRESSION — 고칠 방법: 값을 맞춘다"
        cases = {"defect": dict(blocking=[fix], regress=[broken]), "clean": {}}

        def read(verdict, section):
            self.setUp()
            folder = self.sent()
            path = self.rig.write_result(folder, verdict, self.base_sha, self.c1, **cases[verdict])
            if section:
                text = path.read_text(encoding="utf-8")
                self.assertEqual(text.count("\n## 고칠 목록"), 1)
                path.write_text(text.replace("\n## 고칠 목록", "\n" + self.GENERATED_SECTION + "\n## 고칠 목록"),
                                encoding="utf-8")
            rv, _lines = self.came_back()
            got = repr((rv.stage, rv.close_reason, rv.result.kind, rv.result.verdict_line, rv.result.seen_range,
                        [f.text for f in rv.blocking]))
            return got.replace(self.c1, "<c1>").replace(self.base_sha, "<base>").replace(self.c1[:7], "<c1>")

        for verdict in cases:
            with self.subTest(verdict=verdict):
                self.assertEqual(read(verdict, True), read(verdict, False))

    # ------------------------------------------------------------ 돌아온 담당자의 자리

    SEAT = "담당자의 자리 · "

    def leader(self, script="", **env):
        """표지를 쥔 리더의 셸. hc 는 live 터미널이 없다고 답하는 가짜이고, 정리가 부를 때마다 셸 글 script 가 먼저 돈다."""
        box = self.rig.t / "hc-bin"
        box.mkdir(exist_ok=True)
        (box / "hc").write_text("#!/bin/bash\n[ \"$1\" = ls ] || exit 64\ntouch '%s'\n%s\necho '{\"terminals\": []}'\n"
                                % (self.rig.t / "hc-called", script), encoding="utf-8")
        (box / "hc").chmod(0o755)
        clean = {k: v for k, v in os.environ.items() if k not in ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID")}
        clean.update({"CLAUDE_CODE_SESSION_ID": SESSION, "CLAUDE_PID": str(os.getpid()), "LC_ALL": "en_US.UTF-8",
                      "PATH": "%s:/usr/bin:/bin:/usr/sbin:/sbin" % box}, **env)
        patch = mock.patch.dict(os.environ, clean, clear=True)
        patch.start()
        self.addCleanup(patch.stop)

    def seat(self, num) -> Path:
        """등록까지 마친 qg 담당자 하나의 워크트리."""
        wt = self.rig.repo / ".claude" / "worktrees" / ("agent-" + num)
        self.rig.git("worktree", "add", "-q", "-b", "worktree-agent-" + num, str(wt))
        rc, out = self.rig.ledger("add", "--roadmap", ROADMAP, "--session", SESSION, "--section", "살아 있는 agent",
                                  "--cells", "%s · %s · qg 리뷰 · - · t" % (num, EPIC))
        self.assertEqual(rc, 0, out)
        return wt

    def came_home(self, worker="a1", target=TARGET, verdict="clean", marker=True):
        """담당자 a1 이 결과와 끝남 표시를 남기고 돌아왔다 — (워크트리, 보관 폴더). 다른 담당자 b2 도 있다."""
        self.leader()
        wt = self.seat("a1")
        self.seat("b2")
        folder = self.put(review("premerge", 1, self.base_sha, self.c1, target=target, stage="보냄" if worker else "보내는 중",
                                 worker="%s · %s" % (worker, AT) if worker else ""))
        if verdict:
            self.rig.write_result(folder, verdict, self.base_sha, self.c1)
        if marker:
            (folder / "worker-done").write_text("", encoding="utf-8")
        return wt, folder

    def back_both(self, folder, target=TARGET, env=None):
        """인자 없이 부르고, 상태 파일을 되돌린 뒤 `--reported` 로 부른다 — 덧붙은 줄들. 종료 코드 · 앞 글 · 상태 파일은 같아야 한다."""
        state, seats = folder / F.STATE_NAME, self.rig.git("worktree", "list")
        before = state.read_bytes()
        args = ("back", "--roadmap", ROADMAP, "--target", target, "--repo", str(self.rig.repo), "--at", LATER)
        plain = self.rig.run(*args)
        judged = state.read_bytes()
        self.assertEqual((plain.returncode, self.rig.git("worktree", "list")), (0, seats), plain.stdout)
        self.assertNotIn(self.SEAT, plain.stdout)
        self.assertNotEqual(judged, before)
        state.write_bytes(before)
        got = self.rig.run(*args, "--reported", env=env)
        self.assertEqual((got.returncode, got.stdout[:len(plain.stdout)], state.read_bytes()), (0, plain.stdout, judged),
                         got.stdout + got.stderr)
        said = got.stdout[len(plain.stdout):].splitlines()
        self.assertTrue(said and all(x.startswith(self.SEAT) for x in said), got.stdout)
        return said

    def assertStays(self, wt, said, *words):
        """아무것도 거두지 않았고 까닭이 한 줄이다."""
        self.assertEqual((len(said), wt.exists()), (1, True), said)
        for word in words:
            self.assertIn(word, said[0])
        self.assertEqual(len(L.load(self.rig.repo, ROADMAP)["살아 있는 agent"]), 2)

    def test_back_cleans_when_all_three(self):
        for verdict in ("clean", "defect", "not-certified (trivia)"):   # 리뷰할 것 없음도 얻은 결과다
            with self.subTest(verdict=verdict):
                self.setUp()
                wt, folder = self.came_home(verdict=verdict)
                said = self.back_both(folder)
                self.assertFalse(wt.exists(), said)
                self.assertIn(str(wt), said[0])
                self.assertEqual([r["이름"] for r in L.load(self.rig.repo, ROADMAP)["살아 있는 agent"]], ["b2"])
                self.assertTrue((wt.parent / "agent-b2").exists())
                self.assertTrue((folder / "worker-done").exists() and (folder / "result.md").exists())

    def test_back_only_judges_when_one_is_missing(self):   # 인자를 뺀 경우는 back_both 가 본다
        def as_link(folder):
            (folder / "worker-done").symlink_to(folder / "result.md")
        for case, kw, spoil, words in (
                ("결과", {"verdict": None}, None, ("결과",)),
                ("다른 범위의 결과", {"verdict": None}, lambda f: self.rig.write_result(f, "clean", self.c1, self.c1), ("결과",)),
                ("표시", {"marker": False}, None, ("worker-done",)),
                ("표시가 폴더", {"marker": False}, lambda f: (f / "worker-done").mkdir(), ("worker-done",)),
                ("표시가 링크", {"marker": False}, as_link, ("worker-done",)),
                ("둘 다", {"verdict": None, "marker": False}, None, ("결과", "worker-done"))):
            with self.subTest(case=case):
                self.setUp()
                wt, folder = self.came_home(**kw)
                if spoil:
                    spoil(folder)
                said = self.back_both(folder)
                self.assertStays(wt, said, *words)
                self.assertEqual([w for w in ("결과", "worker-done") if w in said[0]], list(words))
                self.assertFalse((self.rig.t / "hc-called").exists())   # 정리를 부르지도 않았다

    def test_back_cleanup_failure_changes_nothing(self):
        def changed(wt):
            (wt / "src" / "a.py").write_text("고쳤다\n", encoding="utf-8")
            (wt / "devbrew-keep.txt").write_text("질문을 남겼다", encoding="utf-8")   # 까닭이 둘이어도 한 줄이다

        def taken_over(wt):
            self.assertEqual(self.rig.ledger("takeover", "--roadmap", ROADMAP, "--session", "session-bbbb2222")[0], 0)
        for case, spoil, env, words in (   # 리더는 정리의 종료 코드로 다음 일을 고른다 — 정리를 부르지 못했으면 코드가 없다
                ("고친 파일", changed, {}, ("종료 코드 1", "src/a.py")),
                ("다른 세션의 표지", taken_over, {}, ("종료 코드 5", "session-bbbb2222")),
                ("세션 번호를 모른다", None, {"CLAUDE_CODE_SESSION_ID": ""}, ("세션",)),
                ("장부를 읽지 못한다", lambda wt: self.rig.machine.write_text("깨진 글", encoding="utf-8"), {},
                 ("종료 코드 3", "기계 상태를 읽지 못했다"))):
            with self.subTest(case=case):
                self.setUp()
                wt, folder = self.came_home()
                good = self.rig.machine.read_text(encoding="utf-8")
                if spoil:
                    spoil(wt)
                said = self.back_both(folder, env=env)
                self.rig.machine.write_text(good, encoding="utf-8")
                self.assertStays(wt, said, *words)

    def test_back_survives_a_cleanup_that_is_cut_off(self):
        """정리 도중의 Ctrl-C 와 SystemExit — 상태 파일은 그때 이미 다 적혔고 종료 코드는 같다."""
        site = self.rig.t / "site"   # 앞 Rig 의 폴더도 테스트가 끝날 때까지 남는다
        site.mkdir()
        (site / "sitecustomize.py").write_text(   # 배경에서 돌면 SIGINT 를 무시하는 채로 물려받는다
            "import signal, sys\nsignal.signal(signal.SIGINT, signal.default_int_handler)\n"
            "signal.signal(signal.SIGUSR1, lambda *a: sys.exit(7))\n", encoding="utf-8")
        for name in ("INT", "USR1"):
            with self.subTest(signal=name):
                self.setUp()
                wt, folder = self.came_home()
                seen = self.rig.t / "state-seen"
                self.leader("cp '%s' '%s'\nkill -%s $PPID\nsleep 1" % (folder / F.STATE_NAME, seen, name), PYTHONPATH=str(site))
                self.assertStays(wt, self.back_both(folder), {"INT": "KeyboardInterrupt", "USR1": "SystemExit"}[name], "자리", "확인하지 못했다")
                self.assertEqual(seen.read_bytes(), (folder / F.STATE_NAME).read_bytes())

    def test_back_that_cannot_write_cleans_nothing(self):   # 판정을 적지 못했으면 결과를 아직 쓴 것이 아니다
        for extra in ((), ("--reported",)):
            with self.subTest(extra=extra):
                self.setUp()
                wt, folder = self.came_home()
                before = (folder / F.STATE_NAME).read_bytes()
                folder.chmod(0o555)
                self.addCleanup(folder.chmod, 0o755)
                got = self.rig.run("back", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(self.rig.repo), "--at", LATER, *extra)
                self.assertEqual((got.returncode, wt.exists(), (folder / F.STATE_NAME).read_bytes()), (3, True, before), got.stdout)
                self.assertNotIn(self.SEAT, got.stdout)
                self.assertFalse((self.rig.t / "hc-called").exists())
                self.assertEqual(len(L.load(self.rig.repo, ROADMAP)["살아 있는 agent"]), 2)

    def test_back_from_an_epic_worktree(self):
        """`--repo` 가 에픽의 워크트리이고, 담당자의 워크트리는 부른 리더의 산 프로세스가 잠갔다 — 거둔다."""
        wt, folder = self.came_home()
        epic = self.rig.t / "epic"
        self.rig.git("worktree", "add", "-q", "-b", "feature/epic", str(epic))
        self.rig.git("worktree", "lock", "--reason", "claude agent agent-a1 (pid %d start x)" % os.getpid(), str(wt))
        got = self.rig.run("back", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(epic), "--at", LATER, "--reported")
        self.assertEqual((got.returncode, wt.exists(), epic.exists()), (0, False, True), got.stdout + got.stderr)
        self.assertEqual([r["이름"] for r in L.load(self.rig.repo, ROADMAP)["살아 있는 agent"]], ["b2"])

    def test_back_says_a_name_it_cannot_print(self):   # 까닭에 든 파일 이름이 UTF-8 이 아니어도 종료 코드가 같다
        wt, folder = self.came_home()
        odd = os.fsencode(str(wt / ".claude" / "quality-gates")) + b"/s\xff"
        try:
            os.makedirs(odd)
        except OSError:
            self.skipTest("이 파일 시스템은 UTF-8 이 아닌 이름을 받지 않는다")
        with open(odd + b"/result.md", "w", encoding="utf-8") as fh:
            fh.write("x")
        self.assertStays(wt, self.back_both(folder))

    def test_back_does_not_guess_the_worker(self):
        for worker in ("", "-", "a1 · b2", " a1"):   # 보내는 중에 끊겼거나, 이름이 될 수 없는 글이다
            with self.subTest(worker=worker):
                self.setUp()
                wt, folder = self.came_home(worker=worker)
                if worker == "-":   # 장부의 빈 칸이다 — 이름을 적지 않은 줄의 자리를 거두지 않는다
                    L.update(self.rig.repo, ROADMAP, SESSION, lambda d: d["살아 있는 agent"][0].update({"이름": "-"}))
                self.assertStays(wt, self.back_both(folder), "상태 파일", "이름")
                self.assertFalse((self.rig.t / "hc-called").exists())

    def test_back_cleans_the_worker_it_was_sent_to(self):
        wt, folder = self.came_home(worker="b2")
        self.back_both(folder)
        self.assertEqual((wt.exists(), (wt.parent / "agent-b2").exists()), (True, False))

    def test_back_with_team_target(self):
        wt, folder = self.came_home(target="t1-plan1")
        said = self.back_both(folder, target="t1-plan1")
        self.assertFalse(wt.exists(), said)

    def test_marker_alone_is_not_obtained(self):   # AC23
        for worker, row in (("", "R1b"), ("a1", "R1e")):
            with self.subTest(worker=worker):
                self.setUp()
                wt, folder = self.came_home(worker=worker, verdict=None)
                lines = self.next()
                self.assertEqual((self.row(lines), self.kind(lines)), (row, "돌아옴"))
                self.assertStays(wt, self.back_both(folder), "결과")
                rv = self.reviews()[-1]
                self.assertEqual((rv.stage, rv.result.kind, rv.result.reason, [a.kind for a in rv.asks]),
                                 ("돌아옴", "얻지 못함", NO_VERDICT, [FAILED]))

    def at_cap_rechecks(self):
        """차례 1(첫 리뷰) · 2(좁은 재리뷰 하나) — 재리뷰로 이어짐으로 닫힘. (c2, c3) 를 낸다."""
        c2 = self.code()
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1", "고친 커밋 " + c2)]))
        c3 = self.code()
        self.put(review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="재리뷰로 이어짐",
                        worker="qg-w2 · " + AT, result=obtained(self.c1, c2),
                        blocking=[finding("지적 2", "고친 커밋 " + c3)]))
        return c2, c3

    def test_back_at_cap_adds_two_max(self):
        cases = {"상한에 닿음": ("defect", True), "막는 지적 없음": ("clean", False)}
        for label, (verdict, asked) in cases.items():
            with self.subTest(case=label):
                self.setUp()
                c2, c3 = self.at_cap_rechecks()
                folder = self.sent("recheck", 3, c2, c3)
                blocking = ["IMPORTANT src/a.py:1 — 값"] if verdict == "defect" else []
                self.rig.write_result(folder, verdict, c2, c3, blocking=blocking)
                rv, _lines = self.came_back()
                self.assertEqual(Q.counted_rechecks(self.reviews()), 2)
                self.assertEqual(ASK_KIND_TWO in [a.kind for a in rv.asks], asked, rv.asks)
                if asked:
                    self.assertEqual(rv.stage, "돌아옴")
                    self.assertEqual([a.id for a in rv.asks if a.kind == ASK_KIND_TWO], ["q-cap"])
        # 질문 글이 남기지 못하는 테스트의 수를 싣고, 그것뿐이면 받지 않을 답을 묻지 않는다.
        for label, blocking, offers in (("섞였다", ["IMPORTANT src/a.py:1 — 값"], True), ("깨진 테스트뿐", [], False)):
            with self.subTest(case="새로 깨진 테스트", blocking=label):
                self.setUp()
                c2, c3 = self.at_cap_rechecks()
                folder = self.sent("recheck", 3, c2, c3)
                self.rig.write_result(folder, "defect", c2, c3, blocking=blocking,
                                      regress=["t.one · NEW_REGRESSION — 고칠 방법: 값", "t.two · NEW_REGRESSION — 고칠 방법: 값"])
                rv, _lines = self.came_back()
                text = [a.text for a in rv.asks if a.kind == ASK_KIND_TWO][0]
                self.assertIn("새로 깨진 테스트 2개", text)
                self.assertEqual("머지 준비" in text, offers, text)
        with self.subTest(case="깨진 테스트뿐인 질문이 뜬 뒤 지적을 되올린다"):  # 바로 위의 「깨진 테스트뿐」 상태에서 잇는다
            rv, _lines = self.recorded([{"kind": "pick", "text": "되올림", "from_order": 3, "pick_kind": "되올린 지적"}])
            self.assertEqual([a.id for a in rv.asks], ["q-cap"])
            self.assertIn("머지 준비", rv.asks[0].text)
            self.assertIn("새로 깨진 테스트 2개", rv.asks[0].text)
            rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, LEAVE)])
            self.assertEqual([f.handling for f in rv.blocking], ["처리 없음", "처리 없음", "사용자가 남김"])
        with self.subTest(case="상한 안 — 좁은 재리뷰 첫째"):
            self.setUp()
            c2 = self.code()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                            blocking=[finding("지적 1", "고친 커밋 " + c2)]))
            folder = self.sent("recheck", 2, self.c1, c2)
            self.rig.write_result(folder, "defect", self.c1, c2, blocking=["IMPORTANT src/a.py:1 — 값"])
            rv, _lines = self.came_back()
            self.assertNotIn(ASK_KIND_TWO, [a.kind for a in rv.asks])

    def test_send_phases(self):
        self.refused(self.send("start"))  # 상태 파일이 없다
        self.put(review("premerge", 1, self.base_sha, self.c1))
        self.refused(self.send("done", "qg-w1"))
        self.refused(self.back())
        self.assertEqual(self.reviews()[-1].stage, "열림")
        self.ok(self.send("start"))
        self.assertEqual((self.reviews()[-1].stage, self.reviews()[-1].worker), ("보내는 중", ""))
        self.refused(self.send("start"))
        self.assertEqual(self.send("done").returncode, 2)
        self.assertEqual(self.send("done", "qg · w1").returncode, 2)
        self.ok(self.send("done", "qg-w1"))
        rv = self.reviews()[-1]
        self.assertEqual((rv.stage, rv.worker), ("보냄", "qg-w1 · " + AT))
        self.refused(self.send("start"))
        self.refused(self.send("done", "qg-w2"))
        self.assertEqual(self.send("start", "qg-w2").returncode, 2)
        self.assertEqual(self.reviews()[-1], rv)

    def test_back_without_pyyaml(self):
        blocker = self.rig.t / "no-yaml"
        blocker.mkdir()
        (blocker / "yaml.py").write_text('raise ImportError("PyYAML 을 막았다")\n', encoding="utf-8")
        folder = self.sent()
        fix = "IMPORTANT src/a.py:1 — 결과 파일의 글 · 고칠 방법: 되돌린다"
        self.rig.write_result(folder, "defect", self.base_sha, self.c1, blocking=[fix])
        self.rig.write_pre_merge(folder, [{"file": "src/a.py", "line": 9, "severity": "IMPORTANT",
                                           "summary": "합치기 전 목록의 글"}])
        rv, lines = self.came_back(env={"PYTHONPATH": str(blocker)})
        self.assertIn(NO_YAML, lines)
        self.assertEqual([f.text for f in rv.blocking], [fix])
        self.assertEqual((rv.result.kind, rv.asks), ("얻음", []))


    # ------------------------------------------------------------ 답 적기 · 닫는 조건

    def record(self, items=None):
        args = ["record", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(self.rig.repo), "--at", LATER,
                "--spec", SPEC]
        if items is not None:
            self.inputs = getattr(self, "inputs", 0) + 1
            path = self.rig.t / ("input-%d.json" % self.inputs)
            path.write_text(json.dumps({"items": items}, ensure_ascii=False), encoding="utf-8")
            args += ["--input", str(path)]
        return self.rig.run(*args)

    def recorded(self, items=None):
        lines = self.ok(self.record(items))
        self.assertTrue(lines and lines[0].startswith("할 일 · "), lines)
        return self.reviews()[-1], lines

    def returned(self, order=1, start=None, end=None, site="premerge", **kw) -> Path:
        start = self.base_sha if start is None else start
        end = self.c1 if end is None else end
        kw.setdefault("result", obtained(start, end))
        return self.put(review(site, order, start, end, stage="돌아옴", worker="qg-w%d · %s" % (order, AT), **kw))

    def state_bytes(self, folder: Path) -> bytes:
        return (folder / F.STATE_NAME).read_bytes()

    def handling_file(self, n=1) -> str:
        return str(self.rig.resource_dir("report", EPIC) / ("handling-%d.md" % n))

    def ret(self, n=1, moved="아직", worker="impl-w1") -> F.ReturnLine:
        return F.ReturnLine(worker=worker, at=AT, path=self.handling_file(n), moved=moved)

    def two_max_returned(self):
        return self.returned(blocking=[finding("지적 1"), finding("지적 2", "반박 — 설계가 그렇게 정했다")],
                             asks=[ask(ASK_KIND_TWO, "q-cap")])

    def test_close_rereview_needs_base_commit(self):
        self.two_max_returned()
        self.code()  # 그 사이 올라온 기준 커밋
        rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, "남은 지적을 적고 머지 준비로 간다")])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT, F.USER_LEFT])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "재리뷰로 이어짐"))

    def test_close_rereview_waits_for_pending_return(self):
        fix = self.code()
        self.returned(blocking=[finding("지적 1", "고친 커밋 " + fix)], returns=[self.ret(1)],
                      asks=[ask(WORKER, "w1")])
        rv, _lines = self.recorded([item_answer("w1", WORKER, "지우지 않는다")])
        self.assertEqual((rv.stage, rv.close_reason), ("돌아옴", ""))  # 처리를 아직 옮기지 않은 「돌려보냄」 이 있다

    def test_close_user_left_without_base_commit(self):
        self.two_max_returned()
        self.spec_only()  # 리더 기록 파일만 바꾼 커밋은 기준 커밋이 아니다
        rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, "남은 지적을 적고 머지 준비로 간다")])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "사용자가 남김"))

    def test_close_without_review(self):
        self.returned(result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
        rv, _lines = self.recorded([item_answer("q-failed", FAILED, "리뷰 없이 머지 준비로 간다")])
        self.assertEqual((rv.stage, rv.close_reason, rv.asks), ("닫힘", "리뷰 없이 감", []))

    def test_close_resend(self):
        self.returned(result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
        rv, _lines = self.recorded([item_answer("q-failed", FAILED, "다시 보낸다")])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "다시 보냄"))
        with self.subTest(case="선택지 밖 답 · 「(권장)」 꼬리"):
            self.setUp()
            folder = self.returned(result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
            before = self.state_bytes(folder)
            for value in ("다시 보낸다 (권장)", "그냥 간다"):
                self.assertEqual(self.record([item_answer("q-failed", FAILED, value)]).returncode, 2, value)
            self.assertEqual(self.state_bytes(folder), before)
            self.setUp()
            folder = self.returned(asks=[ask(WORKER, "w1")])
            before = self.state_bytes(folder)
            proc = self.record([item_answer("w1", WORKER, "지우지 않는다 (권장)")])  # 선택지를 묶지 않는 질문에서도
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            self.assertIn("(권장)", proc.stderr)
            self.assertEqual(self.state_bytes(folder), before)

    def test_close_epic_stop_even_with_asks(self):
        self.returned(blocking=[finding("지적 1", "반박 — 설계가 그렇게 정했다")], returns=[self.ret(1, "옮김")],
                      asks=[ask(WORKER, "w1"), ask(UNFIXED, "q-unfixed-1")])
        rv, _lines = self.recorded([item_answer("q-unfixed-1", UNFIXED, STOP)])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "에픽을 멈춤"))
        self.assertEqual([a.id for a in rv.asks], ["w1"])

    def test_epic_stop_reanswer_reopens(self):
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1", "반박 — 설계가 그렇게 정했다")], returns=[self.ret(1, "옮김")],
                        answers=[answer("q-unfixed-1", UNFIXED, STOP)]))
        rv, _lines = self.recorded([item_answer("q-unfixed-1", UNFIXED, STOP)])  # 같은 답 — 그대로
        self.assertEqual((rv.stage, rv.close_reason, len(rv.answers)), ("닫힘", "에픽을 멈춤", 1))
        rv, _lines = self.recorded([item_answer("q-unfixed-1", UNFIXED, "다시 돌려보낸다")])
        self.assertEqual((rv.stage, rv.close_reason), ("돌아옴", ""))
        self.assertEqual([a.answer for a in rv.answers], [STOP, "다시 돌려보낸다"])
        self.assertEqual(rv.blocking[0].handling, F.RETURNED_AGAIN)
        with self.subTest(case="지적 목록을 얻지 못한 질문"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                            worker="qg-w1 · " + AT, result=failed(), answers=[answer("q-failed", FAILED, STOP)]))
            rv, _lines = self.recorded([item_answer("q-failed", FAILED, "다시 보낸다")])
            self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "다시 보냄"))
            self.assertEqual([a.answer for a in rv.answers], [STOP, "다시 보낸다"])

    def test_fixed_hash_outside_range_reverts(self):
        self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        rv, lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                   {"kind": "handling", "finding": 1, "value": "고친 커밋 deadbeef"}])
        self.assertEqual(rv.blocking[0].handling, F.NO_HANDLING)
        self.assertEqual(rv.returns[0].moved, "옮겼으나 범위 밖 커밋")
        self.assertIn(OUT_OF_RANGE % "deadbeef", lines)
        self.assertEqual((rv.stage, rv.asks), ("돌아옴", []))  # 쓸 처리 없이 끝난 첫 번째 — 다시 돌려보낼 차례
        with self.subTest(case="범위 안의 고친 커밋은 남는다"):
            self.setUp()
            self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
            fix = self.code()
            rv, lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                       {"kind": "handling", "finding": 1, "value": "고친 커밋 " + fix[:10]}])
            self.assertEqual((rv.blocking[0].handling, rv.returns[0].moved), ("고친 커밋 " + fix[:10], "옮김"))
            self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "재리뷰로 이어짐"))
            self.assertFalse([x for x in lines if x.startswith("알림 · 적어 낸")], lines)
        with self.subTest(case="여러 줄 처리 값"):
            self.setUp()
            folder = self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
            before = self.state_bytes(folder)
            proc = self.record([{"kind": "return_moved", "value": "옮김"},
                                {"kind": "handling", "finding": 1, "value": "반박 — 첫 줄\n둘째 줄"}])
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            self.assertIn("한 줄", proc.stderr)
            for bad in ("고쳤다", F.USER_LEFT):
                self.assertEqual(self.record([{"kind": "return_moved", "value": "옮김"},
                                              {"kind": "handling", "finding": 1, "value": bad}]).returncode, 2, bad)
            self.assertEqual(self.state_bytes(folder), before)

    def fixed(self, commit):
        return [{"kind": "return_moved", "value": "옮김"},
                {"kind": "handling", "finding": 1, "value": "고친 커밋 " + commit}]

    def fix_on_another_branch(self) -> str:
        """고친 커밋을 다른 브랜치에만 두고 리뷰받는 브랜치로 돌아온다."""
        self.rig.git("checkout", "-q", "-b", "elsewhere")
        fix = self.code()
        self.rig.git("checkout", "-q", HEAD)
        return fix

    def test_record_refuses_when_the_fix_commit_is_not_in_this_checkout(self):
        folder = self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        fix = self.fix_on_another_branch()
        before = self.state_bytes(folder)
        for given in (fix, fix[:10]):
            said = "\n".join(self.refused(self.record(self.fixed(given))))
            self.assertIn(given, said)
            self.assertIn(self.rig.sha()[:12], said)
            self.assertEqual(self.state_bytes(folder), before)

    def test_record_accepts_the_new_hash_after_a_rebase(self):
        self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        old = self.code()
        new = self.rig.rewrite_branch()
        self.refused(self.record(self.fixed(old)))
        rv, _lines = self.recorded(self.fixed(new))
        self.assertEqual((rv.blocking[0].handling, rv.stage, rv.close_reason),
                         ("고친 커밋 " + new, "닫힘", "재리뷰로 이어짐"))

    def all_states(self) -> dict:
        return {p: p.read_bytes() for p in self.rig.report_root.glob("*/" + F.STATE_NAME)}

    def second_returned(self, *others, **kw) -> str:
        """차례 1(닫힘) 뒤 차례 2 의 지적 1 이 고친 커밋으로 적혀 있다 — 나머지 지적은 `others`. 그 해시를 낸다."""
        c2 = self.code()
        self.put(self.closed_rereview("고친 커밋 " + c2))
        fix = self.code()
        self.returned(2, self.c1, c2, site="recheck", blocking=[finding("지적 1", "고친 커밋 " + fix), *others], **kw)
        return fix

    def test_record_with_input_refuses_when_a_written_fix_is_not_in_this_checkout(self):
        rebuttal = {"kind": "handling", "finding": 2, "value": "반박 — 설계가 그렇게 정했다"}
        moved = {"kind": "return_moved", "value": "옮김"}
        cases = (
            ("물을 것", (finding("지적 2", "반박 — 설계가 그렇게 정했다"),), {"asks": [ask(UNFIXED, "q-unfixed-1")]},
             ([item_answer("q-unfixed-1", UNFIXED, "다시 돌려보낸다")], [item_answer("q-unfixed-1", UNFIXED, STOP)])),
            ("돌려보낼 것", (finding("지적 2"),), {},
             ([urgent(LEAVE)], [{"kind": "stop_rule", "text": "두 번 뒤 멈춘다"}],
              [{"kind": "pick", "text": "제안", "from_order": 2, "pick_kind": "고른 제안"}],
              [{"kind": "return", "worker": "impl-w2", "handling_file": self.handling_file(2)}])),
            ("돌려보냄", (finding("지적 2", F.RETURNED_AGAIN),), {"returns": [self.ret(1, "옮김"), self.ret(2)]},
             ([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}], [moved, rebuttal],
              [moved, dict(rebuttal, finding=1, value="고친 커밋 " + self.c1)])))
        for label, others, kw, inputs in cases:
            self.setUp()
            fix = self.second_returned(*others, **kw)
            self.rig.git("checkout", "-q", "--detach", self.c1)     # 리뷰받는 브랜치가 아닌 자리
            before = self.all_states()
            self.assertEqual(len(before), 2)
            for items in inputs:
                with self.subTest(case=label, kind=items[-1]["kind"]):
                    said = "\n".join(self.refused(self.record(items)))
                    self.assertIn(fix, said)
                    self.assertIn(self.c1[:12], said)
                    self.assertEqual(self.all_states(), before)
            self.rig.git("checkout", "-q", HEAD)                    # 짝 — 맞는 자리에서는 받는다
            with self.subTest(case=label, place="리뷰받는 브랜치"):
                self.ok(self.record(inputs[0]))

    def test_written_fix_after_a_rebase_goes_on_through_a_bare_record(self):
        with self.subTest(case="옮길 돌려보냄이 있다 — 이미 적힌 해시와 이번 해시가 섞임"):
            old = self.second_returned(finding("지적 2", F.RETURNED_AGAIN), returns=[self.ret(1, "옮김"), self.ret(2)])
            new = self.rig.rewrite_branch()

            def both(one, two):
                return [{"kind": "return_moved", "value": "옮김"}] + [
                    {"kind": "handling", "finding": n, "value": "고친 커밋 " + h} for n, h in ((1, one), (2, two)) if h]

            said = "\n".join(self.refused(self.record(both(None, old[:9]))))
            self.assertIn("지적 1 의 " + old, said)
            self.assertIn("지적 2 의 " + old[:9], said)
            rv, lines = self.recorded()
            self.assertEqual([f.handling for f in rv.blocking], [F.NO_HANDLING, F.RETURNED_AGAIN])
            self.assertIn(OUT_OF_RANGE % old, lines)
            rv, _lines = self.recorded(both(new, new))
            self.assertEqual((rv.close_reason, {f.handling for f in rv.blocking}), ("재리뷰로 이어짐", {"고친 커밋 " + new}))
        with self.subTest(case="닫힌 리뷰 — 다시 돌려보내 새 해시를 받는다"):
            self.setUp()
            old = self.code()
            self.put(self.closed_rereview("고친 커밋 " + old))
            new = self.rig.rewrite_branch()
            pick = [{"kind": "pick", "text": "제안", "from_order": 1, "pick_kind": "고른 제안"}]
            self.refused(self.record(pick))
            self.recorded()
            self.assertEqual(self.row(self.next()), "R7d")
            self.recorded([{"kind": "return", "worker": "impl-w2", "handling_file": self.handling_file(2)}])
            rv, _lines = self.recorded(self.fixed(new))
            self.assertEqual((rv.close_reason, rv.blocking[0].handling), ("재리뷰로 이어짐", "고친 커밋 " + new))
            self.recorded(pick)
        with self.subTest(case="멈춘 에픽 — 다른 답으로 이어 간다"):
            self.setUp()
            old = self.second_returned(finding("지적 2", "반박 — 설계가 그렇게 정했다"), returns=[self.ret(1, "옮김")],
                                       asks=[ask(UNFIXED, "q-unfixed-1")])
            self.recorded([item_answer("q-unfixed-1", UNFIXED, STOP)])
            self.rig.rewrite_branch()
            again = [item_answer("q-unfixed-1", UNFIXED, "다시 돌려보낸다")]
            self.refused(self.record(again))
            rv, _lines = self.recorded()
            self.assertEqual((rv.close_reason, rv.blocking[0].handling), ("에픽을 멈춤", F.NO_HANDLING))
            rv, _lines = self.recorded(again)
            self.assertEqual([f.handling for f in rv.blocking], [F.NO_HANDLING, F.RETURNED_AGAIN])
            self.assertEqual(self.row(self.next()), "R7d")

    def test_urgent_stop_after_a_rebase_can_go_on(self):
        """급한 배포로 멈춘 리뷰를 되돌리면 빈 돌려보냄이 두 번째가 된다 — 질문은 에픽을 다시 이은 뒤에만 생긴다."""
        def stopped():
            self.setUp()
            self.returned(blocking=[finding("지적 1"), finding("지적 2")],
                          returns=[self.ret(1, "처리 파일 없이 끝남"), self.ret(2)])
            self.recorded([{"kind": "return_moved", "value": "옮김"},
                           {"kind": "handling", "finding": 1, "value": "고친 커밋 " + self.code()},
                           {"kind": "handling", "finding": 2, "value": F.NO_HANDLING}])
            self.recorded([urgent(STOP)])
            self.rig.rewrite_branch()
            self.refused(self.record([urgent(LEAVE)]))
            for _ in range(2):                                       # 두 번 불러도 같다
                rv, _lines = self.recorded()
                self.assertEqual((rv.close_reason, rv.asks, [f.handling for f in rv.blocking]),
                                 ("에픽을 멈춤", [], [F.NO_HANDLING] * 2))
                self.assertEqual(self.row(self.next()), "R2")

        with self.subTest(case="남기고 간다"):
            stopped()
            rv, _lines = self.recorded([urgent(LEAVE)])
            self.assertEqual((rv.asks, {f.handling for f in rv.blocking}), ([], {F.USER_LEFT}))
        with self.subTest(case="고친 뒤 간다 — 두 번째 빈 돌려보냄의 질문이 그때 나온다"):
            stopped()
            rv, _lines = self.recorded([urgent(FIX)])
            self.assertEqual((rv.stage, [a.id for a in rv.asks]), ("돌아옴", ["q-unfixed-2"]))
            self.assertEqual(self.row(self.next()), "R4")
            rv, _lines = self.recorded([item_answer("q-unfixed-2", UNFIXED, "다시 돌려보낸다")])
            self.assertEqual((rv.asks, {f.handling for f in rv.blocking}), ([], {F.RETURNED_AGAIN}))
            self.assertEqual(self.row(self.next()), "R7d")
        with self.subTest(case="다른 말로 다시 멈춘다 — 그 뒤에도 이어진다"):
            stopped()
            rv, _lines = self.recorded([urgent(STOP, "아직 멈춰 두자")])
            self.assertEqual((rv.close_reason, rv.asks), ("에픽을 멈춤", []))
            rv, _lines = self.recorded([urgent(LEAVE)])
            self.assertEqual({f.handling for f in rv.blocking}, {F.USER_LEFT})

    def test_written_unknown_hash_is_reverted_with_input_too(self):
        self.returned(blocking=[finding("지적 1", "고친 커밋 deadbeef"), finding("지적 2", "반박 — 설계가 그렇게 정했다")],
                      returns=[self.ret(1, "옮김")], asks=[ask(UNFIXED, "q-unfixed-1")])
        rv, lines = self.recorded([item_answer("q-unfixed-1", UNFIXED, "다시 돌려보낸다")])
        self.assertEqual([f.handling for f in rv.blocking], [F.NO_HANDLING, F.RETURNED_AGAIN])
        self.assertIn(OUT_OF_RANGE % "deadbeef", lines)

    def test_next_without_base_commits_names_the_place_it_looked_at(self):
        self.put(self.closed_rereview("고친 커밋 " + self.code()))
        self.rig.git("checkout", "-q", "--detach", self.c1)         # 브랜치는 그대로다 — 자리만 틀렸다
        lines = self.next()
        self.assertEqual(self.row(lines), "R7f")
        self.assertIn("--repo", lines[0])
        self.assertIn(self.c1[:12], lines[0])

    def test_unknown_hash_is_still_reverted(self):
        self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        rv, lines = self.recorded(self.fixed("deadbeef"))
        self.assertEqual((rv.blocking[0].handling, rv.returns[0].moved), (F.NO_HANDLING, "옮겼으나 범위 밖 커밋"))
        self.assertIn(OUT_OF_RANGE % "deadbeef", lines)

    # ---- 남긴 지적과 그 뒤의 커밋

    def leave_all(self):
        return self.recorded([item_answer("q-cap", ASK_KIND_TWO, LEAVE)])

    def test_left_findings_close_when_only_records_changed(self):
        self.two_max_returned()
        self.rig.commit({"docs/superpowers/specs/other-design.md": "# 다른 설계\n", "CHANGELOG.md": "# 바뀐 것\n"}, "docs")
        rv, _lines = self.leave_all()
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "사용자가 남김"))
        self.assertEqual(self.gate_reasons(), [])

    def test_left_findings_still_recheck_when_code_changed(self):
        self.two_max_returned()
        docs = self.rig.commit({"CHANGELOG.md": "# 바뀐 것\n"}, "docs")
        both = self.rig.commit({"CHANGELOG.md": "# 또\n", "src/a.py": "a = 9\n"}, "code and docs")
        rv, lines = self.leave_all()
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "재리뷰로 이어짐"))
        self.assertEqual(self.gate_reasons(), [7])
        for said in ("\n".join(lines), "\n".join(self.next())):
            self.assertIn(both[:8], said)
            self.assertNotIn(docs[:8], said)
        with self.subTest(case="리뷰받은 코드 커밋을 브랜치에서 뺐다"):
            self.setUp()
            self.two_max_returned()
            self.rig.git("reset", "-q", "--hard", self.base_sha)
            self.rig.commit({"CHANGELOG.md": "# 바뀐 것\n"}, "docs")
            rv, _lines = self.leave_all()
            self.assertEqual((rv.close_reason, self.gate_reasons()), ("재리뷰로 이어짐", [7]))

    def test_a_fixed_finding_always_rechecks(self):
        fix = self.rig.commit({"CHANGELOG.md": "# 바뀐 것\n"}, "docs")
        self.returned(blocking=[finding("지적 1", "고친 커밋 " + fix), finding("지적 2", "반박 — 설계가 그렇게 정했다")],
                      asks=[ask(ASK_KIND_TWO, "q-cap")])
        rv, _lines = self.leave_all()
        self.assertEqual([f.handling for f in rv.blocking], ["고친 커밋 " + fix, F.USER_LEFT])
        self.assertEqual((rv.close_reason, self.gate_reasons()), ("재리뷰로 이어짐", [7]))

    def test_records_only_by_path(self):
        dirs = ("docs/superpowers/specs/", "docs/superpowers/plans/", str(Path(ROADMAP).parent))

        def only(start, record_dirs=dirs) -> bool:
            return Q.GitState(self.rig.repo, self.rig.sha(), Q.exclusions(spec=SPEC), start,
                              record_dirs=record_dirs).records_only

        def move(old, new) -> str:
            (self.rig.repo / new).parent.mkdir(parents=True, exist_ok=True)
            self.rig.git("mv", old, new)
            return "mv"

        self.rig.commit({"src/moved.py": "m = 1\n", "docs/superpowers/plans/tool.md": "t\n"}, "ready")
        for label, paths, want in (
                ("계획 폴더", {"docs/superpowers/plans/p.md": "p\n"}, True),
                ("로드맵 폴더", {str(Path(ROADMAP).parent / "A1.md"): "a\n"}, True),
                ("어느 폴더의 CHANGELOG · README", {"plugins/x/CHANGELOG.md": "c\n", "README.md": "r\n"}, True),
                ("다른 로드맵 폴더", {"docs/superpowers/roadmaps/other/A1.md": "a\n"}, False),
                ("이름이 앞만 같은 폴더", {"docs/superpowers/specs-x/a.md": "x\n"}, False),
                ("이름이 뒤만 같은 파일", {"docs/MY-README.md": "x\n"}, False),
                ("한글 이름의 코드", {"src/가.py": "x\n"}, False)):
            with self.subTest(case=label):
                start = self.rig.sha()
                self.rig.commit(paths, label)
                self.assertIs(only(start), want)
        for label, old, new in (("코드를 기록 폴더로 옮김", "src/moved.py", "docs/superpowers/specs/moved.py"),
                                ("기록을 코드 폴더로 옮김", "docs/superpowers/plans/tool.md", "src/tool.md")):
            with self.subTest(case=label):
                start = self.rig.sha()
                move(old, new)
                self.rig.git("commit", "-q", "-m", label)
                self.assertFalse(only(start))
        with self.subTest(case="코드를 바꿨다가 되돌림"):
            start = self.rig.sha()
            self.rig.commit({"src/a.py": "a = 7\n"}, "change")
            self.rig.git("revert", "--no-edit", "HEAD")
            self.assertFalse(only(start))
        with self.subTest(case="폴더 목록이 빔"):
            start = self.rig.sha()
            self.rig.commit({"README.md": "r2\n"}, "readme")
            self.assertTrue(only(start, ()))
            self.rig.commit({"docs/superpowers/plans/p.md": "p2\n"}, "plan")
            self.assertFalse(only(start, ()))
            self.assertFalse(only(start, ("", ".", "/")))
        with self.subTest(case="그 사이 커밋 없음"):
            self.assertFalse(only(self.rig.sha()))
        with self.subTest(case="git 이 답하지 못함"), self.assertRaises(Q.GitError):
            only("0" * 40)

    def test_records_only_with_merge(self):
        def merged(paths, resolve=None) -> bool:
            """기본 브랜치에 `paths` 를 커밋해 합친다. `resolve` 는 합치면서 손으로 더한 파일. 기록만 바뀌었다고 읽나."""
            self.setUp()
            self.rig.git("checkout", "-q", BASE)
            self.rig.commit(paths, "trunk")
            self.rig.git("checkout", "-q", HEAD)
            self.rig.git("merge", "-q", "--no-ff", "--no-commit", BASE)
            self.rig.commit(resolve or {}, "merge trunk")
            self.assertEqual(len(self.rig.git("rev-list", "--merges", self.c1 + "..HEAD").split()), 1)
            return Q.GitState(self.rig.repo, self.rig.sha(), Q.exclusions(spec=SPEC), self.c1,
                              record_dirs=("docs/superpowers/plans/",)).records_only

        doc = {"docs/superpowers/plans/p.md": "p\n"}
        self.assertTrue(merged(doc))
        self.assertFalse(merged(dict(doc, **{"src/new.py": "n\n"})))        # 머지가 들여온 코드
        self.assertFalse(merged(doc, {"src/by_hand.py": "h\n"}))           # 머지 커밋이 스스로 더한 코드
        self.assertFalse(merged(doc, {"src/a.py": "a = 1\n"}))             # 리뷰받은 코드를 기본 브랜치 것으로 되돌린 머지

    def repo_settings(self, *lines):
        """기본 브랜치의 레포 설정 파일을 둔다 — 해결자는 origin/HEAD 의 판을 읽는다."""
        self.rig.git("checkout", "-q", BASE)
        self.rig.commit({".devbrew.md": "\n".join(("---",) + lines + ("---", ""))}, "settings")
        self.rig.git("update-ref", "refs/remotes/origin/" + BASE, BASE)
        self.rig.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/" + BASE)
        self.rig.git("checkout", "-q", HEAD)

    def test_broken_repo_settings_leave_only_the_roadmap_folder(self):
        """설정이 깨졌으면 네 명령이 종료 코드의 뜻을 지키고, 까닭을 알리고, 로드맵 폴더만 기록 폴더로 본다."""
        leave = [item_answer("q-cap", ASK_KIND_TWO, LEAVE)]
        for label, lines, named in (("틀린 specs_dir", ("specs_dir: ../x",), "../x"),
                                    ("틀린 plans_dir", ("plans_dir: /abs",), "/abs"),
                                    ("모르는 키", ("specs_dir: design/", "no_such_key: 1"), "no_such_key")):
            def told(proc, rc=0):
                self.assertEqual(proc.returncode, rc, proc.stdout + proc.stderr)
                self.assertIn(named, proc.stderr)
                return proc.stdout.splitlines()

            with self.subTest(case=label, changed="기본 설계문서 · 계획 폴더"):
                self.setUp()
                self.repo_settings(*lines)
                self.two_max_returned()
                self.rig.commit({"docs/superpowers/specs/o.md": "o\n", "docs/superpowers/plans/p.md": "p\n"}, "docs")
                told(self.record(leave))
                self.assertEqual(self.reviews()[-1].close_reason, "재리뷰로 이어짐")
                self.assertEqual(self.row(told(self.rig.run("next", *self.common()))), "R7e")
                self.assertEqual(told(self.gate(), rc=1)[:1], ["관문 · 닫힘"])
                self.folder_of(told(self.open("recheck")))
            with self.subTest(case=label, changed="로드맵 폴더"):
                self.setUp()
                self.repo_settings(*lines)
                self.two_max_returned()
                self.rig.commit({str(Path(ROADMAP).parent / "A1.md"): "a\n"}, "bundle")
                told(self.record(leave))
                self.assertEqual(self.reviews()[-1].close_reason, "사용자가 남김")
                self.assertEqual(told(self.gate()), ["관문 · 열림"])

    def test_record_folders_come_from_the_repo_settings(self):
        self.repo_settings("specs_dir: design/", "plans_dir: plan/")
        self.two_max_returned()
        self.rig.commit({"design/a.md": "a\n", "plan/b.md": "b\n", str(Path(ROADMAP).parent / "A1.md"): "c\n"}, "docs")
        rv, _lines = self.leave_all()
        self.assertEqual((rv.close_reason, self.gate_reasons()), ("사용자가 남김", []))
        with self.subTest(case="설정에 없는 폴더 — 짝"):
            self.rig.commit({"docs/superpowers/specs/other.md": "o\n"}, "not a record here")
            rv, _lines = self.recorded()
            self.assertEqual(rv.close_reason, "재리뷰로 이어짐")

    def test_open_never_moves_previous(self):
        c2 = self.code()
        folder = self.put(self.closed_rereview("고친 커밋 " + c2))
        before = self.state_bytes(folder)
        self.ok(self.open("recheck"))
        self.assertEqual(self.state_bytes(folder), before)
        self.assertEqual([(r.order, r.stage) for r in self.reviews()], [(1, "닫힘"), (2, "열림")])

    def picked_reviews(self, close_reason="막는 지적 없음", **kw):
        """차례 1(첫 리뷰 — 재리뷰로 이어짐) · 차례 2(좁은 재리뷰 — 닫힘). (차례 1 의 보관 폴더, c2) 를 낸다."""
        c2 = self.code()
        first = self.put(self.closed_rereview("고친 커밋 " + c2))
        self.put(review("recheck", 2, self.c1, c2, stage="닫힘", close_reason=close_reason, worker="qg-w2 · " + AT,
                        result=obtained(self.c1, c2), **kw))
        return first, c2

    def test_pick_goes_to_last_review_and_reopens(self):
        first, c2 = self.picked_reviews()
        before = self.state_bytes(first)
        rv, _lines = self.recorded([{"kind": "pick", "text": "SUGGESTION src/a.py:2 — 이름을 바꾼다",
                                     "from_order": 1, "pick_kind": "고른 제안"},
                                    {"kind": "pick", "text": "되올린 지적 원문", "from_order": 2,
                                     "pick_kind": "되올린 지적"}])
        self.assertEqual(self.state_bytes(first), before)
        self.assertEqual((rv.order, rv.stage, rv.close_reason), (2, "돌아옴", ""))
        self.assertEqual([(f.kind, f.text, f.handling, f.from_review) for f in rv.blocking],
                         [("고른 제안", "SUGGESTION src/a.py:2 — 이름을 바꾼다", F.NO_HANDLING, "1"),
                          ("되올린 지적", "되올린 지적 원문", F.NO_HANDLING, "")])
        rv, _lines = self.recorded()  # 차례 2 의 범위로는 그 지적이 닫히지 않는다
        self.assertEqual(rv.stage, "돌아옴")
        self.recorded([{"kind": "return", "worker": "impl-w1", "handling_file": self.handling_file(1)}])
        c3 = self.code()
        rv, _lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                    {"kind": "handling", "finding": 1, "value": "고친 커밋 " + c3},
                                    {"kind": "handling", "finding": 2, "value": "고친 커밋 " + c3}])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "재리뷰로 이어짐"))  # 뒤에 여는 리뷰가 본다
        with self.subTest(case="없는 차례 · 도는 리뷰"):
            self.setUp()
            self.picked_reviews()
            item = {"kind": "pick", "text": "가", "from_order": 3, "pick_kind": "고른 제안"}
            self.refused(self.record([item]))
            self.setUp()
            folder = self.sent()
            before = self.state_bytes(folder)
            self.refused(self.record([dict(item, from_order=1)]))
            self.assertEqual(self.state_bytes(folder), before)

    def at_cap_last(self, **kw) -> Path:
        """차례 1 · 2 재리뷰로 이어짐, 차례 3(좁은 재리뷰 둘째) — 세는 재리뷰가 상한(2)에 닿았다."""
        c2, c3 = self.at_cap_rechecks()
        kw.setdefault("stage", "닫힘")
        if kw["stage"] == "닫힘":
            kw.setdefault("close_reason", "막는 지적 없음")
        return self.put(review("recheck", 3, c2, c3, worker="qg-w3 · " + AT, result=obtained(c2, c3), **kw))

    def test_pick_at_cap_asks_two_max(self):
        self.at_cap_last()
        self.assertEqual((Q.counted_rechecks(self.reviews()), Q.cap(self.reviews())), (2, 2))
        pick = {"kind": "pick", "text": "제안 — 이름을 바꾼다", "from_order": 3, "pick_kind": "고른 제안"}
        rv, _lines = self.recorded([pick])
        self.assertEqual((rv.stage, [(a.kind, a.id) for a in rv.asks]), ("돌아옴", [(ASK_KIND_TWO, "q-cap")]))
        rv, _lines = self.recorded([dict(pick, text="둘째 제안")])
        self.assertEqual([a.kind for a in rv.asks], [ASK_KIND_TWO])  # 두 번 적지 않는다
        self.assertIn("되올린 지적 2개", rv.asks[0].text)  # 떠 있던 질문의 글도 지금 수로 바뀐다
        lines = self.refused(self.record([{"kind": "return", "worker": "impl-w1",
                                           "handling_file": self.handling_file(1)}]))
        self.assertIn("물을 것", lines[0])  # 「두 번까지」 의 답 전에는 돌려보내지 않는다
        rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, "한 번 더 돌려보낸다")])
        self.assertEqual((rv.stage, rv.asks, Q.cap(self.reviews())), ("돌아옴", [], 3))
        with self.subTest(case="상한 안이면 묻지 않는다"):
            self.setUp()
            self.picked_reviews()
            rv, _lines = self.recorded([dict(pick, from_order=2)])
            self.assertEqual(rv.asks, [])
        with self.subTest(case="이미 남기기로 한 지적은 세지 않는다"):
            self.setUp()
            self.at_cap_last(close_reason="사용자가 남김", blocking=[finding("지적 3", F.USER_LEFT)])
            rv, _lines = self.recorded([pick])
            self.assertIn("되올린 지적 1개", rv.asks[0].text)

    def test_return_line_and_empty_return_count(self):
        self.returned(blocking=[finding("지적 1")])

        def send_back(worker, n):
            rv, _lines = self.recorded([{"kind": "return", "worker": worker, "handling_file": self.handling_file(n)}])
            self.assertEqual((rv.returns[-1].worker, rv.returns[-1].moved, rv.returns[-1].at),
                             (worker, "아직", LATER))
            self.assertEqual(rv.returns[-1].path, self.handling_file(n))
            return rv

        send_back("impl-w1", 1)
        self.refused(self.record([{"kind": "return", "worker": "impl-w9", "handling_file": self.handling_file(9)}]))
        rv, _lines = self.recorded([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}])
        self.assertEqual((rv.returns[0].moved, rv.blocking[0].handling, rv.asks),
                         ("처리 파일 없이 끝남", F.NO_HANDLING, []))  # 첫 번째 — 다시 돌려보낼 차례
        send_back("impl-w2", 2)
        rv, lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                   {"kind": "handling", "finding": 1, "value": "고친 커밋 deadbeef"}])
        self.assertIn(OUT_OF_RANGE % "deadbeef", lines)  # 「옮겼으나 범위 밖 커밋」 도 함께 센다 — 두 번째
        self.assertEqual(rv.returns[1].moved, "옮겼으나 범위 밖 커밋")
        self.assertEqual(rv.blocking[0].handling, F.UNTOUCHED_OUT_OF_RANGE)
        self.assertEqual([a.kind for a in rv.asks], [UNFIXED])
        rv, _lines = self.recorded([item_answer(rv.asks[0].id, UNFIXED, "다시 돌려보낸다")])
        self.assertEqual((rv.blocking[0].handling, rv.asks), (F.RETURNED_AGAIN, []))
        send_back("impl-w3", 3)
        rv, _lines = self.recorded([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}])
        self.assertEqual((rv.blocking[0].handling, rv.asks), (F.RETURNED_AGAIN, []))  # 세기가 처음부터
        send_back("impl-w4", 4)
        rv, _lines = self.recorded([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}])
        self.assertEqual(rv.blocking[0].handling, F.UNTOUCHED_NO_FILE)
        self.assertEqual([a.kind for a in rv.asks], [UNFIXED])
        rv, _lines = self.recorded([item_answer(rv.asks[0].id, UNFIXED, "반박을 받아들이고 남긴 지적으로 적는다")])
        self.assertEqual((rv.blocking[0].handling, rv.stage, rv.close_reason), (F.USER_LEFT, "닫힘", "사용자가 남김"))
        with self.subTest(case="반박이 있으면 고치지 않은 막는 지적의 질문"):
            self.setUp()
            self.returned(blocking=[finding("지적 1"), finding("지적 2")], returns=[self.ret(1)])
            rv, _lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                        {"kind": "handling", "finding": 1, "value": "반박 — 설계가 그렇게 정했다"},
                                        {"kind": "handling", "finding": 2, "value": "손대지 않음"}])
            self.assertEqual([a.kind for a in rv.asks], [UNFIXED])
            self.assertEqual(rv.returns[0].moved, "옮김")
            rv, _lines = self.recorded([item_answer(rv.asks[0].id, UNFIXED, "다시 돌려보낸다")])
            self.assertEqual([f.handling for f in rv.blocking], [F.RETURNED_AGAIN, F.RETURNED_AGAIN])
        with self.subTest(case="아직 줄 없이 옮김 · 처리 없이 옮김"):
            self.setUp()
            folder = self.returned(blocking=[finding("지적 1")])
            before = self.state_bytes(folder)
            self.refused(self.record([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}]))
            self.assertEqual(self.record([{"kind": "handling", "finding": 1, "value": "반박"}]).returncode, 2)
            self.assertEqual(self.state_bytes(folder), before)

    def test_no_review_closes_prior_fixed(self):
        c2 = self.code()
        first = review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                       worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                       blocking=[finding("지적 1", "고친 커밋 " + c2), finding("지적 2", F.USER_LEFT)])
        self.put(first)
        self.returned(2, self.c1, c2, site="recheck", result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
        rv, _lines = self.recorded([item_answer("q-failed", FAILED, "리뷰 없이 머지 준비로 간다")])
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "리뷰 없이 감"))
        prior = self.reviews()[0]
        self.assertEqual([f.handling for f in prior.blocking], [F.NO_REVIEW, F.USER_LEFT])
        self.assertEqual((prior.stage, prior.close_reason), ("닫힘", "재리뷰로 이어짐"))
        with self.subTest(case="뒤 리뷰가 이미 본 고친 커밋은 그대로"):
            self.setUp()
            c2, c3 = self.at_cap_rechecks()
            self.returned(3, c2, c3, site="recheck", result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
            self.recorded([item_answer("q-failed", FAILED, "리뷰 없이 머지 준비로 간다")])
            got = self.reviews()
            self.assertEqual(got[0].blocking[0].handling, "고친 커밋 " + c2)
            self.assertEqual(got[1].blocking[0].handling, F.NO_REVIEW)

    def test_reevaluate_after_rewrite(self):
        c2 = self.code()
        folder = self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                                 worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                                 blocking=[finding("지적 1", "고친 커밋 " + c2)], returns=[self.ret(1, "옮김")]))
        before = self.state_bytes(folder)
        self.recorded()  # 기준 커밋이 그대로면 바뀌지 않는다
        self.assertEqual(self.state_bytes(folder), before)
        self.rig.git("reset", "-q", "--hard", self.c1)  # 닫은 뒤 브랜치가 다시 쓰였다
        self.spec_only()
        rv, lines = self.recorded()
        self.assertEqual((rv.stage, rv.close_reason), ("돌아옴", ""))
        self.assertEqual(rv.blocking[0].handling, F.NO_HANDLING)
        self.assertEqual(rv.returns[0].moved, "옮겼으나 범위 밖 커밋")
        self.assertIn(OUT_OF_RANGE % c2, lines)

    def test_record_input_and_stage_refusals(self):
        folder = self.returned(blocking=[finding("지적 1")], asks=[ask(WORKER, "q1")])
        before = self.state_bytes(folder)
        bad_inputs = ([{"kind": "모름"}], [{"kind": ["answer"]}], [{"kind": "answer", "question": "q1"}], ["글"],
                      [dict(item_answer("q1", WORKER, "지우지 않는다"), extra=1)],
                      [{"kind": "handling", "finding": True, "value": "반박"}],
                      [{"kind": "pick", "text": "가", "from_order": 1, "pick_kind": "제안"}])
        for items in bad_inputs:
            self.assertEqual(self.record(items).returncode, 2, items)
        path = self.rig.t / "broken.json"
        path.write_text("{not json", encoding="utf-8")
        args = ["record", "--roadmap", ROADMAP, "--target", TARGET, "--repo", str(self.rig.repo), "--spec", SPEC]
        self.assertEqual(self.rig.run(*args, "--input", str(path)).returncode, 2)
        self.assertEqual(self.rig.run(*args[:-2]).returncode, 2)  # --spec | --job-dir 가 없다
        self.refused(self.record([item_answer("q9", WORKER, "지우지 않는다")]))  # 없는 질문
        self.refused(self.record([item_answer("q1", FAILED, "다시 보낸다")]))  # 종류가 다르다
        self.assertEqual(self.state_bytes(folder), before)
        with self.subTest(case="도는 리뷰 · 담당자가 옮긴 질문"):
            self.setUp()
            self.sent()
            self.refused(self.record())
            self.refused(self.record([item_answer("q1", WORKER, "지우지 않는다")]))
            self.ok(self.record([{"kind": "worker_ask", "question": "w1", "text": "이 파일을 지워도 되나\n둘째 줄"}]))
            rv = self.reviews()[-1]
            self.assertEqual((rv.stage, [(a.kind, a.id, a.text) for a in rv.asks]),
                             ("보냄", [("담당자가 옮긴 질문", "w1", "이 파일을 지워도 되나\n둘째 줄")]))
            self.ok(self.record([item_answer("w1", "담당자가 옮긴 질문", "지우지 않는다")]))
            rv = self.reviews()[-1]
            self.assertEqual((rv.stage, rv.asks, [a.answer for a in rv.answers]), ("보냄", [], ["지우지 않는다"]))
        with self.subTest(case="멈출 조건"):
            self.setUp()
            self.put(review("recheck", 1, self.base_sha, self.c1))
            self.ok(self.record([{"kind": "stop_rule", "text": "두 번 뒤 남는 지적은 통합 리뷰 인계에 적는다"}]))
            self.assertEqual(self.reviews()[-1].stop_rule, "두 번 뒤 남는 지적은 통합 리뷰 인계에 적는다")

    # ------------------------------------------------------------ 관문 · 다음

    def common(self, target=TARGET, exclude=("--spec", SPEC)):
        return ["--roadmap", ROADMAP, "--target", target, "--repo", str(self.rig.repo), "--at", AT, *exclude]

    def gate(self, *extra, **kw):
        return self.rig.run("gate", *self.common(**kw), *extra)

    def gate_reasons(self, *extra, **kw):
        """관문의 걸린 까닭 번호들 — 열렸으면 빈 목록. 닫혔으면 줄마다 「까닭 · <번호> <이름>」 을 본다."""
        proc = self.gate(*extra, **kw)
        lines = proc.stdout.splitlines()
        if proc.returncode == 0:
            self.assertEqual(lines[:1], ["관문 · 열림"], proc.stdout)
            return []
        self.assertEqual((proc.returncode, lines[:1]), (1, ["관문 · 닫힘"]), proc.stdout + proc.stderr)
        got = []
        for line in lines[1:]:
            if line.startswith("까닭 · "):
                number, name = line[len("까닭 · "):].split(" ", 1)
                self.assertEqual(name, Q.REASON_NAMES[int(number)], line)
                got.append(int(number))
        return got

    def next(self, *alive, no_qg=False, **kw):
        args = ["next", *self.common(**kw)]
        for name in alive:
            args += ["--alive", name]
        if no_qg:
            args.append("--no-qg")
        lines = self.ok(self.rig.run(*args))
        self.assertTrue(len(lines) >= 3 and lines[0].startswith("할 일 · ") and lines[1].startswith("줄 · ")
                        and lines[2].startswith("까닭 · "), lines)
        return lines

    @staticmethod
    def row(lines) -> str:
        return lines[1][len("줄 · "):]

    @staticmethod
    def kind(lines) -> str:
        return lines[0].split(" · ")[1]

    @staticmethod
    def asked(lines):
        return [x for x in lines if x.startswith("물을 것 · ")]

    def test_gate_each_reason(self):
        cases = {
            1: [review("premerge", 1, self.base_sha, self.c1)],
            2: [review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                       worker="qg-w1 · " + AT, result=failed(), answers=[answer("q-failed", FAILED, STOP)])],
            3: [review("premerge", 1, self.base_sha, self.c1, stage="돌아옴", worker="qg-w1 · " + AT,
                       result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])],
            4: [review("premerge", 1, self.base_sha, self.c1, stage="돌아옴", worker="qg-w1 · " + AT,
                       result=obtained(self.base_sha, self.c1), asks=[ask(WORKER, "w1")])],
            7: [review("premerge", 1, self.base_sha, self.c1, stage="돌아옴", worker="qg-w1 · " + AT,
                       result=obtained(self.base_sha, self.c1), blocking=[finding("지적 1")])],
            8: [review("asked", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                       worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1))],
        }
        for number, reviews in cases.items():
            with self.subTest(reason=number):
                self.setUp()
                for rv in reviews:
                    self.put(rv)
                self.assertEqual(self.gate_reasons(), [number])
        with self.subTest(reason="3 — 다시 보냄으로 닫히고 새 리뷰 없음"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="다시 보냄",
                            worker="qg-w1 · " + AT, result=failed(), answers=[answer("q-failed", FAILED, "다시 보낸다")]))
            self.assertEqual(self.gate_reasons(), [3])
        with self.subTest(reason="4 와 7 이 함께"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="돌아옴", worker="qg-w1 · " + AT,
                            result=obtained(self.base_sha, self.c1), blocking=[finding("지적 1")],
                            asks=[ask(WORKER, "w1")]))
            self.assertEqual(self.gate_reasons(), [4, 7])
        with self.subTest(reason="7 — 「사용자가 남김」 뿐인데 기준 커밋으로 재리뷰로 이어짐(올라온 커밋이 재리뷰 전)"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                            blocking=[finding("지적 1", F.USER_LEFT)]))
            self.code()
            self.assertEqual(self.gate_reasons(), [7])
        with self.subTest(reason="없음 — 양의 짝"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
            self.assertEqual(self.gate_reasons(), [])

    def test_gate_fixed_finding_closes_by_later_review(self):
        def first(c2):
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                            blocking=[finding("지적 1", "고친 커밋 " + c2)], returns=[self.ret(1, "옮김")]))

        c2 = self.code()
        first(c2)
        self.assertEqual(self.gate_reasons(), [7])  # 그 고침을 본 리뷰가 아직 없다
        self.put(review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="막는 지적 없음",
                        worker="qg-w2 · " + AT, result=obtained(self.c1, c2)))
        self.assertEqual(self.gate_reasons(), [])
        with self.subTest(case="뒤 리뷰가 지적 목록을 얻지 못함"):
            self.setUp()
            c2 = self.code()
            first(c2)
            self.returned(2, self.c1, c2, site="recheck", result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
            self.assertEqual(self.gate_reasons(), [3, 7])
            self.recorded([item_answer("q-failed", FAILED, "리뷰 없이 머지 준비로 간다")])
            self.assertEqual(self.gate_reasons(), [])  # 「리뷰 없이 가기로 함」 으로 닫혔다
            self.assertEqual(self.reviews()[0].blocking[0].handling, F.NO_REVIEW)

    def test_gate_no_qg(self):
        proc = self.gate("--no-qg")
        self.assertEqual((proc.returncode, proc.stdout.splitlines()), (0, [GATE_NO_QG]), proc.stdout)
        self.assertEqual(self.count(), 0)
        self.assertEqual(self.row(self.next(no_qg=True)), "R0")
        self.assertEqual(self.count(), 0)
        self.assertEqual(self.gate_reasons(), [8])  # 인자 없이 상태 파일이 없으면 첫 리뷰 없음
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
        proc = self.gate("--no-qg")
        self.assertEqual((proc.returncode, proc.stdout.splitlines()), (0, ["관문 · 열림", NO_QG_NOTICE]))
        lines = self.next(no_qg=True)
        self.assertEqual(self.row(lines), "R9")
        self.assertIn(NO_QG_NOTICE, lines)
        with self.subTest(case="상태 파일대로 닫힘"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1))
            proc = self.gate("--no-qg")
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(proc.stdout.splitlines(), ["관문 · 닫힘", "까닭 · 1 리뷰가 도는 중", NO_QG_NOTICE])
            lines = self.next(no_qg=True)
            self.assertEqual(self.row(lines), "R1a")
            self.assertIn(NO_QG_NOTICE, lines)
        with self.subTest(case="읽지 못한 상태 파일도 상태 파일이다"):
            self.setUp()
            self.broken_state()
            proc = self.gate("--no-qg")
            self.assertEqual(proc.returncode, 1, proc.stdout)
            self.assertIn(NO_QG_NOTICE, proc.stdout.splitlines())
            lines = self.next(no_qg=True)
            self.assertEqual(self.row(lines), "RX")
            self.assertIn(NO_QG_NOTICE, lines)
            self.assertNotIn(NO_QG_NOTICE, self.next())   # 인자가 없으면 알리지 않는다

    def test_next_failed_review_asks(self):
        folder = self.sent()
        self.rig.write_result(folder, None, self.base_sha, self.c1)
        self.ok(self.back())
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R3a", "사용자 차례"))
        self.assertEqual(self.asked(lines), ["물을 것 · %s · q-failed" % FAILED])
        self.assertEqual(self.gate_reasons(), [3])

    def sending(self) -> Path:
        return self.sent(stage="보내는 중")

    def test_sending_only_pre_files_sends(self):
        folder = self.sending()
        (folder / ".DS_Store").write_bytes(b"\0")      # 숨은 파일 · 폴더는 담당자가 옮긴 파일이 아니다
        (folder / "sub").mkdir()
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R1b", "보냄"))
        self.assertIn("send --phase done --worker", lines[0])
        self.assertNotIn("send --phase start", lines[0])  # 보내는 중에서는 start 가 거절된다
        chooser = [x for x in lines if x.startswith("리더가 가린다 · ")]
        self.assertEqual(len(chooser), 1, lines)
        self.assertIn("qg premerge-%s 1" % TARGET, chooser[0])

    def test_sending_with_moved_file_is_returned(self):
        folder = self.sending()
        (folder / "handler-report.md").write_text("# 담당자 보고\n", encoding="utf-8")
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R1b", "돌아옴"))
        self.assertIn("handler-report.md", lines[0])
        self.ok(self.back())
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R3a", "사용자 차례"))  # 다시 보내지 않는다
        self.assertEqual(self.asked(lines), ["물을 것 · %s · q-failed" % FAILED])
        with self.subTest(case="결과 파일이 있다"):
            self.setUp()
            folder = self.sending()
            self.rig.write_result(folder, "clean", self.base_sha, self.c1)
            lines = self.next()
            self.assertEqual((self.row(lines), self.kind(lines)), ("R1b", "돌아옴"))

    def broken_state(self) -> Path:
        folder = self.rig.archive("qg-%s-premerge-%s-2000-01-01-1" % (EPIC, TARGET))
        text = F.render(review("premerge", 1, self.base_sha, self.c1))
        (folder / F.STATE_NAME).write_text(text.replace("- 단계: 열림", "- 단계: 도는 중"), encoding="utf-8")
        return folder

    def test_gate_unreadable_is_closed(self):
        folder = self.broken_state()
        before = self.state_bytes(folder)
        proc = self.gate()
        lines = proc.stdout.splitlines()
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        self.assertEqual(lines[0], "관문 · 닫힘")
        self.assertTrue(lines[1].startswith("까닭 · 읽지 못함 — "), lines)
        self.assertEqual(self.state_bytes(folder), before)
        F.write_review(folder / F.STATE_NAME, review("premerge", 1, self.base_sha, self.c1))  # 양의 짝
        self.assertEqual(self.gate_reasons(), [1])
        with self.subTest(case="칸끼리 맞지 않음"):
            self.setUp()
            self.code()
            self.put(self.closed_rereview(F.NO_HANDLING))
            proc = self.gate()
            self.assertEqual(proc.returncode, 1)
            self.assertTrue(proc.stdout.splitlines()[1].startswith("까닭 · 칸끼리 맞지 않음 — "), proc.stdout)

    def test_state_file_in_handed_folder_fails_closed(self):
        """되돌리기가 구현 담당자에게 건네는 보고 폴더(`report/<에픽>/` — 처리 파일 옆)에 다음 차례 · 닫힘 ·
        막는 지적 없음 상태 파일을 심어도 관문이 열리지 않는다 — 읽지 못함으로 닫힌다(D20 · Non-goals)."""
        c2 = self.code()
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1", "고친 커밋 " + c2)], returns=[self.ret(1, "옮김")]))
        handed = Path(self.handling_file(1)).parent
        self.rig.write_handling(handed / "handling-1.md", ["1 · 고친 커밋 " + c2])
        self.assertEqual(self.gate_reasons(), [7])
        planted = review("recheck", 2, self.c1, c2, stage="닫힘", close_reason="막는 지적 없음",
                         worker="qg-w2 · " + AT, result=obtained(self.c1, c2))
        F.write_review(handed / F.STATE_NAME, planted)
        proc = self.gate()
        lines = proc.stdout.splitlines()
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        self.assertEqual(lines[0], "관문 · 닫힘")
        self.assertTrue(lines[1].startswith("까닭 · 읽지 못함 — %s" % (handed / F.STATE_NAME)), lines)
        lines = self.next()
        self.assertEqual(self.row(lines), "RX")                          # 상태 보이기 — 심은 파일의 머리 줄도 보인다
        self.assertIn("값 · %s · - 단계: 닫힘" % (handed / F.STATE_NAME), lines)
        before = self.count()
        self.refused(self.open("recheck"), rc=3)
        self.assertEqual(self.count(), before)
        with self.subTest(case="다른 대상의 파일이어도 닫힌다"):
            planted.target, planted.site_tag = "pr99", "recheck-pr99"
            F.write_review(handed / F.STATE_NAME, planted)
            self.assertEqual(self.gate().returncode, 1)
        # 양의 짝 — 같은 파일을 보관 폴더 이름 틀의 폴더에 두면 그 리뷰가 세어 관문이 열린다
        (handed / F.STATE_NAME).unlink()
        planted.target, planted.site_tag = TARGET, "recheck-" + TARGET
        self.put(planted)
        self.assertEqual(self.gate_reasons(), [])

    def test_team_handling_header(self):
        team = ("--job-dir", JOB)
        result = self.rig.repo / JOB / "results" / "impl-2.md"  # 다음 시도의 구현 결과 파일
        line = F.ReturnLine(worker="impl-w1", at=AT, path=str(result))
        self.put(review("premerge", 1, self.base_sha, self.c1, target=JOB_TARGET, stage="돌아옴",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1")], returns=[line]))
        for header, want in ((True, "R7b"), (False, "R7c")):
            with self.subTest(header=header):
                self.rig.write_handling(result, ["1 · 반박 — 설계가 그렇게 정했다"], header=header)
                lines = self.next(target=JOB_TARGET, exclude=team)
                self.assertEqual((self.row(lines), self.kind(lines)), (want, "답 적기"))
                self.assertEqual(any(x.startswith("리더가 가린다 · ") for x in lines), not header, lines)

    def test_worker_question_not_failed(self):
        moved = ask("담당자가 옮긴 질문", "w1", "담당자가 멈춘 질문 — 이 파일을 지워도 되나")
        self.sent(asks=[moved])
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R1c", "사용자 차례"))
        self.assertEqual(self.asked(lines), ["물을 것 · 담당자가 옮긴 질문 · w1"])
        self.assertFalse([x for x in lines if FAILED in x], lines)
        self.ok(self.record([item_answer("w1", "담당자가 옮긴 질문", "지우지 않는다")]))
        self.assertEqual(self.kind(self.next("qg-w1")), "기다린다")
        self.assertEqual(self.row(self.next()), "R1e")
        self.ok(self.back())  # 이어 부를 수 없다 — 결과 파일이 없다
        lines = self.next()
        self.assertEqual(self.row(lines), "R3a")
        self.assertEqual(self.asked(lines), ["물을 것 · %s · q-failed" % FAILED])
        with self.subTest(case="질문 차례 — 지적 목록을 얻지 못함 다음이 담당자가 옮긴 질문"):
            self.setUp()
            self.returned(result=failed(), asks=[moved, ask(FAILED, "q-failed", NO_VERDICT)])
            self.assertEqual(self.asked(self.next()), ["물을 것 · %s · q-failed" % FAILED])
            self.setUp()
            self.returned(asks=[ask(UNFIXED, "q-unfixed-1"), moved])
            self.assertEqual(self.asked(self.next()), ["물을 것 · 담당자가 옮긴 질문 · w1"])
            self.setUp()
            self.returned(asks=[ask(UNFIXED, "q-unfixed-1"), ask(ASK_KIND_TWO, "q-cap"), moved])
            self.assertEqual(self.asked(self.next()), ["물을 것 · 담당자가 옮긴 질문 · w1"])
            self.setUp()
            self.returned(asks=[ask(UNFIXED, "q-unfixed-1"), ask(ASK_KIND_TWO, "q-cap")])
            self.assertEqual(self.asked(self.next()), ["물을 것 · %s · q-cap" % ASK_KIND_TWO])

    def test_halted_and_resplit_wait(self):
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1", "반박 — 설계가 그렇게 정했다")], returns=[self.ret(1, "옮김")],
                        answers=[answer("q-unfixed-1", UNFIXED, STOP)]))
        self.spec_only()
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R2", "사용자 차례"))
        self.assertEqual(self.asked(lines), [])

    def test_closed_but_gate_closed_rows(self):
        with self.subTest(case="다시 보냄 뒤 새 리뷰 없음"):
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="다시 보냄",
                            worker="qg-w1 · " + AT, result=failed(), answers=[answer("q-failed", FAILED, "다시 보낸다")]))
            lines = self.next()
            self.assertEqual((self.row(lines), self.kind(lines)), ("R3b", "열기"))
            self.assertIn("--site premerge", lines[0])

    def test_next_unreadable_state_shows_values(self):
        folder = self.broken_state()
        before = self.state_bytes(folder)
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("RX", "상태 보이기"))
        self.assertTrue(lines[2].startswith("까닭 · 읽지 못함 — "), lines)
        self.assertIn("값 · %s · - 단계: 도는 중" % (folder / F.STATE_NAME), lines)
        self.assertEqual(self.state_bytes(folder), before)
        with self.subTest(case="칸끼리 맞지 않음"):
            self.setUp()
            self.code()
            folder = self.put(self.closed_rereview(F.NO_HANDLING))
            before = self.state_bytes(folder)
            lines = self.next()
            self.assertEqual((self.row(lines), self.kind(lines)), ("RX", "상태 보이기"))
            self.assertTrue(lines[2].startswith("까닭 · 칸끼리 맞지 않음 — "), lines)
            values = [x for x in lines if x.startswith("값 · 차례 1")]
            self.assertTrue(any("재리뷰로 이어짐" in x for x in values), lines)
            self.assertIn("값 · 차례 1 · 막는 지적 1 · %s" % F.NO_HANDLING, lines)
            self.assertEqual(self.state_bytes(folder), before)

    def test_return_wait_then_move(self):
        folder = self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        self.rig.write_handling(self.handling_file(1), ["1 · 반박 — 설계가 그렇게 정했다"])
        lines = self.next("impl-w1")
        self.assertEqual((self.row(lines), self.kind(lines)), ("R7a", "기다린다"))
        before = self.state_bytes(folder)
        self.refused(self.record([{"kind": "return", "worker": "impl-w2", "handling_file": self.handling_file(2)}]))
        self.assertEqual(self.state_bytes(folder), before)  # 다시 돌려보내지 않는다
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R7b", "답 적기"))
        self.assertIn(self.handling_file(1), lines[0])
        for label, header in (("머리 없는 처리 파일", False), ("처리 파일 없음", None)):
            with self.subTest(case=label):
                path = Path(self.handling_file(1))
                if header is None:
                    path.unlink()
                else:
                    self.rig.write_handling(path, ["1 · 반박"], header=False)
                lines = self.next()
                self.assertEqual((self.row(lines), self.kind(lines)), ("R7c", "답 적기"))
                self.assertTrue(any(x.startswith("리더가 가린다 · ") for x in lines), lines)
                self.assertIn("처리 파일 없이 끝남", lines[0])

    def test_next_without_alive_does_not_claim_the_worker_ended(self):
        self.sent()
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R1e", "돌아옴"))
        self.assertIn("qg-w1", lines[0])
        self.assertIn("--alive", lines[0])
        self.assertEqual(self.kind(self.next("qg-w1")), "기다린다")
        for label, header, row in (("처리 파일 있음", True, "R7b"), ("처리 파일 없음", False, "R7c")):
            with self.subTest(case=label):
                self.setUp()
                self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
                if header:
                    self.rig.write_handling(self.handling_file(1), ["1 · 반박"])
                lines = self.next()
                self.assertEqual((self.row(lines), self.kind(lines)), (row, "답 적기"))
                self.assertIn("impl-w1", lines[0])
                self.assertIn("--alive", lines[0])
                self.assertEqual(self.kind(self.next("impl-w1")), "기다린다")

    def test_reverted_commit_notice(self):
        self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
        self.recorded([{"kind": "return_moved", "value": "옮김"},
                       {"kind": "handling", "finding": 1, "value": "고친 커밋 deadbeef"}])
        self.assertEqual(self.reviews()[-1].blocking[0].reverted, "deadbeef")
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines)), ("R7d", "돌려보낸다"))
        self.assertIn(OUT_OF_RANGE % "deadbeef", lines)
        self.recorded([{"kind": "return", "worker": "impl-w2", "handling_file": self.handling_file(2)}])
        fix = self.code()
        rv, _lines = self.recorded([{"kind": "return_moved", "value": "옮김"},
                                    {"kind": "handling", "finding": 1, "value": "고친 커밋 " + fix}])
        self.assertEqual((rv.blocking[0].handling, rv.blocking[0].reverted), ("고친 커밋 " + fix, ""))
        with self.subTest(case="다른 길로 새 처리가 적혀도 비운다 — 알림이 한 바퀴 늦게 나오지 않는다"):
            self.setUp()
            self.returned(blocking=[finding("지적 1")], returns=[self.ret(1)])
            self.recorded([{"kind": "return_moved", "value": "옮김"},
                           {"kind": "handling", "finding": 1, "value": "고친 커밋 deadbeef"}])
            self.recorded([{"kind": "return", "worker": "impl-w2", "handling_file": self.handling_file(2)}])
            rv, _lines = self.recorded([{"kind": "return_moved", "value": "처리 파일 없이 끝남"}])
            self.assertEqual((rv.blocking[0].handling, rv.blocking[0].reverted), (F.UNTOUCHED_NO_FILE, ""))
            rv, _lines = self.recorded([item_answer(rv.asks[0].id, UNFIXED, "다시 돌려보낸다")])
            self.assertEqual((rv.blocking[0].handling, rv.blocking[0].reverted), (F.RETURNED_AGAIN, ""))
            lines = self.next()
            self.assertEqual(self.row(lines), "R7d")
            self.assertFalse([x for x in lines if x.startswith("알림 · 적어 낸")], lines)

    def test_at_cap_no_return_without_two_max_answer(self):
        # 상한에 닿은 PR 에서 「두 번까지」 의 답 없이 돌려보낼 것이 있으면 돌려보내기를 내지 않는다(AC32) —
        # 「돌아옴」 · 「답 적기」 가 그 질문을 적으므로 이 꼴은 칸끼리 맞지 않는 것이고 끝 줄이다(§4 「표가 덮는 것」).
        c2, c3 = self.at_cap_rechecks()
        folder = self.returned(3, c2, c3, site="recheck", blocking=[finding("지적 3")])
        lines = self.next()
        self.assertEqual(self.row(lines), "RX", lines)
        self.assertNotEqual(self.kind(lines), "돌려보낸다")
        rv = self.reviews()[-1]
        rv.answers = [answer("q-cap", ASK_KIND_TWO, "한 번 더 돌려보낸다")]  # 양의 짝 — 「한 번 더」 뒤에는 상한 안
        F.write_review(folder / F.STATE_NAME, rv)
        self.assertEqual(self.row(self.next()), "R7d")

    def test_asked_refused_until_mark(self):
        with self.subTest(case="에픽을 멈춤"):
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                            worker="qg-w1 · " + AT, result=failed(), answers=[answer("q-failed", FAILED, STOP)]))
            before = self.count()
            lines = self.refused(self.open("asked"))
            self.assertEqual(self.count(), before)
            self.assertIn("이름으로 청한 리뷰도 받지 않는다", lines[0])
            self.assertEqual(lines[1:], self.next())  # 그 상태의 「다음」 줄과 같은 할 일
        with self.subTest(case="그 밖의 닫힘은 받는다 — 사용자가 남김"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="사용자가 남김",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                            blocking=[finding("지적 1", F.USER_LEFT)]))
            self.ok(self.open("asked"))

    # ------------------------------------------------------------ 급한 배포

    def test_urgent_leave_opens_gate_after_first_block(self):
        self.returned(blocking=[finding("지적 1"), finding("지적 2")])
        lines = self.next()
        self.assertEqual((self.row(lines), len(urgent_leads(lines))), ("R7d", 1))
        for part in (URGENT, "q-urgent", LEAVE, FIX, STOP, "original"):  # 리더가 record 에 적을 글자
            self.assertIn(part, urgent_leads(lines)[0])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT] * 2)
        self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "사용자가 남김"))
        self.assertEqual([(a.id, a.kind, a.answer, a.answer_text) for a in rv.answers],
                         [("q-urgent", URGENT, LEAVE, "장애라 지금 내보내야 해")])
        self.assertEqual(self.gate_reasons(), [])

    def test_urgent_leaves_picked_and_unfixed_too(self):
        self.returned(blocking=[finding("지적 1", F.RETURNED_AGAIN), finding("지적 2", "반박 — 설계가 그렇게 정했다"),
                                F.Finding(kind="고른 제안", text="제안"), F.Finding(kind="되올린 지적", text="되올림")])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT] * 4)

    def test_urgent_fix_first_returns_without_hint(self):
        self.returned(blocking=[finding("지적 1")])
        self.recorded([urgent(FIX)])
        lines = self.next()
        self.assertEqual((self.row(lines), self.kind(lines), leads(lines)), ("R7d", "돌려보낸다", []))

    def test_urgent_stop(self):
        self.returned(blocking=[finding("지적 1")])
        rv, _lines = self.recorded([urgent(STOP)])
        self.assertEqual((rv.stage, rv.close_reason, self.row(self.next())), ("닫힘", "에픽을 멈춤", "R2"))
        rv, _lines = self.recorded([urgent(FIX, "이어 가자")])  # 멈추게 한 질문에 다른 답 — 다시 돌려보낼 차례
        self.assertEqual((rv.stage, self.row(self.next())), ("돌아옴", "R7d"))
        with self.subTest(case="상한에서 멈춘 뒤 이어 간다"):
            self.setUp()
            self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")], asks=[ask(ASK_KIND_TWO, "q-cap")])
            self.recorded([urgent(STOP)])
            self.recorded([urgent(FIX, "이어 가자")])
            self.assertEqual(self.row(self.next()), "R7d")
        with self.subTest(case="다른 질문이 멈춘 에픽은 그 질문으로 잇는다"):
            self.setUp()
            folder = self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="에픽을 멈춤",
                                     worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                                     blocking=[finding("지적 1", "반박 — 설계가 그렇게 정했다")],
                                     returns=[self.ret(1, "옮김")], answers=[answer("q-unfixed-1", UNFIXED, STOP)]))
            before = self.state_bytes(folder)
            self.refused(self.record([urgent(LEAVE)]))
            self.assertEqual(self.state_bytes(folder), before)

    def test_urgent_leaves_broken_tests_to_fix(self):
        self.returned(blocking=[finding("지적 1"), broken()])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT, F.NO_HANDLING])
        self.assertEqual(self.gate_reasons(), [7])
        self.assertEqual(self.row(self.next()), "R7d")

    def test_urgent_mixed_return_takes_only_open_numbers(self):
        """남긴 지적과 깨진 테스트가 섞이면 처리를 쓸 번호는 return-list 의 것뿐이다 — team 형식의 지시가 기대는 동작."""
        folder = self.returned(blocking=[finding("지적 1"), broken()])
        self.recorded([urgent(LEAVE)])
        listed = "\n".join(self.rendered("return-list", "--handling-file", self.handling_file(1)))
        self.assertIn("막는 지적 2", listed)
        self.assertNotIn("막는 지적 1", listed)
        self.recorded([{"kind": "return", "worker": "impl-w1", "handling_file": self.handling_file(1)}])
        fix = "고친 커밋 " + self.code()
        moved = [{"kind": "return_moved", "value": "옮김"}]
        before = self.state_bytes(folder)
        self.refused(self.record(moved + [{"kind": "handling", "finding": n, "value": fix} for n in (1, 2)]))
        self.assertEqual(self.state_bytes(folder), before)
        rv, _lines = self.recorded(moved + [{"kind": "handling", "finding": 2, "value": fix}])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT, fix])

    def test_urgent_keeps_rereview_of_landed_fix(self):
        fix = self.code()
        self.returned(blocking=[finding("지적 1", "고친 커밋 " + fix), finding("지적 2")])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual([f.handling for f in rv.blocking], ["고친 커밋 " + fix, F.USER_LEFT])
        self.assertEqual(rv.close_reason, "재리뷰로 이어짐")
        self.assertEqual((self.gate_reasons(), self.row(self.next())), ([7], "R7e"))

    def test_urgent_closes_two_max(self):
        for value, extra, row in ((LEAVE, [], "R9"), (FIX, [], "R7d"), (LEAVE, [broken()], "R7d"), (STOP, [], "R2")):
            with self.subTest(value=value, broken=bool(extra)):
                self.setUp()
                self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")] + extra, asks=[ask(ASK_KIND_TWO, "q-cap")])
                lines = self.next()
                self.assertEqual((self.row(lines), len(urgent_leads(lines))), ("R4", 1))
                for part in (URGENT, "q-urgent", "original", "한 번 더 돌려보낸다", FIX):
                    self.assertIn(part, urgent_leads(lines)[0])
                rv, _lines = self.recorded([urgent(value)])
                self.assertEqual(rv.asks, [])
                self.assertEqual(self.row(self.next()), row)

    def test_urgent_at_cap_allows_one_more_rereview(self):
        """상한에서 「급한 배포」 로 답한 뒤 고칠 것이 남은 길 — 고친 커밋의 좁은 재리뷰 한 번을 끝까지 걷는다."""
        cases = {"새로 깨진 테스트가 남았다": (LEAVE, broken(), 2), "고친 뒤 간다": (FIX, finding("지적 4"), 1)}
        for label, (value, second, first_open) in cases.items():
            for verdict in ("clean", "defect"):
                with self.subTest(case=label, verdict=verdict):
                    self.setUp()
                    self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3"), second],
                                     asks=[ask(ASK_KIND_TWO, "q-cap")])
                    self.recorded([urgent(value)])
                    lines = self.next()
                    self.assertEqual((self.row(lines), self.kind(lines)), ("R7d", "돌려보낸다"))
                    self.recorded([{"kind": "return", "worker": "impl-w3", "handling_file": self.handling_file(3)}])
                    fix = self.code()
                    self.rig.write_handling(self.handling_file(3), ["고친 커밋 " + fix])
                    self.assertEqual(self.row(self.next()), "R7b")
                    rv, _lines = self.recorded([{"kind": "return_moved", "value": "옮김"}]
                                               + [{"kind": "handling", "finding": n, "value": "고친 커밋 " + fix}
                                                  for n in range(first_open, 3)])
                    self.assertEqual((rv.stage, rv.close_reason), ("닫힘", "재리뷰로 이어짐"))
                    self.assertEqual((self.row(self.next()), self.gate_reasons()), ("R7e", [7]))
                    folder = self.folder_of(self.ok(self.open("recheck")))
                    self.send("start")
                    self.send("done", "qg-w4")
                    now = self.reviews()[-1]
                    self.rig.write_result(folder, verdict, now.range_start, now.range_end,
                                          blocking=["IMPORTANT src/a.py:1 — 값"] if verdict == "defect" else [])
                    self.came_back()
                    if verdict == "clean":
                        self.assertEqual((self.row(self.next()), self.gate_reasons()), ("R9", []))
                    else:  # 한 번 더 허용한 것이지 상한이 없어진 것이 아니다 — 새 리뷰라 다시 묻는다
                        lines = self.next()
                        self.assertEqual((self.row(lines), len(urgent_leads(lines))), ("R4", 1))

    def test_two_max_leave_keeps_broken_tests_to_fix(self):
        """상한에서 「남은 지적을 적고」 로 답해도 새로 깨진 테스트는 고치러 보낸다(#514) — 좁은 재리뷰 한 번까지 걷는다."""
        for verdict in ("clean", "defect"):
            with self.subTest(verdict=verdict):
                self.setUp()
                self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3"), broken()], asks=[ask(ASK_KIND_TWO, "q-cap")])
                rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, LEAVE)])
                self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT, F.NO_HANDLING])
                self.assertEqual((self.row(self.next()), self.gate_reasons()), ("R7d", [7]))
                self.recorded([{"kind": "return", "worker": "impl-w3", "handling_file": self.handling_file(3)}])
                fix = self.code()
                self.recorded([{"kind": "return_moved", "value": "옮김"},
                               {"kind": "handling", "finding": 2, "value": "고친 커밋 " + fix}])
                folder = self.folder_of(self.ok(self.open("recheck")))
                self.send("start")
                self.send("done", "qg-w4")
                now = self.reviews()[-1]
                self.rig.write_result(folder, verdict, now.range_start, now.range_end,
                                      blocking=["IMPORTANT src/a.py:1 — 값"] if verdict == "defect" else [])
                self.came_back()
                if verdict == "clean":
                    self.assertEqual((self.row(self.next()), self.gate_reasons()), ("R9", []))
                else:  # 한 번 더 허용한 것이지 상한이 없어진 것이 아니다
                    self.assertEqual(self.row(self.next()), "R4")

    def test_two_max_leave_refused_when_only_broken_tests(self):
        folder = self.at_cap_last(stage="돌아옴", blocking=[broken()], asks=[ask(ASK_KIND_TWO, "q-cap")])
        before = self.state_bytes(folder)
        lines = self.refused(self.record([item_answer("q-cap", ASK_KIND_TWO, LEAVE)]))
        self.assertIn("한 번 더 돌려보낸다", lines[0])  # 대신 고를 답을 댄다
        self.assertEqual(self.state_bytes(folder), before)
        self.recorded([item_answer("q-cap", ASK_KIND_TWO, "한 번 더 돌려보낸다")])
        self.assertEqual(self.row(self.next()), "R7d")
        # 그 테스트를 이미 고쳤으면 남길 것도 거절할 것도 없다 — 답을 바꿔도 받는다.
        self.recorded([{"kind": "return", "worker": "impl-w3", "handling_file": self.handling_file(3)}])
        fix = self.code()
        self.recorded([{"kind": "return_moved", "value": "옮김"},
                       {"kind": "handling", "finding": 1, "value": "고친 커밋 " + fix}])
        rv, _lines = self.recorded([item_answer("q-cap", ASK_KIND_TWO, LEAVE)])
        self.assertEqual((rv.close_reason, rv.blocking[0].handling), ("재리뷰로 이어짐", "고친 커밋 " + fix))
        with self.subTest(case="담당자가 반박으로 돌려준 깨진 테스트뿐"):
            self.setUp()
            folder = self.at_cap_last(stage="돌아옴", blocking=[broken(handling="반박 — 흔들리는 테스트다")],
                                      asks=[ask(ASK_KIND_TWO, "q-cap")])
            before = self.state_bytes(folder)
            self.refused(self.record([item_answer("q-cap", ASK_KIND_TWO, LEAVE)]))
            self.assertEqual(self.state_bytes(folder), before)

    def test_urgent_refused_without_writing(self):
        one = [finding("지적 1")]
        cases = {
            "새로 깨진 테스트만": dict(blocking=[broken()]),
            "돌려보낸 담당자가 돈다": dict(blocking=one, returns=[self.ret(1)]),
            "고치지 않은 지적의 질문": dict(blocking=one, asks=[ask(UNFIXED, "q-unfixed-1")]),
            "담당자가 옮긴 질문": dict(blocking=one, asks=[ask(WORKER, "w1")]),
            "「두 번까지」 와 다른 질문이 함께": dict(blocking=one, asks=[ask(ASK_KIND_TWO, "q-cap"), ask(WORKER, "w1")]),
            "막는 지적 없음": dict(),
            "지적 목록을 얻지 못함": dict(result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)]),
        }
        for label, kw in cases.items():
            with self.subTest(case=label):
                self.setUp()
                folder = self.returned(**kw)
                before = self.state_bytes(folder)
                self.assertEqual(urgent_leads(self.next()), [])  # 받지 않는 상태에는 안내도 없다
                for value in (LEAVE, FIX, STOP):
                    self.refused(self.record([urgent(value)]))
                    self.assertEqual(self.state_bytes(folder), before, value)
        with self.subTest(case="리뷰가 도는 중"):
            self.setUp()
            folder = self.sent()
            before = self.state_bytes(folder)
            self.refused(self.record([urgent(LEAVE)]))
            self.assertEqual(self.state_bytes(folder), before)
        bad = {"말이 비었다": urgent(LEAVE, ""), "말이 빈칸뿐이다": urgent(LEAVE, " \n"),
               "다른 정체": dict(urgent(LEAVE), question="q-x"), "틀 밖의 답": urgent("한 번 더 돌려보낸다")}
        self.setUp()
        folder = self.returned(blocking=one)
        before = self.state_bytes(folder)
        for label, item in bad.items():
            with self.subTest(case=label):
                proc = self.record([item])
                self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
                self.assertEqual(self.state_bytes(folder), before)
        self.recorded([urgent(LEAVE)])  # 양의 짝 — 같은 상태에서 꼴이 맞으면 받는다

    def test_urgent_answer_can_change(self):
        self.returned(blocking=[finding("지적 1")])
        self.recorded([urgent(FIX)])
        rv, _lines = self.recorded([urgent(FIX)])  # 같은 답 — 늘지 않는다
        self.assertEqual(len(rv.answers), 1)
        rv, _lines = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])
        self.assertEqual((rv.close_reason, [a.answer for a in rv.answers]), ("사용자가 남김", [FIX, LEAVE]))
        rv, _lines = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])
        self.assertEqual((rv.close_reason, len(rv.answers)), ("사용자가 남김", 2))

    def test_urgent_withdrawn_fix_first_asks_two_max_again(self):
        """상한에서 「고친 뒤 간다」 를 보내기 전에 거두면, 그 뒤 고른 제안은 「두 번까지」 를 다시 묻는다."""
        self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")], asks=[ask(ASK_KIND_TWO, "q-cap")])
        self.recorded([urgent(FIX)])
        self.assertEqual((self.row(self.next()), Q.cap(self.reviews())), ("R7d", 3))
        rv, _lines = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])
        self.assertEqual((rv.close_reason, Q.cap(self.reviews())), ("사용자가 남김", 2))
        rv, _lines = self.recorded([{"kind": "pick", "text": "제안 — 이름을 바꾼다", "from_order": 3,
                                     "pick_kind": "고른 제안"}])
        self.assertEqual([a.kind for a in rv.asks], [ASK_KIND_TWO])
        self.assertEqual(self.row(self.next()), "R4")

    def test_urgent_withdrawn_after_return_can_still_finish(self):
        """「고친 뒤 간다」 로 이미 돌려보낸 뒤 나머지를 남기면, 올라온 고침이 브랜치에서 사라져도 다시 돌려보낼 수 있다."""
        self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3"), finding("지적 4")],
                         asks=[ask(ASK_KIND_TWO, "q-cap")])
        self.recorded([urgent(FIX)])
        self.recorded([{"kind": "return", "worker": "impl-w3", "handling_file": self.handling_file(3)}])
        end = self.reviews()[-1].range_end
        self.recorded([{"kind": "return_moved", "value": "옮김"},
                       {"kind": "handling", "finding": 1, "value": "고친 커밋 " + self.code()},
                       {"kind": "handling", "finding": 2, "value": "반박 — 설계가 그렇게 정했다"}])
        self.recorded([item_answer("q-unfixed-1", UNFIXED, "다시 돌려보낸다")])
        rv, _lines = self.recorded([urgent(LEAVE, "아니다, 그냥 내보내자")])
        self.assertEqual((rv.close_reason, rv.blocking[1].handling), ("재리뷰로 이어짐", F.USER_LEFT))
        self.rig.git("reset", "-q", "--hard", end)  # 닫은 뒤 브랜치가 다시 쓰였다
        self.assertEqual(self.row(self.next()), "R7f")
        rv, _lines = self.recorded()
        self.assertEqual((rv.stage, rv.blocking[0].handling), ("돌아옴", F.NO_HANDLING))
        self.assertEqual(self.row(self.next()), "R7d")

    def test_urgent_again_after_pick(self):
        self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")], asks=[ask(ASK_KIND_TWO, "q-cap")])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual(rv.close_reason, "사용자가 남김")
        rv, _lines = self.recorded([{"kind": "pick", "text": "제안 — 이름을 바꾼다", "from_order": 3,
                                     "pick_kind": "고른 제안"}])
        self.assertEqual([a.kind for a in rv.asks], [ASK_KIND_TWO])
        lines = self.next()
        self.assertEqual((self.row(lines), len(urgent_leads(lines))), ("R4", 1))
        rv, _lines = self.recorded([urgent(LEAVE)])  # 앞 답과 글자가 같아도 바뀔 것이 있다
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT] * 2)
        self.assertEqual((rv.asks, len(rv.answers), rv.close_reason), ([], 2, "사용자가 남김"))
        self.assertEqual(self.gate_reasons(), [])

    def test_urgent_again_after_pick_within_cap(self):
        """상한 안에는 떠 있는 「두 번까지」 가 없다 — 새로 고른 제안만으로도 같은 답을 다시 받는다."""
        self.returned(blocking=[finding("지적 1")])
        self.recorded([urgent(LEAVE)])
        rv, _lines = self.recorded([{"kind": "pick", "text": "제안 — 이름을 바꾼다", "from_order": 1,
                                     "pick_kind": "고른 제안"}])
        self.assertEqual(([f.handling for f in rv.blocking], rv.asks), ([F.USER_LEFT, F.NO_HANDLING], []))
        rv, lines = self.recorded([urgent(LEAVE)])
        self.assertEqual([f.handling for f in rv.blocking], [F.USER_LEFT] * 2)
        self.assertEqual((rv.close_reason, self.row(self.next()), self.gate_reasons()), ("사용자가 남김", "R9", []))

    def test_urgent_leave_at_cap_then_new_commit_reopens_recheck(self):
        """상한에서 남긴 뒤 새 커밋이 올라오면, 「급한 배포」 의 답으로도 좁은 재리뷰를 열 수 있다."""
        self.at_cap_last(stage="돌아옴", blocking=[finding("지적 3")], asks=[ask(ASK_KIND_TWO, "q-cap")])
        rv, _lines = self.recorded([urgent(LEAVE)])
        self.assertEqual((rv.close_reason, Q.cap(self.reviews())), ("사용자가 남김", 2))
        self.code()
        rv, _lines = self.recorded()
        self.assertEqual((rv.close_reason, self.row(self.next())), ("재리뷰로 이어짐", "R7e"))
        self.ok(self.open("recheck"))

    def test_urgent_never_lowers_cap(self):
        self.returned(blocking=[finding("지적 1")])
        self.recorded([urgent(FIX)])
        self.assertEqual(Q.cap(self.reviews()), 2)

    def test_urgent_words_stay_in_state_file(self):
        words = "장애다\n## qg 리뷰\n```\n고객 A 가 멈췄다\n```"
        verdict = "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · " + self.c1[:7]
        self.returned(blocking=[finding("지적 1")], answers=[answer("w1", WORKER, "지우지 않는다")],
                      result=F.Result(kind="얻음", seen_range="%s..%s" % (self.base_sha, self.c1), verdict_line=verdict))
        proc = self.record([urgent(LEAVE, words)])
        self.ok(proc)
        rv = self.reviews()[-1]
        self.assertEqual((rv.answers[-1].answer_text, rv.result.verdict_line), (words, verdict))
        texts = {kind: "\n".join(self.rendered(kind)) for kind in ("pr-body", "team-fence")}
        for kind, text in texts.items():
            self.assertIn("  답 · " + LEAVE, text, kind)
            self.assertIn("- 남긴 지적 · 차례 1 막는 지적 1", text, kind)
            self.assertIn("- 판정 · " + verdict, text, kind)
        texts.update(record=proc.stdout + proc.stderr, next="\n".join(self.next()), gate=self.gate().stdout)
        for name, text in texts.items():
            for part in ("장애다", "고객 A", "답 원문"):
                self.assertNotIn(part, text, name)
        with self.subTest(case="양의 짝 — 다른 질문의 답 원문은 그대로 싣는다"):
            self.setUp()
            self.returned(blocking=[finding("지적 1")], asks=[ask(WORKER, "w1")])
            self.recorded([item_answer("w1", WORKER, "지우지 않는다", "다른 에픽이 쓴다")])
            lines = self.rendered("pr-body")
            self.assertIn("  답 원문", lines)
            self.assertIn("    다른 에픽이 쓴다", lines)

    # ------------------------------------------------------------ 글 짓기

    def render(self, kind, *extra, target=TARGET):
        return self.rig.run("render", "--roadmap", ROADMAP, "--target", target, "--repo", str(self.rig.repo),
                            "--at", AT, "--kind", kind, *extra)

    def rendered(self, kind, *extra, **kw):
        return self.ok(self.render(kind, *extra, **kw))

    def test_render_refuses_approval_kind(self):
        proc = self.render("approval")
        self.assertEqual(proc.returncode, 2)
        why = proc.stderr.partition(" error: ")[2]   # 거절 문장 — 앞의 사용법 줄은 어떤 인자 오류에나 나온다
        for part in ("--kind", "approval", "pr-body", "return-list", "team-fence"):
            self.assertIn(part, why, proc.stderr)

    def test_render_no_qg_without_state_is_refused(self):
        proc = self.render("pr-body", "--no-qg")
        self.refused(proc)
        self.assertNotIn("approval", proc.stdout + proc.stderr)

    def test_render_no_qg_with_state_is_ignored(self):
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
        proc = self.render("pr-body", "--no-qg")
        self.ok(proc)
        self.assertIn(NO_QG_NOTICE, proc.stderr)
        self.assertNotIn(NO_QG_NOTICE, proc.stdout)                  # 알림은 표시 글 밖으로

    def no_review_reviews(self):
        """첫 리뷰(고친 커밋 · 사용자가 남김) 뒤 좁은 재리뷰가 지적 목록을 얻지 못했고 「리뷰 없이 머지 준비로 간다」 를 적었다."""
        c2 = self.code()
        self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                        worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1),
                        blocking=[finding("지적 1\n둘째 줄", "고친 커밋 " + c2), finding("지적 2", F.USER_LEFT)]))
        self.returned(2, self.c1, c2, site="recheck", result=failed(), asks=[ask(FAILED, "q-failed", NO_VERDICT)])
        self.recorded([item_answer("q-failed", FAILED, "리뷰 없이 머지 준비로 간다")])
        self.assertEqual(self.reviews()[-1].close_reason, "리뷰 없이 감")

    def test_pr_body_has_no_review_line(self):
        self.no_review_reviews()
        lines = self.rendered("pr-body")
        self.assertIn("- " + NO_REVIEW_LINE % NO_VERDICT, lines)
        self.assertIn("- 막는 지적 1 · 막는 지적 · %s" % F.NO_REVIEW, lines)
        self.assertIn("- 남긴 지적 · 차례 1 막는 지적 2", lines)
        with self.subTest(case="양의 짝 — 닫힘이 다르면 그 줄이 없다"):
            self.setUp()
            self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="막는 지적 없음",
                            worker="qg-w1 · " + AT, result=obtained(self.base_sha, self.c1)))
            self.assertFalse(any("qg 리뷰 없이 감" in x for x in self.rendered("pr-body")))

    def display_reviews(self) -> list:
        """보관 폴더 둘 · 처리 파일 경로가 든 「돌려보냄」 — 표시 글에 새면 안 되는 값을 품은 리뷰들."""
        c2 = self.code()
        hostile = "지적 1\n- 호출 · premerge-pr99 · 가짜 줄\n## 머리 줄\n```\n원문 · 끝"
        f1 = self.put(review("premerge", 1, self.base_sha, self.c1, stage="닫힘", close_reason="재리뷰로 이어짐",
                             worker="qg-w1 · " + AT, result=F.Result(kind="얻음", seen_range="%s..%s" % (self.base_sha, self.c1),
                                                                    verdict_line="qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · "
                                                                    + self.c1[:7]),
                             blocking=[finding(hostile, "고친 커밋 " + c2)], returns=[self.ret(1, "옮김")],
                             answers=[answer("q1", WORKER, "지우지 않는다")], stop_rule="두 번 뒤에도 남으면 남긴다"))
        f2 = self.returned(2, self.c1, c2, site="recheck", blocking=[finding("지적 2")], returns=[self.ret(2)])
        return [f1, f2]

    def test_display_has_no_paths(self):
        folders = self.display_reviews()
        root = self.rig.report_root
        banned = [str(p) for f in folders for p in (f, f / F.STATE_NAME)]
        banned += [str(p) for p in [root] + list(root.parents) if p == self.rig.t or self.rig.t in p.parents]
        banned += [str(root.relative_to(self.rig.repo)), F.STATE_NAME, "--suite-lock",
                   self.handling_file(1), self.handling_file(2)] + [f.name for f in folders]
        call = re.compile("- 호출 · %s · %s[.][.]%s" % (F.TAG_RE.pattern, F._HASH, F._HASH))
        for kind in ("pr-body", "team-fence"):
            with self.subTest(kind=kind):
                lines = self.rendered(kind)
                text = "\n".join(lines)
                for value in banned:
                    self.assertNotIn(value, text, kind)
                calls = [x for x in lines if x.startswith("- 호출")]
                self.assertEqual(calls, ["- 호출 · premerge-pr12 · %s..%s" % (self.base_sha, self.c1),
                                         "- 호출 · recheck-pr12 · %s..%s" % (self.c1, self.reviews()[1].range_end)])
                for x in calls:
                    self.assertTrue(call.fullmatch(x), x)
                self.assertIn("  - 호출 · premerge-pr99 · 가짜 줄", lines)   # 원문 줄은 들여 써 호출 줄로 읽히지 않는다
                self.assertIn("- 판정 · qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · " + self.c1[:7], lines)
                self.assertIn("- 멈출 조건", lines)
                self.assertIn("  답 · 지우지 않는다", lines)

    def test_return_list_has_handling_path_only(self):
        folder = self.returned(blocking=[finding("지적 1\n```\n둘째 줄"), finding("지적 2", "고친 커밋 " + self.c1),
                                         F.Finding(kind="고른 제안", text="제안 3", handling=F.RETURNED_AGAIN)])
        handling = self.handling_file(1)
        proc = self.render("return-list", "--handling-file", handling)
        lines = self.ok(proc)
        self.assertEqual(lines, ["- 막는 지적 1 · 막는 지적 · 처리 없음", "  지적 1", "  ```", "  둘째 줄",
                                 "- 막는 지적 3 · 고른 제안 · 다시 돌려보냄", "  제안 3", "",
                                 "처리 파일: " + handling,
                                 "이 파일의 `## 지적마다의 처리` 머리 아래에 지적마다의 처리를 쓴다"])
        for value in (str(folder), str(folder / F.STATE_NAME), folder.name, F.STATE_NAME, "worktree 밖"):
            self.assertNotIn(value, proc.stdout)
        self.assertEqual(self.render("return-list").returncode, 2)                         # 처리 파일은 필수
        self.assertEqual(self.render("return-list", "--handling-file", "report/h.md").returncode, 2)
        self.assertEqual(self.render("return-list", "--handling-file", str(folder / "h.md")).returncode, 2)
        self.assertEqual(self.render("pr-body", "--handling-file", handling).returncode, 2)
        with self.subTest(case="돌려보낼 지적이 없으면 받지 않는다"):
            self.setUp()
            self.returned(blocking=[finding("지적 1", "고친 커밋 " + self.c1)])
            self.refused(self.render("return-list", "--handling-file", self.handling_file(1)))

    def test_team_fence_outer_longer(self):
        import section6
        import team_files
        self.returned(blocking=[finding("지적 1\n````\n코드\n````\n```python\nx = 1")])
        body = self.rendered("pr-body")
        lines = self.rendered("team-fence")
        self.assertEqual((lines[0], lines[-1]), ("`````", "`````"))
        self.assertEqual(lines[1:-1], body)
        text = "\n".join(lines)
        spans = section6.fence_spans_in(text)
        self.assertEqual(len(spans), 1, spans)                       # 한 번 열고 한 번 닫는다
        self.assertEqual(spans[0][0], 0)
        self.assertEqual(text[spans[0][1]:].strip(), "")
        self.assertEqual(team_files._outside_fences(lines), ([], False))
        # 음의 짝 — 원문의 가장 긴 백틱 줄과 같은 길이의 펜스는 그 줄에서 일찍 닫힌다(판독기가 이빨이 있다)
        early = ["````"] + body + ["````"]
        outside, _unclosed = team_files._outside_fences(early)
        self.assertNotEqual(outside, [])
        with self.subTest(case="양의 짝 — 백틱 줄이 없으면 세 개"):
            self.setUp()
            self.returned(blocking=[finding("지적 1")])
            lines = self.rendered("team-fence")
            self.assertEqual((lines[0], lines[-1]), ("```", "```"))
            self.assertEqual(team_files._outside_fences(lines), ([], False))


if __name__ == "__main__":
    unittest.main()
