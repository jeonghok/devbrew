"""E4 — 누가 잡았나: 보관 표본의 정답 60개를 낸 리뷰어 · 이번에 돌린 지금 구성 실행에서 맞춘 지적을 낸 리뷰어 · 재비판이 낮춘 수.
(다른 모델 계열의 눈과 재비판의 효과를 잴 수 있는 만큼 — OQ18)"""
import collections
import json
import pathlib
import re

import yaml

E4 = pathlib.Path("<E4>")
ARCH = pathlib.Path("<ARCHIVE>")
truth = json.load(open(E4 / "match/truth.json"))
road = {}
for ln in (E4 / "archive-fixed.tsv").read_text(encoding="utf-8").splitlines():
    r, name, *_ = ln.split("\t")
    road[name] = r

print("=== 보관 표본: 정답을 낸 리뷰어")
sets = collections.Counter()
solo = collections.Counter()
keys = collections.Counter()
per_def = {}
nomatch = 0
for case, t in truth.items():
    if t["sample"] != "보관":
        continue
    name = t["archive"]
    fy = ARCH / road[name] / "files/report" / name / "findings-pre-merge.yaml"
    arr = (yaml.safe_load(fy.read_text(encoding="utf-8")) or {}).get("findings") or []
    for f in arr:
        for k in f:
            keys[k] += 1
    for d in t["defects"]:
        line = int(re.sub(r"\D", "", d["where"]))
        ags = sorted({str(f.get("agent")) for f in arr if f.get("file") == d["file"] and f.get("line") == line})
        if not ags:
            nomatch += 1
            ags = ["(지적 파일에서 못 찾음)"]
        per_def[d["id"]] = ags
        sets[" + ".join(ags)] += 1
        if len(ags) == 1:
            solo[ags[0]] += 1
for k, v in sets.most_common():
    print(f"  {v:>3}  {k}")
print("혼자 낸 것:", dict(solo), "· 못 찾음", nomatch)
print("지적 파일의 키:", dict(keys))
json.dump(per_def, open(E4 / "match/archive-agents.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("\n=== 보관 폴더 전체: codex 가 지적을 낸 실행")
tot = cod = 0
for fy in sorted(ARCH.glob("*/files/report/qg-*/findings-pre-merge.yaml")):
    try:
        arr = (yaml.safe_load(fy.read_text(encoding="utf-8")) or {}).get("findings") or []
    except Exception:
        continue
    tot += 1
    if any("codex" in str(f.get("agent", "")) for f in arr):
        cod += 1
print(f"  지적 파일 {tot}개 가운데 codex 지적이 든 것 {cod}개")

print("\n=== 이번에 돌린 지금 구성 실행: 맞춘 지적을 낸 리뷰어 · 낮춘 수")
rows = json.load(open(E4 / "match/tally.json"))
for r in rows:
    if r["config"] != "qg" or r["verdict"] not in ("맞춤", "부분"):
        continue
    t = truth[r["case"]]
    f = json.load(open(E4 / "runs" / t["runs"]["qg"] / "findings.json"))["findings"]
    idx = [int(re.sub(r"\D", "", x)) for x in r["labels"]]
    ags = collections.Counter(str(f[i - 1].get("agent")) for i in idx)
    print(f"  {r['id']}: {dict(ags)}")
for case, t in truth.items():
    run = t["runs"].get("qg")
    p = E4 / "runs" / (run or "") / "findings.json"
    if not run or not p.exists():
        continue
    f = json.load(open(p))["findings"]
    by = collections.Counter(str(x.get("agent")) for x in f)
    low = sum("(낮춤)" in x["severity"] for x in f)
    print(f"  {case}: 지적 {len(f)} · 낮춤 {low} · 리뷰어별 {dict(by)}")
