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
                                                       로드맵에 없어도 말이 남은 에픽이면 된다.
                                                       0 · 2 아무 데도 적지 않음 · 3 쓰지 못함(무엇이 남았는지 낸다)
  post --roadmap … --epic … [--worktree …]             그 에픽의 하신 말을 출처마다 모아 작업 트리의 하신 말 파일에 덧붙이고, 겹친 항목을
                                                       하나로 줄인다. 쌓인 기록은 지우지 않고, 커밋하지 않는다. 로드맵에 없지만 하신 말 파일이나
                                                       말이 남은 에픽이면 파일의 겹친 항목만 줄이고, 옮겨야 할 말을 낸다.
                                                       0 · 3 읽지 못한 출처나 항목이 있음(읽은 것은 올린다) 또는 파일을 고치지 못함(그대로 둔다)
  collect --roadmap … --session <세션> [--worktree …]    다른 에픽의 하신 말 파일에 `받을 에픽:` 으로 남은 말을 쌓인 기록에 더한다. 지휘 표지를
                                                       쥔 세션만 쓴다.
                                                       0 · 2 표지가 없음 · 3 읽지 못한 자리가 있거나(읽은 것은 거둔다) 쓰지 못함
  drop --roadmap … --epic … --session <세션> [--worktree …]   그 에픽의 하신 말 파일에 들어 기본 브랜치에 머지된 말을
                                                       쌓인 기록에서 뺀다. 설계가 끝난 에픽의 말은 머지된 답(`답함:`)이 있거나 승인 때의
                                                       표에 처리와 함께(알림은 승인 때의 하신 말 파일에) 있어야 뺀다.
                                                       0 뺌 · 1 아직인 말이 있음 · 2 틀린 인자 · 3 확인하거나 빼지 못한 말이 있음
  move --roadmap … --session <세션> --from <옛 에픽> [--to <열쇠>=<새 에픽>]… [--rest-to <새 에픽>] [--worktree …]
                                                       재분해 때 옛 에픽의 말을 새 에픽의 하신 말 파일에 적고, 쌓인 말은 새 에픽의 줄로
                                                       바꾸고, 옛 파일의 항목을 모두 옮겼으면 그 머리에 `moved_to:` 를 적는다. 옛 항목은
                                                       지우지 않고, 커밋하지 않는다. 새 에픽은 작업 트리의 로드맵에만 있어도 된다.
                                                       다른 에픽도 가진 말은 `--rest-to` 로 보내지 않고 이름을 낸다 — `--to` 로 정한다.
                                                       도중에 멈추면 같은 명령을 다시 불러 나머지를 한다. 쌓인 기록에 무엇이 남았는지
                                                       확인하지 못했으면 다시 부르라고 하지 않는다 — `conductor_ledger.py pending` 으로 본다.
                                                       0 · 2 틀린 인자(아무것도 쓰지 않는다) · 3 읽지 못한 자리가 있거나 끝내지 못한 말이 있음

