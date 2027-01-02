"""scripts/review_batches.py — 리뷰 diff 의 묶음 계획(설계 §5).

git 을 부르지 않는다 — 리뷰 diff 는 테스트가 바이트로 만든다.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import reconstructed  # noqa: E402
SCRIPT = PLUGIN / "scripts" / "review_batches.py"


def chunk(path: str, size: int) -> bytes:
    """`diff --git` 조각 하나 — 머리 줄 넷 뒤를 `+x\\n` 줄로 채워 정확히 size 바이트."""
    head = ("diff --git a/%s b/%s\n--- a/%s\n+++ b/%s\n@@ -1 +1 @@\n"
            % (path, path, path, path)).encode("utf-8")
    rest = size - len(head)
    if rest < 3:
        raise ValueError("size 가 머리 줄보다 작다")
    lines = rest // 3 - 1
    last = rest - 3 * lines             # 3 이상 — 마지막 줄 `+xx…\n` 이 나머지를 진다
    body = b"+x\n" * lines + b"+" + b"x" * (last - 2) + b"\n"
    data = head + body
    assert len(data) == size
    return data


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="qg-batches-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def plan(self, diff: bytes, name: str = "case"):
        """plan 을 부른다. (결과, 계획 바이트, marks 바이트, out-diff 경로)."""
        d = self.tmp / name
        d.mkdir()
        src = d / "review.diff"
        src.write_bytes(diff)
        plan, marks, out = d / "plan.tsv", d / "marks.z", d / "out.diff"
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "plan", "--diff", str(src), "--plan", str(plan),
             "--marks", str(marks), "--out-diff", str(out)],
            capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace"))
        return r, plan.read_bytes(), marks.read_bytes(), out

    def counts(self, r):
        return r.stdout.decode("utf-8")


class TestPlan(Base):
    def test_one_batch(self):
        r, plan, marks, out = self.plan(chunk("a.py", 1000) + chunk("b.py", 2000))
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 0\nbatches: 1\n")
        self.assertEqual(plan, b"1\t1000\ta.py\n1\t2000\tb.py\n")
        self.assertEqual(marks, b"")
        self.assertFalse(out.exists())

    def test_large_alone(self):
        r, plan, marks, out = self.plan(chunk("a.py", 1000) + chunk("big.html", 65536))
        self.assertEqual(self.counts(r), "large_files: 1\ntoo_large: 0\nbatches: 2\n")
        self.assertEqual(plan, b"1\t1000\ta.py\n2\t65536\tbig.html\n")
        self.assertEqual(marks, b"large\0big.html\x0065536\0")
        self.assertFalse(out.exists())

    def test_large_boundary(self):
        r, plan, marks, _ = self.plan(chunk("a.py", 1000) + chunk("big.html", 65535))
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 0\nbatches: 1\n")
        self.assertEqual(plan, b"1\t1000\ta.py\n1\t65535\tbig.html\n")
        self.assertEqual(marks, b"")

    def test_limit_split(self):
        diff = b"".join(chunk(p, 60000) for p in "abcde")
        r, plan, _, _ = self.plan(diff)
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 0\nbatches: 2\n")
        self.assertEqual(plan, b"".join(b"%d\t60000\t%s\n" % (n, p)
                                        for n, p in ((1, b"a"), (1, b"b"), (1, b"c"),
                                                     (1, b"d"), (2, b"e"))))
        for n, total in batch_sums(plan).items():
            self.assertLessEqual(total, 262144, n)

    def test_limit_exact(self):
        # 65000 넷 + 2144 = 262144 — 합이 한도와 같으면 넘지 않는다.
        diff = b"".join(chunk(p, 65000) for p in "abcd") + chunk("e", 2144)
        r, plan, _, _ = self.plan(diff)
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 0\nbatches: 1\n")
        self.assertEqual(batch_sums(plan), {1: 262144})

    def test_every_path_once(self):
        cases = [
            chunk("a.py", 1000) + chunk("b.py", 2000),
            chunk("a.py", 1000) + chunk("big.html", 65536),
            b"".join(chunk(p, 60000) for p in "abcde"),
            chunk("b.py", 100) + chunk("a.py", 100) + chunk("c.py", 70000),
        ]
        for i, diff in enumerate(cases):
            with self.subTest(case=i):
                _, plan, _, _ = self.plan(diff, "c%d" % i)
                want = sorted(re.findall(rb"^diff --git a/\S+ b/(\S+)\n", diff, re.M))
                got = sorted(line.split(b"\t", 2)[2] for line in plan.splitlines())
                self.assertEqual(got, want)

    def test_path_order_not_diff_order(self):
        _, plan, _, _ = self.plan(chunk("b.py", 1000) + chunk("a.py", 1000))
        self.assertEqual(plan, b"1\t1000\ta.py\n1\t1000\tb.py\n")

    def test_too_large_stub(self):
        huge, small = chunk("huge.json", 1048576), chunk("a.py", 500)
        r, plan, marks, out = self.plan(huge + small)
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 1\nbatches: 1\n")
        stub = ("diff --git a/huge.json b/huge.json\n--- a/huge.json\n+++ b/huge.json\n"
                "qg: 본문을 싣지 않았다 — 조각 1048576 바이트\n").encode("utf-8")
        self.assertEqual(out.read_bytes(), stub + small)
        self.assertEqual(marks, b"too-large\0huge.json\x001048576\0")
        self.assertEqual(sorted(line.split(b"\t", 2)[2] for line in plan.splitlines()),
                         [b"a.py", b"huge.json"])
        self.assertEqual(batch_sums(plan), {1: len(stub) + 500})

    def test_too_large_boundary(self):
        r, _, marks, out = self.plan(chunk("huge.json", 1048575) + chunk("a.py", 500))
        self.assertEqual(self.counts(r), "large_files: 1\ntoo_large: 0\nbatches: 2\n")
        self.assertEqual(marks, b"large\0huge.json\x001048575\0")
        self.assertFalse(out.exists())

    def test_empty_diff(self):
        r, plan, marks, out = self.plan(b"")
        self.assertEqual(self.counts(r), "large_files: 0\ntoo_large: 0\nbatches: 0\n")
        self.assertEqual(plan, b"")
        self.assertEqual(marks, b"")
        self.assertFalse(out.exists())

    def test_quoted_path(self):
        diff = (b'diff --git "a/sp ace\\t.py" "b/sp ace\\t.py"\n'
                b'--- "a/sp ace\\t.py"\n+++ "b/sp ace\\t.py"\n@@ -1 +1 @@\n+x\n')
        _, plan, _, _ = self.plan(diff)
        self.assertEqual(plan, b"1\t%d\tsp ace\t.py\n" % len(diff))

    def test_same_path_twice_is_one_unit(self):
        # 종류가 바뀐 파일(링크 → 파일)은 같은 경로의 조각 둘로 나온다 — 경로는 한 줄 · 크기는 합.
        diff = chunk("x", 40000) + chunk("y", 1000) + chunk("x", 30000)
        r, plan, marks, _ = self.plan(diff)
        self.assertEqual(self.counts(r), "large_files: 1\ntoo_large: 0\nbatches: 2\n")
        self.assertEqual(plan, b"1\t1000\ty\n2\t70000\tx\n")
        self.assertEqual(marks, b"large\0x\x0070000\0")

    def run_plan(self, diff: bytes, name: str):
        d = self.tmp / name
        d.mkdir()
        (d / "review.diff").write_bytes(diff)
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "plan", "--diff", str(d / "review.diff"),
             "--plan", str(d / "plan.tsv"), "--marks", str(d / "marks.z"),
             "--out-diff", str(d / "out.diff")],
            capture_output=True)
        return r, d

    def test_odd_paths_are_c_quoted(self):
        # 줄바꿈이 들었거나 `"` 로 시작하는 경로는 git 머리 줄과 같은 C 따옴표 꼴로 적는다.
        diff, sizes = odd_diff()
        _, plan, _, _ = self.plan(diff)
        self.assertEqual(plan, b"".join(
            b"1\t%d\t%s\n" % (sizes[raw], quoted) for raw, quoted in ODD))

    def test_odd_paths_round_trip(self):
        # 따옴표 꼴은 qg_nonce 의 풀기로 원래 바이트가 된다(Task 6 의 slot 이 이 길로 푼다).
        sys.path.insert(0, str(SCRIPT.parent))
        try:
            import qg_nonce
        finally:
            sys.path.pop(0)
        diff, _ = odd_diff()
        _, plan, _, _ = self.plan(diff)
        for line in plan.splitlines():
            field = line.split(b"\t", 2)[2]
            if not field.startswith(b'"'):
                continue
            with self.subTest(field=field):
                text = field.decode("ascii")
                path, end = qg_nonce._unquote(text, 0)
                self.assertEqual(end, len(text))
                self.assertIn(path.encode("utf-8", "surrogateescape"), [raw for raw, _ in ODD])

    def test_empty_path_rc4(self):
        diff = b'diff --git "a/" "b/"\n--- "a/"\n+++ "b/"\n@@ -1 +1 @@\n+x\n'
        r, d = self.run_plan(diff, "empty-path")
        self.assertEqual(r.returncode, 4)
        self.assertEqual(r.stdout, b"")
        self.assertFalse((d / "plan.tsv").exists())


# (날것 경로, 계획에 적히는 셋째 칸) — 경로 바이트 차례.
ODD = [
    (b'"q.py', b'"\\"q.py"'),
    (b"a\nexclude\tx\tname\t1\t1.lock", b'"a\\nexclude\\tx\\tname\\t1\\t1.lock"'),
    (b"sp ace\t.py", b"sp ace\t.py"),
    ("한\nb.py".encode("utf-8"), b'"\\355\\225\\234\\nb.py"'),
]


def odd_diff():
    """ODD 의 경로마다 조각 하나 — 머리 줄은 git 처럼 따옴표 꼴. (diff, 경로 → 크기)."""
    parts, sizes = [], {}
    for raw, _ in reversed(ODD):
        q = {b"sp ace\t.py": b'"sp ace\\t.py"'}.get(raw)
        if q is None:
            q = dict(ODD)[raw]
        a, b = b'"a/' + q[1:], b'"b/' + q[1:]
        piece = b"diff --git %s %s\n--- %s\n+++ %s\n@@ -1 +1 @@\n+x\n" % (a, b, a, b)
        parts.append(piece)
        sizes[raw] = len(piece)
    return b"".join(parts), sizes


class TestPaths(Base):
    def paths(self, plan: bytes, batch: str):
        f = self.tmp / "plan.tsv"
        f.write_bytes(plan)
        return subprocess.run([sys.executable, str(SCRIPT), "paths", str(f), batch],
                              capture_output=True)

    def test_paths_of_batch(self):
        plan = b"1\t10\ta.py\n1\t20\tb.py\n2\t65536\tsp ace\t.py\n2\t70000\tz.py\n3\t1\tq\n"
        r = self.paths(plan, "2")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"sp ace\t.py\nz.py\n")

    def test_paths_gives_quoted_field_as_is(self):
        diff, _ = odd_diff()
        _, plan, _, _ = self.plan(diff)
        r = self.paths(plan, "1")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"".join(q + b"\n" for _, q in ODD))

    def test_paths_missing_batch_rc4(self):
        for plan in (b"1\t10\ta.py\n", b""):
            with self.subTest(plan=plan):
                r = self.paths(plan, "2")
                self.assertEqual(r.returncode, 4)
                self.assertEqual(r.stdout, b"")

    def test_paths_malformed_line_rc4(self):
        for bad in (b"2\t10\n", b"x\t10\tb.py\n", b"2\tten\tb.py\n", b"2\t10\t\n", b"\n",
                    b"2 10 b.py\n"):
            with self.subTest(bad=bad):
                r = self.paths(b"1\t10\ta.py\n" + bad, "1")
                self.assertEqual(r.returncode, 4)
                self.assertEqual(r.stdout, b"")


class TestSingleHome(unittest.TestCase):
    NAMES = ("TOO_LARGE_BYTES", "LARGE_BYTES", "BATCH_LIMIT_BYTES")

    def test_size_numbers_single_home(self):
        # AC15 — 크기 숫자 셋은 review_batches.py 한 곳에서만 값을 받는다.
        scripts = sorted(p for p in (PLUGIN / "scripts").rglob("*") if p.is_file())
        self.assertIn(SCRIPT, scripts)
        for name in self.NAMES:
            assign = re.compile(r"^\s*%s\s*=(?!=)" % name, re.M)
            homes = {}
            for p in scripts:
                n = len(assign.findall(p.read_bytes().decode("utf-8", "replace")))
                if n:
                    homes[p.name] = n
            with self.subTest(name=name):
                self.assertEqual(homes, {SCRIPT.name: 1})
        skill = reconstructed.skill_text()
        self.assertIn("review-i1.batches", skill)   # 되붙인 글이 비지 않았다 — 옮긴 스크립트의 글로 채우지 않는다
        skill += reconstructed.moved_text()
        for words in ("256 KiB", "64 KiB", "1 MiB"):
            with self.subTest(words=words):
                self.assertNotIn(words, skill)


def batch_sums(plan: bytes) -> dict:
    sums = {}
    for line in plan.splitlines():
        n, size, _ = line.split(b"\t", 2)
        sums[int(n)] = sums.get(int(n), 0) + int(size)
    return sums


if __name__ == "__main__":
    unittest.main()
