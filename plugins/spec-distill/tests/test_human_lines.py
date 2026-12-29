#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""human_lines.py — 사람 줄의 꼴 · 통과 라벨 표 · 본문(git 없이, AC7 · AC8).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_human_lines.py
"""
from __future__ import annotations

import argparse
import ast
import calendar
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[3]
SCRIPTS = REPO / "plugins" / "spec-distill" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from path_charset import need_utf8_paths  # noqa: E402
import human_lines as H  # noqa: E402
import team_files as F  # noqa: E402
import conductor_toc as TOC  # noqa: E402
import conductor_ledger as CL  # noqa: E402
import conductor_state as CS  # noqa: E402
import repo_defaults as RD  # noqa: E402
import team_status as TS  # noqa: E402

S, E = "00000000-0000-4000-8000-00000000aaaa", "00000000-0000-4000-8000-000000000001"
SPEC = "- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」 · design.md@51f1b64d · 근거 %s:%s#1" % (S, E)
SKIP = "- 걸음 건너뜀 · 2026-11-18 · 「건너뛴다」 · 계획 검토 plan 2 · INTENT.md@51f1b64d · 근거 %s:%s#1" % (S, E)


class LineShape(unittest.TestCase):
    def test_tables(self):
        self.assertEqual(H.KINDS, ("spec 승인", "계획 검토", "흐름 승인", "걸음 건너뜀"))
        self.assertEqual(H.PASS_LABELS, {"spec 승인": ("승인 — 계획 담당자에게",), "계획 검토": ("계획대로 구현한다",),
                                         "흐름 승인": ("설계 없이 진행",), "걸음 건너뜀": ("건너뛴다", "다시 시도한다")})
        self.assertEqual((H.PASS, H.NO_EVIDENCE, H.MISMATCH, H.UNCHECKED, H.STALE), ("지남", "근거 없음", "어긋남", "확인 못 함", "낡음"))
        self.assertEqual(len(set(l for v in H.PASS_LABELS.values() for l in v)), 5)   # 종류마다 라벨이 다르다
        for kind in H.KINDS:
            self.assertIn(kind, F.DECISION_KINDS)

    def test_pass_labels_are_the_ones_the_questions_offer(self):   # 계획 1 J20 · 미룸(통과 라벨 락에 spec-review)
        ref = REPO / "plugins/spec-distill"
        toc = TOC.load(ref)
        named = [TOC.resolve(ref, sd) for sd in TOC.named_files(toc)]
        text = "".join(p.read_text(encoding="utf-8") for p in [ref / TOC.TOC_REL] + named)   # 차례 + 이름 붙은 지시서
        team_file = next(TOC.resolve(ref, e.guide) for e in toc.extras if e.guide.endswith("/conducting-team.md"))
        team = ("\n" + team_file.read_text(encoding="utf-8")).split("\n## team 형식 로드맵\n", 1)[1].split("\n## ", 1)[0]
        def offered(label, text):   # 「이름」 과 「이름 (권장)」 두 꼴을 닫는 괄호까지 받는다
            return re.search("「%s(?: %s)?」" % (re.escape(label), re.escape("(권장)")), text) is not None
        for path in ("references/conducting.md", "references/proceed-gate.md", "skills/spec-review/SKILL.md"):
            body = text if path == "references/conducting.md" else (ref / path).read_text(encoding="utf-8")
            self.assertTrue(offered(H.PASS_LABELS[H.KIND_SPEC][0], body), path)
        self.assertTrue(offered(H.PASS_LABELS[H.KIND_PLAN][0], team))
        self.assertTrue(offered(H.PASS_LABELS[H.KIND_FLOW][0], team))
        for label in H.PASS_LABELS[H.KIND_SKIP]:
            self.assertIn("「%s」" % label, team)

    def test_both_recommend_tails_come_off_once(self):   # test_human_lines.py LineShape — K11 (가)
        self.assertEqual(H.clean_label("승인 — 계획 담당자에게 (Recommended)"), "승인 — 계획 담당자에게")
        self.assertEqual(H.clean_label("승인 — 계획 담당자에게 (권장)"), "승인 — 계획 담당자에게")
        self.assertEqual(H.clean_label("승인 — 계획 담당자에게 (권장) (Recommended)"), "승인 — 계획 담당자에게 (권장)")   # 한 번만
        self.assertEqual(H.clean_label("(Recommended) 승인"), "(Recommended) 승인")                                           # 끝만

    def test_parse_and_render_round_trip(self):
        l = H.parse(SPEC)
        self.assertEqual((l.kind, l.date, l.label, l.gate, l.file, l.rev, l.session, l.entry, l.index, l.raw, l.key, l.plan),
                         ("spec 승인", "2026-11-18", "승인 — 계획 담당자에게", None, "design.md", "51f1b64d", S, E, 1, SPEC, E + "#1", None))
        self.assertEqual(H.render("spec 승인", "2026-11-18", "승인 — 계획 담당자에게", "design.md", "51f1b64d", S, E + "#1"), SPEC)
        k = H.parse(SKIP)
        self.assertEqual((k.kind, k.label, k.gate, k.file, k.plan), ("걸음 건너뜀", "건너뛴다", "계획 검토 plan 2", "INTENT.md", 2))
        self.assertEqual(H.render("걸음 건너뜀", "2026-11-18", "건너뛴다", "INTENT.md", "51f1b64d", S, E + "#1", gate="계획 검토 plan 2"), SKIP)
        p = H.parse(SPEC.replace("spec 승인", "계획 검토").replace("승인 — 계획 담당자에게", "계획대로 구현한다").replace("design.md", "plan-12.md"))
        self.assertEqual((p.file, p.plan), ("plan-12.md", 12))
        for raw in (SPEC, SKIP):
            self.assertIsNone(F.decision_problem(raw))
            self.assertEqual(H.is_human(raw), H.parse(raw).kind)

    def test_lines_that_are_human_kind_but_do_not_parse(self):
        retry = SKIP.replace("건너뛴다", "다시 시도한다").replace("계획 검토 plan 2", "다시 시도 plan 1 시도 3")
        self.assertEqual(H.parse(retry).gate, "다시 시도 plan 1 시도 3")                     # 양성 대조
        self.assertEqual(H.parse(retry.replace("다시 시도 plan 1 시도 3", "다시 시도 구현 시도 3")).plan, None)
        self.assertIsNone(H.parse(retry.replace("다시 시도 plan 1 시도 3", "다시 시도 시도 3")))   # 설계 없는 흐름의 이름은 「구현 시도」 다
        bad = [
            "- spec 승인 · 2026-11-18 · 「승인 — 계획 담당자에게」",                           # 옛 줄
            SPEC.replace("승인 — 계획 담당자에게", "이대로 승인"),                              # 통과 라벨이 아니다
            SPEC.replace("담당자에게」", "담당자에게 (권장)」"),                               # 꼬리가 남았다
            SPEC.replace("design.md", "plan-1.md"), SPEC.replace("design.md", "INTENT.md"),  # 파일이 종류와 다르다
            SPEC.replace("@51f1b64d", "@51f1b64"), SPEC.replace("@51f1b64d", "@51f1b64d0"), SPEC.replace("@51f1b64d", "@51F1B64D"),
            SPEC.replace("2026-11-18", "2026-02-30"), SPEC.replace("#1", "#0"), SPEC.replace("#1", "#01"),
            SPEC + " x", SPEC + "\n", SPEC.replace(" · 근거 ", " · 근거: "), SPEC.replace(S + ":", "short:"),
            SPEC.replace("」 · design", "」 · spec 승인 · design"),                            # 건너뜀이 아닌데 관문 이름
            SKIP.replace(" · 계획 검토 plan 2", ""), SKIP.replace("계획 검토 plan 2", "아무 관문"),
            SKIP.replace("계획 검토 plan 2", "계획 검토 plan 0"), SKIP.replace("계획 검토 plan 2", "다시 시도 plan 1 시도 3"),
            retry.replace("다시 시도 plan 1 시도 3", "spec 승인"), SKIP.replace("INTENT.md", "design.md"),
        ]
        for raw in bad:
            self.assertIsNone(H.parse(raw), raw)
            self.assertIn(H.is_human(raw), H.KINDS, raw)
        for raw in ("- 결정 · 2026-11-18 · 「글」", "- spec 승인됨 · 2026-11-18 · 「글」", "spec 승인 · 2026-11-18 · 「글」", ""):
            self.assertIsNone(H.is_human(raw), raw)

    def test_labels_heads_and_names(self):
        for text, want in (("승인 — 계획 담당자에게 (권장)", "승인 — 계획 담당자에게"), ("승인 — 계획 담당자에게(권장)", "승인 — 계획 담당자에게"),
                           ("  건너뛴다 ", "건너뛴다"), ("(권장) 승인", "(권장) 승인"), ("승인 (권장) (권장)", "승인 (권장)")):
            self.assertEqual(H.clean_label(text), want)
        self.assertEqual((H.head("R2", "51f1b64d"), H.head("R2", "51f1b64d", 1)), ("R2 @51f1b64d", "R2 plan 1 @51f1b64d"))
        self.assertTrue(H.starts_with_head("R2 plan 1 @51f1b64d — 계획대로 갈까요?", "R2", "51f1b64d", 1))
        for q in ("R2 plan 12 @51f1b64d 질문", "R2 plan 2 @51f1b64d 질문", "R2 @51f1b64d 질문", "R2 plan 1@51f1b64d 질문"):
            self.assertFalse(H.starts_with_head(q, "R2", "51f1b64d", 1), q)
        self.assertFalse(H.starts_with_head("R2 plan 1 @51f1b64d 질문", "R2", "51f1b64d"))      # 계획 번호 없는 머리와도 갈린다
        self.assertTrue(H.names_gate("다시 시도 plan 1 시도 3 을 풀까요", "다시 시도 plan 1 시도 3"))
        self.assertTrue(H.names_gate("spec 승인을 건너뛸까요 · 계획 검토 plan 1", "계획 검토 plan 1"))
        for text, name in (("다시 시도 plan 1 시도 31 을 풀까요", "다시 시도 plan 1 시도 3"), ("계획 검토 plan 12 를 건너뛸까요", "계획 검토 plan 1"), ("", "spec 승인")):
            self.assertFalse(H.names_gate(text, name), text)
        for q in ("R2 @51f1b64d — 설계를 승인할까요?", "R2 @51f1b64d", "R2 @51f1b64d\n둘째 줄"):
            self.assertTrue(H.starts_with_head(q, "R2", "51f1b64d"), q)
        for q in (" R2 @51f1b64d — 질문", "**R2 @51f1b64d** 질문", "\nR2 @51f1b64d", "R21 @51f1b64d 질문", "R2 @51f1b64d0 질문",
                  "R2 @51F1B64D 질문", "R2  @51f1b64d 질문", "r2 @51f1b64d 질문", "질문 R2 @51f1b64d", ""):
            self.assertFalse(H.starts_with_head(q, "R2", "51f1b64d"), q)
        self.assertEqual([H.bound_name(H.KIND_SPEC), H.bound_name(H.KIND_PLAN, 2), H.bound_name(H.KIND_FLOW), H.bound_name(H.KIND_SKIP)],
                         ["design.md", "plan-2.md", "INTENT.md", "INTENT.md"])
        self.assertEqual([H.gate_name(H.KIND_SPEC), H.gate_name(H.KIND_PLAN, 2), H.retry_name(2, 3), H.retry_name(None, 3)],
                         ["spec 승인", "계획 검토 plan 2", "다시 시도 plan 2 시도 3", "다시 시도 구현 시도 3"])


DESIGN = "# 설계\n\n## Goals\n\n본문 하나\n\n```\n## 결정 기록\n펜스 안 글\n```\n\n## Handoff\n\n넘김\n\n### Deferred to plan\n\n| a | b |\n\n### 남는 소제목\n\n남는 글\n\n## 미룸\n\n| 항목 |\n\n## 결정 기록\n\n- D1\n\n## 지휘 기록\n\n- 기록\n"


class Body(unittest.TestCase):
    def test_design_body_leaves_out_record_sections(self):
        body = H.body_of("design.md", DESIGN)
        for kept in ("본문 하나", "펜스 안 글", "## Handoff", "넘김", "### 남는 소제목", "남는 글"):
            self.assertIn(kept, body)
        for gone in ("| a | b |", "| 항목 |", "- D1", "- 기록", "### Deferred to plan"):
            self.assertNotIn(gone, body)
        same = [DESIGN.replace("- D1", "- D1\n- D2"), DESIGN.replace("| 항목 |", "| 항목 |\n| 새 미룸 |"), DESIGN.replace("| a | b |", "| c |"),
                DESIGN + "\n## 판정\n\n- 판정\n\n## 구현 대조 — plan-1.md\n\n- 대조\n", DESIGN + "\n\n\n"]
        for text in same:
            self.assertEqual(H.body_of("design.md", text), body)
        for text in (DESIGN.replace("본문 하나", "본문 둘"), DESIGN.replace("펜스 안 글", "펜스 안 다른 글"), DESIGN.replace("남는 글", "바뀐 글"),
                     DESIGN + "\n## 미룸표 아닌 새 절\n\n글\n", DESIGN.replace("## Goals", "## Goals 2")):
            self.assertNotEqual(H.body_of("design.md", text), body)

    def test_plan_and_intent_bodies(self):
        self.assertEqual(H.body_of("plan-1.md", "# 계획\n\n## 결정 기록\n\n- x\n\n"), "# 계획\n\n## 결정 기록\n\n- x")
        intent = "---\njob: E1\n---\n\n## 목표\n\n목표 글\n\n## 지시 원문\n\n## 결정 기록\n받은 말 안의 제목 꼴\n\n## 하지 않을 것\n\n- 없음\n\n## 결정 기록\n"
        body = H.body_of("INTENT.md", intent)
        self.assertIn("받은 말 안의 제목 꼴", body)
        self.assertEqual(H.body_of("INTENT.md", intent + "\n- 결정 · 2026-11-18 · 「글」\n"), body)
        self.assertNotEqual(H.body_of("INTENT.md", intent.replace("목표 글", "다른 목표")), body)

    def test_body_comparison_is_exact_except_the_blank_tail(self):   # J4
        base = "# 계획\n\n본문 하나\n본문 둘"
        for name in ("plan-1.md", "design.md", "INTENT.md"):
            self.assertEqual(H.body_of(name, base + "\n\n\n"), H.body_of(name, base), name + " — 끝의 빈 줄만 떼어 낸다")
            self.assertNotEqual(H.body_of(name, base.replace("본문 하나", "본문 하나 ")), H.body_of(name, base), name + " — 줄 안의 줄 끝 공백은 다른 본문이다")
            self.assertNotEqual(H.body_of(name, "\n" + base), H.body_of(name, base), name + " — 앞 빈 줄은 다른 본문이다")
            self.assertNotEqual(H.body_of(name, base + "\n  "), H.body_of(name, base), name + " — 공백만 든 끝 줄은 빈 줄이 아니다")


    def test_all_blank_text_trims_to_empty(self):
        for name in ("design.md", "INTENT.md", "plan-1.md"):
            self.assertEqual(H.body_of(name, "\n\n"), "", name)

    def test_level1_heading_ends_deferred_but_not_record(self):   # K20 — 지금 동작
        deferred = "# 설계\n\n### Deferred to plan\n\n| a |\n\n# 새 최상위\n\n새 글\n"
        body = H.body_of("design.md", deferred)
        self.assertIn("# 새 최상위", body)
        self.assertIn("새 글", body)
        self.assertNotIn("| a |", body)
        record = "# 설계\n\n## 결정 기록\n\n- D1\n\n# 새 최상위\n\n새 글\n"
        body = H.body_of("design.md", record)
        self.assertNotIn("# 새 최상위", body)
        self.assertNotIn("새 글", body)
        self.assertNotIn("- D1", body)

    def test_record_title_with_space_or_cr_is_body(self):   # K20 — 지금 동작: 제목은 글자 그대로만 기록 절이다
        for title in ("## 결정 기록 ", "## 결정 기록\r"):
            self.assertIn("아래 줄", H.body_of("design.md", "# 설계\n\n%s\n아래 줄\n" % title), repr(title))
            self.assertIn("아래 줄", H.body_of("INTENT.md", "## 목표\n\n%s\n아래 줄\n" % title), repr(title))
        self.assertNotIn("아래 줄", H.body_of("design.md", "# 설계\n\n## 결정 기록\n아래 줄\n"))   # 양성 대조


GATE_INPUTS = ["spec 승인", "계획 검토 plan 1", "계획 검토 plan 12", "다시 시도 plan 2 시도 3", "다시 시도 구현 시도 1",
               "계획 검토 plan 0", "계획 검토 plan 1x", " spec 승인", "spec 승인 ", "다시 시도 plan 1", "다시 시도 구현 시도 0", ""]
# 고치기 전 코드를 한 번 돌려 얻은 값을 손으로 적었다 — (라벨, 관문) -> _gate_ok 의 답. 적지 않은 짝은 거짓이다.
EXPECTED_GATE_OK = {(H.SKIP_LABEL, g): False for g in GATE_INPUTS}
EXPECTED_GATE_OK.update({(H.RETRY_LABEL, g): False for g in GATE_INPUTS})
EXPECTED_GATE_OK[(H.SKIP_LABEL, "spec 승인")] = True
EXPECTED_GATE_OK[(H.SKIP_LABEL, "계획 검토 plan 1")] = True
EXPECTED_GATE_OK[(H.SKIP_LABEL, "계획 검토 plan 12")] = True
EXPECTED_GATE_OK[(H.RETRY_LABEL, "다시 시도 plan 2 시도 3")] = True
EXPECTED_GATE_OK[(H.RETRY_LABEL, "다시 시도 구현 시도 1")] = True
EXPECTED_SKIP_PLAN = {("건너뛴다", "spec 승인"): None, ("건너뛴다", "계획 검토 plan 1"): 1, ("건너뛴다", "계획 검토 plan 12"): 12,
                      ("다시 시도한다", "다시 시도 plan 2 시도 3"): 2, ("다시 시도한다", "다시 시도 구현 시도 1"): None}
EXPECTED_RETRY_OF = {"다시 시도 plan 2 시도 3": (2, 3), "다시 시도 구현 시도 1": (None, 1)}
EXPECTED_HUMAN_ARGS_PLAN = {"spec 승인": None, "계획 검토 plan 1": 1, "계획 검토 plan 12": 12,
                            "다시 시도 plan 2 시도 3": 2, "다시 시도 구현 시도 1": None}


_DIGIT_GROUPS = ("[0-9", "[1-9", "\\d", "plan %s")   # 계획 번호 · 시도 수 자리를 정규식 · 보간으로 짓는 꼴
_TABLE_OK = ("%d", "{plan}", "{attempt}")                # 허용 토큰 — 이름을 짓는 %d 서식과 관문 표 조각의 자리표시자


def _gate_strings(path: Path) -> list:
    """파일의 문자열 상수 가운데 「plan 」 과 숫자 묶음 꼴이 함께 든 것. 허용 토큰을 지운 뒤에도 묶음 꼴이 남으면 센다."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and "plan " in n.value.replace("--plan", ""):
            rest = n.value
            for ok in _TABLE_OK:
                rest = rest.replace(ok, "")
            if any(d in rest for d in _DIGIT_GROUPS):
                out.append(n.value)
    return out


