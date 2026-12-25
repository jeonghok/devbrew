#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ledger_lock.py — 기계 상태를 읽어 고쳐 쓰는 사이를 한 번에 한 프로세스만 지나게 하는 잠금.

잠금은 기계 상태 폴더 자신의 fd 에 건 `flock` 이다. 잠금 파일이 없고, 쥔 프로세스가 죽으면 커널이 푼다.
fd 는 자식 프로세스에 넘어가지 않는다(파이썬의 기본).
"""
from __future__ import annotations

import contextlib
import fcntl
import os
import sys
import time
from typing import Optional

WAIT_SECONDS = 5.0    # 남이 쥐고 있을 때 기다리는 한도
RETRY_SECONDS = 0.02  # 다시 해 보는 사이


class Busy(Exception):
    """한도 안에 잠금을 얻지 못했다 — 남이 쥐고 있다."""


def _take(directory) -> Optional[int]:
    """잠금을 쥔 fd. 잠금을 걸 수 없는 자리면(폴더를 열 수 없음 · `flock` 이 안 되는 파일 시스템) 표준 오류 한 줄을
    내고 None — 잠금 없이 가게 한다."""
    fd = None
    try:
        fd = os.open(str(directory), os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        until = time.monotonic() + WAIT_SECONDS
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return fd
            except BlockingIOError:
                if time.monotonic() >= until:
                    raise Busy()
                time.sleep(RETRY_SECONDS)
    except OSError as exc:
        print("[spec-distill] 장부 잠금을 걸지 못해 잠금 없이 간다 — %s: %s" % (type(exc).__name__, directory),
              file=sys.stderr)
    except BaseException:
        if fd is not None:   # 폴더를 열다가 끊겼으면 닫을 것이 없다
            os.close(fd)
        raise
    if fd is not None:
        os.close(fd)
    return None


@contextlib.contextmanager
def held(directory):
    """directory 의 잠금을 쥔 동안을 연다 — 한도를 넘기면 Busy."""
    fd = _take(directory)
    try:
        yield
    finally:
        if fd is not None:
            os.close(fd)   # 닫으면 풀린다
