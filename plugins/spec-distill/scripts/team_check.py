#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""team_check.py — team 형식 나무(로드맵 · 역할 문서 · 과제 폴더 · 원자료 사본)를 검사한다.

`team_layout.py check --roadmap <로드맵 파일> [--base <ref>]` 가 이 모듈의 run 을 부른다.
종료 코드: 0 통과 · 1 어긋남 · 2 사용법 · 3 검사 불가(검사 불가가 있으면 어긋남보다 앞선다).
읽기만 한다 — 파일을 쓰지 않고 git 은 GIT_ALLOWED 의 읽기 명령만 부른다.
"""
from __future__ import annotations

import argparse
import errno
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import branch_tip  # noqa: E402
import legacy_names  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_model as M  # noqa: E402
import team_files as F  # noqa: E402
import team_layout as L  # noqa: E402

GIT_ALLOWED = frozenset({"cat-file", "log", "ls-files", "merge-base", "rev-parse"})
PREFIX = "[spec-distill] "


# ── git 읽기 ─────────────────────────────────────────────────────────────────

def _git(top, args, env=None) -> tuple:
    """(rc, 표준 출력 바이트, 표준 오류 바이트). GIT_ALLOWED 밖의 명령은 ValueError. git 을 못 띄우면 (-1, b"", b"")."""
    if not args or args[0] not in GIT_ALLOWED:
        raise ValueError("허용 밖 git 명령: %r" % (args[:1],))
    try:
        proc = subprocess.run(["git", "-C", str(top), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    except OSError:
        return -1, b"", b""
    return proc.returncode, proc.stdout, proc.stderr


def git_bytes(top, *args) -> tuple:
    """(rc, 표준 출력 바이트) — 나머지는 `_git` 과 같다."""
    return _git(top, args)[:2]


def show(top, commit: str, rel: str):
    """그 커밋의 파일 바이트(변환 없이). 그 커밋이나 파일이 없으면 None."""
    rc, out = git_bytes(top, "cat-file", "blob", "%s:%s" % (commit, rel))
    return out if rc == 0 else None


def show_filtered(top, commit: str, rel: str):
    """그 커밋의 파일 바이트를 작업 트리로 내릴 때의 변환(줄바꿈 등)을 거쳐. 그 커밋이나 파일이 없으면 None."""
    rc, out = git_bytes(top, "cat-file", "--filters", "%s:%s" % (commit, rel))
    return out if rc == 0 else None


COMMIT_RE = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")   # 커밋 번호 꼴(sha1 40자 · sha256 64자)


def appended_only(old: bytes, new: bytes) -> bool:
    """new 가 old 에 덧붙이기만 한 바이트인가 — old 가 new 의 앞머리다."""
    return new.startswith(old)


def _commit_of(top, ref: str):
    rc, out = git_bytes(top, "rev-parse", "--verify", "--quiet", ref + "^{commit}")
    sha = out.decode("utf-8", "replace").strip()
    return sha if rc == 0 and COMMIT_RE.fullmatch(sha) else None


def is_ancestor(top, commit: str, of: Optional[str]) -> Optional[bool]:
    """commit 이 of 의 조상(같은 커밋 포함)이다. 확인하지 못했으면 None — of 를 모르거나(None) git 이 실패했다(`branch_tip.ancestor_answer`)."""
    if of is None:
        return None
    rc, _out, err = _git(top, ("merge-base", "--is-ancestor", commit, of), dict(os.environ, LC_ALL="C"))
    return branch_tip.ancestor_answer(rc, err.decode("utf-8", "replace"))


def _has_path(top, commit: str, rel: str) -> bool:
    """그 커밋의 트리에 그 경로의 항목이 있다(파일 바이트는 읽지 않는다)."""
    rc, _out = git_bytes(top, "rev-parse", "--verify", "--quiet", "%s:%s" % (commit, rel))
    return rc == 0


def _has_file(top, commit: str, rel: str) -> bool:
    """그 커밋의 그 경로가 파일(blob)이다 — 같은 이름의 폴더는 아니다."""
    rc, out = git_bytes(top, "cat-file", "-t", "%s:%s" % (commit, rel))
    return rc == 0 and out.strip() == b"blob"


def _is_dir(top, commit: str, rel: str) -> bool:
    """그 커밋의 그 경로가 폴더(tree)다."""
    rc, out = git_bytes(top, "cat-file", "-t", "%s:%s" % (commit, rel))
    return rc == 0 and out.strip() == b"tree"


def _is_shallow(top) -> bool:
    """얕은 복제다 — 이력이 잘려 있어 「이력에 없다」 를 믿을 수 없다."""
    rc, out = git_bytes(top, "rev-parse", "--is-shallow-repository")
    return rc == 0 and out.decode("utf-8", "replace").strip() == "true"


def _span(data: bytes, s) -> bytes:
    """구간 s 의 출처 줄 범위(first–last)를 data 에서 잘라 이은 바이트 — 「같은 줄」 의 뜻."""
    return b"".join(F.byte_lines(data)[s.first - 1:s.last])


def _holds(data: bytes, body: bytes) -> bool:
    """data 에 body 의 줄들이 같은 글자로 이어져 있다 — 줄 번호와 끝 줄바꿈의 있고 없음은 보지 않는다(`\\r` 은 줄 안의 글자다)."""
    want, lines = ([line[:-1] if line.endswith(b"\n") else line for line in F.byte_lines(x)] for x in (body, data))
    return any(lines[i:i + len(want)] == want for i in range(len(lines) - len(want) + 1))


def _history_match(top, commit: str, s, brief_rel) -> Optional[str]:
    """기준 이력에서 s.source 의 판을 새것부터 읽어 같은 줄이 사본(s.body)과 바이트로 같고 출처 문제가 없는 첫 커밋. 없거나 git 이 실패하면 None.
    git 출력은 믿지 않는다 — 서명 줄이 섞이지 않게 하고(--no-show-signature), 커밋 번호 꼴이고 기준의 조상인 줄만 읽는다."""
    rc, out = git_bytes(top, "log", "--format=%H", "--no-show-signature", "--full-history", commit, "--", ":(literal)" + s.source)
    if rc != 0:
        return None
    for line in out.decode("utf-8", "replace").split("\n"):
        if not COMMIT_RE.fullmatch(line) or not is_ancestor(top, line, commit):
            continue
        blob = show(top, line, s.source)
        if blob is not None and _span(blob, s) == s.body and source_problem(s.source, brief_rel, blob) is None:
            return line
    return None


# 출처 커밋에서 파일을 읽지 못한 사정마다의 말 — [0] 기준과 같음(알림) · [1] 기준과 다름 · 기준에 없음 · 기준에서 못 읽음 · [2] 기준 모름
_SRC_UNREAD = ("를 읽지 못해", "의 파일을 읽지 못했고", "의 파일을 읽지 못했다")              # 커밋을 읽지 못함
_SRC_ABSENT = ("에 그 파일이 없어", "에 그 파일이 없고", "에 그 파일이 없다")                # 커밋은 있고 경로가 없음
_SRC_BROKEN = ("에서 그 파일을 읽지 못해", "에서 그 파일을 읽지 못했고", "에서 그 파일을 읽지 못했다")  # 경로는 있고 읽지 못함
_SRC_FOREIGN = ("가 기준 · HEAD 의 조상이 아니어서", "가 기준 · HEAD 의 조상이 아니고", "가 기준 · HEAD 의 조상이 아니다")  # 읽히나 기준 · HEAD 밖
_SRC_UNSURE = ("가 기준 · HEAD 의 조상인지 확인하지 못해", "가 기준 · HEAD 의 조상인지 확인하지 못했고", "가 기준 · HEAD 의 조상인지 확인하지 못했다")  # 읽히나 조상 검사를 못 함

# 원자료 사본 구간의 출처가 될 수 있는 파일 — 로드맵 source_brief · 그 audit · framing audit(머리 type 이 FRAMING_TYPE · 옛 기록은 옛 글자)
DEFAULT_UNKNOWN = ("%s: 기본 브랜치(%s)를 몰라 덧붙이기 검사를 하지 못했다 — `--base <ref>` 로 기준을 주거나 "
                   "`git remote set-head origin -a` 로 기본 브랜치를 정한다")
BASE_UNREAD = "%s: 기준 %s 의 사본을 읽지 못했다"
GIVEN_BASE = "알림: 기준 %s 는 사람이 준 것이다 — 원자료 출처 검사는 그 기준만큼만 믿을 수 있다"
FRAMING_TYPE = legacy_names.INTENT_SEED_AUDIT
SOURCE_NOT_ALLOWED = ("출처가 로드맵 source_brief(%s) · 그 audit · framing audit 가운데 하나가 아니다"
                      " — team 로드맵의 결과물(brief)은 옮기지 않는다(옮겼으면 그 경로로 되돌린다)")
COPY_DIFFERS = "%s: 출처의 그 줄들과 바이트가 다르다"
GONE_FRAMING = ("출처 %s 가 지금 HEAD 에 없고 출처 커밋 %s 가 기준 %s 의 조상이 아니다 — 기준 이력 밖의 출처는 지금 HEAD 에도 있어야 받는다. "
                "그 파일을 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다")
MOVED_ON = ("옮긴 줄이 지금 HEAD 의 출처 %s 에 같은 글자로 이어져 있지 않고 출처 커밋 %s 가 기준 %s 의 조상이 아니다 — 기준 이력 밖의 출처는 "
            "지금 HEAD 의 파일에도 그 줄이 있어야 받는다. 출처의 그 줄을 옮긴 때의 글자로 되돌린다. 사본이 아직 기준에 없으면 사본 파일을 지우고 "
            "처음 만들 때와 같은 인자로(framing 기록을 `--framing-audit` 로 주었으면 그것도) 다시 만들어도 된다 — 그때는 과제 파일이 가리키는 사본의 "
            "줄 범위도 다시 맞춘다")
HISTORY_UNREAD = "git 의 조상 검사(merge-base --is-ancestor)가 실패해 출처 커밋 %s 가 기준 %s 의 조상인지 보지 못했다"
HISTORY_SHALLOW = "얕은 복제라 기준 %s 의 이력을 읽을 수 없어 출처 커밋 %s 가 기준의 조상인지 보지 못했다"
SHALLOW_GONE = "얕은 복제라 기준 %s 의 이력이 다 있는지 알 수 없다 — 지금 HEAD 에 없는 출처 %s 는 온전한 복제에서만 판정한다"


def audit_of(brief_rel: str) -> Optional[str]:
    """brief 의 audit 경로 — 이름의 `.md` 를 `.audit.md` 로 바꾼 것. `.md` 로 끝나지 않으면 None."""
    return brief_rel[:-3] + ".audit.md" if brief_rel.endswith(".md") else None


def head_type(data: bytes) -> str:
    """머리말 type 값(따옴표 벗김). UTF-8 로 읽지 못하면 ""."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return ""
    return _meta(text).get("type", "")


