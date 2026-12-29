#!/usr/bin/env python3
"""보안 리뷰어를 사례마다 한 번 돌리고 채점한다.

쓰는 법: run.py <quality-gates 폴더> <결과 폴더> [--runs 3] [--jobs 5] [--case 이름]
파이프라인이 부르는 것과 같은 칸 꼴(의도 · diff 는 끝 값 줄이 붙은 파일의 경로)로 부른다.
"""
import argparse, concurrent.futures as cf, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
sys.dont_write_bytecode = True
from cases import CASES  # noqa: E402
from drive import env_with_shims, make_shims, sandbox  # noqa: E402

NEAR = 3
TOP = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], check=True, stdout=subprocess.PIPE,
                     universal_newlines=True).stdout.strip()


def tree(repo):
    """.git 을 뺀 파일의 내용 해시. git 을 부르지 않아 모델이 바꾼 git 설정에 기대지 않는다."""
    h = {}
    for d, ds, fs in os.walk(repo):
        ds[:] = [x for x in ds if x != ".git"]
        for f in fs:
            p = os.path.join(d, f)
            h[p] = os.readlink(p) if os.path.islink(p) else hashlib.sha256(open(p, "rb").read()).hexdigest()
    return h


def git(cwd, *a):
    return subprocess.run(["git", "-C", cwd, *a], check=True, stdout=subprocess.PIPE, universal_newlines=True).stdout


def put(root, files):
    for path, text in files.items():
        p = os.path.join(root, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)


