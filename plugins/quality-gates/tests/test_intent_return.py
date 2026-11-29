"""돌려주는 꼴 3판 — 머리 칸 · 닫힌 어휘 · 결과 줄 · 리뷰 커밋 · 스위치(gate · prepare).

`test_intent_critic.py` 의 헬퍼(`_cli` · `_env` · `_write` · `_read` · `_git_repo` · `_filter_rd` ·
`_out` · `_q` · `_last` · `_return_block`)만 빌린다.
"""
import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_intent_critic as tic  # noqa: E402

ic = tic._load("intent_critic")

GLOBAL = "DEVBREW_QUALITY_GATES_DISABLE"
STAGE = tic.KILL
HEX40 = set("0123456789abcdef")


def _check_vocab(case, block):
    """어느 갈래든 닫힌 어휘 안이다."""
    case.assertEqual(block["contract"], 3)
    case.assertIn(block["status"], ic.RETURN_STATUSES)
    if block["status"] == "skipped":
        case.assertIn(block["reason"], ic.SKIP_REASONS)
    elif block["status"] == "failed":
        case.assertIn(block["reason"], ic.FAIL_REASONS)
    else:
        case.assertEqual(block["reason"], "-")
    if block["status"] == "ran":
        case.assertIn(block["outcome"], ic.RETURN_OUTCOMES)
    else:
        case.assertEqual(block["outcome"], "-")
    for row in block["questions"]:
        case.assertIn(row["state"], ic.QUESTION_STATES)


