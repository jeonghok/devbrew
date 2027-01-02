"""본문과 단계 파일을 되붙인 글을 파이썬 테스트에 준다 — 목록과 끼우는 법은 reconstruct-skill.sh 하나에 있다."""
import os
import subprocess
from pathlib import Path

LIB = Path(__file__).resolve().parent / "reconstruct-skill.sh"
SKILL = LIB.parents[2] / "skills" / "quality-pipeline" / "SKILL.md"


def skill_file(folder) -> Path:
    """되붙인 글을 folder 안에 만들고 그 경로를 낸다. 되붙이지 못하면 까닭과 함께 AssertionError."""
    r = subprocess.run(["bash", "-c", '. "$1" && reconstruct_skill_md "$2"', "_", str(LIB), str(SKILL)],
                       env=dict(os.environ, TMPDIR=str(folder)), stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0 or not r.stdout.strip():
        raise AssertionError("본문과 단계 파일을 되붙이지 못했다: " + r.stderr)
    return Path(r.stdout.strip())


def moved_text() -> str:
    """펜스에서 옮긴 셸 스크립트의 글. 하나라도 읽지 못하면 까닭과 함께 AssertionError."""
    r = subprocess.run(["bash", "-c", '. "$1" && moved_text', "_", str(LIB)], stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0 or not r.stdout.strip():
        raise AssertionError("펜스에서 옮긴 스크립트를 읽지 못했다: " + r.stderr)
    return r.stdout


def skill_text() -> str:
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        return skill_file(d).read_text(encoding="utf-8")
