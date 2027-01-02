#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roadmap_model.py — 번호 문법 · 로드맵 해석 · 블록별 배정 번호 · brief 번호 집합.

`check_bundle_coverage.py` 와 `roadmap_status.py` 가 함께 쓴다. 이 모듈은 둘 중 어느 것도 import 하지
않는다(순환 없음). 읽기만 한다 — 파일을 쓰지 않고 git · 네트워크를 부르지 않는다.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # bare .parent — 풀지 않는다: 링크로 배포된 자리(플러그인 scripts/)의 형제를 읽는다
import section6  # noqa: E402
import brief_body  # noqa: E402
import team_layout  # noqa: E402

ANCHOR_LINE_RE = brief_body.ANCHOR_LINE_RE
section4_items = brief_body.section4_items

# 번호 한 개 — 확정 C/D · 열린 질문 OQ · 레포 근거 RC · 위험 K · steelman ST · 발화 S, 또는 «key».
TOKEN_RE = re.compile(r"(?:C|D|OQ|RC|K|ST|S)\d+|«[^«»,·\s]+»")
# 번호 여럿의 구분 — 쉼표 또는 ` · `. 범위 표기(`K1~K7`)는 토큰 문법에 맞지 않아 깨짐으로 친다.
SEP_RE = re.compile(r"\s*,\s*|\s+·\s+")
SEP_CELL_RE = re.compile(r":?-{3,}:?")
PREFIX_ORDER = ("C", "D", "OQ", "RC", "K", "ST", "S")


IMPL_PREFIX = "## 구현 대조 — "


class FormatError(ValueError):
    """검사할 수 없는 입력 — 종료 코드 3."""


def parse_ids(cell: str) -> list:
    """번호 칸 하나를 토큰 목록으로. 문법에 맞지 않는 토큰이 하나라도 있으면 FormatError."""
    cell = cell.strip()
    if not cell:
        raise FormatError("빈 번호 칸")
    out = []
    for piece in SEP_RE.split(cell):
        if not TOKEN_RE.fullmatch(piece):
            raise FormatError("번호 문법에 맞지 않는 토큰: %r" % piece)
        out.append(piece)
    return out


def id_sort_key(token: str):
    if token.startswith("«"):
        return (len(PREFIX_ORDER), 0, token)
    for i, p in enumerate(PREFIX_ORDER):
        rest = token[len(p):]
        if token.startswith(p) and rest.isdigit():
            return (i, int(rest), token)
    return (len(PREFIX_ORDER) + 1, 0, token)


def frontmatter(text: str) -> dict:
    """맨 앞 `---` 블록의 최상위 `키: 값` 줄. 들여쓴 줄 · 목록 줄은 건너뛴다. 없거나 안 닫혔으면 {}."""
    lines = text.split("\n")
    if not lines or lines[0].rstrip("\r") != "---":
        return {}
    out = {}
    for line in lines[1:]:
        line = line.rstrip("\r")
        if line == "---":
            return out
        if not line or line[0] in " \t-#" or ":" not in line:
            continue
        key, value = line.split(":", 1)
        out.setdefault(key.strip(), value.strip())
    return {}


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def is_team(meta: dict) -> bool:
    """머리말 `layout` 의 따옴표 벗긴 값이 team 인가. 모르는 값의 판정은 상태 계산(`team_layout.layout_of`) 몫이다."""
    return unquote(meta.get(team_layout.LAYOUT_KEY, "")) == team_layout.LAYOUT_TEAM


def _roadmap_shape(path: str, roadmaps_dir: str):
    """로드맵 자리(`<roadmaps_dir><폴더>/<파일>.md`)가 아니면 사유, 맞으면 None."""
    if not path.startswith(roadmaps_dir):
        return "로드맵 폴더 밖이다(%s 아래가 아니다)" % roadmaps_dir
    parts = path[len(roadmaps_dir):].split("/")
    if len(parts) != 2 or not parts[0]:
        return "로드맵 폴더(%s) 바로 아래 폴더 한 단계 안이 아니다" % roadmaps_dir
    if parts[0] in team_layout.ROLES:
        return "역할 이름(%s)은 로드맵 폴더 이름으로 쓰지 않는다" % parts[0]
    if not parts[1].endswith(".md") or parts[1] == ".md":
        return "마크다운 파일(.md)이 아니다"
    return None


def roadmap_verdict(path: str, text, roadmaps_dir: str) -> tuple:
    """("roadmap" · "not_roadmap" · "unreadable", 사유). 로드맵 = roadmaps_dir 바로 아래 폴더 한 단계 안의 .md ∧ 머리말
    `type: roadmap`. 머리말이 없거나 다른 type 이면 not_roadmap, 글이나 머리말을 못 읽으면 unreadable."""
    why = _roadmap_shape(path, roadmaps_dir)
    if why:
        return "not_roadmap", why
    if text is None:
        return "unreadable", "파일을 읽지 못했다"
    first = text.split("\n", 1)[0].rstrip("\r")
    if text.startswith("\ufeff"):
        return "unreadable", "머리말 앞에 BOM 이 있다"
    if first != "---":
        if first.startswith("---"):
            return "unreadable", "머리말 여는 줄이 `---` 하나가 아니다"
        return "not_roadmap", "머리말이 없다"
    if not any(line.rstrip("\r") == "---" for line in text.split("\n")[1:]):
        return "unreadable", "머리말이 닫히지 않았다"
    kind = unquote(frontmatter(text).get("type", ""))
    if kind != "roadmap":
        return "not_roadmap", "표지가 type: roadmap 이 아니다(type: %s)" % (kind or "없음")
    return "roadmap", ""


class Unreadable(ValueError):
    """로드맵 후보의 글을 읽을 수 없다 — 메시지가 사유다. read 가 던지면 그 후보는 검사 불가다."""


class ReadFailed(Unreadable):
    """읽기 자체가 실패했다(git 실패 등) — 글의 사실이 아니라 다시 읽으면 달라질 수 있다."""


