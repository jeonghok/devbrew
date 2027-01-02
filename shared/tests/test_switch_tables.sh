#!/usr/bin/env bash
# guards: shared/entry/entry_preflight.py shared/entry/check_invocation_surface.py plugins/**
# 끄기 변수 표(switches.md)와 README 「끄는 길」 의 대조.
#   A 표를 읽는다 · B 여러 표에 실린 이름은 상태가 같다 · B2 이름 → 상태 · 별칭 지도를 글자로 묶는다 · C README 표가 switches.md 와 바이트로 같다 · D 남음 이름에 읽는 곳이 있다
#   E · E2 진입 skill 이 그 줄을 보인다 · F 은퇴 이름이 코드와 글에 없다 · G 지워진 훅의 이름 일곱을 사전 검사가 알리고, 대신할 길이 은퇴한 이름을 권하지 않는다
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd -P)"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
PY="$(command -v python3)"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/switchtables.XXXXXX")" || exit 1
[ -n "$TMP" ] && [ -d "$TMP" ] || exit 1
trap 'rm -rf "$TMP"' EXIT

# 공통 머리 — 사전 검사 모듈을 불러오고 대상 플러그인을 도출한다
PRE='import sys, os, glob, importlib.util, re
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("e", os.path.join(root, "shared", "entry", "entry_preflight.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
scripts = sorted(glob.glob(os.path.join(root, "plugins", "*", "scripts", "entry_preflight.py")))
plugins = [os.path.basename(os.path.dirname(os.path.dirname(s))) for s in scripts]
out = []
WHOLE = ("spec-distill", "quality-gates")   # 통째 끄기 변수가 있었던 플러그인 — 빈 표를 받지 않고, 진입 skill 에 G1 을 요구한다
def entry_skills():   # 진입 skill 의 목록 — 호출 표면 락의 상수에서 읽는다
    sp = importlib.util.spec_from_file_location("surface", os.path.join(root, "shared", "entry", "check_invocation_surface.py"))
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return [os.path.join("plugins", p, "skills", s, "SKILL.md") for p, s in mod.ENTRY_SKILLS]
def ok(t): out.append("OK " + t)
def no(t): out.append("NO " + t)
def rd(p): return m.read_table(m.table_path(os.path.join(root, "plugins", p, "scripts", "entry_preflight.py")), p)
import subprocess
# 지워진 훅의 끄기 이름 일곱(표의 네 행). 조각으로 잇는다 — 이어진 글자는 plugins/spec-distill/tests/test_review_hook_removed.py 가 표 밖에 남은 이름으로 센다.
SDHOOK = "DEVBREW_SKIP_HOOKS=spec-distill:"
R_STOP = (SDHOOK + "Stop", SDHOOK + "review-" + "dispatch")
R_VALIDATOR = (SDHOOK + "validator", SDHOOK + "PostToolUse")
R_REMINDER = (SDHOOK + "reminder", SDHOOK + "UserPromptSubmit")
R_AUTO = ("DEVBREW_SPEC_DISTILL_SKIP_" + "AUTOREVIEW",)
SKIP_BASE = ("switches.md", "README.md", "CHANGELOG.md", "entry_preflight.py")
def skipped(ln):
    s = ln.lstrip()
    if s.startswith("#") or s.startswith("print("): return True
    return (s.split(None, 1) or [""])[0] in ("echo", "printf")
def scan_files(p):   # 절 D 가 읽는 플러그인 파일 — (상대 경로, 센 줄들). 링크는 대상 내용을 읽는다
    ls = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", "plugins/" + p],
                        stdout=subprocess.PIPE, check=True).stdout.decode("utf-8").split("\0")
    files = []
    for f in ls:
        if not f or "/tests/" in f or os.path.basename(f) in SKIP_BASE: continue
        try:
            with open(os.path.join(root, f), "rb") as fh: txt = fh.read().decode("utf-8")
        except (OSError, UnicodeDecodeError): continue
        files.append((f, [ln for ln in txt.split("\n") if not skipped(ln)]))
    return files
'
if [ "${1:-}" = "--emit-scanned" ]; then   # 이 테스트가 실제로 읽는 경로 — 읽는 코드와 같은 도출로 낸다
  "$PY" -I -c "$PRE
seen = set()
for p in plugins:
    for n in ('switches.md', 'README.md'): seen.add('plugins/' + p + '/' + n)
    for f, _ in scan_files(p): seen.add(f)
seen.update(('shared/entry/entry_preflight.py', 'shared/entry/check_invocation_surface.py'))
for f in glob.glob(os.path.join(root, 'plugins', '*', 'skills', '*', 'SKILL.md')): seen.add(os.path.relpath(f, root))
print(chr(10).join(sorted(seen)))" "$ROOT"
  exit 0
fi
run_section() {   # run_section <이름> <파이썬 본문> — 파이썬이 낸 OK/NO 줄을 판정으로 옮긴다
  local f="$TMP/$1.out"
  "$PY" -I -c "$PRE
$2
print(chr(10).join(out))" "$ROOT" > "$f" 2>"$TMP/$1.err" || { no "$1: 파이썬이 죽었다: $(head -c 300 "$TMP/$1.err")"; return; }
  local line
  while IFS= read -r line; do
    case "$line" in
      "OK "*) ok "$1: ${line#OK }" ;;
      "NO "*) no "$1: ${line#NO }" ;;
    esac
  done < "$f"
}

