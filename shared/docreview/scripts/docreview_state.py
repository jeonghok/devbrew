#!/usr/bin/env python3
"""docreview_state.py — 문서 리뷰 엔진의 세션 라운드 원장 (leaf 모듈).

state 디렉토리는 **인자**(`--state-dir`)다. 호스트의 `state_path.py` 를 import 하지 않는다 —
두 호스트의 시그니처가 다르다(spec-distill: resolve_session_id+state_root(cwd) / quality-gates:
state_root(hook_input, hook_name)). 파일은 `<state-dir>/docreview-state.md` 하나이고
frontmatter 의 `docreview:` 트리가 원장, 본문은 사람이 읽는 사건 로그다. 컨텍스트 쌓기 상태 파일은
건드리지 않는다 — 그 파일은 brief 파이프라인의 줄 파서가 소유한다.

서브커맨드: state-dir-for · init · begin-round · exempt-anchors · decide · fix · ask · defer ·
observe-diff · gate · ask-material · gate-file · advice · log-decision
전이 규칙의 정본은 plan(2026-09-06-document-review-engine.md)의 D13 표다.

상태 디렉토리는 **문서별**이다 — 한 디렉토리의 원장(라운드 · 재리뷰 상한 · finding · permit ·
스냅샷)은 한 문서의 것이다. `state-dir-for` 가 상태 루트와 문서 경로에서 그 자리를
도출하고, `init` 은 이미 있는 원장이 다른 문서(또는 다른 프로필)의 것이면 거부한다.
"""
from __future__ import annotations

import argparse
import collections
import errno
import hashlib
import json
import os
import re
import stat
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None
# 형제 모듈 — `advice` 서브커맨드만 쓴다. 원장 스크립트만 복사한 트리에서도 다른 서브커맨드는 돌아야 하므로
# 없으면 None 으로 두고 `advice` 가 `advice_module_missing` 으로 멈춘다(yaml 과 같은 자리 · 같은 모양).
try:
    import docreview_advice as _adv
except ImportError:  # pragma: no cover
    _adv = None
# 형제 모듈 — 질문 재료(`status_line` 의 짧은 경고 줄 · `ask-material`)만 쓴다. 없으면 None 이고 다른 서브커맨드는
# 그대로 돈다(`ask-material` 은 `ask_module_missing` 으로 멈춘다).
try:
    import docreview_ask as _ask
except ImportError:  # pragma: no cover
    _ask = None
# 형제 모듈 — 마지막 경로 성분의 링크를 따라가지 않는 writer. 전문 파일(`gate-file`)만 쓴다. 없으면 None 이고
# `gate-file` 이 `writer_module_missing` 으로 멈춘다.
try:
    import nofollow_write as _nfw
except ImportError:  # pragma: no cover
    _nfw = None

# 값 해석(leaf 형제) — 모든 라운드의 필수 경로라 `try` 로 감싸지 않는다.
import docreview_config as _cfg

STATE_FILE = "docreview-state.md"
REREVIEW_CAP = _cfg.DEFAULTS["rereview_cap"]
RANK = {"decide": 4, "ask": 3, "fix": 2, "defer": 1, "drop": 0}
PROFILE_FIELDS = ("detectors", "ground_truth", "allowed_dispositions", "fix_anchors",
                  "immutable", "protected_headings", "layer_rubric", "decision_log",
                  "defer_target", "web")
# 선택 필드 — 필수 목록에 넣으면 qg `generic`(이 필드 없음)이 `fields_missing` 으로 죽는다. 부재면 advisory 축이
# 공집합이라 라우팅이 현행과 같다(docreview_advice.advisory_axes).
OPTIONAL_PROFILE_FIELDS = ("must_catch",) + _cfg.PROFILE_KEYS
LOG_KINDS = ("doc_section", "audit_section", "state")
DEFER_KINDS = ("doc_section", "none")


class ProfileError(Exception):
    pass


if yaml is not None:
    class _UniqueKeyLoader(yaml.SafeLoader):
        """중복 키를 거절하는 SafeLoader. PyYAML 기본은 같은 키가 두 번 나오면 나중 값으로
        조용히 덮는다. codex 러너의 stdlib 파서는 모양이 다른 중복(`k: [a]` 뒤 `k:` + `- b`)
        에서 앞의 flow 값을 읽어, 같은 프로필을 두 파서가 다른 값으로 읽었다(실측, Task 3c
        R37). 중복 키가 있는 프로필은 이 로더가 진입에서 멈춘다. 러너는 이 로더를 쓰지 않는다
        (PyYAML 을 쓸 수 없다 — T6b) — 대신 허용 목록 줄 문법(러너의 `_parse_frontmatter`)만 받고
        그 밖의 모양과 중복 키에서 `profile_parse_ambiguous` 로 멈춘다. 두 쪽이 같은 값을 읽는다는
        보장은 그 문법의 범위(그 주석이 적는 것)까지이고, 배포 프로필은 러너·게이트 등식 대조
        (test_docreview_codex.sh)가 따로 잰다. 서로 다른 매핑의 같은 이름(`decision_log.heading` ·
        `defer_target.heading`)은 중복이 아니다 — 매핑마다 따로 센다."""

        def construct_mapping(self, node, deep=False):
            keys = [self.construct_object(k, deep=deep) for k, _v in node.value
                    if k.tag != "tag:yaml.org,2002:merge"]
            counts = collections.Counter(k for k in keys if isinstance(k, (str, int, float, bool)))
            dups = sorted(str(k) for k, c in counts.items() if c > 1)
            if dups:
                raise ProfileError("duplicate_key:%s" % ",".join(dups))
            return super().construct_mapping(node, deep=deep)


def _safe_load_unique(text):
    loader = _UniqueKeyLoader(text)
    try:
        return loader.get_single_data()
    finally:
        loader.dispose()


def fail(reason, **extra):
    out = {"ok": False, "reason": reason}
    out.update(extra)
    print(json.dumps(out, ensure_ascii=False), file=sys.stderr)
    return 1


# ── slug ────────────────────────────────────────────────────────────────
_SLUG_STRIP = re.compile(r"[^\w\s-]", re.UNICODE)


def slugify(title: str) -> str:
    """GitHub 식 앵커: 소문자 · 구두점 제거 · 공백→'-' (연속 하이픈 유지)."""
    s = title.strip().lower()
    s = _SLUG_STRIP.sub("", s)
    return re.sub(r"\s", "-", s)


# ── 프로필 ───────────────────────────────────────────────────────────────
def _split_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise ProfileError("frontmatter_missing")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ProfileError("frontmatter_unclosed")
    return text[4:end], text[end + 5:]


def _str_list(v, field, regex=True):
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
        raise ProfileError("field_not_str_list:%s" % field)
    if regex:
        for pat in v:
            if pat != "*":
                try:
                    re.compile(pat)
                except re.error as e:
                    raise ProfileError("bad_regex:%s:%s" % (field, e))
    return v


def load_profile(path) -> dict:
    if yaml is None:
        raise ProfileError("pyyaml_missing")
    p = Path(path)
    if not p.is_file():
        raise ProfileError("profile_not_found:%s" % p)
    fm, body = _split_frontmatter(p.read_text(encoding="utf-8"))
    data = _safe_load_unique(fm) or {}
    if not isinstance(data, dict):
        raise ProfileError("frontmatter_not_mapping")
    missing = [f for f in PROFILE_FIELDS if f not in data]
    extra = [k for k in data if k not in PROFILE_FIELDS and k not in OPTIONAL_PROFILE_FIELDS]
    if missing:
        raise ProfileError("fields_missing:%s" % ",".join(missing))
    if extra:
        raise ProfileError("fields_unknown:%s" % ",".join(extra))
    try:
        for k in ("detectors",) + _cfg.PROFILE_KEYS:
            if k in data:
                _cfg._int(k, data[k], "프로필")
    except _cfg.ConfigInvalid as e:
        raise ProfileError("config_invalid:%s=%r(허용 %s)" % (e.name, e.raw, _cfg.allowed_range(e.name)))
    ad = data["allowed_dispositions"]
    if (not isinstance(ad, list) or not ad or any(x not in RANK for x in ad)
            or "decide" not in ad or "ask" not in ad):
        raise ProfileError("allowed_dispositions_invalid")
    for f in ("fix_anchors", "immutable", "protected_headings"):
        _str_list(data[f], f)
    lr = data["layer_rubric"]
    if (not isinstance(lr, dict) or not isinstance(lr.get("layer1"), list) or not lr["layer1"]
            or not isinstance(lr.get("layer2"), list)):
        raise ProfileError("layer_rubric_invalid")
    lr_extra = [k for k in lr if k not in ("layer1", "layer2")]
    if lr_extra:
        raise ProfileError("layer_rubric_fields_unknown:%s" % ",".join(lr_extra))
    # 층 항목은 문자열이다 — 러너도 문자열 목록이 아니면 멈춘다(한 판정, Task 3c R43). 층 범주명은
    # 정규식이 아니므로 컴파일하지 않는다 — 러너는 문자열이면 그대로 싣는다(`"c++"` 를 게이트만
    # `bad_regex` 로 거절하던 반대 방향 발산).
    _str_list(lr["layer1"], "layer_rubric.layer1", regex=False)
    _str_list(lr["layer2"], "layer_rubric.layer2", regex=False)
    # must_catch — 승인을 막는 축. 그 밖의 rubric 축이 advisory 다(정의상 fail-closed: rubric 밖 category ·
    # `other` · 엔진이 만든 것은 전부 막는다). 지목은 rubric 안이어야 하고, 빈 목록은 막는 축 0 이라 거부한다.
    if "must_catch" in data:
        mc = _str_list(data["must_catch"], "must_catch", regex=False)
        if not mc:
            raise ProfileError("must_catch_empty")
        rubric = set(lr["layer1"]) | set(lr["layer2"])
        unknown = [x for x in mc if x not in rubric]
        if unknown:
            raise ProfileError("must_catch_unknown_axis:%s" % ",".join(unknown))
    dl = data["decision_log"]
    if not isinstance(dl, dict) or dl.get("kind") not in LOG_KINDS:
        raise ProfileError("decision_log_invalid")
    if dl["kind"] != "state" and not isinstance(dl.get("heading"), str):
        raise ProfileError("decision_log_heading_missing")
    dt = data["defer_target"]
    if not isinstance(dt, dict) or dt.get("kind") not in DEFER_KINDS:
        raise ProfileError("defer_target_invalid")
    if dt["kind"] == "doc_section" and not isinstance(dt.get("heading"), str):
        raise ProfileError("defer_target_heading_missing")
    if "defer" in ad and dt["kind"] == "none":
        raise ProfileError("defer_allowed_without_target")
    if not isinstance(data["web"], bool):
        raise ProfileError("web_not_bool")
    if not isinstance(data["ground_truth"], str) or not data["ground_truth"].strip():
        raise ProfileError("ground_truth_empty")
    # 본문(검토 항목)은 탐지·재비판 agent 와 codex 러너가 함께 읽는 루브릭이다. 러너는 빈
    # 본문이면 `profile_body_empty` 로 fail-closed 한다 — 게이트도 같은 판정을 낸다(한 판정).
    if not body.strip():
        raise ProfileError("profile_body_empty")
    out = dict(data)
    out["name"] = p.stem
    out["path"] = str(p)
    out["body"] = body
    return out


def _titles_of(sec, by_anchor):
    ts = [sec.get("title") or ""]
    for pa in sec.get("parents") or []:
        ps = by_anchor.get(pa)
        if ps:
            ts.append(ps.get("title") or "")
    return ts


def anchors_matching(patterns, sections) -> list:
    """제목 또는 조상 제목이 패턴에 맞는 섹션 앵커. '*' 는 전부."""
    if "*" in patterns:
        return [s["anchor"] for s in sections]
    by = {s["anchor"]: s for s in sections}
    out = []
    for s in sections:
        ts = _titles_of(s, by)
        if any(re.search(pat, t, re.I) for pat in patterns for t in ts):
            out.append(s["anchor"])
    return out


def heading_anchor(heading: str) -> str:
    return "#" + slugify(re.sub(r"^#+\s*", "", heading))


# ── 원장 I/O ────────────────────────────────────────────────────────────
def _empty(doc, profile):
    return {
        "doc": doc, "profile": profile, "round": 0, "rereview_count": 0,
        "extra_rounds": [], "snapshots": {}, "findings": {}, "decides": {},
        "fixes": {}, "asks": {}, "permits": {}, "applied_scopes": [],
        "decision_log": [], "rounds": {}, "pending_recritic": None,
        "rejected_lineages": {}, "escalated": [], "reraise": [],
        "engine_lines": [], "engine_lines_since": 0, COUNT_LOGGED: [],
    }


COUNT_LOGGED = "count_logged"   # 이 원장이 계수 줄을 쓴 (파일, 라운드) — 계수 줄 멱등의 기준(`_count_logged_here`)


def state_path(state_dir) -> Path:
    return Path(state_dir) / STATE_FILE


DIGEST_KEY = "docreview_digest"
# 시대 표지 — 확인값을 처음 쓴 상태 폴더에 빈 파일로 남는다. 있는데 원장에 확인값 줄이 없으면 줄이 지워진 것이다.
ERA_FILE = "docreview-digest-era"
_DIGEST_LINE = re.compile(r"\A" + DIGEST_KEY + r": ([0-9a-f]{64})\n")
RECOVER = ["엔진이 쓴 내용으로 되돌린다(이 파일을 손으로 고쳤다면 그 편집을 되돌린다)",
           "그 문서의 상태 폴더를 지우고 1라운드부터 다시 리뷰한다 — "
           "라운드 · 재리뷰 횟수 · 지적 이력을 잃는다"]


class LedgerCorrupt(Exception):
    """원장이 관측 · 얼림 검사에 필요한 것을 갖지 않는다(상태 파손) — 이름 있는 실패. 빈 diff 로 넘어가지 않는다."""

    def __init__(self, reason, **extra):
        super().__init__(reason)
        self.reason = reason
        self.extra = extra


def _digest(tree_text: str, body: str) -> str:
    """원장 요약값 — `docreview:` 트리 글자와 본문. 엔진 밖에서 손으로 고친 원장을 가려낸다."""
    return hashlib.sha256((tree_text + "\x00" + body).encode("utf-8")).hexdigest()


def load_state(state_dir) -> dict:
    p = state_path(state_dir)
    if not p.is_file():
        raise FileNotFoundError(str(p))
    if yaml is None:
        raise RuntimeError("pyyaml_missing")
    text = p.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("frontmatter_missing")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("frontmatter_unclosed")
    fm = text[4:end]
    body = text[end + 5:]
    data = yaml.safe_load(fm) or {}
    st = data.get("docreview") if isinstance(data, dict) else None
    if not isinstance(st, dict):
        raise ValueError("docreview_key_missing")
    m = _DIGEST_LINE.match(fm + "\n")
    if m:
        if _digest((fm + "\n")[m.end():], body) != m.group(1):
            raise LedgerCorrupt("ledger_corrupt", path=str(p), recover=RECOVER)
    elif DIGEST_KEY in data:   # 요약값이 있는데 첫 줄 모양이 아니다 — 없는 것으로 넘기지 않는다
        raise LedgerCorrupt("ledger_corrupt", path=str(p), recover=RECOVER)
    elif (p.parent / ERA_FILE).exists():   # 확인값을 쓰기 시작한 폴더인데 줄이 없다 — 줄을 지운 것이다
        raise LedgerCorrupt("ledger_corrupt", path=str(p), recover=RECOVER)
    else:   # 확인값이 생기기 전 버전이 쓴 원장 — 통과시키고 다음 저장이 채운다
        st["_digest_missing"] = True
    st["_body"] = body
    return st


def save_state(state_dir, st, log_line=None) -> None:
    if yaml is None:
        raise RuntimeError("pyyaml_missing")
    body = st.pop("_body", "# docreview 원장\n")
    if st.pop("_digest_missing", False) and int(st.get("round") or 0) > 0:
        rd = st["rounds"].setdefault(str(st["round"]), {"open_lineages": [], "progress": 0, "route_report": None})
        rd["digest_backfilled"] = True
    if log_line:
        body = body.rstrip("\n") + "\n- r%s: %s\n" % (st.get("round"), log_line)
    tree = yaml.safe_dump({"docreview": st}, allow_unicode=True, sort_keys=False,
                          default_flow_style=False)
    fm = "%s: %s\n%s" % (DIGEST_KEY, _digest(tree, body), tree)
    # 제자리 덮어쓰기다 — 쓰기 불가 폴더 안의 쓰기 가능한 원장도 갱신된다(진입 잔존물 락이 기대는 성질).
    data = ("---\n" + fm + "---\n" + body).encode("utf-8")   # 인코딩을 먼저 끝낸다 — 실패해도 원본이 잘리지 않는다
    ledger = str(state_path(state_dir))
    try:   # 링크를 따라가지 않고 연다 — 링크이거나 다른 이름이 붙은 파일이면 쓰지 않는다
        fd = os.open(ledger, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o666)
    except OSError as exc:
        if exc.errno == errno.ELOOP:
            raise LedgerCorrupt("ledger_not_plain_file", path=ledger)
        raise
    with os.fdopen(fd, "wb") as fh:
        info = os.fstat(fh.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise LedgerCorrupt("ledger_not_plain_file", path=ledger)
        fh.truncate(0)
        fh.write(data)
    era = Path(state_dir) / ERA_FILE
    if not era.exists():
        try:
            os.close(os.open(str(era), os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o666))
        except OSError as exc:   # 쓰기 불가 폴더 — 원장 갱신은 막지 않는다(표지가 없으면 줄 삭제 탐지만 약해진다)
            print("[docreview] 원장 확인값의 시대 표지 파일을 만들지 못했다 (%s, errno %s) — 원장 갱신은 계속했고, "
                  "확인값 줄을 지워도 알아채는 힘이 약하다." % (era, exc.errno), file=sys.stderr)
    st["_body"] = body


def _emit(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False))


# ── 라운드 diff — 원장의 라운드별 스냅숏으로 엔진이 계산한다 ──────────────────────────────
# 얼림 검사와 permit · fix 적용 관측이 읽는 diff 는 오케스트레이터가 쓰는 파일이 아니다. 두 입력 — 직전 · 이번
# 라운드 스냅숏(`begin-round` 가 원장에 저장한다) — 과 면제 집합의 재료(`applied_scopes` · `permits` · 프로필)가
# 전부 원장에 있으므로 엔진이 계산한다. `docreview_anchor.py diff` CLI 도 같은 `diff_snapshots` 를 부른다.
DOC_ANCHOR = "#__doc__"
PREAMBLE = "#__preamble__"


# ── 문서 판독 — 헤딩 단위 절 · 앵커 · 해시 ──────────────────────────────────
# ATX 헤딩만(setext 없음) · 코드 펜스 안 무시 · frontmatter 건너뜀 · 앵커는 GitHub slug · 절은 그 헤딩부터 다음 헤딩
# (레벨 무관) 직전까지(평면) · 해시는 우측 공백 제거 본문의 sha1 앞 12자. `begin-round` 가 원장의 문서로 라운드
# 스냅숏을 만들 때와 `docreview_anchor.py snapshot` 이 같은 함수를 부른다.
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
FENCE_RE = re.compile(r"`{3,}(?=[^`]*$)|~{3,}")   # 여는 백틱 뒤에 백틱이 또 있으면 한 줄 코드다
ITEM_RE = re.compile(r"(?:[-*+]|\d{1,9}[.)])(?: +|$)")
RULE_RE = re.compile(r"([-*])(?: *\1){2,}$")   # 「- - -」 는 목록이 아니라 가로줄이다


def _after_frontmatter(lines) -> int:
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return i + 1
    return 0


def fence_scan(lines) -> "tuple[set[int], int | None]":
    """코드 블록의 (닫힌 블록의 줄 번호 — 여닫는 줄 포함, 끝까지 닫히지 않은 블록을 연 줄 번호 또는 None). 여는 줄과
    같은 글자이고, 개수가 같거나 많고, 뒤에 다른 글이 없는 줄만 닫는다. 한 줄에서 여닫는 백틱은 블록을 열지 않는다.
    들여쓰기는 탭을 네 칸 자리로 편 칸 수이고, 줄이 든 목록 항목의 글 자리에서 잰다 — 거기서 네 칸 넘게 들어간 줄은
    여닫지 않는다. 항목 안의 블록은 그보다 덜 들여쓴 줄이 나오면 항목과 함께 끝난다."""
    closed, tok, at, items = set(), "", None, []   # items — 열린 목록 항목들의 글 자리(바깥부터)
    for i in range(_after_frontmatter(lines), len(lines)):
        row = lines[i].expandtabs(4).rstrip(" ")
        pos = len(row) - len(row.lstrip(" "))
        if not row:
            continue
        if at is not None and items and pos < items[-1]:
            closed.update(range(at, i))
            at = None
        if at is not None:
            if pos - (items[-1] if items else 0) < 4 and set(row[pos:]) == {tok[0]} and len(row) - pos >= len(tok):
                closed.update(range(at, i + 1))
                at = None
            continue
        while items and pos < items[-1]:
            items.pop()
        while pos - (items[-1] if items else 0) < 4:
            m = ITEM_RE.match(row, pos)
            if not m or RULE_RE.match(row, pos):
                m = FENCE_RE.match(row, pos)
                if m:
                    tok, at = m.group(), i
                break
            mark = len(m.group().rstrip(" "))
            gap = m.end() - pos - mark
            items.append(pos + mark + (gap if 1 <= gap <= 4 else 1))
            pos = m.end()
    return closed, at


def parse_sections(text: str, keep_body: bool = False) -> dict:
    lines = text.split("\n")
    start = _after_frontmatter(lines)
    heads = []
    fenced, unclosed = fence_scan(lines)
    for i in range(start, len(lines) if unclosed is None else unclosed):
        if i in fenced:
            continue
        hm = HEADING_RE.match(lines[i])
        if hm:
            heads.append((i, len(hm.group(1)), hm.group(2).strip()))
    sections = []

    def add(anchor, title, level, a, b, parents):
        rows = [x.rstrip() for x in lines[a:b]]
        while rows and rows[-1] == "":
            rows.pop()
        body = "\n".join(rows).strip("\n")
        item = {"anchor": anchor, "title": title, "level": level, "line": a + 1,
                "hash": hashlib.sha1(body.encode("utf-8")).hexdigest()[:12],
                "line_hashes": [hashlib.sha1(r.encode("utf-8")).hexdigest()[:12] for r in rows],
                "item_marks": "".join("1" if r.startswith("- ") else "0" for r in rows),
                "parents": list(parents)}
        if keep_body:
            item["body"] = body
        sections.append(item)

    if not heads:
        if "".join(lines[start:]).strip():
            add(DOC_ANCHOR, "(문서 전체)", 0, start, len(lines), [])
        return {"headingless": True, "sections": sections}
    if "".join(lines[start:heads[0][0]]).strip():
        add(PREAMBLE, "(머리말)", 0, start, heads[0][0], [])
    seen = {}
    stack = []  # [(level, anchor)]
    for k, (ln, lvl, title) in enumerate(heads):
        base = slugify(title)
        n = seen.get(base, 0)
        seen[base] = n + 1
        anchor = "#" + (base if n == 0 else "%s-%d" % (base, n))
        while stack and stack[-1][0] >= lvl:
            stack.pop()
        parents = [a for (_l, a) in stack]
        end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        add(anchor, title, lvl, ln, end, parents)
        stack.append((lvl, anchor))
    return {"headingless": False, "sections": sections}


