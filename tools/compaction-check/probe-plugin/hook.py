"""SessionStart 훅의 입력을 COMPACTION_CHECK_HOOKLOG 파일에 한 줄로 덧붙인다. 아무것도 출력하지 않는다."""
import json
import os
import sys

log = os.environ.get("COMPACTION_CHECK_HOOKLOG")
if log:
    event = json.load(sys.stdin)
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