note "A. tables_readable"
run_section A '
gone = [p for p in WHOLE if p not in plugins]
if not gone: ok("entry_preflight.py 가 있는 플러그인을 찾았다: " + " ".join(plugins))
else: no("entry_preflight.py 가 없다: %s (찾은 것: %s)" % (" ".join(gone), " ".join(plugins)))
for p in plugins:
    try:
        rows = rd(p)
        if rows or p not in WHOLE: ok(p + " 표를 읽었다(" + str(len(rows)) + " 행)")
        else: no(p + " 표에 행이 없다")
    except m.TableError as e:
        no(p + " 표를 못 읽는다: " + e.reason)
'

note "B. states_agree"
run_section B '
state = {}
bad = False
for p in plugins:
    try: rows = rd(p)
    except m.TableError: continue
    for r in rows:
        n = r["names"][0]
        if n in state and state[n] != r["state"]:
            no("한 이름이 여러 표에 다른 상태로 실렸다: " + n); bad = True
        state[n] = r["state"]
if not bad: ok("여러 표에 실린 이름은 표마다 상태가 같다")
'

note "B2. names_pinned"
# 플러그인 · 행 첫 이름 → 상태 · 별칭. 설계 1 「끄는 길」 의 표에서 옮긴 기대값이다. 지워진 훅의 이름 네 행(R_…)은
# 2026-12-24-front-stage-cleanup-design.md 에서 왔다. 은퇴 20 행은 상태가 「은퇴」 다.
# DEVBREW_QUALITY_GATES_DISABLE_WEB 은 다르다. 2026-12-24-codex-dispatch-check-design.md 가 되살려 quality-gates 표에 「남음」 으로
# 더하고, spec-distill 표의 은퇴 행을 지웠다.
run_section B2 '
EXPECT = {
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_CODEX"): ("남음", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_WEB"): ("남음", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST"): ("남음", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_PUBLISH"): ("남음", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_SECURITY_REVIEWER"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_CRITIQUE"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_E2E"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE"): ("은퇴", ()),
    ("quality-gates", "DEVBREW_SKIP_HOOKS=quality-gates:qg-gc"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE_CODEX"): ("남음", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE_WEB"): ("남음", ()),
    ("spec-distill", "DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST"): ("남음", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE_RECRITIC"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE_BRIEF_REVIEW"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DISABLE_WORKTREE"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SPEC_DISTILL_DESIGN_MODE_DISABLE"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:review-entry"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:statusline"): ("은퇴", ()),
    ("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:SessionEnd"): ("은퇴", ("DEVBREW_SKIP_HOOKS=spec-distill:session-end-cleanup",)),
    ("spec-distill", "DEVBREW_SKIP_HOOKS=spec-distill:spec-distill-gc"): ("은퇴", ()),
    ("spec-distill", R_STOP[0]): ("은퇴", R_STOP[1:]),
    ("spec-distill", R_VALIDATOR[0]): ("은퇴", R_VALIDATOR[1:]),
    ("spec-distill", R_REMINDER[0]): ("은퇴", R_REMINDER[1:]),
    ("spec-distill", R_AUTO[0]): ("은퇴", R_AUTO[1:]),
}
got = {}
for p in plugins:
    try: rows = rd(p)
    except m.TableError: continue
    for r in rows:
        got[(p, r["names"][0])] = (r["state"], tuple(r["names"][1:]))
bad = False
for k in sorted(set(EXPECT) | set(got)):
    if k not in got: no("표에 없다: %s %s" % k); bad = True
    elif k not in EXPECT: no("기대값에 없는 행이다: %s %s" % k); bad = True
    elif got[k] != EXPECT[k]: no("%s %s: 기대 %r, 실제 %r" % (k + (EXPECT[k], got[k]))); bad = True
