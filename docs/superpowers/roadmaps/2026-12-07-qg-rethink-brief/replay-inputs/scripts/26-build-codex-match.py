"""E4 — codex 리뷰어만 따로 돌린 일곱 범위의 지적을 판정 입력으로 만든다.

지금 구성이 codex 없이 돈 범위(수정 PR 표본 넷 · 다시 돌림 셋)에 codex 리뷰어만 따로 돌린 결과다.
재비판과 합치기를 거치지 않은 codex 의 날 지적이다 — 파이프라인 안에서라면 일부는 낮춰지거나 걸러졌을 수 있다.
"""
import json
import pathlib
import re

import yaml

E4 = pathlib.Path("<E4>")
RUNS = E4 / "runs"
MATCH = E4 / "match"
CASES = {  # codex 사례 → (정답을 빌리는 사례, 실행 이름표)
    "C-pr194": ("B-pr194", "qg-fix-pr194"),
    "C-pr226": ("B-pr226", "qg-fix-pr226"),
    "C-pr338": ("B-pr338", "qg-fix-pr338"),
    "C-pr346": ("B-pr346", "qg-fix-pr346"),
    "C-pr370": ("R-pr370", "qg-rerun-pr370"),
    "C-pr388": ("R-pr388", "qg-rerun-pr388"),
    "C-pr396": ("R-pr396", "qg-rerun-pr396"),
}
truth = json.loads((MATCH / "truth.json").read_text(encoding="utf-8"))


def minutes(meta):
    import datetime
    a = re.search(r"^start_at: (.*)$", meta, flags=re.M)
    b = re.search(r"^end_at: (.*)$", meta, flags=re.M)
    if not (a and b):
        return None
    f = "%Y-%m-%d %H:%M:%S"
    return round((datetime.datetime.strptime(b.group(1), f) - datetime.datetime.strptime(a.group(1), f)).total_seconds() / 60, 1)


ready = []
for case, (src, run) in CASES.items():
    d = RUNS / run / "codex"
    y = d / "codex-findings.yaml"
    if not y.exists() or y.stat().st_size == 0:
        print(f"{case}: 아직 없음")
        continue
    doc = yaml.safe_load(y.read_text(encoding="utf-8")) or {}
    meta = doc.get("meta") or {}
    mins = minutes((d / "meta.txt").read_text(encoding="utf-8"))
    arr = doc.get("findings") or []
    out = []
    for f in arr:
        sev = str(f.get("severity", "?"))
        text = str(f.get("summary") or "")
        for k in ("plain", "detail", "description", "failure_scenario", "evidence"):
            if f.get(k):
                text += " / " + str(f[k])
        out.append({"file": f.get("file"), "line": f.get("line"), "severity": sev,
                    "blocking": sev.upper() in ("CRITICAL", "IMPORTANT"), "agent": "codex-reviewer", "text": text})
    rec = {"meta": {"minutes": mins, "codex_failed": bool(meta.get("codex_failed")), "reason": meta.get("reason"),
                    "exit_code": meta.get("exit_code")}, "findings": out}
    (d / "findings.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{case}: 실패={rec['meta']['codex_failed']} 사유={rec['meta']['reason']} · 지적 {len(out)} · "
          f"막는 등급 {sum(f['blocking'] for f in out)} · {mins}분")
    if rec["meta"]["codex_failed"]:
        continue
    t = truth[src]
    L = [f"# 사례 {case}", "", "## 알려진 결함", ""]
    for df in t["defects"]:
        L += [f"### {df['id']}", f"- 파일: {df['file']}", f"- 자리: {df['where']}", f"- 무엇이 틀렸나: {df['what']}"]
        for a in df.get("also", []):
            L.append(f"- (같은 자리의 다른 서술) {a}")
        L.append("")
    L += ["## 리뷰 가 의 지적", ""]
    if not out:
        L += ["(지적 없음)", ""]
    for i, f in enumerate(out, 1):
        L += [f"### 가{i}", f"- 자리: {f['file']}:{f['line']}", f"- 내용: {f['text']}", ""]
    (MATCH / f"{case}.input.md").write_text("\n".join(L), encoding="utf-8")
    ready.append(f"{case} (끝 커밋 {t['range'].split('..')[1]})")
print("판정 입력이 준비된 사례:", ", ".join(ready) or "없음")
