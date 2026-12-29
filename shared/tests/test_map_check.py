"""shared/diagram/map_check.py — 지도(`map.md`)의 목록 · 지문 · 그림의 값, 짚은 줄, 종료 코드, 찍은 파일의 바이트.

잡는 것은 그림이 목록과 다른 것이다. 지도가 코드와 다른 것은 여기서 보지 않는다.
표를 도는 확인은 `main` 을 같은 프로세스에서 부른다. 명령줄로 도는지는 한 번만 띄워 본다.
"""
import contextlib
import functools
import importlib.util
import io
import itertools
import os
import re
import resource
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SOURCE = REPO / "shared/diagram/map_check.py"
FORMAT = REPO / "plugins/north-star/skills/map/references/map-format.md"

sys.path[:0] = [str(HERE), str(SOURCE.parent)]
# import 문으로 부르면 test_copy_of_contract.sh 가 배포할 모듈로 센다. 이 도우미는 레포에서만 쓴다
diagram_tools = importlib.import_module("diagram_tools")
diagram_design, tools_with = diagram_tools.diagram_design, diagram_tools.tools_with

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


XHTML = "http://www.w3.org/1999/xhtml"
CACHED_LISTING = functools.lru_cache(maxsize=None)(map_check.read_listing)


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
    ("상자 줄 없는 출발점", '  web -->|"요청"| api', '  ghost -->|"요청"| api', "ghost"),
    ("모듈의 이름", "- **웹 화면** · web", "- **웹화면2** · web", "웹화면2"),
    ("모듈의 상태", "· web · 있음 ·", "· web · 앞으로 ·", "web"),
    ("모듈의 상태 · 안 정함과 앞으로", "· login · 안 정함 ·", "· login · 앞으로 ·", "login"),
    ("스택을 가운뎃점으로 이음", "· FastAPI, Redis ·", "· FastAPI · Redis ·", "FastAPI · Redis"),
    ("별표로 적은 모듈 줄", MODULE_API_LINE, MODULE_API_LINE + "* **유령** · ghost · 있음 · — · — — 없다\n", "ghost"),
    ("들여 쓴 모듈 줄", MODULE_API_LINE, MODULE_API_LINE + "  - **유령** · ghost · 있음 · — · — — 없다\n", "ghost"),
    *((f"다른 꼴로 적은 모듈 줄 {head!r}", MODULE_API_LINE, f"{MODULE_API_LINE}{head}**유령** · ghost · 있음 · — · — — 없다\n", "ghost")
      for head in ("1. ", "2) ", "-\t", "", "> - ")),
    ("칸을 나누지 않은 목록 줄", MODULE_API_LINE, MODULE_API_LINE + "1. 유령\n", "유령"),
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

    def test_long_broken_row_does_not_hang(self):
        """칸만 길게 이어진 줄. 멈추지 않는지를 봐야 해서 이 확인만 따로 띄운다."""
        self.md.write_text(swap(GOOD, MODULE_API_LINE, "- **a** · " + "x · " * 1000 + "\n"), encoding="utf-8")
        done = subprocess.run([sys.executable, str(SOURCE), "check", str(self.md)], timeout=20,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(done.returncode, 1)
        self.assertIn("목록: 어긋남", done.stdout.decode("utf-8"))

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


SAMPLE = HERE / "fixtures/diagram"
WEB_LINK = r'(<g data-from="web" data-to="login" data-state="planned">)'


def shape(attrs):
    """묶음 밖에 더 그릴 것. 연결을 그리기 앞자리에 넣는다."""
    return r'(<g data-from="web" data-to="login")', attrs + r"\1"


def css(rule):
    """페이지의 CSS 끝에 더할 규칙."""
    return "(</style>)", rule + r"\1"


def on_name(attrs):
    """로그인 상자의 이름 글에 더할 속성."""
    return r'(<text )(data-part="name"[^>]*>로그인)', rf"\1{attrs} \2"


def link_stroke(value):
    """처리 작업자 → 저장소 연결의 선 색."""
    return r'(M 608,176 V 304"[^>]*?) stroke="[^"]*"', rf'\1 stroke="{value}"'


def name_fill(value):
    """로그인 상자의 이름 글의 색."""
    return r'(<text data-part="name"[^>]*?) fill="[^"]*"([^>]*>로그인)', rf'\1 fill="{value}"\2'


def name_as(markup):
    """로그인 상자의 이름을 감싼 꼴."""
    return ">로그인<", f">{markup}<"


# (이름, 찾을 정규식, 바꿀 글, 짚은 줄에 있어야 할 글). 정규식은 HTML 과 SVG 에서 저마다 정확히 한 번 맞아야 한다
DIFFERENT = (
    ("상자 빼기", r'(?s)<g data-object-id="login".*?</g>', "", "login"),
    ("상자 더하기", r'(?s)(<g data-object-id=")login(".*?</g>)',
     r'\1login\2<g data-object-id="extra" data-state="built"><rect data-part="border" x="800" y="304" width="128" '
     r'height="64" stroke="#000"/><text data-part="name" x="1" y="1">더</text></g>', "extra"),
    ("연결 빼기", r'(?s)<g data-from="api" data-to="store".*?</g>', "", "api → store"),
    ("연결 더하기", r'(?s)(<g data-from="worker" data-to="store".*?</g>)', r"\1\1", "worker → store"),
    ("겹친 연결 가운데 하나 빼기", r'(?s)<g data-from="web" data-to="api" data-state="built">(?:(?!</g>).)*상태를 묻는다.*?</g>',
     "", "상태를 묻는다"),
    ("상자 이름", ">저장소<", ">저장고<", "store"),
    ("이름에 이어 적은 CDATA", *name_as("로그인<![CDATA[ 유령]]>"), "유령"),
    ("스택", ">PostgreSQL<", ">MySQL<", "store"),
    ("없는 스택을 적음", r'(>로그인</text>)', r'\1<text data-part="stack" x="1" y="1">Auth0</text>', "login"),
    ("상자의 다른 글", r'(>로그인</text>)', r'\1<text x="1" y="1">SERVICE</text>', "login"),
    ("연결 글", ">조회한다<", ">조회했다<", "api → store"),
    ("대문자로 바꾼 글", ">sendWebhook 요청<", ">SENDWEBHOOK 요청<", "web → api"),
    ("from 과 to 를 바꿈", 'data-from="worker" data-to="store"', 'data-from="store" data-to="worker"', "store → worker"),
    ("선만 거꾸로", "M 608,176 V 304", "M 608,304 V 176", "worker → store"),
    ("다른 상자에 닿음", "M 608,176 V 304", "M 608,176 H 800", "worker → store"),
    ("허공에서 끝남", "M 608,176 V 304", "M 608,176 V 240", "worker → store"),
    ("화살촉을 뗌", r'(M 608,176 V 304"[^>]*?) marker-end="[^"]*"', r"\1", "worker → store"),
    ("없는 화살촉을 가리킴", r'(M 608,176 V 304"[^>]*? marker-end=)"[^"]*"', r'\1"url(#none)"', "worker → store"),
    ("양쪽에 화살촉", r'(M 608,176 V 304"[^>]*?) marker-end="([^"]*)"', r'\1 marker-end="\2" marker-start="\2"',
     "worker → store"),
    ("상자의 data-state 만", 'data-object-id="notify" data-state="planned"', 'data-object-id="notify" data-state="built"',
     "notify"),
    ("연결의 data-state 만", WEB_LINK, '<g data-from="web" data-to="login" data-state="built">', "web → login"),
    ("모르는 data-state", 'data-object-id="notify" data-state="planned"', 'data-object-id="notify" data-state="soon"',
     "notify"),
    ("앞으로의 테두리를 실선으로", r'(<rect data-part="border" x="800"[^>]*?) stroke-dasharray="8 4"', r"\1", "notify"),
    ("상자의 점선을 다른 값으로", r'(<rect data-part="border" x="800"[^>]*?) stroke-dasharray="8 4"',
     r'\1 stroke-dasharray="4 3"', "notify"),
    ("앞으로의 연결을 실선으로", r'(M 96,176 V 304"[^>]*?) stroke-dasharray="5 4"', r"\1", "web → login"),
    ("묶음 밖의 글", *shape('<text x="700" y="300">남은 글</text>'), "남은 글"),
    ("묶음 밖의 상자", *shape('<rect x="800" y="304" width="60" height="40" stroke="#000"/>'), "800,304"),
    ("자리를 안 적은 상자", *shape('<rect width="200" height="80" stroke="#000"/>'), "0,0"),
    ("한쪽 자리를 안 적은 화살표", *shape('<line y1="300" x2="500" y2="300" stroke="#000" marker-end="url(#a)"/>'), "0,300"),
    ("묶음 밖의 화살표", *shape('<path d="M 416,300 H 500" stroke="#000" marker-end="url(#a)"/>'), "M 416,300 H 500"),
    ("테두리 둘", r'(<text data-part="name"[^>]*>저장소<)',
     r'<rect x="548" y="308" width="120" height="56" stroke="#000" fill="none"/>\1', "store"),
    ("선 둘", r'(<path d="M 608,176 V 304")', r'<path d="M 620,176 V 304" stroke="#000"/>\1', "worker → store"),
    ("범례의 선이 상자에 닿음", "M 400,434 H 440", "M 96,434 V 368", "범례"),
    ("이름이 다른 상자 안에 보임", 'data-part="name" x="96" y="340"', 'data-part="name" x="608" y="334"', "login"),
    ("상자가 그림 밖으로 잘림", 'viewBox="0 0 960 464"', 'viewBox="0 0 960 290"', "store"),
    ("연결 글이 그림 밖에 있음", r'x="\d+" y="\d+"([^>]*>조회한다<)', r'x="2000" y="10"\1', "api → store"),
    ("글의 차례가 바뀌어 보임", ">조회한다<", ">조<tspan>한다</tspan>회<", "조한다회"),
    ("이름을 dy 로 테두리 밖에 둠", *on_name('dy="60"'), "login"),
    ("나눈 줄이 dy 로 테두리를 넘음", ">PostgreSQL<", '>Postgre<tspan dy="16">S</tspan><tspan dy="16">QL</tspan><', "QL"),
    ("같은 id 의 상자 둘", r'(?s)(<g data-object-id="login".*?</g>)', r"\1\1", "2개"),
    ("상자 묶음 안의 화살표", r'(>로그인</text>)', r'\1<path d="M 40,310 H 90" stroke="#000" marker-end="url(#a)"/>', "login"),
    ("연결 묶음 안의 테두리", r'(<path d="M 608,176 V 304")',
     r'<rect x="700" y="220" width="80" height="40" stroke="#000" fill="none"/>\1', "worker → store"),
    ("상자를 범례에 숨김", r'(<g data-part="legend">)', r'\1<g data-object-id="ghost" data-state="built"></g>', "ghost"),
)
UNREADABLE = (  # 그림의 꼴 때문에 읽지 않는 것
    ("상자 묶음의 transform", 'data-object-id="login"', 'transform="translate(4 0)" data-object-id="login"', "transform"),
    ("조상의 transform", r'(?s)(<g data-object-id="login".*?</g>)', r'<g transform="scale(2)">\1</g>', "transform"),
    ("묶음 안의 class", r'(<text )(data-part="name"[^>]*>로그인)', r'\1class="n" \2', "class"),
    ("묶음 안의 style", r'(<text )(data-part="name"[^>]*>로그인)', r'\1style="fill:red" \2', "style"),
    ("조상의 style", r'(?s)(<g data-object-id="login".*?</g>)', r'<g style="display:none">\1</g>', "style"),
    ("CSS 로 정한 점선", r"(</style>)", r'[data-state="planned"] path { stroke-dasharray: 5 4 }\1', "stroke-dasharray"),
    ("CSS 로 대문자", r"(</style>)", r"svg text { text-transform: uppercase }\1", "text-transform"),
    ("CSS 로 숨김", r"(</style>)", r"@media screen { g > rect { display: none } }\1", "display"),
    ("opacity", r'(<text )(data-part="name"[^>]*>로그인)', r'\1opacity="0" \2', "opacity"),
    ("fill-opacity", r'(<text )(data-part="name"[^>]*>로그인)', r'\1fill-opacity="0" \2', "fill-opacity"),
    ("display", r'(<text )(data-part="name"[^>]*>로그인)', r'\1display="none" \2', "display"),
    ("visibility", 'data-object-id="login"', 'visibility="hidden" data-object-id="login"', "visibility"),
    ("보이지 않는 선", *link_stroke("none"), "stroke"),
    *((f"선의 색 {value}", *link_stroke(value), "stroke") for value in ("var(--nope)", "bogus", "url(#nope)", "rgb(1.1.1,.,.)", "rgba(1,2,3,1.)")),
    ("테두리의 색", r'(<rect data-part="border" x="800"[^>]*?) stroke="[^"]*"', r'\1 stroke="var(--nope)"', "stroke"),
    *((f"글의 색 {value}", *name_fill(value), "fill") for value in ("rgba(0,0,0,0)", "rgba(0, 0, 0, 0.0)", "#0000", "#2d314200")),
    ("테두리를 닫지 않음", r'(<rect data-part="border" x="800"[^>]*?)/>', r"\1>", ""),
    ("테두리 안에 든 글", r'(?s)(<rect data-part="border" x="800"[^>]*?)/>(.*?)</g>', r"\1>\2</rect></g>", "rect"),
    ("연결 글 뒤의 rect 안에 든 글", r'(<rect x="424" y="312"[^>]*?)/>(\s*<text[^>]*>조회한다</text>)', r"\1>\2</rect>", "rect"),
    ("desc 안의 상자", r'(?s)(<g data-object-id="login".*?</g>)', r"<desc>\1</desc>", "desc"),
    ("모르는 요소", r'(>로그인</text>)', r'\1<circle cx="1" cy="1" r="1"/>', "circle"),
    ("visibility=collapse", *on_name('visibility="collapse"'), "visibility"),
    ("크기 0 글자", r'(<text data-part="name"[^>]*?) font-size="12"([^>]*>로그인)', r'\1 font-size="0.0"\2', "font-size"),
    ("칠이 없는 글", *name_fill("none"), "fill"),
    ("칠이 없는 tspan", *name_as('<tspan fill="none">로그인</tspan>'), "fill"),
    ("투명한 tspan", *name_as('<tspan fill="transparent">로그인</tspan>'), "fill"),
    ("투명한 테두리", r'(<rect data-part="border" x="800"[^>]*?) stroke-width="1.2"', r'\1 stroke-opacity="0"', "stroke-opacity"),
    ("빈 stroke", *link_stroke(""), "stroke"),
    ("굵기 0 인 선", r'(M 608,176 V 304"[^>]*?) stroke-width="1.2"', r'\1 stroke-width="0.0"', "stroke-width"),
    ("상자 묶음의 clip-path", 'data-object-id="login"', 'clip-path="url(#none)" data-object-id="login"', "clip-path"),
    ("조상의 mask", r'(?s)(<g data-object-id="login".*?</g>)', r'<g mask="url(#none)">\1</g>', "mask"),
    ("수가 아닌 dy", *on_name('dy="1.2em"'), "dy"),
    ("수가 아닌 점선", r'(<rect data-part="border" x="800"[^>]*?) stroke-dasharray="8 4"', r'\1 stroke-dasharray="8% 4"',
     "stroke-dasharray"),
    ("CSS 의 상자 크기", *css("svg g rect { width: 5px }"), "width"),
    ("CSS 의 글자 크기", *css("text { font-size: 0 }"), "font-size"),
    ("CSS 의 font", *css("svg text { font: 0/0 a }"), "font"),
    ("CSS 의 :not", *css("svg rect:not(.mask) { stroke-dasharray: 5 4 }"), "stroke-dasharray"),
    ("CSS 의 :nth-child", *css("svg path:nth-child(2n + 1) { stroke-dasharray: 5 4 }"), "stroke-dasharray"),
    ("속성만 적은 선택자", *css('[data-part="name"] { display: none }'), "display"),
    ("속성으로 끝나는 선택자", *css('svg [data-part="border"] { width: 5px }'), "width"),
    ("CSS 의 :is", *css("svg :is(.a, *) { display: none }"), "display"),
    ("겹쳐 적은 CSS", *css("svg { rect { margin: 0 } opacity: 0; }"), "opacity"),
    ("CSS 로 그림을 숨김", *css("@media screen { svg { display: none } }"), "display"),
    ("바깥 svg 의 style", "<svg ", '<svg style="visibility: hidden" ', "visibility"),
    ("묶음 밖의 polyline 화살표", *shape('<polyline points="416,300 500,300" stroke="#000" marker-end="url(#a)"/>'), "polyline"),
    ("묶음 밖에서 물려받은 stroke", *shape('<g stroke="#000"><rect x="720" y="300" width="128" height="64"/></g>'), "stroke"),
    ("묶음 밖의 style", *shape('<rect style="stroke:#000" x="720" y="300" width="128" height="64"/>'), "style"),
    ("묶음 밖의 class", *shape('<path class="spoke" d="M 416,300 H 500" stroke="#000" marker-end="url(#a)"/>'), "class"),
    ("묶음 밖의 transform", *shape('<path transform="rotate(0)" d="M 416,300 H 500" stroke="#000" marker-end="url(#a)"/>'),
     "transform"),
    ("viewBox 가 없음", ' viewBox="0 0 960 464"', "", "viewBox"),
    ("바깥 svg 둘", r"(</svg>)", r'\1<svg viewBox="0 0 1 1"></svg>', "svg"),
)
SAME = (  # 달라 보여도 같은 그림이다
    ("배경 rect", *shape('<rect x="0" y="90" width="960" height="300" fill="#eeeeee"/>')),
    ("글의 줄바꿈 자리", ">조회한다<", "><tspan>조회</tspan>\n<tspan>한다</tspan><"),
    ("글의 자리를 tspan 에 적음", r'(<text data-part="name") x="608" y="334"([^>]*>)저장소<',
     r'\1\2<tspan x="608" y="334">저장소</tspan><'),
    ("글 가운데의 tspan", ">PostgreSQL<", '>Postgre<tspan font-weight="600">S</tspan>QL<'),
    ("dy 로 나눈 줄", ">PostgreSQL<", '>Postgre<tspan x="608" dy="10">SQL</tspan><'),
    ("쉼표로 적은 점선", r'(<rect data-part="border" x="800"[^>]*?) stroke-dasharray="8 4"', r'\1 stroke-dasharray="8,4"'),
    ("12px 안의 틈", "M 608,176 V 304", "M 608,176 V 294"),
    ("상관없는 CSS", r"(</style>)", r"svg { display: block } .note { opacity: 0 } h1 { fill: red } p::before { opacity: 0 }\1"),
    ("다른 요소의 CSS", *css(".card:not(.x) { opacity: 0 } #none { display: none } @keyframes k { 50% { opacity: 0 } }")),
    ("두 줄로 나눈 CSS 값", *css("body { font-family: a,\\n sans-serif; margin: 0\\n auto }")),
    ("바깥 svg 의 속성으로 적은 선택자", *css('svg[role="img"] { width: 100% }')),
    ("감싼 요소의 상관없는 style", r"<svg ", '<svg style="max-width: 100%" '),
    *((f"글의 색 {value}", *name_fill(value)) for value in ("#234", "#2348", "#2D3142cc", "rgb(45,49,66)", "rgba(45, 49, 66, 0.5)")),
    ("테두리에 단 title", r'(<rect data-part="border" x="800"[^>]*?)/>', r"\1><title>알림 상자</title></rect>"),
    ("화살촉 없는 장식 선", *shape('<line x1="0" y1="80" x2="960" y2="80" stroke="#ccc"/>')),
)


class Drawing(unittest.TestCase):
    """표본의 그림을 하나씩 망가뜨린다. 추출기는 목록이 같은 동안 한 번만 띄운다."""

    @classmethod
    def setUpClass(cls):
        cls.tools = diagram_design()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "표본"
        shutil.copytree(SAMPLE, self.folder)
        self.md = self.folder / "map.md"
        self.files = [self.folder / "diagrams/map.html", self.folder / "diagrams/map.svg"]
        once = mock.patch.object(map_check, "read_listing", CACHED_LISTING)
        once.start()
        self.addCleanup(once.stop)

    def check(self, tools=None):
        return run("check", self.md, "--diagram-design", tools or self.tools)

    def each_file(self, cases, verify):
        """변이를 HTML 과 SVG 에 하나씩 넣고 `verify(파일, 짚을 글, 종료 코드, 출력)` 을 부른다."""
        for name, old, new, *needle in cases:
            for path in self.files:
                original = path.read_bytes()
                changed, count = re.subn(old, new, original.decode("utf-8"))
                with self.subTest(name, file=path.name):
                    self.assertEqual(count, 1, "변이가 한 번 들어가야 한다")
                    self.assertNotEqual(changed.encode("utf-8"), original)
                    path.write_bytes(changed.encode("utf-8"))
                    verify(path, needle, *self.check()[:2])
                path.write_bytes(original)

    def test_sample_is_the_same(self):
        code, out, _ = self.check()
        self.assertEqual((code, out.splitlines()), (0, ["목록: 바름", "지문: 없음", "그림: 같음"]))

    def test_every_difference_is_named(self):
        def verify(path, needle, code, out):
            self.assertEqual((code, out.splitlines()[2]), (0, "그림: 다름"), out)
            self.assertTrue([p for p in points(out) if path.name in p and needle[0] in p], out)
        self.each_file(DIFFERENT, verify)

    def test_shapes_we_do_not_read(self):
        def verify(path, needle, code, out):
            self.assertEqual((code, out.splitlines()[2]), (1, "그림: 견주지 못함"), out)
            self.assertTrue([p for p in points(out)
                             if path.name in p and "그림의 꼴을 읽지 못함" in p and needle[0] in p], out)
        self.each_file(UNREADABLE, verify)

    def test_harmless_changes_stay_the_same(self):
        def verify(path, needle, code, out):
            self.assertEqual((code, out.splitlines()[2]), (0, "그림: 같음"), out)
        self.each_file(SAME, verify)

    def test_svg_that_does_not_open(self):
        """이미지로 실은 SVG 는 XML 로 열린다. 열리지 않으면 깨진 그림으로 보인다. 열려도 읽지 않는 것이 든 파일도 여기서 본다."""
        path = self.files[1]
        original = path.read_text(encoding="utf-8")
        for name, old, new in (
                ("그대로 적은 &", ">있는 연결<", ">있는 & 연결<"), ("HTML 에만 있는 엔티티", ">있는 연결<", ">있는&nbsp;연결<"),
                ("잘린 파일", "</svg>", ""), ("뒤에 남은 태그", "</svg>", "</svg></g>"),
                ("같은 속성 둘", "<svg ", '<svg role="img" '), ("이름공간이 없음", ' xmlns="http://www.w3.org/2000/svg"', ""),
                ("이름공간의 머리글", "<svg ", '<x:svg xmlns:x="http://www.w3.org/2000/svg" '),
                ("다른 이름공간의 상자", 'data-object-id="login"', 'xmlns="urn:x" data-object-id="login"'),
                ("defs 안의 XHTML style", "<defs>", f'<defs><style xmlns="{XHTML}">text{{display:none}}</style>'),
                ("머리글을 붙인 XHTML style", "<defs>", f'<defs><h:style xmlns:h="{XHTML}">text{{display:none}}</h:style>'),
                ("처리 명령으로 부른 CSS", "<svg ",
                 '<?xml-stylesheet type="text/css" href="data:text/css,text%7Bdisplay:none%7D"?><svg '),
                ("겹친 엔티티", "<svg ", '<!DOCTYPE svg [<!ENTITY a "xy"><!ENTITY b "&a;&a;">]><svg ')):
            with self.subTest(name):
                changed = swap(original, old, new)
                path.write_text(changed.replace("</svg>", "</x:svg>") if "<x:svg" in changed else changed, encoding="utf-8")
                code, out, err = run("stamp", self.md, "--diagram-design", self.tools)
                self.assertEqual((code, out.splitlines()[2]), (1, "그림: 견주지 못함"), out + err)
                self.assertTrue([p for p in points(out) if "map.svg" in p and "그림의 꼴을 읽지 못함" in p], out)

    def test_html_is_read_as_html(self):
        """XML 이 아니어도 HTML 에서는 그대로 그려지는 것."""
        path = self.files[0]
        original = path.read_text(encoding="utf-8")
        for name, old, new in (("엔티티", ">있는 연결<", ">있는&nbsp;연결<"), ("값이 없는 속성", "<svg ", "<svg data-plan "),
                               ("주석 안의 --", '<g data-part="legend">', '<!-- web -- api --><g data-part="legend">'),
                               ("그림 밖의 짝 없는 끝 태그", '<div class="frame">', '</p><div class="frame">')):
            with self.subTest(name):
                path.write_text(swap(original, old, new), encoding="utf-8")
                code, out, _ = self.check()
                self.assertEqual((code, out.splitlines()[2]), (0, "그림: 같음"), out)

    def test_html_that_loses_the_drawing(self):
        """브라우저에서는 그 자리부터 그림이 사라지는 HTML."""
        path = self.files[0]
        original = path.read_text(encoding="utf-8")
        box = '<g data-object-id="login"'
        for name, broken, source in (
                ("짝 없는 끝 태그", "</p>", original), ("닫지 않은 주석", "<!-- login ->", original),
                ("빈칸을 두고 닫은 주석과 뒤의 바른 주석", "<!-- login -- >", swap(original, "</svg>", "<!-- 끝 --></svg>"))):
            with self.subTest(name):
                path.write_text(swap(source, box, broken + box), encoding="utf-8")
                code, out, _ = self.check()
                self.assertEqual((code, out.splitlines()[2]), (1, "그림: 견주지 못함"), out)
                self.assertTrue([p for p in points(out) if path.name in p and "그림의 꼴을 읽지 못함" in p], out)

    def test_names_with_markup_characters(self):
        self.md.write_text(self.md.read_text(encoding="utf-8").replace("저장소", "<T> A&B _x_"), encoding="utf-8")
        for path in self.files:
            path.write_text(swap(path.read_text(encoding="utf-8"), ">저장소<", ">&lt;T&gt; A&amp;B _x_<"), encoding="utf-8")
        code, out, _ = self.check()
        self.assertEqual((code, out.splitlines()[2]), (0, "그림: 같음"), out)

    def test_only_what_is_wrong_is_named(self):
        """한 군데가 틀렸을 때 멀쩡한 곳을 함께 짚지 않는다."""
        path = self.files[1]
        path.write_text(swap(path.read_text(encoding="utf-8"), '<g data-part="legend">',
                             '<g data-part="legend"><g data-object-id="ghost" data-state="built"></g>'), encoding="utf-8")
        found = points(self.check()[1])
        self.assertTrue(found)
        self.assertEqual([p for p in found if "ghost" not in p], [])

    def test_page_that_hides_the_drawing(self):
        """HTML 에서 그림을 감싼 요소가 그림을 숨긴다."""
        path = self.files[0]
        original = path.read_text(encoding="utf-8")
        for name, old, new, needle in (
                ("hidden", '<div class="frame">', '<div class="frame" hidden>', "hidden"),
                ("모르는 요소", '<div class="frame">', '<details class="frame">', "details"),
                ("body 의 CSS", "</style>", "body { visibility: hidden }</style>", "visibility"),
                ("감싼 칸의 높이", "</style>", ".frame { height: 0; overflow: hidden }</style>", "height")):
            with self.subTest(name):
                path.write_text(swap(original, old, new), encoding="utf-8")
                code, out, _ = self.check()
                self.assertEqual((code, out.splitlines()[2]), (1, "그림: 견주지 못함"), out)
                self.assertTrue([p for p in points(out) if needle in p], out)

    def test_planned_box_that_was_built(self):
        """목록에서는 「있음」 이 됐는데 「앞으로」 로 그린 옛 그림이 남았다."""
        text = self.md.read_text(encoding="utf-8")
        text = swap(swap(text, ":::planned", ""), "· notify · 앞으로 ·", "· notify · 있음 ·")
        self.md.write_text(text, encoding="utf-8")
        code, out, _ = self.check()
        self.assertEqual((code, out.splitlines()[2]), (0, "그림: 다름"), out)
        self.assertTrue([p for p in points(out) if "notify" in p and "상태" in p], out)

    def test_module_file_finds_its_drawing(self):
        inner = self.folder / "modules/store.md"
        inner.parent.mkdir()
        shutil.copy(self.md, inner)
        for path in self.files:
            shutil.copy(path, path.with_name("store" + path.suffix))
            path.unlink()
        code, out, _ = run("check", inner, "--diagram-design", self.tools)
        self.assertEqual((code, out.splitlines()[2]), (0, "그림: 같음"), out)

    def test_changed_list_makes_the_old_drawing_different(self):
        self.md.write_text(self.md.read_text(encoding="utf-8").replace("PostgreSQL", "MySQL"), encoding="utf-8")
        code, out, _ = self.check()
        self.assertEqual((code, out.splitlines()[2]), (0, "그림: 다름"), out)

    def test_undecodable_file_keeps_the_other_values(self):
        for path in self.files:
            with self.subTest(path.name):
                original = path.read_bytes()
                path.write_bytes(original + b"\xff")
                code, out, _ = self.check()
                self.assertEqual((code, out.splitlines()[:3]), (1, ["목록: 바름", "지문: 없음", "그림: 견주지 못함"]), out)
                self.assertTrue([p for p in points(out) if path.name in p], out)
                path.write_bytes(original)

    def test_missing_file(self):
        self.files[1].unlink()
        self.assertIn("그림: 그림 없음", self.check()[1].splitlines())

    def test_without_the_folder_nothing_is_compared(self):
        code, out, _ = run("check", self.md)
        self.assertEqual((code, out.splitlines()), (0, ["목록: 바름", "지문: 없음", "그림: 안 견줌"]))

    def broken_tool(self, name, body, needle="추출기나 검사기를 읽지 못함"):
        with tempfile.TemporaryDirectory() as tmp:
            code, out, err = self.check(tools_with(tmp, name, body, real=self.tools))
        self.assertEqual((code, out.splitlines()[2]), (1, "그림: 견주지 못함"), out)
        self.assertTrue([p for p in points(out) if needle in p], out)
        self.assertNotIn("Traceback", out + err)

    def test_tools_that_changed(self):
        for name, body in (("파일이 없음", None), ("함수 이름이 바뀜", "def stroked_nodes(s): return []\ndef end_node(x, y, n): pass\n"),
                           ("읽다가 죽음", "raise RuntimeError('깨짐')\n"), ("인자가 바뀜",
                           "def connectors(a, b): return []\ndef stroked_nodes(a, b): return []\ndef end_node(a): pass\n")):
            with self.subTest(name):
                self.broken_tool("verify_geometry.py", body)
        with self.subTest("추출기의 출력이 깨짐"):
            self.broken_tool("mermaid_extract.py", "print('{')\n")

    def test_extractor_reads_something_else(self):
        body = """import json, runpy, sys, io, contextlib
out = io.StringIO()
with contextlib.redirect_stdout(out):
    try:
        runpy.run_path(%r, run_name="__main__")
    except SystemExit:
        pass
data = json.loads(out.getvalue())
for diagram in data["diagrams"]:
    diagram["edges"] = [dict(e, style="solid") for e in diagram["edges"]]
print(json.dumps(data))
""" % str(self.tools / "scripts/mermaid_extract.py")
        self.broken_tool("mermaid_extract.py", body, needle="목록을 읽지 못함")


class Stamp(unittest.TestCase):
    """한글과 공백이 든 폴더에서 찍는다."""

    @classmethod
    def setUpClass(cls):
        cls.tools = diagram_design()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name) / "가 나/repo"
        shutil.copytree(SAMPLE, folder)
        self.md = folder / "map.md"
        self.html, self.svg = folder / "diagrams/map.html", folder / "diagrams/map.svg"
        once = mock.patch.object(map_check, "read_listing", CACHED_LISTING)
        once.start()
        self.addCleanup(once.stop)

    def stamp(self):
        return run("stamp", self.md, "--diagram-design", self.tools)

    def values(self):
        return run("check", self.md, "--diagram-design", self.tools)[1].splitlines()[:3]

    def edit(self, path, old, new):
        path.write_bytes(swap(path.read_bytes().decode("utf-8"), old, new).encode("utf-8"))

    def test_stamps_a_matching_drawing_once(self):
        before = self.html.read_bytes(), self.svg.read_bytes()
        code, out, _ = self.stamp()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.values(), ["목록: 바름", "지문: 같음", "그림: 같음"])
        first = self.html.read_bytes(), self.svg.read_bytes()
        mark = ' data-devbrew-source="%s"' % map_check.parse_map(self.md.read_text(encoding="utf-8")).fingerprint
        self.assertEqual(tuple(b.decode("utf-8").replace(mark, "", 1).encode("utf-8") for b in first), before)
        self.assertEqual(self.stamp()[0], 0)
        self.assertEqual((self.html.read_bytes(), self.svg.read_bytes()), first)

    def test_one_bad_file_leaves_both_alone(self):
        for path in (self.html, self.svg):
            with self.subTest(path.name):
                original = path.read_bytes()
                self.edit(path, ">저장소<", ">저장고<")
                before = self.html.read_bytes(), self.svg.read_bytes()
                code, out, _ = self.stamp()
                self.assertEqual((code, out.splitlines()[1:3]), (1, ["지문: 없음", "그림: 다름"]), out)
                self.assertEqual((self.html.read_bytes(), self.svg.read_bytes()), before)
                path.write_bytes(original)

    def test_one_stale_stamp_is_stale(self):
        self.assertEqual(self.stamp()[0], 0)
        mark = map_check.parse_map(self.md.read_text(encoding="utf-8")).fingerprint
        for path in (self.html, self.svg):
            with self.subTest(path.name):
                original = path.read_bytes()
                self.edit(path, mark, "0123456789abcdef")
                self.assertEqual(self.values()[1:], ["지문: 낡음", "그림: 같음"])
                path.write_bytes(original)

    def test_old_stamp_without_quotes_is_replaced(self):
        for old in ("data-devbrew-source=old", "data-devbrew-source"):
            with self.subTest(old):
                original = self.html.read_bytes()
                self.edit(self.html, "<svg ", f"<svg {old} ")
                self.assertEqual(self.stamp()[0], 0)
                self.assertEqual(self.values()[1:], ["지문: 같음", "그림: 같음"])
                self.html.write_bytes(original)

    def test_failed_write_leaves_both_alone(self):
        before = self.html.read_bytes(), self.svg.read_bytes()
        self.svg.chmod(0o444)
        self.addCleanup(self.svg.chmod, 0o644)
        code, _, err = self.stamp()
        self.assertEqual(code, 2)
        self.assertIn("map.svg", err)
        self.assertEqual((self.html.read_bytes(), self.svg.read_bytes()), before)

    def drawings(self):
        """그림 폴더에 있는 파일마다 바이트와 권한. 남은 임시 파일도 보인다."""
        return {path.name: (path.is_file() and path.read_bytes(), path.stat().st_mode) for path in self.html.parent.iterdir()}

    def test_disk_that_fills_up_leaves_both_alone(self):
        """쓰다가 멈춘다. 파일 하나가 커질 수 있는 크기를 두 그림보다 작게 둔다."""
        before = self.drawings()
        soft, hard = resource.getrlimit(resource.RLIMIT_FSIZE)
        resource.setrlimit(resource.RLIMIT_FSIZE, (6000, hard))
        try:
            code, _, err = self.stamp()
        finally:
            resource.setrlimit(resource.RLIMIT_FSIZE, (soft, hard))
        self.assertEqual(code, 2)
        self.assertTrue(err)
        self.assertEqual(self.drawings(), before)

    def test_second_file_that_cannot_be_replaced(self):
        """첫 파일을 바꾼 뒤 둘째에서 막힌다. 되돌리기까지 막히면 어느 파일이 바뀐 채인지 알린다."""
        before = self.drawings()
        real = os.replace
        for name, refused, changed in (("되돌린다", {2}, []), ("되돌리지 못한다", {2, 3}, ["map.html"])):
            with self.subTest(name):
                count = itertools.count(1)

                def replace(old, new):
                    if next(count) in refused:
                        raise PermissionError(1, "막힘", str(new))
                    real(old, new)
                with mock.patch.object(os, "replace", replace):
                    code, _, err = self.stamp()
                self.assertEqual(code, 2)
                after = self.drawings()
                self.assertEqual([one for one in after if after[one] != before.get(one)], changed)
                self.assertEqual([line for line in err.splitlines() if "map.html" in line] != [], bool(changed), err)

    def test_file_mode_is_kept(self):
        self.html.chmod(0o640)
        self.svg.chmod(0o664)
        self.assertEqual(self.stamp()[0], 0)
        self.assertEqual([path.stat().st_mode & 0o777 for path in (self.html, self.svg)], [0o640, 0o664])

    def test_missing_drawing_is_not_stamped(self):
        self.svg.unlink()
        before = self.html.read_bytes()
        self.assertEqual(self.stamp()[0], 1)
        self.assertEqual(self.html.read_bytes(), before)

    def test_changed_list_is_stale(self):
        self.assertEqual(self.stamp()[0], 0)
        original = self.md.read_bytes()
        for name, old, new, value in (("이름", None, None, "낡음"), ("스택", "PostgreSQL", "MySQL", "낡음"),
                                      ("목록 밖의 글", "하나씩 망가뜨려 본다", "하나씩 바꿔 본다", "같음")):
            with self.subTest(name):
                if old:
                    self.edit(self.md, old, new)
                else:
                    self.md.write_bytes(original.decode("utf-8").replace("저장소", "저장고").encode("utf-8"))
                self.assertEqual(self.values()[1], f"지문: {value}")
                self.assertEqual(run("check", self.md)[1].splitlines()[1:3], [f"지문: {value}", "그림: 안 견줌"])
            self.md.write_bytes(original)

    def test_redrawn_after_a_change_can_be_stamped_again(self):
        self.assertEqual(self.stamp()[0], 0)
        for path in (self.md, self.html, self.svg):
            self.edit(path, "PostgreSQL", "MySQL")
        self.assertEqual(self.values()[1:], ["지문: 낡음", "그림: 같음"])
        self.assertEqual(self.stamp()[0], 0)
        self.assertEqual(self.values()[1:], ["지문: 같음", "그림: 같음"])
        self.assertEqual(self.svg.read_text(encoding="utf-8").count("data-devbrew-source"), 1)

    def test_one_file_without_a_stamp(self):
        bare = self.svg.read_bytes()
        self.assertEqual(self.stamp()[0], 0)
        self.svg.write_bytes(bare)
        self.assertEqual(self.values()[1:], ["지문: 없음", "그림: 같음"])

    def test_crlf_stays_crlf(self):
        for path in (self.html, self.svg):
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(self.stamp()[0], 0)
        for path in (self.html, self.svg):
            data = path.read_bytes()
            self.assertIn(b"data-devbrew-source", data)
            self.assertEqual(data.count(b"\n"), data.count(b"\r\n"))

    def test_needs_the_folder(self):
        code, _, err = run("stamp", self.md)
        self.assertEqual(code, 2)
        self.assertIn("--diagram-design", err.splitlines()[-1])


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