if not bad: ok("표 %d 행의 이름 · 상태 · 별칭이 기대값과 같다" % len(got))
# 통째 끄기 두 행의 「끄는 것」 은 정확히 「<플러그인> 전체」 다 — 진입 skill 이 줄 머리로 알아보는 글자의 원천이다
for p in WHOLE:
    n = "DEVBREW_" + p.upper().replace("-", "_") + "_DISABLE"
    try: rows = rd(p)
    except m.TableError: no(p + " 표를 못 읽어 통째 끄기 행을 보지 못한다"); continue
    hit = [r for r in rows if r["names"][0] == n]
    if len(hit) != 1: no("%s 통째 끄기 행이 %d 개다" % (p, len(hit))); continue
    if hit[0]["state"] == "은퇴" and hit[0]["what"] == p + " 전체": ok(p + " 통째 끄기 행: 은퇴 · 끄는 것 「" + p + " 전체」")
    else: no("%s 통째 끄기 행: 상태 %r · 끄는 것 %r" % (p, hit[0]["state"], hit[0]["what"]))
'

note "C. readme_matches_table"
run_section C '
PHRASES = ["claude plugin disable", "enabledPlugins", "/reload-plugins", "새 세션", "--settings", "settings.local.json", "`env` 칸", "[devbrew-switch]"]
for p in plugins:
    try: rows = rd(p)
    except m.TableError: no(p + " 표를 못 읽어 대조하지 못한다"); continue
    with open(os.path.join(root, "plugins", p, "switches.md"), "rb") as fh:
        tl = fh.read().decode("utf-8").split("\n")
    i = tl.index(m.HEADER)
    j = i
    while j + 1 < len(tl) and tl[j + 1].startswith("|"): j += 1
    want = "\n".join(tl[i:j + 1])
    with open(os.path.join(root, "plugins", p, "README.md"), "rb") as fh:
        rl = fh.read().decode("utf-8").split("\n")
    heads = [k for k, ln in enumerate(rl) if ln == "## 끄는 길"]
    if len(heads) != 1: no(p + " README 의 `## 끄는 길` 절이 %d 개다" % len(heads)); continue
    s = heads[0] + 1
    e = s
    while e < len(rl) and not rl[e].startswith("## "): e += 1
    sec = rl[s:e]
    b = [k for k, ln in enumerate(sec) if ln == "<!-- switches:begin -->"]
    en = [k for k, ln in enumerate(sec) if ln == "<!-- switches:end -->"]
    if len(b) != 1 or len(en) != 1 or b[0] >= en[0]:
        no(p + " 절 안의 begin/end 표지가 하나씩이 아니다"); continue
    mid = sec[b[0] + 1:en[0]]
    while mid and mid[0] == "": mid = mid[1:]
    while mid and mid[-1] == "": mid = mid[:-1]
    got = "\n".join(mid)
    if got == want: ok(p + " README 표가 switches.md 와 바이트로 같다")
    else: no(p + " README 표가 switches.md 와 다르다")
    if not rows: continue   # 끄기 변수가 없으면 변수를 주는 법을 적지 않는다
    # 구절은 표 밖의 글에서만 센다 — 표의 칸이 구절을 채워 주면 산문을 지워도 통과한다
    text = "\n".join(sec[:b[0]] + sec[en[0] + 1:])
    for ph in PHRASES:
        if ph in text: ok(p + " 절에 " + ph + " 가 있다")
        else: no(p + " 절에 " + ph + " 가 없다")
'

note "D. kept_names_have_readers"
run_section D '
for p in plugins:
    try: rows = rd(p)
    except m.TableError: no(p + " 표를 못 읽는다"); continue
    files = scan_files(p)
    confs = {}
    for f, lines in files:
        if f.endswith(".conf"):
            for ln in lines:
                mm = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)=(\S+)\s*$", ln.strip())
                if mm: confs.setdefault(mm.group(2).strip("\"\x27"), []).append(mm.group(1))
    for r in rows:
        if r["state"] != "남음": continue
        for n in r["names"]:
            q = re.escape(n)
            pats = [r"\$\{?" + q + r"(?![A-Za-z0-9_])", r"environ\.get\(\s*[\"\x27]" + q + r"[\"\x27]",
                    r"environ\[\s*[\"\x27]" + q + r"[\"\x27]\s*\]", r"getenv\(\s*[\"\x27]" + q + r"[\"\x27]"]
            for key in confs.get(n, []):   # 이름을 conf 의 키로 읽는 두 꼴 — 셸의 `${!키` 와 파이썬의 `environ.get(함수("키")`
                pats.append(r"\$\{!" + re.escape(key) + r"(?![A-Za-z0-9_])")
                pats.append(r"environ\.get\(\s*[A-Za-z_]\w*\(\s*[\"\x27]" + re.escape(key) + r"[\"\x27]\s*\)")
            hit = None
            for f, lines in files:
                if any(re.search(pt, ln) for ln in lines for pt in pats): hit = f; break
            if hit: ok("%s %s 를 읽는 곳이 있다(%s)" % (p, n, hit))
            else: no("%s %s 를 읽는 곳이 없다" % (p, n))
'

