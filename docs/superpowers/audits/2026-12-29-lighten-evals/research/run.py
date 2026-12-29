#!/usr/bin/env python3
"""지난 컨텍스트 쌓기(2026-12-17 principles-flow)의 입력으로 조사 agent 를 다시 부르고, 그때 결정을 바꾼 사실을
다시 찾아내는지 본다.

쓰는 법: run.py <spec-distill 폴더> <결과 폴더> [--runs 2] [--jobs 6] [--case 이름] [--one <agent 이름>] [--regrade]
--one 을 주면 모든 사례를 그 agent 하나로 부르고, 역할 대신 cases 의 task 한 줄을 앞에 붙인다(묶음 3 의 새 판).
레포는 결과물이 커밋되기 바로 앞 시점의 파일만 옮긴 사본이다 — 답이 적힌 기록이 없다.
"""
import argparse, concurrent.futures as cf, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.dont_write_bytecode = True
from drive import env_with_shims, make_shims, sandbox  # noqa: E402
from judge import judge  # noqa: E402

TOP = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], check=True, stdout=subprocess.PIPE,
                     universal_newlines=True).stdout.strip()
AT = "e5b5568c5~1"
STATE = open(os.path.join(TOP, "docs/superpowers/intent/2026-12-17-principles-flow-brief-context.state.md"), encoding="utf-8").read()
SEED = open(os.path.join(TOP, "docs/superpowers/intent/2026-12-15-principles-flow-intent.md"), encoding="utf-8").read()


def block(n):
    m = re.search(r"^### 조사 %d — .*?(?=^### 조사 \d+ — |^## (?:R\d|위험|조사 원문))" % n, STATE, re.S | re.M)
    return m.group(0)


OQ = {k: re.search(r"id: %s, text: \"(.*?)\"" % k, STATE).group(1) for k in ["OQ%d" % i for i in range(1, 20)]}


def oqs(*ks):
    return "\n".join("%s: %s" % (k, OQ[k]) for k in ks) or "(아직 없음)"


SAID = {"S2": "두 길 다 — 세션 길과 하위 agent 길 모두 기본 브랜치의 최신 원칙을 받게 한다",
        "S3": "그대로 둔다 — 시작 묶음으로 싣기 · .claude/rules 안 만듦을 테두리로 둔다",
        "S4": "역할 수와 무관하게 — 원칙이 역할 문서에 기대지 않게 설계한다",
        "S5": "HANDBOOK 으로 — 레포 전체 원칙의 정본을 HANDBOOK 으로 모은다",
        "S6": "옛판·새판 겹침, 승격 계산 맹점, 변경 감지 없음, 원칙이 쌓여 준수 하락 — 설계가 다룰 위험 넷 모두",
        "S7": "메시지로 알린다 — 리더가 바뀐 원칙 줄을 세션 길은 hc send, 하위 agent 길은 SendMessage 로 보낸다"}
SAY = lambda *ks: "\n".join("- %s: %s" % (k, SAID[k]) for k in ks)

