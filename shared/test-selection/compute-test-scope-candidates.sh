#!/usr/bin/env bash
# compute-test-scope-candidates.sh — 차등 테스트 후보의 바닥(R17). 오케스트레이터는 여기에 더하기만 한다.
#
#   compute-test-scope-candidates.sh                          변경 = 기준선(merge_base) 대비 작업트리 + 무시되지 않는 untracked
#   compute-test-scope-candidates.sh --topic <boundary> <tree>  변경 = <boundary>..<tree> (토픽 스코프)
#   compute-test-scope-candidates.sh --emit-guards            `# guards:` 선언이 변경에 걸린 테스트만
#   compute-test-scope-candidates.sh --total [--tree <tree>]  테스트 파일 수 (계획 줄의 분모)
#
# 끝 쪽 = 토픽 트리, 또는 작업 트리(디스크에 있는 파일 — 스테이지 안 한 삭제 · 부분 체크아웃으로 빠진 파일은 없다).
# 끝 쪽에 없는 파일은 어느 갈래로도 후보가 아니다. 작업 트리에서 위 폴더(링크면 그 대상)에 들어가지 못해 있는지
# 확인하지 못한 후보, 읽지 못한 tests/ 아래 .sh(`# guards:` 를 확인하지 못했다)는 exit 4 다. 대상 없는 .sh 링크에는
# 읽을 선언이 없다(토픽 모드도 링크 글만 읽는다). 토픽 모드에서 락의 내용을 git 에서 읽지 못해도 exit 4 다.
# 이름은 git 에서 NUL 로 끊어 받아 글자 그대로 다룬다 — 큰따옴표 · 역슬래시 · 제어 글자 · 비ASCII 가 든 이름도 같다.
# 후보는 한 줄에 하나로 내고 다음 단계(배정 파일)는 탭으로 칸을 나눈다 — 끝 쪽에 남은 후보의 이름에 줄바꿈이나
# 탭이 들어 있으면 실을 수 없어 exit 4 다. 후보가 아닌 이름은 막지 않는다.
# 후보 = 끝 쪽에 있는 바뀐 테스트 파일 ∪ 바뀐 소스와 이름이 맞는 테스트(test_<b>.py · <b>_test.py · <b>.test|spec.[jt]sx?)
#        ∪ 머리 30줄의 `# guards: <글롭>...` 이 바뀐 파일에 걸리는 tests/ 아래 .sh
#        ∪ 바뀐 지원 파일(tests · test 폴더 아래 이름이 테스트 꼴이 아닌 파일)의 길 위 폴더에 바로 든 테스트 꼴 파일.
# 테스트 꼴 이름: 마지막 성분이 `test_` 로 시작하거나 `_test.<확장자>` · `.test.<확장자>` · `.spec.<확장자>` 로 끝난다.
# 출력: 리포 상대 경로 한 줄에 하나, 바이트 순 정렬 · 중복 제거. 빈 출력은 「후보가 없다」이다.
# Exit: 0 = 성공 · 1 = git 리포 아님 · 4 = 범위나 분모를 확정하지 못했다(빈 결과가 아니다 — R17).
#
# 계산은 아래 Python 이 한다 — 파일 이름을 bash 의 글줄로 다루면 NUL 을 담지 못해 다른 글자로 바꿔 담아야 하고,
# 셸 검사로는 「없다」와 「들어가지 못한다」를 가를 수 없다(이슈 #460).
set -u

