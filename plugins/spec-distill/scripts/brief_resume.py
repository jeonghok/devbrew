#!/usr/bin/env python3
"""spec-distill — 끊긴 마무리를 새 세션이 이을 때, brief 리뷰를 어디까지 했는지 리뷰 기록에서 읽는다.

CLI:
  brief_resume.py status --payload <절대경로> --session <번호>
      읽기만 한다. 세 줄을 내고 0 으로 끝난다 — `marker:` · `document:` · `brief-review:`(마지막 줄이 판결).
  brief_resume.py takeover --payload <절대경로> --session <번호>
      그 문서의 원장 폴더에 `ledger_marker.py takeover` 를 부르고 그 종료 코드를 낸다.
  brief_resume.py missing --payload <절대경로>
      읽기만 한다. 원장의 참고 항목 가운데 문서에 `(리뷰 <id>)` 가 없는 것을 JSON 배열 한 줄로 낸다. 읽지 못하면 1.
잘못 부르면 2. 읽지 못한 것은 「없다」 나 「그대로」 로 내지 않는다 — `UNKNOWN` 과 `RERUN` 이다.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docreview_state as engine  # noqa: E402
import ledger_marker  # noqa: E402
from state_path import SESSION_PATTERN, find_state_root, git_tree, inside_root, payload_root, physical_cwd_prefix, stdout_utf8  # noqa: E402

CONFIRMED = tuple("- %s confirmed **" % mark for mark in ("🗣", "🗣\ufe0f", "☑", "☑\ufe0f"))
SECTION_NO = re.compile(r"([0-9]+)\. ")
ADVICE_PAIR = re.compile(r"- (OQ[0-9]+) \[열림\] — \[참고 · ([^\]]*)\] ")
QUESTION = re.compile(r"- OQ[0-9]+(?: \[[^\]]*\])?: ")
REVIEW_TAG = "(리뷰 "
MAX_LINES_READ = 120_000   # 한 절에서 일부만 되돌린 글을 견주며 읽는 줄 수의 합 — 2초쯤이다
PROFILE = "brief"


class Unreadable(Exception):
    """원장이나 문서를 읽지 못했다 — 글은 한 줄 사유."""


def plain(text) -> str:
    """남이 쓴 글을 한 줄로 — 제어 글자는 `?` 로 바꾼다."""
    return "".join(ch if ch.isprintable() else "?" for ch in str(text))


def ledger_dir(payload: str) -> Path:
    """payload 의 원장 폴더. 있는지는 보지 않는다."""
    cwd = os.getcwd()
    top, is_git, why, unchecked = payload_root(payload)
    if why or unchecked:
        raise Unreadable("문서가 사는 레포를 확인하지 못했다 — {0}".format(plain(why or unchecked)))
    where = os.path.dirname(os.path.abspath(payload)) if is_git else cwd
    root, answered = find_state_root(where)
    # git 이 답하지 않은 자리는 폴더 기준의 어림이다. 거기에 원장이 없다고 리뷰 기록이나 표지가 없다고 하지 않는다.
    if not answered and (is_git or git_tree(where)[1] != "not_repo"):
        raise Unreadable("원장이 사는 레포를 확인하지 못했다")
    why = inside_root(physical_cwd_prefix(payload, cwd), physical_cwd_prefix(top, cwd))
    if why:
        raise Unreadable("결과 문서의 자리를 믿을 수 없다 — {0}".format(why))
    folder = engine.state_dir_for(root, payload)
    top = Path(root).parent.parent   # <레포>/.claude/spec-distill
    for path in (folder, engine.state_path(folder)):
        why = inside_root(path, top)
        if why:
            raise Unreadable("원장 자리를 믿을 수 없다 — {0}".format(why))
    return folder


def exists(path) -> bool:
    """없는 것과 볼 수 없는 것을 가른다 — 볼 수 없으면 Unreadable."""
    try:
        os.lstat(str(path))
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise Unreadable("원장 자리를 볼 수 없다 — {0}".format(exc.strerror)) from exc
    return True


def load(folder: Path, payload: str) -> dict | None:
    """그 문서의 원장. 없으면 None, 읽지 못하면 Unreadable."""
    if not exists(folder) or not exists(engine.state_path(folder)):
        return None
    try:
        st = engine.load_state(folder)
        same = engine.doc_identity(st["doc"]) == engine.doc_identity(payload)
        kind = engine.profile_identity(st["profile"])
        int(st["round"])
    except Exception as exc:   # 깨진 원장 · 권한 · pyyaml 없음 — 어느 것이든 읽지 못한 것이다
        raise Unreadable("리뷰 기록을 읽지 못했다 — {0}".format(plain(exc) or type(exc).__name__)) from exc
    if not same:
        raise Unreadable("리뷰 기록이 다른 문서의 것이다")
    if kind != PROFILE:
        raise Unreadable("리뷰 기록이 brief 리뷰의 것이 아니다 — 프로필 {0}".format(plain(kind)))
    return st


def read_document(payload: str) -> str:
    text, why = engine.read_ledger_doc(payload)
    if text is None:
        raise Unreadable("결과 문서를 읽지 못했다 — {0}".format(why))
    return text


def advice_items(st: dict) -> list:
    return [it for it in (st.get("advice") or {}).values() if isinstance(it, dict) and it.get("id")]


def section_numbers(text: str) -> dict:
    """줄 번호(0 부터) → 그 줄이 든 `## <번호>.` 절의 번호. 코드 블록 안의 줄은 넣지 않는다."""
    lines = text.split("\n")
    sections = engine.parse_sections(text)["sections"]
    fenced, unclosed = engine.fence_scan(lines)
    by_anchor = {s["anchor"]: s for s in sections}
    out = {}
    for sec, end in zip(sections, [s["line"] - 1 for s in sections[1:]] + [len(lines)]):
        top = next((s for s in [sec] + [by_anchor[a] for a in sec["parents"]] if s["level"] == 2), None)
        found = SECTION_NO.match(top["title"]) if top else None
        if found:
            out.update((i, found.group(1)) for i in range(sec["line"], end) if i not in fenced and (unclosed is None or i < unclosed))
    return out


def advice_line(line: str, no: str | None, items: dict) -> re.Match | None:
    """B-A 가 원장의 참고 항목을 옮겨 적은 줄인가 — §3 · §5 의 정해진 꼴이고, 꼬리의 id 와 `[…]` 의 분류가 원장의 같은 항목이다.
    요약 글은 견주지 않는다. 옮기면서 풀어 쓰거나 줄이는 일이 흔해, 글자까지 견주면 끝난 리뷰를 다시 받게 된다."""
    line = line.rstrip()
    at = line.rfind(REVIEW_TAG)
    it = items.get(line[at + len(REVIEW_TAG):-1]) if at >= 0 and line.endswith(")") else None
    shape = {"3": r"- (OQ[0-9]+): \[참고 · (%s)\] ", "5": r"- 위험 (?:K[0-9]+ )?— 리뷰 참고 \| \[%s\] "}.get(no)
    return re.match(shape % re.escape(str(it.get("category"))), line) if it and shape else None


def carried(text: str, items: dict) -> set:
    """결과 문서에 이미 옮긴 참고 항목의 id. §3 은 질문 줄(`- OQ<n>:` · 닫힌 `- OQ<n> [해결 …]:`)에 `(리뷰 <id>)` 가 있으면 센다 —
    위험에서 올리거나 답을 받아 닫으면 분류가 빠지거나 그 뒤에 글이 붙는다. §5 는 정해진 위험 줄만 센다."""
    lines, out = text.split("\n"), set()
    for i, no in section_numbers(text).items():
        if no == "3" and QUESTION.match(lines[i]):
            out.update(q for q in items if "{0}{1})".format(REVIEW_TAG, q) in lines[i])
        elif no == "5" and advice_line(lines[i], no, items):
            out.add(lines[i].rstrip().rpartition(REVIEW_TAG)[2][:-1])
    return out


def undone(lines: list, edits: dict) -> list:
    """`edits` 의 자리를 바꾼 줄 목록 — 값이 None 인 줄은 뺀다."""
    return [edits.get(i, ln) for i, ln in enumerate(lines) if edits.get(i, ln) is not None]


def matching_edits(lines: list, edits: dict, want) -> dict:
    """한 절의 줄에서 일부만 되돌려 해시가 `want` 가 되는 것. 없으면 전부다 — 그때 절은 바뀐 것으로 남는다.
    원장에는 절의 해시만 있어 어느 줄이 마지막 리뷰의 글에 이미 있었는지 읽을 수 없다. 조합이 많으면 새 줄이 적거나 옛 줄이 적은 것부터
    `MAX_LINES_READ` 까지만 견준다. 그 안에서 찾지 못하면 바뀐 것으로 남아 리뷰를 다시 받는다."""
    spots = sorted(edits)
    sizes = sorted(range(1, len(spots) + 1), key=lambda n: min(n, len(spots) - n))
    tries = max(2 * len(spots) + 1, MAX_LINES_READ // len(lines))
    for some in itertools.islice((c for n in sizes for c in itertools.combinations(spots, n)), tries):
        picked = {i: edits[i] for i in some}
        if engine.parse_sections("\n".join(undone(lines, picked)))["sections"][0]["hash"] == want:
            return picked
    return edits


def before_closing(text: str, items: dict, then: list) -> str:
    """마무리가 리뷰 뒤에 더한 것을 되돌린 글 — §2 의 확정 표시를 잠정으로, 옮겨 적은 참고 줄(§5, 짝인 §0 줄이 있는 §3)은 뺀다.
    마지막 리뷰의 글에 이미 있던 것은 그대로 둔다."""
    lines, number = text.split("\n"), section_numbers(text)
    sections, old = engine.parse_sections(text)["sections"], {s["anchor"]: s["hash"] for s in then}
    pairs, edits = {}, {}
    notes = {i: m for i, m in ((i, advice_line(lines[i], no, items)) for i, no in number.items()) if m}
    ids = [lines[i].rstrip().rpartition(REVIEW_TAG)[2] for i in notes]
    notes = {i: m for (i, m), tag in zip(notes.items(), ids) if ids.count(tag) == 1}   # 같은 번호가 두 줄이면 어느 쪽이 옮겨 적은 것인지 모른다
    for i, no in number.items():
        found = ADVICE_PAIR.match(lines[i]) if no == "0" else None
        if found:
            pairs[found.groups()] = i
    for sec, end in zip(sections, [s["line"] - 1 for s in sections[1:]] + [len(lines)]):
        start, here = sec["line"] - 1, {}
        for i in range(start, end):
            found = notes.get(i)
            if number.get(i) == "2" and lines[i].startswith(CONFIRMED):
                here[i - start] = lines[i].replace(" confirmed **", " provisional **", 1)
            elif found and (number[i] == "5" or (found.group(1), found.group(2)) in pairs):
                here[i - start] = None
        if here and old.get(sec["anchor"]) != sec["hash"]:
            edits.update((start + i, new) for i, new in matching_edits(lines[start:end], here, old.get(sec["anchor"])).items())
    gone = {notes[i].groups() for i in edits if number[i] == "3"}
    edits.update((i, None) for q, i in pairs.items() if q in gone)
    return "\n".join(undone(lines, edits))


def document_state(st: dict, payload: str) -> str:
    """지금 글과 마지막 라운드의 글. 마무리가 리뷰 뒤에 더하는 둘(확정 표시 · 참고 줄)만 다르면 `ALLOWED`.
    여기서 가르지 못하는 것은 둘이다 — 문서 머리만 바뀐 것(머리는 구조 검사가 §2 와 견준다)과 옮겨 적은 참고 줄의 요약 글."""
    try:
        text = read_document(payload)
        then = engine.snapshot_at(st, int(st["round"]))["sections"]
        items = {it["id"]: it for it in advice_items(st)}
        cur, back = [engine.parse_sections(t)["sections"] for t in (text, before_closing(text, items, then))]
    except Unreadable as exc:
        return "UNKNOWN {0}".format(exc)
    except Exception as exc:   # 스냅숏이 없거나 모양이 틀리다
        return "UNKNOWN 마지막 라운드의 글과 견줄 수 없다 — {0}".format(plain(exc) or type(exc).__name__)

    def same(sections):
        return [(s["anchor"], s["hash"]) for s in sections] == [(s["anchor"], s["hash"]) for s in then]
    if same(cur):
        return "SAME"
    if same(back):
        return "ALLOWED"
    old, new = {s["anchor"]: s for s in then}, {s["anchor"]: s for s in back}
    odd = [s["title"] for a, s in old.items() if a not in new or new[a]["hash"] != s["hash"]] + [s["title"] for a, s in new.items() if a not in old]
    return "CHANGED {0}".format(" · ".join(plain(t) for t in odd) or "절의 차례")


def marker_state(folder: Path, session: str) -> str:
    try:
        owner = ledger_marker._read_line(folder, ledger_marker.MARKER)
    except OSError as exc:
        return "UNKNOWN 표지를 읽지 못했다 — {0}".format(plain(exc.strerror or type(exc).__name__))
    if owner is None:
        return "NONE"
    if not SESSION_PATTERN.fullmatch(session):
        return "UNKNOWN 이 세션의 번호를 모른다"
    if owner == session:
        return "MINE"
    return "OTHER {0}".format(owner if SESSION_PATTERN.fullmatch(owner) else "(알 수 없는 표지)")


def verdict(st: dict, document: str) -> str:
    try:
        g = engine.gate_summary(st)
        report = (st["rounds"].get(str(g["round"])) or {}).get("route_report")
    except Exception as exc:
        return "RERUN 리뷰 기록을 읽지 못했다 — {0}".format(plain(exc) or type(exc).__name__)
    # 재비판을 받기 전에 끊긴 라운드는 엔진이 「미검증」 으로 승인 질문을 연다. 보고가 없으면 끝난 라운드가 아니다.
    if not report or g["unreviewed_reason"] in ("unrouted", "finalize_incomplete"):
        return "RERUN 마지막 라운드가 끝나지 않았다"
    if not g["approval_gate_open"]:
        return "RERUN 승인 질문 차례가 아니다 — 열린 지적 {0}개".format(g["open_total"])
    # 기다리는 수정이 있는 질문은 승인을 막지 않아 승인 질문과 함께 열린다. 상한이면 승인 질문의 1단계가 그것을 함께 묻는다.
    if g["round_gate_needed"] and not g["two_stage"]:
        return "RERUN 라운드 질문의 답이 남았다 — 열린 지적 {0}개".format(g["open_total"])
    if document.split(" ", 1)[0] not in ("SAME", "ALLOWED"):
        return "RERUN 결과 문서가 마지막 리뷰 뒤로 그대로인지 확인하지 못했다" if document.startswith("UNKNOWN") \
            else "RERUN 결과 문서가 마지막 리뷰 뒤로 바뀌었다"
    if g["two_stage"]:
        return "ASK 라운드 {0} — {1}, 열린 지적 {2}개".format(g["round"], "재리뷰 상한에 닿았다" if g["cap_reached"] else "열린 것을 남긴 채 승인 질문이 열렸다", g["open_total"])
    return "READY"


def cmd_status(a) -> int:
    marker, document = "UNKNOWN", None
    try:
        folder = ledger_dir(a.payload)
        marker = marker_state(folder, a.session)
        st = load(folder, a.payload)
        if st is None:
            document, last = "UNKNOWN 견줄 리뷰 기록이 없다", "RERUN 리뷰 기록이 없다"
        else:
            document = document_state(st, a.payload)
            last = verdict(st, document)
    except Unreadable as exc:
        document, last = "UNKNOWN {0}".format(exc), "RERUN {0}".format(exc)
    print("marker: {0}\ndocument: {1}\nbrief-review: {2}".format(marker, document, last))
    return 0


def cmd_takeover(a) -> int:
    if not SESSION_PATTERN.fullmatch(a.session):
        print("[spec-distill] 세션 번호를 몰라 표지를 넘겨받지 못한다", file=sys.stderr)
        return 2
    try:
        folder = ledger_dir(a.payload)
    except Unreadable as exc:
        print("[spec-distill] {0}".format(exc), file=sys.stderr)
        return 2
    return ledger_marker.main(["takeover", "--dir", str(folder), "--session", a.session])


def cmd_missing(a) -> int:
    try:
        st = load(ledger_dir(a.payload), a.payload)
        if st is None:
            raise Unreadable("리뷰 기록이 없다")
        items = advice_items(st)
        done = carried(read_document(a.payload), {it["id"]: it for it in items})
        items = [it for it in items if it["id"] not in done]
        line = json.dumps(engine._adv.scrub(items), ensure_ascii=False)
    except Exception as exc:
        print("[spec-distill] {0}".format(plain(exc) or type(exc).__name__), file=sys.stderr)
        return 1
    print(line)
    return 0


def main(argv=None) -> int:
    stdout_utf8()
    p = argparse.ArgumentParser(prog="brief_resume.py", allow_abbrev=False)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("status", cmd_status), ("takeover", cmd_takeover), ("missing", cmd_missing)):
        sp = sub.add_parser(name, allow_abbrev=False)
        sp.add_argument("--payload", required=True)
        if fn is not cmd_missing:
            sp.add_argument("--session", required=True)
        sp.set_defaults(fn=fn)
    a = p.parse_args(argv)
    if not os.path.isabs(a.payload):
        print("[spec-distill] --payload 는 절대경로다", file=sys.stderr)
        return 2
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
