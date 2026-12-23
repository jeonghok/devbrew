#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""model_tier.py — 등급 이름(top · strong · standard · light)을 모델 · 추론 강도로 바꾼다. 읽기만 한다.

값은 repo_defaults 의 해결자가 낸다(로드맵 · 레포 설정 · 사용자 설정 · 기본값). 이 모듈은 층을 다시 읽지 않는다.
  python3 model_tier.py tier <등급> [--leader 모델] [--root DIR]
                                                     → stdout `<모델> <강도>` · stderr 값의 출처 · rc 0 | 3(못 읽음) | 2(등급 이름 틀림)
      --leader 는 맨 위 리더(사용자가 직접 연 세션)의 모델이다. 표의 모델이 그보다 높으면 리더 모델을 낸다 — 지금은 리더가
      opus 일 때만 낮춘다(설계 docs/superpowers/specs/2026-12-23-leader-model-cap-design.md). 모르는 값이면 표 그대로 내고 stderr 로 알린다.
      설정을 읽지 못했는데 리더가 opus 면 rc 3 대신 `opus <기본 강도>` 를 낸다 — 모델 칸을 비우면 하위 agent 기본 모델이 더 높을 수 있다.
  python3 model_tier.py codex-profile [--root DIR]   → 있으면 stdout 이름 · rc 0 | 없으면 rc 1(stderr 는 레포 설정 파일을 못 읽은 알림 · 출처 줄만 — 레포 밖이면 출처 줄만) | 못 읽으면 rc 3
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

INTERNAL_ERROR = "내부 오류로 판정하지 못했다(%s: %s) — 이 줄을 그대로 알린다"   # 싣기 실패 갈래와 main 이 함께 쓴다

sys.path.insert(0, str(Path(__file__).parent))  # bare .parent — 풀지 않는다: 링크로 배포된 자리(플러그인 scripts/)의 형제를 읽는다
try:
    from repo_defaults import CODEX_PROFILE_KEY, _DEFAULTS, MODEL_NAMES, OUTSIDE_LABEL, TIER_NAMES, SettingsError, _say, _say_or_stop, resolve_anywhere  # noqa: E402
except Exception as _exc:  # 해결자를 싣지 못함도 깨짐(rc 3)이다 — 잡지 않으면 rc 1(값 없음)로 읽힌다. 모듈로 불러 쓸 때는 그대로 올린다
    if __name__ != "__main__":
        raise
    try:   # 해결자(_say)를 못 가져온 자리라 머리를 직접 만든다 — 형제를 골라 복사한 곳엔 plugin_tag 도 없을 수 있다
        import plugin_tag
        _tag = plugin_tag.plugin_name()
    except Exception:   # plugin_tag 가 깨졌어도(SyntaxError 등) 이 자리는 다시 던지지 않는다 — rc 3 의 줄을 내야 한다
        _tag = "devbrew"
    if isinstance(_exc, ImportError):
        _why = "모델 설정을 읽는 파일이 설치본에 없다(%s: %s) — 플러그인을 다시 설치하면 고쳐진다"
    else:
        _why = INTERNAL_ERROR
    print("[%s] %s" % (_tag, _why % (type(_exc).__name__, _exc)), file=sys.stderr)
    sys.exit(3)


def _stop_lines(result: dict) -> list:
    """등급 · codex_profile 을 물을 때 멈추는 사유 — 레포 · 로드맵 층 오류와 사용자 층 오류의 원문."""
    return list(result["errors"]) + list(result["user_errors"])


def tier_values(cwd: str, tier: str) -> tuple:
    """(모델, 강도, 출처 줄). 설정을 읽지 못하면 SettingsError."""
    if tier not in TIER_NAMES:
        raise ValueError("등급 이름이 틀렸다: %r" % (tier,))
    result = resolve_anywhere(cwd)
    stop = _stop_lines(result)
    if stop:   # 레포 · 로드맵 층 오류가 있으면 repo, 사용자 층 오류뿐이면 user
        raise SettingsError("bad_value", "repo" if result["errors"] else "user", "\n".join(stop))
    mk, ek = "model_" + tier, "effort_" + tier
    source = "값의 출처: %s(%s) · %s(%s)" % (result["sources"][mk], mk, result["sources"][ek], ek)
    return result["values"][mk], result["values"][ek], source


def leader_family(text) -> str | None:
    """리더 모델 글(`opus` · `claude-opus-5-6` · `Opus 5.6`)의 계열 이름. 계열 낱말이 정확히 한 가지가 아니면 None."""
    found = set(re.split(r"[^a-z]+", (text or "").lower())) & set(MODEL_NAMES)
    return found.pop() if len(found) == 1 else None


