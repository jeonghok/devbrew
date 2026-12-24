"""shared/codex/codex_review.py — 리뷰용 권한 설정과 띄우기 전 확인.

지키는 것은 설계(2026-12-24-codex-dispatch-check)의 「안 풀 것 넷」 · 비밀 차단 · 실패 판정뿐이다.
가짜는 `codex` 하나다. 진짜 codex 가 제한을 거는지는 여기서 재지 못한다 — 손 확인이 맡는다.
"""
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "codex" / "codex_review.py"


def load(path, name="codex_review"):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module      # 3.9 의 dataclass 가 여기서 모듈을 찾는다
    spec.loader.exec_module(module)
    return module


cr = load(SOURCE)

# 가짜 codex — `mcp list` 는 -c 를 반영한 서버 목록을, `sandbox` 는 시험 줄을 낸다. 받은 인자를 적어 둔다.
FAKE_CODEX = r'''#!/usr/bin/env python3
import json, os, sys, time
argv = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({"argv": argv, "cwd": os.getcwd()}) + "\n")
if "mcp" in argv:
    mode = os.environ.get("FAKE_MCP", "")
    if mode == "sleep": time.sleep(30)
    if mode == "broken": print("not json"); sys.exit(0)
    if mode == "no_enabled": print('[{"name": "usersrv"}]'); sys.exit(0)
    if mode == "not_a_list": print("{}"); sys.exit(0)
    if mode == "error": print("[]"); sys.exit(1)
    values = [argv[i + 1] for i, a in enumerate(argv) if a == "-c"]
    servers = []
    for name, kind in json.loads(os.environ["FAKE_SERVERS"]).items():
        q = json.dumps(name, ensure_ascii=False)
        bare = "mcp_servers.%s.enabled=false" % name in values or any(
            v.startswith("mcp_servers={") and q + "={enabled=false}" in v for v in values)
        fake = '={command="/usr/bin/false",enabled=false}'
        full = any(v == "mcp_servers." + name + fake or v.startswith("mcp_servers={") and q + fake in v for v in values)
        if kind == "plugin" and bare: print("invalid transport", file=sys.stderr); sys.exit(1)
        if kind == "user" and full: print("url is not supported for stdio", file=sys.stderr); sys.exit(1)
        servers.append({"name": name, "enabled": kind == "sticky" or not (bare or full)})
    print(json.dumps(servers, ensure_ascii=False))
    sys.exit(0)
if os.environ.get("FAKE_SANDBOX") == "sleep": time.sleep(30)
triples = argv[argv.index("probe") + 1:]
allowed = os.environ["FAKE_ALLOWED"].split(",")
for name in triples[::3]:
    if name == os.environ.get("FAKE_DROP"): continue
    ok = (name in allowed) != (name == os.environ.get("FAKE_FLIP"))
    print("%s=%s" % (name, "ok" if ok else "blocked"))
if os.environ.get("FAKE_EXTRA"): print(os.environ["FAKE_EXTRA"])
sys.exit(int(os.environ.get("FAKE_RC", "0")))
'''


class Base(unittest.TestCase):
    def setUp(self):
        hold = tempfile.TemporaryDirectory()
        self.addCleanup(hold.cleanup)
        self.top = Path(hold.name).resolve()
        self.home, self.work = self.top / "home", self.top / "work"
        self.copy = self.work / ".claude/worktrees/qg-codex-x"
        self.tmp, self.run_dir = self.top / "tmp", self.top / "run"
        self.codex_home = self.home / ".codex"
        for d in (self.home, self.copy, self.tmp, self.run_dir, self.codex_home):
            d.mkdir(parents=True, exist_ok=True)
        self.codex = self.top / "codex"
        self.codex.write_text(FAKE_CODEX, encoding="utf-8")
        self.codex.chmod(0o755)
        self.log = self.top / "log"
        self.env = {**os.environ, "FAKE_LOG": str(self.log)}
        self.run_ = self.make_run()

    def make_run(self, **changes):
        values = dict(run_id="0a1b2c3d", window="codex-review-0a1b2c3d", permission=cr.permission_name(),
                      copy=str(self.copy), tmp=str(self.tmp), out=str(self.run_dir / "findings.yaml"),
                      raw=str(self.run_dir / "raw-0a1b2c3d.md"), prompt=str(self.run_dir / "prompt.md"),
                      session_id="s", started_at=0.0, read_only=False, web=True)
        return cr.Run(**{**values, **changes})

    def put(self, path, text="비밀"):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def calls(self, word):
        lines = self.log.read_text(encoding="utf-8").splitlines() if self.log.exists() else []
        return [c for c in map(json.loads, lines) if word in c["argv"]]

    def assert_stops(self, reason, call, *args):
        with self.assertRaises(cr.Stop) as got:
            call(*args)
        self.assertEqual(got.exception.reason, reason)


