"""worktree 주인 기록을 적고(`record` · 담당자 등록은 `assign`) 지운다 — 형제 링크 workspace.py 를 부른다.

기록은 덤이다. import 실패 · 예외 · rc≠0 은 경고 한 줄만 표준 오류로 내고 부른 쪽은 하던 일을 잇는다(AC5).
표준 출력 · 부른 쪽의 종료 코드는 건드리지 않는다. 약속은 shared/workspace/workspace-convention.md.
"""
from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path
from typing import Callable, List, Optional, Tuple

WHOLE_EPIC = "에픽"   # 에픽 워크트리를 만들 때 적는 목적 — 그 에픽의 어느 일을 맡겨도 맞는 기록이다
KEEP_TMP_WORKS = ("계획", "구현", "머지 준비")   # 이 일의 임시 폴더는 머지 뒤 에픽 정리까지 둔다 — 일 칸이 이 낱말로 시작한다


def work_text(work: Optional[str]) -> str:
    """일 칸의 글 — 한글을 합치고 앞뒤 빈칸을 뺀다. 글자가 없으면(장부의 빈 칸은 `-` 다) 빈 글이다."""
    text = unicodedata.normalize("NFC", work or "").strip()
    return text if any(c.isalnum() for c in text) else ""


JOIN = " — "


def keeps_tmp(work: Optional[str]) -> bool:
    """이 일을 한 담당자의 임시 폴더를 남기나. 빈 칸과 에픽 전체의 기록은 무슨 일인지 모르는 것이라 남긴다."""
    text = work_text(work)
    return text.startswith(KEEP_TMP_WORKS) or text.partition(JOIN)[0] in ("", WHOLE_EPIC)


def with_text(work: str, text: Optional[str]) -> str:
    """남기는 일 work 를 있던 글 앞에 붙인 것(`구현 — 조사`) — `keeps_tmp` 가 앞의 일을 읽고, 있던 글은 뒤에 남는다."""
    return work + JOIN + (text or "").strip() if work and work_text(text) else work


def without_work(text: Optional[str], work: str) -> Optional[str]:
    """`with_text(work, 있던 글)` 이 낸 글이면 그 있던 글, 아니면 None."""
    text, head = work_text(text), work_text(work) + JOIN
    return text[len(head):] if head != JOIN and text.startswith(head) else None


def _is_work(recorded: Optional[str], work: str) -> bool:
    """기록의 목적이 이 일인가."""
    return work_text(recorded) == work_text(work)


def _warn(verb: str, why: str) -> None:
    _say("주인 기록을 %s 못했다" % ("남기지" if verb == "own" else "지우지"), why)


def _say(what: str, why: str) -> None:
    why = (str(why).strip().splitlines() or [""])[0]
    print("[spec-distill] %s — 계속한다: %s" % (what, why), file=sys.stderr)


NAMELESS = "git 관리 이름을 읽지 못해 주인 기록을 경로로 찾는다"


def admin_name(worktree) -> Optional[str]:
    """지우기 전에 잡아 둘 git 관리 이름. 못 잡으면(링크된 worktree 의 맨 위가 아니다 · import 실패 등) None.

    import 실패는 말없이 None 이다(뒤의 record 가 경고한다). git 이 읽지 못했거나 그 밖의 예외면 까닭을 경고 한 줄로
    내고 None — disown 이 경로로 짐작한다.
    """
    try:
        import workspace   # 형제 링크
        name = workspace.admin_name(str(worktree))
        if name is None:
            rc, _common, name, why = workspace._locate(str(worktree))   # 까닭은 여기서만 나온다
            if rc in (workspace.NONE, workspace.FAILED):
                _say(NAMELESS, why)
        return name
    except ImportError:
        return None
    except Exception as exc:   # noqa: BLE001 — 못 잡아도 disown 이 경로로 짐작한다
        _say(NAMELESS, "%s: %s" % (type(exc).__name__, exc))
        return None


def same_folder(a: str, b: str) -> bool:
    """두 절대경로가 디스크의 같은 폴더인가 — 대소문자나 한글 풀어쓰기만 다른 표기도 같다. 확인하지 못하면 거짓."""
    import reclaim   # 형제 링크
    try:
        return os.path.isabs(a) and os.path.isabs(b) and reclaim.same_folder(a, b)
    except OSError:
        return False


