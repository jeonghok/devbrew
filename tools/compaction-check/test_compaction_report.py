"""대화 기록 읽기(compaction_report)를 손으로 만든 기록으로 확인한다.

fixtures/ 의 줄 꼴은 실제 대화 기록(Claude Code 2.1.356 · 2.1.357)에서 따왔다.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compaction_report import exit_code, summarize  # noqa: E402


def lines(name):
    with open(os.path.join(HERE, "fixtures", name), encoding="utf-8") as f:
        return f.read().splitlines()


class Report(unittest.TestCase):
    def test_groups_each_compaction(self):
        rep = summarize(lines("main-two-compactions.jsonl"), {}, ["bigprobe", "smallprobe"])
        one, two = rep["compactions"]
        self.assertEqual((one["order"], one["trigger"], two["order"], two["trigger"]),
                         (1, "auto", 2, "manual"))
        self.assertEqual(one["transcript"], "main")
        self.assertEqual(one["reattached"], [{"name": "smallprobe", "chars": 5146}])
        self.assertEqual(one["hook_text"], ["HOOK-ONE"])
        self.assertEqual(one["reads"], ["/w/step2.md"])
        self.assertEqual(one["tools"], ["Read"])
        self.assertEqual(one["last_text"], "after one")
        self.assertEqual(two["hook_text"], [])
        self.assertEqual(rep["final_text"], "after two")

    def test_hook_text_from_additional_context(self):
        # additionalContext 로 낸 훅의 글은 hook_success 가 아니라 이 첨부에 목록으로 남는다.
        got = lines("main-none.jsonl") + [
            '{"type":"system","subtype":"compact_boundary","compactMetadata":{"trigger":"manual"}}',
            '{"type":"attachment","attachment":{"type":"hook_success","hookEvent":"SessionStart",'
            '"content":"","stdout":"{}"}}',
            '{"type":"attachment","attachment":{"type":"hook_additional_context",'
            '"hookEvent":"SessionStart","content":["ONE","TWO"]}}',
            '{"type":"attachment","attachment":{"type":"hook_system_message",'
            '"hookEvent":"SessionStart","content":"화면 글"}}',
            '{"type":"attachment","attachment":{"type":"hook_success","hookEvent":"Stop",'
            '"content":"OTHER"}}',
        ]
        self.assertEqual(summarize(got, {}, [])["compactions"][0]["hook_text"], ["ONE", "TWO"])

    def test_mid_turn(self):
        rep = summarize(lines("main-two-compactions.jsonl"), {}, [])
        self.assertEqual([c["mid_turn"] for c in rep["compactions"]], [True, False])
        self.assertIs(rep["observed"]["mid_turn"], True)

    def test_compaction_after_the_answer_is_not_mid_turn(self):
        # 도구를 쓴 턴이 답까지 낸 뒤의 수동 압축이다. 압축 뒤 첫 사람 글이 /compact 줄이다.
        got = lines("main-none.jsonl") + [
            '{"type":"user","message":{"content":"read it"}}',
            '{"type":"assistant","message":{"content":[{"type":"tool_use","id":"t1","name":"Read",'
            '"input":{"file_path":"/w/a.txt"}}]}}',
            '{"type":"user","message":{"content":[{"type":"tool_result","tool_use_id":"t1","content":"1"}]}}',
            '{"type":"assistant","message":{"content":[{"type":"text","text":"done"}]}}',
            '{"type":"system","subtype":"compact_boundary","compactMetadata":{"trigger":"manual"}}',
            '{"type":"user","isCompactSummary":true,"message":{"content":"summary"}}',
            '{"type":"user","message":{"content":"<command-name>/compact</command-name>"}}',
            '{"type":"assistant","message":{"content":[{"type":"text","text":"next"}]}}',
        ]
        rep = summarize(got, {}, [])
        (one,) = rep["compactions"]
        self.assertEqual(one["before"]["tools"], ["Read"])
        self.assertIs(one["mid_turn"], False)
        self.assertIs(rep["observed"]["mid_turn"], False)


    def test_before_compaction(self):
        one, two = summarize(lines("main-two-compactions.jsonl"), {}, [])["compactions"]
        self.assertEqual(one["before"], {"tools": ["Read"], "reads": ["/w/a.txt"]})
        self.assertEqual(two["before"], {"tools": [], "reads": []})


    def test_dropped_skills(self):
        got = lines("main-two-compactions.jsonl")
        rep = summarize(got, {}, ["bigprobe", "smallprobe"])
        self.assertEqual([c["dropped_skills"] for c in rep["compactions"]], [["bigprobe"], []])
        self.assertIs(rep["observed"]["body_dropped"], True)

    def test_dropped_skills_compares_last_name_part(self):
        got = lines("main-two-compactions.jsonl")
        renamed = [l.replace('"name": "smallprobe"', '"name": "probe:bigprobe"') for l in got]
        rep = summarize(renamed, {}, ["bigprobe"])
        self.assertEqual(rep["compactions"][0]["reattached"][0]["name"], "probe:bigprobe")
        self.assertEqual(rep["compactions"][0]["dropped_skills"], [])
        self.assertIs(rep["observed"]["body_dropped"], False)

    def test_skill_sent_after_the_compaction_is_not_dropped(self):
        late = ('{"type":"user","message":{"role":"user",'
                '"content":"<command-name>/probe:late</command-name>"}}')
        rep = summarize(lines("main-two-compactions.jsonl") + [late], {}, ["late"])
        self.assertEqual([c["dropped_skills"] for c in rep["compactions"]], [[], []])


    def test_no_compaction(self):
        rep = summarize(lines("main-none.jsonl"), {}, ["smallprobe"])
        self.assertEqual(rep["compactions"], [])
        self.assertEqual(rep["observed"], {"mid_turn": False, "body_dropped": False,
                                           "subagent_compacted": False})
        self.assertEqual(exit_code(rep, "same"), 1)


    def test_subagent(self):
        rep = summarize(lines("main-none.jsonl"),
                        {"sub-compacted": lines("sub-compacted.jsonl")}, ["smallprobe"])
        (one,) = rep["compactions"]
        self.assertEqual((one["transcript"], one["order"]), ("agent:sub-compacted", 1))
        self.assertEqual(one["before"], {"tools": ["Read"], "reads": ["/w/filler0.txt"]})
        self.assertEqual(one["hook_text"], ["HOOK-SUB"])
        self.assertEqual(one["dropped_skills"], [])  # 하위 agent 에는 skill 을 보내지 않았다
        self.assertIs(rep["observed"]["subagent_compacted"], True)
        self.assertEqual(rep["final_text"], "1")
        self.assertEqual(exit_code(rep, "subagent"), 0)
        self.assertEqual(exit_code(rep, "same"), 1)

    def test_exit_code_main(self):
        rep = summarize(lines("main-two-compactions.jsonl"), {}, [])
        self.assertEqual([exit_code(rep, c) for c in ("same", "resume", "subagent")], [0, 0, 1])


    def test_unknown_lines_ignored(self):
        got = lines("main-two-compactions.jsonl")
        noise = ["", "not json", "[1]", '{"type":"last-prompt"}', '{"type":"attachment","attachment":null}',
                 '{"type":"assistant","message":{"content":"text"}}', '{"type":"mode","message":null}']
        mixed = [x for line in got for x in [*noise, line]]
        self.assertEqual(summarize(mixed, {}, ["bigprobe"]), summarize(got, {}, ["bigprobe"]))


if __name__ == "__main__":
    unittest.main()