종료 코드: 0 · 1 남음(`check` · `drop`) · 2 틀린 인자 · 3 읽거나 쓰지 못함. 꼴을 다루는 함수는 `user_words_model.py` 에 있다. 하신 말 파일은 파일에서도
git 에서도 바이트로 읽는다 — 줄 끝이 바뀌면 열쇠가 맞지 않는다. 표는 커밋하는 파일이라 이 컴퓨터의 절대 경로를 적지 않는다.
"""
from __future__ import annotations

import argparse
import os
import re
import shlex
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Callable, Dict, List, NamedTuple, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import branch_tip  # noqa: E402
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import leader_seat as LS  # noqa: E402
import nofollow_write  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_status  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
import team_status  # noqa: E402
import user_words_model as M  # noqa: E402
from dataclasses import replace  # noqa: E402
from roadmap_model import (APPROVAL_PREFIX, BLOCK_ID_RE, RECORD_HEADING, Unreadable, field_list, field_text, frontmatter,  # noqa: E402
                           parse_roadmap, regular_text, section_lines, unquote)
from seed_review_log import one_line  # noqa: E402
from state_path import inside_root, state_root  # noqa: E402

KEYS_FILE = "said-keys.txt"
PENDING = "쌓인 기록"
ON_BRANCH = PENDING + "(상태 브랜치)"
HERE = "작업 트리"
LOCAL, REMOTE = "refs/heads/", "refs/remotes/origin/"
# 새 형식의 이 단계들은 승인 관문을 지난 것이다 — 승인 줄 없이 건너뛴 설계도 든다. 「일부 머지」 뒤에는 수가 붙는다
PAST_DESIGN = ("계획", "구현 중", "구현 끝", "일부 머지")
FETCH_TIMEOUT = 60
LIVING, NEW = "있음", "새 에픽"   # 에픽의 상태 — `_known`
OLD_COPY_LEFT = ("원격에서 지워진 상태 브랜치의 옛 추적 기록에 %s 의 하신 말 %d개가 남아 있다 — 이 명령은 다루지 않았다. 추적 기록이 정리되면"
                 "(git fetch --prune 등) 그 사본은 없어진다. 보는 명령: conductor_ledger.py pending --roadmap %s --epic %s")
OLD_COPY_UNREAD = "원격에서 지워진 상태 브랜치의 옛 추적 기록을 다 읽지 못해, 거기에만 남은 %s 의 하신 말이 있는지 모른다 — %s"
UNSEEN = "쌓인 기록을 다시 읽지 못해 뺐는지 모른다"
NOT_REGULAR = "일반 파일이 아니다(링크 · 폴더 등)"


class Place(NamedTuple):
    top: Path               # 표와 하신 말 파일을 쓰는 작업 트리
    roadmap: str            # 레포 상대 경로
    epic: str               # 빈 글이면 모든 에픽이다(`collect`)
    layout: Optional[str] = None
    deleted: bool = False   # 원격이 상태 브랜치가 없다고 답했다 — 남은 옛 추적 ref 를 쌓인 기록으로 읽지 않는다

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
        return self._file(team_layout.SAID_FILE)

    def table(self) -> str:
        return self._file(team_layout.SAID_TABLE_FILE)

    def said_parts(self) -> tuple:
        """하신 말 파일 경로에서 에픽의 앞과 뒤 — 옛 형식은 `<폴더>/` 와 `.said.md`, 새 형식은 과제 폴더들의 자리와 `/said.md`."""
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
    left: Tuple[str, ...] = ()                    # 로드맵에 없는 에픽이면, 아직 옮기지 않은 하신 말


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
        self.owned: Dict[str, set] = {}          # 해시 → 커밋된 파일에 자기 말로 가진 에픽
        self.drafts: Dict[str, set] = {}         # 해시 → 이 작업 트리의 파일에 자기 말로 가진 에픽 — `move` 가 적고 아직 커밋하지 않은 것도 든다
        self._first: Dict[str, str] = {}         # 열쇠 → 그 열쇠로 처음 읽은 해시
        self.unread: List[Tuple[str, str]] = []
        self.closed: List[str] = []              # 통째로 읽지 못한 쌓인 기록의 자리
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
            name, epic = path[len(self.place.folder) + 1:], self.place.epic_of(path)
            where = "%s(%s)" % (name or "로드맵 폴더", label)
            if data is None:
                self.unread.append((where, why or "읽는 사이 파일이 없어졌다"))
                continue
            again, own = (name, data) in self._seen, self._seen.setdefault((name, data), set())
            if again:   # 작업 트리에서 먼저 읽은 파일이 브랜치에도 그대로 있다
                self._own(epic, own, label, committed)
                continue
            text, why = _text(data)
            parsed = M.parse_file(text) if text is not None else M.ParsedFile("", "", "", [], [why])
            self.unread += [(where, M.stamp(why, data)) for why in parsed.problems]
            for header, item in parsed.items:
                if merged and header == M.item_key(item):
                    self.merged.add(M.item_digest(item))
                if parsed.moved_to:
                    self.moved.add((epic, M.item_digest(item)))
                if item.to in ("", epic):
                    own.add(M.item_digest(item))
                self.add(item.to or epic, item, name, where, data)
            self._own(epic, own, label, committed)

    def _own(self, epic: str, digests: set, label: str, committed: bool) -> None:
        for book in [self.owned] * committed + [self.drafts] * (label == HERE):
            for digest in digests:
                book.setdefault(digest, set()).add(epic)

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

    def left(self, epic: str, epics: list) -> list:
        """로드맵에 없는 에픽의 말 가운데 아직 옮기지 않은 것 [(해시, 그 말을 가진 로드맵의 에픽들)]. 로드맵의 에픽이 가졌고, 이 에픽의
        파일이나 쌓인 기록에 없거나 `moved_to:` 가 있는 파일에 있으면 옮긴 것이다. `moved_to:` 만으로는 치지 않는다 — 머지로 늦게 들어온
        말도 그 파일에 있다."""
        out = []
        for digest, homes in self.homes.get(epic, {}).items():
            holders = [e for e in epics if digest in self.homes.get(e, {})]
            here = any(name in (PENDING, ON_BRANCH) or self.place.epic_of("%s/%s" % (self.place.folder, name)) == epic for name in homes)
            if not holders or here and (epic, digest) not in self.moved:
                out.append((digest, holders))
        return out

    def describe(self, epic: str, digest: str) -> str:
        item = self.items[digest]
        return _describe(M.item_key(item), item, " · ".join(self.homes[epic][digest].values()))[2:]

    def orphans(self, epics: list, trusted: set) -> List[str]:
        """로드맵에 없는 에픽에 남은 말 — 있는 에픽도 가진 말은 줄을 따로 내고 가진 에픽을 적는다. `trusted` 에 없는 말은 사용자에게
        보이고 확인받을 수 있게 글까지 낸다."""
        out = []
        for epic in sorted(set(self.homes) - set(epics)):
            alone, shared, where = 0, [], ({}, {})
            for digest, holders in self.left(epic, epics):
                homes = self.homes[epic][digest]
                where[bool(holders)].update(dict.fromkeys(homes.values()))
                if holders:
                    shared.append("%s(%s)" % (M.item_key(self.items[digest]), " · ".join(holders)))
                else:
                    alone += 1
            out += ["%s %d개 — %s" % (epic, alone, " · ".join(where[False]))] if alone else []
            out += ["%s 의 말이면서 다른 에픽도 가진 말 %d개: %s — %s" % (epic, len(shared), ", ".join(shared), " · ".join(where[True]))] if shared else []
            out += ["%s 의 확인되지 않은 말: %s" % (epic, self.describe(epic, d)) for d, _holders in self.left(epic, epics) if d not in trusted]
        return out


def _statements(place: Place, main: str, block: dict, unread: list, notices: list) -> list:
    """묶음이나 원자료 사본의 원문 줄. 작업 트리의 것을 읽고, 없으면 기본 브랜치의 것을 읽는다."""
    top, folder, epic, path = place.top, place.folder, place.epic, place.original(block)
    if not path and block.get("kind") in ("branch", "decision"):   # 로드맵이 `묶음: 없음` 이라 적은 에픽 — 읽지 못한 것이 아니다
        notices.append("%s 는 로드맵에 `묶음: 없음` 인 에픽이라 읽을 묶음이 없다 — 원본 결과물 §6 의 번호 붙은 원문은 이 표에 싣지 않는다" % epic)
        return []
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
        heard.closed.append(PENDING)
    if not place.team or place.deleted:
        return
    tip, why = CB.seen_tip(top, place.name)
    if tip is None:
        if why:
            heard.unread.append((ON_BRANCH, branch_tip.Reason(*(M.stamp(w, why.encode("utf-8"))   # 까닭에 갈라진 두 끝이 적혀 있다
                                                                for w in (why, branch_tip.cause(why))))))
            heard.closed.append(ON_BRANCH)
        return
    data, why = _read_tree(top, tip, "%s/%s" % (place.folder, CB.PENDING_FILE))
    heard.closed += [ON_BRANCH] if why else []
    if data is not None:
        try:
            rows, unconfirmed, _bad = LS.pending_rows(top, roadmap)
        except CB.BranchError as exc:
            why = branch_tip.Reason(M.stamp(str(exc), data), M.stamp(branch_tip.cause(exc.args[0]), data))
            heard.closed.append(ON_BRANCH)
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
    """한 에픽의 말이 있을 수 있는 자리를 모두 읽는다. `report` 는 `conductor_ledger._status` 의 결과 — 없으면 여기서 계산한다.
    로드맵에 없는 에픽은 묶음이 없어 하신 말만 읽는다."""
    top, roadmap, epic = place.top, place.roadmap, place.epic
    report = report or L._status(top, roadmap)
    epics = [b["id"] for b in report["blocks"]]
    known = epics if epic in epics else list(_known(place, report))
    default = _default_branch(top)
    heard, notices = _Heard(place), []
    rows = _statements(place, default[0], L._block(report, epic), heard.unread, notices) if epic in epics else []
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
    return Sources(rows, items, unverified, reference, _shown(heard.unread), heard.orphans(epics, trusted), notices, keys_read,
                   tuple(heard.describe(epic, d) for d, _holders in heard.left(epic, known) if d in trusted) if epic not in known else ())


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


def _ids(text: str) -> list:
    """로드맵 글의 에픽 번호들 — 읽지 못한 로드맵이면 비어 있다."""
    _meta, blocks, _records, _risks, errors = parse_roadmap(text)
    return [] if errors else [b["id"] for b in blocks]


def _here_read(place: Place) -> tuple:
    """(작업 트리의 로드맵에 있는 에픽들, 읽지 못했으면 알릴 줄 하나의 목록)."""
    data, why = _read_disk(place.top, place.roadmap)
    text, why = _text(data) if data is not None else (None, why or "파일이 없다")
    ids = _ids(text or "")
    return ids, [] if ids else ["이 작업 트리의 로드맵에서 에픽을 읽지 못해 기본 브랜치의 로드맵을 봤다 — %s: %s" % (place.roadmap, why or "꼴이 틀렸다")]


def _here(place: Place, report: dict) -> list:
    """작업 트리의 로드맵에 있는 에픽 — 읽지 못하면 기본 브랜치의 것. 그 사실은 `_start` 와 `_need_living` 이 알린다."""
    return _here_read(place)[0] or [b["id"] for b in report["blocks"]]


def _known(place: Place, report: dict) -> Dict[str, str]:
    """{에픽: `LIVING` | `NEW`} — 에픽이 어느 상태인지는 여기서만 정한다. 여기에 없는 에픽은 로드맵에 없는 것이다.
    작업 트리의 로드맵에만 있는 에픽은 둘 중 하나다 — 이 브랜치가 더한 새 에픽이거나, 기본 브랜치에서 이미 없어졌는데 이 작업 트리가 아직
    받지 않은 것이다. 갈라진 자리의 로드맵에 있었으면 뒤의 것이다. 그 로드맵을 읽지 못하면 정하지 않고 Fail(3)."""
    known = {b["id"]: LIVING for b in report["blocks"]}
    extra = [e for e in _here(place, report) if e not in known]
    if not extra:
        return known
    rc, out, err = _git(place.top, "merge-base", "HEAD", _default_branch(place.top)[0])
    commit = out.decode("ascii", "replace").strip()
    data, why = (None, err or "공통 조상이 없다") if rc else _read_tree(place.top, commit, place.roadmap)
    text, why = _source_text(data, why, "파일이 없다")
    before = _ids(text or "")
    if not before:
        raise L.Fail(3, "작업 트리의 로드맵에만 있는 에픽(%s)이 새 에픽인지 없어진 에픽인지 확인하지 못했다 — 기본 브랜치와 갈라진 자리의 로드맵을 "
                        "읽지 못했다: %s. 기본 브랜치를 이 작업 트리의 브랜치에 합친 뒤 다시 부른다" % (" · ".join(extra), why or "에픽을 찾지 못했다"))
    return {**known, **{e: NEW for e in extra if e not in before}}


def _state(place: Place, report: dict, epic: str) -> str:
    """`LIVING` | `NEW` | 빈 글(로드맵에 없음). 어느 로드맵에도 없으면 갈라진 자리를 읽을 것 없이 정해진다."""
    if any(b["id"] == epic for b in report["blocks"]):
        return LIVING
    return _known(place, report).get(epic, "") if epic in _here(place, report) else ""


def _need_living(place: Place, report: dict, epic: str, new: str = "그 PR 이 머지된 뒤에 부른다") -> None:
    """기본 브랜치의 로드맵에 있는 에픽이 아니면 Fail(2). `new` 는 새 에픽일 때 할 일이다. `NEW` 도 새 에픽이라고 단정하지 않는다 —
    재분해를 스쿼시로 머지하면, 그 뒤에 없어진 에픽도 옛 작업 트리에서는 같은 모양이다."""
    state = _state(place, report, epic)
    if state != LIVING:
        raise L.Fail(2, "\n".join(["에픽 %s 가 %s — 재분해로 없어진 에픽이면 남은 말을 `move` 로 옮기고, 아직 머지되지 않은 새 에픽이면 %s" % (
            epic, "이 작업 트리의 로드맵에만 있다" if state else "기본 브랜치의 로드맵에 없다", new)] + _here_read(place)[1]))


def _start(a, gone: bool = False) -> tuple:
    """(자리, 상태 계산, 알림) — 원격을 받아 온 뒤에 읽는다. `collect` · `move` 는 `--epic` 을 받지 않는다. `gone` 이면 기본 브랜치의
    로드맵에 없는 에픽도 받는다 — 말이 남았는지는 읽은 뒤 `_words_left` 가 본다."""
    top = _top(a.worktree)
    notices = _fetch(top)
    report = L._status(top, a.roadmap)
    place = Place(top, report.get("roadmap") or a.roadmap, a.epic or "", report.get("layout"))
    if a.epic is not None and not (gone and BLOCK_ID_RE.fullmatch(a.epic)):
        _need_living(place, report, a.epic)
    if a.epic not in [b["id"] for b in report["blocks"]]:   # 작업 트리의 로드맵도 보는 길이다
        notices += _here_read(place)[1]
    return place, report, notices


def _words_left(place: Place, report: dict, src: Sources) -> bool:
    """로드맵에 없지만 하신 말 파일이나 말이 남은 에픽인가. 둘 다 없으면 틀린 에픽이라 Fail(2)."""
    if _state(place, report, place.epic):
        return False
    if not (src.trusted_items or src.unverified or os.path.lexists(str(place.top / place.said()))):
        _need_living(place, report, place.epic, "그 PR 의 작업 트리에서 부른다")
    return True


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
          ("읽지 못한 출처", _unread_lines(unread)), ("기본 브랜치의 로드맵에 없는 에픽에 남은 말", src.orphans), ("알림", notices))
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


def _said_digests(place: Place, commit: str = "") -> tuple:
    """(하신 말 파일에서 읽은 항목의 `item_digest`, 다 읽지 못한 까닭 | 빈 값) — `commit` 을 주면 그 커밋, 없으면 작업 트리의 파일이다.
    다른 에픽에 보낼 항목은 설계 리뷰가 이 설계의 요구로 읽지 않아 뺀다."""
    data, why = _read_tree(place.top, commit, place.said()) if commit else _read_disk(place.top, place.said())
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
    reader = team_status.Reader(git, None, team, None)
    when, why = reader.approved(tree, block)
    return when, [path], [why] if why and not reader.git.absent(tree, path) else []


def _approval_reader(root, roadmap: str, epic: str, report: dict) -> Callable:
    """커밋 하나에서 그 에픽의 승인을 읽는 함수 `(git, tree)` — 값은 `_approval` 과 같다. 만들 수 없으면 Fail(3)."""
    block = L._block(report, epic)
    if report.get("layout") == team_layout.LAYOUT_TEAM:
        look, args = _team_approval, (L._ls(CB.team_of, root, roadmap),)
    else:
        specs_dir = (report.get("settings") or {}).get("specs_dir")
        if not specs_dir:
            raise L.Fail(3, "설계문서 폴더의 설정을 읽지 못했다")
        look, args = _approval, (block.get("bundle"), specs_dir)
    parsed = next(b for b in L._roadmap_blocks(root, roadmap) if b["id"] == epic)
    return lambda git, tree: look(git, tree, parsed, *args)


def _design_tips(root, block: dict) -> list:
    """설계의 승인이 있을 수 있는 끝 [(이름, 커밋 | None)] — 에픽 브랜치의 로컬 · 원격 끝과 기본 브랜치."""
    return [tip for name in _branches(block) for tip in _tips(root, name)] + [("기본 브랜치", roadmap_status.DEFAULT_REF)]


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
    try:
        look = _approval_reader(root, roadmap, epic, report)
    except L.Fail as exc:
        return "모름", str(exc)
    git, unread = roadmap_status.Git(str(root)), [basis] if block["stage"] == L.UNCOUNTED_STAGE else []
    for label, tree in _design_tips(root, block):
        if not tree:
            continue
        when, docs, why = look(git, tree)
        if when:
            return "끝남", "%s 승인 — %s(%s)" % (when, " · ".join(docs), label)
        unread += ["%s: %s" % (label, w) for w in why]
    unread += git.failures
    return ("모름", " · ".join(unread)) if unread else ("진행", basis)


def _approval_count(git, tree: str, docs: list, team: bool) -> int:
    """그 커밋에 있는 정해진 꼴의 승인 줄 수. 승인을 말하는 다른 줄(반영했다는 `결정` 줄 등)은 세지 않는다."""
    texts = [git.blob(tree, doc) or "" for doc in docs]
    lines = [team_files.decision_lines(text) if team else section_lines(text, RECORD_HEADING) for text in texts]
    return sum(line.startswith(APPROVAL_PREFIX) for some in lines for line in some or [])


def _approvals(top, look: Callable, tip: str, design: Optional[str]) -> tuple:
    """`tip` 의 이력에서 → (승인 커밋들 [(커밋, 다시 승인이면 그 부모들 · 첫 승인이면 빈 목록)], 쓸 수 없는 첫 승인 커밋 | None).
    첫 승인은 단계 계산과 같은 규칙(`look`)으로 찾고, 부모에 설계문서가 있어야 쓴다 — 없으면 승인 앞뒤의 커밋을 하나로 합쳤거나, 문서를
    옮겼거나, 이력이 잘린 것일 수 있다. 다시 승인은 정해진 꼴의 줄이 늘어난 커밋이다 — 같은 날 다시 승인하면 줄의 글자가 앞 줄과 같을 수 있어
    수로 견준다. `design` 은 새 형식의 설계문서 자리다. 승인을 적은 커밋을 찾지 못하면 Fail(3)."""
    git = roadmap_status.Git(str(top))
    if design:
        git = git.without_links()
    when, docs, _why = look(git, tip)
    if not when:
        return [], None
    rc, out, err = _git(top, "log", "--topo-order", "--reverse", "--format=%H %P", tip, "--", *docs)
    if rc:
        raise L.Fail(3, "설계문서의 이력을 읽지 못했다 — %s" % (err or "rc %d" % rc))
    found, merged, most = [], None, None   # most: 지금까지 본 승인 줄 수의 최댓값. None 이면 첫 승인 앞이다
    for commit, *parents in map(str.split, out.decode("ascii", "replace").splitlines()):
        when, docs, why = look(git, commit)
        if not when:
            if why and most is None:
                raise L.Fail(3, "%s 의 승인 기록을 읽지 못했다 — %s" % (commit[:8], " · ".join(why)))
            continue
        count = _approval_count(git, commit, docs, bool(design))
        if most is not None:
            if count > most:
                found.append((commit, parents))
        elif any(all(git.exists(parent, doc) for doc in ([design] if design else docs)) for parent in parents):
            found.append((commit, []))
        else:
            merged = commit
        most = max(count, most or 0)
    if most is None:
        raise L.Fail(3, "승인이 처음 적힌 커밋을 찾지 못했다")
    return found, merged


def _approval_commits(place: Place, report: dict) -> list:
    """끝마다의 승인 커밋들(늦은 것부터, 꼴은 `_approvals`). 합쳐서 머지한 레포에서는 브랜치와 기본 브랜치의 커밋이 다르므로 끝마다 찾고,
    쓸 수 있는 승인 커밋이 없는 끝은 치지 않는다."""
    top, look = place.top, _approval_reader(place.top, place.roadmap, place.epic, report)
    design = L._ls(CB.team_of, top, place.roadmap).design(place.epic) if place.team else None
    found = [_approvals(top, look, tip, design) for _label, tip in _design_tips(top, L._block(report, place.epic)) if tip]
    out = [one[::-1] for one, _merged in found if one]
    if not out:
        merged = " · ".join(dict.fromkeys(commit[:8] for _one, commit in found if commit))
        raise L.Fail(3, "승인이 처음 나타난 커밋 %s 의 부모에서 설계문서를 찾지 못해, 어느 말까지 승인받았는지 가릴 수 없다" % merged if merged else
                     "승인을 적은 커밋을 찾지 못했다")
    return out


def _approved_with(place: Place, approvals: list, digest: str, item: M.Item) -> tuple:
    """한 끝의 승인들이 이 말을 다뤘나 → (다뤘다, 가리지 못한 다시 승인 커밋들). 다시 승인한 커밋에는 그 뒤의 말이 함께 합쳐졌을 수
    있어, 그 부모에도 있던 말만 다뤘다고 본다. 둘 다 비면 어느 승인 때에도 없었다."""
    unclear = []
    for commit, parents in approvals:
        if _had(place, commit, digest, item):
            if not parents or any(_had(place, parent, digest, item) for parent in parents):
                return True, []
            unclear.append(commit[:8])
    return False, unclear


def _had(place: Place, commit: str, digest: str, item: M.Item) -> bool:
    """그 커밋이 이 말을 다뤘나 — 표에 처리와 함께 있었나. 하신 말이 아닌 알림은 표에 줄이 없어 하신 말 파일에 있었는지를 본다."""
    if item.kind == "알림":
        had, why = _said_digests(place, commit)
        if why and digest not in had:
            raise L.Fail(3, "승인 때의 하신 말 파일을 읽지 못했다 — %s: %s" % (commit[:8], why))
        return digest in had
    data, why = _read_tree(place.top, commit, place.table())
    text, why = _text(data) if data is not None else (None, why)
    table = M.parse_table(text) if text is not None else M.ParsedTable([], [], [why] if why else [])
    if table.problems:
        raise L.Fail(3, "승인 때의 표를 읽지 못했다 — %s: %s" % (commit[:8], " · ".join(table.problems)))
    return M.settled(table, M.item_key(item), item)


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
    쓰지 않는다. 읽기부터 쓰기까지 다른 명령의 쓰기를 막는다. 고칠 수 없으면 파일을 그대로 두고 Fail(3)."""
    path, empty = place.top / place.said(), M.render_file(place.epic, place.roadmap, [])
    why = inside_root(path, place.top)   # 링크를 따라가 폴더를 만들거나 잠그지 않는다
    if why:
        raise L.Fail(3, "하신 말 파일을 읽지 못했다 — %s: %s" % (path, why))
    try:
        if not path.parent.exists():
            if edit(empty) == empty:   # 빈 과제 폴더를 남기면 `team_check` 가 틀린 과제로 센다
                return empty, empty
            path.parent.mkdir(parents=True, exist_ok=True)
        with cs.locked(path.parent, "하신 말 파일"):
            return _edit_locked(place, edit, empty)
    except (OSError, cs.MachineError) as exc:
        raise L.Fail(3, "하신 말 파일을 고치지 않았다 — %s: %s" % (path, exc))