def lies_in(scan, cell: str, folder: str) -> bool:
    """칸에 적힌 자리(절대경로나 `~/…`, 아직 없어도 된다)가 folder 이거나 그 안인가 — 글자가 아니라 디스크의 폴더로 본다. 확인하지
    못하면 OSError."""
    spot = os.path.expanduser(cell)
    if not os.path.isabs(spot):
        return False
    there, seen = scan.ancestry(folder)
    return there and seen[0] in scan.ancestry(spot)[1]


def registered(scan, path) -> Optional[dict]:
    """path 가 지금 등록된(메인이 아닌) 워크트리의 폴더면 그 줄(`reclaim.worktrees`), 아니면 None. 확인하지 못하면 예외.

    등록된 자리에 다른 것이 놓여 있을 수 있다 — 그 폴더가 스스로 대는 관리 이름과 git 에 등록된 이름이 같을 때만 그 워크트리다."""
    import reclaim   # 형제 링크
    import workspace   # 형제 링크
    if reclaim.identity(path) is None:
        return None
    found = [w for w in scan.items[1:] if same_folder(w["path"], path)]
    for w in found:
        name = workspace.admin_name(w["listed"])
        if name is not None and name == scan.name(w["path"]):
            return w
    if found:
        raise reclaim.Fail(3, "등록된 자리의 폴더가 그 워크트리인지 확인하지 못했다: %s" % found[0]["listed"])
    return None


def _other_agents_seat(path: str, agent: Optional[str]) -> bool:
    """path 가 agent 의 것이 아닌 `agent-<번호>` 폴더인가. agent 는 번호이거나 `agent-<번호>` 다."""
    import reclaim   # 형제 링크
    folder = os.path.basename(path)
    return agent is not None and reclaim.AGENT_FOLDER.fullmatch(folder) is not None and folder not in (agent, "agent-" + agent)


def own_seat(path: str, agent: str) -> bool:
    """path 가 다른 담당자의 번호를 단 자리가 아닌가."""
    return not _other_agents_seat(path, agent)


def _kept_from(scan, path: str, owner: dict, roadmap: str, purpose: str, agent: Optional[str]) -> bool:
    """등록이 이 기록을 agent 의 purpose 로 바꾸지 않나 — 다른 agent 의 자리에서, 다른 로드맵을 대는 기록은 어떤 일로도 바꾸지
    않고(그의 마지막 보고는 그 리더에게 간다) 다른 일의 기록은 qg 리뷰로 바꾸지 않는다."""
    import reclaim   # 형제 링크
    if not _other_agents_seat(path, agent):
        return False
    elsewhere = "/" in (owner.get("epic") or "") and not of_roadmap(scan, owner["epic"], roadmap)
    return elsewhere or same_text(purpose, reclaim.QG_WORK) and not _is_work(owner.get("purpose"), reclaim.QG_WORK)


def _fits(scan, owner: dict, roadmap: str, epic: str, purpose: str) -> bool:
    """기록이 이 일의 것인가 — 에픽이 같고 목적이 같거나 WHOLE_EPIC 이다."""
    return _same_epic(scan, owner.get("epic"), roadmap, epic) and any(
        _is_work(owner.get("purpose"), p) for p in (purpose, WHOLE_EPIC))


def handed_over(scan, path: str, owner: dict, agent: str, roadmap: str, jobs: List[Tuple[str, str]]) -> bool:
    """path 의 자리가 agent 의 것인가 — 남의 `agent-<번호>` 폴더면 기록이 그의 일((에픽, 일)들) 가운데 하나여야 한다."""
    return not _other_agents_seat(path, agent) or any(
        _fits(scan, owner, roadmap, epic, work) and not _kept_from(scan, path, owner, roadmap, work, agent)
        for epic, work in jobs)


def _epic_text(roadmap: str, epic: str) -> str:
    return "%s/%s" % (Path(roadmap).parent.name, epic)


