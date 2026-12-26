"""상태줄을 제한 300초로 한 번 낸다 — 상태줄의 「내용」 을 보는 테스트가 컴퓨터가 바쁠 때 「시간 초과」 를 받지 않게 한다.

    python3 statusline_long.py <control_plane.py 경로>

제한 시간 자체를 보는 확인은 이것을 쓰지 않는다 — control_plane.py 를 직접 불러 제품의 제한으로 잰다.
표준 입력 · 환경 · 작업 폴더는 그대로 물려받는다. 스크립트의 글자는 고치지 않고 불러온 모듈의 값만 바꾼다.

종료 코드: 0 상태줄을 냈다 · 97 늘린 제한에서도 「시간 초과」(출력은 그대로 낸다) · 2 다른 파일이 불려 왔거나
바꿀 제한 값이 없다 · 1 상태줄이 「상태줄 내부 오류」 를 냈거나(출력은 그대로 낸다) 그 밖의 예외가 났다.
0 이 아니면 표준 오류에 한 줄을 적고, 환경 변수 STATUSLINE_LONG_FAILS 가 가리키는 파일이 있으면 거기에도
한 줄을 더한다 — 부른 쪽이 종료 코드를 버려도 남는다.
"""
import contextlib
import importlib
import io
import os
import sys

LIMIT = 300.0


def run(path):
    """(종료 코드, 실패 사유)"""
    path = os.path.realpath(path)
    sys.path.insert(0, os.path.dirname(path))
    cp = importlib.import_module("control_plane")
    if os.path.realpath(cp.__file__) != path:
        return 2, "다른 파일이 불려 왔다: %s" % cp.__file__
    if not isinstance(getattr(cp, "STATUSLINE_BUDGET", None), float):
        return 2, "바꿀 제한 값 STATUSLINE_BUDGET 이 없거나 소수가 아니다"
    cp.STATUSLINE_BUDGET = LIMIT
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            rc = cp.main(["statusline"])
    finally:
        sys.stdout.write(out.getvalue())
        sys.stdout.flush()
    if rc:
        return rc, "상태줄 명령이 종료 코드 %s 로 끝났다" % rc
    if "시간 초과" in out.getvalue():
        return 97, "제한 %g초로도 시간 초과다" % LIMIT
    if "상태줄 내부 오류" in out.getvalue():   # 상태줄은 예외를 삼키고 0 으로 끝난다. 「검사 불가」 만으로는 걸지 않는다 — 올바른 결과일 때가 있다
        return 1, out.getvalue()
    return 0, ""


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        rc, why = run(sys.argv[1])
    except BaseException as exc:  # noqa: BLE001 — 어떻게 끝나든 실패를 한 줄 남긴다
        rc, why = 1, "%s: %s" % (type(exc).__name__, exc)
    if rc:
        line = "statusline_long: rc %s — %s\n" % (rc, " ".join(why.split()))
        sys.stderr.write(line)
        log = os.environ.get("STATUSLINE_LONG_FAILS")
        if log:
            with open(log, "a", encoding="utf-8") as fh:
                fh.write(line)
    return rc


if __name__ == "__main__":
    sys.exit(main())
