#!/usr/bin/env bash
# dispatch 자리마다 등급 모듈이 낸 모델 · 추론 강도를 싣는지 잰다(설계
# docs/superpowers/specs/2026-12-06-model-routing-design.md §5 · §7).
#
# 기대값은 같은 폴더의 model-tier-sites.tsv 다 — 줄마다 파일 · subagent_type · 기본 등급 키 · 판정 여부.
# 자리 하나(= `subagent_type` 을 담은 펜스 하나)에 대해:
#  - 펜스 안 `Agent(` 뒤에 `model:` · `effort:` 두 칸이 정확히 한 줄씩, 값은 tier_line 의 첫째 · 둘째 낱말.
#  - 펜스 안에 그 자리의 기본 등급 주석(한국어 이름 + 키)과 옮겼을 때의 알림 줄 · 두 칸을 빼는 경우.
#  - 판정 행이면 바닥 문장이 있고, 판정이 아닌 행이면 없다(뒤집힌 표지도 RED).
#  - 바로 앞 펜스가 bash 펜스이고, 첫 줄이 루트 가드, 그 가드 변수로 같은 등급 키를 묻는 tier_line 줄과
#    알림 · 대체 줄이 있다. 예외 하나: 루트를 `<SD>` 자리표로 정의한 지휘 reference(qg-review.md)는 그
#    파일의 다른 펜스처럼 가드 없이 `"<SD>"/scripts/model_tier.py` 꼴을 쓴다 — 거기에 가드를 두면 루트 토큰이
#    생겨 test_plugin_root_no_cwd_fallback.sh 축 3 이 그 파일을 여는 SKILL.md 절대 Read 줄을 요구한다.
# 그리고 훑는 범위의 `subagent_type` 펜스 수와 tsv 행 수가 같다 — tsv 에 없는 펜스 · 펜스가 없는 행 모두 RED.
#
# 훑는 범위(SCAN)는 `git ls-files` 로 모은다 — Grep · Glob 은 심볼릭 링크를 건너뛴다.
# 지금은 spec-distill 만 본다. quality-gates 자리는 같은 계획의 다음 과제(6b)가 tsv 행과 범위를 함께 더한다.
# 지휘의 담당자 대체 틀(conductor-dispatch.md)은 `subagent_type` 펜스가 아니라 이 락이 세지 않는다 —
# 그 자리는 과제 8 이 따로 잰다.
#
# 양성 대조는 같은 판정기를 바꾼 사본에 돌려 RED 가 나는지 본다(effort 줄 삭제 · tsv 밖 펜스 ·
# 틀린 등급 · 뒤집힌 판정 표지 · 앞 bash 펜스의 등급 불일치).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
. "$HERE/assert.sh"
ROOT="$(cd "$HERE/../.." && pwd)"
TSV="$HERE/model-tier-sites.tsv"
cd "$ROOT" || exit 1

TMPD="$(mktemp -d -t model-tier-sites-XXXXXX)" || exit 1
[ -n "$TMPD" ] && [ -d "$TMPD" ] || exit 1
trap 'rm -rf "$TMPD"' EXIT

git ls-files -- 'plugins/spec-distill/skills/*.md' 'plugins/spec-distill/references/*.md' > "$TMPD/scan.txt"
n_scan="$(grep -c . "$TMPD/scan.txt" || true)"
if [ "${n_scan:-0}" -ge 30 ]; then ok "훑는 범위: git ls-files 로 ${n_scan}개 파일"
else no "훑는 범위: git ls-files 로 ${n_scan:-0}개 — 경로 꼴이 0 에 가깝게 맞는다(판정이 공허하다)"; fi

cat > "$TMPD/check.py" <<'PY'
import re
import sys

KO = {"top": "최상", "strong": "센", "standard": "표준", "light": "가벼운"}
FLOOR = "센 아래로 고르지 않는다"
MODEL_LINE = 'model: "<tier_line 의 첫 낱말>",'
EFFORT_LINE = 'effort: "<tier_line 의 둘째 낱말>",'
FALLBACK = ('echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 '
            '띄운다(위 사유)."')
OPEN = re.compile(r"^\s*(`{3,})([A-Za-z0-9_-]*)\s*$")
SUBAGENT = re.compile(r"""subagent_type["']?\s*[:=]\s*["']([^"']+)["']""")
GUARD = re.compile(r'^\s*([A-Z_]+)="\$\{CLAUDE_PLUGIN_ROOT\}"; '
                   r'\[ -n "\$([A-Z_]+)" \] \|\| \{ echo ')
# 지휘 reference 는 루트를 `<SD>` 자리표로 쓴다(파일 머리에서 그 뜻을 정의한다). 그 정의가 있는
# 파일만 가드 대신 `"<SD>"` 꼴의 tier_line 줄을 받는다.
SD_DEF = re.compile(r"^`<SD>` 는 \S+ 플러그인 폴더의 절대경로", re.M)


