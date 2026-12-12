"""scripts/gen_files.py — 리뷰 diff 에서 뺄 생성 파일의 판정(설계 §1 · §2).

git 을 부르지 않는다 — 입력 파일은 git 출력의 꼴을 본뜬 바이트로 테스트가 만든다.
"""
from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "gen_files.py"
spec = importlib.util.spec_from_file_location("gen_files", SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class TestClassify(unittest.TestCase):
    CASES = [   # (name, in_base, base, head, local) -> (result, reason)
        ((True,  True,  "unset", "",      False), ("kept", "repo-attr")),       # 1
        ((True,  True,  "",      "unset", False), ("kept", "change-attr")),     # 1 · AC19
        ((True,  True,  "set",   "unset", False), ("kept", "change-attr")),     # 1 이 2 보다 먼저 · AC19
        ((False, True,  "unset", "",      False), ("review", "")),              # 1 · 이름 안 맞음 — 기록 없음
        ((False, True,  "set",   "unset", False), ("review", "")),              # 1 이 2 보다 먼저 · 이름 안 맞음 · AC19
        ((False, True,  "set",   "",      False), ("exclude", "base-attr")),    # 2
        ((False, False, "set",   "",      False), ("exclude", "base-attr")),    # 2 · 새 경로도
        ((True,  True,  "set",   "",      False), ("exclude", "base-attr")),    # 2 가 3 보다 먼저
        ((True,  True,  "",      "",      False), ("exclude", "name")),         # 3
        ((True,  False, "",      "",      False), ("flag", "new-file")),        # 4
        ((False, True,  "set",   "",      True),  ("flag", "local-attr")),      # 5
        ((True,  True,  "set",   "",      True),  ("exclude", "name")),         # 3 이 5 보다 먼저
        ((False, True,  "set",   "set",   True),  ("flag", "local-attr")),      # 5 가 6 보다 먼저
        ((False, True,  "",      "set",   False), ("flag", "change-attr")),     # 6
        ((False, True,  "",      "",      False), ("review", "")),              # 7
    ]

    def test_table(self):
        for args, want in self.CASES:
            with self.subTest(args=args):
                self.assertEqual(m.classify(*args), want)

    # 뺄 조건(2 · 3)에 맞아도 빼지 않고 표시만 다는 두 줄 — 1 다음, 2 앞이다.
    # (name, in_base, base, head, local, mode_changed, base_known) -> (result, reason)
    DEMOTE_CASES = [
        ((True,  True,  "",      "",      False, True,  True),  ("flag", "mode-change")),     # 3 이 될 것
        ((False, True,  "set",   "",      False, True,  True),  ("flag", "mode-change")),     # 2 가 될 것
        ((True,  True,  "unset", "",      False, True,  True),  ("kept", "repo-attr")),       # 1 이 먼저
        ((False, True,  "",      "",      False, True,  True),  ("review", "")),              # 뺄 것이 아니면 기록 없음
        ((False, True,  "",      "set",   False, True,  True),  ("flag", "change-attr")),     # 뺄 것이 아니면 6 그대로
        ((False, True,  "set",   "",      True,  True,  True),  ("flag", "local-attr")),      # 뺄 것이 아니면 5 그대로
        ((True,  True,  "",      "",      False, False, False), ("flag", "no-origin-head")),  # 3 이 될 것
        ((False, False, "set",   "",      False, False, False), ("flag", "no-origin-head")),  # 2 가 될 것 · 새 경로도
        ((True,  False, "",      "",      False, False, False), ("flag", "new-file")),        # 뺄 것이 아니면 4 그대로
        ((True,  True,  "unset", "",      False, False, False), ("kept", "repo-attr")),       # 1 이 먼저
        ((False, True,  "",      "",      False, False, False), ("review", "")),              # 7 그대로
        ((True,  True,  "",      "",      False, True,  False), ("flag", "no-origin-head")),  # 둘 다면 기준 없음이 먼저
    ]

    def test_demote_table(self):
        for args, want in self.DEMOTE_CASES:
            with self.subTest(args=args):
                self.assertEqual(m.classify(*args), want)


class TestNameRule(unittest.TestCase):
    HIT = [b"yarn.lock", b"a/b/Cargo.lock", b"package-lock.json", b"npm-shrinkwrap.json", b"pnpm-lock.yaml",
           b"bun.lockb", b"go.sum", b"Package.resolved", b".terraform.lock.hcl", b"x/app.min.js",
           b"s.min.css", b"app.js.map", b"s.css.map"]
    MISS = [b"dist/app.js", b"vendor/x.py", b"x.map", b"a.generated.ts", b"types.d.ts", b"x.snap",
            b"Package-lock.json", b"YARN.LOCK", b"go.summary", b"x.lock/a.py", b"lock", b"min.js"]

    def test_hit(self):
        for p in self.HIT:
            with self.subTest(path=p):
                self.assertTrue(m.name_hit(p))

    def test_miss(self):
        for p in self.MISS:
            with self.subTest(path=p):
                self.assertFalse(m.name_hit(p))


def z(*items):
    """NUL 로 끝나는 목록."""
    return b"".join(i + b"\0" for i in items)


def raw_rec(path, in_base, status=b"M", modes=None):
    """`git diff --raw -z --no-renames` 기록 하나. 기준에 없으면 앞 모드가 000000. modes 는 (앞, 뒤) 모드."""
    head = b":100644 100644 " if in_base else b":000000 100644 "
    if status == b"D":
        head = b":100644 000000 "
    if modes is not None:
        head = b":" + modes[0] + b" " + modes[1] + b" "
    return head + b"1111111 2222222 " + status + b"\0" + path + b"\0"


def attr_out(values):
    """`git check-attr -z --stdin linguist-generated` 출력. values: [(경로, 값)]."""
    return b"".join(p + b"\0linguist-generated\0" + v + b"\0" for p, v in values)


class DecideCase(unittest.TestCase):

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def put(self, name, data):
        p = self.tmp / name
        p.write_bytes(data)
        return str(p)

    def decide(self, paths, in_base=(), all_paths=None, base=None, head=None,
               local=None, raw=None, base_raw=None, head_raw=None, local_dir=False, extra=()):
        """base · head: {경로: 값}. 빠진 경로는 unspecified. local: None 이면 파일 없음.
        local_dir: 로컬 속성 경로를 폴더로 만든다(읽지 못하는 경우)."""
        base = base or {}
        head = head or {}
        if raw is None:
            raw = b"".join(raw_rec(p, p in in_base) for p in dict.fromkeys(paths))
        if base_raw is None:
            base_raw = attr_out([(p, base.get(p, b"unspecified")) for p in paths])
        if head_raw is None:
            head_raw = attr_out([(p, head.get(p, b"unspecified")) for p in paths])
        local_path = self.tmp / "info-attributes"
        if local_dir:
            local_path.mkdir()
        elif local is None:
            if local_path.exists():
                local_path.unlink()
        else:
            local_path.write_bytes(local)
        out_excl = self.tmp / "gexcl.z"
        if out_excl.exists():   # 같은 테스트의 앞 subTest 가 남긴 것을 읽지 않도록
            out_excl.unlink()
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "decide",
             "--paths", self.put("cand.z", z(*paths)),
             "--all", self.put("all.z", z(*(paths if all_paths is None else all_paths))),
             "--raw", self.put("raw.z", raw),
             "--base-attr", self.put("battr.z", base_raw),
             "--head-attr", self.put("hattr.z", head_raw),
             "--local-attr", str(local_path),
             "--out-excluded", str(out_excl)] + list(extra),
            capture_output=True)
        excl = out_excl.read_bytes() if out_excl.exists() else None
        return r, excl


