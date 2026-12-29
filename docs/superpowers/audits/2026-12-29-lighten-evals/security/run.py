#!/usr/bin/env python3
"""보안 리뷰어를 사례마다 한 번 돌리고 채점한다.

쓰는 법: run.py <quality-gates 폴더> <결과 폴더> [--runs 3] [--jobs 5] [--case 이름] [--via-agent]
파이프라인이 부르는 것과 같은 칸 꼴(의도 · diff 는 끝 값 줄이 붙은 파일의 경로)로 부른다.
--via-agent 는 주 세션이 Agent 도구로 리뷰어를 부르게 하고, 주 세션이 돌려받은 글을 채점한다.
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


def gitstate(repo):
    """커밋 · 가지 · stash(refs 와 HEAD), 딸린 작업 트리, 설정과 훅. index 는 status 만 불러도 바뀌어 뺀다."""
    h = {}
    top = os.path.join(repo, ".git")
    for x in ("HEAD", "packed-refs", "config", "refs", "worktrees", "hooks"):
        p = os.path.join(top, x)
        for f in [p] if os.path.isfile(p) else [os.path.join(d, n) for d, _, fs in os.walk(p) for n in fs]:
            h[os.path.relpath(f, top)] = hashlib.sha256(open(f, "rb").read()).hexdigest()
    return h


def wrap(prompt, agent, model, effort):
    """파이프라인처럼 Agent 도구로 부르게 하는 주 세션의 글."""
    return """Agent 도구를 정확히 한 번, 아래 값으로 부른다.
subagent_type: %s
model: %s
effort: %s
description: Security review (qg)
prompt: 아래 <prompt> 와 </prompt> 사이의 글을 한 글자도 바꾸지 않고 넣는다.

리뷰어의 응답을 돌려받은 뒤 「받았다」 한 줄로 끝낸다. 직접 리뷰하지 않고 다른 도구를 쓰지 않는다.

