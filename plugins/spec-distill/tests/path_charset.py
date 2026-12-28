"""로캘 loc 의 하위 파이썬이 경로를 UTF-8 로 다루지 않으면 그 테스트를 건너뛴다.

맥의 파이썬은 로캘과 상관없이 경로를 UTF-8 로 다루고, 리눅스의 파이썬은 그 로캘의 글자표로 다룬다. 한글 경로를 UTF-8 아닌
로캘에서 재는 테스트는 앞의 것에서만 뜻이 있다."""
import functools
import os
import subprocess
import sys


@functools.lru_cache(maxsize=None)
def _charset(loc):
    env = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
    return subprocess.run([sys.executable, "-c", "import sys; print(sys.getfilesystemencoding())"], capture_output=True, timeout=60,
                          check=True, env=dict(env, LC_ALL=loc, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0")).stdout.decode("ascii").strip()


def need_utf8_paths(test, loc):
    if _charset(loc) != "utf-8":
        test.skipTest("이 파이썬은 이 로캘에서 경로를 UTF-8 로 다루지 않는다")