note "E. entry_skills_show_switch_lines"
run_section E '
PRE_LINE = "!`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" "
SENT = " 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다."
ANCHOR = "이 절이 다른 모든 절보다 먼저 돈다."
entries = []
for f in sorted(glob.glob(os.path.join(root, "plugins", "*", "skills", "*", "SKILL.md"))):
    with open(f, "rb") as fh: txt = fh.read().decode("utf-8")
    if any(ln.startswith(PRE_LINE) for ln in txt.split("\n")): entries.append((f, txt))
want = sorted(entry_skills())
if want and [os.path.relpath(f, root) for f, _ in entries] == want: ok("사전 검사 줄이 있는 skill 이 진입 목록과 같다(%d 개)" % len(want))
else: no("사전 검사 줄이 있는 skill 이 진입 목록과 다르다: %s" % sorted(set(want) ^ set(os.path.relpath(f, root) for f, _ in entries)))
for f, txt in entries:
    name = os.path.relpath(f, root)
    lines = txt.split("\n")
    heads = [k for k, ln in enumerate(lines) if ln == "## 진입 단계"]
    if len(heads) != 1: no(name + " 의 `## 진입 단계` 절이 %d 개다" % len(heads)); continue
    e = heads[0] + 1
    while e < len(lines) and not lines[e].startswith("## "): e += 1
    sec = lines[heads[0] + 1:e]
    hits = [ln for ln in sec if SENT.lstrip() in ln]
    if len(hits) != 1: no(name + " 진입 단계 절에 문장이 %d 번 있다(기대 1)" % len(hits)); continue
    if hits[0].startswith(ANCHOR) and (hits[0].endswith(SENT) or (SENT + " 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — ") in hits[0]): ok(name + " 문장이 앵커 줄에 있다(뒤 문장은 절 E2 가 문다)")
    else: no(name + " 문장이 든 줄이 앵커로 시작하지 않거나 문장 뒤가 다른 글이다")
'

note "E2. entry_skills_retired_question"
run_section E2 '
PRE_LINE = "!`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" "
SENT = " 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다."
def g1(p):
    return ("감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — " + p + " 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 "
            "그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다.")
Q1 = "끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?"
Q2 = "켜 둔 끄기 변수가 있는지 확인하지 못했다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?"
OPT1 = "`계속한다`"
OPT2 = "`멈춘다`"
G8 = "(추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)"
entries = []
for f in sorted(glob.glob(os.path.join(root, "plugins", "*", "skills", "*", "SKILL.md"))):
    with open(f, "rb") as fh: txt = fh.read().decode("utf-8")
    if any(ln.startswith(PRE_LINE) for ln in txt.split("\n")): entries.append((f, txt))
want = sorted(entry_skills())
if want and [os.path.relpath(f, root) for f, _ in entries] == want: ok("사전 검사 줄이 있는 skill 이 진입 목록과 같다(%d 개)" % len(want))
else: no("사전 검사 줄이 있는 skill 이 진입 목록과 다르다: %s" % sorted(set(want) ^ set(os.path.relpath(f, root) for f, _ in entries)))
checked = 0
for f, txt in entries:
    name = os.path.relpath(f, root)
    plug = name.split(os.sep)[1]
    if "[devbrew-entry] disabled" in txt: no(name + " 에 `[devbrew-entry] disabled` 가 남았다")
    else: ok(name + " 에 disabled 행이 없다")
    if "이 표가 보는 kill switch" in txt: no(name + " 에 「이 표가 보는 kill switch」 가 남았다")
    else: ok(name + " 에 「이 표가 보는 kill switch」 가 없다")
    if any(ln.startswith("| `[devbrew-entry] ok") for ln in txt.split("\n")): ok(name + " 에 ok 행이 있다(양성 짝)")
    else: no(name + " 에 ok 행이 없다 — 위 부재 확인이 공허하다")
    lines = txt.split("\n")
    heads = [k for k, ln in enumerate(lines) if ln == "## 진입 단계"]
    if len(heads) != 1: no(name + " 의 `## 진입 단계` 절이 %d 개다" % len(heads)); continue
    e = heads[0] + 1
    while e < len(lines) and not lines[e].startswith("## "): e += 1
    sec = lines[heads[0] + 1:e]
    if plug not in WHOLE:
        if "[devbrew-switch] 더 듣지 않는다" in txt: no(name + " 에 있었던 적 없는 통째 끄기 변수의 문장이 있다")
        else: ok(name + " 에 통째 끄기 변수의 문장이 없다")
        continue
    checked += 1
    base = [ln for ln in sec if SENT.lstrip() in ln]
    if len(base) != 1: no(name + " 진입 단계 절에 첫 판 문장이 %d 번 있다(기대 1)" % len(base)); continue
    ln = base[0]
    after = ln.split(SENT, 1)[1] if SENT in ln else ""
    if sum(1 for x in sec if g1(plug) in x) == 1 and ln.count(g1(plug)) == 1 and after.startswith(" " + g1(plug)): ok(name + " G1 이 첫 판 문장 뒤 같은 줄에 한 번 있다")
    else: no(name + " G1 이 첫 판 문장 뒤 같은 줄에 정확히 한 번 있지 않다")
    g2 = after.split(g1(plug), 1)[1] if g1(plug) in after else ""
    g2_want = (" 「더 듣지 않는다」 줄이면 질문 `" + Q1 + "` · 「끄기 변수 표를 읽지 못했다」 줄이면 질문 `" + Q2
               + "` · 두 질문 모두 선택지 " + OPT1 + " · " + OPT2 + ". " + G8)
    if g2 == g2_want: ok(name + " G1 뒤 같은 줄에 줄마다 제 질문 · 선택지 두 개(계속한다 → 멈춘다) · 추천 없음 구절만 이어진다")
    else: no(name + " G1 뒤 같은 줄이 줄마다 제 질문 · 선택지 두 개(계속한다 → 멈춘다) · 추천 없음 구절 그대로가 아니다")
    if ln.count(G8) == 1 and ln.endswith(G8) and "(권장)" not in ln: ok(name + " 같은 줄 끝에 추천 없음 구절이 한 번 있다")
    else: no(name + " 같은 줄 끝에 추천 없음 구절이 정확히 한 번 있지 않다")
    try: rows = rd(plug)
    except m.TableError: no(plug + " 표를 못 읽어 G1 의 이름을 견주지 못한다"); continue
    n = "DEVBREW_" + plug.upper().replace("-", "_") + "_DISABLE"
    hit = [r for r in rows if r["names"][0] == n]
    if len(hit) == 1 and hit[0]["what"] == plug + " 전체": ok(plug + " G1 의 이름이 표의 통째 끄기 행 「끄는 것」 과 같다")
    else: no(plug + " G1 의 이름과 표의 통째 끄기 행 「끄는 것」 이 다르다")