def read_ledger_doc(doc) -> "tuple[str | None, str | None]":
    """원장에 적힌 문서의 글 — 링크를 따라가지 않고 일반 파일만 UTF-8 로 읽는다. 못 읽으면 (None, 사유).
    줄 끝은 `Path.read_text` 와 같이 `\r\n` · `\r` 를 `\n` 으로 맞춘다(`docreview_anchor.py snapshot` 과 같은 글)."""
    if not isinstance(doc, str) or not doc:
        return None, "not_a_path"
    try:
        fd = os.open(doc, os.O_RDONLY | os.O_NOFOLLOW | getattr(os, "O_NONBLOCK", 0))
    except OSError as exc:
        return None, "symlink" if exc.errno == errno.ELOOP else (errno.errorcode.get(exc.errno or 0) or "oserror")
    with os.fdopen(fd, "rb") as fh:
        if not stat.S_ISREG(os.fstat(fh.fileno()).st_mode):
            return None, "not_a_regular_file"
        data = fh.read()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return None, "not_utf8"
    return text.replace("\r\n", "\n").replace("\r", "\n"), None


def resolve_scope(scope: str, old_secs, new_secs) -> set:
    """scope → 앵커 집합. `insert-after:#x` 는 new 에서 #x 바로 다음이고 old 에 없던 앵커 하나."""
    if scope.startswith("related:") and "=" in scope:   # 「related:<D id>=<앵커 또는 insert-after:#x>」 — 결정에 묶인 절(AC38)
        return resolve_scope(scope.split("=", 1)[1], old_secs, new_secs)
    if not scope.startswith("insert-after:"):
        return {scope}
    after = scope.split(":", 1)[1]
    old = {s["anchor"] for s in old_secs}
    for i, s in enumerate(new_secs):
        if s["anchor"] == after and i + 1 < len(new_secs):
            nxt = new_secs[i + 1]
            if nxt["anchor"] not in old:
                return {nxt["anchor"]}
    return set()


# ── 울타리(fence) — 어떤 범위로도 면제되지 않는 절 ─────────────────────────────────────
# 울타리 = 불변 절(사용자 원문) ∪ 결정 기록 · 미룸 절(엔진만 줄을 덧붙이는 자리)과 그 하위 절. 기록 경로(permit ·
# fix 범위 · 신고 · 앞으로 생길 무엇이든)의 범위는 울타리 절을 면제하지 못한다 — 쓰는 때(`exempt_scopes`) 한 곳이 정한다.
# 울타리 절이 지나가는 길은 엔진이 도출한 규칙뿐이다: 불변 절은 덧붙이기만(`line_hashes`) · 원래 글자로 정확히 되돌린
# 원복(`expect_hash`). 결정 기록 · 미룸 절은 줄 출처 규칙 하나(`_log_verdicts`) — 엔진이 쓴 줄만 더해졌을 때만 지나간다.
def fence_anchors(prof, sections) -> set:
    out = set(anchors_matching(prof["immutable"], sections)) if prof["immutable"] else set()
    return out | _log_section_anchors(prof, sections)


def lineage_anchors(st, prof, key, upto) -> set:
    """보호 · 불변의 계보 — 원장 스냅숏 1..upto 중 하나에서라도 프로필 `key`(`protected_headings` · `immutable`) 절
    (또는 그 자식)이었던 앵커. `_expected_lines` 처럼 뒤에서부터 걷는다. 지금 스냅숏만 보고 보호 · 불변을 재는 자리는
    모두 이 집합을 합친다 — 채택한 제목 삽입으로 울타리 밖에 밀려난 자식 절도 자리마다 같은 판정을 받는다. 집합은
    줄지 않는다: 엔진은 보호를 풀지 않고, 같은 slug 의 새 절은 보호 쪽으로 닫힌다."""
    pats = prof.get(key) or []
    out = set()
    if not pats:
        return out
    snaps = st.get("snapshots") or {}
    for k in range(int(upto), 0, -1):
        secs = (snaps.get(str(k)) or {}).get("sections")
        if not isinstance(secs, list):
            continue
        out |= set(anchors_matching(pats, [s for s in secs if isinstance(s, dict) and isinstance(s.get("anchor"), str)]))
    return out


def round_fence(st, prof, r) -> set:
    """라운드 r 의 울타리 — 스냅숏 r−1 과 r 양쪽에서 구한다(어느 한쪽에만 있는 절도 든다) ∪ 스냅숏 r 까지의 불변 계보."""
    snaps = st.get("snapshots") or {}
    return (fence_anchors(prof, (snaps.get(str(r - 1)) or {}).get("sections") or [])
            | fence_anchors(prof, (snaps.get(str(r)) or {}).get("sections") or [])
            | lineage_anchors(st, prof, "immutable", r))


# ── 결정 기록 · 미룸 절의 줄 출처 ────────────────────────────────────────────────────
# 엔진은 결정 기록 · 미룸 절에 쓰는 줄마다(절을 만들면 헤딩 줄도) 해시를 원장 `engine_lines` 에 쌓는다
# ({round, heading, hash} — 원장의 문서에 쓴 줄만). `engine_lines_since` 는 그 기록이 시작된 라운드다 — 그 전 라운드에
# 쓴 줄은 기록에 없으므로 그 라운드의 diff 는 출처를 잴 수 없다(옛 원장 — 한 번 넘기고 게이트에 공시한다).
_BLANK_LINE_HASH = hashlib.sha1(b"").hexdigest()[:12]


def _line_hash(line) -> str:
    """`parse_sections` 의 줄 해시와 같은 함수 — 오른쪽 공백을 걷은 줄의 sha1 앞 12자."""
    return hashlib.sha1(line.rstrip().encode("utf-8")).hexdigest()[:12]


def _engine_tracked(st, r) -> bool:
    """라운드 r 의 diff(스냅숏 r−1 → r)를 줄 출처로 잴 수 있는가. 거짓(옛 원장 넘기기)은 기록이 아예 없는 원장이거나
    기록이 바로 그 라운드에 시작된 경우뿐이다 — 그 앞 라운드의 diff 는 넘기지 않고 엄격하게 잰다."""
    if "engine_lines_since" not in st:
        return False
    since = st["engine_lines_since"]
    if isinstance(since, bool) or not isinstance(since, int) or since < 0 or since > int(st.get("round") or 0):
        raise LedgerCorrupt("engine_lines_since_corrupt", value=str(since))
    return r != since


def _engine_lines(st, heading) -> list:
    rec = st.get("engine_lines")
    if rec is None:
        return []
    if not isinstance(rec, list):
        raise LedgerCorrupt("engine_lines_corrupt")
    out = []
    for i, e in enumerate(rec):
        if (not isinstance(e, dict) or not isinstance(e.get("hash"), str) or not isinstance(e.get("heading"), str)
                or isinstance(e.get("round"), bool) or not isinstance(e.get("round"), int)):
            raise LedgerCorrupt("engine_lines_corrupt", index=i)
        if e["heading"] == heading:
            out.append(e)
    return out


def _window_lines(st, heading, base_round, r) -> collections.Counter:
    """판정하는 스냅숏 r 에 들어올 수 있는 엔진 줄 — BASE 스냅숏(base_round) 뒤 · 스냅숏 r 앞에 쓴 줄(base_round ≤ 라운드 < r),
    해시별 쓴 횟수."""
    return collections.Counter(e["hash"] for e in _engine_lines(st, heading) if base_round <= e["round"] < r)


def _engine_lines_kept(window, group_new) -> bool:
    """창 안의 엔진 줄이 새 스냅숏의 그 묶음에 하나도 빠지지 않고(쓴 횟수만큼) 있는가."""
    have = collections.Counter(group_new)
    return all(have[h] >= c for h, c in window.items())


def _log_change_ok(st, heading, new_lh, base, base_round, r, group_new) -> bool:
    """결정 기록 · 미룸 절 한 개의 변경이 «엔진 줄만 더함» 인가 — 새 줄 해시 = BASE + TAIL, TAIL 의 보이는 줄은 창 안의
    엔진 줄이고 각 줄은 엔진이 쓴 횟수보다 많지 않으며, 창 안의 엔진 줄은 하나도 빠지지 않았다(`group_new` = 새 스냅숏의
    그 묶음 줄 해시 전부). 면제와 원복 관측이 같은 판정을 쓴다."""
    if not isinstance(base, list) or not isinstance(new_lh, list):
        return False
    if len(new_lh) < len(base) or new_lh[:len(base)] != base:
        return False
    window = _window_lines(st, heading, base_round, r)
    tail = collections.Counter(h for h in new_lh[len(base):] if h != _BLANK_LINE_HASH)
    if any(c > window[h] for h, c in tail.items()):
        return False
    return _engine_lines_kept(window, group_new)


def _closed_change_ok(st, heading, base, new_lh, r, group_new):
    """리뷰가 닫힌 뒤 손으로 더한 결정 줄 — 라운드 r 의 diff 에서 기록으로 읽을 손 줄 해시 목록, 아니면 None.
    창 [r−1, r) 에 계수 줄(`kind: count` 엔진 줄)이 있어야 하고(스냅숏 r−1 뒤에 리뷰가 닫혔다), 새 줄 = BASE + TAIL 이다.
    TAIL 의 마지막 계수 줄까지는 엔진 줄만 오고, 그 아래에서 엔진 줄이 아닌 보이는 줄이 손 줄이다. 창 안의 엔진 줄은
    하나도 빠지지 않아야 한다. 계수 줄 위에 끼운 줄 · 옛 줄의 변경 · 계수 줄이 없는 절 · `kind` 없는 옛 원장은 None."""
    if not isinstance(base, list) or not isinstance(new_lh, list):
        return None
    if len(new_lh) < len(base) or new_lh[:len(base)] != base:
        return None
    lines = [e for e in _engine_lines(st, heading) if r - 1 <= e["round"] < r]
    counts = {e["hash"] for e in lines if e.get("kind") == "count"}
    tail = new_lh[len(base):]
    last = max((i for i, h in enumerate(tail) if h in counts), default=None)
    if last is None:
        return None
    window = collections.Counter(e["hash"] for e in lines)
    left = collections.Counter(window)
    hand = []
    for i, h in enumerate(tail):
        if h == _BLANK_LINE_HASH:
            continue
        if left[h] > 0:
            left[h] -= 1
        elif i > last:
            hand.append(h)
        else:
            return None
    if not hand or not _engine_lines_kept(window, group_new):
        return None
    return hand


def _log_verdicts(st, prof, r, closed_lines=None) -> dict:
    """라운드 r 에 바뀐 결정 기록 · 미룸 절 앵커 중 지나가는 것 → (면제 라벨, 규칙). 규칙은 다섯이다 —
    append(옛 줄 + 엔진 줄) · revert(원복 permit 의 `expect_line_hashes` + 엔진 줄) · creation(이 원장의 앞 스냅숏 어디에도
    없던 절, 줄 전부가 엔진 줄) · closed(리뷰가 닫힌 뒤 마지막 계수 줄 아래에 더한 손 줄 — `_closed_change_ok`) ·
    legacy(출처를 잴 수 없는 옛 원장 — 한 번, 게이트 공시). 여기 없는 바뀐 절은 changed 다. `closed_lines` 에 dict 를
    주면 closed 앵커마다 (헤딩, 손 줄 해시 목록)을 채운다."""
    snaps = st.get("snapshots") or {}
    old_secs = (snaps.get(str(r - 1)) or {}).get("sections") or []
    new_secs = (snaps.get(str(r)) or {}).get("sections") or []
    om = {s["anchor"]: s for s in old_secs}
    nm = {s["anchor"]: s for s in new_secs}
    g_old, g_new = _log_groups(prof, old_secs), _log_groups(prof, new_secs)
    earlier = set()
    for k, snap in snaps.items():
        try:
            if int(k) < r and isinstance(snap, dict):
                earlier |= {s.get("anchor") for s in snap.get("sections") or [] if isinstance(s, dict)}
        except ValueError:
            continue
    tracked = _engine_tracked(st, r)
    reverts = []
    for did, p in (st.get("permits") or {}).items():
        k, kind, anchors, _fid = _permit_fields(did, p)
        if k == r and kind == "revert":
            reverts.append((anchors, p))
    out = {}

    def closed(a, h, base, n, group_new):
        hand = _closed_change_ok(st, h, base, n.get("line_hashes"), r, group_new)
        if hand is not None:
            out[a] = ("closed-log", "closed")
            if closed_lines is not None:
                closed_lines[a] = (h, hand)

    for h in sorted(set(g_old) | set(g_new)):
        group_new = []
        for a in g_new.get(h, ()):
            group_new.extend(nm[a].get("line_hashes") or [])
        for a in sorted(g_old.get(h, set()) | g_new.get(h, set())):
            o, n = om.get(a), nm.get(a)
            if o is not None and n is not None and o.get("hash") == n.get("hash"):
                continue
            if not tracked:   # 원장의 사실(엔진 줄 기록이 이 diff 뒤에 시작)로만 — 스냅숏 하나의 줄 해시 부재로는 열리지 않는다
                if o is not None or a not in earlier:
                    out[a] = (a, "legacy")
                continue
            hit = False
            for anchors, p in reverts:
                if a not in anchors:
                    continue
                er = p.get("expect_round")
                if isinstance(er, bool) or not isinstance(er, int):
                    continue
                if n is None:   # 없던 절로 되돌림 — 그 사이 엔진이 이 묶음에 쓴 줄이 문서에 남아 있어야 한다
                    hit = ("expect_hash" in p and p["expect_hash"] is None
                           and _engine_lines_kept(_window_lines(st, h, er, r), group_new))
                else:
                    hit = _log_change_ok(st, h, n.get("line_hashes"), p.get("expect_line_hashes"), er, r, group_new)
                if hit:
                    break
            if hit:
                out[a] = (a, "revert")
            elif n is None:
                continue
            elif o is None:
                if a in earlier:
                    continue
                if _log_change_ok(st, h, n.get("line_hashes"), [], r - 1, r, group_new):
                    out[a] = (a, "creation")
                else:
                    closed(a, h, [], n, group_new)
            elif _log_change_ok(st, h, n.get("line_hashes"), o.get("line_hashes"), r - 1, r, group_new):
                out[a] = ("append-only", "append")
            else:
                closed(a, h, o.get("line_hashes"), n, group_new)
    return out


# ── 범위(scope) 검증 — 기록할 때 한 함수(`scope_problem`), 쓸 때 울타리 ─────────────────────────
# `related:<D>=…` · `append-only` · `closed-log` 는 엔진이 «면제 사유 라벨» 로만 쓰는 글자다. 리뷰어가 쓴 edit_scope ·
# permit · fix 범위로 들어오면 라벨 위조이므로 거부한다 — `related:` 를 쓰는 것은 declare-related 뿐이다.
RESERVED_SCOPES = ("append-only", "closed-log")   # "#__doc__" 는 머리 없는 문서의 실제 앵커이기도 하다 — 예약하지 않는다


def scope_label_problem(scope):
    """범위 글자가 면제 라벨을 흉내 내는가 — 그렇다면 이름 있는 사유, 아니면 None."""
    if not isinstance(scope, str) or not scope.strip():
        return "scope_invalid"
    t = scope.strip()
    if t.startswith("related:") or t in RESERVED_SCOPES:
        return "scope_label_forged"
    return None


def scope_target(scope) -> str:
    return scope.split(":", 1)[1] if scope.startswith("insert-after:") else scope


def scope_problem(scope, sections, prof, *, immutable_lineage):
    """범위 한 개를 기록할 때의 검증 — decide(edit_scope → permit) · declare-related · check-intent(두 계약)가 부른다.
    라벨 위조 · 스냅숏에 없는 앵커 · 울타리 절(불변 · 결정 기록 · 미룸)을 이름 있는 사유로 거부한다. 통과면 None.
    insert-after 는 기준 앵커로 잰다 — 끼워 넣은 절은 그 기준 절 뒤에 들어간다. 불변은 `immutable_lineage`
    (`lineage_anchors(…, "immutable", …)`)를 합친다."""
    why = scope_label_problem(scope)
    if why:
        return why
    ins = scope.startswith("insert-after:")
    t = scope_target(scope)
    imm = set(anchors_matching(prof["immutable"], sections)) if prof["immutable"] else set()
    if t in imm or t in immutable_lineage:
        return "insert_after_immutable" if ins else "anchor_immutable"
    known = {s["anchor"] for s in sections}
    if t != PREAMBLE and t not in known:
        return "insert_after_unresolved" if ins else "anchor_unresolved"
    if t in _log_section_anchors(prof, sections):
        return "insert_after_log_section" if ins else "anchor_log_section"
    return None


def _appended_only(old_sec, new_sec) -> bool:
    """불변 절의 「새 항목만 추가」 — 옛 줄 해시 목록이 새 목록의 앞부분과 같고, 덧붙은 꼬리의 첫 내용 줄(빈 줄은 건너뜀)이
    0열 `- ` 항목(`item_marks` 가 `1`)일 때만 참. 줄 해시나 표시가 없는 절(불변이 아닌 절 · 옛 원장)은 거짓 — 바뀜으로 본다."""
    o, n = old_sec.get("line_hashes"), new_sec.get("line_hashes")
    marks = new_sec.get("item_marks")
    if not isinstance(o, list) or not isinstance(n, list):
        return False
    old_marks = old_sec.get("item_marks")
    if not isinstance(marks, str) or len(marks) != len(n):
        return False
    if not isinstance(old_marks, str) or len(old_marks) != len(o):
        return False   # 표시 없는 옛 원장은 닫힌 쪽
    if not (len(n) > len(o) and n[:len(o)] == o):
        return False
    first = next((i for i in range(len(o), len(n)) if n[i] != _BLANK_LINE_HASH), None)
    return first is not None and marks[first] == "1"


def diff_snapshots(old: dict, new: dict, exempt_scopes, fence=(), log_anchors=None, log_exempt=None) -> dict:
    """두 스냅숏의 헤딩 단위 변경. 두 쪽 다 머리 없으면 변경 전부가 `#__doc__` 면제다. 한쪽만 머리 없는 전이에서는
    `fence`(울타리 절) 앵커가 통째 면제에서 빠진다 — 면제 집합에 없으면 changed 다. `log_anchors`(결정 기록 · 미룸 절)가
    오면 그 절은 면제 집합 · 덧붙이기만 규칙을 보지 않고 `log_exempt`(줄 출처 판정 `_log_verdicts` 의 라벨)만 본다."""
    os_, ns = old.get("sections", []), new.get("sections", [])
    om = {s["anchor"]: s for s in os_}
    nm = {s["anchor"]: s for s in ns}
    both_headingless = bool(old.get("headingless") and new.get("headingless"))
    headingless = bool(old.get("headingless") or new.get("headingless"))
    fence = set(fence or ())
    logs = set(log_anchors) if log_anchors is not None else set()
    log_exempt = dict(log_exempt or {})
    ex = {}
    for sc in exempt_scopes or []:
        for a in resolve_scope(sc, os_, ns):
            if sc.startswith("related:") and a in ex:
                continue   # 같은 앵커의 직접 permit · fix 사유가 신고보다 앞선다 — 라벨이 엉뚱한 결정을 주장하지 않게
            ex[a] = sc
    changed, exempt_applied = [], []

    def rec(anchor, kind, title, oh, nh):
        item = {"anchor": anchor, "kind": kind, "title": title, "old_hash": oh, "new_hash": nh,
                "evidence": "섹션 '%s' (%s) %s — hash %s→%s" % (title, anchor, kind, oh or "∅", nh or "∅")}
        if both_headingless:
            item["scope"] = DOC_ANCHOR
            exempt_applied.append(item)
        elif anchor in logs:
            if anchor in log_exempt:
                item["scope"] = log_exempt[anchor]
                if item["scope"] == "append-only":
                    item["kind"] = "appended"
                    item["evidence"] = "섹션 '%s' (%s) 끝에 엔진이 쓴 줄만 더해짐" % (title, anchor)
                elif item["scope"] == "closed-log":
                    item["evidence"] = "섹션 '%s' (%s) 마지막 계수 줄 아래에 리뷰가 닫힌 뒤 손으로 더한 줄 — 기록으로 읽음" % (title, anchor)
                exempt_applied.append(item)
            else:
                changed.append(item)
        elif anchor in ex:
            sc = ex[anchor]
            item["scope"] = sc.split("=", 1)[0] if sc.startswith("related:") and "=" in sc else sc
            exempt_applied.append(item)
        elif headingless and anchor not in fence:
            item["scope"] = DOC_ANCHOR
            exempt_applied.append(item)
        else:
            changed.append(item)

    for a, s in nm.items():
        if a not in om:
            rec(a, "added", s["title"], None, s["hash"])
        elif om[a]["hash"] != s["hash"]:
            if a not in logs and _appended_only(om[a], s):
                exempt_applied.append({"anchor": a, "kind": "appended", "title": s["title"],
                                       "old_hash": om[a]["hash"], "new_hash": s["hash"], "scope": "append-only",
                                       "evidence": "섹션 '%s' (%s) 끝에 줄만 더해짐" % (s["title"], a)})
            else:
                rec(a, "modified", s["title"], om[a]["hash"], s["hash"])
    for a, s in om.items():
        if a not in nm:
            rec(a, "removed", s["title"], s["hash"], None)
    return {"headingless": headingless, "changed": changed, "exempt_applied": exempt_applied}


def _snapshot_ok(snap) -> bool:
    if not isinstance(snap, dict) or not isinstance(snap.get("sections"), list):
        return False
    return all(isinstance(s, dict) and isinstance(s.get("anchor"), str) and isinstance(s.get("hash"), str)
               and "title" in s for s in snap["sections"])


def snapshot_at(st, k) -> dict:
    """원장의 라운드 k 스냅숏 — 없거나 모양이 틀리면 `snapshot_missing`."""
    snap = (st.get("snapshots") or {}).get(str(k))
    if not _snapshot_ok(snap):
        raise LedgerCorrupt("snapshot_missing", round=k)
    return snap


