"""CHANGELOG 의 `## [Unreleased]` 절을 합치는 규칙. 글을 넣고 나온 글을 본다."""
import glob
import os
import unittest

import changelog as c

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


P = "# Changelog\n\n"
V1 = "## [1.0.0] — 2026-01-01\n\n### Added\n- 첫\n"
V11 = "## [1.1.0] — 2026-01-02\n\n### Fixed\n- 남의 수리\n\n"
MINE = "### Fixed\n- 내 수리\n  둘째 줄\n"


def U(body):
    return "## [Unreleased]\n\n" + body + "\n"


# 앞 PR 이 아직 머지되지 않은 자리에서 갈라졌다
STACK_BASE = P + U("### Fixed\n- 남의 수리\n") + V1
STACK_OURS = P + U("앞 글\n\n### Added\n- 새\n\n### Fixed\n- 남의 수리\n- 내 수리\n") + V1
STACK_WANT = P + U("앞 글\n\n### Added\n- 새\n\n### Fixed\n- 내 수리\n") + V11 + V1


class Sync(unittest.TestCase):
    def test_own_section_goes_on_top_of_main(self):
        self.assertEqual(c.sync(P + V1, P + U(MINE) + V1, P + V11 + V1), P + U(MINE) + V11 + V1)

    def test_second_sync_changes_nothing(self):
        once = P + U(MINE) + V11 + V1
        self.assertEqual(c.sync(P + V11 + V1, once, P + V11 + V1), once)

    def test_old_way_section_becomes_unreleased_even_when_main_took_the_number(self):
        ours = P + "## [1.1.0] — 2026-01-02\n\n" + MINE + "\n" + V1
        self.assertEqual(c.sync(P + V1, ours, P + V1), P + U(MINE) + V1)               # main 그대로
        self.assertEqual(c.sync(P + V1, ours, P + V11 + V1), P + U(MINE) + V11 + V1)   # main 이 같은 번호를 씀

    def test_stacked_branch_keeps_only_what_it_added(self):
        self.assertEqual(c.sync(STACK_BASE, STACK_OURS, P + V11 + V1), STACK_WANT)

    def test_rejected_merge_heading_is_read_the_same(self):
        ours = STACK_OURS.replace("## [Unreleased]", "## [1.1.0] — 2026-01-03")
        self.assertEqual(c.sync(STACK_BASE, ours, P + V11 + V1), STACK_WANT)

    def test_unreleased_left_on_main_becomes_one_section(self):
        got = c.sync(P + V1, P + U("### Fixed\n- 같은 것\n- 내 수리\n") + V1, P + U("### Fixed\n- 같은 것\n- 버튼\n") + V1)
        self.assertEqual(got, P + U("### Fixed\n- 같은 것\n- 버튼\n- 내 수리\n") + V1)

    def test_nothing_added_follows_main(self):
        self.assertEqual(c.sync(P + V1, P + V1, P + V11 + V1), P + V11 + V1)

    def test_edited_past_section_stays_when_main_did_not_move(self):
        ours = P + U(MINE) + V1.replace("- 첫", "- 첫 글을 고침")
        self.assertEqual(c.sync(P + V1, ours, P + V1), ours)

    def test_edited_past_stops_when_main_moved(self):
        for base, ours in ((P + V1, P + U(MINE) + V1.replace("- 첫", "- 고침")),          # 지난 절
                           (STACK_BASE, STACK_OURS.replace("- 남의 수리", "- 고친 수리")),  # 갈라진 자리의 Unreleased
                           (P + V1, P + "## [1.2.0] — 2026-01-04\n\n- 둘\n\n## [1.1.0] — 2026-01-03\n\n- 하나\n\n" + V1)):  # 새 절 둘
            with self.assertRaises(c.PastEdited):
                c.sync(base, ours, P + V11 + V1)

    def test_file_absent_at_the_fork(self):
        # 갈라진 자리에 파일이 없었으면 base 는 빈 글이다
        self.assertEqual(c.split(""), ("", []))
        self.assertEqual(c.sync("", "", P + V1), P + V1)
        with self.assertRaises(c.PastEdited):   # 양쪽이 따로 만들었다
            c.sync("", P + U(MINE), P + V1)

    def test_removed_leftover_does_not_reopen_a_released_section(self):
        base = P + U("- 남은 것\n") + V1
        self.assertEqual(c.sync(base, P + V1, base), P + V1)

    def test_old_way_section_above_a_leftover_becomes_one_unreleased(self):
        base = P + U("### Fixed\n- 남은 것\n") + V1
        ours = P + "## [1.1.0] — 2026-01-03\n\n### Fixed\n- 내 수리\n\n" + U("### Fixed\n- 남은 것\n") + V1
        self.assertEqual(c.sync(base, ours, base), P + U("### Fixed\n- 남은 것\n- 내 수리\n") + V1)
        released = P + "## [1.0.1] — 2026-01-02\n\n### Fixed\n- 남은 것\n\n" + V1
        self.assertEqual(c.sync(base, ours, released),
                         released.replace("## [1.0.1]", U("### Fixed\n- 내 수리\n") + "## [1.0.1]"))

    def test_two_fork_points(self):
        # 앞 PR 위에 쌓은 브랜치가 main 을 한 번 합친 뒤, 앞 PR 이 1.0.2 로 나갔다
        a0 = P + U("### Fixed\n- 앞 PR\n") + V1
        m1 = P + "## [1.0.1] — 2026-01-02\n\n### Fixed\n- 남의 수리\n\n" + V1
        a_out = "## [1.0.2] — 2026-01-03\n\n### Fixed\n- 앞 PR\n\n"
        m2 = m1.replace("## [1.0.1]", a_out + "## [1.0.1]")
        ours = m1.replace("## [1.0.1]", U("### Fixed\n- 앞 PR\n- 내 수리\n") + "## [1.0.1]")
        want = m2.replace("## [1.0.2]", U("### Fixed\n- 내 수리\n") + "## [1.0.2]")
        for base, other in ((m1, a0), (a0, m1)):
            self.assertEqual(c.sync(base, ours, m2, [other]), want)
            self.assertEqual(c.sync(base, ours, m1, [other]), ours)     # main 은 그대로다
            with self.assertRaises(c.PastEdited):
                c.sync(base, ours.replace("- 앞 PR", "- 앞 PR 을 고침"), m2, [other])

    def test_item_released_since_the_fork_is_not_an_edit(self):
        # z ← a ← b 로 쌓았다. z 가 나간 뒤 b 가 sync 했고, 그다음 a 가 나갔다
        a_old = P + U("### Fixed\n- z\n- a\n") + V1
        m1 = P + "## [1.0.1] — 2026-01-02\n\n### Fixed\n- z\n\n" + V1
        m2 = m1.replace("## [1.0.1]", "## [1.0.2] — 2026-01-03\n\n### Fixed\n- a\n\n## [1.0.1]")
        ours = m1.replace("## [1.0.1]", U("### Fixed\n- a\n- b\n") + "## [1.0.1]")
        want = m2.replace("## [1.0.2]", U("### Fixed\n- b\n") + "## [1.0.2]")
        for base, other in ((m1, a_old), (a_old, m1)):
            self.assertEqual(c.sync(base, ours, m2, [other]), want)

    def test_same_as_main_stays(self):
        self.assertEqual(c.sync(P + V1, P + V11 + V1, P + V11 + V1), P + V11 + V1)

    def test_leftover_that_grew_on_main_keeps_both(self):
        got = c.sync(P + U("- 남은 것\n") + V1, P + U("- 남은 것\n- 내 수리\n") + V1, P + U("- 남은 것\n- 버튼\n") + V1)
        self.assertEqual(got, P + U("- 남은 것\n- 버튼\n- 내 수리\n") + V1)

    def test_rejected_merge_heading_returns_to_unreleased_when_main_did_not_move(self):
        base = P + U("- 남은 것\n") + V1
        want = P + U("- 남은 것\n- 내 수리\n") + V1
        self.assertEqual(c.sync(base, want.replace("## [Unreleased]", "## [1.0.1] — 2026-01-02"), base), want)

    def test_new_sections_become_one_when_main_did_not_move(self):
        old = "## [1.1.0] — 2026-01-03\n\n### Fixed\n- 먼저\n\n"
        want = P + U("### Fixed\n- 먼저\n- 나중\n") + V1
        for top in (U("### Fixed\n- 나중\n"),                                    # 거절된 뒤 새로 적었다
                    "## [1.2.0] — 2026-01-04\n\n### Fixed\n- 나중\n\n"):       # 옛 방식으로 두 번 올렸다
            self.assertEqual(c.sync(P + V1, P + top + old + V1, P + V1), want)

    def test_same_number_above_the_one_main_released(self):
        # 거절된 1.1.0 을 둔 채, main 이 낸 1.1.0 을 손으로 합쳤다
        main = P + V11 + V1
        ours = P + "## [1.1.0] — 2026-01-03\n\n" + MINE + "\n" + V11 + V1
        self.assertEqual(c.sync(main, ours, main), P + U(MINE) + V11 + V1)
        later = main.replace("## [1.1.0]", "## [1.2.0] — 2026-01-04\n\n- 또 남의 것\n\n## [1.1.0]")
        self.assertEqual(c.sync(main, ours, later), later.replace("## [1.2.0]", U(MINE) + "## [1.2.0]"))
        below = P + V11 + "## [1.1.0] — 2026-01-03\n\n" + MINE + "\n" + V1
        self.assertEqual(c.sync(main, below, main), below)      # main 이 낸 절을 새 절로 읽지 않는다


