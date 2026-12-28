#!/usr/bin/env python3
"""디렉토리 하나의 unittest 를 찾아 돌린다 — 실패마다 unittest 의 `FAIL:` · `ERROR:` 줄, 하나라도 있으면 rc 1.
돈 테스트도 건너뛴 테스트도 없으면 표준 오류에 알리고 rc 1.
건너뛴 테스트마다 `  SKIP: <테스트 이름> — <까닭>` 줄을 낸다. 파일을 통째로 건너뛰어 이름이 없으면 `  SKIP: <까닭>` 이다.

사용: python3 tools/suite/run_unittest_dir.py <디렉토리> [파일]   (파일은 디렉토리 기준 경로 — 주면 그 파일만, 없으면 test_*.py 를 모두 돈다. unittest 가 그 파일을 고르지 않으면 2)
스크립트 파일 호출이라 sys.path 맨 앞은 이 폴더이고, 사용자 site-packages 는 그대로 남는다.
SUITE_ONLY_FAILED_FILE(run-all.sh 의 실패 목록)은 읽지 않고 테스트에게 물려주지 않는다.
"""
import os
import sys
import unittest


class OneFileLoader(unittest.TestLoader):
    """discover 가 파일 하나만 고르게 한다 — 하위 폴더에 이름이 같은 파일이 있어도 섞이지 않고, 모듈 이름은 폴더째 돌 때와 같다."""

    def __init__(self, path):
        super().__init__()
        self.path = os.path.abspath(path)
        self.found = False

    def _match_path(self, path, full_path, pattern):   # unittest 가 고르는 법을 바꾸라고 둔 자리
        hit = os.path.abspath(full_path) == self.path
        self.found = self.found or hit
        return hit


def print_skips(result):
    """건너뛴 테스트마다 한 줄 — 이름과 까닭의 줄바꿈 · 공백 묶음은 공백 하나로 합친다."""
    for test, reason in result.skipped:
        named = type(test).__name__ != "ModuleSkipped"   # 불러오다 건너뛴 파일에 unittest 가 넣는 자리 채움이다
        text = "%s — %s" % (test.id(), reason or "까닭 없음") if named else reason or "까닭 없음"
        print("  SKIP: " + " ".join(text.split()))


def exit_code(result, path):
    """실패가 없어도 돈 테스트와 건너뛴 테스트가 하나도 없으면 1 이다. setUpClass 에서 건너뛴 클래스는 testsRun 에 들지 않는다."""
    if not result.wasSuccessful():
        return 1
    if not result.testsRun and not result.skipped:
        print("run_unittest_dir: 돌린 테스트가 없다: %s" % path, file=sys.stderr)
        return 1
    return 0


def main(argv):
    os.environ.pop("SUITE_ONLY_FAILED_FILE", None)
    if len(argv) < 2:
        print("사용: run_unittest_dir.py <디렉토리> [파일]", file=sys.stderr)
        return 2
    loader = OneFileLoader(os.path.join(argv[1], argv[2])) if len(argv) > 2 else unittest.defaultTestLoader
    suite = loader.discover(argv[1], pattern="test_*.py")
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    print_skips(result)
    if len(argv) > 2 and not loader.found and result.wasSuccessful():   # 패키지를 불러오다 난 오류는 위에서 실패로 나왔다
        print("unittest 가 %s 에서 %s 를 고르지 않아 돌지 않았다 — 없는 파일이거나, 하위 폴더에 __init__.py 가 없거나, "
              "그 패키지가 통째로 건너뛰어졌거나, 모듈로 불러올 수 없는 이름이다" % (argv[1], argv[2]))
        return 2
    return exit_code(result, os.path.join(*argv[1:3]))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
