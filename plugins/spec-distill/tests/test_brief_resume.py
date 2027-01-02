# guards: plugins/spec-distill/scripts/brief_resume.py plugins/spec-distill/scripts/brief_gate_lines.sh
"""끊긴 마무리를 새 세션에서 잇는 두 스크립트 — brief_resume.py · brief_gate_lines.sh.

원장은 손으로 짓지 않고 실제 엔진으로 라운드를 돌려 만든다. 시험 레포의 경로에는 빈칸 · 작은따옴표 · `$` · 한글이 든다."""
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SD = Path(__file__).resolve().parent.parent
SHARED = SD.parent.parent / "shared"
FX = SHARED / "tests" / "fixtures" / "docreview"
SCRIPTS = SD / "scripts"
PROFILE = SD / "references" / "docreview-profiles" / "brief.md"
SAMPLE = SD / "tests" / "fixtures" / "brief-closing-irrelevant.md"
MINE, OTHER = "sess-aaaa1111", "sess-bbbb2222"
SENTINEL = "  # confirmed 0건 — 사용자가 전부 잠정으로 판단\n"
CRITIC = """```docreview-layer1
- ref: b1
  category: overdesign
  anchor: "#2-제약"
  disposition: decide
  summary: "제약 C1 이 사용자 원문의 goal 에 비해 과하다"
- ref: b2
  category: overdesign
  anchor: "#5-기각-·-blind-spots"
  disposition: decide
  summary: "위험 줄이 너무 잘다"
```

```docreview-layer2
[]
```
"""
ASK_CRITIC = """```docreview-layer1
[]
```

```docreview-layer2
- ref: c1
  layer: 2
  category: ambiguity
  anchor: "#2-제약"
  disposition: ask
  summary: "제약 C1 의 범위를 먼저 정해야 한다"
%s- ref: c2
  layer: 2
  category: placeholder
  anchor: "#2-제약"
  disposition: %s
  summary: "제약 C1 에 범위가 없다"
  edit_scope: "#2-제약"
```
"""
EMPTY_CRITIC = "```docreview-layer1\n[]\n```\n\n```docreview-layer2\n[]\n```\n"
STATE = """---
type: context-state
session_id: %s
finished: no
brief_review_degradations: []
---

## R1
""" % MINE


def env_for(session):
    env = {k: v for k, v in os.environ.items()
           if k not in ("CLAUDE_CODE_SESSION_ID", "DEVBREW_SPEC_DISTILL_SESSION_ID") and not k.startswith("DEVBREW_DOCREVIEW_")}
    if session:
        env["CLAUDE_CODE_SESSION_ID"] = session
    return env


def reviewed_sample():
    text = SAMPLE.read_text(encoding="utf-8")
    text = text.replace("status: confirmed", "status: provisional").replace("- 🗣 confirmed **C1**", "- 🗣 provisional **C1**")
    return text.replace("user_sourced_items:\n", "user_sourced_items:\n" + SENTINEL)