PERMIT_KINDS = ("apply", "revert")


def _permit_fields(did, p):
    """permit 의 (라운드, 종류, 앵커 목록, finding id) — 모양이 틀리면 `permit_corrupt`. 관측과 면제가 같은 판정을 쓴다."""
    try:
        k, kind, anchors, fid = int(p["round"]), p["kind"], p["apply_anchors"], p["finding_id"]
    except (TypeError, KeyError, ValueError):
        raise LedgerCorrupt("permit_corrupt", decision_id=did)
    if (kind not in PERMIT_KINDS or not isinstance(anchors, list) or not anchors
            or not all(isinstance(x, str) for x in anchors)):
        raise LedgerCorrupt("permit_corrupt", decision_id=did)
    return k, kind, anchors, fid


def exempt_scopes(st, prof, r) -> list:
    """라운드 r 의 얼림 면제 집합(설계 §7 예외 ①②③) — 라운드 r−1 에 통과한 fix 의 범위 ∪ 라운드 r 의 **모든**
    permit 앵커(와 거기 묶인 신고 절) ∪ 프로필 `decision_log` · `defer_target` 절을 «만드는» 라운드의 헤딩 앵커.
    permit 은 소비 여부와 무관하다: 라운드 r 의 diff 가 정의되는 시점(라운드 r 시작)에는 전부 미소비였고, `finalize` 는
    관측으로 소비한 **뒤** 얼림 diff 를 계산하므로 소비된 permit 을 빼면 허가된 편집이 `frozen_change` 로 둔갑한다.

    울타리(`round_fence`)가 여기서 면제를 정한다: 면제 라벨을 흉내 내는 글자와 울타리 절로 풀리는 범위(직접 · insert-after 기준 ·
    라운드 r−1/r 스냅숏에서 풀린 앵커)는 어디서 기록됐든 면제에 들지 못한다. 울타리 절이 드는 길은 도출 규칙뿐이다 —
    결정 기록 · 미룸 절을 만드는 라운드의 헤딩, 원래 글자로 정확히 되돌린 원복 permit 의 앵커(새 해시 = `expect_hash`),
    결정 기록 · 미룸 절은 줄 출처 판정(`_log_verdicts`)이 지나가게 한 것만(만드는 라운드 · 원복 · 옛 원장 — 덧붙이기는
    `diff_snapshots` 가 그 판정의 라벨로 본다). 불변 절의 덧붙인 줄은 `diff_snapshots` 의 «덧붙이기만 허용» 이 본다."""
    snaps = st.get("snapshots") or {}
    old_secs = (snaps.get(str(r - 1)) or {}).get("sections") or []
    new_secs = (snaps.get(str(r)) or {}).get("sections") or []
    fence = round_fence(st, prof, r)
    logs = _log_section_anchors(prof, old_secs) | _log_section_anchors(prof, new_secs)
    new_hash = {s["anchor"]: s.get("hash") for s in new_secs}

    def allowed(sc):
        if scope_label_problem(sc):
            return False
        return scope_target(sc) not in fence and not (resolve_scope(sc, old_secs, new_secs) & fence)

    out = []
    for i, s in enumerate(st.get("applied_scopes") or []):
        try:
            sr, scope = int(s["round"]), s["scope"]
        except (TypeError, KeyError, ValueError):
            raise LedgerCorrupt("applied_scope_corrupt", index=i)
        if not isinstance(scope, str):
            raise LedgerCorrupt("applied_scope_corrupt", index=i)
        if sr == r - 1 and allowed(scope):
            out.append(scope)
    for did, p in (st.get("permits") or {}).items():
        k, kind, anchors, _fid = _permit_fields(did, p)
        if k != r:
            continue
        for x in anchors:
            if allowed(x):
                out.append(x)
            elif (kind == "revert" and x in fence and x not in logs and "expect_hash" in p
                  and new_hash.get(x) == p["expect_hash"]):
                out.append(x)   # 원래 글자로 정확히 되돌린 불변 절 — 진짜 복원만
        if kind == "apply":
            rel = [x for x in (p.get("related_anchors") or []) if isinstance(x, str)]
            out.extend("related:%s=%s" % (did, x) for x in rel if allowed(x))
    out.extend(sc for sc, rule in _log_verdicts(st, prof, r).values() if rule not in ("append", "closed"))
    return sorted(set(out))


def round_diff(st, prof, r) -> dict:
    """라운드 r 의 얼림 diff — 원장의 스냅숏 r−1 → r 와 그 라운드의 면제 집합. 스냅숏이 없으면 `snapshot_missing`."""
    snaps = st.get("snapshots") or {}
    for k in (r - 1, r):
        if not _snapshot_ok(snaps.get(str(k))):
            raise LedgerCorrupt("snapshot_missing", round=k, diff_round=r)
    logs = (_log_section_anchors(prof, snaps[str(r - 1)]["sections"])
            | _log_section_anchors(prof, snaps[str(r)]["sections"]))
    verdicts = _log_verdicts(st, prof, r)
    return diff_snapshots(snaps[str(r - 1)], snaps[str(r)], exempt_scopes(st, prof, r), round_fence(st, prof, r),
                          logs, {a: v[0] for a, v in verdicts.items()})


# ── 문서의 정체 · 문서별 상태 디렉토리 ────────────────────────────────────────
# 문서의 정체는 경로다(훅이 경로로 arm 한다). 비교와 디렉토리 도출은 **같은 정규화**
# 하나를 쓴다 — 절대경로 + 심볼릭 링크 해석(`realpath`). 둘이 다른 정규화를 쓰면 같은
# 문서를 다른 표기로 불렀을 때 같은 디렉토리에 앉고도 `init` 이 거부하거나, 그 반대가 된다.
STATE_SUBDIR = ".docreview"
_KEY_UNSAFE = re.compile(r"[^A-Za-z0-9._-]+")


def doc_identity(doc) -> str:
    return os.path.realpath(doc)


def profile_identity(profile) -> str:
    """프로필의 정체는 이름(파일 stem)이다 — 경로가 아니다. 플러그인 루트가 옮겨져도(버전
    캐시) 같은 프로필은 같은 프로필이다. 호스트마다 상태 루트가 따로라 다른 호스트의 같은
    이름 프로필이 한 디렉토리에서 만나지 않는다."""
    return Path(profile).stem


def state_dir_for(root, doc) -> Path:
    """`<root>/.docreview/<이름표>-<정체 해시 16자>` — 문서 경로의 순수 함수(세션과 무관).
    이름표는 사람이 읽으라고 붙인 파일 stem 이고 유일성은 해시가 진다. 루트 이름이 점으로 시작하는 것은
    옛 정리 코드의 세션 이름 정규식(`^[A-Za-z0-9_-]{8,}$`) 밖에 두기 위해서다."""
    ident = doc_identity(doc)
    label = _KEY_UNSAFE.sub("-", Path(ident).stem).strip("-.")[:40] or "doc"
    digest = hashlib.sha256(os.fsencode(ident)).hexdigest()[:16]
    return Path(root) / STATE_SUBDIR / ("%s-%s" % (label, digest))


# ── 서브커맨드 ───────────────────────────────────────────────────────────
def cmd_state_dir_for(a) -> int:
    # 상대 루트·상대 문서는 cwd 의 함수다(같은 문서가 cwd 마다 다른 자리로 간다) — 거부한다.
    if not a.root or not os.path.isabs(a.root):
        return fail("root_not_absolute", root=a.root)
    if not a.doc:
        return fail("doc_empty")
    if not os.path.isabs(a.doc):
        return fail("doc_not_absolute", doc=a.doc)
    print(state_dir_for(a.root, a.doc))
    return 0


def cmd_init(a) -> int:
    if yaml is None:
        return fail("pyyaml_missing")
    try:
        load_profile(a.profile)
    except ProfileError as e:
        return fail("profile_invalid", detail=str(e))
    # 빈 값은 `Path("")` = cwd 가 되어 cwd 에 원장을 만든다 — 없는 디렉토리로 친다.
    if not a.state_dir:
        return fail("state_dir_missing", state_dir=a.state_dir)
    # 문서의 정체(realpath)가 cwd 의 함수가 되면 같은 문서가 cwd 마다 다른 문서로 읽힌다.
    if not a.doc or not os.path.isabs(a.doc):
        return fail("doc_not_absolute", doc=a.doc)
    d = Path(a.state_dir)
    if not d.is_dir():
        return fail("state_dir_missing", state_dir=str(d))
    p = state_path(d)
    if p.is_file():
        st = load_state(d)
        # 다른 문서의 원장을 이어받으면 그 문서의 라운드·재리뷰 상한·finding·permit·
        # 스냅샷이 이 문서에 섞인다. 거부는 원장을 건드리지 않는다.
        have = st.get("doc")
        if not isinstance(have, str) or doc_identity(have) != doc_identity(a.doc):
            return fail("state_doc_mismatch", state_dir=str(d), state_doc=have, requested_doc=a.doc)
        have = st.get("profile")
        if not isinstance(have, str) or profile_identity(have) != profile_identity(a.profile):
            return fail("state_profile_mismatch", state_dir=str(d), state_profile=have,
                        requested_profile=a.profile)
        _emit({"ok": True, "created": False, "round": st["round"]})
        return 0
    st = _empty(a.doc, a.profile)
    st["_body"] = "# docreview 원장\n"
    save_state(d, st, "init")
    _emit({"ok": True, "created": True, "round": 0})
    return 0


def cmd_profile_check(a) -> int:
    try:
        prof = load_profile(a.profile)
    except ProfileError as e:
        fail("profile_invalid", detail=str(e), profile=a.profile)
        return 2
    pub = {k: v for k, v in prof.items() if k != "body"}
    print(json.dumps(pub, ensure_ascii=False, indent=1))
    return 0


_BLANK_CATEGORIES = ("Cc", "Cf", "Zs", "Zl", "Zp", "Mn", "Me")   # 제어 · 서식(폭 없는 공백 등) · 공백 · 줄 · 문단 구분 ·
# 결합 부호(변형 선택자 포함) — 결합 부호뿐인 글은 보이는 글자가 없다(보이는 글자에 붙으면 그 글자가 남는다)
# 부류로는 글자(Lo · So · Mn)지만 빈칸으로 그려지는 것 — 한글 채움 문자 · 초성/중성 채움 · 점자 빈칸 · 자소 결합자 · 반각 한글 채움 ·
# 크메르 모음 고유 부호 둘
_BLANK_CHARS = frozenset("\u3164\u115f\u1160\u2800\u034f\uffa0\u17b4\u17b5")


def _blank_text(s) -> bool:
    """보이는 글자가 하나도 없다 — 빈 글자 포함."""
    return all(ch in _BLANK_CHARS or unicodedata.category(ch) in _BLANK_CATEGORIES for ch in s)


def _log_groups(prof, sections) -> dict:
    """프로필 `decision_log` · `defer_target` 이 사용자 문서 절이면 {헤딩 줄: 그 절과 하위 절의 앵커} — 엔진이 줄을
    덧붙이는 자리다(덧붙인 줄은 마지막 하위 절 끝에 앉을 수 있다)."""
    out = {}
    for key in ("decision_log", "defer_target"):
        t = prof[key]
        if t.get("kind") == "doc_section":
            ha = heading_anchor(t["heading"])
            grp = out.setdefault(t["heading"].strip(), set())
            for s in sections:
                if s.get("anchor") == ha or ha in (s.get("parents") or []):
                    grp.add(s["anchor"])
    return out


def _log_section_anchors(prof, sections) -> set:
    out = set()
    for grp in _log_groups(prof, sections).values():
        out |= grp
    return out


def snapshot_problem(snap, prof, *, immutable_lineage):
    """라운드 스냅숏이 가드를 끌 모양인가 — (사유, 앵커) 또는 None. 울타리 절(불변 · 결정 기록 · 미룸 ·
    `immutable_lineage` 의 불변 계보)은 줄 해시가 있어야 하고(덧붙이기 · 줄 출처 판정의 재료), 머리 없음 표지는 절 목록과
    맞아야 한다(둘 다 머리 없으면 통째 면제다)."""
    if not isinstance(snap, dict) or not _snapshot_ok(snap):
        return ("shape", [])
    secs = snap["sections"]
    is_doc = [s["anchor"] == DOC_ANCHOR for s in secs]
    if not (all(is_doc) if snap.get("headingless") else not any(is_doc)):
        return ("headingless_mismatch", sorted(s["anchor"] for s in secs if s["anchor"] != DOC_ANCHOR))
    fence = fence_anchors(prof, secs) | set(immutable_lineage)
    missing = sorted(s["anchor"] for s in secs if s["anchor"] in fence
                     and not (isinstance(s.get("line_hashes"), list)
                              and all(isinstance(h, str) for h in s["line_hashes"])))
    return ("fence_line_hashes_missing", missing) if missing else None


def cmd_begin_round(a) -> int:
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    try:
        cfg = _cfg.resolve(prof, {"detectors": a.detectors}, os.environ)
    except _cfg.ConfigInvalid as e:
        fail("config_invalid", name=e.name, value=str(e.raw), where=e.where, allowed=_cfg.allowed_range(e.name))
        return 2
    cap = cfg["rereview_cap"]["value"]
    text, why = read_ledger_doc(st.get("doc"))
    if text is None:   # 원장을 바꾸기 전에 멈춘다 — 옮기거나 지운 문서로 빈 라운드를 열지 않는다
        fail("doc_unreadable", doc=st.get("doc"), why=why)
        return 2
    snap = parse_sections(text)
    snap["doc"] = st["doc"]
    imm_lineage = lineage_anchors(st, prof, "immutable", int(st["round"]))   # 직전 라운드까지의 불변 계보
    bad = snapshot_problem(snap, prof, immutable_lineage=imm_lineage)
    if bad:   # 원장을 바꾸기 전에 멈춘다
        fail("snapshot_invalid", why=bad[0], anchors=bad[1])
        return 2
    n = int(st["round"]) + 1
    if a.extra_approval is not None and _blank_text(a.extra_approval):
        fail("extra_approval_blank")   # 빈 글자나 보이지 않는 글자뿐인 승인은 승인이 아니다
        return 2
    if bool(a.extra_approval) != bool(a.extra_approval_source):
        fail("extra_approval_source_missing" if a.extra_approval else "extra_approval_missing")
        return 2
    unused_note = ""
    if n <= 1 + cap:
        rr = n - 1
        if a.extra_approval:
            unused_note = ", 추가 승인 값이 왔지만 상한 아래라 쓰지 않았다"
    else:
        if not a.extra_approval:
            _emit({"ok": False, "reason": "cap_reached", "round": n - 1,
                   "rereview_count": st["rereview_count"]})
            return 3
        rr = max(int(st["rereview_count"]), cap)   # 재리뷰 횟수는 줄지 않는다 — 상한을 낮춰도
        st["extra_rounds"].append({"round": n, "quote": a.extra_approval, "source": a.extra_approval_source})
    st["round"] = n
    st["rereview_count"] = rr
    if "engine_lines_since" not in st:   # 옛 원장 — 엔진 줄 기록이 이 라운드부터 시작한다(그 전 줄은 출처를 잴 수 없다)
        st["engine_lines_since"] = n
        st.setdefault("engine_lines", [])
    imm = set(anchors_matching(prof["immutable"], snap.get("sections", []))) if prof["immutable"] else set()
    imm |= imm_lineage
    imm_items = set(imm)   # item_marks 를 옮기는 절 — 불변 절(계보 포함)만
    imm |= _log_section_anchors(prof, snap.get("sections", []))
    secs = []
    for s in snap.get("sections", []):
        row = {k: s.get(k) for k in ("anchor", "title", "level", "hash", "parents")}
        if s.get("anchor") in imm and isinstance(s.get("line_hashes"), list):
            row["line_hashes"] = list(s["line_hashes"])   # 불변 절 · 결정 기록 · 미룸 절에만 — 원장 크기
            if s.get("anchor") in imm_items and isinstance(s.get("item_marks"), str):
                row["item_marks"] = s["item_marks"]   # 「새 항목만 추가」를 재는 절만 — 결정 기록 · 미룸 절은 제외
        secs.append(row)
    st["snapshots"][str(n)] = {"headingless": bool(snap.get("headingless")), "sections": secs}
    st["rounds"].setdefault(str(n), {"open_lineages": [], "progress": 0, "route_report": None})
    st["rounds"][str(n)]["config"] = cfg
    save_state(a.state_dir, st, "begin-round (rereview_count=%d%s%s)"
               % (rr, ", extra" if n > 1 + cap else "", unused_note))
    # 라운드 시작 표식 — codex · critic 산출물이 이보다 먼저 쓰였으면 직전 라운드 것이다
    # (`docreview_route._round_staleness`). 프로세스 시계가 아니라 방금 쓴 상태 파일의
    # mtime 을 쓴다: 같은 디렉토리의 codex 파일도 같은 파일시스템 시계로 찍히므로 해상도가
    # 같은 눈금이다.
    st["rounds"][str(n)]["started_mtime_ns"] = state_path(a.state_dir).stat().st_mtime_ns
    save_state(a.state_dir, st)
    _emit({"ok": True, "round": n, "rereview_count": rr, "config": cfg})
    return 0


# ── 전이 ────────────────────────────────────────────────────────────────
PUBLIC_FIELDS = ("id", "lineage", "bucket", "supersedes", "origin", "layer", "category", "anchor",
                 "disposition", "summary", "edit_scope", "blocks", "evidence",
                 # 갈래 2 — top-level 이다. `decision_view` 통로는 disposition == "decide"
                 # 에만 열리므로(docreview_route.py `_remap_blocks` 의
                 # `if it["disposition"] == "decide":` 게이트) 그쪽에만
                 # 실으면 fix·defer·ask 로 난 항목의 대체안이 원장에 한 글자도 안 남는다.
                 "replacement", "if_unfixed",
                 "decision_view", "state", "promotion", "promoted_from", "immutable", "kind",
                 "detector", "contradicts")


GateRow = collections.namedtuple("GateRow", "name ledger pred open blocks render")

# ── 상태 축의 정본 ──────────────────────────────────────────────────────────
# 한 항목이 「열려 있는가(계보·stagnation) · 승인을 막는가 · 게이트에 보이는가」는
# 이 표 하나가 정한다. 설계 §6.4 「공통 뿌리 — 상태 축의 열거」: 같은 사실을 세 곳이
# 각자 열거하면 그 열거들이 어긋나고 어긋난 자리가 곧 fail-open 이다. 상태를 늘리는
# 사람은 이 표에 행을 더하고, 차단 행이면 렌더러 이름을 반드시 채운다 —
# test_docreview_gate_visibility.sh 가 「차단 집합 ⊆ 가시성 집합」을 별도 단언으로
# 재므로(Ruling 26/29 — C1 재발 방지: 가시성 코퍼스 등식 하나만으로는 이 포함관계를
# 안 잰다, 실측으로 걸렸다) 렌더러 없는 차단 행은 그 락에서 즉시 RED 다. 표 자체의
# 다섯 열(name·ledger·open·blocks·render) 이 흔들리는 것은 같은 락의 리터럴 증인
# 표(Ruling 29)가 잡는다.
#
# `render` 가 None 인 행은 «보이지 않아도 되는» 행이다. 오늘 그런 행은 없다 —
# 비차단 행도 승인 게이트가 한 번은 보여준다(설계 §8.2). None 을 남겨 두는 것은
# 미래에 정말로 안 보여도 되는 상태가 생겼을 때의 자리다.
GATE_ROWS = (
    GateRow("open_decide", "decides", lambda r: r["state"] == "open", True, True, "decide"),
    GateRow("adopted", "decides", lambda r: r["state"] == "adopted", True, True, "adopted"),
    GateRow("blocked_expired", "decides",
            lambda r: r["state"] == "expired" and not r.get("superseded_by"), True, True, "expired"),
    GateRow("superseded_expired", "decides",
            lambda r: r["state"] == "expired" and bool(r.get("superseded_by")), True, False, "superseded"),
    GateRow("held_decide", "decides", lambda r: r["state"] == "held", False, False, "held_decide"),
    GateRow("unapplied_fix", "fixes",
            lambda r: r["state"] in ("pending", "intent_passed"), True, True, "unapplied_fix"),
    GateRow("escalated_fix", "fixes", lambda r: r["state"] == "escalated", True, True, "escalated_fix"),
    GateRow("held_fix", "fixes", lambda r: r["state"] == "held", True, False, "held_fix"),
    GateRow("blocking_ask_open", "asks",
            lambda r: not r.get("answered") and bool(r.get("blocks")), True, False, "blocking_ask"),
    GateRow("ask_open", "asks",
            lambda r: not r.get("answered") and not r.get("blocks") and not r.get("from_decide"),
            False, False, "ask_open"),
)


def gate_bucket(st, row) -> list:
    return sorted(i for i, r in st[row.ledger].items() if row.pred(r))


def is_open(st, fid) -> bool:
    if fid not in st["findings"]:
        return False
    for row in GATE_ROWS:
        if not row.open:
            continue
        r = st[row.ledger].get(fid)
        if r is not None and row.pred(r):
            return True
    return False


def _is_reraise_successor(st, fid) -> bool:
    """이 id 를 `superseded_by` 로 가리키는 만료 항목이 있는가 — 즉 승계된 의무를 지는가."""
    return any(d.get("superseded_by") == fid for d in st["decides"].values())


# ── 선택지 축의 정본 (설계 §6.4 알려진 한계 (a)) ───────────────────────────────
# 상태 축(GATE_ROWS)이 「열려 있는가·막는가·보이는가」를 한 표로 모으듯, 이 함수쌍은
# 「이 decide 에 실제로 받아들여지는 재결정이 무엇인가」를 한 곳으로 모은다. 순수
# 부분(`_decide_choices_for`)과 원장을 읽는 래퍼(`decide_choices`)로 가른다 —
# [Task 4 fix round 1 — 리뷰 I1 정정] 원안은 래퍼 하나뿐이었고 `docreview_route.py`
# 의 `_decision_view` 는 "원장에 이 id 가 아직 없다"는 이유로 아예 안 썼다. 그런데
# 그 함수가 정말 못 보는 것은 **이 id 자신의 원장 레코드**뿐이다 — 승계 여부
# (`_is_reraise_successor`)는 전방 포인터가 **바로 그 직전 줄**(`_resolve_ids_and_
# lineage`)에서 이미 대상 레코드(원본, 이 id 가 아니다)에 찍히므로 라우팅 시점에도
# 계산 가능하고, 상태는 `record_findings` 가 몇 줄 뒤 무조건 "open" 으로 적을 값이라
# 호출부가 이미 알고 있다. 순수 부분을 갈라내면 `_decision_view` 는 원장을 몰라도
# `_decide_choices_for("open", _is_reraise_successor(st, it["id"]))` 로 같은 답을
# 낼 수 있다 — 선택지 로직은 여전히 한 곳(이 함수)뿐이고, `decide_choices`(원장
# 래퍼)는 원장에 없는 id 를 «open 인 셈 치는» 승격을 하지 않는다(그 승격은 나중에
# 진짜 모르는 상태를 감추는 쪽으로 작동한다 — 실패는 닫힌 채로 둔다).
def _decide_choices_for(state, is_successor) -> list:
    """선택지 계산의 순수 부분 — 원장 조회 없이 상태·승계 여부만 본다."""
    if state not in ("open", "expired"):
        return []
    if state == "expired" or is_successor:
        return ["adopt", "reject"]          # 보류 없음 — 의무를 넘길 자리가 없다
    return ["adopt", "reject", "hold"]


