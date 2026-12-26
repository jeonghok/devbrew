#!/usr/bin/env python3
"""판정 어휘 — 세 값과 닫힌 사유 열거 (설계 §6.4.3, AC8 · AC9).

**판정 어휘를 이 파일 밖에 두지 않는다.** 산출자가 여럿이면 우선순위
(`defect > not-certified > clean`)를 적용할 자리가 없어진다.

입력은 셋이다 — 리뷰 축(합성기의 원장), 차등 축(`diff-test-results.py` 의
`degrade_causes` · `verdict_input`), 그리고 호출자만 아는 사유(kill switch ·
trivia · 합치기 충돌 · 선언 무효 · 스코프 0 · 각도 부재).
e2e 걷기의 결과는 `--e2e` 로 들어온다. 최종 판정은 숫자를 만든 직후의 펜스가 낸 결과 줄(`qg-verdict-args:`)의 인자로만
부른다(R24). `--prior` 는 합성기 출력(`$RV/synth.out`)의 판정을 잇는 옛 호출 길이다 — SKILL 은 더 부르지 않는다.
`--emit-args` 는 판정 대신 차등 축 인자 줄(`qg-verdict-args: --new-failures K …`, `render_args`) 한 줄만 낸다.

`--new-failures` 의 값은 셋 중 하나다 — 모두 쟀으면 `<수>`, 재지 못했거나 가르지 못한 것이 있으면 `<수>-partial`,
재지 않았거나 하나도 재지 못했으면 `unmeasured`. `--emit-args` 가 꼴을 정하고(`new_failures_value`), 뒤의 두 꼴은
그 까닭이 되는 사유(`UNMEASURED_REASONS`)가 함께 있어야 판정 줄이 나온다.
"""
import argparse
import re
import sys

# 우선순위 순서 — 앞이 이긴다. 확증 결함과 미판정이 같은 실행에서 나면 `defect` 다
# (설계 §6.4.3). 이 순서를 뒤집으면 오늘 결함으로 잡히던 실행이 내일 미판정으로
# 내려앉는다.
VALUES = ("defect", "not-certified", "clean")

# 닫힌 열거. **튜플 순서가 곧 `reason:` 우선순위**다 — 앞쪽일수록 「그 뒤 전부를
# 설명한다」: 파이프라인이 아예 안 돈 것 → 대상 자체가 서지 않은 것 → 대조 대상이
# 없는 것 → 리뷰 축 → 차등 축의 해상도 문제.
REASONS = (
    "trivia",               # 파이프라인 전체가 생략됨 (C4 의 두 탈출구 중 하나)
    "kill-switch",          # 차등 테스트가 kill switch 로 생략됨 (나머지 하나)
    "declaration-invalid",  # 트레일러가 있으나 경로 부재 · 한 브랜치에 다른 토픽 키
    "merge-conflict",       # 끝점 합치기가 rc 1 (§6.2.4 · AC7)
    "scope-empty",          # 대조할 대상이 0 인데 변경은 있다
    "findings-lost",        # 리뷰 항목이 소실됐거나 셀 수 없다
    "angle-absent",         # 보안 또는 판정 각도가 absent (§6.3.1)
    "baseline-unrunnable",  # 기준선 축이 안 돌아 귀속의 한쪽이 없음
    "silent-drop",          # 영향분으로 고른 unit 이 HEAD 에서 미확인
    "error-axis",           # 어느 축이든 error 상태가 닿음
    "granularity-smear",    # bulk 도말 또는 smeared
    "e2e-unconfirmed",      # e2e 가 미확인 · 무효인 채 닫혔다 — 맨 뒤: 다른 사유가 있으면 그것이 설명한다
)

# 차등 테스트를 다 재지 못한 까닭이 되는 사유. `error-axis` · `scope-empty` 는 리뷰 축도 쓰는 이름이라
# 판정 줄에서는 어느 축의 것인지 가를 수 없다.
UNMEASURED_REASONS = ("trivia", "kill-switch", "scope-empty", "error-axis",
                      "baseline-unrunnable", "silent-drop", "granularity-smear")

# 판정 줄의 e2e 칸 — 닫힌 열거(색인 K-3).
E2E_STATES = ("pass", "fail", "미확인", "안 함", "걸을 것 없음", "걸을 도구 없음", "꺼짐(kill switch)",
              "무효")
