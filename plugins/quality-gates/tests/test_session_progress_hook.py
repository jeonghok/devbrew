"""압축 직후 훅을 등록된 글자 그대로 돌려 본다 — hooks.json 의 명령, 해석기, 진입 파일, 모듈이 이어지는가.

어떤 결과 파일을 알리는지의 갈래는 test_session_progress.py 에 있다.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import session_progress  # noqa: E402

SID = "aaaaaaaa-1111-2222-3333-444444444444"
OTHER_UNUSED = "cccccccc-1111-2222-3333-444444444444"


def registered_hook():
    with open(ROOT / "hooks" / "hooks.json", encoding="utf-8") as fh:
        [entry] = json.load(fh)["hooks"]["SessionStart"]
    [hook] = entry["hooks"]
    return hook


def child_env(**more):
    """개발자 셸의 DEVBREW_PYTHON 과 git 훅의 GIT_DIR 같은 값이 자식에게 새지 않게 한다."""
    kept = {name: value for name, value in os.environ.items()
            if not name.startswith("DEVBREW_") and not name.startswith("GIT_")}
    kept.update(more)
    return kept


class RegisteredHook(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        holder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(holder.cleanup)
        cls.tmp = Path(os.path.realpath(holder.name))
        cls.repo = cls.tmp / "작업 폴더" / "repo"
        subprocess.run(["git", "init", "-q", str(cls.repo)], check=True, env=child_env())
        cls.own_path = cls.repo / ".claude" / "quality-gates" / SID / "result.md"
        cls.own_path.parent.mkdir(parents=True)
        cls.own_path.write_text('---\nsession_id: "{0}"\n---\n\n# qg result\n'.format(SID), encoding="utf-8")

    def run_hook_raw(self, raw, root=ROOT, **env):
        proc = subprocess.Popen(["/bin/sh", "-c", registered_hook()["command"]], cwd=str(self.repo),
                                env=child_env(CLAUDE_PLUGIN_ROOT=str(root), **env),
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = proc.communicate(raw.encode("utf-8"), timeout=60)
        self.assertEqual(err, b"")
        return proc.returncode, out.decode("utf-8")

    def run_hook(self, payload, path=None, **more):
        if path is not None:
            more["PATH"] = path
        return self.run_hook_raw(json.dumps(payload), **more)

    def test_git_wait_ends_before_the_hook_timeout(self):
        """git 이 답하지 않아도 하니스가 훅을 끊기 전에 확인하지 못했다고 알릴 수 있다."""
        self.assertLess(session_progress.GIT_SECONDS, registered_hook()["timeout"])

    def test_hook_command_emits_additional_context(self):
        payload = {"session_id": SID, "cwd": str(self.repo), "hook_event_name": "SessionStart", "source": "compact"}
        rc, out = self.run_hook(payload)
        self.assertEqual(rc, 0)
        doc = json.loads(out)
        self.assertEqual(list(doc), ["hookSpecificOutput"])
        said = doc["hookSpecificOutput"]
        self.assertEqual(said["hookEventName"], "SessionStart")
        self.assertIn(str(self.own_path), said["additionalContext"])

    def test_hook_command_silent_without_progress(self):
        self.assertEqual(self.run_hook({"session_id": OTHER_UNUSED, "cwd": str(self.repo)}), (0, ""))

    def test_hook_command_silent_for_subagent(self):
        payload = {"session_id": SID, "cwd": str(self.repo), "agent_id": "ad4aa916d694a8f4c"}
        self.assertEqual(self.run_hook(payload), (0, ""))

    def test_hook_command_bad_input(self):
        cases = {"not json": "훅 입력을 읽지 못해",
                 "[1, 2]": "훅 입력을 읽지 못해",
                 json.dumps({"session_id": SID}): "작업 폴더를 읽지 못해"}
        for raw, reason in cases.items():
            with self.subTest(raw):
                rc, out = self.run_hook_raw(raw)
                said = json.loads(out)["hookSpecificOutput"]["additionalContext"]
                self.assertEqual(rc, 0)
                self.assertIn(reason, said)
                self.assertIn("확인하지 못했다", said)

    def test_hook_command_writes_no_bytecode(self):
        """모듈을 가져와도 `.pyc` 를 남기지 않는다. 빈 PYTHONPYCACHEPREFIX 에 이 플러그인의
        hooks/ · scripts/ 것이 생기는지로 본다 — 레포 안 가상환경은 Python 이 켜질 때 제 .pyc 를 쓴다."""
        with tempfile.TemporaryDirectory() as empty, unittest.mock.patch.dict(os.environ):
            os.environ.pop("PYTHONDONTWRITEBYTECODE", None)   # 부모가 준 값으로 통과하지 않게
            rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, PYTHONPYCACHEPREFIX=empty)
            ours = [Path(empty, *(ROOT / part).parts[1:]) for part in ("hooks", "scripts")]
            self.assertTrue(os.listdir(empty), "표준 라이브러리 것도 없다 — 환경변수가 훅까지 가지 않았다")
            self.assertEqual([p.name for side in ours for p in side.rglob("*.pyc")], [])
        self.assertEqual((rc, str(self.own_path) in out), (0, True))

    def test_hook_command_runs_from_path_with_space(self):
        """설치 경로에 공백이 있어도 해석기와 진입 파일이 한 인자씩으로 간다."""
        spaced = self.tmp / "설치 폴더" / "quality-gates"
        for part in ("hooks", "scripts"):
            shutil.copytree(str(ROOT / part), str(spaced / part), ignore=shutil.ignore_patterns("__pycache__"))
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, root=spaced)
        self.assertEqual((rc, str(self.own_path) in out), (0, True))

    def test_hook_command_when_module_breaks(self):
        """모듈 파일이 빠진 설치본. 예외의 글이 아니라 종류 이름만 나온다."""
        partial = self.tmp / "partial"
        for rel in ("hooks/session-progress-notice.py", "scripts/devbrew-python.sh"):
            (partial / rel).parent.mkdir(parents=True)
            shutil.copy(str(ROOT / rel), str(partial / rel))
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, root=partial)
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["additionalContext"],
                         "[quality-gates] 압축 직후 확인 — "
                         "훅이 멈춰 이 세션의 진행 파일을 확인하지 못했다(ModuleNotFoundError).")

    def test_hook_command_without_python(self):
        rc, out = self.run_hook({"session_id": SID, "cwd": str(self.repo)}, path="/nonexistent")
        said = json.loads(out)["hookSpecificOutput"]
        self.assertEqual(rc, 0)
        self.assertIn("Python 을 찾지 못했다", said["additionalContext"])


if __name__ == "__main__":
    unittest.main()
