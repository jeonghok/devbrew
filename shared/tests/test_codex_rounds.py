"""spec-review · reviewing-brief 의 codex 펜스를 뽑아 진짜 `codex_review.py` 로 돌린다. 가짜는 `codex` 와 `hc` 둘이다.

지키는 것: 앞 라운드의 답이 이번 라운드의 것으로 나오지 않는다 · 건너뛴 라운드와 꺼진 라운드에는 아무것도 뜨지 않는다 ·
복사본은 문서가 사는 작업 폴더에서 뜨고 거기서 지워진다 · 다른 세션이 리뷰 중인 문서의 창은 닫지 않는다 ·
원장을 치울 때 열린 창이 남지 않는다.
"""
# guards: plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md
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
SESSION = "sess-doc-1"


def age(folder):
    """정리가 치울 만큼 오래된 것으로 만든다."""
    for path in (folder, *folder.rglob("*")):
        os.utime(path, (1, 1))


class Rounds(base.StartBase):
    skill, var = SPEC, "spec_path"

    def setUp(self):
        super().setUp()
        self.addCleanup(self.drop_tmp)
        os.environ["PYTHONPATH"] = str(Path(yaml.__file__).parents[1])   # HOME 이 바뀌어 사용자 자리의 yaml 을 못 찾는다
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

    def states(self):
        return sorted((json.loads(p.read_text(encoding="utf-8")) for p in self.run_dir.glob("run-*.json")), key=lambda s: s["started_at"])

    def drop_tmp(self):   # 따로 띄운 프로세스라 진짜 /tmp 를 쓴다
        for state in self.states():
            shutil.rmtree(state["tmp"], ignore_errors=True)

    def fence(self, name, *subs, path=None, shell=("/bin/bash", "-c", "set -euo pipefail\n"), **env):
        """표지 사이의 bash 펜스 하나를 셸 옵션이 가장 엄한 채로 돌려, 판결 줄의 낱말들을 낸다."""
        text = (path or self.skill).read_text(encoding="utf-8")
        body, = re.findall(r"<!-- %s:begin[^\n]*-->\n```bash\n(.*?)\n```\n<!-- %s:end -->" % (name, name), text, re.S)
        for old, new in subs:
            self.assertIn(old, body)
            body = body.replace(old, new)
        env = {**os.environ, "CLAUDE_PLUGIN_ROOT": str(PLUGIN), "DEVBREW_SPEC_DISTILL_SESSION_ID": SESSION, self.var: str(self.doc), **env}
        r = subprocess.run([*shell[:-1], shell[-1] + body], cwd=str(self.top), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.err = r.stderr.decode()
        verdicts = [line.split()[1:] for line in r.stdout.decode().splitlines() if line.startswith("codex-review: ")]
        return verdicts[-1] if verdicts else []

    def start_round(self, *subs, **env):
        return self.fence("codex-gate", ("<첫 글의 나머지>", "의도: 없음 $(id) '"), *subs, **env)

    def finish_turn(self, answer):
        """마지막 실행의 세션 기록에 답 하나를 적는다."""
        record = Path(self.states()[-1]["record"])
        text = record.read_text(encoding="utf-8")
        lines = [{"type": "task_started", "turn_id": "t", "started_at": int(time.time())}, {"type": "task_complete", "turn_id": "t", "last_agent_message": answer}]
        record.write_text(text[:text.rindex("\n") + 1] + "".join(
            json.dumps({"timestamp": "2026-12-24T00:00:00.000Z", "type": "event_msg", "payload": p}) + "\n" for p in lines), encoding="utf-8")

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
        self.use(self.put(other / "docs/새 문서.md", "# 새\n"))
        self.assertEqual(self.start_round()[0], "STARTED", self.err)
        copy = Path(self.states()[-1]["copy"])
        self.assertEqual(copy.parent, other / ".claude/worktrees")
        self.assertTrue((copy / "docs/새 문서.md").is_file())   # 커밋하지 않은 문서도 담긴다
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


if __name__ == "__main__":
    unittest.main()