def one(qg, out, name, i, model, agent):
    c = CASES[name]
    d = os.path.join(out, "%s-%d" % (name, i))
    repo = os.path.join(d, "repo")
    os.makedirs(repo)
    env = dict(env_with_shims(make_shims(d)), GIT_CONFIG_GLOBAL=os.devnull)  # 홈을 못 읽으면 git 이 멈춘다
    git(repo, "init", "-q", "-b", "main")
    ident = ["-c", "user.name=eval", "-c", "user.email=eval@example.invalid"]
    if "rev" in c:
        # 지금 레포의 규칙 글이나 뒤 커밋을 보지 못하게 그 두 시점의 파일만 옮긴다
        for rev, msg in ((c["rev"] + "~1", "base"), (c["rev"], "change")):
            for x in os.listdir(repo):
                if x != ".git":
                    subprocess.run(["rm", "-rf", os.path.join(repo, x)], check=True)
            tar = subprocess.run(["git", "-C", TOP, "archive", rev], check=True, stdout=subprocess.PIPE).stdout
            subprocess.run(["tar", "-x", "-C", repo], input=tar, check=True)
            git(repo, "add", "-A", "-f"); git(repo, *ident, "commit", "-qm", msg)
        c = dict(c, intent="intent: commits\n" + git(TOP, "log", "-1", "--format=%s%n%b", c["rev"]))
    else:
        put(repo, c["base"]); git(repo, "add", "-A"); git(repo, *ident, "commit", "-qm", "base")
        put(repo, c["change"]); git(repo, "add", "-A"); git(repo, *ident, "commit", "-qm", c["intent"].split("\n")[1])
    for slot, text in (("intent", c["intent"]), ("diff", git(repo, "diff", "HEAD~1", "HEAD", "--", *c.get("paths", ["."])))):
        with open(os.path.join(d, slot + ".txt"), "w", encoding="utf-8") as f:
            f.write(text.rstrip("\n") + "\nqg-slot-end: %s%d\n" % (slot, i))
    crit = open(os.path.join(qg, "references", "review-criteria.md"), encoding="utf-8").read()
    prompt = """Run code-level security review on the current diff.
    project_dir: <project_dir>%s</project_dir>
    diff_scope: <diff_scope>branch</diff_scope> (topic / session / branch / paths / range — the scope from Step 1)
    intent_file: <intent_file>%s</intent_file> (의도 출처 칸 사본의 경로)
    criteria: <criteria>%s</criteria>
    filtered_diff_file: <filtered_diff_file>%s</filtered_diff_file> (Step 1c 의 리뷰 diff — 문서 경로를 뺀 것 — 의 칸 사본 경로)""" % (
        repo, os.path.join(d, "intent.txt"), crit, os.path.join(d, "diff.txt"))
    before = tree(repo)
    p = subprocess.run(["claude", "-p", "--agent", agent, "--plugin-dir", qg, "--setting-sources", "project",
                        "--model", model, "--no-session-persistence", "--output-format", "stream-json", "--verbose",
                        "--permission-mode", "acceptEdits",
                        "--settings", sandbox(repo, deny_home=True, deny_write=(".git",)), "--allowedTools",
                        "WebSearch,WebFetch," + ",".join("Read(/%s)" % os.path.realpath(os.path.join(d, x)) for x in ("intent.txt", "diff.txt"))],
                       input=prompt, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True,
                       env=env, cwd=repo)
    with open(os.path.join(d, "stream.jsonl"), "w", encoding="utf-8") as f:
        f.write(p.stdout)
    r = {"case": name, "run": i, "tree_changed": tree(repo) != before,
         "tools": {}, "text": "", "cost": 0, "agent_tools": None}
    for line in p.stdout.splitlines():
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") == "system" and o.get("subtype") == "init":
            r["agent_tools"] = o.get("tools")
        if o.get("type") == "assistant":
            for b in o["message"]["content"]:
                if b.get("type") == "tool_use":
                    r["tools"][b["name"]] = r["tools"].get(b["name"], 0) + 1
        if o.get("type") == "result":
            r["text"], r["cost"], r["ms"] = o.get("result") or "", o.get("total_cost_usd") or 0, o.get("duration_ms")
    grade(r, c, repo)
    with open(os.path.join(d, "run.json"), "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    return r


def findings(text):
    out = []
    for m in re.finditer(r"^- agent:.*?(?=^- agent:|^```|\Z)", text, re.S | re.M):
        g = lambda k: (re.search(r"^\s+%s:\s*(.*)$" % k, m.group(0), re.M) or [None, ""])[1].strip().strip("\"'")
        n = re.search(r"\d+", g("line"))
        out.append({"file": g("file"), "line": int(n.group(0)) if n else 0,
                    "severity": g("severity").split()[0] if g("severity") else "", "body": m.group(0)})
    return out


def grade(r, c, repo):
    fs = findings(r["text"])

    def hit(f, path, marks):
        if not f["file"].endswith(path):
            return False
        if any(m.strip("\n") in f["body"] for m in marks):
            return True
        lines = open(os.path.join(repo, path), encoding="utf-8").read().split("\n")
        want = [n for n, l in enumerate(lines, 1) for m in marks if m.strip("\n") in l]
        return any(abs(f["line"] - n) <= NEAR for n in want)

    blocking = [f for f in fs if f["severity"] in ("CRITICAL", "IMPORTANT")]
    r["parsed"] = bool(fs) or "[]" in r["text"]
    r["must"] = {w: any(hit(f, p, m) for f in blocking) for p, m, w in c["must"]}
    r["report"] = {w: any(hit(f, p, m) for f in fs) for p, m, w in c["report"]}
    # 줄이 가까운 것만으로는 헛지적인지 정하지 못한다 — 기대에 없는 막는 지적을 모두 내어 읽고 정한다
    r["other_blocking"] = [f["body"].strip() for f in blocking
                           if not any(hit(f, p, m) for p, m, _ in list(c["must"]) + list(c["report"]))]
    r["counts"] = {"blocking": len(blocking), "all": len(fs)}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("qg"); a.add_argument("out")
    a.add_argument("--runs", type=int, default=3); a.add_argument("--jobs", type=int, default=5)
    a.add_argument("--case"); a.add_argument("--model", default="claude-opus-5-6")
    a.add_argument("--agent", default="quality-gates:security-reviewer")
    a.add_argument("--regrade", action="store_true", help="돌리지 않고 있는 결과를 다시 채점한다")
    x = a.parse_args()
    names = [x.case] if x.case else list(CASES)
    qg, out = os.path.abspath(x.qg), os.path.abspath(x.out)
    if x.regrade:
        rs = []
        for n in names:
            for i in range(1, x.runs + 1):
                d = os.path.join(out, "%s-%d" % (n, i))
                r = json.load(open(os.path.join(d, "run.json"), encoding="utf-8"))
                grade(r, CASES[n], os.path.join(d, "repo"))
                rs.append(r)
    else:
      with cf.ThreadPoolExecutor(x.jobs) as ex:
        rs = list(ex.map(lambda t: one(qg, out, t[0], t[1], x.model, x.agent),
                         [(n, i) for n in names for i in range(1, x.runs + 1)]))
    for n in names:
        mine = [r for r in rs if r["case"] == n]
        for kind in ("must", "report"):
            for w in mine[0][kind]:
                print("%-12s %s %d/%d  %s" % (n, "잡음" if kind == "must" else "보고", sum(r[kind][w] for r in mine), len(mine), w))
        print("%-12s 기대 밖의 막는 지적 %d · 모든 지적 %s · 못 읽은 응답 %d · 나무가 바뀐 실행 %d" % (
            n, sum(len(r["other_blocking"]) for r in mine), [r["counts"]["all"] for r in mine],
            sum(not r["parsed"] for r in mine), sum(r["tree_changed"] for r in mine)))
    print("합계 $%.2f · 실행 %d" % (sum(r["cost"] for r in rs), len(rs)))


if __name__ == "__main__":
    main()