git rev-parse --git-dir >/dev/null 2>&1 || { echo "compute-test-scope-candidates: not a git repository" >&2; exit 1; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# 하위 디렉토리에서 불려도 같은 답이 나오게 한다 — git diff 는 루트 상대, ls-files 는 cwd 상대다.
top=$(git rev-parse --show-toplevel 2>/dev/null) && [ -n "$top" ] && cd -- "$top" \
  || { echo "compute-test-scope-candidates: 작업트리 루트를 알 수 없다" >&2; exit 4; }
# -I: 지금 폴더(검사 대상 레포)를 모듈 검색 경로에 넣지 않는다 — 레포에 둔 re.py 같은 파일이 불리지 않는다.
exec python3 -I - "$SCRIPT_DIR" "$@" <<'QG_CANDIDATES_PY'
import errno
import fnmatch
import os
import re
import stat
import subprocess
import sys

ME = "compute-test-scope-candidates"
TESTRE = re.compile(
    r"(test|spec)\.[jt]sx?\Z|_test\.py\Z|(^|/)test_[^/]*\.py\Z|\.test\.|\.spec\.|(^|/)tests?/"
)
IS_TEST = re.compile(r"\Atest_|_test\.[A-Za-z0-9]+\Z|\.(test|spec)\.[A-Za-z0-9]+\Z")
GUARDS = re.compile(r"^\s*#\s*guards:\s*(.*)$")
LOCK_DIR = re.compile(r"(^|/)tests?/")
JS_EXT = re.compile(r"\.(ts|tsx|js|jsx)\Z")
GIT = ["git", "-c", "core.quotePath=false"]


class Unsure(Exception):
    """범위를 확정하지 못했다 — exit 4 (R17)."""


def die4(msg):
    raise Unsure(msg)


def show(name):
    return name.replace("\n", "\\n").replace("\t", "\\t")


def unreadable_lock(name):
    die4("`# guards:` 를 확인하지 못한 tests/ 아래 .sh 가 있다 — 읽지 못한다: " + show(name))


def git_out(args, what):
    try:
        res = subprocess.run(GIT + args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    except OSError as e:
        die4(what + " — git 을 실행하지 못했다(" + str(e) + ")")
    if res.returncode != 0:
        die4(what)
    return res.stdout


def git_ok(args):
    try:
        res = subprocess.run(GIT + args, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        return False
    return res.returncode == 0


def names_z(args, what):
    out = git_out(args + ["-z"], what)
    return [os.fsdecode(n) for n in out.split(b"\0") if n]


def ls_tree(tree, what):
    """트리의 항목 — {이름: (종류, 객체 id)}."""
    out = git_out(["ls-tree", "-r", "-z", "--full-tree", tree], what)
    entries = {}
    for rec in out.split(b"\0"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        parts = meta.split(b" ")
        if len(parts) != 3 or not path:
            die4(what + " — ls-tree 출력을 읽지 못했다")
        entries[os.fsdecode(path)] = (parts[1].decode("ascii"), parts[2].decode("ascii"))
    return entries


def is_test_name(name):
    return TESTRE.search(name) is not None


def base_of(name):
    return name.rsplit("/", 1)[-1]


# on_disk — 작업 트리에 있는가. 「있다」는 파일이나 링크뿐이다(깨진 링크도 링크 자체가 있다).
PRESENT, ABSENT, UNSURE = 0, 1, 2


def on_disk(name):
    try:
        st = os.lstat(name)
    except (FileNotFoundError, NotADirectoryError):
        return ABSENT          # 없다 · 위 폴더 자리에 파일이 있다 · 링크된 위 폴더의 대상이 없다
    except OSError as e:
        if e.errno == errno.ELOOP:
            return ABSENT      # 위 폴더가 돌고 도는 링크다 — 그 아래 파일은 있을 수 없다
        return UNSURE          # 위 폴더(링크면 그 대상)에 들어가지 못한다
    if stat.S_ISREG(st.st_mode) or stat.S_ISLNK(st.st_mode):
        return PRESENT
    return ABSENT              # 같은 이름의 폴더 등 — 그 테스트 파일은 없다


def read_head_worktree(name):
    """머리 30줄. None = 읽을 내용이 없다(지운 락 · 대상 없는 링크 · 폴더)."""
    try:
        with open(name, "rb") as f:
            lines = []
            for _ in range(30):
                line = f.readline()
                if not line:
                    break
                lines.append(line.rstrip(b"\n"))
            return lines
    except IsADirectoryError:
        return None
    except (FileNotFoundError, NotADirectoryError):
        if on_disk(name) == UNSURE:
            unreadable_lock(name)
        return None            # 지운 락이거나 대상 없는 링크 — 읽을 선언이 없다
    except OSError as e:
        if e.errno == errno.ELOOP:
            return None        # 링크가 돌고 돈다 — 읽을 내용이 없다
        unreadable_lock(name)


def read_heads_tree(locks):
    """locks: [(이름, 종류, 객체 id)] → {이름: 머리 30줄 | None}. 내용을 읽지 못하면 exit 4."""
    heads = {n: None for n, kind, _ in locks if kind != "blob"}   # 하위 모듈 등 — 읽을 글이 없다
    blobs = [(n, oid) for n, kind, oid in locks if kind == "blob"]
    if not blobs:
        return heads
    req = b"".join(oid.encode("ascii") + b"\n" for _, oid in blobs)
    try:
        res = subprocess.run(GIT + ["cat-file", "--batch"], input=req, stdout=subprocess.PIPE)
    except OSError as e:
        die4("`# guards:` 락을 읽을 git 을 실행하지 못했다(" + str(e) + ")")
    if res.returncode != 0:
        die4("`# guards:` 락의 내용을 git 에서 읽지 못했다")
    out, pos = res.stdout, 0
    for n, oid in blobs:
        nl = out.find(b"\n", pos)
        header = out[pos:nl].split(b" ") if nl >= 0 else []
        if len(header) != 3 or header[0] != oid.encode("ascii") or header[1] != b"blob":
            unreadable_lock(n)
        size = int(header[2])
        body = out[nl + 1:nl + 1 + size]
        if len(body) != size:
            unreadable_lock(n)
        heads[n] = body.split(b"\n")[:30]
        pos = nl + 1 + size + 1
    return heads


def declared_globs(lines):
    for raw in lines:
        m = GUARDS.match(raw.decode("utf-8", "surrogateescape"))
        if m:
            return m.group(1).split()   # 첫 선언 줄만 — 비어 있으면 선언이 없다
    return []


def total(argv):
    if not argv:
        names = set(names_z(["ls-files"], "ls-files 실패 — 분모를 셀 수 없다"))
        # 분자(후보)가 untracked 를 포함하므로 분모도 포함한다 — 후보 ⊂ 분모.
        names |= set(names_z(["ls-files", "--others", "--exclude-standard"],
                             "ls-files --others 실패 — 분모를 셀 수 없다"))
    elif len(argv) == 2 and argv[0] == "--tree" and argv[1]:
        if not git_ok(["rev-parse", "--verify", "--quiet", argv[1] + "^{tree}"]):
            die4("--tree 값을 트리로 풀 수 없다('" + argv[1] + "')")
        names = set(ls_tree(argv[1], "ls-tree 실패 (--tree " + argv[1] + ") — 분모를 셀 수 없다"))
    else:
        die4("인자 모양이 '--total' 또는 '--total --tree <tree>' 가 아니다(받은 것: --total "
             + " ".join(argv) + ")")
    return sum(1 for n in names if is_test_name(n))


def baseline(script_dir):
    try:
        res = subprocess.run([os.path.join(script_dir, "resolve-baseline.sh")],
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL)
    except OSError:
        die4("resolve-baseline.sh 를 실행하지 못했다")
    if res.returncode != 0:
        die4("resolve-baseline.sh 를 실행하지 못했다")
    kv = {}
    for line in res.stdout.decode("utf-8", "replace").splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0].endswith(":"):
            kv.setdefault(parts[0][:-1], parts[1])
    degraded, mb, why = kv.get("degraded", ""), kv.get("merge_base", ""), kv.get("degraded_reason", "")
    if why == "no-default-branch":
        sys.stderr.write(ME + ": 기본 브랜치를 찾지 못했다 — origin/HEAD 가 없거나 가리키는 브랜치가 없다."
                         " git remote set-head origin --auto 로 고친다\n")
    if degraded != "no" or not mb or mb == "-":
        die4("기준선 미확정(degraded='" + (degraded or "?") + "' 사유='" + (why or "?")
             + "' merge_base='" + (mb or "?") + "') — 범위를 확정하지 못했다")
    return mb


def support_dirs(changed):
    """지원 파일 — 경로에 tests · test 폴더가 있고 이름이 테스트 꼴이 아닌 바뀐 파일. 그 파일이 든 폴더부터 가장
    가까운 tests · test 폴더까지(둘 다 포함) 길 위 폴더. 경로 성분(레포 루트부터 그 폴더까지)에 spike · fixtures 와
    같은 것이 있는 폴더는 넓히지 않는다(성분 전체가 맞을 때만 — spikes · my-fixtures 는 넓힌다).
    맡는 러너가 있는지는 배정(run-test-selection.sh assign)이 가른다."""
    dirs = set()
    for name in changed:
        p = name.split("/")
        n = len(p)
        if n < 2 or IS_TEST.search(p[-1]):
            continue
        k = next((i for i in range(n - 2, -1, -1) if p[i] in ("tests", "test")), None)
        if k is None:
            continue
        m = next((i for i in range(n - 1) if p[i] in ("spike", "fixtures")), n - 1)
        for j in range(n - 2, k - 1, -1):
            if j < m:
                dirs.add("/".join(p[:j + 1]))
    return dirs


def candidates(script_dir, argv):
    mode, emit_guards = "worktree", False
    if not argv:
        pass
    elif argv[0] == "--emit-guards":
        if len(argv) != 1:
            die4("--emit-guards 는 인자를 받지 않는다")
        emit_guards = True
    elif argv[0] == "--topic":
        if len(argv) != 3:
            die4("usage: --topic <boundary> <tree>")
        mode, boundary, tree = "topic", argv[1], argv[2]
        if not git_ok(["rev-parse", "--verify", "--quiet", boundary + "^{commit}"]):
            die4("경계를 커밋으로 풀 수 없다('" + boundary + "')")
        if not git_ok(["rev-parse", "--verify", "--quiet", tree + "^{tree}"]):
            die4("트리로 풀 수 없다('" + tree + "')")
    else:
        die4("알 수 없는 인자: " + argv[0])

    if mode == "worktree":
        mb = baseline(script_dir)
        changed = set(names_z(["diff", "--name-only", mb], "git diff 실패 (" + mb + "..작업트리)"))
        untracked = set(names_z(["ls-files", "--others", "--exclude-standard"], "ls-files --others 실패"))
        # ls-files 는 디스크에 없는 파일(스테이지 안 한 삭제 · skip-worktree)도 싣는다 — 끝 쪽에 있는지는 마지막에
        # 후보마다 디스크에서 본다(on_disk).
        tracked = set(names_z(["ls-files"], "ls-files 실패"))
        changed |= untracked
        universe = tracked | untracked
        entries = {}
    else:
        changed = set(names_z(["diff", "--name-only", boundary, tree],
                              "git diff 실패 (" + boundary + ".." + tree + ")"))
        entries = ls_tree(tree, "ls-tree 실패 (" + tree + ")")
        universe = set(entries)

    # 이름 일치 — 바뀐 소스의 이름으로 찾을 테스트 파일 이름.
    wanted = set()
    for name in changed:
        if is_test_name(name):
            continue
        f = base_of(name)
        if f.endswith(".py"):
            b = f[:-3]
            wanted.update(("test_" + b + ".py", b + "_test.py"))
        elif JS_EXT.search(f):
            b = f.rsplit(".", 1)[0]
            wanted.update(b + "." + k + "." + e for k in ("test", "spec") for e in ("ts", "tsx", "js", "jsx"))
    mapped = {n for n in universe if base_of(n) in wanted}
    # 바뀐 테스트 가운데 끝 쪽에 있는 것만 — 지운 테스트는 돌릴 것이 없다(이슈 #460).
    changed_tests = {n for n in changed & universe if is_test_name(n)}

    dirs = support_dirs(changed)
    expanded = {n for n in universe
                if "/" in n and IS_TEST.search(base_of(n)) and n.rsplit("/", 1)[0] in dirs}

    # `# guards:` — 확장자와 무관하게 선언 글롭이 바뀐 파일에 걸리면 그 락을 후보에 넣는다.
    locks = sorted(n for n in universe if n.endswith(".sh") and LOCK_DIR.search(n))
    if mode == "worktree":
        heads = {n: read_head_worktree(n) for n in locks}
    else:
        heads = read_heads_tree([(n,) + entries[n] for n in locks])
    guarded = set()
    for n in locks:
        globs = declared_globs(heads.get(n) or [])
        if any(fnmatch.fnmatchcase(ch, g) for g in globs for ch in changed):
            guarded.add(n)

    out = guarded if emit_guards else (mapped | changed_tests | expanded | guarded)
    if mode == "worktree":
        kept = set()
        for n in out:
            state = on_disk(n)
            if state == PRESENT:
                kept.add(n)
            elif state == UNSURE:
                die4("작업 트리에 있는지 확인하지 못한 후보가 있다 — 위 폴더(링크면 그 대상)에 들어가지 못한다: "
                     + show(n))
        out = kept
    names = sorted(out, key=os.fsencode)
    for n in names:
        if "\n" in n:
            die4("이름에 줄바꿈이 든 후보가 있다 — 한 줄에 한 경로로 낼 수 없다: " + show(n))
        if "\t" in n:
            die4("이름에 탭이 든 후보가 있다 — 탭으로 칸을 나누는 배정 파일에 실을 수 없다: " + show(n))
    return names


def main():
    script_dir, argv = sys.argv[1], sys.argv[2:]
    try:
        if argv and argv[0] == "--total":
            text = str(total(argv[1:])) + "\n"
            sys.stdout.write(text)
            return 0
        names = candidates(script_dir, argv)
    except Unsure as e:
        sys.stderr.write(ME + ": " + str(e) + "\n")
        return 4
    except Exception as e:  # 예기치 못한 실패도 「후보 없음」이 아니다(R17)
        sys.stderr.write(ME + ": 후보를 계산하지 못했다(" + type(e).__name__ + ": " + str(e) + ")\n")
        return 4
    sys.stdout.buffer.write(b"".join(os.fsencode(n) + b"\n" for n in names))
    return 0


sys.exit(main())
QG_CANDIDATES_PY
