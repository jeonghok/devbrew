#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_sync.py — 지휘 걸음 1(맞추기)의 정해진 차례를 명령 하나로 돈다.

차례: 자리 → 원격 받기 → 작업 목록 → 표지 → 기본 브랜치 → 앞 세션의 질문 창 → PR 캐시 → 상태 브랜치 → 세션 담당자
→ 스위트 잠금 → 실행 원장 → (표지를 새로 잡았거나 넘겨받았을 때만) 거두기 · 주인 모를 worktree · 판 차이 → 차례 표 읽기
→ 지난 시간 · 자리 글 → 끝 묶음.
지난 시간은 어느 구간보다 먼저(표지를 잡거나 캐시를 쓰기 전에) 읽어 두었다가 자리 글 구간에서 낸다.
앞 세션의 질문 창 구간은 다른 세션이 「질문 창」 으로 건 줄을 `conductor_status.py waiting lower-others` 로 내린다(돌 때마다).
구간마다 한 줄을 내고, 이상이 있는 구간만 그 원문을 네 칸 들여 낸다. 구간이 멈출 사유를 내면 `멈춤 — <구간>: <사유>` 와
원문을 내고 그 종료 코드로 끝난다(뒤 구간은 돌지 않는다). 끝 묶음은 규모 줄 · (team 형식이면) 리더 묶음 명령 한 줄 ·
끝나지 않은 일마다 서 있는 걸음과 지시서 · 머지 뒤 일이 남은 에픽 · 병렬 판단 줄 · 시각 줄이다.
PR 캐시 구간이 캐시 줄의 칸을 하나라도 고쳤으면(갱신 때마다 바뀌는 확인한 때 · 쓴 세션만 뺀다) 끝 묶음은 작업 목록을 고친 캐시로 다시 센다(작업 목록 구간 줄은 처음 계산 그대로).
다시 센 작업 목록이 실패하면 끝 묶음은 그 종료 코드와 표준 오류 줄을 낸다.
세션 담당자 구간은 표의 줄마다 `hc ls --json --all` 의 같은 이름 터미널을 본다 — 부모가 지금 터미널인 것이 있으면 그것만 본다:
live 가 있으면 내 자식 · finished 뿐이면 지울 줄. 내 것이 없으면 live 가 있을 때 다른 터미널의 담당자 · finished 뿐이면
견줄 줄(남의 끝난 터미널로 지울 줄을 확정하지 않는다 — 같은 이름의 다른 로드맵 담당자일 수 있다). 그 밖의 상태는 모르는
터미널 상태 · 목록에 이름이 없으면 견줄 줄(설계 §3.6 · §3.7). 지울 줄 · 견줄 줄은 결과 자리를 함께 낸다 — 옛 형식은 에픽
보고 폴더의 파일 수, team 형식은 과제 폴더의 결과 폴더를 가리키는 글, 형식을 모르면 그 사실.

기계 상태 · 상태 브랜치는 직접 쓰지 않는다 — 쓰는 일은 부르는 스크립트(원장 · 상태 브랜치 · 현황)가 한다.
세션 담당자 표의 줄을 지우거나 터미널을 닫지 않는다 — 어긋난 줄을 낼 뿐이다.
거두기 구간은 끊겨 남은 qg 담당자의 워크트리와 qg 코드 사본을 `reclaim.py sweep` 으로 지운다. 그 조건은 그 파일이 정한다. 거두지 못해도
맞추기는 이어지고 종료 코드도 같다.

명령줄: conductor_sync.py --roadmap <로드맵> [--session <세션>] [--takeover]
종료 코드: 0 · 멈춤이면 그 구간의 종료 코드(세션 번호 없음 3 · 다른 세션이 쥠 5 · 기계 상태 읽기 불가 3 …) · 2 사용법.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SD = HERE.parent
sys.path.insert(0, str(HERE))
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import conductor_note as NOTE  # noqa: E402
import conductor_state as cs  # noqa: E402
import conductor_status as CS  # noqa: E402
import conductor_toc as TOC  # noqa: E402
import control_plane as CP  # noqa: E402
import reclaim  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_status as RS  # noqa: E402
import team_layout as TL  # noqa: E402

INDENT = "    "
PREFIX = "[spec-distill] "
STAMP = "%Y-%m-%d %H:%M"
AGENTS = "살아 있는 agent"
HC_LIVE = "live"           # `hc ls --all` 의 살아 있는 터미널 state — 이 값만 살아 있음으로 센다
HC_FINISHED = "finished"   # `hc ls --all` 이 함께 내는 끝난 터미널의 state — 같은 이름이 모두 이 값이고 그중 내 자식이 있어야 「지울 줄」. 둘 밖의 값은 「모르는 터미널 상태」
REPORT_KIND = "report"     # 에픽 보고 폴더의 자원 종류 — `<기계 상태 폴더>/files/report/<에픽>`(`ledger resource-dir --kind report`)
REPORT_SEEN = ("결과: 에픽 보고 폴더의 파일 %d개"
               "(같은 에픽의 앞 담당자 보고 포함 — 이 담당자 것인지는 이름으로 본다)")
REPORT_NONE = "결과: 에픽 보고 폴더 없음"
REPORT_TEAM = ("결과: team 형식 — 과제 폴더 " + TL.RESULTS_DIR + "/ 에서 본다"
               "(이 명령은 과제 브랜치를 읽지 않는다)")