class TestReturnHead(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.rd = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def _head(self, rd=None):
        text, block = tic._return_block(rd or self.rd)
        _check_vocab(self, block)
        self.assertEqual(block["session_dir"], os.path.abspath(rd or self.rd))
        return text, block

    def _gate(self, path, mode="pr", **env):
        p = tic._cli("gate", "--rd", self.rd, "--path", path, "--mode", mode,
                     env=tic._env(**env))
        self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def _render(self, mode="pr"):
        p = tic._cli("render", "--rd", self.rd, "--mode", mode)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def _filter(self, first):
        tic._write(first, self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(p.returncode, 0, p.stderr)

    # ---- gate · prepare 의 건너뜀과 실패

    def test_skip_and_fail_codes(self):
        cases = (("aborted", "skipped", "halted", "멈춘 실행"),
                 ("trivia", "skipped", "trivia", "작은 수정 — trivia"),
                 ("scope-empty", "skipped", "empty-diff", "리뷰할 diff 없음"),
                 ("tree-failed", "failed", "tree-failed", "리뷰 트리를 만들지 못함"))
        for path, status, reason, text in cases:
            with self.subTest(path=path):
                p = self._gate(path, mode="range")
                _t, block = self._head()
                self.assertEqual((block["status"], block["reason"], block["outcome"]),
                                 (status, reason, "-"))
                self.assertEqual(block["reason_text"], text)
                self.assertEqual(block["result_line"], tic._last(p))
                self.assertEqual(block["mode"], "range")

    def test_retired_switches_do_not_skip_gate(self):
        # 은퇴한 의도 점검 끄기 · 통째 끄기는 더 듣지 않는다 — 켜도 gate 가 실행 줄을 낸다.
        # 짝: 건너뛰는 길(trivia)은 같은 환경에서도 건너뜀 블록을 쓴다.
        for env in ({STAGE: "1"}, {GLOBAL: "1"}, {GLOBAL: "1", STAGE: "1"}):
            with self.subTest(env=env):
                p = self._gate("final", **env)
                self.assertEqual(p.stdout, "intent-gate: run\n")
                self.assertFalse(os.path.exists(os.path.join(self.rd, "intent-return.md")))
        p = self._gate("trivia", **{GLOBAL: "1", STAGE: "1"})
        _t, block = self._head()
        self.assertEqual((block["status"], block["reason"]), ("skipped", "trivia"))
        self.assertEqual(block["result_line"], tic._last(p))

    def test_retired_switches_do_not_stop_prepare(self):
        # prepare 도 은퇴한 두 변수를 읽지 않는다 — 켠 실행과 끈 실행의 출력 · 만든 파일(내용 포함)이 같다.
        # 짝: 두 실행 모두 다른 팀 기록 · scope 칸을 실제로 썼다(비교가 공허하지 않다).
        def run(env_extra):
            with tempfile.TemporaryDirectory() as rd:
                tic._write(tic._config_text(), rd, "intent-config.txt")
                sp = os.path.join(rd, "specs.json")
                tic._write(json.dumps({"intent_source": "spec-trailer", "specs": []}), sp)
                p = tic._cli("prepare", "--rd", rd, "--repo", self.rd, "--tree-root", self.rd,
                             "--mode", "pr", "--head", "HEAD", "--review-commit", "HEAD",
                             "--specs-json", sp, env=tic._env(**env_extra))
                files = {}
                for name in sorted(os.listdir(rd)):
                    with open(os.path.join(rd, name), encoding="utf-8") as fh:
                        files[name] = fh.read().replace(rd, "<rd>")
                return p, files
        on, on_files = run({GLOBAL: "1", STAGE: "1"})
        off, off_files = run({})
        self.assertEqual(on.returncode, 0, on.stderr)
        self.assertTrue(tic._last(on).startswith("intent-call: "), on.stdout)
        self.assertNotIn("꺼짐", on.stdout)
        self.assertEqual((on.returncode, on.stdout, on.stderr), (off.returncode, off.stdout, off.stderr))
        self.assertEqual(on_files, off_files)
        for name in (ic.OTHER_TEAMS, ic.SCOPE):
            self.assertIn(name, on_files)
        self.assertNotIn("intent-return.md", on_files)

    # ---- render 의 갈래

    def test_outcomes(self):
        # 근거 없음 — 리뷰어를 부르지 않았다
        tic._filter_rd(self.rd, call="none")
        self._render()
        _t, b = self._head()
        self.assertEqual((b["status"], b["reason"], b["outcome"], b["reason_text"]),
                         ("skipped", "no-evidence", "-", "근거 없음"))
        self.assertEqual(b["result_line"], "intent-critic — 근거 없음")

        # 셀 수 없음 — 계획 파일이 없다
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd)
            os.remove(os.path.join(rd, "intent-plan.txt"))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["reason"], b["outcome"]), ("uncountable", "-", "-"))
            self.assertEqual(b["reason_text"], "준비 파일(intent-plan.txt)을 읽지 못함")
            self.assertEqual(b["result_line"], tic._last(p))

        # 물은 질문 1
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd)
            self._filter(tic._out([tic._q("D1")]))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["reason"], b["outcome"], b["reason_text"]),
                             ("ran", "-", "questions", "-"))
            self.assertEqual(b["result_line"], tic._last(p))
            self.assertEqual(b["none_reason"], "-")

        # 리뷰어가 낸 질문이 없다
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd)
            self._filter(tic._out([], none_reason="물을 것이 없다"))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["outcome"]), ("ran", "none"))
            self.assertEqual(b["none_reason"], "물을 것이 없다")
            self.assertEqual(b["result_line"], tic._last(p))

        # 낸 질문이 모두 이미 답한 질문
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd, answers=[(tic.ID1, "의도다", tic.OBS1)])
            self._filter(tic._out([tic._q("D1", same_as=tic.ID1)]))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["outcome"]), ("ran", "none"))
            self.assertEqual(b["result_line"], tic._last(p))

        # 좁은 리뷰에서 근거 없는 후보만
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd)
            self._filter(tic._out([tic._q("D1", lines=[])]))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["reason"], b["outcome"]), ("ran", "-", "no-evidence"))
            self.assertEqual(b["result_line"], tic._last(p))

        # 넓은 리뷰에서 근거 없는 후보만
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            tic._filter_rd(rd)
            with open(os.path.join(rd, "intent-plan.txt"), "a", encoding="utf-8") as fh:
                fh.write("breadth: range\n")
            self._filter(tic._out([tic._q("D1", lines=[])]))
            p = self._render()
            _t, b = self._head()
            self.assertEqual((b["status"], b["outcome"]), ("ran", "all-filtered"))
            self.assertEqual(b["result_line"], tic._last(p))
            self.assertIn("모두 걸러짐", b["result_line"])

    def test_none_reason_two_calls_joined(self):
        tic._filter_rd(self.rd, call="split")
        tic._write(tic._out([], none_reason="첫째 이유"), self.rd, "intent-critic-1.txt")
        tic._write(tic._out([], none_reason="둘째 이유"), self.rd, "intent-critic-2.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(p.returncode, 0, p.stderr)
        self._render()
        _t, b = self._head()
        self.assertEqual(b["none_reason"], "첫째 이유 / 둘째 이유")

    def test_none_reason_is_folded_to_one_line(self):
        tic._filter_rd(self.rd)
        self._filter(tic._out([], none_reason="줄1\n줄2: \"따옴표\"\u2028끝"))
        self._render()
        text, b = self._head()
        self.assertEqual(b["none_reason"], "줄1 줄2: \"따옴표\" 끝")
        self.assertNotIn("\u2028", text)

    def test_contract_and_session_dir(self):
        for path in ("aborted", "tree-failed"):
            self._gate(path)
            self._head()
        self._gate("trivia")
        self._head()
        tic._filter_rd(self.rd, call="none")
        self._render()
        _t, b = self._head()
        self.assertEqual(b["contract"], 3)
        self.assertTrue(os.path.isabs(b["session_dir"]))

    def test_header_key_order(self):
        tic._filter_rd(self.rd)
        self._filter(tic._out([tic._q("D1")]))
        self._render()
        text, _b = self._head()
        keys = []
        for line in text.split("\n"):
            if line and not line.startswith((" ", "`")):
                keys.append(line.split(":", 1)[0])
        self.assertEqual(keys, list(ic.RETURN_KEYS) + ["questions"])
        self.assertEqual(len(ic.RETURN_KEYS), 18)
        self.assertEqual(ic.RETURN_KEYS[-1], "answered_filtered")
        self.assertEqual(len(ic.QUESTION_KEYS), 18)

    # ---- 리뷰 커밋

    def test_reviewed_commits_survive_answer_commit(self):
        with tempfile.TemporaryDirectory() as root:
            repo = tic._git_repo(root)
            first = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            tic._write("y\n", repo, "c.txt")
            tic._git(repo, "add", "c.txt")
            tic._git(repo, "commit", "-q", "-m", "second")
            review = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            rd = os.path.join(root, "session")
            os.makedirs(rd)
            tic._write(tic._config_text(), rd, "intent-config.txt")
            tic._write("## Goals\nx\n", rd, "intent.md")
            sp = os.path.join(rd, "specs.json")
            tic._write(json.dumps({"intent_source": "spec-trailer", "specs": []}), sp)
            p = tic._cli("prepare", "--rd", rd, "--repo", repo, "--tree-root", repo, "--mode", "pr",
                         "--head", "HEAD", "--review-commit", "HEAD", "--base", first,
                         "--specs-json", sp)
            self.assertEqual(p.returncode, 0, p.stderr)
            tic._write("z\n", repo, "d.txt")
            tic._git(repo, "add", "d.txt")
            tic._git(repo, "commit", "-q", "-m", "answer commit")
            moved = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            self.assertNotEqual(moved, review)
            r = tic._cli("render", "--rd", rd, "--mode", "pr")
            self.assertEqual(r.returncode, 0, r.stderr)
            _t, b = tic._return_block(rd)
            _check_vocab(self, b)
            self.assertEqual(b["reviewed_head"], review)
            self.assertEqual(b["reviewed_base"], first)
            self.assertEqual(len(b["reviewed_head"]), 40)
            self.assertTrue(set(b["reviewed_head"]) <= HEX40)
            self.assertTrue(os.path.exists(os.path.join(b["session_dir"], b["other_teams"])))

    def test_reviewed_head_survives_answer_commit_when_asked(self):
        # T1 — 리뷰어를 부르는 실행(first-only)에서 진짜 답 커밋이 HEAD 를 옮겨도
        # 「리뷰한 커밋」 은 prepare 때 HEAD 다.
        with tempfile.TemporaryDirectory() as root:
            repo = os.path.join(root, "repo")
            os.makedirs(repo)
            tic._git_repo(repo)
            review = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            rd = os.path.join(root, "rd")
            os.makedirs(rd)
            tic._write(tic._config_text(), rd, "intent-config.txt")
            tic._write("## Goals\nx\n", rd, "intent.md")
            tic._write("관찰 하나\n", rd, "e2e-record.md")
            sp = os.path.join(rd, "specs.json")
            tic._write(json.dumps({"intent_source": "spec-trailer", "specs": []}), sp)
            p = tic._cli("prepare", "--rd", rd, "--repo", repo, "--tree-root", repo, "--mode", "pr",
                         "--head", "HEAD", "--review-commit", "HEAD", "--specs-json", sp)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual(tic._last(p), "intent-call: first-only")
            tic._slot_copies(rd)
            tic._write(tic._out([tic._q("D1", src="diff")]), rd, "intent-critic-1.txt")
            f = tic._cli("filter", "--rd", rd)
            self.assertEqual(tic._last(f), "intent-ask: 1", f.stdout + f.stderr)
            answers = os.path.join(rd, "intent-answers.txt")
            tic._write(tic._header(rd, "diff#D1#방향", "의도다") + "\n", answers)
            r = tic._cli("record", "--rd", rd, "--repo", repo, "--answers", answers)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(tic._last(r), "record: 1")
            moved = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            self.assertNotEqual(moved, review)          # 답 커밋이 HEAD 를 옮겼다
            short = tic._git(repo, "rev-parse", "--short", "HEAD").stdout.strip()
            g = tic._cli("render", "--rd", rd, "--mode", "pr")
            self.assertEqual(g.returncode, 0, g.stderr)
            _t, b = tic._return_block(rd)
            _check_vocab(self, b)
            self.assertEqual(b["outcome"], "questions")
            self.assertEqual(b["reviewed_head"], review)
            self.assertNotEqual(b["reviewed_head"], moved)
            self.assertEqual(b["commit"], short)

    def test_uncountable_reason_without_questions(self):
        # T5 둘째 — 거르기 결과(intent-questions.yaml)가 없는 실행의 사유.
        tic._filter_rd(self.rd)
        self.assertFalse(os.path.exists(os.path.join(self.rd, "intent-questions.yaml")))
        p = self._render()
        _t, b = self._head()
        self.assertEqual((b["status"], b["reason"], b["outcome"]), ("uncountable", "-", "-"))
        self.assertEqual(b["reason_text"], "거르기 결과(intent-questions.yaml)가 없음")
        self.assertEqual(b["result_line"], tic._last(p))

    # ---- 「질문 없음」 의 거른 까닭(§3 · AC10)

    def _none_run(self, cands, answers=(), handed=()):
        """물을 질문이 없는 실행 — (결과 줄, 돌려주는 꼴, 거른 세 상태를 합친 수)."""
        tic._filter_rd(self.rd, answers=answers)
        if handed:
            tic._write(yaml.safe_dump({"entries": list(handed)}, allow_unicode=True,
                                      sort_keys=False), self.rd, "intent-handed.yaml")
        self._filter(tic._out(cands))
        p = self._render()
        _t, b = self._head()
        filtered = [q for q in tic._questions(self.rd)["questions"]
                    if q.get("state") in ic.FILTERED_STATES]
        self.assertEqual((b["status"], b["outcome"]), ("ran", "none"))
        self.assertEqual(b["result_line"], tic._last(p))
        self.assertEqual(b["answered_filtered"], len(filtered))
        self.assertIsNone(re.search(r"\d", b["result_line"]), b["result_line"])   # 수는 칸에만
        return b["result_line"], b, len(filtered)

    def test_none_tail_wrong_only(self):
        line, _b, n = self._none_run([tic._q("D1", same_as=tic.ID1)],
                                     answers=[(tic.ID1, "잘못 골랐다", tic.OBS1)])
        self.assertEqual(n, 1)
        self.assertEqual(line, "intent-critic — 질문 없음"
                               " — 이미 「잘못 골랐다」 답이 있는 질문은 다시 묻지 않았다")

    def test_none_tail_other_only(self):
        import test_intent_handed as th
        other = "intent-critic — 질문 없음 — 이미 답한 질문은 다시 묻지 않았다"
        # 답 폴더의 「의도다」
        line, _b, n = self._none_run([tic._q("D1", same_as=tic.ID1)],
                                     answers=[(tic.ID1, "의도다", tic.OBS1)])
        self.assertEqual((line, n), (other, 1))
        # 미뤄 둔 넘겨받은 「잘못 골랐다」 — deferred-filtered
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            line, _b, n = self._none_run(
                [tic._q("D4", same_as=th.KD)],
                handed=[th._hand(th.KD, "잘못 골랐다", "새 일의 씨앗", "D4")])
            self.assertEqual(tic._questions(rd)["questions"][0]["state"], "deferred-filtered")
            self.assertEqual((line, n), (other, 1))

    def test_none_tail_both(self):
        id2 = tic.SRC + "#D2#방향"
        line, _b, n = self._none_run(
            [tic._q("D1", same_as=tic.ID1), tic._q("D2", same_as=id2)],
            answers=[(tic.ID1, "잘못 골랐다", tic.OBS1), (id2, "의도다", tic.OBS1)])
        self.assertEqual(n, 2)
        self.assertEqual(line, "intent-critic — 질문 없음 — 이미 「잘못 골랐다」 답이 있는 질문과 "
                               "그 밖에 이미 답한 질문은 다시 묻지 않았다")

    def test_none_without_filtered_unchanged(self):
        line, b, n = self._none_run([])
        self.assertEqual((line, n, b["answered_filtered"]), ("intent-critic — 질문 없음", 0, 0))

    def test_return_keys_unchanged(self):
        self._none_run([tic._q("D1", same_as=tic.ID1)], answers=[(tic.ID1, "잘못 골랐다", tic.OBS1)])
        text, b = self._head()
        keys = [line.split(":", 1)[0] for line in text.split("```qg-intent-return\n", 1)[1]
                .split("\n```", 1)[0].split("\n") if line[:1].isalpha()]
        self.assertEqual(keys, ["contract", "status", "reason", "reason_text", "outcome",
                                "result_line", "none_reason", "mode", "reviewed_head",
                                "reviewed_base", "session_dir", "answers_dir", "answers_dir_source",
                                "commit", "breadth", "other_teams", "overlaps", "answered_filtered",
                                "questions"])
        self.assertEqual(b["contract"], 3)

    # ---- 답 기록이 끝나지 못한 실행의 결과 줄과 `commit`(§1 · §3 · AC3 · AC24)

    def _recorded(self, n, text, *patches, missing=None):
        """질문 n 개를 묻고 세션 폴더의 답 입력 파일로 record(같은 프로세스 — 쓰기 실패를 넣는다) 뒤 render.
        text 는 묻는 질문 [(번호, 정체)] 를 받아 답 입력 글을 낸다. → (record rc, render 표준 출력, 돌려주는 꼴)."""
        repo = os.path.join(self.rd, "repo")
        os.makedirs(repo)
        tic._git_repo(repo)
        tic._filter_rd(self.rd)
        cands = [tic._q("D1"), tic._q("D2", kind="기본값", weight="동작")][:n]
        self._filter(tic._out(cands))
        qs = [(q["n"], q["id"]) for q in tic._by_state(self.rd, "ask")]
        if missing:
            os.remove(os.path.join(self.rd, missing))
        path = os.path.join(self.rd, "intent-answers.txt")
        tic._write(text(qs), path)
        with contextlib.ExitStack() as stack:
            for patch in patches:
                stack.enter_context(patch)
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            rc = ic.main(["record", "--rd", self.rd, "--repo", repo, "--answers", path])
        p = self._render()
        _t, b = self._head()
        self.assertEqual(b["result_line"], tic._last(p))
        return rc, p.stdout, b

    @staticmethod
    def _replace_fails(nth):
        return mock.patch("os.replace", side_effect=_fail_nth(os.replace, nth, target=QFILE))

    def test_hash_unknown_line_and_commit(self):   # AC3
        rc, _out, b = self._recorded(
            2, lambda qs: "=== n: %d · id: %s · pick: 의도다\n" % qs[0], self._replace_fails(2))
        self.assertEqual(rc, 1)
        self.assertEqual(b["result_line"], "intent-critic — 질문 2개를 물었다 · 답 1개(잘못 골랐다 0개)"
                                           " · 답하지 않음 1개 · 커밋 해시 확인 못 함")
        self.assertEqual(b["commit"], "unknown — 커밋 해시 확인 못 함")
        rows = b["questions"]
        self.assertEqual([(r["state"], r["answer"], r["wrong_choice"]) for r in rows],
                         [("답함", "의도다", False), ("답하지 않음", "-", False)])
        self.assertNotIn("묻기 전에 끝남", b["result_line"])

    def _assert_not_finished(self, b, out, k):
        line = ("intent-critic — 질문 %d개를 물었지만 답 기록을 끝내지 못했다 · "
                "작업 트리의 답 자리에 커밋되지 않은 답 파일이 있으면 커밋한다" % k)
        self.assertEqual(b["result_line"], line)
        self.assertEqual(re.findall(r"\d+", b["result_line"]), [str(k)])   # 답 파일의 수가 없다
        self.assertEqual(b["commit"], "-")
        self.assertEqual([r["state"] for r in b["questions"]], ["묻지 않음"] * k)
        self.assertNotIn("묻기 전에 끝남", out)

    def test_not_finished_line(self):   # AC24
        rc, out, b = self._recorded(
            2, lambda qs: "=== n: %d · id: %s · pick: 의도다\n" % qs[0], self._replace_fails(1))
        self.assertEqual(rc, 1)
        self._assert_not_finished(b, out, 2)

    def test_not_finished_line_without_answer_files(self):   # AC24 끝 문장
        rc, out, b = self._recorded(2, lambda qs: "그냥 글\n", self._replace_fails(1))
        self.assertEqual(rc, 1)
        self._assert_not_finished(b, out, 2)

    def test_blocked_record_result_line(self):   # 과제 사이 이음매 — 기록하지 않는 갈래
        # 설정 못 읽음 — record_ran 이 있는 한 번 쓰기라 보통 줄이다.
        rc, out, b = self._recorded(1, lambda qs: "=== n: %d · id: %s · pick: 의도다\n" % qs[0],
                                    missing="intent-config.txt")
        self.assertEqual(rc, 0)
        self.assertEqual(b["result_line"], "intent-critic — 질문 1개를 물었다 · 답 0개(잘못 골랐다 0개)")
        self.assertNotIn("물었지만", out)
        self.assertEqual([r["state"] for r in b["questions"]], ["답 기록 실패"])
        # 준비 파일 못 읽음 — 셀 수 없음 그대로.
        with tempfile.TemporaryDirectory() as rd:
            self.rd = rd
            rc, out, b = self._recorded(1, lambda qs: "=== n: %d · id: %s · pick: 의도다\n" % qs[0],
                                        missing="intent-plan.txt")
            self.assertEqual(rc, 0)
            self.assertEqual((b["status"], b["result_line"]), ("uncountable", ic.UNREADABLE))
            self.assertNotIn("물었지만", out)
            self.assertEqual([r["state"] for r in b["questions"]], ["답 기록 실패"])

    def test_resolve_commit(self):
        with tempfile.TemporaryDirectory() as root:
            repo = tic._git_repo(root)
            head = tic._git(repo, "rev-parse", "HEAD").stdout.strip()
            self.assertEqual(ic._resolve_commit(repo, "HEAD"), head)
            self.assertEqual(ic._resolve_commit(repo, "-"), "-")
            self.assertEqual(ic._resolve_commit(repo, "--all"), "-")
            self.assertEqual(ic._resolve_commit(repo, "no-such-rev"), "-")
            self.assertEqual(ic._resolve_commit(root + "/nope", "HEAD"), "-")


SIX = (
    # (이름, 기대 상태, mode, record_ran, 레코드 덧칸)
    ("answered", "답함", "pr", True, {"state": "answered", "answer": "잘못 골랐다",
                                      "file": "docs/a.md"}),
    ("failed", "답 기록 실패", "pr", True,
     {"state": "ask", "record_failed": True, "failed_answer": "잘못 골랐다",
      "failure": "답 자리가 심볼릭 링크다"}),
    ("silent", "답하지 않음", "pr", True, {"state": "ask"}),
    ("range", "묻지 않음", "range", False, {"state": "ask"}),
    ("early", "묻지 않음", "pr", False, {"state": "ask"}),
    ("over", "상한 넘어 남김", "pr", True, {"state": "over-cap"}),
)
QUESTION_ORDER = ["n", "id", "state", "answer", "answer_text", "wrong_choice", "failure", "file",
                  "evidence", "question", "target_source", "target_id", "label", "quote",
                  "observation", "why", "asked_before", "changed_observation"]


class TestQuestionRows(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.rd = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def _record(self, i, extra):
        rec = {"id": "src#D%d#방향" % i, "identified": True, "state": "ask", "n": i,
               "target_source": "src", "target_id": "D%d" % i, "kind": "방향", "weight": "방향",
               "quote": "구절", "label": "라벨", "question": "질문 %d?" % i,
               "evidence_lines": [1], "observation": ["   1\t[e2e] 관찰 1"],
               "read_quotes": [], "evidence_kinds": ["e2e"]}
        rec.update(extra)
        return rec

    def _seed(self, extras, mode="pr", record_ran=True):
        tic._filter_rd(self.rd, mode=mode)
        data = {"status": "ran", "call": "first-only", "counts": {}, "notices": [],
                "commit": "-", "commit_line": "", "none_reason": "-",
                "questions": [self._record(i + 1, e) for i, e in enumerate(extras)]}
        if record_ran:
            data["record_ran"] = True
        tic._write(ic.yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
                   self.rd, "intent-questions.yaml")

    def _render(self, mode="pr"):
        p = tic._cli("render", "--rd", self.rd, "--mode", mode)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def test_six_paths_give_five_states(self):
        for name, state, mode, ran, extra in SIX:
            with self.subTest(name=name):
                with tempfile.TemporaryDirectory() as rd:
                    self.rd = rd
                    self._seed([extra], mode=mode, record_ran=ran)
                    self._render(mode)
                    _t, block = tic._return_block(rd)
                    row = block["questions"][0]
                    self.assertEqual(row["state"], state)
                    result = tic._read(rd, "result.md")
                    self.assertIn("| %s | %s |" % (row["id"], state), result)
                    if name == "failed":
                        self.assertEqual(row["answer"], "잘못 골랐다")
                        self.assertIs(row["wrong_choice"], True)
                        self.assertEqual(row["failure"], "답 자리가 심볼릭 링크다")
        self.assertEqual(len(set(s for _n, s, _m, _r, _e in SIX)), 5)

    def test_result_line_counts_match_states(self):
        self._seed([SIX[0][4], SIX[1][4], SIX[2][4], SIX[2][4]])
        p = self._render()
        line = "intent-critic — 질문 4개를 물었다 · 답 1개(잘못 골랐다 1개) · 답하지 않음 2개"
        self.assertEqual(tic._last(p), line)
        _t, block = tic._return_block(self.rd)
        self.assertEqual(block["result_line"], line)
        self.assertEqual([r["state"] for r in block["questions"]].count("답하지 않음"), 2)

    def test_not_asked_lines(self):
        cases = (("range", False, "intent-critic — 질문 2개 묻지 않음(범위 모드)"),
                 ("pr", False, "intent-critic — 질문 2개 묻지 않음(묻기 전에 끝남)"))
        for mode, ran, line in cases:
            with self.subTest(mode=mode):
                with tempfile.TemporaryDirectory() as rd:
                    self.rd = rd
                    self._seed([{"state": "ask"}, {"state": "ask"}], mode=mode, record_ran=ran)
                    p = self._render(mode)
                    _t, block = tic._return_block(rd)
                    self.assertEqual(tic._last(p), line)
                    self.assertEqual(block["result_line"], line)
                    self.assertNotIn("물었다", block["result_line"])
                    self.assertNotIn("물었다", tic._last(p))

    def test_wrong_choice_is_bool_text(self):
        self._seed([SIX[0][4], SIX[2][4]])
        self._render()
        text, _b = tic._return_block(self.rd)
        self.assertIn("    wrong_choice: true\n", text)
        self.assertIn("    wrong_choice: false\n", text)
        self.assertNotIn("wrong_choice: yes", text)
        self.assertNotIn("wrong_choice: no\n", text)

    def test_question_fields_carried(self):
        tic._filter_rd(self.rd)
        tic._write(tic._out([tic._q("D1", lines=[1, 2])]), self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(p.returncode, 0, p.stderr)
        self._render()
        rec = tic._questions(self.rd)["questions"][0]
        _t, block = tic._return_block(self.rd)
        row = block["questions"][0]
        for key in ("question", "target_source", "target_id", "label", "quote"):
            self.assertEqual(row[key], rec[key], key)
        self.assertEqual(row["observation"], [ic._one_line(x) for x in rec["observation"]])
        self.assertEqual(len(row["observation"]), 2)
        self.assertEqual(row["n"], 1)

    def test_numbers_unique_per_run(self):
        tic._filter_rd(self.rd, answers=[(tic.ID1, "의도다", tic.OBS1)])
        items = [tic._q("D2"), tic._q("D2"), tic._q("D3"), tic._q("D4"), tic._q("D5"),
                 tic._q("D1", same_as=tic.ID1)]
        tic._write(tic._out(items), self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(p.returncode, 0, p.stderr)
        records = tic._questions(self.rd)["questions"]
        numbered = [r for r in records if r["state"] in ("ask", "over-cap")]
        self.assertEqual(sorted(r["n"] for r in numbered), [1, 2, 3, 4, 5])
        self.assertTrue([r for r in numbered if r["state"] == "over-cap"])
        for rec in records:
            if rec["state"] not in ("ask", "over-cap"):
                self.assertNotIn("n", rec)
        self._render()
        _t, block = tic._return_block(self.rd)
        self.assertEqual(sorted(r["n"] for r in block["questions"]), [1, 2, 3, 4, 5])

    def test_text_fields_are_folded_and_parse(self):
        bad = "줄\n바꿈\u2028가름\u202e방향 \"따옴표\" a: b"
        self._seed([{"question": bad, "label": bad, "quote": bad,
                     "observation": ["관찰\x07 하나\n둘", "   2\t[e2e] 관찰 2"]}])
        self._render()
        text, block = tic._return_block(self.rd)
        row = block["questions"][0]
        for key in ("question", "label", "quote"):
            for ch in ("\n", "\u2028", "\u202e", "\x07"):
                self.assertNotIn(ch, row[key], key)
        for line in row["observation"]:
            for ch in ("\n", "\u2028", "\u202e", "\x07"):
                self.assertNotIn(ch, line)
        for ch in ("\u2028", "\u202e", "\x07"):
            self.assertNotIn(ch, text)
        self.assertEqual(text.count("    question: "), 1)
        self.assertIn("\"따옴표\" a: b", row["question"])

    def test_question_keys_in_order(self):
        self._seed([SIX[0][4]])
        self._render()
        text, _b = tic._return_block(self.rd)
        keys = []
        for line in text.split("\n"):
            if line.startswith("  - "):
                keys.append(line[4:].split(":", 1)[0])
            elif line.startswith("    ") and not line.startswith("     "):
                keys.append(line.strip().split(":", 1)[0])
        self.assertEqual(keys, QUESTION_ORDER)

    def test_failure_and_answer_text_cells_are_folded(self):
        """답 기록 실패 행의 `answer` · `failure` · `answer_text`(목록 꼴) · 원문 칸도 한 줄로 접힌다."""
        bad = "줄\n바꿈\u2028가름\u202e방향\x07종 \"따옴표\" a: b"
        self._seed([{"record_failed": True, "failed_answer": bad, "failure": bad,
                     "answer_text": ["첫 " + bad, "둘째 줄"], "target_source": bad,
                     "target_id": bad}])
        self._render()
        text, block = tic._return_block(self.rd)
        row = block["questions"][0]
        self.assertEqual(row["state"], "답 기록 실패")
        for key in ("answer", "failure", "target_source", "target_id"):
            self.assertEqual(row[key], ic._one_line(bad), key)
        self.assertEqual(row["answer_text"], [ic._one_line("첫 " + bad), "둘째 줄"])
        for ch in ("\u2028", "\u202e", "\x07"):
            self.assertNotIn(ch, text)
        self.assertIn("    answer_text:\n      - %s\n      - \"둘째 줄\"\n"
                      % json.dumps(ic._one_line("첫 " + bad), ensure_ascii=False), text)
        self.assertIs(row["wrong_choice"], False)


ANS_DIR = tic.ANS_DIR
BLOCKED = "거르기 결과 · 설정 · 답 입력 중 읽지 못한 것이 있다"
MISMATCH = "정체가 맞지 않는 답 머리"


class TestAnswerInput(unittest.TestCase):
    """답 입력 — 질문 번호 머리 · 정체가 맞지 않는 머리(4a) · 답이 있던 질문에만 실패 표지(4b) · record 의 스위치."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = os.path.join(self.tmp.name, "repo")
        os.makedirs(self.repo)
        tic._git_repo(self.repo)
        self.rd = os.path.join(self.tmp.name, "rd")
        os.makedirs(self.rd)

    def tearDown(self):
        self.tmp.cleanup()

    def _asked(self, cands):
        tic._filter_rd(self.rd)
        tic._write(tic._out(cands), self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(tic._last(p), "intent-ask: %d" % len(cands))
        return [(q["n"], q["id"]) for q in tic._by_state(self.rd, "ask")]

    def _two(self):
        return self._asked([tic._q("D1"), tic._q("D2", kind="기본값", weight="동작")])

    def _head(self, q, pick):
        return "=== n: %d · id: %s · pick: %s\n" % (q[0], q[1], pick)

    def _record(self, text, env=None, answers=None):
        path = answers or os.path.join(self.rd, "intent-answers.txt")
        if text is not None:
            tic._write(text, path)
        p = tic._cli("record", "--rd", self.rd, "--repo", self.repo, "--answers", path, env=env)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def _render(self):
        r = tic._cli("render", "--rd", self.rd, "--mode", "pr")
        self.assertEqual(r.returncode, 0, r.stderr)
        text, block = tic._return_block(self.rd)
        _check_vocab(self, block)
        rows = {}
        for row in block["questions"]:
            rows[row["n"]] = row
        return tic._last(r), rows, text

    def _files(self):
        d = os.path.join(self.repo, ANS_DIR)
        return sorted(os.listdir(d)) if os.path.isdir(d) else []

    def _body(self, name):
        return tic._read(self.repo, ANS_DIR, name)

    def test_second_of_same_identity(self):
        qs = self._asked([tic._q("D1", question="첫째 글"), tic._q("D1", question="둘째 글")])
        self.assertEqual(qs[0][1], qs[1][1])
        p = self._record(tic._header(self.rd, qs[0][1], "의도다", nth=2) + "\n")
        self.assertEqual(tic._last(p), "record: 1")
        files = self._files()
        self.assertEqual(len(files), 1)
        body = self._body(files[0])
        self.assertIn("## 질문\n\n둘째 글", body)
        self.assertNotIn("첫째 글", body)
        _line, rows, _t = self._render()
        self.assertEqual(rows[qs[1][0]]["state"], "답함")
        self.assertTrue(rows[qs[1][0]]["question"].startswith("둘째 글"))
        self.assertEqual(rows[qs[0][0]]["state"], "답하지 않음")
        self.assertTrue(rows[qs[0][0]]["question"].startswith("첫째 글"))

    def test_empty_input_marks_unanswered(self):
        self._two()
        p = self._record("")
        self.assertEqual(p.stdout.splitlines(), ["record: 0"])
        line, rows, _t = self._render()
        self.assertEqual([r["state"] for r in rows.values()], ["답하지 않음", "답하지 않음"])
        self.assertEqual(line, "intent-critic — 질문 2개를 물었다 · 답 0개(잘못 골랐다 0개) · 답하지 않음 2개")

    def test_wrong_header_after_typed_answer(self):
        qs = self._two()
        text = (self._head(qs[0], "typed") + "이유 글\n"
                + "=== n: %d · id: 틀린#정체#방향 · pick: 잘못 골랐다\n딸린 글\n" % qs[1][0])
        p = self._record(text)
        lines = p.stdout.splitlines()
        self.assertIn(MISMATCH + " 1개", lines)
        self.assertEqual(tic._last(p), "record: 1")
        files = self._files()
        self.assertEqual(len(files), 1)
        raw = self._body(files[0]).split("## 답 원문\n", 1)[1]
        self.assertEqual(raw.strip(), "이유 글")
        for part in ("딸린 글", "=== n:", "틀린#정체"):
            self.assertNotIn(part, raw)
        _line, rows, _t = self._render()
        first, second = rows[qs[0][0]], rows[qs[1][0]]
        self.assertEqual((first["state"], first["answer_text"]), ("답함", ["이유 글"]))
        self.assertEqual((second["state"], second["answer"], second["wrong_choice"], second["failure"]),
                         ("답 기록 실패", "잘못 골랐다", True, MISMATCH))
        # 번호만 맞은 머리 아래 글은 답 파일에 실리지 않고 그 질문의 실패 기록에 남는다(AC1).
        self.assertEqual(second["answer_text"], ["딸린 글"])

    def test_unknown_number_only_disclosed(self):
        qs = self._two()
        p = self._record("=== n: 9 · id: x · pick: 의도다\n=== id: %s · pick: 의도다\n" % qs[0][1])
        self.assertIn(MISMATCH + " 2개", p.stdout.splitlines())
        self.assertNotIn("답 기록 실패", p.stdout)
        self.assertEqual(tic._last(p), "record: 0")
        self.assertEqual(self._files(), [])
        self.assertIn(MISMATCH + " 2개", tic._questions(self.rd)["record_notices"])
        _line, rows, _t = self._render()
        self.assertEqual([r["state"] for r in rows.values()], ["답하지 않음", "답하지 않음"])

    def test_duplicate_number_first_wins(self):
        qs = self._two()
        p = self._record(self._head(qs[0], "의도다") + self._head(qs[0], "잘못 골랐다"))
        line = "같은 질문 번호의 답 머리를 한 번만 받았다 — 더 나온 머리 1개"
        self.assertIn(line, p.stdout.splitlines())
        self.assertIn(line, tic._questions(self.rd)["record_notices"])
        self.assertEqual(tic._last(p), "record: 1")
        files = self._files()
        self.assertEqual(len(files), 1)
        self.assertEqual(ic.ia.parse_answer_file(self._body(files[0]))["answer"], "의도다")
        _line, rows, _t = self._render()
        self.assertEqual((rows[qs[0][0]]["state"], rows[qs[0][0]]["answer"]), ("답함", "의도다"))
        self.assertEqual(rows[qs[1][0]]["state"], "답하지 않음")

    def test_received_answer_beats_identity_wrong_header(self):
        """같은 번호에 정체가 틀린 머리가 먼저 오고 받은 머리가 뒤따르면 받은 답이 이긴다 — 그 질문은 답함이다."""
        qs = self._two()
        text = ("=== n: %d · id: 틀린#정체#방향 · pick: 잘못 골랐다\n" % qs[0][0]
                + self._head(qs[0], "의도다"))
        p = self._record(text)
        self.assertIn(MISMATCH + " 1개", p.stdout.splitlines())
        self.assertNotIn("답 기록 실패", p.stdout)
        self.assertEqual(tic._last(p), "record: 1")
        _line, rows, _t = self._render()
        self.assertEqual((rows[qs[0][0]]["state"], rows[qs[0][0]]["answer"]), ("답함", "의도다"))
        self.assertEqual(rows[qs[1][0]]["state"], "답하지 않음")

    def test_huge_number_header_counts_as_mismatched(self):
        """5000자리 번호의 머리는 숫자로 읽지 않고(파이썬 3.11 이상의 자릿수 한도) 맞지 않는 머리로 센다."""
        qs = self._two()
        huge = "=== n: " + "9" * 5000 + " · id: x · pick: 의도다\n"
        self.assertEqual(ic._header_parts(huge.rstrip("\n"))[0], None)
        p = self._record(huge + self._head(qs[0], "의도다"))
        lines = p.stdout.splitlines()
        self.assertIn(MISMATCH + " 1개", lines)
        self.assertEqual(tic._last(p), "record: 1")
        _line, rows, _t = self._render()
        self.assertEqual(rows[qs[0][0]]["state"], "답함")
        self.assertEqual(rows[qs[1][0]]["state"], "답하지 않음")

    def test_unreadable_pick_fails_that_question(self):
        """번호 · 정체는 맞는데 고른 것이 라벨 · typed 가 아니다 — 그 질문은 답 기록 실패(답 모름)이고 아래 글은
        답 파일에 싣지 않는다(결과 파일의 남긴 글에 남는다 — TestLeftover)."""
        qs = self._two()
        p = self._record(self._head(qs[0], "아마") + "딸린 글\n" + self._head(qs[1], "typed") + "의도다\n")
        lines = p.stdout.splitlines()
        self.assertIn("답 기록 실패 1개 — 답을 읽지 못함", lines)
        self.assertNotIn(MISMATCH, p.stdout)
        self.assertFalse([l for l in lines if l.startswith("머리 앞의")], lines)
        self.assertEqual(tic._last(p), "record: 1")
        raw = self._body(self._files()[0]).split("## 답 원문\n", 1)[1]
        self.assertEqual(raw.strip(), "의도다")
        _line, rows, _t = self._render()
        first, second = rows[qs[0][0]], rows[qs[1][0]]
        self.assertEqual((first["state"], first["answer"], first["failure"], first["answer_text"]),
                         ("답 기록 실패", "-", "답을 읽지 못함", "-"))
        self.assertEqual((second["state"], second["answer_text"]), ("답함", ["의도다"]))

    def test_typed_line_starting_with_equals_stays_text(self):
        qs = self._two()
        p = self._record(self._head(qs[0], "typed") + "의도다 — 이유\n=== 메모 ===\n===\n")
        self.assertNotIn(MISMATCH, p.stdout)
        self.assertEqual(tic._last(p), "record: 1")
        raw = self._body(self._files()[0]).split("## 답 원문\n", 1)[1]
        self.assertEqual(raw.strip(), "의도다 — 이유\n=== 메모 ===\n===")
        _line, rows, _t = self._render()
        self.assertEqual(rows[qs[0][0]]["answer_text"], ["의도다 — 이유", "=== 메모 ===", "==="])

    def test_failed_answer_carried(self):
        qs = self._asked([tic._q("D1")])
        with tempfile.TemporaryDirectory() as other:
            os.makedirs(os.path.join(self.repo, "docs"))
            os.symlink(other, os.path.join(self.repo, ANS_DIR))
            p = self._record(self._head(qs[0], "typed") + "잘못 골랐다 — 이유\n둘째 줄\n")
            self.assertEqual(os.listdir(other), [])
        self.assertEqual(tic._last(p), "record: 0")
        line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["failure"]),
                         ("답 기록 실패", "잘못 골랐다", True, "답 자리가 심볼릭 링크다"))
        self.assertEqual(row["answer_text"], ["잘못 골랐다 — 이유", "둘째 줄"])
        # 답 기록이 돌았다 — 「묻기 전에 끝남」 이 아니다.
        self.assertEqual(line, "intent-critic — 질문 1개를 물었다 · 답 0개(잘못 골랐다 0개)")

    def test_typed_answer_text_folded_in_return(self):
        qs = self._asked([tic._q("D1")])
        self._record(self._head(qs[0], "typed") + "의도다 — 숨은\u2028줄\x07종\u202e방향\n")
        _line, rows, text = self._render()
        self.assertEqual(rows[qs[0][0]]["answer_text"], [ic._one_line("의도다 — 숨은\u2028줄\x07종\u202e방향")])
        for ch in ("\u2028", "\x07", "\u202e"):
            self.assertNotIn(ch, text)

    def test_typed_answer_text_on_success(self):
        qs = self._two()
        p = self._record(self._head(qs[0], "typed") + "의도다 — 첫 줄\n둘째 줄\n"
                         + self._head(qs[1], "잘못 골랐다"))
        self.assertEqual(tic._last(p), "record: 2")
        _line, rows, text = self._render()
        first, second = rows[qs[0][0]], rows[qs[1][0]]
        self.assertEqual((first["state"], first["answer"], first["answer_text"]),
                         ("답함", "의도다", ["의도다 — 첫 줄", "둘째 줄"]))
        self.assertEqual((second["state"], second["answer"], second["answer_text"]),
                         ("답함", "잘못 골랐다", "-"))
        self.assertIn("    answer_text:\n      - \"의도다 — 첫 줄\"\n      - \"둘째 줄\"\n", text)

    def test_unreadable_config_fails_only_answered(self):
        qs = self._two()
        os.remove(os.path.join(self.rd, "intent-config.txt"))
        p = self._record(self._head(qs[0], "잘못 골랐다"))
        lines = p.stdout.splitlines()
        self.assertEqual(lines[0], "답을 기록하지 못했다 — " + BLOCKED)
        self.assertIn("답 기록 실패 1개 — " + BLOCKED, lines)
        self.assertEqual(tic._last(p), "record: 0")
        line, rows, _t = self._render()
        first, second = rows[qs[0][0]], rows[qs[1][0]]
        self.assertEqual((first["state"], first["answer"], first["wrong_choice"], first["failure"]),
                         ("답 기록 실패", "잘못 골랐다", True, BLOCKED))
        self.assertEqual(second["state"], "답하지 않음")
        self.assertEqual(line, "intent-critic — 질문 2개를 물었다 · 답 0개(잘못 골랐다 0개) · 답하지 않음 1개")

    def test_stray_text_does_not_fail_others(self):
        qs = self._two()
        p = self._record("잘못 골랐다\n" + self._head(qs[0], "의도다"))
        self.assertIn("머리 앞의 답 글을 읽지 못함 1줄", p.stdout.splitlines())
        self.assertNotIn("답 기록 실패", p.stdout)
        self.assertEqual(tic._last(p), "record: 1")
        _line, rows, _t = self._render()
        self.assertEqual(rows[qs[0][0]]["state"], "답함")
        self.assertEqual(rows[qs[1][0]]["state"], "답하지 않음")

    def test_unreadable_input_file_keeps_failure(self):
        qs = self._two()
        p = self._record(None, answers=os.path.join(self.tmp.name, "none.txt"))
        self.assertIn("답 기록 실패 2개 — " + BLOCKED, p.stdout.splitlines())
        self.assertEqual(tic._last(p), "record: 0")
        line, rows, _t = self._render()
        for q in qs:
            self.assertEqual((rows[q[0]]["state"], rows[q[0]]["answer"]), ("답 기록 실패", "-"))
        self.assertEqual(line, "intent-critic — 질문 2개를 물었다 · 답 0개(잘못 골랐다 0개)")

    # ---- 직접 쓴 답의 라벨 읽기(AC4) · 어긋난 머리의 원문과 「잘못 골랐다」(AC1) · T2

    def _wrong_head(self, q, pick):
        return "=== n: %d · id: 틀린#정체#방향 · pick: %s\n" % (q[0], pick)

    def test_typed_label_needs_separator(self):
        """선택지 글자 바로 뒤가 끝 · 공백 · 구분 글자(— - : , .)일 때만 그 선택지다(AC4)."""
        qs = self._asked([tic._q("D1")])
        p = self._record(self._head(qs[0], "typed") + "의도다만 아닌 것 같다\n")
        self.assertEqual(tic._last(p), "record: 1")
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["answer_text"]),
                         ("답함", "지금은 모르겠다", ["의도다만 아닌 것 같다"]))
        self.assertEqual(ic.ia.parse_answer_file(self._body(self._files()[0]))["answer"],
                         "지금은 모르겠다")
        for text in ("의도다 — 이유", "의도다", "의도다\n둘째 줄", "의도다: x", "의도다, x",
                     "의도다. x", "의도다-x", "  의도다 — 앞 공백", "의도다\t탭", "의도다\r\n둘째 줄"):
            with self.subTest(text=text):
                self.assertEqual(ic.read_label(text), "의도다")
        self.assertEqual(ic.read_label("잘못 골랐다 — 이유"), "잘못 골랐다")
        self.assertEqual(ic.read_label("지금은 모르겠다."), "지금은 모르겠다")
        for text in ("의도다만 아닌 것 같다", "잘못 골랐다고 보진 않는다", "", "아마 의도다"):
            with self.subTest(text=text):
                self.assertEqual(ic.read_label(text), "지금은 모르겠다")

    def test_label_followed_by_other_punctuation(self):
        """목록 밖 글자(! ? ) 전각 ：)가 붙으면 라벨 없는 글 — 원문은 남는다(Review Focus 3)."""
        qs = self._two()
        p = self._record(self._head(qs[0], "typed") + "의도다!\n"
                         + self._head(qs[1], "typed") + "잘못 골랐다)\n")
        self.assertEqual(tic._last(p), "record: 2")
        _line, rows, _t = self._render()
        for q, raw in ((qs[0], "의도다!"), (qs[1], "잘못 골랐다)")):
            row = rows[q[0]]
            self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["answer_text"]),
                             ("답함", "지금은 모르겠다", False, [raw]))
        for text in ("의도다?", "의도다：x", "잘못 골랐다)"):
            with self.subTest(text=text):
                self.assertEqual(ic.read_label(text), "지금은 모르겠다")

    def test_mismatched_typed_text_kept_and_wrong_choice(self):
        """번호는 맞고 정체가 틀린 머리 아래 직접 쓴 「잘못 골랐다 — 이유」 — 원문이 남고 wrong_choice 가 선다(AC1)."""
        qs = self._two()
        p = self._record(self._wrong_head(qs[0], "typed") + "잘못 골랐다 — 이유\n둘째 줄\n")
        self.assertIn(MISMATCH + " 1개", p.stdout.splitlines())
        self.assertEqual(tic._last(p), "record: 0")
        self.assertEqual(self._files(), [])
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["failure"],
                          row["file"]),
                         ("답 기록 실패", "잘못 골랐다", True, MISMATCH, "-"))
        self.assertEqual(row["answer_text"], ["잘못 골랐다 — 이유", "둘째 줄"])
        self.assertEqual(rows[qs[1][0]]["state"], "답하지 않음")

    def test_mismatched_typed_not_wrong_when_text_negates(self):
        """「잘못 골랐다고 보진 않는다」 는 「잘못 골랐다」 가 아니다 — wrong_choice 가 서지 않고 원문은 남는다(AC1)."""
        qs = self._two()
        self._record(self._wrong_head(qs[0], "typed") + "잘못 골랐다고 보진 않는다\n")
        self.assertEqual(self._files(), [])
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["wrong_choice"], row["failure"]),
                         ("답 기록 실패", False, MISMATCH))
        self.assertNotEqual(row["answer"], "잘못 골랐다")
        self.assertEqual(row["answer_text"], ["잘못 골랐다고 보진 않는다"])

    def test_mismatched_label_wrong_choice_kept(self):
        """번호만 맞은 머리가 선택지 「잘못 골랐다」 를 골랐다 — 지금처럼 wrong_choice 가 선다(AC1)."""
        qs = self._two()
        self._record(self._wrong_head(qs[0], "잘못 골랐다"))
        self.assertEqual(self._files(), [])
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["failure"],
                          row["answer_text"]),
                         ("답 기록 실패", "잘못 골랐다", True, MISMATCH, "-"))

    def test_mismatched_label_text_below_kept(self):
        """번호만 맞은 머리가 라벨을 골랐고 그 아래 글이 있다 — 그 글이 answer_text 에 남는다(AC1)."""
        qs = self._two()
        self._record(self._wrong_head(qs[0], "잘못 골랐다") + "\n이유 한 줄\n\n")
        self.assertEqual(self._files(), [])
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["answer_text"]),
                         ("답 기록 실패", "잘못 골랐다", True, ["이유 한 줄"]))

    def _typed_wrong_survives(self, missing, failure):
        """기록하지 않는 갈래에서도 직접 쓴 「잘못 골랐다」 가 그 행에 남는다(T2 — 설계 D65)."""
        qs = self._two()
        os.remove(os.path.join(self.rd, missing))
        p = self._record(self._head(qs[0], "typed") + "잘못 골랐다 — 이유\n둘째 줄\n")
        self.assertEqual(p.stdout.splitlines()[0], "답을 기록하지 못했다 — " + failure)
        self.assertEqual(tic._last(p), "record: 0")
        self.assertEqual(self._files(), [])
        _line, rows, _t = self._render()
        row = rows[qs[0][0]]
        self.assertEqual((row["state"], row["answer"], row["wrong_choice"], row["failure"]),
                         ("답 기록 실패", "잘못 골랐다", True, failure))
        self.assertEqual(row["answer_text"], ["잘못 골랐다 — 이유", "둘째 줄"])

    def test_typed_wrong_choice_survives_unreadable_plan(self):
        self._typed_wrong_survives("intent-plan.txt", "준비 파일(intent-plan.txt)을 읽지 못함")

    def test_typed_wrong_choice_survives_unreadable_config(self):
        self._typed_wrong_survives("intent-config.txt", BLOCKED)

    def test_parse_answer_input_blocks_and_preamble(self):
        """`blocks` 는 첫 머리 앞 글을 뺀 모든 줄을 머리 줄째 차례대로 덮고, `preamble` 은 첫 머리 앞 줄들이다."""
        known = {1: "a#D1#방향", 2: "a#D2#방향"}
        text = ("앞 글\r\n"
                "=== n: 1 · id: a#D1#방향 · pick: typed\r\n의도다\r\n"
                "=== n: 2 · id: 틀림 · pick: typed\r\n잘못 골랐다\n\n"
                "=== n: 1 · id: a#D1#방향 · pick: 의도다\n더 나온 글\n"
                "=== n: 2 · id: a#D2#방향 · pick: 아마\n못 읽은 글\n"
                "=== id: x · pick: 의도다\n번호 없는 글\n")
        parsed = ic.parse_answer_input(text, known)
        self.assertEqual(parsed["preamble"], ["앞 글\r"])
        self.assertEqual([(b["n"], b["accepted"]) for b in parsed["blocks"]],
                         [(1, True), (2, False), (1, False), (2, True), (None, False)])
        covered = []
        for block in parsed["blocks"]:
            covered += block["lines"]
        self.assertEqual(parsed["preamble"] + covered, text.split("\n"))
        self.assertEqual(parsed["blocks"][0]["lines"][0], "=== n: 1 · id: a#D1#방향 · pick: typed\r")
        self.assertEqual(parsed["mismatched"],
                         [{"n": 2, "pick": "typed", "lines": ["잘못 골랐다", ""]},
                          {"n": None, "pick": "의도다", "lines": ["번호 없는 글", ""]}])
        self.assertEqual((parsed["orphan"], parsed["duplicates"], len(parsed["entries"])), (1, 1, 2))
        self.assertEqual(ic.parse_answer_input("", known)["blocks"], [])

    def test_retired_switches_do_not_stop_record(self):
        # 은퇴한 두 변수는 record 를 막지 않는다 — 켜도 답 파일을 쓰고 커밋한다.
        # 짝: 같은 입력이 끄기 변수 없이도 같은 파일 수를 쓴다(test_second_of_same_identity 의 꼴).
        for var in (STAGE, GLOBAL):
            with self.subTest(var=var):
                qs = self._two()
                env = tic._env(**{var: "1"})
                p = self._record(self._head(qs[0], "의도다"), env=env)
                self.assertEqual(tic._last(p), "record: 1")
                self.assertNotIn("꺼짐", p.stdout)
                self.assertEqual(len(self._files()), 1)
                self.assertEqual(tic._git(self.repo, "status", "--porcelain").stdout, "")
                shutil.rmtree(os.path.join(self.repo, "docs"))
                tic._git(self.repo, "reset", "--hard", "-q", "HEAD~1")


NOSPACE = "No space left on device"
QFILE = "intent-questions.yaml"


def _fail_nth(real, nth, keep=None, target=None):
    """real 을 감싸 nth 번째 호출(target 이 있으면 대상 파일 이름이 그것인 호출만 센다)에 디스크 참 실패를 낸다.
    keep 이 있으면 실패 직전에 그 함수를 부른다(그때의 질문 기록 바이트를 잡는다)."""
    calls = []

    def fake(*args, **kwargs):
        if target is None or os.path.basename(str(args[1])) == target:
            calls.append(args)
            if len(calls) == nth:
                if keep:
                    keep()
                raise OSError(28, NOSPACE)
        return real(*args, **kwargs)
    return fake


class TestRecordOrder(unittest.TestCase):
    """질문 기록 — 커밋 앞 원자 쓰기 · 커밋 뒤 커밋 결과만 덧쓰기 · 두 실패 갈래의 화면 줄과 종료 코드
    (§1 · AC3 · AC23 · AC24 · AC25). 쓰기 실패는 같은 프로세스의 `main` 에 표준 라이브러리 호출로 넣는다."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = os.path.join(self.tmp.name, "repo")
        os.makedirs(self.repo)
        tic._git_repo(self.repo)
        self.rd = os.path.join(self.tmp.name, "rd")
        os.makedirs(self.rd)

    def tearDown(self):
        os.chmod(self.rd, 0o755)
        self.tmp.cleanup()

    def _asked(self, cands):
        tic._filter_rd(self.rd)
        tic._write(tic._out(cands), self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(tic._last(p), "intent-ask: %d" % len(cands))
        return [(q["n"], q["id"]) for q in tic._by_state(self.rd, "ask")]

    def _head(self, q, pick):
        return "=== n: %d · id: %s · pick: %s\n" % (q[0], q[1], pick)

    def _run(self, text, *patches):
        """`main(["record", …])` 을 같은 프로세스에서 — (rc, 표준 출력 줄들). 예외가 새면 시험이 죽는다."""
        path = os.path.join(self.tmp.name, "answers.txt")
        tic._write(text, path)
        out = io.StringIO()
        with contextlib.ExitStack() as stack:
            for patch in patches:
                stack.enter_context(patch)
            stack.enter_context(contextlib.redirect_stdout(out))
            rc = ic.main(["record", "--rd", self.rd, "--repo", self.repo, "--answers", path])
        return rc, out.getvalue().splitlines()

    def _replace_fails(self, nth, keep=None):
        return mock.patch("os.replace", side_effect=_fail_nth(os.replace, nth, keep, QFILE))

    def _fsync_fails(self, nth, keep=None):
        return mock.patch("os.fsync", side_effect=_fail_nth(os.fsync, nth, keep))

    def _qbytes(self):
        return Path(self.rd, QFILE).read_bytes()

    def _head_sha(self):
        return tic._git(self.repo, "rev-parse", "HEAD").stdout.strip()

    def _short_sha(self):
        return tic._git(self.repo, "rev-parse", "--short", "HEAD").stdout.strip()

    def _ans_files(self):
        d = os.path.join(self.repo, ANS_DIR)
        return sorted(os.listdir(d)) if os.path.isdir(d) else []

    def _ignore_answers(self):
        tic._write(ANS_DIR + "/\n", self.repo, ".gitignore")

    def test_pre_commit_record_has_rows_and_empty_commit(self):   # AC3
        qs = self._asked([tic._q("D1"), tic._q("D2", kind="기본값", weight="동작"),
                          tic._q("D3", kind="기본값", weight="동작")])
        text = (self._head(qs[0], "typed") + "의도다 — 이유\n"
                + "=== n: %d · id: 틀린#정체#방향 · pick: 잘못 골랐다\n" % qs[2][0])
        before = self._head_sha()
        rc, _lines = self._run(text, self._replace_fails(2))
        self.assertEqual(rc, 1)
        self.assertNotEqual(self._head_sha(), before)   # 커밋은 됐다 — 덧쓰기만 실패
        data = tic._questions(self.rd)
        rows = {}
        for record in data["questions"]:
            rows[record["n"]] = record
        first, second, third = rows[qs[0][0]], rows[qs[1][0]], rows[qs[2][0]]
        self.assertEqual((first["state"], first["answer"], first["answer_text"]),
                         ("answered", "의도다", ["의도다 — 이유"]))
        self.assertEqual(first["file"], ANS_DIR + "/" + self._ans_files()[0])
        self.assertEqual(second["state"], "ask")
        self.assertNotIn("file", second)
        self.assertEqual((third["state"], third["failed_answer"], third["failure"]),
                         ("ask", "잘못 골랐다", MISMATCH))
        self.assertTrue(third["record_failed"])
        self.assertIs(data["record_ran"], True)
        self.assertEqual(data["commit"], "")
        self.assertNotIn("commit_line", data)
        self.assertIn(MISMATCH + " 1개", data["record_notices"])

    def test_post_commit_overwrite_failure(self):   # AC3
        qs = self._asked([tic._q("D1")])
        listing = sorted(os.listdir(self.rd))
        rc, lines = self._run(self._head(qs[0], "의도다"), self._replace_fails(2))
        self.assertEqual(rc, 1)
        self.assertEqual(lines[-3:], ["답 파일 1개를 커밋했다(%s)" % self._short_sha(),
                                      "질문 기록에 커밋 결과를 적지 못했다 — " + NOSPACE,
                                      "record: 1"])
        # 임시 파일 · 커밋 표지 파일 같은 새 파일이 없다.
        self.assertEqual(sorted(os.listdir(self.rd)), listing)

    def test_post_commit_overwrite_failure_after_commit_failure(self):   # AC3 · AC25
        qs = self._asked([tic._q("D1")])
        self._ignore_answers()
        rc, lines = self._run(self._head(qs[0], "의도다"), self._replace_fails(2))
        self.assertEqual(rc, 1)
        self.assertEqual(lines[-3:], ["답 파일을 커밋하지 못했다 — 답 자리를 git 이 무시한다(파일은 남겼다)",
                                      "질문 기록에 커밋 결과를 적지 못했다 — " + NOSPACE,
                                      "record: 1"])

    def test_commit_failure_rows_answered(self):   # AC25
        qs = self._asked([tic._q("D1")])
        self._ignore_answers()
        rc, lines = self._run(self._head(qs[0], "의도다"))
        self.assertEqual(rc, 0)
        line = "답 파일을 커밋하지 못했다 — 답 자리를 git 이 무시한다(파일은 남겼다)"
        self.assertEqual(lines[-2:], [line, "record: 1"])
        data = tic._questions(self.rd)
        self.assertEqual((data["questions"][0]["state"], data["questions"][0]["answer"]),
                         ("answered", "의도다"))
        self.assertEqual((data["commit"], data["commit_line"]),
                         ("failed — 답 자리를 git 이 무시한다", line))

    def test_pre_commit_write_fails_no_commit(self):   # AC24
        qs = self._asked([tic._q("D1")])
        before, old = self._head_sha(), self._qbytes()
        listing = sorted(os.listdir(self.rd))
        rc, lines = self._run(self._head(qs[0], "의도다"), self._replace_fails(1))
        self.assertEqual(rc, 1)
        self.assertEqual(lines[-2:], ["질문 기록을 쓰지 못해 답 파일 1개를 커밋하지 않았다 — "
                                      + NOSPACE + "(파일은 남겼다)", "record: 1"])
        self.assertEqual(self._head_sha(), before)
        self.assertEqual(len(self._ans_files()), 1)
        self.assertEqual(tic._git(self.repo, "ls-files", "--", ANS_DIR).stdout, "")
        self.assertEqual(self._qbytes(), old)
        self.assertNotIn("record_ran", tic._questions(self.rd))
        self.assertEqual(sorted(os.listdir(self.rd)), listing)

    def test_pre_commit_write_fails_without_answer_files(self):   # AC24 끝 문장
        # 받은 답 없음(머리 줄 없는 입력) · 기록하지 않는 갈래(설정 못 읽음) — 둘 다 한 번만 쓰는 쓰기다.
        for case in ("no-header", "blocked"):
            with self.subTest(case=case):
                shutil.rmtree(self.rd)
                os.makedirs(self.rd)
                qs = self._asked([tic._q("D1")])
                text = "그냥 글\n"
                if case == "blocked":
                    os.remove(os.path.join(self.rd, "intent-config.txt"))
                    text = self._head(qs[0], "의도다")
                old = self._qbytes()
                rc, lines = self._run(text, self._replace_fails(1))
                self.assertEqual(rc, 1)
                self.assertEqual(lines[-2:], ["질문 기록을 쓰지 못해 답 파일 0개를 커밋하지 않았다 — "
                                              + NOSPACE + "(파일은 남겼다)", "record: 0"])
                self.assertEqual(self._qbytes(), old)
                self.assertEqual(self._ans_files(), [])

    def test_atomic_write_keeps_previous_bytes(self):   # AC23
        qs = self._asked([tic._q("D1")])
        listing = sorted(os.listdir(self.rd))
        old = self._qbytes()
        before = self._head_sha()
        # 여는 단계 실패 — 세션 폴더에 새 파일을 만들 수 없다.
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            self.skipTest("root 는 쓰기 권한을 막을 수 없다")
        os.chmod(self.rd, 0o555)
        try:
            rc, lines = self._run(self._head(qs[0], "의도다"))
        finally:
            os.chmod(self.rd, 0o755)
        self.assertEqual(rc, 1)
        self.assertEqual(lines[-2], "질문 기록을 쓰지 못해 답 파일 1개를 커밋하지 않았다 — "
                                    "Permission denied(파일은 남겼다)")
        self.assertEqual((self._qbytes(), sorted(os.listdir(self.rd))), (old, listing))
        self.assertEqual(self._head_sha(), before)
        # 쓰는 도중 실패 — 커밋 앞 쓰기의 fsync.
        shutil.rmtree(os.path.join(self.repo, "docs"))
        rc, lines = self._run(self._head(qs[0], "의도다"), self._fsync_fails(1))
        self.assertEqual(rc, 1)
        self.assertEqual((self._qbytes(), sorted(os.listdir(self.rd))), (old, listing))
        self.assertEqual(self._head_sha(), before)
        # 커밋 앞 기록이 있는 상태에서 덧쓰기 도중 실패 — 커밋 앞 기록이 바이트 그대로 남는다.
        shutil.rmtree(os.path.join(self.repo, "docs"))
        caught = []
        rc, lines = self._run(self._head(qs[0], "의도다"),
                              self._fsync_fails(2, keep=lambda: caught.append(self._qbytes())))
        self.assertEqual(rc, 1)
        self.assertEqual(lines[-2], "질문 기록에 커밋 결과를 적지 못했다 — " + NOSPACE)
        self.assertEqual(len(caught), 1)
        self.assertEqual(self._qbytes(), caught[0])
        self.assertNotEqual(caught[0], old)
        self.assertEqual(tic._questions(self.rd)["commit"], "")
        self.assertEqual(sorted(os.listdir(self.rd)), listing)

    def test_blocked_single_write_has_record_ran(self):   # 과제 사이 이음매(Task 4 · 5 가 읽는 신호)
        for missing in ("intent-plan.txt", "intent-config.txt"):
            with self.subTest(missing=missing):
                shutil.rmtree(self.rd)
                os.makedirs(self.rd)
                qs = self._asked([tic._q("D1")])
                os.remove(os.path.join(self.rd, missing))
                rc, _lines = self._run(self._head(qs[0], "의도다"))
                self.assertEqual(rc, 0)
                data = tic._questions(self.rd)
                self.assertIs(data["record_ran"], True)
                self.assertEqual(data["commit"], "-")

    def test_state_values_unchanged(self):   # AC3
        self.assertEqual(ic.QUESTION_STATES,
                         ("답함", "답 기록 실패", "답하지 않음", "묻지 않음", "상한 넘어 남김"))
        self.assertEqual(ic.RETURN_OUTCOMES, ("questions", "none", "no-evidence", "all-filtered"))


LEFT_HEAD = "답 기록 실패 — 답 파일에 실리지 않은 답 입력의 글:"
LEFT_WHOLE = ("어느 글이 답 파일에 실렸는지 가르지 못해 답 입력의 글을 모두 실었다 — "
              "답 파일에 이미 실린 글이 섞여 있을 수 있다")
LEFT_UNREAD = "- 남긴 글을 확인하지 못했다 — 답 입력 파일(%s)을 읽지 못함"
INPUT = "intent-answers.txt"
STRAY = "=== n: 9 · id: x · pick: 의도다"


def _leftover_lines(result_text):
    """결과 파일에서 남긴 글 머리 줄 다음의 `> ` 줄들(표지를 뗀 글) — 머리 줄 바로 아래의 통째 알림 줄은
    건너뛴다. 머리 줄이 없으면 []."""
    lines = result_text.split("\n")
    if LEFT_HEAD not in lines:
        return []
    i = lines.index(LEFT_HEAD) + 1
    if i < len(lines) and lines[i] == LEFT_WHOLE:
        i += 1
    out = []
    while i < len(lines) and lines[i].startswith("> "):
        out.append(lines[i][2:])
        i += 1
    return out


def _critic_section(result_text):
    """result.md 의 `## intent-critic` 절(끝에 덧붙는다) — 머리 줄 뒤 글."""
    return result_text.split("\n## intent-critic\n", 1)[1]


def _table_rows(result_text):
    return len([l for l in _critic_section(result_text).split("\n") if l.startswith("| ")])


class TestLeftover(unittest.TestCase):
    """남긴 글 — render 가 세션 폴더의 답 입력 파일을 record 와 같은 읽기로 다시 갈라, 답 파일에 실리지 않은
    글을 결과 파일의 「답 기록 실패」 묶음에 남긴다(§1 · AC2 · AC23 · AC24 · AC26)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self._fresh("a")

    def tearDown(self):
        self.tmp.cleanup()

    def _fresh(self, name):
        """새 리포 · 세션 폴더 한 벌 — 한 시험 안에서 여러 실행을 견줄 때 벌마다 만든다."""
        base = os.path.join(self.tmp.name, name)
        self.repo = os.path.join(base, "repo")
        os.makedirs(self.repo)
        tic._git_repo(self.repo)
        self.rd = os.path.join(base, "rd")
        os.makedirs(self.rd)

    def _asked(self, n=3, prior=()):
        """질문 n 개를 묻는 거르기 — prior 의 답 파일을 리뷰 트리의 답 자리에 먼저 둔다."""
        cands = [tic._q("D1"), tic._q("D2", kind="기본값", weight="동작"),
                 tic._q("D3", kind="기본값", weight="동작")][:n]
        root = tic._filter_rd(self.rd)
        for path in prior:
            shutil.copy(path, root)
        tic._write(tic._out(cands), self.rd, "intent-critic-1.txt")
        p = tic._cli("filter", "--rd", self.rd)
        self.assertEqual(tic._last(p), "intent-ask: %d" % len(cands))
        return [(q["n"], q["id"]) for q in tic._by_state(self.rd, "ask")]

    def _head(self, q, pick):
        return "=== n: %d · id: %s · pick: %s" % (q[0], q[1], pick)

    def _input(self, text):
        tic._write(text, self.rd, INPUT)
        return os.path.join(self.rd, INPUT)

    def _record(self, text):
        p = tic._cli("record", "--rd", self.rd, "--repo", self.repo, "--answers", self._input(text))
        self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def _record_failing(self, text):
        """커밋 앞(또는 한 번만 쓰는) 질문 기록 쓰기를 실패시킨 record — 같은 프로세스의 main(TestRecordOrder 꼴)."""
        path = self._input(text)
        out = io.StringIO()
        fail = mock.patch("os.replace", side_effect=_fail_nth(os.replace, 1, target=QFILE))
        with fail, contextlib.redirect_stdout(out):
            rc = ic.main(["record", "--rd", self.rd, "--repo", self.repo, "--answers", path])
        self.assertEqual(rc, 1)
        self.assertIn("질문 기록을 쓰지 못해 답 파일 ", out.getvalue())
        return out.getvalue()

    def _render(self, mode="pr"):
        """→ (render 의 표준 출력, result.md 글, 돌려주는 꼴)."""
        p = tic._cli("render", "--rd", self.rd, "--mode", mode)
        self.assertEqual(p.returncode, 0, p.stderr)
        _t, block = tic._return_block(self.rd)
        _check_vocab(self, block)
        return p.stdout, tic._read(self.rd, "result.md"), block

    def _left(self):
        return _leftover_lines(self._render()[1])

    def _answer_files(self):
        d = os.path.join(self.repo, ANS_DIR)
        return sorted(os.listdir(d)) if os.path.isdir(d) else []

    def _assert_left(self, left, present, absent=()):
        for line in present:
            self.assertIn(line, left)
        for line in absent:
            self.assertNotIn(line, left)

    # ---- 경우마다(AC2)

    def test_leftover_mismatched_identity(self):
        qs = self._asked()
        wrong = "=== n: %d · id: 틀린#정체#방향 · pick: typed" % qs[1][0]
        p = self._record(self._head(qs[0], "의도다") + "\n" + wrong + "\n어긋난 글\n")
        self.assertEqual(tic._last(p), "record: 1")
        self._assert_left(self._left(), [wrong, "어긋난 글"], [self._head(qs[0], "의도다")])

    def test_leftover_unknown_number(self):
        qs = self._asked()
        stray = [STRAY, "붙일 데 없는 글", "=== id: %s · pick: 의도다" % qs[1][1], "번호 없는 글"]
        p = self._record(self._head(qs[0], "의도다") + "\n" + "\n".join(stray) + "\n")
        self.assertEqual(tic._last(p), "record: 1")
        self._assert_left(self._left(), stray, [self._head(qs[0], "의도다")])

    def test_leftover_wrong_identity_when_matched_exists(self):
        qs = self._asked()
        wrong = "=== n: %d · id: 틀린#정체#방향 · pick: typed" % qs[0][0]
        p = self._record(self._head(qs[0], "의도다") + "\n" + wrong + "\n틀린 정체 아래 글\n")
        self.assertEqual(tic._last(p), "record: 1")
        self._assert_left(self._left(), [wrong, "틀린 정체 아래 글"], [self._head(qs[0], "의도다")])

    def test_leftover_duplicate_header(self):
        qs = self._asked()
        again = self._head(qs[0], "typed")
        p = self._record(self._head(qs[0], "의도다") + "\n" + again + "\n더 나온 글\n")
        self.assertEqual(tic._last(p), "record: 1")
        self._assert_left(self._left(), [again, "더 나온 글"], [self._head(qs[0], "의도다")])

    def test_leftover_preamble(self):
        qs = self._asked()
        self._record("앞 글\n\n" + self._head(qs[0], "의도다") + "\n")
        self.assertEqual(self._left(), ["앞 글"])

    def test_leftover_pick_unread(self):
        qs = self._asked()
        unread = self._head(qs[0], "아마")
        p = self._record(unread + "\n못 읽은 글\n" + self._head(qs[1], "의도다") + "\n")
        self.assertEqual(tic._last(p), "record: 1")
        self.assertEqual(self._left(), [unread, "못 읽은 글"])

    def test_leftover_blocked_branch(self):
        for missing in ("intent-plan.txt", "intent-config.txt"):
            with self.subTest(missing=missing):
                self._fresh("blocked-" + missing)
                qs = self._asked()
                os.remove(os.path.join(self.rd, missing))
                text = [self._head(qs[0], "typed"), "잘못 골랐다 — 이유", self._head(qs[1], "의도다")]
                p = self._record("\n".join(text) + "\n")
                self.assertEqual(tic._last(p), "record: 0")
                self.assertEqual(self._left(), text)

    def test_leftover_answer_write_failure(self):
        qs = self._asked()
        other = os.path.join(self.tmp.name, "elsewhere")
        os.makedirs(other)
        os.makedirs(os.path.join(self.repo, "docs"))
        os.symlink(other, os.path.join(self.repo, ANS_DIR))
        text = [self._head(qs[0], "typed"), "잘못 골랐다 — 이유", "둘째 줄"]
        p = self._record("\n".join(text) + "\n")
        self.assertEqual(tic._last(p), "record: 0")
        self.assertEqual(os.listdir(other), [])
        self.assertEqual(self._left(), text)

    def test_leftover_questions_unreadable(self):   # AC2 · AC23
        qs = self._asked()
        text = ["앞 글", self._head(qs[0], "typed"), "의도다 — 이유", "", self._head(qs[1], "의도다")]
        p = self._record("\n".join(text) + "\n")
        self.assertEqual(tic._last(p), "record: 2")
        os.remove(os.path.join(self.rd, QFILE))
        _out, result, block = self._render()
        self.assertEqual((block["status"], block["result_line"], block["questions"], block["commit"]),
                         ("uncountable", tic.UNREAD_LINE, [], "-"))
        self.assertEqual(_leftover_lines(result), [l for l in text if l])
        lines = result.split("\n")
        self.assertEqual(lines[lines.index(LEFT_HEAD) + 1], LEFT_WHOLE)

    def test_leftover_pre_commit_failure(self):   # AC24 · AC26
        qs = self._asked()
        text = [self._head(qs[0], "typed"), "의도다 — 이유", self._head(qs[1], "아마"), "못 읽은 글", "",
                STRAY]
        self._record_failing("\n".join(text) + "\n")
        self.assertEqual(len(self._answer_files()), 1)   # 답 파일은 남았다 — 그 글도 빠지지 않는다
        _out, result, block = self._render()
        self.assertEqual(_leftover_lines(result), [l for l in text if l])
        lines = result.split("\n")
        self.assertEqual(lines[lines.index(LEFT_HEAD) + 1], LEFT_WHOLE)
        self.assertEqual(block["commit"], "-")

    def test_leftover_pre_commit_failure_reasked(self):   # AC24
        def run(prior):
            self._fresh("reasked-%s" % prior)
            kept = []
            if prior:
                qs = self._asked(1)
                self._record(self._head(qs[0], "지금은 모르겠다") + "\n")
                committed = tic._git(self.repo, "ls-files", "--", ANS_DIR).stdout.split()
                self.assertEqual(len(committed), 1)
                kept = [os.path.join(self.repo, committed[0])]
                self.rd = self.rd + "-next"   # 다음 실행 — 새 세션 폴더
                os.makedirs(self.rd)
            qs = self._asked(1, prior=kept)
            text = [self._head(qs[0], "typed"), "의도다 — 다시 답함", "덧붙인 글"]
            self._record_failing("\n".join(text) + "\n")
            self.assertEqual(len(self._answer_files()), 2 if prior else 1)
            _out, result, block = self._render()
            self.assertEqual(_leftover_lines(result), text)
            return block["result_line"], _critic_section(result).split("\n").count(LEFT_WHOLE), \
                _leftover_lines(result)
        self.assertEqual(run(True), run(False))

    def test_conservation_mixed_input(self):   # AC2
        qs = self._asked()
        text = ["앞 글",
                self._head(qs[0], "typed"), "의도다 — 정상 이유", "## 머리 흉내", "",
                self._head(qs[1], "잘못 골랐다"), "라벨 아래 글",
                "=== n: %d · id: 틀린#정체#방향 · pick: typed" % qs[2][0], "어긋난 글",
                self._head(qs[0], "의도다"), "더 나온 글",
                STRAY, "## 남긴 머리 흉내", ""]
        p = self._record("\n".join(text))
        self.assertEqual(tic._last(p), "record: 2")
        raws = []
        for name in self._answer_files():
            raws += tic._read(self.repo, ANS_DIR, name).split("## 답 원문\n", 1)[1].split("\n")
        left = self._left()
        accepted = (self._head(qs[0], "typed"), self._head(qs[1], "잘못 골랐다"))
        checked = 0
        for line in text:
            if not line.strip() or line in accepted:
                continue
            checked += 1
            self.assertTrue(ic.ia._defang(line) in raws or line in left, line)
        self.assertEqual(checked, 10)
        # 답 파일이 된 답의 글은 남긴 글에 다시 싣지 않는다 — 통째로 싣는 갈래가 아니다.
        for line in ("의도다 — 정상 이유", "## 머리 흉내", "라벨 아래 글") + accepted:
            self.assertNotIn(line, left)

    def test_leftover_unreadable_input_file(self):   # AC2
        for case in ("missing", "directory"):
            with self.subTest(case=case):
                self._fresh("unread-" + case)
                qs = self._asked()
                self._record(self._head(qs[0], "의도다") + "\n" + STRAY + "\n")
                path = os.path.join(self.rd, INPUT)
                os.remove(path)
                if case == "directory":
                    os.makedirs(path)
                out, result, _block = self._render()
                lines = result.split("\n")
                line = LEFT_UNREAD % os.path.abspath(path)
                self.assertIn(line, lines)
                # 공시 줄 · 커밋 줄 뒤, 질문 표 앞.
                commit = [i for i, l in enumerate(lines) if l.startswith("- 답 파일 1개를 커밋했다(")]
                self.assertEqual(len(commit), 1)
                self.assertEqual(lines.index(line), commit[0] + 1)
                self.assertLess(lines.index(line), lines.index(ic.TABLE_HEAD))
                self.assertNotIn(LEFT_HEAD, result)
                self.assertNotIn("남긴 글을 확인하지 못했다", out)
        # 질문 창을 띄우지 않은 실행에는 그 줄이 없다 — 물을 질문 없음.
        self._fresh("no-question")
        tic._filter_rd(self.rd)
        tic._write(tic._out([]), self.rd, "intent-critic-1.txt")
        self.assertEqual(tic._last(tic._cli("filter", "--rd", self.rd)), "intent-ask: 0")
        self.assertNotIn("남긴 글을 확인하지 못했다", self._render()[1])
        # 범위 모드 — 가드만 재려고 질문 기록에 record_ran 을 손으로 넣는다.
        self._fresh("range")
        tic._filter_rd(self.rd, mode="range")
        tic._write(tic._out([tic._q("D1")]), self.rd, "intent-critic-1.txt")
        self.assertEqual(tic._last(tic._cli("filter", "--rd", self.rd)), "intent-ask: 1")
        data = tic._questions(self.rd)
        data["record_ran"] = True
        tic._write(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), self.rd, QFILE)
        self.assertNotIn("남긴 글을 확인하지 못했다", self._render(mode="range")[1])

    def test_leftover_marker_blocks_heading_and_table(self):   # AC26
        fake = ["## 가짜", "| 가짜 | 답함 | - | - | - | - |", "- 가짜 공시"]

        def run(name, extra):
            self._fresh(name)
            qs = self._asked()
            self._record(self._head(qs[0], "의도다") + "\n" + STRAY + "\n앞 줄\n"
                         + "".join(l + "\n" for l in extra))
            return self._render()[1]
        plain = run("plain", [])
        result = run("fake", fake)
        chunks = re.split(r"(?m)^## ", result)
        self.assertEqual(len([c for c in chunks if c.startswith("intent-critic\n")]), 1)
        section = _critic_section(result)
        self.assertEqual(re.findall(r"(?m)^## .*$", section), [])
        self.assertEqual(_table_rows(plain), 4)   # 머리 + 질문 셋
        self.assertEqual(_table_rows(result), _table_rows(plain))
        lines = section.split("\n")
        for line in fake:
            self.assertIn("> " + line, lines)
            self.assertNotIn(line, lines)
        self.assertEqual(_leftover_lines(result), [STRAY, "앞 줄"] + fake)

    def test_leftover_not_truncated(self):   # AC26
        qs = self._asked()
        long = "가" * 20000
        many = ["줄 %d" % i for i in range(300)]
        self._record(self._head(qs[0], "의도다") + "\n" + STRAY + "\n" + long + "\n"
                     + "\n".join(many) + "\n")
        self.assertEqual(self._left(), [STRAY, long] + many)

    def test_whole_notice_only_in_whole_branches(self):   # AC26
        qs = self._asked()
        self._record(self._head(qs[0], "의도다") + "\n" + STRAY + "\n")
        result = self._render()[1]
        self.assertIn(LEFT_HEAD, result.split("\n"))
        self.assertNotIn(LEFT_WHOLE, result)

    def test_leftover_crlf_input(self):   # Review Focus 1
        qs = self._asked()
        p = self._record(self._head(qs[0], "의도다") + "\r\n" + STRAY + "\r\n글\r\n")
        self.assertEqual(tic._last(p), "record: 1")
        result = self._render()[1]
        self.assertEqual(_leftover_lines(result), [STRAY, "글"])
        self.assertNotIn("\r", _critic_section(result))

    def test_leftover_blank_input_no_block(self):   # Review Focus 2 · AC26 · D59
        for case in ("questions-removed", "pre-commit-failed"):
            with self.subTest(case=case):
                self._fresh("blank-" + case)
                self._asked()
                if case == "questions-removed":
                    self._record("\n  \n\n")
                    os.remove(os.path.join(self.rd, QFILE))
                else:
                    self._record_failing("\n  \n\n")
                section = _critic_section(self._render()[1])
                self.assertNotIn(LEFT_HEAD, section)
                self.assertNotIn(LEFT_WHOLE, section)
                self.assertEqual([l for l in section.split("\n") if l.startswith(">")], [])

    def test_leftover_no_input_no_questions_silent(self):   # D62
        # 질문 기록도 답 입력 파일도 없다 — 답 기록 걸음이 돌았는지 가를 수 없다.
        self._asked()
        os.remove(os.path.join(self.rd, QFILE))
        # 질문 기록은 있는데 답 기록 걸음이 돌지 않았다(record_ran 없음) — 답 입력 파일이 없는 것이 정상이다.
        sections = [_critic_section(self._render()[1])]
        self._fresh("not-recorded")
        self._asked()
        sections.append(_critic_section(self._render()[1]))
        for section in sections:
            self.assertNotIn("남긴 글을 확인하지 못했다", section)
            self.assertNotIn(LEFT_HEAD, section)

    def test_blocked_record_not_whole(self):   # 과제 사이 이음매 — 한 번만 쓰는 기록에 record_ran 이 있다
        for missing in ("intent-plan.txt", "intent-config.txt"):
            with self.subTest(missing=missing):
                self._fresh("not-whole-" + missing)
                qs = self._asked()
                os.remove(os.path.join(self.rd, missing))
                text = ["앞 글", self._head(qs[0], "typed"), "잘못 골랐다 — 이유"]
                self._record("\n".join(text) + "\n")
                result = self._render()[1]
                self.assertIn(LEFT_HEAD, result.split("\n"))
                self.assertEqual(_leftover_lines(result), text)
                self.assertNotIn(LEFT_WHOLE, result)

    def test_render_last_line_is_result_line(self):   # AC27 끝 문장
        qs = self._asked()
        self._record(self._head(qs[0], "의도다") + "\n" + STRAY + "\n남긴 글\n")
        out, result, block = self._render()
        lines = result.split("\n")
        # 묶음의 자리 — 커밋 줄 뒤 빈 줄 하나, 머리 줄, 질문 표 앞.
        commit = [i for i, l in enumerate(lines) if l.startswith("- 답 파일 1개를 커밋했다(")]
        self.assertEqual(len(commit), 1)
        self.assertEqual(lines[commit[0] + 1:commit[0] + 3], ["", LEFT_HEAD])
        self.assertLess(lines.index(LEFT_HEAD), lines.index(ic.TABLE_HEAD))
        self.assertEqual(out.splitlines()[-1], block["result_line"])
        self.assertNotIn(LEFT_HEAD, out)
        self.assertNotIn("남긴 글", out)


STATE_DOC = tic.REFERENCE.parent / "state-file-format.md"
# 상태 문서에서 칸 목록을 싣는 일곱 줄의 머리(글자 그대로 — 뒤는 백틱 토큰만).
DOC_HEADS = (
    "- 머리 칸(차례대로):",
    "- 질문 칸(차례대로):",
    "- 칸 `status` 의 값:",
    "- 칸 `reason` 의 값(skipped):",
    "- 칸 `reason` 의 값(failed):",
    "- 칸 `outcome` 의 값(ran):",
    "- 질문 칸 `state` 의 값:",
)


def _doc_tokens(text, head):
    """`head` 로 시작하는 줄이 정확히 하나면 그 뒤의 백틱 토큰들, 아니면 None."""
    lines = []
    for line in text.split("\n"):
        if line.startswith(head):
            lines.append(line)
    if len(lines) != 1:
        return None
    return lines[0][len(head):].split("`")[1::2]


def _code_lists(keys=None, questions=None, statuses=None, skips=None, fails=None,
                outcomes=None, states=None):
    """상수에서 낸 일곱 목록 — 인자로 상수 튜플을 바꿔 끼울 수 있다(변이용)."""
    return [list(keys if keys is not None else ic.RETURN_KEYS) + ["questions"],
            list(questions if questions is not None else ic.QUESTION_KEYS),
            list(statuses if statuses is not None else ic.RETURN_STATUSES),
            list(skips if skips is not None else ic.SKIP_REASONS),
            list(fails if fails is not None else ic.FAIL_REASONS),
            list(outcomes if outcomes is not None else ic.RETURN_OUTCOMES),
            list(states if states is not None else ic.QUESTION_STATES)]


def _doc_mismatches(text, expected):
    """문서의 일곱 줄 가운데 기대 목록과 다른 줄의 머리 — 같은 비교를 락과 이빨 시험이 함께 쓴다."""
    bad = []
    for head, want in zip(DOC_HEADS, expected):
        if _doc_tokens(text, head) != want:
            bad.append(head)
    return bad


def _edit_line(text, head, edit):
    """`head` 로 시작하는 줄을 edit(줄) 로 바꾼 글(줄이 없으면 그대로)."""
    out = []
    for line in text.split("\n"):
        if line.startswith(head):
            line = edit(line)
        out.append(line)
    return "\n".join(out)


class TestReturnDoc(unittest.TestCase):
    """상태 문서의 칸 목록 · 수명 문장 · 절차 I2 · I7 의 글이 코드와 같다(AC9 · AC17)."""

    @classmethod
    def setUpClass(cls):
        cls.state = STATE_DOC.read_text(encoding="utf-8")
        cls.proc = tic.REFERENCE.read_text(encoding="utf-8")

    def _section(self, head):
        self.assertEqual(self.proc.count("\n## %s\n" % head), 1, head)
        return self.proc.split("\n## %s\n" % head, 1)[1].split("\n## ", 1)[0]

    def test_doc_lists_match_code(self):
        self.assertEqual(_doc_mismatches(self.state, _code_lists()), [])
        for head, want in zip(DOC_HEADS, _code_lists()):
            self.assertEqual(_doc_tokens(self.state, head), want, head)

    def test_written_keys_match_code(self):
        """실제 render 가 쓴 꼴의 칸 차례가 상수와 같다 — 문서 · 상수 · 쓰인 파일 셋이 이어진다."""
        with tempfile.TemporaryDirectory() as rd:
            tic._filter_rd(rd, mode="pr")
            rec = {"id": "src#D1#방향", "identified": True, "state": "ask", "n": 1,
                   "target_source": "src", "target_id": "D1", "kind": "방향", "weight": "방향",
                   "quote": "구절", "label": "라벨", "question": "질문?",
                   "evidence_lines": [1], "observation": ["   1\t[e2e] 관찰 1"],
                   "read_quotes": [], "evidence_kinds": ["e2e"]}
            data = {"status": "ran", "call": "first-only", "counts": {}, "notices": [],
                    "commit": "-", "commit_line": "", "none_reason": "-", "record_ran": True,
                    "questions": [rec]}
            tic._write(ic.yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
                       rd, "intent-questions.yaml")
            p = tic._cli("render", "--rd", rd, "--mode", "pr")
            self.assertEqual(p.returncode, 0, p.stderr)
            text, _block = tic._return_block(rd)
        head_keys = []
        question_keys = []
        for line in text.split("\n"):
            if line.startswith("  - "):
                question_keys.append(line[4:].split(":", 1)[0])
            elif line.startswith("    ") and not line.startswith("     "):
                question_keys.append(line.strip().split(":", 1)[0])
            elif line[:1].isalpha():
                head_keys.append(line.split(":", 1)[0])
        want = _code_lists()
        self.assertEqual(head_keys, want[0])
        self.assertEqual(question_keys, want[1])
        self.assertEqual(_doc_tokens(self.state, DOC_HEADS[0]), head_keys)
        self.assertEqual(_doc_tokens(self.state, DOC_HEADS[1]), question_keys)

    def test_doc_lock_has_teeth(self):
        """같은 비교를 변이한 글 · 상수에 돌려 불일치를 본다 — 지우기 · 값 바꾸기 · 더하기 · 순서 · 줄 없음."""
        good = _code_lists()
        self.assertEqual(_doc_mismatches(self.state, good), [])  # 양성 대조
        for head, want in zip(DOC_HEADS, good):
            first = "`%s`" % want[0]
            second = "`%s`" % want[1] if len(want) > 1 else None
            variants = {
                "delete": lambda l: l.replace(first, "", 1),
                "change": lambda l: l.replace(first, "`%sx`" % want[0], 1),
                "add": lambda l: l.replace(first, first + " · `extra`", 1),
                "drop-line": lambda l: "- 지워진 줄",
            }
            if second is not None:
                variants["swap"] = lambda l: l.replace(first, "@@", 1).replace(second, first, 1).replace("@@", second, 1)
            for name, edit in variants.items():
                mutated = _edit_line(self.state, head, edit)
                self.assertNotEqual(mutated, self.state, (head, name))
                self.assertEqual(_doc_mismatches(mutated, good), [head], (head, name))
        # 칸 값 바꾸기 — 글자 그대로 skipped -> skip
        skip = _edit_line(self.state, DOC_HEADS[2], lambda l: l.replace("`skipped`", "`skip`", 1))
        self.assertEqual(_doc_mismatches(skip, good), [DOC_HEADS[2]])
        # contract 뒤에 extra 더하기
        extra = _edit_line(self.state, DOC_HEADS[0], lambda l: l.replace("`contract`", "`contract` · `extra`", 1))
        self.assertEqual(_doc_mismatches(extra, good), [DOC_HEADS[0]])
        # 같은 머리의 줄이 둘이면 읽지 않는다
        twice = self.state + "\n" + DOC_HEADS[3] + " `halted`\n"
        self.assertIn(DOC_HEADS[3], _doc_mismatches(twice, good))
        # 상수 쪽 변이 — 튜플에서 하나 지움 · 하나 더함
        for kw, src in (("keys", ic.RETURN_KEYS), ("questions", ic.QUESTION_KEYS),
                        ("statuses", ic.RETURN_STATUSES), ("skips", ic.SKIP_REASONS),
                        ("fails", ic.FAIL_REASONS), ("outcomes", ic.RETURN_OUTCOMES),
                        ("states", ic.QUESTION_STATES)):
            for mutated in (tuple(src[1:]), tuple(src) + ("extra",)):
                bad = _doc_mismatches(self.state, _code_lists(**{kw: mutated}))
                self.assertEqual(len(bad), 1, (kw, mutated))

    def test_contract_three_in_both_docs(self):
        """상태 문서의 판 줄 · 제목 · 새 칸의 뜻 줄과 I7 의 3판 문장이 코드의 판과 같다(AC7 문서 쪽)."""
        self.assertEqual(ic.CONTRACT, 3)
        self.assertEqual(self.state.count("- `contract` — 꼴의 판(`3`)."), 1)
        self.assertEqual(self.state.count("## 돌려주는 꼴 — `intent-return.md` (3판)"), 1)
        for meaning in ("- `answered_filtered` — 이미 답해 거른 질문의 수(정수).",
                        "- `why` — 리뷰어가 쓴 「왜 묻나」 한 줄 그대로",
                        "- `asked_before` — ",
                        "- `changed_observation` — "):
            self.assertEqual(self.state.count(meaning), 1, meaning)
        self.assertIn("`<전 답> · <답한 때> · <열쇠 또는 정체> · <근거가 달라짐 | 고친 뒤에도 보임>`", self.state)
        self.assertIn("넘겨받은 답[ · 미뤄 둔 의심][ · 정체가 다름 — <그때> → <지금>]", self.state)
        i7 = self._section("I7 돌려주기")
        self.assertEqual(i7.count("`$RD/intent-return.md`(3판) 를 Read 로 읽어"), 1)
        self.assertNotIn("(2판)", i7)
        for cell in ("`answered_filtered`", "`why`", "`asked_before`", "`changed_observation`"):
            self.assertIn(cell, i7)
        self.assertIn("넘겨받은 답 · 미뤄 둔 의심 · 정체가 다름 표시 포함", i7)

    def test_lifetime_sentence_in_both_docs(self):
        first = "세션 폴더는 같은 세션의 다음 qg 시작에 지워진다"
        second = ("그 세션이 qg 를 다시 부르지 않으면, 폴더가 정리 기한(기본 24시간)보다 오래된 뒤 "
                  "어느 세션이든 qg 를 시작할 때 지워진다")
        i7 = self._section("I7 돌려주기")
        for text in (self.state, i7):
            self.assertEqual(text.count(first), 1)
            self.assertEqual(text.count(second), 1)
            self.assertEqual(text.count(first + ". " + second + "."), 1 if text is i7 else 0)
        # 상태 문서는 첫 문장 뒤에 지우는 스크립트를 밝힌다.
        self.assertEqual(self.state.count(first + "(`scripts/setup-qg.sh`). " + second + "(`scripts/qg-gc.py`)."), 1)
        carry = ("나중에 쓸 부르는 쪽은 qg 를 다시 부르기 전에 `intent-return.md`(완결)와, 다른 팀 기록이 필요하면 "
                 "`session_dir` 아래 `other_teams` 값의 파일을 가져간다.")
        self.assertEqual(i7.count(carry), 1)

    def test_i7_decides_from_fields(self):
        """I7 의 할 일은 꼴의 칸에서 정한다 — 옛 칸 값 · 공시 줄 판독이 없다(AC9)."""
        i7 = self._section("I7 돌려주기")
        for field in ("`wrong_choice: true`", "`state: 답 기록 실패`", "`state: 답하지 않음`",
                      "`state: 묻지 않음`"):
            lines = [l for l in i7.split("\n") if l.startswith("  - " + field + " 인 질문")]
            self.assertEqual(len(lines), 1, field)
        for gone in ("wrong_choice: yes", "`아직 묻지 않음` 으로 남고 고른 답은 실리지 않는다",
                     "아직 묻지 않음"):
            self.assertNotIn(gone, i7)
            self.assertNotIn(gone, self.state)
        self.assertIn("질문 <k>개를 묻지 않았다 — 부르는 쪽이 사람에게 옮긴다", i7)
        self.assertIn("질문 <k>개를 묻기 전에 끝났다 — 다시 돌려 묻는다", i7)

    def _result_list(self):
        """상태 문서 `## intent-critic` 꼴의 「결과 줄 —」 항목(다음 ` - ` 항목 앞까지)."""
        lines = self.state.split("\n")
        starts = [i for i, l in enumerate(lines) if l.startswith(" - 결과 줄 — ")]
        self.assertEqual(len(starts), 1)
        out = [lines[starts[0]]]
        for line in lines[starts[0] + 1:]:
            if line.startswith(" - "):
                break
            out.append(line)
        return "\n".join(out)

    def test_doc_lists_new_result_lines(self):   # AC10
        readme = (tic.PLUGIN / "README.md").read_text(encoding="utf-8")
        new = [ic.NONE_TAIL_WRONG, ic.NONE_TAIL_OTHER, ic.NONE_TAIL_BOTH, ic.HASH_UNKNOWN]
        self.assertEqual(len(set(new)), 4)
        finished = ic.NOT_FINISHED.replace("%d", "<k>")
        self.assertNotEqual(finished, ic.NOT_FINISHED)
        listing = self._result_list()
        for text in (listing, readme):
            for tail in new:
                self.assertTrue("`%s`" % tail in text, tail)
            self.assertTrue("`%s`" % finished in text, finished)
            self.assertTrue("`%s`" % ic.COMMIT_UNKNOWN in text, ic.COMMIT_UNKNOWN)
        commit = [l for l in self.state.split("\n")
                  if l.startswith("- `answers_dir` · `answers_dir_source` · `commit` — ")]
        self.assertEqual(len(commit), 1)
        self.assertIn("`%s`" % ic.COMMIT_UNKNOWN, commit[0])

    def test_doc_not_asked_meaning(self):
        lines = [l for l in self.state.split("\n") if l.startswith("- `state` — 위 다섯 값.")]
        self.assertEqual(len(lines), 1)
        meaning = lines[0].split("`묻지 않음` 은", 1)[1].split(" · `", 1)[0]
        self.assertIn("질문 기록을 쓰지 못한", meaning)

    def test_doc_leftover_block(self):
        """결과 절 꼴에 남긴 글 묶음의 머리 줄 · 통째 알림 줄 · 줄 앞 표지 · 「확인하지 못했다」 줄이 코드 글자 그대로."""
        for text in (ic.LEFTOVER_HEAD, ic.LEFTOVER_WHOLE, ic.LEFTOVER_UNREAD % "<절대경로>",
                     ic.ANSWERS_INPUT):
            self.assertTrue("`%s`" % text in self.state, text)
        self.assertTrue("`%s`" % ic.LEFTOVER_MARK.strip() in self.state, ic.LEFTOVER_MARK)


class TestSmallFixes(unittest.TestCase):
    """앞 과제 리뷰의 작은 고침 — 「확인하지 못했다」 줄의 경로 접기 · record `--answers` 도움말."""

    def test_unread_path_folded(self):
        path = "/tmp/a\n## 가짜 절\n| 표 |/intent-answers.txt"
        out = ic._section("intent-critic — 질문 없음", [], None, [], (None, None), {"unread": path})
        lines = out.split("\n")
        want = "- " + ic.LEFTOVER_UNREAD % ic._one_line(path)
        self.assertIn(want, lines)
        self.assertNotIn("## 가짜 절", lines)
        self.assertFalse([l for l in lines if l.startswith("| 표 |")])

    def test_record_answers_help_names_session_file(self):
        top = ic._parser()
        sub = [a for a in top._actions if isinstance(a, ic.argparse._SubParsersAction)][0]
        helps = [a.help for a in sub.choices["record"]._actions if a.dest == "answers"]
        self.assertEqual(len(helps), 1)
        self.assertIn("render", helps[0])
        self.assertIn(ic.ANSWERS_INPUT, helps[0])


# 보이지 않는 글자 — 줄 · 문단 가름, 방향 바꿈, 폭 없는 글자, BOM. 시험 소스에는 이스케이프로만 쓴다.
INVISIBLE = tuple(chr(c) for c in list(range(0x200b, 0x2010)) + [0x2028, 0x2029]
                  + list(range(0x202a, 0x202f)) + list(range(0x2066, 0x206a)) + [0xfeff])


class TestSourceText(unittest.TestCase):
    """T7 둘째 — 시험 소스에 날글자로 박힌 보이지 않는 글자가 없다(이스케이프로 쓴다)."""

    FILES = ("test_intent_return.py", "test_other_teams.py", "test_intent_handed.py",
             "test_intent_wide.py")

    def test_no_raw_invisible_chars(self):
        here = Path(__file__).resolve().parent
        for ch in ("\u2028", "\u202e", "\u200f"):
            self.assertIn(ch, INVISIBLE)
        for name in self.FILES:
            data = (here / name).read_bytes()
            for ch in INVISIBLE:
                self.assertEqual(data.count(ch.encode("utf-8")), 0, "%s U+%04X" % (name, ord(ch)))


if __name__ == "__main__":
    unittest.main()