def source_problem(source: str, brief_rel: Optional[str], blob: Optional[bytes]) -> Optional[str]:
    """구간 출처 경로의 문제 줄, 없으면 None. brief_rel 이 없으면 로드맵 검사가 따로 알린다. blob 은 견주는 쪽 파일(출처 커밋 ·
    대체 대조면 기준의 그 파일)이다 — 없으면 이어지는 대조가 판정한다."""
    if brief_rel is None or source in (brief_rel, audit_of(brief_rel)) or blob is None:
        return None
    if legacy_names.kind_matches(head_type(blob), legacy_names.INTENT_SEED_AUDIT):
        return None
    return SOURCE_NOT_ALLOWED % brief_rel


# ── 읽기 ─────────────────────────────────────────────────────────────────────

ABSENT, DANGLING, NOT_A_FILE = "없다", "가리키는 파일이 없는 링크", "파일이 아니다"
NOT_UTF8 = "UTF-8 이 아니다"
MISSING_ERRNOS = frozenset({errno.ENOENT, errno.ENOTDIR, errno.ELOOP})   # 그 경로에 파일이 없다는 오류 — 그 밖은 있는지 모른다


def _unread(exc: OSError) -> str:
    return "읽지 못했다 — %s" % (exc.strerror or exc)


def _stat(path: Path) -> tuple:
    """(링크를 따라간 stat | None, 까닭 | None, 확인하지 못했나)."""
    try:
        return path.stat(), None, False
    except OSError as exc:
        if exc.errno in MISSING_ERRNOS:
            return None, DANGLING if path.is_symlink() else ABSENT, False
        return None, _unread(exc), True


