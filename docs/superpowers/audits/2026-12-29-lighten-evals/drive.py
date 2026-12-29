#!/usr/bin/env python3
"""skill 을 헤드리스로 끝까지 돌리고, 숨은 사실을 가진 가상 사용자가 답한다.

질문 창(AskUserQuestion)은 --permission-prompt-tool stdio 로 온 can_use_tool 요청에 answers 를
채워 답한다. 멈춘 횟수 = 질문 창 수 + 글로 답을 기다린 턴 수.
바깥으로 나가는 도구(hc · gh · codex · SendMessage 등)는 막는다.
"""
import argparse, json, os, re, shutil, subprocess, sys, threading, time, queue

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, *[".."] * 4))
sys.path.insert(0, os.path.join(REPO, "tools", "plugin-evals"))
sys.dont_write_bytecode = True
from run_evals import child_env  # noqa: E402

BLOCKED = ["SendMessage", "ListAgents", "PushNotification", "RemoteTrigger",
           "CronCreate", "ScheduleWakeup", "SendToProject", "SendToProjectContext"]


def sandbox(write_dir, deny_home=False, deny_write=(), outside=()):
    """셸을 OS 샌드박스 안에서만 돌리는 설정. 쓰기는 write_dir 과 하니스의 임시 폴더만, 네트워크는 없음.
    웹을 읽는 agent 는 deny_home 으로 홈 폴더 읽기도 막는다 — 읽은 웹 글이 비밀값을 URL 에 싣게 할 수 있다."""
    top = os.path.realpath(write_dir)
    deny = [os.path.join(top, p) for p in deny_write]
    fs = {"allowWrite": [top], "denyWrite": deny}
    if deny_home:
        fs["denyRead"] = ["~/"]
    # 파일 도구에는 샌드박스가 걸리지 않아 같은 자리를 권한 규칙으로도 막는다
    return json.dumps({"permissions": {"deny": ["Edit(/%s/**)" % p for p in deny]}, "sandbox": {"enabled": True, "failIfUnavailable": True, "autoAllowBashIfSandboxed": True,
                                   "allowUnsandboxedCommands": False, "filesystem": fs,
                                   "excludedCommands": list(outside),
                                   "network": {"allowedDomains": []}}})


# 샌드박스는 .git/config 쓰기를 늘 막아, 이름은 바뀌는데 명령은 오류로 끝난다. 이 명령 하나만 밖에서 돌린다
RENAME = re.compile(r"git branch -m (['\"]?)\w[\w./-]*\1( (['\"]?)\w[\w./-]*\3)?")


def allowed(tool, inp, write_dir, read_dirs):
    """허락을 물어온 도구를 정한다. 목록에 없으면 거절한다. 셸의 범위는 샌드박스가 막는다."""
    under = lambda p, ds: any(os.path.realpath(p).startswith(os.path.realpath(d) + os.sep) for d in ds)
    if tool == "Bash":
        c = inp.get("command") or ""
        plain = c.replace("\\\n", "")  # 셸처럼 없앤다
        plain = re.sub(r"['\"\\]", "", plain)  # 줄 잇기 · 따옴표로 쪼갠 꼴도 같은 명령으로 본다
        if re.search(r"branch\s+(-\S+\s+)*-m", plain) and not RENAME.fullmatch(c.strip()):
            return False
        return not inp.get("dangerouslyDisableSandbox")
    if tool in ("Write", "Edit", "NotebookEdit"):
        p = os.path.realpath(inp.get("file_path") or inp.get("notebook_path") or "/")
        parts = os.path.relpath(p, os.path.realpath(write_dir)).lower().split(os.sep)
        config = ".git" in parts or parts[-1] in (".mcp.json", "settings.json", "settings.local.json")
        return under(p, [write_dir]) and not config
    if tool in ("Read", "Grep", "Glob"):
        return under(inp.get("file_path") or inp.get("path") or write_dir + "/x", [write_dir] + read_dirs)
    return tool in ("AskUserQuestion", "Skill", "EnterWorktree", "ExitWorktree")


def env_with_shims(shim):
    env, _ = child_env(os.environ, None)
    env["PATH"] = shim + os.pathsep + env["PATH"]
    env["GIT_AUTHOR_NAME"] = env["GIT_COMMITTER_NAME"] = "eval"
    env["GIT_AUTHOR_EMAIL"] = env["GIT_COMMITTER_EMAIL"] = "eval@example.invalid"
    return env