REPORT_UNREAD = "결과: 로드맵 형식을 읽지 못했다 — 작업 목록을 읽지 못해 결과 자리를 모른다"
LAYOUT_OLD = "old"   # 작업 목록 보고에 layout 이 없는 로드맵(옛 형식) — 결과 자리는 에픽 보고 폴더
LEFT_ROWS = ("작업", "자원", AGENTS)   # 머지 뒤 일이 남았는지 보는 기계 상태 절(에픽 칸이 그 에픽인 줄) — 걸음 6 이 치우는 줄만 센다
LEFT_KIND = "worktree"   # 자원 가운데 걸음 6 이 치우는 종류 — 보관 · 임시 · 옮김 폴더 같은 자원 줄은 세지 않는다(설계 §2)
AGENTS_PER_EPIC = 9   # 계획 1 · 구현 1 · 머지 준비 1 · 통합 리뷰 1 · qg 담당자 3(머지 앞 1 · 좁은 재리뷰 기본 2) · spec 리뷰 한 라운드의 리뷰어 2
SCALE_TAIL = ("spec 리뷰는 라운드마다 리뷰어 agent 둘 이상, 엔진의 재리뷰 상한까지(사용자가 더 열 수 있다) · "
              "구현 안 agent 수는 task 수에 따라 — 상한 없음")
NO_STEP = "걸음 없음 — 차례 표에 이 단계가 없다"
TASKS_RC4 = "로드맵이 아직 기본 브랜치에 없다 — 손 절차 1 의 대신 계산을 쓴다"
CLAIM_NEW, CLAIM_HELD = "acquired", "held"   # `ledger claim` 이 rc 0 으로 내는 두 낱말
TAKEN_FROM = "이전 주인: "
PR_SUMMARY = "PR 캐시: "   # `ledger pr-refresh` 가 끝에 내는 한 줄의 머리
PROGRESS_STAMP = re.compile(r" · 마지막 고침 ([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2})\(")
ENSURE_OK = ("만들었다 — ", "있다 — ")
TOUCH_HEAD = "다른 로드맵과 닿는 것 (계산 "
TOUCH_NONE = "- 닿는 것 없음"
TOUCH_INFO = ("- 예약 겹침: ", "- 바꾼 파일 겹침: ", "- 기본 브랜치의 움직임: ", "- 이 기계에서 도는 스위트: ")
WAITING_HEAD = "사용자를 기다리는 질문 (오래된 순)"
QUIET_TAIL = " · 기다리는 질문 없음   (STATUS "
RULES_ZERO = "0줄"
NEEDED = ("STATUS", "다른 로드맵과 닿는 것", "사용자를 기다리는 질문")   # 이상 없음 꼴의 현황 화면에 있어야 할 줄
NOTHING_TO_RECLAIM = "거둘 것 없음"   # `reclaim.py sweep` 이 지울 것도 남길 것도 없을 때 내는 한 줄
RECLAIM_UNREAD = 4   # `reclaim.py` 가 레포를 읽지 못했을 때의 종료 코드
# 거두기가 스스로 정한 시간에 마지막 지우기와 그 뒤의 확인을 더한 것 — 이보다 먼저 끊으면 지우는 도중에 끊긴다
RECLAIM_WAIT = reclaim.BUDGET_S + reclaim.REMOVE_S + 3 * reclaim.COMMAND_S
LOWERED = PREFIX + "내린 줄 "   # `waiting lower-others` 가 끝에 내는 한 줄의 머리


class Stop(Exception):
    def __init__(self, segment, reason, rc, raw=()):
        super().__init__(reason)
        self.segment, self.reason, self.rc, self.raw = segment, reason, rc, list(raw)


def say(line=""):
    print(line, flush=True)


def indented(lines):
    for ln in lines:
        say(INDENT + ln if ln else "")


def segment(name, text):
    say("%s — %s" % (name, text))


def anomaly(name, text, raw):
    segment(name, "이상: " + text)
    indented(raw)


CUT_OFF, NOT_RUN = 124, 127   # 자식의 종료 코드가 없을 때 `run` 이 내는 것