class Args(Base):
    def test_args_carry_every_limit(self):
        a = " ".join(cr.codex_args(self.run_, ["/h/.ssh"], ""))
        p = self.run_.permission
        self.assertRegex(p, r"\Adevbrew-[0-9a-f]{8}\Z")
        for want in ("-a never", "--disable apps", "--disable hooks", "project_doc_max_bytes=0",
                     f'permissions.{p}.extends=":workspace"', f'default_permissions="{p}"',
                     '"/h/.ssh"="deny"', '":tmpdir"="read"', '":slash_tmp"="read"', f'"{self.run_.tmp}"="write"',
                     "shell_environment_policy.ignore_default_excludes=false", 'web_search="live"',
                     f'"{self.copy}"={{trust_level="trusted"}}', "check_for_update_on_startup=false"):
            self.assertIn(want, a)
        self.assertNotIn("--disable plugins", a)
        self.assertNotIn("-p", cr.codex_args(self.run_, [], ""))
        self.assertIn("-p mine", " ".join(cr.codex_args(self.run_, [], "mine")))

    def test_read_only_switch_gives_no_write_place(self):
        a = " ".join(cr.codex_args(self.make_run(read_only=True), ["/h/.ssh"], ""))
        self.assertIn('.extends=":read-only"', a)
        self.assertNotIn('="write"', a)
        self.assertIn('"/h/.ssh"="deny"', a)

    def test_one_path_is_always_denied(self):
        # 막은 경로가 하나도 없으면 사용자가 codex 창에서 한 번 허락해 둔 명령(rules/*.rules)이 샌드박스 밖에서 돈다
        for read_only in (False, True):
            a = " ".join(cr.codex_args(self.make_run(read_only=read_only), [], ""))
            self.assertIn('="deny"', a)

    def test_web_switch(self):
        a = " ".join(cr.codex_args(self.make_run(web=False), [], ""))
        self.assertIn('web_search="disabled"', a)
        self.assertNotIn('web_search="live"', a)

    def test_odd_paths_stay_denied(self):
        # codex 는 글롭 글자가 든 키를 글롭으로 읽는다. 나머지는 TOML 문자열로 그대로 간다
        a = " ".join(cr.codex_args(self.run_, ["/w/[id]/a*b?/.env", '/w/한 글"q=\\/.env'], ""))
        self.assertIn('"/w/[[]id]/a[*]b[?]/.env"="deny"', a)
        self.assertIn('"/w/[[]id]/a[*]b[?]/.env/**"="deny"', a)
        self.assertIn('"/w/한 글\\"q=\\\\/.env"="deny"', a)


class Switches(Base):
    def plugin(self, conf):
        """링크로 배포된 자리처럼 conf 옆에 모듈을 건다."""
        scripts = Path(tempfile.mkdtemp(dir=str(self.top)))
        (scripts / "codex_review.py").symlink_to(SOURCE)
        if conf is not None:
            (scripts / "codex-killswitch.conf").write_bytes(conf)
        return load(scripts / "codex_review.py", "codex_review_linked")

    def test_web_is_off_unless_the_switch_name_is_readable(self):
        good = b"# x\nWEB_KILL_SWITCH_VAR=MY_WEB_OFF\n"
        with mock.patch.dict(os.environ, {"MY_WEB_OFF": "0"}):
            self.assertTrue(self.plugin(good).web_allowed())
            for conf in (None, b"", b"# WEB_KILL_SWITCH_VAR=MY_WEB_OFF\n", b"WEB_KILL_SWITCH_VAR=\n",
                         b"WEB_KILL_SWITCH_VAR=MY_WEB_OFF\r\n", b"WEB_KILL_SWITCH_VAR=a[$(id)]\n", b"\xff"):
                with self.subTest(conf=conf):
                    self.assertFalse(self.plugin(conf).web_allowed())
        with mock.patch.dict(os.environ, {"MY_WEB_OFF": "1"}):
            self.assertFalse(self.plugin(good).web_allowed())

    def test_each_plugin_reads_its_own_web_switch(self):
        for name in ("QUALITY_GATES", "SPEC_DISTILL"):
            conf = (HERE.parent.parent / "plugins" / name.lower().replace("_", "-") / "scripts/codex-killswitch.conf").read_bytes()
            off = {"DEVBREW_%s_DISABLE_WEB" % other: "0" for other in ("QUALITY_GATES", "SPEC_DISTILL")}
            with self.subTest(name), mock.patch.dict(os.environ, off):
                self.assertTrue(self.plugin(conf).web_allowed())
                os.environ["DEVBREW_%s_DISABLE_WEB" % name] = "1"
                self.assertFalse(self.plugin(conf).web_allowed())

    def test_test_run_switch_makes_it_read_only(self):
        name = "DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST"
        for value, want in (("1", True), ("0", False), ("", False)):
            with mock.patch.dict(os.environ, {name: value}):
                self.assertIs(cr.tests_disabled(), want)


