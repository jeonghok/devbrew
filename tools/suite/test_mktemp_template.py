"""mktemp 는 경로를 적은 템플릿으로 부른다 — 템플릿 없는 꼴과 `-t` 꼴을 막는다 (#392).

macOS `mktemp` 는 템플릿 없이 부르거나 `-t` 를 붙이면 TMPDIR 를 무시하고
_CS_DARWIN_USER_TEMP_DIR(시스템 임시 폴더)에 만든다(`man mktemp`). 그러면 스위트가 대상마다 준
빈 TMPDIR 를 빠져나가, 테스트가 남긴 것을 스위트가 보지도 지우지도 못한다(2026-12-09 측정: 스위트
한 번에 `tmp.*` 67개 · 러너 폴더 1,096개). 고칠 꼴은 `mktemp [-d] "${TMPDIR:-/tmp}/<이름>.XXXXXX"` 다.

범위: `plugins/` · `shared/` · `tools/` 아래 추적 파일(심볼릭 링크 제외) 중 `.sh` · `.md` · `.py`.
`docs/` 의 옛 계획 · 설계 기록과 `CHANGELOG.md` 는 기록이라 범위 밖이다. 이 파일은 판정 규칙의 예시 문자열을 담아 범위에서 뺀다.
"""
import os
import re
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(os.path.dirname(HERE))
SELF = "tools/suite/test_mktemp_template.py"
ROOTS = ("plugins/", "shared/", "tools/")
SUFFIXES = (".sh", ".md", ".py")
FIX = '고칠 꼴: mktemp [-d] "${TMPDIR:-/tmp}/<이름>.XXXXXX"'

WORD = re.compile(r"(?:^|(?<=[\s(`;|&]))mktemp(?![\w.-])")
COMMENT = re.compile(r"(?:^|\s)#")
# 명령으로 부른 자리인가 — 뒤 낱말이 없거나, 옵션 · 인자 · 리디렉션 · 명령 끝으로 시작한다.
# 「mktemp 가 …」 「git mktemp rm」 처럼 낱말로 쓴 것은 부른 자리가 아니다.
# 붙은 따옴표(`mktemp"`)는 문자열의 끝이다 — 인자 따옴표는 공백 뒤에 온다.
ARG = re.compile(r"(?:\s*(?:$|[-'$/>);|&`]|\d>)|\s+\")")


def command_segment(rest):
    """mktemp 뒤 글에서 이 명령의 인자 부분만 — 괄호 짝을 세며 `)` · `;` · `|` · `&` · `` ` `` 에서 끊는다."""
    depth = 0
    for i, ch in enumerate(rest):
        if ch == "(":
            depth += 1
        elif ch == ")":
            if depth == 0:
                return rest[:i]
            depth -= 1
        elif ch in ";|&`" and depth == 0:
            return rest[:i]
    return rest


def find_bare_mktemp(text):
    """템플릿 없이(또는 -t 로) mktemp 를 부르는 줄 번호(1부터)를 낸다."""
    bad = []
    for no, line in enumerate(text.split("\n"), 1):
        for m in WORD.finditer(line):
            s, e = m.start(), m.end()
            if s > 0 and line[s - 1] == "`" and line[e:e + 1] == "`":
                continue  # 인라인 코드로 낱말만 가리킨 것(`mktemp`)
            if COMMENT.search(line[:s]):
                continue  # 셸 · 파이썬 주석
            if line[max(0, s - 2):s] == "\\(":
                continue  # 정규식 안의 글자(`\$\(mktemp`)
            rest = line[e:]
            if not ARG.match(rest):
                continue  # 낱말로 쓴 것
            seg = command_segment(rest)
            if "XXX" not in seg or re.search(r"(?:^|\s)-[a-zA-Z]*t(?:\s|$)", seg):
                bad.append(no)
                break
    return bad


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-s"], cwd=TOP, check=True,
                         stdout=subprocess.PIPE, universal_newlines=True).stdout
    for line in out.splitlines():
        meta, path = line.split("\t", 1)
        if meta.split()[0] == "120000":
            continue
        if (path.startswith(ROOTS) and path.endswith(SUFFIXES) and path != SELF
                and not path.endswith("CHANGELOG.md")):
            yield path


class MatcherTests(unittest.TestCase):
    CAUGHT = [
        'x="$(mktemp)"',
        'x="$(mktemp -d)"',
        'x=$(mktemp -d -t qg-x-XXXXXX)',
        'e="$(mktemp 2>/dev/null || printf /dev/null)"',
        'x=`mktemp -d`',
        'mktemp -d; echo',
        'x="$(mktemp -q -d)"',
        'x="$(mktemp -d -t a.XXXXXX)"',
        'ERRFILE=$(mktemp 2>/dev/null) || die "mktemp failed"',
        'x="$(mktemp -d)" || exit 1',
        'mktemp',
    ]
    PASSED = [
        'x="$(mktemp -d "${TMPDIR:-/tmp}/a.XXXXXX")"',
        'x="$(mktemp "$base/docreview-nofield-tmp.XXXXXX")"',
        '# mktemp -d 는 TMPDIR 를 무시한다',
        '`mktemp` 은 다음 셸이 재발견하지 못한다',
        'd = tempfile.mkdtemp()',
        'LIST="$(mktemp "${TMPDIR:-/tmp}/run-all.XXXXXX")" || exit 2',
        'tmp=$(mktemp "$(dirname "$f")/.qg-rows.XXXXXX") || die "x"',
        'for c in git python3 mktemp rm dirname; do',
        '{ echo "FAIL: mktemp"; exit 1; }',
        '  no "(e) mktemp 가 git 리포 안이다 — 잴 수 없다"',
        "re.match(r'\"?\\$\\(mktemp -d\\b', v)",
    ]

    def test_caught(self):
        for line in self.CAUGHT:
            self.assertEqual(find_bare_mktemp(line), [1], line)

    def test_passed(self):
        for line in self.PASSED:
            self.assertEqual(find_bare_mktemp(line), [], line)

    def test_line_numbers(self):
        self.assertEqual(find_bare_mktemp('ok\nx="$(mktemp)"\ny\nz=$(mktemp -d)\n'), [2, 4])

    def test_lock_file_excluded_by_name_only(self):
        """제외는 이 파일 이름 하나다 — 같은 예시를 다른 이름에 두면 잡힌다."""
        self.assertNotIn(SELF, list(tracked_files()))
        with open(os.path.join(TOP, SELF), encoding="utf-8") as fh:
            body = fh.read()
        self.assertTrue(find_bare_mktemp(body), "예시 문자열이 이 파일에서 잡히지 않는다 — 제외 셀이 공허하다")
        with tempfile.TemporaryDirectory() as d:
            other = os.path.join(d, "copy.py")
            with open(other, "w", encoding="utf-8") as fh:
                fh.write(body)
            with open(other, encoding="utf-8") as fh:
                self.assertTrue(find_bare_mktemp(fh.read()))


class RepoSweepTests(unittest.TestCase):
    def test_scope_not_empty(self):
        files = list(tracked_files())
        self.assertIn("tools/suite/run-all.sh", files)
        self.assertGreater(len(files), 100)

    def test_no_bare_mktemp(self):
        hits = []
        for path in tracked_files():
            with open(os.path.join(TOP, path), encoding="utf-8", errors="replace") as fh:
                for no in find_bare_mktemp(fh.read()):
                    hits.append("%s:%d" % (path, no))
        self.assertEqual(hits, [], "템플릿 없는 mktemp %d곳 — %s\n%s" % (len(hits), FIX, "\n".join(hits)))


if __name__ == "__main__":
    unittest.main()
