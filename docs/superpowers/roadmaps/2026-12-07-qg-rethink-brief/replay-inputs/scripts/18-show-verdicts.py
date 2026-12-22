"""E4 — 판정 표본 확인용: 사례의 정답 · 판정 이유 · 맞춘 지적을 나란히 보인다. 인자: 사례 이름들."""
import json
import pathlib
import sys

E4 = pathlib.Path("<E4>")
truth = json.load(open(E4 / "match/truth.json"))
key = json.load(open(E4 / "match/key.json"))
for case in sys.argv[1:]:
    t = truth[case]
    v = json.load(open(E4 / f"match/{case}.verdict.json"))
    by = {d["id"]: d for d in t["defects"]}
    for d in v["defects"]:
        k = by[d["id"]]
        print(f"\n## {d['id']} {k['file']} · {k['where'][:60]} [{k.get('archived_severity', k.get('how_found'))}]")
        print("  정답:", k["what"][:320])
        for lab, cfg in key[case].items():
            j = d.get(lab)
            if not j:
                continue
            f = json.load(open(E4 / "runs" / t["runs"][cfg] / "findings.json"))["findings"]
            print(f"  [{lab}={cfg}] {j['verdict']} {j['findings']} — {j['why'][:240]}")
            for x in j["findings"]:
                i = int("".join(c for c in x if c.isdigit()))
                print(f"     {x} [{f[i - 1]['severity']}] {f[i - 1]['file']}:{f[i - 1]['line']} — {f[i - 1]['text'][:280]}")