def fences(text):
    """(info, start_line, body_lines) 를 파일 차례로 낸다."""
    out, cur = [], None
    for i, line in enumerate(text.split("\n"), 1):
        if cur is None:
            m = OPEN.match(line)
            if m:
                cur = (len(m.group(1)), m.group(2), i, [])
            continue
        m = re.match(r"^\s*(`{3,})\s*$", line)
        if m and len(m.group(1)) >= cur[0]:
            out.append((cur[1], cur[2], cur[3]))
            cur = None
        else:
            cur[3].append(line)
    return out


def check_site(path, sub, tier, judge, fl, idx, text, bad):
    info, start, body = fl[idx]
    where = "%s:%d %s" % (path, start, sub)
    agent_at = next((k for k, l in enumerate(body) if "Agent(" in l), None)
    if agent_at is None:
        bad.append("%s — 펜스에 Agent( 줄이 없다" % where)
        return
    after = [l.strip() for l in body[agent_at:]]
    for want, name in ((MODEL_LINE, "model"), (EFFORT_LINE, "effort")):
        n = after.count(want)
        if n != 1:
            bad.append("%s — Agent( 뒤 `%s` 칸 줄이 %d개(정확히 1)" % (where, name, n))
    joined = "\n".join(body)
    label = "등급: %s(%s)." % (KO[tier], tier)
    if label not in joined:
        bad.append("%s — 기본 등급 주석 「%s」 가 없다" % (where, label))
    others = [t for t in KO if t != tier and "등급: %s(%s)." % (KO[t], t) in joined]
    if others:
        bad.append("%s — 다른 기본 등급 주석이 함께 있다: %s" % (where, others))
    for need in ("[모델 등급] ", "→ <고른 등급> — <이유>", "설정을 읽지 못했으면 두 칸을 뺀다"):
        if need not in joined:
            bad.append("%s — 「%s」 가 없다" % (where, need))
    if judge == "판정" and FLOOR not in joined:
        bad.append("%s — 판정 자리인데 「%s」 가 없다" % (where, FLOOR))
    if judge != "판정" and FLOOR in joined:
        bad.append("%s — 판정 자리가 아닌데 「%s」 가 있다" % (where, FLOOR))
    if idx == 0 or fl[idx - 1][0] != "bash":
        bad.append("%s — 바로 앞 펜스가 bash 펜스가 아니다" % where)
        return
    prev = [l.strip() for l in fl[idx - 1][2] if l.strip()]
    g = GUARD.match(prev[0]) if prev else None
    if SD_DEF.search(text) and not g:
        tl = ('tier_line="$(python3 "<SD>"/scripts/model_tier.py tier %s)" '
              '|| tier_line=""' % tier)
    elif not g or g.group(1) != g.group(2):
        bad.append("%s — 앞 bash 펜스의 첫 줄이 루트 가드가 아니다" % where)
        return
    else:
        tl = ('tier_line="$(python3 "$%s/scripts/model_tier.py" tier %s)" '
              '|| tier_line=""' % (g.group(1), tier))
    note = ('[ -n "$tier_line" ] && echo "등급 %s: $tier_line" || %s'
            % (tier, FALLBACK))
    if tl not in prev:
        bad.append("%s — 앞 bash 펜스에 줄이 없다: %s" % (where, tl))
    if note not in prev:
        bad.append("%s — 앞 bash 펜스에 알림 · 대체 줄이 없다(등급 %s)" % (where, tier))