def _immutable_adopt_anchors(prof, sections, *, immutable_lineage) -> list:
    """불변 절을 겨눈 decide 의 채택이 여는 permit 앵커 — 프로필 fix_anchors 의 절 중 울타리 · 불변 계보 밖."""
    fence = fence_anchors(prof, sections) | set(immutable_lineage)
    return [x for x in anchors_matching(prof["fix_anchors"], sections) if x not in fence]


def _adopt_problem_for(st, prof, kind, immutable, edit_scope, anchor):
    if kind == "post":
        return None
    if prof is None:
        try:
            prof = load_profile(st["profile"])
        except (ProfileError, OSError, ValueError, getattr(yaml, "YAMLError", ProfileError)):
            return ("profile_unreadable", str(st.get("profile")))
    secs = ((st.get("snapshots") or {}).get(str(st.get("round"))) or {}).get("sections") or []
    imm_lineage = lineage_anchors(st, prof, "immutable", int(st.get("round") or 0))
    if immutable:
        return None if _immutable_adopt_anchors(prof, secs, immutable_lineage=imm_lineage) else ("no_fix_anchor", "")
    sc = edit_scope or anchor
    why = scope_problem(sc, secs, prof, immutable_lineage=imm_lineage)
    return (why, sc) if why else None


def adopt_problem(st, fid, prof=None):
    """이 decide 의 「고친다(채택)」가 열 permit 범위의 문제 — (사유, 범위) 또는 None. `cmd_decide` 의 거부 ·
    `decide_choices` · 게이트 렌더 · 라우팅의 선택지(`offered_choices_for`)가 같은 판정을 쓴다. 사후(post) 결정의
    채택은 permit 을 열지 않으므로 문제가 없다."""
    d = st["decides"].get(fid) or {}
    f = st["findings"].get(fid) or {}
    return _adopt_problem_for(st, prof, d.get("kind"), d.get("immutable"), f.get("edit_scope"), f.get("anchor"))


def offered_choices_for(st, it) -> list:
    """라우팅 시점(이 id 가 아직 원장에 없다)의 선택지 — 곧 «open» 으로 적힐 항목의 `_decide_choices_for` 에서
    `decide_choices` 와 같은 채택 거름을 한다(fin.json 의 선택지 = decide 가 받는 것)."""
    ch = _decide_choices_for("open", _is_reraise_successor(st, it["id"]))
    if "adopt" in ch and _adopt_problem_for(st, None, it.get("kind") or "pre", bool(it.get("immutable")),
                                            it.get("edit_scope"), it.get("anchor")):
        ch = [c for c in ch if c != "adopt"]
    return ch


def decide_choices(st, fid) -> list:
    """이 항목에 «실제로 받아들여지는» 재결정 선택지 목록 — 원장에서 상태를 읽는 래퍼.
    `cmd_decide` 의 거부 술어와 `_rg_decide`(render_gate 의 「대안:」 줄)·`_rg_expired`
    가 이 래퍼를 쓴다. 원장에 id 가 아직 없으면(예: 이 라운드에 막 채번됐지만 아직
    `record_findings` 전인 id) 상태를 모른다 — `open` 으로 승격하지 않고 빈 리스트를
    낸다(fail-closed). 원장에 있다는 사실 없이 상태를 안다고 «주장»할 수 있는 유일한
    호출부는 `_decision_view` 하나뿐이고, 그 자리는 이 래퍼가 아니라 `_decide_choices_for`
    를 직접 쓴다(위 헤더 참조)."""
    d = st["decides"].get(fid)
    if d is None:
        return []
    ch = _decide_choices_for(d.get("state"), _is_reraise_successor(st, fid))
    if "adopt" in ch and adopt_problem(st, fid):   # decide 가 거부할 채택은 내지 않는다(제안 = 수용)
        ch = [c for c in ch if c != "adopt"]
    return ch


def open_lineages(st) -> set:
    """열린 항목(`is_open`)이 하나라도 있는 계보."""
    return {st["findings"][f]["lineage"] for f in st["findings"] if is_open(st, f)}


def _refresh_open_lineages(st, n) -> None:
    r = st["rounds"].setdefault(str(n), {"open_lineages": [], "progress": 0, "route_report": None})
    r["open_lineages"] = sorted(open_lineages(st))


def _record_advice(st, it, n, counts, seen) -> None:
    """참고(advisory) 항목 — `advice` 원장에 버킷(층|축|앵커) 키로 적는다. 이전 라운드(항목의 `round` < n) 또는
    이번 호출의 앞 항목(`seen`)이 올린 버킷은 목록에 다시 올리지 않고 `repeat` 로만 센다(1회 규칙). 같은 라운드를
    다시 finalize 하면 그 라운드가 올린 버킷은 다시 `listed` 로 세고 `shown` · `sunk` 는 그대로 둔다(멱등). 원장
    키는 필요할 때만 생긴다 — 표지가 없는 프로필의 원장 파일은 바이트 단위로 현행이다(골든)."""
    st["findings"][it["id"]]["route"] = "advice"
    ledger = st.setdefault("advice", {})
    b = it.get("bucket") or it["id"]
    prior = ledger.get(b)
    if b in seen or (prior is not None and int(prior["round"]) < n):
        counts["repeat"] += 1
    else:
        ledger[b] = {"id": it["id"], "round": n, "layer": it.get("layer"), "category": it.get("category"),
                     "anchor": it.get("anchor"), "summary": it.get("summary"),
                     "replacement": it.get("replacement"),
                     "shown": bool(prior and prior.get("shown")), "sunk": bool(prior and prior.get("sunk"))}
        counts["listed"] += 1
    seen.add(b)


def record_findings(st, findings, n) -> dict:
    """라우팅이 끝난 finding 목록을 원장에 적는다 (route.finalize 와 record-findings CLI 가 부른다).

    `route: advice` 표지를 단 항목은 decides · fixes · asks 대신 `advice` 원장에 간다(`_record_advice`). 낸 값은
    그 계수 {"listed", "repeat"} — 표지 없는 항목만 온 라운드는 둘 다 0 이다."""
    counts = {"listed": 0, "repeat": 0}
    seen = set()
    for it in findings:
        fid = it["id"]
        st["findings"][fid] = {k: it.get(k) for k in PUBLIC_FIELDS}
        if it.get("state") == "rejected":
            continue
        if it.get("route") == "advice":
            _record_advice(st, it, n, counts, seen)
            continue
        d = it.get("disposition")
        if d == "decide":
            st["decides"][fid] = {"state": "open", "kind": it.get("kind") or "pre",
                                  "immutable": bool(it.get("immutable")),
                                  "prev_hash": it.get("prev_hash"), "round": n}
        elif d == "fix":
            st["fixes"][fid] = {"state": "pending", "round": n, "scope": None}
        elif d == "ask":
            st["asks"][fid] = {"answered": False, "blocks": list(it.get("blocks") or []), "round": n}
    for _fid, a in st["asks"].items():
        if a.get("answered"):
            continue
        for b in a.get("blocks") or []:
            fx = st["fixes"].get(b)
            if fx and fx["state"] == "pending":
                fx["state"] = "held"
    _refresh_open_lineages(st, n)
    return counts


def _section_span(lines, heading, own=False):
    """그 헤딩 절의 (헤딩 줄 번호, 끝 줄 번호) — 끝은 절 끝의 빈 줄을 걷은 자리다. 헤딩이 없으면 None.
    `own` 이면 절은 첫 하위 헤딩에서 끊긴다(헤딩 자신의 본문만). 닫힌 코드 블록 안의 줄은 헤딩이 아니다. 끝까지 닫히지
    않은 블록 안의 줄은 헤딩으로 본다 — 안 그러면 쓸 때마다 같은 헤딩이 새로 생기고, 줄이 뒤 절에 들어간다."""
    level = len(heading) - len(heading.lstrip("#"))
    fenced = fence_scan(lines)[0]
    idx = next((i for i, l in enumerate(lines) if i not in fenced and l.strip() == heading.strip()), None)
    if idx is None:
        return None
    end = len(lines)
    for j in range(idx + 1, len(lines)):
        if j in fenced:
            continue
        m = re.match(r"^(#{1,6})[ \t]+", lines[j])
        if m and (own or len(m.group(1)) <= level):
            end = j
            break
    while end > idx + 1 and lines[end - 1].strip() == "":
        end -= 1
    return idx, end


def section_body(path: Path, heading: str):
    """그 헤딩 절의 본문 줄(헤딩 다음부터 절 끝의 빈 줄 앞까지 · 하위 절 포함). 파일이나 헤딩이 없으면 None."""
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8").split("\n")
    span = _section_span(lines, heading)
    return None if span is None else lines[span[0] + 1:span[1]]


def _write_atomic(path: Path, text: str) -> None:
    """사용자 문서 쓰기 — 인코딩을 먼저 끝내고 같은 디렉토리의 임시 파일에 쓴 뒤 `os.replace` 로 바꾼다. 어느 단계가
    실패해도 원본 바이트는 그대로다(`write_text` 는 인코딩 전에 파일을 자른다). 심볼릭 링크는 가리키는 파일을 바꾸고,
    기존 파일의 권한 비트를 잇는다."""
    data = text.encode("utf-8")
    target = Path(os.path.realpath(str(path)))
    tmp = target.with_name(".%s.%s.tmp" % (target.name, os.urandom(4).hex()))
    try:
        fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        if target.exists():
            os.chmod(str(tmp), target.stat().st_mode & 0o7777)
        os.replace(str(tmp), str(target))
    except BaseException:
        try:
            os.unlink(str(tmp))
        except OSError:
            pass
        raise


def append_under_heading(path: Path, heading: str, line: str, own=False) -> None:
    """append-only: 그 헤딩 절의 끝에 한 줄(`own` 이면 첫 하위 헤딩 앞 — 헤딩 자신의 본문 끝). 헤딩이 없으면 파일
    끝에 헤딩부터 만든다. 쓰기는 원자적이다(`_write_atomic`)."""
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    lines = text.split("\n")
    span = _section_span(lines, heading, own)
    if span is None:
        text = text.rstrip("\n") + "\n\n" + heading.strip() + "\n\n" + line + "\n"
        _write_atomic(path, text)
        return
    end = span[1]
    lines[end:end] = [line]
    if end + 1 < len(lines) and lines[end + 1].strip() != "":
        lines[end + 1:end + 1] = [""]
    _write_atomic(path, "\n".join(lines))


def engine_append(st, path, heading, line, own=False, kind=None) -> None:
    """`append_under_heading` 에 줄 출처 기록을 더한다 — 원장의 문서에 쓴 줄(절을 만들면 헤딩 줄도)의 해시를
    `engine_lines` 에 쌓는다. `kind` 를 주면 `line` 의 줄(헤딩 줄 말고)에 그 표지를 단다 — 계수 줄은 `count`.
    부르는 쪽이 원장을 저장한다."""
    p = Path(path)
    text = p.read_text(encoding="utf-8") if p.is_file() else ""
    created = _section_span(text.split("\n"), heading, own) is None
    append_under_heading(p, heading, line, own)
    if not isinstance(st.get("doc"), str) or doc_identity(str(p)) != doc_identity(st["doc"]):
        return
    rec = st.setdefault("engine_lines", [])
    n = int(st["round"])
    if created:
        rec.append({"round": n, "heading": heading.strip(), "hash": _line_hash(heading.strip())})
    for x in line.split("\n"):
        if x.strip():
            e = {"round": n, "heading": heading.strip(), "hash": _line_hash(x)}
            if kind:
                e["kind"] = kind
            rec.append(e)


def _log_line(entry, f) -> str:
    o = _cfg.one_line_field

    def q(x):   # 요약 앞의 칸 — 큰따옴표는 선택지 문구를 여닫는 둘뿐이어야 엔진 줄 문법이 뒤 칸을 읽는다
        return o(x).replace('"', "\u201d")
    s = "- %s · r%d · %s · %s · \"%s\"" % (q(entry["decision_id"]), int(entry["round"]), q(entry["choice"]),
                                                       ", ".join(q(x) for x in entry["finding_ids"]), q(entry["quote"]))
    if entry.get("supersedes"):
        s += " · supersedes %s" % q(entry["supersedes"])
    return s + " — " + o(f.get("summary") or "")


def cmd_record_findings(a) -> int:
    st = load_state(a.state_dir)
    data = json.loads(Path(a.json).read_text(encoding="utf-8"))
    findings = data.get("findings") if isinstance(data, dict) else data
    if not isinstance(findings, list):
        return fail("findings_not_list")
    record_findings(st, findings, int(st["round"]))
    save_state(a.state_dir, st, "record-findings (%d)" % len(findings))
    _emit({"ok": True, "recorded": len(findings)})
    return 0


def cmd_exempt_anchors(a) -> int:
    """이번 라운드의 얼림 면제 집합(`exempt_scopes` 의 현재 라운드 값)."""
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    try:
        out = exempt_scopes(st, prof, int(st["round"]))
    except LedgerCorrupt as e:
        return fail(e.reason, **e.extra)
    print(json.dumps(out, ensure_ascii=False))
    return 0


DECLARE_REFUSALS = (
    ("scope_label_forged", ("scope_invalid", "scope_label_forged")),
    ("anchor_not_in_snapshot", ("anchor_unresolved", "insert_after_unresolved")),
    ("anchor_immutable", ("anchor_immutable", "insert_after_immutable")),
    ("anchor_log_section", ("anchor_log_section", "insert_after_log_section")),
)


def cmd_declare_related(a) -> int:
    """「고친다」 결정 때문에 함께 고친 절을 그 결정의 permit 에 묶는다(AC38). 묶인 절은 permit 라운드의 얼림 면제에
    들되 게이트 · 다음 리뷰어 입력에 보인다 — 숨기는 면제가 아니다."""
    st = load_state(a.state_dir)
    did = a.decision
    entry = next((e for e in st["decision_log"] if e.get("decision_id") == did), None)
    if entry is None:
        return fail("unknown_decision", decision_id=did)
    p = (st.get("permits") or {}).get(did)
    if entry.get("choice") != "adopt" or not p or p.get("kind") != "apply":
        return fail("decision_not_adopted", decision_id=did, choice=entry.get("choice"))
    if p.get("consumed"):
        return fail("permit_consumed", decision_id=did, round=p.get("round"))
    n = int(st["round"])
    try:
        pr = int(p["round"])
    except (TypeError, KeyError, ValueError):
        return fail("permit_corrupt", decision_id=did)
    if pr not in (n, n + 1):   # check-intent 의 permit_round_mismatch 와 같은 뜻 — 낡은 permit 에는 신고를 받지 않는다
        return fail("permit_round_mismatch", decision_id=did, permit_round=pr, round=n)
    try:
        secs = snapshot_at(st, n)["sections"]
        prof = load_profile(st["profile"])
    except LedgerCorrupt as e:
        return fail(e.reason, **e.extra)
    imm_lineage = lineage_anchors(st, prof, "immutable", n)
    probs = [(x, scope_problem(x, secs, prof, immutable_lineage=imm_lineage)) for x in a.anchors]
    for reason, whys in DECLARE_REFUSALS:   # 사유 이름은 이 명령의 것 — 판정은 scope_problem 하나
        bad = [x for x, why in probs if why in whys]
        if bad:
            return fail(reason, anchors=bad, why=dict(probs)[bad[0]])
    bad = [x for x, why in probs if why]
    if bad:   # 위 표에 없는 사유 — 받지 않는다
        return fail("anchor_refused", anchors=bad, why=dict(probs)[bad[0]])
    rel = list(p.get("related_anchors") or [])
    for x in a.anchors:
        if x not in rel and x not in p["apply_anchors"]:
            rel.append(x)
    p["related_anchors"] = rel
    save_state(a.state_dir, st, "declare-related %s %s" % (did, " ".join(a.anchors)))
    _emit({"ok": True, "decision_id": did, "related": rel})
    return 0


def cmd_related_changes(a) -> int:
    """이번 라운드에 결정 때문에 함께 바뀐 절의 목록(읽기 전용) — 탐지 · 재비판의 입력 슬롯용. 결정 이유는 싣지 않는다."""
    st = load_state(a.state_dir)
    g = gate_summary(st)
    bad = [rc for rc in g.get("related_changes") or [] if rc.get("uncountable")]
    if bad:   # 빈 목록과 «셀 수 없음» 은 다른 사실이다
        return fail("related_uncountable", decisions=[{"decision_id": rc["decision_id"], "reason": rc["uncountable"]} for rc in bad])
    titles = {s["anchor"]: s.get("title") for s in ((st["snapshots"].get(str(g["round"])) or {}).get("sections") or [])}
    seen, out = set(), []
    for rc in g.get("related_changes") or []:
        for x in rc["changed"]:
            if x not in seen:
                seen.add(x)
                out.append({"anchor": x, "title": titles.get(x) or x})
    # 출력은 모델 입력 슬롯에 들어간다 — 제목에 든 < > & 가 슬롯을 일찍 닫지 못하게 JSON 이스케이프로 바꾼다
    # (JSON 문자열 안에서만 나오는 글자라 읽은 값은 그대로다).
    text = json.dumps(out, ensure_ascii=False)
    for ch, esc in (("&", "\\u0026"), ("<", "\\u003c"), (">", "\\u003e")):
        text = text.replace(ch, esc)
    print(text)
    return 0


def _expected_lines(st, anchor, h, n):
    """되돌릴 글의 가장 늦은 스냅숏(라운드 n 앞) — (줄 해시, 라운드). h 가 None 이면 그 앵커가 없던 가장 늦은 스냅숏
    (줄 해시 None). 없으면 None."""
    for k in range(n - 1, 0, -1):
        secs = ((st.get("snapshots") or {}).get(str(k)) or {}).get("sections")
        if not isinstance(secs, list):
            continue
        if h is None:
            if not any(isinstance(s, dict) and s.get("anchor") == anchor for s in secs):
                return None, k
            continue
        for s in secs:
            if (isinstance(s, dict) and s.get("anchor") == anchor and s.get("hash") == h
                    and isinstance(s.get("line_hashes"), list)):
                return list(s["line_hashes"]), k
    return None


def revert_hit(st, prof, k, p, anchor) -> bool:
    """원복 permit(라운드 k)이 관측됐는가 — 결정 기록 · 미룸 절은 면제와 같은 줄 출처 판정(`_log_verdicts`),
    그 밖의 절은 그 라운드 스냅숏의 해시 = `expect_hash`."""
    snaps = st.get("snapshots") or {}
    logs = (_log_section_anchors(prof, (snaps.get(str(k - 1)) or {}).get("sections") or [])
            | _log_section_anchors(prof, snapshot_at(st, k)["sections"]))
    if anchor in logs:
        return _log_verdicts(st, prof, k).get(anchor, (None, None))[1] == "revert"
    cur = {s["anchor"]: s["hash"] for s in snapshot_at(st, k)["sections"]}
    return cur.get(anchor) == p.get("expect_hash")


def cmd_decide(a) -> int:
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    d = st["decides"].get(a.id)
    if not d:
        return fail("unknown_decide", id=a.id)
    # 수용 술어는 `decide_choices` 하나로 모은다(설계 §6.4 한계 (a)). rejected · held ·
    # applied 는 이미 누군가 의무를 졌거나 소멸한 것이라 다시 열지 않는다. adopted 도
    # 거부한다 — 그 라운드에 이미 연 permit 이 아직 관측을 기다리는 중이라, 다음
    # 라운드가 스스로 applied 나 expired 로 답한다(재결정할 대상이 아니라 결과를
    # 기다리는 중인 것뿐이다). open·expired 만 재결정을 받되(설계 §6.4 탈출구 — 후속이
    # 끝내 안 생기는 입력에 사용자의 길이 없으면 영구 차단이다), expired 와 재상승
    # 후속(승계된 의무를 진 open)은 「보류」가 빠진다 — 「보류」는 항목을 held 로 내려
    # 어떤 차단 목록에도 안 들게 만들어 «한 번의 보류로 승인이 열린다», expired 에선
    # 탈출구가 아니라 구멍이고 재상승 후속에선 그 구멍이 원본의 차단을 한 홉 건너에서
    # 푼다(§6.4 한계 (a) 그 자체 — 「만료라서 못 한다」와 「승계 의무를 지고 있어서 못
    # 한다」는 다른 사실이라 사유 리터럴도 갈린다).
    allowed = decide_choices(st, a.id)
    if not allowed:
        return fail("decide_not_open", id=a.id, state=d["state"])
    if a.choice == "adopt":
        # permit 이 열 범위는 리뷰어가 쓴 edit_scope 다 — 사용자가 게이트에서 본 것은 finding 의 anchor 다. 범위가 기록 검증
        # (`scope_problem`)을 못 넘으면 permit 을 열지 않고 거부한다(원장 불변). 게이트도 같은 판정으로 채택을 빼고 이유를 보인다.
        prob = adopt_problem(st, a.id, prof)
        if prob:
            return fail("edit_scope_refused", id=a.id, scope=prob[1], why=prob[0])
    if a.choice not in allowed:
        if d["state"] == "expired":
            return fail("decide_hold_not_allowed_for_expired", id=a.id)
        return fail("decide_hold_not_allowed_for_reraise_successor", id=a.id)
    n = int(st["round"])
    f = st["findings"][a.id]
    entry = {"decision_id": "D%d.%d" % (n, len(st["decision_log"]) + 1), "round": n,
             "finding_ids": [a.id], "lineage": f["lineage"], "choice": a.choice, "quote": a.quote}
    prev = [e for e in st["decision_log"] if e.get("lineage") == f["lineage"]]
    if prev:
        entry["supersedes"] = prev[-1]["decision_id"]
    permit = None
    if a.choice == "hold":
        d["state"] = "held"
        st["asks"][a.id] = {"answered": False, "blocks": [], "round": n, "from_decide": True}
        f["disposition"] = "ask"
    elif a.choice == "reject":
        st["rejected_lineages"][f["lineage"]] = {"by": "user", "why": a.quote, "round": n}
        if d.get("kind") == "post":
            d["state"] = "adopted"
            permit = {"kind": "revert", "apply_anchors": [f["anchor"]], "expect_hash": d.get("prev_hash"),
                      "round": n + 1, "finding_id": a.id, "consumed": False}
            base = _expected_lines(st, f["anchor"], d.get("prev_hash"), n)
            if base:   # 되돌릴 글자의 줄 해시(없던 절이면 None)와 그 스냅숏 라운드 — 결정 기록 · 미룸 절의 원복은 이것 + 엔진 줄로 잰다
                permit["expect_line_hashes"], permit["expect_round"] = base
        else:
            d["state"] = "rejected"
    else:  # adopt
        if d.get("kind") == "post":
            d["state"] = "applied"
        else:
            d["state"] = "adopted"
            if d.get("immutable"):
                anchors = _immutable_adopt_anchors(prof, st["snapshots"][str(n)]["sections"],
                                                   immutable_lineage=lineage_anchors(st, prof, "immutable", n))
            else:
                anchors = [f.get("edit_scope") or f["anchor"]]
            permit = {"kind": "apply", "apply_anchors": anchors, "round": n + 1,
                      "finding_id": a.id, "consumed": False}
    if permit:
        st["permits"][entry["decision_id"]] = permit
    d["decision_id"] = entry["decision_id"]
    st["decision_log"].append(entry)
    # 예약과 사용자 결정 중 «먼저 온 하나만» 후속을 만든다(설계 §6.4). 재결정이 왔으므로
    # 이 finding 의 미소비 예약은 폐기한다 — 안 그러면 뒤늦게 소비된 예약이 이미 처리된
    # 계보에 후속을 또 만들어 한 계보에 병렬 의무가 선다.
    st["reraise"] = [r for r in (st.get("reraise") or []) if r["finding_id"] != a.id]
    # 항목이 expired 를 벗어났다 — 낡은 포인터를 지운다(설계 §6.4 규칙②: 사용자
    # 재결정, 그 계보에 새 permit 이 열릴 때 포인터를 비운다). 안 그러면 이 재결정이
    # 다시 만료했을 때 옛 포인터가 그 새 만료를 조용히 풀어버린다.
    d.pop("superseded_by", None)
    if a.log_file:
        heading = prof["decision_log"].get("heading")
        if not heading:
            return fail("profile_decision_log_is_state_only")
        engine_append(st, a.log_file, heading, _log_line(entry, f))
    _refresh_open_lineages(st, n)
    save_state(a.state_dir, st, "decide %s %s" % (a.id, a.choice))
    out = {"ok": True, "decision_id": entry["decision_id"], "state": d["state"], "permit": permit}
    if entry.get("supersedes"):
        out["supersedes"] = entry["supersedes"]
    _emit(out)
    return 0


