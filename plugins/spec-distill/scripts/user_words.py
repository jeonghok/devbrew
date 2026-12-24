#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""user_words.py — 한 에픽에 관해 사용자가 이미 한 말을 표로 늘어놓는다(에픽 맥락 이어받기 설계 §2 · §3).

명령줄:
  list --roadmap <레포 상대 경로> --epic <번호> [--worktree <경로>]   출처를 읽어 쓴 자리 표를 만들거나 새 줄만 더한다.
                                                       0 만듦 · 3 읽지 못한 출처가 있음(표는 만든다) 또는 표를 읽거나 쓰지 못함
  check --roadmap … --epic … [--worktree …] [--spec <설계문서 — 작업 트리 기준 경로>]   출처를 다시 읽어 표에 없는 줄 · 빈 줄 ·
                                                       틀린 처리를 낸다. `--spec` 이면 설계문서의 머리와 자리, 표의 말이 하신 말 파일에
                                                       있는지도 본다. 파일은 쓰지 않는다.
                                                       0 통과 · 1 남음 · 3 표가 없거나 읽지 못함 또는 「직접 읽음」 이 없는 읽지 못한 출처
  add --roadmap … --epic <받을 에픽> --session <세션> --kind <직접|고름|알림> --where <글> --text-file <파일> [--question <글>] [--nth <n>]
      [--when "YYYY-MM-DD HH:MM"] [--overrides <줄>]… [--answers <열쇠>]… [--own <자기 에픽>] [--worktree …]
                                                       말 하나를 남긴다. 지휘 표지를 쥔 세션이면 쌓인 기록에, 아니면 작업 트리에 있는
                                                       `--own` 에픽의 하신 말 파일에. 쌓인 기록은 새 형식(`layout: team`)이면 상태 브랜치에
                                                       있고, 그 브랜치를 쓸 수 없으면 이 컴퓨터에 있다. 글은 파일의 것 그대로이고 마지막
                                                       줄바꿈 하나만 뺀다.
  add --confirm <열쇠> --roadmap … --epic … [--worktree …]   사용자가 자기 말이라고 확인한 열쇠를 이 컴퓨터의 열쇠 목록에 더한다.
                                                       0 · 2 아무 데도 적지 않음 · 3 쓰지 못함(무엇이 남았는지 낸다)
  post --roadmap … --epic … [--worktree …]             그 에픽의 하신 말을 출처마다 모아 작업 트리의 하신 말 파일에 덧붙이고, 겹친 항목을
                                                       하나로 줄인다. 쌓인 기록은 지우지 않고, 커밋하지 않는다.
                                                       0 · 3 읽지 못한 출처나 항목이 있음(읽은 것은 올린다) 또는 파일을 고치지 못함(그대로 둔다)
  collect --roadmap … --session <세션> [--worktree …]    다른 에픽의 하신 말 파일에 `받을 에픽:` 으로 남은 말을 쌓인 기록에 더한다. 지휘 표지를
                                                       쥔 세션만 쓴다.
                                                       0 · 2 표지가 없음 · 3 읽지 못한 자리가 있거나(읽은 것은 거둔다) 쓰지 못함

종료 코드: 0 · 1 남음(`check`) · 2 틀린 인자 · 3 읽거나 쓰지 못함. 꼴을 다루는 함수는 `user_words_model.py` 에 있다. 하신 말 파일은 파일에서도
git 에서도 바이트로 읽는다 — 줄 끝이 바뀌면 열쇠가 맞지 않는다. 표는 커밋하는 파일이라 이 컴퓨터의 절대 경로를 적지 않는다.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import branch_tip  # noqa: E402
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import leader_seat as LS  # noqa: E402
import nofollow_write  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_status  # noqa: E402
import team_layout  # noqa: E402
import team_status  # noqa: E402
import user_words_model as M  # noqa: E402
from dataclasses import replace  # noqa: E402
from roadmap_model import Unreadable, field_list, field_text, frontmatter, regular_text, unquote  # noqa: E402
from seed_review_log import one_line  # noqa: E402
from state_path import inside_root, state_root  # noqa: E402

KEYS_FILE = "said-keys.txt"
PENDING = "쌓인 기록"
ON_BRANCH = PENDING + "(상태 브랜치)"
HERE = "작업 트리"
LOCAL, REMOTE = "refs/heads/", "refs/remotes/origin/"
NO_LOCAL_BRANCH = "상태 브랜치가 origin 에는 있으나 이 컴퓨터의 로컬에는 없어 기계 상태에 쌓았다 — ensure 뒤의 줄부터 상태 브랜치에 쌓는다"
# 새 형식의 이 단계들은 승인 관문을 지난 것이다 — 승인 줄 없이 건너뛴 설계도 든다. 「일부 머지」 뒤에는 수가 붙는다
PAST_DESIGN = ("계획", "구현 중", "구현 끝", "일부 머지")
FETCH_TIMEOUT = 60
NOT_REGULAR = "일반 파일이 아니다(링크 · 폴더 등)"


class Place(NamedTuple):
    top: Path               # 표와 하신 말 파일을 쓰는 작업 트리
    roadmap: str            # 레포 상대 경로
    epic: str               # 빈 글이면 모든 에픽이다(`collect`)
    layout: Optional[str] = None

    @property
    def folder(self) -> str:
        return self.roadmap.rpartition("/")[0]

    @property
    def name(self) -> str:
        """로드맵 폴더 이름 — 상태 브랜치 이름의 뒤쪽이다."""
        return self.folder.rpartition("/")[2]

    @property
    def team(self) -> bool:
        return self.layout == team_layout.LAYOUT_TEAM

    def _file(self, name: str) -> str:
        if self.team:
            return "%s/%s" % (self.folder, team_layout.job_rel(self.epic, name))
        return "%s/%s.%s" % (self.folder, self.epic, name)

    def said(self) -> str:
        return self._file("said.md")

    def table(self) -> str:
        return self._file("said-table.md")

    def said_parts(self) -> tuple:
        """하신 말 파일 경로에서 에픽의 앞과 뒤 — 옛 형식은 `<폴더>/` 와 `.said.md`, 새 형식은 `<폴더>/jobs/` 와 `/said.md`."""
        before, _epic, after = self._replace(epic="\0").said().partition("\0")
        return before, after

    def epic_of(self, path: str) -> str:
        """레포 상대 경로가 어느 에픽의 하신 말 파일인지 — 아니면 빈 글."""
        before, after = self.said_parts()
        epic = path[len(before):-len(after)] if path.startswith(before) and path.endswith(after) else ""
        return "" if "/" in epic else epic

    def original(self, block: dict) -> Optional[str]:
        """원문이 있는 파일 — 옛 형식은 에픽의 묶음, 새 형식은 로드맵에 하나인 원자료 사본."""
        return "%s/%s" % (self.folder, team_layout.original_rel()) if self.team else block.get("bundle")


class Sources(NamedTuple):
    rows: List[M.Row]
    trusted_items: Dict[str, M.Item]              # 열쇠 → 이 에픽의 하신 말과 알림. 말한 때 차례
    unverified: List[Tuple[str, M.Item, str]]     # (열쇠, 항목, 자리)
    reference: List[str]                          # `## 참고` 의 줄
    unread: List[Tuple[str, str]]                 # (자리, 이유)
    orphans: List[str]
    notices: List[str]
    keys_read: bool = True                        # 열쇠 목록을 읽었나 — 아니면 `unverified` 는 모르는 것이다


# ── 읽기 ─────────────────────────────────────────────────────────────────────