def _repo_path(scan, path: str) -> str:
    """레포 안의 자리 — 절대경로는 그것을 품은 가장 가까운 등록된 체크아웃에서 잰다. 품은 것이 없으면 받은 대로다."""
    path = os.path.normpath(path)
    for up in Path(path).parents if os.path.isabs(path) else ():
        if any(same_folder(str(up), w["path"]) for w in scan.items):
            return os.path.relpath(path, str(up))
    return path


def _epics_in(scan, recorded: Optional[str], roadmap: str) -> List[str]:
    """기록의 에픽 칸에서 이 로드맵을 대는 앞부분(`<로드맵 폴더 이름>/` 이나 `<로드맵 경로>/`)을 뺀 글. 이 로드맵의 것이 아니면 비었다.
    에픽 이름에도 `/` 가 들 수 있어 `/` 마다 끊어 앞부분만 견준다. 더 긴 앞부분이 로드맵 파일(`.md`)의 경로면 폴더 이름으로는 맞추지
    않는다 — `plan/other/roadmap.md/A1` 은 폴더 `plan` 의 로드맵 것이 아니다."""
    text, path, folder = recorded or "", _repo_path(scan, roadmap), Path(roadmap).parent.name
    cuts = [i for i, c in enumerate(text) if c == "/"]
    named = [i for i in cuts if folder and same_text(text[:i], folder) and not any(text[:j].endswith(".md") for j in cuts if j > i)]
    return [text[i + 1:] for i in cuts if i in named or same_text(_repo_path(scan, text[:i]), path)]


def _same_epic(scan, recorded: Optional[str], roadmap: str, epic: str) -> bool:
    """기록의 에픽이 이 로드맵의 epic 인가."""
    return any(same_text(name, epic) for name in _epics_in(scan, recorded, roadmap))


def of_roadmap(scan, recorded: Optional[str], roadmap: str) -> bool:
    """기록의 에픽 칸이 이 로드맵의 것인가 — 어느 에픽인지는 보지 않는다."""
    return bool(_epics_in(scan, recorded, roadmap))


