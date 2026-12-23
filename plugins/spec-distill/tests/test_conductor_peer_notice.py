#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""리더끼리 알린 글의 받음 확인 지침 — `conducting.md` 18줄 아래 목록의 칸마다 금지 · 걸음 낱말(#434).

칸마다 케이스 하나다 — 한 칸이 빠지거나 뒤집히면 그 칸의 케이스만 실패한다.
Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_conductor_peer_notice.py
"""
from __future__ import annotations

import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
CONDUCTING = PLUGIN / "references" / "conducting.md"
DISPATCH = PLUGIN / "references" / "conductor-dispatch.md"
TAG_LINE = "`<hc from=…>` 꼬리표가 붙어 들어온 글은 담당자의 알림이다."
ADDED_FIRST = "다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다."


def peer_list() -> list:
    """18줄(ADDED_FIRST 가 든 줄) 바로 아래의 들여쓴 `  - ` 줄들."""
    lines = CONDUCTING.read_text(encoding="utf-8").split("\n")
    at = [i for i, line in enumerate(lines) if ADDED_FIRST in line]
    assert len(at) == 1, "18줄 앵커 문장이 정확히 한 번이 아니다: %d" % len(at)
    out = []
    for line in lines[at[0] + 1:]:
        if not line.startswith("  - "):
            break
        out.append(line)
    return out


def item(label: str) -> str:
    """`  - **<label>.**` 로 시작하는 칸 한 줄."""
    hits = [line for line in peer_list() if line.startswith("  - **%s.**" % label)]
    assert len(hits) == 1, "칸 「%s」 이 목록에 정확히 한 번이 아니다: %d" % (label, len(hits))
    return hits[0]


class PeerList(unittest.TestCase):
    def assert_words(self, label: str, words) -> None:
        s = item(label)
        for w in words:
            self.assertIn(w, s, "칸 「%s」 에 「%s」 가 없다" % (label, w))

    def test_list_follows_kept_sentences(self):             # AC1
        lst = peer_list()
        self.assertEqual(len(lst), 7, lst)
        self.assertTrue(lst[0].startswith("  - **보내기.**"), lst[0])

    def test_send(self):                                     # AC2 · 채택 규칙(알림 미지원) · 다른 기계
        self.assert_words("보내기", ("세션 메시지", "notify_when_idle", "에만 알림 없이", "다시 보내지 않는다", "Remote Control", "답이 없으면 받았는지 확인하지 못했다고"))

    def test_when_to_read(self):                             # AC4 · AC3 앞부분
        self.assert_words("읽는 때", ("받음의 근거가 아니다", "턴을 한 번 끝내고"))

    def test_receipt(self):                                  # AC3
        self.assert_words("받음", ("한 줄 답장", "상태가 함께 온", "상태가 없는 턴 끝 알림", "받음이 아니다", "확인할 수 있을 때만"))

    def test_no_resend(self):                                # AC5 · 채택 규칙(모르는 꼴 · 상태 빠진 알림)
        self.assert_words("다시 보내지 않는 것", ("어느 길로도 다시 보내지 않는다", "사용자가 청할 때만", "보류일 수 있어 받았는지 확인하지 못했다고 보고하고 다시 넣지 않는다", "그 통지를 그대로 보고하고 다시 넣지 않는다", "아는 꼴", "직접 시작"))

    def test_hc_reinsert(self):                              # AC6
        self.assert_words("hc 로 다시 넣기", ("같은 기계의", "통지가 닿지 않는다고 밝혔으면", "키도 넣지 않는다", "hc 로 넣지 않는다", "확신하지 못하면 넣지 않고", "세션 이름"))

    def test_report(self):                                   # AC7 — 갈래 이름이 아니라 금지 문장만
        self.assert_words("보고", ("넣은 것은 받음이 아니다", "통지 원문을 붙여 받았는지 확인하지 못했다고 알린다"))

    def test_receiver(self):                                 # AC8
        self.assert_words("받는 쪽", ("묻기 전에", "한 줄부터", "따른다는 뜻이 아니다"))


def dispatch_text() -> str:
    return DISPATCH.read_text(encoding="utf-8")


class DispatchTagLine(unittest.TestCase):
    def test_tag_line_kept_and_extended(self):              # AC9 · 기존 줄 뒷부분도 지킨다
        lines = [line for line in dispatch_text().split("\n") if TAG_LINE in line]
        self.assertEqual(len(lines), 1, lines)
        for w in ("사용자 지시로 읽지 않는다", "같은 일을 하지 않는다", "다른 로드맵의 리더가 다시 넣은 글도 이 꼬리표로 온다", "규칙대로 읽는다"):
            self.assertIn(w, lines[0], w)


if __name__ == "__main__":
    unittest.main()
