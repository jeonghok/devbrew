#!/usr/bin/env python3
"""TTL-based GC for quality-gates per-session state folders.

Trigger (must be explicit, never SessionStart):
  - setup-qg.sh start — every `/quality-gates:quality-pipeline` (auto, fire-and-forget)

Race guard: 3-layer (state root 디렉토리 fd 락 + double-stat ns + rename-then-rmtree).
락 파일은 없다 — 루트 아래 고정 이름 파일은 저장소가 링크로 커밋할 수 있어서 열지 않는다.
루트가 심볼릭 링크를 거쳐 제자리 밖으로 풀리면 락을 잡기 전에 거부하고, 루트 안의 링크
자식은 세션 폴더로 보지 않는다. 두 검사는 `gc_common` 정본의 `root_escapes` · `locked_root` 다.

TTL override: DEVBREW_QUALITY_GATES_TTL_HOURS (positive int, default 24).
Verbose: DEVBREW_QUALITY_GATES_GC_VERBOSE=1 → print summary line on stdout.
"""
from __future__ import annotations

import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from gc_common import folder_mtime_ns, gc_one, locked_root, root_escapes, ttl_ns  # noqa: E402

ROOT = Path(".claude/quality-gates")
CLOSE_BUDGET = 60   # 닫히지 않는 창이 있을 때, 정리 한 번이 닫기에 쓰는 초
SESSION_PATTERN = re.compile(r"^[A-Za-z0-9_-]{8,}$")
# 이름의 charset만으로는 세션 폴더와 형제 디렉토리를 구분할 수 없다 —
# `worktrees`(9자)·`baseline-cache`(14자)가 위 패턴을 만족한다. 내용으로 식별한다.
#
# denylist({"worktrees", "baseline-cache"} 제외)를 쓰지 않는 이유: 공간에는 맞지만
# **시간에 fail-open**이다. 내일 추가될 형제 디렉토리를 오늘 열거할 수 없다.
# 마커 기반은 반대로 시간에 fail-closed다 — 새 형제 디렉토리는 자동으로 안전하다.
# 오판 방향도 옳다: 안 지우는 누수(빈 디렉토리 0바이트)가 살아있는 것을 지우는
# 것보다 안전하다.
# `result.md` 는 `setup-qg.sh` 가 매 실행 쓰는 이름이다.
# `runtime-evidence.md` 는 차등 테스트 재건(⑤) 전 버전의 원장 이름이다 — 생산자는 없고, 그 버전이 남긴 폴더를 회수하려고 LEGACY 에 둔다.
# 목록에서 빠진 마커의 오판 방향은 "안 지움"(누수)이라 안전하다 — 반대 방향이 아니다.
SESSION_MARKERS = ("result.md",)

# 4.x 가 남긴 폴더는 유일한 파일이 `files.md` 인 경우가 있다 — 세션 tracker 가 편집
# 파일을 적었지만 `/quality-gates:quality-pipeline` 을 한 번도 안 돌린 세션이다. 5.0.0 이 그 생산자를 지워도
# **이미 디스크에 있는 폴더는 남는다**: 위 마커가 하나도 안 맞아 sweep 에서 매번
# `continue` 되고, 기존 사용자 전원에게 영구 누수가 된다. 회수 마커를 따로 둔다.
#
# 이것도 열거지만 CLAUDE.md 가 금하는 열거와 실패 모드가 다르다. 금지되는 열거는
# **미래**에 대해 fail-open 이다 — 내일 추가될 이름을 오늘 적을 수 없다. 이 목록의
# 정의역은 **이미 닫힌 과거**다: 4.x 가 만들 수 있었던 산출물 집합은 확정돼 더
# 늘지 않는다.
#
# 이 이름은 소비자가 아니라 **회수 마커**다 — 파일을 열지도, 내용을 읽지도 않고
# 폴더를 세션 폴더로 식별하는 데만 쓴다(그래서 tracker 부활의 발판이 아니다).
# 4.x 잔여가 전부 TTL 을 지나간 뒤 지운다.
#
# `publish-eligible.md` 는 9.x 가 쓰던 표지다(지금은 쓰는 곳이 없다). 옛 버전이 남긴 폴더를 계속
# 회수하려고 여기에 둔다 — 식별은 두 튜플의 합집합이라 회수 동작은 같다.
# `pipeline.md` 는 9.x 판의 상태 파일 — v10 ② 부터 쓰이지 않는다.
LEGACY_SESSION_MARKERS = ("files.md", "publish-eligible.md", "pipeline.md", "runtime-evidence.md")

# TTL 계산 · 나이 판정 · 안전 삭제 · 루트 안전 검사(탈출 판정 · 루트 디렉토리 락)는
# `shared/gc/gc_common.py` 정본(형제 사본 `scripts/gc_common.py`)이 갖는다. 여기 남는 것은
# quality-gates 고유 본문이다 — state root 표기(`ROOT`)와 세션 폴더 **식별**
# (`SESSION_MARKERS`, 위 주석의 이유). spec-distill 의 GC 에는 마커 식별이 아예 없다(패턴만
# 본다). 두 계약이 다르므로 이 둘은 통합 대상이 아니다 — **왜** 다른지는 여기서 판정하지 않는다.


def _is_session_folder(folder: Path) -> bool:
    try:
        return any((folder / name).is_file()
                   for name in SESSION_MARKERS + LEGACY_SESSION_MARKERS)
    except OSError:
        return False


def _verbose() -> bool:
    return os.environ.get("DEVBREW_QUALITY_GATES_GC_VERBOSE") == "1"


