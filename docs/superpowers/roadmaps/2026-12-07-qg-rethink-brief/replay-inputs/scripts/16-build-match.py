"""E4 — 맞춤 판정 준비: 정답 목록(truth.json) · 실행별 지적 목록(findings.json) · 사례별 판정 입력(match/<사례>.input.md).

판정 입력에는 어느 구성이 낸 지적인지 싣지 않는다 — 사례마다 두 구성을 「리뷰 가」 · 「리뷰 나」 로 섞어 적고,
어느 쪽이 어느 구성인지는 match/key.json 에만 둔다.
"""
import hashlib
import json
import pathlib
import re

import yaml

E4 = pathlib.Path("<E4>")
ARCH = pathlib.Path("<ARCHIVE>")
RUNS = E4 / "runs"
MATCH = E4 / "match"
MATCH.mkdir(exist_ok=True)
LOC = re.compile(r"^(?:CRITICAL|IMPORTANT|SUGGESTION)\s+(\S+?):(\d+)\s*[—-]?\s*(.*)$", re.S)
LOC2 = re.compile(r"^파일:\s*(\S+)\s+줄:\s*(\d+)\s+심각도:\s*(\S+)\s+summary:\s*(.*)$", re.S)

truth = {}

# ── 보관 표본: 실행마다 고친 막는 지적(같은 파일 · 같은 줄은 한 결함으로 묶는다)
for ln in (E4 / "archive-fixed.tsv").read_text(encoding="utf-8").splitlines():
    road, name, _n, _ok, files, rng = ln.split("\t")
    if "-premerge-" not in name:
        continue
    pr = re.search(r"pr(\d+)", name).group(1)
    text = (ARCH / road / "files/report" / name / "qg-review-state.md").read_text(encoding="utf-8")
    sec = text.split("## 막는 지적", 1)[1]
    sec = re.split(r"^## ", sec, maxsplit=1, flags=re.M)[0]
    by_loc = {}
    for blk in re.split(r"^### ", sec, flags=re.M)[1:]:
        m = re.search(r"^- 처리: 고친 커밋 (\S+)", blk, flags=re.M)
        if not m:
            continue
        orig = " ".join(blk.split("- 원문:", 1)[1].split())
        sev = orig.split()[0] if orig.split()[0] in ("CRITICAL", "IMPORTANT", "SUGGESTION") else "?"
        lm = LOC.match(orig)
        if lm:
            f, line, body = lm.group(1), int(lm.group(2)), lm.group(3)
        else:
            lm2 = LOC2.match(orig)
            f, line, sev, body = lm2.group(1), int(lm2.group(2)), lm2.group(3), lm2.group(4)
        d = by_loc.setdefault((f, line), {"file": f, "line": line, "sev": sev, "texts": [], "fix": m.group(1)})
        d["texts"].append(body)
    defects = []
    for i, d in enumerate(by_loc.values(), 1):
        defects.append({
            "id": f"A{pr}-{i}", "file": d["file"], "where": f"{d['line']}행", "what": d["texts"][0],
            "also": d["texts"][1:], "archived_severity": d["sev"], "fixed_by": d["fix"], "how_found": "보관된 실행(지금 구성이 잡음)",
        })
    truth[f"A-pr{pr}"] = {"sample": "보관", "pr": pr, "range": rng, "files": int(files), "archive": name,
                          "defects": defects, "runs": {"base": f"base-{name}"}}

# ── 다시 돌림: 지금 구성을 보관 표본의 세 사례에 다시 돌려, 자기가 잡았던 결함을 또 잡는지 본다(사용자 2026-12-17 「그래」)
for pr in ("370", "396", "388"):
    a = truth[f"A-pr{pr}"]
    truth[f"R-pr{pr}"] = {"sample": "다시 돌림", "pr": pr, "range": a["range"], "files": a["files"],
                          "defects": [dict(d, id="R" + d["id"][1:]) for d in a["defects"]], "runs": {"qg": f"qg-rerun-pr{pr}"}}

