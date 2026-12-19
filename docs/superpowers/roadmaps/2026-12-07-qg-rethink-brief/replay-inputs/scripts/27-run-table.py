"""E4 — 실행마다 한 줄: 지적 수 · 막는 등급 · 낮춘 수 · 걸린 시간 · 쓴 양 · 판정 줄."""
import json
import pathlib
import re

RUNS = pathlib.Path("<E4>/runs")
for d in sorted(RUNS.iterdir()):
    f = d / "findings.json"
    if not f.exists():
        print(f"{d.name}\t(findings.json 없음)")
        continue
    r = json.loads(f.read_text(encoding="utf-8"))
    fs = r["findings"]
    m = r["meta"]
    low = sum("낮춤" in str(x.get("severity")) for x in fs)
    sev = {}
    for x in fs:
        k = re.sub(r"\(.*", "", str(x.get("severity")))
        sev[k] = sev.get(k, 0) + 1
    codex = sum("codex" in str(x.get("agent")) for x in fs)
    print(f"{d.name}\t지적 {len(fs)}\t막는 {sum(x['blocking'] for x in fs)}\t낮춤 {low}\tcodex 낀 것 {codex}\t"
          f"{(m.get('ms') or 0) / 60000:.1f}분\t${(m.get('cost') or 0):.2f}\t{sev}\t{m.get('verdict', '')}")