class Base(unittest.TestCase):
    maxDiff = None

    @classmethod
    def setUpClass(cls):
        cls.base = Path(os.path.realpath(tempfile.mkdtemp(prefix="brief-resume.")))
        cls.addClassCleanup(shutil.rmtree, str(cls.base), True)
        cls.repo = cls.base / "레포 it's $HOME"
        cls.template = cls.base / "template"
        folder = cls.repo / "docs" / "contexts"
        folder.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(cls.repo)], check=True, timeout=30)
        cls.payload = folder / "2026-01-01-t-context.md"
        cls.audit = folder / "2026-01-01-t-context.audit.md"
        cls.state = folder / "2026-01-01-t-context.state.md"
        cls.reviewed_text = reviewed_sample()
        cls.payload.write_text(cls.reviewed_text, encoding="utf-8")
        cls.audit.write_text("# audit\n", encoding="utf-8")
        cls.state.write_text(STATE, encoding="utf-8")
        cls.root = cls.repo / ".claude" / "spec-distill"
        shutil.copytree(str(cls.repo), str(cls.base / "bare"))
        cls.ledger = Path(cls.engine("docreview_state.py", "state-dir-for", "--root", str(cls.root), "--doc", str(cls.payload)).strip())
        cls.ledger.mkdir(parents=True)
        cls.engine("docreview_state.py", "init", "--state-dir", str(cls.ledger), "--doc", str(cls.payload), "--profile", str(PROFILE))
        cls.round(CRITIC)
        shutil.copytree(str(cls.repo), str(cls.template))
        items = json.loads(cls.engine("docreview_state.py", "advice-list", "--state-dir", str(cls.ledger)))["items"]
        cls.advice_ids = [it["id"] for it in items]
        assert len(cls.advice_ids) == 2, items
        cls.advice_id = cls.advice_ids[0]

    def setUp(self):
        self.put(self.template)

    @classmethod
    def put(cls, source):
        shutil.rmtree(str(cls.repo))
        shutil.copytree(str(source), str(cls.repo))

    @classmethod
    def engine(cls, script, *args, ok=(0,)):
        cp = subprocess.run([sys.executable, str(SCRIPTS / script), *args], capture_output=True, text=True, encoding="utf-8",
                            timeout=60, cwd=str(cls.repo), env=env_for(MINE))
        assert cp.returncode in ok, (script, args, cp.returncode, cp.stdout, cp.stderr)
        return cp.stdout

    @classmethod
    def begin(cls):
        cls.engine("docreview_state.py", "begin-round", "--state-dir", str(cls.ledger))

    @classmethod
    def prepare(cls, critic):
        (cls.ledger / "critic.txt").write_text(critic, encoding="utf-8")
        shutil.copyfile(str(FX / "codex-failed.yaml"), str(cls.ledger / "codex.yaml"))
        cls.engine("docreview_route.py", "prepare-recritic", "--state-dir", str(cls.ledger), "--critic", str(cls.ledger / "critic.txt"),
                   "--codex", str(cls.ledger / "codex.yaml"))

    @classmethod
    def round(cls, critic):
        cls.begin()
        cls.prepare(critic)
        cls.engine("docreview_route.py", "finalize", "--state-dir", str(cls.ledger), "--recritic", str(FX / "recritic-empty.txt"),
                   "--doc", str(cls.payload))

    def run_resume(self, *args, session=MINE):
        return subprocess.run([sys.executable, str(SCRIPTS / "brief_resume.py"), *args], capture_output=True, text=True, encoding="utf-8",
                              timeout=60, cwd=str(self.repo), env=env_for(session))

    def status(self, text=None, session=MINE):
        if text is not None:
            self.payload.write_text(text, encoding="utf-8")
        cp = self.run_resume("status", "--payload", str(self.payload), "--session", session)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        lines = cp.stdout.splitlines()
        self.assertEqual([ln.split(":", 1)[0] for ln in lines], ["marker", "document", "brief-review"], cp.stdout)
        return cp.stdout

    def value(self, out, key):
        return next(ln.split(": ", 1)[1] for ln in out.splitlines() if ln.startswith(key + ": "))

    def kind(self, out, key):
        return self.value(out, key).split(" ", 1)[0]

    def verdict(self, *args, **kw):
        out = self.status(*args, **kw)
        return self.kind(out, "document"), self.kind(out, "brief-review")

    def add_advice(self, advice_id, tail=""):
        def edit(text):
            text = text.replace("\n## 1. Goal", "- OQ5 [열림] — [참고 · overdesign] 과하다\n\n## 1. Goal", 1)
            return text.replace("\n## 4. External", "- OQ5: [참고 · overdesign] 과하다 (리뷰 %s)%s\n\n## 4. External" % (advice_id, tail), 1)
        return edit

    def add_risk(self, advice_id):
        return lambda t: t.replace("\n## 6. 사용자 원문", "- 위험 K3 — 리뷰 참고 | [overdesign] #2-제약 — 과하다 (리뷰 %s)\n\n## 6. 사용자 원문" % advice_id, 1)

    def drop_section(self, head):
        def edit(text):
            a = text.index("\n" + head) + 1
            return text[:a] + text[text.index("\n## ", a) + 1:]
        return edit

    def tree(self):
        """레포의 모든 것 — 종류 · 바이트 · 고친 시각(git 자신의 폴더는 뺀다)."""
        out = {}
        for top, dirs, files in os.walk(str(self.repo)):
            if ".git" in dirs:
                dirs.remove(".git")
            for name in dirs + files:
                p = os.path.join(top, name)
                st = os.lstat(p)
                data = Path(p).read_bytes() if name in files and not os.path.islink(p) else None
                out[os.path.relpath(p, str(self.repo))] = (st.st_mode, st.st_mtime_ns, data)
        return out

    def mark(self, owner):
        (self.ledger / "reviewing-by").write_text(owner + "\n", encoding="utf-8")


