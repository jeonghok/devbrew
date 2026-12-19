"""E4 — 보관된 실행(PR 전체를 처음 본 13개)에서 정답 후보 뽑기(읽기만).

qg-review-state.md 의 `## 막는 지적` 아래 `### n` 덩이 가운데 `- 처리: 고친 커밋 …` 인 것을 꺼낸다.
출력: scratchpad/e4/truth-archive.tsv (run · n · 고친 커밋 · 파일:줄 · 처리 꼬리 · 원문 앞머리)
"""
import pathlib
import re

A = pathlib.Path("<ARCHIVE>")
E4 = pathlib.Path("<E4>")
LOC = re.compile(r"^(?:CRITICAL|IMPORTANT|SUGGESTION)\s+(\S+?):(\d+)")

runs = []
for ln in (E4 / "archive-fixed.tsv").read_text(encoding="utf-8").splitlines():
    road, name, n, ok, files, rng = ln.split("\t")
    if "-premerge-" in name:
        runs.append((road, name, rng, files))

rows = []
for road, name, rng, files in runs:
    text = (A / road / "files/report" / name / "qg-review-state.md").read_text(encoding="utf-8")
    sec = text.split("## 막는 지적", 1)[1] if "## 막는 지적" in text else ""
    sec = re.split(r"^## ", sec, maxsplit=1, flags=re.M)[0]
    for blk in re.split(r"^### ", sec, flags=re.M)[1:]:
        num = blk.split("\n", 1)[0].strip()
        m = re.search(r"^- 처리: 고친 커밋 (\S+)(.*)$", blk, flags=re.M)
        if not m:
            continue
        orig = blk.split("- 원문:", 1)[1].strip() if "- 원문:" in blk else ""
        first = " ".join(orig.split())
        lm = LOC.match(first)
        loc = f"{lm.group(1)}:{lm.group(2)}" if lm else "?"
        rows.append((name, num, m.group(1), loc, m.group(2).strip(" —"), first[:260]))

with open(E4 / "truth-archive.tsv", "w", encoding="utf-8") as fh:
    for r in rows:
        fh.write("\t".join(r) + "\n")

print(f"실행 {len(runs)}개 · 고친 막는 지적 {len(rows)}줄")
by = {}
for r in rows:
    by.setdefault(r[0], []).append(r)
for name, rs in by.items():
    locs = {}
    for r in rs:
        locs.setdefault(r[3], []).append(r[1])
    dup = sum(1 for r in rs if "같은" in r[4])
    print(f"\n{name} — {len(rs)}줄 · 자리 {len(locs)}곳 · 「같은 결함」 표시 {dup}")
    for loc, ns in locs.items():
        print(f"  {loc}  ({','.join(ns)})")
