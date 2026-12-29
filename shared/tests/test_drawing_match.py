"""shared/diagram/drawing_match.py — 지도의 문법을 거치지 않은 mermaid 글에서 빠진 줄을 잡는가.

E3(로드맵과 설계문서의 도표)이 쓸 길이다. E3 의 문서 꼴은 여기서 보지 않는다.
"""
import importlib
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "diagram")]
import drawing_match as dm  # noqa: E402
# import 문으로 부르면 test_copy_of_contract.sh 가 배포할 모듈로 센다. 이 도우미는 레포에서만 쓴다
diagram_tools = importlib.import_module("diagram_tools")
diagram_design, tools_with = diagram_tools.diagram_design, diagram_tools.tools_with

DROPPED = (  # (넣을 문장, 까닭에 있어야 할 글). 앞뒤에 바른 줄이 있다
    ("click --> a",) * 2, ("style --> a",) * 2, ("class --> a",) * 2, ("classdef --> a",) * 2,
    ("linkstyle --> a",) * 2, ("subgraph --> a",) * 2, ("direction --> a",) * 2,
    ('a["x"] b["y"]',) * 2, ("a[x] b[y]",) * 2, ('a["x"] & b["y"]',) * 2, ("이건 모르는 줄",) * 2,
    ("a --> b; style --> a", "style --> a"), ("a <--> b",) * 2, ("a --- b",) * 2, ("a --> b c",) * 2,
    ('a["x"] --> b["y"] c["z"]',) * 2, ('a["x"] b["y"] --> c["z"]',) * 2, ('a --> b["y"] & c["z"] d["w"]',) * 2,
    ('a["x"] --> b["y"] c["z"]\n  b["y"] --> e["w"]', 'c["z"]'),
)
READ = (  # (넣을 문장, 읽혀야 할 연결). 잡으면 안 되는 것
    ('a["x"] --> b["y"]', [("a", "b")]), ("a & b --> c", [("a", "c"), ("b", "c")]),
    ("a --> b --> c", [("a", "b"), ("b", "c")]), ("%% 말 --> 말", []), ("direction LR", []),
    ('click a "https://x-->y"', []), ('subgraph s1 ["묶음"]\n  a --> b\nend', [("a", "b")]),
    ("style a fill:#fff,stroke-dasharray: 2 3", []), ("a ~~~ b", []), ('a["x"] ~~~ b["y"]', []), ('a["x; y"] --> b', [("a", "b")]),
    ('a["x"] ~~~ b["y"] --> c["z"]', [("b", "c")]), ('a["x"] --> b["y"] ~~~ c["z"]', [("a", "b")]),
    ('a["줄을\n나눈 --> 이름"]', []), ('a["x"] & b["y"] -->|"글 (1) (2)"| c(["z"])', [("a", "c"), ("b", "c")]),
    ('a["x"]:::planned -- "말 [1] [2]" --> b[("y")] --> c["z"]:::open', [("a", "b"), ("b", "c")]),
)


class ReadListing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools = diagram_design()

    def read(self, statement):
        return dm.read_listing(f"flowchart LR\n  p --> q\n  {statement}\n  q --> r\n", self.tools)

    def test_names_what_the_extractor_dropped(self):
        for statement, needle in DROPPED:
            with self.subTest(statement):
                with self.assertRaises(dm.Unreadable) as caught:
                    self.read(statement)
                self.assertEqual(caught.exception.cause, dm.CAUSE_LISTING)
                self.assertTrue([r for r in caught.exception.reasons if needle in r], caught.exception.reasons)

    def test_leaves_readable_lines_alone(self):
        for statement, links in READ:
            with self.subTest(statement):
                found = [(k.source, k.target) for k in self.read(statement).links]
                self.assertEqual(sorted(found), sorted([("p", "q"), ("q", "r")] + links))

    def test_statement_on_the_header_line(self):
        self.assertEqual([(k.source, k.target) for k in dm.read_listing("graph TD; a --> b\n", self.tools).links],
                         [("a", "b")])
        with self.assertRaises(dm.Unreadable) as caught:      # 추출기는 이 줄의 연결을 말없이 버린다
            dm.read_listing("flowchart LR a --> b\n  b --> c\n", self.tools)
        self.assertEqual(caught.exception.cause, dm.CAUSE_LISTING)
        self.assertIn("a --> b", caught.exception.reasons[0])

    def test_state_name_and_text(self):
        listing = self.read('a["알림"]:::planned -.->|"보낸다"| b["안 정한 것"]:::open\n  c["다른 표시"]:::hot --> a')
        boxes = {box.id: box for box in listing.boxes}
        self.assertEqual([(boxes[i].name, boxes[i].state) for i in "abc"],
                         [("알림", "planned"), ("안 정한 것", "open"), ("다른 표시", "built")])
        self.assertEqual({box.stack for box in listing.boxes}, {None})
        self.assertIn(dm.Link("a", "b", "보낸다", "planned"), listing.links)
        self.assertIn(dm.Link("c", "a", "", "built"), listing.links)

    def test_subgraph_is_not_a_box(self):
        self.assertEqual({b.id for b in self.read('subgraph s1 ["묶음"]\n  a --> b\nend').boxes}, set("abpqr"))

    def test_not_a_flowchart(self):
        with self.assertRaises(dm.Unreadable) as caught:
            dm.read_listing("sequenceDiagram\n  a->>b: 말\n", self.tools)
        self.assertEqual(caught.exception.cause, dm.CAUSE_LISTING)