class StatusTest(Base):
    def test_document_and_verdict(self):
        cases = [
            ("그대로", lambda t: t, "SAME", "READY"),
            ("확정 표시만", lambda t: t.replace("provisional **C1**", "confirmed **C1**"), "ALLOWED", "READY"),
            ("머리까지 확정", lambda t: t.replace("provisional", "confirmed").replace(SENTINEL, ""), "ALLOWED", "READY"),
            ("원장에 있는 참고 줄", self.add_advice(self.advice_id), "ALLOWED", "READY"),
            ("원장에 있는 위험 줄", self.add_risk(self.advice_id), "ALLOWED", "READY"),
            ("참고 줄과 확정 표시", lambda t: self.add_risk(self.advice_ids[1])(self.add_advice(self.advice_id)(
                t.replace("provisional **C1**", "confirmed **C1**"))), "ALLOWED", "READY"),
            ("풀어 쓴 참고 줄", lambda t: self.add_advice(self.advice_id)(t).replace("과하다 (리뷰", "과하다. 줄이는 길도 있다 (리뷰"), "ALLOWED", "READY"),
            ("번호 없는 위험 줄", lambda t: self.add_risk(self.advice_id)(t).replace("위험 K3 —", "위험 —"), "ALLOWED", "READY"),
            ("원장의 id 를 단 다른 줄", lambda t: t.replace("\n## 6. 사용자 원문", "- 검토 — 새로 적은 사실 (리뷰 %s)\n\n## 6. 사용자 원문" % self.advice_id, 1),
             "CHANGED", "RERUN"),
            ("분류가 다른 참고 줄", lambda t: self.add_advice(self.advice_id)(t).replace("[참고 · overdesign]", "[참고 · direction]"), "CHANGED", "RERUN"),
            ("참고 꼴로 있는 번호를 가로챔", lambda t: t.replace("\n## 4. External", "- OQ1: [참고 · overdesign] 새 글 (리뷰 %s)\n\n## 4. External" % self.advice_id, 1),
             "CHANGED", "RERUN"),
            ("짝 §0 줄의 분류가 다름", lambda t: self.add_advice(self.advice_id)(t).replace("[열림] — [참고 · overdesign]", "[열림] — [참고 · direction]"), "CHANGED", "RERUN"),
            ("같은 id 의 참고 줄 둘", lambda t: self.add_risk(self.advice_id)(self.add_advice(self.advice_id)(t)), "CHANGED", "RERUN"),
            ("원장에 없는 id 의 참고 줄", self.add_advice("ffffffff#r9.9"), "CHANGED", "RERUN"),
            ("원장에 없는 id 의 위험 줄", self.add_risk("ffffffff#r9.9"), "CHANGED", "RERUN"),
            ("id 뒤에 글이 더 있음", self.add_advice(self.advice_id, " 그리고 새 결정"), "CHANGED", "RERUN"),
            ("참고 줄이 §4 에 있음", lambda t: t.replace("\n## 5. 기각", "- 새 줄 (리뷰 %s)\n\n## 5. 기각" % self.advice_id, 1), "CHANGED", "RERUN"),
            ("짝 없는 §0 줄", lambda t: t.replace("\n## 1. Goal", "- OQ5 [열림] — 새 결정\n\n## 1. Goal", 1), "CHANGED", "RERUN"),
            ("참고 줄이 있는 번호를 가로챔", lambda t: t.replace("\n## 4. External", "- OQ1: 새 글 (리뷰 %s)\n\n## 4. External" % self.advice_id, 1),
             "CHANGED", "RERUN"),
            ("확정하며 글도 고침", lambda t: t.replace("provisional **C1** — ", "confirmed **C1** — 새 "), "CHANGED", "RERUN"),
            ("§5 에 확정 꼴 줄", lambda t: t.replace("\n## 6. 사용자 원문", "- 🗣 confirmed **C9** — 새 글\n\n## 6. 사용자 원문", 1), "CHANGED", "RERUN"),
            ("절을 지움", self.drop_section("## 5."), "CHANGED", "RERUN"),
            ("절을 더함", lambda t: t.replace("\n## 7. Next", "\n### 새 절\n\n글\n\n## 7. Next", 1), "CHANGED", "RERUN"),
            ("절의 차례를 바꿈", lambda t: t.replace("## 3. Open Questions", "@@").replace("## 4. External Landscape", "## 3. Open Questions")
             .replace("@@", "## 4. External Landscape"), "CHANGED", "RERUN"),
            ("줄 끝만 CRLF", lambda t: t.replace("\n", "\r\n"), "SAME", "READY"),
        ]
        for name, edit, document, verdict in cases:
            with self.subTest(name):
                text = edit(self.reviewed_text)
                self.assertEqual(text == self.reviewed_text, name == "그대로", "시험 고침이 글을 바꾸지 않았다")
                self.payload.write_bytes(text.encode("utf-8"))
                self.assertEqual(self.verdict(), (document, verdict))

    def test_one_of_the_two_was_already_reviewed(self):
        confirm = lambda t: t.replace("provisional **C1**", "confirmed **C1**")
        for name, first, second in (("참고 줄", self.add_advice(self.advice_id), confirm), ("확정 표시", confirm, self.add_advice(self.advice_id))):
            with self.subTest(name):
                self.put(self.template)
                text = first(self.reviewed_text)
                self.payload.write_text(text, encoding="utf-8")
                self.round(EMPTY_CRITIC)
                self.assertEqual(self.value(self.status(), "document"), "SAME")
                self.assertEqual(self.value(self.status(second(text)), "document"), "ALLOWED")

    def test_later_advice_after_a_reviewed_one(self):
        """앞 참고 줄이 든 글을 리뷰받은 뒤 참고 줄만 더한 것 — 이미 리뷰받은 줄은 빼지 않고 견준다."""
        one = self.add_advice(self.advice_ids[0])(self.reviewed_text)
        self.payload.write_text(one, encoding="utf-8")
        self.round(EMPTY_CRITIC)
        for name, text, want in (("새 참고 줄", self.add_risk(self.advice_ids[1])(one), "ALLOWED"),
                                 ("리뷰받은 참고 줄을 뺌", self.reviewed_text, "CHANGED"),
                                 ("원장에 없는 id", self.add_risk("ffffffff#r9.9")(one), "CHANGED")):
            with self.subTest(name):
                self.assertEqual(self.kind(self.status(text), "document"), want)

    def test_later_confirmation_after_a_reviewed_one(self):
        two = self.reviewed_text.replace("- 🗣 provisional **C1**", "- ☑ provisional **C8** — 새 제약\n- 🗣 provisional **C1**", 1)
        for mark in ("☑", "☑\ufe0f"):
            with self.subTest(mark):
                self.put(self.template)
                text = two.replace("provisional **C1**", "confirmed **C1**").replace("☑", mark)
                self.payload.write_text(text, encoding="utf-8")
                self.round(EMPTY_CRITIC)
                self.assertEqual(self.kind(self.status(text.replace("provisional **C8**", "confirmed **C8**")), "document"), "ALLOWED")

    def test_later_confirmation_in_a_long_section(self):
        rows = "".join("- ☑ confirmed **N%d** — 제약 %d\n" % (n, n) for n in range(30))
        text = self.reviewed_text.replace("- 🗣 provisional **C1**", rows + "- 🗣 provisional **C1**", 1)
        self.payload.write_text(text, encoding="utf-8")
        self.round(EMPTY_CRITIC)
        self.assertEqual(self.kind(self.status(text.replace("provisional **C1**", "confirmed **C1**")), "document"), "ALLOWED")
        changed = text.replace("provisional **C1**", "confirmed **C1**").replace("제약 7\n", "다른 제약 7\n")
        self.assertEqual(self.kind(self.status(changed), "document"), "CHANGED")

    def test_fence_lines_are_not_reverted(self):
        fence = "\n```\n- 🗣 confirmed **C1** — 보기\n```\n"
        text = self.reviewed_text.replace("\n## 3. Open", fence + "\n## 3. Open", 1)
        self.assertEqual(self.verdict(text), ("CHANGED", "RERUN"))

    def test_changed_names_the_sections(self):
        out = self.status(self.reviewed_text.replace("캐시 전략 → 근거 RC3\n- OQ4 [해결 ⟨S1⟩]:", "캐시 → 근거 RC3\n- OQ4 [해결 ⟨S1⟩]:"))
        self.assertRegex(self.value(out, "document"), r"^CHANGED .*3\. Open Questions")
        self.assertNotIn("2. 제약", self.value(out, "document"))

    def test_status_writes_nothing(self):
        for owner in (None, MINE, OTHER):
            with self.subTest(owner=owner):
                self.put(self.template)
                if owner:
                    self.mark(owner)
                before = self.tree()
                self.status()
                self.assertEqual(self.tree(), before)

    def test_no_ledger(self):
        self.put(self.base / "bare")
        before = self.tree()
        out = self.status()
        self.assertEqual((self.value(out, "marker"), self.kind(out, "document"), self.kind(out, "brief-review")), ("NONE", "UNKNOWN", "RERUN"))
        self.assertEqual(self.tree(), before)

    def test_ledger_of_another_review(self):
        """같은 문서라도 다른 프로필로 돈 리뷰, 이 문서의 자리에 놓인 다른 문서의 원장은 brief 리뷰를 마친 것이 아니다."""
        other = self.payload.with_name("2026-01-01-u-context.md")
        shutil.copyfile(str(self.payload), str(other))
        for name, doc, profile in (("다른 프로필", self.payload, PROFILE.parent / "design-doc.md"), ("다른 문서", other, PROFILE)):
            with self.subTest(name):
                shutil.rmtree(str(self.ledger))
                self.ledger.mkdir(parents=True)
                self.engine("docreview_state.py", "init", "--state-dir", str(self.ledger), "--doc", str(doc), "--profile", str(profile))
                self.engine("docreview_state.py", "begin-round", "--state-dir", str(self.ledger))
                self.assertEqual(self.verdict(), ("UNKNOWN", "RERUN"))
                self.assertEqual(self.run_resume("missing", "--payload", str(self.payload)).returncode, 1)

    def test_git_answers_only_half(self):
        """작업 트리는 답하고 공용 폴더는 답하지 않는 git — 원장이 없는 자리를 보고 「표지가 없다」 고 하지 않는다."""
        fake = self.base / "fake-git"
        fake.mkdir(exist_ok=True)
        (fake / "git").write_text('#!/bin/sh\ncase "$*" in *--git-common-dir*) exit 1 ;; esac\nexec "%s" "$@"\n' % shutil.which("git"), encoding="utf-8")
        (fake / "git").chmod(0o755)
        self.mark(OTHER)
        self.assertEqual(self.kind(self.status(), "marker"), "OTHER", "전제")
        cp = subprocess.run([sys.executable, str(SCRIPTS / "brief_resume.py"), "status", "--payload", str(self.payload), "--session", MINE],
                            capture_output=True, text=True, encoding="utf-8", timeout=60, cwd=str(self.repo),
                            env=dict(env_for(MINE), PATH=str(fake) + os.pathsep + os.environ["PATH"]))
        self.assertEqual((cp.returncode, self.kind(cp.stdout, "marker"), self.kind(cp.stdout, "brief-review")), (0, "UNKNOWN", "RERUN"), cp.stderr)

    def test_broken_ledger(self):
        f = self.ledger / "docreview-state.md"
        for name, data in (("잘림", f.read_bytes()[:200]), ("빔", b""), ("UTF-8 아님", b"---\n\xff\xfe\n---\n"),
                           ("값을 고침", f.read_bytes().replace("round: 1".encode(), "round: 2".encode(), 1))):
            with self.subTest(name):
                self.put(self.template)
                f.write_bytes(data)
                before = self.tree()
                self.assertEqual(self.verdict(), ("UNKNOWN", "RERUN"))
                self.assertEqual(self.tree(), before)

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한을 지난다")
    def test_unreadable_ledger_folder(self):
        for target in (self.ledger, self.ledger.parent):
            with self.subTest(str(target.name)):
                os.chmod(str(target), 0)
                try:
                    out = self.status()
                finally:
                    os.chmod(str(target), 0o755)
                self.assertEqual((self.kind(out, "marker"), self.kind(out, "document"), self.kind(out, "brief-review")), ("UNKNOWN", "UNKNOWN", "RERUN"))
                self.assertNotEqual(self.value(out, "brief-review"), self.absent_reason(), "읽지 못한 것을 없는 것과 같은 말로 냈다")

    def absent_reason(self):
        self.put(self.base / "bare")
        try:
            return self.value(self.status(), "brief-review")
        finally:
            self.put(self.template)

    def test_linked_ledger_folder(self):
        moved = self.base / "moved"
        self.addCleanup(shutil.rmtree, str(moved), True)
        shutil.move(str(self.ledger), str(moved))
        os.symlink(str(moved), str(self.ledger))
        out = self.status()
        self.assertEqual((self.kind(out, "marker"), self.kind(out, "document"), self.kind(out, "brief-review")), ("UNKNOWN", "UNKNOWN", "RERUN"))

    def test_unreadable_payload(self):
        self.payload.write_bytes(b"\xff\xfe")
        self.assertEqual(self.verdict(), ("UNKNOWN", "RERUN"))
        self.payload.unlink()
        self.assertEqual(self.verdict(), ("UNKNOWN", "RERUN"))

    def test_round_not_finished(self):
        self.put(self.base / "bare")
        self.ledger.mkdir(parents=True)
        self.engine("docreview_state.py", "init", "--state-dir", str(self.ledger), "--doc", str(self.payload), "--profile", str(PROFILE))
        self.assertEqual(self.verdict()[1], "RERUN", "라운드를 열지 않은 원장")
        self.begin()
        self.assertEqual(self.verdict()[1], "RERUN", "라운드를 시작만 한 원장")
        self.prepare(EMPTY_CRITIC)
        self.assertEqual(self.verdict()[1], "RERUN", "재비판을 받기 전에 끊긴 원장")

    def reach_cap(self):
        for _ in range(2):
            self.round(EMPTY_CRITIC)

    def test_cap(self):
        self.reach_cap()
        self.assertEqual(self.verdict(), ("SAME", "ASK"))
        self.assertEqual(self.verdict(self.reviewed_text.replace("진짜 목표다", "목표다")), ("CHANGED", "RERUN"))

    def fresh_round(self, critic):
        self.put(self.base / "bare")
        self.ledger.mkdir(parents=True)
        self.engine("docreview_state.py", "init", "--state-dir", str(self.ledger), "--doc", str(self.payload), "--profile", str(PROFILE))
        self.round(critic)
        return json.loads(self.engine("docreview_state.py", "gate", "--state-dir", str(self.ledger)))

    def test_two_stage_before_the_cap(self):
        critic = ASK_CRITIC % ("", "ask")
        critic = critic.replace("disposition: ask", "disposition: decide", 1).replace("category: ambiguity", "category: direction", 1)
        self.fresh_round(critic)
        self.round(critic)
        g = json.loads(self.engine("docreview_state.py", "gate", "--state-dir", str(self.ledger)))
        self.assertEqual((g["two_stage"], g["cap_reached"]), (True, False), "전제: 상한 전에 승인 질문이 두 단계다")
        self.assertEqual(self.verdict(), ("SAME", "ASK"))

    def test_unanswered_question_is_not_ready(self):
        g = self.fresh_round(ASK_CRITIC % ("  blocks: [c2]\n", "fix"))
        self.assertEqual((g["approval_gate_open"], g["two_stage"], g["round_gate_needed"], len(g["blocking_ask_open"]), len(g["held_fix"])),
                         (True, False, True, 1, 1), "전제: 엔진은 승인 질문을 열어 두고도 전제 질문을 기다린다")
        self.assertEqual(self.verdict(), ("SAME", "RERUN"))
        self.engine("docreview_state.py", "ask", "--state-dir", str(self.ledger), "--id", g["blocking_ask_open"][0], "--answered")
        self.assertEqual(self.verdict(), ("SAME", "RERUN"), "답은 받았고 그 답을 기다리던 수정이 남았다")
        for _ in range(2):
            self.round(EMPTY_CRITIC)
        self.assertEqual(self.verdict()[1], "ASK", "상한에 닿으면 승인 질문의 1단계가 열린 것을 함께 묻는다")

    def test_unanswered_question_at_the_cap(self):
        self.fresh_round(ASK_CRITIC % ("  blocks: [c2]\n", "fix"))
        for _ in range(2):
            self.round(EMPTY_CRITIC)
        g = json.loads(self.engine("docreview_state.py", "gate", "--state-dir", str(self.ledger)))
        self.assertEqual((g["cap_reached"], g["round_gate_needed"]), (True, True), "전제")
        self.assertEqual(self.verdict(), ("SAME", "ASK"))

    def test_question_nothing_waits_for_is_ready(self):
        g = self.fresh_round(ASK_CRITIC % ("", "ask"))
        self.assertEqual((g["round_gate_needed"], len(g["ask_open"])), (False, 2), "전제: 기다리는 수정이 없는 질문은 라운드에서 묻지 않는다")
        self.assertEqual(self.verdict(), ("SAME", "READY"))

    def test_marker(self):
        for data, want in ((MINE + "\n", "MINE"), (OTHER + "\n", "OTHER " + OTHER)):
            with self.subTest(want):
                (self.ledger / "reviewing-by").write_text(data, encoding="utf-8")
                self.assertEqual(self.value(self.status(), "marker"), want)
        for data in ("", "두 줄\n이다\n", "sess-aaaa1111\nsess-bbbb2222\n", "\x1b[31m빨강\n"):
            with self.subTest(repr(data)):
                (self.ledger / "reviewing-by").write_text(data, encoding="utf-8")
                out = self.status()
                self.assertEqual(self.kind(out, "marker"), "OTHER")
                self.assertNotIn("\x1b", out)
        (self.ledger / "reviewing-by").unlink()
        self.assertEqual(self.value(self.status(), "marker"), "NONE")
        os.symlink(str(self.payload), str(self.ledger / "reviewing-by"))
        self.assertEqual(self.kind(self.status(), "marker"), "UNKNOWN")

    def test_marker_without_a_session(self):
        self.mark(OTHER)
        self.assertEqual(self.kind(self.status(session=""), "marker"), "UNKNOWN")
        (self.ledger / "reviewing-by").unlink()
        self.assertEqual(self.value(self.status(session=""), "marker"), "NONE")

    def test_bad_calls_exit_2(self):
        before = self.tree()
        for args in ((), ("status",), ("status", "--payload", str(self.payload)), ("status", "--payload", "상대.md", "--session", MINE),
                     ("takeover", "--payload", str(self.payload), "--session", ""), ("없는-명령",), ("missing",)):
            with self.subTest(args):
                self.assertEqual(self.run_resume(*args).returncode, 2)
        self.assertEqual(self.tree(), before)


