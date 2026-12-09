"""shared/workspace/workspace.py — 작업 자리 약속(뿌리 · 레포 자리 · 소유 · 목록).

모든 시험은 격리된 HOME · 전역 git 설정 안에서 돈다. 진짜 ~/.gitconfig 는 건드리지 않으며,
클래스가 끝날 때 그 파일의 mtime · 크기가 그대로인지 스스로 확인한다.
"""
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
MODULE = os.path.join(HERE, "..", "workspace", "workspace.py")

SAFE_PATH = "/usr/bin:/bin:/usr/sbin:/sbin"

# 가짜 hc — `exec --on S [--cwd D] [--timeout N] cmd…` 를 받아 서버 설정으로 cmd 를 돌리고
# 그 종료 코드를 그대로 낸다. `ls --json --all` 은 $FAKE_HC_LS 파일을 그대로 낸다.
FAKE_HC = r"""#!/bin/bash
sub="$1"; shift
case "$sub" in
  exec)
    cwd=""
    while [ $# -gt 0 ]; do
      case "$1" in
        --on) shift 2 ;;
        --cwd) cwd="$2"; shift 2 ;;
        --timeout) shift 2 ;;
        --) shift; break ;;
        *) break ;;
      esac
    done
    if [ -n "$cwd" ]; then cd "$cwd" || exit 126; fi
    GIT_CONFIG_GLOBAL="$FAKE_SERVER_GITCONFIG" exec "$@"
    ;;
  ls)
    cat "$FAKE_HC_LS"
    ;;
  *)
    echo "fake hc: unsupported $sub" >&2
    exit 64
    ;;
esac
"""