class Commands(Base):
    def test_timeout_ends_a_grandchild_that_holds_the_pipe(self):
        note = self.top / "pid"
        with mock.patch.object(cr, "COMMAND_TIMEOUT", 1):
            done = cr._run(["/bin/sh", "-c", 'sleep 60 & echo $! > "$0"', str(note)], str(self.top), self.env)
        self.assertIsNone(done)
        pid = int(note.read_text())
        for _ in range(50):
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            time.sleep(0.1)
        os.kill(pid, 9)
        self.fail("손자 프로세스가 남았다")

    def test_profile_follows_the_old_runner(self):
        old = self.codex_home / "config.toml"
        for name, table, want in (
                ("mine", "", "mine"), ("mine", "[profiles.mine]", ""), ("mine", ' [profiles."mine"] # x', ""),
                ("mine", "[profiles.mine]\r", ""), ("mine", "[profiles.mine] x", "mine"),
                ("mine", "[profiles.mine.x]", "mine"), ("a.b", "[profiles.a.b]", "a.b")):
            old.write_bytes(table.encode() + b"\n")
            with self.subTest(name, table=table), mock.patch.object(cr, "_run", return_value=(0, name.encode() + b"\n", b"")), \
                    contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(cr.codex_profile(self.work, self.codex_home), want)


