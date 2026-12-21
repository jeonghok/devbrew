"""E4 — 판정 결과 집계. match/<사례>.verdict.json + key.json + runs/<실행>/findings.json → tally.json 과 표."""
import json
import pathlib
import re

E4 = pathlib.Path("<E4>")
MATCH = E4 / "match"
truth = json.loads((MATCH / "truth.json").read_text(encoding="utf-8"))
key = json.loads((MATCH / "key.json").read_text(encoding="utf-8"))
TEST_HEAVY = {"A-pr384", "A-pr387", "A-pr388"}

rows = []  # 결함 × 구성
missing = []
for case, t in truth.items():
    vp = MATCH / f"{case}.verdict.json"
    if not vp.exists():
        missing.append(case)
        continue
    v = json.loads(vp.read_text(encoding="utf-8"))
    by_id = {d["id"]: d for d in v["defects"]}
    fnd = {cfg: json.loads((E4 / "runs" / run / "findings.json").read_text(encoding="utf-8")) for cfg, run in t["runs"].items()}
    for d in t["defects"]:
        jd = by_id.get(d["id"])
        if jd is None:
            missing.append(f"{case}:{d['id']}")
            continue
        for lab, cfg in key[case].items():
            j = jd.get(lab)
            if j is None:
                missing.append(f"{case}:{d['id']}:{lab}")
                continue
            idx = [int(re.sub(r"\D", "", x)) for x in j.get("findings", []) if re.sub(r"\D", "", x)]
            fs = [fnd[cfg]["findings"][i - 1] for i in idx if 0 < i <= len(fnd[cfg]["findings"])]
            rows.append({"case": case, "sample": t["sample"], "id": d["id"], "file": d["file"], "how_found": d["how_found"],
                         "config": cfg, "verdict": j["verdict"], "blocking": any(f["blocking"] for f in fs),
                         "sev": [f["severity"] for f in fs], "labels": j.get("findings", []), "why": j.get("why", ""),
                         "what": d["what"][:160], "archived_severity": d.get("archived_severity", "")})

(MATCH / "tally.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


def summ(sel, title):
    n = len(sel)
    if not n:
        return
    hit = sum(r["verdict"] == "맞춤" for r in sel)
    part = sum(r["verdict"] == "부분" for r in sel)
    amb = sum(r["verdict"] == "애매" for r in sel)
    none = sum(r["verdict"] == "없음" for r in sel)
    blk = sum(r["verdict"] == "맞춤" and r["blocking"] for r in sel)
    pblk = sum(r["verdict"] in ("맞춤", "부분") and r["blocking"] for r in sel)
    print(f"{title}: 결함 {n} · 맞춤 {hit}({hit * 100 // n}%) · 부분 {part} · 맞춤+부분 {hit + part}({(hit + part) * 100 // n}%) · "
          f"그중 막는 등급 {pblk}({pblk * 100 // n}%) · 맞춤이면서 막는 등급 {blk} · 애매 {amb} · 없음 {none}")


print("판정이 아직 없는 것:", missing or "없음")
A = [r for r in rows if r["sample"] == "보관"]
summ(A, "보관 표본 · 기본 리뷰 · 전체")
summ([r for r in A if r["case"] not in TEST_HEAVY], "보관 표본 · 기본 리뷰 · #384 #387 #388 뺌")
summ([r for r in A if r["case"] in TEST_HEAVY], "보관 표본 · 기본 리뷰 · #384 #387 #388 만")
for sev in ("CRITICAL", "IMPORTANT", "SUGGESTION"):
    summ([r for r in A if r["archived_severity"] == sev], f"보관 표본 · 기본 리뷰 · 보관 등급 {sev}")
kinds = {"테스트 파일": lambda f: "/tests/" in f, "문서": lambda f: f.startswith("docs/"),
         "판 파일": lambda f: f.endswith("plugin.json")}
rest = [r for r in A if not any(k(r["file"]) for k in kinds.values())]
for name, k in kinds.items():
    summ([r for r in A if k(r["file"])], f"보관 표본 · 기본 리뷰 · {name}")
summ(rest, "보관 표본 · 기본 리뷰 · 그 밖(스크립트 · skill 글)")
for case in truth:
    summ([r for r in A if r["case"] == case], f"  {case}")
R = [r for r in rows if r["sample"] == "다시 돌림"]
summ(R, "다시 돌림 · 지금 구성 · 세 사례")
for pr in ("370", "396", "388"):
    summ([r for r in R if r["case"] == f"R-pr{pr}"], f"  R-pr{pr} 지금 구성")
    summ([r for r in A if r["case"] == f"A-pr{pr}"], f"  A-pr{pr} 기본 리뷰")
B = [r for r in rows if r["sample"] == "수정 PR"]
for cfg in ("qg", "base"):
    summ([r for r in B if r["config"] == cfg and r["how_found"] != "나중 리뷰"], f"수정 PR 표본 · {cfg} · 쓰다가 · 다른 도구")
    summ([r for r in B if r["config"] == cfg and r["how_found"] == "나중 리뷰"], f"수정 PR 표본 · {cfg} · 나중 리뷰")
for r in B:
    print(f"  {r['id']} {r['config']:<4} {r['verdict']} 막는등급={r['blocking']} {r['sev']} — {r['why'][:110]}")
cost = {}
for case, t in truth.items():
    for cfg, run in t["runs"].items():
        p = E4 / "runs" / run / "findings.json"
        if p.exists():
            m = json.loads(p.read_text(encoding="utf-8"))["meta"]
            c = cost.setdefault((t["sample"], cfg), [0, 0.0, 0, 0])
            c[0] += 1; c[1] += m["cost"] or 0; c[2] += (m["ms"] or 0)
            c[3] += len(json.loads(p.read_text(encoding="utf-8"))["findings"])
for (s, cfg), c in cost.items():
    print(f"비용 {s} · {cfg}: 실행 {c[0]} · ${c[1]:.2f} · 평균 {c[2] / c[0] / 60000:.1f}분 · 지적 {c[3]}")