class IsolatedGit(unittest.TestCase):
    """격리된 HOME · 전역 git 설정으로 모듈을 subprocess 로 부르는 공통 바탕."""

    REAL_GITCONFIG = os.path.expanduser("~/.gitconfig")

    @classmethod
    def _real_stat(cls):
        try:
            st = os.stat(cls.REAL_GITCONFIG)
        except OSError:
            return None
        return (st.st_mtime_ns, st.st_size)

    @classmethod
    def setUpClass(cls):
        cls._real_before = cls._real_stat()

    @classmethod
    def tearDownClass(cls):
        assert cls._real_stat() == cls._real_before, "진짜 ~/.gitconfig 가 시험 중에 바뀌었다"

    def setUp(self):
        self.t = Path(tempfile.mkdtemp(prefix="ws-test-")).resolve()
        self.addCleanup(shutil.rmtree, str(self.t), True)
        self.home = self.t / "home"
        self.home.mkdir()
        self.gitconfig = self.t / "gitconfig"
        self.server_gitconfig = self.t / "server-gitconfig"
        self.fake_bin = self.t / "bin"
        self.fake_bin.mkdir()
        hc = self.fake_bin / "hc"
        hc.write_text(FAKE_HC, encoding="utf-8")
        hc.chmod(hc.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        self.fake_ls = self.t / "hc-ls.json"
        self.fake_ls.write_text("[]", encoding="utf-8")

    def env(self, env_extra=None):
        env = {
            "HOME": str(self.home),
            "GIT_CONFIG_GLOBAL": str(self.gitconfig),
            "GIT_CONFIG_NOSYSTEM": "1",
            "PATH": str(self.fake_bin) + ":" + SAFE_PATH,
            "FAKE_SERVER_GITCONFIG": str(self.server_gitconfig),
            "FAKE_HC_LS": str(self.fake_ls),
            "LC_ALL": "C.UTF-8",
        }
        if env_extra:
            env.update(env_extra)
        return env

    def cli(self, *args, env_extra=None, cwd=None):
        p = subprocess.run(
            [sys.executable, MODULE] + list(args),
            env=self.env(env_extra),
            cwd=str(cwd or self.t),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        return p.returncode, p.stdout, p.stderr

    def _git(self, config_file, *args):
        env = self.env()
        env["GIT_CONFIG_GLOBAL"] = str(config_file)
        p = subprocess.run(
            ["git"] + list(args),
            env=env,
            cwd=str(self.t),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        return p.returncode, p.stdout

    def git_global(self, key, value):
        rc, _ = self._git(self.gitconfig, "config", "--global", key, value)
        self.assertEqual(rc, 0)

    def git_global_get(self, key):
        rc, out = self._git(self.gitconfig, "config", "--global", "--get", key)
        return out.strip() if rc == 0 else None

    def global_keys(self):
        rc, out = self._git(self.gitconfig, "config", "--global", "--name-only", "--list")
        return set(out.split()) if rc == 0 else set()

    def server_set(self, key, value):
        rc, _ = self._git(self.server_gitconfig, "config", "--global", key, value)
        self.assertEqual(rc, 0)

    def server_get(self, key):
        rc, out = self._git(self.server_gitconfig, "config", "--global", "--get", key)
        return out.strip() if rc == 0 else None


class RootTests(IsolatedGit):
    def test_root_missing_is_rc1_not_empty_success(self):
        rc, out, err = self.cli("root")
        self.assertEqual(rc, 1)
        self.assertEqual(out.strip(), "")

    def test_set_root_writes_only_that_key(self):
        self.git_global("user.name", "keep-me")
        rc, out, _ = self.cli("set-root", str(self.t / "ws"))
        self.assertEqual(rc, 0)
        self.assertTrue((self.t / "ws").is_dir())
        self.assertEqual(self.cli("root")[1].strip(), str((self.t / "ws").resolve()))
        self.assertEqual(self.git_global_get("user.name"), "keep-me")
        self.assertEqual(self.global_keys(), {"user.name", "devbrew.workspaceroot"})

    def test_set_root_prints_the_command_it_ran(self):
        rc, out, _ = self.cli("set-root", str(self.t / "ws"))
        self.assertEqual(rc, 0)
        lines = out.strip().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn("devbrew.workspaceRoot", lines[0])
        self.assertIn(str((self.t / "ws").resolve()), lines[0])

    def test_set_root_relative_becomes_absolute(self):
        rc, _, _ = self.cli("set-root", "ws", cwd=self.t)
        self.assertEqual(rc, 0)
        stored = self.git_global_get("devbrew.workspaceRoot")
        self.assertEqual(stored, str((self.t / "ws").resolve()))
        self.assertTrue(os.path.isabs(stored))

    def test_set_root_failure_is_rc4(self):
        blocker = self.t / "file"
        blocker.write_text("x", encoding="utf-8")
        rc, _, err = self.cli("set-root", str(blocker / "sub"))
        self.assertEqual(rc, 4)
        self.assertIsNone(self.git_global_get("devbrew.workspaceRoot"))

    def test_root_on_server_reads_server_key_not_local(self):
        self.git_global("devbrew.workspaceRoot", "/local/root")
        self.server_set("devbrew.workspaceRoot", "/srv/root")
        rc, out, _ = self.cli("root", "--on", "box")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), "/srv/root")
        self.assertEqual(self.cli("root")[1].strip(), "/local/root")

    def test_root_on_server_without_key_is_rc1(self):
        self.git_global("devbrew.workspaceRoot", "/local/root")
        self.server_gitconfig.write_text("", encoding="utf-8")
        rc, out, _ = self.cli("root", "--on", "box")
        self.assertEqual(rc, 1)
        self.assertEqual(out.strip(), "")

    def test_root_on_server_without_hc_is_rc4(self):
        rc, out, err = self.cli("root", "--on", "box", env_extra={"PATH": SAFE_PATH})
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertIn("hc", err)

    def test_set_root_on_server_writes_server_key_and_makes_dir(self):
        target = self.t / "srv-ws"
        rc, out, _ = self.cli("set-root", str(target), "--on", "box")
        self.assertEqual(rc, 0)
        self.assertTrue(target.is_dir())
        self.assertEqual(self.server_get("devbrew.workspaceRoot"), str(target))
        self.assertIsNone(self.git_global_get("devbrew.workspaceRoot"))
        self.assertEqual(len(out.strip().splitlines()), 1)
        self.assertIn("hc exec --on box", out)

    def test_empty_on_is_usage_error_and_never_touches_local(self):
        for blank in ("", "  "):
            rc, out, _ = self.cli("root", "--on", blank)
            self.assertEqual(rc, 2, blank)
            self.assertEqual(out.strip(), "")
            target = self.t / "leak"
            rc, _, _ = self.cli("set-root", str(target), "--on", blank)
            self.assertEqual(rc, 2, blank)
            self.assertFalse(target.exists())
            self.assertIsNone(self.git_global_get("devbrew.workspaceRoot"))

    def test_set_root_on_server_rejects_relative_path(self):
        rc, _, _ = self.cli("set-root", "ws", "--on", "box")
        self.assertEqual(rc, 2)
        self.assertIsNone(self.server_get("devbrew.workspaceRoot"))

    def test_usage_error_is_rc2(self):
        rc, _, _ = self.cli("set-root")
        self.assertEqual(rc, 2)
        rc, _, _ = self.cli("no-such-command")
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
