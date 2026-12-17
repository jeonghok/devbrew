#!/usr/bin/env python3
"""리뷰 diff 의 묶음 계획 — 크기 숫자 셋의 유일한 자리다(AC15).

git 을 부르지 않는다. 조각 가르기와 경로 풀기는 `qg_nonce.py` 의 것을 쓴다. 설계 §5.

  review_batches.py plan --diff <리뷰 diff> --plan <out> --marks <out.z> --out-diff <out>

    stdout 세 줄 `large_files: <수>` · `too_large: <수>` · `batches: <수>`.
    --plan 에는 경로마다 한 줄 `<묶음 번호>\\t<바이트>\\t<경로>`(묶음 번호 차례, 묶음 안은 경로 차례).
      경로가 줄바꿈을 품었거나 `"` 로 시작하면 git 머리 줄과 같은 C 따옴표 꼴로 적는다.
      바이트는 묶음에 싣는 크기다 — 너무 큰 파일은 줄인 크기.
    --marks 에는 `large\\0<경로>\\0<바이트>\\0` · `too-large\\0<경로>\\0<바이트>\\0`(줄이기 전 크기, 경로 차례).
    --out-diff 는 너무 큰 파일이 있을 때만 쓴다 — 그 조각을 머리 줄과 알림 한 줄로 줄인 리뷰 diff.

  review_batches.py paths <계획> <묶음 번호>

    그 묶음의 경로 칸을 한 줄에 하나(따옴표 꼴이면 그대로). 그 번호의 줄이 없거나 꼴이 틀린 줄이 있으면 rc 4.

  rc 0 · 사용 오류 2 · 입력을 못 읽거나 꼴이 틀림 · 쓰기 실패 4.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import nofollow_write  # noqa: E402
import qg_nonce  # noqa: E402

# 설계 §5 의 첫 값. 다른 스크립트 · 절차 글에 다시 적지 않는다(AC15).
BATCH_LIMIT_BYTES = 256 * 1024     # 한 묶음에 싣는 조각의 합
LARGE_BYTES = 64 * 1024            # 이 크기 이상인 조각은 혼자 한 묶음
TOO_LARGE_BYTES = 1024 * 1024      # 이 크기 이상인 조각은 본문을 싣지 않는다


class Fail(Exception):
    """rc 4 — 사유를 싣는다."""


def _write(path: str, data: bytes) -> None:
    try:
        nofollow_write.replace_bytes(path, data)
    except OSError as e:
        raise Fail("쓰지 못했다: %s — %s" % (path, e))


def batches(sizes: Dict[bytes, int]) -> List[List[bytes]]:
    """경로 → 크기에서 묶음 목록(설계 §5 의 차례). 큰 파일 묶음은 채운 묶음 뒤에 온다."""
    filled = []  # type: List[List[bytes]]
    large = []  # type: List[List[bytes]]
    total = 0
    for path in sorted(sizes):
        size = sizes[path]
        if size >= LARGE_BYTES:
            large.append([path])
        elif filled and total + size <= BATCH_LIMIT_BYTES:
            filled[-1].append(path)
            total += size
        else:
            filled.append([path])
            total = size
    return filled + large


_C_ESC = {7: b"\\a", 8: b"\\b", 9: b"\\t", 10: b"\\n", 11: b"\\v", 12: b"\\f", 13: b"\\r",
          34: b'\\"', 92: b"\\\\"}


def plan_field(path: bytes) -> bytes:
    """계획의 경로 칸. 줄바꿈이 들었거나 `"` 로 시작하면 git 머리 줄과 같은 C 따옴표 꼴로 적는다
    (`qg_nonce._unquote` 가 원래 바이트로 푼다). 그 밖에는 날것."""
    if b"\n" not in path and not path.startswith(b'"'):
        return path
    out = [b'"']
    for byte in path:
        if byte in _C_ESC:
            out.append(_C_ESC[byte])
        elif byte < 0x20 or byte >= 0x7F:
            out.append(b"\\%03o" % byte)
        else:
            out.append(bytes([byte]))
    out.append(b'"')
    return b"".join(out)


def stub(chunk: List[bytes]) -> bytes:
    """너무 큰 조각을 첫 `@@` 줄 앞의 머리 줄들(없으면 첫 줄)과 알림 한 줄로 줄인다."""
    head = []  # type: List[bytes]
    for line in chunk:
        if line.startswith(b"@@"):
            break
        head.append(line)
    if len(head) == len(chunk):
        head = chunk[:1]
    body = b"".join(head)
    if not body.endswith(b"\n"):
        body += b"\n"
    note = "qg: 본문을 싣지 않았다 — 조각 %d 바이트\n" % len(b"".join(chunk))
    return body + note.encode("utf-8")


def _plan(o) -> int:
    try:
        diff = Path(o.diff).read_bytes()
    except OSError as e:
        raise Fail("리뷰 diff 를 읽지 못했다: %s" % e)
    found = []  # type: List[Tuple[bytes, List[bytes]]]
    raw = {}  # type: Dict[bytes, int]
    for c in qg_nonce.chunks(diff):
        # 같은 경로의 조각이 둘이면(종류 바뀜 등) 한 단위로 센다 — 경로는 한 묶음에만 든다.
        path = qg_nonce.chunk_path(c).encode("utf-8", "surrogateescape")
        if not path:
            raise Fail("조각의 경로가 비었다")
        found.append((path, c))
        raw[path] = raw.get(path, 0) + len(b"".join(c))
    too_large = set(p for p in raw if raw[p] >= TOO_LARGE_BYTES)
    pieces = [stub(c) if p in too_large else b"".join(c) for p, c in found]
    sizes = {}  # type: Dict[bytes, int]
    for (p, _), piece in zip(found, pieces):
        sizes[p] = sizes.get(p, 0) + len(piece)
    plan = batches(sizes)
    rows = [b"%d\t%d\t%s\n" % (n, sizes[p], plan_field(p))
            for n, group in enumerate(plan, 1) for p in group]
    marks = []  # type: List[bytes]
    large = 0
    for p in sorted(raw):
        if p in too_large:
            marks.append(b"too-large\0%s\0%d\0" % (p, raw[p]))
        elif sizes[p] >= LARGE_BYTES:
            marks.append(b"large\0%s\0%d\0" % (p, raw[p]))
            large += 1
    _write(o.plan, b"".join(rows))
    _write(o.marks, b"".join(marks))
    if too_large:
        # 첫 머리 앞의 글(조각 밖)은 그대로 둔다 — 조각은 diff 의 끝까지 잇닿아 있다.
        prefix = diff[:len(diff) - sum(len(b"".join(c)) for _, c in found)]
        _write(o.out_diff, prefix + b"".join(pieces))
    sys.stdout.write("large_files: %d\ntoo_large: %d\nbatches: %d\n"
                     % (large, len(too_large), len(plan)))
    return 0


def _batch_number(text: str) -> int:
    if not (text.isascii() and text.isdigit()):
        raise argparse.ArgumentTypeError("묶음 번호는 숫자다")
    return int(text)


def _paths(o) -> int:
    try:
        data = Path(o.plan).read_bytes()
    except OSError as e:
        raise Fail("계획을 읽지 못했다: %s" % e)
    lines = data.split(b"\n")
    if lines[-1] == b"":
        lines.pop()
    out = []  # type: List[bytes]
    for line in lines:
        fields = line.split(b"\t", 2)
        if len(fields) != 3 or not fields[0].isdigit() or not fields[1].isdigit() or not fields[2]:
            raise Fail("계획의 줄 꼴이 틀리다")
        if int(fields[0]) == o.batch:
            out.append(fields[2] + b"\n")
    if not out:
        raise Fail("계획에 묶음 %d 이 없다" % o.batch)
    sys.stdout.buffer.write(b"".join(out))
    return 0


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(prog="review_batches.py")
    sub = parser.add_subparsers(dest="cmd")
    p = sub.add_parser("plan")
    for name in ("--diff", "--plan", "--marks", "--out-diff"):
        p.add_argument(name, required=True)
    q = sub.add_parser("paths")
    q.add_argument("plan")
    q.add_argument("batch", type=_batch_number)
    o = parser.parse_args(argv)
    if o.cmd is None:
        parser.print_usage(sys.stderr)
        return 2
    try:
        return _plan(o) if o.cmd == "plan" else _paths(o)
    except Fail as e:
        sys.stderr.write("review_batches: %s\n" % e)
        return 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