def regular_text(regular: bool, data: bytes) -> str:
    """로드맵 후보 글의 읽기 규칙 하나 — 일반 파일 · LFS 포인터 아님 · UTF-8 이면 글, 아니면 Unreadable(사유)."""
    if not regular:
        raise Unreadable("일반 파일이 아니다(링크 · 서브모듈 등)")
    if data.split(b"\n", 1)[0].startswith(b"version https://git-lfs"):
        raise Unreadable("LFS 포인터다")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise Unreadable("UTF-8 글이 아니다")


def tree_entries(out: bytes, roadmaps_dir: str) -> dict:
    """`git ls-tree -r -z` 출력 → 로드맵 자리의 {경로: (mode, 종류, blob)}. 다른 경로는 버린다."""
    entries = {}
    for entry in (e for e in out.split(b"\0") if e):
        meta, _tab, path = entry.decode("utf-8", "replace").partition("\t")
        if not _roadmap_shape(path, roadmaps_dir):
            entries[path] = tuple(meta.split())
    return entries


def role_folder_entries(out: bytes, roadmaps_dir: str) -> dict:
    """`git ls-tree -r -z` 출력 → 역할 이름 폴더 안 `.md` 의 {경로: (mode, 종류, blob)} — tree_entries 가 버리는 것 가운데."""
    entries = {}
    for entry in (e for e in out.split(b"\0") if e):
        meta, _tab, path = entry.decode("utf-8", "replace").partition("\t")
        if _role_folder_md(path, roadmaps_dir):
            entries[path] = tuple(meta.split())
    return entries


def _role_folder_md(path: str, roadmaps_dir: str):
    """역할 이름 폴더 바로 아래의 `.md` 이면 그 역할 이름, 아니면 None."""
    if not path.startswith(roadmaps_dir):
        return None
    parts = path[len(roadmaps_dir):].split("/")
    if len(parts) != 2 or parts[0] not in team_layout.ROLES:
        return None
    return parts[0] if parts[1].endswith(".md") and parts[1] != ".md" else None


def role_folder_notes(paths, read, roadmaps_dir: str) -> list:
    """역할 이름 폴더 안 `.md` 가운데 머리말 `type` 이 roadmap 인 것마다 알림 한 줄(경로 순). 읽지 못하면 건너뛴다."""
    out = []
    for path in sorted(paths):
        role = _role_folder_md(path, roadmaps_dir)
        if role is None:
            continue
        try:
            text = read(path)
        except Unreadable:
            continue
        if text is not None and unquote(frontmatter(text).get("type", "")) == "roadmap":
            out.append("역할 이름 폴더(%s)의 로드맵은 목록에 싣지 않는다 — 폴더 이름을 바꾼다: %s" % (role, path))
    return out


# cat 이 바이트 대신 낼 수 있는 값 — git 이 그 개체가 없다고 답했다(`<blob> missing`)는 뜻이다. 지금 이 값을 내는 cat 은 없다 —
# `control_plane.cat_batch` 는 없는 개체와 짧은 읽기를 가르지 않고, 둘 다 None 으로 온다.
MISSING = object()


def blob_reader(entries: dict, cat, failed: set):
    """read(경로) — tree_entries 의 항목을 cat(blob) → (rc, 바이트 | MISSING | None) 으로 읽는다. 일반 파일(100644 · 100755)만
    읽고, rc 가 0 이 아니거나 MISSING 이거나 None(rc 0 인데 한 번에 읽기 출력에 없음)이면 경로를 failed 에 넣고 ReadFailed."""
    def read(path):
        mode, kind, sha = entries[path]
        regular = kind == "blob" and mode in ("100644", "100755")
        if not regular:
            return regular_text(False, b"")
        rc, data = cat(sha)
        if rc != 0:
            failed.add(path)
            raise ReadFailed("파일을 읽지 못했다(git cat-file rc %d)" % rc)
        if data is MISSING:
            failed.add(path)
            raise ReadFailed("파일을 읽지 못했다(git 에 이 개체가 없다)")
        if data is None:
            failed.add(path)
            raise ReadFailed("파일을 읽지 못했다(git cat-file --batch 출력에 이 blob 의 내용이 없다 — 개체가 없거나 짧게 읽음)")
        return regular_text(True, data)
    return read


def judge_roadmap(path: str, read, roadmaps_dir: str) -> tuple:
    """roadmap_verdict 와 같은 답 — 글은 로드맵 자리일 때만 read(경로) 로 읽고, Unreadable 이면 ("unreadable", 사유)."""
    why = _roadmap_shape(path, roadmaps_dir)
    if why:
        return "not_roadmap", why
    try:
        text = read(path)
    except Unreadable as exc:
        return "unreadable", str(exc)
    return roadmap_verdict(path, text, roadmaps_dir)


def find_roadmaps(paths, read, roadmaps_dir: str) -> tuple:
    """(로드맵 경로들, [(검사 불가 경로, 사유)]) — 둘 다 정렬. read(경로) → 글 | None, 못 읽으면 Unreadable."""
    found, unchecked = [], []
    for path in sorted(paths):
        verdict, why = judge_roadmap(path, read, roadmaps_dir)
        if verdict == "roadmap":
            found.append(path)
        elif verdict == "unreadable":
            unchecked.append((path, why))
    return found, unchecked


def _heading_indexes(lines):
    """펜스 밖의 `## ` 줄 번호들. `### ` 는 `## ` 로 시작하지 않으므로 들지 않는다."""
    in_fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("## "):
            yield i


def section_body(text: str, heading: str):
    """`heading` 과 같거나 `heading + " "` 로 시작하는 `## ` 줄 다음부터 다음 `## ` 줄 앞까지.

    없으면 None, 둘 이상이면 FormatError. §6 은 이 함수로 읽지 않는다 — `section6.body` 한 곳이다.
    """
    if heading.startswith("## 6."):
        raise ValueError("§6 은 section6.body 로만 읽는다")
    lines = text.splitlines(keepends=True)
    heads = list(_heading_indexes(lines))
    hits = [i for i in heads
            if lines[i].rstrip("\r\n") == heading or lines[i].startswith(heading + " ")]
    if not hits:
        return None
    if len(hits) > 1:
        raise FormatError("%s 절이 %d개다" % (heading, len(hits)))
    start = hits[0]
    later = [j for j in heads if j > start]
    end = later[0] if later else len(lines)
    return "".join(lines[start + 1:end])


