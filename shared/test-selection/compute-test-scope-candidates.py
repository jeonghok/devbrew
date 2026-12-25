#!/usr/bin/env python3
"""compute-test-scope-candidates.py — 차등 테스트 후보의 바닥을 계산한다(R17).

compute-test-scope-candidates.sh 가 git 리포 확인 · 리포 루트로 옮기기를 마친 뒤 부른다:
    python3 -I compute-test-scope-candidates.py <SCRIPT_DIR> [인자...]
<SCRIPT_DIR> 는 링크를 풀지 않은 .sh 의 폴더다 — 형제 resolve-baseline.sh 를 거기서 부른다.
인자 · 출력 · 종료 코드의 약속은 compute-test-scope-candidates.sh 머리말에 있다.
"""
import errno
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
# \s 는 유니코드 공백이다 — UTF-8 언어 설정의 sed [[:space:]](옛 판 · 커버리지 검사의 추출)는 전각 공백도 공백으로
# 친다. ASCII 만 보면 그 선언의 락이 조용히 빠진다. C 언어 설정의 sed 보다 넓게 읽어 후보가 더 나올 수는 있다.
GUARDS = re.compile(r"^\s*#\s*guards:\s*(.*)$")
LOCK_DIR = re.compile(r"(^|/)tests?/")
JS_EXT = re.compile(r"\.(ts|tsx|js|jsx)\Z")
GIT = ["git", "-c", "core.quotePath=false"]

# `# guards:` 선언을 글롭으로 나누고 바뀐 파일에 맞추는 일은 bash 가 한다 — 레포의 커버리지 검사
# (test_guards_coverage_bidirectional.sh)와 옛 판이 쓰는 `case` 그대로라, 글롭의 뜻(POSIX 문자 묶음 · 역슬래시 ·
# [!..] · [^..])이 두 자리에서 어긋나지 않는다. 바뀐 파일은 stdin 으로 NUL 로 끊어 받고, 선언 글마다 하나라도 걸리면 그
# 선언의 차례를 한 줄로 낸다.
# 선언은 `set -f` 아래 기본 IFS 의 단어 나누기로 가른다 — `read -r -a` 와 같은 뜻(공백 · 탭 · 줄바꿈으로 나눔 · 파일
# 이름으로 펼치지 않음 · 역슬래시를 그대로 둠)이면서, here-string(<<<)과 달리 임시 파일이 없어 실패할 자리가 없다
# (bash 3.2 의 here-string 은 임시 파일로 돌아, 임시 폴더를 못 쓰면 나누기가 실패한 채 반복이 이어졌다).
BASH_MATCH = r"""
set -f
changed=()
while IFS= read -r -d '' p; do changed+=("$p"); done
i=0
for decl in "$@"; do
  globs=($decl)
  for g in "${globs[@]}"; do
    for p in "${changed[@]}"; do
      # shellcheck disable=SC2254
      case "$p" in $g) echo "$i"; break 2 ;; esac
    done
  done
  i=$((i + 1))
done
"""


class Unsure(Exception):
    """범위를 확정하지 못했다 — exit 4 (R17)."""


def die4(msg):
    raise Unsure(msg)


def show(name):
    """사람에게 보일 이름 — 줄을 나누거나 보이지 않는 글자는 이스케이프로 쓴다."""
    return "".join(c if c.isprintable() else repr(c)[1:-1] for c in name)


def unloadable(name):
    """다음 단계가 이 이름을 한 줄 한 칸으로 되읽지 못하는 까닭. 되읽으면 None.
    규칙은 결과 짝짓기(diff-test-results.py)의 읽기에서 끌어낸다 — 배정 파일을 UTF-8 로 읽고(read_text),
    splitlines() 로 줄을 나누고, 탭으로 칸을 나눈다."""
    try:
        text = os.fsencode(name).decode("utf-8")
    except UnicodeDecodeError:
        return "UTF-8 이 아닌 이름"
    if "\t" in text:
        return "탭이 든 이름"
    if text.splitlines() != [text]:
        cut = [c for c in text if len(("a" + c + "b").splitlines()) > 1]
        what = "줄바꿈" if "\n" in cut else " · ".join(repr(c)[1:-1] for c in dict.fromkeys(cut))
        return "줄을 나누는 글자(" + what + ")가 든 이름"
    return None


def reason(e):
    """OSError 의 까닭 — 오류 이름(언어 설정과 상관없이 같다)과 OS 의 설명."""
    code = errno.errorcode.get(e.errno, "?") if e.errno is not None else "?"
    return code + ": " + (e.strerror or str(e))


def unreadable_lock(name, why=None):
    die4("`# guards:` 를 확인하지 못한 tests/ 아래 .sh · .py 가 있다 — 읽지 못한다"
         + ("(" + why + ")" if why else "") + ": " + show(name))