# e2e 가 판정에 더하는 것은 이 둘뿐이다(사유 쪽은 미확인 · 무효 둘이 같은 사유). 나머지 상태는 다른 축이 정한 판정을 바꾸지 않는다(AC3).
E2E_TO_REASON = {"미확인": "e2e-unconfirmed", "무효": "e2e-unconfirmed"}
E2E_DEFECT = ("fail",)

# `diff-test-results.py` 의 `degrade_causes` → 이 어휘.
# `expected-empty`(영향분 0개)와 `no-adapters`(어댑터 0개)에는 설계가 이름을 주지
# 않았다 — 둘 다 「대조할 대상이 0 이다」라서 `scope-empty` 로 보낸다(계획 R-A).
CAUSE_TO_REASON = {
    "expected-empty": "scope-empty",
    "no-adapters": "scope-empty",
    "baseline-unrunnable": "baseline-unrunnable",
    "silent-drop": "silent-drop",
    "error-axis": "error-axis",
    "bulk-pre-existing": "granularity-smear",
    "smeared": "granularity-smear",
}


def fail4(msg):
    # `verdict:` 를 쓰지 않는다 — 그것은 성공 출력의 판정 키다. `field verdict
    # "$text"`(shared/tests/assert.sh:95) 같은 순진한 파서가 이 오류 문장을 넷째
    # 판정값으로 읽는다. 형제 `diff-test-results.py` 의 `print(f"diff-test-results:
    # {msg}", ...)` 와 같은 모양으로 스크립트 이름을 접두사로 쓴다.
    print(f"verdict.py: {msg}", file=sys.stderr)
    raise SystemExit(4)


def read_or_none(path):
    """경로가 없으면 `None`(이 실행이 그 축을 안 쓴다) — 있는데 못 읽으면 exit 4.

    둘을 합치면 파일이 사라진 실행이 조용히 `clean` 으로 샌다.
    """
    if not path:
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError as exc:
        fail4(f"차등 산출물을 읽지 못했다: {path} ({exc})")
    except UnicodeDecodeError as exc:
        # UnicodeDecodeError 는 ValueError 의 하위이지 OSError 가 아니다 — 위 절만
        # 두면 비-UTF-8 입력이 raw traceback + exit 1 로 이 docstring 이 금지한
        # 0/2/4 계약을 그대로 탈출한다. 형제 `diff-test-results.py` 의
        # `read_text_or_fail4`(75-82행)는 이미 이 절을 갖고 있다(qg iter-7 M2) —
        # 여기만 없었던 것이 이번 라운드에서 잡힌 결함이다.
        fail4(f"차등 산출물이 UTF-8 이 아님: {path} ({exc})")


def causes_of(differential_text):
    """`degrade_causes: [...]` 를 정확히 한 번 읽는다. per-adapter 와 집계가 같은 표기다."""
    hits = re.findall(r"^degrade_causes: \[(.*)\]$", differential_text, re.M)
    if len(hits) != 1:
        fail4(f"degrade_causes 줄이 {len(hits)}회 (정확히 1회여야 함)")
    return [c.strip() for c in hits[0].split(",") if c.strip()]


def new_failures_of(differential_text):
    """`new_failures:` 를 정확히 한 번 읽는다 — 값은 아홉 자리 이하의 0 이상 정수 글자뿐이다."""
    hits = re.findall(r"^new_failures: (.*)$", differential_text, re.M)
    if len(hits) != 1:
        fail4(f"new_failures 줄이 {len(hits)}회 (정확히 1회여야 함)")
    if not re.fullmatch(r"[0-9]{1,9}", hits[0]):
        fail4(f"new_failures 값이 아홉 자리 이하의 정수가 아니다: {hits[0][:40]!r}")
    try:
        return int(hits[0])
    except ValueError:
        fail4(f"new_failures 값을 정수로 읽지 못했다: {hits[0][:40]!r}")


_COUNTS = re.compile(r"\{[a-z_]+: [0-9]{1,9}(, [a-z_]+: [0-9]{1,9})*\}")


