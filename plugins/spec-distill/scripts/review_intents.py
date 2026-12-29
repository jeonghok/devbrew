# -*- coding: utf-8 -*-
"""review_intents.py — 통합 리뷰 묶음의 intents.md: 이 PR 과 함께 진행된 다른 에픽들의 설계문서 전문(설계 §5 · 결정 D2.2)."""
from __future__ import annotations

from branch_tip import ancestor_answer
from control_plane import clean
from job_results import NOT_A_FILE
from roadmap_model import DEFAULT_REF, RECEIVED
from roadmap_status import first_added, parse_fp_events
from team_layout import LAYOUT_TEAM

NOT_STARTED = ("대기", "준비")
UNKNOWN = "알 수 없음"
NONE_LINE = "함께 진행된 에픽 없음"
FALLBACK = "기준을 세울 수 없어 갈라진 점(merge-base)으로 쟀다 — %s"
UNVERIFIED = "설계 전 바탕인지 확인하지 못함"
COUNT_LINE = (" · ".join(RECEIVED) + " 에픽 %d개는 이 에픽 설계 전에 끝난 바탕인지 확인하지 못해 실었다 — "
              "머릿줄에 「" + UNVERIFIED + "」")
OUT, IN = "뺀다", "싣는다"


def _one(value) -> str:
    return clean(value).strip()


def _added_events(git_fn, *where):
    """(rc, first_added 가 읽는 이력, 표준 오류 글) — where 는 읽을 이력(`--first-parent` · 끝)."""
    rc, out, err = git_fn("log", *where, "-M", "--diff-filter=AR", "--name-status", "--format=%x00%H")
    return rc, parse_fp_events(out) if rc == 0 else None, err


def _base(report: dict, epic: str, tip: str, git_fn):
    """(기준 커밋, 첫 줄, 경고 또는 None). 기준 커밋을 세우지 못하면 커밋은 None. 이력은 리뷰하는 브랜치의 끝(tip)에서
    읽고, 이름을 바꾼 설계문서는 옛 이름의 추가까지 따라간다(first_added)."""
    me = next((b for b in report.get("blocks") or [] if b.get("id") == epic), None)
    specs = list((me or {}).get("specs") or [])
    if me is None:
        why = "상태 계산에 %s 블록이 없다" % epic
    elif not specs:
        why = "%s 의 설계문서 · 산출물이 없다" % epic
    else:
        rc, events, err = _added_events(git_fn, tip)
        added = {first_added(events or [], p) for p in specs}
        first = next((sha for sha, _c in reversed(events or []) if sha in added), None)   # 설계문서가 여럿이면 가장 오래된 것
        if first:
            return first, "기준 커밋 %s — %s 의 설계문서를 처음 더한 커밋" % (first[:8], epic), None
        why = ("설계문서를 처음 더한 커밋을 읽지 못했다(%s)" % _one(err)[-160:] if rc
               else "%s 의 설계문서를 더한 커밋이 이 브랜치에 없다" % epic)
    rc, out, err = git_fn("merge-base", DEFAULT_REF, tip)
    if rc or not out.strip():
        line = "기준 커밋을 세우지 못해 뺄 수 있는 에픽이 없다 — %s · 갈라진 점도 읽지 못했다(%s)" % (why, _one(err)[-160:])
        return None, line, line
    line = FALLBACK % why
    return out.strip(), line, line


def _first_parent_line(git_fn):
    """기본 브랜치 첫째 부모 줄의 커밋들(새것 먼저). 읽지 못하면 None."""
    rc, out, _e = git_fn("rev-list", "--first-parent", DEFAULT_REF)
    return out.split() if rc == 0 and out.strip() else None


def _before(commit: str, base: str, git_fn):
    """commit 이 base 이거나 그 조상이면 True, 아니면 False, 읽지 못하면 None."""
    rc, _out, err = git_fn("merge-base", "--is-ancestor", commit, base)
    return ancestor_answer(rc, err)