def cap_to_leader(model: str, leader) -> tuple:
    """(낼 모델, 알림 줄 | None). 알림 줄은 늘 「리더 모델」 로 시작한다 — 부르는 펜스가 그 머리로 고른다."""
    family = leader_family(leader)
    leader = " ".join((leader or "").split())   # 줄바꿈이 든 값도 알림은 한 줄이다
    if family is None:
        why = "알아볼 수 없는 값 「%s」" % leader if leader else "--leader 를 받지 않았다"
        return model, "리더 모델과 비교하지 못했다: %s — 표의 모델을 그대로 낸다" % why
    if family == "opus" and model == "fable":
        return family, "리더 모델보다 높아 낮췄다: %s → %s(리더 모델 %s)" % (model, family, family)
    return model, None


# 「리더 모델」 알림 줄 뒤에 낸다 — 띄우는 자리마다 문장을 두지 않는다. 화면에 옮기는 펜스가 고르지 않게 「리더 모델」 로 시작하지 않는다.
SHOW = "위 알림 줄을 사용자에게 보인다(담당자 · 하위 agent 면 보고에 글자 그대로 싣는다)"
EXCEPT_UNREAD = ". 사용자가 이 일에 더 높은 모델을 쓰라고 말했으면 그 모델을 싣고 리더 모델로 띄운다고 알리지 않는다(설정을 읽지 못한 까닭은 알린다)"
EXCEPT_CAP = ". 사용자가 이 일에 더 높은 모델을 쓰라고 말했으면 그 모델을 싣고 낮췄다고 알리지 않는다"


def _unread(args, why: str) -> int:
    """설정을 읽지 못했다 — 리더가 opus 인 등급 물음이면 opus 와 기본 강도를 내고 0, 그 밖은 3. 까닭 줄은 부른 쪽이 이미 냈고,
    담당자 보고로 옮겨지는 것은 「리더 모델」 줄이라 까닭을 거기에도 싣는다."""
    if args is None or args.cmd != "tier" or leader_family(args.leader) != "opus":
        return 3
    effort = _DEFAULTS["effort_" + args.name]
    _say("값의 출처: 리더 모델 · 기본 추론 강도(설정을 읽지 못함)")
    _say("리더 모델로 띄운다: 설정을 읽지 못해 등급 표 대신 opus 를 낸다(추론 강도는 기본값 %s) — %s" % (effort, " ".join(why.split())))
    _say(SHOW + EXCEPT_UNREAD)
    print("opus %s" % effort)
    return 0


def main(argv=None) -> int:
    args = None
    try:
        ap = argparse.ArgumentParser(prog="model_tier.py")
        sub = ap.add_subparsers(dest="cmd", required=True)
        p_tier = sub.add_parser("tier")
        p_tier.add_argument("name", choices=TIER_NAMES)
        p_tier.add_argument("--root")
        p_tier.add_argument("--leader")
        p_cx = sub.add_parser("codex-profile")
        p_cx.add_argument("--root")
        args = ap.parse_args(sys.argv[1:] if argv is None else list(argv))
        result = resolve_anywhere(args.root or os.getcwd())
        key = "model_" + args.name if args.cmd == "tier" else CODEX_PROFILE_KEY
        if args.cmd == "codex-profile":
            value = result["values"][key]
            if value is None and not _stop_lines(result):
                # 적지 않음(rc 1) — 레포 설정 파일을 읽지 못했다는 알림만 낸다. 러너가 남은 줄을 「레포 설정에서 읽지
                # 못했을 수 있어」 줄에 싣는다 — 파일을 읽었는데 다른 키가 낸 경고 · 알림을 실으면 그 줄이 거짓이 된다.
                # 레포 밖이면 놓칠 레포 설정이 없으니 그 알림도 내지 않는다(러너가 조용하다)
                if result["sources"][key] != OUTSIDE_LABEL:
                    for line in result["repo_unread"]:
                        _say(line)
                _say("값의 출처: %s(%s)" % (result["sources"][key], key))
                return 1
            if _say_or_stop(result, key):
                return 3
            _say("값의 출처: %s(%s)" % (result["sources"][key], key))
            print(value)
            return 0
        if _say_or_stop(result, key):
            return _unread(args, " / ".join(_stop_lines(result)))
        ek = "effort_" + args.name
        _say("값의 출처: %s(%s) · %s(%s)" % (result["sources"][key], key, result["sources"][ek], ek))
        model, note = cap_to_leader(result["values"][key], args.leader)
        if note:
            _say(note)
            _say(SHOW + (EXCEPT_CAP if model != result["values"][key] else ""))
        print("%s %s" % (model, result["values"][ek]))
        return 0
    except SettingsError as exc:
        _say(str(exc))
        return _unread(args, str(exc))
    except Exception as exc:   # 어떤 내부 오류도 깨짐(rc 3)이다 — 값 없음으로 읽히지 않게
        why = INTERNAL_ERROR % (type(exc).__name__, exc)
        _say(why)
        return _unread(args, why)


if __name__ == "__main__":
    sys.exit(main())