need = len([f for f in want if f.split(os.sep)[1] in WHOLE])
if checked == need and need: ok("G1 을 달아야 하는 진입 skill 을 모두 봤다(%d 개)" % need)
else: no("G1 을 본 진입 skill 이 %d 개다(기대 %d)" % (checked, need))
'

note "F. retired_names_absent"
# 은퇴 이름은 표의 은퇴 행에서 도출한다(절 B2 가 표를 기대값에 묶는다). 코퍼스는 git ls-files 의 보통 파일(mode 120000 링크는 뺀다) 본문 전체.
run_section F '
ret, kept_names, tokens = set(), set(), {}
for p in plugins:
    try: rows = rd(p)
    except m.TableError: no(p + " 표를 못 읽어 은퇴 이름을 도출하지 못한다"); continue
    for r in rows:
        for n in r["names"]:
            if r["state"] == "남음": kept_names.add(n)
            elif r["state"] == "은퇴": ret.add(n)
ret -= kept_names
SKIPNAME = "DEVBREW_SKIP_HOOKS"
for n in sorted(ret):
    if n.startswith(SKIPNAME + "="): tokens[n] = n[len(SKIPNAME) + 1:]
def bound(x): return re.compile(r"(?<![A-Z0-9_])" + re.escape(x) + r"(?![A-Za-z0-9_])")   # 앞은 대문자 · 숫자 · _ 만 막는다 — 줄바꿈 · 탭 · %s 에 붙은 꼴도 잡는다
def tokbound(x): return re.compile(r"(?<![A-Za-z0-9_:-])" + re.escape(x) + r"(?![A-Za-z0-9_-])")   # 변수 이름 없이 토큰 글자만 있는 꼴(쉼표 목록 · dict 꼴)
def retired_pats():
    pats = []
    for n in sorted(ret):
        pats.append((n, bound(n)))
        if n in tokens: pats.append((n, tokbound(tokens[n])))
    return pats
def hits_in(text, pats):
    return sorted(set(n for n, rx in pats if rx.search(text)))
