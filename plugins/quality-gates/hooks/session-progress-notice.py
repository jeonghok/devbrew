"""SessionStart(compact) 훅 — 이 세션의 판정이나 게시 기록이 없는 qg 결과와 끝 표시 없는 문서 비평을 알린다. 어느 길로도 0 으로 끝난다."""
import json
import os
import sys
sys.dont_write_bytecode = True   # 아래 import 가 .pyc 를 남기지 않게 한다
event = None
try:
    event = json.loads(sys.stdin.buffer.read())
    if not isinstance(event, dict):
        raise TypeError
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), "scripts"))
    from session_progress import notice
    said = notice(event)
    (said or "").encode("utf-8")   # 낼 수 없는 글자가 든 경로는 여기서 멈춘다
except Exception as exc:
    why = "훅이 멈춰 {0}({1})." if isinstance(event, dict) else "훅 입력을 읽지 못해 {0}."
    said = "[quality-gates] 압축 직후 확인 — " + why.format("이 세션의 진행 파일을 확인하지 못했다", type(exc).__name__)
if said:
    body = {"hookEventName": "SessionStart", "additionalContext": said}
    sys.stdout.buffer.write(json.dumps({"hookSpecificOutput": body}, ensure_ascii=False).encode("utf-8") + b"\n")
