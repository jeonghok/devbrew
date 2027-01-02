"""R7 §1-4 · §1-7 · §2-5 — interview_state.py (AC3 · AC4 · AC11 · AC12 의 스크립트 쪽)."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from path_charset import need_utf8_paths  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import interview_state  # noqa: E402
from interview_state import FINISHED_BY_BRIEF  # noqa: E402
from state_path import context_finished, finished_value  # noqa: E402

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "interview_state.py"
SID = "sess-aaaa1111"
REJECT_SEED = ("context-state: REJECT {0} (옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. "
               "이미 시작한 일이면 그 상태 파일의 경로로 부른다)")


def run(*args, cwd=None, env_extra=None):
    env = {k: v for k, v in os.environ.items()
           if k not in ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID")}
    env.update(env_extra or {})
    cp = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd, env=env,
                        capture_output=True, text=True, timeout=20)
    return cp.returncode, cp.stdout, cp.stderr


def last(out):
    lines = [l for l in out.splitlines() if l.strip()]
    return lines[-1] if lines else ""


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()
        subprocess.run(["git", "init", "-q"], cwd=self.tmp, check=True)
        self.iv = self.tmp / "docs" / "superpowers" / "interview"      # 옛 의도 폴더 — 옛 꼴 파일의 증인
        self.iv.mkdir(parents=True)
        self.new = self.tmp / "docs" / "superpowers" / "intent"        # 새 의도 폴더
        self.new.mkdir(parents=True)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def put(self, name, typ, extra="", where=None):
        p = (where or self.iv) / name
        p.write_text("---\ntype: %s\n%s---\nbody\n" % (typ, extra), encoding="utf-8")
        return p

    def _outside(self):
        import shutil
        out = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, str(out), True)
        return out


class EntryTest(Base):
    def test_resume_on_state_file(self):
        p = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", "seed: 없음\n")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 0)
        self.assertEqual(last(out), "context-state: RESUME %s" % p)

    def test_newline_in_argument_does_not_make_a_verdict_line(self):
        """거절한 인자의 둘째 줄이 마지막 줄(판결)이 되지 않는다."""
        forged = "context-state: RESUME /evil.state.md"
        seed = self.tmp / ("a\n" + forged[:-len("/evil.state.md")] + "evil.md")
        seed.write_text("---\ntype: intent-seed\n---\n가\n", encoding="utf-8")
        for arg in ("/x\n" + forged, "docs/none.state.md\n" + forged, seed.name):
            with self.subTest(arg=arg):
                rc, out, _ = run("entry", "--arg", arg, "--session", SID, cwd=self.tmp)
                self.assertEqual(rc, 2, out)
                self.assertEqual([l for l in out.splitlines() if l.startswith("context-state: ")], [last(out)])
                self.assertTrue(last(out).startswith("context-state: REJECT "), out)

    def test_unreadable_state_is_not_called_typeless(self):
        p = self.new / "2026-12-09-t-context.state.md"
        p.write_bytes(b"\xff\xfe\x00bad")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (type: 읽지 못함)" % p))
        p.write_text("---\nseed: 없음\n---\n", encoding="utf-8")            # 짝 — 읽었는데 칸이 없다
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (type: 없음)" % p))

    def _state_below(self, top):
        """top 의 의도 폴더에 상태 파일 하나와, 거기서 부를 하위 폴더 — (상태 파일, 하위 폴더)."""
        d = top / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True, exist_ok=True)
        (top / "sub").mkdir()
        return self.put("2026-12-09-t-context.state.md", "context-state", "seed: 없음\n", where=d), top / "sub"

    def test_resume_when_git_refuses(self):
        """git 이 거부하면 하위 폴더에서는 상태 파일이 작업 트리 밖인지 알 수 없다 — 「밖이다」 라고 하지 않는다."""
        p, sub = self._state_below(self.tmp)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=sub)
        self.assertEqual((rc, last(out)), (0, "context-state: RESUME %s" % p))      # 전제 — git 이 되면 이어 간다
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=self.tmp, check=True)
        for arg in (str(p), os.path.relpath(str(p), str(sub))):
            with self.subTest(arg=arg):
                rc, out, _ = run("entry", "--arg", arg, "--session", SID, cwd=sub)
                self.assertEqual(rc, 2, out)
                self.assertTrue(last(out).startswith(
                    "context-state: REJECT %s (작업 트리를 확인하지 못했다 — " % arg), last(out))
                self.assertIn("Expected git repo version", last(out))
                self.assertNotIn("작업 트리 밖이다", out)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: RESUME %s" % p))      # 짝 — 루트에서는 지금처럼 이어 간다
        good, _rec = self._git_repo_with_record()
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=good)
        self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (작업 트리 밖이다)" % p))   # 짝 — 지금 작업 트리를 확인했으면 밖이 맞다

    def test_resume_outside_git_says_outside(self):
        """짝 — 저장소가 아니라는 답이면 지금처럼 「작업 트리 밖이다」 다."""
        p, sub = self._state_below(self._outside())
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=sub)
        self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (작업 트리 밖이다)" % p))

    def test_linked_state_file_is_called_a_link(self):
        """상태 파일 자신이 링크라는 것은 git 과 상관없이 확인한 사실이다 — git 이 거부해도 그 까닭을 낸다."""
        far = self._outside()
        real = self.put("2026-12-09-r-context.state.md", "context-state", "seed: 없음\n", where=far)
        refused, plain = self._outside(), self._outside()
        subprocess.run(["git", "init", "-q"], cwd=refused, check=True)
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=refused, check=True)
        for name, top in (("git 거부", refused), ("저장소 아님", plain)):
            with self.subTest(name):
                link = top / "2026-12-09-t-context.state.md"
                os.symlink(str(real), str(link))
                rc, out, err = run("entry", "--arg", str(link), "--session", SID, cwd=top)
                self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (링크를 거친다 (%s))" % (link, link.name)))
                self.assertNotIn(str(far), out + err)

    def _refusing_folder_behind_link(self):
        """레포 밖에 git 이 거부하는 폴더(`wt`)를 만들고 그 위 폴더를 낸다. 링크는 부르는 쪽이 만든다.

        git 의 말에 그 폴더의 실제 경로가 들어 있어, 링크를 거친 쪽이 그대로 내면 안 된다."""
        bad = self._outside()
        (bad / "wt").mkdir()
        (bad / "wt" / ".git").write_text("깨진 연결\n", encoding="utf-8")
        said = subprocess.run(["git", "rev-parse"], cwd=bad / "wt", capture_output=True, text=True,
                              env=dict(os.environ, LC_ALL="C")).stderr
        self.assertIn(str(bad), said, "전제: git 의 말에 링크 너머의 경로가 들어 있다")
        return bad

    def test_linked_folder_shows_no_outside_path(self):
        """상태 파일 · 기록의 폴더가 링크를 거쳐 git 이 거부하는 폴더로 가도 그 폴더의 실제 경로를 내지 않는다."""
        bad, plain = self._refusing_folder_behind_link(), self._outside()
        state = self.put("2026-12-09-t-context.state.md", "context-state", where=bad / "wt")
        record = self.put("2026-12-09-t-intent.md", "intent-record", where=bad / "wt")
        for cwd in (self.tmp, plain):
            os.symlink(str(bad / "wt"), str(cwd / "lnk"))
            for name in (state.name, record.name):
                with self.subTest(cwd="git" if cwd == self.tmp else "git 아님", name=name):
                    arg = cwd / "lnk" / name
                    rc, out, err = run("entry", "--arg", str(arg), "--session", SID, cwd=cwd)
                    self.assertEqual(rc, 2, out)
                    self.assertTrue(last(out).startswith("context-state: REJECT %s (" % arg), last(out))
                    self.assertIn("링크를 거친다", last(out))
                    self.assertNotIn(str(bad), out + err)

    def test_resume_refuses_linked_state_file(self):
        out = self._outside()
        real = out / "2026-10-15-x-interview.state.md"
        real.write_text("---\ntype: interview-state\nseed: 없음\n---\n밖\n", encoding="utf-8")
        link = self.iv / "2026-10-15-x-interview.state.md"
        os.symlink(str(real), str(link))
        rc, out_, _ = run("entry", "--arg", str(link), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out_).startswith("context-state: REJECT %s (" % link), last(out_))

    def test_resume_refuses_linked_interview_dir(self):
        import shutil
        out = self._outside()
        (out / "2026-10-15-x-interview.state.md").write_text(
            "---\ntype: interview-state\nseed: 없음\n---\n밖\n", encoding="utf-8")
        shutil.rmtree(str(self.iv))
        os.symlink(str(out), str(self.iv))
        arg = self.iv / "2026-10-15-x-interview.state.md"
        rc, out_, _ = run("entry", "--arg", str(arg), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out_).startswith("context-state: REJECT "), last(out_))

    def test_resume_refuses_state_file_outside_worktree(self):
        out = self._outside()
        p = out / "2026-10-15-x-interview.state.md"
        p.write_text("---\ntype: interview-state\nseed: 없음\n---\n밖\n", encoding="utf-8")
        rc, out_, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out_).startswith("context-state: REJECT "), last(out_))

    def test_resume_through_linked_cwd_is_allowed(self):
        """양성 대조 — cwd 를 링크로 들어왔을 때(논리 경로 인자) 이어 간다. 출력은 물리 cwd 접두의 절대경로."""
        p = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", "seed: 없음\n")
        lk = self._outside() / "lk"
        os.symlink(str(self.tmp), str(lk))
        arg = lk / p.relative_to(self.tmp)
        rc, out_, _ = run("entry", "--arg", str(arg), "--session", SID, cwd=str(lk), env_extra={"PWD": str(lk)})
        self.assertEqual(rc, 0, out_)
        self.assertEqual(last(out_), "context-state: RESUME %s" % p)

    # ── 짝 brief · audit 의 링크 — 끝낼 때 Write · 엔진 --log-file · degrade 원장 쓰기가 그 링크를 따라간다 ──
    def _sibling_fixture(self):
        st = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", "seed: 없음\n")
        out = self._outside()
        victim = out / "authorized_keys"
        victim.write_text("원본\n", encoding="utf-8")
        return st, out, victim

    def test_resume_with_regular_audit_is_allowed(self):
        """양성 대조 — 짝 audit 가 보통 파일이고 brief 가 아직 없으면 이어 간다."""
        st = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", "seed: 없음\n")
        self.put("2026-10-15-t-brief-interview.audit.md", "interview-audit")
        rc, out, _ = run("entry", "--arg", str(st), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: RESUME %s" % st))

    def test_resume_refuses_linked_audit(self):
        st, _, victim = self._sibling_fixture()
        os.symlink(str(victim), str(self.iv / "2026-10-15-t-brief-interview.audit.md"))
        rc, out, _ = run("entry", "--arg", str(st), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (2026-10-15-t-brief-interview.audit.md: 링크를 거친다" % st),
                        last(out))
        self.assertEqual(victim.read_text(encoding="utf-8"), "원본\n")

    def test_resume_refuses_linked_brief(self):
        st, _, victim = self._sibling_fixture()
        os.symlink(str(victim), str(self.iv / "2026-10-15-t-brief-interview.md"))
        rc, out, _ = run("entry", "--arg", str(st), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (2026-10-15-t-brief-interview.md: 링크를 거친다" % st),
                        last(out))

    def test_resume_refuses_dangling_brief_link(self):
        st, out_dir, _ = self._sibling_fixture()
        os.symlink(str(out_dir / "not-yet.md"), str(self.iv / "2026-10-15-t-brief-interview.md"))
        rc, out, _ = run("entry", "--arg", str(st), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (2026-10-15-t-brief-interview.md: 링크를 거친다" % st),
                        last(out))
        self.assertFalse((out_dir / "not-yet.md").exists())

    def test_resume_refuses_finished_interview(self):
        st = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", "seed: 없음\n")
        self.put("2026-10-15-t-brief-interview.md", "interview-brief")
        rc, out, _ = run("entry", "--arg", str(st), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (2, "context-state: REJECT %s (%s)" % (st, FINISHED_BY_BRIEF)))
        self.assertIn("finished 를 no 한 줄로 두고", FINISHED_BY_BRIEF)

    def _candidate_with_sibling_link(self, name, target):
        rec = self.put("2026-10-15-t-interview.md", "intent-record")
        st = self.put("2026-10-15-t-brief-interview.state.md", "interview-state",
                      "seed: 없음\nintent_record: docs/superpowers/interview/2026-10-15-t-interview.md\n")
        os.symlink(str(target), str(self.iv / name))
        rc, out, err = run("entry", "--arg", str(rec), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 0)
        self.assertNotIn("candidate: %s" % st, out)
        self.assertTrue(last(out).startswith("context-state: NEW-RECORD t-brief "), out)
        self.assertIn("이어 갈 후보에서 뺐다", err)

    def test_candidate_with_linked_audit_is_not_offered(self):
        victim = self._outside() / "authorized_keys"
        victim.write_text("원본\n", encoding="utf-8")
        self._candidate_with_sibling_link("2026-10-15-t-brief-interview.audit.md", victim)
        self.assertEqual(victim.read_text(encoding="utf-8"), "원본\n")

    def test_candidate_with_dangling_brief_link_is_not_offered(self):
        self._candidate_with_sibling_link("2026-10-15-t-brief-interview.md", self._outside() / "not-yet.md")

    def test_candidate_with_linked_brief_is_not_offered(self):
        victim = self._outside() / "b.md"
        victim.write_text("---\ntype: interview-brief\n---\n", encoding="utf-8")
        self._candidate_with_sibling_link("2026-10-15-t-brief-interview.md", victim)

    # ── 옛 seed(`intent-seed` · `interview-seed`) — 시작하지 않는다. 아무 파일도 쓰지 않는다 ──
    def files(self):
        return {str(p): p.read_bytes() for p in self.tmp.rglob("*")
                if ".git" not in p.relative_to(self.tmp).parts and p.is_file()}

    def enter_seed(self, seed, cwd=None):
        before = self.files()
        rc, out, err = run("entry", "--arg", str(seed), "--session", SID, cwd=cwd or self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertEqual(self.files(), before)
        self.assertNotIn("Traceback", err)
        return out, err

    def test_seed_is_refused(self):
        cases = [("intent-seed", "2026-10-15-ab-intent.md", self.new, ""),
                 ("interview-seed", "2026-10-15-ab-interview.md", self.new, ""),
                 ("interview-seed", "2026-10-15-t-interview.md", self.iv, ""),
                 ("intent-seed", "notes.md", self.new, "")]
        for old in ("spec-distill:spec-" "interview", "spec-distill:" "interview"):
            cases.append(("interview-seed", "2026-10-15-t-interview.md", self.iv, "next_phase: %s\n" % old))
        for kind, name, where, extra in cases:
            with self.subTest(kind=kind, name=name, extra=extra):
                seed = self.put(name, kind, extra, where=where)
                out, err = self.enter_seed(seed)
                self.assertEqual(out.strip(), REJECT_SEED.format(seed))
                self.assertEqual(err, "")

    def test_seed_with_unfinished_work_names_it(self):
        """그 seed 로 시작한 끝나지 않은 상태 파일만 앞에 나온다 — 다른 seed · 끝난 일 · 기록으로 시작한 일은 아니다."""
        seed = self.put("2026-10-15-t-interview.md", "interview-seed")
        want = "seed: docs/superpowers/interview/2026-10-15-t-interview.md\n"
        state = self.put("2026-10-15-t-brief-interview.state.md", "interview-state", want)
        self.put("2026-10-15-u-brief-interview.state.md", "interview-state",
                 "seed: docs/superpowers/interview/2026-10-14-u-interview.md\n")
        self.put("2026-10-15-v-brief-interview.state.md", "interview-state", want)
        self.put("2026-10-15-v-brief-interview.md", "interview-brief")
        self.put("2026-10-15-w-brief-context.state.md", "context-state",
                 "seed: 없음\nintent_record: docs/superpowers/interview/2026-10-15-t-interview.md\n", where=self.new)
        out, err = self.enter_seed(seed)
        self.assertEqual(out.splitlines(), ["candidate: %s" % state, REJECT_SEED.format(seed)])
        self.assertEqual(err, "")
        rc, out, _ = run("entry", "--arg", str(state), "--session", SID, cwd=self.tmp)   # 그 경로로 다시 부르면 이어진다
        self.assertEqual((rc, last(out)), (0, "context-state: RESUME %s" % state))

    def test_verdict_lines_survive_non_utf8_locales(self):
        """글자표가 UTF-8 이 아닌 로캘에서도 판결 · 후보 줄이 UTF-8 로 나가고 한글 경로의 바이트가 그대로다 —
        깨지면 판결 없이 파이썬 오류(rc 1)로 끝나 컨텍스트 쌓기가 시작도 거절도 못 한다."""
        repo = self.tmp / "한글 레포"
        d = repo / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        old, older = (self.put("2026-10-15-%s-%s.md" % (t, k), k + "-seed", where=d) for t, k in (("가", "intent"), ("나", "interview")))
        st = self.put("2026-10-15-가-brief-context.state.md", "context-state",
                      "seed: docs/superpowers/intent/2026-10-15-가-intent.md\nfinished: no\n", where=d)
        brief = self.put("2026-10-15-가-brief-context.md", "context-brief", where=d)
        (repo / "기록").mkdir()
        new = self.put("2026-12-09-da-intent.md", "intent-record", where=repo / "기록")
        going = self.put("2026-12-09-라-intent.md", "intent-record", where=d)
        on = self.put("2026-12-09-라-brief-context.state.md", "context-state",
                      "intent_record: docs/superpowers/intent/2026-12-09-라-intent.md\n", where=d)
        leg = repo / ".claude" / "spec-distill" / "sess-legacy1" / "state.local.md"
        leg.parent.mkdir(parents=True)
        leg.write_text("---\nx: 1\n---\n", encoding="utf-8")
        cases = (("옛 seed · 후보", [old], SID, 2, ["candidate: %s" % st, REJECT_SEED.format(old)]),
                 ("더 옛 seed", [older], SID, 2, [REJECT_SEED.format(older)]),
                 ("상태 파일", [st], SID, 0, ["brief: %s" % brief, "session-changed: 없음 -> %s" % SID, "context-state: RESUME %s" % st]),
                 ("새 기록", [new], SID, 0, ["context-state: NEW-RECORD da-brief record=기록/2026-12-09-da-intent.md"]),
                 ("하던 기록", [going], SID, 0, ["candidate: %s" % on, "context-state: ASK"]),
                 ("옛 자리의 기록", [""], "sess-legacy1", 0, ["context-state: LEGACY %s" % leg]))
        base = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
        for loc in ("C", "en_US.ISO8859-1", "ko_KR.eucKR"):
            env = dict(base, LC_ALL=loc, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0")
            enc = subprocess.run([sys.executable, "-c", "import sys; print(sys.stdout.encoding)"], env=env,
                                 capture_output=True, timeout=20).stdout.decode("ascii").strip().lower()
            self.assertNotIn("utf", enc)
            for name, arg, sid, rc, want in cases:
                with self.subTest(loc=loc, name=name):
                    need_utf8_paths(self, loc)
                    cp = subprocess.run([sys.executable, str(SCRIPT), "entry", "--arg", *map(str, arg), "--session", sid],
                                        cwd=repo, env=env, capture_output=True, timeout=20)
                    self.assertEqual((cp.returncode, cp.stdout), (rc, ("\n".join(want) + "\n").encode("utf-8")),
                                     cp.stderr.decode("utf-8", "replace"))

    def _seed_state_everywhere(self, name, *dirs):
        """seed 이름의 상태 파일을 후보가 될 만한 칸 값마다 둔다 — 후보를 찾으면 반드시 하나는 걸린다."""
        n = 0
        for d in dirs:
            for value in ("docs/superpowers/interview/" + name, "docs/superpowers/intent/" + name, name, "없음"):
                n += 1
                (d / ("2026-10-15-c%d-context.state.md" % n)).write_text(
                    "---\ntype: context-state\nseed: %s\n---\n" % value, encoding="utf-8")

    def test_linked_seed_shows_no_outside_path(self):
        outside = self._outside()
        real = outside / "2026-10-15-real-interview.md"
        real.write_text("---\ntype: interview-seed\n---\n밖\n", encoding="utf-8")
        name = "2026-10-15-t-interview.md"
        self._seed_state_everywhere(name, self.iv, outside)
        self._seed_state_everywhere(real.name, self.new)
        seed = self.iv / name
        os.symlink(str(real), str(seed))
        out, err = self.enter_seed(seed)
        self.assertEqual(out.strip(), REJECT_SEED.format(seed))
        self.assertNotIn(str(outside), out + err)
        self.assertNotIn(real.name, out + err)
        self.assertNotIn("candidate:", out)
        self.assertNotIn("없음", err)                       # 「seed 를 없음으로 적는다」 줄이 없다

    def test_seed_in_linked_folder_shows_no_outside_path(self):
        """링크 폴더 너머가 git 이 거부하는 저장소다 — git 의 말에 든 그 폴더의 실제 경로를 내지 않는다."""
        bad = self._refusing_folder_behind_link()
        (bad / "wt" / "2026-10-15-t-interview.md").write_text("---\ntype: interview-seed\n---\n", encoding="utf-8")
        os.symlink(str(bad / "wt"), str(self.tmp / "docs" / "lnk"))
        seed = self.tmp / "docs" / "lnk" / "2026-10-15-t-interview.md"
        out, err = self.enter_seed(seed)
        self.assertEqual(out.strip(), REJECT_SEED.format(seed))
        self.assertNotIn(str(bad), out + err)
        self.assertIn("작업 트리를 확인하지 못해 후보를 찾지 않았다 — ", err)

    def test_seed_in_other_worktree(self):
        w, rec = self._linked_worktree()
        name = "2026-10-15-t-intent.md"
        seed = rec.with_name(name)
        seed.write_text("---\ntype: intent-seed\n---\n", encoding="utf-8")
        self._seed_state_everywhere(name, rec.parent, self.new)
        out, err = self.enter_seed(seed)
        self.assertNotIn("candidate:", out)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (옛 seed 로는 시작하지 않는다 — " % seed), last(out))
        self.assertIn("그 seed 가 있는 작업 트리에서 상태 파일의 경로로 부른다", last(out))
        self.assertEqual(err, "")
        out, _ = self.enter_seed(seed, cwd=w)               # 짝 — 그 작업 트리에서 부르면 후보가 나온다
        self.assertEqual(len([l for l in out.splitlines() if l.startswith("candidate: ")]), 1)
        self.assertEqual(last(out), REJECT_SEED.format(seed))

    def test_seed_in_no_worktree(self):
        """seed 가 어느 작업 트리에도 없으면 있지 않은 작업 트리를 가리키지 않는다. 후보도 찾지 않는다."""
        loose, plain = self._outside(), self._outside()
        name = "2026-10-15-t-intent.md"
        seed = self.put(name, "intent-seed", where=loose)
        self._seed_state_everywhere(name, loose, self.new)
        for label, cwd in (("git 저장소에서", self.tmp), ("git 이 아닌 폴더에서", plain)):
            with self.subTest(cwd=label):
                out, err = self.enter_seed(seed, cwd=cwd)
                self.assertEqual(out.strip(), REJECT_SEED.format(seed))
                self.assertNotIn("후보", err)
        out, _ = self.enter_seed(seed, cwd=loose)           # 양성 대조 — 깔아 둔 상태 파일은 찾으면 나온다
        self.assertEqual(len([l for l in out.splitlines() if l.startswith("candidate: ")]), 1)

    def test_seed_in_worktree_from_non_git_cwd(self):
        """짝 — 지금 폴더가 git 이 아니어도 seed 가 작업 트리 안이면 그 작업 트리를 가리킨다."""
        name = "2026-10-15-t-intent.md"
        seed = self.put(name, "intent-seed", where=self.new)
        self._seed_state_everywhere(name, self.new)
        out, err = self.enter_seed(seed, cwd=self._outside())
        self.assertNotIn("candidate:", out)
        self.assertIn("그 seed 가 있는 작업 트리에서 상태 파일의 경로로 부른다", last(out))
        self.assertNotIn("후보", err)

    def test_seed_when_git_refuses(self):
        name = "2026-10-15-t-intent.md"
        seed = self.put(name, "intent-seed", where=self.new)
        self._seed_state_everywhere(name, self.new)
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=self.tmp, check=True)
        out, err = self.enter_seed(seed)
        self.assertNotIn("candidate:", out)
        self.assertEqual(last(out), REJECT_SEED.format(seed))
        self.assertIn("작업 트리를 확인하지 못해 후보를 찾지 않았다 — ", err)
        self.assertIn("Expected git repo version", err)

    def test_reject_state_named_other_kind(self):
        p = self.put("2026-10-15-t-interview.state.md", "interview-seed")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT "))

    def test_linked_candidate_is_not_offered(self):
        rec = self.put("2026-10-15-t-interview.md", "intent-record")
        out_dir = self._outside()
        real = out_dir / "2026-10-15-t-brief-interview.state.md"
        real.write_text("---\ntype: interview-state\nseed: 없음\nintent_record: docs/superpowers/interview/2026-10-15-t-interview.md\n---\n밖\n",
                        encoding="utf-8")
        link = self.iv / "2026-10-15-t-brief-interview.state.md"
        os.symlink(str(real), str(link))
        st = self.put("2026-10-15-t-brief-0930-interview.state.md", "interview-state",
                      "seed: 없음\nintent_record: docs/superpowers/interview/2026-10-15-t-interview.md\n")
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.tmp)
        self.assertEqual(last(out), "context-state: ASK")
        self.assertIn("candidate: %s" % st, out)            # 양성 대조 — 보통 파일은 그대로 후보
        self.assertNotIn("candidate: %s" % link, out)        # 링크는 후보로 내지 않는다
        self.assertEqual([l for l in out.splitlines() if l.startswith("candidate: ")], ["candidate: %s" % st])

    def test_only_linked_candidate_means_new_record(self):
        rec = self.put("2026-10-15-t-interview.md", "intent-record")
        out_dir = self._outside()
        real = out_dir / "x.state.md"
        real.write_text("---\ntype: interview-state\nseed: 없음\nintent_record: docs/superpowers/interview/2026-10-15-t-interview.md\n---\n밖\n",
                        encoding="utf-8")
        os.symlink(str(real), str(self.iv / "2026-10-15-t-brief-interview.state.md"))
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.tmp)
        self.assertTrue(last(out).startswith("context-state: NEW-RECORD t-brief "), out)

    def test_rough_request_is_new(self):
        rc, out, _ = run("entry", "--arg", "", "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW"))

    def test_entry_accepts_old_and_new_state_kind(self):
        for kind, name in (("interview-state", "2026-10-15-t-brief-interview.state.md"),
                           ("context-state", "2026-10-15-t-brief-context.state.md")):
            with self.subTest(kind=kind):
                p = self.put(name, kind, "seed: 없음\n")
                rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
                self.assertEqual((rc, last(out)), (0, "context-state: RESUME %s" % p))

    def test_resume_candidate_in_old_folder(self):
        """새 폴더의 기록으로 시작해도 옛 폴더에 같은 기록의 옛 꼴 상태 파일이 있으면 후보다."""
        rec = self.put("2026-10-15-t-intent.md", "intent-record", where=self.new)
        st = self.put("2026-10-15-t-brief-interview.state.md", "interview-state",
                      "seed: 없음\nintent_record: docs/superpowers/intent/2026-10-15-t-intent.md\n")
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.tmp)
        self.assertEqual(last(out), "context-state: ASK")
        self.assertEqual([l for l in out.splitlines() if l.startswith("candidate: ")], ["candidate: %s" % st])

    def test_resume_candidates_both_forms_new_folder(self):
        rec = self.put("2026-10-15-t-intent.md", "intent-record", where=self.new)
        want = "seed: 없음\nintent_record: docs/superpowers/intent/2026-10-15-t-intent.md\n"
        a = self.put("2026-10-15-t-brief-context.state.md", "context-state", want, where=self.new)
        b = self.put("2026-10-16-t-brief-interview.state.md", "interview-state", want, where=self.new)
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.tmp)
        self.assertEqual(sorted(l for l in out.splitlines() if l.startswith("candidate: ")),
                         sorted(["candidate: %s" % a, "candidate: %s" % b]))

    def test_legacy_wins_over_seed(self):
        legacy = self.tmp / ".claude" / "spec-distill" / SID / "state.local.md"
        legacy.parent.mkdir(parents=True)
        legacy.write_text("---\nsession_id: x\n---\n## R1\n", encoding="utf-8")
        seed = self.put("2026-10-15-t-interview.md", "interview-seed")
        rc, out, _ = run("entry", "--arg", str(seed), "--session", SID, cwd=self.tmp)
        self.assertEqual(last(out), "context-state: LEGACY %s" % legacy)

    # ── 의도 맞추기 기록(`type: intent-record`) — 상태 파일의 `intent_record:` 칸으로 찾는다 ──
    def test_new_record_topic_and_path(self):
        p = self.put("2026-12-09-doc-search-intent.md", "intent-record", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD doc-search-brief "
                                              "record=docs/superpowers/intent/2026-12-09-doc-search-intent.md"))

    def test_record_outside_intent_folder_is_found_by_its_marker(self):
        """기록은 폴더가 아니라 머리의 type 으로 알아본다."""
        p = self.put("2026-12-09-t-intent.md", "intent-record")   # 옛 의도 폴더
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/interview/2026-12-09-t-intent.md"))

    def test_ask_when_unfinished_state_points_at_record(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        st = self.put("2026-12-09-t-brief-context.state.md", "context-state",
                      "seed: 없음\nintent_record: docs/superpowers/intent/2026-12-09-t-intent.md\n", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: ASK"))
        self.assertEqual([l for l in out.splitlines() if l.startswith("candidate: ")], ["candidate: %s" % st])

    def test_state_of_other_record_is_not_a_candidate(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-u-brief-context.state.md", "context-state",
                 "seed: 없음\nintent_record: docs/superpowers/intent/2026-12-08-u-intent.md\n", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/intent/2026-12-09-t-intent.md"))
        self.assertNotIn("candidate:", out)

    def test_seed_state_with_seed_none_is_not_a_record_candidate(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-t-brief-context.state.md", "context-state", "seed: 없음\n", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/intent/2026-12-09-t-intent.md"))
        self.assertNotIn("candidate:", out)

    def test_finished_state_is_not_a_record_candidate(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-t-brief-context.state.md", "context-state",
                 "seed: 없음\nintent_record: docs/superpowers/intent/2026-12-09-t-intent.md\n", where=self.new)
        self.put("2026-12-09-t-brief-context.md", "context-brief", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertTrue(last(out).startswith("context-state: NEW-RECORD t-brief "), out)
        self.assertNotIn("candidate:", out)

    def test_linked_record_is_rejected(self):
        real = self._outside() / "2026-12-09-t-intent.md"
        real.write_text("---\ntype: intent-record\n---\n밖\n", encoding="utf-8")
        link = self.new / "2026-12-09-t-intent.md"
        os.symlink(str(real), str(link))
        rc, out, err = run("entry", "--arg", str(link), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (" % link), last(out))
        self.assertIn("기록 파일이 링크이거나 작업 트리 밖이다", last(out))
        self.assertNotIn("NEW-RECORD", out)
        self.assertNotIn("seed 가 링크이거나 작업 트리 밖이다", err)   # seed 문구를 기록에 쓰지 않는다

    def test_record_through_linked_folder_is_rejected(self):
        """파일이 아니라 폴더가 링크인 경우 — 기록 파일은 보통 파일이어도 링크를 거치면 막는다(작업 트리 안 링크 폴더)."""
        self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        os.symlink(str(self.new), str(self.tmp / "docs" / "linked-intent"))
        arg = self.tmp / "docs" / "linked-intent" / "2026-12-09-t-intent.md"
        rc, out, err = run("entry", "--arg", str(arg), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (" % arg), last(out))
        self.assertIn("기록 파일이 링크이거나 작업 트리 밖이다 — 링크를 거친다", last(out))
        self.assertNotIn("NEW-RECORD", out)
        self.assertNotIn("seed 가 링크이거나 작업 트리 밖이다", err)

    # ── 다른 작업 트리의 기록 — 상태 파일은 지금(cwd) 작업 트리에 생기므로 진입에서 막는다 ──
    def _assert_foreign_rejected(self, rc, out, err, arg):
        self.assertEqual(rc, 2, out)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (" % arg), last(out))
        self.assertRegex(last(out), "작업 트리.*밖이다")
        self.assertNotIn("NEW-RECORD", out)
        self.assertNotIn("seed 가 링크이거나 작업 트리 밖이다", err)

    def _git_repo_with_record(self, name="2026-12-09-t-intent.md"):
        repo = self._outside()
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        d = repo / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        p = d / name
        p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
        return repo, p

    def test_record_in_other_git_repo_is_rejected(self):
        _, p = self._git_repo_with_record()
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self._assert_foreign_rejected(rc, out, err, p)
        # 머리말은 확인한 사유 그대로 — 링크라고 말하지 않는다
        self.assertIn("기록 파일이 다른 작업 트리에 있다 — ", last(out))
        self.assertNotIn("링크이거나", last(out))

    def test_record_in_non_git_folder_is_rejected_from_git_cwd(self):
        d = self._outside() / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        p = d / "2026-12-09-t-intent.md"
        p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self._assert_foreign_rejected(rc, out, err, p)

    def test_record_via_dotdot_to_other_repo_is_rejected(self):
        _, p = self._git_repo_with_record()
        arg = os.path.relpath(str(p), str(self.tmp))
        self.assertIn("..", arg.split(os.sep))
        rc, out, err = run("entry", "--arg", arg, "--session", SID, cwd=self.tmp)
        self._assert_foreign_rejected(rc, out, err, arg)

    def _linked_worktree(self):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x"],
                       cwd=self.tmp, check=True)
        w = self.tmp / ".claude" / "worktrees" / "w"
        subprocess.run(["git", "worktree", "add", "-q", str(w), "-b", "w"], cwd=self.tmp, check=True)
        d = w / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        p = d / "2026-12-09-t-intent.md"
        p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
        return w, p

    def test_record_in_linked_worktree_is_rejected_from_main_root(self):
        """링크된 worktree 는 본 checkout 아래에 있어 경로로는 «안» 이다 — 루트가 같은지로 가른다."""
        _, p = self._linked_worktree()
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self._assert_foreign_rejected(rc, out, err, p)
        self.assertIn("기록 파일이 다른 작업 트리에 있다 — ", last(out))
        self.assertNotIn("링크이거나", last(out))

    def test_unreadable_entry_argument_head_is_reported_not_silent_new(self):
        # 머리를 읽지 못한 진입 인자(UTF-8 아님) — 판결은 NEW 그대로이고, 기록 · seed 인지 확인하지 못했다는 사실을 표준 오류로 낸다
        p = self.new / "2026-12-09-t-intent.md"
        p.write_bytes(b"---\ntype: intent-record\n---\n\xff\xfe\n")
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
        self.assertIn("진입 인자의 머리를 읽지 못했다", err)

    def test_plain_text_entry_argument_has_no_unreadable_line(self):
        # 양성 대조 — 읽히는 머리 없는 글은 지금처럼 조용히 NEW
        p = self.tmp / "notes.md"
        p.write_text("그냥 글\n", encoding="utf-8")
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
        self.assertNotIn("머리를 읽지 못했다", err)

    def test_record_in_linked_worktree_is_allowed_from_that_worktree(self):
        w, p = self._linked_worktree()
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=w)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/intent/2026-12-09-t-intent.md"))

    def test_record_in_same_tree_from_subdirectory_cwd_is_allowed(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.new)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/intent/2026-12-09-t-intent.md"))

    def test_record_under_non_git_cwd_is_allowed(self):
        """양성 대조 — git 이 아닌 폴더에서 의도 폴더 바로 아래의 기록은 진입한다(결정 기록 B13)."""
        top = self._outside()
        d = top / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        p = d / "2026-12-09-t-intent.md"
        p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=top)
        self.assertEqual(rc, 0, out)
        self.assertEqual(last(out), "context-state: NEW-RECORD t-brief record=2026-12-09-t-intent.md")
        # 끝에서 끝 — 그 record= 값을 적은 상태 파일(의도 폴더 안)로 끝맺음이 같은 파일을 찾는다
        self.assertEqual(self._recorded_from(d, "2026-12-09-t-intent.md"), p.resolve())

    def _recorded_from(self, state_dir, value):
        sys.path.insert(0, str(SCRIPT.parent))
        import record_source
        st = Path(state_dir) / "2026-12-09-t-brief-context.state.md"
        st.write_text("---\ntype: context-state\nseed: 없음\nintent_record: %s\n---\n" % value, encoding="utf-8")
        got = record_source.recorded(st)
        return None if got is None else Path(got).resolve()

    def test_record_in_non_intent_subfolder_of_non_git_cwd_is_rejected(self):
        """git 이 아닌 cwd 에서 의도 폴더 밖 하위 폴더의 기록 — 끝맺음이 같은 파일로 찾지 못하므로 진입에서 거절한다.
        같은 이름의 다른 기록이 의도 폴더에 있어도 그쪽으로 넘어가지 않는다."""
        top = self._outside()
        notes = top / "notes"
        notes.mkdir()
        p = notes / "2026-12-09-t-intent.md"
        p.write_text("---\ntype: intent-record\n---\nnotes 쪽\n", encoding="utf-8")
        d = top / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        other = d / "2026-12-09-t-intent.md"
        other.write_text("---\ntype: intent-record\n---\n의도 폴더 쪽\n", encoding="utf-8")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=top)
        self.assertEqual(rc, 2, out)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (기록 파일이 의도 폴더 바로 아래에 있지 않다 — " % p),
                        last(out))
        self.assertNotIn("NEW-RECORD", out)
        # 앞 판의 진입이 냈을 값(record=<파일 이름>)을 끝맺음이 풀면 다른 파일(의도 폴더 쪽)이 나온다 — 거절이 막는 소실
        self.assertEqual(self._recorded_from(d, "2026-12-09-t-intent.md"), other.resolve())
        self.assertNotEqual(other.resolve(), p.resolve())

    def test_record_not_directly_under_intent_folder_of_non_git_cwd_is_rejected(self):
        """git 이 아닌 cwd 에서 의도 폴더 바로 아래가 아닌 다른 자리 셋 — 옛 의도 폴더 · 의도 폴더의 하위 폴더 · cwd 바로 아래.
        위 notes/ 와 같은 축의 다른 값이다. 셋 모두 진입에서 같은 머리말로 거절한다."""
        places = {
            "옛 의도 폴더": ("docs", "superpowers", "interview"),
            "의도 폴더의 하위 폴더": ("docs", "superpowers", "intent", "sub"),
            "cwd 바로 아래": (),
        }
        for label, parts in places.items():
            with self.subTest(place=label):
                top = self._outside()
                d = top.joinpath(*parts)
                d.mkdir(parents=True, exist_ok=True)
                p = d / "2026-12-09-t-intent.md"
                p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
                rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=top)
                self.assertEqual(rc, 2, out)
                self.assertTrue(last(out).startswith(
                    "context-state: REJECT %s (기록 파일이 의도 폴더 바로 아래에 있지 않다 — " % p), last(out))
                self.assertNotIn("NEW-RECORD", out)

    def test_record_outside_non_git_cwd_is_rejected(self):
        top = self._outside()
        elsewhere = self._outside() / "docs" / "superpowers" / "intent"
        elsewhere.mkdir(parents=True)
        p = elsewhere / "2026-12-09-t-intent.md"
        p.write_text("---\ntype: intent-record\n---\nbody\n", encoding="utf-8")
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=top)
        self.assertEqual(rc, 2, out)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (" % p), last(out))
        self.assertNotIn("NEW-RECORD", out)

    def test_seed_started_state_at_same_path_is_not_a_record_candidate(self):
        """seed 로 시작한 상태 파일(`seed:` 만 있고 기록 칸이 없다)은 같은 경로의 기록에도 후보가 아니다."""
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-t-brief-context.state.md", "context-state",
                 "seed: docs/superpowers/intent/2026-12-09-t-intent.md\n", where=self.new)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW-RECORD t-brief "
                                              "record=docs/superpowers/intent/2026-12-09-t-intent.md"))
        self.assertNotIn("candidate:", out)

    def test_record_with_odd_name_is_new(self):
        p = self.put("notes.md", "intent-record", where=self.new)
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
        self.assertIn("[spec-distill] 기록 이름에서 주제를 떼지 못했다 — 첫 라운드에서 정한다: %s "
                      "(record=docs/superpowers/intent/notes.md)" % p, err)
        self.assertNotIn("Traceback", err)

    # ── git 이 작업 트리를 확인해 주지 않을 때 — 「다른 작업 트리」 라고 읽지 않는다 ──
    def test_record_when_git_refuses(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=self.tmp, check=True)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 2, out)
        self.assertTrue(last(out).startswith("context-state: REJECT %s (" % p), last(out))
        self.assertIn("작업 트리를 확인하지 못했다 — ", last(out))
        self.assertIn("Expected git repo version", last(out))
        self.assertNotIn("다른 작업 트리에 있다", out)

    def test_record_when_git_refuses_one_side(self):
        """지금 폴더와 기록이 있는 폴더 중 한쪽만 거부돼도 같다 — 두 쪽을 다 잰다."""
        bad, bad_rec = self._git_repo_with_record()
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=bad, check=True)
        good_rec = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        for label, arg, cwd in (("기록 폴더만 거부", bad_rec, self.tmp), ("지금 폴더만 거부", good_rec, bad)):
            with self.subTest(label):
                rc, out, _ = run("entry", "--arg", str(arg), "--session", SID, cwd=cwd)
                self.assertEqual(rc, 2, out)
                self.assertIn("작업 트리를 확인하지 못했다 — ", last(out))
                self.assertNotIn("다른 작업 트리에 있다", out)

    def test_record_outside_git_still_starts(self):
        """짝 — 저장소가 아니라는 답은 거절이 아니다. 의도 폴더 바로 아래의 기록은 지금처럼 시작한다."""
        top = self._outside()
        d = top / "docs" / "superpowers" / "intent"
        d.mkdir(parents=True)
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=d)
        rc, out, _ = run("entry", "--arg", str(p), "--session", SID, cwd=top)
        self.assertEqual(rc, 0, out)
        self.assertTrue(last(out).startswith("context-state: NEW-RECORD "), last(out))

    # ── 후보에서 뺐다는 줄은 이 기록의 상태 파일에만 낸다 ──
    def _odd_named_state(self, record_of_state):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-c++-context.state.md", "context-state",
                 "seed: 없음\nintent_record: %s\n" % record_of_state, where=self.new)
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 0, out)
        self.assertNotIn("candidate:", out)
        self.assertTrue(last(out).startswith("context-state: NEW-RECORD "), last(out))
        return err

    def test_other_work_with_odd_name_is_silent(self):
        err = self._odd_named_state("docs/superpowers/intent/2026-12-08-u-intent.md")
        self.assertNotIn("이어 갈 후보에서 뺐다", err)

    def test_same_work_with_odd_name_is_told(self):
        err = self._odd_named_state("docs/superpowers/intent/2026-12-09-t-intent.md")
        self.assertIn("이어 갈 후보에서 뺐다", err)

    def test_other_work_with_linked_brief_is_silent(self):
        p = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        self.put("2026-12-09-u-brief-context.state.md", "context-state",
                 "seed: 없음\nintent_record: docs/superpowers/intent/2026-12-08-u-intent.md\n", where=self.new)
        os.symlink(str(self._outside() / "not-yet.md"), str(self.new / "2026-12-09-u-brief-context.md"))
        rc, out, err = run("entry", "--arg", str(p), "--session", SID, cwd=self.tmp)
        self.assertEqual(rc, 0, out)
        self.assertNotIn("이어 갈 후보에서 뺐다", err)

class FinishedTest(Base):
    """머리의 `finished` 칸 — 읽는 함수의 표와, 그 칸을 `yes` 로 바꾸는 `finish`."""

    def state(self, value, brief):
        """새 폴더에 `finished: <value>`(None 이면 칸이 없다)인 상태 파일을 두고, brief 면 짝 결과 문서도 둔다."""
        folder = Path(tempfile.mkdtemp(dir=str(self.new)))
        if brief:
            self.put("2026-12-29-t-context.md", "context-brief", where=folder)
        return self.put("2026-12-29-t-context.state.md", "context-state",
                        "seed: 없음\n" + ("" if value is None else "finished: %s\n" % value), where=folder)

    def finish(self, state):
        return run("finish", "--state", str(state), cwd=self.tmp)

    def refused(self, state, before):
        """`finish` 가 2 와 오류 한 줄로 끝나고 파일의 바이트와 폴더의 이름들이 그대로다 — 그 오류 줄."""
        names = sorted(os.listdir(str(state.parent)))
        rc, out, err = self.finish(state)
        self.assertEqual((rc, out, len(err.splitlines())), (2, "", 1), err)
        self.assertEqual(state.read_bytes(), before)
        self.assertEqual(sorted(os.listdir(str(state.parent))), names)
        return err

    def test_finished_table(self):
        for head, brief, want in [("yes", False, True), ("yes", True, True), ("no", True, False), ("no", False, False),
                                  (None, True, True), (None, False, False), ("maybe", True, True), ("maybe", False, False),
                                  ("no\nfinished: yes", True, True), ("no\nfinished: yes", False, False),
                                  ("no   # 끝내기 커밋이 바꾼다", True, False), ('"yes"', False, True), ("no\nfinished: no", True, False)]:
            with self.subTest(head=head, brief=brief):
                self.assertIs(context_finished(self.state(head, brief=brief)), want)

    def test_value_is_read_only_from_the_head(self):
        """머리 밖(본문)과 다른 칸 아래(들여 쓴 줄 — 머리에 적은 사용자의 말)의 같은 글자는 칸이 아니다."""
        for name, text in {"본문": "---\ntype: context-state\n---\nfinished: no\n",
                           "들여 쓴 줄": "---\nuser_statements:\n  - text: |\n      ---\n      finished: no\n---\n",
                           "머리 없음": "finished: no\n"}.items():
            with self.subTest(name):
                self.assertIsNone(finished_value(text))
        for text in ("---\r\ntype: context-state\r\nfinished: no\r\n---\r\n", "--- \nfinished: no\n--- \n",
                     "---\nuser_statements:\n  - text: |\n      ---\nfinished: no\n---\n"):   # 들여 쓴 --- 는 머리를 닫지 않는다
            self.assertEqual(finished_value(text), "no")

    def test_finish_writes_yes_and_keeps_the_rest(self):
        """그 칸만 바뀐다 — 본문 속 사용자의 말, 한글, 줄 끝 글자(CRLF), 값 뒤의 설명, 권한은 그대로다."""
        words = "## 풀린 입력\n\n~~~~\n---\nfinished: no\n---\n한글 \u2028 끝\n~~~~\n끝 줄에 줄바꿈 없음"
        for name, before, after in [
                ("no", "---\ntype: context-state\nfinished: no   # 설명\nphase: 1\n---\n", "---\ntype: context-state\nfinished: yes   # 설명\nphase: 1\n---\n"),
                ("다른 값", "---\nfinished:\nphase: 1\n---\n", "---\nfinished: yes\nphase: 1\n---\n"),
                ("칸 없음", "---\ntype: context-state\nphase: 1\n---\n", "---\ntype: context-state\nphase: 1\nfinished: yes\n---\n"),
                ("이미 yes", "---\nfinished: yes\n---\n", "---\nfinished: yes\n---\n")]:
            for eol in ("\n", "\r\n"):
                with self.subTest(name, eol=eol):
                    state = self.state("no", brief=False)
                    state.write_bytes((before + words).replace("\n", eol).encode("utf-8"))
                    state.chmod(0o640)
                    self.assertEqual(self.finish(state), (0, "", ""))
                    self.assertEqual(state.read_bytes(), (after + words).replace("\n", eol).encode("utf-8"))
                    self.assertEqual(state.stat().st_mode & 0o777, 0o640)
                    self.assertEqual(os.listdir(str(state.parent)), [state.name])

    def test_finish_twice_does_not_write(self):
        state = self.state("yes", brief=True)
        before = state.stat()
        self.assertEqual(self.finish(state)[0], 0)
        self.assertEqual((state.stat().st_ino, state.stat().st_mtime_ns), (before.st_ino, before.st_mtime_ns))

    def test_finish_refuses_what_it_cannot_write_safely(self):
        """두 줄이면 어느 것을 바꿀지 정하지 않는다. 머리를 알 수 없는 파일도 고치지 않는다."""
        for name, data in {"no 와 yes": b"---\nfinished: no\nfinished: yes\n---\n", "no 두 줄": b"---\nfinished: no\nfinished: no\n---\n",
                           "yes 두 줄": b"---\nfinished: yes\nfinished: yes\n---\n", "yes 이고 닫히지 않은 머리": b"---\nfinished: yes\n",
                           "머리 없음": b"x\n", "닫히지 않은 머리": b"---\nfinished: no\n", "빈 파일": b"",
                           "UTF-8 아님": b"---\nfinished: no\n---\n\xff"}.items():
            with self.subTest(name):
                state = self.state("no", brief=True)
                state.write_bytes(data)
                self.assertIn(state.name, self.refused(state, data))

    def test_finish_refuses_link_and_missing_file(self):
        real = self.state("no", brief=False)
        before = real.read_bytes()
        link = real.with_name("2026-12-29-l-context.state.md")
        os.symlink(str(real), str(link))
        self.refused(link, before)
        self.assertTrue(link.is_symlink())
        rc, _out, err = self.finish(real.with_name("2026-12-29-m-context.state.md"))
        self.assertEqual((rc, len(err.splitlines())), (2, 1), err)

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_failed_write_keeps_the_file(self):
        state = self.state("no", brief=True)
        before = state.read_bytes()
        state.parent.chmod(0o500)
        import shutil
        self.addCleanup(shutil.rmtree, str(self.tmp), True)   # tearDown 은 닫힌 폴더를 지우지 못한다 — 다시 연 뒤 지운다
        self.addCleanup(state.parent.chmod, 0o700)
        self.refused(state, before)

    def test_failed_replace_removes_only_its_own_temp_file(self):
        """바꿔치기가 실패하면 자기가 만든 임시 파일만 지운다. 앞 실행이나 남이 남긴 임시 파일은 막지도 지워지지도 않는다."""
        state = self.state("no", brief=True)
        before = state.read_bytes()
        others = [state.with_name(n) for n in (".finished-old.tmp", "." + state.name + ".tmp")]
        for other in others:
            other.write_text("남의 것", encoding="utf-8")
        names = sorted(os.listdir(str(state.parent)))
        said = io.StringIO()
        with mock.patch.object(interview_state.os, "replace", side_effect=OSError(28, "No space left on device")), \
                contextlib.redirect_stderr(said):
            self.assertEqual(interview_state.main(["finish", "--state", str(state)]), 2)
        self.assertIn("No space left on device", said.getvalue())
        self.assertEqual(state.read_bytes(), before)
        self.assertEqual(sorted(os.listdir(str(state.parent))), names)
        self.assertEqual(self.finish(state)[0], 0)      # 짝 — 남은 임시 파일이 있어도 다음 실행은 된다
        self.assertEqual(finished_value(state.read_text(encoding="utf-8")), "yes")
        self.assertEqual([o.read_text(encoding="utf-8") for o in others], ["남의 것"] * 2)
        self.assertEqual(sorted(os.listdir(str(state.parent))), names)

    def test_long_line_is_read_in_linear_time(self):
        """남이 커밋한 긴 줄에서 멈추지 않는다. 정규식 안에서는 시한이 듣지 않아 따로 띄운 프로세스를 시간으로 끊는다."""
        n = 1 << 16
        cases = [(" " * n, None), (" " * n + "no", "no"), (" " * n + "x", None), ("a " * (n // 2), None),
                 (" no" + " " * n + "x", None), (" no" + " #" * (n // 2), "no"), (" no" + "#" * n, None), (" yes" + " " * n + "# 설명", "yes")]
        code = ("import json, sys; sys.path.insert(0, sys.argv[1]); from state_path import finished_value\n"
                "print(json.dumps([finished_value(t) for t in json.load(sys.stdin)]))")
        texts = ["---\nfinished:" + line + "\n---\n" for line, _want in cases] + ["---\nfinished" + " " * n + "x\n---\n"]
        try:
            done = subprocess.run([sys.executable, "-c", code, str(SCRIPT.parent)], input=json.dumps(texts), stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, universal_newlines=True, timeout=30)
        except subprocess.TimeoutExpired:
            self.fail("64KB 한 줄을 30초 안에 읽지 못했다")
        self.assertEqual(json.loads(done.stdout or "null"), [want for _line, want in cases] + [None], done.stderr)

    def test_unreadable_state_falls_back_to_the_brief(self):
        for brief in (True, False):
            state = self.state("no", brief=brief)
            state.write_bytes(b"---\nfinished: no\n---\n\xff\xfe")
            with self.subTest(brief=brief):
                self.assertIs(context_finished(state), brief)


class LegacyUncheckedTest(Base):
    """git 이 거부하면 상태 루트가 부른 폴더 기준이라, 거기서 못 찾은 옛 기록을 「없다」 고 하지 않는다."""
    UNCHECKED = "옛 진행 기록이 있는지 확인하지 못했다 — "
    NONE = "옮길 옛 진행 기록이 없다"

    def legacy(self, top):
        p = top / ".claude" / "spec-distill" / SID / "state.local.md"
        p.parent.mkdir(parents=True)
        p.write_text("---\nsession_id: x\n---\n기록\n", encoding="utf-8")
        return p

    def refuse(self):
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=self.tmp, check=True)

    def migrate(self, cwd, *more):
        return run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", *more, cwd=cwd)

    def test_migrate_below_a_refused_top_does_not_say_none(self):
        seed = ("--seed", str(self.put("s.md", "interview-seed")))
        gone = ("--seed", str(self.tmp / "gone" / "s.md"))
        sub = self.tmp / "sub"
        sub.mkdir()
        old = self.legacy(self.tmp)
        before = old.read_bytes()
        self.refuse()
        for name, cwd in (("맨 위에 있음", sub), ("정말 없음 · 하위 폴더", sub), ("정말 없음 · 맨 위", self.tmp)):
            if name != "맨 위에 있음" and old.exists():
                old.unlink()
            for more in (seed, gone, ()):
                with self.subTest(name, more=more):
                    rc, out, err = self.migrate(cwd, *more)
                    self.assertEqual((rc, out), (2, ""), err)
                    self.assertIn(self.UNCHECKED, err)
                    self.assertIn("Expected git repo version", err)
                    self.assertNotIn(self.NONE, err)
                    self.assertEqual(list(self.new.iterdir()), [])
                    self.assertFalse((sub / "docs").exists())
                    if name == "맨 위에 있음":
                        self.assertEqual(old.read_bytes(), before)

    def test_migrate_says_none_where_the_root_is_known(self):
        """짝 — 저장소가 아니거나, git 이 자리를 답했으면 없는 것은 없다. bare 레포는 작업 트리가 없어도 자리를 안다."""
        plain, bare = self._outside(), self._outside()
        subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)
        sub = self.tmp / "sub"
        sub.mkdir()
        for name, cwd in (("맨 위", self.tmp), ("하위 폴더", sub), ("저장소 아님", plain), ("bare", bare)):
            with self.subTest(name):
                rc, _, err = self.migrate(cwd)
                self.assertEqual(rc, 1, err)
                self.assertIn(self.NONE, err)
                self.assertNotIn(self.UNCHECKED, err)
        for name, top, cwd in (("하위 폴더", self.tmp, sub), ("저장소 아님", plain, plain)):
            with self.subTest(name + " · 옛 기록 있음"):
                old = self.legacy(top)
                rc, _, err = self.migrate(cwd)
                self.assertEqual(rc, 0, err)
                self.assertFalse(old.exists())

    def test_first_git_call_failing_alone_is_not_none(self):
        """옛 기록의 자리를 찾는 첫 git 부름만 실패하고 뒤의 부름은 답해도, 부른 폴더에서만 찾고 「없다」 고 하지 않는다."""
        import shutil
        fake = self._outside()
        (fake / "git").write_text('#!/bin/sh\nif [ ! -e "$0.called" ]; then : > "$0.called"; exit 1; fi\nexec "%s" "$@"\n'
                                  % shutil.which("git"), encoding="utf-8")
        (fake / "git").chmod(0o755)
        env = {"PATH": "%s%s%s" % (fake, os.pathsep, os.environ["PATH"])}
        sub, plain = self.tmp / "sub", self._outside()
        sub.mkdir()
        old = self.legacy(self.tmp)
        before = old.read_bytes()
        rec = str(self.put("2026-12-09-t-intent.md", "intent-record", where=self.new))
        for name, cwd, args, want in (("migrate", sub, ("migrate-legacy", "--topic", "t"), 2), ("entry", sub, ("entry",), 0),
                                      ("entry · 기록", sub, ("entry", "--arg", rec), 0),
                                      ("entry · 옛 seed", sub, ("entry", "--arg", str(self.put("s.md", "interview-seed"))), 2),
                                      ("짝 — 저장소 아님", plain, ("migrate-legacy", "--topic", "t"), 1)):
            with self.subTest(name):
                (fake / "git.called").unlink(missing_ok=True)
                rc, out, err = run(*args, "--session", SID, cwd=cwd, env_extra=env)
                self.assertTrue((fake / "git.called").exists())      # 전제 — 가짜 git 이 불렸다
                self.assertIn("state root fallback", err)
                self.assertEqual(rc, want, err)
                self.assertEqual(err.count(self.UNCHECKED), 0 if cwd == plain else 1, err)
                self.assertEqual(self.NONE in err, cwd == plain, err)
        self.assertEqual(old.read_bytes(), before)

    def test_entry_below_a_refused_top_reports_it(self):
        """판결은 NEW 그대로이고, 옛 기록을 찾아보지 못했다는 줄이 표준 오류에 한 번 나온다."""
        rec = self.put("2026-12-09-t-intent.md", "intent-record", where=self.new)
        sub, plain = self.tmp / "sub", self._outside()
        sub.mkdir()
        for name, cwd in (("맨 위", self.tmp), ("저장소 아님", plain)):          # 짝 — 자리를 알면 줄이 없다
            with self.subTest(name):
                rc, out, err = run("entry", "--session", SID, cwd=cwd)
                self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
                self.assertNotIn(self.UNCHECKED, err)
        old = self.legacy(self.tmp)
        rc, out, _ = run("entry", "--session", SID, cwd=sub)
        self.assertEqual((rc, last(out)), (0, "context-state: LEGACY %s" % old))   # 전제 — git 이 되면 찾는다
        self.refuse()
        rc, out, err = run("entry", "--session", SID, cwd=sub)
        self.assertEqual((rc, last(out)), (0, "context-state: NEW"))
        self.assertEqual(err.count(self.UNCHECKED), 1, err)
        self.assertIn("Expected git repo version", err)
        rc, out, err = run("entry", "--arg", str(rec), "--session", SID, cwd=sub)   # 이미 작업 트리를 확인하지 못했다고 거절한다
        self.assertEqual(rc, 2, out)
        self.assertIn("작업 트리를 확인하지 못했다 — ", last(out))
        self.assertNotIn(self.UNCHECKED, err)
        rc, out, err = run("entry", "--arg", str(self.put("s.md", "interview-seed")), "--session", SID, cwd=sub)
        self.assertEqual(rc, 2, out)
        self.assertEqual(err.count("작업 트리를 확인하지 못해"), 1, err)      # 옛 seed 갈래가 스스로 말한다
        self.assertNotIn(self.UNCHECKED, err)
        rc, out, _ = run("entry", "--session", SID, cwd=self.tmp)
        self.assertEqual((rc, last(out)), (0, "context-state: LEGACY %s" % old))   # 짝 — 맨 위에서는 거부돼도 찾는다


class MigrateTest(Base):
    def legacy(self):
        p = self.tmp / ".claude" / "spec-distill" / SID / "state.local.md"
        p.parent.mkdir(parents=True)
        p.write_text("---\nsession_id: x\nphase: 1\n---\n## R1\n기록\n", encoding="utf-8")
        return p

    def test_migrate_moves_and_prepends_keys(self):
        old = self.legacy()
        rc, out, _ = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        new = self.new / "2026-10-15-t-context.state.md"
        self.assertEqual(rc, 0)
        self.assertIn("옛 위치의 진행 기록을 docs 로 옮겼다 — %s" % new, out)
        self.assertFalse(old.exists())
        text = new.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\ntype: context-state\nseed: 없음\nsession_id: x\n"))
        self.assertIn("## R1\n기록\n", text)

    def test_migrate_records_regular_seed(self):
        """양성 대조 — 작업 트리 안 보통 seed 는 상대경로로 적힌다."""
        self.legacy()
        seed = self.put("2026-10-15-t-interview.md", "interview-seed")
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t-brief", "--date", "2026-10-15",
                       "--seed", str(seed), cwd=self.tmp)
        self.assertEqual(rc, 0)
        text = (self.new / "2026-10-15-t-brief-context.state.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\ntype: context-state\nseed: docs/superpowers/interview/2026-10-15-t-interview.md\n"), text)

    def test_migrate_linked_seed_records_none(self):
        import shutil
        self.legacy()
        out = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, str(out), True)
        real = out / "s.md"
        real.write_text("---\ntype: interview-seed\n---\n밖\n", encoding="utf-8")
        seed = self.iv / "2026-10-15-t-interview.md"
        os.symlink(str(real), str(seed))
        rc, _, err = run("migrate-legacy", "--session", SID, "--topic", "t-brief", "--date", "2026-10-15",
                         "--seed", str(seed), cwd=self.tmp)
        self.assertEqual(rc, 0)
        text = (self.new / "2026-10-15-t-brief-context.state.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\ntype: context-state\nseed: 없음\n"), text)
        self.assertIn("seed 가 링크이거나 작업 트리 밖이다", err)

    def test_migrate_refused_repo_keeps_legacy_file(self):
        """git 이 거부하면 `seed:` 에 적을 상대 경로를 정하지 못한다 — 틀린 경로를 적고 옛 파일을 지우지 않는다."""
        old = self.legacy()
        before = old.read_bytes()
        self.put("2026-10-15-t-interview.md", "interview-seed")
        subprocess.run(["git", "config", "core.repositoryformatversion", "99"], cwd=self.tmp, check=True)
        call = ("migrate-legacy", "--session", SID, "--topic", "t-brief", "--date", "2026-10-15")
        new = self.new / "2026-10-15-t-brief-context.state.md"
        rc, out, err = run(*call, "--seed", "docs/superpowers/interview/2026-10-15-t-interview.md", cwd=self.tmp)
        self.assertEqual((rc, out), (2, ""), err)
        self.assertIn("작업 트리를 확인하지 못해 옮기지 않았다 — ", err)
        self.assertIn("Expected git repo version", err)
        self.assertEqual(old.read_bytes(), before)
        self.assertEqual(list(self.new.iterdir()), [])
        rc, _, err = run(*call, cwd=self.tmp)               # 짝 — seed 가 없으면 적을 경로도 없다. 지금처럼 옮긴다
        self.assertEqual(rc, 0, err)
        self.assertFalse(old.exists())
        self.assertTrue(new.read_text(encoding="utf-8").startswith("---\ntype: context-state\nseed: 없음\n"))

    def test_migrate_missing_seed_folder(self):
        """seed 의 폴더가 없는 것은 git 의 거부가 아니다 — 지금 폴더를 git 이 거부했을 때만 옮기지 않는다."""
        old = self.legacy()
        before = old.read_bytes()
        call = ("migrate-legacy", "--session", SID, "--topic", "t-brief", "--date", "2026-10-15", "--seed", "docs/none/s.md")
        version = ("git", "config", "-f", ".git/config", "core.repositoryformatversion")   # 거부된 레포에서도 되돌릴 수 있다
        subprocess.run([*version, "99"], cwd=self.tmp, check=True)
        rc, out, err = run(*call, cwd=self.tmp)
        self.assertEqual((rc, out), (2, ""), err)
        self.assertIn("작업 트리를 확인하지 못해 옮기지 않았다 — ", err)
        self.assertIn("Expected git repo version", err)
        self.assertEqual(old.read_bytes(), before)
        self.assertEqual(list(self.new.iterdir()), [])
        subprocess.run([*version, "0"], cwd=self.tmp, check=True)
        rc, _, err = run(*call, cwd=self.tmp)
        self.assertEqual(rc, 0, err)
        self.assertIn("seed 가 링크이거나 작업 트리 밖이다", err)
        self.assertFalse(old.exists())
        text = (self.new / "2026-10-15-t-brief-context.state.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\ntype: context-state\nseed: 없음\n"), text)

    def test_migrate_unchecked_seed_folder(self):
        """seed 의 폴더가 있는지 알 수 없으면(권한 · 자기를 가리키는 링크) 없다고 보지 않는다 — 옮기지 않고 까닭을 낸다."""
        old = self.legacy()
        before = old.read_bytes()
        shut = self.tmp / "docs" / "shut"
        (shut / "in").mkdir(parents=True)
        os.symlink("loop", str(self.tmp / "docs" / "loop"))
        shut.chmod(0)
        import shutil
        self.addCleanup(shutil.rmtree, str(self.tmp), True)   # tearDown 은 닫힌 폴더를 지우지 못한다 — 다시 연 뒤 지운다
        self.addCleanup(shut.chmod, 0o700)
        cases = [("docs/loop/s.md", "symbolic links")]
        if not os.access(str(shut), os.X_OK):               # root 면 권한이 막지 못한다
            cases.append(("docs/shut/in/s.md", "Permission denied"))
        for seed, why in cases:
            with self.subTest(seed=seed):
                rc, out, err = run("migrate-legacy", "--session", SID, "--topic", "t-brief", "--date", "2026-10-15",
                                   "--seed", seed, cwd=self.tmp)
                self.assertEqual((rc, out), (2, ""), err)
                self.assertIn("작업 트리를 확인하지 못해 옮기지 않았다 — ", err)
                self.assertIn(why, err)
                self.assertNotIn("Traceback", err)
                self.assertEqual(old.read_bytes(), before)
                self.assertEqual(list(self.new.iterdir()), [])

    def test_migrate_refuses_existing_target(self):
        old = self.legacy()
        tgt = self.put("2026-10-15-t-context.state.md", "context-state", where=self.new)
        before = tgt.read_bytes()
        rc, _, err = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue(old.exists())
        self.assertEqual(tgt.read_bytes(), before)
        self.assertIn("이미 파일이 있다", err)

    def test_migrate_non_utf8_legacy_is_rc3(self):
        old = self.legacy()
        old.write_bytes(b"---\n\xff\xfe\n---\n")
        rc, _, err = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 3)
        self.assertIn("옮기지 못했다", err)
        self.assertTrue(old.exists())
        self.assertFalse((self.new / "2026-10-15-t-context.state.md").exists())

    def test_migrate_readonly_dir_is_rc3(self):
        old = self.legacy()
        self.new.chmod(0o500)
        try:
            if os.access(str(self.new), os.W_OK):
                self.skipTest("권한이 막지 못한다(root)")
            rc, _, err = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        finally:
            self.new.chmod(0o700)
        self.assertEqual(rc, 3)
        self.assertTrue(old.exists())

    def test_migrate_without_legacy_is_rc1(self):
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t", cwd=self.tmp)
        self.assertEqual(rc, 1)


class LinkTest(Base):
    def setUp(self):
        super().setUp()
        self.out = Path(tempfile.mkdtemp()).resolve()
        (self.out / "keep.txt").write_text("원본", encoding="utf-8")

    def tearDown(self):
        import shutil
        shutil.rmtree(self.out, ignore_errors=True)
        super().tearDown()

    def legacy(self):
        p = self.tmp / ".claude" / "spec-distill" / SID / "state.local.md"
        p.parent.mkdir(parents=True)
        p.write_text("---\nsession_id: x\n---\n기록\n", encoding="utf-8")
        return p

    def snapshot(self):
        return sorted(f.name for f in self.out.iterdir())

    def test_linked_interview_dir_refused(self):
        import shutil
        shutil.rmtree(self.new)
        os.symlink(str(self.out), str(self.new))
        before = self.snapshot()
        sp = Path(SCRIPT).with_name("state_path.py")
        cp = subprocess.run([sys.executable, str(sp), "context-state", "--topic", "t",
                             "--date", "2026-10-15", "--cwd", str(self.tmp)],
                            capture_output=True, text=True, timeout=20)
        self.assertEqual(cp.returncode, 2)
        self.legacy()
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertEqual(self.snapshot(), before)

    def test_planted_tmp_link_not_followed(self):
        old = self.legacy()
        os.symlink(str(self.out / "keep.txt"), str(self.new / ".2026-10-15-t-context.state.md.tmp"))
        rc, _, err = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 3)
        self.assertEqual((self.out / "keep.txt").read_text(encoding="utf-8"), "원본")
        self.assertTrue(old.exists())

    def test_linked_sid_dir_refused(self):
        sd = self.tmp / ".claude" / "spec-distill"
        sd.mkdir(parents=True)
        (self.out / "state.local.md").write_text("---\nk: v\n---\n밖\n", encoding="utf-8")
        os.symlink(str(self.out), str(sd / SID))
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertTrue((self.out / "state.local.md").exists())
        self.assertFalse((self.new / "2026-10-15-t-context.state.md").exists())

    def test_linked_legacy_refused(self):
        old = self.legacy()
        old.unlink()
        os.symlink(str(self.out / "keep.txt"), str(old))
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.tmp)
        self.assertEqual(rc, 2)
        self.assertFalse((self.new / "2026-10-15-t-context.state.md").exists())


STATE_PATH = SCRIPT.parent / "state_path.py"


class RepoSettingsTest(unittest.TestCase):
    """R8 — 의도 폴더는 기본 브랜치의 레포 설정(`intent_dir`)이다. 두 갈래 상태 경로 · 이월이 모두 그 폴더를 지난다."""

    def setUp(self):
        import shutil
        base = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, str(base), True)
        self.repo = base / "work"
        remote = base / "remote.git"
        self.git = lambda *a, cwd=None: subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *a],
            cwd=str(cwd or self.repo), check=True, capture_output=True)
        subprocess.run(["git", "init", "-q", "--bare", "-b", "trunk", str(remote)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "trunk", str(self.repo)], check=True)
        self.git("remote", "add", "origin", str(remote))
        self.settle("---\nintent_dir: notes/\n---\n")
        self.iv = self.repo / "notes"
        self.iv.mkdir()
        self.default_iv = self.repo / "docs" / "superpowers" / "intent"
        self.default_iv.mkdir(parents=True)

    def settle(self, text):
        (self.repo / ".devbrew.md").write_text(text, encoding="utf-8")
        self.git("add", "--", ".devbrew.md")
        self.git("commit", "-qm", "settings")
        self.git("push", "-q", "origin", "trunk")
        self.git("remote", "set-head", "origin", "--auto")

    def state(self, *extra):
        cp = subprocess.run([sys.executable, str(STATE_PATH), "context-state", "--topic", "t", "--date", "2026-10-15",
                             "--cwd", str(self.repo), *extra], capture_output=True, text=True, timeout=20)
        return cp.returncode, cp.stdout.strip(), cp.stderr

    def test_state_path_uses_intent_dir(self):
        self.assertEqual(self.state()[:2], (0, str(self.iv / "2026-10-15-t-context.state.md")))

    def test_finished_branch_uses_intent_dir(self):
        (self.iv / "2026-10-15-t-context.md").write_text("---\ntype: context-brief\n---\n", encoding="utf-8")
        self.assertEqual(self.state("--time", "1230")[:2], (0, str(self.iv / "2026-10-15-t-1230-context.state.md")))

    def test_brief_in_default_folder_does_not_shift(self):
        """음의 짝 — 기본 폴더의 끝난 일은 이 레포의 컨텍스트 쌓기가 아니다."""
        (self.default_iv / "2026-10-15-t-context.md").write_text("---\ntype: context-brief\n---\n", encoding="utf-8")
        self.assertEqual(self.state("--time", "1230")[:2], (0, str(self.iv / "2026-10-15-t-context.state.md")))

    def test_migrate_writes_into_intent_dir(self):
        old = self.repo / ".claude" / "spec-distill" / SID / "state.local.md"
        old.parent.mkdir(parents=True)
        old.write_text("---\nsession_id: x\n---\n## R1\n", encoding="utf-8")
        rc, _, _ = run("migrate-legacy", "--session", SID, "--topic", "t", "--date", "2026-10-15", cwd=self.repo)
        self.assertEqual(rc, 0)
        self.assertTrue((self.iv / "2026-10-15-t-context.state.md").is_file())

    def test_resume_candidates_dedup_same_folder(self):
        """옛 키만 있어 두 폴더가 같다 — 같은 후보가 한 번만."""
        self.settle("---\ninterview_dir: notes/\n---\n")
        rec = self.iv / "2026-10-15-t-interview.md"
        rec.write_text("---\ntype: intent-record\n---\n", encoding="utf-8")
        st = self.iv / "2026-10-15-t-brief-interview.state.md"
        st.write_text("---\ntype: interview-state\nseed: 없음\nintent_record: notes/2026-10-15-t-interview.md\n---\n", encoding="utf-8")
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.repo)
        self.assertEqual(last(out), "context-state: ASK")
        self.assertEqual([l for l in out.splitlines() if l.startswith("candidate: ")], ["candidate: %s" % st])

    def test_candidate_in_old_folder_when_keys_differ(self):
        self.settle("---\nintent_dir: notes/\ninterview_dir: oldnotes/\n---\n")
        old = self.repo / "oldnotes"
        old.mkdir()
        rec = self.iv / "2026-10-15-t-intent.md"
        rec.write_text("---\ntype: intent-record\n---\n", encoding="utf-8")
        st = old / "2026-10-15-t-brief-interview.state.md"
        st.write_text("---\ntype: interview-state\nseed: 없음\nintent_record: notes/2026-10-15-t-intent.md\n---\n", encoding="utf-8")
        rc, out, _ = run("entry", "--arg", str(rec), "--session", SID, cwd=self.repo)
        self.assertEqual(last(out), "context-state: ASK")
        self.assertIn("candidate: %s" % st, out)

    def test_broken_settings_refuse(self):
        self.settle("---\nintent_dir: /abs/\n---\n")
        rc, out, err = self.state()
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("의도 폴더를 정하지 못했다", err)


if __name__ == "__main__":
    unittest.main()