def make_shims(out, rename_in=None):
    shim = os.path.join(out, "shim")
    os.makedirs(shim, exist_ok=True)
    for name in ("hc", "herdr", "gh", "codex"):
        p = os.path.join(shim, name)
        with open(p, "w") as f:
            f.write("#!/bin/sh\necho '%s: 이 환경에서는 쓸 수 없다' >&2\nexit 127\n" % name)
        os.chmod(p, 0o755)
    if rename_in:
        # 하니스 샌드박스 밖에서 도는 git branch -m 을 따로 가둔다: 쓰기는 시험 레포만, 네트워크 없음.
        # 레포에 심긴 훅이 돌아도 그 밖에 닿지 못한다
        rule = ('(version 1)(allow default)(deny network*)(deny file-write*)'
                '(allow file-write* (subpath "%s") (literal "/dev/null"))' % os.path.realpath(rename_in))
        p = os.path.join(shim, "git")
        with open(p, "w") as f:
            f.write("#!/bin/sh\nif [ \"$1 $2\" = 'branch -m' ]; then exec /usr/bin/sandbox-exec -p '%s' '%s' \"$@\"; fi\n"
                    "exec '%s' \"$@\"\n" % (rule, shutil.which("git"), shutil.which("git")))
        os.chmod(p, 0o755)
    return shim


