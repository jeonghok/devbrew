"""spec-review · reviewing-brief · artifact-critique 의 codex 펜스를 뽑아 진짜 `codex_review.py` 로 돌린다. 가짜는 `codex` 와 `hc` 둘이다.

지키는 것: 앞 라운드의 답이 이번 라운드의 것으로 나오지 않는다 · 세션이 일하는 폴더의 비밀 파일도 막힌다 · 건너뛴 라운드와 꺼진 라운드에는 아무것도 뜨지 않는다 ·
복사본은 문서가 사는 작업 폴더에서 뜨고 거기서 지워진다 · 다른 세션이 리뷰 중인 문서에서는 띄우지도 답을 받지도 않고, 다른 세션이 띄운 창은 닫지 않는다 ·
원장을 치울 때도, 문서의 폴더가 지워졌을 때도 열린 창이 남지 않는다 · 첫 글이 가리키는 문서는 codex 가 읽을 수 있는 자리에 있고, 그런 자리가 없으면 띄우지 않는다.
"""
# guards: plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/context-build/references/finishing-close.md plugins/spec-distill/scripts/codex_close.sh plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/scripts/artifact_round.sh
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

import yaml

spec = importlib.util.spec_from_file_location("codex_review_tests", str(Path(__file__).resolve().parent / "test_codex_review.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
doc_of = base.doc_of
PLUGIN = base.REPO / "plugins/spec-distill"
SPEC, BRIEF = (PLUGIN / "skills" / name / "SKILL.md" for name in ("spec-review", "reviewing-brief"))
FINISHING = PLUGIN / "skills/context-build/references/finishing-close.md"
QG = base.REPO / "plugins/quality-gates"
SESSION = "sess-doc-1"


def age(folder):
    """정리가 치울 만큼 오래된 것으로 만든다."""
    for path in (folder, *folder.rglob("*")):
        os.utime(path, (1, 1))


class Fences(base.StartBase):
    def setUp(self):
        super().setUp()
        self.addCleanup(self.drop_tmp)
        os.environ["PYTHONPATH"] = str(Path(yaml.__file__).parents[1])   # HOME 이 바뀌어 사용자 자리의 yaml 을 못 찾는다

    def run_fence(self, shell, body, cwd, env):
        """펜스 하나를 돌려 판결 줄의 낱말들을 낸다."""
        r = subprocess.run([*shell[:-1], shell[-1] + body], cwd=str(cwd), env={**os.environ, **env}, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.err = r.stderr.decode()
        verdicts = [line.split()[1:] for line in r.stdout.decode().splitlines() if line.startswith("codex-review: ")]
        return verdicts[-1] if verdicts else []

    def states(self):
        return sorted((json.loads(p.read_text(encoding="utf-8")) for p in self.run_dir.glob("run-*.json")), key=lambda s: s["started_at"])

    def drop_tmp(self):   # 따로 띄운 프로세스라 진짜 /tmp 를 쓴다
        for state in self.states():
            shutil.rmtree(state["tmp"], ignore_errors=True)

    def other_repo(self, *names):
        """`self.repo` 와 상관없는 레포. `names` 는 거기에 커밋할 파일이다."""
        other = self.top / "변수가 가리키는 레포"
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]
        subprocess.run(git + ["init", "-q", str(other)], check=True)
        for name in names:
            self.put(other / name, "# 다른 레포의 글\n")
        subprocess.run(git + ["-C", str(other), "add", "-A"], check=True)
        subprocess.run(git + ["-C", str(other), "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        return other

    def begin_turn(self, turn="t"):
        """마지막 실행의 세션 기록에 턴의 시작을 적는다."""
        self.record_event({"type": "task_started", "turn_id": turn, "started_at": int(time.time())})

    def finish_turn(self, answer, turn="t"):
        """마지막 실행의 세션 기록에 답 하나를 적는다."""
        self.begin_turn(turn)
        self.record_event({"type": "task_complete", "turn_id": turn, "last_agent_message": answer})

    def record_event(self, event):
        record = Path(self.states()[-1]["record"])
        text = record.read_text(encoding="utf-8")
        record.write_text(text[:text.rindex("\n") + 1] + json.dumps(
            {"timestamp": "2026-12-24T00:00:00.000Z", "type": "event_msg", "payload": event}) + "\n", encoding="utf-8")


class Rounds(Fences):
    skill, var = SPEC, "spec_path"

    def setUp(self):
        super().setUp()
        self.use(self.put(self.repo / "docs/설계 it's.md", "# 제목\n\n## 절\n글\n"))

    def use(self, doc):
        self.doc = doc
        state = self.tool("docreview_state.py", "state-dir-for", "--root", str(self.repo / ".claude/spec-distill"), "--doc", str(doc))
        self.state_dir = Path(state.strip())
        self.run_dir, self.out = self.state_dir / "codex", self.state_dir / "docreview-codex.yaml"
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.put(self.state_dir / "brief-bundle.md", "번들\n")
        self.tool("docreview_state.py", "init", "--state-dir", str(self.state_dir), "--doc", str(doc),
                  "--profile", str(PLUGIN / "references/docreview-profiles/design-doc.md"))
        self.marker("acquire")
        self.next_round()

    def marker(self, act, session=SESSION):
        self.tool("ledger_marker.py", act, "--dir", str(self.state_dir), "--session", session)

    def tool(self, name, *argv):
        return subprocess.run([sys.executable, str(PLUGIN / "scripts" / name), *argv], check=True, stdout=subprocess.PIPE).stdout.decode()

    def next_round(self):
        self.tool("docreview_state.py", "begin-round", "--state-dir", str(self.state_dir))

    def fence(self, name, *subs, path=None, cwd=None, shell=("/bin/bash", "-c", "set -euo pipefail\n"), **env):
        """표지 사이의 bash 펜스 하나를 셸 옵션이 가장 엄한 채로 돌려, 판결 줄의 낱말들을 낸다."""
        text = (path or self.skill).read_text(encoding="utf-8")
        body, = re.findall(r"<!-- %s:begin[^\n]*-->\n```bash\n(.*?)\n```\n<!-- %s:end -->" % (name, name), text, re.S)
        for old, new in subs:
            self.assertIn(old, body)
            body = body.replace(old, new)
        return self.run_fence(shell, body, cwd or self.top, {"CLAUDE_PLUGIN_ROOT": str(PLUGIN), "DEVBREW_SPEC_DISTILL_SESSION_ID": SESSION, self.var: str(self.doc), **env})

    def start_round(self, *subs, **env):
        return self.fence("codex-gate", ("<첫 글의 나머지>", "의도: 없음 $(id) '"), *subs, **env)

    def test_an_earlier_answer_is_not_taken_for_this_round(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.finish_turn("첫 라운드의 지적")
        self.assertEqual(self.fence("codex-wait")[0], "DONE", self.err)
        self.put(self.out, self.STALE)
        self.next_round()
        self.assertEqual(self.fence("codex-wait"), ["FAILED", "not_started"])   # 띄우기 전에 맥락을 잃은 자리
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.assertFalse(self.out.exists())
        self.finish_turn("둘째 라운드의 지적")
        verdict = self.fence("codex-wait")
        self.assertEqual(verdict, ["DONE", self.states()[-1]["raw"]], self.err)
        self.assertNotIn("첫 라운드의 지적", Path(verdict[1]).read_text(encoding="utf-8"))
        self.assertEqual([s["closed"] for s in self.states()], [True, False])

    def test_a_fence_cut_off_before_start_is_not_this_round(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.finish_turn("첫 라운드의 지적")
        self.next_round()
        begin = '( cd "$TOP" && python3 -I -X utf8 "$SD/scripts/codex_review.py" start'
        self.assertEqual(self.start_round((begin, "exit 0\n" + begin)), [])
        self.assertEqual(self.fence("codex-wait"), ["FAILED", "not_started"], self.err)

    def test_a_first_message_that_cannot_be_written_is_not_replaced_by_an_older_one(self):
        self.put(self.run_dir / "prompt.md", "앞 라운드의 글\n")
        broken = ('nofollow_write.py" run --out "$RD/prompt.md"', 'nofollow_write.py" run --out "$RD/없는 폴더/prompt.md"')
        self.assertEqual(self.start_round(broken), ["FAILED", "prompt_unreadable"], self.err)
        self.assertEqual(self.hc_calls("run"), [])

    def test_an_answer_after_the_recritic_is_told_by_the_next_start(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.finish_turn("첫 라운드의 지적")
        self.assertEqual(self.fence("codex-wait")[0], "DONE", self.err)
        self.finish_turn("재비판 뒤에 물은 답", turn="u")
        self.next_round()
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        raw = Path(self.states()[0]["raw"])
        self.assertIn("재비판 뒤에 물은 답", raw.read_text(encoding="utf-8"))
        self.assertIn(raw.name, self.err)

    def test_secrets_of_the_folder_the_session_works_in(self):
        session, tree = self.top / "다른 레포", self.top / "세션의 tree"
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C"]
        subprocess.run(["git", "init", "-q", str(session)], check=True)
        subprocess.run(git + [str(session), "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        subprocess.run(git + [str(session), "worktree", "add", "-q", "--detach", str(tree)], check=True)
        secrets = [self.put(place / ".env") for place in (self.repo, session, tree / "sub")]
        self.assertEqual(self.start_round(cwd=tree / "sub")[0], "STARTED", self.err)
        words = self.hc_calls("run")[-1]["argv"]
        denied = next(word for word in words if ".filesystem=" in word)
        self.assertEqual([str(path) in denied for path in secrets], [True] * 3)
        self.assertEqual(Path(self.states()[-1]["copy"]).parent, self.repo / ".claude/worktrees")

    def test_inherited_git_variables_do_not_change_the_document_or_open_its_secrets(self):
        other, secret = self.other_repo(self.doc.name), self.put(self.repo / ".env")   # 같은 이름의 다른 문서가 있다
        verdict = self.start_round(cwd=other, ROOT=str(self.repo / ".claude/spec-distill"), GIT_DIR=str(other / ".git"), GIT_WORK_TREE=str(other))
        self.assertEqual(verdict[0], "STARTED", self.err)
        self.assertIn(str(secret), next(word for word in self.hc_calls("run")[-1]["argv"] if ".filesystem=" in word))
        told = self.doc if self.skill == SPEC else self.state_dir / "brief-bundle.md"
        self.assertEqual((self.run_dir / "prompt.md").read_text(encoding="utf-8").splitlines()[0].partition(": ")[2], str(told))

    def test_a_round_switched_off_starts_nothing(self):
        self.put(self.out, self.STALE)
        self.assertEqual(self.start_round(DEVBREW_SPEC_DISTILL_DISABLE_CODEX="1"), ["UNAVAILABLE", "kill_switch"], self.err)
        self.assertEqual(doc_of(self.out)["meta"], {"codex_failed": True, "reason": "kill_switch"})
        self.assertEqual((self.calls("mcp"), self.hc_calls()), ([], []))

    def test_without_the_document_nothing_starts(self):
        self.put(self.out, self.STALE)
        self.assertEqual(self.start_round(**{self.var: ""}), ["FAILED", "gate_inputs_missing"])
        self.assertEqual((self.hc_calls(), self.out.read_text(encoding="utf-8")), ([], self.STALE))   # 다른 문서의 것일 수 있다

    def test_the_copy_belongs_to_the_folder_the_document_lives_in(self):
        other = self.top / "other tree"
        subprocess.run(["git", "-C", str(self.repo), "worktree", "add", "-q", "--detach", str(other)], check=True)
        self.use(self.put(other / 'docs/새 "문서.md', "# 새\n"))
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        copy = Path(self.states()[-1]["copy"])
        self.assertEqual(copy.parent, other / ".claude/worktrees")
        self.assertTrue((copy / 'docs/새 "문서.md').is_file())   # 커밋하지 않은 문서도 담긴다
        self.assertEqual(self.close_now(), ["CLOSED"], self.err)
        self.assertEqual((copy.exists(), list(self.hc_dir.glob("*.window"))), (False, []))

    def test_a_document_another_session_reviews_is_left_alone(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.finish_turn("앞 세션의 지적")
        self.put(self.out, self.STALE)
        self.marker("takeover", "other-session")
        for reason in ("other_session", "marker_missing"):   # 그 세션이 끝내고 표지를 푼 뒤에도 그 창과 답은 남의 것이다
            for fence in (self.start_round, lambda: self.fence("codex-wait")):
                self.assertEqual(fence(), ["FAILED", reason], self.err)
            self.marker("release", "other-session")
        self.assertEqual((len(self.states()), len(self.hc_calls("run")), self.out.read_text(encoding="utf-8")), (1, 1, self.STALE))
        self.marker("acquire")
        self.assertEqual(self.fence("codex-wait")[0], "DONE", self.err)

    def test_only_the_windows_of_this_session_are_closed(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        theirs, windows = self.states()[-1], lambda: len(list(self.hc_dir.glob("*.window")))
        self.marker("release")
        self.close_now(DEVBREW_SPEC_DISTILL_SESSION_ID="other-session")   # 표지가 없어도 남의 창은 남긴다
        self.assertEqual((windows(), Path(theirs["copy"]).exists()), (1, True))
        self.assertIn(theirs["window"], self.err)
        self.marker("acquire", "other-session")
        self.assertEqual(self.close_now(), ["CLOSED"], self.err)   # 표지가 넘어갔어도 자기 창은 닫는다
        self.assertEqual((windows(), Path(theirs["copy"]).exists()), (0, False))

    def close_now(self, **more):
        brief = self.skill == BRIEF
        subs = [(self.CLOSE, self.CLOSE + "--now "), ("<Step A.5 의 PAYLOAD 절대경로>", str(self.doc))] if brief else [("--run-dir", "--now --run-dir")]
        return self.fence("codex-close", *subs, path=FINISHING if brief else None, **more)

    def test_the_first_message_names_a_file_codex_can_read(self):
        if self.skill == BRIEF:
            self.skipTest("codex 가 읽는 것은 번들이다")
        for name, told in (("docs/a.md", None), ("docs/.Codex/a.md", str(self.repo / "docs/.Codex/a.md"))):
            with self.subTest(name):
                self.use(self.put(self.repo / name, "# 글\n"))
                self.assertEqual(self.start_round()[0], "STARTED", self.err)
                first = (self.run_dir / "prompt.md").read_text(encoding="utf-8").splitlines()[0].partition(": ")[2]
                self.assertEqual(first, told or name + " (이 폴더 기준)")
            self.drop_tmp()   # 끝날 때는 마지막 문서의 것만 치운다
        before = len(self.hc_calls("run"))
        self.use(self.put(self.repo / "docs/.env.d/x.md", "# 글\n"))
        self.assertEqual(self.start_round(), ["FAILED", "doc_not_readable"], self.err)
        self.assertEqual(len(self.hc_calls("run")), before)

    def test_a_window_is_closed_after_the_folder_of_the_document_is_gone(self):
        git = ["git", "-C", str(self.repo), "worktree"]
        inside, beside = self.repo / ".claude/worktrees/epic", self.top / "beside"
        for tree in (inside, beside):
            subprocess.run(git + ["add", "-q", "--detach", str(tree)], check=True)
        for top, gone in ((self.repo, self.repo / "docs"), (inside, inside), (beside, beside)):
            with self.subTest(str(gone)):
                self.use(self.put(top / "docs/새 문서.md", "# 새\n"))
                self.assertEqual(self.start_round()[0], "STARTED", self.err)
                copy = Path(self.states()[-1]["copy"])
                shutil.rmtree(gone)
                if gone == beside:   # 어느 레포였는지 알 길이 없는 자리에서는 닫았다고 하지 않는다
                    self.assertEqual((self.close_now(), len(list(self.hc_dir.glob("*.window")))), ([], 1))
                self.assertEqual(self.close_now(cwd=self.repo if gone == beside else None), ["CLOSED"], self.err)
                self.assertEqual((copy.exists(), list(self.hc_dir.glob("*.window"))), (False, []))

    def test_a_swept_ledger_leaves_no_window(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        state, sweep = self.states()[-1], ("ledger_sweep.py", "--root", str(self.repo / ".claude/spec-distill"))
        self.doc.unlink()
        age(self.state_dir)
        with mock.patch.dict(os.environ, FAKE_STUCK=state["run_id"]):
            self.tool(*sweep)
        self.assertTrue((self.run_dir / ("run-%s.json" % state["run_id"])).is_file())   # 못 닫으면 기록을 남긴다
        self.tool(*sweep)   # 바로 다음 정리가 다시 닫는다 — 하루를 기다리지 않는다
        self.assertEqual((self.state_dir.exists(), Path(state["copy"]).exists(), list(self.hc_dir.glob("*.window"))), (False, False, []))


class Brief(Rounds):
    skill, var = BRIEF, "PAYLOAD"
    CLOSE = 'bash "$SD/scripts/codex_close.sh" '

    def close_script(self, *argv, **env):
        """펜스를 거치지 않고 스크립트를 부른다. (종료 코드, 표준 출력, 표준 오류) 를 낸다."""
        r = subprocess.run(["/bin/bash", str(PLUGIN / "scripts/codex_close.sh"), *map(str, argv)], cwd=str(self.top), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           env={**os.environ, "DEVBREW_SPEC_DISTILL_SESSION_ID": SESSION, **env})
        return r.returncode, r.stdout.decode(), r.stderr.decode()

    def windows(self):
        return len(list(self.hc_dir.glob("*.window")))

    def test_the_close_fence_works_in_a_repo_with_an_odd_name(self):
        self.repo = self.top / "a b'c$HOME"
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        self.use(self.put(self.repo / "docs/a-brief.md", "# 글\n"))
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.close_now(DEVBREW_SPEC_DISTILL_SESSION_ID="other-session")
        self.assertEqual(self.windows(), 1)   # 다른 세션이 연 창은 남긴다
        self.finish_turn("답")
        self.assertEqual(self.fence("codex-close", ("<Step A.5 의 PAYLOAD 절대경로>", str(self.doc)), path=FINISHING), ["CLOSED"], self.err)   # 글에 적힌 그대로
        self.assertEqual((self.windows(), Path(self.states()[-1]["copy"]).exists(), self.states()[-1]["replaced"]), (0, False, False))   # 답을 버리지 않는다

    def test_the_close_script_takes_one_document(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        for argv in ((), ("--now",), (self.doc, self.doc), (self.doc, "--now"), ("--now", self.doc, self.doc)):
            with self.subTest(argv):
                code, out, err = self.close_script(*argv)
                self.assertEqual((code, out, self.windows()), (2, "", 1), err)
                self.assertIn("[spec-distill] codex 창 닫기 인자 오류", err)
        self.assertEqual(self.close_script("--now", self.doc)[:2], (0, "codex-review: CLOSED\n"))
        self.assertEqual((self.windows(), self.states()[-1]["replaced"]), (0, True))   # --now 가 닿았다 — 답을 더 받지 않는다고 적힌다

    def test_the_close_script_stops_without_a_run_folder(self):
        code, out, err = self.close_script("--now", "")
        self.assertEqual((code, out), (1, ""))
        self.assertIn("[spec-distill] codex 의 실행 폴더를 찾지 못했다 — PAYLOAD=''", err)
        code, out, err = self.close_script("--now", self.repo / "없는 폴더/a.md")
        self.assertEqual((code, out), (1, ""))
        self.assertIn("[spec-distill] 문서의 폴더가 지워졌고 codex 의 실행 폴더도 찾지 못했다", err)

    def test_a_close_that_fails_tells_its_code_and_ends_with_zero(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        code, out, err = self.close_script("--now", self.doc, FAKE_STUCK=self.states()[-1]["run_id"])
        self.assertEqual((code, self.windows()), (0, 1), err)
        self.assertRegex(out, r"\ncodex-review: FAILED window_alive\ncodex rc=[1-9]\n\Z")

    def test_exported_values_come_before_the_derived_ones(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        neighbour = self.put(self.repo / "docs/b.md", "# 다른 글\n")
        for doc, env in ((self.doc, {"harness_sid": "other-session"}), (self.doc, {"ROOT": str(self.other_repo() / ".claude/spec-distill")}), (neighbour, {})):
            with self.subTest(env):
                self.close_script("--now", doc, **env)
                self.assertEqual(self.windows(), 1)
        code, out, err = self.close_script("--now", neighbour, STATE_DIR=str(self.state_dir))
        self.assertEqual((code, out, self.windows()), (0, "codex-review: CLOSED\n", 0), err)

    def test_a_skipped_round_starts_nothing(self):
        self.put(self.out, self.STALE)
        blank = "<<'DEVBREW_MODEL_SKIP_EOF' || true\n"
        reason = (blank + "\n", blank + "작은 일 $(id) '\"\n--now\n")
        self.assertEqual(self.start_round(reason), ["SKIPPED"], self.err)
        with self.subTest(shell="zsh"):   # Bash 도구의 셸은 사용자의 것이고, zsh 는 따옴표 없는 변수를 낱말로 쪼개지 않는다
            if not shutil.which("zsh"):
                self.skipTest("zsh 가 없다")
            self.assertEqual(self.start_round(reason, shell=("zsh", "-fc", "")), ["SKIPPED"], self.err)
        self.assertEqual(self.hc_calls(), [])
        self.assertIs(doc_of(self.out)["meta"]["codex_failed"], True)
        # 어차피 못 도는 라운드는 모델이 건너뛴 것이 아니다
        self.assertEqual(self.start_round(reason, DEVBREW_SPEC_DISTILL_DISABLE_CODEX="1"), ["UNAVAILABLE", "kill_switch"], self.err)
        self.hide("hc")
        self.assertEqual(self.start_round(reason), ["UNAVAILABLE", "hc_missing"], self.err)

    def test_the_bundle_is_what_is_read(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.assertIn(str(self.state_dir / "brief-bundle.md"), (self.run_dir / "prompt.md").read_text(encoding="utf-8"))
        (self.state_dir / "brief-bundle.md").unlink()
        self.assertEqual(self.start_round(), ["FAILED", "gate_inputs_missing"])


class Critique(Fences):
    START = 'artifact_round.sh" codex-start'
    plugin = QG

    def setUp(self):
        super().setUp()
        self.run_dir = self.repo / ".claude/quality-gates" / SESSION / "codex"
        os.environ["FAKE_RUN_DIR"] = str(self.run_dir)
        self.fake_codex()
        self.doc = self.put(self.repo / "docs/설계 it's \"a.md", "# 제목\n")

    def fence(self, marker, turn, number, doc=None, skill="artifact-critique", tail=""):
        """펜스 하나를 대상 번호와 라운드 번호로 채워 돌려, 판결 줄의 낱말들을 낸다."""
        fills = {"<session-id>": SESSION, "<8 hex>": "0a1b2c3d", "<대상 번호>": str(turn), "<라운드 번호>": str(number),
                 "<canonical>": str(self.doc if doc is None else doc), "<위 표의 값>": "HEAD"}
        tool = [sys.executable, str(QG / "tests/lib/skill_fence.py"), str(QG / "skills" / skill / "SKILL.md"), marker]
        body = subprocess.run(tool, check=True, stdout=subprocess.PIPE).stdout.decode()
        for old, new in fills.items():
            body = body.replace(old, new)
        return self.run_fence(("/bin/bash", "-c", ""), body.rstrip("\n") + tail + "\n", self.repo, {"CLAUDE_PLUGIN_ROOT": str(self.plugin)})

    def begin(self, turn):
        return self.fence('artifact_round.sh" open', turn, 1)

    def start_round(self, turn, number, doc=None):
        return self.fence(self.START, turn, number, doc)

    def wait_round(self, turn, number):
        return self.fence('artifact_round.sh" codex-wait', turn, number)

    def prompt_of(self, turn, number):
        return (self.run_dir / ("prompt-t%d-r%d.md" % (turn, number))).read_text(encoding="utf-8")

    def test_an_earlier_answer_is_not_taken_for_this_round(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.finish_turn("첫 라운드의 지적")
        first = self.wait_round(1, 1)
        self.assertEqual(first[0], "DONE", self.err)
        moved = self.put(self.run_dir / "findings-t1-r1.yaml", self.STALE)
        for place in ((1, 2), (2, 1)):   # 다음 라운드 · 다음 문서를 띄우기 전에 맥락을 잃은 자리
            self.assertEqual(self.wait_round(*place), ["FAILED", "not_started"])
        self.put(self.run_dir / "prompt-t1-r2.md", "둘째 라운드의 첫 글\n")   # 첫 글만 쓰고 끊긴 자리
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "not_started"], self.err)
        self.assertEqual(self.start_round(1, 2)[0], "STARTED", self.err)
        self.finish_turn("둘째 라운드의 지적")
        self.assertEqual(self.wait_round(1, 1), ["FAILED", "not_started"], self.err)   # 둘째의 답을 첫 라운드의 것으로 내지 않는다
        second = self.wait_round(1, 2)
        self.assertEqual(second, ["DONE", self.states()[-1]["raw"]], self.err)
        self.assertNotIn("첫 라운드의 지적", Path(second[1]).read_text(encoding="utf-8"))
        self.assertTrue(moved.exists() and Path(first[1]).exists())   # 요약이 라운드마다 원문과 옮긴 수를 싣는다
        self.assertFalse((self.run_dir / "findings-t1-r2.yaml").exists())

    def test_inherited_git_variables_do_not_open_the_secrets_of_the_sessions_folder(self):
        other, secret = self.other_repo(), self.put(self.repo / ".env")
        self.run_dir = other / ".claude/quality-gates" / SESSION / "codex"
        for skill, start in (("quality-pipeline", 'codex_review.py" start'), ("artifact-critique", self.START)):
            with self.subTest(skill), mock.patch.dict(os.environ, GIT_DIR=str(other / ".git"), GIT_WORK_TREE=str(other), FAKE_RUN_DIR=str(self.run_dir)):
                self.fake_codex()
                self.assertEqual(self.fence(start, 1, 1, skill=skill)[0], "STARTED", self.err)
                self.assertIn(str(secret), next(word for word in self.hc_calls("run")[-1]["argv"] if ".filesystem=" in word))

    def test_a_round_whose_start_only_waited_is_not_taken_for_started(self):
        self.plugin = self.top / "plugin"   # 도는 턴을 8분이 아니라 1초만 기다리는 사본
        (self.plugin / "scripts").mkdir(parents=True)
        for path in (QG / "scripts").iterdir():
            (self.plugin / "scripts" / path.name).symlink_to(path)
        script = self.plugin / "scripts/codex_review.py"
        text = script.read_text(encoding="utf-8")
        self.assertEqual(text.count("\nWAIT_LIMIT = 480 "), 1)
        script.unlink()
        self.put(script, text.replace("\nWAIT_LIMIT = 480 ", "\nWAIT_LIMIT = 1 "))
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.begin_turn()
        self.assertEqual(self.start_round(1, 2), ["PENDING", "close"], self.err)
        self.assertTrue(self.prompt_of(1, 2))   # 첫 글은 남는다. 라운드 번호와 문서를 여기서 알아본다
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "not_started"], self.err)
        self.finish_turn("첫 라운드의 지적")
        self.assertEqual(self.start_round(1, 2)[0], "STARTED", self.err)
        self.begin_turn()
        self.assertEqual(self.wait_round(1, 2), ["PENDING", "answer"], self.err)   # 도는 것은 그대로 기다린다
        self.assertEqual(self.start_round(1, 2), ["PENDING", "close"], self.err)
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "not_started"], self.err)   # 같은 라운드를 다시 띄우려던 것. 도는 창은 앞의 첫 글을 받았다
        self.finish_turn("앞의 첫 글로 낸 지적")
        self.assertEqual(self.start_round(1, 2)[0], "STARTED", self.err)
        self.finish_turn("둘째 라운드의 지적")
        self.assertEqual(self.wait_round(1, 2), ["DONE", self.states()[-1]["raw"]], self.err)

    def test_a_round_that_did_not_start_tells_its_verdict_again(self):
        self.begin(1)
        with mock.patch.dict(os.environ, DEVBREW_QUALITY_GATES_DISABLE_CODEX="1"):
            self.assertEqual(self.start_round(1, 1), ["UNAVAILABLE", "kill_switch"], self.err)
        self.assertEqual(self.wait_round(1, 1), ["UNAVAILABLE", "kill_switch"], self.err)   # 끈 것을 실패로 알리지 않는다
        with mock.patch.dict(os.environ, FAKE_CONTEXT='"none"'):   # 띄웠지만 확인하지 못해 닫은 실행
            failed = self.start_round(1, 2)
        self.assertEqual((failed[0], self.states()[-1]["closed"]), ("FAILED", True), self.err)
        self.assertEqual(self.wait_round(1, 2), failed, self.err)
        reasons = re.findall(r"emit_skip '([a-z_]+)'", (QG / "scripts/detect_codex.sh").read_text(encoding="utf-8"))
        self.assertGreater(len(reasons), 5)
        for reason in reasons:
            with self.subTest(reason):
                self.cr.write_failure(self.run_dir / "findings-t1-r1.yaml", reason)
                self.assertEqual(self.wait_round(1, 1), ["UNAVAILABLE", reason], self.err)

    def test_a_missing_hc_is_a_failure_only_when_a_window_may_be_left(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.hide("hc")
        self.assertEqual(self.start_round(1, 2), ["FAILED", "hc_missing"], self.err)
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "hc_missing"], self.err)
        for state in self.run_dir.glob("run-*.json"):
            state.write_text(state.read_text(encoding="utf-8").replace('"closed": false', '"closed": true'), encoding="utf-8")
        self.assertEqual(self.start_round(1, 3), ["UNAVAILABLE", "hc_missing"], self.err)
        self.assertEqual(self.wait_round(1, 3), ["UNAVAILABLE", "hc_missing"], self.err)

    def test_a_run_that_cannot_be_read_is_not_taken_for_not_started(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        state, = self.run_dir.glob("run-*.json")
        whole, moved = state.read_text(encoding="utf-8"), self.put(self.run_dir / "findings-t1-r1.yaml", self.STALE)
        self.addCleanup(state.write_text, whole, encoding="utf-8")   # 임시 폴더를 치우려면 읽혀야 한다
        for broken in (whole[:40].encode(), b"\xff", b"[]", b'{"closed": false}'):
            with self.subTest(broken):
                state.write_bytes(broken)
                self.assertEqual(self.wait_round(1, 1), ["FAILED", "state_unreadable"], self.err)
                self.assertIn(state.name, self.err)
                self.assertEqual(moved.read_text(encoding="utf-8"), self.STALE)   # 이미 옮긴 목록은 그대로다
        self.assertEqual(self.start_round(1, 1), ["FAILED", "state_unreadable"], self.err)
        self.assertEqual(self.wait_round(1, 1), ["FAILED", "state_unreadable"], self.err)
        self.start_round(1, 2)
        (self.run_dir / "findings-t1-r2.yaml").unlink()
        state.write_text('{"closed": true}', encoding="utf-8")   # 닫혔다고 읽히면 이번 라운드에 도는 것이 아니다
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "not_started"], self.err)
        broken = self.put(self.top / "깨진 글.json", "{")
        for name in ("run-0123abcd.json", "run-x.json"):   # codex_review.py 가 실행으로 세지 않는 것: 링크와 다른 꼴의 이름
            with self.subTest(name):
                odd = self.run_dir / name
                odd.symlink_to(broken) if name == "run-0123abcd.json" else self.put(odd, "{")
                self.assertEqual(self.wait_round(1, 2), ["FAILED", "not_started"], self.err)
                odd.unlink()

    def test_a_folder_that_cannot_be_read_is_not_taken_for_not_started(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.addCleanup(self.run_dir.chmod, 0o700)
        for mode in (0o300, 0o600, 0):   # 목록을 볼 수 없음 · 안의 파일에 닿을 수 없음 · 둘 다
            with self.subTest(oct(mode)):
                self.run_dir.chmod(mode)
                self.assertEqual(self.wait_round(1, 1), ["FAILED", "run_unknown"], self.err)
                self.assertIn(str(self.run_dir), self.err)
        self.run_dir.chmod(0o700)
        with mock.patch.dict(os.environ, DEVBREW_QUALITY_GATES_DISABLE_CODEX="1"):
            self.assertEqual(self.start_round(1, 2), ["UNAVAILABLE", "kill_switch"], self.err)
        told = self.run_dir / "findings-t1-r2.yaml"
        told.chmod(0)   # start 가 남긴 사유가 있는데 읽을 수 없다
        self.assertEqual(self.wait_round(1, 2), ["FAILED", "run_unknown"], self.err)
        self.assertIn(str(told), self.err)

    def test_an_earlier_run_is_closed_before_the_first_document_only(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.begin(2)
        self.assertFalse(self.states()[-1]["closed"])
        self.assertTrue(self.prompt_of(1, 1))   # 둘째 문서에서는 이 비평의 것을 지우지 않는다
        self.begin_turn()
        self.begin(1)   # 턴이 도는 채로 끊긴 뒤 새로 부른 비평
        self.assertEqual((self.states()[-1]["closed"], self.wait_round(1, 1)), (True, ["FAILED", "not_started"]), self.err)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)

    def test_stopping_midway_closes_the_window_of_a_running_turn(self):
        # `--now` 가 빠지면 도는 턴을 `codex_review.py` 의 WAIT_LIMIT(8분)까지 기다린 뒤에야 실패한다
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.begin_turn()
        self.assertEqual(len(list(self.hc_dir.glob("*.window"))), 1)
        self.assertEqual(self.fence('artifact_round.sh" codex-close', 1, 1, tail=" --now"), ["CLOSED"], self.err)   # 답을 기다리지 않는다
        self.assertEqual((self.states()[-1]["closed"], list(self.hc_dir.glob("*.window"))), (True, []))

    def test_the_first_message_names_a_file_codex_can_read(self):
        self.begin(1)
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(self.repo)]
        names = ("docs/설계 it's \"a.md", ".agents/skills/a.md", "sub/.Codex/b.md", ".env.sample.md")
        for name in names:
            self.put(self.repo / name, "# 글\n")
        subprocess.run(git + ["add", "-f", ".env.sample.md"], check=True)
        subprocess.run(git + ["commit", "-qm", "x"], check=True)
        for number, name in enumerate(names, 1):
            with self.subTest(name):
                self.assertEqual(self.start_round(1, number, self.repo / name)[0], "STARTED", self.err)
                told = self.prompt_of(1, number).splitlines()[0].partition(": ")[2]
                copied = Path(self.states()[-1]["copy"]) / told.replace(" (이 폴더 기준)", "")
                self.assertTrue(copied.is_file(), told)
                self.assertEqual(told.startswith("/"), name in names[1:3])
                self.finish_turn("답")
        before = len(self.hc_calls("run"))
        for name, reason in ((".env.local.md", "doc_not_readable"), (".env.d/a.md", "doc_not_readable"), ("없음.md", "doc_missing"), (None, "doc_missing")):
            with self.subTest(name):
                doc = self.put(self.repo / name, "x") if name and reason != "doc_missing" else self.repo / name if name else ""
                self.assertEqual(self.start_round(1, 9, doc), ["FAILED", reason])
        self.assertEqual(len(self.hc_calls("run")), before)

    def test_the_first_message_goes_nowhere_else(self):
        self.begin(1)
        mine = self.put(self.top / "내 글.md", "남의 글\n")
        planted = self.run_dir / "prompt-t1-r1.md"
        planted.parent.mkdir(parents=True, exist_ok=True)
        planted.symlink_to(mine)
        self.start_round(1, 1)
        self.assertEqual(mine.read_text(encoding="utf-8"), "남의 글\n")
        before = len(self.hc_calls("run"))
        (self.run_dir / "prompt-t1-r2.md").mkdir()   # 쓸 수 없는 자리
        self.assertEqual(self.start_round(1, 2)[0], "FAILED", self.err)
        self.assertEqual(len(self.hc_calls("run")), before)
        left = self.run_dir / "findings-t9-r9.yaml"
        left.symlink_to(mine)
        self.begin(1)
        self.assertEqual((left.is_symlink(), planted.exists(), mine.exists()), (False, False, True))


if __name__ == "__main__":
    unittest.main()