# ── 수정 PR 표본: agent 넷이 낸 덩이에서
blocks = {}
for g in sorted((E4 / "truth-fix").glob("group-*.md")):
    for blk in re.split(r"^## fix ", g.read_text(encoding="utf-8"), flags=re.M)[1:]:
        blocks[re.match(r"#(\d+)", blk).group(1)] = blk


def fix_defects(fixnum, only=None):
    out = []
    for part in re.split(r"^### 결함 ", blocks[fixnum], flags=re.M)[1:]:
        n = int(part.split("\n", 1)[0].strip())
        if only and n not in only:
            continue
        g = lambda k: (re.search(rf"^- {k}: (.*(?:\n(?!- |#).*)*)", part, flags=re.M) or [None, ""])[1].strip()
        out.append({"fix": fixnum, "n": n, "file": g("파일"), "where": g("자리"), "what": g("무엇이 틀렸나"),
                    "confidence": g("확신")})
    assert out, fixnum
    return out


FIX = {  # 원래 PR → [(수정 PR, 드러난 길, 고를 결함 번호)]
    "212": [("344", "쓰다가", None)],
    "254": [("465", "쓰다가", None)],
    "346": [("464", "쓰다가", None), ("425", "쓰다가", None)],
    "194": [("428", "쓰다가", None)],
    "226": [("245", "쓰다가", None), ("260", "나중 리뷰", None)],
    "338": [("349", "다른 도구", None)],
}
for ln in (E4 / "cases-fix.tsv").read_text(encoding="utf-8").splitlines():
    pr, start, end, files, _lines, _commits, _date, _same, _fixes = ln.split("\t")
    if pr not in FIX:
        continue
    defects = []
    for fixnum, how, only in FIX[pr]:
        for d in fix_defects(fixnum, only):
            defects.append({"id": f"B{pr}-{len(defects) + 1}", "file": d["file"], "where": d["where"], "what": d["what"],
                            "also": [], "fixed_by": f"PR #{d['fix']}", "how_found": how, "confidence": d["confidence"]})
    truth[f"B-pr{pr}"] = {"sample": "수정 PR", "pr": pr, "range": f"{start}..{end}", "files": int(files),
                          "defects": defects, "runs": {"base": f"base-fix-pr{pr}", "qg": f"qg-fix-pr{pr}"}}

(MATCH / "truth.json").write_text(json.dumps(truth, ensure_ascii=False, indent=1), encoding="utf-8")


# ── 실행별 지적 목록
def wall_ms(run):
    """걸린 시간은 실행 스크립트가 적은 시작 · 끝 시각으로 잰다 — out.json 의 duration_ms 는 마지막 턴만 센다."""
    import datetime
    txt = (RUNS / run / "meta.txt").read_text(encoding="utf-8")
    a = re.search(r"^start_at: (.*)$", txt, flags=re.M)
    b = re.search(r"^end_at: (.*)$", txt, flags=re.M)
    if not (a and b):
        return None
    f = "%Y-%m-%d %H:%M:%S"
    return int((datetime.datetime.strptime(b.group(1), f) - datetime.datetime.strptime(a.group(1), f)).total_seconds() * 1000)


def base_findings(run):
    p = RUNS / run / "out.json"
    if not p.exists() or p.stat().st_size == 0:
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    res = d.get("result") or ""
    meta = {"cost": d.get("total_cost_usd"), "ms": wall_ms(run) or d.get("duration_ms"), "models": list((d.get("modelUsage") or {}).keys()),
            "is_error": d.get("is_error"), "denials": len(d.get("permission_denials") or [])}
    if "[" not in res or "]" not in res:
        return {"meta": meta, "findings": [], "note": "JSON 배열 없음: " + res[:200]}
    try:
        arr = json.loads(res[res.index("["):res.rindex("]") + 1])
    except ValueError as e:
        return {"meta": meta, "findings": [], "note": f"JSON 해석 실패: {e}"}
    out = []
    for f in arr:
        sev = str(f.get("severity", "?"))
        out.append({"file": f.get("file"), "line": f.get("line"), "severity": sev, "blocking": sev.lower() == "important",
                    "text": (f.get("summary") or "") + " / " + (f.get("failure_scenario") or "")})
    return {"meta": meta, "findings": out}


