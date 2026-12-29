"""그림 테스트가 함께 쓰는 것: diagram-design 을 찾는 일과, 고장 난 diagram-design 을 흉내 낸 폴더."""
import json
import os
import shutil
import unittest
from pathlib import Path


def diagram_design():
    """diagram-design skill 의 폴더. 제품 코드는 설치 폴더를 뒤지지 않는다. 이 찾기는 테스트에만 있다."""
    given = os.environ.get("DIAGRAM_DESIGN_DIR")
    if given:
        return Path(given)
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    try:
        plugins = json.loads((config / "plugins/installed_plugins.json").read_text(encoding="utf-8"))["plugins"]
        installs = plugins["diagram-design@diagram-design"]
    except (OSError, ValueError, KeyError):
        installs = []
    for install in installs:
        folder = Path(install["installPath"]) / "skills/diagram-design"
        if folder.is_dir():
            return folder
    raise unittest.SkipTest("diagram-design 을 찾지 못했다 — DIAGRAM_DESIGN_DIR 로 그 skill 의 폴더를 준다")


def tools_with(folder, name, body, real=None):
    """`scripts/<name>` 의 내용을 `body` 로 둔 skill 폴더. `real` 을 주면 나머지 스크립트는 진짜를 쓴다."""
    scripts = Path(folder) / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    for other in ("mermaid_extract.py", "verify_geometry.py"):
        if real is not None and other != name:
            shutil.copy(real / "scripts" / other, scripts / other)
    if body is not None:
        (scripts / name).write_text(body, encoding="utf-8")
    return Path(folder)
