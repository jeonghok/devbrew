#!/usr/bin/env python3
"""리뷰 diff 에서 뺄 생성 파일의 판정 — 생성 파일 이름 규칙의 유일한 자리다(AC15).

git 을 부르지 않는다. `review-diff.sh` 가 git 출력을 파일로 넘기고 이 스크립트가 판정한다.
경로는 바이트 그대로 다룬다(NUL 목록). 판정 표는 설계 §1, 이름 목록은 §2 다.

  gen_files.py decide --paths <f> --all <f> --raw <f> --base-attr <f> --head-attr <f>
                      --local-attr <경로> --out-excluded <f> [--base-known yes|no]

    --paths 는 문서 경로를 뺀 바뀐 파일, --all 은 바뀐 경로 전부(둘 다 NUL 목록).
    --raw 는 뺄 근거를 읽는 커밋과 변경 쪽 사이의 `git diff --raw -z --no-renames`(기준에 있었는지 ·
    앞 · 뒤 모드), --base-attr · --head-attr 는
    `git check-attr -z --stdin linguist-generated` 출력. --local-attr 는 없어도 된다.
    --base-known no 는 근거를 읽을 커밋을 정하지 못한 실행이다 — 빼지 않고 표시만 단다(생략하면 yes).
    stdout: `<kind>\\0<경로>\\0<사유>\\0` 기록(kind 는 exclude · flag · kept · dirname),
    --paths 차례. --out-excluded 에는 뺄 경로의 NUL 목록.

  gen_files.py join --decisions <f> --numstat <f>

    decide 의 stdout 과 `git diff --numstat -z` 를 이어
    `<kind>\\0<경로>\\0<사유>\\0<더한 줄>\\0<뺀 줄>\\0` 를 낸다. exclude 가 아니면 두 칸은 `-`.

  gen_files.py slot --gen-files <f> --diff <리뷰 diff> --out <칸 사본> [--paths-file <경로 목록>]

    리뷰어 칸 사본을 쓰고 그 경로를 한 줄로 낸다(`qg_nonce.py attach` 와 같다). 몸은 리뷰 diff 전체,
    --paths-file 이 있으면 그 경로들의 조각이다. 뺀 파일(gen-files 의 exclude 줄)이 있을 때만 머리
    `qg-generated-excluded: <수>` · 줄마다 `<경로>\\t<더한 줄>\\t<뺀 줄>` · 빈 줄을 몸 앞에 싣는다.
    rc 0 · 사용 오류 2 · 읽기/쓰기 실패 · 리뷰 diff 에 없는 경로 · 빈 경로 목록 4(stderr 는 `[qg_nonce] …`).

  gen_files.py section <gen-files>

    결과 파일 `## 생성 파일` 절의 몸을 낸다 — 수 여섯 줄(파일에 있는 것을 그 차례로) 뒤에 경로 줄
    (파일의 차례). 여섯 키 밖의 줄과 꼴 밖 줄은 내지 않는다. 경로 줄은 ROW_CAP 줄까지 —
    넘으면 DROP_ORDER 차례로 그 종류의 뒤에서부터 덜고 끝에 `… 외 <던 수>개` 한 줄.
    rc 0 · 사용 오류 2 · 파일을 못 읽음 4.

  decide · join: rc 0 · 사용 오류 2 · 입력을 못 읽거나 꼴이 틀림 4(뺄 경로의 numstat 기록이 없을 때도).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import qg_nonce  # noqa: E402

# 설계 §2 의 닫힌 목록. 파일 이름(마지막 마디)에만, 대소문자를 가려 맞춘다.
NAMES = (b"package-lock.json", b"npm-shrinkwrap.json", b"pnpm-lock.yaml", b"bun.lockb",
         b"go.sum", b"Package.resolved", b".terraform.lock.hcl")
SUFFIXES = (b".lock", b".min.js", b".min.css", b".js.map", b".css.map")   # `*<접미>`


def name_hit(path: bytes) -> bool:
    base = path.rsplit(b"/", 1)[-1]
    return base in NAMES or base.endswith(SUFFIXES)


def classify(name: bool, in_base: bool, base: str, head: str, local: bool,
             mode_changed: bool = False, base_known: bool = True) -> Tuple[str, str]:
    """설계 §1 표의 위에서부터 첫 줄. base · head 는 "set" · "unset" · ""."""
    if base == "unset" or head == "unset":                       # 1
        if name:
            return ("kept", "repo-attr" if base == "unset" else "change-attr")
        return ("review", "")
    why = ""
    if base == "set" and not local:                              # 2
        why = "base-attr"
    elif in_base and name:                                       # 3
        why = "name"
    if why:
        if not base_known:                                       # 1-가
            return ("flag", "no-origin-head")
        if mode_changed:                                         # 1-나
            return ("flag", "mode-change")
        return ("exclude", why)
    if name:                                                     # 4
        return ("flag", "new-file")
    if base == "set":                                            # 5 (local 참)
        return ("flag", "local-attr")
    if head == "set":                                            # 6
        return ("flag", "change-attr")
    return ("review", "")                                        # 7


class BadInput(Exception):
    """입력을 못 읽거나 꼴이 틀림 — rc 4."""


def _read(path: str) -> bytes:
    try:
        return Path(path).read_bytes()
    except OSError as e:
        raise BadInput("입력 파일을 읽지 못했다: %s" % e)


def _split_z(data: bytes, what: str) -> List[bytes]:
    """NUL 로 끝나는 목록을 마디로. 빈 입력은 빈 목록."""
    if not data:
        return []
    if not data.endswith(b"\0"):
        raise BadInput("%s 가 NUL 로 끝나지 않는다" % what)
    return data[:-1].split(b"\0")


def _paths(data: bytes, what: str) -> List[bytes]:
    items = _split_z(data, what)
    if any(not p for p in items):
        raise BadInput("%s 에 빈 경로가 있다" % what)
    return items


def _raw(data: bytes) -> Tuple[set, set]:
    """`git diff --raw -z --no-renames` → (앞 모드가 000000 이 아닌 기록의 경로, 그 가운데 뒤 모드가
    000000 이 아니면서 앞 모드와 다른 경로). 새 경로와 지운 경로는 모드가 바뀐 것으로 치지 않는다."""
    items = _split_z(data, "--raw")
    if len(items) % 2:
        raise BadInput("--raw 기록이 짝이 맞지 않는다")
    in_base = set()
    mode_changed = set()
    for i in range(0, len(items), 2):
        head, path = items[i], items[i + 1]
        fields = head.split(b" ")
        if not head.startswith(b":") or len(fields) < 5 or not path:
            raise BadInput("--raw 기록의 꼴이 틀리다")
        old, new = fields[0][1:], fields[1]
        if old != b"000000":
            in_base.add(path)
            if new != b"000000" and new != old:
                mode_changed.add(path)
    return in_base, mode_changed


_ATTR_VALUES = {b"set": "set", b"true": "set", b"unset": "unset", b"false": "unset"}


def _attrs(data: bytes, what: str) -> Dict[bytes, str]:
    """`git check-attr -z --stdin linguist-generated`: 경로 → "set" · "unset" · ""."""
    items = _split_z(data, what)
    if len(items) % 3:
        raise BadInput("%s 기록 수가 셋의 배수가 아니다" % what)
    out = {}  # type: Dict[bytes, str]
    for i in range(0, len(items), 3):
        path, name, value = items[i:i + 3]
        if name != b"linguist-generated":
            raise BadInput("%s 의 속성 이름이 다르다" % what)
        v = _ATTR_VALUES.get(value, "")
        if out.get(path, v) != v:
            raise BadInput("%s 에 같은 경로의 값이 둘이다" % what)
        out[path] = v
    return out


def _local_attr(path: str) -> bool:
    """커밋되지 않는 속성 파일에 주석 · 빈 줄이 아닌 줄이 하나라도 있는가. 없으면 거짓."""
    try:
        data = Path(path).read_bytes()
    except FileNotFoundError:
        return False
    except OSError as e:
        raise BadInput("로컬 속성 파일을 읽지 못했다: %s" % e)
    # git(attr.c)과 같은 규칙: 줄은 \n 으로만 나누고 앞의 " \t\r" 만 건너뛴 뒤 '#' 를 본다.
    # bytes.strip() 은 \x0b · \x0c 도 떼어, git 에게 패턴인 줄을 주석으로 잘못 본다.
    for ln in data.split(b"\n"):
        body = ln.lstrip(b" \t\r")
        if body and not body.startswith(b"#"):
            return True
    return False


def decide(paths: List[bytes], all_paths: List[bytes], in_base: set,
           base: Dict[bytes, str], head: Dict[bytes, str],
           local: bool, mode_changed: frozenset = frozenset(),
           base_known: bool = True) -> List[Tuple[str, bytes, str]]:
    """설계 §1 의 판정. 돌려주는 기록은 `review` 를 뺀 (kind, 경로, 사유)."""
    decided = []  # type: List[Tuple[str, bytes, str]]
    for p in dict.fromkeys(paths):
        kind, why = classify(name_hit(p), p in in_base, base[p], head[p], local,
                             p in mode_changed, base_known)
        decided.append((kind, p, why))
    # 3: 다른 바뀐 경로의 폴더 이름(`x` 와 `x/…`)인 뺄 경로는 리뷰로 되돌린다.
    dirs = set()
    for q in all_paths:
        i = q.find(b"/")
        while i != -1:
            dirs.add(q[:i])
            i = q.find(b"/", i + 1)
    decided = [("dirname", p, "") if k == "exclude" and p in dirs else (k, p, w)
               for k, p, w in decided]
    # 4: 전부 뺄 것이면 하나도 빼지 않는다(생성 파일뿐인 변경도 리뷰한다).
    if decided and all(k == "exclude" for k, _, _ in decided):
        decided = [("kept", p, "only-generated") for _, p, _ in decided]
    return [d for d in decided if d[0] != "review"]


def _record(fields: List[bytes]) -> bytes:
    return b"".join(f + b"\0" for f in fields)


_DECIDE_ARGS = ("--paths", "--all", "--raw", "--base-attr", "--head-attr",
                "--local-attr", "--out-excluded")
_DECIDE_OPTIONAL = ("--base-known",)
_JOIN_ARGS = ("--decisions", "--numstat")
_SLOT_ARGS = ("--gen-files", "--diff", "--out")
_SLOT_OPTIONAL = ("--paths-file",)


def _usage(msg: str) -> int:
    sys.stderr.write(
        "gen_files: %s\nusage: gen_files.py decide --paths <f> --all <f> --raw <f> "
        "--base-attr <f> --head-attr <f> --local-attr <f> --out-excluded <f> [--base-known yes|no]\n"
        "       gen_files.py join --decisions <f> --numstat <f>\n"
        "       gen_files.py slot --gen-files <f> --diff <f> --out <f> [--paths-file <f>]\n"
        "       gen_files.py section <gen-files>\n" % msg)
    return 2


def _parse_opts(rest: List[str], names: Tuple[str, ...],
                optional: Tuple[str, ...] = ()) -> Optional[Dict[str, Optional[str]]]:
    opts = dict.fromkeys(names + optional)  # type: Dict[str, Optional[str]]
    i = 0
    while i < len(rest):
        k = rest[i]
        if k not in opts or i + 1 >= len(rest) or opts[k] is not None:
            return None
        opts[k] = rest[i + 1]
        i += 2
    if any(not opts[k] for k in names) or any(opts[k] == "" for k in optional):
        return None
    return opts


def _run_decide(o: Dict[str, Optional[str]]) -> int:
    paths = _paths(_read(o["--paths"]), "--paths")
    all_paths = _paths(_read(o["--all"]), "--all")
    in_base, mode_changed = _raw(_read(o["--raw"]))
    base = _attrs(_read(o["--base-attr"]), "--base-attr")
    head = _attrs(_read(o["--head-attr"]), "--head-attr")
    for what, attrs in (("--base-attr", base), ("--head-attr", head)):
        if any(p not in attrs for p in paths):
            raise BadInput("%s 에 --paths 의 경로가 빠져 있다" % what)
    local = _local_attr(o["--local-attr"])
    records = decide(paths, all_paths, in_base, base, head, local,
                     frozenset(mode_changed), o["--base-known"] != "no")
    excluded = [p for kind, p, _ in records if kind == "exclude"]
    try:
        Path(o["--out-excluded"]).write_bytes(_record(excluded))
    except OSError as e:
        raise BadInput("--out-excluded 를 쓰지 못했다: %s" % e)
    sys.stdout.buffer.write(b"".join(_record([k.encode(), p, w.encode()]) for k, p, w in records))
    return 0


_KINDS = (b"exclude", b"flag", b"kept", b"dirname")


def _count(v: bytes) -> bool:
    return v == b"-" or v.isdigit()


def _add(a: bytes, b: bytes) -> bytes:
    if a == b"-" or b == b"-":
        return b"-"
    return str(int(a) + int(b)).encode()


def _numstat(data: bytes) -> Dict[bytes, Tuple[bytes, bytes]]:
    """`<더한 줄>\\t<뺀 줄>\\t<경로>\\0` 기록 → 경로: (더한 줄, 뺀 줄)."""
    out = {}  # type: Dict[bytes, Tuple[bytes, bytes]]
    for rec in _split_z(data, "--numstat"):
        parts = rec.split(b"\t", 2)
        if len(parts) != 3 or not parts[2] or not (_count(parts[0]) and _count(parts[1])):
            raise BadInput("--numstat 기록의 꼴이 틀리다")
        prev = out.get(parts[2])
        if prev is None:
            out[parts[2]] = (parts[0], parts[1])
        else:   # 같은 경로가 둘이면 칸마다 더한다 — 한쪽이 `-` 면 `-`.
            out[parts[2]] = (_add(prev[0], parts[0]), _add(prev[1], parts[1]))
    return out


def _run_join(o: Dict[str, str]) -> int:
    items = _split_z(_read(o["--decisions"]), "--decisions")
    if len(items) % 3:
        raise BadInput("--decisions 기록 수가 셋의 배수가 아니다")
    num = _numstat(_read(o["--numstat"]))
    out = []
    for i in range(0, len(items), 3):
        kind, path, why = items[i:i + 3]
        if kind not in _KINDS or not path:
            raise BadInput("--decisions 기록의 꼴이 틀리다")
        if kind == b"exclude" and path not in num:
            raise BadInput("뺄 경로의 --numstat 기록이 없다")
        added, deleted = num[path] if kind == b"exclude" else (b"-", b"-")
        out.append(_record([kind, path, why, added, deleted]))
    sys.stdout.buffer.write(b"".join(out))
    return 0


def excluded_rows(path: str) -> List[Tuple[str, str, str]]:
    """gen-files 의 `exclude` 줄마다 (이스케이프된 경로, 더한 줄, 뺀 줄). 파일이 없거나 비었으면 빈 목록.
    읽지 못하거나 exclude 줄의 칸 수가 틀리면 qg_nonce.IoFail."""
    try:
        data = Path(path).read_bytes()
    except FileNotFoundError:
        return []
    except OSError:
        raise qg_nonce.IoFail("읽지 못했다", path)
    rows = []  # type: List[Tuple[str, str, str]]
    for line in data.decode("utf-8", "surrogateescape").split("\n"):
        fields = line.split("\t")
        if fields[0] != "exclude":
            continue
        if len(fields) != 5 or not fields[1]:
            raise qg_nonce.IoFail("exclude 줄의 꼴이 틀리다", path)
        rows.append((fields[1], fields[3], fields[4]))
    return rows


def _slot_head(rows: List[Tuple[str, str, str]]) -> bytes:
    if not rows:
        return b""
    text = "qg-generated-excluded: %d\n" % len(rows) + "".join("%s\t%s\t%s\n" % r for r in rows) + "\n"
    return text.encode("utf-8", "surrogateescape")


def _slot_paths(path: str) -> List[str]:
    """경로 목록 — 한 줄에 하나, 빈 줄은 건너뛴다. `"` 로 시작하는 줄은 묶음 계획의 C 따옴표 꼴이라 푼다."""
    out = []  # type: List[str]
    for line in qg_nonce._read_bytes(path).decode("utf-8", "surrogateescape").split("\n"):
        if not line:
            continue
        if line.startswith('"'):
            plain = qg_nonce.unquote(line)
            if plain is None:
                raise qg_nonce.IoFail("따옴표 꼴이 틀린 경로 줄이 있다", path)
            line = plain
        out.append(line)
    if not out:
        raise qg_nonce.IoFail("경로 목록이 비었다", path)
    return out


def slot(gen_files: str, diff_path: str, out: str, paths_file: Optional[str] = None) -> str:
    """칸 사본을 쓰고 끝 값을 돌려준다. 실패는 qg_nonce.IoFail · qg_nonce.NotInDiff."""
    head = _slot_head(excluded_rows(gen_files))
    body = qg_nonce._read_bytes(diff_path)
    if paths_file is not None:
        body = qg_nonce.select_chunks(body, _slot_paths(paths_file))
    return qg_nonce.attach_body(head + body, out)


def _run_slot(o: Dict[str, Optional[str]]) -> int:
    try:
        slot(o["--gen-files"], o["--diff"], o["--out"], o["--paths-file"])
    except qg_nonce.NotInDiff as e:
        sys.stderr.write("[qg_nonce] 리뷰 diff 에 없는 경로 — %s\n" % e.path)
        return 4
    except qg_nonce.IoFail as e:
        sys.stderr.write("[qg_nonce] %s — %s\n" % (e.reason, e.path))
        return 4
    qg_nonce._say_path(o["--out"])
    return 0


COUNT_KEYS = (b"generated_excluded", b"generated_flagged", b"generated_kept",
              b"large_files", b"too_large", b"batches")
ROW_FIELDS = {b"exclude": 5, b"flag": 3, b"kept": 3, b"large": 3, b"too-large": 3}
ROW_CAP = 200
DROP_ORDER = (b"exclude", b"flag", b"kept", b"large", b"too-large")   # 넘친 경로 줄을 덜 차례


def section(data: bytes) -> bytes:
    """gen-files 바이트 → `## 생성 파일` 절의 몸."""
    counts = []  # type: List[bytes]
    rows = []  # type: List[bytes]
    for line in data.split(b"\n"):
        key, sep, value = line.partition(b": ")
        if sep and key in COUNT_KEYS and value:
            counts.append(line)
            continue
        fields = line.split(b"\t")
        if ROW_FIELDS.get(fields[0]) == len(fields) and fields[1]:
            rows.append(line)
    over = len(rows) - ROW_CAP
    closing = []  # type: List[bytes]
    if over > 0:
        dropped = set()  # type: set
        for kind in DROP_ORDER:
            for i in reversed(range(len(rows))):
                if len(dropped) == over:
                    break
                if rows[i].split(b"\t", 1)[0] == kind:
                    dropped.add(i)
        rows = [r for i, r in enumerate(rows) if i not in dropped]
        closing = [("… 외 %d개" % over).encode("utf-8")]
    return b"".join(x + b"\n" for x in counts + rows + closing)


def _run_section(rest: List[str]) -> int:
    if len(rest) != 1 or not rest[0]:
        return _usage("section 은 gen-files 경로 하나를 받는다")
    try:
        data = Path(rest[0]).read_bytes()
    except OSError as e:
        sys.stderr.write("gen_files: gen-files 를 읽지 못했다: %s\n" % e)
        return 4
    sys.stdout.buffer.write(section(data))
    return 0


def main(argv: List[str]) -> int:
    if not argv or argv[0] not in ("decide", "join", "slot", "section"):
        return _usage("첫 인자는 decide · join · slot · section 가운데 하나여야 한다")
    if argv[0] == "section":
        return _run_section(argv[1:])
    if argv[0] == "slot":
        so = _parse_opts(argv[1:], _SLOT_ARGS, _SLOT_OPTIONAL)
        return _usage("알 수 없는 인자 · 값 없음 · 빠진 인자") if so is None else _run_slot(so)
    if argv[0] == "decide":
        o = _parse_opts(argv[1:], _DECIDE_ARGS, _DECIDE_OPTIONAL)
        if o is not None and o["--base-known"] not in (None, "yes", "no"):
            return _usage("--base-known 은 yes 나 no 다")
    else:
        o = _parse_opts(argv[1:], _JOIN_ARGS)
    if o is None:
        return _usage("알 수 없는 인자 · 값 없음 · 빠진 인자")
    try:
        return _run_decide(o) if argv[0] == "decide" else _run_join(o)
    except BadInput as e:
        sys.stderr.write("gen_files: %s\n" % e)
        return 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
