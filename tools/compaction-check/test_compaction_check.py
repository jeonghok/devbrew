"""compaction_check.py 의 명령줄 · 종료 코드 · 결과 JSON 을 가짜 claude 로 확인한다. 모델은 부르지 않는다.

바깥 경계가 명령줄 · 종료 코드라 케이스마다 스크립트를 띄운다.
POSIX(macOS · Linux) 전용이다 — 프로세스 묶음을 다룬다.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "compaction_check.py")
PROBE = os.path.join(HERE, "probe-plugin")
SID = "11111111-2222-4333-8444-555555555555"

# 받은 글마다 result 를 내고, /compact 를 받거나 압축 창이 낮으면 기록에 압축 줄을 남긴다.
FAKE = r'''#!%s
import json, os, subprocess, sys, time
argv = sys.argv[1:]
sid = argv[argv.index("--session-id" if "--session-id" in argv else "--resume") + 1]
folder = os.path.join(os.environ["CLAUDE_CONFIG_DIR"], "projects", "w")
os.makedirs(folder, exist_ok=True)
calls = os.path.join(os.environ["CLAUDE_CONFIG_DIR"], "calls.jsonl")
low = [os.environ.get(k) for k in ("CLAUDE_CODE_AUTO_COMPACT_WINDOW", "CLAUDE_AUTOCOMPACT_PCT_OVERRIDE")]
got = []
def record(d):
    with open(os.path.join(folder, sid + ".jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
def compact(trigger):
    record({"type": "system", "subtype": "compact_boundary", "compactMetadata": {"trigger": trigger}})
    with open(os.environ["COMPACTION_CHECK_HOOKLOG"], "a", encoding="utf-8") as f:
        for s in (sid, "another-session"):
            f.write(json.dumps({"source": "compact", "session_id": s}) + "\n")
def save():
    with open(calls, "a", encoding="utf-8") as f:
        f.write(json.dumps({"argv": argv, "low": low, "messages": got, "cwd": os.getcwd()}) + "\n")
for line in sys.stdin:
    text = json.loads(line)["message"]["content"]
    got.append(text)
    if text == "DIE":
        print("fake claude: boom", file=sys.stderr)
        sys.exit(5)
    if text == "HANG":
        child = subprocess.Popen(["sleep", "60"])
        with open(os.path.join(os.environ["CLAUDE_CONFIG_DIR"], "pids"), "w", encoding="utf-8") as f:
            f.write("%%d %%d" %% (os.getpid(), child.pid))
        time.sleep(60)
    if text == "/compact":
        compact("manual")
    else:
        record({"type": "user", "message": {"content": text}})
        record({"type": "assistant", "message": {"content": [{"type": "text", "text": "a\u2028" + text}]}})
    bad = text == "ERR"
    print(json.dumps({"type": "result", "is_error": bad, "result": "limit reached" if bad else text}), flush=True)
if low[0]:
    compact("auto")
save()
''' % sys.executable


class Cli(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = os.path.realpath(tmp.name)
        self.work = os.path.join(self.root, "work dir")
        self.config = os.path.join(self.root, "config")
        bindir = os.path.join(self.root, "bin")
        for d in (self.work, self.config, bindir):
            os.mkdir(d)
        fake = os.path.join(bindir, "claude")
        with open(fake, "w", encoding="utf-8") as f:
            f.write(FAKE)
        os.chmod(fake, 0o755)
        self.env = dict(os.environ, PATH=bindir + os.pathsep + os.environ["PATH"],
                        CLAUDE_CONFIG_DIR=self.config, PYTHONDONTWRITEBYTECODE="1",
                        CLAUDE_CODE_AUTO_COMPACT_WINDOW="7", CLAUDE_AUTOCOMPACT_PCT_OVERRIDE="7")

    def check(self, *args, plugin=PROBE):
        base = [sys.executable, SCRIPT, "--plugin-dir", plugin, "--model", "haiku",
                "--workdir", self.work, "--session-id", SID]
        return subprocess.run(base + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              universal_newlines=True, encoding="utf-8", env=self.env, timeout=60)

    def calls(self):
        with open(os.path.join(self.config, "calls.jsonl"), encoding="utf-8") as f:
            return [json.loads(line) for line in f]

    def test_same_manual(self):
        p = self.check("--skill", "/bigprobe", "--skill", "/smallprobe", "--then", "go",
                       "--case", "same", "--compact", "manual")
        self.assertEqual(p.returncode, 0, p.stderr)
        (call,) = self.calls()
        self.assertEqual(call["messages"], ["/bigprobe", "/smallprobe", "/compact", "go"])
        self.assertEqual(call["cwd"], self.work)
        self.assertEqual(call["low"], [None, None])
        out = json.loads(p.stdout)
        self.assertEqual((out["case"], out["compact"], out["session_id"]), ("same", "manual", SID))
        self.assertEqual([c["trigger"] for c in out["compactions"]], ["manual"])
        self.assertEqual(out["compactions"][0]["dropped_skills"], ["bigprobe", "smallprobe"])
        self.assertEqual(out["hook_events"], [{"source": "compact", "agent_id": None}])
        self.assertEqual(out["final_text"], "a\u2028go")

    def test_resume_splits_the_process(self):
        p = self.check("--skill", "/a", "--then", "b", "--then", "c", "--compact-after", "2",
                       "--case", "resume", "--compact", "manual")
        self.assertEqual(p.returncode, 0, p.stderr)
        first, second = self.calls()
        self.assertEqual((first["messages"], second["messages"]), (["/a", "b"], ["/compact", "c"]))
        self.assertEqual(first["argv"][-2:], ["--session-id", SID])
        self.assertEqual(second["argv"][-2:], ["--resume", SID])

    def test_keeps_permission_checks_and_leaves_user_settings_out(self):
        self.check("--skill", "/a", "--then", "b", "--case", "resume", "--compact", "manual")
        calls = self.calls()
        self.assertEqual(len(calls), 2)
        for argv in (call["argv"] for call in calls):
            with self.subTest(argv=argv):
                # claude --help 에서 권한 확인을 끄는 옵션은 셋이고 이름마다 이 낱말이 있다.
                self.assertEqual([a for a in argv if "permission" in a.lower()], [])
                self.assertEqual(argv[argv.index("--setting-sources") + 1], "project")

    def test_auto_lowers_the_window(self):
        self.assertEqual(self.check("--skill", "/a", "--then", "b", "--case", "resume",
                                    "--compact", "auto").returncode, 0)
        self.assertEqual(self.check("--skill", "/a", "--case", "same", "--compact", "auto",
                                    "--window", "90000", "--pct", "30").returncode, 0)
        self.assertEqual([c["low"] for c in self.calls()],
                         [[None, None], ["100000", "45"], ["90000", "30"]])
        self.assertEqual([c["messages"] for c in self.calls()], [["/a"], ["b"], ["/a"]])

    def test_subagent_case_looks_at_the_subagent(self):
        out = os.path.join(self.root, "out.json")
        p = self.check("--then", "use an agent", "--case", "subagent", "--compact", "auto",
                       "--tools", "Read,Agent", "--out", out)
        self.assertEqual((p.returncode, p.stdout), (1, ""))  # 가짜는 본체에서만 압축한다
        self.assertIn("압축이 일어나지 않았다", p.stderr)
        self.assertIn("claude-stderr-%s.log" % SID, p.stderr)
        with open(out, encoding="utf-8") as f:
            self.assertEqual([c["transcript"] for c in json.load(f)["compactions"]], ["main"])
        argv = self.calls()[0]["argv"]
        self.assertEqual(argv[argv.index("--tools") + 1], "Read,Agent")
        self.assertEqual(argv[argv.index("--allowedTools") + 1], "Read,Agent")

    def test_probe_plugin_is_copied_and_filled(self):
        self.check("--skill", "/bigprobe", "--case", "same", "--compact", "manual")
        argv = self.calls()[0]["argv"]
        copy = argv[argv.index("--plugin-dir") + 1]
        self.assertEqual(copy, os.path.join(self.work, "probe-plugin"))
        for name, size in (("bigprobe", 70000), ("smallprobe", 5000)):
            self.assertGreater(os.path.getsize(os.path.join(copy, "skills", name, "SKILL.md")), size)
        self.check("--skill", "/x", "--case", "same", "--compact", "manual", plugin=self.config)
        argv = self.calls()[1]["argv"]
        self.assertEqual(argv[argv.index("--plugin-dir") + 1], self.config)

    def test_early_exit_is_3_with_stderr(self):
        p = self.check("--skill", "/a", "--then", "DIE", "--case", "same", "--compact", "manual")
        self.assertEqual((p.returncode, p.stdout), (3, ""))
        self.assertIn("fake claude: boom", p.stderr)
        with open(os.path.join(self.work, "claude-stderr-%s.log" % SID), encoding="utf-8") as f:
            self.assertIn("fake claude: boom", f.read())

    def test_error_answer_is_told(self):
        p = self.check("--skill", "/a", "--then", "ERR", "--case", "same", "--compact", "manual")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("limit reached", p.stderr)
        # 답의 글이 같아도 오류가 아니면 알리지 않는다.
        p = self.check("--skill", "/a", "--then", "limit reached", "--case", "same", "--compact", "manual")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn("limit reached", p.stderr)

    def test_hang_is_3_and_nothing_stays_running(self):
        p = self.check("--skill", "/a", "--then", "HANG", "--case", "same", "--compact", "manual",
                       "--turn-timeout", "2")
        self.assertEqual((p.returncode, p.stdout), (3, ""))
        self.assertIn("--turn-timeout", p.stderr)
        with open(os.path.join(self.config, "pids"), encoding="utf-8") as f:
            pids = [int(n) for n in f.read().split()]
        self.assertEqual(len(pids), 2)
        until = time.monotonic() + 5
        while any(map(alive, pids)) and time.monotonic() < until:
            time.sleep(0.05)
        self.assertEqual([n for n in pids if alive(n)], [])

    def test_missing_transcript_is_3(self):
        fake = os.path.join(self.root, "bin", "claude")
        with open(fake, "w", encoding="utf-8") as f:
            f.write(FAKE.replace('"projects", "w"', '"elsewhere"'))
        p = self.check("--skill", "/a", "--case", "same", "--compact", "manual")
        self.assertEqual((p.returncode, p.stdout), (3, ""))
        self.assertIn("대화 기록을 찾지 못했다", p.stderr)

    def test_usage_errors_do_not_start_claude(self):
        for args in (["--skill", "/a", "--case", "subagent", "--compact", "manual"],
                     ["--case", "same", "--compact", "auto"],
                     ["--skill", "a", "--case", "same", "--compact", "auto"],
                     ["--skill", "/a", "--case", "resume", "--compact", "auto"],
                     ["--skill", "/a", "--compact-after", "0", "--case", "same", "--compact", "manual"],
                     ["--skill", "/a", "--compact-after", "2", "--case", "same", "--compact", "manual"],
                     ["--skill", "/a", "--case", "same", "--compact", "auto", "--session-id", "x"],
                     ["--skill", "/a", "--case", "same", "--compact", "auto",
                      "--workdir", os.path.join(self.root, "none")],
                     ["--skill", "/a", "--case", "same", "--compact", "auto",
                      "--plugin-dir", os.path.join(self.root, "none")]):
            with self.subTest(args=args):
                self.assertEqual(self.check(*args).returncode, 2)
        self.assertFalse(os.path.exists(os.path.join(self.config, "calls.jsonl")))


def alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


if __name__ == "__main__":
    unittest.main()