raw = subprocess.run(["git", "-C", root, "ls-files", "-s", "-z"], stdout=subprocess.PIPE, check=True).stdout.decode("utf-8").split("\0")
corpus = []
skipped_decode = 0
SIX = ("skills", "references", "templates", "scripts", "hooks", "agents")
have_six, have_other, branches = set(), set(), set()
for ent in raw:
    if not ent or "\t" not in ent: continue
    meta, f = ent.split("\t", 1)
    if meta.split()[0] not in ("100644", "100755"): continue   # 링크는 보통 파일이 아니다
    base = os.path.basename(f)
    plug = re.match(r"^plugins/[^/]+/(skills|references|templates|scripts|hooks|agents)/", f)
    sh = f.startswith("shared/") and "/tests/" not in f and base not in ("switches.md", "CHANGELOG.md") and not base.startswith("README")
    tl = f.startswith("tools/") and "/tests/" not in f and "/test_" not in f
    gw = f.startswith("docs/git-workflow/")
    mm6 = re.match(r"^plugins/[^/]+/([^/]+)/", f)
    if mm6 and mm6.group(1) in SIX: have_six.add(mm6.group(1))   # 기대 집합은 거르기와 따로 센다
    if f.startswith("shared/") and "/tests/" not in f and base not in ("switches.md", "CHANGELOG.md") and not base.startswith("README"): have_other.add("shared")
    if f.startswith("tools/") and "/tests/" not in f and "/test_" not in f: have_other.add("tools")
    if f.startswith("docs/git-workflow/"): have_other.add("docs/git-workflow")
    rd_ = re.match(r"^plugins/[^/]+/README\.md$", f)
    if rd_: have_other.add("README 산문")
    if not (plug or sh or tl or gw or rd_): continue
    try:
        with open(os.path.join(root, f), "rb") as fh: txt = fh.read().decode("utf-8")
    except (OSError, UnicodeDecodeError): skipped_decode += 1; continue
    if rd_:
        txt, nsub = re.subn(r"<!-- switches:begin -->.*?<!-- switches:end -->", "", txt, flags=re.S)   # 끄기 변수 표 표지 안은 표가 맡는다(절 C) — 밖 본문만 코퍼스다
        want_n = 1 if os.path.exists(os.path.join(root, os.path.dirname(f), "switches.md")) else 0   # 끄기 변수 표가 없는 플러그인은 표지도 없다 — README 전체가 코퍼스다
        if nsub != want_n: no(f + " 표지 쌍이 %d 개다 — %d 쌍이어야 표 밖 본문을 가른다" % (nsub, want_n)); continue
    branches.add("plugins/" + plug.group(1) if plug else ("shared" if sh else ("tools" if tl else ("README 산문" if rd_ else "docs/git-workflow"))))
    corpus.append((f, txt))
if len(corpus) > 50 and len(ret) >= 24: ok("코퍼스 %d 파일(디코드 못 해 뺀 파일 %d 개) · 은퇴 이름 %d 개(별칭 포함)를 도출했다" % (len(corpus), skipped_decode, len(ret)))
else: no("코퍼스 %d 파일 · 은퇴 이름 %d 개 — 도출이 비었거나 너무 작다" % (len(corpus), len(ret)))
want_br = set("plugins/" + x for x in have_six) | have_other
if branches == want_br and len(have_six) >= 4: ok("코퍼스가 담은 갈래가 기대 집합과 같다: " + " ".join(sorted(branches)))
else: no("코퍼스 갈래가 기대와 다르다: 실제 %s · 기대 %s" % (sorted(branches), sorted(want_br)))
pats = retired_pats()
bad = [(f, hits_in(t, pats)) for f, t in corpus if hits_in(t, pats)]
if not bad: ok("어느 은퇴 이름도 코퍼스에 없다")
else:
    for f, h in bad: no("은퇴 이름이 남았다: %s %s" % (f, " ".join(h)))
bare = bound(SKIPNAME)
got = sorted(f for f, t in corpus if bare.search(t) and not re.match(r"^plugins/[^/]+/README\.md$", f))   # 맨이름 집합은 코드 코퍼스의 것이다 — README 산문은 은퇴 이름 검사에만 든다
# 둘째(tools/plugin-evals/run_evals.py)는 읽는 자리가 아니다 — 평가 명령에 넘길 환경변수 이름 목록에 그 이름을 실을 뿐이고 값으로 무엇을 끄지 않는다.
want = ["shared/entry/entry_preflight.py", "tools/plugin-evals/run_evals.py"]
if got == want: ok("맨이름 " + SKIPNAME + " 가 나오는 파일이 정확히 둘이다")
else: no("맨이름 " + SKIPNAME + " 가 나오는 파일 집합이 다르다: " + repr(got))
# 파일마다 그 이름이 나오는 줄의 수와 꼴 — 값을 읽는 자리는 entry_preflight 의 상수(그 파일의 environ.get 이 읽는다)뿐이고,
# run_evals 는 넘길 이름 목록에 이름만 싣는다. 집합만 보면 그 파일이 값을 읽어 무엇을 끄게 바뀌어도 통과한다. (이 블록은 셸 작은따옴표 안이라 작은따옴표를 쓰지 않는다.)
FORMS = (("상수", re.compile(r"^SKIP_HOOKS = \"DEVBREW_SKIP_HOOKS\"$")),
         ("이름 목록", re.compile(r"^\"DEVBREW_SKIP_HOOKS\",$")))
def form_of(line):
    for name, rx in FORMS:
        if rx.search(line): return name
    return "그 밖: " + line