def read_file(path: Path) -> tuple:
    """(바이트 | None, 까닭 | None, 확인하지 못했나). 없음 · 끊어진 링크 · 파일이 아닌 경로는 확인한 잘못이고(셋째 값 거짓),
    권한 같은 읽기 실패는 확인하지 못한 것이다(참)."""
    found, why, unsure = _stat(path)
    if found is None:
        return None, why, unsure
    if not stat.S_ISREG(found.st_mode):
        return None, NOT_A_FILE, False
    try:
        return path.read_bytes(), None, False
    except OSError as exc:
        return None, _unread(exc), True


def _folder(path: Path) -> tuple:
    """(폴더인가, 확인하지 못한 까닭 | None)."""
    found, why, unsure = _stat(path)
    return found is not None and stat.S_ISDIR(found.st_mode), why if unsure else None


def _names(path: Path) -> tuple:
    """(폴더 안 이름들, 확인하지 못한 까닭 | None). 폴더가 없으면 빈 목록이다."""
    is_folder, why = _folder(path)
    if not is_folder:
        return [], why
    try:
        return sorted(os.listdir(str(path))), None
    except OSError as exc:
        return [], _unread(exc)


def _meta(text: str) -> dict:
    return {k: M.unquote(v) for k, v in M.frontmatter(text).items()}