def cmd_fix(a) -> int:
    if a.event == "intent-pass":   # fix 범위를 기록하는 것은 check-intent(fix 계약) 하나다
        return fail("intent_pass_removed", id=a.id,
                    use="docreview_anchor.py check-intent <id> --intent <scope> --state-dir D")
    st = load_state(a.state_dir)
    fx = st["fixes"].get(a.id)
    if not fx:
        return fail("unknown_fix", id=a.id)
    n = int(st["round"])
    ev = a.event
    if ev == "drop":
        fx["state"] = "dropped"
        st["decision_log"].append({"decision_id": "D%d.%d" % (n, len(st["decision_log"]) + 1), "round": n,
                                   "finding_ids": [a.id], "lineage": st["findings"][a.id]["lineage"],
                                   "choice": "drop", "quote": a.reason or ""})
        if a.log_file:
            prof = load_profile(st["profile"])
            if prof["decision_log"].get("heading"):
                engine_append(st, a.log_file, prof["decision_log"]["heading"],
                              _log_line(st["decision_log"][-1], st["findings"][a.id]))
    elif ev == "hold":
        fx["state"] = "held"
    elif ev == "unhold":
        if fx["state"] == "held":
            fx["state"] = "pending"
    elif ev == "escalate":
        fx["state"] = "escalated"
        reason = a.reason or "check-intent 거부"
        # [Fix round 1 — M7/Ruling 30] 원장(`st["escalated"]`)이 아니라 fix 레코드
        # 자신에도 사유를 남긴다 — 원장은 소비되면 비므로(Task 2) 렌더가 나중 라운드에
        # 읽을 자리가 없어진다(`_rg_escalated_fix` 참조).
        fx["escalate_reason"] = reason
        st["escalated"].append({"finding_id": a.id, "reason": reason, "round": n})
    else:
        return fail("unknown_event", event=ev)
    _refresh_open_lineages(st, n)
    save_state(a.state_dir, st, "fix %s %s" % (a.id, ev))
    _emit({"ok": True, "state": fx["state"]})
    return 0


def cmd_ask(a) -> int:
    st = load_state(a.state_dir)
    ask = st["asks"].get(a.id)
    if not ask:
        return fail("unknown_ask", id=a.id)
    if a.answered:
        ask["answered"] = True
        for b in ask.get("blocks") or []:
            fx = st["fixes"].get(b)
            if fx and fx["state"] == "held":
                fx["state"] = "pending"
    _refresh_open_lineages(st, int(st["round"]))
    save_state(a.state_dir, st, "ask %s answered=%s" % (a.id, bool(a.answered)))
    _emit({"ok": True, "answered": ask["answered"]})
    return 0


def cmd_defer(a) -> int:
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    f = st["findings"].get(a.id)
    if not f or f.get("disposition") != "defer":
        return fail("not_a_defer", id=a.id)
    t = prof["defer_target"]
    if t.get("kind") != "doc_section":
        return fail("profile_has_no_defer_target")
    engine_append(st, a.log_file, t["heading"], "| %s | %s |" % (_cfg.table_cell(a.id), _cfg.table_cell(f.get("summary") or "")))
    f["deferred"] = True
    save_state(a.state_dir, st, "defer %s appended" % a.id)
    _emit({"ok": True})
    return 0


# 사람이 내린 결정 줄(기각 되돌림 · 재결정 · 재분해 등)의 머리 — 줄 머리(`- `)는 엔진이 연다. 이 꼴로 시작하는 줄은
# 엔진 결정 줄(`_log_line`) · brief 원문 앵커 · 목록 · 제목 · 인용 · 번호 표지를 흉내 낸 것이다.
_DECISION_LINE_FORGED = re.compile(r"(?:D\d+\.\d+ · |\*\*S\d+\*\*|[-*+#>|]|\d+[.)])")


def decision_line_problem(line, quote):
    """`log-decision` 입력의 거부 사유(rc 2) 또는 None. 줄은 모델이 쓰는 구조라 엔진이 고칠 글자가 하나라도 있으면
    고치지 않고 거부한다(AC15 의 한 줄 문법을 쓰는 쪽에서 지킨다). 사용자 말은 그대로 싣되 한 줄로 접는다. 계수 줄 머리는
    줄에도 말에도 들이지 않는다 — 그 정본(형제 모듈)이 없으면 `count_prefix_check_unavailable`(호출자가 rc 1)."""
    if _adv is None:   # 계수 줄 머리의 정본이 없으면 그 검사를 건너뛰지 않는다(fail-closed)
        return "count_prefix_check_unavailable"
    count_head = _adv.COUNT_PREFIX.strip()
    if _blank_text(line):
        return "line_blank"
    if _cfg.one_line_field(line) != line:
        return "line_not_one_line"
    if _DECISION_LINE_FORGED.match(line) or count_head in line:
        return "line_marker_forged"
    if _blank_text(quote):
        return "quote_blank"
    if count_head in _cfg.one_line_field(quote):
        return "quote_marker_forged"
    return None


def cmd_log_decision(a) -> int:
    """사람이 내린 결정 한 줄을 프로필 `decision_log` 절 끝에 엔진이 쓰고 그 출처를 원장에 남긴다 — 울타리(결정 기록
    절은 엔진이 쓴 줄만 지나간다)는 그대로 두고, 사람의 결정을 엔진을 거쳐 쓰게 한다. 줄은 `- <줄> — 「<사용자 말>」`."""
    why = decision_line_problem(a.line, a.quote)
    if why == "count_prefix_check_unavailable":
        return fail(why, detail="docreview_advice.py 형제 사본이 이 스크립트 옆에 없다")
    if why:
        fail(why)
        return 2
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    t = prof["decision_log"]
    if t.get("kind") != "doc_section":
        return fail("profile_decision_log_not_doc_section", kind=t.get("kind"))
    if not isinstance(st.get("doc"), str) or doc_identity(a.log_file) != doc_identity(st["doc"]):
        return fail("log_file_not_ledger_doc", log_file=a.log_file, ledger_doc=st.get("doc"))
    path = Path(a.log_file)
    row = "- %s — 「%s」" % (a.line, _cfg.one_line_field(a.quote))
    engine_append(st, path, t["heading"], row)
    save_state(a.state_dir, st, "log-decision")
    _emit({"ok": True, "line": row})
    return 0


def observe_ledger(st, prof, n) -> dict:
    """라운드 n 에서 permit · fix 의 적용을 관측한다 — `observe-diff` CLI 와 `finalize` 가 함께 쓰는 한 함수.

    `round ≤ n` 인 미소비 permit 전부를 각자 **자기 라운드**의 diff(`round_diff(st, prof, p.round)`)로 본다 — 관측을
    건너뛴 라운드(critic 사망으로 6~7단계를 건너뛴 라운드 · finalize 가 거부된 라운드)의 permit 을 뒤 라운드가 그
    라운드의 스냅숏 쌍으로 따라잡는다. `apply` 는 앵커가 그 diff 에 닿았는가, `revert` 는 그 permit 라운드 스냅숏의
    앵커 해시가 `expect_hash` 와 같은가. `intent_passed` fix 도 같다 — 라운드 r(< n)에 통과한 것을 `round_diff(r+1)`
    로 본다. 관측 없이는 만료하지 않는다(R70): 필요한 스냅숏이 없거나 permit 이 파손이면 `LedgerCorrupt` 로 멈추고,
    호출자는 저장하지 않으므로 아무것도 소비되지 않는다.

    따라잡은 `applied` 는 관측한 라운드(n)의 `progress` 로 센다(선택) — stagnation 입력(설계 §8.4)은 「이번 라운드에
    진행이 관측됐는가」이고, 지난 라운드 자리에 적으면 이번 라운드가 진행 0 으로 읽혀 거짓 stagnation 이 선다.

    관측할 것이 없으면 원장을 바꾸지 않는다(`observed` 거짓) — 같은 라운드에 두 번 불려도 둘째는 무동작이다.
    """
    r = st["rounds"].setdefault(str(n), {"open_lineages": [], "progress": 0, "route_report": None})
    touched_at = {}

    def touched(k):   # 라운드 k 의 diff 가 닿은 앵커 — 라운드마다 한 번 계산한다
        if k not in touched_at:
            diff = round_diff(st, prof, k)
            fence = round_fence(st, prof, k)
            # 적용의 증거는 울타리 밖 절의 실제 변경뿐이다 — 덧붙이기 면제(append-only)와 울타리 절(결정 기록 · 불변)은 아니다.
            t = {c["anchor"] for c in diff.get("changed", []) if c["anchor"] not in fence}
            t |= {e["anchor"] for e in diff.get("exempt_applied", [])
                  if e.get("scope") != "append-only" and e["anchor"] not in fence}
            # 면제 라벨(related:* · #__doc__)은 적용의 증거가 아니다 — insert-after 범위만 «끼워 넣은 절이 들어옴» 이다.
            t |= {e["scope"] for e in diff.get("exempt_applied", [])
                  if isinstance(e.get("scope"), str) and e["scope"].startswith("insert-after:")}
            touched_at[k] = t
        return touched_at[k]

    applied, expired, reraise = [], [], []
    for did, p in st["permits"].items():
        k, kind, anchors, fid = _permit_fields(did, p)
        if p.get("consumed") or k > n:
            continue
        d = st["decides"].get(fid)
        if not d:
            continue
        if kind == "apply":
            hit = any(x in touched(k) for x in anchors)
        else:
            hit = revert_hit(st, prof, k, p, anchors[0])
        p["consumed"] = True
        d.pop("superseded_by", None)   # 이 만료 인스턴스는 끝났다 — 낡은 포인터가 다음 만료를 풀면 안 된다
        if hit:
            d["state"] = "applied"
            r["progress"] += 1
            applied.append(fid)
        else:
            d["state"] = "expired"
            expired.append(fid)
            reraise.append({"finding_id": fid, "kind": kind,
                            "reason": "라운드 %d 에 %s 변경 관측 없음 (%s)" % (
                                k, "원복" if kind == "revert" else "채택", did)})
    for fid, fx in st["fixes"].items():
        if fx.get("state") != "intent_passed":
            continue
        try:
            fr = int(fx["round"])
        except (TypeError, KeyError, ValueError):
            raise LedgerCorrupt("fix_corrupt", id=fid)
        if fr < 1:
            raise LedgerCorrupt("fix_corrupt", id=fid)
        if fr < n and fx.get("scope") in touched(fr + 1):
            fx["state"] = "applied"
            r["progress"] += 1
            applied.append(fid)
    # 재상승 예약은 누적한다(설계 §6.4) — `finalize` 가 재상승 루프 전에 빠져나간 라운드의
    # 예약이 살아남아야 그것을 «소비하는» finalize 가 후속을 만든다. 대입으로 덮어쓰면
    # 다음 라운드 observe-diff 가 그 예약을 지워 후속이 영영 안 생긴다.
    # dedup 은 `finding_id` 로 한다 — 같은 계보에 라운드당 후속 하나(AC21).
    # 리뷰 R1(fix round 1) — 지금 CLI 경로로는 이 dedup 이 실제로 걸릴 상태를 만들 수
    # 없다: permit 은 `decision_id` 로 유일하고 한 번만(`consumed=True`) 처리되며, 같은
    # finding 이 다시 만료해도 그 후속은 `cmd_finalize` 의 id 배정 루프(`it["id"] = "%s#r%d.%d"`)가
    # 매번 새로 발급하는 id 를 쓰므로 `finding_id` 가 절대 겹치지 않는다(Task 3 의 재만료가
    # 실측 — 원 라운드 id 와 후속 라운드 id 는 항상 다르다). Task 4 의 만료 재결정 탈출구도
    # 같은 id 에 새 permit 을 여는 것과 그 id 의 미소비 예약을 폐기하는 것을 **같은 호출
    # 안에서 함께** 하므로(§`docreview_state.cmd_decide`, 그 사이 어떤 observe-diff 도
    # 끼어들 수 없다) 충돌이 생기지 않는다. 그래서 이 가드는 **지금 도달 가능한 상태를
    # 막는 살아있는 불변식이 아니라 defense-in-depth** 다 — [Task 4 fix round 1 정정]
    # 유일한 도달 경로는 픽스처(`st_open_permit.py`)로 `cmd_decide` 를 완전히 우회해
    # 같은 id 에 두 번째 permit 을 직접 여는 것이다. `record-findings` 재심기 뒤 실제
    # `cmd_decide` 로 재채택하는 경로(Task 2/3 원안)는 그 재채택 자체가 첫 예약을 먼저
    # 지워버려 이 상태에 이르지 못한다(`case_AC21_reraise_dedup` 이 이제 그 픽스처로 이
    # 상태를 만든다).
    pending = list(st.get("reraise") or [])
    seen = {p0["finding_id"] for p0 in pending}
    for r0 in reraise:
        if r0["finding_id"] in seen:
            continue
        pending.append(r0)
        seen.add(r0["finding_id"])
    st["reraise"] = pending
    return {"applied": applied, "expired": expired, "reraise": pending, "observed": bool(applied or expired)}


def cmd_observe_diff(a) -> int:
    """이번 라운드의 permit · fix 적용 관측(`observe_ledger`). diff 는 원장의 스냅숏으로 엔진이 계산한다 — 인자가 없다.

    관측한 것이 있을 때만 원장을 쓴다. 필요한 스냅숏이 없거나 permit 이 파손이면 그 이름으로 rc 1 이고 원장은
    그대로다(아무것도 소비되지 않는다)."""
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    n = int(st["round"])
    try:
        obs = observe_ledger(st, prof, n)
    except LedgerCorrupt as e:
        return fail(e.reason, **e.extra)
    if obs["observed"]:
        _refresh_open_lineages(st, n)
        save_state(a.state_dir, st, "observe-diff applied=%d expired=%d" % (len(obs["applied"]), len(obs["expired"])))
    _emit({"ok": True, "applied": obs["applied"], "expired": obs["expired"], "reraise": obs["reraise"],
           "progress": st["rounds"][str(n)]["progress"]})
    return 0


# ── 「미검증」 라운드 — 이번 라운드의 판정이 원장에 없다는 사실 (설계 §9 degrade 표 critic 사망 행) ──
# 엔진이 이 사실을 스스로 안다. 같은 턴 모델의 기억에 맡기면 다음 턴·compact 뒤에는 그 라운드가
# 리뷰된 것처럼 보인다. 사유 키는 둘이다 — `critic_dead`(주 판정자 doc-critic 사망) ·
# `finalize_incomplete`(7단계 라우팅이 끝나지 않았다). 읽는 자리는 셋이고 전부 라운드 번호에 묶인다:
#   · `pending_recritic` — 5단계 `prepare-recritic` 이 `round` 와 함께 쓰고 7단계 `finalize` 의 성공만
#     지운다. 이번 라운드의 것이 남아 있으면 라우팅이 끝나지 않았고, 그 `degrade.critic_dead` 가
#     사유를 가른다(critic 이 두 번 죽으면 5단계가 6~7단계를 건너뛰어 이 상태로 게이트에 온다).
#   · `rounds[n].finalize_failed` — 준비가 없거나 다른 라운드 것이라 `finalize` 가 거부할 때 남긴다.
#   · `rounds[n].route_report.degrade.critic_dead` — critic 이 죽은 채 finalize 한 라운드(`fin.json` 의
#     `blocks` 참)다.
# 다음 라운드는 제 자리(`rounds[n+1]`, 새 준비)를 쓰므로 그 라운드가 정상으로 끝나면 표지가 풀린다.
UNVERIFIED_LABEL = "미검증"
UNVERIFIED_TEXT = {
    "critic_dead": "「미검증」 리뷰어(doc-critic)가 결과를 내지 못해 이 라운드는 리뷰되지 않았다",
    "finalize_incomplete": "「미검증」 판정 정리(finalize)를 마치지 못해 이 라운드의 지적이 기록에 없다",
}
# 「미검증」 사유가 없어도 이번 라운드의 finalize 보고서가 없으면 `round_reviewed` 는 거짓이다(양의 증거).
# 그 라운드는 라벨 없이 공시만 한다 — 「미검증」(라벨 · 승인 게이트 강제)과 다른 공시 사유 `unrouted`.
# 5단계가 rc 0·4 밖으로 끝나고 7단계를 건너뛴 라운드가 여기 온다(Task 7b fix, R54).
UNROUTED_TEXT = "리뷰를 마치지 못했다 — 이번 라운드의 판정 기록이 없다(finalize 를 거치지 않았다)"


def pending_mismatch(st, n):
    """`pending_recritic` 이 라운드 n 의 준비가 아닐 사유 — 라운드 n 의 것이면 None.

    라운드 번호가 없거나 정수가 아니면 어느 라운드 것인지 가를 수 없다(`pending_round_unrecorded`).
    `finalize` 는 이 사유가 있으면 소비하지 않고, `round_unverified` 는 번호 없는 준비를 이번
    라운드의 미완 준비로 친다 — 양쪽 다 닫힌 쪽이다."""
    p = st.get("pending_recritic")
    if not isinstance(p, dict):
        return "no_pending_recritic"
    r = p.get("round")
    if isinstance(r, bool) or not isinstance(r, int):
        return "pending_round_unrecorded"
    if r != n:
        return "pending_recritic_stale"
    return None


def _pending_here(st, n):
    return st["pending_recritic"] if pending_mismatch(st, n) in (None, "pending_round_unrecorded") else None


def round_unverified(st):
    """이번 라운드를 엔진이 「미검증」으로 아는 사유 키(`critic_dead` · `finalize_incomplete`), 아니면 None."""
    n = int(st["round"])
    p = _pending_here(st, n)
    if p is not None:
        deg = p.get("degrade") if isinstance(p.get("degrade"), dict) else {}
        return "critic_dead" if deg.get("critic_dead") else "finalize_incomplete"
    cur = (st.get("rounds") or {}).get(str(n)) or {}
    if cur.get("finalize_failed"):
        return "finalize_incomplete"
    rdeg = (cur.get("route_report") or {}).get("degrade")
    if isinstance(rdeg, dict) and rdeg.get("critic_dead"):
        return "critic_dead"
    return None


def _log_check_skipped(st, n):
    """라운드 n 에 출처를 잴 수 없어(옛 원장) 넘긴 결정 기록 · 미룸 절 중 실제로 바뀐 것. 못 읽으면 None(셀 수 없음)."""
    if n < 2:
        return []
    try:
        snapshot_at(st, n - 1)
        snapshot_at(st, n)
        v = _log_verdicts(st, load_profile(st["profile"]), n)
    except (LedgerCorrupt, ProfileError, OSError, ValueError, getattr(yaml, "YAMLError", ProfileError)):
        return None
    return sorted(a for a, (_sc, rule) in v.items() if rule == "legacy")


CLOSED_LINE_MISSING = "(지금 문서에 없는 줄)"


def _closed_log_lines(st, n):
    """라운드 n 에 「리뷰가 닫힌 뒤 손으로 더한 결정 줄」로 읽은 줄의 글 — 문서의 그 결정 기록 절에서 해시로 찾는다.
    못 찾은 줄은 `CLOSED_LINE_MISSING`. 원장 · 프로필을 못 읽으면 None(셀 수 없음)."""
    if n < 2:
        return []
    found = {}
    try:
        snapshot_at(st, n - 1)
        snapshot_at(st, n)
        _log_verdicts(st, load_profile(st["profile"]), n, closed_lines=found)
    except (LedgerCorrupt, ProfileError, OSError, ValueError, getattr(yaml, "YAMLError", ProfileError)):
        return None
    out = []
    for heading, hashes in found.values():
        try:
            body = section_body(Path(st["doc"]), heading) if isinstance(st.get("doc"), str) else None
        except (OSError, UnicodeError):
            body = None
        text = {}
        for x in body or []:
            text.setdefault(_line_hash(x), x.rstrip())
        out.extend(text.get(h, CLOSED_LINE_MISSING) for h in hashes)
    return out


