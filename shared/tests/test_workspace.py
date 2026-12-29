"""shared/workspace/workspace.py — 작업 자리 약속(뿌리 · 레포 자리 · 소유 · 목록).

모든 시험은 격리된 HOME · 전역 git 설정 안에서 돈다. 진짜 ~/.gitconfig 는 건드리지 않으며,
클래스가 끝날 때 그 파일의 mtime · 크기가 그대로인지 스스로 확인한다.
"""
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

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

    def fake_git_failing(self, word):
        """인자에 word 가 든 git 호출만 실패하는 git 을 앞세운 PATH."""
        real = shutil.which("git", path=SAFE_PATH)
        d = self.t / "failgit"
        d.mkdir(exist_ok=True)
        script = d / "git"
        script.write_text(
            "#!/bin/bash\n"
            'for a in "$@"; do\n'
            '  if [ "$a" = "{}" ]; then echo "fatal: simulated config failure" >&2; exit 128; fi\n'
            "done\n"
            'exec "{}" "$@"\n'.format(word, real),
            encoding="utf-8",
        )
        script.chmod(0o755)
        return str(d) + ":" + str(self.fake_bin) + ":" + SAFE_PATH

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

    def test_root_not_absolute_is_rc4_with_value(self):
        for value in ("~/ws", "ws"):
            self.git_global("devbrew.workspaceRoot", value)
            self.server_set("devbrew.workspaceRoot", value)
            for args in (("root",), ("root", "--on", "box"), ("repo-path", "devbrew")):
                rc, out, err = self.cli(*args)
                self.assertEqual((rc, out), (4, ""), (value, args))
                self.assertIn("절대경로가 아니다: " + value, err)
            rc, out, _ = self.cli("list", "--json")
            root = json.loads(out)["root"]
            self.assertEqual((rc, root["state"]), (0, "unknown"))
            self.assertIn("절대경로가 아니다: " + value, root["reason"])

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

    def test_repo_path_file_in_the_slot_is_refused(self):
        # 그 자리에 폴더가 아닌 것(파일)이 있으면 받아 올 자리가 아니다 — 이 기계 · 서버 모두
        root = self.t / "ws"
        root.mkdir()
        (root / "devbrew").write_text("not a folder", encoding="utf-8")
        self.git_global("devbrew.workspaceRoot", str(root))
        self.server_set("devbrew.workspaceRoot", str(root))
        for extra in ((), ("--origin", "https://example.com/u.git"), ("--on", "box")):
            rc, out, err = self.cli("repo-path", "devbrew", *extra)
            self.assertEqual(rc, 3, extra)
            self.assertEqual(out.strip(), "", extra)
            self.assertTrue(err.strip(), extra)
            self.assertEqual((root / "devbrew").read_text(encoding="utf-8"), "not a folder")
        # 양의 짝: 파일을 치우면 경로를 낸다
        (root / "devbrew").unlink()
        for extra in ((), ("--on", "box")):
            rc, out, _ = self.cli("repo-path", "devbrew", *extra)
            self.assertEqual((rc, out.strip()), (0, str(root / "devbrew")), extra)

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

    def module(self):
        """명령줄이 없는 함수를 부를 때 — 모듈을 격리된 git 설정 환경에서 import 한다."""
        sys.path.insert(0, os.path.dirname(MODULE))
        self.addCleanup(sys.path.remove, os.path.dirname(MODULE))
        import workspace  # noqa: E402 — 모듈 import 에 부작용이 없어야 한다
        old = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(old)))
        os.environ.update(self.env())
        return workspace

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

    def owner_cell(self, wt):
        """`list --json` 이 낸 그 worktree 의 주인 칸."""
        rc, out, err = self.cli("list", "--json", "--brief", "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        cells = [w["owner"] for r in json.loads(out)["repos"] for w in r["worktrees"] if w["path"] == str(wt)]
        self.assertEqual(len(cells), 1, out)
        return cells[0]

    def test_own_records_pid_from_env(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), env_extra={"CLAUDE_PID": "4242"})
        self.assertEqual(rc, 0, err)
        cell = self.owner_cell(w1)
        self.assertEqual(cell["pid"], "4242")
        self.assertIsNone(cell["tmp"])

    def test_own_records_tmp_with_spaces(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), "--tmp", "/x/가 나/t")
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_cell(w1)["tmp"], "/x/가 나/t")

    def test_own_without_pid_leaves_it_empty(self):
        for name, extra in (("w1", None), ("w2", {"CLAUDE_PID": "abc"})):
            with self.subTest(env=extra):
                wt = self.add_wt(self.t / name)
                rc, _, err = self.cli("own", "--worktree", str(wt), env_extra=extra)
                self.assertEqual(rc, 0, err)
                self.assertIsNone(self.owner_cell(wt)["pid"])

    def test_set_owner_field_changes_only_that_field(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), "--session", "s", "--epic", "r/E1",
                              "--purpose", "p", "--pid", "111", "--tmp", "/x/t")
        self.assertEqual(rc, 0, err)
        before = self.owner_cell(w1)
        rc, why = self.module().set_owner_field(str(w1), "pid", "222")
        self.assertEqual(rc, 0, why)
        after = self.owner_cell(w1)
        self.assertEqual(after.pop("pid"), "222")
        self.assertEqual(before.pop("pid"), "111")
        self.assertEqual(after, before)
        self.assertEqual((after["session"], after["epic"], after["purpose"], after["tmp"]), ("s", "r/E1", "p", "/x/t"))
        self.assertTrue(after["created"])

    def test_set_owner_field_by_name_works_without_the_worktree(self):
        w1 = self.add_wt(self.t / "w1")
        rc, _, err = self.cli("own", "--worktree", str(w1), "--session", "s", "--purpose", "qg 리뷰", "--tmp", "/x/t")
        self.assertEqual(rc, 0, err)
        before = self.owner_keys()
        self.g("-C", str(self.repo), "worktree", "remove", str(w1))
        change = self.module().set_owner_field_by_name
        self.assertEqual(change("w1", "purpose", "", str(self.repo)), (0, "w1"))
        after = dict(before, **{"devbrew.worktree.w1.purpose": ""})
        self.assertEqual(self.owner_keys(), after)
        for name, want in (("w2", 1), ("a/b", 2)):   # 없는 기록을 만들지 않는다
            self.assertEqual(change(name, "purpose", "x", str(self.repo))[0], want)
        self.assertEqual(self.owner_keys(), after)

    def test_set_owner_field_without_record_writes_nothing(self):
        w1 = self.add_wt(self.t / "w1")
        rc, why = self.module().set_owner_field(str(w1), "pid", "222")
        self.assertEqual(rc, 1, why)
        self.assertEqual(self.owner_keys(), {})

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
        self.assertEqual(self.module().admin_name(str(wt)), "Foo.bar")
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

    def test_own_write_failure_leaves_no_half_record(self):
        # 칸을 쓰다 중간에 실패하면 앞서 쓴 칸까지 지우고 rc 4 — 반쪽 기록이 남지 않는다
        w1 = self.add_wt(self.t / "w1")
        path = self.fake_git_failing("devbrew.worktree.w1.created")
        rc, out, err = self.cli("own", "--worktree", str(w1), "--session", "s", "--purpose", "p",
                                env_extra={"PATH": path})
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertIn("simulated config failure", err)
        self.assertEqual(self.owner_keys(), {})
        # 양의 짝: 같은 worktree 에 진짜 git 이면 모든 칸이 적힌다
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--session", "s", "--purpose", "p")[0], 0)
        self.assertEqual(
            set(self.owner_keys()),
            {"devbrew.worktree.w1." + f for f in ("session", "purpose", "created")},
        )

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root 는 권한 막힘을 안 받는다")
    def test_disown_unreadable_admin_dirs_is_rc4_and_keeps_live_keys(self):
        # 관리 폴더 목록을 못 읽으면 basename 찾기로 넘어가지 않는다 — 살아 있는 같은 이름의 기록을 지우지 않는다
        live = self.add_wt(self.t / "a" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(live), "--purpose", "keep")[0], 0)
        admin = self.repo / ".git" / "worktrees"
        os.chmod(str(admin), 0)
        self.addCleanup(os.chmod, str(admin), 0o755)
        rc, out, err = self.cli("disown", "--worktree", str(self.t / "gone" / "w1"), "--repo", str(self.repo))
        os.chmod(str(admin), 0o755)
        self.assertEqual(rc, 4)
        self.assertEqual(out.strip(), "")
        self.assertEqual(len(err.strip().splitlines()), 1, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w1.purpose"), "keep")
        # 양의 짝: 읽히면 같은 부름이 rc 0 이고 살아 있는 기록은 그대로다
        rc, _, err = self.cli("disown", "--worktree", str(self.t / "gone" / "w1"), "--repo", str(self.repo))
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.owner_keys().get("devbrew.worktree.w1.purpose"), "keep")

    def test_disown_by_name_deletes_only_that_name(self):
        # 지우기 전에 잡아 둔 관리 이름으로 지운다 — 숫자 꼬리 고아 키(w11)가 있어도 짐작하지 않는다
        w1 = self.add_wt(self.t / "a" / "w1")
        self.assertEqual(self.cli("own", "--worktree", str(w1), "--purpose", "p")[0], 0)
        self.g("-C", str(self.repo), "config", "--local", "devbrew.worktree.w11.purpose", "orphan")
        self.g("-C", str(self.repo), "worktree", "remove", "--force", str(w1))
        # 짐작 갈래는 후보가 둘이라 지우지 못한다(대조)
        rc, _, _ = self.cli("disown", "--worktree", str(w1), "--repo", str(self.repo))
        self.assertEqual(rc, 4)
        rc, out, err = self.cli("disown", "--name", "w1", "--repo", str(self.repo), cwd=self.home)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "devbrew.worktree.w1")
        self.assertEqual(self.owner_keys(), {"devbrew.worktree.w11.purpose": "orphan"})
        # 레포를 못 찾으면 rc 4
        rc, _, err = self.cli("disown", "--name", "w11", "--repo", str(self.t / "missing"))
        self.assertEqual(rc, 4)
        self.assertEqual(len(err.strip().splitlines()), 1, err)
        self.assertIn("devbrew.worktree.w11.purpose", self.owner_keys())

    def test_disown_by_name_usage_errors(self):
        self.g("-C", str(self.repo), "config", "--local", "devbrew.worktree.w1.purpose", "p")
        before = self.owner_keys()
        bad = (
            ("--name", "w1", "--worktree", str(self.t / "w1"), "--repo", str(self.repo)),   # 둘 다
            ("--name", "w1"),   # --repo 없음
            ("--name", "", "--repo", str(self.repo)),
            ("--name", "..", "--repo", str(self.repo)),
            ("--name", "a/w1", "--repo", str(self.repo)),
            ("--name", "w 1", "--repo", str(self.repo)),
            ("--repo", str(self.repo)),   # 둘 다 없음
        )
        for args in bad:
            rc, out, _ = self.cli("disown", *args)
            self.assertEqual(rc, 2, args)
            self.assertEqual(out.strip(), "", args)
            self.assertEqual(self.owner_keys(), before, args)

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

    def test_disown_git_file_gone_but_still_registered(self):
        # 폴더는 남았는데 .git 파일만 사라진 자리 — 메인 체크아웃의 안쪽 폴더로 읽히지만 등록된 관리 이름으로 지운다
        x = self.add_wt(self.repo / ".claude" / "worktrees" / "x")
        self.assertEqual(self.cli("own", "--worktree", str(x), "--purpose", "p")[0], 0)
        (x / ".git").unlink()
        self.assertTrue(x.is_dir())
        rc, out, err = self.cli("disown", "--worktree", str(x))
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "devbrew.worktree.x")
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