def measured_count_of(differential_text):
    """잰 테스트 수 — 어댑터마다 있는 `counts:` 줄에서 재지 못한 두 칸을 빼고 더한다."""
    total = 0
    for body in re.findall(r"^    counts: (.*)$", differential_text, re.M):
        if not _COUNTS.fullmatch(body):
            fail4(f"counts 줄을 읽지 못했다: {body[:200]!r}")
        total += sum(int(n) for name, n in re.findall(r"([a-z_]+): ([0-9]+)", body)
                     if name not in ("silent_drop", "baseline_unrunnable"))
    return total


def new_failures_value(differential_text):
    """`--new-failures` 에 실을 값 — `<수>` · `<수>-partial` · `unmeasured`. 스스로 어긋난 파일이면 exit 4."""
    new_failures = new_failures_of(differential_text)
    causes = causes_of(differential_text)
    if measured_count_of(differential_text) == 0:
        if new_failures or not causes:
            fail4("잰 테스트가 0 인데 새 실패가 있거나 degrade_causes 가 비었다")
        return "unmeasured"
    return f"{new_failures}-partial" if causes else str(new_failures)


def differential_reasons(differential_text):
    """`degrade_causes` 를 판정 어휘의 사유로 옮긴다. 모르는 원인은 exit 4."""
    out = []
    for c in causes_of(differential_text):
        if c not in CAUSE_TO_REASON:
            fail4(f"미지의 degrade_cause '{c}'")
        out.append(CAUSE_TO_REASON[c])
    return out


def defect_flag_of(differential_text):
    hits = re.findall(r"^  confirmed_product_defect: (true|false)$",
                      differential_text, re.M)
    if len(hits) != 1:
        fail4(f"confirmed_product_defect 줄이 {len(hits)}회 (정확히 1회여야 함)")
    return hits[0] == "true"


def prior_of(text):
    """앞 판정(`verdict:` · `reason:` · `reasons:` 줄)을 (defect 여부, 사유 목록)으로 되읽는다.

    e2e 를 최종 판정에 더할 때 리뷰·차등 축의 입력을 다시 모으지 않고 마지막 iteration 의
    판정 출력을 그대로 잇는다. 읽은 것이 스스로 모순이면 낙관값으로 채우지 않고 exit 4 다(V8).
    """
    verdicts = re.findall(r"^verdict: (\S+)$", text, re.M)
    if len(verdicts) != 1:
        fail4(f"앞 판정의 verdict 줄이 {len(verdicts)}회 (정확히 1회여야 함)")
    value = verdicts[0]
    if value not in VALUES:
        fail4(f"앞 판정값 '{value}' 가 어휘 밖이다")
    lists = re.findall(r"^reasons: \[(.*)\]$", text, re.M)
    if len(lists) > 1:
        fail4(f"앞 판정의 reasons 줄이 {len(lists)}회")
    reasons = [r.strip() for r in lists[0].split(",") if r.strip()] if lists else []
    for r in reasons:
        if r not in REASONS:
            fail4(f"앞 판정의 사유 '{r}' 가 열거 밖이다")
    heads = re.findall(r"^reason: (\S+)$", text, re.M)
    if value == "not-certified":
        if not reasons or heads != [reasons[0]]:
            fail4("앞 판정이 not-certified 인데 reason 과 reasons 가 맞지 않는다")
    elif heads:
        fail4(f"앞 판정이 {value} 인데 reason 줄이 있다")
    if value == "clean" and reasons:
        fail4("앞 판정이 clean 인데 사유가 있다")
    return value == "defect", reasons