def _memo(memo: dict, key: str, make):
    if key not in memo:
        memo[key] = make()
    return memo[key]


def _entry(tip: str, line: list, git_fn):
    """끝이 기본 브랜치에 처음 든 커밋 — 끝이 첫째 부모 줄에 있으면(빨리 감기) 끝 자체, 아니면 줄에서 끝의 자손인
    가장 오래된 커밋(머지 커밋). 끝이 기본 브랜치에 없거나 읽지 못하면 None."""
    if tip in line:
        return tip
    rc, out, _e = git_fn("rev-list", "--ancestry-path", "%s..%s" % (tip, DEFAULT_REF))
    if rc:
        return None
    after = set(out.split())
    return next((c for c in reversed(line) if c in after), None)


def _by_tips(states: list, base: str, git_fn, memo: dict):
    """브랜치마다 끝이 기본 브랜치에 든 커밋으로 잰다(D2.2) — 하나라도 기준 뒤면 IN, 모두 기준 전이면 OUT,
    끝 · 진입 커밋을 확인하지 못한 브랜치가 남으면 None."""
    unknown = not states
    for s in states:
        if not s.get("merged") or not s.get("tip"):
            unknown = True
            continue
        line = _memo(memo, "line", lambda: _first_parent_line(git_fn))
        entry = _entry(s["tip"], line, git_fn) if line else None
        before = _before(entry, base, git_fn) if entry else None
        if before is False:
            return IN
        unknown = unknown or before is None
    return None if unknown else OUT


def _docs_come_with_merge(b: dict) -> bool:
    """설계문서가 그 에픽 브랜치의 머지로 기본 브랜치에 드는 블록인가 — 묶음 블록이 묶음에서 찾은 설계문서만.
    「브랜치 <설계문서 경로>」 블록과 `산출물:` 칸은 이미 있던 파일을 가리킬 수 있어 아니다."""
    return b.get("kind") == "bundle" and "산출물" not in (b.get("extras") or {})


def _by_docs(specs: list, base: str, git_fn, memo: dict):
    """브랜치가 하나인 머지된 묶음 에픽 — 설계문서를 기본 브랜치 첫째 부모 줄에 처음 더한 커밋이 그 머지다
    (스쿼시 · 리베이스 · 지운 브랜치에도 남는다). 모두 기준 전이면 OUT, 하나라도 기준 뒤면 IN, 못 찾으면 None.
    처음 더한 커밋은 상태 계산의 doc_added 와 같은 규칙(first_added — 이름 바꿈을 따라간다)으로 찾는다."""
    evs = _memo(memo, "events", lambda: _added_events(git_fn, "--first-parent", DEFAULT_REF)[1])
    added = [first_added(evs, p) for p in specs] if evs else []
    if not added or not all(added):
        return None
    verdicts = [_before(a, base, git_fn) for a in added]
    if False in verdicts:
        return IN
    return None if None in verdicts else OUT


def _verdict(b: dict, base, git_fn, memo: dict):
    """이 에픽 설계 전에 끝난 바탕이면 OUT, 함께 진행됐다고 확인되면 IN, 확인하지 못하면 None(싣는다)."""
    specs = list(b.get("specs") or [])
    if base is None or not specs:
        return None
    if any(git_fn("cat-file", "-e", "%s:%s" % (base, p))[0] != 0 for p in specs):
        return IN   # 지금 경로의 글이 기준 트리에 없다 — 이 에픽 설계 뒤에 든 글이다
    states = list(b.get("branch_states") or [])
    verdict = _by_tips(states, base, git_fn, memo)
    single = len(states) == 1 if states else len(b.get("branches") or []) == 1
    if verdict is None and single and b.get("stage") in RECEIVED and _docs_come_with_merge(b):
        verdict = _by_docs(specs, base, git_fn, memo)
    return verdict


