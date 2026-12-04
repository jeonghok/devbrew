"""plugin-audit detect_codex.sh — 이 사본 몫의 케이스(자기 끄기 변수 · 이웃 변수 무효 · conf 변수 이름 · timeout 없음 · 바닥 값). 판정 갈래 공통 케이스는 qg `test_detect_codex.sh` 가 정본이다.

왜 python인가: plugin-audit의 테스트 층은 unittest다(`tests/test_*.py`).
검사 대상은 bash 스크립트지만 하니스는 이 플러그인의 기성 규약을 따른다.
"""
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # plugins/plugin-audit
PROBE = ROOT / "scripts" / "detect_codex.sh"
CONF = ROOT / "scripts" / "codex-killswitch.conf"
QG_MOCKS = ROOT.parent / "quality-gates" / "tests" / "mocks"


TIMEOUT_NAMES = ("timeout", "gtimeout")


def system_farm_without_timeout(dest):
    """/usr/bin · /bin 의 실행 파일을 dest 에 심볼릭 링크로 모으되 timeout · gtimeout 만 뺀다.
    OS 가 /usr/bin/timeout 을 싣는 기계에서도 「timeout 없음」 을 시험이 스스로 만든다."""
    import os
    dest = Path(dest)
    for d in ("/usr/bin", "/bin"):
        for name in sorted(os.listdir(d)):
            if name in TIMEOUT_NAMES or os.path.lexists(dest / name):
                continue
            os.symlink(os.path.join(d, name), dest / name)
    return dest


def run(env_extra=None, path_dirs=None, system="/usr/bin:/bin"):
    import os
    env = dict(os.environ)
    env.pop("CODEX_SANDBOX", None)
    env.pop("CODEX_SESSION_ID", None)
    env.pop("DEVBREW_PLUGIN_AUDIT_DISABLE_CODEX", None)
    if path_dirs is not None:
        env["PATH"] = ":".join(str(p) for p in path_dirs) + ":" + system
    env.update(env_extra or {})
    p = subprocess.run(["bash", str(PROBE)], capture_output=True, text=True, env=env)
    return p.stdout


class TestDetectCodex(unittest.TestCase):
    def _mocks(self, name):
        return [QG_MOCKS / name, QG_MOCKS / "bin-stubs"]

    def test_3_kill_switch(self):
        out = run({"DEVBREW_PLUGIN_AUDIT_DISABLE_CODEX": "1"})
        self.assertIn("skip_reason: kill_switch", out)

    def test_7_timeout_binary_missing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            farm = str(system_farm_without_timeout(td))
            out = run({"CODEX_API_KEY": "t"}, [QG_MOCKS / "safe-v1"], system=farm)
        self.assertIn("skip_reason: timeout_binary_missing", out)

    def test_8_foreign_kill_switch_inert(self):
        # 이웃 플러그인의 변수는 이 사본에 무효해야 한다.
        out = run({"CODEX_API_KEY": "t", "DEVBREW_QUALITY_GATES_DISABLE_CODEX": "1"},
                  self._mocks("safe-v1"))
        self.assertIn("codex_available: true", out)

    def test_11_kill_switch_var_name(self):
        # 재조준(F1/C1, 2026-08-17): PROBE 는 정본을 가리키는 심볼릭 링크라 본문에
        # 변수명 리터럴이 없다(형제 conf 로 이동). 형제 conf 로 재조준한다 — 부재는
        # assertTrue 로 fail-closed(테스트 실패)한다.
        self.assertTrue(CONF.is_file(), f"conf 없음: {CONF}")
        body = CONF.read_text(encoding="utf-8")
        self.assertIn("CODEX_KILL_SWITCH_VAR=DEVBREW_PLUGIN_AUDIT_DISABLE_CODEX", body)

    def test_12_no_stale_foreign_var(self):
        self.assertTrue(CONF.is_file(), f"conf 없음: {CONF}")
        body = CONF.read_text(encoding="utf-8")
        self.assertNotIn("DEVBREW_QUALITY_GATES_DISABLE_CODEX", body)
        self.assertNotIn("DEVBREW_SPEC_DISTILL_DISABLE_CODEX", body)

    def test_14_floor_value_is_declared(self):
        # 바닥 값이 리터럴로 선언돼 있어야 한다 — 값을 지우면 아래 비교가 통째로 무의미해진다.
        self.assertIn("CODEX_VERSION_FLOOR='0.118.0'", PROBE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
