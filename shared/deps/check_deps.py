#!/usr/bin/env python3
"""진입에서 쓰는 프로그램이 깔려 있는지 본다.

하위 명령:
  entry --plugin-root R --need <이름,…>
      `--need` 의 이름마다 PATH 에 그 이름의 프로그램이 있는지 본다. 판은 재지 않고 프로그램을 실행하지도
      않는다. 없는 이름마다 `멈춤` 줄을 내고 rc 3, 모두 있으면 `ok` 줄을 내고 rc 0.
      「python」 은 PATH 에서 찾지 않는다 — 이 스크립트가 지금 Python 3 해석기로 돌고 있으니 이미 있다.
      `--plugin-root` 는 받되 쓰지 않는다(진입 skill 의 명령 줄이 그대로 넘긴다).

형제 모듈을 import 하지 않는다. 플러그인마다 `scripts/check_deps.py` 심볼릭 링크로 돌면
sys.path[0] 이 정본 폴더(`shared/deps/`)라서 형제가 풀리지 않는다.

rc: 0 = 모두 있다 · 2 = 사용법 오류 · 3 = 없는 프로그램이 있다.
"""
import argparse
import shutil
import sys

PREFIX = "[devbrew-deps]"
FIXES = {
    "git": "git 을 설치한다(https://git-scm.com/downloads)",
    "gh": "gh 를 설치한다(https://cli.github.com)",
}


def _needs(value):
    names = [part.strip() for part in value.split(",")]
    if any(not part for part in names):
        raise argparse.ArgumentTypeError("쉼표로 나눈 이름 목록이 아니다: {0!r}".format(value))
    return names


def missing(names):
    """PATH 에 없는 이름들(차례대로). python 은 건너뛴다."""
    return [name for name in names if name != "python" and shutil.which(name) is None]


def main(argv=None):
    try:
        getattr(sys.stdout, "reconfigure")(encoding="utf-8", errors="backslashreplace")
    except (AttributeError, ValueError):
        pass
    parser = argparse.ArgumentParser(prog="check_deps.py")
    commands = parser.add_subparsers(dest="command")
    entry_cmd = commands.add_parser("entry")
    entry_cmd.add_argument("--plugin-root", required=True)
    entry_cmd.add_argument("--need", required=True, type=_needs)
    args = parser.parse_args(argv)
    if args.command != "entry":
        parser.print_usage(sys.stderr)
        return 2
    absent = missing(args.need)
    for name in absent:
        print("{0} 멈춤 — {1} 없음 · {2}".format(PREFIX, name, FIXES.get(name, "{0} 을 설치한다".format(name))))
    if absent:
        return 3
    print("{0} ok — {1}".format(PREFIX, " · ".join(args.need)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