class Items(unittest.TestCase):
    def test_fence_and_wrapped_lines_stay_in_their_item(self):
        body = "\n### Fixed\n- 하나\n  ```\n- 목록이 아니다\n### 소제목이 아니다\n  ```\n- 둘\n"
        self.assertEqual([i for _s, i in c.items(body)],
                         ["- 하나\n  ```\n- 목록이 아니다\n### 소제목이 아니다\n  ```", "- 둘"])
        self.assertEqual([i for _s, i in c.items("\n- ```\n- 목록이 아니다\n  ```\n- 둘\n")],   # 항목 첫 줄에서 열린다
                         ["- ```\n- 목록이 아니다\n  ```", "- 둘"])

    def test_real_changelogs_lose_nothing(self):
        seen = 0
        for path in glob.glob(os.path.join(ROOT, "plugins", "*", "CHANGELOG.md")):
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            head, parts = c.split(text)
            self.assertEqual(head + "".join(h + b for h, b in parts), text)
            for heading, body in parts:
                seen += 1
                self.assertEqual(set(c.items(c.render(c.items(body)))), set(c.items(body)), (path, heading))
        self.assertGreater(seen, 100)


class Release(unittest.TestCase):
    def test_own_section_and_heading(self):
        head = P + U(MINE) + V1
        self.assertIn("- 내 수리", c.own_section(P + V1, head))
        self.assertIsNone(c.own_section(P + V1, P + V1))                    # 없다
        self.assertIsNone(c.own_section(P + V1, P + U(MINE) + V11 + V1))    # 둘이다
        self.assertEqual(c.release(head, "1.0.1", "2026-01-05"), head.replace("## [Unreleased]", "## [1.0.1] — 2026-01-05"))

    def test_unreleased_left_on_main(self):
        left = P + U(MINE) + V1
        self.assertEqual(c.residue(left), "\n" + MINE + "\n")
        self.assertIsNone(c.residue(P + V1))
        self.assertEqual(c.own_section(left, left), c.residue(left))        # 남은 절은 main 의 판이 아니다


if __name__ == "__main__":
    unittest.main()