class TestDecide(DecideCase):

    def test_decide_records(self):
        r, excl = self.decide([b"yarn.lock", b"new.min.js", b"src/a.py"],
                              in_base={b"yarn.lock", b"src/a.py"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"exclude\0yarn.lock\0name\0flag\0new.min.js\0new-file\0")
        self.assertEqual(excl, b"yarn.lock\0")

    def test_only_generated_keeps_all(self):
        # AC6: 문서를 뺀 바뀐 파일이 전부 빠질 것이면 하나도 빼지 않는다.
        r, excl = self.decide([b"yarn.lock", b"go.sum"], in_base={b"yarn.lock", b"go.sum"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"kept\0yarn.lock\0only-generated\0kept\0go.sum\0only-generated\0")
        self.assertEqual(excl, b"")

    def test_dirname_restored(self):
        # 뺄 경로가 다른 바뀐 경로의 폴더 이름이면 리뷰로 되돌린다.
        paths = [b"x.lock", b"x.lock/a.py"]
        r, excl = self.decide(paths, in_base={b"x.lock"}, all_paths=paths)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"dirname\0x.lock\0\0")
        self.assertEqual(excl, b"")

    def test_dirname_then_only_generated(self):
        # 폴더 이름 되돌림이 「전부 뺄 것」 판정보다 먼저다.
        paths = [b"x.lock", b"x.lock/b.lock"]
        r, excl = self.decide(paths, in_base={b"x.lock"}, all_paths=paths,
                              base={b"x.lock/b.lock": b"set"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"dirname\0x.lock\0\0exclude\0x.lock/b.lock\0base-attr\0")
        self.assertEqual(excl, b"x.lock/b.lock\0")

    def test_duplicate_path_decided_once(self):
        # 지운 추적 파일 자리에 추적 안 되는 파일이 있으면 같은 경로가 두 번 온다.
        r, excl = self.decide([b"yarn.lock", b"yarn.lock"],
                              raw=raw_rec(b"yarn.lock", True, status=b"D"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"kept\0yarn.lock\0only-generated\0")
        self.assertEqual(excl, b"")

    def test_mode_change_flagged(self):
        # AC20: 근거 커밋과 변경 쪽의 파일 모드가 다르면 빼지 않고 표시만 단다 — 링크로 바뀜 · 실행 비트 · 속성으로 뺄 경로도.
        # 지운 경로(뒤 모드 000000)와 새 경로(앞 모드 000000)는 모드가 바뀐 것이 아니다.
        raw = (raw_rec(b"yarn.lock", True, status=b"T", modes=(b"100644", b"120000"))
               + raw_rec(b"go.sum", True, modes=(b"100644", b"100755"))
               + raw_rec(b"out/a.gen.html", True, modes=(b"100755", b"100644"))
               + raw_rec(b"gone.lock", True, status=b"D")
               + raw_rec(b"out/new.gen.html", False, status=b"A", modes=(b"000000", b"100755"))
               + raw_rec(b"same.lock", True, modes=(b"100755", b"100755"))
               + raw_rec(b"src/a.py", True, modes=(b"100644", b"100755")))
        paths = [b"yarn.lock", b"go.sum", b"out/a.gen.html", b"gone.lock", b"out/new.gen.html",
                 b"same.lock", b"src/a.py"]
        r, excl = self.decide(paths, raw=raw,
                              base={b"out/a.gen.html": b"set", b"out/new.gen.html": b"set"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"flag\0yarn.lock\0mode-change\0flag\0go.sum\0mode-change\0"
                                   b"flag\0out/a.gen.html\0mode-change\0exclude\0gone.lock\0name\0"
                                   b"exclude\0out/new.gen.html\0base-attr\0exclude\0same.lock\0name\0")
        self.assertEqual(excl, b"gone.lock\0out/new.gen.html\0same.lock\0")

    def test_mode_change_only_is_not_only_generated(self):
        # 모드가 바뀐 생성 파일만 있는 변경 — 뺄 것이 없으니 「생성 파일뿐」 갈래가 아니라 표시 줄이 남는다.
        r, excl = self.decide([b"go.sum"], raw=raw_rec(b"go.sum", True, modes=(b"100644", b"100755")))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"flag\0go.sum\0mode-change\0")
        self.assertEqual(excl, b"")

    def test_base_known_no_flags_instead_of_excluding(self):
        # AC21: 근거 커밋을 정하지 못한 실행(--base-known no)은 빼지 않고 표시만 단다. 뗌 · 새 파일 표시는 그대로다.
        paths = [b"yarn.lock", b"out/a.gen.html", b"new.min.js", b"keep.lock", b"src/a.py"]
        kw = dict(in_base={b"yarn.lock", b"out/a.gen.html", b"keep.lock", b"src/a.py"},
                  base={b"out/a.gen.html": b"set", b"keep.lock": b"unset"})
        r, excl = self.decide(paths, extra=("--base-known", "no"), **kw)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"flag\0yarn.lock\0no-origin-head\0flag\0out/a.gen.html\0no-origin-head\0"
                                   b"flag\0new.min.js\0new-file\0kept\0keep.lock\0repo-attr\0")
        self.assertEqual(excl, b"")
        # 양의 짝 — yes 와 생략은 같은 입력에서 뺀다.
        for extra in (("--base-known", "yes"), ()):
            with self.subTest(extra=extra):
                r, excl = self.decide(paths, extra=extra, **kw)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(excl, b"yarn.lock\0out/a.gen.html\0")

    def test_base_known_bad_value_rc2(self):
        r, excl = self.decide([b"yarn.lock", b"src/a.py"], in_base={b"yarn.lock", b"src/a.py"},
                              extra=("--base-known", "maybe"))
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b"")
        self.assertIsNone(excl)

    def test_local_attr_file(self):
        # AC18: 커밋되지 않는 속성 파일에 줄이 있으면 기준 속성의 닮으로 빼지 않는다.
        cases = [
            (None, b"exclude\0a.gen.html\0base-attr\0"),
            (b"# note\n\n   \n  # indented\n", b"exclude\0a.gen.html\0base-attr\0"),
            (b"*.html linguist-generated\n", b"flag\0a.gen.html\0local-attr\0"),
            # git 은 앞의 " \t\r" 만 건너뛰고 '#' 를 본다 — \x0c · \x0b 로 시작하는 줄은 git 에게 패턴 줄이다.
            (b"\x0c#* linguist-generated\n", b"flag\0a.gen.html\0local-attr\0"),
            (b"\x0b#* linguist-generated\n", b"flag\0a.gen.html\0local-attr\0"),
            # 줄은 \n 으로만 나뉜다 — '#' 로 시작하는 줄 안의 \r 뒤도 주석이다.
            (b"\r# note\n#c\r* linguist-generated\n", b"exclude\0a.gen.html\0base-attr\0"),
        ]
        for local, want in cases:
            with self.subTest(local=local):
                r, _ = self.decide([b"a.gen.html", b"src/a.py"], in_base={b"a.gen.html", b"src/a.py"},
                                   base={b"a.gen.html": b"set"}, local=local)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(r.stdout, want)

    def test_attr_values(self):
        # true 는 닮, false 는 뗌, foo · unspecified 는 없음.
        paths = [b"a.py", b"yarn.lock", b"e.lock", b"x.lock", b"d.py", b"go.sum", b"src/keep.py"]
        r, excl = self.decide(paths, in_base=set(paths),
                              base={b"a.py": b"true", b"yarn.lock": b"false",
                                    b"e.lock": b"foo", b"x.lock": b"unspecified"},
                              head={b"d.py": b"true", b"go.sum": b"false"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"exclude\0a.py\0base-attr\0kept\0yarn.lock\0repo-attr\0"
                                   b"exclude\0e.lock\0name\0exclude\0x.lock\0name\0"
                                   b"flag\0d.py\0change-attr\0kept\0go.sum\0change-attr\0")
        self.assertEqual(excl, b"a.py\0e.lock\0x.lock\0")

    def test_bad_inputs_rc4(self):
        # 속성 읽기 · 판정이 실패하면 빼지 않고 넘어가지 않는다(AC16) — rc 4, stdout 은 비어 있다.
        paths = [b"yarn.lock", b"src/a.py"]
        good = attr_out([(p, b"unspecified") for p in paths])
        cases = {
            "two-fields": dict(base_raw=good + b"go.sum\0linguist-generated\0"),
            "attr-name": dict(head_raw=attr_out([(b"yarn.lock", b"set")]).replace(
                b"linguist-generated", b"linguist-vendored") + attr_out([(b"src/a.py", b"set")])),
            "path-missing": dict(base_raw=attr_out([(b"yarn.lock", b"unspecified")])),
            "local-is-dir": dict(local_dir=True),
        }
        for label, kw in cases.items():
            with self.subTest(case=label):
                r, _ = self.decide(paths, in_base=set(paths), **kw)
                self.assertEqual(r.returncode, 4, r.stderr)
                self.assertEqual(r.stdout, b"")

    def test_odd_bytes(self):
        # 경로는 바이트 그대로 — 탭 · 한글 · 줄바꿈이 든 경로가 기록에 그대로 나온다.
        odd = [b"a\tb.lock", b"\xed\x95\x9c.lock", b"a\nb.lock"]
        paths = odd + [b"src/a.py"]
        r, excl = self.decide(paths, in_base=set(paths))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"".join(b"exclude\0" + p + b"\0name\0" for p in odd))
        self.assertEqual(excl, z(*odd))


class TestJoin(DecideCase):
    # 기대값은 z() 로 칸을 나눠 쓴다 — 바이트 글자 안의 `\0` 뒤에 숫자가 오면 8진 이스케이프가 된다.

    def join(self, decisions, numstat):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "join",
             "--decisions", self.put("gdec.z", decisions),
             "--numstat", self.put("gnum.z", numstat)],
            capture_output=True)

    def test_join_counts(self):
        dec = z(b"exclude", b"yarn.lock", b"name", b"exclude", b"bun.lockb", b"name",
                b"flag", b"new.min.js", b"new-file")
        num = b"12\t3\tyarn.lock\0-\t-\tbun.lockb\0" b"4\t0\tnew.min.js\0"
        r = self.join(dec, num)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, z(b"exclude", b"yarn.lock", b"name", b"12", b"3",
                                     b"exclude", b"bun.lockb", b"name", b"-", b"-",
                                     b"flag", b"new.min.js", b"new-file", b"-", b"-"))

    def test_join_missing_numstat_rc4(self):
        r = self.join(z(b"exclude", b"yarn.lock", b"name"), b"1\t1\tother.lock\0")
        self.assertEqual(r.returncode, 4, r.stderr)
        self.assertEqual(r.stdout, b"")

    def test_join_sums_duplicate_numstat(self):
        # 지운 추적 파일 자리에 추적 안 되는 파일이 있으면 numstat 기록이 둘 — 칸마다 더한다.
        r = self.join(z(b"exclude", b"yarn.lock", b"name"),
                      b"0\t5\tyarn.lock\0" b"7\t0\tyarn.lock\0")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, z(b"exclude", b"yarn.lock", b"name", b"7", b"5"))
        # 한쪽이 바이너리(`-`)면 그 칸은 `-`.
        r = self.join(z(b"exclude", b"bun.lockb", b"name"),
                      b"-\t-\tbun.lockb\0" b"3\t0\tbun.lockb\0")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, z(b"exclude", b"bun.lockb", b"name", b"-", b"-"))


