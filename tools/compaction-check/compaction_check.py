#!/usr/bin/env python3
"""claude -p 를 띄워 실제로 압축을 일으키고, 압축마다 무엇이 다시 붙고 무엇을 읽었는지 JSON 으로 낸다.

모델을 실제로 부른다. 잘 이어 갔는지와 단계 도중이었는지는 판정하지 않는다 — 결과의 before ·
reads · last_text 를 보고 돌린 쪽이 정한다. 질문 창에는 답하지 않는다.

종료 코드: 0 노린 대화에 압축이 있다(same · resume 은 본체, subagent 는 하위 agent)
          1 압축이 일어나지 않았다   2 사용법
          3 claude 를 띄우지 못했거나, 답을 다 내기 전에 끝났거나, --turn-timeout 을 넘겼거나,
            대화 기록을 찾지 못했다

--workdir 에 남기는 것: claude-stderr-<세션>.log(claude 의 표준 오류) ·
hooklog.jsonl 과 probe-plugin/(이 폴더의 시험용 플러그인을 줬을 때).

대화 기록은 Claude Code 설정 폴더(CLAUDE_CONFIG_DIR, 없으면 ~/.claude)의
projects/*/<세션>.jsonl 이고, 하위 agent 의 것은 그 옆 <세션>/subagents/ 에 있다.

이 도구가 고칠 수 없는 것:
- MCP 연결의 도구 이름이 자동 압축의 때를 바꿀 수 있다.
- 명령 실행 도구를 허락하면 떨어져 나간 자식 프로세스가 남을 수 있다.
- 옛 대화형 판(2.1.335)의 수동 압축이 mid_turn 으로 나올 수 있다.

POSIX(macOS · Linux) 전용이다.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import queue
import shutil
import signal
import subprocess
import sys
import threading
import time
import traceback
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compaction_report import exit_code, summarize  # noqa: E402

PROBE = os.path.join(HERE, "probe-plugin")
PROBE_SIZES = {"bigprobe": 70000, "smallprobe": 5000}
HOOKLOG = "COMPACTION_CHECK_HOOKLOG"
WINDOW = "CLAUDE_CODE_AUTO_COMPACT_WINDOW"
PCT = "CLAUDE_AUTOCOMPACT_PCT_OVERRIDE"


class RunFailed(Exception):
    """claude 를 끝까지 돌리지 못했다."""


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--plugin-dir", action="append", required=True, metavar="폴더",
                   help="실을 플러그인 폴더. 여러 번 줄 수 있다")
    p.add_argument("--skill", action="append", default=[], metavar="/이름",
                   help="부를 skill 명령. 준 차례대로 보낸다")
    p.add_argument("--then", action="append", default=[], metavar="글",
                   help="skill 뒤에 이어서 보낼 글. 준 차례대로 보낸다")
    p.add_argument("--case", required=True, choices=("same", "resume", "subagent"),
                   help="같은 프로세스 · 재개한 프로세스 · 하위 agent. subagent 는 --compact auto 와만 쓰고 "
                        "--tools 에 Agent 가 있어야 한다")
    p.add_argument("--compact", required=True, choices=("manual", "auto"),
                   help="/compact 를 보낸다 · 압축 창을 낮춰 저절로 일어나게 한다")
    p.add_argument("--compact-after", type=int, metavar="n",
                   help="몇 번째 글 뒤에 압축할지(보내는 글 전체에서 1부터). resume 은 여기서 프로세스를 "
                        "가른다. 기본은 --skill 수. same · subagent 의 auto 에서는 쓰이지 않는다")
    p.add_argument("--window", type=int, default=100000, help="auto 일 때 " + WINDOW + " (기본 100000)")
    p.add_argument("--pct", type=int, default=45, help="auto 일 때 " + PCT + " (기본 45)")
    p.add_argument("--model", required=True)
    p.add_argument("--tools", default="Read",
                   help="쉼표로 가른 도구 이름. claude 의 --tools 와 --allowedTools 에 같은 값을 준다(기본 Read). "
                        "실제 세션처럼 재려면 Skill 을 넣는다")
    p.add_argument("--workdir", required=True, metavar="폴더",
                   help="claude 를 띄울 시험 폴더. 부른 쪽이 만든 임시 폴더나 사본")
    p.add_argument("--session-id", metavar="uuid", help="세션 번호. 없으면 만든다")
    p.add_argument("--turn-timeout", type=float, default=600, metavar="초",
                   help="글 하나의 답을 기다리는 시간(기본 600)")
    p.add_argument("--out", metavar="경로", help="결과 JSON 을 쓸 파일. 없으면 표준 출력")
    args = p.parse_args(argv)

    if args.case == "subagent" and args.compact == "manual":
        p.error("--case subagent 는 --compact auto 와만 쓴다 — 이 도구는 본체에만 글을 보낸다")
    for folder in args.plugin_dir:
        if not os.path.isdir(folder):
            p.error("--plugin-dir 가 폴더가 아니다: " + folder)
    if not os.path.isdir(args.workdir):
        p.error("--workdir 가 폴더가 아니다: " + args.workdir)
    if args.out and not os.path.isdir(os.path.dirname(os.path.abspath(args.out))):
        p.error("--out 을 둘 폴더가 없다: " + args.out)
    for skill in args.skill:
        if not skill.startswith("/") or not skill[1:].split():
            p.error("--skill 은 / 로 시작하는 명령이다: " + skill)
    if args.session_id is None:
        args.session_id = str(uuid.uuid4())
    try:
        uuid.UUID(args.session_id)
    except ValueError:
        p.error("--session-id 가 uuid 가 아니다: " + args.session_id)

    count = len(args.skill) + len(args.then)
    if not count:
        p.error("보낼 글이 없다 — --skill 이나 --then 을 준다")
    if args.compact_after is None:
        args.compact_after = len(args.skill)
    splits = args.case == "resume" or args.compact == "manual"
    # 저절로 압축되는 resume 은 다시 이은 프로세스에 보낼 글이 있어야 한다.
    last = count - 1 if args.compact == "auto" else count
    if splits and not 1 <= args.compact_after <= last:
        p.error("--compact-after 는 1 과 %d 사이여야 한다: %d" % (last, args.compact_after))
    return args


def plan(args: argparse.Namespace) -> list[tuple[list[str], list[str], bool]]:
    """띄울 프로세스마다 (세션 인자, 보낼 글, 압축 창을 낮추는가)."""
    new, again = ["--session-id", args.session_id], ["--resume", args.session_id]
    messages = args.skill + args.then
    head, tail = messages[:args.compact_after], messages[args.compact_after:]
    if args.compact == "manual":
        tail = ["/compact"] + tail
    low = args.compact == "auto"
    if args.case == "resume":
        return [(new, head, False), (again, tail, low)]
    return [(new, head + tail, low)]


def fill_probe(workdir: str) -> str:
    """시험용 플러그인을 workdir 에 복사하고 skill 본문을 채움 줄로 늘린다."""
    copy = os.path.join(workdir, "probe-plugin")
    shutil.copytree(PROBE, copy, dirs_exist_ok=True)
    for name, size in PROBE_SIZES.items():
        filler = ""
        while len(filler) <= size:
            filler += "MARK-%06d filler line for the probe, no action needed.\n" % len(filler)
        with open(os.path.join(copy, "skills", name, "SKILL.md"), "a", encoding="utf-8") as f:
            f.write(filler)
    return copy


def drive(command: list[str], messages: list[str], cwd: str, env: dict, stderr,
          timeout: float) -> None:
    """글 하나를 보내고 result 줄까지 읽기를 되풀이한다. 끝까지 못 가면 프로세스를 멈추고 RunFailed."""
    # 따로 묶어 띄운다 — 멈출 때 claude 가 띄운 것까지 함께 멈춘다.
    try:
        proc = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=stderr, start_new_session=True,
                                encoding="utf-8", errors="replace")
    except OSError as e:
        raise RunFailed("claude 를 띄우지 못했다: %s" % e)
    lines: queue.Queue = queue.Queue()
    threading.Thread(target=_pump, args=(proc.stdout, lines), daemon=True).start()
    finished = False
    try:
        for message in messages:
            # 읽지 않는 프로세스에 쓰다가 막혀도 시간 제한이 걸리게 따로 쓴다.
            threading.Thread(target=_send, args=(proc.stdin, message), daemon=True).start()
            _wait_result(lines, message, timeout)
        _close(proc.stdin)
        deadline = time.monotonic() + timeout
        while _next_line(lines, deadline, "모든 답을 낸 뒤 끝나기를 기다리다") is not None:
            pass
        try:
            code = proc.wait(timeout=max(1.0, deadline - time.monotonic()))
        except subprocess.TimeoutExpired:
            raise RunFailed("claude 가 모든 답을 낸 뒤 끝나지 않았다")
        finished = True
        if code:
            note("claude 가 모든 답을 낸 뒤 종료 코드 %d 로 끝났다" % code)
    finally:
        if not finished:
            _stop(proc)


def _pump(stream, lines: queue.Queue) -> None:
    for line in stream:
        lines.put(line)
    lines.put(None)


def _send(stream, text: str) -> None:
    message = {"type": "user", "message": {"role": "user", "content": text}}
    try:
        stream.write(json.dumps(message) + "\n")
        stream.flush()
    except (OSError, ValueError):
        pass  # 프로세스가 먼저 끝났다 — 읽는 쪽이 알아챈다.


def _close(stream) -> None:
    try:
        stream.close()
    except OSError:
        pass


def _next_line(lines: queue.Queue, deadline: float, doing: str):
    try:
        return lines.get(timeout=max(0.0, deadline - time.monotonic()))
    except queue.Empty:
        raise RunFailed("%s --turn-timeout 을 넘겼다" % doing)


def _wait_result(lines: queue.Queue, message: str, timeout: float) -> None:
    deadline = time.monotonic() + timeout
    while True:
        line = _next_line(lines, deadline, "「%s」 의 답을 기다리다" % message[:60])
        if line is None:
            raise RunFailed("「%s」 의 답을 내기 전에 claude 가 끝났다" % message[:60])
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            if event.get("is_error"):
                note("「%s」 의 답이 오류다: %s" % (message[:60], str(event.get("result") or event.get("subtype"))[:500]))
            return


def _stop(proc: subprocess.Popen) -> None:
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(proc.pid, sig)
        except (ProcessLookupError, PermissionError):
            pass  # 이미 끝났다.
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            continue


def read_transcripts(session_id: str) -> tuple[list[str], dict[str, list[str]]]:
    config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    base = os.path.join(glob.escape(config), "projects", "*", session_id)
    found = sorted(glob.glob(base + ".jsonl"), key=os.path.getmtime)
    if not found:
        raise RunFailed("대화 기록을 찾지 못했다: " + base + ".jsonl")
    subs = {os.path.splitext(os.path.basename(path))[0]: _lines(path)
            for path in glob.glob(os.path.join(base, "subagents", "*.jsonl"))}
    return _lines(found[-1]), subs


def _lines(path: str) -> list[str]:
    # splitlines 는 글 속의 U+2028 에서도 줄을 갈라 기록을 깨뜨린다.
    with open(path, encoding="utf-8", errors="replace", newline="\n") as f:
        return f.read().split("\n")


def hook_events(hooklog: str, session_id: str) -> list[dict]:
    """시험용 플러그인의 훅이 이 세션에서 적은 것. 그 플러그인을 주지 않았으면 비어 있다."""
    if not os.path.exists(hooklog):
        return []
    events = [json.loads(line) for line in _lines(hooklog) if line]
    return [{"source": e.get("source"), "agent_id": e.get("agent_id")}
            for e in events if e.get("session_id") == session_id]


def note(text: str) -> None:
    print("compaction-check: " + text, file=sys.stderr)


def tail(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as f:
        return "".join(f.readlines()[-20:]).rstrip("\n")


def run(args: argparse.Namespace, stderr_log: str) -> int:
    workdir = os.path.abspath(args.workdir)
    hooklog = os.path.join(workdir, "hooklog.jsonl")
    plugins = [fill_probe(workdir) if os.path.realpath(d) == os.path.realpath(PROBE)
               else os.path.abspath(d) for d in args.plugin_dir]
    # 부른 셸에 있던 압축 값이 낮추지 않아야 할 프로세스에 섞이지 않게 뺀다.
    env = {k: v for k, v in os.environ.items() if k not in (WINDOW, PCT)}
    env[HOOKLOG] = hooklog
    lowered = dict(env, **{WINDOW: str(args.window), PCT: str(args.pct)})
    base = ["claude", "-p", "--model", args.model, "--setting-sources", "project"]
    for folder in plugins:
        base += ["--plugin-dir", folder]
    base += ["--tools", args.tools, "--allowedTools", args.tools, "--input-format", "stream-json",
             "--output-format", "stream-json", "--verbose"]
    with open(stderr_log, "ab") as log:
        for session, messages, low in plan(args):
            drive(base + session, messages, workdir, lowered if low else env, log,
                  args.turn_timeout)

    main_lines, subs = read_transcripts(args.session_id)
    report = summarize(main_lines, subs, [s[1:].split()[0] for s in args.skill])
    report.update({"case": args.case, "compact": args.compact, "session_id": args.session_id,
                   "hook_events": hook_events(hooklog, args.session_id)})
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    code = exit_code(report, args.case)
    if code:
        note("압축이 일어나지 않았다 — %s 대화 기록에 압축 줄이 없다 (세션 %s)"
             % ("하위 agent 의" if args.case == "subagent" else "본체의", args.session_id))
        note("claude 의 표준 오류: " + stderr_log)
    return code


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    # 밖에서 멈춰도 finally 가 돌아 claude 를 남기지 않게 한다.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    stderr_log = os.path.join(os.path.abspath(args.workdir), "claude-stderr-%s.log" % args.session_id)
    try:
        return run(args, stderr_log)
    except RunFailed as e:
        note("%s (세션 %s)" % (e, args.session_id))
        note("claude 의 표준 오류: " + stderr_log)
        print(tail(stderr_log), file=sys.stderr)
    except Exception:  # 종료 코드 1 은 「압축 없음」 뿐이다.
        traceback.print_exc()
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