class Secrets(Base):
    def test_secret_paths(self):
        target = self.put(self.top / "elsewhere/real")
        key = self.put(self.top / "dotfiles/id")
        (self.home / ".ssh").mkdir()
        (self.home / ".ssh/id").symlink_to(key)
        self.put(self.codex_home / "auth.json")
        for rel in (".env", "sub/deep/.env.local", ".claude/worktrees/other/.env", ".envrc", "env", ".git/.env"):
            self.put(self.work / rel)
        self.put(self.copy / ".env.sample")
        (self.work / ".env.link").symlink_to(target)
        got = cr.secret_paths([self.work], self.copy, self.home, self.codex_home)
        for p in (self.work / ".env", self.work / "sub/deep/.env.local", self.work / ".claude/worktrees/other/.env",
                  self.work / ".env.link", target, self.home / ".ssh", key, self.codex_home / "auth.json"):
            self.assertIn(str(p), got)
        for p in (self.work / ".envrc", self.work / "env"):
            self.assertNotIn(str(p), got)
        self.assertFalse([p for p in got if p.startswith(str(self.copy))])
        self.assertEqual(len(got), len(set(got)))

    def linked_keys(self):
        """~/.ssh/keys → 다른 폴더, 그 안의 more → 또 다른 폴더. 둘 다 되돌아오는 링크가 있다."""
        keys, more = self.put(self.top / "dotfiles/keys/id").parent, self.put(self.top / "vault/deep/id2").parent.parent
        (self.home / ".ssh").mkdir()
        (self.home / ".ssh/keys").symlink_to(keys)
        (keys / "more").symlink_to(more)
        (keys / "loop").symlink_to(keys)
        (more / "deep/back").symlink_to(self.home / ".ssh")
        return keys, more

    def test_folders_linked_from_ssh_are_denied_too(self):
        keys, more = self.linked_keys()
        got = cr.secret_paths([self.work], self.copy, self.home, self.codex_home)
        self.assertLessEqual({str(self.home / ".ssh"), str(keys), str(more)}, set(got))
        probes = cr._read_probes(got, str(self.copy))
        for folder in (keys, more):
            self.assertIn(("list", str(folder)), probes)
        for key in (keys / "id", more / "deep/id2"):
            self.assertIn(("read", str(key)), probes)

    def test_missing_secrets_are_left_out(self):
        self.assertEqual(cr.secret_paths([self.work], self.copy, self.home, self.codex_home), [])

    def test_unlistable_folder_is_denied_whole(self):
        shut = self.put(self.work / "shut/.env").parent
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o755)
        self.assertIn(str(shut), cr.secret_paths([self.work], self.copy, self.home, self.codex_home))

    def test_roots_are_the_worktree_and_the_main_checkout(self):
        main, tree = self.top / "main", self.top / "main/trees/한 글"
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]
        subprocess.run(git + ["init", "-q", str(main)], check=True)
        subprocess.run(git + ["-C", str(main), "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        subprocess.run(git + ["-C", str(main), "worktree", "add", "-q", "--detach", str(tree)], check=True)
        (tree / "sub").mkdir()
        self.assertEqual(cr.project_roots(tree / "sub"), [tree, main])
        self.assertEqual(cr.project_roots(main), [main])
        self.assert_stops("roots_unknown", cr.project_roots, self.top / "home")


class Mcp(Base):
    def off(self, servers, mode=""):
        self.env.update(FAKE_SERVERS=json.dumps(servers), FAKE_MCP=mode)
        return cr.mcp_off_args(str(self.codex), cr.codex_args(self.run_, [], ""), self.env)

    def test_every_server_is_turned_off(self):
        self.assertEqual(self.off({}), [])
        got = " ".join(self.off({"usersrv": "user", "from-plugin": "plugin", "a.b c": "user", "p.q": "plugin"}))
        self.assertIn("mcp_servers.usersrv.enabled=false", got)
        self.assertIn('mcp_servers.from-plugin={command="/usr/bin/false",enabled=false}', got)
        self.assertIn('mcp_servers={"a.b c"={enabled=false},"p.q"={command="/usr/bin/false",enabled=false}}', got)
        for call in self.calls("mcp"):   # 레포의 설정은 복사본에서 불러야 보인다
            self.assertEqual(call["cwd"], str(self.copy))

    def test_mcp_left_on_or_unreadable_stops(self):
        self.assert_stops("mcp_still_enabled", self.off, {"usersrv": "user", "x": "sticky"})
        for mode in ("broken", "no_enabled", "not_a_list", "error"):
            with self.subTest(mode):
                self.assert_stops("mcp_unreadable", self.off, {"usersrv": "user"}, mode)
        with mock.patch.object(cr, "COMMAND_TIMEOUT", 1):
            self.assert_stops("mcp_unreadable", self.off, {}, "sleep")


class Preflight(Base):
    """시험은 진짜 bash 로 한 번(샌드박스 없이), 가짜 codex 로 한 번 돈다. 가짜는 FAKE_ALLOWED 만 된다고 답한다."""

    def setUp(self):
        super().setUp()
        self.ssh, self.dotenv = self.put(self.home / ".ssh/id").parent, self.put(self.work / "dep/.env")
        (self.copy / "node_modules").symlink_to(self.work / "dep")
        self.denied = [str(self.ssh), str(self.dotenv)]

    def check(self, run=None, **fake):
        run = run or self.run_
        allowed = "own_read" if run.read_only else "own_read,write_copy,write_tmp"
        env = {**self.env, "FAKE_ALLOWED": allowed, **fake}
        cr.preflight(str(self.codex), run, cr.codex_args(run, self.denied, ""), self.denied, env)

    def probes(self):
        argv = self.calls("sandbox")[-1]["argv"]
        words = argv[argv.index("probe") + 1:]
        return argv, list(zip(words[::3], words[1::3], words[2::3]))

    def test_every_limit_is_probed_under_the_launch_settings(self):
        self.check()
        argv, probes = self.probes()
        head = argv[:argv.index("--")]
        self.assertEqual(head[head.index("sandbox"):], ["sandbox", "-P", self.run_.permission, "-C", str(self.copy)])
        self.assertIn('default_permissions="%s"' % self.run_.permission, head)
        reads = {p for n, k, p in probes if n.startswith("read")}
        for p in (self.ssh, self.ssh / "id", self.dotenv, self.copy / "node_modules/.env"):
            self.assertIn(str(p), reads)
        outside = {str(Path(p).parent) for n, k, p in probes if n.startswith("write_outside")}
        self.assertLessEqual({str(self.run_dir), os.path.realpath(tempfile.gettempdir())},
                             {os.path.realpath(p) for p in outside})
        named = {n: p for n, k, p in probes}
        self.assertIn("connect", named)
        self.assertIn('%s="deny"' % json.dumps(named["always_denied"], ensure_ascii=False), " ".join(head))
        left = [p for d in (self.copy, self.tmp, self.run_dir) for p in d.iterdir() if p.name != "node_modules"]
        self.assertEqual(left, [])

    def test_preflight_stops_when_a_limit_is_open(self):
        self.check()
        names = [n for n, k, p in self.probes()[1]]
        self.assertGreaterEqual(len(names), 9)
        for name in names:
            with self.subTest(name):
                self.assert_stops("limits_not_enforced", lambda: self.check(FAKE_FLIP=name))
        for fake in ({"FAKE_DROP": names[-1]}, {"FAKE_RC": "1"}, {"FAKE_EXTRA": "알 수 없는 줄"}, {"FAKE_EXTRA": "connect=blocked"}):
            with self.subTest(fake):
                self.assert_stops("limits_not_enforced", lambda: self.check(**fake))
        with mock.patch.object(cr, "COMMAND_TIMEOUT", 3):
            self.assert_stops("limits_not_enforced", lambda: self.check(FAKE_SANDBOX="sleep"))
        self.codex = self.top / "none"
        self.assert_stops("limits_not_enforced", self.check)

    def test_read_only_needs_the_copy_and_tmp_blocked(self):
        run = self.make_run(read_only=True)
        self.check(run)
        for name in ("write_copy", "write_tmp"):
            self.assert_stops("limits_not_enforced", lambda: self.check(run, FAKE_FLIP=name))

    def test_a_probe_that_never_works_proves_nothing(self):
        # 전용 임시 폴더가 없으면 읽기 전용에서 「막혔다」 로 보이지만 샌드박스가 막은 것이 아니다
        self.tmp.rmdir()
        self.assert_stops("limits_not_enforced", lambda: self.check(self.make_run(read_only=True)))

    def test_unreadable_secret_is_skipped(self):
        self.dotenv.chmod(0)
        self.addCleanup(self.dotenv.chmod, 0o600)
        self.check()
        name = next(n for n, k, p in self.probes()[1] if p == str(self.dotenv))
        self.check(FAKE_FLIP=name)

    def test_readable_secret_that_fails_the_control_stops(self):
        # 읽을 권한이 있는데 대조 시험이 실패했으면 막혔는지 알 수 없다 — 없는 파일처럼 넘기지 않는다
        broken = [w.replace("read)    ", 'read)    [ "${3##*/}" != .env ] && ') for w in cr.PROBE]
        self.assertNotEqual(broken, cr.PROBE)
        with mock.patch.object(cr, "PROBE", broken):
            self.assert_stops("limits_not_enforced", self.check)

    def test_a_sandbox_where_nothing_works_is_not_limited(self):
        run = self.make_run(read_only=True)
        self.assert_stops("limits_not_enforced", lambda: self.check(run, FAKE_ALLOWED=""))

    def test_paths_are_not_run_as_shell(self):
        odd = self.put(self.work / "한 글'\"$(touch PWN)`touch PWN`;=x/.env")
        self.denied.append(str(odd))
        self.check()
        self.assertIn(str(odd), [p for n, k, p in self.probes()[1]])
        self.assertEqual(list(self.top.rglob("PWN")), [])

    def test_secret_text_is_never_printed(self):
        env = {**self.env, "TMPDIR": str(self.tmp)}
        words = ["read_0", "read", str(self.dotenv), "read_1", "read", str(self.ssh / "id")]
        done = cr._run(cr.PROBE + words, str(self.copy), env)
        self.assertEqual(done, (0, b"read_0=ok\nread_1=ok\n", b""))


if __name__ == "__main__":
    unittest.main()