def bundle_ids(text: str) -> list:
    raw = frontmatter(text).get("ids")
    if raw is None:
        raise FormatError("묶음 frontmatter 에 ids 가 없다")
    if not (raw.startswith("[") and raw.endswith("]")):
        raise FormatError("ids 는 한 줄 목록([…])이어야 한다")
    if not raw[1:-1].strip():
        raise FormatError("ids 가 비었다")
    return parse_ids(raw[1:-1])

EXTRA_FIELDS = ("크기", "병렬", "순서 이유", "근거", "흐름", "산출물")
FIELDS = ("의도", "범위", "의존", "브랜치", "묶음", "경로 예약", "spec", "발화", "항목", "완료") + EXTRA_FIELDS
ONE_LINE = ("묶음", "spec", "완료", "발화", "항목")   # 하위 항목을 두지 않는 칸
SUB_ITEM = "  - "
HISTORY_HEADING = "## 재분해 이력"
HISTORY_HEAD_RE = re.compile(r"### (\d{4}-\d{2}-\d{2}) · (\S.*)")
OLD_HISTORY_RE = re.compile(r"- (\d{4}-\d{2}-\d{2}) · (\S.*)")
REQUIRED = {
    "bundle": ("의도", "범위", "의존", "브랜치", "묶음", "경로 예약"),
    "branch": ("의도", "범위", "의존", "브랜치", "묶음", "경로 예약", "spec", "발화", "항목"),
    "decision": ("의도", "범위", "의존", "완료", "묶음", "경로 예약", "발화", "항목"),
}
FORBIDDEN = {"bundle": ("spec", "발화", "항목", "완료"), "branch": ("완료",),
             "decision": ("브랜치", "spec")}
RISK_PREFIXES = ("- 위험 — 숨은 가정", "- 위험 — 실패 양식", "- 위험 — 리뷰 참고")
# brief §5 위험 줄 머리 — `- 위험 K<n> — <종류>`(박힌 꼴) 또는 `- 위험 — <종류>`(옛 꼴). `.match` 로 줄 머리만.
RISK_LINE_RE = re.compile(r"- 위험(?: (K\d+))? — (?=숨은 가정|실패 양식|리뷰 참고)")
BLOCK_HEAD_RE = re.compile(r"### ([A-Z][0-9]+[a-z]?) — (\S.*)")
BLOCK_ID_RE = re.compile(r"[A-Z][0-9]+[a-z]?")
BUNDLE_NAME_RE = re.compile(r"[A-Za-z0-9_-]+\.md")
RISK_ROW_RE = re.compile(r"- (K\d+) — (\S.*)")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
ID_ITEM_RE = re.compile(r"\s+- id: ([CD]\d+)\s*")
RC_RE = re.compile(r"\bRC\d+\b")
ST_RE = re.compile(r"\bST\d+\b")
KEY_RE = re.compile(r"«[^«»]+»")
LIST_SEP_RE = re.compile(r"\s*,\s*|\s+·\s+")


def split_list(value: str) -> list:
    value = value.strip()
    if value == "없음":
        return []
    return [p.strip().strip("`") for p in LIST_SEP_RE.split(value) if p.strip()]


def field_list(value) -> list:
    """칸 값을 목록으로 — 하위 항목이면 항목마다(백틱 뗌), 한 줄이면 쉼표 · ` · ` 로 나눈다. 「없음」은 빈 목록."""
    if isinstance(value, list):
        items = [v.strip().strip("`") for v in value]
        return [] if items == ["없음"] else [v for v in items if v]
    return split_list(value)


def field_text(value) -> str:
    """칸 값을 한 줄 글로 — 하위 항목은 ` · ` 로 잇는다."""
    return " · ".join(value) if isinstance(value, list) else value