# ── 검사 ─────────────────────────────────────────────────────────────────────

def _intent_problems(rel: str, text: str, want: dict) -> list:
    """INTENT.md 의 머리(want 의 키 · 값)와 네 칸. 문제 줄 목록."""
    meta = _meta(text)
    out = ["%s: 머리 %s 가 %r 이 아니다(%r)" % (rel, k, v, meta.get(k)) for k, v in want.items() if meta.get(k) != v]
    try:
        F.intent_sections(text)
    except F.FormatError as exc:
        out.append("%s: 네 칸을 읽지 못했다 — %s" % (rel, exc))
    return out


def _plan_problems(team, job: str, names: list, branches: int) -> list:
    """과제 폴더 안 이름들(names) 가운데 계획 번호가 틀린 것의 문제 줄 목록."""
    out = []
    for name in names:
        n = L.plan_number(name)
        digits = L.plan_shape_digits(name)
        if n is not None and 1 <= n <= branches:
            continue
        if n is None and digits is not None and 1 <= int(digits) <= branches:
            out.append("%s: 계획 번호 %s 는 0 으로 시작하지 않는 수여야 한다(plan-%d.md)" % (team.job(job, name), digits, int(digits)))
        elif digits is not None:
            out.append("%s: 계획 번호 %s 가 이 과제의 브랜치 수 %d 를 넘는다 — 계획 하나가 브랜치 하나다"
                       % (team.job(job, name), digits, branches))
    return out