def _git(top, *args, timeout=None) -> tuple:
    """(rc, 표준 출력 바이트, 표준 오류 글)."""
    try:
        p = subprocess.run([L.GIT, *args], cwd=str(top), stdin=subprocess.DEVNULL, capture_output=True, timeout=timeout,
                           env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    except subprocess.TimeoutExpired:
        return 124, b"", "%d초 안에 끝나지 않았다" % timeout
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace").strip()


def _read_disk(base, rel: str) -> tuple:
    """(바이트 | None, 읽지 못한 까닭 | None). 파일이 없으면 둘 다 None. 링크는 따라가지 않는다."""
    path = os.path.join(str(base), rel)
    why = inside_root(path, base)
    if why:
        return None, why
    try:
        if not os.path.lexists(path):
            return None, None
        if not os.path.isfile(path):
            return None, NOT_REGULAR
        return Path(path).read_bytes(), None
    except OSError as exc:
        return None, exc.strerror or type(exc).__name__


def _disk_id(base, rel: str) -> bytes:
    """작업 폴더 파일의 내용을 가리키는 바이트 — 읽지 못하는 파일은 크기와 고친 때."""
    data, _why = _read_disk(base, rel)
    if data is None:
        try:
            st = os.stat(os.path.join(str(base), rel))
        except OSError:
            return b""
        data = repr((st.st_mode, st.st_size, st.st_mtime_ns)).encode("ascii")
    return data


def _read_source(base, rel: str) -> tuple:
    """`_read_disk` 와 같되 까닭에 내용의 해시가 붙는다."""
    data, why = _read_disk(base, rel)
    return data, why and M.stamp(why, _disk_id(base, rel))


def _names(base, folder: str) -> tuple:
    """(폴더 안의 경로들, 읽지 못한 까닭 | None)."""
    path = os.path.join(str(base), folder)
    why = inside_root(path, base)
    try:
        return [] if why else [folder + "/" + n for n in sorted(os.listdir(path))], why
    except (FileNotFoundError, NotADirectoryError):   # 이 로드맵이 없는 브랜치의 작업 폴더
        return [], None
    except OSError as exc:
        return [], exc.strerror or type(exc).__name__


def _disk_files(base, place: Place) -> list:
    """작업 폴더의 하신 말 파일 [(경로, 바이트 | None, 까닭 | None)]. 읽지 못한 폴더도 한 줄이다."""
    before, after = place.said_parts()
    folder = before.rstrip("/")
    paths, why = _names(base, folder)
    unread = [(folder, why)]
    if after.startswith("/"):   # 에픽마다 폴더가 하나다
        inside = [(path, *_names(base, path)) for path in paths]
        paths, unread = [p for _folder, found, _why in inside for p in found], unread + [(f, w) for f, _found, w in inside]
    return [(f, None, w) for f, w in unread if w] + [(p, *_read_source(base, p)) for p in paths if place.epic_of(p)]


def _tree(top, commit: str, rel: str, place: Optional[Place] = None) -> list:
    """커밋의 `rel` 에 있는 것 [(경로, 바이트 | None, 까닭 | None)]. `place` 를 주면 `rel` 폴더 아래의 하신 말 파일만이다."""
    rc, out, err = _git(top, "ls-tree", "-z", "--full-tree", *(["-r"] if place else []), commit, "--", rel)
    if rc:
        return [(rel.rstrip("/"), None, M.stamp("git ls-tree 실패(rc %d): %s" % (rc, err), commit.encode("ascii")))]
    files = []
    for entry in out.decode("utf-8", "replace").split("\0")[:-1]:
        meta, _tab, path = entry.partition("\t")
        mode, _kind, sha = meta.split(" ")
        if place and not place.epic_of(path):
            continue
        data, why = None, NOT_REGULAR
        if mode in ("100644", "100755"):
            rc, blob, err = _git(top, "cat-file", "blob", sha)
            data, why = (None, "git cat-file 실패(rc %d): %s" % (rc, err)) if rc else (blob, None)
        files.append((path, data, why and M.stamp(why, sha.encode("ascii"))))
    return files


def _tree_files(top, commit: str, place: Place) -> list:
    return _tree(top, commit, place.said_parts()[0], place)


def _read_tree(top, commit: str, rel: str) -> tuple:
    found = _tree(top, commit, rel)
    return found[0][1:] if found else (None, None)


def _text(data: bytes) -> tuple:
    """(글 | None, 까닭 | None). 줄 끝은 그대로다."""
    try:
        return regular_text(True, data), None
    except Unreadable as exc:
        return None, str(exc)


def _source_text(data: Optional[bytes], why: Optional[str], missing: str) -> tuple:
    """출처 하나를 읽은 결과 → (글 | None, 해시가 붙은 까닭 | None). `why` 에는 이미 붙어 있다."""
    if data is None:
        return None, why or M.stamp(missing, b"")
    text, why = _text(data)
    return text, why and M.stamp(why, data)


# ── 이 컴퓨터에서 쌓은 열쇠 ───────────────────────────────────────────────────

def _keys_path(root, roadmap: str) -> Path:
    return L.mpath(root, roadmap).parent / KEYS_FILE


def known_keys(root, roadmap: str) -> set:
    """이 컴퓨터에서 쌓았거나 사용자가 자기 말이라고 확인한 항목의 `item_digest`. 꼴이 다른 줄은 뺀다.
    파일이 없으면 비어 있고, 읽지 못하면 Fail(3)."""
    base = state_root(str(root)).parent.parent   # 상태 폴더는 아직 없을 수 있다
    data, why = _read_disk(base, os.path.relpath(str(_keys_path(root, roadmap)), str(base)))
    text, why = (None, why) if data is None else _text(data)
    if why:
        raise L.Fail(3, "열쇠 목록을 읽지 못했다 — %s" % why)
    return {line for line in (text or "").split("\n") if re.fullmatch(r"[0-9a-f]{64}", line)}


def remember(root, roadmap: str, items) -> None:
    known = known_keys(root, roadmap)
    new = [d for d in dict.fromkeys(map(M.item_digest, items)) if d not in known]
    if not new:
        return
    try:
        folder = L.mdir_for_write(root, roadmap)
        folder.mkdir(parents=True, exist_ok=True)
        nofollow_write._append(str(folder / KEYS_FILE), "".join(d + "\n" for d in new).encode("utf-8"))
    except (OSError, nofollow_write.WriterError) as exc:
        raise L.Fail(3, "열쇠 목록에 쓰지 못했다 — %s" % exc)


# ── 출처 ─────────────────────────────────────────────────────────────────────

class _Heard:
    """여러 자리에서 읽은 항목 — 같은 말은 하나로 모으고, 받을 에픽마다 어디에 있었는지 적는다. 같은 말인지는 `item_digest` 로 본다."""

    def __init__(self, place: Place):
        self.place = place
        self.items: Dict[str, M.Item] = {}
        self.homes: Dict[str, Dict[str, Dict[str, str]]] = {}   # 에픽 → 해시 → {파일 이름: 자리}
        self.merged, self.moved = set(), set()   # 기본 브랜치에 있는 해시 · `moved_to:` 파일의 (에픽, 해시)
        self.owned = set()                       # 커밋된 파일에 그 에픽 자기 말로 든 해시
        self._first: Dict[str, str] = {}         # 열쇠 → 그 열쇠로 처음 읽은 해시
        self.unread: List[Tuple[str, str]] = []
        self._seen: Dict[tuple, set] = {}        # 읽은 (이름, 바이트) → 그 에픽 자기 말의 해시

    def add(self, epic: str, item: M.Item, name: str, where: str, data: bytes) -> None:
        """열쇠는 적힌 것이 아니라 내용에서 다시 계산한 것을 쓴다 — 글이 바뀐 항목이 옛 열쇠로 하신 말이 되지 않는다."""
        key, digest = M.item_key(item), M.item_digest(item)
        if self._first.setdefault(key, digest) != digest:
            self.unread.append((where, M.stamp("%s — 다른 자리에 같은 열쇠의 다른 내용이 있다" % key, data)))
        self.items.setdefault(digest, item)
        self.homes.setdefault(epic, {}).setdefault(digest, {}).setdefault(name, where)

    def files(self, label: str, files: list, merged: bool = False, committed: bool = False) -> None:
        for path, data, why in files:
            name = path[len(self.place.folder) + 1:]
            where = "%s(%s)" % (name or "로드맵 폴더", label)
            if data is None:
                self.unread.append((where, why or "읽는 사이 파일이 없어졌다"))
                continue
            again, own = (name, data) in self._seen, self._seen.setdefault((name, data), set())
            if again:   # 작업 트리에서 먼저 읽은 파일이 브랜치에도 그대로 있다
                if committed:
                    self.owned |= own
                continue
            text, why = _text(data)
            parsed = M.parse_file(text) if text is not None else M.ParsedFile("", "", "", [], [why])
            self.unread += [(where, M.stamp(why, data)) for why in parsed.problems]
            epic = self.place.epic_of(path)
            for header, item in parsed.items:
                if merged and header == M.item_key(item):
                    self.merged.add(M.item_digest(item))
                if parsed.moved_to:
                    self.moved.add((epic, M.item_digest(item)))
                if item.to in ("", epic):
                    own.add(M.item_digest(item))
                self.add(item.to or epic, item, name, where, data)
            if committed:
                self.owned |= own

    def pending(self, where: str, rows: list, notices: list) -> None:
        """쌓인 기록의 하신 말 — 읽지 못한 줄은 이 에픽의 것만 읽지 못한 출처다. 다른 에픽의 것은 알리기만 한다."""
        def miss(row, why):
            if self.place.epic in ("", row["에픽"]):
                self.unread.append((where, M.stamp(why, row["글"].encode("utf-8", "replace"))))
            else:
                notices.append("%s 에 읽지 못한 다른 에픽의 줄이 있다: %s — %s" % (where, row["에픽"], one_line(why)))
        for row in rows:
            if row["절"] != M.SECTION:
                continue
            try:
                header, item = M.from_cell(row["글"])
            except M.WordsError as exc:
                miss(row, str(exc))
                continue
            if header != M.item_key(item):
                miss(row, "%s — 내용이 열쇠와 맞지 않는다" % header)
            self.add(row["에픽"], item, where, where, row["글"].encode("utf-8", "replace"))

    def orphans(self, epics: list) -> List[str]:
        """로드맵에 없는 에픽에 남아 있고 있는 에픽으로 옮겨지지 않은 말 — 에픽마다 한 줄."""
        living = set().union(*(self.homes.get(e, {}) for e in epics))
        out = []
        for epic in sorted(set(self.homes) - set(epics)):
            left = {k: v for k, v in self.homes[epic].items() if k not in living and (epic, k) not in self.moved}
            if left:
                places = dict.fromkeys(w for found in left.values() for w in found.values())
                out.append("%s %d개 — %s" % (epic, len(left), " · ".join(places)))
        return out


def _statements(place: Place, main: str, block: dict, unread: list, notices: list) -> list:
    """묶음이나 원자료 사본의 원문 줄. 작업 트리의 것을 읽고, 없으면 기본 브랜치의 것을 읽는다."""
    top, folder, epic, path = place.top, place.folder, place.epic, place.original(block)
    if not path:
        why = "로드맵에서 묶음 경로를 얻지 못했다(%s)" % (block.get("reason") or "묶음 칸이 없다")
        content = _git(top, "rev-parse", "%s:%s" % (main, folder))[1] + _disk_id(top, "%s/%s.md" % (folder, epic))
        unread.append(("%s 의 묶음" % epic, M.stamp(why, content)))
        return []
    name = path.rpartition("/")[2]
    (data, why), (base, _why) = _read_source(top, path), _read_tree(top, main, path)
    if data is None and why is None:
        data, why = _read_tree(top, main, path)
    elif None not in (data, base) and data.replace(b"\r\n", b"\n") != base.replace(b"\r\n", b"\n"):
        notices.append("%s — 작업 트리의 파일이 기본 브랜치의 것과 달라 작업 트리의 것을 읽었다" % path)
    text, why = _source_text(data, why, "파일이 없다")
    if text is None:
        unread.append((name, why))
        return []
    if place.team:
        rows, problems = M.original_rows(data, name)
        unread += [(name + (" · " + source if source else ""), why) for source, why in problems]
        return rows
    rows, problems = M.statement_rows(text, name + " §6")
    unread += [(name + " §6", M.stamp(p, data)) for p in problems]
    return rows


def _branches(block: dict) -> list:
    """한 에픽의 브랜치 이름들."""
    return list(dict.fromkeys(list(block.get("branches") or []) + field_list(str(block.get("branch") or ""))))


def _tips(top, name: str) -> list:
    """브랜치 하나의 로컬 끝과 원격 끝 [(이름, 커밋 | None)]."""
    return [(label, branch_tip.resolve(top, ref + name)) for label, ref in
            ((name, LOCAL), ("origin/" + name, REMOTE))]


def _pending(place: Place, heard: _Heard, notices: list) -> None:
    """쌓인 기록 — 이 컴퓨터의 기계 상태와, 새 형식이면 상태 브랜치도. 상태 브랜치가 없는 것은 읽지 못한 것이 아니다."""
    top, roadmap = place.top, place.roadmap
    try:
        heard.pending(PENDING, L.load(top, roadmap)[PENDING], notices)
    except L.Fail as exc:
        heard.unread.append((PENDING, M.stamp(str(exc), _disk_id(*os.path.split(L.mpath(top, roadmap))))))
    if not place.team:
        return
    tip, why = CB.seen_tip(top, place.name)
    if tip is None:
        heard.unread += [(ON_BRANCH, M.stamp(why, why.encode("utf-8")))] if why else []   # 까닭에 갈라진 두 끝이 적혀 있다
        return
    data, why = _read_tree(top, tip, "%s/%s" % (place.folder, CB.PENDING_FILE))
    if data is not None:
        try:
            rows, unconfirmed, _bad = LS.pending_rows(top, roadmap)
        except CB.BranchError as exc:
            why = M.stamp(str(exc), data)
        else:
            heard.pending(ON_BRANCH, rows, notices)
            bad = [line for line in data.split(b"\n") if LS._parse_pending(line.decode("utf-8", "replace"))[1]]
            if bad:   # 해시는 틀린 줄만의 것이다 — 다른 줄이 더해져도 「직접 읽음」 이 이어진다
                heard.unread.append((ON_BRANCH, M.stamp("꼴이 틀린 줄 %d개" % len(bad), b"\n".join(bad))))
            why = M.stamp(LS.FOREIGN_UNMEASURED, data) if unconfirmed is None else None
    if why:
        heard.unread.append((ON_BRANCH, why))


def _other_places(place: Place, main: str, report: dict, heard: _Heard, notices: list) -> None:
    """에픽 브랜치(로컬 · origin)와 이 컴퓨터의 다른 작업 폴더."""
    top, seen, missing = place.top, {main}, []
    for block in report.get("blocks") or []:
        for name in _branches(block):
            found = _tips(top, name)
            if not any(commit for _label, commit in found):
                missing.append("%s(%s)" % (block["id"], name))
            for label, commit in found:
                if commit and commit not in seen:
                    seen.add(commit)
                    heard.files(label, _tree_files(top, commit, place), committed=True)
    if missing:
        notices.append("브랜치가 없어 읽을 것이 없었다: " + " · ".join(missing))
    try:
        trees = L.worktrees(top)
    except L.Fail as exc:
        heard.unread.append(("다른 작업 폴더", str(exc)))
        return
    for tree in trees:
        if tree["path"] == str(Path(top).resolve()):
            continue
        if not os.path.isdir(tree["path"]):
            notices.append("작업 폴더가 없어 읽지 못했다: %s(%s)" % (tree["path"], tree["branch"]))
            continue
        name = tree["branch"] if tree["branch"] != "detached" else Path(tree["path"]).name
        heard.files("작업 폴더 " + name, _disk_files(tree["path"], place))


def _describe(key: str, item: M.Item, where: str) -> str:
    asked = "질문: 「%s」 · " % item.question if item.question else ""
    return "- " + CB.visible(one_line("`%s` · %s · %s · %s · %s — %s" % (key, item.when, item.kind, item.where, asked + item.text, where)))


def _brief_lines(top, main: str, roadmap: str, unread: list) -> list:
    """원본 결과물에서 묶음에 실리지 않는 줄. 로드맵도 결과물도 기본 브랜치의 것이다."""
    head, _why = _read_tree(top, main, roadmap)
    path = unquote(frontmatter((head or b"").decode("utf-8", "replace")).get("source_brief", ""))
    data, why = _read_tree(top, main, path) if path else (None, M.stamp("로드맵에서 원본 결과물의 경로를 얻지 못했다", head or b""))
    text, why = _source_text(data, why, "기본 브랜치에 파일이 없다")
    lines, problems = M.unnumbered_lines(text) if text is not None else ([], [])
    unread += [("원본 결과물 " + path, p) for p in ([why] if why else [M.stamp(p, data) for p in problems])]
    return ["### 원본 결과물의 번호 없는 줄 — `%s`" % path, ""] + ["- " + line for line in lines] + [""] if lines else []


def _default_branch(top) -> tuple:
    try:
        main, name, why = repo_defaults.default_branch(str(top))
    except repo_defaults.SettingsError as exc:
        main, why = None, str(exc)
    if not main:
        raise L.Fail(3, why)
    return main, name


def _hear(place: Place, default: tuple, report: dict, heard: _Heard, notices: list) -> tuple:
    """하신 말 파일과 쌓인 기록을 모두 읽는다 → (하신 말로 치는 해시, 열쇠 목록을 읽었나)."""
    top, roadmap, (main, name) = place.top, place.roadmap, default
    heard.files("기본 브랜치 " + name, _tree_files(top, main, place), merged=True, committed=True)
    _pending(place, heard, notices)
    heard.files(HERE, _disk_files(top, place))
    _other_places(place, main, report, heard, notices)
    try:
        return known_keys(top, roadmap) | heard.merged, True
    except L.Fail as exc:
        heard.unread.append(("열쇠 목록", M.stamp(str(exc), _disk_id(*os.path.split(_keys_path(top, roadmap))))))
        return heard.merged, False


def _shown(unread: list) -> list:
    return [(CB.visible(p), CB.redact(CB.visible(one_line(w)))) for p, w in unread]


def read_sources(place: Place, report: Optional[dict] = None) -> Sources:
    """한 에픽의 말이 있을 수 있는 자리를 모두 읽는다. `report` 는 `conductor_ledger._status` 의 결과 — 없으면 여기서 계산한다."""
    top, roadmap, epic = place.top, place.roadmap, place.epic
    report = report or L._status(top, roadmap)
    block = L._block(report, epic)
    default = _default_branch(top)
    heard, notices = _Heard(place), []
    rows = _statements(place, default[0], block, heard.unread, notices)
    trusted, keys_read = _hear(place, default, report, heard, notices)

    items, unverified, told = {}, [], []
    mine = heard.homes.get(epic, {})
    for digest in sorted(mine, key=lambda d: (heard.items[d].when, heard.items[d].nth)):
        item, where = heard.items[digest], " · ".join(mine[digest].values())
        key = M.item_key(item)
        if digest not in trusted:
            unverified.append((key, item, where))
            continue
        if key in items:   # 줄 번호가 겹쳐 표에 함께 실을 수 없다 — `_Heard.add` 가 읽지 못한 출처로 냈다
            continue
        items[key] = item
        rows += M.item_rows(key, item, where)
        if item.kind == "알림":
            told.append(_describe(key, item, where))
    reference = []
    for title, lines in (("누가 더했는지 확인되지 않음", [_describe(*u) for u in unverified]), ("다른 세션이 보낸 알림", told)):
        reference += ["### " + title, ""] + lines + [""] if lines else []
    reference += _brief_lines(top, default[0], roadmap, heard.unread)
    handoffs = report.get("handoffs")
    count = "세지 못했다" if handoffs is None else "%d개" % sum(1 for h in handoffs if h.get("receiver") == epic)
    reference += ["### 받는 넘김", "", "- %s — `control_plane.py show %s %s`" % (count, roadmap, epic)]
    return Sources(rows, items, unverified, reference, _shown(heard.unread), heard.orphans([b["id"] for b in report["blocks"]]), notices, keys_read)


# ── 명령 ─────────────────────────────────────────────────────────────────────

def _top(worktree: Optional[str]) -> Path:
    if worktree is not None and not os.path.isdir(worktree):
        raise L.Fail(2, "--worktree 폴더가 없다: %s" % worktree)
    return L.top(worktree)


def _fetch(top) -> List[str]:
    rc, _out, err = _git(top, "fetch", "--quiet", "origin", timeout=FETCH_TIMEOUT)
    return ["원격에서 받아 오지 못해 마지막으로 받은 판을 읽었다 — %s" % CB.redact(one_line(err) or "rc %d" % rc)] if rc else []


def _branch(top) -> str:
    """작업 트리의 브랜치 이름. detached HEAD 면 빈 글."""
    rc, out, _err = L.git(top, "symbolic-ref", "--quiet", "--short", "HEAD")
    return "" if rc else out


def _at(top, rel: str) -> str:
    name = _branch(top)
    return "%s(%s)" % (os.path.join(str(top), rel), "브랜치 " + name if name else "브랜치 없음 — detached HEAD")


def _write(top, rel: str, text: str) -> str:
    """작업 트리 안에 링크를 따라가지 않고 쓴다. 쓴 절대 경로와 브랜치를 낸다."""
    path = os.path.join(str(top), rel)
    why = inside_root(path, top)
    try:
        if not why:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            nofollow_write.replace_bytes(path, text.encode("utf-8"))
    except OSError as exc:
        why = exc.strerror or type(exc).__name__
    if why:
        raise L.Fail(3, "쓰지 못했다 — %s: %s" % (path, why))
    return _at(top, rel)


def _read_table(place: Place) -> Optional[M.ParsedTable]:
    """적어 둔 표. 없으면 None."""
    data, why = _read_disk(place.top, place.table())
    if data is None and why is None:
        return None
    text, why = _text(data) if data is not None else (None, why)
    return M.parse_table(text) if text is not None else M.ParsedTable([], [], [why])


def _old_table(place: Place) -> Optional[M.ParsedTable]:
    """`_read_table` 과 같되, 한 줄이라도 읽지 못하면 Fail(3) — 그 줄의 처리를 잃은 채 다시 쓰지 않는다."""
    old = _read_table(place)
    if old and old.problems:
        raise L.Fail(3, "표를 다 읽지 못해 멈췄다 — %s\n%s" % (
            place.top / place.table(), "\n".join("- " + p for p in old.problems)))
    return old


def _start(a) -> tuple:
    """(자리, 상태 계산, 알림) — 원격을 받아 온 뒤에 읽는다. `collect` 는 에픽을 받지 않는다."""
    top = _top(a.worktree)
    notices = _fetch(top)
    report = L._status(top, a.roadmap)
    if a.epic is not None:
        L._block(report, a.epic)
    return Place(top, report.get("roadmap") or a.roadmap, a.epic or "", report.get("layout")), report, notices


def _show(head: str, *lists) -> None:
    print(head)
    for title, lines in lists:
        if lines:
            print("\n".join([title + ":"] + ["- " + CB.visible(line) for line in lines]))


def _unread_lines(unread: list) -> list:
    return ["%s — %s%s" % (p, w, " · %s %s" % (M.READ_MARK, r) if r else "") for p, w, r in unread]


def c_list(a) -> int:
    place, report, notices = _start(a)
    old = _old_table(place) or M.ParsedTable([], [], [])
    src = read_sources(place, report)
    unverified = {key for key, _item, _where in src.unverified} - set(src.trusted_items)
    entries, held = M.hold_unconfirmed(old, M.merge_table(old, src.rows), unverified if src.keys_read else ())
    entries, told = M.apply_overrides(old, entries, src.trusted_items)
    unread = M.merge_unread(old.unread, src.unread)
    text = M.render_table(place.epic, place.roadmap, entries, src.reference, unread, held)
    broken = M.parse_table(text).problems
    if broken:
        raise L.Fail(3, "만든 표를 되읽지 못해 쓰지 않았다\n" + "\n".join("- " + p for p in broken))
    wrote = _write(place.top, place.table(), text)

    fresh, had = M.fresh_rows(old, entries), {e.row.rid for e in old.entries if e.verdict}
    emptied = [rid for rid in fresh if rid in had]
    kept = sorted({e.row.rid for e in entries} - {r.rid for r in src.rows})
    unsure = [rid for rid in kept if rid.partition("#")[0] in unverified]
    lost = [rid for rid in kept if rid not in unsure]
    notices += src.notices + told
    if emptied:
        notices.append("글이 달라져 적어 둔 처리를 물려주지 않은 줄: " + " · ".join(emptied))
    if held:
        notices.append("하신 말인지 확인되지 않아 표에서 `%s` 로 옮겨 둔 줄: %s" % (M.REFERENCE_HEADING, " · ".join(e.row.rid for e in held)))
    if unsure:
        notices.append("열쇠 목록을 읽지 못해 하신 말인지 확인하지 못한 채 표에 그대로 둔 줄: " + " · ".join(unsure))
    if lost:
        notices.append("이번에 이 에픽의 말로 읽히지 않아 옛 표의 것을 그대로 둔 줄: " + " · ".join(lost))
    _show("[spec-distill] %s — 줄 %d개 · 새 줄 %d개 · 누가 더했는지 확인되지 않은 말 %d개 · 읽지 못한 출처 %d개"
          % (place.epic, len(entries), len(fresh), len(src.unverified), len(unread)),
          ("확인되지 않은 말", ["%s — %s" % (key, where) for key, _item, where in src.unverified]),
          ("읽지 못한 출처", _unread_lines(unread)), ("로드맵에 없는 에픽에 남은 말", src.orphans), ("알림", notices))
    print("썼다 — " + wrote)
    return 3 if unread else 0


def _spec_text(top, path: str) -> str:
    path = Path(top, path)
    if not path.is_file():
        raise L.Fail(2, "--spec 파일이 없다: %s" % path)
    try:
        text, why = _text(path.read_bytes())
    except OSError as exc:
        text, why = None, exc.strerror or type(exc).__name__
    if text is None:
        raise L.Fail(3, "설계문서를 읽지 못했다 — %s: %s" % (path, why))
    return text


def _said_digests(place: Place) -> tuple:
    """(작업 트리의 하신 말 파일에서 읽은 항목의 `item_digest`, 다 읽지 못한 까닭 | 빈 값). 다른 에픽에 보낼 항목은 설계 리뷰가 이 설계의 요구로 읽지 않아 뺀다."""
    data, why = _read_disk(place.top, place.said())
    text, why = _text(data) if data is not None else (None, why)
    if text is None:
        return set(), why
    parsed = M.parse_file(text)
    return {M.item_digest(item) for _header, item in parsed.items if item.to in ("", place.epic)}, " · ".join(parsed.problems)


def _spec_left(place: Place, entries: list, src: Sources, spec: str) -> tuple:
    """`--spec` 이면 더 보는 것 → (남은 것, 이름마다 수). 설계 리뷰는 작업 트리의 하신 말 파일만 읽으므로, 표의 말이 거기 있어야 한다."""
    later = any(row.rid.startswith("U-") for row in [e.row for e in entries] + src.rows)
    exists = os.path.lexists(str(place.top / place.said()))
    left, counts = M.spec_problems(entries, spec, place.said() if later or exists else M.NO_WORDS, place.table())
    kept, unread = _said_digests(place)
    for rid in [e.row.rid for e in entries if e.row.rid.startswith("U-")]:
        item = src.trusted_items.get(rid.partition("#")[0])
        if item is None:
            left.append("%s — 지금 이 에픽의 하신 말로 읽히지 않아, 하신 말 파일에 있는지 견주지 못했다" % rid)
        elif M.item_digest(item) not in kept:
            left.append("%s — %s" % (rid, "하신 말 파일을 다 읽지 못했고, 읽은 데에는 이 말이 없다" if unread else "하신 말 파일에 아직 없다: " + place.said()))
    return left, counts


def c_check(a) -> int:
    place, report, notices = _start(a)
    spec = _spec_text(place.top, a.spec) if a.spec is not None else None
    old = _old_table(place)
    if old is None:
        raise L.Fail(3, "표가 없어 확인하지 못했다 — %s" % (place.top / place.table()))
    src = read_sources(place, report)
    left = M.table_problems(old.entries, src.rows, [b["id"] for b in report["blocks"] if b["id"] != place.epic])
    counts = ""
    if spec is not None:
        more, outside = _spec_left(place, old.entries, src, spec)
        left += more
        counts = "".join(" · 「%s」 %d개" % pair for pair in outside)
    unread = M.merge_unread(old.unread, src.unread)
    read = sum(1 for _place, _why, record in unread if record)
    _show("[spec-distill] %s — 표의 줄 %d개 · 남은 것 %d개 · 누가 더했는지 확인되지 않은 말 %d개 · 읽지 못한 출처 %d개 가운데 직접 읽은 것 %d개%s"
          % (place.epic, len(old.entries), len(left), len(src.unverified), len(unread), read, counts),
          ("남은 것", left), ("읽지 못한 출처", _unread_lines(unread)), ("알림", notices + src.notices))
    return 3 if read < len(unread) else 1 if left else 0


def _listed_specs(block: dict) -> list:
    """로드맵이 경로로 적어 둔 설계문서 — `roadmap_status.find_specs` 는 이 가운데 읽을 수 있는지 모르는 것을 말없이 뺀다."""
    if "산출물" in block["fields"]:
        return field_list(block["fields"]["산출물"])
    return [field_text(block["fields"]["spec"]).strip().strip("`")] if block["kind"] == "branch" else []


def _approval(git, tree: str, block: dict, bundle, specs_dir: str) -> tuple:
    """옛 형식 — 그 커밋의 설계문서에 있는 승인 → (날짜 | None, 읽은 문서들, 읽지 못한 까닭들)."""
    specs = roadmap_status.find_specs(git, tree, block, bundle, specs_dir)
    when, why = roadmap_status.approval_of(git, tree, specs)
    return when, specs, ([why] if why else []) + [
        "설계문서를 읽지 못했다 — " + path for path in dict.fromkeys(specs + _listed_specs(block))
        if not git.absent(tree, path) and git.blob(tree, path) is None]


def _team_approval(git, tree: str, block: dict, team) -> tuple:
    """새 형식 — 과제 `INTENT.md` 의 결정 기록에 있는 승인. 그 커밋에 파일이 없다고 확인되면 승인도 없는 것이다."""
    path = team.intent(block["id"])
    when, why = team_status.Reader(git, None, team, None).approved(tree, block)
    return when, [path], [why] if why and not git.absent(tree, path) else []


def design_state(root, roadmap: str, epic: str, report: Optional[dict] = None) -> Tuple[str, str]:
    """(「끝남」 | 「진행」 | 「모름」, 근거) — 단계 이름이 아니라 설계문서의 승인 기록으로 본다. 상태 계산은 브랜치마다 끝 하나만 보고
    머지를 알아보지 못할 때도 있어, 에픽 브랜치의 로컬 · 원격 끝과 기본 브랜치를 모두 읽는다. 「진행」 은 그 어디에도 승인이 없고
    읽지 못한 것도 없다는 뜻이다. `report` 는 `conductor_ledger._status` 의 결과."""
    report = report or L._status(root, roadmap)
    block = L._block(report, epic)
    basis = "단계 %s · %s" % (block["stage"], block.get("reason"))
    team = report.get("layout") == team_layout.LAYOUT_TEAM
    if block["stage"] in L.DONE or team and block["stage"].startswith(PAST_DESIGN):
        return "끝남", basis
    specs_dir = (report.get("settings") or {}).get("specs_dir")
    if not team and not specs_dir:
        return "모름", "설계문서 폴더의 설정을 읽지 못했다"
    try:
        if team:
            look, args = _team_approval, (L._ls(CB.team_of, root, roadmap),)
        else:
            look, args = _approval, (block.get("bundle"), specs_dir)
        parsed = next(b for b in L._roadmap_blocks(root, roadmap) if b["id"] == epic)
    except L.Fail as exc:
        return "모름", str(exc)
    git, unread = roadmap_status.Git(str(root)), [basis] if block["stage"] == L.UNCOUNTED_STAGE else []
    for label, tree in [tip for name in _branches(block) for tip in _tips(root, name)] + [("기본 브랜치", roadmap_status.DEFAULT_REF)]:
        if not tree:
            continue
        when, docs, why = look(git, tree, parsed, *args)
        if when:
            return "끝남", "%s 승인 — %s(%s)" % (when, " · ".join(docs), label)
        unread += ["%s: %s" % (label, w) for w in why]
    unread += git.failures
    return ("모름", " · ".join(unread)) if unread else ("진행", basis)


def _new_item(a) -> M.Item:
    """명령 줄이 준 말 하나. 글 파일의 마지막 줄바꿈 하나는 파일의 끝 표시로 보고 뺀다."""
    left = [name for name, value in (("--kind", a.kind), ("--where", a.where), ("--text-file", a.text_file)) if value is None]
    if left:
        raise L.Fail(2, "빠진 인자: " + " · ".join(left))
    try:
        text = re.sub(r"\r?\n\Z", "", Path(a.text_file).read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        raise L.Fail(2, "글 파일을 읽지 못했다 — %s" % exc)
    if not text.strip():
        raise L.Fail(2, "글이 비었다: %s" % a.text_file)
    item = M.Item(L.now() if a.when is None else a.when, a.kind, a.where, text, a.question or "", 1 if a.nth is None else a.nth,
                  tuple(a.overrides), tuple(a.answers))
    try:
        M.to_cell(item)
    except M.WordsError as exc:
        raise L.Fail(2, str(exc))
    return item


def _check_targets(place: Place, report: dict, item: M.Item) -> None:
    """`뒤집음:` · `답함:` 이 가리키는 것이 받을 에픽에 있는지."""
    if not item.overrides and not item.answers:
        return
    src = read_sources(place, report)
    ids = set(report.get("unassigned") or []).union(*(b.get("ids") or [] for b in report["blocks"]))
    wrong = [("--overrides", t, M.override_problem(t, src.rows, ids, report.get("unassigned") is not None)) for t in item.overrides]
    wrong += [("--answers", k, "" if k in src.trusted_items else "이 에픽의 하신 말에서 찾지 못했다") for k in item.answers]
    lines = ["- %s %r — %s" % w for w in wrong if w[2]]
    if lines:
        lines += ["- 읽지 못한 출처: %s — %s" % u for u in src.unread]
        lines += ["- 누가 더했는지 확인되지 않은 말: %s" % key for key, _item, _where in src.unverified]
        raise L.Fail(2, "남기지 않았다\n" + "\n".join(lines))


def _said_problems(place: Place, text: str) -> list:
    """그 에픽의 하신 말 파일에 있는 문제."""
    got = M.parse_file(text)
    if M.BAD_HEAD in got.problems or (got.epic, got.roadmap) == (place.epic, place.roadmap):
        return got.problems
    return got.problems + ["머리말의 에픽과 로드맵이 이 자리의 것과 다르다: %s · %s" % (got.epic, got.roadmap)]


def _edit_said(place: Place, edit) -> tuple:
    """그 에픽의 하신 말 파일을 `edit(글)` 로 고친다 → (앞의 글, 뒤의 글). 파일이 없으면 머리말만 있는 글에서 시작하고, 글이 그대로면
    쓰지 않는다. 고칠 수 없으면 파일을 그대로 두고 Fail(3)."""
    path, rel = place.top / place.said(), place.said()
    data, why = _read_disk(place.top, rel)
    text, why = _text(data) if data is not None else (None, why)
    if why:
        raise L.Fail(3, "하신 말 파일을 읽지 못했다 — %s: %s" % (path, why))
    if text is None:
        text = M.render_file(place.epic, place.roadmap, [])
    try:
        new = edit(text)
    except M.WordsError as exc:
        raise L.Fail(3, "하신 말 파일에 덧붙일 수 없어 고치지 않았다 — %s: %s%s" % (
            path, exc, "".join("\n- " + p for p in _said_problems(place, text) if p != str(exc))))
    if new != text:
        _write(place.top, rel, new)
    return text, new


def _to_said_file(place: Place, report: dict, own: str, item: M.Item) -> tuple:
    """자기 에픽의 하신 말 파일에 덧붙인다 → (더했나, 있는 곳의 줄)."""
    mine = place._replace(epic=own)
    item = replace(item, to="" if own == place.epic else place.epic)
    text, new = _edit_said(mine, lambda text: M.append_items(text, [item]))
    pushed = _branch(place.top) in {b for block in report["blocks"] for b in _branches(block)}
    return new != text, ["남은 자리: " + _at(place.top, mine.said()), "이 컴퓨터에서는 이 레포의 어느 작업 폴더에서든 `list` 가 지금 읽는다",
                         "다른 컴퓨터에서는 커밋해 올린 뒤에 읽고, 머지되거나 거기서 확인하기 전에는 확인되지 않은 말로 나온다" if pushed else
                         "다른 컴퓨터에서는 기본 브랜치에 들어간 뒤에 읽는다 — 지금 브랜치는 로드맵에 적힌 에픽 브랜치가 아니다"
                         ] + ["그 파일에 전부터 있던 문제: " + p for p in _said_problems(mine, text)]


def _on_branch(place: Place, row: dict, *refs: str) -> bool:
    """상태 브랜치의 그 끝(`LOCAL` · `REMOTE`) 어디에든 이 줄이 있나."""
    tips = [branch_tip.resolve(place.top, ref + CB.branch_of(place.name)) for ref in refs]
    path = "%s/%s" % (place.folder, CB.PENDING_FILE)
    return any(row in LS._parse_pending(CB.read(place.top, tip, path))[0] for tip in tips if tip)


def _to_branch(place: Place, row: dict, session: str) -> tuple:
    """상태 브랜치의 쌓인 기록에 더한다 → (더했나, 있는 곳의 줄). 쓰기는 커밋을 만든 뒤에도 실패할 수 있어, 오류가 나면 로컬 끝을
    다시 읽어 말이 남았는지 본다."""
    notes, pushed, added = [], False, not _on_branch(place, row, LOCAL, REMOTE)
    if added:
        try:
            res = LS.pending_add(place.top, place.roadmap, session, row)
            pushed, notes = res.pushed, list(res.notes)
            if res.commit is None:
                raise CB.BranchError(3, " · ".join(notes) or "상태 브랜치에 바뀐 것이 없다")
        except Exception as exc:
            if not _on_branch(place, row, LOCAL):
                raise L.Fail(3, "상태 브랜치에 쓰지 못했다 — %s" % exc)
            notes.append(str(exc))
    reach = "원격에도 있다" if pushed or _on_branch(place, row, REMOTE) else CB.NOT_PUSHED + " — 이 컴퓨터에만 있다"
    return added, ["남은 자리: %s — %s" % (ON_BRANCH, CB.branch_of(place.name)), reach] + notes


def _why_not_branch(place: Place) -> str:
    """새 형식인데 상태 브랜치에 쌓지 못하는 까닭."""
    if LS.pending_team(place.top, place.roadmap):
        remote = branch_tip.resolve(place.top, REMOTE + CB.branch_of(place.name))
        return NO_LOCAL_BRANCH if remote else LS.PENDING_NO_BRANCH
    return CB.availability(place.top, place.roadmap) or "작업 트리에서 새 형식의 로드맵을 읽지 못해 상태 브랜치에 쌓지 않았다"


def _to_ledger(place: Place, session: str, item: M.Item) -> tuple:
    """쌓인 기록에 더한다 → (더했나, 있는 곳의 줄). 이미 있는 말은 더하지 않는다. 표지가 이 세션 것이 아니면 Fail(5)."""
    row, added = {"에픽": place.epic, "절": M.SECTION, "글": M.to_cell(item)}, []
    here = ["이 컴퓨터에만 있다 — git 에 올라가지 않는다"]

    def put(data):
        if row not in data[PENDING]:
            data[PENDING].append(row)
            added.append(row)
    if place.team:
        L._ls(CB._need_marker, place.top, place.roadmap, session)
        if LS.pending_on_branch(place.top, place.roadmap):
            # 상태 브랜치가 생기기 전에 이 컴퓨터에 쌓은 말은 다시 더하지 않는다
            if row not in L.load(place.top, place.roadmap)[PENDING] or _on_branch(place, row, LOCAL, REMOTE):
                return _to_branch(place, row, session)
        else:
            here.append(_why_not_branch(place))
    L.update(place.top, place.roadmap, session, put)
    return bool(added), ["남은 자리: %s — %s" % (PENDING, L.mpath(place.top, place.roadmap))] + here


def _keep(place: Place, report: dict, a, item: M.Item) -> tuple:
    """표지를 쥔 세션이면 쌓인 기록에, 아니면 자기 에픽의 파일에 → (더했나, 있는 곳의 줄)."""
    try:
        return _to_ledger(place, L.session_or_fail(a.session), item)
    except L.Fail as exc:
        if exc.rc != 5:   # 5 는 표지가 이 세션 것이 아니라는 것이고, 그때 원장은 그대로다
            raise
        if a.own is None:
            raise L.Fail(2, "남기지 않았다 — 지휘 표지가 없는 세션은 `--own <자기 에픽>` 이 있어야 한다(%s)" % exc)
        return _to_said_file(place, report, a.own, item)


def c_add(a) -> int:
    if a.confirm is not None:
        return _confirm(a)
    item = _new_item(a)
    try:
        place, report, notices = _start(a)
        if a.own is not None:
            L._block(report, a.own)
        _check_targets(place, report, item)
        state, basis = ("", "") if item.answers else design_state(place.top, place.roadmap, place.epic, report)
        added, reach = _keep(place, report, a, item)
    except Exception as exc:
        known = isinstance(exc, L.Fail)
        if known and exc.rc != 3:
            raise
        raise L.Fail(3, "%s\n말은 남기지 않았다. 글은 %s 에 그대로 있다 — 까닭을 없앤 뒤 `add` 를 다시 부른다" % (
            exc if known else "내부 오류(%s: %s)" % (type(exc).__name__, exc), os.path.abspath(a.text_file)))
    key, failed = M.item_key(item), []
    try:
        remember(place.top, place.roadmap, [item])
    except L.Fail as exc:
        failed = [str(exc), "그래서 하신 말로 확인되지 않은 채다. 까닭을 없앤 뒤 `user_words.py add --confirm %s --roadmap %s --epic %s`"
                  % (key, place.roadmap, place.epic)]
    told = {"끝남": ["%s 의 설계는 끝났다 — %s" % (place.epic, basis),
                   "하신 말 파일은 설계를 시작할 때만 읽는다. 어떻게 할지 사용자가 답하면 `--answers %s` 로 남긴다" % key],
            "모름": ["%s 의 설계가 끝났는지 읽지 못했다 — %s" % (place.epic, basis)]}.get(state, [])
    _show("[spec-distill] %s — %s 에 관한 말%s" % (key, place.epic, "을 남겼다" if added else "이 이미 있어 더하지 않았다"),
          ("있는 곳", reach), ("말은 남았고 열쇠는 적지 못했다", failed), ("설계", told), ("알림", notices))
    return 3 if failed else 0


def _confirm(a) -> int:
    if any(v is not None for v in (a.kind, a.where, a.text_file, a.when, a.own, a.question, a.nth)) or a.overrides or a.answers:
        raise L.Fail(2, "`--confirm` 은 있는 말의 열쇠만 받는다 — 새 말은 따로 `add` 로 남긴다")
    place, report, notices = _start(a)
    src = read_sources(place, report)
    found = [u for u in src.unverified if u[0] == a.confirm]
    if a.confirm in src.trusted_items:
        found.append((a.confirm, src.trusted_items[a.confirm], "하신 말로 이미 확인됨"))
    if not found:
        raise L.Fail(2, "%s 에 관한 말에서 열쇠 %r 를 찾지 못했다%s" % (
            place.epic, a.confirm, "".join("\n- 읽지 못한 출처: %s — %s" % u for u in src.unread)))
    if len(found) > 1:
        raise L.Fail(2, "확인하지 않았다 — 열쇠 %s 가 서로 다른 글을 가리킨다. 사용자가 한 말은 `add` 로 새로 남긴다\n%s" % (
            a.confirm, "\n".join(_describe(*u) for u in found)))
    remember(place.top, place.roadmap, [found[0][1]])
    _show("[spec-distill] %s — 이 컴퓨터의 열쇠 목록에 있다" % a.confirm, ("확인한 말", [_describe(*found[0])[2:]]), ("알림", notices))
    return 0


def _to_commit(place: Place) -> str:
    """하신 말 파일을 HEAD 의 것과 바이트로 견준 사실."""
    (now, _why), (head, why) = _read_disk(place.top, place.said()), _read_tree(place.top, "HEAD", place.said())
    if why:
        return "HEAD 의 파일을 읽지 못해 커밋한 것과 같은지 확인하지 못했다 — " + why
    if now is None:
        return "파일은 없고, 만들지 않았다"
    return "HEAD 에 있는 파일과 같다" if now == head else "아직 커밋하지 않았다"


def c_post(a) -> int:
    place, report, notices = _start(a)
    src = read_sources(place, report)
    items, unread, stopped = list(src.trusted_items.values()), src.unread, None
    kept: List[str] = []
    try:
        text, new = _edit_said(place, lambda text: M.post_items(text, place.epic, items))
    except L.Fail as exc:
        there, _why = _said_digests(place)
        kept = [M.item_key(i) for i in items if M.item_digest(i) not in there]
        stopped, head, left = exc, "아무것도 올리지 않았다 · 올리지 못한 확인된 말 %d개" % len(kept), []
    else:
        old, now = M.parse_file(text), M.parse_file(new)
        had = {M.item_digest(i) for _key, i in old.items if i.to in ("", place.epic)}
        added = sum(M.item_digest(i) not in had for i in items)
        head = "올린 말 %d개 · 이미 있던 말 %d개 · 겹쳐서 걷은 항목 %d개" % (added, len(items) - added, len(old.items) + added - len(now.items))
        left = _said_problems(place, new)
        # 고친 파일의 문제는 `left` 가 지금 줄 번호로 낸다
        said = "%s(%s)" % (place.said()[len(place.folder) + 1:], HERE)
        told = _shown([(said, M.stamp(p, text.encode("utf-8"))) for p in old.problems])
        unread = [u for u in unread if u not in told]
    table = _read_table(place) or M.ParsedTable([], [], [])
    known = set(src.trusted_items) | {key for key, _item, _where in src.unverified}
    lost = [e.row.rid for e in table.entries if e.row.rid.startswith("U-") and e.row.rid.partition("#")[0] not in known]
    _show("[spec-distill] %s — %s · 누가 더했는지 확인되지 않아 옮기지 않은 말 %d개 · 읽지 못한 출처 %d개"
          % (place.epic, head, len(src.unverified), len(unread)),
          ("올리지 못한 확인된 말", kept),
          ("확인되지 않은 말", ["%s — %s" % (key, where) for key, _item, where in src.unverified]),
          ("읽지 못한 출처", ["%s — %s" % u for u in unread]), ("하신 말 파일에 남은 문제", left),
          ("표에 있으나 읽은 출처 어디에도 없어 올리지 못한 줄 — `check --spec` 이 계속 남은 것으로 낸다", lost),
          ("표를 다 읽지 못해 위와 같은 줄이 더 있는지 모른다", table.problems), ("알림", notices + src.notices))
    if stopped:
        raise stopped
    print("%s — %s · %s" % ("썼다" if new != text else "파일을 고치지 않았다", _at(place.top, place.said()), _to_commit(place)))
    return 3 if unread or left or table.problems else 0


def c_collect(a) -> int:
    session = L.session_or_fail(a.session)
    place, report, notices = _start(a)
    try:
        L.need_holder(place.top, place.roadmap, session)
    except L.Fail as exc:
        raise L.Fail(2 if exc.rc == 5 else exc.rc, "거두지 않았다 — 지휘 표지를 쥔 세션만 쌓인 기록에 쓴다(%s)" % exc)
    heard = _Heard(place)
    trusted, _read = _hear(place, _default_branch(place.top), report, heard, notices)
    epics = [b["id"] for b in report["blocks"]]
    sent = [(heard.items[digest], digest, epic, homes) for epic in epics for digest, homes in heard.homes.get(epic, {}).items()
            if any(place.epic_of("%s/%s" % (place.folder, name)) not in ("", epic) for name in homes)]
    added, failed, unverified, waiting, owned = [], [], [], 0, 0
    for item, digest, epic, homes in sorted(sent, key=lambda s: (s[0].when, s[0].nth)):
        name = "%s → %s" % (M.item_key(item), epic)
        if PENDING in homes or ON_BRANCH in homes:
            waiting += 1
        elif digest in heard.owned:
            owned += 1
        elif digest not in trusted:
            unverified.append("%s — %s" % (name, " · ".join(homes.values())))
        else:
            try:
                new, reach = _to_ledger(place._replace(epic=epic), session, item)
            except Exception as exc:   # 앞서 거둔 것이 무엇인지 내야 한다
                failed.append("%s — %s" % (name, exc))
                continue
            if new:
                added.append("%s — %s" % (name, " · ".join(reach)))
            else:   # 갈라진 상태 브랜치는 읽지 못한 자리지만, 그 끝에 이 줄이 있는지는 본다
                waiting += 1
    unread = _shown(heard.unread)
    _show("[spec-distill] 거둔 말 %d개 · 이미 쌓여 있던 말 %d개 · 어느 에픽이 이미 자기 말로 가진 말 %d개 · 쌓지 못한 말 %d개 · "
          "누가 더했는지 확인되지 않아 옮기지 않은 말 %d개 · 읽지 못한 자리 %d개"
          % (len(added), waiting, owned, len(failed), len(unverified), len(unread)),
          ("거둔 말", added), ("쌓지 못한 말", failed), ("확인되지 않은 말", unverified), ("읽지 못한 자리", ["%s — %s" % u for u in unread]),
          ("로드맵에 없는 에픽에 남은 말", heard.orphans(epics)), ("알림", notices))
    return 3 if unread or failed else 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")   # 인자에 든 UTF-8 이 아닌 글자도 낸다
    ap = argparse.ArgumentParser(prog="user_words.py", description="한 에픽에 관해 사용자가 이미 한 말")
    sub = ap.add_subparsers(dest="cmd", required=True)
    commands = {}
    for name, run in (("list", c_list), ("check", c_check), ("add", c_add), ("post", c_post), ("collect", c_collect)):
        p = commands[name] = sub.add_parser(name)
        p.add_argument("--roadmap", required=True)
        if run is not c_collect:
            p.add_argument("--epic", required=True)
        p.add_argument("--worktree")
        p.set_defaults(run=run, epic=None)
    commands["collect"].add_argument("--session")
    commands["check"].add_argument("--spec")
    for name in ("--session", "--kind", "--where", "--text-file", "--question", "--when", "--own", "--confirm"):
        commands["add"].add_argument(name)
    commands["add"].add_argument("--nth", type=int)
    for name in ("--overrides", "--answers"):
        commands["add"].add_argument(name, action="append", default=[])
    a = ap.parse_args(argv)
    try:
        return a.run(a)
    except L.Fail as exc:
        print("[spec-distill] %s" % exc)
        return exc.rc
    except Exception as exc:   # 파이썬 기본 rc 1 은 「남은 줄이 있다」 로 읽힌다
        print("[spec-distill] 내부 오류로 끝내지 못했다(%s: %s) — 이 줄을 그대로 알린다" % (type(exc).__name__, exc))
        return 3


if __name__ == "__main__":
    sys.exit(main())