def quotes(text: str) -> list:
    """「…」 인용들. 안에 「…」 가 겹쳐 있으면 바깥 인용 하나로 센다. 닫히지 않은 「 는 세지 않는다."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch == "「":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "」" and depth:
            depth -= 1
            if depth == 0:
                out.append(text[start:i + 1])
    return out


def is_quote(text: str) -> bool:
    return quotes(text) == [text]


def strip_quotes(text: str) -> str:
    for q in quotes(text):
        head, _sep, tail = text.partition(q)   # 첫 하나만 바꾼다 — 쓰기 호출 이름(replace)을 피한다
        text = head + " " + tail
    return text


def _field_line(text: str):
    """`<칸>: <값>` → (칸, 값 글). `<칸>:` → (칸, []) — 하위 항목을 받는다. 모르는 칸이면 (None, None)."""
    if text.endswith(":") and text[:-1] in FIELDS:
        return text[:-1], []
    key, sep, value = text.partition(": ")
    if not sep or key not in FIELDS:
        return None, None
    return key, value.strip()


def parse_history(text: str):
    """`## 재분해 이력` → (항목들, 오류들). 항목 {"date","reason","changes","quotes","form"}.

    새 꼴: `### <날짜> · <사유>` 아래 `- 바뀜: …`(또는 `- 바뀜:` + 하위 항목)과 `- 원문:` + 하위 항목(줄마다 「…」 하나).
    사용자 말이 없는 항목(설계 판정 등)은 하위 항목 대신 `- 원문: 없음 — <사유>` 한 줄이다("no_words" 에 담긴다).
    옛 꼴 `- <날짜> · …` 한 줄도 읽는다(인용은 줄 안의 「…」 전부). 새 항목 밖의 다른 줄은 전처럼 읽지 않는다.
    """
    try:
        body = section_body(text, HISTORY_HEADING)
    except FormatError as exc:
        return [], [str(exc)]
    entries, errors, cur, key = [], [], None, None
    for line in (body or "").splitlines():
        if not line.strip():
            continue
        old = OLD_HISTORY_RE.fullmatch(line.rstrip())
        if line.startswith("### "):
            m = HISTORY_HEAD_RE.fullmatch(line.rstrip())
            cur, key = None, None
            if not m:
                errors.append("재분해 이력 머리가 `### <YYYY-MM-DD> · <사유>` 가 아니다: %r" % line)
                continue
            cur = {"date": m.group(1), "reason": m.group(2), "changes": [], "quotes": [], "no_words": "", "form": "new"}
            entries.append(cur)
        elif old:
            entries.append({"date": old.group(1), "reason": old.group(2), "changes": [],
                            "quotes": quotes(line), "no_words": "", "form": "old"})
            cur, key = None, None
        elif cur is None:
            continue
        elif line.startswith("- 바뀜:") or line.startswith("- 원문:"):
            key, _sep, value = line[2:].partition(":")
            value = value.strip()
            if key == "원문" and value.startswith("없음 — ") and value[len("없음 — "):].strip():
                cur["no_words"] = value[len("없음 — "):].strip()
            elif key == "원문" and value:
                errors.append("%s 재분해 이력: 원문은 하위 항목으로 줄마다 하나씩 적는다: %r" % (cur["date"], line))
            elif value:
                cur["changes"].append(value)
        elif line.startswith(SUB_ITEM) and key in ("바뀜", "원문"):
            item = line[len(SUB_ITEM):].strip()
            if key == "원문" and not is_quote(item):
                errors.append("%s 재분해 이력: 원문 줄은 「…」 하나다: %r" % (cur["date"], line))
            elif key == "원문":
                cur["quotes"].append(item)
            elif item:
                cur["changes"].append(item)
        else:
            errors.append("%s 재분해 이력에서 읽지 못한 줄: %r" % (cur["date"], line))
    for e in entries:
        if e["form"] == "new" and not e["quotes"] and not e["no_words"]:
            errors.append("%s 재분해 이력(%s)에 원문이 없다" % (e["date"], e["reason"]))
        if e["form"] == "new" and e["quotes"] and e["no_words"]:
            errors.append("%s 재분해 이력(%s)이 `원문: 없음` 과 원문 줄을 함께 적었다" % (e["date"], e["reason"]))
    return entries, errors


SOURCE_BRIEF_MISSING = "frontmatter source_brief 가 없다"


def parse_roadmap(text: str):
    """(meta, blocks, records, risk_rows, errors). blocks 는 등장 순서의 dict 목록."""
    errors = []
    meta = frontmatter(text)
    if meta.get("type") != "roadmap":
        errors.append("frontmatter type 이 roadmap 이 아니다")
    if not meta.get("source_brief"):
        errors.append(SOURCE_BRIEF_MISSING)
    try:
        body = section_body(text, "## 에픽")
        rec_body = section_body(text, "## 결정 기록") or ""
        risk_body = section_body(text, "## 위험 번호표") or ""
    except FormatError as exc:
        return meta, [], [], [], errors + [str(exc)]
    if body is None:
        return meta, [], [], [], errors + ["`## 에픽` 절이 없다"]

    blocks, cur, last = [], None, None
    for line in body.splitlines():
        if line.startswith("### "):
            last = None
            m = BLOCK_HEAD_RE.fullmatch(line.rstrip())
            if not m:
                errors.append("블록 머리가 `### <번호> — <이름>` 이 아니다: %r" % line)
                cur = None
                continue
            cur = {"id": m.group(1), "title": m.group(2), "fields": {}}
            blocks.append(cur)
        elif cur is not None and line.startswith(SUB_ITEM):
            item = line[len(SUB_ITEM):].strip()
            if last is None or not isinstance(cur["fields"].get(last), list):
                errors.append("%s: 하위 항목이 값 없는 칸(`- <칸>:`) 아래에 있지 않다: %r" % (cur["id"], line))
            elif not item:
                errors.append("%s: %s 칸의 하위 항목이 비었다" % (cur["id"], last))
            else:
                cur["fields"][last].append(item)
        elif cur is not None and line.startswith("- "):
            key, value = _field_line(line[2:])
            last = None
            if key is None:
                errors.append("%s: 모르는 머리말 줄 %r" % (cur["id"], line))
            elif key in cur["fields"]:
                errors.append("%s: 머리말 %s 가 두 번 있다" % (cur["id"], key))
            else:
                cur["fields"][key] = value
                last = key
    for b in blocks:
        for key, value in b["fields"].items():
            if isinstance(value, list) and not value:
                errors.append("%s: %s 칸에 값도 하위 항목도 없다" % (b["id"], key))
            elif isinstance(value, list) and key in ONE_LINE:
                errors.append("%s: %s 칸은 한 줄 값이다 — 하위 항목을 두지 않는다" % (b["id"], key))

    ids = [b["id"] for b in blocks]
    for bid in sorted({i for i in ids if ids.count(i) > 1}):
        errors.append("블록 번호 %s 가 두 번 있다" % bid)
    known = set(ids)
    team = is_team(meta)
    for b in blocks:
        errors.extend(_validate_block(b, known, team))
    errors.extend(_cycles(blocks))

    records = []
    for line in rec_body.splitlines():
        if not line.startswith("- "):
            continue
        parts = line[2:].split(" · ", 3)
        if (len(parts) != 4 or parts[0] not in known or parts[1] not in ("결정", "머지")
                or not DATE_RE.fullmatch(parts[2])
                or not (parts[3].startswith("「") and parts[3].rstrip().endswith("」"))):
            errors.append("결정 기록 줄이 `- <블록> · <결정|머지> · <날짜> · 「원문」` 이 아니다: %r"
                          % line)
            continue
        records.append({"block": parts[0], "kind": parts[1], "date": parts[2],
                        "quote": parts[3].rstrip()})
    kinds = {b["id"]: b.get("kind") for b in blocks}
    for r in records:
        if (r["kind"] == "결정") != (kinds.get(r["block"]) == "decision"):
            errors.append("결정 기록: %s 는 %s 블록이라 「%s」 기록을 받지 않는다"
                          % (r["block"], kinds.get(r["block"]), r["kind"]))

    risk_rows = []
    for line in risk_body.splitlines():
        if line.startswith("- K"):
            m = RISK_ROW_RE.fullmatch(line.rstrip())
            if not m:
                errors.append("위험 번호표 줄이 `- K<n> — <원문>` 이 아니다: %r" % line)
            else:
                risk_rows.append((m.group(1), m.group(2)))
    errors.extend(parse_history(text)[1])
    return meta, blocks, records, risk_rows, errors


def _validate_block(b: dict, known: set, team: bool = False) -> list:
    f, bid, errs = b["fields"], b["id"], []

    def one(key):
        value = f.get(key)
        return value if isinstance(value, str) else None

    kind = "decision" if "완료" in f else ("branch" if one("묶음") == "없음" else "bundle")
    b["kind"] = kind
    for key in REQUIRED[kind]:
        if key not in f:
            errs.append("%s: 머리말 %s 가 없다" % (bid, key))
    for key in FORBIDDEN[kind]:
        if key in f:
            errs.append("%s: %s 블록에는 머리말 %s 를 두지 않는다" % (bid, kind, key))
    if kind == "decision":
        if one("완료") != "결정 기록":
            errs.append("%s: 완료 값은 「결정 기록」이어야 한다" % bid)
        if one("묶음") != "없음":
            errs.append("%s: 확인 · 결정 블록의 묶음은 「없음」이어야 한다" % bid)
    if team and kind == "branch":
        errs.append("%s: team 형식에서는 브랜치 블록을 쓰지 않는다" % bid)
    elif team and kind == "bundle" and one("묶음") is not None and one("묶음") != team_layout.sources_rel(bid):
        errs.append("%s: team 형식의 묶음 값은 %s 다" % (bid, team_layout.sources_rel(bid)))
    elif not team and kind == "bundle" and one("묶음") is not None and not BUNDLE_NAME_RE.fullmatch(one("묶음")):
        errs.append("%s: 묶음 값은 로드맵 옆 파일 이름(R<n>.md)이어야 한다" % bid)
    deps = field_list(f.get("의존", "없음"))
    b["deps"] = deps
    for d in deps:
        if not BLOCK_ID_RE.fullmatch(d) or d not in known or d == bid:
            errs.append("%s: 의존 %r 가 로드맵의 다른 블록이 아니다" % (bid, d))
    b["reserved"] = field_list(f.get("경로 예약", "없음"))
    b["branches"] = field_list(f["브랜치"]) if kind != "decision" and "브랜치" in f else []
    if kind != "decision" and "브랜치" in f and not b["branches"]:
        errs.append("%s: 브랜치 칸에 브랜치 이름이 없다" % bid)
    if len(set(b["branches"])) != len(b["branches"]):
        errs.append("%s: 브랜치가 두 번 있다" % bid)
    b["assigned"] = []
    for key, want_s in (("발화", True), ("항목", False)):
        if one(key) is not None:
            try:
                toks = parse_ids(one(key))
            except FormatError as exc:
                errs.append("%s: %s — %s" % (bid, key, exc))
                continue
            wrong = [t for t in toks if (t.startswith("S") and t[1:].isdigit()) != want_s]
            if wrong:
                errs.append("%s: %s 줄에 맞지 않는 번호 %s" % (bid, key, " · ".join(wrong)))
            b["assigned"].extend(toks)
    return errs


def _cycles(blocks: list) -> list:
    deps = {b["id"]: b.get("deps", []) for b in blocks}
    state, errs = {}, []

    def visit(n, stack):
        if state.get(n) == 1:
            errs.append("의존이 돈다: %s" % " → ".join(stack + [n]))
            return
        if state.get(n) == 2 or n not in deps:
            return
        state[n] = 1
        for d in deps[n]:
            visit(d, stack + [n])
        state[n] = 2

    for n in deps:
        visit(n, [])
    return errs


def brief_section(brief: str, num: str) -> str:
    """brief 의 §<num> 본문 — 게이트와 같은 판독(`brief_body.section_text` · 제목 붙은 경계 · 펜스 벗김). 제목 붙은 머리가
    없거나 같은 번호 머리가 둘 이상이면 FormatError(셀 수 없음). brief 절은 `section_body` 로 읽지 않는다 — 그것은 아무
    `## ` 줄에서나 끊고 다른 줄 나눔 글자에서도 잘라 게이트와 다른 절을 읽는다."""
    why = brief_body.section_problem(brief, num)
    if not why:
        found = brief_body.head_problems(brief)
        why = found[0][1] if found else None
    if why:
        raise FormatError("brief §%s 를 하나로 읽을 수 없다 — %s(%s)" % (num, brief_body.SECTION_REASON_TEXT[why], why))
    return brief_body.section_text(brief, num)


def brief_risk_numbers(s5: str):
    """([(K<n>, "위험 — <종류> …")], 줄 순서로 매겼나). 글은 번호를 뗀 꼴이다. 모든 위험 줄에 번호가 박혔으면 K 수
    순서, 하나도 안 박혔으면 숨은 가정 · 실패 양식 · 리뷰 참고 묶음마다 줄 순서로 K1 부터 — 둘째 값은 그때 위험 줄이
    하나 이상이면 참이다. 박힌 줄과 안 박힌 줄이 섞였거나 같은 번호가 둘이면 FormatError."""
    found = [(m.group(1), line) for line in brief_body.split_lines(s5) for m in [RISK_LINE_RE.match(line)] if m]
    stamped = [k for k, _line in found if k]
    if not stamped:
        texts = []
        for prefix in RISK_PREFIXES:
            texts += [line[2:] for _k, line in found if line.startswith(prefix)]
        return [("K%d" % (i + 1), text) for i, text in enumerate(texts)], bool(texts)
    if len(stamped) != len(found):
        bare = next(line for k, line in found if not k)
        raise FormatError("brief §5 위험 줄 가운데 K 번호가 없는 줄이 있다 — "
                          "그 줄에 K%d 부터 박는다: %s" % (max(int(k[1:]) for k in stamped) + 1, bare[:60]))
    seen = set()
    for k in stamped:
        if k in seen:
            raise FormatError("brief §5 위험 줄의 K 번호가 겹친다: %s" % k)
        seen.add(k)
    rows = [(k, "위험 — " + line[RISK_LINE_RE.match(line).end():]) for k, line in found]
    return sorted(rows, key=lambda row: int(row[0][1:])), False


def section5_lines(s5: str) -> dict:
    """§5 의 RC · ST 번호 → 그 번호가 나오는 줄들(brief 에 나온 차례, 줄마다 한 번). 번호를 읽는 식은 `RC_RE` ·
    `ST_RE` 하나이고, 세는 일(`brief_universe`)과 줄을 찾는 일(`index_brief`)이 이 함수를 함께 쓴다 — 줄 꼴(괄호 ·
    줄 끝 연결 · 본문 인용)을 가리지 않는다. 줄은 `brief_body.split_lines` 로 가른다."""
    out = {}
    for line in brief_body.split_lines(s5):
        for n in dict.fromkeys(RC_RE.findall(line) + ST_RE.findall(line)):
            out.setdefault(n, []).append(line)
    return out


def brief_universe(brief: str, audit: str):
    """(non_s, s_ids, k_expected). 셀 수 없으면 FormatError."""
    fm_lines = brief.split("\n---", 1)[0].splitlines()
    non_s = {m.group(1) for line in fm_lines for m in [ID_ITEM_RE.fullmatch(line)] if m}
    s0, s4, s5 = (brief_section(brief, n) for n in ("0", "4", "5"))
    # §0 결정 번호는 게이트와 같은 판독기 · 같은 절 경계로 센다. 결정 줄 문법 밖 줄이 있으면 셀 수 없다(게이트도 그 brief 를
    # 막는다).
    oq_entries, oq_rejects = brief_body.decision_entries(s0)
    if oq_rejects:
        raise FormatError("brief §0 에 결정 줄 문법 밖 줄이 있어 번호를 셀 수 없다(%s)"
                          % ", ".join("%d번째 줄 %s" % t for t in oq_rejects[:5]))
    non_s |= {oq for oq, _line in oq_entries if oq}
    non_s |= set(section5_lines(s5)) | {k for head, body in section4_items(s4) for k in KEY_RE.findall("\n".join([head] + body))} | {rc for head, _body in section4_items(s4) for rc in RC_RE.findall(head)}
    k_expected = brief_risk_numbers(s5)[0]
    non_s |= {k for k, _ in k_expected}
    s_ids = set()
    found = brief_body.audit_subset_problems(audit)
    if found:   # audit 본문에도 payload 와 같은 부분집합 규칙 — 읽는 쪽마다 다르게 읽히는 글이 있으면 §6 을 셀 수 없다
        raise FormatError("audit 에 읽는 쪽마다 다르게 읽히는 글이 있어 번호를 셀 수 없다(%s)" % found[0][1])
    for label, doc in (("brief", brief), ("audit", audit)):
        b6 = section6.body(doc)
        if b6 is None:
            raise FormatError("%s §6 을 하나로 읽을 수 없다" % label)
        ok6, bad6 = brief_body.anchor_lines(b6)
        if bad6:
            raise FormatError("%s §6 에 문법 밖 앵커 줄이 있어 번호를 셀 수 없다(%s)"
                              % (label, ", ".join("%d번째 줄 %s" % t for t in bad6[:5])))
        s_ids |= {sid for _n, sid, _r in ok6}
    if not non_s or not s_ids:
        raise FormatError("brief 번호 집합이 비었다")
    return non_s, s_ids, k_expected


def collect_assigned(blocks: list, meta: dict, roadmap_rel: str, read, exists, why=None):
    """묶음 블록의 `assigned` 를 그 묶음 `ids:` 로 채운다. 반환 (bundles, union, errors).
    team 형식이면 묶음 값이 가리키는 번호 파일(머리 `type: job-sources` · `job: <블록 번호>`)의 `ids:` 다.

    bundles 는 블록 번호 → 묶음 글(못 읽으면 None), union 은 모든 블록의 배정 번호 합집합,
    errors 는 형식 깨짐 사유들. read(path) 는 글 또는 None, exists(path) 는 참/거짓 — 경로는 로드맵과
    같은 기준(레포 상대)이다. why(path) 는 읽지 못한 까닭(모르면 빈 글) — 주면 「읽지 못했다」 사유 끝에 붙인다.
    """
    roadmap_dir = roadmap_rel.rsplit("/", 1)[0] if "/" in roadmap_rel else "."
    team = is_team(meta)
    label = "번호 파일" if team else "묶음"
    bundles, union, errors = {}, set(), []
    for b in blocks:
        if b["kind"] != "bundle":
            union.update(b["assigned"])
            continue
        bpath = roadmap_dir + "/" + b["fields"]["묶음"]
        btext = read(bpath)
        bundles[b["id"]] = btext
        if btext is None:
            if exists(bpath):
                reason = why(bpath) if why is not None else ""
                errors.append("%s %s을 읽지 못했다: %s" % (b["id"], label, bpath) + (" — %s" % reason if reason else ""))
            elif team:   # 번호 파일은 로드맵과 함께 만든다 — 없으면 「아직」 이 아니라 형식 깨짐이다
                errors.append("%s 번호 파일이 없다: %s" % (b["id"], bpath))
            continue
        fm = frontmatter(btext)
        if team:
            want_fm = (("type", "job-sources"), ("job", b["id"]))
        else:
            want_fm = (("type", "epic-bundle"), ("epic", b["id"]),
                       ("roadmap", roadmap_rel), ("source_brief", meta.get("source_brief")))
        bad = [k for k, want in want_fm if unquote(fm.get(k, "")) != want]
        try:
            if bad:
                raise FormatError("frontmatter 가 맞지 않는다: %s" % " · ".join(bad))
            b["assigned"] = bundle_ids(btext)
        except FormatError as exc:
            errors.append("%s %s — %s" % (b["id"], label, exc))
            continue
        union.update(b["assigned"])
    return bundles, union, errors


def _headings(doc_text: str):
    in_fence = False
    for line in doc_text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("## "):
            yield line.rstrip()


def impl_done(doc_text: str, plan_rel: str) -> bool:
    """그 계획의 `## 구현 대조 — <계획 경로>` 절이 있는가 — 다른 계획의 절은 세지 않는다."""
    want = IMPL_PREFIX + plan_rel
    return any(h == want for h in _headings(doc_text))


# 에픽 설계문서(또는 산출물)의 절 — 리더가 쓰고 상태 계산 · 화면이 읽는다.
RULINGS_HEADING = "## 판정"
RECORD_HEADING = "## 지휘 기록"
# 기본 브랜치 참조 — 상태 계산 · 화면 · 스위트 대조가 이 한 곳을 쓴다(계획 1 미룸: 두 스크립트에 겹쳤다).
DEFAULT_REF = "refs/remotes/origin/HEAD"
NO_DEFAULT = ("기본 브랜치를 알 수 없다 — origin/HEAD 가 없다. `git remote set-head origin --auto` 로 만든 뒤 "
              "다시 계산한다")
NO_ORIGIN = "기본 브랜치를 알 수 없다 — origin 원격이 없다. git remote add origin <URL> 로 더한 뒤 git remote set-head origin --auto 를 돈다"
# `## 지휘 기록` 의 spec 승인 줄 — 리더가 `- spec 승인 · <YYYY-MM-DD> · 「<고른 선택지 원문>」` 로 쓴다.
APPROVAL_PREFIX = "- spec 승인 · "
APPROVAL_DENY = ("승인 대기", "승인 전", "승인 거절", "승인하지 않", "승인 안", "미승인", "않", "철회", "취소", "보류",
                 "요청", "필요", "기다", "아니", "못", "아님", "아닌", "무효", "예정")
# 끝난 꼴 뒤에 (닫는 글자를 건너) 한글이나 물음표가 오면 질문 · 조건 · 인용이라 승인으로 세지 않는다. 물음표 앞에서는 여는 괄호와
# 말줄임표도 건너뛴다. 앞에 「불」 · 「비」 가 붙은 말도, `고` 로 이어진 뒤에 조건이나 물음이 오는 글도 세지 않는다.
_CLOSE = r"」』\"'”’)\]`*_~"
APPROVAL_DONE_RE = re.compile(
    r"(?<![불비])"
    r"(?:(?:승인했|승인됐|승인받았|승인 받았)(?:다|고(?!.*(?:면(?![가-힣])|는지|[?？]))|습니다|음)|승인함|승인됨|승인받음|승인 받음)"
    r"(?![%s]*[가-힣])(?![\s%s(（….]*[?？])" % (_CLOSE, _CLOSE))
CONFIRM_RE = re.compile(r"- 넘김 확인 · ([A-Z][0-9]+[a-z]?) · ([0-9a-f]{8}) · (\S.*)")
RECEIVER_EPIC_RE = re.compile(r"[A-Z]\d+[a-z]?")
RECEIVER_PR_RE = re.compile(r"#\d+")
ISSUE_RE, EPIC_RE = RECEIVER_PR_RE, RECEIVER_EPIC_RE
RECEIVED = ("머지됨", "끝남")
RECEIVER_DROP = "버림"       # 받는 곳 칸의 값 — 답 줄이 있어야 받는 곳이다
RECEIVER_NEW = "새 에픽"     # 받는 곳 칸의 값 — 답 줄이 묶음 이름을 함께 적는다
# `## 지휘 기록` 의 미룸 답 줄 — `- 미룸 답 · <YYYY-MM-DD> · <키> · <버림 | 새 에픽 <묶음 이름>> · 「<고른 글>」`
ANSWER_PREFIX = "- 미룸 답 · "
ANSWER_RE = re.compile(re.escape(ANSWER_PREFIX) + r"[0-9]{4}-[0-9]{2}-[0-9]{2} · ([0-9a-f]{8}) · "
                       r"(%s|%s \S.*?) · 「.*」" % (RECEIVER_DROP, RECEIVER_NEW))
NOT_RECEIVER = "받는 곳 %r 이 로드맵의 에픽도 `#<n>` 도 아니다"
SAME_TEXT = "항목 글이 같은 행이 이 표에 둘 이상이다 — 항목 글을 다르게 고친다"


def receiver_ok(receiver: str, epic_ids: set) -> bool:
    """받는 곳이 `#<숫자>` 이거나 로드맵에 있는 에픽 번호인가. `없음` · 그 밖 글은 받는 곳이 아니다."""
    if RECEIVER_PR_RE.fullmatch(receiver):
        return True
    return bool(RECEIVER_EPIC_RE.fullmatch(receiver)) and receiver in epic_ids


def section_lines(doc_text: str, heading: str):
    """머리가 정확히 `heading` 인 절의 비지 않은 줄들(펜스 안 머리는 절이 아니다). 없으면 None,
    같은 머리가 둘 이상이면 FormatError."""
    in_fence, found, body, cur = False, 0, [], False
    for line in doc_text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("## "):
            cur = line.rstrip() == heading
            found += 1 if cur else 0
            if found > 1:
                raise FormatError("머리 %r 가 둘 이상이다" % heading)
            continue
        if found == 1 and cur:
            body.append(line.rstrip())
    if not found:
        return None
    return [l for l in body if l.strip()]


def approval_date(doc_text: str):
    """`## 지휘 기록` 의 spec 승인 날짜 가운데 가장 늦은 것. 절이 없거나 승인 줄이 없으면 None.
    읽는 줄은 둘이다 — 정해진 꼴(`- spec 승인 · <날짜> · …`, 날짜가 없거나 꼴이 어긋나면 FormatError),
    또는 손으로 쓴 `- ` 줄(날짜 + "spec" + 끝난 긍정 꼴(APPROVAL_DONE_RE) + 부정 구절(APPROVAL_DENY) 없음).
    머리가 둘이면 FormatError(section_lines) — 깨진 문서를 「승인 없음」 으로 떨어뜨리지 않는다."""
    return approval_in(section_lines(doc_text, RECORD_HEADING) or [])


def approval_in(lines: list):
    """기록 줄들 가운데 spec 승인 날짜의 가장 늦은 것, 승인 줄이 없으면 None — approval_date 가 읽는 줄 규칙
    (정해진 꼴의 날짜가 어긋나면 FormatError). team 형식의 INTENT.md 결정 기록도 이 규칙으로 읽는다."""
    dates = []
    for line in lines or []:
        if not line.startswith("- "):
            continue
        canonical = line.startswith(APPROVAL_PREFIX)
        if not canonical and not ("spec" in line.lower() and APPROVAL_DONE_RE.search(line)
                                  and not any(w in line for w in APPROVAL_DENY)):
            continue
        if canonical:
            rest = line[len(APPROVAL_PREFIX):]
            found = DATE_RE.match(rest)
            if not found or not (rest[10:] == "" or rest[10:].startswith(" · ")):
                raise FormatError("spec 승인 줄이 `<날짜> · …` 로 시작하지 않는다: %s" % line)
        else:
            found = DATE_RE.search(line)
        if found:
            dates.append(found.group(0))
    return max(dates) if dates else None


def rulings_archived(doc_text: str):
    """설계문서 `## 판정` 의 `- ` 줄들. 절이 없으면 None(빈 절은 [])."""
    lines = section_lines(doc_text, RULINGS_HEADING)
    return None if lines is None else [l for l in lines if l.startswith("- ")]


def handoff_key(giver: str, spec: str, item: str) -> str:
    """답 줄 · 넘김 확인 줄이 함께 쓰는 항목 키. spec 은 설계문서의 레포 상대경로, item 은 표의 항목 글 그대로."""
    return hashlib.sha256(("%s\n%s\n%s" % (giver, spec, item)).encode("utf-8")).hexdigest()[:8]


def answer_line(date: str, key: str, to: str, choice: str) -> str:
    """미룸 답 줄. to 는 `버림` 이나 `새 에픽 <묶음 이름>`."""
    return "%s%s · %s · %s · 「%s」" % (ANSWER_PREFIX, date, key, to, choice)


def confirmed_keys(record_text: str) -> set:
    out = set()
    for line in record_text.splitlines():
        m = CONFIRM_RE.fullmatch(line.rstrip())
        if m:
            out.add((m.group(1), m.group(2)))
    return out


def answers(record_text: str) -> dict:
    """답 줄들 — {키: [to, …]}, 글에 나온 차례. 꼴이 어긋난 줄은 읽지 않는다."""
    out = {}
    for line in record_text.splitlines():
        m = ANSWER_RE.fullmatch(line.rstrip())
        if m:
            out.setdefault(m.group(1), []).append(m.group(2))
    return out


def unconfirmed_before(meta: dict) -> frozenset:
    """로드맵 머리 `unconfirmed_before:` 의 에픽 번호들 — 확인 줄 규칙 전에 머지돼 이미 쌓인 것. 키가 없거나 비면 빈 집합."""
    return frozenset(split_list(unquote(meta.get("unconfirmed_before", ""))))


def _sole(items: list, item: str) -> bool:
    """답 줄 · 확인 줄이 붙을 수 있는 행인가 — 그 표에 글자가 같은 항목이 이 행 하나다."""
    return items.count(item) == 1


def answered(givers, spec: str, item: str, items: list, record_text: str, to: str):
    """givers 가운데 하나의 키로 record_text 에 to 를 고른 답 줄이 있으면 그 답의 글, 아니면 None.
    to 가 `새 에픽` 이면 묶음 이름이 붙은 답(`새 에픽 <묶음 이름>`) 가운데 마지막 것이다.
    items(그 표의 항목 글 전부)에 같은 글이 둘 이상이면 어느 행에도 답이 붙지 않는다."""
    if not _sole(items, item):
        return None
    found = answers(record_text)
    hits = [a for giver in givers for a in found.get(handoff_key(giver, spec, item), [])
            if (a.startswith(to + " ") if to == RECEIVER_NEW else a == to)]
    return hits[-1] if hits else None


def handoff_rows(givers, stages: dict, records: dict, record_label=None, before=frozenset()) -> list:
    """넘김 한 줄씩. givers 는 [(준 에픽, 설계문서 경로, [(항목, 이유, 받는 곳)])], stages 는 {에픽: 단계},
    records 는 {에픽: 답 줄 · 넘김 확인 줄을 읽는 글(설계문서들의 `## 지휘 기록` 글)} — 답 줄은 준 에픽, 확인 줄은
    받는 에픽의 글에서 읽는다. record_label 을 주면 근거의 기록 자리가 `<에픽> <record_label>` 이다(team 형식 — 그 글이
    다른 자리에서 왔다). before 는 `unconfirmed_before` 의 에픽들.
    상태: 열림 · 처리됨(받는 에픽 머지됨, 확인 전) · 확인됨 · 이슈(`#<n>` — 처리 여부는 GitHub) · 버림 ·
    새 에픽 기다림 · 받는 곳 없음. old 는 처리됨 가운데 준 에픽 · 받는 에픽이 둘 다 before 에 있으면 참이다."""
    def record_of(epic):
        return "%s %s" % (epic, record_label) if record_label else "%s 설계문서의 %s 절" % (epic, RECORD_HEADING[3:])

    out = []
    for giver, spec, rows in givers:
        items = [item for item, _why, _recv in rows]
        for item, why, recv in rows:
            row = {"item": item, "giver": giver, "receiver": recv, "spec": spec, "reason": why, "old": False, "bundle": None}
            if ISSUE_RE.fullmatch(recv):
                row.update(state="이슈", basis="GitHub 이슈 %s — 처리 여부는 GitHub 이 안다" % recv)
            elif recv in (RECEIVER_DROP, RECEIVER_NEW):   # 사용자의 답 줄이 있어야 받는 곳이다
                got = answered((giver,), spec, item, items, records.get(giver, ""), recv)
                if got is None:
                    row.update(state="받는 곳 없음", basis="%s에 이 항목의 %s 답 줄로 읽히는 줄이 없다"
                               % (record_of(giver), recv) if _sole(items, item) else SAME_TEXT)
                elif recv == RECEIVER_DROP:
                    row.update(state="버림", basis=record_of(giver))
                else:
                    row.update(state="새 에픽 기다림", bundle=got[len(RECEIVER_NEW) + 1:], basis=record_of(giver))
            elif not receiver_ok(recv, set(stages)):
                row.update(state="받는 곳 없음", basis=NOT_RECEIVER % recv)
            elif _sole(items, item) and (giver, handoff_key(giver, spec, item)) in confirmed_keys(records.get(recv, "")):
                row.update(state="확인됨", basis=record_of(recv))
            elif stages[recv] in RECEIVED:
                row.update(state="처리됨", basis="%s 머지됨 — 확인 전" % recv, old=giver in before and recv in before)
            else:
                row.update(state="열림", basis="%s %s" % (recv, stages[recv]))
            if row["state"] in ("처리됨", "열림") and not _sole(items, item):
                row["basis"] += " · " + SAME_TEXT   # 확인 줄이 있어도 세지 않은 까닭
            out.append(row)
    return out