def gate_summary(st) -> dict:
    n = int(st["round"])
    rr = int(st["rereview_count"])
    fx = st["fixes"]
    asks = st["asks"]
    # 만료가 승인을 막는지는 «전방» 포인터 하나가 정한다(설계 §6.4). 역방향으로 세면
    # (「나를 가리키는 finding 이 있다」) 의무를 안 지는 후속 — 비차단 ask · drop ·
    # defer · 재비판 reject — 이 하나만 와도 차단이 풀린다. 라우터의 자동 계보 연결이
    # 지목 없는 finding 에도 supersedes 를 붙이기 때문이다. superseded_by 를 쓰는 곳은
    # 재상승 루프 하나뿐이라 그 기록은 의무의 증거다. 기록이 없으면 막는다 — fail-closed.
    cfg = (st["rounds"].get(str(n)) or {}).get("config") or {}   # 옛 원장은 config 가 없다 — 기본값으로 읽는다
    cap = (cfg.get("rereview_cap") or {}).get("value", REREVIEW_CAP)
    g = {"round": n, "rereview_count": rr, "cap_reached": rr >= cap, "config": cfg}
    for row in GATE_ROWS:
        g[row.name] = gate_bucket(st, row)
    if st.get("_digest_missing"):   # 읽기만 해도 알린다 — 저장 전에는 채움 공시가 없다
        g["digest_missing"] = True
    g["asks_open"] = sorted(i for i, x in asks.items() if not x.get("answered"))
    g["defers"] = sorted(i for i, f in st["findings"].items() if f.get("disposition") == "defer")
    g["dropped"] = sorted(i for i, f in fx.items() if f["state"] == "dropped")
    g["extra_rounds"] = st["extra_rounds"]
    rel, ctx = [], None
    for did, p in (st.get("permits") or {}).items():
        if not p.get("related_anchors"):
            continue
        try:
            k = _permit_fields(did, p)[0]
        except LedgerCorrupt as e:
            rel.append({"decision_id": did, "anchors": [], "uncountable": e.reason})
            continue
        if k != n:
            continue
        anchors = list(p["related_anchors"])
        if ctx is None:   # 프로필 · diff 는 한 번만 — 못 읽으면 그 사유를 모든 신고에 단다
            try:
                dd = round_diff(st, load_profile(st["profile"]), n)
                ctx = {"touched": {e["anchor"] for e in dd["exempt_applied"]} | {c["anchor"] for c in dd["changed"]},
                       "old": snapshot_at(st, n - 1)["sections"], "new": snapshot_at(st, n)["sections"]}
            except LedgerCorrupt as e:
                ctx = {"err": e.reason}
            except ProfileError as e:
                ctx = {"err": "profile_error"}
            except OSError:
                ctx = {"err": "profile_unreadable"}
        if "err" in ctx:
            rel.append({"decision_id": did, "anchors": anchors, "uncountable": ctx["err"]})
            continue
        changed, unchanged = [], []
        for x in anchors:
            res = sorted(resolve_scope(x, ctx["old"], ctx["new"]))
            hit = [y for y in res if y in ctx["touched"]]
            if hit:
                changed.extend(y for y in hit if y not in changed)
            else:
                unchanged.append(x)
        rel.append({"decision_id": did, "anchors": anchors, "changed": changed, "unchanged": unchanged})
    g["related_changes"] = rel
    g["log_check_skipped"] = _log_check_skipped(st, n)
    closed = _closed_log_lines(st, n)
    if closed != []:   # 읽은 줄이 있거나 셀 수 없을 때만 싣는다 — 없으면 키가 없다
        g["closed_log_lines"] = closed
    g["open_total"] = sum(len(g[row.name]) for row in GATE_ROWS)   # 첫 줄 «남았다» 목록의 모든 행
    cur = st["rounds"].get(str(n), {})
    prev = st["rounds"].get(str(n - 1), {})
    g["stagnation"] = bool(n >= 2 and cur.get("open_lineages") and
                           cur.get("open_lineages") == prev.get("open_lineages") and int(cur.get("progress", 0)) == 0)
    unv = round_unverified(st)
    g["approval_ready"] = not any(g[row.name] for row in GATE_ROWS if row.blocks)
    g["round_gate_needed"] = bool(g["open_decide"] or g["blocking_ask_open"])
    # 「미검증」 라운드는 승인 게이트를 그 라벨로 연다(설계 §9 — critic 사망 두 번). 열린 것이 남아
    # 있으면 stagnation 과 같이 두 단계다(아래 `two_stage`).
    g["approval_gate_open"] = g["approval_ready"] or g["cap_reached"] or g["stagnation"] or bool(unv)
    # 상한 도달이면 열린 것이 0 이어도 두 단계다(Park P3·D-U3) — 1단계가 「추가 라운드
    # 1회 열기」(§8.2)를 실어야 하고, 그 문구가 성립하려면 `next_round_mode` 가
    # `extra_approval` 이어야 한다(`approval_ready` 와 무관). 상한 전(`cap_reached`
    # False)은 이 조건이 원래 식으로 접혀 동작이 그대로다 — `budget`/`None` 분기는
    # 손대지 않는다.
    g["two_stage"] = g["cap_reached"] or (g["approval_gate_open"] and not g["approval_ready"])
    g["next_round_mode"] = ("extra_approval" if g["cap_reached"]
                             else (None if g["approval_ready"] else "budget"))
    rep = cur.get("route_report") or {}
    # finalize 가 끝나지 않은 라운드는 보고서가 없다 — 그 라운드 준비의 degrade(codex 부재 등)를 싣는다.
    pend = _pending_here(st, n)
    pdeg = pend.get("degrade") if pend is not None and isinstance(pend.get("degrade"), dict) else None
    g["degrade"] = rep.get("degrade") or pdeg or {}
    g["advisory"] = rep.get("advisory") or []
    # 「미검증」 — 사유 키 · 승인 게이트 라벨(정본은 이 출력, 진입 skill 이 읽는다) · 완료 기록 신호.
    # `round_reviewed` 는 양의 증거를 요구한다: 이번 라운드의 finalize 보고서가 있고 「미검증」이 아닐
    # 때만 참이다 — finalize 를 거치지 않은 라운드는 사유가 없어도 완료로 기록되지 않는다.
    g["unverified"] = unv
    g["approval_label"] = UNVERIFIED_LABEL if unv else None
    g["round_reviewed"] = bool(cur.get("route_report")) and unv is None
    # 공시 사유 — `round_reviewed` 가 거짓인 모든 라운드에 선다. 「미검증」이면 그 사유 키, 아니면 `unrouted`.
    g["unreviewed_reason"] = None if g["round_reviewed"] else (unv or "unrouted")
    g["counts"] = {k: rep.get(k, 0) for k in ("rejected", "bucket_conflicts", "lineage_mismatch",
                                              "revived", "reraise_unconsumed", "escalated_unconsumed")}
    g["counts"]["user_rejected"] = sum(1 for v in st["rejected_lineages"].values() if v.get("by") == "user")
    # 참고(advisory) — 이번 라운드 보고서에 계수가 있을 때만(= must_catch 를 지목한 프로필). 승인 술어와 무관하다.
    if "advice_new" in rep:
        g["advice"] = {"total": len(st.get("advice") or {}), "new": rep["advice_new"],
                       "repeat": rep["advice_repeat"], "mc_preexisting_new": rep["mc_preexisting_new"]}
    return g


# category 의 사람말 — 렌더가 쓰는 유일한 자리. 코퍼스는 네 프로필(brief · design-doc ·
# seed · generic)의 층 1·2 축 전부 + 엔진이 직접 만드는 category 다. 렌더는 프로필별이
# 아니라 엔진 하나이므로 두 프로필로 좁히면 가장 흔한 항목(frozen_change)이 상시
# advisory 경로가 된다. `shared/tests/test_docreview_profile_schema.sh` 가 «프로필에서
# 도출한 이름 전부에 사상이 있는가»를 ∀ 로 재므로, 새 축이 사상 없이 들어오면 RED 다.
CATEGORY_GLOSS = {
    # brief · design-doc 공유 층 1
    "overdesign": "goal 대비 과함",
    # brief 층 1·2
    "direction": "방향의 반증", "distortion": "원문의 뜻이 바뀜",
    "omission": "원문에 있는 것이 빠짐", "invention": "원문에 없는 것이 들어옴",
    "provenance_mislabel": "출처 표기가 틀림", "authority_syntax": "열린 것을 확정으로 못박음",
    "evidence_unsupported": "근거가 요약을 안 받침",
    # design-doc 층 1·2
    "goal_fit": "목표가 다른 것을 겨눔", "problem_definition": "문제 정의가 어긋남",
    "scope": "범위가 넓어지거나 좁아짐", "architecture": "확정 제약 위반",
    "component_relations": "의존 방향이 안 닫힘", "data_flow": "데이터가 끊김",
    "tradeoffs": "기각 사유가 확정과 모순", "feasibility": "단정한 리포 사실이 없음",
    "placeholder": "TBD·빈 절", "ambiguity": "두 가지로 읽힘",
    "scope_creep": "분해 안 되는 묶음", "approaches_comparison": "대안 비교 없는 단정",
    "isolation": "컴포넌트 경계가 흐림", "testing": "검증 전략 부재",
    "handoff_incomplete": "이어갈 컨텍스트 부족",
    "required_sections": "필수 섹션 누락",
    # seed 층 1
    "unfounded_addition": "원문에 없는 요구가 더해짐", "example_as_requirement": "예시가 요구로 승격됨",
    "premature_closure": "열어 둔 선택이 닫힘", "inference_as_decision": "추론이 결정처럼 쓰임",
    # generic 층 1·2
    "logic": "결론이 전제에서 안 따라 나옴", "assumption": "말해지지 않은 전제",
    "completeness": "약속하고 안 채운 자리", "evidence": "근거 없는 단정",
    "actionability": "무엇을 할지 알 수 없음", "structure": "목차와 본문의 불일치",
    # 엔진이 직접 만드는 것
    "frozen_change": "얼림 검사가 잡은 변경", "other": "분류 없음",
}


def category_gloss(cat):
    """사람말 또는 None. **없으면 조용히 빈칸으로 두지 않는다** — 부르는 쪽이
    원래 이름을 그대로 내고 그 사실을 렌더에 한 줄로 공시한다."""
    return CATEGORY_GLOSS.get(cat)


# 선택지 라벨은 **상태의 함수**다. `cmd_decide` 가 kind=post 에서 reject 에 revert
# permit 을 만드므로(위 `cmd_decide` 의 post 분기 — `kind: "revert"` permit 을 여는
# 자리) 고정 라벨을 사람말로 바꾸면 그 자리에서 «동작을 반대로 설명»하게 된다.
# 회계어(채택·기각·보류)는 괄호 안에 그대로 보존한다 — 낱말을 바꾸는 것이 아니라
# 사람말을 앞에 두는 것이다.
_CHOICE_LABEL = {
    "pre":  {"adopt": "고친다(채택)",        "reject": "그대로 둔다(기각)",      "hold": "나중에 정한다(보류)"},
    "post": {"adopt": "현재 변경 유지(채택)", "reject": "이전 상태로 원복(기각)", "hold": "나중에 정한다(보류)"},
}


def choice_label(choice, kind) -> str:
    """선택지 라벨 — 리터럴이 사는 유일한 자리. `kind` 가 없으면 `pre` 로 읽는다
    (`record_findings` 가 기록 시점에 `it.get("kind") or "pre"` 로 강제하므로
    원장에서 온 값은 항상 둘 중 하나다 — None 은 원장 밖 호출부에서만 온다)."""
    return _CHOICE_LABEL.get(kind or "pre", _CHOICE_LABEL["pre"])[choice]


def _post_kind_notice(d) -> str:
    """사후(`post`) 결정에만 붙는 고지 꼬리 — 「채택」이 원복 의무를 관측 없이
    종결한다는 뜻이 성립하는 «모든» 렌더러가 같은 문장을 낸다(설계 §6.4 — 규범
    문장은 렌더러가 아니라 그 뜻이 성립하는가에 묶인다). 리터럴은 여기 한 곳뿐 —
    `_rg_decide`·`_rg_expired` 둘 다 이 함수를 부른다. [fix round 1 — 리뷰 I1] 전엔
    `_rg_expired` 안에 인라인으로만 있어, 재상승 후속이 (이 태스크 이후) `post` 를
    물려받아도 그 후속이 아직 열린 decide 인 동안(`_rg_decide` 로 렌더되는 동안)은
    이 뜻이 사용자에게 안 닿았다 — §6.4 한계 (b) 의 절반이 렌더 축에서 그대로
    열려 있던 자리."""
    return " — 「채택」은 원복 의무를 관측 없이 종결한다" if d.get("kind") == "post" else ""


# 게이트 렌더의 사람말 — GATE_ROWS 행마다 묶음 제목. 짝이 없는 행은 원래 이름으로 내고 그 사실을
# 렌더에 한 줄로 공시한다(CATEGORY_GLOSS 와 같은 방식). ∀ 커버리지는
# `cases.sh:case_state_gloss_covers_gate_rows` 가 `gate-rows` 에서 도출해 잰다.
STATE_GLOSS = {
    "open_decide": "정할 것",
    "adopted": "고치기로 했고 반영 확인을 기다리는 것",
    "blocked_expired": "기한이 지나 막힌 결정",
    "superseded_expired": "다른 결정으로 넘어간 것",
    "held_decide": "미뤄 둔 결정",
    "unapplied_fix": "아직 안 고친 곳",
    "escalated_fix": "고치려다 막힌 곳",
    "held_fix": "질문의 답을 기다리는 수정",
    "blocking_ask_open": "수정의 전제가 되는 질문",
    "ask_open": "답을 기다리는 질문",
}
# 집계 줄의 사람말 — 0 은 내지 않는다(쉬운 말 출력 설계 §3 원칙 3). 순서는 옛 집계 줄과 같다.
# 셋째 칸이 범위다: "round" 는 이번 라운드의 라우팅 보고에서 오고, "total" 은 원장 전체의 누계다
# (`rejected_lineages` · 버린 fix 는 `init` 에서만 비워진다) — 누계를 「이번 라운드」로 내면 거짓이다.
COUNT_GLOSS = (
    ("rejected", "재비판이 기각한 지적 %d건", "round"),
    ("user_rejected", "사용자가 기각한 지적 %d건", "total"),
    ("dropped", "버린 지적(drop) %d건", "total"),
    ("bucket_conflicts", "같은 자리·같은 종류로 겹친 묶음 %d개", "round"),
    ("lineage_mismatch", "없는 이전 지적을 가리킨 것 %d건", "round"),
    ("revived", "기각했던 지적이 다시 나온 것 %d건", "round"),
    ("reraise_unconsumed", "다시 올릴 대상이 없는 예약 %d건", "round"),
    ("escalated_unconsumed", "결정으로 올릴 대상이 없는 예약 %d건", "round"),
)
APPROVE_WITH_OPEN = "열린 지적 %d개를 두고 진행"
NEXT_MODE_GLOSS = {"budget": "재리뷰 횟수 안에서", "extra_approval": "사용자가 연 추가 라운드"}
# 쓰는 세션을 믿는 한계의 공시 — 게이트 렌더 셋째 줄 · `gate` JSON `writer_trust_notice` · spec-distill README `## 한계` 가 같은 글이다.
WRITER_TRUST_NOTICE = "리뷰 기록과 그 안의 사용자 말은 이 대화가 직접 쓴다 — 기록을 리뷰 명령 밖에서 고치면 확인값이 안 맞는 경우만 잡히고, 확인값까지 맞춰 그럴듯하게 고친 것은 잡히지 않는다"
# 렌더 첫 줄 경고의 사람말(쉬운 말 출력 설계 §3 · 계획 Q9). advisory 원문은 기계가 읽는 값이라(`fin.json` · 원장의
# `route_report` · 테스트) 그대로 두고 렌더에서만 바꾼다. 행: (원문 정규식, 괄호 이름, 쉬운 문장, 짧은 이름) — 위에서부터
# 첫 일치. 짧은 이름은 질문의 상태 줄(`status_line`)이 쓴다 — 게이트 렌더에는 나가지 않는다.
# 괄호 이름과 문장이 같은 행은 같은 사실을 두 출처가 말한 것이라 한 줄로 합치고, 사유(`why`)는 그 줄 괄호에 모은다.
# 괄호 이름이 None 인 행은 원문의 나머지(`why`)를 괄호에 그대로 싣는다. 어느 행에도 안 맞는 원문은 그대로 낸다 —
# 버리지 않는다(계획 P6).
WARN_GLOSS = (
    (r"codex 없음 — 모델 다양성 0 \((?P<why>.*)\)", "codex", "codex 리뷰가 없어 다른 모델의 시각이 빠졌다",
     "codex 리뷰 없음"),
    (r"입력 실패\(보조\): codex — (?P<why>.*)", "codex", "codex 리뷰가 없어 다른 모델의 시각이 빠졌다",
     "codex 리뷰 없음"),
    (r"기각 경로 0 — 오탐이 걸러지지 않았다 \(doc-recritic (?P<why>.*)\)", "doc-recritic",
     "재비판이 돌지 않아 잘못된 지적을 걸러 내지 못했다", "재비판 없음"),
    (r"입력 실패\(보조\): doc-recritic — (?P<why>.*)", "doc-recritic", "재비판이 돌지 않아 잘못된 지적을 걸러 내지 못했다",
     "재비판 없음"),
    (r"셀 수 없음: layer2 — (?P<why>.*)", "layer2", "세부 검토 결과(층 2)가 없어 세부 지적을 셀 수 없다",
     "세부 검토 없음"),
    (r"상세 미검증 — 층 2 블록 없음", "layer2", "세부 검토 결과(층 2)가 없어 세부 지적을 셀 수 없다",
     "세부 검토 없음"),
    (re.escape("앵커 불가 — 얼림·보호 부류 비활성, 모든 fix 가 문서 전체 범위"), "앵커 불가", "문서에 제목이 없어 지적의 자리를 가리키지 못한다 — 얼림·보호 검사가 꺼졌고 모든 수정이 문서 전체 범위다",
     "제목 없는 문서"),
    (r"critic 시점 판별 불가 \((?P<why>.*)\)", "critic 시점", "리뷰어 결과가 이번 라운드 것인지 확인하지 못했다",
     "리뷰어 결과 시점 모름"),
    (r"탐지 (?P<n>\d+) 중 (?P<k>\d+) 사망 \((?P<why>.*)\)", "탐지",
     "탐지 리뷰어 {n}명 중 {k}명이 결과를 내지 못했다 — 남은 리뷰어 결과로 갔다", "탐지 리뷰어 일부 없음"),
    (r"입력 실패\(주\): (?P<why>.*)", None, "꼭 있어야 할 리뷰어 결과를 읽지 못했다",
     "주 리뷰어 결과 없음"),
    (r"입력 실패\(보조\): (?P<why>.*)", None, "보조 리뷰어 결과를 읽지 못했다",
     "보조 리뷰어 결과 없음"),
    (r"셀 수 없음: (?P<why>.*)", None, "셀 수 없는 것이 있다",
     "셀 수 없는 것"),
    (r"보류: (?P<why>.*)", None, "판정하지 못하고 보류한 지적이 있다",
     "보류한 지적"),
    (r"없는 결정 id (?P<why>.*) — 참고로 둠", "결정 id", "지적이 가리킨 결정을 기록에서 찾지 못해 참고로 두었다",
     "결정 id 못 찾음"),
    (r"이 자리의 결정이 아닌 id (?P<why>.*) — 참고로 둠", "결정 id",
     "지적이 가리킨 결정이 이 자리를 다룬 사용자의 채택이 아니라서 참고로 두었다", "결정 id 자리 다름"),
    (re.escape("형식이 아닌 결정 id — 참고로 둠"), "결정 id", "지적에 붙은 결정 id 의 모양이 틀려 참고로 두었다",
     "결정 id 모양 틀림"),
    (r"강제\(게이트 변경\): (?P<why>.*)", None, "판정 값을 강제로 바꿨고 그 때문에 게이트 결과가 달라졌다",
     "판정 강제 변경"),
)


def _one(s) -> str:
    """렌더용 한 줄 — 열 0 의 「- 」 항목 머리는 렌더러만 만든다(요약 속 개행이 가짜 머리를 세우지 않게)."""
    return " ".join(str(s).split())


def _warn_entries(warns) -> list:
    """advisory 원문 목록 → (짧은 이름, 쉬운 경고 줄) 목록(WARN_GLOSS). 순서는 원문이 처음 나온 순서다.
    한 줄로 합치는 것은 괄호 이름이 있는 행 — 같은 사실을 두 출처가 말한 것 — 뿐이다. 괄호 이름이 없는 행과
    표에 없는 원문은 글자가 같아도 사건마다 한 줄이다(같은 모양의 깨진 항목 둘을 하나로 세면 경고 수가 준다).
    표에 없는 원문의 짧은 이름은 None 이다 — 버리지 않고 그대로 싣는다."""
    lines, why_of = [], {}
    for w in map(str, warns):
        m = row = None
        for row in WARN_GLOSS:
            m = re.fullmatch(row[0], w, re.S)
            if m:
                break
        if m and "{n}" in row[2]:   # 숫자를 싣는 행 — 문장의 {n}·{k} 를 원문의 값으로 채운다
            row = (row[0], row[1], row[2].format(**m.groupdict()), row[3])
        if not m:
            k = w
        elif row[1] is None:
            k = "%s (%s)" % (row[2], m.group("why"))
        else:
            k = (row[1], row[2])
        if k not in why_of or not isinstance(k, tuple):
            why_of[k] = []
            lines.append((k, row[3] if m else None))
        why = m.groupdict().get("why") if m and row[1] else None
        if why and why not in why_of[k]:
            why_of[k].append(why)
    out = []
    for k, short in lines:
        if isinstance(k, tuple):
            k = "%s (%s)" % (k[1], k[0] + (": " + ", ".join(why_of[k]) if why_of[k] else ""))
        out.append((short, _one(k)))
    return out


def _plain_warns(warns) -> list:
    """advisory 원문 목록 → 첫 줄에 싣는 쉬운 경고 줄 목록 — `_warn_entries` 의 줄만."""
    return [line for _, line in _warn_entries(warns)]


def _gate_lead(g):
    """첫 줄 · 상태 줄 맨 앞의 공시 — 「미검증」이면 그 사유 문장, 라운드 미완이면 미완 문장, 아니면 None."""
    if g.get("unverified"):
        return UNVERIFIED_TEXT.get(g["unverified"], "「미검증」 (%s)" % g["unverified"])
    if g.get("unreviewed_reason"):
        return UNROUTED_TEXT
    return None