def _temp_repo(root: Path, settings) -> str:
    def git(*a):
        subprocess.run(["git", *a], cwd=str(root), check=True, capture_output=True, text=True)
    git("init", "-q", "-b", "main")
    git("config", "user.email", "t@example.com")
    git("config", "user.name", "t")
    (root / "a.txt").write_text("x\n", encoding="utf-8")
    if settings is not None:
        (root / ".devbrew.md").write_text(settings, encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    git("update-ref", "refs/remotes/origin/main", "HEAD")
    git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
    return str(root)


class _Cwd:
    def __init__(self, cwd):
        self.cwd = cwd

    def without_links(self):
        return self


class GateReadersAgree(unittest.TestCase):
    def test_gate_ok_table(self):          # _gate_ok(종류, 라벨, 관문)의 답 — 고치기 전과 같다
        for gate in GATE_INPUTS:
            for label in (H.SKIP_LABEL, H.RETRY_LABEL):
                self.assertEqual(H._gate_ok(H.KIND_SKIP, label, gate), EXPECTED_GATE_OK[(label, gate)], (label, gate))

    def test_skip_line_plan_table(self):   # 건너뜀 줄의 Line.plan — 관문 이름의 계획 번호
        for (label, gate), want in EXPECTED_SKIP_PLAN.items():
            raw = H.render(H.KIND_SKIP, "2026-11-18", label, "INTENT.md", "51f1b64d", S, E + "#1", gate)
            line = H.parse(raw)
            self.assertIsNotNone(line, (label, gate))
            self.assertEqual(line.plan, want, (label, gate))

    def test_ledger_readers_table(self):   # conductor_ledger._retry_of · _human_args(record) 의 계획 번호
        for name, want in EXPECTED_RETRY_OF.items():
            self.assertEqual(CL._retry_of(name), want, name)
        for name, want in EXPECTED_HUMAN_ARGS_PLAN.items():
            a = argparse.Namespace(human=H.KIND_SKIP, roadmap="r", job="E1", plan=None, gate=name, spec=None, line=None,
                                   approval=None, choice=None, date=None)
            self.assertEqual(CL._human_args(a, True), (H.KIND_SKIP, want, name), name)

    def test_gate_on_readers_agree(self):  # 설정 파일 없음 · 끔 · 읽지 못하는 설정 · resolve 가 SettingsError — 참 · 거짓 · 참 · 참
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": os.path.join(tmp, "cfg")}):
            repos = []
            for i, settings in enumerate((None, "---\nhuman_gate: 끔\n---\n", "---\nhuman_gate: 아무말\n---\n")):
                d = Path(tmp) / ("r%d" % i)
                d.mkdir()
                repos.append(_temp_repo(d, settings))
            for cwd, want in zip(repos, (True, False, True)):
                self.assertEqual(TS.Reader(_Cwd(cwd), "main", None, None).gate_on(), want, cwd)
                self.assertEqual(CL._gate_on(cwd), want, cwd)
            err = RD.SettingsError("unreadable", "repo", "x")
            with mock.patch.object(RD, "resolve", side_effect=err):
                self.assertTrue(TS.Reader(_Cwd(repos[1]), "main", None, None).gate_on())
                self.assertTrue(CL._gate_on(repos[1]))

    def test_parse_gate_round_trip(self):
        for p in (1, 2, 12):
            self.assertEqual(H.parse_gate(H.gate_name(H.KIND_PLAN, p)), H.Gate(H.KIND_PLAN, p, None))
            for k in (1, 3):
                self.assertEqual(H.parse_gate(H.retry_name(p, k)), H.Gate(H.GATE_RETRY, p, k))
        self.assertEqual(H.parse_gate(H.gate_name(H.KIND_SPEC)), H.Gate(H.KIND_SPEC, None, None))
        self.assertEqual(H.parse_gate(H.retry_name(None, 2)), H.Gate(H.GATE_RETRY, None, 2))
        for bad in ("계획 검토 plan 0", "계획 검토 plan 1x", " spec 승인", "spec 승인 ", "다시 시도 plan 1", "", None):
            self.assertIsNone(H.parse_gate(bad), bad)

    def test_gate_name_regex_lives_in_one_place(self):   # 관문 이름의 「plan 」 과 숫자 묶음은 관문 표 한 곳에만 산다
        with tempfile.TemporaryDirectory() as tmp:
            for i, probe_src in enumerate(('X = re.compile(r" plan ([1-9][0-9]*)")', 'X = re.compile(r"계획 검토 plan ([0-9]+)")',
                                           'X = re.compile(r" plan (\\d+)")', 'X = re.compile(r"계획 검토 plan ([0-9]+) %d")',
                                           'X = re.compile(r"계획 검토 plan %s" % N)')):
                probe = Path(tmp) / ("probe%d.py" % i)
                probe.write_text(probe_src + "\n", encoding="utf-8")
                self.assertEqual(len(_gate_strings(probe)), 1, probe_src)   # 양성 대조 — 심은 글은 잡힌다
            ok = Path(tmp) / "ok.py"
            ok.write_text('A = "계획 검토 plan {plan}"\nB = "%s plan %d @%s"\n', encoding="utf-8")
            self.assertEqual(_gate_strings(ok), [])   # 허용 꼴은 잡지 않는다
        for name in ("conductor_ledger.py", "human_lines.py"):
            self.assertEqual(_gate_strings(SCRIPTS / name), [], name)


class HolderHistory(unittest.TestCase):   # 설계 §2.2 — 기계 상태의 표지 세션 이력을 판정이 받는 꼴로
    RM = "docs/r/roadmap.md"
    A, B = "session-aaaa1111", "session-bbbb2222"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = os.path.realpath(tmp.name)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.root, check=True, capture_output=True)
        self.path = CS.machine_path(Path(self.root) / ".claude" / "spec-distill", self.RM)
        self.assertEqual(self.path, Path(self.root) / ".claude/spec-distill/conductor/r/machine.md")   # 임시 상태 루트(.git 옆)

    def write(self, body, roadmap=None, writer="spec-distill 1.0.0"):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        head = "---\ntype: conductor-machine\nroadmap: %s\nwriter: %s\n---\n\n" % (roadmap or self.RM, writer)
        self.path.write_text(head + body, encoding="utf-8")

    def read(self):
        import holder_history as HH
        return HH.sessions(self.root, self.RM).holders()

    def test_reads_holders_from_machine_state(self):
        self.write("## 표지 세션\n\n- %s · 2026-12-01 10:00 +0900\n- %s · -\n" % (self.A, self.B))
        self.assertEqual(self.read(), [H.Holder(self.A, calendar.timegm((2026, 12, 1, 1, 0, 0))), H.Holder(self.B, None)])

    def test_absent_file_is_empty_and_broken_file_is_unreadable(self):
        self.assertEqual(self.read(), [])
        holders = "## 표지 세션\n\n- %s · 2026-12-01 10:00 +0900\n" % self.A
        for name, kw in (("다른 로드맵", {"roadmap": "docs/other/r/roadmap.md"}), ("더 새 판", {"writer": "spec-distill 999.0.0"})):
            self.write(holders, **kw)
            with self.assertRaises(H.HistoryUnreadable, msg=name):
                self.read()
        self.write("## 모르는 절\n\n" + holders)
        with self.assertRaises(H.HistoryUnreadable):
            self.read()
        self.write("## PR\n\n- feature/a · #12\n\n" + holders)                 # 다른 절이 깨졌다(PR 줄의 칸 수)
        with self.assertRaises(CS.MachineError):
            CS.load(self.path, self.RM)                                       # 양성 대조 — 거르지 않으면 깨진다
        self.assertEqual([h.session for h in self.read()], [self.A])

    def test_old_machine_state_without_the_section_is_empty(self):   # Review Focus 3
        self.write("## PR\n\n\n## 실행 원장\n\n\n## 시작 승인\n\n- %s · 2026-10-18 10:00 · 남은 에픽 2 · agent 약 6\n" % self.A,
                   writer="spec-distill 8.9.1")
        self.assertEqual(self.read(), [])

    def test_state_root_is_the_state_path_one(self):   # 사본(상태 계산 잠금)이 쓰는 쪽(state_path)과 같은 자리를 낸다
        import contextlib
        import io
        import shutil
        import holder_history as HH
        import state_path as SP

        def git(*a, cwd=None):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                            *a], cwd=cwd or self.root, check=True, capture_output=True)
        git("commit", "-q", "--allow-empty", "-m", "처음")
        sub = Path(self.root, "docs", "sub")
        sub.mkdir(parents=True)
        wt = Path(self.root + "-wt")
        git("worktree", "add", "-q", str(wt))
        self.addCleanup(shutil.rmtree, str(wt), True)
        bare = Path(self.root, "bare.git")
        git("init", "-q", "--bare", str(bare))
        main = Path(self.root, ".claude", "spec-distill")
        cases = (("일반 레포", self.root, {}, main), ("하위 폴더", str(sub), {}, main), ("linked worktree", str(wt), {}, main),
                 ("bare 레포", str(bare), {}, bare / ".claude" / "spec-distill"),
                 ("git 실패 물러섬", str(sub), {"GIT_DIR": str(Path(self.root, "no-such-git-dir"))}, sub / ".claude" / "spec-distill"))
        for name, cwd, env, want in cases:
            with self.subTest(name), mock.patch.dict(os.environ, env):
                errs = []
                for fn in (HH.state_root, SP.state_root):
                    err = io.StringIO()
                    with contextlib.redirect_stderr(err):
                        got = fn(cwd)
                    self.assertEqual(Path(got), want, fn.__module__)   # 양쪽 다 기대 자리 — 같은 틀린 값으로 함께 어긋나지 않는다
                    errs.append(err.getvalue())
                self.assertEqual(errs[0], errs[1])                    # 물러섬의 stderr 한 줄도 같다
                self.assertEqual(bool(errs[0]), name == "git 실패 물러섬")

    def test_state_root_copy_agrees_in_non_utf8_locales(self):
        """한글 경로의 연결된 워크트리(git 이 공용 폴더를 절대경로로 답한다)에서도 사본이 쓰는 쪽과 같은 자리를 읽는다 —
        깨지면 다른 세션의 이력이 오류 없이 빈 값이 된다. 로캘은 시작할 때 정해지므로 하위 프로세스로 잰다."""
        repo = Path(os.path.realpath(self.root), "한글 레포")
        wt = Path(os.path.realpath(self.root), "한글 곁가지")
        for args in (("init", "-q", str(repo)), ("-C", str(repo), "commit", "-q", "--allow-empty", "-m", "처음"),
                     ("-C", str(repo), "worktree", "add", "-q", "--detach", str(wt))):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
                           check=True, capture_output=True)
        want = os.fsencode(repo / ".claude" / "spec-distill")
        code = ("import codecs, locale, os, sys; sys.path.insert(0, sys.argv[1]); import holder_history, state_path; "
                "sys.stdout.buffer.write(b'\\n'.join([codecs.lookup(locale.getpreferredencoding(False)).name.encode()] + "
                "[os.fsencode(m.state_root(sys.argv[2])) for m in (holder_history, state_path)]))")
        base = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
        for loc, charset in (("en_US.UTF-8", b"utf-8"), ("en_US.ISO8859-1", b"iso8859-1"), ("ko_KR.eucKR", b"euc_kr"), ("C", b"ascii")):
            for cwd in (repo, wt):
                with self.subTest(loc=loc, cwd=cwd.name):
                    need_utf8_paths(self, loc)
                    cp = subprocess.run([sys.executable, "-c", code, str(SCRIPTS), str(cwd)], capture_output=True, timeout=60,
                                        env=dict(base, LC_ALL=loc, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0"))
                    self.assertEqual(cp.stdout.split(b"\n"), [charset, want, want], cp.stderr.decode("utf-8", "replace"))


if __name__ == "__main__":
    unittest.main()
