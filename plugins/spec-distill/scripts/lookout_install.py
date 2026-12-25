#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_install.py — Lookout mod 를 herdr 의 mod 폴더에 넣고(필요하면) 연다. 인자는 받지 않는다.

원본은 이 스크립트 옆 `../herdr/lookout`, 판은 `../.claude-plugin/plugin.json` 의 `version` 이다. 깔 자리는
`<herdr 홈>/mods/lookout` — herdr 홈은 환경 변수 `HERDR_APP_HOME`, 없으면 `repo_defaults.HERDR_HOME`.
깔린 폴더의 판 표지 `.lookout-install.json` 은 `{"installed_by": <플러그인 이름>, "version": <판>}` 이다.

- 깔 자리가 없다 → 넣는다. 판 표지가 없거나 깨졌거나 `installed_by` 가 다르다 → 아무것도 바꾸지 않는다(rc 4).
  판 표지의 판이 다르다 → 폴더를 통째로 새 것으로 바꾼다(herdr 가 써 넣은 파일 포함). 판이 같다 → 그대로 둔다.
- 넣거나 바꿀 때는 herdr 홈 안, `mods/` 밖의 임시 폴더에 다 쓰고 판 표지까지 쓴 뒤 이름을 바꿔 넣는다 — 반쯤 복사된
  폴더가 `lookout` 이라는 이름으로 보이지 않는다.
- 연다: `herdr-app status` 의 `overlays` 에 `lookout` 이 없을 때만 `herdr-app do mod.open` 을 부른다 — 떠 있는 것을
  다시 부르면 닫힌다.
- herdr 는 `mods/` 에 새로 생긴 폴더를 바로 알아보지 못한다 — 그동안 `mod.open` 은 「no mod folder」 로 실패한다(herdr-app
  0.1.21 에서 재니 1초 안부터 13초까지였다). 그래서 이번에 폴더를 놓았으면 열릴 때까지 `NOTICE_WAIT` 초 동안 다시 부른다.
  다시 부르기 전에도 매번 `status` 를 본다.

rc: 0 = 넣었거나 그대로 두고, 열었거나 이미 열려 있다 · 3 = `herdr-app` 명령이 없다(check_deps.py 의 줄을 낸다) ·
4 = Lookout 이 넣지 않은 같은 이름의 폴더가 있다 · 5 = herdr-app 이 실패했다(그 오류 글을 그대로 낸다).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_deps  # noqa: E402
import repo_defaults  # noqa: E402

PLUGIN_ROOT = HERE.parent
NAME = "lookout"
SOURCE = PLUGIN_ROOT / "herdr" / NAME
MARKER = ".lookout-install.json"
HERDR = "herdr-app"
NOTICE_WAIT = 30.0    # herdr 가 방금 놓은 폴더를 알아볼 때까지 기다리는 초
NOTICE_PAUSE = 0.5    # 다시 부르기 사이의 초

INSTALLED = "Lookout 을 넣었습니다 — %s"
REPLACED = "Lookout 을 새 버전으로 바꿨습니다 — %s → %s"
OPENED = "Lookout 을 열었습니다"
ALREADY_OPEN = "Lookout 이 이미 열려 있습니다"
FOREIGN = "같은 이름의 폴더가 이미 있어 넣지 않았습니다 — %s"


class ForeignFolder(Exception):
    """깔 자리에 Lookout 이 넣지 않은 같은 이름의 폴더가 있다."""


class HerdrFailed(Exception):
    """herdr-app 이 0 이 아닌 종료 코드로 끝났다. 값은 그 오류 글."""


def herdr(exe: str, *args: str) -> str:
    done = subprocess.run([exe, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode != 0:
        raise HerdrFailed(done.stderr or done.stdout)
    return done.stdout


def open_mod(exe: str, wait: float) -> str:
    """덮개가 떠 있지 않으면 `mod.open` 을 부르고, 낼 글을 돌려준다. `mod.open` 이 실패하면 `wait` 초가 지날 때까지
    처음부터 다시 하고, 그래도 안 되면 마지막 오류를 올린다. `status` 가 실패하면 기다리지 않고 바로 올린다."""
    until = time.monotonic() + wait
    while True:
        if NAME in json.loads(herdr(exe, "status")).get("overlays", []):
            return ALREADY_OPEN
        try:
            herdr(exe, "do", "mod.open", json.dumps({"name": NAME}))
            return OPENED
        except HerdrFailed:
            if time.monotonic() >= until:
                raise
        time.sleep(NOTICE_PAUSE)


def read_marker(target: Path):
    """깔린 폴더의 판 표지(dict). 없거나 읽지 못하거나 깨졌으면 None."""
    try:
        value = json.loads((target / MARKER).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def installed(target: Path, mine: dict):
    """깔린 우리 폴더의 판 표지. 아무것도 없으면 None, 우리가 넣지 않은 것이 있으면 ForeignFolder."""
    if not os.path.lexists(str(target)):
        return None
    found = read_marker(target)
    if found is None or found.get("installed_by") != mine["installed_by"]:
        raise ForeignFolder(str(target))
    return found


def place(home: Path, target: Path, marker: dict) -> None:
    """원본을 herdr 홈 안 임시 폴더에 복사하고 판 표지를 쓴 뒤 깔 자리로 옮긴다. 깔린 폴더가 있으면 통째로 바꾼다.
    누구의 폴더인지는 옮기기 직전에 다시 본다 — 복사하는 동안 남의 폴더가 생겼으면 ForeignFolder."""
    target.parent.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=".lookout-install-", dir=str(home)))
    try:
        new = work / NAME
        shutil.copytree(str(SOURCE), str(new))
        (new / MARKER).write_text(json.dumps(marker, ensure_ascii=False) + "\n", encoding="utf-8")
        if installed(target, marker) is not None:
            os.rename(str(target), str(work / "old"))
        os.rename(str(new), str(target))
    finally:
        shutil.rmtree(str(work), ignore_errors=True)


def main() -> int:
    try:
        getattr(sys.stdout, "reconfigure")(encoding="utf-8", errors="backslashreplace")
    except (AttributeError, ValueError):
        pass
    exe = shutil.which(HERDR)
    if exe is None:
        return check_deps.main(["entry", "--plugin-root", str(PLUGIN_ROOT), "--need", HERDR])
    manifest = json.loads((PLUGIN_ROOT / ".claude-plugin" / repo_defaults.VERSION_FILE).read_text(encoding="utf-8"))
    mine = {"installed_by": manifest["name"], "version": manifest["version"]}
    home = Path(os.environ.get("HERDR_APP_HOME") or os.path.expanduser(repo_defaults.HERDR_HOME))
    target = home / "mods" / NAME
    placed = False
    try:
        found = installed(target, mine)
        if found is None or found.get("version") != mine["version"]:
            place(home, target, mine)
            placed = True
            print(INSTALLED % mine["version"] if found is None else REPLACED % (found.get("version"), mine["version"]), flush=True)
    except ForeignFolder as exc:
        print(FOREIGN % exc)
        return 4
    try:
        print(open_mod(exe, NOTICE_WAIT if placed else 0))
    except HerdrFailed as exc:
        sys.stderr.write(str(exc))
        return 5
    return 0


if __name__ == "__main__":
    sys.exit(main())