def _gate_warns(g) -> list:
    """게이트 요약 → 경고 원문 목록. advisory 를 전부 싣고 codex 부재 줄을 맨 앞에 끼운다(이미 있으면 그대로)."""
    warns = list(g["advisory"])
    deg = g["degrade"]
    if deg.get("codex_absent"):
        cl = "codex 없음 — 모델 다양성 0 (%s)" % (deg.get("codex_reason") or "?")
        if not deg.get("codex_reason"):
            # 사유가 없으면 라우터의 원문은 「(None)」이다 — 그 원문을 이 줄로 바꿔 「?」 하나만 남긴다.
            warns = [cl if w == "codex 없음 — 모델 다양성 0 (None)" else w for w in warns]
        if cl not in warns:
            warns.insert(0, cl)
    return warns


def status_line(g) -> str:
    """질문의 상태 줄 — 공시가 있으면 공시 문장(+ 짧은 경고 줄), 없으면 짧은 경고 줄.
    공시도 경고도 없으면 남은 행이 없을 때 「이상 없음」, 있을 때 「경고 없음」. 경고 수는 게이트 첫 줄과
    같은 목록(`_gate_warns` → `_warn_entries`)에서 센다. 형제 `docreview_ask` 가 없으면 경고를 빼고 내지 않고
    멈춘다(fail-closed)."""
    if _ask is None:
        raise RuntimeError("docreview_ask.py 형제 사본이 이 스크립트 옆에 없다")
    lead = _gate_lead(g)
    short = _ask.short_warn_line(_warn_entries(_gate_warns(g)))
    if lead:
        return lead + "." + (" " + short if short else "")
    if short:
        return short
    return "경고 없음" if any(g[r.name] for r in GATE_ROWS) else "이상 없음"


def _first_line(g) -> str:
    """첫 줄 = 그 라운드의 상태와 경고 공시 한 문장(쉬운 말 출력 설계 §3).
    「이상 없음」은 리뷰를 마친 라운드에 남은 행도 경고도 없을 때만, 「경고 없음」은 남은 것은 있고
    경고가 없을 때만 쓴다. 「미검증」·라운드 미완이면 그 공시가 맨 앞이고 두 문구 어느 것도 쓰지 않는다.
    경고는 advisory 를 전부 싣는다 — codex 부재만 싣고 나머지를 버리지 않는다. 원문은 `_plain_warns` 가 쉬운 줄로
    바꾸고, 같은 사실을 두 출처가 말한 원문은 한 줄로 합친다(계획 Q9). 「미검증」·라운드 미완이면 「남은 것 없음」도
    쓰지 않는다 — 세지 못한 라운드다(계획 Q10)."""
    lead = _gate_lead(g)
    warns = _plain_warns(_gate_warns(g))
    left = ["%s %d개" % (STATE_GLOSS.get(r.name, r.name), len(g[r.name])) for r in GATE_ROWS if g[r.name]]
    head = ("리뷰 %d라운드" if lead else "리뷰 %d라운드를 마쳤다") % g["round"]
    if g.get("cap_reached") or g.get("stagnation"):
        head += " — 열린 지적 %d개" % g["open_total"]
    s = head + (" — %s가 남았다." % " · ".join(left) if left else ("." if lead else " — 남은 것 없음."))
    if warns:
        s += " 경고 %d개: %s" % (len(warns), " · ".join(warns))
    elif lead is None:
        s = head + " — 이상 없음." if not left else s + " 경고 없음."
    return lead + ". " + s if lead else s


def _rg_decide(st, g, fid):
    # [Task 4 — §6.4 한계 (a)] 「대안:」 줄은 `dv.get("alternatives")` 가 아니라
    # `decide_choices` 로 낸다 — 그쪽은 라우팅 시점에 이 id 를 못 보므로 여기가
    # «제안 = 수용» 이 실제로 성립하는 유일한 자리다. `dv` 는 항목별 서술 네 필드에
    # 여전히 쓴다.
    # [갈래 2] 「변경」이 사라지고 「그대로 두면 / 고치면」 둘로 갈린다 — 헤더가 이미
    # 「무엇이 문제인가」를 내므로 동어반복이 원리적으로 불가능해진다. 「영향」은
    # 「자리」다(anchor + 인용수는 영향이 아니라 위치다). **「대안」 줄은 조건부로
    # 내지 않는다** — 그 줄이 `cases.sh` 의 「제안 = 수용」 락의 발동 조건이고,
    # 형제 `_rg_expired` 가 똑같은 실패를 이미 한 번 고쳤다.
    f = st["findings"][fid]
    dv = f.get("decision_view") or {}
    d = st["decides"].get(fid) or {}
    alternatives = [choice_label(c, d.get("kind")) for c in decide_choices(st, fid)]
    cited = " (반대라고 한 결정: %s)" % _one(f["contradicts"]) if f.get("contradicts") else ""
    lines = ["- %s%s (%s%s)%s" % (_one(f.get("summary")), _post_kind_notice(d), fid, " · 자동" if dv.get("auto") else "", cited),
             "  그대로 두면: %s" % _one(dv.get("if_unfixed", "(리뷰어가 안 적음)")),
             "  고치면: %s" % _one(dv.get("replacement", "(대체안 미작성)")),
             "  근거: %s" % _one(dv.get("basis", f.get("evidence") or "—")),
             "  자리: %s" % _one(dv.get("impact", f.get("anchor"))),
             "  대안: %s" % " / ".join(alternatives)]
    # 사람말이 없는 category 는 원래 이름으로 나가되 그 사실을 «말한다». 조용히
    # 빈칸으로 두면 사상이 낡았다는 것이 아무 데도 안 남는다(D13-③ 이 안 닫힌다).
    if dv.get("category_unglossed"):
        lines.append("  ↳ 사람말 사상 없음: %s — 원래 이름 그대로 낸다" % _one(dv["category_unglossed"]))
    lines.extend(_adopt_unavailable_line(st, fid))
    lines.extend(_revert_target_flagged_line(st, fid))
    return lines


def _revert_target_flagged_line(st, fid) -> list:
    """사후 결정의 「이전 상태로 원복」이 돌아갈 글이 그 자체로 허가 없이 바뀐 글(앞 라운드에 얼림 검사가 잡았고 사용자가
    받아들이지 않은 변경)이면 그 사실을 한 줄로 — 원복이 원래 글이 아니라 그 변경으로 돌아간다."""
    d = st["decides"].get(fid) or {}
    if d.get("kind") != "post" or not isinstance(d.get("prev_hash"), str):
        return []
    anchor = (st["findings"].get(fid) or {}).get("anchor")
    snaps = st.get("snapshots") or {}
    j = next((k for k in range(int(st["round"]) - 1, 0, -1)
              if any(s.get("anchor") == anchor and s.get("hash") == d["prev_hash"]
                     for s in (snaps.get(str(k)) or {}).get("sections") or [])), None)
    if j is None:
        return []
    adopted = {i for e in st.get("decision_log") or [] if e.get("choice") == "adopt" for i in e.get("finding_ids") or []}
    flagged = sorted(o for o, od in st["decides"].items()
                     if o != fid and od.get("kind") == "post" and od.get("round") == j and o not in adopted
                     and (st["findings"].get(o) or {}).get("anchor") == anchor)
    if not flagged:
        return []
    return ["  ↳ 원복하면 원래 글이 아니라 라운드 %d 에 허가 없이 바뀐 글로 돌아간다 — 그 변경은 아직 받아들여지지 않았다 (%s)"
            % (j, ", ".join(flagged))]


# 「고친다(채택)」를 고를 수 없는 이유의 사람말 — 사유 키는 `scope_problem` · `adopt_problem` 의 것.
ADOPT_PROBLEM_GLOSS = {
    "scope_invalid": "고칠 범위가 비어 있다",
    "scope_label_forged": "고칠 범위가 엔진이 쓰는 표시 글자를 흉내 낸다",
    "anchor_immutable": "고칠 범위가 바꾸면 안 되는 사용자 원문 절이다",
    "insert_after_immutable": "고칠 범위가 바꾸면 안 되는 사용자 원문 절 안이다",
    "anchor_unresolved": "고칠 범위가 문서에 없는 자리다",
    "insert_after_unresolved": "고칠 범위가 문서에 없는 자리 뒤다",
    "anchor_log_section": "고칠 범위가 결정 기록 · 미룬 항목 절이다 — 그 절에는 엔진만 줄을 덧붙인다",
    "insert_after_log_section": "고칠 범위가 결정 기록 · 미룬 항목 절 안이다 — 그 절에는 엔진만 줄을 덧붙인다",
    "no_fix_anchor": "고칠 수 있는 절이 프로필에 없다",
    "profile_unreadable": "프로필을 읽지 못했다",
}


def _adopt_unavailable_line(st, fid) -> list:
    d = st["decides"].get(fid) or {}
    if "adopt" not in _decide_choices_for(d.get("state"), _is_reraise_successor(st, fid)):
        return []
    prob = adopt_problem(st, fid)
    if not prob:
        return []
    why, sc = prob
    return ["  ↳ 고친다(채택)는 고를 수 없다 — %s (edit_scope_refused · %s%s)"
            % (ADOPT_PROBLEM_GLOSS.get(why, "고칠 범위를 쓸 수 없다"), why, (" · " + _one(sc)) if sc else "")]


def _rg_adopted(st, g, fid):
    return ["- %s — 다음 라운드에서 반영이 확인돼야 닫힌다 (%s)" % (_one(st["findings"][fid].get("summary")), fid)]


def _rg_expired(st, g, fid):
    # [Task 4 fix round 1 — 리뷰 I4 정정] 예전엔 여기 "(채택 / 기각%s)" 를 직접
    # 하드코딩했다 — `_rg_decide` 를 고치면서 남긴 **두 번째, 안 이어진 열거**였다.
    # `decide_choices` 가 expired 에 항상 내는 값과 우연히 일치했을 뿐 그 함수를
    # 쓰지 않았으므로, 둘이 갈려도(예: `decide_choices` 가 언젠가 expired 에 대안
    # 선택지를 더 낸다면) 이 줄은 조용히 낡은 채로 남았을 것이다 — 이 태스크가
    # 닫으려던 「제안 ≠ 수용」이 형제 렌더러에 그대로 있었다. `decide_choices` 로
    # 통일한다(M3 부산물 — `_rg_decide` 와 라벨 어휘도 이제 같다).
    d = st["decides"].get(fid) or {}
    alt = " / ".join(choice_label(c, d.get("kind")) for c in decide_choices(st, fid))
    return (["- %s — 고를 수 있는 것: %s%s (%s)" % (_one(st["findings"][fid].get("summary")), alt, _post_kind_notice(d), fid)]
            + _adopt_unavailable_line(st, fid))


def _rg_superseded(st, g, fid):
    d = st["decides"].get(fid) or {}
    return ["- %s — 다른 결정이 이어받았다 (%s · 이어받은 것 %s)" % (_one(st["findings"][fid].get("summary")), fid, d.get("superseded_by"))]


def _rg_held_decide(st, g, fid):
    # [Fix round 1 — I3/Ruling 28] 원래 문구("승인 게이트에서 답하거나 기각한다")는
    # 실측으로 둘 다 거짓이었다 — `ask --answered` 는 이 항목을 안 닫고(hold 가 심은
    # ask 는 blocks 가 비어 있어 `cmd_ask` 의 unhold 루프가 아무 fix 도 안 건드리고,
    # decides 레코드는 여전히 state=="held" 로 남는다) `decide --choice reject` 는
    # `decide_not_open`(§`cmd_decide`, held 는 재결정 대상이 아니다)으로 거부된다.
    # §8.1 은 「보류」를 decide 를 ask 로 내리는 **사용자 자신의 선택**으로 규정하고
    # §8.2 는 그것을 승인 게이트의 「남은 ask 목록」에서 보여준다고만 한다 — 되돌리는
    # 절차는 설계에 없다. 그래서 사실만 적는다: 존재는 렌더되고 승인은 막지 않는다.
    # 새 전이를 만들지 않는다(룰링 28 — `decide --choice reject` 를 held 에 허용하는
    # 것은 spec 근거 없는 행동 변경이다).
    return ["- %s — 사용자가 미뤘다. 승인을 막지 않는다 (%s)" % (_one(st["findings"][fid].get("summary")), fid)]


def _rg_unapplied_fix(st, g, fid):
    return ["- %s — 고치거나 버린다(drop) (%s)" % (_one(st["findings"][fid].get("summary")), fid)]


def _rg_escalated_fix(st, g, fid):
    # [Fix round 1 — I2/M7/Ruling 27·30] `st["escalated"]` 는 소비되면 빈다(Task 2,
    # round>=n 수명) — 그 리스트를 스캔해 사유를 얻던 원래 코드는 소비 뒤 하드코딩
    # 기본값("check-intent 거부")으로 조용히 대체되어, `anchor_protected` 같은 진짜
    # 사유가 둘째 라운드부터 거짓 일반화됐다(M7 실측). 사유는 escalate 시점에
    # `cmd_fix`/`docreview_anchor.escalate()` 가 fix 레코드 자신에 `escalate_reason`
    # 으로 함께 남긴다(아래 두 자리) — 원장이 아니라 레코드에 있으므로 예약 소비와
    # 무관하게 남는다. 값이 없으면(도달 불가하지만) 있는 척 지어내지 않고 「사유
    # 불명」이라 말한다(룰링 30 — 그럴듯한 기본값을 지어내는 것은 모른다고 인정하는
    # 것보다 나쁘다). `escalated` 는 그대로 차단·가시 유지(룰링 27 — §6.4 한계 (c) 는
    # 비차단·비가시 둘 다를 결함으로 지목했다, 비차단으로 만드는 것은 수선이 아니다) —
    # 다만 `cmd_fix --event drop` 이 상태 가드 없이 이미 이 상태에서 동작하므로(AC23
    # 이 연 탈출구, 새 전이 아님) 렌더가 그 사실을 `_rg_unapplied_fix` 처럼 알려준다.
    fx = st["fixes"].get(fid) or {}
    why = fx.get("escalate_reason") or "사유 불명"
    return ["- %s — 막힌 이유: %s. 버리면(drop) 이 차단이 풀린다 (%s)" % (_one(st["findings"][fid].get("summary")), _one(why), fid)]


def _rg_held_fix(st, g, fid):
    return ["- %s — 앞의 질문에 답해야 고칠 수 있다 (%s)" % (_one(st["findings"][fid].get("summary")), fid)]


def _rg_blocking_ask(st, g, fid):
    f = st["findings"][fid]
    bl = f.get("blocks") or []
    return ["- %s — 이 답을 기다리는 수정 %d개 (%s · 기다리는 것 %s)" % (_one(f.get("summary")), len(bl), fid, ", ".join(bl))]


def _rg_ask_open(st, g, fid):
    return ["- %s (%s)" % (_one(st["findings"][fid].get("summary")), fid)]


GATE_RENDERERS = {"decide": _rg_decide, "adopted": _rg_adopted, "expired": _rg_expired,
                  "superseded": _rg_superseded, "held_decide": _rg_held_decide,
                  "unapplied_fix": _rg_unapplied_fix, "escalated_fix": _rg_escalated_fix,
                  "held_fix": _rg_held_fix, "blocking_ask": _rg_blocking_ask, "ask_open": _rg_ask_open}


def _has_advisory_axis(st) -> bool:
    """원장 프로필의 advisory 축이 비어 있지 않은가 — seed 처럼 must_catch 가 층 1 ∪ 층 2 전체인 프로필은 참고 항목이
    생길 수 없어 게이트 렌더에 참고 줄을 내지 않는다. 형제 모듈 · 프로필을 못 읽으면 참(줄을 낸다)."""
    if _adv is None:
        return True
    try:
        return bool(_adv.advisory_axes(load_profile(st["profile"])))
    except (OSError, ValueError, ProfileError, getattr(yaml, "YAMLError", ProfileError)):
        return True


def render_gate(st, g) -> str:
    """사람이 읽는 게이트 글(쉬운 말 출력 설계 §3). 기계가 읽는 것은 `gate` JSON 이고 이 글이 아니다.

    행 묶음은 GATE_ROWS 순서다 — 열린 결정 → 반영 확인 대기 → 막힌 결정 → 고칠 곳 → 질문. 순서를 바꾸려면
    GATE_ROWS 를 옮긴다(이 함수는 순서를 따로 정하지 않는다)."""
    c = dict(g["counts"], dropped=len(g["dropped"]))
    out = [_first_line(g)]
    cfg = g.get("config") or {}
    capv = cfg.get("rereview_cap") or {"value": REREVIEW_CAP, "source": "기본"}
    sub = "재리뷰 %d/%d회 썼다(상한 %d — %s) · %s" % (g["rereview_count"], capv["value"], capv["value"],
                                                   capv["source"], _cfg.config_line(cfg))
    if g["cap_reached"]:
        sub += " · 상한에 닿았다"
    if (st["rounds"].get(str(g["round"])) or {}).get("digest_backfilled"):
        sub += " · 원장 확인값을 이번에 채웠다(확인값이 없던 원장 — 이전 버전이 썼거나 줄이 지워졌다)"
    if g.get("digest_missing"):
        sub += " · 원장 확인값이 없다 — 이전 버전이 썼거나 확인값 줄이 지워졌다"
    if g["stagnation"]:
        sub += " · 진전 없음(stagnation)"
    out.append(sub)
    out.append(WRITER_TRUST_NOTICE)
    # 이 바깥 초기화는 쓰이지 않지만 남긴다 — 변이 셀 `marker_crosses_group` 이 묶음마다의 안쪽 초기화만 지워 그 재설정을 잰다.
    prev_anchor = None
    for row in GATE_ROWS:
        fn = GATE_RENDERERS.get(row.render) if row.render else None
        if fn is None or not g[row.name]:
            continue
        out.append("%s %d개" % (STATE_GLOSS.get(row.name, row.name), len(g[row.name])))
        if row.name not in STATE_GLOSS:
            out.append("  ↳ 상태 이름에 사람말이 없다: %s — 원래 이름 그대로 낸다" % row.name)
        # 묶음은 «표시»다 — 질문 수도 항목별 선택권도 안 바꾼다(D24). 같은 자리를 건드리는 항목이 한 묶음 안에서
        # 연달아 오면 그 사실만 한 줄로 보인다. 묶음마다 새로 센다 — 표지가 묶음 제목 너머를 가리키지 않는다(계획 Q11).
        prev_anchor = None
        for fid in g[row.name]:
            anchor = (st["findings"].get(fid) or {}).get("anchor")
            if anchor and anchor == prev_anchor:
                out.append("  ┆ 같은 자리(%s)" % _one(anchor))
            prev_anchor = anchor
            out.extend(fn(st, g, fid))
    titles = {s["anchor"]: s.get("title") for s in ((st["snapshots"].get(str(g["round"])) or {}).get("sections") or [])}
    for rc in g.get("related_changes") or []:
        if rc.get("uncountable"):
            what = "프로필" if rc["uncountable"] in ("profile_error", "profile_unreadable") else "원장"
            out.append("이 결정 때문에 함께 바뀐 곳을 셀 수 없다 — %s을 읽지 못했다 (%s · %s)" % (what, rc["decision_id"], rc["uncountable"]))
            continue
        if rc["changed"]:
            out.append("이 결정 때문에 함께 바뀐 곳 %d개 (%s)" % (len(rc["changed"]), rc["decision_id"]))
            out.extend("- %s (%s)" % (_one(titles.get(x) or x), _one(x)) for x in rc["changed"])
        if rc["unchanged"]:
            out.append("신고했지만 바뀌지 않은 곳 %d개 (%s)" % (len(rc["unchanged"]), rc["decision_id"]))
            out.extend("- %s (%s)" % (_one(titles.get(x) or x), _one(x)) for x in rc["unchanged"])
    skipped = g.get("log_check_skipped", [])
    if skipped is None:
        out.append("결정 기록 · 미룬 항목 절이 덧붙이기만 됐는지 셀 수 없다 — 원장이나 프로필을 읽지 못했다")
    elif skipped:
        out.append("결정 기록 · 미룬 항목 절이 덧붙이기만 됐는지 이번 라운드는 확인하지 못했다 — 이전 버전이 만든 원장에 줄 기록이 없어"
                   " 이번 한 번은 절 전체를 넘겼다 (%s)" % ", ".join(_one(x) for x in skipped))
    closed = g.get("closed_log_lines") or []   # None(셀 수 없음)은 위 「셀 수 없다」 줄이 같은 사실을 알린다
    if closed:
        out.append("리뷰가 닫힌 뒤 손으로 더한 결정 줄 %d개 — 기록으로 읽었다" % len(closed))
        out.extend("  - " + _one(x[2:] if x.startswith("- ") else x) for x in closed)
    parts = [t % c[k] for k, t, scope in COUNT_GLOSS if c[k] and scope == "round"]
    if parts:
        out.append("이번 라운드 집계: " + " · ".join(parts))
    totals = [t % c[k] for k, t, scope in COUNT_GLOSS if c[k] and scope == "total"]
    if totals:
        out.append("지금까지 집계: " + " · ".join(totals))
    if g.get("advice") is not None and _has_advisory_axis(st):   # 게이트 질문이 아니다 — 목록은 끝에서 한 번(`advice --render`)
        adv_g = g["advice"]
        # 참고 축을 셌다는 공시는 남긴다 — 0 이면 0 을 늘어놓지 않고 쉬운 한 문장으로(설계 §3 원칙 3 · AC3②).
        if adv_g["total"] == 0:
            line = "참고 항목은 없다 — 이번 라운드에 세어 봤다."
            if adv_g["mc_preexisting_new"] > 0:
                line += " 전부터 있던 절에서 새로 나온 필수 지적 %d건." % adv_g["mc_preexisting_new"]
            out.append(line)
        else:
            out.append("참고 %d건(이번 라운드 새 %d · 반복 %d) — 끝에 한 목록으로 보인다 · 전부터 있던 절에서 새로 나온 필수 지적 %d"
                       % (adv_g["total"], adv_g["new"], adv_g["repeat"], adv_g["mc_preexisting_new"]))
    ag = "승인 게이트" + ("(「%s」)" % g["approval_label"] if g.get("approval_label") else "")
    mode = NEXT_MODE_GLOSS.get(g["next_round_mode"], g["next_round_mode"])
    if g["two_stage"] and g["next_round_mode"] == "extra_approval":
        if g["approval_ready"]:
            out.append("다음: " + ag + " 1단계 — 「추가 라운드 1회 열기」(고른 선택지나 기타 칸에 쓴 말이 승인으로 남는다) 또는 「진행 옵션으로」")
        else:
            out.append("다음: " + ag + " 1단계 — 남은 항목을 처리하거나 「%s」, 또는 「추가 라운드 1회 열기」(고른 선택지나 기타 칸에 쓴 말이 승인으로 남는다)" % (APPROVE_WITH_OPEN % g["open_total"]))
    elif g["approval_ready"]:
        out.append("다음: " + ag + " — 진행 옵션을 고를 수 있다")
    elif g["two_stage"]:
        out.append("다음: " + ag + " 1단계 — 남은 항목을 처리하거나 「%s」 (다음 라운드: %s)" % (APPROVE_WITH_OPEN % g["open_total"], mode))
    else:
        out.append("다음: 리뷰 %d라운드 (%s)" % (g["round"] + 1, mode))
    if g.get("unreviewed_reason"):
        out[-1] += " — 단 이번 라운드는 리뷰를 마치지 못했다(round_reviewed=false · %s)" % g["unreviewed_reason"]
    return "\n".join(out)