def _edit_locked(place: Place, edit, empty: str) -> tuple:
    """`_edit_said` 가 잠근 안에서 하는 일."""
    path, rel = place.top / place.said(), place.said()
    data, why = _read_disk(place.top, rel)
    text, why = _text(data) if data is not None else (None, why)
    if why:
        raise L.Fail(3, "하신 말 파일을 읽지 못했다 — %s: %s" % (path, why))
    if text is None:
        text = empty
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
                raise L.Fail(3, _reason(exc, "상태 브랜치에 쓰지 못했다 — "))
            notes.append(_reason(exc))
    reach = "원격에도 있다" if pushed or _on_branch(place, row, REMOTE) else CB.NOT_PUSHED + " — 이 컴퓨터에만 있다"
    return added, ["남은 자리: %s — %s" % (ON_BRANCH, CB.branch_of(place.name)), reach] + notes


def _reason(exc: Exception, head: str = "") -> branch_tip.Reason:
    """실패의 글 앞에 `head` 를 붙인다 — `branch_tip.cause` 로 다시 부르라는 말을 뗄 수 있다."""
    why = L._why(L.Fail(exc.rc, exc.args[0]) if isinstance(exc, CB.BranchError) else exc)
    return branch_tip.Reason(head + str(exc), head + why)


