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
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docreview_state as engine  # noqa: E402
import ledger_marker  # noqa: E402
from state_path import SESSION_PATTERN, _root_for_doc, inside_root, payload_root, physical_cwd_prefix, stdout_utf8  # noqa: E402

CONFIRMED = tuple("- %s confirmed **" % mark for mark in ("🗣", "🗣\ufe0f", "☑", "☑\ufe0f"))
SECTION_NO = re.compile(r"([0-9]+)\. ")
OPEN_QUESTION = re.compile(r"- (OQ[0-9]+): ")
REVIEW_TAG = "(리뷰 "


class Unreadable(Exception):
    """원장이나 문서를 읽지 못했다 — 글은 한 줄 사유."""


def plain(text) -> str:
    """남이 쓴 글을 한 줄로 — 제어 글자는 `?` 로 바꾼다."""
    return "".join(ch if ch.isprintable() else "?" for ch in str(text))


def ledger_dir(payload: str) -> Path:
    """payload 의 원장 폴더. 있는지는 보지 않는다."""
    root = _root_for_doc(payload)[1]
    if root is None:
        raise Unreadable("문서가 사는 레포를 확인하지 못했다")
    cwd = os.getcwd()
    why = inside_root(physical_cwd_prefix(payload, cwd), physical_cwd_prefix(payload_root(payload)[0], cwd))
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
        int(st["round"])
    except Exception as exc:   # 깨진 원장 · 권한 · pyyaml 없음 — 어느 것이든 읽지 못한 것이다
        raise Unreadable("리뷰 기록을 읽지 못했다 — {0}".format(plain(exc) or type(exc).__name__)) from exc
    if not same:
        raise Unreadable("리뷰 기록이 다른 문서의 것이다")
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


def unconfirmed(text: str) -> str:
    """§2 의 확정 표시를 잠정으로 되돌린 글."""
    lines = text.split("\n")
    for i, no in section_numbers(text).items():
        if no == "2" and lines[i].startswith(CONFIRMED):
            lines[i] = lines[i].replace(" confirmed **", " provisional **", 1)
    return "\n".join(lines)


def without_advice(text: str, ids: set) -> str:
    """원장에 있는 참고 줄(§3 · §5)과, 뺀 §3 줄과 번호가 같은 §0 줄을 뺀 글."""
    lines = text.split("\n")
    number = section_numbers(text)
    drop, questions = set(), set()
    for i, no in number.items():
        line = lines[i].rstrip()
        at = line.rfind(REVIEW_TAG)
        if no in ("3", "5") and at >= 0 and line.startswith("- ") and line.endswith(")") and line[at + len(REVIEW_TAG):-1] in ids:
            drop.add(i)
            found = OPEN_QUESTION.match(line) if no == "3" else None
            if found:
                questions.add(found.group(1))
    drop.update(i for i, no in number.items() if no == "0" and any(lines[i].startswith("- %s " % q) for q in questions))
    return "\n".join(ln for i, ln in enumerate(lines) if i not in drop)


def document_state(st: dict, payload: str) -> str:
    """지금 글과 마지막 라운드의 글. 마무리가 리뷰 뒤에 더하는 둘(확정 표시 · 참고 줄)만 다르면 `ALLOWED`.
    마지막 라운드의 글에 둘 가운데 하나가 이미 있었을 수 있어, 하나만 되돌린 글과도 견준다."""
    try:
        text = read_document(payload)
        then = engine.snapshot_at(st, int(st["round"]))["sections"]
        ids = {it["id"] for it in advice_items(st)}
        cur, *backs = [engine.parse_sections(t)["sections"] for t in
                       (text, unconfirmed(text), without_advice(text, ids), without_advice(unconfirmed(text), ids))]
    except Unreadable as exc:
        return "UNKNOWN {0}".format(exc)
    except Exception as exc:   # 스냅숏이 없거나 모양이 틀리다
        return "UNKNOWN 마지막 라운드의 글과 견줄 수 없다 — {0}".format(plain(exc) or type(exc).__name__)

    def same(sections):
        return [(s["anchor"], s["hash"]) for s in sections] == [(s["anchor"], s["hash"]) for s in then]
    if same(cur):
        return "SAME"
    if any(same(b) for b in backs):
        return "ALLOWED"
    old, new = {s["anchor"]: s for s in then}, {s["anchor"]: s for s in backs[-1]}
    odd = [s["title"] for a, s in old.items() if a not in new or new[a]["hash"] != s["hash"]] + [s["title"] for a, s in new.items() if a not in old]
    return "CHANGED {0}".format(" · ".join(plain(t) for t in odd) or "절의 차례")


def marker_state(folder: Path, session: str) -> str:
    try:
        owner = ledger_marker._read_line(folder, ledger_marker.MARKER)
    except OSError:
        return "UNKNOWN"
    if owner is None:
        return "NONE"
    if not SESSION_PATTERN.fullmatch(session):
        return "UNKNOWN"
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
        text = read_document(a.payload)
        items = [it for it in advice_items(st) if "{0}{1})".format(REVIEW_TAG, it["id"]) not in text]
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