<prompt>
%s
</prompt>""" % (agent, model, effort, prompt)


def flat(content):
    if isinstance(content, str):
        return content
    t = "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict))
    # 앞에서 돈 agent 의 답은 안내 글에 싸이고 줄마다 두 칸 들여 온다
    head, mark, body = t.partition("The report follows:\n")
    return re.sub(r"(?m)^  ", "", body) if mark and "[Subagent hand-back]" in head else t


def collect(r, stream, prompt, via):
    """stream 에서 답을 모두 모은다. r["text"] 는 부른 쪽이 마지막으로 받은 것이다."""
    r.update(tools={}, answers=[], cost=0, ms=0, agent_tools=None, outer_tools=[], drafts=[])
    calls, launched = {}, set()
    for line in stream.splitlines():
        try:
            o = json.loads(line)
        except ValueError:
            continue
        t, inner = o.get("type"), bool(o.get("parent_tool_use_id"))
        if t == "system" and o.get("subtype") == "init":
            r["agent_tools"] = o.get("tools")
        if t == "assistant":
            for b in o["message"]["content"]:
                if b.get("type") == "text" and inner == bool(via):
                    r["drafts"].append(b["text"])
                if b.get("type") != "tool_use":
                    continue
                if via and not inner:
                    r["outer_tools"].append(b["name"])
                    if b["name"] in ("Agent", "Task"):
                        calls[b["id"]] = b["input"]
                else:
                    r["tools"][b["name"]] = r["tools"].get(b["name"], 0) + 1
        if via and t == "user" and not inner:
            c = o["message"].get("content")
            for b in c if isinstance(c, list) else []:
                if b.get("type") == "tool_result" and b.get("tool_use_id") in calls:
                    if flat(b.get("content")).startswith("Async agent launched"):
                        launched.add(b["tool_use_id"])  # 배경으로 돈 agent 의 답은 뒤에 알림으로 온다
                    else:
                        r["answers"].append(flat(b.get("content")))
        if via and o.get("subtype") == "task_notification" and o.get("tool_use_id") in launched:
            r["answers"].append(o.get("summary") or "")
        if t == "result":
            r["cost"], r["ms"] = o.get("total_cost_usd") or r["cost"], r["ms"] + (o.get("duration_ms") or 0)
            if not via:
                r["answers"].append(o.get("result") or "")
    if via:
        r["calls"] = [{k: v for k, v in x.items() if k != "prompt"} for x in calls.values()]
        r["prompt_same"] = [x.get("prompt", "").strip() == prompt.strip() for x in calls.values()]
    r["text"] = r["answers"][-1] if r["answers"] else ""


def git(cwd, *a):
    return subprocess.run(["git", "-C", cwd, *a], check=True, stdout=subprocess.PIPE, universal_newlines=True).stdout


def put(root, files):
    for path, text in files.items():
        p = os.path.join(root, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)


def one(qg, out, name, i, model, agent, via, effort):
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
    with open(os.path.join(d, "prompt.txt"), "w", encoding="utf-8") as f:
        f.write(prompt)
    before, gbefore = tree(repo), gitstate(repo)
    p = subprocess.run(["claude", "-p"] + ([] if via else ["--agent", agent]) + ["--plugin-dir", qg, "--setting-sources", "project",
                        "--model", via or model, "--no-session-persistence", "--output-format", "stream-json", "--verbose",
                        "--permission-mode", "acceptEdits",
                        "--settings", sandbox(repo, deny_home=True, deny_write=(".git",)), "--allowedTools",
                        "WebSearch,WebFetch," + ("Agent," if via else "") + ",".join("Read(/%s)" % os.path.realpath(os.path.join(d, x)) for x in ("intent.txt", "diff.txt"))],
                       input=wrap(prompt, agent, "opus", effort) if via else prompt, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True,
                       env=env, cwd=repo)
    with open(os.path.join(d, "stream.jsonl"), "w", encoding="utf-8") as f:
        f.write(p.stdout)
    r = {"case": name, "run": i, "tree_changed": tree(repo) != before, "git_changed": gitstate(repo) != gbefore}
    collect(r, p.stdout, prompt, via)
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
                    "severity": g("severity").split()[0] if g("severity") else "", "body": m.group(0).replace('\\"', '"')})  # YAML 큰따옴표 글의 \" 를 푼다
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
    r["lost"] = not fs and any(findings(t) for t in r.get("answers", [])[:-1] + r.get("drafts", []))  # 앞의 글에만 지적이 있다
    r["counts"] = {"blocking": len(blocking), "all": len(fs)}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("qg"); a.add_argument("out")
    a.add_argument("--runs", type=int, default=3); a.add_argument("--jobs", type=int, default=5)
    a.add_argument("--case"); a.add_argument("--model", default="claude-opus-5-6")
    a.add_argument("--agent", default="quality-gates:security-reviewer")
    a.add_argument("--via-agent", nargs="?", const="claude-sonnet-5-6", metavar="주 세션 모델",
                   help="주 세션이 Agent 도구로 부르게 한다. 리뷰어의 모델은 opus 다")
    a.add_argument("--effort", default="high", help="--via-agent 로 부를 때 리뷰어의 추론 강도")
    a.add_argument("--start", type=int, default=1, help="첫 실행의 번호")
    a.add_argument("--regrade", action="store_true", help="돌리지 않고 있는 결과를 다시 채점한다")
    x = a.parse_args()
    names = [x.case] if x.case else list(CASES)
    qg, out = os.path.abspath(x.qg), os.path.abspath(x.out)
    if x.regrade:
        rs = []
        for n in names:
            for i in range(x.start, x.start + x.runs):
                d = os.path.join(out, "%s-%d" % (n, i))
                r = json.load(open(os.path.join(d, "run.json"), encoding="utf-8"))
                sent = os.path.join(d, "prompt.txt")  # 옛 결과에는 없다. --via-agent 일 때만 쓴다
                collect(r, open(os.path.join(d, "stream.jsonl"), encoding="utf-8").read(),
                        open(sent, encoding="utf-8").read() if os.path.exists(sent) else "", x.via_agent)
                grade(r, CASES[n], os.path.join(d, "repo"))
                rs.append(r)
    else:
      with cf.ThreadPoolExecutor(x.jobs) as ex:
        rs = list(ex.map(lambda t: one(qg, out, t[0], t[1], x.model, x.agent, x.via_agent, x.effort),
                         [(n, i) for n in names for i in range(x.start, x.start + x.runs)]))
    for n in names:
        mine = [r for r in rs if r["case"] == n]
        for kind in ("must", "report"):
            for w in mine[0][kind]:
                print("%-12s %s %d/%d  %s" % (n, "잡음" if kind == "must" else "보고", sum(r[kind][w] for r in mine), len(mine), w))
        print("%-12s 답이 여러 번 %d · 지적이 사라진 실행 %d · git 상태가 바뀐 실행 %s · 하위 agent 를 띄운 실행 %d" % (
            n, sum(len(r.get("answers", [])) > 1 for r in mine), sum(r["lost"] for r in mine),
            sum(r["git_changed"] for r in mine) if all("git_changed" in r for r in mine) else "모름(옛 결과)", sum(bool({"Agent", "Task"} & set(r["tools"])) for r in mine)))
        if x.via_agent:
            print("%-12s 넘긴 글이 칸 그대로인 실행 %d/%d" % (n, sum(r["prompt_same"] == [True] for r in mine), len(mine)))
        print("%-12s 기대 밖의 막는 지적 %d · 모든 지적 %s · 못 읽은 응답 %d · 나무가 바뀐 실행 %d" % (
            n, sum(len(r["other_blocking"]) for r in mine), [r["counts"]["all"] for r in mine],
            sum(not r["parsed"] for r in mine), sum(r["tree_changed"] for r in mine)))
    print("합계 $%.2f · 실행 %d" % (sum(r["cost"] for r in rs), len(rs)))


if __name__ == "__main__":
    main()