def _seat(place: Place, a, session: str) -> Optional[CB.Adopted]:
    """`LS.pending_seat` 의 결과 — 로컬에 상태 브랜치가 없으면 원격에서 받아 본다. 무엇이든 쓰기 전에, 한 명령에 한 번 부른다.
    상태 브랜치에 쌓지 않는 로드맵이면 None. 표지가 이 세션 것이 아니면 Fail(5). 알림은 `a.seat_notes` 에 둔다 — 끝낸 명령은
    한 번 내고, 뒤 걸음이 실패하면 `main` 이 거절 글 앞에 낸다."""
    if not place.team:
        return None
    L._ls(CB._need_marker, place.top, place.roadmap, session)
    seat = L._ls(LS.pending_seat, place.top, place.roadmap, session)
    a.seat_notes = list(seat.notes) if seat is not None else []
    return seat


def _seat_to_drop(place: Place, a, session: str, what: str) -> tuple:
    """쌓인 기록에서 빼는 명령의 `_seat` → (뒤 걸음이 쓸 자리, 결과, 알릴 줄들). 원격에 있는 것을 아는데 받지 못했으면 Fail(3) —
    한 자리에서만 빼면 다른 자리에 같은 말이 남는다."""
    seat = _seat(place, a, session)
    if seat is None:
        return place, None, []
    if seat.state == "받지 못함":
        a.seat_notes = []   # 거절 글이 싣는다
        raise L.Fail(3, "%s — %s%s" % (what, " · ".join(seat.notes), LS.PENDING_UNTOUCHED))
    return place._replace(deleted=seat.state == "없음"), seat, a.seat_notes + ([LS.PENDING_MACHINE_ONLY] if seat.state == "모름" else [])