class LinkedPayloadTest(Base):
    def test_payload_through_a_link(self):
        (self.repo / "docs" / "alias").symlink_to("contexts")
        alias = str(self.repo / "docs" / "alias" / self.payload.name)
        cp = self.run_resume("status", "--payload", alias, "--session", MINE)
        self.assertEqual((self.kind(cp.stdout, "document"), self.kind(cp.stdout, "brief-review")), ("UNKNOWN", "RERUN"), cp.stdout)
        self.assertIn("링크를 거친다", cp.stdout)
        before = self.tree()
        self.assertEqual(self.run_resume("takeover", "--payload", alias, "--session", MINE).returncode, 2)
        self.assertEqual(self.run_resume("missing", "--payload", alias).returncode, 1)
        self.assertEqual(self.tree(), before)


class TakeoverTest(Base):
    def test_takeover(self):
        self.mark(OTHER)
        cp = self.run_resume("takeover", "--payload", str(self.payload), "--session", MINE)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertIn(OTHER, cp.stdout)
        self.assertEqual(self.value(self.status(), "marker"), "MINE")

    def test_takeover_without_a_ledger(self):
        self.put(self.base / "bare")
        before = self.tree()
        self.assertEqual(self.run_resume("takeover", "--payload", str(self.payload), "--session", MINE).returncode, 2)
        self.assertEqual(self.tree(), before)