class CompareWithoutAMap(unittest.TestCase):
    """상태나 스택을 적지 않는 문서도 같은 함수로 견준다."""

    @classmethod
    def setUpClass(cls):
        cls.drawing = dm.read_drawing((HERE / "fixtures/diagram/diagrams/map.svg").read_text(encoding="utf-8"),
                                      diagram_design(), is_svg=True)
        cls.boxes = tuple(dm.Box(b.id, b.name, None, None) for b in cls.drawing.boxes)
        cls.links = tuple(dm.Link(k.source, k.target, k.text, None) for k in cls.drawing.links)

    def test_none_is_not_compared(self):
        self.assertEqual((len(self.boxes), len(self.links)), (6, 7))
        self.assertEqual(dm.differences(dm.Listing(self.boxes, self.links), self.drawing), [])

    def test_the_rest_still_is(self):
        renamed = (dm.Box("web", "다른 이름", None, None),) + tuple(b for b in self.boxes if b.id != "web")
        self.assertEqual(len(dm.differences(dm.Listing(renamed, self.links), self.drawing)), 1)
        self.assertEqual(len(dm.differences(dm.Listing(self.boxes, self.links[1:]), self.drawing)), 1)


class BrokenExtractor(unittest.TestCase):
    def test_every_failure_is_the_tools_fault(self):
        bodies = (("파일이 없음", None), ("오류로 끝남", "raise RuntimeError('깨짐')\n"), ("JSON 이 아님", "print('안녕')\n"),
                  ("diagrams 가 없음", "print('{}')\n"), ("칸이 바뀜", "print('{\"diagrams\": [{\"kind\": \"flowchart\"}]}')\n"),
                  ("모르는 옵션", "import sys\nprint('usage: x', file=sys.stderr)\nsys.exit(2)\n"))
        for name, body in bodies:
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(dm.Unreadable) as caught:
                    dm.read_listing("flowchart LR\n  a --> b\n", tools_with(tmp, "mermaid_extract.py", body))
                self.assertEqual(caught.exception.cause, dm.CAUSE_TOOL)
                self.assertTrue(caught.exception.reasons)

    def test_whole_block_lost_an_edge_its_statement_has(self):
        body = """import json
def diagram(*edges):
    return {"kind": "flowchart", "nodes": [{"id": "a", "label": "a", "container": False}], "notes": [], "edges": [
        {"source": s, "target": t, "label": "", "style": "solid", "bidirectional": False, "undirected": False}
        for s, t in edges]}
print(json.dumps({"diagrams": [diagram(("a", "b")), diagram(("a", "b")), diagram(("b", "zz"))]}))
"""
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(dm.Unreadable) as caught:
            dm.read_listing("flowchart LR\n  a --> b\n  b --> zz\n", tools_with(tmp, "mermaid_extract.py", body))
        self.assertEqual(caught.exception.cause, dm.CAUSE_LISTING)
        self.assertEqual(len(caught.exception.reasons), 1)
        self.assertIn("zz", caught.exception.reasons[0])


if __name__ == "__main__":
    unittest.main()