def decide(*, defect=False, review_blocked=False, angle_absent=False,
           differential_text=None, extra_reasons=()):
    reasons = []

    def add(r):
        if r not in REASONS:
            fail4(f"열거 밖 사유 '{r}' — 어휘는 닫혀 있다")
        if r not in reasons:
            reasons.append(r)

    for r in extra_reasons:
        add(r)

    if differential_text is not None:
        for r in differential_reasons(differential_text):
            add(r)
        defect = defect or defect_flag_of(differential_text)

    # 헌장 — 막는 것은 「항목이 소실됐거나 셀 수 없거나 주 판정자가 죽었을 때」다.
    # 모델 다양성 손실 같은 나머지 degrade 는 공시만 한다. 그래서 원장의
    # `degraded`(공시)가 아니라 차단 쪽 술어를 받는다.
    #
    # 그 셋은 **두 사유로 갈린다**(설계 §6.4.3). 앞 둘(소실·미상)은 항목을
    # «잃은» 것이라 `findings-lost` 이고, 셋째(주 판정자 사망)는 아무도 그 축을
    # «안 본» 것이라 `angle-absent` 다 — 각도가 `absent` 인 것과 같은 사실이다
    # (§6.3.5 의 표: 「도출이 잘못돼 아무도 안 불림 → 각도 absent」).
    # 호출자는 `review_blocked=ledger.items_unaccounted()` 와
    # `angle_absent=(막는 각도 — 보안·판정 — 가 absent) or
    # ledger.primary_source_failed()` 로 준다. 다른 전제 각도의 부재는 공시만
    # 하므로(AC12) 이 인자에 절대 닿지 않는다.
    if review_blocked:
        add("findings-lost")
    if angle_absent:
        add("angle-absent")

    reasons.sort(key=REASONS.index)
    if defect:
        return {"verdict": "defect", "reason": None, "reasons": reasons}
    if reasons:
        return {"verdict": "not-certified", "reason": reasons[0], "reasons": reasons}
    return {"verdict": "clean", "reason": None, "reasons": []}


def render(decision):
    # `VALUES` 를 `decide()` · `render()` 어느 쪽도 참조하지 않으면, "판정 어휘가
    # 이 파일 한 곳에만 산다" 는 이 모듈의 존재 이유가 강제되지 않는 문서가 된다.
    # 여기서 막아 값 자체를 그 상수 밖으로 못 나가게 한다.
    if decision["verdict"] not in VALUES:
        fail4(f"열거 밖 판정값 '{decision['verdict']}' — 어휘는 닫혀 있다")
    out = [f"verdict: {decision['verdict']}"]
    if decision["verdict"] == "not-certified":
        if not decision["reason"]:
            fail4("사유 없는 not-certified (AC8)")
        out.append(f"reason: {decision['reason']}")
    if decision["reasons"]:
        out.append("reasons: [" + ", ".join(decision["reasons"]) + "]")
    return "\n".join(out) + "\n"


# 판정 줄(K-3) — 게시 코멘트와 로컬 결과가 싣는 한 줄. 판정값과 같은 파일에서 만든다(V1).
# 판정 인자는 숫자를 만든 직후의 펜스가 낸 결과 줄의 글자 그대로 들어온다 — 모델이 숫자를 고르거나
# 옮겨 적으면 전사 오류가 판정을 바꾼다(R24).
_SHA = re.compile(r"[0-9a-f]{7,40}")
_NEW_FAILURES = re.compile(r"[0-9]{1,9}(-partial)?|unmeasured")


def checked_new_failures(value):
    """새 실패 값을 세 꼴의 글자로 돌려준다 — 그 밖의 꼴은 exit 4."""
    if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
        return str(value)
    if isinstance(value, str) and _NEW_FAILURES.fullmatch(value):
        return value
    fail4(f"new-failures 값이 0 이상의 정수 · <정수>-partial · unmeasured 가운데 하나가 아니다: {value!r}")


def render_line(decision, *, blocking, optional, new_failures, sha,
                e2e=None, e2e_overridden=False):
    if decision["verdict"] not in VALUES:
        fail4(f"열거 밖 판정값 '{decision['verdict']}' — 어휘는 닫혀 있다")
    for name, n in (("blocking", blocking), ("optional", optional)):
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            fail4(f"판정 줄의 {name} 값이 0 이상의 정수가 아니다: {n!r}")
    new_failures = checked_new_failures(new_failures)
    if new_failures == "unmeasured" or new_failures.endswith("-partial"):
        if not any(r in UNMEASURED_REASONS for r in decision["reasons"]):
            fail4(f"new-failures 가 {new_failures} 인데 차등 테스트를 다 재지 못한 사유가 없다")
        new_failures = ("안 잼" if new_failures == "unmeasured"
                        else new_failures.removesuffix("-partial") + "(확인 못 한 것 있음)")
    if not isinstance(sha, str) or not _SHA.fullmatch(sha):
        fail4(f"판정 줄의 sha 가 짧은 커밋 해시가 아니다: {sha!r}")
    head = f"qg: {decision['verdict']}"
    if decision["verdict"] == "not-certified":
        head += f" ({decision['reason']})"
    e2e_part = ""
    if e2e is not None:
        if e2e not in E2E_STATES:
            fail4(f"열거 밖 e2e 상태 '{e2e}'")
        e2e_part = f" · e2e {e2e}" + (" (사람이 뒤집음)" if e2e_overridden else "")
    return (f"{head} · 막는 지적 {blocking} · 선택 {optional} · 차등 새 실패 {new_failures}{e2e_part}"
            f" · {sha}\n")