def assign(root, worktree, roadmap: str, epic: str, purpose: str, pid: Optional[str] = None, tmp: Optional[str] = None,
           agent: Optional[str] = None, used: Optional[str] = None,
           unmark: Callable[[str, dict], dict] = lambda path, owner: owner) -> List[Tuple[str, str]]:
    """등록된 워크트리의 주인 기록을 지금 맡은 일에 맞춘다. worktree 의 표기가 등록된 것과 달라도 같은 폴더면 된다.

    pid 가 None 이면 이 셸의 `CLAUDE_PID` 다. 빈 글이면 만든 세션을 모른다는 뜻이라, 기록이 아예 없을 때만 적는다.
    맞는 기록(에픽이 같고 목적이 같거나 WHOLE_EPIC)이면 달라진 번호와 빈 tmp 만 고친다. 맞지 않으면 다시 쓰되 tmp 를 받지
    않았으면 있던 것을 이어 적는다. 잇지 않는 것은 셋이다 — 이 워크트리보다 오래된 기록의 tmp(다른 담당자의 것이다), 다른 일의
    기록을 qg 리뷰로 바꿀 때의 tmp, 폴더를 남기는 일(`keeps_tmp`)의 기록을 남기지 않는 일로 바꿀 때의 tmp. 뒤의 둘은 이으면
    거두기가 앞 일의 폴더를 지운다. 남기는 일이 쓴 폴더는 tmp 로 다시 받아도 남기지 않는 일의 기록에 적지 않는다 — 앞 기록이나
    used(장부가 아는, 받은 폴더를 쓴 남기는 일)로 안다. 읽거나 가리지 못한 기록은 그대로 둔다. 어떤 실패도 표준 오류 한 줄이다.

    남기는 일이 쓴 폴더와 그 일을 낸다 — 기록은 하나만 담으므로 부르는 쪽이 장부에 남긴다. 앞 기록이 남기는 일로 대던 폴더와, 이
    일이 남기는 일이면 받은 폴더(기록이 받지 않았어도 낸다)나 앞 기록에서 이어받은 폴더다.

    agent 는 맡은 담당자의 이름이다. 다른 agent 의 자리에 있는 다른 일의 기록은 qg 리뷰로 바꾸지 않고, 다른 로드맵의 기록은 어떤
    일로도 바꾸지 않고 통째로 둔다 — 거두기는 만든 세션이 끝난 qg 리뷰의 워크트리와 임시 폴더를 지운다. unmark(자리, 기록)는 담당자
    정리가 목적 앞에 붙인 남기는 일을 뗀 기록을 낸다 — 누구의 일인지만 그것으로 가리고, 디스크의 기록에는 붙은 채로 둔다."""
    kept = [(tmp, purpose)] if tmp and keeps_tmp(purpose) else []   # 기록이 받지 않아도 그가 쓴 폴더다
    try:
        import reclaim   # 형제 링크
        scan = reclaim.Scan(root)
        w = registered(scan, worktree)
        if w is None:
            _warn("own", "지금 등록된 워크트리가 아니다: %s" % worktree)
            return kept
        owner = scan.owner(w["path"])
        if pid == "" and owner["state"] != "none":
            return kept
        judged = unmark(w["path"], owner) if owner["state"] == "known" else owner
        if owner["state"] in ("known", "unknown") and _kept_from(scan, w["path"], judged, roadmap, purpose, agent):
            was = "목적 %s" % (owner["purpose"] or "없음") if owner["state"] == "known" else "목적을 읽지 못했다"
            _say("다른 agent 의 자리라 있는 주인 기록을 그대로 뒀다", " · ".join(
                [w["listed"], was] + ([owner["reason"]] if owner["reason"] else [])) + _untold(tmp, owner))
            return kept
        if owner["state"] == "unknown" or owner["reason"]:
            _say("있는 주인 기록을 가리지 못해 그대로 뒀다", (owner["reason"] or "") + _untold(tmp, owner))
            return kept
        current = owner["state"] == "known"
        fits = current and _fits(scan, judged, roadmap, epic, purpose)
        old = owner["tmp"] if current else None
        keeps = keeps_tmp(owner["purpose"] if fits else purpose)   # 다 적은 뒤의 기록이 폴더를 남기나
        if old and keeps_tmp(owner["purpose"]) and not (fits and judged is not owner):   # 정리가 붙인 일은 이 폴더를 쓴 일이 아니다
            kept.append((old, owner["purpose"]))
        refused = {}
        if tmp and not keeps and (used or any(same_spot(tmp, t) for t, _work in kept)):
            refused, tmp = {tmp: used or owner["purpose"]}, None
        if fits:
            _refresh(root, w, owner, pid, tmp)
        else:
            to_review = same_text(purpose, reclaim.QG_WORK) and owner["purpose"] != reclaim.QG_WORK
            carried = None if to_review or (kept and not keeps) else old
            why = _write("own", w["listed"], None, purpose, None, _epic_text(roadmap, epic), pid, tmp or carried)
            if why is not None:
                _warn("own", why + _left(root, w) + (" · 앞 기록의 임시 폴더: %s" % old if old else ""))
                return kept
            kept += [(carried, purpose)] if carried and not tmp and keeps_tmp(purpose) else []
            if old and not carried and not same_text(old, tmp or "") and not any(same_spot(old, t) for t in refused):
                refused[old] = owner["purpose"]
        if refused:
            _say("「%s」 의 기록에 앞 일의 임시 폴더를 적지 않았다" % purpose, ", ".join(
                "%s (앞 일: %s)" % (t, work or "없음") for t, work in refused.items()))
    except Exception as exc:   # noqa: BLE001 — 기록 실패는 어떤 모양이어도 본 일을 막지 않는다
        _warn("own", "%s: %s" % (type(exc).__name__, exc))
    return kept


def same_spot(a: str, b: str) -> bool:
    """두 절대경로가 같은 폴더인가 — 이미 없으면 견줄 신원이 없어 글자로 본다."""
    return same_text(os.path.normpath(a), os.path.normpath(b)) or same_folder(a, b)


def same_text(a: Optional[str], b: str) -> bool:
    """git 은 macOS 에서 받은 한글을 합쳐 적는다 — 풀어쓴 글과 견줘도 같게 본다."""
    return a is not None and unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)