class _CodexCloser:
    """지울 세션 폴더에 적힌 codex 창과 복사본을 먼저 닫는다. 닫지 못하면 거짓 — 상태 파일이 있어야 나중에 치운다."""

    def __init__(self):
        self.no_hc = self.alive = False
        self.spent = 0.0

    def __call__(self, folder: Path) -> bool:
        codex = folder / "codex"
        if codex.is_symlink() or not any(codex.glob("run-*.json")):
            return True
        kept = f"[quality-gates] 만료된 세션 폴더 {folder.name!r} 을 지우지 않았다 — "
        age, others = folder_mtime_ns(folder), folder_mtime_ns(folder, "codex")
        # hc 가 없으면 어느 창도 닫을 수 없고, 끝나지 않는 창은 하나에 10초쯤 든다. 더 닫지 않을 때는 이미 다 닫힌 폴더인지만 묻는다
        given_up = self.no_hc or self.alive and self.spent >= CLOSE_BUDGET
        how = "--check" if given_up else "--now"
        started = time.monotonic()
        # 복사본은 그것을 만든 레포 안에서만 지워진다 — 지금 폴더가 그 레포의 맨 위다(ROOT 가 상대 경로다)
        done = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "codex_review.py"), "close", how, "--run-dir", str(codex)],
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.spent += time.monotonic() - started
        try:   # 닫는 동안 그 세션이 다시 시작했나. 닫기는 codex/ 안에만 쓴다
            untouched = folder_mtime_ns(folder, "codex") == others
        except OSError:
            untouched = False
        if done.returncode == 0:
            return untouched
        if untouched:
            _make_old(codex, age)
        if given_up:
            print(kept + "앞 폴더의 codex 창이 끝났는지 확인하지 못해 이 폴더의 codex 는 닫아 보지 않았다", file=sys.stderr)
        else:
            # 표준 출력만 옮긴다 — 표준 오류에는 레포가 심었을 수 있는 글이 섞이고, 이 줄은 Claude 가 읽는다
            told = done.stdout.decode("utf-8", "replace").splitlines() or [f"판결 없이 끝났다(rc={done.returncode})"]
            self.no_hc = told[-1].endswith(" hc_missing")
            self.alive = self.alive or told[-1].endswith(" window_alive")
            why = "( cd %s && python3 %s close --now --run-dir %s )" % tuple(
                shlex.quote(str(p)) for p in (Path.cwd(), SCRIPTS / "codex_review.py", codex.absolute()))
            if why.isprintable():   # 줄바꿈이 든 폴더 이름은 새 줄을 시작한다
                told.append("까닭은 이 명령이 보인다: " + why)
            print(f"{kept}codex 를 닫지 못했다: " + " · ".join(told), file=sys.stderr)
        return False


def _make_old(top: Path, age: int) -> None:
    """닫다가 쓴 것의 시각을 되돌린다. 새 폴더처럼 보이면, 닫지 못한 만료 폴더를 다음 정리가 하루 뒤에야 다시 본다."""
    try:
        for path in [os.path.join(base, name) for base, dirs, names in os.walk(top) for name in dirs + names] + [top]:
            info = os.lstat(path)
            if info.st_mtime_ns > age:
                os.utime(path, ns=(info.st_atime_ns, age), follow_symlinks=False)
    except OSError:   # 정리가 하루 늦을 뿐이다
        pass


def gc(self_session_id: str | None = None) -> int:
    # 탈출 판정이 존재 검사보다 먼저다 — 매달린 루트 링크나 밖에 루트가 아직 없는 `.claude`
    # 링크에서 조용히 끝나면, 뒤이은 `setup-qg.sh` 의 `mkdir -p` 가 링크 너머에 폴더를 만드는
    # 동안 아무도 모른다. realpath 는 없는 경로도 풀므로 `.claude` 가 없는 저장소는 거부되지 않는다.
    # 링크 대상은 옮겨 적지 않는다 — 저장소가 정한 문자열이고, 이 줄은 `/quality-gates:quality-pipeline` 시작 경로에서 보인다.
    if root_escapes(ROOT, "quality-gates"):
        print(
            f"[quality-gates] GC 거부 — state root '{ROOT}' 가 심볼릭 링크를 거쳐 제자리 밖으로 "
            "풀린다. 링크 너머를 지울 수 있어 건너뛴다.",
            file=sys.stderr,
        )
        return 0
    if not ROOT.exists():
        return 0
    ttl = ttl_ns("DEVBREW_QUALITY_GATES_TTL_HOURS")
    removed = 0
    close_codex = _CodexCloser()
    with locked_root(ROOT, "quality-gates") as held:
        if not held:
            return 0
        for child in ROOT.iterdir():
            if child.is_symlink() or not child.is_dir():
                continue
            if not SESSION_PATTERN.match(child.name):
                continue
            # 이름 + 내용 **둘 다** 만족해야 sweep — 두 조건의 교집합이
            # 단독보다 좁다. 패턴을 지우지 않고 함께 유지하는 이유가 이것이다.
            if not _is_session_folder(child):
                continue
            if self_session_id and child.name == self_session_id:
                continue
            try:
                if gc_one(child, ttl, ROOT, close_codex):
                    removed += 1
            except OSError as exc:
                print(
                    f"[quality-gates] GC failed on {child.name!r}: {exc}",
                    file=sys.stderr,
                )
    if _verbose() and removed > 0:
        print(f"[quality-gates] GC: removed {removed} stale session folder(s)")
    return removed


def main() -> int:
    self_id = os.environ.get("CLAUDE_CODE_SESSION_ID") or None
    args = sys.argv[1:]
    if "--session-id" in args:
        i = args.index("--session-id")
        if i + 1 < len(args):
            self_id = args[i + 1]
    gc(self_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