def render_args(*, blocking=None, optional=None, defect=False, review_blocked=False,
                angle_absent=False, reasons=(), new_failures=None):
    """판정 인자 줄 — 판정 펜스가 이 줄을 따옴표 heredoc 자리로 받아 모양을 검사한 뒤 낱말로 나눠 넘긴다.

    주어진 것만 정해진 차례로 싣는다. 낱말은 정수 · 새 실패 값의 세 꼴 · `REASONS` 의 사유뿐이라 따옴표가 필요 없다.
    """
    parts = []
    for flag, n in (("--blocking", blocking), ("--optional", optional)):
        if n is None:
            continue
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            fail4(f"인자 줄의 {flag} 값이 0 이상의 정수가 아니다: {n!r}")
        parts.append(f"{flag} {n}")
    if new_failures is not None:
        parts.append(f"--new-failures {checked_new_failures(new_failures)}")
    if defect:
        parts.append("--defect")
    if review_blocked:
        parts.append("--review-blocked")
    if angle_absent:
        parts.append("--angle-absent")
    for r in reasons:
        if r not in REASONS:
            fail4(f"열거 밖 사유 '{r}' — 어휘는 닫혀 있다")
    for r in REASONS:
        if r in reasons:
            parts.append(f"--reason {r}")
    return "qg-verdict-args: " + " ".join(parts) + "\n"


def _count(text):
    # 비정수는 argparse 의 exit 2 가 아니라 render_line 의 exit 4 로 가게 문자열 그대로 둔다.
    try:
        return int(text)
    except ValueError:
        return text


