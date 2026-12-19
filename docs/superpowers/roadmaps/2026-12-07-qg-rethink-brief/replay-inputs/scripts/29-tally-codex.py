"""E4 — 따로 돌린 codex 의 판정을 지금 구성(codex 없이) · 기본 리뷰의 판정 옆에 놓는다.

결함마다 한 줄: 지금 구성(codex 없이) · codex 만 · 둘을 합치면 · 기본 리뷰. match/tally-codex.json 으로도 쓴다.
"""
import json
import pathlib

E4 = pathlib.Path("<E4>")
M = E4 / "match"
CASES = {"C-pr194": "B-pr194", "C-pr226": "B-pr226", "C-pr338": "B-pr338", "C-pr346": "B-pr346",
         "C-pr370": "R-pr370", "C-pr388": "R-pr388", "C-pr396": "R-pr396"}
tally = json.loads((M / "tally.json").read_text(encoding="utf-8"))
truth = json.loads((M / "truth.json").read_text(encoding="utf-8"))
by = {(r["id"], r["config"]): r for r in tally}
HIT = ("맞춤", "부분")
rows = []
for ccase, src in CASES.items():
    vf = M / f"{ccase}.verdict.json"
    run = truth[src]["runs"]["qg"]
    cf = E4 / "runs" / run / "codex/findings.json"
    if not cf.exists():
        print(f"{ccase}: codex 실행 없음")
        continue
    crec = json.loads(cf.read_text(encoding="utf-8"))
    if crec["meta"]["codex_failed"]:
        print(f"{ccase}: codex 가 돌지 못했다({crec['meta']['reason']})")
        continue
    if not vf.exists():
        print(f"{ccase}: 판정 아직 없음")
        continue
    v = json.loads(vf.read_text(encoding="utf-8"))
    for d in v["defects"]:
        did = d["id"]
        qg = by.get((did, "qg"))
        base = by.get((did, "base")) or by.get(("A" + did[1:], "base"))
        refs = d["가"]["findings"]
        blk = any(crec["findings"][int(x[1:]) - 1]["blocking"] for x in refs)
        how = next(df["how_found"] for df in truth[src]["defects"] if df["id"] == did)
        row = {"case": ccase, "id": did, "sample": truth[src]["sample"], "how_found": how,
               "qg": qg["verdict"], "qg_blocking": qg["blocking"],
               "codex": d["가"]["verdict"], "codex_blocking": blk, "codex_findings": refs, "codex_why": d["가"]["why"],
               "base": base["verdict"], "base_blocking": base["blocking"],
               "qg_or_codex": qg["verdict"] in HIT or d["가"]["verdict"] in HIT}
        rows.append(row)
        print(f"{did:9} 지금 구성 {row['qg']:3} · codex {row['codex']:3}{'(막는)' if blk else ''} {refs} · 기본 리뷰 {row['base']:3} — {row['codex_why'][:110]}")
(M / "tally-codex.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


def line(name, rs):
    n = len(rs)
    q = sum(r["qg"] in HIT for r in rs)
    c = sum(r["codex"] in HIT for r in rs)
    u = sum(r["qg_or_codex"] for r in rs)
    b = sum(r["base"] in HIT for r in rs)
    only = sum(r["codex"] in HIT and r["qg"] not in HIT for r in rs)
    print(f"{name}: 결함 {n} · 지금 구성(codex 없이) {q} · codex 만 {c} · 합치면 {u} (codex 가 새로 보탠 것 {only}) · 기본 리뷰 {b}")


print()
for case in sorted({r["case"] for r in rows}):
    line(case, [r for r in rows if r["case"] == case])
line("다시 돌림(codex 가 돈 사례)", [r for r in rows if r["sample"] == "다시 돌림"])
line("수정 PR · 쓰다가 · 다른 도구(codex 가 돈 사례)", [r for r in rows if r["sample"] == "수정 PR" and r["how_found"] != "나중 리뷰"])
line("전체", rows)
