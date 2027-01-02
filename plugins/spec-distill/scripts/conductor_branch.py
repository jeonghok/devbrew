#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_branch.py — 리더 상태 브랜치(`conductor/<로드맵 폴더 이름>`)의 이름 · 쓸 수 있는지 판정 · 읽기.

작업 폴더 · index · HEAD 를 쓰지 않는다 — 읽기는 읽기 하위 명령으로, 쓰기는 임시 index 위의 배관 명령(`GIT_ALLOWED`)으로
커밋 하나를 만들어 ref 를 옮기고 올린다. 올리기가 거절되면 받아 와 원격 끝 위에 다시 만든다(덮어 올리지 않는다).

종료 코드: 0 · 1(없음/아님) · 2 사용법 · 3 읽기 불가 · 5 다른 세션의 표지.

가져오는 모듈은 `conductor_state` · `repo_defaults` · `state_path` · `team_layout` · `branch_tip` · `roadmap_model` · `rules_copy` 뿐이다.
`delete` 안에서는 `conductor_status` 를, 규칙 사본 하위 명령(`rules-add` · `rules-drop` · `rules-reset` · `rules-branch`)과 `confirm` 은
`main()` 안에서 `leader_seat` 를 가져온다.
"""
from __future__ import annotations

import datetime
import difflib
import json
import os
import re
import socket
import argparse
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from typing import Callable, NamedTuple, Optional

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import branch_tip  # noqa: E402
import conductor_state as cs  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_model  # noqa: E402
import rules_copy  # noqa: E402
import state_path  # noqa: E402
import team_layout  # noqa: E402

STATE_BRANCH_PREFIX = team_layout.STATE_BRANCH_PREFIX
NAME_RE = re.compile(r"[a-z0-9][a-z0-9.-]*")
PENDING_FILE = "pending.md"
OFF_NOTE = "상태 브랜치가 꺼져 있다"
RULE_REFUSES = "이 레포의 브랜치 규칙이 conductor/ 를 받지 않는다 — 규칙 문서에 갈래를 더하거나 state_branch 를 끈다"
RULE_UNREADABLE = "브랜치 규칙을 읽지 못했다"
SETTINGS_UNREADABLE = "레포 설정을 읽지 못해 상태 브랜치를 쓰지 않는다"
NO_BRANCH = "상태 브랜치 없음"
RULE_VERDICTS = ("없음", "규칙", "읽지 못함")
DONE_STAGES = roadmap_model.RECEIVED
GIT_ALLOWED = frozenset({"rev-parse", "cat-file", "ls-tree", "for-each-ref", "config", "rev-list", "diff-tree",
                         "hash-object", "read-tree", "update-index", "write-tree", "commit-tree", "update-ref", "push",
                         "fetch", "ls-remote", "check-ref-format"})
CONFIG_READ_FORMS = ("--get", "--get-all", "--get-regexp")   # `config` 는 읽는 꼴만 받는다 — 쓰는 꼴은 허용 밖이다
NOT_PUSHED = "아직 안 올라옴"
NO_ORIGIN = NOT_PUSHED + " — origin 원격이 없다"
ELSEWHERE = "다른 곳에서 이 브랜치에 썼다 — %s · %s"
ADOPTED = "원격의 것을 받아 왔다 — %s(%s)"
NOT_FETCHED = "원격의 상태 브랜치를 받아 오지 못했다 — 전에 받아 둔 끝은 %s 이다: %s"
REMOTE_UNSEEN = "원격에 상태 브랜치가 있는지 확인하지 못했다: %s"
REMAKE_GAVE_UP = "세 번 다시 만들어도 올리지 못했다 — 로컬 커밋은 남겼다"
UNDO_LEFT = " — 되돌리지 못한 커밋 %s 이 로컬 상태 브랜치에 남았다 — 다음 쓰기(conductor_status.py sync)가 함께 올린다"
WRITE_LEFT = " — 이 쓰기가 만든 커밋 %s 은 올라가지 않았고 로컬 상태 브랜치에 남아 있다"
UNDO_UNKNOWN = " — 이 쓰기가 만든 커밋 %s 을 되돌리지 않았고, 그 고침이 로컬 상태 브랜치에 남았는지 확인하지 못했다"
HAND_MERGE = "손으로 만든 머지 커밋이 있다 — 상태 브랜치는 스크립트만 쓴다: %s"
TRUST_NOT_CLEARED = "기계 상태의 확인한 끝 절을 비우지 못했다 — 다시 만든 상태 브랜치는 confirm 으로 확인받는다 — %s: %s"
MESSAGE = "chore(conductor): %s · 세션 %s"   # 상태 브랜치 커밋의 글 — 한 일 · 세션 앞 8자
ZERO_OID = "0" * 40
WRITE_ATTEMPTS = 3
REMAKE_ATTEMPTS = 3
NET_TIMEOUT = 60   # push · fetch · ls-remote — 넘기면 올리지 못한 것으로 친다
STAMP_UNKNOWN = "때를 읽지 못함"
_NO_STATUS = "상태 계산 출력을 읽지 못했다(rc %d)"


class BranchError(Exception):
    """`told` — 로컬에 남은 커밋을 글이 이미 말했거나 남은 것이 없다. `_publish` 가 같은 말을 덧붙이지 않게 본다."""
    def __init__(self, rc: int, msg: str, told: bool = False):
        super().__init__(msg)
        self.rc = rc
        self.told = told


# ── git ──────────────────────────────────────────────────────────────────────

PUSH_FORMS = ("--porcelain",)   # push 가 받는 옵션은 이것뿐이다 — force · mirror · delete 는 옵션 이름이 무엇이든 받지 않는다
FETCH_FORMS = ("--quiet", "--no-tags")
LS_REMOTE_FORMS = ("--exit-code",)
TRACKING_PREFIX = "refs/remotes/origin/"


DELETE_PUSH_RE = re.compile(r":refs/heads/conductor/([a-z0-9][a-z0-9.-]*)")                         # 지우는 push 가 닿는 ref — 상태 브랜치 하나뿐이다
DELETE_REF_RE = re.compile(r"refs/(?:heads|remotes/origin)/conductor/([a-z0-9][a-z0-9.-]*)")        # 지우는 update-ref 가 닿는 ref — 상태 브랜치와 그 원격 추적 ref
DELETE_LEASE_RE = re.compile(r"--force-with-lease=(refs/heads/conductor/[a-z0-9][a-z0-9.-]*):([0-9a-f]{40})")   # 지우는 push 의 조건 — 원격이 센 끝일 때만
OID_RE = re.compile(r"[0-9a-f]{40}")


def _delete_name_ok(pattern, text) -> bool:
    m = pattern.fullmatch(text)
    return bool(m) and name_ok(m.group(1))


def _check_delete_form(args) -> None:
    """`delete=True` 로만 받는 지우는 꼴 둘 — `push --porcelain --force-with-lease=<ref>:<끝 40자> origin :<ref>`(lease 의 ref 와
    지우는 ref 가 같은 상태 브랜치 ref) 와 `update-ref -d <ref> <옛 값>`. ref 는 닫힌 꼴 전체(fullmatch)와 맞아야 한다.
    그 밖의 하위 명령 · 꼴(lease 없는 지우기 포함)은 이 표지가 있어도 거절한다."""
    rest = args[1:]
    if (args[0] == "push" and len(rest) == 4 and rest[0] == "--porcelain" and rest[2] == "origin"
            and _delete_name_ok(DELETE_PUSH_RE, rest[3])):
        lease = DELETE_LEASE_RE.fullmatch(rest[1])
        if lease and lease.group(1) == rest[3][1:]:
            return
    if args[0] == "update-ref" and len(rest) == 3 and rest[0] == "-d" and _delete_name_ok(DELETE_REF_RE, rest[1]) and OID_RE.fullmatch(rest[2]):
        return
    raise RuntimeError("지우기 표지는 상태 브랜치를 지우는 꼴에만 받는다: %r" % (args,))


def _check_write_form(args, delete: bool = False) -> None:
    """쓰는 하위 명령의 위험한 꼴을 문에서 거절한다 — push 의 force · `+`/`:` 갈래, 옛 값 없는 update-ref,
    로컬 ref 를 덮는 fetch, 다른 프로그램을 부르는 옵션(`--upload-pack` 등). 지우는 꼴은 `delete=True` 일 때 그 꼴만 받는다."""
    if delete:
        _check_delete_form(args)
        return
    rest = args[1:]
    if args[0] == "push":
        for a in rest:
            if (a.startswith("-") and a not in PUSH_FORMS) or a.startswith("+") or a.startswith(":"):
                raise RuntimeError("git push 는 덮어쓰기 없이 올리는 꼴만 부른다: %r" % (a,))
    if args[0] in ("fetch", "ls-remote"):
        forms = FETCH_FORMS if args[0] == "fetch" else LS_REMOTE_FORMS
        bad = [a for a in rest if a.startswith("-") and a not in forms]
        plain = [a for a in rest if not a.startswith("-")]
        if bad or plain[:1] != ["origin"]:
            raise RuntimeError("git %s 는 origin 에서 정한 옵션만으로 부른다: %r" % (args[0], rest))
        if args[0] == "fetch" and (len(plain) < 2 or not all(a.partition(":")[2].startswith(TRACKING_PREFIX) for a in plain[1:])):
            raise RuntimeError("git fetch 는 원격 추적 ref(%s…)에만 받는다: %r" % (TRACKING_PREFIX, rest))
    if args[0] == "update-ref" and (len(rest) != 3 or any(a.startswith("-") for a in rest)):
        raise RuntimeError("git update-ref 는 옛 값을 함께 준 꼴만 부른다: %r" % (rest,))


def _run(root, *args, env=None, data=None, timeout=None, delete: bool = False) -> tuple:
    """(rc, stdout 바이트, stderr 바이트). 허용 목록 밖 하위 명령은 RuntimeError."""
    if not args or args[0] not in GIT_ALLOWED:
        raise RuntimeError("허용하지 않는 git 하위 명령: %r" % (args[:1],))
    if args[0] == "config" and args[1:2] not in tuple((f,) for f in CONFIG_READ_FORMS):
        raise RuntimeError("git config 는 읽는 꼴만 부른다: %r" % (args,))
    _check_write_form(args, delete)
    full = dict(os.environ)   # 부를 때의 환경 — import 때 굳히지 않는다
    full.update(env or {})
    full["LC_ALL"] = "C"
    full["GIT_TERMINAL_PROMPT"] = "0"
    if isinstance(data, str):
        data = data.encode("utf-8")
    try:
        p = subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=str(root), env=full, input=data,
                           capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, b"", "git 이 시간 안에 끝나지 않았다".encode("utf-8")
    except OSError as exc:
        return 127, b"", ("git 을 부르지 못했다(%s)" % type(exc).__name__).encode("utf-8")
    return p.returncode, p.stdout, p.stderr


def git(root, *args, env=None, data=None, timeout=None, delete: bool = False) -> tuple:
    """(rc, stdout, stderr) — 글로 푼 git 호출. 허용 목록(GIT_ALLOWED) 밖이면 RuntimeError."""
    rc, out, err = _run(root, *args, env=env, data=data, timeout=timeout, delete=delete)
    return rc, out.decode("utf-8", "replace"), err.decode("utf-8", "replace")


def _git_delete(root, *args, timeout=None) -> tuple:
    """지우는 꼴의 git 호출 — `delete` 의 두 자리만 부른다(`_check_delete_form`)."""
    return git(root, *args, timeout=timeout, delete=True)


# ── 이름 ─────────────────────────────────────────────────────────────────────

def name_ok(name: str) -> bool:
    """상태 브랜치 이름으로 쓸 수 있는 폴더 이름인가 — git 이 ref 로 받지 않는 꼴(`..` · `.lock` · 끝 `.`)도 거른다."""
    return (isinstance(name, str) and NAME_RE.fullmatch(name) is not None and ".." not in name
            and not name.endswith(".lock") and not name.endswith("."))


def branch_of(name: str) -> str:
    return STATE_BRANCH_PREFIX + name


def ref_of(name: str) -> str:
    return "refs/heads/" + branch_of(name)


def roadmap_name(roadmap_rel: str) -> str:
    """로드맵 폴더 이름 — 경로의 끝에서 둘째 성분(`conductor_state.machine_dir` 와 같은 규칙)."""
    try:
        return cs.machine_dir(Path("."), roadmap_rel).name
    except cs.MachineError as exc:
        raise BranchError(2, str(exc))


def _roadmaps_dir(root) -> str:
    try:
        result = repo_defaults.resolve(str(root))
    except repo_defaults.SettingsError as exc:
        raise BranchError(3, str(exc))
    if result["errors"] or not result["values"].get("roadmaps_dir"):
        raise BranchError(3, "%s — %s" % (SETTINGS_UNREADABLE, (result["errors"] or ["로드맵 폴더 값이 없다"])[0]))
    return result["values"]["roadmaps_dir"]


def team_of(root, roadmap_rel: str) -> team_layout.Team:
    """해결자의 `roadmaps_dir` 과 로드맵 폴더 이름으로 Team. 로드맵이 그 폴더 바로 아래 폴더 한 단계 안이 아니면 BranchError(2)."""
    folder = _roadmaps_dir(root)
    parts = roadmap_rel[len(folder):].split("/") if roadmap_rel.startswith(folder) else []
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise BranchError(2, "로드맵이 로드맵 폴더(%s) 바로 아래 폴더 한 단계 안이 아니다: %s" % (folder, roadmap_rel))
    reserved = team_layout.ROLES + (team_layout.INBOX_DIR, team_layout.INTENT_DIR, team_layout.JOBS_DIR, team_layout.RESULTS_DIR)
    if not name_ok(parts[0]) or parts[0] in reserved:
        raise BranchError(2, "로드맵 폴더 이름 %s 은 팀 폴더 이름으로 쓸 수 없다: %s" % (visible(parts[0]), visible(roadmap_rel)))
    return team_layout.Team(folder, parts[0])


# ── 글 ───────────────────────────────────────────────────────────────────────

def visible(text: str) -> str:
    """제어 글자 · 서식 글자 · 줄 가름 글자 · 짝 없는 surrogate · 사용자 영역 글자를 보이는 글자(`\\x..` · `\\u....` · `\\U........`)로 바꾼다. 탭은 그대로다."""
    out = []
    for ch in text:
        if ch != "\t" and unicodedata.category(ch) in ("Cc", "Cf", "Zl", "Zp", "Cs", "Co"):
            code = ord(ch)
            out.append("\\x%02x" % code if code < 0x100 else "\\u%04x" % code if code <= 0xFFFF else "\\U%08x" % code)
        else:
            out.append(ch)
    return "".join(out)


OPENING = "".join(re.escape(chr(c)) for c in range(0x10000) if unicodedata.category(chr(c)) in ("Ps", "Pi"))   # 여는 괄호 · 여는 따옴표
ABSOLUTE_RE = re.compile(r"(?:^|(?<=[\s'\"`:=,\-;><@*|—–·" + OPENING + r"]))(?:/[^\s/]+/[^\s/]+|~/[^\s/]+)")   # 경계 바로 뒤의 `/성분/성분` · `~/성분`


def looks_absolute(token: str) -> bool:
    """절대경로로 보는 낱말이 들었는가 — 글 머리 · 공백 · 여는 괄호와 여는 따옴표(`OPENING` — 유니코드 분류 Ps · Pi) · 곧은 따옴표 · 백틱 · `:` · `=` ·
    `,` · `-` · `;` · `>` · `<` · `@` · `*` · `|` · 줄표 · `·` 바로 뒤에서 `/` 로 시작해 `/` 로 이은 성분(`/` · 공백이 아닌 글자 하나
    이상 — 비ASCII 도)이 둘 이상이거나 `~/` 로 시작해 성분이 하나 이상인 것.
    「리더/담당자/일꾼」 · `./a/b` 처럼 `/` 앞이 경계가 아닌 것은 경로가 아니다. 가리는 자리는 `ABSOLUTE_RE` 가 찾은 곳부터다."""
    return isinstance(token, str) and ABSOLUTE_RE.search(token) is not None


def redact(text: str) -> str:
    """올리기 실패 사유에서 원격 주소(`://` 가 든 낱말 · `이름@호스트:경로`)와 절대경로(`looks_absolute` — 찾은 곳부터 낱말 끝까지)를 가린다."""
    out = []
    for tok in re.split(r"""(\s+|['"])""", text):
        if tok and not tok.isspace() and tok not in ("'", '"'):
            if "://" in tok or re.fullmatch(r"[^\s@/:]+@[^\s/:]+:\S*", tok):
                tok = "<원격>"
            elif looks_absolute(tok):
                tok = tok[:ABSOLUTE_RE.search(tok).start()] + "<경로>"
        out.append(tok)
    return "".join(out)


def machine_pattern() -> Optional[re.Pattern]:
    """이 기계의 이름(온 이름 · 첫 점 앞 이름, 세 글자 이상)을 낱말로 찾는 정규식. 쓸 이름이 없으면 None."""
    full = socket.gethostname().strip()
    names = []
    for cand in (full, full.split(".", 1)[0]):   # 온 이름이 먼저다 — 짧은 이름이 온 이름을 가로채지 않게
        if len(cand) >= 3 and cand not in names:
            names.append(cand)
    if not names:
        return None
    alts = "|".join(re.escape(n) for n in names)
    return re.compile(r"(?<![A-Za-z0-9])(?:%s)(?![A-Za-z0-9])" % alts, re.IGNORECASE)


# ── 시각 ─────────────────────────────────────────────────────────────────────

def stamp(now: Optional[datetime.datetime] = None) -> str:
    """`YYYY-MM-DD HH:MM ±HHMM`. 시간대 없는 값은 ValueError."""
    if now is None:
        now = datetime.datetime.now().astimezone()
    if now.utcoffset() is None:
        raise ValueError("시간대 없는 시각은 적지 않는다")
    return now.strftime("%Y-%m-%d %H:%M %z")


def parse_stamp(text) -> Optional[datetime.datetime]:
    """꼴(STAMP_RE 전체)이 맞고 달력 · 시계에 있는 값이면 시간대 있는 시각, 아니면 None — 예외를 내지 않는다."""
    if not isinstance(text, str) or cs.STAMP_RE.fullmatch(text) is None:
        return None
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d %H:%M %z")
    except (ValueError, OverflowError):
        return None


# ── 쓸 수 있는지 ─────────────────────────────────────────────────────────────

def _default_commit(root) -> Optional[str]:
    return branch_tip.resolve(root, roadmap_model.DEFAULT_REF)


def _origin_exists(root) -> Optional[bool]:
    rc, _o, _e = git(root, "config", "--get", "remote.origin.url")
    if rc == 0:
        return True
    return False if rc == 1 else None


def branch_rule(root) -> tuple:
    """("없음", None) · ("규칙", 컴파일한 정규식) · ("읽지 못함", 사유 한 줄) — 기본 브랜치 판의 브랜치 규칙 문서."""
    commit = _default_commit(root)
    if commit is None:
        origin = _origin_exists(root)
        if origin is False:
            return "없음", None   # 올릴 곳이 없어 로컬에만 쓴다
        return "읽지 못함", "기본 브랜치(origin/HEAD)를 모른다 — git remote set-head origin --auto"
    rc, out, _e = _run(root, "ls-tree", "--full-tree", "-z", commit, "--", repo_defaults.BRANCH_RULE_FILE)
    entry = out.split(b"\0")[0].decode("utf-8", "replace")
    if rc != 0:
        return "읽지 못함", "기본 브랜치의 %s 목록을 읽지 못했다" % repo_defaults.BRANCH_RULE_FILE
    if not entry:
        return "없음", None
    sha = entry.split("\t", 1)[0].split(" ")[-1]
    rc, blob, _e = _run(root, "cat-file", "blob", sha)
    if rc != 0:
        return "읽지 못함", "기본 브랜치의 %s 를 읽지 못했다" % repo_defaults.BRANCH_RULE_FILE
    try:
        content = blob.decode("utf-8")
    except UnicodeDecodeError:
        return "읽지 못함", "%s 가 UTF-8 글이 아니다" % repo_defaults.BRANCH_RULE_FILE
    match = re.search(r"```regex\n(.+?)\n```", content)   # 첫 regex 블록을 꺼낸다 — 이름에 맞추는 것은 부르는 쪽이다
    if not match or not match.group(1).strip():
        return "읽지 못함", "%s 에 쓸 수 있는 regex 블록이 없다" % repo_defaults.BRANCH_RULE_FILE
    try:
        return "규칙", re.compile(match.group(1).strip())
    except re.error as exc:
        return "읽지 못함", "%s 의 regex 를 컴파일하지 못했다(%s)" % (repo_defaults.BRANCH_RULE_FILE, exc)


def _first_line(text) -> str:
    return (str(text).strip().splitlines() or [""])[0]


def _settings_file_exists(root) -> bool:
    if os.path.lexists(os.path.join(str(root), repo_defaults.SETTINGS_FILE)):
        return True
    rc, _o, _e = git(root, "cat-file", "-e", "HEAD:" + repo_defaults.SETTINGS_FILE)
    return rc == 0


def _settings_verdict(root) -> Optional[str]:
    """설정 단계 — 쓸 수 있으면 None, 아니면 알릴 줄."""
    try:
        result = repo_defaults.resolve(str(root))
    except repo_defaults.SettingsError as exc:
        return "%s — %s" % (SETTINGS_UNREADABLE, _first_line(exc))
    except Exception as exc:   # 설정 읽기의 어떤 예외도 닫는 쪽이다
        return "%s — %s: %s" % (SETTINGS_UNREADABLE, type(exc).__name__, _first_line(exc))
    if result["errors"]:
        return "%s — %s" % (SETTINGS_UNREADABLE, _first_line(result["errors"][0]))
    if result["sources"].get("state_branch") == repo_defaults._no_ref_label and _settings_file_exists(root):
        why = result["notices"][0] if result["notices"] else "기본 브랜치를 알 수 없어 설정 파일을 읽지 못했다"
        return "%s — %s" % (SETTINGS_UNREADABLE, _first_line(why))
    if result["values"].get("state_branch") == repo_defaults.STATE_BRANCH_OFF:
        return OFF_NOTE
    if not repo_defaults.state_branch_on(result["values"]):
        return "%s — state_branch 값을 알 수 없다" % SETTINGS_UNREADABLE
    return None


def availability(root, roadmap_rel: str) -> Optional[str]:
    """쓸 수 있으면 None, 아니면 알릴 줄 하나. 예외를 던지지 않는다."""
    try:
        why = _settings_verdict(root)
        if why:
            return why
        name = roadmap_name(roadmap_rel)
        if not name_ok(name):
            return ("로드맵 폴더 이름 %s 은 상태 브랜치 이름으로 쓸 수 없다 — 소문자 · 숫자 · 하이픈 · 점만 받고, "
                    "`..` 를 담거나 `.lock` · `.` 으로 끝나면 안 된다" % name)
        kind, value = branch_rule(root)
        if kind == "읽지 못함":
            return "%s — %s — 규칙 문서를 고치거나 state_branch 를 끈다" % (RULE_UNREADABLE, value)
        if kind == "규칙" and not value.match(branch_of(name)):
            return RULE_REFUSES
        return None
    except BranchError as exc:
        return str(exc)
    except Exception as exc:   # 판정하지 못하면 쓰지 않는다
        return "%s — %s: %s" % (SETTINGS_UNREADABLE, type(exc).__name__, _first_line(exc))


# ── 읽기 ─────────────────────────────────────────────────────────────────────

def local_tip(root, name: str) -> Optional[str]:
    return branch_tip.resolve(root, ref_of(name))


def tracked_tip(root, name: str) -> Optional[str]:
    """받아 둔 origin 추적 ref 의 상태 브랜치 끝 — 없거나 읽지 못하면 None. 네트워크를 쓰지 않는다."""
    return branch_tip.resolve(root, TRACKING_PREFIX + branch_of(name))


def seen_tip(root, name: str) -> tuple:
    """(읽을 끝, 사유). 로컬과 origin 추적 ref 가운데 앞선 쪽 끝을 읽는다 — 갈라졌을 때만 (None, 사유)."""
    try:
        tip, _note = branch_tip.tip(root, branch_of(name))   # 한쪽이 앞선 것은 읽지 않을 이유가 아니다
    except branch_tip.TipError as exc:
        return None, exc.args[0]   # 글이 든 `cause` 를 잃지 않게 그대로
    return tip, None


def _state_tails(root) -> Optional[tuple]:
    """(꼴이 맞는 꼬리들, 꼴 밖이라 버린 꼬리들) — 로컬과 origin 추적 ref 의 `conductor/` 브랜치. 두 쪽의 같은 꼬리는 한 번이다.
    목록을 읽지 못하면 None — 없는 것과 다르다."""
    rc, out, _e = git(root, "for-each-ref", "--format=%(refname)", "refs/heads/" + STATE_BRANCH_PREFIX,
                      "refs/remotes/origin/" + STATE_BRANCH_PREFIX)
    if rc != 0:
        return None
    good, bad = set(), set()
    for line in out.splitlines():
        for head in ("refs/heads/" + STATE_BRANCH_PREFIX, "refs/remotes/origin/" + STATE_BRANCH_PREFIX):
            if line.startswith(head):
                tail = line[len(head):]
                (good if name_ok(tail) else bad).add(tail)   # 남이 올린 꼬리는 꼴 밖이면 내지 않는다
    return good, bad


def state_names(root) -> list:
    """로컬이나 origin 추적 ref 에 `conductor/` 브랜치가 있는 이름들(정렬). 목록을 읽지 못하면 빈 목록이다."""
    tails = _state_tails(root)
    return sorted(tails[0]) if tails is not None else []


def bad_state_names(root) -> Optional[int]:
    """`state_names` 가 꼴 밖이라 버린 꼬리의 수. 목록을 읽지 못하면 None."""
    tails = _state_tails(root)
    return None if tails is None else len(tails[1])


def read(root, commit: str, path: str) -> Optional[str]:
    rc, out, _e = git(root, "cat-file", "blob", "%s:%s" % (commit, path))
    return out if rc == 0 else None


def names(root, commit: str, prefix: str) -> list:
    """[(mode, 경로)] — 그 폴더 아래 전부. 폴더가 없으면 빈 목록."""
    rc, out, _e = git(root, "ls-tree", "--full-tree", "-r", "-z", commit, "--", prefix)
    if rc != 0:
        return []
    found = []
    for entry in (e for e in out.split("\0") if e):
        meta, _tab, path = entry.partition("\t")
        found.append((meta.split(" ")[0], path))
    return found


def roadmap_paths(root) -> dict:
    """기본 브랜치의 로드맵 전부(끝난 것도)의 {폴더 이름: 로드맵 경로}. 읽지 못한 후보도 든다(끝난 것으로 치지 않으려고).
    상태 계산을 부르지 않는다. 기본 브랜치를 모르면 BranchError(3)."""
    commit = _default_commit(root)
    if commit is None:
        origin = _origin_exists(root)
        raise BranchError(3, roadmap_model.NO_ORIGIN if origin is False else roadmap_model.NO_DEFAULT)
    folder = _roadmaps_dir(root)
    rc, out, err = _run(root, "ls-tree", "--full-tree", "-r", "-z", commit, "--", folder)
    if rc != 0:
        raise BranchError(3, "기본 브랜치의 로드맵 목록을 읽지 못했다: %s" % _first_line(err.decode("utf-8", "replace")))
    entries = roadmap_model.tree_entries(out, folder)

    def cat(sha):
        c_rc, c_out, _c_err = _run(root, "cat-file", "blob", sha)
        return c_rc, c_out
    found, unchecked = roadmap_model.find_roadmaps(list(entries), roadmap_model.blob_reader(entries, cat, set()), folder)
    table = {}
    for path in found + [p for p, _why in unchecked]:
        try:
            table.setdefault(roadmap_name(path), path)
        except BranchError:
            continue
    return table


class Roadmap(NamedTuple):
    name: str
    path: str
    report: Optional[dict]
    why: Optional[str]
    unfinished: bool


def roadmaps(root) -> list:
    """roadmap_paths 의 로드맵마다 `roadmap_status.py --json` 을 하위 프로세스로 불러 채운다(이름순)."""
    rows = []
    for name, path in sorted(roadmap_paths(root).items()):
        p = subprocess.run([sys.executable, str(HERE / "roadmap_status.py"), "--json", path], cwd=str(root),
                           capture_output=True, encoding="utf-8", errors="replace")
        report, why = None, _NO_STATUS % p.returncode
        try:
            rep = json.loads(p.stdout)
            blocks = rep.get("blocks") or []
            if any(b.get("stage") for b in blocks):
                report, why = rep, None
            else:
                reasons = list(rep.get("unknown_reasons") or []) + list(rep.get("format_errors") or [])
                why = _first_line(reasons[0]) if reasons else "단계가 하나도 나오지 않았다"
        except (ValueError, AttributeError):
            pass
        unfinished = report is None or any(b.get("stage") not in DONE_STAGES for b in report["blocks"])
        rows.append(Roadmap(name, path, report, why, unfinished))
    return rows


# ── 쓰기 ─────────────────────────────────────────────────────────────────────

class Base(NamedTuple):
    commit: Optional[str]
    read: Callable[[str], Optional[str]]
    names: Callable[[str], list]


class Result(NamedTuple):
    commit: Optional[str]
    pushed: bool
    onto: Optional[str]
    notes: tuple
    made: tuple = ()   # 이 부름 안에서 `_build_commit` 이 만든 커밋(차례대로) — 받아 온 남의 끝은 담지 않는다


def _base(root, commit: Optional[str]) -> Base:
    if commit is None:
        return Base(None, lambda path: None, lambda prefix: [])
    return Base(commit, lambda path: read(root, commit, path), lambda prefix: names(root, commit, prefix))


def _need_marker(root, roadmap_rel: str, session: str) -> None:
    """지휘 표지를 쥔 세션만 쓴다. 아니면 BranchError(5)."""
    try:
        d = cs.machine_dir(state_path.state_root(str(root)), roadmap_rel)
    except cs.MachineError as exc:   # 표지를 설정보다 먼저 본다 — 로드맵 경로 꼴이 틀린 것은 사용법 오류다
        raise BranchError(2, str(exc))
    owner = cs.holder(d)
    if owner is None:
        raise BranchError(5, "이 로드맵의 지휘 표지를 잡지 않았다 — 리더 세션만 상태 브랜치에 쓴다")
    if owner != session:
        raise BranchError(5, "다른 세션(%s)이 이 로드맵을 지휘하고 있다 — 그 세션만 상태 브랜치에 쓴다" % visible(owner[:8]))


def _check_paths(team: team_layout.Team, changes: dict) -> None:
    """낸 경로가 모두 로드맵 폴더 아래의 보통 경로인지 — 아니면 아무것도 쓰기 전에 BranchError(3)."""
    for path, text in changes.items():
        parts = path.split("/") if isinstance(path, str) else []
        if (not isinstance(path, str) or not path.startswith(team.dir + "/") or "\0" in path
                or any(p in ("", ".", "..", ".git") for p in parts) or not (text is None or isinstance(text, str))):
            raise BranchError(3, "상태 브랜치에는 로드맵 폴더 아래만 쓴다: %s" % visible(str(path)))


def _git_fail(err: str, what: str) -> BranchError:
    return BranchError(3, "%s: %s" % (what, visible(_first_line(err))))


def _toplevel(root) -> str:
    """레포(작업 트리) 뿌리 — cwd 기준으로 경로를 읽는 git 호출(`update-index --force-remove`)을 뿌리에서 부르려고."""
    rc, out, err = git(root, "rev-parse", "--show-toplevel")
    top = out.rstrip("\n")
    if rc != 0 or not top:
        raise _git_fail(err, "레포 뿌리를 찾지 못했다")
    return top


_MADE = set()   # 이 프로세스의 `_build_commit` 이 만든 커밋


def made_here() -> frozenset:
    """이 프로세스가 만든 커밋 해시들. 커밋 글은 세션 앞 8자만 싣고 남이 베낄 수 있어 내 커밋을 가르지 못한다."""
    return frozenset(_MADE)


def _build_commit(root, tip: Optional[str], changes: dict, message: str, force: bool) -> Optional[str]:
    """임시 index 위에서 커밋 하나를 만든다. 트리가 끝의 트리와 같으면(force 가 아닐 때) None.
    경로는 레포 뿌리 기준이다 — `--root` 가 하위 폴더여도 지우기는 뿌리에서 부른다(`--cacheinfo` 는 cwd 를 타지 않는다)."""
    tmp = tempfile.mkdtemp(prefix="conductor-index-")
    try:
        env = {"GIT_INDEX_FILE": os.path.join(tmp, "index")}
        top = _toplevel(root) if any(text is None for text in changes.values()) else None
        if tip:
            rc, _o, err = git(root, "read-tree", tip, env=env)
            if rc:
                raise _git_fail(err, "상태 브랜치의 트리를 읽지 못했다")
        for path, text in sorted(changes.items()):
            if text is None:
                rc, _o, err = git(top, "update-index", "--force-remove", "--", path, env=env)
            else:
                rc, blob, err = git(root, "hash-object", "-w", "--stdin", env=env, data=text)
                if rc == 0:
                    rc, _o, err = git(root, "update-index", "--add", "--cacheinfo",
                                      "100644,%s,%s" % (blob.strip(), path), env=env)
            if rc:
                raise _git_fail(err, "상태 브랜치에 쓸 글을 만들지 못했다")
        rc, tree, err = git(root, "write-tree", env=env)
        if rc:
            raise _git_fail(err, "상태 브랜치의 트리를 만들지 못했다")
        tree = tree.strip()
        if tip and not force:
            rc, old, _e = git(root, "rev-parse", tip + "^{tree}")
            if rc == 0 and old.strip() == tree:
                return None
        args = ["commit-tree", tree, "-m", message] + (["-p", tip] if tip else [])
        rc, commit, err = git(root, *args)
        if rc:
            raise BranchError(3, "커밋을 만들지 못했다 — git 이름이 없다. git config user.name · user.email 을 정한다: %s"
                              % visible(_first_line(err)))
        _MADE.add(commit.strip())
        return commit.strip()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ── 올리기 ───────────────────────────────────────────────────────────────────

def push_outcome(rc: int, porcelain: str) -> str:
    """`git push --porcelain` 의 결과 — "ok" · "behind"(원격이 앞섰다 — 받아 와 다시 만든다) · "failed".
    탭으로 가른 첫 칸이 `!` 이고 셋째 칸이 `[rejected]` 로 시작하는 줄이 있을 때만 behind 다(`[remote rejected]` 는 failed)."""
    if rc == 0:
        return "ok"
    for line in porcelain.splitlines():
        cells = line.split("\t")
        if len(cells) >= 3 and cells[0] == "!" and cells[2].startswith("[rejected]"):
            return "behind"
    return "failed"


def _net_reason(out: str, err: str) -> str:
    """원격에 닿지 못한 · 올리지 못한 사유 한 줄 — porcelain 의 거절 칸, 없으면 git 이 낸 첫 의미 있는 줄, 그것도 없으면 그렇다고 적는다. 원격 주소 · 절대경로는 가린다."""
    for line in out.splitlines():
        cells = line.split("\t")
        if len(cells) >= 3 and cells[0] == "!":
            return visible(redact(cells[2].strip()))
    for line in err.splitlines():
        line = line.strip()
        if line and not line.startswith("error: failed to push some refs"):
            return visible(redact(line))
    return "git 이 사유를 내지 않았다"


def _push(root, name: str) -> tuple:
    """(판정, 사유) — origin 의 같은 이름으로 덮어쓰기 없이 올린다."""
    ref = ref_of(name)
    rc, out, err = git(root, "push", "--porcelain", "origin", "%s:%s" % (ref, ref), timeout=NET_TIMEOUT)
    verdict = push_outcome(rc, out)
    return verdict, (None if verdict == "ok" else _net_reason(out, err))


def _fetch(root, name: str) -> tuple:
    """(원격 끝 | None, 사유 | None) — fetch_state 의 바닥. 사유는 가린 한 줄."""
    track = TRACKING_PREFIX + branch_of(name)
    rc, _o, err = git(root, "fetch", "--quiet", "--no-tags", "origin", "+%s:%s" % (ref_of(name), track), timeout=NET_TIMEOUT)
    if rc != 0:
        return None, _net_reason("", err)
    tip = branch_tip.resolve(root, track)
    return tip, (None if tip else "받아 온 원격 추적 ref 를 읽지 못했다")


def fetch_state(root, name: str) -> Optional[str]:
    """origin 의 상태 브랜치를 명시 refspec 으로 원격 추적 ref 에 받아 와 그 끝을 돌려준다(받아 오기 설정에 기대지 않는다).
    로컬 브랜치 ref 는 건드리지 않는다. 실패면 None."""
    return _fetch(root, name)[0]


def _commit_stamp(root, commit: str) -> str:
    """그 커밋의 committer 때를 `stamp` 꼴로 — 그 커밋을 만든 기계의 시간대 그대로. 남이 만든 커밋이라
    시간대가 범위 밖이거나 때가 달력 밖이면 STAMP_UNKNOWN — 예외를 내지 않는다(이미 옮긴 ref 를 올리기 전에 죽지 않게)."""
    rc, body, _e = git(root, "cat-file", "commit", commit)
    for line in body.split("\n\n", 1)[0].splitlines() if rc == 0 else ():
        m = re.fullmatch(r"committer .* ([0-9]{1,20}) ([+-])([0-9]{2})([0-9]{2})", line)
        if m:
            hours, minutes = int(m.group(3)), int(m.group(4))
            if hours > 23 or minutes > 59:
                return STAMP_UNKNOWN
            delta = datetime.timedelta(hours=hours, minutes=minutes)
            try:
                zone = datetime.timezone(delta if m.group(2) == "+" else -delta)
                return stamp(datetime.datetime.fromtimestamp(int(m.group(1)), zone))
            except (ValueError, OverflowError, OSError):
                return STAMP_UNKNOWN
    return STAMP_UNKNOWN


def _commits_between(root, remote: str, local: str) -> list:
    """remote..local 의 커밋들(오래된 것부터)."""
    rc, out, err = git(root, "rev-list", "--reverse", "%s..%s" % (remote, local))
    if rc != 0:
        raise _git_fail(err, "올리지 못한 로컬 커밋을 셀 수 없다")
    return out.split()


def _changed(root, parent: Optional[str], commit: str) -> list:
    """[(상태 글자, 경로)] — 그 커밋이 첫 부모에 견줘 바꾼 파일. 뿌리 커밋이면 빈 트리에 견준다."""
    pair = (parent, commit) if parent else ("--root", commit)
    rc, out, err = git(root, "diff-tree", "-r", "--no-commit-id", "--name-status", "-z", *pair)
    if rc != 0:
        raise _git_fail(err, "커밋 %s 의 고침을 읽지 못했다" % commit[:8])
    cells = [c for c in out.split("\0") if c]
    return list(zip(cells[0::2], cells[1::2]))


def _lines(text: Optional[str]) -> list:
    return text.splitlines() if text else []


def _line_edit(before: Optional[str], after: Optional[str], onto: Optional[str], once: bool = False) -> Optional[str]:
    """줄 파일의 같은 고침 — before→after 가 뺀 줄을 onto 의 앞에서부터 그 수만큼 빼고(없으면 지나간다)
    더한 줄을 그 수만큼 끝에 붙인다(다중집합). `once` 면 이미 있는 줄은 더하지 않는다. 바뀐 것이 없으면 onto 그대로."""
    a, b = _lines(before), _lines(after)
    removed, added = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("replace", "delete"):
            removed.extend(a[i1:i2])
        if tag in ("replace", "insert"):
            added.extend(b[j1:j2])
    lines = _lines(onto)
    for line in removed:
        if line in lines:
            lines.remove(line)
    if once:
        added = [line for line in dict.fromkeys(added) if line not in lines]
    lines.extend(added)
    if not removed and not added:
        return onto
    return "".join(line + "\n" for line in lines)


def _first_parent(body: str) -> Optional[str]:
    for line in body.split("\n\n", 1)[0].splitlines():
        if line.startswith("parent "):
            return line[len("parent "):].strip()
    return None


def _replay(root, team: team_layout.Team, commit: str, onto: str, built: list, own: frozenset) -> str:
    """올리지 못한 로컬 커밋 하나를 onto 위에 다시 얹는다(J4). 새 끝을 돌려준다 — 바뀐 것이 없으면 onto.
    새 커밋은 원본이 내 것(`own` — 쓰기 시작 때의 `씀` · 또는 이번 부름의 `built`)일 때만 `built` 에 더한다 — 로컬에 든
    남의 커밋을 다시 얹은 커밋은 적지 않아 남의 고침으로 남는다(B3)."""
    rc, body, err = git(root, "cat-file", "commit", commit)
    if rc != 0:
        raise _git_fail(err, "다시 얹을 커밋을 읽지 못했다")
    message = body.split("\n\n", 1)[1].rstrip("\n") if "\n\n" in body else ""
    parent = _first_parent(body)
    changes = {}
    changed, pair = _changed(root, parent, commit), rules_copy.rules_paths(team)
    if any(path in pair for _status, path in changed):   # 규칙 사본과 그 출발 기록은 한 번에 정한다
        old = (rules_copy.copy_text(root, onto, team, rules_copy.ONTO), read(root, onto, pair[1]))
        new = rules_copy.replayed(root, team, parent, commit, *old, message=message)
        changes.update({path: text for path, was, text in zip(pair, old, new) if text != was})

    def now(path):
        return changes[path] if path in changes else read(root, onto, path)
    for status, path in changed:
        if path == team.status or path in pair:
            continue   # STATUS 는 계산물 — 이번 쓰기나 다음 sync 가 다시 계산한다
        if status.startswith("D"):
            if now(path) is not None:
                changes[path] = None
            continue
        text = read(root, commit, path)
        before = read(root, parent, path) if parent else None
        merged = _line_edit(before, text, now(path))
        if merged != now(path):
            changes[path] = merged
    if not changes:
        return onto
    _check_paths(team, changes)
    new = _build_commit(root, onto, changes, message, False)
    if commit in own or commit in built:
        _note_built(built, new)
    return new or onto


def _remake(root, team: team_layout.Team, edit, message: str, mine: Optional[str], built: list, own: frozenset,
            before: Optional[str], remote: str, local: str) -> tuple:
    """(이번 쓰기를 얹을 끝, 이번 쓰기의 새 커밋 | None) — 원격 끝 위에 올리지 못한 앞 커밋들을 다시 얹고 이번 쓰기를 다시 만든다.
    새 끝을 로컬 ref 에 두는 것은 부르는 쪽이다. `edit` 가 던지면 이번 쓰기를 `before` 로 되돌린다."""
    new = remote
    pending = _commits_between(root, remote, local)
    for commit in pending:
        _refuse_merge(root, commit)   # 하나라도 머지 커밋이면 하나도 다시 얹지 않는다
    for commit in pending:
        if commit != mine:   # 이번 쓰기가 가장 최근에 만든 커밋은 다시 얹지 않고 새 끝에서 다시 만든다
            new = _replay(root, team, commit, new, built, own)
    try:
        changes = edit(_base(root, new)) if edit else None
    except Exception as exc:
        undone = _undo_write(root, team.name, before, mine, built)
        if mine and (isinstance(exc, BranchError) or not undone):   # 되돌리지 못했으면 무엇이 던졌든 남은 커밋을 말한다
            raise _told(exc, "" if undone else _left_told(root, team.name, mine, UNDO_LEFT)) from exc
        raise
    made = None
    if changes:
        _check_paths(team, changes)
        made = _build_commit(root, new, changes, message, False)
        _note_built(built, made)
    return new, made


def _publish(root, team: team_layout.Team, edit, message: str, mine: Optional[str], built: list, own: frozenset,
             before: Optional[str]) -> Result:
    """방금 로컬에 쓴 커밋(mine — 새로 쓴 것 없이 로컬 끝만 올릴 때는 None)을 올린다.
    원격이 앞섰으면 받아 와 원격 끝 위에 올리지 못한 앞 커밋들을 다시 얹고
    이번 쓰기를 그 새 끝에서 다시 만들어 올린다 — 세 번까지. 올라간 커밋은 고치지 않고 덮어 올리지 않는다.
    새로 만든 커밋만 `built` 에 더한다 — 원격 끝 · 다시 얹기가 바뀐 것 없이 돌려준 끝은 더하지 않는다.
    `before` 는 이번 쓰기의 커밋을 얹은 끝이다 — 처음에는 쓰기 전 끝, 다시 만들어 ref 를 옮긴 뒤에는 앞 커밋들을 다시 얹은 끝이다.
    다시 만드는 `edit` 가 던지면 로컬 ref 를 그 끝으로 되돌리고 다시 던진다 — 이번 쓰기의 고침은 남지 않는다. 받아 온 원격 끝과
    그 위에 다시 얹은 앞 커밋들(그 사이 끼어든 다른 쓰기도)은 남을 수 있다 — 원래 로컬에 있던 고침이다.
    이번 쓰기의 커밋을 로컬에 둔 채 다시 만들기가 실패하면 BranchError 로 바꾸고 그 글 뒤에 남은 커밋을 적는다(종료 코드는 같다 · 글이 이미 말했으면 덧붙이지 않는다)."""
    name = team.name
    if _origin_exists(root) is not True:
        return Result(mine, False, None, (NO_ORIGIN,))
    verdict, why = _push(root, name)
    if verdict == "ok":
        return Result(mine, True, None, ())
    if verdict == "failed":
        return Result(mine, False, None, ("%s — %s" % (NOT_PUSHED, why),))
    for _attempt in range(REMAKE_ATTEMPTS):
        local = local_tip(root, name)
        remote = fetch_state(root, name)
        if remote is None or local is None:
            return Result(local, False, None, (NOT_PUSHED + " — 원격의 상태 브랜치를 받아 오지 못했다",))
        try:
            base, made = _remake(root, team, edit, message, mine, built, own, before, remote, local)
        except Exception as exc:   # 디스크의 OSError 도 — 남은 커밋을 말하지 않고 지나가지 않는다
            if not mine or getattr(exc, "told", False):
                raise
            if not isinstance(exc, BranchError) and _reaches(root, local_tip(root, name), mine) is False:   # `_remake` 가 이미 되돌렸다
                raise
            raise _told(exc, _left_told(root, name, mine, WRITE_LEFT)) from exc
        target = made or base
        rc, _o, _e = git(root, "update-ref", ref_of(name), target, local)
        if rc != 0:
            continue   # 그 사이 로컬 끝이 바뀌었다 — 처음부터(한 번으로 센다)
        mine, before = made, base
        elsewhere = ELSEWHERE % (remote[:8], _commit_stamp(root, remote))
        verdict, why = _push(root, name)
        if verdict == "ok":
            return Result(target, True, remote, (elsewhere,))
        if verdict == "failed":
            return Result(target, False, remote, (elsewhere, "%s — %s" % (NOT_PUSHED, why)))
    raise BranchError(1, REMAKE_GAVE_UP)


def _undo_write(root, name: str, before: Optional[str], mine: Optional[str], built: list) -> bool:
    """되돌렸으면 참. 로컬 끝이 이번 쓰기가 만든 커밋(`mine`)일 때만 로컬 ref 를 그 커밋을 얹은 끝(`before`)으로 되돌린다 —
    다른 쓰기가 그 위에 얹었으면 건드리지 않는다(함께 빠진다). 되돌렸으면 `built` 에서 되돌린 끝의 이력에 없는 커밋을 뺀다 — 이번 쓰기의
    커밋과 버려진 다시 얹기다. 이력에 남은 다시 얹은 커밋은 두어 `씀` 으로 적히게 한다(견주지 못한 것도 둔다)."""
    if before is None or mine is None:
        return False
    rc, _o, _e = git(root, "update-ref", ref_of(name), before, mine)
    if rc == 0:
        built[:] = [commit for commit in built if _reaches(root, before, commit) is not False]
    return rc == 0


def _reaches(root, tip: str, commit: str) -> Optional[bool]:
    """`commit` 이 `tip` 의 이력에 있는가(같은 커밋도 참). 견주지 못하면 None."""
    rc, out, _e = git(root, "rev-list", "-1", "%s..%s" % (tip, commit))
    return not out.strip() if rc == 0 else None


def _told(exc: Exception, left: str) -> BranchError:
    """실패의 글 뒤에 `left` 를 붙인 BranchError — 종료 코드가 없는 예외는 3 이다."""
    why = str(exc) if hasattr(exc, "rc") else visible("%s: %s" % (type(exc).__name__, exc))
    return BranchError(getattr(exc, "rc", 3), why + left, told=True)


def _left_told(root, name: str, mine: str, left: str) -> str:
    """이번 쓰기의 커밋이 남은 것을 거절 글 뒤에 적는 글 — `left` 는 지금 로컬 끝의 이력에 있을 때만 쓴다(다른 쓰기가 그 사이 다시 얹어 올렸을 수 있다)."""
    now = local_tip(root, name)
    return (left if now and _reaches(root, now, mine) else UNDO_UNKNOWN) % mine[:8]


def _refuse_merge(root, commit: str) -> None:
    """부모가 둘 이상인 커밋이면 BranchError(3) — 스크립트는 부모 하나인 커밋만 만든다. 다시 얹기는 첫 부모에 견주므로 머지를 조용히 편다."""
    rc, body, err = git(root, "cat-file", "commit", commit)
    if rc != 0:
        raise _git_fail(err, "다시 얹을 커밋을 읽지 못했다")
    if sum(1 for line in body.split("\n\n", 1)[0].splitlines() if line.startswith("parent ")) >= 2:
        raise BranchError(3, HAND_MERGE % commit[:8])


def _note_built(built: list, commit: Optional[str]) -> None:
    """`_build_commit` 이 낸 커밋을 차례대로 적는다 — None(바뀐 것 없음)과 이미 적은 커밋은 적지 않는다."""
    if commit is not None and commit not in built:
        built.append(commit)


def record_own(root, roadmap_rel: str, session: str, commits: list) -> tuple:
    """기계 상태 `확인한 끝` 절에 이 기계가 만든 커밋을 `씀` 줄로 더한다(차례대로 · 이미 `씀` 으로 적힌 끝은 건너뛴다).
    표지 확인은 부르는 쪽이 이미 했다. 빈 목록이면 아무것도 하지 않는다. 알릴 줄들을 돌려준다 — 다시 쓰며 옛 `## 레포 설정`
    절을 지웠으면 `cs.OLD_REPO_SETTINGS_DROPPED`(원장 쓰기와 같은 알림 · 부르는 쪽이 사람에게 낸다)."""
    if not commits:
        return ()
    path = cs.machine_path(state_path.state_root(str(root)), roadmap_rel)
    with cs.locked(path.parent):
        old_settings = cs.has_old_repo_settings(path)   # 다시 쓰면 옛 절이 사라진다 — 조용히 버리지 않는다
        data = cs.load(path, roadmap_rel)
        have = [r["끝"] for r in data[cs.TRUST] if r["까닭"] == cs.TRUST_WHY[1]]
        when = stamp()
        for commit in commits:
            if commit not in have:
                data[cs.TRUST].append({"끝": commit, "까닭": cs.TRUST_WHY[1], "때": when, "세션": session})
                have.append(commit)
        cs.save(path, roadmap_rel, data, session)
    return (cs.OLD_REPO_SETTINGS_DROPPED,) if old_settings else ()


def _write_floor(root, roadmap_rel: str, session: str, edit, what: str, creating: bool, publish: bool = True) -> Result:
    """쓰기 · 올리기의 바닥. 이 부름이 만든 커밋은 끝나는 길이 무엇이든(예외여도) 기계 상태에 `씀` 으로 한 번 적고 `Result.made` 에 싣는다.
    표지(5) → 쓸 수 있는지(설정 오류면 알리고 0) → 로드맵 폴더 차례로 본다."""
    _need_marker(root, roadmap_rel, session)
    why = availability(root, roadmap_rel)
    if why:
        return Result(None, False, None, (why,))
    team = team_of(root, roadmap_rel)
    own = _own_commits(root, roadmap_rel)
    built, finished, told = [], False, ()
    try:
        res = _write_attempts(root, team, session, edit, what, creating, publish, built, own)
        finished = True
    finally:
        try:
            told = record_own(root, roadmap_rel, session, built)
        except Exception as exc:
            if finished:   # 도는 예외가 있으면 그것이 이긴다 — 기록 실패로 가리지 않는다
                raise BranchError(3, "만든 커밋을 기계 상태에 적지 못했다 — %s: %s" % (type(exc).__name__, visible(_first_line(exc))))
        if not finished:   # 예외가 결과를 대신한다 — 알림은 여기서 낸다
            for line in told:
                print("[spec-distill] " + line, file=sys.stderr)
    return res._replace(notes=res.notes + told, made=tuple(built))


def _own_commits(root, roadmap_rel: str) -> frozenset:
    """기계 상태 `확인한 끝` 절의 `씀` 끝들. 읽지 못하면 빈 집합 — 닫는 쪽(다시 얹은 커밋을 내 것으로 적지 않는다)."""
    try:
        data = cs.load(cs.machine_path(state_path.state_root(str(root)), roadmap_rel), roadmap_rel)
        return frozenset(r["끝"] for r in data[cs.TRUST] if r["까닭"] == cs.TRUST_WHY[1])
    except Exception:
        return frozenset()


def _write_attempts(root, team: team_layout.Team, session: str, edit, what: str, creating: bool, publish: bool, built: list,
                    own: frozenset) -> Result:
    name = team.name
    tip = local_tip(root, name)
    if tip is None and not creating:
        raise BranchError(1, "상태 브랜치가 없다 — 먼저 ensure 를 돌린다")
    message = MESSAGE % (" ".join(what.split()), session[:8])
    if edit is None and not creating:   # 새로 쓸 것 없이 로컬 끝만 올린다(`push_local`)
        return _publish(root, team, None, message, None, built, own, None)
    for _attempt in range(WRITE_ATTEMPTS):
        changes = {} if creating else edit(_base(root, tip))
        if not changes and not creating:
            return Result(None, False, None, ())
        _check_paths(team, changes)
        commit = _build_commit(root, tip, changes, message, creating)
        if commit is None:
            return Result(None, False, None, ())
        _note_built(built, commit)
        rc, _o, err = git(root, "update-ref", ref_of(name), commit, tip or ZERO_OID)
        if rc == 0:
            if not publish:
                return Result(commit, False, None, ())
            return _publish(root, team, None if creating else edit, message, commit, built, own, tip)
        now = local_tip(root, name)
        if now == tip:   # 끝은 그대로인데 실패했다 — 이름 충돌 같은 일이다
            raise _git_fail(err, "상태 브랜치 ref 를 옮기지 못했다")
        if creating and now is not None:   # 만드는 사이 다른 쓰기가 만들었다 — 그 위에 얹지 않는다(있으면 아무것도 바꾸지 않는다)
            return Result(None, False, None, ("있다 — %s(%s)" % (branch_of(name), now[:8]),))
        tip = now
        if tip is None and not creating:
            raise BranchError(1, "상태 브랜치가 없다 — 먼저 ensure 를 돌린다")
    moving = "상태 브랜치 끝이 계속 바뀌어 %d 번 만에 쓰지 못했다" % WRITE_ATTEMPTS
    raise BranchError(3, branch_tip.Reason(moving + " — 잠시 뒤 다시 돈다", moving))


def write(root, roadmap_rel: str, session: str, edit: Callable[[Base], Optional[dict]], what: str) -> Result:
    """`edit` 가 돌려준 {경로: 글 | None} 을 커밋 하나로 쓰고 올린다(None 은 지움). 바뀐 것이 없으면 커밋하지 않는다.
    올리기가 거절되면 `edit` 를 받아 온 원격 끝에서 다시 부른다 — 시도마다 한 번."""
    return _write_floor(root, roadmap_rel, session, edit, what, False)


def push_local(root, roadmap_rel: str, session: str) -> Result:
    """새로 쓸 것 없이 로컬 끝만 올린다 — 앞선 올리기가 실패해 남은 커밋을 나른다. 거절되면 원격 끝 위에 다시 얹어 올리고
    `onto` 에 그 원격 끝을 싣는다. 다시 얹지 않았으면 `onto` 가 None 이다."""
    return _write_floor(root, roadmap_rel, session, None, "올림", False)


def _adopt(root, name: str) -> Result:
    """origin 의 같은 브랜치를 받아 와 로컬 ref 를 그 끝에 둔다. 받아 오지 못하면 아무것도 만들지 않고 BranchError(3) —
    원격에 있는 브랜치의 둘째 뿌리를 만들지 않는다(J6)."""
    remote, why = _fetch(root, name)
    if remote is None:
        raise BranchError(3, "원격에 상태 브랜치가 있는데 받아 오지 못했다 — 만들지 않았다: %s" % why)
    rc, _o, err = git(root, "update-ref", ref_of(name), remote, ZERO_OID)
    if rc != 0:
        now = local_tip(root, name)
        if now is None:
            raise _git_fail(err, "받아 온 상태 브랜치 ref 를 두지 못했다")
        return Result(None, False, None, ("있다 — %s(%s)" % (branch_of(name), now[:8]),))
    return Result(None, False, None, (ADOPTED % (branch_of(name), remote[:8]),))


class Adopted(NamedTuple):
    state: str     # 「받음」 · 「없음」 · 「받지 못함」 · 「모름」
    notes: tuple   # 알릴 줄들 — 받아 왔다는 줄이거나, 받지 못한 · 확인하지 못한 사유


def _on_remote(root, name: str) -> tuple:
    """(origin 에 그 상태 브랜치가 있는가, 사유) — 답을 얻지 못하면 (None, 가린 사유 한 줄)."""
    rc, _o, err = git(root, "ls-remote", "--exit-code", "origin", ref_of(name), timeout=NET_TIMEOUT)
    if rc in (0, 2):
        return rc == 0, None
    return None, _net_reason("", err)


def adopt_remote(root, roadmap_rel: str, session: str) -> Adopted:
    """로컬 상태 브랜치가 없으면 origin 에서 한 번 받아 본다 — 브랜치를 새로 만들지는 않는다. 있으면 네트워크를 쓰지 않고 「받음」.
    표지(5)를 먼저 본다. 「없음」 은 origin 이 없거나 원격이 없다고 답한 때다(옛 추적 ref 가 남아 있어도 같다).
    「받지 못함」 은 원격에 있거나 추적 ref 가 있는데 받아 오지 못한 때, 「모름」 은 있는지 확인하지 못한 때다."""
    _need_marker(root, roadmap_rel, session)
    name = team_of(root, roadmap_rel).name
    if local_tip(root, name) is not None:
        return Adopted("받음", ())
    origin = _origin_exists(root)
    if origin is None:
        there, why = None, "origin 원격이 있는지 알 수 없다"
    else:
        there, why = _on_remote(root, name) if origin else (False, None)
    if there is False:
        return Adopted("없음", ())
    if there:
        try:
            return Adopted("받음", _adopt(root, name).notes)
        except BranchError as exc:
            return Adopted("받지 못함", (str(exc),))
    tracked = tracked_tip(root, name)
    if tracked is not None:
        return Adopted("받지 못함", (NOT_FETCHED % (tracked[:8], why),))
    return Adopted("모름", (REMOTE_UNSEEN % why,))


def ensure(root, roadmap_rel: str, session: str) -> Result:
    """상태 브랜치가 로컬에 없으면 — origin 에 있으면 받아 오고, 없으면 코드 없는 뿌리 커밋으로 만들어 올린다.
    origin 에 닿지 못하면 로컬에만 만들고 「아직 안 올라옴」 을 낸다. 원격에 있는데 받아 오지 못하면 만들지 않고 BranchError(3).
    있으면 아무것도 바꾸지 않는다. 표지(5) → 쓸 수 있는지 → 로드맵 폴더 차례로 본다."""
    _need_marker(root, roadmap_rel, session)
    why = availability(root, roadmap_rel)
    if why:
        return Result(None, False, None, (why,))
    team = team_of(root, roadmap_rel)
    tip = local_tip(root, team.name)
    if tip is not None:
        return Result(None, False, None, ("있다 — %s(%s)" % (branch_of(team.name), tip[:8]),))
    if _default_commit(root) is not None and roadmap_rel not in roadmap_paths(root).values():
        raise BranchError(1, "로드맵이 기본 브랜치에 없다: %s" % visible(roadmap_rel))
    unpushed = None
    if _origin_exists(root) is True:
        there, unseen = _on_remote(root, team.name)
        if there:
            return _adopt(root, team.name)
        if there is None:
            unpushed = "%s — %s" % (NOT_PUSHED, unseen)
    res = _write_floor(root, roadmap_rel, session, None, "상태 브랜치를 만든다", True, publish=unpushed is None)
    if res.commit is None:
        return res
    tail = (unpushed,) + res.notes if unpushed else res.notes   # 올리지 않은 쓰기의 notes 는 기록 알림뿐이다
    if res.onto:   # 만드는 사이 다른 곳이 먼저 올렸다 — 그 끝을 받아 왔다
        return res._replace(notes=(ADOPTED % (branch_of(team.name), res.commit[:8]),) + tail)
    return res._replace(notes=("만들었다 — %s(%s)" % (branch_of(team.name), res.commit[:8]),) + tail)


# ── 지우기 ───────────────────────────────────────────────────────────────────

def _counts_line(cstat, left: dict) -> str:
    return "남은 대기 줄 %s · 안 올린 규칙 고침 %s" % (cstat.pending_text(left["pending"]), cstat.gap_text(left["rules"]))


def _count_report(cstat, root, roadmap_rel: str, tip: str, lead: str = "") -> str:
    """수 둘 줄과 그 수를 센 끝(40자) 줄 — 확인은 이 끝을 `--confirmed` 로 받는다."""
    return ("%s%s — 지우려면 사용자 확인 뒤 `--confirmed <수를 센 끝>` 을 붙여 다시 부른다\n수를 센 끝: %s"
            % (lead, _counts_line(cstat, cstat.leftovers(root, roadmap_rel, tip)), tip))


def _counted_tip_ok(counted: str, tip: str) -> bool:
    """`--confirmed` 로 받은 끝(전체 40자 또는 앞 8자)이 tip 과 전체 일치인가. 앞 8자는 닫힌 꼴을 지난 뒤 앞 8자끼리 ==."""
    if re.fullmatch(r"[0-9a-f]{40}", counted):
        return counted == tip
    return counted == tip[:8]


def _clear_trust(root, roadmap_rel: str, session: str) -> tuple:
    """기계 상태 `확인한 끝` 절을 비운다(M35 — 다시 만든 브랜치에 옛 확인 끝 커밋이 없으면 판정이 영영 재지 못함이 된다).
    알릴 줄들을 돌려준다 — 옛 `## 레포 설정` 절을 지웠으면 그 알림, 비우지 못했으면 그 사유. 예외를 내지 않는다(브랜치는 이미 지웠다)."""
    path = cs.machine_path(state_path.state_root(str(root)), roadmap_rel)
    try:
        with cs.locked(path.parent):
            old_settings = cs.has_old_repo_settings(path)
            data = cs.load(path, roadmap_rel)
            if not data[cs.TRUST]:
                return ()
            data[cs.TRUST] = []
            cs.save(path, roadmap_rel, data, session)
    except Exception as exc:
        return (TRUST_NOT_CLEARED % (type(exc).__name__, visible(_first_line(exc))),)
    return (cs.OLD_REPO_SETTINGS_DROPPED,) if old_settings else ()


def delete(root, roadmap_rel: str, session: str, confirmed: Optional[str] = None) -> tuple:
    """(지운 끝, 알릴 줄들). `confirmed` 가 없으면 수와 수를 센 끝을 알리고 BranchError(1) — 지우지 않는다. 있으면 수를 센 끝(40자 또는
    앞 8자 — 꼴이 다르면 BranchError(2))이고, 받아 온 원격 끝과 로컬 끝이 둘 다 그 끝과 같을 때만 지운다(원격이 없으면 로컬 끝만).
    다르면 지우지 않고 지금 끝에서 다시 센 수와 새 끝을 알린다(BranchError(1)). 원격을 먼저 지우고(센 끝에 건 지우기 — 원격이 그 끝이 아니거나 못 지우면 BranchError(3), 로컬은 둔다)
    로컬 ref 를 읽었던 끝을 옛 값으로 걸어 지운다. `availability` 는 보지 않는다 — 꺼 둔 레포에서도 남은 브랜치를 지운다."""
    import conductor_status as cstat   # 맨 위에서 가져오면 서로 가져온다
    team = team_of(root, roadmap_rel)
    _need_marker(root, roadmap_rel, session)
    if confirmed is not None and not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{8})", confirmed):
        raise BranchError(2, "--confirmed 는 수를 센 끝(40자 또는 앞 8자)을 받는다")
    tip = local_tip(root, team.name)
    if tip is None:
        raise BranchError(1, "상태 브랜치가 없다")
    if confirmed is None:
        raise BranchError(1, _count_report(cstat, root, roadmap_rel, tip))
    ref = ref_of(team.name)
    remote_exists = False
    has_origin = _origin_exists(root)
    if has_origin is None:   # 알 수 없으면 지우지 않는다 — 원격이 있는데 없다고 보면 원격 브랜치만 남는다
        raise BranchError(3, "origin 원격이 있는지 알 수 없어 지우지 않았다")
    if has_origin:
        rc, _o, err = git(root, "ls-remote", "--exit-code", "origin", ref, timeout=NET_TIMEOUT)
        if rc == 0:
            remote_exists = True
        elif rc != 2:
            raise BranchError(3, "원격에 닿지 못해 지우지 않았다 — %s" % _net_reason("", err))
    if remote_exists:
        remote, why = _fetch(root, team.name)
        if remote is None:
            raise BranchError(3, "원격의 끝을 받아 오지 못해 지우지 않았다 — %s" % why)
        if remote != tip:
            rc, ahead, err = git(root, "rev-list", "%s..%s" % (remote, tip))
            if rc != 0:
                raise _git_fail(err, "원격 끝과 로컬 끝을 견주지 못했다")
            if ahead.strip():   # 로컬이 받아 온 끝의 조상이 아니다 — 이 기계의 올리지 못한 커밋이 있다
                behind = git(root, "rev-list", "-1", "%s..%s" % (tip, remote))[1].strip()
                raise BranchError(1, ("이 기계의 올리지 못한 커밋과 다른 곳의 커밋이 함께 있다 — 다음 쓰기(`sync` · `waiting`)가 둘을 맞춘 뒤 다시 부른다"
                                      if behind else "이 기계에 올리지 못한 커밋이 있다 — 다음 쓰기(`sync` · `waiting`)가 올린 뒤 다시 부른다"))
            rc, _o, err = git(root, "update-ref", ref, remote, tip)   # 읽었던 끝이 그대로일 때만 받아 온 끝으로 옮긴다
            if rc != 0:
                raise _git_fail(err, "로컬 상태 브랜치를 받아 온 끝으로 옮기지 못했다")
            raise BranchError(1, _count_report(cstat, root, roadmap_rel, remote, "원격에 이 기계가 세지 않은 커밋이 있다 — 받아 온 끝에서 다시 셌다: "))
        if not _counted_tip_ok(confirmed, tip):   # 로컬이 받아 온 끝과 같아졌어도 수를 센 끝이 아니면 세지 않은 글이 있다
            raise BranchError(1, _count_report(cstat, root, roadmap_rel, tip, "수를 센 끝이 아니다 — 지금 끝에서 다시 셌다: "))
        rc, out, err = _git_delete(root, "push", "--porcelain", "--force-with-lease=%s:%s" % (ref, tip), "origin", ":" + ref, timeout=NET_TIMEOUT)
        if rc != 0:   # 견준 뒤 원격이 센 끝에서 움직였으면 git 이 거절한다 — 지우지 않는다
            raise BranchError(3, "원격의 상태 브랜치를 지우지 못했다 — 로컬은 두었다: %s" % _net_reason(out, err))
    if not remote_exists and not _counted_tip_ok(confirmed, tip):
        raise BranchError(1, _count_report(cstat, root, roadmap_rel, tip, "수를 센 끝이 아니다 — 지금 끝에서 다시 셌다: "))
    rc, _o, err = _git_delete(root, "update-ref", "-d", ref, tip)
    if rc != 0:
        raise _git_fail(err, "로컬 상태 브랜치를 지우지 못했다")
    track = TRACKING_PREFIX + branch_of(team.name)
    seen = branch_tip.resolve(root, track)
    if seen is not None:
        _git_delete(root, "update-ref", "-d", track, seen)
    where = "로컬과 원격" if remote_exists else "로컬(원격에는 없었다)"
    return tip, ("지웠다 — %s 의 %s(%s)" % (where, branch_of(team.name), tip[:8]),) + _clear_trust(root, roadmap_rel, session)


# ── 명령줄 ───────────────────────────────────────────────────────────────────

NOTE_MARK = "[spec-distill] "   # 거절 글의 앞과 알림마다의 앞에 붙는다


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="conductor_branch.py", description="리더 상태 브랜치")
    ap.add_argument("--root", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)
    en = sub.add_parser("ensure", help="상태 브랜치가 없으면 만든다")
    en.add_argument("--roadmap", required=True)
    en.add_argument("--session", required=True)
    de = sub.add_parser("delete", help="상태 브랜치를 지운다 — 확인 표시가 없으면 남은 것의 수만 낸다")
    de.add_argument("--roadmap", required=True)
    de.add_argument("--session", required=True)
    de.add_argument("--confirmed", metavar="수를_센_끝")
    for cmd, what in (("rules-add", "규칙 사본에 줄 하나를 더한다"), ("rules-drop", "규칙 사본에서 줄 하나를 뺀다")):
        ru = sub.add_parser(cmd, help=what + " — 사본이 없으면 기본 브랜치의 규칙 글에서 만든다")
        ru.add_argument("--roadmap", required=True)
        ru.add_argument("--session", required=True)
        ru.add_argument("--line", required=True)
    rr = sub.add_parser("rules-reset", help="규칙 사본을 지운다 — 규칙은 기본 브랜치의 글로 돌아간다")
    rr.add_argument("--roadmap", required=True)
    rr.add_argument("--session", required=True)
    rb = sub.add_parser("rules-branch", help="기본 브랜치에서 딴 로컬 브랜치에 규칙 파일만 사본 글로 바꾼 커밋 하나를 만든다 — 올리지 않는다")
    rb.add_argument("--roadmap", required=True)
    rb.add_argument("--session", required=True)
    rb.add_argument("--branch", required=True)
    co = sub.add_parser("confirm", help="남이 올린 규칙 · 대기 줄 고침을 차이와 함께 보인다 — 확인 표시가 있으면 그 끝을 확인한 끝으로 기록한다")
    co.add_argument("--roadmap", required=True)
    co.add_argument("--session", required=True)
    co.add_argument("--confirmed", metavar="확인할_끝")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "confirm":
            import leader_seat as LS
            _tip, notes = LS.confirm(args.root, args.roadmap, args.session, args.confirmed)
            res = Result(None, False, None, notes)
        elif args.cmd == "delete":
            _tip, notes = delete(args.root, args.roadmap, args.session, args.confirmed)
            res = Result(None, False, None, notes)
        elif args.cmd in ("rules-add", "rules-drop", "rules-reset"):
            import leader_seat as LS   # 함수 안에서 가져온다 — 상태 계산이 가져오는 이 모듈이 리더 자리를 끌어오지 않게
            res = LS.rules_edit(args.root, args.roadmap, args.session,
                                add=args.line if args.cmd == "rules-add" else None,
                                drop=args.line if args.cmd == "rules-drop" else None,
                                reset=args.cmd == "rules-reset")
        elif args.cmd == "rules-branch":
            import leader_seat as LS
            commit = LS.rules_branch(args.root, args.roadmap, args.session, args.branch)
            res = Result(commit, False, None, (LS.BRANCH_MADE % (args.branch, commit),))
        else:
            res = ensure(args.root, args.roadmap, args.session)
    except BranchError as exc:   # 0 이면 쓸 수 없어 알리고 넘어간 것이다 — 알림은 표준 출력에
        print(NOTE_MARK + str(exc), file=sys.stderr if exc.rc else sys.stdout)
        return exc.rc
    except Exception as exc:   # 예상 밖 예외도 종료 코드 3 — 쓰지 못한 것이다
        print("[spec-distill] 상태 브랜치를 쓰지 못했다 — %s: %s" % (type(exc).__name__, visible(_first_line(exc))), file=sys.stderr)
        return 3
    for line in res.notes:
        print(NOTE_MARK + line)
    return 0


if __name__ == "__main__":
    import conductor_branch as _self
    sys.exit(_self.main())
