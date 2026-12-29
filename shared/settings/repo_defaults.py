#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""repo_defaults.py — 설정 해결자: 로드맵 · 레포 설정 파일(기본 브랜치 판) · 사용자 설정 파일 · 기본값을 합친다.

외부 도구가 정한 기본 경로(superpowers 의 설계문서 · 계획 폴더, SDD 의 작업 폴더, 하니스의 worktree 폴더, herdr 의 홈 폴더)와 이 플러그인의 리더 상태
폴더 이름은 이 모듈에만 글자로 둔다. 다른 스크립트는 `resolve` 로 값과 출처를 얻는다. 읽기만 한다.
"""
from __future__ import annotations

import argparse
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # bare .parent — 풀지 않는다: 링크로 배포된 자리(플러그인 scripts/)의 형제를 읽는다
import legacy_names  # noqa: E402
import roadmap_model as _rm  # noqa: E402
import team_layout  # noqa: E402

SPECS_DIR = "docs/superpowers/specs/"
PLANS_DIR = "docs/superpowers/plans/"
SDD_WORKSPACE = ".superpowers/sdd/"
CONDUCTOR_DIR = "conductor"
WORKTREE_HOME = ".claude/worktrees/"   # 하니스(EnterWorktree)가 worktree 를 두고 옮겨 갈 수 있는 폴더 — 외부 도구 기본값
HERDR_HOME = "~/.config/herdr-app"     # herdr 의 홈 폴더 — 외부 도구 기본값(환경 변수 HERDR_APP_HOME 이 없을 때)
MERGE_CHECK_DIR = "merge-check"        # 기계 상태 폴더 안의 스위트 대조 일회용 사본 자리(잠금은 suite_lock.py 의 공유 잠금)
PARALLEL_DEFAULT = 3                   # 리더가 동시에 돌리는 큰 작업의 권장 수 — 기본값이지 상한이 아니다(사용자가 늘린다)
VERSION_FILE = "plugin.json"             # 플러그인 판 파일의 이름
SHARED_FILES = (VERSION_FILE, "CHANGELOG.md", "README.md")   # 에픽이 함께 건드려 겹치기 쉬운 공유 파일 이름 — 기본값이지 상한이 아니다
DIR_KEYS = ("specs_dir", "plans_dir")
RULES_BUDGET = 8192                    # 팀 규칙 파일의 바이트 예산(UTF-8) — 기본값이지 상한이 아니다
HANDBOOK_BUDGET = 16384                # 팀 간 공유 규칙 파일의 바이트 예산(UTF-8)
BUDGET_KEYS = ("rules_budget", "handbook_budget")
ROADMAPS_DIR = "docs/superpowers/roadmaps/"
BRANCH_PREFIX = "feature/"
SETTINGS_FILE = ".devbrew.md"
USER_SETTINGS_FILE = "devbrew.md"      # Claude Code 설정 폴더 안의 사용자 설정 파일 — 모든 레포의 바닥 층
TIER_NAMES = ("top", "strong", "standard", "light")
TIER_KEYS = tuple("%s_%s" % (kind, tier) for tier in TIER_NAMES for kind in ("model", "effort"))
MODEL_NAMES = ("fable", "opus", "sonnet", "haiku")            # 모델 칸이 받는 계열 이름
EFFORT_NAMES = ("low", "medium", "high", "xhigh", "max")
CODEX_PROFILE_KEY = "codex_profile"
USER_LAYER_KEYS = TIER_KEYS + (CODEX_PROFILE_KEY,)            # 사용자 층이 받는 키 — 레포마다 다른 값은 받지 않는다
USER_WARNING = "사용자 설정 경고: "
_TIER_MODELS = {"top": "fable", "strong": "opus", "standard": "sonnet", "light": "haiku"}   # 내장 기본 — 추론 강도는 모두 high
BRANCH_RULE_FILE = "docs/git-workflow/branch-strategy.md"   # 브랜치 규칙 문서의 자리
STATE_BRANCH_ON = "켬"
STATE_BRANCH_OFF = "끔"
HUMAN_GATE_ON = "켬"
HUMAN_GATE_OFF = "끔"
KEYS = ("specs_dir", "plans_dir", "roadmaps_dir", legacy_names.SETTING_KEY, "test_command", "test_failure_pattern",
        "parallel_default", "branch_prefix", "shared_files") + BUDGET_KEYS + ("walk_table", "human_gate", "state_branch") + USER_LAYER_KEYS
ROADMAP_META_KEYS = ("type", "source_brief", team_layout.LAYOUT_KEY, "unconfirmed_before")
ROADMAP_LAYER_KEYS = ("specs_dir", "plans_dir", "test_command", "test_failure_pattern", "parallel_default")
_FOLDER_KEYS = ("specs_dir", "plans_dir", "roadmaps_dir", legacy_names.SETTING_KEY)
_DEFAULTS = {"specs_dir": SPECS_DIR, "plans_dir": PLANS_DIR, "roadmaps_dir": ROADMAPS_DIR,
             legacy_names.SETTING_KEY: legacy_names.DEFAULT_DIR,
             "test_command": None, "test_failure_pattern": None,
             "parallel_default": PARALLEL_DEFAULT, "branch_prefix": BRANCH_PREFIX,
             "shared_files": SHARED_FILES, "rules_budget": RULES_BUDGET, "handbook_budget": HANDBOOK_BUDGET,
             "walk_table": None, "human_gate": HUMAN_GATE_ON, "state_branch": STATE_BRANCH_ON, CODEX_PROFILE_KEY: None}
for _t in TIER_NAMES:
    _DEFAULTS["model_" + _t], _DEFAULTS["effort_" + _t] = _TIER_MODELS[_t], "high"


def gate_on(values: dict) -> bool:
    """사람 줄 관문이 켜져 있는가 — 값이 없거나 깨져 None 이어도 켜진 것이다. 환경은 읽지 않는다."""
    return values.get("human_gate") != HUMAN_GATE_OFF


def human_gate_on(cwd: str) -> bool:
    """레포 설정(cwd 의 레포)의 human_gate. 설정을 읽지 못하거나 오류가 있으면 켜진 것으로 본다."""
    try:
        resolved = resolve(cwd)
    except SettingsError:
        return True
    return bool(resolved["errors"]) or gate_on(resolved["values"])


def state_branch_on(values: dict) -> bool:
    """깨진 값(None)은 꺼진 것이다 — 원격에 쓰는 일은 닫는 쪽이 「쓰지 않는다」 다."""
    return values.get("state_branch") == STATE_BRANCH_ON


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1].strip()
    return value


def _shared_files(raw: str):
    """(이름 튜플, 사유). 경로 없는 파일 이름의 한 줄 쉼표 목록만 받는다."""
    value = _unquote(raw)
    if not value:
        return None, "값이 비었다"
    names = []
    for item in value.split(","):
        name = _unquote(item)
        if not name:
            return None, "빈 원소가 있다"
        if "/" in name:
            return None, "원소에 경로(`/`)가 있다"
        names.append(name)
    return tuple(names), None


def _relative_parts(key: str, value: str, trailing_ok: bool):
    """(조각 목록, 사유). 폴더 · 파일 경로 키가 같이 쓰는 거절 — 레포 상대 · 빈 조각 · `.` · `..` · `.git` · 글롭 · pathspec 글자."""
    if not value:
        return None, "%s 값이 비었다" % key
    if value.startswith("/") or value.startswith("~"):
        return None, "%s 는 레포 상대경로여야 한다: %r" % (key, value)
    parts = value.split("/")
    if parts[-1] == "" and trailing_ok:
        parts = parts[:-1]
    if not parts or any(p in ("", ".", "..") for p in parts):
        return None, "%s 에 빈 조각 · . · .. 를 쓰지 않는다(레포 루트도 안 된다): %r" % (key, value)
    if any(p.casefold() == ".git" for p in parts):
        return None, "%s 는 .git 아래를 가리킬 수 없다: %r" % (key, value)
    found = [":"] if value.startswith(":") else []
    for ch in value:
        if ch in "*?[]\\" and ch not in found:
            found.append(ch)
    if found:
        return None, ("%s 에 글롭 · pathspec 특수 글자(%s)를 쓰지 않는다 — git 이 경로를 글자 그대로 읽지 않는다: %r"
                      % (key, " · ".join(found), value))
    return parts, None


def _folder(key: str, raw: str):
    """(폴더, 사유). 레포 상대 폴더만 받고 끝에 `/` 를 붙인다."""
    parts, why = _relative_parts(key, _unquote(raw), True)
    return (None, why) if why else ("/".join(parts) + "/", None)


def file_path(key: str, raw: str):
    """(레포 상대 파일 경로, 사유). 폴더와 같은 거절에 끝 `/` 거절을 더하고 끝 `/` 를 붙이지 않는다."""
    parts, why = _relative_parts(key, _unquote(raw), False)
    return (None, why) if why else ("/".join(parts), None)


class SettingsError(ValueError):
    """kind: unreadable · unknown_key · duplicate_key · unquoted_hash · layer_key · bad_value · not_regular_file · lfs_pointer"""

    def __init__(self, kind: str, where: str, message: str = ""):
        super().__init__(message or "%s: %s" % (_place(where), kind))
        self.kind = kind
        self.where = where


_places = {"repo": "레포 설정 파일(%s, 기본 브랜치 판)" % SETTINGS_FILE,
           "user": "사용자 설정 파일(%s)" % USER_SETTINGS_FILE}


def _place(where: str, path: str | None = None) -> str:
    """층 이름(repo · roadmap · user) → 사람이 읽는 자리 이름."""
    if where == "roadmap":
        return "로드맵(%s)" % path if path else "로드맵"
    if where == "user" and path:
        return "사용자 설정(%s)" % path
    return _places.get(where, where)


def strict_frontmatter(text: str, where: str, path: str | None = None) -> dict:
    """맨 앞 `---` 블록의 최상위 `키: 값` → {키: 따옴표 벗긴 값}. 줄 규칙은 roadmap_model.frontmatter 와 같고(들여쓴 줄 · 목록 줄 ·
    `#` 줄은 건너뜀) 오류만 더한다. 머리말이 없으면 설정 파일(where == "repo" · "user")은 unreadable, 로드맵 층은 {}."""
    at = _place(where, path)
    lines = text.split("\n")
    first = lines[0].rstrip("\r")
    if text.startswith("\ufeff"):
        raise SettingsError("unreadable", where, "%s 의 머리말 앞에 BOM 이 있다 — BOM 없는 UTF-8 로 저장한다" % at)
    if first != "---":
        if first.startswith("---"):
            raise SettingsError("unreadable", where, "%s 의 머리말 여는 줄이 `---` 하나가 아니다(뒤 공백 포함) — `---` 만 남긴다" % at)
        if where in ("repo", "user"):
            raise SettingsError("unreadable", where, "%s 에 머리말이 없다 — 맨 앞에 `---` 로 감싼 머리말을 둔다" % at)
        return {}
    out: dict = {}
    for line in lines[1:]:
        line = line.rstrip("\r")
        if line == "---":
            return out
        if not line or line[0] in " \t-#":
            continue
        if ":" not in line:
            raise SettingsError("unreadable", where, "%s 의 머리말에 `키: 값` 꼴이 아닌 줄이 있다(%s) — `키: 값` 으로 고치거나 지운다"
                                % (at, line))
        key, raw = line.split(":", 1)
        key = key.strip()
        if key in out:
            raise SettingsError("duplicate_key", where, "%s 에 같은 키가 둘이다(%s) — 하나만 남긴다" % (at, key))
        value = raw.strip()
        if value[:1] in ("\"", "'"):
            close = value.find(value[0], 1)
            if close < 0:
                raise SettingsError("unreadable", where, "%s 의 값 따옴표가 닫히지 않았다(%s) — 따옴표를 닫는다" % (at, key))
            rest = value[close + 1:]
            if rest and re.match(r"\s+#", rest):
                raise SettingsError("unquoted_hash", where, "%s 의 값 따옴표 뒤에 주석(`#`)이 있다(%s) — 주석을 지우거나 따옴표 안에 넣는다"
                                    % (at, key))
            if rest:
                raise SettingsError("unreadable", where, "%s 의 값 따옴표 뒤에 글자가 더 있다(%s) — 값 전체를 따옴표로 감싼다"
                                    % (at, key))
        elif re.search(r"\s#", raw):
            raise SettingsError("unquoted_hash", where, "%s 의 값에 따옴표 없는 ` #` 가 있다(%s) — 값을 따옴표로 감싼다" % (at, key))
        out[key] = _unquote(raw)
    raise SettingsError("unreadable", where, "%s 의 머리말이 닫히지 않았다 — 머리말 끝에 `---` 줄을 둔다" % at)


def check_layer(meta: dict, layer: str, path: str | None = None, at: str | None = None) -> None:
    """층이 받는 키 밖이면 SettingsError — 설정 키지만 그 층 몫이 아니면 layer_key, 아무 층에도 없으면 unknown_key.
    층은 로드맵 · 레포 설정 파일 · 사용자 설정 파일 셋이다 — 기계 상태 파일은 검사받는 하위 agent 도 쓸 수 있어 설정 층이 아니다."""
    if layer == "roadmap":
        allowed = ROADMAP_META_KEYS + ROADMAP_LAYER_KEYS
    elif layer == "repo":
        allowed = KEYS + (legacy_names.OLD_SETTING_KEY,)   # 옛 키는 레포 층에서만 읽는다
    elif layer == "user":
        allowed = USER_LAYER_KEYS
    else:
        raise ValueError("알 수 없는 층: %r" % layer)
    at = at or _place(layer, path)
    for key in meta:
        if key in allowed:
            continue
        if key in KEYS or key == legacy_names.OLD_SETTING_KEY:
            dest = "레포 설정 파일(%s)" % SETTINGS_FILE
            if key in USER_LAYER_KEYS:
                dest += "이나 사용자 설정 파일(%s)" % USER_SETTINGS_FILE
            raise SettingsError("layer_key", layer, "%s 은 이 설정을 받지 않는다(%s) — %s로 옮긴다" % (at, key, dest))
        raise SettingsError("unknown_key", layer, "%s 에 모르는 키가 있다(%s) — 키 이름을 고친다" % (at, key))


def _user_error(out: dict, line: str) -> None:
    """사용자 층의 오류 — user_errors 에 적고 warnings 에도 한 번 「사용자 설정 경고: 」 를 붙여 적는다. 등급 키를 물을 때만 멈춘다."""
    out["user_errors"].append(line)
    out["warnings"].append(USER_WARNING + line)


def merge_layers(roadmap, repo, repo_label, notices: list, default_label: str = "기본값",
                 roadmap_path: str | None = None, user=None, user_label: str | None = None) -> dict:
    """로드맵 > 레포 설정 > 사용자 설정 > 상수 순으로 합친다. 잘못된 값은 errors 에 적고 그 키는 None — 기본값으로 조용히
    바꾸지 않는다. 권장 수(parallel_default)만은 깨지면 기본값 + warnings. 사용자 층의 층 오류 · 값 오류는 errors 가 아니라
    user_errors 로 간다 — 그 파일 하나가 모든 레포에 걸리므로 등급 키를 물을 때만 멈춘다(부르는 쪽이 가른다)."""
    warned = []
    if roadmap is not None:
        for key in ("shared_files",) + BUDGET_KEYS:
            if key not in roadmap:
                continue
            roadmap = {k: v for k, v in roadmap.items() if k != key}
            what = "기본 셋" if key == "shared_files" else "기본값"
            warned.append("%s: %s 는 레포 설정 파일(%s)에서만 읽는다 — 이 값은 무시하고 레포 설정 값(없으면 %s)을 쓴다"
                          % (_place("roadmap", roadmap_path), key, SETTINGS_FILE, what))
    layers = (("로드맵", "roadmap", roadmap), (repo_label or "레포 설정", "repo", repo),
              (user_label or "사용자 설정", "user", user))
    out = {"values": {}, "sources": {}, "errors": [], "warnings": [], "notices": list(notices), "user_errors": []}
    out["repo_unread"] = list(notices)   # 받은 알림은 레포 설정 파일을 읽지 못했다는 알림뿐이다(_repo_file · 레포 밖) — notices 엔 뒤에 다른 알림이 붙는다
    out["warnings"].extend(warned)
    usable = []
    repo_meta = None
    for label, layer, meta in layers:
        if meta is None:
            continue
        path = roadmap_path if layer == "roadmap" else None
        at = label if layer == "user" else _place(layer, path)   # 사용자 층의 라벨은 파일 경로를 담는다
        try:
            check_layer(meta, layer, path, at)
        except SettingsError as exc:
            if layer == "user":
                _user_error(out, str(exc))
            else:
                out["errors"].append(str(exc))
            continue
        usable.append((label, at, meta, layer))
        if layer == "repo":
            repo_meta = meta
    for key in KEYS:
        out["values"][key] = _DEFAULTS[key]
        out["sources"][key] = default_label
        for label, at, meta, layer in usable:
            read_key = key
            if key not in meta:
                if key == legacy_names.SETTING_KEY and legacy_names.OLD_SETTING_KEY in meta:
                    read_key = legacy_names.OLD_SETTING_KEY   # 옛 키는 새 키가 없을 때만 새 키의 값이 된다
                else:
                    continue
            raw = meta[read_key]
            out["sources"][key] = label if read_key == key else "%s(옛 키 %s)" % (label, read_key)
            if key in _FOLDER_KEYS:
                folder, why = _folder(read_key, raw)
                out["values"][key] = folder
                if why:
                    out["errors"].append("%s: %s" % (at, why))
            elif key == "shared_files":
                names, why = _shared_files(raw)
                if names is None:
                    out["values"][key] = SHARED_FILES
                    out["sources"][key] = "기본값(머리말 값이 깨졌다)"
                    out["warnings"].append("%s: 공유 파일 목록은 경로 없는 파일 이름의 한 줄 쉼표 목록이다(shared_files: %r — %s) — 기본 셋(%s)을 쓴다"
                                           % (at, _unquote(raw), why, ", ".join(SHARED_FILES)))
                else:
                    out["values"][key] = names
            elif key in BUDGET_KEYS:
                value = _unquote(raw)
                if value.isascii() and value.isdigit() and int(value) >= 1:
                    out["values"][key] = int(value)
                else:
                    out["values"][key] = _DEFAULTS[key]
                    out["sources"][key] = "기본값(머리말 값이 깨졌다)"
                    out["warnings"].append("%s: 바이트 예산은 1 이상의 정수다(%s: %r) — 기본 %d 으로 센다"
                                           % (at, key, value, _DEFAULTS[key]))
            elif key == "walk_table":
                path, why = file_path(key, raw)
                out["values"][key] = path
                if why:
                    out["errors"].append("%s: %s" % (at, why))
            elif key == "human_gate":
                value = _unquote(raw)
                if value in (HUMAN_GATE_ON, HUMAN_GATE_OFF):
                    out["values"][key] = value
                else:
                    out["values"][key] = None
                    out["errors"].append("%s: human_gate 는 %s · %s 가운데 하나다(%r) — 값을 고치거나 키를 지운다"
                                         % (at, HUMAN_GATE_ON, HUMAN_GATE_OFF, value))
            elif key == "state_branch":
                value = _unquote(raw)
                if value in (STATE_BRANCH_ON, STATE_BRANCH_OFF):
                    out["values"][key] = value
                else:
                    out["values"][key] = None
                    out["errors"].append("%s: state_branch 는 켬 · 끔 가운데 하나다(%r) — 값을 고치거나 키를 지운다" % (at, value))
            elif key in USER_LAYER_KEYS:
                value = _unquote(raw)
                why = _user_layer_value(key, value)
                out["values"][key] = None if why else value
                if why:
                    line = "%s: %s" % (at, why)
                    if layer == "user":
                        _user_error(out, line)
                    else:
                        out["errors"].append(line)
            elif key == "parallel_default":
                value = _unquote(raw)
                if value.isascii() and value.isdigit() and int(value) >= 1:
                    out["values"][key] = int(value)
                else:
                    out["values"][key] = PARALLEL_DEFAULT
                    out["sources"][key] = "기본값(머리말 값이 깨졌다)"
                    out["warnings"].append("%s: 동시 작업 권장 수는 1 이상의 정수다(%s: %r) — 기본 %d 으로 센다"
                                           % (at, key, value, PARALLEL_DEFAULT))
            else:
                value = _unquote(raw)
                if value:
                    out["values"][key] = value
                else:
                    out["values"][key] = None
                    out["errors"].append("%s 의 값이 비었다(%s) — 값을 채우거나 키를 지운다" % (at, key))
            break
    _old_intent_dir(out, repo_meta)
    return out


def _user_layer_value(key: str, value: str):
    """등급 키 · codex_profile 값의 거절 사유, 받으면 None. 대소문자 · 판 이름은 받지 않는다 — 모델 칸이 계열 이름만 받는다."""
    if key in TIER_KEYS:
        names = MODEL_NAMES if key.startswith("model_") else EFFORT_NAMES
        if value in names:
            return None
        return "%s 는 %s 가운데 하나다(%r) — 값을 고치거나 키를 지운다" % (key, " · ".join(names), value)
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", value):
        return None
    return ("%s 는 영문 글자 · 숫자 · `-` · `_` 로만 64자까지이고 첫 글자는 영문 글자 · 숫자다(%r) — codex 설정 폴더 밖의 파일을 가리키지 못하게 `/` · `.` 은 "
            "받지 않고, codex 옵션으로 읽히지 않게 `-` 로 시작하지 않는다" % (key, value))


def _old_intent_dir(out: dict, repo_meta) -> None:
    """옛 의도 폴더(`old_intent_dir`) — 레포 층의 옛 키 값, 없으면 옛 기본 폴더. 옛 키가 있으면 알림 한 줄."""
    old_key, new_key = legacy_names.OLD_SETTING_KEY, legacy_names.SETTING_KEY
    if repo_meta is None or old_key not in repo_meta:
        out["old_intent_dir"] = legacy_names.OLD_DEFAULT_DIR
        return
    old_raw = repo_meta[old_key]
    new_raw = repo_meta.get(new_key)
    out["notices"].append(legacy_names.setting_notice(_unquote(old_raw), None if new_raw is None else _unquote(new_raw)))
    if new_raw is None:
        out["old_intent_dir"] = out["values"][new_key]   # 같은 값 — 깨진 줄은 위에서 이미 냈다
        return
    folder, why = _folder(old_key, old_raw)
    out["old_intent_dir"] = folder
    if why:
        out["errors"].append("%s: %s" % (_place("repo"), why))


def intent_dirs(result: dict) -> tuple:
    """(새 의도 폴더, 옛 의도 폴더). 두 값이 같을 수 있고, 깨진 쪽은 None 이다."""
    return result["values"][legacy_names.SETTING_KEY], result["old_intent_dir"]


_no_ref_label = "기본값(기본 브랜치 없음 — 설정 파일 못 읽음)"
OUTSIDE_LABEL = "기본값(git 레포 밖)"
_GIT_ENV = {"GIT_TERMINAL_PROMPT": "0", "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_LAZY_FETCH": "1"}
GIT_ALLOWED = frozenset({"rev-parse", "ls-tree", "cat-file", "config"})   # config 는 --get 꼴만
NET_GIT_ALLOWED = frozenset({"ls-remote"})   # 네트워크 — check_remote_head 만 쓴다
REMOTE_TIMEOUT = 10.0
_origin_prefix = _rm.DEFAULT_REF.rsplit("/", 1)[0] + "/"   # refs/remotes/origin/
git_bin_dir = None   # 부르는 쪽이 찾은 git 의 폴더 — 있으면 PATH 앞에 둔다(conductor_ledger 가 정한다)


def _call_git(cwd: str, args: tuple, allowed, where: str = "repo", timeout: float = 5, stderr=subprocess.DEVNULL, **extra_env):
    """git 을 부른 결과(CompletedProcess). 이 모듈의 git 은 모두 여기서 하위 명령을 확인받는다. 시간 상한 안에 답이 없거나
    git 을 못 부르면 SettingsError."""
    if not args or args[0] not in allowed:
        raise ValueError("허용 밖 git 하위 명령: %r" % (args[:1],))
    if args[0] == "config" and args[1:2] != ("--get",):
        raise ValueError("git config 는 --get 꼴만 부른다: %r" % (args,))
    env = dict(os.environ, **_GIT_ENV, **extra_env)
    if git_bin_dir:
        env["PATH"] = git_bin_dir + os.pathsep + env.get("PATH", "")
    try:
        return subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=stderr, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise SettingsError("unreadable", where, "git 을 부르지 못했다(%s) — git 이 있는지, 레포 안에서 불렀는지 확인한다"
                            % type(exc).__name__)


def _git(cwd: str, *args: str, where: str = "repo", timeout: float = 5, allowed=GIT_ALLOWED) -> tuple:
    """(rc, stdout 바이트). 시간 상한 안에 답이 없거나 git 을 못 부르면 SettingsError — 「없음」으로 읽지 않는다."""
    proc = _call_git(cwd, args, allowed, where, timeout)
    return proc.returncode, proc.stdout


def _toplevel(cwd: str) -> str:
    """작업 트리 루트. 「git 레포가 아니다」 는 git 이 저장소를 찾지 못했다고 답했을 때만이고, 거부 같은 다른 실패는 git 의 말을 싣는다."""
    proc = _call_git(cwd, ("rev-parse", "--show-toplevel"), GIT_ALLOWED, stderr=subprocess.PIPE, LC_ALL="C")
    top = proc.stdout.decode("utf-8", "replace").strip()
    if proc.returncode == 0 and top:
        return top
    said = " ".join(proc.stderr.decode("utf-8", "replace").split())
    # 괄호까지 본다 — 연결이 깨진 워크트리에서도 git 은 `not a git repository: <경로>` 라고 한다.
    if "not a git repository (or any " in said:
        raise SettingsError("unreadable", "repo", "git 레포가 아니다: %s — 레포 안에서 부르거나 --root 로 레포를 준다" % cwd)
    raise SettingsError("unreadable", "repo", "작업 트리를 확인하지 못했다: %s — %s"
                        % (cwd, said or "git rc %d, 출력 없음" % proc.returncode))


def _outside_repo(base: str) -> bool:
    """git 이 레포를 찾지 못하고 base 의 조상 어디에도 `.git` 이 없으면 True. `.git` 이 있는데 못 읽으면 False(깨짐으로 간다)."""
    if os.environ.get("GIT_DIR") or not os.path.isdir(base):
        return False
    rc, out = _git(base, "rev-parse", "--show-toplevel")
    if rc == 0 and out.strip():
        return False
    p = os.path.realpath(base)
    while True:
        if os.path.lexists(os.path.join(p, ".git")):
            return False
        parent = os.path.dirname(p)
        if parent == p:
            return True
        p = parent


def _default_commit(top: str, run=None):
    """기본 ref 가 가리키는 커밋, 없으면 None."""
    run = run or (lambda *args: _git(top, *args))
    rc, out = run("rev-parse", "--verify", "--quiet", _rm.DEFAULT_REF + "^{commit}")
    sha = out.decode("ascii", "replace").strip()
    return sha if rc == 0 and sha else None


def default_branch(cwd: str) -> tuple:
    """(커밋, 짧은 이름, 못 찾은 사유). 짧은 이름은 기본 ref 의 전체 참조 이름에서 접두 refs/remotes/origin/ 을 벗긴 것 —
    같은 이름의 로컬 브랜치(예: origin/main)가 있어도 흔들리지 않는다. 못 찾으면 사유가 origin 유무에 따라 고치는 법을 담는다."""
    top = _toplevel(cwd)
    sha = _default_commit(top)
    rc, out = _git(top, "rev-parse", "--symbolic-full-name", _rm.DEFAULT_REF)
    short = short_default_name(rc, out.decode("utf-8", "replace"))
    if sha and short:
        return sha, short, None
    rc, _out = _git(top, "config", "--get", "remote.origin.url")
    return None, None, missing_default_reason(rc)


def short_default_name(rc: int, full: str):
    """`rev-parse --symbolic-full-name <기본 ref>` 의 (rc, 출력) → 짧은 이름, 기본 브랜치가 아니면 None. git 을 부르지 않는다."""
    full = full.strip()
    if rc != 0 or not full.startswith(_origin_prefix):
        return None
    short = full[len(_origin_prefix):]
    return short if short and short != "HEAD" else None


def missing_default_reason(origin_rc: int) -> str:
    """기본 브랜치를 못 찾았을 때 `config --get remote.origin.url` 의 rc → 고치는 법. 0 원격 있음 · 1 원격 없음,
    그 밖은 설정을 못 읽은 것이라 멈춘다. git 을 부르지 않는다."""
    if origin_rc == 0:
        return _rm.NO_DEFAULT
    if origin_rc == 1:
        return _rm.NO_ORIGIN
    raise SettingsError("unreadable", "repo", "origin 원격 설정을 읽지 못했다(git config 종료 코드 %d) — git config --get "
                        "remote.origin.url 을 직접 돌려 오류를 확인한다" % origin_rc)


def unchecked_line(local_short: str) -> str:
    return "원격과 대조하지 못했다 — 로컬 기본 브랜치 %s 을 썼다" % local_short


def check_remote_head(cwd: str, local_short: str, timeout: float = REMOTE_TIMEOUT) -> tuple:
    """(same · differs · unchecked, 한 줄). 원격 origin 의 HEAD 를 묻는다(네트워크). 못 물으면 멈추지 않고 unchecked."""
    unchecked = ("unchecked", unchecked_line(local_short))
    try:
        rc, out = _git(_toplevel(cwd), "ls-remote", "--symref", "origin", "HEAD", timeout=timeout,
                       allowed=NET_GIT_ALLOWED)
    except SettingsError:
        return unchecked
    remote = None
    for line in out.decode("utf-8", "replace").splitlines():
        target, _tab, name = line.partition("\t")
        if name == "HEAD" and target.startswith("ref: refs/heads/"):
            remote = target[len("ref: refs/heads/"):]
    if rc != 0 or not remote:
        return unchecked
    if remote == local_short:
        return "same", ""
    return "differs", ("원격 기본 브랜치(%s)가 로컬 기본 브랜치(%s)와 다르다 — git remote set-head origin --auto 로 맞춘 뒤 다시 돈다"
                       % (remote, local_short))


def _read_blob(top: str, commit: str, path: str, where: str, run=None):
    """기본 ref 판의 파일 내용(문자열), 파일이 없으면 None. 일반 파일이 아니면 · LFS 포인터면 · UTF-8 이 아니면 멈춘다."""
    run = run or (lambda *args: _git(top, *args, where=where))
    rc, out = run("ls-tree", "-z", commit, "--", path)
    if rc != 0:
        raise SettingsError("unreadable", where, "기본 브랜치에서 %s 를 찾지 못했다(git ls-tree 실패)" % path)
    entry = out.split(b"\0")[0].decode("utf-8", "replace")
    if not entry:
        return None
    mode, _type, sha = entry.split("\t", 1)[0].split(" ")
    if mode not in ("100644", "100755"):   # 링크(120000) · 서브모듈은 받지 않는다
        raise SettingsError("not_regular_file", where, "%s 가 기본 브랜치에서 일반 파일이 아니다(mode %s) — 링크가 아닌 일반 파일로 커밋한다"
                            % (path, mode))
    rc, blob = run("cat-file", "blob", sha)
    if rc != 0:
        raise SettingsError("unreadable", where, "기본 브랜치의 %s 를 읽지 못했다(git cat-file 실패)" % path)
    if blob.split(b"\n", 1)[0].startswith(b"version https://git-lfs"):
        raise SettingsError("lfs_pointer", where, "%s 가 기본 브랜치에서 LFS 포인터다 — LFS 밖의 일반 파일로 커밋한다" % path)
    try:
        return blob.decode("utf-8")
    except UnicodeDecodeError:
        raise SettingsError("unreadable", where, "%s 가 UTF-8 글이 아니다 — UTF-8 로 저장해 커밋한다" % path)


def _repo_file(top: str, commit, run=None) -> tuple:
    """(레포 층, 출처 라벨, 알림). 레포 설정 파일은 기본 ref 판에서 읽는다 — 작업 트리의 판은 쓰지 않는다.
    기본 ref 가 없으면 (None, None, [알림]); 기본 ref 에 파일이 없으면 (None, 라벨, 알림)."""
    in_worktree = os.path.lexists(os.path.join(top, SETTINGS_FILE))
    if commit is None:
        notice = "기본 브랜치를 알 수 없어(origin/HEAD 없음) 레포 설정 파일을 읽지 못하고 기본값을 쓴다"
        if in_worktree:
            notice = "[주의] " + notice + " — 작업 트리의 %s 는 쓰지 않았다" % SETTINGS_FILE
        return None, None, [notice + ". 원격 origin 을 연결하고 `git remote set-head origin --auto` 로 기본 브랜치를 정한다"]
    label = "레포 설정@" + commit[:8]
    text = _read_blob(top, commit, SETTINGS_FILE, "repo", run)
    if text is None:
        notices = []
        if in_worktree:
            notices.append("레포 설정 파일(%s)이 아직 기본 브랜치에 없다 — 기본값을 쓴다" % SETTINGS_FILE)
        return None, label, notices
    return strict_frontmatter(text, "repo"), label, []


def user_settings_path() -> str:
    """사용자 설정 파일의 자리 — CLAUDE_CONFIG_DIR 이 있으면 그 폴더, 비었거나 없으면 사용자 홈의 `.claude`.
    session_record.config_dir 와 같은 규칙이다(shared 정본은 spec-distill 모듈을 가져올 수 없어 따로 둔다)."""
    value = os.environ.get("CLAUDE_CONFIG_DIR", "")
    try:
        base = Path(value) if value else Path.home() / ".claude"
    except (RuntimeError, KeyError):
        raise SettingsError("unreadable", "user", "홈 폴더를 찾지 못해 사용자 설정 파일을 읽지 못했다 — `CLAUDE_CONFIG_DIR` 을 정한다")
    return str(base / USER_SETTINGS_FILE)


def read_user_file() -> tuple:
    """(사용자 층, 라벨 「사용자 설정(<경로>)」). 파일이 없거나 비어 있으면(공백뿐이어도) 층은 None. 머리말이 없는 파일은 SettingsError. 작업 트리의 그 파일을 바로 읽는다(링크도 따른다).
    못 읽거나 머리말이 깨졌으면 SettingsError(where="user")."""
    path = user_settings_path()
    label = _place("user", path)
    try:
        with open(path, "rb") as fh:
            data = fh.read()
    except FileNotFoundError:
        return None, label
    except OSError as exc:
        raise SettingsError("unreadable", "user", "%s 을 읽지 못했다(%s) — 파일 권한과 종류를 확인한다" % (label, type(exc).__name__))
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise SettingsError("unreadable", "user", "%s 이 UTF-8 글이 아니다 — UTF-8 로 저장한다" % label)
    if text.strip(" \t\r\n") == "":
        return None, label   # 빈 파일 · 공백뿐인 파일은 없는 것과 같다
    return strict_frontmatter(text, "user", path) or None, label


def _user_layer() -> tuple:
    """(사용자 층, 라벨, 읽기 오류 줄 | None) — 읽기 오류는 멈추지 않고 user_errors 로 간다."""
    try:
        meta, label = read_user_file()
    except SettingsError as exc:
        return None, None, str(exc)
    return meta, label, None


def _with_user_layer(roadmap_meta, repo, label, notices, default_label, roadmap_path=None) -> dict:
    user, user_label, why = _user_layer()
    out = merge_layers(roadmap_meta, repo, label, notices, default_label=default_label, roadmap_path=roadmap_path,
                       user=user, user_label=user_label)
    if why:
        _user_error(out, why)
    return out


def resolve(cwd: str, roadmap: str | None = None, roadmap_text: str | None = None, run=None) -> dict:
    """네 층을 합친 결과(merge_layers 의 반환). roadmap 은 레포 상대 경로다. run(*git 인자) → (rc, 바이트) 를 주면
    git 을 그것으로 부르고 cwd 를 레포 최상위로 읽는다(상태줄이 시간 예산 안의 git 을 넘긴다). 사용자 설정 파일을
    읽지 못하면 멈추지 않고 그 사유를 user_errors 에 담는다."""
    top = cwd if run else _toplevel(cwd)
    commit = _default_commit(top, run)   # 설정 파일과 로드맵을 같은 커밋에서 읽는다
    repo, label, notices = _repo_file(top, commit, run)
    roadmap_meta = None
    if roadmap is not None:
        if roadmap_text is None:
            if commit is None:
                raise SettingsError("unreadable", "roadmap", _rm.NO_DEFAULT)
            roadmap_text = _read_blob(top, commit, roadmap, "roadmap", run)
            if roadmap_text is None:
                raise SettingsError("unreadable", "roadmap", "로드맵이 기본 브랜치에 없다(%s) — 로드맵을 머지한 뒤 다시 부른다" % roadmap)
        roadmap_meta = strict_frontmatter(roadmap_text, "roadmap", roadmap)
    return _with_user_layer(roadmap_meta, repo, label, notices, _no_ref_label if label is None else "기본값", roadmap)


def resolve_anywhere(cwd: str) -> dict:
    """레포 안이면 resolve(cwd), 레포 밖이면 레포 층 없이 사용자 층과 기본값만 합친 결과(출처 라벨은 OUTSIDE_LABEL)."""
    if _outside_repo(cwd):
        return _with_user_layer(None, None, None, [
            "git 레포 밖이라 레포 설정 파일을 읽지 못하고 기본값을 쓴다(%s)" % cwd], OUTSIDE_LABEL)
    return resolve(cwd)


def _repo_relative(top: str, base: str, path: str):
    """경로 인자 → 레포 상대 경로, 레포 밖이면 None. 상대 경로는 base 기준, 절대 경로는 레포 루트(pwd -P) 기준."""
    top_real = os.path.realpath(top)
    if os.path.isabs(path):
        full = os.path.normpath(path)
        given = os.path.normpath(os.path.abspath(base))
        if full.startswith(given + os.sep):
            full = os.path.realpath(base) + full[len(given):]
    else:
        full = os.path.normpath(os.path.join(os.path.realpath(base), path))
    if not full.startswith(top_real + os.sep):
        return None
    return full[len(top_real) + 1:]


def _case_mismatch(top: str, rel: str):
    """디스크에 있는 경로 성분의 실제 이름이 대소문자만 다르면 (인자 성분, 실제 이름), 아니면 None."""
    cur = os.path.realpath(top)
    for part in rel.split("/"):
        try:
            names = os.listdir(cur)
        except OSError:
            return None
        if part in names:
            cur = os.path.join(cur, part)
            continue
        same = [n for n in names if n.casefold() == part.casefold()]
        return (part, same[0]) if same else None
    return None


def judge_path(key: str, folder: str, path: str, base: str) -> str | None:
    """경로의 부모 폴더가 그 키의 폴더와 글자까지 같으면 None, 아니면 거부 사유 한 줄."""
    top = _toplevel(base)
    rel = _repo_relative(top, base, path)
    if rel is None:
        return "레포 밖 경로라 받지 않았다: %s — 레포 %s 안의 경로를 준다" % (path, top)
    parent = os.path.dirname(rel) + "/"
    if parent != folder:
        if parent.casefold() == folder.casefold():
            return "대소문자만 다른 경로라 받지 않았다: %s — 정해진 폴더 %s 의 글자 그대로 쓴다(%s)" % (rel, folder, key)
        return "부모 폴더가 다르다: %s 의 부모는 %s 인데 정해진 폴더는 %s 다(%s) — 그 폴더 바로 아래 경로를 준다" % (rel, parent, folder, key)
    bad = _case_mismatch(top, rel)
    if bad:
        return "대소문자만 다른 경로라 받지 않았다: 인자의 %s 가 디스크에서는 %s 다 — 디스크의 이름에 맞춘다" % bad
    return None


def _old_folder_verdict(result: dict, key: str, path: str, base: str, why: str) -> str | None:
    """새 폴더가 거절한 경로를 옛 의도 폴더 바로 아래의 옛 꼴 이름이면 받는다(None). 아니면 거절 사유에 옛 폴더 규칙을 붙인다."""
    new, old = intent_dirs(result)
    if old is None or old == new:
        return why
    if judge_path(key, old, path, base) is None and legacy_names.is_old_name(os.path.basename(path)):
        return None
    return "%s — 옛 의도 폴더(%s)는 옛 꼴 이름(…%s.md · .state.md · .audit.md)만 받는다" % (why, old, legacy_names.OLD_TAIL)


_plugin = None   # 출력 머리의 플러그인 이름 — 처음 쓸 때 한 번 구해 둔다


def _say(line: str) -> None:
    global _plugin
    if _plugin is None:
        try:   # 형제를 골라 복사한 곳엔 plugin_tag 가 없을 수 있다 — 그때는 devbrew
            import plugin_tag
            _plugin = plugin_tag.plugin_name()
        except Exception:   # 깨진 plugin_tag(SyntaxError 등)도 머리만 devbrew 로 — 알림을 못 내면 안 된다
            _plugin = "devbrew"
    print("[%s] %s" % (_plugin, line), file=sys.stderr)


def _say_or_stop(result: dict, key: str) -> bool:
    """알림 · 경고 줄을 보이고, 멈춰야 하면 오류 줄을 보이고 True. 레포 · 로드맵 층 오류(errors)는 어느 키든 멈추고,
    사용자 층 오류(user_errors)는 등급 키 · codex_profile 을 물을 때만 멈춘다 — 그때는 같은 줄을 경고로 거듭 보이지 않는다."""
    stop = list(result["errors"])
    warnings = result["warnings"]
    if key in USER_LAYER_KEYS and result["user_errors"]:
        stop += result["user_errors"]
        mirrored = [USER_WARNING + line for line in result["user_errors"]]
        warnings = [w for w in warnings if w not in mirrored]
    for line in result["notices"] + warnings:
        _say(line)
    for line in stop:
        _say(line)
    return bool(stop)


def _cmd_default_branch(base: str, check_remote: bool) -> int:
    """0 짧은 이름(stdout) · 3 기본 브랜치 없음 · 5 원격과 다름. 대조하지 못하면 알리고 0."""
    _sha, short, why = default_branch(base)
    if why:
        _say(why)
        return 3
    if check_remote:
        state, line = check_remote_head(base, short)
        if state == "differs":
            _say(line)
            return 5
        if state == "unchecked":
            _say(line)
    print(short)
    return 0


def _worktree_reader(top: str):
    """read(레포 상대 경로) — 작업 트리 파일을 로드맵 후보 글의 읽기 규칙(roadmap_model.regular_text)으로 읽는다."""
    def read(rel):
        path = os.path.join(top, rel)
        try:
            if not stat.S_ISREG(os.lstat(path).st_mode):
                return _rm.regular_text(False, b"")
            with open(path, "rb") as fh:
                data = fh.read()
        except FileNotFoundError:
            raise _rm.Unreadable("파일이 없다")
        except OSError as exc:
            raise _rm.ReadFailed("파일을 읽지 못했다(%s)" % type(exc).__name__)
        return _rm.regular_text(True, data)
    return read


def _cmd_roadmap_check(base: str, path: str) -> int:
    """0 로드맵 · 3 아님(사유 한 줄). 로드맵 폴더는 base 레포의 해결자 값, 글은 작업 트리 파일이다."""
    top = _toplevel(base)
    rel = _repo_relative(top, base, path)
    if rel is None:
        _say("레포 밖 경로라 로드맵으로 받지 않았다: %s — 레포 %s 안의 로드맵을 준다" % (path, top))
        return 3
    result = resolve(base)
    for line in result["warnings"] + result["errors"]:
        _say(line)
    if result["errors"]:
        return 3
    folder = result["values"]["roadmaps_dir"]
    verdict, why = _rm.judge_roadmap(rel, _worktree_reader(top), folder)
    if verdict == "roadmap":
        return 0
    if verdict == "unreadable":
        _say("로드맵 검사 불가: %s — %s. 파일과 머리말을 고친다" % (rel, why))
    else:
        _say("로드맵이 아니다: %s — %s. 로드맵은 %s 바로 아래 폴더에 머리말 type: roadmap 으로 둔다" % (rel, why, folder))
    return 3


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="repo_defaults.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_get = sub.add_parser("get")
    p_get.add_argument("key", choices=KEYS)
    p_get.add_argument("--roadmap")
    p_get.add_argument("--root")
    p_chk = sub.add_parser("check-path")
    p_chk.add_argument("key", choices=("roadmaps_dir", legacy_names.SETTING_KEY))
    p_chk.add_argument("path")
    p_chk.add_argument("--root")
    p_def = sub.add_parser("default-branch")
    p_def.add_argument("--check-remote", action="store_true")
    p_def.add_argument("--root")
    p_rmc = sub.add_parser("roadmap-check")
    p_rmc.add_argument("path")
    p_rmc.add_argument("--root")
    args = ap.parse_args(sys.argv[1:] if argv is None else list(argv))
    try:
        base = args.root or os.getcwd()
        if args.cmd == "default-branch":
            return _cmd_default_branch(base, args.check_remote)
        if args.cmd == "roadmap-check":
            return _cmd_roadmap_check(base, args.path)
        if args.cmd == "get" and args.roadmap is None and _outside_repo(base):
            result = resolve_anywhere(base)
            if _say_or_stop(result, args.key):
                return 3
            _say("값의 출처: %s(%s)" % (result["sources"][args.key], args.key))
            value = result["values"][args.key]
            if value is None:
                return 1
            print(", ".join(value) if isinstance(value, tuple) else value)
            return 0
        roadmap = getattr(args, "roadmap", None)
        if roadmap is not None:
            roadmap = _repo_relative(_toplevel(base), base, roadmap)
            if roadmap is None:
                _say("레포 밖 경로라 로드맵으로 받지 않았다: %s — 레포 안의 로드맵을 준다" % args.roadmap)
                return 3
        result = resolve(base, roadmap=roadmap)
        if _say_or_stop(result, args.key):
            return 3
        _say("값의 출처: %s(%s)" % (result["sources"][args.key], args.key))
        value = result["values"][args.key]
        if args.cmd == "check-path":
            why = judge_path(args.key, value, args.path, base)
            if why and args.key == legacy_names.SETTING_KEY:
                why = _old_folder_verdict(result, args.key, args.path, base, why)
            if why:
                _say(why)
                return 3
            return 0
    except SettingsError as exc:
        _say(str(exc))
        return 3
    except Exception as exc:   # 값 없음(rc 1)으로 읽히지 않게 — 어떤 내부 오류도 깨짐(rc 3)이다
        _say("내부 오류로 판정하지 못했다(%s: %s) — 이 줄을 그대로 알린다" % (type(exc).__name__, exc))
        return 3
    if value is None:
        return 1
    print(", ".join(value) if isinstance(value, tuple) else value)
    return 0


if __name__ == "__main__":
    sys.exit(main())
