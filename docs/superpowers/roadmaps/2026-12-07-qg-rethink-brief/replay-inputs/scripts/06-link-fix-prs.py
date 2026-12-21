"""E4 — 머지 뒤 수정 PR 을 원래 PR 에 잇기(읽기만).

수정 PR 이 고친 줄을 그 직전 main 에서 blame 해, 그 줄을 들인 커밋이 어느 PR 머지로 main 에 들어왔는지 센다.
출력: scratchpad/e4/fix-links.tsv 와 요약.
"""
import collections
import re
import subprocess

CR = "<REPO>"
OUT = "<E4>/fix-links.tsv"
SKIP = re.compile(r"(^|/)tests/|(^|/)CHANGELOG\.md$|(^|/)README[^/]*$|^docs/|plugin\.json$|marketplace\.json$")


def git(*args):
    return subprocess.run(["git", "-C", CR, *args], capture_output=True, text=True, errors="replace").stdout


fp = git("rev-list", "--first-parent", "origin/main").split()
fp_set = set(fp)
subject = {}
for ln in git("log", "--first-parent", "origin/main", "--pretty=%H\t%ad\t%s", "--date=short").splitlines():
    h, d, s = ln.split("\t", 2)
    subject[h] = (d, s)

fixes = []
for ln in git("log", "origin/main", "--first-parent", "--merges", "--since=2026-10-15", "--pretty=%H\t%ad\t%s", "--date=short").splitlines():
    h, d, s = ln.split("\t", 2)
    if re.search(r"from [^ ]+/fix/", s):
        fixes.append((h, d, s))

origin_cache = {}


def origin_of(sha, before):
    """sha 를 main 에 들인 첫 first-parent 커밋(대개 PR 머지)."""
    if sha in origin_cache:
        return origin_cache[sha]
    if sha in fp_set:
        origin_cache[sha] = sha
        return sha
    res = None
    for c in git("rev-list", "--ancestry-path", "--reverse", f"{sha}..{before}").split():
        if c in fp_set:
            res = c
            break
    origin_cache[sha] = res
    return res


def pr_no(h):
    if h is None:
        return "?"
    m = re.search(r"Merge pull request #(\d+)", subject.get(h, ("", ""))[1])
    return "#" + m.group(1) if m else "직접 " + h[:9]


rows = []
for h, d, s in fixes:
    m = re.search(r"#(\d+) from [^ ]+/(fix/\S+)", s)
    num, br = (m.group(1), m.group(2)) if m else ("?", s)
    p1, p2 = h + "^1", h + "^2"
    files = [f for f in git("diff", "--name-only", p1, p2).splitlines() if f and not SKIP.search(f)]
    tally = collections.Counter()
    blamed = 0
    for f in files:
        if not git("ls-tree", "--name-only", p1, "--", f).strip():
            continue  # 새 파일
        for hl in git("diff", "-U0", p1, p2, "--", f).splitlines():
            mm = re.match(r"@@ -(\d+)(?:,(\d+))? \+", hl)
            if not mm:
                continue
            a = int(mm.group(1))
            b = int(mm.group(2)) if mm.group(2) is not None else 1
            if b == 0:
                if a < 1:
                    continue
                lo, hi = a, a  # 더하기만 한 고침 — 바로 앞 줄을 들인 커밋으로 본다
            else:
                lo, hi = a, a + b - 1
            for bl in git("blame", "-l", "-s", "-L", f"{lo},{hi}", p1, "--", f).splitlines():
                sha = bl.split()[0].lstrip("^")
                o = origin_of(sha, p1)
                tally[o] += 1
                blamed += 1
    top = tally.most_common(3)
    if not top:
        rows.append((num, d, br, len(files), 0, "-", "0", "-", "-", "-"))
        continue
    o1, n1 = top[0]
    share = n1 / blamed
    od = subject.get(o1, ("?", ""))[0] if o1 else "?"
    osize = "-"
    if o1 and pr_no(o1).startswith("#"):
        osize = str(len([x for x in git("diff", "--name-only", o1 + "^1", o1 + "^2").splitlines() if x]))
    second = f"{pr_no(top[1][0])}:{top[1][1]}" if len(top) > 1 else "-"
    rows.append((num, d, br, len(files), blamed, pr_no(o1), f"{share:.2f}", od, osize, second))

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("fix_pr\tdate\tbranch\tproduct_files\tblamed_lines\ttop_origin\tshare\torigin_date\torigin_files\tsecond\n")
    for r in rows:
        fh.write("\t".join(str(x) for x in r) + "\n")

print(f"수정 PR {len(rows)}개")
print("fix  date        blamed  top_origin  share  origin_date  origin_files  second            branch")
for r in rows:
    print(f"#{r[0]:<4} {r[1]}  {r[4]:>5}  {r[5]:<10}  {r[6]}   {r[7]:<11}  {r[8]:>5}        {r[9]:<16}  {r[2][:44]}")