def qg_findings(run):
    p = RUNS / run / "out.json"
    if not p.exists() or p.stat().st_size == 0:
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    meta = {"cost": d.get("total_cost_usd"), "ms": wall_ms(run) or d.get("duration_ms"), "models": list((d.get("modelUsage") or {}).keys()),
            "is_error": d.get("is_error"), "denials": len(d.get("permission_denials") or [])}
    ys = sorted((RUNS / run / "session").glob("*/findings-pre-merge.yaml"))
    rs = sorted((RUNS / run / "session").glob("*/result.md"))
    verdict = ""
    if rs:
        m = re.search(r"^qg: .*$", rs[0].read_text(encoding="utf-8"), flags=re.M)
        verdict = m.group(0) if m else ""
    meta["verdict"] = verdict
    if not ys:
        return {"meta": meta, "findings": [], "note": "지적 파일 없음 — " + (d.get("result") or "")[:300]}
    arr = (yaml.safe_load(ys[0].read_text(encoding="utf-8")) or {}).get("findings") or []
    out = []
    for f in arr:
        sev = str(f.get("severity", "?"))
        out.append({"file": f.get("file"), "line": f.get("line"), "severity": sev + ("(낮춤)" if f.get("lowered") else ""),
                    "blocking": sev in ("CRITICAL", "IMPORTANT"), "agent": f.get("agent"),
                    "text": str(f.get("summary") or "")})
    return {"meta": meta, "findings": out}


key = {}
status = []
for case, t in truth.items():
    got = {}
    for cfg, run in t["runs"].items():
        r = base_findings(run) if cfg == "base" else qg_findings(run)
        if r is None:
            status.append(f"{case} {cfg}: 아직 없음")
            continue
        (RUNS / run / "findings.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        got[cfg] = r
        status.append(f"{case} {cfg}: 지적 {len(r['findings'])} · 막는 등급 {sum(f['blocking'] for f in r['findings'])} · "
                      f"{(r['meta']['ms'] or 0) // 60000}분 · ${(r['meta']['cost'] or 0):.2f} {r['meta'].get('verdict', '')} {r.get('note', '')}")
    if set(got) != set(t["runs"]):
        continue
    # 구성 이름을 가린다 — 사례 이름의 해시로 순서를 정한다(다시 돌려도 같다).
    cfgs = sorted(got)
    if int(hashlib.sha256(case.encode()).hexdigest(), 16) % 2:
        cfgs.reverse()
    labels = dict(zip(["가", "나"], cfgs))
    key[case] = labels
    L = [f"# 사례 {case}", "", "## 알려진 결함", ""]
    for d in t["defects"]:
        L += [f"### {d['id']}", f"- 파일: {d['file']}", f"- 자리: {d['where']}", f"- 무엇이 틀렸나: {d['what']}"]
        for a in d["also"]:
            L.append(f"- (같은 자리의 다른 서술) {a}")
        L.append("")
    for lab, cfg in labels.items():
        L += [f"## 리뷰 {lab} 의 지적", ""]
        if not got[cfg]["findings"]:
            L += ["(지적 없음)", ""]
        for i, f in enumerate(got[cfg]["findings"], 1):
            L += [f"### {lab}{i}", f"- 자리: {f['file']}:{f['line']}", f"- 내용: {f['text']}", ""]
    (MATCH / f"{case}.input.md").write_text("\n".join(L), encoding="utf-8")

(MATCH / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"사례 {len(truth)} · 결함 보관 {sum(len(t['defects']) for t in truth.values() if t['sample'] == '보관')} · "
      f"다시 돌림 {sum(len(t['defects']) for t in truth.values() if t['sample'] == '다시 돌림')} · "
      f"수정 PR {sum(len(t['defects']) for t in truth.values() if t['sample'] == '수정 PR')}")
print("\n".join(status))
print("판정 입력이 준비된 사례:", len(key))
