#!/usr/bin/env python3
"""spec-distill — brief 리뷰 degrade 원장 (Spec B AC15).

`reviewing-brief`가 소유하는 state 키 하나를 이 모듈이 단독으로 읽고 쓴다
(E11 모듈화 — SKILL이 python heredoc으로 state를 조작하면 테스트할 대상이 없다):

  brief_review_degradations: []        # §5.6 record, append-only

단계·재리뷰 상한은 문서 리뷰 엔진 원장(`docreview-state.md`)의 몫이다 — 이 모듈은 옛 두 키
(`brief_review_stage` · `brief_critic_rounds`)를 심지도 읽지도 않는다. 옛 세션 state 에 남은 그
두 줄은 건드리지 않는다.

fail-closed 규율: state가 unreadable/absent이면 silent-create 하지 않고 exit 1 + JSON 으로
사유를 낸다. 「기록이 없다」와 「degrade 가 없다」는 다른 사실이므로, 쓰기 실패를 조용히
삼키면 원장이 비어 있는 것이 «깨끗함»으로 읽힌다. `degrade-append` 는 원장 줄을
silent-create하지 않는다(`init`만 생성).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# `_yaml_scalar` 의 정의는 `hook_common` 한 곳이다 — 같은 플러그인 안이라 import 하나로
# 중복이 소멸한다(설계 §6.1③).
from hook_common import _yaml_scalar  # noqa: E402
from state_path import stdout_utf8  # noqa: E402

COMPONENTS = ("critic", "codex", "verbatim_coverage", "pipeline")
AXES = ("fidelity", "direction", "completeness", "all")
# `retried`는 없다 — 오염 재시도 메커니즘이 spec round-3에서 삭제됐다.
STATUSES = ("skipped", "degraded", "unavailable")

KEY_DEGRADE = "brief_review_degradations"


def _fail(reason: str) -> int:
    print(json.dumps({"ok": False, "reason": reason}, ensure_ascii=False))
    return 1


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _unscalar(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    return v


def _frontmatter_bounds(text: str) -> tuple[int, int]:
    if not text.startswith("---"):
        raise ValueError("frontmatter 부재")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("frontmatter 종료 구분자 부재")
    return 3, end


def parse(text: str) -> dict:
    """degrade 원장 한 줄을 읽는다. **부재**는 빈 목록 + `migrated` 열거(쓰지 않는다) — §5.7
    migration 계약."""
    out = {"brief_review_degradations": [], "migrated": []}
    out["brief_review_degradations"] = _parse_degradations(text, out)
    return out


def _parse_degradations(text: str, out: dict) -> list:
    # 콜론 앞뒤 모두 [ \t]*(줄 안 공백만) — \s*는 \n도 삼켜 값이 비면(멀티라인 블록 시작)
    # 다음 줄의 첫 `- component:` 불릿까지 매치에 먹혀 m.end()가 record 1 중간에 앉는다.
    m = re.search(rf"^{KEY_DEGRADE}[ \t]*:[ \t]*(.*)$", text, re.MULTILINE)
    if not m:
        out["migrated"].append(KEY_DEGRADE)
        return []
    raw = m.group(1).strip()
    if raw in ("[]", "[ ]"):
        return []
    # 값 검증 — 이 검증이 없어서 `brief_review_degradations: null`(또는 임의 스칼라)이 record
    # 스캔으로 흘러가 빈 리스트를 반환했다 — 손상 원장과 깨끗한 run의 Step B 텍스트가 바이트
    # 동일해져 "degrade 없음"으로 렌더된다. 원장은 indeterminate ≠ clean 설계 전체가 얹힌
    # 산출물이다. 허용 형태는 둘뿐이다: `[]`(빈 flow)와 값이 비어 있는 블록 시퀀스
    # 시작(`brief_review_degradations:` + 다음 줄부터 `- …`).
    if raw:
        raise ValueError(
            f"{KEY_DEGRADE} 값이 리스트가 아니다: {raw!r} — 빈 `[]`이거나 블록 시퀀스여야 한다"
            " (판독 불가를 '기록 없음'으로 읽지 않는다)")
    lines = text[m.end():].splitlines()
    recs: list = []
    cur: dict | None = None
    for ln in lines:
        if ln.strip() and not ln[0].isspace():
            break
        item = re.match(r"^\s*-\s+(\w+)\s*:\s*(.*)$", ln)
        if item:
            cur = {item.group(1): _unscalar(item.group(2))}
            recs.append(cur)
            continue
        kv = re.match(r"^\s+(\w+)\s*:\s*(.*)$", ln)
        if kv and cur is not None:
            cur[kv.group(1)] = _unscalar(kv.group(2))
    return recs


# --- 서브커맨드 --------------------------------------------------------------
def cmd_init(args) -> int:
    path = Path(args.state)
    try:
        text = _read(path)
    except (OSError, UnicodeDecodeError) as exc:
        return _fail(f"state unreadable: {exc}")
    try:
        _, end = _frontmatter_bounds(text)
    except ValueError as exc:
        return _fail(f"malformed: {exc}")
    added = []
    inject = ""
    if not re.search(rf"^{KEY_DEGRADE}[ \t]*:", text, re.MULTILINE):
        inject = f"{KEY_DEGRADE}: []\n"
        added.append(KEY_DEGRADE)
    if inject:
        text = text[:end + 1] + inject + text[end + 1:]
        try:
            path.write_text(text, encoding="utf-8")
        except OSError as exc:
            return _fail(f"state unwritable: {exc}")
    print(json.dumps({"ok": True, "added": added}, ensure_ascii=False))
    return 0


def cmd_get(args) -> int:
    try:
        text = _read(Path(args.state))
    except (OSError, UnicodeDecodeError) as exc:
        return _fail(f"state unreadable: {exc}")
    try:
        data = parse(text)
    except ValueError as exc:
        return _fail(f"malformed: {exc}")
    print(json.dumps(data, ensure_ascii=False))
    return 0


# 질문에서 알리는 짧은 줄에 쓰는 쉬운 말 — 열거 밖 값은 원문 그대로 둔다(숨기지 않는다).
SHORT_COMPONENT = {"critic": "탐지 리뷰어", "codex": "codex", "verbatim_coverage": "원문 대조",
                   "pipeline": "리뷰 전체"}
SHORT_STATUS = {"skipped": "건너뜀", "degraded": "일부만", "unavailable": "못 돎"}


def _short_name(rec: dict) -> str:
    comp = str(rec.get("component", ""))
    stat = str(rec.get("verification_status", ""))
    return f"{SHORT_COMPONENT.get(comp, comp)} {SHORT_STATUS.get(stat, stat)}".strip()


def _fallback_count(path: str) -> int:
    """두 번째 채널 파일의 비어 있지 않은 줄 수 — 파일이 없으면 0."""
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return 0
    return sum(1 for ln in text.splitlines() if ln.strip())


def cmd_short(args) -> int:
    try:
        text = _read(Path(args.state))
    except (OSError, UnicodeDecodeError) as exc:
        return _fail(f"state unreadable: {exc}")
    try:
        recs = parse(text)["brief_review_degradations"]
    except ValueError as exc:
        return _fail(f"malformed: {exc}")
    try:
        missed = _fallback_count(args.fallback_file) if args.fallback_file else 0
    except OSError as exc:
        return _fail(f"fallback unreadable: {exc}")
    counts: dict = {}
    for rec in recs:
        name = _short_name(rec)
        counts[name] = counts.get(name, 0) + 1
    parts = [name if k == 1 else f"{name} ×{k}" for name, k in counts.items()]
    if missed:
        parts.append(f"기록 못 한 경고 {missed}")
    if parts:
        print(f"brief 리뷰 경고 {len(recs) + missed}개: " + " · ".join(parts))
    return 0


def cmd_degrade_append(args) -> int:
    if args.component not in COMPONENTS:
        return _fail(f"component가 닫힌 열거 밖: {args.component!r}")
    if args.axis not in AXES:
        return _fail(f"affected_axis가 닫힌 열거 밖: {args.axis!r}")
    if args.status not in STATUSES:
        return _fail(f"verification_status가 닫힌 열거 밖: {args.status!r}")
    if not args.reason.strip():
        return _fail("reason이 비어 있다 — degrade는 원인 없이 기록되지 않는다")
    path = Path(args.state)
    try:
        text = _read(path)
    except (OSError, UnicodeDecodeError) as exc:
        return _fail(f"state unreadable: {exc}")
    # 콜론 앞뒤 모두 [ \t]*(줄 안 공백만) — _parse_degradations와 동일 이유.
    m = re.search(rf"^{KEY_DEGRADE}[ \t]*:[ \t]*(.*)$", text, re.MULTILINE)
    if not m:
        return _fail(f"{KEY_DEGRADE} 라인 부재 — init을 먼저 실행하라")
    record = (f"  - component: {_yaml_scalar(args.component)}\n"
              f"    reason: {_yaml_scalar(args.reason)}\n"
              f"    affected_axis: {_yaml_scalar(args.axis)}\n"
              f"    verification_status: {_yaml_scalar(args.status)}\n")
    raw_ledger = m.group(1).strip()
    if raw_ledger and raw_ledger not in ("[]", "[ ]"):
        # 스칼라 값 아래에 record를 splice하면 무효 YAML을 frontmatter에 써 넣고도
        # `{"ok": true}`를 반환한다. 이 원장은 `get` · `short` 가 읽고, 같은 frontmatter 의 다른 칸은
        # 이어 가기 진입(`interview_state.py`)과 압축 알림 훅(`session_progress.py`)이 읽는다.
        return _fail(
            f"{KEY_DEGRADE} 값이 리스트가 아니다: {raw_ledger!r} — 손상된 원장에 append하지 않는다")
    if raw_ledger in ("[]", "[ ]"):
        text = text[:m.start()] + f"{KEY_DEGRADE}:\n" + record + text[m.end() + 1:]
    else:
        # 기존 블록의 마지막 항목 뒤에 삽입 (append-only).
        rest = text[m.end() + 1:]
        consumed = 0
        for ln in rest.splitlines(keepends=True):
            if ln.strip() and not ln[0].isspace():
                break
            consumed += len(ln)
        text = text[:m.end() + 1] + rest[:consumed] + record + rest[consumed:]
    try:
        path.write_text(text, encoding="utf-8")
    except OSError as exc:
        return _fail(f"state unwritable: {exc}")
    print(json.dumps({"ok": True, "appended": {"component": args.component,
                                               "affected_axis": args.axis,
                                               "verification_status": args.status}},
                     ensure_ascii=False))
    return 0


def main(argv: list[str]) -> int:
    stdout_utf8()
    p = argparse.ArgumentParser(prog="brief_review_state.py")
    sub = p.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("init")
    sp.add_argument("state")
    sp.set_defaults(fn=cmd_init)
    sp = sub.add_parser("get")
    sp.add_argument("state")
    sp.set_defaults(fn=cmd_get)
    sp = sub.add_parser("short")
    sp.add_argument("state")
    sp.add_argument("--fallback-file", default="",
                    help="원장 기록이 실패한 경고를 모은 두 번째 채널 파일 — 비어 있지 않은 줄마다 경고 하나")
    sp.set_defaults(fn=cmd_short)
    sp = sub.add_parser("degrade-append")
    sp.add_argument("state")
    # choices= 를 안 쓴다 — argparse 가 invalid choice 에 exit 2 를 내면 소비자가 rc 로 «닫힌 열거 밖»(exit 1 +
    # {"ok": false, "reason": …})과 «인자 자체가 틀림» 을 구분 못 한다. 열거는 cmd_degrade_append 가 검증한다.
    sp.add_argument("--component", required=True)
    sp.add_argument("--reason", required=True)
    sp.add_argument("--axis", required=True)
    sp.add_argument("--status", required=True)
    sp.set_defaults(fn=cmd_degrade_append)
    args = p.parse_args(argv[1:])
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
