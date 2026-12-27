# Lookout 의 시작 글 — 화면(main.js)이 이 파일의 글을 파이썬의 -c 인자로 넘긴다.
# 그 머신에 깔린 spec-distill 가운데 가장 새 판의 수집기(scripts/lookout_collect.py)를 찾아
# 같은 파이썬으로 돌리고, 받은 인자를 모두 그대로 넘긴다. 출력과 종료 코드는 수집기의 것이다.
# 찾지 못하면 표준 출력은 비우고, 표준 오류에 이유 한 줄을 내고 종료 코드 3 으로 끝난다.
# 수집기를 고르는 인자는 받지 않는다(결정 B37).
# 혼자 도는 글이라 레포 모듈을 쓰지 못한다 — Claude Code 설정 폴더의 기본값도 여기 둔다.
# 수집기는 Claude Code 의 플러그인 설치 기록에서 찾는다(dependencies.md 「플러그인 설치 기록」).
# 표준 라이브러리만 쓰고 파이썬 3.9 에서 돈다.
import sys

if sys.path and sys.path[0] == "":
    del sys.path[0]   # -c 로 돌면 현재 폴더가 맨 앞이다 — 그 폴더의 json.py 따위를 읽지 않는다

import json  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402

PLUGIN_PREFIX = "spec-distill@"
COLLECTOR = os.path.join("scripts", "lookout_collect.py")


def registry_path():
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    return os.path.join(base, "plugins", "installed_plugins.json")


def version_key(value):
    """점으로 나눈 수의 차례. 수로만 된 판이 아니면 수로 된 어느 판보다 뒤에 둔다."""
    parts = value.split(".") if isinstance(value, str) else []
    if parts and all(p.isascii() and p.isdigit() for p in parts):
        return (1, tuple(int(p) for p in parts))
    return (0, ())


def find(path):
    """(수집기 경로, None) — 찾지 못하면 (None, 이유)."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return None, "설치 기록이 없다: " + path
    except (OSError, ValueError) as e:
        return None, "설치 기록을 읽지 못했다: %s (%s)" % (path, e)
    plugins = data.get("plugins") if isinstance(data, dict) else None
    if not isinstance(plugins, dict):
        return None, "설치 기록에 plugins 표가 없다: " + path
    found = []
    for name, entries in plugins.items():
        if not name.startswith(PLUGIN_PREFIX) or not isinstance(entries, list):
            continue
        for entry in entries:
            root = entry.get("installPath") if isinstance(entry, dict) else None
            if isinstance(root, str) and root and os.path.isfile(os.path.join(root, COLLECTOR)):
                found.append((version_key(entry.get("version")), os.path.join(root, COLLECTOR)))
    if not found:
        return None, "설치 기록에 %s 가 있는 spec-distill 이 없다: %s" % (COLLECTOR, path)
    return max(found, key=lambda item: item[0])[1], None


def main(argv):
    script, why = find(registry_path())
    if script is None:
        sys.stderr.write("Lookout 수집기를 찾지 못했다 — " + why.replace("\r", " ").replace("\n", " ") + "\n")
        return 3
    code = subprocess.call([sys.executable, script] + argv)
    return code if code >= 0 else 128 - code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