class MissingTest(Base):
    def missing(self, text=None):
        if text is not None:
            self.payload.write_text(text, encoding="utf-8")
        cp = self.run_resume("missing", "--payload", str(self.payload))
        self.assertEqual(cp.returncode, 0, cp.stderr)
        return [it["id"] for it in json.loads(cp.stdout)]

    def test_missing(self):
        self.assertEqual(self.missing(), self.advice_ids)
        self.engine("docreview_state.py", "advice", "--state-dir", str(self.ledger), "--render", "--where", "brief")
        self.assertEqual(self.missing(), self.advice_ids, "이미 보인 항목이 빠졌다")
        one = self.add_advice(self.advice_id)(self.reviewed_text)
        self.assertEqual(self.missing(one), self.advice_ids[1:])
        self.assertEqual(self.missing(self.add_risk(self.advice_ids[1])(one)), [])

    def test_only_question_and_risk_lines_carry_an_item(self):
        tag = "(리뷰 %s)" % self.advice_id
        for name, line, before, missing in (
                ("위험에서 올린 질문", "- OQ5: 캐시를 나눌까 " + tag, "## 4. External", False),
                ("답을 받아 닫은 질문", "- OQ5 [해결 ⟨S1⟩]: [참고 · overdesign] 과하다 %s — 해결: 줄인다" % tag, "## 4. External", False),
                ("§3 의 질문이 아닌 줄", "- 검토 — 새 사실 " + tag, "## 4. External", True),
                ("§5 의 다른 줄", "- 검토 — 새 사실 " + tag, "## 6. 사용자 원문", True),
                ("다른 절의 질문 꼴", "- OQ5: 캐시를 나눌까 " + tag, "## 6. 사용자 원문", True)):
            with self.subTest(name):
                self.assertIn("\n" + before, self.reviewed_text)
                got = self.missing(self.reviewed_text.replace("\n" + before, line + "\n\n" + before, 1))
                self.assertEqual(self.advice_id in got, missing)

    def test_unreadable_is_not_an_empty_list(self):
        self.payload.write_bytes(b"\xff")
        cp = self.run_resume("missing", "--payload", str(self.payload))
        self.assertNotEqual(cp.returncode, 0)
        self.assertEqual(cp.stdout, "")