def _old_copy(place: Place, *read: _Heard) -> List[str]:
    """`place.deleted` 일 때 옛 추적 기록에 남은 그 에픽의 말을 알리는 줄들 — `read` 에서 읽은 말은 다른 자리에 있으므로 세지 않는다."""
    tip = CB.tracked_tip(place.top, place.name) if place.deleted else None
    if tip is None:
        return []
    data, why = _read_tree(place.top, tip, "%s/%s" % (place.folder, CB.PENDING_FILE))
    rows, bad = LS._parse_pending((data or b"").decode("utf-8", "replace"))
    old = _Heard(place)
    old.pending(ON_BRANCH, rows, [])
    count = len([d for d in old.homes.get(place.epic, {}) if not any(d in heard.items for heard in read)])
    broken = [w for w in [why, "꼴이 틀린 줄 %d개" % bad if bad else None] + [w for _where, w in old.unread] if w]
    return ([OLD_COPY_LEFT % (place.epic, count, shlex.quote(place.roadmap), place.epic)] if count else []) + (
        [OLD_COPY_UNREAD % (place.epic, " · ".join(one_line(w) for w in broken))] if broken else [])


def _to_ledger(place: Place, session: str, item: M.Item, seat: Optional[CB.Adopted]) -> tuple:
    """쌓인 기록에 더한다 → (더했나, 있는 곳의 줄). 이미 있는 말은 더하지 않는다. `seat` 는 `_seat` 의 결과이고, 그 알림은 부르는 쪽이 낸다."""
    row, added = {"에픽": place.epic, "절": M.SECTION, "글": M.to_cell(item)}, []
    here = ["이 컴퓨터에만 있다 — git 에 올라가지 않는다"]

    def put(data):
        if row not in data[PENDING]:
            data[PENDING].append(row)
            added.append(row)
    if place.team:
        if seat is None:
            here.append(CB.availability(place.top, place.roadmap) or "작업 트리에서 새 형식의 로드맵을 읽지 못해 상태 브랜치에 쌓지 않았다")
        else:
            if seat.state != "받음":
                here.append(LS.PENDING_NO_BRANCH if seat.state == "없음" else LS.PENDING_ON_MACHINE)
            # 상태 브랜치가 생기기 전에 이 컴퓨터에 쌓은 말은 다시 더하지 않는다
            elif row not in L.load(place.top, place.roadmap)[PENDING] or _on_branch(place, row, LOCAL, REMOTE):
                return _to_branch(place, row, session)
    L.update(place.top, place.roadmap, session, put)
    return bool(added), ["남은 자리: %s — %s" % (PENDING, L.mpath(place.top, place.roadmap))] + here


def _keep(place: Place, report: dict, a, item: M.Item) -> tuple:
    """표지를 쥔 세션이면 쌓인 기록에, 아니면 자기 에픽의 파일에 → (더했나, 있는 곳의 줄)."""
    try:
        session = L.session_or_fail(a.session)
        added, reach = _to_ledger(place, session, item, _seat(place, a, session))
        return added, reach + a.seat_notes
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
            _need_living(place, report, a.own)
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
    place, report, notices = _start(a, gone=True)
    src = read_sources(place, report)
    _words_left(place, report, src)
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
    place, report, notices = _start(a, gone=True)
    src = read_sources(place, report)
    gone = _words_left(place, report, src)   # 로드맵에 없는 에픽의 파일에는 더하지 않는다
    items, unread, stopped = [] if gone else list(src.trusted_items.values()), src.unread, None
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
        head = ("기본 브랜치의 로드맵에 없는 에픽이라 하신 말 파일만 정리했다" if gone else "올린 말 %d개 · 이미 있던 말 %d개" % (added, len(items) - added)
                ) + " · 겹쳐서 걷은 항목 %d개" % (len(old.items) + added - len(now.items))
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
          ("올리지 못한 확인된 말", kept), ("남은 말 — 재분해로 없어진 에픽이면 `move` 로 옮기고, 아직 머지되지 않은 새 에픽이면 그 PR 의 작업 트리에서 `post` 를 부른다", src.left),
          ("확인되지 않은 말", [_describe(*u)[2:] if gone else "%s — %s" % (u[0], u[2]) for u in src.unverified]),
          ("읽지 못한 출처", ["%s — %s" % u for u in unread]), ("하신 말 파일에 남은 문제", left),
          ("표에 있으나 읽은 출처 어디에도 없어 올리지 못한 줄 — `check --spec` 이 계속 남은 것으로 낸다", lost),
          ("표를 다 읽지 못해 위와 같은 줄이 더 있는지 모른다", table.problems), ("알림", notices + src.notices))
    if stopped:
        raise stopped
    print("%s — %s · %s" % ("썼다" if new != text else "파일을 고치지 않았다", _at(place.top, place.said()), _to_commit(place)))
    return 3 if unread or left or table.problems else 0


def _need_holder(place: Place, session: str, what: str) -> None:
    try:
        L.need_holder(place.top, place.roadmap, session)
    except L.Fail as exc:
        raise L.Fail(2 if exc.rc == 5 else exc.rc, "%s — 지휘 표지를 쥔 세션만 쌓인 기록에 쓴다(%s)" % (what, exc))


def c_collect(a) -> int:
    session = L.session_or_fail(a.session)
    place, report, notices = _start(a)
    _need_holder(place, session, "거두지 않았다")
    seat = None
    if place.team and CB.local_tip(place.top, place.name) is None and CB.tracked_tip(place.top, place.name):
        seat = _seat(place, a, session)   # 받아 둔 기록만 있다 — 원격에서 지워졌으면 쌓인 기록으로 읽지 않는다
        place = place._replace(deleted=seat is not None and seat.state == "없음")
    unseen = seat is not None and seat.state != "받음"   # 받아 둔 기록이 원격의 지금과 같은지 모른다
    heard = _Heard(place)
    trusted, _read = _hear(place, _default_branch(place.top), report, heard, notices)
    epics, here = [b["id"] for b in report["blocks"]], _here(place, report)
    sent = []
    for epic in epics:
        for digest, homes in heard.homes.get(epic, {}).items():
            senders = {place.epic_of("%s/%s" % (place.folder, name)) for name in homes} - {"", epic}
            if senders:
                sent.append((heard.items[digest], digest, epic, homes, senders))
    added, failed, unverified, waiting, owned, gone = [], [], [], 0, [], []
    for item, digest, epic, homes, senders in sorted(sent, key=lambda s: (s[0].when, s[0].nth)):
        name = "%s → %s" % (M.item_key(item), epic)
        # 보낸 에픽이 자기 말로도 가진 것은 받을 에픽이 받았다는 뜻이 아니고, 받을 에픽의 커밋하지 않은 파일은 아직 사라질 수 있다
        owners = (heard.owned.get(digest, set()) | heard.drafts.get(digest, set()) - {epic}) - senders
        if PENDING in homes or ON_BRANCH in homes and not unseen:
            waiting += 1
        elif owners:
            owned.append("%s — %s" % (name, " · ".join(sorted(owners))))
        elif epic not in here:   # 이 작업 트리의 재분해가 없앨 에픽이다 — 쌓으면 `move` 로 옮긴 말이 되살아난다
            gone.append("%s — %s" % (name, " · ".join(homes.values())))
        elif digest not in trusted:
            unverified.append("%s — %s" % (name, " · ".join(homes.values())))
        elif ON_BRANCH in homes:
            failed.append("%s — 상태 브랜치를 전에 받아 둔 기록에만 있다. 원격에 지금도 쌓여 있는지 확인하지 못했다" % name)
        else:
            try:
                seat = seat or _seat(place, a, session)   # 거둘 말이 있을 때만, 한 번 본다
                new, reach = _to_ledger(place._replace(epic=epic), session, item, seat)
            except Exception as exc:   # 앞서 거둔 것이 무엇인지 내야 한다
                failed.append("%s — %s" % (name, exc))
                continue
            if new:
                added.append("%s — %s" % (name, " · ".join(reach)))
            else:   # 갈라진 상태 브랜치는 읽지 못한 자리지만, 그 끝에 이 줄이 있는지는 본다
                waiting += 1
    unread = _shown(heard.unread)
    _show("[spec-distill] 거둔 말 %d개 · 이미 쌓여 있던 말 %d개 · 어느 에픽이 이미 자기 말로 가져 거두지 않은 말 %d개 · "
          "이 작업 트리의 로드맵에 없는 에픽에 보내 거두지 않은 말 %d개 · 쌓지 못한 말 %d개 · "
          "누가 더했는지 확인되지 않아 옮기지 않은 말 %d개 · 읽지 못한 자리 %d개"
          % (len(added), waiting, len(owned), len(gone), len(failed), len(unverified), len(unread)),
          ("거둔 말", added), ("이미 가진 에픽이 있어 거두지 않은 말", owned),
          ("이 작업 트리의 로드맵에 없는 에픽에 보낸 말", gone), ("쌓지 못한 말", failed),
          ("확인되지 않은 말", unverified), ("읽지 못한 자리", ["%s — %s" % u for u in unread]),
          ("기본 브랜치의 로드맵에 없는 에픽에 남은 말", heard.orphans(epics, trusted)), ("알림", notices + a.seat_notes))
    return 3 if unread or failed else 0