want_forms = {"shared/entry/entry_preflight.py": ["상수"],
              "tools/plugin-evals/run_evals.py": ["이름 목록"]}
texts = dict(corpus)
for f_ in want:
    forms = sorted(form_of(ln.strip()) for ln in texts.get(f_, "").splitlines() if bare.search(ln))
    if forms == want_forms[f_]: ok("맨이름 자리의 꼴: %s — %s" % (f_, " · ".join(forms)))
    else: no("맨이름 자리의 꼴이 다르다: %s — %r" % (f_, forms))
alltext = "\n".join(t for f_, t in corpus if not re.match(r"^plugins/[^/]+/README\.md$", f_))   # 남는 이름의 양성 짝은 코드 코퍼스에서 — README 산문은 은퇴 이름 검사에만 든다
for n in sorted(kept_names):
    if bound(n).search(alltext): ok("남는 이름 " + n + " 가 코퍼스에 있다(양성 짝)")
    else: no("남는 이름 " + n + " 가 코퍼스에 없다")
if len(kept_names) == 6: ok("남는 이름이 여섯이다")
else: no("남는 이름이 %d 개다(기대 6)" % len(kept_names))
# 계측기 양성 대조 — 은퇴 이름 하나를 넣은 사본 코퍼스를 같은 검사가 잡는다(정확 경계도: 이름 뒤에 글자를 붙이면 안 잡힌다)
probe = sorted(ret)[0]
if hits_in("x " + probe + " y", pats) == [probe]: ok("계측기 양성 대조: 은퇴 이름을 넣으면 검사가 잡는다")
else: no("계측기 양성 대조 실패: 은퇴 이름을 넣어도 검사가 못 잡는다")
if not hits_in("x " + "DEVBREW_QUALITY_GATES_DISABLE_CODEX y", pats): ok("계측기 경계 대조: 남는 이름은 은퇴 이름으로 잡히지 않는다")
else: no("계측기 경계 대조 실패: 남는 이름이 은퇴 이름에 걸린다")
tk = sorted(tokens)
tokonly = [(n, rx) for n, rx in pats if n in tokens and rx.pattern.startswith("(?<![A-Za-z0-9_:-])")]
if tk and len(tokonly) == len(tk) and all(any(rx.search("x:y," + tokens[n] + " ") for m_, rx in tokonly if m_ == n) and not any(rx.search("DEVBREW_SKIP_HOOKS=x:y") for _, rx in tokonly) for n in tk): ok("계측기 양성 대조: 변수 이름 없이 쉼표 목록 둘째 자리의 토큰 글자만 있어도 토큰 패턴이 잡는다")
else: no("계측기 양성 대조 실패: 토큰 패턴이 토큰 글자만 있는 꼴을 못 잡는다")
if tk and all(n not in hits_in("x:y," + tokens[n] + "z", pats) for n in tk): ok("계측기 경계 대조: 토큰 글자에 글자가 붙으면 안 잡힌다")
else: no("계측기 경계 대조 실패: 토큰 뒤에 글자가 붙어도 잡힌다")
if probe in hits_in("a" + chr(92) + "n" + probe + "=1", pats) and probe in hits_in("-u" + probe, pats): ok("계측기 양성 대조: 이름이 다른 글자(줄바꿈 표기 n · u)에 붙은 꼴도 잡는다")
else: no("계측기 양성 대조 실패: 소문자에 붙은 이름을 못 잡는다")
if not hits_in("X" + probe, pats): ok("계측기 경계 대조: 대문자에 붙은 이름은 안 잡힌다")
else: no("계측기 경계 대조 실패: 대문자에 붙은 이름이 잡힌다")
'

note "G. removed_hook_names_notified"
# 표의 글자가 아니라 진입 skill 이 부르는 그대로 돌린 사전 검사의 출력을 본다. 환경은 PATH · HOME 만 남기고 새로 짠다.
run_section G '
SCRIPT = os.path.join(root, "plugins", "spec-distill", "scripts", "entry_preflight.py")
VAR = "DEVBREW_SKIP_HOOKS"
HEAD = "[devbrew-switch] 더 듣지 않는다 — "
def preflight(env):   # (감시줄이 ok 인가, 나머지 줄들)
    e = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", "/tmp"), "PYTHONDONTWRITEBYTECODE": "1"}
    e.update(env)
    cp = subprocess.run([sys.executable, SCRIPT, "spec-distill", "spec-review"], cwd=root, env=e, stdout=subprocess.PIPE)
    lines = cp.stdout.decode("utf-8").splitlines()
    return cp.returncode == 0 and bool(lines) and lines[0].startswith("[devbrew-entry] ok "), lines[1:]
def env_of(names):
    toks = [n[len(VAR) + 1:] for n in names if n.startswith(VAR + "=")]
    e = {n: "1" for n in names if not n.startswith(VAR + "=")}
    if toks: e[VAR] = ",".join(toks)
    return e
