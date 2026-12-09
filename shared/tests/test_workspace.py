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


class RepoPathTests(IsolatedGit):
    def make_repo(self, path, origin):
        """path 에 git 레포를 만들고 origin 을 건다(origin 이 None 이면 걸지 않는다)."""
        rc, _ = self._git(self.gitconfig, "init", "-q", str(path))
        self.assertEqual(rc, 0)
        (Path(path) / "keep.txt").write_text("x", encoding="utf-8")
        if origin is not None:
            rc, _ = self._git(self.gitconfig, "-C", str(path), "remote", "add", "origin", origin)
            self.assertEqual(rc, 0)

    def snapshot(self, folder):
        """폴더 안 모든 항목의 (상대경로, mtime_ns, 크기) — 건드렸는지 가리는 데 쓴다."""
        seen = []
        for dirpath, dirnames, filenames in os.walk(str(folder)):
            for name in sorted(dirnames + filenames):
                full = os.path.join(dirpath, name)
                st = os.stat(full)
                seen.append((os.path.relpath(full, str(folder)), st.st_mtime_ns, st.st_size))
        st = os.stat(str(folder))
        seen.append((".", st.st_mtime_ns, 0))
        return sorted(seen)

    def test_repo_path_joins_root(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        rc, out, _ = self.cli("repo-path", "devbrew")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(root / "devbrew"))
        self.assertFalse(root.exists())
        self.assertFalse((root / "devbrew").exists())

    def test_repo_path_same_origin_ok(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        self.make_repo(root / "devbrew", "https://example.com/u.git")
        rc, out, _ = self.cli("repo-path", "devbrew", "--origin", "https://example.com/u.git")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(root / "devbrew"))

    def test_repo_path_existing_folder_without_origin_arg_is_ok(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        (root / "devbrew").mkdir(parents=True)
        rc, out, _ = self.cli("repo-path", "devbrew")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(root / "devbrew"))

    def test_repo_path_other_origin_refused_untouched(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        self.make_repo(root / "devbrew", "https://example.com/a.git")
        before = self.snapshot(root / "devbrew")
        rc, out, err = self.cli("repo-path", "devbrew", "--origin", "https://example.com/b.git")
        self.assertEqual(rc, 3)
        self.assertEqual(out.strip(), "")
        self.assertIn("https://example.com/a.git", err)
        self.assertIn("https://example.com/b.git", err)
        self.assertEqual(self.snapshot(root / "devbrew"), before)

    def test_repo_path_folder_without_origin_is_refused_untouched(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        (root / "plain").mkdir(parents=True)
        (root / "plain" / "f.txt").write_text("x", encoding="utf-8")
        self.make_repo(root / "norigin", None)
        for name in ("plain", "norigin"):
            before = self.snapshot(root / name)
            rc, out, err = self.cli("repo-path", name, "--origin", "https://example.com/b.git")
            self.assertEqual(rc, 3, name)
            self.assertEqual(out.strip(), "", name)
            self.assertIn("https://example.com/b.git", err, name)
            self.assertEqual(self.snapshot(root / name), before, name)

    def test_repo_path_missing_folder_with_origin_arg_is_path_only(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        rc, out, _ = self.cli("repo-path", "devbrew", "--origin", "https://example.com/u.git")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(root / "devbrew"))
        self.assertFalse((root / "devbrew").exists())

    def test_repo_path_plain_folder_inside_outer_repo_does_not_inherit_origin(self):
        outer = self.t / "outer"
        self.make_repo(outer, "https://example.com/x.git")
        (outer / "plain").mkdir()
        self.git_global("devbrew.workspaceRoot", str(outer))
        before = self.snapshot(outer / "plain")
        rc, out, err = self.cli("repo-path", "plain", "--origin", "https://example.com/x.git")
        self.assertEqual(rc, 3)
        self.assertEqual(out.strip(), "")
        self.assertEqual(self.snapshot(outer / "plain"), before)
        # 짝: 같은 바깥 레포 안이라도 제 몫의 레포이면 통과한다
        self.make_repo(outer / "inner", "https://example.com/x.git")
        rc, out, _ = self.cli("repo-path", "inner", "--origin", "https://example.com/x.git")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(outer / "inner"))

    def test_repo_path_on_server_plain_folder_inside_outer_repo_is_refused(self):
        outer = self.t / "srv-outer"
        self.make_repo(outer, "https://example.com/x.git")
        (outer / "plain").mkdir()
        self.server_set("devbrew.workspaceRoot", str(outer))
        rc, out, _ = self.cli("repo-path", "plain", "--on", "box", "--origin", "https://example.com/x.git")
        self.assertEqual(rc, 3)
        self.assertEqual(out.strip(), "")
        self.make_repo(outer / "inner", "https://example.com/x.git")
        rc, out, _ = self.cli("repo-path", "inner", "--on", "box", "--origin", "https://example.com/x.git")
        self.assertEqual(rc, 0)

    def _lock(self, path):
        os.chmod(str(path), 0)
        self.addCleanup(os.chmod, str(path), 0o755)

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root 는 권한 막힘을 안 받는다")
    def test_repo_path_unreadable_folder_is_rc4_not_refused(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        self.make_repo(root / "devbrew", "https://example.com/u.git")
        self._lock(root / "devbrew")
        rc, out, err = self.cli("repo-path", "devbrew", "--origin", "https://example.com/u.git")
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertIn("Permission denied", err)

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root 는 권한 막힘을 안 받는다")
    def test_repo_path_unreadable_root_is_rc4_not_absent(self):
        root = self.t / "ws"
        root.mkdir()
        self.git_global("devbrew.workspaceRoot", str(root))
        self._lock(root)
        rc, out, err = self.cli("repo-path", "devbrew")
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertIn("Permission denied", err)

    def test_repo_path_compares_stored_origin_not_insteadof_rewrite(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        self.git_global("url.https://mirror.example/.insteadOf", "https://example.com/")
        self.make_repo(root / "devbrew", "https://example.com/u.git")
        rc, out, _ = self.cli("repo-path", "devbrew", "--origin", "https://example.com/u.git")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(root / "devbrew"))

    def test_repo_path_without_root_is_rc1(self):
        rc, out, _ = self.cli("repo-path", "devbrew")
        self.assertEqual(rc, 1)
        self.assertEqual(out.strip(), "")

    def test_repo_path_rejects_slash_and_dotdot(self):
        root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(root))
        for bad in ("a/b", "..", "", "  ", ".", "../x", "/abs"):
            rc, out, _ = self.cli("repo-path", bad)
            self.assertEqual(rc, 2, repr(bad))
            self.assertEqual(out.strip(), "", repr(bad))

    def test_repo_path_on_server(self):
        server_root = self.t / "srv"
        self.git_global("devbrew.workspaceRoot", str(self.t / "local-ws"))
        self.server_set("devbrew.workspaceRoot", str(server_root))
        # 폴더 없음 — 서버 뿌리 + 이름만 낸다
        rc, out, _ = self.cli("repo-path", "devbrew", "--on", "box")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(server_root / "devbrew"))
        self.assertFalse((server_root / "devbrew").exists())
        # 폴더 있음, 서버 쪽 origin 이 같다
        self.make_repo(server_root / "devbrew", "https://example.com/u.git")
        rc, out, _ = self.cli("repo-path", "devbrew", "--on", "box", "--origin", "https://example.com/u.git")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), str(server_root / "devbrew"))
        # 다르면 거부, 건드리지 않는다
        before = self.snapshot(server_root / "devbrew")
        rc, out, err = self.cli("repo-path", "devbrew", "--on", "box", "--origin", "https://example.com/other.git")
        self.assertEqual(rc, 3)
        self.assertEqual(out.strip(), "")
        self.assertIn("https://example.com/u.git", err)
        self.assertIn("https://example.com/other.git", err)
        self.assertEqual(self.snapshot(server_root / "devbrew"), before)

    def test_repo_path_on_server_without_root_is_rc1(self):
        self.git_global("devbrew.workspaceRoot", str(self.t / "local-ws"))
        self.server_gitconfig.write_text("", encoding="utf-8")
        rc, out, _ = self.cli("repo-path", "devbrew", "--on", "box")
        self.assertEqual(rc, 1)
        self.assertEqual(out.strip(), "")

    def test_repo_path_on_server_without_hc_is_rc4(self):
        rc, out, err = self.cli("repo-path", "devbrew", "--on", "box", env_extra={"PATH": SAFE_PATH})
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertIn("hc", err)

    def test_repo_path_empty_on_is_usage_error(self):
        self.git_global("devbrew.workspaceRoot", str(self.t / "ws"))
        rc, out, _ = self.cli("repo-path", "devbrew", "--on", " ")
        self.assertEqual(rc, 2)
        self.assertEqual(out.strip(), "")


if __name__ == "__main__":
    unittest.main()