def _pended(place: Place) -> _Heard:
    """지금 쌓인 기록에 있는 말만."""
    heard = _Heard(place)
    _pending(place, heard, [])
    return heard


def _need_open(heard: _Heard, what: str) -> None:
    if heard.closed:
        raise L.Fail(3, "%s — 쌓인 기록을 읽지 못했다%s" % (what, "".join("\n- %s — %s" % u for u in _shown(heard.unread))))


def _blind(now: _Heard) -> List[str]:
    """쌓인 기록을 다시 읽지 못한 까닭 — 다시 돌리라는 말은 뺀다. 먼저 무엇이 남았는지 봐야 한다."""
    return ["쌓인 기록을 다시 읽지 못했다: %s — %s" % u for u in _shown([(p, branch_tip.cause(why)) for p, why in now.unread])]


def _unpend(place: Place, session: str, digests: set) -> tuple:
    """그 에픽의 이 말들을 이 컴퓨터와 상태 브랜치의 쌓인 기록에서 뺀다 → ({남은 해시: 남은 자리}, 알릴 것, 무엇이 남았는지 아는가).
    뺐는지는 다시 읽어 본다. 읽지 못하면 말마다 뺐는지 모르고, 알릴 것에서 다시 부르라는 말을 뗀다 — 먼저 무엇이 남았는지 봐야 한다.
    `place` 는 부르는 쪽이 무엇이든 쓰기 전에 `_seat_to_drop` 에서 받은 자리다."""
    top, roadmap, rows, pushed, notes = place.top, place.roadmap, [], False, []

    def hit(row):
        if (row["에픽"], row["절"]) != (place.epic, M.SECTION):
            return False
        try:
            header, item = M.from_cell(row["글"])
        except M.WordsError:
            return False
        return header == M.item_key(item) and M.item_digest(item) in digests

    def change(data):
        data[PENDING] = [row for row in data[PENDING] if not hit(row)]
    before = CB.local_tip(top, place.name) if place.team else None
    try:
        if any(map(hit, L.load(top, roadmap)[PENDING])):
            L.update(top, roadmap, session, change)
        if place.team and not place.deleted and CB.seen_tip(top, place.name)[0]:
            rows = [row for row in LS.pending_rows(top, roadmap)[0] if hit(row)]
            res = LS.pending_drop(top, roadmap, session, rows, "하신 말 뺌")
            pushed, notes = res.pushed, list(res.notes)
    except Exception as exc:   # 커밋을 만든 뒤에도 실패할 수 있다 — 남은 것은 아래에서 다시 읽는다
        notes.append(_reason(exc))
    if (rows and not pushed and CB.local_tip(top, place.name) != before   # 로컬 끝이 그대로면 뺀 커밋이 없다
            and any(_on_branch(place, row, REMOTE) and not _on_branch(place, row, LOCAL) for row in rows)):
        notes.append("상태 브랜치에서 뺀 커밋은 %s — 원격에는 뺀 말이 남아 있다" % CB.NOT_PUSHED)
    now = _pended(place)
    left = now.homes.get(place.epic, {})
    if now.closed:
        return dict.fromkeys(digests, UNSEEN), [branch_tip.cause(n) for n in notes] + _blind(now), False
    return {d: " · ".join(left[d].values()) for d in digests if d in left}, notes, True


def _droppable(place: Place, report: dict, words: dict, answered: set) -> tuple:
    """머지된 말 가운데 빼도 되는 것 → (해시들, 아직인 까닭들, 확인하지 못한 까닭들). 설계가 끝난 에픽은 새 말을 읽지 않으므로,
    사용자의 답이 있거나 승인받은 설계가 이미 다룬 말만 뺀다."""
    if not words:
        return set(), [], []
    state, basis = design_state(place.top, place.roadmap, place.epic, report)
    if state == "모름":
        return set(), [], ["%s — 설계가 끝났는지 읽지 못했다: %s" % (M.item_key(i), basis) for i in words.values()]
    ready = {d for d, i in words.items() if state == "진행" or i.answers or M.item_key(i) in answered}
    tips, waiting, unsure = None, [], []
    for digest, item in words.items():
        if digest in ready:
            continue
        try:
            tips = tips or _approval_commits(place, report)
            seen = [_approved_with(place, one, digest, item) for one in tips]
            absent = (False, []) in seen
            if not absent and any(had for had, _unclear in seen):   # 가리지 못한 끝은 다른 끝에서 확인한 것을 막지 않는다
                ready.add(digest)
                continue
            notice = item.kind == "알림"
            if absent:
                why = "승인 때의 " + ("하신 말 파일에 없었고" if notice else "표에 처리와 함께 있지 않았고")
            else:
                why = "다시 승인한 커밋 %s 에서 %s에도 함께 들어와 승인 앞에 있던 말인지 가릴 수 없고" % (
                    " · ".join(dict.fromkeys(c for _had_it, unclear in seen for c in unclear)), "하신 말 파일" if notice else "표")
            waiting.append("%s — 설계가 끝났고(%s), %s, 머지된 답이 없다" % (M.item_key(item), basis, why))
        except L.Fail as exc:
            unsure.append("%s — 머지된 답이 없고, 승인받은 설계가 다룬 말인지 확인하지 못했다: %s" % (M.item_key(item), exc))
    return ready, waiting, unsure