def check_tree(top: Path, team, base=None) -> tuple:
    """(오류 줄들, 검사 불가 줄들, 알림 줄들). 줄마다 그 파일 경로와 무엇이 어긋났는지를 적는다."""
    top = Path(top)
    errors, unknown, notes = [], [], []

    def read(rel: str) -> Optional[bytes]:
        """그 파일의 바이트. 읽지 못했으면 까닭을 errors · unknown 에 싣고 None."""
        data, why, unsure = read_file(top / rel)
        if data is None:
            (unknown if unsure else errors).append("%s: %s" % (rel, why))
        return data

    def read_text(rel: str) -> Optional[str]:
        data = read(rel)
        try:
            return None if data is None else data.decode("utf-8")
        except UnicodeDecodeError:
            errors.append("%s: %s" % (rel, NOT_UTF8))
            return None

    def sure(rel: str, got: tuple):
        """_folder · _names 의 값 — 확인하지 못한 까닭은 unknown 에 싣는다."""
        value, why = got
        if why:
            unknown.append("%s: %s" % (rel, why))
        return value

    def check_folder(job: str, branches: int) -> None:
        """과제 폴더의 결과 폴더와 계획 번호."""
        results = team.results(job)
        is_folder, why = _folder(top / results)
        if why:
            unknown.append("%s: %s" % (results, why))
        elif not is_folder:
            errors.append("%s: 결과 폴더가 없다" % results)
        errors.extend(_plan_problems(team, job, sure(team.job(job), _names(top / team.job(job))), branches))

    # 1. 로드맵
    blocks, brief_rel = [], None
    text = read_text(team.roadmap)
    if text is not None:
        meta = _meta(text)
        brief_rel = meta.get("source_brief") or None
        if meta.get("type") != "roadmap":
            errors.append("%s: 머리말 type 이 roadmap 이 아니다" % team.roadmap)
        try:
            layout = L.layout_of(meta)
        except L.UnknownLayout as exc:
            layout = exc.value
        if layout != L.LAYOUT_TEAM:
            errors.append("%s: 머리말 %s 이 %s 가 아니다" % (team.roadmap, L.LAYOUT_KEY, L.LAYOUT_TEAM))
        _m, blocks, _r, _k, problems = M.parse_roadmap(text)
        errors.extend("%s: %s" % (team.roadmap, p) for p in problems)
        if brief_rel is None and M.SOURCE_BRIEF_MISSING not in problems:  # 따옴표 친 빈 값 — 출처 검사가 꺼지지 않게
            errors.append("%s: %s" % (team.roadmap, M.SOURCE_BRIEF_MISSING))

    # 2. 규칙 파일 · 원자료 사본
    read(team.rules)
    original = read(team.original)
    sections, total = [], None
    if original is not None:
        try:
            sections, total = F.parse_original(original), F.line_count(original)
        except F.FormatError as exc:
            errors.append("%s: %s" % (team.original, exc))

    # 3. 로드맵 폴더 바로 아래의 공통 문서
    for path in L.common_docs(team.roadmaps_dir):
        read(path)

    # 4 · 6 · 7 · 10. 결정 블록이 아닌 블록의 과제 폴더
    by_job = {}
    for b in blocks:
        if b.get("kind") == "decision":
            continue
        job = b["id"]
        by_job[job] = b
        intent_rel = team.intent(job)
        intent_text = read_text(intent_rel)
        bad = [] if intent_text is None else _intent_problems(
            intent_rel, intent_text, {"type": "job", "job": job, "kind": F.KIND_EPIC, "roadmap": team.roadmap})
        errors.extend(bad)
        src_text = read_text(team.sources(job))
        if src_text is not None:
            smeta = _meta(src_text)
            errors.extend("%s: 머리 %s 가 %r 이 아니다(%r)" % (team.sources(job), k, v, smeta.get(k))
                          for k, v in (("type", "job-sources"), ("job", job)) if smeta.get(k) != v)
            try:
                M.bundle_ids(src_text)
            except M.FormatError as exc:
                errors.append("%s: ids 를 읽지 못했다 — %s" % (team.sources(job), exc))
        check_folder(job, len(b.get("branches") or []))
        if intent_text is None or bad:
            continue
        try:
            ranges = F.intent_ranges(intent_text)
        except F.FormatError as exc:
            errors.append("%s: 지시 원문 범위를 읽지 못했다 — %s" % (intent_rel, exc))
            ranges = None
        if ranges == []:
            errors.append("%s: 지시 원문에 %s 의 줄 범위가 없다" % (intent_rel, team.original))
        for a, z in ranges or []:
            if total is not None and z > total:
                errors.append("%s: 지시 원문 범위 %d–%d 가 %s 의 %d줄 밖이다" % (intent_rel, a, z, team.original, total))
        fields = b.get("fields") or {}
        notes.extend("%s: %s" % (intent_rel, line)
                     for line in F.intent_drift(intent_text, M.field_text(fields.get("의도", "")), F.scope_line(fields.get("범위", ""))))

    # 5 · 6. 블록이 없는 과제 폴더
    jobs_dir = top / team.path(L.JOBS_DIR)
    for name in sure(team.path(L.JOBS_DIR), _names(jobs_dir)):
        if not sure(team.job(name), _folder(jobs_dir / name)):
            continue
        problem = L.job_name_problem(name)
        if problem:
            errors.append("%s: %s" % (team.job(name), problem))
        if name in by_job:
            continue
        intent_rel = team.intent(name)
        intent_text = read_text(intent_rel)
        kind = _meta(intent_text).get("kind") if intent_text is not None else None
        if kind == F.KIND_EPIC:
            notes.append("%s: 로드맵에 없는 에픽 과제 폴더" % team.job(name))
            continue
        if intent_text is not None:
            errors.extend(_intent_problems(intent_rel, intent_text, {"type": "job", "job": name, "kind": F.KIND_TASK}))
            if kind == F.KIND_TASK:
                meta = _meta(intent_text)
                for key in ("branch", "paths"):
                    if not meta.get(key, "").strip("[] "):
                        errors.append("%s: 머리 %s 가 비었다" % (intent_rel, key))
        check_folder(name, 1)

    # 8 · 9 가 같은 기준을 본다 — base 가 있으면 그것, 없으면 기본 브랜치
    ref = base or M.DEFAULT_REF
    commit = _commit_of(top, ref)
    head = _commit_of(top, "HEAD")

    # 8. 옮긴 구간이 출처와 바이트가 같다 — 출처 커밋의 파일을 읽지 못하거나 그 커밋이 기준 · HEAD 의 조상이라고 확인되지 않으면
    #    기준의 같은 파일 · 같은 줄과 견준다
    for s in sections:
        where = "%s %d–%d행(출처 %s · %s %d–%d행)" % (team.original, s.start, s.start + s.last - s.first,
                                                   s.source, s.label, s.first, s.last)
        blob = show(top, s.commit, s.source)
        in_base = is_ancestor(top, s.commit, commit) if blob is not None else False
        in_head = is_ancestor(top, s.commit, head) if blob is not None and not in_base else False
        if in_base or in_head:
            problem = source_problem(s.source, brief_rel, blob)
            if problem:
                errors.append("%s: %s" % (where, problem))
            else:
                if not in_base:
                    # 기준의 조상이라고 확인되지 않은 출처 — 사본이 출처 커밋과 같고, 지금 HEAD 의 출처 파일이 출처 꼴이고 옮긴 줄이 있어야 받는다
                    if _span(blob, s) != s.body:   # 출처가 아니라 사본이 다르다 — 기준을 몰라도 확인된 사실이다
                        errors.append(COPY_DIFFERS % where)
                        continue
                    now = show(top, head, s.source) if head is not None else None   # git 객체에서 읽는다
                    if now is None and head is not None and _has_path(top, head, s.source) and not _is_dir(top, head, s.source):
                        unknown.append("%s: 지금 HEAD %s" % (where, _SRC_BROKEN[2]))
                        continue
                    problem = source_problem(s.source, brief_rel, now)
                    if now is None or problem or not _holds(now, s.body):
                        if commit is None:
                            unknown.append("%s: 기준(%s)을 몰라 출처 커밋 %s 가 기준의 조상인지 보지 못했다" % (where, ref, s.commit[:12]))
                        elif in_base is None:
                            unknown.append("%s: %s" % (where, HISTORY_UNREAD % (s.commit[:12], ref)))
                        elif _is_shallow(top):
                            unknown.append("%s: %s" % (where, HISTORY_SHALLOW % (ref, s.commit[:12])))
                        else:
                            errors.append("%s: %s" % (where, "지금 HEAD 의 " + problem if problem else (GONE_FRAMING if now is None else MOVED_ON) % (s.source, s.commit[:12], ref)))
                        continue
                elif (s.source not in (brief_rel, audit_of(brief_rel) if brief_rel else None) and _is_shallow(top)
                      and not _has_file(top, head, s.source)):
                    # HEAD 에 파일이 없는 framing 꼴 출처는 얕은 복제면 조상이라고 확인돼도 검사 불가다(AC1)
                    unknown.append("%s: %s" % (where, SHALLOW_GONE % (ref, s.source)))
                    continue
                if _span(blob, s) != s.body:
                    errors.append(COPY_DIFFERS % where)
            continue
        lead = "%s: 출처 커밋 %s" % (where, s.commit[:12])
        unsure = in_base is None or in_head is None
        if blob is not None:
            say = _SRC_UNSURE if unsure else _SRC_FOREIGN
        elif _commit_of(top, s.commit) is None:
            say = _SRC_UNREAD
        elif not _has_path(top, s.commit, s.source):
            say = _SRC_ABSENT
        else:
            say = _SRC_BROKEN
        if commit is None:
            unknown.append("%s %s — 기준(%s)을 몰라 같은 줄과 견주지 못했다" % (lead, say[2], ref))
            continue
        at_base = show(top, commit, s.source)
        problem = source_problem(s.source, brief_rel, at_base)
        if problem and unsure:   # 조상이면 출처 커밋의 판으로 판정한다 — 기준의 판만으로 어긋났다고 정하지 않는다
            unknown.append("%s %s 기준 %s 의 %s" % (lead, say[1], ref, problem))
            continue
        if problem:
            errors.append("%s: %s" % (where, problem))
            continue
        if at_base is None and not _has_path(top, commit, s.source):
            unknown.append("%s %s 기준 %s 에도 그 파일이 없다" % (lead, say[1], ref))
        elif at_base is None:
            unknown.append("%s %s 기준 %s 의 그 파일도 읽지 못했다" % (lead, say[1], ref))
        elif _span(at_base, s) == s.body:
            notes.append("%s %s 기준 %s 의 같은 줄과 견줬다 — 같다" % (lead, say[0], ref))
        else:
            hit = _history_match(top, commit, s, brief_rel)
            if hit:
                notes.append("알림: %s %s 기준 %s 의 같은 줄과는 다르나 기준 이력의 커밋 %s 의 같은 줄과 같다" % (lead, say[0], ref, hit[:12]))
            else:
                unknown.append("%s %s 기준 %s 의 같은 줄과도 다르다"
                               " — 사본이 틀렸는지 출처가 그 뒤 고쳐졌는지 알 수 없다"
                               " — 그 줄이 사본 그대로인 커밋이 있으면 `--base <그 커밋>` 으로 다시 검사한다" % (lead, say[1], ref))

    # 9. 덧붙이기만 — 기준 커밋의 사본이 지금 사본의 앞머리다
    if commit is None and base:
        unknown.append("%s: 기준 %s 를 읽지 못했다" % (team.original, base))
    elif commit is None:
        unknown.append(DEFAULT_UNKNOWN % (team.original, ref))
    else:
        old = show(top, commit, team.original)
        if old is None and _has_path(top, commit, team.original):
            unknown.append(BASE_UNREAD % (team.original, ref))
        if base:
            default = _commit_of(top, M.DEFAULT_REF)
            if default is None or default != commit:
                notes.append(GIVEN_BASE % base)
        if old is not None and original is not None and not appended_only(old, original):
            errors.append("%s: 기준 %s 의 사본에서 앞 줄을 바꾸거나 지웠다 — 원자료 사본은 덧붙이기만 받는다" % (team.original, ref))
    return errors, unknown, notes


