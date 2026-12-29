"""shared/diagram/map_check.py — 지도(`map.md`)의 목록 · 지문 · 그림의 값, 짚은 줄, 종료 코드, 찍은 파일의 바이트.

잡는 것은 그림이 목록과 다른 것이다. 지도가 코드와 다른 것은 여기서 보지 않는다.
표를 도는 확인은 `main` 을 같은 프로세스에서 부른다. 명령줄로 도는지는 한 번만 띄워 본다.
"""
import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SOURCE = REPO / "shared/diagram/map_check.py"
FORMAT = REPO / "plugins/north-star/skills/map/references/map-format.md"

sys.path[:0] = [str(HERE), str(SOURCE.parent)]
from diagram_tools import diagram_design, tools_with  # noqa: E402

spec = importlib.util.spec_from_file_location("map_check", str(SOURCE))
map_check = importlib.util.module_from_spec(spec)
sys.modules["map_check"] = map_check
spec.loader.exec_module(map_check)

MODULE_API_LINE = "- **수집기** · api · 있음 · FastAPI, Redis · services/api/ — 요청을 받는다 · 넘긴다\n"
GOOD = f"""# 지도

머리글.

## 구조

```mermaid
flowchart LR
  classDef planned stroke-dasharray: 8 4
  classDef open stroke-dasharray: 2 3

  web["웹 화면"]
  api["수집기"]
  notify["알림"]:::planned
  login["로그인"]:::open
  web -->|"요청"| api
  api -.->|"알림"| notify
  web -.-> login
```

## 모듈

- **웹 화면** · web · 있음 · Next.js · web/ — 사용자가 요청을 넣는다
{MODULE_API_LINE}- **알림** · notify · 앞으로 · — · — — 끝난 일을 알린다
- **로그인** · login · 안 정함 · — · — — 사용자를 확인한다

## 기술 스택

- 함께 쓰는 것: Docker
"""