def c_drop(a) -> int:
    session = L.session_or_fail(a.session)
    place, report, unfetched = _start(a)
    top, epic, (main, name) = place.top, place.epic, _default_branch(place.top)
    _need_holder(place, session, "빼지 않았다")
    if unfetched:
        raise L.Fail(3, "빼지 않았다 — 기본 브랜치의 지금 판을 확인하지 못했다: " + unfetched[0])
    place, _got, told = _seat_to_drop(place, a, session, "빼지 않았다")
    heard, base, files = _pended(place), _Heard(place), _tree_files(top, main, place)
    _need_open(heard, "빼지 않았다")
    folder = [why for path, data, why in files if data is None and not place.epic_of(path)]
    if folder:
        raise L.Fail(3, "빼지 않았다 — 기본 브랜치의 하신 말 파일을 읽지 못했다: " + " · ".join(folder))
    base.files("기본 브랜치 " + name, files, merged=True)
    told += _old_copy(place, heard, base)
    own = place.said()[len(place.folder) + 1:]
    merged = {d for d, names in base.homes.get(epic, {}).items() if own in names and d in base.merged}
    broken = [u for u in base.unread if u[0].startswith(own + "(")]
    unread = heard.unread + broken
    try:
        known = known_keys(top, place.roadmap) | base.merged
    except L.Fail as exc:
        known, unread = None, unread + [("열쇠 목록", str(exc))]
    words = {d: heard.items[d] for d in sorted(heard.homes.get(epic, {}), key=lambda d: (heard.items[d].when, heard.items[d].nth))}
    # 답은 열쇠로 가리키므로, 다른 말과 열쇠가 겹치면 어느 말의 답인지 모른다
    count = Counter(M.item_key(i) for i in {**base.items, **heard.items}.values())
    answered = {k for d in merged if base.items[d].kind != "알림" for k in base.items[d].answers if count[k] == 1}
    ready, waiting, unsure = _droppable(place, report, {d: i for d, i in words.items() if d in merged}, answered)
    for digest, item in words.items():
        if digest in merged:
            continue
        if broken:
            unsure.append("%s — 기본 브랜치의 %s 을 다 읽지 못했고, 읽은 데에는 이 말이 없다" % (M.item_key(item), own))
        else:
            waiting.append("%s — 기본 브랜치의 %s 에 아직 없다%s" % (
                M.item_key(item), own, "" if known is None or digest in known else " · 누가 더했는지 확인되지 않았다"))
    left, notes, sure = _unpend(place, session, ready) if ready else ({}, [], True)
    unsure += ["%s — %s%s" % (M.item_key(words[d]), "빼지 못했다: " if sure else "", where) for d, where in left.items()]
    gone = [M.item_key(words[d]) for d in words if d in ready and d not in left]
    _show("[spec-distill] %s — 뺀 말 %d개 · 아직 빼지 않은 말 %d개 · 확인하거나 빼지 못한 말 %d개 · 읽지 못한 출처 %d개"
          % (epic, len(gone), len(waiting), len(unsure), len(unread)),
          ("뺀 말", gone), ("아직 빼지 않은 말", waiting), ("확인하거나 빼지 못한 말", unsure),
          ("읽지 못한 출처", ["%s — %s" % u for u in _shown(unread)]), ("알림", told + notes))
    return 3 if unsure or unread else 1 if waiting else 0


def _targets(a) -> Dict[str, str]:
    """`--to` 들 → {열쇠: 받을 에픽}. 꼴이 틀리면 Fail(2)."""
    out: Dict[str, str] = {}
    if not BLOCK_ID_RE.fullmatch(a.source):
        raise L.Fail(2, "옮기지 않았다 — `--from` 은 에픽 번호다: %r" % a.source)
    for value in a.to:
        key, _eq, epic = value.partition("=")
        if not key or not epic:
            raise L.Fail(2, "옮기지 않았다 — `--to` 는 `<열쇠>=<에픽>` 이다: %r" % value)
        if out.setdefault(key, epic) != epic:
            raise L.Fail(2, "옮기지 않았다 — 열쇠 %s 를 두 에픽으로 보낸다: %s · %s" % (key, out[key], epic))
    if not out and a.rest is None:
        raise L.Fail(2, "옮기지 않았다 — `--to` 나 `--rest-to` 가 있어야 한다")
    return out


def _receivers(place: Place, report: dict) -> list:
    """말을 받을 수 있는 에픽 — 재분해한 로드맵은 머지되기 전까지 작업 트리에만 있어 그것을 본다. 기본 브랜치에서 이미 없어진 에픽은 뺀다."""
    known = _known(place, report)
    return [e for e in _here(place, report) if e in known]


def _plan_move(a, wanted: dict, others: list, heard: _Heard, trusted: set) -> tuple:
    """({해시: 받을 에픽} 말한 때 차례, {`--rest-to` 로 보내지 않은 해시: 그 말을 가진 다른 에픽들}). 받을 에픽이나 열쇠가 틀리면 Fail(2).
    다른 에픽도 가진 말은 앞서 옮긴 것인지 여러 에픽에 남긴 것인지 파일로 가릴 수 없어, `--to` 로 정한 것만 보낸다."""
    mine, plan = heard.homes.get(a.source, {}), {}
    wrong = ["%s 는 %s" % (e, "옛 에픽이다" if e == a.source else "이 작업 트리의 로드맵에 없거나 기본 브랜치에서 없어진 에픽이다")
             for e in dict.fromkeys(list(wanted.values()) + ([] if a.rest is None else [a.rest])) if e not in others]
    for key, epic in wanted.items():   # 앞서 멈춘 `move` 를 잇는 것이면 말이 이미 받을 에픽에만 있을 수 있다
        found = [d for d in {**mine, **heard.homes.get(epic, {})} if M.item_key(heard.items[d]) == key]
        if len(found) != 1:
            wrong.append("%s — %s" % (key, "열쇠가 같은 말이 여럿이다" if found else "%s 의 말에서 찾지 못했다" % a.source))
        elif found[0] not in trusted:
            wrong.append("누가 더했는지 확인되지 않은 말이다. 사용자가 자기 말이라고 하면 `add --confirm` 뒤에 옮긴다: "
                         + heard.describe(a.source if found[0] in mine else epic, found[0]))
        else:
            plan[found[0]] = epic
    if wrong:
        wrong += ["읽지 못한 출처: %s — %s" % u for u in _shown(heard.unread)]
        raise L.Fail(2, "옮기지 않았다\n" + "\n".join("- " + CB.visible(w) for w in wrong))
    shared = {d: [e for e in others if e != a.rest and d in heard.homes.get(e, {})] for d in mine if d in trusted and d not in plan}
    if a.rest is not None:
        plan.update({d: a.rest for d, holders in shared.items() if not holders})
    return (dict(sorted(plan.items(), key=lambda p: (heard.items[p[0]].when, heard.items[p[0]].nth))),
            {d: holders for d, holders in shared.items() if holders})


def _landed(plan: dict, failed: dict) -> dict:
    """{옮겨 간 해시: 에픽} — 이 명령이 보내는 에픽에 끝까지 옮긴 말만. 다른 에픽도 가진 말이라는 것은 옮겼다는 뜻이 아니다."""
    return {d: epic for d, epic in plan.items() if d not in failed}


def _mark_moved(place: Place, others: list, where: dict) -> tuple:
    """옛 파일의 말을 모두 옮겼으면 그 머리에 받은 에픽을 적는다 → (한 일, 쓰지 못한 까닭 | 빈 글). `where` 는 `_landed` 의 값이다."""
    own, broken = _said_digests(place)
    left = "`moved_to:` 를 새로 적지 않았다 — "
    if not os.path.lexists(str(place.top / place.said())):
        return left + "옛 파일 %s 이 이 작업 트리에 없다" % place.said(), ""
    if broken or not own or not own <= set(where):
        return left + "%s 에 %s" % (place.said(), "읽지 못한 데가 있다: " + broken if broken else
                                   "이 명령으로 옮기지 않은 말이 있다" if own else "%s 의 말이 없다" % place.epic), ""
    try:
        old, new = _edit_said(place, lambda text: M.mark_moved(text, [e for e in others if e in {where[d] for d in own}]))
    except Exception as exc:
        return left + "위의 문제 때문이다", str(exc)
    return "옛 파일의 말을 모두 옮겼고, 그 머리에 `moved_to:` %s — %s" % (
        "가 이미 있다" if new == old else "를 적었다", _at(place.top, place.said())), ""