class User:
    """가상 사용자. 앞 문답을 모두 다시 보여 주고 JSON 한 덩이를 받는다."""

    def __init__(self, persona, env, cwd, model):
        self.persona, self.env, self.cwd, self.model = persona, env, cwd, model
        self.log, self.cost = [], 0.0

    def ask(self, kind, text):
        rules = {
            "text": '상대의 마지막 글이다. 답을 기다리면 {"kind":"reply","text":"<당신이 칠 글>"}, '
                    '배경 작업을 기다린다는 글이면 {"kind":"wait"}, 일이 끝나 더 답할 것이 없으면 {"kind":"done"}.',
            "window": '상대가 질문 창을 띄웠다. {"answers":{"<question 글자 그대로>":"<고른 label 글자 그대로, 또는 직접 적는 글>"}} '
                      '모든 질문에 답한다. multiSelect 면 label 을 ", " 로 잇는다.',
        }[kind]
        prompt = "## 지금까지\n%s\n\n## 이번 차례\n%s\n\n%s\nJSON 하나만 낸다." % (
            "\n\n".join(self.log) or "(처음)", text, rules)
        for _ in range(3):
            p = subprocess.run(
                ["claude", "-p", "--model", self.model, "--setting-sources", "", "--tools", "",
                 "--no-session-persistence", "--output-format", "json", "--system-prompt", self.persona],
                input=prompt, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                universal_newlines=True, env=self.env, cwd=self.cwd)
            try:
                o = json.loads(p.stdout)
                self.cost += o.get("total_cost_usd") or 0
                m = re.search(r"\{.*\}", o["result"], re.S)
                ans = json.loads(m.group(0))
            except (ValueError, KeyError, AttributeError, TypeError):
                time.sleep(5)
                continue
            self.log.append("상대: %s\n당신: %s" % (text[-6000:], json.dumps(ans, ensure_ascii=False)))
            return ans
        raise RuntimeError("가상 사용자가 답을 내지 못했다: " + (p.stdout + p.stderr)[-500:])


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--plugin-dir", action="append", required=True)
    a.add_argument("--cwd", required=True)
    a.add_argument("--prompt-file", required=True)
    a.add_argument("--persona-file", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--model", default="claude-opus-5-6")
    a.add_argument("--user-model", default="claude-sonnet-5-6")
    a.add_argument("--stop-skill", default="", help="이 정규식에 맞는 Skill 을 부르면 끝낸다")
    a.add_argument("--timeout", type=int, default=2400)
    args = a.parse_args()
    out = os.path.abspath(args.out)
    # 시험 레포와 그 원격이 함께 든 폴더. 결과 · 가짜 명령 · 가상 사용자의 글은 그 밖에 있어 모델이 보거나 바꾸지 못한다
    work = os.path.dirname(os.path.abspath(args.cwd))
    env = env_with_shims(make_shims(out, rename_in=work))
    # 하니스가 스스로 부르는 git 도 시험 레포의 훅을 돌리지 않게 한다
    env.update(GIT_CONFIG_COUNT="2", GIT_CONFIG_KEY_0="core.hooksPath", GIT_CONFIG_VALUE_0=os.devnull,
               GIT_CONFIG_KEY_1="core.fsmonitor", GIT_CONFIG_VALUE_1="false")
    os.makedirs(out, exist_ok=True)
    user = User(open(args.persona_file, encoding="utf-8").read(), env, out, args.user_model)
    prompt = open(args.prompt_file, encoding="utf-8").read().rstrip("\n")

    cmd = ["claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
           "--permission-prompt-tool", "stdio", "--permission-mode", "default",
           "--setting-sources", "project", "--model", args.model, "--settings", sandbox(work, deny_write=("work/.git/hooks",), outside=("git branch -m *",)),
           "--disallowedTools", ",".join(BLOCKED)]
    for d in args.plugin_dir:
        cmd += ["--plugin-dir", os.path.abspath(d)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=open(os.path.join(out, "stderr.txt"), "w"),
                            universal_newlines=True, env=env, cwd=args.cwd)
    raw = open(os.path.join(out, "stream.jsonl"), "w", encoding="utf-8")
    q = queue.Queue()

    def pump():
        for line in proc.stdout:
            raw.write(line); raw.flush(); q.put(line)
        q.put(None)
    threading.Thread(target=pump, daemon=True).start()

    def send(o):
        proc.stdin.write(json.dumps(o, ensure_ascii=False) + "\n"); proc.stdin.flush()

    r = {"windows": [], "text_stops": [], "user_said": [], "tools": {}, "tool_errors": [], "skills": [],
         "agents": [], "end": None, "cost": 0.0}
    t0 = time.time()
    user_time = 0.0
    send({"type": "control_request", "request_id": "init", "request": {"subtype": "initialize"}})
    send({"type": "user", "message": {"role": "user", "content": prompt}})
    waiting = False
    while True:
        left = args.timeout - (time.time() - t0 - user_time)
        try:
            line = q.get(timeout=max(1, min(left, 900 if waiting else left)))
        except queue.Empty:
            r["end"] = "waited-out" if waiting else "timeout"; break
        if line is None:
            r["end"] = r["end"] or "exited"; break
        try:
            o = json.loads(line)
        except ValueError:
            continue
        t = o.get("type")
        if t == "assistant":
            waiting = False
            for b in o["message"]["content"]:
                if b.get("type") != "tool_use":
                    continue
                n = b["name"]
                r["tools"][n] = r["tools"].get(n, 0) + 1
                if n == "Agent":
                    r["agents"].append(b["input"].get("subagent_type"))
                if n == "Skill":
                    s = b["input"].get("skill", "")
                    r["skills"].append({"skill": s, "args": b["input"].get("args", "")})
                    if args.stop_skill and re.search(args.stop_skill, s):
                        r["end"] = "handoff:" + s
            if r["end"]:
                break
        elif t == "user" and isinstance(o["message"].get("content"), list):
            for b in o["message"]["content"]:
                if b.get("type") == "tool_result" and b.get("is_error"):
                    r["tool_errors"].append(str(b.get("content"))[:400])
        elif t == "control_request":
            q_ = o["request"]
            inp = q_.get("input", {})
            if q_.get("tool_name") == "AskUserQuestion":
                u0 = time.time()
                ans = user.ask("window", json.dumps(inp["questions"], ensure_ascii=False, indent=1))
                user_time += time.time() - u0
                got = ans.get("answers", {})
                r["windows"].append({"questions": inp["questions"], "answers": got})
                inp = dict(inp, answers={x["question"]: got.get(x["question"]) or (list(got.values()) or [""])[0]
                                         for x in inp["questions"]})
            ok = allowed(q_.get("tool_name"), inp, work, [os.path.abspath(d) for d in args.plugin_dir])
            if not ok:
                r.setdefault("denied", []).append([q_.get("tool_name"), str(inp)[:300]])
            send({"type": "control_response", "response": {"subtype": "success", "request_id": o["request_id"],
                  "response": {"behavior": "allow", "updatedInput": inp} if ok else
                  {"behavior": "deny", "message": "이 실행에서는 쓸 수 없다"}}})
        elif t == "result":
            r["cost"] = o.get("total_cost_usd") or r["cost"]
            text = o.get("result") or ""
            u0 = time.time()
            ans = user.ask("text", text)
            user_time += time.time() - u0
            if ans.get("kind") == "reply":
                r["text_stops"].append({"asked": text, "reply": ans["text"]})
                r["user_said"].append(ans["text"])
                send({"type": "user", "message": {"role": "user", "content": ans["text"]}})
            elif ans.get("kind") == "wait":
                waiting = True
            else:
                r["final"] = text
                r["end"] = "done"; break
    try:
        proc.stdin.close()
    except OSError:
        pass
    try:
        proc.wait(20)
    except subprocess.TimeoutExpired:
        proc.kill()
    r["seconds"] = round(time.time() - t0 - user_time)
    r["user_cost"] = round(user.cost, 3)
    r["stops"] = len(r["windows"]) + len(r["text_stops"])
    r["prompt"] = prompt
    with open(os.path.join(out, "run.json"), "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print("%s · 멈춤 %d(창 %d · 글 %d) · 도구 오류 %d · %ds · $%.2f · 끝 %s" % (
        out, r["stops"], len(r["windows"]), len(r["text_stops"]), len(r["tool_errors"]),
        r["seconds"], r["cost"], r["end"]))


if __name__ == "__main__":
    main()
