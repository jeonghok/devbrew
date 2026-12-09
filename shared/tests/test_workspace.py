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


class OwnTests(IsolatedGit):
    """주인 기록 — `devbrew.worktree.<관리 이름>.*` 를 레포의 공유 git 설정에 쓰고 지운다."""

    def setUp(self):
        super().setUp()
        self.repo = self.t / "repo"
        self.g("init", "-q", str(self.repo))
        self.g("-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@e", "commit", "-q",
               "--allow-empty", "-m", "init")

    def g(self, *args, cwd=None):
        env = self.env()
        p = subprocess.run(
            ["git"] + list(args),
            env=env,
            cwd=str(cwd or self.t),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def add_wt(self, path):
        self.g("-C", str(self.repo), "worktree", "add", "-q", "--detach", str(path))
        return Path(path)

    def owner_keys(self):
        """{키: 값} — 레포의 공유 설정(.git/config)에 있는 devbrew 키 전부."""
        p = subprocess.run(
            ["git", "-C", str(self.repo), "config", "--local", "--get-regexp", r"^devbrew\."],
            env=self.env(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        if p.returncode == 1:
            return {}
        self.assertEqual(p.returncode, 0, p.stderr)
        out = {}
        for line in p.stdout.splitlines():
            key, _, value = line.partition(" ")
            out[key] = value
        return out

    def test_own_writes_shared_config_without_path(self):
        w1 = self.add_wt(self.t / "wts" / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), "--session", "s-1", "--purpose", "qg-base")
        self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertEqual(keys.get("devbrew.worktree.w1.session"), "s-1")
        self.assertEqual(keys.get("devbrew.worktree.w1.purpose"), "qg-base")
        self.assertRegex(keys.get("devbrew.worktree.w1.created", ""), r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertNotIn("devbrew.worktree.w1.epic", keys)
        for value in keys.values():
            self.assertNotIn(str(w1), value)
            self.assertNotIn("wts", value)

    def test_own_reads_session_env(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), env_extra={"CLAUDE_CODE_SESSION_ID": "abc"})
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w1.session"), "abc")
        # 둘 다 없으면 session 칸을 쓰지 않는다
        w2 = self.add_wt(self.t / "w2")
        rc, _, err = self.cli("own", "--worktree", str(w2), "--purpose", "p")
        self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertNotIn("devbrew.worktree.w2.session", keys)
        self.assertIn("devbrew.worktree.w2.created", keys)
        # --session 이 환경보다 앞선다
        rc, _, err = self.cli("own", "--worktree", str(w2), "--session", "explicit",
                              env_extra={"CLAUDE_CODE_SESSION_ID": "abc"})
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w2.session"), "explicit")

    def test_own_relative_dot(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", ".", "--purpose", "dot", cwd=w1)
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w1.purpose"), "dot")
        self.assertEqual({k.rsplit(".", 1)[0] for k in self.owner_keys()}, {"devbrew.worktree.w1"})

    def test_own_name_with_dot_and_upper(self):
        wt = self.add_wt(self.t / "Foo.bar")
        rc, _, err = self.cli("own", "--worktree", str(wt), "--epic", "r1/E2", "--session", "s")
        self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertEqual(keys.get("devbrew.worktree.Foo.bar.epic"), "r1/E2")
        self.assertEqual(keys.get("devbrew.worktree.Foo.bar.session"), "s")
        sys.path.insert(0, os.path.dirname(MODULE))
        self.addCleanup(sys.path.remove, os.path.dirname(MODULE))
        import workspace  # noqa: E402 — 모듈 import 에 부작용이 없어야 한다
        old = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(old)))
        os.environ.update(self.env())
        self.assertEqual(workspace.admin_name(str(wt)), "Foo.bar")
        # 지우기도 같은 키로 맞는다
        rc, _, err = self.cli("disown", "--worktree", str(wt))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys(), {})

    def test_own_main_checkout_refused(self):
        rc, _, err = self.cli("own", "--worktree", str(self.repo), "--purpose", "x")
        self.assertEqual(rc, 3)
        self.assertEqual(self.owner_keys(), {})

    def test_own_not_a_repo_is_rc4(self):
        plain = self.t / "plain"
        plain.mkdir()
        rc, _, err = self.cli("own", "--worktree", str(plain), "--purpose", "x")
        self.assertEqual(rc, 4)
        self.assertEqual(len(err.strip().splitlines()), 1)

    def test_own_clears_old_fields_first(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, _ = self.cli("own", "--worktree", str(w1), "--epic", "old/E1", "--session", "s0")
        self.assertEqual(rc, 0)
        rc, _, err = self.cli("own", "--worktree", str(w1), "--purpose", "new")
        self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertNotIn("devbrew.worktree.w1.epic", keys)
        self.assertNotIn("devbrew.worktree.w1.session", keys)
        self.assertEqual(keys.get("devbrew.worktree.w1.purpose"), "new")

    def test_concurrent_own_keeps_all(self):
        n = 20
        wts = [self.add_wt(self.t / "wts" / "c{:02d}".format(i)) for i in range(n)]
        procs = [
            subprocess.Popen(
                [sys.executable, MODULE, "own", "--worktree", str(wt), "--session", "s{}".format(i),
                 "--epic", "r/E{}".format(i), "--purpose", "p{}".format(i)],
                env=self.env(),
                cwd=str(self.t),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True,
                encoding="utf-8",
            )
            for i, wt in enumerate(wts)
        ]
        results = [(p.wait(timeout=60), p.communicate()[1]) for p in procs]
        for rc, err in results:
            self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertEqual(len(keys), n * 4, sorted(keys))
        for i in range(n):
            name = "devbrew.worktree.c{:02d}".format(i)
            self.assertEqual(keys[name + ".session"], "s{}".format(i))
            self.assertEqual(keys[name + ".epic"], "r/E{}".format(i))
            self.assertEqual(keys[name + ".purpose"], "p{}".format(i))
            self.assertIn(name + ".created", keys)

    def test_held_lock_warns_rc4_quickly(self):
        import time

        w1 = self.add_wt(self.t / "w1")
        lock = self.repo / ".git" / "config.lock"
        lock.write_text("", encoding="utf-8")
        self.addCleanup(lambda: lock.exists() and lock.unlink())
        start = time.monotonic()
        rc, out, err = self.cli("own", "--worktree", str(w1), "--purpose", "x")
        elapsed = time.monotonic() - start
        lock.unlink()
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertEqual(len(err.strip().splitlines()), 1, err)
        self.assertLess(elapsed, 10)
        # 다시 하는 시도가 있었다 — 한 번에 끝나지 않는다
        self.assertGreater(elapsed, 0.3)
        self.assertEqual(self.owner_keys(), {})

    def test_disown_registered(self):
        w1 = self.add_wt(self.t / "w1")
        w2 = self.add_wt(self.t / "w2")
        for wt in (w1, w2):
            self.assertEqual(self.cli("own", "--worktree", str(wt), "--purpose", "p")[0], 0)
        rc, _, err = self.cli("disown", "--worktree", str(w1))
        self.assertEqual(rc, 0, err)
        keys = self.owner_keys()
        self.assertFalse([k for k in keys if k.startswith("devbrew.worktree.w1.")])
        self.assertIn("devbrew.worktree.w2.purpose", keys)

    def test_disown_after_remove_by_basename(self):
        w1 = self.add_wt(self.t / "wts" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(w1))
        self.assertFalse(w1.exists())
        rc, _, err = self.cli("disown", "--worktree", str(w1), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys(), {})

    def test_disown_after_remove_under_repo_finds_repo_from_path(self):
        wt = self.add_wt(self.repo / ".claude" / "worktrees" / "feat")
        self.assertEqual(self.cli("own", "--worktree", str(wt), "--purpose", "p")[0], 0)
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(wt))
        rc, _, err = self.cli("disown", "--worktree", str(wt), cwd=self.t)
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys(), {})

    def test_disown_numbered_admin_name_after_remove(self):
        # 같은 basename 의 두 번째 worktree 는 관리 이름이 w11 이 된다
        first = self.add_wt(self.t / "a" / "w1")
        second = self.add_wt(self.t / "b" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(second), "--purpose", "p")[0], 0)
        self.assertIn("devbrew.worktree.w11.purpose", self.owner_keys())
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(second))
        rc, _, err = self.cli("disown", "--worktree", str(second), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys(), {})
        self.assertTrue(first.exists())

    def test_disown_folder_gone_but_still_registered(self):
        # 폴더만 지워지고 git 등록(관리 폴더)은 남은 경우 — 관리 이름으로 찾는다
        w1 = self.add_wt(self.t / "wts" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        shutil.rmtree(str(w1))
        self.assertTrue((self.repo / ".git" / "worktrees" / "w1").is_dir())
        rc, out, err = self.cli("disown", "--worktree", str(w1), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "devbrew.worktree.w1")
        self.assertEqual(self.owner_keys(), {})

    def test_disown_keeps_keys_of_live_admin_dirs(self):
        # 관리 폴더가 살아 있는 키(w1 — 다른 자리의 같은 이름)는 후보가 아니다
        live = self.add_wt(self.t / "a" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(live), "--purpose", "keep")[0], 0)
        rc, _, err = self.cli("disown", "--worktree", str(self.t / "gone" / "w1"), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w1.purpose"), "keep")

    def test_disown_ambiguous_does_nothing(self):
        for name in ("w", "w1"):
            self.g("-C", str(self.repo), "config", "--local", "devbrew.worktree.{}.purpose".format(name), "p")
        rc, _, err = self.cli("disown", "--worktree", str(self.t / "gone" / "w"), "--repo", str(self.repo))
        self.assertEqual(rc, 4)
        self.assertEqual(len(err.strip().splitlines()), 1, err)
        keys = self.owner_keys()
        self.assertIn("devbrew.worktree.w.purpose", keys)
        self.assertIn("devbrew.worktree.w1.purpose", keys)

    def test_disown_suffix_must_be_digits_only(self):
        # w-x · wx 는 w 의 후보가 아니다 — 하나뿐인 후보 w 만 지운다
        for name in ("w", "w-x", "wx"):
            self.g("-C", str(self.repo), "config", "--local", "devbrew.worktree.{}.purpose".format(name), "p")
        rc, _, err = self.cli("disown", "--worktree", str(self.t / "gone" / "w"), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(set(self.owner_keys()), {"devbrew.worktree.w-x.purpose", "devbrew.worktree.wx.purpose"})

    def test_disown_no_key_is_rc0(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("disown", "--worktree", str(w1))
        self.assertEqual(rc, 0, err)
        rc, _, err = self.cli("disown", "--worktree", str(self.t / "never" / "w9"), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys(), {})

    def make_other_repo(self):
        other = self.t / "other"
        self.g("init", "-q", str(other))
        return other

    def test_disown_after_remove_wrong_repo_is_rc4_not_none(self):
        # 지운 뒤 경로로 레포를 못 찾으면 «없음»(rc 0)이 아니라 «확인 못 함»(rc 4) — cwd 의 다른 레포를 보지 않는다
        other = self.make_other_repo()
        w1 = self.add_wt(self.t / "wts" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(w1))
        for cwd in (other, self.repo):
            rc, out, err = self.cli("disown", "--worktree", str(w1), cwd=cwd)
            self.assertEqual(rc, 4, str(cwd))
            self.assertEqual(out.strip(), "")
            self.assertEqual(len(err.strip().splitlines()), 1, err)
            self.assertIn("devbrew.worktree.w1.purpose", self.owner_keys())
        # --repo 로 알려 주면 지운다
        rc, out, err = self.cli("disown", "--worktree", str(w1), "--repo", str(self.repo), cwd=other)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "devbrew.worktree.w1")
        self.assertEqual(self.owner_keys(), {})

    def test_disown_bad_repo_arg_is_rc4(self):
        w1 = self.add_wt(self.t / "wts" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(w1))
        plain = self.t / "plain"
        plain.mkdir()
        for bad in (plain, self.t / "missing"):
            rc, _, err = self.cli("disown", "--worktree", str(w1), "--repo", str(bad))
            self.assertEqual(rc, 4, str(bad))
            self.assertEqual(len(err.strip().splitlines()), 1, err)
        self.assertIn("devbrew.worktree.w1.purpose", self.owner_keys())

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root 는 권한 막힘을 안 받는다")
    def test_disown_unreadable_folder_is_rc4(self):
        other = self.make_other_repo()
        w1 = self.add_wt(self.t / "wts" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        os.chmod(str(w1), 0)
        self.addCleanup(os.chmod, str(w1), 0o755)
        rc, _, err = self.cli("disown", "--worktree", str(w1), cwd=other)
        self.assertEqual(rc, 4)
        self.assertEqual(len(err.strip().splitlines()), 1, err)
        self.assertIn("devbrew.worktree.w1.purpose", self.owner_keys())

    def test_disown_main_checkout_subdir_touches_nothing(self):
        (self.repo / "src").mkdir()
        # 관리 폴더 없는 옛 키 src — basename 찾기로 빠지면 지워진다
        self.g("-C", str(self.repo), "config", "--local", "devbrew.worktree.src.purpose", "orphan")
        for target in (self.repo / "src", self.repo):
            rc, out, err = self.cli("disown", "--worktree", str(target))
            self.assertEqual(rc, 0, err)
            self.assertEqual(out.strip(), "")
        self.assertEqual(self.owner_keys().get("devbrew.worktree.src.purpose"), "orphan")

    def test_linked_worktree_subdir_is_not_the_worktree(self):
        w2 = self.add_wt(self.t / "wts" / "w2")
        (w2 / "sub").mkdir()
        self.assertEqual(self.cli("own", "--worktree", str(w2), "--purpose", "keep")[0], 0)
        before = self.owner_keys()
        rc, out, _ = self.cli("own", "--worktree", str(w2 / "sub"), "--purpose", "other")
        self.assertEqual(rc, 3)
        self.assertEqual(out.strip(), "")
        rc, out, err = self.cli("own", "--worktree", ".", "--purpose", "other", cwd=w2 / "sub")
        self.assertEqual(rc, 3)
        rc, out, err = self.cli("disown", "--worktree", str(w2 / "sub"))
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "")
        self.assertEqual(self.owner_keys(), before)
        # 맨 위 경로는 심볼릭 링크로 가리켜도 같은 worktree 다
        link = self.t / "link-w2"
        link.symlink_to(w2)
        rc, out, err = self.cli("own", "--worktree", str(link), "--purpose", "via-link")
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w2.purpose"), "via-link")


if __name__ == "__main__":
    unittest.main()