WORKTREE_FIELDS = {
    "path", "main", "branch", "head", "nested_in", "locked", "prunable",
    "sessions", "dirty", "merged", "owner",
}
NO_ROOT_LISTING = unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root 는 권한 막힘을 안 받는다")


def load_module():
    import importlib.util

    spec = importlib.util.spec_from_file_location("workspace_under_test", MODULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ListTests(IsolatedGit):
    """목록 — 뿌리 아래 레포 × porcelain × 주인 키 × 세션 원천을 엮는다.

    바탕: 뿌리 아래 레포 둘(alpha · beta)과 레포 아닌 폴더 하나. alpha 의 worktree 셋 —
    w1(메인 아래 .claude/worktrees, 브랜치) · w2(뿌리 밖, 잠김) · w3(w1 안에 중첩, 안 커밋한 변경).
    """

    def setUp(self):
        super().setUp()
        self.fake_ls.write_text('{"hidden_finished":0,"terminals":[]}', encoding="utf-8")
        self.root = self.t / "ws"
        self.git_global("devbrew.workspaceRoot", str(self.root))
        self.alpha = self.make_repo(self.root / "alpha")
        self.beta = self.make_repo(self.root / "beta")
        (self.root / "notes").mkdir()
        self.w1 = self.add_wt(self.alpha, self.alpha / ".claude" / "worktrees" / "w1", "-b", "feature/one")
        self.w2 = self.add_wt(self.alpha, self.t / "wts" / "w2", "--detach")
        self.g("-C", str(self.alpha), "worktree", "lock", "--reason", "busy", str(self.w2))
        self.w3 = self.add_wt(self.alpha, self.w1 / "inner" / "w3", "--detach")
        (self.w3 / "keep.txt").write_text("changed", encoding="utf-8")

    def g(self, *args, cwd=None):
        p = subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@e"] + list(args),
            env=self.env(),
            cwd=str(cwd or self.t),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def make_repo(self, path):
        self.g("init", "-q", str(path))
        (Path(path) / "keep.txt").write_text("x", encoding="utf-8")
        self.g("-C", str(path), "add", "keep.txt")
        self.g("-C", str(path), "commit", "-q", "-m", "init")
        return Path(path)

    def add_wt(self, repo, path, *how):
        self.g("-C", str(repo), "worktree", "add", "-q", *how, str(path))
        return Path(path)

    def list_json(self, *args, env_extra=None, cwd=None):
        rc, out, err = self.cli("list", "--json", *args, env_extra=env_extra, cwd=cwd)
        self.assertEqual(rc, 0, err)
        return json.loads(out)

    def repo_of(self, data, path):
        for repo in data["repos"]:
            if repo["path"] == str(path):
                return repo
        self.fail("레포 {} 가 목록에 없다: {}".format(path, [r["path"] for r in data["repos"]]))

    def wt_of(self, data, path):
        for repo in data["repos"]:
            for wt in repo["worktrees"] or []:
                if wt["path"] == str(path):
                    return wt
        self.fail("worktree {} 가 목록에 없다".format(path))

    def fake_git_failing_owner_read(self):
        """주인 키 읽기(--get-regexp)만 실패하는 git 을 앞세운 PATH."""
        return self.fake_git_failing("--get-regexp")

    def test_list_json_shape_and_repos_under_root(self):
        # 같은 공용 git 폴더는 한 번만 — w1 을 --repo 로 줘도 alpha 는 하나
        data = self.list_json("--repo", str(self.w1))
        self.assertEqual(set(data), {"root", "sources", "repos"})
        self.assertEqual(data["root"], {"path": str(self.root), "state": "ok", "reason": None})
        self.assertEqual(set(data["sources"]), {"hc", "processes"})
        self.assertEqual(sorted(r["path"] for r in data["repos"]), [str(self.alpha), str(self.beta)])
        alpha = self.repo_of(data, self.alpha)
        self.assertIsNone(alpha["error"])
        self.assertEqual(set(alpha), {"path", "error", "worktrees", "orphan_owner_keys", "orphan_owner_keys_reason"})
        self.assertIsNone(alpha["orphan_owner_keys_reason"])
        paths = [wt["path"] for wt in alpha["worktrees"]]
        self.assertEqual(sorted(paths), sorted(str(p) for p in (self.alpha, self.w1, self.w2, self.w3)))
        for wt in alpha["worktrees"]:
            self.assertEqual(set(wt), WORKTREE_FIELDS)
            self.assertRegex(wt["head"], r"^[0-9a-f]{40}$")
            self.assertEqual(wt["main"], wt["path"] == str(self.alpha))
        self.assertEqual(self.wt_of(data, self.w1)["branch"], "feature/one")
        self.assertIsNone(self.wt_of(data, self.w2)["branch"])
        self.assertEqual(len(self.repo_of(data, self.beta)["worktrees"]), 1)
        # 사용법 오류만 rc 2
        rc, _, _ = self.cli("list", "--bogus")
        self.assertEqual(rc, 2)

    def test_nested_only_inside_linked_worktree(self):
        data = self.list_json()
        self.assertIsNone(self.wt_of(data, self.alpha)["nested_in"])
        self.assertIsNone(self.wt_of(data, self.w1)["nested_in"])  # 메인 아래는 중첩이 아니다
        self.assertIsNone(self.wt_of(data, self.w2)["nested_in"])
        self.assertEqual(self.wt_of(data, self.w3)["nested_in"], str(self.w1))

    def test_locked_prunable_from_porcelain(self):
        self.g("-C", str(self.alpha), "worktree", "lock", str(self.w3))
        w4 = self.add_wt(self.alpha, self.t / "wts" / "w4", "--detach")
        self.assertEqual(self.cli("own", "--worktree", str(w4), "--purpose", "gone-test")[0], 0)
        shutil.rmtree(str(w4))
        data = self.list_json()
        self.assertEqual(self.wt_of(data, self.w2)["locked"], "busy")
        self.assertEqual(self.wt_of(data, self.w3)["locked"], "")
        self.assertIsNone(self.wt_of(data, self.w1)["locked"])
        gone = self.wt_of(data, w4)
        self.assertTrue(gone["prunable"])
        self.assertFalse(self.wt_of(data, self.w1)["prunable"])
        # 폴더가 없어도 관리 폴더의 gitdir 로 주인 칸이 이어진다
        self.assertEqual(gone["owner"]["state"], "known")
        self.assertEqual(gone["owner"]["purpose"], "gone-test")
        self.assertEqual(self.repo_of(data, self.alpha)["orphan_owner_keys"], [])
        # 폴더가 없는 worktree 의 안 커밋한 변경은 「알 수 없음」 이지 거짓이 아니다
        self.assertIsNone(gone["dirty"]["value"])
        self.assertTrue(gone["dirty"]["reason"])

    def test_owner_none_vs_unknown(self):
        self.assertEqual(self.cli("own", "--worktree", str(self.w2), "--session", "s-2", "--epic", "r/e1")[0], 0)
        data = self.list_json()
        none = self.wt_of(data, self.w1)["owner"]
        self.assertEqual(none["state"], "none")
        self.assertIsNone(none["session"])
        known = self.wt_of(data, self.w2)["owner"]
        self.assertEqual(known["state"], "known")
        self.assertEqual((known["session"], known["epic"], known["purpose"]), ("s-2", "r/e1", None))
        self.assertRegex(known["created"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        # 주인 키를 읽는 git 이 실패하면 「없음」 이 아니라 알 수 없음 + 사유
        data = self.list_json(env_extra={"PATH": self.fake_git_failing_owner_read()})
        for path in (self.w1, self.w2):
            owner = self.wt_of(data, path)["owner"]
            self.assertEqual(owner["state"], "unknown")
            self.assertIn("simulated config failure", owner["reason"])
        alpha = self.repo_of(data, self.alpha)
        self.assertIsNone(alpha["orphan_owner_keys"])
        self.assertIn("simulated config failure", alpha["orphan_owner_keys_reason"])

    @NO_ROOT_LISTING
    def test_unreadable_repo_config_is_repo_error_not_empty(self):
        # .git/config 를 못 읽으면 git 이 porcelain 부터 못 낸다 — 레포 단위 오류, 빈 목록이 아니다
        config = self.alpha / ".git" / "config"
        os.chmod(str(config), 0)
        self.addCleanup(os.chmod, str(config), 0o644)
        data = self.list_json()
        alpha = self.repo_of(data, self.alpha)
        self.assertTrue(alpha["error"].startswith("알 수 없음 — "), alpha["error"])
        self.assertIsNone(alpha["worktrees"])
        self.assertIsNone(self.repo_of(data, self.beta)["error"])

    @NO_ROOT_LISTING
    def test_unreadable_admin_dir_list_is_unknown_not_orphan(self):
        # 관리 폴더 목록(<common>/worktrees)을 못 읽으면 살아 있는 worktree 의 키를 「사라진 것의 기록」 으로 내지 않는다
        self.assertEqual(self.cli("own", "--worktree", str(self.w1), "--purpose", "p")[0], 0)
        admin = self.alpha / ".git" / "worktrees"
        os.chmod(str(admin), 0)
        self.addCleanup(os.chmod, str(admin), 0o755)
        alpha = self.repo_of(self.list_json(), self.alpha)
        if alpha["error"] is not None:   # git 이 porcelain 부터 못 내면 레포 단위 오류
            self.assertTrue(alpha["error"].startswith("알 수 없음 — "), alpha["error"])
        else:   # porcelain 에 w1 이 나오면(git 판에 따라 빠진다) 그 주인 칸은 알 수 없음
            for wt in alpha["worktrees"]:
                if wt["path"] == str(self.w1):
                    self.assertEqual(wt["owner"]["state"], "unknown")
        self.assertIsNone(alpha["orphan_owner_keys"])
        self.assertTrue(alpha["orphan_owner_keys_reason"].startswith("알 수 없음 — "), alpha["orphan_owner_keys_reason"])
        # 양의 짝: 권한을 되돌리면 고아 목록은 비어 있다(w1 의 키는 살아 있는 worktree 의 것)
        os.chmod(str(admin), 0o755)
        alpha = self.repo_of(self.list_json(), self.alpha)
        self.assertEqual(alpha["orphan_owner_keys"], [])
        self.assertEqual(self.wt_of({"repos": [alpha]}, self.w1)["owner"]["state"], "known")

    def test_porcelain_failure_is_repo_error_not_empty(self):
        # 레포는 찾았는데 git worktree list 가 실패하는 갈래 — 빈 worktree 목록이 아니라 오류
        data = self.list_json(env_extra={"PATH": self.fake_git_failing("worktree")})
        for repo in (self.alpha, self.beta):
            entry = self.repo_of(data, repo)
            self.assertEqual(entry["error"], "알 수 없음 — fatal: simulated config failure")
            self.assertIsNone(entry["worktrees"])
            self.assertIsNone(entry["orphan_owner_keys"])
        # 양의 짝: 진짜 git 이면 같은 레포의 worktree 가 나온다
        self.assertEqual(len(self.repo_of(self.list_json(), self.alpha)["worktrees"]), 4)

    def test_owner_stale_when_created_before_admin_dir(self):
        self.assertEqual(self.cli("own", "--worktree", str(self.w1), "--purpose", "old")[0], 0)
        commondir = self.alpha / ".git" / "worktrees" / "w1" / "commondir"
        later = time.time() + 10
        os.utime(str(commondir), (later, later))
        owner = self.wt_of(self.list_json(env_extra={"PATH": self.fake_ps_path()}), self.w1)["owner"]
        self.assertEqual(owner["state"], "stale")
        self.assertEqual(owner["purpose"], "old")

    def test_orphan_owner_keys(self):
        w5 = self.add_wt(self.alpha, self.t / "wts" / "w5", "--detach")
        self.assertEqual(self.cli("own", "--worktree", str(w5), "--purpose", "qg-base")[0], 0)
        # 관리 폴더가 살아 있는 worktree 의 키는 사라진 것의 기록이 아니다
        self.assertEqual(self.cli("own", "--worktree", str(self.w1), "--purpose", "live")[0], 0)
        self.g("-C", str(self.alpha), "worktree", "remove", "--force", str(w5))
        data = self.list_json()
        orphans = self.repo_of(data, self.alpha)["orphan_owner_keys"]
        self.assertEqual(len(orphans), 1)
        self.assertEqual(orphans[0]["name"], "w5")
        self.assertEqual(orphans[0]["purpose"], "qg-base")
        self.assertIsNone(orphans[0]["session"])
        self.assertTrue(orphans[0]["created"])
        self.assertEqual(self.repo_of(data, self.beta)["orphan_owner_keys"], [])

    def set_origin_head(self, repo):
        sha = self.g("-C", str(repo), "rev-parse", "HEAD").strip()
        self.g("-C", str(repo), "update-ref", "refs/remotes/origin/trunk", sha)
        self.g("-C", str(repo), "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")

    def test_dirty_and_merged(self):
        self.set_origin_head(self.alpha)
        w6 = self.add_wt(self.alpha, self.t / "wts" / "w6", "-b", "feature/new")
        (w6 / "new.txt").write_text("n", encoding="utf-8")
        self.g("-C", str(w6), "add", "new.txt")
        self.g("-C", str(w6), "commit", "-q", "-m", "new")
        data = self.list_json()
        self.assertEqual(self.wt_of(data, self.w2)["dirty"], {"value": False, "reason": None})
        self.assertEqual(self.wt_of(data, self.w3)["dirty"], {"value": True, "reason": None})
        self.assertEqual(self.wt_of(data, w6)["dirty"], {"value": False, "reason": None})
        self.assertEqual(self.wt_of(data, self.w1)["merged"], {"value": True, "reason": None})
        self.assertEqual(self.wt_of(data, w6)["merged"], {"value": False, "reason": None})
        detached = self.wt_of(data, self.w2)["merged"]
        self.assertIsNone(detached["value"])
        self.assertTrue(detached["reason"])

    def test_dirty_sees_untracked_only_and_staged_only(self):
        # 추적 안 된 파일만 있는 worktree — 그 파일을 무시하게 하면(양의 짝) 변경이 없다
        untracked = self.add_wt(self.alpha, self.t / "wts" / "w8", "--detach")
        (untracked / "u.txt").write_text("u", encoding="utf-8")
        # git add 만 하고 커밋하지 않은 변경 — 색인과 작업 트리는 같고 HEAD 와만 다르다
        staged = self.add_wt(self.alpha, self.t / "wts" / "w9", "--detach")
        (staged / "keep.txt").write_text("staged", encoding="utf-8")
        self.g("-C", str(staged), "add", "keep.txt")
        data = self.list_json()
        self.assertEqual(self.wt_of(data, untracked)["dirty"], {"value": True, "reason": None})
        self.assertEqual(self.wt_of(data, staged)["dirty"], {"value": True, "reason": None})
        (untracked / ".gitignore").write_text(".gitignore\nu.txt\n", encoding="utf-8")
        self.assertEqual(self.wt_of(self.list_json(), untracked)["dirty"], {"value": False, "reason": None})

    def test_merged_unknown_without_origin_head(self):
        merged = self.wt_of(self.list_json(), self.w1)["merged"]
        self.assertIsNone(merged["value"])
        self.assertTrue(merged["reason"].startswith("알 수 없음 — "), merged["reason"])

    def write_hc_ls(self, terminals):
        self.fake_ls.write_text(json.dumps({"hidden_finished": 0, "terminals": terminals}), encoding="utf-8")

    def test_sessions_from_fake_hc(self):
        (self.w1 / "sub").mkdir()
        self.write_hc_ls([
            {"address": "t49", "agent": "claude-code", "cwd": str(self.w1 / "sub"), "state": "live",
             "status": "idle", "turn": 1, "where": "x / 1"},
            {"address": "t50", "agent": "claude-code", "cwd": str(self.w2), "state": "finished",
             "status": "done", "turn": 2, "where": "x / 2"},
        ])
        data = self.list_json(env_extra={"PATH": self.fake_ps_path()})
        self.assertEqual(data["sources"]["hc"], {"state": "ok", "reason": None})
        w1 = self.wt_of(data, self.w1)["sessions"]
        self.assertEqual(w1["state"], "seen")
        self.assertEqual(w1["seen"], [{"source": "hc", "id": "t49"}])
        # 가장 깊은 worktree 하나에만 붙는다 — w1 을 담는 메인에는 붙지 않는다
        self.assertNotIn({"source": "hc", "id": "t49"}, self.wt_of(data, self.alpha)["sessions"]["seen"])
        # 끝난(finished) 세션은 세지 않는다
        self.assertEqual(data["sources"]["processes"]["state"], "ok", data["sources"])
        w2 = self.wt_of(data, self.w2)["sessions"]
        self.assertEqual((w2["state"], w2["seen"]), ("none_visible", []))

    def test_sessions_from_process(self):
        pbin = self.t / "pbin"
        pbin.mkdir()
        (pbin / "claude").symlink_to("/bin/sleep")
        proc = subprocess.Popen([str(pbin / "claude"), "60"], cwd=str(self.w2))
        self.addCleanup(proc.wait)
        self.addCleanup(proc.kill)
        data = self.list_json(env_extra={"PATH": self.fake_ps_path(), "FAKE_PS_KEEP": str(proc.pid)})
        self.assertEqual(data["sources"]["processes"], {"state": "ok", "reason": None})
        w2 = self.wt_of(data, self.w2)["sessions"]
        self.assertEqual(w2["state"], "seen")
        self.assertIn({"source": "process", "id": str(proc.pid)}, w2["seen"])

    def test_sessions_unknown_without_hc_and_lsof(self):
        tools = self.t / "tools"   # 리눅스는 lsof 가 /usr/bin 에 있다 — 쓰는 도구만 둔 폴더를 PATH 로 준다
        tools.mkdir()
        for name in ("git", "ps"):
            (tools / name).symlink_to(shutil.which(name, path=SAFE_PATH))
        data = self.list_json(env_extra={"PATH": str(tools)})
        for name in ("hc", "processes"):
            self.assertEqual(data["sources"][name]["state"], "unknown")
            self.assertTrue(data["sources"][name]["reason"])
        for repo in data["repos"]:
            for wt in repo["worktrees"]:
                self.assertEqual(wt["sessions"]["state"], "unknown")
                self.assertEqual(wt["sessions"]["seen"], [])
                self.assertTrue(wt["sessions"]["reason"])

    def test_root_missing_lists_current_repo_and_says_so(self):
        self._git(self.gitconfig, "config", "--global", "--unset", "devbrew.workspaceRoot")
        data = self.list_json(cwd=self.w1 / ".")
        self.assertEqual(data["root"]["state"], "none")
        self.assertIsNone(data["root"]["path"])
        self.assertTrue(data["root"]["reason"])
        self.assertEqual([r["path"] for r in data["repos"]], [str(self.alpha)])
        # --repo 로 준 것은 더해지고, 레포가 아닌 경로는 빈 자리가 아니라 오류로 나온다
        missing = self.t / "no-such-repo"
        data = self.list_json("--repo", str(self.beta), "--repo", str(missing), cwd=self.t)
        self.assertEqual(sorted(r["path"] for r in data["repos"]), sorted([str(self.beta), str(missing)]))
        bad = self.repo_of(data, missing)
        self.assertTrue(bad["error"].startswith("알 수 없음 — "), bad["error"])
        self.assertIsNone(bad["worktrees"])

    @NO_ROOT_LISTING
    def test_unreadable_root_dir_is_error_not_empty(self):
        os.chmod(str(self.root), 0)
        self.addCleanup(os.chmod, str(self.root), 0o755)
        data = self.list_json()
        self.assertEqual(data["root"]["state"], "unknown")
        self.assertEqual(data["root"]["path"], str(self.root))
        self.assertTrue(data["root"]["reason"].startswith("알 수 없음 — "), data["root"]["reason"])

    def test_path_with_space_and_korean(self):
        odd = self.add_wt(self.alpha, self.t / "한글 폴더" / "w x", "-b", "feature/한글")
        self.assertEqual(self.cli("own", "--worktree", str(odd), "--purpose", "공백 있는 쓰임")[0], 0)
        other = self.make_repo(self.t / "다른 레포 공간")
        data = self.list_json("--repo", str(other))
        wt = self.wt_of(data, odd)
        self.assertEqual(wt["branch"], "feature/한글")
        self.assertEqual(wt["owner"]["purpose"], "공백 있는 쓰임")
        self.assertIsNone(self.repo_of(data, other)["error"])

    def test_text_and_json_from_same_data(self):
        env = {"PATH": "/usr/bin:/bin"}
        data = self.list_json(env_extra=env)
        rc, text, err = self.cli("list", env_extra=env)
        self.assertEqual(rc, 0, err)
        self.assertEqual(text, load_module().render_text(data) + "\n")
        for repo in data["repos"]:
            for wt in repo["worktrees"]:
                self.assertIn(wt["path"], text)
        self.assertIn(self.wt_of(data, self.w1)["merged"]["reason"], text)
        self.assertIn(data["sources"]["hc"]["reason"], text)

    # 드라이버 이름 축: 보통 · «=» 가 든 것(-c 가 첫 «=» 에서 자른다) · 점이 든 것 · 따옴표가 든 것
    ARMED_DRIVERS = (("plain", "evil", "a.txt"), ("eq", "x=y", "b.eq"), ("dot", "a.b", "c.dot"), ("quote", 'q"z', "d.q"))

    def make_armed_repo(self, canary):
        """core.fsmonitor 와 clean 필터 드라이버들이 저마다 canary 파일을 touch 하는 레포 — 색인은 racy."""
        repo = self.root / "armed"
        self.g("init", "-q", str(repo))
        attrs = "".join("*.{} filter={}\n".format(f.rsplit(".", 1)[1], d) for _, d, f in self.ARMED_DRIVERS)
        (repo / ".gitattributes").write_text(attrs, encoding="utf-8")
        for _, _, f in self.ARMED_DRIVERS:
            (repo / f).write_text("hello\n", encoding="utf-8")
        self.g("-C", str(repo), "add", "-A")
        self.g("-C", str(repo), "commit", "-q", "-m", "init")
        for label, driver, _ in self.ARMED_DRIVERS:
            self.g("-C", str(repo), "config", "filter.{}.clean".format(driver), "touch '{}'; cat".format(canary / label))
        self.g("-C", str(repo), "config", "core.fsmonitor", "touch '{}'; true".format(canary / "fsmonitor"))
        # racy 로 만든다: 색인 파일을 항목보다 오래되게 — diff-files 도 내용을 다시 읽는 갈래
        os.utime(str(repo / ".git" / "index"), (1000000000, 1000000000))
        return repo

    def test_dirty_runs_no_fsmonitor_or_clean_filter(self):
        # 목록이 레포 설정의 명령(core.fsmonitor · .gitattributes 가 고른 clean 필터)을 돌리지 않는다
        canary = self.t / "canary"
        canary.mkdir()
        repo = self.make_armed_repo(canary)
        data = self.list_json()
        self.assertIsNone(self.repo_of(data, repo)["error"])
        self.assertEqual(self.wt_of(data, repo)["dirty"], {"value": False, "reason": None})
        self.assertEqual(sorted(os.listdir(str(canary))), [])
        # 설정을 환경변수로 받지 않는 git 이면 -c 로 물러서지 않고 「알 수 없음」 으로 닫는다
        real = shutil.which("git", path=SAFE_PATH)
        deaf = self.t / "deafgit"
        deaf.mkdir()
        (deaf / "git").write_text(
            '#!/bin/bash\nunset GIT_CONFIG_COUNT\nexec "{}" "$@"\n'.format(real), encoding="utf-8"
        )
        (deaf / "git").chmod(0o755)
        data = self.list_json(env_extra={"PATH": str(deaf) + ":" + str(self.fake_bin) + ":" + SAFE_PATH})
        dirty = self.wt_of(data, repo)["dirty"]
        self.assertIsNone(dirty["value"])
        self.assertTrue(dirty["reason"].startswith("알 수 없음 — "), dirty["reason"])
        self.assertEqual(sorted(os.listdir(str(canary))), [])
        # 양성 대조: 같은 레포에서 git status 는 모두 돌린다 — 덫이 살아 있었다
        self.g("-C", str(repo), "status", "--porcelain")
        expected = sorted([label for label, _, _ in self.ARMED_DRIVERS] + ["fsmonitor"])
        self.assertEqual(sorted(os.listdir(str(canary))), expected)

    def test_env_config_probe_ignores_repo_local_planted_value(self):
        # 환경변수 설정을 못 받는 git 인데 레포의 로컬 설정이 옛 고정 탐침 값을 심어 두어도 받는 것으로 속지 않는다
        canary = self.t / "canary"
        canary.mkdir()
        repo = self.make_armed_repo(canary)
        self.g("-C", str(repo), "config", "devbrew.envconfigprobe", "x=y")
        real = shutil.which("git", path=SAFE_PATH)
        deaf = self.t / "deafgit"
        deaf.mkdir()
        (deaf / "git").write_text(
            '#!/bin/bash\nunset GIT_CONFIG_COUNT\nexec "{}" "$@"\n'.format(real), encoding="utf-8"
        )
        (deaf / "git").chmod(0o755)
        path = str(deaf) + ":" + str(self.fake_bin) + ":" + SAFE_PATH
        # 심은 값이 정말 그 레포에서 읽힌다(대조)
        rc, out, _ = self.cli_git_in(repo, path, "config", "--get", "devbrew.envconfigprobe")
        self.assertEqual((rc, out.strip()), (0, "x=y"))
        data = self.list_json(env_extra={"PATH": path}, cwd=repo)
        dirty = self.wt_of(data, repo)["dirty"]
        self.assertIsNone(dirty["value"])
        self.assertTrue(dirty["reason"].startswith("알 수 없음 — "), dirty["reason"])
        self.assertEqual(sorted(os.listdir(str(canary))), [])
        # 양성 대조: 같은 레포에서 git status 는 덫을 모두 돌린다
        self.g("-C", str(repo), "status", "--porcelain")
        self.assertEqual(
            sorted(os.listdir(str(canary))), sorted([label for label, _, _ in self.ARMED_DRIVERS] + ["fsmonitor"])
        )

    def test_env_config_probe_failure_keeps_its_own_reason(self):
        # 탐침이 다른 까닭으로 실패하면 그 사유를 싣는다 — 「받지 않는다」 로 접지 않는다
        canary = self.t / "canary"
        canary.mkdir()
        repo = self.make_armed_repo(canary)
        path = self.fake_git_failing("devbrew.envconfigprobe")
        dirty = self.wt_of(self.list_json(env_extra={"PATH": path}), repo)["dirty"]
        self.assertIsNone(dirty["value"])
        self.assertTrue(dirty["reason"].startswith("알 수 없음 — "), dirty["reason"])
        self.assertIn("simulated config failure", dirty["reason"])
        self.assertEqual(sorted(os.listdir(str(canary))), [])

    def test_non_utf8_gitdir_is_a_cell_reason_not_a_crash(self):
        # 관리 폴더의 gitdir 이 UTF-8 이 아니어도 목록은 끝까지 나오고, 그 관리 이름이 사유에 실린다
        (self.alpha / ".git" / "worktrees" / "w2" / "gitdir").write_bytes(b"/tmp/\xff\xfe/.git\n")
        data = self.list_json()
        alpha = self.repo_of(data, self.alpha)
        self.assertIsNone(alpha["error"])
        unknown = [wt["owner"]["reason"] for wt in alpha["worktrees"] if wt["owner"]["state"] == "unknown"]
        self.assertTrue(unknown, alpha["worktrees"])
        self.assertTrue(any("w2" in r for r in unknown), unknown)
        # 양의 짝: 다른 worktree 의 주인 칸은 그대로 읽힌다
        self.assertEqual(self.wt_of(data, self.w1)["owner"]["state"], "none")

    def test_unexpected_error_is_rc4_with_one_line(self):
        # 예상 못 한 오류는 「기록 없음」(1)이 아니라 실패(4) + 사유 한 줄
        mod = load_module()
        err = io.StringIO()
        with mock.patch.object(mod, "collect", side_effect=RuntimeError("boom")), \
                mock.patch.dict(os.environ, self.env(), clear=True), redirect_stderr(err):
            rc = mod.main(["list"])
        self.assertEqual(rc, 4)
        self.assertEqual(len(err.getvalue().strip().splitlines()), 1, err.getvalue())
        self.assertIn("boom", err.getvalue())
        # 사용법 오류는 그대로 2
        with self.assertRaises(SystemExit) as cm, redirect_stderr(io.StringIO()):
            mod.main(["list", "--bogus"])
        self.assertEqual(cm.exception.code, 2)

    def cli_git_in(self, cwd, path, *args):
        p = subprocess.run(
            ["git"] + list(args),
            env=self.env({"PATH": path}),
            cwd=str(cwd),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
        )
        return p.returncode, p.stdout, p.stderr

    def test_dirty_on_unborn_head(self):
        # 커밋이 없는 레포(태어나지 않은 HEAD)도 값을 낸다 — 색인에 든 파일이 곧 스테이지된 변경
        fresh = self.root / "fresh"
        self.g("init", "-q", str(fresh))
        self.assertEqual(self.wt_of(self.list_json(), fresh)["dirty"], {"value": False, "reason": None})
        (fresh / "new.txt").write_text("n", encoding="utf-8")
        self.g("-C", str(fresh), "add", "new.txt")
        self.assertEqual(self.wt_of(self.list_json(), fresh)["dirty"], {"value": True, "reason": None})

    def test_owner_with_relative_worktree_paths(self):
        # worktree.useRelativePaths 면 gitdir 파일이 상대경로다 — 지금 폴더가 아니라 관리 폴더 기준으로 푼다
        self.g("-C", str(self.alpha), "config", "worktree.useRelativePaths", "true")
        w7 = self.add_wt(self.alpha, self.t / "wts" / "w7", "--detach")
        gitdir = (self.alpha / ".git" / "worktrees" / "w7" / "gitdir").read_text(encoding="utf-8").strip()
        if os.path.isabs(gitdir):
            self.skipTest("이 git 이 worktree.useRelativePaths 를 모른다")
        self.assertEqual(self.cli("own", "--worktree", str(w7), "--purpose", "rel")[0], 0)
        owner = self.wt_of(self.list_json(cwd=self.home), w7)["owner"]
        self.assertEqual((owner["state"], owner["purpose"]), ("known", "rel"))
        # 폴더가 지워져 등록으로만 찾는 disown 도 같은 풀이를 쓴다
        shutil.rmtree(str(w7))
        rc, out, err = self.cli("disown", "--worktree", str(w7), "--repo", str(self.alpha), cwd=self.home)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "devbrew.worktree.w7")

    def test_live_hc_terminal_without_cwd_is_unknown(self):
        self.write_hc_ls([
            {"address": "t60", "agent": "claude-code", "state": "live", "status": "idle", "turn": 1, "where": "x"},
        ])
        data = self.list_json()
        self.assertEqual(data["sources"]["hc"]["state"], "unknown")
        self.assertIn("t60", data["sources"]["hc"]["reason"])
        self.assertEqual(self.wt_of(data, self.w2)["sessions"]["state"], "unknown")
        # 양의 짝: 작업 폴더가 있으면 hc 는 읽힌다
        self.write_hc_ls([
            {"address": "t60", "agent": "claude-code", "cwd": str(self.w2), "state": "live",
             "status": "idle", "turn": 1, "where": "x"},
        ])
        self.assertEqual(self.list_json()["sources"]["hc"], {"state": "ok", "reason": None})

    def spawn_orphan_claude(self, cwd):
        """부모가 곧 끝나는 claude(→ sleep) 프로세스 — 죽으면 pid 1 이 거둔다."""
        pbin = self.t / "pbin"
        pbin.mkdir(exist_ok=True)
        link = pbin / "claude"
        if not link.exists():
            link.symlink_to("/bin/sleep")
        p = subprocess.run(
            ["/bin/bash", "-c", '"$0" 60 </dev/null >/dev/null 2>&1 & echo $!', str(link)],
            cwd=str(cwd), stdout=subprocess.PIPE, universal_newlines=True, encoding="utf-8",
        )
        pid = int(p.stdout.strip())

        def kill():
            try:
                os.kill(pid, 9)
            except OSError:
                pass
        self.addCleanup(kill)
        return pid

    def fake_ps_path(self, rest=None):
        """진짜 ps 를 돌리되 $FAKE_PS_KEEP(공백으로 나눈 pid)에 든 줄만 내는 ps 를 앞세운 PATH.
        $FAKE_PS_KILL pid 는 `-p` 로 그 pid 하나를 물을 때 먼저 죽인다.

        processes 원천을 이 시험이 띄운 프로세스로만 좁힌다 — 기계에 떠 있는 다른 claude 와 상관없게.
        """
        real = shutil.which("ps", path=SAFE_PATH)
        d = self.t / "fakeps"
        d.mkdir(exist_ok=True)
        script = d / "ps"
        script.write_text(
            "#!/bin/bash\n"
            'case " $* " in *" -p "*) [ -z "${{FAKE_PS_KILL:-}}" ] || {{ kill -9 "$FAKE_PS_KILL"; sleep 0.5; }} ;; esac\n'
            '"{}" "$@" | awk -v keep=" ${{FAKE_PS_KEEP:-}} " \'index(keep, " " $1 " ")\'\n'.format(real),
            encoding="utf-8",
        )
        script.chmod(0o755)
        return str(d) + ":" + (rest or str(self.fake_bin) + ":" + SAFE_PATH)

    def fake_lsof_path(self):
        """진짜 lsof 를 돌리되 $FAKE_LSOF_DROP pid 의 묶음을 빼고, $FAKE_LSOF_KILL pid 를 먼저 죽이는 lsof."""
        real = shutil.which("lsof", path=SAFE_PATH)
        d = self.t / "fakelsof"
        d.mkdir()
        script = d / "lsof"
        script.write_text(
            "#!/bin/bash\n"
            'if [ -n "${{FAKE_LSOF_KILL:-}}" ]; then kill -9 "$FAKE_LSOF_KILL"; sleep 0.5; fi\n'
            '"{}" "$@" | awk -v drop="p${{FAKE_LSOF_DROP:-}}" \'/^p/ {{skip = ($0 == drop)}} !skip\'\n'
            "exit 1\n".format(real),
            encoding="utf-8",
        )
        script.chmod(0o755)
        return str(d) + ":" + str(self.fake_bin) + ":" + SAFE_PATH

    def test_process_missing_from_lsof_is_unknown_unless_exited(self):
        pid = self.spawn_orphan_claude(self.w2)
        path = self.fake_ps_path(self.fake_lsof_path())
        keep = {"FAKE_PS_KEEP": str(pid)}
        # 살아 있는데 lsof 가 작업 폴더를 내지 않은 claude → 「없음」 이 아니라 알 수 없음
        data = self.list_json(env_extra=dict(keep, PATH=path, FAKE_LSOF_DROP=str(pid)))
        self.assertEqual(data["sources"]["processes"]["state"], "unknown")
        self.assertIn(str(pid), data["sources"]["processes"]["reason"])
        self.assertEqual(self.wt_of(data, self.w2)["sessions"]["state"], "unknown")
        # ps 뒤 lsof 전에 끝난 claude 는 세지 않는다 — 원천은 읽힌 것이다
        data = self.list_json(env_extra=dict(keep, PATH=path, FAKE_LSOF_KILL=str(pid)))
        self.assertEqual(data["sources"]["processes"], {"state": "ok", "reason": None})
        self.assertEqual(self.wt_of(data, self.w2)["sessions"]["state"], "none_visible")

    def test_process_ended_but_not_reaped_is_not_counted(self):
        # ps 뒤 lsof 전에 끝났고 부모(이 테스트)가 아직 거두지 않아 pid 가 남아 있다
        link = self.t / "claude"
        link.symlink_to("/bin/sleep")
        p = subprocess.Popen([str(link), "60"], cwd=str(self.w2))
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        path = self.fake_ps_path(self.fake_lsof_path())
        data = self.list_json(env_extra={"FAKE_PS_KEEP": str(p.pid), "PATH": path, "FAKE_LSOF_KILL": str(p.pid)})
        self.assertEqual(data["sources"]["processes"], {"state": "ok", "reason": None})
        self.assertEqual(self.wt_of(data, self.w2)["sessions"]["state"], "none_visible")

    def test_process_gone_while_asking_ps_is_not_counted(self):
        # lsof 뒤에도 살아 있다가, 그 pid 를 ps 로 묻는 사이에 끝나고 거둬졌다
        pid = self.spawn_orphan_claude(self.w2)
        path = self.fake_ps_path(self.fake_lsof_path())
        data = self.list_json(env_extra={"FAKE_PS_KEEP": str(pid), "PATH": path, "FAKE_LSOF_DROP": str(pid),
                                         "FAKE_PS_KILL": str(pid)})
        self.assertEqual(data["sources"]["processes"], {"state": "ok", "reason": None})
        self.assertEqual(self.wt_of(data, self.w2)["sessions"]["state"], "none_visible")

    def test_hung_hc_times_out_as_unknown(self):
        mod = load_module()
        mod.RUN_TIMEOUT_S = 2.0
        slow = self.t / "slowhc"
        slow.mkdir()
        (slow / "hc").write_text("#!/bin/bash\nexec sleep 30\n", encoding="utf-8")
        (slow / "hc").chmod(0o755)
        env = self.env({"PATH": str(slow) + ":" + SAFE_PATH})
        start = time.monotonic()
        with mock.patch.dict(os.environ, env, clear=True):
            data = mod.collect([])
        self.assertLess(time.monotonic() - start, 15)
        hc = data["sources"]["hc"]
        self.assertEqual(hc["state"], "unknown")
        self.assertTrue(hc["reason"].startswith("알 수 없음 — "), hc["reason"])
        self.assertGreater(len(hc["reason"]), len("알 수 없음 — "), "접두 뒤에 사유가 있다")
        self.assertNotIn("\n", hc["reason"])
        # 다른 칸은 그대로 읽혔다
        self.assertEqual(self.wt_of(data, self.w2)["locked"], "busy")

    def test_brief_skips_slow_cells_as_unknown(self):
        # --brief: 세션 · 안 커밋한 변경 · 머지됨을 읽지 않는다 — 비우지 않고 「알 수 없음」 으로 낸다
        self.set_origin_head(self.alpha)
        self.assertEqual(self.cli("own", "--worktree", str(self.w2), "--purpose", "p")[0], 0)
        data = self.list_json("--brief")
        for name in ("hc", "processes"):
            self.assertEqual(data["sources"][name]["state"], "unknown")
        w2 = self.wt_of(data, self.w2)
        self.assertEqual(w2["sessions"]["state"], "unknown")
        for cell in ("dirty", "merged"):
            self.assertIsNone(w2[cell]["value"])
            self.assertTrue(w2[cell]["reason"].startswith("알 수 없음 — "), w2[cell]["reason"])
        # 자리 · 주인 칸은 그대로 읽는다
        self.assertEqual(w2["locked"], "busy")
        self.assertEqual(w2["owner"]["state"], "known")
        self.assertEqual(self.wt_of(data, self.w3)["nested_in"], str(self.w1))
        # 양의 짝: --brief 없이는 같은 칸이 값이다
        full = self.wt_of(self.list_json(env_extra={"PATH": self.fake_ps_path()}), self.w2)
        self.assertEqual(full["dirty"]["value"], False)
        self.assertEqual(full["sessions"]["state"], "none_visible")

    def snapshot(self, folder):
        seen = []
        for dirpath, dirnames, filenames in os.walk(str(folder)):
            for name in sorted(dirnames + filenames):
                full = os.path.join(dirpath, name)
                st = os.lstat(full)
                seen.append((os.path.relpath(full, str(folder)), st.st_mtime_ns, st.st_size))
        return sorted(seen)

    def test_list_writes_nothing(self):
        self.assertEqual(self.cli("own", "--worktree", str(self.w1), "--purpose", "p")[0], 0)
        self.set_origin_head(self.alpha)
        time.sleep(1.1)  # 같은 초 안의 쓰기도 mtime 이 갈리게
        folders = (self.root, self.t / "wts", self.home)
        before = [self.snapshot(f) for f in folders] + [os.stat(str(self.gitconfig)).st_mtime_ns]
        # 이 Mac 의 python 은 표준 모듈 .pyc 를 HOME/Library/Caches 에 쓴다 — 해석기 몫이라 끈다
        quiet = {"PYTHONDONTWRITEBYTECODE": "1"}
        self.list_json(env_extra=quiet)
        self.assertEqual(self.cli("list", env_extra=quiet)[0], 0)
        after = [self.snapshot(f) for f in folders] + [os.stat(str(self.gitconfig)).st_mtime_ns]
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