def main():
    # -h 로 도움말을 내고 0 으로 끝나지 않는다 — 판정 인자 자리에 들어온 낱말이 판정 없이 성공하지 못하게.
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--differential", default=None)
    ap.add_argument("--defect", action="store_true")
    ap.add_argument("--review-blocked", action="store_true")
    ap.add_argument("--angle-absent", action="store_true")
    ap.add_argument("--reason", action="append", default=[])
    # 판정 줄(K-3). `--line` 이 있으면 아래 넷이 전부 필요하다.
    ap.add_argument("--line", action="store_true")
    ap.add_argument("--blocking", type=_count, default=None)
    ap.add_argument("--optional", type=_count, default=None)
    ap.add_argument("--new-failures", type=_count, default=None)
    ap.add_argument("--sha", default=None)
    ap.add_argument("--prior", default=None)
    ap.add_argument("--e2e", default=None, choices=E2E_STATES)
    ap.add_argument("--e2e-overridden", action="store_true")
    # 판정 줄 대신 차등 축 인자 줄만 낸다 — `--differential` · `--reason` 만 받는다.
    ap.add_argument("--emit-args", action="store_true")
    args, rest = ap.parse_known_args()
    # 판정 줄에서 빠진 두 칸의 인자는 argparse 의 일반 사유로 떨어지지 않고 이름을 짚어 거절한다.
    for tok in rest:
        name = tok.split("=", 1)[0]
        if name == "--excluded":
            print("verdict.py: --excluded 는 받지 않는다 — 판정 줄에 제외 패치 칸이 없다",
                  file=sys.stderr)
            return 2
        if name == "--iter":
            print("verdict.py: --iter 는 받지 않는다 — 판정 줄에 반복 번호 칸이 없다",
                  file=sys.stderr)
            return 2
    if rest:
        ap.error("unrecognized arguments: " + " ".join(rest))
    if args.emit_args and (args.line or args.prior is not None or args.e2e is not None
                           or args.e2e_overridden or args.defect or args.review_blocked
                           or args.angle_absent):
        print("verdict.py: --emit-args 는 --differential · --reason 만 받는다 "
              "(--line · --prior · --e2e · --defect · --review-blocked · --angle-absent 와 함께 쓰지 않는다)",
              file=sys.stderr)
        return 2
    line_vals = (args.blocking, args.optional, args.new_failures, args.sha)
    if args.line and any(v is None for v in line_vals):
        print("verdict.py: --line 은 --blocking --optional --new-failures "
              "--sha 를 모두 받는다", file=sys.stderr)
        return 2
    if not args.line and any(v is not None for v in line_vals):
        print("verdict.py: 판정 줄 값은 --line 없이는 의미가 없다", file=sys.stderr)
        return 2
    # `--prior` 는 마지막 iteration 의 판정 출력을 잇는다 — 리뷰·차등 축 입력이나 그 판정의 결과
    # (`--defect` · `--reason`)를 함께 주면 같은 축이 두 번 들어간다. 잘못된 호출(2)이다.
    if args.prior is not None and (args.prior == "" or args.differential is not None
                                   or args.review_blocked or args.angle_absent
                                   or args.defect or args.reason):
        print("verdict.py: --prior 는 빈 문자열을 받지 않고 --differential · --review-blocked · "
              "--angle-absent · --defect · --reason 과 함께 쓰지 않는다", file=sys.stderr)
        return 2
    if (args.e2e is not None or args.e2e_overridden) and not args.line:
        print("verdict.py: --e2e · --e2e-overridden 는 --line 과 함께 쓴다", file=sys.stderr)
        return 2
    if args.e2e_overridden and args.e2e is None:
        print("verdict.py: --e2e-overridden 는 --e2e 와 함께 쓴다", file=sys.stderr)
        return 2
    # 기본값을 `""` 로 두면 "플래그를 안 줬다" 와 "빈 경로를 줬다" 가 같은 값이
    # 된다 — 값을 못 구한 호출자가 `--differential "$DIFF_YAML"` 을 빈 변수로
    # 호출하면 차등 축이 조용히 사라지고 `clean` 으로 인증된다(read_or_none 의
    # docstring 이 금지한 바로 그 새는 경로). 기본값을 `None` 으로 바꿔 두 경우를
    # 구별하고, **명시적으로 빈 문자열**을 주면 usage 오류(exit 2)로 막는다 —
    # exit 4(fail-closed 판정 실패)가 아니라 exit 2(잘못된 호출)다: 이것은 판정
    # 축의 문제가 아니라 호출 자체가 말이 안 되는 것이다.
    if args.differential is not None and args.differential == "":
        print("verdict.py: --differential 은 빈 문자열을 받지 않는다 "
              "(플래그를 생략하거나 실제 경로를 줘라)", file=sys.stderr)
        return 2
    if args.emit_args:
        if args.differential is None and not args.reason:
            print("verdict.py: --emit-args 는 --differential 이나 --reason 이 있어야 한다", file=sys.stderr)
            return 2
        text = read_or_none(args.differential)
        reasons, defect, new_failures = list(args.reason), False, "unmeasured"
        if text is not None:
            new_failures = new_failures_value(text)
            reasons += differential_reasons(text)
            defect = defect_flag_of(text)
        sys.stdout.write(render_args(new_failures=new_failures, defect=defect, reasons=reasons))
        return 0
    defect, extra = args.defect, list(args.reason)
    if args.prior is not None:
        defect, extra = prior_of(read_or_none(args.prior))
    if args.e2e is not None:
        defect = defect or args.e2e in E2E_DEFECT
        if args.e2e in E2E_TO_REASON:
            extra.append(E2E_TO_REASON[args.e2e])
    decision = decide(
        defect=defect,
        review_blocked=args.review_blocked,
        angle_absent=args.angle_absent,
        differential_text=read_or_none(args.differential),
        extra_reasons=extra,
    )
    out = render(decision)
    if args.line:
        out += render_line(decision, blocking=args.blocking, optional=args.optional,
                           new_failures=args.new_failures, sha=args.sha,
                           e2e=args.e2e, e2e_overridden=args.e2e_overridden)
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