def shown(names): return " · ".join(n if n.startswith(VAR + "=") else n + "=1" for n in names)
def suggested(text):   # 권하는 끄기 이름 꼴
    return set(re.findall(r"DEVBREW_SKIP_HOOKS=spec-distill:[A-Za-z-]+|DEVBREW_[A-Z_]+=1", text))
retired = []
for p in plugins:
    try: retired += [n for r in rd(p) if r["state"] == "은퇴" for n in r["names"]]
    except m.TableError: no(p + " 표를 못 읽어 은퇴한 이름을 도출하지 못한다")
def retired_in(text):   # 은퇴한 이름, 또는 변수 이름 없이 토큰 글자만 있는 꼴
    keys = [(n, k) for n in retired for k in ({n, n[len(VAR) + 1:]} if n.startswith(VAR + "=") else {n})]
    return sorted(set(n for n, k in keys if re.search(r"(?<![A-Za-z0-9_-])" + re.escape(k) + r"(?![A-Za-z0-9_-])", text)))
old = ("설계문서 리뷰를 끄려면 DEVBREW_SKIP_HOOKS=spec-distill:review-entry 또는 "
       "DEVBREW_SPEC_DISTILL_DESIGN_MODE_DISABLE=1, 플러그인 전체는 DEVBREW_SPEC_DISTILL_DISABLE=1.")
if suggested(old) == {"DEVBREW_SKIP_HOOKS=spec-distill:review-entry", "DEVBREW_SPEC_DISTILL_DESIGN_MODE_DISABLE=1", "DEVBREW_SPEC_DISTILL_DISABLE=1"} and len(retired_in(old)) == 3: ok("계측기 양성 대조: 옛 대신할 길 문장에서 은퇴한 이름 셋을 뽑는다")
else: no("계측기 양성 대조 실패: %r · %r" % (sorted(suggested(old)), retired_in(old)))
ROWS = ((R_STOP, "설계문서 리뷰", True), (R_VALIDATOR, "지워진 훅", False), (R_REMINDER, "지워진 훅", False), (R_AUTO, "설계문서 리뷰", True))
for names, what, has_way in ROWS:
    for on in [(n,) for n in names] + ([names] if len(names) > 1 else []):   # 하나씩, 그리고 한 행의 둘을 함께
        alive, lines = preflight(env_of(on))
        want = HEAD + what + "(" + shown(on) + "). 대신: "
        if alive and len(lines) == 1 and lines[0].startswith(want): ok("켜면 한 줄로 알리고 감시줄은 ok 그대로다: " + shown(on))
        else: no("%s: 감시줄 ok %r · 줄 %r" % (shown(on), alive, lines)); continue
        way = lines[0][len(want):]
        if has_way and "/spec-distill:spec-review" in way: ok("대신할 길이 새 길을 댄다: " + shown(on))
        elif not has_way and way.startswith("없음") and "/spec-distill:" not in way: ok("대상이 지워진 이름에는 대신할 길이 없다고 한다: " + shown(on))
        else: no("대신할 길이 다르다: %s — %s" % (shown(on), way))
        if not suggested(way) and not retired_in(way): ok("대신할 길이 은퇴한 이름을 권하지 않는다: " + shown(on))
        else: no("대신할 길이 은퇴한 이름을 권한다: %s — %s" % (shown(on), way))
every = [n for names, _, _ in ROWS for n in names]
alive, lines = preflight(env_of(every))
if len(every) == 7 and alive and len(lines) == 4 and all(sum(n in ln for ln in lines) == 1 for n in every): ok("일곱을 함께 켜면 네 줄에 하나도 빠지지 않고 나온다")
else: no("일곱을 함께 켰을 때: 감시줄 ok %r · 줄 %r" % (alive, lines))
quiet = [({}, "아무것도 켜지 않음")] + [({R_AUTO[0]: v}, R_AUTO[0] + "=" + v) for v in ("0", "", "true", "yes")]
quiet += [({VAR: n[len(VAR) + 1:] + tail}, n + tail) for n, tail in ((R_STOP[0], "2"), (R_VALIDATOR[0], "-v2"))]
for env, label in quiet:
    alive, lines = preflight(env)
    if alive and not lines: ok("알리지 않는다: " + label)
    else: no("%s: 감시줄 ok %r · 줄 %r" % (label, alive, lines))
alive, lines = preflight(dict(env_of(R_STOP[:1]), LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0", PYTHONIOENCODING="ascii"))
if alive and len(lines) == 1 and lines[0].startswith(HEAD + "설계문서 리뷰("): ok("로케일과 입출력이 ASCII 여도 한글 그대로 알린다")
else: no("ASCII 로케일: 감시줄 ok %r · 줄 %r" % (alive, lines))
'

finish
