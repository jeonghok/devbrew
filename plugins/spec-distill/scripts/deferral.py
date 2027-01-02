#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""deferral.py — 미룸 답 줄 · 넘김 확인 줄 · 끝내기 관문.

줄은 옛 형식 로드맵이면 설계문서의 `## 지휘 기록` 에, 새 형식(`layout: team`)이면 그 과제 INTENT.md 의 결정 기록에 적는다.

`conductor_ledger.py` 의 `defer-answer` · `handoff-confirm` · `finish-check` 가 이 모듈을 부른다. 받는 `L` 은 그 원장
모듈이다(문서 읽기 · 쓰기와 멈춤을 원장의 것으로 한다). 줄의 꼴과 키는 `roadmap_model` 이, 미룸 표 읽기는
`check_bundle_coverage` 가 정본이다.
"""
from __future__ import annotations

import collections
import os
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_bundle_coverage import deferred_rows, find_repo, output_epics  # noqa: E402
from conductor_state import confirm_line  # noqa: E402
from roadmap_model import (BLOCK_ID_RE, RECEIVER_DROP, RECEIVER_NEW, RECORD_HEADING, SAME_TEXT, FormatError,  # noqa: E402
                           answer_line, answers, confirmed_keys, field_list, frontmatter, handoff_key, parse_roadmap,
                           section_lines, unquote)
import team_files  # noqa: E402
import team_layout  # noqa: E402


def _job_is_giver(L, intent: Path, giver: str, arg: str, path: Path) -> None:
    """준 문서의 과제가 giver 가 아니면 Fail(2) — 상태 계산이 찾지 않는 키가 된다."""
    if intent.parent.name != giver:
        raise L.Fail(2, "쓰지 않았다 — --giver 는 %s 인데 %s 은 과제 %s 의 폴더 안에 있다: %s" % (giver, arg, intent.parent.name, path))


def _rel(root, path: Path) -> str:
    """root 기준 상대경로(링크를 푼 자리로 잰다)."""
    return os.path.relpath(os.path.realpath(str(path)), os.path.realpath(str(root))).replace(os.sep, "/")


def _output_of_giver(L, root, roadmap, giver: str, arg: str, path: Path) -> str:
    """과제 폴더 밖 문서가 team 로드맵에서 giver 의 `산출물` 이면 빈 글. 다른 에픽의 칸에만 있으면 Fail(2) — 상태 계산이 찾지 않는 키가
    된다. 어느 칸에도 없거나 로드맵의 형식이 깨졌으면 누구의 것인지 모르므로 멈추지 않고 그 까닭을 낸다."""
    _meta, blocks, _records, _risk, errors = parse_roadmap(L._read(Path(root) / roadmap))
    epics = [] if errors else output_epics(blocks, _rel(root, path))
    if epics and giver not in epics:
        raise L.Fail(2, "쓰지 않았다 — --giver 는 %s 인데 %s 은 로드맵 %s 에서 %s 의 산출물이다: %s"
                     % (giver, arg, roadmap, " · ".join(epics), path))
    if epics:
        return ""
    return "로드맵 %s 의 형식이 깨졌다: %s" % (roadmap, " · ".join(errors)) if errors else "로드맵 %s 의 어느 산출물 칸에도 없다" % roadmap


def _is_team(L, roadmap, text: str) -> bool:
    return L._known_layout(frontmatter(text), roadmap) == team_layout.LAYOUT_TEAM


def _team_roadmap(L, root, doc: Path, roadmap: Optional[str]) -> Optional[str]:
    """과제 폴더 밖 문서의 로드맵이 새 형식이면 그 경로, 옛 형식이면 None. roadmap(`--roadmap`)이 문서 머리말의 `roadmap:` 보다
    앞선다. 둘 다 없거나 그 로드맵을 읽지 못하면 어느 자리에 적을지 모르므로 Fail(3). `roadmap:` 의 파일이 root 에 없으면 구현
    대조(find_repo)처럼 바깥 checkout 의 것으로 형식을 가른다."""
    if roadmap is not None:
        return roadmap if _is_team(L, roadmap, L._read(Path(root) / roadmap)) else None
    roadmap = unquote(frontmatter(L._read(doc)).get("roadmap", ""))
    if not roadmap:
        raise L.Fail(3, "쓰지 않았다 — 문서의 머리말에 roadmap: 값이 없어 로드맵의 형식(layout)을 알 수 없다. --roadmap 에 이 문서의 "
                        "로드맵을 준다: %s" % doc)
    try:
        outer = None if os.path.lexists(os.path.join(str(root), roadmap)) else find_repo(str(doc), roadmap)
        text = L._read(Path(outer.root if outer else root) / roadmap)
    except (L.Fail, OSError) as exc:   # OSError — 바깥 폴더에 들어갈 권한이 없다
        raise L.Fail(3, "쓰지 않았다 — 문서의 roadmap: %s 의 형식(layout)을 확인하지 못했다: %s" % (roadmap, exc))
    return roadmap if _is_team(L, roadmap, text) else None


def _answer_intent(L, root, spec: Path, giver: str, roadmap) -> tuple:
    """(답 줄을 적을 INTENT.md, 준 문서가 giver 의 것인지 견주지 못한 까닭). INTENT.md 가 None 이면 옛 형식처럼 문서의 `## 지휘 기록` 에 적는다. 과제 폴더 밖
    산출물은 자리만으로 형식을 알 수 없어 로드맵으로 가른다(_team_roadmap)."""
    intent = L.team_intent(root, spec)
    if intent is not None:
        _job_is_giver(L, intent, giver, "--spec", spec)
        return intent, ""
    roadmap = _team_roadmap(L, root, spec, roadmap)
    if roadmap is None:
        return None, ""
    unsure = _output_of_giver(L, root, roadmap, giver, "--spec", spec)
    try:
        team = team_layout.team_from_roadmap(L._roadmaps_dir(root), roadmap)
    except ValueError as exc:
        raise L.Fail(2, str(exc))
    return Path(root) / team.intent(giver), unsure


def _confirm_intent(L, root, spec: Path, giver: str, giver_spec: Path, roadmap: Optional[str]) -> tuple:
    """(확인 줄을 적을 INTENT.md, 준 문서가 giver 의 것임을 견줬는가). INTENT.md 가 None 이면 옛 형식처럼
    문서의 `## 지휘 기록` 에 적는다. 준 문서가 giver 의 것이 아니면 Fail(2), 준 문서가 새 형식 로드맵의 것인데 받는 쪽이 과제 폴더
    안이 아니면 Fail(2) — 그 문서에 적은 줄은 상태 계산이 읽지 않는다. 두 문서가 모두 과제 폴더 밖일 때만 준 문서의 로드맵으로 형식을
    가른다(_team_roadmap)."""
    intent, from_job = L.team_intent(root, spec), L.team_intent(root, giver_spec)
    if from_job is not None:
        _job_is_giver(L, from_job, giver, "--giver-spec", giver_spec)
        team = True
    elif intent is not None:
        own = _rel(root, intent.parents[2] / team_layout.ROADMAP_FILE)   # parents[0] 과제 폴더 · [1] 과제 폴더들의 자리 · [2] 팀 폴더
        return intent, not _output_of_giver(L, root, own, giver, "--giver-spec", giver_spec)
    else:
        team = _team_roadmap(L, root, giver_spec, roadmap)
    if team and intent is None:
        raise L.Fail(2, "쓰지 않았다 — 준 문서가 새 형식(layout: team) 로드맵의 것인데 --spec 은 %s 의 과제 폴더 밖이다. "
                        "--spec 에 받는 과제의 INTENT.md 를 준다: %s" % (root, spec))
    return intent, from_job is not None


def _giver_doc(L, root, path: Path) -> tuple:
    """준 에픽 설계문서의 (글, 키에 넣는 경로). 경로는 레포 상대경로다 — 상태 계산이 블록의 설계문서를 적는 꼴."""
    text = L._read(path)
    top = L.top(os.path.dirname(os.path.realpath(str(path))))
    if os.path.realpath(str(top)) != os.path.realpath(str(root)):   # 다른 worktree 의 문서면 키의 경로가 어긋난다
        raise L.Fail(2, "%s 는 %s 의 문서가 아니다 — --root 에 그 문서의 worktree 를 준다" % (path, root))
    return text, _rel(root, path)


def _receiver(L, path: Path, text: str, item: str) -> str:
    """미룸 표에서 글자가 같은 항목 하나의 받는 곳 칸. 없거나 둘 이상이면 Fail(1)."""
    try:
        rows = deferred_rows(text)
    except FormatError as exc:
        raise L.Fail(3, "미룸 표를 읽지 못했다(%s): %s" % (path, exc))
    hits = [recv for name, _why, recv in rows if name == item]
    if not hits:
        raise L.Fail(1, "쓰지 않았다 — %s 의 미룸 표에 글자가 같은 항목이 없다: %s" % (path, item))
    if len(hits) > 1:
        raise L.Fail(1, "쓰지 않았다 — %s: %s" % (SAME_TEXT, item))
    return hits[0]


def _write(L, path: Path, intent: Optional[Path], line: str, same_kind) -> int:
    """intent 가 있으면 그 결정 기록에, 없으면 path 의 `## 지휘 기록` 에 한 줄. same_kind 가 고른 줄들의 마지막이 이미 이 줄이면
    쓰지 않는다."""
    text = L._read(intent or path)
    if intent is None:
        where, new = str(path), L.insert_record(text, line)
        have = section_lines(text, RECORD_HEADING) or []
    else:
        where = "%s 의 결정 기록" % intent
        try:
            have, new = team_files.decision_lines(text), team_files.append_decision(text, line, again=True)
        except FormatError as exc:
            raise L.Fail(3, "쓰지 않았다 — 결정 기록에 더하지 못했다(%s): %s" % (intent, exc))
    if [l for l in have if same_kind(l)][-1:] == [line]:
        print("이미 있어 쓰지 않았다 — %s: %s" % (where, line))
        return 0
    L.write_atomic(intent or path, new)
    print("적었다(커밋은 리더가) — %s: %s" % (where, line))
    return 0


def _giver_id(L, giver: str) -> None:
    if not BLOCK_ID_RE.fullmatch(giver):
        raise L.Fail(2, "--giver 는 에픽 번호 꼴이어야 한다: %s" % giver)


def _one_lines(L, a, *names) -> None:
    for name in names:
        L._one_line(getattr(a, name) or "", "--" + name.replace("_", "-"))


def answer(L, root, a) -> int:
    """defer-answer — 사용자가 고른 답을 준 에픽의 기록에 적는다."""
    _one_lines(L, a, "giver", "item", "bundle", "choice")
    _giver_id(L, a.giver)
    if not L._date_shape(a.date):
        raise L.Fail(2, "--date 는 YYYY-MM-DD 꼴이어야 한다: %s" % a.date)
    if not a.choice.strip():
        raise L.Fail(2, "--choice 가 비었다 — 사용자가 고른 글을 준다")
    if a.to == RECEIVER_NEW and not a.bundle:
        raise L.Fail(2, "--to 「%s」 에는 --bundle 이 필요하다" % RECEIVER_NEW)
    if a.to == RECEIVER_DROP and a.bundle is not None:
        raise L.Fail(2, "--bundle 은 --to 「%s」 과 함께만 준다" % RECEIVER_NEW)
    if a.bundle == RECEIVER_DROP:
        raise L.Fail(2, "묶음 이름으로 「%s」 을 쓰지 않는다" % RECEIVER_DROP)
    path = Path(a.spec)
    intent, unsure = _answer_intent(L, root, path, a.giver, a.roadmap)
    text, rel = _giver_doc(L, root, path)
    to = "%s %s" % (a.to, a.bundle) if a.bundle else a.to
    key = handoff_key(a.giver, rel, a.item)
    line = answer_line(a.date, key, to, a.choice)
    if answers(line) != {key: [to]}:
        raise L.Fail(2, "답 줄에서 묶음 이름이 그대로 읽히지 않는다(` · 「` 가 들었거나 빈칸으로 시작한다) — 이름을 바꾼다: %s"
                     % a.bundle)
    cell = _receiver(L, path, text, a.item)
    if cell != a.to:
        raise L.Fail(1, "쓰지 않았다 — 받는 곳 칸이 「%s」 인데 --to 는 「%s」 이다: %s" % (cell, a.to, a.item))
    rc = _write(L, path, intent, line, lambda l: key in answers(l))   # 마지막 답이 읽히므로 앞의 같은 답은 세지 않는다
    if unsure:
        print("--giver %s 가 이 문서의 에픽인지 확인하지 못했다 — %s" % (a.giver, unsure))
    return rc


def confirm(L, root, a) -> int:
    """handoff-confirm — 넘겨받은 항목을 했다는 근거를 받는 에픽의 기록에 적는다."""
    _one_lines(L, a, "giver", "item", "basis")
    _giver_id(L, a.giver)
    path, giver_path = Path(a.spec), Path(a.giver_spec)
    intent, compared = _confirm_intent(L, root, path, a.giver, giver_path, a.roadmap)
    text, rel = _giver_doc(L, root, giver_path)
    line = confirm_line(a.giver, rel, a.item, a.basis)
    if (a.giver, handoff_key(a.giver, rel, a.item)) not in confirmed_keys(line):
        raise L.Fail(2, "넘김 확인 줄로 읽히지 않는다 — --basis 는 비지 않은 글이어야 한다: %s" % line)
    cell = _receiver(L, giver_path, text, a.item)
    rc = _write(L, path, intent, line, lambda l: l == line)
    # 칸이 달라도 막지 않는다 — 이 사본의 칸이 기본 브랜치보다 낡았을 수 있고, 확인 줄의 키는 칸과 상관없다
    unseen = "--spec 이 받는 에픽의 과제인지는" if compared else "--giver 가 이 표의 에픽인지, --spec 이 받는 에픽의 설계문서인지는"
    print("표의 받는 곳 칸: %s. %s 확인하지 않았다 — 커밋한 뒤 상태 계산에서 이 행이 「확인됨」 인지 본다" % (cell, unseen))
    return rc


BLOCKING = ("받는 곳 없음", "새 에픽 기다림", "열림", "처리됨")   # 끝내기를 막는 상태
UNCOUNTED = "셀 수 없음"
UNCOUNTED_STAGE = "알 수 없음"


def _line(h: dict) -> str:
    return "%s · %s → %s · %s · %s" % (h["state"], h["giver"], h["receiver"], h["item"], h["basis"])


def _looked_at(b: dict) -> tuple:
    """그 에픽의 문서를 찾은 자리 — (사유에 넣는 말, 덧붙이는 말). 남은 브랜치가 있으면 상태 계산은 그 브랜치 끝만 본다."""
    if not b.get("tip"):
        return ("%s에서 " % b["read_tree"] if b.get("read_tree") else ""), ""
    names = [s["branch"] for s in b.get("branch_states") or [] if s["tip"] == b["tip"] and not s["merged"]]
    return "%s(%s)에서 " % (names[0] + " 의 끝" if names else "에픽 끝", b["tip"][:8]), "(기본 브랜치에 있는지는 보지 않았다)"


def _lost_documents(b: dict) -> list:
    """머지된(일부 머지 포함) 에픽인데 찾지 못한 문서의 사유. 결정 에픽은 설계문서 없이 끝나므로 보지 않는다."""
    partial = b["stage"].startswith("일부 머지")
    if b["kind"] == "decision" or not (partial or b["stage"] in ("머지됨", "끝남")):
        return []
    # 이 칸이 있으면 specs 는 그 가운데 찾은 경로다. 칸은 하위 항목이 한 줄로 합쳐진 글이라 이름 안의 구분자와 이름 사이의
    # 구분자를 가를 수 없다 — 양쪽을 같은 규칙으로 쪼개 조각의 개수를 뺀다. 남는 조각이 있으면 찾지 못한 이름이 있다.
    found = collections.Counter(piece for p in b["specs"] for piece in field_list(p))
    lost = list(collections.Counter(field_list(b["extras"].get("산출물", ""))) - found)
    if partial and (lost or not b["specs"]):   # 왜 없는지는 모른다 — 본 자리만 말한다
        where, unseen = _looked_at(b)
        if lost:
            return ["%s 의 산출물 가운데 %s찾지 못한 것이 있다%s — %s" % (b["id"], where, unseen, " · ".join(lost))]
        return ["%s 의 설계문서를 %s찾지 못해 미룸 표를 읽지 못했다%s" % (b["id"], where, unseen)]
    if lost:
        return ["%s 의 산출물을 찾지 못해 미룸 표를 읽지 못했다 — %s" % (b["id"], " · ".join(lost))]
    return [] if b["specs"] else ["%s 의 설계문서를 찾지 못해 미룸 표를 읽지 못했다" % b["id"]]


def _unread(report: dict) -> list:
    """끝났는지 말할 수 없는 사유들."""
    out = list(report["unknown_reasons"]) + list(report["format_errors"])
    if report["handoffs"] is None and not out:
        out.append("상태 계산에 넘김 목록이 없다")
    # 단계를 세지 못한 에픽은 상태 계산이 그 미룸 표를 읽지 않는다 — 목록에 없다는 것이 넘김이 없다는 뜻이 아니다
    out += ["%s 의 단계를 세지 못했다 — %s" % (b["id"], b["reason"]) for b in report["blocks"] if b["stage"] == UNCOUNTED_STAGE]
    out += [why for b in report["blocks"] for why in _lost_documents(b)]   # 상태 계산은 없는 문서를 말없이 뺀다
    return out + [_line(h) for h in report["handoffs"] or [] if h["state"] == UNCOUNTED]


def finish_verdict(report: dict, gone=(), notes=()) -> tuple:
    """상태 계산의 JSON 으로 (종료 코드, 줄 목록). 읽지 못한 것이 있으면 막는 행이 있어도 3 이다. gone 은 사라진 설계문서의
    사유들, notes 는 종료 코드를 바꾸지 않는 알림들(`gone_specs.unread`)."""
    rows = report["handoffs"] or []
    unread = _unread(report) + list(gone)
    old = collections.Counter(h["receiver"] for h in rows if h["old"] and h["state"] == "처리됨")
    blocking = [h for h in rows if h["state"] in BLOCKING and not h["old"]]
    head = "UNKNOWN " + unread[0] if unread else "OPEN %d" % len(blocking) if blocking else "DONE"
    lines = ["finish-check: " + head] + ["읽지 못함 · " + why for why in unread[1:]] + list(notes) + [_line(h) for h in blocking]
    lines += ["옛 처리됨(unconfirmed_before) · %s · %d개" % kv for kv in old.items()]
    lines += ["%s · %s · %s" % (h["state"], h["item"], h["reason"]) for h in rows if h["state"] == RECEIVER_DROP]
    return (3 if unread else 1 if blocking else 0), lines


def finish(L, root, a) -> int:
    """finish-check — 로드맵을 끝내도 되는지 넘김으로 본다."""
    import gone_specs
    import roadmap_status
    report = L._status(root, a.roadmap)
    rc, lines = finish_verdict(report, *gone_specs.unread(roadmap_status.Git(str(root)), report, lambda b: _looked_at(b)[0]))
    print("\n".join(lines))
    return rc