def run(*argv):
    """(종료 코드, 표준 출력, 표준 오류)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = map_check.main([str(a) for a in argv])
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


def swap(text, old, new):
    """`old` 가 정확히 한 번 있을 때만 바꾼다. 아무것도 바꾸지 않은 변이가 통과하지 않게 한다."""
    if text.count(old) != 1:
        raise AssertionError(f"바꿀 글이 {text.count(old)}번 있다: {old!r}")
    return text.replace(old, new)


def points(out):
    return [line for line in out.splitlines() if line.startswith("  - ")]


BROKEN = (  # (이름, 바꿀 글, 바뀐 글, 짚은 줄에 있어야 할 글)
    ("모르는 줄", '  web -->|"요청"| api', '  web -->|"요청"| api\n  이건 모르는 줄', "이건 모르는 줄"),
    ("한 줄에 상자 둘", '  web["웹 화면"]', '  web["웹 화면"] x["엑스"]', 'x["엑스"]'),
    ("같은 id", '  web["웹 화면"]', '  web["웹 화면"]\n  web["다른 이름"]', 'web["다른 이름"]'),
    ("상자 줄 없는 연결", '  web -->|"요청"| api', '  web -->|"요청"| ghost', "ghost"),
    ("모듈의 이름", "- **웹 화면** · web", "- **웹화면2** · web", "웹화면2"),
    ("모듈의 상태", "· web · 있음 ·", "· web · 앞으로 ·", "web"),
    ("모듈 줄이 없음", MODULE_API_LINE, "", "api"),
    ("모듈 줄이 둘", MODULE_API_LINE, MODULE_API_LINE * 2, "api"),
    ("상자 없는 모듈", MODULE_API_LINE, MODULE_API_LINE + "- **유령** · ghost · 있음 · — · — — 없다\n", "ghost"),
    ("모듈 줄의 꼴", "· Next.js · web/ — 사용자가 요청을 넣는다", "· Next.js", "웹 화면"),
    ("모르는 상태", "· web · 있음 ·", "· web · 만드는 중 ·", "만드는 중"),
    ("실선이 앞으로에 닿음", '  api -.->|"알림"| notify', '  api -->|"알림"| notify', "notify"),
    ("실선이 안 정함에 닿음", "  web -.-> login", "  web --> login", "login"),
    ("감싸지 않은 이름", '  web["웹 화면"]', "  web[웹 화면]", "web[웹 화면]"),
    ("감싸지 않은 연결 글", '|"요청"|', "|요청|", "|요청|"),
    ("양쪽 화살표", '  web -->|"요청"| api', '  web <-->|"요청"| api', "<-->"),
    ("화살촉 없는 선", "  web -.-> login", "  web -.- login", "web -.- login"),
    ("한 줄에 연결 둘", "  web -.-> login", "  web -.-> login -.-> notify", "login -.-> notify"),
    ("classDef 가 없음", "  classDef open stroke-dasharray: 2 3\n", "", "classDef open"),
    ("classDef 값", "classDef planned stroke-dasharray: 8 4", "classDef planned stroke-dasharray: 5 5", "5 5"),
    ("이름 안의 가운뎃점", 'web["웹 화면"]', 'web["웹 · 화면"]', "웹 · 화면"),
    ("연결 글 안의 가운뎃점", '|"요청"|', '|"요청 · 응답"|', "요청 · 응답"),
    ("다른 표시", '["알림"]:::planned', '["알림"]:::hot', ":::hot"),
    ("머리줄이 없음", "flowchart LR\n", "", "flowchart"),
    ("대문자 id", '  web["웹 화면"]', '  Web["웹 화면"]', "Web"),
    ("구조 절이 없음", "## 구조", "## 짜임", "## 구조"),
    ("모듈 절이 없음", "## 모듈", "## 조각", "## 모듈"),
    ("블록이 없음", "```mermaid", "```text", "mermaid"),
)
RESERVED = ("map project click call href style class classdef linkstyle subgraph direction end graph flowchart "
            "interpolate").split()


class Listing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.md = Path(tmp.name) / "map.md"

    def check(self, text):
        self.md.write_text(text, encoding="utf-8")
        return run("check", self.md)

    def test_good_map(self):
        code, out, _ = self.check(GOOD)
        self.assertEqual((code, out.splitlines()), (0, ["목록: 바름", "지문: 없음", "그림: 그림 없음"]))

    def test_broken_lists_name_the_line(self):
        for name, old, new, needle in BROKEN:
            with self.subTest(name):
                code, out, _ = self.check(swap(GOOD, old, new))
                self.assertEqual(code, 1, out)
                self.assertIn("목록: 어긋남", out.splitlines())
                self.assertTrue([p for p in points(out) if needle in p], out)
                self.assertNotIn("지문:", out)
                self.assertNotIn("그림:", out)

    def test_reserved_ids(self):
        self.assertEqual(len(RESERVED), 15)
        for word in RESERVED:
            with self.subTest(word):
                text = GOOD.replace("  web", f"  {word}").replace("· web ·", f"· {word} ·")
                code, out, _ = self.check(text)
                self.assertEqual(code, 1, out)
                self.assertTrue([p for p in points(out) if f'{word}["웹 화면"]' in p], out)

    def test_what_the_list_says(self):
        listing = map_check.parse_map(GOOD).listing
        self.assertEqual([(b.id, b.name, b.stack, b.state) for b in listing.boxes], [
            ("web", "웹 화면", "Next.js", "built"), ("api", "수집기", "FastAPI, Redis", "built"),
            ("notify", "알림", "", "planned"), ("login", "로그인", "", "open")])
        self.assertEqual([(k.source, k.target, k.text, k.state) for k in listing.links], [
            ("web", "api", "요청", "built"), ("api", "notify", "알림", "planned"), ("web", "login", "", "planned")])

    def test_command_line_and_unreadable_file(self):
        self.md.write_text(GOOD, encoding="utf-8")
        done = subprocess.run([sys.executable, str(SOURCE), "check", str(self.md)],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        self.assertIn("목록: 바름", done.stdout.decode("utf-8"))
        self.assertEqual(run("check", self.md.with_name("없는 파일.md"))[0], 2)
        self.assertEqual(run("check")[0], 2)


class ListingThroughTheExtractor(unittest.TestCase):
    """`--diagram-design` 을 주면 추출기가 읽은 목록과도 견준다."""

    @classmethod
    def setUpClass(cls):
        cls.tools = diagram_design()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.md = self.folder / "map.md"

    def check(self, text, tools=None):
        self.md.write_text(text, encoding="utf-8")
        return run("check", self.md, "--diagram-design", tools or self.tools)

    def test_names_the_extractor_rewrites_still_match(self):
        text = GOOD.replace("웹 화면", "<T> A&amp;B _x_").replace('|"요청"|', '|"<T> & _x_"|')
        code, out, _ = self.check(text)
        self.assertEqual((code, out.splitlines()), (0, ["목록: 바름", "지문: 없음", "그림: 그림 없음"]))

    def test_too_many_boxes_are_told_not_refused(self):
        extra = "".join(f'  b{i}["상자 {i}"]\n' for i in range(6))
        rows = "".join(f"- **상자 {i}** · b{i} · 있음 · — · — — 하나\n" for i in range(6))
        text = swap(swap(GOOD, '  web -->|"요청"| api\n', extra + '  web -->|"요청"| api\n'),
                    MODULE_API_LINE, MODULE_API_LINE + rows)
        code, out, _ = self.check(text)
        self.assertEqual(code, 0, out)
        self.assertTrue([p for p in points(out) if "10" in p], out)

    def test_broken_list_is_the_same_with_the_extractor(self):
        code, out, _ = self.check(swap(GOOD, '  web["웹 화면"]', '  web["웹 화면"] x["엑스"]'))
        self.assertEqual((code, out.splitlines()[0]), (1, "목록: 어긋남"))
        self.assertNotIn("그림:", out)


class Fingerprint(unittest.TestCase):
    def test_changes_with_the_list(self):
        base = map_check.parse_map(GOOD).fingerprint
        self.assertRegex(base, r"\A[0-9a-f]{16}\Z")
        renamed = swap(swap(GOOD, 'web["웹 화면"]', 'web["웹 화번"]'), "**웹 화면**", "**웹 화번**")
        for name, text in (("이름", renamed), ("스택", swap(GOOD, "Next.js", "Nuxt")),
                           ("연결 글", swap(GOOD, '|"요청"|', '|"요쳥"|'))):
            with self.subTest(name):
                self.assertNotEqual(map_check.parse_map(text).fingerprint, base)

    def test_stays_with_everything_else(self):
        base = map_check.parse_map(GOOD).fingerprint
        for name, text in (("목록 밖의 글", swap(swap(GOOD, "머리글.", "다른 말."), "Docker", "Podman")),
                           ("줄 끝 공백", "\n".join(line + "  " for line in GOOD.split("\n"))),
                           ("CRLF", GOOD.replace("\n", "\r\n"))):
            with self.subTest(name):
                self.assertEqual(map_check.parse_map(text).fingerprint, base)


class Format(unittest.TestCase):
    def test_example_in_the_reference_is_a_good_map(self):
        text = FORMAT.read_text(encoding="utf-8")
        example = text.split("````markdown\n", 1)[1].split("\n````", 1)[0]
        states = {box.state for box in map_check.parse_map(example).listing.boxes}
        self.assertEqual(states, {"built", "planned", "open"})


if __name__ == "__main__":
    unittest.main()
