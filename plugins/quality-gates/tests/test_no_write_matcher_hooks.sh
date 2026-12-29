#!/usr/bin/env bash
# quality-gates 훅 표면 락 — 훅은 압축 직후 알림(SessionStart · compact) 하나뿐이다. 그것 하나와 plugin.json
# "hooks" 키의 부재가 옛 A1·A2(쓰기 도구에 발화하는 PostToolUse 항목 없음)를 함의한다.
set -euo pipefail
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
FAIL=0
ok()  { echo "  ✓ $1"; }
no()  { echo "  ✗ $1"; FAIL=1; }

files="$(ls -1 plugins/quality-gates/hooks 2>/dev/null | tr '\n' ' ')" || files=""
[[ "$files" == "hooks.json session-progress-notice.py " ]] \
  && ok "A1/A2: hooks/ 의 파일은 둘뿐이다" || no "A1/A2: hooks/ 의 파일이 다르다 [$files]"
hj="$(python3 -c 'import json, sys
hooks = json.load(open(sys.argv[1], encoding="utf-8"))["hooks"]
rows = [(event, str(row.get("matcher")), len(row["hooks"])) for event in hooks for row in hooks[event]]
print("events=" + ",".join(hooks) + " matchers=" + ",".join(r[1] for r in rows) + " commands=" + str(sum(r[2] for r in rows)))
' plugins/quality-gates/hooks/hooks.json 2>/dev/null || echo unreadable)"
[[ "$hj" == "events=SessionStart matchers=compact commands=1" ]] \
  && ok "A1/A2: 등록된 훅은 SessionStart · compact 하나다" || no "A1/A2: 등록된 훅이 하나가 아니거나 읽지 못했다 ($hj)"

# 훅은 plugin.json 에 인라인(`"hooks"` 키)으로도 선언된다 — hooks.json 만으로는 그 길을 못 본다.
PJ=plugins/quality-gates/.claude-plugin/plugin.json
pj="$(python3 -c 'import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
print("name=" + str(d.get("name")) + " hooks=" + ("yes" if "hooks" in d else "no"))' "$PJ" 2>/dev/null || echo unreadable)"
[[ "$pj" == *"hooks=no"* ]] \
  && ok "A1/A2: plugin.json 에 \"hooks\" 키가 없다 (인라인 훅 0개)" || no "A1/A2: plugin.json 에 \"hooks\" 키가 있거나 읽지 못했다 ($pj)"
# 양의 짝 — 위 부재가 파싱 실패나 다른 파일을 읽어서 공허하게 참이 아니다.
[[ "$pj" == "name=quality-gates "* ]] \
  && ok "양의 짝: plugin.json 을 읽었고 name 이 quality-gates 다" || no "plugin.json 을 읽지 못했다 — 위 부재는 공허하다 ($pj)"

exit $FAIL