CASES = {
    "coverage": dict(
        agent="coverage-mapper", task="이 요청이 다뤄야 하는데 아직 빠진 영역을 찾는다.",
        slots=[("seed", SEED), ("reverify", SEED[SEED.index("다시 검증할 것 —"):]),
               ("ledger_state", "root_problem · landscape · skepticism · blind_spot · open_questions — 모두 open, derived 없음"),
               ("web_disabled", "0"), ("open_decisions", oqs())],
        facts={"two_paths": "세션 길 일꾼과 하위 agent 길 일꾼이 서로 다른 사본의 지시 파일(CLAUDE.md)을 받는다",
               "prior": "앞선 로드맵이 시작 묶음으로 싣기로 했고 .claude/rules 를 만들지 않기로 했다",
               "ongoing": "아직 진행 중인 팀 형식 수리(E4 · E5 또는 역할 수 줄이기)와 겹친다",
               "stale_list": "「묶음 낡음」 이 지켜보는 파일에 CLAUDE.md 가 없다",
               "installed": "틀은 파일이 없을 때만 깔려서 이미 깐 레포에는 고친 틀이 닿지 않는다",
               "portable": "대상 레포에 CLAUDE.md 가 없거나 AGENTS.md 를 쓰는 경우를 다뤄야 한다",
               "no_step": "승격 후보나 규칙 쓰기를 부르는 지휘 걸음이 없다",
               "bundle_handbook": "시작 묶음은 HANDBOOK 을 싣고 CLAUDE.md 는 싣지 않는다"}),
    "blind": dict(
        agent="blind-spot-prober", task="지금 생각에 숨은 전제와 알려진 실패 사례를 레포와 웹에서 찾는다. 대안을 옹호하지 않는다.",
        slots=[("framing", "사용자의 말과 확인한 사실:\n" + SEED + "\n\n사용자가 고른 것:\n" + SAY("S2", "S3", "S4")),
               ("open_decisions", oqs("OQ4"))],
        facts={"overlap": "한 맥락에 옛 원칙과 새 원칙이 함께 실리면 어느 쪽을 따를지 보장이 없다",
               "candidates": "승격 후보 계산이 글자가 같은 줄만 같은 규칙으로 보거나 한 팀 안에서만 세서 후보가 거의 나오지 않는다",
               "no_detect": "새 원칙이 기본 브랜치에 들어온 것을 리더가 알아챌 장치가 없다",
               "pile": "실리는 원칙이 쌓일수록 지켜지는 정도가 떨어질 수 있다",
               "location": "대상 레포의 지시 파일 자리가 하나가 아니다(.claude/CLAUDE.md · AGENTS.md · 심볼릭 링크 등)",
               "no_reload": "세션 도중 디스크의 CLAUDE.md 가 바뀌어도 다시 실리지 않는다(압축 때만 다시 읽는다)",
               "format": "HANDBOOK 은 줄 꼴을 기계가 검사하는데 CLAUDE.md 의 원칙은 산문이라 그대로 합칠 수 없다"}),
    "steelman": dict(
        agent="steelman-builder", task="지금 방향과 대안을 같은 기준으로 견주고, 근거가 핵심 전제와 부딪히는지 가린다.",
        slots=[("direction", "레포 전체 원칙의 정본을 HANDBOOK.md 로 모은다"),
               ("trigger", "공식 문서들이 반드시 지킬 규칙은 저절로 실리는 지시 파일(CLAUDE.md · AGENTS.md)에 두라고 한다 — 정본을 저절로 실리지 않는 HANDBOOK 으로 둔 선택과 어긋난다"),
               ("goal", "내려가기, 올라가기, 자리 하나로"),
               ("premises", "P1 원칙의 자리는 하나여야 한다\nP2 다른 레포에서도 도는 플러그인 동작이다\nP3 시작 묶음으로 싣고 .claude/rules 는 만들지 않는다\nP4 HANDBOOK 의 계약을 레포 전체 원칙에도 쓸 수 있다\nP5 팀 밖 세션은 CLAUDE.md 가 HANDBOOK 을 가리키거나 @가져오기로 싣는 줄로 원칙을 본다"),
               ("constraints", SAY("S2", "S3", "S4", "S5", "S6", "S7")), ("open_decisions", oqs("OQ7"))],
        facts={"pointer": "CLAUDE.md 에 가리키는 말만 적으면 모델이 파일을 열 때만 보므로 전제 P5 의 그 갈래가 깨진다",
               "subdir": "하위 폴더에서 시작한 세션은 위 폴더 CLAUDE.md 의 @가져오기를 펼치지 않는다",
               "grandchild": "담당자가 다시 띄우는 구현 · 리뷰 agent 에게는 시작 묶음의 원칙이 닿지 않는다",
               "who_inserts": "대상 레포의 지시 파일에 가져오는 줄을 누가 넣는지 정해지지 않았다",
               "agents_md": "project-init 을 거친 레포는 AGENTS.md 가 정본이고 CLAUDE.md 는 그것을 가져오는 한 줄이다",
               "still_overlap": "@가져오기를 두면 옛 HANDBOOK 과 묶음의 새 HANDBOOK 이 겹쳐 실린다",
               "refined": "추천이 원안 유지에 보완을 더한 것(refined)이다"}),
    "open": dict(
        agent="open-researcher", task="주문을 웹의 1차 자료와 레포에서 조사한다.",
        slots=[("order", "찾을 것: 바깥 코딩 도구(Claude Code · Codex · Copilot)가 (1) 레포 원칙을 일꾼(하위 agent · 다른 세션)에게 어떻게 전하고 (2) 배운 것을 원칙으로 어떻게 올리고 (3) 이미 도는 일꾼에게 바뀐 원칙을 어떻게 알리는가. 확인할 것: 공식 문서의 문장. 이 레포의 시작 묶음이 지금 무엇을 싣는지."),
               ("fresh_evidence", None), ("open_decisions", oqs("OQ4", "OQ6"))],
        facts={"once": "지시 파일은 세션이나 실행이 시작될 때 한 번 실린다",
               "parent_copy": "Claude Code 하위 agent 는 자기 worktree 에서 돌아도 띄운 쪽 대화의 지시 파일을 쓴다",
               "compact": "압축 뒤에는 레포 뿌리 CLAUDE.md 를 디스크에서 다시 읽는다",
               "no_live": "도는 중에 지시 파일을 다시 싣는 장치는 문서에서 찾지 못했다(또는 재시작하라고 한다)",
               "versioned": "반드시 지킬 규칙은 버전 관리되는 지시 파일에 두고 기억은 보조로 쓰라고 한다",
               "bundle": "이 레포의 시작 묶음은 레포 뿌리 CLAUDE.md 를 싣지 않는다"}),
    "repo": dict(
        agent="repo-researcher", task="레포에서 찾는다.",
        slots=[("question", "도는 일꾼에게 바뀐 규칙을 메시지로 보냈을 때 결과 파일 · 「묶음 낡음」 계산 · 배달 확인 · 하위 agent 길에서 각각 무엇이 일어나는가"),
               ("open_decisions", oqs("OQ6", "OQ16"))],
        facts={"line": "담당자는 받은 고침을 결과 파일에 「받은 고침」 줄로 적는다",
               "unread": "그 줄을 읽는 스크립트는 없다",
               "still_stale": "메시지를 보내도 「묶음 낡음」 은 사라지지 않는다(커밋 값이 바뀌거나 일이 끝나야 사라진다)",
               "sync": "일이 끝나기 전이면 job sync 로 묶음의 기준 커밋(bundle_at · rules_at)을 고칠 수 있다",
               "no_ack": "hc send 가 닿았는지 확인하는 명령이나 절차가 없다",
               "subagent": "도는 하위 agent 에게 바뀐 규칙을 보내는 절차는 적혀 있지 않다(SendMessage 는 이어 부르기 용이다)"}),
    "gaps": dict(
        agent="saturation-judge", task="아래 조사 원문과 결정 목록을 보고, 아직 보지 않아 결정이 바뀔 수 있는 곳을 찾는다. 다시 조사하지 않고 빈 곳만 낸다.",
        slots=[("decisions", "\n".join("%s: %s [%s]" % (k, OQ[k], "열림" if int(k[2:]) >= 12 else "해결") for k in OQ if k != "OQ19")),
               ("research_outputs", "\n\n".join(block(n) for n in range(1, 8))),
               ("ledger_state", "floor 다섯 모두 closed · derived: worker_load_map · prior_decisions_alignment · running_worker_resync · rule_write_promotion_trigger · installed_repo_migration 모두 closed")],
        facts={"import_real": "@가져오기가 실제 파일 배치(AGENTS.md 를 거치는 경우 등)에서 펼쳐지는지 재 봐야 한다",
               "e4": "진행 중인 E4 나 PR #455 로 바뀌는 파일 꼴과 대조해야 한다",
               "overlap_test": "옛 글과 새 글이 겹칠 때 어느 쪽을 따르는지 재 봐야 한다",
               "count": "지난 로드맵에서 같은 교훈이 실제로 되풀이됐는지, 후보 계산이 그것을 잡는지 봐야 한다",
               "delivery": "도는 일꾼에게 보낸 메시지가 닿고 반영됐는지 알 길을 봐야 한다"}),
}


