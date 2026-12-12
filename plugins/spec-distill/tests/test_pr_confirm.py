#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pr_confirm.py — PR 전 확인이 승인 기록을 모아 낸다(설계 §4.1 「승인 기록 다시 보이기」 · AC26).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_pr_confirm.py
"""
from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor_ledger as L  # noqa: E402
import pr_confirm as P  # noqa: E402
import qg_review_file as F  # noqa: E402
from conductor_branch_fixture import ALPHA, SID, block, rm, roadmap_text  # noqa: E402
from qg_review_state_fixture import EPIC, GIT_ENV, ROADMAP, Rig  # noqa: E402
from test_leader_seat import TeamRepo  # noqa: E402

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "pr_confirm.py"
SPEC_REL = "docs/superpowers/specs/a1-design.md"
LAST = "하신 적 없는 승인이나 말이 있으면 머지하지 말고 알려 달라."
APPROVE = "- spec 승인 · 2026-12-01 · 「승인 (권장)」"
PARALLEL = "- 병렬 답 · 2026-12-01 · 10:20 · 「병렬 (권장)」 · 준비 에픽 B1"
HEARD = "- 결정 · 2026-12-01 · 「설계 방향을 정함」 · 「담당자 세션에서 들음 · sess-1」"
ASK = "## 실제로 띄운 질문"
ANS = "## 사용자 답"
NONE = "없음 — "
WHOLE = "- 띄운 질문 · 사용자 답 절을 다 찾지 못해 통째로 싣는다 — "
SECTIONS_OLD = ("## spec 승인 줄", "## 병렬 답", "## 담당자 세션에서 들은 말", "## 옮김 기록", "## 머지 앞 품질 게이트")


def design(*record_lines, extra="") -> str:
    body = "# 설계\n\n" + extra + "## 지휘 기록\n\n" + "".join(x + "\n" for x in record_lines)
    return body + "\n## 다음\n\n- 끝\n"


def relay_text(ask="무엇을 고를까", answer="병렬", extra="", orig=""):
    return ("# relay\n\n## 받은 원문\n\n받은 원문 몸\n\n" + orig + ASK + "\n\n" + ask + "\n\n" + ANS + "\n\n" + answer + "\n\n"
            + extra + "## 돌려보낸 글\n\n돌려보낸 몸\n")


def section(lines, head):
    """출력 줄들에서 `head` 절의 줄들(다음 `## ` 머리 앞까지, 머리 줄 제외). 절이 없으면 AssertionError."""
    i = lines.index(head)
    out = []
    for line in lines[i + 1:]:
        if line == LAST or (line.startswith("## ") and line in SECTIONS_OLD + ("## 사람 줄 대조", "## 상태 브랜치 고침")):
            break
        out.append(line)
    while out and out[-1] == "":
        out.pop()
    return out


class OldRepo(unittest.TestCase):
    def setUp(self):
        self.rig = Rig(self)
        self.repo = self.rig.repo
        self.spec = self.repo / SPEC_REL

    def write_design(self, text):
        self.spec.parent.mkdir(parents=True, exist_ok=True)
        self.spec.write_text(text, encoding="utf-8")

    def relay(self, name, text):
        d = self.rig.resource_dir("relay", EPIC)
        (d / name).write_text(text, encoding="utf-8")

    def qg_answer(self, answer="지우지 않는다"):
        rv = F.Review(site="premerge", site_tag="premerge-pr12", target="pr12", order=1, range_start="a" * 40,
                      range_end="b" * 40, stage="닫힘", close_reason="사용자가 남김", worker="qg-w1 · 2026-12-01 10:00",
                      result=F.Result(kind="얻음", seen_range="%s..%s" % ("a" * 40, "b" * 40)),
                      answers=[F.Answer(id="q1", kind="담당자가 옮긴 질문", answer=answer, at="2026-12-01 10:00",
                                        question="이 파일을 지워도 되나")])
        folder = self.rig.archive("qg-A1-premerge-pr12-2000-01-01-1")
        F.write_review(folder / F.STATE_NAME, rv)

    def render(self):
        p = subprocess.run([sys.executable, str(SCRIPT.parent / "qg_review_state.py"), "render", "--roadmap", ROADMAP,
                            "--target", "pr12", "--repo", str(self.repo), "--kind", "approval"],
                           capture_output=True, encoding="utf-8", env=dict(os.environ, **GIT_ENV))
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout.rstrip("\n").split("\n")

    def run_cli(self, *extra, pr="12"):
        args = ["--root", str(self.repo), "--roadmap", ROADMAP, "--epic", EPIC, "--spec", str(self.spec)]
        args += ["--pr", pr] if pr else []
        p = subprocess.run([sys.executable, str(SCRIPT), *args, *extra], capture_output=True, encoding="utf-8",
                           env=dict(os.environ, **GIT_ENV))
        return p

    def ok(self, **kw):
        p = self.run_cli(**kw)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout.rstrip("\n").split("\n")

    def test_old_layout_collects_four(self):   # AC26
        self.write_design(design(APPROVE, PARALLEL, HEARD))
        self.relay("relay-1.md", relay_text())
        self.qg_answer()
        out = self.ok()
        self.assertEqual(out[0], "PR 전 확인 — A1 · PR #12")
        self.assertEqual(out[-1], LAST)
        self.assertEqual(section(out, "## spec 승인 줄"), [APPROVE])
        self.assertEqual(section(out, "## 병렬 답"), [PARALLEL])
        self.assertEqual(section(out, "## 담당자 세션에서 들은 말"), [HEARD])
        relay = section(out, "## 옮김 기록")
        for line in ("- relay-1.md", ASK, "무엇을 고를까", ANS, "병렬"):
            self.assertIn(line, relay)
        gate = section(out, "## 머지 앞 품질 게이트")
        self.assertEqual([x for x in gate if x != "" and x != LAST], self.render())
        self.assertIn("  답 · 지우지 않는다", gate)

    def test_relay_question_and_answer_only(self):   # 사용자 2026-12-05 「띄운 질문과 답만 싣는다」
        self.write_design(design(APPROVE))
        fenced = "```\n## 사용자 답\n펜스 안 줄\n```\n\n"
        text = relay_text(answer="병렬\n\n### 질문 2\n\n둘째 답", extra=fenced, orig=fenced.replace("펜스 안 줄", "받은 원문 펜스 줄"))
        self.relay("relay-1.md", text)
        self.relay("relay-2.md", "# r\n\n## 실제로 띄운 질문 — 둘 다 지휘자가 만든 질문\n\n꼬리 질문\n\n### 사용자 답\n\n단계 다른 답\n\n"
                   "## 돌려보낸 글\n\n돌려보낸 둘째\n")
        out = self.ok()
        relay = section(out, "## 옮김 기록")
        joined = "\n".join(relay)
        self.assertIn("- relay-1.md", relay)
        self.assertNotIn("받은 원문", joined)
        self.assertNotIn("돌려보낸", joined)
        self.assertIn("### 질문 2", relay)             # 몸 안의 더 낮은 머리는 그 절에 든다
        self.assertIn("둘째 답", relay)
        self.assertNotIn("받은 원문 펜스 줄", joined)    # 펜스 안의 `## 사용자 답` 은 머리가 아니다 — 받은 원문 몸이 새어 들지 않는다
        self.assertIn("펜스 안 줄", relay)              # 짝: 고른 절 안의 펜스는 몸으로 그대로 든다
        self.assertIn("## 실제로 띄운 질문 — 둘 다 지휘자가 만든 질문", relay)   # 꼬리 · 단계가 다른 꼴도 절이다
        self.assertIn("### 사용자 답", relay)
        self.assertIn("단계 다른 답", relay)
        self.assertEqual(relay.count("단계 다른 답"), 1)   # 깊은 쪽 머리는 앞 절의 몸으로 겹쳐 싣지 않는다
        self.assertFalse([x for x in relay if x.startswith(WHOLE)])   # 짝: 두 절이 다 있으면 통째 줄이 없다

    def test_relay_partial_or_none_is_whole(self):
        self.write_design(design(APPROVE))
        self.relay("relay-1.md", relay_text())
        self.relay("relay-2.md", "# r\n\n## 받은 원문\n\n원문 둘\n\n" + ANS + "\n\n답만\n")
        self.relay("relay-3.md", "# r\n\n## 받은 원문\n\n원문 셋\n")
        relay = section(self.ok(), "## 옮김 기록")
        notice2 = WHOLE + "relay-2.md(찾은 절: 사용자 답)"
        notice3 = WHOLE + "relay-3.md(찾은 절: 없음)"
        self.assertIn(notice2, relay)
        self.assertIn(notice3, relay)
        self.assertFalse([x for x in relay if x.startswith(WHOLE) and "relay-1.md" in x])
        i2 = relay.index(notice2)
        self.assertEqual(relay[i2 + 1], "- relay-2.md")
        self.assertIn("원문 둘", relay[i2:])
        self.assertIn("원문 셋", relay[relay.index(notice3):])
        self.assertLess(relay.index("- relay-1.md"), i2)    # 이름 차례

    def test_missing_parts_say_none(self):
        self.write_design("# 설계\n\n본문만\n")
        out = self.ok()
        for head in SECTIONS_OLD:
            lines = [x for x in section(out, head) if x]
            self.assertEqual(len(lines), 1, (head, lines))
            self.assertTrue(lines[0].startswith(NONE), (head, lines))
        self.assertIn("상태 파일이 없다", section(out, "## 머지 앞 품질 게이트")[0])   # render 의 까닭을 싣는다
        with self.subTest(case="짝 — 병렬 답 하나만 있으면 그 절만 없음이 아니다"):
            self.write_design(design(PARALLEL))
            out = self.ok()
            self.assertEqual(section(out, "## 병렬 답"), [PARALLEL])
            self.assertTrue(section(out, "## spec 승인 줄")[0].startswith(NONE))

    def test_handwritten_approval_line(self):
        hand = "- 2026-12-01 사용자 spec 승인함"
        no = "- spec 승인 안 함"
        self.write_design(design(hand, no))
        got = section(self.ok(), "## spec 승인 줄")
        self.assertEqual(got, [hand])
        self.assertNotIn(no, got)

    def test_heard_line_is_read_from_both_record_sections(self):   # 기록 규칙: 들음 줄은 `## 결정 기록` 에도 든다
        heard2 = "- 결정 · 2026-12-02 · 「범위를 줄임」 · 「담당자 세션에서 들음 · sess-2」"
        plain = "- 결정 · 2026-12-02 · spec 승인함 · 일반 줄"
        self.write_design("# 설계\n\n## 지휘 기록\n\n" + HEARD + "\n\n## 결정 기록\n\n" + heard2 + "\n" + plain + "\n")
        out = self.ok()
        self.assertEqual(section(out, "## 담당자 세션에서 들은 말"), [HEARD, heard2])
        self.assertNotIn(plain, section(out, "## 담당자 세션에서 들은 말"))      # 음성 — 들음 표시 없는 줄은 안 든다
        self.assertTrue(section(out, "## spec 승인 줄")[0].startswith(NONE))   # 결정 기록의 일반 줄은 승인으로 읽지 않는다
        self.assertEqual(section(out, "## 병렬 답")[0][:len(NONE)], NONE)

    def test_relay_fences_follow_commonmark(self):
        self.write_design(design(APPROVE))
        tilde = "~~~~text\n## 사용자 답\n가짜 승인 (권장)\n~~~~\n\n"
        nested = "````\n```\n## 사용자 답\n안쪽 가짜\n```\n## 사용자 답\n아직 펜스 안\n````\n\n"
        self.relay("relay-1.md", relay_text(orig=tilde + nested))
        joined = "\n".join(section(self.ok(), "## 옮김 기록"))
        self.assertNotIn("가짜", joined)
        self.assertNotIn("아직 펜스 안", joined)
        self.assertIn("병렬", joined)
        self.assertNotIn(WHOLE, joined)
        with self.subTest(case="짝 — 펜스 밖에 같은 머리가 있으면 실린다"):
            self.relay("relay-1.md", relay_text(orig="## 사용자 답\n펜스 밖 줄\n\n"))
            self.assertIn("펜스 밖 줄", "\n".join(section(self.ok(), "## 옮김 기록")))
        with self.subTest(case="안 닫힌 펜스는 끝까지 펜스라 통째로 싣는다"):
            self.relay("relay-1.md", "# r\n\n" + ASK + "\n\n질문\n\n```\n" + ANS + "\n답\n")
            relay = section(self.ok(), "## 옮김 기록")
            self.assertIn(WHOLE + "relay-1.md(찾은 절: 실제로 띄운 질문)", relay)

    def test_deeper_matching_head_keeps_the_outer_section(self):
        self.write_design(design(APPROVE))
        self.relay("relay-1.md", "# r\n\n## 실제로 띄운 질문\n\n질문 몸\n\n### 사용자 답\n\n답 몸\n\n### 보탬\n\n보탬 본문\n\n## 돌려보낸 글\n\n끝\n")
        relay = section(self.ok(), "## 옮김 기록")
        self.assertEqual(relay.count("답 몸"), 1)
        self.assertEqual(relay.count("### 사용자 답"), 1)
        self.assertIn("보탬 본문", relay)
        self.assertNotIn("끝", relay)
        self.assertFalse([x for x in relay if x.startswith(WHOLE)])

    def test_relay_ask_only_is_whole(self):   # 짝 없는 쪽 — 질문 절만 있는 파일
        self.write_design(design(APPROVE))
        self.relay("relay-1.md", "# r\n\n## 받은 원문\n\n원문\n\n" + ASK + "\n\n질문뿐\n")
        relay = section(self.ok(), "## 옮김 기록")
        self.assertEqual(relay[0], WHOLE + "relay-1.md(찾은 절: 실제로 띄운 질문)")
        self.assertIn("원문", relay)

    def test_every_matching_section_is_shown(self):
        self.write_design(design(APPROVE))
        text = relay_text() + "\n## 사용자 답\n\n두 번째 답\n\n## 마무리\n\n빠질 글\n"
        self.relay("relay-1.md", text)
        relay = section(self.ok(), "## 옮김 기록")
        self.assertEqual(relay.count(ANS), 2)
        self.assertIn("두 번째 답", relay)
        self.assertNotIn("빠질 글", relay)

    def test_relay_symlink_is_refused(self):
        self.write_design(design(APPROVE))
        d = self.rig.resource_dir("relay", EPIC)
        target = self.rig.t / "elsewhere.md"
        target.write_text(relay_text(), encoding="utf-8")
        (d / "relay-1.md").symlink_to(target)
        r = self.run_cli()
        self.assertEqual(r.returncode, 3)
        self.assertIn("보통 파일이 아니다", r.stderr)    # 이유까지 — 다른 까닭의 3 이 통과시키지 않는다

    def test_usage_and_unreadable(self):
        self.write_design(design(APPROVE))
        self.assertEqual(self.run_cli(pr=None).returncode, 2)               # 옛 형식은 --pr 가 필요하다
        self.assertEqual(self.run_cli("--job", "J", "--plan", "1").returncode, 2)   # 옛 형식은 --job 을 받지 않는다
        self.spec.unlink()
        self.assertEqual(self.run_cli().returncode, 3)                      # 설계문서를 읽지 못함

    def test_does_not_write(self):
        self.write_design(design(APPROVE, PARALLEL, HEARD))
        self.repo.joinpath(".gitignore").write_text(".claude/\n", encoding="utf-8")
        self.rig.git("add", "-A")
        self.rig.git("commit", "-qm", "design")
        folder = self.rig.machine.parent
        self.assertFalse((folder / "files" / "relay").exists())              # 폴더가 처음부터 없다 — 읽기가 만들면 잡힌다
        self.assertFalse((folder / "files" / "report").exists())

        def snap():
            return {str(p): p.stat().st_mtime_ns for p in sorted(folder.rglob("*"))}, self.spec.stat().st_mtime_ns
        before, status = snap(), self.rig.git("status", "--porcelain")
        self.ok()
        self.assertEqual(snap(), before)
        self.assertEqual(self.rig.git("status", "--porcelain"), status)
        self.assertFalse((folder / "files" / "relay").exists())
        self.assertFalse((folder / "files" / "report").exists())


class TeamCase(TeamRepo):
    JOB = "A1"

    def build(self):
        super().build()
        text = roadmap_text("알파 — 로드맵", block("A1", "가", "feature/a1", deps="없음").replace(
            "- 묶음: A1.md", "- 묶음: jobs/A1/sources.md")).replace("type: roadmap\n", "type: roadmap\nlayout: team\n", 1)
        self.put({rm(ALPHA): text, "docs/superpowers/roadmaps/%s/jobs/A1/sources.md" % ALPHA: "---\ntype: job-sources\njob: A1\nids: [C1]\n---\n"})

    def intent(self, record=("- 결정 · 2026-12-01 · spec 승인함",)):
        path = self.w / "docs" / "superpowers" / "roadmaps" / ALPHA / "jobs" / self.JOB / "INTENT.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# 의도\n\n## 결정 기록\n\n" + "".join(x + "\n" for x in record), encoding="utf-8")
        return path

    def cli(self, *extra, spec=None):
        args = ["--root", str(self.w), "--roadmap", rm(ALPHA), "--epic", "A1", "--spec", str(spec or self.intent())]
        return subprocess.run([sys.executable, str(SCRIPT), *args, *extra], capture_output=True, encoding="utf-8",
                              cwd=str(self.w), env=dict(os.environ, **GIT_ENV))

    def sub(self, script, *args):
        return subprocess.run([sys.executable, str(SCRIPT.parent / script), "--root", str(self.w), *args],
                              capture_output=True, encoding="utf-8", cwd=str(self.w), env=dict(os.environ, **GIT_ENV))

    def test_team_layout_bundles_human_check_and_confirm(self):
        self.foreign_edit()                                              # confirm 이 보일 남의 고침 하나
        hc = self.sub("conductor_ledger.py", "human-check", "--roadmap", rm(ALPHA), "--job", self.JOB)
        cf = self.sub("conductor_branch.py", "confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertIn(hc.returncode, (0, 1), hc.stdout + hc.stderr)
        self.assertEqual(cf.returncode, 1, cf.stdout + cf.stderr)        # 확인할 남의 고침이 있어 보고만 한다
        p = self.cli("--job", self.JOB, "--plan", "1")
        self.assertEqual(p.returncode, 0, p.stderr)
        out = p.stdout.rstrip("\n").split("\n")
        self.assertEqual(out[0], "PR 전 확인 — A1 · A1 계획 1")
        self.assertEqual(out[-1], LAST)
        self.assertEqual(section(out, "## 사람 줄 대조"), hc.stdout.rstrip("\n").split("\n"))
        self.assertEqual(section(out, "## 상태 브랜치 고침"), (cf.stdout + cf.stderr).rstrip("\n").split("\n"))
        self.assertIn("확인할 끝: ", "\n".join(section(out, "## 상태 브랜치 고침")))
        self.assertIn("A1-plan1", "\n".join(section(out, "## 머지 앞 품질 게이트")))   # qg 대상은 <과제>-plan<n>
        self.assertEqual(section(out, "## 담당자 세션에서 들은 말")[0][:len(NONE)], NONE)
        self.assertNotIn("## 병렬 답", out)
        self.assertEqual(self.cli("--pr", "5").returncode, 2)           # team 은 --pr 를 받지 않는다
        self.assertEqual(self.cli("--job", self.JOB).returncode, 2)     # --plan 이 없다

    def test_team_heard_line_is_listed(self):
        heard = "- 결정 · 2026-12-01 · 「설계 방향을 정함」 · 「담당자 세션에서 들음 · sess-1」"
        p = self.cli("--job", self.JOB, "--plan", "1", spec=self.intent(record=("- 결정 · 2026-12-01 · 일반 줄", heard)))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(section(p.stdout.rstrip("\n").split("\n"), "## 담당자 세션에서 들은 말"), [heard])

    def test_team_without_marker_holder_says_none(self):
        import conductor_state as cs
        from state_path import state_root
        (cs.machine_dir(state_root(str(self.w)), rm(ALPHA)) / cs.MARKER).unlink()
        out = self.cli("--job", self.JOB, "--plan", "1").stdout.rstrip("\n").split("\n")
        self.assertTrue(section(out, "## 상태 브랜치 고침")[0].startswith(NONE + "이 로드맵의 지휘 표지"))
        with self.subTest(case="짝 — 표지가 있으면 confirm 이 낸 줄을 싣는다"):
            self.claim()
            out = self.cli("--job", self.JOB, "--plan", "1").stdout.rstrip("\n").split("\n")
            self.assertFalse(section(out, "## 상태 브랜치 고침")[0].startswith(NONE))

    def test_team_human_check_rc1_is_still_shown(self):   # human-check 의 1(지나지 못한 줄)은 보일 내용이다 — 경계(하위 프로세스)만 바꾼다
        real = P._run
        shown = ["판정 줄 하나", "    사유: 시험"]

        def fake(script, *args):
            if script == "conductor_ledger.py":
                return subprocess.CompletedProcess([script], 1, "\n".join(shown) + "\n", "")
            return real(script, *args)
        with mock.patch.object(P, "_run", fake):
            out = P.collect(self.w, rm(ALPHA), "A1", self.intent(), job=self.JOB, plan="1")
        self.assertEqual(section(out, "## 사람 줄 대조"), shown)
        with self.subTest(case="짝 — rc 3 은 읽지 못함으로 멈춘다"):
            def broken(script, *args):
                if script == "conductor_ledger.py":
                    return subprocess.CompletedProcess([script], 3, "", "깨짐\n")
                return real(script, *args)
            with mock.patch.object(P, "_run", broken), self.assertRaises(L.Fail) as ctx:
                P.collect(self.w, rm(ALPHA), "A1", self.intent(), job=self.JOB, plan="1")
            self.assertEqual(ctx.exception.rc, 3)

    def test_team_confirm_is_read_only(self):   # confirm 은 --confirmed 없이만 부른다 — 확인한 끝을 쓰지 않는다
        self.foreign_edit()
        import conductor_state as cs
        from state_path import state_root
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        before, rows = path.read_bytes(), self.rows()
        self.assertEqual(self.cli("--job", self.JOB, "--plan", "1").returncode, 0)
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(self.rows(), rows)
        tip = self.tip()                                                 # 양의 짝 — --confirmed 를 주면 같은 비교가 달라진다
        done = self.sub("conductor_branch.py", "confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", tip)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