def cmd_gate(a) -> int:
    st = load_state(a.state_dir)
    g = gate_summary(st)
    if a.render:
        print(render_gate(st, g))
    else:
        print(json.dumps(dict(g, writer_trust_notice=WRITER_TRUST_NOTICE), ensure_ascii=False))
    return 0


# 질문 재료의 고정 설명 키 — 사후(post) 결정은 선택지마다, 사전(pre) 결정은 「보류」만 결과가 정해져 있다.
_ASK_FIXED_KEY = {"pre": {"hold": "hold"},
                  "post": {"adopt": "post_adopt", "reject": "post_reject", "hold": "hold"}}


def _ask_fields(f) -> dict:
    """질문 재료의 두 칸 — `decision_view` 의 값, 없으면 finding 의 같은 이름 칸. 비었거나 라우터가 채운 부재 표기면
    None(리뷰어가 그 글자를 직접 적었으면 그대로 둔다)."""
    dv = f.get("decision_view") or {}
    out = {}
    for k in ("replacement", "if_unfixed"):
        v = dv.get(k) or f.get(k)
        if v is not None and (not _one(v) or (v == _ask.ABSENT[k] and not f.get(k))):
            v = None
        out[k] = v
    return out


def _ask_notes(st, fid) -> list:
    """덧줄 — 게이트 렌더가 그 결정에 붙이는 줄을 같은 글자로(앞의 이음 표지만 뗀다). 순서: 사후 채택의 뜻 ·
    반대라고 한 결정 · 「고친다」를 고를 수 없는 이유 · 원복이 돌아갈 글."""
    f, d = st["findings"][fid], st["decides"].get(fid) or {}
    notes = []
    post = _post_kind_notice(d)
    if post:
        notes.append(post[len(" — "):])
    if f.get("contradicts"):
        notes.append("반대라고 한 결정: " + _one(f["contradicts"]))
    for ln in _adopt_unavailable_line(st, fid) + _revert_target_flagged_line(st, fid):
        notes.append(ln[len("  ↳ "):] if ln.startswith("  ↳ ") else ln)
    return notes


def _ask_bundles(st, g, fix_rows, ask_rows) -> list:
    """질문으로 뜨는 행 → 묶음 dict 목록(GATE_ROWS 렌더 순서). 결정 꼴의 행은 전체 묶음, 적용 여부를 묻는 수정 행은
    `fix_rows` 일 때만 전체 묶음, 수정의 전제가 되는 질문은 짧은 묶음, 답을 기다리는 질문은 `ask_rows` 일 때만 짧은
    묶음. 그 밖의 행은 내지 않는다. 상한에 닿은 두 단계 게이트면 맨 끝에 추가 라운드 묶음."""
    out = []
    blank = {"replacement": None, "if_unfixed": None, "notes": [], "fixed": [], "render": None}
    for row in GATE_ROWS:
        for fid in g[row.name]:
            f = st["findings"][fid]
            b = dict(blank, id=fid, summary=f.get("summary"), choices=[])
            if row.name in ("open_decide", "blocked_expired"):
                kind = (st["decides"].get(fid) or {}).get("kind")
                keys = _ASK_FIXED_KEY["post" if kind == "post" else "pre"]
                ch = decide_choices(st, fid)
                b.update(_ask_fields(f), kind="full", choices=[choice_label(c, kind) for c in ch],
                         notes=_ask_notes(st, fid),
                         fixed=[(choice_label(c, kind), keys[c]) for c in ch if c in keys])
            elif row.name == "unapplied_fix" and fix_rows:
                b.update(_ask_fields(f), kind="full", choices=list(_ask.FIX_CHOICES))
            elif row.name == "blocking_ask_open" or (row.name == "ask_open" and ask_rows):
                ln = GATE_RENDERERS[row.render](st, g, fid)[0]
                b.update(kind="short", render=ln[2:] if ln.startswith("- ") else ln)
            else:
                continue
            out.append(b)
    if g["two_stage"] and g["next_round_mode"] == "extra_approval":
        ch = _ask.EXTRA_CHOICES_READY if g["approval_ready"] else _ask.EXTRA_CHOICES_OPEN
        out.append(dict(blank, kind="extra", id=None, summary=_ask.EXTRA_SUMMARY,
                        choices=[label for label, _ in ch], fixed=list(ch)))
    return out


def cmd_ask_material(a) -> int:
    """질문 재료 — 질문으로 뜨는 행마다 진입 skill 이 질문 창에 싣는 재료(설계 §3-1). **읽기 전용** — 원장도 파일도
    쓰지 않는다. 「전문」 줄은 `--gate-file-result`(쓰는 명령 `gate-file` 이 낸 JSON 글)에서 온다."""
    if _ask is None:
        return fail("ask_module_missing", detail="docreview_ask.py 형제 사본이 이 스크립트 옆에 없다")
    try:
        width = _cfg.ask_width(os.environ)
    except _cfg.ConfigInvalid as e:
        fail("config_invalid", name=e.name, value=str(e.raw), where=e.where,
             allowed=_cfg.ask_width_range())
        return 2
    st = load_state(a.state_dir)
    g = gate_summary(st)
    tail = []
    if g["two_stage"] and not g["approval_ready"]:
        n = g["open_total"]
        tail.append(_ask.APPROVE_TAIL_HEAD
                    + _ask.fixed_desc_line(APPROVE_WITH_OPEN % n, "approve_with_open", n))
    print(_ask.render_material(_ask_bundles(st, g, a.fix_rows, a.ask_rows), status_line(g),
                               _ask.full_text_line(a.gate_file_result), width, tail))
    return 0


GATE_FILE_LINK = "링크다 — 따라가지 않는다"


def _gate_file_items(st, n) -> list:
    """이번 라운드(`#r<n>.`)에 판정을 지난 지적(`rejected` 가 아닌 것 — 참고로 간 항목 포함) → 원문 항목 목록, id 순.
    두 칸은 질문 재료와 같은 값(`_ask_fields`)이다."""
    tag = "#r%d." % n
    out = []
    for fid in sorted(st["findings"]):
        f = st["findings"][fid]
        if tag not in fid or f.get("state") == "rejected":
            continue
        out.append(dict(_ask_fields(f), id=fid, summary=f.get("summary"),
                        evidence=f.get("evidence"), anchor=f.get("anchor")))
    return out


def _read_old_gate_file(path):
    """옛 전문 파일 글 — 없으면 None. 링크를 따라가지 않고 일반 파일만 읽는다(아니면 OSError)."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        return None
    with os.fdopen(fd, "rb") as fh:
        if not stat.S_ISREG(os.fstat(fh.fileno()).st_mode):
            raise OSError(errno.EINVAL, "일반 파일이 아니다", path)
        return fh.read().decode("utf-8")


def cmd_gate_file(a) -> int:
    """전문 파일 — `<state-dir>/gate-r<라운드>.md` 를 쓴다(설계 §3-2). **쓰기 명령**이지만 원장은 바꾸지 않는다.
    「지금 게이트 글」 구역은 부를 때마다 `gate --render` 글로 새로 쓰고, 「이 라운드의 지적 원문」 구역은 옛 파일의
    글을 그대로 잇는다(없으면 새로 짓는다). 펜스가 덧붙인 「다른 채널의 경고」 구역은 다시 쓰면 사라진다.
    마지막 경로 성분이 링크면 쓰지 않는다 — writer 는 링크를 따라가지 않지만 그 이름을 새 파일로 바꾸기 때문이다."""
    if _ask is None:
        return fail("ask_module_missing", detail="docreview_ask.py 형제 사본이 이 스크립트 옆에 없다")
    if _nfw is None:
        return fail("writer_module_missing", detail="nofollow_write.py 형제 사본이 이 스크립트 옆에 없다")
    st = load_state(a.state_dir)
    g = gate_summary(st)
    n = g["round"]
    path = os.path.join(os.path.realpath(a.state_dir), "gate-r%d.md" % n)
    if os.path.islink(path):
        return fail("gate_file_write_failed", path=path, detail=GATE_FILE_LINK)
    try:
        originals = _ask.keep_originals(_read_old_gate_file(path))
        if originals is None:
            originals = _ask.originals_block(_gate_file_items(st, n))
        text = _ask.gate_file_text(n, render_gate(st, g), originals)
        _nfw.replace_bytes(path, text.encode("utf-8"))
    except (OSError, UnicodeError) as e:
        return fail("gate_file_write_failed", path=path, detail=str(e))
    _emit({"ok": True, "path": path,
           "shown": _ask.display_path(path, os.getcwd(), os.path.expanduser("~")), "round": n})
    return 0


def cmd_advice_list(a) -> int:
    """참고(advisory) 목록 — 읽기 전용. 쓰기 플래그가 없는 하위 명령이라 펜스의 원장 쓰기 락이 이름만으로 가른다."""
    if _adv is None:
        return fail("advice_module_missing", detail="docreview_advice.py 형제 사본이 이 스크립트 옆에 없다")
    st = load_state(a.state_dir)
    if not _adv.has_must_catch(load_profile(st["profile"])):
        return fail("profile_has_no_must_catch", profile=st["profile"])
    _emit({"ok": True, "items": _adv.scrub(list((st.get("advice") or {}).values()))})
    return 0


def cmd_advice(a) -> int:
    """참고(advisory) 목록 — 끝에서 한 번 표시(`--render`) · 박제(`--sink`) · 라운드별 계수 줄(`--log-file`).

    쓰기 플래그(`--render` · `--sink` · `--log-file`) 하나 이상이 있어야 돈다 — 목록만 읽으려면 `advice-list`
    (읽기 전용)다. 플래그 없이 부르면 rc 2 `advice_needs_flag`. 한 호출 안의 순서는 박제 → 계수 → 표시다. 이미 보인
    항목(`shown`) · 박제한 항목(`sunk`)은 다시 내지 않고, 계수 줄은 이 원장이 그 라운드의 줄을 적었다는 기록
    (`count_logged`)으로 두 번 적지 않는다 — 새 원장은 목적지에 같은 키의 줄이 있어도 다시 적는다(겹침을 택한다). 그
    기록이 없는 옛 원장은 (리뷰 정체, 라운드)를 목적지 파일의 글자로 판정한다. 기록 값이 list 가 아니면 깨진 원장이다
    (`count_logged_corrupt`, 계수 줄을 쓰기 전에 멈춘다). 계수 줄은 decision_log 헤딩 자신의 본문 끝(첫 하위
    헤딩 앞)에 선다 — 박제처가 그 하위 절이어도 박제 표에 끼지 않는다. 부르는 자리는 진입 skill 셋이다(절차서는 계약만).
    박제는 미박제 행 전부를 한 번의 쓰기로 적고(전부 아니면 전무), 성공하면 계수 · 표시 **앞에서** `sunk` 를 원장에
    저장한다 — 뒤 단계가 무엇으로 죽어도 다음 호출이 같은 행을 다시 적지 않는다. 쓰기 · 읽기 실패는 rc 1 과 사유
    (`sink_write_failed` · `log_write_failed`) · 목적지 경로로 알린다."""
    if not (a.render or a.sink or a.log_file):
        fail("advice_needs_flag", hint="목록은 advice-list")
        return 2
    adv = _adv
    if adv is None:
        return fail("advice_module_missing", detail="docreview_advice.py 형제 사본이 이 스크립트 옆에 없다")
    if a.cap is not None and a.cap > _cfg.MAXIMUM["render_cap"]:
        fail("config_invalid", name="render_cap", value=str(a.cap), where="진입 --cap",
             allowed=_cfg.allowed_range("render_cap"))
        return 2
    st = load_state(a.state_dir)
    prof = load_profile(st["profile"])
    if not adv.has_must_catch(prof):
        return fail("profile_has_no_must_catch", profile=st["profile"])
    try:
        cfg = _cfg.resolve(prof, {}, os.environ)
    except _cfg.ConfigInvalid as e:
        fail("config_invalid", name=e.name, value=str(e.raw), where=e.where, allowed=_cfg.allowed_range(e.name))
        return 2
    cap = cfg["render_cap"]["value"] if a.cap is None else a.cap   # --cap 은 진입의 명시 값이다
    cap_src = cfg["render_cap"]["source"] if a.cap is None else "진입"
    width = cfg["summary_width"]["value"]
    if cap < 1:
        return fail("cap_invalid", cap=cap)
    dt = prof["defer_target"]
    if a.sink and dt.get("kind") != "doc_section":
        return fail("profile_has_no_defer_target")
    heading = prof["decision_log"].get("heading")
    if a.log_file and not heading:
        return fail("profile_decision_log_is_state_only")
    items = list((st.get("advice") or {}).values())
    sunk = [it for it in items if not it.get("sunk")] if a.sink else []
    if sunk:
        path = Path(a.sink)
        try:
            block = adv.sink_block([adv.sink_row(it) for it in sunk], section_body(path, dt["heading"]))
            engine_append(st, path, dt["heading"], "\n".join(block))
        except (OSError, UnicodeError) as e:
            return fail("sink_write_failed", path=str(path), detail=str(e))
        for it in sunk:
            it["sunk"] = True
        save_state(a.state_dir, st, "advice sunk=%d" % len(sunk))
    logged = []
    if a.log_file:
        path, ident = Path(a.log_file), adv.review_identity(a.state_dir)
        try:
            for k in sorted(st["rounds"], key=int):
                rep = st["rounds"][k].get("route_report") or {}
                have = path.read_text(encoding="utf-8") if path.is_file() else ""
                if "advice_new" in rep and not _count_logged_here(st, path, have, ident, int(k)):
                    engine_append(st, path, heading, adv.count_line(ident, int(k), rep), own=True, kind="count")
                    if isinstance(st.get(COUNT_LOGGED), list):
                        st[COUNT_LOGGED].append(_count_record(path, int(k)))
                    logged.append(int(k))
        except (OSError, UnicodeError) as e:
            if logged:   # 이미 쓴 계수 줄의 출처 기록은 남긴다
                save_state(a.state_dir, st, "advice logged=%d (중단)" % len(logged))
            return fail("log_write_failed", path=str(path), detail=str(e), sunk=len(sunk), logged_rounds=logged)
        if logged:
            save_state(a.state_dir, st, "advice logged=%d" % len(logged))
    shown =[it for it in items if not it.get("shown")] if a.render else []
    if a.render:
        where = a.where or (dt["heading"] if dt.get("kind") == "doc_section" else "advice 목록(JSON)")
        print("\n".join(adv.render_lines(shown, cap, where, width,
                                        _cfg.advice_note(cap, cap_src, width, cfg["summary_width"]["source"]))))
    for it in shown:
        it["shown"] = True
    if shown:
        save_state(a.state_dir, st, "advice shown=%d" % len(shown))
    if not a.render:   # --sink · --log-file 만 준 호출 — 한 일을 JSON 으로 알린다
        _emit({"ok": True, "items": adv.scrub(items), "sunk": len(sunk), "logged_rounds": logged})
    return 0


def _count_record(path, rnd) -> str:
    return "%s#r%d" % (doc_identity(str(path)), rnd)


def _count_logged_here(st, path, text, ident, rnd) -> bool:
    """이 원장이 그 파일에 (리뷰 정체, 라운드) 계수 줄을 이미 썼는가. 리뷰 정체는 문서마다 하나라 원장을 지우고 같은 문서를
    처음부터 다시 리뷰하면 앞 리뷰가 쓴 같은 키의 줄이 파일에 남아 있다 — 그 줄은 이 원장의 것이 아니므로 건너뛰지 않고
    겹쳐 쓴다(건너뛰면 새 원장에 계수 엔진 줄이 없어 닫힌 뒤의 손 줄을 다시 묻는다). 판정은 원장의 `count_logged` 기록이다.
    그 기록이 없는 옛 원장은 파일의 키로 본다. 기록이 있는데 list 가 아니면 `count_logged_corrupt`."""
    if COUNT_LOGGED not in st:
        return _adv.has_count_line(text, ident, rnd)
    rec = st[COUNT_LOGGED]
    if not isinstance(rec, list):   # 키가 있는데 list 가 아니면(null 포함) 깨진 원장이다 — 옛 원장으로 읽지 않는다
        raise LedgerCorrupt("count_logged_corrupt")
    return _count_record(path, rnd) in rec


def cmd_gate_rows(a) -> int:
    print(json.dumps([{"name": r.name, "ledger": r.ledger, "open": r.open,
                       "blocks": r.blocks, "render": r.render} for r in GATE_ROWS],
                     ensure_ascii=False))
    return 0


def _ascii_int(raw):
    """진입 플래그 정수 — 환경 값과 같은 규칙(ASCII 숫자만). `1_0` · `+2` · 전각 숫자 · 공백은 거부한다."""
    if not re.fullmatch(r"[0-9]+", raw):
        raise argparse.ArgumentTypeError("ASCII 숫자만 쓸 수 있다: %r" % raw)
    return int(raw, 10)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="docreview_state.py", allow_abbrev=False)
    sp = p.add_subparsers(dest="cmd", required=True)

    def P(name):   # 하위 명령마다 줄인 플래그를 거부한다 — 줄인 플래그가 쓰기 플래그로 읽히지 않게(R2 인계)
        return sp.add_parser(name, allow_abbrev=False)
    x = P("state-dir-for"); x.add_argument("--root", required=True)
    x.add_argument("--doc", required=True)
    x.set_defaults(fn=cmd_state_dir_for)
    x = P("init"); x.add_argument("--state-dir", required=True)
    x.add_argument("--doc", required=True); x.add_argument("--profile", required=True)
    x.set_defaults(fn=cmd_init)
    x = P("begin-round"); x.add_argument("--state-dir", required=True)
    x.add_argument("--extra-approval", default=None)
    x.add_argument("--extra-approval-source", default=None, choices=("label", "typed"))
    x.add_argument("--detectors", type=_ascii_int, default=None)
    x.set_defaults(fn=cmd_begin_round)
    x = P("profile-check"); x.add_argument("profile")
    x.set_defaults(fn=cmd_profile_check)

    def sd(x):
        x.add_argument("--state-dir", required=True)
        return x
    x = sd(P("record-findings")); x.add_argument("--json", required=True); x.set_defaults(fn=cmd_record_findings)
    x = sd(P("exempt-anchors")); x.set_defaults(fn=cmd_exempt_anchors)
    x = sd(P("decide")); x.add_argument("--id", required=True)
    x.add_argument("--choice", required=True, choices=("adopt", "reject", "hold"))
    x.add_argument("--quote", required=True); x.add_argument("--log-file", default=None); x.set_defaults(fn=cmd_decide)
    x = sd(P("fix")); x.add_argument("--id", required=True)
    x.add_argument("--event", required=True, choices=("intent-pass", "drop", "hold", "unhold", "escalate"))
    x.add_argument("--scope", default=None); x.add_argument("--reason", default=None)
    x.add_argument("--log-file", default=None); x.set_defaults(fn=cmd_fix)
    x = sd(P("ask")); x.add_argument("--id", required=True)
    x.add_argument("--answered", action="store_true"); x.set_defaults(fn=cmd_ask)
    x = sd(P("defer")); x.add_argument("--id", required=True)
    x.add_argument("--log-file", required=True); x.set_defaults(fn=cmd_defer)
    x = sd(P("declare-related")); x.add_argument("--decision", required=True)
    x.add_argument("--anchors", required=True, nargs="+"); x.set_defaults(fn=cmd_declare_related)
    x = sd(P("log-decision")); x.add_argument("--log-file", required=True)
    x.add_argument("--line", required=True); x.add_argument("--quote", required=True)
    x.set_defaults(fn=cmd_log_decision)
    x = sd(P("related-changes")); x.set_defaults(fn=cmd_related_changes)
    x = sd(P("observe-diff")); x.set_defaults(fn=cmd_observe_diff)
    x = sd(P("gate")); x.add_argument("--render", action="store_true"); x.set_defaults(fn=cmd_gate)
    x = sd(P("ask-material")); x.add_argument("--gate-file-result", default=None)
    x.add_argument("--fix-rows", action="store_true")
    x.add_argument("--ask-rows", action="store_true"); x.set_defaults(fn=cmd_ask_material)
    x = sd(P("gate-file")); x.set_defaults(fn=cmd_gate_file)
    x = sd(P("advice")); x.add_argument("--render", action="store_true")
    x.add_argument("--cap", type=_ascii_int, default=None); x.add_argument("--where", default=None)
    x.add_argument("--sink", default=None); x.add_argument("--log-file", default=None)
    x.set_defaults(fn=cmd_advice)
    x = sd(P("advice-list")); x.set_defaults(fn=cmd_advice_list)
    x = P("gate-rows"); x.set_defaults(fn=cmd_gate_rows)
    return p


# 원장 · 사용자 문서에 들어가거나 출력되는 자유 텍스트 인자. 경로 인자(--doc · --log-file 등)는 파일 이름이라 뺀다.
FREE_TEXT_ARGS = ("reason", "quote", "scope", "extra_approval", "where", "line")


def unencodable_text_arg(a):
    """UTF-8 로 못 쓰는 글자(비 UTF-8 CLI 바이트의 surrogateescape)가 든 첫 자유 텍스트 인자의 이름 — 없으면 None."""
    for name in FREE_TEXT_ARGS:
        v = getattr(a, name, None)
        if isinstance(v, str):
            try:
                v.encode("utf-8")
            except UnicodeEncodeError:
                return name
    return None


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    bad = unencodable_text_arg(a)
    if bad:   # 원장을 읽거나 바꾸기 전에 멈춘다 — 저장된 글자는 뒤 라운드의 출력에서 죽는다
        return fail("text_encoding_invalid", arg="--" + bad.replace("_", "-"))
    try:
        return a.fn(a)
    except LedgerCorrupt as e:
        return fail(e.reason, **e.extra)
    except FileNotFoundError as e:
        return fail("state_missing", path=str(e))
    except UnicodeEncodeError as e:   # ValueError 의 하위라 앞에 둔다 — 쓰거나 내보낼 글자의 인코딩 실패(디코딩 실패는 아래 판독 실패)
        return fail("text_encoding_invalid", detail=str(e))
    except (ValueError, RuntimeError) as e:
        return fail("state_unreadable", detail=str(e))
    except ProfileError as e:
        return fail("profile_invalid", detail=str(e))


if __name__ == "__main__":
    sys.exit(main())