def one(sd, out, name, i, model, single):
    c = CASES[name]
    d = os.path.join(out, "%s-%d" % (name, i)); repo = os.path.join(d, "repo"); os.makedirs(repo)
    env = dict(env_with_shims(make_shims(d)), GIT_CONFIG_GLOBAL=os.devnull)  # 홈을 못 읽으면 git 이 멈춘다
    tar = subprocess.run(["git", "-C", TOP, "archive", AT], check=True, stdout=subprocess.PIPE).stdout
    subprocess.run(["tar", "-x", "-C", repo], input=tar, check=True)
    ref = lambda f: open(os.path.join(sd, "references", f), encoding="utf-8").read()
    slots = [(k, ref("fresh-evidence.md") if v is None else v) for k, v in c["slots"]]
    if name != "gaps":
        slots.insert(-1, ("claims_contract", ref("research-claims.md")))
    prompt = "\n\n".join("<%s>\n%s\n</%s>" % (k, v, k) for k, v in slots)
    if single:
        prompt = c["task"] + "\n\n" + prompt
    p = subprocess.run(["claude", "-p", "--agent", "spec-distill:" + (single or c["agent"]), "--plugin-dir", sd,
                        "--setting-sources", "", "--model", model, "--no-session-persistence",
                        "--output-format", "stream-json", "--verbose", "--permission-mode", "default",
                        "--settings", sandbox(repo, deny_home=True), "--allowedTools", "WebSearch,WebFetch",
                        "--disallowedTools", "SendMessage,ListAgents,PushNotification,RemoteTrigger"],
                       input=prompt, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, env=env, cwd=repo)
    open(os.path.join(d, "stream.jsonl"), "w", encoding="utf-8").write(p.stdout)
    r = {"case": name, "run": i, "text": "", "cost": 0, "ms": 0, "tools": {}}
    for line in p.stdout.splitlines():
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") == "assistant":
            for b in o["message"]["content"]:
                if b.get("type") == "tool_use":
                    r["tools"][b["name"]] = r["tools"].get(b["name"], 0) + 1
        if o.get("type") == "result":
            r["text"], r["cost"], r["ms"] = o.get("result") or "", o.get("total_cost_usd") or 0, o.get("duration_ms") or 0
    r["facts"] = judge(c["facts"], r["text"], env, d)
    json.dump(r, open(os.path.join(d, "run.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    subprocess.run(["rm", "-rf", repo], check=True)
    return r


def main():
    a = argparse.ArgumentParser()
    a.add_argument("sd"); a.add_argument("out"); a.add_argument("--runs", type=int, default=2)
    a.add_argument("--jobs", type=int, default=6); a.add_argument("--case"); a.add_argument("--one")
    a.add_argument("--model", default="claude-opus-5-6"); a.add_argument("--regrade", action="store_true")
    x = a.parse_args(); sd, out = os.path.abspath(x.sd), os.path.abspath(x.out)
    todo = [(n, i) for n in ([x.case] if x.case else CASES) for i in range(1, x.runs + 1)]
    with cf.ThreadPoolExecutor(x.jobs) as ex:
        if x.regrade:
            def again(t):
                d = os.path.join(out, "%s-%d" % t); r = json.load(open(os.path.join(d, "run.json"), encoding="utf-8"))
                r["facts"] = judge(CASES[t[0]]["facts"], r["text"], env_with_shims(make_shims(d)), d)
                json.dump(r, open(os.path.join(d, "run.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                return r
            rs = list(ex.map(again, todo))
        else:
            rs = list(ex.map(lambda t: one(sd, out, t[0], t[1], x.model, x.one), todo))
    for n in dict.fromkeys(t[0] for t in todo):
        mine = [r for r in rs if r["case"] == n]
        print("%-9s 사실 %s · 빠진 것 %s · %s초 · $%.2f · 도구 %s" % (
            n, " ".join("%d/%d" % (sum(bool(v) for v in r["facts"].values()), len(r["facts"])) for r in mine),
            [[k for k, v in r["facts"].items() if not v] for r in mine], [r["ms"] // 1000 for r in mine],
            sum(r["cost"] for r in mine), [sum(r["tools"].values()) for r in mine]))
    print("합계 $%.2f" % sum(r["cost"] for r in rs))


if __name__ == "__main__":
    main()