def c_move(a) -> int:
    session, wanted = L.session_or_fail(a.session), _targets(a)
    place, report, notices = _start(a)
    _need_holder(place, session, "옮기지 않았다")
    place, seat, seen = _seat_to_drop(place, a, session, "옮기지 않았다")
    notices += seen
    place, epics = place._replace(epic=a.source), _receivers(place, report)
    others, heard = [e for e in epics if e != a.source], _Heard(place)
    trusted, _read = _hear(place, _default_branch(place.top), report, heard, notices)
    old = _old_copy(place, heard)
    a.seat_notes = a.seat_notes + old   # 옮길 말을 찾지 못해 거절할 때도 말한다
    notices += old
    _need_open(heard, "옮기지 않았다")
    mine, items = heard.homes.get(a.source, {}), heard.items
    if a.source not in epics + [b["id"] for b in report["blocks"]] and not mine and not wanted:
        raise L.Fail(2, "옮기지 않았다 — %s 는 로드맵에 없고, 남은 말도 없다" % a.source)

    def dest(epic):
        return place._replace(epic=epic)

    rows = {d for d in mine if {PENDING, ON_BRANCH} & set(mine[d])}
    plan, shared = _plan_move(a, wanted, others, heard, trusted)

    did, failed, problems = {d: [] for d in plan}, {}, []
    for epic in dict.fromkeys(plan.values()):
        sent, had = [d for d in plan if plan[d] == epic], _said_digests(dest(epic))[0]
        try:
            _old, new = _edit_said(dest(epic), lambda text: M.post_items(text, epic, [items[d] for d in sent]))
        except Exception as exc:
            failed.update((d, _reason(exc)) for d in sent)
            continue
        problems += ["%s — %s" % (dest(epic).said(), p) for p in _said_problems(dest(epic), new)]
        for d in sent:
            did[d].append("받을 파일에 %s" % ("이미 있었다" if d in had else "적었다"))
    for d in plan:
        if d in rows and d not in failed:
            try:
                _new, reach = _to_ledger(dest(plan[d]), session, items[d], seat)
            except Exception as exc:
                failed[d] = _reason(exc, "새 줄을 쌓지 못했다: ")
            else:
                did[d].append(branch_tip.Reason(*("새 줄이 쌓여 있다(%s)" % " · ".join(r) for r in (reach, map(branch_tip.cause, reach)))))
    now, ready = _pended(place), {d for d in plan if d in rows and d not in failed}
    for d in list(ready):
        if now.closed or d not in now.homes.get(plan[d], {}):
            ready.discard(d)
            did[d].pop()
            failed[d] = "새 줄이 쌓인 것을 다시 읽어 확인하지 못했다"
    left, notes, sure = _unpend(place, session, ready) if ready else ({}, [], True)
    failed.update((d, ("옛 줄을 빼지 못했다: " if sure else "옛 줄: ") + where_left) for d, where_left in left.items())
    if now.closed or not sure:   # 무엇이 남았는지 모른다 — 다시 부르라고 하지 않는다
        failed, again = {d: branch_tip.cause(why) for d, why in failed.items()}, ""
        did = {d: [branch_tip.cause(note) for note in done] for d, done in did.items()}
        notes += _blind(now) if now.closed else []
    else:
        again = " — 까닭을 없앤 뒤 같은 명령을 다시 부른다"
    for d in ready - set(left):
        did[d].append("옛 줄을 뺐다")

    moved = _landed(plan, failed)
    told, why = _mark_moved(place, others, moved)
    problems += [why] if why else []

    def line(d, why=""):
        return "%s → %s — %s" % (M.item_key(items[d]), plan[d], " · ".join(did[d] + ([why] if why else [])))
    stay = ["%s — %s%s" % (M.item_key(items[d]), " · ".join(mine[d].values()), "" if d not in shared else
                           " · 이 말을 가진 다른 에픽: %s — 옮길 곳은 `--to %s=<에픽>` 으로 정한다" % (" · ".join(shared[d]), M.item_key(items[d])))
            for d in mine if d in trusted and d not in plan]
    unverified = [heard.describe(a.source, d) for d in mine if d not in trusted]
    _show("[spec-distill] %s — 옮긴 말 %d개 · 끝내지 못한 말 %d개 · 받을 에픽을 정하지 않은 말 %d개 · 누가 더했는지 확인되지 않아 옮기지 않은 말 %d개 · "
          "읽지 못한 자리 %d개" % (a.source, len(moved), len(failed), len(stay), len(unverified), len(heard.unread)),
          ("옮긴 말", [line(d) for d in moved]),
          ("끝내지 못한 말" + again, [line(d, why) for d, why in failed.items()]),
          ("받을 에픽을 정하지 않은 말", stay), ("확인되지 않은 말", unverified),
          ("받을 에픽의 파일", ["%s · %s" % (_at(place.top, dest(e).said()), _to_commit(dest(e))) for e in dict.fromkeys(plan.values())]),
          ("파일에 남은 문제", problems), ("읽지 못한 자리", ["%s — %s" % u for u in _shown(heard.unread)]), ("알림", notices + notes))
    print(told)
    return 3 if failed or problems or heard.unread else 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")   # 인자에 든 UTF-8 이 아닌 글자도 낸다
    ap = argparse.ArgumentParser(prog="user_words.py", description="한 에픽에 관해 사용자가 이미 한 말")
    sub = ap.add_subparsers(dest="cmd", required=True)
    commands = {}
    for name, run in (("list", c_list), ("check", c_check), ("add", c_add), ("post", c_post), ("collect", c_collect),
                      ("drop", c_drop), ("move", c_move)):
        p = commands[name] = sub.add_parser(name)
        p.add_argument("--roadmap", required=True)
        if run not in (c_collect, c_move):
            p.add_argument("--epic", required=True)
        p.add_argument("--worktree")
        p.set_defaults(run=run, epic=None, seat_notes=[])
    for name in ("collect", "drop", "move"):
        commands[name].add_argument("--session")
    commands["move"].add_argument("--from", dest="source", required=True)
    commands["move"].add_argument("--to", action="append", default=[])
    commands["move"].add_argument("--rest-to", dest="rest")
    commands["check"].add_argument("--spec")
    for name in ("--session", "--kind", "--where", "--text-file", "--question", "--when", "--own", "--confirm"):
        commands["add"].add_argument(name)
    commands["add"].add_argument("--nth", type=int)
    for name in ("--overrides", "--answers"):
        commands["add"].add_argument(name, action="append", default=[])
    a = ap.parse_args(argv)
    try:
        try:
            return a.run(a)
        except Exception:
            L._tell(a.seat_notes)   # 이미 받아 온 브랜치 · 확인하지 못한 원격은 실패로 끝나도 말한다
            raise
    except L.Fail as exc:
        print("[spec-distill] %s" % exc)
        return exc.rc
    except Exception as exc:   # 파이썬 기본 rc 1 은 「남은 줄이 있다」 로 읽힌다
        print("[spec-distill] 내부 오류로 끝내지 못했다(%s: %s) — 이 줄을 그대로 알린다" % (type(exc).__name__, exc))
        return 3


if __name__ == "__main__":
    sys.exit(main())
