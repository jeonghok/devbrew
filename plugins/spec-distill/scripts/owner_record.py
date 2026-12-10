"""worktree 주인 기록을 적고 지우는 한 줄 — 형제 링크 workspace.py 를 부른다.

기록은 덤이다. import 실패 · 예외 · rc≠0 은 경고 한 줄만 표준 오류로 내고 부른 쪽은 하던 일을 잇는다(AC5).
표준 출력 · 부른 쪽의 종료 코드는 건드리지 않는다. 약속은 shared/workspace/workspace-convention.md.
"""
from __future__ import annotations

import sys
from typing import Optional


def _warn(verb: str, why: str) -> None:
    why = (str(why).strip().splitlines() or [""])[0]
    print("[spec-distill] 주인 기록을 %s 못했다 — 계속한다: %s" % ("남기지" if verb == "own" else "지우지", why),
          file=sys.stderr)


def admin_name(worktree) -> Optional[str]:
    """지우기 전에 잡아 둘 git 관리 이름. 못 잡으면(링크된 worktree 의 맨 위가 아니다 · import 실패 등) None.

    import 실패는 말없이 None 이다(뒤의 record 가 경고한다). 그 밖의 예외는 경고 한 줄을 내고 None —
    disown 이 경로로 짐작한다.
    """
    try:
        import workspace   # 형제 링크
        return workspace.admin_name(str(worktree))
    except ImportError:
        return None
    except Exception as exc:   # noqa: BLE001 — 못 잡아도 disown 이 경로로 짐작한다
        _warn("disown", "관리 이름을 잡지 못해 경로로 짐작한다 — %s: %s" % (type(exc).__name__, exc))
        return None


def record(verb: str, worktree, repo=None, purpose: Optional[str] = None, name: Optional[str] = None) -> None:
    """own(주인 적기, purpose 를 목적으로) 또는 disown(주인 지우기, 지운 뒤에도 레포를 찾게 repo 를 준다).

    disown 에 name(지우기 전에 admin_name 으로 잡아 둔 관리 이름)과 repo 가 있으면 짐작 없이 그 이름의 기록만 지운다.
    """
    try:
        import workspace   # 형제 링크 — 없거나 깨졌으면 아래 except 가 경고로 접는다
        if verb == "own":
            rc, why = workspace.own(str(worktree), None, None, purpose)
        elif name and repo is not None:
            rc, why = workspace.disown_name(name, str(repo))
        else:
            rc, why = workspace.disown(str(worktree), repo=str(repo) if repo is not None else None)
    except Exception as exc:   # noqa: BLE001 — 기록 실패는 어떤 모양이어도 본 일을 막지 않는다
        _warn(verb, "%s: %s" % (type(exc).__name__, exc))
        return
    if rc != 0:
        _warn(verb, why)