def run(argv, timeout=None):
    """(rc, 표준 출력 줄들, 표준 오류 줄들) — 부른 곳을 작업 폴더로. timeout(초)을 넘기면 끝내고 CUT_OFF 와 그때까지 낸 줄이다."""
    try:
        p = subprocess.run(argv, capture_output=True, encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired as exc:   # 낸 글은 encoding 을 줘도 바이트로 온다
        out, err = ((t or b"").decode("utf-8", "replace").splitlines() for t in (exc.stdout, exc.stderr))
        return CUT_OFF, out, err + ["%g초 안에 끝나지 않아 멈췄다" % timeout]
    except OSError as exc:
        return NOT_RUN, [], ["실행하지 못했다 — %s" % exc]
    return p.returncode, p.stdout.splitlines(), p.stderr.splitlines()


def script(name, *args, timeout=None):
    return run([sys.executable, str(HERE / name), *args], timeout)


def reason_of(lines, rc):
    """멈춘 사유 한 줄 — 스크립트의 알림 줄(`[spec-distill] …`)이 있으면 그 첫 줄, 없으면 첫 글 줄."""
    said = [ln.strip()[len(PREFIX):] for ln in lines if ln.strip().startswith(PREFIX)]
    plain = [ln.strip() for ln in lines if ln.strip()]
    return (said or plain or ["종료 코드 %d" % rc])[0]


def sd_command(name, *args):
    return 'python3 "%s"/scripts/%s %s' % (SD, name, " ".join(args))


# ── 구간 ─────────────────────────────────────────────────────────────────────

def seg_place():
    rc1, top, e1 = run(["git", "rev-parse", "--show-toplevel"])
    rc2, wl, e2 = run(["git", "worktree", "list", "--porcelain"])
    if rc1 or rc2 or not top or not wl:
        anomaly("자리", "어디인지 읽지 못했다", top + e1 + wl + e2)
        return os.getcwd()
    main = wl[0][len("worktree "):] if wl[0].startswith("worktree ") else wl[0]
    if os.path.realpath(top[0]) == os.path.realpath(main):
        segment("자리", "메인 체크아웃")
    else:
        segment("자리", "worktree 안에서 시작했다(%s) — 여기서도 지휘한다" % top[0])
    return top[0]


def seg_fetch():
    rc, out, err = run(["git", "fetch", "origin"])
    if rc:
        anomaly("원격 받기", "받지 못했다(종료 코드 %d)" % rc, out + err)
    else:
        segment("원격 받기", "됨")


def task_view(roadmap):
    """(보고 | None, 작업 목록 줄들, 표준 오류 글, rc) — `control_plane.py show --tasks` 와 같은 계산."""
    try:
        v = CP.gather(os.getcwd(), roadmap, CP.Deadline(CP.SHOW_BUDGET), {})
    except CP.TimedOut as exc:
        return None, [], CP.clean("검사 불가 — 시간 초과(%s, %d초)" % (exc, CP.SHOW_BUDGET)), 3
    except Exception as exc:  # noqa: BLE001 — 계산이 죽어도 맞추기는 끝까지 간다
        return None, [], CP.clean("검사 불가 — 내부 오류(%s: %s)" % (type(exc).__name__, exc)), 3
    shown = v["select_error"] or (v.get("no_default") if not v["items"] else None)
    out, err, rc = CP.tasks_output(v["items"], shown)
    return (v["items"][0][1] if rc == 0 else None), out, err, rc


def work_items(report, lines):
    """[(작업 목록의 제목, 걸음을 고를 단계, 끝인가, 블록 | None)] — tasks_output 이 탭 있는 줄을 낸 차례(블록 · 과제 · 로드맵
    밖 줄) 그대로. 일부 머지 블록은 지금 브랜치의 단계로 걸음을 고르고, 지금 브랜치가 없을 때만 「일부 머지」 그대로다."""
    blocks = report.get("blocks") or []
    jobs = report.get("jobs") or []
    outside = [w for w in (report.get("machine") or {}).get("작업") or [] if w["에픽"] == CP.OUTSIDE]
    sources = ([(CP.active_stage(b) or b.get("stage"), b.get("stage") in RS.DONE, b) for b in blocks]
               + [(j.get("stage"), j.get("stage") in RS.DONE, None) for j in jobs]
               + [(w["단계"], w["단계"] in cs.WORK_DONE, None) for w in outside])
    titles = [ln.split("\t", 1)[0] for ln in lines if "\t" in ln]
    if len(titles) != len(sources):
        return None
    return [(t, stage, done, b) for t, (stage, done, b) in zip(titles, sources)]


def tasks_of(roadmap):
    """(보고 | None, 작업 목록 줄들, 일들 | None, 표준 오류 글, rc)."""
    report, lines, err, rc = task_view(roadmap)
    return report, lines, (work_items(report, lines) if report is not None else None), err, rc


def seg_tasks(roadmap):
    report, lines, items, err, rc = tasks_of(roadmap)
    if rc == 0 and report is not None and items is not None:
        counts = "에픽 %d · 끝나지 않은 일 %d" % (len(report.get("blocks") or []), sum(1 for it in items if not it[2]))
        if err:   # 레포 설정 경고 — PR 캐시를 고친 뒤 다시 셀 때는 같은 줄이라 내지 않는다
            anomaly("작업 목록", counts + " · 알림이 있다", err.splitlines())
        else:
            segment("작업 목록", counts)
    elif rc == 0:
        anomaly("작업 목록", "작업 목록 줄을 일과 맞추지 못했다", lines + err.splitlines())
    else:
        anomaly("작업 목록", TASKS_RC4 if rc == 4 else "검사 불가(종료 코드 %d)" % rc, lines + err.splitlines())
    return report, lines, items


def seg_marker(roadmap, given, takeover):
    """(세션, 처음인가)."""
    try:
        with contextlib.redirect_stderr(io.StringIO()):   # 해결자의 영어 한 줄은 이 명령의 꼴이 아니다
            sid = L.session_or_fail(given)
    except L.Fail as exc:
        raise Stop("표지", str(exc), exc.rc)
    rc, out, err = script("conductor_ledger.py", "takeover" if takeover else "claim", "--roadmap", roadmap, "--session", sid)
    if rc:
        raise Stop("표지", reason_of(out + err, rc), rc, out + err)
    last = out[-1].strip() if out else ""
    if takeover:
        prev = last.rpartition(TAKEN_FROM)[2] if TAKEN_FROM in last else last
        verdict, first = "넘겨받았다(이전 주인 %s)" % prev, True
    elif last == CLAIM_NEW:
        verdict, first = "새로 잡았다", True
    elif last == CLAIM_HELD:
        verdict, first = "이 세션이 쥐고 있다", False
    else:
        anomaly("표지", "원장이 모르는 낱말을 냈다", out + err)
        return sid, False
    if out[:-1] or err:   # 원장의 알림(옛 레포 설정 줄을 지웠다 · 상태 루트 알림 …)은 한 번만 나온다 — 삼키지 않는다
        anomaly("표지", verdict + " · 알림이 있다", out + err)
    else:
        segment("표지", verdict)
    return sid, first


def seg_default(roadmap, sid):
    rc, out, err = script("repo_defaults.py", "default-branch", "--check-remote")
    if rc:
        _rc, rout, rerr = script("conductor_ledger.py", "release", "--roadmap", roadmap, "--session", sid)
        raise Stop("기본 브랜치", reason_of(err + out, rc), rc, out + err + rout + rerr)
    name = out[-1].strip() if out else ""
    if err:
        anomaly("기본 브랜치", "%s — 원격과 대조하지 못했다" % name, out + err)
    else:
        segment("기본 브랜치", name)


def seg_windows(roadmap, sid):
    """다른 세션이 「질문 창」 으로 건 줄을 내린다 — 표지를 쥐지 않은 세션은 답을 받아도 적지 못한다(설계 §3.5). 멈추지 않는다."""
    name = "앞 세션의 질문 창"
    rc, out, err = script("conductor_status.py", "waiting", "lower-others", "--roadmap", roadmap, "--session", sid)
    if rc:
        anomaly(name, "내리지 못했다(종료 코드 %d)" % rc, out + err)
        return
    last = out[-1] if out else ""
    n = last[len(LOWERED):] if last.startswith(LOWERED) else ""
    if err or not n.isdigit() or int(n) != len(out) - 1:
        anomaly(name, "명령이 모르는 꼴을 냈다", out + err)
    elif int(n) == 0:
        segment(name, "없음")
    else:
        anomaly(name, "내렸다 %s — 자리 글의 「열어 둔 질문」 을 보고 다시 묻는다" % n, out)


def pr_rows(root, roadmap):
    """{(브랜치, 번호): 상태} — 「PR 0개」 줄은 빼고. 읽지 못하면 사유 글."""
    try:
        rows = L.load(root, roadmap)["PR"]
    except Exception as exc:  # noqa: BLE001 — 견주지 못한 것으로 낸다
        return str(exc)
    return {(r["브랜치"], r["번호"]): r["상태"] for r in rows if r["번호"] != cs.NO_PR}


PR_RUN_COLUMNS = ("확인한 때", "쓴 세션")   # 갱신 때마다 바뀌는 칸 — conductor_ledger 의 pr-refresh · pr-record 가 쓴다. 견줄 때 이것만 뺀다


def pr_facts(root, roadmap):
    """캐시 줄들(정렬)에서 갱신 때마다 바뀌는 칸만 뺀 나머지 전부. 칸을 열거하지 않으므로 단계 계산이 읽는 칸이
    늘어도 따라온다 — 틀려도 「한 번 더 센다」 쪽으로만 틀린다. 읽지 못하면 사유 글."""
    try:
        rows = L.load(root, roadmap)["PR"]
    except Exception as exc:  # noqa: BLE001 — 견주지 못한 것으로 낸다
        return str(exc)
    return sorted(tuple(sorted((k, v) for k, v in r.items() if k not in PR_RUN_COLUMNS)) for r in rows)


def seg_pr(root, roadmap, sid):
    """캐시가 바뀌었는가 — 갱신 때마다 바뀌는 칸(확인한 때 · 쓴 세션)을 뺀 칸이 하나라도 바뀌었으면
    끝 묶음은 작업 목록을 다시 센다. 보이는 「고쳤다」 목록은 상태가 바뀐 줄만 싣는다."""
    before, facts_before = pr_rows(root, roadmap), pr_facts(root, roadmap)
    rc, out, err = script("conductor_ledger.py", "pr-refresh", "--roadmap", roadmap, "--session", sid)
    if rc == 3:
        raise Stop("PR 캐시", reason_of(out + err, rc), rc, out + err)
    after, facts_after = pr_rows(root, roadmap), pr_facts(root, roadmap)
    raw = out + err
    odd = rc != 0 or err or any(not ln.startswith(PR_SUMMARY) for ln in out)
    if isinstance(before, str) or isinstance(after, str):
        anomaly("PR 캐시", "캐시를 견주지 못했다 — %s" % (before if isinstance(before, str) else after), raw)
        return True
    changed = ["%s %s %s → %s" % (br, no, before.get((br, no), "없음"), after.get((br, no), "없음"))
               for br, no in sorted(set(before) | set(after)) if before.get((br, no)) != after.get((br, no))]
    if changed:
        anomaly("PR 캐시", "고쳤다 — " + " · ".join(changed), raw)
    elif odd:
        anomaly("PR 캐시", "알림이 있다(종료 코드 %d)" % rc, raw)
    else:
        segment("PR 캐시", "달라진 것 없음")
    return bool(changed) or facts_before != facts_after


def _status_block(lines):
    """show 출력 머리의 STATUS 글 — (끝 자리, 이상 줄들). STATUS 가 아니면 그 머리 줄을 이상으로."""
    if not lines or not lines[0].startswith(CS.TITLE_HEAD):
        return 1, [ln for ln in lines[:1] if ln]
    last = "## " + CS.STATUS_SECTIONS[-1]
    end = next((i for i, ln in enumerate(lines) if ln == last), None)
    if end is not None:
        end = next((i for i in range(end + 1, len(lines)) if not lines[i].startswith("- ")), len(lines))
    try:
        status = CS.parse_status("\n".join(lines[:end]) + "\n") if end is not None else None
    except CS.StatusError:
        status = None
    if status is None:
        stop = next((i for i, ln in enumerate(lines) if ln.startswith(TOUCH_HEAD)), len(lines))
        return stop, [ln for ln in lines[:stop] if ln]
    odd = ["- " + q for q in status.sections["기다리는 질문"] if q != CS.NONE_LINE]
    odd += ["## %s: %s" % (CS.STATUS_SECTIONS[-1], r) for r in status.sections[CS.STATUS_SECTIONS[-1]] if r != RULES_ZERO]
    return end, odd


def read_view(lines, info=None):
    """(기다리는 질문 수, 닿는 것 수, 이상 줄들, 빠진 줄들) — 아는 「이상 없음」 꼴이 아닌 줄은 모두 이상이고,
    이상 없음 꼴에 있어야 할 줄(`NEEDED`)이 빠져도 이상이다. `info` 를 주면 정보 줄(닿는 것)의 자리를 거기에 담는다."""
    end, odd = _status_block(lines)
    waiting = touch = 0
    part = "head"
    seen = {NEEDED[0]} if lines and lines[0].startswith(CS.TITLE_HEAD) else set()
    for i, ln in enumerate(lines[end:], end):
        if ln.startswith(TOUCH_HEAD):
            part = "touch"
            seen.add(NEEDED[1])
            continue
        if ln == WAITING_HEAD:
            part = "waiting"
            seen.add(NEEDED[2])
            continue
        if part == "head" and ln == "":
            continue
        if part == "touch" and ln == TOUCH_NONE:
            continue
        if part == "touch" and ln.startswith(TOUCH_INFO):
            touch += 1
            if info is not None:
                info.append(i)
            continue
        if part == "waiting" and (ln == "- " + CS.NONE_LINE or QUIET_TAIL in ln or ln.endswith(" · " + CB.NO_BRANCH)):
            continue
        if part == "waiting" and ln.startswith("- ") and "부터" in ln:
            waiting += 1
        odd.append(ln)
    return waiting, touch, odd, [n for n in NEEDED if n not in seen]


def _off_view(outs, show):
    """상태 브랜치를 꺼 둔 레포의 꼴인가 — ensure · sync 가 `[spec-distill] <꺼져 있다>` 한 줄씩이고 show 의 첫 줄이 그 글이면
    (닿는 것 수, 이상 줄들, 빠진 줄들, 정보 줄 자리)를 show 의 나머지(닿는 것 절)에서 읽고, 아니면 None."""
    if any(o != [PREFIX + CB.OFF_NOTE] for o in outs) or not show or show[0] != CB.OFF_NOTE:
        return None
    info = []
    _w, touch, odd, missing = read_view(show[1:], info)
    return touch, odd, [m for m in missing if m == NEEDED[1]], [i + 1 for i in info]


def seg_state_branch(roadmap, sid):
    odd, raw, outs = [], [], []
    for args, ok in ((("conductor_branch.py", "ensure", "--roadmap", roadmap, "--session", sid), ENSURE_OK),
                     (("conductor_status.py", "sync", "--roadmap", roadmap, "--session", sid), (CS.UNCHANGED,))):
        rc, out, err = script(*args)
        if rc in (3, 5):
            raise Stop("상태 브랜치", reason_of(err + out, rc), rc, raw + out + err)
        raw += out + err
        outs.append(out + err + (["종료 코드 %d" % rc] if rc else []))
        if rc:
            odd.append("%s %s 종료 코드 %d" % (args[0], args[1], rc))
        odd += [ln for ln in out + err if not (ln.startswith(PREFIX) and ln[len(PREFIX):].startswith(ok))]
    rc, out, err = script("conductor_status.py", "show", "--roadmap", roadmap)
    if rc in (3, 5):
        raise Stop("상태 브랜치", reason_of(err + out, rc), rc, raw + out + err)
    off = None if rc or err else _off_view(outs, out)
    info = []
    if off is not None:   # 꺼 둔 레포 — 세 명령의 꺼짐 줄은 아는 꼴이고, 있어야 할 줄은 닿는 것 절 하나다
        touch, odd, missing, info = off
        head, notes = "꺼져 있다", []
    else:
        waiting, touch, seen, missing = read_view(out, info)
        odd += seen + err + (["conductor_status.py show 종료 코드 %d" % rc] if rc else [])
        head = "기다리는 질문 %d" % waiting
        notes = [ln for ln in odd if ln.startswith("conductor_")]
    notes += ["빠진 줄: " + " · ".join(missing)] if missing else []
    if odd or missing:   # 원문은 이 구간이 부른 세 명령의 출력 — 정보 줄(닿는 것)만 빼고, 그 수는 아래 한 줄이 낸다
        skip = set(info)
        anomaly("상태 브랜치", " · ".join([head] + notes), raw + [ln for i, ln in enumerate(out) if i not in skip] + err)
    else:
        segment("상태 브랜치", head)
    say("다른 로드맵과 닿는 것 %d개 — 다시 보기: %s" % (touch, sd_command("conductor_status.py", "show", "--roadmap", roadmap)))


def machine_of(root, roadmap):
    try:
        return L.load(root, roadmap), None
    except Exception as exc:  # noqa: BLE001 — 읽지 못한 사유로 낸다
        return None, str(exc)


def layout_of(report):
    """작업 목록 보고의 형식 — 보고가 없으면 None(모름), layout 이 없으면 옛 형식."""
    return None if report is None else (report.get("layout") or LAYOUT_OLD)


def report_of(root, roadmap, epic, layout):
    """「결과」 글. 옛 형식은 에픽 보고 폴더 바로 아래의 일반 파일 수 — 폴더를 만들지 않고 링크를 따라가지 않는다.
    team 형식의 결과 파일은 과제 브랜치의 과제 폴더 안 결과 폴더에 있어 그 자리를 가리키고, 형식을 모르면 그렇게 낸다."""
    if layout == TL.LAYOUT_TEAM:
        return REPORT_TEAM
    if layout != LAYOUT_OLD:
        return REPORT_UNREAD
    try:
        if not set(epic) <= L.NAME_CHARS or epic in ("", ".", ".."):
            return REPORT_NONE   # `resource-dir` 이 만들지 않는 이름 — 그 폴더는 있을 수 없다
        rep = L.mpath(root, roadmap).parent / L.FILES_DIR / REPORT_KIND / epic
        if rep.is_symlink() or not rep.is_dir():
            return REPORT_NONE
        return REPORT_SEEN % sum(1 for p in rep.iterdir() if p.is_file() and not p.is_symlink())
    except OSError as exc:
        return "결과: 에픽 보고 폴더를 읽지 못했다 — %s" % type(exc).__name__


def parents_of(terms):
    return ", ".join(sorted({str(t.get("parent") or "(없음)") for t in terms}))


def worker_line(row, same, me, root, roadmap, layout):
    """표의 한 줄과 같은 이름의 터미널들 — 어긋난 줄 하나(내 산 자식이 있으면 None). 「지울 줄」 은 같은 이름의 터미널이
    모두 끝났고 그중 부모가 나인 것이 있을 때만 낸다 — 남의 산 터미널이나 상태 모를 터미널이 하나라도 있으면 내지 않는다."""
    cells = "%s · %s · %s" % (row["이름"], row["에픽"], row["일"])
    result = report_of(root, roadmap, row["에픽"], layout)
    if not same:
        return "견줄 줄: %s · %s" % (cells, result)   # 목록에 이름이 없다 — 하니스 하위 agent 줄(설계 §3.6)
    mine = [t for t in same if t.get("parent") == me]
    others = [t for t in same if t.get("parent") != me]
    if any(t.get("state") == HC_LIVE for t in mine):
        return None
    others_live = [t for t in others if t.get("state") == HC_LIVE]
    odd = []
    for t in mine + others:
        if t.get("state") not in (HC_LIVE, HC_FINISHED) and str(t.get("state")) not in odd:
            odd.append(str(t.get("state")))
    mine_odd = any(t.get("state") != HC_FINISHED for t in mine)
    if mine_odd:   # 상태 모를 내 터미널이 이 줄의 담당자일 수 있다 — 남의 산 터미널은 꼬리로 함께 보인다
        tail = " · 같은 이름의 살아 있는 터미널은 부모 %s" % parents_of(others_live) if others_live else ""
        return "모르는 터미널 상태: %s · %s%s" % (row["이름"], ", ".join(odd), tail)
    if others_live:   # 내 터미널이 끝났어도 같은 이름의 남의 산 터미널이 이 줄의 담당자일 수 있다(설계 AC19)
        return "다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: %s · 부모 %s" % (cells, parents_of(others_live))
    if odd:
        return "모르는 터미널 상태: %s · %s" % (row["이름"], ", ".join(odd))
    if mine:
        return "지울 줄(터미널 끝남): %s · %s" % (cells, result)
    # 남의 끝난 터미널뿐이다 — 같은 이름의 다른 로드맵 담당자일 수 있어 지울 줄로 확정하지 않는다
    return "견줄 줄: %s · %s · 같은 이름의 끝난 터미널은 부모 %s — 내 자식이 아니다" % (cells, result, parents_of(others))


def seg_workers(machine, why, root, roadmap, layout):
    if machine is None:
        anomaly("세션 담당자", "기계 상태를 읽지 못했다", [why])
        return
    rows = machine[AGENTS]
    if not shutil.which("hc"):
        segment("세션 담당자", "hc 없음 — 표의 줄 %d 은 하니스 agent 목록과 견줄 줄" % len(rows))
        return
    # 주소가 비었으면(hc 터미널이 아니다) 내 자식은 없다 — 빈 값을 그대로 쓰면 부모가 빈 터미널이 내 것으로 맞는다
    me = NOTE.terminal_here() or object()
    rc, out, err = run(["hc", "ls", "--json", "--all"])
    try:
        terms = json.loads("\n".join(out))["terminals"] if rc == 0 else None
        mine = [t for t in terms if t.get("parent") == me]
    except (ValueError, KeyError, TypeError, AttributeError):
        mine = None
    if mine is None:
        anomaly("세션 담당자", "hc ls 를 읽지 못했다(종료 코드 %d)" % rc, out + err)
        return
    kids = [t for t in mine if t.get("state") == HC_LIVE]
    table = {r["이름"] for r in rows}
    odd = [ln for ln in (worker_line(r, [t for t in terms if t.get("name") == r["이름"]], me, root, roadmap, layout)
                         for r in rows) if ln]
    for t in mine:
        if t.get("name") in table:
            continue
        name = t.get("name") or "(이름 없음)"
        if t.get("state") == HC_LIVE:
            odd.append("표에 없는 내 자식: %s %s %s" % (t.get("address"), name, t.get("status") or t.get("state")))
        elif t.get("state") == HC_FINISHED:
            odd.append("표에 없는 끝난 내 자식: %s %s" % (t.get("address"), name))
        else:
            odd.append("모르는 터미널 상태: %s · %s" % (name, t.get("state")))
    head = "표 %d · 내 자식 %d · 어긋남 %d" % (len(rows), len(kids), len(odd))
    if odd:
        anomaly("세션 담당자", head, odd)
    else:
        segment("세션 담당자", head)


def seg_suite(roadmap):
    rc, out, err = script("conductor_ledger.py", "suite-lock", "--roadmap", roadmap)
    if rc or len(out) < 2:
        anomaly("스위트 잠금", "읽지 못했다(종료 코드 %d)" % rc, out + err)
    else:
        segment("스위트 잠금", out[1])


def seg_progress(roadmap):
    rc, out, err = script("conductor_ledger.py", "progress", "--roadmap", roadmap)
    rows = out[1:]
    stamps = [m.group(1) for m in (PROGRESS_STAMP.search(ln) for ln in rows) if m]
    again = sd_command("conductor_ledger.py", "progress", "--roadmap", roadmap)
    if rc or err or len(stamps) != len([r for r in rows if r != "실행 원장 없음"]):
        anomaly("실행 원장", "읽지 못한 원장이 있다(종료 코드 %d) — 다시 보기: %s" % (rc, again), out + err)
    elif not stamps:
        segment("실행 원장", "없음")
    else:
        segment("실행 원장", "%d개 · 가장 늦은 고침 %s — 다시 보기: %s" % (len(stamps), max(stamps), again))


def _told(fn, *args):
    """fn 이 낸 줄들과 그것이 화면에 낸 줄들. 어떤 실패도 한 줄이다 — 거두기는 맞추기를 멈추지 않는다."""
    said = io.StringIO()
    try:
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            lines = fn(*args)
    except Exception as exc:  # noqa: BLE001
        lines = ["장부의 자원 줄을 맞추지 못했다 — " + " ".join(("%s: %s" % (type(exc).__name__, exc)).split())]
    return said.getvalue().splitlines() + lines


def seg_reclaim(root, roadmap, sid):
    """끊겨 남은 자리를 거두고, 늦게 생긴 워크트리를 적고, 없어진 자리의 자원 줄을 뺀다. 거두기가 먼저다 — 주인 기록이 없던 자리는 이번에
    지우지 않고, 지금 적은 기록으로 다음 시작부터 가린다(AC11)."""
    rc, out, err = script("reclaim.py", "sweep", "--repo", root, timeout=RECLAIM_WAIT)
    said = _told(L.adopt_worktrees, root, roadmap, sid) + _told(L.settle_resources, root, roadmap, sid)
    raw = out + err + list(dict.fromkeys(said))   # 장부를 읽지 못하면 둘이 같은 까닭을 낸다
    if raw == [NOTHING_TO_RECLAIM] and not rc:
        return segment("거두기", NOTHING_TO_RECLAIM)
    if rc in (RECLAIM_UNREAD, NOT_RUN) and not out:
        text = "거두지 못했다(종료 코드 %d)" % rc
    elif rc == CUT_OFF:
        text = "도중에 끊었다 — 아래 줄 말고 더 거둔 것이 있는지는 모른다"
    elif rc or not out:
        text = "끝까지 돌았는지 모른다(종료 코드 %d) — 아래 줄 말고 더 거둔 것이 있는지도 모른다" % rc
    elif out == [NOTHING_TO_RECLAIM]:
        text = "%s · 알릴 줄 %d" % (NOTHING_TO_RECLAIM, len(raw) - 1)
    else:
        text = "거둔 것이나 남긴 것이 있다"
    anomaly("거두기", text, raw)


def seg_orphans(roadmap):
    rc, out, err = script("conductor_ledger.py", "orphans", "--roadmap", roadmap)
    if rc or err or len(out) != 1 or "\t" in out[0]:
        anomaly("주인 모를 worktree", "있다(%d)" % sum(1 for ln in out if "\t" in ln), out + err)
    else:
        segment("주인 모를 worktree", "없음")


def seg_version():
    rc, out, err = script("conductor_ledger.py", "version", "--plugin-json", str(SD / ".claude-plugin" / repo_defaults.VERSION_FILE))
    if rc or err:
        anomaly("판 차이", "있다", out + err)
    else:
        segment("판 차이", "없음")


def note_dir(roadmap):
    """기계 상태 폴더 — 얻지 못하면 None."""
    try:
        return L.mpath(L.top(), roadmap).parent
    except Exception:  # noqa: BLE001 — 지난 시간 · 자리 글은 모름으로 낸다
        return None


def elapsed_of(mdir):
    """기계 상태를 마지막으로 쓴 때부터 지난 초 — 셀 수 없거나 읽다 예외가 나면 None."""
    if mdir is None:
        return None
    try:
        last = NOTE.last_write(mdir)
    except Exception:  # noqa: BLE001 — 권한 오류 같은 OSError 도 모름으로
        return None
    return None if last is None else time.time() - last


def seg_note(roadmap, mdir, elapsed):
    """지난 시간 · 자리 글 — 자리 글 보기 명령과 같은 함수가 낸 줄 그대로."""
    mdir = mdir if mdir is not None else note_dir(roadmap)
    try:
        lines = NOTE.view_lines(mdir, elapsed, NOTE.terminal_here())
    except Exception as exc:  # noqa: BLE001 — 폴더를 못 얻었거나 예상 밖 예외 — 맞추기는 끝까지 간다
        # 첫 줄(지난 시간)은 elapsed 만으로 정해진다 — 자리 글이 놓일 수 없는 자리로 그 줄만 받는다
        lines = NOTE.view_lines(Path(os.devnull), elapsed, "")[:1]
        lines.append("자리 글 — 이상: 읽지 못했다 — %s: %s" % (type(exc).__name__, exc))
    for ln in lines:
        say(ln)


def seg_toc():
    try:
        return TOC.load(SD)
    except TOC.TocError as exc:
        why = str(exc)
    except Exception as exc:  # noqa: BLE001 — 표를 못 읽어도 맞추기는 끝까지 간다
        why = "%s: %s" % (type(exc).__name__, exc)
    segment("차례", "이상: 표를 읽지 못했다 — %s" % why)
    return None


# ── 끝 묶음 ──────────────────────────────────────────────────────────────────

def order_of(blocks):
    """남은 에픽을 의존 차례로 — 같은 자리는 로드맵 차례."""
    left = [b.get("id") for b in blocks]
    deps = {b.get("id"): [d for d in b.get("deps") or [] if d in left] for b in blocks}
    out = []
    while left:
        ready = [e for e in left if all(d in out for d in deps[e])] or left[:1]
        out.append(ready[0])
        left.remove(ready[0])
    return out


def scale_line(report):
    if report is None:
        return "셀 수 없음 — 작업 목록을 읽지 못했다"
    left = [b for b in report.get("blocks") or [] if b.get("stage") not in RS.DONE]
    ids = [b.get("id") for b in left]
    return "남은 에픽 %d(%s) · agent 약 %d · 순서 %s · %s" % (
        len(ids), " · ".join(ids), AGENTS_PER_EPIC * len(ids),
        " → ".join(order_of(left)) or "없음", SCALE_TAIL)


def step_tail(toc, stage):
    if toc is None:
        return ""
    s = TOC.step_for(toc, stage or "")
    if s is None:
        return " → " + NO_STEP
    return " → 걸음 %d %s · %s" % (s.number, s.name, TOC.resolve(SD, s.guide))


def counts(sec, row):
    """걸음 6 이 치우는 줄인가 — 끝나지 않은 작업 줄 · 종류가 worktree 인 자원 줄 · 살아 있는 agent 줄."""
    if sec == "작업":
        return row["단계"] not in cs.WORK_DONE
    if sec == "자원":
        return row["종류"] == LEFT_KIND
    return True


def left_rows(machine, epic):
    return [sum(1 for r in machine[sec] if r["에픽"] == epic and counts(sec, r)) for sec in LEFT_ROWS]


def closing(roadmap, report, lines, items, machine, toc, recount=None):
    """끝 묶음. `recount` 는 PR 캐시를 고친 뒤 다시 센 작업 목록이 실패했을 때 (종료 코드, 표준 오류 글)."""
    say("규모 — " + scale_line(report))
    if report is not None and report.get("layout") == TL.LAYOUT_TEAM:
        say("리더 묶음 — 이 대화에서 처음이면 돌린다: " + sd_command("start_bundle.py", "--roadmap", roadmap, "--role",
                                                               TL.LEADER_ROLE))
    if items is None and recount is not None:
        say("끝나지 않은 일: 셀 수 없음 — 다시 센 작업 목록을 읽지 못했다(종료 코드 %d)" % recount[0])
        indented((recount[1] or "").splitlines())
    elif items is None:
        say("끝나지 않은 일: 셀 수 없음 — 작업 목록을 읽지 못했다")
    else:
        open_ = [it for it in items if not it[2]]
        say("끝나지 않은 일:" + ("" if open_ else " 없음"))
        for title, stage, _done, _b in open_:
            say("- %s%s" % (title, step_tail(toc, stage)))
        done = [it for it in items if it[2] and it[3] is not None]
        if done and machine is None:
            say("머지 뒤 일이 남은 에픽: 셀 수 없음 — 기계 상태를 읽지 못했다")
        rows = [(it, left_rows(machine, it[3].get("id"))) for it in done] if machine is not None else []
        rows = [(it, n) for it, n in rows if sum(n)]
        if rows:
            say("머지 뒤 일이 남은 에픽:")
            for (title, stage, _d, _b), (a, b, c) in rows:
                say("- %s%s · 남은 줄: 작업 %d · %s 자원 %d · 살아 있는 agent %d" % (title, step_tail(toc, stage), a, LEFT_KIND, b, c))
    for ln in lines:
        if "\t" not in ln and ln.startswith(CP.PARALLEL_LINE_HEAD):
            say(ln)
    say("맞추기 — %s 기준" % datetime.datetime.now().strftime(STAMP))


# ── 명령줄 ───────────────────────────────────────────────────────────────────

def sync(roadmap, given, takeover) -> int:
    mdir = note_dir(roadmap)
    elapsed = elapsed_of(mdir)   # 이 명령의 첫 쓰기(표지 잡기 · 캐시 쓰기) 전에 읽은 값이다(설계 §3.1 · AC15)
    root = seg_place()
    seg_fetch()
    report, lines, items = seg_tasks(roadmap)
    layout = layout_of(report)   # 세션 담당자 구간의 결과 자리 — 다시 센 작업 목록이 실패해도 처음 읽은 형식을 쓴다
    sid, first = seg_marker(roadmap, given, takeover)
    seg_default(roadmap, sid)
    seg_windows(roadmap, sid)
    recount = None
    if seg_pr(root, roadmap, sid):   # 구간 줄은 처음 계산 그대로 두고, 끝 묶음만 고친 캐시로 센다
        report, lines, items, err, rc = tasks_of(roadmap)
        recount = (rc, err) if rc else None
    seg_state_branch(roadmap, sid)
    machine, why = machine_of(root, roadmap)
    seg_workers(machine, why, root, roadmap, layout)
    seg_suite(roadmap)
    seg_progress(roadmap)
    if first:
        seg_reclaim(root, roadmap, sid)
        machine = machine_of(root, roadmap)[0]   # 거두기가 자원 줄을 뺐을 수 있다 — 끝 묶음이 그 줄을 센다
        seg_orphans(roadmap)
        seg_version()
    toc = seg_toc()
    seg_note(roadmap, mdir, elapsed)
    closing(roadmap, report, lines, items, machine, toc, recount)
    return 0


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="conductor_sync.py", description="지휘 걸음 1 의 맞추기를 한 번에 돈다")
    ap.add_argument("--roadmap", required=True)
    ap.add_argument("--session", default=None)
    ap.add_argument("--takeover", action="store_true")
    a = ap.parse_args(argv)
    if not a.roadmap.strip() or a.roadmap.startswith("-"):
        sys.stderr.write("사용법: 로드맵 경로는 비지 않고 - 로 시작하지 않는다\n")
        return 2
    try:
        return sync(a.roadmap, a.session, a.takeover)
    except Stop as exc:
        say("멈춤 — %s: %s" % (exc.segment, exc.reason))
        indented(exc.raw)
        return exc.rc
    except Exception as exc:  # noqa: BLE001 — 예상 밖 예외는 1 로 새지 않게 3 으로 멈춘다
        say("멈춤 — 내부 오류: %s: %s" % (type(exc).__name__, exc))
        return 3


if __name__ == "__main__":
    sys.exit(main())
