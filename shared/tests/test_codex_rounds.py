"""spec-review · reviewing-brief · artifact-critique 의 codex 펜스를 뽑아 진짜 `codex_review.py` 로 돌린다. 가짜는 `codex` 와 `hc` 둘이다.

지키는 것: 앞 라운드의 답이 이번 라운드의 것으로 나오지 않는다 · 건너뛴 라운드와 꺼진 라운드에는 아무것도 뜨지 않는다 ·
복사본은 문서가 사는 작업 폴더에서 뜨고 거기서 지워진다 · 다른 세션이 리뷰 중인 문서의 창은 닫지 않는다 ·
원장을 치울 때 열린 창이 남지 않는다 · 첫 글이 가리키는 문서는 codex 가 읽을 수 있는 자리에 있고, 그런 자리가 없으면 띄우지 않는다.
"""
# guards: plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/quality-gates/skills/artifact-critique/SKILL.md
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
FINISHING = PLUGIN / "skills/context-build/references/finishing.md"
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

    def finish_turn(self, answer):
        """마지막 실행의 세션 기록에 답 하나를 적는다."""
        record = Path(self.states()[-1]["record"])
        text = record.read_text(encoding="utf-8")
        lines = [{"type": "task_started", "turn_id": "t", "started_at": int(time.time())}, {"type": "task_complete", "turn_id": "t", "last_agent_message": answer}]
        record.write_text(text[:text.rindex("\n") + 1] + "".join(
            json.dumps({"timestamp": "2026-12-24T00:00:00.000Z", "type": "event_msg", "payload": p}) + "\n" for p in lines), encoding="utf-8")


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
        self.next_round()

    def tool(self, name, *argv):
        return subprocess.run([sys.executable, str(PLUGIN / "scripts" / name), *argv], check=True, stdout=subprocess.PIPE).stdout.decode()

    def next_round(self):
        self.tool("docreview_state.py", "begin-round", "--state-dir", str(self.state_dir))

    def fence(self, name, *subs, path=None, shell=("/bin/bash", "-c", "set -euo pipefail\n"), **env):
        """표지 사이의 bash 펜스 하나를 셸 옵션이 가장 엄한 채로 돌려, 판결 줄의 낱말들을 낸다."""
        text = (path or self.skill).read_text(encoding="utf-8")
        body, = re.findall(r"<!-- %s:begin[^\n]*-->\n```bash\n(.*?)\n```\n<!-- %s:end -->" % (name, name), text, re.S)
        for old, new in subs:
            self.assertIn(old, body)
            body = body.replace(old, new)
        return self.run_fence(shell, body, self.top, {"CLAUDE_PLUGIN_ROOT": str(PLUGIN), "DEVBREW_SPEC_DISTILL_SESSION_ID": SESSION, self.var: str(self.doc), **env})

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
        place = {"path": FINISHING} if self.skill == BRIEF else {}
        subs = [("--run-dir", "--now --run-dir")] + [("<Step A.5 의 PAYLOAD 절대경로>", str(self.doc))] * bool(place)
        marker = ["--dir", str(self.state_dir), "--session"]
        self.tool("ledger_marker.py", "acquire", *marker, "other-session")
        self.assertEqual((self.fence("codex-close", *subs, **place), copy.exists()), ([], True))
        self.tool("ledger_marker.py", "takeover", *marker, SESSION)
        self.assertEqual(self.fence("codex-close", *subs, **place), ["CLOSED"], self.err)
        self.assertEqual((copy.exists(), list(self.hc_dir.glob("*.window"))), (False, []))

    def test_a_swept_ledger_leaves_no_window(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        state, sweep = self.states()[-1], ("ledger_sweep.py", "--root", str(self.repo / ".claude/spec-distill"))
        self.doc.unlink()
        age(self.state_dir)
        with mock.patch.dict(os.environ, FAKE_STUCK=state["run_id"]):
            self.tool(*sweep)
        self.assertTrue((self.run_dir / ("run-%s.json" % state["run_id"])).is_file())   # 못 닫으면 기록을 남긴다
        age(self.state_dir)
        self.tool(*sweep)
        self.assertEqual((self.state_dir.exists(), Path(state["copy"]).exists(), list(self.hc_dir.glob("*.window"))), (False, False, []))


class Brief(Rounds):
    skill, var = BRIEF, "PAYLOAD"

    def test_a_skipped_round_starts_nothing(self):
        self.put(self.out, self.STALE)
        blank = "<<'DEVBREW_MODEL_SKIP_EOF' || true\n"
        reason = (blank + "\n", blank + "작은 일 $(id) '\"\n--now\n")
        self.assertEqual(self.start_round(reason), ["SKIPPED"], self.err)
        if shutil.which("zsh"):   # Bash 도구의 셸은 사용자의 것이고, zsh 는 따옴표 없는 변수를 낱말로 쪼개지 않는다
            self.assertEqual(self.start_round(reason, shell=("zsh", "-fc", "")), ["SKIPPED"], self.err)
        self.assertEqual(self.hc_calls(), [])
        self.assertIs(doc_of(self.out)["meta"]["codex_failed"], True)
        # 어차피 못 도는 라운드는 모델이 건너뛴 것이 아니다
        self.assertEqual(self.start_round(reason, DEVBREW_SPEC_DISTILL_DISABLE_CODEX="1"), ["UNAVAILABLE", "kill_switch"], self.err)

    def test_the_bundle_is_what_is_read(self):
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        self.assertIn(str(self.state_dir / "brief-bundle.md"), (self.run_dir / "prompt.md").read_text(encoding="utf-8"))
        (self.state_dir / "brief-bundle.md").unlink()
        self.assertEqual(self.start_round(), ["FAILED", "gate_inputs_missing"])


class Critique(Fences):
    def setUp(self):
        super().setUp()
        self.run_dir = self.repo / ".claude/quality-gates" / SESSION / "codex"
        os.environ["FAKE_RUN_DIR"] = str(self.run_dir)
        self.fake_codex()
        self.doc = self.put(self.repo / "docs/설계 it's \"a.md", "# 제목\n")

    def fence(self, marker, turn, number, doc=None):
        """펜스 하나를 대상 번호와 라운드 번호로 채워 돌려, 판결 줄의 낱말들을 낸다."""
        fills = {"<session-id>": SESSION, "<8 hex>": "0a1b2c3d", "<대상 번호>": str(turn), "<라운드 번호>": str(number),
                 "<canonical>": str(self.doc if doc is None else doc)}
        tool = [sys.executable, str(QG / "tests/lib/skill_fence.py"), str(QG / "skills/artifact-critique/SKILL.md"), marker]
        body = subprocess.run(tool, check=True, stdout=subprocess.PIPE).stdout.decode()
        for old, new in fills.items():
            body = body.replace(old, new)
        return self.run_fence(("/bin/bash", "-c", ""), body, self.repo, {"CLAUDE_PLUGIN_ROOT": str(QG)})

    def begin(self, turn):
        return self.fence("setup-qg.sh", turn, 1)

    def start_round(self, turn, number, doc=None):
        return self.fence('codex_review.py" start', turn, number, doc)

    def wait_round(self, turn, number):
        return self.fence('codex_review.py" wait', turn, number)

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
        self.assertEqual(self.start_round(1, 2)[0], "STARTED", self.err)
        self.finish_turn("둘째 라운드의 지적")
        second = self.wait_round(1, 2)
        self.assertEqual(second, ["DONE", self.states()[-1]["raw"]], self.err)
        self.assertNotIn("첫 라운드의 지적", Path(second[1]).read_text(encoding="utf-8"))
        self.assertTrue(moved.exists() and Path(first[1]).exists())   # 요약이 라운드마다 원문과 옮긴 수를 싣는다
        self.assertFalse((self.run_dir / "findings-t1-r2.yaml").exists())

    def test_an_earlier_run_is_closed_before_the_first_document_only(self):
        self.begin(1)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)
        self.begin(2)
        self.assertFalse(self.states()[-1]["closed"])
        self.assertTrue(self.prompt_of(1, 1))   # 둘째 문서에서는 이 비평의 것을 지우지 않는다
        self.begin(1)   # 턴이 도는 채로 끊긴 뒤 새로 부른 비평
        self.assertEqual((self.states()[-1]["closed"], self.wait_round(1, 1)), (True, ["FAILED", "not_started"]), self.err)
        self.assertEqual(self.start_round(1, 1)[0], "STARTED", self.err)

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


if __name__ == "__main__":
    unittest.main()