# ── 명령줄 ───────────────────────────────────────────────────────────────────

def _toplevel(path: Path) -> tuple:
    """(그 경로를 품은 git 작업 트리 | None, 확인하지 못한 까닭 | None) — 까닭 없이 None 이면 작업 트리 밖이다."""
    d = Path(os.path.realpath(str(path)))
    is_folder, why = _folder(d)
    while not is_folder:
        if why:
            return None, why
        d = d.parent
        is_folder, why = _folder(d)
    rc, out, err = _git(d, ("rev-parse", "--show-toplevel"), dict(os.environ, LC_ALL="C"))
    top = out.decode("utf-8", "replace").strip()
    if rc == 0 and top:
        return Path(os.path.realpath(top)), None
    why = branch_tip.top_refusal(d, rc, err.decode("utf-8", "replace"))
    return None, "작업 트리를 확인하지 못했다 — %s" % why if why else None


def run(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="team_layout.py", description="team 형식 나무를 검사한다.")
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    c = sub.add_parser("check", help="로드맵 파일의 팀 폴더를 검사한다(0 통과 · 1 어긋남 · 2 사용법 · 3 검사 불가)")
    c.add_argument("--roadmap", required=True, help="<로드맵 폴더><팀>/" + L.ROADMAP_FILE)
    c.add_argument("--base", help="덧붙이기 검사의 기준 ref(기본 %s)" % M.DEFAULT_REF)
    a = ap.parse_args(argv)   # 사용법 오류는 argparse 가 rc 2 로 끝낸다
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    if a.base is not None and (not a.base or a.base.startswith("-")):
        print(PREFIX + "사용법 오류 — --base 는 ref 이름이다: %r" % a.base, file=sys.stderr)
        return 2
    top, why = _toplevel(Path(a.roadmap))
    if why:
        print(PREFIX + "검사 불가 — %s: %s" % (a.roadmap, why))
        return 3
    if top is None:
        print(PREFIX + "사용법 오류 — git 작업 트리 밖이다: %s" % a.roadmap, file=sys.stderr)
        return 2
    try:
        rel = Path(os.path.realpath(a.roadmap)).relative_to(top).as_posix()
    except ValueError:
        print(PREFIX + "사용법 오류 — %s 가 작업 트리 %s 밖이다" % (a.roadmap, top), file=sys.stderr)
        return 2
    try:
        result = repo_defaults.resolve(str(top))
    except repo_defaults.SettingsError as exc:
        print(PREFIX + "검사 불가 — 레포 설정을 읽지 못했다: %s" % exc)
        return 3
    if result["errors"]:
        print(PREFIX + "검사 불가 — 레포 설정을 읽지 못해 로드맵 폴더를 정하지 못했다: %s" % result["errors"][0])
        return 3
    try:
        team = L.team_from_roadmap(result["values"]["roadmaps_dir"], rel)
    except ValueError as exc:
        print(PREFIX + "사용법 오류 — %s" % exc, file=sys.stderr)
        return 2
    errors, unknown, notes = check_tree(top, team, a.base)
    for line in errors:
        print(PREFIX + line)
    for line in unknown:
        print(PREFIX + "검사 불가 — " + line)
    for line in notes:
        print(PREFIX + line, file=sys.stderr)
    if unknown:
        return 3
    if errors:
        print(PREFIX + "team 나무 검사: 어긋남 %d줄 — %s" % (len(errors), team.dir))
        return 1
    print(PREFIX + "team 나무 검사: 통과 — %s" % team.dir)
    return 0