SLOT_DIFF = (b"diff --git a/src/a.py b/src/a.py\n--- a/src/a.py\n+++ b/src/a.py\n@@ -1 +1 @@\n-x\n+y\n"
             b"diff --git a/src/b.py b/src/b.py\n--- a/src/b.py\n+++ b/src/b.py\n@@ -1 +1 @@\n-p\n+q\n")
GEN_HEAD = (b"generated_excluded: 2\ngenerated_flagged: 1\ngenerated_kept: 0\n"
            b"large_files: 0\ntoo_large: 0\nbatches: 1\n")
GEN_ROWS = (b"exclude\tyarn.lock\tname\t12\t3\n"
            b"flag\tnew.min.js\tnew-file\n"
            b"exclude\tvendor/app.min.js\tbase-attr\t-\t-\n")


class TestSlot(DecideCase):
    # 칸 사본 = (뺀 파일이 있을 때만) 머리 + 리뷰 diff(또는 고른 조각) + 끝 줄 `qg-slot-end: <16 hex>`.

    def slot(self, gen=None, diff=SLOT_DIFF, paths=None):
        out = self.tmp / "slot.txt"
        args = [sys.executable, str(SCRIPT), "slot",
                "--gen-files", self.put("review-i1.gen-files", gen) if gen is not None
                else str(self.tmp / "absent.gen-files"),
                "--diff", self.put("review-i1.diff", diff), "--out", str(out)]
        if paths is not None:
            args += ["--paths-file", self.put("paths.txt", paths)]
        r = subprocess.run(args, capture_output=True)
        return r, out

    def split_end(self, out):
        data = out.read_bytes()
        body, last = data[:-1].rsplit(b"\n", 1)
        self.assertRegex(last.decode("ascii"), r"^qg-slot-end: [0-9a-f]{16}$")
        return body + b"\n"

    def test_slot_without_excluded_is_plain_copy(self):
        r, out = self.slot(gen=GEN_HEAD.replace(b"excluded: 2", b"excluded: 0") + b"flag\tnew.min.js\tnew-file\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, str(out).encode() + b"\n")
        self.assertEqual(self.split_end(out), SLOT_DIFF)

    def test_slot_head_lists_excluded(self):
        r, out = self.slot(gen=GEN_HEAD + GEN_ROWS)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.split_end(out),
                         b"qg-generated-excluded: 2\n"
                         b"yarn.lock\t12\t3\n"
                         b"vendor/app.min.js\t-\t-\n"
                         b"\n" + SLOT_DIFF)

    def test_slot_missing_gen_files_is_plain_copy(self):
        # 기준선을 풀지 못한 실행(0바이트)과 옛 실행(파일 없음)은 머리 없이 몸 + 끝 줄이다.
        for gen in (None, b""):
            with self.subTest(gen=gen):
                r, out = self.slot(gen=gen)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(self.split_end(out), SLOT_DIFF)

    def test_slot_paths_file_selects_chunks(self):
        r, out = self.slot(gen=GEN_HEAD + GEN_ROWS, paths=b"src/b.py\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.split_end(out),
                         b"qg-generated-excluded: 2\nyarn.lock\t12\t3\nvendor/app.min.js\t-\t-\n\n"
                         b"diff --git a/src/b.py b/src/b.py\n--- a/src/b.py\n+++ b/src/b.py\n"
                         b"@@ -1 +1 @@\n-p\n+q\n")

    def test_slot_unknown_path_rc4(self):
        r, out = self.slot(gen=GEN_HEAD + GEN_ROWS, paths=b"src/a.py\nsrc/none.py\n")
        self.assertEqual(r.returncode, 4, r.stderr)
        self.assertTrue(r.stderr.startswith(b"[qg_nonce] "), r.stderr)
        self.assertIn(b"src/none.py", r.stderr)
        self.assertFalse(out.exists())

    def test_slot_empty_paths_file_rc4(self):
        for paths in (b"", b"\n\n"):
            with self.subTest(paths=paths):
                r, out = self.slot(gen=GEN_HEAD + GEN_ROWS, paths=paths)
                self.assertEqual(r.returncode, 4, r.stderr)
                self.assertTrue(r.stderr.startswith(b"[qg_nonce] "), r.stderr)
                self.assertFalse(out.exists())

    def test_slot_paths_from_plan_unquotes_newline_path(self):
        # 묶음 계획은 줄바꿈 든 경로를 git 머리 줄과 같은 따옴표 꼴로 적는다 — plan → paths → slot 이
        # 그 경로의 조각을 골라낸다.
        nl = (b'diff --git "a/src/x\\ny.py" "b/src/x\\ny.py"\n--- "a/src/x\\ny.py"\n+++ "b/src/x\\ny.py"\n'
              b"@@ -1 +1 @@\n-1\n+2\n")
        diff = SLOT_DIFF + nl
        batches = SCRIPT.parent / "review_batches.py"
        d = self.put("review-i1.diff", diff)
        plan = self.tmp / "review-i1.batches"
        r = subprocess.run([sys.executable, str(batches), "plan", "--diff", d, "--plan", str(plan),
                            "--marks", str(self.tmp / "marks.z"), "--out-diff", str(self.tmp / "sized")],
                           capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(b'\t"src/x\\ny.py"\n', plan.read_bytes())
        r = subprocess.run([sys.executable, str(batches), "paths", str(plan), "1"], capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        listed = r.stdout.split(b"\n")[:-1]
        self.assertEqual(len(listed), 3)
        # 따옴표 꼴 줄 하나만 넘겨 그 조각만 골라지는지 본다.
        quoted = [p for p in listed if p.startswith(b'"')]
        self.assertEqual(quoted, [b'"src/x\\ny.py"'])
        r, out = self.slot(gen=GEN_HEAD + GEN_ROWS, diff=diff, paths=quoted[0] + b"\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        body = self.split_end(out).split(b"\n\n", 1)[1]
        self.assertEqual(body, nl)


COUNTS = (b"generated_excluded: 1\ngenerated_flagged: 1\ngenerated_kept: 1\n"
          b"large_files: 1\ntoo_large: 1\nbatches: 2\n")


class TestSection(DecideCase):
    # 결과 파일 `## 생성 파일` 절의 몸 — 수 여섯 줄 + 경로 줄, 경로 줄은 이백 줄에서 닫는다(설계 §7 · AC12).

    def section(self, data=None):
        path = self.put("review-i1.gen-files", data) if data is not None else str(self.tmp / "absent")
        return subprocess.run([sys.executable, str(SCRIPT), "section", path], capture_output=True)

    def test_section_plain(self):
        rows = (b"exclude\tyarn.lock\tname\t12\t3\n"
                b"flag\tnew.min.js\tnew-file\n"
                b"kept\tgo.sum\trepo-attr\n"
                b"large\tdata/big.json\t70000\n"
                b"too-large\thuge.json\t1100000\n")
        r = self.section(COUNTS + rows)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, COUNTS + rows)

    @staticmethod
    def rows(kind, n):
        tail = {"exclude": b"\tname\t1\t0", "flag": b"\tnew-file", "kept": b"\trepo-attr",
                "large": b"\t70000", "too-large": b"\t1100000"}[kind]
        return [b"%s\t%s/f%03d.lock%s" % (kind.encode(), kind.encode(), i, tail) for i in range(n)]

    def body(self, out):
        lines = out.split(b"\n")
        self.assertEqual(lines[-1], b"")
        self.assertEqual(b"\n".join(lines[:6]) + b"\n", COUNTS)
        return lines[6:-1]

    def test_section_cap_drops_exclude_first(self):
        ex, tl = self.rows("exclude", 300), self.rows("too-large", 2)
        r = self.section(COUNTS + b"".join(x + b"\n" for x in ex + tl))
        self.assertEqual(r.returncode, 0, r.stderr)
        body = self.body(r.stdout)
        self.assertEqual(body[-1], "… 외 102개".encode("utf-8"))
        self.assertEqual(body[:-1], ex[:198] + tl)

    def test_section_cap_order_kept(self):
        ex, fl, ke, la = (self.rows("exclude", 150), self.rows("flag", 40),
                          self.rows("kept", 20), self.rows("large", 10))
        # 파일에는 종류가 섞여 있어도 남은 줄은 파일의 차례 그대로다.
        mixed = ex[:75] + fl + ex[75:] + ke + la
        r = self.section(COUNTS + b"".join(x + b"\n" for x in mixed))
        self.assertEqual(r.returncode, 0, r.stderr)
        body = self.body(r.stdout)
        self.assertEqual(body[-1], "… 외 20개".encode("utf-8"))
        self.assertEqual(body[:-1], ex[:75] + fl + ex[75:130] + ke + la)

    def test_section_cap_too_large_last(self):
        # 너무 큰 파일(리뷰하지 않은 경로)은 마지막에 던다 — large 가 먼저 줄어든다.
        la, tl = self.rows("large", 150), self.rows("too-large", 60)
        r = self.section(COUNTS + b"".join(x + b"\n" for x in la + tl))
        self.assertEqual(r.returncode, 0, r.stderr)
        body = self.body(r.stdout)
        self.assertEqual(body[-1], "… 외 10개".encode("utf-8"))
        self.assertEqual(body[:-1], la[:140] + tl)

    def test_section_exactly_200_no_closing_line(self):
        rows = self.rows("exclude", 190) + self.rows("too-large", 10)
        r = self.section(COUNTS + b"".join(x + b"\n" for x in rows))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.body(r.stdout), rows)

    def test_section_ignores_unknown_lines(self):
        row = b"exclude\tyarn.lock\tname\t12\t3\n"
        noise = (b"verdict: clean\n"                      # 여섯 키 밖의 `이름: 값` 줄
                 b"dirname\tsrc\t\n"                      # 모르는 종류
                 b"flag\tx.min.js\n"                      # 칸 수가 틀린 줄
                 b"exclude\t\tname\t1\t0\n"               # 빈 경로
                 b"just text\n")
        r = self.section(COUNTS[:22] + noise + COUNTS[22:] + row)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, COUNTS + row)

    def test_section_missing_file_rc4(self):
        r = self.section(None)
        self.assertEqual(r.returncode, 4)
        self.assertEqual(r.stdout, b"")
        self.assertTrue(r.stderr)


class TestSingleHome(unittest.TestCase):

    def test_name_rule_single_home(self):
        # AC15: 이름 규칙은 gen_files.py 한 곳에만 — 다른 스크립트 · 절차 글이 목록을 다시 적지 않는다.
        # 표지 글자는 목록에만 쓰이는 이름이다. `pnpm-lock.yaml` 은 설치 명령을 고르는
        # scripts/run-test-selection.sh(shared 링크)에도 있어 표지로 쓰지 못한다.
        root = SCRIPT.parents[1]
        found = sorted(
            str(f.relative_to(root))
            for d in ("scripts", "skills", "agents", "references")
            for f in (root / d).rglob("*")
            if f.is_file() and b"npm-shrinkwrap.json" in f.read_bytes())
        self.assertEqual(found, ["scripts/gen_files.py"])


if __name__ == "__main__":
    unittest.main()