class GateLinesTest(Base):
    def lines(self, *args, session=MINE):
        return subprocess.run(["/bin/bash", str(SCRIPTS / "brief_gate_lines.sh"), *(args or (str(self.payload),))], capture_output=True, timeout=120,
                              cwd=str(self.repo), env=env_for(session))

    def test_gate_lines(self):
        warned = STATE.replace("brief_review_degradations: []",
                               "brief_review_degradations:\n  - component: codex\n    reason: \"한도에 걸렸다\"\n    affected_axis: all\n"
                               "    verification_status: unavailable")
        self.state.write_text(warned, encoding="utf-8")
        (self.ledger / "brief-degrade-fallback.txt").write_text("- (state 기록 실패) component=critic\n", encoding="utf-8")
        ledger = (self.ledger / "docreview-state.md").read_bytes()
        cp = self.lines()
        out = cp.stdout.decode("utf-8")
        self.assertEqual(cp.returncode, 0, cp.stderr.decode("utf-8"))
        gate = self.ledger / "gate-r1.md"
        self.assertIn("리뷰 1라운드", out)
        self.assertIn("gate-r1.md", out)
        short = self.engine("brief_review_state.py", "short", str(self.state), "--fallback-file", str(self.ledger / "brief-degrade-fallback.txt"))
        self.assertTrue(short.strip())
        self.assertIn(short.strip(), out)
        written = gate.read_text(encoding="utf-8")
        self.assertIn("## 다른 채널의 경고", written)
        self.assertIn("한도에 걸렸다", written)
        self.assertIn("(state 기록 실패) component=critic", written)
        self.assertEqual((self.ledger / "reviewing-by").read_text(encoding="utf-8"), MINE + "\n", "표지를 잡은 채 끝나야 한다")
        self.assertEqual((self.ledger / "docreview-state.md").read_bytes(), ledger)

    def test_broken_ledger_is_not_a_success(self):
        f = self.ledger / "docreview-state.md"
        f.write_bytes(f.read_bytes()[:200])
        self.assertNotEqual(self.lines().returncode, 0)

    def lines_or_kill(self, **env):
        """읽다가 멈추면 이 시험이 띄운 프로세스 묶음째 끊고 실패한다 — 셸만 끊으면 그 자식이 파이프를 쥐고 남는다."""
        p = subprocess.Popen(["/bin/bash", str(SCRIPTS / "brief_gate_lines.sh"), str(self.payload)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, cwd=str(self.repo), env=dict(env_for(MINE), **env), start_new_session=True)
        try:
            out, err = p.communicate(timeout=30)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            p.communicate()
            self.fail("30초 안에 끝나지 않았다")
        return p.returncode, out.decode("utf-8"), err.decode("utf-8")

    def test_fallback_that_is_not_a_plain_file(self):
        outside = self.base / "outside.txt"
        outside.write_text("바깥의 비밀\n", encoding="utf-8")
        tmp = self.base / "tmp"
        tmp.mkdir(exist_ok=True)
        moved = tmp / ("brief-degrade-fallback.%s.txt" % MINE)
        spot = self.ledger / "brief-degrade-fallback.txt"
        cases = (("레포 밖을 가리키는 링크", lambda: spot.symlink_to(outside)), ("끊긴 링크", lambda: spot.symlink_to(self.base / "없음")),
                 ("FIFO", lambda: os.mkfifo(str(spot))), ("폴더", spot.mkdir))
        for name, spoil in cases:
            for elsewhere in ("없음", "보통 파일", "링크"):
                with self.subTest(name, 임시_폴더의_파일=elsewhere):
                    self.put(self.template)
                    moved.unlink(missing_ok=True)
                    if elsewhere == "보통 파일":
                        moved.write_text("- (state 기록 실패) 임시 폴더의 줄\n", encoding="utf-8")
                    elif elsewhere == "링크":
                        moved.symlink_to(outside)
                    spoil()
                    rc, out, err = self.lines_or_kill(TMPDIR=str(tmp))
                    self.assertEqual(rc, 0, err)
                    written = (self.ledger / "gate-r1.md").read_text(encoding="utf-8")
                    self.assertNotIn("바깥의 비밀", out + written)
                    self.assertIn("brief-degrade-fallback.txt", out)
                    self.assertIn("brief-degrade-fallback.txt", written)
                    self.assertEqual("임시 폴더의 줄" in written, elsewhere == "보통 파일")
                    self.assertEqual("기록 못 한 경고 1" in out, elsewhere == "보통 파일", out)
                    self.assertIn("다른 세션이 임시 폴더에 모은 경고가 있었는지는 확인하지 못했다", out)
        self.assertEqual(outside.read_text(encoding="utf-8"), "바깥의 비밀\n")

    def test_linked_or_odd_paths_are_not_read(self):
        def link(path):
            def do():
                kept = self.base / "kept"
                shutil.copyfile(str(path), str(kept))
                path.unlink()
                path.symlink_to(kept)
            return do

        def fifo():
            self.state.unlink()
            os.mkfifo(str(self.state))
        for name, spoil in (("결과 문서", link(self.payload)), ("audit", link(self.audit)), ("상태 파일", link(self.state)),
                            ("원장", link(self.ledger / "docreview-state.md")), ("상태 파일이 FIFO", fifo)):
            with self.subTest(name):
                self.put(self.template)
                spoil()
                names = sorted(p.name for p in self.ledger.iterdir())
                rc, out, err = self.lines_or_kill()
                self.assertEqual(rc, 3, out + err)
                self.assertEqual(len(out.splitlines()), 1, out)
                self.assertEqual(sorted(p.name for p in self.ledger.iterdir()), names, "표지나 전문 파일을 썼다")

    def test_no_warning(self):
        cp = self.lines()
        self.assertEqual(cp.returncode, 0, cp.stderr.decode("utf-8"))
        self.assertNotIn("## 다른 채널의 경고", (self.ledger / "gate-r1.md").read_text(encoding="utf-8"))

    def test_foreign_marker(self):
        self.mark(OTHER)
        (self.ledger / "gate-r1.md").write_text("옛 글\n", encoding="utf-8")
        before = self.tree()
        cp = self.lines()
        self.assertEqual(self.tree(), before)
        self.assertNotEqual(cp.returncode, 0)
        out = cp.stdout.decode("utf-8")
        self.assertEqual(len(out.splitlines()), 1, out)
        self.assertIn(OTHER, out)

    def test_nothing_to_read(self):
        self.put(self.base / "bare")
        before = self.tree()
        cp = self.lines()
        self.assertNotEqual(cp.returncode, 0)
        self.assertIn("[spec-distill]", cp.stdout.decode("utf-8"))
        self.assertEqual(self.tree(), before)

    def test_no_session(self):
        before = self.tree()
        cp = self.lines(session="")
        self.assertNotEqual(cp.returncode, 0)
        self.assertEqual(self.tree(), before)

    def test_unreadable_state_file_is_said(self):
        for name, spoil in (("값이 목록이 아님", lambda: self.state.write_text(STATE.replace("degradations: []", "degradations: null"), encoding="utf-8")),
                            ("파일 없음", self.state.unlink)):
            with self.subTest(name):
                self.put(self.template)
                spoil()
                cp = self.lines()
                self.assertEqual(cp.returncode, 0, cp.stderr.decode("utf-8"))
                self.assertIn("알 수 없음", cp.stdout.decode("utf-8"))
                self.assertIn("판독 불가", (self.ledger / "gate-r1.md").read_text(encoding="utf-8"))

    def test_bad_arguments(self):
        before = self.tree()
        for args in (("",), ("상대.md",), (str(self.payload), "둘")):
            with self.subTest(args):
                cp = self.lines(*args)
                self.assertEqual(cp.returncode, 2)
                self.assertIn("인자 오류", (cp.stdout + cp.stderr).decode("utf-8"))
        self.assertEqual(self.tree(), before)


class FenceTest(Base):
    """글의 펜스를 자리표만 채워 bash 와 zsh 로 돌린다 — 경로의 작은따옴표 · `$` · 빈칸이 셸로 새지 않는다."""
    REFS = SD / "skills" / "context-build" / "references"

    def fence(self, name, needle):
        blocks = [b.split("\n```", 1)[0] for b in (self.REFS / name).read_text(encoding="utf-8").split("```bash\n")[1:]]
        hits = [b for b in blocks if needle in b]
        self.assertEqual(len(hits), 1, "%s 의 %s 펜스" % (name, needle))
        return hits[0]

    def run_fence(self, body, marker, path, spoil=None, after=None):
        self.assertIn("\n%s\n" % marker, body)
        body = body.replace("\n%s\n" % marker, "\n%s\n" % path)
        outs = {}
        for shell in ("bash", "zsh"):
            if not shutil.which(shell):
                print("SKIP: %s 가 없다" % shell)
                continue
            self.put(self.template)
            if spoil:
                spoil()
            cp = subprocess.run([shell, "-c", body], capture_output=True, timeout=120, cwd=str(self.repo),
                                env=dict(env_for(MINE), CLAUDE_PLUGIN_ROOT=str(SD)))
            if after:
                after()
            outs[shell] = (cp.returncode, cp.stdout.decode("utf-8"), cp.stderr.decode("utf-8"))
        self.assertEqual(len({o[:2] for o in outs.values()}), 1, outs)
        return next(iter(outs.values()))

    def test_fences(self):
        ph = "<Step A.5 의 PAYLOAD 절대경로>"
        rc, out, err = self.run_fence(self.fence("finishing-review.md", 'brief_resume.py" status'), ph, self.payload)
        self.assertEqual((rc, out), (0, "marker: NONE\ndocument: SAME\nbrief-review: READY\n"), err)
        rc, out, err = self.run_fence(self.fence("finishing-review.md", "brief_gate_lines.sh"), ph, self.payload)
        self.assertEqual(rc, 0, err)
        self.assertIn("리뷰 1라운드", out)
        rc, out, err = self.run_fence(self.fence("state-file.md", 'check_brief.py" gate'), "<상태 파일 절대경로>", self.state)
        self.assertEqual(rc, 0, err)
        self.assertRegex(out, r"(?ms)^gate-rc: [0-9]+$.*^verbatim-rc: [0-9]+$.*^brief-review: READY$")

    MARKER = 'brief_resume.py" status --payload "${STATE_F'

    def test_asking_about_another_session_changes_nothing(self):
        """다른 세션의 리뷰 표지를 묻기 전에 도는 펜스는 아무것도 쓰지 않는다 — 「그만둠」 이면 앞 세션의 것이 모두 그대로다."""
        seen = {}

        def spoil():
            self.mark(OTHER)
            seen["before"] = self.tree()

        def after():
            self.assertEqual(self.tree(), seen["before"])
        rc, out, err = self.run_fence(self.fence("state-file.md", self.MARKER), "<상태 파일 절대경로>", self.state, spoil, after)
        self.assertEqual((rc, out.splitlines()[0]), (0, "marker: OTHER " + OTHER), err)
        self.assertTrue({p.name for p in (self.payload, self.audit, self.state)} | {"reviewing-by"} <= {Path(p).name for p in seen["before"]}, "전제: 견준 것에 네 파일이 든다")

    def test_taken_over_marker_is_not_asked_again(self):
        ph = "<상태 파일 절대경로>"
        both = self.fence("state-file.md", 'brief_resume.py" takeover').replace("\n%s\n" % ph, "\n%s\n" % self.state) + "\n" \
            + self.fence("finishing-review.md", 'brief_resume.py" status')
        rc, out, err = self.run_fence(both, "<Step A.5 의 PAYLOAD 절대경로>", self.payload, lambda: self.mark(OTHER))
        self.assertEqual((rc, out.splitlines()[-3:]), (0, ["marker: MINE", "document: SAME", "brief-review: READY"]), err)

    def test_another_session_is_asked_about_before_anything_is_written(self):
        text = (self.REFS / "state-file.md").read_text(encoding="utf-8")
        resume = text.split("\n- `context-state: RESUME <경로>`", 1)[1].split("\n- ", 1)[0]
        steps = [resume.index(s) for s in ("`### 마무리 도중에 끊긴 일` 의 1", "`session-changed:", "`state-migration.md`")]
        self.assertEqual(steps, sorted(steps))
        cut = text.split("\n### 마무리 도중에 끊긴 일\n", 1)[1].split("\n### ", 1)[0]
        steps = [cut.index(s) for s in (self.MARKER, 'brief_resume.py" takeover', "**라운드로 돌아갈 일인가.**", 'check_brief.py" gate')]
        self.assertEqual(steps, sorted(steps))

    def test_audit_lines_match_the_template(self):
        """이어 들어온 세션은 이 파일만 읽고 audit 의 줄을 채운다 — 줄의 꼴은 템플릿에서 도출해 견준다."""
        head = "### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)"
        tail = (SD / "templates" / "interview-audit-template.md").read_text(encoding="utf-8").split("\n%s\n" % head, 1)[1]
        want = [ln for ln in tail.split("\n## ", 1)[0].splitlines() if ln.startswith("- ")]
        self.assertEqual(len(want), 4, want)
        section = (self.REFS / "finishing-review.md").read_text(encoding="utf-8").split("### 이어서 들어왔을 때\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn(head, section)
        self.assertEqual([ln.strip() for ln in section.splitlines() if ln.strip() in want], want)

    def test_state_fence_does_not_read_through_links(self):
        outside = self.base / "outside.md"
        outside.write_text("바깥의 비밀\n", encoding="utf-8")
        for path in (self.payload, self.audit, self.state):
            def spoil():
                path.unlink()
                path.symlink_to(outside)
            with self.subTest(path.name):
                rc, out, err = self.run_fence(self.fence("state-file.md", 'check_brief.py" gate'), "<상태 파일 절대경로>", self.state, spoil)
                self.assertNotEqual(rc, 0)
                self.assertNotIn("-rc:", out)
                self.assertIn("링크를 거친다", err)


if __name__ == "__main__":
    unittest.main()