RULINGS_HEAD = "판정(결과 파일)"
RULINGS_UNREAD = "셀 수 없음 — 결과 파일의 판정을 읽지 못했다"


def team_rulings(b: dict):
    """team 블록의 (판정 줄들, 셀 수 없는가) — 상태 계산이 결과 파일의 `Ruling:` 줄에서 채운 rulings_archived 를 그대로 쓴다.
    None 은 읽지 못함이다(빈 목록과 다른 사실). 결정 블록은 판정을 읽지 않으므로 (None, False)."""
    if b.get("kind") == "decision":
        return None, False
    got = b.get("rulings_archived")
    return ([RULINGS_UNREAD], True) if got is None else (list(got), False)


def _rulings_tail(b: dict, team: bool) -> list:
    lines, _bad = team_rulings(b) if team else (None, False)
    if lines is None:
        return []
    return ["#### " + RULINGS_HEAD, ""] + lines + [""]


def _section(b: dict, git_fn, warns: list, unverified: bool, team: bool = False, git=None) -> list:
    eid = b.get("id")
    done = b.get("stage") in RECEIVED
    label = (b["stage"] + (" · " + UNVERIFIED if unverified else "")) if done else "열림"
    tree = DEFAULT_REF if done else (b.get("tip") or DEFAULT_REF)
    unknown = None
    if b.get("stage") == UNKNOWN:
        unknown = "단계를 알 수 없다 — %s" % _one(b.get("reason") or "이유 없음")
        warns.append("%s: %s" % (eid, unknown))
    specs = list(b.get("specs") or [])
    if not specs:
        return ["### %s(%s)" % (eid, label), "", unknown or "설계문서 없음", ""] + _rulings_tail(b, team)
    lines = []
    for path in specs:
        lines += ["### %s %s(%s)" % (eid, path, label), ""]
        if unknown:
            lines += [unknown, ""]
        rc, text, err = git_fn("show", "%s:%s" % (tree, path))
        if team and git is not None and git.blob(tree, path) is None:   # git show 는 링크면 경로 글을, 폴더면 목록을 낸다
            rc, err = 1, git.why(tree, path) or err or NOT_A_FILE % path
        if rc:
            why = "읽지 못함 — %s" % (_one(err)[-160:] or "git show rc %d" % rc)
            warns.append("%s %s %s" % (eid, path, why))
            lines += [why, ""]
        else:
            lines += [text, ""]
    return lines + _rulings_tail(b, team)


def uncountable(why) -> tuple:
    """상태 계산이 실패했을 때의 (intents.md 글, 경고 줄들) — 묶음은 멈추지 않는다."""
    line = "함께 진행된 에픽을 셀 수 없다 — %s" % _one(why)
    return line + "\n", [line]


def build(report: dict, epic: str, tip: str, git_fn, git=None) -> tuple:
    """(intents.md 글, 경고 줄들). git_fn(*args) -> (rc, stdout, stderr) 는 레포에 묶이고 LC_ALL=C 로 도는 git, git 은
    새 형식의 문서를 읽는 `roadmap_status.Git.without_links` 다."""
    warns = []
    base, first, warn = _base(report, epic, tip, git_fn)
    if warn:
        warns.append(warn)
    body, memo, n_unverified = [], {}, 0
    for b in report.get("blocks") or []:
        if b.get("id") == epic or b.get("stage") in NOT_STARTED:
            continue
        verdict = _verdict(b, base, git_fn, memo)
        if verdict == OUT:
            continue
        unverified = verdict is None and b.get("stage") in RECEIVED
        n_unverified += unverified
        body += _section(b, git_fn, warns, unverified, report.get("layout") == LAYOUT_TEAM, git)
    if not body:
        return "%s\n%s\n" % (first, NONE_LINE), warns
    head = [first]
    if n_unverified:
        head.append(COUNT_LINE % n_unverified)
        warns.append(COUNT_LINE % n_unverified)
    return "\n".join(head + [""] + body).rstrip("\n") + "\n", warns
