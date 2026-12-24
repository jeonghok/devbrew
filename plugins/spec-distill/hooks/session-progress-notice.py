"""압축 직후 이 세션의 끝나지 않은 spec-distill 진행 파일을 모델에게 알린다. 종료 코드는 늘 0 이다."""
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True   # 훅은 아무 파일도 쓰지 않는다 — 가져온 모듈의 .pyc 도
HEAD = "[spec-distill] 압축 직후 확인 — "
try:
    payload = json.loads(sys.stdin.buffer.read())
except Exception:   # JSON 이 아닌 것 · 깨진 글자 · 너무 깊은 겹침
    payload = None
try:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    from session_progress import notice
    text = notice(payload) if isinstance(payload, dict) else HEAD + "훅 입력을 읽지 못해 이 세션의 진행 파일을 확인하지 못했다."
    (text or "").encode("utf-8")   # UTF-8 로 낼 수 없는 경로는 여기서 걸린다
except Exception as exc:
    text = HEAD + "훅이 멈춰 이 세션의 진행 파일을 확인하지 못했다({0}).".format(type(exc).__name__)
if text:
    out = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}
    sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8") + b"\n")