def git_out(args, what):
    try:
        res = subprocess.run(GIT + args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    except OSError as e:
        die4(what + " — git 을 실행하지 못했다(" + reason(e) + ")")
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
    except OSError:
        return UNSURE          # 위 폴더(링크면 그 대상)에 들어가지 못한다 · 링크를 끝까지 따라가지 못했다(ELOOP —
                               # 돌고 도는 링크와 사슬이 길기만 한 링크를 가를 수 없다)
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
        return None            # 지운 락이거나 대상 없는 링크 — 읽을 선언이 없다(들어가지 못하면 권한 오류다)
    except OSError as e:
        unreadable_lock(name, reason(e))  # 권한 · 링크를 끝까지 따라가지 못함(ELOOP) — 선언이 있는지 모른다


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
        die4("`# guards:` 락을 읽을 git 을 실행하지 못했다(" + reason(e) + ")")
    # git 이 실패해도 받은 답을 먼저 읽어, 어느 락에서 멈췄는지와 까닭을 종료 코드와 함께 싣는다.
    rc = res.returncode
    failed = " · git 이 종료 코드 " + str(rc) + " 로 끝났다" if rc != 0 else ""
    out, pos = res.stdout, 0
    for n, oid in blobs:
        # 머리 줄은 「<oid> blob <크기>」 한 꼴과 통째로 맞춘다 — 크기는 ASCII 숫자 1–20자리. 맞지 않으면 모두 같은 길이다.
        nl = out.find(b"\n", pos)
        line = out[pos:nl] if nl >= 0 else out[pos:]
        prefix = oid.encode("ascii") + b" blob "
        digits = line[len(prefix):]
        if (nl < 0 or not line.startswith(prefix) or not 1 <= len(digits) <= 20
                or not digits.isdigit()):
            got = "git 의 답: 「" + show(line.decode("utf-8", "replace")) + "」" if pos < len(out) else "git 이 답하지 않았다"
            unreadable_lock(n, got + failed)
        size = int(digits)
        body = out[nl + 1:nl + 1 + size]
        if len(body) != size:
            unreadable_lock(n, "git 이 준 내용이 선언한 크기보다 짧다" + failed)
        heads[n] = body.split(b"\n")[:30]
        pos = nl + 1 + size + 1
    if rc != 0:
        die4("`# guards:` 락의 내용은 다 받았지만 git 이 종료 코드 " + str(rc) + " 로 끝나 그 내용을 믿지 않는다")
    return heads


def declared(lines):
    """첫 `# guards:` 줄의 선언 글(끝 공백을 뗀다). 없거나 비어 있으면 ""."""
    for raw in lines:
        m = GUARDS.match(raw.decode("utf-8", "surrogateescape"))
        if m:
            return m.group(1).rstrip()   # 첫 선언 줄만 · 끝 공백은 GUARDS 와 같은 유니코드 공백
    return ""


def guarded_locks(decls, changed):
    """decls: [(락, 선언 글)] → 선언의 글롭 하나라도 바뀐 파일에 걸린 락. 맞추기는 bash 가 한다(BASH_MATCH)."""
    decls = [(n, d) for n, d in decls if d]
    if not decls or not changed:
        return set()
    for n, d in decls:
        if "\0" in d:   # 명령 인자에 실을 수 없다 — 어느 락인지 대고 멈춘다
            die4("`# guards:` 선언에 NUL 글자가 든 tests/ 아래 .sh · .py 가 있다 — 선언을 글롭으로 나누지 못한다: " + show(n))
    feed = b"".join(os.fsencode(p) + b"\0" for p in sorted(changed, key=os.fsencode))
    try:
        res = subprocess.run(["bash", "-c", BASH_MATCH, "bash"] + [d for _, d in decls],
                             input=feed, stdout=subprocess.PIPE)
    except OSError as e:
        die4("`# guards:` 글롭을 맞출 bash 를 실행하지 못했다(" + reason(e) + ")")
    if res.returncode != 0:
        die4("`# guards:` 글롭을 맞추는 bash 가 실패했다(종료 코드 " + str(res.returncode) + ")")
    hit = set()
    for tok in res.stdout.split():
        if not tok.isdigit() or int(tok) >= len(decls):
            die4("`# guards:` 글롭을 맞춘 결과를 읽지 못했다")
        hit.add(decls[int(tok)][0])
    return hit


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
                             stderr=subprocess.PIPE)
    except OSError as e:
        die4("resolve-baseline.sh 를 실행하지 못했다(" + reason(e) + ")")
    if res.returncode != 0:
        last = [l for l in res.stderr.decode("utf-8", "replace").splitlines() if l.strip()][-1:]
        die4("resolve-baseline.sh 가 종료 코드 " + str(res.returncode) + " 로 끝났다"
             + (" — " + show(last[0].strip()) if last else ""))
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
        # 파일(blob)만 끝 쪽에 있는 것으로 센다 — 하위 모듈(commit)은 돌릴 파일이 아니다. 작업 트리 모드가
        # 그 자리를 폴더로 보아 빼는 것과 같은 답이 된다.
        universe = {n for n, (kind, _) in entries.items() if kind == "blob"}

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
    locks = sorted(n for n in universe if n.endswith((".sh", ".py")) and LOCK_DIR.search(n))
    if mode == "worktree":
        heads = {n: read_head_worktree(n) for n in locks}
    else:
        heads = read_heads_tree([(n,) + entries[n] for n in locks])
    guarded = guarded_locks([(n, declared(heads.get(n) or [])) for n in locks], changed)

    out = guarded if emit_guards else (mapped | changed_tests | expanded | guarded)
    if mode == "worktree":
        kept = set()
        for n in out:
            state = on_disk(n)
            if state == PRESENT:
                kept.add(n)
            elif state == UNSURE:
                die4("작업 트리에 있는지 확인하지 못한 후보가 있다 — 위 폴더(링크면 그 대상)에 들어가지 못하거나 "
                     "링크를 끝까지 따라가지 못했다: " + show(n))
        out = kept
    names = sorted(out, key=os.fsencode)
    for n in names:
        why = unloadable(n)
        if why:
            die4(why + "의 후보가 있다 — 다음 단계(배정 파일 · 결과 짝짓기)가 한 줄 한 칸으로 되읽지 못한다: "
                 + show(n))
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