def _untold(tmp: Optional[str], owner: dict) -> str:
    """받은 임시 폴더를 적지 않고 돌아갈 때 까닭 뒤에 붙이는 말 — 짝이 적히지 않은 폴더는 담당자의 정리가 보지 않는다. 있는
    기록 owner 에 이미 같은 폴더가 적혀 있으면 빈 글이다."""
    return " · 받은 임시 폴더도 적지 않았다: %s" % tmp if tmp and not same_text(owner.get("tmp"), tmp) else ""


def _left(root, w: dict) -> str:
    """쓰지 못한 뒤 지금 있는 기록 — 거두기가 그것을 읽는다."""
    import reclaim   # 형제 링크
    try:
        owner = reclaim.Scan(root).owner(w["path"])
    except Exception:   # noqa: BLE001 — 쓰지 못한 까닭은 이미 있다
        owner = {"state": "unknown"}
    if owner["state"] == "unknown":
        return " (지금 있는 기록은 확인하지 못했다)"
    if owner["state"] == "none":
        return " (지금은 기록이 없다)"
    return " (지금 있는 기록: 목적 %s · 프로세스 번호 %s)" % (owner["purpose"] or "없음", owner["pid"] or "없음")


def _refresh(root, w: dict, owner: dict, pid: Optional[str], tmp: Optional[str]) -> None:
    """맞는 기록에서 프로세스 번호를 고치고 빈 tmp 를 채운다. 번호부터다 — 끝난 번호가 남은 기록에 지울 폴더를 더하지 않는다."""
    import workspace   # 형제 링크
    now = os.environ.get(workspace.PID_ENV, "") if pid is None else pid
    if not (now.isascii() and now.isdigit()):
        # 이 세션의 번호를 모른다. 옛 번호는 지금 세션의 것이 아니라 비운다. 그래도 옛 agent 잠금이 워크트리에 남아 있으면 거두기는
        # 그 잠금의 번호로 가린다 — 비우는 것만으로 자리가 지켜지지는 않는다
        now = ""
    if now != (owner["pid"] or ""):
        rc, why = workspace.set_owner_field(w["listed"], "pid", now)
        if rc != workspace.OK:
            return _say("주인 기록의 프로세스 번호를 고치지 못했다", why + _left(root, w) + _untold(tmp, owner))
    if tmp and not owner["tmp"]:
        rc, why = workspace.set_owner_field(w["listed"], "tmp", tmp)
        if rc != workspace.OK:
            _say("주인 기록에 임시 폴더를 적지 못했다", why)
    elif tmp and not same_text(owner["tmp"], tmp):
        _say("주인 기록에 다른 임시 폴더가 있어 받은 것을 적지 않았다", "있는 것 %s · 받은 것 %s" % (owner["tmp"], tmp))


def record(verb: str, worktree, repo=None, purpose: Optional[str] = None, name: Optional[str] = None,
           epic: Optional[str] = None, pid: Optional[str] = None, tmp: Optional[str] = None) -> None:
    """own(주인 적기 — 있던 기록을 보지 않고 새로 쓴다. 칸은 workspace.own 의 것이다) 또는 disown(주인 지우기, 지운 뒤에도 레포를 찾게 repo 를 준다).

    disown 에 name(지우기 전에 admin_name 으로 잡아 둔 관리 이름)과 repo 가 있으면 짐작 없이 그 이름의 기록만 지운다.
    """
    why = _write(verb, worktree, repo, purpose, name, epic, pid, tmp)
    if why is not None:
        _warn(verb, why)


def _write(verb: str, worktree, repo, purpose, name, epic, pid, tmp) -> Optional[str]:
    """record 의 일을 하고 실패한 까닭을 낸다. 됐으면 None."""
    try:
        import workspace   # 형제 링크 — 없거나 깨졌으면 아래 except 가 까닭으로 접는다
        if verb == "own":
            rc, why = workspace.own(str(worktree), None, epic, purpose, pid, tmp)
        elif name and repo is not None:
            rc, why = workspace.disown_name(name, str(repo))
        else:
            rc, why = workspace.disown(str(worktree), repo=str(repo) if repo is not None else None)
    except Exception as exc:   # noqa: BLE001 — 기록 실패는 어떤 모양이어도 본 일을 막지 않는다
        return "%s: %s" % (type(exc).__name__, exc)
    return why if rc != 0 else None