def main(argv):
    tsv, scan = argv[1], argv[2]
    override = {}
    if len(argv) > 3:
        with open(argv[4], encoding="utf-8") as fh:
            override[argv[3]] = fh.read()
    rows = []
    with open(tsv, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            cols = line.split("\t")
            if len(cols) != 4 or cols[2] not in KO or cols[3] not in ("판정", "-"):
                print("  ✗ tsv 줄 꼴이 틀렸다: %r" % line)
                return 4
            rows.append(tuple(cols))
    with open(scan, encoding="utf-8") as fh:
        files = [l.strip() for l in fh if l.strip()]
    bad, found = [], []
    for path in files:
        if path in override:
            text = override[path]
        else:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        fl = fences(text)
        for idx, (info, start, body) in enumerate(fl):
            subs = [m.group(1) for l in body for m in SUBAGENT.finditer(l)]
            if len(subs) > 1:
                bad.append("%s:%d — 펜스 하나에 subagent_type %d개" % (path, start, len(subs)))
            for sub in subs[:1]:
                found.append((path, sub, idx, fl, text))
    pending = list(rows)
    for path, sub, idx, fl, text in found:
        hit = next((r for r in pending if r[0] == path and r[1] == sub), None)
        if hit is None:
            bad.append("%s:%d %s — tsv 에 없는 subagent_type 펜스" % (path, fl[idx][1], sub))
            continue
        pending.remove(hit)
        check_site(path, sub, hit[2], hit[3], fl, idx, text, bad)
    for r in pending:
        bad.append("%s %s — tsv 행인데 훑는 범위에 그 펜스가 없다" % (r[0], r[1]))
    print("rows=%d fences=%d" % (len(rows), len(found)))
    for b in bad:
        print("  ✗ " + b)
    return 4 if bad else 0


sys.exit(main(sys.argv))
PY

run_check() {   # run_check <tsv> [<덮을 경로> <덮을 내용 파일>] — 출력은 $TMPD/out.txt, rc 는 $chk_rc
  chk_rc=0
  PYTHONDONTWRITEBYTECODE=1 python3 "$TMPD/check.py" "$1" "$TMPD/scan.txt" ${2:+"$2"} ${3:+"$3"} > "$TMPD/out.txt" 2>&1 || chk_rc=$?
}

n_rows="$(grep -vc '^#' "$TSV" || true)"

note "── 실제 자리"
run_check "$TSV"
OUT="$(cat "$TMPD/out.txt")"
note "$OUT"
assert_eq "$chk_rc" "0" "tsv 의 모든 자리가 등급 모델 · 추론 강도를 싣고, tsv 밖 subagent_type 펜스가 없다"
assert_contains "$OUT" "rows=${n_rows} fences=${n_rows}" "훑은 subagent_type 펜스 수 = tsv 행 수 (${n_rows})"

# ── 양성 대조 — 같은 판정기가 바꾼 사본에 RED 를 내는가 ─────────────────────────
first_file="$(grep -v '^#' "$TSV" | head -1 | cut -f1)"
first_sub="$(grep -v '^#' "$TSV" | head -1 | cut -f2)"
note "── 양성 대조 (${first_file} · ${first_sub})"

# 1) 그 자리 펜스의 effort 줄 하나를 지운 사본
PYTHONDONTWRITEBYTECODE=1 python3 - "$first_file" "$first_sub" "$TMPD/no-effort.md" <<'PY'
import sys
path, sub, out = sys.argv[1:4]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
k = next(i for i in range(at, len(lines)) if lines[i].strip().startswith("effort:"))
del lines[k]
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
run_check "$TSV" "$first_file" "$TMPD/no-effort.md"
assert_eq "$chk_rc" "4" "대조: effort 줄을 지운 사본은 RED"
assert_contains "$(cat "$TMPD/out.txt")" '`effort` 칸 줄이 0개' "대조: 그 RED 의 사유가 effort 칸이다"

# 1b) 그 자리 바로 앞 bash 펜스가 다른 등급을 묻는 사본(Agent 펜스 · tsv 는 그대로)
PYTHONDONTWRITEBYTECODE=1 python3 - "$first_file" "$first_sub" "$TMPD/bash-tier.md" <<'PY'
import re
import sys
path, sub, out = sys.argv[1:4]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
k = next(i for i in range(at, -1, -1) if 'model_tier.py" tier ' in lines[i])
lines[k] = re.sub(r"tier (top|strong|standard|light)\)",
                  lambda m: "tier %s)" % ("standard" if m.group(1) != "standard" else "top"), lines[k])
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
run_check "$TSV" "$first_file" "$TMPD/bash-tier.md"
assert_eq "$chk_rc" "4" "대조: 앞 bash 펜스가 다른 등급을 물으면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "앞 bash 펜스에 줄이 없다" "대조: 그 RED 의 사유가 bash 펜스의 등급 줄이다"

# 2) tsv 에 없는 subagent_type 펜스를 더한 사본
{ cat "$first_file"; printf '\n```\nAgent({ subagent_type: "spec-distill:zz-probe" })\n```\n'; } > "$TMPD/extra.md"
run_check "$TSV" "$first_file" "$TMPD/extra.md"
assert_eq "$chk_rc" "4" "대조: tsv 밖 subagent_type 펜스가 있으면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "zz-probe — tsv 에 없는" "대조: 그 RED 의 사유가 tsv 밖 펜스다"

# 3) tsv 에서 첫 행의 등급만 바꾼 사본(펜스 · bash 줄은 그대로)
awk -F'\t' 'BEGIN{OFS="\t"} /^#/ {print; next} !d {$3 = ($3 == "top" ? "standard" : "top"); d = 1} {print}' "$TSV" > "$TMPD/tier.tsv"
run_check "$TMPD/tier.tsv"
assert_eq "$chk_rc" "4" "대조: 기본 등급이 tsv 와 다르면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "기본 등급 주석" "대조: 그 RED 의 사유가 기본 등급 주석이다"

# 4) tsv 에서 첫 행의 판정 표지만 뒤집은 사본
awk -F'\t' 'BEGIN{OFS="\t"} /^#/ {print; next} !d {$4 = ($4 == "판정" ? "-" : "판정"); d = 1} {print}' "$TSV" > "$TMPD/judge.tsv"
run_check "$TMPD/judge.tsv"
assert_eq "$chk_rc" "4" "대조: 판정 표지가 뒤집히면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "「센 아래로 고르지 않는다」 가" "대조: 그 RED 의 사유가 바닥 문장이다"

# 5) tsv 에서 첫 행을 지운 사본 — 펜스 수와 행 수가 갈린다
awk '/^#/ {print; next} !d {d = 1; next} {print}' "$TSV" > "$TMPD/short.tsv"
run_check "$TMPD/short.tsv"
assert_eq "$chk_rc" "4" "대조: 행이 하나 빠지면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "tsv 에 없는 subagent_type 펜스" "대조: 그 RED 의 사유가 tsv 밖 펜스다"

finish
